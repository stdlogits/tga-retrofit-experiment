# TGA Retrofit: allenai/olmicro-810m-base — `split_silu_dec_hinge0.07_rate1_s4000_ref2k`

Pole-split TGA (`silu(+) − silu(−)` on queries and pinned keys, poles tied at init, each head's poles writing through a learned decoder (`[I | −I]` at init), a learned threshold per pole and a firing-rate penalty `λ=1` (soft rate, `τ=0.25`, a hinge on each pole's rate over `0.07`); ICA absorbed into `W_q`/`W_k`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (379.5s, 94.9 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0822 | +0.0779 | 0.6668 | 0.000 | 0.000 |
| distilled (pinned) | 0.0014 | +0.0016 | 0.0234 | 0.926 | 0.967 |
| distilled (frozen) | 0.0014 | +0.0015 | 0.0234 | 0.926 | 0.967 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.6125 -> 0.0247 | 0.138 | -0.95 / 1.05 | 26.4 | 34.3 | 0.959 | 0.964 |
| L9 | 0.9758 -> 0.0233 | 0.124 | -0.91 / 1.02 | 29.8 | 31.2 | 0.857 | 1.010 |
| L14 | 0.4122 -> 0.0223 | 0.114 | -1.16 / 1.18 | 29.8 | 30.8 | 0.963 | 0.926 |

Pole firing rates over the last logged steps (training batches, past `skip`): soft `0.077`; `q+` 0.034, `k+` 0.115, `q-` 0.032, `k-` 0.097; poles over the target `0.198`, mean excess `0.0253`.
