"""Stage 1 — ICA rotation basis fitting for attention keys.

For every target attention layer and KV head, fits symmetric logcosh FastICA on the full ``head_dim``
keys in the live covariance subspace (eigenvalues above ``rank_tol * max_eig``) and completes any
constant nullspace directions orthogonally so the resulting ``W`` and ``Winv`` are always exact
inverses (``W @ Winv = I`` to machine precision, never singular even when rotary dims are rank-deficient).

Performance:
- Reads directly from ``TeacherCache`` (no full LM forward pass needed!).
- Runs batched symmetric logcosh FastICA in PyTorch FP64 (on CUDA when available, or parallel CPU
  threads via ``ThreadPoolExecutor`` on Apple silicon / CPU) — ~10-30x faster than serial sklearn
  FastICA while maintaining exact FP64 orthogonality.
- Computes held-out excess kurtosis, |skew|, and split-half stability ``|cos|`` against a whitened
  random null, and saves compact basis tensors (~5 MB for Qwen3.5-2B).
"""

from __future__ import annotations

import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import torch
import torch.nn.functional as F
from torch import Tensor

from .adapter import TeacherAttention, default_device
from .cache import TeacherCache
from .paths import SUMMARY, ica_path, model_stem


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
    """Symmetric orthogonalization ``(W W^T)^{-1/2} W`` in FP64."""
    gram = W @ W.T
    eigvals, eigvecs = torch.linalg.eigh(gram)
    inv_sqrt = eigvals.clamp_min(1e-30).rsqrt()
    return (eigvecs * inv_sqrt[None, :]) @ eigvecs.T @ W


def fastica_whitened(
    Z: Tensor,
    *,
    seed: int = 0,
    max_iter: int = 400,
    tol: float = 1e-4,
    accel_device: torch.device | None = None,
) -> tuple[Tensor, int]:
    """Symmetric logcosh FastICA on pre-whitened data ``Z`` ``[N, r]`` (FP64).

    When ``accel_device`` is MPS (which lacks FP64), offloads the heavy ``[N, r] @ [r, r]``
    ``tanh`` matmuls to MPS in FP32 while keeping symmetric decorrelation exact in FP64 on CPU
    (~5x faster with identical recovery and machine-precision orthogonality). On CUDA everything
    runs natively in FP64.
    """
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
        Y = Z @ R.T  # [N, r]
        g = torch.tanh(Y)
        gp = (1.0 - g.square()).mean(dim=0)  # [r]
        R_new = (g.T @ Z) * inv_n - gp[:, None] * R
        R_new = _sym_decorrelate(R_new)
        lim = (1.0 - (R_new * R).sum(dim=1).abs()).max().item()
        R = R_new
        if lim < tol:
            break
    return R, it


def fit_ica_subspace(
    X: Tensor,
    *,
    seed: int = 0,
    rank_tol: float = 1e-4,
    max_iter: int = 400,
    tol: float = 1e-4,
    ica_device: torch.device | None = None,
) -> dict[str, Tensor | int]:
    """Fit exact-inverse live-subspace FastICA on rows of ``X`` ``[N, d]`` (FP64).

    Returns a dict with:
    - ``W`` ``[d, d]``: unmixing matrix (``y = (x - mu) @ W.T``)
    - ``Winv`` ``[d, d]``: exact inverse mixing matrix (``W @ Winv = I``)
    - ``mu`` ``[d]``: empirical mean of ``X``
    - ``tau`` ``[d]``: per-component std of ``(X - mu) @ W.T`` (1.0 for dead components)
    - ``s`` ``[d]``: skew-orientation signs in ``{-1, +1}`` (+1 for dead components)
    - ``rank``: number of live covariance directions
    - ``n_iter``: FastICA iterations taken
    """
    # Covariance & PCA run in FP64 on CUDA or CPU; MPS accelerates the big FastICA matmuls
    fp64_dev = ica_device if (ica_device is not None and ica_device.type == "cuda") else torch.device("cpu")
    accel_dev = ica_device if (ica_device is not None and ica_device.type == "mps") else None
    Xd = X.double().to(fp64_dev)
    n, d = Xd.shape
    mu = Xd.mean(dim=0)
    Xc = Xd - mu
    cov = (Xc.T @ Xc) / max(n - 1, 1)
    eigvals, eigvecs = torch.linalg.eigh(cov)
    # Sort descending
    eigvals = eigvals.flip(0)
    eigvecs = eigvecs.flip(1)

    max_eig = eigvals[0].clamp_min(1e-30)
    rank = int((eigvals > rank_tol * max_eig).sum().item())
    rank = max(1, min(d, rank))

    U_live = eigvecs[:, :rank]  # [d, r]
    e_live = eigvals[:rank].clamp_min(1e-30)
    inv_sqrt = e_live.rsqrt()
    sqrt_e = e_live.sqrt()

    Z = (Xc @ U_live) * inv_sqrt[None, :]  # [N, r], unit covariance
    R, n_iter = fastica_whitened(Z, seed=seed, max_iter=max_iter, tol=tol, accel_device=accel_dev)

    W_live = (R * inv_sqrt[None, :]) @ U_live.T  # [r, d]
    A_live = (U_live * sqrt_e[None, :]) @ R.T    # [d, r]

    if rank < d:
        U_dead = eigvecs[:, rank:]  # [d, d - r], orthonormal and orthogonal to U_live
        W = torch.cat((W_live, U_dead.T), dim=0)
        Winv = torch.cat((A_live, U_dead), dim=1)
    else:
        W = W_live
        Winv = A_live

    y = Xc @ W.T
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
        "mu": mu.cpu(),
        "tau": tau.cpu(),
        "s": s.cpu(),
        "rank": rank,
        "n_iter": n_iter,
    }


