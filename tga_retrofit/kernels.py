"""CUDA Triton fused causal Flash-Attention-KL forward + backward kernels.

Computes exact FP32 forward attention KL divergence ``KL(p_T || p_S)`` (averaged over query
positions ``t >= skip``) and exact analytical student gradients ``(dQ_S, dK_S)`` directly from
``(Q_T, K_T, Q_S, K_S)`` without ever materializing the ``[B, H, T, T]`` logit or probability
matrices in HBM, while skipping the entire causal upper triangle (2x fewer matmul FLOPs).

Supports arbitrary sequence lengths ``T``, GQA group sizes ``G = H // KV``, sliding windows,
and power-of-2 or padded head dimensions (64, 128, 256, ...). Tuned for Ada (RTX 4090, SM 8.9)
and Hopper (H100, SM 9.0) Tensor Cores.
"""

from __future__ import annotations

import math

import torch
from torch import Tensor

_HAS_TRITON = False
try:
    import triton
    import triton.language as tl

    _HAS_TRITON = True
except ImportError:
    triton = None
    tl = None

_LOG2_E = 1.4426950408889634
_LN_2 = 0.6931471805599453


def triton_available() -> bool:
    return _HAS_TRITON


def _next_pow2(n: int) -> int:
    return 1 << (n - 1).bit_length()


