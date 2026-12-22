# TGA Retrofit: allenai/olmicro-810m-base — `split_relu_dec_rate3_s4000_ref2k`

Pole-split TGA (`relu(+) − relu(−)` on queries and pinned keys, poles tied at init, each head's poles writing through a learned decoder (`[I | −I]` at init), a learned threshold per pole and a firing-rate penalty `λ=3` (soft rate, `τ=0.25`); ICA absorbed into `W_q`/`W_k`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (378.9s, 94.7 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0821 | +0.0777 | 0.6669 | 0.000 | 0.000 |
| distilled (pinned) | 0.0185 | +0.0196 | 0.2384 | 1.117 | 1.188 |
| distilled (frozen) | 0.0184 | +0.0197 | 0.2384 | 1.117 | 1.188 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.6125 -> 0.2542 | 0.072 | -2.79 / 1.92 | 17.8 | 15.7 | 1.100 | 1.157 |
| L9 | 0.9758 -> 0.2501 | 0.075 | -3.23 / 2.24 | 16.5 | 17.1 | 1.103 | 1.194 |
| L14 | 0.4123 -> 0.2108 | 0.064 | -3.48 / 2.22 | 14.5 | 15.3 | 1.147 | 1.213 |

Pole firing rates over the last logged steps (training batches, past `skip`): soft `0.065`; `q+` 0.072, `k+` 0.066, `q-` 0.051, `k-` 0.061.
