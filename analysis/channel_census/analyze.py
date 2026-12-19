"""Summarize the channel census: per model and basis, how many channels are dead, workless, sinks, Gaussian or
unstable, how concentrated the work is, and how many channels the pattern needs."""
import json
import pathlib
import sys
from collections import defaultdict

import numpy as np

ROOT = str(pathlib.Path(__file__).resolve().parents[2])
D = f"{ROOT}/data/census"
MODELS = {"olmicro-810m-base": ("olmicro.json", "stab_olmicro.json"), "qwen3.5-2b": ("qwen.json", "stab_qwen.json")}
BASES = ["native", "rotated", "ica", "tga"]


def pct(x):
    return f"{100 * x:4.0f}%"


for model, (f, fs) in MODELS.items():
    r = json.load(open(f"{D}/{f}"))
    try:
        stab = {(s["layer"], s["kv"], s["c"]): s for s in json.load(open(f"{D}/{fs}"))}
    except FileNotFoundError:
        stab = {}
    U = defaultdict(list)
    for u in r["units"]:
        U[(u["basis"], u["layer"], u["kv"])].append(u)
    curves = {(c["basis"], c["layer"], c["kv"]): c for c in r["curves"]}
    heads = sorted({(l, g) for (_, l, g) in U})
    HD = len(U[("ica",) + heads[0]])
    print(f"\n=== {model}: {len(heads)} kv heads, head_dim {HD}, {r['n_docs']} held-out docs ===")
    hdr = f"{'basis':8s} {'null/dead':>9s} {'workless':>9s} {'abl<1e-4':>9s} {'sink>.5':>8s} {'self>.5':>8s} {'kurt<1':>7s} {'n50':>5s} {'n90':>5s} {'workPR':>7s} {'keep@.01':>9s} {'keep@ret':>9s}"
    print(hdr)
    for b in BASES:
        rows = [u for h in heads for u in U[(b,) + h]]
        n = len(rows)
        dead = sum(not u["live"] for u in rows)
        if b == "tga":
            dead = sum(u["kpass"] < 0.01 or u["kpass"] > 0.99 or max(u["qpass"]) < 0.01 for u in rows)
        n50, n90, prs, wl, k01, kret = [], [], [], 0, [], []
        for h in heads:
            hs = [u for u in U[(b,) + h] if u["live"]]
            w = np.array([u["work"] for u in hs])
            s = np.sort(w)[::-1] / w.sum()
            cs = np.cumsum(s)
            n50.append(int(np.searchsorted(cs, .5)) + 1)
            n90.append(int(np.searchsorted(cs, .9)) + 1)
            prs.append(w.sum() ** 2 / (w ** 2).sum())
            wl += int((s < 0.1 / len(hs)).sum())
            c = curves[(b,) + h]["kl"]
            ret = curves[("tga",) + h]["kl_teacher_vs_tga"]
            ks = sorted((int(k), v["kl"]) for k, v in c.items() if int(k) > 0)
            k01.append(next((k for k, v in ks if v <= .01), HD))
            kret.append(next((k for k, v in ks if v <= ret), HD))
        abl = np.array([u["abl"] for u in rows if u["live"]])
        print(f"{b:8s} {pct(dead / n):>9s} {pct(wl / n):>9s} {pct((abl < 1e-4).mean()):>9s} "
              f"{pct(np.mean([u['sink'] > .5 for u in rows])):>8s} {pct(np.mean([u['self'] > .5 for u in rows])):>8s} "
              f"{pct(np.mean([u['kurt'] < 1 for u in rows if u['live']])):>7s} {np.median(n50):5.0f} {np.median(n90):5.0f} "
              f"{np.median(prs):7.1f} {np.median(k01):9.0f} {np.median(kret):9.0f}")
    # per layer detail for ica and tga
    print("\nper layer (median over kv heads): n90 | workPR | keep-n for KL<=.01 | ICA stab>=.9 / <.5 | kurt<1")
    for l in sorted({h[0] for h in heads}):
        line = f"L{l:<3d}"
        for b in ["native", "ica", "tga"]:
            n90s, prs, k01 = [], [], []
            for h in [h for h in heads if h[0] == l]:
                hs = [u for u in U[(b,) + h] if u["live"]]
                w = np.array([u["work"] for u in hs])
                s = np.sort(w)[::-1] / w.sum()
                n90s.append(int(np.searchsorted(np.cumsum(s), .9)) + 1)
                prs.append(w.sum() ** 2 / (w ** 2).sum())
                ks = sorted((int(k), v["kl"]) for k, v in curves[(b,) + h]["kl"].items() if int(k) > 0)
                k01.append(next((k for k, v in ks if v <= .01), HD))
            line += f" | {b} {np.median(n90s):3.0f} {np.median(prs):5.1f} {np.median(k01):4.0f}"
        if stab:
            st = [s["stab"] for s in stab.values() if s["layer"] == l and s["live"]]
            line += f" | stab {pct(np.mean(np.array(st) >= .9))}/{pct(np.mean(np.array(st) < .5))}"
        ku = [u["kurt"] < 1 for h in heads if h[0] == l for u in U[("ica",) + h] if u["live"]]
        kt = [u["kurt"] < 1 for h in heads if h[0] == l for u in U[("tga",) + h]]
        line += f" | kurt<1 ica {pct(np.mean(ku))} tga {pct(np.mean(kt))}"
        print(line)
    # keep-n curves, mean over heads
    print("\nkeep-top-n attention KL (nats), median over kv heads; [best beta KL]")
    for b in BASES:
        ks = sorted({int(k) for h in heads for k in curves[(b,) + h]["kl"]})
        cells = []
        for k in ks:
            v = np.median([curves[(b,) + h]["kl"][str(k)]["kl"] for h in heads])
            vb = np.median([curves[(b,) + h]["kl"][str(k)]["kl_beta"] for h in heads])
            cells.append(f"{k}:{v:.3f}" + (f"[{vb:.3f}]" if vb < v * .9 else ""))
        print(f"{b:8s} " + " ".join(cells))
    print("retrofit's own local KL (teacher vs TGA), median over heads:",
          f"{np.median([curves[('tga',) + h]['kl_teacher_vs_tga'] for h in heads]):.3f}")
    # TGA specifics
    t = [u for h in heads for u in U[("tga",) + h]]
    qg = np.array([g for u in t for g in u["qgain"]])
    kp = np.array([u["kpass"] for u in t])
    qp = np.array([p for u in t for p in u["qpass"]])
    print(f"\nTGA: key pass rate quantiles (5/25/50/75/95%): {np.round(np.quantile(kp, [.05, .25, .5, .75, .95]), 2)}")
    print(f"TGA: query pass rate quantiles: {np.round(np.quantile(qp, [.05, .25, .5, .75, .95]), 2)}; "
          f"q_gain < .05: {pct((qg < .05).mean())}, < .2: {pct((qg < .2).mean())}, median {np.median(qg):.2f}")
    # ICA statistical junk: Gaussian and unstable
    if stab:
        ica = [u for h in heads for u in U[("ica",) + h] if u["live"]]
        st = np.array([stab[(u["layer"], u["kv"], u["c"])]["stab"] for u in ica])
        ku = np.array([u["kurt"] for u in ica])
        w = np.array([u["work"] for u in ica])
        nul = np.array([s["null"] for s in stab.values()])
        print(f"\nICA stability (best |corr| with an independent refit): median {np.median(st):.2f}; "
              f">=.9 {pct((st >= .9).mean())}, .5-.9 {pct(((st >= .5) & (st < .9)).mean())}, <.5 {pct((st < .5).mean())}; "
              f"rotation null median {np.median(nul):.2f}, >=.9 {pct((nul >= .9).mean())}")
        print(f"  corr(stab, kurt) {np.corrcoef(st, np.log1p(np.maximum(ku, 0)))[0, 1]:+.2f}, "
              f"corr(stab, log work) {np.corrcoef(st, np.log(w))[0, 1]:+.2f}")
        print(f"  unstable (<.5) and Gaussian (kurt<1): {pct(((st < .5) & (ku < 1)).mean())}; "
              f"their share of total |work| {(w[(st < .5) & (ku < 1)].sum() / w.sum()):.0%}")
