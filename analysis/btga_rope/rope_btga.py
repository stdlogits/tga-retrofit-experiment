"""RoPE-preserving Bilinear TGA (bTGA) layers: Design 1 (full B_h + C_g) and Design 2 (rotary/free block-split)."""

from __future__ import annotations

import copy
import math
from contextlib import contextmanager

import torch
import torch.nn.functional as F
from torch import Tensor, nn

from tga_retrofit.adapter import AttnSpec, ModelAdapter, TeacherAttention, apply_rope
from tga_retrofit.tga import PIN_EPS, PIN_MOMENTUM, Q_GAIN_MIN, rms_normalize


def _calibrate_alpha(lt: Tensor, ls: Tensor) -> float:
    lt_c = lt - lt.mean(dim=-1, keepdim=True)
    ls_c = ls - ls.mean(dim=-1, keepdim=True)
    std_ratio = (lt_c.std() / ls_c.std().clamp_min(1e-6)).item()
    cov_scale = ((lt_c * ls_c).mean() / ls_c.pow(2).mean().clamp_min(1e-6)).item()
    return max(0.35 * std_ratio, min(1.5 * std_ratio, cov_scale if cov_scale > 0 else std_ratio))


class _RoPEBTGABase(nn.Module):
    """Shared pinning, freezing, and casting helpers for RoPE bTGA layers."""

    def __init__(self, spec: AttnSpec, *, pin_eps: float = PIN_EPS, norm_eps: float | None = None):
        super().__init__()
        self.spec = spec
        self.pin_eps = float(pin_eps)
        self.norm_eps = float(norm_eps if norm_eps is not None else spec.q_norm_eps)
        self.frozen = False

        hq, hkv, hd, d = spec.q_heads, spec.kv_heads, spec.head_dim, spec.d_model
        self.q_proj = nn.Parameter(torch.empty(hq * hd, d, dtype=torch.float32))
        self.k_proj = nn.Parameter(torch.empty(hkv * hd, d, dtype=torch.float32))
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

    def _pin_stats(self, raw: Tensor, mean: Tensor, var: Tensor) -> Tensor:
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

    def _neurons(self, x: Tensor) -> tuple[Tensor, Tensor, Tensor, Tensor]:
        """Compute gated query neurons ``u`` ``[B,T,H,HD]``, key neurons ``v`` ``[B,T,KV,HD]``, and pre-acts ``(z_q, z_k)``."""
        sp = self.spec
        B, T, _ = x.shape
        xm = x.to(self.q_proj.dtype)
        if self.frozen:
            z_q = F.linear(xm, self.q_proj, self.q_bias_frozen).view(B, T, sp.q_heads, sp.head_dim).float()
            z_k = F.linear(xm, self.k_proj, self.k_bias_frozen).view(B, T, sp.kv_heads, sp.head_dim).float()
        else:
            q_raw = F.linear(xm, self.q_proj, self.q_bias).view(B, T, sp.q_heads, sp.head_dim)
            z_q = self._pin_stats(q_raw, self.q_pin_mean, self.q_pin_var)
            k_raw = F.linear(xm, self.k_proj).view(B, T, sp.kv_heads, sp.head_dim)
            z_k = self._pin_stats(k_raw, self.pin_mean, self.pin_var)
        u = rms_normalize(F.silu(z_q), self.norm_eps) * self.q_gain.clamp_min(Q_GAIN_MIN)
        v = rms_normalize(F.silu(z_k), self.norm_eps)
        return u, v, z_q, z_k

    @torch.no_grad()
    def freeze(self):
        """Fold both Q and K pinning stats into linear weights and biases."""
        out = copy.deepcopy(self)
        if out.frozen:
            return out
        sp = out.spec
        dev = out.k_proj.device
        dtype = out.k_proj.dtype

        inv_std_k = torch.rsqrt(out.pin_var.cpu().double() + out.pin_eps)
        wk = out.k_proj.detach().cpu().double().view(sp.kv_heads, sp.head_dim, sp.d_model)
        wk_folded = (wk * inv_std_k[:, :, None]).reshape(sp.kv_heads * sp.head_dim, sp.d_model)
        bk_folded = (-out.pin_mean.cpu().double() * inv_std_k).reshape(sp.kv_heads * sp.head_dim)
        out.k_proj.data = wk_folded.to(device=dev, dtype=dtype)
        out.k_bias_frozen = bk_folded.to(device=dev, dtype=dtype)

        inv_std_q = torch.rsqrt(out.q_pin_var.cpu().double() + out.pin_eps)
        wq = out.q_proj.detach().cpu().double().view(sp.q_heads, sp.head_dim, sp.d_model)
        wq_folded = (wq * inv_std_q[:, :, None]).reshape(sp.q_heads * sp.head_dim, sp.d_model)
        bq_orig = (
            torch.zeros(sp.q_heads, sp.head_dim, dtype=torch.float64)
            if out.q_bias is None
            else out.q_bias.detach().cpu().double().view(sp.q_heads, sp.head_dim)
        )
        bq_folded = ((bq_orig - out.q_pin_mean.cpu().double()) * inv_std_q).reshape(sp.q_heads * sp.head_dim)
        out.q_proj.data = wq_folded.to(device=dev, dtype=dtype)
        out.q_bias_frozen = bq_folded.to(device=dev, dtype=dtype)
        out.q_gain.data = out.q_gain.data.clamp_min(Q_GAIN_MIN)
        out.frozen = True
        return out


