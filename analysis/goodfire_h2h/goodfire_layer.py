"""Faithful implementation of Goodfire's 2x split-sign ICA ReLU Q/K attention neurons.

Matches Appendix §§1-4 of "Neuron-Based Attention Might Just Work":
- 2x expansion (M = 2 * head_dim neurons per query head and per KV head).
- Per-KV-head skew-oriented whitened FastICA on pre-norm native k_proj outputs, dual inverse-transpose
  transform on tied query heads, exact-identity split-sign doubling [+W_ica; -W_ica] with matching
  decoders [+D_ica; -D_ica] (so zero-bias init reproduces native W_q x and W_k x identically).
- Quantile bias initialization at the (1 - rate_cap) percentile so neurons start right at target rate.
- Differentiable K-pinning (EMA momentum 0.05, eps 1e-5, skipping pos 0) folded algebraically at
  freeze(); unpinned Q with learned biases; zero decoder bias.
- Strictly frozen base-model q_norm / k_norm and optional RoPE applied after decoding back to
  head_dim, leaving KV-cache shape and attention dot-product unchanged.
- Per-head NorMuonH (Hyperball retraction) on 2D matrices (wq, wk, dec_q, dec_k) + AdamW on
  biases and per-dim gains (bq, bk, q_gain, k_gain).
- Straight-through squared firing-rate hinge loss: lambda * ReLU(r_j - rate_cap)^2.
"""

from __future__ import annotations

import math
from pathlib import Path

import torch
import torch.nn.functional as F
from torch import Tensor, nn

from tga_retrofit.adapter import AttnSpec, TeacherAttention, apply_rope
from tga_retrofit.cache import TeacherCache
from tga_retrofit.ica import _finalize_basis, _pca_whiten, fastica_whitened_batch, fit_ica_subspace
from tga_retrofit.paths import ICA_DIR, model_stem

PIN_MOMENTUM = 0.05
PIN_EPS = 1e-5
STE_TAU = 0.25


def prenorm_ica_path(model_id: str, seq_len: int) -> Path:
    return ICA_DIR / f"{model_stem(model_id)}_T{seq_len}_prenorm_k.pt"


@torch.no_grad()
def fit_or_load_prenorm_k_ica(
    cache: TeacherCache,
    device: torch.device,
    *,
    max_samples: int = 32_768,
    seed: int = 0,
) -> dict[int, list[dict[str, Tensor | int]]]:
    """Fit (or load cached) per-KV-head FastICA on native pre-norm ``k_proj`` outputs."""
    path = prenorm_ica_path(cache.model_id, cache.seq_len)
    if path.exists():
        data = torch.load(path, weights_only=False)["bases"]
        return {
            l: [dict(data[(l, g)]) for g in range(cache.specs[l].kv_heads)]
            for l in cache.att_layers
        }

    ICA_DIR.mkdir(parents=True, exist_ok=True)
    fit_idx = cache.calib_fit_indices
    skip = cache.skip
    bases_flat: dict[tuple[int, int], dict[str, Tensor | int]] = {}

    for l in cache.att_layers:
        sp = cache.specs[l]
        tw = cache.teacher_weights[l]
        Wk0 = tw["Wk"].to(device=device, dtype=torch.float32)
        bk0 = None if tw["bk"] is None else tw["bk"].to(device=device, dtype=torch.float32)

        k_chunks = []
        for start in range(0, len(fit_idx), 16):
            x = cache.load_x(l, fit_idx[start : start + 16], device=device).float()
            k_raw = F.linear(x, Wk0, bk0).view(x.shape[0], x.shape[1], sp.kv_heads, sp.head_dim)
            k_chunks.append(k_raw[:, skip:].reshape(-1, sp.kv_heads, sp.head_dim).cpu())
        K_all = torch.cat(k_chunks, dim=0)  # [N, KV, HD]
        if K_all.shape[0] > max_samples:
            gen = torch.Generator().manual_seed(seed + l)
            perm = torch.randperm(K_all.shape[0], generator=gen)[:max_samples]
            K_all = K_all[perm]

        if device.type == "cuda":
            by_rank: dict[int, list[tuple[int, dict]]] = {}
            for g in range(sp.kv_heads):
                pca = _pca_whiten(K_all[:, g], 1e-4, device)
                by_rank.setdefault(int(pca["rank"]), []).append((g, pca))
            for r, items in by_rank.items():
                Z_b = torch.stack([it[1]["Z"] for it in items], dim=0)
                seeds = [seed + l * 100 + it[0] for it in items]
                Rs, iters = fastica_whitened_batch(Z_b, seeds, max_iter=500, tol=1e-4)
                for (g, pca), R_g, n_it in zip(items, Rs, iters):
                    bases_flat[(l, g)] = _finalize_basis(pca, R_g, int(n_it))
        else:
            for g in range(sp.kv_heads):
                bases_flat[(l, g)] = fit_ica_subspace(
                    K_all[:, g], seed=seed + l * 100 + g, rank_tol=1e-4, max_iter=500, tol=1e-4, ica_device=device
                )

    torch.save({"model_id": cache.model_id, "seq_len": cache.seq_len, "bases": bases_flat}, path)
    return {
        l: [dict(bases_flat[(l, g)]) for g in range(cache.specs[l].kv_heads)]
        for l in cache.att_layers
    }


