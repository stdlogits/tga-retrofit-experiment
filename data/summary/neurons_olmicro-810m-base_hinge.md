# The pole split as neurons: allenai/olmicro-810m-base

32 held-out documents, 512 tokens; 256 neurons per head (the `+` poles, then the `−`). A neuron is live if it fires on more than 0.001 of tokens.

## Fidelity

| run | decoder | λ | final layer KL (frozen) | e2e KL | e2e Δloss |
|---|---|---:|---:|---:|---:|
| `split_relu_rate1_s4000_ref2k` | fixed | 1 | 0.1097 | 0.0087 | +0.0094 |
| `split_relu_hinge0.07_rate1_s4000_ref2k` | fixed | 1 | 0.1049 | 0.0072 | +0.0084 |
| `split_relu_rate3_s4000_ref2k` | fixed | 3 | 0.2437 | 0.0190 | +0.0195 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | fixed | 3 | 0.2219 | 0.0154 | +0.0162 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | fixed | 10 | 0.3586 | 0.0250 | +0.0261 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | fixed | 30 | 0.4470 | 0.0303 | +0.0309 |

## Sparsity

Per side and head: neurons firing per token (of 256), the neurons carrying 90% of a token's written mass (over tokens where any fires), the share of tokens where none fires (silent), the mean rate, the dead share, first-token neurons per head (silent past `skip`, firing at the first position: not counted as dead), and the share of the side's neuron work in its top 3% of neurons; then dense neurons (rate over 50%) as a share of live ones and the share of the side's work they carry. Rates and work count positions past `skip`.

| run | layer | side | firing per token | carry 90% | silent | mean rate | dead | first-token per head | work in top 3% | dense / live | dense work |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `split_relu_rate1_s4000_ref2k` | L4 | q | 39.9 | 25.3 | 0.000 | 0.156 | 0.420 | 0.0 | 0.315 | 0.13 | 0.42 |
| `split_relu_rate1_s4000_ref2k` | L4 | k | 40.6 | 25.8 | 0.000 | 0.159 | 0.366 | 1.0 | 0.280 | 0.13 | 0.42 |
| `split_relu_rate1_s4000_ref2k` | L9 | q | 43.2 | 27.4 | 0.000 | 0.169 | 0.488 | 0.0 | 0.447 | 0.17 | 0.59 |
| `split_relu_rate1_s4000_ref2k` | L9 | k | 42.5 | 27.2 | 0.000 | 0.166 | 0.465 | 0.5 | 0.385 | 0.17 | 0.46 |
| `split_relu_rate1_s4000_ref2k` | L14 | q | 37.3 | 23.8 | 0.000 | 0.146 | 0.549 | 0.0 | 0.417 | 0.19 | 0.62 |
| `split_relu_rate1_s4000_ref2k` | L14 | k | 37.2 | 23.7 | 0.000 | 0.145 | 0.516 | 0.0 | 0.322 | 0.19 | 0.51 |
| `split_relu_hinge0.07_rate1_s4000_ref2k` | L4 | q | 40.2 | 24.9 | 0.000 | 0.157 | 0.010 | 0.0 | 0.301 | 0.06 | 0.40 |
| `split_relu_hinge0.07_rate1_s4000_ref2k` | L4 | k | 49.7 | 31.5 | 0.000 | 0.194 | 0.007 | 0.0 | 0.278 | 0.13 | 0.56 |
| `split_relu_hinge0.07_rate1_s4000_ref2k` | L9 | q | 42.9 | 26.7 | 0.000 | 0.168 | 0.002 | 0.0 | 0.448 | 0.06 | 0.54 |
| `split_relu_hinge0.07_rate1_s4000_ref2k` | L9 | k | 52.5 | 33.4 | 0.000 | 0.205 | 0.000 | 0.1 | 0.396 | 0.14 | 0.61 |
| `split_relu_hinge0.07_rate1_s4000_ref2k` | L14 | q | 37.4 | 22.9 | 0.000 | 0.146 | 0.048 | 0.0 | 0.433 | 0.07 | 0.55 |
| `split_relu_hinge0.07_rate1_s4000_ref2k` | L14 | k | 46.9 | 29.6 | 0.000 | 0.183 | 0.018 | 0.6 | 0.336 | 0.13 | 0.61 |
| `split_relu_rate3_s4000_ref2k` | L4 | q | 17.4 | 11.5 | 0.000 | 0.068 | 0.629 | 0.0 | 0.450 | 0.10 | 0.41 |
| `split_relu_rate3_s4000_ref2k` | L4 | k | 18.1 | 11.8 | 0.000 | 0.071 | 0.558 | 1.5 | 0.395 | 0.08 | 0.35 |
| `split_relu_rate3_s4000_ref2k` | L9 | q | 19.5 | 12.9 | 0.000 | 0.076 | 0.691 | 0.0 | 0.558 | 0.15 | 0.61 |
| `split_relu_rate3_s4000_ref2k` | L9 | k | 18.5 | 12.3 | 0.000 | 0.072 | 0.660 | 0.8 | 0.507 | 0.12 | 0.38 |
| `split_relu_rate3_s4000_ref2k` | L14 | q | 17.6 | 11.8 | 0.000 | 0.069 | 0.705 | 0.0 | 0.523 | 0.12 | 0.53 |
| `split_relu_rate3_s4000_ref2k` | L14 | k | 17.9 | 11.6 | 0.000 | 0.070 | 0.662 | 0.0 | 0.425 | 0.09 | 0.35 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L4 | q | 21.8 | 13.5 | 0.000 | 0.085 | 0.011 | 0.0 | 0.386 | 0.02 | 0.31 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L4 | k | 27.2 | 17.0 | 0.000 | 0.106 | 0.002 | 0.0 | 0.350 | 0.04 | 0.34 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L9 | q | 22.8 | 14.3 | 0.000 | 0.089 | 0.007 | 0.0 | 0.545 | 0.02 | 0.47 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L9 | k | 27.0 | 17.1 | 0.000 | 0.105 | 0.001 | 0.1 | 0.497 | 0.04 | 0.47 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L14 | q | 19.7 | 12.3 | 0.000 | 0.077 | 0.051 | 0.0 | 0.508 | 0.02 | 0.40 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L14 | k | 25.8 | 15.9 | 0.000 | 0.101 | 0.013 | 0.0 | 0.421 | 0.04 | 0.36 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L4 | q | 14.0 | 8.9 | 0.000 | 0.055 | 0.023 | 0.0 | 0.361 | 0.01 | 0.22 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L4 | k | 17.0 | 10.9 | 0.000 | 0.066 | 0.001 | 0.1 | 0.304 | 0.01 | 0.14 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L9 | q | 14.4 | 9.2 | 0.000 | 0.056 | 0.061 | 0.0 | 0.551 | 0.01 | 0.46 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L9 | k | 17.5 | 11.3 | 0.000 | 0.069 | 0.000 | 0.2 | 0.520 | 0.01 | 0.18 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L14 | q | 12.9 | 8.2 | 0.000 | 0.050 | 0.078 | 0.0 | 0.445 | 0.01 | 0.31 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L14 | k | 17.2 | 10.9 | 0.000 | 0.067 | 0.005 | 0.0 | 0.407 | 0.01 | 0.25 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L4 | q | 11.5 | 7.4 | 0.000 | 0.045 | 0.069 | 0.0 | 0.288 | 0.00 | 0.15 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L4 | k | 15.1 | 9.8 | 0.000 | 0.059 | 0.002 | 0.1 | 0.229 | 0.00 | 0.04 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L9 | q | 10.9 | 7.1 | 0.000 | 0.043 | 0.173 | 0.0 | 0.472 | 0.01 | 0.39 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L9 | k | 15.2 | 9.9 | 0.000 | 0.059 | 0.001 | 0.1 | 0.447 | 0.00 | 0.00 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L14 | q | 10.6 | 6.7 | 0.000 | 0.041 | 0.141 | 0.0 | 0.409 | 0.00 | 0.28 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L14 | k | 15.1 | 9.8 | 0.000 | 0.059 | 0.001 | 0.0 | 0.369 | 0.00 | 0.06 |

