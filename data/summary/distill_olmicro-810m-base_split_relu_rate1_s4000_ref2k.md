# TGA Retrofit: allenai/olmicro-810m-base — `split_relu_rate1_s4000_ref2k`

Pole-split TGA (`relu(+) − relu(−)` on queries and pinned keys, poles tied at init, a learned threshold per pole and a firing-rate penalty `λ=1` (soft rate, `τ=0.25`); ICA absorbed into `W_q`/`W_k`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (719.7s, 179.9 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0822 | +0.0780 | 0.6668 | 0.000 | 0.000 |
| distilled (pinned) | 0.0087 | +0.0097 | 0.1097 | 0.981 | 1.142 |
| distilled (frozen) | 0.0087 | +0.0094 | 0.1097 | 0.981 | 1.142 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.6125 -> 0.1222 | 0.152 | -2.45 / 2.37 | 10.9 | 11.1 | 0.975 | 1.111 |
| L9 | 0.9758 -> 0.1106 | 0.164 | -2.74 / 2.58 | 12.5 | 10.1 | 0.952 | 1.146 |
| L14 | 0.4122 -> 0.0963 | 0.147 | -3.03 / 2.57 | 10.2 | 10.2 | 1.016 | 1.169 |

Pole firing rates over the last logged steps (training batches, past `skip`): soft `0.161`; `q+` 0.170, `k+` 0.155, `q-` 0.144, `k-` 0.158.
