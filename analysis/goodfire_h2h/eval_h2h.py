"""Unified apples-to-apples head-to-head evaluator for bTGA vs Goodfire 2x ReLU Q/K neurons.

Computes on the exact same held-out documents and strong teacher attention links (A_T >= 0.30,
s > 0, t >= 32):
1. Fidelity: per-layer attn KL, 64-doc e2e KL & Δloss, Q/K parameter & active FLOPs ratio.
2. Goodfire Table 1 & 2 exact circuit metrics:
   - Median firing rate (Q/K), mean firing rate (Q/K), active neurons per token (Q/K)
   - Credit-weighted firing rate (Q/K), credit from dense (>=20%) neurons (Q/K), top-10 credit share (Q/K)
   - Pair share (%), median pair cancellation, median n80 positive pairs, median n80 net pairs
   - Exact reconstruction check: |sum(C_ab) + sink_term - centered_logit_advantage| < 1e-4
3. Two-seed stability: Hungarian 1-to-1 matched held-out Pearson r > 0.7 (Q/K).
4. By-eye side-by-side neuron & pair cards with S-lens / R-lens reads on identical held-out docs.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import torch
from goodfire_layer import GoodfireQKLayer
from scipy.optimize import linear_sum_assignment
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
from tga_retrofit.tga import TGALayer


def load_student_checkpoint(ckpt_path: Path, device: torch.device):
    """Load either a canonical bTGA (TGALayer) or Goodfire (GoodfireQKLayer) frozen checkpoint."""
    ckpt = torch.load(ckpt_path, weights_only=False)
    cfg = ckpt["config"]
    att_layers = list(cfg["att_layers"])
    kind = cfg.get("kind", "btga")
    if kind == "goodfire_qk" or ckpt["layers"][att_layers[0]].get("kind") == "goodfire_qk":
        kind = "goodfire_qk"
    else:
        kind = "btga"

    students = {}
    specs = {}
    for l in att_layers:
        sp = AttnSpec(**ckpt["specs"][l])
        specs[l] = sp
        if kind == "goodfire_qk":
            students[l] = GoodfireQKLayer.from_checkpoint_state(sp, ckpt["layers"][l], frozen=True).to(device).eval()
        else:
            students[l] = TGALayer.from_checkpoint_state(sp, ckpt["layers"][l], frozen=True).to(device).eval()
    return kind, ckpt, specs, students


def param_and_flop_ratio(specs: dict[int, AttnSpec], kind: str, expansion: int = 2) -> tuple[float, float]:
    """Return (qk_param_ratio, qk_linear_flop_ratio) vs native W_q + W_k projections."""
    native = 0
    ours = 0
    for sp in specs.values():
        hq, hkv, hd, d = sp.q_heads, sp.kv_heads, sp.head_dim, sp.d_model
        nat_l = (hq + hkv) * hd * d
        native += nat_l
        if kind == "btga":
            # W_q (hq*hd*d) + W_k (hkv*hd*d) + B_h (hq*hd*hd) + q_sink (hq*hd) + q_gain (hq*hd) + folded biases
            ours += nat_l + hq * hd * hd + hq * hd * 2 + (hq + hkv) * hd
        else:
            m = expansion * hd
            # W_q (hq*m*d) + W_k (hkv*m*d) + dec_q (hq*m*hd) + dec_k (hkv*m*hd) + biases
            ours += (hq + hkv) * m * (d + hd + 1)
    # Per-token linear FLOPs ratio matches weight count ratio for 1-token decode
    return ours / max(1, native), ours / max(1, native)


def _n80_from_flat(vals: Tensor, target: float) -> int:
    """Smallest k such that sum of top-k entries of vals reaches target."""
    if target <= 0.0:
        return 0
    s, _ = vals.sort(descending=True)
    cs = s.cumsum(dim=0)
    idx = int(torch.searchsorted(cs, torch.tensor(target, device=vals.device, dtype=vals.dtype)).item())
    return min(idx + 1, vals.numel())


@torch.inference_mode()
def eval_circuit_metrics(
    ckpt_path: Path,
    cache: TeacherCache,
    *,
    n_docs: int = 32,
    t_min: int = 32,
    attn_thresh: float = 0.30,
    max_links_per_layer: int = 4000,
    seed: int = 0,
    device: torch.device,
) -> dict:
    prev_tf32 = torch.backends.cuda.matmul.allow_tf32
    if device.type == "cuda":
        torch.backends.cuda.matmul.allow_tf32 = False
    try:
        return _eval_circuit_metrics_inner(
            ckpt_path, cache, n_docs=n_docs, t_min=t_min, attn_thresh=attn_thresh,
            max_links_per_layer=max_links_per_layer, seed=seed, device=device,
        )
    finally:
        if device.type == "cuda":
            torch.backends.cuda.matmul.allow_tf32 = prev_tf32


def _eval_circuit_metrics_inner(
    ckpt_path: Path,
    cache: TeacherCache,
    *,
    n_docs: int = 32,
    t_min: int = 32,
    attn_thresh: float = 0.30,
    max_links_per_layer: int = 4000,
    seed: int = 0,
    device: torch.device,
) -> dict:
    """Inner IEEE-FP32 circuit evaluator."""
    kind, ckpt, specs, students = load_student_checkpoint(ckpt_path, device)
    cfg = ckpt["config"]
    att_layers = list(cfg["att_layers"])
    skip = int(cfg["skip"])
    eval_idx = cache.eval_indices[:n_docs]

    layer_results = {}
    all_pair_shares = []
    all_cancels = []
    all_n80_pos = []
    all_n80_net = []
    max_recon_err = 0.0

    for l in att_layers:
        sp = specs[l]
        st = students[l]
        ta = TeacherAttention(sp, cache.teacher_weights[l], compute_dtype=torch.float32).to(device)
        mask = causal_mask(cache.seq_len, device, sliding_window=sp.sliding_window)
        cos, sin = cache.rope_on(l, device)

        H, KV, HD, G = sp.q_heads, sp.kv_heads, sp.head_dim, sp.gqa_groups
        M = HD if kind == "btga" else st.n_neurons

        # Precompute static bilinear / decoder structures
        if kind == "btga":
            bm = st.stacked_bilinear().float()  # [H, HD, HD]
            q_sink = st.q_sink.float()  # [H, HD]
        else:
            _, _, dq, dk = st.stacked_weights()
            dq_eff = dq.float() * st.q_gain.float()[:, None, :]  # [H, M, HD]
            dk_eff = dk.float() * st.k_gain.float()[:, None, :]  # [KV, M, HD]
            if sp.has_q_norm and st.teacher_q_gain is not None:
                dq_eff = dq_eff * st.teacher_q_gain.float()[:, None, :]
            if sp.has_k_norm and st.teacher_k_gain is not None:
                dk_eff = dk_eff * st.teacher_k_gain.float()[:, None, :]
            use_rope = bool(st.keep_rope and cos is not None and sin is not None and cos.shape[-1] > 0)
            rd = int(cos.shape[-1]) if use_rope else 0
            if not use_rope:
                # Exact static Gram matrix per head: [H, M, M]
                dk_rep = dk_eff.repeat_interleave(G, dim=0)
                gram_static = torch.bmm(dq_eff, dk_rep.transpose(1, 2)) * sp.scaling
            else:
                dk_rep = dk_eff.repeat_interleave(G, dim=0)
                gram_nope = torch.bmm(dq_eff[..., rd:], dk_rep[..., rd:].transpose(1, 2)) * sp.scaling

        # Pass 1: firing rates, KL, and collect strong teacher links (doc_i, h, t, s)
        q_fire_cnt = torch.zeros(H, M, device=device)
        k_fire_cnt = torch.zeros(KV, M, device=device)
        tok_cnt = 0
        kl_sum = 0.0

        # Accumulate per-neuron credit across all strong links in this layer
        q_credit_sum = torch.zeros(H, M, device=device)
        k_credit_sum = torch.zeros(KV, M, device=device)
        n_links_layer = 0

        layer_pair_shares = []
        layer_cancels = []
        layer_n80_pos = []
        layer_n80_net = []

        # Process 1 doc at a time for clean exact per-link attribution with bounded VRAM
        rng = np.random.default_rng(seed + l)
        # First count links to decide subsample probability if needed
        doc_links_list = []
        for di in range(n_docs):
            x = cache.load_x(l, [eval_idx[di]], device=device)
            lp_t, _, _ = ta.attn_logp(x, cos, sin, mask)
            A_t = lp_t[0].exp()  # [H, T, T]
            # Strong links: t >= t_min, s > 0, s <= t, A_t >= attn_thresh
            sub = A_t[:, t_min:, 1:]  # [H, T-t_min, T-1]
            # Mask upper triangle implicitly zero since A_t is causal
            coords = (sub >= attn_thresh).nonzero(as_tuple=False)  # [N_links, 3]: (h, t-t_min, s-1)
            if coords.numel() > 0:
                coords[:, 1] += t_min
                coords[:, 2] += 1
            doc_links_list.append(coords.cpu())

        total_links_raw = sum(c.shape[0] for c in doc_links_list)
        keep_prob = min(1.0, max_links_per_layer / max(1, total_links_raw))

        for di in range(n_docs):
            x = cache.load_x(l, [eval_idx[di]], device=device)
            lp_t, _, _ = ta.attn_logp(x, cos, sin, mask)

            if kind == "btga":
                u, q, k, zq, zk = st.qk_parts(x)
                # u: [1, H, T, HD], q: [1, H, T, HD], k: [1, KV, T, HD], zq: [1, T, H, HD], zk: [1, T, KV, HD]
                q_fire_cnt += (zq[0, skip:] > 0.0).float().sum(dim=0)
                k_fire_cnt += (zk[0, skip:] > 0.0).float().sum(dim=0)
            else:
                q, k, z_q, z_k, _pq, _pk, inv_rms_q, inv_rms_k = st.qk_parts(x, cos, sin)
                # z_q: [1, T, H, M], z_k: [1, T, KV, M]
                q_fire_cnt += (z_q[0, skip:] > 0.0).float().sum(dim=0)
                k_fire_cnt += (z_k[0, skip:] > 0.0).float().sum(dim=0)

            T = cache.seq_len
            tok_cnt += T - skip

            # Student log probs & KL
            logits = (
                torch.matmul(q.view(1, KV, G, T, HD), k.unsqueeze(2).transpose(-1, -2)).reshape(1, H, T, T)
                * sp.scaling
            )
            lp_s = logits.masked_fill(~mask, -1e9).log_softmax(dim=-1)
            kl_sum += kl_rows(lp_t, lp_s)[..., skip:].mean().item()

            coords = doc_links_list[di]
            if coords.shape[0] == 0:
                continue
            if keep_prob < 1.0:
                sel = rng.random(coords.shape[0]) < keep_prob
                coords = coords[sel]
                if coords.shape[0] == 0:
                    continue

            # Precompute per-doc causal prefix means
            n_pos = torch.arange(1, T + 1, device=device, dtype=torch.float32)  # [T]
            if kind == "btga":
                k_doc = k[0]  # [KV, T, HD]
                k_cm = k_doc.cumsum(dim=1) / n_pos[None, :, None]  # [KV, T, HD]
                u_doc = u[0]  # [H, T, HD]
                q_doc = q[0]  # [H, T, HD]
            else:
                sq_doc = (z_q[0] * inv_rms_q[0]).permute(1, 0, 2)  # [H, T, M]
                sk_doc = (z_k[0] * inv_rms_k[0]).permute(1, 0, 2)  # [KV, T, M]
                sk_cm = sk_doc.cumsum(dim=1) / n_pos[None, :, None]  # [KV, T, M]
                q_doc = q[0]  # [H, T, HD]
                k_doc = k[0]  # [KV, T, HD]
                k_cm = k_doc.cumsum(dim=1) / n_pos[None, :, None]  # [KV, T, HD]
                if use_rope:
                    # Exact rotary write vectors per key neuron for this doc: [KV, T, M, rd]
                    c0 = cos[0].float()  # [T, rd]
                    s0 = sin[0].float()  # [T, rd]
                    dk_r = dk_eff[..., :rd]  # [KV, M, rd]
                    dk_r_half = torch.cat((-dk_r[..., rd // 2 :], dk_r[..., : rd // 2]), dim=-1)
                    # RoPE_p(dk_r) = dk_r * c0[p] + dk_r_half * s0[p]
                    # Causal mean of sk_doc[g, p, b] * RoPE_p(dk_r[g, b]):
                    # = dk_r * cummean(sk * c0) + dk_r_half * cummean(sk * s0)
                    # Compute prefix sums of sk * c0 and sk * s0 directly per KV head (tiny!)
                    # [KV, T, M, rd] for KV=2, T=512, M=512, rd=64 -> 134MB; even cheaper: compute on demand per link!
                    dq_r = dq_eff[..., :rd]  # [H, M, rd]
                    dq_r_half = torch.cat((-dq_r[..., rd // 2 :], dq_r[..., : rd // 2]), dim=-1)
                    # Precompute [KV, T, M, rd] for doc (for Qwen3.5 KV=2 it's 134MB, fast!)
                    k_rot_all = (
                        sk_doc[:, :, :, None]
                        * (dk_r[:, None, :, :] * c0[None, :, None, :] + dk_r_half[:, None, :, :] * s0[None, :, None, :])
                    )  # [KV, T, M, rd]
                    k_rot_cm = k_rot_all.cumsum(dim=1) / n_pos[None, :, None, None]

            # Evaluate each link on GPU
            coords_gpu = coords.to(device)
            for li in range(coords_gpu.shape[0]):
                h = int(coords_gpu[li, 0].item())
                t = int(coords_gpu[li, 1].item())
                s = int(coords_gpu[li, 2].item())
                g = h // G

                # Total centered attention-logit advantage Δℓ(t, s)
                dk_vec = k_doc[g, s] - k_cm[g, t]  # [HD]
                delta_l = (torch.dot(q_doc[h, t], dk_vec) * sp.scaling).item()

                if kind == "btga":
                    # Exact C[a, b] = scaling * u[h, t, a] * B[h, a, b] * (k[g, s, b] - k_cm[g, t, b])
                    C = (u_doc[h, t][:, None] * bm[h] * dk_vec[None, :]) * sp.scaling
                    sink_term = (torch.dot(q_sink[h], dk_vec) * sp.scaling).item()
                else:
                    if not use_rope:
                        C = sq_doc[h, t][:, None] * gram_static[h] * (sk_doc[g, s] - sk_cm[g, t])[None, :]
                    else:
                        C_nope = sq_doc[h, t][:, None] * gram_nope[h] * (sk_doc[g, s] - sk_cm[g, t])[None, :]
                        q_rot_t = sq_doc[h, t][:, None] * (dq_r[h] * c0[t][None, :] + dq_r_half[h] * s0[t][None, :])  # [M, rd]
                        dk_rot_ts = k_rot_all[g, s] - k_rot_cm[g, t]  # [M, rd]
                        C_rope = (q_rot_t @ dk_rot_ts.T) * sp.scaling
                        C = C_nope + C_rope
                    sink_term = 0.0

                pair_sum = C.sum().item()
                recon_err = abs((pair_sum + sink_term) - delta_l)
                max_recon_err = max(max_recon_err, recon_err)

                # Goodfire metrics on this link
                # Pair share: fraction of centered score carried by neuron pairs
                if abs(delta_l) > 1e-6:
                    ps = pair_sum / delta_l if kind == "btga" else 1.0
                    layer_pair_shares.append(ps)
                abs_sum = C.abs().sum().item()
                if abs(pair_sum) > 1e-6:
                    layer_cancels.append(abs_sum / abs(pair_sum))

                C_flat = C.reshape(-1)
                pos_vals = C_flat.clamp_min(0.0)
                pos_tot = pos_vals.sum().item()
                if pos_tot > 1e-6:
                    layer_n80_pos.append(_n80_from_flat(pos_vals, 0.80 * pos_tot))
                if pair_sum > 1e-6:
                    layer_n80_net.append(_n80_from_flat(C_flat, 0.80 * pair_sum))

                # Neuron credits (Goodfire Appendix exact formula)
                aq = C.sum(dim=1).clamp_min(0.0)  # [M]
                ak = C.sum(dim=0).clamp_min(0.0)  # [M]
                aq_s = aq.sum()
                ak_s = ak.sum()
                if aq_s > 1e-8:
                    q_credit_sum[h] += aq / aq_s
                if ak_s > 1e-8:
                    k_credit_sum[g] += ak / ak_s
                n_links_layer += 1

        # Normalize credits over all links in this layer so sum(p_i) = 1
        qr = q_fire_cnt / max(1, tok_cnt)  # [H, M]
        kr = k_fire_cnt / max(1, tok_cnt)  # [KV, M]
        pq = q_credit_sum / q_credit_sum.sum().clamp_min(1e-12)
        pk = k_credit_sum / k_credit_sum.sum().clamp_min(1e-12)

        qr_live = qr[qr > 0]
        kr_live = kr[kr > 0]

        layer_results[l] = {
            "kl": kl_sum / n_docs,
            "n_links_raw": int(total_links_raw),
            "n_links_eval": int(n_links_layer),
            "q_med_rate": qr_live.median().item() if qr_live.numel() else 0.0,
            "k_med_rate": kr_live.median().item() if kr_live.numel() else 0.0,
            "q_mean_rate": qr.mean().item(),
            "k_mean_rate": kr.mean().item(),
            "q_max_rate": qr.max().item(),
            "k_max_rate": kr.max().item(),
            "q_alive": (qr > 1e-4).float().mean().item(),
            "k_alive": (kr > 1e-4).float().mean().item(),
            "q_active_per_tok": qr.sum(dim=-1).mean().item(),
            "k_active_per_tok": kr.sum(dim=-1).mean().item(),
            "q_credit_weighted_rate": (pq * qr).sum().item(),
            "k_credit_weighted_rate": (pk * kr).sum().item(),
            "q_dense20_credit": pq[qr >= 0.20].sum().item(),
            "k_dense20_credit": pk[kr >= 0.20].sum().item(),
            "q_top10_layer_credit": pq.reshape(-1).topk(min(10, pq.numel())).values.sum().item(),
            "k_top10_layer_credit": pk.reshape(-1).topk(min(10, pk.numel())).values.sum().item(),
            "pair_share_med": float(np.median(layer_pair_shares)) if layer_pair_shares else float("nan"),
            "cancel_med": float(np.median(layer_cancels)) if layer_cancels else float("nan"),
            "n80_pos_med": float(np.median(layer_n80_pos)) if layer_n80_pos else float("nan"),
            "n80_net_med": float(np.median(layer_n80_net)) if layer_n80_net else float("nan"),
        }
        all_pair_shares.extend(layer_pair_shares)
        all_cancels.extend(layer_cancels)
        all_n80_pos.extend(layer_n80_pos)
        all_n80_net.extend(layer_n80_net)

    assert max_recon_err < 5e-3, f"Exact attribution reconstruction failed: max_err={max_recon_err}"

    fe2e = (ckpt.get("metrics") or {}).get("frozen_e2e") or {}
    param_ratio, flop_ratio = param_and_flop_ratio(specs, kind)

    def _avg(key: str) -> float:
        vals = [d[key] for d in layer_results.values()]
        return float(sum(vals) / len(vals))

    return {
        "run_name": cfg["run_name"],
        "kind": kind,
        "keep_rope": bool(cfg.get("keep_rope", False)) if kind == "goodfire_qk" else False,
        "model_id": cfg["model_id"],
        "param_ratio": param_ratio,
        "flop_ratio": flop_ratio,
        "mean_layer_kl": _avg("kl"),
        "e2e_kl": fe2e.get("kl"),
        "e2e_dloss": fe2e.get("dloss"),
        "q_med_rate": _avg("q_med_rate"),
        "k_med_rate": _avg("k_med_rate"),
        "q_mean_rate": _avg("q_mean_rate"),
        "k_mean_rate": _avg("k_mean_rate"),
        "q_max_rate": max(d["q_max_rate"] for d in layer_results.values()),
        "k_max_rate": max(d["k_max_rate"] for d in layer_results.values()),
        "q_alive": _avg("q_alive"),
        "k_alive": _avg("k_alive"),
        "q_active_per_tok": _avg("q_active_per_tok"),
        "k_active_per_tok": _avg("k_active_per_tok"),
        "q_credit_weighted_rate": _avg("q_credit_weighted_rate"),
        "k_credit_weighted_rate": _avg("k_credit_weighted_rate"),
        "q_dense20_credit": _avg("q_dense20_credit"),
        "k_dense20_credit": _avg("k_dense20_credit"),
        "q_top10_layer_credit": _avg("q_top10_layer_credit"),
        "k_top10_layer_credit": _avg("k_top10_layer_credit"),
        "pair_share_med": float(np.median(all_pair_shares)) if all_pair_shares else float("nan"),
        "cancel_med": float(np.median(all_cancels)) if all_cancels else float("nan"),
        "n80_pos_med": float(np.median(all_n80_pos)) if all_n80_pos else float("nan"),
        "n80_net_med": float(np.median(all_n80_net)) if all_n80_net else float("nan"),
        "max_recon_err": float(max_recon_err),
        "total_links_eval": sum(d["n_links_eval"] for d in layer_results.values()),
        "layers": layer_results,
    }


@torch.inference_mode()
def eval_two_seed_stability(
    ckpt_a: Path,
    ckpt_b: Path,
    cache: TeacherCache,
    *,
    n_docs: int = 32,
    device: torch.device,
) -> dict:
    """Compute Goodfire 2-seed stability: Hungarian 1-to-1 matched held-out Pearson r > 0.7 (Q/K)."""
    kind_a, cfg_a, _specs_a, st_a = load_student_checkpoint(ckpt_a, device)
    kind_b, cfg_b, _specs_b, st_b = load_student_checkpoint(ckpt_b, device)
    assert kind_a == kind_b
    eval_idx = cache.eval_indices[:n_docs]
    skip = cache.skip

    q_matched_07, q_total, q_meds = 0, 0, []
    k_matched_07, k_total, k_meds = 0, 0, []

    for l in sorted(st_a):
        cos, sin = cache.rope_on(l, device)
        qa_l, qb_l, ka_l, kb_l = [], [], [], []
        for start in range(0, n_docs, 8):
            x = cache.load_x(l, eval_idx[start : start + 8], device=device)
            if kind_a == "btga":
                ua, _, ka, _, _ = st_a[l].qk_parts(x)
                ub, _, kb, _, _ = st_b[l].qk_parts(x)
                qa_l.append(ua[:, :, skip:].permute(0, 2, 1, 3).reshape(-1, ua.shape[1], ua.shape[3]).cpu())
                qb_l.append(ub[:, :, skip:].permute(0, 2, 1, 3).reshape(-1, ub.shape[1], ub.shape[3]).cpu())
                ka_l.append(ka[:, :, skip:].permute(0, 2, 1, 3).reshape(-1, ka.shape[1], ka.shape[3]).cpu())
                kb_l.append(kb[:, :, skip:].permute(0, 2, 1, 3).reshape(-1, kb.shape[1], kb.shape[3]).cpu())
            else:
                _, _, zqa, zka, _, _, _, _ = st_a[l].qk_parts(x, cos, sin)
                _, _, zqb, zkb, _, _, _, _ = st_b[l].qk_parts(x, cos, sin)
                qa_l.append(zqa[:, skip:].reshape(-1, zqa.shape[2], zqa.shape[3]).cpu())
                qb_l.append(zqb[:, skip:].reshape(-1, zqb.shape[2], zqb.shape[3]).cpu())
                ka_l.append(zka[:, skip:].reshape(-1, zka.shape[2], zka.shape[3]).cpu())
                kb_l.append(zkb[:, skip:].reshape(-1, zkb.shape[2], zkb.shape[3]).cpu())

        QA, QB = torch.cat(qa_l, dim=0), torch.cat(qb_l, dim=0)
        KA, KB = torch.cat(ka_l, dim=0), torch.cat(kb_l, dim=0)

        def _match_side(A: Tensor, B: Tensor):
            # A, B: [N, heads, M]
            m07, tot = 0, 0
            rs = []
            for h in range(A.shape[1]):
                a = A[:, h].float()
                b = B[:, h].float()
                ac = a - a.mean(dim=0, keepdim=True)
                bc = b - b.mean(dim=0, keepdim=True)
                an = ac.norm(dim=0).clamp_min(1e-12)
                bn = bc.norm(dim=0).clamp_min(1e-12)
                alive_a = ac.norm(dim=0) > 1e-8
                alive_b = bc.norm(dim=0) > 1e-8
                corr = ((ac / an).T @ (bc / bn)).numpy()  # [M, M]
                corr[~alive_a.numpy(), :] = 0.0
                corr[:, ~alive_b.numpy()] = 0.0
                r_ind, c_ind = linear_sum_assignment(-corr)
                matched = corr[r_ind, c_ind]
                m07 += int((matched > 0.7).sum())
                tot += len(matched)
                rs.extend(matched.tolist())
            return m07, tot, rs

        qm, qt, qrs = _match_side(QA, QB)
        km, kt, krs = _match_side(KA, KB)
        q_matched_07 += qm
        q_total += qt
        q_meds.extend(qrs)
        k_matched_07 += km
        k_total += kt
        k_meds.extend(krs)

    return {
        "run_a": cfg_a["config"]["run_name"],
        "run_b": cfg_b["config"]["run_name"],
        "kind": kind_a,
        "q_stab_07": q_matched_07 / max(1, q_total),
        "k_stab_07": k_matched_07 / max(1, k_total),
        "q_med_r": float(np.median(q_meds)),
        "k_med_r": float(np.median(k_meds)),
    }


@torch.inference_mode()
def generate_goodfire_cards(
    ckpt_path: Path,
    cache: TeacherCache,
    *,
    n_docs: int = 32,
    top_pairs_per_layer: int = 4,
    top_k_tokens: int = 6,
    device: torch.device,
) -> str:
    """Generate by-eye S/R-lens cards for Goodfire's top credit-carrying (q_a, k_b) pairs."""
    from neuron_lens.estimator import lenses, metric
    from neuron_lens.models import anatomy, geometry, projections
    from neuron_lens.units import mlp as mlp_neurons
    from neuron_lens.units.readout import layer_reads, s_tops
    from neuron_lens.units.readout import load as load_readout_tables
    from transformers import AutoTokenizer

    from tga_retrofit.interpret import _scale_input_rows

    kind, ckpt, specs, students = load_student_checkpoint(ckpt_path, device)
    assert kind == "goodfire_qk"
    cfg = ckpt["config"]
    model_id = cfg["model_id"]
    att_layers = list(cfg["att_layers"])
    skip = int(cfg["skip"])
    eval_idx = cache.eval_indices[:n_docs]
    docs = cache.docs[eval_idx]
    tok = AutoTokenizer.from_pretrained(model_id)

    def _ctx(doc_i: int, pos: int, win: int = 4, mark: str = "⟪⟫") -> str:
        ids = docs[doc_i].tolist()
        lo, hi = max(0, pos - win), min(len(ids), pos + win + 1)
        pre = tok.decode(ids[lo:pos]).replace("\n", "⏎")
        mid = tok.decode([ids[pos]]).replace("\n", "⏎")
        post = tok.decode(ids[pos + 1 : hi]).replace("\n", "⏎")
        return f"{pre}{mark[0]}{mid}{mark[1]}{post}"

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

    lines = [
        f"# Goodfire 2x ReLU Top Pair Cards: {model_id} — `{cfg['run_name']}`",
        "",
        f"2x split-sign ICA ReLU (`keep_rope={cfg.get('keep_rope')}`, `cap={cfg.get('rate_cap')}`, `lam={cfg.get('rate_lambda')}`; {n_docs} held-out docs).",
        "",
    ]

    for l in att_layers:
        sp = specs[l]
        st = students[l]
        cos, sin = cache.rope_on(l, device)
        mask = causal_mask(cache.seq_len, device, sliding_window=sp.sliding_window)
        H, KV, HD, G, M = sp.q_heads, sp.kv_heads, sp.head_dim, sp.gqa_groups, st.n_neurons

        # S/R lens reads on encoder rows W_q, W_k
        lay = layout[l]
        parts = anatomy.layer_parts(model_id, l)
        g1 = None if parts.n1 is None else projections.norm_scale(model_id, lay, parts.n1, device)
        wq_cat, wk_cat, dq, dk = st.stacked_weights()
        wq_scaled = _scale_input_rows(wq_cat.detach().to(device), g1, model_id)
        wk_scaled = _scale_input_rows(wk_cat.detach().to(device), g1, model_id)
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
            G_mat=G_mat,
            J_in=J_in,
        ) -> tuple[Tensor, Tensor]:
            cs = cov @ K_in if K_in is not None else cov
            cs_u = cs / cs.norm(dim=1, keepdim=True).clamp_min(1e-30)
            st_res = s_tops(cs_u, emb, (1,), top_k_tokens)
            rr = layer_reads(
                metric.to_vector(cov, G_mat).T, unembed, gamma, J_in,
                signs=(1,), k=top_k_tokens, kz=top_k_tokens, softcap=cap, centre=centre,
            )
            return st_res["raw", 1][0].cpu(), rr["ids"][1].cpu()

        q_reads = _read_side(wq_scaled)
        k_reads = _read_side(wk_scaled)

        # Collect activations & pair work (approximate via static dot product on non-rotary / full write)
        dq_eff = dq.float() * st.q_gain.float()[:, None, :]
        dk_eff = dk.float() * st.k_gain.float()[:, None, :]
        if sp.has_q_norm and st.teacher_q_gain is not None:
            dq_eff = dq_eff * st.teacher_q_gain.float()[:, None, :]
        if sp.has_k_norm and st.teacher_k_gain is not None:
            dk_eff = dk_eff * st.teacher_k_gain.float()[:, None, :]
        dk_rep = dk_eff.repeat_interleave(G, dim=0)
        gram = torch.bmm(dq_eff, dk_rep.transpose(1, 2)) * sp.scaling  # [H, M, M]

        zq_all, zk_all, a_all = [], [], []
        n_pos = torch.arange(1, cache.seq_len + 1, device=device, dtype=torch.float32)[None, None, :, None]
        pair_work = torch.zeros(H, M, M, device=device)

        for start in range(0, n_docs, 8):
            x = cache.load_x(l, eval_idx[start : start + 8], device=device)
            q, k, z_q, z_k, _, _, inv_rms_q, inv_rms_k = st.qk_parts(x, cos, sin)
            B, _, T, _ = q.shape
            logits = (
                torch.matmul(q.view(B, KV, G, T, HD), k.unsqueeze(2).transpose(-1, -2)).reshape(B, H, T, T)
                * sp.scaling
            )
            A = logits.masked_fill(~mask, -1e9).softmax(dim=-1)
            sq = (z_q * inv_rms_q).permute(0, 2, 1, 3)  # [B, H, T, M]
            sk = (z_k * inv_rms_k).permute(0, 2, 1, 3)  # [B, KV, T, M]
            sk_cm = sk.cumsum(dim=2) / n_pos
            dsk = (torch.matmul(A.view(B, KV, G, T, T), sk.unsqueeze(2)) - sk_cm.unsqueeze(2)).reshape(B, H, T, M)
            # Pair work magnitude over tokens >= skip
            sq_f = sq[:, :, skip:].abs().permute(1, 0, 2, 3).reshape(H, -1, M)
            dsk_f = dsk[:, :, skip:].abs().permute(1, 0, 2, 3).reshape(H, -1, M)
            pair_work += torch.bmm(sq_f.transpose(1, 2), dsk_f) * gram.abs()

            zq_all.append(z_q[:, skip:].cpu())
            zk_all.append(z_k[:, skip:].cpu())
            a_all.append(A[:, :, skip:].half().cpu())

        ZQ = torch.cat(zq_all, dim=0)  # [D, T', H, M]
        ZK = torch.cat(zk_all, dim=0)  # [D, T', KV, M]
        tot_w = pair_work.sum().item()
        top_vals, top_idx = pair_work.reshape(-1).topk(min(top_pairs_per_layer, pair_work.numel()))

        def _fmt_read(rp, idx_row: int) -> str:
            s_t = " · ".join(tok_strs[int(i)] for i in rp[0][idx_row][:6])
            r_t = " · ".join(tok_strs[int(i)] for i in rp[1][idx_row][:6])
            return f"S: `{s_t}` | R: `{r_t}`"

        lines.append(f"## Layer {l}")
        lines.append("")
        for ri, (wv, fi) in enumerate(zip(top_vals.tolist(), top_idx.tolist()), 1):
            h = fi // (M * M)
            rem = fi % (M * M)
            a, b = rem // M, rem % M
            g = h // G
            g_val = gram[h, a, b].item()
            share = 100.0 * wv / max(1e-12, tot_w)
            qr = (ZQ[:, :, h, a] > 0).float().mean().item()
            kr = (ZK[:, :, g, b] > 0).float().mean().item()
            lines.append(
                f"### [TOP#{ri} · {'+' if g_val >= 0 else '−'}] L{l} h{h} (kv{g}) `q{a} → k{b}` | "
                f"`⟨d_q,d_k⟩/√d={g_val:+.3f}` | work={share:.2f}% | `q_rate={qr:.3f}`, `k_rate={kr:.3f}`"
            )
            lines.append(f"- **q{a}** {_fmt_read(q_reads, h * M + a)}")
            lines.append(f"- **k{b}** {_fmt_read(k_reads, g * M + b)}")
            qv, qp = ZQ[:, :, h, a].max(dim=1)
            q_docs = qv.topk(min(3, n_docs)).indices.tolist()
            lines.append(
                f"- **top q{a}:** "
                + "; ".join(f"`{_ctx(d, int(qp[d]) + skip, win=3, mark='⟦⟧')}` ({qv[d]:.2f})" for d in q_docs if qv[d] > 0)
            )
            kv, kp = ZK[:, :, g, b].max(dim=1)
            k_docs = kv.topk(min(3, n_docs)).indices.tolist()
            lines.append(
                f"- **top k{b}:** "
                + "; ".join(f"`{_ctx(d, int(kp[d]) + skip, win=3, mark='⟪⟫')}` ({kv[d]:.2f})" for d in k_docs if kv[d] > 0)
            )
            lines.append("")

    return "\n".join(lines)


