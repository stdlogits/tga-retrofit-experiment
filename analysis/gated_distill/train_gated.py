"""Prototype gated-output local distillation for bTGA with frozen / rank-1 / full unfrozen output gate.

Tests whether switching local distillation from pure attention-pattern KL(A_T || A_S) to matching
the gated attention block output y_T = o_proj(sigmoid(gate_T) * (A_T @ V)) — and optionally
unfreezing the output gate (full W_gate or per-head rank-1 scalar shift) — allows the gate to
absorb position-0 attention sinks, lower e2e KL, and reduce sink domination in bTGA's QK routing.
"""

from __future__ import annotations

import argparse
import gc
import json
import time
from contextlib import contextmanager
from dataclasses import asdict
from pathlib import Path

import torch
import torch.nn.functional as F
from relp.rules import gate_proj
from sprout.optim import NAdam, NorMuonH, WSDSchedule, apply_schedule
from torch import Tensor, nn

from tga_retrofit.adapter import (
    AttnSpec,
    ModelAdapter,
    TeacherAttention,
    _out_proj,
    causal_mask,
    configure_cuda,
    default_device,
    default_dtype,
)
from tga_retrofit.cache import (
    DEFAULT_N_EVAL_E2E,
    DEFAULT_N_EVAL_LAYER,
    PinnedBatchPrefetcher,
    TeacherCache,
)
from tga_retrofit.distill import (
    _build_batch_schedule,
    _chunked_vocab_kl_dloss,
    _load_ica_bases,
    _load_q_ica_bases,
    _plan_vram_groups,
    kl_rows,
)
from tga_retrofit.paths import cache_dir, run_dir
from tga_retrofit.tga import Q_GAIN_MIN, TGALayer


class GateAdapter(nn.Module):
    """Output-gate module supporting 'frozen', 'rank1' (per-head uniform logit shift), and 'full' modes."""

    def __init__(self, spec: AttnSpec, w_gate: Tensor, b_gate: Tensor | None, mode: str):
        super().__init__()
        self.spec = spec
        self.mode = mode
        hq, hd, d = spec.q_heads, spec.head_dim, spec.d_model
        self.register_buffer("w_gate_init", w_gate.detach().float().clone())
        self.register_buffer("b_gate_init", None if b_gate is None else b_gate.detach().float().clone())

        if mode == "frozen":
            self.register_buffer("w_gate", w_gate.detach().float().clone())
            self.register_buffer("b_gate", None if b_gate is None else b_gate.detach().float().clone())
            self.u_head = None
            self.c_head = None
        elif mode == "rank1":
            self.register_buffer("w_gate", w_gate.detach().float().clone())
            self.register_buffer("b_gate", None if b_gate is None else b_gate.detach().float().clone())
            self.u_head = nn.Parameter(torch.zeros(hq, d, dtype=torch.float32))
            self.c_head = nn.Parameter(torch.zeros(hq, dtype=torch.float32))
        elif mode == "full":
            self.w_gate = nn.Parameter(w_gate.detach().float().clone())
            if b_gate is not None:
                self.b_gate = nn.Parameter(b_gate.detach().float().clone())
            else:
                self.b_gate = nn.Parameter(torch.zeros(hq * hd, dtype=torch.float32))
            self.u_head = None
            self.c_head = None
        else:
            raise ValueError(f"Unknown gate mode: {mode}")

    def forward(self, x: Tensor) -> Tensor:
        """Return gate probabilities sigmoid(logits) with shape [B, T, H*HD] in FP32."""
        B, T, _ = x.shape
        xf = x.float()
        if self.mode == "frozen":
            g = F.linear(xf, self.w_gate, self.b_gate)
        elif self.mode == "rank1":
            g = F.linear(xf, self.w_gate, self.b_gate).view(B, T, self.spec.q_heads, self.spec.head_dim)
            delta = F.linear(xf, self.u_head, self.c_head)  # [B, T, H]
            g = (g + delta.unsqueeze(-1)).reshape(B, T, -1)
        else:
            g = F.linear(xf, self.w_gate, self.b_gate)
        return torch.sigmoid(g)

    @torch.no_grad()
    def effective_weights(self) -> tuple[Tensor, Tensor | None]:
        """Return folded effective (W_gate [H*HD, d], b_gate [H*HD] or None) in FP32."""
        if self.mode == "frozen":
            return self.w_gate.float(), None if self.b_gate is None else self.b_gate.float()
        if self.mode == "rank1":
            hq, hd, d = self.spec.q_heads, self.spec.head_dim, self.spec.d_model
            w = self.w_gate.float().view(hq, hd, d) + self.u_head.float()[:, None, :]
            b0 = torch.zeros(hq, hd, device=w.device) if self.b_gate is None else self.b_gate.float().view(hq, hd)
            b = (b0 + self.c_head.float()[:, None]).reshape(hq * hd)
            return w.reshape(hq * hd, d), b
        return self.w_gate.float(), self.b_gate.float()

    @torch.no_grad()
    def ov_drift_metrics(self) -> dict[str, float]:
        w_eff, b_eff = self.effective_weights()
        w0 = self.w_gate_init.float()
        cos = F.cosine_similarity(w_eff, w0, dim=-1)
        rel_dw = ((w_eff - w0).norm() / w0.norm().clamp_min(1e-12)).item()
        b_rms = 0.0 if b_eff is None else b_eff.pow(2).mean().sqrt().item()
        return {
            "ov_row_cos_med": cos.median().item(),
            "ov_row_cos_p10": cos.quantile(0.10).item(),
            "ov_row_cos_min": cos.min().item(),
            "ov_rel_dW": rel_dw,
            "ov_bias_rms": b_rms,
        }


