# Pole-split TGA on allenai/olmicro-810m-base

32 held-out documents, 512 tokens.

## Fidelity

| run | init layer KL | final layer KL (frozen) | e2e KL | e2e Δloss |
|---|---:|---:|---:|---:|
| `split_relu_s4000_ref2k` | 0.6669 | 0.0053 | 0.0005 | +0.0005 |
| `split_relu_rate0.03_s4000_ref2k` | 0.6668 | 0.0028 | 0.0004 | +0.0003 |
| `split_relu_rate0.1_s4000_ref2k` | 0.6668 | 0.0041 | 0.0005 | +0.0006 |
| `split_relu_rate0.3_s4000_ref2k` | 0.6668 | 0.0239 | 0.0020 | +0.0019 |
| `split_relu_rate1_s4000_ref2k` | 0.6668 | 0.1097 | 0.0087 | +0.0094 |
| `split_relu_rate3_s4000_ref2k` | 0.6668 | 0.2437 | 0.0190 | +0.0195 |
| `tga_rerun_s4000_ref2k` | 0.8747 | 0.0600 | 0.0042 | +0.0038 |

## Where the work goes

Share of |work| by pole pairing, and the pairing's signed work (positive: it moves attention the way the score's sign says, toward keys whose pole is up for `++`/`−−`, away from them for `+−`/`−+`).

| run | layer | ++ | +− | −+ | −− | signed ++ / +− / −+ / −− |
|---|---|---:|---:|---:|---:|---|
| `split_relu_s4000_ref2k` | L4 | 0.359 | 0.180 | 0.170 | 0.290 | +0.24 / +0.13 / +0.12 / +0.17 |
| `split_relu_s4000_ref2k` | L9 | 0.358 | 0.189 | 0.162 | 0.291 | +0.23 / +0.14 / +0.12 / +0.16 |
| `split_relu_s4000_ref2k` | L14 | 0.345 | 0.167 | 0.179 | 0.309 | +0.25 / +0.13 / +0.13 / +0.19 |
| `split_relu_rate0.03_s4000_ref2k` | L4 | 0.315 | 0.159 | 0.070 | 0.456 | +0.19 / +0.12 / +0.05 / +0.26 |
| `split_relu_rate0.03_s4000_ref2k` | L9 | 0.299 | 0.190 | 0.081 | 0.430 | +0.18 / +0.15 / +0.06 / +0.24 |
| `split_relu_rate0.03_s4000_ref2k` | L14 | 0.404 | 0.158 | 0.084 | 0.355 | +0.26 / +0.12 / +0.07 / +0.21 |
| `split_relu_rate0.1_s4000_ref2k` | L4 | 0.364 | 0.154 | 0.073 | 0.409 | +0.23 / +0.12 / +0.06 / +0.24 |
| `split_relu_rate0.1_s4000_ref2k` | L9 | 0.336 | 0.182 | 0.081 | 0.401 | +0.21 / +0.14 / +0.06 / +0.23 |
| `split_relu_rate0.1_s4000_ref2k` | L14 | 0.335 | 0.172 | 0.068 | 0.425 | +0.22 / +0.13 / +0.05 / +0.26 |
| `split_relu_rate0.3_s4000_ref2k` | L4 | 0.422 | 0.150 | 0.093 | 0.335 | +0.33 / +0.12 / +0.07 / +0.21 |
| `split_relu_rate0.3_s4000_ref2k` | L9 | 0.402 | 0.175 | 0.090 | 0.333 | +0.27 / +0.14 / +0.07 / +0.21 |
| `split_relu_rate0.3_s4000_ref2k` | L14 | 0.420 | 0.183 | 0.095 | 0.303 | +0.32 / +0.15 / +0.07 / +0.20 |
| `split_relu_rate1_s4000_ref2k` | L4 | 0.450 | 0.125 | 0.095 | 0.330 | +0.38 / +0.11 / +0.08 / +0.25 |
| `split_relu_rate1_s4000_ref2k` | L9 | 0.410 | 0.165 | 0.103 | 0.323 | +0.30 / +0.14 / +0.09 / +0.25 |
| `split_relu_rate1_s4000_ref2k` | L14 | 0.442 | 0.175 | 0.083 | 0.301 | +0.38 / +0.16 / +0.07 / +0.21 |
| `split_relu_rate3_s4000_ref2k` | L4 | 0.570 | 0.085 | 0.068 | 0.277 | +0.51 / +0.08 / +0.06 / +0.23 |
| `split_relu_rate3_s4000_ref2k` | L9 | 0.459 | 0.127 | 0.099 | 0.316 | +0.36 / +0.12 / +0.09 / +0.28 |
| `split_relu_rate3_s4000_ref2k` | L14 | 0.555 | 0.110 | 0.068 | 0.267 | +0.51 / +0.10 / +0.06 / +0.22 |
| `tga_rerun_s4000_ref2k` | L4 | 1.000 | 0.000 | 0.000 | 0.000 | +0.63 / +0.00 / +0.00 / +0.00 |
| `tga_rerun_s4000_ref2k` | L9 | 1.000 | 0.000 | 0.000 | 0.000 | +0.69 / +0.00 / +0.00 / +0.00 |
| `tga_rerun_s4000_ref2k` | L14 | 1.000 | 0.000 | 0.000 | 0.000 | +0.69 / +0.00 / +0.00 / +0.00 |

## How far the poles untie

Per channel row (query rows per query head, key rows per KV head): cos(W⁻, −W⁺) is 1 when tied. Co-firing is the share of tokens where both poles' pre-activations are positive (0 when tied); corr is the two pre-activations' correlation (−1 when tied). Medians over channels, with the 10th percentile of the mirror cosine.

| run | layer | side | mirror cos med (p10) | +pole cos to start | −pole cos to start | ‖W⁻‖/‖W⁺‖ | rate + / − | co-firing | corr |
|---|---|---|---:|---:|---:|---:|---|---:|---:|
| `split_relu_s4000_ref2k` | L4 | q | 0.999 (0.991) | 0.819 | 0.819 | 0.99 | 0.51 / 0.49 | 0.004 | -1.00 |
| `split_relu_s4000_ref2k` | L4 | k | 0.997 (0.989) | 0.811 | 0.811 | 1.00 | 0.49 / 0.51 | 0.008 | -1.00 |
| `split_relu_s4000_ref2k` | L9 | q | 0.999 (0.997) | 0.818 | 0.817 | 0.99 | 0.49 / 0.50 | 0.004 | -1.00 |
| `split_relu_s4000_ref2k` | L9 | k | 0.998 (0.991) | 0.798 | 0.797 | 1.00 | 0.48 / 0.51 | 0.008 | -1.00 |
| `split_relu_s4000_ref2k` | L14 | q | 0.998 (0.958) | 0.773 | 0.772 | 1.00 | 0.47 / 0.53 | 0.006 | -1.00 |
| `split_relu_s4000_ref2k` | L14 | k | 0.996 (0.980) | 0.782 | 0.782 | 1.00 | 0.49 / 0.50 | 0.010 | -1.00 |
| `split_relu_rate0.03_s4000_ref2k` | L4 | q | 0.999 (0.984) | 0.814 | 0.813 | 0.99 | 0.41 / 0.56 | 0.000 | -1.00 |
| `split_relu_rate0.03_s4000_ref2k` | L4 | k | 0.995 (0.913) | 0.811 | 0.811 | 1.04 | 0.14 / 0.87 | 0.001 | -1.00 |
| `split_relu_rate0.03_s4000_ref2k` | L9 | q | 0.999 (0.996) | 0.812 | 0.811 | 1.00 | 0.44 / 0.53 | 0.001 | -1.00 |
| `split_relu_rate0.03_s4000_ref2k` | L9 | k | 0.997 (0.978) | 0.806 | 0.805 | 1.04 | 0.18 / 0.81 | 0.001 | -1.00 |
| `split_relu_rate0.03_s4000_ref2k` | L14 | q | 0.998 (0.974) | 0.814 | 0.813 | 1.00 | 0.48 / 0.43 | 0.001 | -1.00 |
| `split_relu_rate0.03_s4000_ref2k` | L14 | k | 0.989 (0.721) | 0.820 | 0.817 | 1.03 | 0.21 / 0.72 | 0.001 | -0.99 |
| `split_relu_rate0.1_s4000_ref2k` | L4 | q | 0.998 (0.957) | 0.811 | 0.808 | 0.98 | 0.41 / 0.48 | 0.000 | -1.00 |
| `split_relu_rate0.1_s4000_ref2k` | L4 | k | 0.991 (0.850) | 0.811 | 0.809 | 1.03 | 0.21 / 0.74 | 0.000 | -0.99 |
| `split_relu_rate0.1_s4000_ref2k` | L9 | q | 0.998 (0.989) | 0.810 | 0.809 | 0.99 | 0.43 / 0.47 | 0.000 | -1.00 |
| `split_relu_rate0.1_s4000_ref2k` | L9 | k | 0.995 (0.941) | 0.804 | 0.803 | 1.03 | 0.23 / 0.71 | 0.000 | -1.00 |
| `split_relu_rate0.1_s4000_ref2k` | L14 | q | 0.997 (0.951) | 0.811 | 0.810 | 0.99 | 0.42 / 0.43 | 0.000 | -1.00 |
| `split_relu_rate0.1_s4000_ref2k` | L14 | k | 0.986 (0.704) | 0.814 | 0.814 | 1.04 | 0.15 / 0.73 | 0.000 | -0.99 |
| `split_relu_rate0.3_s4000_ref2k` | L4 | q | 0.993 (0.637) | 0.750 | 0.742 | 0.99 | 0.37 / 0.33 | 0.000 | -0.99 |
| `split_relu_rate0.3_s4000_ref2k` | L4 | k | 0.972 (0.166) | 0.708 | 0.694 | 1.00 | 0.30 / 0.34 | 0.000 | -0.96 |
| `split_relu_rate0.3_s4000_ref2k` | L9 | q | 0.991 (0.634) | 0.757 | 0.752 | 0.98 | 0.37 / 0.33 | 0.000 | -0.99 |
| `split_relu_rate0.3_s4000_ref2k` | L9 | k | 0.981 (0.026) | 0.674 | 0.662 | 1.01 | 0.28 / 0.37 | 0.000 | -0.98 |
| `split_relu_rate0.3_s4000_ref2k` | L14 | q | 0.987 (0.287) | 0.737 | 0.728 | 0.96 | 0.34 / 0.26 | 0.000 | -0.99 |
| `split_relu_rate0.3_s4000_ref2k` | L14 | k | 0.969 (0.002) | 0.661 | 0.657 | 1.01 | 0.24 / 0.24 | 0.000 | -0.96 |
| `split_relu_rate1_s4000_ref2k` | L4 | q | 0.712 (0.242) | 0.648 | 0.697 | 1.07 | 0.02 / 0.00 | 0.000 | -0.71 |
| `split_relu_rate1_s4000_ref2k` | L4 | k | 0.281 (-0.040) | 0.394 | 0.324 | 1.07 | 0.03 / 0.00 | 0.000 | -0.30 |
| `split_relu_rate1_s4000_ref2k` | L9 | q | 0.722 (0.316) | 0.673 | 0.701 | 0.90 | 0.02 / 0.00 | 0.000 | -0.71 |
| `split_relu_rate1_s4000_ref2k` | L9 | k | 0.268 (-0.031) | 0.294 | 0.289 | 1.03 | 0.02 / 0.00 | 0.000 | -0.18 |
| `split_relu_rate1_s4000_ref2k` | L14 | q | 0.705 (0.204) | 0.662 | 0.713 | 1.01 | 0.00 / 0.00 | 0.000 | -0.68 |
| `split_relu_rate1_s4000_ref2k` | L14 | k | 0.104 (-0.207) | 0.287 | 0.233 | 1.05 | 0.01 / 0.00 | 0.000 | -0.12 |
| `split_relu_rate3_s4000_ref2k` | L4 | q | 0.586 (0.222) | 0.628 | 0.847 | 1.48 | 0.00 / 0.00 | 0.000 | -0.60 |
| `split_relu_rate3_s4000_ref2k` | L4 | k | 0.029 (-0.084) | 0.246 | 0.084 | 1.18 | 0.01 / 0.00 | 0.000 | -0.07 |
| `split_relu_rate3_s4000_ref2k` | L9 | q | 0.615 (0.237) | 0.674 | 0.777 | 1.74 | 0.00 / 0.00 | 0.000 | -0.63 |
| `split_relu_rate3_s4000_ref2k` | L9 | k | 0.013 (-0.054) | 0.056 | 0.040 | 1.38 | 0.00 / 0.00 | 0.000 | -0.05 |
| `split_relu_rate3_s4000_ref2k` | L14 | q | 0.657 (0.159) | 0.683 | 0.857 | 2.76 | 0.00 / 0.00 | 0.000 | -0.56 |
| `split_relu_rate3_s4000_ref2k` | L14 | k | 0.033 (-0.663) | 0.076 | 0.046 | 1.09 | 0.00 / 0.00 | 0.000 | -0.08 |

