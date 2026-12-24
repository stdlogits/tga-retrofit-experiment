# tga-retrofit-experiment

Retrofitting **Bilinear Triply Gated Attention (bTGA, `pretrain-experiment` condition `DB`)** into pretrained transformers
so every attention layer's queries and keys become separate, one-sided, 50%-sparse dictionaries coupled through an
explicit per-head bilinear routing table. Built on [neuron-lens](https://github.com/stdlogits/neuron-lens).

## How canonical bTGA works

Standard softmax attention computes $q_h(x_i) \cdot k_g(x_j)$ with rotational $GL(d)$ symmetry between queries and keys,
so individual channels are not privileged features. Canonical bTGA replaces each attention layer's QK path with NoPE
(no RoPE), pre-norm SiLU gates on both sides, a per-head Hyperball routing matrix $B_h \in \mathbb{R}^{d \times d}$, and
a per-head static query bias $b_{\text{sink},h} \in \mathbb{R}^{d}$:

```text
z_{q,h} = W_{q,h} x + b_{q,h}              # pinned to zero mean / unit std during distillation, folded at freeze()
u_h     = rms_normalize(silu(z_{q,h})) ⊙ g_h   (g_h >= 1e-4)
q̃_h     = u_h B_h + b_{sink,h}             # routed query passed to standard SDPA (||B_h||_F = sqrt(d))

z_{k,g} = W_{k,g} x + b_{k,g}              # pinned to zero mean / unit std during distillation, folded at freeze()
v_g     = rms_normalize(silu(z_{k,g}))     # cached key neurons (KV-cache shape unchanged)
```

Every piece plays a distinct role:

- **Privileged, decoupled Q and K dictionaries:** placing `SiLU` before $B_h$ on both sides removes $GL(d)$ rotational
  freedom from both `W_q` and `W_k`, while $B_h$ decouples query neurons $u_h$ from key neurons $v_g$ so any query
  neuron can attract ($B_{h,ab} > 0$) or repel ($B_{h,ab} < 0$) any key neuron — and under GQA, all query heads in a
  group share one key dictionary $v_g$ while keeping independent query dictionaries $u_h$ and routing tables $B_h$.
- **Separate Q-ICA and K-ICA initialization:** Stage 1 fits `logcosh` FastICA independently on each query head's
  post-norm queries $(W_Q, W_Q^{-1}, \mu_Q, \tau_Q, s_Q)$ and each KV head's post-norm keys $(W_K, W_K^{-1}, \mu_K,
  \tau_K, s_K)$, with exact invertible nullspace completion when rank-deficient and skew orientation so heavy tails sit
  on SiLU's pass side. Absorbing them into $W_q$, $W_k$, $B_h \propto \operatorname{diag}(s_Q\tau_Q) W_Q^{-\top}
  W_K^{-1} \operatorname{diag}(s_K\tau_K)$ (rescaled to Frobenius radius $\sqrt{d}$), and
  $b_{\text{sink},h} \propto \mu_Q^\top W_K^{-1} \operatorname{diag}(s_K\tau_K)$ preserves exact teacher linear logits
  at step 0.
- **Both Q and K pinning + `b_sink`:** pinning keys blocks softmax's key shift-invariance escape; pinning queries blocks
  the rank-1 left-nullspace shift escape ($c^\top B_h = 0$) where unpinned queries drift positive and linearize; and
  $b_{\text{sink},h}$ carries the non-gauge query mean $\mu_Q$ (such as document-start sink preferences) so pinned
  query neurons stay 50%-sparse without twin-key duplication or negative-lobe workarounds.
- **Zero-overhead frozen inference:** `freeze()` folds both `(pin_mean, pin_var)` and `(q_pin_mean, q_pin_var)` directly
  into `(k_proj, k_bias_frozen)` and `(q_proj, q_bias_frozen)`, matching pinned distillation to 4 decimal places with
  no runtime pinning ops, no RoPE, and unchanged KV-cache shapes.

