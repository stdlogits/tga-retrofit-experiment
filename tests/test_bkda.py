"""Unit tests for bKDA retrofit wrapper, surgical overrides, optimizer setup, and multi-arm state isolation."""

from __future__ import annotations

import pytest
import torch
import torch.nn.functional as F
from sprout.gdn_ops import causal_depthwise_conv, gdn_decay, gdn_recurrence, l2norm
from torch import nn

from analysis.bkda_retrofit.bkda import (
    BilinearKDAWrapper,
    bkda_param_stats,
    extract_bkda_state,
    install_bkda,
    load_bkda_state,
    restore_orig_decay,
    snapshot_orig_decay,
    unwrap_bkda,
)
from analysis.bkda_retrofit.train import (
    ALL_MODES,
    _chunked_ce_loss_and_backward,
    build_arm_optimizers,
    compute_wrapped_base_reference,
    train_bkda_arm,
)


class _DummyONorm(nn.Module):
    def forward(self, x: torch.Tensor, gate: torch.Tensor) -> torch.Tensor:
        return x * torch.sigmoid(gate)


class _DummyOlmicroGDN(nn.Module):
    def __init__(
        self,
        d_model: int = 32,
        n_k_heads: int = 4,
        n_v_heads: int = 4,
        head_k_dim: int = 8,
        head_v_dim: int = 16,
        *,
        split_conv: bool = False,
        allow_neg_eigval: bool = True,
        layer_idx: int = 0,
    ):
        super().__init__()
        self.layer_idx = layer_idx
        self.num_k_heads = n_k_heads
        self.num_v_heads = n_v_heads
        self.head_k_dim = head_k_dim
        self.head_v_dim = head_v_dim
        self.key_dim = n_k_heads * head_k_dim
        self.value_dim = n_v_heads * head_v_dim
        self.allow_neg_eigval = allow_neg_eigval

        self.q_proj = nn.Linear(d_model, self.key_dim, bias=False)
        self.k_proj = nn.Linear(d_model, self.key_dim, bias=False)
        self.v_proj = nn.Linear(d_model, self.value_dim, bias=False)
        if split_conv:
            self.q_conv1d = nn.Conv1d(self.key_dim, self.key_dim, kernel_size=4, groups=self.key_dim, bias=False)
            self.k_conv1d = nn.Conv1d(self.key_dim, self.key_dim, kernel_size=4, groups=self.key_dim, bias=False)
            self.v_conv1d = nn.Conv1d(self.value_dim, self.value_dim, kernel_size=4, groups=self.value_dim, bias=False)
        else:
            self.conv1d = nn.Conv1d(
                2 * self.key_dim + self.value_dim,
                2 * self.key_dim + self.value_dim,
                kernel_size=4,
                groups=2 * self.key_dim + self.value_dim,
                bias=False,
            )
        self.a_proj = nn.Linear(d_model, n_v_heads, bias=False)
        self.b_proj = nn.Linear(d_model, n_v_heads, bias=False)
        self.g_proj = nn.Linear(d_model, self.value_dim, bias=False)
        self.A_log = nn.Parameter(torch.randn(n_v_heads) * 0.3)
        self.dt_bias = nn.Parameter(torch.randn(n_v_heads) * 0.3)
        self.o_norm = _DummyONorm()
        self.o_proj = nn.Linear(self.value_dim, d_model, bias=False)

    def forward(self, x: torch.Tensor, attention_mask: torch.Tensor | None = None) -> torch.Tensor:
        if attention_mask is not None and attention_mask.shape[1] > 1 and attention_mask.shape[0] > 1:
            x = (x * attention_mask[:, :, None]).to(x.dtype)
        B, T, _ = x.shape
        if hasattr(self, "conv1d"):
            qw, kw, vw = torch.split(self.conv1d.weight, [self.key_dim, self.key_dim, self.value_dim], dim=0)
        else:
            qw, kw, vw = self.q_conv1d.weight, self.k_conv1d.weight, self.v_conv1d.weight
        q = l2norm(F.silu(causal_depthwise_conv(self.q_proj(x), qw)).view(B, T, self.num_k_heads, self.head_k_dim), eps=1e-6)
        k = l2norm(F.silu(causal_depthwise_conv(self.k_proj(x), kw)).view(B, T, self.num_k_heads, self.head_k_dim), eps=1e-6)
        v = F.silu(causal_depthwise_conv(self.v_proj(x), vw)).view(B, T, self.num_v_heads, self.head_v_dim)
        if self.num_v_heads > self.num_k_heads:
            rep = self.num_v_heads // self.num_k_heads
            q = q.repeat_interleave(rep, dim=2)
            k = k.repeat_interleave(rep, dim=2)
        beta = self.b_proj(x).sigmoid()
        if self.allow_neg_eigval:
            beta = beta * 2.0
        g = gdn_decay(self.a_proj(x), self.A_log, self.dt_bias)
        out, _ = gdn_recurrence(
            q.transpose(1, 2),
            k.transpose(1, 2),
            v.transpose(1, 2),
            None,
            beta.float().transpose(1, 2),
            scale=self.head_k_dim**-0.5,
            decay_h=g.transpose(1, 2),
            allow_fla=False,
            return_bhtd=False,
        )
        gate = self.g_proj(x).reshape(-1, self.head_v_dim)
        out = self.o_norm(out.reshape(-1, self.head_v_dim), gate).reshape(B, T, -1)
        return self.o_proj(out)