def extract_vo_gate_weights(model_id: str, att_layers: list[int], device: torch.device) -> dict[int, dict[str, Tensor | None]]:
    """Load LM briefly on CPU/GPU to extract frozen Wv, bv, W_gate, b_gate, Wo, bo per attention layer."""
    from transformers import AutoModelForCausalLM

    lm = AutoModelForCausalLM.from_pretrained(model_id, dtype=torch.bfloat16).eval().requires_grad_(False)
    adapter = ModelAdapter(model_id, lm, layers=att_layers)
    out: dict[int, dict[str, Tensor | None]] = {}
    for l in att_layers:
        mod = adapter.modules[l]
        sp = adapter.specs[l]
        hq, hd = sp.q_heads, sp.head_dim
        if sp.gate_in_q:
            wq_raw = mod.q_proj.weight.detach().float().cpu().view(hq, 2 * hd, -1)
            wg = wq_raw[:, hd:].reshape(hq * hd, -1).clone()
            bg = None
            if mod.q_proj.bias is not None:
                bg = mod.q_proj.bias.detach().float().cpu().view(hq, 2 * hd)[:, hd:].reshape(hq * hd).clone()
        elif sp.gated:
            gp = gate_proj(mod)
            wg = gp.weight.detach().float().cpu().clone()
            bg = None if gp.bias is None else gp.bias.detach().float().cpu().clone()
        else:
            raise ValueError(f"Layer {l} is not gated")
        vp = mod.v_proj
        wv = vp.weight.detach().float().cpu().clone()
        bv = None if vp.bias is None else vp.bias.detach().float().cpu().clone()
        op = _out_proj(mod)
        wo = op.weight.detach().float().cpu().clone()
        bo = None if op.bias is None else op.bias.detach().float().cpu().clone()
        out[l] = {"Wv": wv, "bv": bv, "Wg": wg, "bg": bg, "Wo": wo, "bo": bo}
    del adapter, lm
    gc.collect()
    return out


class FrozenVO(nn.Module):
    """Frozen V, teacher gate, and O projections for fast local gated-output distillation."""

    def __init__(self, spec: AttnSpec, weights: dict[str, Tensor | None], compute_dtype: torch.dtype):
        super().__init__()
        self.spec = spec
        self.register_buffer("Wv", weights["Wv"].to(compute_dtype))
        self.register_buffer("bv", None if weights["bv"] is None else weights["bv"].to(compute_dtype))
        self.register_buffer("Wg", weights["Wg"].to(compute_dtype))
        self.register_buffer("bg", None if weights["bg"] is None else weights["bg"].to(compute_dtype))
        self.register_buffer("Wo", weights["Wo"].to(compute_dtype))
        self.register_buffer("bo", None if weights["bo"] is None else weights["bo"].to(compute_dtype))

    @torch.no_grad()
    def v_and_teacher_gate(self, x: Tensor) -> tuple[Tensor, Tensor]:
        sp = self.spec
        B, T, _ = x.shape
        xm = x.to(self.Wv.dtype)
        v = F.linear(xm, self.Wv, self.bv).view(B, T, sp.kv_heads, sp.head_dim).transpose(1, 2)
        g_t = torch.sigmoid(F.linear(xm, self.Wg, self.bg).float())
        return v, g_t

    def project_out(self, head_out_bthd: Tensor, gate_prob: Tensor) -> Tensor:
        """Apply gate_prob [B, T, H*HD] (FP32) and frozen o_proj -> [B, T, d_model] (FP32)."""
        gated = head_out_bthd.float() * gate_prob.float()
        return F.linear(gated, self.Wo.float(), None if self.bo is None else self.bo.float())


