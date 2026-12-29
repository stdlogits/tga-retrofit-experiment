# Findings

Current-only technical findings for `stdlogits/tga-retrofit-experiment`, covering our bilinear retrofitting results on
pretrained hybrid transformers:

1. **Canonical bTGA retrofit (`DB`) with frozen-gate gated-output relative MSE** — retrofitting pretrained softmax
   attention layers on `allenai/olmicro-810m-base` (native NoPE, `G = 2`, `d = 128`) and `Qwen/Qwen3.5-2B` (partial
   RoPE, `G = 4`, `d = 256`), including blind legibility against unretrofitted Stage 1 QK-ICA and the partial-RoPE
   extension (`btga_rope_split` vs. `qk_ica_split`).
2. **bGDN retrofit (`C`) via LM uptraining** — inserting identity-initialized per-head Hyperball routing matrices $B_h$
   into the 12 ordinary Gated DeltaNet layers of `allenai/olmicro-810m-base`, measuring both basin lock-in and
   parameter-efficient off-diagonal cross-channel adaptation.
3. **bKDA retrofit via LM uptraining** — upgrading pretrained GDN's scalar per-head decay to uniform-initialized
   per-key-channel vector decay (`f_proj`, `dt_bias`, `A_log`) alongside per-head Hyperball $B_h = I$ on
   `allenai/olmicro-810m-base`, isolating per-channel timescale differentiation via matched controls and 2D zero-retrain
   surgical ablations.

---

## Executive summary

- **Gated-output relative MSE is the canonical bTGA distillation objective.** Matching the frozen teacher's gated
  attention block output $\|o_{\text{proj}}(G_T \odot (A_S V)) - o_{\text{proj}}(G_T \odot (A_T V))\|_F^2 / \|y_T\|_F^2$
  via native fused SDPA stops overfitting low-value or gated-out attention probabilities (notably position-0 sinks). On
  `Olmicro-810M-base`, it reaches **`0.0051` e2e KL / `+0.0036` Δloss** (`0.0043` rel MSE, **96%** of the untrained
  gap closed, −36% Δloss vs. attention-KL distillation), lifts Q/K excess kurtosis to `3.97 / 4.61` with `0/24` twins,
  and wins blind legibility over unretrofitted Stage 1 QK-ICA (`AUC = 0.576`, `QUERY = 0.676`, `L9 = 0.770`,
  `L14 = 0.780`).
- **On partial-RoPE models (`Qwen3.5-2B`), preserving RoPE rescues both fidelity and query legibility.** Stripping
  64/256 rotary dims to NoPE forces `W_q` off its Stage 1 ICA basis (`cos_init = 0.250`) and hurts blind query
  legibility (`AUC = 0.340`). Block-split RoPE bTGA (`btga_rope_split`, `1.06×` QK params) preserves RoPE on dims
  `0..63` and applies canonical bTGA on the 192 free dims, cutting Δloss by **−39%** (`+0.0097 → +0.0059`, e2e KL
  `0.0111`) and matching unretrofitted block-split QK-ICA (`qk_ica_split`) on free-block blind legibility (`3.26` vs.
  `3.14`, `AUC = 0.503`).
- **Practical guidance for attention interpretability:** For zero-KL (`0.0000`) cataloging and static circuit reading of
  unmodified pretrained weights, **unretrofitted block-split Stage 1 QK-ICA (`qk_ica_split`)** is the fastest,
  sparsest, lowest-rank default. Retrofit **bTGA** (`btga` on native-NoPE; `btga_rope_split` on partial-RoPE) when you
  need a genuinely one-sided, 50%-sparse, gated QK architecture for causal interventions or NoPE mid/late-layer query
  gains.
- **Pretrained ordinary GDN stays locked in its 1-to-1 basin, yet frozen-QK $B_h$ is a strong off-diagonal adapter.**
  Inserting $B_h = I$ (`3.15M` params) into `Olmicro-810M-base`'s 12 GDN layers matches base logits at step 0
  (`KL = 0.00030`). Over `8.19M` unique DCLM tokens, clean uptraining leaves $B_h$ near identity (`cos(B, I) = 0.9975`,
  `0.49%` off-diagonal energy — no from-scratch bGDN reorganization), while training only `3.15M` $B_h$ params on
  frozen Q/K/conv (`bgdn_b_only_s500`) captures **97%** of `16×` larger `50.5M`-param `gdn_qk_s500`'s DCLM gain
  (`-0.00537` vs. `-0.00545`) and beats it on OOD Code (`-0.00052` vs. `-0.00035`) with lower drift (`KL = 0.00804`).
  Surgical zero-retrain ablations prove diagonal rescaling is inert (`-0.00007` DCLM), pure off-diagonal routing
  carries **98% of DCLM and 100% of Code gain**, and repulsive negative entries carry **42%** of the DCLM gain.
- **Uniform-initialized bKDA (`B_h` + vector $\alpha$) beats every bGDN and full-QK arm on DCLM via genuine dynamic
  per-channel timescale differentiation.** Tiling GDN's scalar decay (`a_proj`, `dt_bias`) uniformly across all 128 key
  channels preserves exact step-0 logits (`KL = 0.00027`) while breaking channel symmetry immediately at step 0. Over
  identical `8.19M` unique DCLM tokens (`500` steps × `B = 32`), **`bkda_b_alpha_s500`** (`28.3M` params) reaches
  **`-0.00606` DCLM** (`+0.00035` Code, `KL = 0.01004`), outperforming `bgdn_b_only_s500` (`-0.00534`), `50.5M`-param
  `gdn_qk_s500` (`-0.00545`), `53.7M`-param `bgdn_qk_s500` (`-0.00534`, Code `+0.00107`), scalar decay control
  `bgdn_b_a_s500` (`-0.00566`), and static per-channel `dt_bias` `bkda_b_static_s500` (`-0.00561`). Pure vector-$\alpha$
  KDA (`kda_alpha_only_s500`, $B_h = I$ frozen) reaches **`-0.00392` DCLM and `-0.00016` OOD Code at `KL = 0.00398`**,
  with **94%** of its gain coming from zero-mean per-channel differentiation (only **8%** scalar retuning; **77%**
  dynamic `f_proj(x)` vs. **23%** static `dt_bias`). Inside long-memory heads, channels split into fast-forgetting
  paragraph/clause boundaries (`0.40–0.59×` head median half-life) vs. slow-forgetting paragraph openers, measurement
  units, and topic nouns (`1.46–1.97×`).

---

## 1. Canonical bTGA retrofit (gated-output relative MSE)

### 1.1 Architecture, initialization, and objective

Canonical bTGA (`tga_retrofit`, `pretrain-experiment` condition `DB`) replaces each target softmax attention layer's QK
path with NoPE, pinned pre-norm SiLU on both queries and keys, per-head Hyperball bilinear routing
$B_h \in \mathbb{R}^{d \times d}$ ($\|B_h\|_F = \sqrt{d}$), and a per-head static query bias
$q_{\text{sink},h} \in \mathbb{R}^{d}$:

$$
\begin{aligned}
z_{q,h} &= \operatorname{pin}_q(W_{q,h} x + b_{q,h}), &
u_h &= \operatorname{rms\_normalize}(\operatorname{silu}(z_{q,h})) \odot g_h \quad (g_h \ge 10^{-4}), \\
\tilde{q}_h &= u_h B_h + q_{\text{sink},h}, &
v_g &= \operatorname{rms\_normalize}(\operatorname{silu}(\operatorname{pin}_k(W_{k,g} x))).
\end{aligned}
$$

Every architectural element addresses a measured failure mode:

- **Separate Q-ICA and K-ICA initialization:** Stage 1 (`rslens.ica`) fits live-subspace `logcosh` FastICA
  independently per query head $(W_Q, W_Q^{-1}, \mu_Q, \tau_Q, s_Q)$ and per KV head $(W_K, W_K^{-1}, \mu_K, \tau_K,
  s_K)$ with exact invertible nullspace completion when rank-deficient and skew orientation onto SiLU's positive pass
  side. Absorbing them into $W_q$, $W_k$, $B_h \propto \operatorname{diag}(s_Q\tau_Q) W_Q^{-\top} W_K^{-1}
  \operatorname{diag}(s_K\tau_K)$ (rescaled to radius $\sqrt{d}$), and $q_{\text{sink},h} \propto \mu_Q^\top W_K^{-1}
  \operatorname{diag}(s_K\tau_K)$ preserves exact teacher linear logits at step 0 up to per-head `q_gain` calibration.
- **Q and K pinning + `q_sink`:** Key pinning blocks softmax's key shift-invariance escape; query pinning blocks
  left-nullspace query linearization ($c^\top B_h = 0$); and `q_sink` gives the non-gauge query mean $\mu_Q$ an
  explicit home so pinned query neurons stay 50%-sparse without twin-key duplication or Q negative-lobe workarounds.
- **Frozen-gate gated-output relative MSE:** Each layer distills locally from cached teacher inputs `x` on
  $$
  \mathcal{L}_{\text{out}} = \frac{\|o_{\text{proj}}(G_T \odot (A_S V)) - o_{\text{proj}}(G_T \odot (A_T V))\|_F^2}{\|y_T\|_F^2}
  $$
  over positions $t \ge 16$, keeping $V$, the teacher output gate $G_T$, and $o_{\text{proj}}$ strictly frozen.
  Because $\tilde{q}_h$ and $v_g$ keep standard `[B, H, T, d]` / `[B, KV, T, d]` shapes, training runs directly on
  native fused causal SDPA (`enable_gqa=True`) with zero `[B, H, T, T]` HBM allocations.
- **Optimization & `freeze()`:** `sprout.optim.NorMuonH` (Hyperball retraction on $W_q, W_k, B_h$) + `NAdam`
  (`q_gain >= 1e-4`, `q_sink`, optional `q_bias`) at `lr = 0.03`, `B = 16`, under `WSDSchedule` (2% warmup, `1/sqrt(t)`
  decay past 75% of `--ref-steps`, 25% `1 - sqrt(u)` cooldown to 0). After training, `freeze()` folds both Q and K
  pinning statistics into linear weights and biases for zero runtime pinning overhead and unchanged KV-cache shapes.

### 1.2 Position-0 value probe & output-gate ablation (`Olmicro-810M-base`)

Before locking frozen-gate gated-output MSE as the canonical target, we tested whether position-0 values $v(0)$ are
effectively null (in which case an unfrozen output gate $G$ could absorb the position-0 attention sink) by zeroing
$V$ at position 0 across all attention layers on `64` held-out DCLM documents:

- **`Olmicro-810M-base`:** zeroing $v(0)$ costs **`0.1200` e2e KL (`+0.1215` Δloss)** — larger than untrained bTGA init.
- **`Qwen3.5-2B`:** zeroing $v(0)$ costs **`0.0190` e2e KL (`+0.0186` Δloss)** — larger than the entire retrofitted gap.

Position-0 values carry genuine residual bias, so an output gate cannot simply replace the position-0 attention sink.
We then compared attention-KL distillation against gated-output MSE with frozen $G_T$, a rank-1 per-head gate shift,
full unfrozen $G_T$, and rank-1 gate without `q_sink` (`Olmicro-810M-base`, `4k × B = 16`, `ref = 2k`, `lr = 0.03`,
separate Q+K ICA init; [data/summary/gated_audit_olmicro-810m-base.md](../data/summary/gated_audit_olmicro-810m-base.md),
[data/summary/gated_distill_olmicro-810m-base.md](../data/summary/gated_distill_olmicro-810m-base.md)):

| objective / gate | layer KL | e2e KL (Δloss) | `q` rate / kurt / PR | `k` rate / kurt / PR | lobe-cut KL (Q / K / both) | `mean_u_surv` | `sink_E` |
|---|---:|---:|---|---|---|---:|---:|
| Attention `KL(A_T ∥ A_S)`, frozen `G_T` | .0676 | .0056 (+.0056) | .52 / 3.02 / 18.1 | .49 / 3.87 / 17.4 | .119 / .118 / .198 | 0.550 | 34.6% |
| **Gated-output MSE, frozen `G_T`** | .1406 | **.0051 (+.0038)** | **.49 / 3.97 / 17.9** | **.48 / 4.64 / 16.8** | .209 / .222 / .290 | 0.523 | 32.7% |
| Gated-output MSE, rank-1 `G` | .1452 | .0052 (+.0041) | .49 / 4.06 / 17.8 | .48 / 4.70 / 16.8 | .212 / .219 / .281 | 0.516 | 31.8% |
| Gated-output MSE, full unfrozen `G` | .1492 | .0050 (+.0050) | .49 / 4.06 / 17.9 | .48 / 4.70 / 16.8 | .211 / .219 / .278 | 0.515 | 32.3% |
| Gated-output MSE, rank-1 `G`, no `q_sink` | .1522 | .0053 (+.0044) | .50 / 3.68 / 17.0 | .48 / 4.64 / 17.0 | **.854** / .213 / .615 | **1.797** | 0.0% |

Three conclusions follow directly:

1. **Frozen `G_T` captures the entire win:** unfreezing the output gate (rank-1 or full) does not improve e2e fidelity
   (`.0050–.0052`, worse Δloss than frozen `G_T`), leaves `sink_E` unchanged (`31.8–32.7%`), and adds non-QK drift.
2. **`q_sink` remains load-bearing:** dropping `q_sink` still triggers the Q negative-lobe escape even with a rank-1
   gate (`mean_u_surv` jumps 3.4× to `1.797`, and Q lobe-cut KL spikes to `.854`, `1.293` in L9).
3. **Higher layer KL coincides with better e2e fidelity and sharper neurons:** gated-output MSE stops overfitting
   low-value or gated-out attention weights (layer KL rises `.0676 → .1406`) and puts capacity where $G_T \odot (A V)$
   actually moves the residual stream — cutting e2e Δloss by **32–36%**, lifting Q/K excess kurtosis by `+31% / +20%`,
   and removing L9's sink-edge domination from top-work cards.

### 1.3 Canonical gated-output bTGA results (`Olmicro-810M-base` & `Qwen3.5-2B`)

Full distillation summaries and gate/geometry audits live in
[distill_olmicro-810m-base_btga_s4000.md](../data/summary/distill_olmicro-810m-base_btga_s4000.md),
[btga_olmicro-810m-base.md](../data/summary/btga_olmicro-810m-base.md),
[distill_qwen3.5-2b_btga_s2000.md](../data/summary/distill_qwen3.5-2b_btga_s2000.md), and
[btga_qwen3.5-2b.md](../data/summary/btga_qwen3.5-2b.md) (`64` held-out DCLM docs e2e, `32` per-layer; `ref = 2000`,
`lr = 0.03`, `B = 16`):

| model (`run`) | init e2e KL (Δloss) | pinned e2e KL (Δloss) | frozen e2e KL (Δloss) | rel MSE (init → final) | layer KL | `q` rate / posE / kurt / PR | `k` rate / posE / kurt / PR | twins | `B_h` row/col PR | neg-B work | `sink_E` | RTX 4090 speed |
|---|---:|---:|---:|---:|---:|---|---|---:|---|---:|---:|---:|
| **Olmicro-810M** (`btga_s4000`) | .1202 (+.1139) | .0051 (+.0035) | **.0051 (+.0036)** | .0857 → **.0043** | .1405 | .49 / 94.6% / **3.97** / 17.9 | .48 / 94.4% / **4.61** / 16.8 | **0/24** | 29.3 / 29.9 | 46.9% | 32.7% | `26.6 ms/step` (`106s`) |
| **Qwen3.5-2B** (`btga_s2000`) | .2560 (+.2345) | .0148 (+.0098) | **.0148 (+.0097)** | .4520 → **.0383** | .1662 | .49 / 94.6% / **4.48** / 27.5 | .48 / 94.3% / **5.02** / 29.9 | **0/12** | 61.9 / 63.8 | 48.2% | 34.9% | `103.2 ms/step` (`206s`) |

Per-layer breakdown (frozen exported checkpoints):

| model / layer | init → final rel MSE | init → final KL | q / k pass | q / k kurt | q / k PR | `B_h` row / col PR | `sink_E` |
|---|---:|---:|---|---|---|---|---:|
| Olmicro **L4** | .1489 → .0043 | .9536 → .1385 | .50 / .49 | 4.00 / 4.89 | 17.8 / 16.3 | 28.6 / 29.1 | 30.3% |
| Olmicro **L9** | .0651 → .0043 | 1.1586 → .1432 | .50 / .48 | 3.88 / 4.45 | 18.3 / 17.3 | 29.7 / 30.3 | 28.7% |
| Olmicro **L14** | .0430 → .0044 | .6919 → .1397 | .49 / .48 | 4.03 / 4.48 | 17.6 / 16.9 | 29.7 / 30.3 | 39.1% |
| Qwen3.5 **L3** | .7064 → .0348 | 1.1515 → .1873 | .49 / .49 | 5.04 / 5.41 | 25.9 / 27.0 | 66.8 / 68.1 | 40.3% |
| Qwen3.5 **L7** | .4711 → .0605 | 1.0205 → .1796 | .50 / .48 | 4.37 / 5.64 | 27.9 / 28.0 | 50.0 / 51.0 | 35.4% |
| Qwen3.5 **L11** | .4711 → .0602 | .9920 → .1339 | .50 / .48 | 3.83 / 4.33 | 31.4 / 33.8 | 65.6 / 68.9 | 31.1% |
| Qwen3.5 **L15** | .3354 → .0388 | 1.0365 → .1328 | .50 / .48 | 4.36 / 4.74 | 30.0 / 30.7 | 64.4 / 66.0 | 27.2% |
| Qwen3.5 **L19** | .5470 → .0294 | 1.5038 → .1304 | .50 / .48 | 4.50 / 4.66 | 26.5 / 32.0 | 60.8 / 63.1 | 43.1% |
| Qwen3.5 **L23** | .1812 → .0062 | 1.0688 → .2329 | .48 / .47 | 4.77 / 5.36 | 23.5 / 28.0 | 63.9 / 65.4 | 32.2% |

Mechanistic properties and by-eye routing edge cards
([cards_olmicro-810m-base_btga_s4000.md](../data/summary/cards_olmicro-810m-base_btga_s4000.md),
[cards_qwen3.5-2b_btga_s2000.md](../data/summary/cards_qwen3.5-2b_btga_s2000.md)):

- **Zero escape and exact freeze:** Both models hold `q μ/σ med = +0.02`, `q/k rate = 0.49/0.48`, `94.3–94.6%` positive
  SiLU energy, `0` twin-key pairs, `q_gain max = 3.5` (Olmicro) / `8.7` (Qwen), and exact `pinned == frozen` e2e KL.
- **Signed many-to-many routing is load-bearing:** `46.9%` (Olmicro) and `48.2%` (Qwen) of total bilinear routing work
  comes from negative repulsive entries (`B_h < 0`), while `q_sink` carries `32.7–34.9%` of routed query energy
  (`6.6–8.6%` of absolute work).
- **By-eye top routing edges:**
  - *Olmicro-810M:* early L4 forms crisp orthographic self/token matchers (`L4 h8 q76 → k105` `B = +0.973` initial
    `L/l`, `q77 → k41` `B = +0.777` `the/The`, `q29 → k52` `B = +0.910` `F/f`, `q115 → k85` `B = +0.949` `B/b`,
    `q122 → k0` `B = +0.973` `D/d`, `q84 → k29` `B = +0.945` `P/p`); mid L9 adds semantic/domain matchers (`L9 h2
    q0 → k25` `B = +0.477` sports/military/science topics alongside `R/S/C/P` subword edges); late L14 routes syntax
    and formatting (`L14 h9 q100 → k105` `B = +0.680` copulas `is/was/are`, `L14 h12 q5 → k73` `B = +0.268`
    space-before-number, `L14 h9 q44 → k40` `B = +0.711` numeric magnitude tokens).
  - *Qwen3.5-2B:* L3/L7/L11 recover clean initial-letter and subword matchers (`L3 h7 q211 → k188` `S/s`, `q25 → k94`
    `D/d`, `q132 → k60` `C/c`, `q103 → k67` `P/p`, `q172 → k240` `B/b`, `L7 h7 q86 → k66` `A/a`, `L11 h3 q110 → k38`
    `S/s`) plus formatting (`L11 h1 q253 → k181` paragraph breaks `⏎⏎`), while `q_sink` cleanly isolates document-level
    boilerplate and whitespace targets (`L7 h7/h6/h4 k78` multiline whitespace).

### 1.4 Blind legibility: gated-output bTGA vs. unretrofitted Stage 1 QK-ICA

To test random-unit legibility rather than cherry-picked top edges, we generated `132` leak-free blinded unit cards
(`60` on `Olmicro-810M-base`: `10` bTGA + `10` QK-ICA per layer across L4/L9/L14, balanced KEY and QUERY; `72` on
`Qwen3.5-2B`: `6` bTGA + `6` QK-ICA per layer across L3/L7/L11/L15/L19/L23, balanced KEY and QUERY) on `128` unseen
DCLM documents (`line >= 15000`; `analysis/blind_btga_vs_ica/`). Cards strip all condition labels, raw activation
magnitudes, firing rates, and position-0 events, showing only a random 6-char ID, layer, side, S/R-lens reads, top-6
peak contexts, 3 distribution-matched 95th-percentile contexts, and top-4 non-position-0 attention events. Rated blind
on a 1–5 legibility rubric by two Gemini raters (`gemini-4-neon`, `gemini-4-flash`; Spearman $\rho = 0.859$ on Olmicro,
$0.896$ on Qwen):

| scope | n (bTGA + ICA) | bTGA mean (clean, both ≥4) | QK-ICA mean (clean, both ≥4) | AUC (bTGA > ICA) `[95% CI]` | Neon / Flash AUC |
|---|---:|---:|---:|---:|---:|
| **Olmicro-810M** | 30 + 30 | **2.58 (20.0%)** | 2.33 (20.0%) | **0.576** `[.421, .724]` | 0.549 / 0.593 |
| └ KEY | 15 + 15 | 2.30 (13.3%) | **2.43 (20.0%)** | 0.469 `[.271, .700]` | 0.416 / 0.544 |
| └ QUERY | 15 + 15 | **2.87 (26.7%)** | 2.23 (20.0%) | **0.676** `[.467, .856]` | 0.676 / 0.638 |
| **Qwen3.5-2B** *(NoPE)* | 36 + 36 | 2.33 (11.1%) | **2.74 (25.0%)** | **0.394** `[.269, .520]` | 0.383 / 0.439 |
| └ KEY | 18 + 18 | 2.75 (16.7%) | **2.97 (27.8%)** | 0.437 `[.255, .623]` | 0.415 / 0.480 |
| └ QUERY | 18 + 18 | 1.92 (5.6%) | **2.50 (22.2%)** | **0.340** `[.177, .534]` | 0.327 / 0.404 |

Per-layer pooled means (`bTGA / QK-ICA`, `AUC bTGA > ICA`):

- **Olmicro-810M:** L4 `2.35 / 3.20` (`0.330`), **L9 `3.05 / 2.05` (`0.770` `[.520, .955]`, clean `30%` vs. `0%`)**,
  **L14 `2.35 / 1.75` (`0.780` `[.545, .965]`)**.
- **Qwen3.5-2B (NoPE):** L3 `2.92 / 4.17` (`0.222`), L7 `2.58 / 2.00` (`0.653`), L11 `1.50 / 2.17` (`0.319`), L15
  `2.17 / 3.08` (`0.236`), L19 `2.42 / 2.33` (`0.500`), L23 `2.42 / 2.67` (`0.458`).

**Mechanism behind the Olmicro vs. Qwen split:** On native-NoPE `Olmicro-810M`, both sides stay anchored to their Stage
1 ICA basis (`cos_init` median `0.436` KEY, `0.444` QUERY; blind scores correlate with `cos_init` at $\rho = +0.50$ KEY,
$+0.46$ QUERY), and gated-output bTGA lifts mid/late-layer and query legibility above raw QK-ICA. On partial-RoPE
`Qwen3.5-2B` stripped to NoPE, keys stay moderately anchored (`cos_init = 0.414`, nearly tying raw QK-ICA at `2.75` vs.
`2.97`) while queries drift far off-basis (`cos_init = 0.250`) to absorb the missing 64 rotary dims under `G = 4` GQA,
collapsing query legibility (`1.92`, `1/18` clean). Within Qwen3.5-2B's own raw QK-ICA, rotary-dim energy correlates
strongly *negatively* with blind legibility ($\rho = -0.68$ KEY, $-0.39$ QUERY): the clean features live in the 192 free
dims.

### 1.5 Preserving RoPE on partial-RoPE models (`btga_rope_split` vs. `qk_ica_split`)

To test whether preserving Qwen3.5-2B's 64 rotary dims eliminates §1.4's drop, we fit block-split Stage 1 Q/K ICA
(`0..63` rotary vs. `64..255` free) and compared two RoPE-preserving bTGA designs (`analysis/btga_rope/`,
[data/summary/btga_rope_qwen3.5-2b.json](../data/summary/btga_rope_qwen3.5-2b.json), `2k × B = 16`, `lr = 0.03`,
gated-output relative MSE):

- **Design 1 (`btga_rope_full`, `1.12×` QK params):** full-256 Q/K ICA + per-KV-head Hyperball $C_g \in
  \mathbb{R}^{256 \times 256}$ and `k_sink` mapping back to native coordinates before `apply_rope`.
- **Design 2 (`btga_rope_split`, `1.06×` QK params):** small Hyperball $B_{h,\text{rot}}, C_{g,\text{rot}} \in
  \mathbb{R}^{64 \times 64}$ + `k_sink_rot` on dims `0..63`, and **standard canonical bTGA** ($B_{h,\text{free}} \in
  \mathbb{R}^{192 \times 192}$, no $C_g$, static content routing) on dims `64..255`.

| variant | QK params | init → final rel MSE | layer KL | e2e KL (Δloss) | `q / k` kurt | lobe-cut Q / K | `q_gain` max | `cos_init` Q/K (`rot` \| `free`) |
|---|---:|---:|---:|---:|---|---|---:|---|
| NoPE `btga_s2000` | 1.10× | .4520 → .0383 | .1662 | .0148 (+.0097) | 4.48 / 5.02 | .215 / .229 | 8.7 | `0.250 / 0.414` |
| Design 1 (`btga_rope_full`) | 1.12× | .4096 → .0300 | .1044 | .0119 (+.0074) | 4.14 / 4.62 | .150 / .175 | **2.5** | `0.279 / 0.349` (`0.280/0.347` \| `0.279/0.349`) |
| **Design 2 (`btga_rope_split`)** | **1.06×** | **.3564 → .0288** | **.1020** | **.0111 (+.0059)** | 4.14 / 4.58 | **.148** / .208 | 2.6 | **`0.326 / 0.458`** (`0.182/0.219` \| **`0.355/0.490`**) |

Design 2 cuts e2e Δloss by **−39%** vs. NoPE (`+0.0097 → +0.0059`), drops `q_gain max` 3.3× (`8.7 → 2.6`), and keeps
the 192 free-block neurons anchored to Stage 1 ICA (`cos_init = 0.355` Q / `0.490` K).

A 4-way leak-free blind legibility test on `Qwen3.5-2B` (`144` cards = `36` per condition, same `128` unseen DCLM docs,
`gemini-4-neon` + `gemini-4-flash`, Spearman $\rho = 0.887$) confirms L3 and free-block legibility are completely
rescued:

| condition | ALL mean (clean, both ≥4) | KEY mean (clean) | QUERY mean (clean) | `free` (`64..255`, n=25) mean (clean) | `rot` (`0..63`, n=11) mean (clean) |
|---|---:|---:|---:|---:|---:|
| **`btga_rope_split` (Design 2)** | **2.85 (30.6%)** | **3.11 (38.9%)** | **2.58 (22.2%)** | **3.26 (44.0%)** | 1.91 (0.0%) |
| `btga_rope_full` (Design 1) | 2.53 (22.2%) | 2.67 (33.3%) | 2.39 (11.1%) | — | — |
| **`qk_ica_split`** *(raw Stage 1)* | **2.92 (36.1%)** | **3.19 (44.4%)** | 2.64 (27.8%) | 3.14 (**48.0%**) | 2.41 (9.1%) |
| `qk_ica_full` *(raw Stage 1)* | 2.90 (38.9%) | 2.92 (38.9%) | **2.89 (38.9%)** | — | — |

- **Design 2 beats Design 1** (`AUC = 0.579 [.451, .704]`) and rescues L3 from NoPE's `2.92` to **`4.00`** (`67%`
  clean).
- **On the 192 free content dims**, `btga_rope_split` matches/edges out `qk_ica_split` (`3.26` vs. `3.14`,
  `AUC = 0.503 [.339, .659]`, `KEY 3.46` vs. `3.38`, `QUERY 3.04` vs. `2.88`); the entire `-0.07` overall gap comes
  from the 64 rotary dims (`1.91` vs. `2.41`, `0%` clean), which are flat, near-Gaussian positional machinery
  (`kurt 0.40–1.42`, split-half `|cos| 0.58–0.80`).
- **Operational split:** Unretrofitted `qk_ica_split` yields exact `0.0000` KL and a sparser, lower-rank static
  content matrix $B^{\text{init}}_{h,\text{free}}$ (`row PR 34.8`, `sv_PR 20.7` vs. distilled `44.8`, `112.4`), making
  it the default for read-only cataloging; bTGA (`btga` / `btga_rope_split`) is the tool when you need one-sided,
  50%-sparse gated QK neurons (eliminating double-negative `(--)` attribution edges and halving activation PR) or
  NoPE mid/late-layer query legibility.

### 1.6 Limits (bTGA)

- Evaluated on two hybrid models (`Olmicro-810M-base`, `Qwen3.5-2B`; no dense full-RoPE model yet), one seed per run,
  and `2k` steps on Qwen3.5-2B vs. `4k` on Olmicro-810M.
- Blind evaluations used two raters from one model family (`gemini-4-neon`, `gemini-4-flash`; no cross-lineage raters),
  and raw QK-ICA was rated on its positive-skew pole only (whereas bTGA is strictly one-sided).

---

## 2. bGDN retrofit on pretrained Gated DeltaNet (`Olmicro-810M-base`)

### 2.1 Architecture, step-0 equivalence, and uptraining protocol

We tested the Gated DeltaNet analog of bTGA retrofitting (`analysis/bgdn_retrofit/`, `pretrain-experiment` condition
`C`): inserting identity-initialized per-head Hyperball routing matrices $B_h \in \mathbb{R}^{128 \times 128}$
($\|B_h\|_F = \sqrt{128}$, `3.15M` new parameters across `12` GDN layers × `16` heads) into all 12 ordinary GDN layers
(`L0–3, L5–8, L10–13`) of `allenai/olmicro-810m-base`:

$$
q_h = \operatorname{l2norm}(\operatorname{silu}(\operatorname{conv1d}_q(W_{q,h} x))), \quad
k_h = \operatorname{l2norm}(\operatorname{silu}(\operatorname{conv1d}_k(W_{k,h} x))), \quad
\tilde{q}_h = q_h B_h.
$$

Because ordinary GDN already applies `conv1d → SiLU → L2norm` to both Q and K, `BilinearGDNWrapper` at $B_h = I$
matches unmodified `Olmicro-810M-base` at step 0 with zero teacher-distillation error (`32`-doc CE `2.87906` vs.
`2.87886`, `KL = 0.00030`). Uptraining therefore optimizes end-to-end next-token cross-entropy loss directly on unique
DCLM documents (`23,714` training docs, `T = 512`), comparing strictly matched arms over identical document order with
`sprout.optim.NorMuonH` (Hyperball on `q_proj`, `k_proj`, `B_h`) + `NAdam` (`q_conv_w`, `k_conv_w`) and `WSDSchedule`
cooldown to 0, evaluated on `128` held-out DCLM docs and `128` OOD Code docs (`act-code.jsonl`). All `V`, `v_conv_w`,
decay/step-size, output-gate, MLP, attention, and embedding weights stay strictly frozen. Complete measurements live in
[data/summary/bgdn_olmicro-810m-base.json](../data/summary/bgdn_olmicro-810m-base.json).

### 2.2 Learning-rate screen (`150` steps × `B = 16` = `1.23M` tokens)

Because pretrained GDN weights already sit in a converged minimum, local-distillation `NorMuonH` LRs (`≥ 1e-3` on
`W_q/W_k`, `≥ 3e-3` on `B_h`) over-perturb the model (`bgdn_b_only` at `lr = 3e-2` degrades `+0.080` DCLM / `+0.146`
Code as `cos(B, I)` drops to `0.664`). Lowering LR recovers a clean U-curve peaking around `lr = 1e-4` (`B = 16`) for
`W_q/W_k` (`gdn_qk -0.00254` DCLM / `-0.00038` Code; `bgdn_qk -0.00287` / `-0.00019`) and `lr = 5e-4..1e-3` for `B_h`
alone (`bgdn_b_only` at `1e-3`: `-0.00293` DCLM / `-0.00008` Code, `KL = 0.00357`; at `5e-4`: `-0.00223` / `-0.00066`).

### 2.3 Matched `500`-step uptraining (`B = 32`, `8.19M` unique DCLM tokens)

