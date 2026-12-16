# DGA Retrofit: allenai/olmicro-810m-base — `r3_b0_s4k`

Architecture: NoPE + pre-norm key SiLU (condition `s`), ICA absorbed into `W_q`/`W_k`. Basis `ica` (`post_norm`), `b = +0.0`, pin `True`, `normuonh` (`lr=0.05`, `wsd`, rsqrt(ref=2000, flat=1500), clip=0), `4000` local steps × batch `16` (115.6s, 28.9 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0945 | +0.0889 | 0.8078 | 0.002 | 0.002 |
| distilled (pinned) | 0.0027 | +0.0029 | 0.0424 | 0.982 | 1.053 |
| distilled (frozen) | 0.0027 | +0.0027 | 0.0424 | 0.982 | 1.053 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.7501 -> 0.0466 | 0.494 | +0.01 / 1.00 | 15.9 | 24.7 | 0.964 | 1.039 |
| L9 | 1.1026 -> 0.0434 | 0.490 | +0.00 / 0.99 | 16.4 | 19.9 | 0.954 | 1.038 |
| L14 | 0.5706 -> 0.0373 | 0.485 | -0.01 / 1.00 | 17.3 | 26.3 | 1.027 | 1.081 |
