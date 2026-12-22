"""The pole split read as neurons: each head's ``2·HD`` poles with their decoder ``D`` (``[I | −I]`` when fixed,
learned under ``--decoder``), measured the same way for both.

Per run and layer, on held-out documents:

- sparsity: each neuron's firing rate, the dead share, first-token neurons (silent past ``skip`` but firing at the
  first position, the attention sink, which the rate penalty never sees), neurons firing per token, and how many neurons carry 90% of
  what a token's query or key is written from (``|ẑ_a| · ‖d_a‖``, ``ẑ`` the activation after the side's RMS norm);
- the decoder: each neuron's write direction against its start (``±e_c``), against its mirror partner's, and its
  largest overlap with any other neuron's in the head (0 for the fixed decoder, whose directions are the axes);
- work: a query neuron's ``Σ_i |ẑq_ia · (g ⊙ d_a) · (Σ_j A_ij k_j − mean_{j≤i} k_j)|``, a key neuron's likewise, and
  each query–key pair's net work ``|Σ_i ẑq_ia · ⟨g ⊙ d_a, d_b⟩ · (Σ_j A_ij ẑk_jb − mean_{j≤i} ẑk_jb)|`` (the census's
  work, §10, split by neuron and by pair);
- shared directions: a neuron's siblings are the neurons of its head writing within ``cos > SIB`` of its direction; a
  signed axis's writers are the neurons writing within ``cos > SIB`` of ``±e_c``, and the axis fires where any writer
  does (under the fixed decoder each axis has one writer, its pole), so a dense axis can be one dense neuron or several
  sparse ones tiling it;
- the constant part: each head's mean pre-norm write ``m`` over tokens past ``skip``, its share ``‖m‖² / mean ‖D z‖²``,
  and the neurons writing within ``cos > SIB`` of it, with the rate at which any of them fires;
- cards for the pairs with the most work: the query neuron's and the key neuron's top contexts.

Usage::

    python analysis/pole_split/neurons.py --runs split_relu_rate1_s4000_ref2k split_relu_dec_rate1_s4000_ref2k --tag dec
"""

from __future__ import annotations

import argparse
import json
import pathlib
import sys

import torch
from transformers import AutoTokenizer

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from pole_split import ctx, load_run, lobes  # noqa: E402
from tga_retrofit.adapter import causal_mask  # noqa: E402
from tga_retrofit.cache import TeacherCache  # noqa: E402
from tga_retrofit.paths import SUMMARY, cache_dir, model_stem  # noqa: E402
from tga_retrofit.tga import TGALayer  # noqa: E402

LIVE = 1e-3
SIB = 0.5


def side_parts(layer: TGALayer, x: torch.Tensor) -> dict:
    """Neuron activations before and after each side's RMS norm, the gained decoders, q, k and attention."""
    sp = layer.spec
    pre = layer.poles(x)
    zq, zk = layer.neurons(pre)  # [B, T, heads, 2HD]
    dq, dk = layer.decoders()  # [heads, HD, 2HD]
    gq = dq * layer.q_gain.float()[:, :, None]  # q_gain ⊙ d_a, per head
    qa = torch.einsum("bthn,hdn->bthd", zq, dq)
    ka = torch.einsum("bthn,hdn->bthd", zk, dk)
    rq = torch.rsqrt(qa.pow(2).mean(-1, keepdim=True) + layer.norm_eps)
    rk = torch.rsqrt(ka.pow(2).mean(-1, keepdim=True) + layer.norm_eps)
    q, k = layer.qk_from_poles(pre)  # [B, H, T, HD], [B, KV, T, HD]
    T = x.shape[1]
    A = layer.logp(q, k, causal_mask(T, x.device, sliding_window=sp.sliding_window)).exp()
    return {"zq": zq, "zk": zk, "hq": zq * rq, "hk": zk * rk, "gq": gq, "dk": dk, "q": q, "k": k, "A": A}


