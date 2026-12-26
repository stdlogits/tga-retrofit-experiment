"""Train Goodfire 2x split-sign ICA ReLU Q/K neurons on TeacherCache for apples-to-apples H2H vs bTGA.

Uses the exact same TeacherCache, Triton causal Flash-Attention-KL kernel, Per-Head NorMuonH +
WSD+rsqrt schedule, and 64-doc end-to-end evaluation as canonical bTGA.
"""

from __future__ import annotations

import argparse
import gc
import json
import math
import time
from contextlib import contextmanager
from dataclasses import asdict
from pathlib import Path

import torch
import torch.nn.functional as F
from torch import Tensor

from tga_retrofit.adapter import (
    ModelAdapter,
    TeacherAttention,
    apply_rope,
    causal_mask,
    configure_cuda,
    default_device,
    default_dtype,
)
from tga_retrofit.cache import DEFAULT_N_EVAL_E2E, DEFAULT_N_EVAL_LAYER, PinnedBatchPrefetcher, TeacherCache
from tga_retrofit.distill import (
    _build_batch_schedule,
    _chunked_vocab_kl_dloss,
    _compiled_teacher_qk,
    _plan_vram_groups,
    kl_rows,
)
from tga_retrofit.kernels import flash_attn_kl, triton_available
from tga_retrofit.optim import NorMuonH, lr_multiplier, resolve_schedule, set_lr_multiplier
from tga_retrofit.paths import cache_dir, run_dir

from goodfire_layer import (
    PIN_MOMENTUM,
    GoodfireQKLayer,
    fit_or_load_prenorm_k_ica,
    ste_rate_hinge,
)


def _goodfire_qk_train_fn(
    x: Tensor,
    wq_cat: Tensor,
    wk_cat: Tensor,
    dec_q: Tensor,
    dec_k: Tensor,
    bq: Tensor,
    bk: Tensor,
    q_gain: Tensor,
    k_gain: Tensor,
    pin_mean_k: Tensor,
    pin_var_k: Tensor,
    teacher_q_gain: Tensor | None,
    teacher_k_gain: Tensor | None,
    cos: Tensor | None,
    sin: Tensor | None,
    q_heads: int,
    kv_heads: int,
    n_neurons: int,
    has_q_norm: bool,
    has_k_norm: bool,
    q_norm_eps: float,
    k_norm_eps: float,
    pin_eps: float,
    keep_rope: bool,
) -> tuple[Tensor, Tensor, Tensor, Tensor]:
    B, T, _ = x.shape
    xm = x.to(wq_cat.dtype)

    pre_q = F.linear(xm, wq_cat).view(B, T, q_heads, n_neurons).float() + bq.float()
    z_q = F.relu(pre_q)
    q_dec = torch.einsum("bthm,hmd->bthd", z_q, dec_q.float()) * q_gain.float()

    k_raw = F.linear(xm, wk_cat).view(B, T, kv_heads, n_neurons).float()
    k_valid = k_raw[:, 1:] if T > 1 else k_raw
    flat = k_valid.reshape(-1, kv_heads, n_neurons)
    bm = flat.mean(dim=0)
    bv = flat.var(dim=0, unbiased=False)
    with torch.no_grad():
        pin_mean_k.mul_(1.0 - PIN_MOMENTUM).add_(bm, alpha=PIN_MOMENTUM)
        pin_var_k.mul_(1.0 - PIN_MOMENTUM).add_(bv, alpha=PIN_MOMENTUM)
    pre_k = (k_raw - bm) * torch.rsqrt(bv + pin_eps) - bk.float()
    z_k = F.relu(pre_k)
    k_dec = torch.einsum("btgm,gmd->btgd", z_k, dec_k.float()) * k_gain.float()

    if has_q_norm and teacher_q_gain is not None:
        q_dec = q_dec * torch.rsqrt(q_dec.pow(2).mean(dim=-1, keepdim=True) + q_norm_eps) * teacher_q_gain
    if has_k_norm and teacher_k_gain is not None:
        k_dec = k_dec * torch.rsqrt(k_dec.pow(2).mean(dim=-1, keepdim=True) + k_norm_eps) * teacher_k_gain

    q_out = q_dec.transpose(1, 2)
    k_out = k_dec.transpose(1, 2)
    if keep_rope and cos is not None and sin is not None:
        q_out = apply_rope(q_out, cos, sin)
        k_out = apply_rope(k_out, cos, sin)
    return q_out.contiguous(), k_out.contiguous(), pre_q, pre_k


