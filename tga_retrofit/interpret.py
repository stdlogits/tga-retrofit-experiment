"""Stage 4 — Unit activation collection, S/R-lens reads, unified unit cards, and run alignment.

Depends strictly on the ``neuron_lens`` package (never on ``neuron-lens/scripts/``).

Because the standardized pre-norm SiLU TGA/DGA architecture absorbs the ICA basis directly into
``q_proj`` and ``k_proj`` (and folds pinning stats into ``k_proj_frozen``/``k_bias_frozen``), each
channel ``(layer, kv_head, c)`` IS a query neuron directly:
- Its key read covector at attention input is row ``g*HD + c`` of ``k_proj`` (times ``γ_in``).
- Its query read covector for head ``h`` is ``q_gain[h, c]`` times row ``h*HD + c`` of ``q_proj``
  (times ``γ_in``).
- Its per-query logit work is ``w_{h,t,c} = scale * q_{h,t,c} * (E_A[k_{g,.,c}] - mean_{s<=t} k_{g,.,c})``.
"""

from __future__ import annotations

import time
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq
import torch
import torch.nn.functional as F
from neuron_lens import anatomy, arch, catalog, metric, neurons
from neuron_lens.readout import layer_reads, s_tops
from neuron_lens.weights import tensors as load_named_tensors
from torch import Tensor

from .adapter import AttnSpec, ModelAdapter, causal_mask, default_device, parse_dtype
from .cache import TeacherCache
from .distill import pr_abs, pr_rows
from .paths import SUMMARY, model_stem
from .tga import TGALayer


def _readout_tables(model_id: str, dev: torch.device) -> tuple[Tensor, Tensor, Tensor, Tensor]:
    """Load kept token IDs, unembedding rows (fp16), final norm scale, and centred embeddings (fp16)."""
    keep = catalog.kept(model_id)
    nm = arch.names(model_id)
    head = load_named_tensors(model_id, sorted(set(nm.values())))
    unembed = head[nm["unembed"]][keep].to(dev, torch.float16)
    gamma = arch.final_scale(model_id, dev)
    emb = arch.embed_rows(model_id, head[nm["embed"]][keep])
    emb = (emb - emb.mean(dim=0)).to(dev, torch.float16)
    return keep, unembed, gamma, emb


def _scale_input_rows(W: Tensor, g1: Tensor | None, model_id: str) -> Tensor:
    out = W.float() if g1 is None else (W.float() * g1[None, :])
    return arch.centre(out, model_id)


def _top_per_doc(scores: Tensor, k: int, skip: int) -> list[tuple[int, int, float]]:
    """Top-``k`` ``(doc_idx, pos, score)`` entries from ``scores`` ``[N_docs, T']``, at most 1 per doc."""
    # Max over positions per doc, then top-k docs — O(N_docs * T') instead of sorting N_docs*T'
    max_vals, max_pos = scores.float().max(dim=1)  # [N_docs]
    k_eff = min(k, max_vals.numel())
    top_v, top_d = max_vals.topk(k_eff)
    return [(int(d), int(max_pos[d]) + skip, float(v)) for d, v in zip(top_d.tolist(), top_v.tolist())]


def _top_events_per_doc(w_unit: Tensor, k: int, skip: int) -> list[tuple[int, int, int, float]]:
    """Top-``k`` ``(doc_idx, q_pos, head_local, work)`` from ``w_unit`` ``[N_docs, T', G]``, 1 per doc."""
    n_docs, t_len, n_h = w_unit.shape
    flat = w_unit.float().reshape(n_docs, t_len * n_h)
    max_vals, max_idx = flat.max(dim=1)
    k_eff = min(k, max_vals.numel())
    top_v, top_d = max_vals.topk(k_eff)
    out = []
    for d, v in zip(top_d.tolist(), top_v.tolist()):
        idx = int(max_idx[d])
        pos = idx // n_h + skip
        h_loc = idx % n_h
        out.append((int(d), pos, h_loc, float(v)))
    return out