class _DummyLayer(nn.Module):
    def __init__(self, gdn: _DummyOlmicroGDN):
        super().__init__()
        self.linear_attn = gdn

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return x + self.linear_attn(x)


class _DummyBackbone(nn.Module):
    def __init__(self, vocab: int = 64, d_model: int = 32):
        super().__init__()
        self.embed = nn.Embedding(vocab, d_model)
        self.layers = nn.ModuleList(
            [_DummyLayer(_DummyOlmicroGDN(d_model=d_model, split_conv=True, layer_idx=i)) for i in range(2)]
        )

    def forward(self, input_ids: torch.Tensor, use_cache: bool = False):
        h = self.embed(input_ids)
        for ly in self.layers:
            h = ly(h)
        return type("Out", (), {"last_hidden_state": h})()


class _DummyLM(nn.Module):
    def __init__(self, vocab: int = 64, d_model: int = 32):
        super().__init__()
        self.model = _DummyBackbone(vocab=vocab, d_model=d_model)
        self.lm_head = nn.Linear(d_model, vocab, bias=False)


@pytest.mark.parametrize("split_conv", [False, True])
@pytest.mark.parametrize("n_k_heads,n_v_heads", [(4, 4), (2, 4)])
@pytest.mark.parametrize("allow_neg_eigval", [True, False])
def test_step0_exact_equivalence_variants(split_conv, n_k_heads, n_v_heads, allow_neg_eigval):
    torch.manual_seed(42)
    orig = _DummyOlmicroGDN(
        n_k_heads=n_k_heads,
        n_v_heads=n_v_heads,
        split_conv=split_conv,
        allow_neg_eigval=allow_neg_eigval,
    )
    x = torch.randn(2, 16, 32)
    mask = torch.ones(2, 16)
    mask[0, :3] = 0.0

    with torch.no_grad():
        y_gdn = orig(x, attention_mask=mask)
        for use_kda, static_only in [(True, False), (True, True), (False, False)]:
            w = BilinearKDAWrapper(orig, use_bilinear=True, use_kda=use_kda, kda_static_only=static_only)
            y_wrap = w(x, attention_mask=mask)
            assert torch.allclose(y_gdn, y_wrap, atol=1e-5, rtol=1e-4)

            if use_kda:
                for ov in ("base_scalar", "head_mean", "channel_delta_only", "static_bias_only"):
                    w._decay_override = ov
                    assert torch.allclose(y_gdn, w(x, attention_mask=mask), atol=1e-5, rtol=1e-4)
                w._decay_override = None

        w_kda = BilinearKDAWrapper(orig, use_bilinear=True, use_kda=True)
        with pytest.raises(NotImplementedError):
            w_kda(x, cache="dummy")

        stats = bkda_param_stats({0: w_kda})
        assert abs(stats["cos_B_I"] - 1.0) < 1e-6
        assert stats["f_rel_diff"] < 1e-6
        assert stats["f_ch_spread"] < 1e-6
        assert stats["dt_ch_std"] < 1e-6


