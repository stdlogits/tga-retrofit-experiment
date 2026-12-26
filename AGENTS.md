# AGENTS.md

Notes for coding agents and contributors. [README.md](README.md) explains the canonical bTGA architecture and usage;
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
2. **ICA rotate (`ica`)**: fits symmetric `logcosh` FastICA in the live covariance subspace of full `head_dim` keys
   (per KV head) and full `head_dim` queries (per query head) with exact invertible nullspace completion when
   rank-deficient, orients each component by skew, and saves `data/ica/<model>_T<seq_len>.pt` and
   `data/ica/<model>_T<seq_len>_q.pt`.
3. **Distill (`distill`)**: absorbs separate Q-ICA and K-ICA into `W_q`, `W_k`, per-head Hyperball `B_h` (Frobenius
   radius `sqrt(head_dim)`), and `q_sink`, removes RoPE, places pinned pre-norm SiLU on keys
   (`k = rms_normalize(silu(pin_k(W_k x)))`) and queries (`u = rms_normalize(silu(pin_q(W_q x))) * q_gain`,
   `q = u @ B_h + q_sink`), and distills locally on **gated-output relative MSE**
   (`‖o_proj(G_T ⊙ (A_S V)) − o_proj(G_T ⊙ (A_T V))‖² / ‖y_T‖²`, frozen `V`/`G_T`/`o_proj`) with `NorMuonH`
   (Hyperball on `W_q`, `W_k`, `B_h`) + `NAdam` (`q_gain >= 1e-4`, `q_sink`, optional `q_bias`) at `lr = 0.03`,
   `batch_size = 16`, under the WSD+`rsqrt` schedule (2% warmup and `1/sqrt(t)` decay past 75% of `--ref-steps`, plus
   25% `1 - sqrt(u)` cooldown to 0). `freeze()` folds both key and query pinning stats into `(k_proj, k_bias_frozen)`
   and `(q_proj, q_bias_frozen)` for zero runtime pinning ops and unchanged KV-cache shapes.
4. **Interpret (`interpret`)**: collects unit firing rates, work shares, top key contexts, top driving query neurons
   per key unit via `B_h`, and top attention events in the frozen model's forward pass, then reads key and query rows
   through `neuron_lens`'s S-lens and R-lens in the residual's metric.

## Boundaries

- Checked out beside [neuron-lens](https://github.com/stdlogits/neuron-lens) (`../neuron-lens`). Depends only on the
  `neuron_lens` package (`anatomy`, `arch`, `corpus`, `metric`, `paths`, `readout`, `rules`, `transport`, `weights`),
  never on `neuron-lens/scripts/`. Do not import other experiments or read their runtime artifacts.
- Keep one authoritative canonical bTGA path and one clean checkpoint schema (`runs/<model>/<run>/checkpoint.pt`) with
  `W_q`, `W_k`, `B_h`, `q_gain`, `q_sink`, and folded Q/K pinning biases.
- Compact canonical summaries live in `data/summary/`; caches (`data/cache/`), ICA artifacts (`data/ica/`), and run
  checkpoints (`runs/`) remain untracked.
- **Public:** This repository is public on GitHub, so a push publishes. Work that might fail the capabilities test
  (training recipes, scaling fits, new speed work) waits for explicit approval before landing here.
- README, docs, and comments name people only by credit handles, with no hosts, machines, or local paths.

## Runtime & CUDA optimizations

- Install editable into the shared `~/.venv`: `uv pip install -e ../neuron-lens -e .`
- Optimized for CUDA (RTX 4090 SM 8.9 and H100 SM 9.0), with MPS/CPU fallback:
  - `tga_retrofit/ica.py`: batched CUDA FastICA for keys and queries (IEEE FP32 projections with TF32 disabled, exact
    FP64 symmetric orthogonalization, active-head compaction).
  - `tga_retrofit/distill.py`: shared cross-layer compiled QK prep, native fused FlashAttention SDPA for gated-output
    MSE (zero `[B, H, T, T]` HBM allocations during training), automatic VRAM-resident layer grouping (all layers in
    VRAM on H100 80 GB, greedy VRAM-resident groups on 4090 24 GB, zero-alloc double-buffered pinned streaming
    fallback), and vocab-chunked FP32 end-to-end evaluation.
  - `tga_retrofit/optim.py`: static-shape compiled in-place `NorMuonH` (FP32 masters, BF16 working copies, Newton-Schulz,
    and spectral power iteration across `W_q`, `W_k`, and `B_h`) + batched `NAdam` with fused `q_gain >= 1e-4` clamp.
- One GPU process per GPU; on a shared machine a job you didn't start isn't yours to stop or run beside.
- Run `pytest` after edits to verify Q+K ICA absorption & invertibility (CPU + CUDA batched), gated-output MSE
  forward/backward convergence, Q/K pinning invariance, freeze roundtrip equivalence, optimizer Hyperball contracts on
  `W_q`/`W_k`/`B_h`, and adapter accuracy.
