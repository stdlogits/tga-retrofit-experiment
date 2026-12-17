# TGA Retrofit: allenai/olmicro-810m-base — `tga_skewjoint_b0_s4k`

Architecture: NoPE + pre-norm Q+K SiLU (triply gated, condition `S`, unpinned Q, `q_gain > 0`), ICA absorbed into `W_q`/`W_k`. Basis `skew-joint-ica`, `b = +0.0`, `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (118.5s, 29.6 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0839 | +0.0805 | 0.6751 | 0.002 | 0.002 |
| distilled (pinned) | 0.0042 | +0.0032 | 0.0594 | 0.980 | 1.014 |
| distilled (frozen) | 0.0042 | +0.0033 | 0.0594 | 0.980 | 1.014 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.6369 -> 0.0676 | 0.502 | +0.01 / 1.00 | 17.3 | 25.1 | 0.958 | 0.995 |
| L9 | 0.8835 -> 0.0614 | 0.500 | +0.01 / 0.99 | 17.3 | 22.8 | 0.945 | 0.995 |
| L14 | 0.5051 -> 0.0491 | 0.498 | +0.00 / 1.00 | 18.3 | 25.4 | 1.037 | 1.052 |
