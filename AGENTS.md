# AGENTS.md

Context for working in this repository. [README.md](README.md) covers usage and commands;
[docs/findings.md](docs/findings.md) records the current bTGA (gated-output MSE) and bGDN retrofit findings.

## What this is

A standalone experiment repository (`stdlogits/tga-retrofit-experiment`) covering two bilinear QK retrofitting paths on
pretrained transformers and hybrid models:

1. **Canonical bTGA (`tga_retrofit`, `pretrain-experiment` condition `DB`):** retrofits softmax attention layers with
   NoPE + pinned pre-norm SiLU on both queries (`q_gain >= 1e-4`) and keys + per-head Hyperball bilinear routing `B_h`
   (Frobenius radius `sqrt(head_dim)`) + static per-head query bias `q_sink`, initialized from separate Q-ICA and K-ICA
   bases and distilled locally on **frozen-gate gated-output relative MSE**.
2. **bGDN retrofit (`analysis/bgdn_retrofit/`, `pretrain-experiment` condition `C`):** inserts identity-initialized
   per-head Hyperball routing matrices `B_h` into pretrained ordinary Gated DeltaNet layers (`allenai/olmicro-810m-base`,
   exact step-0 match `KL = 0.00030`) and uptrains end-to-end on next-token CE loss (`gdn_qk`, `bgdn_b_only`,
   `bgdn_qk`), with surgical zero-retrain `B_h` decomposition (`diag_only`, `offdiag_only`, `pos_only`) and
   off-diagonal edge-card audits.
3. **bKDA retrofit (`analysis/bkda_retrofit/`):** extends the bGDN retrofit by upgrading scalar GDN decay to per-channel
   vector decay (`f_proj` + `dt_bias` + `A_log`, uniformly tiled from pretrained `a_proj`/`dt_bias` for exact step-0
   equivalence) alongside per-head Hyperball `B_h = I`, with matched arms (`bgdn_b_only`, `bgdn_b_a`, `kda_alpha_only`,
   `bkda_b_alpha`, `bkda_b_static`), 2D zero-retrain surgical ablations (`B_h` × scalar/vector decay), and relative
   timescale channel/edge cards.

Also includes the partial-RoPE extension (`analysis/btga_rope/`: block-split `qk_ica_split` and RoPE-preserving
`btga_rope_split` / `btga_rope_full`), blind legibility harnesses (`analysis/blind_btga_vs_ica/`,
`analysis/btga_rope/blind_rope.py`), gated-output ablations (`analysis/gated_distill/`), and Goodfire 2× ReLU
head-to-head scripts (`analysis/goodfire_h2h/`).

## Canonical bTGA four-stage pipeline (`tga-retrofit` / `python -m tga_retrofit`)

1. **Teacher cache (`cache`)**: one batched BF16 forward pass of the frozen base decoder stack (skipping `lm_head`)
   writes each target attention layer's residual inputs `x`, shared RoPE tables, extracted teacher `W_q`/`W_k`, and
   frozen `V`/output-gate/`O` weights to `data/cache/<model>_T<seq_len>/`.
2. **ICA rotate (`ica`)**: uses `rslens.ica` (`whiten_pca`, `fastica_batched`, `fit_ica_basis`, `moments`, `best_cos`)
   to fit symmetric `logcosh` FastICA in the live covariance subspace of full `head_dim` keys (per KV head) and full
   `head_dim` queries (per query head) with exact invertible nullspace completion when rank-deficient, attaches
   skew-orientation signs `s` and scales `tau` via `tga_retrofit/ica.py`, and saves `data/ica/<model>_T<seq_len>.pt`
   and `data/ica/<model>_T<seq_len>_q.pt`.
3. **Distill (`distill`)**: absorbs separate Q-ICA and K-ICA into `W_q`, `W_k`, per-head Hyperball `B_h`, and `q_sink`
   (`tga_retrofit/tga.py`), removes RoPE, places pinned pre-norm SiLU on keys (`k = rms_normalize(silu(pin_k(W_k x)))`)
   and queries (`u = rms_normalize(silu(pin_q(W_q x))) * q_gain`, `q = u @ B_h + q_sink`), and distills locally on
   **frozen-gate gated-output relative MSE** (`‖o_proj(G_T ⊙ (A_S V)) − o_proj(G_T ⊙ (A_T V))‖² / ‖y_T‖²`, frozen
   `V`/`G_T`/`o_proj`) with `sprout.optim`'s `NorMuonH` (Hyperball on `W_q`, `W_k`, `B_h`) + `NAdam` (`q_gain >= 1e-4`,
   `q_sink`, optional `q_bias`) at `lr = 0.03`, `batch_size = 16`, under `WSDSchedule` (2% warmup and `1/sqrt(t)` decay
   past 75% of `--ref-steps`, plus 25% `1 - sqrt(u)` cooldown to 0). `freeze()` folds both key and query pinning stats
   into `(k_proj, k_bias_frozen)` and `(q_proj, q_bias_frozen)` for zero runtime pinning ops and unchanged KV-cache
   shapes.
4. **Interpret (`interpret`)**: collects unit firing rates, work shares, top key contexts, top driving query neurons
   per key unit via `B_h`, and top attention events in the frozen model's forward pass, then reads key and query rows
   through `neuron_lens`'s S-lens and R-lens in the residual's metric (`neuron_lens.estimator.metric`,
   `neuron_lens.units.readout.load`, `layer_reads`, `s_tops`).

