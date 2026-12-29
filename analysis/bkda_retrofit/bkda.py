"""Bilinear Kimi Delta Attention (bKDA) retrofit adapter for pretrained GDN models (Olmicro).

Wraps each ``OlmicroGatedDeltaNet`` / ``OlmoHybridGatedDeltaNet`` layer to upgrade scalar per-head
decay ``g_GDN(t, h)`` to per-key-channel vector decay ``g_KDA(t, h, d)`` plus optional per-head
Hyperball bilinear routing ``B_h``:

- ``f_proj`` (``d_model -> H_v * D_k``, bias-free) initialized by uniformly tiling ``orig.a_proj``
  across each head's ``D_k`` key channels;
- ``dt_bias`` (``[H_v * D_k]``, FP32) initialized by uniformly tiling ``orig.dt_bias``;
- ``A_log`` (``[H_v]``, FP32) copied directly from ``orig.A_log``;
- ``qk_bilinear`` (3D ``[H_v, D_k, D_k]`` Parameter; each head gets its own ``sqrt(D_k)`` Hyperball
  sphere in ``NorMuonH``) initialized to ``I``.

At step 0, ``g_KDA(t, h, d) == g_GDN(t, h)`` for all ``d`` and ``B_h == I``, matching wrapped
scalar GDN identically and unmodified Olmicro GDN to BF16 precision.
"""

from __future__ import annotations

import math
from typing import Any

import torch
import torch.nn.functional as F
from sprout.diagnostics import bilinear_matrix_stats
from sprout.gdn_ops import (
    causal_depthwise_conv,
    fused_qkv_conv_silu_l2norm,
    gdn_decay,
    gdn_recurrence,
    l2norm,
    should_use_fla_gdn,
)
from sprout.kda_ops import kda_decay, kda_recurrence, should_use_fla_kda
from torch import Tensor, nn

QK_NORM_EPS = 1e-6


def default_device() -> torch.device:
    if torch.cuda.is_available():
        return torch.device("cuda")
    if torch.backends.mps.is_available():
        return torch.device("mps")
    return torch.device("cpu")


def default_dtype(device: torch.device) -> torch.dtype:
    if device.type in ("cuda", "mps"):
        return torch.bfloat16
    return torch.float32


def configure_cuda(device: torch.device) -> None:
    """Enable TF32 and reduced-precision BF16 reductions on CUDA GPUs (4090, H100)."""
    if device.type != "cuda":
        return
    torch.backends.cuda.matmul.allow_tf32 = True
    torch.backends.cudnn.allow_tf32 = True
    torch.backends.cuda.matmul.allow_bf16_reduced_precision_reduction = True
    torch.set_float32_matmul_precision("high")


def ensure_olmicro_compat() -> None:
    """Provide compatibility alias for Olmicro remote modeling code on transformers >= 5.27."""
    import transformers.integrations as ti

    if not hasattr(ti, "use_kernel_func_from_hub") and hasattr(ti, "use_kernel_forward_from_hub"):
        ti.use_kernel_func_from_hub = ti.use_kernel_forward_from_hub