def _orth_optimize(
    Zk_cpu: Tensor,
    Zq_cpu: Tensor | None,
    *,
    mode: str,
    seed: int = 0,
    steps: int = 400,
    lr: float = 0.15,
    device: torch.device | None = None,
) -> Tensor:
    """Optimize an orthogonal matrix ``R`` ``[r, r]`` via skew-symmetric exponential map + Adam."""
    dev = device if device is not None else torch.device("cpu")
    r = Zk_cpu.shape[1]
    Zk = Zk_cpu.float().to(dev)
    Zq = None if Zq_cpu is None else Zq_cpu.float().to(dev)
    R0 = random_orthogonal(r, seed, dtype=torch.float32).to(dev)
    A = torch.zeros(r, r, device=dev, requires_grad=True)
    opt = torch.optim.Adam([A], lr=lr)
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=steps, eta_min=1e-3)
    for _ in range(steps):
        opt.zero_grad()
        S = 0.5 * (A - A.T)
        Rm = torch.linalg.matrix_exp(S) @ R0
        Yk = Zk @ Rm.T
        if mode == "skew":
            # Direct SiLU energy asymmetry: maximize sum_i (E[silu(y_i)^2] - E[silu(-y_i)^2])^2
            ep = F.silu(Yk).pow(2).mean(dim=0)
            em = F.silu(-Yk).pow(2).mean(dim=0)
            loss = -(ep - em).pow(2).sum()
        elif mode == "joint":
            assert Zq is not None
            Yq = Zq @ Rm.T
            Ykn = Yk / Yk.std(dim=0, keepdim=True).clamp_min(1e-6)
            Yqn = Yq / Yq.std(dim=0, keepdim=True).clamp_min(1e-6)
            lk = (Ykn.abs() + F.softplus(-2.0 * Ykn.abs()) - 0.6931472).mean(dim=0)
            lq = (Yqn.abs() + F.softplus(-2.0 * Yqn.abs()) - 0.6931472).mean(dim=0)
            loss = lk.sum() + lq.sum()
        elif mode == "skew-joint":
            assert Zq is not None
            Yq = Zq @ Rm.T
            Ykn = Yk / Yk.std(dim=0, keepdim=True).clamp_min(1e-6)
            Yqn = Yq / Yq.std(dim=0, keepdim=True).clamp_min(1e-6)
            ak = F.silu(Ykn).pow(2).mean(dim=0) - F.silu(-Ykn).pow(2).mean(dim=0)
            aq = F.silu(Yqn).pow(2).mean(dim=0) - F.silu(-Yqn).pow(2).mean(dim=0)
            loss = -(ak.abs().sum() + aq.abs().sum())
        else:
            raise ValueError(f"Unknown orth contrast mode {mode!r}")
        loss.backward()
        opt.step()
        sched.step()
    with torch.no_grad():
        S = 0.5 * (A - A.T)
        return _sym_decorrelate((torch.linalg.matrix_exp(S) @ R0).cpu().double())