## Rates of live neurons

Quantiles of the live neurons' firing rates per side, the shares of live neurons firing on more than 7%, 10% and 50% of tokens, and the share of the side's work carried by live neurons firing on 10% or fewer.

| run | layer | side | p10 | p50 | p90 | max | > 7% | > 10% | > 50% | work ≤ 10% |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `split_relu_rate1_s4000_ref2k` | L4 | q | 0.006 | 0.267 | 0.537 | 1.000 | 0.71 | 0.68 | 0.13 | 0.07 |
| `split_relu_rate1_s4000_ref2k` | L4 | k | 0.005 | 0.222 | 0.562 | 1.000 | 0.65 | 0.62 | 0.13 | 0.07 |
| `split_relu_rate1_s4000_ref2k` | L9 | q | 0.020 | 0.336 | 0.574 | 1.000 | 0.82 | 0.81 | 0.17 | 0.01 |
| `split_relu_rate1_s4000_ref2k` | L9 | k | 0.013 | 0.302 | 0.611 | 1.000 | 0.78 | 0.76 | 0.17 | 0.03 |
| `split_relu_rate1_s4000_ref2k` | L14 | q | 0.011 | 0.313 | 0.650 | 1.000 | 0.79 | 0.77 | 0.19 | 0.02 |
| `split_relu_rate1_s4000_ref2k` | L14 | k | 0.008 | 0.286 | 0.627 | 1.000 | 0.73 | 0.70 | 0.19 | 0.04 |
| `split_relu_hinge0.07_rate1_s4000_ref2k` | L4 | q | 0.048 | 0.060 | 0.424 | 1.000 | 0.37 | 0.33 | 0.06 | 0.19 |
| `split_relu_hinge0.07_rate1_s4000_ref2k` | L4 | k | 0.052 | 0.064 | 0.613 | 1.000 | 0.39 | 0.33 | 0.13 | 0.20 |
| `split_relu_hinge0.07_rate1_s4000_ref2k` | L9 | q | 0.045 | 0.060 | 0.438 | 1.000 | 0.40 | 0.37 | 0.06 | 0.06 |
| `split_relu_hinge0.07_rate1_s4000_ref2k` | L9 | k | 0.049 | 0.063 | 0.637 | 0.998 | 0.40 | 0.35 | 0.14 | 0.09 |
| `split_relu_hinge0.07_rate1_s4000_ref2k` | L14 | q | 0.039 | 0.056 | 0.423 | 1.000 | 0.36 | 0.32 | 0.07 | 0.09 |
| `split_relu_hinge0.07_rate1_s4000_ref2k` | L14 | k | 0.047 | 0.061 | 0.584 | 1.000 | 0.36 | 0.31 | 0.13 | 0.11 |
| `split_relu_rate3_s4000_ref2k` | L4 | q | 0.004 | 0.049 | 0.500 | 1.000 | 0.45 | 0.42 | 0.10 | 0.13 |
| `split_relu_rate3_s4000_ref2k` | L4 | k | 0.003 | 0.036 | 0.470 | 1.000 | 0.40 | 0.38 | 0.08 | 0.13 |
| `split_relu_rate3_s4000_ref2k` | L9 | q | 0.007 | 0.190 | 0.576 | 1.000 | 0.60 | 0.57 | 0.15 | 0.04 |
| `split_relu_rate3_s4000_ref2k` | L9 | k | 0.004 | 0.115 | 0.539 | 0.995 | 0.56 | 0.52 | 0.12 | 0.08 |
| `split_relu_rate3_s4000_ref2k` | L14 | q | 0.006 | 0.172 | 0.551 | 1.000 | 0.60 | 0.56 | 0.12 | 0.05 |
| `split_relu_rate3_s4000_ref2k` | L14 | k | 0.004 | 0.123 | 0.486 | 1.000 | 0.54 | 0.52 | 0.09 | 0.07 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L4 | q | 0.041 | 0.055 | 0.109 | 1.000 | 0.15 | 0.10 | 0.02 | 0.42 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L4 | k | 0.049 | 0.060 | 0.222 | 1.000 | 0.21 | 0.12 | 0.04 | 0.41 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L9 | q | 0.040 | 0.055 | 0.180 | 1.000 | 0.15 | 0.11 | 0.02 | 0.23 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L9 | k | 0.047 | 0.060 | 0.195 | 1.000 | 0.21 | 0.12 | 0.04 | 0.27 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L14 | q | 0.033 | 0.053 | 0.096 | 1.000 | 0.17 | 0.10 | 0.02 | 0.32 |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L14 | k | 0.043 | 0.061 | 0.206 | 1.000 | 0.27 | 0.12 | 0.04 | 0.33 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L4 | q | 0.035 | 0.051 | 0.063 | 1.000 | 0.03 | 0.01 | 0.01 | 0.74 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L4 | k | 0.047 | 0.060 | 0.073 | 1.000 | 0.14 | 0.02 | 0.01 | 0.74 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L9 | q | 0.035 | 0.052 | 0.064 | 1.000 | 0.04 | 0.02 | 0.01 | 0.48 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L9 | k | 0.045 | 0.059 | 0.072 | 0.900 | 0.12 | 0.03 | 0.01 | 0.49 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L14 | q | 0.028 | 0.050 | 0.066 | 1.000 | 0.06 | 0.01 | 0.01 | 0.62 |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L14 | k | 0.041 | 0.060 | 0.077 | 1.000 | 0.18 | 0.02 | 0.01 | 0.66 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L4 | q | 0.030 | 0.047 | 0.058 | 1.000 | 0.01 | 0.00 | 0.00 | 0.85 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L4 | k | 0.046 | 0.058 | 0.070 | 0.625 | 0.10 | 0.01 | 0.00 | 0.86 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L9 | q | 0.032 | 0.049 | 0.060 | 1.000 | 0.01 | 0.01 | 0.01 | 0.61 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L9 | k | 0.045 | 0.058 | 0.069 | 0.461 | 0.09 | 0.01 | 0.00 | 0.64 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L14 | q | 0.025 | 0.046 | 0.061 | 1.000 | 0.02 | 0.01 | 0.00 | 0.68 |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L14 | k | 0.040 | 0.058 | 0.071 | 0.940 | 0.11 | 0.01 | 0.00 | 0.72 |

## The decoder

Over live neurons: cos of each write direction to its start (`±e_c`); the mirror cos of a channel's two neurons (1 at the start) where both live; and each neuron's largest |cos| with another neuron's direction in its head, apart from its mirror partner (0 for the fixed decoder). Medians, with the 90th percentile of the overlap.