class BilinearKDAWrapper(nn.Module):
    """Drop-in replacement for Olmicro GDN adding uniform-initialized vector alpha and optional ``B_h``."""

    def __init__(
        self,
        orig: nn.Module,
        *,
        use_bilinear: bool = True,
        use_kda: bool = True,
        kda_static_only: bool = False,
    ) -> None:
        super().__init__()
        if getattr(orig.a_proj, "bias", None) is not None:
            raise ValueError("BilinearKDAWrapper expects bias-free orig.a_proj for exact uniform tiling")

        self.orig = orig
        self.layer_idx: int = int(orig.layer_idx)
        self.num_k_heads: int = int(orig.num_k_heads)
        self.num_v_heads: int = int(orig.num_v_heads)
        self.head_k_dim: int = int(orig.head_k_dim)
        self.head_v_dim: int = int(orig.head_v_dim)
        self.key_dim: int = int(orig.key_dim)
        self.value_dim: int = int(orig.value_dim)
        self.gate_dim: int = self.num_v_heads * self.head_k_dim
        self.allow_neg_eigval: bool = bool(getattr(orig, "allow_neg_eigval", False))
        self.use_bilinear = bool(use_bilinear)
        self.use_kda = bool(use_kda)
        self.kda_static_only = bool(kda_static_only and use_kda)

        dev = orig.q_proj.weight.device
        dt = orig.q_proj.weight.dtype

        # Split depthwise conv weights into frozen buffers (plus a pre-packed fused QKV conv weight).
        if hasattr(orig, "conv1d"):
            cw = orig.conv1d.weight.detach()
            qw, kw, vw = torch.split(cw, [self.key_dim, self.key_dim, self.value_dim], dim=0)
        else:
            qw = orig.q_conv1d.weight.detach()
            kw = orig.k_conv1d.weight.detach()
            vw = orig.v_conv1d.weight.detach()
        if qw.ndim == 2:
            qw, kw, vw = qw.unsqueeze(1), kw.unsqueeze(1), vw.unsqueeze(1)

        self.register_buffer("q_conv_w", qw.clone().to(device=dev, dtype=dt), persistent=False)
        self.register_buffer("k_conv_w", kw.clone().to(device=dev, dtype=dt), persistent=False)
        self.register_buffer("v_conv_w", vw.clone().to(device=dev, dtype=dt), persistent=False)
        self.register_buffer(
            "qkv_conv_w",
            torch.cat((qw, kw, vw), dim=0).squeeze(1).clone().to(device=dev, dtype=dt),
            persistent=False,
        )

        # Immutable snapshots of original scalar decay params for surgical ablations & drift stats.
        self.register_buffer(
            "orig_a_weight", orig.a_proj.weight.detach().clone().to(device=dev, dtype=dt), persistent=False
        )
        self.register_buffer("orig_A_log", orig.A_log.detach().float().clone().to(device=dev), persistent=False)
        self.register_buffer("orig_dt_bias", orig.dt_bias.detach().float().clone().to(device=dev), persistent=False)

        if self.use_bilinear:
            # Stacked 3D [H_v, K, K] Parameter: NorMuonH unpacks dim 0 into independent per-head
            # Hyperball spheres of radius sqrt(head_k_dim), matching sprout's BKDAMixer.
            eye_h = torch.eye(self.head_k_dim, device=dev, dtype=torch.float32).unsqueeze(0).expand(
                self.num_v_heads, -1, -1
            )
            self.qk_bilinear: nn.Parameter | None = nn.Parameter(eye_h.clone())
        else:
            self.qk_bilinear = None

        if self.use_kda:
            d_model = int(orig.a_proj.weight.shape[1])
            if not self.kda_static_only:
                self.f_proj: nn.Linear | None = nn.Linear(d_model, self.gate_dim, bias=False, device=dev, dtype=dt)
                with torch.no_grad():
                    # Uniformly tile each head's scalar a_proj row across all head_k_dim key channels.
                    self.f_proj.weight.copy_(
                        orig.a_proj.weight.detach().repeat_interleave(self.head_k_dim, dim=0).to(device=dev, dtype=dt)
                    )
            else:
                self.f_proj = None
            self.A_log: nn.Parameter | None = nn.Parameter(
                orig.A_log.detach().float().clone().to(device=dev)
            )
            self.dt_bias: nn.Parameter | None = nn.Parameter(
                orig.dt_bias.detach().float().repeat_interleave(self.head_k_dim, dim=0).clone().to(device=dev)
            )
        else:
            self.f_proj = None
            self.A_log = None
            self.dt_bias = None

        # Audit / surgical ablation hooks (zero overhead when None / False).
        self._capture_fn = None
        self._lobe_cut_q = False
        self._lobe_cut_k = False
        self._decay_override: str | None = None

    def stacked_bilinear(self) -> Tensor | None:
        return self.qk_bilinear

    def _raw_kda_decay(self, hidden_states: Tensor, batch_size: int, seq_len: int, *, force_static: bool = False) -> Tensor:
        H, K = self.num_v_heads, self.head_k_dim
        if force_static or self.f_proj is None:
            raw_a = F.linear(hidden_states, self.orig_a_weight.to(hidden_states.dtype))  # [B, T, H]
            return raw_a.unsqueeze(-1).expand(batch_size, seq_len, H, K)
        return self.f_proj(hidden_states).view(batch_size, seq_len, H, K)

    def _compute_kda_log_decay(self, hidden_states: Tensor, batch_size: int, seq_len: int) -> Tensor:
        assert self.A_log is not None and self.dt_bias is not None
        H, K = self.num_v_heads, self.head_k_dim
        override = self._decay_override

        if override == "base_scalar":
            raw_a = F.linear(hidden_states, self.orig_a_weight.to(hidden_states.dtype))
            g_scalar = gdn_decay(raw_a, self.orig_A_log, self.orig_dt_bias)  # [B, T, H]
            return g_scalar.unsqueeze(-1).expand(batch_size, seq_len, H, K).contiguous()

        if override not in (None, "static_bias_only", "head_mean", "channel_delta_only"):
            raise ValueError(f"Unknown _decay_override: {override!r}")

        raw_f = self._raw_kda_decay(
            hidden_states, batch_size, seq_len, force_static=(override == "static_bias_only")
        )
        g_kda = kda_decay(raw_f, self.A_log, self.dt_bias)  # [B, T, H, K]

        if override in (None, "static_bias_only"):
            return g_kda
        if override == "head_mean":
            return g_kda.mean(dim=-1, keepdim=True).expand_as(g_kda).contiguous()
        # override == "channel_delta_only": keep zero-mean per-channel dispersion on top of frozen base scalar decay.
        raw_a = F.linear(hidden_states, self.orig_a_weight.to(hidden_states.dtype))
        g_base = gdn_decay(raw_a, self.orig_A_log, self.orig_dt_bias).unsqueeze(-1)  # [B, T, H, 1]
        delta = g_kda - g_kda.mean(dim=-1, keepdim=True)
        return (g_base + delta).clamp_max(0.0).contiguous()

    def _compute_gdn_log_decay(self, hidden_states: Tensor) -> Tensor:
        override = self._decay_override
        if override == "base_scalar":
            raw_a = F.linear(hidden_states, self.orig_a_weight.to(hidden_states.dtype))
            return gdn_decay(raw_a, self.orig_A_log, self.orig_dt_bias)
        if override is not None:
            raise ValueError(f"Unsupported _decay_override {override!r} for scalar GDN wrapper")
        return gdn_decay(self.orig.a_proj(hidden_states), self.orig.A_log, self.orig.dt_bias)

    def forward(
        self,
        hidden_states: Tensor,
        cache: Any = None,
        cache_params: Any = None,
        attention_mask: Tensor | None = None,
        **kwargs,
    ) -> Tensor:
        if cache is not None or cache_params is not None:
            raise NotImplementedError("BilinearKDAWrapper does not support incremental decoding cache")

        orig = self.orig
        if attention_mask is not None and attention_mask.shape[1] > 1 and attention_mask.shape[0] > 1:
            hidden_states = (hidden_states * attention_mask[:, :, None]).to(hidden_states.dtype)

        batch_size, seq_len, _ = hidden_states.shape

        if not self._lobe_cut_q and not self._lobe_cut_k:
            qkv = torch.cat(
                (orig.q_proj(hidden_states), orig.k_proj(hidden_states), orig.v_proj(hidden_states)), dim=-1
            )
            q_norm, k_norm, v_in = fused_qkv_conv_silu_l2norm(
                qkv,
                self.qkv_conv_w.to(qkv.dtype),
                n_heads=self.num_k_heads,
                head_dim=self.head_k_dim,
                n_v_heads=self.num_v_heads,
                v_head_dim=self.head_v_dim,
                eps=QK_NORM_EPS,
            )
            q_raw = k_raw = None
        else:
            q_act = F.relu if self._lobe_cut_q else F.silu
            k_act = F.relu if self._lobe_cut_k else F.silu
            q = q_act(causal_depthwise_conv(orig.q_proj(hidden_states), self.q_conv_w.to(hidden_states.dtype)).float())
            k = k_act(causal_depthwise_conv(orig.k_proj(hidden_states), self.k_conv_w.to(hidden_states.dtype)).float())
            v = F.silu(causal_depthwise_conv(orig.v_proj(hidden_states), self.v_conv_w.to(hidden_states.dtype)).float())
            q_raw = q.view(batch_size, seq_len, self.num_k_heads, self.head_k_dim)
            k_raw = k.view(batch_size, seq_len, self.num_k_heads, self.head_k_dim)
            v_in = v.view(batch_size, seq_len, self.num_v_heads, self.head_v_dim).to(hidden_states.dtype)
            q_norm = l2norm(q_raw, eps=QK_NORM_EPS).to(hidden_states.dtype)
            k_norm = l2norm(k_raw, eps=QK_NORM_EPS).to(hidden_states.dtype)

        if self.num_v_heads > self.num_k_heads:
            expand_ratio = self.num_v_heads // self.num_k_heads
            q_norm = q_norm.repeat_interleave(expand_ratio, dim=2)
            k_norm = k_norm.repeat_interleave(expand_ratio, dim=2)
            if q_raw is not None and k_raw is not None:
                q_raw = q_raw.repeat_interleave(expand_ratio, dim=2)
                k_raw = k_raw.repeat_interleave(expand_ratio, dim=2)

        q_h = q_norm.transpose(1, 2)  # [B, H_v, T, K]
        if self.qk_bilinear is not None:
            q_routed_h = torch.matmul(q_h, self.qk_bilinear.to(q_h.dtype))
        else:
            q_routed_h = q_h

        k_h = k_norm.transpose(1, 2)
        v_h = v_in.transpose(1, 2)
        b_logits = orig.b_proj(hidden_states)  # [B, T, H_v]
        scale = self.head_k_dim**-0.5

        if self.use_kda:
            defer_to_fla = (
                self._decay_override is None
                and self._capture_fn is None
                and hidden_states.dtype != torch.float64
                and should_use_fla_kda(hidden_states.device, seq_len, self.head_k_dim)
            )
            if defer_to_fla:
                raw_f = self._raw_kda_decay(hidden_states, batch_size, seq_len)
                # FLA fused beta kernel assumes allow_neg_eigval=True (2 * sigmoid).
                beta_h = None if self.allow_neg_eigval else b_logits.float().sigmoid().transpose(1, 2)
                output, _ = kda_recurrence(
                    q_routed_h,
                    k_h,
                    v_h,
                    None,
                    beta_h,
                    scale=scale,
                    decay_h=None,
                    b_logits=b_logits if self.allow_neg_eigval else None,
                    raw_decay=raw_f,
                    A_log=self.A_log,
                    dt_bias=self.dt_bias,
                    allow_fla=True,
                    return_bhtd=False,
                )
            else:
                beta = b_logits.float().sigmoid()
                if self.allow_neg_eigval:
                    beta = beta * 2.0
                g = self._compute_kda_log_decay(hidden_states, batch_size, seq_len)  # [B, T, H_v, K]
                if self._capture_fn is not None:
                    self._capture_fn(
                        self.layer_idx, q_raw, k_raw, q_norm, k_norm, q_routed_h.transpose(1, 2), v_in, beta, g
                    )
                output, _ = kda_recurrence(
                    q_routed_h,
                    k_h,
                    v_h,
                    None,
                    beta.transpose(1, 2),
                    scale=scale,
                    decay_h=g.transpose(1, 2),
                    allow_fla=True,
                    return_bhtd=False,
                )
        else:
            defer_to_fla = (
                self._decay_override is None
                and self._capture_fn is None
                and hidden_states.dtype != torch.float64
                and should_use_fla_gdn(hidden_states.device, seq_len, self.head_k_dim)
            )
            if defer_to_fla:
                raw_a = orig.a_proj(hidden_states)
                beta_h = None if self.allow_neg_eigval else b_logits.float().sigmoid().transpose(1, 2)
                output, _ = gdn_recurrence(
                    q_routed_h,
                    k_h,
                    v_h,
                    None,
                    beta_h,
                    scale=scale,
                    decay_h=None,
                    b_logits=b_logits if self.allow_neg_eigval else None,
                    raw_decay=raw_a,
                    A_log=orig.A_log,
                    dt_bias=orig.dt_bias,
                    allow_fla=True,
                    return_bhtd=False,
                )
            else:
                beta = b_logits.float().sigmoid()
                if self.allow_neg_eigval:
                    beta = beta * 2.0
                g_scalar = self._compute_gdn_log_decay(hidden_states)  # [B, T, H_v]
                if self._capture_fn is not None:
                    self._capture_fn(
                        self.layer_idx, q_raw, k_raw, q_norm, k_norm, q_routed_h.transpose(1, 2), v_in, beta, g_scalar
                    )
                output, _ = gdn_recurrence(
                    q_routed_h,
                    k_h,
                    v_h,
                    None,
                    beta.transpose(1, 2),
                    scale=scale,
                    decay_h=g_scalar.transpose(1, 2),
                    allow_fla=True,
                    return_bhtd=False,
                )

        gate = orig.g_proj(hidden_states)
        output = output.reshape(-1, self.head_v_dim)
        gate = gate.reshape(-1, self.head_v_dim)
        output = orig.o_norm(output, gate)
        output = output.reshape(batch_size, seq_len, -1)
        return orig.o_proj(output)


