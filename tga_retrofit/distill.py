"""Stage 3 — CUDA-optimized cached local gated-output MSE distillation and evaluation for canonical bTGA (condition DB, NoPE).

Trains every target attention layer locally to match the frozen teacher's gated attention block
output ``||o_proj(G_T * (A_S V)) - o_proj(G_T * (A_T V))||^2 / ||y_T||^2`` directly from
``TeacherCache`` (leaving ``V``, the output gate ``G_T``, and ``o_proj`` strictly frozen) using
packed-bucket ``NorMuonH`` (Hyperball on ``q_proj``, ``k_proj``, and per-head ``q_bilinear``) +
``NAdam`` (on ``q_gain >= 1e-4``, ``q_sink``, and optional ``q_bias``) under ``pretrain-experiment``'s
WSD+rsqrt schedule (2% warmup and ``1/sqrt(t)`` decay past 75% of ``ref_steps``, plus 25%
``1 - sqrt(u)`` cooldown to 0).

CUDA optimizations (RTX 4090 / H100):
- Native fused FlashAttention / cuDNN SDPA forward + backward (never materializes ``[B, H, T, T]``
  logits or probabilities in HBM during training).
- Shared functional ``torch.compile`` QK preparation across all layers of matching geometry.
- Automatic VRAM-resident layer grouping: holds the full training cache in VRAM (all layers at once
  on H100 80 GB, or greedy VRAM-resident layer groups on 4090 24 GB) with zero PCIe transfer during
  training; falls back to zero-alloc double-buffered pinned host streaming on oversized caches.
- Zero per-step host-device syncs inside the training loop.
"""

from __future__ import annotations

import gc
import json
import math
import time
from pathlib import Path

import torch
import torch.nn.functional as F
from rslens.kl import kl_vec, precompute_lse
from sprout.diagnostics import participation_ratio
from sprout.optim import NAdam, NorMuonH, WSDSchedule, apply_schedule
from torch import Tensor

from .adapter import (
    ModelAdapter,
    TeacherAttention,
    apply_rope,
    causal_mask,
    configure_cuda,
    default_device,
    default_dtype,
)
from .cache import (
    DEFAULT_N_EVAL_E2E,
    DEFAULT_N_EVAL_LAYER,
    PinnedBatchPrefetcher,
    TeacherCache,
)
from .paths import SUMMARY, ica_path, model_stem, q_ica_path, run_dir
from .tga import PIN_MOMENTUM, Q_GAIN_MIN, TGALayer, rms_normalize

DEFAULT_LR = 3e-2
DEFAULT_BATCH_SIZE = 16
DEFAULT_STEPS = 4000

_MAX_TEACHER_LOGP_BYTES = 6 * 1024 ** 3


def build_optimizers(
    layers: dict[int, torch.nn.Module],
    *,
    lr: float = DEFAULT_LR,
) -> list[torch.optim.Optimizer]:
    """Build NorMuonH (Hyperball) + NAdam (``q_gain >= Q_GAIN_MIN``) optimizers before BF16 cast."""
    matrices = []
    q_gains = []
    unconstrained = []
    for l in sorted(layers):
        mod = layers[l]
        matrices.extend(mod.matrices())
        q_gains.append(mod.q_gain)
        unconstrained.extend(mod.unconstrained_params())

    on_cuda = any(p.is_cuda for p in matrices)
    opt_m = NorMuonH(
        [{"params": matrices, "lr": lr, "stable_lr": lr, "rate_name": "normuonh", "hyperball": True}],
        lr=lr,
        compile=on_cuda,
        bf16_ns=on_cuda,
        momentum_dtype=torch.bfloat16 if on_cuda else torch.float32,
    )
    nadam_groups: list[dict[str, object]] = [
        {"params": q_gains, "lr": lr, "stable_lr": lr, "rate_name": "nadam_q_gain", "min_val": Q_GAIN_MIN}
    ]
    if unconstrained:
        nadam_groups.append(
            {"params": unconstrained, "lr": lr, "stable_lr": lr, "rate_name": "nadam_bias", "min_val": None}
        )
    opt_g = NAdam(nadam_groups, lr=lr, compile=on_cuda)
    opt_m.materialize()
    opt_g.materialize()
    return [opt_m, opt_g]


def kl_rows(lp_t: Tensor, lp_s: Tensor) -> Tensor:
    """Row-wise ``KL(p_T || p_S)`` from log-probabilities (last dim)."""
    return (lp_t.exp() * (lp_t - lp_s)).sum(dim=-1)


def tga_work_pr(lp: Tensor, q: Tensor, k: Tensor, scaling: float, skip: int) -> float:
    """Mean query work participation ratio over channels in a TGA layer."""
    A = lp.exp()
    B, H, T, HD = q.shape
    KV = k.shape[1]
    G = H // KV
    n = torch.arange(1, T + 1, device=k.device, dtype=k.dtype)[None, None, :, None]
    cm = k.cumsum(dim=2) / n
    dk = torch.matmul(A.view(B, KV, G, T, T), k.unsqueeze(2)) - cm.unsqueeze(2)
    w = (q.view(B, KV, G, T, HD) * dk) * scaling
    return participation_ratio(w[:, :, :, skip:], dim=-1, order="l1").mean().item()


