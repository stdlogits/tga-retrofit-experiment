import torch
from sprout.optim import NAdam, NorMuonH, WSDSchedule, apply_schedule
from torch import nn


def test_normuonh_hyperball_preserves_radius_and_syncs_bf16():
    torch.manual_seed(0)
    w1 = nn.Parameter(torch.randn(64, 32, dtype=torch.float32) * 0.1)
    w2 = nn.Parameter(torch.randn(64, 32, dtype=torch.float32) * 0.2)
    r1, r2 = w1.norm().item(), w2.norm().item()

    opt = NorMuonH([{"params": [w1, w2], "lr": 1e-2, "stable_lr": 1e-2, "rate_name": "normuonh"}], lr=1e-2)
    opt.materialize()
    w1.data = w1.data.to(torch.bfloat16)
    w2.data = w2.data.to(torch.bfloat16)

    for _ in range(15):
        w1.grad = torch.randn_like(w1)
        w2.grad = torch.randn_like(w2)
        opt.step()

    m1 = opt.state[w1]["master"]
    m2 = opt.state[w2]["master"]
    assert abs(m1.norm().item() - r1) < 1e-5
    assert abs(m2.norm().item() - r2) < 1e-5
    assert (w1.data.float() - m1.to(torch.bfloat16).float()).abs().max().item() == 0.0
    assert (w2.data.float() - m2.to(torch.bfloat16).float()).abs().max().item() == 0.0


def test_normuonh_zero_lr_exact_identity():
    torch.manual_seed(1)
    w = nn.Parameter(torch.randn(16, 32, dtype=torch.float32))
    orig = w.detach().clone()
    opt = NorMuonH([{"params": [w], "lr": 0.0}], lr=0.0)
    opt.materialize()
    w.grad = torch.randn_like(w)
    opt.step()
    assert torch.equal(w.detach(), orig)


def test_nadam_converges_on_quadratic_and_clamps():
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

    # Verify fused positivity projection
    q = nn.Parameter(torch.linspace(-2.0, 2.0, 16))
    opt_pos = NAdam([{"params": [q], "lr": 1e-2, "min_val": 1e-4}], lr=1e-2)
    q.grad = torch.ones_like(q) * 10.0
    opt_pos.step()
    assert (q.detach() >= 1e-4 - 1e-8).all()


def test_wsd_rsqrt_schedule():
    # Default ref_steps == total_steps: 2% warmup, flat through 75%, 25% cooldown
    s_default = WSDSchedule(1000, ref_steps=1000)
    assert (s_default.warmup_steps, s_default.flat_step, s_default.stable_end, s_default.cooldown_steps) == (
        20,
        750,
        750,
        250,
    )
    # Fixed reference length anchors warmup (2%) and flat end (75%) across extended runs
    s_ext = WSDSchedule(16000, ref_steps=4000)
    assert (s_ext.warmup_steps, s_ext.flat_step, s_ext.stable_end, s_ext.cooldown_steps) == (80, 3000, 12000, 4000)

    # Warmup rises linearly to 1.0, flat holds 1.0 through 75% of ref_steps (1-indexed steps)
    assert abs(s_ext.multiplier(1) - 1 / 80) < 1e-6
    assert abs(s_ext.multiplier(80) - 1.0) < 1e-6
    assert abs(s_ext.multiplier(3000) - 1.0) < 1e-6

    # Past 75% of ref_steps (step 3001): 1/sqrt(t) decay hits sqrt(3000 / 12000) = 0.5 at cooldown start
    assert abs(s_ext.multiplier(12000) - 0.5) < 1e-6

    # Prefix invariance: 4k and 16k runs with ref_steps=4000 match identically through step 3000
    s_short = WSDSchedule(4000, ref_steps=4000)
    for step in (1, 40, 80, 501, 3000):
        assert s_short.multiplier(step) == s_ext.multiplier(step)

    # Cooldown multiplies 1/sqrt(t) by (1 - sqrt(u)) down to 0
    expected_mid = (3000 / 14000) ** 0.5 * (1.0 - 0.5**0.5)
    assert abs(s_ext.multiplier(14000) - expected_mid) < 1e-6
    assert abs(s_ext.multiplier(16000) - 0.0) < 1e-6

    # Verify apply_schedule sets optimizer group lrs cleanly
    p = nn.Parameter(torch.randn(8, 8))
    opt = NorMuonH([{"params": [p], "lr": 0.03, "stable_lr": 0.03, "rate_name": "normuonh"}], lr=0.03)
    rates = apply_schedule([opt], s_ext, 12000)
    assert abs(rates["normuonh"] - 0.015) < 1e-7
    assert abs(opt.param_groups[0]["lr"] - 0.015) < 1e-7
