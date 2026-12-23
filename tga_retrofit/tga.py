"""Stage 2 — Canonical Split-TGA (sTGA / condition ``DB``) attention layer (NoPE).

Absorbs separate Stage 1 per-head Q-ICA and per-KV-head K-ICA bases into ``W_q``, ``W_k``,
per-head Hyperball bilinear routing matrices ``B_h in R^{HD x HD}``, and per-head static query
biases ``q_sink in R^{HD}``, removes RoPE (NoPE), and places pinned pre-norm SiLU on both queries
and keys:

During distillation (``frozen=False``):
    z_q   = pin_q(F.linear(x, q_proj, q_bias).view(B, T, H, HD))
    u     = rms_normalize(silu(z_q)) * q_gain            # q_gain >= Q_GAIN_MIN
    q     = einsum("bthd,hde->bthe", u, B) + q_sink
    z_k   = pin_k(F.linear(x, k_proj).view(B, T, KV, HD))
    k     = rms_normalize(silu(z_k))

After distillation, ``freeze()`` folds both key and query pinning statistics directly into linear
weights and biases (``k_proj``/``k_bias_frozen`` and ``q_proj``/``q_bias_frozen``), leaving pure
condition-``DB`` inference with zero runtime pinning ops and zero change to the KV cache.
"""

from __future__ import annotations

import math

import torch
import torch.nn.functional as F
from torch import Tensor, nn

from .adapter import AttnSpec, TeacherAttention, apply_rope

PIN_MOMENTUM = 0.05
PIN_EPS = 1e-5
Q_GAIN_MIN = 1e-4


def rms_normalize(x: Tensor, eps: float = 1e-6) -> Tensor:
    """Weightless last-dim RMS normalization in FP32, returning FP32."""
    xf = x.float()
    return xf * torch.rsqrt(xf.pow(2).mean(dim=-1, keepdim=True) + eps)


