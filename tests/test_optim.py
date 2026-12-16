import torch
from torch import nn

from dga_retrofit.optim import (
    NAdam,
    NorMuonH,
    lr_multiplier,
    resolve_rsqrt_flat_step,
    resolve_wsd_spans,
)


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
    # Explicit warmup_cap caps warmup; uncapped when warmup_cap=None
    assert resolve_wsd_spans(20000, warmup_frac=0.02, warmup_cap=200, decay_frac=0.25) == (200, 14800, 5000)
    assert resolve_wsd_spans(20000, warmup_frac=0.02, warmup_cap=None, decay_frac=0.25) == (400, 14600, 5000)
    # Fixed reference length anchors warmup to 2% of ref_steps regardless of total_steps
    assert resolve_wsd_spans(16000, ref_steps=4000, warmup_frac=0.02, decay_frac=0.25) == (80, 11920, 4000)
    assert resolve_rsqrt_flat_step(16000, ref_steps=4000) == 3000

    # Flat WSD shape: linear warmup, constant 1.0, then 1 - sqrt(t) cooldown
    assert abs(lr_multiplier(0, 1000, schedule="wsd", lr_shape="flat") - 1 / 20) < 1e-6
    assert abs(lr_multiplier(19, 1000, schedule="wsd", lr_shape="flat") - 1.0) < 1e-6
    assert abs(lr_multiplier(500, 1000, schedule="wsd", lr_shape="flat") - 1.0) < 1e-6
    assert abs(lr_multiplier(749, 1000, schedule="wsd", lr_shape="flat") - 1.0) < 1e-6
    assert abs(lr_multiplier(749 + 125, 1000, schedule="wsd", lr_shape="flat") - (1.0 - 0.5 ** 0.5)) < 1e-6
    assert abs(lr_multiplier(999, 1000, schedule="wsd", lr_shape="flat") - 0.0) < 1e-6

    # rsqrt extended stable decay (pretrain-experiment form):
    # - warmup = 2% of ref_steps (80 steps for ref_steps=4000)
    # - flat 1.0 through 75% of ref_steps (1-indexed step 3000, 0-indexed 2999)
    # - 1/sqrt(t) = sqrt(3000 / s) past step 3000 through stable phase
    # - multiplied by (1 - sqrt(u)) during final 25% cooldown
    assert abs(lr_multiplier(79, 16000, ref_steps=4000, schedule="wsd", lr_shape="rsqrt") - 1.0) < 1e-6
    assert abs(lr_multiplier(2999, 16000, ref_steps=4000, schedule="wsd", lr_shape="rsqrt") - 1.0) < 1e-6
    # At 1-indexed s=12000 (0-indexed 11999, end of stable): sqrt(3000 / 12000) = 0.5
    assert abs(lr_multiplier(11999, 16000, ref_steps=4000, schedule="wsd", lr_shape="rsqrt") - 0.5) < 1e-6
    # Prefix invariance: 4k and 16k runs with ref_steps=4000 match identically through step 3000
    for step in (0, 39, 79, 500, 2999):
        assert (
            lr_multiplier(step, 4000, ref_steps=4000, lr_shape="rsqrt")
            == lr_multiplier(step, 16000, ref_steps=4000, lr_shape="rsqrt")
        )
    # Midpoint of cooldown on 16k run: s=14000 -> sqrt(3000/14000) * (1 - sqrt(0.5))
    expected_mid = (3000 / 14000) ** 0.5 * (1.0 - 0.5 ** 0.5)
    assert abs(lr_multiplier(13999, 16000, ref_steps=4000, lr_shape="rsqrt") - expected_mid) < 1e-6
    assert abs(lr_multiplier(15999, 16000, ref_steps=4000, lr_shape="rsqrt") - 0.0) < 1e-6

    # Cosine option respects min_ratio
    assert abs(lr_multiplier(99, 100, warmup=10, schedule="cosine", min_ratio=0.1) - 0.1) < 1e-6


def test_nadam_weight_decay_shrinks_zero_grad_param():
    p = nn.Parameter(torch.ones(8))
    opt = NAdam([p], lr=0.1, weight_decay=0.5)
    p.grad = torch.zeros_like(p)
    opt.step()
    assert torch.allclose(p.detach(), torch.full((8,), 0.95), atol=1e-6)
