# tga-retrofit-experiment

Retrofitting **Split Triply Gated Attention (sTGA, `pretrain-experiment` condition `DB`)** — NoPE plus pinned pre-norm
SiLU on both queries and keys, per-head Hyperball bilinear QK routing `B_h`, and a per-head static query bias `b_sink`,
initialized from separate Q-ICA and K-ICA bases — into pretrained transformers so query neurons and key neurons each
form clean, one-sided, 50%-sparse dictionaries coupled through an explicit routing table. Built on
[neuron-lens](https://github.com/stdlogits/neuron-lens).

*Status: streamlined, CUDA-optimized four-stage pipeline (`tga-retrofit`) focused solely on the ratified **canonical
sTGA (`DB`)** recipe — separate live-subspace `logcosh` FastICA on queries and keys absorbed into `W_q`, `W_k`,
Hyperball `B_h`, and `b_sink`, NoPE, pinned pre-norm SiLU on both Q (`q_gain > 0`) and K, and local attention-KL
distillation with `NorMuonH` (Hyperball) + `NAdam` under WSD+`rsqrt`. Validated on `allenai/olmicro-810m-base`
(natively NoPE, `G = 2`) and `Qwen/Qwen3.5-2B` (partial RoPE → NoPE, `G = 4`). Full experimental record and ablations
(including earlier DGA `s`, diagonal TGA `S`, pole-split, and sTGA escape ablations) are in
[docs/findings.md](docs/findings.md).*

## Results at a glance

All runs gate 100% of every target attention head's channels on both Q and K under NoPE, evaluated on held-out DCLM
documents (`64` e2e, `16–32` per-layer teacher-forced):

| model | steps (tokens) | untrained KL (Δloss) | frozen KL (Δloss) | gap closed | q / k rate | q / k kurt | q / k PR | twins | cards |
|---|---:|---:|---:|---:|---|---|---|---|---|
| **Olmicro-810M-base** *(native NoPE, 3 attn layers)* | 4k (32.8M) | .122 (+.119) | **.0056 (+.0056)** | **95%** | **.52 / .49** | **3.02 / 3.87** | **18 / 17** | **0/24** | [cards](data/summary/cards_olmicro-810m-base_stga_qkica_pinq_sink_s4000.md) |
| **Qwen3.5-2B** *(partial RoPE → NoPE, 6 attn layers)* | 2k (16.4M) | .253 (+.232) | **.0109 (+.0092)** | **96%** | **.52 / .50** | **3.53 / 4.37** | **29 / 30** | **0/12** | [cards](data/summary/cards_qwen3.5-2b_stga_qkica_pinq_sink_s2000.md) |

- **Symmetric 50%-sparse queries and keys:** puts queries on the exact same one-sided, heavy-tailed footing as keys
  (`q_kurt = 3.0–3.5`, `q_PR` matching `k_PR`, `94%` positive energy on both sides) while eliminating `q_gain` blowups
  (`max = 3.3–6.3` vs. `21.8–25.8` in diagonal `S`) and twin-key pairs (`0/24`, `0/12`).
- **Both query pinning and `b_sink` are essential:** leaving `q` unpinned with signed `B_h` triggers a query
  linearization escape (`q_rate = 0.94–0.98`, `q_kurt = 0.46–0.65`), while pinning `q` without `b_sink` forces `B_h`
  to amplify `E[u]` 3× and lean on Q's SiLU negative lobe (`lobe-cut Q KL = 0.849`). Adding `b_sink` gives the
  non-gauge query mean `μ_Q` a dedicated per-head vector (`~30–35%` of routed query energy, zero KV-cache cost) and
  closes both escapes (`lobe-cut Q KL = 0.119–0.127`).
- **Zero-overhead frozen inference & unchanged KV cache:** `freeze()` folds both key and query pinning running stats
  directly into `(k_proj, k_bias_frozen)` and `(q_proj, q_bias_frozen)`, preserving both local attention KL and
  end-to-end next-token KL to 4 decimal places with no runtime pinning ops and standard SDPA/KV-cache shapes.
- **Explicit signed Q→K routing:** learned `B_h` is sparse many-to-many with `~48–49%` of bilinear work carried by
  negative (`B_h < 0`) repulsive edges, while separate Q-ICA and K-ICA initialization gives exact teacher linear logits
  at step 0.

## Pipeline

Every run executes one canonical four-stage pipeline (`tga-retrofit`, or `python -m tga_retrofit`):

1. **Cache (`tga-retrofit cache`)** — one batched BF16 forward pass of the frozen base decoder stack (skipping
   `lm_head`) writes each target attention layer's residual inputs `x` (memmapped binary files), shared RoPE tables,
   and extracted teacher `W_q`/`W_k` weights to `data/cache/<model>_T<seq_len>/`.
2. **ICA rotate (`tga-retrofit ica`)** — fits full-head live-subspace `logcosh` FastICA separately per `(layer,
   kv_head)` on post-norm keys (`data/ica/<model>_T<seq_len>.pt`) and per `(layer, q_head)` on post-norm queries
   (`data/ica/<model>_T<seq_len>_q.pt`), with exact invertible nullspace completion (`W @ Winv = I` to `< 1e-12`) and
   skew orientation so heavy tails sit on SiLU's pass side.
3. **NoPE + canonical sTGA (`DB`) + local distillation (`tga-retrofit distill`)** — absorbs separate Q-ICA and K-ICA
   bases into `W_q`, `W_k`, Hyperball `B_h` (rescaled to exact Frobenius radius `sqrt(head_dim)`), and `q_sink`, removes
   RoPE (NoPE), calibrates per-head `q_gain` and `q_sink`, and places pinned pre-norm SiLU on both keys
   (`k = rms_normalize(silu(pin_k(W_k x)))`) and queries (`u = rms_normalize(silu(pin_q(W_q x))) * q_gain`,
   `q = u @ B_h + q_sink`, `q_gain >= 1e-4` fused into the optimizer step). Trains `(q_proj, k_proj, q_bilinear)` with
   packed-bucket `NorMuonH` (Hyperball retraction) and `(q_gain, q_sink, optional q_bias)` with `NAdam` (`lr = 0.03`,
   `B = 16`, WSD+`rsqrt`: 2% linear warmup and `1/sqrt(t)` decay past 75% of `--ref-steps`, composed with 25%
   `1 - sqrt(u)` cooldown to 0), then exports `freeze()` weights.
4. **Lens read and interpret (`tga-retrofit interpret`)** — runs the frozen retrofitted model on held-out text to record
   firing rates, work shares, top key contexts, top driving query neurons `q_a` per key unit via `B_h`, and top
   attention events (`⟦query⟧ → ⟪key⟫`), then reads both key and query weight rows through `neuron-lens`'s S-lens and
   R-lens in the residual's metric, producing `reads.parquet` and unified unit cards (`cards.md`).

## CUDA performance (RTX 4090 & H100)

The pipeline is engineered for Ada (RTX 4090, SM 8.9) and Hopper (H100, SM 9.0) GPUs:

- **Triton fused causal Flash-Attention-KL (`tga_retrofit/kernels.py`):** computes exact FP32 online-softmax KL and
  analytical `(dQ_S, dK_S)` directly in SRAM without materializing `[B, H, T, T]` logits or probabilities in HBM,
  skipping the causal upper triangle (2× fewer FLOPs; `q = u @ B_h + q_sink` feeds directly into the kernel).
- **Automatic VRAM-resident layer grouping:** caches all training layers directly in VRAM (all layers simultaneously on
  H100 80 GB, or greedy VRAM-resident layer groups on 4090 24 GB) with zero PCIe transfer during training, automatically
  falling back to zero-allocation double-buffered pinned host streaming for oversized caches.
- **Batched CUDA FastICA & compiled `NorMuonH`/`NAdam`:** runs Stage 1 Q-ICA and K-ICA in batched IEEE FP32 projections
  with exact FP64 orthogonalization and active-head compaction, and compiles static-shape in-place `NorMuonH` (packing
  `q_proj`, `k_proj`, and all per-head `q_bilinear` matrices by shape) + batched `NAdam` with fused `q_gain > 0`
  projection and shared cross-layer QK prep.
- **Measured RTX 4090 steady-state sTGA distillation (`B = 16, T = 512`):** `15.3 ms/step` across Olmicro-810M's 3
  attention layers (`61s` for 4k steps) and `44.0 ms/step` across Qwen3.5-2B's 6 attention layers (`88s` for 2k steps).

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

Or stage by stage (reusing the teacher cache and Q/K ICA bases):

```bash
tga-retrofit cache     --model allenai/olmicro-810m-base --n-calib 128 --n-train 4096
tga-retrofit ica       --model allenai/olmicro-810m-base
tga-retrofit distill   --model allenai/olmicro-810m-base --steps 4000 --ref-steps 2000
tga-retrofit interpret --model allenai/olmicro-810m-base --name stga_s4000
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
- `tga_retrofit/ica.py`: live-subspace `logcosh` FastICA for both keys and queries (batched CUDA IEEE-FP32/FP64 with
  active-head compaction) and exact invertible nullspace completion.
- `tga_retrofit/tga.py`: canonical sTGA (`DB`) layer (`TGALayer`), separate Q+K ICA absorption into `(W_q, W_k, B_h,
  q_sink)`, temperature calibration, and zero-overhead `freeze()` export.
- `tga_retrofit/kernels.py`: Triton fused causal Flash-Attention-KL forward + analytical `(dQ_S, dK_S)` backward kernels
  tuned for Ada (SM 8.9) and Hopper (SM 9.0).
- `tga_retrofit/optim.py`: static-shape compiled `NorMuonH` (Hyperball on `W_q`, `W_k`, `B_h`) + batched `NAdam` (with
  fused `q_gain > 0` projection, plus `q_sink` and optional `q_bias`) and `pretrain-experiment` WSD+`rsqrt` schedule.
- `tga_retrofit/distill.py`: VRAM-grouped local attention-KL distillation with shared compiled QK prep and
  vocab-chunked end-to-end evaluation.
- `tga_retrofit/interpret.py`: batched unit activation/event collector, S/R-lens weight readout for key units and their
  primary driving query neurons, unified unit cards, and run alignment.
- `tga_retrofit/cli.py`: `tga-retrofit` CLI entry point.
- `analysis/stga/analyze.py`: sTGA escape audit, `B_h` geometry diagnostics, and top routing edge cards.
- `data/summary/`: tracked canonical ICA summaries, distillation reports, audits, and unit/edge cards.
- `tests/`: mathematical contract, CUDA batched FastICA, and Triton Flash-KL equivalence tests (`pytest`).

## Credits

Standard Logits (`a9lim` and `treetowntree`). Code and docs are MIT.
