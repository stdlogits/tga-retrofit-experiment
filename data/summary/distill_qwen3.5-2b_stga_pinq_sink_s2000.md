# sTGA Retrofit: Qwen/Qwen3.5-2B — `stga_pinq_sink_s2000`

sTGA / condition DB (NoPE + pre-norm Q/K `silu` + Hyperball `B_h`, `pin_q=True`, `b_sink=True`, init=`k-ica`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `2000` local steps × batch `16` (101.2s, 50.6 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.3424 | +0.3404 | 0.9255 | 0.000 | 0.000 |
| distilled (pinned) | 0.0106 | +0.0085 | 0.0686 | 1.099 | 1.129 |
| distilled (frozen) | 0.0106 | +0.0082 | 0.0686 | 1.099 | 1.129 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L3 | 0.8340 -> 0.1069 | 0.516 | -0.00 / 1.00 | 28.7 | 58.6 | 1.130 | 1.101 |
| L7 | 1.1192 -> 0.1191 | 0.498 | +0.01 / 0.99 | 29.7 | 55.3 | 1.115 | 1.139 |
| L11 | 0.9957 -> 0.0625 | 0.502 | +0.01 / 0.99 | 35.0 | 59.3 | 1.081 | 1.128 |
| L15 | 1.0146 -> 0.0518 | 0.507 | +0.01 / 1.00 | 31.8 | 63.8 | 1.066 | 1.112 |
| L19 | 0.9596 -> 0.0411 | 0.491 | -0.00 / 1.00 | 29.9 | 69.8 | 1.095 | 1.134 |
| L23 | 0.6301 -> 0.0302 | 0.502 | -0.00 / 1.00 | 28.2 | 61.3 | 1.103 | 1.158 |
