# Findings

Measured results for retrofitting **Bilinear Triply Gated Attention (bTGA, condition `DB`)** — NoPE + pinned pre-norm Q/K
SiLU + per-head Hyperball bilinear routing `B_h` + static query bias `q_sink`, initialized from separate Q-ICA and K-ICA
bases — into pretrained transformers.

Section 16 documents the ratified canonical bTGA (`DB`) architecture and its escape/initialization ablations, Section 17
documents the switch from attention KL to frozen-gate gated-output relative MSE plus the blind legibility test against
unretrofitted Stage 1 QK-ICA, and **Section 18** evaluates RoPE-preserving bTGA variants alongside block-split Stage 1
QK-ICA (`qk_ica_split`) on partial-RoPE `Qwen/Qwen3.5-2B`, establishing **`qk_ica_split` as the main recommended
technique for real interpretability and cataloging use** on unmodified pretrained models (with `btga` / `btga_rope_split`
reserved for when an actual sparse, one-sided, gated architecture is required). Sections 1–15 preserve the historical
empirical progression that led here (post-norm baseline → DGA `s` → diagonal TGA `S` → blind legibility & channel
census → pole-split experiments); obsolete code paths and non-canonical summary files from those earlier stages have
been pruned from `main`, leaving only the canonical bTGA pipeline and canonical summaries in `data/summary/` (`ica_*.md`,
`distill_*_btga_s*.md`, `cards_*_btga_s*.md`, `btga_*.md`).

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

## 4. Hyperparameter tuning, `rsqrt` extended-stable decay, convergence floor, and threshold frontier (Olmicro-810M-base)

*Systematic hyperparameter sweep, `pretrain-experiment`-aligned `rsqrt` extended-stable decay (`2%` warmup and `1/sqrt(t)` decay past `75%` of a fixed `--ref-steps` horizon, composed with the final `25%` $1-\sqrt{u}$ cooldown), long-horizon floor mapping (`2k → 32k` steps / `16.4M → 262M` tokens), and threshold frontier (`b = -3..+2` + unpinned) on an 8,192-doc BF16 cache (`128` calibration/eval docs identical to §3).*

### 4.1 Round 1 hyperparameter screen (`2k` steps × `B = 16` = 16.4M tokens, `ref = 2k`, `b = +1.0` pinned)

| run | change vs. base (`normuonh`, `lr=0.03`, `rsqrt`, `clip=1`) | frozen layer KL | e2e KL (32 docs) | e2e Δloss | ‖ΔWq‖ / ‖ΔWk‖ |
|---|---|---:|---:|---:|---|
| **`r1_lr5e2`** | **`lr = 0.05`** | **0.1117** | **0.0072** | +0.0075 | 0.985 / 1.145 |
| `r1_wu10` | `warmup = 10` (0.5%) | 0.1126 | 0.0075 | +0.0069 | 0.930 / 1.104 |
| `r1_noclip` | `grad_clip = 0.0` (unclipped) | 0.1128 | 0.0073 | +0.0069 | 0.927 / 1.103 |
| `r1_lr3e2_rsqrt` | base (`lr = 0.03`, `warmup = 40`, `rsqrt`) | 0.1128 | 0.0073 | +0.0070 | 0.926 / 1.102 |
| `r1_lr3e2_flat` | `lr_shape = flat` | 0.1129 | 0.0073 | +0.0068 | 0.927 / 1.103 |
| `r1_gmult03` / `30` | `gain_lr_mult = 0.33` / `3.0` | 0.1129 / 0.1131 | 0.0073 / 0.0073 | +0.0069 / +0.0071 | 0.927 / 1.103 |
| `r1_wu100` / `200` | `warmup = 100` / `200` | 0.1129 / 0.1135 | 0.0074 / 0.0075 | +0.0076 / +0.0072 | 0.925 / 1.100 |
| `r1_gwd1e2` | `gain_weight_decay = 1e-2` | 0.1131 | 0.0073 | +0.0068 | 0.926 / 1.102 |
| `r1_zloss1e4` / `1e3` | `z_loss = 1e-4` / `1e-3` | 0.1138 / 0.1327 | 0.0075 / 0.0086 | +0.0069 / +0.0080 | 0.929 / 1.101 |
| `r1_b32_lr5e2` / `3e2` | `B = 32`, `1k` steps (matched tokens) | 0.1141 / 0.1197 | 0.0074 / 0.0076 | +0.0073 / +0.0076 | 0.935 / 1.108 |
| `r1_lr8e2` / `2e2` / `1e2` | `lr = 0.08` / `0.02` / `0.01` | 0.1145 / 0.1176 / 0.1351 | 0.0077 / 0.0077 / 0.0090 | +0.0080 / +0.0072 / +0.0092 | — |
| `r1_muonfree` | `optimizer = normuonh-free`, `lr = 0.03` | 0.1173 | 0.0076 | +0.0069 | 1.589 / 1.986 |
| `r1_adamw3e3_wd` / `3e3` / `1e3` | `optimizer = adamw` (`wd = 1e-2` / `0` / `0`) | 0.1255 / 0.1259 / 0.1432 | 0.0087 / 0.0087 / 0.0098 | +0.0090 / +0.0090 / +0.0106 | — |

- **`NorMuonH` Hyperball clearly dominates** `normuonh-free` (`+0.005` worse, `‖ΔWk‖` drifting to `1.99`) and `AdamW` (`+0.014` worse).
- **Peak LR** at `B = 16` forms a clean U-curve peaking around **`lr = 0.04–0.05`**.
- **Short warmup (`2%` of `ref_steps`) and unclipped `grad_clip = 0` sit at the optimum**; `gain_lr_mult ∈ [0.33, 3.0]` is flat; `z_loss` strictly hurts because attention logits need teacher-matched sharpness; `B = 16` beats `B = 32` at matched tokens.

### 4.2 `1/sqrt(t)` extended-stable decay vs. flat WSD (`8k` steps × `B = 16` = 65.5M tokens)

| run | `lr` | `ref_steps` | `lr_shape` | eval KL @ 6k (pre-cooldown) | final train KL | final eval KL | e2e KL (32 docs) | e2e Δloss |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| **`r2_s8k_ref2k_lr5e2_rsqrt`** | 0.05 | 2,000 | `rsqrt` | **0.1239** | 0.1039 | **0.1008** | 0.0068 | +0.0064 |
| `r2_s8k_ref2k_lr4e2_rsqrt` | 0.04 | 2,000 | `rsqrt` | **0.1191** | 0.1039 | 0.1011 | **0.0066** | **+0.0058** |
| `r2_s8k_ref4k_lr5e2_rsqrt` | 0.05 | 4,000 | `rsqrt` | 0.1348 | 0.1045 | 0.1014 | 0.0068 | +0.0066 |
| `r2_s8k_ref2k_lr5e2_flat` | 0.05 | 2,000 | `flat` | 0.1513 | 0.1055 | 0.1016 | 0.0069 | +0.0068 |

Under `flat` WSD, the extended stable phase stalls in the LR noise floor (`0.155 → 0.151` from 2k to 6k). Under `rsqrt` (`ref = 2k`, flat through 1,500 steps), held-out KL descends continuously (`0.148 → 0.124` at 6k) and finishes lower after cooldown (`0.1008` vs. `0.1016`), while keeping the exact same learned units (`rsqrt` vs. `flat` median unit `|corr| = 0.974–0.975`, 98% > 0.8).

### 4.3 Long-horizon convergence floor (`ref = 2k`, `lr = 0.05`, `rsqrt`, `B = 16`, `clip = 0`, `b = +1.0` pinned)

| steps | tokens | train KL | held-out layer KL | L4 / L9 / L14 | e2e KL (64 docs) | e2e Δloss (64 docs) | `q_gain` max (L4 / L9 / L14) | ‖ΔWq‖ / ‖ΔWk‖ |
|---:|---:|---:|---:|---|---:|---:|---|---|
| 0 | 0 | — | 1.1142 | 1.006 / 1.465 / 0.872 | — | — | 1.76 / 1.84 / 1.38 | 0.002 / 0.002 |
| 2,000 | 16.4M | 0.1173 | 0.1117 | 0.121 / 0.118 / 0.096 | 0.0072 | +0.0062 | 4.28 / 4.50 / 3.97 | 0.985 / 1.145 |
| 4,000 | 32.8M | — | 0.1041 | 0.113 / 0.110 / 0.089 | 0.0068 | +0.0051 | 4.17 / 5.01 / 4.53 | 1.055 / 1.196 |
| 8,000 | 65.5M | 0.1039 | 0.1008 | 0.110 / 0.107 / 0.086 | 0.0067 | +0.0052 | 6.23 / 6.04 / 4.22 | 1.107 / 1.232 |
| 16,000 | 131.1M | 0.1007 | 0.0988 | 0.107 / 0.104 / 0.085 | 0.0066 | +0.0055 | 10.61 / 11.79 / 5.64 | 1.149 / 1.260 |
| **32,000** | **262.1M** | **0.0993** | **0.0971** | **0.106 / 0.103 / 0.083** | **0.0066** | **+0.0052** | **14.55 / 16.60 / 8.29** | **1.184 / 1.283** |

- **Exact prefix invariance & tight power-law asymptote:** before cooldown, `8k`, `16k`, and `32k` trace bit-for-bit identical eval trajectories (`0.1482` @ 2k, `0.1313` @ 4k, `0.1239` @ 6k, `0.1192` @ 8k, `0.1139` @ 12k). Final held-out layer KL fits $\text{KL}(S) = 0.0952 + 5.40\,S^{-0.762}$ (`RMSE = 0.00011`), placing `32k` (`0.0971`, zero overfitting after 62.5 epochs) within **~0.002 nats** of the extrapolated `~0.095` floor. End-to-end KL saturates even earlier (`0.0066–0.0067`, `+0.0052` Δloss on 64 docs by 4k–8k steps).
- **Basis lock-in:** units still reorganize between `2k` and `8k` (median `|corr| = 0.855–0.865`), then lock into a single converged basis (`16k → 32k` median `|corr| = 0.967–0.970`, 98–99% of units > 0.8).

### 4.4 Threshold frontier (`4k` steps × `B = 16` = 32.8M tokens, `ref = 2k`, `lr = 0.05`, `rsqrt`, 64-doc e2e)

| run | `b` | pin | pass rate | frozen layer KL | e2e KL (64 docs) | e2e Δloss | key PR | work PR | `fire_rate < 0.01` units (work share) |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| `r3_b-3_s4k` | −3.0 | True | 0.999 | **0.0067** | **0.0005** | **+0.0004** | — | 44.9 | — |
| `r3_b-1_s4k` | −1.0 | True | 0.856 | **0.0139** | **0.0011** | **+0.0009** | — | 26.8 | — |
| **`r3_b0_s4k`** | **0.0** | **True** | **0.490** | **0.0424** | **0.0027** | **+0.0027** | **15.9–17.2** | **23.6** | **0 / 3,072 (0.0%)** |
| `r3_b+1_s4k` | +1.0 | True | 0.144 | 0.1041 | 0.0068 | +0.0051 | — | 22.2 | 4 / 3,072 @ 8k (1.2%) → 124 / 3,072 @ 32k (5.9%) |
| `r3_b+2_s4k` | +2.0 | True | 0.010 | 0.1466 | 0.0094 | +0.0083 | **91.8–96.1** | 24.5 | **2,168 / 3,072 (88.4%)** |
| `r3_b+1_unpin_s4k` | +1.0 | False | 0.952 | **0.0062** | **0.0006** | **+0.0005** | — | 27.0 | — |

### 4.5 Key mechanistic finding: the SiLU negative-lobe (negative-skew) escape

1. **The `~0.095` layer KL floor at `b = +1.0` is purely the key-gating sparsity constraint, not an optimization or `DGALayer` bottleneck:** relaxing the gate to `b = -3.0` (or unpinning `b = +1.0`) recovers the original attention layer to **`0.0062–0.0067` layer KL (`0.0005` e2e KL, `+0.0004` Δloss — 99.6% of the untrained gap)** in just 4k steps.
2. **Pinning closes the mean-shift escape, but `SiLU`'s negative trough (`silu(x) < 0` for `x < 0`, min `−0.278` at `x ≈ −1.28`) creates a second, pin-proof escape under high `b` or extreme optimization:**
   - A channel satisfies `pin` (`E[z] = 0, std(z) = 1`) while putting a heavy negative tail (`p0.1 = -6.2, p5 = -2.0`) so the entire bulk of tokens sits strictly below `b` (`p50 = +0.30, p95 = +0.55, max = +0.85 < 1.0`).
   - Every token then produces a negative key (`frac(k < 0) = 1.000`), turning the rare negative tail (`silu(-5) ≈ 0`) vs. the negative-trough bulk (`silu(-0.7) ≈ -0.25`) into an inverted gate under softmax's additive shift invariance — amplified back to full strength by `rms_normalize` and/or growing `q_gain` (`14.5–16.6`).
   - At **`b = +2.0`**, this escape takes over completely: **70.6% of units (`2,168 / 3,072`) have `fire_rate < 0.01`** yet carry **88.4% of attention work**, with `key PR` exploding to `92–96 / 128`, median `cos(k, q) = -0.485`, and `cos(k, init) = 0.024`.
   - At **`b = +1.0` pushed to `32k` steps**, the same escape creeps in slowly: `fire_rate < 0.01` units jump 31× from **4 (0.1%) at 8k** to **124 (4.0%, 5.9% of work) at 32k**, driving `q_gain max` from `4.5 → 16.6` and `key PR` from `34 → 40` while shaving only `0.0037` off layer KL (`0.1008 → 0.0971`) with zero e2e KL gain (`0.0067 → 0.0066`).
   - At **`b = 0.0`** (`r3_b0_s4k`), **0 / 3,072 units escape**, `key PR` stays remarkably compact (`15.9–17.2`), ICA retention is much higher (`med cos(k, init) = 0.460` vs. `0.158` at 32k `b = +1.0`), and fidelity improves 2.5× (`0.0424` layer KL, `0.0027` e2e KL, `+0.0027` Δloss).

### 4.6 Qualitative `b = 0.0` vs. `b = +1.0` comparison & `b = 0.0` hyperparameter ratification

Direct side-by-side inspection of matched 4k × `B = 16` `rsqrt` twins (`r3_b0_s4k` vs. `r3_b+1_s4k`, `cards_olmicro-810m-base_r3_b0_s4k.md` vs. `cards_olmicro-810m-base_r3_b+1_s4k.md`) explains why `b = 0.0` is the natural operating point for pre-norm `SiLU`:

| metric (matched 4k × `B = 16` `rsqrt`) | `b = 0.0` | `b = +1.0` |
|---|---:|---:|
| frozen layer KL / e2e KL (64 docs) / Δloss | **0.0424 / 0.0027 / +0.0027** | 0.1041 / 0.0068 / +0.0051 |
| pass rate `frac(k > 0)` | 0.490 | 0.144 |
| share of `‖k‖²` energy in positive pass lobe (`k > 0`) | **91.6%** | 38.9% *(61.1% in negative dip)* |
| key PR (across channels per token) | **15.9–17.2** | 33–36 |
| median channel kurtosis of post-SiLU `k` / pos-token PR frac | 3.5 / 10.9% | **10.1 / 3.3%** |
| median `cos(k, init)` / `cos(q, init)` (all 3,072 units) | **0.460 / 0.552** | 0.276 / 0.461 |
| top-20 work units retaining `cos(k, init) > 0.4` | **48.4%** | 21.4% |
| median `cos(k, q)` (all 3,072 / top-20 work) | +0.496 / +0.367 | **+0.583 / +0.402** |
| negative-lobe escaped units (`fire_rate < 0.01`) | **0 / 3,072** | 2 @ 4k → 124 @ 32k |

By eye, `b = 0.0` produces crisp semantic and syntactic units across both top and mid-rank active channels (`L4 kv0 c87` cities/locations across all four lenses with `cos(k, q) = +0.73`, `L9 kv1 c97` urban/cities/suburb retaining `cos(k, init) = 0.69` where `b = +1.0` drifted to merge `hospitals`, `L9 kv1 c84` ecosystems/networks with `q_R = consisting · containing · comprised`, `L4 kv5 c18` fleets/armies/warfare, `L4 kv7 c52` opening-quote pronouns, `L4 kv0 c50` capitalized `"The"`, `L14 kv1 c21` `"the"`). `b = +1.0` buys a steeper spike-to-background step (`3.3%` vs. `10.9%` effective active tokens per channel), but puts 61% of `‖k‖²` into SiLU's negative dip and opens the negative-lobe escape.

**Ratification check at `b = 0.0`** (`2k` steps × `B = 16` = 16.4M tokens, `ref = 2k`, `rsqrt`, 64-doc e2e):

| run | change vs. `lr = 0.03`, unclipped | eval KL @ 1k | frozen layer KL | e2e KL (64 docs) | e2e Δloss | ‖ΔWq‖ / ‖ΔWk‖ |
|---|---|---:|---:|---:|---:|---|
| **`b0_lr3e2`** | **default (`lr = 0.03`, `clip = 0`, no penalties)** | 0.0701 | **0.0459** | **0.0029** | **+0.0026** | 0.821 / 0.885 |
| `b0_lr3e2_clip1` | `grad_clip = 1.0` | 0.0699 | 0.0459 | 0.0029 | +0.0028 | 0.822 / 0.885 |
| `b0_lr3e2_gwd1e2` | `gain_weight_decay = 1e-2` | 0.0701 | 0.0460 | 0.0029 | +0.0025 | 0.820 / 0.885 |
| `b0_lr3e2_gm03` | `gain_lr_mult = 0.33` | 0.0704 | 0.0461 | 0.0029 | +0.0025 | 0.821 / 0.887 |
| `b0_lr5e2` / `2e2` | `lr = 0.05` / `0.02` | 0.0878 / 0.0633 | 0.0464 / 0.0465 | 0.0029 / 0.0029 | +0.0028 / +0.0028 | — |
| `b0_lr8e2` / `1e2` | `lr = 0.08` / `0.01` | 0.1188 / 0.0619 | 0.0480 / 0.0496 | 0.0030 / 0.0032 | +0.0029 / +0.0029 | — |

The deeper `b = 0.0` basin shifts the optimal peak LR cleanly back to **`lr = 0.03`** (at `B = 16`), with no gradient clipping, no weight decay, no `z_loss`, and `gain_lr_mult = 1.0` sitting right at the optimum. **`b = 0.0` + `NorMuonH`/`NAdam` (`lr = 0.03`, `B = 16`, WSD+`rsqrt`) is ratified as the single authoritative recipe**, and obsolete flags/optimizers (`--schedule`, `--lr-shape`, `--grad-clip`, `--min-lr-ratio`, `--warmup-cap`, `--no-pin`, `--z-loss`, `--weight-decay`, `--key-space`, `AdamW`/`normuonh-free`) are removed from the codebase.

---

## 5. Ratified `b = 0.0` NoPE retrofit on a partial-RoPE model: Qwen3.5-2B

*Applying the ratified recipe (`b = 0.0`, `NorMuonH` + `NAdam`, `lr = 0.03`, `B = 16`, WSD+`rsqrt` with `ref = 2k`, `4k` steps = 32.8M tokens) on a 4,096-doc BF16 cache of `Qwen/Qwen3.5-2B` (all 6 full-attention layers `L3, L7, L11, L15, L19, L23`, removing 64-dim partial RoPE → NoPE, 100% of 256 dims gated; `data/summary/distill_qwen3.5-2b_ica_b+0.0_s4000_ref2k.md`, `data/summary/cards_qwen3.5-2b_ica_b+0.0_s4000_ref2k.md`).*

### Results (`64` held-out docs e2e, `16` per-layer)

