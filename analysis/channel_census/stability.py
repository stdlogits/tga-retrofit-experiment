"""Per-channel split-half stability of the Stage 1 ICA: refit on the held-out odd docs and, on a third set of docs
(training docs neither fit saw), take each stored channel's best |corr| with any refitted channel. A Haar rotation's
channels against another Haar rotation are the null. A channel that doesn't replicate is an arbitrary direction in a
near-Gaussian subspace, whatever it reads as."""
from __future__ import annotations

import json
import pathlib
import sys

import torch

from tga_retrofit.adapter import TeacherAttention
from tga_retrofit.cache import TeacherCache
from tga_retrofit.ica import fit_ica_subspace, random_orthogonal

ROOT = str(pathlib.Path(__file__).resolve().parents[2])
OUT = f"{ROOT}/data/census"  # untracked outputs
RUNS = {"olmicro-810m-base": ("data/cache/olmicro-810m-base_T512", "data/ica/olmicro-810m-base_T512.pt"),
        "qwen3.5-2b": ("data/cache/qwen3.5-2b_T512", "data/ica/qwen3.5-2b_T512.pt")}


def best_corr(A: torch.Tensor, B: torch.Tensor) -> torch.Tensor:
    """A [N, c1], B [N, c2] activations; per column of A, max |corr| over columns of B."""
    A = (A - A.mean(0)) / A.std(0).clamp_min(1e-12)
    B = (B - B.mean(0)) / B.std(0).clamp_min(1e-12)
    return ((A.T @ B) / A.shape[0]).abs().max(dim=1).values


@torch.no_grad()
def main(model: str, out: str):
    cdir, ipath = RUNS[model]
    cache = TeacherCache(f"{ROOT}/{cdir}")
    ica = torch.load(f"{ROOT}/{ipath}", weights_only=False)["bases"]
    skip = cache.skip
    odd, third = cache.eval_indices, cache.train_indices[:32]
    res = []
    for l in cache.att_layers:
        sp = cache.specs[l]
        ta = TeacherAttention(sp, cache.teacher_weights[l], compute_dtype=torch.float32)
        _, ko = ta.qk(cache.load_x(l, odd))
        _, k3 = ta.qk(cache.load_x(l, third))
        ko = ko[:, skip:].reshape(-1, sp.kv_heads, sp.head_dim).double()
        k3 = k3[:, skip:].reshape(-1, sp.kv_heads, sp.head_dim).double()
        for g in range(sp.kv_heads):
            p = ica[(l, g)]
            r = int(p["rank"])
            fo = fit_ica_subspace(ko[:, g], seed=1)
            ye = (k3[:, g] - p["mu"].double()) @ p["W"].double().T
            yo = (k3[:, g] - fo["mu"].double()) @ fo["W"].double().T
            ro = int(fo["rank"])
            st = best_corr(ye[:, :r], yo[:, :ro])
            R1 = random_orthogonal(sp.head_dim, seed=7).double()
            R2 = random_orthogonal(sp.head_dim, seed=8).double()
            null = best_corr((k3[:, g] - p["mu"].double()) @ R1.T, (k3[:, g] - p["mu"].double()) @ R2.T)
            for c in range(sp.head_dim):
                res.append(dict(layer=l, kv=g, c=c, live=c < r, stab=st[c].item() if c < r else None,
                                null=null[c].item()))
            print(f"{model} L{l} kv{g}: rank {r}, stab median {st.median():.2f}, >=.9 {(st >= .9).float().mean():.0%}, "
                  f"<.5 {(st < .5).float().mean():.0%}; null median {null.median():.2f}", flush=True)
    json.dump(res, open(out, "w"))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
