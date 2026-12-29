"""Mechanistic geometry, 2D surgical ablation (B_h x vector alpha), and by-eye cards for bKDA retrofit."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any

import torch
from sprout.diagnostics import bilinear_matrix_stats, excess_kurtosis
from torch import Tensor
from transformers import AutoModelForCausalLM, AutoTokenizer

from .bkda import (
    BilinearKDAWrapper,
    bkda_param_stats,
    configure_cuda,
    default_device,
    default_dtype,
    ensure_olmicro_compat,
    install_bkda,
    load_bkda_state,
    restore_orig_decay,
    snapshot_orig_decay,
    unwrap_bkda,
)
from .train import eval_ce_and_kl_fast


def _fmt_context(tok, ids_row: Tensor, pos: int, open_m: str, close_m: str, win: int = 5) -> str:
    lo = max(0, pos - win)
    hi = min(len(ids_row), pos + win + 1)
    parts = []
    for p in range(lo, hi):
        s = tok.decode([int(ids_row[p].item())]).replace("\n", "⏎").replace("\r", "")
        parts.append(f"{open_m}{s}{close_m}" if p == pos else s)
    return "".join(parts).strip()


def _top_contexts_signed(
    tok,
    docs: Tensor,
    act_2d: Tensor,
    skip: int,
    open_m: str,
    close_m: str,
    k: int = 5,
) -> list[str]:
    """Top-k firing contexts (max 1 per doc), ranking by |act| for always-negative channels."""
    af = act_2d.float()
    pos_rate = (af > 0).float().mean().item()
    score = af.abs() if pos_rate < 0.05 else af
    per_doc_score, per_doc_pos = score.max(dim=1)
    order = torch.argsort(per_doc_score, descending=True)
    out = []
    for d in order[:k].tolist():
        pos_rel = int(per_doc_pos[d].item())
        val = af[d, pos_rel].item()
        ctx = _fmt_context(tok, docs[d], pos_rel + skip, open_m, close_m)
        out.append(f"`{val:+.2f}` {ctx}")
    return out


@torch.inference_mode()
def surgical_ablations(
    model: torch.nn.Module,
    wrappers: dict[int, BilinearKDAWrapper],
    val_dclm: Tensor,
    val_code: Tensor,
    *,
    full_metrics: dict[str, float] | None = None,
    batch_size: int = 8,
    device: torch.device,
) -> dict[str, dict[str, float]]:
    """Zero-retrain surgical ablations separating B_h, scalar decay retuning, and per-channel vector alpha."""
    gdn_layers = sorted(wrappers)
    has_b = wrappers[gdn_layers[0]].qk_bilinear is not None
    has_kda = wrappers[gdn_layers[0]].use_kda
    has_scalar_decay_drift = (not has_kda) and any(
        not torch.equal(wrappers[l].orig.a_proj.weight.detach(), wrappers[l].orig_a_weight)
        or not torch.equal(wrappers[l].orig.dt_bias.detach().float(), wrappers[l].orig_dt_bias)
        or not torch.equal(wrappers[l].orig.A_log.detach().float(), wrappers[l].orig_A_log)
        for l in gdn_layers
    )

    saved_b = (
        {l: wrappers[l].qk_bilinear.detach().clone() for l in gdn_layers}
        if has_b
        else None
    )

    def _eval_pair() -> dict[str, float]:
        vd = eval_ce_and_kl_fast(model, val_dclm, batch_size=batch_size, device=device)
        vc = eval_ce_and_kl_fast(model, val_code, batch_size=batch_size, device=device)
        return {"dclm": float(vd["ce"]), "code": float(vc["ce"])}

    def _restore_b() -> None:
        if saved_b is None:
            return
        for l in gdn_layers:
            assert wrappers[l].qk_bilinear is not None
            wrappers[l].qk_bilinear.copy_(saved_b[l])

    def _set_b_eye() -> None:
        if saved_b is None:
            return
        for l in gdn_layers:
            p = wrappers[l].qk_bilinear
            assert p is not None
            eye = torch.eye(p.shape[-1], device=p.device, dtype=p.dtype).unsqueeze(0).expand_as(p)
            p.copy_(eye)

    def _set_decay(mode: str | None) -> None:
        for l in gdn_layers:
            wrappers[l]._decay_override = mode

    out: dict[str, dict[str, float]] = {}
    try:
        out["full"] = dict(full_metrics) if full_metrics is not None else _eval_pair()

        if has_kda:
            for dec_mode in ("base_scalar", "head_mean", "channel_delta_only", "static_bias_only"):
                _restore_b()
                _set_decay(dec_mode)
                out[f"decay_{dec_mode}"] = _eval_pair()
            _set_decay(None)
        elif has_scalar_decay_drift:
            _restore_b()
            _set_decay("base_scalar")
            out["decay_base_scalar"] = _eval_pair()
            _set_decay(None)

        if has_b:
            # Revert B_h -> I while keeping trained decay intact, plus full 2D grid for KDA.
            _set_b_eye()
            out["B_eye"] = _eval_pair()
            if has_kda:
                for dec_mode in ("base_scalar", "head_mean", "channel_delta_only", "static_bias_only"):
                    _set_decay(dec_mode)
                    out[f"B_eye_decay_{dec_mode}"] = _eval_pair()
                _set_decay(None)

            # Standard B_h decompositions with trained decay intact (vectorized over [H, K, K]).
            for l in gdn_layers:
                p = wrappers[l].qk_bilinear
                assert p is not None and saved_b is not None
                b_saved = saved_b[l]
                p.copy_(torch.diag_embed(torch.diagonal(b_saved, dim1=-2, dim2=-1)))
            out["B_diag_only"] = _eval_pair()

            for l in gdn_layers:
                p = wrappers[l].qk_bilinear
                assert p is not None and saved_b is not None
                b_off = saved_b[l].clone()
                b_off.diagonal(dim1=-2, dim2=-1).fill_(1.0)
                p.copy_(b_off)
            out["B_offdiag_only"] = _eval_pair()

            for l in gdn_layers:
                p = wrappers[l].qk_bilinear
                assert p is not None and saved_b is not None
                p.copy_(saved_b[l].clamp_min(0.0))
            out["B_pos_only"] = _eval_pair()
    finally:
        _restore_b()
        _set_decay(None)

    return out


@torch.inference_mode()
def audit_bkda(
    model: torch.nn.Module,
    wrappers: dict[int, BilinearKDAWrapper],
    val_dclm: Tensor,
    val_code: Tensor,
    *,
    n_act_docs: int = 32,
    skip: int = 16,
    batch_size: int = 8,
    device: torch.device,
    base_hidden: Tensor | None = None,
) -> tuple[dict, dict[int, dict[str, Tensor]]]:
    """Full fidelity, surgical ablation, B_h geometry, and GPU-streamed per-channel timescale audit."""
    model.eval()
    gdn_layers = sorted(wrappers)

    # Stream g statistics directly on GPU during the first n_act_docs of the single val_dclm eval pass
    # (zero extra forward pass and zero 1.56 GB FP32 CPU copy).
    acc_dtype = torch.float32 if device.type == "mps" else torch.float64
    cap_state: dict[int, dict[str, Any]] = {}
    for l in gdn_layers:
        w = wrappers[l]
        H, K = w.num_v_heads, w.head_k_dim
        cap_state[l] = {
            "docs_seen": 0,
            "tok_count": 0,
            "q_norm": [],
            "k_norm": [],
            "sum_g": torch.zeros((H, K), device=device, dtype=acc_dtype),
            "sum_alpha": torch.zeros((H, K), device=device, dtype=acc_dtype),
            "sum_dg": torch.zeros((H, K), device=device, dtype=acc_dtype),
            "sum_dg2": torch.zeros((H, K), device=device, dtype=acc_dtype),
            "sum_alpha_tok_ch_std": torch.zeros((), device=device, dtype=acc_dtype),
            "sum_g_tok_ch_std": torch.zeros((), device=device, dtype=acc_dtype),
        }

    def _capture(layer_idx, q_raw, k_raw, q_norm, k_norm, q_routed, v, beta, g):
        st = cap_state[layer_idx]
        seen = st["docs_seen"]
        if seen >= n_act_docs:
            return
        B_cur = int(q_norm.shape[0])
        take = min(B_cur, n_act_docs - seen)
        st["docs_seen"] = seen + take

        qn_s = q_norm[:take, skip:]
        kn_s = k_norm[:take, skip:]
        st["q_norm"].append(qn_s.to(torch.float16).cpu())
        st["k_norm"].append(kn_s.to(torch.float16).cpu())

        K = wrappers[layer_idx].head_k_dim
        g_s = g[:take, skip:].float()
        if g_s.ndim == 3:
            g_s = g_s.unsqueeze(-1).expand(-1, -1, -1, K)
        alpha_s = g_s.exp()
        dg_s = g_s - g_s.mean(dim=-1, keepdim=True)

        st["tok_count"] += int(g_s.shape[0] * g_s.shape[1])
        st["sum_g"] += g_s.sum(dim=(0, 1), dtype=acc_dtype)
        st["sum_alpha"] += alpha_s.sum(dim=(0, 1), dtype=acc_dtype)
        st["sum_dg"] += dg_s.sum(dim=(0, 1), dtype=acc_dtype)
        st["sum_dg2"] += dg_s.square().sum(dim=(0, 1), dtype=acc_dtype)
        st["sum_alpha_tok_ch_std"] += alpha_s.std(dim=-1).sum(dtype=acc_dtype)
        st["sum_g_tok_ch_std"] += g_s.std(dim=-1).sum(dtype=acc_dtype)

    for w in wrappers.values():
        w._capture_fn = _capture
    try:
        vd = eval_ce_and_kl_fast(
            model, val_dclm, batch_size=batch_size, device=device, base_hidden=base_hidden
        )
    finally:
        for w in wrappers.values():
            w._capture_fn = None

    vc = eval_ce_and_kl_fast(model, val_code, batch_size=batch_size, device=device)
    kl_val = float(vd.get("kl_vs_base", 0.0))

    ablations = surgical_ablations(
        model,
        wrappers,
        val_dclm,
        val_code,
        full_metrics={"dclm": float(vd["ce"]), "code": float(vc["ce"])},
        batch_size=batch_size,
        device=device,
    )

    layer_metrics: dict[int, dict[str, float]] = {}
    captured: dict[int, dict[str, Tensor]] = {}

    for l in gdn_layers:
        st = cap_state[l]
        qn = torch.cat(st["q_norm"], dim=0)  # [N_doc, T', H, K]
        kn = torch.cat(st["k_norm"], dim=0)
        w = wrappers[l]
        H, K = w.num_v_heads, w.head_k_dim
        n_tok = max(1, st["tok_count"])

        g_ch_mean = (st["sum_g"] / n_tok).float().cpu()  # [H, K]
        alpha_ch_mean = (st["sum_alpha"] / n_tok).float().cpu()  # [H, K]
        dg_mean = (st["sum_dg"] / n_tok).float().cpu()  # [H, K]
        dg_var_tot_hk = (st["sum_dg2"] / n_tok).float().cpu()  # E[dg^2]
        dg_tok_std_ch = (dg_var_tot_hk - dg_mean.square()).clamp_min(0.0).sqrt()  # [H, K]

        hl_ch = -math.log(2.0) / g_ch_mean.clamp_max(-1e-6)  # [H, K]

        alpha_tok_ch_std = float(st["sum_alpha_tok_ch_std"].item()) / (n_tok * H)
        g_tok_ch_std = float(st["sum_g_tok_ch_std"].item()) / (n_tok * H)
        alpha_mean_ch_std = alpha_ch_mean.std(dim=-1).mean().item()
        g_mean_ch_std = g_ch_mean.std(dim=-1).mean().item()

        # Per-head equal-weighted dynamic variance fraction (avoids fast-forgetting heads dominating by |g|^2).
        head_var_tot = dg_var_tot_hk.mean(dim=-1)  # [H]
        head_var_static = dg_mean.square().mean(dim=-1)  # [H]
        active_h = head_var_tot > 1e-12
        dyn_frac = (
            ((head_var_tot[active_h] - head_var_static[active_h]).clamp_min(0.0) / head_var_tot[active_h])
            .mean()
            .item()
            if active_h.any()
            else 0.0
        )

        hl_p10 = torch.quantile(hl_ch, 0.10, dim=-1)
        hl_p50 = torch.quantile(hl_ch, 0.50, dim=-1)
        hl_p90 = torch.quantile(hl_ch, 0.90, dim=-1)

        lm: dict[str, float] = {
            "alpha_mean": alpha_ch_mean.mean().item(),
            "alpha_tok_ch_std": alpha_tok_ch_std,
            "alpha_mean_ch_std": alpha_mean_ch_std,
            "g_tok_ch_std": g_tok_ch_std,
            "g_mean_ch_std": g_mean_ch_std,
            "g_ch_dyn_var_frac": dyn_frac,
            "hl_p10_med": hl_p10.median().item(),
            "hl_p50_med": hl_p50.median().item(),
            "hl_p90_med": hl_p90.median().item(),
            "hl_ratio_p90_p10": (hl_p90 / hl_p10.clamp_min(1e-6)).median().item(),
        }

        cap_entry: dict[str, Tensor] = {
            "q_norm": qn,
            "k_norm": kn,
            "g_ch_mean": g_ch_mean,
            "alpha_ch_mean": alpha_ch_mean,
            "hl_ch": hl_ch,
            "g_tok_std_ch": dg_tok_std_ch,
        }

        B_stack = w.stacked_bilinear()
        if B_stack is not None:
            Bf = B_stack.detach().float().to(device)
            bstats = bilinear_matrix_stats(Bf)
            eye = torch.eye(K, device=device, dtype=torch.float32)
            off = Bf * (1.0 - eye)
            q_abs = qn[:, 1:].reshape(-1, H, K).to(device=device, dtype=torch.float32).abs().permute(1, 0, 2)
            k_abs = kn[:, :-1].reshape(-1, H, K).to(device=device, dtype=torch.float32).abs().permute(1, 0, 2)
            edge_work = torch.bmm(q_abs.transpose(1, 2), k_abs) * Bf.abs() / q_abs.shape[1]
            tot_w = edge_work.sum().clamp_min(1e-12)
            diag_w = edge_work.diagonal(dim1=-2, dim2=-1).sum() / tot_w
            neg_w = (edge_work * (Bf < 0).float()).sum() / tot_w

            q_g = qn.reshape(-1, H, K).to(device=device, dtype=torch.float32)
            mean_q = q_g.mean(dim=0)
            mean_qr = torch.bmm(mean_q.unsqueeze(1), Bf).squeeze(1)
            mean_u_surv = (mean_qr.norm(dim=-1) / mean_q.norm(dim=-1).clamp_min(1e-12)).mean().item()

            lm.update(
                {
                    "cos_B_I": bstats["cos_to_eye"],
                    "diag_E": bstats["diag_E"],
                    "off_E": bstats["off_diag_frac"],
                    "off_max": off.abs().max().item(),
                    "neg_B_E": bstats["neg_E"],
                    "diag_work": diag_w.item(),
                    "neg_B_work": neg_w.item(),
                    "mean_u_surv": mean_u_surv,
                }
            )
            cap_entry["edge_work"] = edge_work.cpu()
            cap_entry["B_h"] = Bf.cpu()

        layer_metrics[l] = lm
        captured[l] = cap_entry

    keys = list(layer_metrics[gdn_layers[0]].keys())
    pooled = {k: sum(layer_metrics[l][k] for l in gdn_layers) / len(gdn_layers) for k in keys}
    pstats = bkda_param_stats(wrappers)

    metrics = {
        "val_dclm_ce": float(vd["ce"]),
        "val_dclm_ce_skip": float(vd["ce_skip"]),
        "val_code_ce": float(vc["ce"]),
        "kl_vs_base": kl_val,
        "ablations": ablations,
        "param_stats": pstats,
        "pooled": pooled,
        "layers": {str(l): layer_metrics[l] for l in gdn_layers},
    }
    return metrics, captured


def build_bkda_cards(
    tok,
    docs: Tensor,
    captured: dict[int, dict[str, Tensor]],
    *,
    skip: int = 16,
    layers_to_show: tuple[int, ...] = (0, 2, 6, 8, 11, 13),
    n_channels: int = 3,
    n_edges: int = 3,
) -> str:
    """Build by-eye cards for extreme relative timescale shifts and top off-diag B_h edges."""
    lines = ["# bKDA Retrofit By-Eye Channel Timescale & Routing Cards\n"]
    for l in layers_to_show:
        if l not in captured:
            continue
        cap = captured[l]
        kn = cap["k_norm"]  # [N_doc, T', H, K]
        qn = cap["q_norm"]
        hl_ch = cap["hl_ch"]  # [H, K]
        hl_med = hl_ch.median(dim=-1, keepdim=True).values.clamp_min(1e-6)
        # Rank by log relative half-life shift across active-decay heads (exclude near-zero-decay hl > 2000 tok).
        log_hl_rel = torch.log(hl_ch.clamp_min(1e-6) / hl_med)
        active_mask = hl_med <= 2000.0
        if not active_mask.any():
            active_mask = torch.ones_like(hl_med, dtype=torch.bool)
        H, K = hl_ch.shape

        lines.append(f"## Layer {l}\n")
        for label, score in [
            ("Longest-memory differentiated key channels (largest relative half-life gain)", log_hl_rel),
            ("Shortest-memory differentiated key channels (largest relative half-life drop)", -log_hl_rel),
        ]:
            lines.append(f"### {label}\n")
            masked_score = score.masked_fill(~active_mask.expand_as(score), float("-inf"))
            flat_idx = torch.topk(masked_score.reshape(-1), k=n_channels).indices.tolist()
            for fi in flat_idx:
                h, c = fi // K, fi % K
                hl = hl_ch[h, c].item()
                hl_head = hl_med[h, 0].item()
                ratio = hl / hl_head
                a_ch = cap["alpha_ch_mean"][h, c].item()
                a_head = cap["alpha_ch_mean"][h].mean().item()
                dyn_std = cap["g_tok_std_ch"][h, c].item()
                k_act = kn[:, :, h, c]
                k_kurt = excess_kurtosis(k_act.reshape(-1), dim=0).item()
                k_rate = (k_act > 0).float().mean().item()
                ctxs = _top_contexts_signed(tok, docs, k_act, skip, "⟪", "⟫", k=5)
                lines.append(
                    f"- **L{l} h{h} `k{c}`** | half-life **`{hl:.1f}` tok** (`{ratio:.2f}×` head med `{hl_head:.1f}`) | "
                    f"`α={a_ch:.4f}` (head `{a_head:.4f}`) | `dyn_std(Δg)={dyn_std:.3f}` | "
                    f"rate={k_rate:.2f}, kurt={k_kurt:.1f}"
                )
                lines.append("  - **K top:** " + " · ".join(ctxs))
            lines.append("")

        if "edge_work" in cap:
            ew = cap["edge_work"]
            B = cap["B_h"]
            eye = torch.eye(K, dtype=torch.bool).unsqueeze(0).expand(H, K, K)
            lines.append("### Top off-diagonal `B_h` edges (with source/target half-lives)\n")
            scores = ew.masked_fill(eye, -1.0).reshape(-1)
            for fi in torch.topk(scores, k=n_edges).indices.tolist():
                h = fi // (K * K)
                rem = fi % (K * K)
                a, b = rem // K, rem % K
                q_act = qn[:, :, h, a]
                k_act = kn[:, :, h, b]
                lines.append(
                    f"- **L{l} h{h}: `q{a} → k{b}`** | `B={B[h, a, b].item():+.3f}` | work=`{ew[h, a, b].item():.4f}` | "
                    f"hl(`q{a}`-slot)=`{hl_ch[h, a].item():.1f}` → hl(`k{b}`)=`{hl_ch[h, b].item():.1f}` "
                    f"(head med `{hl_med[h, 0].item():.1f}`)"
                )
                lines.append("  - **Q top:** " + " · ".join(_top_contexts_signed(tok, docs, q_act, skip, "⟦", "⟧", k=4)))
                lines.append("  - **K top:** " + " · ".join(_top_contexts_signed(tok, docs, k_act, skip, "⟪", "⟫", k=4)))
            lines.append("")
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="allenai/olmicro-810m-base")
    ap.add_argument("--data", default="data/bgdn/olmicro-810m-base_T512_docs.pt")
    ap.add_argument("--ckpts", nargs="+", required=True, help="List of 'name=path' or 'base'")
    ap.add_argument("--out-json", required=True)
    ap.add_argument("--cards-out", default=None)
    ap.add_argument("--cards-run", default=None)
    ap.add_argument("--n-act-docs", type=int, default=32)
    ap.add_argument("--n-kl-docs", type=int, default=64)
    ap.add_argument("--batch-size", type=int, default=8)
    ap.add_argument("--device", default=None)
    args = ap.parse_args()

    ensure_olmicro_compat()
    device = torch.device(args.device) if args.device else default_device()
    configure_cuda(device)
    dtype = default_dtype(device)

    data = torch.load(args.data, weights_only=True)
    val_dclm, val_code = data["val_dclm"], data["val_code"]
    tok = AutoTokenizer.from_pretrained(args.model, trust_remote_code=True)

    model = AutoModelForCausalLM.from_pretrained(
        args.model, dtype=dtype, trust_remote_code=True
    ).to(device).eval().requires_grad_(False)

    orig_snap = snapshot_orig_decay(model)
    w_ref = install_bkda(model, use_bilinear=False, use_kda=False)
    try:
        _, base_hidden = eval_ce_and_kl_fast(
            model,
            val_dclm[: args.n_kl_docs],
            batch_size=args.batch_size,
            device=device,
            return_hidden_n=args.n_kl_docs,
        )
    finally:
        unwrap_bkda(model, w_ref)

    results: dict[str, dict] = {}
    for spec in args.ckpts:
        restore_orig_decay(model, orig_snap)
        wrappers: dict[int, BilinearKDAWrapper] | None = None
        try:
            if spec == "base":
                name = "base"
                wrappers = install_bkda(model, use_bilinear=False, use_kda=False)
            else:
                name, path_s = spec.split("=", 1)
                ckpt = torch.load(path_s, weights_only=False)
                cfg = ckpt["config"]
                mode = cfg.get("mode", "")
                wrappers = install_bkda(
                    model,
                    use_bilinear=bool(cfg.get("use_bilinear", True)),
                    use_kda=bool(cfg.get("use_kda", True)),
                    kda_static_only=bool(cfg.get("kda_static_only", False)),
                )
                load_bkda_state(wrappers, ckpt["state"], keep_orig_decay_fp32=(mode == "bgdn_b_a"))
                for w in wrappers.values():
                    if w.qk_bilinear is not None:
                        w.qk_bilinear.data = w.qk_bilinear.data.to(dtype)
                    if w.f_proj is not None:
                        w.f_proj.weight.data = w.f_proj.weight.data.to(dtype)

            print(f"auditing [{name}] ...", flush=True)
            metrics, captured = audit_bkda(
                model,
                wrappers,
                val_dclm,
                val_code,
                n_act_docs=args.n_act_docs,
                batch_size=args.batch_size,
                device=device,
                base_hidden=base_hidden,
            )
            results[name] = metrics
            p = metrics["pooled"]
            print(
                f"  [{name}] dclm={metrics['val_dclm_ce']:.5f} code={metrics['val_code_ce']:.5f} "
                f"kl={metrics['kl_vs_base']:.5f} | alpha={p['alpha_mean']:.4f} "
                f"tokChStd={p['alpha_tok_ch_std']:.4f} meanChStd={p['alpha_mean_ch_std']:.4f} "
                f"dynVar={p['g_ch_dyn_var_frac']:.2%} hl=[{p['hl_p10_med']:.1f}, {p['hl_p50_med']:.1f}, {p['hl_p90_med']:.1f}] "
                f"(p90/p10={p['hl_ratio_p90_p10']:.2f}x) | cosBI={p.get('cos_B_I', 1.0):.4f}",
                flush=True,
            )
            for ab_k, ab_v in metrics["ablations"].items():
                print(f"    ablation {ab_k:30s}: dclm={ab_v['dclm']:.5f} | code={ab_v['code']:.5f}", flush=True)

            if args.cards_out and args.cards_run == name:
                md = build_bkda_cards(tok, val_dclm[: args.n_act_docs], captured)
                Path(args.cards_out).parent.mkdir(parents=True, exist_ok=True)
                Path(args.cards_out).write_text(md)
                print(f"  wrote {args.cards_out}", flush=True)
        finally:
            restore_orig_decay(model, orig_snap)
            if wrappers is not None:
                unwrap_bkda(model, wrappers)

    Path(args.out_json).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out_json).write_text(json.dumps(results, indent=2))
    print(f"wrote {args.out_json}", flush=True)


if __name__ == "__main__":
    main()
