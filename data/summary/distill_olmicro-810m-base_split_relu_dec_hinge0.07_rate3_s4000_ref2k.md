# TGA Retrofit: allenai/olmicro-810m-base — `split_relu_dec_hinge0.07_rate3_s4000_ref2k`

Pole-split TGA (`relu(+) − relu(−)` on queries and pinned keys, poles tied at init, each head's poles writing through a learned decoder (`[I | −I]` at init), a learned threshold per pole and a firing-rate penalty `λ=3` (soft rate, `τ=0.25`, a hinge on each pole's rate over `0.07`); ICA absorbed into `W_q`/`W_k`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (379.6s, 94.9 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0821 | +0.0777 | 0.6669 | 0.000 | 0.000 |
| distilled (pinned) | 0.0147 | +0.0161 | 0.2106 | 1.063 | 1.135 |
| distilled (frozen) | 0.0148 | +0.0162 | 0.2106 | 1.063 | 1.135 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.6125 -> 0.2203 | 0.093 | -1.49 / 1.11 | 25.6 | 24.7 | 1.024 | 1.101 |
| L9 | 0.9758 -> 0.2191 | 0.093 | -1.50 / 1.10 | 24.8 | 22.4 | 1.061 | 1.141 |
| L14 | 0.4123 -> 0.1926 | 0.085 | -1.51 / 1.08 | 24.4 | 22.4 | 1.103 | 1.162 |

Pole firing rates over the last logged steps (training batches, past `skip`): soft `0.085`; `q+` 0.070, `k+` 0.086, `q-` 0.063, `k-` 0.097; poles over the target `0.159`, mean excess `0.0241`.
