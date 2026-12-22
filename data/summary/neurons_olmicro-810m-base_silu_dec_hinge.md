# The pole split as neurons: allenai/olmicro-810m-base

32 held-out documents, 512 tokens; 256 neurons per head (the `+` poles, then the `−`). A neuron is live if it fires on more than 0.001 of tokens.

## Fidelity

| run | decoder | λ | final layer KL (frozen) | e2e KL | e2e Δloss |
|---|---|---:|---:|---:|---:|
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | learned | 3 | 0.2106 | 0.0148 | +0.0162 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | learned | 30 | 0.3436 | 0.0265 | +0.0257 |
| `split_silu_rate3_s4000_ref2k` | fixed | 3 | 0.0140 | 0.0010 | +0.0004 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | learned | 1 | 0.0234 | 0.0014 | +0.0015 |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | learned | 3 | 0.0386 | 0.0021 | +0.0017 |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | learned | 10 | 0.0389 | 0.0027 | +0.0020 |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | learned | 30 | 0.0190 | 0.0016 | +0.0011 |

## Sparsity

Per side and head: neurons firing per token (of 256), the neurons carrying 90% of a token's written mass (over tokens where any fires), the share of tokens where none fires (silent), the mean rate, the dead share, first-token neurons per head (silent past `skip`, firing at the first position: not counted as dead), and the share of the side's neuron work in its top 3% of neurons; then dense neurons (rate over 50%) as a share of live ones and the share of the side's work they carry. Rates and work count positions past `skip`.

| run | layer | side | firing per token | carry 90% | silent | mean rate | dead | first-token per head | work in top 3% | dense / live | dense work |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | q | 18.2 | 11.6 | 0.000 | 0.071 | 0.009 | 0.0 | 0.338 | 0.01 | 0.19 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | k | 24.6 | 15.1 | 0.000 | 0.096 | 0.000 | 0.2 | 0.282 | 0.04 | 0.30 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | q | 19.6 | 12.5 | 0.000 | 0.076 | 0.008 | 0.0 | 0.479 | 0.01 | 0.34 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | k | 25.2 | 15.4 | 0.000 | 0.098 | 0.000 | 0.5 | 0.396 | 0.04 | 0.35 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | q | 17.1 | 10.9 | 0.000 | 0.067 | 0.049 | 0.0 | 0.420 | 0.01 | 0.26 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | k | 23.8 | 14.3 | 0.000 | 0.093 | 0.001 | 0.5 | 0.302 | 0.03 | 0.29 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | q | 11.2 | 7.5 | 0.000 | 0.044 | 0.041 | 0.0 | 0.145 | 0.00 | 0.00 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | k | 14.6 | 9.4 | 0.000 | 0.057 | 0.000 | 0.1 | 0.109 | 0.00 | 0.00 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | q | 10.2 | 6.9 | 0.000 | 0.040 | 0.163 | 0.0 | 0.105 | 0.00 | 0.00 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | k | 14.5 | 9.4 | 0.000 | 0.057 | 0.000 | 0.2 | 0.215 | 0.00 | 0.00 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | q | 10.2 | 6.9 | 0.000 | 0.040 | 0.105 | 0.0 | 0.120 | 0.00 | 0.00 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | k | 14.7 | 9.5 | 0.000 | 0.058 | 0.000 | 0.0 | 0.107 | 0.00 | 0.00 |
| `split_silu_rate3_s4000_ref2k` | L4 | q | 0.6 | 164.6 | 0.000 | 0.002 | 0.993 | 0.3 | 0.101 | 0.42 | 0.00 |
| `split_silu_rate3_s4000_ref2k` | L4 | k | 0.7 | 178.2 | 0.000 | 0.003 | 0.921 | 0.4 | 0.102 | 0.01 | 0.01 |
| `split_silu_rate3_s4000_ref2k` | L9 | q | 0.4 | 181.9 | 0.000 | 0.002 | 0.995 | 0.0 | 0.102 | 0.35 | 0.00 |
| `split_silu_rate3_s4000_ref2k` | L9 | k | 0.1 | 175.0 | 0.000 | 0.000 | 0.920 | 0.5 | 0.140 | 0.00 | 0.00 |
| `split_silu_rate3_s4000_ref2k` | L14 | q | 0.5 | 178.7 | 0.000 | 0.002 | 0.997 | 0.1 | 0.102 | 0.67 | 0.00 |
| `split_silu_rate3_s4000_ref2k` | L14 | k | 0.3 | 176.3 | 0.000 | 0.001 | 0.999 | 0.0 | 0.124 | 1.00 | 0.02 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L4 | q | 9.1 | 191.4 | 0.000 | 0.035 | 0.091 | 0.0 | 0.110 | 0.00 | 0.02 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L4 | k | 30.2 | 183.3 | 0.000 | 0.118 | 0.004 | 0.0 | 0.145 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L9 | q | 8.9 | 199.9 | 0.000 | 0.035 | 0.009 | 0.1 | 0.103 | 0.00 | 0.01 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L9 | k | 26.8 | 183.8 | 0.000 | 0.105 | 0.001 | 0.2 | 0.215 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L14 | q | 8.3 | 196.6 | 0.000 | 0.033 | 0.063 | 0.0 | 0.097 | 0.00 | 0.02 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L14 | k | 27.6 | 188.4 | 0.000 | 0.108 | 0.043 | 0.0 | 0.162 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | q | 6.7 | 184.9 | 0.000 | 0.026 | 0.213 | 0.0 | 0.115 | 0.00 | 0.01 |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | k | 11.1 | 181.7 | 0.000 | 0.043 | 0.006 | 0.1 | 0.117 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | q | 7.8 | 198.3 | 0.000 | 0.030 | 0.035 | 0.1 | 0.096 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | k | 8.2 | 180.0 | 0.000 | 0.032 | 0.016 | 0.2 | 0.189 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | q | 6.5 | 194.0 | 0.000 | 0.025 | 0.114 | 0.0 | 0.088 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | k | 10.5 | 183.0 | 0.000 | 0.041 | 0.045 | 0.0 | 0.141 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L4 | q | 5.3 | 186.3 | 0.000 | 0.021 | 0.281 | 0.0 | 0.108 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L4 | k | 4.5 | 176.8 | 0.000 | 0.018 | 0.043 | 0.0 | 0.111 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L9 | q | 6.6 | 197.5 | 0.000 | 0.026 | 0.086 | 0.2 | 0.083 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L9 | k | 3.1 | 183.9 | 0.000 | 0.012 | 0.081 | 0.0 | 0.183 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L14 | q | 5.0 | 194.2 | 0.000 | 0.019 | 0.254 | 0.0 | 0.095 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L14 | k | 4.9 | 179.0 | 0.000 | 0.019 | 0.067 | 0.0 | 0.110 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | q | 2.8 | 188.4 | 0.000 | 0.011 | 0.525 | 0.0 | 0.093 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | k | 3.2 | 180.8 | 0.000 | 0.012 | 0.318 | 0.0 | 0.127 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | q | 4.9 | 198.6 | 0.000 | 0.019 | 0.214 | 0.1 | 0.077 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | k | 2.6 | 185.3 | 0.000 | 0.010 | 0.224 | 0.5 | 0.197 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | q | 1.2 | 190.5 | 0.000 | 0.005 | 0.667 | 0.0 | 0.090 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | k | 2.2 | 184.1 | 0.000 | 0.009 | 0.555 | 0.0 | 0.131 | 0.00 | 0.00 |

