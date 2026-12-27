"""4-way leak-free blind legibility test on Qwen/Qwen3.5-2B:
- btga_rope_full  (Design 1: full Q/K ICA + B_h + C_g + RoPE)
- btga_rope_split (Design 2: split 64/192 Q/K ICA + B_rot/C_rot + B_free + RoPE)
- qk_ica_full     (unretrofitted Stage 1 full-256 QK-ICA on unmodified teacher)
- qk_ica_split    (unretrofitted Stage 1 split 64/192 QK-ICA on unmodified teacher)
"""

from __future__ import annotations

import gc
import hashlib
import json
import random
from pathlib import Path

import torch
from neuron_lens.estimator import lenses, metric
from neuron_lens.models import anatomy, geometry, projections, registry
from neuron_lens.units import mlp as mlp_neurons
from neuron_lens.units.readout import layer_reads, s_tops
from neuron_lens.units.readout import load as load_readout_tables
from torch import Tensor
from transformers import AutoModelForCausalLM, AutoTokenizer

from analysis.blind_btga_vs_ica.blind_test import (
    _fmt_ctx,
    _load_unseen_docs,
    _nullcontext,
)
from analysis.btga_rope.rope_btga import (
    RoPEFullBTGALayer,
    RoPESplitBTGALayer,
    patch_rope_students,
)
from tga_retrofit.adapter import (
    AttnSpec,
    ModelAdapter,
    TeacherAttention,
    causal_mask,
    default_device,
    default_dtype,
)
from tga_retrofit.cache import TeacherCache
from tga_retrofit.interpret import _scale_input_rows
from tga_retrofit.paths import cache_dir, ica_path, model_stem, q_ica_path, run_dir


def _load_rope_students(ckpt_path: Path, device: torch.device) -> tuple[dict[int, RoPEFullBTGALayer | RoPESplitBTGALayer], dict]:
    ckpt = torch.load(ckpt_path, map_location="cpu", weights_only=False)
    cls = RoPEFullBTGALayer if ckpt["variant"] == "rope_full" else RoPESplitBTGALayer
    students = {}
    for l, sd in ckpt["layers"].items():
        sp = AttnSpec(**ckpt["specs"][l])
        st = cls(sp)
        st.frozen = True
        st.k_bias_frozen = sd["k_bias_frozen"].clone()
        st.q_bias_frozen = sd["q_bias_frozen"].clone()
        st.cast_working_weights(sd["q_proj"].dtype)
        st.load_state_dict(sd)
        students[l] = st.to(device).eval()
    return students, ckpt


@torch.inference_mode()
def _collect_inputs(adapter: ModelAdapter, docs: Tensor, students, ropes, *, batch_size: int = 8, device: torch.device):
    xs: dict[int, list[Tensor]] = {l: [] for l in adapter.att_layers}
    cap_ropes: dict[int, tuple[Tensor | None, Tensor | None]] = {}

    def _on_in(layer: int, x: Tensor, pe) -> None:
        xs[layer].append(x.detach().to(torch.bfloat16).cpu())
        if layer not in cap_ropes:
            rd = adapter.specs[layer].rotary_dim
            if pe is None or rd == 0:
                cap_ropes[layer] = (None, None)
            else:
                cos, sin = pe
                cap_ropes[layer] = (cos[:1, :, :rd].detach().float().cpu().clone(), sin[:1, :, :rd].detach().float().cpu().clone())

    ctx = patch_rope_students(adapter, students, ropes) if students is not None else _nullcontext()
    with ctx, adapter.capture_inputs(_on_in):
        for st in range(0, docs.shape[0], batch_size):
            adapter.stack(input_ids=docs[st : st + batch_size].to(device), use_cache=False)
    return {l: torch.cat(chunks, dim=0) for l, chunks in xs.items()}, cap_ropes


