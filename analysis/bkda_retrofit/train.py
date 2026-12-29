"""End-to-end LM uptraining for retrofitting bKDA (B_h + uniform-init vector alpha) into Olmicro GDN.

Supports strictly matched arms on identical token batches and optimizer schedules:
- ``bgdn_b_only``:       inserts B_h = I; trains B_h only (frozen scalar GDN alpha).
- ``bgdn_b_a``:          inserts B_h = I; trains B_h + scalar GDN (a_proj, dt_bias, A_log).
- ``kda_alpha_only``:    expands scalar alpha -> uniform vector alpha; trains f_proj + dt_bias + A_log (B_h = I frozen).
- ``bkda_b_alpha``:      inserts B_h = I + uniform vector alpha; trains B_h + f_proj + dt_bias + A_log.
- ``bkda_b_static``:     inserts B_h = I + static per-channel dt_bias (frozen scalar a_proj); trains B_h + dt_bias + A_log.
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

from .bkda import (
    BilinearKDAWrapper,
    bkda_param_stats,
    ensure_olmicro_compat,
    extract_bkda_state,
    install_bkda,
    restore_orig_decay,
    snapshot_orig_decay,
    unwrap_bkda,
)

ALL_MODES = ("bgdn_b_only", "bgdn_b_a", "kda_alpha_only", "bkda_b_alpha", "bkda_b_static")


def _sync(device: torch.device) -> None:
    if device.type == "cuda":
        torch.cuda.synchronize()
    elif device.type == "mps":
        torch.mps.synchronize()


def _chunked_ce_loss_and_backward(
    hidden: Tensor,
    lm_head_weight: Tensor,
    targets: Tensor,
    *,
    loss_scale: float = 1.0,
    chunk_tokens: int = 512,
) -> Tensor:
    """Exact FP32 next-token CE with true per-chunk backward (never retains >1 chunk of FP32 logits)."""
    h_slice = hidden[:, :-1, :]
    _B, _Tm1, D = h_slice.shape
    y_flat = targets[:, 1:].reshape(-1).long()
    n_tok = y_flat.numel()
    scale = float(loss_scale) / max(1, n_tok)

    h_det = h_slice.detach().reshape(-1, D).requires_grad_(True)
    total_loss = hidden.new_zeros((), dtype=torch.float32)
    for start in range(0, n_tok, chunk_tokens):
        end = min(start + chunk_tokens, n_tok)
        logits = F.linear(h_det[start:end], lm_head_weight).float()
        ce_sum = F.cross_entropy(logits, y_flat[start:end], reduction="sum")
        (ce_sum * scale).backward()
        total_loss = total_loss + ce_sum.detach()

    assert h_det.grad is not None
    h_slice.backward(h_det.grad.view_as(h_slice))
    return total_loss / max(1, n_tok)


@torch.inference_mode()
def eval_ce_and_kl_fast(
    model: torch.nn.Module,
    docs: Tensor,
    *,
    batch_size: int = 8,
    device: torch.device,
    base_hidden: Tensor | None = None,
    return_hidden_n: int = 0,
    skip: int = 16,
    chunk_len: int = 128,
) -> dict[str, float] | tuple[dict[str, float], Tensor]:
    """Single-pass FP32 next-token CE and exact FP32 KL via cached frozen-head base hidden states.

    Caches ``last_hidden_state`` (~67 MB for 64 docs) instead of FP16 log-probs (~6.5 GB),
    folds KL into the first ``len(base_hidden)`` docs of the single ``val_dclm`` pass, and
    keeps reductions on-device until a single end-of-eval sync.
    """
    model.eval()
    acc_dtype = torch.float32 if device.type == "mps" else torch.float64
    ce_all_sum = torch.zeros((), device=device, dtype=acc_dtype)
    ce_skip_sum = torch.zeros((), device=device, dtype=acc_dtype)
    kl_sum = torch.zeros((), device=device, dtype=acc_dtype)
    n_all = 0
    n_skip = 0
    n_kl = 0
    saved_h: list[Tensor] = []

    w_head = model.lm_head.weight
    n_kl_total = int(base_hidden.shape[0]) if base_hidden is not None else 0

    for start in range(0, len(docs), batch_size):
        end = min(start + batch_size, len(docs))
        ids = docs[start:end].to(device=device, dtype=torch.long, non_blocking=True)
        h = model.model(input_ids=ids, use_cache=False).last_hidden_state  # [B, T, D]
        B, T, _D = h.shape

        if return_hidden_n > 0 and start < return_hidden_n:
            take = min(end, return_hidden_n) - start
            saved_h.append(h[:take, :-1, :].detach().to(device="cpu"))

        kl_take = max(0, min(end, n_kl_total) - start)
        h0_batch = (
            base_hidden[start : start + kl_take].to(device=device, dtype=w_head.dtype, non_blocking=True)
            if kl_take > 0
            else None
        )

        for t0 in range(0, T - 1, chunk_len):
            t1 = min(t0 + chunk_len, T - 1)
            logits = F.linear(h[:, t0:t1, :], w_head).float()
            y = ids[:, t0 + 1 : t1 + 1]
            losses = F.cross_entropy(
                logits.reshape(-1, logits.shape[-1]), y.reshape(-1), reduction="none"
            ).view(B, t1 - t0)
            ce_all_sum += losses.sum(dtype=acc_dtype)
            n_all += losses.numel()
            if t1 > skip:
                s0 = max(0, skip - t0)
                sub = losses[:, s0:]
                ce_skip_sum += sub.sum(dtype=acc_dtype)
                n_skip += sub.numel()

                if h0_batch is not None:
                    lp = F.log_softmax(logits[:kl_take, s0:, :], dim=-1)
                    logits0 = F.linear(h0_batch[:, t0 + s0 : t1, :], w_head).float()
                    lp0 = F.log_softmax(logits0, dim=-1)
                    kl_tok = (lp0.exp() * (lp0 - lp)).sum(dim=-1)
                    kl_sum += kl_tok.sum(dtype=acc_dtype)
                    n_kl += kl_tok.numel()

    res = {
        "ce": float(ce_all_sum.item()) / max(1, n_all),
        "ce_skip": float(ce_skip_sum.item()) / max(1, n_skip),
    }
    if base_hidden is not None:
        res["kl_vs_base"] = float(kl_sum.item()) / max(1, n_kl)
    if return_hidden_n > 0:
        return res, torch.cat(saved_h, dim=0)
    return res


def compute_wrapped_base_reference(
    model: torch.nn.Module,
    val_dclm: Tensor,
    val_code: Tensor,
    *,
    n_kl_docs: int = 64,
    eval_batch_size: int = 8,
    device: torch.device,
) -> tuple[dict[str, float], dict[str, float], Tensor]:
    """Evaluate wrapped identity GDN baseline (use_bilinear=False, use_kda=False) for exact step-0 reference."""
    wrappers = install_bkda(model, use_bilinear=False, use_kda=False)
    try:
        base_dclm, base_hidden = eval_ce_and_kl_fast(
            model, val_dclm, batch_size=eval_batch_size, device=device, return_hidden_n=n_kl_docs
        )
        base_code = eval_ce_and_kl_fast(model, val_code, batch_size=eval_batch_size, device=device)
    finally:
        unwrap_bkda(model, wrappers)
    return base_dclm, base_code, base_hidden


def build_arm_optimizers(
    wrappers: dict[int, BilinearKDAWrapper],
    *,
    mode: str,
    b_lr: float,
    f_lr: float,
    bias_lr: float,
    f_optim: str = "normuon",
    device: torch.device,
    dtype: torch.dtype,
) -> tuple[list[torch.optim.Optimizer], int, dict[str, int]]:
    """Configure trainable parameters and FP32-master NorMuonH + NAdam optimizers for a retrofit arm."""
    b_matrices: list[torch.nn.Parameter] = []
    f_matrices: list[torch.nn.Parameter] = []
    nadam_params: list[torch.nn.Parameter] = []

    train_b = mode in ("bgdn_b_only", "bgdn_b_a", "bkda_b_alpha", "bkda_b_static")
    train_scalar_a = mode == "bgdn_b_a"
    train_f = mode in ("kda_alpha_only", "bkda_b_alpha")
    train_kda_bias = mode in ("kda_alpha_only", "bkda_b_alpha", "bkda_b_static")

    for l in sorted(wrappers):
        w = wrappers[l]
        if train_b and w.qk_bilinear is not None:
            w.qk_bilinear.requires_grad_(True)
            w.qk_bilinear.data = w.qk_bilinear.data.float()
            b_matrices.append(w.qk_bilinear)
        if train_scalar_a:
            w.orig.a_proj.weight.requires_grad_(True)
            w.orig.a_proj.weight.data = w.orig.a_proj.weight.data.float()
            f_matrices.append(w.orig.a_proj.weight)
            for p in (w.orig.dt_bias, w.orig.A_log):
                p.requires_grad_(True)
                p.data = p.data.float()
                nadam_params.append(p)
        if train_f and w.f_proj is not None:
            w.f_proj.weight.requires_grad_(True)
            w.f_proj.weight.data = w.f_proj.weight.data.float()
            f_matrices.append(w.f_proj.weight)
        if train_kda_bias:
            assert w.dt_bias is not None and w.A_log is not None
            for p in (w.dt_bias, w.A_log):
                p.requires_grad_(True)
                p.data = p.data.float()
                nadam_params.append(p)

    optimizers: list[torch.optim.Optimizer] = []
    muon_groups: list[dict] = []
    nadam_groups: list[dict] = []

    if b_matrices:
        muon_groups.append(
            {"params": b_matrices, "lr": b_lr, "stable_lr": b_lr, "rate_name": "normuonh_b", "hyperball": True}
        )
    if f_matrices:
        if f_optim == "nadam":
            nadam_groups.append({"params": f_matrices, "lr": f_lr, "stable_lr": f_lr, "rate_name": "nadam_f"})
        else:
            # Free-norm NorMuon matches sprout's FREE_CONTROL_GROUP for a_proj / f_proj.
            muon_groups.append(
                {
                    "params": f_matrices,
                    "lr": f_lr,
                    "stable_lr": f_lr,
                    "rate_name": "normuon_control",
                    "hyperball": False,
                }
            )
    if nadam_params:
        nadam_groups.append(
            {"params": nadam_params, "lr": bias_lr, "stable_lr": bias_lr, "rate_name": "nadam_gain"}
        )

    on_cuda = device.type == "cuda"
    if muon_groups:
        opt_m = NorMuonH(
            muon_groups,
            lr=b_lr if b_matrices else f_lr,
            compile=on_cuda,
            bf16_ns=on_cuda,
            momentum_dtype=torch.bfloat16 if on_cuda else torch.float32,
        )
        opt_m.materialize()
        optimizers.append(opt_m)
    if nadam_groups:
        opt_n = NAdam(nadam_groups, lr=bias_lr, compile=on_cuda)
        opt_n.materialize()
        optimizers.append(opt_n)

    # Keep A_log and dt_bias in FP32 for exact decay numerics; cast matrices to working dtype.
    for p in (*b_matrices, *f_matrices):
        p.data = p.data.to(dtype)

    counts = {
        "b_params": sum(p.numel() for p in b_matrices),
        "f_params": sum(p.numel() for p in f_matrices),
        "bias_params": sum(p.numel() for p in nadam_params),
    }
    total = sum(counts.values())
    return optimizers, total, counts


def train_bkda_arm(
    model: torch.nn.Module,
    val_dclm: Tensor,
    train_dclm: Tensor,
    val_code: Tensor,
    base_dclm: dict[str, float],
    base_code: dict[str, float],
    base_hidden: Tensor,
    *,
    name: str,
    mode: str,
    b_lr: float = 1e-3,
    f_lr: float = 5e-3,
    bias_lr: float = 3e-3,
    f_optim: str = "normuon",
    steps: int = 150,
    ref_steps: int | None = None,
    batch_size: int = 16,
    micro_batch: int = 4,
    eval_batch_size: int = 8,
    eval_every: int = 50,
    seed: int = 0,
    grad_ckpt: bool = False,
    device: torch.device,
    dtype: torch.dtype,
    model_id: str,
    out_dir: Path | None = None,
    save_ckpt: bool = True,
) -> dict:
    """Train one matched bKDA / GDN retrofit arm and restore original GDN modules afterward."""
    use_bilinear = mode in ("bgdn_b_only", "bgdn_b_a", "bkda_b_alpha", "bkda_b_static")
    use_kda = mode in ("kda_alpha_only", "bkda_b_alpha", "bkda_b_static")
    kda_static_only = mode == "bkda_b_static"

    orig_snap = snapshot_orig_decay(model)
    wrappers = install_bkda(
        model, use_bilinear=use_bilinear, use_kda=use_kda, kda_static_only=kda_static_only
    )
    optimizers: list[torch.optim.Optimizer] = []
    try:
        model.requires_grad_(False)
        if grad_ckpt:
            # use_reentrant=False is mandatory because frozen embed_tokens makes layer-0 input requires_grad=False.
            model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})

        optimizers, n_trainable, counts = build_arm_optimizers(
            wrappers,
            mode=mode,
            b_lr=b_lr,
            f_lr=f_lr,
            bias_lr=bias_lr,
            f_optim=f_optim,
            device=device,
            dtype=dtype,
        )

        assert batch_size % micro_batch == 0
        grad_accum = batch_size // micro_batch
        g_rng = torch.Generator().manual_seed(seed)
        n_train = len(train_dclm)
        needed = steps * batch_size
        perm_chunks = []
        while sum(len(c) for c in perm_chunks) < needed:
            perm_chunks.append(torch.randperm(n_train, generator=g_rng))
        doc_order = torch.cat(perm_chunks)[:needed]

        print(
            f"\n=== [{name}] mode={mode} | trainable={n_trainable:,} "
            f"(B={counts['b_params']:,}, f/a={counts['f_params']:,}, bias={counts['bias_params']:,}) | "
            f"b_lr={b_lr} f_lr={f_lr} ({f_optim}) bias_lr={bias_lr} | "
            f"steps={steps} B={batch_size} (mb={micro_batch}, grad_ckpt={grad_ckpt}, "
            f"{needed * int(train_dclm.shape[1]) / 1e6:.2f}M tok) ===",
            flush=True,
        )

        train_elapsed_s = 0.0
        history: list[dict] = []
        running_loss_t = torch.zeros((), device=device, dtype=torch.float32)
        running_n = 0

        schedule = WSDSchedule(total_steps=steps, ref_steps=ref_steps or steps)
        t_seg = time.time()
        for step in range(steps):
            mult = schedule.multiplier(step + 1)
            apply_schedule(optimizers, schedule, step + 1)
            for opt in optimizers:
                opt.zero_grad(set_to_none=True)

            model.train()
            step_ids = doc_order[step * batch_size : (step + 1) * batch_size]
            step_loss_t = torch.zeros((), device=device, dtype=torch.float32)
            for mb in range(grad_accum):
                mb_ids = train_dclm[step_ids[mb * micro_batch : (mb + 1) * micro_batch]].to(
                    device=device, dtype=torch.long, non_blocking=True
                )
                out = model.model(input_ids=mb_ids, use_cache=False)
                loss_val = _chunked_ce_loss_and_backward(
                    out.last_hidden_state,
                    model.lm_head.weight,
                    mb_ids,
                    loss_scale=1.0 / grad_accum,
                )
                step_loss_t = step_loss_t + loss_val / grad_accum

            for opt in optimizers:
                opt.step()

            running_loss_t = running_loss_t + step_loss_t
            running_n += 1

            if (step + 1) % eval_every == 0 or (step + 1) == steps:
                _sync(device)
                train_elapsed_s += time.time() - t_seg
                avg_tr = float(running_loss_t.item()) / max(1, running_n)
                running_loss_t.zero_()
                running_n = 0

                vd = eval_ce_and_kl_fast(
                    model, val_dclm, batch_size=eval_batch_size, device=device, base_hidden=base_hidden
                )
                vc = eval_ce_and_kl_fast(model, val_code, batch_size=eval_batch_size, device=device)
                ps = bkda_param_stats(wrappers)
                rec = {
                    "step": step + 1,
                    "tokens": (step + 1) * batch_size * int(train_dclm.shape[1]),
                    "lr_mult": mult,
                    "train_ce": avg_tr,
                    "val_dclm_ce": vd["ce"],
                    "val_dclm_ce_skip": vd["ce_skip"],
                    "d_val_dclm": vd["ce"] - base_dclm["ce"],
                    "val_code_ce": vc["ce"],
                    "d_val_code": vc["ce"] - base_code["ce"],
                    "kl_vs_base": vd["kl_vs_base"],
                    "train_s": train_elapsed_s,
                    "ms_per_step": 1000.0 * train_elapsed_s / (step + 1),
                    **ps,
                }
                history.append(rec)
                print(
                    f"  step {step+1:4d}/{steps} ({rec['tokens']/1e6:4.2f}M tok, {train_elapsed_s:5.1f}s tr, "
                    f"{rec['ms_per_step']:6.1f} ms/s, mult={mult:.3f}) | "
                    f"tr={avg_tr:.4f} | dclm={vd['ce']:.5f} ({rec['d_val_dclm']:+.5f}) | "
                    f"code={vc['ce']:.5f} ({rec['d_val_code']:+.5f}) | kl={vd['kl_vs_base']:.5f} | "
                    f"cosBI={ps['cos_B_I']:.4f} fDiff={ps['f_rel_diff']:.4f} fSprd={ps['f_ch_spread']:.4f} "
                    f"dtStd={ps['dt_ch_std']:.4f}",
                    flush=True,
                )
                t_seg = time.time()

        summary = {
            "name": name,
            "mode": mode,
            "model": model_id,
            "b_lr": b_lr,
            "f_lr": f_lr,
            "bias_lr": bias_lr,
            "f_optim": f_optim,
            "steps": steps,
            "ref_steps": ref_steps or steps,
            "batch_size": batch_size,
            "micro_batch": micro_batch,
            "grad_ckpt": grad_ckpt,
            "seed": seed,
            "n_trainable": n_trainable,
            "param_counts": counts,
            "base_dclm": base_dclm,
            "base_code": base_code,
            "final": history[-1],
            "history": history,
        }

        if out_dir is not None:
            out_dir.mkdir(parents=True, exist_ok=True)
            (out_dir / "metrics.json").write_text(json.dumps(summary, indent=2))
            if save_ckpt:
                ckpt = {
                    "config": {
                        "model": model_id,
                        "mode": mode,
                        "use_bilinear": use_bilinear,
                        "use_kda": use_kda,
                        "kda_static_only": kda_static_only,
                        "b_lr": b_lr,
                        "f_lr": f_lr,
                        "bias_lr": bias_lr,
                        "f_optim": f_optim,
                        "steps": steps,
                        "batch_size": batch_size,
                        "seed": seed,
                    },
                    "state": extract_bkda_state(wrappers),
                    "summary": history[-1],
                }
                torch.save(ckpt, out_dir / "checkpoint.pt")
                print(f"  saved {out_dir / 'checkpoint.pt'}", flush=True)

        return summary
    finally:
        if grad_ckpt:
            model.gradient_checkpointing_disable()
        restore_orig_decay(model, orig_snap)
        unwrap_bkda(model, wrappers)
        optimizers.clear()
        del wrappers
        if device.type == "mps":
            torch.mps.empty_cache()
        elif device.type == "cuda":
            torch.cuda.empty_cache()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True)
    ap.add_argument("--mode", required=True, choices=ALL_MODES)
    ap.add_argument("--model", default="allenai/olmicro-810m-base")
    ap.add_argument("--data", default="data/bgdn/olmicro-810m-base_T512_docs.pt")
    ap.add_argument("--out-dir", default="runs/olmicro-810m-base/bkda")
    ap.add_argument("--steps", type=int, default=150)
    ap.add_argument("--ref-steps", type=int, default=None)
    ap.add_argument("--batch-size", type=int, default=16)
    ap.add_argument("--micro-batch", type=int, default=4)
    ap.add_argument("--eval-batch-size", type=int, default=8)
    ap.add_argument("--n-kl-docs", type=int, default=64)
    ap.add_argument("--b-lr", type=float, default=1e-3)
    ap.add_argument("--f-lr", type=float, default=5e-3)
    ap.add_argument("--bias-lr", type=float, default=3e-3)
    ap.add_argument("--f-optim", choices=["normuon", "nadam"], default="normuon")
    ap.add_argument("--eval-every", type=int, default=50)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--grad-ckpt", action="store_true")
    ap.add_argument("--device", default=None)
    ap.add_argument("--no-save-ckpt", action="store_true")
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
    base_dclm, base_code, base_hidden = compute_wrapped_base_reference(
        model,
        val_dclm,
        val_code,
        n_kl_docs=args.n_kl_docs,
        eval_batch_size=args.eval_batch_size,
        device=device,
    )
    print(f"[base] val_dclm={base_dclm['ce']:.5f} (skip={base_dclm['ce_skip']:.5f}) | val_code={base_code['ce']:.5f}")

    train_bkda_arm(
        model,
        val_dclm,
        train_dclm,
        val_code,
        base_dclm,
        base_code,
        base_hidden,
        name=args.name,
        mode=args.mode,
        b_lr=args.b_lr,
        f_lr=args.f_lr,
        bias_lr=args.bias_lr,
        f_optim=args.f_optim,
        steps=args.steps,
        ref_steps=args.ref_steps,
        batch_size=args.batch_size,
        micro_batch=args.micro_batch,
        eval_batch_size=args.eval_batch_size,
        eval_every=args.eval_every,
        seed=args.seed,
        grad_ckpt=args.grad_ckpt,
        device=device,
        dtype=dtype,
        model_id=args.model,
        out_dir=Path(args.out_dir) / args.name,
        save_ckpt=not args.no_save_ckpt,
    )


if __name__ == "__main__":
    main()
