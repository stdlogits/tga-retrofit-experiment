"""Fast single-process LR screen for vector-alpha (f_proj + dt_bias + A_log) on Olmicro-810M-base."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import torch
import torch.nn.functional as F
from transformers import AutoModelForCausalLM

from tga_retrofit.adapter import configure_cuda, default_device, default_dtype

from .bkda import ensure_olmicro_compat, install_bkda, unwrap_bkda
from .train import compute_wrapped_base_reference, train_bkda_arm


@torch.inference_mode()
def verify_step0_equivalence(
    model: torch.nn.Module,
    docs: torch.Tensor,
    *,
    device: torch.device,
    chunk_len: int = 128,
) -> dict[str, float]:
    """Verify uniform-init BilinearKDAWrapper(B_h=I, f_proj=tile(a_proj)) against unwrapped & wrapped GDN.

    Computes max |dlogits| and KL in sequence chunks from cached hidden states (<1 GB peak VRAM).
    """
    sample = docs[:4].to(device=device, dtype=torch.long)
    model.eval()
    h_orig = model.model(input_ids=sample, use_cache=False).last_hidden_state

    w_gdn = install_bkda(model, use_bilinear=False, use_kda=False)
    try:
        h_gdn = model.model(input_ids=sample, use_cache=False).last_hidden_state
    finally:
        unwrap_bkda(model, w_gdn)

    w_kda = install_bkda(model, use_bilinear=True, use_kda=True)
    try:
        for w in w_kda.values():
            if w.qk_bilinear is not None:
                w.qk_bilinear.data = w.qk_bilinear.data.to(model.dtype)
        h_kda = model.model(input_ids=sample, use_cache=False).last_hidden_state
    finally:
        unwrap_bkda(model, w_kda)

    w_head = model.lm_head.weight
    _B, T, _D = h_orig.shape
    max_dl_orig = 0.0
    max_dl_wrap = 0.0
    kl_orig_sum = 0.0
    kl_wrap_sum = 0.0
    n_tok = 0
    for t0 in range(0, T, chunk_len):
        t1 = min(t0 + chunk_len, T)
        l_orig = F.linear(h_orig[:, t0:t1, :], w_head).float()
        l_gdn = F.linear(h_gdn[:, t0:t1, :], w_head).float()
        l_kda = F.linear(h_kda[:, t0:t1, :], w_head).float()
        max_dl_orig = max(max_dl_orig, float((l_orig - l_kda).abs().max().item()))
        max_dl_wrap = max(max_dl_wrap, float((l_gdn - l_kda).abs().max().item()))
        lp0 = F.log_softmax(l_orig, dim=-1)
        lp_g = F.log_softmax(l_gdn, dim=-1)
        lp_k = F.log_softmax(l_kda, dim=-1)
        kl_orig_sum += float((lp0.exp() * (lp0 - lp_k)).sum(dim=-1).sum().item())
        kl_wrap_sum += float((lp_g.exp() * (lp_g - lp_k)).sum(dim=-1).sum().item())
        n_tok += int(l_orig.shape[0] * l_orig.shape[1])

    return {
        "max_abs_dlogits_vs_orig": max_dl_orig,
        "kl_4docs_vs_orig": kl_orig_sum / max(1, n_tok),
        "max_abs_dlogits_vs_wrapped_gdn": max_dl_wrap,
        "kl_4docs_vs_wrapped_gdn": kl_wrap_sum / max(1, n_tok),
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="allenai/olmicro-810m-base")
    ap.add_argument("--data", default="data/bgdn/olmicro-810m-base_T512_docs.pt")
    ap.add_argument("--steps", type=int, default=40)
    ap.add_argument("--batch-size", type=int, default=16)
    ap.add_argument("--micro-batch", type=int, default=4)
    ap.add_argument("--eval-batch-size", type=int, default=8)
    ap.add_argument("--eval-every", type=int, default=20)
    ap.add_argument("--preset", choices=["low", "high"], default="low")
    ap.add_argument("--grad-ckpt", action="store_true")
    ap.add_argument("--out", default="runs/olmicro-810m-base/bkda/screen.json")
    ap.add_argument("--device", default=None)
    args = ap.parse_args()

    ensure_olmicro_compat()
    device = torch.device(args.device) if args.device else default_device()
    configure_cuda(device)
    dtype = default_dtype(device)

    data = torch.load(args.data, weights_only=True)
    val_dclm, train_dclm, val_code = data["val_dclm"], data["train_dclm"], data["val_code"]

    model = AutoModelForCausalLM.from_pretrained(
        args.model, dtype=dtype, trust_remote_code=True
    ).to(device)

    step0 = verify_step0_equivalence(model, val_dclm, device=device)
    print(
        f"[step0] bKDA(B=I) vs orig: max|dl|={step0['max_abs_dlogits_vs_orig']:.5f} KL={step0['kl_4docs_vs_orig']:.6f} | "
        f"vs wrapped GDN: max|dl|={step0['max_abs_dlogits_vs_wrapped_gdn']:.5f} KL={step0['kl_4docs_vs_wrapped_gdn']:.6f}",
        flush=True,
    )

    base_dclm, base_code, base_hidden = compute_wrapped_base_reference(
        model, val_dclm, val_code, eval_batch_size=args.eval_batch_size, device=device
    )
    print(f"[base] val_dclm={base_dclm['ce']:.5f} (skip={base_dclm['ce_skip']:.5f}) | val_code={base_code['ce']:.5f}", flush=True)

    # Sweep vector-alpha LR with free-norm NorMuon on f_proj and NAdam on dt_bias/A_log.
    if args.preset == "high":
        configs = [
            ("kda_a_lr3e2", "kda_alpha_only", 1e-3, 3e-2, 1e-2, "normuon"),
            ("kda_a_lr1e1", "kda_alpha_only", 1e-3, 1e-1, 3e-2, "normuon"),
            ("kda_a_lr3e1", "kda_alpha_only", 1e-3, 3e-1, 3e-2, "normuon"),
        ]
    else:
        configs = [
            ("kda_a_lr3e4", "kda_alpha_only", 1e-3, 3e-4, 3e-4, "normuon"),
            ("kda_a_lr1e3", "kda_alpha_only", 1e-3, 1e-3, 1e-3, "normuon"),
            ("kda_a_lr3e3", "kda_alpha_only", 1e-3, 3e-3, 3e-3, "normuon"),
            ("kda_a_lr1e2", "kda_alpha_only", 1e-3, 1e-2, 3e-3, "normuon"),
        ]

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    results = {"model": args.model, "step0_verify": step0, "base_dclm": base_dclm, "base_code": base_code, "runs": []}

    for name, mode, b_lr, f_lr, bias_lr, f_optim in configs:
        r = train_bkda_arm(
            model,
            val_dclm,
            train_dclm,
            val_code,
            base_dclm,
            base_code,
            base_hidden,
            name=name,
            mode=mode,
            b_lr=b_lr,
            f_lr=f_lr,
            bias_lr=bias_lr,
            f_optim=f_optim,
            steps=args.steps,
            batch_size=args.batch_size,
            micro_batch=args.micro_batch,
            eval_batch_size=args.eval_batch_size,
            eval_every=args.eval_every,
            grad_ckpt=args.grad_ckpt,
            device=device,
            dtype=dtype,
            model_id=args.model,
            out_dir=None,
            save_ckpt=False,
        )
        results["runs"].append(r)
        out_path.write_text(json.dumps(results, indent=2))

    print("\n=== bKDA VECTOR-ALPHA LR SCREEN SUMMARY ===", flush=True)
    for r in results["runs"]:
        f = r["final"]
        print(
            f"{r['name']:18s} f_lr={r['f_lr']:<7g} bias_lr={r['bias_lr']:<7g} | "
            f"dclm={f['val_dclm_ce']:.5f} ({f['d_val_dclm']:+.5f}) | "
            f"code={f['val_code_ce']:.5f} ({f['d_val_code']:+.5f}) | kl={f['kl_vs_base']:.5f} | "
            f"fDiff={f['f_rel_diff']:.4f} fSprd={f['f_ch_spread']:.4f} dtStd={f['dt_ch_std']:.4f}",
            flush=True,
        )


if __name__ == "__main__":
    main()
