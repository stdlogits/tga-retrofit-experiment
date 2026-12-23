# sTGA Retrofit: allenai/olmicro-810m-base — `stga_pinq_nosink_s4000`

sTGA / condition DB (NoPE + pre-norm Q/K `silu` + Hyperball `B_h`, `pin_q=True`, `b_sink=False`, init=`k-ica`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (62.4s, 15.6 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0585 | +0.0577 | 0.9714 | 0.000 | 0.000 |
| distilled (pinned) | 0.0058 | +0.0050 | 0.0680 | 1.083 | 1.135 |
| distilled (frozen) | 0.0058 | +0.0050 | 0.0680 | 1.083 | 1.135 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.7417 -> 0.0741 | 0.507 | +0.01 / 1.00 | 17.2 | 27.7 | 1.074 | 1.112 |
| L9 | 1.2227 -> 0.0749 | 0.505 | +0.01 / 1.00 | 17.8 | 24.8 | 1.082 | 1.143 |
| L14 | 0.9497 -> 0.0549 | 0.496 | -0.01 / 1.00 | 18.7 | 29.1 | 1.093 | 1.150 |
