"""Stage 2 — Pre-norm SiLU Doubly Gated Attention (DGA) layer (condition ``s``, NoPE).

Absorbs the Stage 1 ICA rotation directly into ``W_k`` and ``W_q`` at initialization, removes RoPE
(NoPE), applies pinned pre-norm SiLU on the keys followed by weightless RMSNorm (matching
``pretrain-experiment`` condition ``s``), and gives queries a per-head ``HeadRMSNorm`` whose gain
sets each head's logit temperature and per-channel scaling.

During distillation (``frozen=False``):
    k_raw = F.linear(x, k_proj).view(B, T, K, HD)
    z     = pin(k_raw)                     # batch mean/std in train (grad through stats), EMA in eval
    k     = rms_normalize(silu(z - b))     # weightless RMSNorm after SiLU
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

from .adapter import AttnSpec, TeacherAttention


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
    Wq_list = [None] * hq
    bq_list = [None] * hq if bq0 is not None else None

    for g in range(hkv):
        p = bases_per_kv[g]
        W = p["W"].double()       # [hd, hd]
        Winv = p["Winv"].double() # [hd, hd]
        tau = p["tau"].double()   # [hd]
        s = p["s"].double()       # [hd]

        gk = torch.ones(hd, dtype=torch.float64) if k_gain is None else k_gain[g].double()
        Wk_eff = gk[:, None] * Wk0[g]  # [hd, d]
        M_k = (s / tau)[:, None] * W   # [hd, hd]
        Wk_list.append(M_k @ Wk_eff)

        M_q = (s * tau)[:, None] * Winv.T  # [hd, hd]
        for h in range(g * G, (g + 1) * G):
            gq = torch.ones(hd, dtype=torch.float64) if q_gain is None else q_gain[h].double()
            Wq_eff = gq[:, None] * Wq0[h]
            Wq_list[h] = M_q @ Wq_eff
            if bq_list is not None:
                bq_list[h] = M_q @ (gq * bq0[h])

    Wq_init = torch.stack(Wq_list, dim=0).reshape(hq * hd, d).float()
    Wk_init = torch.stack(Wk_list, dim=0).reshape(hkv * hd, d).float()
    bq_init = None if bq_list is None else torch.stack(bq_list, dim=0).reshape(hq * hd).float()
    return Wq_init, Wk_init, bq_init


class DGALayer(nn.Module):
    """Pre-norm SiLU Doubly Gated Attention layer (NoPE) with ICA-absorbed projections."""

    def __init__(
        self,
        spec: AttnSpec,
        *,
        threshold: float = 1.0,
        pin: bool = True,
        pin_momentum: float = 0.05,
        pin_eps: float = 1e-5,
        norm_eps: float | None = None,
    ):
        super().__init__()
        self.spec = spec
        self.threshold = float(threshold)
        self.pin_enabled = bool(pin)
        self.pin_momentum = float(pin_momentum)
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

        # Running statistics for the pinned gate (always FP32)
        self.register_buffer("pin_mean", torch.zeros(hkv, hd, dtype=torch.float32))
        self.register_buffer("pin_var", torch.ones(hkv, hd, dtype=torch.float32))
        # Optional frozen bias when exported (None while unfrozen)
        self.register_buffer("k_bias_frozen", None)

    @classmethod
    def from_teacher_and_basis(
        cls,
        spec: AttnSpec,
        teacher_w: dict[str, Tensor | None],
        bases_per_kv: list[dict[str, Tensor | int]],
        *,
        threshold: float = 1.0,
        pin: bool = True,
        pin_momentum: float = 0.05,
    ) -> DGALayer:
        layer = cls(spec, threshold=threshold, pin=pin, pin_momentum=pin_momentum)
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
        """Initialize ``pin_mean``, ``pin_var``, and per-head ``q_gain`` scale on calibration docs.

        Sets ``pin_mean`` and ``pin_var`` to exact empirical pre-SiLU statistics on ``x_calib[:, skip:]``,
        and sets each head's uniform ``q_gain[h]`` scalar so the untrained student's causal logit scale
        matches the teacher's logit scale (preventing cold-start softmax temperature mismatch).
        """
        sp = self.spec
        B, T, _ = x_calib.shape
        device = self.q_proj.device
        x = x_calib.to(device=device, dtype=self.k_proj.dtype)

        # 1. Exact initial pinning statistics
        k_raw = F.linear(x, self.k_proj).view(B, T, sp.kv_heads, sp.head_dim).float()
        k_valid = k_raw[:, skip:].reshape(-1, sp.kv_heads, sp.head_dim)
        self.pin_mean.copy_(k_valid.mean(dim=0))
        self.pin_var.copy_(k_valid.var(dim=0, unbiased=False).clamp_min(1e-6))

        # 2. Match per-head logit temperature against teacher on valid causal entries
        q_raw = F.linear(x, self.q_proj, self.q_bias).view(B, T, sp.q_heads, sp.head_dim).float()
        q_unit = rms_normalize(q_raw, self.norm_eps).transpose(1, 2)  # [B, H, T, HD]
        if self.pin_enabled:
            z = (k_raw - self.pin_mean) * torch.rsqrt(self.pin_var + self.pin_eps)
        else:
            z = k_raw - self.pin_mean
        k_dga = rms_normalize(F.silu(z - self.threshold), self.norm_eps).transpose(1, 2)  # [B, KV, T, HD]
        k_rep = k_dga.repeat_interleave(sp.gqa_groups, dim=1) if sp.gqa_groups > 1 else k_dga

        # Teacher logits
        qh_t, kh_t = teacher.qk(x_calib.to(device), apply_norms=True)
        from .adapter import apply_rope
        qt_t = apply_rope(qh_t.transpose(1, 2), cos, sin)
        kt_t = apply_rope(kh_t.transpose(1, 2), cos, sin)
        if sp.gqa_groups > 1:
            kt_t = kt_t.repeat_interleave(sp.gqa_groups, dim=1)
        lg_t = torch.matmul(qt_t, kt_t.transpose(-1, -2)) * sp.scaling
        lg_s = torch.matmul(q_unit, k_rep.transpose(-1, -2)) * sp.scaling

        # Restrict to causal valid query positions >= skip
        valid_mask = mask.clone()
        valid_mask[:skip, :] = False
        scales = []
        for h in range(sp.q_heads):
            lt = lg_t[:, h][:, valid_mask]  # [B, M]
            ls = lg_s[:, h][:, valid_mask]
            # Per-row (per-query) centred logit std ratio, since softmax ignores additive row shifts
            # Approximate via overall variance on valid pairs; robust and positive
            lt_c = lt - lt.mean(dim=-1, keepdim=True)
            ls_c = ls - ls.mean(dim=-1, keepdim=True)
            std_ratio = (lt_c.std() / ls_c.std().clamp_min(1e-6)).item()
            cov_scale = ((lt_c * ls_c).mean() / ls_c.pow(2).mean().clamp_min(1e-6)).item()
            # Use OLS cov/var when positively correlated, bounded cleanly near std_ratio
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

    def _pin(self, k_raw: Tensor) -> Tensor:
        """Standardize ``k_raw`` ``[B, T, K, HD]`` in FP32 with gradients through batch stats during training."""
        kf = k_raw.float()
        if not self.pin_enabled:
            return kf - self.pin_mean
        if self.training:
            flat = kf.reshape(-1, kf.shape[-2], kf.shape[-1])
            bm = flat.mean(dim=0)
            bv = flat.var(dim=0, unbiased=False)
            with torch.no_grad():
                m = self.pin_momentum
                self.pin_mean.mul_(1.0 - m).add_(bm, alpha=m)
                self.pin_var.mul_(1.0 - m).add_(bv, alpha=m)
            return (kf - bm) * torch.rsqrt(bv + self.pin_eps)
        return (kf - self.pin_mean) * torch.rsqrt(self.pin_var + self.pin_eps)

    def qk(self, x: Tensor, *, return_z: bool = False):
        """Compute NoPE DGA ``(q, k)`` ``[B, H, T, HD]``, ``[B, KV, T, HD]`` in FP32 (and optionally pre-SiLU ``z``)."""
        sp = self.spec
        B, T, _ = x.shape
        xm = x.to(self.q_proj.dtype)
        q_raw = F.linear(xm, self.q_proj, self.q_bias).view(B, T, sp.q_heads, sp.head_dim)
        q = (rms_normalize(q_raw, self.norm_eps) * self.q_gain).transpose(1, 2)  # [B, H, T, HD]

        if self.frozen:
            pre_silu = F.linear(xm, self.k_proj, self.k_bias_frozen.to(xm.dtype)).view(B, T, sp.kv_heads, sp.head_dim).float()
            z = pre_silu + self.threshold
            k = rms_normalize(F.silu(pre_silu), self.norm_eps).transpose(1, 2)
        else:
            k_raw = F.linear(xm, self.k_proj).view(B, T, sp.kv_heads, sp.head_dim)
            z = self._pin(k_raw)
            k = rms_normalize(F.silu(z - self.threshold), self.norm_eps).transpose(1, 2)

        if return_z:
            return q, k, z
        return q, k

    def attn_logp(self, x: Tensor, mask: Tensor, *, return_all: bool = False, return_lse: bool = False):
        """Compute NoPE DGA log attention probabilities ``[B, H, T, T]`` in FP32 (zero-copy GQA matmul)."""
        sp = self.spec
        q, k, z = self.qk(x, return_z=True)
        B, H, T, HD = q.shape
        KV, G = sp.kv_heads, sp.gqa_groups
        # Reshape q -> [B, KV, G, T, HD] and broadcast k -> [B, KV, 1, T, HD] without copying k
        qg = q.view(B, KV, G, T, HD)
        kg = k.unsqueeze(2)
        if self.q_proj.dtype in (torch.bfloat16, torch.float16) and q.device.type in ("cuda", "mps"):
            logits = torch.matmul(qg.to(self.q_proj.dtype), kg.to(self.q_proj.dtype).transpose(-1, -2)).float()
        else:
            logits = torch.matmul(qg, kg.transpose(-1, -2))
        logits = logits.reshape(B, H, T, T) * sp.scaling
        masked = logits.masked_fill(~mask, -1e9)
        if return_lse:
            lse = masked.logsumexp(dim=-1)
            lp = masked - lse.unsqueeze(-1)
            if return_all:
                return lp, q, k, z, lse
            return lp, lse
        lp = masked.log_softmax(dim=-1)
        if return_all:
            return lp, q, k, z
        return lp

    @torch.no_grad()
    def freeze(self) -> DGALayer:
        """Return a frozen copy with ``(pin_mean, pin_var, threshold)`` folded into ``(k_proj, k_bias_frozen)``.

        Deployed inference then executes pure condition-``s`` attention:
            ``k = rms_normalize(silu(F.linear(x, k_proj, k_bias_frozen)))``
        with zero runtime pinning or basis overhead.
        """
        sp = self.spec
        out = DGALayer(
            sp,
            threshold=self.threshold,
            pin=self.pin_enabled,
            pin_momentum=self.pin_momentum,
            pin_eps=self.pin_eps,
            norm_eps=self.norm_eps,
        ).to(self.q_proj.device)
        out.q_proj.copy_(self.q_proj.float())
        out.q_gain.copy_(self.q_gain.float())
        if out.q_bias is not None and self.q_bias is not None:
            out.q_bias.copy_(self.q_bias.float())
        out.pin_mean.copy_(self.pin_mean)
        out.pin_var.copy_(self.pin_var)

        if self.frozen:
            out.k_proj.copy_(self.k_proj.float())
            out.k_bias_frozen = self.k_bias_frozen.float().clone()
        else:
            if self.pin_enabled:
                inv_std = torch.rsqrt(self.pin_var + self.pin_eps)  # [KV, HD]
            else:
                inv_std = torch.ones_like(self.pin_var)
            wk = self.k_proj.float().view(sp.kv_heads, sp.head_dim, sp.d_model)
            wk_f = (wk * inv_std[:, :, None]).reshape(sp.kv_heads * sp.head_dim, sp.d_model)
            bk_f = (-self.pin_mean * inv_std - self.threshold).reshape(sp.kv_heads * sp.head_dim)
            out.k_proj.copy_(wk_f)
            out.k_bias_frozen = bk_f
        out.frozen = True
        out.eval()
        return out

    def export_state(self) -> dict[str, Tensor | float | bool | None]:
        """Serialize both trainable and frozen weights for checkpointing."""
        f = self.freeze()
        return {
            "q_proj": self.q_proj.detach().float().cpu(),
            "k_proj": self.k_proj.detach().float().cpu(),
            "q_gain": self.q_gain.detach().float().cpu(),
            "q_bias": None if self.q_bias is None else self.q_bias.detach().float().cpu(),
            "pin_mean": self.pin_mean.detach().float().cpu(),
            "pin_var": self.pin_var.detach().float().cpu(),
            "k_proj_frozen": f.k_proj.detach().float().cpu(),
            "k_bias_frozen": f.k_bias_frozen.detach().float().cpu(),
            "threshold": self.threshold,
            "pin": self.pin_enabled,
            "pin_eps": self.pin_eps,
            "norm_eps": self.norm_eps,
        }

    @classmethod
    def from_checkpoint_state(cls, spec: AttnSpec, state: dict, *, frozen: bool = True) -> DGALayer:
        layer = cls(
            spec,
            threshold=float(state["threshold"]),
            pin=bool(state["pin"]),
            pin_eps=float(state.get("pin_eps", 1e-5)),
            norm_eps=float(state.get("norm_eps", spec.q_norm_eps)),
        )
        with torch.no_grad():
            layer.q_proj.copy_(state["q_proj"].float())
            layer.q_gain.copy_(state["q_gain"].float())
            if layer.q_bias is not None and state.get("q_bias") is not None:
                layer.q_bias.copy_(state["q_bias"].float())
            layer.pin_mean.copy_(state["pin_mean"].float())
            layer.pin_var.copy_(state["pin_var"].float())
            if frozen:
                layer.k_proj.copy_(state["k_proj_frozen"].float())
                layer.k_bias_frozen = state["k_bias_frozen"].float().clone()
                layer.frozen = True
            else:
                layer.k_proj.copy_(state["k_proj"].float())
                layer.frozen = False
        return layer
