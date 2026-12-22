import pytest
import torch

from tga_retrofit.adapter import AttnSpec, causal_mask
from tga_retrofit.distill import tga_work_pr
from tga_retrofit.ica import fit_ica_subspace
from tga_retrofit.tga import Q_GAIN_MIN, TGALayer, absorb_ica_weights


def _tiny_spec() -> AttnSpec:
    return AttnSpec(
        layer=3,
        d_model=32,
        q_heads=4,
        kv_heads=2,
        head_dim=16,
        scaling=16 ** -0.5,
        rotary_dim=4,
        sliding_window=None,
        gated=True,
        gate_in_q=True,
        fused_qkv=False,
        k_eq_v=False,
        has_q_norm=True,
        has_k_norm=True,
        q_norm_full_proj=False,
        k_norm_full_proj=False,
        q_norm_eps=1e-6,
        k_norm_eps=1e-6,
        has_q_bias=False,
        has_k_bias=False,
        kind="full_attention",
    )


def test_absorb_ica_preserves_dot_products():
    torch.manual_seed(0)
    sp = _tiny_spec()
    Wq0 = torch.randn(sp.q_heads * sp.head_dim, sp.d_model)
    Wk0 = torch.randn(sp.kv_heads * sp.head_dim, sp.d_model)
    q_gain = 1.0 + 0.2 * torch.randn(sp.q_heads, sp.head_dim)
    k_gain = 1.0 + 0.2 * torch.randn(sp.kv_heads, sp.head_dim)
    teacher_w = {"Wq": Wq0, "Wk": Wk0, "bq": None, "bk": None, "q_gain": q_gain, "k_gain": k_gain}

    X_cal = torch.randn(256, sp.d_model)
    K_cal = (X_cal @ Wk0.T).view(256, sp.kv_heads, sp.head_dim) * k_gain
    bases = [fit_ica_subspace(K_cal[:, g], seed=g) for g in range(sp.kv_heads)]

    Wq_init, Wk_init, _ = absorb_ica_weights(sp, teacher_w, bases)

    X = torch.randn(2, 12, sp.d_model)
    q0 = (X @ Wq0.T).view(2, 12, sp.q_heads, sp.head_dim) * q_gain
    k0 = (X @ Wk0.T).view(2, 12, sp.kv_heads, sp.head_dim) * k_gain
    q1 = (X @ Wq_init.T).view(2, 12, sp.q_heads, sp.head_dim)
    k1 = (X @ Wk_init.T).view(2, 12, sp.kv_heads, sp.head_dim)

    k0_rep = k0.repeat_interleave(sp.gqa_groups, dim=2)
    k1_rep = k1.repeat_interleave(sp.gqa_groups, dim=2)
    dot0 = torch.einsum("bthd,bshd->bhts", q0, k0_rep)
    dot1 = torch.einsum("bthd,bshd->bhts", q1, k1_rep)
    rel_err = (dot0 - dot1).abs().max() / dot0.abs().max()
    assert rel_err.item() < 1e-4, f"Absorbed ICA dot-product mismatch {rel_err.item()}"


def test_pin_blocks_constant_offset_escape():
    torch.manual_seed(1)
    sp = _tiny_spec()
    layer = TGALayer(sp)
    layer.train()
    k_raw = torch.randn(4, 24, sp.kv_heads, sp.head_dim)
    offset = torch.randn(1, 1, sp.kv_heads, sp.head_dim) * 100.0
    z0 = layer._pin(k_raw)
    z1 = layer._pin(k_raw + offset)
    assert (z0 - z1).abs().max().item() < 1e-4
    assert z0.mean(dim=(0, 1)).abs().max().item() < 1e-5
    assert (z0.std(dim=(0, 1), unbiased=False) - 1.0).abs().max().item() < 1e-3


def test_tga_freeze_and_roundtrip():
    torch.manual_seed(3)
    sp = _tiny_spec()
    layer = TGALayer(sp)
    with torch.no_grad():
        layer.q_proj.normal_(0, 0.2)
        layer.k_proj.normal_(0, 0.2)
        layer.q_gain.uniform_(0.5, 2.5)
        layer.pin_mean.normal_(0, 0.5)
        layer.pin_var.uniform_(0.2, 3.0)
    layer.eval()
    frozen = layer.freeze()

    x = torch.randn(2, 20, sp.d_model)
    mask = causal_mask(20, x.device)
    lp0, q0, k0, z0 = layer.attn_logp(x, mask, return_all=True)
    lp1, q1, k1, z1 = frozen.attn_logp(x, mask, return_all=True)
    assert (q0 - q1).abs().max().item() < 1e-6
    assert (k0 - k1).abs().max().item() < 1e-5
    assert (z0 - z1).abs().max().item() < 1e-5
    assert (lp0 - lp1).abs().max().item() < 1e-5

    wpr = tga_work_pr(lp1, q1, k1, sp.scaling, skip=4)
    assert 1.0 <= wpr <= sp.head_dim

    restored = TGALayer.from_checkpoint_state(sp, layer.export_state(), frozen=True).eval()
    lp2, q2, k2, _ = restored.attn_logp(x, mask, return_all=True)
    assert (q1 - q2).abs().max().item() < 1e-6
    assert (k1 - k2).abs().max().item() < 1e-6
    assert (lp1 - lp2).abs().max().item() < 1e-6