def _teacher_qk_rope_fn(
    x: Tensor,
    Wq: Tensor,
    Wk: Tensor,
    bq: Tensor | None,
    bk: Tensor | None,
    q_gain: Tensor | None,
    k_gain: Tensor | None,
    cos: Tensor | None,
    sin: Tensor | None,
    q_heads: int,
    kv_heads: int,
    head_dim: int,
    has_q_norm: bool,
    has_k_norm: bool,
    q_norm_full_proj: bool,
    k_norm_full_proj: bool,
    q_norm_eps: float,
    k_norm_eps: float,
) -> tuple[Tensor, Tensor]:
    B, T, _ = x.shape
    xm = x.to(Wq.dtype)
    q = F.linear(xm, Wq, bq).view(B, T, q_heads, head_dim).float()
    k = F.linear(xm, Wk, bk).view(B, T, kv_heads, head_dim).float()
    if has_q_norm and q_gain is not None:
        if q_norm_full_proj and q_heads > 1:
            qf = q.flatten(-2)
            q = (qf * torch.rsqrt(qf.pow(2).mean(-1, keepdim=True) + q_norm_eps)).view_as(q) * q_gain
        else:
            q = q * torch.rsqrt(q.pow(2).mean(-1, keepdim=True) + q_norm_eps) * q_gain
    if has_k_norm and k_gain is not None:
        if k_norm_full_proj and kv_heads > 1:
            kf = k.flatten(-2)
            k = (kf * torch.rsqrt(kf.pow(2).mean(-1, keepdim=True) + k_norm_eps)).view_as(k) * k_gain
        else:
            k = k * torch.rsqrt(k.pow(2).mean(-1, keepdim=True) + k_norm_eps) * k_gain
    qt = apply_rope(q.transpose(1, 2), cos, sin)
    kt = apply_rope(k.transpose(1, 2), cos, sin)
    return qt.to(torch.bfloat16).contiguous(), kt.to(torch.bfloat16).contiguous()


def _student_qk_train_fn(
    x: Tensor,
    q_proj: Tensor,
    k_proj: Tensor,
    q_bias: Tensor | None,
    q_gain: Tensor,
    pin_mean: Tensor,
    pin_var: Tensor,
    q_pin_mean: Tensor,
    q_pin_var: Tensor,
    q_bilinear: Tensor,
    q_sink: Tensor,
    q_heads: int,
    kv_heads: int,
    head_dim: int,
    pin_eps: float,
    norm_eps: float,
) -> tuple[Tensor, Tensor]:
    B, T, _ = x.shape
    xm = x.to(q_proj.dtype)

    q_raw = F.linear(xm, q_proj, q_bias).view(B, T, q_heads, head_dim).float()
    q_flat = q_raw.reshape(-1, q_heads, head_dim)
    q_bm = q_flat.mean(dim=0)
    q_bv = q_flat.var(dim=0, unbiased=False)
    with torch.no_grad():
        q_pin_mean.mul_(1.0 - PIN_MOMENTUM).add_(q_bm, alpha=PIN_MOMENTUM)
        q_pin_var.mul_(1.0 - PIN_MOMENTUM).add_(q_bv, alpha=PIN_MOMENTUM)
    z_q = (q_raw - q_bm) * torch.rsqrt(q_bv + pin_eps)
    u = rms_normalize(F.silu(z_q), norm_eps) * q_gain
    q = (torch.einsum("bthd,hde->bthe", u, q_bilinear.float()) + q_sink).transpose(1, 2).contiguous()

    k_raw = F.linear(xm, k_proj).view(B, T, kv_heads, head_dim).float()
    flat = k_raw.reshape(-1, kv_heads, head_dim)
    bm = flat.mean(dim=0)
    bv = flat.var(dim=0, unbiased=False)
    with torch.no_grad():
        pin_mean.mul_(1.0 - PIN_MOMENTUM).add_(bm, alpha=PIN_MOMENTUM)
        pin_var.mul_(1.0 - PIN_MOMENTUM).add_(bv, alpha=PIN_MOMENTUM)
    z_k = (k_raw - bm) * torch.rsqrt(bv + pin_eps)
    k = rms_normalize(F.silu(z_k), norm_eps).transpose(1, 2).contiguous()
    return q, k


_compiled_teacher_qk = torch.compile(_teacher_qk_rope_fn, fullgraph=True, dynamic=False)
_compiled_student_qk = torch.compile(_student_qk_train_fn, fullgraph=True, dynamic=False)


