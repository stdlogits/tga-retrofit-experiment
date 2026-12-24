# bTGA Retrofit: Qwen/Qwen3.5-2B — `stga_qkica_pinq_sink_s2000`

bTGA / condition DB (NoPE + pre-norm Q/K `silu` + Hyperball `B_h`, `pin_q=True`, `b_sink=True`, init=`qk-ica`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `2000` local steps × batch `16` (88.1s, 44.0 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.2533 | +0.2323 | 1.1119 | 0.000 | 0.000 |
| distilled (pinned) | 0.0109 | +0.0097 | 0.0693 | 1.158 | 1.106 |
| distilled (frozen) | 0.0109 | +0.0092 | 0.0693 | 1.158 | 1.106 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L3 | 1.1432 -> 0.1070 | 0.517 | -0.00 / 1.00 | 28.4 | 56.6 | 1.139 | 1.078 |
| L7 | 1.0115 -> 0.1198 | 0.495 | +0.01 / 0.99 | 29.2 | 53.2 | 1.170 | 1.112 |
| L11 | 0.9889 -> 0.0637 | 0.500 | +0.01 / 0.99 | 34.4 | 56.3 | 1.149 | 1.105 |
| L15 | 1.0294 -> 0.0536 | 0.503 | +0.01 / 1.00 | 30.9 | 50.8 | 1.138 | 1.084 |
| L19 | 1.4694 -> 0.0412 | 0.490 | -0.00 / 1.00 | 29.3 | 67.4 | 1.161 | 1.113 |
| L23 | 1.0291 -> 0.0304 | 0.498 | -0.01 / 1.00 | 28.1 | 60.2 | 1.189 | 1.146 |