class RoPEFullBTGALayer(_RoPEBTGABase):
    """Design 1: Full-head Q/K ICA + per-head Hyperball B_h & C_g + q_sink & k_sink + RoPE."""

    variant = "rope_full"

    def __init__(self, spec: AttnSpec, *, pin_eps: float = PIN_EPS, norm_eps: float | None = None):
        super().__init__(spec, pin_eps=pin_eps, norm_eps=norm_eps)
        hq, hkv, hd = spec.q_heads, spec.kv_heads, spec.head_dim
        self.q_bilinear = nn.ParameterList([nn.Parameter(torch.eye(hd, dtype=torch.float32)) for _ in range(hq)])
        self.k_bilinear = nn.ParameterList([nn.Parameter(torch.eye(hd, dtype=torch.float32)) for _ in range(hkv)])
        self.k_sink = nn.Parameter(torch.zeros(hkv, hd, dtype=torch.float32))

    def matrices(self) -> list[nn.Parameter]:
        return [self.q_proj, self.k_proj, *self.q_bilinear, *self.k_bilinear]

    def unconstrained_params(self) -> list[nn.Parameter]:
        out: list[nn.Parameter] = [self.q_sink, self.k_sink]
        if self.q_bias is not None:
            out.append(self.q_bias)
        return out

    def cast_working_weights(self, dtype: torch.dtype) -> None:
        self.q_proj.data = self.q_proj.data.to(dtype)
        self.k_proj.data = self.k_proj.data.to(dtype)
        if self.q_bias is not None:
            self.q_bias.data = self.q_bias.data.to(dtype)
        if self.q_bias_frozen is not None:
            self.q_bias_frozen = self.q_bias_frozen.to(dtype)
        if self.k_bias_frozen is not None:
            self.k_bias_frozen = self.k_bias_frozen.to(dtype)
        for bh in self.q_bilinear:
            bh.data = bh.data.to(dtype)
        for cg in self.k_bilinear:
            cg.data = cg.data.to(dtype)

    @classmethod
    def from_teacher_and_basis(
        cls,
        spec: AttnSpec,
        teacher_w: dict[str, Tensor | None],
        q_bases_per_h: list[dict[str, Tensor | int]],
        k_bases_per_kv: list[dict[str, Tensor | int]],
    ) -> RoPEFullBTGALayer:
        layer = cls(spec)
        hq, hkv, hd, d = spec.q_heads, spec.kv_heads, spec.head_dim, spec.d_model
        Wq0 = teacher_w["Wq"].double().view(hq, hd, d)
        Wk0 = teacher_w["Wk"].double().view(hkv, hd, d)
        q_gain_t = teacher_w["q_gain"]
        k_gain_t = teacher_w["k_gain"]
        bq0 = None if teacher_w["bq"] is None else teacher_w["bq"].double().view(hq, hd)
        target_radius = math.sqrt(hd)

        Wk_list, C_list, ksink_list = [], [], []
        for g in range(hkv):
            pk = k_bases_per_kv[g]
            Wk_ica, Wk_inv = pk["W"].double(), pk["Winv"].double()
            mu_k, tau_k, s_k = pk["mu"].double(), pk["tau"].double(), pk["s"].double()
            gk = torch.ones(hd, dtype=torch.float64) if k_gain_t is None else k_gain_t[g].double()
            Wk_list.append(((s_k / tau_k)[:, None] * Wk_ica) @ (gk[:, None] * Wk0[g]))
            # z_k @ C_raw = k_T - mu_k  =>  C_raw = diag(s_k * tau_k) @ W_K^{-T}
            C_raw = (s_k * tau_k)[:, None] * Wk_inv.T
            sc_k = target_radius / C_raw.norm().clamp_min(1e-12)
            C_list.append(C_raw * sc_k)
            ksink_list.append(mu_k * sc_k)

        Wq_list, bq_list, B_list, qsink_list = [], ([] if bq0 is not None else None), [], []
        for h in range(hq):
            pq = q_bases_per_h[h]
            Wq_ica, Wq_inv = pq["W"].double(), pq["Winv"].double()
            mu_q, tau_q, s_q = pq["mu"].double(), pq["tau"].double(), pq["s"].double()
            gq = torch.ones(hd, dtype=torch.float64) if q_gain_t is None else q_gain_t[h].double()
            M_q = (s_q / tau_q)[:, None] * Wq_ica
            Wq_list.append(M_q @ (gq[:, None] * Wq0[h]))
            if bq_list is not None:
                bq_list.append(M_q @ (gq * bq0[h]))
            B_raw = (s_q * tau_q)[:, None] * Wq_inv.T
            sc_q = target_radius / B_raw.norm().clamp_min(1e-12)
            B_list.append(B_raw * sc_q)
            qsink_list.append(mu_q * sc_q)

        with torch.no_grad():
            layer.q_proj.copy_(torch.stack(Wq_list, 0).reshape(hq * hd, d).float())
            layer.k_proj.copy_(torch.stack(Wk_list, 0).reshape(hkv * hd, d).float())
            if layer.q_bias is not None and bq_list is not None:
                layer.q_bias.copy_(torch.stack(bq_list, 0).reshape(hq * hd).float())
            for h, bh in enumerate(layer.q_bilinear):
                bh.copy_(B_list[h].float())
            for g, cg in enumerate(layer.k_bilinear):
                cg.copy_(C_list[g].float())
            layer.q_sink.copy_(torch.stack(qsink_list, 0).float())
            layer.k_sink.copy_(torch.stack(ksink_list, 0).float())
        return layer

    def qk_parts(self, x: Tensor, cos: Tensor | None, sin: Tensor | None) -> tuple[Tensor, Tensor, Tensor, Tensor, Tensor, Tensor]:
        """Return ``(u [B,H,T,HD], v [B,KV,T,HD], q_rot [B,H,T,HD], k_rot [B,KV,T,HD], z_q, z_k)``."""
        u, v, z_q, z_k = self._neurons(x)
        B_mat = torch.stack([b.float() for b in self.q_bilinear], dim=0)
        C_mat = torch.stack([c.float() for c in self.k_bilinear], dim=0)
        q_pre = (torch.einsum("bthd,hde->bthe", u, B_mat) + self.q_sink).transpose(1, 2).contiguous()
        k_pre = (torch.einsum("btgd,gde->btge", v, C_mat) + self.k_sink).transpose(1, 2).contiguous()
        q_rot = apply_rope(q_pre, cos, sin)
        k_rot = apply_rope(k_pre, cos, sin)
        return u.transpose(1, 2), v.transpose(1, 2), q_rot, k_rot, z_q, z_k

    def qk(self, x: Tensor, cos: Tensor | None, sin: Tensor | None, *, return_z: bool = False):
        _, _, q, k, _, z_k = self.qk_parts(x, cos, sin)
        return (q, k, z_k) if return_z else (q, k)

    @torch.no_grad()
    def calibrate_init(
        self, teacher: TeacherAttention, x_calib: Tensor, cos: Tensor | None, sin: Tensor | None, mask: Tensor, skip: int
    ) -> dict[str, float]:
        sp = self.spec
        B, T, _ = x_calib.shape
        device = self.q_proj.device
        x = x_calib.to(device=device, dtype=self.k_proj.dtype)

        k_raw = F.linear(x, self.k_proj).view(B, T, sp.kv_heads, sp.head_dim).float()
        self.pin_mean.copy_(k_raw[:, skip:].reshape(-1, sp.kv_heads, sp.head_dim).mean(dim=0))
        self.pin_var.copy_(k_raw[:, skip:].reshape(-1, sp.kv_heads, sp.head_dim).var(dim=0, unbiased=False).clamp_min(1e-6))

        q_raw = F.linear(x, self.q_proj, self.q_bias).view(B, T, sp.q_heads, sp.head_dim).float()
        self.q_pin_mean.copy_(q_raw[:, skip:].reshape(-1, sp.q_heads, sp.head_dim).mean(dim=0))
        self.q_pin_var.copy_(q_raw[:, skip:].reshape(-1, sp.q_heads, sp.head_dim).var(dim=0, unbiased=False).clamp_min(1e-6))

        was_training = self.training
        self.eval()
        self.q_gain.fill_(1.0)
        q_s, k_s = self.qk(x, cos, sin)
        self.train(was_training)
        k_rep = k_s.repeat_interleave(sp.gqa_groups, dim=1) if sp.gqa_groups > 1 else k_s

        qh_t, kh_t = teacher.qk(x_calib.to(device))
        qt_t = apply_rope(qh_t.transpose(1, 2), cos, sin)
        kt_t = apply_rope(kh_t.transpose(1, 2), cos, sin)
        if sp.gqa_groups > 1:
            kt_t = kt_t.repeat_interleave(sp.gqa_groups, dim=1)
        lg_t = torch.matmul(qt_t, kt_t.transpose(-1, -2)) * sp.scaling
        lg_s = torch.matmul(q_s, k_rep.transpose(-1, -2)) * sp.scaling

        valid_mask = mask.clone()
        valid_mask[:skip, :] = False
        scales = []
        for h in range(sp.q_heads):
            alpha = _calibrate_alpha(lg_t[:, h][:, valid_mask], lg_s[:, h][:, valid_mask])
            self.q_gain[h].fill_(alpha)
            self.q_sink[h].mul_(alpha)
            scales.append(alpha)
        return {"mean_q_gain": sum(scales) / len(scales), "min_q_gain": min(scales), "max_q_gain": max(scales)}


