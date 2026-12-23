"""Stage 1 — Canonical live-subspace ``logcosh`` FastICA basis fitting for attention keys.

For every target attention layer and KV head, fits symmetric ``logcosh`` FastICA on the full
``head_dim`` keys in the live covariance subspace (eigenvalues above ``rank_tol * max_eig``) and
completes any constant nullspace directions orthogonally so ``W @ Winv = I`` to machine precision
(``< 1e-12``), even when rotary dims are rank-deficient.

CUDA performance (4090 / H100):
- Batches all heads sharing the same live rank (including even/odd split-half fits) into a single
  3D ``torch.bmm`` FastICA solve on GPU.
- Runs the heavy ``[M, N, r] @ [M, r, r]`` matmuls and ``tanh`` in IEEE FP32 (with TF32 disabled
  during FastICA so ``tol = 1e-4`` converges cleanly without 10-bit mantissa jitter — ~60x faster
  than FP64 on RTX 4090!) while keeping covariance, PCA whitening, and symmetric orthogonalization
  exact in FP64.
- Polls convergence every 10 iterations to eliminate per-iteration host-device syncs.
"""

from __future__ import annotations

import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import torch
import torch.nn.functional as F
from torch import Tensor

from .adapter import TeacherAttention, configure_cuda, default_device
from .cache import TeacherCache
from .paths import SUMMARY, ica_path, model_stem, q_ica_path

_CHECK_EVERY = 10


def moments(y: Tensor) -> tuple[Tensor, Tensor]:
    """Per-column excess kurtosis and skewness of ``y`` ``[N, D]`` in FP64."""
    yd = y.double()
    yc = yd - yd.mean(dim=0, keepdim=True)
    v = yc.pow(2).mean(dim=0).clamp_min(1e-30)
    kurt = yc.pow(4).mean(dim=0) / v.pow(2) - 3.0
    skew = yc.pow(3).mean(dim=0) / v.pow(1.5)
    return kurt, skew


def random_orthogonal(n: int, seed: int, dtype: torch.dtype = torch.float64) -> Tensor:
    """Haar-distributed random orthogonal matrix ``[n, n]``."""
    g = torch.Generator().manual_seed(seed)
    q, r = torch.linalg.qr(torch.randn(n, n, generator=g, dtype=dtype))
    return q * torch.sign(torch.diagonal(r)).clamp_min(-1.0)[None, :]


def best_cos(A: Tensor, B: Tensor) -> Tensor:
    """For each column of ``A``, the maximum ``|cos|`` against any column of ``B``."""
    a = F.normalize(A.double(), dim=0)
    b = F.normalize(B.double(), dim=0)
    return (a.T @ b).abs().max(dim=1).values


def _sym_decorrelate(W: Tensor) -> Tensor:
    """Symmetric orthogonalization ``(W W^T)^{-1/2} W`` (supports ``[r, r]`` or ``[M, r, r]``)."""
    gram = W @ W.mT
    eigvals, eigvecs = torch.linalg.eigh(gram)
    inv_sqrt = eigvals.clamp_min(1e-30).rsqrt()
    return (eigvecs * inv_sqrt.unsqueeze(-2)) @ eigvecs.mT @ W


