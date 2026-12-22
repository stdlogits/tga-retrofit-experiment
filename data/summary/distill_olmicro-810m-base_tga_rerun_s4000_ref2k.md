# TGA Retrofit: allenai/olmicro-810m-base — `tga_rerun_s4000_ref2k`

Canonical TGA (NoPE + unpinned pre-norm Q SiLU with `q_gain > 0` + pinned pre-norm K SiLU, ICA absorbed into `W_q`/`W_k`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (55.2s, 13.8 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0907 | +0.0896 | 0.8747 | 0.000 | 0.000 |
| distilled (pinned) | 0.0042 | +0.0039 | 0.0599 | 0.963 | 1.072 |
| distilled (frozen) | 0.0042 | +0.0038 | 0.0600 | 0.963 | 1.072 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.8523 -> 0.0679 | 0.502 | +0.01 / 1.00 | 17.0 | 24.8 | 0.945 | 1.056 |
| L9 | 1.0740 -> 0.0623 | 0.500 | +0.01 / 0.99 | 17.2 | 23.3 | 0.941 | 1.064 |
| L14 | 0.6978 -> 0.0497 | 0.500 | +0.00 / 1.00 | 18.1 | 24.9 | 1.003 | 1.095 |