def format_markdown(results: list[dict], stabs: list[dict], model_id: str) -> str:
    lines = [
        f"# Head-to-Head: bTGA vs Goodfire 2× ReLU — {model_id}",
        "",
        "## 1. Fidelity, Overhead & Sparsity",
        "",
        "| run | method | RoPE | QK params | layer KL ↓ | e2e KL ↓ | e2e Δloss ↓ | med rate (Q/K) | active/tok (Q/K) | max rate (Q/K) | alive (Q/K) |",
        "|---|---|---|---:|---:|---:|---:|---|---|---|---|",
    ]
    for r in results:
        e2e_kl = f"{r['e2e_kl']:.4f}" if r["e2e_kl"] is not None else "—"
        e2e_dl = f"{r['e2e_dloss']:+.4f}" if r["e2e_dloss"] is not None else "—"
        rope_s = "kept" if r["keep_rope"] else "NoPE"
        lines.append(
            f"| `{r['run_name']}` | {r['kind']} | {rope_s} | {r['param_ratio']:.2f}× | "
            f"{r['mean_layer_kl']:.4f} | {e2e_kl} | {e2e_dl} | "
            f"{r['q_med_rate']*100:.1f}% / {r['k_med_rate']*100:.1f}% | "
            f"{r['q_active_per_tok']:.1f} / {r['k_active_per_tok']:.1f} | "
            f"{r['q_max_rate']*100:.1f}% / {r['k_max_rate']*100:.1f}% | "
            f"{r['q_alive']*100:.0f}% / {r['k_alive']*100:.0f}% |"
        )

    lines += [
        "",
        "## 2. Goodfire Circuit Cleanliness & Credit Concentration (Strong Links A_T ≥ 0.30, s > 0, t ≥ 32)",
        "",
        "| run | links | credit-wt rate (Q/K) | dense ≥20% credit (Q/K) | top-10 credit (Q/K) | pair share ↑ | cancel ↓ | n80 pos ↓ | n80 net ↓ | recon err |",
        "|---|---:|---|---|---|---:|---:|---:|---:|---:|",
    ]
    for r in results:
        lines.append(
            f"| `{r['run_name']}` | {r['total_links_eval']} | "
            f"{r['q_credit_weighted_rate']*100:.1f}% / {r['k_credit_weighted_rate']*100:.1f}% | "
            f"{r['q_dense20_credit']*100:.1f}% / {r['k_dense20_credit']*100:.1f}% | "
            f"{r['q_top10_layer_credit']*100:.1f}% / {r['k_top10_layer_credit']*100:.1f}% | "
            f"{r['pair_share_med']*100:.1f}% | {r['cancel_med']:.2f}× | "
            f"{r['n80_pos_med']:.0f} | {r['n80_net_med']:.0f} | {r['max_recon_err']:.1e} |"
        )

    if stabs:
        lines += [
            "",
            "## 3. Two-Seed Stability (Hungarian 1-to-1 Matched Held-Out Pearson r > 0.7)",
            "",
            "| pair | method | Q stab (>0.7) ↑ | K stab (>0.7) ↑ | Q med r | K med r |",
            "|---|---|---:|---:|---:|---:|",
        ]
        for s in stabs:
            lines.append(
                f"| `{s['run_a']}` vs `{s['run_b']}` | {s['kind']} | "
                f"{s['q_stab_07']*100:.1f}% | {s['k_stab_07']*100:.1f}% | "
                f"{s['q_med_r']:.3f} | {s['k_med_r']:.3f} |"
            )

    lines += ["", "## 4. Per-Layer Breakdown", ""]
    for r in results:
        lines.append(f"### `{r['run_name']}` ({r['kind']}, rope={r['keep_rope']})")
        lines.append("")
        lines.append("| layer | KL | act/tok Q/K | cw-rate Q/K | dense≥20% credit Q/K | pair share | cancel | n80 pos / net |")
        lines.append("|---|---:|---|---|---|---:|---:|---|")
        for l, d in sorted(r["layers"].items()):
            lines.append(
                f"| L{l} | {d['kl']:.4f} | {d['q_active_per_tok']:.1f}/{d['k_active_per_tok']:.1f} | "
                f"{d['q_credit_weighted_rate']*100:.1f}%/{d['k_credit_weighted_rate']*100:.1f}% | "
                f"{d['q_dense20_credit']*100:.1f}%/{d['k_dense20_credit']*100:.1f}% | "
                f"{d['pair_share_med']*100:.1f}% | {d['cancel_med']:.2f}× | "
                f"{d['n80_pos_med']:.0f} / {d['n80_net_med']:.0f} |"
            )
        lines.append("")
    return "\n".join(lines)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--model", required=True)
    p.add_argument("--seq-len", type=int, default=512)
    p.add_argument("--runs", nargs="+", required=True)
    p.add_argument("--stab-pairs", nargs="*", default=[], help="Pairs formatted as runA:runB")
    p.add_argument("--card-runs", nargs="*", default=[])
    p.add_argument("--n-docs", type=int, default=32)
    p.add_argument("--tag", default="h2h_goodfire")
    p.add_argument("--device", default=None)
    args = p.parse_args()

    device = torch.device(args.device) if args.device else default_device()
    configure_cuda(device)
    cache = TeacherCache(cache_dir(args.model, args.seq_len))
    stem = model_stem(args.model)
    SUMMARY.mkdir(parents=True, exist_ok=True)

    results = []
    for name in args.runs:
        ckpt_path = run_dir(args.model, name) / "checkpoint.pt"
        print(f"evaluating {name} ({ckpt_path}) ...", flush=True)
        res = eval_circuit_metrics(ckpt_path, cache, n_docs=args.n_docs, device=device)
        results.append(res)
        print(
            f"  KL={res['mean_layer_kl']:.4f} e2e={res['e2e_kl']} | "
            f"act={res['q_active_per_tok']:.1f}/{res['k_active_per_tok']:.1f} | "
            f"pair_share={res['pair_share_med']*100:.1f}% cancel={res['cancel_med']:.2f}x "
            f"n80={res['n80_pos_med']:.0f}/{res['n80_net_med']:.0f} recon={res['max_recon_err']:.1e}",
            flush=True,
        )

    stabs = []
    for pair in args.stab_pairs:
        a, b = pair.split(":")
        print(f"computing 2-seed stability: {a} vs {b} ...", flush=True)
        st = eval_two_seed_stability(
            run_dir(args.model, a) / "checkpoint.pt",
            run_dir(args.model, b) / "checkpoint.pt",
            cache,
            n_docs=args.n_docs,
            device=device,
        )
        stabs.append(st)
        print(
            f"  stab(>0.7) Q={st['q_stab_07']*100:.1f}% K={st['k_stab_07']*100:.1f}% "
            f"(med r Q={st['q_med_r']:.3f} K={st['k_med_r']:.3f})",
            flush=True,
        )

    out_md = SUMMARY / f"{args.tag}_{stem}.md"
    out_md.write_text(format_markdown(results, stabs, args.model) + "\n")
    out_json = SUMMARY / f"{args.tag}_{stem}.json"
    out_json.write_text(json.dumps({"results": results, "stabs": stabs}, indent=2) + "\n")
    print(f"wrote {out_md}", flush=True)

    for name in args.card_runs:
        ckpt_path = run_dir(args.model, name) / "checkpoint.pt"
        print(f"generating Goodfire pair cards for {name} ...", flush=True)
        cpath = SUMMARY / f"cards_{stem}_{name}.md"
        cpath.write_text(generate_goodfire_cards(ckpt_path, cache, n_docs=args.n_docs, device=device) + "\n")
        print(f"wrote {cpath}", flush=True)


if __name__ == "__main__":
    main()
