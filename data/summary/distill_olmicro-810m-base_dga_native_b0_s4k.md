# DGA Retrofit: allenai/olmicro-810m-base — `dga_native_b0_s4k`

Architecture: NoPE + pre-norm key SiLU (doubly gated, condition `s`), ICA absorbed into `W_q`/`W_k`. Basis `native`, `b = +0.0`, `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (121.1s, 30.3 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0700 | +0.0660 | 0.7011 | 0.002 | 0.002 |
| distilled (pinned) | 0.0027 | +0.0023 | 0.0429 | 1.047 | 1.035 |
| distilled (frozen) | 0.0027 | +0.0022 | 0.0429 | 1.047 | 1.035 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.7772 -> 0.0473 | 0.500 | +0.01 / 1.00 | 17.4 | 26.5 | 1.057 | 1.055 |
| L9 | 0.9226 -> 0.0448 | 0.491 | +0.00 / 0.99 | 17.8 | 21.0 | 1.032 | 1.028 |
| L14 | 0.4034 -> 0.0367 | 0.486 | -0.01 / 1.00 | 18.5 | 27.0 | 1.051 | 1.022 |
