"""Pole-split TGA on one model: how far the poles untie, how often both fire, how the attention's work divides over
the four pole pairings, and cards of the strongest channels' poles beside canonical TGA's same channel.

A split channel c's score term is q_c k_c, with q_c = g_c (a(q⁺_c) − a(q⁻_c)) / r_q and k_c = (a(k⁺_c) − a(k⁻_c)) / r_k
(a the poles' nonlinearity, r the RMS norms), so it is the sum of four pole pairings s, t ∈ {+, −}, each with the sign
sign(s) sign(t). A pairing's work at query position i is the channel census's work restricted to it,
    scale · |q^s_ic · (Σ_j A_ij k^t_jc − mean_{j≤i} k^t_jc)|,   q^s = g a(q^s) / r_q,  k^t = a(k^t) / r_k,
so it measures how far that pairing's share of the score moves attention away from uniform. Canonical TGA has one
pole a channel, so its work is all ``++``. Channels keep their ICA index in every run, so a split channel and canonical
TGA's channel of the same index start from the same component.

    python analysis/pole_split/pole_split.py --runs split_silu_s4000_ref2k split_relu_s4000_ref2k \\
        --baseline tga_rerun_s4000_ref2k
"""

from __future__ import annotations

import argparse
import json
import pathlib
import sys

import torch
import torch.nn.functional as F
from transformers import AutoTokenizer

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from tga_retrofit.adapter import AttnSpec, TeacherAttention, causal_mask, default_device  # noqa: E402
from tga_retrofit.cache import TeacherCache  # noqa: E402
from tga_retrofit.paths import SUMMARY, cache_dir, model_stem, run_dir  # noqa: E402
from tga_retrofit.distill import kl_rows  # noqa: E402
from tga_retrofit.tga import ACTS, TGALayer  # noqa: E402

PAIRS = ("++", "+-", "-+", "--")
SIDES = ("q+", "q-", "k+", "k-")
LIVE = 1e-3


def load_run(model: str, name: str, device: torch.device) -> tuple[dict, dict[int, TGALayer]]:
    ckpt = torch.load(run_dir(model, name) / "checkpoint.pt", map_location="cpu", weights_only=False)
    layers = {}
    for l, st in ckpt["layers"].items():
        sp = AttnSpec(**ckpt["specs"][l])
        layers[int(l)] = TGALayer.from_checkpoint_state(sp, st, frozen=True).to(device).eval()
    return ckpt, layers


@torch.no_grad()
def pole_parts(layer: TGALayer, x: torch.Tensor):
    """Pre-activations by pole, the normalized pole parts (q with its gain) ``[B, heads, T, HD]``, and attention."""
    act = ACTS[layer.act]
    pre = layer.poles(x)
    aq = {"+": act(pre["q+"])}
    ak = {"+": act(pre["k+"])}
    if layer.split:
        aq["-"] = act(pre["q-"])
        ak["-"] = act(pre["k-"])
    dq = aq["+"] - aq["-"] if layer.split else aq["+"]
    dk = ak["+"] - ak["-"] if layer.split else ak["+"]
    rq = torch.rsqrt(dq.pow(2).mean(-1, keepdim=True) + layer.norm_eps)
    rk = torch.rsqrt(dk.pow(2).mean(-1, keepdim=True) + layer.norm_eps)
    qs = {s: (v * rq * layer.q_gain).transpose(1, 2) for s, v in aq.items()}
    ks = {t: (v * rk).transpose(1, 2) for t, v in ak.items()}
    T = x.shape[1]
    A = layer.attn_logp(x, causal_mask(T, x.device, sliding_window=layer.spec.sliding_window)).exp()
    return pre, qs, ks, A