def _layer_step_gated_mse(
    teacher: TeacherAttention,
    student: TGALayer,
    x: Tensor,
    cos: Tensor | None,
    sin: Tensor | None,
    mask: Tensor,
    skip: int,
    *,
    use_compile: bool,
) -> Tensor:
    """Relative MSE between student and frozen teacher gated attention outputs (positions ``t >= skip``)."""
    sp = student.spec
    B, T, _ = x.shape
    use_mask = sp.sliding_window is not None and T > sp.sliding_window

    with torch.no_grad():
        if use_compile:
            qt, kt = _compiled_teacher_qk(
                x,
                teacher.Wq,
                teacher.Wk,
                teacher.bq,
                teacher.bk,
                teacher.q_gain,
                teacher.k_gain,
                cos,
                sin,
                sp.q_heads,
                sp.kv_heads,
                sp.head_dim,
                sp.has_q_norm,
                sp.has_k_norm,
                sp.q_norm_full_proj,
                sp.k_norm_full_proj,
                sp.q_norm_eps,
                sp.k_norm_eps,
            )
        else:
            qt, kt = teacher.qk_rope(x, cos, sin)
        v, gate = teacher.v_and_gate(x)
        if use_mask:
            av_t = F.scaled_dot_product_attention(
                qt.to(v.dtype), kt.to(v.dtype), v, attn_mask=mask, scale=sp.scaling, enable_gqa=sp.gqa_groups > 1
            )
        else:
            av_t = F.scaled_dot_product_attention(
                qt.to(v.dtype), kt.to(v.dtype), v, is_causal=True, scale=sp.scaling, enable_gqa=sp.gqa_groups > 1
            )
        av_t_bthd = av_t.transpose(1, 2).reshape(B, T, sp.q_heads * sp.head_dim)
        y_t = teacher.project_out(av_t_bthd, gate)[:, skip:]
        y_t_sq = y_t.pow(2).mean().clamp_min(1e-6)

    if use_compile:
        q_b = torch.stack(list(student.q_bilinear), dim=0)
        qs, ks = _compiled_student_qk(
            x,
            student.q_proj,
            student.k_proj,
            student.q_bias,
            student.q_gain,
            student.pin_mean,
            student.pin_var,
            student.q_pin_mean,
            student.q_pin_var,
            q_b,
            student.q_sink,
            sp.q_heads,
            sp.kv_heads,
            sp.head_dim,
            student.pin_eps,
            student.norm_eps,
        )
    else:
        qs, ks = student.qk(x, return_z=False)

    if use_mask:
        av_s = F.scaled_dot_product_attention(
            qs.to(v.dtype), ks.to(v.dtype), v, attn_mask=mask, scale=sp.scaling, enable_gqa=sp.gqa_groups > 1
        )
    else:
        av_s = F.scaled_dot_product_attention(
            qs.to(v.dtype), ks.to(v.dtype), v, is_causal=True, scale=sp.scaling, enable_gqa=sp.gqa_groups > 1
        )
    av_s_bthd = av_s.transpose(1, 2).reshape(B, T, sp.q_heads * sp.head_dim)
    y_s = teacher.project_out(av_s_bthd, gate)[:, skip:]
    return (y_s - y_t).pow(2).mean() / y_t_sq


def _load_ica_bases(cache: TeacherCache) -> dict[int, list[dict[str, Tensor | int]]]:
    """Load Stage 1 K-ICA basis dicts per layer and KV head."""
    p = ica_path(cache.model_id, cache.seq_len)
    if not p.exists():
        raise FileNotFoundError(f"ICA basis not found at {p}; run `tga-retrofit ica` first")
    ica_data = torch.load(p, weights_only=False)["bases"]
    return {
        l: [dict(ica_data[(l, g)]) for g in range(cache.specs[l].kv_heads)]
        for l in cache.att_layers
    }


def _load_q_ica_bases(cache: TeacherCache) -> dict[int, list[dict[str, Tensor | int]]]:
    """Load Stage 1 Q-ICA basis dicts per layer and query head."""
    p = q_ica_path(cache.model_id, cache.seq_len)
    if not p.exists():
        raise FileNotFoundError(f"Q-ICA basis not found at {p}; run `tga-retrofit ica` first")
    ica_data = torch.load(p, weights_only=False)["bases"]
    return {
        l: [dict(ica_data[(l, h)]) for h in range(cache.specs[l].q_heads)]
        for l in cache.att_layers
    }


def _plan_vram_groups(
    cache: TeacherCache,
    layers: list[int],
    device: torch.device,
) -> tuple[list[list[int]], bool]:
    """Partition ``layers`` into VRAM-resident groups on CUDA (or fall back to streaming)."""
    if device.type != "cuda":
        return [list(layers)], False
    free_bytes, total_bytes = torch.cuda.mem_get_info(device)
    reserve = max(4 * 1024 ** 3, int(0.18 * total_bytes))
    avail = max(0, free_bytes - reserve)
    per_layer = cache.train_layer_bytes
    if per_layer <= 0 or avail < per_layer:
        return [list(layers)], False
    max_per_group = avail // per_layer
    if max_per_group >= len(layers):
        return [list(layers)], True
    n_groups = math.ceil(len(layers) / max_per_group)
    # Balance group sizes evenly so NorMuonH buckets stay well-populated
    groups: list[list[int]] = []
    q, rem = divmod(len(layers), n_groups)
    idx = 0
    for g in range(n_groups):
        sz = q + (1 if g < rem else 0)
        groups.append(layers[idx : idx + sz])
        idx += sz
    return groups, True


