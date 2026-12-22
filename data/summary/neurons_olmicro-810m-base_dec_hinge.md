# The pole split as neurons: allenai/olmicro-810m-base

32 held-out documents, 512 tokens; 256 neurons per head (the `+` poles, then the `−`). A neuron is live if it fires on more than 0.001 of tokens.

## Fidelity

| run | decoder | λ | final layer KL (frozen) | e2e KL | e2e Δloss |
|---|---|---:|---:|---:|---:|
| `split_relu_rate3_s4000_ref2k` | fixed | 3 | 0.2437 | 0.0190 | +0.0195 |
| `split_relu_dec_rate3_s4000_ref2k` | learned | 3 | 0.2384 | 0.0184 | +0.0197 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | fixed | 3 | 0.2219 | 0.0154 | +0.0162 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | learned | 3 | 0.2106 | 0.0148 | +0.0162 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | fixed | 10 | 0.3586 | 0.0250 | +0.0261 |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | learned | 10 | 0.3113 | 0.0228 | +0.0223 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | fixed | 30 | 0.4470 | 0.0303 | +0.0309 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | learned | 30 | 0.3436 | 0.0265 | +0.0257 |

## Sparsity

Per side and head: neurons firing per token (of 256), the neurons carrying 90% of a token's written mass (over tokens where any fires), the share of tokens where none fires (silent), the mean rate, the dead share, first-token neurons per head (silent past `skip`, firing at the first position: not counted as dead), and the share of the side's neuron work in its top 3% of neurons; then dense neurons (rate over 50%) as a share of live ones and the share of the side's work they carry. Rates and work count positions past `skip`.

| run | layer | side | firing per token | carry 90% | silent | mean rate | dead | first-token per head | work in top 3% | dense / live | dense work |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `split_relu_rate3_s4000_ref2k` | L4 | q | 17.4 | 11.5 | 0.000 | 0.068 | 0.629 | 0.0 | 0.450 | 0.10 | 0.41 |
| `split_relu_rate3_s4000_ref2k` | L4 | k | 18.1 | 11.8 | 0.000 | 0.071 | 0.558 | 1.5 | 0.395 | 0.08 | 0.35 |
| `split_relu_rate3_s4000_ref2k` | L9 | q | 19.5 | 12.9 | 0.000 | 0.076 | 0.691 | 0.0 | 0.558 | 0.15 | 0.61 |
| `split_relu_rate3_s4000_ref2k` | L9 | k | 18.5 | 12.3 | 0.000 | 0.072 | 0.660 | 0.8 | 0.507 | 0.12 | 0.38 |
| `split_relu_rate3_s4000_ref2k` | L14 | q | 17.6 | 11.8 | 0.000 | 0.069 | 0.705 | 0.0 | 0.523 | 0.12 | 0.53 |
| `split_relu_rate3_s4000_ref2k` | L14 | k | 17.9 | 11.6 | 0.000 | 0.070 | 0.662 | 0.0 | 0.425 | 0.09 | 0.35 |
| `split_relu_dec_rate3_s4000_ref2k` | L4 | q | 15.4 | 10.2 | 0.000 | 0.060 | 0.511 | 0.0 | 0.451 | 0.04 | 0.33 |
| `split_relu_dec_rate3_s4000_ref2k` | L4 | k | 16.7 | 11.0 | 0.000 | 0.065 | 0.399 | 5.5 | 0.334 | 0.05 | 0.26 |
| `split_relu_dec_rate3_s4000_ref2k` | L9 | q | 17.2 | 11.3 | 0.000 | 0.067 | 0.536 | 0.0 | 0.559 | 0.05 | 0.48 |
| `split_relu_dec_rate3_s4000_ref2k` | L9 | k | 17.1 | 11.3 | 0.000 | 0.067 | 0.457 | 7.9 | 0.386 | 0.06 | 0.27 |
| `split_relu_dec_rate3_s4000_ref2k` | L14 | q | 15.7 | 10.3 | 0.000 | 0.061 | 0.640 | 0.0 | 0.539 | 0.06 | 0.44 |
| `split_relu_dec_rate3_s4000_ref2k` | L14 | k | 16.4 | 10.8 | 0.000 | 0.064 | 0.539 | 1.0 | 0.349 | 0.05 | 0.28 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L4 | q | 21.8 | 13.5 | 0.000 | 0.085 | 0.011 | 0.0 | 0.386 | 0.02 | 0.31 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L4 | k | 27.2 | 17.0 | 0.000 | 0.106 | 0.002 | 0.0 | 0.350 | 0.04 | 0.34 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L9 | q | 22.8 | 14.3 | 0.000 | 0.089 | 0.007 | 0.0 | 0.545 | 0.02 | 0.47 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L9 | k | 27.0 | 17.1 | 0.000 | 0.105 | 0.001 | 0.1 | 0.497 | 0.04 | 0.47 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L14 | q | 19.7 | 12.3 | 0.000 | 0.077 | 0.051 | 0.0 | 0.508 | 0.02 | 0.40 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L14 | k | 25.8 | 15.9 | 0.000 | 0.101 | 0.013 | 0.0 | 0.421 | 0.04 | 0.36 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | q | 18.2 | 11.6 | 0.000 | 0.071 | 0.009 | 0.0 | 0.338 | 0.01 | 0.19 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | k | 24.6 | 15.1 | 0.000 | 0.096 | 0.000 | 0.2 | 0.282 | 0.04 | 0.30 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | q | 19.6 | 12.5 | 0.000 | 0.076 | 0.008 | 0.0 | 0.479 | 0.01 | 0.34 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | k | 25.2 | 15.4 | 0.000 | 0.098 | 0.000 | 0.5 | 0.396 | 0.04 | 0.35 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | q | 17.1 | 10.9 | 0.000 | 0.067 | 0.049 | 0.0 | 0.420 | 0.01 | 0.26 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | k | 23.8 | 14.3 | 0.000 | 0.093 | 0.001 | 0.5 | 0.302 | 0.03 | 0.29 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L4 | q | 14.0 | 8.9 | 0.000 | 0.055 | 0.023 | 0.0 | 0.361 | 0.01 | 0.22 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L4 | k | 17.0 | 10.9 | 0.000 | 0.066 | 0.001 | 0.1 | 0.304 | 0.01 | 0.14 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L9 | q | 14.4 | 9.2 | 0.000 | 0.056 | 0.061 | 0.0 | 0.551 | 0.01 | 0.46 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L9 | k | 17.5 | 11.3 | 0.000 | 0.069 | 0.000 | 0.2 | 0.520 | 0.01 | 0.18 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L14 | q | 12.9 | 8.2 | 0.000 | 0.050 | 0.078 | 0.0 | 0.445 | 0.01 | 0.31 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L14 | k | 17.2 | 10.9 | 0.000 | 0.067 | 0.005 | 0.0 | 0.407 | 0.01 | 0.25 |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L4 | q | 12.5 | 8.3 | 0.000 | 0.049 | 0.019 | 0.0 | 0.151 | 0.00 | 0.01 |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L4 | k | 15.8 | 10.1 | 0.000 | 0.062 | 0.000 | 0.1 | 0.159 | 0.00 | 0.04 |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L9 | q | 12.5 | 8.3 | 0.000 | 0.049 | 0.067 | 0.0 | 0.152 | 0.00 | 0.06 |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L9 | k | 15.8 | 10.1 | 0.000 | 0.062 | 0.000 | 0.0 | 0.295 | 0.00 | 0.03 |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L14 | q | 11.7 | 7.8 | 0.000 | 0.046 | 0.072 | 0.0 | 0.122 | 0.00 | 0.00 |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L14 | k | 15.9 | 10.1 | 0.000 | 0.062 | 0.000 | 0.0 | 0.169 | 0.00 | 0.02 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L4 | q | 11.5 | 7.4 | 0.000 | 0.045 | 0.069 | 0.0 | 0.288 | 0.00 | 0.15 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L4 | k | 15.1 | 9.8 | 0.000 | 0.059 | 0.002 | 0.1 | 0.229 | 0.00 | 0.04 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L9 | q | 10.9 | 7.1 | 0.000 | 0.043 | 0.173 | 0.0 | 0.472 | 0.01 | 0.39 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L9 | k | 15.2 | 9.9 | 0.000 | 0.059 | 0.001 | 0.1 | 0.447 | 0.00 | 0.00 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L14 | q | 10.6 | 6.7 | 0.000 | 0.041 | 0.141 | 0.0 | 0.409 | 0.00 | 0.28 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L14 | k | 15.1 | 9.8 | 0.000 | 0.059 | 0.001 | 0.0 | 0.369 | 0.00 | 0.06 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | q | 11.2 | 7.5 | 0.000 | 0.044 | 0.041 | 0.0 | 0.145 | 0.00 | 0.00 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | k | 14.6 | 9.4 | 0.000 | 0.057 | 0.000 | 0.1 | 0.109 | 0.00 | 0.00 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | q | 10.2 | 6.9 | 0.000 | 0.040 | 0.163 | 0.0 | 0.105 | 0.00 | 0.00 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | k | 14.5 | 9.4 | 0.000 | 0.057 | 0.000 | 0.2 | 0.215 | 0.00 | 0.00 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | q | 10.2 | 6.9 | 0.000 | 0.040 | 0.105 | 0.0 | 0.120 | 0.00 | 0.00 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | k | 14.7 | 9.5 | 0.000 | 0.058 | 0.000 | 0.0 | 0.107 | 0.00 | 0.00 |

