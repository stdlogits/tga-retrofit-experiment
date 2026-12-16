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

---

## 3. Long-horizon pre-norm SiLU retrofit on a natively NoPE model: Olmicro-810M-base

*First multi-family test and long-horizon distillation using the `pretrain-experiment`-aligned WSD schedule (2% linear
warmup capped at 200 steps, 73%+ constant stable phase, 25% $1 - \sqrt{t}$ cooldown to 0).*

### Setup

- **Model:** `allenai/olmicro-810m-base` (15 layers, 3 gated NoPE full-attention layers `L4, L9, L14` with `H = 16`,
  `KV = 8`, `head_dim = 128`, `d_model = 1024`, separate `attn_gate`, and 12 frozen Gated DeltaNet layers). Because
  Olmicro is natively NoPE, this isolates the pure cost of adding pre-norm key SiLU without removing RoPE.
- **Cache (`data/cache/olmicro-810m-base_T512`):** 128 calibration/eval docs (64 even fit, 64 odd held-out) + 4,096
  unique training docs of 512 tokens (`act-dclm.jsonl`) in BF16 (12.38 GB, built in 192.1s at 22.6 docs/s).
- **Stage 1 (`ica`, `post_norm`, full 128 dims):** all 24 `(layer, kv)` heads fitted with split-half checks in 23.1s
  (`data/summary/ica_olmicro-810m-base_post_norm.md`). Live ranks: 127 at L4, 128 at L9, 120–121 at L14.
- **Stages 2+3 (`distill`):** `ica_b+1.0_pin_normuonh_s8000` (`b = +1.0`, `pin = True`, `NorMuonH` Hyperball + `NAdam`,
  `lr = 0.03`, WSD `160 / 5840 / 2000` with $1 - \sqrt{t}$ decay to 0, 8,000 local steps × batch 8 = 32.8M tokens,
  682.5s at 85.3 ms/step; `data/summary/distill_olmicro-810m-base_ica_b+1.0_pin_normuonh_s8000.md`).
- **Stage 4 (`interpret`):** 64 held-out docs in the frozen student's forward pass (3.1s) plus all 3,072 units read
  through Olmicro-810M's released S-lens and R-lens (10.9s; `data/summary/cards_olmicro-810m-base_ica_b+1.0_pin_normuonh_s8000.md`).

### Results

| stage | e2e KL (32 docs) | e2e Δloss | mean layer KL (16 docs) | pass rate | key PR | work PR |
|---|---:|---:|---:|---:|---:|---:|
| untrained (ICA init) | 0.1081 | +0.1040 | 1.0999 | — | — | — |
| distilled (pinned, 8000 steps) | 0.0076 | +0.0066 | 0.1079 | 0.143–0.150 | 33.6–35.6 | 19.7–23.1 |
| **distilled (frozen pure condition `s`)** | **0.0075** | **+0.0065** | **0.1079** | **0.143–0.150** | **33.6–35.6** | **19.7–23.1** |

Per-layer frozen attention KL: L4 `0.9780 → 0.1165`, L9 `1.4520 → 0.1141`, L14 `0.8698 → 0.0930` (`z` mean within
±0.01, `z` std 1.01 everywhere).

Held-out mean layer KL trajectory across the WSD schedule (`160` warmup / `5840` stable / `2000` $1 - \sqrt{t}$ cooldown):

| step | 0 (init) | 1000 | 2000 | 3000 | 4000 | 5000 | 6000 (end stable) | 7000 | 8000 (end cooldown) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| mean layer KL | 1.0999 | 0.1766 | 0.1596 | 0.1546 | 0.1511 | 0.1504 | 0.1491 | 0.1173 | **0.1079** |

### Key observations

- **Pure key-SiLU retrofit closes 93.8% of the gap to +0.0065 nats:** without RoPE removal overhead, a frozen
  condition-`s` key SiLU at `b = +1.0` (~15% pass rate) costs only **+0.0065 nats** end-to-end (KL 0.0075), with
  work concentrated on 19–23 of 128 channels per KV head.
