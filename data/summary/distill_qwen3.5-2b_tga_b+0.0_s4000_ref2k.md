# TGA Retrofit: Qwen/Qwen3.5-2B — `tga_b+0.0_s4000_ref2k`

Architecture: NoPE + pre-norm Q+K SiLU (triply gated, condition `S`), ICA absorbed into `W_q`/`W_k`. Basis `ica`, `b = +0.0`, `NorMuonH` + `NAdam` (`lr=0.05`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (1295.9s, 324.0 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.3552 | +0.3611 | 0.9272 | 0.002 | 0.002 |
| distilled (pinned) | 0.0136 | +0.0100 | 0.0882 | 1.157 | 1.257 |
| distilled (frozen) | 0.0136 | +0.0101 | 0.0882 | 1.157 | 1.257 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L3 | 0.8314 -> 0.1253 | 0.522 | +0.00 / 1.00 | 31.4 | 33.3 | 1.172 | 1.260 |
| L7 | 1.1259 -> 0.1415 | 0.508 | +0.01 / 0.98 | 31.2 | 35.7 | 1.165 | 1.249 |
| L11 | 0.9852 -> 0.0871 | 0.515 | +0.01 / 0.98 | 37.3 | 38.2 | 1.156 | 1.251 |
| L15 | 1.0258 -> 0.0743 | 0.524 | +0.01 / 0.99 | 35.4 | 37.4 | 1.135 | 1.261 |
| L19 | 0.9734 -> 0.0580 | 0.504 | +0.00 / 1.00 | 36.2 | 33.1 | 1.147 | 1.257 |
| L23 | 0.6212 -> 0.0429 | 0.507 | -0.00 / 1.00 | 31.7 | 34.5 | 1.165 | 1.263 |