def absorb_qk_ica_weights(
    spec: AttnSpec,
    teacher_w: dict[str, Tensor | None],
    q_bases_per_h: list[dict[str, Tensor | int]],
    k_bases_per_kv: list[dict[str, Tensor | int]],
) -> tuple[Tensor, Tensor, Tensor | None, Tensor, Tensor]:
    """Absorb separate per-query-head Q-ICA and per-KV-head K-ICA bases into sTGA initial weights.

    Given ``k_T - mu_K = W_K^{-1} diag(s_K tau_K) z_K`` and ``q_T = mu_Q + W_Q^{-1} diag(s_Q tau_Q) z_Q``:
        Wk_g       = diag(s_K / tau_K) @ W_K @ diag(gamma_k_g) @ Wk0_g
        Wq_h       = diag(s_Q / tau_Q) @ W_Q @ diag(gamma_q_h) @ Wq0_h
        B_raw_h    = diag(s_Q * tau_Q) @ W_Q^{-T} @ W_K^{-1} @ diag(s_K * tau_K)
        b_sink_raw = (mu_Q @ W_K^{-1}) * (s_K * tau_K)

    ``B_raw_h`` is rescaled to exact Hyperball Frobenius radius ``sqrt(head_dim)`` per head, and
    ``b_sink_raw`` is scaled by the same per-head factor so ``(z_Q @ B_init + b_sink_init) @ z_K^T``
    matches ``q_T @ (k_T - mu_K)^T`` up to one scalar per head (calibrated by ``q_gain``).
    """
    hq, hkv, hd, d = spec.q_heads, spec.kv_heads, spec.head_dim, spec.d_model
    G = spec.gqa_groups
    Wq0 = teacher_w["Wq"].double().view(hq, hd, d)
    Wk0 = teacher_w["Wk"].double().view(hkv, hd, d)
    q_gain = teacher_w["q_gain"]
    k_gain = teacher_w["k_gain"]
    bq0 = None if teacher_w["bq"] is None else teacher_w["bq"].double().view(hq, hd)

    target_radius = math.sqrt(hd)
    Wk_list: list[Tensor] = []
    Wq_list: list[Tensor | None] = [None] * hq
    bq_list: list[Tensor | None] | None = [None] * hq if bq0 is not None else None
    B_list: list[Tensor | None] = [None] * hq
    sink_list: list[Tensor | None] = [None] * hq

    for g in range(hkv):
        pk = k_bases_per_kv[g]
        Wk_ica = pk["W"].double()
        Wk_inv = pk["Winv"].double()
        tau_k = pk["tau"].double()
        s_k = pk["s"].double()

        gk = torch.ones(hd, dtype=torch.float64) if k_gain is None else k_gain[g].double()
        Wk_list.append(((s_k / tau_k)[:, None] * Wk_ica) @ (gk[:, None] * Wk0[g]))

        R_k = Wk_inv * (s_k * tau_k)[None, :]  # [HD, HD]: maps z_K^T -> (k_T - mu_K)^T
        for h in range(g * G, (g + 1) * G):
            pq = q_bases_per_h[h]
            Wq_ica = pq["W"].double()
            Wq_inv = pq["Winv"].double()
            mu_q = pq["mu"].double()
            tau_q = pq["tau"].double()
            s_q = pq["s"].double()

            gq = torch.ones(hd, dtype=torch.float64) if q_gain is None else q_gain[h].double()
            M_q = (s_q / tau_q)[:, None] * Wq_ica
            Wq_list[h] = M_q @ (gq[:, None] * Wq0[h])
            if bq_list is not None:
                bq_list[h] = M_q @ (gq * bq0[h])

            B_raw = ((s_q * tau_q)[:, None] * Wq_inv.T) @ R_k
            sink_raw = mu_q @ R_k
            bnorm = B_raw.norm().clamp_min(1e-12)
            scale = target_radius / bnorm
            B_list[h] = B_raw * scale
            sink_list[h] = sink_raw * scale

    Wq_init = torch.stack(Wq_list, dim=0).reshape(hq * hd, d).float()
    Wk_init = torch.stack(Wk_list, dim=0).reshape(hkv * hd, d).float()
    bq_init = None if bq_list is None else torch.stack(bq_list, dim=0).reshape(hq * hd).float()
    B_init = torch.stack(B_list, dim=0).float()
    b_sink_init = torch.stack(sink_list, dim=0).float()
    return Wq_init, Wk_init, bq_init, B_init, b_sink_init