@torch.inference_mode()
def generate_rope_blind_dataset(
    model_id: str = "Qwen/Qwen3.5-2B",
    full_run: str = "btga_rope_full_s2000",
    split_run: str = "btga_rope_split_s2000",
    out_dir: Path = Path("analysis/btga_rope/cards"),
    *,
    n_docs: int = 128,
    seq_len: int = 512,
    skip: int = 16,
    units_per_side_per_layer: int = 3,
    top_k_tokens: int = 8,
    seed: int = 2027,
) -> Path:
    device = default_device()
    compute_dtype = default_dtype(device)
    cache = TeacherCache(cache_dir(model_id, seq_len))
    att_layers = list(cache.att_layers)

    st_full, _ckpt_full = _load_rope_students(run_dir(model_id, full_run) / "checkpoint.pt", device)
    st_split, _ckpt_split = _load_rope_students(run_dir(model_id, split_run) / "checkpoint.pt", device)

    k_ica_full = torch.load(ica_path(model_id, seq_len), map_location="cpu", weights_only=False)["bases"]
    q_ica_full = torch.load(q_ica_path(model_id, seq_len), map_location="cpu", weights_only=False)["bases"]
    split_ica = torch.load(Path("data/ica") / f"{model_stem(model_id)}_T{seq_len}_split.pt", map_location="cpu", weights_only=False)["bases"]

    print(f"[{model_id}] loading {n_docs} unseen DCLM docs (line >= 15000) ...", flush=True)
    docs = _load_unseen_docs(model_id, n_docs, seq_len, start_line=15_000)
    tok = AutoTokenizer.from_pretrained(model_id)

    print(f"[{model_id}] running teacher, Design 1, and Design 2 forward passes on {n_docs} unseen docs ...", flush=True)
    lm = AutoModelForCausalLM.from_pretrained(model_id, dtype=compute_dtype).to(device).eval().requires_grad_(False)
    adapter = ModelAdapter(model_id, lm, layers=att_layers)
    x_teacher, ropes = _collect_inputs(adapter, docs, None, None, device=device)
    ropes_dev = {l: (None if ropes[l][0] is None else ropes[l][0].to(device), None if ropes[l][1] is None else ropes[l][1].to(device)) for l in att_layers}
    x_full, _ = _collect_inputs(adapter, docs, st_full, ropes_dev, device=device)
    x_split, _ = _collect_inputs(adapter, docs, st_split, ropes_dev, device=device)
    del adapter, lm
    gc.collect()
    if device.type == "mps":
        torch.mps.empty_cache()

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
    conds = ("btga_rope_full", "btga_rope_split", "qk_ica_full", "qk_ica_split")

    for l in att_layers:
        sp = cache.specs[l]
        H, KV, HD, G, rot = sp.q_heads, sp.kv_heads, sp.head_dim, sp.gqa_groups, sp.rotary_dim
        ta = TeacherAttention(sp, cache.teacher_weights[l], compute_dtype=compute_dtype).to(device)
        mask = causal_mask(seq_len, device, sliding_window=sp.sliding_window)
        cos_d, sin_d = ropes_dev[l]

        # Build residual-space encoder rows & head-space projection mats for both full and split raw QK-ICA
        tw = cache.teacher_weights[l]
        Wq0 = tw["Wq"].double().view(H, HD, sp.d_model)
        Wk0 = tw["Wk"].double().view(KV, HD, sp.d_model)
        qg = torch.ones(H, HD, dtype=torch.float64) if tw["q_gain"] is None else tw["q_gain"].double()
        kg = torch.ones(KV, HD, dtype=torch.float64) if tw["k_gain"] is None else tw["k_gain"].double()

        # Full raw QK-ICA
        Wk_f_rows, Wq_f_rows, k_f_ranks, q_f_ranks = [], [], [], []
        Wk_f_proj = torch.zeros(KV, HD, HD, device=device)
        mu_k_f = torch.zeros(KV, HD, device=device)
        Wq_f_proj = torch.zeros(H, HD, HD, device=device)
        mu_q_f = torch.zeros(H, HD, device=device)
        for g in range(KV):
            pk = k_ica_full[(l, g)]
            M = (pk["s"].double() / pk["tau"].double())[:, None] * pk["W"].double()
            Wk_f_rows.append((M @ (kg[g][:, None] * Wk0[g])).float())
            Wk_f_proj[g], mu_k_f[g] = M.float().to(device), pk["mu"].float().to(device)
            k_f_ranks.append(int(pk["rank"]))
        for h in range(H):
            pq = q_ica_full[(l, h)]
            M = (pq["s"].double() / pq["tau"].double())[:, None] * pq["W"].double()
            Wq_f_rows.append((M @ (qg[h][:, None] * Wq0[h])).float())
            Wq_f_proj[h], mu_q_f[h] = M.float().to(device), pq["mu"].float().to(device)
            q_f_ranks.append(int(pq["rank"]))
        Wk_f_mat = torch.cat(Wk_f_rows, 0).to(device)
        Wq_f_mat = torch.cat(Wq_f_rows, 0).to(device)

        # Split raw QK-ICA (block-diagonal [rot | free])
        Wk_s_rows, Wq_s_rows = [], []
        k_s_live, q_s_live = [], []
        Wk_s_proj = torch.zeros(KV, HD, HD, device=device)
        mu_k_s = torch.zeros(KV, HD, device=device)
        Wq_s_proj = torch.zeros(H, HD, HD, device=device)
        mu_q_s = torch.zeros(H, HD, device=device)
        for g in range(KV):
            pkr, pkf = split_ica["k"]["rot"][(l, g)], split_ica["k"]["free"][(l, g)]
            Mr = (pkr["s"].double() / pkr["tau"].double())[:, None] * pkr["W"].double()
            Mf = (pkf["s"].double() / pkf["tau"].double())[:, None] * pkf["W"].double()
            Wk_s_rows.append(torch.cat([Mr @ (kg[g, :rot, None] * Wk0[g, :rot]), Mf @ (kg[g, rot:, None] * Wk0[g, rot:])], 0).float())
            Wk_s_proj[g, :rot, :rot] = Mr.float().to(device)
            Wk_s_proj[g, rot:, rot:] = Mf.float().to(device)
            mu_k_s[g, :rot], mu_k_s[g, rot:] = pkr["mu"].float().to(device), pkf["mu"].float().to(device)
            k_s_live.append(list(range(int(pkr["rank"]))) + list(range(rot, rot + int(pkf["rank"]))))
        for h in range(H):
            pqr, pqf = split_ica["q"]["rot"][(l, h)], split_ica["q"]["free"][(l, h)]
            Mr = (pqr["s"].double() / pqr["tau"].double())[:, None] * pqr["W"].double()
            Mf = (pqf["s"].double() / pqf["tau"].double())[:, None] * pqf["W"].double()
            Wq_s_rows.append(torch.cat([Mr @ (qg[h, :rot, None] * Wq0[h, :rot]), Mf @ (qg[h, rot:, None] * Wq0[h, rot:])], 0).float())
            Wq_s_proj[h, :rot, :rot] = Mr.float().to(device)
            Wq_s_proj[h, rot:, rot:] = Mf.float().to(device)
            mu_q_s[h, :rot], mu_q_s[h, rot:] = pqr["mu"].float().to(device), pqf["mu"].float().to(device)
            q_s_live.append(list(range(int(pqr["rank"]))) + list(range(rot, rot + int(pqf["rank"]))))
        Wk_s_mat = torch.cat(Wk_s_rows, 0).to(device)
        Wq_s_mat = torch.cat(Wq_s_rows, 0).to(device)

        # Sample units uniformly across all live channels per condition & side
        sampled: list[tuple[str, str, int, int]] = []
        for cond in conds:
            if cond == "qk_ica_full":
                k_pool = [(g, c) for g in range(KV) for c in range(k_f_ranks[g])]
                q_pool = [(h, c) for h in range(H) for c in range(q_f_ranks[h])]
            elif cond == "qk_ica_split":
                k_pool = [(g, c) for g in range(KV) for c in k_s_live[g]]
                q_pool = [(h, c) for h in range(H) for c in q_s_live[h]]
            else:
                k_pool = [(g, c) for g in range(KV) for c in range(HD)]
                q_pool = [(h, c) for h in range(H) for c in range(HD)]
            for g, c in rng.sample(k_pool, units_per_side_per_layer):
                sampled.append((cond, "KEY", g, c))
            for h, c in rng.sample(q_pool, units_per_side_per_layer):
                sampled.append((cond, "QUERY", h, c))

        # S/R lens reads
        lay = layout[l]
        parts = anatomy.layer_parts(model_id, l)
        g1 = None if parts.n1 is None else projections.norm_scale(model_id, lay, parts.n1, device)
        try:
            s2 = metric.s2(model_id, "in", l, device)
        except (OSError, RuntimeError, ValueError, KeyError, FileNotFoundError):
            from huggingface_hub import hf_hub_download

            sc_path = hf_hub_download(registry.homes(model_id)[0], f"{registry.stem(model_id)}/scale.pt")
            sig = torch.load(sc_path, weights_only=True, map_location="cpu")["in"][l].float()
            S_mat, L_mat, L_inv = metric.from_cov(torch.diag(sig.pow(2)), metric.norm_weight(model_id, "in", l))
            s2 = S_mat.to(device)
            s2._metric_pack = (L_mat.to(device), L_inv.to(device))
        J_in = J_in_all[l].to(device)
        K_in = K_in_all[l].to(device)
        G_mat = metric.read_metric(model_id, J_in, s2, HR_in_all[l].to(device))

        rows_list = []
        for cond, side, hi, ci in sampled:
            idx = hi * HD + ci
            if cond == "btga_rope_full":
                mat = st_full[l].k_proj if side == "KEY" else st_full[l].q_proj
            elif cond == "btga_rope_split":
                mat = st_split[l].k_proj if side == "KEY" else st_split[l].q_proj
            elif cond == "qk_ica_full":
                mat = Wk_f_mat if side == "KEY" else Wq_f_mat
            else:
                mat = Wk_s_mat if side == "KEY" else Wq_s_mat
            rows_list.append(mat[idx].detach().float())
        rows_t = torch.stack(rows_list, 0).to(device)
        cov = _scale_input_rows(rows_t, g1, model_id)
        cs = cov @ K_in
        cs_u = cs / cs.norm(dim=1, keepdim=True).clamp_min(1e-30)
        st_res = s_tops(cs_u, emb, (1,), top_k_tokens)["raw", 1][0].cpu()
        rr_ids = layer_reads(
            metric.to_vector(cov, G_mat).T, unembed, gamma, J_in,
            signs=(1,), k=top_k_tokens, kz=top_k_tokens, softcap=cap, centre=centre,
        )["ids"][1].cpu()
        s_reads = [" · ".join(tok_strs[int(i)] for i in st_res[r]) for r in range(len(sampled))]
        r_reads = [" · ".join(tok_strs[int(i)] for i in rr_ids[r]) for r in range(len(sampled))]

        n_u = len(sampled)
        T_eff = seq_len - skip
        u_acts = torch.zeros(n_u, n_docs, T_eff, dtype=torch.float32)
        u_ev_partner = torch.zeros(n_u, n_docs, T_eff, dtype=torch.int32)
        u_ev_weight = torch.zeros(n_u, n_docs, T_eff, dtype=torch.float32)

        def _record(
            idxs,
            u_b,
            v_b,
            A_b,
            b0,
            b1,
            *,
            sampled=sampled,
            u_acts=u_acts,
            u_ev_partner=u_ev_partner,
            u_ev_weight=u_ev_weight,
            G=G,
        ):
            A_no0 = A_b.clone()
            A_no0[:, :, :, 0] = -1.0
            for idx_u in idxs:
                _, side, hi, ci = sampled[idx_u]
                if side == "QUERY":
                    u_acts[idx_u, b0:b1] = u_b[:, hi, skip:, ci].cpu()
                    w_max, k_best = A_no0[:, hi, skip:, :].max(dim=-1)
                    u_ev_partner[idx_u, b0:b1] = k_best.int().cpu()
                    u_ev_weight[idx_u, b0:b1] = w_max.cpu()
                else:
                    u_acts[idx_u, b0:b1] = v_b[:, hi, skip:, ci].cpu()
                    A_grp = A_b[:, hi * G : (hi + 1) * G, :, skip:]
                    w_q, q_best = A_grp.max(dim=2)
                    w_best, g_best = w_q.max(dim=1)
                    q_win = q_best.gather(1, g_best.unsqueeze(1)).squeeze(1)
                    u_ev_partner[idx_u, b0:b1] = q_win.int().cpu()
                    u_ev_weight[idx_u, b0:b1] = w_best.cpu()

        idx_by = {c: [i for i, s in enumerate(sampled) if s[0] == c] for c in conds}

        for b0 in range(0, n_docs, 8):
            b1 = min(n_docs, b0 + 8)
            bs = b1 - b0

            for cname, st_map, x_map in (("btga_rope_full", st_full, x_full), ("btga_rope_split", st_split, x_split)):
                xb = x_map[l][b0:b1].to(device)
                u_b, v_b, q_b, k_b, _, _ = st_map[l].qk_parts(xb, cos_d, sin_d)
                lg = torch.matmul(q_b.view(bs, KV, G, seq_len, HD), k_b.unsqueeze(2).transpose(-1, -2)).reshape(bs, H, seq_len, seq_len) * sp.scaling
                A_b = lg.masked_fill(~mask, -1e9).softmax(dim=-1)
                _record(idx_by[cname], u_b, v_b, A_b, b0, b1)

            xt_b = x_teacher[l][b0:b1].to(device)
            lp_t, qh_t, kh_t = ta.attn_logp(xt_b, cos_d, sin_d, mask)
            A_t = lp_t.exp()
            zq_f = torch.einsum("bthd,hcd->bhtc", qh_t - mu_q_f[None, None], Wq_f_proj)
            zk_f = torch.einsum("btgd,gcd->bgtc", kh_t - mu_k_f[None, None], Wk_f_proj)
            _record(idx_by["qk_ica_full"], zq_f, zk_f, A_t, b0, b1)

            zq_s = torch.einsum("bthd,hcd->bhtc", qh_t - mu_q_s[None, None], Wq_s_proj)
            zk_s = torch.einsum("btgd,gcd->bgtc", kh_t - mu_k_s[None, None], Wk_s_proj)
            _record(idx_by["qk_ica_split"], zq_s, zk_s, A_t, b0, b1)

        for idx_u, (cond, side, hi, ci) in enumerate(sampled):
            act, part, ew = u_acts[idx_u], u_ev_partner[idx_u], u_ev_weight[idx_u]
            d_max, d_pos = act.max(dim=1)
            top6_d = d_max.topk(6).indices.tolist()
            peaks = [_fmt_ctx(tok, docs_lists[d], int(d_pos[d]) + skip, win=4, mark="⟪⟫") for d in top6_d]

            p95 = act.reshape(-1).quantile(0.95).item()
            d95_min, d95_pos = (act - p95).abs().min(dim=1)
            for d in top6_d:
                d95_min[d] = 1e9
            p95_d = d95_min.topk(3, largest=False).indices.tolist()
            mid95 = [_fmt_ctx(tok, docs_lists[d], int(d95_pos[d]) + skip, win=4, mark="⟪⟫") for d in p95_d]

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

            card_id = hashlib.sha256(f"{model_id}:{l}:{cond}:{side}:{hi}:{ci}:{seed}".encode()).hexdigest()[:6]
            text_lines = [
                f"### Card `{card_id}` | L{l} | {side}",
                f"- **S-lens:** `{s_reads[idx_u]}`",
                f"- **R-lens:** `{r_reads[idx_u]}`",
                "- **Top peaks:** " + " ; ".join(f"`{c}`" for c in peaks),
                "- **95th-pct firings:** " + " ; ".join(f"`{c}`" for c in mid95),
                "- **Top attn events (⟦Q⟧ → ⟪K⟫):** " + " ; ".join(events),
            ]
            block = "rot" if ci < rot else "free"
            cards.append({
                "card_id": card_id,
                "model_id": model_id,
                "layer": l,
                "side": side,
                "condition": cond,
                "head": hi,
                "channel": ci,
                "block": block,
                "card_md": "\n".join(text_lines),
            })

    rng.shuffle(cards)
    out_dir.mkdir(parents=True, exist_ok=True)
    batches = [cards[i : i + 36] for i in range(0, len(cards), 36)]
    key_data = [{k: c[k] for k in ("card_id", "model_id", "layer", "side", "condition", "head", "channel", "block")} for c in cards]
    (out_dir / "key_qwen3.5-2b_rope.json").write_text(json.dumps(key_data, indent=2) + "\n")
    for bi, batch in enumerate(batches):
        (out_dir / f"batch_qwen3.5-2b_rope_{bi}.md").write_text("\n\n".join(c["card_md"] for c in batch) + "\n")
    print(f"[{model_id}] wrote {len(cards)} blinded cards across {len(batches)} batches in {out_dir}", flush=True)
    return out_dir / "key_qwen3.5-2b_rope.json"


if __name__ == "__main__":
    generate_rope_blind_dataset()