def _build_batch_schedule(n_train: int, steps: int, batch_size: int, seed: int) -> list[list[int]]:
    """Deterministic sequence of ``steps`` mini-batches of local training indices in ``[0, n_train)``."""
    gen = torch.Generator().manual_seed(seed)
    perm = torch.randperm(n_train, generator=gen).tolist()
    schedule: list[list[int]] = []
    for step_i in range(steps):
        start = (step_i * batch_size) % n_train
        if start + batch_size <= n_train:
            schedule.append(perm[start : start + batch_size])
        else:
            rem = list(perm[start:])
            perm = torch.randperm(n_train, generator=gen).tolist()
            rem.extend(perm[: batch_size - len(rem)])
            schedule.append(rem)
    return schedule


@torch.inference_mode()
def evaluate_local(
    cache: TeacherCache,
    teachers: dict[int, TeacherAttention],
    students: dict[int, TGALayer],
    masks: dict[int, Tensor],
    ropes: dict[int, tuple[Tensor | None, Tensor | None]],
    init_weights: dict[int, tuple[Tensor, Tensor]],
    *,
    init_bilinear: dict[int, Tensor] | None = None,
    layers: list[int] | None = None,
    n_eval: int = DEFAULT_N_EVAL_LAYER,
    batch_size: int = 8,
    device: torch.device,
) -> dict[str, object]:
    """Teacher-forced per-layer evaluation on held-out odd docs."""
    eval_layers = list(students) if layers is None else list(layers)
    eval_idx = cache.eval_indices[:n_eval]
    skip = cache.skip
    was_training = {l: students[l].training for l in eval_layers}
    for l in eval_layers:
        students[l].eval()

    acc = {
        l: {
            "rel_mse": 0.0,
            "kl": 0.0,
            "pass": 0.0,
            "q_pass": 0.0,
            "zmean": 0.0,
            "zstd": 0.0,
            "q_pr": 0.0,
            "key_pr": 0.0,
            "work_pr": 0.0,
            "sink_e": 0.0,
            "n": 0,
        }
        for l in eval_layers
    }
    for start in range(0, len(eval_idx), batch_size):
        batch = eval_idx[start : start + batch_size]
        bs = len(batch)
        for l in eval_layers:
            student = students[l]
            teacher = teachers[l]
            x = cache.load_x(l, batch, device=device)
            cos, sin = ropes[l]
            lp_t, _, _ = teacher.attn_logp(x, cos, sin, masks[l])
            u_s, q_s, k_s, zq_s, zk_s = student.qk_parts(x)
            sp = student.spec
            B, H, T, HD = q_s.shape
            KV, G = sp.kv_heads, sp.gqa_groups
            logits = torch.matmul(q_s.view(B, KV, G, T, HD), k_s.unsqueeze(2).transpose(-1, -2)).reshape(B, H, T, T) * sp.scaling
            lp_s = logits.masked_fill(~masks[l], -1e9).log_softmax(dim=-1)
            a = acc[l]
            if teacher.Wo is not None:
                y_t, v, gate = teacher.gated_output(x, cos, sin, masks[l])
                v_h = v.float().repeat_interleave(G, dim=1) if G > 1 else v.float()
                av_s = torch.matmul(lp_s.exp(), v_h).transpose(1, 2).reshape(B, T, H * HD)
                y_s = teacher.project_out(av_s, gate)
                err = (y_s[:, skip:] - y_t[:, skip:]).pow(2).sum().item()
                den = y_t[:, skip:].pow(2).sum().clamp_min(1e-12).item()
                a["rel_mse"] += (err / den) * bs
            a["kl"] += kl_rows(lp_t, lp_s)[..., skip:].mean().item() * bs
            zv = zk_s[:, skip:]
            a["pass"] += (zv > 0.0).float().mean().item() * bs
            a["q_pass"] += (zq_s[:, skip:] > 0.0).float().mean().item() * bs
            a["zmean"] += zv.mean().item() * bs
            a["zstd"] += zv.std().item() * bs
            a["q_pr"] += participation_ratio(u_s[:, :, skip:], dim=-1, order="l2").mean().item() * bs
            a["key_pr"] += participation_ratio(k_s[:, :, skip:], dim=-1, order="l2").mean().item() * bs
            a["work_pr"] += tga_work_pr(lp_s, q_s, k_s, sp.scaling, skip) * bs
            sink_sq = student.q_sink.detach().float().pow(2).sum(dim=-1)
            tot_sq = q_s[:, :, skip:].pow(2).sum(dim=-1).mean(dim=(0, 2)).clamp_min(1e-12)
            a["sink_e"] += (sink_sq / tot_sq).mean().item() * bs
            a["n"] += bs

    layer_metrics = {}
    dq_sum, dk_sum, db_sum = 0.0, 0.0, 0.0
    for l in eval_layers:
        student = students[l]
        a = acc[l]
        n = max(1, a["n"])
        wq0, wk0 = init_weights[l]
        dq = ((student.q_proj.detach().float() - wq0).norm() / wq0.norm().clamp_min(1e-12)).item()
        dk = ((student.k_proj.detach().float() - wk0).norm() / wk0.norm().clamp_min(1e-12)).item()
        db = 0.0
        if init_bilinear is not None and l in init_bilinear:
            b0 = init_bilinear[l].to(device=device, dtype=torch.float32)
            bm = student.stacked_bilinear().detach()
            db = ((bm - b0).norm() / b0.norm().clamp_min(1e-12)).item()
        dq_sum += dq
        dk_sum += dk
        db_sum += db
        layer_metrics[l] = {
            "rel_mse": a["rel_mse"] / n,
            "kl": a["kl"] / n,
            "pass": a["pass"] / n,
            "q_pass": a["q_pass"] / n,
            "zmean": a["zmean"] / n,
            "zstd": a["zstd"] / n,
            "q_pr": a["q_pr"] / n,
            "key_pr": a["key_pr"] / n,
            "work_pr": a["work_pr"] / n,
            "sink_e": a["sink_e"] / n,
            "dWq": dq,
            "dWk": dk,
            "dB": db,
        }

    for l, st in was_training.items():
        students[l].train(st)

    return {
        "mean_rel_mse": sum(m["rel_mse"] for m in layer_metrics.values()) / len(layer_metrics),
        "mean_layer_kl": sum(m["kl"] for m in layer_metrics.values()) / len(layer_metrics),
        "dWq": dq_sum / len(layer_metrics),
        "dWk": dk_sum / len(layer_metrics),
        "dB": db_sum / len(layer_metrics),
        "layers": layer_metrics,
    }