@torch.no_grad()
def collect_units(
    ckpt: dict,
    cache: TeacherCache,
    *,
    n_docs: int = 64,
    batch_size: int = 8,
    top_keys: int = 8,
    top_events: int = 6,
    top_units_per_kv: int = 5,
    dtype_name: str = "auto",
    device_name: str | None = None,
    log=print,
) -> dict:
    """Run the frozen retrofitted model on held-out odd docs and collect per-unit activations and events."""
    from transformers import AutoModelForCausalLM

    cfg = ckpt["config"]
    model_id = cfg["model_id"]
    device = torch.device(device_name) if device_name else default_device()
    compute_dtype = parse_dtype(dtype_name, device)
    att_layers = list(cfg["att_layers"])
    skip = int(cfg["skip"])

    eval_idx = cache.eval_indices[:n_docs]
    docs = cache.docs[eval_idx]  # [N_docs, T]
    N_docs, T = docs.shape

    log(f"loading {model_id} in {compute_dtype} on {device} for Stage 4 activation pass ({N_docs} docs) ...")
    lm = AutoModelForCausalLM.from_pretrained(model_id, dtype=compute_dtype).to(device).eval().requires_grad_(False)
    adapter = ModelAdapter(model_id, lm, layers=att_layers)

    students: dict[int, TGALayer] = {}
    masks: dict[int, Tensor] = {}
    for l in att_layers:
        sp = AttnSpec(**ckpt["specs"][l])
        st = TGALayer.from_checkpoint_state(sp, ckpt["layers"][l], frozen=True).to(device)
        st.cast_working_weights(compute_dtype)
        st.eval()
        students[l] = st
        masks[l] = causal_mask(T, device, sliding_window=sp.sliding_window)

    # Accumulators per layer (kept on CPU in compact fp16/int16)
    buf = {
        l: {"g": [], "w": [], "amax": [], "amass": [], "rate_sum": 0.0, "key_pr_sum": 0.0, "work_pr_sum": 0.0, "n": 0}
        for l in att_layers
    }
    n_pos = torch.arange(1, T + 1, device=device, dtype=torch.float32)[None, None, :, None]

    def _observe(layer: int, x: Tensor, q: Tensor, k: Tensor, z: Tensor) -> None:
        sp = students[layer].spec
        B = q.shape[0]
        KV, G, H, HD = sp.kv_heads, sp.gqa_groups, sp.q_heads, sp.head_dim
        qg = q.view(B, KV, G, T, HD)
        kg = k.unsqueeze(2)
        logits = torch.matmul(qg, kg.transpose(-1, -2)).reshape(B, H, T, T) * sp.scaling
        A = logits.masked_fill(~masks[layer], -1e9).softmax(dim=-1)  # [B, H, T, T]
        cm = k.cumsum(dim=2) / n_pos  # [B, KV, T, HD]
        dk = torch.matmul(A.view(B, KV, G, T, T), kg) - cm.unsqueeze(2)
        w = (qg * dk).reshape(B, H, T, HD) * sp.scaling  # [B, H, T, HD]

        # Post-SiLU pre-RMSNorm magnitude g = silu(z - b) for top-key ranking
        g_act = F.silu(z - students[layer].threshold)  # [B, T, KV, HD]
        o = buf[layer]
        o["g"].append(g_act[:, skip:].half().cpu())
        o["w"].append(w[:, :, skip:].transpose(1, 2).half().cpu())  # [B, T', H, HD]
        amass, amax = A[:, :, skip:].max(dim=-1)  # [B, H, T']
        o["amax"].append(amax.transpose(1, 2).short().cpu())
        o["amass"].append(amass.transpose(1, 2).half().cpu())
        o["rate_sum"] += (z[:, skip:] > students[layer].threshold).float().mean().item() * B
        o["key_pr_sum"] += pr_rows(k[:, :, skip:]).mean().item() * B
        o["work_pr_sum"] += pr_abs(w[:, :, skip:]).mean().item() * B
        o["n"] += B

    t0 = time.time()
    with adapter.patch_students(students, observer=_observe):
        for start in range(0, N_docs, batch_size):
            ids = docs[start : start + batch_size].to(device=device, dtype=torch.long)
            lm(input_ids=ids, use_cache=False)
    log(f"  collected activations over {N_docs} docs in {time.time() - t0:.1f}s")

    # Summarize every unit and extract top contexts/events for top_units_per_kv per KV head
    layer_summary = {}
    unit_stats = {}
    featured: list[dict] = []

    for l in att_layers:
        sp = students[l].spec
        o = buf[l]
        g_all = torch.cat(o["g"], dim=0)        # [N, T', KV, HD]
        w_all = torch.cat(o["w"], dim=0)        # [N, T', H, HD]
        amax_all = torch.cat(o["amax"], dim=0)  # [N, T', H]
        amass_all = torch.cat(o["amass"], dim=0)
        n = max(1, o["n"])
        layer_summary[l] = {
            "rate": o["rate_sum"] / n,
            "key_pr": o["key_pr_sum"] / n,
            "work_pr": o["work_pr_sum"] / n,
        }

        for kv in range(sp.kv_heads):
            hs = list(range(kv * sp.gqa_groups, (kv + 1) * sp.gqa_groups))
            w_kv = w_all[:, :, hs, :].float()  # [N, T', G, HD]
            g_kv = g_all[:, :, kv, :].float()  # [N, T', HD]
            work_per_head = w_kv.abs().mean(dim=(0, 1))  # [G, HD]
            work_total = work_per_head.sum(dim=0)        # [HD]
            work_share = work_total / work_total.sum().clamp_min(1e-12)
            best_h_loc = work_per_head.argmax(dim=0)     # [HD]
            fire_rate = (g_kv > 0.0).float().mean(dim=(0, 1))  # [HD]
            ranks = work_share.argsort(descending=True).argsort()

            unit_stats[(l, kv)] = {
                "work_share": work_share.cpu(),
                "best_head": (kv * sp.gqa_groups + best_h_loc).cpu(),
                "fire_rate": fire_rate.cpu(),
                "rank": ranks.cpu(),
            }

            top_cs = work_share.argsort(descending=True)[:top_units_per_kv].tolist()
            for c in top_cs:
                gc = g_kv[:, :, c]
                wc = w_kv[:, :, :, c]
                tkeys = _top_per_doc(gc, top_keys, skip)
                tevts_raw = _top_events_per_doc(wc, top_events, skip)
                tevts = []
                for d, q_pos, h_loc, wv in tevts_raw:
                    h_abs = hs[h_loc]
                    k_pos = int(amax_all[d, q_pos - skip, h_abs])
                    am = float(amass_all[d, q_pos - skip, h_abs])
                    tevts.append({"doc": d, "q_pos": q_pos, "k_pos": k_pos, "head": h_abs, "amass": am, "work": wv})
                featured.append({
                    "layer": l,
                    "kv": kv,
                    "unit": c,
                    "best_head": int(hs[int(best_h_loc[c])]),
                    "work_share": float(work_share[c]),
                    "fire_rate": float(fire_rate[c]),
                    "top_keys": [{"doc": d, "pos": p, "val": v} for d, p, v in tkeys],
                    "top_events": tevts,
                })

    return {
        "model_id": model_id,
        "run_name": cfg["run_name"],
        "doc_indices": eval_idx,
        "docs": docs.cpu(),
        "skip": skip,
        "layer_summary": layer_summary,
        "unit_stats": unit_stats,
        "featured": featured,
    }


