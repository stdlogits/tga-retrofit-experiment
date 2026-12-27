"""Model-general attention adapter built on ``relp.adapters``, ``relp.rules``, and ``neuron_lens.models.geometry``.

Supports every causal LM family ``neuron_lens`` covers (Qwen3.5, Qwen3, OLMo 3, Olmo Hybrid,
Olmicro, Gemma 4, GPT-NeoX/Pythia) without branching on model names:

- Discovers all softmax-attention layers (automatically skipping Gated DeltaNet / linear mixers).
- Extracts exact per-layer geometry, original ``W_q``/``W_k`` weights (separating packed query/gate
  or fused QKV projections), QK norm scales/shapes, RoPE width, scaling factor, and sliding window.
- Computes exact teacher attention log-probabilities ``lp_T`` and pre-RoPE keys from cached layer
  inputs ``x`` and shared ``position_embeddings``.
- Provides a clean context manager to swap student ``TGALayer`` modules into the loaded model for
  fast batched BF16 end-to-end evaluation and activation collection (using native fused SDPA).
"""

from __future__ import annotations

from contextlib import contextmanager
from dataclasses import dataclass

import torch
import torch.nn.functional as F
from neuron_lens.models import geometry
from relp.adapters import decoder_stack
from relp.adapters import module as relp_module
from relp.adapters import parts as relp_parts
from relp.rules import gate_proj, is_gated, norm_eps, norm_weight
from torch import Tensor, nn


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


def rotate_half(x: Tensor) -> Tensor:
    a, b = x.chunk(2, dim=-1)
    return torch.cat((-b, a), dim=-1)


def apply_rope(x: Tensor, cos: Tensor | None, sin: Tensor | None) -> Tensor:
    """Apply rotary embeddings to ``x`` ``[B, H, T, HD]`` (partial or full RoPE; no-op when None)."""
    if cos is None or sin is None:
        return x
    rd = cos.shape[-1]
    if rd == 0:
        return x
    # cos, sin: [1 or B, T, rd] -> [1 or B, 1, T, rd]
    c = cos.unsqueeze(1).to(x.dtype)
    s = sin.unsqueeze(1).to(x.dtype)
    if rd == x.shape[-1]:
        return x * c + rotate_half(x) * s
    xr = x[..., :rd]
    return torch.cat((xr * c + rotate_half(xr) * s, x[..., rd:]), dim=-1)


def _out_proj(mod: nn.Module) -> nn.Linear:
    for name in ("o_proj", "out_proj", "dense"):
        p = getattr(mod, name, None)
        if p is not None:
            return p
    raise ValueError(f"Cannot locate output projection on {type(mod).__name__}")


def _gate_in_q(mod: nn.Module, q_heads: int, head_dim: int) -> bool:
    qp = getattr(mod, "q_proj", None)
    return qp is not None and qp.weight.shape[0] == 2 * q_heads * head_dim


def _apply_qk_norm(norm: nn.Module | None, t: Tensor) -> Tensor:
    """Apply an original Q/K RMSNorm to ``t`` ``[B, T, H, HD]`` in FP32 (per-head or full-proj)."""
    if norm is None:
        return t
    w = norm_weight(norm)
    eps = norm_eps(norm)
    xf = t.float()
    if t.shape[-2] > 1 and w is not None and w.numel() == t.shape[-2] * t.shape[-1]:
        flat = xf.flatten(-2)
        y = flat * torch.rsqrt(flat.pow(2).mean(-1, keepdim=True) + eps) * w.float()
        return y.view_as(t)
    y = xf * torch.rsqrt(xf.pow(2).mean(-1, keepdim=True) + eps)
    if w is not None:
        y = y * w.float()
    return y


def _qk_norm_gain(norm: nn.Module | None, heads: int, head_dim: int) -> Tensor | None:
    """Extract effective FP32 gain ``[heads, head_dim]`` from an original Q/K norm, or ``None``."""
    if norm is None:
        return None
    w = norm_weight(norm)
    if w is None:
        return torch.ones(heads, head_dim, dtype=torch.float32)
    wf = w.detach().float().cpu()
    if wf.numel() == heads * head_dim:
        return wf.view(heads, head_dim).clone()
    return wf.view(1, head_dim).expand(heads, head_dim).clone()


