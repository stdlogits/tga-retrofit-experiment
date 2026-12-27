"""Fast single-process LR screen across bgdn_b_only, gdn_qk, and bgdn_qk on Olmicro-810M-base."""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import torch
from sprout.optim import NAdam, NorMuonH, WSDSchedule, apply_schedule
from transformers import AutoModelForCausalLM

from tga_retrofit.adapter import configure_cuda, default_device, default_dtype

from .bgdn import (
    bilinear_stats,
    extract_bgdn_state,
    install_bgdn,
    load_bgdn_state,
)
from .train import _chunked_ce_loss, eval_ce_and_kl, weight_drift_stats


def run_one(
    model,
    init_state,
    val_dclm,
    train_dclm,
    val_code,
    base_dclm,
    base_code,
    base_kl_logp,
    *,
    name: str,
    mode: str,
    lr: float,
    b_lr_mult: float = 1.0,
    conv_lr_mult: float = 1.0,
    steps: int = 150,
    batch_size: int = 16,
    micro_batch: int = 8,
    eval_every: int = 50,
    seed: int = 0,
    device: torch.device,
    dtype: torch.dtype,
) -> dict:
    use_bilinear = mode in ("bgdn_b_only", "bgdn_qk")
    wrappers = install_bgdn(model, use_bilinear=use_bilinear, use_q_sink=False)
    load_bgdn_state(wrappers, init_state)
    model.requires_grad_(False)

    qk_matrices, b_matrices, nadam_params = [], [], []
    train_qk = mode in ("gdn_qk", "bgdn_qk")
    train_b = mode in ("bgdn_b_only", "bgdn_qk")

    for l in sorted(wrappers):
        w = wrappers[l]
        if train_qk:
            for p in (w.orig.q_proj.weight, w.orig.k_proj.weight):
                p.requires_grad_(True)
                p.data = p.data.float()
                qk_matrices.append(p)
            for p in (w.q_conv_w, w.k_conv_w):
                p.requires_grad_(True)
                p.data = p.data.float()
                nadam_params.append(p)
        if train_b and w.qk_bilinear is not None:
            for p in w.qk_bilinear:
                p.requires_grad_(True)
                p.data = p.data.float()
                b_matrices.append(p)

    optimizers = []
    muon_groups = []
    if qk_matrices:
        muon_groups.append({"params": qk_matrices, "lr": lr, "stable_lr": lr, "rate_name": "normuonh_qk"})
    if b_matrices:
        b_lr = lr * b_lr_mult
        muon_groups.append({"params": b_matrices, "lr": b_lr, "stable_lr": b_lr, "rate_name": "normuonh_b"})
    on_cuda = device.type == "cuda"
    if muon_groups:
        opt_m = NorMuonH(
            muon_groups,
            lr=lr,
            compile=on_cuda,
            bf16_ns=on_cuda,
            momentum_dtype=torch.bfloat16 if on_cuda else torch.float32,
        )
        opt_m.materialize()
        optimizers.append(opt_m)
    if nadam_params:
        c_lr = lr * conv_lr_mult
        opt_n = NAdam(
            [{"params": nadam_params, "lr": c_lr, "stable_lr": c_lr, "rate_name": "nadam_conv"}],
            lr=c_lr,
            compile=on_cuda,
        )
        opt_n.materialize()
        optimizers.append(opt_n)

    for p in (*qk_matrices, *b_matrices, *nadam_params):
        p.data = p.data.to(dtype)

    grad_accum = batch_size // micro_batch
    g_rng = torch.Generator().manual_seed(seed)
    doc_order = torch.randperm(len(train_dclm), generator=g_rng)[: steps * batch_size]

    print(f"\n=== [{name}] mode={mode} lr={lr} b_mult={b_lr_mult} conv_mult={conv_lr_mult} steps={steps} ===")
    t0 = time.time()
    history = []
    kl_docs = val_dclm[:64]

    schedule = WSDSchedule(total_steps=steps, ref_steps=steps)
    for step in range(steps):
        apply_schedule(optimizers, schedule, step + 1)
        for opt in optimizers:
            opt.zero_grad(set_to_none=True)
        model.train()
        step_ids = doc_order[step * batch_size : (step + 1) * batch_size]
        step_loss = 0.0
        for mb in range(grad_accum):
            mb_ids = train_dclm[step_ids[mb * micro_batch : (mb + 1) * micro_batch]].to(
                device=device, dtype=torch.long, non_blocking=True
            )
            out = model.model(input_ids=mb_ids, use_cache=False)
            loss = _chunked_ce_loss(out.last_hidden_state, model.lm_head.weight, mb_ids)
            (loss / grad_accum).backward()
            step_loss += loss.item() / grad_accum
        for opt in optimizers:
            opt.step()

        if (step + 1) % eval_every == 0 or (step + 1) == steps:
            torch.cuda.synchronize()
            vd = eval_ce_and_kl(model, val_dclm, batch_size=8, device=device)
            vc = eval_ce_and_kl(model, val_code, batch_size=8, device=device)
            vk = eval_ce_and_kl(model, kl_docs, batch_size=8, device=device, base_logp=base_kl_logp)
            bs = bilinear_stats(wrappers)
            wd = weight_drift_stats(wrappers, init_state)
            rec = {
                "step": step + 1,
                "train_ce": step_loss,
                "val_dclm_ce": vd["ce"],
                "d_val_dclm": vd["ce"] - base_dclm["ce"],
                "val_code_ce": vc["ce"],
                "d_val_code": vc["ce"] - base_code["ce"],
                "kl_vs_base": vk["kl_vs_base"],
                **bs,
                **wd,
            }
            history.append(rec)
            print(
                f"  step {step+1:3d}/{steps} ({time.time()-t0:5.1f}s) | "
                f"dclm={vd['ce']:.5f} ({rec['d_val_dclm']:+.5f}) | "
                f"code={vc['ce']:.5f} ({rec['d_val_code']:+.5f}) | kl={vk['kl_vs_base']:.5f} | "
                f"cosBI={bs['cos_B_I']:.4f} diagE={bs['diag_energy']:.4f} relI={bs['rel_diff_I']:.4f} | "
                f"dWq={wd['rel_dWq']:.4f} dWk={wd['rel_dWk']:.4f}"
            )

    # Restore init weights cleanly before next arm
    load_bgdn_state(wrappers, init_state)
    return {
        "name": name,
        "mode": mode,
        "lr": lr,
        "b_lr_mult": b_lr_mult,
        "conv_lr_mult": conv_lr_mult,
        "steps": steps,
        "final": history[-1],
        "history": history,
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="allenai/olmicro-810m-base")
    ap.add_argument("--data", default="data/bgdn/olmicro-810m-base_T512_docs.pt")
    ap.add_argument("--steps", type=int, default=150)
    ap.add_argument("--out", default="runs/olmicro-810m-base/bgdn/screen.json")
    args = ap.parse_args()

    device = default_device()
    configure_cuda(device)
    dtype = default_dtype(device)

    data = torch.load(args.data, weights_only=True)
    val_dclm, train_dclm, val_code = data["val_dclm"], data["train_dclm"], data["val_code"]

    model = AutoModelForCausalLM.from_pretrained(
        args.model, dtype=dtype, trust_remote_code=True
    ).to(device)
    wrappers = install_bgdn(model, use_bilinear=False, use_q_sink=False)
    init_state = extract_bgdn_state(wrappers)

    base_dclm = eval_ce_and_kl(model, val_dclm, batch_size=8, device=device)
    _, base_kl_logp = eval_ce_and_kl(model, val_dclm[:64], batch_size=8, device=device, return_logp=True)
    base_code = eval_ce_and_kl(model, val_code, batch_size=8, device=device)
    print(f"[base] val_dclm={base_dclm['ce']:.5f} | val_code={base_code['ce']:.5f}")

    configs = [
        # B_h only sweep
        ("b_only_lr1e3", "bgdn_b_only", 1e-3, 1.0, 1.0),
        ("b_only_lr3e3", "bgdn_b_only", 3e-3, 1.0, 1.0),
        ("b_only_lr1e2", "bgdn_b_only", 1e-2, 1.0, 1.0),
        ("b_only_lr3e2", "bgdn_b_only", 3e-2, 1.0, 1.0),
        # Matched gdn_qk vs bgdn_qk sweep
        ("gdn_qk_lr3e4", "gdn_qk", 3e-4, 1.0, 1.0),
        ("bgdn_qk_lr3e4", "bgdn_qk", 3e-4, 1.0, 1.0),
        ("gdn_qk_lr1e3", "gdn_qk", 1e-3, 1.0, 1.0),
        ("bgdn_qk_lr1e3", "bgdn_qk", 1e-3, 1.0, 1.0),
        ("bgdn_qk_lr1e3_bm3", "bgdn_qk", 1e-3, 3.0, 1.0),
        ("gdn_qk_lr3e3", "gdn_qk", 3e-3, 1.0, 1.0),
        ("bgdn_qk_lr3e3", "bgdn_qk", 3e-3, 1.0, 1.0),
    ]

    results = {"base_dclm": base_dclm, "base_code": base_code, "runs": []}
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    for name, mode, lr, bm, cm in configs:
        r = run_one(
            model,
            init_state,
            val_dclm,
            train_dclm,
            val_code,
            base_dclm,
            base_code,
            base_kl_logp,
            name=name,
            mode=mode,
            lr=lr,
            b_lr_mult=bm,
            conv_lr_mult=cm,
            steps=args.steps,
            device=device,
            dtype=dtype,
        )
        results["runs"].append(r)
        out_path.write_text(json.dumps(results, indent=2))

    print("\n=== SCREEN SUMMARY ===")
    for r in results["runs"]:
        f = r["final"]
        print(
            f"{r['name']:20s} | dclm={f['val_dclm_ce']:.5f} ({f['d_val_dclm']:+.5f}) | "
            f"code={f['val_code_ce']:.5f} ({f['d_val_code']:+.5f}) | kl={f['kl_vs_base']:.5f} | "
            f"cosBI={f['cos_B_I']:.4f} diagE={f['diag_energy']:.4f} relI={f['rel_diff_I']:.4f} | "
            f"dWq={f['rel_dWq']:.4f} dWk={f['rel_dWk']:.4f}"
        )


if __name__ == "__main__":
    main()
