# DGA Retrofit: allenai/olmicro-810m-base — `dga_joint_b0_s4k`

Architecture: NoPE + pre-norm key SiLU (doubly gated, condition `s`), ICA absorbed into `W_q`/`W_k`. Basis `joint-ica`, `b = +0.0`, `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (120.5s, 30.1 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.1201 | +0.1144 | 0.7772 | 0.002 | 0.002 |
| distilled (pinned) | 0.0027 | +0.0029 | 0.0424 | 0.943 | 0.951 |
| distilled (frozen) | 0.0027 | +0.0026 | 0.0424 | 0.943 | 0.951 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.8216 -> 0.0468 | 0.496 | +0.01 / 1.00 | 16.1 | 24.8 | 0.941 | 0.958 |
| L9 | 1.0056 -> 0.0437 | 0.489 | +0.00 / 0.99 | 16.5 | 19.9 | 0.906 | 0.926 |
| L14 | 0.5045 -> 0.0368 | 0.485 | -0.01 / 1.00 | 17.5 | 25.9 | 0.981 | 0.968 |