def build_split_sign_ica_init(
    spec: AttnSpec,
    teacher_w: dict[str, Tensor | None],
    k_bases_per_kv: list[dict[str, Tensor | int]],
    x_calib: Tensor,
    skip: int,
) -> tuple[list[Tensor], list[Tensor], list[Tensor], list[Tensor], list[Tensor]]:
    """Build exact-identity 2x split-sign ICA encoder/decoder matrices in native pre-norm Q/K space.

    For KV head g with pre-norm K-ICA (W, Winv, tau, s):
        M_k = diag(s / tau) @ W
        R_k = Winv @ diag(s * tau)          (M_k @ R_k = I, so (M_k k)^T R_k^T = k^T)
        Wk_pos = M_k @ Wk0_g                ([HD, d])
        Dk_pos = R_k^T                      ([HD, HD])
        Wk_init = [Wk_pos; -Wk_pos]         ([2*HD, d])
        Dk_init = [Dk_pos; -Dk_pos]         ([2*HD, HD])

    For tied query head h in group g:
        M_q_raw = diag(s * tau) @ Winv^T
        R_q_raw = W^T @ diag(s / tau)       (M_q_raw @ R_q_raw = I)
    We further balance each query ICA coordinate to unit calibration std sigma_q so Wq_pos x has
    well-conditioned O(1) scale while preserving the exact identity:
        M_q = diag(1 / sigma_q) @ M_q_raw
        R_q = R_q_raw @ diag(sigma_q)
        Wq_pos = M_q @ Wq0_h, bq_base = M_q @ bq0_h
        Dq_pos = R_q^T
    """
    hq, hkv, hd, d = spec.q_heads, spec.kv_heads, spec.head_dim, spec.d_model
    G = spec.gqa_groups
    Wq0 = teacher_w["Wq"].double().view(hq, hd, d)
    Wk0 = teacher_w["Wk"].double().view(hkv, hd, d)
    bq0 = None if teacher_w["bq"] is None else teacher_w["bq"].double().view(hq, hd)
    x_flat = x_calib[:, skip:].reshape(-1, d).cpu().double()

    wk_list: list[Tensor] = []
    dk_list: list[Tensor] = []
    wq_list: list[Tensor] = [torch.empty(0)] * hq
    dq_list: list[Tensor] = [torch.empty(0)] * hq
    bq_base_list: list[Tensor] = [torch.zeros(2 * hd, dtype=torch.float32)] * hq

    for g in range(hkv):
        pk = k_bases_per_kv[g]
        W = pk["W"].double().cpu()
        Winv = pk["Winv"].double().cpu()
        tau = pk["tau"].double().cpu()
        s = pk["s"].double().cpu()

        M_k = (s / tau)[:, None] * W  # [HD, HD]
        R_k = Winv * (s * tau)[None, :]  # [HD, HD]
        Wk_pos = M_k @ Wk0[g]  # [HD, d]
        Dk_pos = R_k.T  # [HD, HD]
        wk_list.append(torch.cat([Wk_pos, -Wk_pos], dim=0).float())
        dk_list.append(torch.cat([Dk_pos, -Dk_pos], dim=0).float())

        M_q_raw = (s * tau)[:, None] * Winv.T  # [HD, HD]
        R_q_raw = W.T * (s / tau)[None, :]  # [HD, HD]
        for h in range(g * G, (g + 1) * G):
            Wq_raw = M_q_raw @ Wq0[h]  # [HD, d]
            q_act = x_flat @ Wq_raw.T  # [N, HD]
            if bq0 is not None:
                q_act = q_act + (M_q_raw @ bq0[h])[None, :]
            sigma_q = q_act.std(dim=0, unbiased=False).clamp_min(1e-4)
            Wq_pos = Wq_raw / sigma_q[:, None]
            Dq_pos = (R_q_raw * sigma_q[None, :]).T  # [HD, HD]
            wq_list[h] = torch.cat([Wq_pos, -Wq_pos], dim=0).float()
            dq_list[h] = torch.cat([Dq_pos, -Dq_pos], dim=0).float()
            if bq0 is not None:
                b_pos = (M_q_raw @ bq0[h]) / sigma_q
                bq_base_list[h] = torch.cat([b_pos, -b_pos], dim=0).float()

    return wq_list, wk_list, dq_list, dk_list, bq_base_list


