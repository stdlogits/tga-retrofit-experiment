"""Stage 2 — Canonical Triply Gated Attention (TGA, condition ``S``) layer (NoPE).

Absorbs the Stage 1 ICA rotation directly into ``W_k`` and ``W_q`` at initialization, removes RoPE
(NoPE), applies pinned pre-norm SiLU + weightless RMSNorm on keys, and applies unpinned pre-norm
SiLU + ``HeadRMSNorm`` with strictly positive ``q_gain > 0`` on queries.

During distillation (``frozen=False``):
    k_raw = F.linear(x, k_proj).view(B, T, KV, HD)
    z     = pin(k_raw)                     # batch mean/std in train (grad through stats), EMA in eval
    k     = rms_normalize(silu(z))         # weightless RMSNorm after SiLU
    q_raw = F.linear(x, q_proj, q_bias).view(B, T, H, HD)
    q     = rms_normalize(silu(q_raw)) * q_gain

After distillation, ``freeze()`` folds ``(pin_mean, pin_var)`` directly into ``(k_proj, k_bias_frozen)``:
    k_proj_frozen = k_proj / sqrt(pin_var + eps)
    k_bias_frozen = -pin_mean / sqrt(pin_var + eps)

Deployed inference has zero runtime basis matrices, zero RoPE, and zero runtime pinning ops.

Pole split (``split=True``): every channel gets a ``+`` and a ``−`` pole with rows of their own, and
the poles are subtracted before the norms:
    q = rms_normalize(act(q_raw⁺) − act(q_raw⁻)) * q_gain
    k = rms_normalize(act(pin⁺(k_raw⁺)) − act(pin⁻(k_raw⁻)))
so each channel's score ``q_c k_c`` keeps all four pole pairings (``++``, ``+−``, ``−+``, ``−−``) where
the unsplit gate keeps ``++``. Initialized tied (``W⁻ = −W⁺``), the split reproduces the linear ICA
coordinates exactly, since ``silu(u) − silu(−u) = relu(u) − relu(−u) = u``.

Thresholds (``thresh=True``, split only): every pole gets a learned threshold ``θ``, zero at init, and
fires on ``act(u − θ)``; a firing-rate penalty (``pole_rates``, ``rate_penalty``) is what moves them.

Learned decoder (``decoder=True``, split only): each head's ``2·HD`` poles write learned directions,
``q_pre = D [act(+); act(−)]``, with ``D`` a ``[HD, 2·HD]`` matrix per head (``[I | −I]`` at init, so
the start is still the split), in place of the fixed ``act(+) − act(−)``.
"""

from __future__ import annotations

import torch
import torch.nn.functional as F
from torch import Tensor, nn

from .adapter import AttnSpec, TeacherAttention, apply_rope

PIN_MOMENTUM = 0.05
PIN_EPS = 1e-5
Q_GAIN_MIN = 1e-4
ACTS = {"silu": F.silu, "relu": F.relu}
RATE_TAU = 0.25
POLE_KEYS = ("q+", "k+", "q-", "k-")


def pole_rates(p: dict[str, Tensor], skip: int, tau: float = RATE_TAU) -> Tensor:
    """Each pole's soft firing rate over the batch, all poles flattened: the mean over tokens past
    ``skip`` of ``sigmoid(u / (tau · std(u)))`` for the pole's thresholded pre-activation ``u``, the
    std per pole over the batch and detached. Scale-free per pole; ``tau`` sets how wide a band
    around the threshold the gradient sees."""
    rates = []
    for key in POLE_KEYS:
        if key not in p:
            continue
        z = p[key][:, skip:].float()
        s = z.detach().flatten(0, 1).std(dim=0).clamp_min(1e-6)
        rates.append(torch.sigmoid(z / (tau * s)).mean(dim=(0, 1)).flatten())
    return torch.cat(rates)