## Firing

Per pole side and layer: the mean firing rate over channels, the share of poles that never fire on these documents (dead), the shares firing on under 10% and over 50% of tokens, and the median threshold (keys in pinned standard deviations; 0 without thresholds).

| run | layer | side | mean rate | dead | < 10% | > 50% | median θ |
|---|---|---|---:|---:|---:|---:|---:|
| `split_relu_s4000_ref2k` | L4 | q+ | 0.506 | 0.001 | 0.024 | 0.516 | +0.00 |
| `split_relu_s4000_ref2k` | L4 | q- | 0.496 | 0.003 | 0.020 | 0.480 | +0.00 |
| `split_relu_s4000_ref2k` | L4 | k+ | 0.486 | 0.000 | 0.000 | 0.327 | +0.00 |
| `split_relu_s4000_ref2k` | L4 | k- | 0.513 | 0.000 | 0.000 | 0.672 | +0.00 |
| `split_relu_s4000_ref2k` | L9 | q+ | 0.500 | 0.003 | 0.025 | 0.483 | +0.00 |
| `split_relu_s4000_ref2k` | L9 | q- | 0.502 | 0.002 | 0.029 | 0.507 | +0.00 |
| `split_relu_s4000_ref2k` | L9 | k+ | 0.485 | 0.000 | 0.000 | 0.325 | +0.00 |
| `split_relu_s4000_ref2k` | L9 | k- | 0.515 | 0.000 | 0.000 | 0.674 | +0.00 |
| `split_relu_s4000_ref2k` | L14 | q+ | 0.480 | 0.003 | 0.028 | 0.424 | +0.00 |
| `split_relu_s4000_ref2k` | L14 | q- | 0.537 | 0.003 | 0.026 | 0.591 | +0.00 |
| `split_relu_s4000_ref2k` | L14 | k+ | 0.489 | 0.000 | 0.000 | 0.368 | +0.00 |
| `split_relu_s4000_ref2k` | L14 | k- | 0.503 | 0.000 | 0.000 | 0.554 | +0.00 |
| `split_relu_rate0.03_s4000_ref2k` | L4 | q+ | 0.443 | 0.013 | 0.098 | 0.378 | +0.03 |
| `split_relu_rate0.03_s4000_ref2k` | L4 | q- | 0.528 | 0.017 | 0.081 | 0.581 | -0.11 |
| `split_relu_rate0.03_s4000_ref2k` | L4 | k+ | 0.332 | 0.016 | 0.428 | 0.276 | +1.02 |
| `split_relu_rate0.03_s4000_ref2k` | L4 | k- | 0.676 | 0.019 | 0.178 | 0.736 | -1.02 |
| `split_relu_rate0.03_s4000_ref2k` | L9 | q+ | 0.452 | 0.008 | 0.084 | 0.422 | -0.01 |
| `split_relu_rate0.03_s4000_ref2k` | L9 | q- | 0.533 | 0.006 | 0.053 | 0.555 | -0.08 |
| `split_relu_rate0.03_s4000_ref2k` | L9 | k+ | 0.337 | 0.007 | 0.285 | 0.272 | +0.84 |
| `split_relu_rate0.03_s4000_ref2k` | L9 | k- | 0.657 | 0.012 | 0.117 | 0.725 | -0.81 |
| `split_relu_rate0.03_s4000_ref2k` | L14 | q+ | 0.484 | 0.062 | 0.135 | 0.481 | -0.06 |
| `split_relu_rate0.03_s4000_ref2k` | L14 | q- | 0.447 | 0.061 | 0.141 | 0.443 | +0.01 |
| `split_relu_rate0.03_s4000_ref2k` | L14 | k+ | 0.429 | 0.039 | 0.356 | 0.405 | +0.75 |
| `split_relu_rate0.03_s4000_ref2k` | L14 | k- | 0.524 | 0.057 | 0.320 | 0.555 | -0.55 |
| `split_relu_rate0.1_s4000_ref2k` | L4 | q+ | 0.438 | 0.020 | 0.085 | 0.354 | +0.03 |
| `split_relu_rate0.1_s4000_ref2k` | L4 | q- | 0.477 | 0.021 | 0.085 | 0.469 | -0.00 |
| `split_relu_rate0.1_s4000_ref2k` | L4 | k+ | 0.357 | 0.016 | 0.372 | 0.293 | +0.73 |
| `split_relu_rate0.1_s4000_ref2k` | L4 | k- | 0.606 | 0.030 | 0.186 | 0.650 | -0.62 |
| `split_relu_rate0.1_s4000_ref2k` | L9 | q+ | 0.447 | 0.018 | 0.081 | 0.399 | -0.00 |
| `split_relu_rate0.1_s4000_ref2k` | L9 | q- | 0.483 | 0.020 | 0.066 | 0.463 | -0.02 |
| `split_relu_rate0.1_s4000_ref2k` | L9 | k+ | 0.352 | 0.018 | 0.260 | 0.277 | +0.68 |
| `split_relu_rate0.1_s4000_ref2k` | L9 | k- | 0.593 | 0.023 | 0.136 | 0.656 | -0.50 |
| `split_relu_rate0.1_s4000_ref2k` | L14 | q+ | 0.432 | 0.070 | 0.155 | 0.421 | +0.02 |
| `split_relu_rate0.1_s4000_ref2k` | L14 | q- | 0.453 | 0.069 | 0.116 | 0.435 | +0.03 |
| `split_relu_rate0.1_s4000_ref2k` | L14 | k+ | 0.352 | 0.052 | 0.422 | 0.337 | +1.01 |
| `split_relu_rate0.1_s4000_ref2k` | L14 | k- | 0.554 | 0.050 | 0.246 | 0.578 | -0.58 |
| `split_relu_rate0.3_s4000_ref2k` | L4 | q+ | 0.364 | 0.091 | 0.164 | 0.248 | +0.10 |
| `split_relu_rate0.3_s4000_ref2k` | L4 | q- | 0.336 | 0.100 | 0.178 | 0.205 | +0.24 |
| `split_relu_rate0.3_s4000_ref2k` | L4 | k+ | 0.336 | 0.070 | 0.243 | 0.219 | +0.48 |
| `split_relu_rate0.3_s4000_ref2k` | L4 | k- | 0.390 | 0.091 | 0.240 | 0.326 | +0.42 |
| `split_relu_rate0.3_s4000_ref2k` | L9 | q+ | 0.358 | 0.146 | 0.207 | 0.266 | +0.05 |
| `split_relu_rate0.3_s4000_ref2k` | L9 | q- | 0.336 | 0.159 | 0.215 | 0.235 | +0.14 |
| `split_relu_rate0.3_s4000_ref2k` | L9 | k+ | 0.314 | 0.132 | 0.273 | 0.212 | +0.52 |
| `split_relu_rate0.3_s4000_ref2k` | L9 | k- | 0.391 | 0.148 | 0.267 | 0.354 | +0.33 |
| `split_relu_rate0.3_s4000_ref2k` | L14 | q+ | 0.326 | 0.243 | 0.308 | 0.253 | +0.13 |
| `split_relu_rate0.3_s4000_ref2k` | L14 | q- | 0.279 | 0.256 | 0.319 | 0.184 | +0.27 |
| `split_relu_rate0.3_s4000_ref2k` | L14 | k+ | 0.294 | 0.166 | 0.344 | 0.223 | +0.64 |
| `split_relu_rate0.3_s4000_ref2k` | L14 | k- | 0.312 | 0.201 | 0.358 | 0.264 | +0.65 |
| `split_relu_rate1_s4000_ref2k` | L4 | q+ | 0.166 | 0.334 | 0.596 | 0.081 | +1.79 |
| `split_relu_rate1_s4000_ref2k` | L4 | q- | 0.145 | 0.461 | 0.617 | 0.073 | +2.34 |
| `split_relu_rate1_s4000_ref2k` | L4 | k+ | 0.153 | 0.267 | 0.599 | 0.054 | +2.09 |
| `split_relu_rate1_s4000_ref2k` | L4 | k- | 0.164 | 0.418 | 0.618 | 0.114 | +3.30 |
| `split_relu_rate1_s4000_ref2k` | L9 | q+ | 0.181 | 0.444 | 0.571 | 0.093 | +1.33 |
| `split_relu_rate1_s4000_ref2k` | L9 | q- | 0.157 | 0.518 | 0.604 | 0.076 | +1.38 |
| `split_relu_rate1_s4000_ref2k` | L9 | k+ | 0.165 | 0.419 | 0.576 | 0.078 | +2.19 |
| `split_relu_rate1_s4000_ref2k` | L9 | k- | 0.167 | 0.474 | 0.612 | 0.106 | +3.70 |
| `split_relu_rate1_s4000_ref2k` | L14 | q+ | 0.161 | 0.482 | 0.645 | 0.108 | +1.86 |
| `split_relu_rate1_s4000_ref2k` | L14 | q- | 0.130 | 0.596 | 0.664 | 0.065 | +2.11 |
| `split_relu_rate1_s4000_ref2k` | L14 | k+ | 0.148 | 0.431 | 0.653 | 0.092 | +3.12 |
| `split_relu_rate1_s4000_ref2k` | L14 | k- | 0.143 | 0.540 | 0.669 | 0.096 | +4.81 |
| `split_relu_rate3_s4000_ref2k` | L4 | q+ | 0.087 | 0.468 | 0.819 | 0.053 | +2.59 |
| `split_relu_rate3_s4000_ref2k` | L4 | q- | 0.050 | 0.760 | 0.868 | 0.021 | +3.14 |
| `split_relu_rate3_s4000_ref2k` | L4 | k+ | 0.086 | 0.376 | 0.810 | 0.042 | +3.00 |
| `split_relu_rate3_s4000_ref2k` | L4 | k- | 0.055 | 0.701 | 0.859 | 0.028 | +5.09 |
| `split_relu_rate3_s4000_ref2k` | L9 | q+ | 0.093 | 0.583 | 0.800 | 0.061 | +2.00 |
| `split_relu_rate3_s4000_ref2k` | L9 | q- | 0.060 | 0.778 | 0.850 | 0.030 | +2.06 |
| `split_relu_rate3_s4000_ref2k` | L9 | k+ | 0.083 | 0.557 | 0.804 | 0.046 | +5.28 |
| `split_relu_rate3_s4000_ref2k` | L9 | k- | 0.061 | 0.730 | 0.849 | 0.036 | +5.16 |
| `split_relu_rate3_s4000_ref2k` | L14 | q+ | 0.084 | 0.588 | 0.810 | 0.047 | +2.44 |
| `split_relu_rate3_s4000_ref2k` | L14 | q- | 0.054 | 0.799 | 0.858 | 0.026 | +2.77 |
| `split_relu_rate3_s4000_ref2k` | L14 | k+ | 0.081 | 0.525 | 0.799 | 0.027 | +4.97 |
| `split_relu_rate3_s4000_ref2k` | L14 | k- | 0.059 | 0.738 | 0.852 | 0.033 | +5.09 |

