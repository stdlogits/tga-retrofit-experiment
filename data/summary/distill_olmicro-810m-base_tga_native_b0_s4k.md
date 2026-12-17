# TGA Retrofit: allenai/olmicro-810m-base — `tga_native_b0_s4k`

Architecture: NoPE + pre-norm Q+K SiLU (triply gated, condition `S`, unpinned Q, `q_gain > 0`), ICA absorbed into `W_q`/`W_k`. Basis `native`, `b = +0.0`, `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (118.7s, 29.7 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.1171 | +0.1113 | 1.0836 | 0.002 | 0.002 |
| distilled (pinned) | 0.0043 | +0.0035 | 0.0608 | 1.100 | 1.091 |
| distilled (frozen) | 0.0043 | +0.0035 | 0.0608 | 1.100 | 1.091 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 1.4691 -> 0.0689 | 0.505 | +0.01 / 1.00 | 18.4 | 26.9 | 1.107 | 1.103 |
| L9 | 1.1197 -> 0.0632 | 0.501 | +0.01 / 0.99 | 18.5 | 23.7 | 1.088 | 1.088 |
| L14 | 0.6622 -> 0.0503 | 0.499 | +0.00 / 1.00 | 19.1 | 26.4 | 1.104 | 1.083 |
