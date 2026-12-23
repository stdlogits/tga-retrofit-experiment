"""Diagnostics, escape audit, B_h geometry, and by-eye edge/unit cards for sTGA (condition DB) retrofits."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import torch
import torch.nn.functional as F
from torch import Tensor

from tga_retrofit.adapter import AttnSpec, TeacherAttention, causal_mask, configure_cuda, default_device
from tga_retrofit.cache import TeacherCache
from tga_retrofit.distill import kl_rows, pr_abs, pr_rows
from tga_retrofit.paths import SUMMARY, cache_dir, model_stem, run_dir
from tga_retrofit.tga import TGALayer, rms_normalize


def _kurtosis(x: Tensor) -> Tensor:
    """Excess kurtosis along dim 0 for ``x`` ``[N, ...]``."""
    xc = x.float() - x.float().mean(dim=0, keepdim=True)
    v = xc.pow(2).mean(dim=0).clamp_min(1e-12)
    return xc.pow(4).mean(dim=0) / v.pow(2) - 3.0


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
    if student.q_bilinear is not None:
        bm = student.stacked_bilinear()
        assert bm is not None
        q = torch.einsum("bthd,hde->bthe", u, bm)
    else:
        q = u
    if student.q_sink is not None:
        q = q + student.q_sink.float()
    q = q.transpose(1, 2)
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
    bilinear = True
    pin_q = True
    b_sink = True
    act = "silu"
    qk_ica = True

    layer_out: dict[int, dict] = {}
    for l in att_layers:
        sp = AttnSpec(**ckpt["specs"][l])
        ta = TeacherAttention(sp, cache.teacher_weights[l], compute_dtype=cache.dtype).to(device)
        st = TGALayer.from_checkpoint_state(sp, ckpt["layers"][l], frozen=True).to(device).eval()
        mask = causal_mask(cache.seq_len, device, sliding_window=sp.sliding_window)
        cos, sin = cache.rope_on(l, device)

        zq_list, zk_list, u_list, q_list, k_list = [], [], [], [], []
        kl_sum = 0.0
        kl_cut_q = 0.0
        kl_cut_k = 0.0
        kl_cut_both = 0.0
        work_pr_sum = 0.0
        diag_work_abs = 0.0
        tot_work_abs = 0.0
        neg_b_work_abs = 0.0
        sink_work_abs = 0.0
        n_seen = 0

        bm = st.stacked_bilinear()  # [H, HD, HD] or None
        q_sink = st.q_sink.float() if st.q_sink is not None else None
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
            if act == "silu":
                kl_cut_q += _lobe_cut_kl(ta, st, x, cos, sin, mask, skip, cut_q=True, cut_k=False) * bs
                kl_cut_k += _lobe_cut_kl(ta, st, x, cos, sin, mask, skip, cut_q=False, cut_k=True) * bs
                kl_cut_both += _lobe_cut_kl(ta, st, x, cos, sin, mask, skip, cut_q=True, cut_k=True) * bs

            cm = k.cumsum(dim=2) / n_pos
            dk = torch.matmul(A.view(B, KV, G, T, T), k.unsqueeze(2)) - cm.unsqueeze(2)  # [B, KV, G, T, HD]
            dk_h = dk.reshape(B, H, T, HD)
            w_chan = (q * dk_h) * sp.scaling
            work_pr_sum += pr_abs(w_chan[:, :, skip:]).mean().item() * bs

            # Exact bilinear edge work decomposition (positions >= skip)
            if bm is not None:
                u_v = u[:, :, skip:].float()       # [B, H, T', HD]
                dk_v = dk_h[:, :, skip:].float()   # [B, H, T', HD]
                # Mean absolute work per edge (a, b): mean_{b,t} |u_a * B[a,b] * dk_b|
                # Exact per-edge sum of |u_a| * |dk_b| * |B[a,b]|
                # Note: (|u| * |dk|) is upper bound; compute exact abs per token for small batches via einsum on mean?
                # Better: exact |u_a * dk_b| averaged over (B, T') via matmul on abs!
                # Wait: |u_a * B_ab * dk_b| = |u_a| * |B_ab| * |dk_b| EXACTLY! Because abs distributes over products!
                u_abs = u_v.abs().permute(1, 0, 2, 3).reshape(H, -1, HD)    # [H, N, HD]
                dk_abs = dk_v.abs().permute(1, 0, 2, 3).reshape(H, -1, HD)  # [H, N, HD]
                edge_mat = torch.bmm(u_abs.transpose(1, 2), dk_abs) * (bm.abs() * sp.scaling)  # [H, HD, HD]
                diag_work_abs += edge_mat.diagonal(dim1=-2, dim2=-1).sum().item()
                tot_work_abs += edge_mat.sum().item()
                neg_b_work_abs += (edge_mat * (bm < 0).float()).sum().item()
                if q_sink is not None:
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

        act_fn = F.silu if act == "silu" else F.relu
        q_act = act_fn(zq)
        k_act = act_fn(zk)

        q_mean_std_signed = zq.mean(dim=0) / zq.std(dim=0, unbiased=False).clamp_min(1e-6)
        q_rate = (zq > 0).float().mean(dim=0)
        k_rate = (zk > 0).float().mean(dim=0)
        q_pos_e = (q_act.pow(2) * (zq > 0)).sum() / q_act.pow(2).sum().clamp_min(1e-12)
        k_pos_e = (k_act.pow(2) * (zk > 0)).sum() / k_act.pow(2).sum().clamp_min(1e-12)
        q_kurt = _kurtosis(q_act).median().item()
        k_kurt = _kurtosis(k_act).median().item()
        q_pr = pr_rows(ua).mean().item()
        k_pr = pr_rows(ka).mean().item()

        # Twin-key check per KV head: max off-diagonal cosine of post-activation key channels across tokens
        twin_heads = 0
        max_k_cos = 0.0
        ka_c = ka - ka.mean(dim=0, keepdim=True)
        for g in range(sp.kv_heads):
            kg_n = F.normalize(ka_c[:, g].T, dim=-1)  # [HD, N_tok]
            gram = (kg_n @ kg_n.T).abs()
            gram.fill_diagonal_(0.0)
            mx = gram.max().item()
            max_k_cos = max(max_k_cos, mx)
            if mx > 0.90:
                twin_heads += 1

        # B_h geometry and left-nullspace survival
        b_stats: dict[str, float] = {}
        if bm is not None:
            bm_cpu = bm.detach().float().cpu()
            hd = sp.head_dim
            diag_e = (bm_cpu.diagonal(dim1=-2, dim2=-1).pow(2).sum(dim=-1) / bm_cpu.pow(2).sum(dim=(-2, -1)).clamp_min(1e-12)).mean().item()
            neg_frac = (bm_cpu < 0).float().mean().item()
            neg_e = ((bm_cpu.pow(2) * (bm_cpu < 0)).sum(dim=(-2, -1)) / bm_cpu.pow(2).sum(dim=(-2, -1)).clamp_min(1e-12)).mean().item()
            row_pr = pr_rows(bm_cpu).mean().item()
            col_pr = pr_rows(bm_cpu.transpose(-1, -2)).mean().item()
            sv = torch.linalg.svdvals(bm_cpu)
            sv_pr = (sv.pow(2).sum(dim=-1).pow(2) / sv.pow(4).sum(dim=-1).clamp_min(1e-12)).mean().item()

            # Left-nullspace test: how much of mean(u_h) and 1 survives B_h?
            mean_u = ua.mean(dim=0)  # [H, HD]
            mean_u_routed = torch.einsum("hd,hde->he", mean_u, bm_cpu)
            rms_sv = bm_cpu.norm(dim=(-2, -1)) / math.sqrt(hd)  # ~1.0 on Hyperball
            mean_u_surv = (mean_u_routed.norm(dim=-1) / (mean_u.norm(dim=-1).clamp_min(1e-12) * rms_sv)).mean().item()
            ones = torch.ones(sp.q_heads, hd)
            ones_routed = torch.einsum("hd,hde->he", ones, bm_cpu)
            ones_surv = (ones_routed.norm(dim=-1) / (math.sqrt(hd) * rms_sv)).mean().item()

            dB = float("nan")
            if "init_q_bilinear" in ckpt and l in ckpt["init_q_bilinear"]:
                b0 = ckpt["init_q_bilinear"][l].float()
                dB = ((bm_cpu - b0).norm() / b0.norm().clamp_min(1e-12)).item()

            sink_e = 0.0
            if q_sink is not None:
                sink_sq = q_sink.detach().cpu().pow(2).sum(dim=-1)
                tot_sq = qa_r.pow(2).sum(dim=-1).mean(dim=0).clamp_min(1e-12)
                sink_e = (sink_sq / tot_sq).mean().item()

            b_stats = {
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

        layer_out[l] = {
            "kl": kl_sum / n_seen,
            "kl_cut_q": kl_cut_q / n_seen if act == "silu" else float("nan"),
            "kl_cut_k": kl_cut_k / n_seen if act == "silu" else float("nan"),
            "kl_cut_both": kl_cut_both / n_seen if act == "silu" else float("nan"),
            "work_pr": work_pr_sum / n_seen,
            "q_mean_std_med": q_mean_std_signed.median().item(),
            "q_mean_std_p90": q_mean_std_signed.abs().quantile(0.9).item(),
            "q_rate_med": q_rate.median().item(),
            "q_pos_E": q_pos_e.item(),
            "q_kurt": q_kurt,
            "q_pr": q_pr,
            "q_dead_frac": (q_rate < 0.01).float().mean().item(),
            "k_rate_med": k_rate.median().item(),
            "k_pos_E": k_pos_e.item(),
            "k_kurt": k_kurt,
            "k_pr": k_pr,
            "k_dead_frac": (k_rate < 0.01).float().mean().item(),
            "q_gain_med": st.q_gain.detach().float().median().item(),
            "q_gain_max": st.q_gain.detach().float().max().item(),
            "twin_heads": twin_heads,
            "n_kv_heads": sp.kv_heads,
            "max_k_cos": max_k_cos,
            "B": b_stats,
        }

    m = ckpt.get("metrics", {})
    fe2e = m.get("frozen_e2e") or {}
    return {
        "run_name": cfg["run_name"],
        "model_id": cfg["model_id"],
        "bilinear": bilinear,
        "pin_q": pin_q,
        "b_sink": b_sink,
        "act": act,
        "qk_ica": qk_ica,
        "steps": cfg.get("steps"),
        "lr": cfg.get("lr"),
        "frozen_e2e_kl": fe2e.get("kl"),
        "frozen_e2e_dloss": fe2e.get("dloss"),
        "layers": layer_out,
    }


def _avg(layers: dict[int, dict], key: str) -> float:
    vals = [d[key] for d in layers.values() if isinstance(d.get(key), (int, float)) and not math.isnan(d[key])]
    return sum(vals) / len(vals) if vals else float("nan")


def _avg_b(layers: dict[int, dict], key: str) -> float:
    vals = [d["B"][key] for d in layers.values() if d.get("B") and key in d["B"] and not math.isnan(d["B"][key])]
    return sum(vals) / len(vals) if vals else float("nan")


def format_audit_markdown(audits: list[dict], model_id: str) -> str:
    lines = [
        f"# sTGA (condition DB) Audit: {model_id}",
        "",
        "## 1. Fidelity and Escape Audit",
        "",
        "| run | cfg | layer KL | e2e KL (Δloss) | `q` μ/σ med (p90) | `q` rate / posE / kurt / PR | `k` rate / posE / kurt / PR | lobe-cut KL (Q / K / both) | twins | `q_gain` max |",
        "|---|---|---:|---:|---:|---|---|---|---:|---:|",
    ]
    for a in audits:
        L = a["layers"]
        cfg_tag = f"{'DB' if a['bilinear'] else 'S'} {a['act']}"
        if a["pin_q"]:
            cfg_tag += " +pinQ"
        if a["b_sink"]:
            cfg_tag += " +sink"
        if a["qk_ica"]:
            cfg_tag += " qkICA"
        e2e_str = (
            f"{a['frozen_e2e_kl']:.4f} ({a['frozen_e2e_dloss']:+.4f})"
            if a["frozen_e2e_kl"] is not None
            else "—"
        )
        twins = f"{sum(d['twin_heads'] for d in L.values())}/{sum(d['n_kv_heads'] for d in L.values())}"
        if a["act"] == "silu":
            cut_str = f"{_avg(L, 'kl_cut_q'):.3f} / {_avg(L, 'kl_cut_k'):.3f} / {_avg(L, 'kl_cut_both'):.3f}"
        else:
            cut_str = "n/a (relu)"
        lines.append(
            f"| `{a['run_name']}` | {cfg_tag} | {_avg(L, 'kl'):.4f} | {e2e_str} | "
            f"{_avg(L, 'q_mean_std_med'):+.2f} ({_avg(L, 'q_mean_std_p90'):.2f}) | "
            f"{_avg(L, 'q_rate_med'):.2f} / {_avg(L, 'q_pos_E')*100:.1f}% / {_avg(L, 'q_kurt'):.2f} / {_avg(L, 'q_pr'):.1f} | "
            f"{_avg(L, 'k_rate_med'):.2f} / {_avg(L, 'k_pos_E')*100:.1f}% / {_avg(L, 'k_kurt'):.2f} / {_avg(L, 'k_pr'):.1f} | "
            f"{cut_str} | {twins} | {max(d['q_gain_max'] for d in L.values()):.1f} |"
        )

    b_audits = [a for a in audits if a["bilinear"]]
    if b_audits:
        lines += [
            "",
            "## 2. Bilinear Routing Matrix (`B_h`) Geometry & Work Share",
            "",
            "| run | `diag_E` | `neg_E` (frac) | row / col PR | `sv_PR` | `mean_u_surv` | `1^T B` surv | `dB` | `sink_E` | diag work | neg-B work | sink work | work PR |",
            "|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
        ]
        for a in b_audits:
            L = a["layers"]
            lines.append(
                f"| `{a['run_name']}` | {_avg_b(L, 'diag_E')*100:.1f}% | "
                f"{_avg_b(L, 'neg_E')*100:.1f}% ({_avg_b(L, 'neg_frac')*100:.0f}%) | "
                f"{_avg_b(L, 'row_pr'):.1f} / {_avg_b(L, 'col_pr'):.1f} | "
                f"{_avg_b(L, 'sv_pr'):.1f} | {_avg_b(L, 'mean_u_surv'):.3f} | {_avg_b(L, 'ones_surv'):.3f} | "
                f"{_avg_b(L, 'dB'):.2f} | {_avg_b(L, 'sink_E')*100:.1f}% | "
                f"{_avg_b(L, 'diag_work_frac')*100:.1f}% | {_avg_b(L, 'neg_b_work_frac')*100:.1f}% | "
                f"{_avg_b(L, 'sink_work_frac')*100:.1f}% | {_avg(L, 'work_pr'):.1f} |"
            )

    lines += ["", "## 3. Per-layer Breakdown", ""]
    for a in audits:
        lines.append(f"### `{a['run_name']}`")
        lines.append("")
        lines.append("| layer | KL | q μ/σ med | q rate / posE / kurt / PR | k rate / posE / kurt / PR | cut Q/K/both | diag_E | mean_u_surv | row/col PR | sink_E |")
        lines.append("|---|---:|---:|---|---|---|---:|---:|---|---:|")
        for l, d in sorted(a["layers"].items()):
            cut = f"{d['kl_cut_q']:.3f}/{d['kl_cut_k']:.3f}/{d['kl_cut_both']:.3f}" if a["act"] == "silu" else "—"
            b = d.get("B") or {}
            de = f"{b['diag_E']*100:.1f}%" if b else "—"
            ms = f"{b['mean_u_surv']:.3f}" if b else "—"
            rc = f"{b['row_pr']:.1f}/{b['col_pr']:.1f}" if b else "—"
            se = f"{b['sink_E']*100:.1f}%" if b else "—"
            lines.append(
                f"| L{l} | {d['kl']:.4f} | {d['q_mean_std_med']:+.2f} | "
                f"{d['q_rate_med']:.2f}/{d['q_pos_E']*100:.0f}%/{d['q_kurt']:.2f}/{d['q_pr']:.1f} | "
                f"{d['k_rate_med']:.2f}/{d['k_pos_E']*100:.0f}%/{d['k_kurt']:.2f}/{d['k_pr']:.1f} | "
                f"{cut} | {de} | {ms} | {rc} | {se} |"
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
    """Generate by-eye sTGA cards: top routing edges (q_a --B[a,b]--> k_b) with S/R lens reads & events."""
    from neuron_lens import anatomy, arch, metric, mlp_neurons
    from neuron_lens.readout import layer_reads, s_tops
    from transformers import AutoTokenizer

    from tga_retrofit.interpret import _readout_tables, _scale_input_rows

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

    # Lens tables (exact neuron_lens protocol matching tga_retrofit/interpret.py)
    has_lenses = True
    lens_err = ""
    try:
        keep, unembed, gamma, emb = _readout_tables(model_id, device)
        r_fit, s_fit = arch.fits(model_id)
        J_out = arch.lens(model_id, "R_out", r_fit)
        K_out = arch.lens(model_id, "S_out", s_fit)
        cap = mlp_neurons.softcap(model_id)
        centre = arch.centred(model_id)
        layout = arch.layout(model_id)
        tok_strs = [repr(tok.decode([int(keep[i])]))[1:-1].replace("|", "¦") for i in range(keep.numel())]
    except Exception as e:
        has_lenses = False
        lens_err = str(e)

    lines = [
        f"# sTGA Edge & Neuron Cards: {model_id} — `{cfg['run_name']}`",
        "",
        f"Canonical sTGA / condition `DB` (pinned Q/K SiLU + Hyperball `B_h` + `b_sink`, Q+K ICA init; {n_docs} held-out docs, skip={skip}; pos 0 excluded from non-sink event display).",
        "",
    ]
    if not has_lenses:
        lines.append(f"*(S/R lenses unavailable: {lens_err})*")
        lines.append("")

    for l in att_layers:
        sp = AttnSpec(**ckpt["specs"][l])
        st = TGALayer.from_checkpoint_state(sp, ckpt["layers"][l], frozen=True).to(device).eval()
        mask = causal_mask(cache.seq_len, device, sliding_window=sp.sliding_window)
        bm = st.stacked_bilinear()
        assert bm is not None, "generate_edge_cards requires bilinear=True"
        bm_cpu = bm.detach().float().cpu()
        q_sink_cpu = st.q_sink.detach().float().cpu() if st.q_sink is not None else None

        # Precompute S/R lens reads for all Q and K rows in this layer
        q_reads = k_reads = None
        if has_lenses:
            lay = layout[l]
            parts = anatomy.layer_parts(model_id, l)
            g1 = None if parts.n1 is None else arch.norm_scale(model_id, lay, parts.n1, device)
            wq_scaled = _scale_input_rows(st.q_proj.detach().to(device), g1, model_id)
            wk_scaled = _scale_input_rows(st.k_proj.detach().to(device), g1, model_id)
            has_prev = l > 0
            s2 = metric.s2(model_id, "in", l, device) if has_prev else None
            J_in = J_out[l - 1].to(device) if has_prev else None
            K_in = K_out[l - 1].to(device) if has_prev else None
            G_mat = metric.read_metric(model_id, J_in, s2) if has_prev else None

            def _read_side(cov: Tensor) -> tuple[Tensor, Tensor]:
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

        # Collect activations on n_docs (teacher-forced layer input x)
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

        U = torch.cat(u_all, dim=0)    # [N_docs, H, T', HD]
        K = torch.cat(k_all, dim=0)    # [N_docs, KV, T', HD]
        DK = torch.cat(dk_all, dim=0)  # [N_docs, H, T', HD]
        A_all = torch.cat(a_all, dim=0)  # [N_docs, H, T', T]

        # Exact edge work [H, HD, HD]: mean over (doc, pos) of |u_a * B[a,b] * dk_b| * scaling
        H, HD = sp.q_heads, sp.head_dim
        u_flat = U.abs().permute(1, 0, 2, 3).reshape(H, -1, HD)
        dk_flat = DK.abs().permute(1, 0, 2, 3).reshape(H, -1, HD)
        edge_work = (torch.bmm(u_flat.transpose(1, 2), dk_flat) / u_flat.shape[1]) * (bm_cpu.abs() * sp.scaling)
        tot_w = edge_work.sum().item()

        # Select top edges overall + top off-diagonal edges in this layer
        flat_ew = edge_work.reshape(-1)
        top_vals, top_idx = flat_ew.topk(min(top_edges_per_layer, flat_ew.numel()))

        off_ew = edge_work.clone()
        for h in range(H):
            off_ew[h].fill_diagonal_(0.0)
        off_vals, off_idx = off_ew.reshape(-1).topk(min(4, off_ew.numel()))

        lines.append(f"## Layer {l}")
        lines.append("")

        def _fmt_read(reads_pair, row_idx: int) -> str:
            if reads_pair is None:
                return ""
            s_toks = " · ".join(tok_strs[int(i)] for i in reads_pair[0][row_idx][:6])
            r_toks = " · ".join(tok_strs[int(i)] for i in reads_pair[1][row_idx][:6])
            return f"S: `{s_toks}` | R: `{r_toks}`"

        def _emit_edge(tag: str, flat_i: int, w_val: float) -> None:
            h = flat_i // (HD * HD)
            rem = flat_i % (HD * HD)
            a = rem // HD
            b = rem % HD
            g = h // sp.gqa_groups
            b_val = bm_cpu[h, a, b].item()
            share = 100.0 * w_val / max(1e-12, tot_w)
            rel = "DIAG" if a == b else "CROSS"
            sign = "+" if b_val >= 0 else "−"
            q_rate = (U[:, h, :, a] > 0).float().mean().item()
            k_rate = (K[:, g, :, b] > 0).float().mean().item()
            lines.append(
                f"### [{tag} · {rel} {sign}] L{l} h{h} (kv{g}) `q{a} → k{b}` | `B={b_val:+.3f}` | work={share:.2f}% | `q_rate={q_rate:.2f}`, `k_rate={k_rate:.2f}`"
            )
            if has_lenses:
                lines.append(f"- **q{a}** {_fmt_read(q_reads, h * HD + a)}")
                lines.append(f"- **k{b}** {_fmt_read(k_reads, g * HD + b)}")
            # Top 3 firing query tokens (1/doc)
            q_max_v, q_max_p = U[:, h, :, a].max(dim=1)
            q_top_d = q_max_v.topk(min(3, n_docs)).indices.tolist()
            q_ex = "; ".join(f"`{_ctx(d, int(q_max_p[d]) + skip, win=3, mark='⟦⟧')}` ({q_max_v[d]:.2f})" for d in q_top_d)
            lines.append(f"- **top q{a}:** {q_ex}")
            # Top 3 firing key tokens (1/doc)
            k_max_v, k_max_p = K[:, g, :, b].max(dim=1)
            k_top_d = k_max_v.topk(min(3, n_docs)).indices.tolist()
            k_ex = "; ".join(f"`{_ctx(d, int(k_max_p[d]) + skip, win=3, mark='⟪⟫')}` ({k_max_v[d]:.2f})" for d in k_top_d)
            lines.append(f"- **top k{b}:** {k_ex}")
            # Top 3 attention events by |u_a * B[a,b] * dk_b|, showing top non-pos-0 attended key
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

        seen: set[int] = set()
        for rank_i, (val, idx) in enumerate(zip(top_vals.tolist(), top_idx.tolist()), 1):
            seen.add(idx)
            _emit_edge(f"TOP#{rank_i}", idx, val)
        for rank_i, (val, idx) in enumerate(zip(off_vals.tolist(), off_idx.tolist()), 1):
            if idx not in seen:
                _emit_edge(f"CROSS#{rank_i}", idx, val)

        if q_sink_cpu is not None:
            sink_w = (q_sink_cpu.abs()[:, None, :] * dk_flat).mean(dim=1) * sp.scaling  # [H, HD]
            sv, si = sink_w.reshape(-1).topk(min(3, sink_w.numel()))
            lines.append(f"#### Top `b_sink` key targets (L{l})")
            for val, idx in zip(sv.tolist(), si.tolist()):
                h, b = idx // HD, idx % HD
                g = h // sp.gqa_groups
                s_val = q_sink_cpu[h, b].item()
                k_rate = (K[:, g, :, b] > 0).float().mean().item()
                rd = _fmt_read(k_reads, g * HD + b) if has_lenses else ""
                lines.append(f"- h{h} (kv{g}) `k{b}` | `b_sink={s_val:+.3f}` | `k_rate={k_rate:.2f}` | {rd}")
            lines.append("")

    return "\n".join(lines)


def main() -> None:
    p = argparse.ArgumentParser(description="Audit sTGA (condition DB) checkpoints and generate edge cards.")
    p.add_argument("--model", required=True)
    p.add_argument("--seq-len", type=int, default=512)
    p.add_argument("--runs", nargs="+", required=True, help="Run names under runs/<model>/<run>/checkpoint.pt")
    p.add_argument("--card-runs", nargs="*", default=[], help="Runs to generate detailed S/R-lens edge cards for")
    p.add_argument("--n-docs", type=int, default=32)
    p.add_argument("--tag", default="stga")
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

    md = format_audit_markdown(audits, args.model)
    out_md = SUMMARY / f"{args.tag}_{stem}.md"
    out_json = SUMMARY / f"{args.tag}_{stem}.json"
    out_md.write_text(md + "\n")
    out_json.write_text(json.dumps(audits, indent=2) + "\n")
    print(f"wrote {out_md} and {out_json}")

    for name in args.card_runs:
        ckpt_path = run_dir(args.model, name) / "checkpoint.pt"
        print(f"generating edge cards for {name} ...")
        cards = generate_edge_cards(ckpt_path, cache, n_docs=args.n_docs, device=device)
        cpath = SUMMARY / f"cards_{stem}_{name}.md"
        cpath.write_text(cards + "\n")
        print(f"wrote {cpath}")


if __name__ == "__main__":
    main()
