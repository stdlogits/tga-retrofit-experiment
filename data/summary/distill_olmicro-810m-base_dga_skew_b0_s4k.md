# DGA Retrofit: allenai/olmicro-810m-base — `dga_skew_b0_s4k`

Architecture: NoPE + pre-norm key SiLU (doubly gated, condition `s`), ICA absorbed into `W_q`/`W_k`. Basis `skew-ica`, `b = +0.0`, `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (123.2s, 30.8 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0958 | +0.0888 | 0.7212 | 0.002 | 0.002 |
| distilled (pinned) | 0.0027 | +0.0025 | 0.0423 | 0.885 | 0.955 |
| distilled (frozen) | 0.0027 | +0.0024 | 0.0423 | 0.885 | 0.955 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.6848 -> 0.0462 | 0.500 | +0.01 / 1.00 | 16.0 | 24.7 | 0.871 | 0.951 |
| L9 | 0.9615 -> 0.0438 | 0.492 | +0.00 / 0.99 | 16.5 | 18.7 | 0.857 | 0.949 |
| L14 | 0.5173 -> 0.0368 | 0.486 | -0.01 / 1.00 | 17.4 | 25.3 | 0.927 | 0.965 |
