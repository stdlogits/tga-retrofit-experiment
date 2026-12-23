# sTGA Retrofit: allenai/olmicro-810m-base — `stga_relu_qkica_pinq_sink_s4000`

sTGA / condition DB (NoPE + pre-norm Q/K `relu` + Hyperball `B_h`, `pin_q=True`, `b_sink=True`, init=`qk-ica`). `NorMuonH` + `NAdam` (`lr=0.03`, WSD+rsqrt `ref=2000`, `flat=1500`), `4000` local steps × batch `16` (61.0s, 15.3 ms/step).

## Summary

| stage | e2e KL | e2e Δloss | mean layer KL | ‖ΔWq‖/‖Wq‖ | ‖ΔWk‖/‖Wk‖ |
|---|---:|---:|---:|---:|---:|
| untrained (init) | 0.1328 | +0.1297 | 1.0380 | 0.000 | 0.000 |
| distilled (pinned) | 0.0061 | +0.0064 | 0.0739 | 1.182 | 1.157 |
| distilled (frozen) | 0.0061 | +0.0067 | 0.0740 | 1.182 | 1.157 |

## Per-layer metrics (frozen exported model)

| layer | init KL -> final KL | pass rate | z mean / std | key PR | work PR | ‖ΔWq‖ | ‖ΔWk‖ |
|---|---:|---:|---:|---:|---:|---:|---:|
| L4 | 1.1048 -> 0.0836 | 0.517 | +0.01 / 1.00 | 19.7 | 26.4 | 1.160 | 1.132 |
| L9 | 1.1850 -> 0.0808 | 0.522 | +0.01 / 0.99 | 20.5 | 25.6 | 1.175 | 1.161 |
| L14 | 0.8243 -> 0.0574 | 0.504 | -0.00 / 1.00 | 21.3 | 26.6 | 1.210 | 1.177 |