## Live pairs

Channels by how many of a side's two poles fire on these documents (rate above 0.001), and the mirror cosine and pre-activation correlation of the pairs where both live (a dead pole's row gets no gradient through the KL and drifts, so the aggregate untying above mixes in dead rows).

| run | layer | side | channels with 2 / 1 / 0 live poles | mirror cos, both live | corr, both live | mirror cos, one live |
|---|---|---|---|---:|---:|---:|
| `split_relu_s4000_ref2k` | L4 | q | 0.99 / 0.01 / 0.00 | 1.00 | -1.00 | 0.15 |
| `split_relu_s4000_ref2k` | L4 | k | 1.00 / 0.00 / 0.00 | 1.00 | -1.00 | — |
| `split_relu_s4000_ref2k` | L9 | q | 0.99 / 0.01 / 0.00 | 1.00 | -1.00 | 0.11 |
| `split_relu_s4000_ref2k` | L9 | k | 1.00 / 0.00 / 0.00 | 1.00 | -1.00 | — |
| `split_relu_s4000_ref2k` | L14 | q | 0.99 / 0.01 / 0.00 | 1.00 | -1.00 | 0.11 |
| `split_relu_s4000_ref2k` | L14 | k | 1.00 / 0.00 / 0.00 | 1.00 | -1.00 | — |
| `split_relu_rate0.03_s4000_ref2k` | L4 | q | 0.97 / 0.02 / 0.01 | 1.00 | -1.00 | 0.41 |
| `split_relu_rate0.03_s4000_ref2k` | L4 | k | 0.95 / 0.05 / 0.00 | 1.00 | -1.00 | 0.45 |
| `split_relu_rate0.03_s4000_ref2k` | L9 | q | 0.98 / 0.02 / 0.00 | 1.00 | -1.00 | 0.35 |
| `split_relu_rate0.03_s4000_ref2k` | L9 | k | 0.98 / 0.02 / 0.00 | 1.00 | -1.00 | 0.34 |
| `split_relu_rate0.03_s4000_ref2k` | L14 | q | 0.93 / 0.02 / 0.05 | 1.00 | -1.00 | 0.17 |
| `split_relu_rate0.03_s4000_ref2k` | L14 | k | 0.93 / 0.04 / 0.03 | 0.99 | -0.99 | 0.42 |
| `split_relu_rate0.1_s4000_ref2k` | L4 | q | 0.96 / 0.03 / 0.01 | 1.00 | -1.00 | 0.45 |
| `split_relu_rate0.1_s4000_ref2k` | L4 | k | 0.93 / 0.07 / 0.00 | 0.99 | -0.99 | 0.45 |
| `split_relu_rate0.1_s4000_ref2k` | L9 | q | 0.97 / 0.03 / 0.01 | 1.00 | -1.00 | 0.34 |
| `split_relu_rate0.1_s4000_ref2k` | L9 | k | 0.96 / 0.03 / 0.01 | 1.00 | -1.00 | 0.40 |
| `split_relu_rate0.1_s4000_ref2k` | L14 | q | 0.92 / 0.02 / 0.06 | 1.00 | -1.00 | 0.22 |
| `split_relu_rate0.1_s4000_ref2k` | L14 | k | 0.92 / 0.04 / 0.04 | 0.99 | -0.99 | 0.48 |
| `split_relu_rate0.3_s4000_ref2k` | L4 | q | 0.88 / 0.03 / 0.08 | 0.99 | -0.99 | 0.30 |
| `split_relu_rate0.3_s4000_ref2k` | L4 | k | 0.87 / 0.07 / 0.06 | 0.98 | -0.97 | 0.14 |
| `split_relu_rate0.3_s4000_ref2k` | L9 | q | 0.82 / 0.04 / 0.14 | 0.99 | -0.99 | 0.33 |
| `split_relu_rate0.3_s4000_ref2k` | L9 | k | 0.83 / 0.04 / 0.13 | 0.98 | -0.98 | 0.32 |
| `split_relu_rate0.3_s4000_ref2k` | L14 | q | 0.72 / 0.04 / 0.24 | 0.99 | -0.99 | 0.25 |
| `split_relu_rate0.3_s4000_ref2k` | L14 | k | 0.75 / 0.08 / 0.17 | 0.98 | -0.98 | 0.08 |
| `split_relu_rate1_s4000_ref2k` | L4 | q | 0.50 / 0.16 / 0.34 | 0.97 | -0.97 | 0.34 |
| `split_relu_rate1_s4000_ref2k` | L4 | k | 0.52 / 0.21 / 0.26 | 0.93 | -0.93 | 0.11 |
| `split_relu_rate1_s4000_ref2k` | L9 | q | 0.47 / 0.09 / 0.44 | 0.97 | -0.98 | 0.29 |
| `split_relu_rate1_s4000_ref2k` | L9 | k | 0.48 / 0.11 / 0.41 | 0.96 | -0.95 | 0.12 |
| `split_relu_rate1_s4000_ref2k` | L14 | q | 0.38 / 0.14 / 0.48 | 0.97 | -0.98 | 0.29 |
| `split_relu_rate1_s4000_ref2k` | L14 | k | 0.40 / 0.17 / 0.43 | 0.96 | -0.96 | 0.07 |
| `split_relu_rate3_s4000_ref2k` | L4 | q | 0.21 / 0.32 / 0.47 | 0.90 | -0.92 | 0.38 |
| `split_relu_rate3_s4000_ref2k` | L4 | k | 0.25 / 0.37 / 0.38 | 0.80 | -0.86 | 0.05 |
| `split_relu_rate3_s4000_ref2k` | L9 | q | 0.19 / 0.23 / 0.57 | 0.93 | -0.96 | 0.32 |
| `split_relu_rate3_s4000_ref2k` | L9 | k | 0.22 / 0.23 / 0.55 | 0.91 | -0.92 | 0.05 |
| `split_relu_rate3_s4000_ref2k` | L14 | q | 0.17 / 0.25 / 0.58 | 0.93 | -0.96 | 0.30 |
| `split_relu_rate3_s4000_ref2k` | L14 | k | 0.21 / 0.25 / 0.54 | 0.89 | -0.89 | 0.07 |

## Cards: `split_relu_rate0.3_s4000_ref2k`

Each card shows the split's four pole sides, then `tga_rerun_s4000_ref2k`'s channel of the same index.

### L4 kv1 c105 (query head 3): 1.3% of the layer's work

pairing shares ++ 1.00 · +− 0.00 · −+ 0.00 · −− 0.00; mirror cos q 0.82, k -0.09; co-firing q 0.000, k 0.000; rates q 1.00/0.00, k 1.00/0.00

- **k+**
  - `+5.46`  take to address the problem and to evaluate responses.⟪ The⟫ guide
  - `+5.44`  what else is happening within your astrological chart.⟪ The⟫ emotional
  - `+5.33`  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary
  - `+5.22`  delusions of grandeur with lack of insight.⟪ The⟫ patient
  - `+5.14`  tifying with and catering to their family needs.⟪ This⟫ means
- **k-**
  - `+0.00`  Diana Gabaldon Online⏎⏎⏎⏎Title : The Fi⟪ery⟫ Cross
  - `+0.00`  2006⏎⏎Twenty-Nine Medical Causes of⟪ “⟫Sch
  - `+0.00` ALL 2014⏎⏎⏎Issue link:⏎⏎Contents of⟪ this⟫ Issue
  - `+0.00` geny.onishchenko@uib.no⏎⟪ ⟫ •
  - `+0.00` ⏎⏎Dosage and best time to take?⏎⏎Is⟪ there⟫ a
