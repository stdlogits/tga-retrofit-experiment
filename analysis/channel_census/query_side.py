"""The query side of the key-fitted ICA under grouped attention: for each key channel c, the dual query coordinate in
each of the G query heads that read it. Per channel: kurtosis per head, token-wise |corr| between heads' query
coordinates, each head's share of the channel's work, and |corr| between key and query kurtosis over channels.
usage: query_side.py <model> [n_docs]"""
import pathlib
import sys

import numpy as np
import torch

from tga_retrofit.adapter import TeacherAttention, apply_rope
from tga_retrofit.cache import TeacherCache

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from census import ROOT, RUNS  # noqa: E402

dev = torch.device("mps")


def kurt(x):  # x [N, C]
    x = x - x.mean(0)
    return (x.pow(4).mean(0) / x.pow(2).mean(0).pow(2).clamp_min(1e-30) - 3).cpu().numpy()


@torch.no_grad()
def main(model, n_docs=16):
    cdir, ipath, _ = RUNS[model]
    cache = TeacherCache(f"{ROOT}/{cdir}")
    ica = torch.load(f"{ROOT}/{ipath}", weights_only=False)["bases"]
    idx, skip, T = cache.eval_indices[:n_docs], cache.skip, cache.seq_len
    mask = torch.ones(T, T, dtype=torch.bool, device=dev).tril()
    out = {"xhead": [], "kq": [], "share": [], "qk_low": []}
    for l in cache.att_layers:
        sp = cache.specs[l]
        G, HD, rd = sp.gqa_groups, sp.head_dim, sp.rotary_dim
        ta = TeacherAttention(sp, cache.teacher_weights[l], compute_dtype=torch.float32).to(dev)
        qh, kh = ta.qk(cache.load_x(l, idx, device=dev))
        cs = (None, None)
        if rd:
            c, s = cache.rope_on(l, dev)
            cs = (c[0, :, :rd][None].float(), s[0, :, :rd][None].float())
        qr, kr = apply_rope(qh.transpose(1, 2), *cs), apply_rope(kh.transpose(1, 2), *cs)
        for g in range(sp.kv_heads):
            p = ica[(l, g)]
            r = int(p["rank"])
            W, Winv, mu = (p[k].float().to(dev) for k in ("W", "Winv", "mu"))
            sc = (p["s"] * p["tau"]).float().to(dev)
            a = (kh[:, :, g] - mu) @ W.T  # [B,T,HD] key coords (unscaled)
            hs = range(g * G, (g + 1) * G)
            qc = torch.stack([(qh[:, :, h] @ Winv) * sc for h in hs], 0)[:, :, skip:].reshape(G, -1, HD)  # [G,N,HD]
            kk = kurt(a[:, skip:].reshape(-1, HD))[:r]
            qk = np.stack([kurt(qc[i])[:r] for i in range(G)])  # [G,r]
            out["kq"].append(np.corrcoef(np.log1p(np.maximum(kk, 0)), np.log1p(np.maximum(qk.mean(0), 0)))[0, 1])
            out["qk_low"].append(np.mean((kk >= 1) & (qk.max(0) < 1)))
            if G > 1:
                z = (qc - qc.mean(1, keepdim=True)) / qc.std(1, keepdim=True).clamp_min(1e-12)
                cors = [((z[i] * z[j]).mean(0).abs())[:r].cpu().numpy() for i in range(G) for j in range(i + 1, G)]
                out["xhead"].append(np.median(np.stack(cors), 0))
            # per-head work share of each channel (exact under NoPE; pre-RoPE logit terms under RoPE, a share estimate)
            w = []
            for h in hs:
                lg = (qr[:, h] @ kr[:, g].transpose(-1, -2)) * sp.scaling
                A = torch.softmax(lg.masked_fill(~mask, -1e9), -1)
                qd = (qh[:, :, h] @ Winv) * sc  # [B,T,HD]
                ad = a / p["tau"].float().to(dev) * p["s"].float().to(dev)
                cm = ad.cumsum(1) / torch.arange(1, T + 1, device=dev)[None, :, None]
                wh = (qd * (A @ ad - cm))[:, skip:].abs().mean((0, 1))[:r]
                w.append(wh.cpu().numpy())
            w = np.stack(w)
            out["share"].append(w.max(0) / w.sum(0))
        print(f"{model} L{l} done", flush=True)
    xh = np.concatenate(out["xhead"]) if out["xhead"] else None
    sh = np.concatenate(out["share"])
    print(f"\n{model}: G = {G}")
    if xh is not None:
        print(f"  query channel c across heads sharing its key: median |corr| {np.median(xh):.2f}; "
              f"> .8: {np.mean(xh > .8):.0%}, < .3: {np.mean(xh < .3):.0%}")
    print(f"  top head's share of a key channel's work: median {np.median(sh):.2f} (uniform {1 / G:.2f}); "
          f"> .8: {np.mean(sh > .8):.0%}")
    print(f"  corr(key kurtosis, mean query kurtosis) over channels, median over heads: {np.median(out['kq']):+.2f}; "
          f"channels with key kurt >= 1 but every query head < 1: {np.mean(out['qk_low']):.0%}")


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 16)
