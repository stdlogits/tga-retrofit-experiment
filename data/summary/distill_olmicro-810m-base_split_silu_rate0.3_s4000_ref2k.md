# TGA Retrofit: allenai/olmicro-810m-base — `split_silu_rate0.3_s4000_ref2k`

Pole-split TGA (`silu(+) − silu(−)` on queries and pinned keys, poles tied at init, a learned threshold per pole and a firing-rate penalty `λ=0.3` (soft rate, `τ=0.25`); ICA absorbed into `W_q`/`W_k`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (388.9s, 97.2 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0821 | +0.0781 | 0.6669 | 0.000 | 0.000 |
| distilled (pinned) | 0.0011 | +0.0013 | 0.0160 | 0.921 | 0.801 |
| distilled (frozen) | 0.0011 | +0.0013 | 0.0160 | 0.921 | 0.801 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.6125 -> 0.0156 | 0.223 | -0.75 / 1.13 | 14.6 | 22.2 | 0.917 | 0.828 |
| L9 | 0.9758 -> 0.0170 | 0.223 | -0.72 / 1.06 | 15.7 | 17.9 | 0.908 | 0.830 |
| L14 | 0.4122 -> 0.0155 | 0.193 | -0.99 / 1.31 | 12.5 | 19.7 | 0.936 | 0.744 |

Pole firing rates over the last logged steps (training batches, past `skip`): soft `0.143`; `q+` 0.060, `k+` 0.194, `q-` 0.062, `k-` 0.200.
