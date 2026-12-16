# DGA Retrofit: Qwen/Qwen3.5-2B — `ica_b+0.0_s4000_ref2k`

Architecture: NoPE + pre-norm key SiLU (condition `s`), ICA absorbed into `W_q`/`W_k`. Basis `ica`, `b = +0.0`, `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (1400.7s, 350.2 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.1888 | +0.1756 | 0.9437 | 0.002 | 0.002 |
| distilled (pinned) | 0.0077 | +0.0041 | 0.0567 | 1.020 | 1.105 |
| distilled (frozen) | 0.0077 | +0.0042 | 0.0567 | 1.020 | 1.105 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L3 | 0.8920 -> 0.0971 | 0.535 | +0.00 / 1.00 | 27.0 | 49.4 | 1.031 | 1.109 |
| L7 | 0.9037 -> 0.1144 | 0.498 | +0.01 / 0.99 | 28.4 | 46.9 | 1.017 | 1.105 |
| L11 | 0.8820 -> 0.0465 | 0.502 | +0.01 / 0.98 | 33.6 | 49.3 | 1.018 | 1.089 |
| L15 | 0.9726 -> 0.0332 | 0.512 | +0.02 / 0.98 | 30.5 | 43.4 | 0.973 | 1.070 |
| L19 | 1.1555 -> 0.0279 | 0.496 | +0.01 / 1.00 | 28.0 | 56.8 | 1.011 | 1.105 |
| L23 | 0.8564 -> 0.0209 | 0.504 | -0.00 / 1.00 | 27.3 | 56.4 | 1.073 | 1.151 |
