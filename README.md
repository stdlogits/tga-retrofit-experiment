# dga-retrofit-experiment

Retrofitting **Doubly Gated Attention (DGA)** — NoPE plus a pre-norm key SiLU (matching `pretrain-experiment` condition
`s`, alongside gated output channels) — and **Triply Gated Attention (TGA)** (`--q-gate`, condition `S`, adding an
unpinned pre-norm query SiLU with `q_gain > 0`) into pretrained transformers so every QK channel becomes a legible unit
(a query neuron). Built on [neuron-lens](https://github.com/stdlogits/neuron-lens).

*Status: standardized four-stage pipeline ratified at **`b = 0.0`**, standard `logcosh` FastICA initialization,
`NorMuonH` (Hyperball) + `NAdam` (`lr = 0.03`, `B = 16`, unclipped), and `pretrain-experiment` WSD+`rsqrt`
extended-stable decay — with canonical TGA (`--q-gate`: unpinned Q SiLU with `q_gain > 0` + pinned K SiLU) using the
exact same hyperparameters. Validated on `Qwen/Qwen3.5-2B` (partial RoPE → NoPE) and `allenai/olmicro-810m-base`
(natively NoPE, through 32k steps / 262M tokens, a `b = -3..+2` threshold frontier, and a 5-basis Stage 1 ablation). Full
writeup and unit examples are in [docs/findings.md](docs/findings.md).*

## Results at a glance

All runs gate 100% of every target attention head's channels under NoPE, evaluated on held-out DCLM documents
(`32–64` e2e, `16` per-layer teacher-forced):

| model & run | recipe | untrained KL (Δloss) | frozen KL (Δloss) | gap closed | pass rate | work PR | unit cards |
|---|---|---:|---:|---:|---:|---:|---|
| Qwen3.5-2B (6 full-attn, RoPE→NoPE) | §1 baseline: post-norm explicit `W`, `b=+1`, Adam 1k | .254 (+.231) | .038 (+.034) | 85% | .13–.15 | 29–42 / 256 | — |
| Qwen3.5-2B (6 full-attn, RoPE→NoPE) | §2 pre-norm SiLU, `b=+1`, `NorMuonH` 1k (2M tok) | .261 (+.245) | .032 (+.026) | 90% | .15 | 35–44 / 256 | [cards](data/summary/cards_qwen3.5-2b_ica_b+1.0_pin_normuonh_s1000.md) |
| **Qwen3.5-2B (ratified `b=0`, NoPE)** | **§5 pre-norm SiLU, `b=0.0`, `NorMuonH` 4k `rsqrt` (32.8M tok)** | .189 (+.176) | **.0077 (+.0042)** | **98%** | **.51** | **43–57 / 256** | [cards](data/summary/cards_qwen3.5-2b_ica_b+0.0_s4000_ref2k.md) |
| Qwen3.5-2B (TGA `--q-gate`, `b=0`, NoPE) | §7 canonical TGA: unpinned Q SiLU (`q_gain>0`) + pinned K SiLU, `lr=0.03`, 2k | .248 (+.236) | .0107 (+.0076) | 97% | .50 | 45–51 / 256 | [cards](data/summary/cards_qwen3.5-2b_tga_canon_ica_s2k.md) |
| Olmicro-810M-base (3 full-attn, NoPE) | §3–4 pre-norm SiLU, `b=+1`, `NorMuonH` 32k `rsqrt` (262M tok) | .112 (+.110) | .0066 (+.0052) | 95% | .14 | 21–25 / 128 | [cards](data/summary/cards_olmicro-810m-base_r2_s32k_ref2k_lr5e2_rsqrt.md) |
| **Olmicro-810M-base (ratified `b=0`)** | **§4 pre-norm SiLU, `b=0.0`, `NorMuonH` 4k `rsqrt` (32.8M tok)** | .095 (+.089) | **.0027 (+.0027)** | **97%** | **.49** | **20–26 / 128** | [cards](data/summary/cards_olmicro-810m-base_r3_b0_s4k.md) |
| Olmicro-810M-base (TGA `--q-gate`, `b=0`) | §6 canonical TGA: unpinned Q SiLU (`q_gain>0`) + pinned K SiLU, `lr=0.03`, 4k | .087 (+.084) | .0043 (+.0037) | 96% | .50 | 23–25 / 128 | [cards](data/summary/cards_olmicro-810m-base_tga_unpinq_posqg_s4000_ref2k.md) |

- **Freezing moves nothing:** folding `(pin_mean, pin_var, b)` into `(k_proj_frozen, k_bias_frozen)` preserves both
  local attention KL and end-to-end next-token KL to the fourth decimal place, yielding pure condition-`s`/`S` inference
  with zero runtime basis matrices or pinning ops.
- **Canonical TGA (`--q-gate`, condition `S`) makes queries one-sided (`99%` positive energy) without twin-key collapse:**
  leaving queries unpinned while enforcing `q_gain > 0` (and keeping keys pinned, which remains mandatory to block the
  softmax shift escape) eliminates all `24/24` (Olmicro) and `12/12` (Qwen3.5-2B) complementary twin-key pairs caused by
  zero-mean query pinning, nearly halving TGA's end-to-end KL (`0.0079 → 0.0043` on Olmicro; `0.0136 → 0.0107` on
  Qwen3.5-2B in half the steps).
- **Stage 1 `logcosh` FastICA remains the sharpest, most stable default across models:** ablating `ica` against
  `skew-ica`, `joint-ica`, `skew-joint-ica`, and `native` (§7) confirms that ICA outperforms `native` on key/query
  kurtosis, PR, and cross-architecture stability even at 4k `NorMuonH` `b = 0.0`, and retains sharper keys and higher
  split-half stability (`0.65–0.75` vs. `0.24–0.44` on Qwen3.5-2B) than Q+K-balanced variants.