def test_post_training_decay_overrides_for_full_and_static():
    torch.manual_seed(11)
    orig = _DummyOlmicroGDN(split_conv=True)
    x = torch.randn(2, 16, 32)

    for static_only in (False, True):
        w = BilinearKDAWrapper(orig, use_bilinear=False, use_kda=True, kda_static_only=static_only)
        with torch.no_grad():
            if w.f_proj is not None:
                w.f_proj.weight.add_(torch.randn_like(w.f_proj.weight) * 0.25)
            assert w.dt_bias is not None and w.A_log is not None
            w.dt_bias.add_(torch.randn_like(w.dt_bias) * 0.4)
            w.A_log.add_(0.2)

            y_full = w(x)
            w._decay_override = "base_scalar"
            y_base = w(x)
            w._decay_override = "head_mean"
            y_mean = w(x)
            w._decay_override = "channel_delta_only"
            y_delta = w(x)
            w._decay_override = "static_bias_only"
            y_static = w(x)

            # Every override must produce a distinct, non-short-circuited output on perturbed static/full KDA.
            assert not torch.allclose(y_full, y_base, atol=1e-4)
            assert not torch.allclose(y_full, y_mean, atol=1e-4)
            assert not torch.allclose(y_base, y_delta, atol=1e-4)
            if static_only:
                assert torch.allclose(y_full, y_static, atol=1e-6)
            else:
                assert not torch.allclose(y_full, y_static, atol=1e-4)

            w._decay_override = "bogus_override"
            with pytest.raises(ValueError):
                w(x)
            w._decay_override = None


@pytest.mark.parametrize("mode", ALL_MODES)
@pytest.mark.parametrize("f_optim", ["normuon", "nadam"])
def test_all_modes_optimizers_and_bf16_master(mode, f_optim):
    torch.manual_seed(7)
    orig = _DummyOlmicroGDN(split_conv=True).to(torch.bfloat16)
    use_b = mode in ("bgdn_b_only", "bgdn_b_a", "bkda_b_alpha", "bkda_b_static")
    use_kda = mode in ("kda_alpha_only", "bkda_b_alpha", "bkda_b_static")
    w = BilinearKDAWrapper(orig, use_bilinear=use_b, use_kda=use_kda, kda_static_only=(mode == "bkda_b_static"))
    w.requires_grad_(False)
    opts, n_train, counts = build_arm_optimizers(
        {0: w},
        mode=mode,
        b_lr=1e-2,
        f_lr=1e-2,
        bias_lr=1e-2,
        f_optim=f_optim,
        device=torch.device("cpu"),
        dtype=torch.bfloat16,
    )
    assert n_train == sum(counts.values()) > 0

    x = torch.randn(2, 16, 32, dtype=torch.bfloat16)
    y = w(x)
    y.float().square().mean().backward()

    if mode == "bkda_b_alpha":
        assert w.f_proj is not None and w.f_proj.weight.grad is not None
        fg = w.f_proj.weight.grad.float().view(4, 8, 32)
        assert fg.std(dim=1).mean().item() > 0.25 * fg.abs().mean().item() > 0.0
    assert orig.q_proj.weight.grad is None
    assert orig.k_proj.weight.grad is None
    assert orig.v_proj.weight.grad is None

    for opt in opts:
        opt.step()

    stats = bkda_param_stats({0: w})
    if use_b:
        assert stats["rel_diff_I"] > 0.0
    if mode in ("kda_alpha_only", "bkda_b_alpha"):
        assert stats["f_ch_spread"] > 0.0
    if mode == "bgdn_b_a":
        assert stats["f_rel_diff"] > 0.0

    # State save/load roundtrip preserves exact output.
    saved = extract_bkda_state({0: w})
    with torch.no_grad():
        y1 = w(x)
    orig2 = _DummyOlmicroGDN(split_conv=True).to(torch.bfloat16)
    orig2.load_state_dict(orig.state_dict())
    w2 = BilinearKDAWrapper(orig2, use_bilinear=use_b, use_kda=use_kda, kda_static_only=(mode == "bkda_b_static"))
    if w2.qk_bilinear is not None:
        w2.qk_bilinear.data = w2.qk_bilinear.data.to(torch.bfloat16)
    load_bkda_state({0: w2}, saved, keep_orig_decay_fp32=(mode == "bgdn_b_a"))
    with torch.no_grad():
        y2 = w2(x)
    assert torch.allclose(y1, y2, atol=1e-5)


