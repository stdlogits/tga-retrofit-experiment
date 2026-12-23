# sTGA Retrofit: Qwen/Qwen3.5-2B — `stga_raw_s2000`

sTGA / condition DB (NoPE + pre-norm Q/K `silu` + Hyperball `B_h`, `pin_q=False`, `b_sink=False`, init=`k-ica`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `2000` local steps × batch `16` (147.7s, 73.8 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.2435 | +0.2323 | 1.1129 | 0.000 | 0.000 |
| distilled (pinned) | 0.0082 | +0.0068 | 0.0575 | 1.029 | 1.102 |
| distilled (frozen) | 0.0082 | +0.0066 | 0.0575 | 1.029 | 1.102 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L3 | 1.0976 -> 0.0959 | 0.516 | +0.00 / 0.99 | 28.3 | 56.0 | 1.086 | 1.080 |
| L7 | 1.1220 -> 0.1058 | 0.498 | +0.01 / 0.99 | 29.3 | 51.3 | 1.037 | 1.117 |
| L11 | 1.1299 -> 0.0493 | 0.500 | +0.01 / 0.99 | 34.4 | 53.4 | 0.976 | 1.101 |
| L15 | 1.0994 -> 0.0376 | 0.505 | +0.01 / 0.99 | 30.8 | 52.0 | 0.964 | 1.073 |
| L19 | 1.1295 -> 0.0318 | 0.491 | +0.00 / 1.00 | 28.7 | 64.0 | 1.037 | 1.103 |
| L23 | 1.0988 -> 0.0246 | 0.499 | -0.01 / 1.00 | 27.3 | 58.8 | 1.074 | 1.136 |
