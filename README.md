# tga-retrofit-experiment

Retrofitting **Triply Gated Attention (TGA)** — NoPE plus pre-norm SiLU on both queries and keys (matching
`pretrain-experiment` condition `S`, alongside gated output channels) — into pretrained transformers so every QK
channel becomes a one-sided, legible unit (a query neuron). Built on [neuron-lens](https://github.com/stdlogits/neuron-lens).

*Status: streamlined, CUDA-optimized four-stage pipeline (`tga-retrofit`) focused solely on the ratified **canonical
TGA** recipe — live-subspace `logcosh` FastICA initialization absorbed into `W_q`/`W_k`, NoPE, unpinned pre-norm Q SiLU
with `q_gain > 0` + pinned pre-norm K SiLU, and local attention-KL distillation with `NorMuonH` (Hyperball) + `NAdam`
under WSD+`rsqrt`. Validated on `allenai/olmicro-810m-base` (natively NoPE) and `Qwen/Qwen3.5-2B` (partial RoPE → NoPE).
Full experimental record and ablations are in [docs/findings.md](docs/findings.md).*

## Results at a glance

All runs gate 100% of every target attention head's channels under NoPE, evaluated on held-out DCLM documents (`64` e2e,
`16` per-layer teacher-forced):

| model | steps (tokens) | untrained KL (Δloss) | frozen KL (Δloss) | gap closed | pass rate | key PR | work PR | unit cards |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **Olmicro-810M-base** *(native NoPE, 3 attn layers)* | 4k (32.8M) | .087 (+.084) | **.0043 (+.0037)** | **96%** | **.50** | **17–18 / 128** | **23–25 / 128** | [cards](data/summary/cards_olmicro-810m-base_tga_s4000.md) |
| **Qwen3.5-2B** *(partial RoPE → NoPE, 6 attn layers)* | 2k (16.4M) | .248 (+.236) | **.0107 (+.0076)** | **97%** | **.50** | **28–34 / 256** | **45–51 / 256** | [cards](data/summary/cards_qwen3.5-2b_tga_s2000.md) |

- **One-sided queries and keys at ~0.004–0.008 nats:** turns `95–98%` of queries from two-sided near-Gaussian
  (`q_kurt ≈ 0.2`) into clean one-sided units (`99%` positive energy, `q_kurt ≈ 1.0–1.1`), keeps **zero** key
  negative-lobe escapes, and closes `96–97%` of the untrained NoPE+gating gap.
- **Asymmetric pinning is essential:** leaving queries unpinned with strictly positive `q_gain > 0` eliminates all
  `24/24` (Olmicro) and `12/12` (Qwen3.5-2B) complementary twin-key pairs forced by zero-mean query pinning, while
  pinning keys during distillation remains mandatory to block softmax's key shift-invariance escape.
- **Zero-overhead frozen inference:** `freeze()` folds key `(pin_mean, pin_var)` directly into `(k_proj_frozen,
  k_bias_frozen)`, preserving both local attention KL and end-to-end next-token KL to 4 decimal places with no runtime
  basis matrices, RoPE, or pinning ops.
- **Nullspace sink recruitment:** dead covariance nullspace channels (`rank < head_dim`) completed orthogonally by
  Stage 1 FastICA are recruited during distillation into dedicated document-start sinks and boundary recency units,
  leaving live ICA concept channels intact.

## Pipeline

Every run executes one canonical four-stage pipeline (`tga-retrofit`, or `python -m tga_retrofit`):

1. **Cache (`tga-retrofit cache`)** — one batched BF16 forward pass of the frozen base decoder stack (skipping
   `lm_head`) writes each target attention layer's residual inputs `x` (memmapped binary files), shared RoPE tables,
   and extracted teacher `W_q`/`W_k` weights to `data/cache/<model>_T<seq_len>/`.
2. **ICA rotate (`tga-retrofit ica`)** — per `(layer, kv_head)`, fits symmetric `logcosh` FastICA on the live
   covariance subspace of the full `head_dim` keys with exact invertible nullspace completion (`W @ Winv = I` to
   `< 1e-12`), and orients each component by its skew so heavy tails sit on SiLU's pass side.
3. **NoPE + pre-norm Q+K SiLU + local distillation (`tga-retrofit distill`)** — absorbs `(W, Winv, s, tau)` directly
   into `W_k` and `W_q`, removes RoPE, calibrates per-head `q_gain`, and places pinned pre-norm SiLU + weightless
   RMSNorm on keys (`k = rms_normalize(silu(pin(W_k x)))`) and unpinned pre-norm SiLU + `HeadRMSNorm` on queries
   (`q = rms_normalize(silu(W_q x)) * q_gain` with `q_gain >= 1e-4` fused into the optimizer step). Trains only
   `(q_proj, k_proj, q_gain)` per attention layer locally on forward attention KL `KL(A_T || A_S)` (positions `t >= 16`)
   with packed-bucket `NorMuonH` (Hyperball retraction) + `NAdam` (`lr = 0.03`, `B = 16`, WSD+`rsqrt`: 2% linear warmup
   and `1/sqrt(t)` decay past 75% of `--ref-steps`, composed with 25% `1 - sqrt(u)` cooldown to 0), then exports
   `freeze()` weights.