- **Readable units & nullspace sink recruitment:** retrofitted units read cleanly across S-lens, R-lens, and in-context
  events in both models, while rank-deficient nullspace channels (`rank < head_dim`) completed orthogonally by Stage 1
  ICA are recruited during distillation into dedicated document-start sinks (`Qwen3.5-2B L15 kv1 c253`; `Olmicro-810M
  L4 kv1 c127`) and boundary recency units, leaving live ICA concept channels intact.

## Standardized pipeline

Every run follows one concrete four-stage pipeline (`dga-retrofit`, or `python -m dga_retrofit`):

1. **Cache (`dga-retrofit cache`)** — one batched BF16 forward pass of the frozen pretrained model writes each target
   attention layer's residual inputs `x` (memmapped binary files), shared RoPE tables, and extracted teacher `W_q`/`W_k`
   weights to `data/cache/<model>_T<seq_len>/`. Stages 1 and 3 read this cache directly without loading or running the
   full teacher model.
2. **ICA rotate (`dga-retrofit ica`)** — per `(layer, kv_head)`, fits symmetric `logcosh` FastICA in FP64 on the live
   covariance subspace of the full `head_dim` keys with exact invertible nullspace completion (`W @ Winv = I`), and
   orients each component by its skew so heavy tails sit on SiLU's pass side.
3. **NoPE + pre-norm SiLU + local distillation (`dga-retrofit distill`)** — absorbs `(W, Winv, s, tau)` directly into
   `W_k` and `W_q` at initialization, removes RoPE, calibrates per-head `HeadRMSNorm` `q_gain`, places a pinned pre-norm
   SiLU + weightless RMSNorm on keys (`k = rms_normalize(silu(pin(W_k x) - b))`, ratified default `b = 0.0`), and
   optionally (`--q-gate`, canonical TGA) adds an unpinned pre-norm SiLU on queries (`q = rms_normalize(silu(W_q x - b))
   * q_gain` with `q_gain > 0`). Trains only `(q_proj, k_proj, q_gain)` per attention layer locally on forward attention
   KL `KL(A_T || A_S)` (positions `t >= 16`) using packed-bucket `NorMuonH` (Hyperball retraction on `W_q`, `W_k`) +
   `NAdam` (on `q_gain`) at `lr = 0.03`, `batch_size = 16`, under the `pretrain-experiment` WSD+`rsqrt` schedule (**2%
   linear warmup and `1/sqrt(t)` decay past 75% of fixed `--ref-steps`, composed with 25% `1 - sqrt(u)` cooldown to 0**).
   After training, `freeze()` folds the key pinning running stats and `b` into `(k_proj_frozen, k_bias_frozen)`.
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

Run all four stages end to end (add `--q-gate` for canonical TGA):

```bash
dga-retrofit pipeline --model allenai/olmicro-810m-base --steps 4000 --ref-steps 2000
```

Or stage by stage (reusing the teacher cache and ICA basis across sweeps):

```bash
dga-retrofit cache     --model allenai/olmicro-810m-base --n-calib 128 --n-train 4096
dga-retrofit ica       --model allenai/olmicro-810m-base
dga-retrofit distill   --model allenai/olmicro-810m-base --steps 4000 --ref-steps 2000           # DGA (s)
dga-retrofit distill   --model allenai/olmicro-810m-base --steps 4000 --ref-steps 2000 --q-gate  # TGA (S)
dga-retrofit interpret --model allenai/olmicro-810m-base --name ica_b+0.0_s4000
```

Compare learned units between two checkpoints:

```bash
dga-retrofit align runs/<model>/<run_a>/checkpoint.pt runs/<model>/<run_b>/checkpoint.pt
```

## Layout

- `dga_retrofit/adapter.py`: model-general attention adapter built on `neuron_lens.anatomy`, `arch`, and `rules`
  (supports Qwen3.5, Qwen3, OLMo 3, Olmo Hybrid, Olmicro, Gemma 4, GPT-NeoX/Pythia).
- `dga_retrofit/cache.py`: single-pass BF16 memmapped teacher layer-input cache (`TeacherCache`).
- `dga_retrofit/ica.py`: fast live-subspace `logcosh` FastICA (hybrid MPS/FP64 on Apple silicon, native FP64 on CUDA)
  with exact invertible nullspace completion, plus optional `skew-ica`, `joint-ica`, `skew-joint-ica`, and control bases.
- `dga_retrofit/dga.py`: pre-norm SiLU DGA (`s`) and canonical TGA (`S`, `--q-gate`: unpinned Q SiLU + `q_gain > 0`)
  module (`DGALayer`), ICA weight absorption, temperature calibration, and zero-overhead `freeze()` export.
- `dga_retrofit/optim.py`: packed-bucket `NorMuonH` (Hyperball) + `NAdam` stack (FP32 masters, BF16 working copies &
  Newton-Schulz, CUDA-compiled) and `pretrain-experiment` WSD+`rsqrt` schedule.
- `dga_retrofit/distill.py`: cached local attention KL distillation with async batch prefetching and batched BF16
  end-to-end evaluation.
- `dga_retrofit/interpret.py`: batched unit activation/event collector, S/R-lens weight readout, unified unit cards,
  and run alignment.
- `dga_retrofit/cli.py`: `dga-retrofit` CLI entry point.
- `data/summary/`: tracked compact reports, unit cards, and carried-over baseline summaries.
- `tests/`: portable mathematical contract tests (`pytest`).

## Credits

Standard Logits (`a9lim` and `treetowntree`). Code and docs are MIT.