- **q+**
  - `+19.30` , deteriorated hygiene emotional instability, depression, and⟪ del⟫usions
  - `+19.07`  genus Lilium, which is part of the L⟪ili⟫ace
  - `+18.69`  as pulsed-field gel electrophoresis (⟪PF⟫GE
  - `+18.68`  its runway will be the longest in Colombia at ⟪3⟫,
  - `+18.17`  (Less Vocal)⏎  10. Shin•⟪Se⟫ish
- **q-**
  - `+0.00`  Diana Gabaldon Online⏎⏎⏎⏎Title : The Fi⟪ery⟫ Cross
  - `+0.00`  2006⏎⏎Twenty-Nine Medical Causes of⟪ “⟫Sch
  - `+0.00` ALL 2014⏎⏎⏎Issue link:⏎⏎Contents of⟪ this⟫ Issue
  - `+0.00` geny.onishchenko@uib.no⏎⟪ ⟫ •
  - `+0.00` ⏎⏎Dosage and best time to take?⏎⏎Is⟪ there⟫ a
- *canonical k+*
  - `+6.69`  research community and for biomedical applications.⏎⏎In⟪ the⟫ News
  - `+6.44` I'm a 60% disabled vet myself.⟪ It⟫'s
  - `+6.36`  your link it does not sound applicable at all.⟪ The⟫ market
  - `+6.29` ” to make up for in leg height.⏎⏎In⟪ the⟫ desk
  - `+6.29`  they've known each other for 11 years.⟪ There⟫'s
- *canonical q+*
  - `+6.92`  genus Lilium, which is part of the L⟪ili⟫ace
  - `+6.66`  of highly similar but nonidentical clones.⏎⏎G⟪upt⟫a
  - `+6.63`  disease caused by a lack of Vitamin B3 (⟪ni⟫acin
  - `+6.62`  Go! Rock Lee⏎  2. O⟪ton⟫a
  - `+6.61` . Meanwhile, the US has requested that Uruguay and⟪ Par⟫aguay

### L4 kv4 c88 (query head 8): 1.1% of the layer's work

pairing shares ++ 0.00 · +− 0.02 · −+ 0.02 · −− 0.96; mirror cos q 0.14, k 0.93; co-firing q 0.001, k 0.001; rates q 0.00/1.00, k 0.04/0.95

- **k+**
  - `+2.49`  him to be bitter which he showed he was,⟪ was⟫ a
  - `+2.40`  results are relevant for a wider research community and⟪ for⟫ 
  - `+2.40`  was not interested in purchasing smaller locations as well as⟪ did⟫ not
  - `+2.34`  paid off, giving the film its authenticity, also⟪ its⟫ imper
  - `+2.28`  has been there since the advent of Man and India⟪ is⟫ no
- **k-**
  - `+5.37`  job, such as your business quickly scans the blog⟪osphere⟫ of
  - `+5.25` :12 am⏎⏎⏎Track Listing⏎⏎  1⟪.⟫ Go
  - `+5.19` ⏎⏎Please enter a legal issue and/or a location⟪⏎⏎⟫Find
  - `+5.17` amine excess⏎Serine excess⏎Prolact⟪in⟫ excess
  - `+5.16` /⏎⏎Other suggestions?⏎⏎share¦improve this question⟪⏎⟫Care
- **q+**
  - `+4.39`  similarity parameters for geographically distributed epidemiologic surveillance (⟪e⟫.g
  - `+2.34`  when fully extended.⏎⏎IKEA funtimes⏎⏎I⟪ l⟫ugged
  - `+2.17` oundrel. Well her opinion, but such int⟪em⟫perate
  - `+1.83`  Sorry. Total trash, rubbish, refuse and hockey⟪ ex⟫crement
  - `+1.67`  months.⏎⏎CSP Daily News spent some time with⟪ c⟫-store
- **q-**
  - `+35.37` Escherichia coli Cluster Evaluation⏎⏎Cite⟪ This⟫ Article
  - `+31.00`  terms of ‘potential’, like promising the arrival of⟪ Christmas⟫ and
  - `+30.73` . He's obnoxious and trying to build a⟪ team⟫ that
  - `+29.54` ⏎⏎Please enter a legal issue and/or a location⟪⏎⏎⟫Find
  - `+29.31`  then it happened". ⏎⏎Two guys from the⟪ Dallas⟫ area
- *canonical k+*
  - `+6.57`  casting"...and your point being? Just glimpsing⟪ over⟫ your
  - `+6.30`  Saturn transit. Despite having the interpretation from the Moon⟪ and⟫ Venus
  - `+6.22`  on ice.⏎  2. Can TSN⟪ once⟫ and
  - `+6.15`  it was stupid. You can't do that stuff⟪ back⟫ in
  - `+6.06`  when fully extended.⏎⏎IKEA funtimes⏎⏎I⟪ l⟫ugged
- *canonical q+*
  - `+7.92`  when fully extended.⏎⏎IKEA funtimes⏎⏎I⟪ l⟫ugged
  - `+7.82`  including in a recent (and a second not-so⟪-re⟫cent
  - `+7.65`  the region, under the pretext of humanitarian operations.⟪ In⟫ October
  - `+7.42`  and some develop underground stems called stolons.⟪ All⟫ l
  - `+7.14` . He should be thankful he got bought out.⟪ In⟫ our

### L4 kv6 c91 (query head 13): 1.1% of the layer's work

pairing shares ++ 1.00 · +− 0.00 · −+ 0.00 · −− 0.00; mirror cos q 0.61, k 0.02; co-firing q 0.000, k 0.000; rates q 1.00/0.00, k 0.97/0.00

- **k+**
  - `+6.47`  take to address the problem and to evaluate responses.⟪ The⟫ guide
  - `+6.22`  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary
  - `+6.06`  what else is happening within your astrological chart.⟪ The⟫ emotional
  - `+5.89`  delusions of grandeur with lack of insight.⟪ The⟫ patient
  - `+5.78` 800 plus 600 ‘civilian’ contractors.⟪ The⟫ Pal
- **k-**
  - `+0.00`  Diana Gabaldon Online⏎⏎⏎⏎Title : The Fi⟪ery⟫ Cross
  - `+0.00`  2006⏎⏎Twenty-Nine Medical Causes of⟪ “⟫Sch
  - `+0.00` ALL 2014⏎⏎⏎Issue link:⏎⏎Contents of⟪ this⟫ Issue
  - `+0.00` geny.onishchenko@uib.no⏎⟪ ⟫ •
  - `+0.00` ⏎⏎Dosage and best time to take?⏎⏎Is⟪ there⟫ a
- **q+**
  - `+11.33`  Infect Dis. 2007;13(3⟪):⟫520
  - `+10.87`  in case you are ignoring the interior voice within then⟪ your⟫ people
  - `+10.79` 979 Pages⏎Status : Available For Download⏎Last⟪ checked⟫ :
  - `+10.62` SBWIRE) -- 12/26/⟪201⟫2
  - `+10.53`  God has sent me here for a reason and that⟪'s⟫ to
- **q-**
  - `+0.00`  Diana Gabaldon Online⏎⏎⏎⏎Title : The Fi⟪ery⟫ Cross
  - `+0.00`  2006⏎⏎Twenty-Nine Medical Causes of⟪ “⟫Sch
  - `+0.00` ALL 2014⏎⏎⏎Issue link:⏎⏎Contents of⟪ this⟫ Issue
  - `+0.00` geny.onishchenko@uib.no⏎⟪ ⟫ •
  - `+0.00` ⏎⏎Dosage and best time to take?⏎⏎Is⟪ there⟫ a
- *canonical k+*
  - `+6.84`  and costs while significantly increasing the amount of production.⟪ The⟫ initial
  - `+6.76`  your link it does not sound applicable at all.⟪ The⟫ market
  - `+6.70`  what else is happening within your astrological chart.⟪ The⟫ emotional
  - `+6.69`  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary
  - `+6.68`  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same
- *canonical q+*
  - `+6.62` 979 Pages⏎Status : Available For Download⏎Last⟪ checked⟫ :
  - `+5.98`  Youtube Layout⏎⏎⏎Austin, TX -- (SBW⟪IRE⟫)
  - `+5.66` 13(3):520. doi:10.⟪320⟫1
  - `+5.52` this wiki⏎Add New Page⏎⏎Ad blocker interference⟪ detected⟫!⏎⏎⏎⏎
  - `+5.50`  to go by incredibly quickly and painstakingly slow all⟪ that⟫ same

### L9 kv6 c117 (query head 12): 3.1% of the layer's work

pairing shares ++ 0.78 · +− 0.22 · −+ 0.00 · −− 0.00; mirror cos q 0.13, k 0.97; co-firing q 0.000, k 0.004; rates q 1.00/0.00, k 0.20/0.78

- **k+**
  - `+4.09`  relationship between her son and the young woman from developing⟪.⏎⏎⏎⟫One
  - `+3.45`  vacation, and less likely to observe safety precautions.⟪ Furthermore⟫,
  - `+3.29` ... I don't know how I did that.⟪ haha⟫ So
  - `+3.18`  games, more sophisticated menus, toys, etc.⟪,"⟫ says
  - `+3.11`  if the NBA were a quasi-governmental agency.⟪ Wait⟫ ...⏎⏎
- **k-**
  - `+4.16`  Brothers Studios, LLC is pleased to announce the launch⟪ of⟫ their
  - `+3.93` By William Peacock, Esq. on April⟪ ⟫29
  - `+3.79` isterhood of the World Bloggers Award⏎⏎I⟪ was⟫ recently
  - `+3.68`  inside the desktop.⏎⏎IKEA hunting⏎⏎I went⟪ to⟫ IKE
  - `+3.54`  in Oak Island, NC. John Haag has⟪ been⟫ in
- **q+**
  - `+10.77`  your model and data used to run back tests over⟪.⟫ Those
  - `+10.48`  and a whorl of three brightly colored petals⟪.⟫ What
  - `+10.30`  on vacation, and less likely to observe safety precautions⟪.⟫ Furthermore
  - `+10.29`  can't really comment on the security aspect of it⟪,⟫ but
  - `+10.27` , Avril has outgrown her whiny phase⟪.⟫ It
- **q-**
  - `+0.00`  Diana Gabaldon Online⏎⏎⏎⏎Title : The Fi⟪ery⟫ Cross
  - `+0.00`  2006⏎⏎Twenty-Nine Medical Causes of⟪ “⟫Sch
  - `+0.00` ALL 2014⏎⏎⏎Issue link:⏎⏎Contents of⟪ this⟫ Issue
  - `+0.00` geny.onishchenko@uib.no⏎⟪ ⟫ •
  - `+0.00` ⏎⏎Dosage and best time to take?⏎⏎Is⟪ there⟫ a
- *canonical k+*
  - `+5.99`  enough in the book to keep you, but on⟪ the⟫ whole
  - `+5.99`  her narrow-mindedness and overprotectiveness. Around⟪ the⟫ edges
  - `+5.91`  during ovulation.⏎    FSH is released at⟪ the⟫ start
  - `+5.88`  not expressing your potential or in case you are ignoring⟪ the⟫ interior
  - `+5.87` 's not exactly an insane argument. In fact,⟪ the⟫ argument
- *canonical q+*
  - `+6.52` 2007). Escherichia coli Cluster Evaluation⟪.⟫ Emerging
  - `+6.26` )⏎  8. Hobo Brazil (Less⟪ Vocal⟫)⏎
  - `+6.05`  (2022). The Nuclear Pore Complex:⟪ Birth⟫,
  - `+6.02`  : 21 Minutes ago!⏎⏎The Fiery Cross⟪ Reviews⟫⏎⏎
  - `+5.99`  Concepts Paper FIN 571 Guillermo Furniture Store Concepts⟪ Paper⟫ Son

### L9 kv2 c32 (query head 4): 2.3% of the layer's work

pairing shares ++ 0.00 · +− 0.00 · −+ 0.08 · −− 0.92; mirror cos q 0.19, k 0.96; co-firing q 0.000, k 0.003; rates q 0.00/1.00, k 0.26/0.72

- **k+**
  - `+3.02` .⏎⏎The sun sets behind a smokestack in Kansas⟪ City⟫.⏎
  - `+2.62` More information can be found at⏎⏎About Martell⟪ Brothers⟫ Studios
  - `+2.61` 65K views and 200+ comments. Tr⟪u⟫ is
  - `+2.48` cherichia coli Cluster Evaluation. Emerging Infectious⟪ Diseases⟫,
  - `+2.45` ust Light (Rock Lee edition only)⏎  ⟪5⟫.
- **k-**
  - `+4.29`  Claire (Marie Gignac), is as⟪ close⟫ as
  - `+4.25` 3 (niacin) in the diet or poor⟪ absorption⟫ of
  - `+3.96`  annoying bit of faux-gravitas that has the⟪ added⟫ irrit
  - `+3.96`  to your content.⏎⏎As a writer, you should⟪ interpret⟫ the
  - `+3.95`  the Uranus transit for your Venus is really a⟪ welcome⟫ experience
- **q+**
  - `+0.00`  Diana Gabaldon Online⏎⏎⏎⏎Title : The Fi⟪ery⟫ Cross
  - `+0.00`  2006⏎⏎Twenty-Nine Medical Causes of⟪ “⟫Sch
  - `+0.00` ALL 2014⏎⏎⏎Issue link:⏎⏎Contents of⟪ this⟫ Issue
  - `+0.00` geny.onishchenko@uib.no⏎⟪ ⟫ •
  - `+0.00` ⏎⏎Dosage and best time to take?⏎⏎Is⟪ there⟫ a
- **q-**
  - `+13.01` , have a pouch. Orchids also lack the⟪ long⟫ st
  - `+12.91` . The different counties and incorporated areas … everyone had⟪ their⟫ own
  - `+12.88`  (ovalbumin), in eggs, is a⟪ tightly⟫ wound
  - `+12.87`  those lacking protein in their diets or who have a⟪ high⟫ corn
  - `+12.84`  and went on about it. But no, he⟪ has⟫ to
- *canonical k+*
  - `+4.48`  Vocal)⏎  7. Otona wa⟪ Wak⟫atte
  - `+4.32`  is meant for vintage-era hockey. What-the-⟪#@⟫!
  - `+4.21`  is the overall forecast? Can it look happy?⟪ Choose⟫ a
  - `+4.13`  is also going -- score two for young men with⟪ un⟫isex
  - `+4.13`  Colombia's military incursion into Ecuador, with ‘⟪respons⟫ibility