def ste_rate_hinge(pre_q: Tensor, pre_k: Tensor, *, target: float, skip: int, tau: float = STE_TAU) -> Tensor:
    """Straight-through squared firing-rate hinge: mean(ReLU(r_j - target)^2) over Q and K neurons.

    Forward value uses the exact hard firing rate r_j = mean(pre > 0) across batch & positions >= skip;
    backward passes gradients through sigmoid(pre / (tau * std(pre))).
    """
    losses = []
    for pre in (pre_q, pre_k):
        z = pre[:, skip:].float()  # [B, T', H, M]
        hard = (z > 0.0).float()
        std = z.detach().flatten(0, 1).std(dim=0, unbiased=False).clamp_min(1e-6)
        soft = torch.sigmoid(z / (tau * std[None, None]))
        fired = hard + (soft - soft.detach())
        rates = fired.mean(dim=(0, 1))  # [H, M]
        losses.append((rates - target).clamp_min(0.0).pow(2).mean())
    return 0.5 * (losses[0] + losses[1])


class GoodfireQKLayer(nn.Module):
    """Goodfire 2x split-sign ICA ReLU Q/K neuron layer with K-pinning and frozen base QK norms."""

    def __init__(
        self,
        spec: AttnSpec,
        teacher_w: dict[str, Tensor | None],
        *,
        expansion: int = 2,
        keep_rope: bool = True,
        pin_eps: float = PIN_EPS,
    ):
        super().__init__()
        self.spec = spec
        self.expansion = int(expansion)
        self.n_neurons = spec.head_dim * self.expansion
        self.keep_rope = bool(keep_rope)
        self.pin_eps = float(pin_eps)
        self.frozen = False

        hq, hkv, hd, d = spec.q_heads, spec.kv_heads, spec.head_dim, spec.d_model
        m = self.n_neurons

        # Per-head 2D matrices for exact per-head NorMuonH Hyperball retraction (Appendix §4.2)
        self.wq = nn.ParameterList([nn.Parameter(torch.empty(m, d, dtype=torch.float32)) for _ in range(hq)])
        self.wk = nn.ParameterList([nn.Parameter(torch.empty(m, d, dtype=torch.float32)) for _ in range(hkv)])
        self.dec_q = nn.ParameterList([nn.Parameter(torch.empty(m, hd, dtype=torch.float32)) for _ in range(hq)])
        self.dec_k = nn.ParameterList([nn.Parameter(torch.empty(m, hd, dtype=torch.float32)) for _ in range(hkv)])

        # Learned biases and per-dim decoder gains (AdamW)
        self.bq = nn.Parameter(torch.zeros(hq, m, dtype=torch.float32))
        self.bk = nn.Parameter(torch.zeros(hkv, m, dtype=torch.float32))
        self.q_gain = nn.Parameter(torch.ones(hq, hd, dtype=torch.float32))
        self.k_gain = nn.Parameter(torch.ones(hkv, hd, dtype=torch.float32))

        # Differentiable K-pinning EMA buffers (folded on freeze())
        self.register_buffer("pin_mean_k", torch.zeros(hkv, m, dtype=torch.float32))
        self.register_buffer("pin_var_k", torch.ones(hkv, m, dtype=torch.float32))
        self.register_buffer("k_bias_frozen", None)

        # Strictly frozen base-model post-linear Q/K norm weights (Appendix §1)
        qg = teacher_w["q_gain"]
        kg = teacher_w["k_gain"]
        self.register_buffer("teacher_q_gain", None if qg is None else qg.detach().float().clone())
        self.register_buffer("teacher_k_gain", None if kg is None else kg.detach().float().clone())

    def matrices(self) -> list[nn.Parameter]:
        """Per-head 2D matrices trained on Hyperball spheres by NorMuonH."""
        return [*self.wq, *self.wk, *self.dec_q, *self.dec_k]

    def adamw_params(self) -> list[nn.Parameter]:
        """Biases and gains trained by AdamW."""
        return [self.bq, self.bk, self.q_gain, self.k_gain]

    @classmethod
    def from_teacher_and_ica(
        cls,
        spec: AttnSpec,
        teacher_w: dict[str, Tensor | None],
        k_bases_per_kv: list[dict[str, Tensor | int]],
        x_calib: Tensor,
        *,
        skip: int,
        rate_cap: float = 0.07,
        keep_rope: bool = True,
        init_quantile_bias: bool = True,
    ) -> GoodfireQKLayer:
        layer = cls(spec, teacher_w, expansion=2, keep_rope=keep_rope)
        wq_list, wk_list, dq_list, dk_list, bq_base = build_split_sign_ica_init(
            spec, teacher_w, k_bases_per_kv, x_calib, skip
        )
        with torch.no_grad():
            for h in range(spec.q_heads):
                layer.wq[h].copy_(wq_list[h])
                layer.dec_q[h].copy_(dq_list[h])
                layer.bq[h].copy_(bq_base[h])
            for g in range(spec.kv_heads):
                layer.wk[g].copy_(wk_list[g])
                layer.dec_k[g].copy_(dk_list[g])
        layer.calibrate_init(x_calib, skip=skip, rate_cap=rate_cap, init_quantile_bias=init_quantile_bias)
        return layer

    @torch.no_grad()
    def calibrate_init(
        self,
        x_calib: Tensor,
        *,
        skip: int,
        rate_cap: float = 0.07,
        init_quantile_bias: bool = True,
    ) -> dict[str, float]:
        """Initialize K-pinning stats and (optionally) set bq/bk to the (1 - rate_cap) quantile."""
        device = self.bq.device
        x = x_calib.to(device=device, dtype=torch.float32)
        B, T, D = x.shape

        # Compute calibration K pre-activations (skipping pos 0 per Appendix §4.1, or skip)
        wk_cat = torch.cat([w.float() for w in self.wk], dim=0)  # [KV*M, D]
        k_raw = F.linear(x, wk_cat).view(B, T, self.spec.kv_heads, self.n_neurons)
        k_valid = k_raw[:, max(1, skip) :].reshape(-1, self.spec.kv_heads, self.n_neurons)
        km = k_valid.mean(dim=0)
        kv = k_valid.var(dim=0, unbiased=False).clamp_min(1e-6)
        self.pin_mean_k.copy_(km)
        self.pin_var_k.copy_(kv)

        # Keep exact scale when pinning divides by sqrt(kv): rescale dec_k by sqrt(kv) so at b_k=0
        # ReLU((u-m)/s) - ReLU((-u+m)/s) times (s * D_k) == u - m!
        k_std = torch.sqrt(kv + self.pin_eps)
        for g in range(self.spec.kv_heads):
            self.dec_k[g].mul_(k_std[g, :, None])

        k_std_act = (k_valid - km) * torch.rsqrt(kv + self.pin_eps)

        wq_cat = torch.cat([w.float() for w in self.wq], dim=0)
        q_raw = F.linear(x, wq_cat).view(B, T, self.spec.q_heads, self.n_neurons) + self.bq
        q_valid = q_raw[:, max(1, skip) :].reshape(-1, self.spec.q_heads, self.n_neurons)

        if init_quantile_bias and 0.0 < rate_cap < 0.5:
            q_prob = 1.0 - rate_cap
            # pre_k = k_std_act - bk > 0 iff k_std_act > bk
            bk_q = torch.quantile(k_std_act, q_prob, dim=0)
            self.bk.copy_(bk_q)
            # pre_q = q_raw_no_bias + bq > 0 iff q_raw_no_bias > -bq
            q_no_bias = (F.linear(x, wq_cat).view(B, T, self.spec.q_heads, self.n_neurons))[:, max(1, skip) :]
            q_no_bias = q_no_bias.reshape(-1, self.spec.q_heads, self.n_neurons)
            bq_q = -torch.quantile(q_no_bias, q_prob, dim=0)
            self.bq.copy_(bq_q)
        else:
            self.bk.zero_()

        q_rate = ((F.linear(x, wq_cat).view(B, T, self.spec.q_heads, self.n_neurons) + self.bq)[:, skip:] > 0).float().mean().item()
        k_rate = ((k_std_act - self.bk) > 0).float().mean().item()
        return {"init_q_rate": q_rate, "init_k_rate": k_rate}

    def cast_working_weights(self, dtype: torch.dtype) -> None:
        for p in self.matrices():
            p.data = p.data.to(dtype)

    def _apply_frozen_norm(self, t: Tensor, gain: Tensor | None, eps: float, full_proj: bool) -> Tensor:
        if gain is None:
            return t
        xf = t.float()
        if full_proj and t.shape[-2] > 1:
            flat = xf.flatten(-2)
            y = flat * torch.rsqrt(flat.pow(2).mean(-1, keepdim=True) + eps)
            return y.view_as(t) * gain
        return xf * torch.rsqrt(xf.pow(2).mean(-1, keepdim=True) + eps) * gain

    def _pin_k(self, k_raw: Tensor) -> Tensor:
        """Standardize k_raw [B, T, KV, M] in FP32, skipping pos 0 for batch stats per Appendix §4.1."""
        rf = k_raw.float()
        if self.training:
            # Skip position 0 (BOS/doc-start outlier) when estimating batch mean/var
            valid = rf[:, 1:] if rf.shape[1] > 1 else rf
            flat = valid.reshape(-1, rf.shape[-2], rf.shape[-1])
            bm = flat.mean(dim=0)
            bv = flat.var(dim=0, unbiased=False)
            with torch.no_grad():
                self.pin_mean_k.mul_(1.0 - PIN_MOMENTUM).add_(bm, alpha=PIN_MOMENTUM)
                self.pin_var_k.mul_(1.0 - PIN_MOMENTUM).add_(bv, alpha=PIN_MOMENTUM)
            return (rf - bm) * torch.rsqrt(bv + self.pin_eps) - self.bk.float()
        return (rf - self.pin_mean_k) * torch.rsqrt(self.pin_var_k + self.pin_eps) - self.bk.float()

    def stacked_weights(self) -> tuple[Tensor, Tensor, Tensor, Tensor]:
        wq_cat = torch.cat(list(self.wq), dim=0)
        wk_cat = torch.cat(list(self.wk), dim=0)
        dq = torch.stack(list(self.dec_q), dim=0)
        dk = torch.stack(list(self.dec_k), dim=0)
        return wq_cat, wk_cat, dq, dk

    def qk_parts(
        self,
        x: Tensor,
        cos: Tensor | None = None,
        sin: Tensor | None = None,
    ) -> tuple[Tensor, Tensor, Tensor, Tensor, Tensor, Tensor, Tensor, Tensor]:
        """Compute (q_out, k_out, z_q, z_k, pre_q, pre_k, inv_rms_q, inv_rms_k) in FP32.

        - q_out: [B, H, T, HD] (post-norm, post-optional-RoPE)
        - k_out: [B, KV, T, HD] (post-norm, post-optional-RoPE)
        - z_q:   [B, T, H, M] ReLU query neuron activations
        - z_k:   [B, T, KV, M] ReLU key neuron activations
        - pre_q, pre_k: [B, T, H/KV, M] pre-ReLU activations
        - inv_rms_q, inv_rms_k: [B, T, H/KV, 1] frozen RMSNorm inverse-RMS denominators
        """
        sp = self.spec
        B, T, _ = x.shape
        xm = x.to(self.wq[0].dtype)
        wq_cat, wk_cat, dq, dk = self.stacked_weights()

        pre_q = F.linear(xm, wq_cat).view(B, T, sp.q_heads, self.n_neurons).float() + self.bq.float()
        if self.frozen:
            assert self.k_bias_frozen is not None
            pre_k = (
                F.linear(xm, wk_cat).view(B, T, sp.kv_heads, self.n_neurons).float()
                + self.k_bias_frozen.float()
            )
            z_q = F.relu(pre_q)
            z_k = F.relu(pre_k)
            q_dec = torch.einsum("bthm,hmd->bthd", z_q, dq.float())
            k_dec = torch.einsum("btgm,gmd->btgd", z_k, dk.float())
        else:
            k_raw = F.linear(xm, wk_cat).view(B, T, sp.kv_heads, self.n_neurons)
            pre_k = self._pin_k(k_raw)
            z_q = F.relu(pre_q)
            z_k = F.relu(pre_k)
            q_dec = torch.einsum("bthm,hmd->bthd", z_q, dq.float()) * self.q_gain.float()
            k_dec = torch.einsum("btgm,gmd->btgd", z_k, dk.float()) * self.k_gain.float()

        if sp.has_q_norm and self.teacher_q_gain is not None:
            inv_rms_q = torch.rsqrt(q_dec.pow(2).mean(dim=-1, keepdim=True) + sp.q_norm_eps)
            q_normed = q_dec * inv_rms_q * self.teacher_q_gain
        else:
            inv_rms_q = torch.ones(B, T, sp.q_heads, 1, device=x.device, dtype=torch.float32)
            q_normed = q_dec

        if sp.has_k_norm and self.teacher_k_gain is not None:
            inv_rms_k = torch.rsqrt(k_dec.pow(2).mean(dim=-1, keepdim=True) + sp.k_norm_eps)
            k_normed = k_dec * inv_rms_k * self.teacher_k_gain
        else:
            inv_rms_k = torch.ones(B, T, sp.kv_heads, 1, device=x.device, dtype=torch.float32)
            k_normed = k_dec

        q_out = q_normed.transpose(1, 2)
        k_out = k_normed.transpose(1, 2)
        if self.keep_rope and cos is not None and sin is not None:
            q_out = apply_rope(q_out, cos, sin)
            k_out = apply_rope(k_out, cos, sin)
        return q_out, k_out, z_q, z_k, pre_q, pre_k, inv_rms_q, inv_rms_k

    def qk(
        self,
        x: Tensor,
        cos: Tensor | None = None,
        sin: Tensor | None = None,
        *,
        return_z: bool = False,
    ):
        q, k, _zq, _zk, _pq, pre_k, _iq, _ik = self.qk_parts(x, cos, sin)
        return (q, k, pre_k) if return_z else (q, k)

    @torch.no_grad()
    def freeze(self) -> GoodfireQKLayer:
        """Exact algebraic folding of K-pinning and q_gain/k_gain (Appendix §2.3 eq. 3)."""
        tw = {"q_gain": self.teacher_q_gain, "k_gain": self.teacher_k_gain}
        out = GoodfireQKLayer(
            self.spec,
            tw,
            expansion=self.expansion,
            keep_rope=self.keep_rope,
            pin_eps=self.pin_eps,
        ).to(self.bq.device)
        out.bq.copy_(self.bq.float())
        out.bk.copy_(self.bk.float())
        out.q_gain.fill_(1.0)
        out.k_gain.fill_(1.0)
        out.pin_mean_k.copy_(self.pin_mean_k)
        out.pin_var_k.copy_(self.pin_var_k)

        if self.frozen:
            for dst, src in zip(out.wq, self.wq):
                dst.copy_(src.float())
            for dst, src in zip(out.wk, self.wk):
                dst.copy_(src.float())
            for dst, src in zip(out.dec_q, self.dec_q):
                dst.copy_(src.float())
            for dst, src in zip(out.dec_k, self.dec_k):
                dst.copy_(src.float())
            assert self.k_bias_frozen is not None
            out.k_bias_frozen = self.k_bias_frozen.float().clone()
        else:
            for h in range(self.spec.q_heads):
                out.wq[h].copy_(self.wq[h].float())
                out.dec_q[h].copy_(self.dec_q[h].float() * self.q_gain[h].float()[None, :])

            inv_std_k = torch.rsqrt(self.pin_var_k + self.pin_eps)  # [KV, M]
            for g in range(self.spec.kv_heads):
                out.wk[g].copy_(self.wk[g].float() * inv_std_k[g, :, None])
                out.dec_k[g].copy_(self.dec_k[g].float() * self.k_gain[g].float()[None, :])
            out.k_bias_frozen = -self.pin_mean_k * inv_std_k - self.bk.float()

        out.frozen = True
        out.eval()
        return out

    def export_state(self) -> dict[str, Tensor | float | int | bool | None]:
        f = self.freeze()
        assert f.k_bias_frozen is not None
        return {
            "kind": "goodfire_qk",
            "expansion": self.expansion,
            "keep_rope": self.keep_rope,
            "pin_eps": self.pin_eps,
            "wq": torch.stack([p.detach().float().cpu() for p in self.wq], dim=0),
            "wk": torch.stack([p.detach().float().cpu() for p in self.wk], dim=0),
            "dec_q": torch.stack([p.detach().float().cpu() for p in self.dec_q], dim=0),
            "dec_k": torch.stack([p.detach().float().cpu() for p in self.dec_k], dim=0),
            "bq": self.bq.detach().float().cpu(),
            "bk": self.bk.detach().float().cpu(),
            "q_gain": self.q_gain.detach().float().cpu(),
            "k_gain": self.k_gain.detach().float().cpu(),
            "pin_mean_k": self.pin_mean_k.detach().float().cpu(),
            "pin_var_k": self.pin_var_k.detach().float().cpu(),
            "wq_frozen": torch.stack([p.detach().float().cpu() for p in f.wq], dim=0),
            "wk_frozen": torch.stack([p.detach().float().cpu() for p in f.wk], dim=0),
            "dec_q_frozen": torch.stack([p.detach().float().cpu() for p in f.dec_q], dim=0),
            "dec_k_frozen": torch.stack([p.detach().float().cpu() for p in f.dec_k], dim=0),
            "k_bias_frozen": f.k_bias_frozen.detach().float().cpu(),
            "teacher_q_gain": None if self.teacher_q_gain is None else self.teacher_q_gain.detach().float().cpu(),
            "teacher_k_gain": None if self.teacher_k_gain is None else self.teacher_k_gain.detach().float().cpu(),
        }

    @classmethod
    def from_checkpoint_state(cls, spec: AttnSpec, state: dict, *, frozen: bool = True) -> GoodfireQKLayer:
        tw = {"q_gain": state.get("teacher_q_gain"), "k_gain": state.get("teacher_k_gain")}
        layer = cls(
            spec,
            tw,
            expansion=int(state.get("expansion", 2)),
            keep_rope=bool(state.get("keep_rope", True)),
            pin_eps=float(state.get("pin_eps", PIN_EPS)),
        )
        with torch.no_grad():
            layer.bq.copy_(state["bq"].float())
            layer.bk.copy_(state["bk"].float())
            layer.pin_mean_k.copy_(state["pin_mean_k"].float())
            layer.pin_var_k.copy_(state["pin_var_k"].float())
            if frozen:
                for h, p in enumerate(layer.wq):
                    p.copy_(state["wq_frozen"][h].float())
                for g, p in enumerate(layer.wk):
                    p.copy_(state["wk_frozen"][g].float())
                for h, p in enumerate(layer.dec_q):
                    p.copy_(state["dec_q_frozen"][h].float())
                for g, p in enumerate(layer.dec_k):
                    p.copy_(state["dec_k_frozen"][g].float())
                layer.q_gain.fill_(1.0)
                layer.k_gain.fill_(1.0)
                layer.k_bias_frozen = state["k_bias_frozen"].float().clone()
                layer.frozen = True
            else:
                for h, p in enumerate(layer.wq):
                    p.copy_(state["wq"][h].float())
                for g, p in enumerate(layer.wk):
                    p.copy_(state["wk"][g].float())
                for h, p in enumerate(layer.dec_q):
                    p.copy_(state["dec_q"][h].float())
                for g, p in enumerate(layer.dec_k):
                    p.copy_(state["dec_k"][g].float())
                layer.q_gain.copy_(state["q_gain"].float())
                layer.k_gain.copy_(state["k_gain"].float())
                layer.frozen = False
        return layer