if _HAS_TRITON:

    @triton.jit
    def _flash_attn_kl_fwd_dq_kernel(
        Qt_ptr,
        Kt_ptr,
        Qs_ptr,
        Ks_ptr,
        LSEt_ptr,
        LSEs_ptr,
        KL_ptr,
        dQs_ptr,
        stride_qtb,
        stride_qth,
        stride_qtm,
        stride_qtd,
        stride_ktb,
        stride_ktkv,
        stride_ktn,
        stride_ktd,
        stride_qsb,
        stride_qsh,
        stride_qsm,
        stride_qsd,
        stride_ksb,
        stride_kskv,
        stride_ksn,
        stride_ksd,
        stride_lseb,
        stride_lseh,
        stride_lsem,
        stride_dqb,
        stride_dqh,
        stride_dqm,
        stride_dqd,
        H,
        G: tl.constexpr,
        T,
        SKIP,
        WINDOW: tl.constexpr,
        HAS_WINDOW: tl.constexpr,
        SCALE_LOG2,
        DQ_SCALE,
        HEAD_DIM: tl.constexpr,
        D_PAD: tl.constexpr,
        BLOCK_M: tl.constexpr,
        BLOCK_N: tl.constexpr,
        COMPUTE_DQ: tl.constexpr,
    ):
        pid_m = tl.program_id(0)
        pid_bh = tl.program_id(1)
        b = pid_bh // H
        h = pid_bh % H
        kv = h // G

        start_m = (SKIP // BLOCK_M) * BLOCK_M + pid_m * BLOCK_M
        offs_m = start_m + tl.arange(0, BLOCK_M)
        offs_d = tl.arange(0, D_PAD)
        m_mask = offs_m < T
        row_active = m_mask & (offs_m >= SKIP)
        d_mask = offs_d < HEAD_DIM

        # Load Qt and Qs tiles [BLOCK_M, D_PAD] once into SRAM/registers
        qt_ptrs = (
            Qt_ptr
            + b * stride_qtb
            + h * stride_qth
            + offs_m[:, None] * stride_qtm
            + offs_d[None, :] * stride_qtd
        )
        qs_ptrs = (
            Qs_ptr
            + b * stride_qsb
            + h * stride_qsh
            + offs_m[:, None] * stride_qsm
            + offs_d[None, :] * stride_qsd
        )
        qt = tl.load(qt_ptrs, mask=m_mask[:, None] & d_mask[None, :], other=0.0).to(tl.bfloat16)
        qs = tl.load(qs_ptrs, mask=m_mask[:, None] & d_mask[None, :], other=0.0).to(tl.bfloat16)

        if HAS_WINDOW:
            lo = tl.maximum(0, ((start_m - WINDOW + 1) // BLOCK_N) * BLOCK_N)
        else:
            lo = 0
        hi = tl.minimum(T, start_m + BLOCK_M)

        kt_base = Kt_ptr + b * stride_ktb + kv * stride_ktkv
        ks_base = Ks_ptr + b * stride_ksb + kv * stride_kskv

        # --- Pass 1: exact FP32 online log-sum-exp (base-2) for teacher & student
        mt = tl.full([BLOCK_M], -float("inf"), dtype=tl.float32)
        lt = tl.zeros([BLOCK_M], dtype=tl.float32)
        ms = tl.full([BLOCK_M], -float("inf"), dtype=tl.float32)
        ls = tl.zeros([BLOCK_M], dtype=tl.float32)

        for start_n in range(lo, hi, BLOCK_N):
            offs_n = start_n + tl.arange(0, BLOCK_N)
            n_mask = offs_n < T

            kt = tl.load(
                kt_base + offs_n[:, None] * stride_ktn + offs_d[None, :] * stride_ktd,
                mask=n_mask[:, None] & d_mask[None, :],
                other=0.0,
            ).to(tl.bfloat16)
            ks = tl.load(
                ks_base + offs_n[:, None] * stride_ksn + offs_d[None, :] * stride_ksd,
                mask=n_mask[:, None] & d_mask[None, :],
                other=0.0,
            ).to(tl.bfloat16)

            st = tl.dot(qt, tl.trans(kt), out_dtype=tl.float32) * SCALE_LOG2
            ss = tl.dot(qs, tl.trans(ks), out_dtype=tl.float32) * SCALE_LOG2

            valid = (offs_n[None, :] <= offs_m[:, None]) & n_mask[None, :]
            if HAS_WINDOW:
                valid = valid & ((offs_m[:, None] - offs_n[None, :]) < WINDOW)

            st = tl.where(valid, st, -float("inf"))
            ss = tl.where(valid, ss, -float("inf"))

            mt_ij = tl.maximum(mt, tl.max(st, axis=1))
            pt_ij = tl.where(valid, tl.math.exp2(st - mt_ij[:, None]), 0.0)
            alpha_t = tl.where(mt == -float("inf"), 0.0, tl.math.exp2(mt - mt_ij))
            lt = lt * alpha_t + tl.sum(pt_ij, axis=1)
            mt = mt_ij

            ms_ij = tl.maximum(ms, tl.max(ss, axis=1))
            ps_ij = tl.where(valid, tl.math.exp2(ss - ms_ij[:, None]), 0.0)
            alpha_s = tl.where(ms == -float("inf"), 0.0, tl.math.exp2(ms - ms_ij))
            ls = ls * alpha_s + tl.sum(ps_ij, axis=1)
            ms = ms_ij

        lse_t = mt + tl.math.log2(tl.maximum(lt, 1e-30))
        lse_s = ms + tl.math.log2(tl.maximum(ls, 1e-30))

        # Store LSEs [B, H, T] for backward dK kernel
        if COMPUTE_DQ:
            lse_offs = b * stride_lseb + h * stride_lseh + offs_m * stride_lsem
            tl.store(LSEt_ptr + lse_offs, lse_t, mask=m_mask)
            tl.store(LSEs_ptr + lse_offs, lse_s, mask=m_mask)

        # --- Pass 2: exact FP32 KL + fused analytical dQ_s while Qt, Qs stay in registers
        kl_row = tl.zeros([BLOCK_M], dtype=tl.float32)
        if COMPUTE_DQ:
            dq_acc = tl.zeros([BLOCK_M, D_PAD], dtype=tl.float32)

        for start_n in range(lo, hi, BLOCK_N):
            offs_n = start_n + tl.arange(0, BLOCK_N)
            n_mask = offs_n < T

            kt = tl.load(
                kt_base + offs_n[:, None] * stride_ktn + offs_d[None, :] * stride_ktd,
                mask=n_mask[:, None] & d_mask[None, :],
                other=0.0,
            ).to(tl.bfloat16)
            ks = tl.load(
                ks_base + offs_n[:, None] * stride_ksn + offs_d[None, :] * stride_ksd,
                mask=n_mask[:, None] & d_mask[None, :],
                other=0.0,
            ).to(tl.bfloat16)

            st = tl.dot(qt, tl.trans(kt), out_dtype=tl.float32) * SCALE_LOG2
            ss = tl.dot(qs, tl.trans(ks), out_dtype=tl.float32) * SCALE_LOG2

            valid = (offs_n[None, :] <= offs_m[:, None]) & n_mask[None, :] & row_active[:, None]
            if HAS_WINDOW:
                valid = valid & ((offs_m[:, None] - offs_n[None, :]) < WINDOW)

            lpt = st - lse_t[:, None]
            lps = ss - lse_s[:, None]
            pt = tl.where(valid, tl.math.exp2(lpt), 0.0)
            diff = tl.where(valid, lpt - lps, 0.0)
            kl_row += tl.sum(pt * diff, axis=1)

            if COMPUTE_DQ:
                ps = tl.where(valid, tl.math.exp2(lps), 0.0)
                dp = (ps - pt).to(tl.bfloat16)
                dq_acc = tl.dot(dp, ks, dq_acc, out_dtype=tl.float32)

        # Reduce block KL sum (convert log2 -> natural log)
        kl_sum = tl.sum(tl.where(row_active, kl_row, 0.0), axis=0) * 0.6931471805599453
        tl.atomic_add(KL_ptr, kl_sum)

        if COMPUTE_DQ:
            dq_out = dq_acc * DQ_SCALE
            dq_ptrs = (
                dQs_ptr
                + b * stride_dqb
                + h * stride_dqh
                + offs_m[:, None] * stride_dqm
                + offs_d[None, :] * stride_dqd
            )
            tl.store(dq_ptrs, dq_out, mask=m_mask[:, None] & d_mask[None, :])

    @triton.jit
    def _flash_attn_kl_dk_kernel(
        Qt_ptr,
        Kt_ptr,
        Qs_ptr,
        Ks_ptr,
        LSEt_ptr,
        LSEs_ptr,
        dKs_ptr,
        stride_qtb,
        stride_qth,
        stride_qtm,
        stride_qtd,
        stride_ktb,
        stride_ktkv,
        stride_ktn,
        stride_ktd,
        stride_qsb,
        stride_qsh,
        stride_qsm,
        stride_qsd,
        stride_ksb,
        stride_kskv,
        stride_ksn,
        stride_ksd,
        stride_lseb,
        stride_lseh,
        stride_lsem,
        stride_dkb,
        stride_dkkv,
        stride_dkn,
        stride_dkd,
        KV,
        G: tl.constexpr,
        T,
        SKIP,
        WINDOW: tl.constexpr,
        HAS_WINDOW: tl.constexpr,
        SCALE_LOG2,
        DK_SCALE,
        HEAD_DIM: tl.constexpr,
        D_PAD: tl.constexpr,
        BLOCK_M: tl.constexpr,
        BLOCK_N: tl.constexpr,
    ):
        """Accumulate exact analytical dK_s across all G GQA query heads per (b, kv, k_block)."""
        pid_n = tl.program_id(0)
        pid_bkv = tl.program_id(1)
        b = pid_bkv // KV
        kv = pid_bkv % KV

        start_n = pid_n * BLOCK_N
        offs_n = start_n + tl.arange(0, BLOCK_N)
        offs_d = tl.arange(0, D_PAD)
        n_mask = offs_n < T
        d_mask = offs_d < HEAD_DIM

        kt = tl.load(
            Kt_ptr + b * stride_ktb + kv * stride_ktkv + offs_n[:, None] * stride_ktn + offs_d[None, :] * stride_ktd,
            mask=n_mask[:, None] & d_mask[None, :],
            other=0.0,
        ).to(tl.bfloat16)
        ks = tl.load(
            Ks_ptr + b * stride_ksb + kv * stride_kskv + offs_n[:, None] * stride_ksn + offs_d[None, :] * stride_ksd,
            mask=n_mask[:, None] & d_mask[None, :],
            other=0.0,
        ).to(tl.bfloat16)

        lo_m = tl.maximum((SKIP // BLOCK_M) * BLOCK_M, (start_n // BLOCK_M) * BLOCK_M)
        if HAS_WINDOW:
            hi_m = tl.minimum(T, start_n + BLOCK_N + WINDOW)
        else:
            hi_m = T

        dk_acc = tl.zeros([BLOCK_N, D_PAD], dtype=tl.float32)

        for g in tl.static_range(0, G):
            h = kv * G + g
            qt_base = Qt_ptr + b * stride_qtb + h * stride_qth
            qs_base = Qs_ptr + b * stride_qsb + h * stride_qsh
            lse_base = b * stride_lseb + h * stride_lseh

            for start_m in range(lo_m, hi_m, BLOCK_M):
                offs_m = start_m + tl.arange(0, BLOCK_M)
                m_mask = offs_m < T
                row_active = m_mask & (offs_m >= SKIP)

                qt = tl.load(
                    qt_base + offs_m[:, None] * stride_qtm + offs_d[None, :] * stride_qtd,
                    mask=m_mask[:, None] & d_mask[None, :],
                    other=0.0,
                ).to(tl.bfloat16)
                qs = tl.load(
                    qs_base + offs_m[:, None] * stride_qsm + offs_d[None, :] * stride_qsd,
                    mask=m_mask[:, None] & d_mask[None, :],
                    other=0.0,
                ).to(tl.bfloat16)
                lse_t = tl.load(LSEt_ptr + lse_base + offs_m * stride_lsem, mask=m_mask, other=0.0)
                lse_s = tl.load(LSEs_ptr + lse_base + offs_m * stride_lsem, mask=m_mask, other=0.0)

                st = tl.dot(qt, tl.trans(kt), out_dtype=tl.float32) * SCALE_LOG2
                ss = tl.dot(qs, tl.trans(ks), out_dtype=tl.float32) * SCALE_LOG2

                valid = (offs_n[None, :] <= offs_m[:, None]) & n_mask[None, :] & row_active[:, None]
                if HAS_WINDOW:
                    valid = valid & ((offs_m[:, None] - offs_n[None, :]) < WINDOW)

                pt = tl.where(valid, tl.math.exp2(st - lse_t[:, None]), 0.0)
                ps = tl.where(valid, tl.math.exp2(ss - lse_s[:, None]), 0.0)
                dp_t = tl.trans(ps - pt).to(tl.bfloat16)
                dk_acc = tl.dot(dp_t, qs, dk_acc, out_dtype=tl.float32)

        dk_out = dk_acc * DK_SCALE
        dk_ptrs = (
            dKs_ptr
            + b * stride_dkb
            + kv * stride_dkkv
            + offs_n[:, None] * stride_dkn
            + offs_d[None, :] * stride_dkd
        )
        tl.store(dk_ptrs, dk_out, mask=n_mask[:, None] & d_mask[None, :])


def _tile_config(head_dim: int, device: torch.device) -> tuple[int, int, int, int]:
    """Select (BLOCK_M, BLOCK_N, num_warps, num_stages) tuned for Ada (4090) and Hopper (H100)."""
    major, _ = torch.cuda.get_device_capability(device)
    if head_dim <= 64:
        return (64, 64, 4, 3 if major >= 9 else 2)
    if head_dim <= 128:
        return (64, 64, 4, 3 if major >= 9 else 2)
    # HD = 256 (e.g. Qwen3.5): H100 has 228 KB SMEM/SM vs 4090's 100 KB SMEM/SM
    if major >= 9:
        return (64, 32, 4, 2)
    return (32, 32, 4, 2)


class _FlashAttnKL(torch.autograd.Function):
    @staticmethod
    def forward(
        ctx,
        qt: Tensor,
        kt: Tensor,
        qs: Tensor,
        ks: Tensor,
        scaling: float,
        skip: int,
        sliding_window: int | None,
    ) -> Tensor:
        B, H, T, HD = qs.shape
        KV = ks.shape[1]
        G = H // KV
        n_valid = B * H * (T - skip)
        if n_valid <= 0:
            raise ValueError(f"Expected T > skip, got T={T}, skip={skip}")

        # Ensure contiguous BF16 inputs for optimal Tensor Core coalesced loads
        qt_b = qt.to(torch.bfloat16).contiguous()
        kt_b = kt.to(torch.bfloat16).contiguous()
        qs_b = qs.to(torch.bfloat16).contiguous()
        ks_b = ks.to(torch.bfloat16).contiguous()

        need_grad = ctx.needs_input_grad[2] or ctx.needs_input_grad[3]
        block_m, block_n, num_warps, num_stages = _tile_config(HD, qs.device)
        d_pad = _next_pow2(HD)
        has_window = sliding_window is not None
        win = int(sliding_window) if has_window else 1

        kl_sum = torch.zeros((), device=qs.device, dtype=torch.float32)
        if need_grad:
            lse_t = torch.empty((B, H, T), device=qs.device, dtype=torch.float32)
            lse_s = torch.empty((B, H, T), device=qs.device, dtype=torch.float32)
            dqs = torch.zeros((B, H, T, HD), device=qs.device, dtype=torch.float32)
        else:
            lse_t = kl_sum
            lse_s = kl_sum
            dqs = kl_sum

        start_m0 = (skip // block_m) * block_m
        n_m_blocks = triton.cdiv(T - start_m0, block_m)
        grid = (n_m_blocks, B * H)

        _flash_attn_kl_fwd_dq_kernel[grid](
            qt_b,
            kt_b,
            qs_b,
            ks_b,
            lse_t,
            lse_s,
            kl_sum,
            dqs,
            qt_b.stride(0),
            qt_b.stride(1),
            qt_b.stride(2),
            qt_b.stride(3),
            kt_b.stride(0),
            kt_b.stride(1),
            kt_b.stride(2),
            kt_b.stride(3),
            qs_b.stride(0),
            qs_b.stride(1),
            qs_b.stride(2),
            qs_b.stride(3),
            ks_b.stride(0),
            ks_b.stride(1),
            ks_b.stride(2),
            ks_b.stride(3),
            lse_t.stride(0) if need_grad else 0,
            lse_t.stride(1) if need_grad else 0,
            lse_t.stride(2) if need_grad else 0,
            dqs.stride(0) if need_grad else 0,
            dqs.stride(1) if need_grad else 0,
            dqs.stride(2) if need_grad else 0,
            dqs.stride(3) if need_grad else 0,
            H,
            G,
            T,
            skip,
            win,
            has_window,
            scaling * _LOG2_E,
            scaling / n_valid,
            HD,
            d_pad,
            block_m,
            block_n,
            need_grad,
            num_warps=num_warps,
            num_stages=num_stages,
        )

        if need_grad:
            ctx.save_for_backward(qt_b, kt_b, qs_b, ks_b, lse_t, lse_s, dqs)
            ctx.meta = (scaling, skip, sliding_window, n_valid, qs.dtype, ks.dtype)
        return kl_sum / n_valid

    @staticmethod
    def backward(ctx, grad_out: Tensor):
        qt_b, kt_b, qs_b, ks_b, lse_t, lse_s, dqs = ctx.saved_tensors
        scaling, skip, sliding_window, n_valid, qs_dtype, ks_dtype = ctx.meta
        B, H, T, HD = qs_b.shape
        KV = ks_b.shape[1]
        G = H // KV

        # Keep backward 100% async on CUDA (no .item() sync)
        if ctx.needs_input_grad[2]:
            dq = (dqs * grad_out).to(qs_dtype)
        else:
            dq = None

        if ctx.needs_input_grad[3]:
            block_m, block_n, num_warps, num_stages = _tile_config(HD, qs_b.device)
            d_pad = _next_pow2(HD)
            has_window = sliding_window is not None
            win = int(sliding_window) if has_window else 1
            dks = torch.empty((B, KV, T, HD), device=qs_b.device, dtype=torch.float32)
            grid = (triton.cdiv(T, block_n), B * KV)
            _flash_attn_kl_dk_kernel[grid](
                qt_b,
                kt_b,
                qs_b,
                ks_b,
                lse_t,
                lse_s,
                dks,
                qt_b.stride(0),
                qt_b.stride(1),
                qt_b.stride(2),
                qt_b.stride(3),
                kt_b.stride(0),
                kt_b.stride(1),
                kt_b.stride(2),
                kt_b.stride(3),
                qs_b.stride(0),
                qs_b.stride(1),
                qs_b.stride(2),
                qs_b.stride(3),
                ks_b.stride(0),
                ks_b.stride(1),
                ks_b.stride(2),
                ks_b.stride(3),
                lse_t.stride(0),
                lse_t.stride(1),
                lse_t.stride(2),
                dks.stride(0),
                dks.stride(1),
                dks.stride(2),
                dks.stride(3),
                KV,
                G,
                T,
                skip,
                win,
                has_window,
                scaling * _LOG2_E,
                scaling / n_valid,
                HD,
                d_pad,
                block_m,
                block_n,
                num_warps=num_warps,
                num_stages=num_stages,
            )
            dk = (dks * grad_out).to(ks_dtype)
        else:
            dk = None

        return None, None, dq, dk, None, None, None


def flash_attn_kl(
    qt: Tensor,
    kt: Tensor,
    qs: Tensor,
    ks: Tensor,
    *,
    scaling: float,
    skip: int,
    sliding_window: int | None = None,
) -> Tensor:
    """Compute exact FP32 mean causal attention KL ``KL(p_T || p_S)`` over ``t >= skip`` using Triton Flash-KL."""
    if not (_HAS_TRITON and qs.is_cuda):
        raise RuntimeError("flash_attn_kl requires CUDA and Triton")
    return _FlashAttnKL.apply(qt, kt, qs, ks, scaling, skip, sliding_window)
