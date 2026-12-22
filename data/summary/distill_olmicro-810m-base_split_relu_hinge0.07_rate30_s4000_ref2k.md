# TGA Retrofit: allenai/olmicro-810m-base — `split_relu_hinge0.07_rate30_s4000_ref2k`

Pole-split TGA (`relu(+) − relu(−)` on queries and pinned keys, poles tied at init, a learned threshold per pole and a firing-rate penalty `λ=30` (soft rate, `τ=0.25`, a hinge on each pole's rate over `0.07`); ICA absorbed into `W_q`/`W_k`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (362.8s, 90.7 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0821 | +0.0779 | 0.6669 | 0.000 | 0.000 |
| distilled (pinned) | 0.0303 | +0.0309 | 0.4470 | 1.061 | 1.181 |
| distilled (frozen) | 0.0303 | +0.0309 | 0.4470 | 1.061 | 1.181 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.6125 -> 0.4500 | 0.058 | -1.69 / 1.01 | 5.0 | 3.6 | 1.019 | 1.157 |
| L9 | 0.9758 -> 0.4839 | 0.058 | -1.71 / 1.00 | 15751008375910923367350272.0 | 3.2 | 1.055 | 1.176 |
| L14 | 0.4122 -> 0.4072 | 0.056 | -1.72 / 1.01 | 15751008375910923367350272.0 | 3.2 | 1.109 | 1.211 |

Pole firing rates over the last logged steps (training batches, past `skip`): soft `0.054`; `q+` 0.041, `k+` 0.056, `q-` 0.040, `k-` 0.059; poles over the target `0.030`, mean excess `0.0034`.