@torch.no_grad()
def read_units_through_lenses(
    ckpt: dict,
    units_data: dict,
    *,
    top_k: int = 8,
    device_name: str | None = None,
    log=print,
) -> dict:
    """Read every unit's key and query rows through neuron-lens's S-lens and R-lens in the residual metric."""
    from transformers import AutoTokenizer

    cfg = ckpt["config"]
    model_id = cfg["model_id"]
    att_layers = list(cfg["att_layers"])
    device = torch.device(device_name) if device_name else default_device()

    t0 = time.time()
    log(f"running Stage 4 S-lens & R-lens reads for {model_id} across {len(att_layers)} layers ...")
    tok = AutoTokenizer.from_pretrained(model_id)
    keep, unembed, gamma, emb = _readout_tables(model_id, device)
    r_fit, s_fit = arch.fits(model_id)
    J_out = arch.lens(model_id, "R_out", r_fit)
    K_out = arch.lens(model_id, "S_out", s_fit)
    cap = neurons.softcap(model_id)
    centre = arch.centred(model_id)
    layout = arch.layout(model_id)

    def _tok_str(i: int) -> str:
        return repr(tok.decode([int(keep[i])]))[1:-1].replace("|", "¦")

    def _tok_list(ids: Tensor) -> list[str]:
        return [_tok_str(int(t)) for t in ids.tolist()]

    records: list[dict] = []
    featured_reads: dict[tuple[int, int, int], dict] = {}
    feat_lookup = {(f["layer"], f["kv"], f["unit"]): f["best_head"] for f in units_data["featured"]}

    for l in att_layers:
        sp = AttnSpec(**ckpt["specs"][l])
        lay = layout[l]
        parts = anatomy.layer_parts(model_id, l)
        g1 = None if parts.n1 is None else arch.norm_scale(model_id, lay, parts.n1, device)
        st = ckpt["layers"][l]

        # Trained & init covector rows at attention input (times γ_in, centred if LayerNorm)
        # Key: k_proj (frozen scaling is positive per row -> identical direction)
        Wk_tr = _scale_input_rows(st["k_proj"].to(device), g1, model_id)
        Wk_in = _scale_input_rows(ckpt["init_k_proj"][l].to(device), g1, model_id)

        # Query: under TGA (q_gate=True), the gate fires on the positive side of q_proj directly
        # (q_gain sets attractive/repulsive sign after SiLU); under DGA, q is linear so q_gain * q_proj.
        if st.get("q_gate", False):
            Wq_tr = _scale_input_rows(st["q_proj"].to(device), g1, model_id)
        else:
            qg_tr = st["q_gain"].to(device).reshape(-1, 1)
            Wq_tr = _scale_input_rows(st["q_proj"].to(device) * qg_tr, g1, model_id)
        Wq_in = _scale_input_rows(ckpt["init_q_proj"][l].to(device), g1, model_id)

        has_prev = l > 0
        s2 = metric.s2(model_id, "in", l, device) if has_prev else None
        J_in = J_out[l - 1].to(device) if has_prev else None
        K_in = K_out[l - 1].to(device) if has_prev else None
        G_mat = metric.read_metric(model_id, J_in, s2) if has_prev else None

        reads = {}
        for state_name, (Wq, Wk) in (("trained", (Wq_tr, Wk_tr)), ("init", (Wq_in, Wk_in))):
            for side, cov in (("key", Wk), ("query", Wq)):
                cs = cov @ K_in if K_in is not None else cov
                cs_u = cs / cs.norm(dim=1, keepdim=True).clamp_min(1e-30)
                st_res = s_tops(cs_u, emb, (1,), top_k)
                if has_prev:
                    rr = layer_reads(
                        metric.to_vector(cov, G_mat).T,
                        unembed,
                        gamma,
                        J_in,
                        signs=(1,),
                        k=top_k,
                        kz=top_k,
                        softcap=cap,
                        centre=centre,
                    )
                    r_ids, r_zids = rr["ids"][1].cpu(), rr["zids"][1].cpu()
                    row_u = cov / metric.cov_norm(cov, s2).clamp_min(1e-30)
                else:
                    r_ids = torch.full((cov.shape[0], top_k), -1, dtype=torch.long)
                    r_zids = torch.full((cov.shape[0], top_k), -1, dtype=torch.long)
                    row_u = F.normalize(cov, dim=1)
                reads[state_name, side] = {
                    "S": st_res["raw", 1][0].cpu(),
                    "S_z": st_res["z", 1][0].cpu(),
                    "R": r_ids,
                    "R_z": r_zids,
                    "row": row_u,
                }

        def _metric_cos(a_row: Tensor, b_row: Tensor, s2_mat: Tensor | None = s2) -> float:
            if s2_mat is not None:
                return (a_row * metric.vector(b_row.unsqueeze(0), s2_mat)[0]).sum().item()
            return (a_row * b_row).sum().item()

        HD = sp.head_dim
        for kv in range(sp.kv_heads):
            us = units_data["unit_stats"][(l, kv)]
            for c in range(HD):
                ik = kv * HD + c
                h = int(us["best_head"][c])
                iq = h * HD + c
                cos_k = _metric_cos(reads["trained", "key"]["row"][ik], reads["init", "key"]["row"][ik])
                cos_q = _metric_cos(reads["trained", "query"]["row"][iq], reads["init", "query"]["row"][iq])
                cos_kq = _metric_cos(reads["trained", "key"]["row"][ik], reads["trained", "query"]["row"][iq])

                def _fmt(state_name: str, side: str, idx: int, kind: str, rd: dict = reads) -> list[str]:
                    t = rd[state_name, side][kind][idx]
                    return [] if (t < 0).any() else _tok_list(t)

                rec = {
                    "layer": l,
                    "kv": kv,
                    "unit": c,
                    "best_head": h,
                    "work_share": float(us["work_share"][c]),
                    "work_rank": int(us["rank"][c]),
                    "fire_rate": float(us["fire_rate"][c]),
                    "cos_k_init": cos_k,
                    "cos_q_init": cos_q,
                    "cos_kq": cos_kq,
                    "k_S": " · ".join(_fmt("trained", "key", ik, "S")),
                    "k_S_z": " · ".join(_fmt("trained", "key", ik, "S_z")),
                    "k_R": " · ".join(_fmt("trained", "key", ik, "R")),
                    "k_R_z": " · ".join(_fmt("trained", "key", ik, "R_z")),
                    "q_S": " · ".join(_fmt("trained", "query", iq, "S")),
                    "q_S_z": " · ".join(_fmt("trained", "query", iq, "S_z")),
                    "q_R": " · ".join(_fmt("trained", "query", iq, "R")),
                    "q_R_z": " · ".join(_fmt("trained", "query", iq, "R_z")),
                }
                records.append(rec)

                if (l, kv, c) in feat_lookup:
                    featured_reads[(l, kv, c)] = {
                        "cos_k_init": cos_k,
                        "cos_q_init": cos_q,
                        "cos_kq": cos_kq,
                        "trained": {
                            "key": {k: _fmt("trained", "key", ik, k) for k in ("S", "S_z", "R", "R_z")},
                            "query": {k: _fmt("trained", "query", iq, k) for k in ("S", "S_z", "R", "R_z")},
                        },
                        "init": {
                            "key": {k: _fmt("init", "key", ik, k)[:5] for k in ("S", "S_z", "R", "R_z")},
                            "query": {k: _fmt("init", "query", iq, k)[:5] for k in ("S", "S_z", "R", "R_z")},
                        },
                    }
        log(f"  L{l} lens reads done")

    log(f"finished lens reads ({len(records)} units) in {time.time() - t0:.1f}s")
    return {"records": records, "featured_reads": featured_reads}