4. **Lens read and interpret (`tga-retrofit interpret`)** — runs the frozen retrofitted model on held-out text to record
   firing rates, work shares, top key contexts, and top attention events (`⟦query⟧ → ⟪key⟫`), then reads every unit's
   key and query weight rows through `neuron-lens`'s S-lens and R-lens in the residual's metric, producing
   `reads.parquet` and unified unit cards (`cards.md`).

## CUDA performance (RTX 4090 & H100)

The pipeline is engineered for Ada (RTX 4090, SM 8.9) and Hopper (H100, SM 9.0) GPUs:

- **Triton fused causal Flash-Attention-KL (`tga_retrofit/kernels.py`):** computes exact FP32 online-softmax KL and
  analytical `(dQ_S, dK_S)` directly in SRAM without materializing `[B, H, T, T]` logits or probabilities in HBM,
  skipping the causal upper triangle (2× fewer FLOPs; `1.13 ms/layer` on Olmicro `HD=128`, `1.35 ms/layer` on
  Qwen3.5-2B `HD=256` on RTX 4090).
- **Automatic VRAM-resident layer grouping:** caches all training layers directly in VRAM (all layers simultaneously on
  H100 80 GB, or greedy VRAM-resident layer groups on 4090 24 GB) with zero PCIe transfer during training, automatically
  falling back to zero-allocation double-buffered pinned host streaming for oversized caches.
- **Batched CUDA FastICA & compiled `NorMuonH`/`NAdam`:** runs Stage 1 FastICA in batched IEEE FP32 projections with
  exact FP64 orthogonalization and active-head compaction (`13.8s` for all 24 Olmicro KV heads, `20.7s` for all 12
  Qwen3.5-2B KV heads on RTX 4090), and compiles static-shape in-place `NorMuonH` + batched `NAdam` with fused
  `q_gain > 0` projection and shared cross-layer QK prep.
- **Measured RTX 4090 steady-state distillation (`B = 16, T = 512`):** `10.8 ms/step` across Olmicro-810M's 3 attention
  layers (~43s for 2k steps including compile & preload; ~2.9× faster than unoptimized PyTorch) and `33.0 ms/step`
  across Qwen3.5-2B's 6 attention layers (~66s GPU compute for 2k steps; 2.4–10× faster).

## Quickstart

Requires Python 3.12+, PyTorch with CUDA + Triton (or MPS/CPU fallback), and a sibling checkout of
[neuron-lens](https://github.com/stdlogits/neuron-lens) (`../neuron-lens`) with its activation corpus
(`data/corpus/act-dclm.jsonl`):

```bash
uv pip install -e ../neuron-lens -e .
```

Run all four stages end to end:

```bash
tga-retrofit pipeline --model allenai/olmicro-810m-base --steps 4000 --ref-steps 2000
```

Or stage by stage (reusing the teacher cache and ICA basis):

```bash
tga-retrofit cache     --model allenai/olmicro-810m-base --n-calib 128 --n-train 4096
tga-retrofit ica       --model allenai/olmicro-810m-base
tga-retrofit distill   --model allenai/olmicro-810m-base --steps 4000 --ref-steps 2000
tga-retrofit interpret --model allenai/olmicro-810m-base --name tga_s4000
```

Compare learned units between two checkpoints:

```bash
tga-retrofit align runs/<model>/<run_a>/checkpoint.pt runs/<model>/<run_b>/checkpoint.pt
```

## Layout

- `tga_retrofit/adapter.py`: model-general attention adapter built on `neuron_lens.anatomy`, `arch`, and `rules`
  (supports Qwen3.5, Qwen3, OLMo 3, Olmo Hybrid, Olmicro, Gemma 4, GPT-NeoX/Pythia).
- `tga_retrofit/cache.py`: single-pass BF16 memmapped teacher layer-input cache (`TeacherCache`, skipping `lm_head`)
  with double-buffered pinned DMA GPU preloading and zero-alloc async streaming.
- `tga_retrofit/ica.py`: live-subspace `logcosh` FastICA (batched CUDA IEEE-FP32/FP64 with active-head compaction) and
  exact invertible nullspace completion.
- `tga_retrofit/tga.py`: canonical pre-norm SiLU TGA layer (`TGALayer`), ICA weight absorption, temperature calibration,
  and zero-overhead `freeze()` export.
- `tga_retrofit/kernels.py`: Triton fused causal Flash-Attention-KL forward + analytical `(dQ_S, dK_S)` backward kernels
  tuned for Ada (SM 8.9) and Hopper (SM 9.0).
- `tga_retrofit/optim.py`: static-shape compiled `NorMuonH` (Hyperball) + batched `NAdam` (with fused `q_gain > 0`
  projection) and `pretrain-experiment` WSD+`rsqrt` schedule.
- `tga_retrofit/distill.py`: VRAM-grouped local attention-KL distillation with shared compiled QK prep and
  vocab-chunked end-to-end evaluation.
- `tga_retrofit/interpret.py`: batched unit activation/event collector, S/R-lens weight readout, unified unit cards,
  and run alignment.
- `tga_retrofit/cli.py`: `tga-retrofit` CLI entry point.
- `data/summary/`: tracked canonical ICA summaries, distillation reports, and unit cards.
- `tests/`: mathematical contract, CUDA batched FastICA, and Triton Flash-KL equivalence tests (`pytest`).

## Credits

Standard Logits (`a9lim` and `treetowntree`). Code and docs are MIT.
