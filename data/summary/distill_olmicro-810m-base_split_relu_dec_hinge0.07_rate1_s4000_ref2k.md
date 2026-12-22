# TGA Retrofit: allenai/olmicro-810m-base — `split_relu_dec_hinge0.07_rate1_s4000_ref2k`

Pole-split TGA (`relu(+) − relu(−)` on queries and pinned keys, poles tied at init, each head's poles writing through a learned decoder (`[I | −I]` at init), a learned threshold per pole and a firing-rate penalty `λ=1` (soft rate, `τ=0.25`, a hinge on each pole's rate over `0.07`); ICA absorbed into `W_q`/`W_k`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (379.6s, 94.9 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0821 | +0.0777 | 0.6669 | 0.000 | 0.000 |
| distilled (pinned) | 0.0074 | +0.0075 | 0.1023 | 1.081 | 1.072 |
| distilled (frozen) | 0.0074 | +0.0077 | 0.1023 | 1.081 | 1.072 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.6125 -> 0.1130 | 0.165 | -1.19 / 1.29 | 22.6 | 22.6 | 1.052 | 1.054 |
| L9 | 0.9758 -> 0.1052 | 0.190 | -1.13 / 1.32 | 23.1 | 22.6 | 1.074 | 1.088 |
| L14 | 0.4123 -> 0.0886 | 0.171 | -1.20 / 1.32 | 23.6 | 21.1 | 1.116 | 1.075 |

Pole firing rates over the last logged steps (training batches, past `skip`): soft `0.156`; `q+` 0.152, `k+` 0.172, `q-` 0.106, `k-` 0.183; poles over the target `0.305`, mean excess `0.0921`.
