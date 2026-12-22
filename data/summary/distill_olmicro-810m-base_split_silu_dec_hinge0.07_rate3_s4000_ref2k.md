# TGA Retrofit: allenai/olmicro-810m-base — `split_silu_dec_hinge0.07_rate3_s4000_ref2k`

Pole-split TGA (`silu(+) − silu(−)` on queries and pinned keys, poles tied at init, each head's poles writing through a learned decoder (`[I | −I]` at init), a learned threshold per pole and a firing-rate penalty `λ=3` (soft rate, `τ=0.25`, a hinge on each pole's rate over `0.07`); ICA absorbed into `W_q`/`W_k`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (379.4s, 94.9 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0822 | +0.0779 | 0.6668 | 0.000 | 0.000 |
| distilled (pinned) | 0.0021 | +0.0018 | 0.0386 | 0.930 | 1.177 |
| distilled (frozen) | 0.0021 | +0.0017 | 0.0386 | 0.930 | 1.177 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.6125 -> 0.0436 | 0.052 | -1.17 / 1.04 | 28.7 | 36.8 | 0.959 | 1.172 |
| L9 | 0.9758 -> 0.0360 | 0.038 | -1.13 / 1.02 | 33.4 | 34.3 | 0.866 | 1.227 |
| L14 | 0.4122 -> 0.0362 | 0.045 | -1.33 / 1.14 | 32.7 | 33.6 | 0.966 | 1.133 |

Pole firing rates over the last logged steps (training batches, past `skip`): soft `0.052`; `q+` 0.026, `k+` 0.045, `q-` 0.026, `k-` 0.035; poles over the target `0.050`, mean excess `0.0049`.
