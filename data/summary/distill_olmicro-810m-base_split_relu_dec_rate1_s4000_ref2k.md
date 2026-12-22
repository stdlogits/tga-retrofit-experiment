# TGA Retrofit: allenai/olmicro-810m-base — `split_relu_dec_rate1_s4000_ref2k`

Pole-split TGA (`relu(+) − relu(−)` on queries and pinned keys, poles tied at init, each head's poles writing through a learned decoder (`[I | −I]` at init), a learned threshold per pole and a firing-rate penalty `λ=1` (soft rate, `τ=0.25`); ICA absorbed into `W_q`/`W_k`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (383.3s, 95.8 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0821 | +0.0777 | 0.6669 | 0.000 | 0.000 |
| distilled (pinned) | 0.0084 | +0.0090 | 0.1105 | 1.032 | 1.113 |
| distilled (frozen) | 0.0084 | +0.0090 | 0.1105 | 1.032 | 1.113 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.6125 -> 0.1227 | 0.141 | -2.04 / 1.93 | 18.3 | 19.6 | 1.033 | 1.082 |
| L9 | 0.9758 -> 0.1124 | 0.167 | -2.35 / 2.35 | 19.4 | 20.4 | 1.014 | 1.116 |
| L14 | 0.4123 -> 0.0964 | 0.126 | -2.78 / 2.33 | 18.1 | 18.6 | 1.049 | 1.141 |

Pole firing rates over the last logged steps (training batches, past `skip`): soft `0.138`; `q+` 0.146, `k+` 0.126, `q-` 0.117, `k-` 0.147.
