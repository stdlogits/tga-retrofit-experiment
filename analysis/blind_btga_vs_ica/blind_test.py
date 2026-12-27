"""Leak-free blind legibility test: gated-output MSE canonical bTGA (DB) vs. raw unretrofitted QK-ICA.

Generates shuffled, blinded unit cards (both KEY and QUERY units) on completely unseen DCLM
documents (line >= 15,000), using identical S/R weight-lens reads, top-6 peak contexts,
3 unseen 95th-percentile contexts, and top-4 non-pos-0 attention events — with zero raw
magnitude, firing-rate, kurtosis, head/channel, or A0 leaks.
"""

from __future__ import annotations

import argparse
import gc
import hashlib
import json
import random
from pathlib import Path

import numpy as np
import torch
from neuron_lens.estimator import lenses, metric
from neuron_lens.models import anatomy, geometry, projections
from neuron_lens.paths import CORPUS_DIR
from neuron_lens.units import mlp as mlp_neurons
from neuron_lens.units.readout import layer_reads, s_tops
from neuron_lens.units.readout import load as load_readout_tables
from torch import Tensor
from transformers import AutoModelForCausalLM, AutoTokenizer

from tga_retrofit.adapter import (
    AttnSpec,
    ModelAdapter,
    TeacherAttention,
    causal_mask,
    configure_cuda,
    default_device,
    default_dtype,
)
from tga_retrofit.cache import TeacherCache
from tga_retrofit.interpret import _scale_input_rows
from tga_retrofit.paths import cache_dir, ica_path, model_stem, q_ica_path, run_dir
from tga_retrofit.tga import TGALayer


def _load_unseen_docs(model_id: str, n_docs: int, seq_len: int, start_line: int = 15_000) -> Tensor:
    tok = AutoTokenizer.from_pretrained(model_id)
    corpus_file = CORPUS_DIR / "act-dclm.jsonl"
    # Stream lines starting from start_line into a temporary slice via lens_docs-style tokenization
    docs: list[list[int]] = []
    with open(corpus_file, "r", encoding="utf-8") as fh:
        for i, line in enumerate(fh):
            if i < start_line:
                continue
            obj = json.loads(line)
            text = obj.get("text", "")
            if not text:
                continue
            ids = tok.encode(text, add_special_tokens=True)
            if len(ids) >= seq_len:
                docs.append(ids[:seq_len])
                if len(docs) >= n_docs:
                    break
    assert len(docs) == n_docs, f"Only found {len(docs)} unseen docs >= {seq_len} tokens from line {start_line}"
    return torch.tensor(docs, dtype=torch.long)


@torch.inference_mode()
def _collect_layer_inputs_and_rope(
    adapter: ModelAdapter,
    docs: Tensor,
    students: dict[int, TGALayer] | None,
    *,
    batch_size: int = 8,
    device: torch.device,
) -> tuple[dict[int, Tensor], dict[int, tuple[Tensor | None, Tensor | None]]]:
    """Run LM (teacher if students is None, else patched bTGA) and capture CPU BF16 inputs x per layer."""
    n_docs, _seq_len = docs.shape
    xs: dict[int, list[Tensor]] = {l: [] for l in adapter.att_layers}
    ropes: dict[int, tuple[Tensor | None, Tensor | None]] = {}

    def _on_in(layer: int, x: Tensor, pe) -> None:
        xs[layer].append(x.detach().to(torch.bfloat16).cpu())
        if layer not in ropes:
            rd = adapter.specs[layer].rotary_dim
            if pe is None or rd == 0:
                ropes[layer] = (None, None)
            else:
                cos, sin = pe
                ropes[layer] = (cos[:1, :, :rd].detach().float().cpu().clone(), sin[:1, :, :rd].detach().float().cpu().clone())

    ctx = adapter.patch_students(students) if students is not None else _nullcontext()
    with ctx, adapter.capture_inputs(_on_in):
        for st in range(0, n_docs, batch_size):
            ids = docs[st : st + batch_size].to(device)
            adapter.stack(input_ids=ids, use_cache=False)

    return {l: torch.cat(chunks, dim=0) for l, chunks in xs.items()}, ropes


class _nullcontext:
    def __enter__(self):
        return None
    def __exit__(self, *exc):
        return False


