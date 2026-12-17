"""Stage 2 — Pre-norm SiLU Doubly Gated Attention (DGA) layer (condition ``s``, NoPE).

Absorbs the Stage 1 ICA rotation directly into ``W_k`` and ``W_q`` at initialization, removes RoPE
(NoPE), applies pinned pre-norm SiLU on the keys followed by weightless RMSNorm (matching
``pretrain-experiment`` condition ``s``), and gives queries a per-head ``HeadRMSNorm`` whose gain
sets each head's logit temperature and per-channel scaling.

During distillation (``frozen=False``):
    k_raw = F.linear(x, k_proj).view(B, T, K, HD)
    z     = pin(k_raw)                     # batch mean/std in train (grad through stats), EMA in eval
    k     = rms_normalize(silu(z - b))     # weightless RMSNorm after SiLU (default b = 0.0)
    q     = rms_normalize(F.linear(x, q_proj, q_bias).view(B, T, H, HD)) * q_gain

After distillation, ``freeze()`` folds ``(pin_mean, pin_var, b)`` directly into ``(k_proj, k_bias)``:
    k_proj_frozen = k_proj / sqrt(pin_var + eps)
    k_bias_frozen = -pin_mean / sqrt(pin_var + eps) - b

So deployed inference is literally:
    q = rms_normalize(F.linear(x, q_proj, q_bias)) * q_gain
    k = rms_normalize(F.silu(F.linear(x, k_proj_frozen, k_bias_frozen)))

with zero runtime basis matrices, zero RoPE, and zero runtime batch/running pin ops.
"""

from __future__ import annotations

import torch
import torch.nn.functional as F
from torch import Tensor, nn

from .adapter import AttnSpec, TeacherAttention, apply_rope

DEFAULT_THRESHOLD = 0.0
PIN_MOMENTUM = 0.05
PIN_EPS = 1e-5
Q_GAIN_MIN = 1e-4


def rms_normalize(x: Tensor, eps: float = 1e-6) -> Tensor:
    """Weightless last-dim RMS normalization in FP32, returning FP32."""
    xf = x.float()
    return xf * torch.rsqrt(xf.pow(2).mean(dim=-1, keepdim=True) + eps)


def absorb_ica_weights(
    spec: AttnSpec,
    teacher_w: dict[str, Tensor | None],
    bases_per_kv: list[dict[str, Tensor | int]],
) -> tuple[Tensor, Tensor, Tensor | None]:
    """Absorb per-KV-head ICA bases directly into ``(Wq_init, Wk_init, bq_init)`` in FP32.

    For each KV head ``g`` with basis ``(W, Winv, tau, s)`` and query heads ``h`` in group ``g``:
        Wk_g = diag(s / tau) @ W @ diag(gamma_k_g) @ Wk0_g
        Wq_h = diag(s * tau) @ Winv^T @ diag(gamma_q_h) @ Wq0_h
    """
    hq, hkv, hd, d = spec.q_heads, spec.kv_heads, spec.head_dim, spec.d_model
    G = spec.gqa_groups
    Wq0 = teacher_w["Wq"].double().view(hq, hd, d)
    Wk0 = teacher_w["Wk"].double().view(hkv, hd, d)
    q_gain = teacher_w["q_gain"]
    k_gain = teacher_w["k_gain"]
    bq0 = None if teacher_w["bq"] is None else teacher_w["bq"].double().view(hq, hd)

    Wk_list = []
    Wq_list: list[Tensor | None] = [None] * hq
    bq_list: list[Tensor | None] | None = [None] * hq if bq0 is not None else None

    for g in range(hkv):
        p = bases_per_kv[g]
        W = p["W"].double()
        Winv = p["Winv"].double()
        tau = p["tau"].double()
        s = p["s"].double()

        gk = torch.ones(hd, dtype=torch.float64) if k_gain is None else k_gain[g].double()
        Wk_list.append(((s / tau)[:, None] * W) @ (gk[:, None] * Wk0[g]))

        M_q = (s * tau)[:, None] * Winv.T
        for h in range(g * G, (g + 1) * G):
            gq = torch.ones(hd, dtype=torch.float64) if q_gain is None else q_gain[h].double()
            Wq_list[h] = M_q @ (gq[:, None] * Wq0[h])
            if bq_list is not None:
                bq_list[h] = M_q @ (gq * bq0[h])

    Wq_init = torch.stack(Wq_list, dim=0).reshape(hq * hd, d).float()
    Wk_init = torch.stack(Wk_list, dim=0).reshape(hkv * hd, d).float()
    bq_init = None if bq_list is None else torch.stack(bq_list, dim=0).reshape(hq * hd).float()
    return Wq_init, Wk_init, bq_init