## Rates of live neurons

Quantiles of the live neurons' firing rates per side, the shares of live neurons firing on more than 7%, 10% and 50% of tokens, and the share of the side's work carried by live neurons firing on 10% or fewer.

| run | layer | side | p10 | p50 | p90 | max | > 7% | > 10% | > 50% | work ≤ 10% |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `split_relu_rate3_s4000_ref2k` | L4 | q | 0.004 | 0.049 | 0.500 | 1.000 | 0.45 | 0.42 | 0.10 | 0.13 |
| `split_relu_rate3_s4000_ref2k` | L4 | k | 0.003 | 0.036 | 0.470 | 1.000 | 0.40 | 0.38 | 0.08 | 0.13 |
| `split_relu_rate3_s4000_ref2k` | L9 | q | 0.007 | 0.190 | 0.576 | 1.000 | 0.60 | 0.57 | 0.15 | 0.04 |
| `split_relu_rate3_s4000_ref2k` | L9 | k | 0.004 | 0.115 | 0.539 | 0.995 | 0.56 | 0.52 | 0.12 | 0.08 |
| `split_relu_rate3_s4000_ref2k` | L14 | q | 0.006 | 0.172 | 0.551 | 1.000 | 0.60 | 0.56 | 0.12 | 0.05 |
| `split_relu_rate3_s4000_ref2k` | L14 | k | 0.004 | 0.123 | 0.486 | 1.000 | 0.54 | 0.52 | 0.09 | 0.07 |
| `split_relu_dec_rate3_s4000_ref2k` | L4 | q | 0.003 | 0.024 | 0.398 | 1.000 | 0.32 | 0.29 | 0.04 | 0.20 |
| `split_relu_dec_rate3_s4000_ref2k` | L4 | k | 0.002 | 0.022 | 0.382 | 0.999 | 0.30 | 0.28 | 0.05 | 0.24 |
| `split_relu_dec_rate3_s4000_ref2k` | L9 | q | 0.003 | 0.029 | 0.419 | 1.000 | 0.37 | 0.34 | 0.05 | 0.08 |
| `split_relu_dec_rate3_s4000_ref2k` | L9 | k | 0.002 | 0.030 | 0.420 | 0.993 | 0.37 | 0.33 | 0.06 | 0.12 |
| `split_relu_dec_rate3_s4000_ref2k` | L14 | q | 0.003 | 0.043 | 0.440 | 1.000 | 0.45 | 0.42 | 0.06 | 0.08 |
| `split_relu_dec_rate3_s4000_ref2k` | L14 | k | 0.002 | 0.027 | 0.430 | 1.000 | 0.39 | 0.36 | 0.05 | 0.17 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L4 | q | 0.041 | 0.055 | 0.109 | 1.000 | 0.15 | 0.10 | 0.02 | 0.42 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L4 | k | 0.049 | 0.060 | 0.222 | 1.000 | 0.21 | 0.12 | 0.04 | 0.41 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L9 | q | 0.040 | 0.055 | 0.180 | 1.000 | 0.15 | 0.11 | 0.02 | 0.23 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L9 | k | 0.047 | 0.060 | 0.195 | 1.000 | 0.21 | 0.12 | 0.04 | 0.27 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L14 | q | 0.033 | 0.053 | 0.096 | 1.000 | 0.17 | 0.10 | 0.02 | 0.32 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L14 | k | 0.043 | 0.061 | 0.206 | 1.000 | 0.27 | 0.12 | 0.04 | 0.33 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | q | 0.043 | 0.056 | 0.069 | 1.000 | 0.09 | 0.05 | 0.01 | 0.62 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | k | 0.050 | 0.061 | 0.085 | 1.000 | 0.17 | 0.09 | 0.04 | 0.56 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | q | 0.045 | 0.056 | 0.069 | 1.000 | 0.09 | 0.06 | 0.01 | 0.42 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | k | 0.050 | 0.060 | 0.101 | 1.000 | 0.17 | 0.10 | 0.04 | 0.42 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | q | 0.039 | 0.056 | 0.073 | 0.999 | 0.12 | 0.05 | 0.01 | 0.55 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | k | 0.046 | 0.061 | 0.106 | 1.000 | 0.23 | 0.11 | 0.03 | 0.50 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L4 | q | 0.035 | 0.051 | 0.063 | 1.000 | 0.03 | 0.01 | 0.01 | 0.74 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L4 | k | 0.047 | 0.060 | 0.073 | 1.000 | 0.14 | 0.02 | 0.01 | 0.74 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L9 | q | 0.035 | 0.052 | 0.064 | 1.000 | 0.04 | 0.02 | 0.01 | 0.48 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L9 | k | 0.045 | 0.059 | 0.072 | 0.900 | 0.12 | 0.03 | 0.01 | 0.49 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L14 | q | 0.028 | 0.050 | 0.066 | 1.000 | 0.06 | 0.01 | 0.01 | 0.62 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L14 | k | 0.041 | 0.060 | 0.077 | 1.000 | 0.18 | 0.02 | 0.01 | 0.66 |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L4 | q | 0.037 | 0.051 | 0.061 | 0.794 | 0.01 | 0.00 | 0.00 | 0.99 |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L4 | k | 0.047 | 0.059 | 0.070 | 0.737 | 0.09 | 0.01 | 0.00 | 0.92 |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L9 | q | 0.039 | 0.052 | 0.062 | 0.989 | 0.01 | 0.00 | 0.00 | 0.93 |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L9 | k | 0.047 | 0.059 | 0.069 | 0.572 | 0.08 | 0.01 | 0.00 | 0.87 |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L14 | q | 0.032 | 0.051 | 0.063 | 0.214 | 0.02 | 0.00 | 0.00 | 0.99 |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L14 | k | 0.044 | 0.060 | 0.072 | 0.910 | 0.13 | 0.01 | 0.00 | 0.91 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L4 | q | 0.030 | 0.047 | 0.058 | 1.000 | 0.01 | 0.00 | 0.00 | 0.85 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L4 | k | 0.046 | 0.058 | 0.070 | 0.625 | 0.10 | 0.01 | 0.00 | 0.86 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L9 | q | 0.032 | 0.049 | 0.060 | 1.000 | 0.01 | 0.01 | 0.01 | 0.61 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L9 | k | 0.045 | 0.058 | 0.069 | 0.461 | 0.09 | 0.01 | 0.00 | 0.64 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L14 | q | 0.025 | 0.046 | 0.061 | 1.000 | 0.02 | 0.01 | 0.00 | 0.68 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L14 | k | 0.040 | 0.058 | 0.071 | 0.940 | 0.11 | 0.01 | 0.00 | 0.72 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | q | 0.032 | 0.047 | 0.057 | 0.068 | 0.00 | 0.00 | 0.00 | 1.00 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | k | 0.046 | 0.058 | 0.067 | 0.091 | 0.05 | 0.00 | 0.00 | 1.00 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | q | 0.036 | 0.048 | 0.059 | 0.072 | 0.00 | 0.00 | 0.00 | 1.00 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | k | 0.046 | 0.058 | 0.067 | 0.087 | 0.04 | 0.00 | 0.00 | 0.92 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | q | 0.028 | 0.046 | 0.058 | 0.082 | 0.00 | 0.00 | 0.00 | 1.00 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | k | 0.045 | 0.058 | 0.069 | 0.102 | 0.08 | 0.00 | 0.00 | 1.00 |

