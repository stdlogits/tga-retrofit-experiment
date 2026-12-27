"""Canonical bTGA (condition DB) audit and routing edge-card generator."""

from __future__ import annotations

import argparse
import math
from pathlib import Path

import torch
import torch.nn.functional as F
from sprout.diagnostics import (
    bilinear_matrix_stats,
    excess_kurtosis,
    participation_ratio,
    pos_energy_frac,
)
from torch import Tensor

from tga_retrofit.adapter import (
    AttnSpec,
    TeacherAttention,
    causal_mask,
    configure_cuda,
    default_device,
)
from tga_retrofit.cache import TeacherCache
from tga_retrofit.distill import kl_rows
from tga_retrofit.paths import SUMMARY, cache_dir, model_stem, run_dir
from tga_retrofit.tga import TGALayer, rms_normalize


def _nan_median(x: Tensor) -> float:
    valid = x[~torch.isnan(x)]
    return float(valid.median().item()) if valid.numel() else float("nan")


def _lobe_cut_kl(
    teacher: TeacherAttention,
    student: TGALayer,
    x: Tensor,
    cos: Tensor | None,
    sin: Tensor | None,
    mask: Tensor,
    skip: int,
    *,
    cut_q: bool,
    cut_k: bool,
) -> float:
    """Held-out layer KL when replacing SiLU with ReLU on Q and/or K without retraining."""
    sp = student.spec
    lp_t, _, _ = teacher.attn_logp(x, cos, sin, mask)
    _u, _q, _k, z_q, z_k = student.qk_parts(x)
    qa = F.relu(z_q) if cut_q else F.silu(z_q)
    ka = F.relu(z_k) if cut_k else F.silu(z_k)
    u = rms_normalize(qa, student.norm_eps) * student.q_gain.float()
    q = (torch.einsum("bthd,hde->bthe", u, student.stacked_bilinear()) + student.q_sink.float()).transpose(1, 2)
    k = rms_normalize(ka, student.norm_eps).transpose(1, 2)

    B, H, T, HD = q.shape
    KV, G = sp.kv_heads, sp.gqa_groups
    logits = torch.matmul(q.view(B, KV, G, T, HD), k.unsqueeze(2).transpose(-1, -2)).reshape(B, H, T, T) * sp.scaling
    lp_s = logits.masked_fill(~mask, -1e9).log_softmax(dim=-1)
    return kl_rows(lp_t, lp_s)[..., skip:].mean().item()


