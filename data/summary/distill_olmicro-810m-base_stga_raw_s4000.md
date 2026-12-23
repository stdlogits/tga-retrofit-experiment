# sTGA Retrofit: allenai/olmicro-810m-base — `stga_raw_s4000`

sTGA / condition DB (NoPE + pre-norm Q/K `silu` + Hyperball `B_h`, `pin_q=False`, `b_sink=False`, init=`k-ica`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (88.7s, 22.2 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0908 | +0.0895 | 0.8747 | 0.000 | 0.000 |
| distilled (pinned) | 0.0028 | +0.0023 | 0.0431 | 0.953 | 1.091 |
| distilled (frozen) | 0.0028 | +0.0025 | 0.0431 | 0.953 | 1.091 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.8523 -> 0.0472 | 0.499 | +0.01 / 1.00 | 16.4 | 25.6 | 0.912 | 1.073 |
| L9 | 1.0740 -> 0.0449 | 0.493 | +0.00 / 0.99 | 16.9 | 21.9 | 0.928 | 1.092 |
| L14 | 0.6978 -> 0.0372 | 0.490 | -0.01 / 1.00 | 18.2 | 27.6 | 1.019 | 1.108 |
