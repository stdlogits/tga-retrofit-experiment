import math

import torch

from tga_retrofit.adapter import AttnSpec, TeacherAttention, causal_mask
from tga_retrofit.distill import _layer_step_gated_mse, tga_work_pr
from tga_retrofit.ica import fit_ica_subspace
from tga_retrofit.optim import build_optimizers
from tga_retrofit.tga import Q_GAIN_MIN, TGALayer, absorb_qk_ica_weights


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


def test_absorb_qk_ica_preserves_dot_products():
    torch.manual_seed(0)
    sp = _tiny_spec()
    Wq0 = torch.randn(sp.q_heads * sp.head_dim, sp.d_model)
    Wk0 = torch.randn(sp.kv_heads * sp.head_dim, sp.d_model)
    q_gain = 1.0 + 0.2 * torch.randn(sp.q_heads, sp.head_dim)
    k_gain = 1.0 + 0.2 * torch.randn(sp.kv_heads, sp.head_dim)
    teacher_w = {"Wq": Wq0, "Wk": Wk0, "bq": None, "bk": None, "q_gain": q_gain, "k_gain": k_gain}

    X_cal = torch.randn(256, sp.d_model) + 0.5
    Q_cal = (X_cal @ Wq0.T).view(256, sp.q_heads, sp.head_dim) * q_gain
    K_cal = (X_cal @ Wk0.T).view(256, sp.kv_heads, sp.head_dim) * k_gain
    q_bases = [fit_ica_subspace(Q_cal[:, h], seed=h) for h in range(sp.q_heads)]
    k_bases = [fit_ica_subspace(K_cal[:, g], seed=10 + g) for g in range(sp.kv_heads)]

    Wq_init, Wk_init, _, B_init, sink_init = absorb_qk_ica_weights(sp, teacher_w, q_bases, k_bases)
    for h in range(sp.q_heads):
        assert abs(B_init[h].norm().item() - math.sqrt(sp.head_dim)) < 1e-4

    X = torch.randn(2, 12, sp.d_model) + 0.5
    q0 = (X @ Wq0.T).view(2, 12, sp.q_heads, sp.head_dim) * q_gain
    k0 = (X @ Wk0.T).view(2, 12, sp.kv_heads, sp.head_dim) * k_gain
    mu_k = torch.stack([b["mu"].float() for b in k_bases], dim=0)
    mu_q = torch.stack([b["mu"].float() for b in q_bases], dim=0)

    k0_c = (k0 - mu_k).repeat_interleave(sp.gqa_groups, dim=2)
    dot0 = torch.einsum("bthd,bshd->bhts", q0, k0_c)

    q_proj_raw = (X @ Wq_init.T).view(2, 12, sp.q_heads, sp.head_dim)
    k_proj_raw = (X @ Wk_init.T).view(2, 12, sp.kv_heads, sp.head_dim)
    z_q = q_proj_raw - torch.stack(
        [
            ((q_bases[h]["s"].float() / q_bases[h]["tau"].float()) * (mu_q[h] @ q_bases[h]["W"].float().T))
            for h in range(sp.q_heads)
        ],
        dim=0,
    )
    z_k = k_proj_raw - torch.stack(
        [
            ((k_bases[g]["s"].float() / k_bases[g]["tau"].float()) * (mu_k[g] @ k_bases[g]["W"].float().T))
            for g in range(sp.kv_heads)
        ],
        dim=0,
    )
    q_routed = torch.einsum("bthd,hde->bthe", z_q, B_init) + sink_init
    dot1 = torch.einsum("bthd,bshd->bhts", q_routed, z_k.repeat_interleave(sp.gqa_groups, dim=2))
    for h in range(sp.q_heads):
        ratio = (dot0[:, h] * dot1[:, h]).sum() / dot1[:, h].square().sum()
        rel_err = (dot0[:, h] - ratio * dot1[:, h]).abs().max() / dot0[:, h].abs().max()
        assert rel_err.item() < 1e-4, f"head {h} Q+K ICA dot mismatch {rel_err.item()}"


def test_pin_blocks_constant_offset_escape():
    torch.manual_seed(1)
    sp = _tiny_spec()
    layer = TGALayer(sp)
    layer.train()
    k_raw = torch.randn(4, 24, sp.kv_heads, sp.head_dim)
    k_offset = torch.randn(1, 1, sp.kv_heads, sp.head_dim) * 100.0
    zk0 = layer._pin(k_raw)
    zk1 = layer._pin(k_raw + k_offset)
    assert (zk0 - zk1).abs().max().item() < 1e-4
    assert zk0.mean(dim=(0, 1)).abs().max().item() < 1e-5
    assert (zk0.std(dim=(0, 1), unbiased=False) - 1.0).abs().max().item() < 1e-3

    q_raw = torch.randn(4, 24, sp.q_heads, sp.head_dim)
    q_offset = torch.randn(1, 1, sp.q_heads, sp.head_dim) * 100.0
    zq0 = layer._pin_q(q_raw)
    zq1 = layer._pin_q(q_raw + q_offset)
    assert (zq0 - zq1).abs().max().item() < 1e-4
    assert zq0.mean(dim=(0, 1)).abs().max().item() < 1e-5
    assert (zq0.std(dim=(0, 1), unbiased=False) - 1.0).abs().max().item() < 1e-3


