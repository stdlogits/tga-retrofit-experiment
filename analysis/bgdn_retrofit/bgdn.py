"""Bilinear Gated DeltaNet (bGDN, pretrain-experiment condition C) adapter for Olmicro models.

Wraps each ``OlmoHybridGatedDeltaNet`` / ``OlmicroGatedDeltaNet`` layer so:
- Q/K/V depthwise causal convolutions are split cleanly into ``q_conv_w``, ``k_conv_w``
  (trainable in QK modes) and ``v_conv_w`` (strictly frozen);
- L2 normalization on Q and K happens explicitly in FP32 outside ``chunk_gated_delta_rule``;
- An optional per-head Hyperball routing matrix ``B_h`` (``[head_k_dim, head_k_dim]``,
  initialized to ``I`` on the ``sqrt(head_k_dim)`` sphere) routes L2-normalized queries
  ``q_tilde = q @ B_h`` before the delta-rule recurrence.

At step 0 with ``B_h = I``, ``BilinearGDNWrapper`` matches unmodified Olmicro GDN logits.
"""

from __future__ import annotations

import math
from typing import Any

import torch
import torch.nn.functional as F
from sprout.diagnostics import bilinear_matrix_stats
from sprout.gdn_ops import causal_depthwise_conv, gdn_decay, gdn_recurrence, l2norm
from torch import Tensor, nn

QK_NORM_EPS = 1e-6


