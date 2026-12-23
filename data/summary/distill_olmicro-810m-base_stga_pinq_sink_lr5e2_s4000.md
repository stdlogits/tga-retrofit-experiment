# sTGA Retrofit: allenai/olmicro-810m-base — `stga_pinq_sink_lr5e2_s4000`

sTGA / condition DB (NoPE + pre-norm Q/K `silu` + Hyperball `B_h`, `pin_q=True`, `b_sink=True`, init=`k-ica`). `NorMuonH` + `NAdam` (`lr=0.05`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (61.1s, 15.3 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0585 | +0.0577 | 0.9714 | 0.000 | 0.000 |
| distilled (pinned) | 0.0057 | +0.0064 | 0.0650 | 1.130 | 1.174 |
| distilled (frozen) | 0.0057 | +0.0062 | 0.0649 | 1.130 | 1.174 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.7417 -> 0.0711 | 0.503 | +0.01 / 1.00 | 17.2 | 28.0 | 1.113 | 1.147 |
| L9 | 1.2227 -> 0.0697 | 0.501 | +0.01 / 1.00 | 17.8 | 27.2 | 1.121 | 1.174 |
| L14 | 0.9497 -> 0.0541 | 0.494 | -0.00 / 1.00 | 18.7 | 29.9 | 1.158 | 1.200 |