@torch.no_grad()
def measure(layer: TGALayer, cache: TeacherCache, l: int, idx: list[int], skip: int, device, bs: int = 4) -> dict:
    sp = layer.spec
    H, KV, G, HD = sp.q_heads, sp.kv_heads, sp.gqa_groups, sp.head_dim
    N = 2 * HD
    dt = torch.float64
    fire = {s: torch.zeros(H if s == "q" else KV, N, device=device, dtype=dt) for s in "qk"}
    first = {s: torch.zeros_like(fire[s]) for s in "qk"}
    first_act = {s: torch.zeros_like(fire[s]) for s in "qk"}
    active = {s: 0.0 for s in "qk"}
    carry = {s: 0.0 for s in "qk"}
    silent = {s: 0.0 for s in "qk"}
    nwork = {"q": torch.zeros(H, N, device=device, dtype=dt), "k": torch.zeros(KV, N, device=device, dtype=dt)}
    pair = torch.zeros(H, N, N, device=device, dtype=dt)
    ntok = {s: 0 for s in "qk"}
    writers = {}
    for s, D in zip("qk", layer.decoders()):
        Dn = D / D.norm(dim=1, keepdim=True).clamp_min(1e-12)  # [heads, HD, N]
        writers[s] = torch.cat([Dn > SIB, -Dn > SIB], dim=1).float()  # [heads, 2HD signed axes, N]
    axis_fire = {s: torch.zeros(H if s == "q" else KV, N, device=device, dtype=dt) for s in "qk"}
    n = 0
    for b0 in range(0, len(idx), bs):
        x = cache.load_x(l, idx[b0 : b0 + bs], device=device).float()
        P = side_parts(layer, x)
        B, T = x.shape[:2]
        sl = slice(skip, None)
        for s in "qk":
            z = P["z" + s][:, sl]  # [B, T', heads, N]
            fire[s] += (z > 0).sum(dim=(0, 1)).to(dt)
            axis_fire[s] += (torch.einsum("bthn,hjn->bthj", (z > 0).float(), writers[s]) > 0).sum(dim=(0, 1)).to(dt)
            z0 = P["z" + s][:, 0]  # [B, heads, N]
            first[s] += (z0 > 0).sum(0).to(dt)
            first_act[s] += z0.sum(0).to(dt)
            active[s] += float((z > 0).sum(-1).to(dt).sum())
            norms = (P["gq"] if s == "q" else P["dk"]).norm(dim=1)  # [heads, N]
            w = (P["h" + s][:, sl].abs() * norms).flatten(0, 2)  # [rows, N]
            w = w.sort(dim=-1, descending=True).values
            tot = w.sum(-1, keepdim=True)
            on = tot.squeeze(-1) > 1e-12
            need = ((w.cumsum(-1) / tot.clamp_min(1e-12)) < 0.9).sum(-1).add(1)
            carry[s] += float(need[on].to(dt).sum())
            silent[s] += float((~on).to(dt).sum())
            ntok[s] += z.shape[0] * z.shape[1] * z.shape[2]
        # deviations of the attended keys from the causal mean, per query head: Σ_j A_ij v_j − mean_{j≤i} v_j
        cnt = torch.arange(1, T + 1, device=device, dtype=torch.float32)[None, None, :, None]
        hk = P["hk"].transpose(1, 2)  # [B, KV, T, N]
        hk_rep = hk.repeat_interleave(G, dim=1) if G > 1 else hk
        dz = P["A"] @ hk_rep - (hk_rep.cumsum(2) / cnt)  # [B, H, T, N]
        k_rep = P["k"].repeat_interleave(G, dim=1) if G > 1 else P["k"]
        dkv = P["A"] @ k_rep - (k_rep.cumsum(2) / cnt)  # [B, H, T, HD]
        hq = P["hq"].transpose(1, 2)  # [B, H, T, N]
        dk_rep = P["dk"].repeat_interleave(G, dim=0) if G > 1 else P["dk"]  # [H, HD, N]
        scale = sp.scaling
        # query neuron a: ẑq_ia · (g ⊙ d_a) · dkv_i
        proj = torch.einsum("bhtd,hdn->bhtn", dkv, P["gq"])
        nwork["q"] += (hq * proj * scale)[:, :, skip:].abs().sum(dim=(0, 2)).to(dt)
        # key neuron b: (q_i · d_b) · dz_ib
        qd = torch.einsum("bhtd,hdn->bhtn", P["q"], dk_rep)
        kw = (qd * dz * scale)[:, :, skip:].abs().sum(dim=(0, 2)).to(dt)  # [H, N]
        nwork["k"] += kw.view(KV, G, N).sum(1)
        # pairs: Σ_i ẑq_ia · dz_ib, times ⟨g ⊙ d_a, d_b⟩
        gram = torch.einsum("hda,hdb->hab", P["gq"], dk_rep)  # [H, N, N]
        co = torch.einsum("zhta,zhtc->hac", hq[:, :, skip:], dz[:, :, skip:])
        pair += (co * gram * scale).to(dt)
        n += B
    out = {
        "rate": {s: (fire[s] / (ntok[s] / fire[s].shape[0])).cpu() for s in "qk"},
        "axis_rate": {s: (axis_fire[s] / (ntok[s] / fire[s].shape[0])).cpu() for s in "qk"},
        "writers": {s: v.cpu() for s, v in writers.items()},
        "first": {s: (first[s] / n).cpu() for s in "qk"},
        "first_act": {s: (first_act[s] / first[s].clamp_min(1)).cpu() for s in "qk"},
        "active": {s: active[s] / ntok[s] for s in "qk"},
        "carry90": {s: carry[s] / max(ntok[s] - silent[s], 1) for s in "qk"},
        "silent": {s: silent[s] / ntok[s] for s in "qk"},
        "nwork": {s: v.cpu() for s, v in nwork.items()},
        "pair": pair.abs().cpu(),
    }
    return out