def rate_penalty(rates: Tensor, target: float = 0.0) -> Tensor:
    """The mean soft rate, or with a ``target`` the mean excess over it, ``relu(r − target)``: a hinge
    that leaves poles firing at or under the target alone."""
    return (rates - target).clamp_min(0).mean() if target > 0 else rates.mean()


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


class TGALayer(nn.Module):
    """Canonical pre-norm SiLU TGA layer (NoPE, unpinned Q SiLU with ``q_gain > 0`` + pinned K SiLU).

    With ``split=True`` each channel has a ``+`` and a ``−`` pole (``*_neg`` rows, biases and pinning
    stats), and ``act`` picks the poles' nonlinearity (``silu`` or ``relu``).
    """

    def __init__(
        self,
        spec: AttnSpec,
        *,
        pin_eps: float = PIN_EPS,
        norm_eps: float | None = None,
        split: bool = False,
        act: str = "silu",
        thresh: bool = False,
        decoder: bool = False,
    ):
        super().__init__()
        if act not in ACTS:
            raise ValueError(f"act must be one of {sorted(ACTS)}, got {act!r}")
        if (thresh or decoder) and not split:
            raise ValueError("thresholds and the learned decoder need the pole split")
        self.spec = spec
        self.pin_eps = float(pin_eps)
        self.norm_eps = float(norm_eps if norm_eps is not None else spec.q_norm_eps)
        self.split = bool(split)
        self.act = act
        self.thresh = bool(thresh)
        self.decoder = bool(decoder)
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

        if self.split:
            self.q_proj_neg = nn.Parameter(torch.empty(hq * hd, d, dtype=torch.float32))
            self.k_proj_neg = nn.Parameter(torch.empty(hkv * hd, d, dtype=torch.float32))
            if spec.has_q_bias:
                self.q_bias_neg = nn.Parameter(torch.zeros(hq * hd, dtype=torch.float32))
            else:
                self.register_parameter("q_bias_neg", None)
            self.register_buffer("pin_mean_neg", torch.zeros(hkv, hd, dtype=torch.float32))
            self.register_buffer("pin_var_neg", torch.ones(hkv, hd, dtype=torch.float32))
            self.register_buffer("k_bias_neg_frozen", None)
        if self.decoder:
            eye = torch.eye(hd, dtype=torch.float32)
            start = torch.cat([eye, -eye], dim=1)
            self.q_dec = nn.ParameterList([nn.Parameter(start.clone()) for _ in range(hq)])
            self.k_dec = nn.ParameterList([nn.Parameter(start.clone()) for _ in range(hkv)])
        if self.thresh:
            for sfx in ("", "_neg"):
                self.register_parameter(f"q_thresh{sfx}", nn.Parameter(torch.zeros(hq, hd, dtype=torch.float32)))
                self.register_parameter(f"k_thresh{sfx}", nn.Parameter(torch.zeros(hkv, hd, dtype=torch.float32)))

    def thresholds(self) -> list[nn.Parameter]:
        if not self.thresh:
            return []
        return [self.q_thresh, self.k_thresh, self.q_thresh_neg, self.k_thresh_neg]

    def matrices(self) -> list[nn.Parameter]:
        """The 2D projections ``NorMuonH`` trains (both poles' rows under the split)."""
        out = [self.q_proj, self.k_proj]
        if self.split:
            out += [self.q_proj_neg, self.k_proj_neg]
        if self.decoder:
            out += list(self.q_dec) + list(self.k_dec)
        return out

    def biases(self) -> list[nn.Parameter]:
        out = [self.q_bias] + ([self.q_bias_neg] if self.split else [])
        return [b for b in out if b is not None] + self.thresholds()

    @classmethod
    def from_teacher_and_basis(
        cls,
        spec: AttnSpec,
        teacher_w: dict[str, Tensor | None],
        bases_per_kv: list[dict[str, Tensor | int]],
        *,
        split: bool = False,
        act: str = "silu",
        thresh: bool = False,
        decoder: bool = False,
    ) -> TGALayer:
        layer = cls(spec, split=split, act=act, thresh=thresh, decoder=decoder)
        Wq_init, Wk_init, bq_init = absorb_ica_weights(spec, teacher_w, bases_per_kv)
        with torch.no_grad():
            layer.q_proj.copy_(Wq_init)
            layer.k_proj.copy_(Wk_init)
            if layer.q_bias is not None and bq_init is not None:
                layer.q_bias.copy_(bq_init)
            if split:
                layer.q_proj_neg.copy_(-Wq_init)
                layer.k_proj_neg.copy_(-Wk_init)
                if layer.q_bias_neg is not None and bq_init is not None:
                    layer.q_bias_neg.copy_(-bq_init)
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
        """Initialize key pinning stats and per-head ``q_gain`` scale on calibration docs."""
        sp = self.spec
        B, T, _ = x_calib.shape
        device = self.q_proj.device
        x = x_calib.to(device=device, dtype=self.k_proj.dtype)

        pins = [(self.k_proj, self.pin_mean, self.pin_var)]
        if self.split:
            pins.append((self.k_proj_neg, self.pin_mean_neg, self.pin_var_neg))
        for w, mean, var in pins:
            k_raw = F.linear(x, w).view(B, T, sp.kv_heads, sp.head_dim).float()
            k_valid = k_raw[:, skip:].reshape(-1, sp.kv_heads, sp.head_dim)
            mean.copy_(k_valid.mean(dim=0))
            var.copy_(k_valid.var(dim=0, unbiased=False).clamp_min(1e-6))

        was_training = self.training
        self.eval()
        q, k_tga = self.qk(x)
        self.train(was_training)
        q_unit = q / self.q_gain[None, :, None, :]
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
            scales.append(alpha)
        return {"mean_q_gain": sum(scales) / len(scales), "min_q_gain": min(scales), "max_q_gain": max(scales)}

    def cast_working_weights(self, dtype: torch.dtype) -> None:
        """Cast the projections' and biases' working copies to ``dtype`` (after optimizer materializes FP32 masters)."""
        for p in self.matrices() + self.biases():
            p.data = p.data.to(dtype)

    @torch.no_grad()
    def clamp_positive_q_gain(self, min_val: float = Q_GAIN_MIN) -> None:
        """Project ``q_gain`` onto ``[min_val, +inf)`` to keep every channel gain strictly positive."""
        self.q_gain.data.clamp_min_(min_val)

    def _pin(self, k_raw: Tensor, *, neg: bool = False) -> Tensor:
        """Standardize ``k_raw`` ``[B, T, KV, HD]`` in FP32 with gradients through batch stats during training."""
        mean, var = (self.pin_mean_neg, self.pin_var_neg) if neg else (self.pin_mean, self.pin_var)
        kf = k_raw.float()
        if self.training:
            flat = kf.reshape(-1, kf.shape[-2], kf.shape[-1])
            bm = flat.mean(dim=0)
            bv = flat.var(dim=0, unbiased=False)
            with torch.no_grad():
                mean.mul_(1.0 - PIN_MOMENTUM).add_(bm, alpha=PIN_MOMENTUM)
                var.mul_(1.0 - PIN_MOMENTUM).add_(bv, alpha=PIN_MOMENTUM)
            return (kf - bm) * torch.rsqrt(bv + self.pin_eps)
        return (kf - mean) * torch.rsqrt(var + self.pin_eps)

    def _q_raw(self, xm: Tensor, *, neg: bool = False) -> Tensor:
        sp = self.spec
        B, T, _ = xm.shape
        w, b = (self.q_proj_neg, self.q_bias_neg) if neg else (self.q_proj, self.q_bias)
        return F.linear(xm, w, b).view(B, T, sp.q_heads, sp.head_dim).float()

    def _k_z(self, xm: Tensor, *, neg: bool = False) -> Tensor:
        """A pole's pinned pre-activation key ``[B, T, KV, HD]`` in FP32."""
        sp = self.spec
        B, T, _ = xm.shape
        if self.frozen:
            w, b = (self.k_proj_neg, self.k_bias_neg_frozen) if neg else (self.k_proj, self.k_bias_frozen)
            return F.linear(xm, w, b.to(xm.dtype)).view(B, T, sp.kv_heads, sp.head_dim).float()
        w = self.k_proj_neg if neg else self.k_proj
        return self._pin(F.linear(xm, w).view(B, T, sp.kv_heads, sp.head_dim), neg=neg)

    def poles(self, x: Tensor) -> dict[str, Tensor]:
        """Each pole's pre-activation ``[B, T, heads, HD]``, less its threshold: ``q+``, ``k+`` and, under
        the split, ``q-``, ``k-``. A pole fires where its entry is positive."""
        xm = x.to(self.q_proj.dtype)
        out = {"q+": self._q_raw(xm), "k+": self._k_z(xm)}
        if self.split:
            out["q-"] = self._q_raw(xm, neg=True)
            out["k-"] = self._k_z(xm, neg=True)
        if self.thresh:
            for side in ("q", "k"):
                out[f"{side}+"] = out[f"{side}+"] - getattr(self, f"{side}_thresh").float()
                out[f"{side}-"] = out[f"{side}-"] - getattr(self, f"{side}_thresh_neg").float()
        return out

    def qk(self, x: Tensor, *, return_z: bool = False):
        """Compute NoPE TGA ``(q, k)`` ``[B, H, T, HD]``, ``[B, KV, T, HD]`` in FP32 (and optionally the ``+`` pole's key pre-activation ``z``)."""
        p = self.poles(x)
        q, k = self.qk_from_poles(p)
        return (q, k, p["k+"]) if return_z else (q, k)

    def decoders(self) -> tuple[Tensor, Tensor]:
        """Each head's decoder, ``[H, HD, 2HD]`` and ``[KV, HD, 2HD]`` in FP32 (``[I | −I]`` when fixed)."""
        sp = self.spec
        if self.decoder:
            return torch.stack(list(self.q_dec)).float(), torch.stack(list(self.k_dec)).float()
        eye = torch.eye(sp.head_dim, device=self.q_proj.device)
        start = torch.cat([eye, -eye], dim=1)
        return start.expand(sp.q_heads, -1, -1), start.expand(sp.kv_heads, -1, -1)

    def neurons(self, p: dict[str, Tensor]) -> tuple[Tensor, Tensor]:
        """The split's poles as neurons, ``[B, T, heads, 2HD]`` activations: ``+`` poles, then ``−`` poles."""
        act = ACTS[self.act]
        return torch.cat([act(p["q+"]), act(p["q-"])], dim=-1), torch.cat([act(p["k+"]), act(p["k-"])], dim=-1)

    def qk_from_poles(self, p: dict[str, Tensor]) -> tuple[Tensor, Tensor]:
        if self.decoder:
            zq, zk = self.neurons(p)
            dq, dk = self.decoders()
            qa = torch.einsum("bthn,hdn->bthd", zq, dq)
            ka = torch.einsum("bthn,hdn->bthd", zk, dk)
            q = (rms_normalize(qa, self.norm_eps) * self.q_gain).transpose(1, 2)
            return q, rms_normalize(ka, self.norm_eps).transpose(1, 2)
        act = ACTS[self.act]
        qa = act(p["q+"])
        ka = act(p["k+"])
        if self.split:
            qa = qa - act(p["q-"])
            ka = ka - act(p["k-"])
        q = (rms_normalize(qa, self.norm_eps) * self.q_gain).transpose(1, 2)
        k = rms_normalize(ka, self.norm_eps).transpose(1, 2)
        return q, k

    def attn_logp(self, x: Tensor, mask: Tensor, *, return_all: bool = False):
        """Compute NoPE TGA log attention probabilities ``[B, H, T, T]`` in FP32 (zero-copy GQA matmul)."""
        q, k, z = self.qk(x, return_z=True)
        lp = self.logp(q, k, mask)
        return (lp, q, k, z) if return_all else lp

    def logp(self, q: Tensor, k: Tensor, mask: Tensor) -> Tensor:
        sp = self.spec
        B, H, T, HD = q.shape
        KV, G = sp.kv_heads, sp.gqa_groups
        qg = q.view(B, KV, G, T, HD)
        kg = k.unsqueeze(2)
        if self.q_proj.dtype in (torch.bfloat16, torch.float16) and q.device.type in ("cuda", "mps"):
            logits = torch.matmul(qg.to(self.q_proj.dtype), kg.to(self.q_proj.dtype).transpose(-1, -2)).float()
        else:
            logits = torch.matmul(qg, kg.transpose(-1, -2))
        logits = logits.reshape(B, H, T, T) * sp.scaling
        return logits.masked_fill(~mask, -1e9).log_softmax(dim=-1)

    def _folded_key(self, *, neg: bool = False) -> tuple[Tensor, Tensor]:
        """A pole's key projection with its pinning stats folded in: ``(k_proj_frozen, k_bias_frozen)``."""
        sp = self.spec
        if self.frozen:
            return (
                (self.k_proj_neg if neg else self.k_proj).float(),
                (self.k_bias_neg_frozen if neg else self.k_bias_frozen).float(),
            )
        w = self.k_proj_neg if neg else self.k_proj
        mean, var = (self.pin_mean_neg, self.pin_var_neg) if neg else (self.pin_mean, self.pin_var)
        inv_std = torch.rsqrt(var + self.pin_eps)
        wk = w.float().view(sp.kv_heads, sp.head_dim, sp.d_model)
        return (
            (wk * inv_std[:, :, None]).reshape(sp.kv_heads * sp.head_dim, sp.d_model),
            (-mean * inv_std).reshape(sp.kv_heads * sp.head_dim),
        )

    @torch.no_grad()
    def freeze(self) -> TGALayer:
        """Return a frozen copy with key pinning stats folded into ``(k_proj, k_bias_frozen)``."""
        sp = self.spec
        out = TGALayer(
            sp, pin_eps=self.pin_eps, norm_eps=self.norm_eps, split=self.split, act=self.act, thresh=self.thresh, decoder=self.decoder
        )
        out = out.to(self.q_proj.device)
        out.q_proj.copy_(self.q_proj.float())
        out.q_gain.copy_(self.q_gain.float())
        if out.q_bias is not None and self.q_bias is not None:
            out.q_bias.copy_(self.q_bias.float())
        out.pin_mean.copy_(self.pin_mean)
        out.pin_var.copy_(self.pin_var)
        wk, bk = self._folded_key()
        out.k_proj.copy_(wk)
        out.k_bias_frozen = bk.clone()
        if self.split:
            out.q_proj_neg.copy_(self.q_proj_neg.float())
            if out.q_bias_neg is not None and self.q_bias_neg is not None:
                out.q_bias_neg.copy_(self.q_bias_neg.float())
            out.pin_mean_neg.copy_(self.pin_mean_neg)
            out.pin_var_neg.copy_(self.pin_var_neg)
            wk, bk = self._folded_key(neg=True)
            out.k_proj_neg.copy_(wk)
            out.k_bias_neg_frozen = bk.clone()
        for t_out, t_in in zip(out.thresholds(), self.thresholds()):
            t_out.copy_(t_in.float())
        if self.decoder:
            for d_out, d_in in zip(list(out.q_dec) + list(out.k_dec), list(self.q_dec) + list(self.k_dec)):
                d_out.copy_(d_in.float())
        out.frozen = True
        out.eval()
        return out

    def export_state(self) -> dict[str, Tensor | float | str | bool | None]:
        """Serialize both trainable and frozen weights for checkpointing."""
        f = self.freeze()

        def cpu(t: Tensor | None) -> Tensor | None:
            return None if t is None else t.detach().float().cpu()

        state = {
            "q_proj": cpu(self.q_proj),
            "k_proj": cpu(self.k_proj),
            "q_gain": cpu(self.q_gain),
            "q_bias": cpu(self.q_bias),
            "pin_mean": cpu(self.pin_mean),
            "pin_var": cpu(self.pin_var),
            "k_proj_frozen": cpu(f.k_proj),
            "k_bias_frozen": cpu(f.k_bias_frozen),
            "pin_eps": self.pin_eps,
            "norm_eps": self.norm_eps,
            "split": self.split,
            "act": self.act,
            "thresh": self.thresh,
            "decoder": self.decoder,
        }
        if self.decoder:
            dq, dk = self.decoders()
            state.update({"q_dec": cpu(dq), "k_dec": cpu(dk)})
        if self.thresh:
            state.update({n: cpu(getattr(self, n)) for n in ("q_thresh", "k_thresh", "q_thresh_neg", "k_thresh_neg")})
        if self.split:
            state.update(
                {
                    "q_proj_neg": cpu(self.q_proj_neg),
                    "k_proj_neg": cpu(self.k_proj_neg),
                    "q_bias_neg": cpu(self.q_bias_neg),
                    "pin_mean_neg": cpu(self.pin_mean_neg),
                    "pin_var_neg": cpu(self.pin_var_neg),
                    "k_proj_neg_frozen": cpu(f.k_proj_neg),
                    "k_bias_neg_frozen": cpu(f.k_bias_neg_frozen),
                }
            )
        return state

    @classmethod
    def from_checkpoint_state(cls, spec: AttnSpec, state: dict, *, frozen: bool = True) -> TGALayer:
        split = bool(state.get("split", False))
        layer = cls(
            spec,
            pin_eps=float(state.get("pin_eps", PIN_EPS)),
            norm_eps=float(state.get("norm_eps", spec.q_norm_eps)),
            split=split,
            act=str(state.get("act", "silu")),
            thresh=bool(state.get("thresh", False)),
            decoder=bool(state.get("decoder", False)),
        )
        with torch.no_grad():
            layer.q_gain.copy_(state["q_gain"].float())
            for sfx in [""] + (["_neg"] if split else []):
                getattr(layer, f"q_proj{sfx}").copy_(state[f"q_proj{sfx}"].float())
                qb = getattr(layer, f"q_bias{sfx}")
                if qb is not None and state.get(f"q_bias{sfx}") is not None:
                    qb.copy_(state[f"q_bias{sfx}"].float())
                getattr(layer, f"pin_mean{sfx}").copy_(state[f"pin_mean{sfx}"].float())
                getattr(layer, f"pin_var{sfx}").copy_(state[f"pin_var{sfx}"].float())
                if frozen:
                    getattr(layer, f"k_proj{sfx}").copy_(state[f"k_proj{sfx}_frozen"].float())
                    setattr(layer, f"k_bias{sfx}_frozen", state[f"k_bias{sfx}_frozen"].float().clone())
                else:
                    getattr(layer, f"k_proj{sfx}").copy_(state[f"k_proj{sfx}"].float())
            for n in ("q_thresh", "k_thresh", "q_thresh_neg", "k_thresh_neg") if layer.thresh else ():
                getattr(layer, n).copy_(state[n].float())
            if layer.decoder:
                for side in ("q", "k"):
                    for d_out, d_in in zip(getattr(layer, f"{side}_dec"), state[f"{side}_dec"]):
                        d_out.copy_(d_in.float())
            layer.frozen = frozen
        return layer