def fastica_whitened_batch(
    Z_batch: Tensor,
    seeds: list[int],
    *,
    max_iter: int = 400,
    tol: float = 1e-4,
) -> tuple[Tensor, list[int]]:
    """Batched symmetric ``logcosh`` FastICA on pre-whitened ``Z_batch`` ``[M, N, r]`` on CUDA.

    Runs the heavy ``[M, N, r]`` projections in true IEEE FP32 (TF32 disabled, ~60x faster than
    FP64 on RTX 4090) while keeping ``R``, ``gZ - gp * R``, and symmetric decorrelation exact in
    FP64 (avoiding ``cond(W)^2`` precision loss in ``W @ W^T``). Compacts out converged heads so
    only active heads pay for ``eigh``.
    """
    m, n, r = Z_batch.shape
    dev = Z_batch.device
    inv_n = 1.0 / n
    Zf = Z_batch.to(device=dev, dtype=torch.float32).contiguous()
    R = torch.stack([random_orthogonal(r, s, dtype=torch.float64) for s in seeds]).to(dev)

    active_idx = torch.arange(m, device=dev, dtype=torch.long)
    iters = torch.full((m,), max_iter, device=dev, dtype=torch.int32)

    prev_tf32 = torch.backends.cuda.matmul.allow_tf32
    torch.backends.cuda.matmul.allow_tf32 = False
    try:
        for it in range(1, max_iter + 1):
            Z_act = Zf.index_select(0, active_idx)
            R_act = R.index_select(0, active_idx)
            Y = torch.bmm(Z_act, R_act.float().mT)               # [M_act, N, r] fp32
            g = torch.tanh(Y)
            gp = (1.0 - g.square()).mean(dim=1).double()          # [M_act, r] fp64
            gZ = torch.bmm(g.mT, Z_act).double() * inv_n          # [M_act, r, r] fp64
            R_new = _sym_decorrelate(gZ - gp.unsqueeze(-1) * R_act)
            lim = (1.0 - (R_new * R_act).sum(dim=2).abs()).amax(dim=1)
            R.index_copy_(0, active_idx, R_new)
            done = lim < tol
            if it % _CHECK_EVERY == 0 or it == max_iter:
                if done.any().item():
                    done_idx = active_idx[done]
                    iters.index_fill_(0, done_idx, it)
                    active_idx = active_idx[~done]
                    if active_idx.numel() == 0:
                        break
            else:
                # Record exact convergence step without syncing every iter
                iters.index_put_(
                    (active_idx,),
                    torch.where(done, torch.minimum(iters.index_select(0, active_idx), torch.tensor(it, device=dev, dtype=torch.int32)), iters.index_select(0, active_idx)),
                )
    finally:
        torch.backends.cuda.matmul.allow_tf32 = prev_tf32

    return R, iters.cpu().tolist()


def fastica_whitened(
    Z: Tensor,
    *,
    seed: int = 0,
    max_iter: int = 400,
    tol: float = 1e-4,
    accel_device: torch.device | None = None,
) -> tuple[Tensor, int]:
    """Symmetric ``logcosh`` FastICA on pre-whitened data ``Z`` ``[N, r]`` (FP64)."""
    if Z.is_cuda:
        R_b, iters = fastica_whitened_batch(Z.unsqueeze(0), [seed], max_iter=max_iter, tol=tol)
        return R_b[0], iters[0]

    n, r = Z.shape
    inv_n = 1.0 / n
    it = 0
    if accel_device is not None and accel_device.type == "mps":
        Zm = Z.float().to(accel_device)
        R = random_orthogonal(r, seed, dtype=torch.float64)
        for it in range(1, max_iter + 1):
            Rm = R.float().to(accel_device)
            Y = Zm @ Rm.T
            g = torch.tanh(Y)
            gp = (1.0 - g.square()).mean(dim=0).cpu().double()
            gZ = (g.T @ Zm).cpu().double() * inv_n
            R_new = _sym_decorrelate(gZ - gp[:, None] * R)
            lim = (1.0 - (R_new * R).sum(dim=1).abs()).max().item()
            R = R_new
            if lim < tol:
                break
        return R, it

    R = random_orthogonal(r, seed, dtype=torch.float64).to(Z.device)
    for it in range(1, max_iter + 1):
        Y = Z @ R.T
        g = torch.tanh(Y)
        gp = (1.0 - g.square()).mean(dim=0)
        R_new = _sym_decorrelate((g.T @ Z) * inv_n - gp[:, None] * R)
        lim = (1.0 - (R_new * R).sum(dim=1).abs()).max().item()
        R = R_new
        if lim < tol:
            break
    return R, it