def render_unit_cards(ckpt: dict, units_data: dict, lens_data: dict) -> str:
    """Render unified human-readable unit cards (lens reads + top keys + top attention events)."""
    from transformers import AutoTokenizer

    cfg = ckpt["config"]
    model_id = cfg["model_id"]
    tok = AutoTokenizer.from_pretrained(model_id)
    docs = units_data["docs"].tolist()

    def ctx(d: int, pos: int, before: int = 10, after: int = 2, mark: tuple[str, str] = ("⟪", "⟫")) -> str:
        ids = docs[d]
        s = (
            tok.decode(ids[max(0, pos - before) : pos])
            + mark[0]
            + tok.decode([ids[pos]])
            + mark[1]
            + tok.decode(ids[pos + 1 : pos + 1 + after])
        )
        return s.replace("\n", "⏎").replace("\r", "␍").replace("|", "¦")

    L = [
        f"# Stage 4 Unit Cards: {model_id} — `{cfg['run_name']}`",
        "",
        (f"Frozen pre-norm SiLU {'TGA' if cfg.get('q_gate', False) else 'DGA'} (NoPE), {len(docs)} held-out DCLM docs. "
        f"Each featured unit shows its S-lens & R-lens weight reads (trained vs. ICA init, with cosines in the residual "
        f"metric), its top key firings `⟪ ⟫`, and its top attention events `⟦query⟧ → ⟪key⟫`."),
        "",
        "## Per-layer population summary (student forward pass)",
        "",
        "| layer | firing rate (z > b) | key PR | work PR |",
        "|---|---:|---:|---:|",
    ]
    for l in cfg["att_layers"]:
        s = units_data["layer_summary"][l]
        L.append(f"| L{l} | {s['rate']:.3f} | {s['key_pr']:.1f} | {s['work_pr']:.1f} |")

    L += ["", "## Featured units (top by work share per KV head)", ""]
    cur_header = None
    for feat in units_data["featured"]:
        l, kv, c, h = feat["layer"], feat["kv"], feat["unit"], feat["best_head"]
        if (l, kv) != cur_header:
            cur_header = (l, kv)
            L += [f"### L{l} kv{kv}", ""]
        rd = lens_data["featured_reads"].get((l, kv, c))
        cos_str = (
            f"cos(k, init)={rd['cos_k_init']:.2f}, cos(q, init)={rd['cos_q_init']:.2f}, cos(k, q)={rd['cos_kq']:+.2f}"
            if rd
            else ""
        )
        L += [
            f"#### L{l} kv{kv} c{c} (head h{h}) — work {feat['work_share']:.3f}, rate {feat['fire_rate']:.3f} | {cos_str}",
            "",
        ]
        if rd:
            L.append("**Lens reads (trained; init in parentheses):**")
            L.append("")
            for side in ("key", "query"):
                for kind in ("S", "S_z", "R", "R_z"):
                    tr_toks = rd["trained"][side][kind]
                    in_toks = rd["init"][side][kind]
                    if not tr_toks:
                        continue
                    L.append(f"- `{side} {kind}`: {' · '.join(tr_toks)}  *(init: {' · '.join(in_toks)})*")
            L.append("")

        L.append("**Top keys:**")
        L.append("")
        for tk in feat["top_keys"]:
            L.append(f"- {ctx(tk['doc'], tk['pos'])}")
        L += ["", "**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**", ""]
        for ev in feat["top_events"]:
            L.append(
                f"- {ctx(ev['doc'], ev['q_pos'], 8, 0, ('⟦', '⟧'))}  →  "
                f"{ctx(ev['doc'], ev['k_pos'], 6, 1)}  ({ev['amass']:.2f}, h{ev['head']})"
            )
        L.append("")
    return "\n".join(L) + "\n"


