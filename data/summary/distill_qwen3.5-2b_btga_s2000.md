# bTGA Retrofit: Qwen/Qwen3.5-2B — `btga_s2000`

Canonical bTGA / condition `DB` (NoPE + pinned pre-norm Q & K SiLU + per-head Hyperball `B_h` + `q_sink`, initialized from separate Q-ICA & K-ICA, distilled on gated-output relative MSE). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `2000` local steps × batch `16` (206.4s, 103.2 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean rel MSE | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ | ‖ΔB‖/‖B‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| untrained (init) | 0.2560 | +0.2345 | 0.45204 | 1.1288 | 0.000 | 0.000 | 0.000 |
| distilled (pinned) | 0.0148 | +0.0098 | 0.03831 | 0.1662 | 1.216 | 1.110 | 1.110 |
| distilled (frozen) | 0.0148 | +0.0097 | 0.03831 | 0.1662 | 1.216 | 1.110 | 1.110 |

## Per-layer metrics (frozen exported model)

| layer | init -> final rel MSE | init -> final KL | q / k pass | q / k PR | work PR | sink E | ‖ΔWq‖ / ‖ΔWk‖ / ‖ΔB‖ |
|---|---:|---:|---|---|---:|---:|---|
| L3 | 0.70640 -> 0.03483 | 1.1515 -> 0.1873 | 0.487 / 0.490 | 25.9 / 27.0 | 60.4 | 40.3% | 1.234 / 1.098 / 1.134 |
| L7 | 0.47112 -> 0.06048 | 1.0205 -> 0.1796 | 0.497 / 0.480 | 27.9 / 28.0 | 53.6 | 35.4% | 1.219 / 1.128 / 1.111 |
| L11 | 0.47108 -> 0.06019 | 0.9920 -> 0.1339 | 0.503 / 0.481 | 31.4 / 33.8 | 63.1 | 31.1% | 1.194 / 1.051 / 1.106 |
| L15 | 0.33537 -> 0.03877 | 1.0365 -> 0.1328 | 0.495 / 0.481 | 30.0 / 30.7 | 57.5 | 27.2% | 1.193 / 1.074 / 1.085 |
| L19 | 0.54702 -> 0.02941 | 1.5038 -> 0.1304 | 0.496 / 0.481 | 26.5 / 32.0 | 68.6 | 43.1% | 1.208 / 1.116 / 1.099 |
| L23 | 0.18124 -> 0.00616 | 1.0688 -> 0.2329 | 0.482 / 0.473 | 23.5 / 28.0 | 58.9 | 32.2% | 1.246 / 1.192 / 1.126 |