def _pca_whiten(X: Tensor, rank_tol: float, fp64_dev: torch.device) -> dict[str, Tensor | int]:
    """Center ``X`` ``[N, d]`` and decompose live covariance subspace in FP64."""
    Xd = X.double().to(fp64_dev)
    n, d = Xd.shape
    mu = Xd.mean(dim=0)
    Xc = Xd - mu
    cov = (Xc.T @ Xc) / max(n - 1, 1)
    eigvals, eigvecs = torch.linalg.eigh(cov)
    eigvals = eigvals.flip(0)
    eigvecs = eigvecs.flip(1)

    max_eig = eigvals[0].clamp_min(1e-30)
    rank = max(1, min(d, int((eigvals > rank_tol * max_eig).sum().item())))

    U_live = eigvecs[:, :rank]
    e_live = eigvals[:rank].clamp_min(1e-30)
    inv_sqrt = e_live.rsqrt()
    sqrt_e = e_live.sqrt()
    Z = (Xc @ U_live) * inv_sqrt[None, :]
    U_dead = eigvecs[:, rank:] if rank < d else None
    return {
        "Xc": Xc,
        "mu": mu,
        "U_live": U_live,
        "U_dead": U_dead,
        "inv_sqrt": inv_sqrt,
        "sqrt_e": sqrt_e,
        "Z": Z,
        "rank": rank,
        "d": d,
    }


def _finalize_basis(pca: dict[str, Tensor | int], R: Tensor, n_iter: int) -> dict[str, Tensor | int]:
    """Assemble exact-inverse ``(W, Winv, mu, tau, s)`` from PCA whitening and FastICA ``R``."""
    rank = int(pca["rank"])
    d = int(pca["d"])
    U_live = pca["U_live"]
    inv_sqrt = pca["inv_sqrt"]
    sqrt_e = pca["sqrt_e"]

    W_live = (R * inv_sqrt[None, :]) @ U_live.T
    A_live = (U_live * sqrt_e[None, :]) @ R.T
    if rank < d:
        U_dead = pca["U_dead"]
        W = torch.cat((W_live, U_dead.T), dim=0)
        Winv = torch.cat((A_live, U_dead), dim=1)
    else:
        W = W_live
        Winv = A_live

    y = pca["Xc"] @ W.T
    tau = y.std(dim=0)
    _, skew = moments(y)
    s = torch.where(skew >= 0.0, 1.0, -1.0).double()
    if rank < d:
        tau[rank:] = 1.0
        s[rank:] = 1.0
    tau = tau.clamp_min(1e-12)

    return {
        "W": W.cpu(),
        "Winv": Winv.cpu(),
        "mu": pca["mu"].cpu(),
        "tau": tau.cpu(),
        "s": s.cpu(),
        "rank": rank,
        "n_iter": n_iter,
    }


def fit_ica_subspace(
    X: Tensor,
    *,
    seed: int = 0,
    rank_tol: float = 1e-4,
    max_iter: int = 400,
    tol: float = 1e-4,
    ica_device: torch.device | None = None,
) -> dict[str, Tensor | int]:
    """Fit exact-inverse live-subspace ``logcosh`` FastICA on rows of ``X`` ``[N, d]``."""
    fp64_dev = ica_device if (ica_device is not None and ica_device.type == "cuda") else torch.device("cpu")
    accel_dev = ica_device if (ica_device is not None and ica_device.type == "mps") else None
    pca = _pca_whiten(X, rank_tol, fp64_dev)
    R, n_iter = fastica_whitened(pca["Z"], seed=seed, max_iter=max_iter, tol=tol, accel_device=accel_dev)
    return _finalize_basis(pca, R, n_iter)


def _whitened_random_null(pca_e: dict, pca_o: dict) -> float:
    """Split-half median ``|cos|`` null baseline between two random whitened rotations."""
    re, ro = int(pca_e["rank"]), int(pca_o["rank"])
    Ae = (pca_e["U_live"].cpu() * pca_e["sqrt_e"].cpu()[None, :]) @ random_orthogonal(re, seed=11).T
    Ao = (pca_o["U_live"].cpu() * pca_o["sqrt_e"].cpu()[None, :]) @ random_orthogonal(ro, seed=12).T
    return best_cos(Ae, Ao).median().item()


