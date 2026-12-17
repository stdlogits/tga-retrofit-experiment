# TGA Retrofit: allenai/olmicro-810m-base — `tga_skew_b0_s4k`

Architecture: NoPE + pre-norm Q+K SiLU (triply gated, condition `S`, unpinned Q, `q_gain > 0`), ICA absorbed into `W_q`/`W_k`. Basis `skew-ica`, `b = +0.0`, `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (119.2s, 29.8 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0997 | +0.0954 | 0.7924 | 0.002 | 0.002 |
| distilled (pinned) | 0.0041 | +0.0034 | 0.0600 | 0.924 | 1.040 |
| distilled (frozen) | 0.0041 | +0.0034 | 0.0600 | 0.924 | 1.040 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.8027 -> 0.0679 | 0.503 | +0.01 / 1.00 | 17.1 | 24.8 | 0.903 | 1.018 |
| L9 | 0.9519 -> 0.0624 | 0.499 | +0.01 / 0.99 | 17.1 | 22.0 | 0.899 | 1.034 |
| L14 | 0.6226 -> 0.0497 | 0.500 | +0.00 / 1.00 | 18.2 | 24.6 | 0.970 | 1.068 |