- **The $1 - \sqrt{t}$ cooldown drives a sharp final drop:** held-out mean layer KL plateaus near `0.150` through the
  stable phase (steps 3000–6000) and then drops 28% relative (`0.1491 → 0.1079`) during the 2,000-step $1 - \sqrt{t}$
  cooldown.
- **Frozen equivalence holds after 8,000 steps:** pinned EMA (`0.0076 / +0.0066`) and frozen exported (`0.0075 / +0.0065`)
  match cleanly.
- **By eye, long-adapted Olmicro units read with textbook clarity across both lenses and activations**
  (`data/summary/cards_olmicro-810m-base_ica_b+1.0_pin_normuonh_s8000.md`):
  - **Violence / crime match unit (`L4 kv0 c92`, `cos(k, q) = +0.81`):** key S *violent · dangerous · brutality ·
    terrorism · criminals*, key R *deadly · retaliation · lethal · victims*, query S *violent · dangerous · violence ·
    brutality · lethal*, top events *bruised by ⟦striking⟧ → ⟪struck⟫*, *cyber-c⟦rim⟧ → ⟪rim⟫inals*, *⟦shooters⟧ →
    ⟪shooters⟫*.
  - **Predicate-adjective lookup (`L14 kv0 c20`, `cos(k, init)=0.54`, `cos(q, init)=0.80`):** key S *unnecessarily ·
    knowledgeable · meticulous · sophisticated*, query S_z *are · be · becomes · is · been*, query R *commercially ·
    successful · prominent · soluble · profitable*, top events *Indian Idol ⟦is⟧ → ⟪compelling⟫ (0.96)*, *An even
    ⟦less⟧ → less ⟪secure⟫ (0.85)*, *what ⟦is⟧ → ⟪unpredictable⟫*.
  - **Definite article (`L14 kv1 c73`, `cos(q, init)=0.96`):** key S *the · The · THE*, key R *same · aforementioned ·
    following · easiest*, top keys all `⟪the⟫` / `⟪The⟫`.
  - **Em/en-dashes (`L14 kv1 c19`):** key S `‑ · -- · —`, query R_z `— · -- · – · —in · —the`, top events attending
    from post-dash clauses back to `⟪–⟫` / `⟪—⟫` at 0.58–0.94 mass.
  - **Modal verbs (`L14 kv1 c96`, `cos(q, init)=0.95`):** key R *be · generalize · correlate · solve · accomplish* (bare
    infinitives), top keys `⟪could⟫`, `⟪can⟫`, `⟪may⟫`, `⟪to⟫`.
  - **Degree adjectives & intensifiers (`L14 kv2 c77`, `c94`):** key S *mild · deep · pure · extreme* / *final ·
    extremely · maximum*, query R *very · completely · greatly · nearly*, top events *a ⟦long⟧ → a ⟪long⟫-established /
    ⟪long⟫-distance / ⟪long⟫ time (0.88–0.95)*.
  - **Topic / domain match unit (`L9 kv1 c25`, `cos(k, q) = +0.37`)** and **abstract entity nouns (`L9 kv1 c127`)**:
    *An even less ⟦secure⟧ → less secure ⟪option⟫ (0.80)*, *unw⟦elcome⟧ → welcome ⟪experience⟫ (0.77)*, *the ⟦new⟧ →
    the new ⟪state⟫ (0.86)*.
  - **Nullspace sink recruitment persists even in natively NoPE models:** L4's single dead nullspace channel (`L4 kv1 c127`,
    `rank = 127`, `rate = 0.016`, `cos(k, init) = 0.02`) is recruited as a dedicated document-start sink (every top event
    attends to doc position 0 at 0.54–0.83 mass).

---

## 4. Synthesis and parked next steps

### Cross-run comparison (`b = +1.0`, full head gated under NoPE)

