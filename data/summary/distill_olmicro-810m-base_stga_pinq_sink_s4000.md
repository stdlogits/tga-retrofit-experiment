# sTGA Retrofit: allenai/olmicro-810m-base — `stga_pinq_sink_s4000`

sTGA / condition DB (NoPE + pre-norm Q/K `silu` + Hyperball `B_h`, `pin_q=True`, `b_sink=True`, init=`k-ica`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (65.9s, 16.5 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0585 | +0.0577 | 0.9714 | 0.000 | 0.000 |
| distilled (pinned) | 0.0056 | +0.0056 | 0.0648 | 1.071 | 1.128 |
| distilled (frozen) | 0.0056 | +0.0056 | 0.0648 | 1.071 | 1.128 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.7417 -> 0.0711 | 0.506 | +0.01 / 1.00 | 17.1 | 27.5 | 1.065 | 1.104 |
| L9 | 1.2227 -> 0.0704 | 0.504 | +0.01 / 0.99 | 17.8 | 27.8 | 1.064 | 1.135 |
| L14 | 0.9497 -> 0.0529 | 0.497 | -0.00 / 1.00 | 18.8 | 29.4 | 1.084 | 1.143 |