@torch.inference_mode()
def audit_checkpoint(
    ckpt_path: Path,
    cache: TeacherCache,
    *,
    n_docs: int = 32,
    batch_size: int = 8,
    device: torch.device,
) -> dict:
    ckpt = torch.load(ckpt_path, weights_only=False)
    cfg = ckpt["config"]
    att_layers: list[int] = list(cfg["att_layers"])
    skip = int(cfg["skip"])
    eval_idx = cache.eval_indices[:n_docs]

    layer_out: dict[int, dict] = {}
    for l in att_layers:
        sp = AttnSpec(**ckpt["specs"][l])
        ta = TeacherAttention(sp, cache.teacher_weights[l], compute_dtype=cache.dtype).to(device)
        st = TGALayer.from_checkpoint_state(sp, ckpt["layers"][l], frozen=True).to(device).eval()
        mask = causal_mask(cache.seq_len, device, sliding_window=sp.sliding_window)
        cos, sin = cache.rope_on(l, device)

        zq_list, zk_list, u_list, q_list, k_list = [], [], [], [], []
        kl_sum = kl_cut_q = kl_cut_k = kl_cut_both = work_pr_sum = 0.0
        diag_work_abs = tot_work_abs = neg_b_work_abs = sink_work_abs = 0.0
        n_seen = 0

        bm = st.stacked_bilinear()
        q_sink = st.q_sink.float()
        n_pos = torch.arange(1, cache.seq_len + 1, device=device, dtype=torch.float32)[None, None, :, None]

        for start in range(0, len(eval_idx), batch_size):
            batch = eval_idx[start : start + batch_size]
            bs = len(batch)
            x = cache.load_x(l, batch, device=device)
            lp_t, _, _ = ta.attn_logp(x, cos, sin, mask)
            u, q, k, z_q, z_k = st.qk_parts(x)
            B, H, T, HD = q.shape
            KV, G = sp.kv_heads, sp.gqa_groups
            logits = torch.matmul(q.view(B, KV, G, T, HD), k.unsqueeze(2).transpose(-1, -2)).reshape(B, H, T, T) * sp.scaling
            lp_s = logits.masked_fill(~mask, -1e9).log_softmax(dim=-1)
            A = lp_s.exp()

            kl_sum += kl_rows(lp_t, lp_s)[..., skip:].mean().item() * bs
            kl_cut_q += _lobe_cut_kl(ta, st, x, cos, sin, mask, skip, cut_q=True, cut_k=False) * bs
            kl_cut_k += _lobe_cut_kl(ta, st, x, cos, sin, mask, skip, cut_q=False, cut_k=True) * bs
            kl_cut_both += _lobe_cut_kl(ta, st, x, cos, sin, mask, skip, cut_q=True, cut_k=True) * bs

            cm = k.cumsum(dim=2) / n_pos
            dk_h = (torch.matmul(A.view(B, KV, G, T, T), k.unsqueeze(2)) - cm.unsqueeze(2)).reshape(B, H, T, HD)
            w_chan = (q * dk_h) * sp.scaling
            work_pr_sum += participation_ratio(w_chan[:, :, skip:], dim=-1, order="l1").mean().item() * bs

            u_abs = u[:, :, skip:].abs().permute(1, 0, 2, 3).reshape(H, -1, HD)
            dk_abs = dk_h[:, :, skip:].abs().permute(1, 0, 2, 3).reshape(H, -1, HD)
            edge_mat = torch.bmm(u_abs.transpose(1, 2), dk_abs) * (bm.abs() * sp.scaling)
            diag_work_abs += edge_mat.diagonal(dim1=-2, dim2=-1).sum().item()
            tot_work_abs += edge_mat.sum().item()
            neg_b_work_abs += (edge_mat * (bm < 0).float()).sum().item()
            sink_work_abs += (q_sink.abs()[:, None, :] * dk_abs).sum().item() * sp.scaling

            zq_list.append(z_q[:, skip:].cpu())
            zk_list.append(z_k[:, skip:].cpu())
            u_list.append(u[:, :, skip:].permute(0, 2, 1, 3).cpu())
            q_list.append(q[:, :, skip:].permute(0, 2, 1, 3).cpu())
            k_list.append(k[:, :, skip:].permute(0, 2, 1, 3).cpu())
            n_seen += bs

        zq = torch.cat(zq_list, dim=0).reshape(-1, sp.q_heads, sp.head_dim)
        zk = torch.cat(zk_list, dim=0).reshape(-1, sp.kv_heads, sp.head_dim)
        ua = torch.cat(u_list, dim=0).reshape(-1, sp.q_heads, sp.head_dim)
        qa_r = torch.cat(q_list, dim=0).reshape(-1, sp.q_heads, sp.head_dim)
        ka = torch.cat(k_list, dim=0).reshape(-1, sp.kv_heads, sp.head_dim)

        q_act = F.silu(zq)
        k_act = F.silu(zk)
        q_mean_std_signed = zq.mean(dim=0) / zq.std(dim=0, unbiased=False).clamp_min(1e-6)
        q_rate = (zq > 0).float().mean(dim=0)
        k_rate = (zk > 0).float().mean(dim=0)
        q_pos_e = pos_energy_frac(q_act)
        k_pos_e = pos_energy_frac(k_act)

        twin_heads = 0
        ka_c = ka - ka.mean(dim=0, keepdim=True)
        for g in range(sp.kv_heads):
            kg_n = F.normalize(ka_c[:, g].T, dim=-1)
            gram = (kg_n @ kg_n.T).abs()
            gram.fill_diagonal_(0.0)
            if gram.max().item() > 0.90:
                twin_heads += 1

        bm_cpu = bm.detach().float().cpu()
        hd = sp.head_dim
        bstats = bilinear_matrix_stats(bm_cpu)
        diag_e = bstats["diag_E"]
        neg_frac = bstats["neg_frac"]
        neg_e = bstats["neg_E"]
        row_pr = bstats["row_pr"]
        col_pr = bstats["col_pr"]
        sv_pr = bstats["sv_pr"]

        mean_u = ua.mean(dim=0)
        rms_sv = bm_cpu.norm(dim=(-2, -1)) / math.sqrt(hd)
        mean_u_surv = (torch.einsum("hd,hde->he", mean_u, bm_cpu).norm(dim=-1) / (mean_u.norm(dim=-1).clamp_min(1e-12) * rms_sv)).mean().item()
        ones_surv = (torch.einsum("hd,hde->he", torch.ones(sp.q_heads, hd), bm_cpu).norm(dim=-1) / (math.sqrt(hd) * rms_sv)).mean().item()

        dB = float("nan")
        if "init_q_bilinear" in ckpt and l in ckpt["init_q_bilinear"]:
            b0 = ckpt["init_q_bilinear"][l].float()
            dB = ((bm_cpu - b0).norm() / b0.norm().clamp_min(1e-12)).item()

        sink_sq = q_sink.detach().cpu().pow(2).sum(dim=-1)
        tot_sq = qa_r.pow(2).sum(dim=-1).mean(dim=0).clamp_min(1e-12)
        sink_e = (sink_sq / tot_sq).mean().item()

        layer_out[l] = {
            "kl": kl_sum / n_seen,
            "kl_cut_q": kl_cut_q / n_seen,
            "kl_cut_k": kl_cut_k / n_seen,
            "kl_cut_both": kl_cut_both / n_seen,
            "work_pr": work_pr_sum / n_seen,
            "q_mean_std_med": q_mean_std_signed.median().item(),
            "q_mean_std_p90": q_mean_std_signed.abs().quantile(0.9).item(),
            "q_rate_med": q_rate.median().item(),
            "q_pos_E": q_pos_e.item(),
            "q_kurt": _nan_median(excess_kurtosis(q_act, dim=0)),
            "q_pr": participation_ratio(ua, dim=-1, order="l2").mean().item(),
            "k_rate_med": k_rate.median().item(),
            "k_pos_E": k_pos_e.item(),
            "k_kurt": _nan_median(excess_kurtosis(k_act, dim=0)),
            "k_pr": participation_ratio(ka, dim=-1, order="l2").mean().item(),
            "q_gain_max": st.q_gain.detach().float().max().item(),
            "twin_heads": twin_heads,
            "n_kv_heads": sp.kv_heads,
            "diag_E": diag_e,
            "neg_frac": neg_frac,
            "neg_E": neg_e,
            "row_pr": row_pr,
            "col_pr": col_pr,
            "sv_pr": sv_pr,
            "mean_u_surv": mean_u_surv,
            "ones_surv": ones_surv,
            "dB": dB,
            "sink_E": sink_e,
            "diag_work_frac": diag_work_abs / max(1e-12, tot_work_abs),
            "neg_b_work_frac": neg_b_work_abs / max(1e-12, tot_work_abs),
            "sink_work_frac": sink_work_abs / max(1e-12, tot_work_abs + sink_work_abs),
        }

    fe2e = (ckpt.get("metrics") or {}).get("frozen_e2e") or {}
    return {
        "run_name": cfg["run_name"],
        "model_id": cfg["model_id"],
        "frozen_e2e_kl": fe2e.get("kl"),
        "frozen_e2e_dloss": fe2e.get("dloss"),
        "layers": layer_out,
    }


