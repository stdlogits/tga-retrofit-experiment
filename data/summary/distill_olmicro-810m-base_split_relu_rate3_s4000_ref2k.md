# TGA Retrofit: allenai/olmicro-810m-base — `split_relu_rate3_s4000_ref2k`

Pole-split TGA (`relu(+) − relu(−)` on queries and pinned keys, poles tied at init, a learned threshold per pole and a firing-rate penalty `λ=3` (soft rate, `τ=0.25`); ICA absorbed into `W_q`/`W_k`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (741.4s, 185.4 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0822 | +0.0780 | 0.6668 | 0.000 | 0.000 |
| distilled (pinned) | 0.0190 | +0.0194 | 0.2437 | 1.092 | 1.223 |
| distilled (frozen) | 0.0190 | +0.0195 | 0.2437 | 1.092 | 1.223 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.6125 -> 0.2609 | 0.085 | -3.33 / 2.32 | 5.3 | 5.8 | 1.073 | 1.188 |
| L9 | 0.9758 -> 0.2554 | 0.082 | -3.78 / 2.43 | 6.4 | 5.8 | 1.079 | 1.233 |
| L14 | 0.4122 -> 0.2146 | 0.080 | -3.72 / 2.36 | 5.3 | 5.7 | 1.123 | 1.248 |

Pole firing rates over the last logged steps (training batches, past `skip`): soft `0.073`; `q+` 0.089, `k+` 0.083, `q-` 0.054, `k-` 0.058.