@contextmanager
def patch_students_with_gates(
    adapter: ModelAdapter,
    students: dict[int, TGALayer],
    gates: dict[int, GateAdapter],
    *,
    mask_pos0: bool = False,
):
    saved = {}
    try:
        for layer, student in students.items():
            mod = adapter.modules[layer]
            saved[layer] = mod.forward
            ga = gates[layer]

            def _make_forward(l=layer, st=student, g_ad=ga):
                def _forward(*args, **kwargs):
                    x = kwargs.get("hidden_states", args[0] if args else None)
                    sp = adapter.specs[l]
                    B, T, _ = x.shape
                    q, k = st.qk(x, return_z=False)
                    v, _ = adapter._v_and_gate(l, x)
                    q_dt, k_dt = q.to(v.dtype), k.to(v.dtype)
                    if mask_pos0:
                        m = causal_mask(T, x.device, sliding_window=sp.sliding_window)
                        m[1:, 0] = False
                        out = F.scaled_dot_product_attention(
                            q_dt, k_dt, v, attn_mask=m, scale=sp.scaling, enable_gqa=sp.gqa_groups > 1
                        )
                    else:
                        out = F.scaled_dot_product_attention(
                            q_dt, k_dt, v, is_causal=True, scale=sp.scaling, enable_gqa=sp.gqa_groups > 1
                        )
                    out = out.transpose(1, 2).reshape(B, T, sp.q_heads * sp.head_dim)
                    g_prob = g_ad(x).to(out.dtype)
                    out = out * g_prob
                    return _out_proj(adapter.modules[l])(out), None

                return _forward

            mod.forward = _make_forward()
        yield
    finally:
        for layer, orig in saved.items():
            adapter.modules[layer].forward = orig


@torch.inference_mode()
def evaluate_e2e_gated(
    adapter: ModelAdapter,
    cache: TeacherCache,
    students: dict[int, TGALayer],
    gates: dict[int, GateAdapter],
    teacher_logits: list[Tensor] | None,
    *,
    mask_pos0: bool = False,
    n_eval: int = DEFAULT_N_EVAL_E2E,
    batch_size: int = 8,
    device: torch.device,
) -> tuple[dict[str, float], list[Tensor]]:
    eval_idx = cache.eval_indices[:n_eval]
    skip = cache.skip
    t0 = time.time()
    if teacher_logits is None:
        teacher_logits = []
        for st in range(0, len(eval_idx), batch_size):
            ids = cache.docs[eval_idx[st : st + batch_size]].to(device=device, dtype=torch.long)
            teacher_logits.append(adapter.lm(input_ids=ids, use_cache=False).logits[:, skip:-1].cpu())

    for s in students.values():
        s.eval()
    for g in gates.values():
        g.eval()

    kl_sum = dl_sum = 0.0
    cnt = 0
    with patch_students_with_gates(adapter, students, gates, mask_pos0=mask_pos0):
        for bi, st in enumerate(range(0, len(eval_idx), batch_size)):
            ids = cache.docs[eval_idx[st : st + batch_size]].to(device=device, dtype=torch.long)
            bs = ids.shape[0]
            lt = teacher_logits[bi].to(device, non_blocking=device.type == "cuda")
            ls = adapter.lm(input_ids=ids, use_cache=False).logits[:, skip:-1]
            kl_b, dl_b = _chunked_vocab_kl_dloss(lt, ls, ids[:, skip + 1 :, None])
            kl_sum += kl_b * bs
            dl_sum += dl_b * bs
            cnt += bs
    return {"kl": kl_sum / max(1, cnt), "dloss": dl_sum / max(1, cnt), "secs": time.time() - t0}, teacher_logits