- *canonical q+*
  - `+6.80`  that is meant for vintage-era hockey. What-the⟪-⟫#@
  - `+5.05`  Building a Solar-Powered Tiny House⏎⏎Solar⟪-P⟫owered
  - `+4.84`  for or perhaps an unwelcome experience as your husband⟪ of⟫ 
  - `+4.73`  mourn him. But they are mourning his loss of⟪ "⟫free
  - `+4.26`  and office furniture section, I found this adjustable A⟪-⟫Frame

### L9 kv2 c65 (query head 4): 1.7% of the layer's work

pairing shares ++ 0.85 · +− 0.15 · −+ 0.00 · −− 0.00; mirror cos q 0.47, k 0.92; co-firing q 0.000, k 0.006; rates q 1.00/0.00, k 0.21/0.78

- **k+**
  - `+3.47`  Evaluation. Emerg Infect Dis. 2007⟪;⟫13
  - `+3.31` LAN IP Address" –  Matt Jun 4⟪ '⟫09
  - `+3.27`  save him from the barbaric deviation of his philosophy⟪.⏎⏎⏎⟫an
  - `+3.22`  Youtube Layout⏎⏎⏎Austin, TX -- (SBW⟪IRE⟫)
  - `+3.20`  how much data you need, at what frequency.⏎⏎⟪share⟫¦
- **k-**
  - `+3.98`  Claire’s biggest sin is her narrow-mindedness and⟪ over⟫protect
  - `+3.88`  we might be just treating the symptoms, leaving the⟪ gaping⟫ wound
  - `+3.85`  because it's hard to find. Youtube is a⟪ search⟫ engine
  - `+3.79`  just about menu, or experience. There's a⟪ difference⟫ between
  - `+3.73`  is. As soon as the bit breaks through the⟪ hard⟫ top
- **q+**
  - `+11.27`  and Compartmentalization⏎⏎Academic article⏎⟪ ⟫ •
  - `+10.62` Issue link:⏎⏎Contents of this Issue⏎⏎⏎Page ⟪29⟫ of
  - `+10.30`  coli Cluster Evaluation. Emerg Infect Dis. ⟪200⟫7
  - `+10.24` ! Go! Here We Go! Rock Lee⏎⟪ ⟫ 
  - `+9.89` The Fiery Cross Reviews⏎⏎  • Tatiana⟪⏎⟫   
- **q-**
  - `+0.00`  Diana Gabaldon Online⏎⏎⏎⏎Title : The Fi⟪ery⟫ Cross
  - `+0.00`  2006⏎⏎Twenty-Nine Medical Causes of⟪ “⟫Sch
  - `+0.00` ALL 2014⏎⏎⏎Issue link:⏎⏎Contents of⟪ this⟫ Issue
  - `+0.00` geny.onishchenko@uib.no⏎⟪ ⟫ •
  - `+0.00` ⏎⏎Dosage and best time to take?⏎⏎Is⟪ there⟫ a
- *canonical k+*
  - `+8.13`  to the average Joe uploading videos to the site.⟪ The⟫ videos
  - `+7.16`  your link it does not sound applicable at all.⟪ The⟫ market
  - `+7.11`  not expressing your potential or in case you are ignoring⟪ the⟫ interior
  - `+6.97`  US is negotiating for a military base. Meanwhile,⟪ the⟫ US
  - `+6.75`  advent of Man and India is no aberration.⏎⟪The⟫ Biblical
- *canonical q+*
  - `+7.62`  the mentally challenged. Remi (Vincent-G⟪u⟫illaume
  - `+7.52` 6 Bergen⏎  • Postal Address⏎    Post⟪b⟫oks
  - `+7.32` ! Rock Lee⏎⏎I’ve reviewed themes for N⟪AR⟫UTO
  - `+7.18`  shape varies depending on the species. For example,⟪ Ph⟫ala
  - `+7.17`  plus 600 ‘civilian’ contractors. The⟪ Pal⟫an

### L14 kv5 c30 (query head 11): 1.1% of the layer's work

pairing shares ++ 0.00 · +− 0.00 · −+ 0.66 · −− 0.34; mirror cos q 0.24, k 0.99; co-firing q 0.000, k 0.004; rates q 0.00/1.00, k 0.88/0.12

- **k+**
  - `+4.35` , or establish a VPN tunnel into the USA location⟪'s⟫ subnet
  - `+4.22`  a prolonged Saturn transit. Despite having the interpretation from⟪ the⟫ Moon
  - `+4.07`  that. haha So I would say for as long⟪ as⟫ I
  - `+4.07`  the song a lot and despite the song having some⟪ of⟫ the
  - `+3.93` izons’ arrived in Peru, the US’s only⟪ other⟫ close
- **k-**
  - `+2.58` SBWIRE) -- 12/26/⟪201⟫2
  - `+2.58`  sophisticated menus, toys, etc.," says Darren⟪ Tr⟫ist
  - `+2.46` -the-#@!%# is primeau,⟪ col⟫ton
  - `+2.38`  happened". ⏎⏎Two guys from the Dallas area⟪ cof⟫ounded
  - `+2.33`  August, it concluded a secret deal with Colombian President⟪ Uri⟫be
- **q+**
  - `+0.00`  Diana Gabaldon Online⏎⏎⏎⏎Title : The Fi⟪ery⟫ Cross
  - `+0.00`  2006⏎⏎Twenty-Nine Medical Causes of⟪ “⟫Sch
  - `+0.00` ALL 2014⏎⏎⏎Issue link:⏎⏎Contents of⟪ this⟫ Issue
  - `+0.00` geny.onishchenko@uib.no⏎⟪ ⟫ •
  - `+0.00` ⏎⏎Dosage and best time to take?⏎⏎Is⟪ there⟫ a
- **q-**
  - `+12.41`  finger, stempniak and van ryn⟪.⟫ Th
  - `+12.23` , four nits to pick:⏎⏎  1⟪.⟫ For
  - `+12.22`  from $47,183 to $218,202⟪.⟫ This
  - `+12.06`  in the day, you could hardly do it now⟪.⟫ But
  - `+12.02`  pushing myself to be that person they look up to⟪".⟫ 
- *canonical k+*
  - `+4.14` 1. The condition in which things are happening or⟪ being⟫ done
  - `+4.13`  of egg whites in cocktail recipes⏎⏎Raw eggs are⟪ all⟫ the
  - `+3.99`  misogynistic attitude isn't surprising considering the society he⟪ was⟫ born
  - `+3.91`  and Sons⏎⏎Making a living off of fishing seems⟪ to⟫ be
  - `+3.84`     Family and Genus⏎⏎    Orchids may⟪ be⟫ from
- *canonical q+*
  - `+0.18`  the toop surface all the way through the holes⟪ in⟫ the
  - `-0.24` EID Johnson JR. Escherichia coli⟪ Cluster⟫ Evaluation
  - `-0.26` 6⏎⏎Twenty-Nine Medical Causes of “Sch⟪izophren⟫ia
  - `-0.30`  in post-independence India. However, his own⟪ misogyn⟫istic
  - `-0.30` . One such root cause is what I call the⟪ action⟫/activity

### L14 kv2 c77 (query head 5): 1.1% of the layer's work

pairing shares ++ 0.20 · +− 0.80 · −+ 0.00 · −− 0.00; mirror cos q 0.67, k 0.99; co-firing q 0.000, k 0.001; rates q 1.00/0.00, k 0.04/0.96

- **k+**
  - `+2.75`  table below.⏎⏎Causes of Schizophrenia –⟪ well⟫-known
  - `+2.74`  videos to the site. The videos can be too⟪ hard⟫ to
  - `+2.74`  him. But they are mourning his loss of "⟪free⟫ speech
  - `+2.73`  location features a schedule and score board that showcase local⟪ high⟫ school
  - `+2.73`  fits Rock so well because it’s feisty,⟪ quick⟫,
- **k-**
  - `+5.64`  in 3,000) or slipping (1⟪ in⟫ 
  - `+5.64`  ideas of being acquired by a larger company.Gu⟪ill⟫ermo
  - `+5.46` ). Escherichia coli Cluster Evaluation. Emerging⟪ Infect⟫ious
  - `+5.39`  relationship with boyfriend Raphael (Sébastien Ric⟪ard⟫),
  - `+5.36`  Lee (Less Vocal)⏎  7. O⟪ton⟫a
- **q+**
  - `+11.61`  Candida infection⏎Huntington's chorea⟪⏎⏎⟫Almost
  - `+11.59`  12:42⏎never heard of the term⟪ "⟫back
  - `+11.58`  duct and the gland area is reddish and swollen⟪.⏎⏎⟫Di
  - `+11.50`  to the machine you want to remote into.⏎⏎An⟪ even⟫ less
  - `+11.20`  two for young men with unisex names.)⏎⏎This⟪ means⟫ some
- **q-**
  - `+0.00`  Diana Gabaldon Online⏎⏎⏎⏎Title : The Fi⟪ery⟫ Cross
  - `+0.00`  2006⏎⏎Twenty-Nine Medical Causes of⟪ “⟫Sch
  - `+0.00` ALL 2014⏎⏎⏎Issue link:⏎⏎Contents of⟪ this⟫ Issue
  - `+0.00` geny.onishchenko@uib.no⏎⟪ ⟫ •
  - `+0.00` ⏎⏎Dosage and best time to take?⏎⏎Is⟪ there⟫ a
- *canonical k+*
  - `+6.48`  this mean Sidney Crosby is Avril Lavigne?⟪ Short⟫ answer
  - `+6.37` arikeiyaku no Cinderella” by a⟪ long⟫ shot
  - `+6.35`  was anti Dalit and a scoundrel.⟪ Well⟫ her
  - `+6.33` 'll never read the Lord of the Rings books,⟪ high⟫ fantasy
  - `+6.14`  just as if you were on the network.⏎⏎A⟪ less⟫ secure
