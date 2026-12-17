import torch

from tga_retrofit.ica import (
    best_cos,
    fit_ica_subspace,
    fit_joint_ica_subspace,
    fit_skew_ica_subspace,
    make_control_basis,
    moments,
    random_orthogonal,
)


def test_ica_exact_inverse_full_and_rank_deficient():
    torch.manual_seed(0)
    n, d = 4096, 32
    # 27 super-Gaussian independent sources + 5 exact constant directions
    s_live = torch.distributions.Exponential(1.0).sample((n, 27))
    s_live = s_live - s_live.mean(0)
    s_dead = torch.ones(n, 5) * 3.14
    S = torch.cat([s_live, s_dead], dim=1).double()
    A_true = random_orthogonal(d, seed=7)
    X = S @ A_true.T

    res = fit_ica_subspace(X, seed=0, rank_tol=1e-4)
    assert res["rank"] == 27
    W, Winv = res["W"], res["Winv"]
    eye_err = (W @ Winv - torch.eye(d, dtype=torch.float64)).abs().max().item()
    assert eye_err < 1e-11, f"W @ Winv error {eye_err}"

    # Verify live components recovered true skewed sources and oriented positively
    y = (X - res["mu"]) @ W.T
    y_oriented = y * res["s"][None, :]
    _, skew = moments(y_oriented[:, :27])
    assert (skew > 0.5).all(), f"Expected positive oriented skew, got min {skew.min().item()}"
    rec_cos = best_cos(Winv[:, :27], A_true[:, :27])
    assert rec_cos.median().item() > 0.99, f"Expected near-exact source recovery, got {rec_cos.median().item()}"


def test_control_bases_invertible():
    torch.manual_seed(1)
    X = torch.randn(512, 16, dtype=torch.float64)
    ica_entry = fit_ica_subspace(X, seed=0)
    for kind in ("ica", "ica-neg", "native", "rotated", "whitened-random"):
        b = make_control_basis(X, kind, ica_entry=ica_entry, seed=3)
        err = (b["W"] @ b["Winv"] - torch.eye(16, dtype=torch.float64)).abs().max().item()
        assert err < 1e-11, f"{kind} inverse error {err}"
    neg = make_control_basis(X, "ica-neg", ica_entry=ica_entry)
    assert torch.equal(neg["s"], -ica_entry["s"])


def test_skew_and_joint_ica_exact_inverse():
    torch.manual_seed(2)
    n, d = 1024, 16
    s_live = torch.distributions.Exponential(1.0).sample((n, 13))
    s_live = s_live - s_live.mean(0)
    S = torch.cat([s_live, torch.ones(n, 3)], dim=1).double()
    A = random_orthogonal(d, seed=9)
    K = S @ A.T
    Q = torch.randn(2 * n, d, dtype=torch.float64)

    sk = fit_skew_ica_subspace(K, seed=0, steps=40)
    assert sk["rank"] == 13
    assert (sk["W"] @ sk["Winv"] - torch.eye(d, dtype=torch.float64)).abs().max().item() < 1e-11

    jt = fit_joint_ica_subspace(Q, K, mode="joint", seed=0, steps=40)
    assert jt["rank"] == 13
    assert (jt["W"] @ jt["Winv"] - torch.eye(d, dtype=torch.float64)).abs().max().item() < 1e-11

    sj = fit_joint_ica_subspace(Q, K, mode="skew-joint", seed=0, steps=40)
    assert sj["rank"] == 13
    assert (sj["W"] @ sj["Winv"] - torch.eye(d, dtype=torch.float64)).abs().max().item() < 1e-11
