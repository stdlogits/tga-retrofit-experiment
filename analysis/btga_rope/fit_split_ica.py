"""Fit separate Stage 1 FastICA bases on rotary (0..rot-1) and free (rot..HD-1) blocks for Q and K."""

from __future__ import annotations

import time
from pathlib import Path

import torch
from rslens.ica import best_cos, fastica_batched, moments, whiten_pca

from tga_retrofit.adapter import TeacherAttention, default_device
from tga_retrofit.cache import TeacherCache
from tga_retrofit.ica import basis_from_pca
from tga_retrofit.paths import cache_dir, model_stem


def fit_split_qk_ica(
    model_id: str = "Qwen/Qwen3.5-2B",
    seq_len: int = 512,
    rank_tol: float = 1e-4,
    max_iter: int = 400,
    tol: float = 1e-4,
    out_path: Path | None = None,
) -> Path:
    t0 = time.perf_counter()
    device = default_device()
    cdir = cache_dir(model_id, seq_len)
    cache = TeacherCache(cdir)
    skip = cache.skip
    even_idx = cache.calib_fit_indices
    odd_idx = cache.eval_indices

    if out_path is None:
        out_path = Path("data/ica") / f"{model_stem(model_id)}_T{seq_len}_split.pt"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    bases: dict[str, dict[str, dict[tuple[int, int], dict]]] = {
        "q": {"rot": {}, "free": {}},
        "k": {"rot": {}, "free": {}},
    }
    stats: dict[str, dict[str, list[dict]]] = {
        "q": {"rot": [], "free": []},
        "k": {"rot": [], "free": []},
    }

    for l in cache.att_layers:
        sp = cache.specs[l]
        rot = sp.rotary_dim
        hd = sp.head_dim
        assert 0 < rot < hd, f"Expected partial RoPE (0 < rot < hd), got rot={rot}, hd={hd}"
        ta = TeacherAttention(sp, cache.teacher_weights[l], compute_dtype=cache.dtype).to(device)
        with torch.inference_mode():
            xe = cache.load_x(l, even_idx, device=device)
            xo = cache.load_x(l, odd_idx, device=device)
            qe, ke = ta.qk(xe)
            qo, ko = ta.qk(xo)
            qe, ke = qe[:, skip:].cpu(), ke[:, skip:].cpu()
            qo, ko = qo[:, skip:].cpu(), ko[:, skip:].cpu()
        del ta, xe, xo

        for side, te, to, n_heads in (("k", ke, ko, sp.kv_heads), ("q", qe, qo, sp.q_heads)):
            side_off = 0 if side == "k" else 1
            for block, sl in (("rot", slice(0, rot)), ("free", slice(rot, hd))):
                block_off = 0 if block == "rot" else 1
                dim = sl.stop - sl.start
                xs_ev = [te[:, :, h, sl].reshape(-1, dim) for h in range(n_heads)]
                xs_od = [to[:, :, h, sl].reshape(-1, dim) for h in range(n_heads)]
                pcas_ev = [whiten_pca(x, rank_tol=rank_tol, device=device) for x in xs_ev]
                pcas_od = [whiten_pca(x, rank_tol=rank_tol, device=device) for x in xs_od]
                seeds_ev = [1000 * l + 100 * side_off + 50 * block_off + h for h in range(n_heads)]
                seeds_od = [s + 17 for s in seeds_ev]
                solved = fastica_batched(
                    [p.Z for p in pcas_ev] + [p.Z for p in pcas_od],
                    seeds_ev + seeds_od,
                    max_iter=max_iter,
                    tol=tol,
                )
                for h in range(n_heads):
                    Re, it_e = solved[h]
                    Ro, it_o = solved[n_heads + h]
                    res_ev = basis_from_pca(xs_ev[h], pcas_ev[h], Re, it_e)
                    res_od = basis_from_pca(xs_od[h], pcas_od[h], Ro, it_o)
                    bases[side][block][(l, h)] = res_ev

                    X_od = xs_od[h]
                    Y_od = (X_od.double() - res_ev["mu"].double()) @ res_ev["W"].double().T
                    k_nat, _ = moments(X_od)
                    k_ica, s_ica = moments(Y_od)
                    r = int(res_ev["rank"])
                    bc = best_cos(res_ev["W"][:r].T, res_od["W"][: int(res_od["rank"])].T)
                    stats[side][block].append(
                        {
                            "layer": l,
                            "head": h,
                            "dim": dim,
                            "rank": r,
                            "kurt_nat": float(k_nat.median().item()),
                            "kurt_ica": float(k_ica[:r].median().item()),
                            "dims_gt3": int((k_ica[:r] > 3.0).sum().item()),
                            "skew_ica": float(s_ica[:r].abs().median().item()),
                            "split_cos": float(bc.median().item()),
                            "n_iter": int(res_ev["n_iter"]),
                        }
                    )
        print(f"  L{l} done ({time.perf_counter() - t0:.1f}s)", flush=True)

    payload = {
        "model_id": model_id,
        "seq_len": seq_len,
        "rank_tol": rank_tol,
        "att_layers": list(cache.att_layers),
        "rotary_dim": cache.specs[cache.att_layers[0]].rotary_dim,
        "head_dim": cache.specs[cache.att_layers[0]].head_dim,
        "bases": bases,
        "stats": stats,
    }
    torch.save(payload, out_path)
    dt = time.perf_counter() - t0
    print(f"Saved block-split Q/K ICA to {out_path} in {dt:.1f}s", flush=True)

    for side in ("k", "q"):
        print(f"\n=== {side.upper()} Block-Split ICA (mean across heads) ===")
        for l in cache.att_layers:
            sr = [s for s in stats[side]["rot"] if s["layer"] == l]
            sf = [s for s in stats[side]["free"] if s["layer"] == l]
            rk = sum(x["kurt_ica"] for x in sr) / len(sr)
            rc = sum(x["split_cos"] for x in sr) / len(sr)
            fk = sum(x["kurt_ica"] for x in sf) / len(sf)
            fc = sum(x["split_cos"] for x in sf) / len(sf)
            r3 = sum(x["dims_gt3"] for x in sr) / len(sr)
            f3 = sum(x["dims_gt3"] for x in sf) / len(sf)
            rr = sum(x["rank"] for x in sr) / len(sr)
            fr = sum(x["rank"] for x in sf) / len(sf)
            print(
                f"  L{l:2d} | rot(64): r={rr:4.1f} kurt={rk:5.2f} (>3: {r3:4.1f}/64) cos={rc:.2f} | "
                f"free(192): r={fr:5.1f} kurt={fk:5.2f} (>3: {f3:5.1f}/192) cos={fc:.2f}"
            )
    return out_path


if __name__ == "__main__":
    fit_split_qk_ica()