def _fmt_ctx(tok, ids_row: list[int], pos: int, win: int = 4, mark: str = "⟪⟫") -> str:
    lo = max(0, pos - win)
    hi = min(len(ids_row), pos + win + 1)
    pre = tok.decode(ids_row[lo:pos]).replace("\n", "⏎")
    mid = tok.decode([ids_row[pos]]).replace("\n", "⏎")
    post = tok.decode(ids_row[pos + 1 : hi]).replace("\n", "⏎")
    return f"{pre}{mark[0]}{mid}{mark[1]}{post}"


@torch.inference_mode()
def generate_blind_dataset(
    model_id: str,
    run_name: str,
    out_dir: Path,
    *,
    n_docs: int = 128,
    seq_len: int = 512,
    skip: int = 16,
    units_per_side_per_layer: int = 5,
    top_k_tokens: int = 8,
    seed: int = 2026,
    device: torch.device,
) -> Path:
    """Build leak-free blinded cards comparing canonical bTGA vs raw Stage 1 QK-ICA on unseen docs."""
    configure_cuda(device)
    compute_dtype = default_dtype(device)
    cache = TeacherCache(cache_dir(model_id, seq_len))
    ckpt = torch.load(run_dir(model_id, run_name) / "checkpoint.pt", weights_only=False)
    att_layers = list(ckpt["config"]["att_layers"])

    k_ica_all = torch.load(ica_path(model_id, seq_len), weights_only=False)["bases"]
    q_ica_all = torch.load(q_ica_path(model_id, seq_len), weights_only=False)["bases"]

    print(f"[{model_id}] loading {n_docs} unseen DCLM docs (line >= 15000) ...", flush=True)
    docs = _load_unseen_docs(model_id, n_docs, seq_len, start_line=15_000)
    tok = AutoTokenizer.from_pretrained(model_id)

    students: dict[int, TGALayer] = {
        l: TGALayer.from_checkpoint_state(AttnSpec(**ckpt["specs"][l]), ckpt["layers"][l], frozen=True).to(device).eval()
        for l in att_layers
    }

    print(f"[{model_id}] running teacher & bTGA forward passes on {n_docs} unseen docs ...", flush=True)
    lm = AutoModelForCausalLM.from_pretrained(model_id, dtype=compute_dtype).to(device).eval().requires_grad_(False)
    adapter = ModelAdapter(model_id, lm, layers=att_layers)
    x_teacher, ropes = _collect_layer_inputs_and_rope(adapter, docs, None, device=device)
    x_student, _ = _collect_layer_inputs_and_rope(adapter, docs, students, device=device)
    del adapter, lm
    gc.collect()
    if device.type == "cuda":
        torch.cuda.empty_cache()
    elif device.type == "mps":
        torch.mps.empty_cache()

    # Load S/R lens tables (canonical rslens 1.1.0 Hessian-conditioned reads)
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

    rng = random.Random(seed)
    cards: list[dict] = []
    docs_lists = [docs[d].tolist() for d in range(n_docs)]

    for l in att_layers:
        sp = AttnSpec(**ckpt["specs"][l])
        st = students[l]
        ta = TeacherAttention(sp, cache.teacher_weights[l], compute_dtype=compute_dtype).to(device)
        mask = causal_mask(seq_len, device, sliding_window=sp.sliding_window)
        cos, sin = ropes[l]
        cos_d = None if cos is None else cos.to(device)
        sin_d = None if sin is None else sin.to(device)
        H, KV, HD, G = sp.q_heads, sp.kv_heads, sp.head_dim, sp.gqa_groups

        # Build raw QK-ICA linear read matrices (for S/R lenses) & activation projection matrices
        tw = cache.teacher_weights[l]
        Wq0 = tw["Wq"].double().view(H, HD, sp.d_model)
        Wk0 = tw["Wk"].double().view(KV, HD, sp.d_model)
        qg = torch.ones(H, HD, dtype=torch.float64) if tw["q_gain"] is None else tw["q_gain"].double()
        kg = torch.ones(KV, HD, dtype=torch.float64) if tw["k_gain"] is None else tw["k_gain"].double()

        Wk_ica_rows = []
        Wq_ica_rows = []
        k_ranks = []
        q_ranks = []
        Wk_proj = torch.zeros(KV, HD, HD, device=device)
        mu_k = torch.zeros(KV, HD, device=device)
        Wq_proj = torch.zeros(H, HD, HD, device=device)
        mu_q = torch.zeros(H, HD, device=device)

        for g in range(KV):
            pk = k_ica_all[(l, g)]
            M_k = (pk["s"].double() / pk["tau"].double())[:, None] * pk["W"].double()
            Wk_ica_rows.append((M_k @ (kg[g][:, None] * Wk0[g])).float())
            Wk_proj[g] = M_k.float().to(device)
            mu_k[g] = pk["mu"].float().to(device)
            k_ranks.append(int(pk["rank"]))
        for h in range(H):
            pq = q_ica_all[(l, h)]
            M_q = (pq["s"].double() / pq["tau"].double())[:, None] * pq["W"].double()
            Wq_ica_rows.append((M_q @ (qg[h][:, None] * Wq0[h])).float())
            Wq_proj[h] = M_q.float().to(device)
            mu_q[h] = pq["mu"].float().to(device)
            q_ranks.append(int(pq["rank"]))

        Wk_ica_mat = torch.cat(Wk_ica_rows, dim=0).to(device)  # [KV*HD, D]
        Wq_ica_mat = torch.cat(Wq_ica_rows, dim=0).to(device)  # [H*HD, D]

        # Sample units for this layer: (cond, side, head_idx, chan_idx)
        sampled: list[tuple[str, str, int, int]] = []
        for cond in ("btga", "qk_ica"):
            # KEY units
            k_pool = [
                (g, c)
                for g in range(KV)
                for c in range(k_ranks[g] if cond == "qk_ica" else HD)
            ]
            for g, c in rng.sample(k_pool, units_per_side_per_layer):
                sampled.append((cond, "KEY", g, c))
            # QUERY units
            q_pool = [
                (h, c)
                for h in range(H)
                for c in range(q_ranks[h] if cond == "qk_ica" else HD)
            ]
            for h, c in rng.sample(q_pool, units_per_side_per_layer):
                sampled.append((cond, "QUERY", h, c))

        # S/R lens readout helper for this layer
        lay = layout[l]
        parts = anatomy.layer_parts(model_id, l)
        g1 = None if parts.n1 is None else projections.norm_scale(model_id, lay, parts.n1, device)
        s2 = metric.s2(model_id, "in", l, device)
        J_in = J_in_all[l].to(device)
        K_in = K_in_all[l].to(device)
        G_mat = metric.read_metric(model_id, J_in, s2, HR_in_all[l].to(device))

        def _lens_read(
            rows: Tensor,
            *,
            g1=g1,
            K_in=K_in,
            G_mat=G_mat,
            J_in=J_in,
        ) -> tuple[list[str], list[str]]:
            cov = _scale_input_rows(rows.to(device), g1, model_id)
            cs = cov @ K_in
            cs_u = cs / cs.norm(dim=1, keepdim=True).clamp_min(1e-30)
            st_res = s_tops(cs_u, emb, (1,), top_k_tokens)["raw", 1][0].cpu()
            rr_ids = layer_reads(
                metric.to_vector(cov, G_mat).T, unembed, gamma, J_in,
                signs=(1,), k=top_k_tokens, kz=top_k_tokens, softcap=cap, centre=centre,
            )["ids"][1].cpu()
            s_out = [" · ".join(tok_strs[int(i)] for i in st_res[r]) for r in range(rows.shape[0])]
            r_out = [" · ".join(tok_strs[int(i)] for i in rr_ids[r]) for r in range(rows.shape[0])]
            return s_out, r_out

        # Compute lens reads for all sampled units in one small batch
        row_vecs = []
        for cond, side, hi, ci in sampled:
            if cond == "btga":
                row_vecs.append(st.k_proj[hi * HD + ci] if side == "KEY" else st.q_proj[hi * HD + ci])
            else:
                row_vecs.append(Wk_ica_mat[hi * HD + ci] if side == "KEY" else Wq_ica_mat[hi * HD + ci])
        s_reads, r_reads = _lens_read(torch.stack(row_vecs, dim=0).float())

        # Collect activations & best attention events for sampled units across all 128 unseen docs
        # Shapes per sampled unit: act [n_docs, T-skip], ev_pos [n_docs, T-skip], ev_w [n_docs, T-skip]
        n_u = len(sampled)
        T_eff = seq_len - skip
        u_acts = torch.zeros(n_u, n_docs, T_eff, dtype=torch.float32)
        u_ev_partner = torch.zeros(n_u, n_docs, T_eff, dtype=torch.int32)
        u_ev_weight = torch.zeros(n_u, n_docs, T_eff, dtype=torch.float32)

        btga_idx = [i for i, s in enumerate(sampled) if s[0] == "btga"]
        ica_idx = [i for i, s in enumerate(sampled) if s[0] == "qk_ica"]

        for b0 in range(0, n_docs, 8):
            b1 = min(n_docs, b0 + 8)
            bs = b1 - b0

            # --- bTGA forward on unseen docs
            xs_b = x_student[l][b0:b1].to(device)
            u_b, q_b, k_b, _, _ = st.qk_parts(xs_b)
            # u_b: [bs, H, T, HD], k_b: [bs, KV, T, HD]
            lg_s = torch.matmul(q_b.view(bs, KV, G, seq_len, HD), k_b.unsqueeze(2).transpose(-1, -2)).reshape(bs, H, seq_len, seq_len) * sp.scaling
            A_s = lg_s.masked_fill(~mask, -1e9).softmax(dim=-1)  # [bs, H, T, T]
            # Mask out pos 0 for event partner selection
            A_s_no0 = A_s.clone()
            A_s_no0[:, :, :, 0] = -1.0

            for idx_u in btga_idx:
                _, side, hi, ci = sampled[idx_u]
                if side == "QUERY":
                    u_acts[idx_u, b0:b1] = u_b[:, hi, skip:, ci].cpu()
                    w_max, k_best = A_s_no0[:, hi, skip:, :].max(dim=-1)  # [bs, T_eff]
                    u_ev_partner[idx_u, b0:b1] = k_best.int().cpu()
                    u_ev_weight[idx_u, b0:b1] = w_max.cpu()
                else:
                    # KEY unit in KV head hi: max attention received across its G query heads from q >= k
                    u_acts[idx_u, b0:b1] = k_b[:, hi, skip:, ci].cpu()
                    # A_s[:, hi*G:(hi+1)*G, :, skip:]: [bs, G, T, T_eff] -> max over G and q_pos
                    A_grp = A_s[:, hi * G : (hi + 1) * G, :, skip:]  # [bs, G, T, T_eff]
                    w_q, q_best = A_grp.max(dim=2)  # [bs, G, T_eff]
                    w_best, g_best = w_q.max(dim=1)  # [bs, T_eff]
                    q_win = q_best.gather(1, g_best.unsqueeze(1)).squeeze(1)
                    u_ev_partner[idx_u, b0:b1] = q_win.int().cpu()
                    u_ev_weight[idx_u, b0:b1] = w_best.cpu()

            # --- Raw QK-ICA on unmodified teacher forward
            xt_b = x_teacher[l][b0:b1].to(device)
            lp_t, qh_t, kh_t = ta.attn_logp(xt_b, cos_d, sin_d, mask)
            A_t = lp_t.exp()
            A_t_no0 = A_t.clone()
            A_t_no0[:, :, :, 0] = -1.0
            # Project post-norm qh_t [bs, T, H, HD] and kh_t [bs, T, KV, HD] into Q-ICA and K-ICA
            zq_t = torch.einsum("bthd,hcd->bhtc", qh_t - mu_q[None, None], Wq_proj)
            zk_t = torch.einsum("btgd,gcd->bgtc", kh_t - mu_k[None, None], Wk_proj)

            for idx_u in ica_idx:
                _, side, hi, ci = sampled[idx_u]
                if side == "QUERY":
                    u_acts[idx_u, b0:b1] = zq_t[:, hi, skip:, ci].cpu()
                    w_max, k_best = A_t_no0[:, hi, skip:, :].max(dim=-1)
                    u_ev_partner[idx_u, b0:b1] = k_best.int().cpu()
                    u_ev_weight[idx_u, b0:b1] = w_max.cpu()
                else:
                    u_acts[idx_u, b0:b1] = zk_t[:, hi, skip:, ci].cpu()
                    A_grp = A_t[:, hi * G : (hi + 1) * G, :, skip:]
                    w_q, q_best = A_grp.max(dim=2)
                    w_best, g_best = w_q.max(dim=1)
                    q_win = q_best.gather(1, g_best.unsqueeze(1)).squeeze(1)
                    u_ev_partner[idx_u, b0:b1] = q_win.int().cpu()
                    u_ev_weight[idx_u, b0:b1] = w_best.cpu()

        # Format completely blinded cards (zero raw magnitudes, zero condition labels!)
        for idx_u, (cond, side, hi, ci) in enumerate(sampled):
            act = u_acts[idx_u]  # [n_docs, T_eff]
            part = u_ev_partner[idx_u]
            ew = u_ev_weight[idx_u]

            # Top 6 peak docs
            d_max, d_pos = act.max(dim=1)
            top6_d = d_max.topk(6).indices.tolist()
            peaks = [_fmt_ctx(tok, docs_lists[d], int(d_pos[d]) + skip, win=4, mark="⟪⟫") for d in top6_d]

            # 3 distinct docs near global 95th percentile across ALL tokens (distribution-matched, zero firing-rate leak!)
            p95 = act.reshape(-1).quantile(0.95).item()
            dist95 = (act - p95).abs()
            d95_min, d95_pos = dist95.min(dim=1)
            # Exclude top6_d so contexts are fresh
            for d in top6_d:
                d95_min[d] = 1e9
            p95_d = d95_min.topk(3, largest=False).indices.tolist()
            mid95 = [_fmt_ctx(tok, docs_lists[d], int(d95_pos[d]) + skip, win=4, mark="⟪⟫") for d in p95_d]

            # Top 4 attention events (weighted by positive activation * non-pos-0 attention weight)
            ev_score = act.clamp_min(0.0) * ew
            ed_max, ed_pos = ev_score.max(dim=1)
            ev4_d = ed_max.topk(4).indices.tolist()
            events = []
            for d in ev4_d:
                pos_rel = int(ed_pos[d])
                self_pos = pos_rel + skip
                other_pos = int(part[d, pos_rel].item())
                if side == "QUERY":
                    q_s = _fmt_ctx(tok, docs_lists[d], self_pos, win=3, mark="⟦⟧")
                    k_s = _fmt_ctx(tok, docs_lists[d], other_pos, win=3, mark="⟪⟫")
                else:
                    q_s = _fmt_ctx(tok, docs_lists[d], other_pos, win=3, mark="⟦⟧")
                    k_s = _fmt_ctx(tok, docs_lists[d], self_pos, win=3, mark="⟪⟫")
                events.append(f"`{q_s}` → `{k_s}`")

            raw_id = f"{model_id}:{l}:{cond}:{side}:{hi}:{ci}:{seed}"
            card_id = hashlib.sha256(raw_id.encode()).hexdigest()[:6]
            text_lines = [
                f"### Card `{card_id}` | L{l} | {side}",
                f"- **S-lens:** `{s_reads[idx_u]}`",
                f"- **R-lens:** `{r_reads[idx_u]}`",
                "- **Top peaks:** " + " ; ".join(f"`{c}`" for c in peaks),
                "- **95th-pct firings:** " + " ; ".join(f"`{c}`" for c in mid95),
                "- **Top attn events (⟦Q⟧ → ⟪K⟫):** " + " ; ".join(events),
            ]
            cards.append({
                "card_id": card_id,
                "model_id": model_id,
                "layer": l,
                "side": side,
                "condition": cond,
                "head": hi,
                "channel": ci,
                "card_md": "\n".join(text_lines),
            })

    # Shuffle cards randomly into batches of ~20
    rng.shuffle(cards)
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = model_stem(model_id)
    batch_size_cards = 20 if len(cards) <= 60 else 24
    batches = [cards[i : i + batch_size_cards] for i in range(0, len(cards), batch_size_cards)]

    key_data = [
        {k: c[k] for k in ("card_id", "model_id", "layer", "side", "condition", "head", "channel")}
        for c in cards
    ]
    (out_dir / f"key_{stem}.json").write_text(json.dumps(key_data, indent=2) + "\n")

    batch_paths = []
    for bi, batch in enumerate(batches):
        bp = out_dir / f"batch_{stem}_{bi}.md"
        bp.write_text("\n\n".join(c["card_md"] for c in batch) + "\n")
        batch_paths.append(str(bp))

    print(f"[{model_id}] wrote {len(cards)} blinded cards across {len(batches)} batches in {out_dir}", flush=True)
    return out_dir / f"key_{stem}.json"