## Results at a glance

Validated on `allenai/olmicro-810m-base` (natively NoPE, `G = 2`, `d = 128`) and `Qwen/Qwen3.5-2B` (partial RoPE → NoPE,
`G = 4`, `d = 256`), gating 100% of every target attention layer's Q and K channels (`64` held-out DCLM docs e2e, `32`
per-layer teacher-forced; full experimental progression and ablations in [docs/findings.md](docs/findings.md)):

| model | steps (tokens) | untrained KL (Δloss) | frozen KL (Δloss) | gap closed | q / k rate | q / k kurt | q / k PR | twins | cards |
|---|---:|---:|---:|---:|---|---|---|---|---|
| **Olmicro-810M-base** *(3 attn layers)* | 4k (32.8M) | .122 (+.119) | **.0056 (+.0056)** | **95%** | **.52 / .49** | **3.02 / 3.87** | **18 / 17** | **0/24** | [cards](data/summary/cards_olmicro-810m-base_btga_s4000.md) |
| **Qwen3.5-2B** *(6 attn layers)* | 2k (16.4M) | .253 (+.232) | **.0109 (+.0092)** | **96%** | **.52 / .50** | **3.53 / 4.37** | **29 / 30** | **0/12** | [cards](data/summary/cards_qwen3.5-2b_btga_s2000.md) |

## Pipeline

Every run executes one four-stage pipeline (`tga-retrofit`, or `python -m tga_retrofit`):

1. **Cache (`tga-retrofit cache`)** — one batched BF16 forward pass of the frozen base decoder stack (skipping
   `lm_head`) writes each target attention layer's residual inputs `x` (memmapped binary files), shared RoPE tables,
   and extracted teacher `W_q`/`W_k` weights to `data/cache/<model>_T<seq_len>/`.
2. **ICA rotate (`tga-retrofit ica`)** — fits full-head live-subspace `logcosh` FastICA on post-norm keys per KV head
   (`data/ica/<model>_T<seq_len>.pt`) and on post-norm queries per query head (`data/ica/<model>_T<seq_len>_q.pt`).
3. **Distill (`tga-retrofit distill`)** — absorbs Q-ICA and K-ICA into `(W_q, W_k, B_h, q_sink)`, removes RoPE,
   calibrates pinning stats and per-head `(q_gain, q_sink)` scale, and trains each attention layer locally against the
   frozen teacher's attention probabilities `KL(A_T || A_S)` (positions `t >= 16`) with packed-bucket `NorMuonH`
   (Hyperball retraction on `W_q`, `W_k`, `B_h`) + `NAdam` (`q_gain >= 1e-4`, `q_sink`, optional `q_bias`) at
   `lr = 0.03`, `B = 16`, under the WSD+`rsqrt` schedule (2% linear warmup and `1/sqrt(t)` decay past 75% of
   `--ref-steps`, plus 25% `1 - sqrt(u)` cooldown to 0), then exports `freeze()` weights.
4. **Interpret (`tga-retrofit interpret`)** — runs the frozen retrofitted model on held-out text to collect unit firing
   rates, work shares, top key contexts, each key unit's top driving query neuron via `B_h`, and top attention events
   (`⟦query⟧ → ⟪key⟫`), then reads key and query rows through `neuron-lens`'s S-lens and R-lens in the residual's
   metric (`reads.parquet` and `cards.md`).

## CUDA performance (RTX 4090 & H100)

- **Triton fused causal Flash-Attention-KL (`tga_retrofit/kernels.py`):** computes exact FP32 online-softmax KL and
  analytical `(dQ_S, dK_S)` directly in SRAM without materializing `[B, H, T, T]` logits or probabilities in HBM,
  skipping the causal upper triangle; `q̃_h = u_h B_h + q_sink` feeds straight into the kernel.