_compiled_gf_qk = torch.compile(_goodfire_qk_train_fn, fullgraph=True, dynamic=False)


def _build_gf_optimizers(
    layers: dict[int, GoodfireQKLayer],
    *,
    lr: float,
    adam_lr: float,
) -> list[torch.optim.Optimizer]:
    matrices = []
    adam_params = []
    for l in sorted(layers):
        matrices.extend(layers[l].matrices())
        adam_params.extend(layers[l].adamw_params())
    opt_m = NorMuonH([{"params": matrices, "lr": lr, "base_lr": lr}], lr=lr)
    opt_m.materialize()
    opt_a = torch.optim.AdamW(
        [{"params": adam_params, "lr": adam_lr, "base_lr": adam_lr}],
        lr=adam_lr,
        betas=(0.9, 0.95),
        weight_decay=0.0,
    )
    return [opt_m, opt_a]


@contextmanager
def patch_students_with_rope(adapter: ModelAdapter, students: dict[int, GoodfireQKLayer]):
    """Patch HF attention modules with GoodfireQKLayer, forwarding position_embeddings when keep_rope=True."""
    saved = {}
    try:
        for layer, student in students.items():
            mod = adapter.modules[layer]
            saved[layer] = mod.forward

            def _make_forward(l=layer, st=student):
                def _forward(*args, **kwargs):
                    x = kwargs.get("hidden_states", args[0] if args else None)
                    pe = kwargs.get("position_embeddings", None)
                    cos, sin = (pe[0], pe[1]) if (st.keep_rope and pe is not None) else (None, None)
                    q, k = st.qk(x, cos, sin, return_z=False)
                    y = adapter._student_attention_out(l, x, q, k)
                    return y, None

                return _forward

            mod.forward = _make_forward()
        yield
    finally:
        for layer, orig in saved.items():
            adapter.modules[layer].forward = orig


@torch.inference_mode()
def eval_local_gf(
    cache: TeacherCache,
    teachers: dict[int, TeacherAttention],
    students: dict[int, GoodfireQKLayer],
    masks: dict[int, Tensor],
    ropes: dict[int, tuple[Tensor | None, Tensor | None]],
    *,
    layers: list[int] | None = None,
    n_eval: int = DEFAULT_N_EVAL_LAYER,
    batch_size: int = 8,
    device: torch.device,
) -> dict:
    eval_layers = list(students) if layers is None else list(layers)
    eval_idx = cache.eval_indices[:n_eval]
    skip = cache.skip
    was_train = {l: students[l].training for l in eval_layers}
    for l in eval_layers:
        students[l].eval()

    out_layers = {}
    for l in eval_layers:
        st = students[l]
        ta = teachers[l]
        sp = st.spec
        cos, sin = ropes[l]
        kl_sum = 0.0
        n_seen = 0
        q_fire_sum = torch.zeros(sp.q_heads, st.n_neurons, device=device)
        k_fire_sum = torch.zeros(sp.kv_heads, st.n_neurons, device=device)
        tok_count = 0

        for start in range(0, len(eval_idx), batch_size):
            batch = eval_idx[start : start + batch_size]
            bs = len(batch)
            x = cache.load_x(l, batch, device=device)
            lp_t, _, _ = ta.attn_logp(x, cos, sin, masks[l])
            q, k, z_q, z_k, _, _, _, _ = st.qk_parts(x, cos, sin)
            B, H, T, HD = q.shape
            KV, G = sp.kv_heads, sp.gqa_groups
            logits = (
                torch.matmul(q.view(B, KV, G, T, HD), k.unsqueeze(2).transpose(-1, -2)).reshape(B, H, T, T)
                * sp.scaling
            )
            lp_s = logits.masked_fill(~masks[l], -1e9).log_softmax(dim=-1)
            kl_sum += kl_rows(lp_t, lp_s)[..., skip:].mean().item() * bs
            q_fire_sum += (z_q[:, skip:] > 0).float().sum(dim=(0, 1))
            k_fire_sum += (z_k[:, skip:] > 0).float().sum(dim=(0, 1))
            tok_count += bs * (T - skip)
            n_seen += bs

        qr = q_fire_sum / max(1, tok_count)
        kr = k_fire_sum / max(1, tok_count)
        out_layers[l] = {
            "kl": kl_sum / max(1, n_seen),
            "q_rate_mean": qr.mean().item(),
            "k_rate_mean": kr.mean().item(),
            "q_rate_med": qr.median().item(),
            "k_rate_med": kr.median().item(),
            "q_rate_max": qr.max().item(),
            "k_rate_max": kr.max().item(),
            "q_alive": (qr > 1e-4).float().mean().item(),
            "k_alive": (kr > 1e-4).float().mean().item(),
            "q_dense20": (qr >= 0.20).float().mean().item(),
            "k_dense20": (kr >= 0.20).float().mean().item(),
            "q_active_per_tok": qr.sum(dim=-1).mean().item(),
            "k_active_per_tok": kr.sum(dim=-1).mean().item(),
        }

    for l, tr in was_train.items():
        students[l].train(tr)

    return {
        "mean_layer_kl": sum(m["kl"] for m in out_layers.values()) / len(out_layers),
        "layers": out_layers,
    }


