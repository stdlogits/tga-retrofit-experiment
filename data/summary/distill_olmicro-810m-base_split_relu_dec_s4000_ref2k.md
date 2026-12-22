# TGA Retrofit: allenai/olmicro-810m-base — `split_relu_dec_s4000_ref2k`

Pole-split TGA (`relu(+) − relu(−)` on queries and pinned keys, poles tied at init, each head's poles writing through a learned decoder (`[I | −I]` at init); ICA absorbed into `W_q`/`W_k`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (318.2s, 79.6 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0821 | +0.0777 | 0.6669 | 0.000 | 0.000 |
| distilled (pinned) | 0.0004 | +0.0005 | 0.0030 | 0.680 | 0.739 |
| distilled (frozen) | 0.0004 | +0.0007 | 0.0030 | 0.680 | 0.739 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.6125 -> 0.0032 | 0.491 | +0.00 / 1.00 | 32.7 | 38.2 | 0.641 | 0.724 |
| L9 | 0.9758 -> 0.0026 | 0.488 | -0.00 / 0.99 | 37.5 | 37.8 | 0.646 | 0.730 |
| L14 | 0.4123 -> 0.0031 | 0.495 | +0.01 / 1.00 | 36.5 | 36.2 | 0.755 | 0.765 |