@torch.no_grad()
def constant_part(layer: TGALayer, cache: TeacherCache, l: int, idx: list[int], skip: int, device, bs: int = 4) -> dict:
    """Each head's mean pre-norm write per side, its share of the write's mean square, and the neurons writing it."""
    dq, dk = layer.decoders()
    D = {"q": dq, "k": dk}
    acc = {s: 0.0 for s in "qk"}
    sq = {s: 0.0 for s in "qk"}
    zs = {s: [] for s in "qk"}
    n = 0
    for b0 in range(0, len(idx), bs):
        x = cache.load_x(l, idx[b0 : b0 + bs], device=device).float()
        zq, zk = layer.neurons(layer.poles(x))
        for s, z in (("q", zq), ("k", zk)):
            z = z[:, skip:]
            w = torch.einsum("bthn,hdn->bthd", z, D[s])  # [B, T', heads, HD]
            acc[s] = acc[s] + w.sum(dim=(0, 1)).double()
            sq[s] = sq[s] + w.pow(2).sum(-1).sum(dim=(0, 1)).double()
            zs[s].append(z > 0)
            if s == "q":
                n += z.shape[0] * z.shape[1]
    out = {}
    for s in "qk":
        mean = acc[s] / n  # [heads, HD]
        share = mean.pow(2).sum(-1) / (sq[s] / n)  # [heads]
        Dn = D[s] / D[s].norm(dim=1, keepdim=True).clamp_min(1e-12)
        mn = (mean / mean.norm(dim=-1, keepdim=True).clamp_min(1e-12)).float()
        cos = torch.einsum("hdn,hd->hn", Dn, mn)  # [heads, N]
        writers = cos > SIB
        fired = torch.cat(zs[s])  # [docs, T', heads, N]
        rates = fired.float().mean(dim=(0, 1))
        live_writers = writers & (rates > LIVE)
        union = (fired & live_writers).any(-1).float().mean(dim=(0, 1))  # [heads]
        busiest = torch.where(live_writers, rates, torch.zeros_like(rates)).amax(-1)
        out[s] = {
            "share": share.float(),
            "writers": live_writers.sum(-1).float(),
            "union": union,
            "busiest": busiest,
        }
    return out


