# tga-retrofit-experiment

Retrofitting bilinear QK routing into pretrained hybrid transformers across both attention families:

1. **bTGA retrofit (canonical condition `DB`, gated-output relative MSE)** — replacing pretrained softmax attention
   layers with pinned pre-norm SiLU on both queries and keys, a per-head Hyperball routing matrix $B_h$, and a static
   query bias $q_{\text{sink}}$, initialized from separate Q-ICA and K-ICA bases and distilled locally on
   **frozen-gate gated-output relative MSE** via fused SDPA.
2. **bGDN retrofit (condition `C`, LM uptraining)** — inserting identity-initialized per-head Hyperball routing
   matrices $B_h$ into pretrained ordinary Gated DeltaNet (GDN) layers (`allenai/olmicro-810m-base`) with exact step-0
   equivalence (`KL = 0.00030`) and uptraining end-to-end on next-token cross-entropy.
3. **bKDA retrofit (`analysis/bkda_retrofit/`, LM uptraining)** — upgrading pretrained GDN's scalar per-head decay to
   per-key-channel vector decay (`f_proj`, `dt_bias`, `A_log` uniformly tiled from GDN's scalar decay at step 0,
   `KL = 0.00027` vs. unmodified Olmicro) alongside per-head Hyperball $B_h = I$, with 2D surgical ablations separating
   $B_h$, scalar decay retuning, static channel bias, and dynamic per-channel differentiation.

Built on [`stdlogits/core`](https://github.com/stdlogits/core) (`sprout-lm`, `rslens`, `relp-lm`) and
[`neuron-lens`](https://github.com/stdlogits/neuron-lens). Full experimental details, ablations, blind legibility
evaluations, and by-eye routing edge reads live in [docs/findings.md](docs/findings.md).

---

## Headline results

### 1. bTGA retrofit with gated-output relative MSE

Distilling locally against the frozen teacher's **gated attention block output**
$\|o_{\text{proj}}(G_T \odot (A_S V)) - o_{\text{proj}}(G_T \odot (A_T V))\|_F^2 / \|y_T\|_F^2$
(keeping $V$, output gate $G_T$, and $o_{\text{proj}}$ strictly frozen) stops spending capacity on low-value or
gated-out attention weights, reallocating it to high-impact residual routing. Compared against earlier attention-KL
distillation on `Olmicro-810M-base`, gated-output MSE cuts end-to-end $\Delta\text{loss}$ by **36%**
(`+0.0056 → +0.0036`), lifts Q/K excess kurtosis by `+31% / +20%` (`3.97 / 4.61`), eliminates twin-key duplication
(`0/24`), and achieves exact `freeze()` parity to 4 decimal places (`64` held-out DCLM docs e2e, `32` per-layer):

| model | variant | QK params | steps (tokens) | init e2e KL (Δloss) | frozen e2e KL (Δloss) | rel MSE | gap closed | q / k rate | q / k kurt | twins | cards |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---:|---|
| **Olmicro-810M-base** *(3 NoPE attn layers)* | canonical NoPE `btga_s4000` | 1.09× | 4k (32.8M) | .1202 (+.1139) | **.0051 (+.0036)** | **.0043** | **96%** | **.49 / .48** | **3.97 / 4.61** | **0/24** | [cards](data/summary/cards_olmicro-810m-base_btga_s4000.md) |
| **Qwen3.5-2B** *(6 partial-RoPE attn layers)* | canonical NoPE `btga_s2000` | 1.10× | 2k (16.4M) | .2560 (+.2345) | .0148 (+.0097) | .0383 | 94% | .49 / .48 | 4.48 / 5.02 | 0/12 | [cards](data/summary/cards_qwen3.5-2b_btga_s2000.md) |
| **Qwen3.5-2B** *(6 partial-RoPE attn layers)* | RoPE-preserving `btga_rope_split` | **1.06×** | 2k (16.4M) | — | **.0111 (+.0059)** | **.0288** | — | **.49 / .48** | **4.14 / 4.58** | **0/12** | [summary](data/summary/btga_rope_qwen3.5-2b.json) |

Key takeaways from the gated-output bTGA study ([docs/findings.md §1](docs/findings.md#1-canonical-btga-retrofit-gated-output-relative-mse)):

- **Native-NoPE blind legibility win:** On `Olmicro-810M-base` (`60` blinded cards on unseen DCLM docs, two raters,
  Spearman $\rho = 0.859$), gated-output bTGA edges out unretrofitted Stage 1 QK-ICA overall (`2.58` vs. `2.33`,
  `AUC = 0.576`) and wins cleanly on **QUERY units** (`2.87` vs. `2.23`, `AUC = 0.676`) and mid/late layers
  **L9 (`AUC = 0.770`)** and **L14 (`AUC = 0.780`)**.
- **Partial-RoPE rescue (`btga_rope_split`):** Stripping `Qwen3.5-2B`'s 64/256 rotary dims to NoPE forces `W_q` off
  its Stage 1 ICA basis (`cos_init = 0.250`) and hurts query legibility (`AUC = 0.394`). Preserving RoPE on dims
  `0..63` while applying canonical bTGA on the 192 free dims (`btga_rope_split`) cuts $\Delta\text{loss}$ by **39%**
  (`+0.0097 → +0.0059`) with fewer parameters (`1.06×`) and matches unretrofitted `qk_ica_split` on free-block blind
  legibility (`3.26` vs. `3.14`, `AUC = 0.503`).
- **Practical guide (`qk_ica_split` vs. bTGA):** For zero-KL (`0.0000`) cataloging and circuit reading of unmodified
  pretrained weights, unretrofitted rotary/free block-split Stage 1 QK-ICA (`qk_ica_split`, reducing to full-head
  QK-ICA on NoPE models) is fast and yields a sparser, lower-rank static content matrix $B^{\text{init}}_{h,\text{free}}$.
  Retrofit bTGA (`btga` on native-NoPE; `btga_rope_split` on partial-RoPE) when you need a genuinely **one-sided,
  50%-sparse, gated QK architecture** for causal interventions or NoPE mid/late-layer query legibility.

### 2. bGDN retrofit on pretrained Gated DeltaNet (`Olmicro-810M-base`)

Inserting identity-initialized per-head Hyperball matrices $B_h \in \mathbb{R}^{128 \times 128}$ (`3.15M` new params)
into all 12 ordinary GDN layers (`L0–3, L5–8, L10–13`) of `allenai/olmicro-810m-base` preserves exact step-0 logits
(`KL = 0.00030`) because ordinary GDN already applies `conv1d → SiLU → L2norm` to Q and K. Uptraining matched arms on
identical `8.19M` unique DCLM tokens (`500` steps × `B = 32`, `T = 512`, `NorMuonH` + `NAdam`, WSD+`rsqrt`), evaluated
on `128` held-out DCLM docs and `128` OOD Code docs ([docs/findings.md §2](docs/findings.md#2-bgdn-retrofit-on-pretrained-gated-deltanet-olmicro-810m-base)):

| arm | trainable params | optimizer / lr (`B_h` lr) | val DCLM (`Δ`) | val Code OOD (`Δ`) | KL vs. base | `cos(B, I)` / `off_E` | `Q / K` pos | `uSurv` |
|---|---:|---|---:|---:|---:|---|---|---:|
| `base` | 0 | — | `2.89113` | `1.55956` | `0.00000` | — | `.489 / .482` | — |
| `gdn_qk_s500` | `50.5M` | `NorMuonH 2e-4` | **`2.88568` (`-0.00545`)** | `1.55921` (`-0.00035`) | `0.00848` | — | `.489 / .482` | — |
| **`bgdn_b_only_s500`** | **`3.15M`** | **`NorMuonH 1e-3`** | `2.88576` (`-0.00537`) | **`1.55904` (`-0.00052`)** | **`0.00804`** | `0.9975 / 0.49%` | `.489 / .482` | `1.001` |
| `bgdn_qk_s500` | `53.7M` | `NorMuonH 2e-4` (`1e-3`) | `2.88579` (`-0.00534`) | `1.56063` (`+0.00107`) | `0.01302` | `0.9977 / 0.46%` | `.489 / .482` | `1.001` |
| `bgdn_qk_push_s500` | `53.7M` | `NorMuonH 1e-3` (`3e-3`) | `2.89637` (`+0.00524`) | `1.57928` (`+0.01972`) | `0.02872` | `0.9811 / 3.72%` | `.489 / .482` | `0.999` |
| `bgdn_b_only_nadam_s500` | `3.15M` | `NAdam 1e-3` | `2.89042` (`-0.00071`) | `1.56831` (`+0.00875`) | `0.01891` | `0.9810 / 3.73%` | `.489 / .482` | `1.071` |

Key takeaways from the bGDN retrofit study ([data/summary/bgdn_olmicro-810m-base.json](data/summary/bgdn_olmicro-810m-base.json),
[cards](data/summary/cards_olmicro-810m-base_bgdn_b_only_s500.md)):

- **Ordinary GDN stays locked in its 1-to-1 basin:** In the clean regime `B_h` remains near identity
  (`cos(B, I) = 0.9975`, `0.49%` off-diagonal L2 energy), far from from-scratch bGDN reorganization (`cos(B, I) ≈
  0.14–0.28`). Pushing `B_h` further off `I` (`bgdn_qk_push` or unconstrained `NAdam 1e-3`, `cos(B, I) = 0.981`)
  degrades both DCLM and OOD Code.
- **Frozen-QK `B_h` is a remarkably efficient cross-channel adapter:** Training only `3.15M` `B_h` parameters on frozen
  `W_q`/`W_k`/`conv1d` (`bgdn_b_only_s500`) captures **97%** of `16×` larger `50.5M`-param `gdn_qk_s500`'s DCLM gain
  (`-0.00537` vs. `-0.00545`), beats it on OOD Code (`-0.00052` vs. `-0.00035`), and stays closer to the base model
  (`KL = 0.00804` vs. `0.00848`).
- **The gain is purely off-diagonal and signed, with zero escape:** Zero-retrain inference ablations show diagonal
  rescaling is inert (`diag_only = 2.89106`), pure off-diagonal routing (`offdiag_only`: `diag(B_h) = 1`) carries
  **98% of the DCLM gain and 100% of the Code gain** (`46.5%` of L1 adjacent-token bilinear work), and zeroing
  repulsive negative entries (`pos_only`) loses **42%** of the DCLM gain (`2.88576 → 2.88799`). Unlike unpinned bTGA,
  GDN's native `conv1d → SiLU → L2norm` shows zero query-linearization or negative-lobe escape (`uSurv = 1.001`).

### 3. bKDA retrofit on pretrained Gated DeltaNet (`Olmicro-810M-base`)

Upgrading GDN's scalar per-head decay to uniform-initialized per-key-channel vector decay (`f_proj`, `dt_bias`, `A_log`
tiled from pretrained `a_proj`/`dt_bias`, exact step-0 match `KL = 0.00027`) alongside per-head Hyperball $B_h = I$ over
the same `8.19M` unique DCLM tokens (`500` steps × `B = 32`;
[docs/findings.md §3](docs/findings.md#3-bkda-retrofit-on-pretrained-gated-deltanet-olmicro-810m-base),
[summary](data/summary/bkda_olmicro-810m-base.json), [cards](data/summary/cards_olmicro-810m-base_bkda_b_alpha_s500.md)):

| arm | trainable | val DCLM (`Δ`) | val Code OOD (`Δ`) | KL vs. base | `cos(B, I)` | `hl` `p90/p10` | `dynVar` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bgdn_b_only_s500` | `3.15M` | `2.88591` (`-0.00534`) | **`1.55908` (`-0.00053`)** | `0.00797` | `0.9975` | `1.00×` | `0.0%` |
| `bgdn_b_a_s500` *(scalar decay)* | `3.34M` | `2.88559` (`-0.00566`) | `1.55945` (`-0.00015`) | `0.00825` | `0.9975` | `1.00×` | `0.0%` |
| `bkda_b_static_s500` *(static `dt_bias`)* | `3.17M` | `2.88563` (`-0.00561`) | `1.55931` (`-0.00029`) | `0.00827` | `0.9975` | `1.14×` | `58.5%` |
| `kda_alpha_only_s500` *(vector $\alpha$ only)* | `25.19M` | `2.88733` (`-0.00392`) | `1.55945` (`-0.00016`) | **`0.00398`** | `1.0000` | `1.24×` | `77.7%` |
| **`bkda_b_alpha_s500`** *($B_h$ + vector $\alpha$)* | **`28.34M`** | **`2.88519` (`-0.00606`)** | `1.55996` (`+0.00035`) | `0.01004` | `0.9976` | `1.21×` | `79.0%` |

- **`bkda_b_alpha_s500` beats every bGDN and full-QK arm on DCLM** (`-0.00606` vs. `bgdn_b_only` `-0.00534`, `gdn_qk`
  `-0.00545`, scalar `bgdn_b_a` `-0.00566`, and static `bkda_b_static` `-0.00561`), while `kda_alpha_only_s500` alone
  reaches `-0.00392` DCLM and `-0.00016` OOD Code at half the KL (`0.00398`).
- **2D surgical ablations confirm genuine dynamic per-channel memory differentiation:** zero-mean per-channel $\Delta g$
  carries **94%** of `kda_alpha_only`'s gain (**77%** from dynamic `f_proj(x)`, only **8%** scalar retuning) and **75%**
  of `bkda_b_alpha`'s lift over `B_h` at half the OOD Code drift. Inside `L6 h3` (head med `515.5` tok), paragraph
  closers shorten to `0.40–0.56×` half-life while paragraph openers extend to `1.46–1.47×`.

---

## Methods

### Canonical bTGA (`tga_retrofit`)

Canonical bTGA replaces each attention layer's QK path with NoPE, pinned pre-norm SiLU on both sides, a per-head
Hyperball routing matrix $B_h \in \mathbb{R}^{d \times d}$ ($\|B_h\|_F = \sqrt{d}$), and a per-head static query bias
$q_{\text{sink},h} \in \mathbb{R}^{d}$:

```text
z_{q,h} = W_{q,h} x + b_{q,h}              # pinned to zero mean / unit std during distillation, folded at freeze()
u_h     = rms_normalize(silu(z_{q,h})) ⊙ g_h   (g_h >= 1e-4)
q̃_h     = u_h B_h + q_{sink,h}             # routed query passed to fused SDPA (||B_h||_F = sqrt(d))

z_{k,g} = W_{k,g} x + b_{k,g}              # pinned to zero mean / unit std during distillation, folded at freeze()
v_g     = rms_normalize(silu(z_{k,g}))     # cached key neurons (KV-cache shape unchanged)
```

- **Separate Q-ICA and K-ICA init:** Stage 1 fits live-subspace `logcosh` FastICA independently per query head and per
  KV head (with exact invertible nullspace completion when rank-deficient and skew orientation onto SiLU's pass side)
  and absorbs them into $(W_q, W_k, B_h, q_{\text{sink}})$ so initial linear logits match the teacher up to a per-head
  scalar calibrated by `q_gain`.
- **Both Q/K pinning + `q_sink`:** Key pinning prevents softmax shift escape; query pinning prevents rank-1
  left-nullspace query linearization ($c^\top B_h = 0$); and `q_sink` carries the non-gauge query mean $\mu_Q$ (such
  as document-start sink preferences, whose position-0 values are non-null) so pinned query neurons stay 50%-sparse
  without negative-lobe workarounds.
- **Frozen-gate gated-output relative MSE + `freeze()`:** Distillation minimizes
  $\|o_{\text{proj}}(G_T \odot (A_S V)) - o_{\text{proj}}(G_T \odot (A_T V))\|_F^2 / \|y_T\|_F^2$ over positions
  $t \ge 16$ using `sprout.optim`'s `NorMuonH` (Hyperball on $W_q, W_k, B_h$) + `NAdam` (`q_gain >= 1e-4`, `q_sink`,
  optional `q_bias`) under `WSDSchedule` (2% warmup, `1/sqrt(t)` decay past 75% of `--ref-steps`, 25% `1 - sqrt(u)`
  cooldown). `freeze()` folds both Q and K pinning statistics into `(q_proj, q_bias_frozen)` and
  `(k_proj, k_bias_frozen)` for zero runtime pinning overhead.

### bGDN retrofit (`analysis/bgdn_retrofit`)

`BilinearGDNWrapper` wraps each pretrained GDN layer to split depthwise causal convolutions into trainable
`q_conv_w`/`k_conv_w` and strictly frozen `v_conv_w`, apply explicit FP32 L2 normalization on Q and K outside the
delta-rule recurrence, and route queries through per-head Hyperball matrices initialized at identity:

```text
q_h = l2norm(silu(conv1d_q(W_{q,h} x)))
k_h = l2norm(silu(conv1d_k(W_{k,h} x)))
q̃_h = q_h B_h                              # B_h initialized to I on Hyperball sphere ||B_h||_F = sqrt(d)
```

Trained end-to-end on chunked next-token CE loss (`sprout.optim.NorMuonH` + `NAdam`, `WSDSchedule`), while keeping `V`,
`v_conv_w`, decay/step-size projections (`a_proj`, `b_proj`, `A_log`, `dt_bias`), output gate (`g_proj`, `o_norm`,
`o_proj`), and all non-GDN parameters strictly frozen.

---

## Quickstart

Requires Python 3.12+, PyTorch (CUDA + Triton recommended; MPS/CPU supported), `stdlogits/core` packages
(`sprout-lm>=1.1.0`, `rslens>=1.1.2`, `relp-lm>=1.0.3`), and a sibling checkout of
[`neuron-lens`](https://github.com/stdlogits/neuron-lens) with its activation corpora (`act-dclm.jsonl`,
`act-code.jsonl`):

```bash
uv pip install -e ../neuron-lens -e .
```

### 1. Canonical bTGA pipeline (gated-output relative MSE)

Run all four stages (`cache → ica → distill → interpret`) end to end:

```bash
tga-retrofit pipeline --model allenai/olmicro-810m-base --steps 4000 --ref-steps 2000
```

Or run stage by stage (reusing cached layer inputs and Q/K ICA bases):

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

Run partial-RoPE block-split ICA (`qk_ica_split`) and RoPE-preserving bTGA (`btga_rope_split`) on `Qwen/Qwen3.5-2B`:

```bash
python -m analysis.btga_rope.fit_split_ica
python -m analysis.btga_rope.train_eval --variants rope_split --steps 2000
```

Compare learned key units across two checkpoints:

```bash
tga-retrofit align runs/<model>/<run_a>/checkpoint.pt runs/<model>/<run_b>/checkpoint.pt
```

### 2. bGDN retrofit suite (`Olmicro-810M-base`)

Tokenize held-out DCLM, training DCLM, and OOD Code splits, run the matched 4-arm uptraining suite (`500` steps ×
`B = 32`), and run the mechanistic `B_h` decomposition + off-diagonal edge-card audit:

```bash
python -m analysis.bgdn_retrofit.prepare_data
python -m analysis.bgdn_retrofit.run_suite --steps 500 --batch-size 32
python -m analysis.bgdn_retrofit.audit \
  --ckpts base bgdn_b_only_s500=runs/olmicro-810m-base/bgdn/bgdn_b_only_s500/checkpoint.pt \
  --out-json runs/olmicro-810m-base/bgdn/audit.json \
  --cards-out runs/olmicro-810m-base/bgdn/cards/cards_bgdn_b_only_s500.md \
  --cards-run bgdn_b_only_s500
```

### 3. bKDA retrofit (`Olmicro-810M-base`)

Reusing the tokenized DCLM / OOD Code split from `analysis.bgdn_retrofit.prepare_data`, run the matched bKDA vs. bGDN
uptraining suite (add `--grad-ckpt` on 24 GB GPUs at `B = 32, micro_batch = 8`) and the 2D surgical ablation +
timescale-card audit:

```bash
python -m analysis.bkda_retrofit.run_suite --steps 500 --batch-size 32 --micro-batch 8 --grad-ckpt
python -m analysis.bkda_retrofit.audit \
  --ckpts base bkda_b_alpha_s500=runs/olmicro-810m-base/bkda/bkda_b_alpha_s500/checkpoint.pt \
  --out-json runs/olmicro-810m-base/bkda/audit.json \
  --cards-out runs/olmicro-810m-base/bkda/cards_bkda_b_alpha_s500.md \
  --cards-run bkda_b_alpha_s500
```

---

## Runtime & CUDA performance

- **Fused SDPA for gated-output MSE (`tga_retrofit/distill.py`):** computes teacher and student gated attention outputs
  through PyTorch's native fused causal SDPA (`enable_gqa=True`) with zero `[B, H, T, T]` logit or probability
  allocations in HBM during training.
- **VRAM-resident layer grouping:** preloads training layer caches directly into VRAM (all layers at once on H100
  80 GB, balanced VRAM-resident groups on RTX 4090 24 GB) with zero PCIe transfer during training, falling back to
  double-buffered pinned host streaming for oversized caches.
- **Shared compiled primitives (`stdlogits/core`):** Stage 1 Q/K FastICA runs via `rslens.ica.fastica_batched` (IEEE
  FP32 projections with TF32 disabled, exact FP64 polar decorrelation, active-head compaction); distillation and bGDN
  uptraining use compiled FP32-master `sprout.optim.NorMuonH` + `NAdam`, `sprout.gdn_ops.gdn_recurrence` (Flash Linear
  Attention when available), and `rslens.kl` vocab-chunked FP32 evaluation.
- **Measured RTX 4090 bTGA throughput (`B = 16, T = 512`):** `26.6 ms/step` on `Olmicro-810M-base` (`106s` for 4k
  steps) and `103.2 ms/step` on `Qwen3.5-2B` (`206s` for 2k steps).

---

## Repository layout

- `tga_retrofit/` — canonical four-stage gated-output MSE bTGA package:
  - `adapter.py`: model-general attention adapter built on `relp` and `neuron_lens` (Qwen3.5, Qwen3, OLMo 3, Olmo
    Hybrid, Olmicro, Gemma 4, GPT-NeoX/Pythia).
  - `cache.py`: single-pass BF16 memmapped teacher layer-input cache (`TeacherCache`, skipping `lm_head`) with VRAM
    preloading and double-buffered pinned host prefetching.
  - `ica.py`: Stage 1 full-head live-subspace K-ICA and Q-ICA IO/adapter delegating to `rslens.ica`.
  - `tga.py`: canonical NoPE `TGALayer`, separate Q+K ICA absorption into `(W_q, W_k, B_h, q_sink)`, init calibration,
    and zero-overhead `freeze()` export.
  - `distill.py`: VRAM-grouped local gated-output relative MSE distillation via fused SDPA, per-layer evaluation, and
    `rslens.kl` chunked end-to-end evaluation.
  - `interpret.py`: Stage 4 activation/event collection, `neuron_lens` S/R-lens weight readout for key units and
    primary driving query neurons, unit cards, and checkpoint alignment.
  - `cli.py`, `paths.py`: `tga-retrofit` CLI entry point and path layout.
- `analysis/` — companion experiment and audit suites:
  - `bgdn_retrofit/`: bGDN (`BilinearGDNWrapper`) data prep, LR screen, matched LM uptraining suite, and surgical
    `B_h` decomposition + edge-card audit (`prepare_data.py`, `screen.py`, `run_suite.py`, `train.py`, `audit.py`).
  - `bkda_retrofit/`: bKDA (`BilinearKDAWrapper`) uniform-init vector-$\alpha$ + `B_h` retrofit, LR screen, matched LM
    uptraining suite, and 2D surgical ablation + relative-timescale channel/edge cards (`bkda.py`, `screen.py`,
    `run_suite.py`, `train.py`, `audit.py`).
  - `btga/analyze.py`: bTGA gate/escape audit, `B_h` geometry diagnostics, and routing edge cards.
  - `btga_rope/`: block-split rotary/free QK-ICA (`fit_split_ica.py`), RoPE-preserving bTGA (`rope_btga.py`,
    `train_eval.py`), and 4-way blind legibility evaluation (`blind_rope.py`).
  - `blind_btga_vs_ica/`: 132-card leak-free blind legibility evaluation comparing gated-output bTGA vs. Stage 1 QK-ICA.
  - `gated_distill/`: output-gate unfreezing and `q_sink` ablations for gated-output relative MSE.
  - `goodfire_h2h/`: head-to-head circuit comparison against 2× ReLU Q/K dictionaries.
- `docs/findings.md` — current-only technical findings report for the gated-output bTGA and bGDN retrofit studies.
- `data/summary/` — tracked compact summaries, audits, and edge cards (caches, ICA tensors, and checkpoints are
  untracked).
- `tests/` — CPU unit tests for Q+K ICA absorption, Q/K pinning, `freeze()` roundtrip, gated-output MSE convergence,
  uniform-alpha bKDA retrofit equivalence and surgical ablations (`test_bkda.py`), `sprout.optim` contracts, and
  `TeacherAttention` accuracy (`pytest`).

## Credits

Standard Logits (`a9lim` and `treetowntree`). Code and docs are MIT.
