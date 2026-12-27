"""End-to-end LM uptraining for retrofitting bGDN into ordinary GDN on Olmicro-810M-base.

Supports strictly matched arms on identical token batches and optimizer schedules:
- ``gdn_qk``:      control (no B_h); trains GDN (q_proj, k_proj, q_conv1d, k_conv1d).
- ``bgdn_b_only``: inserts B_h = I; trains B_h only (frozen Q/K/conv).
- ``bgdn_qk``:     inserts B_h = I; trains GDN (q_proj, k_proj, q_conv1d, k_conv1d, B_h).
- ``bgdn_qk_sink``: same as ``bgdn_qk`` plus per-head static ``q_sink``.
"""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import torch
import torch.nn.functional as F
from sprout.optim import NAdam, NorMuonH, WSDSchedule, apply_schedule
from torch import Tensor
from transformers import AutoModelForCausalLM

from tga_retrofit.adapter import configure_cuda, default_device, default_dtype

from .bgdn import (
    BilinearGDNWrapper,
    bilinear_stats,
    extract_bgdn_state,
    install_bgdn,
)


def _chunked_ce_loss(
    hidden: Tensor,
    lm_head_weight: Tensor,
    targets: Tensor,
    *,
    chunk_tokens: int = 1024,
) -> Tensor:
    """Exact FP32 next-token cross-entropy without materializing full [B*T, V] FP32 logits."""
    _B, _T, D = hidden.shape
    h_flat = hidden[:, :-1, :].reshape(-1, D)
    y_flat = targets[:, 1:].reshape(-1).long()
    n_tok = h_flat.shape[0]
    w = lm_head_weight
    total_loss = hidden.new_zeros((), dtype=torch.float32)
    for start in range(0, n_tok, chunk_tokens):
        end = min(start + chunk_tokens, n_tok)
        logits = F.linear(h_flat[start:end], w).float()
        total_loss = total_loss + F.cross_entropy(logits, y_flat[start:end], reduction="sum")
    return total_loss / n_tok


@torch.inference_mode()
def eval_ce_and_kl(
    model: torch.nn.Module,
    docs: Tensor,
    *,
    batch_size: int = 8,
    device: torch.device,
    base_logp: list[Tensor] | None = None,
    return_logp: bool = False,
    skip: int = 16,
) -> dict[str, float] | tuple[dict[str, float], list[Tensor]]:
    """Evaluate FP32 next-token CE (all tokens and t>=skip) and optional e2e KL vs base."""
    model.eval()
    ce_all_sum = 0.0
    ce_skip_sum = 0.0
    n_all = 0
    n_skip = 0
    kl_sum = 0.0
    n_kl = 0
    saved_logp: list[Tensor] = []

    w_head = model.lm_head.weight
    for bi, start in enumerate(range(0, len(docs), batch_size)):
        ids = docs[start : start + batch_size].to(device=device, dtype=torch.long)
        out = model.model(input_ids=ids, use_cache=False)
        h = out.last_hidden_state  # [B, T, D]
        B, T, _D = h.shape
        # Chunk over T to stay well under VRAM limit even for large vocab.
        batch_lp_chunks = []
        for t0 in range(0, T - 1, 128):
            t1 = min(t0 + 128, T - 1)
            logits = F.linear(h[:, t0:t1, :], w_head).float()
            y = ids[:, t0 + 1 : t1 + 1]
            losses = F.cross_entropy(
                logits.reshape(-1, logits.shape[-1]), y.reshape(-1), reduction="none"
            ).view(B, t1 - t0)
            ce_all_sum += losses.sum().item()
            n_all += losses.numel()
            if t1 > skip:
                s0 = max(0, skip - t0)
                sub = losses[:, s0:]
                ce_skip_sum += sub.sum().item()
                n_skip += sub.numel()
            if return_logp or base_logp is not None:
                lp = F.log_softmax(logits, dim=-1)
                if return_logp:
                    batch_lp_chunks.append(lp.to(torch.float16).cpu())
                if base_logp is not None:
                    lp0 = base_logp[bi][:, t0:t1, :].to(device=device, dtype=torch.float32)
                    p0 = lp0.exp()
                    kl_tok = (p0 * (lp0 - lp)).sum(dim=-1)
                    if t1 > skip:
                        s0 = max(0, skip - t0)
                        kl_sum += kl_tok[:, s0:].sum().item()
                        n_kl += kl_tok[:, s0:].numel()
        if return_logp:
            saved_logp.append(torch.cat(batch_lp_chunks, dim=1))

    res = {
        "ce": ce_all_sum / max(1, n_all),
        "ce_skip": ce_skip_sum / max(1, n_skip),
    }
    if base_logp is not None:
        res["kl_vs_base"] = kl_sum / max(1, n_kl)
    if return_logp:
        return res, saved_logp
    return res


