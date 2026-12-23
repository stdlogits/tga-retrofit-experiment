# sTGA Retrofit: allenai/olmicro-810m-base — `stga_qkica_pinq_sink_s4000`

sTGA / condition DB (NoPE + pre-norm Q/K `silu` + Hyperball `B_h`, `pin_q=True`, `b_sink=True`, init=`qk-ica`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (61.1s, 15.3 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.1223 | +0.1194 | 0.9126 | 0.000 | 0.000 |
| distilled (pinned) | 0.0056 | +0.0057 | 0.0667 | 1.141 | 1.109 |
| distilled (frozen) | 0.0056 | +0.0056 | 0.0667 | 1.141 | 1.109 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.9332 -> 0.0732 | 0.502 | +0.01 / 1.00 | 16.7 | 26.6 | 1.120 | 1.078 |
| L9 | 1.1321 -> 0.0725 | 0.500 | +0.01 / 1.00 | 17.4 | 26.2 | 1.134 | 1.111 |
| L14 | 0.6726 -> 0.0544 | 0.494 | -0.01 / 1.00 | 18.3 | 29.4 | 1.168 | 1.138 |
