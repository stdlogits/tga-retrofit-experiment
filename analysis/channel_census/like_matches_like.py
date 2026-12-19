"""Why does a channel's key side read like its query side? Two measurements per attention head.

1. The head's QK form B = Qᵀ K in the whitened residual (the attention input's covariance Σ, Q = diag(γ_q) W_q Σ^½,
   K = diag(γ_k) W_k Σ^½; at lag 0, where RoPE cancels): its symmetric share ‖sym B‖² / ‖B‖², and the positive share of
   the symmetric part's eigenvalue mass. A similarity search (find positions like me) needs B symmetric positive;
   chance is the same factors with their pairing scrambled (Q's rows mixed by a random rotation).
2. Per channel of a basis: the token-wise correlation of its query coordinate (each head of the group) with its key
   coordinate at the same position, and of their tuning curves (mean over a token type, types seen ≥ 5 times).
usage: like_matches_like.py <model> [n_docs]"""
import json
import pathlib
import sys

import numpy as np
import torch

from tga_retrofit.adapter import TeacherAttention
from tga_retrofit.cache import TeacherCache
from tga_retrofit.ica import random_orthogonal
from tga_retrofit.tga import TGALayer

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from census import OUT, ROOT, RUNS  # noqa: E402


def form_stats(Qf, Kf):
    """(‖sym B‖² / ‖B‖², positive share of sym B's eigenvalue mass) for B = Qfᵀ Kf, without forming d x d matrices."""
    QQ, KK, KQ = Qf @ Qf.T, Kf @ Kf.T, Kf @ Qf.T
    b2 = (QQ * KK).sum()
    s2 = (b2 + (KQ * KQ.T).sum()) / 2
    U = torch.cat([Qf, Kf], 0)  # sym B = Uᵀ M U / 2 with M = [[0, I], [I, 0]]
    ev, V = torch.linalg.eigh(U @ U.T)
    Lh = (V * ev.clamp_min(0).sqrt()) @ V.T
    n = Qf.shape[0]
    M = torch.zeros(2 * n, 2 * n, dtype=Qf.dtype)
    M[:n, n:] = torch.eye(n)
    M[n:, :n] = torch.eye(n)
    lam = torch.linalg.eigvalsh(Lh @ M @ Lh / 2)
    return (s2 / b2).item(), (lam.clamp_min(0).sum() / lam.abs().sum()).item()


def colcorr(a, b):  # [N, C] each -> [C]
    a = (a - a.mean(0)) / a.std(0).clamp_min(1e-12)
    b = (b - b.mean(0)) / b.std(0).clamp_min(1e-12)
    return (a * b).mean(0)


