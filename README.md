# tga-retrofit-experiment

Retrofitting **Triply Gated Attention (TGA)** — NoPE plus pre-norm SiLU on both queries and keys (matching
`pretrain-experiment` condition `S`, alongside gated output channels) — into pretrained transformers so every QK
channel becomes a one-sided, legible unit (a query neuron). Built on [neuron-lens](https://github.com/stdlogits/neuron-lens).

*Status: standardized four-stage pipeline (`tga-retrofit`) ratified on **canonical TGA** (unpinned pre-norm Q SiLU with
`q_gain > 0` + pinned pre-norm K SiLU at **`b = 0.0`**, standard `logcosh` FastICA initialization, `NorMuonH` Hyperball
+ `NAdam` at **`lr = 0.03`**, `B = 16`, unclipped, under `pretrain-experiment`'s WSD+`rsqrt` extended-stable decay).
Key-only Doubly Gated Attention (DGA, condition `s`) stays available via `--no-q-gate`. Validated on
`allenai/olmicro-810m-base` (natively NoPE) and `Qwen/Qwen3.5-2B` (partial RoPE → NoPE). Full writeup, ablations, and
unit examples are in [docs/findings.md](docs/findings.md).*

## Results at a glance

All runs gate 100% of every target attention head's channels under NoPE, evaluated on held-out DCLM documents
(`32–64` e2e, `16` per-layer teacher-forced):

| model & run | recipe | untrained KL (Δloss) | frozen KL (Δloss) | gap closed | pass rate | work PR | unit cards |
|---|---|---:|---:|---:|---:|---:|---|
| **Olmicro-810M-base (canonical TGA)** | **§6 TGA (`S`, default): unpinned Q (`q_gain>0`) + pinned K, `b=0.0`, `lr=0.03`, 4k** | .087 (+.084) | **.0043 (+.0037)** | **96%** | **.50** | **23–25 / 128** | [cards](data/summary/cards_olmicro-810m-base_tga_unpinq_posqg_s4000_ref2k.md) |
| **Qwen3.5-2B (canonical TGA, NoPE)** | **§7 TGA (`S`, default): unpinned Q (`q_gain>0`) + pinned K, `b=0.0`, `lr=0.03`, 2k** | .248 (+.236) | **.0107 (+.0076)** | **97%** | **.50** | **45–51 / 256** | [cards](data/summary/cards_qwen3.5-2b_tga_canon_ica_s2k.md) |
| Olmicro-810M-base (key-only DGA) | §4 DGA (`s`, `--no-q-gate`): `b=0.0`, `NorMuonH` 4k `rsqrt` (32.8M tok) | .095 (+.089) | .0027 (+.0027) | 97% | .49 | 20–26 / 128 | [cards](data/summary/cards_olmicro-810m-base_r3_b0_s4k.md) |
| Qwen3.5-2B (key-only DGA, NoPE) | §5 DGA (`s`, `--no-q-gate`): `b=0.0`, `NorMuonH` 4k `rsqrt` (32.8M tok) | .189 (+.176) | .0077 (+.0042) | 98% | .51 | 43–57 / 256 | [cards](data/summary/cards_qwen3.5-2b_ica_b+0.0_s4000_ref2k.md) |
| Qwen3.5-2B (§1 post-norm baseline) | §1 post-norm explicit `W`, `b=+1`, Adam 1k (2M tok) | .254 (+.231) | .038 (+.034) | 85% | .13–.15 | 29–42 / 256 | — |

- **One-sided queries AND cleaner keys than key-only DGA:** canonical TGA turns `95–98%` of queries from two-sided
  near-Gaussian (`q_kurt ≈ 0.2`) into clean one-sided units (`99%` positive energy, `q_kurt ≈ 1.0–1.1`), improves
  `cos(k, q)` and top-10 ICA retention over DGA on both models, keeps **zero** key negative-lobe escapes (with lower
  key negative-lobe energy and half as many negatively-skewed keys on Qwen3.5-2B), and costs only `+0.0037` nats on
  Olmicro (`+0.0076` nats on Qwen3.5-2B at 2k).
- **Asymmetric pinning is essential:** leaving queries unpinned with `q_gain > 0` eliminates all `24/24` (Olmicro) and
  `12/12` (Qwen3.5-2B) complementary twin-key pairs forced by zero-mean query pinning, while keeping keys pinned at
  `b = 0.0` remains mandatory to block softmax's key shift-invariance escape.
- **Freezing moves nothing:** folding key `(pin_mean, pin_var, b)` into `(k_proj_frozen, k_bias_frozen)` preserves both
  local attention KL and end-to-end next-token KL to the fourth decimal place, yielding pure condition-`S` inference
  with zero runtime basis matrices or pinning ops.
- **Stage 1 `logcosh` FastICA remains the sharpest, most stable default:** ablating `ica` against `skew-ica`,
  `joint-ica`, `skew-joint-ica`, and `native` (§7) confirms that ICA outperforms `native` on kurtosis, PR, and
  cross-architecture stability, and holds sharper keys and far higher split-half stability (`0.65–0.75` vs. `0.24–0.44`
  on Qwen3.5-2B) than Q+K-balanced variants.
- **Nullspace sink recruitment:** in both models, dead covariance nullspace channels (`rank < head_dim`) completed
  orthogonally by Stage 1 ICA are recruited during distillation into dedicated document-start sinks and boundary
  recency units, leaving live ICA concept channels intact.

## Standardized pipeline

Every run follows one concrete four-stage pipeline (`tga-retrofit`, or `python -m tga_retrofit`):

1. **Cache (`tga-retrofit cache`)** — one batched BF16 forward pass of the frozen pretrained model writes each target
   attention layer's residual inputs `x` (memmapped binary files), shared RoPE tables, and extracted teacher `W_q`/`W_k`
   weights to `data/cache/<model>_T<seq_len>/`. Stages 1 and 3 read this cache directly without loading or running the
   full teacher model.
2. **ICA rotate (`tga-retrofit ica`)** — per `(layer, kv_head)`, fits symmetric `logcosh` FastICA in FP64 on the live
   covariance subspace of the full `head_dim` keys with exact invertible nullspace completion (`W @ Winv = I`), and
   orients each component by its skew so heavy tails sit on SiLU's pass side.
3. **NoPE + pre-norm Q+K SiLU + local distillation (`tga-retrofit distill`)** — absorbs `(W, Winv, s, tau)` directly
   into `W_k` and `W_q` at initialization, removes RoPE, calibrates per-head `HeadRMSNorm` `q_gain`, places pinned
   pre-norm SiLU + weightless RMSNorm on keys (`k = rms_normalize(silu(pin(W_k x) - b))`, ratified default `b = 0.0`)
   and unpinned pre-norm SiLU + `HeadRMSNorm` on queries (`q = rms_normalize(silu(W_q x - b)) * q_gain` with
   `q_gain > 0` projected after every step; pass `--no-q-gate` for key-only DGA). Trains only `(q_proj, k_proj, q_gain)`
   per attention layer locally on forward attention KL `KL(A_T || A_S)` (positions `t >= 16`) using packed-bucket
   `NorMuonH` (Hyperball retraction on `W_q`, `W_k`) + `NAdam` (on `q_gain`) at `lr = 0.03`, `batch_size = 16`, under
   `pretrain-experiment`'s WSD+`rsqrt` schedule (**2% linear warmup and `1/sqrt(t)` decay past 75% of fixed
   `--ref-steps`, composed with 25% `1 - sqrt(u)` cooldown to 0**). After training, `freeze()` folds the key pinning
   running stats and `b` into `(k_proj_frozen, k_bias_frozen)`.
4. **Lens read and interpret (`tga-retrofit interpret`)** — runs the frozen retrofitted model on held-out text to record
   firing rates, work shares, top key contexts, and top attention events (`⟦query⟧ → ⟪key⟫`), then reads every unit's
   key and query weight rows through `neuron-lens`'s S-lens and R-lens in the residual's metric, producing
   `reads.parquet` and unified human-readable unit cards (`cards.md`).

## Quickstart

Requires Python 3.12+ and a sibling checkout of `neuron-lens` (`../neuron-lens`) with its activation corpus
(`data/corpus/act-dclm.jsonl`):

```bash
uv pip install -e ../neuron-lens -e .
```

Run all four stages end to end (canonical TGA by default):

```bash
tga-retrofit pipeline --model allenai/olmicro-810m-base --steps 4000 --ref-steps 2000
```

Or stage by stage (reusing the teacher cache and ICA basis across sweeps):

```bash
tga-retrofit cache     --model allenai/olmicro-810m-base --n-calib 128 --n-train 4096
tga-retrofit ica       --model allenai/olmicro-810m-base
tga-retrofit distill   --model allenai/olmicro-810m-base --steps 4000 --ref-steps 2000              # TGA (S, default)
tga-retrofit distill   --model allenai/olmicro-810m-base --steps 4000 --ref-steps 2000 --no-q-gate # DGA (s, key-only)
tga-retrofit interpret --model allenai/olmicro-810m-base --name ica_b+0.0_s4000
```

Compare learned units between two checkpoints:

```bash
tga-retrofit align runs/<model>/<run_a>/checkpoint.pt runs/<model>/<run_b>/checkpoint.pt
```

## Layout

- `tga_retrofit/adapter.py`: model-general attention adapter built on `neuron_lens.anatomy`, `arch`, and `rules`
  (supports Qwen3.5, Qwen3, OLMo 3, Olmo Hybrid, Olmicro, Gemma 4, GPT-NeoX/Pythia).
- `tga_retrofit/cache.py`: single-pass BF16 memmapped teacher layer-input cache (`TeacherCache`).
- `tga_retrofit/ica.py`: fast live-subspace `logcosh` FastICA (hybrid MPS/FP64 on Apple silicon, native FP64 on CUDA)
  with exact invertible nullspace completion, plus optional `skew-ica`, `joint-ica`, `skew-joint-ica`, and control bases.
- `tga_retrofit/tga.py`: pre-norm SiLU TGA (`S`, default: unpinned Q SiLU + `q_gain > 0` + pinned K SiLU) and key-only
  DGA (`s`) module (`TGALayer`), ICA weight absorption, temperature calibration, and zero-overhead `freeze()` export.
- `tga_retrofit/optim.py`: packed-bucket `NorMuonH` (Hyperball) + `NAdam` stack (FP32 masters, BF16 working copies &
  Newton-Schulz, CUDA-compiled) and `pretrain-experiment` WSD+`rsqrt` schedule.
- `tga_retrofit/distill.py`: cached local attention KL distillation with async batch prefetching and batched BF16
  end-to-end evaluation.
- `tga_retrofit/interpret.py`: batched unit activation/event collector, S/R-lens weight readout, unified unit cards,
  and run alignment.
- `tga_retrofit/cli.py`: `tga-retrofit` CLI entry point.
- `data/summary/`: tracked compact reports, unit cards, and carried-over baseline summaries.
- `tests/`: portable mathematical contract tests (`pytest`).

## Credits

Standard Logits (`a9lim` and `treetowntree`). Code and docs are MIT.
