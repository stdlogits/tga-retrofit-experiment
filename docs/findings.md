# Findings

Measured results for retrofitting Doubly Gated Attention (NoPE + key SiLU) into pretrained transformers.

Section 1 records the exploratory post-norm baseline carried over from neuron-lens's `qk-basis` exploration
(`data/summary/baseline_qwen3.5-2b_*.{md,json}`), which established the viability of key-gate retrofitting and the
design constraints (ICA initialization, pinned operating point, local distillation, NoPE). Subsequent sections record
the standardized pre-norm SiLU (condition `s`) pipeline built in this repository.

---

## 1. Exploratory baseline: post-norm key gate on Qwen3.5-2B

*Carried over from the initial exploration (`data/summary/baseline_qwen3.5-2b_retrofit.json`). These runs used a
post-`k_norm` explicit runtime basis transform (`k' = μ + W⁻¹(s τ silu(z - b))`) trained in FP32 with Adam (3e-4)
without pre-norm key RMSNorm absorption.*

### Setup

- **Model:** `Qwen/Qwen3.5-2B` (6 full-attention layers: L3, L7, L11, L15, L19, L23; 8 query heads, 2 KV heads,
  `head_dim = 256`, partial RoPE on dims 0–63, free block on dims 64–255; 18 Gated DeltaNet layers frozen).
- **Trainable weights:** query half of `q_proj` and all of `k_proj` in the 6 attention layers (31M params).
- **Data:** DCLM 512-token documents (`act-dclm.jsonl`); first 128 split even (basis fit) / odd (32 eval e2e, 16 eval
  per layer); subsequent documents for training.

### Key results

1. **ICA finds heavy-tailed, one-sided, stable key structure hidden in native coordinates.**
   Held-out excess kurtosis of FastICA components on the 192 free dims is 0.6–6.3 by layer (|skew| 0.3–1.2, split-half
   |cos| 0.42–0.82 vs. null 0.27–0.37), strongest at the ends (L3, L19, L23: 67–82% of components above kurtosis 3) and
   weakest in the middle (L11, L15). Native and random bases stay near Gaussian (kurtosis 0.0–0.5, |skew| < 0.12).
2. **Untrained gate insertion (all 6 layers, free block, next-token KL and Δloss):**

| basis | b = −3 | b = −1 | b = 0 | b = +1 | b = +2 |
|---|---|---|---|---|---|
| native | .008 (+.012) | .014 (+.008) | .092 (+.070) | .246 (+.213) | .335 (+.298) |
| random rotation | .001 (+.003) | .013 (+.007) | .087 (+.066) | .246 (+.215) | .339 (+.302) |
| whitened random | .003 (+.006) | .020 (+.015) | .094 (+.076) | .245 (+.215) | .334 (+.299) |
| **ICA+** | .003 (+.005) | .016 (+.014) | **.069 (+.055)** | **.182 (+.159)** | **.271 (+.239)** |
| ICA− | .013 (+.010) | .074 (+.057) | .190 (+.161) | .302 (+.267) | .348 (+.311) |

   ICA oriented with skew is 20–30% cheaper than every other basis for all `b ≥ 0`; inverted skew is worst. Every
   basis's cost falls monotonically toward `b → −∞` (softmax's gauge), so unpinned distillation slides toward linear.

3. **The offset escape, pinning, local distillation, and NoPE (all at `b = +1`):**