## Shared directions

Siblings write within cos 0.5 of a neuron's direction in its head; a signed axis's writers write within cos 0.5 of `±e_c`, and the axis fires where any of them does. Per side: the share of live neurons with a live sibling; dense axes per head (firing on more than half of tokens); and, over dense axes, the median count of live writers, the median of the busiest writer's rate, and the median of the axis's rate over the sum of its writers' rates (1 when the writers never fire together).

| run | layer | side | live with a sibling | dense axes per head | writers per dense axis | busiest writer's rate | axis rate / summed rates |
|---|---|---|---:|---:|---:|---:|---:|
| `split_relu_rate3_s4000_ref2k` | L4 | q | 0.00 | 9.5 | 1.00 | 0.63 | 1.00 |
| `split_relu_rate3_s4000_ref2k` | L4 | k | 0.00 | 9.0 | 1.00 | 0.60 | 1.00 |
| `split_relu_rate3_s4000_ref2k` | L9 | q | 0.00 | 11.6 | 1.00 | 0.64 | 1.00 |
| `split_relu_rate3_s4000_ref2k` | L9 | k | 0.00 | 10.5 | 1.00 | 0.61 | 1.00 |
| `split_relu_rate3_s4000_ref2k` | L14 | q | 0.00 | 9.4 | 1.00 | 0.68 | 1.00 |
| `split_relu_rate3_s4000_ref2k` | L14 | k | 0.00 | 7.8 | 1.00 | 0.62 | 1.00 |
| `split_relu_dec_rate3_s4000_ref2k` | L4 | q | 0.04 | 4.6 | 1.00 | 0.60 | 1.00 |
| `split_relu_dec_rate3_s4000_ref2k` | L4 | k | 0.03 | 6.2 | 1.00 | 0.63 | 1.00 |
| `split_relu_dec_rate3_s4000_ref2k` | L9 | q | 0.06 | 5.2 | 1.00 | 0.82 | 1.00 |
| `split_relu_dec_rate3_s4000_ref2k` | L9 | k | 0.06 | 7.0 | 1.00 | 0.58 | 1.00 |
| `split_relu_dec_rate3_s4000_ref2k` | L14 | q | 0.02 | 4.6 | 1.00 | 0.78 | 1.00 |
| `split_relu_dec_rate3_s4000_ref2k` | L14 | k | 0.04 | 5.1 | 1.00 | 0.59 | 1.00 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L4 | q | 0.00 | 5.1 | 1.00 | 0.66 | 1.00 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L4 | k | 0.00 | 10.1 | 1.00 | 0.68 | 1.00 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L9 | q | 0.00 | 5.2 | 1.00 | 0.65 | 1.00 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L9 | k | 0.00 | 11.2 | 1.00 | 0.72 | 1.00 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L14 | q | 0.00 | 4.5 | 1.00 | 0.72 | 1.00 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L14 | k | 0.00 | 9.4 | 1.00 | 0.62 | 1.00 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | q | 0.04 | 1.8 | 1.00 | 0.89 | 1.00 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | k | 0.03 | 6.2 | 1.00 | 0.69 | 1.00 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | q | 0.05 | 2.6 | 1.00 | 0.63 | 1.00 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | k | 0.03 | 8.5 | 1.00 | 0.67 | 1.00 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | q | 0.04 | 2.1 | 1.00 | 0.80 | 1.00 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | k | 0.04 | 5.4 | 1.00 | 0.62 | 1.00 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L4 | q | 0.00 | 1.5 | 1.00 | 0.92 | 1.00 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L4 | k | 0.00 | 1.9 | 1.00 | 0.66 | 1.00 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L9 | q | 0.00 | 2.6 | 1.00 | 0.74 | 1.00 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L9 | k | 0.00 | 2.2 | 1.00 | 0.75 | 1.00 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L14 | q | 0.00 | 1.5 | 1.00 | 0.96 | 1.00 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L14 | k | 0.00 | 2.5 | 1.00 | 0.75 | 1.00 |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L4 | q | 0.09 | 0.1 | 5.00 | 0.07 | 0.43 |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L4 | k | 0.07 | 0.1 | 4.00 | 0.74 | 0.85 |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L9 | q | 0.17 | 0.7 | 14.00 | 0.14 | 0.66 |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L9 | k | 0.11 | 0.0 | — | — | — |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L14 | q | 0.13 | 0.1 | 18.00 | 0.06 | 0.58 |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L14 | k | 0.10 | 0.2 | 1.00 | 0.84 | 0.92 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L4 | q | 0.00 | 0.8 | 1.00 | 0.92 | 1.00 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L4 | k | 0.00 | 0.2 | 1.00 | 0.58 | 1.00 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L9 | q | 0.00 | 1.1 | 1.00 | 1.00 | 1.00 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L9 | k | 0.00 | 0.0 | — | — | — |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L14 | q | 0.00 | 0.9 | 1.00 | 0.92 | 1.00 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L14 | k | 0.00 | 0.2 | 1.00 | 0.52 | 1.00 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | q | 0.10 | 0.0 | — | — | — |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | k | 0.08 | 0.0 | — | — | — |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | q | 0.20 | 0.2 | 18.00 | 0.07 | 0.58 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | k | 0.13 | 0.0 | — | — | — |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | q | 0.15 | 0.1 | 20.00 | 0.06 | 0.59 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | k | 0.12 | 0.0 | — | — | — |