class TGALayer(nn.Module):
    """Canonical Split-TGA (sTGA / condition ``DB``) layer: NoPE + pinned Q/K SiLU + Hyperball ``B_h`` + ``q_sink``."""

    def __init__(
        self,
        spec: AttnSpec,
        *,
        pin_eps: float = PIN_EPS,
        norm_eps: float | None = None,
    ):
        super().__init__()
        self.spec = spec
        self.pin_eps = float(pin_eps)
        self.norm_eps = float(norm_eps if norm_eps is not None else spec.q_norm_eps)
        self.frozen = False

        hq, hkv, hd, d = spec.q_heads, spec.kv_heads, spec.head_dim, spec.d_model
        self.q_proj = nn.Parameter(torch.empty(hq * hd, d, dtype=torch.float32))
        self.k_proj = nn.Parameter(torch.empty(hkv * hd, d, dtype=torch.float32))
        self.q_bilinear = nn.ParameterList(
            [nn.Parameter(torch.eye(hd, dtype=torch.float32)) for _ in range(hq)]
        )
        self.q_gain = nn.Parameter(torch.ones(hq, hd, dtype=torch.float32))
        self.q_sink = nn.Parameter(torch.zeros(hq, hd, dtype=torch.float32))
        if spec.has_q_bias:
            self.q_bias = nn.Parameter(torch.zeros(hq * hd, dtype=torch.float32))
        else:
            self.register_parameter("q_bias", None)

        self.register_buffer("pin_mean", torch.zeros(hkv, hd, dtype=torch.float32))
        self.register_buffer("pin_var", torch.ones(hkv, hd, dtype=torch.float32))
        self.register_buffer("k_bias_frozen", None)

        self.register_buffer("q_pin_mean", torch.zeros(hq, hd, dtype=torch.float32))
        self.register_buffer("q_pin_var", torch.ones(hq, hd, dtype=torch.float32))
        self.register_buffer("q_bias_frozen", None)

    def matrices(self) -> list[nn.Parameter]:
        """2D matrices trained on Hyperball spheres by ``NorMuonH``."""
        return [self.q_proj, self.k_proj, *self.q_bilinear]

    def unconstrained_params(self) -> list[nn.Parameter]:
        """Unconstrained bias and sink parameters trained by ``NAdam``."""
        out: list[nn.Parameter] = [self.q_sink]
        if self.q_bias is not None:
            out.append(self.q_bias)
        return out

    @classmethod
    def from_teacher_and_basis(
        cls,
        spec: AttnSpec,
        teacher_w: dict[str, Tensor | None],
        q_bases_per_h: list[dict[str, Tensor | int]],
        k_bases_per_kv: list[dict[str, Tensor | int]],
    ) -> TGALayer:
        layer = cls(spec)
        Wq_init, Wk_init, bq_init, B_init, sink_init = absorb_qk_ica_weights(
            spec, teacher_w, q_bases_per_h, k_bases_per_kv
        )
        with torch.no_grad():
            layer.q_proj.copy_(Wq_init)
            layer.k_proj.copy_(Wk_init)
            if layer.q_bias is not None and bq_init is not None:
                layer.q_bias.copy_(bq_init)
            for h, bh in enumerate(layer.q_bilinear):
                bh.copy_(B_init[h])
            layer.q_sink.copy_(sink_init)
        return layer

    @torch.no_grad()
    def calibrate_init(
        self,
        teacher: TeacherAttention,
        x_calib: Tensor,
        cos: Tensor | None,
        sin: Tensor | None,
        mask: Tensor,
        skip: int,
    ) -> dict[str, float]:
        """Initialize Q/K pinning stats and calibrate per-head ``q_gain`` & ``q_sink`` scale on calibration docs."""
        sp = self.spec
        B, T, _ = x_calib.shape
        device = self.q_proj.device
        x = x_calib.to(device=device, dtype=self.k_proj.dtype)

        k_raw = F.linear(x, self.k_proj).view(B, T, sp.kv_heads, sp.head_dim).float()
        k_valid = k_raw[:, skip:].reshape(-1, sp.kv_heads, sp.head_dim)
        self.pin_mean.copy_(k_valid.mean(dim=0))
        self.pin_var.copy_(k_valid.var(dim=0, unbiased=False).clamp_min(1e-6))

        q_raw = F.linear(x, self.q_proj, self.q_bias).view(B, T, sp.q_heads, sp.head_dim).float()
        q_valid = q_raw[:, skip:].reshape(-1, sp.q_heads, sp.head_dim)
        self.q_pin_mean.copy_(q_valid.mean(dim=0))
        self.q_pin_var.copy_(q_valid.var(dim=0, unbiased=False).clamp_min(1e-6))

        was_training = self.training
        self.eval()
        self.q_gain.fill_(1.0)
        q_unit, k_tga = self.qk(x)
        self.train(was_training)
        k_rep = k_tga.repeat_interleave(sp.gqa_groups, dim=1) if sp.gqa_groups > 1 else k_tga

        qh_t, kh_t = teacher.qk(x_calib.to(device))
        qt_t = apply_rope(qh_t.transpose(1, 2), cos, sin)
        kt_t = apply_rope(kh_t.transpose(1, 2), cos, sin)
        if sp.gqa_groups > 1:
            kt_t = kt_t.repeat_interleave(sp.gqa_groups, dim=1)
        lg_t = torch.matmul(qt_t, kt_t.transpose(-1, -2)) * sp.scaling
        lg_s = torch.matmul(q_unit, k_rep.transpose(-1, -2)) * sp.scaling

        valid_mask = mask.clone()
        valid_mask[:skip, :] = False
        scales = []
        for h in range(sp.q_heads):
            lt = lg_t[:, h][:, valid_mask]
            ls = lg_s[:, h][:, valid_mask]
            lt_c = lt - lt.mean(dim=-1, keepdim=True)
            ls_c = ls - ls.mean(dim=-1, keepdim=True)
            std_ratio = (lt_c.std() / ls_c.std().clamp_min(1e-6)).item()
            cov_scale = ((lt_c * ls_c).mean() / ls_c.pow(2).mean().clamp_min(1e-6)).item()
            alpha = max(0.35 * std_ratio, min(1.5 * std_ratio, cov_scale if cov_scale > 0 else std_ratio))
            self.q_gain[h].fill_(alpha)
            self.q_sink[h].mul_(alpha)
            scales.append(alpha)
        return {"mean_q_gain": sum(scales) / len(scales), "min_q_gain": min(scales), "max_q_gain": max(scales)}

    def cast_working_weights(self, dtype: torch.dtype) -> None:
        """Cast working 2D projections (and optional ``q_bias``) to ``dtype`` after optimizer materialization."""
        self.q_proj.data = self.q_proj.data.to(dtype)
        self.k_proj.data = self.k_proj.data.to(dtype)
        if self.q_bias is not None:
            self.q_bias.data = self.q_bias.data.to(dtype)
        for bh in self.q_bilinear:
            bh.data = bh.data.to(dtype)

    @torch.no_grad()
    def clamp_positive_q_gain(self, min_val: float = Q_GAIN_MIN) -> None:
        """Project ``q_gain`` onto ``[min_val, +inf)`` to keep every channel gain strictly positive."""
        self.q_gain.data.clamp_min_(min_val)

    def _pin_stats(self, raw: Tensor, mean: Tensor, var: Tensor) -> Tensor:
        """Standardize ``raw`` ``[B, T, heads, HD]`` in FP32 with gradients through batch stats during training."""
        rf = raw.float()
        if self.training:
            flat = rf.reshape(-1, rf.shape[-2], rf.shape[-1])
            bm = flat.mean(dim=0)
            bv = flat.var(dim=0, unbiased=False)
            with torch.no_grad():
                mean.mul_(1.0 - PIN_MOMENTUM).add_(bm, alpha=PIN_MOMENTUM)
                var.mul_(1.0 - PIN_MOMENTUM).add_(bv, alpha=PIN_MOMENTUM)
            return (rf - bm) * torch.rsqrt(bv + self.pin_eps)
        return (rf - mean) * torch.rsqrt(var + self.pin_eps)

    def _pin(self, k_raw: Tensor) -> Tensor:
        return self._pin_stats(k_raw, self.pin_mean, self.pin_var)

    def _pin_q(self, q_raw: Tensor) -> Tensor:
        return self._pin_stats(q_raw, self.q_pin_mean, self.q_pin_var)

    def stacked_bilinear(self) -> Tensor:
        """Stack per-head bilinear matrices as ``[H, HD, HD]`` in FP32."""
        return torch.stack([bh.float() for bh in self.q_bilinear], dim=0)

    def qk_parts(self, x: Tensor) -> tuple[Tensor, Tensor, Tensor, Tensor, Tensor]:
        """Compute ``(u, q, k, z_q, z_k)`` in FP32.

        - ``u``: ``[B, H, T, HD]`` gated query neurons ``rms_normalize(silu(z_q)) * q_gain``
        - ``q``: ``[B, H, T, HD]`` routed queries ``u @ B_h + q_sink`` passed to SDPA
        - ``k``: ``[B, KV, T, HD]`` gated key neurons ``rms_normalize(silu(z_k))``
        - ``z_q``: ``[B, T, H, HD]`` pinned pre-SiLU query inputs
        - ``z_k``: ``[B, T, KV, HD]`` pinned pre-SiLU key inputs
        """
        sp = self.spec
        B, T, _ = x.shape
        xm = x.to(self.q_proj.dtype)

        if self.frozen:
            assert self.q_bias_frozen is not None and self.k_bias_frozen is not None
            z_q = F.linear(xm, self.q_proj, self.q_bias_frozen.to(xm.dtype)).view(B, T, sp.q_heads, sp.head_dim).float()
            z_k = F.linear(xm, self.k_proj, self.k_bias_frozen.to(xm.dtype)).view(B, T, sp.kv_heads, sp.head_dim).float()
        else:
            q_raw = F.linear(xm, self.q_proj, self.q_bias).view(B, T, sp.q_heads, sp.head_dim)
            k_raw = F.linear(xm, self.k_proj).view(B, T, sp.kv_heads, sp.head_dim)
            z_q = self._pin_q(q_raw)
            z_k = self._pin(k_raw)

        u_bthd = rms_normalize(F.silu(z_q), self.norm_eps) * self.q_gain.float()
        q_bthd = torch.einsum("bthd,hde->bthe", u_bthd, self.stacked_bilinear()) + self.q_sink.float()
        k = rms_normalize(F.silu(z_k), self.norm_eps).transpose(1, 2)
        return u_bthd.transpose(1, 2), q_bthd.transpose(1, 2), k, z_q, z_k

    def qk(self, x: Tensor, *, return_z: bool = False):
        """Compute NoPE sTGA ``(q, k)`` ``[B, H, T, HD]``, ``[B, KV, T, HD]`` in FP32 (and optionally key ``z_k``)."""
        _u, q, k, _zq, z_k = self.qk_parts(x)
        return (q, k, z_k) if return_z else (q, k)

    def attn_logp(self, x: Tensor, mask: Tensor, *, return_all: bool = False):
        """Compute NoPE sTGA log attention probabilities ``[B, H, T, T]`` in FP32 (zero-copy GQA matmul)."""
        sp = self.spec
        q, k, z = self.qk(x, return_z=True)
        B, H, T, HD = q.shape
        KV, G = sp.kv_heads, sp.gqa_groups
        qg = q.view(B, KV, G, T, HD)
        kg = k.unsqueeze(2)
        if self.q_proj.dtype in (torch.bfloat16, torch.float16) and q.device.type in ("cuda", "mps"):
            logits = torch.matmul(qg.to(self.q_proj.dtype), kg.to(self.q_proj.dtype).transpose(-1, -2)).float()
        else:
            logits = torch.matmul(qg, kg.transpose(-1, -2))
        logits = logits.reshape(B, H, T, T) * sp.scaling
        lp = logits.masked_fill(~mask, -1e9).log_softmax(dim=-1)
        return (lp, q, k, z) if return_all else lp

    @torch.no_grad()
    def freeze(self) -> TGALayer:
        """Return a frozen copy with both K and Q pinning stats folded into linear+bias weights."""
        sp = self.spec
        out = TGALayer(sp, pin_eps=self.pin_eps, norm_eps=self.norm_eps).to(self.q_proj.device)
        out.q_gain.copy_(self.q_gain.float())
        out.q_sink.copy_(self.q_sink.float())
        for dst, src in zip(out.q_bilinear, self.q_bilinear):
            dst.copy_(src.float())
        out.pin_mean.copy_(self.pin_mean)
        out.pin_var.copy_(self.pin_var)
        out.q_pin_mean.copy_(self.q_pin_mean)
        out.q_pin_var.copy_(self.q_pin_var)
        if out.q_bias is not None and self.q_bias is not None:
            out.q_bias.copy_(self.q_bias.float())

        if self.frozen:
            assert self.q_bias_frozen is not None and self.k_bias_frozen is not None
            out.q_proj.copy_(self.q_proj.float())
            out.q_bias_frozen = self.q_bias_frozen.float().clone()
            out.k_proj.copy_(self.k_proj.float())
            out.k_bias_frozen = self.k_bias_frozen.float().clone()
        else:
            inv_std_q = torch.rsqrt(self.q_pin_var + self.pin_eps)
            wq = self.q_proj.float().view(sp.q_heads, sp.head_dim, sp.d_model)
            out.q_proj.copy_((wq * inv_std_q[:, :, None]).reshape(sp.q_heads * sp.head_dim, sp.d_model))
            qb0 = (
                torch.zeros(sp.q_heads, sp.head_dim, device=self.q_proj.device, dtype=torch.float32)
                if self.q_bias is None
                else self.q_bias.float().view(sp.q_heads, sp.head_dim)
            )
            out.q_bias_frozen = ((qb0 - self.q_pin_mean) * inv_std_q).reshape(sp.q_heads * sp.head_dim)

            inv_std_k = torch.rsqrt(self.pin_var + self.pin_eps)
            wk = self.k_proj.float().view(sp.kv_heads, sp.head_dim, sp.d_model)
            out.k_proj.copy_((wk * inv_std_k[:, :, None]).reshape(sp.kv_heads * sp.head_dim, sp.d_model))
            out.k_bias_frozen = (-self.pin_mean * inv_std_k).reshape(sp.kv_heads * sp.head_dim)

        out.frozen = True
        out.eval()
        return out

    def export_state(self) -> dict[str, Tensor | float | None]:
        """Serialize both trainable and frozen weights for checkpointing."""
        f = self.freeze()
        assert f.q_bias_frozen is not None and f.k_bias_frozen is not None
        return {
            "q_proj": self.q_proj.detach().float().cpu(),
            "k_proj": self.k_proj.detach().float().cpu(),
            "q_bilinear": torch.stack([bh.detach().float().cpu() for bh in self.q_bilinear], dim=0),
            "q_gain": self.q_gain.detach().float().cpu(),
            "q_sink": self.q_sink.detach().float().cpu(),
            "q_bias": None if self.q_bias is None else self.q_bias.detach().float().cpu(),
            "pin_mean": self.pin_mean.detach().float().cpu(),
            "pin_var": self.pin_var.detach().float().cpu(),
            "q_pin_mean": self.q_pin_mean.detach().float().cpu(),
            "q_pin_var": self.q_pin_var.detach().float().cpu(),
            "q_proj_frozen": f.q_proj.detach().float().cpu(),
            "q_bias_frozen": f.q_bias_frozen.detach().float().cpu(),
            "k_proj_frozen": f.k_proj.detach().float().cpu(),
            "k_bias_frozen": f.k_bias_frozen.detach().float().cpu(),
            "pin_eps": self.pin_eps,
            "norm_eps": self.norm_eps,
        }

    @classmethod
    def from_checkpoint_state(cls, spec: AttnSpec, state: dict, *, frozen: bool = True) -> TGALayer:
        layer = cls(
            spec,
            pin_eps=float(state.get("pin_eps", PIN_EPS)),
            norm_eps=float(state.get("norm_eps", spec.q_norm_eps)),
        )
        with torch.no_grad():
            b_tensor = state["q_bilinear"].float()
            for h, bh in enumerate(layer.q_bilinear):
                bh.copy_(b_tensor[h])
            layer.q_gain.copy_(state["q_gain"].float())
            layer.q_sink.copy_(state["q_sink"].float())
            if layer.q_bias is not None and state.get("q_bias") is not None:
                layer.q_bias.copy_(state["q_bias"].float())
            layer.pin_mean.copy_(state["pin_mean"].float())
            layer.pin_var.copy_(state["pin_var"].float())
            layer.q_pin_mean.copy_(state["q_pin_mean"].float())
            layer.q_pin_var.copy_(state["q_pin_var"].float())
            if frozen:
                layer.q_proj.copy_(state["q_proj_frozen"].float())
                layer.q_bias_frozen = state["q_bias_frozen"].float().clone()
                layer.k_proj.copy_(state["k_proj_frozen"].float())
                layer.k_bias_frozen = state["k_bias_frozen"].float().clone()
                layer.frozen = True
            else:
                layer.q_proj.copy_(state["q_proj"].float())
                layer.k_proj.copy_(state["k_proj"].float())
                layer.frozen = False
        return layer
