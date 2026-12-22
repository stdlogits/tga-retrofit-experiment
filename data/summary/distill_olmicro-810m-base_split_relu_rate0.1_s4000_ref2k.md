# TGA Retrofit: allenai/olmicro-810m-base — `split_relu_rate0.1_s4000_ref2k`

Pole-split TGA (`relu(+) − relu(−)` on queries and pinned keys, poles tied at init, a learned threshold per pole and a firing-rate penalty `λ=0.1` (soft rate, `τ=0.25`); ICA absorbed into `W_q`/`W_k`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (720.0s, 180.0 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0822 | +0.0780 | 0.6668 | 0.000 | 0.000 |
| distilled (pinned) | 0.0005 | +0.0005 | 0.0041 | 0.695 | 0.675 |
| distilled (frozen) | 0.0005 | +0.0006 | 0.0041 | 0.695 | 0.675 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.6125 -> 0.0041 | 0.356 | -0.56 / 1.81 | 48.0 | 32.9 | 0.692 | 0.676 |
| L9 | 0.9758 -> 0.0038 | 0.350 | -0.55 / 1.57 | 44.7 | 30.1 | 0.690 | 0.683 |
| L14 | 0.4122 -> 0.0044 | 0.351 | -0.80 / 1.94 | 47.8 | 33.5 | 0.705 | 0.667 |

Pole firing rates over the last logged steps (training batches, past `skip`): soft `0.463`; `q+` 0.438, `k+` 0.353, `q-` 0.471, `k-` 0.584.