## Shared dependencies & layout

- Core shared primitives come from `stdlogits/core` (`sprout-lm>=1.1.0`, `rslens>=1.1.2`, `relp-lm>=1.0.3`) and
  `neuron-lens`:
  - `sprout`: `sprout.optim` (`NorMuonH`, `NAdam`, `WSDSchedule`, `apply_schedule`), `sprout.gdn_ops`
    (`causal_depthwise_conv`, `fused_qkv_conv_silu_l2norm`, `gdn_decay`, `gdn_recurrence`, `l2norm`), `sprout.kda_ops`
    (`kda_decay`, `kda_recurrence`, `should_use_fla_kda`), and `sprout.diagnostics`
    (`bilinear_matrix_stats`, `excess_kurtosis`, `participation_ratio`, `pos_energy_frac`, `random_orthogonal`).
  - `rslens`: `rslens.ica` (batched FastICA, exact-inverse PCA whitening, moments) and `rslens.kl` (chunked FP32
    `kl_vec`, `precompute_lse`).
  - `relp`: `relp.adapters` (`decoder_stack`, `parts`, `module`) and `relp.rules` (`gate_proj`, `is_gated`,
    `norm_eps`, `norm_weight`).
  - `neuron_lens`: `neuron_lens.models.{anatomy,arch}`, `neuron_lens.estimator.metric`, `neuron_lens.data.corpus`,
    `neuron_lens.units.{mlp,readout}`, and `neuron_lens.paths`.
- Retrofit-specific code stays local:
  - `tga_retrofit/tga.py`: canonical NoPE `TGALayer` with Q/K pinning, `q_sink`, `B_h`, and `freeze()` bias folding.
  - `tga_retrofit/adapter.py`, `cache.py`, `ica.py`, `distill.py`, `interpret.py`, `cli.py`, `paths.py`: four-stage
    caching, Stage 1 ICA IO/adapter, local gated-output MSE distillation, and Stage 4 unit card interpretation.
  - `analysis/bgdn_retrofit/`: `BilinearGDNWrapper` (`bgdn.py`), tokenization (`prepare_data.py`), LR screen
    (`screen.py`), matched LM uptraining (`run_suite.py`, `train.py`), and `B_h` decomposition + edge cards
    (`audit.py`). Invoke via `python -m analysis.bgdn_retrofit.<module>`.
  - `analysis/bkda_retrofit/`: `BilinearKDAWrapper` (`bkda.py`), vector-alpha LR screen (`screen.py`), matched LM
    uptraining (`run_suite.py`, `train.py`), and 2D `B_h` × scalar/vector-decay surgical ablations + timescale cards
    (`audit.py`). Invoke via `python -m analysis.bkda_retrofit.<module>`.
  - `analysis/`: `btga/analyze.py`, `btga_rope/`, `blind_btga_vs_ica/`, `gated_distill/`, `goodfire_h2h/`.
- Checkpoints live at `runs/<model>/<run>/checkpoint.pt`. Compact summaries live in `data/summary/`; caches
  (`data/cache/`), ICA artifacts (`data/ica/`), and run checkpoints (`runs/`) are untracked.
- This repository is public on GitHub, so a push publishes. Public text attributes contributors by credit handles
  (`a9lim`, `treetowntree`) without hosts, machines, or local paths.

## Runtime & verification

- Works on CUDA (RTX 4090 / H100), MPS, and CPU:
  - `tga_retrofit/ica.py`: delegates to `rslens.ica.fastica_batched` (IEEE FP32 projections with TF32 disabled, exact
    FP64 SVD polar decorrelation, active-head compaction).
  - `tga_retrofit/distill.py`: shared cross-layer compiled QK prep, fused SDPA for gated-output MSE (zero `[B, H, T, T]`
    HBM allocations during training), automatic VRAM-resident layer grouping with double-buffered pinned streaming
    fallback, `sprout.optim` compiled FP32-master `NorMuonH` + `NAdam`, and `rslens.kl` chunked end-to-end evaluation.
  - `analysis/bgdn_retrofit/`: uses `sprout.gdn_ops.gdn_recurrence` (Flash Linear Attention when available) and
    vocab-chunked CE loss with `sprout.optim` `NorMuonH` + `NAdam`.
  - `analysis/bkda_retrofit/`: uses `sprout.kda_ops.kda_recurrence` and `fused_qkv_conv_silu_l2norm` (with CUDA FLA
    fused gate/beta kernels when available, chunk-parallel WY fallback on MPS/CPU), true per-chunk CE backward,
    optional `--grad-ckpt`, and FP32-master `NorMuonH` (Hyperball on 3D `B_h`, free-norm on `f_proj`) + `NAdam`.
- `pytest` covers Q+K ICA absorption and exact invertibility, gated-output MSE convergence, Q/K pinning invariance,
  freeze roundtrip equivalence, uniform-alpha bKDA step-0 equivalence (including GVA, split convs, surgical overrides,
  and multi-arm state restore), `sprout.optim` Hyperball/`NAdam`/WSD+`rsqrt` contracts, and `TeacherAttention` adapter
  accuracy in seconds on CPU.