| run | model | RoPE removed? | training tokens | init e2e KL (Δloss) | frozen e2e KL (Δloss) | gap closed | mean layer KL | work PR |
|---|---|---|---:|---:|---:|---:|---:|---:|
| §1 post-norm baseline (Adam) | Qwen3.5-2B (6 attn) | yes (64/256) | 2.0M | .254 (+.231) | .038 (+.034) | 85% | .15–.27 | 29–42 / 256 |
| §2 pre-norm SiLU (`NorMuonH`) | Qwen3.5-2B (6 attn) | yes (64/256) | 2.0M | .261 (+.245) | **.032 (+.026)** | **90%** | .180 | 35–44 / 256 |
| §3 pre-norm SiLU (`NorMuonH`, 8k WSD) | Olmicro-810M (3 attn) | no (native NoPE) | 32.8M | .108 (+.104) | **.0075 (+.0065)** | **94%** | .108 | 20–23 / 128 |

### What this establishes

1. **Pre-norm key SiLU (condition `s`) can be retrofitted directly into pretrained weights** with zero inference-time
   basis matrices or pinning ops: ICA absorbs cleanly into `(W_q, W_k)`, pinning closes the offset escape during
   distillation, and `freeze()` folds running statistics and `b` into `(k_proj_frozen, k_bias_frozen)` without loss.
2. **Separating pure key-gating cost from RoPE-removal cost:** adding a ~15%-pass pre-norm key SiLU to a natively NoPE
   hybrid costs only **+0.0065 nats** end-to-end when adapted far (8k steps, 32.8M tokens); stripping partial RoPE at the
   same time adds ~+0.02 nats at 1k steps (2M tokens).
3. **The WSD `1 - sqrt(t)` cooldown matters substantially for local distillation:** held-out layer KL on Olmicro-810M
   fell 28% relative (`0.1491 → 0.1079`) during cooldown alone after plateauing in the stable phase.
4. **Live ICA concept units survive deep adaptation and nullspace dims absorb sink/positional roles:** even after
   8,000 steps and `‖ΔW‖/‖W‖ > 1.0`, Olmicro's featured units retain strong cosine to their ICA start (`0.54–0.96` on
   queries, `0.42–0.65` on keys) and read cleanly through both S- and R-lenses, while rank-deficient nullspace channels
   are recruited for document-start sinks in both Qwen3.5-2B and Olmicro-810M.

### Open questions (for when the thread is picked up)

- **Blind legibility rating (`neuron-lens` §34 protocol):** blind-rate retrofitted DGA units against native-started
  retrofits and unretrofitted ICA/rotated controls, and run a full query-neuron lens-coverage census over `reads.parquet`.
- **Full-RoPE dense transformers:** test `Qwen/Qwen3-1.7B`/`8B`, `OLMo 3`, or `Gemma 4` where every layer is softmax
  attention with full RoPE (`RD = head_dim`), measuring how far RoPE→NoPE + key SiLU scales when there are no DeltaNet
  layers carrying recency.
- **Optimizer vs. unit drift:** `NorMuonH` moved `W_q`/`W_k` further (`‖ΔW‖/‖W‖ ≈ 1.0–1.2`) than `AdamW` (`~0.24–0.5`);
  directly compare `NorMuonH` vs. `AdamW` at matched long budgets on both final KL and unit legibility/alignment.
- **Higher sparsity thresholds (`b = +2.0`, DeltaNet-like ~1–3% pass rates)** and **per-channel thresholds** vs. uniform
  `b = +1.0`.
- **Longer Qwen3.5-2B NoPE run** on a 4,096-doc cache with the `2% / 73% / 25% 1 - sqrt(t)` schedule to see how far
  below `+0.026` nats the RoPE→NoPE gap drops.
- **Comparison with from-scratch condition `s`:** measure pre-SiLU channel means, pass rates, work PR, and ICA-vs-native
  alignment in a `pretrain-experiment` condition-`s` checkpoint.



