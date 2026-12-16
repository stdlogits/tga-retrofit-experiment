# dga-retrofit-experiment

Retrofitting **Doubly Gated Attention (DGA)** — NoPE plus a pre-norm key SiLU (matching `pretrain-experiment` condition
`s`, alongside gated output channels) — into pretrained transformers so every QK channel becomes a legible unit (a query
neuron). Built on [neuron-lens](https://github.com/stdlogits/neuron-lens).

The baseline exploratory findings and measured results live in [docs/findings.md](docs/findings.md).

## Standardized pipeline

Every run follows one concrete four-stage pipeline (`dga-retrofit`, or `python -m dga_retrofit`):

1. **Cache (`dga-retrofit cache`)** — one batched BF16 forward pass of the frozen pretrained model writes each target
   attention layer's residual inputs `x`, shared RoPE tables, and extracted teacher `W_q`/`W_k` weights to
   `data/cache/<model>_T<seq_len>/` (memmapped binary files, reused across every experiment).
2. **ICA rotate (`dga-retrofit ica`)** — per `(layer, kv_head)`, fits symmetric logcosh FastICA in FP64 on the live
   covariance subspace of the full `head_dim` keys with exact invertible nullspace completion (`W @ Winv = I`), and
   orients each component by its skew so heavy tails sit on SiLU's pass side.
3. **NoPE + pre-norm key SiLU + local distillation (`dga-retrofit distill`)** — absorbs `(W, Winv, s, tau)` directly
   into `W_k` and `W_q` at initialization, removes RoPE (NoPE), puts a pinned pre-norm SiLU on keys
   (`k = rms_normalize(silu(pin(W_k x) - b))`) and per-head `HeadRMSNorm` on queries, and distills each attention layer
   locally on `KL(A_T || A_S)` against the original attention probabilities using `NorMuonH` (Hyperball retraction on
   `W_q`, `W_k`) + `NAdam` (on `q_gain`). After training, `freeze()` folds the pinned running statistics and threshold
   `b` into `(k_proj_frozen, k_bias_frozen)` for pure condition-`s` inference with zero runtime basis overhead.
4. **Lens read and interpret (`dga-retrofit interpret`)** — runs the frozen retrofitted model on held-out text to record
   firing rates, work shares, top key contexts, and top attention events (`⟦query⟧ → ⟪key⟫`), then reads every unit's
   key and query weight rows through `neuron-lens`'s S-lens and R-lens in the residual's metric, producing
   `reads.parquet` and unified human-readable unit cards (`cards.md`).

## Quickstart

Requires Python 3.12+ and a sibling checkout of `neuron-lens` (`../neuron-lens`) with its activation corpus
(`data/corpus/act-dclm.jsonl`):

```bash
uv pip install -e ../neuron-lens -e .
```

Run the full four-stage pipeline on `Qwen/Qwen3.5-2B` (default):

```bash
dga-retrofit pipeline --model Qwen/Qwen3.5-2B --steps 1000
```

Or run stages individually (so the teacher cache and ICA basis are reused across threshold/optimizer/basis sweeps):

```bash
dga-retrofit cache     --model Qwen/Qwen3.5-2B --n-calib 128 --n-train 4096
dga-retrofit ica       --model Qwen/Qwen3.5-2B
dga-retrofit distill   --model Qwen/Qwen3.5-2B --basis ica -b 1.0 --optimizer normuonh --lr 3e-2 --steps 1000
dga-retrofit interpret --model Qwen/Qwen3.5-2B --name ica_b+1.0_pin_normuonh_s1000
```

On `Qwen/Qwen3.5-2B` (6 full-attention layers, all 256 dims gated, RoPE → NoPE, `b = +1.0`), a 1000-step frozen
pre-norm SiLU retrofit reaches **KL 0.0321 (Δloss +0.0255 nats)** vs. 0.2611 (+0.2451) untrained — improving on the
exploratory post-norm NoPE baseline (+0.034 nats) with zero runtime basis overhead — in ~2 minutes of local distillation
on Apple silicon. On `allenai/olmicro-810m-base` (3 natively NoPE gated attention layers, 4,096 unique training docs,
8,000 steps × batch 8 = 32.8M tokens under the 2% / 73% / 25% $1-\sqrt{t}$ WSD schedule), the frozen pre-norm SiLU
retrofit closes **93.8%** of the untrained gap to **KL 0.0075 (Δloss +0.0065 nats)** with crisp S/R-lens and
in-context query neurons.

Compare learned units between two runs:

```bash
dga-retrofit align runs/qwen3.5-2b/<run_a>/checkpoint.pt runs/qwen3.5-2b/<run_b>/checkpoint.pt
```

## Layout

- `dga_retrofit/adapter.py`: model-general attention adapter built on `neuron_lens.anatomy`, `arch`, and `rules`
  (supports Qwen3.5, Qwen3, OLMo 3, Olmo Hybrid, Olmicro, Gemma 4, GPT-NeoX/Pythia).
- `dga_retrofit/cache.py`: single-pass BF16 memmapped teacher layer-input cache (`TeacherCache`).
- `dga_retrofit/ica.py`: fast FP64 live-subspace FastICA with exact invertible completion and control bases.
- `dga_retrofit/dga.py`: pre-norm SiLU DGA module (`DGALayer`), ICA weight absorption, temperature calibration, and
  zero-overhead `freeze()` export.
- `dga_retrofit/optim.py`: packed-bucket `NorMuonH` (Hyperball) + `NAdam` stack (FP32 masters, BF16 working copies,
  CUDA-compiled Newton-Schulz) plus FP32-master `AdamW`.
- `dga_retrofit/distill.py`: cached local attention KL distillation and batched BF16 end-to-end evaluation.
- `dga_retrofit/interpret.py`: batched unit activation/event collector, S/R-lens weight readout, unified unit cards,
  and run alignment.
- `dga_retrofit/cli.py`: `dga-retrofit` CLI entry point.
- `data/summary/`: tracked compact reports and carried-over baseline summaries.
- `tests/`: portable mathematical contract tests (`pytest`).

## Credits

Standard Logits (`a9lim` and `treetowntree`). Code and docs are MIT.
