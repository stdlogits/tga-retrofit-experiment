# TGA Retrofit: allenai/olmicro-810m-base — `split_relu_hinge0.07_rate3_s4000_ref2k`

Pole-split TGA (`relu(+) − relu(−)` on queries and pinned keys, poles tied at init, a learned threshold per pole and a firing-rate penalty `λ=3` (soft rate, `τ=0.25`, a hinge on each pole's rate over `0.07`); ICA absorbed into `W_q`/`W_k`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (362.8s, 90.7 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0821 | +0.0779 | 0.6669 | 0.000 | 0.000 |
| distilled (pinned) | 0.0154 | +0.0161 | 0.2219 | 1.040 | 1.120 |
| distilled (frozen) | 0.0154 | +0.0162 | 0.2219 | 1.040 | 1.120 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.6125 -> 0.2289 | 0.106 | -1.45 / 1.17 | 6.2 | 5.9 | 1.006 | 1.090 |
| L9 | 0.9758 -> 0.2340 | 0.103 | -1.46 / 1.14 | 8.2 | 5.7 | 1.044 | 1.120 |
| L14 | 0.4122 -> 0.2027 | 0.100 | -1.52 / 1.21 | 5.2 | 5.3 | 1.070 | 1.150 |

Pole firing rates over the last logged steps (training batches, past `skip`): soft `0.095`; `q+` 0.083, `k+` 0.101, `q-` 0.072, `k-` 0.098; poles over the target `0.188`, mean excess `0.0358`.
