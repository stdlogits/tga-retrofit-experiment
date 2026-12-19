"""usage: legibility.py <repo root> <out.json>

Legibility census from the existing uniform blind sample: share of units each condition puts at each pooled rating."""
import json, glob, sys, collections
import numpy as np
root = sys.argv[1]
rows = []
for kdir, model in [("data/blind", "olmicro-810m-base"), ("data/blind", "qwen3.5-2b"), ("data/blind", "olmo-hybrid-7b")]:
    key = json.load(open(f"{root}/{kdir}/key_{model}.json"))["units"]
    rat = collections.defaultdict(list)
    for f in glob.glob(f"{root}/{kdir}/ratings/*__{model}_*.json"):
        x = json.load(open(f))
        if "content" in x: x = json.loads(x["content"])
        elif x.get("data"): x = x["data"]
        for r in x["ratings"]:
            rat[r["id"]].append(r["overall"])
    for uid, u in key.items():
        if uid in rat:
            rows.append(dict(model=model, kind=u["kind"], layer=u["layer"], kv=u["kv"], c=u["channel"], work=u["work_share"],
                             null=u.get("is_nullspace", False), ov=float(np.mean(rat[uid])), n=len(rat[uid]),
                             low=sum(x <= 2 for x in rat[uid]), high=sum(x >= 4 for x in rat[uid])))
json.dump(rows, open(sys.argv[2], "w"))
print(f"{'model':18s} {'kind':8s} n   mean  junk(>=3/4 raters<=2)  mixed  clean(>=3/4 raters>=4)  null  ")
for model in ["olmicro-810m-base", "qwen3.5-2b", "olmo-hybrid-7b"]:
    for kind in ["ica", "tga", "rotated"]:
        r = [x for x in rows if x["model"] == model and x["kind"] == kind]
        n = len(r); junk = sum(x["low"] >= 3 for x in r); clean = sum(x["high"] >= 3 for x in r)
        print(f"{model:18s} {kind:8s} {n:3d} {np.mean([x['ov'] for x in r]):.2f}  {junk/n:5.0%}                 {(n-junk-clean)/n:5.0%}  {clean/n:5.0%}                   {sum(x['null'] for x in r)}")
# work share vs rating: junk share by work tercile (pooled models), per kind
print("\njunk share by work-share tercile within (model, kind), pooled over models")
for kind in ["ica", "tga", "rotated"]:
    out = []
    for t in range(3):
        sel = []
        for model in ["olmicro-810m-base", "qwen3.5-2b", "olmo-hybrid-7b"]:
            r = sorted([x for x in rows if x["model"] == model and x["kind"] == kind], key=lambda x: x["work"])
            k = len(r); sel += r[t * k // 3:(t + 1) * k // 3]
        out.append(f"T{t+1}: junk {sum(x['low']>=3 for x in sel)/len(sel):4.0%} clean {sum(x['high']>=3 for x in sel)/len(sel):4.0%} mean {np.mean([x['ov'] for x in sel]):.2f}")
    print(f"{kind:8s}", " | ".join(out))
