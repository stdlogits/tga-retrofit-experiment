import torch
from torch import nn

from dga_retrofit.optim import NAdam, NorMuonH, lr_multiplier, resolve_wsd_spans


def test_normuonh_hyperball_preserves_radius_and_syncs_bf16():
    torch.manual_seed(0)
    w1 = nn.Parameter(torch.randn(64, 32, dtype=torch.float32) * 0.1)
    w2 = nn.Parameter(torch.randn(64, 32, dtype=torch.float32) * 0.2)
    r1, r2 = w1.norm().item(), w2.norm().item()

    opt = NorMuonH([{"params": [w1, w2], "lr": 1e-2, "hyperball": True}], lr=1e-2, hyperball=True)
    opt.materialize()
    # Simulate BF16 working copies backed by FP32 masters
    w1.data = w1.data.to(torch.bfloat16)
    w2.data = w2.data.to(torch.bfloat16)

    for _ in range(15):
        w1.grad = torch.randn_like(w1)
        w2.grad = torch.randn_like(w2)
        opt.step()

    masters = opt._buckets[0].master
    assert abs(masters[0].norm().item() - r1) < 1e-5
    assert abs(masters[1].norm().item() - r2) < 1e-5
    assert (w1.data.float() - masters[0].to(torch.bfloat16).float()).abs().max().item() == 0.0


def test_normuonh_zero_lr_exact_identity():
    torch.manual_seed(1)
    w = nn.Parameter(torch.randn(16, 32, dtype=torch.float32))
    orig = w.detach().clone()
    opt = NorMuonH([{"params": [w], "lr": 0.0, "hyperball": True}], lr=0.0, hyperball=True)
    opt.materialize()
    w.grad = torch.randn_like(w)
    opt.step()
    assert torch.equal(w.detach(), orig)


def test_nadam_converges_on_quadratic():
    torch.manual_seed(2)
    target = torch.randn(4, 16)
    p = nn.Parameter(torch.zeros_like(target))
    opt = NAdam([p], lr=5e-2)
    for _ in range(250):
        opt.zero_grad(set_to_none=True)
        loss = (p - target).pow(2).mean()
        loss.backward()
        opt.step()
    assert (p - target).pow(2).mean().item() < 1e-4


def test_lr_schedule_shapes():
    # 2% warmup, 73% stable, 25% cooldown (uncapped at 1000 steps)
    assert resolve_wsd_spans(1000) == (20, 730, 250)
    # Warmup capped at 200 for long runs (200 / 14800 / 5000)
    assert resolve_wsd_spans(20000, warmup_frac=0.02, warmup_cap=200, decay_frac=0.25) == (200, 14800, 5000)

    # Warmup rises linearly to 1.0
    assert abs(lr_multiplier(0, 1000, schedule="wsd") - 1 / 20) < 1e-6
    assert abs(lr_multiplier(19, 1000, schedule="wsd") - 1.0) < 1e-6
    # Stable holds 1.0 through step 749 (1-indexed 750)
    assert abs(lr_multiplier(500, 1000, schedule="wsd") - 1.0) < 1e-6
    assert abs(lr_multiplier(749, 1000, schedule="wsd") - 1.0) < 1e-6
    # 1 - sqrt(t) decay over the last 250 steps: at midpoint (t=0.5) = 1 - sqrt(0.5), at end (t=1.0) = 0.0
    assert abs(lr_multiplier(749 + 125, 1000, schedule="wsd") - (1.0 - 0.5 ** 0.5)) < 1e-6
    assert abs(lr_multiplier(999, 1000, schedule="wsd") - 0.0) < 1e-6
    # Cosine option respects min_ratio
    assert abs(lr_multiplier(99, 100, warmup=10, schedule="cosine", min_ratio=0.1) - 0.1) < 1e-6
