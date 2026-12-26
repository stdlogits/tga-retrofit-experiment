import torch
import torch.nn.functional as F

from tga_retrofit.adapter import AttnSpec, TeacherAttention, apply_rope, causal_mask


def test_teacher_attention_per_head_and_full_proj_norms():
    torch.manual_seed(0)
    B, T, D, H, KV, HD = 2, 16, 32, 4, 2, 8
    x = torch.randn(B, T, D)
    mask = causal_mask(T, x.device)
    cos = torch.cos(torch.linspace(0, 1, T * 4)).view(1, T, 4)
    sin = torch.sin(torch.linspace(0, 1, T * 4)).view(1, T, 4)

    for full_proj in (False, True):
        sp = AttnSpec(
            layer=0, d_model=D, q_heads=H, kv_heads=KV, head_dim=HD, scaling=HD ** -0.5,
            rotary_dim=4, sliding_window=None, gated=False, gate_in_q=False, fused_qkv=False,
            k_eq_v=False, has_q_norm=True, has_k_norm=True,
            q_norm_full_proj=full_proj, k_norm_full_proj=full_proj,
            q_norm_eps=1e-6, k_norm_eps=1e-6, has_q_bias=False, has_k_bias=False, kind="full_attention",
        )
        w = {
            "Wq": torch.randn(H * HD, D),
            "Wk": torch.randn(KV * HD, D),
            "bq": None,
            "bk": None,
            "q_gain": 1.0 + 0.1 * torch.randn(H, HD),
            "k_gain": 1.0 + 0.1 * torch.randn(KV, HD),
        }
        ta = TeacherAttention(sp, w, compute_dtype=torch.float32)
        lp, qh, _kh = ta.attn_logp(x, cos, sin, mask)
        assert lp.shape == (B, H, T, T)
        assert torch.allclose(lp.exp().sum(dim=-1), torch.ones(B, H, T), atol=1e-5)

        # Verify manual reference matches TeacherAttention
        q_raw = F.linear(x, w["Wq"]).view(B, T, H, HD)
        if full_proj:
            qf = q_raw.flatten(-2)
            q_ref = (qf * torch.rsqrt(qf.pow(2).mean(-1, keepdim=True) + 1e-6)).view(B, T, H, HD) * w["q_gain"]
        else:
            q_ref = q_raw * torch.rsqrt(q_raw.pow(2).mean(-1, keepdim=True) + 1e-6) * w["q_gain"]
        assert (qh - q_ref).abs().max().item() < 1e-5


def test_apply_rope_partial_and_nope():
    x = torch.randn(2, 4, 10, 16)
    assert torch.equal(apply_rope(x, None, None), x)
    cos = torch.ones(1, 10, 8)
    sin = torch.zeros(1, 10, 8)
    assert torch.allclose(apply_rope(x, cos, sin), x)


def test_teacher_attention_gated_and_ungated_output():
    torch.manual_seed(2)
    B, T, D, H, KV, HD = 2, 16, 32, 4, 2, 8
    x = torch.randn(B, T, D)
    mask = causal_mask(T, x.device)
    cos = torch.cos(torch.linspace(0, 1, T * 4)).view(1, T, 4)
    sin = torch.sin(torch.linspace(0, 1, T * 4)).view(1, T, 4)

    for gated in (True, False):
        sp = AttnSpec(
            layer=0, d_model=D, q_heads=H, kv_heads=KV, head_dim=HD, scaling=HD ** -0.5,
            rotary_dim=4, sliding_window=None, gated=gated, gate_in_q=False, fused_qkv=False,
            k_eq_v=False, has_q_norm=True, has_k_norm=True,
            q_norm_full_proj=False, k_norm_full_proj=False,
            q_norm_eps=1e-6, k_norm_eps=1e-6, has_q_bias=False, has_k_bias=False, kind="full_attention",
        )
        qk_w = {
            "Wq": torch.randn(H * HD, D),
            "Wk": torch.randn(KV * HD, D),
            "bq": None,
            "bk": None,
            "q_gain": 1.0 + 0.1 * torch.randn(H, HD),
            "k_gain": 1.0 + 0.1 * torch.randn(KV, HD),
        }
        vo_w = {
            "Wv": torch.randn(KV * HD, D),
            "bv": None,
            "v_gain": 1.0 + 0.1 * torch.randn(KV, HD),
            "v_norm_eps": 1e-6,
            "v_norm_full_proj": False,
            "W_gate": torch.randn(H * HD, D) if gated else None,
            "b_gate": torch.randn(H * HD) if gated else None,
            "Wo": torch.randn(D, H * HD),
            "bo": None,
        }
        ta = TeacherAttention(sp, qk_w, vo_weights=vo_w, compute_dtype=torch.float32)
        y_t, v, gate = ta.gated_output(x, cos, sin, mask)
        assert y_t.shape == (B, T, D)
        assert v.shape == (B, KV, T, HD)
        assert (gate is not None) == gated

        # Exact manual reference using explicit attention probabilities
        lp_t, _, _ = ta.attn_logp(x, cos, sin, mask)
        v_h = v.repeat_interleave(sp.gqa_groups, dim=1)
        av = torch.matmul(lp_t.exp(), v_h).transpose(1, 2).reshape(B, T, H * HD)
        if gated:
            av = av * gate
        y_ref = F.linear(av, vo_w["Wo"])
        assert (y_t - y_ref).abs().max().item() < 1e-5
