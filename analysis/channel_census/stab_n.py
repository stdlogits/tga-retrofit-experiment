"""Is ICA's instability finite-sample? Two independent fits on disjoint sets of n docs each, scored on a third set,
for n = 64 and 256, on chosen (layer, kv) heads. usage: stab_n.py <model> <L:kv> ..."""
import pathlib
import sys

import torch

from tga_retrofit.adapter import TeacherAttention
from tga_retrofit.cache import TeacherCache
from tga_retrofit.ica import fit_ica_subspace

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from stability import ROOT, RUNS, best_corr  # noqa: E402


@torch.no_grad()
def main(model, heads):
    cache = TeacherCache(f"{ROOT}/{RUNS[model][0]}")
    tr = cache.train_indices
    skip = cache.skip
    for h in heads:
        l, g = map(int, h.split(":"))
        sp = cache.specs[l]
        ta = TeacherAttention(sp, cache.teacher_weights[l], compute_dtype=torch.float32)

        def keys(idx):
            out = []
            for i in range(0, len(idx), 32):
                _, k = ta.qk(cache.load_x(l, idx[i:i + 32]))
                out.append(k[:, skip:, g].reshape(-1, sp.head_dim).double())
            return torch.cat(out)

        n_max = min(256, (len(tr) - 32) // 2)
        k3 = keys(tr[-32:])
        for n in sorted({64, n_max}):
            fa = fit_ica_subspace(keys(tr[:n]), seed=1)
            fb = fit_ica_subspace(keys(tr[n:2 * n]), seed=2)
            ya = (k3 - fa["mu"]) @ fa["W"].T
            yb = (k3 - fb["mu"]) @ fb["W"].T
            st = best_corr(ya[:, :fa["rank"]], yb[:, :fb["rank"]])
            print(f"{model} L{l} kv{g} n={n} docs/fit: median {st.median():.2f}, >=.9 {(st >= .9).double().mean():.0%}, "
                  f">=.7 {(st >= .7).double().mean():.0%}, <.5 {(st < .5).double().mean():.0%}", flush=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