- *canonical q+*
  - `+13.86` , including in a recent (and a second not⟪-so⟫-re
  - `+13.05` 10. Shin•Seishun Sonomono⟪ (⟫Less
  - `+12.32`  12:42⏎never heard of the term⟪ "⟫back
  - `+11.95`  to the machine you want to remote into.⏎⏎An⟪ even⟫ less
  - `+11.35` , Avril has outgrown her whiny phase⟪.⟫ It

### L14 kv7 c34 (query head 15): 0.9% of the layer's work

pairing shares ++ 0.61 · +− 0.37 · −+ 0.01 · −− 0.02; mirror cos q 0.86, k 0.94; co-firing q 0.001, k 0.002; rates q 1.00/0.00, k 0.05/0.95

- **k+**
  - `+3.89`  of being wrong, since hockey is played on ice⟪.⏎⟫ 
  - `+3.88` Information on the use of egg whites in cocktail recipes⟪⏎⏎⟫Raw
  - `+3.87` 's do it!' and then it happened". ⟪⏎⏎⟫Two
  - `+3.83`  Free Speech, and Other Things People Don't Get⟪⏎⏎⟫By
  - `+3.83`  okay : Action, activity and the chance to play⟪⏎⏎⟫566
- **k-**
  - `+4.18`  death from choking on food is rated at 1⟪ in⟫ 
  - `+4.00`  classified as terrestrial. Lilies grow from fles⟪hy⟫ bulbs
  - `+3.74`  about the red tape.⏎⏎A: You can go⟪ back⟫ historically
  - `+3.70` ? If you look to trade market cycles then you⟪ want⟫ to
  - `+3.48`  lot and despite the song having some of the group⟪’s⟫ worst
- **q+**
  - `+20.14`  J. Peak⏎⏎The Problem of Crimes Against Tour⟪ists⟫⏎⏎
  - `+19.65`  myself to be that person they look up to".⟪ ⟫⏎⏎
  - `+19.34` cock Jan 15 '13 at 12:⟪14⟫⏎⏎
  - `+19.20`  Realities of Living in a Solar-Powered Tiny⟪ House⟫⏎⏎
  - `+18.52`  and/or a location⏎⏎Find a Lawyer⏎⏎More⟪ Options⟫⏎⏎
- **q-**
  - `+1.49`  Hockey Canada beat stop using that phrase "Canadian soil⟪"⟫ once
  - `+0.91`  hinting at the joys of a Christmas to come⟪?⏎⏎⏎⟫Of
  - `+0.84`  worth the money. Someone entertained 8-10⟪ ⟫4
  - `+0.78`  the same time frame, they were able to build⟪ ⟫30
  - `+0.70`  15 '13 at 12:42⏎⟪never⟫ heard
- *canonical k+*
  - `+7.76`  imperfections, which are easy enough to live with⟪.⏎⏎⏎⟫Much
  - `+7.68`  can be found at⏎⏎About Martell Brothers Studios⟪⏎⟫Mart
  - `+7.63` aku — solarblade @ 6:12 am⟪⏎⏎⏎⟫Track
  - `+7.56`  sense to incorporate price intelligence from 1 month ago⟪.⏎⟫ 
  - `+7.14` visiae. eLIFE. 43 pages⟪.⏎⟫Ac
- *canonical q+*
  - `+14.78` 26 (2004)⏎⏎by Ronald W. Gl⟪ensor⟫ &
  - `+14.54` agh Jan 15 '13 at 12:⟪42⟫⏎
  - `+14.36`  Matt Jun 4 '09 at 19:⟪10⟫⏎⏎
  - `+14.28`  obsessed with this genre right now.⟪ ⟫Any
  - `+14.10`   • Postal Address⏎    Postboks ⟪780⟫3


## Cards: `split_relu_rate1_s4000_ref2k`

Each card shows the split's four pole sides, then `tga_rerun_s4000_ref2k`'s channel of the same index.

### L4 kv1 c105 (query head 3): 2.0% of the layer's work

pairing shares ++ 1.00 · +− 0.00 · −+ 0.00 · −− 0.00; mirror cos q 0.85, k 0.05; co-firing q 0.000, k 0.000; rates q 1.00/0.00, k 0.98/0.00

- **k+**
  - `+8.44`  what else is happening within your astrological chart.⟪ The⟫ emotional
  - `+8.23`  your link it does not sound applicable at all.⟪ The⟫ market
  - `+8.19`  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary
  - `+8.11`  very companies, who were responsible for his troubles.⏎⏎⟪The⟫ Foreign
  - `+8.11`  delusions of grandeur with lack of insight.⟪ The⟫ patient
- **k-**
  - `+0.00`  Diana Gabaldon Online⏎⏎⏎⏎Title : The Fi⟪ery⟫ Cross
  - `+0.00`  2006⏎⏎Twenty-Nine Medical Causes of⟪ “⟫Sch
  - `+0.00` ALL 2014⏎⏎⏎Issue link:⏎⏎Contents of⟪ this⟫ Issue
  - `+0.00` geny.onishchenko@uib.no⏎⟪ ⟫ •
  - `+0.00` ⏎⏎Dosage and best time to take?⏎⏎Is⟪ there⟫ a
- **q+**
  - `+15.36` 29, 2014 4:32 PM⟪⏎⏎⟫Kick
  - `+15.34`  genus Lilium, which is part of the L⟪ili⟫ace
  - `+15.06` ious Diseases, 13(3), 520⟪.⏎⏎⟫To
  - `+14.81`  For Download⏎Last checked : 21 Minutes ago⟪!⏎⏎⟫The
  - `+14.74`  Ebisu Chuugaku — solarblade @ ⟪6⟫:
- **q-**
  - `+0.00`  Diana Gabaldon Online⏎⏎⏎⏎Title : The Fi⟪ery⟫ Cross
  - `+0.00`  2006⏎⏎Twenty-Nine Medical Causes of⟪ “⟫Sch
  - `+0.00` ALL 2014⏎⏎⏎Issue link:⏎⏎Contents of⟪ this⟫ Issue
  - `+0.00` geny.onishchenko@uib.no⏎⟪ ⟫ •
  - `+0.00` ⏎⏎Dosage and best time to take?⏎⏎Is⟪ there⟫ a
- *canonical k+*
  - `+6.69`  research community and for biomedical applications.⏎⏎In⟪ the⟫ News
  - `+6.44` I'm a 60% disabled vet myself.⟪ It⟫'s
  - `+6.36`  your link it does not sound applicable at all.⟪ The⟫ market
  - `+6.29` ” to make up for in leg height.⏎⏎In⟪ the⟫ desk
  - `+6.29`  they've known each other for 11 years.⟪ There⟫'s
- *canonical q+*
  - `+6.92`  genus Lilium, which is part of the L⟪ili⟫ace
  - `+6.66`  of highly similar but nonidentical clones.⏎⏎G⟪upt⟫a
  - `+6.63`  disease caused by a lack of Vitamin B3 (⟪ni⟫acin
  - `+6.62`  Go! Rock Lee⏎  2. O⟪ton⟫a
  - `+6.61` . Meanwhile, the US has requested that Uruguay and⟪ Par⟫aguay

### L4 kv4 c46 (query head 8): 1.4% of the layer's work

pairing shares ++ 0.01 · +− 0.02 · −+ 0.11 · −− 0.86; mirror cos q -0.06, k 0.84; co-firing q 0.020, k 0.003; rates q 0.02/1.00, k 0.07/0.88

- **k+**
  - `+4.95`  implode. Put those two into the smoldering⟪ ca⟫uld
  - `+4.86` ¦improve this answer⏎Backtesting and Back⟪C⟫asting
  - `+4.75`  including in a recent (and a second not-so⟪-re⟫cent
  - `+4.57`  top? For shame.⏎⏎For lack of anything less⟪ c⟫liche
  - `+4.47` 200mg, it's meant to be a natural⟪ cl⟫omid
- **k-**
  - `+7.37`  sense to incorporate price intelligence from 1 month ago⟪.⏎⟫ 
  - `+7.07`  scientistat the University of Bern, in a statement⟪.⟫ So
  - `+6.91`  together, so don't let this article discourage you⟪!⏎⏎⟫So
  - `+6.74`  is no aberration.⏎The Biblical story of creation⟪ itself⟫ assigns
  - `+6.57` 60% disabled vet myself. It's never occurred⟪ to⟫ me
- **q+**
  - `+4.22`  to build 30 in Atlanta and only two in⟪ St⟫.
  - `+4.03` ¦improve this answer⏎Backtesting and Back⟪C⟫asting
  - `+3.91`   2. Otona wa Wakatte⟪ K⟫uren
  - `+3.76`  height at 45”. Without its legs, the⟪ L⟫ACK
  - `+3.49`  is played on ice.⏎  2. Can⟪ T⟫SN
- **q-**
  - `+21.90`  job, such as your business quickly scans the blog⟪osphere⟫ of
  - `+21.89`  sense to incorporate price intelligence from 1 month ago⟪.⏎⟫ 
  - `+21.68`  added by the editor to define and explain each disorder⟪.)⏎⏎⟫The
  - `+21.30`  regarding molecular profiling as an epidemiologic tool (1⟪).⟫ First
  - `+21.00` . Time seems to go by incredibly quickly and painstaking⟪ly⟫ slow
- *canonical k+*
  - `+4.89`  Wakatte Kurenai⏎  3.⟪ Hob⟫o
  - `+4.77` SP Daily News / Convenience Stores)⏎⏎Jim Fisher⏎⏎⟪HO⟫UST
  - `+4.65`  8-10 4 year olds (plus⟪ Had⟫)
  - `+4.44`  TV unit - the LACK.⏎⏎I measured my⟪ el⟫bo
  - `+4.36`  economic efficiency for the company. Guillermo’s first⟪ found⟫ out
- *canonical q+*
  - `+6.66`  as well as desserts," Tristano says.⟪ "⟫Overall
  - `+6.51` 12 am⏎⏎⏎Track Listing⏎⏎  1.⟪ Go⟫!
  - `+6.49`  appliances⏎⏎Like I said, I initially ass⟪umed⟫ my
  - `+6.27`  the Uranus transit.⏎⏎Some common manifestations of ⟪ด⟫ู
  - `+6.24`  (of communication) that members expect are called “⟪con⟫ventions

### L4 kv6 c47 (query head 12): 1.3% of the layer's work

pairing shares ++ 0.00 · +− 0.00 · −+ 0.21 · −− 0.79; mirror cos q 0.78, k 0.91; co-firing q 0.006, k 0.004; rates q 0.01/0.99, k 0.24/0.73

- **k+**
  - `+8.30`  in 3,000) or slipping (1⟪ in⟫ 
  - `+7.69` . Despite having the interpretation from the Moon and Venus⟪ trans⟫its
  - `+6.87`  a favorite childhood book... I would one of my⟪ favorite⟫ books
  - `+6.30`  refused to rent apartments to black people, or the⟪ time⟫ be
  - `+6.29` 30 years and his sons have been working haag⟪and⟫sons
- **k-**
  - `+5.26`  for parents. Sixty-seven percent of consum-⟪ ers⟫ say
  - `+5.22`  no right that protects an NBA owner from getting the⟪ axe⟫ from
  - `+5.01`  cream cone cupcakes (thank you pinterest), and opened⟪ presents⟫.
  - `+4.99` ⏎⏎The new agreement increases the 250 US military⟪ operatives⟫ now
  - `+4.89`  PFGE is necessary to improve specificity, thereby avoiding⟪ fruit⟫less
- **q+**
  - `+4.52` . Despite having the interpretation from the Moon and Venus⟪ trans⟫its
  - `+4.13`  some develop underground stems called stolons. All⟪ l⟫ilies
  - `+3.59`  one of Guillermo’s distributors. One of Guill⟪ermo⟫’s
  - `+3.33`  for info, because it's hard to find.⟪ Youtube⟫ is
  - `+3.28` a Solar-Powered Tiny House⏎⏎Solar-Powered⟪ Tiny⟫ House
- **q-**
  - `+13.35` ⏎⏎The new agreement increases the 250 US military⟪ operatives⟫ now
  - `+13.16`  was removed from many cocktails was due to some bad⟪ publicity⟫.
  - `+13.06` -forecasting/⏎⏎Other suggestions?⏎⏎share¦im⟪prove⟫ this
  - `+13.05`  entity. There is no right to free speech at⟪ work⟫ (
  - `+13.04`  you to do it. They're tough. With⟪ permitting⟫ and
- *canonical k+*
  - `+4.23`   • Phone+47 55 58 ⟪44⟫ 
  - `+4.04`  :⏎Rating :⏎ISBN : 978044022166⟪1⟫⏎
  - `+3.69` , activity and the chance to play⏎⏎566946⟪377⟫6
  - `+3.44`  Visit our professional site⏎⏎Please enter a legal issue⟪ and⟫/or
  - `+3.40` 29, 2019, last accessed July ⟪7⟫,
- *canonical q+*
  - `-0.06`   • Phone+47 55 58 ⟪44⟫ 
  - `-0.07`  Perception," in The Business Professor, updated September ⟪29⟫,
  - `-0.08` Issue link:⏎⏎Contents of this Issue⏎⏎⏎Page ⟪29⟫ of
  - `-0.10` ⏎Author :⏎Rating :⏎ISBN : 978044⟪022⟫166
  - `-0.12`  Tourists⏎⏎This guide addresses tourist crime, beginning⟪ by⟫ describing

### L9 kv2 c32 (query head 4): 4.0% of the layer's work

pairing shares ++ 0.00 · +− 0.00 · −+ 0.00 · −− 1.00; mirror cos q 0.37, k -0.01; co-firing q 0.000, k 0.000; rates q 0.00/1.00, k 0.00/0.00

- **k+**
  - `+0.00`  Diana Gabaldon Online⏎⏎⏎⏎Title : The Fi⟪ery⟫ Cross
  - `+0.00`  2006⏎⏎Twenty-Nine Medical Causes of⟪ “⟫Sch
  - `+0.00` ALL 2014⏎⏎⏎Issue link:⏎⏎Contents of⟪ this⟫ Issue
  - `+0.00` geny.onishchenko@uib.no⏎⟪ ⟫ •
  - `+0.00` ⏎⏎Dosage and best time to take?⏎⏎Is⟪ there⟫ a
- **k-**
  - `+0.00`  Diana Gabaldon Online⏎⏎⏎⏎Title : The Fi⟪ery⟫ Cross
  - `+0.00`  2006⏎⏎Twenty-Nine Medical Causes of⟪ “⟫Sch
  - `+0.00` ALL 2014⏎⏎⏎Issue link:⏎⏎Contents of⟪ this⟫ Issue
  - `+0.00` geny.onishchenko@uib.no⏎⟪ ⟫ •
  - `+0.00` ⏎⏎Dosage and best time to take?⏎⏎Is⟪ there⟫ a
- **q+**
  - `+0.00`  Diana Gabaldon Online⏎⏎⏎⏎Title : The Fi⟪ery⟫ Cross
  - `+0.00`  2006⏎⏎Twenty-Nine Medical Causes of⟪ “⟫Sch
  - `+0.00` ALL 2014⏎⏎⏎Issue link:⏎⏎Contents of⟪ this⟫ Issue
  - `+0.00` geny.onishchenko@uib.no⏎⟪ ⟫ •
  - `+0.00` ⏎⏎Dosage and best time to take?⏎⏎Is⟪ there⟫ a
- **q-**
  - `+10.79`  including in a recent (and a second not-so⟪-re⟫cent
  - `+10.53`  the mentally challenged. Remi (Vincent-G⟪u⟫illaume
  - `+10.30` ! Rock Lee⏎⏎I’ve reviewed themes for N⟪AR⟫UTO
  - `+10.26`  half the continent without refuelling. The Puerto⟪ Sal⟫gar
  - `+10.21`  then kick starts production of FSH (Fol⟪lic⟫le
- *canonical k+*
  - `+4.48`  Vocal)⏎  7. Otona wa⟪ Wak⟫atte
  - `+4.32`  is meant for vintage-era hockey. What-the-⟪#@⟫!
  - `+4.21`  is the overall forecast? Can it look happy?⟪ Choose⟫ a
  - `+4.13`  is also going -- score two for young men with⟪ un⟫isex
  - `+4.13`  Colombia's military incursion into Ecuador, with ‘⟪respons⟫ibility
- *canonical q+*
  - `+6.80`  that is meant for vintage-era hockey. What-the⟪-⟫#@
  - `+5.05`  Building a Solar-Powered Tiny House⏎⏎Solar⟪-P⟫owered
  - `+4.84`  for or perhaps an unwelcome experience as your husband⟪ of⟫ 
  - `+4.73`  mourn him. But they are mourning his loss of⟪ "⟫free
  - `+4.26`  and office furniture section, I found this adjustable A⟪-⟫Frame

### L9 kv6 c58 (query head 13): 3.7% of the layer's work

pairing shares ++ 0.00 · +− 0.00 · −+ 0.07 · −− 0.93; mirror cos q 0.37, k 0.96; co-firing q 0.000, k 0.004; rates q 0.00/1.00, k 0.35/0.61

- **k+**
  - `+6.03`  to free speech in a social club. And there⟪ is⟫ no
  - `+4.92`  award is not about who played the best; it⟪'s⟫ about
  - `+4.78` 8. Hobo Brazil (Less Vocal)⏎ ⟪ ⟫9
  - `+4.72`  sites are] few and far between in those markets⟪,⟫ as
  - `+4.43`  is an annoying bit of faux-gravitas that⟪ has⟫ the
- **k-**
  - `+4.71` , 2015 Portland, OR⏎⏎Center for⟪ Problem⟫-O
  - `+4.69` biomedical applications.⏎⏎In the News⏎⏎How a⟪ large⟫ protein
  - `+4.56`  Using, Abusing and thinking about taking over the⟪ counter⟫ items
  - `+4.52`  is pleased to announce the launch of their Ind⟪ieg⟫ogo
  - `+4.50` , November 8, 2014⏎⏎S⟪ister⟫hood
- **q+**
  - `+0.00`  Diana Gabaldon Online⏎⏎⏎⏎Title : The Fi⟪ery⟫ Cross
  - `+0.00`  2006⏎⏎Twenty-Nine Medical Causes of⟪ “⟫Sch
  - `+0.00` ALL 2014⏎⏎⏎Issue link:⏎⏎Contents of⟪ this⟫ Issue
  - `+0.00` geny.onishchenko@uib.no⏎⟪ ⟫ •
  - `+0.00` ⏎⏎Dosage and best time to take?⏎⏎Is⟪ there⟫ a
- **q-**
  - `+12.24`  Article⏎⏎⏎Highlight and copy the desired format.⏎⏎E⟪ID⟫ Johnson
  - `+12.16` ite this article as:"Communication and Individual Perception,"⟪ in⟫ The
  - `+12.13`  that after decades of debate and proselytizing⟪ about⟫ e
  - `+11.97`  -- Martell Brothers Studios, LLC is pleased to⟪ announce⟫ the
  - `+11.90`  wheels...⏎⏎It's almost as if Taylor Hall is⟪ to⟫ John
- *canonical k+*
  - `+7.25` 53 A/B⏎    5006 Bergen⏎⟪ ⟫ •
  - `+7.00`  Sonomono (Subculture edition only)⏎ ⟪ ⟫6
  - `+6.77` , depending on the epidemiologic context (e.g⟪.,⟫ localized
  - `+6.16` .⏎⏎  • Melissa ♥ Dog Lover ♥ Martin⏎⟪   ⟫ 
  - `+5.78`  the flowers to identify lilies and orchids.⏎⏎⏎⟪   ⟫ L
- *canonical q+*
  - `+6.31`  stop the relationship between her son and the young woman⟪ from⟫ developing
  - `+5.30`  go through [in those markets], especially if you⟪ can⟫ easily
  - `+5.29` SBWIRE) -- 12/26/⟪201⟫2
  - `+5.24`  is to Hilary Duff.⏎⏎The Calgary Kingston⟪ hockey⟫ phen
  - `+5.14` lander movie or something. I don't know if⟪ what⟫ I

### L9 kv6 c117 (query head 12): 3.6% of the layer's work

pairing shares ++ 0.76 · +− 0.24 · −+ 0.00 · −− 0.00; mirror cos q 0.37, k 0.97; co-firing q 0.000, k 0.004; rates q 1.00/0.00, k 0.36/0.61

- **k+**
  - `+5.41`  horizontally, swelling into false bulbs that grow leaves,⟪ or⟫ from
  - `+4.46` , and no, neither public funds for a stadium⟪ nor⟫ favorable
  - `+4.46`  instability, depression, and delusions of grandeur⟪ with⟫ lack
  - `+4.30`  bid/ask vs. trades, order book dynamics⟪?⏎⏎⟫When
  - `+4.18`  location's subnet & simply allow RDC connections locally⟪.⏎⏎⟫share
- **k-**
  - `+6.29`  R. (2007). Escherichia⟪ coli⟫ Cluster
  - `+5.13`  making this decision?⏎⏎The Realities of Living in⟪ a⟫ Solar
  - `+5.08`  Gabaldon Online⏎⏎⏎⏎Title : The Fiery⟪ Cross⟫⏎
  - `+5.02`  time getting drinks as she did playing!⏎⏎Happy ⟪4⟫th
  - `+4.85` 2015 Portland, OR⏎⏎Center for Problem-O⟪rient⟫ed
- **q+**
  - `+12.49` ypripedium, or lady’s slipper orch⟪ids⟫,
  - `+12.42`  prevent the escape of farmed fish into nearby water⟪ways⟫,
  - `+12.40`  sense to incorporate price intelligence from 1 month ago⟪.⏎⟫ 
  - `+12.10` , hedonistic culture, and myriad potential victims⟪.⏎⟫ 
  - `+11.70`  hormone) followed by LH (Luteinizing⟪ hormone⟫)
- **q-**
  - `+0.00`  Diana Gabaldon Online⏎⏎⏎⏎Title : The Fi⟪ery⟫ Cross
  - `+0.00`  2006⏎⏎Twenty-Nine Medical Causes of⟪ “⟫Sch
  - `+0.00` ALL 2014⏎⏎⏎Issue link:⏎⏎Contents of⟪ this⟫ Issue
  - `+0.00` geny.onishchenko@uib.no⏎⟪ ⟫ •
  - `+0.00` ⏎⏎Dosage and best time to take?⏎⏎Is⟪ there⟫ a
- *canonical k+*
  - `+5.99`  enough in the book to keep you, but on⟪ the⟫ whole
  - `+5.99`  her narrow-mindedness and overprotectiveness. Around⟪ the⟫ edges
  - `+5.91`  during ovulation.⏎    FSH is released at⟪ the⟫ start
  - `+5.88`  not expressing your potential or in case you are ignoring⟪ the⟫ interior
  - `+5.87` 's not exactly an insane argument. In fact,⟪ the⟫ argument
- *canonical q+*
  - `+6.52` 2007). Escherichia coli Cluster Evaluation⟪.⟫ Emerging
  - `+6.26` )⏎  8. Hobo Brazil (Less⟪ Vocal⟫)⏎
  - `+6.05`  (2022). The Nuclear Pore Complex:⟪ Birth⟫,
  - `+6.02`  : 21 Minutes ago!⏎⏎The Fiery Cross⟪ Reviews⟫⏎⏎
  - `+5.99`  Concepts Paper FIN 571 Guillermo Furniture Store Concepts⟪ Paper⟫ Son

### L14 kv3 c72 (query head 7): 2.1% of the layer's work

pairing shares ++ 0.35 · +− 0.65 · −+ 0.00 · −− 0.00; mirror cos q 0.46, k 0.95; co-firing q 0.000, k 0.008; rates q 1.00/0.00, k 0.13/0.87

- **k+**
  - `+3.67`  overhead expenses such as salaries, utilities, taxes and⟪ insurance⟫.
  - `+3.45`  plug in a few important items like my⟪ laptop⟫.
  - `+3.35`  Carey. "I'm a 60% disabled⟪ vet⟫ myself
  - `+3.29`  of branding and culture. "I am inspired by⟪ branding⟫ because
  - `+3.26`  to local water bodies. 3. Employs⟪ hormones⟫,
- **k-**
  - `+6.00`  All lilies are perennials, but most⟪ of⟫ these
  - `+5.90` , including in a recent (and a second not⟪-so⟫-re
  - `+5.73` ? Everyone does it, sure, but that's⟪ no⟫ logic
  - `+5.57`  and specialty drinks, as well as desserts," Tr⟪ist⟫ano
  - `+5.44`  (Less Vocal)⏎⏎1. Go! Go!⟪ Here⟫ We
- **q+**
  - `+10.23`  the different pieces of my tiny house would come together⟪,⟫ I
  - `+10.12`  and invested in the characters, and there's just⟪ enough⟫ in
  - `+10.07` A TV console hack⏎⏎⏎⏎  • IKEA L⟪ACK⟫ TV
  - `+10.05`  learning to do but on a basic level, I⟪ understand⟫ how
  - `+10.01`  treating the symptoms, leaving the gaping wound untouched.⟪ A⟫ strategic
- **q-**
  - `+0.00`  Diana Gabaldon Online⏎⏎⏎⏎Title : The Fi⟪ery⟫ Cross
  - `+0.00`  2006⏎⏎Twenty-Nine Medical Causes of⟪ “⟫Sch
  - `+0.00` ALL 2014⏎⏎⏎Issue link:⏎⏎Contents of⟪ this⟫ Issue
  - `+0.00` geny.onishchenko@uib.no⏎⟪ ⟫ •
  - `+0.00` ⏎⏎Dosage and best time to take?⏎⏎Is⟪ there⟫ a
- *canonical k+*
  - `+4.93`  aim to understand the mechanisms that govern pro⟪te⟫ost
  - `+4.60`  of this is part of a build-up of US⟪ military⟫ power
  - `+4.52`  responsible for his troubles.⏎⏎The Foreign company use of⟪ technology⟫ to
  - `+4.42` .com/what-is-backcasting-and-difference-⟪forecast⟫ing
  - `+4.39` consider Building a Solar-Powered Tiny House⏎⏎⟪Solar⟫-P
- *canonical q+*
  - `+6.59`  Section 7 speech). There is no right to⟪ free⟫ speech
  - `+6.16` 5 Portland, OR⏎⏎Center for Problem-Orient⟪ed⟫ Pol
  - `+5.99`  also recognize a local high school student for their academic⟪ and⟫ athletic
  - `+5.91`  and resolving power of conventional methods such as pulsed⟪-field⟫ gel
  - `+5.87`  this tends to happen in poorer countries with underdevelop⟪ed⟫ infra

### L14 kv2 c77 (query head 5): 1.7% of the layer's work

pairing shares ++ 0.21 · +− 0.77 · −+ 0.00 · −− 0.02; mirror cos q 0.78, k 0.97; co-firing q 0.000, k 0.003; rates q 1.00/0.00, k 0.06/0.94

- **k+**
  - `+4.06` -established relationship exists between increases in crime and tourism;⟪ major⟫ economic
  - `+3.78`  meaning bringing their food to the table quickly. The⟪ little⟫ things
  - `+3.68`  this mean Sidney Crosby is Avril Lavigne?⟪ Short⟫ answer
  - `+3.67`  me to search Youtube for info, because it's⟪ hard⟫ to
  - `+3.61`  Boston and not in metro New York. For the⟪ vast⟫ majority
- **k-**
  - `+8.50`  for nuclear pore complex biogenesis in S. cere⟪vis⟫iae
  - `+8.18` )⏎  6. Go! Go! Here⟪ We⟫ Go
  - `+7.32`  relationship with boyfriend Raphael (Sébastien Ric⟪ard⟫),
  - `+7.30`  ideas of being acquired by a larger company.Gu⟪ill⟫ermo
  - `+7.28`  A L L 2 0 1 ⟪4⟫ Each