- **Automatic VRAM-resident layer grouping:** holds training layer caches directly in VRAM (all layers at once on
  H100 80 GB, greedy VRAM-resident groups on 4090 24 GB) with zero PCIe transfer during training, falling back to
  double-buffered pinned host streaming for oversized caches.
- **Batched CUDA FastICA & compiled `NorMuonH`/`NAdam`:** runs Stage 1 Q-ICA and K-ICA with batched IEEE FP32
  projections, exact FP64 orthogonalization, and active-head compaction, and compiles static-shape in-place `NorMuonH`
  (packing `q_proj`, `k_proj`, and all `B_h` matrices by shape) + batched `NAdam` with fused `q_gain >= 1e-4` clamping.
- **Measured RTX 4090 throughput (`B = 16, T = 512`):** `15.3 ms/step` on Olmicro-810M (`61s` for 4k steps) and
  `44.0 ms/step` on Qwen3.5-2B (`88s` for 2k steps).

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

Or stage by stage (reusing the cached layer inputs and Q/K ICA bases):

```bash
tga-retrofit cache     --model allenai/olmicro-810m-base --n-calib 128 --n-train 4096
tga-retrofit ica       --model allenai/olmicro-810m-base
tga-retrofit distill   --model allenai/olmicro-810m-base --steps 4000 --ref-steps 2000
tga-retrofit interpret --model allenai/olmicro-810m-base --name btga_s4000
```

Audit routing geometry and generate top routing edge cards:

```bash
python analysis/btga/analyze.py --model allenai/olmicro-810m-base --runs btga_s4000 --card-runs btga_s4000
```

Compare learned key units across two checkpoints:

```bash
tga-retrofit align runs/<model>/<run_a>/checkpoint.pt runs/<model>/<run_b>/checkpoint.pt
```

## Layout

- `tga_retrofit/adapter.py`: model-general attention adapter built on `neuron_lens.anatomy`, `arch`, and `rules`
  (Qwen3.5, Qwen3, OLMo 3, Olmo Hybrid, Olmicro, Gemma 4, GPT-NeoX/Pythia).
- `tga_retrofit/cache.py`: single-pass BF16 memmapped teacher layer-input cache (`TeacherCache`, skipping `lm_head`)
  with GPU preloading and double-buffered pinned host streaming.
- `tga_retrofit/ica.py`: live-subspace `logcosh` FastICA for keys and queries (batched CUDA IEEE-FP32/FP64 with
  active-head compaction) and exact invertible nullspace completion.
- `tga_retrofit/tga.py`: canonical bTGA layer (`TGALayer`), separate Q+K ICA absorption into `(W_q, W_k, B_h, q_sink)`,
  calibration, and zero-overhead `freeze()` export.
- `tga_retrofit/kernels.py`: Triton fused causal Flash-Attention-KL forward + analytical `(dQ_S, dK_S)` backward kernels.
- `tga_retrofit/optim.py`: static-shape compiled `NorMuonH` (Hyperball on `W_q`, `W_k`, `B_h`) + batched `NAdam`
  (`q_gain >= 1e-4`, `q_sink`, optional `q_bias`) and WSD+`rsqrt` schedule.
- `tga_retrofit/distill.py`: VRAM-grouped local attention-KL distillation, per-layer evaluation, and vocab-chunked
  end-to-end evaluation.
- `tga_retrofit/interpret.py`: Stage 4 activation/event collector, S/R-lens weight readout for key units and their
  primary driving query neurons, unit cards, and run alignment.
- `tga_retrofit/cli.py`: `tga-retrofit` CLI entry point.
- `analysis/btga/analyze.py`: bTGA gate/escape audit, `B_h` geometry diagnostics, and routing edge cards.
- `data/summary/`: tracked canonical ICA summaries, distillation reports, bTGA audits, and edge cards.
- `tests/`: Q+K ICA absorption, Q/K pinning, Hyperball optimizer, freeze roundtrip, and Triton Flash-KL tests (`pytest`).

## Credits

Standard Logits (`a9lim` and `treetowntree`). Code and docs are MIT.