def _chunked_vocab_kl_dloss(
    logits_t: Tensor,
    logits_s: Tensor,
    tgt: Tensor,
    chunk_t: int = 64,
) -> tuple[float, float]:
    """Compute exact FP32 mean next-token KL and Δloss via ``rslens.kl`` chunked primitives."""
    pos_chunk = max(1, logits_t.shape[0] * chunk_t)
    lse_t = precompute_lse(logits_t, chunk_size=pos_chunk)
    lse_s = precompute_lse(logits_s, chunk_size=pos_chunk)
    kl = kl_vec(logits_t, logits_s, ref_lse=lse_t, pos_chunk=pos_chunk).mean().item()
    dl = (
        (logits_t.gather(-1, tgt).float() - lse_t)
        - (logits_s.gather(-1, tgt).float() - lse_s)
    ).mean().item()
    return kl, dl


@torch.inference_mode()
def evaluate_e2e(
    adapter: ModelAdapter,
    cache: TeacherCache,
    students: dict[int, TGALayer],
    teacher_logits: list[Tensor] | None,
    *,
    n_eval: int = DEFAULT_N_EVAL_E2E,
    batch_size: int = 8,
    device: torch.device,
) -> tuple[dict[str, float], list[Tensor] | None]:
    """Batched end-to-end next-token KL and Δloss on held-out odd docs (vocab-chunked FP32)."""
    eval_idx = cache.eval_indices[:n_eval]
    skip = cache.skip
    t0 = time.time()

    vocab_size = int(getattr(adapter.cfg, "vocab_size", 0) or 0)
    est_bytes = len(eval_idx) * max(1, cache.seq_len - skip - 1) * vocab_size * 2  # BF16 logits cache
    can_cache = teacher_logits is not None or (vocab_size > 0 and est_bytes <= _MAX_TEACHER_LOGP_BYTES)

    if teacher_logits is None and can_cache:
        teacher_logits = []
        for start in range(0, len(eval_idx), batch_size):
            ids = cache.docs[eval_idx[start : start + batch_size]].to(device=device, dtype=torch.long)
            teacher_logits.append(adapter.lm(input_ids=ids, use_cache=False).logits[:, skip:-1].cpu())

    for s in students.values():
        s.eval()

    kl_sum, dl_sum, count = 0.0, 0.0, 0
    if teacher_logits is not None:
        with adapter.patch_students(students):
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
    else:
        for start in range(0, len(eval_idx), batch_size):
            ids = cache.docs[eval_idx[start : start + batch_size]].to(device=device, dtype=torch.long)
            bs = ids.shape[0]
            lt = adapter.lm(input_ids=ids, use_cache=False).logits[:, skip:-1]
            with adapter.patch_students(students):
                ls = adapter.lm(input_ids=ids, use_cache=False).logits[:, skip:-1]
            tgt = ids[:, skip + 1 :, None]
            kl_b, dl_b = _chunked_vocab_kl_dloss(lt, ls, tgt)
            kl_sum += kl_b * bs
            dl_sum += dl_b * bs
            count += bs

    return {"kl": kl_sum / max(1, count), "dloss": dl_sum / max(1, count), "secs": time.time() - t0}, teacher_logits