def test_chunked_ce_backward_matches_exact_ce():
    torch.manual_seed(3)
    h1 = torch.randn(3, 17, 16, requires_grad=True)
    h2 = h1.detach().clone().requires_grad_(True)
    w = torch.randn(40, 16)
    ids = torch.randint(0, 40, (3, 17))

    logits_ref = F.linear(h1[:, :-1, :], w).float()
    loss_ref = F.cross_entropy(logits_ref.reshape(-1, 40), ids[:, 1:].reshape(-1))
    (loss_ref * 0.5).backward()

    loss_chunk = _chunked_ce_loss_and_backward(h2, w, ids, loss_scale=0.5, chunk_tokens=7)
    assert torch.allclose(loss_ref, loss_chunk, atol=1e-6)
    assert h1.grad is not None and h2.grad is not None
    assert torch.allclose(h1.grad, h2.grad, atol=1e-6)


def test_sequential_multi_arm_restore_isolates_bgdn_b_a():
    torch.manual_seed(5)
    model = _DummyLM(vocab=64, d_model=32).to(torch.bfloat16)
    snap0 = snapshot_orig_decay(model)
    docs = torch.randint(0, 64, (8, 16))
    base_dclm, base_code, base_hidden = compute_wrapped_base_reference(
        model, docs[:4], docs[4:], n_kl_docs=4, eval_batch_size=2, device=torch.device("cpu")
    )

    # Train bgdn_b_a (mutates orig.a_proj, orig.A_log, orig.dt_bias in FP32 during training).
    train_bkda_arm(
        model,
        docs[:4],
        docs,
        docs[4:],
        base_dclm,
        base_code,
        base_hidden,
        name="arm_bgdn_b_a",
        mode="bgdn_b_a",
        b_lr=1e-2,
        f_lr=1e-2,
        bias_lr=1e-2,
        steps=2,
        batch_size=2,
        micro_batch=2,
        eval_batch_size=2,
        eval_every=2,
        device=torch.device("cpu"),
        dtype=torch.bfloat16,
        model_id="dummy",
        out_dir=None,
        save_ckpt=False,
    )

    # Verify exact weight, dtype, and requires_grad restoration after bgdn_b_a!
    for l in (0, 1):
        la = model.model.layers[l].linear_attn
        assert not isinstance(la, BilinearKDAWrapper)
        assert la.a_proj.weight.dtype == snap0[l]["a_proj_dtype"]
        assert la.A_log.dtype == snap0[l]["A_log_dtype"]
        assert la.dt_bias.dtype == snap0[l]["dt_bias_dtype"]
        assert not la.a_proj.weight.requires_grad
        assert not la.A_log.requires_grad
        assert not la.dt_bias.requires_grad
        assert torch.allclose(la.a_proj.weight.float(), snap0[l]["a_proj"])
        assert torch.allclose(la.A_log.float(), snap0[l]["A_log"])
        assert torch.allclose(la.dt_bias.float(), snap0[l]["dt_bias"])

    # Also test restore_orig_decay idempotency and grad clearing after explicit mutation.
    wrappers = install_bkda(model, use_bilinear=False, use_kda=False)
    wrappers[0].orig.a_proj.weight.data.zero_()
    wrappers[0].orig.a_proj.weight.grad = torch.ones_like(wrappers[0].orig.a_proj.weight)
    restore_orig_decay(model, snap0)
    unwrap_bkda(model, wrappers)
    assert model.model.layers[0].linear_attn.a_proj.weight.grad is None
    assert torch.allclose(model.model.layers[0].linear_attn.a_proj.weight.float(), snap0[0]["a_proj"])


