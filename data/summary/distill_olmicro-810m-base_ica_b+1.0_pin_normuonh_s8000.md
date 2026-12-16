# DGA Retrofit: allenai/olmicro-810m-base — `ica_b+1.0_pin_normuonh_s8000`

Architecture: NoPE + pre-norm key SiLU (condition `s`), ICA absorbed into `W_q`/`W_k`. Basis `ica` (`post_norm`), `b = +1.0`, pin `True`, `normuonh` (`lr=0.03`, `wsd`), `8000` local steps × batch `8` (682.5s, 85.3 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.1081 | +0.1040 | 1.0999 | 0.002 | 0.002 |
| distilled (pinned) | 0.0076 | +0.0066 | 0.1079 | 1.058 | 1.196 |
| distilled (frozen) | 0.0075 | +0.0065 | 0.1079 | 1.058 | 1.196 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 0.9780 -> 0.1165 | 0.145 | +0.00 / 1.01 | 33.6 | 23.0 | 1.063 | 1.198 |
| L9 | 1.4520 -> 0.1141 | 0.143 | -0.01 / 1.01 | 35.6 | 19.7 | 1.061 | 1.203 |
| L14 | 0.8698 -> 0.0930 | 0.150 | -0.00 / 1.01 | 33.8 | 23.1 | 1.050 | 1.187 |
