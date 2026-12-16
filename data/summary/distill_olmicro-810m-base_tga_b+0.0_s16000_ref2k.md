# TGA Retrofit: allenai/olmicro-810m-base — `tga_b+0.0_s16000_ref2k`

Architecture: NoPE + pre-norm Q+K SiLU (triply gated, condition `S`), ICA absorbed into `W_q`/`W_k`. Basis `ica`, `b = +0.0`, `NorMuonH` + `NAdam` (`lr=0.05`, WSD+rsqrt `ref=2000`, `flat=1500`), `16000` local steps × batch `16` (475.2s, 29.7 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0578 | +0.0552 | 0.9777 | 0.002 | 0.002 |
| distilled (pinned) | 0.0075 | +0.0071 | 0.0923 | 1.190 | 1.258 |
| distilled (frozen) | 0.0075 | +0.0069 | 0.0923 | 1.190 | 1.258 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.7459 -> 0.0992 | 0.519 | +0.02 / 1.00 | 19.4 | 19.4 | 1.168 | 1.231 |
| L9 | 1.2387 -> 0.1004 | 0.524 | +0.02 / 0.99 | 19.0 | 20.8 | 1.187 | 1.264 |
| L14 | 0.9484 -> 0.0774 | 0.509 | +0.01 / 0.99 | 20.0 | 19.7 | 1.215 | 1.279 |