def distill(
    cache: TeacherCache,
    *,
    run_name: str | None = None,
    steps: int = DEFAULT_STEPS,
    ref_steps: int | None = None,
    batch_size: int = DEFAULT_BATCH_SIZE,
    lr: float = DEFAULT_LR,
    eval_every: int = 500,
    eval_e2e: bool = True,
    e2e_batch_size: int = 8,
    n_eval_e2e: int = DEFAULT_N_EVAL_E2E,
    n_eval_layer: int = DEFAULT_N_EVAL_LAYER,
    device_name: str | None = None,
    seed: int = 0,
    log=print,
) -> Path:
    """Stages 2 + 3: absorb separate Q-ICA & K-ICA into NoPE canonical bTGA (condition DB) layers and locally distill."""
    device = torch.device(device_name) if device_name else default_device()
    configure_cuda(device)
    compute_dtype = default_dtype(device)
    effective_ref = steps if ref_steps is None else ref_steps
    schedule = WSDSchedule(total_steps=steps, ref_steps=effective_ref)
    warmup_steps = schedule.warmup_steps
    flat_step = schedule.flat_step
    decay_start = schedule.stable_end
    decay_steps = schedule.cooldown_steps
    name = run_name or f"btga_s{steps}"
    out_dir = run_dir(cache.model_id, name)
    out_dir.mkdir(parents=True, exist_ok=True)
    SUMMARY.mkdir(parents=True, exist_ok=True)

    t0 = time.time()
    use_compile = device.type == "cuda"
    log(
        f"=== Stage 2+3 Distill [Canonical bTGA / DB (gated-output MSE, pinQ + b_sink + Q+K ICA)]: {cache.model_id} | "
        f"run={name} | lr={lr:g} steps={steps} (ref={effective_ref} wu={warmup_steps} flat={flat_step} cd={decay_steps}) "
        f"B={batch_size} dtype={compute_dtype} dev={device} ==="
    )

    k_bases = _load_ica_bases(cache)
    q_bases = _load_q_ica_bases(cache)
    teacher_vo = cache.ensure_teacher_vo(log=log)
    teachers: dict[int, TeacherAttention] = {}
    students: dict[int, TGALayer] = {}
    masks: dict[int, Tensor] = {}
    ropes: dict[int, tuple[Tensor | None, Tensor | None]] = {}
    init_weights: dict[int, tuple[Tensor, Tensor]] = {}
    init_bilinear: dict[int, Tensor] = {}

    calib_batch = cache.calib_fit_indices[:16]
    for l in cache.att_layers:
        sp = cache.specs[l]
        masks[l] = causal_mask(cache.seq_len, device, sliding_window=sp.sliding_window)
        ropes[l] = cache.rope_on(l, device)
        ta = TeacherAttention(sp, cache.teacher_weights[l], vo_weights=teacher_vo[l], compute_dtype=compute_dtype).to(device)
        st = TGALayer.from_teacher_and_basis(sp, cache.teacher_weights[l], q_bases[l], k_bases[l]).to(device)
        x_cal = cache.load_x(l, calib_batch, device=device)
        cal_info = st.calibrate_init(ta, x_cal, ropes[l][0], ropes[l][1], masks[l], cache.skip)
        teachers[l] = ta
        students[l] = st
        init_weights[l] = (st.q_proj.detach().float().clone(), st.k_proj.detach().float().clone())
        init_bilinear[l] = st.stacked_bilinear().detach().cpu()
        log(
            f"  init L{l}: q_gain mean={cal_info['mean_q_gain']:.2f} "
            f"[{cal_info['min_q_gain']:.2f}, {cal_info['max_q_gain']:.2f}]"
        )

    init_local = evaluate_local(
        cache,
        teachers,
        students,
        masks,
        ropes,
        init_weights,
        init_bilinear=init_bilinear,
        n_eval=n_eval_layer,
        batch_size=max(batch_size, 8),
        device=device,
    )
    log(f"  init local: mean_rel_mse={init_local['mean_rel_mse']:.5f} mean_layer_kl={init_local['mean_layer_kl']:.4f}")

    teacher_logps = None
    init_e2e = None
    if eval_e2e:
        from transformers import AutoModelForCausalLM

        log(f"  loading {cache.model_id} in {compute_dtype} for init e2e eval ({n_eval_e2e} docs) ...")
        lm = AutoModelForCausalLM.from_pretrained(cache.model_id, dtype=compute_dtype).to(device).eval().requires_grad_(False)
        adapter = ModelAdapter(cache.model_id, lm, layers=cache.att_layers)
        init_e2e, teacher_logps = evaluate_e2e(
            adapter, cache, students, None, n_eval=n_eval_e2e, batch_size=e2e_batch_size, device=device
        )
        log(f"  init e2e: KL={init_e2e['kl']:.4f} Δloss={init_e2e['dloss']:+.4f} ({init_e2e['secs']:.1f}s)")
        # Release LM VRAM before distillation so maximum GPU memory is available for layer caches
        del adapter, lm
        gc.collect()
        if device.type == "cuda":
            torch.cuda.empty_cache()

    skip = cache.skip
    n_train = cache.n_train
    if n_train == 0:
        raise ValueError("Teacher cache has n_train=0; rebuild cache with training docs")

    local_schedule = _build_batch_schedule(n_train, steps, batch_size, seed)
    groups, vram_resident = _plan_vram_groups(cache, cache.att_layers, device)
    mode_desc = (
        f"VRAM-resident ({len(groups)} group{'s' if len(groups) > 1 else ''}: {groups})"
        if vram_resident
        else "pinned double-buffered streaming"
    )
    log(f"  data strategy: {mode_desc} ({cache.train_layer_bytes / 1024**3:.2f} GB/layer)")

    hist_local: list[float] = []
    eval_curve: list[dict] = []
    log_every = max(1, min(20, steps // 10)) if steps >= 10 else 1

    t_train = time.time()
    for gi, grp in enumerate(groups):
        grp_students = {l: students[l] for l in grp}
        optimizers = build_optimizers(grp_students, lr=lr)
        for st in grp_students.values():
            st.cast_working_weights(compute_dtype)
            st.train()

        x_gpu: dict[int, Tensor] | None = None
        batch_idx_gpu: Tensor | None = None
        prefetcher: PinnedBatchPrefetcher | None = None

        if vram_resident:
            t_load = time.time()
            x_gpu = {l: cache.load_train_layer_to_gpu(l, device) for l in grp}
            batch_idx_gpu = torch.tensor(local_schedule, device=device, dtype=torch.long)
            log(f"  [group {gi + 1}/{len(groups)} {grp}] preloaded {len(grp)} layer(s) to VRAM in {time.time() - t_load:.2f}s")
        else:
            prefetcher = PinnedBatchPrefetcher(cache, grp, batch_size, device)
            prefetcher.submit([cache.n_calib + i for i in local_schedule[0]])

        running_loss_gpu = torch.zeros((), device=device, dtype=torch.float32)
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

                mult = schedule.multiplier(step + 1)
                apply_schedule(optimizers, schedule, step + 1)

                for opt in optimizers:
                    opt.zero_grad(set_to_none=True)

                for l in grp:
                    x = x_batch[l]
                    cos, sin = ropes[l]
                    loss_l = _layer_step_gated_mse(
                        teachers[l], students[l], x, cos, sin, masks[l], skip, use_compile=use_compile
                    )
                    loss_l.backward()
                    running_loss_gpu += loss_l.detach()

                for opt in optimizers:
                    opt.step()

                if (step + 1) % log_every == 0 or step == steps - 1:
                    count = log_every if (step + 1) % log_every == 0 else (step + 1) % log_every
                    avg = running_loss_gpu.item() / count
                    running_loss_gpu.zero_()
                    if len(groups) == 1:
                        hist_local.append(avg)
                    dt = time.time() - t_grp
                    grp_tag = f" [g{gi + 1}/{len(groups)}]" if len(groups) > 1 else ""
                    log(
                        f"  step {step + 1:4d}/{steps}{grp_tag} | rel_mse={avg / len(grp):.5f} | "
                        f"lr_mult={mult:.3f} | {1000.0 * dt / (step + 1):.1f} ms/step ({dt:.1f}s)"
                    )

                if eval_every > 0 and (step + 1) % eval_every == 0 and (step + 1) < steps:
                    ev = evaluate_local(
                        cache,
                        teachers,
                        students,
                        masks,
                        ropes,
                        init_weights,
                        layers=grp,
                        n_eval=n_eval_layer,
                        batch_size=max(batch_size, 8),
                        device=device,
                    )
                    if len(groups) == 1:
                        eval_curve.append(
                            {"step": step + 1, "mean_rel_mse": ev["mean_rel_mse"], "mean_layer_kl": ev["mean_layer_kl"]}
                        )
                    log(
                        f"    [eval @ {step + 1}] rel_mse={ev['mean_rel_mse']:.5f} kl={ev['mean_layer_kl']:.4f} "
                        f"pass={[round(ev['layers'][l]['pass'], 3) for l in grp]}"
                    )
        finally:
            if prefetcher is not None:
                prefetcher.close()
            del x_gpu, batch_idx_gpu, optimizers
            if device.type == "cuda":
                torch.cuda.synchronize(device)
                torch.cuda.empty_cache()

    train_secs = time.time() - t_train
    log(f"  finished {steps} local steps across {len(cache.att_layers)} layers in {train_secs:.1f}s ({1000.0 * train_secs / max(1, steps):.1f} ms/step)")

    final_local = evaluate_local(
        cache,
        teachers,
        students,
        masks,
        ropes,
        init_weights,
        init_bilinear=init_bilinear,
        n_eval=n_eval_layer,
        batch_size=max(batch_size, 8),
        device=device,
    )
    frozen_students = {l: st.freeze() for l, st in students.items()}
    for st in frozen_students.values():
        st.cast_working_weights(compute_dtype)
    frozen_local = evaluate_local(
        cache,
        teachers,
        frozen_students,
        masks,
        ropes,
        init_weights,
        init_bilinear=init_bilinear,
        n_eval=n_eval_layer,
        batch_size=max(batch_size, 8),
        device=device,
    )

    final_e2e = None
    frozen_e2e = None
    if eval_e2e:
        from transformers import AutoModelForCausalLM

        lm = AutoModelForCausalLM.from_pretrained(cache.model_id, dtype=compute_dtype).to(device).eval().requires_grad_(False)
        adapter = ModelAdapter(cache.model_id, lm, layers=cache.att_layers)
        final_e2e, teacher_logps = evaluate_e2e(
            adapter, cache, students, teacher_logps, n_eval=n_eval_e2e, batch_size=e2e_batch_size, device=device
        )
        frozen_e2e, _ = evaluate_e2e(
            adapter, cache, frozen_students, teacher_logps, n_eval=n_eval_e2e, batch_size=e2e_batch_size, device=device
        )
        log(f"  final e2e (pinned): KL={final_e2e['kl']:.4f} Δloss={final_e2e['dloss']:+.4f}")
        log(f"  final e2e (frozen): KL={frozen_e2e['kl']:.4f} Δloss={frozen_e2e['dloss']:+.4f}")
        del adapter, lm

    config = {
        "model_id": cache.model_id,
        "run_name": name,
        "seq_len": cache.seq_len,
        "skip": cache.skip,
        "att_layers": cache.att_layers,
        "steps": steps,
        "ref_steps": effective_ref,
        "warmup_steps": warmup_steps,
        "flat_step": flat_step,
        "decay_start": decay_start,
        "decay_steps": decay_steps,
        "batch_size": batch_size,
        "lr": lr,
        "dtype": str(compute_dtype),
        "device": str(device),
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
        "init_e2e": init_e2e,
        "final_e2e": final_e2e,
        "frozen_e2e": frozen_e2e,
        "hist_local": hist_local,
        "eval_curve": eval_curve,
    }

    ckpt = {
        "config": config,
        "specs": {l: cache.meta["specs"][str(l)] for l in cache.att_layers},
        "layers": {l: students[l].export_state() for l in cache.att_layers},
        "init_q_proj": {l: init_weights[l][0].cpu() for l in cache.att_layers},
        "init_k_proj": {l: init_weights[l][1].cpu() for l in cache.att_layers},
        "init_q_bilinear": init_bilinear,
        "metrics": metrics,
    }
    ckpt_path = out_dir / "checkpoint.pt"
    torch.save(ckpt, ckpt_path)
    (out_dir / "metrics.json").write_text(json.dumps(metrics, indent=2, default=str) + "\n")

    md = _format_distill_report(metrics, cache.att_layers)
    (out_dir / "report.md").write_text(md)
    summary_md = SUMMARY / f"distill_{model_stem(cache.model_id)}_{name.replace(' ', '_')}.md"
    summary_md.write_text(md)
    log(f"saved checkpoint to {ckpt_path} and summary to {summary_md}")
    return ckpt_path


def _format_distill_report(m: dict, att_layers: list[int]) -> str:
    cfg = m["config"]
    lines = [
        f"# bTGA Retrofit: {cfg['model_id']} — `{cfg['run_name']}`",
        "",
        (
            f"Canonical bTGA / condition `DB` (NoPE + pinned pre-norm Q & K SiLU + per-head Hyperball `B_h` + `q_sink`, "
            f"initialized from separate Q-ICA & K-ICA, distilled on gated-output relative MSE). "
            f"`NorMuonH` + `NAdam` (`lr={cfg['lr']:g}`, WSD+rsqrt `ref={cfg['ref_steps']}`, `flat={cfg['flat_step']}`), "
            f"`{cfg['steps']}` local steps × batch `{cfg['batch_size']}` ({m['train_secs']:.1f}s, {m['ms_per_step']:.1f} ms/step)."
        ),
        "",
        "## Summary",
        "",
        "| stage | e2e KL | e2e Δloss | mean rel MSE | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ | ‖ΔB‖/‖B‖ |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for label, loc_k, e2e_k in (
        ("untrained (init)", "init_local", "init_e2e"),
        ("distilled (pinned)", "final_local", "final_e2e"),
        ("distilled (frozen)", "frozen_local", "frozen_e2e"),
    ):
        loc = m[loc_k]
        e2e = m[e2e_k]
        ekl = f"{e2e['kl']:.4f}" if e2e else "—"
        edl = f"{e2e['dloss']:+.4f}" if e2e else "—"
        dw = m["final_local"] if loc_k == "frozen_local" else loc
        lines.append(
            f"| {label} | {ekl} | {edl} | {loc['mean_rel_mse']:.5f} | {loc['mean_layer_kl']:.4f} | {dw['dWq']:.3f} | {dw['dWk']:.3f} | {dw['dB']:.3f} |"
        )

    lines += [
        "",
        "## Per-layer metrics (frozen exported model)",
        "",
        "| layer | init -> final rel MSE | init -> final KL | q / k pass | q / k PR | work PR | sink E | ‖ΔWq‖ / ‖ΔWk‖ / ‖ΔB‖ |",
        "|---|---:|---:|---|---|---:|---:|---|",
    ]
    for l in att_layers:
        a0 = m["init_local"]["layers"][l]
        a1 = m["frozen_local"]["layers"][l]
        ad = m["final_local"]["layers"][l]
        lines.append(
            f"| L{l} | {a0['rel_mse']:.5f} -> {a1['rel_mse']:.5f} | {a0['kl']:.4f} -> {a1['kl']:.4f} | "
            f"{a1['q_pass']:.3f} / {a1['pass']:.3f} | "
            f"{a1['q_pr']:.1f} / {a1['key_pr']:.1f} | {a1['work_pr']:.1f} | {a1['sink_e']*100:.1f}% | "
            f"{ad['dWq']:.3f} / {ad['dWk']:.3f} / {ad['dB']:.3f} |"
        )
    lines.append("")
    return "\n".join(lines)