| run | layer | side | cos to start | mirror cos (both live) | overlap med (p90) |
|---|---|---|---:|---:|---:|
| `split_relu_rate1_s4000_ref2k` | L4 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_rate1_s4000_ref2k` | L4 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_rate1_s4000_ref2k` | L9 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_rate1_s4000_ref2k` | L9 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_rate1_s4000_ref2k` | L14 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_rate1_s4000_ref2k` | L14 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate1_s4000_ref2k` | L4 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate1_s4000_ref2k` | L4 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate1_s4000_ref2k` | L9 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate1_s4000_ref2k` | L9 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate1_s4000_ref2k` | L14 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate1_s4000_ref2k` | L14 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_rate3_s4000_ref2k` | L4 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_rate3_s4000_ref2k` | L4 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_rate3_s4000_ref2k` | L9 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_rate3_s4000_ref2k` | L9 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_rate3_s4000_ref2k` | L14 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_rate3_s4000_ref2k` | L14 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L4 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L4 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L9 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L9 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L14 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate3_s4000_ref2k` | L14 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L4 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L4 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L9 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L9 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L14 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate10_s4000_ref2k` | L14 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L4 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L4 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L9 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L9 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L14 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_hinge0.07_rate30_s4000_ref2k` | L14 | k | 1.00 | 1.00 | 0.00 (0.00) |

## Pair cards: `split_relu_rate3_s4000_ref2k`

The query–key pairs with the most net work in each layer: the query neuron's top contexts, then the key neuron's. `±c` names the axis a neuron started on.

### L4: q−47 of Q12 → k−47 of KV6: 1.2% of the layer's pair work

rates q 0.987, k 0.709; cos to start q 1.00, k 1.00

- **query**
  - `+5.72`  of unknown cause" is a better term. ⟪1⟫.⏎
  - `+5.48`  allow Youtube and users to create customized television-style channels⟪ of⟫ their
  - `+5.40`  to help the process. If bacteria infect the non⟪-moving⟫ saliva
  - `+5.39`  because they are more likely to be relaxed and off⟪ guard⟫—and
  - `+5.39`  after decades of debate and proselytizing about⟪ e⟫-learning
- **key**
  - `+2.70`  have not come across a song that IS tied to⟪ the⟫ series
  - `+2.51`  a disaster waiting to implode. Put those two into⟪ the⟫ sm
  - `+2.51`  in 2009. As an active user of⟪ the⟫ site
  - `+2.47`  on by human-induced climate change is killing humans around⟪ the⟫ world
  - `+2.46`  one is going to mourn Donald Sterling's departure from⟪ the⟫ NBA

### L4: q−47 of Q13 → k−47 of KV6: 0.9% of the layer's pair work

rates q 1.000, k 0.709; cos to start q 1.00, k 1.00

- **query**
  - `+8.69` ⏎Site Menu ��⏎⏎Crimes Against Tour⟪ists⟫⏎⏎
  - `+8.69`  list of top markets for growth that you had a⟪ dispute⟫ with
  - `+8.49` , can be a daunting task. Management will always⟪ state⟫ that
  - `+8.44`  of the very companies, who were responsible for his⟪ troubles⟫.⏎⏎
  - `+8.44`  duct (25%). These stones give rise to a⟪ progression⟫ of
- **key**
  - `+2.70`  have not come across a song that IS tied to⟪ the⟫ series
  - `+2.51`  a disaster waiting to implode. Put those two into⟪ the⟫ sm
  - `+2.51`  in 2009. As an active user of⟪ the⟫ site
  - `+2.47`  on by human-induced climate change is killing humans around⟪ the⟫ world
  - `+2.46`  one is going to mourn Donald Sterling's departure from⟪ the⟫ NBA

### L4: q+105 of Q3 → k+105 of KV1: 0.9% of the layer's pair work

rates q 1.000, k 0.637; cos to start q 1.00, k 1.00

- **query**
  - `+4.83`  the poem on Gandhi by the young poet, Ms⟪ Me⟫ena
  - `+4.48` , rubbish, refuse and hockey excrement.⏎⏎Le⟪a⟫fl
  - `+4.30`  2007;13(3):520.⏎⟪AMA⟫ Johnson
  - `+4.30`  but to set ground rules. Sophie (Mél⟪issa⟫ D
  - `+4.28` ). An amphipathic helix in B⟪rl⟫1
- **key**
  - `+4.88`  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem
  - `+4.38`  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new
  - `+4.37`  works. It's what we're used to."⏎⏎⟪The⟫ Mart
  - `+4.33`  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary
  - `+4.32`  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary

### L4: q+73 of Q14 → k+73 of KV7: 0.8% of the layer's pair work

rates q 1.000, k 0.797; cos to start q 1.00, k 1.00

