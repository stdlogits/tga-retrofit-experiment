# AGENTS.md

Notes for coding agents and contributors. [README.md](README.md) is the overview and
[docs/findings.md](docs/findings.md) records the measured results.

## What this is

A standalone experiment repository (`stdlogits/tga-retrofit-experiment`) for retrofitting canonical **Triply Gated
Attention (TGA)** — NoPE + unpinned pre-norm query SiLU with `q_gain > 0` + pinned pre-norm key SiLU (matching
`pretrain-experiment` condition `S`, alongside gated output channels) — into pretrained transformers so every QK channel
becomes a one-sided, legible unit (a query neuron).

The canonical four-stage pipeline (`tga-retrofit`, or `python -m tga_retrofit`):

1. **Teacher cache (`cache`)**: one batched BF16 forward pass of the frozen base decoder stack (skipping `lm_head`)
   writes each target attention layer's residual inputs `x`, shared RoPE tables, and extracted teacher `W_q`/`W_k`
   weights to `data/cache/<model>_T<seq_len>/`.
2. **ICA rotate (`ica`)**: per `(layer, kv_head)`, fits symmetric `logcosh` FastICA in the live covariance subspace of
   the full `head_dim` keys (exact invertible nullspace completion when rank-deficient), orients each component by its
   skew, and saves the rotation basis `W`, `Winv`, `mu`, `tau`, `s`.
3. **NoPE + pre-norm Q+K SiLU + local distillation (`distill`)**: absorbs the ICA rotation directly into `W_k` and
   `W_q` at initialization, removes RoPE (NoPE), places pinned pre-norm SiLU on keys (`k = rms_normalize(silu(pin(W_k x)))`)
   and unpinned pre-norm SiLU on queries (`q = rms_normalize(silu(W_q x)) * q_gain` with `q_gain >= 1e-4` fused into the
   optimizer step). Trains each attention layer locally against the teacher's attention probabilities `KL(A_T || A_S)`
   with `NorMuonH` (Hyperball on `W_q`, `W_k`) + `NAdam` (on `q_gain`) at `lr = 0.03`, `batch_size = 16`, under the
   `pretrain-experiment` WSD+`rsqrt` schedule (2% warmup and `1/sqrt(t)` decay past 75% of `--ref-steps`, plus 25%
   `1 - sqrt(u)` cooldown to 0), using cached teacher inputs. After distillation, `freeze()` folds key pinning running
   stats into `k_proj_frozen` + `k_bias_frozen`, yielding pure condition-`S` inference with zero extra basis matrices or
   runtime pinning ops.
4. **Lens read and interpret (`interpret`)**: collects unit firing rates, work shares, top key contexts, and top
   attention events in the frozen retrofitted model's own forward pass, then reads every unit's key and query rows
   directly through `neuron_lens`'s S-lens and R-lens in the residual's metric.

## Boundaries

- Checked out beside a checkout of [neuron-lens](https://github.com/stdlogits/neuron-lens) (`../neuron-lens`). It
  depends on the `neuron_lens` package (`anatomy`, `arch`, `corpus`, `metric`, `paths`, `readout`, `rules`,
  `transport`, `weights`), never on `neuron-lens/scripts/`. Do not import other experiments or read their runtime
  artifacts.
- Single authoritative canonical TGA path only — no legacy DGA (`--no-q-gate`), non-zero threshold (`-b`), or
  alternative `--basis` ablation knobs. Keep `W_q`, `W_k`, and `q_gain` as the retrofitted weights and one clean
  checkpoint schema (`runs/<model>/<run>/checkpoint.pt`).
- Compact canonical summaries live in `data/summary/`; caches (`data/cache/`), ICA artifacts (`data/ica/`), and run
  checkpoints (`runs/`) remain untracked.
- **Public:** This repository is public on GitHub, so a push publishes. Work that might fail the capabilities test
  (training recipes, scaling fits, new speed work; `pretrain-experiment`'s AGENTS.md has the rules) waits for a9's yes
  before it lands here.
- README, docs, and comments name people only by credit handles, with no hosts, machines, or local paths.

## Runtime & CUDA optimizations

- Install editable into the shared `~/.venv`: `uv pip install -e ../neuron-lens -e .`
- Heavily optimized for CUDA (RTX 4090 SM 8.9 and H100 SM 9.0), with MPS/CPU fallback:
  - `tga_retrofit/kernels.py`: Triton fused causal Flash-Attention-KL forward + analytical `(dQ_S, dK_S)` backward
    kernels (exact FP32 online softmax & KL in SRAM, zero `[B, H, T, T]` HBM allocations, upper-triangle skip).
  - `tga_retrofit/ica.py`: batched CUDA FastICA (IEEE FP32 projections with TF32 disabled, exact FP64 symmetric
    orthogonalization, active-head compaction).
  - `tga_retrofit/distill.py`: shared cross-layer compiled QK prep, automatic VRAM-resident layer grouping (all layers
    in VRAM on H100 80 GB, greedy VRAM-resident groups on 4090 24 GB, zero-alloc double-buffered pinned streaming
    fallback), and vocab-chunked FP32 end-to-end evaluation.
  - `tga_retrofit/optim.py`: static-shape compiled in-place `NorMuonH` (FP32 masters, BF16 working copies, Newton-Schulz,
    and spectral power iteration) + batched `NAdam` with fused `q_gain >= 1e-4` clamp.
- One GPU process per GPU; on a shared machine a job you didn't start isn't yours to stop or run beside.
- Run `pytest` after edits to verify ICA invertibility (CPU + CUDA batched), Triton Flash-KL forward/backward numerical
  equivalence, pinning invariance, freeze equivalence, optimizer Hyperball contracts, and adapter accuracy.