@torch.no_grad()
def main(model, n_docs=64):
    cdir, ipath, ckpath = RUNS[model]
    cache = TeacherCache(f"{ROOT}/{cdir}")
    ica = torch.load(f"{ROOT}/{ipath}", weights_only=False)["bases"]
    ck = torch.load(f"{ROOT}/{ckpath}", weights_only=False)
    idx, skip = cache.eval_indices[:n_docs], cache.skip
    ids = cache.docs[idx][:, skip:].reshape(-1)
    uniq, inv, cnt = torch.unique(ids, return_inverse=True, return_counts=True)
    keep_types = cnt >= 5
    res = {"heads": [], "channels": []}
    for l in cache.att_layers:
        sp = cache.specs[l]
        G, HD, rd = sp.gqa_groups, sp.head_dim, sp.rotary_dim
        w = cache.teacher_weights[l]
        x = cache.load_x(l, idx).float()
        X = x[:, skip:].reshape(-1, x.shape[-1]).double()
        X = X - X.mean(0)
        ev, U = torch.linalg.eigh(X.T @ X / X.shape[0])
        half = (U * ev.clamp_min(0).sqrt()) @ U.T  # Σ^½
        Wq = w["Wq"].double().view(sp.q_heads, HD, -1)
        Wk = w["Wk"].double().view(sp.kv_heads, HD, -1)
        gq = w["q_gain"].double() if w["q_gain"] is not None else torch.ones(sp.q_heads, HD, dtype=torch.float64)
        gk = w["k_gain"].double() if w["k_gain"] is not None else torch.ones(sp.kv_heads, HD, dtype=torch.float64)
        for h in range(sp.q_heads):
            g = h // G
            Qf = (gq[h][:, None] * Wq[h]) @ half
            Kf = (gk[g][:, None] * Wk[g]) @ half
            fs, pos = form_stats(Qf, Kf)
            nulls = [form_stats(random_orthogonal(HD, seed=s) @ Qf, Kf) for s in range(3)]
            row = dict(layer=l, head=h, kv=g, sym=fs, pos=pos, sym_null=float(np.mean([n[0] for n in nulls])),
                       pos_null=float(np.mean([n[1] for n in nulls])))
            if rd:
                row["sym_nope"], row["pos_nope"] = form_stats(Qf[rd:], Kf[rd:])
            res["heads"].append(row)
        # per-channel same-position agreement
        ta = TeacherAttention(sp, w, compute_dtype=torch.float32)
        qh, kh = ta.qk(cache.load_x(l, idx))
        qh, kh = qh[:, skip:].reshape(-1, sp.q_heads, HD), kh[:, skip:].reshape(-1, sp.kv_heads, HD)
        st = TGALayer.from_checkpoint_state(sp, ck["layers"][l], frozen=True).eval()
        qs, ks = st.qk(cache.load_x(l, idx).float())
        qs = qs.transpose(1, 2)[:, skip:].reshape(-1, sp.q_heads, HD)
        ks = ks.transpose(1, 2)[:, skip:].reshape(-1, sp.kv_heads, HD)
        for g in range(sp.kv_heads):
            p = ica[(l, g)]
            r = int(p["rank"])
            mu, W, Winv = p["mu"].float(), p["W"].float(), p["Winv"].float()
            R = random_orthogonal(HD, seed=1000 + 10 * l + g).float()
            kc = kh[:, g] - mu
            bases = {"native": (kc, lambda q: q), "rotated": (kc @ R.T, lambda q: q @ R.T),
                     "ica": (kc @ W.T, lambda q: q @ Winv), "tga": (ks[:, g], None)}
            for name, (a, fq) in bases.items():
                for h in range(g * G, (g + 1) * G):
                    qq = qs[:, h] if name == "tga" else fq(qh[:, h])
                    tok = colcorr(qq, a)
                    # tuning curves over token types
                    def tune(z):
                        s = torch.zeros(len(uniq), z.shape[1]).index_add_(0, inv, z)
                        return (s / cnt[:, None])[keep_types]
                    tc = colcorr(tune(qq), tune(a))
                    C = r if name == "ica" else HD
                    for c in range(C):
                        res["channels"].append(dict(layer=l, kv=g, head=h, c=c, basis=name, tok=tok[c].item(), tune=tc[c].item()))
        print(f"{model} L{l} done", flush=True)
    json.dump(res, open(f"{OUT}/lml_{model}.json", "w"))
    H = res["heads"]
    print(f"\n{model}: QK form in the whitened residual, median over heads (chance)")
    print(f"  symmetric share {np.median([h['sym'] for h in H]):.2f} ({np.median([h['sym_null'] for h in H]):.2f}); "
          f"positive share of the symmetric part {np.median([h['pos'] for h in H]):.2f} ({np.median([h['pos_null'] for h in H]):.2f})")
    if "sym_nope" in H[0]:
        print(f"  NoPE dims only: symmetric {np.median([h['sym_nope'] for h in H]):.2f}, positive {np.median([h['pos_nope'] for h in H]):.2f}")
    for l in cache.att_layers:
        hl = [h for h in H if h["layer"] == l]
        print(f"  L{l}: sym " + " ".join(f"{h['sym']:.2f}" for h in hl) + " | pos " + " ".join(f"{h['pos']:.2f}" for h in hl))
    Cs = res["channels"]
    print("same-position corr(query c, key c), median over channels x heads [share > .5]; tuning-curve corr")
    for b in ["native", "rotated", "ica", "tga"]:
        t = np.array([c["tok"] for c in Cs if c["basis"] == b])
        u = np.array([c["tune"] for c in Cs if c["basis"] == b])
        print(f"  {b:8s} token {np.median(t):+.2f} [{np.mean(t > .5):.0%}]   tuning {np.median(u):+.2f} [{np.mean(u > .5):.0%}]")


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 64)