class DGALayer(nn.Module):
    """Pre-norm SiLU DGA (``s``, key gate) or TGA (``S``, ``q_gate=True``, Q+K gate), NoPE."""

    def __init__(
        self,
        spec: AttnSpec,
        *,
        threshold: float = DEFAULT_THRESHOLD,
        q_gate: bool = False,
        pin_q: bool = True,
        pin_eps: float = PIN_EPS,
        norm_eps: float | None = None,
    ):
        super().__init__()
        self.spec = spec
        self.threshold = float(threshold)
        self.q_gate = bool(q_gate)
        self.pin_q = bool(pin_q) and self.q_gate
        self.pin_eps = float(pin_eps)
        self.norm_eps = float(norm_eps if norm_eps is not None else spec.q_norm_eps)
        self.frozen = False

        hq, hkv, hd, d = spec.q_heads, spec.kv_heads, spec.head_dim, spec.d_model
        self.q_proj = nn.Parameter(torch.empty(hq * hd, d, dtype=torch.float32))
        self.k_proj = nn.Parameter(torch.empty(hkv * hd, d, dtype=torch.float32))
        self.q_gain = nn.Parameter(torch.ones(hq, hd, dtype=torch.float32))
        if spec.has_q_bias:
            self.q_bias = nn.Parameter(torch.zeros(hq * hd, dtype=torch.float32))
        else:
            self.register_parameter("q_bias", None)

        self.register_buffer("pin_mean", torch.zeros(hkv, hd, dtype=torch.float32))
        self.register_buffer("pin_var", torch.ones(hkv, hd, dtype=torch.float32))
        self.register_buffer("k_bias_frozen", None)
        if self.pin_q:
            self.register_buffer("q_pin_mean", torch.zeros(hq, hd, dtype=torch.float32))
            self.register_buffer("q_pin_var", torch.ones(hq, hd, dtype=torch.float32))
            self.register_buffer("q_bias_frozen", None)
        else:
            self.register_buffer("q_pin_mean", None)
            self.register_buffer("q_pin_var", None)
            self.register_buffer("q_bias_frozen", None)

    @classmethod
    def from_teacher_and_basis(
        cls,
        spec: AttnSpec,
        teacher_w: dict[str, Tensor | None],
        bases_per_kv: list[dict[str, Tensor | int]],
        *,
        threshold: float = DEFAULT_THRESHOLD,
        q_gate: bool = False,
        pin_q: bool = True,
    ) -> DGALayer:
        layer = cls(spec, threshold=threshold, q_gate=q_gate, pin_q=pin_q)
        Wq_init, Wk_init, bq_init = absorb_ica_weights(spec, teacher_w, bases_per_kv)
        with torch.no_grad():
            layer.q_proj.copy_(Wq_init)
            layer.k_proj.copy_(Wk_init)
            if layer.q_bias is not None and bq_init is not None:
                layer.q_bias.copy_(bq_init)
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
        """Initialize pinning stats and per-head ``q_gain`` scale on calibration docs."""
        sp = self.spec
        B, T, _ = x_calib.shape
        device = self.q_proj.device
        x = x_calib.to(device=device, dtype=self.k_proj.dtype)

        k_raw = F.linear(x, self.k_proj).view(B, T, sp.kv_heads, sp.head_dim).float()
        k_valid = k_raw[:, skip:].reshape(-1, sp.kv_heads, sp.head_dim)
        self.pin_mean.copy_(k_valid.mean(dim=0))
        self.pin_var.copy_(k_valid.var(dim=0, unbiased=False).clamp_min(1e-6))

        q_raw = F.linear(x, self.q_proj, self.q_bias).view(B, T, sp.q_heads, sp.head_dim).float()
        if self.q_gate:
            if self.pin_q:
                q_valid = q_raw[:, skip:].reshape(-1, sp.q_heads, sp.head_dim)
                self.q_pin_mean.copy_(q_valid.mean(dim=0))
                self.q_pin_var.copy_(q_valid.var(dim=0, unbiased=False).clamp_min(1e-6))
                z_q = (q_raw - self.q_pin_mean) * torch.rsqrt(self.q_pin_var + self.pin_eps)
                q_unit = rms_normalize(F.silu(z_q - self.threshold), self.norm_eps).transpose(1, 2)
            else:
                q_unit = rms_normalize(F.silu(q_raw - self.threshold), self.norm_eps).transpose(1, 2)
        else:
            q_unit = rms_normalize(q_raw, self.norm_eps).transpose(1, 2)
        z = (k_raw - self.pin_mean) * torch.rsqrt(self.pin_var + self.pin_eps)
        k_dga = rms_normalize(F.silu(z - self.threshold), self.norm_eps).transpose(1, 2)
        k_rep = k_dga.repeat_interleave(sp.gqa_groups, dim=1) if sp.gqa_groups > 1 else k_dga

        qh_t, kh_t = teacher.qk(x_calib.to(device), apply_norms=True)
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
            scales.append(alpha)
        return {"mean_q_gain": sum(scales) / len(scales), "min_q_gain": min(scales), "max_q_gain": max(scales)}

    def cast_working_weights(self, dtype: torch.dtype) -> None:
        """Cast ``q_proj`` and ``k_proj`` working copies to ``dtype`` (after optimizer materializes FP32 masters)."""
        self.q_proj.data = self.q_proj.data.to(dtype)
        self.k_proj.data = self.k_proj.data.to(dtype)
        if self.q_bias is not None:
            self.q_bias.data = self.q_bias.data.to(dtype)

    @torch.no_grad()
    def clamp_positive_q_gain(self, min_val: float = Q_GAIN_MIN) -> None:
        """Project ``q_gain`` onto ``[min_val, +inf)`` to keep every channel gain strictly positive."""
        self.q_gain.data.clamp_min_(min_val)

    def _pin(self, raw: Tensor, mean_buf: Tensor | None = None, var_buf: Tensor | None = None) -> Tensor:
        """Standardize ``raw`` ``[B, T, H_or_K, HD]`` in FP32 with gradients through batch stats during training."""
        if mean_buf is None:
            mean_buf = self.pin_mean
        if var_buf is None:
            var_buf = self.pin_var
        rf = raw.float()
        if self.training:
            flat = rf.reshape(-1, rf.shape[-2], rf.shape[-1])
            bm = flat.mean(dim=0)
            bv = flat.var(dim=0, unbiased=False)
            with torch.no_grad():
                mean_buf.mul_(1.0 - PIN_MOMENTUM).add_(bm, alpha=PIN_MOMENTUM)
                var_buf.mul_(1.0 - PIN_MOMENTUM).add_(bv, alpha=PIN_MOMENTUM)
            return (rf - bm) * torch.rsqrt(bv + self.pin_eps)
        return (rf - mean_buf) * torch.rsqrt(var_buf + self.pin_eps)

    def qk(self, x: Tensor, *, return_z: bool = False):
        """Compute NoPE DGA/TGA ``(q, k)`` ``[B, H, T, HD]``, ``[B, KV, T, HD]`` in FP32 (and optionally key pre-SiLU ``z``)."""
        sp = self.spec
        B, T, _ = x.shape
        xm = x.to(self.q_proj.dtype)

        if self.q_gate:
            if self.pin_q:
                if self.frozen:
                    q_pre = F.linear(xm, self.q_proj, self.q_bias_frozen.to(xm.dtype)).view(B, T, sp.q_heads, sp.head_dim).float()
                    q = (rms_normalize(F.silu(q_pre), self.norm_eps) * self.q_gain).transpose(1, 2)
                else:
                    q_raw = F.linear(xm, self.q_proj, self.q_bias).view(B, T, sp.q_heads, sp.head_dim)
                    z_q = self._pin(q_raw, self.q_pin_mean, self.q_pin_var)
                    q = (rms_normalize(F.silu(z_q - self.threshold), self.norm_eps) * self.q_gain).transpose(1, 2)
            else:
                q_raw = F.linear(xm, self.q_proj, self.q_bias).view(B, T, sp.q_heads, sp.head_dim).float()
                q = (rms_normalize(F.silu(q_raw - self.threshold), self.norm_eps) * self.q_gain).transpose(1, 2)
        else:
            q_raw = F.linear(xm, self.q_proj, self.q_bias).view(B, T, sp.q_heads, sp.head_dim)
            q = (rms_normalize(q_raw, self.norm_eps) * self.q_gain).transpose(1, 2)

        if self.frozen:
            pre_silu = F.linear(xm, self.k_proj, self.k_bias_frozen.to(xm.dtype)).view(B, T, sp.kv_heads, sp.head_dim).float()
            z = pre_silu + self.threshold
            k = rms_normalize(F.silu(pre_silu), self.norm_eps).transpose(1, 2)
        else:
            k_raw = F.linear(xm, self.k_proj).view(B, T, sp.kv_heads, sp.head_dim)
            z = self._pin(k_raw, self.pin_mean, self.pin_var)
            k = rms_normalize(F.silu(z - self.threshold), self.norm_eps).transpose(1, 2)

        return (q, k, z) if return_z else (q, k)

    def attn_logp(self, x: Tensor, mask: Tensor, *, return_all: bool = False):
        """Compute NoPE DGA log attention probabilities ``[B, H, T, T]`` in FP32 (zero-copy GQA matmul)."""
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
    def freeze(self) -> DGALayer:
        """Return a frozen copy with pinning stats and ``threshold`` folded into projection weights and biases."""
        sp = self.spec
        out = DGALayer(
            sp,
            threshold=self.threshold,
            q_gate=self.q_gate,
            pin_q=self.pin_q,
            pin_eps=self.pin_eps,
            norm_eps=self.norm_eps,
        ).to(self.q_proj.device)
        out.q_gain.copy_(self.q_gain.float())
        if out.q_bias is not None and self.q_bias is not None:
            out.q_bias.copy_(self.q_bias.float())
        out.pin_mean.copy_(self.pin_mean)
        out.pin_var.copy_(self.pin_var)
        if self.pin_q:
            out.q_pin_mean.copy_(self.q_pin_mean)
            out.q_pin_var.copy_(self.q_pin_var)

        if self.frozen:
            out.q_proj.copy_(self.q_proj.float())
            out.k_proj.copy_(self.k_proj.float())
            out.k_bias_frozen = self.k_bias_frozen.float().clone()
            if self.pin_q:
                out.q_bias_frozen = self.q_bias_frozen.float().clone()
        else:
            inv_std_k = torch.rsqrt(self.pin_var + self.pin_eps)
            wk = self.k_proj.float().view(sp.kv_heads, sp.head_dim, sp.d_model)
            out.k_proj.copy_((wk * inv_std_k[:, :, None]).reshape(sp.kv_heads * sp.head_dim, sp.d_model))
            out.k_bias_frozen = (-self.pin_mean * inv_std_k - self.threshold).reshape(sp.kv_heads * sp.head_dim)
            if self.pin_q:
                inv_std_q = torch.rsqrt(self.q_pin_var + self.pin_eps)
                wq = self.q_proj.float().view(sp.q_heads, sp.head_dim, sp.d_model)
                out.q_proj.copy_((wq * inv_std_q[:, :, None]).reshape(sp.q_heads * sp.head_dim, sp.d_model))
                bq_base = (
                    torch.zeros(sp.q_heads, sp.head_dim, device=wq.device, dtype=torch.float32)
                    if self.q_bias is None
                    else self.q_bias.float().view(sp.q_heads, sp.head_dim)
                )
                out.q_bias_frozen = ((bq_base - self.q_pin_mean) * inv_std_q - self.threshold).reshape(
                    sp.q_heads * sp.head_dim
                )
            else:
                out.q_proj.copy_(self.q_proj.float())
        out.frozen = True
        out.eval()
        return out

    def export_state(self) -> dict[str, Tensor | float | bool | None]:
        """Serialize both trainable and frozen weights for checkpointing."""
        f = self.freeze()
        state: dict[str, Tensor | float | bool | None] = {
            "q_proj": self.q_proj.detach().float().cpu(),
            "k_proj": self.k_proj.detach().float().cpu(),
            "q_gain": self.q_gain.detach().float().cpu(),
            "q_bias": None if self.q_bias is None else self.q_bias.detach().float().cpu(),
            "pin_mean": self.pin_mean.detach().float().cpu(),
            "pin_var": self.pin_var.detach().float().cpu(),
            "k_proj_frozen": f.k_proj.detach().float().cpu(),
            "k_bias_frozen": f.k_bias_frozen.detach().float().cpu(),
            "threshold": self.threshold,
            "q_gate": self.q_gate,
            "pin_q": self.pin_q,
            "pin_eps": self.pin_eps,
            "norm_eps": self.norm_eps,
        }
        if self.pin_q:
            state["q_pin_mean"] = self.q_pin_mean.detach().float().cpu()
            state["q_pin_var"] = self.q_pin_var.detach().float().cpu()
            state["q_proj_frozen"] = f.q_proj.detach().float().cpu()
            state["q_bias_frozen"] = f.q_bias_frozen.detach().float().cpu()
        return state

    @classmethod
    def from_checkpoint_state(cls, spec: AttnSpec, state: dict, *, frozen: bool = True) -> DGALayer:
        q_gate = bool(state.get("q_gate", False))
        pin_q = bool(state.get("pin_q", q_gate))
        layer = cls(
            spec,
            threshold=float(state["threshold"]),
            q_gate=q_gate,
            pin_q=pin_q,
            pin_eps=float(state.get("pin_eps", PIN_EPS)),
            norm_eps=float(state.get("norm_eps", spec.q_norm_eps)),
        )
        with torch.no_grad():
            layer.q_gain.copy_(state["q_gain"].float())
            if layer.q_bias is not None and state.get("q_bias") is not None:
                layer.q_bias.copy_(state["q_bias"].float())
            layer.pin_mean.copy_(state["pin_mean"].float())
            layer.pin_var.copy_(state["pin_var"].float())
            if pin_q:
                layer.q_pin_mean.copy_(state["q_pin_mean"].float())
                layer.q_pin_var.copy_(state["q_pin_var"].float())
            if frozen:
                layer.k_proj.copy_(state["k_proj_frozen"].float())
                layer.k_bias_frozen = state["k_bias_frozen"].float().clone()
                if pin_q:
                    layer.q_proj.copy_(state["q_proj_frozen"].float())
                    layer.q_bias_frozen = state["q_bias_frozen"].float().clone()
                else:
                    layer.q_proj.copy_(state["q_proj"].float())
                layer.frozen = True
            else:
                layer.q_proj.copy_(state["q_proj"].float())
                layer.k_proj.copy_(state["k_proj"].float())
                layer.frozen = False
        return layer
