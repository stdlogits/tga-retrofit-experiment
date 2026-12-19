"""Join the blind ratings (uniform sample) with the census: what do junk-rated ICA and TGA channels look like
functionally? Prints, per kind, rating groups against work share rank, single-ablation KL, sink share, kurtosis,
stability; and lists card ids per group for reading by eye."""
import glob
import json
import pathlib
import sys
from collections import defaultdict

import numpy as np

ROOT = str(pathlib.Path(__file__).resolve().parents[2])
D = f"{ROOT}/data/census"
BLIND = f"{ROOT}/data/blind"
MODELS = {"olmicro-810m-base": ("olmicro.json", "stab_olmicro.json"), "qwen3.5-2b": ("qwen.json", "stab_qwen.json")}

rat = defaultdict(list)
for f in glob.glob(f"{BLIND}/ratings/*.json"):
    x = json.load(open(f))
    if "content" in x:
        x = json.loads(x["content"])
    elif x.get("data"):
        x = x["data"]
    for r in x["ratings"]:
        rat[r["id"]].append((r["overall"], r.get("label", "")))

rows = []
for model, (f, fs) in MODELS.items():
    cen = json.load(open(f"{D}/{f}"))
    by = {(u["basis"], u["layer"], u["kv"], u["c"]): u for u in cen["units"]}
    # work rank within (basis, layer, kv)
    rank = {}
    grp = defaultdict(list)
    for u in cen["units"]:
        grp[(u["basis"], u["layer"], u["kv"])].append(u)
    for k, us in grp.items():
        live = [u for u in us if u["live"]]
        order = sorted(live, key=lambda u: -u["work"])
        for i, u in enumerate(order):
            rank[(k[0], k[1], k[2], u["c"])] = i / len(order)
    stab = {(s["layer"], s["kv"], s["c"]): s for s in json.load(open(f"{D}/{fs}"))}
    key = json.load(open(f"{BLIND}/key_{model}.json"))["units"]
    for uid, u in key.items():
        if u["kind"] not in ("ica", "tga") or uid not in rat:
            continue
        c = by.get((u["kind"], u["layer"], u["kv"], u["channel"]))
        if c is None:
            continue
        ov = [o for o, _ in rat[uid]]
        rows.append(dict(id=uid, model=model, kind=u["kind"], layer=u["layer"], kv=u["kv"], c=u["channel"],
                         ov=np.mean(ov), junk=sum(o <= 2 for o in ov) >= 3, clean=sum(o >= 4 for o in ov) >= 3,
                         wrank=rank.get((u["kind"], u["layer"], u["kv"], u["channel"]), np.nan), abl=c["abl"],
                         sink=c["sink"], self=c["self"], kurt=c["kurt"], live=c["live"],
                         stab=(stab[(u["layer"], u["kv"], u["channel"])]["stab"] if u["kind"] == "ica" else None),
                         kpass=c.get("kpass"), labels=[l for _, l in rat[uid]]))

for kind in ["ica", "tga"]:
    print(f"\n=== {kind} ({sum(r['kind'] == kind for r in rows)} rated units) ===")
    for name, sel in [("junk", lambda r: r["junk"]), ("mixed", lambda r: not r["junk"] and not r["clean"]),
                      ("clean", lambda r: r["clean"])]:
        g = [r for r in rows if r["kind"] == kind and sel(r)]
        if not g:
            continue
        f = lambda k: np.nanmedian([r[k] for r in g if r[k] is not None]) if any(r[k] is not None for r in g) else float("nan")
        print(f"{name:6s} n={len(g):2d} work-rank {f('wrank'):.2f} abl {f('abl'):.1e} sink {f('sink'):.2f} self {f('self'):.2f} "
              f"kurt {f('kurt'):5.1f} stab {f('stab'):.2f} kpass {f('kpass'):.2f}")
    print("  junk ids:", " ".join(f"{r['id']}({r['model'][:5]} L{r['layer']} w{r['wrank']:.2f} s{r['sink']:.2f} k{r['kurt']:.1f}"
                                 + (f" st{r['stab']:.2f}" if r['stab'] is not None else "") + ")"
                                 for r in rows if r["kind"] == kind and r["junk"]))
json.dump(rows, open(f"{D}/joined.json", "w"))
