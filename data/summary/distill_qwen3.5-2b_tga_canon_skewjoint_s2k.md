# TGA Retrofit: Qwen/Qwen3.5-2B — `tga_canon_skewjoint_s2k`

Architecture: NoPE + pre-norm Q+K SiLU (triply gated, condition `S`, unpinned Q, `q_gain > 0`), ICA absorbed into `W_q`/`W_k`. Basis `skew-joint-ica`, `b = +0.0`, `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `2000` local steps × batch `16` (668.9s, 334.5 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.1261 | +0.1272 | 0.6543 | 0.002 | 0.002 |
| distilled (pinned) | 0.0108 | +0.0073 | 0.0761 | 1.049 | 1.063 |
| distilled (frozen) | 0.0108 | +0.0074 | 0.0761 | 1.049 | 1.063 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L3 | 0.6605 -> 0.1141 | 0.517 | +0.00 / 1.00 | 30.8 | 46.9 | 1.043 | 1.058 |
| L7 | 0.6749 -> 0.1307 | 0.495 | +0.00 / 0.99 | 31.0 | 45.8 | 1.077 | 1.092 |
| L11 | 0.7013 -> 0.0729 | 0.497 | +0.00 / 1.00 | 34.6 | 51.7 | 1.005 | 1.025 |
| L15 | 0.8609 -> 0.0583 | 0.501 | +0.00 / 1.00 | 32.1 | 52.0 | 0.971 | 1.025 |
| L19 | 0.5887 -> 0.0453 | 0.496 | +0.00 / 1.00 | 32.3 | 49.8 | 1.082 | 1.086 |
| L23 | 0.4393 -> 0.0352 | 0.503 | -0.00 / 1.00 | 30.9 | 45.8 | 1.114 | 1.092 |