def find_gdn_layers(model: nn.Module) -> list[int]:
    """Return sorted layer indices of GatedDeltaNet layers in an Olmicro model."""
    layers = model.model.layers
    return [i for i, ly in enumerate(layers) if hasattr(ly, "linear_attn")]


def snapshot_orig_decay(model: nn.Module) -> dict[int, dict[str, Any]]:
    """Snapshot pretrained scalar decay weights and original dtypes across all GDN layers."""
    snap: dict[int, dict[str, Any]] = {}
    for l in find_gdn_layers(model):
        la = model.model.layers[l].linear_attn
        orig = la.orig if isinstance(la, BilinearKDAWrapper) else la
        snap[l] = {
            "a_proj": orig.a_proj.weight.detach().float().cpu().clone(),
            "a_proj_dtype": orig.a_proj.weight.dtype,
            "A_log": orig.A_log.detach().float().cpu().clone(),
            "A_log_dtype": orig.A_log.dtype,
            "dt_bias": orig.dt_bias.detach().float().cpu().clone(),
            "dt_bias_dtype": orig.dt_bias.dtype,
        }
    return snap


@torch.no_grad()
def restore_orig_decay(model: nn.Module, snap: dict[int, dict[str, Any]]) -> None:
    """Restore pretrained scalar decay weights, dtypes, and frozen grad flags across all GDN layers."""
    for l, entry in snap.items():
        la = model.model.layers[int(l)].linear_attn
        orig = la.orig if isinstance(la, BilinearKDAWrapper) else la
        for attr, key in (("weight", "a_proj"),):
            p = getattr(orig.a_proj, attr)
            p.data = entry[key].to(device=p.device, dtype=entry[f"{key}_dtype"]).clone()
            p.grad = None
            p.requires_grad_(False)
        for key in ("A_log", "dt_bias"):
            p = getattr(orig, key)
            p.data = entry[key].to(device=p.device, dtype=entry[f"{key}_dtype"]).clone()
            p.grad = None
            p.requires_grad_(False)


