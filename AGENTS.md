# AGENTS.md

Context for working in this repository. [README.md](README.md) covers canonical bTGA usage and commands;
[docs/findings.md](docs/findings.md) records the measured experimental history.

## What this is

A standalone experiment repository (`stdlogits/tga-retrofit-experiment`) for retrofitting canonical **Bilinear Triply
Gated Attention (bTGA, `pretrain-experiment` condition `DB`)** into pretrained transformers: NoPE + pinned pre-norm
SiLU on both queries (`q_gain >= 1e-4`) and keys + per-head Hyperball bilinear routing `B_h` + static per-head query
bias `q_sink`, initialized from separate Q-ICA and K-ICA bases.

The four-stage pipeline (`tga-retrofit`, or `python -m tga_retrofit`):

1. **Teacher cache (`cache`)**: one batched BF16 forward pass of the frozen base decoder stack (skipping `lm_head`)
   writes each target attention layer's residual inputs `x`, shared RoPE tables, extracted teacher `W_q`/`W_k`, and
   frozen `V`/output-gate/`O` weights to `data/cache/<model>_T<seq_len>/`.
2. **ICA rotate (`ica`)**: uses `rslens.ica` (`whiten_pca`, `fastica_batched`, `fit_ica_basis`, `moments`, `best_cos`)
   to fit symmetric `logcosh` FastICA in the live covariance subspace of full `head_dim` keys (per KV head) and full
   `head_dim` queries (per query head) with exact invertible nullspace completion when rank-deficient, attaches
   skew-orientation signs `s` and scales `tau` via `tga_retrofit/ica.py`, and saves `data/ica/<model>_T<seq_len>.pt`
   and `data/ica/<model>_T<seq_len>_q.pt`.
3. **Distill (`distill`)**: absorbs separate Q-ICA and K-ICA into `W_q`, `W_k`, per-head Hyperball `B_h` (Frobenius
   radius `sqrt(head_dim)`), and `q_sink` (`tga_retrofit/tga.py`), removes RoPE, places pinned pre-norm SiLU on keys
   (`k = rms_normalize(silu(pin_k(W_k x)))`) and queries (`u = rms_normalize(silu(pin_q(W_q x))) * q_gain`,
   `q = u @ B_h + q_sink`), and distills locally on **gated-output relative MSE**
   (`‖o_proj(G_T ⊙ (A_S V)) − o_proj(G_T ⊙ (A_T V))‖² / ‖y_T‖²`, frozen `V`/`G_T`/`o_proj`) with `sprout.optim`'s
   `NorMuonH` (Hyperball on `W_q`, `W_k`, `B_h`) + `NAdam` (`q_gain >= 1e-4`, `q_sink`, optional `q_bias`) at
   `lr = 0.03`, `batch_size = 16`, under `WSDSchedule` (2% warmup and `1/sqrt(t)` decay past 75% of `--ref-steps`, plus
   25% `1 - sqrt(u)` cooldown to 0). `freeze()` folds both key and query pinning stats into `(k_proj, k_bias_frozen)`
   and `(q_proj, q_bias_frozen)` for zero runtime pinning ops and unchanged KV-cache shapes.
4. **Interpret (`interpret`)**: collects unit firing rates, work shares, top key contexts, top driving query neurons
   per key unit via `B_h`, and top attention events in the frozen model's forward pass, then reads key and query rows
   through `neuron_lens`'s S-lens and R-lens in the residual's metric (`neuron_lens.estimator.metric`,
   `neuron_lens.units.readout.load`, `layer_reads`, `s_tops`).

## Shared dependencies & layout

- Core shared primitives come from `stdlogits/core` (`sprout-lm`, `rslens`, `relp`) and `neuron-lens`:
  - `sprout`: `sprout.optim` (`NorMuonH`, `NAdam`, `WSDSchedule`, `apply_schedule`), `sprout.gdn_ops`
    (`causal_depthwise_conv`, `gdn_decay`, `gdn_recurrence`, `l2norm`), and `sprout.diagnostics`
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
    caching, Stage 1 ICA IO/adapter, local gated-output distillation, and Stage 4 unit card interpretation.
  - `analysis/`: experiment-specific analysis and ablation scripts (`bgdn_retrofit/`, `btga/`, `btga_rope/`,
    `blind_btga_vs_ica/`, `gated_distill/`, `goodfire_h2h/`).
- Canonical checkpoints live at `runs/<model>/<run>/checkpoint.pt` (`W_q`, `W_k`, `B_h`, `q_gain`, `q_sink`, and folded
  Q/K pinning biases). Compact summaries live in `data/summary/`; caches (`data/cache/`), ICA artifacts (`data/ica/`),
  and run checkpoints (`runs/`) are untracked.
- This repository is public on GitHub, so a push publishes. Public text attributes contributors by credit handles
  (`a9lim`, `treetowntree`) without hosts, machines, or local paths.

## Runtime & verification

- Works on CUDA (RTX 4090 / H100), MPS, and CPU:
  - `tga_retrofit/ica.py`: delegates to `rslens.ica.fastica_batched` (IEEE FP32 projections with TF32 disabled, exact
    FP64 SVD polar decorrelation, active-head compaction).
  - `tga_retrofit/distill.py`: shared cross-layer compiled QK prep, fused SDPA for gated-output MSE (zero `[B, H, T, T]`
    HBM allocations during training), automatic VRAM-resident layer grouping with double-buffered pinned streaming
    fallback, `sprout.optim` compiled FP32-master `NorMuonH` + `NAdam`, and `rslens.kl` chunked end-to-end evaluation.
- `pytest` covers Q+K ICA absorption and exact invertibility, gated-output MSE convergence, Q/K pinning invariance,
  freeze roundtrip equivalence, `sprout.optim` Hyperball/`NAdam`/WSD+`rsqrt` contracts, and `TeacherAttention` adapter
  accuracy in seconds on CPU.
