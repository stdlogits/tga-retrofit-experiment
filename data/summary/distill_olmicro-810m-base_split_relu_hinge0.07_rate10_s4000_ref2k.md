# TGA Retrofit: allenai/olmicro-810m-base — `split_relu_hinge0.07_rate10_s4000_ref2k`

Pole-split TGA (`relu(+) − relu(−)` on queries and pinned keys, poles tied at init, a learned threshold per pole and a firing-rate penalty `λ=10` (soft rate, `τ=0.25`, a hinge on each pole's rate over `0.07`); ICA absorbed into `W_q`/`W_k`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (362.8s, 90.7 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0821 | +0.0779 | 0.6669 | 0.000 | 0.000 |
| distilled (pinned) | 0.0251 | +0.0259 | 0.3586 | 1.033 | 1.160 |
| distilled (frozen) | 0.0250 | +0.0261 | 0.3586 | 1.033 | 1.160 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.6125 -> 0.3689 | 0.065 | -1.64 / 1.02 | 5.1 | 4.1 | 0.996 | 1.139 |
| L9 | 0.9758 -> 0.3774 | 0.067 | -1.65 / 1.03 | 31502016751821846734700544.0 | 3.9 | 1.035 | 1.153 |
| L14 | 0.4122 -> 0.3294 | 0.062 | -1.68 / 1.02 | 4.6 | 3.7 | 1.069 | 1.188 |

Pole firing rates over the last logged steps (training batches, past `skip`): soft `0.064`; `q+` 0.051, `k+` 0.062, `q-` 0.048, `k-` 0.069; poles over the target `0.077`, mean excess `0.0083`.