def test_eval_ce_and_kl_fast_and_audit_bkda():
    from analysis.bkda_retrofit.audit import audit_bkda, surgical_ablations
    from analysis.bkda_retrofit.train import eval_ce_and_kl_fast

    torch.manual_seed(13)
    model = _DummyLM(vocab=64, d_model=32)
    docs_dclm = torch.randint(0, 64, (4, 24))
    docs_code = torch.randint(0, 64, (4, 24))
    dev = torch.device("cpu")

    base_dclm, _base_code, base_hidden = compute_wrapped_base_reference(
        model, docs_dclm, docs_code, n_kl_docs=4, eval_batch_size=2, device=dev
    )

    # Self-KL on wrapped base must be exact 0.0, and cross-KL must match full-logit KL.
    w_base = install_bkda(model, use_bilinear=False, use_kda=False)
    try:
        self_eval = eval_ce_and_kl_fast(
            model, docs_dclm, batch_size=2, device=dev, base_hidden=base_hidden, skip=4, chunk_len=7
        )
        assert abs(self_eval["kl_vs_base"]) < 1e-7
        assert abs(self_eval["ce"] - base_dclm["ce"]) < 1e-6
    finally:
        unwrap_bkda(model, w_base)

    # Perturbed bkda_b_alpha: audit_bkda + full 2D surgical_ablations + exact KL parity.
    w_kda = install_bkda(model, use_bilinear=True, use_kda=True)
    try:
        with torch.no_grad():
            for w in w_kda.values():
                assert w.qk_bilinear is not None and w.f_proj is not None and w.dt_bias is not None
                w.qk_bilinear.add_(torch.randn_like(w.qk_bilinear) * 0.05)
                w.f_proj.weight.add_(torch.randn_like(w.f_proj.weight) * 0.1)
                w.dt_bias.add_(torch.randn_like(w.dt_bias) * 0.1)

        # Compare eval_ce_and_kl_fast against direct full-logit KL on t >= 4.
        fast_eval = eval_ce_and_kl_fast(
            model, docs_dclm, batch_size=2, device=dev, base_hidden=base_hidden, skip=4, chunk_len=7
        )
        with torch.no_grad():
            h_cur = model.model(input_ids=docs_dclm, use_cache=False).last_hidden_state[:, :-1, :]
            lp_cur = F.log_softmax(F.linear(h_cur[:, 4:, :], model.lm_head.weight).float(), dim=-1)
            lp_ref = F.log_softmax(F.linear(base_hidden[:, 4:, :], model.lm_head.weight).float(), dim=-1)
            kl_ref = (lp_ref.exp() * (lp_ref - lp_cur)).sum(dim=-1).mean().item()
        assert abs(fast_eval["kl_vs_base"] - kl_ref) < 1e-6

        metrics, captured = audit_bkda(
            model, w_kda, docs_dclm, docs_code, n_act_docs=4, skip=4, batch_size=2, device=dev, base_hidden=base_hidden
        )
        expected_ablations = {
            "full",
            "decay_base_scalar",
            "decay_head_mean",
            "decay_channel_delta_only",
            "decay_static_bias_only",
            "B_eye",
            "B_eye_decay_base_scalar",
            "B_eye_decay_head_mean",
            "B_eye_decay_channel_delta_only",
            "B_eye_decay_static_bias_only",
            "B_diag_only",
            "B_offdiag_only",
            "B_pos_only",
        }
        assert expected_ablations.issubset(metrics["ablations"].keys())
        assert metrics["kl_vs_base"] > 0.0
        assert metrics["pooled"]["alpha_tok_ch_std"] > 0.0
        assert 0 in captured and "edge_work" in captured[0]
    finally:
        unwrap_bkda(model, w_kda)

    # Perturbed bgdn_b_a: surgical_ablations must expose decay_base_scalar.
    snap = snapshot_orig_decay(model)
    w_gdn = install_bkda(model, use_bilinear=True, use_kda=False)
    try:
        with torch.no_grad():
            w_gdn[0].orig.a_proj.weight.add_(0.1)
        ab = surgical_ablations(model, w_gdn, docs_dclm, docs_code, batch_size=2, device=dev)
        assert "decay_base_scalar" in ab
        assert abs(ab["full"]["dclm"] - ab["decay_base_scalar"]["dclm"]) > 1e-6
    finally:
        restore_orig_decay(model, snap)
        unwrap_bkda(model, w_gdn)
