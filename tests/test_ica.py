import pytest
import torch
from rslens.ica import best_cos, fastica_batched, moments
from sprout.diagnostics import random_orthogonal

from tga_retrofit.ica import fit_ica_subspace


def test_ica_exact_inverse_full_and_rank_deficient():
    torch.manual_seed(0)
    n, d = 4096, 32
    s_live = torch.distributions.Exponential(1.0).sample((n, 27))
    s_live = s_live - s_live.mean(0)
    s_dead = torch.ones(n, 5) * 3.14
    S = torch.cat([s_live, s_dead], dim=1).double()
    A_true = random_orthogonal(d, generator=torch.Generator().manual_seed(7), dtype=torch.float64)
    X = S @ A_true.T

    res = fit_ica_subspace(X, seed=0, rank_tol=1e-4)
    assert res["rank"] == 27
    W, Winv = res["W"], res["Winv"]
    eye_err = (W @ Winv - torch.eye(d, dtype=torch.float64)).abs().max().item()
    assert eye_err < 1e-11, f"W @ Winv error {eye_err}"

    y = (X - res["mu"]) @ W.T
    y_oriented = y * res["s"][None, :]
    _, skew = moments(y_oriented[:, :27])
    assert (skew > 0.5).all(), f"Expected positive oriented skew, got min {skew.min().item()}"
    rec_cos = best_cos(Winv[:, :27], A_true[:, :27])
    assert rec_cos.median().item() > 0.99, f"Expected near-exact source recovery, got {rec_cos.median().item()}"


@pytest.mark.skipif(not torch.cuda.is_available(), reason="CUDA required")
def test_cuda_batched_fastica_matches_exact_orthogonality_and_recovery():
    torch.manual_seed(0)
    dev = torch.device("cuda")
    n, d = 4096, 32
    s_live = torch.distributions.Exponential(1.0).sample((n, 27))
    s_live = s_live - s_live.mean(0)
    S = torch.cat([s_live, torch.ones(n, 5) * 2.0], dim=1).double()
    A_true = random_orthogonal(d, generator=torch.Generator().manual_seed(13), dtype=torch.float64)
    X = S @ A_true.T

    res = fit_ica_subspace(X, seed=0, rank_tol=1e-4, ica_device=dev)
    assert res["rank"] == 27
    eye_err = (res["W"] @ res["Winv"] - torch.eye(d, dtype=torch.float64)).abs().max().item()
    assert eye_err < 1e-11, f"CUDA W @ Winv error {eye_err}"
    rec_cos = best_cos(res["Winv"][:, :27], A_true[:, :27])
    assert rec_cos.median().item() > 0.99

    # Batched check across 4 simultaneous problems
    Z = torch.randn(4, 2048, 16, device=dev, dtype=torch.float32)
    Z = Z - Z.mean(dim=1, keepdim=True)
    solved = fastica_batched([Z[i] for i in range(4)], [0, 1, 2, 3], max_iter=100)
    R_b = torch.stack([r for r, _ in solved], dim=0)
    iters = [it for _, it in solved]
    assert R_b.shape == (4, 16, 16)
    orth_err = (R_b @ R_b.mT - torch.eye(16, dtype=torch.float64)).abs().max().item()
    assert orth_err < 1e-11
    assert len(iters) == 4