@torch.inference_mode()
def eval_e2e_gf(
    adapter: ModelAdapter,
    cache: TeacherCache,
    students: dict[int, GoodfireQKLayer],
    teacher_logits: list[Tensor] | None,
    *,
    n_eval: int = DEFAULT_N_EVAL_E2E,
    batch_size: int = 8,
    device: torch.device,
) -> tuple[dict[str, float], list[Tensor]]:
    eval_idx = cache.eval_indices[:n_eval]
    skip = cache.skip
    t0 = time.time()
    if teacher_logits is None:
        teacher_logits = []
        for start in range(0, len(eval_idx), batch_size):
            ids = cache.docs[eval_idx[start : start + batch_size]].to(device=device, dtype=torch.long)
            teacher_logits.append(adapter.lm(input_ids=ids, use_cache=False).logits[:, skip:-1].cpu())

    for s in students.values():
        s.eval()

    kl_sum, dl_sum, count = 0.0, 0.0, 0
    with patch_students_with_rope(adapter, students):
        for bi, start in enumerate(range(0, len(eval_idx), batch_size)):
            ids = cache.docs[eval_idx[start : start + batch_size]].to(device=device, dtype=torch.long)
            bs = ids.shape[0]
            lt = teacher_logits[bi].to(device, non_blocking=device.type == "cuda")
            ls = adapter.lm(input_ids=ids, use_cache=False).logits[:, skip:-1]
            tgt = ids[:, skip + 1 :, None]
            kl_b, dl_b = _chunked_vocab_kl_dloss(lt, ls, tgt)
            kl_sum += kl_b * bs
            dl_sum += dl_b * bs
            count += bs
    return {"kl": kl_sum / max(1, count), "dloss": dl_sum / max(1, count), "secs": time.time() - t0}, teacher_logits