@torch.no_grad()
def lobes(layer: TGALayer, cache: TeacherCache, l: int, idx: list[int], skip: int, device, bs: int = 4) -> dict:
    """What SiLU's negative lobe carries: each side's share of its poles' |act| mass from pre-activations at or below
    the threshold, and the layer's attention KL with its own act and with ReLU in its place (the lobes cut)."""
    teacher = TeacherAttention(layer.spec, cache.teacher_weights[l], compute_dtype=torch.float32).to(device)
    cos, sin = cache.rope_on(l, device)
    act = ACTS[layer.act]
    kl = {"own": 0.0, "relu": 0.0}
    mass: dict[str, list[float]] = {}
    for b0 in range(0, len(idx), bs):
        x = cache.load_x(l, idx[b0 : b0 + bs], device=device).float()
        mask = causal_mask(x.shape[1], device, sliding_window=layer.spec.sliding_window)
        lp_t, _, _ = teacher.attn_logp(x, cos, sin, mask)
        pre = layer.poles(x)
        for side, u in pre.items():
            a = act(u[:, skip:]).abs()
            m = mass.setdefault(side, [0.0, 0.0])
            m[0] += float(a[u[:, skip:] <= 0].sum())
            m[1] += float(a.sum())
        own = layer.act
        for key in kl:
            layer.act = own if key == "own" else "relu"
            q, k = layer.qk_from_poles(pre)
            kl[key] += float(kl_rows(lp_t, layer.logp(q, k, mask))[..., skip:].mean()) * x.shape[0]
        layer.act = own
    return {"kl_own": kl["own"] / len(idx), "kl_relu": kl["relu"] / len(idx), "lobe": {s: m[0] / max(m[1], 1e-12) for s, m in mass.items()}}


@torch.no_grad()
def measure(layer: TGALayer, cache: TeacherCache, l: int, idx: list[int], skip: int, device, bs: int = 4) -> dict:
    """Pairing work per (query head, channel), pole firing rates, co-firing and pole correlation."""
    sp = layer.spec
    H, KV, G, HD = sp.q_heads, sp.kv_heads, sp.gqa_groups, sp.head_dim
    work = torch.zeros(4, H, HD, device=device, dtype=torch.float64)
    signed = torch.zeros(4, H, HD, device=device, dtype=torch.float64)
    rate = {s: torch.zeros(H if s[0] == "q" else KV, HD, device=device, dtype=torch.float64) for s in SIDES}
    both = {s: torch.zeros(H if s == "q" else KV, HD, device=device, dtype=torch.float64) for s in "qk"}
    mom = {s: torch.zeros(5, H if s == "q" else KV, HD, device=device, dtype=torch.float64) for s in "qk"}
    n = 0
    for b0 in range(0, len(idx), bs):
        x = cache.load_x(l, idx[b0 : b0 + bs], device=device).float()
        B, T, _ = x.shape
        pre, qs, ks, A = pole_parts(layer, x)
        cnt = torch.arange(1, T + 1, device=device, dtype=torch.float32)[None, None, :, None]
        Ag = A.view(B, KV, G, T, T)
        for pi, st in enumerate(PAIRS):
            s, t = st
            if s not in qs or t not in ks:
                continue
            sign = (1.0 if s == "+" else -1.0) * (1.0 if t == "+" else -1.0)
            dkt = torch.matmul(Ag, ks[t].unsqueeze(2)) - (ks[t].cumsum(dim=2) / cnt).unsqueeze(2)
            w = (qs[s].reshape(B, KV, G, T, HD) * dkt)[:, :, :, skip:] * sp.scaling
            work[pi] += w.abs().sum(dim=(0, 3)).reshape(H, HD).double()
            signed[pi] += (sign * w).sum(dim=(0, 3)).reshape(H, HD).double()
        for side in SIDES:
            if side in pre:
                rate[side] += (pre[side][:, skip:] > 0).float().sum(dim=(0, 1)).double()
        if layer.split:
            for side in "qk":
                p, m = pre[f"{side}+"][:, skip:], pre[f"{side}-"][:, skip:]
                both[side] += ((p > 0) & (m > 0)).float().sum(dim=(0, 1)).double()
                for i, v in enumerate((p, m, p * p, m * m, p * m)):
                    mom[side][i] += v.sum(dim=(0, 1)).double()
        n += B * (T - skip)
    out = {"work": work.cpu(), "signed": signed.cpu(), "n": n}
    out["rate"] = {s: (v / n).cpu() for s, v in rate.items() if s in pre}
    if layer.split:
        out["both"] = {s: (v / n).cpu() for s, v in both.items()}
        corr = {}
        for side, m in mom.items():
            ex, ey, exx, eyy, exy = (v / n for v in m)
            corr[side] = ((exy - ex * ey) / ((exx - ex**2).clamp_min(1e-12) * (eyy - ey**2).clamp_min(1e-12)).sqrt()).cpu()
        out["corr"] = corr
    return out