@torch.inference_mode()
def evaluate_local_gated(
    cache: TeacherCache,
    teachers: dict[int, TeacherAttention],
    vos: dict[int, FrozenVO],
    students: dict[int, TGALayer],
    gates: dict[int, GateAdapter],
    masks: dict[int, Tensor],
    ropes: dict[int, tuple[Tensor | None, Tensor | None]],
    *,
    mask_pos0: bool = False,
    n_eval: int = DEFAULT_N_EVAL_LAYER,
    batch_size: int = 8,
    device: torch.device,
) -> dict:
    eval_idx = cache.eval_indices[:n_eval]
    skip = cache.skip
    out_layers = {}
    for l in sorted(students):
        st = students[l].eval()
        ga = gates[l].eval()
        ta = teachers[l]
        vo = vos[l]
        sp = st.spec
        cos, sin = ropes[l]
        mask_t = masks[l]
        mask_s = mask_t.clone()
        if mask_pos0:
            mask_s[1:, 0] = False

        kl_all = kl_nonsink = rel_mse = a0_t_sum = a0_s_sum = g_t_sum = g_s_sum = 0.0
        sink_e_sum = 0.0
        lobe_cut_q_sum = 0.0
        n_seen = 0
        for start in range(0, len(eval_idx), batch_size):
            batch = eval_idx[start : start + batch_size]
            bs = len(batch)
            x = cache.load_x(l, batch, device=device)
            lp_t, _, _ = ta.attn_logp(x, cos, sin, mask_t)
            A_t = lp_t.exp()
            v, g_t = vo.v_and_teacher_gate(x)
            v_h = v.float().repeat_interleave(sp.gqa_groups, dim=1) if sp.gqa_groups > 1 else v.float()
            av_t = torch.matmul(A_t, v_h).transpose(1, 2).reshape(bs, cache.seq_len, -1)
            y_t = vo.project_out(av_t, g_t)

            _u, q, k, zq, _zk = st.qk_parts(x)
            B, H, T, HD = q.shape
            KV, G = sp.kv_heads, sp.gqa_groups
            lg_s = torch.matmul(q.view(B, KV, G, T, HD), k.unsqueeze(2).transpose(-1, -2)).reshape(B, H, T, T) * sp.scaling
            lp_s = lg_s.masked_fill(~mask_s, -1e9).log_softmax(dim=-1)
            A_s = lp_s.exp()
            av_s = torch.matmul(A_s, v_h).transpose(1, 2).reshape(bs, cache.seq_len, -1)
            g_s = ga(x)
            y_s = vo.project_out(av_s, g_s)

            # Lobe-cut Q KL (check for SiLU negative-lobe escape!)
            from tga_retrofit.tga import rms_normalize
            u_cut = rms_normalize(F.relu(zq), st.norm_eps) * st.q_gain.float()
            q_cut = (torch.einsum("bthd,hde->bthe", u_cut, st.stacked_bilinear()) + st.q_sink.float()).transpose(1, 2)
            lg_cut = torch.matmul(q_cut.view(B, KV, G, T, HD), k.unsqueeze(2).transpose(-1, -2)).reshape(B, H, T, T) * sp.scaling
            lp_cut = lg_cut.masked_fill(~mask_s, -1e9).log_softmax(dim=-1)
            lobe_cut_q_sum += kl_rows(lp_s, lp_cut)[..., skip:].mean().item() * bs

            kl_all += kl_rows(lp_t, lp_s)[..., skip:].mean().item() * bs
            # Non-sink renormalized KL (s >= 1)
            p_t_ns = A_t[:, :, skip:, 1:]
            p_t_ns = p_t_ns / p_t_ns.sum(dim=-1, keepdim=True).clamp_min(1e-12)
            p_s_ns = A_s[:, :, skip:, 1:]
            p_s_ns = p_s_ns / p_s_ns.sum(dim=-1, keepdim=True).clamp_min(1e-12)
            kl_ns = (p_t_ns * (p_t_ns.clamp_min(1e-12).log() - p_s_ns.clamp_min(1e-12).log())).sum(dim=-1).mean().item()
            kl_nonsink += kl_ns * bs

            err = (y_s[:, skip:] - y_t[:, skip:]).pow(2).sum().item()
            den = y_t[:, skip:].pow(2).sum().clamp_min(1e-12).item()
            rel_mse += (err / den) * bs
            a0_t_sum += A_t[:, :, skip:, 0].mean().item() * bs
            a0_s_sum += A_s[:, :, skip:, 0].mean().item() * bs
            g_t_sum += g_t[:, skip:].mean().item() * bs
            g_s_sum += g_s[:, skip:].mean().item() * bs
            sink_sq = st.q_sink.detach().float().pow(2).sum(dim=-1)
            tot_sq = q[:, :, skip:].pow(2).sum(dim=-1).mean(dim=(0, 2)).clamp_min(1e-12)
            sink_e_sum += (sink_sq / tot_sq).mean().item() * bs
            n_seen += bs

        ov = ga.ov_drift_metrics()
        out_layers[l] = {
            "rel_mse": rel_mse / n_seen,
            "kl_all": kl_all / n_seen,
            "kl_nonsink": kl_nonsink / n_seen,
            "a0_teacher": a0_t_sum / n_seen,
            "a0_student": a0_s_sum / n_seen,
            "gate_teacher_mean": g_t_sum / n_seen,
            "gate_student_mean": g_s_sum / n_seen,
            "sink_E": sink_e_sum / n_seen,
            "q_lobe_cut_kl_vs_s": lobe_cut_q_sum / n_seen,
            **ov,
        }

    def _avg(k):
        return sum(d[k] for d in out_layers.values()) / len(out_layers)

    return {
        "mean_rel_mse": _avg("rel_mse"),
        "mean_kl_all": _avg("kl_all"),
        "mean_kl_nonsink": _avg("kl_nonsink"),
        "mean_a0_t": _avg("a0_teacher"),
        "mean_a0_s": _avg("a0_student"),
        "mean_gate_t": _avg("gate_teacher_mean"),
        "mean_gate_s": _avg("gate_student_mean"),
        "mean_sink_E": _avg("sink_E"),
        "mean_q_lobe_cut": _avg("q_lobe_cut_kl_vs_s"),
        "mean_ov_cos_med": _avg("ov_row_cos_med"),
        "mean_ov_rel_dW": _avg("ov_rel_dW"),
        "layers": out_layers,
    }