def fit_skew_ica_subspace(
    X: Tensor,
    *,
    seed: int = 0,
    rank_tol: float = 1e-4,
    steps: int = 400,
    lr: float = 0.15,
    ica_device: torch.device | None = None,
) -> dict[str, Tensor | int]:
    """Fit exact-inverse live-subspace SiLU-asymmetry (skew) ICA on rows of ``X`` ``[N, d]``."""
    Xd = X.cpu().double()
    n, d = Xd.shape
    mu = Xd.mean(dim=0)
    Xc = Xd - mu
    eigvals, eigvecs = torch.linalg.eigh((Xc.T @ Xc) / max(n - 1, 1))
    eigvals, eigvecs = eigvals.flip(0), eigvecs.flip(1)
    rank = max(1, min(d, int((eigvals > rank_tol * eigvals[0].clamp_min(1e-30)).sum().item())))

    U_live, e_live = eigvecs[:, :rank], eigvals[:rank].clamp_min(1e-30)
    Z = (Xc @ U_live) * e_live.rsqrt()[None, :]
    R = _orth_optimize(Z, None, mode="skew", seed=seed, steps=steps, lr=lr, device=ica_device)

    W_live = (R * e_live.rsqrt()[None, :]) @ U_live.T
    A_live = (U_live * e_live.sqrt()[None, :]) @ R.T
    if rank < d:
        U_dead = eigvecs[:, rank:]
        W = torch.cat((W_live, U_dead.T), dim=0)
        Winv = torch.cat((A_live, U_dead), dim=1)
    else:
        W, Winv = W_live, A_live

    y = Xc @ W.T
    tau = y.std(dim=0)
    _, skew = moments(y)
    s = torch.where(skew >= 0.0, 1.0, -1.0).double()
    if rank < d:
        tau[rank:] = 1.0
        s[rank:] = 1.0
    return {
        "W": W.cpu(),
        "Winv": Winv.cpu(),
        "mu": mu.cpu(),
        "tau": tau.clamp_min(1e-12).cpu(),
        "s": s.cpu(),
        "rank": rank,
        "n_iter": steps,
    }


