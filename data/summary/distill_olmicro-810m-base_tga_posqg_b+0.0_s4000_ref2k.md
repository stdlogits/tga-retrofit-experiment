# TGA Retrofit: allenai/olmicro-810m-base — `tga_posqg_b+0.0_s4000_ref2k`

Architecture: NoPE + pre-norm Q+K SiLU (triply gated, condition `S`), `q_gain > 0`, ICA absorbed into `W_q`/`W_k`. Basis `ica`, `b = +0.0`, `NorMuonH` + `NAdam` (`lr=0.05`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (120.5s, 30.1 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0578 | +0.0552 | 0.9777 | 0.002 | 0.002 |
| distilled (pinned) | 0.0079 | +0.0066 | 0.0993 | 1.093 | 1.184 |
| distilled (frozen) | 0.0079 | +0.0069 | 0.0993 | 1.093 | 1.184 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.7459 -> 0.1048 | 0.513 | +0.02 / 1.00 | 18.5 | 18.2 | 1.074 | 1.160 |
| L9 | 1.2387 -> 0.1078 | 0.513 | +0.02 / 0.99 | 17.9 | 18.8 | 1.091 | 1.188 |
| L14 | 0.9484 -> 0.0852 | 0.505 | +0.01 / 1.00 | 18.9 | 16.9 | 1.115 | 1.203 |
