# DGA Retrofit: allenai/olmicro-810m-base — `r3_b+2_s4k`

Architecture: NoPE + pre-norm key SiLU (condition `s`), ICA absorbed into `W_q`/`W_k`. Basis `ica` (`post_norm`), `b = +2.0`, pin `True`, `normuonh` (`lr=0.05`, `wsd`, rsqrt(ref=2000, flat=1500), clip=0), `4000` local steps × batch `16` (115.9s, 29.0 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.1625 | +0.1572 | 1.5958 | 0.002 | 0.002 |
| distilled (pinned) | 0.0094 | +0.0084 | 0.1466 | 1.369 | 1.370 |
| distilled (frozen) | 0.0094 | +0.0083 | 0.1466 | 1.369 | 1.370 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 1.6086 -> 0.1594 | 0.010 | +0.00 / 1.00 | 91.4 | 25.9 | 1.364 | 1.365 |
| L9 | 1.8581 -> 0.1491 | 0.009 | +0.01 / 1.00 | 96.3 | 22.2 | 1.374 | 1.373 |
| L14 | 1.3208 -> 0.1314 | 0.011 | +0.01 / 1.00 | 93.7 | 25.4 | 1.370 | 1.374 |