@torch.no_grad()
def decoder_stats(layer: TGALayer) -> dict:
    """Each neuron's write direction against its start, its mirror partner's, and the others' in its head."""
    sp = layer.spec
    HD = sp.head_dim
    out = {}
    for s, D in zip("qk", layer.decoders()):
        D = D.cpu()
        Dn = D / D.norm(dim=1, keepdim=True).clamp_min(1e-12)  # [heads, HD, N]
        eye = torch.eye(HD)
        start = torch.cat([eye, -eye], dim=1)
        to_start = (Dn * start).sum(1)  # [heads, N]
        mirror = -(Dn[:, :, :HD] * Dn[:, :, HD:]).sum(1)  # [heads, HD]
        gram = (Dn.transpose(1, 2) @ Dn).abs()  # [heads, N, N]
        N = 2 * HD
        mask = torch.eye(N, dtype=torch.bool)
        mask |= torch.roll(torch.eye(N, dtype=torch.bool), HD, dims=1)
        gram = gram.masked_fill(mask, 0.0)
        out[s] = {"to_start": to_start, "mirror": mirror, "overlap": gram.max(-1).values}
    return out


@torch.no_grad()
def top_contexts(layer: TGALayer, cache: TeacherCache, l: int, idx: list[int], skip: int, picks: list, device, bs=4):
    """Top five documents (each at its strongest position) for each ``(side, head, neuron)`` in ``picks``."""
    best = {p: [] for p in picks}
    for b0 in range(0, len(idx), bs):
        docs = idx[b0 : b0 + bs]
        x = cache.load_x(l, docs, device=device).float()
        zq, zk = layer.neurons(layer.poles(x))
        for p in picks:
            s, h, a = p
            z = (zq if s == "q" else zk)[:, skip:, h, a]  # [B, T']
            v, pos = z.max(dim=1)
            for bi, d in enumerate(docs):
                best[p].append((float(v[bi]), d, int(pos[bi]) + skip))
    return {p: sorted(v, reverse=True)[:5] for p, v in best.items()}


def first_token(m: dict, s: str) -> torch.Tensor:
    """Neurons silent past ``skip`` that fire at the first position in nine documents of ten or more."""
    return (m["rate"][s] <= LIVE) & (m["first"][s] >= 0.9)


