# TGA Retrofit: allenai/Olmo-Hybrid-7B — `tga_s2000`

Canonical TGA (NoPE + unpinned pre-norm Q SiLU with `q_gain > 0` + pinned pre-norm K SiLU, ICA absorbed into `W_q`/`W_k`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `2000` local steps × batch `16` (860.9s, 430.4 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0940 | +0.0864 | 1.0088 | 0.000 | 0.000 |
| distilled (pinned) | 0.0053 | +0.0034 | 0.0405 | 0.722 | 0.856 |
| distilled (frozen) | 0.0053 | +0.0035 | 0.0405 | 0.722 | 0.856 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L3 | 0.7023 -> 0.0169 | 0.467 | -0.02 / 1.00 | 15.4 | 14.3 | 0.835 | 0.875 |
| L7 | 0.8623 -> 0.0333 | 0.472 | -0.01 / 0.86 | 15.9 | 15.5 | 0.644 | 0.820 |
| L11 | 0.8477 -> 0.0443 | 0.479 | -0.01 / 0.86 | 17.5 | 11.0 | 0.657 | 0.842 |
| L15 | 1.1334 -> 0.0582 | 0.475 | -0.02 / 0.96 | 17.5 | 10.5 | 0.778 | 0.874 |
| L19 | 1.2966 -> 0.0567 | 0.473 | -0.02 / 1.00 | 16.2 | 7.7 | 0.710 | 0.888 |
| L23 | 1.3101 -> 0.0399 | 0.470 | -0.02 / 1.01 | 14.9 | 6.6 | 0.710 | 0.838 |
| L27 | 0.9534 -> 0.0361 | 0.472 | -0.02 / 1.01 | 14.9 | 7.4 | 0.671 | 0.834 |
| L31 | 0.9650 -> 0.0384 | 0.466 | -0.02 / 1.01 | 14.5 | 5.9 | 0.768 | 0.878 |