def _avg(layers: dict[int, dict], key: str) -> float:
    vals = [d[key] for d in layers.values() if isinstance(d.get(key), (int, float)) and not math.isnan(d[key])]
    return sum(vals) / len(vals) if vals else float("nan")


def format_audit_markdown(audits: list[dict], model_id: str) -> str:
    lines = [
        f"# Canonical bTGA (condition DB) Audit: {model_id}",
        "",
        "## 1. Fidelity and Gate Audit",
        "",
        "| run | layer KL | e2e KL (Δloss) | `q` μ/σ med (p90) | `q` rate / posE / kurt / PR | `k` rate / posE / kurt / PR | lobe-cut KL (Q / K / both) | twins | `q_gain` max |",
        "|---|---:|---:|---:|---|---|---|---:|---:|",
    ]
    for a in audits:
        L = a["layers"]
        e2e_str = f"{a['frozen_e2e_kl']:.4f} ({a['frozen_e2e_dloss']:+.4f})" if a["frozen_e2e_kl"] is not None else "—"
        twins = f"{sum(d['twin_heads'] for d in L.values())}/{sum(d['n_kv_heads'] for d in L.values())}"
        lines.append(
            f"| `{a['run_name']}` | {_avg(L, 'kl'):.4f} | {e2e_str} | "
            f"{_avg(L, 'q_mean_std_med'):+.2f} ({_avg(L, 'q_mean_std_p90'):.2f}) | "
            f"{_avg(L, 'q_rate_med'):.2f} / {_avg(L, 'q_pos_E')*100:.1f}% / {_avg(L, 'q_kurt'):.2f} / {_avg(L, 'q_pr'):.1f} | "
            f"{_avg(L, 'k_rate_med'):.2f} / {_avg(L, 'k_pos_E')*100:.1f}% / {_avg(L, 'k_kurt'):.2f} / {_avg(L, 'k_pr'):.1f} | "
            f"{_avg(L, 'kl_cut_q'):.3f} / {_avg(L, 'kl_cut_k'):.3f} / {_avg(L, 'kl_cut_both'):.3f} | "
            f"{twins} | {max(d['q_gain_max'] for d in L.values()):.1f} |"
        )

    lines += [
        "",
        "## 2. Bilinear Routing (`B_h`) Geometry & Work Share",
        "",
        "| run | `diag_E` | `neg_E` (frac) | row / col PR | `sv_PR` | `mean_u_surv` | `1^T B` surv | `dB` | `sink_E` | neg-B work | sink work | work PR |",
        "|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for a in audits:
        L = a["layers"]
        lines.append(
            f"| `{a['run_name']}` | {_avg(L, 'diag_E')*100:.1f}% | "
            f"{_avg(L, 'neg_E')*100:.1f}% ({_avg(L, 'neg_frac')*100:.0f}%) | "
            f"{_avg(L, 'row_pr'):.1f} / {_avg(L, 'col_pr'):.1f} | "
            f"{_avg(L, 'sv_pr'):.1f} | {_avg(L, 'mean_u_surv'):.3f} | {_avg(L, 'ones_surv'):.3f} | "
            f"{_avg(L, 'dB'):.2f} | {_avg(L, 'sink_E')*100:.1f}% | "
            f"{_avg(L, 'neg_b_work_frac')*100:.1f}% | {_avg(L, 'sink_work_frac')*100:.1f}% | {_avg(L, 'work_pr'):.1f} |"
        )

    lines += ["", "## 3. Per-layer Breakdown", ""]
    for a in audits:
        lines.append(f"### `{a['run_name']}`")
        lines.append("")
        lines.append("| layer | KL | q μ/σ med | q rate / posE / kurt / PR | k rate / posE / kurt / PR | cut Q/K/both | row/col PR | sink_E |")
        lines.append("|---|---:|---:|---|---|---|---|---:|")
        for l, d in sorted(a["layers"].items()):
            lines.append(
                f"| L{l} | {d['kl']:.4f} | {d['q_mean_std_med']:+.2f} | "
                f"{d['q_rate_med']:.2f}/{d['q_pos_E']*100:.0f}%/{d['q_kurt']:.2f}/{d['q_pr']:.1f} | "
                f"{d['k_rate_med']:.2f}/{d['k_pos_E']*100:.0f}%/{d['k_kurt']:.2f}/{d['k_pr']:.1f} | "
                f"{d['kl_cut_q']:.3f}/{d['kl_cut_k']:.3f}/{d['kl_cut_both']:.3f} | "
                f"{d['row_pr']:.1f}/{d['col_pr']:.1f} | {d['sink_E']*100:.1f}% |"
            )
        lines.append("")
    return "\n".join(lines)


@torch.inference_mode()
def generate_edge_cards(
    ckpt_path: Path,
    cache: TeacherCache,
    *,
    n_docs: int = 32,
    top_edges_per_layer: int = 6,
    top_k_tokens: int = 8,
    device: torch.device,
) -> str:
    """Generate by-eye bTGA edge cards: top routing edges (q_a --B[a,b]--> k_b) with S/R lens reads & events."""
    from neuron_lens.estimator import lenses, metric
    from neuron_lens.models import anatomy, geometry, projections
    from neuron_lens.units import mlp as mlp_neurons
    from neuron_lens.units.readout import layer_reads, s_tops
    from neuron_lens.units.readout import load as load_readout_tables
    from transformers import AutoTokenizer

    from tga_retrofit.interpret import _scale_input_rows

    ckpt = torch.load(ckpt_path, weights_only=False)
    cfg = ckpt["config"]
    model_id = cfg["model_id"]
    att_layers: list[int] = list(cfg["att_layers"])
    skip = int(cfg["skip"])
    eval_idx = cache.eval_indices[:n_docs]
    docs = cache.docs[eval_idx]
    tok = AutoTokenizer.from_pretrained(model_id)

    def _ctx(doc_i: int, pos: int, win: int = 5, mark: str = "⟪⟫") -> str:
        ids = docs[doc_i].tolist()
        lo = max(0, pos - win)
        hi = min(len(ids), pos + win + 1)
        pre = tok.decode(ids[lo:pos]).replace("\n", "⏎")
        mid = tok.decode([ids[pos]]).replace("\n", "⏎")
        post = tok.decode(ids[pos + 1 : hi]).replace("\n", "⏎")
        return f"{pre}{mark[0]}{mid}{mark[1]}{post}"

    has_lenses = True
    lens_err = ""
    try:
        keep, unembed, gamma, emb = load_readout_tables(model_id, device)
        r_fit, s_fit = lenses.fits(model_id)
        J_in_all = lenses.attn_in_lens(model_id, "R", r_fit, conditioned=False)
        _, HR_in_all = lenses.attn_in_hess(model_id, "R", r_fit, hess_side="in")
        assert HR_in_all is not None
        K_in_all = lenses.attn_in_lens(model_id, "S", s_fit, conditioned=True)
        cap = mlp_neurons.softcap(model_id)
        centre = geometry.centred(model_id)
        layout = geometry.layout(model_id)
        tok_strs = [repr(tok.decode([int(keep[i])]))[1:-1].replace("|", "¦") for i in range(keep.numel())]
    except (OSError, RuntimeError, ValueError, KeyError, FileNotFoundError) as e:
        has_lenses = False
        lens_err = str(e)

    lines = [
        f"# bTGA Edge & Neuron Cards: {model_id} — `{cfg['run_name']}`",
        "",
        f"Canonical bTGA / condition `DB` (pinned Q/K SiLU + Hyperball `B_h` + `q_sink`, Q+K ICA init; {n_docs} held-out docs, skip={skip}; pos 0 excluded from non-sink event display).",
        "",
    ]
    if not has_lenses:
        lines.append(f"*(S/R lenses unavailable: {lens_err})*")
        lines.append("")

    for l in att_layers:
        sp = AttnSpec(**ckpt["specs"][l])
        st = TGALayer.from_checkpoint_state(sp, ckpt["layers"][l], frozen=True).to(device).eval()
        mask = causal_mask(cache.seq_len, device, sliding_window=sp.sliding_window)
        bm_cpu = st.stacked_bilinear().detach().float().cpu()
        q_sink_cpu = st.q_sink.detach().float().cpu()

        q_reads = k_reads = None
        if has_lenses:
            lay = layout[l]
            parts = anatomy.layer_parts(model_id, l)
            g1 = None if parts.n1 is None else projections.norm_scale(model_id, lay, parts.n1, device)
            wq_scaled = _scale_input_rows(st.q_proj.detach().to(device), g1, model_id)
            wk_scaled = _scale_input_rows(st.k_proj.detach().to(device), g1, model_id)
            has_prev = l > 0
            s2 = metric.s2(model_id, "in", l, device) if has_prev else None
            J_in = J_in_all[l].to(device) if has_prev else None
            K_in = K_in_all[l].to(device) if has_prev else None
            G_mat = (
                metric.read_metric(model_id, J_in, s2, HR_in_all[l].to(device))
                if has_prev and J_in is not None and s2 is not None
                else None
            )

            def _read_side(
                cov: Tensor,
                *,
                K_in=K_in,
                has_prev=has_prev,
                G_mat=G_mat,
                J_in=J_in,
            ) -> tuple[Tensor, Tensor]:
                cs = cov @ K_in if K_in is not None else cov
                cs_u = cs / cs.norm(dim=1, keepdim=True).clamp_min(1e-30)
                st_res = s_tops(cs_u, emb, (1,), top_k_tokens)
                if has_prev:
                    rr = layer_reads(
                        metric.to_vector(cov, G_mat).T,
                        unembed,
                        gamma,
                        J_in,
                        signs=(1,),
                        k=top_k_tokens,
                        kz=top_k_tokens,
                        softcap=cap,
                        centre=centre,
                    )
                    r_ids = rr["ids"][1].cpu()
                else:
                    r_ids = torch.full((cov.shape[0], top_k_tokens), -1, dtype=torch.long)
                return st_res["raw", 1][0].cpu(), r_ids

            q_reads = _read_side(wq_scaled)
            k_reads = _read_side(wk_scaled)

        u_all, k_all, dk_all, a_all = [], [], [], []
        n_pos = torch.arange(1, cache.seq_len + 1, device=device, dtype=torch.float32)[None, None, :, None]
        for start in range(0, len(eval_idx), 8):
            x = cache.load_x(l, eval_idx[start : start + 8], device=device)
            u, q, k, _zq, _zk = st.qk_parts(x)
            B, H, T, HD = q.shape
            KV, G = sp.kv_heads, sp.gqa_groups
            logits = torch.matmul(q.view(B, KV, G, T, HD), k.unsqueeze(2).transpose(-1, -2)).reshape(B, H, T, T) * sp.scaling
            A = logits.masked_fill(~mask, -1e9).softmax(dim=-1)
            cm = k.cumsum(dim=2) / n_pos
            dk = (torch.matmul(A.view(B, KV, G, T, T), k.unsqueeze(2)) - cm.unsqueeze(2)).reshape(B, H, T, HD)
            u_all.append(u[:, :, skip:].cpu())
            k_all.append(k[:, :, skip:].cpu())
            dk_all.append(dk[:, :, skip:].cpu())
            a_all.append(A[:, :, skip:].half().cpu())

        U = torch.cat(u_all, dim=0)
        K = torch.cat(k_all, dim=0)
        DK = torch.cat(dk_all, dim=0)
        A_all = torch.cat(a_all, dim=0)

        H, HD = sp.q_heads, sp.head_dim
        u_flat = U.abs().permute(1, 0, 2, 3).reshape(H, -1, HD)
        dk_flat = DK.abs().permute(1, 0, 2, 3).reshape(H, -1, HD)
        edge_work = (torch.bmm(u_flat.transpose(1, 2), dk_flat) / u_flat.shape[1]) * (bm_cpu.abs() * sp.scaling)
        tot_w = edge_work.sum().item()
        top_vals, top_idx = edge_work.reshape(-1).topk(min(top_edges_per_layer, edge_work.numel()))

        lines.append(f"## Layer {l}")
        lines.append("")

        def _fmt_read(reads_pair, row_idx: int) -> str:
            if reads_pair is None:
                return ""
            s_toks = " · ".join(tok_strs[int(i)] for i in reads_pair[0][row_idx][:6])
            r_toks = " · ".join(tok_strs[int(i)] for i in reads_pair[1][row_idx][:6])
            return f"S: `{s_toks}` | R: `{r_toks}`"

        for rank_i, (w_val, flat_i) in enumerate(zip(top_vals.tolist(), top_idx.tolist()), 1):
            h = flat_i // (HD * HD)
            rem = flat_i % (HD * HD)
            a, b = rem // HD, rem % HD
            g = h // sp.gqa_groups
            b_val = bm_cpu[h, a, b].item()
            share = 100.0 * w_val / max(1e-12, tot_w)
            sign = "+" if b_val >= 0 else "−"
            q_rate = (U[:, h, :, a] > 0).float().mean().item()
            k_rate = (K[:, g, :, b] > 0).float().mean().item()
            lines.append(
                f"### [TOP#{rank_i} · {sign}] L{l} h{h} (kv{g}) `q{a} → k{b}` | `B={b_val:+.3f}` | work={share:.2f}% | `q_rate={q_rate:.2f}`, `k_rate={k_rate:.2f}`"
            )
            if has_lenses:
                lines.append(f"- **q{a}** {_fmt_read(q_reads, h * HD + a)}")
                lines.append(f"- **k{b}** {_fmt_read(k_reads, g * HD + b)}")
            q_max_v, q_max_p = U[:, h, :, a].max(dim=1)
            q_top_d = q_max_v.topk(min(3, n_docs)).indices.tolist()
            lines.append(
                f"- **top q{a}:** "
                + "; ".join(f"`{_ctx(d, int(q_max_p[d]) + skip, win=3, mark='⟦⟧')}` ({q_max_v[d]:.2f})" for d in q_top_d)
            )
            k_max_v, k_max_p = K[:, g, :, b].max(dim=1)
            k_top_d = k_max_v.topk(min(3, n_docs)).indices.tolist()
            lines.append(
                f"- **top k{b}:** "
                + "; ".join(f"`{_ctx(d, int(k_max_p[d]) + skip, win=3, mark='⟪⟫')}` ({k_max_v[d]:.2f})" for d in k_top_d)
            )
            ev_w = (U[:, h, :, a] * DK[:, h, :, b] * b_val * sp.scaling).abs()
            ev_v, ev_p = ev_w.max(dim=1)
            ev_top_d = ev_v.topk(min(3, n_docs)).indices.tolist()
            ev_strs = []
            for d in ev_top_d:
                p_rel = int(ev_p[d])
                q_pos = p_rel + skip
                a_row = A_all[d, h, p_rel, : q_pos + 1].float()
                a_no0 = a_row.clone()
                if q_pos > 0:
                    a_no0[0] = -1.0
                k_pos = int(a_no0.argmax().item())
                ev_strs.append(
                    f"`{_ctx(d, q_pos, win=2, mark='⟦⟧')}` → `{_ctx(d, k_pos, win=2, mark='⟪⟫')}` (A={a_row[k_pos]:.2f}, A0={a_row[0]:.2f})"
                )
            lines.append(f"- **top events:** {'; '.join(ev_strs)}")
            lines.append("")

        sink_w = (q_sink_cpu.abs()[:, None, :] * dk_flat).mean(dim=1) * sp.scaling
        sv, si = sink_w.reshape(-1).topk(min(3, sink_w.numel()))
        lines.append(f"#### Top `q_sink` key targets (L{l})")
        for _val, idx in zip(sv.tolist(), si.tolist()):
            h, b = idx // HD, idx % HD
            g = h // sp.gqa_groups
            s_val = q_sink_cpu[h, b].item()
            k_rate = (K[:, g, :, b] > 0).float().mean().item()
            rd = _fmt_read(k_reads, g * HD + b) if has_lenses else ""
            lines.append(f"- h{h} (kv{g}) `k{b}` | `q_sink={s_val:+.3f}` | `k_rate={k_rate:.2f}` | {rd}")
        lines.append("")

    return "\n".join(lines)


def main() -> None:
    p = argparse.ArgumentParser(description="Audit canonical bTGA checkpoints and generate routing edge cards.")
    p.add_argument("--model", required=True)
    p.add_argument("--seq-len", type=int, default=512)
    p.add_argument("--runs", nargs="+", required=True, help="Run names under runs/<model>/<run>/checkpoint.pt")
    p.add_argument("--card-runs", nargs="*", default=[], help="Runs to generate detailed S/R-lens edge cards for")
    p.add_argument("--n-docs", type=int, default=32)
    p.add_argument("--tag", default="btga")
    p.add_argument("--device", default=None)
    args = p.parse_args()

    device = torch.device(args.device) if args.device else default_device()
    configure_cuda(device)
    cache = TeacherCache(cache_dir(args.model, args.seq_len))
    SUMMARY.mkdir(parents=True, exist_ok=True)
    stem = model_stem(args.model)

    audits = []
    for name in args.runs:
        ckpt_path = run_dir(args.model, name) / "checkpoint.pt"
        print(f"auditing {name} ({ckpt_path}) ...")
        audits.append(audit_checkpoint(ckpt_path, cache, n_docs=args.n_docs, device=device))

    out_md = SUMMARY / f"{args.tag}_{stem}.md"
    out_md.write_text(format_audit_markdown(audits, args.model) + "\n")
    print(f"wrote {out_md}")

    for name in args.card_runs:
        ckpt_path = run_dir(args.model, name) / "checkpoint.pt"
        print(f"generating edge cards for {name} ...")
        cpath = SUMMARY / f"cards_{stem}_{name}.md"
        cpath.write_text(generate_edge_cards(ckpt_path, cache, n_docs=args.n_docs, device=device) + "\n")
        print(f"wrote {cpath}")


if __name__ == "__main__":
    main()