def name_neuron(s: str, h: int, a: int, HD: int) -> str:
    return f"{s}{'+' if a < HD else '−'}{a % HD} of {'Q' if s == 'q' else 'KV'}{h}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="allenai/olmicro-810m-base")
    ap.add_argument("--seq-len", type=int, default=512)
    ap.add_argument("--runs", nargs="+", required=True)
    ap.add_argument("--card-runs", nargs="*", default=None, help="Runs to draw cards for (default: every --runs)")
    ap.add_argument("--n-docs", type=int, default=32)
    ap.add_argument("--pairs", type=int, default=4, help="Pair cards per layer")
    ap.add_argument("--sparse", type=int, default=0, help="Cards per layer and side for the sparse neurons (≤ 10%) with the most work")
    ap.add_argument("--tag", default=None)
    args = ap.parse_args()

    device = torch.device("cpu")
    cache = TeacherCache(cache_dir(args.model, args.seq_len))
    idx = cache.eval_indices[: args.n_docs]
    tok = AutoTokenizer.from_pretrained(args.model)

    res = {}
    for name in args.runs:
        ckpt, layers = load_run(args.model, name, device)
        skip = int(ckpt["config"]["skip"])
        res[name] = {"ckpt": ckpt, "layers": layers, "skip": skip, "m": {}, "d": {}}
        for l, layer in layers.items():
            res[name]["m"][l] = measure(layer, cache, l, idx, skip, device)
            res[name]["d"][l] = decoder_stats(layer)
            res[name].setdefault("c", {})[l] = constant_part(layer, cache, l, idx[:16], skip, device)
            if layer.act == "silu":
                res[name].setdefault("lobes", {})[l] = lobes(layer, cache, l, idx[:16], skip, device)
            m = res[name]["m"][l]
            print(f"{name} L{l}: active q {m['active']['q']:.1f} k {m['active']['k']:.1f}; carry90 q {m['carry90']['q']:.1f}")

    L = sorted(res[args.runs[0]]["layers"])
    HD = res[args.runs[0]]["layers"][L[0]].spec.head_dim
    N = 2 * HD
    lines = [
        f"# The pole split as neurons: {args.model}",
        "",
        f"{len(idx)} held-out documents, {args.seq_len} tokens; {N} neurons per head (the `+` poles, then the `−`). A neuron is "
        f"live if it fires on more than {LIVE:g} of tokens.",
        "",
        "## Fidelity",
        "",
        "| run | decoder | λ | final layer KL (frozen) | e2e KL | e2e Δloss |",
        "|---|---|---:|---:|---:|---:|",
    ]
    for name in args.runs:
        cfg, mt = res[name]["ckpt"]["config"], res[name]["ckpt"]["metrics"]
        e2e = mt.get("frozen_e2e") or {}
        lines.append(
            f"| `{name}` | {'learned' if cfg.get('decoder') else 'fixed'} | {cfg.get('rate_lambda', 0):g} | "
            f"{mt['frozen_local']['mean_layer_kl']:.4f} | {e2e.get('kl', float('nan')):.4f} | {e2e.get('dloss', float('nan')):+.4f} |"
        )

    lines += [
        "",
        "## Sparsity",
        "",
        f"Per side and head: neurons firing per token (of {N}), the neurons carrying 90% of a token's written mass (over "
        "tokens where any fires), the share of tokens where none fires (silent), the mean rate, the dead share, "
        "first-token neurons per head (silent past `skip`, firing at the first position: not counted as dead), and the "
        "share of the side's neuron work in its top 3% of neurons; then dense neurons (rate over 50%) as a share of live "
        "ones and the share of the side's work they carry. Rates and work count positions past `skip`.",
        "",
        "| run | layer | side | firing per token | carry 90% | silent | mean rate | dead | first-token per head | work in top 3% | dense / live | dense work |",
        "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    summary = {}
    for name in args.runs:
        summary[name] = {}
        for l in L:
            m = res[name]["m"][l]
            summary[name][str(l)] = {}
            for s in "qk":
                r = m["rate"][s].flatten()
                w = m["nwork"][s].flatten().sort(descending=True).values
                top = float(w[: max(1, round(0.03 * w.numel()))].sum() / w.sum().clamp_min(1e-12))
                row = {
                    "active": m["active"][s],
                    "carry90": m["carry90"][s],
                    "silent": m["silent"][s],
                    "rate": float(r.mean()),
                    "dead": float(((m["rate"][s] <= LIVE) & ~first_token(m, s)).double().mean()),
                    "first_token": float(first_token(m, s).double().sum(-1).mean()),
                    "dense": float((m["rate"][s] > 0.5).double().sum() / (m["rate"][s] > LIVE).double().sum().clamp_min(1)),
                    "dense_work": float(m["nwork"][s][m["rate"][s] > 0.5].sum() / m["nwork"][s].sum().clamp_min(1e-12)),
                    "work_top3": top,
                }
                summary[name][str(l)][s] = row
                lines.append(
                    f"| `{name}` | L{l} | {s} | {row['active']:.1f} | {row['carry90']:.1f} | {row['silent']:.3f} | {row['rate']:.3f} | "
                    f"{row['dead']:.3f} | {row['first_token']:.1f} | {top:.3f} | {row['dense']:.2f} | {row['dense_work']:.2f} |"
                )

    lines += [
        "",
        "## Rates of live neurons",
        "",
        "Quantiles of the live neurons' firing rates per side, the shares of live neurons firing on more than 7%, 10% "
        "and 50% of tokens, and the share of the side's work carried by live neurons firing on 10% or fewer.",
        "",
        "| run | layer | side | p10 | p50 | p90 | max | > 7% | > 10% | > 50% | work ≤ 10% |",
        "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for name in args.runs:
        for l in L:
            m = res[name]["m"][l]
            for s in "qk":
                r = m["rate"][s].flatten()
                r = r[r > LIVE].double()
                if not r.numel():
                    continue
                qs = [float(r.quantile(t)) for t in (0.1, 0.5, 0.9)]
                over = [float((r > t).double().mean()) for t in (0.07, 0.1, 0.5)]
                rr, w = m["rate"][s], m["nwork"][s]
                sparse_work = float(w[(rr > LIVE) & (rr <= 0.1)].sum() / w.sum().clamp_min(1e-12))
                summary[name][str(l)][s].update(
                    {"p50": qs[1], "p90": qs[2], "over7": over[0], "over10": over[1], "sparse_work": sparse_work}
                )
                lines.append(
                    f"| `{name}` | L{l} | {s} | {qs[0]:.3f} | {qs[1]:.3f} | {qs[2]:.3f} | {float(r.max()):.3f} | "
                    + " | ".join(f"{o:.2f}" for o in over)
                    + f" | {sparse_work:.2f} |"
                )

    lines += [
        "",
        "## Shared directions",
        "",
        f"Siblings write within cos {SIB:g} of a neuron's direction in its head; a signed axis's writers write within cos "
        f"{SIB:g} of `±e_c`, and the axis fires where any of them does. Per side: the share of live neurons with a live "
        "sibling; dense axes per head (firing on more than half of tokens); and, over dense axes, the median count of live "
        "writers, the median of the busiest writer's rate, and the median of the axis's rate over the sum of its writers' "
        "rates (1 when the writers never fire together).",
        "",
        "| run | layer | side | live with a sibling | dense axes per head | writers per dense axis | busiest writer's rate | axis rate / summed rates |",
        "|---|---|---|---:|---:|---:|---:|---:|",
    ]
    for name in args.runs:
        layer_set = res[name]["layers"]
        for l in L:
            m = res[name]["m"][l]
            for s, D in zip("qk", layer_set[l].decoders()):
                D = D.detach().cpu()
                Dn = D / D.norm(dim=1, keepdim=True).clamp_min(1e-12)
                r = m["rate"][s].double()
                live = r > LIVE
                sib = (Dn.transpose(1, 2) @ Dn > SIB) & live[:, None, :] & ~torch.eye(N, dtype=torch.bool)
                has_sib = float((sib.any(-1) & live).double().sum() / live.double().sum().clamp_min(1))
                ar = m["axis_rate"][s].double()
                w = m["writers"][s].bool() & live[:, None, :]  # [heads, 2HD, N]
                dense = ar > 0.5
                n_w = w.double().sum(-1)[dense]
                busiest = torch.where(w, r[:, None, :], torch.zeros_like(r[:, None, :])).amax(-1)[dense]
                summed = torch.where(w, r[:, None, :], torch.zeros_like(r[:, None, :])).sum(-1)[dense]
                ratio = (ar[dense] / summed.clamp_min(1e-12)) if dense.any() else torch.zeros(0)
                med = lambda t: f"{float(t.median()):.2f}" if t.numel() else "—"  # noqa: E731
                summary[name][str(l)][s].update(
                    {"has_sibling": has_sib, "dense_axes": float(dense.double().sum(-1).mean())}
                )
                lines.append(
                    f"| `{name}` | L{l} | {s} | {has_sib:.2f} | {float(dense.double().sum(-1).mean()):.1f} | "
                    f"{med(n_w)} | {med(busiest)} | {med(ratio)} |"
                )

    silu_runs = [name for name in args.runs if res[name].get("lobes")]
    if silu_runs:
        lines += [
            "",
            "## Negative lobes",
            "",
            "SiLU runs: each pole side's share of its |act| mass from pre-activations at or below the threshold (the lobe, "
            "which the rate never counts), and the layer's attention KL with its own act and with ReLU in its place "
            "(the lobes cut, nothing retrained), over 16 documents.",
            "",
            "| run | layer | lobe share q+ / k+ / q− / k− | layer KL | layer KL, lobes cut |",
            "|---|---|---|---:|---:|",
        ]
        for name in silu_runs:
            for l in L:
                lb = res[name]["lobes"][l]
                summary[name][str(l)]["lobes"] = lb
                lines.append(
                    f"| `{name}` | L{l} | " + " / ".join(f"{lb['lobe'][k]:.2f}" for k in ("q+", "k+", "q-", "k-"))
                    + f" | {lb['kl_own']:.4f} | {lb['kl_relu']:.3f} |"
                )

    lines += [
        "",
        "## The constant part",
        "",
        "Each head's mean pre-norm write over tokens past `skip` (16 documents): its share of the write's mean square, the "
        f"live neurons writing within cos {SIB:g} of it, the rate at which any of them fires, and the busiest one's rate. "
        "Medians over heads.",
        "",
        "| run | layer | side | constant share | its writers | any writer fires | busiest writer |",
        "|---|---|---|---:|---:|---:|---:|",
    ]
    for name in args.runs:
        for l in L:
            for s in "qk":
                c = res[name]["c"][l][s]
                row = {k: float(v.median()) for k, v in c.items()}
                summary[name][str(l)][s].update({f"const_{k}": v for k, v in row.items()})
                lines.append(
                    f"| `{name}` | L{l} | {s} | {row['share']:.2f} | {row['writers']:.0f} | {row['union']:.2f} | {row['busiest']:.2f} |"
                )

    lines += [
        "",
        "## The decoder",
        "",
        "Over live neurons: cos of each write direction to its start (`±e_c`); the mirror cos of a channel's two neurons "
        "(1 at the start) where both live; and each neuron's largest |cos| with another neuron's direction in its head, "
        "apart from its mirror partner (0 for the fixed decoder). Medians, with the 90th percentile of the overlap.",
        "",
        "| run | layer | side | cos to start | mirror cos (both live) | overlap med (p90) |",
        "|---|---|---|---:|---:|---:|",
    ]
    for name in args.runs:
        for l in L:
            m, d = res[name]["m"][l], res[name]["d"][l]
            for s in "qk":
                live = m["rate"][s] > LIVE  # [heads, N]
                both = live[:, :HD] & live[:, HD:]
                ts, mi, ov = d[s]["to_start"][live], d[s]["mirror"][both], d[s]["overlap"][live]
                med = lambda t: f"{float(t.median()):.2f}" if t.numel() else "—"  # noqa: E731
                p90 = f"{float(ov.quantile(0.9)):.2f}" if ov.numel() else "—"
                lines.append(f"| `{name}` | L{l} | {s} | {med(ts)} | {med(mi)} | {med(ov)} ({p90}) |")
                summary[name][str(l)][s].update(
                    {"to_start": float(ts.median()) if ts.numel() else None, "overlap": float(ov.median()) if ov.numel() else None}
                )

    for name in args.runs if args.card_runs is None else args.card_runs:
        lines += ["", f"## Pair cards: `{name}`", ""]
        lines += [
            "The query–key pairs with the most net work in each layer: the query neuron's top contexts, then the key "
            "neuron's. `±c` names the axis a neuron started on.",
            "",
        ]
        layers = res[name]["layers"]
        for l in L:
            layer, m, d = layers[l], res[name]["m"][l], res[name]["d"][l]
            G = layer.spec.gqa_groups
            ft = {s: first_token(m, s) for s in "qk"}
            P = m["pair"]  # [H, N, N]
            tot = float(P.sum())
            flat = P.flatten().argsort(descending=True)[: args.pairs].tolist()
            chosen = []
            for f in flat:
                h, rest = divmod(f, N * N)
                a, b = divmod(rest, N)
                chosen.append((h, a, b, float(P[h, a, b]) / tot))
            picks = sorted({("q", h, a) for h, a, _, _ in chosen if not ft["q"][h, a]} | {("k", h // G, b) for h, _, b, _ in chosen if not ft["k"][h // G, b]})
            tops = top_contexts(layer, cache, l, idx, res[name]["skip"], picks, device)
            def cards(s, hh, nn):
                if ft[s][hh, nn]:
                    return [f"  - first-token neuron: fires at position 0 only, mean activation {float(m['first_act'][s][hh, nn]):.2f}"]
                return [f"  - `{v:+.2f}` {ctx(tok, cache.docs[dd], pos)}" for v, dd, pos in tops[(s, hh, nn)]]

            for h, a, b, share in chosen:
                g = h // G
                lines += [
                    f"### L{l}: {name_neuron('q', h, a, HD)} → {name_neuron('k', g, b, HD)}: {100 * share:.1f}% of the layer's pair work",
                    "",
                    f"rates q {float(m['rate']['q'][h, a]):.3f}, k {float(m['rate']['k'][g, b]):.3f}; "
                    f"cos to start q {float(d['q']['to_start'][h, a]):.2f}, k {float(d['k']['to_start'][g, b]):.2f}",
                    "",
                    "- **query**",
                    *cards("q", h, a),
                    "- **key**",
                    *cards("k", g, b),
                    "",
                ]

    for name in (args.runs if args.card_runs is None else args.card_runs) if args.sparse else ():
        lines += ["", f"## Sparse neuron cards: `{name}`", ""]
        lines += [
            f"Per layer and side, the {args.sparse} live neurons firing on 10% of tokens or fewer with the most work, "
            "with each one's share of its side's work.",
            "",
        ]
        layers = res[name]["layers"]
        for l in L:
            layer, m = layers[l], res[name]["m"][l]
            picks, shares = [], {}
            for s in "qk":
                rr, w = m["rate"][s], m["nwork"][s]
                masked = torch.where((rr > LIVE) & (rr <= 0.1), w, torch.zeros_like(w))
                for f in masked.flatten().argsort(descending=True)[: args.sparse].tolist():
                    hh, nn = divmod(f, N)
                    picks.append((s, hh, nn))
                    shares[(s, hh, nn)] = float(w[hh, nn] / w.sum())
            tops = top_contexts(layer, cache, l, idx, res[name]["skip"], picks, device)
            for s, hh, nn in picks:
                lines += [
                    f"### L{l}: {name_neuron(s, hh, nn, HD)}: rate {float(m['rate'][s][hh, nn]):.3f}, "
                    f"{100 * shares[(s, hh, nn)]:.2f}% of the side's work",
                    "",
                    *[f"- `{v:+.2f}` {ctx(tok, cache.docs[dd], pos)}" for v, dd, pos in tops[(s, hh, nn)]],
                    "",
                ]

    stem = model_stem(args.model) + (f"_{args.tag}" if args.tag else "")
    (SUMMARY / f"neurons_{stem}.md").write_text("\n".join(lines) + "\n")
    (SUMMARY / f"neurons_{stem}.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(f"wrote {SUMMARY / f'neurons_{stem}.md'}")


if __name__ == "__main__":
    main()