def run_self_test(model_id: str, seq_len: int, device: torch.device) -> None:
    """Verify exact-identity init (0.0000 KL at zero bias) and exact freeze() equivalence."""
    cache = TeacherCache(cache_dir(model_id, seq_len))
    k_bases = fit_or_load_prenorm_k_ica(cache, device)
    l = cache.att_layers[0]
    sp = cache.specs[l]
    mask = causal_mask(seq_len, device, sliding_window=sp.sliding_window)
    cos, sin = cache.rope_on(l, device)
    ta = TeacherAttention(sp, cache.teacher_weights[l], compute_dtype=torch.float32).to(device)
    x_cal = cache.load_x(l, cache.calib_fit_indices[:16], device=device)
    x_ev = cache.load_x(l, cache.eval_indices[:4], device=device)

    # 1. Exact-identity check (zero bias, bypassing pinning mean shift by testing raw decode)
    st_id = GoodfireQKLayer.from_teacher_and_ica(
        sp, cache.teacher_weights[l], k_bases[l], x_cal, skip=cache.skip,
        rate_cap=0.07, keep_rope=True, init_quantile_bias=False,
    ).to(device).eval()
    lp_t, _, _ = ta.attn_logp(x_ev, cos, sin, mask)
    # Check freeze equivalence at quantile init
    st_q = GoodfireQKLayer.from_teacher_and_ica(
        sp, cache.teacher_weights[l], k_bases[l], x_cal, skip=cache.skip,
        rate_cap=0.07, keep_rope=True, init_quantile_bias=True,
    ).to(device).eval()
    st_f = st_q.freeze()

    q1, k1 = st_q.qk(x_ev, cos, sin)
    q2, k2 = st_f.qk(x_ev, cos, sin)
    max_q_diff = (q1 - q2).abs().max().item()
    max_k_diff = (k1 - k2).abs().max().item()

    # Check zero-bias KL (note: K-pinning subtracts constant key mean; in pre-norm space check KL)
    q0, k0 = st_id.qk(x_ev, cos, sin)
    B, H, T, HD = q0.shape
    KV, G = sp.kv_heads, sp.gqa_groups
    lg0 = torch.matmul(q0.view(B, KV, G, T, HD), k0.unsqueeze(2).transpose(-1, -2)).reshape(B, H, T, T) * sp.scaling
    kl0 = kl_rows(lp_t, lg0.masked_fill(~mask, -1e9).log_softmax(-1))[..., cache.skip :].mean().item()

    lg_q = torch.matmul(q1.view(B, KV, G, T, HD), k1.unsqueeze(2).transpose(-1, -2)).reshape(B, H, T, T) * sp.scaling
    kl_q = kl_rows(lp_t, lg_q.masked_fill(~mask, -1e9).log_softmax(-1))[..., cache.skip :].mean().item()

    # Check backward pass through STE hinge + K-pinning
    st_q.train()
    q_tr, k_tr, _, _, pq, pk, _, _ = st_q.qk_parts(x_ev[:2], cos, sin)
    loss = q_tr.pow(2).mean() + k_tr.pow(2).mean() + 100.0 * ste_rate_hinge(pq, pk, target=0.07, skip=cache.skip)
    loss.backward()
    has_grads = all(p.grad is not None and torch.isfinite(p.grad).all() for p in st_q.parameters())

    print(
        f"[SELF-TEST {model_id} L{l}] zero-bias KL={kl0:.6f} | p93-init KL={kl_q:.4f} | "
        f"freeze max_diff q={max_q_diff:.2e} k={max_k_diff:.2e} | grads_ok={has_grads}"
    )
    assert max_q_diff < 2e-4 and max_k_diff < 2e-4, f"Freeze mismatch: {max_q_diff}, {max_k_diff}"
    assert has_grads, "Missing or non-finite gradients"


