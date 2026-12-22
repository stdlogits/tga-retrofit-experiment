# TGA Retrofit: allenai/olmicro-810m-base — `split_relu_hinge0.07_rate1_s4000_ref2k`

Pole-split TGA (`relu(+) − relu(−)` on queries and pinned keys, poles tied at init, a learned threshold per pole and a firing-rate penalty `λ=1` (soft rate, `τ=0.25`, a hinge on each pole's rate over `0.07`); ICA absorbed into `W_q`/`W_k`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (362.8s, 90.7 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0821 | +0.0779 | 0.6669 | 0.000 | 0.000 |
| distilled (pinned) | 0.0072 | +0.0086 | 0.1049 | 1.019 | 1.042 |
| distilled (frozen) | 0.0072 | +0.0084 | 0.1049 | 1.019 | 1.042 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.6125 -> 0.1158 | 0.174 | -1.15 / 1.30 | 13.7 | 10.2 | 0.997 | 1.022 |
| L9 | 0.9758 -> 0.1065 | 0.205 | -1.04 / 1.31 | 16.2 | 9.4 | 1.016 | 1.046 |
| L14 | 0.4122 -> 0.0923 | 0.172 | -1.25 / 1.38 | 13.1 | 9.3 | 1.044 | 1.057 |

Pole firing rates over the last logged steps (training batches, past `skip`): soft `0.170`; `q+` 0.154, `k+` 0.173, `q-` 0.139, `k-` 0.192; poles over the target `0.351`, mean excess `0.1075`.
