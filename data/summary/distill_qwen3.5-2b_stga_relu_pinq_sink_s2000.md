# sTGA Retrofit: Qwen/Qwen3.5-2B — `stga_relu_pinq_sink_s2000`

sTGA / condition DB (NoPE + pre-norm Q/K `relu` + Hyperball `B_h`, `pin_q=True`, `b_sink=True`, init=`k-ica`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `2000` local steps × batch `16` (89.6s, 44.8 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.2831 | +0.2754 | 1.0250 | 0.000 | 0.000 |
| distilled (pinned) | 0.0117 | +0.0107 | 0.0771 | 1.082 | 1.149 |
| distilled (frozen) | 0.0117 | +0.0110 | 0.0771 | 1.082 | 1.149 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L3 | 0.9177 -> 0.1201 | 0.537 | +0.00 / 1.00 | 35.0 | 53.5 | 1.105 | 1.127 |
| L7 | 1.1293 -> 0.1300 | 0.505 | +0.01 / 0.99 | 34.8 | 52.0 | 1.099 | 1.160 |
| L11 | 1.1544 -> 0.0712 | 0.510 | +0.00 / 1.00 | 40.6 | 53.9 | 1.071 | 1.154 |
| L15 | 1.1723 -> 0.0602 | 0.525 | +0.01 / 1.00 | 38.1 | 57.7 | 1.049 | 1.136 |
| L19 | 1.0058 -> 0.0472 | 0.517 | +0.00 / 1.00 | 36.2 | 62.5 | 1.075 | 1.148 |
| L23 | 0.7703 -> 0.0336 | 0.519 | +0.00 / 0.99 | 34.4 | 56.6 | 1.093 | 1.167 |
