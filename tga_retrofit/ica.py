"""Stage 1 — Retrofit caching/IO and ``tau``/``s`` basis adapter over ``rslens.ica``.

Delegates live-subspace PCA whitening, batched symmetric ``logcosh`` FastICA, moments, and
column-cosine matching directly to :mod:`rslens.ica`, adapting its ``{filters, patterns, mean}``
output into the ``{W, Winv, mu, tau, s, rank, n_iter}`` format consumed by bTGA weight absorption
and saved Stage 1 ``data/ica/*.pt`` artifacts.
"""

from __future__ import annotations

import time
from collections.abc import Mapping
from pathlib import Path
from typing import Any

import torch
from rslens.ica import (
    PCAWhitening,
    best_cos,
    fastica_batched,
    fit_ica_basis,
    moments,
    whiten_pca,
)
from sprout.diagnostics import random_orthogonal
from torch import Tensor

from .adapter import TeacherAttention, configure_cuda, default_device
from .cache import TeacherCache
from .paths import SUMMARY, ica_path, model_stem, q_ica_path


@torch.no_grad()
def to_retrofit_basis(X: Tensor, raw: Mapping[str, Any]) -> dict[str, Tensor | int]:
    """Attach per-component std ``tau`` and skew-orientation sign ``s`` to an ``rslens.ica`` basis."""
    W = raw["filters"].detach().cpu().double()
    Winv = raw["patterns"].detach().cpu().double()
    mu = raw["mean"].detach().cpu().double()
    rank = int(raw["rank"])
    d = int(W.shape[0])

    if rank == 0:
        tau = torch.ones(d, dtype=torch.float64)
        s = torch.ones(d, dtype=torch.float64)
    else:
        work = X.device if X.device.type == "cuda" else torch.device("cpu")
        y = (X.detach().to(work).double() - mu.to(work)) @ W.to(work).T
        tau = y.std(dim=0).cpu()
        _, skew = moments(y)
        s = torch.where(skew >= 0.0, 1.0, -1.0).double()
        if rank < d:
            tau[rank:] = 1.0
            s[rank:] = 1.0
        tau = tau.clamp_min(1e-12)

    return {
        "W": W,
        "Winv": Winv,
        "mu": mu,
        "tau": tau,
        "s": s,
        "rank": rank,
        "n_iter": int(raw["iters"]),
    }


@torch.no_grad()
def basis_from_pca(X: Tensor, pca: PCAWhitening, R: Tensor, n_iter: int) -> dict[str, Tensor | int]:
    """Assemble an exact-inverse retrofit basis from :class:`rslens.ica.PCAWhitening` and FastICA ``R``."""
    d = int(pca.eigvecs.shape[0])
    if pca.rank == 0:
        eye = torch.eye(d, dtype=torch.float64)
        raw: dict[str, Any] = {"filters": eye, "patterns": eye.clone(), "mean": pca.mean, "rank": 0, "iters": 0}
    else:
        u_live = pca.eigvecs[:, : pca.rank]
        u_dead = pca.eigvecs[:, pca.rank :]
        W = torch.cat(((R.cpu().double() / pca.scale[None, :]) @ u_live.T, u_dead.T), dim=0)
        A = torch.cat(((u_live * pca.scale[None, :]) @ R.cpu().double().T, u_dead), dim=1)
        raw = {"filters": W, "patterns": A, "mean": pca.mean, "rank": pca.rank, "iters": int(n_iter)}
    return to_retrofit_basis(X, raw)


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
    raw = fit_ica_basis(X, seed=seed, rank_tol=rank_tol, max_iter=max_iter, tol=tol, device=ica_device)
    return to_retrofit_basis(X, raw)


def _whitened_random_null(pca_e: PCAWhitening, pca_o: PCAWhitening) -> float:
    """Split-half median ``|cos|`` null baseline between two random whitened rotations."""
    re, ro = pca_e.rank, pca_o.rank
    if re == 0 or ro == 0:
        return 0.0
    r_e = random_orthogonal(re, generator=torch.Generator().manual_seed(11), dtype=torch.float64)
    r_o = random_orthogonal(ro, generator=torch.Generator().manual_seed(12), dtype=torch.float64)
    ae = (pca_e.eigvecs[:, :re] * pca_e.scale[None, :]) @ r_e.T
    ao = (pca_o.eigvecs[:, :ro] * pca_o.scale[None, :]) @ r_o.T
    return float(best_cos(ae, ao).median().item())


