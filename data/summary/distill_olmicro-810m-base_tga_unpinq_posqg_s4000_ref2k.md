# TGA Retrofit: allenai/olmicro-810m-base — `tga_unpinq_posqg_s4000_ref2k`

Architecture: NoPE + pre-norm Q+K SiLU (triply gated, condition `S`, unpinned Q), `q_gain > 0`, ICA absorbed into `W_q`/`W_k`. Basis `ica`, `b = +0.0`, `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (119.1s, 29.8 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0873 | +0.0835 | 0.8996 | 0.002 | 0.002 |
| distilled (pinned) | 0.0043 | +0.0040 | 0.0601 | 0.961 | 1.072 |
| distilled (frozen) | 0.0043 | +0.0037 | 0.0601 | 0.961 | 1.072 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.8671 -> 0.0680 | 0.502 | +0.01 / 1.00 | 16.9 | 24.8 | 0.944 | 1.059 |
| L9 | 1.1380 -> 0.0627 | 0.499 | +0.01 / 0.99 | 17.2 | 23.0 | 0.939 | 1.061 |
| L14 | 0.6935 -> 0.0497 | 0.500 | +0.00 / 1.00 | 18.1 | 24.7 | 0.999 | 1.096 |