def install_bkda(
    model: nn.Module,
    *,
    use_bilinear: bool = True,
    use_kda: bool = True,
    kda_static_only: bool = False,
) -> dict[int, BilinearKDAWrapper]:
    """Wrap every GDN layer in ``model`` with ``BilinearKDAWrapper`` and return ``{layer_idx: wrapper}``."""
    wrappers: dict[int, BilinearKDAWrapper] = {}
    for l in find_gdn_layers(model):
        ly = model.model.layers[l]
        orig = ly.linear_attn.orig if isinstance(ly.linear_attn, BilinearKDAWrapper) else ly.linear_attn
        w = BilinearKDAWrapper(orig, use_bilinear=use_bilinear, use_kda=use_kda, kda_static_only=kda_static_only)
        ly.linear_attn = w
        wrappers[l] = w
    return wrappers


def unwrap_bkda(model: nn.Module, wrappers: dict[int, BilinearKDAWrapper]) -> None:
    """Restore original GDN modules on ``model``."""
    for l, w in wrappers.items():
        model.model.layers[l].linear_attn = w.orig


def extract_bkda_state(wrappers: dict[int, BilinearKDAWrapper]) -> dict[int, dict[str, Tensor]]:
    """Extract compact CPU FP32 state for all trainable bKDA/GDN parameters."""
    state: dict[int, dict[str, Tensor]] = {}
    for l in sorted(wrappers):
        w = wrappers[l]
        entry: dict[str, Tensor] = {
            "a_proj": w.orig.a_proj.weight.detach().float().cpu().clone(),
            "orig_A_log": w.orig.A_log.detach().float().cpu().clone(),
            "orig_dt_bias": w.orig.dt_bias.detach().float().cpu().clone(),
        }
        if w.qk_bilinear is not None:
            entry["B_h"] = w.qk_bilinear.detach().float().cpu().clone()
        if w.f_proj is not None:
            entry["f_proj"] = w.f_proj.weight.detach().float().cpu().clone()
        if w.A_log is not None:
            entry["A_log"] = w.A_log.detach().float().cpu().clone()
        if w.dt_bias is not None:
            entry["dt_bias"] = w.dt_bias.detach().float().cpu().clone()
        state[l] = entry
    return state