def fit_model_ica(
    cache: TeacherCache,
    *,
    rank_tol: float = 1e-4,
    max_iter: int = 400,
    tol: float = 1e-4,
    device_name: str | None = None,
    overwrite: bool = False,
    log=print,
) -> tuple[Path, Path]:
    """Stage 1: fit full-head post-norm ``logcosh`` FastICA for both keys and queries."""
    kp = _fit_model_ica_side(
        cache,
        side="k",
        rank_tol=rank_tol,
        max_iter=max_iter,
        tol=tol,
        device_name=device_name,
        overwrite=overwrite,
        log=log,
    )
    qp = _fit_model_ica_side(
        cache,
        side="q",
        rank_tol=rank_tol,
        max_iter=max_iter,
        tol=tol,
        device_name=device_name,
        overwrite=overwrite,
        log=log,
    )
    return kp, qp


def _fit_model_ica_side(
    cache: TeacherCache,
    *,
    side: str,
    rank_tol: float = 1e-4,
    max_iter: int = 400,
    tol: float = 1e-4,
    device_name: str | None = None,
    overwrite: bool = False,
    log=print,
) -> Path:
    if side not in ("k", "q"):
        raise ValueError(f"side must be 'k' or 'q', got {side!r}")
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

            pcas_e = [whiten_pca(xe_h[:, g], rank_tol=rank_tol, device=device) for g in range(n_heads)]
            pcas_o = [whiten_pca(xo_h[:, g], rank_tol=rank_tol, device=device) for g in range(n_heads)]
            work = device if device.type == "cuda" else torch.device("cpu")
            even_work = xe_h if xe_h.device == work else xe_h.to(work)
            odd_work = xo_h if xo_h.device == work else xo_h.to(work)
            del xe_h, xo_h

            solved = fastica_batched(
                [p.Z for p in pcas_e] + [p.Z for p in pcas_o],
                [0] * n_heads + [1] * n_heads,
                max_iter=max_iter,
                tol=tol,
            )

            for g in range(n_heads):
                Re, it_e = solved[g]
                Ro, it_o = solved[n_heads + g]
                fit_e = basis_from_pca(even_work[:, g], pcas_e[g], Re, it_e)
                fit_o = basis_from_pca(odd_work[:, g], pcas_o[g], Ro, it_o)

                ko_c = odd_work[:, g].double() - fit_e["mu"].to(work)
                y_ica = ko_c @ fit_e["W"].to(work).T
                r = int(fit_e["rank"])
                ku_nat, sk_nat = moments(ko_c)
                ku_ica, sk_ica = moments(y_ica[:, :r])
                shalf = float(best_cos(fit_e["Winv"][:, :r], fit_o["Winv"][:, : int(fit_o["rank"])]).median().item())
                null_cos = _whitened_random_null(pcas_e[g], pcas_o[g])
                stats = {
                    "rank": r,
                    "n_iter": int(fit_e["n_iter"]),
                    "kurt_nat": float(ku_nat.median().item()),
                    "kurt_ica": float(ku_ica.median().item()),
                    "kurt_gt3": int((ku_ica > 3.0).sum().item()),
                    "skew_nat": float(sk_nat.abs().median().item()),
                    "skew_ica": float(sk_ica.abs().median().item()),
                    "split_half": shalf,
                    "split_null": null_cos,
                }
                results[(l, g)] = {"fit": fit_e, "stats": stats}
                log(
                    f"  L{l} {head_tag}{g}: rank={stats['rank']} kurt {stats['kurt_nat']:.2f}->{stats['kurt_ica']:.2f} "
                    f"|skew| {stats['skew_nat']:.2f}->{stats['skew_ica']:.2f} "
                    f"split-half {stats['split_half']:.2f} ({stats['split_null']:.2f}) iters={stats['n_iter']}"
                )
            del pcas_e, pcas_o, even_work, odd_work, solved
            if device.type == "cuda":
                torch.cuda.empty_cache()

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