## Rates of live neurons

Quantiles of the live neurons' firing rates per side, the shares of live neurons firing on more than 7%, 10% and 50% of tokens, and the share of the side's work carried by live neurons firing on 10% or fewer.

| run | layer | side | p10 | p50 | p90 | max | > 7% | > 10% | > 50% | work ≤ 10% |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | q | 0.043 | 0.056 | 0.069 | 1.000 | 0.09 | 0.05 | 0.01 | 0.62 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | k | 0.050 | 0.061 | 0.085 | 1.000 | 0.17 | 0.09 | 0.04 | 0.56 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | q | 0.045 | 0.056 | 0.069 | 1.000 | 0.09 | 0.06 | 0.01 | 0.42 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | k | 0.050 | 0.060 | 0.101 | 1.000 | 0.17 | 0.10 | 0.04 | 0.42 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | q | 0.039 | 0.056 | 0.073 | 0.999 | 0.12 | 0.05 | 0.01 | 0.55 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | k | 0.046 | 0.061 | 0.106 | 1.000 | 0.23 | 0.11 | 0.03 | 0.50 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | q | 0.032 | 0.047 | 0.057 | 0.068 | 0.00 | 0.00 | 0.00 | 1.00 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | k | 0.046 | 0.058 | 0.067 | 0.091 | 0.05 | 0.00 | 0.00 | 1.00 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | q | 0.036 | 0.048 | 0.059 | 0.072 | 0.00 | 0.00 | 0.00 | 1.00 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | k | 0.046 | 0.058 | 0.067 | 0.087 | 0.04 | 0.00 | 0.00 | 0.92 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | q | 0.028 | 0.046 | 0.058 | 0.082 | 0.00 | 0.00 | 0.00 | 1.00 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | k | 0.045 | 0.058 | 0.069 | 0.102 | 0.08 | 0.00 | 0.00 | 1.00 |
| `split_silu_rate3_s4000_ref2k` | L4 | q | 0.001 | 0.001 | 1.000 | 1.000 | 0.42 | 0.42 | 0.42 | 0.01 |
| `split_silu_rate3_s4000_ref2k` | L4 | k | 0.001 | 0.005 | 0.097 | 1.000 | 0.16 | 0.09 | 0.01 | 0.07 |
| `split_silu_rate3_s4000_ref2k` | L9 | q | 0.001 | 0.001 | 1.000 | 1.000 | 0.35 | 0.35 | 0.35 | 0.00 |
| `split_silu_rate3_s4000_ref2k` | L9 | k | 0.001 | 0.003 | 0.011 | 0.071 | 0.01 | 0.00 | 0.00 | 0.08 |
| `split_silu_rate3_s4000_ref2k` | L14 | q | 0.001 | 1.000 | 1.000 | 1.000 | 0.67 | 0.67 | 0.67 | 0.00 |
| `split_silu_rate3_s4000_ref2k` | L14 | k | 1.000 | 1.000 | 1.000 | 1.000 | 1.00 | 1.00 | 1.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L4 | q | 0.025 | 0.034 | 0.043 | 1.000 | 0.01 | 0.01 | 0.00 | 0.87 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L4 | k | 0.014 | 0.107 | 0.245 | 0.529 | 0.60 | 0.53 | 0.00 | 0.33 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L9 | q | 0.025 | 0.035 | 0.045 | 1.000 | 0.00 | 0.00 | 0.00 | 0.94 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L9 | k | 0.008 | 0.089 | 0.229 | 0.460 | 0.53 | 0.48 | 0.00 | 0.48 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L14 | q | 0.022 | 0.031 | 0.043 | 0.804 | 0.01 | 0.01 | 0.00 | 0.88 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L14 | k | 0.018 | 0.104 | 0.225 | 0.542 | 0.59 | 0.52 | 0.00 | 0.29 |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | q | 0.024 | 0.033 | 0.041 | 1.000 | 0.00 | 0.00 | 0.00 | 0.76 |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | k | 0.005 | 0.021 | 0.145 | 0.290 | 0.18 | 0.15 | 0.00 | 0.73 |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | q | 0.022 | 0.032 | 0.041 | 0.055 | 0.00 | 0.00 | 0.00 | 0.93 |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | k | 0.002 | 0.016 | 0.093 | 0.343 | 0.12 | 0.09 | 0.00 | 0.79 |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | q | 0.019 | 0.028 | 0.039 | 0.062 | 0.00 | 0.00 | 0.00 | 0.85 |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | k | 0.007 | 0.027 | 0.111 | 0.339 | 0.16 | 0.12 | 0.00 | 0.73 |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L4 | q | 0.018 | 0.030 | 0.039 | 0.062 | 0.00 | 0.00 | 0.00 | 0.64 |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L4 | k | 0.003 | 0.014 | 0.042 | 0.081 | 0.00 | 0.00 | 0.00 | 0.91 |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L9 | q | 0.018 | 0.029 | 0.038 | 0.051 | 0.00 | 0.00 | 0.00 | 0.88 |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L9 | k | 0.002 | 0.010 | 0.029 | 0.071 | 0.00 | 0.00 | 0.00 | 0.85 |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L14 | q | 0.016 | 0.026 | 0.036 | 0.055 | 0.00 | 0.00 | 0.00 | 0.64 |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L14 | k | 0.004 | 0.016 | 0.044 | 0.072 | 0.00 | 0.00 | 0.00 | 0.87 |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | q | 0.010 | 0.024 | 0.034 | 0.057 | 0.00 | 0.00 | 0.00 | 0.31 |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | k | 0.002 | 0.013 | 0.045 | 0.072 | 0.00 | 0.00 | 0.00 | 0.43 |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | q | 0.013 | 0.025 | 0.034 | 0.052 | 0.00 | 0.00 | 0.00 | 0.74 |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | k | 0.002 | 0.008 | 0.036 | 0.067 | 0.00 | 0.00 | 0.00 | 0.55 |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | q | 0.004 | 0.013 | 0.025 | 0.051 | 0.00 | 0.00 | 0.00 | 0.19 |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | k | 0.003 | 0.015 | 0.042 | 0.087 | 0.00 | 0.00 | 0.00 | 0.24 |