class BilinearGDNWrapper(nn.Module):
    """Drop-in replacement for Olmicro GDN adding optional per-head ``B_h``."""

    def __init__(
        self,
        orig: nn.Module,
        *,
        use_bilinear: bool = True,
        use_q_sink: bool = False,
    ) -> None:
        super().__init__()
        self.orig = orig
        self.layer_idx: int = int(orig.layer_idx)
        self.num_k_heads: int = int(orig.num_k_heads)
        self.num_v_heads: int = int(orig.num_v_heads)
        self.head_k_dim: int = int(orig.head_k_dim)
        self.head_v_dim: int = int(orig.head_v_dim)
        self.key_dim: int = int(orig.key_dim)
        self.value_dim: int = int(orig.value_dim)
        self.use_bilinear = bool(use_bilinear)
        self.use_q_sink = bool(use_q_sink)

        dev = orig.q_proj.weight.device
        dt = orig.q_proj.weight.dtype

        # Split depthwise conv weights cleanly into q, k, v so v_conv stays strictly frozen.
        if hasattr(orig, "conv1d"):
            cw = orig.conv1d.weight.detach()  # [2*key_dim + value_dim, 1, K]
            qw, kw, vw = torch.split(cw, [self.key_dim, self.key_dim, self.value_dim], dim=0)
        else:
            qw = orig.q_conv1d.weight.detach()
            kw = orig.k_conv1d.weight.detach()
            vw = orig.v_conv1d.weight.detach()
        if qw.ndim == 2:
            qw, kw, vw = qw.unsqueeze(1), kw.unsqueeze(1), vw.unsqueeze(1)

        self.q_conv_w = nn.Parameter(qw.clone().to(device=dev, dtype=dt))
        self.k_conv_w = nn.Parameter(kw.clone().to(device=dev, dtype=dt))
        self.register_buffer("v_conv_w", vw.clone().to(device=dev, dtype=dt), persistent=False)

        if self.use_bilinear:
            # One [d, d] Parameter per head so NorMuonH assigns each head its own
            # Hyperball sphere of radius sqrt(head_k_dim), matching pretrain-experiment C.
            self.qk_bilinear: nn.ParameterList | None = nn.ParameterList(
                [
                    nn.Parameter(torch.eye(self.head_k_dim, device=dev, dtype=torch.float32))
                    for _ in range(self.num_v_heads)
                ]
            )
        else:
            self.qk_bilinear = None

        if self.use_q_sink:
            self.q_sink: nn.Parameter | None = nn.Parameter(
                torch.zeros(self.num_v_heads, self.head_k_dim, device=dev, dtype=torch.float32)
            )
        else:
            self.q_sink = None

        # Audit hooks (no overhead during training)
        self._capture_fn = None
        self._lobe_cut_q = False
        self._lobe_cut_k = False

    def stacked_bilinear(self) -> Tensor | None:
        if self.qk_bilinear is None:
            return None
        return torch.stack(tuple(self.qk_bilinear), dim=0)  # [H, K, K]

    def forward(
        self,
        hidden_states: Tensor,
        cache: Any = None,
        cache_params: Any = None,
        attention_mask: Tensor | None = None,
        **kwargs,
    ) -> Tensor:
        orig = self.orig
        if attention_mask is not None and attention_mask.shape[1] > 1 and attention_mask.shape[0] > 1:
            hidden_states = (hidden_states * attention_mask[:, :, None]).to(hidden_states.dtype)

        batch_size, seq_len, _ = hidden_states.shape

        q = (F.relu if self._lobe_cut_q else F.silu)(causal_depthwise_conv(orig.q_proj(hidden_states), self.q_conv_w))
        k = (F.relu if self._lobe_cut_k else F.silu)(causal_depthwise_conv(orig.k_proj(hidden_states), self.k_conv_w))
        v = F.silu(causal_depthwise_conv(orig.v_proj(hidden_states), self.v_conv_w))

        q_raw = q.view(batch_size, seq_len, -1, self.head_k_dim)
        k_raw = k.view(batch_size, seq_len, -1, self.head_k_dim)
        v = v.view(batch_size, seq_len, -1, self.head_v_dim)

        if self.num_v_heads > self.num_k_heads:
            expand_ratio = self.num_v_heads // self.num_k_heads
            q_raw = q_raw.repeat_interleave(expand_ratio, dim=2)
            k_raw = k_raw.repeat_interleave(expand_ratio, dim=2)

        # Explicit FP32 L2-norm before bilinear routing (exact match to pretrain-experiment C).
        q_norm = l2norm(q_raw, eps=QK_NORM_EPS)
        k_norm = l2norm(k_raw, eps=QK_NORM_EPS)

        if self.qk_bilinear is not None:
            B = torch.stack(tuple(self.qk_bilinear), dim=0).to(q_norm.dtype)  # [H, K, K]
            H, K = self.num_v_heads, self.head_k_dim
            q_flat = q_norm.permute(2, 0, 1, 3).reshape(H, batch_size * seq_len, K)
            q_routed = torch.bmm(q_flat, B).reshape(H, batch_size, seq_len, K).permute(1, 2, 0, 3).contiguous()
        else:
            q_routed = q_norm.contiguous()

        if self.q_sink is not None:
            q_routed = q_routed + self.q_sink.to(q_routed.dtype)[None, None, :, :]

        k_in = k_norm.contiguous()
        v_in = v.contiguous()

        beta = orig.b_proj(hidden_states).sigmoid()
        if orig.allow_neg_eigval:
            beta = beta * 2.0
        g = gdn_decay(orig.a_proj(hidden_states), orig.A_log, orig.dt_bias)

        if self._capture_fn is not None:
            self._capture_fn(self.layer_idx, q_raw, k_raw, q_norm, k_norm, q_routed, v_in, beta, g)

        output, _ = gdn_recurrence(
            (q_routed * (self.head_k_dim**-0.5)).transpose(1, 2),
            k_in.transpose(1, 2),
            v_in.transpose(1, 2),
            None,
            beta.float().transpose(1, 2),
            decay_h=g.transpose(1, 2),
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


def install_bgdn(
    model: nn.Module,
    *,
    use_bilinear: bool = True,
    use_q_sink: bool = False,
) -> dict[int, BilinearGDNWrapper]:
    """Wrap every GDN layer in ``model`` with ``BilinearGDNWrapper`` and return ``{layer_idx: wrapper}``."""
    wrappers: dict[int, BilinearGDNWrapper] = {}
    for l in find_gdn_layers(model):
        ly = model.model.layers[l]
        orig = ly.linear_attn.orig if isinstance(ly.linear_attn, BilinearGDNWrapper) else ly.linear_attn
        w = BilinearGDNWrapper(orig, use_bilinear=use_bilinear, use_q_sink=use_q_sink)
        ly.linear_attn = w
        wrappers[l] = w
    return wrappers


def extract_bgdn_state(wrappers: dict[int, BilinearGDNWrapper]) -> dict[int, dict[str, Tensor]]:
    """Extract compact CPU FP32 state for all GDN Q/K/conv/B_h parameters."""
    state: dict[int, dict[str, Tensor]] = {}
    for l in sorted(wrappers):
        w = wrappers[l]
        entry: dict[str, Tensor] = {
            "q_proj": w.orig.q_proj.weight.detach().float().cpu().clone(),
            "k_proj": w.orig.k_proj.weight.detach().float().cpu().clone(),
            "q_conv_w": w.q_conv_w.detach().float().cpu().clone(),
            "k_conv_w": w.k_conv_w.detach().float().cpu().clone(),
        }
        if w.qk_bilinear is not None:
            entry["B_h"] = torch.stack([p.detach().float().cpu().clone() for p in w.qk_bilinear], dim=0)
        if w.q_sink is not None:
            entry["q_sink"] = w.q_sink.detach().float().cpu().clone()
        state[l] = entry
    return state


@torch.no_grad()
def load_bgdn_state(wrappers: dict[int, BilinearGDNWrapper], state: dict[int, dict[str, Tensor]]) -> None:
    """Load a saved GDN Q/K/conv/B_h state dict into wrapped layers."""
    for l, entry in state.items():
        w = wrappers[int(l)]
        w.orig.q_proj.weight.copy_(entry["q_proj"].to(device=w.orig.q_proj.weight.device, dtype=w.orig.q_proj.weight.dtype))
        w.orig.k_proj.weight.copy_(entry["k_proj"].to(device=w.orig.k_proj.weight.device, dtype=w.orig.k_proj.weight.dtype))
        w.q_conv_w.copy_(entry["q_conv_w"].to(device=w.q_conv_w.device, dtype=w.q_conv_w.dtype))
        w.k_conv_w.copy_(entry["k_conv_w"].to(device=w.k_conv_w.device, dtype=w.k_conv_w.dtype))
        if w.qk_bilinear is not None and "B_h" in entry:
            b_all = entry["B_h"]
            for h, p in enumerate(w.qk_bilinear):
                p.copy_(b_all[h].to(device=p.device, dtype=p.dtype))
        if w.q_sink is not None and "q_sink" in entry:
            w.q_sink.copy_(entry["q_sink"].to(device=w.q_sink.device, dtype=w.q_sink.dtype))


@torch.no_grad()
def bilinear_stats(wrappers: dict[int, BilinearGDNWrapper]) -> dict[str, float]:
    """Quick summary statistics of B_h departure from identity across all GDN layers."""
    cos_vals, diag_e_vals, rel_diff_vals = [], [], []
    for l in sorted(wrappers):
        B = wrappers[l].stacked_bilinear()
        if B is None:
            continue
        Bf = B.detach().float()
        stats = bilinear_matrix_stats(Bf)
        K = Bf.shape[-1]
        eye = torch.eye(K, device=Bf.device, dtype=torch.float32)
        rel_diff = (Bf - eye).norm(dim=(-2, -1)) / math.sqrt(K)
        cos_vals.append(stats["cos_to_eye"])
        diag_e_vals.append(stats["diag_E"])
        rel_diff_vals.append(rel_diff.mean().item())
    if not cos_vals:
        return {"cos_B_I": 1.0, "diag_energy": 1.0, "rel_diff_I": 0.0}
    return {
        "cos_B_I": sum(cos_vals) / len(cos_vals),
        "diag_energy": sum(diag_e_vals) / len(diag_e_vals),
        "rel_diff_I": sum(rel_diff_vals) / len(rel_diff_vals),
    }