## The constant part

Each head's mean pre-norm write over tokens past `skip` (16 documents): its share of the write's mean square, the live neurons writing within cos 0.5 of it, the rate at which any of them fires, and the busiest one's rate. Medians over heads.

| run | layer | side | constant share | its writers | any writer fires | busiest writer |
|---|---|---|---:|---:|---:|---:|
| `split_relu_rate3_s4000_ref2k` | L4 | q | 0.56 | 1 | 1.00 | 1.00 |
| `split_relu_rate3_s4000_ref2k` | L4 | k | 0.39 | 1 | 1.00 | 1.00 |
| `split_relu_rate3_s4000_ref2k` | L9 | q | 0.70 | 1 | 1.00 | 1.00 |
| `split_relu_rate3_s4000_ref2k` | L9 | k | 0.32 | 1 | 0.95 | 0.95 |
| `split_relu_rate3_s4000_ref2k` | L14 | q | 0.50 | 1 | 1.00 | 1.00 |
| `split_relu_rate3_s4000_ref2k` | L14 | k | 0.42 | 1 | 1.00 | 1.00 |
| `split_relu_dec_rate3_s4000_ref2k` | L4 | q | 0.49 | 2 | 1.00 | 1.00 |
| `split_relu_dec_rate3_s4000_ref2k` | L4 | k | 0.35 | 2 | 1.00 | 0.96 |
| `split_relu_dec_rate3_s4000_ref2k` | L9 | q | 0.60 | 2 | 1.00 | 1.00 |
| `split_relu_dec_rate3_s4000_ref2k` | L9 | k | 0.39 | 2 | 0.92 | 0.87 |
| `split_relu_dec_rate3_s4000_ref2k` | L14 | q | 0.46 | 1 | 1.00 | 1.00 |
| `split_relu_dec_rate3_s4000_ref2k` | L14 | k | 0.45 | 1 | 1.00 | 1.00 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L4 | q | 0.38 | 1 | 1.00 | 1.00 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L4 | k | 0.39 | 1 | 1.00 | 1.00 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L9 | q | 0.62 | 1 | 1.00 | 1.00 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L9 | k | 0.29 | 1 | 0.74 | 0.74 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L14 | q | 0.41 | 1 | 1.00 | 1.00 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L14 | k | 0.38 | 1 | 1.00 | 1.00 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | q | 0.33 | 2 | 1.00 | 0.95 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | k | 0.38 | 2 | 1.00 | 1.00 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | q | 0.50 | 2 | 1.00 | 1.00 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | k | 0.39 | 2 | 1.00 | 0.93 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | q | 0.31 | 2 | 1.00 | 0.91 |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | k | 0.42 | 1 | 1.00 | 1.00 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L4 | q | 0.30 | 1 | 1.00 | 0.99 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L4 | k | 0.02 | 1 | 0.77 | 0.73 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L9 | q | 0.54 | 1 | 1.00 | 1.00 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L9 | k | 0.03 | 1 | 0.67 | 0.67 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L14 | q | 0.34 | 1 | 1.00 | 1.00 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L14 | k | 0.29 | 1 | 0.99 | 0.99 |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L4 | q | 0.18 | 9 | 0.62 | 0.07 |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L4 | k | 0.18 | 11 | 0.84 | 0.45 |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L9 | q | 0.29 | 23 | 0.84 | 0.07 |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L9 | k | 0.20 | 17 | 0.87 | 0.43 |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L14 | q | 0.19 | 14 | 0.61 | 0.07 |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L14 | k | 0.21 | 11 | 0.84 | 0.49 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L4 | q | 0.18 | 1 | 0.91 | 0.91 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L4 | k | 0.01 | 0 | 0.00 | 0.00 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L9 | q | 0.44 | 1 | 0.99 | 0.99 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L9 | k | 0.00 | 0 | 0.00 | 0.00 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L14 | q | 0.27 | 1 | 0.92 | 0.92 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L14 | k | 0.01 | 1 | 0.35 | 0.35 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | q | 0.16 | 10 | 0.48 | 0.07 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | k | 0.17 | 13 | 0.57 | 0.07 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | q | 0.27 | 30 | 0.87 | 0.07 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | k | 0.15 | 17 | 0.72 | 0.07 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | q | 0.19 | 13 | 0.48 | 0.07 |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | k | 0.19 | 23 | 0.75 | 0.07 |