## Shared directions

Siblings write within cos 0.5 of a neuron's direction in its head; a signed axis's writers write within cos 0.5 of `±e_c`, and the axis fires where any of them does. Per side: the share of live neurons with a live sibling; dense axes per head (firing on more than half of tokens); and, over dense axes, the median count of live writers, the median of the busiest writer's rate, and the median of the axis's rate over the sum of its writers' rates (1 when the writers never fire together).

| run | layer | side | live with a sibling | dense axes per head | writers per dense axis | busiest writer's rate | axis rate / summed rates |
|---|---|---|---:|---:|---:|---:|---:|
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | q | 0.04 | 1.8 | 1.00 | 0.89 | 1.00 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | k | 0.03 | 6.2 | 1.00 | 0.69 | 1.00 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | q | 0.05 | 2.6 | 1.00 | 0.63 | 1.00 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | k | 0.03 | 8.5 | 1.00 | 0.67 | 1.00 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | q | 0.04 | 2.1 | 1.00 | 0.80 | 1.00 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | k | 0.04 | 5.4 | 1.00 | 0.62 | 1.00 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | q | 0.10 | 0.0 | — | — | — |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | k | 0.08 | 0.0 | — | — | — |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | q | 0.20 | 0.2 | 18.00 | 0.07 | 0.58 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | k | 0.13 | 0.0 | — | — | — |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | q | 0.15 | 0.1 | 20.00 | 0.06 | 0.59 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | k | 0.12 | 0.0 | — | — | — |
| `split_silu_rate3_s4000_ref2k` | L4 | q | 0.00 | 0.6 | 1.00 | 1.00 | 1.00 |
| `split_silu_rate3_s4000_ref2k` | L4 | k | 0.00 | 0.2 | 1.00 | 0.51 | 1.00 |
| `split_silu_rate3_s4000_ref2k` | L9 | q | 0.00 | 0.4 | 1.00 | 1.00 | 1.00 |
| `split_silu_rate3_s4000_ref2k` | L9 | k | 0.00 | 0.0 | — | — | — |
| `split_silu_rate3_s4000_ref2k` | L14 | q | 0.00 | 0.5 | 1.00 | 1.00 | 1.00 |
| `split_silu_rate3_s4000_ref2k` | L14 | k | 0.00 | 0.2 | 1.00 | 1.00 | 1.00 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L4 | q | 0.00 | 0.6 | 1.00 | 0.54 | 1.00 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L4 | k | 0.01 | 0.2 | 1.00 | 0.53 | 0.84 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L9 | q | 0.00 | 0.1 | 1.00 | 1.00 | 1.00 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L9 | k | 0.01 | 0.0 | — | — | — |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L14 | q | 0.01 | 0.6 | 1.00 | 0.67 | 1.00 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L14 | k | 0.03 | 0.1 | 1.00 | 0.54 | 1.00 |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | q | 0.01 | 0.1 | 1.00 | 1.00 | 1.00 |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | k | 0.03 | 0.0 | — | — | — |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | q | 0.01 | 0.0 | — | — | — |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | k | 0.02 | 0.0 | — | — | — |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | q | 0.01 | 0.0 | — | — | — |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | k | 0.04 | 0.0 | — | — | — |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L4 | q | 0.03 | 0.0 | — | — | — |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L4 | k | 0.08 | 0.0 | — | — | — |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L9 | q | 0.03 | 0.0 | — | — | — |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L9 | k | 0.05 | 0.0 | — | — | — |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L14 | q | 0.02 | 0.0 | — | — | — |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L14 | k | 0.08 | 0.0 | — | — | — |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | q | 0.02 | 0.0 | — | — | — |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | k | 0.05 | 0.0 | — | — | — |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | q | 0.01 | 0.0 | — | — | — |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | k | 0.09 | 0.0 | — | — | — |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | q | 0.05 | 0.0 | — | — | — |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | k | 0.12 | 0.0 | — | — | — |