| run | untrained KL (Δloss) | local 300 | + e2e 800 | local 1000 | pass after | work PR after (orig) |
|---|---|---|---|---|---|---|
| ICA+, unpinned (escaped) | .182 (+.159) | .007 (+.006) | .014 (+.010) | — | .66–.80 | 35–48 (44–58) |
| native, unpinned (escaped) | .246 (+.213) | .011 (+.008) | .014 (+.010) | — | .52–.63 | 46–51 (34–56) |
| **ICA+, pinned, RoPE kept** | .182 (+.159) | .021 (+.018) | .027 (+.023) | **.013 (+.011)** | .13–.15 | **27–38** (44–58) |
| native, pinned, RoPE kept | .246 (+.213) | .025 (+.020) | .026 (+.022) | .015 (+.014) | .15–.16 | 37–43 (34–56) |
| **ICA+full, pinned, NoPE** | .254 (+.231) | — | — | **.038 (+.034)** | .13–.15 | **29–42** (57–73) |

   - Without pinning, `k_proj` shifts every component mean to +1.0–1.7σ through near-constant residual directions,
     pushing pass rate from 13% to 53–80% so the gate stops gating.
   - Re-standardizing each component before SiLU (`pin`) closes the escape: pass rate stays at 13–15%, `z` mean stays
     within ±0.02, and 1000 local steps close 93% of the RoPE gap (+0.011 nats) and 85% of the full-head NoPE gap
     (+0.034 nats; still falling 12–16% over the last 400 steps).
   - End-to-end KL at 1e-4 batch 1 degraded every run; local attention KL distillation alone was strictly superior.
   - **Starting basis determines unit legibility, not loss:** ICA and native runs end 0.003 nats apart yet never
     converge on a shared basis (median max |corr| 0.37–0.42 across starts vs. 0.90–0.94 across schedules from the
     same start). ICA-started units read cleanly through the S- and R-lenses (works, sentence ends, paragraph breaks,
     time periods, places, money, chat template, surnames) with matching key and query reads; native-started units
     mostly read as noise.
   - **Under NoPE, position is rebuilt from content as readable units:** former rotary channels become document-start
     sink units (6 of 36 top units), a self-attending unit on name pieces, and sentence-boundary recency ("since the
     last period"), while concept units survive intact.

---

## 2. Standardized pre-norm SiLU (condition `s`) pipeline on Qwen3.5-2B

*First full end-to-end run of the standardized four-stage pipeline (`dga-retrofit`), absorbing full-head live-subspace
ICA directly into `W_q` and `W_k`, removing RoPE (NoPE), placing pinned pre-norm SiLU on keys followed by weightless
RMSNorm (`k = rms_normalize(silu(pin(W_k x) - b))`) and per-head `HeadRMSNorm` on queries, and distilling locally from
a reusable BF16 teacher cache with `NorMuonH` (Hyperball on `W_q`, `W_k`) + `NAdam` (on `q_gain`).*

### Setup

- **Model:** `Qwen/Qwen3.5-2B` (all 6 full-attention layers: L3, L7, L11, L15, L19, L23; full 256 dims gated, NoPE).
- **Cache (`data/cache/qwen3.5-2b_T512`):** 128 calibration/eval docs (64 even fit, 64 odd held-out) + 512 training docs
  of 512 tokens (`act-dclm.jsonl`) in BF16 (7.50 GB total, built in 47.6s at 14.4 docs/s on Apple silicon).
- **Stage 1 (`ica`, `post_norm`, full 256 dims):** live-subspace FastICA (`rank_tol = 1e-4`, exact invertible nullspace
  completion) across all 12 `(layer, kv)` heads with split-half stability check (32.6s total; `data/summary/ica_qwen3.5-2b_post_norm.md`).
  Live ranks: 256 at L3 and L7, 251–252 at L11, L15, L23, and 248–251 at L19.
- **Stages 2+3 (`distill`):** `ica_b+1.0_pin_normuonh_s1000` (`b = +1.0`, `pin = True`, `NorMuonH` Hyperball + `NAdam`,
  `lr = 0.03`, WSD schedule with 20-step warmup and 25% cosine decay to `0.1×`, 1000 local steps × batch 4, BF16 compute
  with FP32 masters/norms/KL; `data/summary/distill_qwen3.5-2b_ica_b+1.0_pin_normuonh_s1000.md`).
- **Stage 4 (`interpret`):** 64 held-out docs in the frozen student's own forward pass (5.0s) plus all 3,072 units read
  through the S-lens and R-lens in the residual's metric (20.1s; `data/summary/cards_qwen3.5-2b_ica_b+1.0_pin_normuonh_s1000.md`).

### Results

| stage | e2e KL (32 docs) | e2e Δloss | mean layer KL (16 docs) | pass rate | key PR | work PR |
|---|---:|---:|---:|---:|---:|---:|
| untrained (ICA init, NoPE) | 0.2611 | +0.2451 | 1.3085 | — | — | — |
| distilled (pinned, 1000 steps) | 0.0321 | +0.0257 | 0.1801 | 0.145–0.153 | 24.2–32.8 | 35.0–43.7 |
| **distilled (frozen pure condition `s`)** | **0.0321** | **+0.0255** | **0.1801** | 0.145–0.153 | 24.2–32.8 | 35.0–43.7 |
| *baseline §1: post-norm NoPE, Adam 1000* | *0.038* | *+0.034* | *0.15–0.27* | *0.13–0.15* | *9–20* | *29–42* |

Per-layer frozen attention KL drops from 1.13–1.48 untrained to 0.126–0.239 after 1000 local steps (L3: 0.206, L7: 0.239,
L11: 0.194, L15: 0.174, L19: 0.141, L23: 0.126), with `z` mean within ±0.01 and `z` std 1.00–1.01 at every layer.

### Key observations

- **Pre-norm SiLU + `NorMuonH` improves on the post-norm NoPE baseline while removing all runtime basis overhead:**
  +0.0255 nats vs. +0.034 nats (90% of the untrained NoPE gap closed vs. 85%), even on a 512-doc training cache.
- **Freezing the pinned gate moves nothing:** `freeze()` folds `(pin_mean, pin_var, b)` directly into `(k_proj_frozen,
  k_bias_frozen)`, yielding identical held-out local KL (`0.1801` vs. `0.1801`) and e2e KL (`0.0321` vs. `0.0321`).
- **Dead nullspace channels absorb the rebuilt NoPE position/sink jobs, preserving live ICA concept units:** where
  original keys were rank-deficient (`rank < 256` at L11–L23), the orthogonal nullspace channels (`c248..c255`,
  `cos(k, init) ≈ 0`) are recruited during distillation as document-start sink units (`L15 kv1 c253`, attending to doc
  position 0 at 0.84–0.96 mass) and sentence/paragraph boundary recency units (`L19 kv0 c252`, `L19 kv1 c251`), while
  live ICA concept units remain readable through both activations and S/R lenses (sentence-final periods `L3 kv0 c58`,
  paragraph breaks `L3 kv1 c23`, web UI boilerplate `L3 kv1 c140` and `L7 kv0 c106`, analyses/sections match unit
  `L7 kv0 c213` with `cos(k, q) = +0.36`, copula `is/'s/are` `L7 kv0 c122`, countries/places `L15 kv1 c113`, and
  multi-word title completion `L19 kv0 c160`).
- **Performance on Apple silicon (BF16):**
  - Stage 0 cache (640 docs): 47.6s (one-time reusable).
  - Stage 1 ICA (full 256-dim + split-half, 12 KV heads): 32.6s (~12× faster than serial CPU sklearn).
  - Stage 2+3 local distillation (1000 steps × B=4): 115.4s (`115.4 ms/step` with `NorMuonH` BF16 Newton-Schulz; `~65 ms/step` with `AdamW`, 7–12× faster than the 800 ms/step uncached FP32 loop).
  - Stage 4 interpret (64 docs activations + all 3,072 unit S/R-lens reads): 25.1s.

### Limits and next steps

- One 512-doc training cache (so 1000 × B=4 steps made ~8 passes over the 512 training docs); testing 4096 unique
  training docs and longer schedules (2000–4000 steps) will separate data reuse from optimization convergence.
- `NorMuonH` moved `W_q`/`W_k` further (`‖ΔW‖/‖W‖ ≈ 1.0`, `cos(k, init) ≈ 0.30–0.55`) than the post-norm Adam baseline
  (`0.5`, `cos ≈ 0.55–0.81`); comparing `NorMuonH` vs. `AdamW` on blind unit legibility and lens-read sharpness is open.
- Generalizing to full-RoPE dense models (`Qwen3-1.7B`/`8B`, `OLMo 3`, `Gemma 4`) and higher thresholds (`b = +2`).

