# DGA Retrofit: allenai/olmicro-810m-base — `r2_s32k_ref2k_lr5e2_rsqrt`

Architecture: NoPE + pre-norm key SiLU (condition `s`), ICA absorbed into `W_q`/`W_k`. Basis `ica` (`post_norm`), `b = +1.0`, pin `True`, `normuonh` (`lr=0.05`, `wsd`, rsqrt(ref=2000, flat=1500), clip=0), `32000` local steps × batch `16` (923.5s, 28.9 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.1116 | +0.1098 | 1.1142 | 0.002 | 0.002 |
| distilled (pinned) | 0.0068 | +0.0065 | 0.0972 | 1.184 | 1.283 |
| distilled (frozen) | 0.0068 | +0.0065 | 0.0971 | 1.184 | 1.283 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 1.0058 -> 0.1056 | 0.134 | -0.00 / 1.01 | 41.3 | 25.5 | 1.187 | 1.283 |
| L9 | 1.4645 -> 0.1026 | 0.132 | -0.01 / 1.00 | 42.9 | 21.6 | 1.197 | 1.295 |
| L14 | 0.8723 -> 0.0833 | 0.144 | -0.00 / 1.00 | 39.6 | 24.6 | 1.168 | 1.271 |