@dataclass(frozen=True)
class AttnSpec:
    """Geometry and original projection layout of one softmax-attention layer."""

    layer: int
    d_model: int
    q_heads: int
    kv_heads: int
    head_dim: int
    scaling: float
    rotary_dim: int
    sliding_window: int | None
    gated: bool
    gate_in_q: bool
    fused_qkv: bool
    k_eq_v: bool
    has_q_norm: bool
    has_k_norm: bool
    q_norm_full_proj: bool
    k_norm_full_proj: bool
    q_norm_eps: float
    k_norm_eps: float
    has_q_bias: bool
    has_k_bias: bool
    kind: str

    @property
    def gqa_groups(self) -> int:
        return self.q_heads // self.kv_heads


class TeacherAttention(nn.Module):
    """Lightweight standalone teacher attention Q/K evaluator (no full LM required).

    Reproduces exact original teacher ``(q, k)`` and attention log-probabilities from cached
    layer inputs ``x``, extracted ``teacher_qk`` weights, and cached RoPE tables.
    """

    def __init__(
        self,
        spec: AttnSpec,
        weights: dict[str, Tensor | None],
        vo_weights: dict[str, Tensor | None] | None = None,
        compute_dtype: torch.dtype = torch.bfloat16,
    ):
        super().__init__()
        self.spec = spec
        self.register_buffer("Wq", weights["Wq"].to(compute_dtype), persistent=False)
        self.register_buffer("Wk", weights["Wk"].to(compute_dtype), persistent=False)
        self.register_buffer("bq", None if weights["bq"] is None else weights["bq"].to(compute_dtype), persistent=False)
        self.register_buffer("bk", None if weights["bk"] is None else weights["bk"].to(compute_dtype), persistent=False)
        self.register_buffer("q_gain", None if weights["q_gain"] is None else weights["q_gain"].float(), persistent=False)
        self.register_buffer("k_gain", None if weights["k_gain"] is None else weights["k_gain"].float(), persistent=False)

        if vo_weights is not None:
            self.register_buffer("Wv", vo_weights["Wv"].to(compute_dtype), persistent=False)
            self.register_buffer("bv", None if vo_weights["bv"] is None else vo_weights["bv"].to(compute_dtype), persistent=False)
            self.register_buffer("v_gain", None if vo_weights.get("v_gain") is None else vo_weights["v_gain"].float(), persistent=False)
            self.v_norm_eps = float(vo_weights.get("v_norm_eps", 1e-6))
            self.v_norm_full_proj = bool(vo_weights.get("v_norm_full_proj", False))
            self.register_buffer("W_gate", None if vo_weights["W_gate"] is None else vo_weights["W_gate"].to(compute_dtype), persistent=False)
            self.register_buffer("b_gate", None if vo_weights["b_gate"] is None else vo_weights["b_gate"].to(compute_dtype), persistent=False)
            self.register_buffer("Wo", vo_weights["Wo"].to(compute_dtype), persistent=False)
            self.register_buffer("bo", None if vo_weights["bo"] is None else vo_weights["bo"].to(compute_dtype), persistent=False)
        else:
            self.register_buffer("Wv", None, persistent=False)
            self.register_buffer("bv", None, persistent=False)
            self.register_buffer("v_gain", None, persistent=False)
            self.v_norm_eps = 1e-6
            self.v_norm_full_proj = False
            self.register_buffer("W_gate", None, persistent=False)
            self.register_buffer("b_gate", None, persistent=False)
            self.register_buffer("Wo", None, persistent=False)
            self.register_buffer("bo", None, persistent=False)

    @torch.no_grad()
    def v_and_gate(self, x: Tensor) -> tuple[Tensor, Tensor | None]:
        """Compute frozen ``v`` ``[B, KV, T, HD]`` (in compute dtype) and optional sigmoid gate ``[B, T, H*HD]`` (FP32)."""
        assert self.Wv is not None, "TeacherAttention initialized without vo_weights"
        sp = self.spec
        B, T, _ = x.shape
        xm = x.to(self.Wv.dtype)
        v = F.linear(xm, self.Wv, self.bv).view(B, T, sp.kv_heads, sp.head_dim)
        if self.v_gain is not None:
            v = self._norm(v, self.v_gain, self.v_norm_eps, self.v_norm_full_proj).to(xm.dtype)
        gate = None if self.W_gate is None else torch.sigmoid(F.linear(xm, self.W_gate, self.b_gate).float())
        return v.transpose(1, 2).contiguous(), gate

    def project_out(self, head_out: Tensor, gate: Tensor | None) -> Tensor:
        """Apply optional frozen output gate and ``o_proj`` to ``head_out`` ``[B, T, H*HD]`` -> ``[B, T, d_model]`` (FP32)."""
        assert self.Wo is not None, "TeacherAttention initialized without vo_weights"
        h = head_out.float()
        if gate is not None:
            h = h * gate.float()
        return F.linear(h, self.Wo.float(), None if self.bo is None else self.bo.float())

    @torch.no_grad()
    def gated_output(
        self,
        x: Tensor,
        cos: Tensor | None,
        sin: Tensor | None,
        mask: Tensor | None = None,
    ) -> tuple[Tensor, Tensor, Tensor | None]:
        """Compute frozen teacher gated attention output ``(y_T [B, T, D], v [B, KV, T, HD], gate)``."""
        sp = self.spec
        B, T, _ = x.shape
        qt, kt = self.qk_rope(x, cos, sin)
        v, gate = self.v_and_gate(x)
        if sp.sliding_window is not None and T > sp.sliding_window:
            m = mask if mask is not None else causal_mask(T, x.device, sliding_window=sp.sliding_window)
            av = F.scaled_dot_product_attention(
                qt.to(v.dtype), kt.to(v.dtype), v, attn_mask=m, scale=sp.scaling, enable_gqa=sp.gqa_groups > 1
            )
        else:
            av = F.scaled_dot_product_attention(
                qt.to(v.dtype), kt.to(v.dtype), v, is_causal=True, scale=sp.scaling, enable_gqa=sp.gqa_groups > 1
            )
        av_bthd = av.transpose(1, 2).reshape(B, T, sp.q_heads * sp.head_dim)
        return self.project_out(av_bthd, gate), v, gate

    def _norm(self, t: Tensor, gain: Tensor | None, eps: float, full_proj: bool) -> Tensor:
        if gain is None:
            return t
        xf = t.float()
        if full_proj and t.shape[-2] > 1:
            flat = xf.flatten(-2)
            y = flat * torch.rsqrt(flat.pow(2).mean(-1, keepdim=True) + eps)
            return y.view_as(t) * gain
        y = xf * torch.rsqrt(xf.pow(2).mean(-1, keepdim=True) + eps)
        return y * gain

    @torch.no_grad()
    def qk(self, x: Tensor) -> tuple[Tensor, Tensor]:
        """Compute original teacher pre-RoPE ``(q, k)`` ``[B, T, H/KV, HD]`` in FP32."""
        sp = self.spec
        B, T, _ = x.shape
        xm = x.to(self.Wq.dtype)
        q = F.linear(xm, self.Wq, self.bq).view(B, T, sp.q_heads, sp.head_dim).float()
        k = F.linear(xm, self.Wk, self.bk).view(B, T, sp.kv_heads, sp.head_dim).float()
        if sp.has_q_norm:
            q = self._norm(q, self.q_gain, sp.q_norm_eps, sp.q_norm_full_proj)
        if sp.has_k_norm:
            k = self._norm(k, self.k_gain, sp.k_norm_eps, sp.k_norm_full_proj)
        return q, k

    @torch.no_grad()
    def qk_rope(self, x: Tensor, cos: Tensor | None, sin: Tensor | None) -> tuple[Tensor, Tensor]:
        """Compute original teacher post-RoPE ``(q, k)`` ``[B, H/KV, T, HD]`` in FP32."""
        qh, kh = self.qk(x)
        return apply_rope(qh.transpose(1, 2), cos, sin), apply_rope(kh.transpose(1, 2), cos, sin)

    @torch.no_grad()
    def attn_logp(
        self,
        x: Tensor,
        cos: Tensor | None,
        sin: Tensor | None,
        mask: Tensor,
    ) -> tuple[Tensor, Tensor, Tensor]:
        """Compute exact teacher log attention probabilities ``[B, H, T, T]`` (FP32) + pre-RoPE ``(q, k)``."""
        sp = self.spec
        qh, kh = self.qk(x)
        qt = apply_rope(qh.transpose(1, 2), cos, sin)
        kt = apply_rope(kh.transpose(1, 2), cos, sin)
        B, H, T, HD = qt.shape
        KV, G = sp.kv_heads, sp.gqa_groups
        qg = qt.view(B, KV, G, T, HD)
        kg = kt.unsqueeze(2)
        if self.Wq.dtype in (torch.bfloat16, torch.float16) and qt.device.type in ("cuda", "mps"):
            logits = torch.matmul(qg.to(self.Wq.dtype), kg.to(self.Wq.dtype).transpose(-1, -2)).float()
        else:
            logits = torch.matmul(qg, kg.transpose(-1, -2))
        logits = logits.reshape(B, H, T, T) * sp.scaling
        lp = logits.masked_fill(~mask, -1e9).log_softmax(dim=-1)
        return lp, qh, kh