def test_btga_freeze_roundtrip_and_hyperball():
    torch.manual_seed(3)
    sp = _tiny_spec()
    layer = TGALayer(sp)
    with torch.no_grad():
        layer.q_proj.normal_(0, 0.2)
        layer.k_proj.normal_(0, 0.2)
        layer.q_gain.uniform_(0.5, 2.5)
        layer.q_sink.normal_(0, 0.3)
        layer.pin_mean.normal_(0, 0.5)
        layer.pin_var.uniform_(0.2, 3.0)
        layer.q_pin_mean.normal_(0, 0.5)
        layer.q_pin_var.uniform_(0.2, 3.0)
        for bh in layer.q_bilinear:
            m = torch.eye(sp.head_dim) + 0.1 * torch.randn(sp.head_dim, sp.head_dim)
            bh.copy_(m * (math.sqrt(sp.head_dim) / m.norm()))

    # Verify Hyperball preservation on B_h and q_gain >= Q_GAIN_MIN clamp during optimizer step
    with torch.no_grad():
        layer.q_gain[0, 0] = -1.0
    opts = build_optimizers({3: layer}, lr=0.05)
    x = torch.randn(2, 20, sp.d_model)
    mask = causal_mask(20, x.device)
    layer.train()
    lp = layer.attn_logp(x, mask)
    lp.pow(2).mean().backward()
    for opt in opts:
        opt.step()
    assert (layer.q_gain >= Q_GAIN_MIN).all()
    for bh in layer.q_bilinear:
        assert abs(bh.detach().norm().item() - math.sqrt(sp.head_dim)) < 1e-4

    # Verify freeze + checkpoint roundtrip exactness
    layer.eval()
    frozen = layer.freeze()
    lp0, q0, k0, z0 = layer.attn_logp(x, mask, return_all=True)
    lp1, q1, k1, z1 = frozen.attn_logp(x, mask, return_all=True)
    assert (q0 - q1).abs().max().item() < 1e-5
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


def test_gated_output_mse_step_converges_and_preserves_contracts():
    torch.manual_seed(7)
    sp = _tiny_spec()
    D, H, KV, HD = sp.d_model, sp.q_heads, sp.kv_heads, sp.head_dim
    qk_w = {
        "Wq": torch.randn(H * HD, D) * 0.2,
        "Wk": torch.randn(KV * HD, D) * 0.2,
        "bq": None,
        "bk": None,
        "q_gain": torch.ones(H, HD),
        "k_gain": torch.ones(KV, HD),
    }
    vo_w = {
        "Wv": torch.randn(KV * HD, D) * 0.2,
        "bv": None,
        "v_gain": None,
        "v_norm_eps": 1e-6,
        "v_norm_full_proj": False,
        "W_gate": torch.randn(H * HD, D) * 0.2,
        "b_gate": None,
        "Wo": torch.randn(D, H * HD) * 0.2,
        "bo": None,
    }
    ta = TeacherAttention(sp, qk_w, vo_weights=vo_w, compute_dtype=torch.float32)
    st = TGALayer(sp)
    with torch.no_grad():
        st.q_proj.normal_(0, 0.2)
        st.k_proj.normal_(0, 0.2)
        st.q_gain.fill_(1.5)
        for bh in st.q_bilinear:
            m = torch.eye(HD) + 0.05 * torch.randn(HD, HD)
            bh.copy_(m * (math.sqrt(HD) / m.norm()))

    opts = build_optimizers({sp.layer: st}, lr=0.05)
    x = torch.randn(4, 24, D)
    mask = causal_mask(24, x.device)
    st.train()

    losses = []
    for _ in range(15):
        for opt in opts:
            opt.zero_grad(set_to_none=True)
        loss = _layer_step_gated_mse(ta, st, x, None, None, mask, skip=4, use_compile=False)
        loss.backward()
        for opt in opts:
            opt.step()
        losses.append(loss.item())

    assert losses[-1] < losses[0], f"Expected gated-output MSE to decrease: {losses[0]:.4f} -> {losses[-1]:.4f}"
    assert (st.q_gain >= Q_GAIN_MIN).all()
    for bh in st.q_bilinear:
        assert abs(bh.detach().norm().item() - math.sqrt(HD)) < 1e-4
