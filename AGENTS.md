# AGENTS.md

Notes for coding agents and contributors. [README.md](README.md) is the overview and
[docs/findings.md](docs/findings.md) records the measured results.

## What this is

A standalone experiment repository (`stdlogits/tga-retrofit-experiment`) for retrofitting Triply Gated Attention
(TGA: NoPE + unpinned pre-norm query SiLU with `q_gain > 0` + pinned pre-norm key SiLU, matching `pretrain-experiment`
condition `S`, alongside gated output channels) into pretrained transformers so every QK channel becomes a one-sided,
legible unit (a query neuron). Key-only Doubly Gated Attention (DGA, condition `s`) stays available via `--no-q-gate`.

The standardized four-stage pipeline (`tga-retrofit`, or `python -m tga_retrofit`):

1. **Teacher cache (`cache`)**: one batched BF16 forward pass of the frozen pretrained model writes each target
   attention layer's residual inputs `x`, shared RoPE tables, and extracted teacher `W_q`/`W_k` weights to
   `data/cache/<model>_T<seq_len>/`.
2. **ICA rotate (`ica`)**: per `(layer, kv_head)`, fits symmetric `logcosh` FastICA in the live covariance subspace of
   the full `head_dim` keys (exact invertible nullspace completion when rank-deficient), orients each component by its
   skew, and saves the rotation basis `W`, `Winv`, `mu`, `tau`, `s`. (`distill` also supports `--basis` ablations:
   `skew-ica`, `joint-ica`, `skew-joint-ica`, `native`, `rotated`, `whitened-random`, `ica-neg`.)
3. **NoPE + pre-norm Q+K SiLU + local distillation (`distill`)**: absorbs the ICA rotation directly into `W_k` and
   `W_q` at initialization, removes RoPE (NoPE), places pinned pre-norm SiLU on keys (`k = rms_normalize(silu(pin(W_k x)
   - b))`, ratified default `b = 0.0`) and unpinned pre-norm SiLU on queries (`q = rms_normalize(silu(W_q x - b)) *
   q_gain` with `q_gain > 0` projected after every step; `--no-q-gate` switches to linear `HeadRMSNorm` queries for
   key-only DGA). Trains each attention layer locally against the teacher's attention probabilities `KL(A_T || A_S)` with
   `NorMuonH` (Hyperball on `W_q`, `W_k`) + `NAdam` (on `q_gain`) at `lr = 0.03`, `batch_size = 16`, under the
   `pretrain-experiment` WSD+`rsqrt` schedule (2% warmup and `1/sqrt(t)` decay past 75% of `--ref-steps`, plus 25%
   `1 - sqrt(u)` cooldown to 0), using cached teacher inputs. After distillation, `freeze()` folds the key pinning
   running stats and threshold `b` into `k_proj_frozen` + `k_bias_frozen`, yielding pure condition-`S`/`s` inference
   with no extra basis matrices or runtime pinning ops.
4. **Lens read and interpret (`interpret`)**: collects unit firing rates, work shares, top key contexts, and top
   attention events in the frozen retrofitted model's own forward pass, then reads every unit's key and query rows
   directly through `neuron_lens`'s S-lens and R-lens in the residual's metric.

## Boundaries

- Checked out beside a checkout of [neuron-lens](https://github.com/stdlogits/neuron-lens) (`../neuron-lens`). It
  depends on the `neuron_lens` package (`anatomy`, `arch`, `corpus`, `metric`, `paths`, `readout`, `rules`,
  `transport`, `weights`), never on `neuron-lens/scripts/`. Do not import other experiments or read their runtime
  artifacts.
- One authoritative canonical path for TGA (default, `S`: unpinned Q SiLU with `q_gain > 0` + pinned K SiLU) with
  key-only DGA (`s`, `--no-q-gate`) as the comparison opt-out, both with absorbed ICA rotation and NoPE. Keep `W_q`,
  `W_k`, and `q_gain` as the retrofitted weights; keep one clean checkpoint schema (`runs/<model>/<run>/checkpoint.pt`).
- Compact summaries live in `data/summary/`; caches (`data/cache/`), ICA artifacts (`data/ica/`), and run checkpoints
  (`runs/`) remain untracked.
- **Privacy:** This repository is private by default. Making it public or pushing to a public remote requires a9's
  explicit approval.
- README, docs, and comments name people only by credit handles, with no hosts, machines, or local paths.

## Runtime

- Install editable into the shared `~/.venv`: `uv pip install -e ../neuron-lens -e .`
- Runs on Apple silicon (MPS) and CUDA (4090, Hopper). Teacher caching and forward passes run in BF16 (configurable via
  `--dtype`); optimizer masters, pinning statistics, RMSNorms, attention log-softmax, and KL run in FP32.
- On CUDA, `NorMuonH` compiles its batched Newton-Schulz step and uses BF16 working precision for Newton-Schulz and
  momentum storage; local distillation compiles the layer attention KL step.
- One GPU process per GPU; on a shared machine a job you didn't start isn't yours to stop or run beside.
- Run `pytest` after edits to verify ICA invertibility, pinning invariance, freeze equivalence, optimizer Hyperball
  contracts, and adapter accuracy.