def fit_model_ica(
    cache: TeacherCache,
    *,
    side: str = "both",
    rank_tol: float = 1e-4,
    max_iter: int = 400,
    tol: float = 1e-4,
    workers: int = 6,
    device_name: str | None = None,
    overwrite: bool = False,
    log=print,
) -> Path | tuple[Path, Path]:
    """Stage 1: fit full-head post-norm ``logcosh`` FastICA for keys (``side='k'``), queries
    (``side='q'``), or both (default ``side='both'`` for canonical sTGA)."""
    if side == "both":
        kp = fit_model_ica(
            cache,
            side="k",
            rank_tol=rank_tol,
            max_iter=max_iter,
            tol=tol,
            workers=workers,
            device_name=device_name,
            overwrite=overwrite,
            log=log,
        )
        qp = fit_model_ica(
            cache,
            side="q",
            rank_tol=rank_tol,
            max_iter=max_iter,
            tol=tol,
            workers=workers,
            device_name=device_name,
            overwrite=overwrite,
            log=log,
        )
        assert isinstance(kp, Path) and isinstance(qp, Path)
        return kp, qp
    if side not in ("k", "q"):
        raise ValueError(f"side must be 'k', 'q', or 'both', got {side!r}")
    out_path = ica_path(cache.model_id, cache.seq_len) if side == "k" else q_ica_path(cache.model_id, cache.seq_len)
    if out_path.exists() and not overwrite:
        log(f"ICA ({side}) basis already present at {out_path}; pass --overwrite to refit")
        return out_path

    out_path.parent.mkdir(parents=True, exist_ok=True)
    SUMMARY.mkdir(parents=True, exist_ok=True)

    device = torch.device(device_name) if device_name else default_device()
    configure_cuda(device)
    even_idx = cache.calib_fit_indices
    odd_idx = cache.eval_indices
    skip = cache.skip
    head_tag = "kv" if side == "k" else "q"

    t0 = time.time()
    log(
        f"fitting Stage 1 ICA ({side}) on {cache.model_id}: "
        f"{len(cache.att_layers)} layers, {len(even_idx)} fit docs / {len(odd_idx)} held-out docs "
        f"(device: {device}) ..."
    )

    tasks = [
        (l, g)
        for l in cache.att_layers
        for g in range(cache.specs[l].kv_heads if side == "k" else cache.specs[l].q_heads)
    ]
    results: dict[tuple[int, int], dict] = {}

    if device.type == "cuda":
        # Fast CUDA path: run one layer at a time so 240+ MHA heads stay well under 24 GB VRAM,
        # batching all (even, odd) heads of each layer by live rank (chunked at 64 heads).
        _MAX_BATCH_HEADS = 64
        with torch.inference_mode():
            for l in cache.att_layers:
                sp = cache.specs[l]
                n_heads = sp.kv_heads if side == "k" else sp.q_heads
                ta = TeacherAttention(sp, cache.teacher_weights[l], compute_dtype=cache.dtype).to(device)
                xe = cache.load_x(l, even_idx, device=device)
                xo = cache.load_x(l, odd_idx, device=device)
                qe, ke = ta.qk(xe)
                qo, ko = ta.qk(xo)
                xe_h = (ke if side == "k" else qe)[:, skip:].reshape(-1, n_heads, sp.head_dim)
                xo_h = (ko if side == "k" else qo)[:, skip:].reshape(-1, n_heads, sp.head_dim)
                del ta, xe, xo, qe, ke, qo, ko

                pcas_even: dict[int, dict] = {}
                pcas_odd: dict[int, dict] = {}
                odd_cpu: dict[int, Tensor] = {}
                for g in range(n_heads):
                    pcas_even[g] = _pca_whiten(xe_h[:, g], rank_tol, device)
                    pcas_odd[g] = _pca_whiten(xo_h[:, g], rank_tol, device)
                    odd_cpu[g] = xo_h[:, g].cpu()
                del xe_h, xo_h

                groups: dict[tuple[int, int], list[tuple[str, int, int, Tensor]]] = defaultdict(list)
                for g in range(n_heads):
                    ze = pcas_even[g]["Z"]
                    zo = pcas_odd[g]["Z"]
                    groups[(ze.shape[0], ze.shape[1])].append(("e", g, 0, ze))
                    groups[(zo.shape[0], zo.shape[1])].append(("o", g, 1, zo))

                fits_e: dict[int, dict] = {}
                fits_o: dict[int, dict] = {}
                for (_n, _r), items in groups.items():
                    for c0 in range(0, len(items), _MAX_BATCH_HEADS):
                        chunk = items[c0 : c0 + _MAX_BATCH_HEADS]
                        z_batch = torch.stack([it[3] for it in chunk], dim=0)
                        seeds = [it[2] for it in chunk]
                        R_batch, iters_list = fastica_whitened_batch(z_batch, seeds, max_iter=max_iter, tol=tol)
                        for idx, (split, g, _seed, _z) in enumerate(chunk):
                            pca = pcas_even[g] if split == "e" else pcas_odd[g]
                            fit = _finalize_basis(pca, R_batch[idx], iters_list[idx])
                            if split == "e":
                                fits_e[g] = fit
                            else:
                                fits_o[g] = fit
                        del z_batch, R_batch

                for g in range(n_heads):
                    key = (l, g)
                    fit_e, fit_o = fits_e[g], fits_o[g]
                    Ko = odd_cpu[g]
                    Ko_c = Ko.double() - fit_e["mu"]
                    y_ica = Ko_c @ fit_e["W"].T
                    r = int(fit_e["rank"])
                    ku_nat, sk_nat = moments(Ko_c)
                    ku_ica, sk_ica = moments(y_ica[:, :r])
                    shalf = best_cos(fit_e["Winv"][:, :r], fit_o["Winv"][:, : int(fit_o["rank"])]).median().item()
                    null_cos = _whitened_random_null(pcas_even[g], pcas_odd[g])
                    stats = {
                        "rank": r,
                        "n_iter": int(fit_e["n_iter"]),
                        "kurt_nat": ku_nat.median().item(),
                        "kurt_ica": ku_ica.median().item(),
                        "kurt_gt3": int((ku_ica > 3.0).sum().item()),
                        "skew_nat": sk_nat.abs().median().item(),
                        "skew_ica": sk_ica.abs().median().item(),
                        "split_half": shalf,
                        "split_null": null_cos,
                    }
                    results[key] = {"fit": fit_e, "stats": stats}
                    log(
                        f"  L{l} {head_tag}{g}: rank={stats['rank']} kurt {stats['kurt_nat']:.2f}->{stats['kurt_ica']:.2f} "
                        f"|skew| {stats['skew_nat']:.2f}->{stats['skew_ica']:.2f} "
                        f"split-half {stats['split_half']:.2f} ({stats['split_null']:.2f}) iters={stats['n_iter']}"
                    )
                del pcas_even, pcas_odd, odd_cpu, groups, fits_e, fits_o
                torch.cuda.empty_cache()
    else:
        # CPU / MPS path
        even_h: dict[tuple[int, int], Tensor] = {}
        odd_h: dict[tuple[int, int], Tensor] = {}
        with torch.inference_mode():
            for l in cache.att_layers:
                sp = cache.specs[l]
                n_heads = sp.kv_heads if side == "k" else sp.q_heads
                ta = TeacherAttention(sp, cache.teacher_weights[l], compute_dtype=cache.dtype).to(device)
                xe = cache.load_x(l, even_idx, device=device)
                xo = cache.load_x(l, odd_idx, device=device)
                qe, ke = ta.qk(xe)
                qo, ko = ta.qk(xo)
                xe_h = (ke if side == "k" else qe)[:, skip:].reshape(-1, n_heads, sp.head_dim).cpu()
                xo_h = (ko if side == "k" else qo)[:, skip:].reshape(-1, n_heads, sp.head_dim).cpu()
                for g in range(n_heads):
                    even_h[(l, g)] = xe_h[:, g].contiguous()
                    odd_h[(l, g)] = xo_h[:, g].contiguous()

        log(f"  extracted calibration {side} vectors in {time.time() - t0:.1f}s")

        def _fit_one(key: tuple[int, int]) -> tuple[tuple[int, int], dict]:
            Ke, Ko = even_h[key], odd_h[key]
            pca_e = _pca_whiten(Ke, rank_tol, torch.device("cpu"))
            pca_o = _pca_whiten(Ko, rank_tol, torch.device("cpu"))
            accel = device if device.type == "mps" else None
            Re, n_it_e = fastica_whitened(pca_e["Z"], seed=0, max_iter=max_iter, tol=tol, accel_device=accel)
            Ro, n_it_o = fastica_whitened(pca_o["Z"], seed=1, max_iter=max_iter, tol=tol, accel_device=accel)
            fit_e = _finalize_basis(pca_e, Re, n_it_e)
            fit_o = _finalize_basis(pca_o, Ro, n_it_o)
            Ko_c = Ko.double() - fit_e["mu"]
            y_ica = Ko_c @ fit_e["W"].T
            r = int(fit_e["rank"])
            ku_nat, sk_nat = moments(Ko_c)
            ku_ica, sk_ica = moments(y_ica[:, :r])
            shalf = best_cos(fit_e["Winv"][:, :r], fit_o["Winv"][:, : int(fit_o["rank"])]).median().item()
            null_cos = _whitened_random_null(pca_e, pca_o)
            stats = {
                "rank": r,
                "n_iter": int(fit_e["n_iter"]),
                "kurt_nat": ku_nat.median().item(),
                "kurt_ica": ku_ica.median().item(),
                "kurt_gt3": int((ku_ica > 3.0).sum().item()),
                "skew_nat": sk_nat.abs().median().item(),
                "skew_ica": sk_ica.abs().median().item(),
                "split_half": shalf,
                "split_null": null_cos,
            }
            return key, {"fit": fit_e, "stats": stats}

        if device.type == "mps" or workers <= 1:
            iterator = (_fit_one(key) for key in tasks)
            pool = None
        else:
            pool = ThreadPoolExecutor(max_workers=min(workers, len(tasks)))
            iterator = pool.map(_fit_one, tasks)
        try:
            for k, res in iterator:
                results[k] = res
                s = res["stats"]
                log(
                    f"  L{k[0]} {head_tag}{k[1]}: rank={s['rank']} kurt {s['kurt_nat']:.2f}->{s['kurt_ica']:.2f} "
                    f"|skew| {s['skew_nat']:.2f}->{s['skew_ica']:.2f} "
                    f"split-half {s['split_half']:.2f} ({s['split_null']:.2f}) iters={s['n_iter']}"
                )
        finally:
            if pool is not None:
                pool.shutdown()

    payload = {
        "model_id": cache.model_id,
        "seq_len": cache.seq_len,
        "side": side,
        "rank_tol": rank_tol,
        "att_layers": cache.att_layers,
        "bases": {k: v["fit"] for k, v in results.items()},
        "stats": {k: v["stats"] for k, v in results.items()},
    }
    torch.save(payload, out_path)

    md = [
        f"# Stage 1 ICA ({side}) basis: {cache.model_id} (full head_dim)",
        "",
        (
            f"Fitted on {len(even_idx)} even DCLM docs (T={cache.seq_len}, skip={skip}), evaluated on {len(odd_idx)} odd docs. "
            f"Wall time: {time.time() - t0:.1f}s."
        ),
        "",
        f"| layer, {head_tag} | rank | kurt native -> ICA | dims > 3 | |skew| native -> ICA | split-half |cos| (null) | iters |",
        "|---|---:|---|---:|---|---|---:|",
    ]
    for l, g in tasks:
        s = results[(l, g)]["stats"]
        md.append(
            f"| L{l} {head_tag}{g} | {s['rank']} | {s['kurt_nat']:.2f} -> {s['kurt_ica']:.2f} | {s['kurt_gt3']} | "
            f"{s['skew_nat']:.2f} -> {s['skew_ica']:.2f} | {s['split_half']:.2f} ({s['split_null']:.2f}) | {s['n_iter']} |"
        )
    summary_suffix = "" if side == "k" else "_q"
    summary_path = SUMMARY / f"ica_{model_stem(cache.model_id)}{summary_suffix}.md"
    summary_path.write_text("\n".join(md) + "\n")
    log(f"saved ICA ({side}) basis to {out_path} and summary to {summary_path} ({time.time() - t0:.1f}s)")
    return out_path