## The decoder

Over live neurons: cos of each write direction to its start (`±e_c`); the mirror cos of a channel's two neurons (1 at the start) where both live; and each neuron's largest |cos| with another neuron's direction in its head, apart from its mirror partner (0 for the fixed decoder). Medians, with the 90th percentile of the overlap.

| run | layer | side | cos to start | mirror cos (both live) | overlap med (p90) |
|---|---|---|---:|---:|---:|
| `split_relu_rate3_s4000_ref2k` | L4 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_rate3_s4000_ref2k` | L4 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_rate3_s4000_ref2k` | L9 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_rate3_s4000_ref2k` | L9 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_rate3_s4000_ref2k` | L14 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_rate3_s4000_ref2k` | L14 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_dec_rate3_s4000_ref2k` | L4 | q | 0.46 | 0.40 | 0.33 (0.47) |
| `split_relu_dec_rate3_s4000_ref2k` | L4 | k | 0.55 | 0.30 | 0.30 (0.43) |
| `split_relu_dec_rate3_s4000_ref2k` | L9 | q | 0.49 | 0.35 | 0.34 (0.52) |
| `split_relu_dec_rate3_s4000_ref2k` | L9 | k | 0.55 | 0.32 | 0.32 (0.49) |
| `split_relu_dec_rate3_s4000_ref2k` | L14 | q | 0.52 | 0.60 | 0.29 (0.44) |
| `split_relu_dec_rate3_s4000_ref2k` | L14 | k | 0.55 | 0.43 | 0.31 (0.43) |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L4 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L4 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L9 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L9 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L14 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L14 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | q | 0.33 | 0.19 | 0.34 (0.46) |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L4 | k | 0.43 | 0.22 | 0.32 (0.45) |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | q | 0.33 | 0.18 | 0.33 (0.46) |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L9 | k | 0.39 | 0.18 | 0.34 (0.47) |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | q | 0.33 | 0.15 | 0.34 (0.47) |
| `split_relu_dec_hinge0.07_rate3_s4000_ref2k` | L14 | k | 0.43 | 0.23 | 0.34 (0.47) |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L4 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L4 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L9 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L9 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L14 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L14 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L4 | q | 0.27 | 0.13 | 0.32 (0.50) |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L4 | k | 0.34 | 0.15 | 0.33 (0.48) |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L9 | q | 0.28 | 0.10 | 0.35 (0.61) |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L9 | k | 0.31 | 0.13 | 0.34 (0.53) |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L14 | q | 0.29 | 0.10 | 0.36 (0.55) |
| `split_relu_dec_hinge0.07_rate10_s4000_ref2k` | L14 | k | 0.35 | 0.14 | 0.34 (0.52) |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L4 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L4 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L9 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L9 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L14 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L14 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | q | 0.26 | 0.12 | 0.33 (0.50) |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L4 | k | 0.31 | 0.14 | 0.34 (0.49) |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | q | 0.27 | 0.09 | 0.36 (0.62) |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L9 | k | 0.28 | 0.12 | 0.35 (0.54) |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | q | 0.26 | 0.09 | 0.36 (0.55) |
| `split_relu_dec_hinge0.07_rate30_s4000_ref2k` | L14 | k | 0.32 | 0.13 | 0.33 (0.52) |

## Pair cards: `split_relu_dec_hinge0.07_rate30_s4000_ref2k`

The query–key pairs with the most net work in each layer: the query neuron's top contexts, then the key neuron's. `±c` names the axis a neuron started on.

### L4: q+41 of Q8 → k+41 of KV4: 0.2% of the layer's pair work

rates q 0.041, k 0.045; cos to start q 0.64, k 0.77

- **query**
  - `+3.03`  something, typically to achieve an aim⏎⏎1.⟪ The⟫ condition
  - `+2.90`  with?⏎The shy, book nerd character haha.⟪ The⟫ female
  - `+2.82`  Download⏎Last checked : 21 Minutes ago!⏎⏎⟪The⟫ Fi
  - `+2.78`  favs), trampoline time, obstacle course -⟪ the⟫ kids
  - `+2.76`  time, targeted as an easy mark.⏎  •⟪ The⟫ location
- **key**
  - `+3.55`  at the end of school-based athletic games. "⟪The⟫ award
  - `+3.52`  Business Management⏎⏎One’s perspective determines how they view⟪ the⟫ world
  - `+3.50`  is..........can i connect to another Server through⟪ the⟫ internet
  - `+3.33` anta military base in Ecuador from 18 September,⟪ the⟫ US
  - `+3.32`  disabilities.⏎⏎Gabrielle Marion-Rivard,⟪ the⟫ film

### L4: q+102 of Q8 → k+102 of KV4: 0.2% of the layer's pair work

rates q 0.056, k 0.061; cos to start q 0.66, k 0.72

- **query**
  - `+4.20`  so that I could keep the desktop clear. The⟪ IN⟫SE
  - `+3.49`  front of the users."⏎⏎Martell Brothers Studios'⟪ Ind⟫ieg
  - `+3.20` -store development and site-assessment consultant Jim Fisher of⟪ IM⟫ST
  - `+3.20` . The diameter includes optical and working channels. Micro⟪-in⟫struments
  - `+3.11` 've reposted it below.⏎⏎  • Soya⟪ Iso⟫fl
- **key**
  - `+4.41`  so that I could keep the desktop clear. The⟪ IN⟫SE
  - `+3.57` -store development and site-assessment consultant Jim Fisher of⟪ IM⟫ST
  - `+3.29`  LLC is pleased to announce the launch of their ⟪Ind⟫ieg
  - `+3.27` ake some Action – Flamin’ Groovies⏎⏎⏎⏎⟪In⟫ my
  - `+3.19`  comment every so often <<⏎⏎Shiritsu Eb⟪isu⟫ Chu

### L4: q+79 of Q8 → k+79 of KV4: 0.2% of the layer's pair work

rates q 0.048, k 0.056; cos to start q 0.51, k 0.55

