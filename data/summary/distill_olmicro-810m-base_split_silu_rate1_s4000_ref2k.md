# TGA Retrofit: allenai/olmicro-810m-base — `split_silu_rate1_s4000_ref2k`

Pole-split TGA (`silu(+) − silu(−)` on queries and pinned keys, poles tied at init, a learned threshold per pole and a firing-rate penalty `λ=1` (soft rate, `τ=0.25`); ICA absorbed into `W_q`/`W_k`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (363.0s, 90.7 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0821 | +0.0781 | 0.6669 | 0.000 | 0.000 |
| distilled (pinned) | 0.0023 | +0.0023 | 0.0359 | 1.069 | 1.004 |
| distilled (frozen) | 0.0023 | +0.0020 | 0.0359 | 1.069 | 1.004 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.6125 -> 0.0378 | 0.093 | -1.50 / 1.49 | 9.4 | 24.6 | 1.068 | 1.047 |
| L9 | 0.9758 -> 0.0356 | 0.099 | -1.38 / 1.47 | 9.6 | 22.2 | 1.078 | 1.011 |
| L14 | 0.4122 -> 0.0344 | 0.087 | -1.74 / 1.64 | 6.3 | 21.5 | 1.061 | 0.954 |

Pole firing rates over the last logged steps (training batches, past `skip`): soft `0.063`; `q+` 0.016, `k+` 0.087, `q-` 0.015, `k-` 0.083.
