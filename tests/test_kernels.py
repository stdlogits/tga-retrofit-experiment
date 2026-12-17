import pytest
import torch

from tga_retrofit.adapter import causal_mask
from tga_retrofit.distill import kl_rows
from tga_retrofit.kernels import flash_attn_kl, triton_available


def _ref_attn_kl(
    qt: torch.Tensor,
    kt: torch.Tensor,
    qs: torch.Tensor,
    ks: torch.Tensor,
    scaling: float,
    skip: int,
    sliding_window: int | None,
) -> torch.Tensor:
    B, H, T, HD = qs.shape
    KV = ks.shape[1]
    G = H // KV
    mask = causal_mask(T, qs.device, sliding_window=sliding_window)

    # Match BF16 QK matmul -> FP32 softmax/KL reference
    qt_b, kt_b = qt.to(torch.bfloat16), kt.to(torch.bfloat16)
    qs_b, ks_b = qs.to(torch.bfloat16), ks.to(torch.bfloat16)

    lt = torch.matmul(qt_b.view(B, KV, G, T, HD), kt_b.unsqueeze(2).transpose(-1, -2)).float().reshape(B, H, T, T) * scaling
    ls = torch.matmul(qs_b.view(B, KV, G, T, HD), ks_b.unsqueeze(2).transpose(-1, -2)).float().reshape(B, H, T, T) * scaling
    lp_t = lt.masked_fill(~mask, -1e9).log_softmax(dim=-1)
    lp_s = ls.masked_fill(~mask, -1e9).log_softmax(dim=-1)
    return kl_rows(lp_t, lp_s)[..., skip:].mean()


@pytest.mark.skipif(not (torch.cuda.is_available() and triton_available()), reason="CUDA + Triton required")
@pytest.mark.parametrize(
    "B,H,KV,T,HD,skip,window",
    [
        (2, 4, 2, 128, 64, 16, None),
        (2, 8, 4, 256, 128, 16, None),
        (2, 8, 2, 256, 256, 16, None),
        (2, 4, 2, 173, 128, 13, 64),
        (1, 4, 1, 96, 128, 0, None),
    ],
)
def test_flash_attn_kl_matches_reference_fwd_and_bwd(B, H, KV, T, HD, skip, window):
    torch.manual_seed(42)
    dev = torch.device("cuda")
    scaling = HD ** -0.5

    qt = torch.randn(B, H, T, HD, device=dev, dtype=torch.float32) * 0.5
    kt = torch.randn(B, KV, T, HD, device=dev, dtype=torch.float32) * 0.5
    qs_ref = (torch.randn(B, H, T, HD, device=dev, dtype=torch.float32) * 0.5).requires_grad_(True)
    ks_ref = (torch.randn(B, KV, T, HD, device=dev, dtype=torch.float32) * 0.5).requires_grad_(True)
    qs_tri = qs_ref.detach().clone().requires_grad_(True)
    ks_tri = ks_ref.detach().clone().requires_grad_(True)

    loss_ref = _ref_attn_kl(qt, kt, qs_ref, ks_ref, scaling, skip, window)
    loss_ref.backward()

    loss_tri = flash_attn_kl(qt, kt, qs_tri, ks_tri, scaling=scaling, skip=skip, sliding_window=window)
    loss_tri.backward()

    assert torch.allclose(loss_tri, loss_ref, rtol=1e-3, atol=1e-4), (
        f"KL mismatch: tri={loss_tri.item():.6f} vs ref={loss_ref.item():.6f}"
    )

    dq_rel = (qs_tri.grad - qs_ref.grad).abs().max() / qs_ref.grad.abs().max().clamp_min(1e-6)
    dk_rel = (ks_tri.grad - ks_ref.grad).abs().max() / ks_ref.grad.abs().max().clamp_min(1e-6)
    assert dq_rel.item() < 2e-2, f"dQ max rel err {dq_rel.item():.4e}"
    assert dk_rel.item() < 2e-2, f"dK max rel err {dk_rel.item():.4e}"
    # Cosine similarity of full gradient vectors should be > 0.9999
    dq_cos = torch.nn.functional.cosine_similarity(qs_tri.grad.flatten(), qs_ref.grad.flatten(), dim=0).item()
    dk_cos = torch.nn.functional.cosine_similarity(ks_tri.grad.flatten(), ks_ref.grad.flatten(), dim=0).item()
    assert dq_cos > 0.9999, f"dQ cos {dq_cos:.6f}"
    assert dk_cos > 0.9999, f"dK cos {dk_cos:.6f}"
