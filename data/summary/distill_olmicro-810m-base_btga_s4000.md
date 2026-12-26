# bTGA Retrofit: allenai/olmicro-810m-base — `btga_s4000`

Canonical bTGA / condition `DB` (NoPE + pinned pre-norm Q & K SiLU + per-head Hyperball `B_h` + `q_sink`, initialized from separate Q-ICA & K-ICA, distilled on gated-output relative MSE). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (106.4s, 26.6 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean rel MSE | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ | ‖ΔB‖/‖B‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| untrained (init) | 0.1202 | +0.1139 | 0.08565 | 0.9347 | 0.000 | 0.000 | 0.000 |
| distilled (pinned) | 0.0051 | +0.0035 | 0.00432 | 0.1405 | 1.070 | 1.044 | 1.103 |
| distilled (frozen) | 0.0051 | +0.0036 | 0.00432 | 0.1405 | 1.070 | 1.044 | 1.103 |

## Per-layer metrics (frozen exported model)

| layer | init -> final rel MSE | init -> final KL | q / k pass | q / k PR | work PR | sink E | ‖ΔWq‖ / ‖ΔWk‖ / ‖ΔB‖ |
|---|---:|---:|---|---|---:|---:|---|
| L4 | 0.14891 -> 0.00425 | 0.9536 -> 0.1385 | 0.501 / 0.486 | 17.8 / 16.3 | 28.1 | 30.3% | 1.033 / 1.004 / 1.084 |
| L9 | 0.06508 -> 0.00428 | 1.1586 -> 0.1432 | 0.499 / 0.483 | 18.3 / 17.3 | 31.0 | 28.7% | 1.066 / 1.023 / 1.101 |
| L14 | 0.04295 -> 0.00444 | 0.6919 -> 0.1397 | 0.486 / 0.477 | 17.6 / 16.9 | 31.1 | 39.1% | 1.111 / 1.107 / 1.123 |
