# DGA Retrofit: allenai/olmicro-810m-base — `dga_skewjoint_b0_s4k`

Architecture: NoPE + pre-norm key SiLU (doubly gated, condition `s`), ICA absorbed into `W_q`/`W_k`. Basis `skew-joint-ica`, `b = +0.0`, `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (120.6s, 30.1 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.1150 | +0.1082 | 0.6943 | 0.002 | 0.002 |
| distilled (pinned) | 0.0026 | +0.0018 | 0.0421 | 0.918 | 0.944 |
| distilled (frozen) | 0.0026 | +0.0019 | 0.0421 | 0.918 | 0.944 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.7155 -> 0.0465 | 0.497 | +0.01 / 1.00 | 16.3 | 25.2 | 0.905 | 0.935 |
| L9 | 0.8633 -> 0.0432 | 0.494 | +0.00 / 1.00 | 16.4 | 20.5 | 0.881 | 0.925 |
| L14 | 0.5040 -> 0.0364 | 0.486 | -0.01 / 1.00 | 17.5 | 26.1 | 0.967 | 0.971 |