def interpret_checkpoint(
    ckpt_path: Path,
    cache: TeacherCache,
    *,
    n_docs: int = 64,
    batch_size: int = 8,
    top_units_per_kv: int = 4,
    top_k_tokens: int = 8,
    skip_lenses: bool = False,
    dtype_name: str = "auto",
    device_name: str | None = None,
    log=print,
) -> Path:
    """Run full Stage 4 interpretation on a saved checkpoint and write parquet + markdown cards."""
    ckpt = torch.load(ckpt_path, weights_only=False)
    out_dir = ckpt_path.parent
    units_data = collect_units(
        ckpt,
        cache,
        n_docs=n_docs,
        batch_size=batch_size,
        top_units_per_kv=top_units_per_kv,
        dtype_name=dtype_name,
        device_name=device_name,
        log=log,
    )
    torch.save(units_data, out_dir / "units.pt")

    if skip_lenses:
        lens_data = {"records": [], "featured_reads": {}}
    else:
        lens_data = read_units_through_lenses(
            ckpt, units_data, top_k=top_k_tokens, device_name=device_name, log=log
        )
        if lens_data["records"]:
            table = pa.Table.from_pylist(lens_data["records"])
            pq.write_table(table, out_dir / "reads.parquet")
            log(f"wrote {len(lens_data['records'])} unit lens reads to {out_dir / 'reads.parquet'}")

    cards_md = render_unit_cards(ckpt, units_data, lens_data)
    cards_path = out_dir / "cards.md"
    cards_path.write_text(cards_md)
    SUMMARY.mkdir(parents=True, exist_ok=True)
    summary_path = SUMMARY / f"cards_{model_stem(ckpt['config']['model_id'])}_{ckpt['config']['run_name'].replace(' ', '_')}.md"
    summary_path.write_text(cards_md)
    log(f"wrote unit cards to {cards_path} and {summary_path}")
    return cards_path