- **query**
  - `+7.36` perceptions that cause schizophrenia is shown in the table⟪ below⟫.⏎⏎
  - `+7.26`  the melodies between the girls hurt my ears a lot⟪ (⟫especially
  - `+7.09`  inspiration comes from the importance of branding and culture.⟪ "⟫I
  - `+7.08`  were more epidemiologically meaningful than the original cluster remains⟪ unclear⟫,
  - `+7.00`  change-related heat impacts from natural trends. Results showed⟪ that⟫,
- **key**
  - `+4.20`  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary
  - `+4.19`  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new
  - `+4.16`  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem
  - `+4.00`  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term
  - `+3.99`  you when best to take si and what dosage?⏎⏎⟪I⟫ have

### L9: q−58 of Q13 → k−58 of KV6: 3.7% of the layer's pair work

rates q 1.000, k 0.000; cos to start q 1.00, k 1.00

- **query**
  - `+8.77`  has a solid column in the center of the flower⟪ that⟫ holds
  - `+8.63`  go out for 2-6 days at a⟪ time⟫ as
  - `+8.55`  I put a fat washer on top of each bolt⟪,⟫ since
  - `+8.50` , leading to dissemination of highly similar but nonident⟪ical⟫ clones
  - `+8.43`  their feelings. Both live at a residential center run⟪ by⟫ a
- **key**
  - first-token neuron: fires at position 0 only, mean activation 13.06

### L9: q−58 of Q12 → k−58 of KV6: 3.7% of the layer's pair work

rates q 1.000, k 0.000; cos to start q 1.00, k 1.00

- **query**
  - `+7.87`  I think it would be less secure of all options⟪ --⟫ I
  - `+7.61`  research effort. You should start with the following points⟪:⏎⏎⟫ 
  - `+7.60`  those kids by making lemonade and specialty drinks,⟪ as⟫ well
  - `+7.58`  top of this page. I've reposted it⟪ below⟫.⏎⏎
  - `+7.54`  by the young poet, Ms Meena Knadas⟪amy⟫.
- **key**
  - first-token neuron: fires at position 0 only, mean activation 13.06

### L9: q−105 of Q4 → k−105 of KV2: 1.9% of the layer's pair work

rates q 1.000, k 0.000; cos to start q 1.00, k 1.00

- **query**
  - `+14.82`  ‘civilian’ contractors. The Palanqu⟪ero⟫ air
  - `+14.27`  • Drill⏎⏎Total Cost: $140⏎⏎C⟪ubby⟫ inspiration
  - `+14.16`  to mention players here before Burke arrived such as bl⟪ake⟫,
  - `+14.08` -instruments such as forceps, basket sna⟪res⟫,
  - `+13.99` (2) combine 3 months forecasting and back⟪casting⟫(reverse
- **key**
  - first-token neuron: fires at position 0 only, mean activation 6.78

### L9: q−105 of Q5 → k−105 of KV2: 1.7% of the layer's pair work

rates q 1.000, k 0.000; cos to start q 1.00, k 1.00

- **query**
  - `+14.71`  can be too hard to find. But with Mart⟪ell⟫ TV
  - `+14.22`  $218,202. This possibility could regain Guill⟪ermo⟫’s
  - `+14.03`  when she pulls Martin out of the choir and the⟪ residential⟫ home
  - `+14.02`  should most likely have a very good idea how much⟪ data⟫ you
  - `+14.00`  you to be for someone else.⏎⏎To comprehend the⟪ emotional⟫ response
- **key**
  - first-token neuron: fires at position 0 only, mean activation 6.78

### L14: q+23 of Q3 → k−23 of KV1: 1.5% of the layer's pair work

rates q 0.995, k 0.991; cos to start q 1.00, k 1.00

- **query**
  - `+7.53` 250 US military operatives now officially in Colombia to ⟪800⟫ plus
  - `+7.51`  had a vision to change the world. Then we⟪ said⟫ '
  - `+7.29`  unit. ($50)⏎⏎⏎  • Drill⏎⏎Total⟪ Cost⟫:
  - `+7.24` 's like one big, ongoing Outlander movie or⟪ something⟫.
  - `+7.19`  in the admin welcome message at the top of this⟪ page⟫.
- **key**
  - `+5.85`  ¦ Salivary Gland⏎Salivary⟪ Stones⟫⏎⏎
  - `+5.65` -21, 2015 Portland, OR⏎⏎⟪Center⟫ for
  - `+5.63`  of “Schizophrenia”⏎⏎Excerpted from⟪ Nutrition⟫ and
  - `+5.58`  association is established.⏎⏎The style of writing, the⟪ tone⟫ of
  - `+5.51`  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy

### L14: q+66 of Q7 → k+66 of KV3: 1.2% of the layer's pair work

rates q 0.928, k 0.352; cos to start q 1.00, k 1.00

- **query**
  - `+9.17` One of the film’s flaws is actually how good⟪-hearted⟫ everyone
  - `+8.30`  (1). However, whether the subclusters shown⟪ by⟫ their
  - `+8.05`  and his prices were forced to fall. In order⟪ for⟫ Guill
  - `+7.93` , I set up the desk, lined it up⟪ with⟫ the
  - `+7.54`  with news and information using internet video, has partnered⟪ with⟫ Mart
- **key**
  - `+6.21` itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s
  - `+5.93` . Everyone is living together at Fraser's Ridge.⟪ Jamie⟫ gets
  - `+5.79`  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy
  - `+5.39`  with c-store development and site-assessment consultant Jim⟪ Fisher⟫ of
  - `+5.34` (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et

### L14: q−30 of Q11 → k−30 of KV5: 1.1% of the layer's pair work

rates q 1.000, k 0.694; cos to start q 1.00, k 1.00

- **query**
  - `+8.45` -Related Deaths to Climate Change⏎⏎The sun sets⟪ behind⟫ a
  - `+8.31`  and trying to build a team that is meant for⟪ vintage⟫-era
  - `+8.25` ; it's about who plays hard and applies themselves⟪,"⟫ Jed
  - `+8.21`  Manta military base in Ecuador from 18 September⟪,⟫ the
  - `+8.19` th Birthday!⏎⏎On April 1st, little⟪ Miss⟫ Gr
- **key**
  - `+4.52`  copy the desired format.⏎⏎EID Johnson JR.⟪ Es⟫cher
  - `+4.35`  "Tru Society" and their clothing line "⟪Auf⟫stand
  - `+4.02`  variables like this. –  chrisaycock⟪ Jan⟫ 
  - `+3.98`  it's about who plays hard and applies themselves,"⟪ Jed⟫nor
  - `+3.96`  of heat-related deaths to continue to grow if we⟪ dont⟫ do

### L14: q+63 of Q12 → k+63 of KV6: 1.0% of the layer's pair work

rates q 0.878, k 0.659; cos to start q 1.00, k 1.00

- **query**
  - `+5.07`  L L 2 0 1 4⟪ Each⟫ location
  - `+4.75`  arrived such as blake, mayers, finger⟪,⟫ st
  - `+4.50`  sun sets behind a smokestack in Kansas City.⏎⏎⟪The⟫ sun
  - `+4.46` , our perceptions are clouded by expectations.⏎⏎The⟪ customary⟫ forms
  - `+4.34` . Having a Uranus transit for your Venus an⟪ abrupt⟫ love
- **key**
  - `+4.24`  Entrepreneurs. Trevoy's inspiration comes from⟪ the⟫ importance
  - `+4.02`  sun sets behind a smokestack in Kansas City.⏎⏎⟪The⟫ sun
  - `+3.82`  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary
  - `+3.82`  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem
  - `+3.81`  Ph.D., M.D.⏎Our grateful acknowledgement to⟪ the⟫ Princeton


## Pair cards: `split_relu_hinge0.07_rate30_s4000_ref2k`

The query–key pairs with the most net work in each layer: the query neuron's top contexts, then the key neuron's. `±c` names the axis a neuron started on.

### L4: q−47 of Q12 → k−47 of KV6: 1.3% of the layer's pair work

rates q 0.948, k 0.575; cos to start q 1.00, k 1.00

- **query**
  - `+4.28`  series forecasting methods to predict(say daily data-⟪whether⟫ S
  - `+4.14`  I have not come across a song that IS tied⟪ to⟫ the
  - `+4.07`  after decades of debate and proselytizing about⟪ e⟫-learning
  - `+4.04`  solar tiny house article is probably one of the worst⟪ i⟫'ve
  - `+4.03`  inherently unpredictable?⏎⏎Often times a transit of Uranus⟪ will⟫ take
- **key**
  - `+2.49`  have not come across a song that IS tied to⟪ the⟫ series
  - `+2.48`  or readers’ needs such that an association is established⟪.⏎⏎⟫The
  - `+2.48`  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem
  - `+2.44`  engaging young couple, who happen to have intellectual disabilities⟪.⏎⏎⟫Gab
  - `+2.40`  shape, and has tons of space inside the desktop⟪.⏎⏎⟫IKE

### L4: q+105 of Q3 → k+105 of KV1: 1.3% of the layer's pair work

rates q 1.000, k 0.480; cos to start q 1.00, k 1.00

- **query**
  - `+5.84` , refuse and hockey excrement.⏎⏎Leafl⟪and⟫ is
  - `+5.72`  the poem on Gandhi by the young poet, Ms⟪ Me⟫ena
  - `+5.66`  I believe I know what people want."⏎⏎Warrior⟪ Works⟫,
  - `+5.51`  books of this year was Faking Normal by Courtney⟪ C⟫.
  - `+5.51` . The INSEKT bureau +WORK from B⟪uis⟫jes
- **key**
  - `+3.66`  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new
  - `+3.60`  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem
  - `+3.55`  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary
  - `+3.29`  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary
  - `+3.28`  manufacturing approach could sell similar products at lower prices.⏎⏎⟪In⟫ addition

### L4: q−47 of Q13 → k−47 of KV6: 1.3% of the layer's pair work

rates q 0.985, k 0.575; cos to start q 1.00, k 1.00

- **query**
  - `+5.11`  the Editor: Gupta et al. raise important issues⟪ regarding⟫ molecular
  - `+4.85`  and cultural needs that set them apart from each other⟪ and⟫ from
  - `+4.79` The Problem of Crimes Against Tourists⏎⏎This guide⟪ addresses⟫ tourist
  - `+4.78`  coming months.⏎⏎CSP Daily News spent some time⟪ with⟫ c
  - `+4.75`  detected!⏎⏎⏎⏎Oh boy. Its a disaster 6⟪ games⟫ in
- **key**
  - `+2.49`  have not come across a song that IS tied to⟪ the⟫ series
  - `+2.48`  or readers’ needs such that an association is established⟪.⏎⏎⟫The
  - `+2.48`  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem
  - `+2.44`  engaging young couple, who happen to have intellectual disabilities⟪.⏎⏎⟫Gab
  - `+2.40`  shape, and has tons of space inside the desktop⟪.⏎⏎⟫IKE

### L4: q+105 of Q2 → k+105 of KV1: 1.0% of the layer's pair work

rates q 0.999, k 0.480; cos to start q 1.00, k 1.00

- **query**
  - `+4.16`  to buy and read Rita Banerji's book⟪ "⟫Sex
  - `+4.15`  help you analyze your local problem. Finally, it⟪ provides⟫ a
  - `+4.15`  climate change-related heat impacts from natural trends. Results⟪ showed⟫ that
  - `+4.10`  out of the way, we can get down to⟪ why⟫ eggs
  - `+4.07`  for impoverished kids in India.⏎⏎Martin’s mother,⟪ Claire⟫ (
- **key**
  - `+3.66`  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new
  - `+3.60`  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem
  - `+3.55`  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary
  - `+3.29`  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary
  - `+3.28`  manufacturing approach could sell similar products at lower prices.⏎⏎⟪In⟫ addition

### L9: q−58 of Q13 → k−58 of KV6: 4.3% of the layer's pair work

rates q 1.000, k 0.303; cos to start q 1.00, k 1.00

- **query**
  - `+4.01`  leaves, or from slender roots that sprout leaves⟪ from⟫ the
  - `+3.97`  inside the birch veneer is a cavity filled⟪ with⟫ with
  - `+3.89`  their feelings. Both live at a residential center run⟪ by⟫ a
  - `+3.79`  a high level of service, meaning bringing their food⟪ to⟫ the
  - `+3.77`  neither public funds for a stadium nor favorable tax treatment⟪ for⟫ the
- **key**
  - `+1.88` logical influence. Having a Uranus transit for your⟪ Venus⟫ an
  - `+1.87`  then you want to incorporate the amount of data that⟪ covers⟫ different
  - `+1.75`  what I've read your body might react slightly better⟪ taking⟫ them
  - `+1.73`  book (if not, what’s your favorite book⟪ now⟫?)⏎
  - `+1.68` 'll need to convert your energy to use regular⟪ appliances⟫⏎⏎

### L9: q−32 of Q4 → k−32 of KV2: 4.3% of the layer's pair work

rates q 1.000, k 0.143; cos to start q 1.00, k 1.00

- **query**
  - `+4.92`  books of this year was Faking Normal by Courtney⟪ C⟫.
  - `+4.75` -instruments such as forceps, basket sna⟪res⟫,
  - `+4.57` , with ‘responsibility’ for the Caribbean,⟪ Central⟫ and
  - `+4.49` , or moth orchids, have a toothed⟪ platform⟫ at
  - `+4.40`  I believe I know what people want."⏎⏎Warrior⟪ Works⟫,
- **key**
  - `+1.94`  vintage-era hockey. What-the-#@!%⟪#⟫ is
  - `+1.64`  Brazil kind of revs away from the atypical⟪ idol⟫ sound
  - `+1.57`  my elbo height at 45”. Without its⟪ legs⟫,
  - `+1.52`  the Uranus transit.⏎⏎Some common manifestations of ⟪ด⟫ู
  - `+1.50` : Haag and Sons⏎⏎Making a living off⟪ of⟫ fishing

### L9: q+117 of Q12 → k+117 of KV6: 2.6% of the layer's pair work

rates q 0.996, k 0.090; cos to start q 1.00, k 1.00

- **query**
  - `+2.43`  research effort. You should start with the following points⟪:⏎⏎⟫ 
  - `+2.40`  I think it would be less secure of all options⟪ --⟫ I
  - `+2.31`  probability, depending on the epidemiologic context (e⟪.g⟫.,
  - `+2.26`  in S. cerevisiae. eLIFE⟪.⟫ 
  - `+2.26`  those kids by making lemonade and specialty drinks,⟪ as⟫ well
- **key**
  - `+2.92`  meals. The size and number, as well as⟪,⟫ symptoms
  - `+2.82`  as more as side main).  Listening to this⟪ though⟫ fits
  - `+2.77`  agree more, and rest assured, as your friends⟪'/⟫family
  - `+2.64` ynamics and control of proteostasis⏎⏎Each cell⟪ ⟫must
  - `+2.50`  go by incredibly quickly and painstakingly slow all that⟪ same⟫ time

### L9: q+65 of Q5 → k+65 of KV2: 2.3% of the layer's pair work

rates q 0.999, k 0.000; cos to start q 1.00, k 1.00

- **query**
  - `+3.54`  their 40s or 50s.⏎Increased⟪ behavioral⟫ deterioration
  - `+3.49`  Lilies grow from fleshy bulbs comprised of⟪ overlapping⟫ scales
  - `+3.38`  and socially conscious, running a school for impoverished kids⟪ in⟫ India
  - `+3.33`  you want to incorporate the amount of data that covers⟪ different⟫ market
  - `+3.32`     FSH is released at the start of the⟪ menstrual⟫ cycle
- **key**
  - first-token neuron: fires at position 0 only, mean activation 3.57

### L14: q+23 of Q3 → k+23 of KV1: 4.0% of the layer's pair work

rates q 1.000, k 0.476; cos to start q 1.00, k 1.00

- **query**
  - `+6.07`  cause is what I call the action/activity conund⟪rum⟫.⏎⏎⏎
  - `+5.64`  There's a difference between being kid tolerant and kid⟪ friendly⟫."
  - `+5.45` : You sound optimistic and pessimistic at the same⟪ time⟫.⏎⏎
  - `+5.44` ps d'etat in Latin America since 200⟪0⟫:
  - `+5.42` keiyaku no Cinderella” by a long⟪ shot⟫.⏎⏎
- **key**
  - `+4.84` ., localized vs. multistate clusters). Even⟪ <⟫100
  - `+4.58`  The truth is, it was a long time coming⟪ --⟫ his
  - `+4.37`  hinting at the joys of a Christmas to come⟪?⏎⏎⏎⟫Of
  - `+4.30` oco and Susser have fueled speculation about where growth⟪--⟫both
  - `+3.91`  defenceman Taylor Doherty is also going⟪ --⟫ score

### L14: q−28 of Q15 → k−28 of KV7: 2.7% of the layer's pair work

rates q 1.000, k 0.446; cos to start q 1.00, k 1.00

- **query**
  - `+8.17` on, amantadine, anti-viral⟪ drugs⟫⏎
  - `+7.98` 2. Otona wa Wakatte Kuren⟪ai⟫⏎⏎
  - `+7.92` , include⏎⏎Factors Contributing to Crimes Against Tour⟪ists⟫⏎⏎⏎
  - `+7.72` ⏎    5006 Bergen⏎  • Postal⟪ Address⟫⏎
  - `+7.56`  to Reconsider Building a Solar-Powered Tiny⟪ House⟫⏎⏎
- **key**
  - `+4.86`  okay : Action, activity and the chance to play⟪⏎⏎⟫566
  - `+4.31`  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin
  - `+4.22`  of this Issue⏎⏎⏎Page 29 of 75⟪⏎⏎⟫2
  - `+4.15` 's do it!' and then it happened". ⟪⏎⏎⟫Two
  - `+4.11` , last accessed July 7, 2020⟪,⏎⏎⟫Next

### L14: q−30 of Q11 → k−30 of KV5: 2.4% of the layer's pair work

rates q 0.996, k 0.338; cos to start q 1.00, k 1.00

- **query**
  - `+4.28` , has partnered with Martell Brothers Studios to distribute⟪ their⟫ video
  - `+4.17` . Along with it was a list of top markets⟪ for⟫ growth
  - `+4.09`  process was not only efficient but was also effective in⟪ reducing⟫ errors
  - `+4.02`  However, whether the subclusters shown by their second⟪-round⟫ PF
  - `+4.00`  Ben's responses called out in each section of⟪ the⟫ article
- **key**
  - `+4.76`  "Tru Society" and their clothing line "⟪Auf⟫stand
  - `+3.98`  copy the desired format.⏎⏎EID Johnson JR.⟪ Es⟫cher
  - `+3.90`  of heat-related deaths to continue to grow if we⟪ dont⟫ do
  - `+3.67`  But bringing back the raw egg, by convincing a⟪ bar⟫ or
  - `+3.61` etics and mathematical modeling. Although⟪ budding⟫ yeast

### L14: q−87 of Q13 → k−87 of KV6: 2.1% of the layer's pair work

rates q 0.957, k 0.407; cos to start q 1.00, k 1.00

- **query**
  - `+4.43`  process was not only efficient but was also effective in⟪ reducing⟫ errors
  - `+4.35`  application to allow Youtube and users to create customized television⟪-style⟫ channels
  - `+4.18`  entirely different. One such root cause is what I⟪ call⟫ the
  - `+4.14`  Meathead of the Game award that's given to⟪ individual⟫ children
  - `+4.08`  or listener. These associations increase the effective impact of⟪ your⟫ message
- **key**
  - `+4.76`  difference between these two concepts. In this analogy,⟪ activity⟫ is
  - `+4.65` March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation
  - `+4.43`  an interactive relationship among tourists, local businesses, and⟪ host⟫ governments
  - `+4.31`  heights beyond imagination. Tru Def and Trevoy⟪ Pointer⟫ have
  - `+4.13`  illness is small, can be a daunting task.⟪ Management⟫ will


## Sparse neuron cards: `split_relu_rate3_s4000_ref2k`

Per layer and side, the 3 live neurons firing on 10% of tokens or fewer with the most work, with each one's share of its side's work.

### L4: q+108 of Q8: rate 0.087, 0.26% of the side's work

- `+5.51`  with this genre right now. Any ⟪s⟫uggestions
- `+5.47` ting any acute infection by the administration of antibiotics and⟪ s⟫ialog
- `+5.22`  forecasting methods to predict(say daily data-whether⟪ S⟫&P
- `+4.98` rolactin excess⏎Dialysis therapy⏎⟪Ser⟫otonin
- `+4.95`  the best know cocktails that use eggs are flips,⟪ s⟫ours

### L4: q+95 of Q8: rate 0.062, 0.20% of the side's work

- `+5.44` , colton orr, exelby,⟪ com⟫ato
- `+5.30` ⏎⏎Less Well-known⏎Psychomotor epilepsy⏎⟪C⟫ere
- `+5.12` :⏎⏎Q: In CSP magazine earlier this year [⟪C⟫SP
- `+5.09` 3 surveillance and E3 early warning aircraft, and⟪ C⟫17
- `+5.02`  it goes into a land of mush. This mush⟪ c⟫logged

### L4: q−33 of Q8: rate 0.092, 0.19% of the side's work

- `+5.06`  Therefore a Jupiter transit can bring you blessings of the⟪ items⟫ is
- `+5.03`  of the choir and the residential home to stop the⟪ relationship⟫ between
- `+4.92` cherichia coli Cluster Evaluation⏎⏎Cite This⟪ Article⟫⏎⏎⏎
- `+4.61`  users."⏎⏎Martell Brothers Studios' Indiegogo⟪ project⟫ is
- `+4.59` ?⏎I'll never read the Lord of the Rings⟪ books⟫,

### L4: k+108 of KV4: rate 0.091, 0.27% of the side's work

- `+4.42`  forecasting methods to predict(say daily data-whether⟪ S⟫&P
- `+4.06`  the best know cocktails that use eggs are flips,⟪ s⟫ours
- `+3.91`  such as Speedway, Hess, Sunoco and Sus⟪ser⟫ have
- `+3.71`  there a website to advise you when best to take⟪ si⟫ and
- `+3.62`  and passion as to push their brand "Tru⟪ Society⟫"

### L4: k+95 of KV4: rate 0.068, 0.20% of the side's work

- `+3.96` , colton orr, exelby,⟪ com⟫ato
- `+3.65`  Albany, SUNY⏎Site Menu ��⏎⏎⟪Cr⟫imes
- `+3.60` ⏎⏎Less Well-known⏎Psychomotor epilepsy⏎⟪C⟫ere
- `+3.53` 3 surveillance and E3 early warning aircraft, and⟪ C⟫17
- `+3.49` Other suggestions?⏎⏎share¦improve this question⏎⟪Care⟫ful

### L4: k+103 of KV4: rate 0.040, 0.19% of the side's work

- `+3.53`  phase in US global militarization / FRFI ⟪211⟫ Oct
- `+3.30` @uib.no⏎  • Phone+47 ⟪55⟫ 
- `+2.96`  logo onto your blog.⏎3. Answer the ⟪10⟫ questions
- `+2.93`  GALANT A-leg can reach a height of ⟪35⟫-
- `+2.88` ⏎⏎Crimes Against Tourists⏎⏎Guide No.⟪26⟫ (

### L9: q+43 of Q2: rate 0.085, 0.08% of the side's work

- `+5.23`  and a long-distance relationship with boyfriend Raphael (S⟪é⟫bast
- `+5.18`  such as Speedway, Hess, Sunoco and Sus⟪ser⟫ have
- `+5.06` )⏎  10. Shin•Seishun⟪ Son⟫om
- `+4.95` rolactin excess⏎Dialysis therapy⏎⟪Ser⟫otonin
- `+4.92`  of overlapping scales, and some develop underground stems called⟪ st⟫ol

### L9: q+39 of Q2: rate 0.085, 0.07% of the side's work

- `+5.35` # is primeau, colton orr,⟪ ex⟫el
- `+4.91` 3—March 2007⏎⏎⏎Escherich⟪ia⟫ coli
- `+4.82`  imbalance⏎Leucine, histidine imbalance⏎⟪Inter⟫fer
- `+4.70`  that I could keep the desktop clear. The IN⟪SE⟫KT
- `+4.39`  are those that appeal to parents frst by id⟪en⟫-

### L9: q+21 of Q2: rate 0.077, 0.07% of the side's work

- `+5.58`  only)⏎  6. Go! Go!⟪ Here⟫ We
- `+4.96`  he naturally made a huge move by participating in a⟪ fre⟫estyle
- `+4.85`  These are classified as terrestrial. Lilies grow from⟪ f⟫les
- `+4.77` ria Hypothyroidism⏎Drug intoxications⏎⟪F⟫olic
- `+4.66`  body then kick starts production of FSH (F⟪ol⟫lic

### L9: k+65 of KV2: rate 0.018, 1.79% of the side's work

- `+1.84` ⏎⏎12,202pages on⏎this wiki⏎⟪Add⟫ New
- `+1.55` armed livestock. 5. Fails toha⟪ag⟫and
- `+1.49`  issues regarding molecular profiling as an epidemiologic tool (⟪1⟫).
- `+1.28` elle’ tale of first love is hard to resist⟪⏎⏎⟫Gab
- `+1.23`  the family segment are those that appeal to parents fr⟪st⟫ by

### L9: k−2 of KV5: rate 0.044, 1.00% of the side's work

- `+3.33` ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group
- `+3.30`  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary
- `+3.24`  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new
- `+3.20` ? What are the implications of making this decision?⏎⏎⟪The⟫ Real
- `+3.15`  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same

### L9: k+71 of KV1: rate 0.052, 0.48% of the side's work

- `+2.29`  closely related that the probability of their deriving immediately from⟪ the⟫ same
- `+2.19`  to ensure an increase in value or economic efficiency for⟪ the⟫ company
- `+2.19`  research community and for biomedical applications.⏎⏎In⟪ the⟫ News
- `+2.16`  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new
- `+2.07`  be set up a VPN back to your network in⟪ the⟫ USA

### L14: q+88 of Q9: rate 0.065, 0.14% of the side's work

- `+3.01`  tends to happen in poorer countries with underdeveloped⟪ infra⟫structures
- `+2.96` /pop music analogy, does this mean Sidney Crosby is⟪ Av⟫ril
- `+2.94` A: You can go back historically when [T⟪ul⟫sa
- `+2.89`  required for nuclear pore complex biogenesis in S.⟪ cere⟫vis
- `+2.86`  larger organization typically leads to an increase in efficiency by⟪ consolid⟫ating

### L14: q+114 of Q9: rate 0.024, 0.09% of the side's work

- `+3.01` test probability, depending on the epidemiologic context (⟪e⟫.g
- `+2.89`  These are classified as terrestrial. Lilies grow from⟪ f⟫les
- `+2.85`  necessary to release Healthy Eggs during ovulation.⏎   ⟪ F⟫SH
- `+2.84` .⏎⏎MOL222 Experimental Molecular Biology II⏎⏎⟪M⟫OL
- `+2.81` ass way of saying Kid Taylor got some love from⟪ T⟫SN

### L14: q+6 of Q9: rate 0.059, 0.09% of the side's work

- `+3.98`  the smoldering cauldron of leaf medi⟪ocr⟫ity
- `+3.97`  ground rules. Sophie (Mélissa Dés⟪orm⟫e
- `+3.13`  large families." Family dining has changed dramati-⟪ c⟫ally
- `+3.09`  the functional state of proteins and maintain prote⟪ost⟫asis
- `+3.07`  Rather than hide it away, I'm including rebut⟪t⟫als

### L14: k+77 of KV2: rate 0.066, 0.32% of the side's work

- `+3.01` 2) and the impracticality and expense of⟪ better⟫ performing
- `+2.99` -established relationship exists between increases in crime and tourism;⟪ major⟫ economic
- `+2.80`  aberration.⏎The Biblical story of creation itself assigns⟪ secondary⟫ status
- `+2.68`  that I have more learning to do but on a⟪ basic⟫ level
- `+2.66`  while working around their views. This keeps their attention⟪ strong⟫ and

### L14: k+111 of KV1: rate 0.036, 0.29% of the side's work

- `+4.26`  and insurance. However, labor times would decrease to⟪ ⟫20
- `+4.04`  he got bought out. In our case of circa⟪ ⟫200
- `+4.03`  means well trained up on this because this is my⟪ ⟫1
- `+4.01`  making user interfaces. I've been using Youtube since⟪ ⟫200
- `+3.82`  Wakatte Kurenai January 19,⟪ ⟫201

### L14: k+25 of KV7: rate 0.065, 0.19% of the side's work

- `+3.22`  not going to get any better anytime soon.⏎⏎V⟪esa⟫ is
- `+3.18`  little things can go a long way for parents.⟪ Six⟫ty
- `+3.00`  an identical manner.⏎    Just like Clomid;⟪ So⟫ya
- `+2.81`  for her sibling and a long-distance relationship with boyfriend⟪ Raphael⟫ (
- `+2.72`  song that IS tied to the series and is about⟪ Rock⟫ Lee


## Sparse neuron cards: `split_relu_hinge0.07_rate30_s4000_ref2k`

Per layer and side, the 3 live neurons firing on 10% of tokens or fewer with the most work, with each one's share of its side's work.

### L4: q+73 of Q8: rate 0.061, 0.28% of the side's work

- `+1.97`  side. You can’t stay balanced up there forever⟪.⟫ Activity
- `+1.91`  35-5/8” when fully extended⟪.⏎⏎⟫IKE
- `+1.86`  next week's Ivan Hlinka tourney.⟪ (⟫Front
- `+1.81`  where they may behave as invasive species and spread disease⟪.”⟫ While
- `+1.77`  - stem from the proteostasis failure. ⟪⏎⏎⟫My

### L4: q+41 of Q8: rate 0.051, 0.24% of the side's work

- `+2.31`  favs), trampoline time, obstacle course -⟪ the⟫ kids
- `+2.19` prove this answer⏎⏎Both your outbound firewall/router and⟪ the⟫ firewall
- `+2.16` is (PFGE) analysis (2) and⟪ the⟫ impr
- `+2.13`  disabilities.⏎⏎Gabrielle Marion-Rivard,⟪ the⟫ film
- `+2.13`  about a where there's demand; it's about⟪ the⟫ red

### L4: q+81 of Q8: rate 0.062, 0.21% of the side's work

- `+2.28` About Martell Brothers Studios⏎Martell Brothers Studios⟪,⟫ LLC
- `+2.27` ’s marine fisheries.” Here you can find seafood news⟪,⟫ information
- `+2.15`  potential victims.⏎  • The industry itself provides victims⟪,⟫ as
- `+2.14`  want to remote into.⏎⏎An even less secure option⟪,⟫ if
- `+2.13`  Ty Dolla $ign. More recent than that⟪,⟫ Tr

### L4: k+96 of KV4: rate 0.057, 0.64% of the side's work

- `+2.11`  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem
- `+1.90`  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary
- `+1.85`  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new
- `+1.76`  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary
- `+1.71`  to blockage of the salivary duct.⟪ The⟫ block

### L4: k−105 of KV1: rate 0.064, 0.35% of the side's work

- `+2.84` , 2019, last accessed July 7⟪,⟫ 
- `+2.77` Pin It⏎⏎FRFI 211 October / November⟪ ⟫200
- `+2.64`  Infectious Diseases. 2007;13(⟪3⟫):
- `+2.63` .no⏎  • Phone+47 55 ⟪58⟫ 
- `+2.61` Less Vocal)⏎  10. Shin•Se⟪ish⟫un

### L4: k−96 of KV4: rate 0.090, 0.33% of the side's work

- `+3.23` , 2019, last accessed July 7⟪,⟫ 
- `+3.21` Pin It⏎⏎FRFI 211 October / November⟪ ⟫200
- `+3.06` 8 • R E S T A U R A⟪ N⟫ T
- `+2.87`  to have intellectual disabilities.⏎⏎Gabrielle Marion-R⟪iv⟫ard
- `+2.80`  (DirrtyH)⏎    2019⟪-⟫04

### L9: q+96 of Q2: rate 0.072, 0.21% of the side's work

- `+2.39` /⏎⏎Other suggestions?⏎⏎share¦improve this question⟪⏎⟫Care
- `+2.32`  the site, I believe I know what people want⟪."⏎⏎⟫War
- `+2.30`  stay balanced up there forever. Activity is not enough⟪.⏎⏎⏎⟫Is
- `+2.24` ermo’s position as a leader in the furniture market⟪.⟫ The
- `+2.23`  network check with your sysadmins about a VPN connection⟪.⏎⏎⟫share

### L9: q+97 of Q2: rate 0.054, 0.15% of the side's work

- `+3.21`  at lower prices.⏎⏎In addition, Sonora began⟪ to⟫ expand
- `+3.13` 1,200 people a day are moving to the⟪ state⟫,
- `+2.68`  Meanwhile, the US has requested that Uruguay and Par⟪aguay⟫ allow
- `+2.48`  of this ode to the human spirit unfolds in a⟪ Montreal⟫ choir
- `+2.39`  firewall & forward port 3389 requests the the⟪ USA⟫ server

### L9: q+109 of Q3: rate 0.070, 0.12% of the side's work

- `+2.92` ing/⏎⏎Other suggestions?⏎⏎share¦improve this⟪ question⟫⏎
- `+2.77` ALL 2014⏎⏎⏎Issue link:⏎⏎Contents of⟪ this⟫ Issue
- `+2.74` .⏎⏎Thanks in advanced!!⏎⏎share¦improve this⟪ question⟫⏎⏎
- `+2.62`  save him from the barbaric deviation of his philosophy⟪.⏎⏎⏎⟫an
- `+2.56` ? Would soy balance me out?⏎no reactions⏎⏎⟪comments⟫ (

### L9: k+117 of KV6: rate 0.090, 2.67% of the side's work

- `+2.92`  meals. The size and number, as well as⟪,⟫ symptoms
- `+2.82`  as more as side main).  Listening to this⟪ though⟫ fits
- `+2.77`  agree more, and rest assured, as your friends⟪'/⟫family
- `+2.64` ynamics and control of proteostasis⏎⏎Each cell⟪ ⟫must
- `+2.50`  go by incredibly quickly and painstakingly slow all that⟪ same⟫ time

### L9: k+32 of KV2: rate 0.073, 0.29% of the side's work

- `+2.81`  Kansas City.⏎⏎The sun sets behind a smokestack⟪ in⟫ Kansas
- `+2.34`  edition only)⏎  6. Go! Go⟪!⟫ Here
- `+2.33`  J. R. (2007). Escher⟪ich⟫ia
- `+2.27`  Nov 2009⏎⏎Pin It⏎⏎FRFI⟪ ⟫211
- `+2.17`  Surgery ¦ Salivary Gland⏎Saliv⟪ary⟫ Stones

### L9: k−117 of KV6: rate 0.070, 0.26% of the side's work

- `+2.19`  often <<⏎⏎Shiritsu Ebisu Chuug⟪aku⟫ –
- `+1.94`  Gabaldon Online⏎⏎⏎⏎Title : The Fiery⟪ Cross⟫⏎
- `+1.91` ⏎⏎Jim Fisher (CSP Daily News / Convenience⟪ Stores⟫)⏎⏎
- `+1.89` oscopic Salivary Surgery ¦ Salivary G⟪land⟫⏎
- `+1.88`  in Kansas City.⏎⏎The sun sets behind a smoke⟪stack⟫ in

### L14: q+21 of Q2: rate 0.066, 0.48% of the side's work

- `+9.88`  combination of teamwork and passion as to push their brand⟪ "⟫Tr
- `+9.61` , elimination of non-functional proteins etc..⟪ ⟫Dist
- `+9.48` , LLC is pleased to announce the launch of their⟪ ⟫Ind
- `+9.46`  can make an informed decision about your build.⏎⏎9⟪ ⟫Reason
- `+9.39`  the Sisterhood of the World Bloggers Award by⟪ ⏎⟫Thanks

### L14: q+34 of Q15: rate 0.085, 0.36% of the side's work

- `+12.64` ⏎    5006 Bergen⏎  • Postal⟪ Address⟫⏎
- `+12.24`  J. Peak⏎⏎The Problem of Crimes Against Tour⟪ists⟫⏎⏎
- `+11.74`  infection⏎Huntington's chorea⏎⏎Almost⟪ Unknown⟫⏎
- `+11.39` 2. Otona wa Wakatte Kuren⟪ai⟫⏎
- `+11.32`  Matt Jun 4 '09 at 19:⟪10⟫⏎⏎

### L14: q+111 of Q2: rate 0.060, 0.28% of the side's work

- `+5.50`  kill any bacteria. Then, they state that only⟪ ⟫1
- `+5.36` empniak and van ryn. Thats⟪ ⟫10
- `+5.29` , the US Navy conducted exercises involving four ships with⟪ ⟫60
- `+5.26`  N • F A L L 2 0⟪ ⟫1
- `+5.24` ery Cross Reviews⏎⏎  • Tatiana⏎   ⟪ ⟫201

### L14: k+79 of KV5: rate 0.094, 0.87% of the side's work

- `+4.82`  okay : Action, activity and the chance to play⟪⏎⏎⟫566
- `+4.24` 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫C
- `+4.05`  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin
- `+3.93` ome dynamics and control of proteostasis⟪⏎⏎⟫Each
- `+3.54` , last accessed July 7, 2020⟪,⏎⏎⟫Next

### L14: k+69 of KV3: rate 0.066, 0.65% of the side's work

- `+3.21`  Problem of Crimes Against Tourists⏎⏎This guide addresses⟪ tourist⟫ crime
- `+2.89` itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s
- `+2.66` fy everyone if you're going to be a family⟪ restaurant⟫.
- `+2.65`  each section of the article. I definitely do think⟪ solar⟫ energy
- `+2.51`  to build a team that is meant for vintage-era⟪ hockey⟫.

### L14: k+21 of KV1: rate 0.062, 0.47% of the side's work

- `+3.45` , 13(3), 520.⏎⏎To⟪ the⟫ Editor
- `+3.45`  this article as:"Communication and Individual Perception," in⟪ The⟫ Business
- `+3.30`  research community and for biomedical applications.⏎⏎In⟪ the⟫ News
- `+3.22`  and then it happened". ⏎⏎Two guys from⟪ the⟫ Dallas
- `+3.19`  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem

