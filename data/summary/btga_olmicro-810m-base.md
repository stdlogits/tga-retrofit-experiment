# Canonical bTGA (condition DB) Audit: allenai/olmicro-810m-base

## 1. Fidelity and Gate Audit

| run | layer KL | e2e KL (Δloss) | `q` μ/σ med (p90) | `q` rate / posE / kurt / PR | `k` rate / posE / kurt / PR | lobe-cut KL (Q / K / both) | twins | `q_gain` max |
|---|---:|---:|---:|---|---|---|---:|---:|
| `btga_s4000` | 0.1405 | 0.0051 (+0.0036) | +0.02 (0.10) | 0.49 / 94.6% / 3.97 / 17.9 | 0.48 / 94.4% / 4.61 / 16.8 | 0.209 / 0.223 / 0.293 | 0/24 | 3.5 |

## 2. Bilinear Routing (`B_h`) Geometry & Work Share

| run | `diag_E` | `neg_E` (frac) | row / col PR | `sv_PR` | `mean_u_surv` | `1^T B` surv | `dB` | `sink_E` | neg-B work | sink work | work PR |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `btga_s4000` | 0.8% | 44.4% (50%) | 29.3 / 29.9 | 85.9 | 0.523 | 0.518 | 1.10 | 32.7% | 46.9% | 8.6% | 30.1 |

## 3. Per-layer Breakdown

### `btga_s4000`

| layer | KL | q μ/σ med | q rate / posE / kurt / PR | k rate / posE / kurt / PR | cut Q/K/both | row/col PR | sink_E |
|---|---:|---:|---|---|---|---|---:|
| L4 | 0.1385 | +0.03 | 0.50/95%/4.00/17.8 | 0.49/95%/4.89/16.3 | 0.202/0.203/0.277 | 28.6/29.1 | 30.3% |
| L9 | 0.1432 | +0.03 | 0.50/95%/3.88/18.3 | 0.48/94%/4.45/17.3 | 0.221/0.243/0.329 | 29.7/30.3 | 28.7% |
| L14 | 0.1397 | +0.01 | 0.49/95%/4.03/17.6 | 0.48/94%/4.48/16.9 | 0.203/0.223/0.274 | 29.7/30.3 | 39.1% |

