"""Mechanistic geometry, escape, and by-eye edge-card audit for retrofitted bGDN checkpoints."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import torch
import torch.nn.functional as F
from torch import Tensor
from transformers import AutoModelForCausalLM, AutoTokenizer

from tga_retrofit.adapter import configure_cuda, default_device, default_dtype

from .bgdn import BilinearGDNWrapper, QK_NORM_EPS, extract_bgdn_state, install_bgdn, l2norm, load_bgdn_state
from .train import eval_ce_and_kl


def _kurtosis(x: Tensor) -> Tensor:
    """Excess kurtosis along dim 0 for ``x`` ``[N, ...]``."""
    xf = x.float()
    xc = xf - xf.mean(dim=0, keepdim=True)
    v = xc.pow(2).mean(dim=0).clamp_min(1e-12)
    return xc.pow(4).mean(dim=0) / v.pow(2) - 3.0


def _pr_l2(x: Tensor, dim: int = -1) -> Tensor:
    """L2 participation ratio ``(sum x^2)^2 / sum x^4`` along ``dim``."""
    x2 = x.float().pow(2)
    num = x2.sum(dim=dim).pow(2)
    den = x2.pow(2).sum(dim=dim).clamp_min(1e-12)
    return num / den


def _haar_orth_mats(n_heads: int, dim: int, seed: int, device: torch.device) -> Tensor:
    g = torch.Generator(device="cpu").manual_seed(seed)
    a = torch.randn(n_heads, dim, dim, generator=g, dtype=torch.float32)
    q, r = torch.linalg.qr(a)
    d = torch.sign(torch.diagonal(r, dim1=-2, dim2=-1))
    d = torch.where(d == 0, torch.ones_like(d), d)
    return (q * d.unsqueeze(-2)).to(device)


@torch.inference_mode()
def _lobe_cut_ce(
    model: torch.nn.Module,
    wrappers: dict[int, BilinearGDNWrapper],
    docs: Tensor,
    *,
    cut_q: bool,
    cut_k: bool,
    batch_size: int = 8,
    device: torch.device,
) -> float:
    """Held-out CE when replacing SiLU with ReLU on GDN Q and/or K convolutions without retraining."""
    try:
        for w in wrappers.values():
            w._lobe_cut_q = cut_q
            w._lobe_cut_k = cut_k
        res = eval_ce_and_kl(model, docs, batch_size=batch_size, device=device)
        return float(res["ce"])
    finally:
        for w in wrappers.values():
            w._lobe_cut_q = False
            w._lobe_cut_k = False


@torch.inference_mode()
def audit_one(
    model: torch.nn.Module,
    wrappers: dict[int, BilinearGDNWrapper],
    init_state: dict[int, dict[str, Tensor]],
    val_dclm: Tensor,
    val_code: Tensor,
    *,
    n_act_docs: int = 32,
    skip: int = 16,
    batch_size: int = 8,
    device: torch.device,
    base_kl_logp: list[Tensor] | None = None,
    n_kl_docs: int = 64,
) -> tuple[dict, dict[int, dict[str, Tensor]]]:
    """Run full fidelity, geometry, escape, and B_h diagnostics; return (metrics, captured_tensors_cpu)."""
    model.eval()
    vd = eval_ce_and_kl(model, val_dclm, batch_size=batch_size, device=device)
    vc = eval_ce_and_kl(model, val_code, batch_size=batch_size, device=device)
    kl_val = 0.0
    if base_kl_logp is not None:
        vk = eval_ce_and_kl(
            model, val_dclm[:n_kl_docs], batch_size=batch_size, device=device, base_logp=base_kl_logp
        )
        kl_val = float(vk["kl_vs_base"])

    # Lobe-cut CE on 32 docs
    cut_docs = val_dclm[:n_act_docs]
    ce_cut_base = float(eval_ce_and_kl(model, cut_docs, batch_size=batch_size, device=device)["ce"])
    ce_cut_q = _lobe_cut_ce(model, wrappers, cut_docs, cut_q=True, cut_k=False, batch_size=batch_size, device=device)
    ce_cut_k = _lobe_cut_ce(model, wrappers, cut_docs, cut_q=False, cut_k=True, batch_size=batch_size, device=device)
    ce_cut_both = _lobe_cut_ce(model, wrappers, cut_docs, cut_q=True, cut_k=True, batch_size=batch_size, device=device)

    # Capture Q/K/q_routed activations across n_act_docs
    act_docs = val_dclm[:n_act_docs]
    gdn_layers = sorted(wrappers)
    buf: dict[int, dict[str, list[Tensor]]] = {
        l: {"q_norm": [], "k_norm": [], "q_routed": []} for l in gdn_layers
    }

    def _capture(layer_idx, q_raw, k_raw, q_norm, k_norm, q_routed, v, beta, g):
        # Keep [B, T_skip:, H, K] in fp16 on CPU to keep VRAM light
        buf[layer_idx]["q_norm"].append(q_norm[:, skip:].to(torch.float16).cpu())
        buf[layer_idx]["k_norm"].append(k_norm[:, skip:].to(torch.float16).cpu())
        buf[layer_idx]["q_routed"].append(q_routed[:, skip:].to(torch.float16).cpu())

    for w in wrappers.values():
        w._capture_fn = _capture
    try:
        for start in range(0, len(act_docs), batch_size):
            ids = act_docs[start : start + batch_size].to(device=device, dtype=torch.long)
            model.model(input_ids=ids, use_cache=False)
    finally:
        for w in wrappers.values():
            w._capture_fn = None

    layer_metrics: dict[int, dict] = {}
    captured_out: dict[int, dict[str, Tensor]] = {}

    for l in gdn_layers:
        qn = torch.cat(buf[l]["q_norm"], dim=0)  # [N_doc, T', H, K]
        kn = torch.cat(buf[l]["k_norm"], dim=0)
        qr = torch.cat(buf[l]["q_routed"], dim=0)
        captured_out[l] = {"q_norm": qn, "k_norm": kn, "q_routed": qr}

        N_doc, Tp, H, K = qn.shape
        # Move one layer at a time to GPU for fast stats
        q_g = qn.reshape(-1, H, K).to(device=device, dtype=torch.float32)
        k_g = kn.reshape(-1, H, K).to(device=device, dtype=torch.float32)
        qr_g = qr.reshape(-1, H, K).to(device=device, dtype=torch.float32)

        q_kurt = _kurtosis(q_g)  # [H, K]
        k_kurt = _kurtosis(k_g)
        qr_kurt = _kurtosis(qr_g)

        # Random orthogonal rotation control (fixed seed per layer)
        R = _haar_orth_mats(H, K, seed=1000 + l, device=device)
        q_rot = torch.einsum("nhd,hde->nhe", q_g, R)
        k_rot = torch.einsum("nhd,hde->nhe", k_g, R)
        q_rot_kurt = _kurtosis(q_rot)
        k_rot_kurt = _kurtosis(k_rot)

        q_pos_rate = (q_g > 0).float().mean().item()
        k_pos_rate = (k_g > 0).float().mean().item()
        q_pos_e = (q_g.clamp_min(0).pow(2).sum() / q_g.pow(2).sum().clamp_min(1e-12)).item()
        k_pos_e = (k_g.clamp_min(0).pow(2).sum() / k_g.pow(2).sum().clamp_min(1e-12)).item()

        q_pr = _pr_l2(q_g, dim=-1).mean().item()
        k_pr = _pr_l2(k_g, dim=-1).mean().item()
        qr_pr = _pr_l2(qr_g, dim=-1).mean().item()
        qr_norm_ratio = (qr_g.norm(dim=-1) / q_g.norm(dim=-1).clamp_min(1e-12)).mean().item()

        # Channel-wise cosine between q_norm and k_norm across tokens (at same t, and t vs t-1)
        qk_cos_same = F.cosine_similarity(q_g, k_g, dim=0)  # [H, K]
        qr_k_cos_same = F.cosine_similarity(qr_g, k_g, dim=0)

        # Adjacent-token dot concentration: top-5 of 128 channels share of |q_routed[t] * k[t-1]|
        qr_t = qr[:, 1:].reshape(-1, H, K).to(device=device, dtype=torch.float32)
        k_tm1 = kn[:, :-1].reshape(-1, H, K).to(device=device, dtype=torch.float32)
        prod = (qr_t * k_tm1).abs()
        top5 = prod.topk(5, dim=-1).values.sum(dim=-1) / prod.sum(dim=-1).clamp_min(1e-12)
        top5_dot = top5.mean().item()

        # Weight drift from pretrained Olmicro
        w = wrappers[l]
        wq = w.orig.q_proj.weight.detach().float().cpu()
        wk = w.orig.k_proj.weight.detach().float().cpu()
        wq0 = init_state[l]["q_proj"]
        wk0 = init_state[l]["k_proj"]
        cos_wq_rows = F.cosine_similarity(wq, wq0, dim=-1).median().item()
        cos_wk_rows = F.cosine_similarity(wk, wk0, dim=-1).median().item()
        rel_dwq = ((wq - wq0).norm() / wq0.norm().clamp_min(1e-12)).item()
        rel_dwk = ((wk - wk0).norm() / wk0.norm().clamp_min(1e-12)).item()

        lm_entry: dict[str, float] = {
            "q_kurt_med": q_kurt.median().item(),
            "q_kurt_p90": q_kurt.quantile(0.9).item(),
            "q_rot_kurt_med": q_rot_kurt.median().item(),
            "k_kurt_med": k_kurt.median().item(),
            "k_kurt_p90": k_kurt.quantile(0.9).item(),
            "k_rot_kurt_med": k_rot_kurt.median().item(),
            "qr_kurt_med": qr_kurt.median().item(),
            "q_pos_rate": q_pos_rate,
            "k_pos_rate": k_pos_rate,
            "q_pos_E": q_pos_e,
            "k_pos_E": k_pos_e,
            "q_PR": q_pr,
            "k_PR": k_pr,
            "qr_PR": qr_pr,
            "qr_norm_ratio": qr_norm_ratio,
            "cos_qk_med": qk_cos_same.median().item(),
            "cos_qrk_med": qr_k_cos_same.median().item(),
            "top5_dot": top5_dot,
            "cos_wq_row_med": cos_wq_rows,
            "cos_wk_row_med": cos_wk_rows,
            "rel_dWq": rel_dwq,
            "rel_dWk": rel_dwk,
        }

        B_stack = w.stacked_bilinear()
        if B_stack is not None:
            Bf = B_stack.detach().float().to(device)
            eye = torch.eye(K, device=device, dtype=torch.float32)
            norm_b = Bf.norm(dim=(-2, -1)).clamp_min(1e-12)
            diag = Bf.diagonal(dim1=-2, dim2=-1)
            cos_bi = (diag.sum(dim=-1) / (norm_b * math.sqrt(K))).mean().item()
            diag_e = (diag.square().sum(dim=-1) / norm_b.square()).mean().item()
            off = Bf * (1.0 - eye)
            off_max = off.abs().max().item()
            neg_e = (Bf.clamp_max(0).square().sum(dim=(-2, -1)) / norm_b.square()).mean().item()
            row_pr = _pr_l2(Bf, dim=-1).mean().item()
            col_pr = _pr_l2(Bf, dim=-2).mean().item()
            sv = torch.linalg.svdvals(Bf)
            sv_pr = _pr_l2(sv, dim=-1).mean().item()

            # Escape diagnostic: does B_h kill E[q_norm]?
            mean_q = q_g.mean(dim=0)  # [H, K]
            mean_q_routed = torch.bmm(mean_q.unsqueeze(1), Bf).squeeze(1)
            mean_u_surv = (
                mean_q_routed.norm(dim=-1) / mean_q.norm(dim=-1).clamp_min(1e-12)
            ).mean().item()

            # Bilinear work decomposition on adjacent-token (q_t, k_{t-1})
            q_abs = qn[:, 1:].reshape(-1, H, K).to(device=device, dtype=torch.float32).abs().permute(1, 0, 2)  # [H, N, K]
            k_abs = kn[:, :-1].reshape(-1, H, K).to(device=device, dtype=torch.float32).abs().permute(1, 0, 2)
            edge_work = torch.bmm(q_abs.transpose(1, 2), k_abs) * Bf.abs() / q_abs.shape[1]  # [H, K, K]
            tot_w = edge_work.sum().clamp_min(1e-12)
            diag_w = edge_work.diagonal(dim1=-2, dim2=-1).sum() / tot_w
            neg_w = (edge_work * (Bf < 0).float()).sum() / tot_w

            lm_entry.update(
                {
                    "cos_B_I": cos_bi,
                    "diag_E": diag_e,
                    "off_E": 1.0 - diag_e,
                    "diag_mean": diag.mean().item(),
                    "diag_std": diag.std().item(),
                    "diag_min": diag.min().item(),
                    "diag_max": diag.max().item(),
                    "off_rms": off.square().sum().div(H * K * (K - 1)).sqrt().item(),
                    "off_max": off_max,
                    "neg_B_E": neg_e,
                    "row_PR": row_pr,
                    "col_PR": col_pr,
                    "sv_PR": sv_pr,
                    "mean_u_surv": mean_u_surv,
                    "diag_work": diag_w.item(),
                    "neg_B_work": neg_w.item(),
                }
            )
            captured_out[l]["edge_work"] = edge_work.cpu()
            captured_out[l]["B_h"] = Bf.cpu()

        layer_metrics[l] = lm_entry

    # Aggregate means across all 12 GDN layers
    keys = list(layer_metrics[gdn_layers[0]].keys())
    pooled = {k: sum(layer_metrics[l][k] for l in gdn_layers) / len(gdn_layers) for k in keys}

    # Surgical B_h decomposition: diag-only vs I + offdiag-only (for bilinear checkpoints)
    b_decomp: dict[str, float] | None = None
    if wrappers[gdn_layers[0]].qk_bilinear is not None:
        saved_b = {l: [p.detach().clone() for p in wrappers[l].qk_bilinear] for l in gdn_layers}
        try:
            # 1) Diagonal-only: keep diag(B_h), zero off-diagonal
            for l in gdn_layers:
                for p in wrappers[l].qk_bilinear:
                    p.copy_(torch.diag(torch.diag(p)))
            vd_diag = eval_ce_and_kl(model, val_dclm, batch_size=batch_size, device=device)
            vc_diag = eval_ce_and_kl(model, val_code, batch_size=batch_size, device=device)

            # 2) Off-diagonal only: reset diag(B_h) = 1.0, keep off-diagonal
            for l in gdn_layers:
                for h, p in enumerate(wrappers[l].qk_bilinear):
                    b_orig = saved_b[l][h].clone()
                    b_orig.fill_diagonal_(1.0)
                    p.copy_(b_orig)
            vd_off = eval_ce_and_kl(model, val_dclm, batch_size=batch_size, device=device)
            vc_off = eval_ce_and_kl(model, val_code, batch_size=batch_size, device=device)

            # 3) Positive-B only (zero negative entries)
            for l in gdn_layers:
                for h, p in enumerate(wrappers[l].qk_bilinear):
                    p.copy_(saved_b[l][h].clamp_min(0.0))
            vd_pos = eval_ce_and_kl(model, val_dclm, batch_size=batch_size, device=device)

            b_decomp = {
                "full_dclm": vd["ce"],
                "diag_only_dclm": vd_diag["ce"],
                "offdiag_only_dclm": vd_off["ce"],
                "pos_only_dclm": vd_pos["ce"],
                "full_code": vc["ce"],
                "diag_only_code": vc_diag["ce"],
                "offdiag_only_code": vc_off["ce"],
            }
        finally:
            for l in gdn_layers:
                for h, p in enumerate(wrappers[l].qk_bilinear):
                    p.copy_(saved_b[l][h])

    metrics = {
        "val_dclm_ce": vd["ce"],
        "val_dclm_ce_skip": vd["ce_skip"],
        "val_code_ce": vc["ce"],
        "kl_vs_base": kl_val,
        "b_decomp": b_decomp,
        "lobe_cut": {
            "base_32": ce_cut_base,
            "cut_q": ce_cut_q,
            "cut_k": ce_cut_k,
            "cut_both": ce_cut_both,
            "d_cut_q": ce_cut_q - ce_cut_base,
            "d_cut_k": ce_cut_k - ce_cut_base,
            "d_cut_both": ce_cut_both - ce_cut_base,
        },
        "pooled": pooled,
        "layers": {str(l): layer_metrics[l] for l in gdn_layers},
    }
    return metrics, captured_out


def _fmt_context(tok, ids_row: Tensor, pos: int, open_m: str, close_m: str, win: int = 5) -> str:
    lo = max(0, pos - win)
    hi = min(len(ids_row), pos + win + 1)
    parts = []
    for p in range(lo, hi):
        s = tok.decode([int(ids_row[p].item())]).replace("\n", "⏎").replace("\r", "")
        if p == pos:
            parts.append(f"{open_m}{s}{close_m}")
        else:
            parts.append(s)
    return "".join(parts).strip()


def _top_contexts(tok, docs: Tensor, act_2d: Tensor, skip: int, open_m: str, close_m: str, k: int = 6) -> list[str]:
    """Top-k firing token contexts (at most 1 per doc for diversity) from act_2d [N_doc, T']."""
    per_doc_val, per_doc_pos = act_2d.float().max(dim=1)  # [N_doc]
    order = torch.argsort(per_doc_val, descending=True)
    out = []
    for d in order[:k].tolist():
        val = per_doc_val[d].item()
        pos = int(per_doc_pos[d].item()) + skip
        ctx = _fmt_context(tok, docs[d], pos, open_m, close_m)
        out.append(f"`{val:+.2f}` {ctx}")
    return out


def build_edge_cards(
    tok,
    docs: Tensor,
    captured: dict[int, dict[str, Tensor]],
    wrappers: dict[int, BilinearGDNWrapper],
    init_state: dict[int, dict[str, Tensor]],
    *,
    skip: int = 16,
    layers_to_show: tuple[int, ...] = (0, 2, 6, 8, 11, 13),
    n_pos_edges: int = 4,
    n_neg_edges: int = 2,
) -> str:
    """Generate readable markdown cards for top off-diagonal attractive & repulsive B_h edges."""
    lines = ["# bGDN Top Off-Diagonal Routing Edge Cards\n"]
    for l in layers_to_show:
        if l not in captured or "edge_work" not in captured[l]:
            continue
        ew = captured[l]["edge_work"]  # [H, K, K]
        B = captured[l]["B_h"]  # [H, K, K]
        qn = captured[l]["q_norm"]  # [N_doc, T', H, K]
        kn = captured[l]["k_norm"]
        H, K, _ = ew.shape
        eye = torch.eye(K, dtype=torch.bool).unsqueeze(0).expand(H, K, K)

        wq = wrappers[l].orig.q_proj.weight.detach().float().cpu().view(H, K, -1)
        wk = wrappers[l].orig.k_proj.weight.detach().float().cpu().view(H, K, -1)
        wq0 = init_state[l]["q_proj"].view(H, K, -1)
        wk0 = init_state[l]["k_proj"].view(H, K, -1)

        lines.append(f"## Layer {l}\n")
        for sign_name, mask, n_take in [
            ("Attractive (`B > 0`)", (~eye) & (B > 0), n_pos_edges),
            ("Repulsive (`B < 0`)", (~eye) & (B < 0), n_neg_edges),
        ]:
            scores = ew.masked_fill(~mask, -1.0).reshape(-1)
            top_idx = torch.topk(scores, k=min(n_take, int(mask.sum().item()))).indices.tolist()
            lines.append(f"### {sign_name}\n")
            for flat_i in top_idx:
                h = flat_i // (K * K)
                rem = flat_i % (K * K)
                a = rem // K
                b = rem % K
                b_val = B[h, a, b].item()
                w_val = ew[h, a, b].item()
                q_act = qn[:, :, h, a]
                k_act = kn[:, :, h, b]
                q_krt = _kurtosis(q_act.reshape(-1)).item()
                k_krt = _kurtosis(k_act.reshape(-1)).item()
                q_rate = (q_act > 0).float().mean().item()
                k_rate = (k_act > 0).float().mean().item()
                cq0 = F.cosine_similarity(wq[h, a], wq0[h, a], dim=0).item()
                ck0 = F.cosine_similarity(wk[h, b], wk0[h, b], dim=0).item()

                lines.append(
                    f"- **L{l} h{h}: `q{a} → k{b}`** | `B={b_val:+.3f}` | work=`{w_val:.4f}` | "
                    f"Q: rate={q_rate:.2f}, kurt={q_krt:.1f}, cos0={cq0:+.2f} | "
                    f"K: rate={k_rate:.2f}, kurt={k_krt:.1f}, cos0={ck0:+.2f}"
                )
                q_ctxs = _top_contexts(tok, docs, q_act, skip, "⟦", "⟧", k=5)
                k_ctxs = _top_contexts(tok, docs, k_act, skip, "⟪", "⟫", k=5)
                lines.append("  - **Q top:** " + " · ".join(q_ctxs))
                lines.append("  - **K top:** " + " · ".join(k_ctxs))
            lines.append("")
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="allenai/olmicro-810m-base")
    ap.add_argument("--data", default="data/bgdn/olmicro-810m-base_T512_docs.pt")
    ap.add_argument("--ckpts", nargs="+", required=True, help="List of 'name=path' or 'base'")
    ap.add_argument("--out-json", required=True)
    ap.add_argument("--cards-out", default=None)
    ap.add_argument("--cards-run", default=None, help="Run name to generate edge cards for")
    ap.add_argument("--n-act-docs", type=int, default=32)
    ap.add_argument("--batch-size", type=int, default=8)
    ap.add_argument("--device", default=None)
    args = ap.parse_args()

    device = torch.device(args.device) if args.device else default_device()
    configure_cuda(device)
    dtype = default_dtype(device)

    data = torch.load(args.data, weights_only=True)
    val_dclm: Tensor = data["val_dclm"]
    val_code: Tensor = data["val_code"]
    tok = AutoTokenizer.from_pretrained(args.model)

    print(f"loading {args.model} in {dtype} on {device} ...")
    model = AutoModelForCausalLM.from_pretrained(
        args.model, dtype=dtype, trust_remote_code=True
    ).to(device).eval().requires_grad_(False)

    wrappers = install_bgdn(model, use_bilinear=False, use_q_sink=False)
    init_state = extract_bgdn_state(wrappers)

    # Base KL reference logprobs on first 64 val_dclm docs
    _, base_kl_logp = eval_ce_and_kl(
        model, val_dclm[:64], batch_size=args.batch_size, device=device, return_logp=True
    )

    results: dict[str, dict] = {}
    for spec in args.ckpts:
        if spec == "base":
            name = "base"
            wrappers = install_bgdn(model, use_bilinear=False, use_q_sink=False)
            load_bgdn_state(wrappers, init_state)
        else:
            name, path_s = spec.split("=", 1)
            ckpt = torch.load(path_s, weights_only=False)
            cfg = ckpt["config"]
            wrappers = install_bgdn(
                model,
                use_bilinear=bool(cfg.get("use_bilinear", True)),
                use_q_sink=bool(cfg.get("use_q_sink", False)),
            )
            load_bgdn_state(wrappers, init_state)
            load_bgdn_state(wrappers, ckpt["state"])
            for w in wrappers.values():
                if w.qk_bilinear is not None:
                    for p in w.qk_bilinear:
                        p.data = p.data.to(dtype)
                if w.q_sink is not None:
                    w.q_sink.data = w.q_sink.data.to(dtype)

        print(f"auditing [{name}] ...")
        metrics, captured = audit_one(
            model,
            wrappers,
            init_state,
            val_dclm,
            val_code,
            n_act_docs=args.n_act_docs,
            batch_size=args.batch_size,
            device=device,
            base_kl_logp=base_kl_logp,
        )
        results[name] = metrics
        p = metrics["pooled"]
        lc = metrics["lobe_cut"]
        b_str = (
            f"cosBI={p['cos_B_I']:.3f} diagE={p['diag_E']:.3f} rowPR={p['row_PR']:.1f} "
            f"svPR={p['sv_PR']:.1f} negW={p['neg_B_work']:.3f} uSurv={p['mean_u_surv']:.3f}"
            if "cos_B_I" in p
            else "no B_h"
        )
        print(
            f"  [{name}] dclm={metrics['val_dclm_ce']:.5f} code={metrics['val_code_ce']:.5f} "
            f"kl={metrics['kl_vs_base']:.5f} | "
            f"Q kurt={p['q_kurt_med']:.2f} (rot {p['q_rot_kurt_med']:.2f}) pos={p['q_pos_rate']:.3f} PR={p['q_PR']:.1f} | "
            f"K kurt={p['k_kurt_med']:.2f} (rot {p['k_rot_kurt_med']:.2f}) pos={p['k_pos_rate']:.3f} PR={p['k_PR']:.1f} | "
            f"lobeCut dQ={lc['d_cut_q']:+.4f} dK={lc['d_cut_k']:+.4f} | {b_str}"
        )
        if metrics.get("b_decomp"):
            bd = metrics["b_decomp"]
            print(
                f"    B_h decomp: full={bd['full_dclm']:.5f} | diag_only={bd['diag_only_dclm']:.5f} | "
                f"offdiag_only={bd['offdiag_only_dclm']:.5f} | pos_only={bd['pos_only_dclm']:.5f} | "
                f"code: full={bd['full_code']:.5f} diag={bd['diag_only_code']:.5f} off={bd['offdiag_only_code']:.5f}"
            )
            print(
                f"    B_h diag: mean={p['diag_mean']:.4f} std={p['diag_std']:.4f} "
                f"[{p['diag_min']:.3f}, {p['diag_max']:.3f}] | off_rms={p['off_rms']:.5f} off_max={p['off_max']:.4f} "
                f"| diag_work={p['diag_work']:.4f} neg_B_work={p['neg_B_work']:.4f}"
            )

        if args.cards_out and (args.cards_run == name or (args.cards_run == "all" and metrics.get("b_decomp"))):
            cards_md = build_edge_cards(tok, val_dclm[: args.n_act_docs], captured, wrappers, init_state)
            c_path = Path(args.cards_out) if args.cards_run != "all" else Path(args.cards_out) / f"cards_{name}.md"
            c_path.parent.mkdir(parents=True, exist_ok=True)
            c_path.write_text(cards_md)
            print(f"  wrote {c_path}")

    Path(args.out_json).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out_json).write_text(json.dumps(results, indent=2))
    print(f"wrote {args.out_json}")


if __name__ == "__main__":
    main()