| arm | trainable | opt / lr (`B_h` lr) | val DCLM (`Δ`) | val Code OOD (`Δ`) | KL vs. base | `cos(B, I)` / `off_E` | `Q / K` kurt (rot) | `Q / K` pos | `uSurv` |
|---|---:|---|---:|---:|---:|---|---|---|---:|
| `base` | 0 | — | `2.89113` | `1.55956` | `0.00000` | — | `0.88 / 0.71` (`0.09 / 0.00`) | `.489 / .482` | — |
| `gdn_qk_s500` | `50.5M` | `NorMuonH 2e-4` | **`2.88568` (`-0.00545`)** | `1.55921` (`-0.00035`) | `0.00848` | — | `0.88 / 0.70` | `.489 / .482` | — |
| **`bgdn_b_only_s500`** | **`3.15M`** | **`NorMuonH 1e-3`** | `2.88576` (`-0.00537`) | **`1.55904` (`-0.00052`)** | **`0.00804`** | `0.9975 / 0.49%` | `0.88 / 0.71` | `.489 / .482` | `1.001` |
| `bgdn_qk_s500` | `53.7M` | `NorMuonH 2e-4` (`1e-3`) | `2.88579` (`-0.00534`) | `1.56063` (`+0.00107`) | `0.01302` | `0.9977 / 0.46%` | `0.88 / 0.70` | `.489 / .482` | `1.001` |
| `bgdn_qk_push_s500` | `53.7M` | `NorMuonH 1e-3` (`3e-3`) | `2.89637` (`+0.00524`) | `1.57928` (`+0.01972`) | `0.02872` | `0.9811 / 3.72%` | `0.84 / 0.65` | `.489 / .482` | `0.999` |
| `bgdn_b_only_nadam_s500` | `3.15M` | `NAdam 1e-3` | `2.89042` (`-0.00071`) | `1.56831` (`+0.00875`) | `0.01891` | `0.9810 / 3.73%` | `0.88 / 0.71` | `.489 / .482` | `1.071` |

### 2.4 Surgical `B_h` decomposition & escape audit

Zero-retrain inference ablations separate diagonal gain rescaling (`diag_only`), pure off-diagonal cross-channel
routing (`offdiag_only`: `diag(B_h) = 1`), and non-negative routing (`pos_only`: `B_h.clamp_min(0)`):

| arm | full DCLM | `diag_only` DCLM | `offdiag_only` (`I + off`) | `pos_only` (`B ≥ 0`) | full / `diag` / `off` Code | `diag_work` / `neg_B_work` |
|---|---:|---:|---:|---:|---|---|
| **`bgdn_b_only_s500`** | **`2.88576`** | `2.89106` | **`2.88589`** | `2.88799` | **`1.55904`** / `1.55967` / **`1.55904`** | `53.5%` / `23.2%` |
| `bgdn_qk_s500` | `2.88579` | `2.88642` | `2.88582` | `2.88613` | `1.56063` / `1.55917` / `1.56068` | `54.7%` / `22.6%` |
| `bgdn_qk_push_s500` | `2.89637` | `2.89257` | `2.89648` | `2.89639` | `1.57928` / `1.57077` / `1.57945` | `32.8%` / `33.6%` |
| `bgdn_b_only_nadam_s500` | `2.89042` | `2.89111` | `2.89039` | `2.88883` | `1.56831` / `1.55975` / `1.56830` | `34.2%` / `32.9%` |

Key mechanistic findings:

1. **Basin lock-in:** Pretrained ordinary GDN stays tightly locked in its 1-to-1 channel basin (`cos(B, I) = 0.9975`,
   `0.49%` off-diagonal energy growing gently with depth from `0.35%` at L0 to `0.57%` at L13), nowhere near
   from-scratch bGDN reorganization (`cos(B, I) ≈ 0.14–0.28`). Pushing `B_h` further off `I` (`bgdn_qk_push` or
   unconstrained `NAdam 1e-3`, where per-entry RMS scaling takes ~3× larger off-diagonal steps than `NorMuonH`'s
   spectral scaling) hurts both DCLM and OOD Code (`diag_only` beats `full` on both) and softens Q/K kurtosis
   (`0.88/0.71 → 0.84/0.65`).
2. **Efficient frozen-QK off-diagonal adapter:** Training only `3.15M` `B_h` parameters on frozen `W_q`/`W_k`/`conv1d`
   (`bgdn_b_only_s500`) captures **97%** of `16×` larger `50.5M`-param `gdn_qk_s500`'s DCLM gain (`-0.00537` vs.
   `-0.00545`), beats it on OOD Code (`-0.00052` vs. `-0.00035`), and stays closer to base (`KL = 0.00804` vs.
   `0.00848`). Diagonal rescaling alone is inert (`-0.00007` DCLM, `+0.00011` Code); `offdiag_only` carries **98% of
   the DCLM gain and 100% of the Code gain** (`46.5%` of L1 adjacent-token bilinear work), and zeroing negative
   repulsive entries (`pos_only`) loses **42%** of the DCLM gain (`-0.00537 → -0.00314`).
3. **Joint `bgdn_qk` adds nothing over `gdn_qk`, and there is zero query-linearization escape:** When `W_q`/`W_k` are
   also unfrozen, `bgdn_qk_s500` ties `gdn_qk_s500` on DCLM while degrading OOD Code (`+0.00107`, reverted to `-0.00039`
   when zeroing `offdiag(B_h)`). Across all clean arms, `Q_pos_rate = 0.489`, `K_pos_rate = 0.482`, `mean_u_surv =
   0.999–1.001`, and `lobeCut dQ` (`+0.243..+0.260` vs. base `+0.251`) show zero linearization or negative-lobe escape.

### 2.5 By-eye off-diagonal routing edges

The same high-work off-diagonal edges emerge independently across `bgdn_b_only_s500`, `bgdn_qk_s500`, and
`bgdn_b_only_nadam_s500` ([cards_olmicro-810m-base_bgdn_b_only_s500.md](../data/summary/cards_olmicro-810m-base_bgdn_b_only_s500.md)):

- **Sentence-end punctuation routing (`L0 h1`):** `q102` (`.⏎⏎`, `. `) attracts list/paragraph breaks
  (`q102 → k23`, `B = +0.026`, work `0.0037`) while simultaneously repelling mid-clause content nouns (`q102 → k16`,
  `B = -0.026`, work `0.0043`).
- **Sparse clause boundaries → paragraph openers (`L8 h11 q110 → k15`):** `B = +0.022`, `Q rate = 0.04`,
  `Q kurt = 28.2`, linking `!!⏎⏎`, `?⏎`, `.⏎⏎` queries to new-paragraph openers.
- **Attribution verbs → proper surnames (`L13 h9 q120 → k86`):** `B = +0.023`, work `0.0047`, linking `says`/`said`/
  `by`/`consultant` queries to surname/entity keys.
- **Discourse connectives repelling proper nouns (`L13 h1 q50 → k127`):** `B = -0.022`, top repulsive work `0.0089`,
  linking `where`/`if`/`Unfortunately`/`why` queries against proper-name keys.

Because `Olmicro-810M-base`'s native GDN channels are relatively dense (`Q/K kurt = 0.88 / 0.71`, `Q/K PR = 7.9 / 12.7`
vs. `0.09 / 0.00` under random orthogonal rotation), many top-L1-work off-diagonal edges still involve high-rate
structural channels.

### 2.6 Limits (bGDN)

- One model (`allenai/olmicro-810m-base`), one seed per arm, and `8.19M` unique DCLM tokens (`bgdn_b_only` was still
  descending gently at step 500).
