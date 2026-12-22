# TGA Retrofit: allenai/olmicro-810m-base — `split_silu_s4000_ref2k`

Pole-split TGA (`silu(+) − silu(−)` on queries and pinned keys, poles tied at init; ICA absorbed into `W_q`/`W_k`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (75.3s, 18.8 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0821 | +0.0781 | 0.6669 | 0.000 | 0.000 |
| distilled (pinned) | 0.0005 | +0.0005 | 0.0049 | 0.749 | 0.722 |
| distilled (frozen) | 0.0005 | +0.0004 | 0.0049 | 0.749 | 0.722 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.6125 -> 0.0054 | 0.488 | +0.00 / 1.00 | 37.2 | 37.6 | 0.732 | 0.721 |
| L9 | 0.9758 -> 0.0042 | 0.482 | -0.01 / 0.99 | 38.4 | 34.7 | 0.707 | 0.710 |
| L14 | 0.4122 -> 0.0050 | 0.489 | -0.00 / 1.00 | 39.3 | 34.8 | 0.809 | 0.735 |