- **q+**
  - `+10.37`  Candida infection⏎Huntington's chorea⟪⏎⏎⟫Almost
  - `+10.28`  for young men with unisex names.)⏎⏎This means⟪ some⟫ over
  - `+10.07`  more risk than regular day-to-day living.⏎⏎Now⟪ that⟫ those
  - `+9.94`  simple as you might think.⏎⏎Because I know so⟪ many⟫ would
  - `+9.73`  can be successfully treated by the endoscopic technique.⟪ Sometimes⟫ overly
- **q-**
  - `+0.00`  Diana Gabaldon Online⏎⏎⏎⏎Title : The Fi⟪ery⟫ Cross
  - `+0.00`  2006⏎⏎Twenty-Nine Medical Causes of⟪ “⟫Sch
  - `+0.00` ALL 2014⏎⏎⏎Issue link:⏎⏎Contents of⟪ this⟫ Issue
  - `+0.00` geny.onishchenko@uib.no⏎⟪ ⟫ •
  - `+0.00` ⏎⏎Dosage and best time to take?⏎⏎Is⟪ there⟫ a
- *canonical k+*
  - `+6.48`  this mean Sidney Crosby is Avril Lavigne?⟪ Short⟫ answer
  - `+6.37` arikeiyaku no Cinderella” by a⟪ long⟫ shot
  - `+6.35`  was anti Dalit and a scoundrel.⟪ Well⟫ her
  - `+6.33` 'll never read the Lord of the Rings books,⟪ high⟫ fantasy
  - `+6.14`  just as if you were on the network.⏎⏎A⟪ less⟫ secure
