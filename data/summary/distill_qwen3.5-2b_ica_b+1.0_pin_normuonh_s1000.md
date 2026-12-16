# DGA Retrofit: Qwen/Qwen3.5-2B — `ica_b+1.0_pin_normuonh_s1000`

Architecture: NoPE + pre-norm key SiLU (condition `s`), ICA absorbed into `W_q`/`W_k`. Basis `ica` (`post_norm`), `b = +1.0`, pin `True`, `normuonh` (`lr=0.03`, `wsd`), `1000` local steps × batch `4` (115.4s, 115.4 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.2611 | +0.2451 | 1.3085 | 0.002 | 0.002 |
| distilled (pinned) | 0.0321 | +0.0257 | 0.1801 | 0.971 | 1.106 |
| distilled (frozen) | 0.0321 | +0.0255 | 0.1801 | 0.971 | 1.106 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L3 | 1.1261 -> 0.2063 | 0.146 | +0.00 / 1.00 | 31.6 | 43.7 | 0.994 | 1.096 |
| L7 | 1.4512 -> 0.2394 | 0.150 | -0.01 / 1.01 | 25.6 | 35.0 | 1.020 | 1.128 |
| L11 | 1.4502 -> 0.1942 | 0.153 | -0.01 / 1.01 | 32.8 | 37.3 | 0.916 | 1.073 |
| L15 | 1.4753 -> 0.1736 | 0.150 | -0.01 / 1.01 | 30.2 | 35.3 | 0.900 | 1.060 |
| L19 | 1.1923 -> 0.1411 | 0.145 | -0.01 / 1.01 | 28.2 | 42.6 | 0.951 | 1.106 |
| L23 | 1.1561 -> 0.1259 | 0.148 | -0.01 / 1.01 | 24.2 | 37.0 | 1.045 | 1.177 |