| run | recipe | init e2e KL (Δloss) | frozen e2e KL (Δloss) | gap closed | mean layer KL | pass rate | key PR |
|---|---|---:|---:|---:|---:|---:|---:|
| §1 post-norm baseline | `b=+1.0`, NoPE, Adam 1k (2M tok) | .254 (+.231) | .038 (+.034) | 85% | .15–.27 | .13–.15 | 9–20 |
| §2 pre-norm SiLU (`b=+1.0`) | `b=+1.0`, NoPE, `NorMuonH` 1k (2M tok) | .261 (+.245) | .0321 (+.0255) | 90% | .1801 | .15 | 24–33 |
| **§5 ratified `b = 0.0` (`4k` `rsqrt`)** | **`b=0.0`, NoPE, `NorMuonH` 4k (32.8M tok)** | **.1888 (+.1756)** | **.0077 (+.0042)** | **97.6%** | **.0567** | **.50–.54** | **27–34** |

Per-layer frozen attention KL and per-head spread (`train 0.0552` vs. `eval 0.0567`, zero overfitting, `0 / 3,072` negative-lobe escapes, `90.3–92.7%` of `‖k‖²` in the positive pass lobe):

| layer | init KL → final KL | per-head KL range (8 heads) | key PR / work PR | `q_gain` med / max | `cos(k, init)` / `cos(q, init)` |
|---|---:|---|---:|---:|---:|
| L3 | `0.8920 → 0.0971` | `0.045–0.153` | 27.0 / 49.4 | 1.42 / 6.97 | 0.40 / 0.51 |
| L7 | `0.9037 → 0.1144` | `0.026–0.310` *(h5: `0.310`, h6: `0.213`)* | 28.4 / 46.9 | 1.55 / 5.78 | 0.42 / 0.56 |
| L11 | `0.8820 → 0.0465` | `0.029–0.066` | 33.6 / 49.3 | 1.58 / 3.72 | 0.42 / 0.56 |
| L15 | `0.9726 → 0.0332` | `0.020–0.043` | 30.5 / 43.4 | 1.65 / 4.31 | 0.45 / 0.58 |
| L19 | `1.1555 → 0.0279` | `0.017–0.066` | 28.0 / 56.8 | 1.49 / 3.53 | 0.41 / 0.55 |
| L23 | `0.8564 → 0.0209` | `0.009–0.038` | 27.3 / 56.4 | 1.33 / 6.03 | 0.35 / 0.42 |

### Key observations

- **Removing partial RoPE + adding `b = 0.0` key SiLU costs only `+0.0042` nats end-to-end (`0.0077` e2e KL)** — 6.1× lower Δloss than §2 (`+0.0255`) and 4.2× lower e2e KL (`0.0321`), with identical pinned vs. frozen e2e KL (`0.0077` / `0.0077`).
- **The residual RoPE-removal cost is tightly localized to early layers — especially two heads in L7:** L11–L23 drop to **`0.0209–0.0465`** layer KL (matching or beating natively-NoPE Olmicro-810M's `0.037–0.047`!), whereas L3 (`0.0971`) and L7 (`0.1144`, where just two heads `h5 = 0.310` and `h6 = 0.213` carry over half the layer's KL) hold almost all of the remaining NoPE gap.
- **Clean units, zero escapes, and preserved nullspace sink recruitment:** `0 / 3,072` units hit `fire_rate < 0.01`, `pos_energy_share` stays at `90–93%`, `q_gain` stays tame (`max ≤ 7.0`), ICA retention stays high (`med cos(k, init) = 0.405`, `cos(q, init) = 0.533`), nullspace channels still absorb heavy sink/structural roles (`L15 kv1 c251` takes `11.7%` of `kv1` work at `cos(k, init) = 0.00`), and mid-rank/featured units read cleanly across languages and contexts (`L3 kv1 c72` bilingual *phenomenon / 现象 / catastrophic / occurring*, `L7 kv1 c24` bilingual *immediate / 立刻 / 立即 / 马上*, `L15 kv0 c177` temporal *-era → recent / 近期*, `L23 kv0 c114` *aka / 简称*, `L3 kv0 c141` multi-token proper names, `L7 kv0 c116` acronym/entity retrieval).

---

## 6. Triply Gated Attention (condition `S`, `--q-gate`: Q+K pre-norm SiLU)

*Testing whether adding a second pre-norm SiLU gate to the query side (`q = HeadRMSNorm_q(F.silu(pin_q(W_q x) - b))`, `k = rms_normalize(F.silu(pin_k(W_k x) - b))`, matching `pretrain-experiment` condition `S`) makes the query side of retrofitted units as sparse and one-sided as the key side, with both `(q_pin_mean, q_pin_var, b)` and `(k_pin_mean, k_pin_var, b)` folded cleanly into frozen linear+bias layers at export.*

### 6.1 Hyperparameter and threshold screen (`allenai/olmicro-810m-base`, `2k` × `B = 16`, `ref = 2k`, `rsqrt`, 64-doc e2e)

| run | `b` | `lr` | init layer KL | eval KL @ 1k | frozen layer KL | e2e KL (64 docs) | e2e Δloss | `neg_qg` | `max \|q_gain\|` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `tga_b-1_lr3e2` | −1.0 | 0.03 | 1.028 | 0.0607 | **0.0408** | **0.0029** | **+0.0028** | 2.6% | 15.49 |
| **`tga_b0_lr5e2`** | **0.0** | **0.05** | 0.978 | 0.1613 | **0.1054** | **0.0082** | **+0.0078** | 4.0% | 13.19 |
| `tga_b0_lr3e2` | 0.0 | 0.03 | 0.978 | 0.1566 | 0.1073 | 0.0085 | +0.0083 | 2.7% | 12.73 |
| `tga_b0_lr8e2` | 0.0 | 0.08 | 0.978 | 0.1948 | 0.1079 | 0.0083 | +0.0081 | 5.7% | 13.52 |
| `tga_b0_lr2e2` | 0.0 | 0.02 | 0.978 | 0.1573 | 0.1110 | 0.0087 | +0.0085 | 2.1% | 12.03 |
| `tga_b0_lr1e2` | 0.0 | 0.01 | 0.978 | 0.1665 | 0.1228 | 0.0097 | +0.0090 | 1.4% | 10.33 |
| `tga_b+1_lr3e2` | +1.0 | 0.03 | 1.476 | — | 0.2683 | 0.0202 | +0.0190 | 2.2% | 15.93 |