- *canonical q+*
  - `+13.86` , including in a recent (and a second not⟪-so⟫-re
  - `+13.05` 10. Shin•Seishun Sonomono⟪ (⟫Less
  - `+12.32`  12:42⏎never heard of the term⟪ "⟫back
  - `+11.95`  to the machine you want to remote into.⏎⏎An⟪ even⟫ less
  - `+11.35` , Avril has outgrown her whiny phase⟪.⟫ It

### L14 kv6 c25 (query head 12): 1.3% of the layer's work

pairing shares ++ 0.00 · +− 0.00 · −+ 0.28 · −− 0.72; mirror cos q 0.04, k 0.98; co-firing q 0.000, k 0.004; rates q 0.00/1.00, k 0.32/0.63

- **k+**
  - `+4.88`  Courtney C. Stevens. I loved it. ⏎⟪8⟫.
  - `+4.66`  someone else.⏎⏎To comprehend the emotional response within your⟪ chart⟫ you
  - `+4.57`  simply allow RDC connections locally.⏎⏎share¦im⟪prove⟫ this
  - `+4.55`  amantadine, anti-viral drugs⏎⟪Plate⟫lets
  - `+4.36` , you go a mile and it's a different⟪ city⟫ who
- **k-**
  - `+5.78`  joys of a Christmas to come?⏎⏎⏎Of course it⟪ would⟫ be
  - `+5.77`  speech would have even a slight chance of speech protection⟪ would⟫ be
  - `+5.43`  engaged so everyone can enjoy the experience. "This⟪ could⟫ be
  - `+5.27` ,183 to $218,202. This possibility⟪ could⟫ regain
  - `+5.21`  a bar or restaurant owner that the risk of illness⟪ is⟫ small
- **q+**
  - `+3.83` . –  chrisaycock Jan 15⟪ '⟫13
  - `+3.43` LAN IP Address" –  Matt Jun 4⟪ '⟫09
  - `+2.56` ⏎Author :⏎Rating :⏎ISBN : 978044⟪022⟫166
  - `+2.12` :10.3201/eid1303.⟪041⟫085
  - `+1.77` 400 % from $47,183 to $218⟪,⟫202
- **q-**
  - `+10.13`  best know cocktails that use eggs are flips, s⟪ours⟫ and
  - `+9.81`  in a cynical street language, comes up every now⟪ and⟫ then
  - `+9.64`  consolidating costs as well as manufacturing. This option⟪ was⟫ undesirable
  - `+9.59`  is the weekly visit. You have to sat-⟪ is⟫fy
  - `+9.50`  the NHL's No. 1 overall draft choice⟪ should⟫ slide
- *canonical k+*
  - `+5.40`  may think is happening. Therefore, as a result⟪,⟫ our
  - `+5.01` . I knew that solar panels provide DC energy,⟪ so⟫ I
  - `+4.85`  from the transits point to sadness? Look for⟪ a⟫ prolonged
  - `+4.27`  wouldn't agree. I know I'm the minority⟪ in⟫ this
  - `+4.24`  an annoying bit of faux-gravitas that has⟪ the⟫ added
- *canonical q+*
  - `+5.52`  career. Almost any player that comes to the Blue⟪hole⟫ gets
  - `+5.43`  Action, activity and the chance to play⏎⏎566⟪946⟫377
  - `+5.23`  to live with.⏎⏎⏎Much of this ode to the⟪ human⟫ spirit
  - `+4.96`  case you are ignoring the interior voice within then your⟪ people⟫,
  - `+4.94`  server.)⏎⏎share¦improve this answer⏎⏎You⟪'d⟫ either

