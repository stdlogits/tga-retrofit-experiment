import torch

from dga_retrofit.adapter import AttnSpec, causal_mask
from dga_retrofit.dga import DGALayer, absorb_ica_weights
from dga_retrofit.distill import dga_work_pr
from dga_retrofit.ica import fit_ica_subspace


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
    layer = DGALayer(sp)
    layer.train()
    k_raw = torch.randn(4, 24, sp.kv_heads, sp.head_dim)
    # Large constant channel offset mimicking residual-sink escape
    offset = torch.randn(1, 1, sp.kv_heads, sp.head_dim) * 100.0
    z0 = layer._pin(k_raw)
    z1 = layer._pin(k_raw + offset)
    assert (z0 - z1).abs().max().item() < 1e-4
    # Batch mean is 0 and std is ~1, preventing threshold escape
    assert z0.mean(dim=(0, 1)).abs().max().item() < 1e-5
    assert (z0.std(dim=(0, 1), unbiased=False) - 1.0).abs().max().item() < 1e-3


def test_freeze_matches_eval_exactly():
    torch.manual_seed(2)
    sp = _tiny_spec()
    layer = DGALayer(sp)
    with torch.no_grad():
        layer.q_proj.normal_(0, 0.1)
        layer.k_proj.normal_(0, 0.1)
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
    assert (z0 - z1).abs().max().item() < 1e-5
    assert (k0 - k1).abs().max().item() < 1e-5
    assert (lp0 - lp1).abs().max().item() < 1e-5

    wpr = dga_work_pr(lp1, q1, k1, sp.scaling, skip=4)
    assert 1.0 <= wpr <= sp.head_dim


def test_tga_pin_and_freeze_equivalence():
    torch.manual_seed(3)
    sp = _tiny_spec()
    layer = DGALayer(sp, threshold=0.0, q_gate=True)
    layer.train()
    q_raw = torch.randn(4, 24, sp.q_heads, sp.head_dim)
    offset = torch.randn(1, 1, sp.q_heads, sp.head_dim) * 100.0
    zq0 = layer._pin(q_raw, layer.q_pin_mean, layer.q_pin_var)
    zq1 = layer._pin(q_raw + offset, layer.q_pin_mean, layer.q_pin_var)
    assert (zq0 - zq1).abs().max().item() < 1e-4

    with torch.no_grad():
        layer.q_proj.normal_(0, 0.1)
        layer.k_proj.normal_(0, 0.1)
        layer.q_gain.uniform_(0.5, 2.5)
        layer.pin_mean.normal_(0, 0.5)
        layer.pin_var.uniform_(0.2, 3.0)
        layer.q_pin_mean.normal_(0, 0.5)
        layer.q_pin_var.uniform_(0.2, 3.0)
    layer.eval()
    frozen = layer.freeze()

    x = torch.randn(2, 20, sp.d_model)
    mask = causal_mask(20, x.device)
    lp0, q0, k0, z0 = layer.attn_logp(x, mask, return_all=True)
    lp1, q1, k1, z1 = frozen.attn_logp(x, mask, return_all=True)
    assert (q0 - q1).abs().max().item() < 1e-5
    assert (k0 - k1).abs().max().item() < 1e-5
    assert (z0 - z1).abs().max().item() < 1e-5
    assert (lp0 - lp1).abs().max().item() < 1e-5

    # Round-trip through export_state / from_checkpoint_state
    restored = DGALayer.from_checkpoint_state(sp, layer.export_state(), frozen=True)
    restored.eval()
    lp2, q2, k2, _ = restored.attn_logp(x, mask, return_all=True)
    assert (q1 - q2).abs().max().item() < 1e-6
    assert (k1 - k2).abs().max().item() < 1e-6
    assert (lp1 - lp2).abs().max().item() < 1e-6


def test_clamp_positive_q_gain():
    sp = _tiny_spec()
    layer = DGALayer(sp, threshold=0.0, q_gate=True)
    with torch.no_grad():
        layer.q_gain.copy_(torch.linspace(-3.0, 3.0, layer.q_gain.numel()).view_as(layer.q_gain))
    layer.clamp_positive_q_gain()
    assert (layer.q_gain > 0).all()
    assert abs(layer.q_gain.min().item() - 1e-4) < 1e-8
    assert abs(layer.q_gain.max().item() - 3.0) < 1e-6


def test_tga_unpinned_q_freeze_and_roundtrip():
    torch.manual_seed(4)
    sp = _tiny_spec()
    layer = DGALayer(sp, threshold=0.0, q_gate=True, pin_q=False)
    assert layer.q_pin_mean is None and layer.q_pin_var is None
    with torch.no_grad():
        layer.q_proj.normal_(0, 0.2)
        layer.k_proj.normal_(0, 0.2)
        layer.q_gain.uniform_(0.5, 2.5)
        layer.pin_mean.normal_(0, 0.5)
        layer.pin_var.uniform_(0.2, 3.0)
    layer.eval()
    frozen = layer.freeze()
    assert frozen.q_bias_frozen is None

    x = torch.randn(2, 20, sp.d_model)
    mask = causal_mask(20, x.device)
    lp0, q0, k0, _ = layer.attn_logp(x, mask, return_all=True)
    lp1, q1, k1, _ = frozen.attn_logp(x, mask, return_all=True)
    assert (q0 - q1).abs().max().item() < 1e-6
    assert (k0 - k1).abs().max().item() < 1e-5
    assert (lp0 - lp1).abs().max().item() < 1e-5

    restored = DGALayer.from_checkpoint_state(sp, layer.export_state(), frozen=True).eval()
    lp2, q2, k2, _ = restored.attn_logp(x, mask, return_all=True)
    assert (q1 - q2).abs().max().item() < 1e-6
    assert (k1 - k2).abs().max().item() < 1e-6
    assert (lp1 - lp2).abs().max().item() < 1e-6