def fit_joint_ica_subspace(
    Q: Tensor,
    K: Tensor,
    *,
    mode: str = "joint",
    seed: int = 0,
    rank_tol: float = 1e-4,
    steps: int = 400,
    lr: float = 0.15,
    ica_device: torch.device | None = None,
) -> dict[str, Tensor | int]:
    """Fit exact-inverse balanced joint Q+K ICA on paired ``Q`` ``[Nq, d]`` and ``K`` ``[Nk, d]``.

    Uses the balanced QK pre-transform ``M = Lambda^{1/4} V^T C_K^{-1/2}`` (where
    ``C_K^{1/2} C_Q C_K^{1/2} = V Lambda V^T``) so ``M K`` and ``M^{-T} Q`` share the identical
    diagonal covariance ``Lambda^{1/2}``, then optimizes a shared orthogonal ``R`` under either
    joint ``logcosh`` (``mode="joint"``) or L1 SiLU-energy asymmetry (``mode="skew-joint"``).
    """
    Kd = K.cpu().double()
    Qd = Q.cpu().double()
    nk, d = Kd.shape
    mu_k = Kd.mean(dim=0)
    Kc = Kd - mu_k
    Qc = Qd - Qd.mean(dim=0)
    eigvals, eigvecs = torch.linalg.eigh((Kc.T @ Kc) / max(nk - 1, 1))
    eigvals, eigvecs = eigvals.flip(0), eigvecs.flip(1)
    rank = max(1, min(d, int((eigvals > rank_tol * eigvals[0].clamp_min(1e-30)).sum().item())))

    U_live, e_live = eigvecs[:, :rank], eigvals[:rank].clamp_min(1e-30)
    Q_adj = (Qc @ U_live) * e_live.sqrt()[None, :]
    lam, V = torch.linalg.eigh((Q_adj.T @ Q_adj) / max(len(Qd) - 1, 1))
    lam, V = lam.flip(0).clamp_min(1e-12), V.flip(1)

    M = (lam.pow(0.25)[:, None] * V.T) @ (e_live.rsqrt()[:, None] * U_live.T)
    MinvT = (lam.pow(-0.25)[:, None] * V.T) @ (e_live.sqrt()[:, None] * U_live.T)
    M_pinv = (U_live * e_live.sqrt()[None, :]) @ (V * lam.pow(-0.25)[None, :])

    Zk = Kc @ M.T
    Zq = Qc @ MinvT.T
    if len(Zq) > len(Zk):
        Zq = Zq[:: max(1, len(Zq) // len(Zk))][: len(Zk)]

    R = _orth_optimize(Zk, Zq, mode=mode, seed=seed, steps=steps, lr=lr, device=ica_device)
    W_live = R @ M
    A_live = M_pinv @ R.T
    if rank < d:
        U_dead = eigvecs[:, rank:]
        W = torch.cat((W_live, U_dead.T), dim=0)
        Winv = torch.cat((A_live, U_dead), dim=1)
    else:
        W, Winv = W_live, A_live

    y = Kc @ W.T
    tau = y.std(dim=0)
    _, skew = moments(y)
    s = torch.where(skew >= 0.0, 1.0, -1.0).double()
    if rank < d:
        tau[rank:] = 1.0
        s[rank:] = 1.0
    return {
        "W": W.cpu(),
        "Winv": Winv.cpu(),
        "mu": mu_k.cpu(),
        "tau": tau.clamp_min(1e-12).cpu(),
        "s": s.cpu(),
        "rank": rank,
        "n_iter": steps,
    }


def make_control_basis(
    X: Tensor,
    kind: str,
    *,
    ica_entry: dict[str, Tensor | int] | None = None,
    seed: int = 0,
    rank_tol: float = 1e-4,
) -> dict[str, Tensor | int]:
    """Construct a basis dict ``(W, Winv, mu, tau, s, rank)`` for ``kind`` in
    ``{'ica', 'ica-neg', 'native', 'rotated', 'whitened-random'}``.
    """
    kind = kind.lower()
    if kind == "ica":
        assert ica_entry is not None
        return dict(ica_entry)
    if kind == "ica-neg":
        assert ica_entry is not None
        out = dict(ica_entry)
        out["s"] = -ica_entry["s"].clone()
        return out

    Xd = X.double()
    n, d = Xd.shape
    mu = Xd.mean(dim=0)
    Xc = Xd - mu
    rank = d
    if kind == "native":
        W = torch.eye(d, dtype=torch.float64)
        Winv = W.clone()
    elif kind == "rotated":
        W = random_orthogonal(d, seed=seed, dtype=torch.float64)
        Winv = W.T.contiguous()
    elif kind == "whitened-random":
        cov = (Xc.T @ Xc) / max(n - 1, 1)
        eigvals, eigvecs = torch.linalg.eigh(cov)
        eigvals = eigvals.flip(0)
        eigvecs = eigvecs.flip(1)
        rank = max(1, int((eigvals > rank_tol * eigvals[0].clamp_min(1e-30)).sum().item()))
        U_live, e_live = eigvecs[:, :rank], eigvals[:rank].clamp_min(1e-30)
        R = random_orthogonal(rank, seed=seed, dtype=torch.float64)
        W_live = (R * e_live.rsqrt()[None, :]) @ U_live.T
        A_live = (U_live * e_live.sqrt()[None, :]) @ R.T
        if rank < d:
            U_dead = eigvecs[:, rank:]
            W = torch.cat((W_live, U_dead.T), dim=0)
            Winv = torch.cat((A_live, U_dead), dim=1)
        else:
            W, Winv = W_live, A_live
    else:
        raise ValueError(f"Unknown basis kind {kind!r}")

    y = Xc @ W.T
    tau = y.std(dim=0).clamp_min(1e-12)
    _, skew = moments(y)
    s = torch.where(skew >= 0.0, 1.0, -1.0).double()
    if rank < d:
        tau[rank:] = 1.0
        s[rank:] = 1.0
    return {"W": W, "Winv": Winv, "mu": mu, "tau": tau, "s": s, "rank": rank, "n_iter": 0}


def fit_model_ica(
    cache: TeacherCache,
    *,
    rank_tol: float = 1e-4,
    max_iter: int = 400,
    tol: float = 1e-4,
    workers: int = 6,
    device_name: str | None = None,
    overwrite: bool = False,
    log=print,
) -> Path:
    """Stage 1: fit full-head post-``k_norm`` ICA per ``(layer, kv_head)`` from ``TeacherCache``."""
    out_path = ica_path(cache.model_id, cache.seq_len)
    if out_path.exists() and not overwrite:
        log(f"ICA basis already present at {out_path}; pass --overwrite to refit")
        return out_path

    out_path.parent.mkdir(parents=True, exist_ok=True)
    SUMMARY.mkdir(parents=True, exist_ok=True)

    device = torch.device(device_name) if device_name else default_device()
    ica_dev = device
    even_idx = cache.calib_fit_indices
    odd_idx = cache.eval_indices
    skip = cache.skip

    t0 = time.time()
    log(
        f"fitting Stage 1 ICA on {cache.model_id}: "
        f"{len(cache.att_layers)} layers, {len(even_idx)} fit docs / {len(odd_idx)} held-out docs "
        f"(FastICA device: {ica_dev}) ..."
    )

    keys_even: dict[tuple[int, int], Tensor] = {}
    keys_odd: dict[tuple[int, int], Tensor] = {}
    for l in cache.att_layers:
        sp = cache.specs[l]
        ta = TeacherAttention(sp, cache.teacher_weights[l], compute_dtype=cache.dtype).to(device)
        xe = cache.load_x(l, even_idx, device=device)
        xo = cache.load_x(l, odd_idx, device=device)
        _, ke = ta.qk(xe, apply_norms=True)
        _, ko = ta.qk(xo, apply_norms=True)
        ke = ke[:, skip:].reshape(-1, sp.kv_heads, sp.head_dim).cpu()
        ko = ko[:, skip:].reshape(-1, sp.kv_heads, sp.head_dim).cpu()
        for g in range(sp.kv_heads):
            keys_even[(l, g)] = ke[:, g].contiguous()
            keys_odd[(l, g)] = ko[:, g].contiguous()

    log(f"  extracted calibration keys in {time.time() - t0:.1f}s")

    def _fit_one(key: tuple[int, int]) -> tuple[tuple[int, int], dict]:
        Ke, Ko = keys_even[key], keys_odd[key]
        fit_e = fit_ica_subspace(Ke, seed=0, rank_tol=rank_tol, max_iter=max_iter, tol=tol, ica_device=ica_dev)
        fit_o = fit_ica_subspace(Ko, seed=1, rank_tol=rank_tol, max_iter=max_iter, tol=tol, ica_device=ica_dev)
        mu = fit_e["mu"]
        Ko_c = Ko.double() - mu
        y_ica = Ko_c @ fit_e["W"].T
        r = int(fit_e["rank"])
        ku_nat, sk_nat = moments(Ko_c)
        ku_ica, sk_ica = moments(y_ica[:, :r])
        shalf = best_cos(fit_e["Winv"][:, :r], fit_o["Winv"][:, :int(fit_o["rank"])]).median().item()
        wr_e = make_control_basis(Ke, "whitened-random", seed=11, rank_tol=rank_tol)
        wr_o = make_control_basis(Ko, "whitened-random", seed=12, rank_tol=rank_tol)
        null_cos = best_cos(wr_e["Winv"][:, :int(wr_e["rank"])], wr_o["Winv"][:, :int(wr_o["rank"])]).median().item()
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

    tasks = [(l, g) for l in cache.att_layers for g in range(cache.specs[l].kv_heads)]
    results: dict[tuple[int, int], dict] = {}
    if ica_dev.type in ("cuda", "mps") or workers <= 1:
        iterator = (_fit_one(key) for key in tasks)
    else:
        pool = ThreadPoolExecutor(max_workers=min(workers, len(tasks)))
        iterator = pool.map(_fit_one, tasks)
    try:
        for k, res in iterator:
            results[k] = res
            s = res["stats"]
            log(f"  L{k[0]} kv{k[1]}: rank={s['rank']} kurt {s['kurt_nat']:.2f}->{s['kurt_ica']:.2f} "
                f"|skew| {s['skew_nat']:.2f}->{s['skew_ica']:.2f} split-half {s['split_half']:.2f} ({s['split_null']:.2f}) "
                f"iters={s['n_iter']}")
    finally:
        if ica_dev.type not in ("cuda", "mps") and workers > 1:
            pool.shutdown()

    payload = {
        "model_id": cache.model_id,
        "seq_len": cache.seq_len,
        "rank_tol": rank_tol,
        "att_layers": cache.att_layers,
        "bases": {k: v["fit"] for k, v in results.items()},
        "stats": {k: v["stats"] for k, v in results.items()},
    }
    torch.save(payload, out_path)

    md = [
        f"# Stage 1 ICA basis: {cache.model_id} (full head_dim)",
        "",
        (f"Fitted on {len(even_idx)} even DCLM docs (T={cache.seq_len}, skip={skip}), evaluated on {len(odd_idx)} odd docs. "
        f"Wall time: {time.time() - t0:.1f}s."),
        "",
        "| layer, kv | rank | kurt native -> ICA | dims > 3 | |skew| native -> ICA | split-half |cos| (null) | iters |",
        "|---|---:|---|---:|---|---|---:|",
    ]
    for l, g in tasks:
        s = results[(l, g)]["stats"]
        md.append(
            f"| L{l} kv{g} | {s['rank']} | {s['kurt_nat']:.2f} -> {s['kurt_ica']:.2f} | {s['kurt_gt3']} | "
            f"{s['skew_nat']:.2f} -> {s['skew_ica']:.2f} | {s['split_half']:.2f} ({s['split_null']:.2f}) | {s['n_iter']} |"
        )
    summary_path = SUMMARY / f"ica_{model_stem(cache.model_id)}.md"
    summary_path.write_text("\n".join(md) + "\n")
    log(f"saved ICA basis to {out_path} and summary to {summary_path} ({time.time() - t0:.1f}s)")
    return out_path