class RoPESplitBTGALayer(_RoPEBTGABase):
    """Design 2: Block-split rotary (0..rot) & free (rot..HD) Q/K ICA + B_rot/C_rot + B_free (no C_free) + RoPE."""

    variant = "rope_split"

    def __init__(self, spec: AttnSpec, *, pin_eps: float = PIN_EPS, norm_eps: float | None = None):
        super().__init__(spec, pin_eps=pin_eps, norm_eps=norm_eps)
        hq, hkv, hd, rot = spec.q_heads, spec.kv_heads, spec.head_dim, spec.rotary_dim
        assert 0 < rot < hd, f"RoPESplitBTGALayer requires partial RoPE (0 < rot < hd), got rot={rot}, hd={hd}"
        free = hd - rot
        self.rot = rot
        self.free = free
        self.q_bilinear_rot = nn.ParameterList([nn.Parameter(torch.eye(rot, dtype=torch.float32)) for _ in range(hq)])
        self.k_bilinear_rot = nn.ParameterList([nn.Parameter(torch.eye(rot, dtype=torch.float32)) for _ in range(hkv)])
        self.q_bilinear_free = nn.ParameterList([nn.Parameter(torch.eye(free, dtype=torch.float32)) for _ in range(hq)])
        self.k_sink_rot = nn.Parameter(torch.zeros(hkv, rot, dtype=torch.float32))

    def matrices(self) -> list[nn.Parameter]:
        return [self.q_proj, self.k_proj, *self.q_bilinear_rot, *self.k_bilinear_rot, *self.q_bilinear_free]

    def unconstrained_params(self) -> list[nn.Parameter]:
        out: list[nn.Parameter] = [self.q_sink, self.k_sink_rot]
        if self.q_bias is not None:
            out.append(self.q_bias)
        return out

    def cast_working_weights(self, dtype: torch.dtype) -> None:
        self.q_proj.data = self.q_proj.data.to(dtype)
        self.k_proj.data = self.k_proj.data.to(dtype)
        if self.q_bias is not None:
            self.q_bias.data = self.q_bias.data.to(dtype)
        if self.q_bias_frozen is not None:
            self.q_bias_frozen = self.q_bias_frozen.to(dtype)
        if self.k_bias_frozen is not None:
            self.k_bias_frozen = self.k_bias_frozen.to(dtype)
        for p in (*self.q_bilinear_rot, *self.k_bilinear_rot, *self.q_bilinear_free):
            p.data = p.data.to(dtype)

    @classmethod
    def from_teacher_and_split_basis(
        cls,
        spec: AttnSpec,
        teacher_w: dict[str, Tensor | None],
        q_rot_per_h: list[dict],
        q_free_per_h: list[dict],
        k_rot_per_kv: list[dict],
        k_free_per_kv: list[dict],
    ) -> RoPESplitBTGALayer:
        layer = cls(spec)
        hq, hkv, hd, d, rot = spec.q_heads, spec.kv_heads, spec.head_dim, spec.d_model, spec.rotary_dim
        free = hd - rot
        G = spec.gqa_groups
        Wq0 = teacher_w["Wq"].double().view(hq, hd, d)
        Wk0 = teacher_w["Wk"].double().view(hkv, hd, d)
        q_gain_t = teacher_w["q_gain"]
        k_gain_t = teacher_w["k_gain"]
        bq0 = None if teacher_w["bq"] is None else teacher_w["bq"].double().view(hq, hd)

        rad_rot = math.sqrt(rot)
        rad_free = math.sqrt(free)

        Wk_list, C_rot_list, ksink_rot_list = [], [], []
        Wq_list: list[Tensor | None] = [None] * hq
        bq_list: list[Tensor | None] | None = [None] * hq if bq0 is not None else None
        B_rot_list: list[Tensor | None] = [None] * hq
        B_free_list: list[Tensor | None] = [None] * hq
        qsink_list: list[Tensor | None] = [None] * hq

        for g in range(hkv):
            pkr, pkf = k_rot_per_kv[g], k_free_per_kv[g]
            gk = torch.ones(hd, dtype=torch.float64) if k_gain_t is None else k_gain_t[g].double()

            # Key proj rows: [rot_ica | free_ica]
            Wk_rot = ((pkr["s"].double() / pkr["tau"].double())[:, None] * pkr["W"].double()) @ (
                gk[:rot, None] * Wk0[g, :rot]
            )
            Wk_free = ((pkf["s"].double() / pkf["tau"].double())[:, None] * pkf["W"].double()) @ (
                gk[rot:, None] * Wk0[g, rot:]
            )
            Wk_list.append(torch.cat([Wk_rot, Wk_free], dim=0))

            # Rotary C_g and k_sink_rot
            C_raw = (pkr["s"].double() * pkr["tau"].double())[:, None] * pkr["Winv"].double().T
            sc_kr = rad_rot / C_raw.norm().clamp_min(1e-12)
            C_rot_list.append(C_raw * sc_kr)
            ksink_rot_list.append(pkr["mu"].double() * sc_kr)

            # Free key reconstruction R_k_free (absorbed into B_free, no C_free!)
            R_kf = pkf["Winv"].double() * (pkf["s"].double() * pkf["tau"].double())[None, :]

            for h in range(g * G, (g + 1) * G):
                pqr, pqf = q_rot_per_h[h], q_free_per_h[h]
                gq = torch.ones(hd, dtype=torch.float64) if q_gain_t is None else q_gain_t[h].double()

                M_qr = (pqr["s"].double() / pqr["tau"].double())[:, None] * pqr["W"].double()
                M_qf = (pqf["s"].double() / pqf["tau"].double())[:, None] * pqf["W"].double()
                Wq_list[h] = torch.cat([M_qr @ (gq[:rot, None] * Wq0[h, :rot]), M_qf @ (gq[rot:, None] * Wq0[h, rot:])], dim=0)
                if bq_list is not None:
                    bq_list[h] = torch.cat([M_qr @ (gq[:rot] * bq0[h, :rot]), M_qf @ (gq[rot:] * bq0[h, rot:])], dim=0)

                # Rotary B_rot and q_sink_rot
                Br_raw = (pqr["s"].double() * pqr["tau"].double())[:, None] * pqr["Winv"].double().T
                sc_qr = rad_rot / Br_raw.norm().clamp_min(1e-12)
                B_rot_list[h] = Br_raw * sc_qr
                qsink_r = pqr["mu"].double() * sc_qr

                # Free B_free and q_sink_free
                Bf_raw = ((pqf["s"].double() * pqf["tau"].double())[:, None] * pqf["Winv"].double().T) @ R_kf
                sc_qf = rad_free / Bf_raw.norm().clamp_min(1e-12)
                B_free_list[h] = Bf_raw * sc_qf
                qsink_f = (pqf["mu"].double() @ R_kf) * sc_qf
                qsink_list[h] = torch.cat([qsink_r, qsink_f], dim=0)

        with torch.no_grad():
            layer.q_proj.copy_(torch.stack(Wq_list, 0).reshape(hq * hd, d).float())
            layer.k_proj.copy_(torch.stack(Wk_list, 0).reshape(hkv * hd, d).float())
            if layer.q_bias is not None and bq_list is not None:
                layer.q_bias.copy_(torch.stack(bq_list, 0).reshape(hq * hd).float())
            for h in range(hq):
                layer.q_bilinear_rot[h].copy_(B_rot_list[h].float())
                layer.q_bilinear_free[h].copy_(B_free_list[h].float())
            for g in range(hkv):
                layer.k_bilinear_rot[g].copy_(C_rot_list[g].float())
            layer.q_sink.copy_(torch.stack(qsink_list, 0).float())
            layer.k_sink_rot.copy_(torch.stack(ksink_rot_list, 0).float())
        return layer

    def qk_parts(self, x: Tensor, cos: Tensor | None, sin: Tensor | None) -> tuple[Tensor, Tensor, Tensor, Tensor, Tensor, Tensor]:
        u, v, z_q, z_k = self._neurons(x)
        rot = self.rot
        Br = torch.stack([b.float() for b in self.q_bilinear_rot], dim=0)
        Cr = torch.stack([c.float() for c in self.k_bilinear_rot], dim=0)
        Bf = torch.stack([b.float() for b in self.q_bilinear_free], dim=0)

        q_rot_pre = torch.einsum("bthd,hde->bthe", u[..., :rot], Br) + self.q_sink[:, :rot]
        q_free = torch.einsum("bthd,hde->bthe", u[..., rot:], Bf) + self.q_sink[:, rot:]
        k_rot_pre = torch.einsum("btgd,gde->btge", v[..., :rot], Cr) + self.k_sink_rot
        k_free = v[..., rot:]

        q_pre = torch.cat([q_rot_pre, q_free], dim=-1).transpose(1, 2).contiguous()
        k_pre = torch.cat([k_rot_pre, k_free], dim=-1).transpose(1, 2).contiguous()
        q_out = apply_rope(q_pre, cos, sin)
        k_out = apply_rope(k_pre, cos, sin)
        return u.transpose(1, 2), v.transpose(1, 2), q_out, k_out, z_q, z_k

    def qk(self, x: Tensor, cos: Tensor | None, sin: Tensor | None, *, return_z: bool = False):
        _, _, q, k, _, z_k = self.qk_parts(x, cos, sin)
        return (q, k, z_k) if return_z else (q, k)

    @torch.no_grad()
    def calibrate_init(
        self, teacher: TeacherAttention, x_calib: Tensor, cos: Tensor | None, sin: Tensor | None, mask: Tensor, skip: int
    ) -> dict[str, float]:
        sp = self.spec
        rot = self.rot
        B, T, _ = x_calib.shape
        device = self.q_proj.device
        x = x_calib.to(device=device, dtype=self.k_proj.dtype)

        k_raw = F.linear(x, self.k_proj).view(B, T, sp.kv_heads, sp.head_dim).float()
        self.pin_mean.copy_(k_raw[:, skip:].reshape(-1, sp.kv_heads, sp.head_dim).mean(dim=0))
        self.pin_var.copy_(k_raw[:, skip:].reshape(-1, sp.kv_heads, sp.head_dim).var(dim=0, unbiased=False).clamp_min(1e-6))

        q_raw = F.linear(x, self.q_proj, self.q_bias).view(B, T, sp.q_heads, sp.head_dim).float()
        self.q_pin_mean.copy_(q_raw[:, skip:].reshape(-1, sp.q_heads, sp.head_dim).mean(dim=0))
        self.q_pin_var.copy_(q_raw[:, skip:].reshape(-1, sp.q_heads, sp.head_dim).var(dim=0, unbiased=False).clamp_min(1e-6))

        was_training = self.training
        self.eval()
        self.q_gain.fill_(1.0)
        q_s, k_s = self.qk(x, cos, sin)
        self.train(was_training)
        k_rep = k_s.repeat_interleave(sp.gqa_groups, dim=1) if sp.gqa_groups > 1 else k_s

        qh_t, kh_t = teacher.qk(x_calib.to(device))
        qt_t = apply_rope(qh_t.transpose(1, 2), cos, sin)
        kt_t = apply_rope(kh_t.transpose(1, 2), cos, sin)
        if sp.gqa_groups > 1:
            kt_t = kt_t.repeat_interleave(sp.gqa_groups, dim=1)

        lg_t_r = torch.matmul(qt_t[..., :rot], kt_t[..., :rot].transpose(-1, -2)) * sp.scaling
        lg_s_r = torch.matmul(q_s[..., :rot], k_rep[..., :rot].transpose(-1, -2)) * sp.scaling
        lg_t_f = torch.matmul(qt_t[..., rot:], kt_t[..., rot:].transpose(-1, -2)) * sp.scaling
        lg_s_f = torch.matmul(q_s[..., rot:], k_rep[..., rot:].transpose(-1, -2)) * sp.scaling

        valid_mask = mask.clone()
        valid_mask[:skip, :] = False
        sr_list, sf_list = [], []
        for h in range(sp.q_heads):
            ar = _calibrate_alpha(lg_t_r[:, h][:, valid_mask], lg_s_r[:, h][:, valid_mask])
            af = _calibrate_alpha(lg_t_f[:, h][:, valid_mask], lg_s_f[:, h][:, valid_mask])
            self.q_gain[h, :rot].fill_(ar)
            self.q_sink[h, :rot].mul_(ar)
            self.q_gain[h, rot:].fill_(af)
            self.q_sink[h, rot:].mul_(af)
            sr_list.append(ar)
            sf_list.append(af)
        return {
            "mean_q_gain_rot": sum(sr_list) / len(sr_list),
            "mean_q_gain_free": sum(sf_list) / len(sf_list),
            "min_q_gain": min(sr_list + sf_list),
            "max_q_gain": max(sr_list + sf_list),
        }


@contextmanager
def patch_rope_students(
    adapter: ModelAdapter,
    students: dict[int, _RoPEBTGABase],
    ropes: dict[int, tuple[Tensor | None, Tensor | None]],
):
    """Patch HF attention modules with RoPE bTGA students (preserving frozen V/gate/O)."""
    saved = {}
    try:
        for layer, student in students.items():
            mod = adapter.modules[layer]
            saved[layer] = mod.forward
            cos_l, sin_l = ropes[layer]

            def _make_forward(l=layer, st=student, c_def=cos_l, s_def=sin_l):
                def _forward(*args, **kwargs):
                    x = kwargs.get("hidden_states", args[0] if args else None)
                    pe = kwargs.get("position_embeddings", None)
                    if pe is not None:
                        c, s = pe[0], pe[1]
                    else:
                        T = x.shape[1]
                        c = None if c_def is None else c_def[:, :T].to(x.device)
                        s = None if s_def is None else s_def[:, :T].to(x.device)
                    q, k = st.qk(x, c, s)
                    y = adapter._student_attention_out(l, x, q, k)
                    return y, None

                return _forward

            mod.forward = _make_forward()
        yield
    finally:
        for layer, orig in saved.items():
            adapter.modules[layer].forward = orig
