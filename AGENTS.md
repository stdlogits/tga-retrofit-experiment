# AGENTS.md

Notes for coding agents and contributors. [README.md](README.md) is the overview and
[docs/findings.md](docs/findings.md) records the measured results.

## What this is

A standalone experiment repository (`stdlogits/tga-retrofit-experiment`) for retrofitting canonical **Split Triply
Gated Attention (sTGA, `pretrain-experiment` condition `DB`)** — NoPE + pinned pre-norm SiLU on both queries
(`q_gain > 0`) and keys + per-head Hyperball bilinear routing `B_h` + static per-head query bias `q_sink`, initialized
from separate Q-ICA and K-ICA bases — into pretrained transformers so query neurons and key neurons each form clean,
one-sided, 50%-sparse dictionaries coupled through an explicit routing table.

The canonical four-stage pipeline (`tga-retrofit`, or `python -m tga_retrofit`):

1. **Teacher cache (`cache`)**: one batched BF16 forward pass of the frozen base decoder stack (skipping `lm_head`)
   writes each target attention layer's residual inputs `x`, shared RoPE tables, and extracted teacher `W_q`/`W_k`
   weights to `data/cache/<model>_T<seq_len>/`.
2. **ICA rotate (`ica`)**: fits symmetric `logcosh` FastICA in the live covariance subspace of full `head_dim` keys
   (per KV head) and full `head_dim` queries (per query head) with exact invertible nullspace completion when
   rank-deficient, orients each component by its skew, and saves both bases (`data/ica/<model>_T<seq_len>.pt` and
   `data/ica/<model>_T<seq_len>_q.pt`).
3. **NoPE + canonical sTGA (`DB`) + local distillation (`distill`)**: absorbs separate Q-ICA and K-ICA bases into
   `W_q`, `W_k`, per-head Hyperball `B_h` (rescaled to exact Frobenius radius `sqrt(head_dim)`), and `q_sink`, removes
   RoPE (NoPE), places pinned pre-norm SiLU on both keys (`k = rms_normalize(silu(pin_k(W_k x)))`) and queries
   (`u = rms_normalize(silu(pin_q(W_q x))) * q_gain`, `q = u @ B_h + q_sink`, with `q_gain >= 1e-4` fused into the
   optimizer step). Trains each attention layer locally against the teacher's attention probabilities `KL(A_T || A_S)`
   with `NorMuonH` (Hyperball on `W_q`, `W_k`, `B_h`) + `NAdam` (on `q_gain`, `q_sink`, optional `q_bias`) at
   `lr = 0.03`, `batch_size = 16`, under the `pretrain-experiment` WSD+`rsqrt` schedule (2% warmup and `1/sqrt(t)`
   decay past 75% of `--ref-steps`, plus 25% `1 - sqrt(u)` cooldown to 0), using cached teacher inputs. After
   distillation, `freeze()` folds both key and query pinning running stats into `(k_proj_frozen, k_bias_frozen)` and
   `(q_proj_frozen, q_bias_frozen)`, yielding zero runtime pinning ops and unchanged KV-cache shapes.
4. **Lens read and interpret (`interpret`)**: collects unit firing rates, work shares, top key contexts, top driving
   query neurons per key unit via `B_h`, and top attention events in the frozen retrofitted model's own forward pass,
   then reads both key and query rows through `neuron_lens`'s S-lens and R-lens in the residual's metric.

## Boundaries

- Checked out beside a checkout of [neuron-lens](https://github.com/stdlogits/neuron-lens) (`../neuron-lens`). It
  depends on the `neuron_lens` package (`anatomy`, `arch`, `corpus`, `metric`, `paths`, `readout`, `rules`,
  `transport`, `weights`), never on `neuron-lens/scripts/`. Do not import other experiments or read their runtime
  artifacts.
- Single authoritative canonical sTGA (`DB`) path only — no legacy DGA (`--no-q-gate`), diagonal `S`, non-zero
  threshold (`-b`), or alternative ablation knobs. Keep `W_q`, `W_k`, `B_h`, `q_gain`, and `q_sink` as the retrofitted
  weights and one clean checkpoint schema (`runs/<model>/<run>/checkpoint.pt`).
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
  - `tga_retrofit/ica.py`: batched CUDA FastICA for keys and queries (IEEE FP32 projections with TF32 disabled, exact
    FP64 symmetric orthogonalization, active-head compaction).
  - `tga_retrofit/distill.py`: shared cross-layer compiled QK prep, automatic VRAM-resident layer grouping (all layers
    in VRAM on H100 80 GB, greedy VRAM-resident groups on 4090 24 GB, zero-alloc double-buffered pinned streaming
    fallback), and vocab-chunked FP32 end-to-end evaluation.
  - `tga_retrofit/optim.py`: static-shape compiled in-place `NorMuonH` (FP32 masters, BF16 working copies, Newton-Schulz,
    and spectral power iteration across `W_q`, `W_k`, and `B_h`) + batched `NAdam` with fused `q_gain >= 1e-4` clamp.
- One GPU process per GPU; on a shared machine a job you didn't start isn't yours to stop or run beside.
- Run `pytest` after edits to verify Q+K ICA absorption & invertibility (CPU + CUDA batched), Triton Flash-KL
  forward/backward numerical equivalence, Q/K pinning invariance, freeze equivalence, optimizer Hyperball contracts on
  `W_q`/`W_k`/`B_h`, and adapter accuracy.
