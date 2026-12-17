# DGA Retrofit: allenai/olmicro-810m-base — `dga_ica_b0_s4k`

Architecture: NoPE + pre-norm key SiLU (doubly gated, condition `s`), ICA absorbed into `W_q`/`W_k`. Basis `ica`, `b = +0.0`, `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (125.7s, 31.4 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.0945 | +0.0889 | 0.8078 | 0.002 | 0.002 |
| distilled (pinned) | 0.0027 | +0.0025 | 0.0424 | 0.915 | 0.987 |
| distilled (frozen) | 0.0027 | +0.0026 | 0.0424 | 0.915 | 0.987 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.7501 -> 0.0465 | 0.498 | +0.01 / 1.00 | 15.8 | 24.3 | 0.905 | 0.981 |
| L9 | 1.1026 -> 0.0438 | 0.491 | +0.00 / 0.99 | 16.3 | 19.9 | 0.883 | 0.973 |
| L14 | 0.5706 -> 0.0367 | 0.487 | -0.01 / 1.00 | 17.3 | 26.1 | 0.958 | 1.006 |
