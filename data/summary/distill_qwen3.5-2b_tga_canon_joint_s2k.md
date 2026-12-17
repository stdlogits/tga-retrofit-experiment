# TGA Retrofit: Qwen/Qwen3.5-2B — `tga_canon_joint_s2k`

Architecture: NoPE + pre-norm Q+K SiLU (triply gated, condition `S`, unpinned Q, `q_gain > 0`), ICA absorbed into `W_q`/`W_k`. Basis `joint-ica`, `b = +0.0`, `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `2000` local steps × batch `16` (672.5s, 336.2 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.2089 | +0.1918 | 1.0514 | 0.002 | 0.002 |
| distilled (pinned) | 0.0107 | +0.0075 | 0.0762 | 1.044 | 1.045 |
| distilled (frozen) | 0.0108 | +0.0075 | 0.0762 | 1.044 | 1.045 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L3 | 0.9744 -> 0.1144 | 0.515 | +0.00 / 1.00 | 29.9 | 46.2 | 1.066 | 1.065 |
| L7 | 0.9429 -> 0.1299 | 0.492 | +0.00 / 0.99 | 30.1 | 46.4 | 1.059 | 1.062 |
| L11 | 0.7901 -> 0.0730 | 0.497 | +0.00 / 1.00 | 34.3 | 51.6 | 1.018 | 1.031 |
| L15 | 0.8257 -> 0.0588 | 0.501 | +0.00 / 1.00 | 31.8 | 50.3 | 0.984 | 1.022 |
| L19 | 1.5594 -> 0.0455 | 0.493 | -0.00 / 1.00 | 31.3 | 50.6 | 1.047 | 1.029 |
| L23 | 1.2160 -> 0.0356 | 0.500 | -0.00 / 1.00 | 29.3 | 45.8 | 1.089 | 1.064 |