def untie(state: dict, init_q: torch.Tensor, init_k: torch.Tensor) -> dict:
    """Per-row cosines: the − pole against the mirrored + pole, and each pole against its tied start."""
    out = {}
    for side, init in (("q", init_q), ("k", init_k)):
        wp, wn = state[f"{side}_proj"].float(), state[f"{side}_proj_neg"].float()
        out[side] = {
            "mirror": F.cosine_similarity(wp, -wn, dim=-1),
            "plus_from_init": F.cosine_similarity(wp, init.float(), dim=-1),
            "minus_from_init": F.cosine_similarity(wn, -init.float(), dim=-1),
            "norm_ratio": wn.norm(dim=-1) / wp.norm(dim=-1),
        }
    return out


@torch.no_grad()
def top_contexts(
    layer: TGALayer, cache: TeacherCache, l: int, idx: list[int], skip: int, units: list[tuple[int, int, int]], device, k: int = 5, bs: int = 4
) -> dict:
    """For each unit ``(kv, c, h)``: each pole side's top position per document, then the top ``k`` documents."""
    G = layer.spec.gqa_groups
    best: dict = {}
    for b0 in range(0, len(idx), bs):
        x = cache.load_x(l, idx[b0 : b0 + bs], device=device).float()
        _, qs, ks, _ = pole_parts(layer, x)
        for g, c, h in units:
            for side, parts, head in (("q", qs, h), ("k", ks, g)):
                for pole, v in parts.items():
                    vals = v[:, head, skip:, c]
                    mx, am = vals.max(dim=1)
                    lst = best.setdefault((g, c, h, side + pole), [])
                    for bi in range(vals.shape[0]):
                        lst.append((float(mx[bi]), idx[b0 + bi], int(am[bi]) + skip))
    return {key: sorted(v, reverse=True)[:k] for key, v in best.items()}