## Negative lobes

SiLU runs: each pole side's share of its |act| mass from pre-activations at or below the threshold (the lobe, which the rate never counts), and the layer's attention KL with its own act and with ReLU in its place (the lobes cut, nothing retrained), over 16 documents.

| run | layer | lobe share q+ / k+ / q− / k− | layer KL | layer KL, lobes cut |
|---|---|---|---:|---:|
| `split_silu_rate3_s4000_ref2k` | L4 | 0.94 / 0.97 / 0.97 / 1.00 | 0.0158 | 1.944 |
| `split_silu_rate3_s4000_ref2k` | L9 | 0.99 / 1.00 / 0.99 / 1.00 | 0.0191 | 1.868 |
| `split_silu_rate3_s4000_ref2k` | L14 | 0.99 / 1.00 / 0.93 / 0.95 | 0.0054 | 1.610 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L4 | 0.90 / 0.73 / 0.85 / 0.86 | 0.0243 | 1.528 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L9 | 0.97 / 0.73 / 0.99 / 0.86 | 0.0230 | 2.174 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L14 | 0.91 / 0.78 / 0.96 / 0.85 | 0.0221 | 1.377 |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | 0.96 / 0.91 / 0.94 / 0.96 | 0.0432 | 1.900 |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | 0.99 / 0.93 / 0.99 / 0.97 | 0.0357 | 2.556 |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | 0.98 / 0.93 / 0.99 / 0.96 | 0.0360 | 1.796 |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L4 | 0.98 / 0.98 / 0.99 / 0.99 | 0.0478 | 2.460 |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L9 | 0.99 / 0.99 / 0.99 / 0.99 | 0.0323 | 3.050 |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L14 | 0.99 / 0.98 / 0.99 / 0.99 | 0.0357 | 2.182 |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | 0.99 / 0.98 / 1.00 / 0.99 | 0.0220 | 3.078 |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | 0.99 / 0.99 / 0.99 / 0.99 | 0.0228 | 3.305 |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | 1.00 / 0.99 / 1.00 / 0.99 | 0.0114 | 2.041 |

## The constant part

Each head's mean pre-norm write over tokens past `skip` (16 documents): its share of the write's mean square, the live neurons writing within cos 0.5 of it, the rate at which any of them fires, and the busiest one's rate. Medians over heads.

| run | layer | side | constant share | its writers | any writer fires | busiest writer |
|---|---|---|---:|---:|---:|---:|
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | q | 0.33 | 2 | 1.00 | 0.95 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | k | 0.38 | 2 | 1.00 | 1.00 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | q | 0.50 | 2 | 1.00 | 1.00 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | k | 0.39 | 2 | 1.00 | 0.93 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | q | 0.31 | 2 | 1.00 | 0.91 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | k | 0.42 | 1 | 1.00 | 1.00 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | q | 0.16 | 10 | 0.48 | 0.07 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | k | 0.17 | 13 | 0.57 | 0.07 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | q | 0.27 | 30 | 0.87 | 0.07 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | k | 0.15 | 17 | 0.72 | 0.07 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | q | 0.19 | 13 | 0.48 | 0.07 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | k | 0.19 | 23 | 0.75 | 0.07 |
| `split_silu_rate3_s4000_ref2k` | L4 | q | 0.73 | 1 | 1.00 | 1.00 |
| `split_silu_rate3_s4000_ref2k` | L4 | k | 0.21 | 0 | 0.00 | 0.00 |
| `split_silu_rate3_s4000_ref2k` | L9 | q | 0.51 | 0 | 0.00 | 0.00 |
| `split_silu_rate3_s4000_ref2k` | L9 | k | 0.19 | 0 | 0.00 | 0.00 |
| `split_silu_rate3_s4000_ref2k` | L14 | q | 0.46 | 0 | 0.00 | 0.00 |
| `split_silu_rate3_s4000_ref2k` | L14 | k | 0.25 | 0 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L4 | q | 0.42 | 0 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L4 | k | 0.23 | 1 | 0.10 | 0.10 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L9 | q | 0.50 | 0 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L9 | k | 0.23 | 0 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L14 | q | 0.42 | 0 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L14 | k | 0.28 | 1 | 0.08 | 0.06 |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | q | 0.42 | 0 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | k | 0.20 | 1 | 0.05 | 0.05 |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | q | 0.52 | 0 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | k | 0.19 | 0 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | q | 0.45 | 1 | 0.03 | 0.03 |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | k | 0.27 | 0 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L4 | q | 0.44 | 0 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L4 | k | 0.15 | 0 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L9 | q | 0.51 | 0 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L9 | k | 0.20 | 0 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L14 | q | 0.47 | 1 | 0.04 | 0.03 |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L14 | k | 0.26 | 0 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | q | 0.48 | 0 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | k | 0.32 | 0 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | q | 0.52 | 0 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | k | 0.30 | 0 | 0.00 | 0.00 |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | q | 0.49 | 2 | 0.03 | 0.02 |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | k | 0.40 | 0 | 0.00 | 0.00 |

## The decoder

Over live neurons: cos of each write direction to its start (`±e_c`); the mirror cos of a channel's two neurons (1 at the start) where both live; and each neuron's largest |cos| with another neuron's direction in its head, apart from its mirror partner (0 for the fixed decoder). Medians, with the 90th percentile of the overlap.