@torch.no_grad()
def align_checkpoints(
    ckpt_a_path: Path,
    ckpt_b_path: Path,
    cache: TeacherCache,
    *,
    n_docs: int = 16,
    device_name: str | None = None,
    log=print,
) -> str:
    """Compare pre-SiLU unit activations ``z`` of two checkpoints teacher-forced on held-out docs."""
    dev = torch.device(device_name) if device_name else default_device()
    ck_a = torch.load(ckpt_a_path, weights_only=False)
    ck_b = torch.load(ckpt_b_path, weights_only=False)
    layers = sorted(set(ck_a["config"]["att_layers"]) & set(ck_b["config"]["att_layers"]))
    eval_idx = cache.eval_indices[:n_docs]
    skip = cache.skip

    name_a = ck_a["config"]["run_name"]
    name_b = ck_b["config"]["run_name"]
    lines = [
        f"# Unit alignment: `{name_a}` → `{name_b}`",
        "",
        (f"{len(eval_idx)} held-out docs, teacher-forced. For each unit of A, its best `|corr|` among B's units "
        f"in the same KV head: median / mean / share > 0.8."),
        "",
        "| layer | median best |corr| | mean best |corr| | share > 0.8 |",
        "|---|---:|---:|---:|",
    ]
    for l in layers:
        sp = AttnSpec(**ck_a["specs"][l])
        st_a = TGALayer.from_checkpoint_state(sp, ck_a["layers"][l], frozen=True).to(dev).eval()
        st_b = TGALayer.from_checkpoint_state(sp, ck_b["layers"][l], frozen=True).to(dev).eval()
        x = cache.load_x(l, eval_idx, device=dev)
        _, _, za = st_a.qk(x, return_z=True)
        _, _, zb = st_b.qk(x, return_z=True)
        za = za[:, skip:].reshape(-1, sp.kv_heads, sp.head_dim).double()
        zb = zb[:, skip:].reshape(-1, sp.kv_heads, sp.head_dim).double()
        bests = []
        for kv in range(sp.kv_heads):
            a = za[:, kv]
            b = zb[:, kv]
            a = (a - a.mean(0)) / a.std(0).clamp_min(1e-12)
            b = (b - b.mean(0)) / b.std(0).clamp_min(1e-12)
            corr = (a.T @ b) / max(a.shape[0] - 1, 1)
            bests.append(corr.abs().max(dim=1).values)
        all_b = torch.cat(bests)
        lines.append(
            f"| L{l} | {all_b.median():.3f} | {all_b.mean():.3f} | {(all_b > 0.8).double().mean():.3f} |"
        )
    text = "\n".join(lines) + "\n"
    log(text)
    return text