@torch.no_grad()
def load_bkda_state(
    wrappers: dict[int, BilinearKDAWrapper],
    state: dict[int, dict[str, Tensor]],
    *,
    keep_orig_decay_fp32: bool = False,
) -> None:
    """Load a saved bKDA/GDN state dict into wrapped layers."""
    for l, entry in state.items():
        w = wrappers[int(l)]
        if "a_proj" in entry:
            w.orig.a_proj.weight.copy_(
                entry["a_proj"].to(device=w.orig.a_proj.weight.device, dtype=w.orig.a_proj.weight.dtype)
            )
        if "orig_A_log" in entry:
            if keep_orig_decay_fp32:
                w.orig.A_log.data = entry["orig_A_log"].to(device=w.orig.A_log.device, dtype=torch.float32).clone()
            else:
                w.orig.A_log.copy_(entry["orig_A_log"].to(device=w.orig.A_log.device, dtype=w.orig.A_log.dtype))
        if "orig_dt_bias" in entry:
            if keep_orig_decay_fp32:
                w.orig.dt_bias.data = entry["orig_dt_bias"].to(device=w.orig.dt_bias.device, dtype=torch.float32).clone()
            else:
                w.orig.dt_bias.copy_(
                    entry["orig_dt_bias"].to(device=w.orig.dt_bias.device, dtype=w.orig.dt_bias.dtype)
                )
        if w.qk_bilinear is not None and "B_h" in entry:
            w.qk_bilinear.copy_(entry["B_h"].to(device=w.qk_bilinear.device, dtype=w.qk_bilinear.dtype))
        if w.f_proj is not None and "f_proj" in entry:
            w.f_proj.weight.copy_(entry["f_proj"].to(device=w.f_proj.weight.device, dtype=w.f_proj.weight.dtype))
        if w.A_log is not None and "A_log" in entry:
            w.A_log.copy_(entry["A_log"].to(device=w.A_log.device, dtype=w.A_log.dtype))
        if w.dt_bias is not None and "dt_bias" in entry:
            w.dt_bias.copy_(entry["dt_bias"].to(device=w.dt_bias.device, dtype=w.dt_bias.dtype))


