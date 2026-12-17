# TGA Retrofit: allenai/olmicro-810m-base — `tga_joint_b0_s4k`

Architecture: NoPE + pre-norm Q+K SiLU (triply gated, condition `S`, unpinned Q, `q_gain > 0`), ICA absorbed into `W_q`/`W_k`. Basis `joint-ica`, `b = +0.0`, `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (118.5s, 29.6 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.1602 | +0.1545 | 1.0547 | 0.002 | 0.002 |
| distilled (pinned) | 0.0042 | +0.0038 | 0.0601 | 1.002 | 1.017 |
| distilled (frozen) | 0.0042 | +0.0038 | 0.0601 | 1.002 | 1.017 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 1.1406 -> 0.0685 | 0.500 | +0.01 / 1.00 | 17.2 | 25.4 | 0.997 | 1.013 |
| L9 | 1.3119 -> 0.0621 | 0.497 | +0.01 / 0.99 | 17.4 | 22.2 | 0.969 | 0.996 |
| L14 | 0.7117 -> 0.0496 | 0.497 | +0.00 / 1.00 | 18.4 | 24.9 | 1.040 | 1.042 |
