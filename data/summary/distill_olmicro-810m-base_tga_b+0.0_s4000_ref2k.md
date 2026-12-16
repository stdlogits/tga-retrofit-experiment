# TGA Retrofit: allenai/olmicro-810m-base — `tga_b+0.0_s4000_ref2k`

Architecture: NoPE + pre-norm Q+K SiLU (triply gated, condition `S`), ICA absorbed into `W_q`/`W_k`. Basis `ica`, `b = +0.0`, `NorMuonH` + `NAdam` (`lr=0.05`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (121.8s, 30.5 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0578 | +0.0552 | 0.9777 | 0.002 | 0.002 |
| distilled (pinned) | 0.0079 | +0.0071 | 0.0977 | 1.099 | 1.187 |
| distilled (frozen) | 0.0079 | +0.0070 | 0.0977 | 1.099 | 1.187 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.7459 -> 0.1039 | 0.514 | +0.02 / 1.00 | 18.5 | 18.4 | 1.077 | 1.162 |
| L9 | 1.2387 -> 0.1062 | 0.516 | +0.02 / 0.99 | 18.0 | 20.1 | 1.095 | 1.193 |
| L14 | 0.9484 -> 0.0829 | 0.505 | +0.01 / 1.00 | 18.9 | 18.5 | 1.124 | 1.207 |