@torch.no_grad()
def verify_step0_equivalence(
    model: torch.nn.Module,
    val_docs: Tensor,
    *,
    device: torch.device,
) -> float:
    """Verify BilinearGDNWrapper(B_h=I) matches unmodified OlmicroGatedDeltaNet logits."""
    sample = val_docs[:2].to(device=device, dtype=torch.long)
    model.eval()
    logits_orig = model(input_ids=sample, use_cache=False).logits.float()

    wrappers = install_bgdn(model, use_bilinear=True, use_q_sink=False)
    for w in wrappers.values():
        for p in w.qk_bilinear:
            p.data = p.data.to(model.dtype)
    logits_wrap = model(input_ids=sample, use_cache=False).logits.float()

    # Restore original modules
    for l, w in wrappers.items():
        model.model.layers[l].linear_attn = w.orig

    diff = (logits_orig - logits_wrap).abs()
    return float(diff.max().item())


@torch.no_grad()
def weight_drift_stats(
    wrappers: dict[int, BilinearGDNWrapper],
    init_state: dict[int, dict[str, Tensor]],
) -> dict[str, float]:
    dq_rel, dk_rel, q_cos, k_cos = [], [], [], []
    for l in sorted(wrappers):
        w = wrappers[l]
        wq = w.orig.q_proj.weight.detach().float().cpu()
        wk = w.orig.k_proj.weight.detach().float().cpu()
        wq0 = init_state[l]["q_proj"]
        wk0 = init_state[l]["k_proj"]
        dq_rel.append(((wq - wq0).norm() / wq0.norm().clamp_min(1e-12)).item())
        dk_rel.append(((wk - wk0).norm() / wk0.norm().clamp_min(1e-12)).item())
        q_cos.append(F.cosine_similarity(wq.flatten(), wq0.flatten(), dim=0).item())
        k_cos.append(F.cosine_similarity(wk.flatten(), wk0.flatten(), dim=0).item())
    return {
        "rel_dWq": sum(dq_rel) / len(dq_rel),
        "rel_dWk": sum(dk_rel) / len(dk_rel),
        "cos_Wq": sum(q_cos) / len(q_cos),
        "cos_Wk": sum(k_cos) / len(k_cos),
    }