@torch.no_grad()
def bkda_param_stats(wrappers: dict[int, BilinearKDAWrapper]) -> dict[str, float]:
    """Summary statistics of B_h departure from I and scalar/vector alpha differentiation."""
    cos_vals, diag_e_vals, rel_diff_vals = [], [], []
    f_rel_vals, f_ch_spread_vals, dt_ch_std_vals, dt_shift_vals, alog_diff_vals = [], [], [], [], []
    for l in sorted(wrappers):
        w = wrappers[l]
        B = w.stacked_bilinear()
        if B is not None:
            Bf = B.detach().float()
            stats = bilinear_matrix_stats(Bf)
            K = Bf.shape[-1]
            eye = torch.eye(K, device=Bf.device, dtype=torch.float32)
            rel_diff = (Bf - eye).norm(dim=(-2, -1)) / math.sqrt(K)
            cos_vals.append(stats["cos_to_eye"])
            diag_e_vals.append(stats["diag_E"])
            rel_diff_vals.append(rel_diff.mean().item())

        H, K = w.num_v_heads, w.head_k_dim
        if w.f_proj is not None:
            wf = w.f_proj.weight.detach().float().view(H, K, -1)
            wa = w.orig_a_weight.detach().float().view(H, 1, -1)
            f_rel_vals.append(((wf - wa).norm() / wa.expand_as(wf).norm().clamp_min(1e-12)).item())
            wf_centered = wf - wf.mean(dim=1, keepdim=True)
            f_ch_spread_vals.append((wf_centered.norm() / wf.norm().clamp_min(1e-12)).item())
        elif not w.use_kda:
            wa_cur = w.orig.a_proj.weight.detach().float()
            wa0 = w.orig_a_weight.detach().float()
            f_rel_vals.append(((wa_cur - wa0).norm() / wa0.norm().clamp_min(1e-12)).item())

        if w.dt_bias is not None:
            dt = w.dt_bias.detach().float().view(H, K)
            dt0 = w.orig_dt_bias.detach().float().view(H, 1)
            dt_ch_std_vals.append(dt.std(dim=1).mean().item())
            dt_shift_vals.append((dt.mean(dim=1) - dt0.squeeze(1)).abs().mean().item())
        elif not w.use_kda:
            dt_cur = w.orig.dt_bias.detach().float()
            dt0 = w.orig_dt_bias.detach().float()
            dt_shift_vals.append((dt_cur - dt0).abs().mean().item())

        if w.A_log is not None:
            al = w.A_log.detach().float()
            al0 = w.orig_A_log.detach().float()
            alog_diff_vals.append((al - al0).abs().mean().item())
        elif not w.use_kda:
            al_cur = w.orig.A_log.detach().float()
            al0 = w.orig_A_log.detach().float()
            alog_diff_vals.append((al_cur - al0).abs().mean().item())

    return {
        "cos_B_I": sum(cos_vals) / len(cos_vals) if cos_vals else 1.0,
        "diag_energy": sum(diag_e_vals) / len(diag_e_vals) if diag_e_vals else 1.0,
        "rel_diff_I": sum(rel_diff_vals) / len(rel_diff_vals) if rel_diff_vals else 0.0,
        "f_rel_diff": sum(f_rel_vals) / len(f_rel_vals) if f_rel_vals else 0.0,
        "f_ch_spread": sum(f_ch_spread_vals) / len(f_ch_spread_vals) if f_ch_spread_vals else 0.0,
        "dt_ch_std": sum(dt_ch_std_vals) / len(dt_ch_std_vals) if dt_ch_std_vals else 0.0,
        "dt_mean_shift": sum(dt_shift_vals) / len(dt_shift_vals) if dt_shift_vals else 0.0,
        "alog_abs_diff": sum(alog_diff_vals) / len(alog_diff_vals) if alog_diff_vals else 0.0,
    }
