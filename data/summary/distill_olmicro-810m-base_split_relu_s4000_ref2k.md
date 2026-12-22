# TGA Retrofit: allenai/olmicro-810m-base — `split_relu_s4000_ref2k`

Pole-split TGA (`relu(+) − relu(−)` on queries and pinned keys, poles tied at init; ICA absorbed into `W_q`/`W_k`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (70.2s, 17.6 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0821 | +0.0779 | 0.6669 | 0.000 | 0.000 |
| distilled (pinned) | 0.0005 | +0.0006 | 0.0053 | 0.723 | 0.696 |
| distilled (frozen) | 0.0005 | +0.0005 | 0.0053 | 0.723 | 0.696 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.6125 -> 0.0060 | 0.487 | +0.00 / 1.00 | 37.1 | 35.0 | 0.703 | 0.689 |
| L9 | 0.9758 -> 0.0046 | 0.481 | -0.01 / 0.99 | 38.5 | 30.8 | 0.679 | 0.681 |
| L14 | 0.4122 -> 0.0052 | 0.487 | -0.00 / 1.00 | 39.6 | 30.8 | 0.788 | 0.717 |