def run_experiment(args: argparse.Namespace) -> dict:
    device = torch.device(args.device) if args.device else default_device()
    configure_cuda(device)
    dtype = default_dtype(device)

    data = torch.load(args.data, weights_only=True)
    val_dclm: Tensor = data["val_dclm"]
    train_dclm: Tensor = data["train_dclm"]
    val_code: Tensor = data["val_code"]

    t0 = time.time()
    print(f"loading {args.model} in {dtype} on {device} ...")
    model = AutoModelForCausalLM.from_pretrained(
        args.model, dtype=dtype, trust_remote_code=True
    ).to(device)

    if args.verify_step0:
        max_diff = verify_step0_equivalence(model, val_dclm, device=device)
        print(f"[verify] step-0 max |logits_orig - logits_bgdn(I)| = {max_diff:.6f}")

    # Baseline eval before installing/training (or exact base reference).
    kl_docs = val_dclm[: args.n_kl_docs]
    base_dclm, base_logp = eval_ce_and_kl(
        model, val_dclm, batch_size=args.eval_batch_size, device=device, return_logp=True
    )
    # Keep only first n_kl_docs batches worth of logp? Easier: compute base_logp directly on kl_docs.
    del base_logp
    _, base_kl_logp = eval_ce_and_kl(
        model, kl_docs, batch_size=args.eval_batch_size, device=device, return_logp=True
    )
    base_code = eval_ce_and_kl(model, val_code, batch_size=args.eval_batch_size, device=device)
    print(
        f"[base] val_dclm CE={base_dclm['ce']:.5f} (skip={base_dclm['ce_skip']:.5f}) | "
        f"val_code CE={base_code['ce']:.5f} ({time.time() - t0:.1f}s)"
    )

    if args.mode == "verify_only":
        return {"base_dclm": base_dclm, "base_code": base_code}

    use_bilinear = args.mode in ("bgdn_b_only", "bgdn_qk", "bgdn_qk_sink")
    use_q_sink = args.mode == "bgdn_qk_sink"
    wrappers = install_bgdn(model, use_bilinear=use_bilinear, use_q_sink=use_q_sink)
    init_state = extract_bgdn_state(wrappers)

    # Freeze everything first.
    model.requires_grad_(False)

    qk_matrices: list[torch.nn.Parameter] = []
    b_matrices: list[torch.nn.Parameter] = []
    nadam_params: list[torch.nn.Parameter] = []

    train_qk = args.mode in ("gdn_qk", "bgdn_qk", "bgdn_qk_sink")
    train_b = args.mode in ("bgdn_b_only", "bgdn_qk", "bgdn_qk_sink")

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
        if use_q_sink and w.q_sink is not None:
            w.q_sink.requires_grad_(True)
            w.q_sink.data = w.q_sink.data.float()
            nadam_params.append(w.q_sink)

    # Build NorMuonH + NAdam with exact FP32 masters, then cast working copies to BF16.
    optimizers: list[torch.optim.Optimizer] = []
    muon_groups = []
    nadam_groups = []
    if qk_matrices:
        muon_groups.append({"params": qk_matrices, "lr": args.lr, "stable_lr": args.lr, "rate_name": "normuonh_qk"})
    if b_matrices:
        b_lr = args.lr * args.b_lr_mult
        if args.b_optim == "nadam":
            nadam_groups.append({"params": b_matrices, "lr": b_lr, "stable_lr": b_lr, "rate_name": "nadam_b"})
        else:
            muon_groups.append({"params": b_matrices, "lr": b_lr, "stable_lr": b_lr, "rate_name": "normuonh_b"})
    if nadam_params:
        c_lr = args.lr * args.conv_lr_mult
        nadam_groups.append({"params": nadam_params, "lr": c_lr, "stable_lr": c_lr, "rate_name": "nadam_conv"})
    on_cuda = device.type == "cuda"
    if muon_groups:
        opt_m = NorMuonH(
            muon_groups,
            lr=args.lr,
            compile=on_cuda,
            bf16_ns=on_cuda,
            momentum_dtype=torch.bfloat16 if on_cuda else torch.float32,
        )
        opt_m.materialize()
        optimizers.append(opt_m)
    if nadam_groups:
        opt_n = NAdam(nadam_groups, lr=args.lr, compile=on_cuda)
        opt_n.materialize()
        optimizers.append(opt_n)

    for p in (*qk_matrices, *b_matrices, *nadam_params):
        p.data = p.data.to(dtype)

    n_trainable = sum(p.numel() for p in (*qk_matrices, *b_matrices, *nadam_params))
    print(
        f"[{args.name}] mode={args.mode} | trainable={n_trainable:,} "
        f"(qk_mat={len(qk_matrices)}, B_h={len(b_matrices)}, conv/sink={len(nadam_params)}) | "
        f"lr={args.lr} (b_mult={args.b_lr_mult}, conv_mult={args.conv_lr_mult}) | "
        f"steps={args.steps} (ref={args.ref_steps or args.steps}) | "
        f"B={args.batch_size} (micro={args.micro_batch}) | grad_ckpt={args.grad_ckpt}"
    )

    if args.grad_ckpt:
        model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})

    assert args.batch_size % args.micro_batch == 0
    grad_accum = args.batch_size // args.micro_batch

    # Deterministic document permutation shared across all arms for matched token streams.
    g_rng = torch.Generator().manual_seed(args.seed)
    n_train = len(train_dclm)
    needed_docs = args.steps * args.batch_size
    perm_chunks = []
    while sum(len(c) for c in perm_chunks) < needed_docs:
        perm_chunks.append(torch.randperm(n_train, generator=g_rng))
    doc_order = torch.cat(perm_chunks)[:needed_docs]

    history: list[dict] = []
    t_train0 = time.time()
    running_loss = 0.0
    running_n = 0

    schedule = WSDSchedule(total_steps=args.steps, ref_steps=args.ref_steps or args.steps)
    for step in range(args.steps):
        mult = schedule.multiplier(step + 1)
        apply_schedule(optimizers, schedule, step + 1)

        for opt in optimizers:
            opt.zero_grad(set_to_none=True)

        model.train()
        step_loss = 0.0
        step_ids = doc_order[step * args.batch_size : (step + 1) * args.batch_size]
        for mb in range(grad_accum):
            mb_ids = train_dclm[step_ids[mb * args.micro_batch : (mb + 1) * args.micro_batch]].to(
                device=device, dtype=torch.long, non_blocking=True
            )
            out = model.model(input_ids=mb_ids, use_cache=False)
            loss = _chunked_ce_loss(out.last_hidden_state, model.lm_head.weight, mb_ids)
            (loss / grad_accum).backward()
            step_loss += loss.item() / grad_accum

        for opt in optimizers:
            opt.step()

        running_loss += step_loss
        running_n += 1

        is_eval = ((step + 1) % args.eval_every == 0) or (step + 1 == args.steps)
        if is_eval:
            if device.type == "cuda":
                torch.cuda.synchronize()
            elapsed = time.time() - t_train0
            ms_step = 1000.0 * elapsed / (step + 1)
            avg_train = running_loss / max(1, running_n)
            running_loss = 0.0
            running_n = 0

            vd = eval_ce_and_kl(model, val_dclm, batch_size=args.eval_batch_size, device=device)
            vc = eval_ce_and_kl(model, val_code, batch_size=args.eval_batch_size, device=device)
            vk = eval_ce_and_kl(
                model, kl_docs, batch_size=args.eval_batch_size, device=device, base_logp=base_kl_logp
            )
            bs = bilinear_stats(wrappers)
            wd = weight_drift_stats(wrappers, init_state)
            rec = {
                "step": step + 1,
                "tokens": (step + 1) * args.batch_size * int(train_dclm.shape[1]),
                "lr_mult": mult,
                "train_ce": avg_train,
                "val_dclm_ce": vd["ce"],
                "val_dclm_ce_skip": vd["ce_skip"],
                "d_val_dclm": vd["ce"] - base_dclm["ce"],
                "val_code_ce": vc["ce"],
                "d_val_code": vc["ce"] - base_code["ce"],
                "kl_vs_base": vk["kl_vs_base"],
                "ms_per_step": ms_step,
                **bs,
                **wd,
            }
            history.append(rec)
            print(
                f"step {step+1:4d}/{args.steps} ({rec['tokens']/1e6:5.2f}M tok, {ms_step:5.1f} ms/s, mult={mult:.3f}) | "
                f"tr={avg_train:.4f} | dclm={vd['ce']:.5f} ({rec['d_val_dclm']:+.5f}) | "
                f"code={vc['ce']:.5f} ({rec['d_val_code']:+.5f}) | kl={vk['kl_vs_base']:.5f} | "
                f"cosBI={bs['cos_B_I']:.4f} diagE={bs['diag_energy']:.4f} relI={bs['rel_diff_I']:.4f} | "
                f"dWq={wd['rel_dWq']:.4f} dWk={wd['rel_dWk']:.4f}"
            )

    out_dir = Path(args.out_dir) / args.name
    out_dir.mkdir(parents=True, exist_ok=True)
    summary = {
        "name": args.name,
        "mode": args.mode,
        "model": args.model,
        "lr": args.lr,
        "b_lr_mult": args.b_lr_mult,
        "conv_lr_mult": args.conv_lr_mult,
        "steps": args.steps,
        "ref_steps": args.ref_steps,
        "batch_size": args.batch_size,
        "seed": args.seed,
        "n_trainable": n_trainable,
        "base_dclm": base_dclm,
        "base_code": base_code,
        "final": history[-1],
        "history": history,
    }
    (out_dir / "metrics.json").write_text(json.dumps(summary, indent=2))

    if not args.no_save_ckpt:
        ckpt = {
            "config": {
                "model": args.model,
                "mode": args.mode,
                "use_bilinear": use_bilinear,
                "use_q_sink": use_q_sink,
                "lr": args.lr,
                "b_lr_mult": args.b_lr_mult,
                "steps": args.steps,
                "ref_steps": args.ref_steps,
                "batch_size": args.batch_size,
                "seed": args.seed,
            },
            "state": extract_bgdn_state(wrappers),
            "summary": summary["final"],
        }
        torch.save(ckpt, out_dir / "checkpoint.pt")
        print(f"saved {out_dir / 'checkpoint.pt'}")

    return summary


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True)
    ap.add_argument(
        "--mode",
        required=True,
        choices=["verify_only", "gdn_qk", "bgdn_b_only", "bgdn_qk", "bgdn_qk_sink"],
    )
    ap.add_argument("--model", default="allenai/olmicro-810m-base")
    ap.add_argument("--data", default="data/bgdn/olmicro-810m-base_T512_docs.pt")
    ap.add_argument("--out-dir", default="runs/olmicro-810m-base/bgdn")
    ap.add_argument("--steps", type=int, default=1000)
    ap.add_argument("--ref-steps", type=int, default=None)
    ap.add_argument("--batch-size", type=int, default=32)
    ap.add_argument("--micro-batch", type=int, default=8)
    ap.add_argument("--eval-batch-size", type=int, default=8)
    ap.add_argument("--n-kl-docs", type=int, default=64)
    ap.add_argument("--lr", type=float, default=3e-3)
    ap.add_argument("--b-lr-mult", type=float, default=1.0)
    ap.add_argument("--b-optim", choices=["normuonh", "nadam"], default="normuonh")
    ap.add_argument("--conv-lr-mult", type=float, default=1.0)
    ap.add_argument("--eval-every", type=int, default=100)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--device", default=None)
    ap.add_argument("--grad-ckpt", action="store_true")
    ap.add_argument("--verify-step0", action="store_true")
    ap.add_argument("--no-save-ckpt", action="store_true")
    args = ap.parse_args()
    run_experiment(args)


if __name__ == "__main__":
    main()
