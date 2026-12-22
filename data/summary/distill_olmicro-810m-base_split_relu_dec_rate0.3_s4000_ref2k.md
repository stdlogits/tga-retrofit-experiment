# TGA Retrofit: allenai/olmicro-810m-base — `split_relu_dec_rate0.3_s4000_ref2k`

Pole-split TGA (`relu(+) − relu(−)` on queries and pinned keys, poles tied at init, each head's poles writing through a learned decoder (`[I | −I]` at init), a learned threshold per pole and a firing-rate penalty `λ=0.3` (soft rate, `τ=0.25`); ICA absorbed into `W_q`/`W_k`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (379.3s, 94.8 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0821 | +0.0777 | 0.6669 | 0.000 | 0.000 |
| distilled (pinned) | 0.0019 | +0.0020 | 0.0255 | 0.906 | 0.900 |
| distilled (frozen) | 0.0019 | +0.0022 | 0.0255 | 0.906 | 0.900 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.6125 -> 0.0239 | 0.298 | -1.00 / 1.88 | 27.5 | 28.9 | 0.892 | 0.866 |
| L9 | 0.9758 -> 0.0251 | 0.303 | -1.02 / 1.93 | 28.2 | 28.2 | 0.887 | 0.888 |
| L14 | 0.4123 -> 0.0275 | 0.258 | -1.62 / 2.32 | 25.8 | 25.1 | 0.937 | 0.945 |

Pole firing rates over the last logged steps (training batches, past `skip`): soft `0.283`; `q+` 0.293, `k+` 0.257, `q-` 0.244, `k-` 0.321.