- **query**
  - `+2.75`  assume what we may think is happening. Therefore,⟪ as⟫ a
  - `+2.66`  out for 2-6 days at a time⟪ as⟫ well
  - `+2.61`  been dubbed “the natural Clomid,”⏎   ⟪ As⟫ they
  - `+2.59`  how a learned woman like her understood Gandhi such.⏎⟪As⟫ for
  - `+2.51`  and less likely to observe safety precautions. Furthermore,⟪ as⟫ tourists
- **key**
  - `+3.70`  is different is dependent upon your own astrological chart⟪ which⟫ reveals
  - `+3.70`  in a standing desk is some cubbie space so⟪ that⟫ I
  - `+3.65`  message tailored to the listener or readers’ needs such⟪ that⟫ an
  - `+3.50`  reorganised its military infrastructure in South America so⟪ that⟫ Colombia
  - `+3.43`  Server there in order to create/change/update items on⟪ that⟫ Server

### L4: q−101 of Q8 → k−101 of KV4: 0.2% of the layer's pair work

rates q 0.058, k 0.062; cos to start q 0.49, k 0.40

- **query**
  - `+2.82`  etc.. Distortion of this balance is detrimental⟪.⟫ For
  - `+2.76`  The word coach in reference to him is a compliment⟪.⟫ He
  - `+2.74` perceptions of unknown cause" is a better term⟪.⟫ 
  - `+2.62`  for video discovery, because it's how TV works⟪.⟫ It
  - `+2.61`  surprising considering the society he was born and brought up⟪.⟫ Even
- **key**
  - `+3.83`  etc.. Distortion of this balance is detrimental⟪.⟫ For
  - `+3.69`  surprising considering the society he was born and brought up⟪.⟫ Even
  - `+3.67`  The word coach in reference to him is a compliment⟪.⟫ He
  - `+3.60` perceptions of unknown cause" is a better term⟪.⟫ 
  - `+3.55`  four. There was just a lot of unnecessary drama⟪.⟫ The

### L9: q+1 of Q4 → k−32 of KV2: 0.1% of the layer's pair work

rates q 0.058, k 0.000; cos to start q 0.18, k 0.54