def train_gated_distill(
    *,
    model_id: str,
    run_name: str,
    gate_mode: str = "rank1",
    use_q_sink: bool = True,
    mask_pos0: bool = False,
    kl_weight: float = 0.0,
    steps: int = 4000,
    ref_steps: int = 2000,
    batch_size: int = 16,
    lr: float = 3e-2,
    gate_lr: float = 3e-3,
    seed: int = 0,
    device_name: str | None = None,
) -> Path:
    device = torch.device(device_name) if device_name else default_device()
    configure_cuda(device)
    compute_dtype = default_dtype(device)
    cache = TeacherCache(cache_dir(model_id, 512))
    out_dir = run_dir(model_id, run_name)
    out_dir.mkdir(parents=True, exist_ok=True)

    print(
        f"=== Gated-Output bTGA Distill: {model_id} | run={run_name} | gate={gate_mode} "
        f"q_sink={use_q_sink} mask_pos0={mask_pos0} kl_w={kl_weight} steps={steps} lr={lr:g} gate_lr={gate_lr:g} ===",
        flush=True,
    )

    vo_weights = extract_vo_gate_weights(model_id, cache.att_layers, device)
    k_bases = _load_ica_bases(cache)
    q_bases = _load_q_ica_bases(cache)

    teachers: dict[int, TeacherAttention] = {}
    vos: dict[int, FrozenVO] = {}
    students: dict[int, TGALayer] = {}
    gates: dict[int, GateAdapter] = {}
    masks: dict[int, Tensor] = {}
    ropes: dict[int, tuple[Tensor | None, Tensor | None]] = {}

    calib_batch = cache.calib_fit_indices[:16]
    for l in cache.att_layers:
        sp = cache.specs[l]
        masks[l] = causal_mask(cache.seq_len, device, sliding_window=sp.sliding_window)
        ropes[l] = cache.rope_on(l, device)
        ta = TeacherAttention(sp, cache.teacher_weights[l], compute_dtype=compute_dtype).to(device)
        st = TGALayer.from_teacher_and_basis(sp, cache.teacher_weights[l], q_bases[l], k_bases[l]).to(device)
        x_cal = cache.load_x(l, calib_batch, device=device)
        st.calibrate_init(ta, x_cal, ropes[l][0], ropes[l][1], masks[l], cache.skip)
        if not use_q_sink:
            with torch.no_grad():
                st.q_sink.zero_()
            st.q_sink.requires_grad_(False)
        teachers[l] = ta
        vos[l] = FrozenVO(sp, vo_weights[l], compute_dtype).to(device)
        students[l] = st
        gates[l] = GateAdapter(sp, vo_weights[l]["Wg"], vo_weights[l]["bg"], gate_mode).to(device)

    skip = cache.skip
    local_schedule = _build_batch_schedule(cache.n_train, steps, batch_size, seed)
    groups, vram_resident = _plan_vram_groups(cache, cache.att_layers, device)
    print(f"  data strategy: vram_resident={vram_resident} groups={groups}", flush=True)

    t_train = time.time()
    log_every = max(1, steps // 10)
    for gi, grp in enumerate(groups):
        matrices = []
        q_gains = []
        unconstrained = []
        gate_params = []
        for l in grp:
            matrices.extend(students[l].matrices())
            q_gains.append(students[l].q_gain)
            for p in students[l].unconstrained_params():
                if p.requires_grad:
                    unconstrained.append(p)
            gate_params.extend([p for p in gates[l].parameters() if p.requires_grad])

        on_cuda = device.type == "cuda"
        opt_m = NorMuonH(
            [{"params": matrices, "lr": lr, "stable_lr": lr, "rate_name": "normuonh"}],
            lr=lr,
            compile=on_cuda,
            bf16_ns=on_cuda,
            momentum_dtype=torch.bfloat16 if on_cuda else torch.float32,
        )
        opt_m.materialize()
        nadam_groups: list[dict[str, object]] = [
            {"params": q_gains, "lr": lr, "stable_lr": lr, "rate_name": "nadam_q_gain", "min_val": Q_GAIN_MIN}
        ]
        if unconstrained:
            nadam_groups.append(
                {"params": unconstrained, "lr": lr, "stable_lr": lr, "rate_name": "nadam_bias", "min_val": None}
            )
        opt_g = NAdam(nadam_groups, lr=lr, compile=on_cuda)
        opt_g.materialize()
        optimizers: list[torch.optim.Optimizer] = [opt_m, opt_g]
        if gate_params:
            opt_gate = torch.optim.AdamW(
                [{"params": gate_params, "lr": gate_lr, "stable_lr": gate_lr, "rate_name": "adamw_gate"}],
                lr=gate_lr,
                betas=(0.9, 0.95),
                weight_decay=0.0,
            )
            optimizers.append(opt_gate)

        for l in grp:
            students[l].cast_working_weights(compute_dtype)
            students[l].train()
            gates[l].train()

        x_gpu = {l: cache.load_train_layer_to_gpu(l, device) for l in grp} if vram_resident else None
        batch_idx_gpu = torch.tensor(local_schedule, device=device, dtype=torch.long) if vram_resident else None
        prefetcher = None if vram_resident else PinnedBatchPrefetcher(cache, grp, batch_size, device)
        if prefetcher is not None:
            prefetcher.submit([cache.n_calib + i for i in local_schedule[0]])

        mask_s_map = {}
        for l in grp:
            ms = masks[l].clone()
            if mask_pos0:
                ms[1:, 0] = False
            mask_s_map[l] = ms

        run_loss = torch.zeros((), device=device)
        t_grp = time.time()
        schedule = WSDSchedule(total_steps=steps, ref_steps=ref_steps)
        try:
            for step in range(steps):
                if vram_resident:
                    bidx = batch_idx_gpu[step]
                    x_batch = {l: x_gpu[l].index_select(0, bidx) for l in grp}
                else:
                    x_batch = prefetcher.get()
                    if step + 1 < steps:
                        prefetcher.submit([cache.n_calib + i for i in local_schedule[step + 1]])

                mult = schedule.multiplier(step + 1)
                apply_schedule(optimizers, schedule, step + 1)
                for opt in optimizers:
                    opt.zero_grad(set_to_none=True)

                for l in grp:
                    x = x_batch[l]
                    sp = students[l].spec
                    B, T, _ = x.shape
                    cos, sin = ropes[l]
                    with torch.no_grad():
                        qt, kt = teachers[l].qk_rope(x, cos, sin)
                        v, g_t = vos[l].v_and_teacher_gate(x)
                        av_t = F.scaled_dot_product_attention(
                            qt.to(v.dtype), kt.to(v.dtype), v, is_causal=True, scale=sp.scaling, enable_gqa=sp.gqa_groups > 1
                        )
                        av_t = av_t.transpose(1, 2).reshape(B, T, -1)
                        y_t = vos[l].project_out(av_t, g_t)[:, skip:]
                        y_t_sq = y_t.pow(2).mean().clamp_min(1e-6)

                    q_s, k_s = students[l].qk(x, return_z=False)
                    if mask_pos0:
                        av_s = F.scaled_dot_product_attention(
                            q_s.to(v.dtype), k_s.to(v.dtype), v, attn_mask=mask_s_map[l], scale=sp.scaling, enable_gqa=sp.gqa_groups > 1
                        )
                    else:
                        av_s = F.scaled_dot_product_attention(
                            q_s.to(v.dtype), k_s.to(v.dtype), v, is_causal=True, scale=sp.scaling, enable_gqa=sp.gqa_groups > 1
                        )
                    av_s = av_s.transpose(1, 2).reshape(B, T, -1)
                    g_s = gates[l](x)
                    y_s = vos[l].project_out(av_s, g_s)[:, skip:]
                    loss_l = (y_s - y_t).pow(2).mean() / y_t_sq

                    if kl_weight > 0.0:
                        with torch.no_grad():
                            lp_t, _, _ = teachers[l].attn_logp(x, cos, sin, masks[l])
                        lp_s = students[l].attn_logp(x, masks[l], return_all=False)
                        loss_l = loss_l + kl_weight * kl_rows(lp_t, lp_s)[..., skip:].mean()

                    loss_l.backward()
                    run_loss += loss_l.detach()

                for opt in optimizers:
                    opt.step()

                if (step + 1) % log_every == 0 or step == steps - 1:
                    cnt = log_every if (step + 1) % log_every == 0 else (step + 1) % log_every
                    avg = run_loss.item() / (cnt * len(grp))
                    run_loss.zero_()
                    dt = time.time() - t_grp
                    print(
                        f"  step {step + 1:4d}/{steps} [g{gi + 1}/{len(groups)}] | rel_mse={avg:.5f} | "
                        f"lr_mult={mult:.3f} | {1000.0 * dt / (step + 1):.1f} ms/step ({dt:.1f}s)",
                        flush=True,
                    )
        finally:
            if prefetcher is not None:
                prefetcher.close()
            del x_gpu, batch_idx_gpu, optimizers
            if device.type == "cuda":
                torch.cuda.synchronize(device)
                torch.cuda.empty_cache()
            elif device.type == "mps":
                torch.mps.empty_cache()

    train_secs = time.time() - t_train
    frozen_students = {l: st.freeze() for l, st in students.items()}
    for st in frozen_students.values():
        st.cast_working_weights(compute_dtype)

    ev_loc = evaluate_local_gated(
        cache, teachers, vos, frozen_students, gates, masks, ropes, mask_pos0=mask_pos0, device=device
    )
    print(
        f"  local frozen: rel_mse={ev_loc['mean_rel_mse']:.5f} | kl_all={ev_loc['mean_kl_all']:.4f} "
        f"kl_nonsink={ev_loc['mean_kl_nonsink']:.4f} | A0: {ev_loc['mean_a0_t']:.3f} -> {ev_loc['mean_a0_s']:.3f} | "
        f"gate: {ev_loc['mean_gate_t']:.3f} -> {ev_loc['mean_gate_s']:.3f} | sink_E={ev_loc['mean_sink_E']*100:.1f}% | "
        f"q_lobe_cut={ev_loc['mean_q_lobe_cut']:.3f} | ov_cos_med={ev_loc['mean_ov_cos_med']:.4f} ov_dW={ev_loc['mean_ov_rel_dW']:.4f}",
        flush=True,
    )
    for l, d in sorted(ev_loc["layers"].items()):
        print(
            f"    L{l:2d}: rel_mse={d['rel_mse']:.5f} kl_all={d['kl_all']:.4f} kl_ns={d['kl_nonsink']:.4f} | "
            f"A0 {d['a0_teacher']:.3f}->{d['a0_student']:.3f} | g {d['gate_teacher_mean']:.3f}->{d['gate_student_mean']:.3f} | "
            f"sink_E={d['sink_E']*100:.1f}% lobeQ={d['q_lobe_cut_kl_vs_s']:.3f} | ov_cos={d['ov_row_cos_med']:.4f} (p10={d['ov_row_cos_p10']:.4f}) dW={d['ov_rel_dW']:.4f}",
            flush=True,
        )

    from transformers import AutoModelForCausalLM

    lm = AutoModelForCausalLM.from_pretrained(model_id, dtype=compute_dtype).to(device).eval().requires_grad_(False)
    adapter = ModelAdapter(model_id, lm, layers=cache.att_layers)
    frozen_e2e, _ = evaluate_e2e_gated(adapter, cache, frozen_students, gates, None, mask_pos0=mask_pos0, device=device)
    print(f"  e2e (64 docs, frozen): KL={frozen_e2e['kl']:.4f} Δloss={frozen_e2e['dloss']:+.4f}", flush=True)
    del adapter, lm
    gc.collect()
    if device.type == "cuda":
        torch.cuda.empty_cache()
    elif device.type == "mps":
        torch.mps.empty_cache()

    config = {
        "kind": "btga",
        "model_id": model_id,
        "run_name": run_name,
        "gate_mode": gate_mode,
        "use_q_sink": use_q_sink,
        "mask_pos0": mask_pos0,
        "kl_weight": kl_weight,
        "seq_len": cache.seq_len,
        "skip": skip,
        "att_layers": cache.att_layers,
        "steps": steps,
        "ref_steps": ref_steps,
        "batch_size": batch_size,
        "lr": lr,
        "gate_lr": gate_lr,
        "seed": seed,
    }
    metrics = {
        "config": config,
        "train_secs": train_secs,
        "local": ev_loc,
        "frozen_e2e": frozen_e2e,
    }
    ckpt = {
        "config": config,
        "specs": {l: asdict(cache.specs[l]) for l in cache.att_layers},
        "layers": {l: students[l].export_state() for l in cache.att_layers},
        "gates": {
            l: {
                "mode": gate_mode,
                "w_gate_eff": gates[l].effective_weights()[0].cpu(),
                "b_gate_eff": None if gates[l].effective_weights()[1] is None else gates[l].effective_weights()[1].cpu(),
                "ov_drift": gates[l].ov_drift_metrics(),
            }
            for l in cache.att_layers
        },
        "metrics": metrics,
    }
    ckpt_path = out_dir / "checkpoint.pt"
    torch.save(ckpt, ckpt_path)
    (out_dir / "metrics.json").write_text(json.dumps(metrics, indent=2) + "\n")
    print(f"  saved {ckpt_path}", flush=True)
    return ckpt_path


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--model", default="allenai/olmicro-810m-base")
    p.add_argument("--name", required=True)
    p.add_argument("--gate-mode", choices=("frozen", "rank1", "full"), default="rank1")
    p.add_argument("--no-q-sink", action="store_true")
    p.add_argument("--mask-pos0", action="store_true")
    p.add_argument("--kl-weight", type=float, default=0.0)
    p.add_argument("--steps", type=int, default=4000)
    p.add_argument("--ref-steps", type=int, default=2000)
    p.add_argument("--batch-size", type=int, default=16)
    p.add_argument("--lr", type=float, default=3e-2)
    p.add_argument("--gate-lr", type=float, default=3e-3)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--device", default=None)
    args = p.parse_args()

    train_gated_distill(
        model_id=args.model,
        run_name=args.name,
        gate_mode=args.gate_mode,
        use_q_sink=not args.no_q_sink,
        mask_pos0=args.mask_pos0,
        kl_weight=args.kl_weight,
        steps=args.steps,
        ref_steps=args.ref_steps,
        batch_size=args.batch_size,
        lr=args.lr,
        gate_lr=args.gate_lr,
        seed=args.seed,
        device_name=args.device,
    )


if __name__ == "__main__":
    main()
