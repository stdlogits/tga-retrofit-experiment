# TGA Retrofit: allenai/olmicro-810m-base — `split_relu_dec_hinge0.07_rate10_s4000_ref2k`

Pole-split TGA (`relu(+) − relu(−)` on queries and pinned keys, poles tied at init, each head's poles writing through a learned decoder (`[I | −I]` at init), a learned threshold per pole and a firing-rate penalty `λ=10` (soft rate, `τ=0.25`, a hinge on each pole's rate over `0.07`); ICA absorbed into `W_q`/`W_k`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (379.6s, 94.9 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0821 | +0.0777 | 0.6669 | 0.000 | 0.000 |
| distilled (pinned) | 0.0228 | +0.0222 | 0.3113 | 1.074 | 1.163 |
| distilled (frozen) | 0.0228 | +0.0223 | 0.3113 | 1.074 | 1.163 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.6125 -> 0.3207 | 0.061 | -1.65 / 1.01 | 28.1 | 28.4 | 1.040 | 1.138 |
| L9 | 0.9758 -> 0.3341 | 0.061 | -1.67 / 1.01 | 32.6 | 27.3 | 1.060 | 1.158 |
| L14 | 0.4123 -> 0.2792 | 0.059 | -1.67 / 1.00 | 31502016751821846734700544.0 | 25.8 | 1.121 | 1.193 |

Pole firing rates over the last logged steps (training batches, past `skip`): soft `0.059`; `q+` 0.045, `k+` 0.060, `q-` 0.045, `k-` 0.061; poles over the target `0.044`, mean excess `0.0024`.