def score_ratings(blind_dir: Path, stem: str, ratings_files: dict[str, Path]) -> dict:
    """Compute per-rater and pooled means, clean rate (>=4), pairwise agreement, and Mann-Whitney AUC with bootstrap 95% CI."""
    from scipy.stats import spearmanr

    key = json.loads((blind_dir / f"key_{stem}.json").read_text())
    key_map = {r["card_id"]: r for r in key}
    raters = sorted(ratings_files)
    scores: dict[str, dict[str, float]] = {}
    for name, path in ratings_files.items():
        data = json.loads(path.read_text())
        scores[name] = {cid: float(v) for cid, v in data.items() if cid in key_map}

    # Check completeness
    common_ids = [r["card_id"] for r in key if all(r["card_id"] in scores[rn] for rn in raters)]
    assert len(common_ids) == len(key), f"Missing ratings: {len(common_ids)}/{len(key)}"

    def _auc_ci(a: list[float], b: list[float], n_boot: int = 2000, seed: int = 0) -> tuple[float, float, float]:
        aa, bb = np.asarray(a), np.asarray(b)
        def _auc(x, y):
            diff = x[:, None] - y[None, :]
            return float(((diff > 0).sum() + 0.5 * (diff == 0).sum()) / diff.size)
        pt = _auc(aa, bb)
        rng = np.random.default_rng(seed)
        boots = [_auc(rng.choice(aa, len(aa), replace=True), rng.choice(bb, len(bb), replace=True)) for _ in range(n_boot)]
        return pt, float(np.percentile(boots, 2.5)), float(np.percentile(boots, 97.5))

    pooled = {cid: float(np.mean([scores[rn][cid] for rn in raters])) for cid in common_ids}
    # Clean = majority of raters >= 4 (e.g. >=2/3 for 3 raters)
    maj = (len(raters) // 2) + 1
    clean = {cid: sum(1 for rn in raters if scores[rn][cid] >= 4.0) >= maj for cid in common_ids}

    def _slice_stats(cids: list[str]) -> dict:
        b_ids = [c for c in cids if key_map[c]["condition"] == "btga"]
        i_ids = [c for c in cids if key_map[c]["condition"] == "qk_ica"]
        auc, lo, hi = _auc_ci([pooled[c] for c in b_ids], [pooled[c] for c in i_ids])
        per_r = {}
        for rn in raters:
            r_auc, _, _ = _auc_ci([scores[rn][c] for c in b_ids], [scores[rn][c] for c in i_ids], n_boot=200)
            per_r[rn] = {
                "btga_mean": float(np.mean([scores[rn][c] for c in b_ids])),
                "ica_mean": float(np.mean([scores[rn][c] for c in i_ids])),
                "auc_btga_gt_ica": r_auc,
            }
        return {
            "n_btga": len(b_ids),
            "n_ica": len(i_ids),
            "btga_mean": float(np.mean([pooled[c] for c in b_ids])),
            "ica_mean": float(np.mean([pooled[c] for c in i_ids])),
            "btga_clean": float(np.mean([clean[c] for c in b_ids])),
            "ica_clean": float(np.mean([clean[c] for c in i_ids])),
            "auc_btga_gt_ica": auc,
            "auc_ci95": [lo, hi],
            "per_rater": per_r,
        }

    # Pairwise Spearman
    spearman = {}
    for i, r1 in enumerate(raters):
        for r2 in raters[i + 1 :]:
            rho = float(spearmanr([scores[r1][c] for c in common_ids], [scores[r2][c] for c in common_ids]).statistic)
            spearman[f"{r1}_vs_{r2}"] = rho

    return {
        "stem": stem,
        "raters": raters,
        "spearman": spearman,
        "overall": _slice_stats(common_ids),
        "KEY": _slice_stats([c for c in common_ids if key_map[c]["side"] == "KEY"]),
        "QUERY": _slice_stats([c for c in common_ids if key_map[c]["side"] == "QUERY"]),
        "by_layer": {
            l: _slice_stats([c for c in common_ids if key_map[c]["layer"] == l])
            for l in sorted({key_map[c]["layer"] for c in common_ids})
        },
    }


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--model", required=True)
    p.add_argument("--run", required=True)
    p.add_argument("--out-dir", type=Path, default=Path("analysis/blind_btga_vs_ica/cards"))
    p.add_argument("--n-docs", type=int, default=128)
    p.add_argument("--units-per-side-per-layer", type=int, default=5)
    p.add_argument("--seed", type=int, default=2026)
    p.add_argument("--device", default=None)
    args = p.parse_args()

    device = torch.device(args.device) if args.device else default_device()
    generate_blind_dataset(
        args.model,
        args.run,
        args.out_dir,
        n_docs=args.n_docs,
        units_per_side_per_layer=args.units_per_side_per_layer,
        seed=args.seed,
        device=device,
    )


if __name__ == "__main__":
    main()
