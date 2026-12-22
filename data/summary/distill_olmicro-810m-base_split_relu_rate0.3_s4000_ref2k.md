# TGA Retrofit: allenai/olmicro-810m-base — `split_relu_rate0.3_s4000_ref2k`

Pole-split TGA (`relu(+) − relu(−)` on queries and pinned keys, poles tied at init, a learned threshold per pole and a firing-rate penalty `λ=0.3` (soft rate, `τ=0.25`); ICA absorbed into `W_q`/`W_k`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (746.4s, 186.6 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0822 | +0.0780 | 0.6668 | 0.000 | 0.000 |
| distilled (pinned) | 0.0020 | +0.0018 | 0.0239 | 0.808 | 0.866 |
| distilled (frozen) | 0.0020 | +0.0019 | 0.0239 | 0.808 | 0.866 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.6125 -> 0.0225 | 0.334 | -0.83 / 1.86 | 27.1 | 21.9 | 0.815 | 0.821 |
| L9 | 0.9758 -> 0.0236 | 0.311 | -1.05 / 2.01 | 27.5 | 20.1 | 0.791 | 0.876 |
| L14 | 0.4122 -> 0.0257 | 0.293 | -1.41 / 2.28 | 23.2 | 19.2 | 0.818 | 0.902 |

Pole firing rates over the last logged steps (training batches, past `skip`): soft `0.341`; `q+` 0.349, `k+` 0.313, `q-` 0.318, `k-` 0.364.