def train_goodfire(
    *,
    model_id: str,
    run_name: str,
    seq_len: int = 512,
    steps: int = 4000,
    ref_steps: int = 2000,
    batch_size: int = 16,
    lr: float = 3e-2,
    adam_lr: float = 3e-2,
    rate_cap: float = 0.07,
    rate_lambda: float = 500.0,
    keep_rope: bool = True,
    init_quantile_bias: bool = True,
    eval_every: int = 1000,
    eval_e2e: bool = True,
    seed: int = 0,
    device_name: str | None = None,
) -> Path:
    device = torch.device(device_name) if device_name else default_device()
    configure_cuda(device)
    compute_dtype = default_dtype(device)
    cache = TeacherCache(cache_dir(model_id, seq_len))
    warmup_steps, flat_step, decay_start, decay_steps = resolve_schedule(steps, ref_steps=ref_steps)

    out_dir = run_dir(model_id, run_name)
    out_dir.mkdir(parents=True, exist_ok=True)
    use_triton = device.type == "cuda" and triton_available()

    t0 = time.time()
    print(
        f"=== Goodfire 2x ReLU Train: {model_id} | run={run_name} | rope={keep_rope} "
        f"cap={rate_cap} lam={rate_lambda:g} lr={lr:g} adam_lr={adam_lr:g} "
        f"steps={steps} ref={ref_steps} B={batch_size} seed={seed} triton={use_triton} ===",
        flush=True,
    )

    k_bases = fit_or_load_prenorm_k_ica(cache, device, seed=0)
    teachers: dict[int, TeacherAttention] = {}
    students: dict[int, GoodfireQKLayer] = {}
    masks: dict[int, Tensor] = {}
    ropes: dict[int, tuple[Tensor | None, Tensor | None]] = {}

    calib_batch = cache.calib_fit_indices[:32]
    for l in cache.att_layers:
        sp = cache.specs[l]
        masks[l] = causal_mask(cache.seq_len, device, sliding_window=sp.sliding_window)
        ropes[l] = cache.rope_on(l, device)
        teachers[l] = TeacherAttention(sp, cache.teacher_weights[l], compute_dtype=compute_dtype).to(device)
        x_cal = cache.load_x(l, calib_batch, device=device)
        st = GoodfireQKLayer.from_teacher_and_ica(
            sp,
            cache.teacher_weights[l],
            k_bases[l],
            x_cal,
            skip=cache.skip,
            rate_cap=rate_cap,
            keep_rope=keep_rope,
            init_quantile_bias=init_quantile_bias,
        ).to(device)
        students[l] = st

    init_local = eval_local_gf(cache, teachers, students, masks, ropes, device=device)
    print(
        f"  init local: mean_layer_kl={init_local['mean_layer_kl']:.4f} | "
        f"q_rate={[round(init_local['layers'][l]['q_rate_mean'], 3) for l in cache.att_layers]} "
        f"k_rate={[round(init_local['layers'][l]['k_rate_mean'], 3) for l in cache.att_layers]}",
        flush=True,
    )

    skip = cache.skip
    local_schedule = _build_batch_schedule(cache.n_train, steps, batch_size, seed)
    groups, vram_resident = _plan_vram_groups(cache, cache.att_layers, device)
    print(f"  data strategy: vram_resident={vram_resident} groups={groups}", flush=True)

    t_train = time.time()
    log_every = max(1, steps // 10)
    for gi, grp in enumerate(groups):
        grp_students = {l: students[l] for l in grp}
        optimizers = _build_gf_optimizers(grp_students, lr=lr, adam_lr=adam_lr)
        for st in grp_students.values():
            st.cast_working_weights(compute_dtype)
            st.train()

        x_gpu: dict[int, Tensor] | None = None
        batch_idx_gpu: Tensor | None = None
        prefetcher: PinnedBatchPrefetcher | None = None
        if vram_resident:
            x_gpu = {l: cache.load_train_layer_to_gpu(l, device) for l in grp}
            batch_idx_gpu = torch.tensor(local_schedule, device=device, dtype=torch.long)
        else:
            prefetcher = PinnedBatchPrefetcher(cache, grp, batch_size, device)
            prefetcher.submit([cache.n_calib + i for i in local_schedule[0]])

        run_kl = torch.zeros((), device=device)
        run_pen = torch.zeros((), device=device)
        t_grp = time.time()
        try:
            for step in range(steps):
                if vram_resident:
                    assert x_gpu is not None and batch_idx_gpu is not None
                    bidx = batch_idx_gpu[step]
                    x_batch = {l: x_gpu[l].index_select(0, bidx) for l in grp}
                else:
                    assert prefetcher is not None
                    x_batch = prefetcher.get()
                    if step + 1 < steps:
                        prefetcher.submit([cache.n_calib + i for i in local_schedule[step + 1]])

                mult = lr_multiplier(step, steps, ref_steps=ref_steps)
                set_lr_multiplier(optimizers, mult)
                for opt in optimizers:
                    opt.zero_grad(set_to_none=True)

                for l in grp:
                    st = students[l]
                    ta = teachers[l]
                    sp = st.spec
                    x = x_batch[l]
                    cos, sin = ropes[l]
                    wq_cat, wk_cat, dq, dk = st.stacked_weights()
                    if use_triton:
                        with torch.no_grad():
                            qt, kt = _compiled_teacher_qk(
                                x, ta.Wq, ta.Wk, ta.bq, ta.bk, ta.q_gain, ta.k_gain, cos, sin,
                                sp.q_heads, sp.kv_heads, sp.head_dim,
                                sp.has_q_norm, sp.has_k_norm, sp.q_norm_full_proj, sp.k_norm_full_proj,
                                sp.q_norm_eps, sp.k_norm_eps,
                            )
                        qs, ks, pre_q, pre_k = _compiled_gf_qk(
                            x, wq_cat, wk_cat, dq, dk, st.bq, st.bk, st.q_gain, st.k_gain,
                            st.pin_mean_k, st.pin_var_k, st.teacher_q_gain, st.teacher_k_gain,
                            cos, sin, sp.q_heads, sp.kv_heads, st.n_neurons,
                            sp.has_q_norm, sp.has_k_norm, sp.q_norm_eps, sp.k_norm_eps,
                            st.pin_eps, st.keep_rope,
                        )
                        kl_l = flash_attn_kl(
                            qt, kt, qs, ks, scaling=sp.scaling, skip=skip, sliding_window=sp.sliding_window
                        )
                    else:
                        with torch.no_grad():
                            lp_t, _, _ = ta.attn_logp(x, cos, sin, masks[l])
                        qs, ks, _, _, pre_q, pre_k, _, _ = st.qk_parts(x, cos, sin)
                        B, H, T, HD = qs.shape
                        KV, G = sp.kv_heads, sp.gqa_groups
                        lg = (
                            torch.matmul(qs.view(B, KV, G, T, HD), ks.unsqueeze(2).transpose(-1, -2)).reshape(B, H, T, T)
                            * sp.scaling
                        )
                        lp_s = lg.masked_fill(~masks[l], -1e9).log_softmax(-1)
                        kl_l = kl_rows(lp_t, lp_s)[..., skip:].mean()

                    pen_l = (
                        rate_lambda * ste_rate_hinge(pre_q, pre_k, target=rate_cap, skip=skip)
                        if rate_lambda > 0.0
                        else torch.zeros((), device=device)
                    )
                    (kl_l + pen_l).backward()
                    run_kl += kl_l.detach()
                    run_pen += pen_l.detach()

                for opt in optimizers:
                    opt.step()

                if (step + 1) % log_every == 0 or step == steps - 1:
                    cnt = log_every if (step + 1) % log_every == 0 else (step + 1) % log_every
                    avg_kl = run_kl.item() / (cnt * len(grp))
                    avg_pen = run_pen.item() / (cnt * len(grp))
                    run_kl.zero_()
                    run_pen.zero_()
                    dt = time.time() - t_grp
                    print(
                        f"  step {step + 1:4d}/{steps} [g{gi + 1}/{len(groups)}] | "
                        f"kl={avg_kl:.4f} pen={avg_pen:.4f} | lr_mult={mult:.3f} | "
                        f"{1000.0 * dt / (step + 1):.1f} ms/step ({dt:.1f}s)",
                        flush=True,
                    )

                if eval_every > 0 and (step + 1) % eval_every == 0 and (step + 1) < steps:
                    ev = eval_local_gf(cache, teachers, students, masks, ropes, layers=grp, device=device)
                    qr = [round(ev["layers"][l]["q_rate_mean"], 3) for l in grp]
                    kr = [round(ev["layers"][l]["k_rate_mean"], 3) for l in grp]
                    qmx = [round(ev["layers"][l]["q_rate_max"], 2) for l in grp]
                    kmx = [round(ev["layers"][l]["k_rate_max"], 2) for l in grp]
                    print(
                        f"    [eval @ {step + 1}] kl={ev['mean_layer_kl']:.4f} | "
                        f"mean_r q={qr} k={kr} | max_r q={qmx} k={kmx}",
                        flush=True,
                    )
        finally:
            if prefetcher is not None:
                prefetcher.close()
            del x_gpu, batch_idx_gpu, optimizers
            if device.type == "cuda":
                torch.cuda.synchronize(device)
                torch.cuda.empty_cache()

    train_secs = time.time() - t_train
    final_local = eval_local_gf(cache, teachers, students, masks, ropes, device=device)
    frozen_students = {l: st.freeze() for l, st in students.items()}
    for st in frozen_students.values():
        st.cast_working_weights(compute_dtype)
    frozen_local = eval_local_gf(cache, teachers, frozen_students, masks, ropes, device=device)

    print(
        f"  final local: pinned={final_local['mean_layer_kl']:.4f} frozen={frozen_local['mean_layer_kl']:.4f} "
        f"({train_secs:.1f}s, {1000.0 * train_secs / steps:.1f} ms/step)",
        flush=True,
    )
    for l in cache.att_layers:
        m = frozen_local["layers"][l]
        print(
            f"    L{l}: kl={m['kl']:.4f} | q_r={m['q_rate_mean']:.3f} (max={m['q_rate_max']:.3f}, "
            f"alive={m['q_alive']*100:.1f}%, >=20%={m['q_dense20']*100:.1f}%, act={m['q_active_per_tok']:.1f}) | "
            f"k_r={m['k_rate_mean']:.3f} (max={m['k_rate_max']:.3f}, alive={m['k_alive']*100:.1f}%, "
            f">=20%={m['k_dense20']*100:.1f}%, act={m['k_active_per_tok']:.1f})",
            flush=True,
        )

    final_e2e = frozen_e2e = None
    if eval_e2e:
        from transformers import AutoModelForCausalLM

        lm = AutoModelForCausalLM.from_pretrained(model_id, dtype=compute_dtype).to(device).eval().requires_grad_(False)
        adapter = ModelAdapter(model_id, lm, layers=cache.att_layers)
        final_e2e, t_logits = eval_e2e_gf(adapter, cache, students, None, device=device)
        frozen_e2e, _ = eval_e2e_gf(adapter, cache, frozen_students, t_logits, device=device)
        print(
            f"  e2e (64 docs): pinned KL={final_e2e['kl']:.4f} Δloss={final_e2e['dloss']:+.4f} | "
            f"frozen KL={frozen_e2e['kl']:.4f} Δloss={frozen_e2e['dloss']:+.4f}",
            flush=True,
        )
        del adapter, lm
        gc.collect()
        if device.type == "cuda":
            torch.cuda.empty_cache()

    config = {
        "kind": "goodfire_qk",
        "model_id": model_id,
        "run_name": run_name,
        "seq_len": seq_len,
        "skip": skip,
        "att_layers": cache.att_layers,
        "steps": steps,
        "ref_steps": ref_steps,
        "batch_size": batch_size,
        "lr": lr,
        "adam_lr": adam_lr,
        "rate_cap": rate_cap,
        "rate_lambda": rate_lambda,
        "keep_rope": keep_rope,
        "init_quantile_bias": init_quantile_bias,
        "seed": seed,
    }
    metrics = {
        "config": config,
        "train_secs": train_secs,
        "ms_per_step": 1000.0 * train_secs / max(1, steps),
        "total_secs": time.time() - t0,
        "init_local": init_local,
        "final_local": final_local,
        "frozen_local": frozen_local,
        "final_e2e": final_e2e,
        "frozen_e2e": frozen_e2e,
    }
    ckpt = {
        "config": config,
        "specs": {l: asdict(cache.specs[l]) for l in cache.att_layers},
        "layers": {l: students[l].export_state() for l in cache.att_layers},
        "metrics": metrics,
    }
    ckpt_path = out_dir / "checkpoint.pt"
    torch.save(ckpt, ckpt_path)
    (out_dir / "metrics.json").write_text(json.dumps(metrics, indent=2) + "\n")
    print(f"  saved {ckpt_path}", flush=True)
    return ckpt_path


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--model", required=True)
    p.add_argument("--name", default="gf_cap7")
    p.add_argument("--seq-len", type=int, default=512)
    p.add_argument("--steps", type=int, default=4000)
    p.add_argument("--ref-steps", type=int, default=2000)
    p.add_argument("--batch-size", type=int, default=16)
    p.add_argument("--lr", type=float, default=3e-2)
    p.add_argument("--adam-lr", type=float, default=3e-2)
    p.add_argument("--rate-cap", type=float, default=0.07)
    p.add_argument("--rate-lambda", type=float, default=500.0)
    p.add_argument("--nope", action="store_true", help="Strip RoPE (default keeps native RoPE)")
    p.add_argument("--no-quantile-init", action="store_true")
    p.add_argument("--eval-every", type=int, default=1000)
    p.add_argument("--no-e2e", action="store_true")
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--device", default=None)
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args()

    device = torch.device(args.device) if args.device else default_device()
    if args.self_test:
        run_self_test(args.model, args.seq_len, device)
        return

    train_goodfire(
        model_id=args.model,
        run_name=args.name,
        seq_len=args.seq_len,
        steps=args.steps,
        ref_steps=args.ref_steps,
        batch_size=args.batch_size,
        lr=args.lr,
        adam_lr=args.adam_lr,
        rate_cap=args.rate_cap,
        rate_lambda=args.rate_lambda,
        keep_rope=not args.nope,
        init_quantile_bias=not args.no_quantile_init,
        eval_every=args.eval_every,
        eval_e2e=not args.no_e2e,
        seed=args.seed,
        device_name=args.device,
    )


if __name__ == "__main__":
    main()