def test_clamp_positive_q_gain():
    sp = _tiny_spec()
    layer = TGALayer(sp)
    with torch.no_grad():
        layer.q_gain.copy_(torch.linspace(-3.0, 3.0, layer.q_gain.numel()).view_as(layer.q_gain))
    layer.clamp_positive_q_gain()
    assert (layer.q_gain > 0).all()
    assert abs(layer.q_gain.min().item() - Q_GAIN_MIN) < 1e-8
    assert abs(layer.q_gain.max().item() - 3.0) < 1e-6


def _split_layer(act: str, *, tied: bool, seed: int, thresh: bool = False, decoder: bool = False) -> TGALayer:
    torch.manual_seed(seed)
    sp = _tiny_spec()
    layer = TGALayer(sp, split=True, act=act, thresh=thresh, decoder=decoder)
    with torch.no_grad():
        layer.q_proj.normal_(0, 0.2)
        layer.k_proj.normal_(0, 0.2)
        layer.q_gain.uniform_(0.5, 2.5)
        layer.pin_mean.normal_(0, 0.5)
        layer.pin_var.uniform_(0.2, 3.0)
        if tied:
            layer.q_proj_neg.copy_(-layer.q_proj)
            layer.k_proj_neg.copy_(-layer.k_proj)
            layer.pin_mean_neg.copy_(-layer.pin_mean)
            layer.pin_var_neg.copy_(layer.pin_var)
        else:
            layer.q_proj_neg.normal_(0, 0.2)
            layer.k_proj_neg.normal_(0, 0.2)
            layer.pin_mean_neg.normal_(0, 0.5)
            layer.pin_var_neg.uniform_(0.2, 3.0)
            for t in layer.thresholds():
                t.uniform_(-0.5, 1.0)
    return layer.eval()


def test_split_tied_poles_are_linear():
    """Tied poles reproduce the linear coordinates: act(u) − act(−u) = u for SiLU and ReLU."""
    from tga_retrofit.tga import rms_normalize

    for act in ("silu", "relu"):
        layer = _split_layer(act, tied=True, seed=5)
        sp = layer.spec
        x = torch.randn(2, 20, sp.d_model)
        q, k = layer.qk(x)
        q_raw = (x @ layer.q_proj.T).view(2, 20, sp.q_heads, sp.head_dim)
        z = ((x @ layer.k_proj.T).view(2, 20, sp.kv_heads, sp.head_dim) - layer.pin_mean) * torch.rsqrt(
            layer.pin_var + layer.pin_eps
        )
        q_lin = (rms_normalize(q_raw, layer.norm_eps) * layer.q_gain).transpose(1, 2)
        k_lin = rms_normalize(z, layer.norm_eps).transpose(1, 2)
        assert (q - q_lin).abs().max().item() < 1e-5, act
        assert (k - k_lin).abs().max().item() < 1e-5, act


@pytest.mark.parametrize("thresh", [False, True])
def test_split_freeze_and_roundtrip(thresh):
    layer = _split_layer("relu", tied=False, seed=6, thresh=thresh)
    sp = layer.spec
    frozen = layer.freeze()
    x = torch.randn(2, 20, sp.d_model)
    mask = causal_mask(20, x.device)
    lp0 = layer.attn_logp(x, mask)
    lp1 = frozen.attn_logp(x, mask)
    assert (lp0 - lp1).abs().max().item() < 1e-5
    restored = TGALayer.from_checkpoint_state(sp, layer.export_state(), frozen=True).eval()
    assert restored.split and restored.act == "relu" and restored.thresh == thresh
    assert (lp1 - restored.attn_logp(x, mask)).abs().max().item() < 1e-6
    unfrozen = TGALayer.from_checkpoint_state(sp, layer.export_state(), frozen=False).eval()
    assert (lp0 - unfrozen.attn_logp(x, mask)).abs().max().item() < 1e-6


