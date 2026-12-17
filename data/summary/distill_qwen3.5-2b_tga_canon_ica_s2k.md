# TGA Retrofit: Qwen/Qwen3.5-2B — `tga_canon_ica_s2k`

Architecture: NoPE + pre-norm Q+K SiLU (triply gated, condition `S`, unpinned Q, `q_gain > 0`), ICA absorbed into `W_q`/`W_k`. Basis `ica`, `b = +0.0`, `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `2000` local steps × batch `16` (661.3s, 330.6 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.2477 | +0.2356 | 1.1217 | 0.002 | 0.002 |
| distilled (pinned) | 0.0107 | +0.0078 | 0.0767 | 0.970 | 1.109 |
| distilled (frozen) | 0.0107 | +0.0076 | 0.0767 | 0.970 | 1.109 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L3 | 1.0823 -> 0.1142 | 0.515 | +0.00 / 1.00 | 28.7 | 46.5 | 0.989 | 1.098 |
| L7 | 1.1103 -> 0.1304 | 0.494 | +0.01 / 0.99 | 28.9 | 44.9 | 0.991 | 1.116 |
| L11 | 1.1055 -> 0.0741 | 0.498 | +0.00 / 0.99 | 33.6 | 49.9 | 0.965 | 1.099 |
| L15 | 1.1576 -> 0.0610 | 0.499 | +0.00 / 1.00 | 30.6 | 50.4 | 0.912 | 1.081 |
| L19 | 1.1964 -> 0.0456 | 0.493 | -0.00 / 1.00 | 29.8 | 50.9 | 0.970 | 1.117 |
| L23 | 1.0782 -> 0.0351 | 0.505 | -0.00 / 1.00 | 27.8 | 45.3 | 0.992 | 1.142 |