class ModelAdapter:
    """Inspects a loaded causal LM and exposes uniform teacher/student hooks for its softmax attention layers."""

    def __init__(self, model_id: str, lm: nn.Module, layers: list[int] | None = None):
        self.model_id = model_id
        self.lm = lm
        self.stack = decoder_stack(lm)
        self.cfg = self.stack.config
        self.layout = geometry.layout(model_id)
        self.specs: dict[int, AttnSpec] = {}
        self.modules: dict[int, nn.Module] = {}

        want = set(layers) if layers is not None else None
        for idx, dec_layer in enumerate(self.stack.layers):
            parts = relp_parts(dec_layer)
            if parts.deltanet:
                continue
            if want is not None and idx not in want:
                continue
            mod = relp_module(dec_layer, parts.mixer)
            lay = self.layout[idx]
            hd = lay.head_dim
            hq, hkv = lay.q_heads, lay.kv_heads
            fused = getattr(mod, "query_key_value", None) is not None
            giq = (not fused) and _gate_in_q(mod, hq, hd)
            qn = getattr(mod, "q_norm", None)
            kn = getattr(mod, "k_norm", None)
            d_model = _out_proj(mod).weight.shape[0]
            scaling = float(getattr(mod, "scaling", hd ** -0.5))
            # Rotary dim (best-effort from config; exact cos/sin shape is authoritative at runtime)
            rope_params = getattr(self.cfg, "rope_parameters", None) or {}
            if isinstance(rope_params, dict) and lay.kind in rope_params and isinstance(rope_params[lay.kind], dict):
                prf = rope_params[lay.kind].get("partial_rotary_factor", 1.0)
            elif isinstance(rope_params, dict):
                prf = rope_params.get("partial_rotary_factor", getattr(self.cfg, "partial_rotary_factor", 1.0))
            else:
                prf = getattr(self.cfg, "partial_rotary_factor", 1.0)
            has_rotary = getattr(self.stack, "rotary_emb", None) is not None
            no_rope = bool(getattr(self.cfg, "no_rope_layers", None) and self.cfg.no_rope_layers[idx])
            rotary_dim = 0 if (not has_rotary or no_rope) else round(hd * prf)
            # Sliding window only when layer is sliding
            sw = getattr(mod, "sliding_window", None)
            if lay.kind != "sliding_attention":
                sw = None
            has_qb = (mod.query_key_value.bias is not None) if fused else (mod.q_proj.bias is not None)
            has_kb = (mod.query_key_value.bias is not None) if fused else (mod.k_proj.bias is not None)
            qn_w = None if qn is None else norm_weight(qn)
            kn_w = None if kn is None else norm_weight(kn)
            self.modules[idx] = mod
            self.specs[idx] = AttnSpec(
                layer=idx,
                d_model=d_model,
                q_heads=hq,
                kv_heads=hkv,
                head_dim=hd,
                scaling=scaling,
                rotary_dim=rotary_dim,
                sliding_window=sw,
                gated=is_gated(mod),
                gate_in_q=giq,
                fused_qkv=fused,
                k_eq_v=lay.k_eq_v,
                has_q_norm=qn is not None,
                has_k_norm=kn is not None,
                q_norm_full_proj=bool(qn_w is not None and hq > 1 and qn_w.numel() == hq * hd),
                k_norm_full_proj=bool(kn_w is not None and hkv > 1 and kn_w.numel() == hkv * hd),
                q_norm_eps=norm_eps(qn) if qn is not None else 1e-6,
                k_norm_eps=norm_eps(kn) if kn is not None else 1e-6,
                has_q_bias=has_qb,
                has_k_bias=has_kb,
                kind=lay.kind,
            )

        if not self.specs:
            raise ValueError(f"No softmax attention layers found for {model_id} (layers={layers})")
        self.att_layers: list[int] = sorted(self.specs)

    def extract_teacher_qk(self, layer: int) -> dict[str, Tensor | None]:
        """Extract CPU FP32 copies of the original layer's ``Wq``, ``Wk``, optional biases, and Q/K norm gains."""
        mod = self.modules[layer]
        sp = self.specs[layer]
        hq, hkv, hd = sp.q_heads, sp.kv_heads, sp.head_dim
        if sp.fused_qkv:
            w = mod.query_key_value.weight.detach().float().cpu().view(hq, 3, hd, -1)
            Wq = w[:, 0].reshape(hq * hd, -1).clone()
            Wk = w[:, 1].reshape(hkv * hd, -1).clone()
            if mod.query_key_value.bias is not None:
                b = mod.query_key_value.bias.detach().float().cpu().view(hq, 3, hd)
                bq, bk = b[:, 0].reshape(hq * hd).clone(), b[:, 1].reshape(hkv * hd).clone()
            else:
                bq, bk = None, None
        else:
            wq_raw = mod.q_proj.weight.detach().float().cpu()
            if sp.gate_in_q:
                Wq = wq_raw.view(hq, 2 * hd, -1)[:, :hd].reshape(hq * hd, -1).clone()
                bq = None
                if mod.q_proj.bias is not None:
                    bq = mod.q_proj.bias.detach().float().cpu().view(hq, 2 * hd)[:, :hd].reshape(hq * hd).clone()
            else:
                Wq = wq_raw.clone()
                bq = None if mod.q_proj.bias is None else mod.q_proj.bias.detach().float().cpu().clone()
            Wk = mod.k_proj.weight.detach().float().cpu().clone()
            bk = None if mod.k_proj.bias is None else mod.k_proj.bias.detach().float().cpu().clone()

        q_gain = _qk_norm_gain(getattr(mod, "q_norm", None), hq, hd)
        k_gain = _qk_norm_gain(getattr(mod, "k_norm", None), hkv, hd)
        return {"Wq": Wq, "Wk": Wk, "bq": bq, "bk": bk, "q_gain": q_gain, "k_gain": k_gain}

    def extract_teacher_vo(self, layer: int) -> dict[str, Tensor | float | bool | None]:
        """Extract CPU FP32 copies of the original layer's frozen ``Wv``, optional ``v_norm``, output gate, and ``Wo``."""
        mod = self.modules[layer]
        sp = self.specs[layer]
        hq, hkv, hd = sp.q_heads, sp.kv_heads, sp.head_dim

        if sp.fused_qkv:
            w = mod.query_key_value.weight.detach().float().cpu().view(hq, 3, hd, -1)
            Wv = w[:, 2].reshape(hkv * hd, -1).clone()
            bv = (
                None
                if mod.query_key_value.bias is None
                else mod.query_key_value.bias.detach().float().cpu().view(hq, 3, hd)[:, 2].reshape(hkv * hd).clone()
            )
            W_gate = b_gate = None
        else:
            vp = mod.k_proj if sp.k_eq_v else mod.v_proj
            Wv = vp.weight.detach().float().cpu().clone()
            bv = None if vp.bias is None else vp.bias.detach().float().cpu().clone()
            if sp.gate_in_q:
                wq_raw = mod.q_proj.weight.detach().float().cpu().view(hq, 2 * hd, -1)
                W_gate = wq_raw[:, hd:].reshape(hq * hd, -1).clone()
                b_gate = (
                    None
                    if mod.q_proj.bias is None
                    else mod.q_proj.bias.detach().float().cpu().view(hq, 2 * hd)[:, hd:].reshape(hq * hd).clone()
                )
            elif sp.gated:
                gp = gate_proj(mod)
                W_gate = gp.weight.detach().float().cpu().clone()
                b_gate = None if gp.bias is None else gp.bias.detach().float().cpu().clone()
            else:
                W_gate = b_gate = None

        vn = getattr(mod, "v_norm", None)
        v_gain = _qk_norm_gain(vn, hkv, hd)
        vn_w = None if vn is None else norm_weight(vn)
        v_norm_full_proj = bool(vn_w is not None and hkv > 1 and vn_w.numel() == hkv * hd)
        v_norm_eps = norm_eps(vn) if vn is not None else 1e-6

        op = _out_proj(mod)
        Wo = op.weight.detach().float().cpu().clone()
        bo = None if op.bias is None else op.bias.detach().float().cpu().clone()
        return {
            "Wv": Wv,
            "bv": bv,
            "v_gain": v_gain,
            "v_norm_eps": v_norm_eps,
            "v_norm_full_proj": v_norm_full_proj,
            "W_gate": W_gate,
            "b_gate": b_gate,
            "Wo": Wo,
            "bo": bo,
        }

    def _v_and_gate(self, layer: int, x: Tensor) -> tuple[Tensor, Tensor | None]:
        """Compute original frozen ``v`` ``[B, KV, T, HD]`` (with ``v_norm`` if any) and optional ``gate`` ``[B, T, H*HD]``."""
        mod = self.modules[layer]
        sp = self.specs[layer]
        B, T, _ = x.shape
        hq, hkv, hd = sp.q_heads, sp.kv_heads, sp.head_dim
        if sp.fused_qkv:
            v = mod.query_key_value(x).view(B, T, hq, 3, hd)[..., 2, :]
            gate = None
        else:
            if sp.k_eq_v:
                v = mod.k_proj(x).view(B, T, hkv, hd)
            else:
                v = mod.v_proj(x).view(B, T, hkv, hd)
            vn = getattr(mod, "v_norm", None)
            if vn is not None:
                v = _apply_qk_norm(vn, v).to(x.dtype)
            if sp.gate_in_q:
                gate = mod.q_proj(x).view(B, T, hq, 2 * hd)[..., hd:].reshape(B, T, hq * hd)
            elif sp.gated:
                gate = gate_proj(mod)(x)
            else:
                gate = None
        return v.transpose(1, 2), gate

    def _student_attention_out(
        self,
        layer: int,
        x: Tensor,
        q: Tensor,
        k: Tensor,
    ) -> Tensor:
        """Run exact frozen value path + native fused SDPA + output gate + ``o_proj`` given student ``(q, k)`` ``[B, H/KV, T, HD]``."""
        mod = self.modules[layer]
        sp = self.specs[layer]
        B, T, _ = x.shape
        v, gate = self._v_and_gate(layer, x)
        q_dt = q.to(v.dtype)
        k_dt = k.to(v.dtype)
        if sp.sliding_window is not None and T > sp.sliding_window:
            mask = causal_mask(T, x.device, sliding_window=sp.sliding_window)
            out = F.scaled_dot_product_attention(
                q_dt, k_dt, v, attn_mask=mask, scale=sp.scaling, enable_gqa=sp.gqa_groups > 1
            )
        else:
            out = F.scaled_dot_product_attention(
                q_dt, k_dt, v, is_causal=True, scale=sp.scaling, enable_gqa=sp.gqa_groups > 1
            )
        out = out.transpose(1, 2).reshape(B, T, sp.q_heads * sp.head_dim)
        if gate is not None:
            out = out * torch.sigmoid(gate.float()).to(out.dtype)
        return _out_proj(mod)(out)

    @contextmanager
    def capture_inputs(self, callback):
        """Invoke ``callback(layer, hidden_states, position_embeddings)`` on every target attention layer."""
        hooks = []
        for layer, mod in self.modules.items():
            def _pre(m, args, kwargs, l=layer):
                x = kwargs.get("hidden_states", args[0] if args else None)
                pe = kwargs.get("position_embeddings", None)
                callback(l, x, pe)

            hooks.append(mod.register_forward_pre_hook(_pre, with_kwargs=True))
        try:
            yield
        finally:
            for h in hooks:
                h.remove()

    @contextmanager
    def patch_students(self, students: dict[int, nn.Module], observer=None):
        """Temporarily replace target attention layers' forward pass with student ``TGALayer`` Q/K computation.

        Preserves exact frozen V, output gate, ``o_proj``, and Hugging Face return tuple structure.
        If ``observer`` is given, calls ``observer(layer, x, q, k, z)`` per layer during the forward pass.
        """
        saved = {}
        try:
            for layer, student in students.items():
                mod = self.modules[layer]
                orig_forward = mod.forward
                saved[layer] = orig_forward

                def _make_forward(l=layer, st=student):
                    def _forward(*args, **kwargs):
                        x = kwargs.get("hidden_states", args[0] if args else None)
                        q, k, z = st.qk(x, return_z=True)
                        if observer is not None:
                            observer(l, x, q, k, z)
                        y = self._student_attention_out(l, x, q, k)
                        return y, None

                    return _forward

                mod.forward = _make_forward()
            yield
        finally:
            for layer, orig_forward in saved.items():
                self.modules[layer].forward = orig_forward


def causal_mask(seq_len: int, device: torch.device, sliding_window: int | None = None) -> Tensor:
    """Boolean ``[T, T]`` attention mask (True where key position ``s <= t`` and within window)."""
    idx = torch.arange(seq_len, device=device)
    diff = idx[:, None] - idx[None, :]
    mask = diff >= 0
    if sliding_window is not None:
        mask = mask & (diff < sliding_window)
    return mask