Adding the query SiLU roughly doubles the `b = 0.0` layer KL basin depth (`0.0459 → 0.1054` at `2k` steps, matching DGA `b = +1.0`'s `~0.112` depth) and shifts optimal peak LR from `0.03` (DGA `b = 0.0`) up to **`lr = 0.05`** (matching DGA `b = +1.0`). Relaxing TGA to `b = -1.0` (`0.0408` layer KL, `0.0029` e2e KL) matches DGA `b = 0.0` fidelity, whereas pushing TGA to `b = +1.0` degrades sharply (`0.2683 / 0.0202`).

### 6.2 Main `b = 0.0` TGA vs. DGA comparison (`lr = 0.05` for TGA, `lr = 0.03` for DGA, `B = 16`, `ref = 2k`, `rsqrt`, 64-doc e2e)

| model | cond (`steps`) | init e2e KL (Δloss) | frozen layer KL | frozen e2e KL (Δloss) | `q_pos_E` | `q_PR` | `q_kurt` | `cos(k, q)` (`>0.3`) | `cos(k,0)` / `cos(q,0)` | `neg_qg` | `max \|qg\|` |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Olmicro-810M | DGA `s` (`4k`) | .095 (+.089) | **0.0424** | **0.0027 (+0.0027)** | 68.4% | 18.3 | 0.21 | +0.496 (75.2%) | **0.460 / 0.552** | 0.2% | 4.64 |
| Olmicro-810M | TGA `S` (`4k`) | .058 (+.055) | 0.0977 | 0.0079 (+0.0070) | **93.3%** | **9.8** | **2.09** | **+0.525** (73.8%) | 0.278 / 0.425 | **4.3%** | **15.47** |
| Olmicro-810M | TGA `S` (`16k`) | .058 (+.055) | 0.0923 | 0.0075 (+0.0069) | — | — | — | — | — | — | — |
| Qwen3.5-2B | DGA `s` (`4k`) | .189 (+.176) | **0.0567** | **0.0077 (+0.0042)** | 54.3% | 38.4 | 0.29 | +0.274 (47.0%) | **0.405 / 0.533** | 0.2% | 6.97 |
| Qwen3.5-2B | TGA `S` (`4k`) | .355 (+.361) | 0.0882 | 0.0136 (+0.0101) | **93.3%** | **15.1** | **2.36** | **+0.346** (55.0%) | 0.203 / 0.357 | **4.9%** | **17.03** |

Per-layer frozen TGA `4k` attention KL (pinned = frozen to 4 decimals everywhere, `0 / 3,072` dead `fire_rate < 0.01` escapes on both `k` and `q`):
- **Olmicro-810M (`4k` → `16k`):** L4 `0.1039 → 0.0992`, L9 `0.1062 → 0.1004`, L14 `0.0829 → 0.0774`; `key PR = 18.0–18.9` (`19.0–20.0` at `16k`), `work PR = 18.4–20.1 / 128` (`19.4–20.8` at `16k`).
- **Qwen3.5-2B (`4k`, 97.2% gap closed):** L3 `0.1253`, L7 `0.1415`, L11 `0.0871`, L15 `0.0743`, L19 `0.0580`, L23 `0.0429`; `key PR = 31.2–37.3`, `work PR = 33.1–38.2 / 256` (down from DGA's `43.4–56.8`).

### 6.3 Key qualitative finding: crisp sparse queries in the bulk, high-`|q_gain|` linearization takeover in the top work ranks

Direct inspection of `cards_olmicro-810m-base_tga_b+0.0_s4000_ref2k.md` and `cards_qwen3.5-2b_tga_b+0.0_s4000_ref2k.md` reveals a sharp two-regime split between the normal-gain bulk (`0 < q_gain ≤ 4`) and a small high-gain tail (`|q_gain| > 4`):

1. **In the normal-gain bulk (`~93–94%` of units), TGA succeeds in making queries genuinely one-sided and sparse:**
   - Positive-lobe query energy rises from `68.4%` (Olmicro) / `54.3%` (Qwen3.5-2B) under DGA to **`93.3%`** on both models; query PR drops by more than half (`18.3 → 9.8` on Olmicro, `38.4 → 15.1` on Qwen3.5-2B); query excess kurtosis jumps 8–10× (`~0.25 → 2.1–2.4`).
   - Normal-gain units maintain strong `cos(k, q)` (`+0.560` Olmicro, `+0.383` Qwen3.5-2B) and yield readable asymmetric and symmetric query–key pairs on Olmicro: e.g., `L4 kv1 c18` (`qg = +1.41`, determiner queries *amongst · The · their · the · a* attending to noun/adjective keys *gigantic · superstar · hefty · princess*), `L4 kv6 c45` (`qg = +1.12`, closing-punctuation newlines `');\n\n · ");\n\n` attending to paragraph breaks), `L4 kv1 c0` (`cos(k, q) = +0.64`, *readers · Blog · SEO*), `L9 kv0 c39` (`cos(k, q) = +0.58`, *monitoring · administrators*), and `L14 kv3 c35` (`cos(k, q) = +0.73`, *infrastructure · underground · tunnels · walls*).
2. **However, a small high-`|q_gain|` / negative-`q_gain` tail (`5.8%` on Olmicro, `6.9%` on Qwen3.5-2B) takes over the top work ranks (`62.5%` of top-10 work units per KV head on Olmicro, `93.3%` on Qwen3.5-2B; `22.8%` / `21.3%` of total attention work):**
   - On these `|q_gain| > 4` units (often flipping `q_gain < 0`, up to `−11.08` and `|q_gain| = 15.5–17.0`), `cos(k, q)` collapses to **`+0.048` (Olmicro) / `+0.016` (Qwen3.5-2B)**, query firing rate pushes up to `0.58–0.73`, and `top +q` flattens to `+1.5..+2.4` instead of sharp spikes.
   - Mechanistically, because TGA removes the linear negative query half-space that the pretrained linear-query teacher used for broad/repulsive/sink-like attention, distillation recovers linear/repulsive query terms by pushing `q` into a right-skewed flat positive plateau and amplifying `|q_gain|` to `7–17` (often negative).
   - By eye, this degrades the top-work cards (e.g., Olmicro `L4 kv0 c126`/`c127` with `qg = +9.75 / +9.11` and `cos(k, init) = +0.14 / -0.06`; Qwen3.5-2B `L3 kv0 c47` `qg = +8.30`, `L15 kv0 c114` `qg = -8.19`, `L19 kv0 c77` `qg = -11.08`, where `S`-lens reads fill with boilerplate/outlier tokens even when `q_R` retains coarse syntactic structure such as determiners on `L15 kv0 c220` / `L19 kv1 c13` or prepositions on `L23 kv1 c125`).
3. **Retrofit verdict:** For retrofitting a pretrained bipolar-query teacher, **DGA (condition `s`, key-only `b = 0.0`, `lr = 0.03`) remains the authoritative default** — roughly half the KL, ~2× better ICA retention, and no high-`|q_gain|` takeover of top-work units. `--q-gate` stays available as an opt-in condition-`S` mode.

### 6.4 Follow-up ablations on Olmicro-810M: `q_gain > 0` (`--positive-q-gain`) and unpinned `q` (`--no-pin-q`)

*Testing whether constraining `q_gain > 0` (post-step projection onto `[1e-4, +inf)`) and/or removing zero-mean pinning on queries (`--no-pin-q`, keeping keys pinned at `b = 0.0`) eliminates the top-rank high-gain takeover on `allenai/olmicro-810m-base` (`4k × B = 16`, `ref = 2k`, `rsqrt`, 64-doc e2e).*

| variant (`4k`, `b = 0.0`) | `lr` | layer KL | e2e KL (Δloss) | `q_pos_E` | `q_kurt` | `q_rate` med | `pos-tok PR` | twin-key heads | top-10 `\|qg\|>4` | top-10 `cos(k,0)/cos(q,0)` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DGA (`s`, K-only) | 0.03 | **0.0424** | **0.0027 (+0.0027)** | 64.6% | 0.21 | 0.57 | 17.4% | **0 / 24** | **1.2%** | 0.282 / 0.534 |
| TGA pinned `q`, free `q_gain` | 0.05 | 0.0977 | 0.0079 (+0.0070) | 93.3% | 2.11 | 0.53 | 13.6% | 24 / 24 | 62.5% | 0.142 / 0.191 |
| TGA pinned `q`, **`q_gain > 0`** | 0.05 | 0.0993 | 0.0079 (+0.0069) | 93.3% | **2.21** | **0.52** | **13.6%** | 24 / 24 | 63.3% | 0.135 / 0.192 |
| TGA **unpinned `q`, `q_gain > 0`** | 0.03 | **0.0601** | **0.0043 (+0.0037)** | 99.1% | 0.97 | 0.84 | 24.3% | **0 / 24** | **10.4%** | **0.431 / 0.689** |
| TGA **unpinned `q`, free `q_gain`** | 0.03 | **0.0601** | **0.0043 (+0.0039)** | 99.1% | 0.98 | 0.84 | — | **0 / 24** | 11.2% | 0.428 / 0.683 |
| TGA unpinned `k` + `q`, `q_gain > 0` *(escaped)* | 0.03 | 0.0146 | 0.0008 (+0.0009) | ~100% | 0.54 | 0.98 | — | — | — | *(K: `rate=1.000`, `+3.11σ`, `key PR=60–76`)* |

*(2k Olmicro LR screens: pinned `q_gain > 0` peaks at `lr = 0.05` [`0.1067` vs. `0.1084` @ `0.03`, `0.1096` @ `0.08`; `b = -1.0` gives `0.0425 / 0.0030`]; canonical unpinned-Q `q_gain > 0` forms a clean U-curve peaking at **`lr = 0.03`**: `0.0725` @ `0.01` [e2e `0.0049`], `0.0669` @ `0.02` [`0.0045`], **`0.0659` @ `0.03` [`0.0045`]**, `0.0663` @ `0.05` [`0.0045`, `max q_gain` rising `17.9 → 21.9`].)*

Three sharp mechanistic findings emerge from direct unit inspection (`cards_olmicro-810m-base_tga_posqg_b+0.0_s4000_ref2k.md`, `cards_olmicro-810m-base_tga_unpinq_posqg_s4000_ref2k.md`):

1. **Constraining `q_gain > 0` under pinned `q` costs almost nothing (`0.0977 → 0.0993`, e2e unchanged at `0.0079`) and cleans up the previously negative-`q_gain` units** (`2.6%` shut off cleanly to the `1e-4` floor; former `qg < -4` slots such as `L4 kv6 c59` `−10.25 → +2.10` and `L4 kv6 c80` `−8.41 → +0.80` jump to `cos(k, q) = +0.45..+0.49`), with zero negative-lobe escapes (`dead k = 0.00%, dead q = 0.00%`).
2. **However, the dominant top-10 high-`q_gain` takeover (`63.3%`) persists under `q_gain > 0` because of *zero-mean query pinning (`pin_q`)*:** across **24 / 24 KV heads**, `E[z_q] = 0` forbids any single channel from acting as an always-on universal/sink query (whereas pretrained Olmicro's ICA queries naturally have `|mean|/std` up to `4.6σ` on sink channels). Distillation circumvents `pin_q` by building **complementary twin-key pairs** with nearly identical keys (`cos(k_1, k_2) = +0.960..+0.997`), negatively skewed anti-correlated queries (`cos(q_1, q_2) = -0.27..-0.56`, `q_skew ≈ -0.9`), and `q_gain = +7..+15` (e.g. `L4 kv0 c126` & `c127` share the exact same `'The'` key at `cos(k_1, k_2) = +0.995` while splitting queries into *"not `.`"* vs *"`.` / `\n\n`"*). The same twin-key pairs appear in 12 / 12 KV heads of unconstrained Qwen3.5-2B TGA.
3. **Unpinning `q` (`--no-pin-q`) eliminates all 24 / 24 twin-key pairs (`24/24 → 0/24`), slashes KL (`0.0993 → 0.0601`, e2e `0.0079 → 0.0043`), lifts top-10 ICA retention above DGA (`cos(k,0) = 0.431`, `cos(q,0) = 0.689`), and makes `q_gain < 0` vanish even without `--positive-q-gain` (`0.1%`, `min = -0.26`) — but opens two classic SiLU escapes on `q`:**
   - **Global positive drift toward linear:** median pre-SiLU `mean/std` drifts to `+0.95σ` (`q_rate` median `0.84`, `pos-tok PR` rises `13.6% → 24.3%`, e.g. `L4 kv0 c84` at `rate = 0.94`, `L14 kv1 c62` at `rate = 0.98`), trading away much of TGA's query sparsity.
   - **SiLU negative-lobe sign-flip escape on repulsive queries:** under `q_gain > 0`, a small subset of repulsive channels (`L4 kv0 c21` `qg = +23.36`, `L9 kv0 c117` `qg = +13.41`) shift `q_pre` to `-0.64 ± 0.28` (`rate = 0.01`) so 99% of tokens sit in SiLU's `(-0.278, 0)` negative trough, then multiply by `q_gain = +13..+23` to synthesize a full-strength negative query (`q_eff rms = 4.2`) while staying strictly `q_gain > 0`.
4. **Pinning `k` remains mandatory under TGA:** leaving both `k` and `q` unpinned triggers a total softmax shift escape (`K` median `mean/std = +3.11σ`, `rate = 1.000`, `key PR = 60–76`, `k_kurt = 0.48`, dragging `Q` to `+1.87σ`, `rate = 0.980`, `q_gain` median `7.39` / max `61.50`, `layer KL = 0.0146`, `e2e KL = 0.0008`), because softmax's shift invariance on keys holds for any query gate.
5. **Ratified as the single canonical architecture:** direct key audits on both models confirm canonical TGA has **0.00% escaped keys** — with *lower* key negative-lobe energy (`7.4%` vs. `8.6%` Olmicro; `6.8%` vs. `8.7%` Qwen3.5-2B) and half as many negatively-skewed keys on Qwen (`9.1%` vs. `19.7%`) — while turning `95–98%` of queries from two-sided near-Gaussian (`q_kurt ≈ 0.2`) into clean one-sided units (`99%` positive energy, higher `cos(k, q)` and top-10 retention on both models) at the exact same `lr = 0.03` optimum (`data/summary/cards_olmicro-810m-base_tga_s4000.md`). **Unpinned `q` (`q_gain > 0`) + pinned `k` (`b = 0.0`, `lr = 0.03`) is therefore ratified as the sole architecture in `tga-retrofit`**, and the intermediate dials (`--no-pin-q`, `--positive-q-gain`, `--no-q-gate`, `--threshold`) are removed.

---

## 7. Stage 1 basis ablation: `ica` vs. `skew-ica` vs. `joint-ica` vs. `native` (Olmicro-810M-base)

*Testing alternatives to standard key-only `logcosh` FastICA across both DGA (`s`) and canonical TGA (`S`, unpinned `q`, `q_gain > 0`) at matched `4k × B = 16`, `b = 0.0`, `lr = 0.03`, `ref = 2k`, `rsqrt`, 64-doc e2e:*
- **`ica`**: standard symmetric `logcosh` FastICA on whitened keys (`fit_ica_subspace`).
- **`skew-ica`**: direct SiLU-energy-asymmetry orthogonal contrast $\max \sum_i (\mathbb{E}[\operatorname{SiLU}(y_i)^2] - \mathbb{E}[\operatorname{SiLU}(-y_i)^2])^2$ on whitened keys (`fit_skew_ica_subspace`), directly targeting one-sided tails rather than even `logcosh`.
- **`joint-ica`**: balanced Q+K `logcosh` ICA (`fit_joint_ica_subspace`, `mode="joint"`) using $M = \Lambda^{1/4} V^\top C_K^{-1/2}$ (so $MK$ and $M^{-\top} Q$ share identical diagonal covariance $\Lambda^{1/2}$) and optimizing a shared $R \in O(r)$ on joint `logcosh(K) + logcosh(Q)` (which boosts held-out untrained `Q` kurtosis 2–13× across L4/L9/L14).
- **`skew-joint-ica`**: balanced Q+K L1 SiLU-energy-asymmetry ICA (`fit_joint_ica_subspace`, `mode="skew-joint"`), maximizing $\sum_i (|a_{K,i}| + |a_{Q,i}|)$ in the balanced Q+K frame (L1 avoids the L2 collapse onto 1–2 channels, boosting held-out `K` and `Q` skew above `joint-ica` with 80–91% natural K–Q skew-sign agreement).
- **`native`**: unrotated pretrained coordinates ($W = I$, skew-oriented).

### 7.1 Quantitative grid (`4k` × `B = 16`, `b = 0.0`, `lr = 0.03`, 64-doc e2e)

| run | init lKL / e2e | final lKL | final e2e KL (Δloss) | `dWq / dWk` | `key PR` / `work PR` | `k_kurt` (`tPR`) | `q_kurt` (`q_negE`) | `cos(k,q)` | `ki / qi` | T10 `ki / qi` |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| DGA `ica` | 0.808 / .095 | 0.0424 | 0.0027 (+0.0026) | 0.915 / 0.987 | **15.8–17.3** / 20–26 | **3.45** (**10.9%**) | 0.21 (22.8%) | **+0.496** | 0.532 / 0.624 | 0.374 / 0.645 |
| DGA `skew-ica` | 0.721 / .096 | 0.0423 | 0.0027 (+0.0024) | **0.885** / 0.955 | 16.0–17.4 / **19–25** | 3.23 (11.2%) | 0.18 (21.8%) | +0.490 | 0.568 / **0.657** | 0.420 / **0.681** |
| DGA `joint-ica` | 0.777 / .120 | 0.0424 | 0.0027 (+0.0026) | 0.943 / 0.951 | 16.1–17.5 / 20–26 | 3.43 (11.0%) | **0.22** (21.3%) | +0.492 | 0.570 / 0.611 | **0.467** / 0.539 |
| DGA `skew-joint-ica` | **0.694** / .115 | **0.0421** | **0.0026 (+0.0019)** | 0.918 / **0.944** | 16.3–17.5 / 21–26 | 3.24 (11.2%) | 0.20 (21.8%) | +0.485 | **0.578** / 0.623 | 0.460 / 0.528 |
| DGA `native` | 0.701 / **.070** | 0.0429 | 0.0027 (+0.0022) | 1.047 / 1.035 | 17.4–18.5 / 21–27 | 2.95 (11.7%) | 0.14 (22.1%) | +0.484 | 0.483 / 0.497 | 0.459 / 0.473 |
| TGA `ica` | 0.900 / .087 | 0.0601 | 0.0043 (+0.0037) | 0.961 / 1.072 | **16.9–18.1** / 23–25 | **2.94** (**12.0%**) | 1.01 (5.4%) | **+0.545** | 0.438 / 0.561 | 0.431 / 0.689 |
| TGA `skew-ica` | 0.792 / .100 | 0.0600 | **0.0041** (+0.0034) | **0.924** / 1.040 | 17.1–18.2 / **22–25** | 2.85 (12.1%) | 0.96 (5.5%) | +0.534 | 0.485 / **0.590** | **0.543 / 0.716** |
| TGA `joint-ica` | 1.055 / .160 | 0.0601 | 0.0042 (+0.0038) | 1.002 / 1.017 | 17.2–18.4 / 22–25 | 2.91 (12.0%) | **1.04** (5.6%) | +0.536 | **0.509** / 0.535 | 0.511 / 0.576 |
| TGA `skew-joint-ica` | **0.675 / .084** | **0.0594** | 0.0042 (**+0.0033**) | 0.980 / **1.014** | 17.3–18.3 / 23–25 | 2.80 (12.3%) | 1.02 (6.1%) | +0.527 | 0.504 / 0.538 | 0.488 / 0.560 |
| TGA `native` | 1.084 / .117 | 0.0608 | 0.0043 (+0.0035) | 1.100 / 1.091 | 18.4–19.1 / 24–27 | 2.58 (12.7%) | 0.87 (5.6%) | +0.531 | 0.420 / 0.416 | 0.392 / 0.412 |

### 7.2 Key observations (alignment and by-eye reads)

1. **All four bases reach nearly identical KL (`0.0423–0.0429` DGA, `0.0600–0.0608` TGA), yet converge to genuinely distinct factorizations:**
   - Cross-basis median `max |corr|` of trained post-SiLU keys across `{ica, skew-ica, joint-ica}` is only `0.53–0.60` (`14–22% > 0.8`), and vs. `native` is `0.47–0.50` (`7–9% > 0.8`).
   - Within the same starting basis, `DGA` vs. `TGA` stay strongly aligned (`med max |corr| = 0.74–0.75`, `36–40% > 0.8` for all three ICA variants, dropping to `0.645` / `15.8% > 0.8` for `native`).
2. **`skew-ica` is the closest geometric match to SiLU distillation:** it achieves the lowest init and final KL on both DGA and TGA, lowest `work PR`, smallest `‖ΔW‖`, highest top-10 init retention (`T10 ki = 0.543, qi = 0.716` on TGA; `DGA vs. TGA` `39.7% > 0.8`), and textbook-crisp semantic cards (`TGA skew-ica L4 kv0 c121` *alliances · collaborations · shared · mutual · between*, `L4 kv0 c6` *Assistant · services · support · aide*, `L9 kv1 c82` *chemicals · salt · commodities · alcohol · oil · plastics*, `DGA skew-ica L4 kv0 c39` *girl · woman · daughters · Pregnancy · her · she*).
3. **`skew-joint-ica` achieves the lowest init and final KL on both DGA and TGA** — slashing untrained TGA layer KL by 25% (`0.900 → 0.675`, e2e `0.087 → 0.084`) before a single gradient step, breaking `0.060` final layer KL on TGA (`0.0594`, `+0.0033` Δloss), hitting `0.0421 / 0.0026 (+0.0019)` on DGA, and achieving the highest `DGA ↔ TGA` alignment (`0.754`, `40.1% > 0.8`) with crisp four-lens semantic units (`TGA L4 kv0 c39` time periods/chronological, `L4 kv0 c70` weekdays/Monday/schedules, `L9 kv1 c62` daughters/girls/herself/schooling, `L9 kv1 c84` sectors/investigations matching across both DGA and TGA, `DGA L4 kv0 c108` prose/texts/writings).
4. **`joint-ica` (`logcosh`) also yields crisp semantic units and the highest final `q_kurt` (`1.04` on TGA, `0.22` on DGA)** (`TGA joint-ica L9 kv1 c74` *expensive · payments · money · wealth · dollars*, `L4 kv0 c30` *heating · temperatures · environmental · pollution*, `DGA joint-ica L4 kv0 c46` *estimate · measuring · averages · percentile*, `L4 kv0 c34` *movie · film · cartoon · subtitles · Hollywood*), at the cost of higher init KL (`1.055` TGA) and slightly lower `cos(q, init)` (`0.535` vs. `0.590`).
5. **Standard `ica` (`logcosh` FastICA) retains the sharpest keys (`k_kurt = 3.45 / 2.94`, lowest `key PR`, highest `cos(k, q)`) and fits ~5–10× faster** than iterative orthogonal optimization — keeping it as the default Stage 1 basis, with `skew-ica`, `joint-ica`, and `skew-joint-ica` available via `--basis`.
6. **Under `NorMuonH` + `b = 0.0` (4k steps), `native` self-organizes far better than in §1's Adam 1k `b = +1.0` run, but still trails all four ICA starts:** `native` produces real mid-rank semantic units by rotating away from its init (`TGA native L4 kv0 c48` *warrior · resident · persona · human · who* at `ki = 0.31`, `DGA native L9 kv1 c81` *supplies · cheapest · shipment · storage*), yet finishes with lower key/query kurtosis (`2.58 / 0.87` TGA), higher `key/work PR` (`+1.5–2.0` channels), larger `‖ΔW‖` (`1.05–1.10`), and noticeably blurrier top-rank cards (`TGA native L9 kv0 c70`, `L14 kv1 c57`/`c90`).

### 7.3 Tiebreaker on `Qwen/Qwen3.5-2B` (`head_dim = 256`, partial RoPE): `ica` vs. `skew-joint-ica` under canonical TGA

*Testing whether `skew-joint-ica`'s Olmicro fidelity advantage carries over to a partial-RoPE `head_dim = 256` (`G = 4`) model before deciding the default Stage 1 basis (`2k × B = 16`, `b = 0.0`, `lr = 0.03`, `ref = 2k`, `rsqrt`, 64-doc e2e).*

**Stage 1 held-out calibration (`L3, L11, L23 kv0`):**

| layer | basis | `K` kurt / `\|skew\|` | `Q` kurt / `\|skew\|` | same skew sign | split-half `\|cos\|` |
|---|---|---:|---:|---:|---:|
| L3 `kv0` (`r=256`) | **`ica`** | **4.88 / 0.83** | 0.14 / 0.13 | 71.5% | **0.65** |
| L3 `kv0` | `skew-ica` | 0.88 / 0.34 | 0.14 / 0.13 | 70.7% | 0.41 |
| L3 `kv0` | `joint-ica` | 1.49 / 0.49 | **0.92 / 0.24** | **82.8%** | 0.44 |
| L3 `kv0` | `skew-joint-ica` | 1.27 / 0.62 | 0.51 / 0.16 | 81.2% | 0.31 |
| L11 `kv0` (`r=251`) | **`ica`** | **0.62** / 0.26 | 0.54 / 0.17 | 76.5% | **0.43** |
| L11 `kv0` | `skew-ica` | 0.18 / 0.15 | **0.75 / 0.22** | 63.7% | 0.33 |
| L11 `kv0` | `joint-ica` | 0.31 / 0.20 | 0.59 / 0.20 | 74.9% | 0.27 |
| L11 `kv0` | `skew-joint-ica` | 0.25 / **0.30** | 0.57 / 0.21 | **78.1%** | 0.26 |
| L23 `kv0` (`r=252`) | **`ica`** | **5.16 / 0.93** | 0.30 / 0.24 | 77.4% | **0.75** |
| L23 `kv0` | `skew-ica` | 0.53 / 0.28 | 0.12 / 0.17 | 55.6% | 0.39 |
| L23 `kv0` | `joint-ica` | 1.66 / 0.48 | **1.08 / 0.34** | **88.9%** | 0.33 |
| L23 `kv0` | `skew-joint-ica` | 0.59 / 0.41 | 0.65 / 0.26 | 66.3% | 0.24 |

**Trained canonical TGA (`2k`, `b = 0.0`, `lr = 0.03`, 64-doc e2e) vs. earlier pinned TGA (`4k`) & DGA (`4k`):**

| run | init lKL / e2e | final lKL | final e2e KL (Δloss) | `key PR` | `k_kurt` (`tPR`) | `q_kurt` (`q_negE`) | twins | `ki / qi` | T10 `ki / qi` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen DGA `ica` (`4k`) | 0.944 / .189 | **0.0567** | **0.0077 (+0.0042)** | 27–34 | 3.62 (10.7%) | 0.28 (36.2%) | 0/12 | 0.405 / 0.533 | 0.238 / 0.461 |
| Qwen TGA pinned `ica` (`4k`) | 0.927 / .355 | 0.0882 | 0.0136 (+0.0101) | 31–37 | — | 2.36 (—) | 12/12 | 0.203 / 0.357 | 0.098 / 0.084 |
| **Qwen TGA canon `ica` (`2k`)** | 1.122 / .248 | 0.0767 | **0.0107** (+0.0076) | **28–34** | **3.67 (11.0%)** | 1.14 (**2.1%**) | **0/12** | 0.407 / **0.575** | 0.411 / **0.555** |
| Qwen TGA canon `joint-ica` (`2k`) | 1.051 / .209 | 0.0762 | 0.0108 (+0.0075) | 29–34 | 3.38 (11.4%) | **1.38** (2.4%) | **0/12** | **0.489** / 0.507 | 0.441 / 0.481 |
| Qwen TGA canon `skew-joint` (`2k`) | **0.654 / .126** | **0.0761** | 0.0108 (**+0.0074**) | 31–35 | 3.08 (11.9%) | 1.26 (2.3%) | **0/12** | 0.462 / 0.479 | **0.443** / 0.450 |

- **Canonical TGA (`unpinned Q + q_gain > 0`) transfers cleanly to Qwen3.5-2B:** in half the steps (`2k` vs. `4k`), it eliminates all `12 / 12` twin-key pairs (`12/12 → 0/12`), lifts top-10 init retention 4–6× (`ki 0.098 → 0.411`, `qi 0.084 → 0.555`), keeps `q_negE` escapes down to just `2.1%`, and cuts e2e KL from `0.0136 → 0.0107` (`+0.0101 → +0.0076` Δloss).
- **Decision on Stage 1 default — ratify standard `ica` (`logcosh` FastICA) as the sole Stage 1 basis:** `joint-ica` outperforms `skew-joint-ica` on Qwen (`k_kurt 3.38` vs. `3.08`, highest `q_kurt = 1.38`, `ki = 0.489`, crisp pairs such as `L15 kv0 c79` *eligible/qualified ← young/teenager/novice* and `c81` *here/blog ← our/我们的*), while `skew-joint-ica` slashes untrained Qwen TGA init KL nearly in half (`1.122 → 0.654`). Still, balanced Q+K weighting dilutes Qwen's super-heavy-tailed `L3`/`L23` keys (`split-half 0.65/0.75 → 0.33–0.44`), and after `2k` steps final KL ties across all three (`0.0761–0.0767`) while standard `ica` finishes with the sharpest keys (`k_kurt 3.67`, `key PR 28–34`) and highest `cos(q, init)` (`0.575`, `data/summary/cards_qwen3.5-2b_tga_s2000.md`). The alternative `--basis` ablations are therefore retired from the release codebase.

---

## 8. Synthesis and parked next steps

### Final ratified retrofitting technique (`tga-retrofit`)

- **Stage 0 (Cache):** single batched BF16 forward pass of the frozen base decoder stack (skipping `lm_head`) writes
  memmapped attention-layer inputs `x`, RoPE tables, and extracted teacher `W_q`/`W_k` weights.
- **Stage 1 (Basis):** full-head live-subspace `logcosh` FastICA (skew-oriented, exact invertible nullspace completion).
- **Stage 2+3 (Distillation):** ICA absorbed into `W_q`/`W_k`, RoPE removed (NoPE), **canonical TGA (condition `S`)**:
  pinned pre-norm key SiLU (`k = rms_normalize(silu(pin(W_k x)))`) + unpinned pre-norm query SiLU
  (`q = rms_normalize(silu(W_q x)) * q_gain`) with **`q_gain >= 1e-4`** projected inside the optimizer step. Trained
  locally on forward attention KL `KL(A_T || A_S)` with `NorMuonH` (Hyperball on `W_q`, `W_k`) + `NAdam` (on `q_gain`),
  **`lr = 0.03`**, `B = 16`, unclipped, under `pretrain-experiment`'s WSD+`rsqrt` schedule (`2%` warmup and `1/sqrt(t)`
  decay past `75%` of `--ref-steps`, plus `25%` `1 - sqrt(u)` cooldown to 0).
- **Export (`freeze()`):** folds key `(pin_mean, pin_var)` into `(k_proj_frozen, k_bias_frozen)` with zero loss to 4
  decimal places, leaving pure condition-`S` inference with no extra basis matrices or runtime pinning ops.

### CUDA optimization benchmarks (RTX 4090, SM 8.9)

Replacing dense eager teacher/student `[B, H, T, T]` attention KL with a Triton fused causal Flash-Attention-KL
forward+backward kernel (`tga_retrofit/kernels.py`), batching Stage 1 FastICA with IEEE-FP32 projections + exact FP64
orthogonalization and active-head compaction, compiling static-shape in-place `NorMuonH` + batched `NAdam` with shared
cross-layer QK prep, and grouping layers into VRAM-resident slices (all layers at once on H100 80 GB, greedy
VRAM-resident groups on 4090 24 GB) preserves exact convergence parity (`Olmicro 2k`: `0.0044` e2e KL vs. `0.0045`
reference; `Qwen3.5-2B 2k`: `0.0107` pinned / `0.0108` frozen vs. `0.0107` reference) while accelerating every stage:

| stage / workload (RTX 4090, `B = 16`, `T = 512`) | before | after | speedup |
|---|---:|---:|---:|
| Stage 1 ICA — Olmicro-810M (24 KV heads × 2 splits) | ~117 s | **13.8 s** | **~8.5×** |
| Stage 1 ICA — Qwen3.5-2B (12 KV heads × 2 splits) | ~51 s | **20.7 s** | **~2.5×** |
| Attention KL fwd+bwd (1 layer, `HD=128` Olmicro) | ~7.4 ms | **1.13 ms** | **~6.5×** |
| Attention KL fwd+bwd (1 layer, `HD=256` Qwen3.5-2B) | ~5.9 ms | **1.35 ms** | **~4.4×** |
| Stage 3 steady-state step — Olmicro-810M (3 attn layers) | 30.9 ms/step | **10.8 ms/step** | **~2.9×** |
| Stage 3 steady-state step — Qwen3.5-2B (6 attn layers) | 77.7 ms *(328 ms cold)* | **33.0 ms/step** | **2.4× *(10× cold)*** |

### Cross-run comparison (full head gated under NoPE)

| run | model | condition & `b` | RoPE removed? | training tokens | init e2e KL (Δloss) | frozen e2e KL (Δloss) | gap closed | mean layer KL | work PR |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| §1 post-norm baseline (Adam) | Qwen3.5-2B (6 attn) | `s`, `b=+1.0` | yes (64/256) | 2.0M | .254 (+.231) | .038 (+.034) | 85% | .15–.27 | 29–42 / 256 |
| §2 pre-norm SiLU (`NorMuonH`) | Qwen3.5-2B (6 attn) | `s`, `b=+1.0` | yes (64/256) | 2.0M | .261 (+.245) | .032 (+.026) | 90% | .180 | 35–44 / 256 |
| **§5 ratified DGA (`NorMuonH` `rsqrt`)** | **Qwen3.5-2B (6 attn)** | **`s`, `b=0.0`** | **yes (64/256)** | **32.8M** | .189 (+.176) | **.0077 (+.0042)** | **97.6%** | **.0567** | 43–57 / 256 |
| §7 canonical TGA (`--q-gate`, `2k`) | Qwen3.5-2B (6 attn) | `S`, `b=0.0` | yes (64/256) | 16.4M | .248 (+.236) | .0107 (+.0076) | 96.8% | .0767 | 45–51 / 256 |
| §9 canonical TGA (`2k`) | Olmo-Hybrid-7B (8 attn, 30 MHA) | `S`, `b=0.0` | no (native NoPE) | 16.4M | .094 (+.086) | **.0053 (+.0035)** | **96.0%** | **.0405** | 5.9–15.5 / 128 |
| §3–4 DGA (`NorMuonH` `rsqrt`, 32k) | Olmicro-810M (3 attn) | `s`, `b=+1.0` | no (native NoPE) | 262.1M | .112 (+.110) | .0066 (+.0052) | 95.3% | .0971 | 21–25 / 128 |
| **§4 ratified DGA (`NorMuonH` `rsqrt`)** | **Olmicro-810M (3 attn)** | **`s`, `b=0.0`** | **no (native NoPE)** | **32.8M** | .095 (+.089) | **.0027 (+.0027)** | **97.0%** | **.0424** | 20–26 / 128 |
| §6 canonical TGA (`--q-gate`, `4k`) | Olmicro-810M (3 attn) | `S`, `b=0.0` | no (native NoPE) | 32.8M | .087 (+.084) | .0043 (+.0037) | 95.6% | .0601 | 23–25 / 128 |

### What this establishes

1. **Pre-norm key SiLU (condition `s`, `b = 0.0`) can be retrofitted directly into pretrained weights** with zero
   inference-time basis matrices or pinning ops: ICA absorbs cleanly into `(W_q, W_k)`, pinning closes the softmax shift
   escape during distillation, and `freeze()` folds running statistics and `b` into `(k_proj_frozen, k_bias_frozen)`
   without loss.
2. **Low end-to-end cost on both natively NoPE and partial-RoPE hybrids:** at ratified `b = 0.0` (`4k × B = 16` `rsqrt`,
   32.8M tokens), DGA retrofitting costs only **+0.0027 nats** (`0.0027` e2e KL) on Olmicro-810M and **+0.0042 nats**
   (`0.0077` e2e KL, 97.6% gap closed) on partial-RoPE Qwen3.5-2B, with zero key negative-lobe escapes.
3. **Both threshold choice (`b = 0.0`) and WSD+`rsqrt` decay matter:** high `b` (`+1.0` at 32k, `+2.0` immediately)
   triggers a pin-proof SiLU negative-lobe escape on keys, whereas `b = 0.0` keeps >90% of key energy in the pass lobe
   with `0 / 3,072` escapes; `1/sqrt(t)` extended-stable decay plus 25% `1 - sqrt(u)` cooldown converges cleanly without
   stalling in the stable-phase noise floor.
4. **Canonical TGA (`--q-gate`, condition `S`) requires asymmetric pinning — unpinned `q` with `q_gain > 0`, pinned `k`:**
   zero-mean pinning on `q` forbids single-channel universal/sink queries and forces `24/24` (Olmicro) and `12/12`
   (Qwen3.5-2B) KV heads into high-gain twin-key pairs; unpinning `q` with `q_gain > 0` eliminates all twin-key pairs
   (`0/24`, `0/12`), nearly halves TGA KL (`0.0043 / +0.0037` on Olmicro 4k; `0.0107 / +0.0076` on Qwen3.5-2B 2k), and
   makes queries 99% non-negative (`q_kurt ≈ 1.0–1.1`), with only `2–5%` SiLU negative-lobe query escapes. Leaving `k`
   unpinned still triggers a total softmax shift escape (`rate = 1.000`, `+3.1σ`), so `k` pinning stays mandatory.
5. **Standard `logcosh` FastICA remains the best all-around Stage 1 basis:** even at `4k` `NorMuonH` `b = 0.0` (where
   `native` self-organizes better than under §1's Adam 1k `b = +1.0`), all ICA starts beat `native` on kurtosis, PR, and
   cross-architecture stability; `skew-ica` and `skew-joint-ica` match or edge out `ica` on Olmicro fidelity, but
   standard `ica` retains the sharpest keys and far higher Stage 1 stability (`0.65–0.75` vs. `0.24–0.44`) on
   `head_dim = 256` partial-RoPE Qwen3.5-2B.
6. **Live ICA concept units survive deep adaptation and nullspace dims absorb sink/positional roles:** featured units
   retain strong cosine to their ICA start and read cleanly through both S- and R-lenses, while rank-deficient nullspace
   channels are recruited for document-start sinks in both Qwen3.5-2B and Olmicro-810M (featured cards; over all channels,
   §10 finds the null-started ones carrying ordinary work with ordinary sink shares).

### Open questions (for when the thread is picked up)

- **ReLU / ReLU² vs. SiLU on queries (and/or keys):** every remaining escape we observed (high-`b` keys in DGA and the
  `2–5%` negative-lobe query escapes in canonical TGA) exploits SiLU's `(-0.278, 0)` trough; testing a strictly
  non-negative gate (`ReLU` or `ReLU²`) would close that trough by construction.
- **Blind legibility rating (`neuron-lens` §34 protocol):** done for canonical TGA vs. unretrofitted Stage 1 ICA and
  random rotations (§9 below); DGA (`s`), `native`-started retrofits, negative-pole ICA, and a full `reads.parquet`
  lens-coverage census remain open.
- **Full-RoPE dense transformers:** test `Qwen/Qwen3-1.7B`/`8B`, `OLMo 3`, or `Gemma 4` where every layer is softmax
  attention with full RoPE (`RD = head_dim`), measuring how far RoPE→NoPE + pre-norm SiLU scales when there are no
  DeltaNet layers carrying recency.
- **Comparison with from-scratch condition `s` and `S`:** measure pre-SiLU channel means, pass rates, work PR, `q_gain`
  distributions, and ICA-vs-native alignment in `pretrain-experiment` checkpoints.

---

## 9. Blind legibility check: Canonical TGA vs. unretrofitted Stage 1 ICA vs. random rotation

*Directly testing whether TGA distillation adds per-unit legibility beyond viewing the **unmodified** teacher model in
its Stage 1 FastICA basis — including on a natively NoPE, high-head-count MHA hybrid (`allenai/Olmo-Hybrid-7B`) whose
unmodified keys are much more Gaussian (`tga_retrofit/blind.py`, `data/summary/blind_legibility.{md,json}`).*

### Setup

- **Models & checkpoints:**
  - `allenai/olmicro-810m-base` (`tga_unpinq_posqg_s4000_ref2k`, 3 NoPE softmax layers `L4, L9, L14`, 8 KV heads,
    10 units/condition/layer = 90 cards).
  - `Qwen/Qwen3.5-2B` (`tga_canon_ica_s2k`, 6 partial-RoPE→NoPE softmax layers `L3, L7, L11, L15, L19, L23`, 2 KV
    heads, 5 units/condition/layer = 90 cards).
  - `allenai/Olmo-Hybrid-7B` (`tga_s2000`, 8 NoPE softmax layers `L3, L7, L11, L15, L19, L23, L27, L31`, 30 MHA heads
    per layer = 240 KV heads, 4 units/condition/layer = 96 cards; `data/summary/ica_olmo-hybrid-7b.md`,
    `data/summary/distill_olmo-hybrid-7b_tga_s2000.md`). Fitting all 240 heads required chunking CUDA FastICA one layer
    at a time (`tga_retrofit/ica.py`, 173.6s total). Distillation (`2k × B = 16`, 4 VRAM-resident 2-layer groups,
    860.9s) reached the lowest KL of all three models: init e2e KL `0.0940` (`+0.0864` Δloss) → frozen **`0.0053`
    (`+0.0035` Δloss, 96% gap closed)**, mean layer KL `1.0088 → 0.0405` (`L3 0.0169`, `L7 0.0333`, `L11 0.0443`,
    `L15 0.0582`, `L19 0.0567`, `L23 0.0399`, `L27 0.0361`, `L31 0.0384`), `‖ΔWq‖/‖Wq‖ = 0.722`, `‖ΔWk‖/‖Wk‖ = 0.856`.
    Because Olmo-Hybrid-7B's 240 MHA heads carry ~32% covariance nullspace (`live_frac = 0.60–0.79` by layer, including
    low-rank heads of rank `1–23`), `tga` and `ica` cards on Olmo-Hybrid-7B were sampled uniformly from live-subspace
    channels only (`--live-only`, `c < rank`).
  - **276 cards total** (`92 tga`, `92 ica`, `92 rotated`).
- **Three conditions on 192 completely unseen 512-token DCLM docs (`act-dclm.jsonl`, line ≥ 15,000):**
  - `tga`: frozen canonical TGA in the retrofitted model's own forward pass.
  - `ica`: unretrofitted Stage 1 `logcosh` FastICA basis `(W, Winv, mu, tau, s)` on the unmodified teacher's exact
    forward pass (original RoPE/NoPE and teacher attention `A_T`, zero distillation, `0.0000` KL).
  - `rotated`: seeded Haar-random orthogonal basis in post-norm key space, skew-oriented on the exact same 64
    calibration fit docs as ICA, on the unmodified teacher's exact forward pass.
- **Identical card format:** key tuning curve (96 even docs), S / S_z / R lens reads, top 6 key firings (1/doc,
  relative to peak); primary query head (`best_h`, carrying `57–63%` of unit work on Olmicro `G = 2`, `37–42%` on
  Qwen3.5-2B `G = 4`, and `100%` on Olmo-Hybrid-7B MHA `G = 1`) query tuning curve, S / S_z / R lens reads, and top 6
  positive-query attention events with the single attended key carrying the largest exact share of the channel's logit
  work. Shuffled into per-model batches of ≤15 cards with random 5-char IDs and zero condition metadata.
- **Four blind raters across two lineages** (276/276 cards each, pairwise Spearman on `overall`: `0.75–0.90`,
  cross-lineage `0.75–0.81`): `gemini-neon`, `gemini-flash`, `codex-terra`, `codex-luna`.

### Results (pooled across all 4 raters)

| scope | TGA k / q / ov | ICA k / q / ov | Rot k / q / ov | clean (≥3/4 ≥4) TGA / ICA / Rot | AUC TGA>Rot | AUC ICA>Rot | AUC TGA>ICA |
|---|---|---|---|---|---:|---:|---:|
| **Olmicro-810M** (90 cards) | 3.19 / 3.24 / 3.02 | **3.16 / 3.39 / 3.21** | 2.18 / 2.28 / 2.08 | 33% / **43%** / 7% | 0.75 `[.62,.87]` | **0.84** `[.73,.93]` | 0.46 `[.31,.60]` |
| **Qwen3.5-2B** (90 cards) | 3.12 / 3.41 / 3.18 | **3.51 / 3.40 / 3.37** | 2.49 / 2.83 / 2.52 | 47% / **53%** / 20% | 0.65 `[.50,.79]` | **0.65** `[.50,.79]` | 0.45 `[.31,.59]` |
| **Olmo-Hybrid-7B** (96 cards) | 2.44 / 3.15 / 2.66 | **3.15 / 3.16 / 3.01** | 2.45 / 2.71 / 2.43 | 19% / **41%** / 16% | 0.56 `[.43,.70]` | **0.63** `[.49,.76]` | 0.43 `[.29,.58]` |
| **Pooled** (276 cards) | 2.90 / 3.26 / 2.95 | **3.27 / 3.31 / 3.19** | 2.38 / 2.61 / 2.34 | 33% / **46%** / 14% | 0.65 `[.57,.73]` | **0.70** `[.62,.77]` | 0.45 `[.36,.53]` |

Every single rater independently ranked `ICA > TGA > rotated` on **every** model (`AUC TGA>ICA` per rater across all
276 cards: `codex-luna 0.45`, `codex-terra 0.46`, `gemini-flash 0.47`, `gemini-neon 0.42`; by side pooled: keys `0.42`,
queries `0.49`, and on Olmo-Hybrid-7B specifically: **keys `0.35`**, **queries `0.50`**).

Pooled overall rating by layer (`TGA / ICA / rotated`):
- **Olmicro-810M:** L4 `3.67 / 3.30 / 2.50`, L9 `2.65 / 3.35 / 1.82`, L14 `2.75 / 2.98 / 1.90`.
- **Qwen3.5-2B:** L3 `4.40 / 4.55 / 1.85`, L7 `3.20 / 2.85 / 2.85`, L11 `2.60 / 2.55 / 2.35`, L15 `2.25 / 2.55 / 3.20`,
  L19 `2.65 / 2.85 / 2.65`, L23 `4.00 / 4.85 / 2.20`.
- **Olmo-Hybrid-7B:** L3 `2.50 / 4.19 / 2.75`, L7 `4.38 / 2.50 / 2.94`, L11 `2.88 / 3.62 / 1.56`,
  L15 `1.88 / 1.88 / 1.44`, L19 `2.12 / 2.62 / 2.19`, L23 `2.94 / 3.06 / 2.94`, L27 `2.38 / 2.81 / 2.50`,
  L31 `2.25 / 3.38 / 3.12`.

### Key takeaways and limits

1. **Unretrofitted Stage 1 ICA accounts for 100% of the blind legibility gain over random rotations across all three
   families — and consistently outperforms distilled TGA** (`46%` vs. `33%` clean units at ≥3/4 raters ≥4, against
   `14%` rotated; pooled `AUC ICA>Rot = 0.70` vs. `TGA>Rot = 0.65`, `AUC TGA>ICA = 0.45`).
2. **Retrofitting a more-Gaussian MHA model (`Olmo-Hybrid-7B`) does *not* rescue legibility — it produces the sharpest
   legibility drop of the three:** despite closing 96% of the KL gap to `0.0053` e2e KL (`+0.0035` Δloss), TGA cuts
   clean units in half relative to unretrofitted ICA (`41% → 19%`, barely above random rotation's `16%`). The entire
   loss is on the **key side** (`keys AUC TGA>ICA = 0.35`, mean key rating `3.15 → 2.44`, matching `rotated` `2.45`),
   while queries tie (`3.15` vs. `3.16`, `AUC = 0.50`). By eye, late TGA units on Olmo-Hybrid-7B often keep legible
   query-side behavior (`L23 kv7 c63` induction `q = 4.00`, `L27 kv4 c71` sentence-end→subject `q = 4.25`,
   `L31 kv27 c86` proper-name self-attention `q = 4.50`) while their static keys go noisy (`k = 1.25–2.00`), whereas
   unretrofitted ICA isolates crisp 5.00/5 units across depth (`L3 kv24 c21` heading→paragraph breaks, `L3 kv15 c56`
   `was/were`, `L11 kv21 c116` `U+00A0` non-breaking space, `L19 kv8 c120` geographic location-list continuation).
3. **Middle layers resist both ICA and TGA** across both larger models (`Qwen3.5-2B` L11–L19 `2.25–2.85`,
   `Olmo-Hybrid-7B` L15–L19 `1.88–2.62`), tracking Stage 1's near-Gaussian mid-depth key kurtosis. On Olmo-Hybrid-7B,
   specialized/low-rank MHA heads also raise the random-rotation baseline (`16%` clean, e.g. `L31 kv10` `'the'` `4.50`,
   `L31 kv18` conjunctions `4.00`), because any direction inside a single-purpose head inherits the head's selectivity.
4. **What TGA buys instead of per-unit legibility is key sparsity and one-sidedness:** on the same 192 docs, TGA halves
   `key_PR` (`33.1 → 17.2` Olmicro; `49.1 → 29.7` Qwen3.5-2B; `21.5–29.7 → 14.8–17.6` Olmo-Hybrid-7B) and puts `>92%`
   of key energy and `~99%` of query energy on one side. On Olmo-Hybrid-7B's late layers (`L23–L31`), however,
   unretrofitted ICA *already* achieves lower `work_PR` (`4.0–5.6` vs. TGA's `6.0–7.3`) because of the unmodified
   heads' low-rank structure. Unretrofitted ICA remains genuinely two-sided (`55–57%` of `‖k‖²` positive on Olmicro and
   Qwen3.5-2B), and this blind test rated only the positive-skew pole.
5. **Implication for cataloging:** if the goal is *reading* an unmodified pretrained model's softmax QK (especially
   natively-NoPE models where `q_ica · k_ica = q_T · (k_T - μ)` is exact), unretrofitted Stage 1 ICA (`14–174s` per
   model, `0.0000` KL, two poles) is strictly cleaner, faster, and faithful to the unmodified weights than retrofitting
   TGA — while TGA's value is when you want a sparse, one-sided, NoPE *architecture* (or exact per-channel gating).

---

## 10. Channel census: does ICA or TGA use every channel, and which are junk?

*Every channel of the Stage 1 ICA and canonical TGA on Olmicro-810M and Qwen3.5-2B, against the native coordinates and a
Haar rotation, measured through each channel's exact logit term (RoPE included); ICA's split-half stability per channel;
the §9 ratings joined per unit (`analysis/channel_census/`, full tables in `data/summary/channel_census.md`).*

1. **Nothing is dead.** ICA's only dead channels are the covariance null space (1–2% here, ~32% on Olmo-Hybrid-7B); TGA
   turns nothing off (key pass .41–.59, query pass .36–.97, no `q_gain` below .2), and its null-started channels do
   0.76–0.99× a channel's mean work.
2. **The attention needs nearly every channel, in every basis.** 90% of the work takes ~104 of 128 (Olmicro) and
   205–212 of 256 (Qwen3.5-2B) channels for ICA and TGA; dropping the bottom quarter by work costs .15–.20 nats of
   attention KL, 2–3× the retrofit's own (.057, .067), and no temperature recovers it. The per-query work PR (23–25,
   45–51) says each decision uses a fifth of the channels; different decisions use different ones. ICA concentrates
   work no better than a rotation; the native coordinates concentrate it most.
3. **ICA's junk is its near-Gaussian half.** 54% (Olmicro) and 36% (Qwen3.5-2B) of live ICA channels have kurtosis
   below 1; stability tracks kurtosis (r = .81, .85), 53–61% of channels replicate below .5 where two rotations sit,
   and those channels carry 36–46% of the work. Rated ICA channels with kurtosis ≥ 1 read clean 73–93% (junk 7%), below
   1 like rotated units (junk 53%, clean 13%). Fitting on 240–256 documents instead of 64 makes Olmicro L4/L9 and
   Qwen3.5-2B L23 mostly identifiable (61–66% ≥ .7); Olmicro L14 and Qwen3.5-2B L11 stay half unidentifiable.
4. **TGA inherits its start.** SiLU makes 97% of its channels non-Gaussian, so kurtosis stops marking junk; its rated
   units read clean 32% from unstable ICA starts, 47–80% from stable ones, and its junk sits in its low-work channels.
5. **By eye:** almost every channel's largest query events go to the document's first token (an outlier key in every
   coordinate), a small share of most channels' work; cards need position 0 out of their events.

---

## 11. Pole split: restoring the three pole pairings TGA's gate drops

*Each channel gets a `+` and a `−` pole with rows of their own, subtracted before the norms
(`q = rms_normalize(act(W_q⁺ x) − act(W_q⁻ x)) · q_gain`, and keys the same, each pole pinned on its own stats). A
channel's score `q_c k_c` then keeps all four pole pairings (`++`, `+−`, `−+`, `−−`) where the gate keeps `++`. Tied at
init (`W⁻ = −W⁺`), the split equals the linear ICA coordinates exactly, since `silu(u) − silu(−u) = relu(u) − relu(−u) =
u`. SiLU and ReLU poles were trained on Olmicro-810M under the canonical recipe (4k steps, `ref = 2k`, `lr = 0.03`,
`B = 16`), beside canonical TGA rerun on the same code and Stage 1 basis. A pairing's work is the census's work (§10)
restricted to that pairing. Pairing work, untying and cards come from 32 held-out documents. The code is on the
`pole-split` branch (`TGALayer(split=True, act=...)`, `--split --act`, `analysis/pole_split/`); tables and cards are in
`data/summary/pole_split_olmicro-810m-base.md`.*

| run | init layer KL | final layer KL | e2e KL (Δloss) | `++` | `+−` | `−+` | `−−` work |
|---|---:|---:|---:|---:|---:|---:|---:|
| split, SiLU | 0.667 | **0.0049** | **0.0005 (+0.0004)** | .32–.33 | .20–.21 | .21 | .25–.27 |
| split, ReLU | 0.667 | **0.0053** | **0.0005 (+0.0005)** | .35–.36 | .17–.19 | .16–.18 | .29–.31 |
| canonical TGA (rerun) | 0.875 | 0.0600 | 0.0042 (+0.0038) | 1 | — | — | — |

1. **Most of TGA's starting gap comes from parts the split keeps.** Untrained, the split starts at layer KL .667 and
   canonical TGA at .875, so dropping three pairings accounts for .21 of the .87. The rest is already there at the
   split's linear init, so it comes from what the two share: the RMS norms taken over ICA coordinates rather than the
   teacher's, and the per-head `q_gain` fit. Olmicro's attention has no RoPE to remove.
2. **The split reaches the fidelity of a relaxed gate.** It ends at layer KL .005 and e2e KL .0005, against canonical
   TGA's .060 and .0042. These are §4.5's `b = −3` numbers (.0062–.0067, .0005).
3. **The dropped pairings carry a third to two fifths of the work.** The cross pairings together take .35–.43 of the
   split's work, and each pairing's signed work is positive: each moves attention the way its sign says.
4. **The poles stay tied.** The median cos(W⁻, −W⁺) per row is .985–.994 with SiLU and .996–.999 with ReLU, with the
   10th percentile at .955 or above. The two poles' pre-activations correlate −.99 to −1.00. Both poles fire on the
   same token for at most 2.4% of keys and 7.4% of queries (16.8% on SiLU's L14 queries). Each pole moved to cos
   .75–.82 from its start, both together, as one linear map. The teacher is bilinear in these coordinates, so the tied
   split already holds the student family's optimum, and the KL pays nothing for untying. A tied split is linear, so
   apart from the per-channel gain and pinning, its channels carry no privilege that a rotation of them lacks.
5. **Untying happens only where a pole goes quiet.** The channels with the most work are always-on queries: one query
   pole fires on nearly every token and the other almost never. That is the case §6.4's zero-mean query pinning
   forbade. The quiet pole's row drifts freely (mirror cos −.6 to .9), and such channels act as key features. By eye,
   their key `+` poles read cleanly: sentence-initial *The*, sentence- and clause-final punctuation, dates and digits.
   Their key `−` poles read as bulk: mid-word pieces and function words. Canonical TGA's channel of the same index
   reads as related but different, since both drifted from their shared start.
6. **Untying needs pressure the linear optimum lacks**, such as a dead zone per pole (a threshold) or a firing-rate
   penalty. Either would cost fidelity that the split's .0005 does not yet pay. Limits: one model with three
   attention layers, one seed, 4k steps, and no blind rating.

---

## 12. A firing-rate penalty on the pole split

*§11's split with ReLU poles, a learned threshold per pole (zero at init, so each pole fires on `relu(u − θ)` and the start
is still the linear split), and λ times the poles' soft firing rate added to the attention KL: the mean over poles, tokens
and channels of `sigmoid(u / (τ · std u))`, `τ = .25`, with the std per channel over the batch, detached. λ ∈ {.03, .1, .3,
1, 3}, otherwise §11's recipe. Rates, live pairs and cards come from the same 32 held-out documents; a pole is live if it
fires on more than 0.1% of their tokens. SiLU poles ran at λ ∈ {.3, 1, 3} (point 6). Code on the `pole-split` branch
(`--rate-lambda`, `analysis/pole_split/ --tag rate`, `--tag silu_rate`); tables and cards in
`data/summary/pole_split_olmicro-810m-base_rate.md` and `_silu_rate.md`.*

| λ | mean pole rate | layer KL | e2e KL (Δloss) | key channels with 2 / 1 / 0 live poles | mirror cos where both live (q; k) |
|---|---:|---:|---:|---|---|
| 0 (§11) | .50 | .0053 | .0005 (+.0005) | 1 / 0 / 0 | 1.00; 1.00 |
| .03 | .49 | **.0028** | **.0004 (+.0003)** | .93–.98 / .02–.05 / ≤ .03 | 1.00; .99–1.00 |
| .1 | .46 | .0041 | .0005 (+.0006) | .92–.96 / .03–.07 / ≤ .04 | 1.00; .99–1.00 |
| .3 | .34 | .024 | .0020 (+.0019) | .75–.87 / .04–.08 / .06–.17 | .99; .98 |
| 1 | .16 | .110 | .0087 (+.0094) | .40–.52 / .11–.21 / .26–.43 | .97; .93–.96 |
| 3 | .07 | .244 | .0190 (+.0195) | .21–.25 / .23–.37 / .38–.55 | .90–.93; .80–.91 |
| canonical TGA | one pole: k .41–.59, q .36–.97 (§10) | .060 | .0042 (+.0038) | — | — |

1. **A light penalty buys fidelity, not sparsity.** At λ ≤ .1 the key thresholds move as a matched pair (`θ⁺ ≈ −θ⁻`,
   .5–1 pinned std), so the two poles still tile the axis with no gap and each key coordinate gains an offset, which
   pinning otherwise removes. The layer KL halves (.0028 against .0053) while rates hold at .46–.49.
2. **Sparsity comes from dead zones and dead channels, not from new features.** From λ = .3 the thresholds open a gap
   and whole channels drop out. Where both of a channel's poles live, they stay mirror images: mirror cos .93–.99 and
   pre-activation correlation −.93 to −.99 up to λ = 1 (.80–.93 and −.86 to −.96 at λ = 3). Such a channel is still one
   linear coordinate, with its middle cut out. The aggregate mirror cosine falls (keys to about 0 at λ = 3), but only
   through dead rows: a dead ReLU pole's row gets no gradient from the KL and drifts.
3. **The top channels become key features.** Every top-work channel at λ = .3 and 1 has one query pole firing on
   99–100% of tokens and the other dead, so the channel's query scales a preference for a key feature rather than
   matching content. Most of their key pairs have lopsided thresholds: one pole firing on 4–36% of tokens and the other
   on most of the rest (two of the eighteen have one always-on key pole instead). The sparse key poles read cleanly by
   eye:
   - paragraph breaks (L14 kv7 c34 at λ = .3, whose query peaks on the token before a break: "Tiny⟪ House⟫⏎⏎", "More⟪
     Options⟫⏎⏎");
   - the first piece of a word split into several tokens ("smoldering⟪ ca⟫uld", "not-so⟪-re⟫cent", "natural⟪ cl⟫omid");
   - clause-final content nouns ("taxes and⟪ insurance⟫.", "my⟪ laptop⟫.").

   Query channels with one live pole are 3–4% of channels and carry 10–20% of the work at λ = .3, and 13–23% of the
   work at λ = 1.
4. **Against canonical TGA:** at λ = .3 a channel fires about as often as TGA's (both poles together .6–.73 of tokens),
   at half TGA's e2e KL. At λ = 1 it fires half as often, at twice TGA's KL.
5. **Firing rate is the wrong pressure for separating poles.** Under attention KL from a bilinear teacher, the cheapest
   firing to cut is the near-zero middle of each coordinate, and next whole channels. Two-feature poles would need
   pressure on what the poles read, not on how often they fire.
6. **SiLU poles dodge the penalty through the negative lobe.** The rate counts only `u > θ`, and below the threshold a
   SiLU pole still outputs up to −.28, which the RMS norm rescales to full size. So the thresholds rise until nearly
   every pre-activation sits below zero, and the attention runs on the lobe. Cutting the lobes (ReLU in SiLU's place,
   nothing retrained) takes the layer KL past the untrained start (.67):

   | λ (SiLU) | rate | layer KL | e2e KL (Δloss) | lobe share of each side's \|act\| | layer KL, lobes cut |
   |---|---:|---:|---:|---:|---:|
   | 0 (§11) | .50 | .0049 | .0005 (+.0004) | .15–.26 | .009–.012 |
   | .3 | .14 | .016 | .0011 (+.0013) | .57–.85 | 1.03–1.83 |
   | 1 | .06 | .036 | .0023 (+.0020) | .79–.99 | 1.37–2.31 |
   | 3 | .002 | .014 | .0010 (+.0004) | .93–1.00 | 1.68–2.00 |

   At λ = 3 the pre-activations sit in the far tail (medians −3.5 to −4.4 for keys, below the trough at −1.28). There
   `silu(x) ≈ x·eˣ`, so each pole is a dense exponential feature and a tied pair computes about `sinh u`. The lobe code is
   a good student, at a quarter of TGA's e2e KL; the mixed regime at λ = 1, with some poles above threshold and some in
   the lobe, does worse than either end. It spreads its work evenly over the four pairings and thinly over channels (the
   top channel carries 0.4–1.4% of a layer's work), and its cards read as bulk. At λ = .3 a few poles still fire and read
   cleanly (L14 kv4 c108's `k−`: the word after a sentence-opening connective, "Of⟪ course⟫", "This⟪ means⟫", "Because
   I⟪ know⟫"). A rate penalty on SiLU poles would have to count the lobe.

   Limits: one model, one seed per λ, 4k steps, a smooth rate surrogate (an exact L0 with a straight-through gradient
   might differ), dead counts over 32 documents, and no blind rating.

## 13. A learned decoder for the pole split

*§12's ReLU split with each head's `2·HD` poles writing through a learned decoder: `q = rms_normalize(D_h [relu(u⁺ − θ⁺);
relu(u⁻ − θ⁻)]) · q_gain`, and keys the same, with `D_h` a `[HD, 2·HD]` matrix per query head and per KV head, `[I | −I]`
at init (so the start is still the linear split) and trained by NorMuonH with the projections. That adds 786k parameters
a layer, 12.5% of the split's projections. Thresholds, penalty, objective and recipe are §12's, λ ∈ {0, .3, 1, 3}. With a
learned decoder a pole is a neuron with a write direction of its own, so the analysis reads neurons: a neuron's work is
the census's work (§10) through its own direction, and a query–key pair's is `|Σ_i ẑq_ia ⟨g ⊙ d_a, d_b⟩ (Σ_j A_ij ẑk_jb −
mean_{j≤i} ẑk_jb)|`, the same for both decoders. 32 held-out documents; live means firing on more than 0.1% of tokens past
`skip`. Code on the `pole-split` branch (`--decoder`, `analysis/pole_split/neurons.py --tag dec`); tables and pair cards
for both decoders in `data/summary/neurons_olmicro-810m-base_dec.md`.*

| λ | decoder | neurons firing per token (of 256) | layer KL | e2e KL (Δloss) | dead | dense (> 50%) / live, q; k |
|---|---|---:|---:|---:|---:|---|
| 0 | fixed | 127–130 | .0053 | .0005 (+.0005) | ≤ .005 | — |
| 0 | learned | 125–129 | **.0030** | **.0004 (+.0007)** | ≤ .008 | — |
| .3 | fixed | 77–93 | .024 | .0020 (+.0019) | .10–.26 | .25–.30; .30–.33 |
| .3 | learned | 69–88 | .026 | .0019 (+.0022) | .08–.25 | .21–.24; .33–.38 |
| 1 | fixed | 37–43 | .110 | .0087 (+.0094) | .37–.55 | .13–.19; .13–.19 |
| 1 | learned | 34–40 | .111 | .0084 (+.0090) | .23–.49 | .07–.13; .13–.17 |
| 3 | fixed | 17–20 | .244 | .0190 (+.0195) | .56–.71 | .10–.15; .08–.12 |
| 3 | learned | 15–17 | .238 | .0184 (+.0197) | .40–.64 | .04–.06; .05–.06 |

1. **The frontier barely moves.** At each λ the learned decoder matches the fixed one's fidelity with about 10% fewer
   neurons firing per token. Unpenalized, its extra parameters nearly halve the layer KL (.0030 against .0053).
2. **The poles untie only when sparsity forces it.** The decoder columns rotate off their axes as λ grows (median cos
   to the start .83–.87 at λ = 0, .62–.77 at 1, .46–.55 at 3). Up to λ = 1 the encoder rows of a channel's two live poles
   stay mirror images (cos .87–.97, pre-activation correlation −.79 to −.98), as under the fixed decoder (§12, point 2).
   At λ = 3 both sides untie: encoder rows at cos .27–.48 and correlation −.24 to −.48, decoder columns at mirror cos
   .30–.43 (L14's queries stay paired, .90 and .60). The fixed decoder held them at .80–.93. So at λ = 3 the two poles of
   an axis read and write different things.
3. **Fewer dead neurons and fewer dense ones,** while the dense few still carry the bulk. At λ ≥ 1 the dead share falls
   by .12–.20 in L4 and L9 and .06–.12 in L14, and at λ = 3 the share of live neurons firing on more than half of tokens halves.
   Those dense neurons, about 5% of the live ones, still carry 33–48% of the query side's work and 26–28% of the key
   side's at λ = 3 (41–61% and 35–38% under the fixed decoder). The pairs with the most work mostly start from a query
   neuron firing on 90–100% of tokens, under both decoders.
4. **The sink gets neurons of its own.** The rate counts positions past `skip`, so a key neuron firing only at the first
   position costs nothing, and the learned decoder lets several such neurons share the sink's direction: 1–8 per KV
   head at λ = 3 (median activation there 1.6–2.1, up to 13; 0–1.5 per head under the fixed decoder). In L9 the pairs with the most work
   are dense query neurons onto these, under both decoders (3.7% of the layer's pair work for one pair at λ = 3, fixed).
5. **Directions are shared only modestly.** A neuron's nearest other write direction in its head sits at median |cos|
   .24–.34 at λ ≥ 1 (90th percentile .36–.52). The neurons leave their axes but don't crowd onto shared directions, so
   at a 2× fan-out, under this penalty and objective, the code stays close to one neuron per direction.
6. **The cards read like the fixed decoder's.** Selective key neurons read cleanly and the queries pair with them
   sensibly: verbs onto the verb after "to" (L4 q+18 → k+18 at λ = 1: "who are⟪ developing⟫" onto "needed to⟪ establish⟫",
   "want to⟪ build⟫"); line ends onto paragraph breaks (L14 q+34 → k+34: "Postal⟪ Address⟫" onto "⟪⏎⏎⟫"); a split word's
   first piece onto "The" after a break (L4 q+105 → k+105, also a top pair under the fixed decoder). Sparsity bought by
   the learned decoder changes which neurons carry the work more than how they read.

   Limits: one model, one seed per λ and decoder, 4k steps, §12's smooth rate surrogate, counts over 32 documents, and no
   blind rating.

## 14. A rate hinge on the pole split

*§12's fixed-decoder ReLU split with the penalty replaced by a hinge on each pole's own rate: λ times the mean over
poles of `relu(r_n − .07)`, `r_n` the pole's soft rate over the batch (§12's surrogate, `τ = .25`), so a pole firing on
7% of tokens or fewer feels nothing and nothing rewards a pole for dying. Above the target the hinge's gradient is §12's,
so λ sets how hard it caps. λ ∈ {1, 3, 10, 30}, otherwise §12's recipe; read with §13's neuron analysis (a pole is a
neuron; 32 held-out documents). Code on the `pole-split` branch (`--rate-target`, `analysis/pole_split/neurons.py --tag
hinge --sparse 3`); tables, pair cards and cards for the sparse neurons doing the most work in
`data/summary/neurons_olmicro-810m-base_hinge.md`.*

| λ | penalty | neurons firing per token, q; k (of 256) | layer KL | e2e KL (Δloss) | dead | median live rate | work in neurons ≤ 10% |
|---|---|---|---:|---:|---|---:|---:|
| 1 | §12 | 37–43; 37–43 | .110 | .0087 (+.0094) | .37–.55 | .22–.34 | .01–.07 |
| 1 | hinge | 37–43; 47–53 | **.105** | **.0072 (+.0084)** | ≤ .05 | .06 | .06–.20 |
| 3 | §12 | 17–20; 18–19 | .244 | .0190 (+.0195) | .56–.71 | .04–.19 | .04–.13 |
| 3 | hinge | 20–23; 26–27 | .222 | .0154 (+.0162) | ≤ .05 | .05–.06 | .23–.42 |
| 10 | hinge | 13–14; 17–18 | .359 | .0250 (+.0261) | ≤ .08 | .05–.06 | .48–.74 |
| 30 | hinge | 11–12; 15 | .447 | .0303 (+.0309) | q .07–.17, k ≤ .002 | .05–.06 | .61–.86 |

1. **Nothing dies, and the rates pile up under the cap.** The dead share falls from §12's .37–.71 to under .08 (but
   queries at λ = 30), and the live neurons' median rate sits at .05–.06 from λ = 1; from λ = 10 the 90th percentile is
   .06–.08 too.
2. **The work moves into sparse neurons.** Neurons firing on 10% of tokens or fewer carry 4–13% of the work under §12's
   penalty at λ = 3 and 61–86% under the hinge at λ = 30.
3. **A dense skeleton holds out.** About 1% of query neurons still fire on every token at λ = 30, paying the hinge, and
   carry 15–39% of the query side's work; the key side keeps almost none (0–6%). The pairs with the most work are these
   query neurons onto key neurons that also pay, firing on 9–58% of tokens, and they are the same channels as §12's top
   pairs (L4 Q12 c47 and Q3 c105, L9 Q13 c58, L14 Q3 c23).
4. **Capping costs fidelity at matched sparsity.** At λ ≤ 3 the hinge sits on about §12's frontier, a little ahead at
   λ = 1. From λ = 10 it runs about .1 of layer KL behind §12 at a similar count of neurons firing per token (.359 at
   13–18 against .244 at 17–20). With a fixed decoder each axis has two writers, so a coordinate the teacher uses on
   most tokens can't be spread over capped neurons: it stays dense and pays, or its dense part is lost. A learned
   decoder (§13) could let several capped neurons write one direction; §13 ran it under §12's penalty, which left
   dense neurons free, so the combination with the hinge is untested.
5. **The sparse neurons read cleanly, and the cap selects common structure.** The capped neurons doing the most work at
   λ = 30 are each one feature by eye:
   - mid-sentence " the" (L4 q+41 of Q8: "and⟪ the⟫ firewall", "about⟪ the⟫ red");
   - commas (L4 q+81 of Q8);
   - clause and paragraph ends (L4 q+73 of Q8, L9 q+96 of Q2);
   - "The" opening a sentence after a break (L4 k+96 of KV4);
   - the digits and separators of dates and citations (L4 k−105 of KV1: "July 7⟪,⟫", "13(⟪3⟫)");
   - a space before a number (L14 q+111 of Q2);
   - the token that ends a line (L14 q+34 of Q15: "Postal⟪ Address⟫⏎");
   - paragraph breaks (L14 k+79 of KV5).

   Each carries 0.1–0.9% of its side's work. §12's sparse neurons at λ = 3 read cleanly too but lean orthographic (a
   word piece's first letter: "⟪ s⟫uggestions", "⟪ s⟫ours"; "⟪C⟫ere", "⟪ C⟫17"), as befits leftovers next to a dense
   code. Under the hinge the common features, those whose own rate is under the cap, get neurons of their own.

   Limits: one model, one seed per λ, 4k steps, a smooth surrogate for the rate (the cap is on the soft rate, so hard
   rates sit a little under it), counts over 32 documents, card reads by one reader from 18 cards a run, and no blind
   rating.

## 15. The rate hinge with a learned decoder

*§14's hinge (`relu(r_n − .07)` on each neuron's soft rate) on §13's learned decoder (`[I | −I]` at init), λ ∈ {1, 3,
10, 30}, otherwise §12's recipe. Read with the neuron analysis as in §13 and §14, plus two measures of shared directions.
A signed axis's writers are the neurons writing within cos .5 of `±e_c`. Each head's constant part is the mean pre-norm
write over tokens: its share of the write's mean square, the live neurons writing within cos .5 of it, and the rate at
which any of them fires (16 documents). SiLU poles ran at the same λ (point 5). Code on the `pole-split` branch
(`--decoder --rate-target`, `analysis/pole_split/neurons.py --tag dec_hinge --sparse 3`, `--tag silu_dec_hinge`); tables
and cards in `data/summary/neurons_olmicro-810m-base_dec_hinge.md` and `_silu_dec_hinge.md`.*

| λ | decoder | neurons firing per token, q; k | layer KL | e2e KL (Δloss) | busiest neuron's rate | work in neurons ≤ 10% | constant query part: share; writers; busiest writer |
|---|---|---|---:|---:|---:|---:|---|
| 3 (§12) | fixed | 17–20; 18–19 | .244 | .0190 (+.0195) | 1.00 | .04–.13 | .50–.70; 1; 1.00 |
| 3 | fixed | 20–23; 26–27 | .222 | .0154 (+.0162) | 1.00 | .23–.42 | .38–.62; 1; 1.00 |
| 3 | learned | 17–20; 24–25 | **.211** | **.0148 (+.0162)** | 1.00 | .42–.62 | .31–.50; 2; .91–1.00 |
| 10 | fixed | 13–14; 17–18 | .359 | .0250 (+.0261) | .90–1.00 | .48–.74 | .30–.54; 1; .99–1.00 |
| 10 | learned | 12–13; 16 | .311 | .0228 (+.0223) | .21–.99 | .87–.99 | .18–.29; 9–23; .07 |
| 30 | fixed | 11–12; 15 | .447 | .0303 (+.0309) | .46–1.00 | .61–.86 | .18–.44; 1; .91–.99 |
| 30 | learned | 10–11; 15 | .344 | .0265 (+.0257) | **.07–.10** | **.92–1.00** | .16–.27; 10–30; .07 |

At λ = 1 the two decoders match (layer KL .102 learned, .105 fixed).

1. **The learned decoder tiles what the cap would otherwise keep dense.** Under the fixed decoder each head's constant
   query part is written by one always-on neuron. Under the learned decoder at λ ≥ 10 it is written by 9–30 neurons,
   each at the cap (7%), which together fire on 48–87% of tokens. The keys do the same at λ = 30 (13–23 writers, 57–75%
   together). Under the fixed decoder the keys' constant part vanishes instead (≤ .03 of the write at λ = 30, and in L4 and L9 at
   λ = 10).
2. **Tiling buys back part of the cap's cost.** The layer KL falls by .05 at λ = 10 and .10 at λ = 30, and the e2e KL by
   .002–.004. At λ = 3 the hinge with a learned decoder edges out §12 at about the same count of query neurons per
   token, though with more key neurons. From λ = 10 there is no §12 run at the same count to set against it.
3. **No neuron is dense at λ = 30.** The busiest neuron in a layer fires on 7–10% of tokens, neurons firing on 10% or
   fewer do 92–100% of the work, and 8–20% of live neurons have a sibling within cos .5 (2–6% with the learned decoder under §12's penalty, §13).
   The decoder columns move far from their start (median cos .26–.32) and from their mirror partners (.09–.14).
4. **The pairs with the most work are sparse on both sides, and the work spreads thin.** The top pair carries 0.1–0.2% of
   its layer's pair work, against 1.3–4.3% under the fixed decoder, where the dense query neurons hold the top pairs.
   Most top pairs keep a query and a key neuron from the same starting channel, and they read as matching content:
   - " the" onto earlier " the" (L4 q+41 → k+41);
   - a sentence's final "." onto earlier sentence ends (L4 q−101 → k−101);
   - " as" onto " that" and " which" (L4 q+79 → k+79: "Furthermore,⟪ as⟫" onto "so⟪ that⟫", "chart⟪ which⟫");
   - places onto places (L9 q+97 → k+97: "moving to the⟪ state⟫", "in a⟪ Montreal⟫" onto "⟪ USA⟫", "⟪ Mexico⟫",
     "⟪ Colombia⟫", "⟪ Kansas⟫");
   - a piece of a rare word onto the same piece earlier ("⟪ sk⟫ates", "sal⟪iv⟫ary" in both lists of L14 q+44 →
     k+44; "The⟪ IN⟫SE", "⟪ IM⟫ST" in L4 q+102 → k+102), which looks like duplicate-token matching;
   - paragraph and quote openings onto " the" (L14 q+21 → k+21).

   Two of L9's top four pairs are a sparse query neuron onto a first-token key neuron (§13, point 4).
5. **SiLU poles dodge the cap through the negative lobe, as under §12's penalty (§12, point 6).** The hinge counts
   firing as `u > θ` too, and the learned decoder sits before the norm, so neither closes the route:

   | λ (SiLU) | hard rate q+ / k+ / q− / k− | layer KL | e2e KL (Δloss) | lobe share of each side's \|act\| | layer KL, lobes cut |
   |---|---|---:|---:|---:|---:|
   | 1 | .034 / .115 / .032 / .097 | .023 | .0014 (+.0015) | .73–.99 | 1.38–2.17 |
   | 3 | .026 / .045 / .026 / .035 | .039 | .0021 (+.0017) | .91–.99 | 1.80–2.56 |
   | 10 | .020 / .020 / .019 / .017 | .039 | .0027 (+.0020) | .98–.99 | 2.18–3.05 |
   | 30 | .005 / .010 / .004 / .007 | .019 | .0016 (+.0011) | .98–1.00 | 2.04–3.31 |

   At λ = 30 a query head has 1–5 neurons above threshold on a token and a key head 2–3, yet the student is a tenth of
   the ReLU run's e2e KL, because the attention runs on the lobe: cutting it takes the layer KL past the untrained
   start (.67). Each head's constant query part (.42–.52 of the write) has 0–2 writers above threshold, firing on at
   most 3% of tokens, so the lobe writes it. The pairs with the most work are neurons that never fire above threshold
   (top activations −0.00 to −0.23), and none carries 0.05% of its layer's pair work. The few key neurons that fire
   read like §12's sparse leftovers: word pieces starting with s- or T-, " the". With ReLU, a neuron under its
   threshold writes exactly zero, which a count of firings bounds. A SiLU neuron writes everywhere, and the norm makes
   the size of what it writes free, so a penalty on SiLU poles would have to be scale-free and see the lobe, such as
   one on the lobe's share of each token's normalized write.

   Limits: one model, one seed per λ and decoder, 4k steps, the soft-rate surrogate (hard rates sit a little under the
   cap), counts over 32 documents and the constant part and lobes over 16, the direction measures' cos .5 cut, card
   reads by one reader, and no blind rating.

---

## 16. Bilinear TGA (condition `DB` / bTGA)

*Adding `pretrain-experiment` condition `DB`'s per-query-head bilinear routing matrix $B_h \in \mathbb{R}^{d \times d}$
(Hyperball sphere of radius $\sqrt{d}$, trained by `NorMuonH` with `q_proj`/`k_proj`) between gated query neurons
$u_h = \operatorname{rms\_normalize}(\operatorname{act}(z_{q,h})) \odot g_h$ ($g_h \ge 10^{-4}$) and gated key
neurons $v_g = \operatorname{rms\_normalize}(\operatorname{act}(z_{k,g}))$, so SDPA receives
$\tilde{q}_h = u_h B_h$ (or $u_h B_h + b_{\text{sink},h}$ with a learnable per-head static query bias
$b_{\text{sink},h} \in \mathbb{R}^d$ trained by `NAdam`). Because $\tilde{q}_h$ has standard shape `[B, H, T, HD]`,
bTGA uses the same Triton fused causal Flash-Attention-KL kernel at full speed and leaves the KV cache unchanged.
Tested across `allenai/olmicro-810m-base` (`4k × B = 16`, `ref = 2k`, native NoPE, `G = 2`, `HD = 128`) and
`Qwen/Qwen3.5-2B` (`2k × B = 16`, `ref = 2k`, partial RoPE → NoPE, `G = 4`, `HD = 256`), varying query pinning
(`--pin-q`, folded cleanly at `freeze()`), `--b-sink`, activation (`silu` vs. `relu`), and Stage 1 initialization
(shared K-ICA with $B_h = I$ vs. separate per-head Q-ICA and K-ICA with exact linear-logit init
$B_h \propto \operatorname{diag}(s_Q\tau_Q) W_Q^{-\top} W_K^{-1} \operatorname{diag}(s_K\tau_K)$,
$b_{\text{sink},h} \propto \mu_Q^\top W_K^{-1} \operatorname{diag}(s_K\tau_K)$). Audits and canonical edge cards are
in `data/summary/btga_{olmicro-810m-base,qwen3.5-2b}.md` and `data/summary/cards_*_btga_*.md` (`analysis/btga/analyze.py`).*

### 16.1 Olmicro-810M-base (`4k × B = 16`, `ref = 2k`, `lr = 0.03` unless noted; 32-doc audit, 64-doc e2e)

| run | config | layer KL | e2e KL (Δloss) | `q` μ/σ med | `q` rate / kurt / PR | `k` kurt / PR | lobe-cut KL (Q / K / both) | twins | `qg` max | `B_h` diagE / row PR / `mean_u_surv` | `sink_E` / neg-B work |
|---|---|---:|---:|---:|---|---|---|---:|---:|---|---|
| *§6.4 canonical `S`* | `S silu` (unpin Q) | .0610 | .0043 (+.0037) | +0.94 | .83 / 1.19 / 28.8 | 3.73 / 17.4 | .249 / .182 / .223 | 0/24 | 25.8 | — | — |
| *§6.4 pinned `S`* | `S silu +pinQ` | .0993 | .0079 (+.0069) | ~0 | .52 / 2.21 / 9.8 | 3.32 / 18.3 | — | 24/24 | 15.8 | — | — |
| `stga_raw_s4000` | `DB silu` *(escaped)* | **.0439** | **.0028 (+.0025)** | **+1.88** | **.98 / 0.46 / 43.9** | 4.02 / 17.2 | .087 / .096 / .164 | 1/24 | 6.7 | 15.1% / 23.0 / 0.498 | 0% / 47.7% |
| `stga_pinq_nosink_s4000` | `DB silu +pinQ` | .0690 | .0058 (+.0050) | +0.02 | .52 / 2.70 / 18.2 | 3.60 / 17.8 | **.849** / .116 / .736 | 0/24 | 4.4 | 20.1% / 18.8 / **1.762** | 0% / 44.1% |
| **`stga_pinq_sink_s4000`** | **`DB silu +pinQ +sink`** | **.0658** | **.0056 (+.0056)** | **+0.03** | **.52 / 2.81 / 18.4** | **3.62 / 17.8** | **.116 / .116 / .193** | 1/24 | **3.5** | **24.3% / 16.8 / 0.580** | 35.1% / 48.4% |
| `stga_pinq_sink_lr5e2` | `DB silu +pinQ +sink` (`lr=.05`) | .0659 | .0057 (+.0062) | +0.03 | .52 / 2.88 / 18.3 | 3.64 / 17.8 | .115 / .115 / .192 | 1/24 | 3.4 | 19.0% / 20.3 / 0.512 | 35.1% / 48.4% |
| `stga_qkica_pinq_sink` | `DB silu +pinQ +sink qkICA` | .0676 | .0056 (+.0056) | +0.03 | .52 / **3.02** / 18.1 | **3.87 / 17.4** | .119 / .118 / .198 | **0/24** | **3.3** | 0.8% / 25.7 / 0.550 | 34.6% / 48.6% |
| **`stga_relu_pinq_sink`** | **`DB relu +pinQ +sink`** | .0736 | .0062 (+.0071) | +0.02 | .51 / 2.37 / 19.2 | 2.78 / 20.8 | n/a (100%+) | **0/24** | 4.0 | **40.1% / 9.3 / 0.442** | 25.0% / 46.0% |
| `stga_relu_qkica_pinq_sink` | `DB relu +pinQ +sink qkICA` | .0750 | .0061 (+.0067) | +0.02 | .51 / 2.44 / 19.1 | 2.84 / 20.4 | n/a (100%+) | **0/24** | 4.1 | 0.8% / 17.9 / 0.439 | 25.2% / 46.5% |

### 16.2 Qwen3.5-2B (`2k × B = 16`, `ref = 2k`, `lr = 0.03`; 32-doc audit, 64-doc e2e)

| run | config | layer KL | e2e KL (Δloss) | `q` μ/σ med | `q` rate / kurt / PR | `k` kurt / PR | lobe-cut KL (Q / K / both) | twins | `qg` max | `B_h` diagE / row PR / `mean_u_surv` | `sink_E` / neg-B work |
|---|---|---:|---:|---:|---|---|---|---:|---:|---|---|
| *§7.3 canonical `S` (`2k`)* | `S silu` (unpin Q) | .0778 | .0107 (+.0076) | +1.00 | .85 / 1.19 / 46.1 | 4.38 / 29.9 | .158 / .269 / .254 | 0/12 | 21.8 | — | — |
| *§7.3 pinned `S` (`4k`)* | `S silu +pinQ` | .0882 | .0136 (+.0101) | ~0 | ~.5 / 2.36 / 15.1 | 3.43 / 34.0 | — | 12/12 | 17.0 | — | — |
| `stga_raw_s2000` | `DB silu` *(escaped)* | **.0587** | **.0082 (+.0066)** | **+1.49** | **.94 / 0.65 / 68.6** | 4.44 / 29.9 | .101 / .103 / .172 | 0/12 | 9.2 | 17.6% / 33.2 / 0.582 | 0% / 48.5% |
| **`stga_pinq_sink_s2000`** | **`DB silu +pinQ +sink`** | **.0700** | **.0106 (+.0082)** | **+0.03** | **.51 / 3.32 / 30.3** | 4.28 / 30.6 | **.132 / .113 / .207** | **0/12** | **6.2** | 14.6% / 36.8 / 0.510 | 29.2% / 48.7% |
| `stga_qkica_pinq_sink` | `DB silu +pinQ +sink qkICA` | .0707 | .0109 (+.0092) | +0.03 | .52 / **3.53 / 29.1** | 4.37 / 30.1 | .127 / .114 / .205 | **0/12** | 6.3 | 0.4% / 56.4 / 0.475 | 31.3% / 49.0% |
| **`stga_relu_pinq_sink`** | **`DB relu +pinQ +sink`** | .0785 | .0117 (+.0110) | +0.02 | .51 / 2.78 / 33.3 | 3.47 / 36.4 | n/a (100%+) | **0/12** | **5.3** | **21.3% / 26.7 / 0.484** | 18.1% / 47.1% |

Per-layer `stga_pinq_sink_s2000` KL on Qwen3.5-2B vs. canonical `S` (`tga_canon_ica_s2k`): L3 `.1101` vs. `.1174`, L7 `.1193` vs. `.1298`, L11 `.0639` vs. `.0750`, L15 `.0530` vs. `.0615`, L19 `.0428` vs. `.0473`, L23 `.0311` vs. `.0359` — lower at every layer.

### 16.3 Key findings

1. **Verbatim `DB` (`stga_raw`, unpinned `q` + signed `B_h`) triggers the predicted query-linearization escape.**
   With signed $B_h$ and unpinned queries, `q` shifts strongly positive (`q μ/σ = +1.88` on Olmicro, `+1.49` on Qwen; `q_rate = 0.98` and `0.94`) while $B_h$ damps the constant shift (`1^T B` survival `0.41–0.54`). Query kurtosis collapses (`1.19 → 0.46` Olmicro, `1.19 → 0.65` Qwen; `0.26–0.34` in Qwen L11/L15) and `q_PR` inflates (`28.8 → 43.9`, `46.1 → 68.6`), driving KL down to key-only DGA levels (`0.0028` Olmicro, `0.0082` Qwen) by bypassing the query gate.
2. **Pinning `q` without `b_sink` triggers a second escape through `mean(u) @ B_h` and Q's SiLU negative lobe — which `b_sink` closes.**
   In `stga_pinq_nosink_s4000`, $B_h$ prevents §6.4's twin-key pairs (`0/24`), but because zero-mean pinning removes the non-gauge query mean $\mu_Q$, $B_h$ amplifies $\mathbb{E}[u_h]$ by 3× (`mean_u_surv = 1.762` vs. `0.580`) and balances it against SiLU's negative trough on `q`: cutting Q's negative lobe (ReLU in SiLU's place without retraining) blows layer KL from `.069 → .849` (`1.406` in L9). Adding `b_sink` (`stga_pinq_sink`) gives $\mu_Q$ an explicit $H \times d$ home (`29–35%` of routed query energy, `6.7–10.1%` of absolute work), drops `mean_u_surv` to `0.51–0.58`, cuts Q lobe-cut KL 7.3× (`0.849 → 0.116`, cleaner than canonical `S`'s `0.249`), eliminates `q_gain` blowups (`max 3.3–6.3` vs. `21.8–25.8` in `S`), and keeps `freeze()` exact to 4 decimal places (`pinned == frozen` e2e KL everywhere).
3. **`DB + pinQ + b_sink` puts queries on the same 50%-sparse footing as keys and beats canonical (unpinned) `S` on Qwen3.5-2B.**
   On `G = 4`, `HD = 256` Qwen3.5-2B, `stga_pinq_sink_s2000` beats unpinned canonical `S` by 10% on layer KL (`.0700` vs. `.0778`, e2e `.0106` vs. `.0107`) while lifting `q_kurt` 2.8× (`1.19 → 3.32`) and cutting `q_PR` by a third (`46.1 → 30.3`, matching `k_PR = 30.6`). On `G = 2`, `HD = 128` Olmicro-810M, it beats pinned `S` by 34% on layer KL (`.0658` vs. `.0993`, e2e `.0056` vs. `.0079`) and sits close to unpinned `S` (`.0610 / .0043`) with 2.4× sharper queries (`q_kurt = 2.81`, `q_PR = 18.4`). `lr = 0.03` ties `lr = 0.05` on KL (`.0658` vs. `.0659`) while keeping $B_h$ sparser (`row PR 16.8` vs. `20.3`).
4. **`ReLU` closes the negative lobe by construction and makes $B_h$ nearly 2× sparser at modest KL cost.**
   `stga_relu_pinq_sink` gives 100% strictly non-negative Q and K with zero twins (`0/24`, `0/12`), `q_gain max = 4.0 / 5.3`, and much sparser routing (`diag_E = 40.1%`, `row/col PR = 9.3/9.6` on Olmicro; `21.3%`, `26.7/27.9` on Qwen) at `.0736 / .0062` (Olmicro) and `.0785 / .0117` (Qwen, virtually matching canonical SiLU `S`'s `.0778` layer KL).
5. **What $B_h$ learns, K-ICA vs. Q+K ICA, and by-eye reads:**
   - Learned $B_h$ is sparse many-to-many (`row/col PR = 9.3–17.5 / 128` on Olmicro, `26.7–38.3 / 256` on Qwen) with **46–49% of total bilinear work carried by negative (`B_h < 0`) repulsive edges** — confirming why signed routing is load-bearing.
   - Separate **Q+K ICA (`qkICA`)** matches K-ICA fidelity (`.0056` Olmicro, `.0109` Qwen), gives slightly higher Q and K kurtosis (`3.02 / 3.53` and `3.87 / 4.37`) and `0/24` / `0/12` twins, and recovers the same semantic/orthographic edges off-diagonal (`diag_E = 0.4–0.8%`, e.g. Olmicro L4 `q76→k105` `B=+0.92` `L/l`, `q50→k108` `B=+0.88` `S/s`, L14 `q47→k37` `B=+0.56` digits → space-before-number). However, starting $B_h$ from the dense cross-basis matrix $W_Q^{-\top} W_K^{-1}$ leaves $B_h$ ~1.5× denser after distillation (`row PR 25.7` vs. `16.8` on Olmicro; `56.4` vs. `36.8` on Qwen) than K-ICA's $B_h = I$ start.
   - By eye (`cards_olmicro-810m-base_stga_pinq_sink_s4000.md`, `_relu_`, `_qkica_`; `cards_qwen3.5-2b_stga_pinq_sink_s2000.md`), top edges and S/R lens reads are sharp on both diagonal matches (Olmicro L4 orthographic `S/L/F/R/O/A`; L9 `q127→k127` institutions, `q97→k97` nations/cities; L14 `q120→k120` hospitals/infrastructure, `q56→k56` crime/illegal, `q34→k34` line-end → `⏎⏎`, `q37→k37` copula/comparative → predicate adjectives; Qwen L11 `q248→k248` nations/world, L15 `q140→k140` rare entity recall `Vitamin B → Pellagra`, L19 `q78→k78` rare subwords `ymca`/`Centipede`, L23 `q239→k239` epistemic verbs `understand → know/aware`) and cross-channel routing (Olmicro L4 `q47→k73` `.` → `.⏎⏎`, `q88→k11` `schedule·events → meetings·afternoon·traffic`, L14 `q33→k66` `by·acknowledgement to` → proper names, `q124→k71` `has/could → be/been`; Qwen L11 `q181→k42` `⏎⏎ → The`, L15 `q56→k84` subject → auxiliary `had/have/were/will`), while `b_sink` cleanly absorbs L9's document-start sink (`h13/h12 k110`, `A0 = 0.80–0.95`).

   Limits: two hybrid models (no full-RoPE dense model or high-head-count MHA like Olmo-Hybrid-7B yet), one seed per config, 32-doc local audit, card reads from top edges by one reader, and **no §9 blind legibility test on random units yet** (so whether `bTGA + pinQ + b_sink` beats canonical `S` or closes the gap to unretrofitted Stage 1 ICA on random units remains open).

### 16.4 Ratification

Because diagonal `S` did not beat unretrofitted Stage 1 ICA on blind legibility (§9) and suffered from unpinned query
drift, high `q_gain` tails, and forced 1-to-1 channel coupling, **canonical bTGA (`DB`: pinned Q/K SiLU + Hyperball
`B_h` + `q_sink`, initialized from separate Q-ICA and K-ICA, `lr = 0.03`, `NorMuonH` on `W_q`/`W_k`/`B_h` + `NAdam` on
`q_gain >= 1e-4` and `q_sink`)** is ratified as the sole path on `main`. Legacy scripts (`tga_retrofit/blind.py`,
`analysis/channel_census/`), ablation knobs, and non-canonical summary files are pruned from `main`, with the canonical
summaries kept as `data/summary/distill_{olmicro-810m-base_btga_s4000,qwen3.5-2b_btga_s2000}.md` and
`data/summary/cards_{olmicro-810m-base_btga_s4000,qwen3.5-2b_btga_s2000}.md`.

---

## 17. Gated-output relative MSE & blind legibility vs. Stage 1 QK-ICA

*Replacing §16's per-layer attention-distribution objective $\mathrm{KL}(A_T \parallel A_S)$ with **frozen-gate
gated-output relative MSE**
$\|o_{\text{proj}}(G_T \odot (A_S V)) - o_{\text{proj}}(G_T \odot (A_T V))\|_F^2 / \|y_T\|_F^2$
(where $V$, output gate $G_T$, and $o_{\text{proj}}$ stay frozen at the teacher weights, computed through native fused
FlashAttention SDPA with zero $[B, H, T, T]$ HBM allocations). Motivated by two observations: (a) attention KL spends
capacity matching low-value or gated-out attention probabilities (notably the position-0 sink and low-$\|G_T\|$ tokens)
equally with high-impact routing, and (b) output-space MSE weights every attention discrepancy by what actually reaches
the residual stream.*

### 17.1 Position-0 value probe & output-gate unfreezing ablation (Olmicro-810M)

Before choosing whether to keep the output gate $G_T$ frozen or unfreeze it to absorb the position-0 sink, we probed
whether $v(0)$ is actually null in the pretrained teacher by zeroing $V$ at token position 0 across all attention layers
on 64 held-out documents:

- **Olmicro-810M:** zeroing $v(0)$ costs **`0.1200` e2e KL (`+0.1215` Δloss)** — larger than untrained bTGA init.
- **Qwen3.5-2B:** zeroing $v(0)$ costs **`0.0190` e2e KL (`+0.0186` Δloss)** — larger than the entire retrofitted gap.

Position-0 values carry real residual bias, so an output gate cannot simply replace the position-0 attention sink. We
then compared frozen $G_T$, a rank-1 gate correction, full unfrozen $G_T$, and rank-1 gate without `q_sink` on
Olmicro-810M (`4k × B = 16`, `ref = 2k`, `lr = 0.03`, separate Q+K ICA init):

| run | objective / gate | layer KL | e2e KL (Δloss) | `q` rate / kurt / PR | `k` rate / kurt / PR | lobe-cut KL (Q / K / both) | `mean_u_surv` | `sink_E` |
|---|---|---:|---:|---|---|---|---:|---:|
| *§16.1 QK-ICA KL* | `KL(A_T ∥ A_S)`, frozen `G_T` | .0676 | .0056 (+.0056) | .52 / 3.02 / 18.1 | .49 / 3.87 / 17.4 | .119 / .118 / .198 | 0.550 | 34.6% |
| **frozen `G_T`** | **gated-output MSE, frozen `G_T`** | .1406 | **.0051 (+.0038)** | **.49 / 3.97 / 17.9** | **.48 / 4.64 / 16.8** | .209 / .222 / .290 | 0.523 | 32.7% |
| rank-1 `G` | gated-output MSE, rank-1 `G` | .1452 | .0052 (+.0041) | .49 / 4.06 / 17.8 | .48 / 4.70 / 16.8 | .212 / .219 / .281 | 0.516 | 31.8% |
| full `G` | gated-output MSE, unfrozen `G` | .1492 | .0050 (+.0050) | .49 / 4.06 / 17.9 | .48 / 4.70 / 16.8 | .211 / .219 / .278 | 0.515 | 32.3% |
| rank-1 `G`, no `q_sink` | gated-output MSE, `--no-q-sink` | .1522 | .0053 (+.0044) | .50 / 3.68 / 17.0 | .48 / 4.64 / 17.0 | **.854** / .213 / .615 | **1.797** | 0.0% |

1. **Frozen-gate gated-output MSE captures the full win.** Unfreezing the gate (rank-1 or full) does not meaningfully
   improve e2e fidelity (`.0050–.0052`, worse Δloss than frozen `G_T`), leaves `sink_E` unchanged (`31.8–32.7%`), and
   adds non-QK parameter drift.
2. **Dropping `q_sink` still triggers §16.3's Q negative-lobe escape even with a rank-1 gate:** `mean_u_surv` jumps
   3.4× (`0.523 → 1.797`) and Q lobe-cut KL spikes to `.854` (`1.293` in L9), confirming `q_sink` remains load-bearing.
3. **Why higher layer KL coincides with lower e2e KL and sharper neurons:** gated-output MSE stops overfitting low-value
   or gated-out attention probabilities (layer KL rises `.0676 → .1406`), reallocating capacity to high-value routing —
   which cuts e2e Δloss by 32–36% (`+0.0056 → +0.0036–0.0038`), lifts Q/K kurtosis by `+31% / +20%`
   (`3.02 / 3.87 → 3.97 / 4.61`), and removes L9's sink-edge domination from top-work cards.

### 17.2 Ratified canonical gated-output MSE results

Frozen-gate gated-output relative MSE is now the sole canonical distillation objective in `tga_retrofit` (replacing the
custom Triton Flash-KL kernel with native fused SDPA). Summaries live in
`data/summary/distill_{olmicro-810m-base_btga_s4000,qwen3.5-2b_btga_s2000}.md` and
`data/summary/btga_{olmicro-810m-base,qwen3.5-2b}.md`:

| model | run (objective) | rel MSE | layer KL | e2e KL (Δloss) | `q` rate / kurt / PR | `k` rate / kurt / PR | lobe-cut Q / K | twins | `B_h` row/col PR | `sink_E` |
|---|---|---:|---:|---:|---|---|---|---:|---|---:|
| **Olmicro-810M** | §16.1 QK-ICA (`KL`) | — | .0676 | .0056 (+.0056) | .52 / 3.02 / 18.1 | .49 / 3.87 / 17.4 | .119 / .118 | 0/24 | 25.7 / 26.9 | 34.6% |
| **Olmicro-810M** | **`btga_s4000` (gated MSE)** | **.00432** | .1405 | **.0051 (+.0036)** | **.49 / 3.97 / 17.9** | **.48 / 4.61 / 16.8** | .209 / .223 | **0/24** | 29.3 / 29.9 | 32.7% |
| **Qwen3.5-2B** | §16.2 QK-ICA (`KL`) | — | .0707 | **.0109 (+.0092)** | .52 / 3.53 / 29.1 | .48 / 4.37 / 30.1 | .127 / .114 | 0/12 | 56.4 / 58.6 | 31.3% |
| **Qwen3.5-2B** | **`btga_s2000` (gated MSE)** | **.03831** | .1662 | .0148 (+.0097) | **.49 / 4.48 / 27.5** | **.48 / 5.02 / 29.9** | .215 / .229 | **0/12** | 61.9 / 63.8 | 34.9% |

On Olmicro-810M (native NoPE, 4k steps), gated-output MSE beats attention KL on both e2e KL (`.0051` vs. `.0056`) and
Δloss (`+0.0036` vs. `+0.0056`, −36%) while lifting Q/K kurtosis cleanly (`3.97 / 4.61`). On Qwen3.5-2B (partial RoPE →
NoPE, 2k steps), gated-output MSE matches Δloss (`+0.0097` vs. `+0.0092`) with slightly higher e2e KL (`.0148` vs.
`.0109`) and similarly sharp kurtosis gains (`q_kurt 3.53 → 4.48`, `k_kurt 4.37 → 5.02`).

### 17.3 Blind legibility: gated-output bTGA vs. unretrofitted Stage 1 QK-ICA

To test whether canonical gated-output bTGA closes §9's blind legibility gap against unretrofitted Stage 1 ICA, we built
132 leak-free blinded unit cards (60 on Olmicro-810M: 10 bTGA + 10 QK-ICA per layer across L4/L9/L14, balanced KEY and
QUERY; 72 on Qwen3.5-2B: 6 bTGA + 6 QK-ICA per layer across L3/L7/L11/L15/L19/L23, balanced KEY and QUERY) on 128 unseen
DCLM documents (`line >= 15000`). Cards omit all condition labels, raw activation magnitudes, firing rates, and
position-0 attention events, showing only a random 6-char ID, layer, side (`KEY`/`QUERY`), S-lens and R-lens reads,
top-6 peak contexts, 3 distribution-matched 95th-percentile firings, and top-4 non-position-0 attention events. All 132
cards were rated blind on a 1–5 legibility rubric by two Gemini raters (`gemini-4-neon` and `gemini-4-flash`; pooled
inter-rater Spearman $\rho = 0.887$: `0.859` on Olmicro-810M, `0.896` on Qwen3.5-2B):

| scope | n (bTGA + ICA) | bTGA mean (clean, both ≥4) | QK-ICA mean (clean, both ≥4) | AUC (bTGA > ICA) `[95% CI]` | Neon / Flash AUC |
|---|---:|---:|---:|---:|---:|
| **Olmicro-810M** | 30 + 30 | **2.58 (20.0%)** | 2.33 (20.0%) | **0.576** `[.427, .721]` | 0.549 / 0.593 |
| └ KEY | 15 + 15 | 2.30 (13.3%) | **2.43 (20.0%)** | 0.469 `[.267, .687]` | 0.416 / 0.544 |
| └ QUERY | 15 + 15 | **2.87 (26.7%)** | 2.23 (20.0%) | **0.676** `[.467, .860]` | 0.676 / 0.638 |
| **Qwen3.5-2B** | 36 + 36 | 2.33 (11.1%) | **2.74 (25.0%)** | **0.394** `[.271, .525]` | 0.383 / 0.439 |
| └ KEY | 18 + 18 | 2.75 (16.7%) | **2.97 (27.8%)** | 0.437 `[.258, .623]` | 0.415 / 0.480 |
| └ QUERY | 18 + 18 | 1.92 (5.6%) | **2.50 (22.2%)** | **0.340** `[.173, .529]` | 0.327 / 0.404 |
| **Pooled (both models)** | 66 + 66 | 2.45 (15.2%) | **2.55 (22.7%)** | **0.473** `[.377, .568]` | 0.456 / 0.507 |
| └ KEY | 33 + 33 | 2.55 (15.2%) | **2.73 (24.2%)** | 0.454 `[.321, .594]` | 0.423 / 0.505 |
| └ QUERY | 33 + 33 | 2.35 (15.2%) | **2.38 (21.2%)** | 0.498 `[.360, .635]` | 0.489 / 0.512 |

Per-layer pooled ratings (`bTGA / QK-ICA`, `AUC bTGA > ICA`):
- **Olmicro-810M:** L4 `2.35 / 3.20` (`0.330`), **L9 `3.05 / 2.05` (`0.770` `[.530, .955]`, clean `30%` vs. `0%`)**,
  **L14 `2.35 / 1.75` (`0.780` `[.550, .965]`)**.
- **Qwen3.5-2B:** L3 `2.92 / 4.17` (`0.222`, clean `33%` vs. `83%`), L7 `2.58 / 2.00` (`0.653`), L11 `1.50 / 2.17`
  (`0.319`), L15 `2.17 / 3.08` (`0.236`), L19 `2.42 / 2.33` (`0.500`), L23 `2.42 / 2.67` (`0.458`).

#### Key takeaways

1. **Native-NoPE vs. RoPE-stripped models split sharply — and the gap tracks query weight drift.**
   - On **native-NoPE Olmicro-810M**, gated-output bTGA reverses §9's diagonal `S` loss (`0.46 → 0.576`), edging out raw
     Stage 1 QK-ICA overall and winning decisively on **QUERY units (`2.87` vs. `2.23`, `AUC 0.676`)** and on the
     deeper layers **L9 (`0.770`)** and **L14 (`0.780`)**, while raw QK-ICA keeps early orthographic L4 (`0.330`).
     Both sides stay moderately anchored to their Stage 1 ICA start (`cos_init` median `0.436` KEY, `0.444` QUERY), and
     blind scores correlate positively with staying near the ICA start ($\rho = +0.50$ KEY, $+0.46$ QUERY).
   - On **partial-RoPE Qwen3.5-2B** (64/256 RoPE dims stripped to NoPE, 2k steps), bTGA still trails raw QK-ICA
     (`AUC 0.394`, clean `11.1%` vs. `25.0%`), driven primarily by a collapse on **QUERY units (`1.92` vs. `2.50`,
     `AUC 0.340`, 1/18 clean)** and **L3 (`2.92` vs. `4.17`, `AUC 0.222`)**. Measuring weight drift against the Stage 1
     Q-ICA/K-ICA start exposes the mechanism directly: Qwen3.5-2B's keys hold `cos_init = 0.414` (and nearly tie raw
     QK-ICA at `2.75` vs. `2.97`, `AUC 0.437`), whereas its queries drift far off-basis (`cos_init = 0.250`, p10–p90
     `0.16–0.30`) as `W_q` absorbs the stripped 64-dim RoPE positional structure under `G = 4` GQA. By eye, low-scoring
     Qwen3.5-2B bTGA query cards show scattered mixed-domain peaks despite high post-SiLU kurtosis (`4.48`), whereas
     raw QK-ICA retains crisp query units (`L3 h4 c152` initial `P-`, `L3 h1 c74` parliament/governor/senate, `L11 h5
     c202` agencies/police, `L15 h7 c12` negation `not/'t`). Meanwhile, within Qwen3.5-2B's raw QK-ICA itself, RoPE-dim
     energy correlates strongly *negatively* with blind legibility ($\rho = -0.68$ KEY, $-0.39$ QUERY): the clean raw
     QK-ICA units live in the 192 free NoPE dims.
2. **Pooled across both models (`132` cards), canonical gated-output bTGA ties raw QK-ICA on queries (`0.498`) and sits
   just below it overall (`0.473` `[.377, .568]`)** — up slightly from §9's diagonal `S` (`0.45`), with a clear win on
   native-NoPE attention (`0.576`) and a clear remaining cost when stripping RoPE (`0.394`).

   Limits: two raters from one model family (`gemini-4-neon`, `gemini-4-flash`; no cross-lineage raters), 132 total
   cards across two hybrid models (no dense full-RoPE model), Qwen3.5-2B trained for 2k steps rather than 4k, and raw
   QK-ICA rated on its positive-skew pole only (whereas bTGA is genuinely one-sided).

---

## 18. Preserving RoPE on partial-RoPE models: `qk_ica_split` vs. RoPE bTGA

*Testing whether §17.3's Qwen3.5-2B legibility drop (`AUC 0.394`, `QUERY 0.340`, `L3 0.222`) was caused by stripping
Qwen3.5-2B's 64/256 rotary dimensions to NoPE, and comparing two RoPE-preserving bTGA designs against both full-head
(`qk_ica_full`) and rotary/free block-split (`qk_ica_split`) unretrofitted Stage 1 QK-ICA. Code and artifacts live in
`analysis/btga_rope/` (`fit_split_ica.py`, `rope_btga.py`, `train_eval.py`, `blind_rope.py`) and
`data/summary/btga_rope_qwen3.5-2b.json`.*

### 18.1 Stage 1 block-split Q/K ICA (`0..63` rotary vs. `64..255` free) on Qwen3.5-2B

Fitting separate live-subspace `logcosh` FastICA bases on Qwen3.5-2B's 64 rotary dimensions and 192 free (NoPE)
dimensions (same 64 even fit / 64 odd held-out DCLM docs, `T = 512`, `skip = 16`, `rank_tol = 1e-4`) reveals a clean
structural partition in the unmodified teacher:

| layer | K `rot(64)` kurt (`>3`) / `|cos|` | K `free(192)` kurt (`>3`) / `|cos|` | Q `rot(64)` kurt (`>3`) / `|cos|` | Q `free(192)` kurt (`>3`) / `|cos|` |
|---|---:|---:|---:|---:|
| L3 | 1.42 (16.5/64) / 0.69 | **4.34 (117.5/192)** / 0.65 | 1.04 (12.8/64) / 0.63 | **4.25 (115.8/192)** / 0.61 |
| L7 | 0.83 (7.5/64) / 0.61 | 2.08 (67.0/192) / 0.50 | 0.60 (7.8/64) / 0.58 | 1.90 (64.1/192) / 0.46 |
| L11 | 0.41 (2.5/64) / 0.68 | 0.65 (24.0/192) / 0.32 | 0.40 (3.8/64) / 0.61 | 0.60 (26.0/192) / 0.37 |
| L15 | 0.77 (7.5/64) / 0.65 | 1.43 (51.5/192) / 0.38 | 0.53 (7.0/64) / 0.66 | 1.07 (49.0/192) / 0.35 |
| L19 | 1.11 (8.5/64) / 0.61 | **4.53 (115.0/192)** / 0.65 | 0.72 (7.1/64) / 0.66 | 1.07 (58.8/192) / 0.37 |
| L23 | 0.77 (11.5/64) / 0.71 | **4.75 (116.5/192)** / 0.71 | 0.51 (6.1/64) / 0.80 | 1.01 (59.1/192) / 0.34 |

The 64 rotary dims are flat and near-Gaussian (`kurt 0.40–1.42`) yet highly replicable (`split-half |cos| 0.58–0.80`) —
rigid positional axes rather than sparse semantic features — while the heavy-tailed semantic/syntactic structure sits
in the 192 free dims (`kurt 4.25–4.75` at L3/L19/L23, `115–118/192` dims above kurtosis 3).

### 18.2 Two RoPE-preserving bTGA designs (`Qwen/Qwen3.5-2B`, `2k × B = 16`, `lr = 0.03`, `n_train = 4096`)

Because applying RoPE directly to K-ICA-rotated keys would rotate the wrong subspace, both designs map positional-free
neurons $u_i = \operatorname{rms\_normalize}(\operatorname{silu}(\operatorname{pin}_q(W_q x_i))) \odot g_h$ and
$v_j = \operatorname{rms\_normalize}(\operatorname{silu}(\operatorname{pin}_k(W_k x_j)))$ back into native rotary
coordinates *before* `apply_rope`, with exact linear-logit initialization at step 0 and frozen-gate gated-output
relative MSE distillation:

- **Design 1 (`btga_rope_full`, general full-head):** initialized from full-256 Q-ICA and K-ICA; adds a per-KV-head
  Hyperball matrix $C_g \in \mathbb{R}^{d \times d}$ and static `k_sink` (`KV × d`, needed because $\mu_K$ is not
  gauge-invariant under RoPE) so $\tilde{q}_i = R_i(u_i B_h + q_{\text{sink}})$ and
  $\tilde{k}_j = R_j(v_j C_g + k_{\text{sink}})$ (`1.12×` teacher QK params).
- **Design 2 (`btga_rope_split`, partial-RoPE block-split):** initialized from the separate 64-dim rotary and 192-dim
  free Q/K ICA bases; uses small Hyperball $B_{h,\text{rot}}, C_{g,\text{rot}} \in \mathbb{R}^{64 \times 64}$ +
  `k_sink_rot` on dims `0..63` and **standard canonical bTGA** ($B_{h,\text{free}} \in \mathbb{R}^{192 \times 192}$,
  no $C_g$, static content routing edges) on dims `64..255` — **fewer parameters than NoPE bTGA (`1.06×` vs. `1.10×`)**.

| variant | QK params | init rel MSE | final rel MSE | layer KL | e2e KL (Δloss) | `q/k` kurt | lobe-cut Q / K | `qg` max | twins | `cos_init` Q/K (`rot` \| `free`) |
|---|---:|---:|---:|---:|---:|---|---|---:|---:|---|
| *§17.2 NoPE `btga_s2000`* | 1.10× | .4520 | .0383 | .1662 | .0148 (+.0097) | 4.48 / 5.02 | .215 / .229 | 8.7 | 0/12 | `0.250 / 0.414` |
| Design 1 (`btga_rope_full`) | 1.12× | .4096 | .0300 | .1044 | .0119 (+.0074) | 4.14 / 4.62 | .150 / .175 | **2.5** | 0/12 | `0.279 / 0.349` (`0.280/0.347` \| `0.279/0.349`) |
| **Design 2 (`btga_rope_split`)** | **1.06×** | **.3564** | **.0288** | **.1020** | **.0111 (+.0059)** | 4.14 / 4.58 | **.148** / .208 | 2.6 | **0/12** | **`0.326 / 0.458`** (`0.182/0.219` \| **`0.355/0.490`**) |

Design 2 cuts e2e Δloss by **−39%** vs. NoPE bTGA (`+0.0097 → +0.0059`, also −36% below §16's KL-distilled `+0.0092`),
cuts e2e KL by −25% (`0.0148 → 0.0111`, `pinned == frozen` exact), drops `q_gain max` 3.3× (`8.7 → 2.6`), and keeps the
192 free-block neurons tightly anchored to Stage 1 ICA (`cos_init = 0.355` Q / `0.490` K). By contrast, Design 1's
full-head $C_g$ mixes rotary and free dims and lets `W_k` drift further (`0.349` vs. NoPE's `0.414`).

Directly comparing the `192 × 192` free-block routing matrix $B_{h,\text{free}}$ between unretrofitted `qk_ica_split`
($B^{\text{init}}_{h,\text{free}} = \operatorname{diag}(s_Q\tau_Q) W_{Q,\text{free}}^{-\top} W_{K,\text{free}}^{-1}
\operatorname{diag}(s_K\tau_K)$) and distilled `btga_rope_split` shows that **unretrofitted `qk_ica_split` is both
sparser and dramatically lower-rank** (`row PR = 34.8` vs. `44.8`; singular-value `sv_PR = 20.7` vs. `112.4`, because
`NorMuonH` Newton-Schulz whitens $B_{h,\text{free}}$ toward high rank).

### 18.3 4-way blind legibility test on Qwen3.5-2B (`144` cards, `Neon` + `Flash`, $\rho = 0.887$)

Using §17.3's exact leak-free card format on the same 128 unseen DCLM documents (`line >= 15000`), we sampled `36`
units per condition (`3 KEY + 3 QUERY` per layer × 6 layers = `144` shuffled cards) across all four conditions
simultaneously, rated blind by `gemini-4-neon` and `gemini-4-flash` (inter-rater Spearman $\rho = 0.887$):

| condition | ALL mean (clean, both ≥4) | KEY mean (clean) | QUERY mean (clean) | AUC vs `qk_ica_full` `[95% CI]` | AUC vs `qk_ica_split` `[95% CI]` |
|---|---:|---:|---:|---:|---:|
| **`btga_rope_split` (Design 2)** | **2.85 (30.6%)** | **3.11 (38.9%)** | **2.58 (22.2%)** | **0.473** `[.339, .609]` | **0.475** `[.344, .609]` |
| `btga_rope_full` (Design 1) | 2.53 (22.2%) | 2.67 (33.3%) | 2.39 (11.1%) | 0.409 `[.284, .542]` | 0.403 `[.275, .533]` |
| **`qk_ica_split`** *(raw Stage 1)* | **2.92 (36.1%)** | **3.19 (44.4%)** | 2.64 (27.8%) | 0.495 `[.361, .629]` | — |
| `qk_ica_full` *(raw Stage 1)* | 2.90 (38.9%) | 2.92 (38.9%) | **2.89 (38.9%)** | — | — |

Head-to-head **Design 2 > Design 1:** `AUC = 0.579 [.451, .704]` (`Neon 0.577`, `Flash 0.568`; `KEY 0.594`, `QUERY 0.539`).

Per-layer pooled means (`btga_rope_split / btga_rope_full / qk_ica_split / qk_ica_full`):
L3 **`4.00`** `/ 3.75 / 3.67 / 3.83` (`67%` clean — L3 completely rescued from NoPE's `2.92`), L7 `3.17 / 2.50 / 3.33 / 4.08`,
L11 `2.17 / 2.08 / 3.00 / 1.17`, L15 `2.25 / 2.00 / 1.75 / 1.17`, L19 `2.33 / 3.00 / 2.00 / 3.33`, L23 `3.17 / 1.83 / 3.75 / 3.83`.

Stratifying the split conditions by rotary (`0..63`, 25% of dims) vs. free (`64..255`, 75% of dims) isolates the entire
remaining gap:

| split condition & block | n | mean (clean) | KEY mean | QUERY mean |
|---|---:|---:|---:|---:|
| **`btga_rope_split` — `free` (`64..255`)** | 25 | **3.26 (44.0%)** | **3.46** | **3.04** |
| **`qk_ica_split` — `free` (`64..255`)** | 25 | 3.14 (**48.0%**) | 3.38 | 2.88 |
| `btga_rope_split` — `rot` (`0..63`) | 11 | 1.91 (0.0%) | 2.20 | 1.67 |
| `qk_ica_split` — `rot` (`0..63`) | 11 | 2.41 (9.1%) | 2.70 | 2.17 |

- On the **192 free (content) dims**, `btga_rope_split` matches/edges out `qk_ica_split` on both sides (`mean 3.26` vs.
  `3.14`, `AUC = 0.503 [.339, .659]`, with clean free-block units across depth such as `L3 Q h4 c109` `you/your`,
  `L3 Q h5 c144` all-caps acronyms, `L3 K h0 c187` `such as / like` exemplifiers, `L3 Q h2 c221` opening `(`,
  `L7 Q h0 c253` `standard/normally/default`, and `L23 K h0 c154` seasons/years).
- The entire `-0.07` overall gap (`2.85` vs. `2.92`) comes from the **64 rotary dims** (`1.91` vs. `2.41`, `0%` clean),
  which are positional machinery rather than semantic units.

### 18.4 Practical recommendation: `qk_ica_split` as the main technique for real use

Putting §§9, 10, 17, and 18 together gives a sharp operational split:

1. **Primary technique for real interpretability, cataloging, and circuit reading on pretrained models: unretrofitted
   block-split QK-ICA (`qk_ica_split`, reducing to full-head `qk_ica` when `rotary_dim == 0`).**
   - **Zero fidelity loss (`0.0000` KL / `0.0000` Δloss):** exact invertible basis on the unmodified teacher weights.
   - **Negligible cost:** fits in seconds–minutes from 64 documents with no training cache, distillation, or tuning.
   - **Exact content/position split & sparser static routing:** on partial-RoPE models, the unmodified teacher logit
     decomposes exactly as
     $$s_{ij} = \underbrace{\langle R_i q_{T,\text{rot}}(i), R_j k_{T,\text{rot}}(j)\rangle}_{\text{rotary positional block}} + \underbrace{\big(z_{Q,\text{free}}(i)\, B^{\text{init}}_{h,\text{free}} + b^{\text{init}}_{\text{sink,free}}\big) \cdot z_{K,\text{free}}(j)}_{\text{exact static content routing}},$$
     giving a sparser, lower-rank $B^{\text{init}}_{h,\text{free}}$ (`row PR 34.8`, `sv_PR 20.7`) than distilled
     `btga_rope_split` (`44.8`, `112.4`) while matching it on blind legibility (`3.14 / 48%` clean on the free dims;
     `2.92 / 36.1%` overall).
   - **Practical caveat:** `qk_ica_split` is linear and two-sided (~55%/45% `+`/`−` energy split, dense `PR ~ 49`), so
     high-kurtosis channels carry two poles (both worth cataloging) and attribution includes `(--)` double-negative
     edges.
2. **When to retrofit bTGA (`btga` on native-NoPE; `btga_rope_split` on partial-RoPE):** when you specifically need a
   **one-sided, 50%-sparse, ON/OFF gated QK architecture** (eliminating `(--)` edges and halving activation PR for
   clean single-neuron ablation/steering, or testing condition `DB` without pretraining from scratch) — or on
   native-NoPE models like Olmicro-810M where gated-output bTGA lifts mid/late layer legibility above raw QK-ICA
   (§17.3: `AUC 0.576`, `QUERY 0.676`, `L9 0.770`, `L14 0.780`).

   Limits: one partial-RoPE model (`Qwen/Qwen3.5-2B`, 2k steps), two Gemini blind raters (`gemini-4-neon`,
   `gemini-4-flash`; no cross-lineage raters), and raw `qk_ica_split` rated on its positive-skew pole only.

---

## 19. Retrofitting bGDN (`C`) onto ordinary GDN via LM uptraining (`Olmicro-810M-base`)

*Testing the Gated DeltaNet analog of bTGA retrofitting: inserting `pretrain-experiment` condition `C`'s per-head
identity-initialized Hyperball routing matrix $B_h \in \mathbb{R}^{128 \times 128}$ ($\tilde{q}_h = \operatorname{l2norm}(q_h)\, B_h$,
Frobenius radius $\sqrt{128}$) into the 12 ordinary GDN layers (`L0–3, L5–8, L10–13`, 16 heads × 128 key dim, `3.15M`
new parameters) of `allenai/olmicro-810m-base`. Unlike softmax attention → bTGA, ordinary GDN already applies
`conv1d → SiLU → L2norm` to both Q and K, so $B_h = I$ matches unmodified Olmicro-810M-base at step 0 (`32`-doc CE
`2.87906` vs. `2.87886`, `KL = 0.00030`) with zero teacher-distillation error. Uptraining therefore uses end-to-end
next-token cross-entropy loss on DCLM (`23,714` unique training docs, `T = 512`), comparing strictly matched arms over
identical document order with `NorMuonH` (Hyperball on `q_proj`, `k_proj`, `B_h`) + `NAdam` (`q_conv_w`, `k_conv_w`)
and WSD+`rsqrt` cooldown to 0, evaluated on `128` held-out DCLM docs and `128` OOD Code docs (`act-code.jsonl`).
Code lives in `analysis/bgdn_retrofit/`; compact results and top off-diagonal edge cards live in
`data/summary/bgdn_olmicro-810m-base.json` and `data/summary/cards_olmicro-810m-base_bgdn_b_only_s500.md`.*

### 19.1 LR screen (`150` steps × `B = 16` = `1.23M` tokens)

Because Olmicro-810M-base's GDN weights are already converged, `NorMuonH` LRs in the local-distillation range
(`≥ 1e-3` on `W_q/W_k`, `≥ 3e-3` on `B_h`) over-perturb the pretrained minimum (`bgdn_b_only` at `lr = 3e-2` jumps
`+0.080` DCLM / `+0.146` Code as `cos(B, I)` falls to `0.664`). Lowering LR recovers a clean U-curve peaking around
`lr = 1e-4` (`B = 16`) for `W_q/W_k` (`gdn_qk -0.00254` DCLM / `-0.00038` Code; `bgdn_qk -0.00287` / `-0.00019`) and
`lr = 5e-4..1e-3` for `B_h` alone (`bgdn_b_only` at `1e-3`: `-0.00293` DCLM / `-0.00008` Code, `KL = 0.00357`; at
`5e-4`: `-0.00223` DCLM / `-0.00066` Code).

### 19.2 Matched `500`-step uptraining (`B = 32`, `8.19M` unique DCLM tokens) & surgical `B_h` decomposition

| arm | trainable | opt / lr (`B_h` lr) | val DCLM (`Δ`) | val Code OOD (`Δ`) | KL vs base | `cos(B, I)` / `off_E` | `Q / K` kurt (rot) | `Q / K` pos | `uSurv` |
|---|---:|---|---:|---:|---:|---|---|---|---:|
| `base` | 0 | — | `2.89113` | `1.55956` | `0.00000` | — | `0.88 / 0.71` (`0.09 / 0.00`) | `.489 / .482` | — |
| `gdn_qk_s500` | `50.5M` | `NorMuonH 2e-4` | **`2.88568` (`-0.00545`)** | `1.55921` (`-0.00035`) | `0.00848` | — | `0.88 / 0.70` | `.489 / .482` | — |
| **`bgdn_b_only_s500`** | **`3.15M`** | **`NorMuonH 1e-3`** | `2.88576` (`-0.00537`) | **`1.55904` (`-0.00052`)** | **`0.00804`** | `0.9975 / 0.49%` | `0.88 / 0.71` | `.489 / .482` | `1.001` |
| `bgdn_qk_s500` | `53.7M` | `NorMuonH 2e-4` (`1e-3`) | `2.88579` (`-0.00534`) | `1.56063` (`+0.00107`) | `0.01302` | `0.9977 / 0.46%` | `0.88 / 0.70` | `.489 / .482` | `1.001` |
| `bgdn_qk_push_s500` | `53.7M` | `NorMuonH 1e-3` (`3e-3`) | `2.89637` (`+0.00524`) | `1.57928` (`+0.01972`) | `0.02872` | `0.9811 / 3.72%` | `0.84 / 0.65` | `.489 / .482` | `0.999` |
| `bgdn_b_only_nadam_s500` | `3.15M` | `NAdam 1e-3` | `2.89042` (`-0.00071`) | `1.56831` (`+0.00875`) | `0.01891` | `0.9810 / 3.73%` | `0.88 / 0.71` | `.489 / .482` | `1.071` |

Zero-retrain inference ablations isolating diagonal gain rescaling (`diag_only`), pure off-diagonal routing
(`offdiag_only`: `diag(B_h) = 1`), and non-negative routing (`pos_only`: `B_h.clamp_min(0)`):

| arm | full DCLM | `diag_only` DCLM | `offdiag_only` (`I + off`) | `pos_only` (`B ≥ 0`) | full / `diag` / `off` Code | `diag_work` / `neg_B_work` |
|---|---:|---:|---:|---:|---|---|
| **`bgdn_b_only_s500`** | **`2.88576`** | `2.89106` | **`2.88589`** | `2.88799` | **`1.55904`** / `1.55967` / **`1.55904`** | `53.5%` / `23.2%` |
| `bgdn_qk_s500` | `2.88579` | `2.88642` | `2.88582` | `2.88613` | `1.56063` / `1.55917` / `1.56068` | `54.7%` / `22.6%` |
| `bgdn_qk_push_s500` | `2.89637` | `2.89257` | `2.89648` | `2.89639` | `1.57928` / `1.57077` / `1.57945` | `32.8%` / `33.6%` |
| `bgdn_b_only_nadam_s500` | `2.89042` | `2.89111` | `2.89039` | `2.88883` | `1.56831` / `1.55975` / `1.56830` | `34.2%` / `32.9%` |

### 19.3 Key takeaways

1. **Pretrained ordinary GDN stays locked in its 1-to-1 basin — uptraining does not reproduce from-scratch bGDN
   reorganization.** In the clean regime `B_h` stays at `cos(B, I) = 0.9975` (`0.49%` off-diagonal L2 energy, growing
   gently with depth from `0.35%` at L0 to `0.57%` at L13), nowhere near from-scratch Sprout 1.1 bGDN's
   `cos(B, I) = 0.14–0.28`. Pushing `B_h` further off `I` (`cos(B, I) = 0.981` under `bgdn_qk_push` or unconstrained
   `NAdam 1e-3`, where per-entry RMS scaling takes ~3× larger off-diagonal steps than `NorMuonH`'s spectral scaling)
   hurts both DCLM and OOD Code (`diag_only` beats `full` on both) and slightly softens Q/K kurtosis (`0.88/0.71 →
   0.84/0.65`).
2. **As a frozen-QK cross-channel adapter, `bgdn_b_only` matches 16× larger QK uptraining via pure off-diagonal
   routing.** Training only `3.15M` `B_h` params on frozen `W_q`/`W_k`/`conv1d` captures 97% of `50.5M`-param
   `gdn_qk_s500`'s DCLM gain (`-0.00537` vs. `-0.00545`), edges it out on OOD Code (`-0.00052` vs. `-0.00035`), and
   stays closer to `base` (`KL = 0.00804` vs. `0.00848`). Diagonal rescaling alone is inert (`-0.00007` DCLM,
   `+0.00011` Code); `offdiag_only` carries **98% of the DCLM gain and 100% of the Code gain** (`46.5%` of L1
   adjacent-token bilinear work), and zeroing negative repulsive entries (`pos_only`) loses **42%** of the DCLM gain
   (`-0.00537 → -0.00314`).
3. **Joint `bgdn_qk` adds nothing over `gdn_qk`, and triggers zero query-linearization escape.** Once `W_q`/`W_k`
   are trainable, `bgdn_qk_s500` ties `gdn_qk_s500` on DCLM while degrading OOD Code (`+0.00107`, reverted to
   `-0.00039` by zeroing `offdiag(B_h)`). Unlike unpinned bTGA (§16.3), `Q_pos_rate = 0.489`, `K_pos_rate = 0.482`,
   `mean_u_surv = 0.999–1.001`, and `lobeCut dQ` (`+0.243..+0.261` vs. base `+0.251`) show zero linearization or
   negative-lobe escape.
4. **By-eye top off-diagonal edges are replicable across arms and optimizers.** The same high-work edges emerge
   independently in `bgdn_b_only_s500`, `bgdn_qk_s500`, and `bgdn_b_only_nadam_s500`
   (`data/summary/cards_olmicro-810m-base_bgdn_b_only_s500.md`), including attribution verbs → proper surnames
   (`L13 h9 q120 → k86`, `B = +0.023`), sentence-end punctuation attracting list/paragraph breaks (`L0 h1 q102 → k23`,
   `+0.026`) while repelling mid-clause nouns (`q102 → k16`, `-0.026`), sparse clause boundaries → paragraph openers
   (`L8 h11 q110 → k15`, `+0.022`, `Q kurt = 28.2`), and discourse connectives repelling proper-noun keys
   (`L13 h1 q50 → k127`, `-0.022`). Because Olmicro-810M-base's native GDN channels are relatively dense (`Q/K kurt
   0.88/0.71`, `Q/K PR 7.9/12.7`), many top-L1-work edges still involve high-rate structural channels.

   Limits: one model (`allenai/olmicro-810m-base`), 8.19M unique DCLM tokens (`bgdn_b_only` still descending at step
   500), one seed per arm, and no reverse-retrofit test (`Sprout 1.1 bGDN → ordinary GDN`) yet.
