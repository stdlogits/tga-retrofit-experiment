# sTGA Retrofit: allenai/olmicro-810m-base — `stga_relu_pinq_sink_s4000`

sTGA / condition DB (NoPE + pre-norm Q/K `relu` + Hyperball `B_h`, `pin_q=True`, `b_sink=True`, init=`k-ica`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (64.0s, 16.0 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0657 | +0.0646 | 1.0279 | 0.000 | 0.000 |
| distilled (pinned) | 0.0062 | +0.0071 | 0.0726 | 1.058 | 1.153 |
| distilled (frozen) | 0.0062 | +0.0071 | 0.0726 | 1.058 | 1.153 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.7998 -> 0.0820 | 0.517 | +0.01 / 1.00 | 20.1 | 26.6 | 1.046 | 1.135 |
| L9 | 1.2782 -> 0.0793 | 0.521 | +0.01 / 0.99 | 20.9 | 26.0 | 1.049 | 1.152 |
| L14 | 1.0056 -> 0.0566 | 0.503 | -0.00 / 1.00 | 21.7 | 27.3 | 1.078 | 1.171 |