def test_split_train_prep_matches_layer():
    """The compiled training prep's functional form matches the layer's own training forward."""
    from tga_retrofit.distill import _student_qk_split_train_fn

    for act in ("silu", "relu"):
        layer = _split_layer(act, tied=False, seed=7).train()
        sp = layer.spec
        x = torch.randn(3, 16, sp.d_model)
        bufs = [b.clone() for b in (layer.pin_mean, layer.pin_var, layer.pin_mean_neg, layer.pin_var_neg)]
        q0, k0 = layer.qk(x)
        q1, k1 = _student_qk_split_train_fn(
            x,
            layer.q_proj,
            layer.q_proj_neg,
            layer.k_proj,
            layer.k_proj_neg,
            layer.q_bias,
            layer.q_bias_neg,
            layer.q_gain,
            *bufs,
            sp.q_heads,
            sp.kv_heads,
            sp.head_dim,
            layer.pin_eps,
            layer.norm_eps,
            act == "relu",
        )
        assert (q0 - q1).abs().max().item() < 1e-5, act
        assert (k0 - k1).abs().max().item() < 1e-5, act
        for a, b in zip(bufs, (layer.pin_mean, layer.pin_var, layer.pin_mean_neg, layer.pin_var_neg)):
            assert (a - b).abs().max().item() < 1e-6, act


def test_zero_thresholds_change_nothing():
    """Thresholds start at zero, where the thresholded split is the split itself (so still linear when tied)."""
    plain = _split_layer("relu", tied=True, seed=8)
    th = _split_layer("relu", tied=True, seed=8, thresh=True)
    x = torch.randn(2, 18, plain.spec.d_model)
    mask = causal_mask(18, x.device)
    assert (plain.attn_logp(x, mask) - th.attn_logp(x, mask)).abs().max().item() == 0.0


def test_pole_rate_moves_thresholds():
    """The soft rate sits near each pole's hard rate, and lowering it raises every threshold."""
    from tga_retrofit.tga import pole_rates, rate_penalty

    layer = _split_layer("relu", tied=False, seed=9, thresh=True).train()
    x = torch.randn(4, 64, layer.spec.d_model)
    p = layer.poles(x)
    soft = rate_penalty(pole_rates(p, skip=1))
    hard = torch.stack([(u[:, 1:] > 0).float().mean() for u in p.values()]).mean()
    assert abs(soft.item() - hard.item()) < 0.05
    soft.backward()
    for t in layer.thresholds():
        assert (t.grad < 0).all()


def test_decoder_starts_at_the_split():
    """The learned decoder starts at ``[I | −I]``, where it is the fixed split exactly."""
    fixed = _split_layer("relu", tied=False, seed=10, thresh=True)
    learned = _split_layer("relu", tied=False, seed=10, thresh=True, decoder=True)
    x = torch.randn(2, 18, fixed.spec.d_model)
    mask = causal_mask(18, x.device)
    assert (fixed.attn_logp(x, mask) - learned.attn_logp(x, mask)).abs().max().item() < 1e-6
    sp = fixed.spec
    assert all(d.shape == (sp.head_dim, 2 * sp.head_dim) for d in learned.matrices()[4:])
    assert len(learned.matrices()) == 4 + sp.q_heads + sp.kv_heads


def test_decoder_freeze_and_roundtrip():
    layer = _split_layer("relu", tied=False, seed=11, thresh=True, decoder=True)
    with torch.no_grad():
        for d in list(layer.q_dec) + list(layer.k_dec):
            d.add_(0.3 * torch.randn_like(d))
    sp = layer.spec
    x = torch.randn(2, 20, sp.d_model)
    mask = causal_mask(20, x.device)
    lp0 = layer.attn_logp(x, mask)
    lp1 = layer.freeze().attn_logp(x, mask)
    assert (lp0 - lp1).abs().max().item() < 1e-5
    restored = TGALayer.from_checkpoint_state(sp, layer.export_state(), frozen=True).eval()
    assert restored.decoder
    assert (lp1 - restored.attn_logp(x, mask)).abs().max().item() < 1e-6


def test_hinge_spares_rare_poles():
    """Under a hinge only poles firing over the target feel the penalty; the rest get no gradient."""
    from tga_retrofit.tga import pole_rates, rate_penalty

    layer = _split_layer("relu", tied=False, seed=12, thresh=True).train()
    x = torch.randn(4, 64, layer.spec.d_model)
    rates = pole_rates(layer.poles(x), skip=1)
    target = float(rates.median())
    rate_penalty(rates, target).backward()
    grads = torch.cat([t.grad.flatten() for t in (layer.q_thresh, layer.k_thresh, layer.q_thresh_neg, layer.k_thresh_neg)])
    over = rates.detach() > target
    assert (grads[~over] == 0).all()
    assert (grads[over] < 0).all()