def ctx(tok, ids: torch.Tensor, pos: int, before: int = 10, after: int = 1) -> str:
    lo = max(0, pos - before)
    pieces = [tok.decode([int(i)]) for i in ids[lo : pos + after + 1]]
    pieces[pos - lo] = "⟪" + pieces[pos - lo] + "⟫"
    return "".join(pieces).replace("\n", "⏎").replace("|", "¦")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="allenai/olmicro-810m-base")
    ap.add_argument("--seq-len", type=int, default=512)
    ap.add_argument("--runs", nargs="+", required=True)
    ap.add_argument("--baseline", default=None, help="A canonical TGA run, for its work and its cards")
    ap.add_argument("--n-docs", type=int, default=32)
    ap.add_argument("--cards", type=int, default=3, help="Cards per layer")
    ap.add_argument("--tag", default=None, help="Suffix for the output files")
    ap.add_argument("--device", default=None, help="Torch device (the sums are float64, which MPS lacks; default: cuda, else cpu)")
    ap.add_argument("--card-runs", nargs="*", default=None, help="Runs to draw cards for (default: every --runs)")
    args = ap.parse_args()

    device = torch.device(args.device) if args.device else default_device()
    if device.type == "mps":
        device = torch.device("cpu")
    cache = TeacherCache(cache_dir(args.model, args.seq_len))
    idx = cache.eval_indices[: args.n_docs]
    tok = AutoTokenizer.from_pretrained(args.model)
    names = args.runs + ([args.baseline] if args.baseline else [])

    res: dict = {}
    for name in names:
        ckpt, layers = load_run(args.model, name, device)
        skip = int(ckpt["config"]["skip"])
        res[name] = {"ckpt": ckpt, "layers": layers, "skip": skip, "m": {}}
        for l, layer in layers.items():
            m = measure(layer, cache, l, idx, skip, device)
            if layer.split:
                m["untie"] = untie(ckpt["layers"][l], ckpt["init_q_proj"][l], ckpt["init_k_proj"][l])
            if layer.split and layer.act == "silu":
                m["lobes"] = lobes(layer, cache, l, idx, skip, device)
            res[name]["m"][l] = m
            print(f"{name} L{l}: work shares {[round(float(m['work'][i].sum() / m['work'].sum()), 3) for i in range(4)]}")

    L = sorted(res[names[0]]["layers"])
    lines = [f"# Pole-split TGA on {args.model}", "", f"{len(idx)} held-out documents, {args.seq_len} tokens.", ""]

    lines += [
        "## Fidelity",
        "",
        "| run | init layer KL | final layer KL (frozen) | e2e KL | e2e Δloss |",
        "|---|---:|---:|---:|---:|",
    ]
    for name in names:
        mt = res[name]["ckpt"]["metrics"]
        e2e = mt.get("frozen_e2e") or {}
        lines.append(
            f"| `{name}` | {mt['init_local']['mean_layer_kl']:.4f} | {mt['frozen_local']['mean_layer_kl']:.4f} | "
            f"{e2e.get('kl', float('nan')):.4f} | {e2e.get('dloss', float('nan')):+.4f} |"
        )

    lines += [
        "",
        "## Where the work goes",
        "",
        "Share of |work| by pole pairing, and the pairing's signed work (positive: it moves attention the way the score's "
        "sign says, toward keys whose pole is up for `++`/`−−`, away from them for `+−`/`−+`).",
        "",
        "| run | layer | ++ | +− | −+ | −− | signed ++ / +− / −+ / −− |",
        "|---|---|---:|---:|---:|---:|---|",
    ]
    for name in names:
        for l in L:
            m = res[name]["m"][l]
            tot = float(m["work"].sum())
            sh = [float(m["work"][i].sum()) / tot for i in range(4)]
            sg = [float(m["signed"][i].sum()) / tot for i in range(4)]
            lines.append(
                f"| `{name}` | L{l} | " + " | ".join(f"{v:.3f}" for v in sh) + " | " + " / ".join(f"{v:+.2f}" for v in sg) + " |"
            )

    lines += [
        "",
        "## How far the poles untie",
        "",
        "Per channel row (query rows per query head, key rows per KV head): cos(W⁻, −W⁺) is 1 when tied. Co-firing is the "
        "share of tokens where both poles' pre-activations are positive (0 when tied); corr is the two pre-activations' "
        "correlation (−1 when tied). Medians over channels, with the 10th percentile of the mirror cosine.",
        "",
        "| run | layer | side | mirror cos med (p10) | +pole cos to start | −pole cos to start | ‖W⁻‖/‖W⁺‖ | rate + / − | co-firing | corr |",
        "|---|---|---|---:|---:|---:|---:|---|---:|---:|",
    ]
    for name in args.runs:
        for l in L:
            m = res[name]["m"][l]
            if "untie" not in m:
                continue
            for side in "qk":
                u = m["untie"][side]
                med = lambda t: float(t.median())  # noqa: E731
                lines.append(
                    f"| `{name}` | L{l} | {side} | {med(u['mirror']):.3f} ({float(u['mirror'].quantile(0.1)):.3f}) | "
                    f"{med(u['plus_from_init']):.3f} | {med(u['minus_from_init']):.3f} | {med(u['norm_ratio']):.2f} | "
                    f"{med(m['rate'][side + '+']):.2f} / {med(m['rate'][side + '-']):.2f} | {med(m['both'][side]):.3f} | "
                    f"{med(m['corr'][side]):+.2f} |"
                )

    lines += [
        "",
        "## Firing",
        "",
        "Per pole side and layer: the mean firing rate over channels, the share of poles that never fire on these "
        "documents (dead), the shares firing on under 10% and over 50% of tokens, and the median threshold (keys in "
        "pinned standard deviations; 0 without thresholds).",
        "",
        "| run | layer | side | mean rate | dead | < 10% | > 50% | median θ |",
        "|---|---|---|---:|---:|---:|---:|---:|",
    ]
    live_rows = []
    for name in args.runs:
        for l in L:
            layer, m = res[name]["layers"][l], res[name]["m"][l]
            if not layer.split:
                continue
            for side in "qk":
                lp, lm = m["rate"][side + "+"].flatten() > LIVE, m["rate"][side + "-"].flatten() > LIVE
                both, one = lp & lm, lp ^ lm
                mir, corr = m["untie"][side]["mirror"].flatten(), m["corr"][side].flatten()
                med = lambda t: f"{float(t.median()):.2f}" if t.numel() else "—"  # noqa: E731
                live_rows.append(
                    f"| `{name}` | L{l} | {side} | {float(both.double().mean()):.2f} / {float(one.double().mean()):.2f} / "
                    f"{float((~lp & ~lm).double().mean()):.2f} | {med(mir[both])} | {med(corr[both])} | {med(mir[one])} |"
                )
            for side in SIDES:
                r = m["rate"][side].flatten()
                th = (
                    float(getattr(layer, f"{side[0]}_thresh" + ("_neg" if side[1] == "-" else "")).float().median())
                    if layer.thresh
                    else 0.0
                )
                lines.append(
                    f"| `{name}` | L{l} | {side} | {float(r.mean()):.3f} | {float((r < 1e-4).double().mean()):.3f} | "
                    f"{float((r < 0.1).double().mean()):.3f} | {float((r > 0.5).double().mean()):.3f} | {th:+.2f} |"
                )

    lines += [
        "",
        "## Live pairs",
        "",
        f"Channels by how many of a side's two poles fire on these documents (rate above {LIVE:g}), and the mirror "
        "cosine and pre-activation correlation of the pairs where both live (a dead pole's row gets no gradient through "
        "the KL and drifts, so the aggregate untying above mixes in dead rows).",
        "",
        "| run | layer | side | channels with 2 / 1 / 0 live poles | mirror cos, both live | corr, both live | mirror cos, one live |",
        "|---|---|---|---|---:|---:|---:|",
        *live_rows,
    ]

    lobe_rows = [
        f"| `{name}` | L{l} | "
        + " | ".join(f"{res[name]['m'][l]['lobes']['lobe'][sd]:.3f}" for sd in SIDES)
        + f" | {res[name]['m'][l]['lobes']['kl_own']:.4f} | {res[name]['m'][l]['lobes']['kl_relu']:.4f} |"
        for name in args.runs
        for l in L
        if "lobes" in res[name]["m"][l]
    ]
    if lobe_rows:
        lines += [
            "",
            "## Negative lobes",
            "",
            "For SiLU poles: each side's share of its |act| mass from pre-activations at or below the threshold (the lobe, "
            "where the pole counts as not firing), and the layer's attention KL on these documents with SiLU and with ReLU "
            "in its place (the lobes cut, nothing retrained).",
            "",
            "| run | layer | lobe q+ | lobe q− | lobe k+ | lobe k− | layer KL (SiLU) | layer KL (lobes cut) |",
            "|---|---|---:|---:|---:|---:|---:|---:|",
            *lobe_rows,
        ]

    summary = {
        name: {
            str(l): {
                "work_share": [float(res[name]["m"][l]["work"][i].sum() / res[name]["m"][l]["work"].sum()) for i in range(4)],
                "rate": {side: float(res[name]["m"][l]["rate"][side].mean()) for side in res[name]["m"][l]["rate"]},
                **(
                    {
                        side: {k: float(v.median()) for k, v in res[name]["m"][l]["untie"][side].items()}
                        for side in "qk"
                    }
                    if "untie" in res[name]["m"][l]
                    else {}
                ),
            }
            for l in L
        }
        for name in names
    }

    for name in args.runs if args.card_runs is None else args.card_runs:
        lines += ["", f"## Cards: `{name}`", ""]
        if args.baseline:
            lines += [f"Each card shows the split's four pole sides, then `{args.baseline}`'s channel of the same index.", ""]
        layers = res[name]["layers"]
        for l in L:
            layer = layers[l]
            m = res[name]["m"][l]
            G, KV, HD = layer.spec.gqa_groups, layer.spec.kv_heads, layer.spec.head_dim
            unit_work = m["work"].sum(0).view(KV, G, HD)
            flat = unit_work.sum(1).flatten()
            chosen = []
            for u in flat.argsort(descending=True)[: args.cards].tolist():
                g, c = divmod(u, HD)
                h = g * G + int(unit_work[g, :, c].argmax())
                chosen.append((g, c, h))
            tops = top_contexts(layer, cache, l, idx, res[name]["skip"], chosen, device)
            base_tops = None
            if args.baseline:
                bl = res[args.baseline]["layers"][l]
                base_tops = top_contexts(bl, cache, l, idx, res[args.baseline]["skip"], chosen, device)
            for g, c, h in chosen:
                w = m["work"][:, g * G : (g + 1) * G, c].sum(1)
                sh = (w / w.sum()).tolist()
                u = m["untie"]
                qrow, krow = h * HD + c, g * HD + c
                lines += [
                    f"### L{l} kv{g} c{c} (query head {h}): {100 * float(flat[g * HD + c] / flat.sum()):.1f}% of the layer's work",
                    "",
                    "pairing shares ++ {:.2f} · +− {:.2f} · −+ {:.2f} · −− {:.2f}; mirror cos q {:.2f}, k {:.2f}; "
                    "co-firing q {:.3f}, k {:.3f}; rates q {:.2f}/{:.2f}, k {:.2f}/{:.2f}".format(
                        *sh,
                        float(u["q"]["mirror"][qrow]),
                        float(u["k"]["mirror"][krow]),
                        float(m["both"]["q"][h, c]),
                        float(m["both"]["k"][g, c]),
                        float(m["rate"]["q+"][h, c]),
                        float(m["rate"]["q-"][h, c]),
                        float(m["rate"]["k+"][g, c]),
                        float(m["rate"]["k-"][g, c]),
                    ),
                    "",
                ]
                for side in ("k+", "k-", "q+", "q-"):
                    lines.append(f"- **{side}**")
                    for val, d, pos in tops[(g, c, h, side)]:
                        lines.append(f"  - `{val:+.2f}` {ctx(tok, cache.docs[d], pos)}")
                if base_tops is not None:
                    for side in ("k+", "q+"):
                        lines.append(f"- *canonical {side}*")
                        for val, d, pos in base_tops[(g, c, h, side)]:
                            lines.append(f"  - `{val:+.2f}` {ctx(tok, cache.docs[d], pos)}")
                lines.append("")

    stem = model_stem(args.model) + (f"_{args.tag}" if args.tag else "")
    (SUMMARY / f"pole_split_{stem}.md").write_text("\n".join(lines) + "\n")
    (SUMMARY / f"pole_split_{stem}.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(f"wrote {SUMMARY / f'pole_split_{stem}.md'}")


if __name__ == "__main__":
    main()
