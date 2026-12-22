# TGA Retrofit: allenai/olmicro-810m-base — `split_relu_dec_hinge0.07_rate30_s4000_ref2k`

Pole-split TGA (`relu(+) − relu(−)` on queries and pinned keys, poles tied at init, each head's poles writing through a learned decoder (`[I | −I]` at init), a learned threshold per pole and a firing-rate penalty `λ=30` (soft rate, `τ=0.25`, a hinge on each pole's rate over `0.07`); ICA absorbed into `W_q`/`W_k`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (379.7s, 94.9 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0821 | +0.0777 | 0.6669 | 0.000 | 0.000 |
| distilled (pinned) | 0.0265 | +0.0258 | 0.3436 | 1.104 | 1.180 |
| distilled (frozen) | 0.0265 | +0.0257 | 0.3436 | 1.104 | 1.180 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.6125 -> 0.3489 | 0.056 | -1.68 / 1.00 | 63004033503643693469401088.0 | 29.7 | 1.066 | 1.153 |
| L9 | 0.9758 -> 0.3773 | 0.056 | -1.72 / 0.99 | 47253027433575779315744768.0 | 28.7 | 1.094 | 1.176 |
| L14 | 0.4123 -> 0.3047 | 0.055 | -1.70 / 0.99 | 15751008375910923367350272.0 | 27.4 | 1.154 | 1.211 |

Pole firing rates over the last logged steps (training batches, past `skip`): soft `0.053`; `q+` 0.040, `k+` 0.056, `q-` 0.039, `k-` 0.056; poles over the target `0.012`, mean excess `0.0004`.