| run | layer | side | cos to start | mirror cos (both live) | overlap med (p90) |
|---|---|---|---:|---:|---:|
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | q | 0.33 | 0.19 | 0.34 (0.46) |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | k | 0.43 | 0.22 | 0.32 (0.45) |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | q | 0.33 | 0.18 | 0.33 (0.46) |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | k | 0.39 | 0.18 | 0.34 (0.47) |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | q | 0.33 | 0.15 | 0.34 (0.47) |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | k | 0.43 | 0.23 | 0.34 (0.47) |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | q | 0.26 | 0.12 | 0.33 (0.50) |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | k | 0.31 | 0.14 | 0.34 (0.49) |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | q | 0.27 | 0.09 | 0.36 (0.62) |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | k | 0.28 | 0.12 | 0.35 (0.54) |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | q | 0.26 | 0.09 | 0.36 (0.55) |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | k | 0.32 | 0.13 | 0.33 (0.52) |
| `split_silu_rate3_s4000_ref2k` | L4 | q | 1.00 | — | 0.00 (0.00) |
| `split_silu_rate3_s4000_ref2k` | L4 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_silu_rate3_s4000_ref2k` | L9 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_silu_rate3_s4000_ref2k` | L9 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_silu_rate3_s4000_ref2k` | L14 | q | 1.00 | — | 0.00 (0.00) |
| `split_silu_rate3_s4000_ref2k` | L14 | k | 1.00 | — | 0.00 (0.00) |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L4 | q | 0.69 | 0.99 | 0.12 (0.21) |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L4 | k | 0.69 | 0.99 | 0.12 (0.30) |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L9 | q | 0.70 | 0.99 | 0.13 (0.21) |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L9 | k | 0.70 | 0.99 | 0.12 (0.28) |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L14 | q | 0.68 | 0.99 | 0.16 (0.29) |
| `split_silu_dec_hinge0.07_rate1_s4000_ref2k` | L14 | k | 0.72 | 0.99 | 0.13 (0.38) |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | q | 0.59 | 0.98 | 0.14 (0.25) |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | k | 0.59 | 0.97 | 0.20 (0.47) |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | q | 0.63 | 0.99 | 0.14 (0.23) |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | k | 0.61 | 0.98 | 0.18 (0.45) |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | q | 0.63 | 0.98 | 0.16 (0.31) |
| `split_silu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | k | 0.62 | 0.97 | 0.20 (0.52) |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L4 | q | 0.47 | 0.98 | 0.16 (0.36) |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L4 | k | 0.38 | 0.91 | 0.30 (0.91) |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L9 | q | 0.58 | 0.98 | 0.15 (0.28) |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L9 | k | 0.43 | 0.96 | 0.25 (0.96) |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L14 | q | 0.50 | 0.97 | 0.19 (0.50) |
| `split_silu_dec_hinge0.07_rate10_s4000_ref2k` | L14 | k | 0.46 | 0.94 | 0.27 (0.82) |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | q | 0.26 | 0.98 | 0.20 (0.82) |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | k | 0.20 | 0.96 | 0.30 (0.98) |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | q | 0.55 | 0.99 | 0.15 (0.29) |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | k | 0.27 | 0.74 | 0.46 (0.99) |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | q | 0.30 | 0.97 | 0.30 (0.95) |
| `split_silu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | k | 0.15 | 0.08 | 0.67 (0.98) |

## Pair cards: `split_silu_dec_hinge0.07_rate3_s4000_ref2k`

The query–key pairs with the most net work in each layer: the query neuron's top contexts, then the key neuron's. `±c` names the axis a neuron started on.

### L4: q−47 of Q12 → k−47 of KV6: 0.0% of the layer's pair work

rates q 0.972, k 0.042; cos to start q 0.31, k 0.45

- **query**
  - `+36.42`  of unknown cause" is a better term. ⟪1⟫.⏎
  - `+36.30`  20.⏎⏎Any advice? Would soy balance me⟪ out⟫?⏎
  - `+35.75` ⏎⏎In technical analysis, we may use confluence⟪ of⟫ direction
  - `+35.30`  to you some day.⏎Oh, but I,⟪ babe⟫,
  - `+35.23`  allow Youtube and users to create customized television-style channels⟪ of⟫ their
- **key**
  - `+1.05` 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫C
  - `+1.02`  Peak⏎⏎The Problem of Crimes Against Tourists⏎⏎⟪This⟫ guide
  - `+0.94`  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin
  - `+0.89`  'let's do it!' and then it happened⟪".⟫ 
  - `+0.85`  Pfeiffer, Ph.D., M.D.⏎⟪Our⟫ grateful

### L4: q−108 of Q8 → k+108 of KV4: 0.0% of the layer's pair work

rates q 0.000, k 0.048; cos to start q -0.79, k 0.88

- **query**
  - `-0.00`  players such as Speedway, Hess, Sunoco and⟪ Sus⟫ser
  - `-0.00`  the best know cocktails that use eggs are flips,⟪ s⟫ours
  - `-0.00`  forecasting methods to predict(say daily data-whether⟪ S⟫&P
  - `-0.00` a⏎⏎Almost Unknown⏎Dopamine excess⏎⟪Ser⟫ine
  - `-0.00` 1 is required for nuclear pore complex biogenesis in⟪ S⟫.
- **key**
  - `+1.39`  there a website to advise you when best to take⟪ si⟫ and
  - `+1.27` ementia paralytica: This is a form of⟪ sy⟫phil
  - `+1.24`  forecasting methods to predict(say daily data-whether⟪ S⟫&P
  - `+1.17`  players such as Speedway, Hess, Sunoco and⟪ Sus⟫ser
  - `+1.15` Would love a comment every so often <<⏎⏎Sh⟪ir⟫itsu

### L4: q−20 of Q8 → k+20 of KV4: 0.0% of the layer's pair work

rates q 0.000, k 0.032; cos to start q -0.32, k 0.43

- **query**
  - `-0.00`  ago!⏎⏎The Fiery Cross Reviews⏎⏎  •⟪ Tat⟫iana
  - `-0.00` www.spiderfinancial.com/support/documentation/numxl⟪/t⟫ips
  - `-0.00`  sophisticated menus, toys, etc.," says Darren⟪ Tr⟫ist
  - `-0.00` .⏎⏎A: You can go back historically when [⟪T⟫ul
  - `-0.00` Solar-Powered Tiny House⏎⏎Photo courtesy of Chris⟪ T⟫ack
- **key**
  - `+1.30`  Store Growth?⏎⏎⏎Angel Abcede, Senior Editor/T⟪ob⟫acco
  - `+1.14`  ago!⏎⏎The Fiery Cross Reviews⏎⏎  •⟪ Tat⟫iana
  - `+1.13` www.spiderfinancial.com/support/documentation/numxl⟪/t⟫ips
  - `+1.05` 44 23⏎  • Visitor Address⏎   ⟪ Th⟫orm
  - `+1.01`  sophisticated menus, toys, etc.," says Darren⟪ Tr⟫ist

### L9: q+12 of Q10 → k+106 of KV5: 0.0% of the layer's pair work

rates q 0.000, k 0.040; cos to start q 0.11, k 0.55

- **query**
  - `-0.21` ivard in the title role was a risk that⟪ paid⟫ off
  - `-0.22`  including in a recent (and a second not-so⟪-re⟫cent
  - `-0.22`  '13 at 12:42⏎never heard⟪ of⟫ the
  - `-0.23`  the Hockey Canada beat stop using that phrase "Canadian⟪ soil⟫"
  - `-0.23` 18, as the scientists wrote in the study.⏎⏎⟪Equ⟫ipped
- **key**
  - `+5.93`  fruitless investigative efforts (1). However, whether⟪ the⟫ sub
  - `+5.79`  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same
  - `+5.53`  research community and for biomedical applications.⏎⏎In⟪ the⟫ News
  - `+5.43`  I did more and more research to figure out how⟪ the⟫ different
  - `+5.36`  Leaf Logo encrusted across his sternum.⟪ The⟫ microscopic

### L9: q+0 of Q13 → k−58 of KV6: 0.0% of the layer's pair work

rates q 0.000, k 0.003; cos to start q 0.77, k 0.20

- **query**
  - first-token neuron: fires at position 0 only, mean activation 0.18
- **key**
  - `+0.41`  meals. The size and number, as well as⟪,⟫ symptoms
  - `+0.15` underkind whom the Canadian media will build up,⟪ then⟫ obsess
  - `+0.14` alive or dead)?⏎From a fan-girl point of⟪ view⟫,
  - `+0.13`  coli Cluster Evaluation⏎⏎Cite This Article⏎⏎⏎Highlight⟪ and⟫ copy
  - `+0.10`  our professional site⏎⏎Please enter a legal issue and⟪/or⟫ a

### L9: q+0 of Q13 → k+67 of KV6: 0.0% of the layer's pair work

rates q 0.000, k 0.007; cos to start q 0.77, k 0.01

- **query**
  - first-token neuron: fires at position 0 only, mean activation 0.18
- **key**
  - `+0.52`  of the flowers to identify lilies and orchids⟪.⏎⏎⏎⟫   
  - `+0.41` elle’ tale of first love is hard to resist⟪⏎⏎⟫Gab
  - `+0.33` 3201/eid1303.041085.⏎⟪APA⟫ Johnson
  - `+0.28`  wiki⏎Add New Page⏎⏎Ad blocker interference detected⟪!⏎⏎⏎⏎⟫Oh
  - `+0.23`  An amphipathic helix in Brl⟪1⟫ is

### L14: q+121 of Q1 → k+123 of KV0: 0.0% of the layer's pair work

rates q 0.000, k 0.232; cos to start q 0.64, k 0.31

- **query**
  - `-0.19` iral drugs⏎Platelets deficient in MAO (⟪mono⟫amine
  - `-0.20` iae. eLIFE. 43 pages.⏎⟪Ac⟫ademic
  - `-0.21`  planes and 6,500 soldiers. The US⟪ Fourth⟫ Naval
  - `-0.22`  These are classified as terrestrial. Lilies grow from⟪ f⟫les
  - `-0.22`  you refuse to read?⏎I'll never read the⟪ Lord⟫ of
- **key**
  - `+4.72` 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫C
  - `+4.53`  okay : Action, activity and the chance to play⟪⏎⏎⟫566
  - `+4.25` Site Menu ��⏎⏎Crimes Against Tourists⟪⏎⏎⟫Guide
  - `+4.14`  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin
  - `+3.85` ome dynamics and control of proteostasis⟪⏎⏎⟫Each

### L14: q+91 of Q6 → k+72 of KV3: 0.0% of the layer's pair work

rates q 0.000, k 0.240; cos to start q -0.19, k 0.54

- **query**
  - `-0.00`  from an "LAN IP Address" –  Matt⟪ Jun⟫ 
  - `-0.00`  is primeau, colton orr, ex⟪el⟫by
  - `-0.00`  you need, at what frequency.⏎⏎share¦im⟪prove⟫ this
  - `-0.00` !⏎⏎The Fiery Cross Reviews⏎⏎  • Tat⟪iana⟫⏎
  - `-0.00`  barbaric deviation of his philosophy.⏎⏎⏎anilkur⟪up⟫ said
- **key**
  - `+3.87`  to build a team that is meant for vintage-era⟪ hockey⟫.
  - `+3.69`  Problem of Crimes Against Tourists⏎⏎This guide addresses⟪ tourist⟫ crime
  - `+3.61`  done.⏎⏎⏎If we equate teaching and learning in⟪ HE⟫ to
  - `+3.44`  you? Probably you were under the influence of a⟪ Uran⟫us
  - `+3.38` . Everyone is living together at Fraser's Ridge.⟪ Jamie⟫ gets

### L14: q−20 of Q2 → k+122 of KV1: 0.0% of the layer's pair work

rates q 0.000, k 0.339; cos to start q -0.06, k 0.56

- **query**
  - `-0.00` : Reactions, Regulations and Compartmentalization⟪⏎⏎⟫Ac
  - `-0.00` /B12 deficiency⏎Sleep deprivation⏎Heavy metal toxicity⟪⏎⏎⟫Less
  - `-0.00` 211 Oct / Nov 2009⏎⏎Pin It⟪⏎⏎⟫FR
  - `-0.00` ⏎⏎Total Cost: $140⏎⏎Cubby inspiration⟪⏎⏎⟫One
  - `-0.00`  process of doing something, typically to achieve an aim⟪⏎⏎⟫1
- **key**
  - `+2.71` March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation
  - `+2.49`  mistakes. It turns out that this solar tiny house⟪ article⟫ is
  - `+2.47`  this ode to the human spirit unfolds in a Montreal⟪ choir⟫ room
  - `+2.38`  res- taurants have a reading program and a⟪ Meat⟫head
  - `+2.31`  time deciding what to do for her birthday. Our⟪ house⟫ is


## Pair cards: `split_silu_dec_hinge0.07_rate30_s4000_ref2k`

The query–key pairs with the most net work in each layer: the query neuron's top contexts, then the key neuron's. `±c` names the axis a neuron started on.

### L4: q−108 of Q8 → k−108 of KV4: 0.0% of the layer's pair work

rates q 0.000, k 0.000; cos to start q -0.62, k -0.69

- **query**
  - `-0.00` Less Vocal)⏎  10. Shin•Se⟪ish⟫un
  - `-0.00`  players such as Speedway, Hess, Sunoco and⟪ Sus⟫ser
  - `-0.00`  forecasting methods to predict(say daily data-whether⟪ S⟫&P
  - `-0.00`  the best know cocktails that use eggs are flips,⟪ s⟫ours
  - `-0.00` . A formal work-up using imaging studies such as⟪ s⟫ialog
- **key**
  - `-0.00` Less Vocal)⏎  10. Shin•Se⟪ish⟫un
  - `-0.00`  and a long-distance relationship with boyfriend Raphael (S⟪é⟫bast
  - `-0.00`  forecasting methods to predict(say daily data-whether⟪ S⟫&P
  - `-0.00`  the best know cocktails that use eggs are flips,⟪ s⟫ours
  - `-0.00`  weeks alone, Tru Def made his debut at⟪ SX⟫SW

### L4: q−66 of Q8 → k−66 of KV4: 0.0% of the layer's pair work

rates q 0.000, k 0.000; cos to start q -0.26, k -0.27

- **query**
  - `-0.00`  either need to open up port 3389 (⟪R⟫DC
  - `-0.00` 2 8 • R E S T A U⟪ R⟫ A
  - `-0.00`  of sacred offering at temples adorned with erotic sculptures.⏎⟪R⟫it
  - `-0.00` .⏎⏎⏎    Lily flowers may be bowl, trumpet,⟪ recur⟫ved
  - `-0.00` !%# is primeau, colton or⟪r⟫,
- **key**
  - `-0.00`  Orchids may also grow from underground tubers and⟪ rh⟫iz
  - `-0.00` 2 8 • R E S T A U⟪ R⟫ A
  - `-0.00`  to a movie made with them.⏎⏎Casting Marion⟪-R⟫iv
  - `-0.00`  more to come. And sweet baby Jesus, if⟪ Roger⟫ didn
  - `-0.00`  of sacred offering at temples adorned with erotic sculptures.⏎⟪R⟫it

### L4: q−20 of Q8 → k−20 of KV4: 0.0% of the layer's pair work

rates q 0.000, k 0.000; cos to start q -0.26, k -0.26

- **query**
  - `-0.00`  ago!⏎⏎The Fiery Cross Reviews⏎⏎  •⟪ Tat⟫iana
  - `-0.00` www.spiderfinancial.com/support/documentation/numxl⟪/t⟫ips
  - `-0.00`  says Darren Tristano, executive vice president at⟪ Techn⟫omic
  - `-0.00` .⏎⏎A: You can go back historically when [⟪T⟫ul
  - `-0.00`  the problem and to evaluate responses. The guide addresses⟪ tourist⟫ crimes
- **key**
  - `-0.00`  ago!⏎⏎The Fiery Cross Reviews⏎⏎  •⟪ Tat⟫iana
  - `-0.00`  Store Growth?⏎⏎⏎Angel Abcede, Senior Editor/T⟪ob⟫acco
  - `-0.00` www.spiderfinancial.com/support/documentation/numxl⟪/t⟫ips
  - `-0.00` 44 23⏎  • Visitor Address⏎   ⟪ Th⟫orm
  - `-0.00` Solar-Powered Tiny House⏎⏎Photo courtesy of Chris⟪ T⟫ack

### L9: q−58 of Q4 → k−58 of KV2: 0.0% of the layer's pair work

rates q 0.000, k 0.000; cos to start q -0.33, k -0.22

- **query**
  - `-0.00`  reposted it below.⏎⏎  • Soya Iso⟪fl⟫av
  - `-0.00`  whorl of three sepals and a wh⟪or⟫l
  - `-0.00`  ideas of being acquired by a larger company.Gu⟪ill⟫ermo
  - `-0.00`  a movie made with them.⏎⏎Casting Marion-R⟪iv⟫ard
  - `-0.00` uct ¦ Endoscopic Salivary Surgery ¦ Sal⟪iv⟫ary
- **key**
  - `-0.00`  bureau +WORK from Buisjes En Beug⟪els⟫ in
  - `-0.00`  often <<⏎⏎Shiritsu Ebisu Chuug⟪aku⟫ –
  - `-0.00`  M E N T + D E S I G⟪ N⟫ •
  - `-0.00`  J. R. (2007). Escher⟪ich⟫ia
  - `-0.00` :17⏎⏎⏎  • Nichole (Dirr⟪ty⟫H

### L9: q−33 of Q13 → k+67 of KV6: 0.0% of the layer's pair work

rates q 0.000, k 0.001; cos to start q -0.22, k 0.18

- **query**
  - `+0.02`  deriving immediately from the same point source is high enough⟪ to⟫ warrant
  - `-0.04`  to open up port 3389 (RDC⟪)⟫ on
  - `-0.09`  the morning but the side affects can be horrible where⟪ as⟫ if
  - `-0.10` 4” bolts, to pierce from the to⟪op⟫ surface
  - `-0.10`  Monkey Live and put on an outstanding performance. The⟪ same⟫ weekend
- **key**
  - `+0.20` cherichia coli Cluster Evaluation. Emerg Infect⟪ Dis⟫.
  - `+0.09` ? Probably you were under the influence of a Uran⟪us⟫ transit
  - `+0.07`  pleased to announce the launch of their Indieg⟪ogo⟫ project
  - `+0.06` ⏎Site Menu ��⏎⏎Crimes Against Tour⟪ists⟫⏎⏎
  - `+0.06` ry in "Gabrielle."⏎(Entertainment⟪ One⟫)⏎⏎

### L9: q−35 of Q12 → k+67 of KV6: 0.0% of the layer's pair work

rates q 0.000, k 0.001; cos to start q 0.56, k 0.18

- **query**
  - `+0.00`  responses called out in each section of the article⟪.⟫ I
  - `-0.05`  to see where he thought the investment dollars were flowing⟪.⏎⏎⟫Here
  - `-0.07`  be sustainable and an incredible part of a diverse system⟪ (⟫like
  - `-0.07`  guys have exceptional individual success which leads to collective success⟪.⟫ Their
  - `-0.08` , the goal of genomic profiling in public health epidemi⟪ology⟫ is
- **key**
  - `+0.20` cherichia coli Cluster Evaluation. Emerg Infect⟪ Dis⟫.
  - `+0.09` ? Probably you were under the influence of a Uran⟪us⟫ transit
  - `+0.07`  pleased to announce the launch of their Indieg⟪ogo⟫ project
  - `+0.06` ⏎Site Menu ��⏎⏎Crimes Against Tour⟪ists⟫⏎⏎
  - `+0.06` ry in "Gabrielle."⏎(Entertainment⟪ One⟫)⏎⏎

### L14: q−42 of Q6 → k+42 of KV3: 0.0% of the layer's pair work

rates q 0.000, k 0.000; cos to start q 0.52, k 0.55

- **query**
  - `-0.03`  was attaching the desktop to the leg frame!⏎⏎Tr⟪icky⟫,
  - `-0.03`  Nominate 10 bloggers.⏎5. Set ⟪10⟫ new
  - `-0.03`  Business Professor, updated September 29, 201⟪9⟫,
  - `-0.03`  channels. Micro-instruments such as forceps,⟪ basket⟫ s
  - `-0.04`  of my points below courtesy of Ben Root from the⟪ awesome⟫ Home
- **key**
  - `+0.03`  a solar-powered tiny house affect your lifestyle? What⟪ are⟫ the
  - `-0.00`  nature of the film from being about mentally and physically⟪ challenged⟫ adults
  - `-0.00`  Brazil kind of revs away from the atypical⟪ idol⟫ sound
  - `-0.00` , like the time he refused to rent apartments to⟪ black⟫ people
  - `-0.01` -related metrics. Sadly, this tends to happen in⟪ poorer⟫ countries

### L14: q+21 of Q9 → k+21 of KV4: 0.0% of the layer's pair work

rates q 0.000, k 0.000; cos to start q 0.11, k 0.01

- **query**
  - `-0.02`  that, with geographically dispersed isolates, a⟪ higher⟫ degree
  - `-0.03`  locations in 43 countries around the world to estimate⟪ the⟫ mortality
  - `-0.03`  reviewing the factors that contribute to it. It then⟪ identifies⟫ a
  - `-0.03`  of things they have planned to experience. This list⟪ includes⟫ experiences
  - `-0.03`  are you trying to achieve. Do you look to⟪ develop⟫ a
- **key**
  - `-0.00` ilies⏎⏎by Renee Miller Google⏎    Look⟪ at⟫ the
  - `-0.00` , I feel it's important to take a look⟪ at⟫ the
  - `-0.01`  would be very silly. However, in order to⟪ solve⟫ a
  - `-0.01`  get approvals from.⏎⏎Q: So where do you⟪ see⟫ growth
  - `-0.01`  a lack of Vitamin B3 (niacin)⟪ in⟫ the

### L14: q+93 of Q6 → k−93 of KV3: 0.0% of the layer's pair work

rates q 0.000, k 0.000; cos to start q 0.45, k 0.43

- **query**
  - `-0.02`  best option would be set up a VPN back to⟪ your⟫ network
  - `-0.02`  found out that many smaller companies were consolidating with⟪ larger⟫ companies
  - `-0.02`  historically when [Tulsa, Okla.-⟪based⟫]
  - `-0.02`  then it happened". ⏎⏎Two guys from the⟪ Dallas⟫ area
  - `-0.03`  Darren Tristano, executive vice president at Techn⟪omic⟫.
- **key**
  - `-0.00`  hormone) Which are both necessary to release Healthy Eggs⟪ during⟫ ov
  - `-0.00`  (2022). The Nuclear Pore Complex:⟪ Birth⟫,
  - `-0.01`  exposure that has resulted from recent human-induced warming,⟪ during⟫ the
  - `-0.01`  the Uranus transit.⏎⏎Some common manifestations of ⟪ด⟫ู
  - `-0.01`  land where queens once copulated with dead horses at⟪ religious⟫ ceremonies