- **query**
  - `+2.53`  platform at the center of the flower, while C⟪yp⟫rip
  - `+2.26` A: You can go back historically when [T⟪ul⟫sa
  - `+2.21` ! Rock Lee⏎⏎I’ve reviewed themes for N⟪AR⟫UTO
  - `+2.19`  progressive social worker named Laurent (Benoît G⟪ou⟫in
  - `+1.95` ). An amphipathic helix in B⟪rl⟫1
- **key**
  - first-token neuron: fires at position 0 only, mean activation 13.07

### L9: q+97 of Q2 → k+97 of KV1: 0.1% of the layer's pair work

rates q 0.046, k 0.062; cos to start q 0.40, k 0.52

- **query**
  - `+3.34` 1,200 people a day are moving to the⟪ state⟫,
  - `+2.95`  at lower prices.⏎⏎In addition, Sonora began⟪ to⟫ expand
  - `+2.57`  of this ode to the human spirit unfolds in a⟪ Montreal⟫ choir
  - `+2.54`  Meanwhile, the US has requested that Uruguay and Par⟪aguay⟫ allow
  - `+2.52`  good to know at least one person from Napan⟪ee⟫ has
- **key**
  - `+5.22`  sitting in South Africa. Our Head office is in⟪ USA⟫.
  - `+5.19` 1,200 people a day are moving to the⟪ state⟫,
  - `+5.18` 571 Guillermo Furniture Store Concepts Paper Sonora,⟪ Mexico⟫ was
  - `+4.89` organised its military infrastructure in South America so that⟪ Colombia⟫ becomes
  - `+4.64`  plan something outside at that time of year, the⟪ Kansas⟫ weather

### L9: q+43 of Q2 → k+43 of KV1: 0.1% of the layer's pair work

rates q 0.060, k 0.064; cos to start q 0.69, k 0.80

- **query**
  - `+2.66`  and a long-distance relationship with boyfriend Raphael (S⟪é⟫bast
  - `+2.63`  such as Speedway, Hess, Sunoco and Sus⟪ser⟫ have
  - `+2.60` )⏎  10. Shin•Seishun⟪ Son⟫om
  - `+2.45`  is required for nuclear pore complex biogenesis in S⟪.⟫ cere
  - `+2.45` ⏎⏎Almost Unknown⏎Dopamine excess⏎Ser⟪ine⟫ excess
- **key**
  - `+4.05`  such as Speedway, Hess, Sunoco and Sus⟪ser⟫ have
  - `+3.66` , November 8, 2014⏎⏎S⟪ister⟫hood
  - `+3.62`  and passion as to push their brand "Tru⟪ Society⟫"
  - `+3.48`  0 1 4 Each location features a⟪ schedule⟫ and
  - `+3.46`  ¦ Salivary Gland⏎Salivary⟪ Stones⟫⏎⏎

### L9: q+95 of Q12 → k−58 of KV6: 0.1% of the layer's pair work

rates q 0.067, k 0.000; cos to start q 0.21, k 0.59

- **query**
  - `+2.13`  production of FSH (Follicle-st⟪im⟫ulating
  - `+1.78`  since they typically carry large sums of money and other⟪ valu⟫ables
  - `+1.75` elle are discovered in bed, the first of many⟪ dom⟫ino
  - `+1.73`  power of conventional methods such as pulsed-field gel⟪ elect⟫roph
  - `+1.72`  a pouch. Orchids also lack the long st⟪am⟫ens
- **key**
  - first-token neuron: fires at position 0 only, mean activation 13.01

### L14: q+21 of Q2 → k+21 of KV1: 0.2% of the layer's pair work

rates q 0.050, k 0.052; cos to start q -0.02, k 0.10

- **query**
  - `+6.95`  insight. The patient gradually progresses toward dementia and paralysis⟪.⏎⏎⟫P
  - `+6.87`  sure, but that's no logic at all.⟪ "⟫Canadian
  - `+6.81`  wiki⏎Add New Page⏎⏎Ad blocker interference detected⟪!⏎⏎⏎⏎⟫Oh
  - `+6.79`  the very companies, who were responsible for his troubles⟪.⏎⏎⟫The
  - `+6.78`  to be that person they look up to". ⟪⏎⏎⟫Tr
- **key**
  - `+4.27`  Business Management⏎⏎One’s perspective determines how they view⟪ the⟫ world
  - `+4.24`  would be easy to promise a solution to that in⟪ the⟫ context
  - `+4.15`  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem
  - `+4.05`  that showcase local high school teams. Each month,⟪ the⟫ units
  - `+4.02`  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term

### L14: q+44 of Q9 → k+44 of KV4: 0.1% of the layer's pair work

rates q 0.060, k 0.067; cos to start q 0.57, k 0.60

- **query**
  - `+2.44`  that haunts each man that laces up those⟪ sk⟫ates
  - `+2.41`  progression of symptoms due to blockage of the sal⟪iv⟫ary
  - `+2.09`  analogy, does this mean Sidney Crosby is Avril⟪ Lav⟫igne
  - `+2.04`  sets orchids apart from lilies is their lab⟪ell⟫um
  - `+2.01`  I know I'm the minority in this situation!⟪ Don⟫'t
- **key**
  - `+3.62`  that haunts each man that laces up those⟪ sk⟫ates
  - `+3.50`  progression of symptoms due to blockage of the sal⟪iv⟫ary
  - `+3.16` , its runway will be the longest in Colombia at⟪ ⟫3
  - `+3.12`  was 34 days previous was 33 and I⟪ don⟫'t
  - `+3.11` , there are ways to grow into a man that⟪ don⟫'t

### L14: q−91 of Q9 → k−91 of KV4: 0.1% of the layer's pair work

rates q 0.057, k 0.065; cos to start q 0.68, k 0.69

- **query**
  - `+2.32` . Its more pressure than Montreal because of an ing⟪lor⟫ious
  - `+2.20` 18, as the scientists wrote in the study.⏎⏎⟪Equ⟫ipped
  - `+2.17` ⏎⏎Would love a comment every so often <<⏎⏎⟪Sh⟫ir
  - `+2.03` ic. A comprehensive list of possible causes for dis⟪per⟫ceptions
  - `+1.95`  for nuclear pore complex biogenesis in S. cere⟪vis⟫iae
- **key**
  - `+3.25` . Its more pressure than Montreal because of an ing⟪lor⟫ious
  - `+3.03` ⏎⏎Would love a comment every so often <<⏎⏎⟪Sh⟫ir
  - `+3.00` 18, as the scientists wrote in the study.⏎⏎⟪Equ⟫ipped
  - `+3.00` ic. A comprehensive list of possible causes for dis⟪per⟫ceptions
  - `+2.68`  off, giving the film its authenticity, also its⟪ imper⟫fections

### L14: q+88 of Q9 → k+88 of KV4: 0.1% of the layer's pair work

rates q 0.059, k 0.067; cos to start q 0.38, k 0.44

- **query**
  - `+2.38`  tends to happen in poorer countries with underdeveloped⟪ infra⟫structures
  - `+2.29`  segment are those that appeal to parents frst by⟪ id⟫en
  - `+2.07` ¦improve this answer⏎Backtesting and Back⟪C⟫asting
  - `+2.03` ation of optimal genetic similarity parameters for geographically distributed⟪ epidemi⟫ologic
  - `+1.96`  contaminated water to local water bodies. 3.⟪ Emp⟫loys
- **key**
  - `+3.30`  tends to happen in poorer countries with underdeveloped⟪ infra⟫structures
  - `+3.30`  segment are those that appeal to parents frst by⟪ id⟫en
  - `+3.16` Y⏎Site Menu ��⏎⏎Crimes Against⟪ Tour⟫ists
  - `+2.92`  aren't wellknown and second, none of his⟪ leg⟫acies
  - `+2.90`  a big deal and that they were forced into over⟪hyp⟫ing


## Sparse neuron cards: `split_relu_dec_hinge0.07_rate30_s4000_ref2k`

Per layer and side, the 3 live neurons firing on 10% of tokens or fewer with the most work, with each one's share of its side's work.

### L4: q+41 of Q8: rate 0.041, 0.27% of the side's work

- `+3.03`  something, typically to achieve an aim⏎⏎1.⟪ The⟫ condition
- `+2.90`  with?⏎The shy, book nerd character haha.⟪ The⟫ female
- `+2.82`  Download⏎Last checked : 21 Minutes ago!⏎⏎⟪The⟫ Fi
- `+2.78`  favs), trampoline time, obstacle course -⟪ the⟫ kids
- `+2.76`  time, targeted as an easy mark.⏎  •⟪ The⟫ location

### L4: q+108 of Q8: rate 0.061, 0.20% of the side's work

- `+3.19`  forecasting methods to predict(say daily data-whether⟪ S⟫&P
- `+3.01`  with this genre right now. Any ⟪s⟫uggestions
- `+2.90` Less Vocal)⏎  10. Shin•Se⟪ish⟫un
- `+2.69` rolactin excess⏎Dialysis therapy⏎⟪Ser⟫otonin
- `+2.66`  such as Speedway, Hess, Sunoco and Sus⟪ser⟫ have

### L4: q+105 of Q8: rate 0.060, 0.20% of the side's work

- `+3.94`  rubbish, refuse and hockey excrement.⏎⏎Lea⟪fl⟫and
- `+3.64` ⏎Dialysis therapy⏎Serotonin imbalance⏎⟪Le⟫uc
- `+3.63`  legs underneath.⏎⏎I chose a TV unit - the⟪ L⟫ACK
- `+3.59`  biogenesis in S. cerevisiae. e⟪L⟫IFE
- `+3.54` ae family. Lilies are part of the genus⟪ Lil⟫ium

### L4: k+34 of KV4: rate 0.065, 0.27% of the side's work

- `+3.37` ⏎⏎⏎Issue link:⏎⏎Contents of this Issue⏎⏎⏎Page⟪ ⟫29
- `+3.26`  Answers 9⏎⏎up vote 2 down vote⟪ accepted⟫⏎⏎
- `+3.21` cherichia coli Cluster Evaluation⏎⏎Cite This⟪ Article⟫⏎⏎⏎
- `+3.19` -forecasting/⏎⏎Other suggestions?⏎⏎share¦im⟪prove⟫ this
- `+3.10` 12,202pages on⏎this wiki⏎Add⟪ New⟫ Page

### L4: k+41 of KV4: rate 0.045, 0.27% of the side's work

- `+3.55`  at the end of school-based athletic games. "⟪The⟫ award
- `+3.52`  Business Management⏎⏎One’s perspective determines how they view⟪ the⟫ world
- `+3.50`  is..........can i connect to another Server through⟪ the⟫ internet
- `+3.33` anta military base in Ecuador from 18 September,⟪ the⟫ US
- `+3.32`  disabilities.⏎⏎Gabrielle Marion-Rivard,⟪ the⟫ film

### L4: k−101 of KV4: rate 0.062, 0.26% of the side's work

- `+3.83`  etc.. Distortion of this balance is detrimental⟪.⟫ For
- `+3.69`  surprising considering the society he was born and brought up⟪.⟫ Even
- `+3.67`  The word coach in reference to him is a compliment⟪.⟫ He
- `+3.60` perceptions of unknown cause" is a better term⟪.⟫ 
- `+3.55`  four. There was just a lot of unnecessary drama⟪.⟫ The

### L9: q+30 of Q12: rate 0.045, 0.17% of the side's work

- `+3.05`  inhibit your authentic self is going to be disrupted under⟪ the⟫ Uran
- `+2.95`  to make a better cocktail.⏎⏎Cocktails like⟪ the⟫ P
- `+2.89`  puts on full display the flaws and the replicas.⟪ The⟫ media
- `+2.88`  This is a healthy way for your writing process.⏎⏎⟪The⟫ objective
- `+2.83`  aren't obvious to the average Joe uploading videos to⟪ the⟫ site

### L9: q+19 of Q4: rate 0.055, 0.17% of the side's work

- `+2.95`  This is a healthy way for your writing process.⏎⏎⟪The⟫ objective
- `+2.76`  causing you to be for someone else.⏎⏎To comprehend⟪ the⟫ emotional
- `+2.71`  advent of Man and India is no aberration.⏎⟪The⟫ Biblical
- `+2.66` ) lawsuit against the Seattle Seahawks.⏎⏎We said that⟪ the⟫ argument
- `+2.66`  to the average Joe uploading videos to the site.⟪ The⟫ videos

