# TGA Retrofit: allenai/olmicro-810m-base — `split_silu_dec_hinge0.07_rate10_s4000_ref2k`

Pole-split TGA (`silu(+) − silu(−)` on queries and pinned keys, poles tied at init, each head's poles writing through a learned decoder (`[I | −I]` at init), a learned threshold per pole and a firing-rate penalty `λ=10` (soft rate, `τ=0.25`, a hinge on each pole's rate over `0.07`); ICA absorbed into `W_q`/`W_k`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (379.4s, 94.9 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0822 | +0.0779 | 0.6668 | 0.000 | 0.000 |
| distilled (pinned) | 0.0027 | +0.0019 | 0.0389 | 0.954 | 1.264 |
| distilled (frozen) | 0.0027 | +0.0020 | 0.0389 | 0.954 | 1.264 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.6125 -> 0.0481 | 0.019 | -1.29 / 1.08 | 36.8 | 41.0 | 0.989 | 1.261 |
| L9 | 0.9758 -> 0.0326 | 0.011 | -1.22 / 1.10 | 37.2 | 36.2 | 0.892 | 1.301 |
| L14 | 0.4122 -> 0.0359 | 0.019 | -1.38 / 1.16 | 36.8 | 38.5 | 0.982 | 1.231 |

Pole firing rates over the last logged steps (training batches, past `skip`): soft `0.040`; `q+` 0.020, `k+` 0.020, `q-` 0.019, `k-` 0.017; poles over the target `0.000`, mean excess `0.0001`.