- No reverse-retrofit test (from-scratch bGDN → ordinary GDN) yet.

---

## 3. bKDA retrofit on pretrained Gated DeltaNet (`Olmicro-810M-base`)

### 3.1 Architecture, uniform-alpha step-0 equivalence, and controls

We extended the §2 bGDN retrofit to **Bilinear Kimi Delta Attention (bKDA)** (`analysis/bkda_retrofit/`, built on
`sprout-lm 1.1`'s `kda_decay` and `kda_recurrence`): keeping all Q/K/V projections, convolutions, $\beta$, output gate,
`o_proj`, MLP, softmax attention, and embedding weights strictly frozen, we upgrade scalar per-head decay
$g_{\text{GDN}}(t, h) = -\exp(A_{\log, h})\,\operatorname{softplus}(W_{a, h} x_t + b_{dt, h})$ to per-key-channel
vector decay $g_{\text{KDA}}(t, h, d) = -\exp(A_{\log, h})\,\operatorname{softplus}(W_{f, h, d} x_t + b_{dt, h, d})$
alongside per-head Hyperball routing $B_h \in \mathbb{R}^{128 \times 128}$ ($\|B_h\|_F = \sqrt{128}$):

- **Exact uniform step-0 init:** `f_proj.weight` (`[2048, 1024]`, `25.17M` params across 12 layers) uniformly tiles
  each head's `orig.a_proj.weight` across all 128 key channels; `dt_bias` (`[2048]`, `24.6K` params) tiles
  `orig.dt_bias`; `A_log` (`[16]`) is copied; and `B_h = I` (`3.15M` params). At step 0, `BilinearKDAWrapper` matches
  unmodified `Olmicro-810M-base` to `KL = 0.000271` (`0.000267` vs. wrapped scalar GDN under CUDA FLA). Because
  pretrained key channels are already distinct, gradients break within-head symmetry immediately at step 0.
- **Optimizer & LR screen:** Hyperball `NorMuonH` on 3D `B_h` (`b_lr = 1e-3`), free-norm `NorMuon` (`hyperball=False`,
  matching `sprout`'s `FREE_CONTROL_GROUP`) on `f_proj` / `a_proj`, and FP32 `NAdam` on `dt_bias` / `A_log`. A 7-point
  `40`-step × `B = 16` screen on `kda_alpha_only` mapped a clean U-curve peaking around `f_lr = 5e-3..1e-2` (because
  `orig.a_proj` rows have norm `2.3–4.6`, `f_lr ≤ 3e-3` barely moves `f_proj`, while `f_lr ≥ 3e-2` degrades OOD Code).

### 3.2 Matched `500`-step uptraining (`B = 32`, `8.19M` unique DCLM tokens)

All five arms ran on the exact same `seed = 0` `8.19M`-token DCLM stream (`b_lr = 1e-3`, `f_lr = 5e-3`, `bias_lr = 3e-3`,
`scalar_a_lr = 3e-3`; complete trajectories and audits in
[data/summary/bkda_olmicro-810m-base.json](../data/summary/bkda_olmicro-810m-base.json)):

| arm | trainable | val DCLM (`Δ`) | val Code OOD (`Δ`) | KL vs. base | `cos(B, I)` | `fDiff` / `fSprd` | `dtStd` | `hl` `[p10, p50, p90]` (`p90/p10`) | `dynVar` |
|---|---:|---:|---:|---:|---:|---|---:|---|---:|
| `base` | `0` | `2.89125` | `1.55961` | `0.00000` | `1.0000` | `0` / `0` | `0` | `[15.5, 15.5, 15.5]` (`1.00×`) | `0.0%` |
| `bgdn_b_only_s500` | `3.15M` | `2.88591` (`-0.00534`) | **`1.55908` (`-0.00053`)** | `0.00797` | `0.9975` | `0` / `0` | `0` | `[15.7, 15.7, 15.7]` (`1.00×`) | `0.0%` |
| `bgdn_b_a_s500` *(scalar decay)* | `3.34M` | `2.88559` (`-0.00566`) | `1.55945` (`-0.00015`) | `0.00825` | `0.9975` | `.0133` / `0` | `0` | `[17.9, 17.9, 17.9]` (`1.00×`) | `0.0%` |
| `bkda_b_static_s500` *(static `dt_bias`)* | `3.17M` | `2.88563` (`-0.00561`) | `1.55931` (`-0.00029`) | `0.00827` | `0.9975` | `0` / `0` | `.0665` | `[15.3, 16.5, 18.0]` (`1.14×`) | `58.5%` |
| `kda_alpha_only_s500` *(vector $\alpha$ only)* | `25.19M` | `2.88733` (`-0.00392`) | `1.55945` (`-0.00016`) | **`0.00398`** | `1.0000` | `.0949` / `.0938` | `.0739` | `[12.8, 15.0, 17.8]` (`1.24×`) | `77.7%` |
| **`bkda_b_alpha_s500`** *($B_h$ + vector $\alpha$)* | **`28.34M`** | **`2.88519` (`-0.00606`)** | `1.55996` (`+0.00035`) | `0.01004` | `0.9976` | `.0923` / `.0913` | `.0625` | `[14.2, 16.2, 18.7]` (`1.21×`) | `79.0%` |

### 3.3 2D zero-retrain surgical ablations (`B_h` × scalar/vector decay)

Evaluated on the same wrapped harness (`base`: `2.89122` DCLM / `1.55962` Code, `KL = 0.00000`):

| arm / surgical intervention | DCLM CE (`Δ` vs. base) | Code CE (`Δ` vs. base) | Interpretation |
|---|---:|---:|---|
| `kda_alpha_only_s500` — **`full`** | **`2.88734` (`-0.00388`)** | **`1.55950` (`-0.00012`)** | Standalone vector $\alpha$ improves both DCLM and OOD Code |
| └ `decay_head_mean` (head-mean scalar only) | `2.89091` (`-0.00031`) | `1.55952` (`-0.00010`) | Scalar retuning accounts for only **8%** of KDA's gain |
| └ **`decay_channel_delta_only`** (zero-mean $\Delta g$) | **`2.88759` (`-0.00363`)** | **`1.55950` (`-0.00012`)** | **94%** of KDA's gain is pure per-channel differentiation |
| └ `decay_static_bias_only` (frozen `a_proj`) | `2.89031` (`-0.00091`) | `1.55923` (`-0.00039`) | Static `dt_bias` gets **23%**; **77%** is dynamic `f_proj(x)` |
| `bkda_b_alpha_s500` — **`full`** | **`2.88516` (`-0.00606`)** | `1.56010` (`+0.00048`) | Joint `B_h` + vector $\alpha$ beats every bGDN and QK arm |
| └ `decay_base_scalar` (`B_h` only) | `2.88630` (`-0.00492`) | `1.55963` (`+0.00001`) | Vector $\alpha$ adds **`-0.00114`** on top of joint `B_h` |
| └ `decay_head_mean` (`B_h` + head-mean scalar) | `2.88612` (`-0.00510`) | `1.55991` (`+0.00029`) | Scalar shift is only **16%** of $\alpha$'s lift while adding `+0.00028` Code |
| └ **`decay_channel_delta_only`** (`B_h` + zero-mean $\Delta g$) | **`2.88544` (`-0.00578`)** | `1.55976` (`+0.00014`) | Zero-mean $\Delta g$ keeps **75%** of $\alpha$'s lift at half the Code drift |
| └ `decay_static_bias_only` (`B_h` + static `dt_bias`) | `2.88583` (`-0.00539`) | `1.55972` (`+0.00010`) | Static bias gets **41%** of $\alpha$'s lift; **59%** is dynamic `f_proj(x)` |
| └ `B_eye` (vector $\alpha$ only, $B_h \to I$) | `2.88883` (`-0.00239`) | `1.56014` (`+0.00052`) | Partial co-adaptation/overlap (`-0.00492 - 0.00239` vs. `-0.00606`) |
| └ `B_offdiag_only` / `B_pos_only` | **`2.88512`** / `2.88640` | `1.55992` / `1.56030` | `diag(B_h)` stays inert; off-diag carries 100%, negative carries 34% |

Key takeaways:

1. **Vector $\alpha$ is genuine dynamic per-channel memory differentiation, not scalar decay retuning:** Across both
   `kda_alpha_only` and `bkda_b_alpha`, ~`99%` of `f_proj`'s norm movement is within-head channel spread
   (`fSprd / fDiff = 98.8–98.9%`), `78–79%` of within-head log-decay variance is dynamic input-dependent modulation
   (rising from `51%` in L0 to **`90–92%` in L6/L10/L12**), and surgical ablations prove zero-mean per-channel $\Delta g$
   carries **94%** (`kda_alpha_only`) and **75%** (`bkda_b_alpha`) of the vector-$\alpha$ lift while avoiding the scalar
   head-mean's OOD Code drift.
2. **Dynamic `f_proj(x)` beats static per-channel bias and scalar retuning, while `+24.8K` static `dt_bias` is a free
   micro-upgrade:** `bkda_b_alpha_s500` delivers `2.25×` the DCLM lift over `B_h` of `bgdn_b_a_s500` and `2.67×` that of
   `bkda_b_static_s500`. Meanwhile, adding just `24.8K` static per-channel `dt_bias`/`A_log` params
   (`bkda_b_static_s500`) beats `197K`-param scalar `bgdn_b_a_s500` on both DCLM (`-0.00566` vs. `-0.00556` in audit)
   and OOD Code (`-0.00029` vs. `-0.00013`).
3. **Sub-additive co-adaptation with `B_h`, and no basin break:** Joint `B_h` (`-0.00492`) and joint vector $\alpha$
   (`-0.00239`) overlap by `~0.00125` yet combine to `-0.00606` (beating `50.5M`-param `gdn_qk_s500` `-0.00545` and
   `53.7M`-param `bgdn_qk_s500` `-0.00534`), while `B_h` stays locked at `cos(B, I) = 0.9976`.

### 3.4 By-eye channel timescale & routing cards

Inspecting relative half-life shifts in
[cards_olmicro-810m-base_bkda_b_alpha_s500.md](../data/summary/cards_olmicro-810m-base_bkda_b_alpha_s500.md) reveals
interpretable timescale specialization inside individual long-memory heads (with `L12` fanning out to `1.39×` p90/p10
and `L13 h4` spanning `4.6×` from `12.5` to `57.4` tok):

- **Opposing paragraph-boundary timescales inside the same head (`L6 h3`, head med `515.5` tok):** paragraph/blank-line
  closers forget `2.5×` faster (`k92`, `204.3` tok, `0.40×`, `dyn_std = 0.025`; `k110`, `286.7` tok, `0.56×`), while
  paragraph-opening subjects/determiners hold `1.5×` longer (`k103`, `751.3` tok, `1.46×`; `k36`, `756.7` tok, `1.47×`).
- **Persistent content/quantities vs. ephemeral local syntax:** `L2 h5 k60` (measurement units after numbers:
  `percent`, `days`, `years`, `pages`) stretches to `2766` tok (`1.47×`), and `L11 h1 k78` (domain/topic nouns:
  `climate`, `energy`, `Clomid`, `Infect`) stretches to `391.7` tok (`1.70×`), while `L11 h15 k97` (`kurt = 8.2`,
  post-`because`/`since` pronouns) drops to `98.9` tok (`0.59×`).
- **Consistent `B_h` edges:** The same high-work off-diagonal `B_h` edges from §2.5 emerge alongside vector $\alpha$
  (`L0 h1 q102 → k16`/`k23`, `L13 h1 q50 → k127`, `L13 h9 q120 → k86`), plus cross-timescale routing in `L6 h3`
  (`q123`/`q97` at `338–409` tok → `k108` at `685.8` tok).

### 3.5 Limits (bKDA)

- One model (`allenai/olmicro-810m-base`), one seed per arm, and `8.19M` unique DCLM tokens.
- Zero-mean-constrained `Δf_proj` (projecting out the per-head mean shift that causes OOD Code drift) and `NAdam` on
  `f_proj` remain untested follow-ups.

---

## Tracked summary artifacts

- **Canonical bTGA (gated-output relative MSE):**
  - `data/summary/distill_olmicro-810m-base_btga_s4000.md`, `data/summary/btga_olmicro-810m-base.md`,
    `data/summary/cards_olmicro-810m-base_btga_s4000.md`
  - `data/summary/distill_qwen3.5-2b_btga_s2000.md`, `data/summary/btga_qwen3.5-2b.md`,
    `data/summary/cards_qwen3.5-2b_btga_s2000.md`
  - `data/summary/gated_distill_olmicro-810m-base.{md,json}`, `data/summary/gated_audit_olmicro-810m-base.md`
  - `data/summary/ica_{olmicro-810m-base,qwen3.5-2b}{,_q}.md`
- **Partial-RoPE bTGA & blind legibility:**
  - `data/summary/btga_rope_qwen3.5-2b.json`
  - `analysis/blind_btga_vs_ica/cards/blind_results_summary.json`
  - `analysis/btga_rope/cards/blind_rope_summary.json`
- **bGDN retrofit (`Olmicro-810M-base`):**
  - `data/summary/bgdn_olmicro-810m-base.json`
  - `data/summary/cards_olmicro-810m-base_bgdn_b_only_s500.md`
- **bKDA retrofit (`Olmicro-810M-base`):**
  - `data/summary/bkda_olmicro-810m-base.json`
  - `data/summary/cards_olmicro-810m-base_bkda_b_alpha_s500.md`
- **Additional baselines:**
  - `data/summary/h2h_goodfire_{olmicro-810m-base,qwen3.5-2b}.{md,json}`