### L9: q+1 of Q4: rate 0.058, 0.16% of the side's work

- `+2.53`  platform at the center of the flower, while C⟪yp⟫rip
- `+2.26` A: You can go back historically when [T⟪ul⟫sa
- `+2.21` ! Rock Lee⏎⏎I’ve reviewed themes for N⟪AR⟫UTO
- `+2.19`  progressive social worker named Laurent (Benoît G⟪ou⟫in
- `+1.95` ). An amphipathic helix in B⟪rl⟫1

### L9: k+13 of KV5: rate 0.059, 0.89% of the side's work

- `+3.41`  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary
- `+2.89`  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem
- `+2.75`  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term
- `+2.59`  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new
- `+2.46`  sun sets behind a smokestack in Kansas City.⏎⏎⟪The⟫ sun

### L9: k+20 of KV6: rate 0.053, 0.53% of the side's work

- `+1.88`  3 timeframes to roughly gauge bias of market⟪ now⟫.
- `+1.75` ⏎Site Menu ��⏎⏎Crimes Against Tour⟪ists⟫⏎⏎
- `+1.65` )⏎⏎Jim Fisher⏎⏎HOUSTON -- Recent acquisitions⟪ between⟫ major
- `+1.58` ? Probably you were under the influence of a Uran⟪us⟫ transit
- `+1.57` 3—March 2007⏎⏎⏎Escherich⟪ia⟫ coli

### L9: k+67 of KV4: rate 0.058, 0.50% of the side's work

- `+2.99` , last accessed July 7, 2020⟪,⏎⏎⟫Next
- `+2.49`  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin
- `+2.38`  legal issue and/or a location⏎⏎Find a Lawyer⟪⏎⏎⟫More
- `+2.28`  okay : Action, activity and the chance to play⟪⏎⏎⟫566
- `+2.24`  is Hall on wheels...⏎⏎It's almost as if⟪ Taylor⟫ Hall

### L14: q+21 of Q2: rate 0.050, 0.65% of the side's work

- `+6.95`  insight. The patient gradually progresses toward dementia and paralysis⟪.⏎⏎⟫P
- `+6.87`  sure, but that's no logic at all.⟪ "⟫Canadian
- `+6.81`  wiki⏎Add New Page⏎⏎Ad blocker interference detected⟪!⏎⏎⏎⏎⟫Oh
- `+6.79`  the very companies, who were responsible for his troubles⟪.⏎⏎⟫The
- `+6.78`  to be that person they look up to". ⟪⏎⏎⟫Tr

### L14: q+70 of Q12: rate 0.059, 0.19% of the side's work

- `+3.24`  communication) that members expect are called “conventions⟪”.⟫ Con
- `+3.07`  incorporated areas … everyone had their own zoning and ordinances⟪.⟫ In
- `+3.07`  by laser lithotripsy before endoscopic removal⟪.⟫ Most
- `+3.06`  service, meaning bringing their food to the table quickly⟪.⟫ The
- `+3.01`  a "psychiatric illness" or Alzheimer’s disease⟪.⟫ Symptoms

### L14: q+39 of Q2: rate 0.059, 0.16% of the side's work

- `+2.27`  to a movie made with them.⏎⏎Casting Marion⟪-R⟫iv
- `+2.04`  of different activities like translation of new proteins, ch⟪aper⟫one
- `+2.02`  their elegant, showy flowers. Both are ang⟪ios⟫perms
- `+2.00` )⏎  10. Shin•Seishun⟪ Son⟫om
- `+1.83`  epidemiology is not really to determine “whether such⟪ isol⟫ates

### L14: k+34 of KV7: rate 0.054, 0.46% of the side's work

- `+5.61`  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin
- `+5.51`  okay : Action, activity and the chance to play⟪⏎⏎⟫566
- `+4.87` ome dynamics and control of proteostasis⟪⏎⏎⟫Each
- `+4.77` 202pages on⏎this wiki⏎Add New Page⟪⏎⏎⟫Ad
- `+4.62` , last accessed July 7, 2020⟪,⏎⏎⟫Next

### L14: k+21 of KV1: rate 0.052, 0.41% of the side's work

- `+4.27`  Business Management⏎⏎One’s perspective determines how they view⟪ the⟫ world
- `+4.24`  would be easy to promise a solution to that in⟪ the⟫ context
- `+4.15`  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem
- `+4.05`  that showcase local high school teams. Each month,⟪ the⟫ units
- `+4.02`  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term

### L14: k+106 of KV1: rate 0.065, 0.32% of the side's work

- `+4.96`  okay : Action, activity and the chance to play⟪⏎⏎⟫566
- `+3.98`  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin
- `+3.94` -tech manufacturing approach could sell similar products at lower prices⟪.⏎⏎⟫In
- `+3.90` Gandhi, the patron saint of misogynists⟪⏎⏎⟫This
- `+3.82` , last accessed July 7, 2020⟪,⏎⏎⟫Next

