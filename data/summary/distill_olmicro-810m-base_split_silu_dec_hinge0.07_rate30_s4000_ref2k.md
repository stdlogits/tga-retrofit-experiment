# TGA Retrofit: allenai/olmicro-810m-base — `split_silu_dec_hinge0.07_rate30_s4000_ref2k`

Pole-split TGA (`silu(+) − silu(−)` on queries and pinned keys, poles tied at init, each head's poles writing through a learned decoder (`[I | −I]` at init), a learned threshold per pole and a firing-rate penalty `λ=30` (soft rate, `τ=0.25`, a hinge on each pole's rate over `0.07`); ICA absorbed into `W_q`/`W_k`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (379.5s, 94.9 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0822 | +0.0779 | 0.6668 | 0.000 | 0.000 |
| distilled (pinned) | 0.0016 | +0.0012 | 0.0190 | 0.976 | 1.267 |
| distilled (frozen) | 0.0016 | +0.0011 | 0.0190 | 0.976 | 1.267 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.6125 -> 0.0224 | 0.016 | -1.75 / 1.37 | 36.1 | 42.1 | 0.992 | 1.270 |
| L9 | 0.9758 -> 0.0231 | 0.011 | -1.46 / 1.27 | 39.2 | 36.5 | 0.895 | 1.313 |
| L14 | 0.4122 -> 0.0116 | 0.010 | -2.45 / 1.53 | 37.1 | 38.2 | 1.040 | 1.218 |

Pole firing rates over the last logged steps (training batches, past `skip`): soft `0.014`; `q+` 0.005, `k+` 0.010, `q-` 0.004, `k-` 0.007; poles over the target `0.000`, mean excess `0.0000`.
