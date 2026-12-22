# Pole-split TGA on allenai/olmicro-810m-base

32 held-out documents, 512 tokens.

## Fidelity

| run | init layer KL | final layer KL (frozen) | e2e KL | e2e Δloss |
|---|---:|---:|---:|---:|
| `split_silu_s4000_ref2k` | 0.6669 | 0.0049 | 0.0005 | +0.0004 |
| `split_silu_rate0.3_s4000_ref2k` | 0.6669 | 0.0160 | 0.0011 | +0.0013 |
| `split_silu_rate1_s4000_ref2k` | 0.6669 | 0.0359 | 0.0023 | +0.0020 |
| `split_silu_rate3_s4000_ref2k` | 0.6669 | 0.0140 | 0.0010 | +0.0004 |
| `tga_rerun_s4000_ref2k` | 0.8747 | 0.0600 | 0.0042 | +0.0038 |

## Where the work goes

Share of |work| by pole pairing, and the pairing's signed work (positive: it moves attention the way the score's sign says, toward keys whose pole is up for `++`/`−−`, away from them for `+−`/`−+`).

| run | layer | ++ | +− | −+ | −− | signed ++ / +− / −+ / −− |
|---|---|---:|---:|---:|---:|---|
| `split_silu_s4000_ref2k` | L4 | 0.332 | 0.202 | 0.207 | 0.259 | +0.24 / +0.14 / +0.14 / +0.16 |
| `split_silu_s4000_ref2k` | L9 | 0.323 | 0.213 | 0.212 | 0.252 | +0.22 / +0.14 / +0.14 / +0.15 |
| `split_silu_s4000_ref2k` | L14 | 0.319 | 0.199 | 0.209 | 0.274 | +0.23 / +0.14 / +0.15 / +0.18 |
| `split_silu_rate0.3_s4000_ref2k` | L4 | 0.272 | 0.223 | 0.283 | 0.222 | +0.07 / +0.03 / +0.04 / +0.05 |
| `split_silu_rate0.3_s4000_ref2k` | L9 | 0.277 | 0.219 | 0.279 | 0.225 | +0.05 / +0.04 / +0.08 / +0.05 |
| `split_silu_rate0.3_s4000_ref2k` | L14 | 0.263 | 0.242 | 0.267 | 0.227 | +0.04 / +0.08 / +0.08 / +0.02 |
| `split_silu_rate1_s4000_ref2k` | L4 | 0.251 | 0.239 | 0.280 | 0.230 | -0.02 / +0.06 / +0.08 / -0.01 |
| `split_silu_rate1_s4000_ref2k` | L9 | 0.255 | 0.232 | 0.288 | 0.226 | -0.10 / +0.12 / +0.16 / -0.09 |
| `split_silu_rate1_s4000_ref2k` | L14 | 0.255 | 0.242 | 0.273 | 0.230 | -0.05 / +0.10 / +0.11 / -0.05 |
| `split_silu_rate3_s4000_ref2k` | L4 | 0.238 | 0.237 | 0.248 | 0.276 | +0.05 / +0.02 / +0.03 / +0.07 |
| `split_silu_rate3_s4000_ref2k` | L9 | 0.244 | 0.245 | 0.250 | 0.260 | +0.01 / +0.04 / +0.05 / +0.02 |
| `split_silu_rate3_s4000_ref2k` | L14 | 0.236 | 0.243 | 0.230 | 0.290 | +0.06 / +0.06 / +0.06 / +0.08 |
| `tga_rerun_s4000_ref2k` | L4 | 1.000 | 0.000 | 0.000 | 0.000 | +0.63 / +0.00 / +0.00 / +0.00 |
| `tga_rerun_s4000_ref2k` | L9 | 1.000 | 0.000 | 0.000 | 0.000 | +0.69 / +0.00 / +0.00 / +0.00 |
| `tga_rerun_s4000_ref2k` | L14 | 1.000 | 0.000 | 0.000 | 0.000 | +0.69 / +0.00 / +0.00 / +0.00 |

## How far the poles untie

Per channel row (query rows per query head, key rows per KV head): cos(W⁻, −W⁺) is 1 when tied. Co-firing is the share of tokens where both poles' pre-activations are positive (0 when tied); corr is the two pre-activations' correlation (−1 when tied). Medians over channels, with the 10th percentile of the mirror cosine.

| run | layer | side | mirror cos med (p10) | +pole cos to start | −pole cos to start | ‖W⁻‖/‖W⁺‖ | rate + / − | co-firing | corr |
|---|---|---|---:|---:|---:|---:|---|---:|---:|
| `split_silu_s4000_ref2k` | L4 | q | 0.994 (0.971) | 0.796 | 0.790 | 0.99 | 0.53 / 0.51 | 0.045 | -1.00 |
| `split_silu_s4000_ref2k` | L4 | k | 0.992 (0.970) | 0.788 | 0.786 | 1.00 | 0.49 / 0.51 | 0.020 | -0.99 |
| `split_silu_s4000_ref2k` | L9 | q | 0.987 (0.979) | 0.795 | 0.790 | 0.99 | 0.54 / 0.53 | 0.074 | -0.99 |
| `split_silu_s4000_ref2k` | L9 | k | 0.994 (0.976) | 0.777 | 0.775 | 1.00 | 0.49 / 0.51 | 0.018 | -0.99 |
| `split_silu_s4000_ref2k` | L14 | q | 0.985 (0.955) | 0.754 | 0.749 | 1.00 | 0.56 / 0.62 | 0.168 | -0.99 |
| `split_silu_s4000_ref2k` | L14 | k | 0.989 (0.961) | 0.766 | 0.765 | 1.00 | 0.49 / 0.50 | 0.024 | -0.99 |
| `split_silu_rate0.3_s4000_ref2k` | L4 | q | 0.970 (0.908) | 0.662 | 0.664 | 1.04 | 0.01 / 0.00 | 0.000 | -0.97 |
| `split_silu_rate0.3_s4000_ref2k` | L4 | k | 0.961 (0.902) | 0.688 | 0.707 | 1.00 | 0.22 / 0.19 | 0.000 | -0.92 |
| `split_silu_rate0.3_s4000_ref2k` | L9 | q | 0.938 (0.869) | 0.677 | 0.695 | 1.02 | 0.01 / 0.01 | 0.000 | -0.97 |
| `split_silu_rate0.3_s4000_ref2k` | L9 | k | 0.962 (0.872) | 0.693 | 0.710 | 1.00 | 0.23 / 0.20 | 0.000 | -0.92 |
| `split_silu_rate0.3_s4000_ref2k` | L14 | q | 0.967 (0.935) | 0.737 | 0.737 | 1.03 | 0.01 / 0.01 | 0.000 | -0.97 |
| `split_silu_rate0.3_s4000_ref2k` | L14 | k | 0.954 (0.865) | 0.773 | 0.788 | 1.00 | 0.19 / 0.18 | 0.000 | -0.92 |
| `split_silu_rate1_s4000_ref2k` | L4 | q | 0.934 (0.768) | 0.549 | 0.551 | 1.03 | 0.00 / 0.00 | 0.000 | -0.95 |
| `split_silu_rate1_s4000_ref2k` | L4 | k | 0.838 (0.500) | 0.481 | 0.491 | 1.00 | 0.08 / 0.06 | 0.000 | -0.78 |
| `split_silu_rate1_s4000_ref2k` | L9 | q | 0.888 (0.758) | 0.602 | 0.612 | 1.04 | 0.00 / 0.00 | 0.000 | -0.95 |
| `split_silu_rate1_s4000_ref2k` | L9 | k | 0.862 (0.466) | 0.512 | 0.544 | 1.00 | 0.10 / 0.07 | 0.000 | -0.76 |
| `split_silu_rate1_s4000_ref2k` | L14 | q | 0.939 (0.821) | 0.635 | 0.640 | 1.02 | 0.00 / 0.00 | 0.000 | -0.94 |
| `split_silu_rate1_s4000_ref2k` | L14 | k | 0.843 (0.562) | 0.588 | 0.610 | 1.00 | 0.08 / 0.07 | 0.000 | -0.77 |
| `split_silu_rate3_s4000_ref2k` | L4 | q | 0.938 (0.848) | 0.453 | 0.451 | 1.00 | 0.00 / 0.00 | 0.000 | -0.96 |
| `split_silu_rate3_s4000_ref2k` | L4 | k | 0.934 (0.138) | 0.325 | 0.342 | 1.00 | 0.00 / 0.00 | 0.000 | -0.74 |
| `split_silu_rate3_s4000_ref2k` | L9 | q | 0.945 (0.756) | 0.398 | 0.398 | 1.01 | 0.00 / 0.00 | 0.000 | -0.95 |
| `split_silu_rate3_s4000_ref2k` | L9 | k | 0.920 (-0.015) | 0.269 | 0.277 | 1.00 | 0.00 / 0.00 | 0.000 | -0.84 |
| `split_silu_rate3_s4000_ref2k` | L14 | q | 0.951 (0.588) | 0.659 | 0.663 | 1.01 | 0.00 / 0.00 | 0.000 | -0.94 |
| `split_silu_rate3_s4000_ref2k` | L14 | k | 0.946 (0.517) | 0.588 | 0.597 | 1.00 | 0.00 / 0.00 | 0.000 | -0.81 |

## Firing

Per pole side and layer: the mean firing rate over channels, the share of poles that never fire on these documents (dead), the shares firing on under 10% and over 50% of tokens, and the median threshold (keys in pinned standard deviations; 0 without thresholds).

| run | layer | side | mean rate | dead | < 10% | > 50% | median θ |
|---|---|---|---:|---:|---:|---:|---:|
| `split_silu_s4000_ref2k` | L4 | q+ | 0.535 | 0.000 | 0.027 | 0.574 | +0.00 |
| `split_silu_s4000_ref2k` | L4 | q- | 0.511 | 0.003 | 0.030 | 0.512 | +0.00 |
| `split_silu_s4000_ref2k` | L4 | k+ | 0.488 | 0.000 | 0.000 | 0.330 | +0.00 |
| `split_silu_s4000_ref2k` | L4 | k- | 0.511 | 0.000 | 0.000 | 0.654 | +0.00 |
| `split_silu_s4000_ref2k` | L9 | q+ | 0.540 | 0.000 | 0.025 | 0.607 | +0.00 |
| `split_silu_s4000_ref2k` | L9 | q- | 0.525 | 0.001 | 0.028 | 0.579 | +0.00 |
| `split_silu_s4000_ref2k` | L9 | k+ | 0.487 | 0.000 | 0.000 | 0.342 | +0.00 |
| `split_silu_s4000_ref2k` | L9 | k- | 0.514 | 0.000 | 0.000 | 0.688 | +0.00 |
| `split_silu_s4000_ref2k` | L14 | q+ | 0.556 | 0.000 | 0.023 | 0.628 | +0.00 |
| `split_silu_s4000_ref2k` | L14 | q- | 0.611 | 0.000 | 0.025 | 0.748 | +0.00 |
| `split_silu_s4000_ref2k` | L14 | k+ | 0.490 | 0.000 | 0.000 | 0.386 | +0.00 |
| `split_silu_s4000_ref2k` | L14 | k- | 0.503 | 0.000 | 0.000 | 0.537 | +0.00 |
| `split_silu_rate0.3_s4000_ref2k` | L4 | q+ | 0.084 | 0.029 | 0.806 | 0.038 | +0.47 |
| `split_silu_rate0.3_s4000_ref2k` | L4 | q- | 0.085 | 0.028 | 0.801 | 0.044 | +0.68 |
| `split_silu_rate0.3_s4000_ref2k` | L4 | k+ | 0.226 | 0.011 | 0.063 | 0.018 | +0.74 |
| `split_silu_rate0.3_s4000_ref2k` | L4 | k- | 0.222 | 0.013 | 0.086 | 0.044 | +0.83 |
| `split_silu_rate0.3_s4000_ref2k` | L9 | q+ | 0.051 | 0.006 | 0.892 | 0.018 | -0.06 |
| `split_silu_rate0.3_s4000_ref2k` | L9 | q- | 0.045 | 0.005 | 0.895 | 0.012 | +0.48 |
| `split_silu_rate0.3_s4000_ref2k` | L9 | k+ | 0.227 | 0.004 | 0.069 | 0.009 | +0.69 |
| `split_silu_rate0.3_s4000_ref2k` | L9 | k- | 0.213 | 0.000 | 0.092 | 0.021 | +0.78 |
| `split_silu_rate0.3_s4000_ref2k` | L14 | q+ | 0.060 | 0.051 | 0.868 | 0.028 | +0.44 |
| `split_silu_rate0.3_s4000_ref2k` | L14 | q- | 0.062 | 0.055 | 0.869 | 0.035 | +0.79 |
| `split_silu_rate0.3_s4000_ref2k` | L14 | k+ | 0.196 | 0.047 | 0.122 | 0.003 | +0.83 |
| `split_silu_rate0.3_s4000_ref2k` | L14 | k- | 0.202 | 0.049 | 0.130 | 0.024 | +0.86 |
| `split_silu_rate1_s4000_ref2k` | L4 | q+ | 0.019 | 0.204 | 0.963 | 0.006 | +0.72 |
| `split_silu_rate1_s4000_ref2k` | L4 | q- | 0.022 | 0.238 | 0.960 | 0.011 | +0.97 |
| `split_silu_rate1_s4000_ref2k` | L4 | k+ | 0.094 | 0.155 | 0.560 | 0.002 | +1.09 |
| `split_silu_rate1_s4000_ref2k` | L4 | k- | 0.085 | 0.162 | 0.613 | 0.008 | +1.12 |
| `split_silu_rate1_s4000_ref2k` | L9 | q+ | 0.005 | 0.170 | 0.996 | 0.004 | +0.18 |
| `split_silu_rate1_s4000_ref2k` | L9 | q- | 0.006 | 0.215 | 0.995 | 0.005 | +0.52 |
| `split_silu_rate1_s4000_ref2k` | L9 | k+ | 0.102 | 0.121 | 0.496 | 0.003 | +1.02 |
| `split_silu_rate1_s4000_ref2k` | L9 | k- | 0.084 | 0.125 | 0.588 | 0.006 | +1.08 |
| `split_silu_rate1_s4000_ref2k` | L14 | q+ | 0.016 | 0.256 | 0.968 | 0.009 | +0.60 |
| `split_silu_rate1_s4000_ref2k` | L14 | q- | 0.015 | 0.249 | 0.971 | 0.008 | +1.08 |
| `split_silu_rate1_s4000_ref2k` | L14 | k+ | 0.089 | 0.195 | 0.554 | 0.001 | +1.16 |
| `split_silu_rate1_s4000_ref2k` | L14 | k- | 0.084 | 0.202 | 0.597 | 0.007 | +1.20 |
| `split_silu_rate3_s4000_ref2k` | L4 | q+ | 0.003 | 0.880 | 0.997 | 0.003 | +2.34 |
| `split_silu_rate3_s4000_ref2k` | L4 | q- | 0.001 | 0.901 | 0.999 | 0.001 | +2.39 |
| `split_silu_rate3_s4000_ref2k` | L4 | k+ | 0.003 | 0.895 | 0.991 | 0.002 | +4.16 |
| `split_silu_rate3_s4000_ref2k` | L4 | k- | 0.002 | 0.895 | 0.994 | 0.000 | +3.84 |
| `split_silu_rate3_s4000_ref2k` | L9 | q+ | 0.002 | 0.863 | 0.999 | 0.001 | +1.98 |
| `split_silu_rate3_s4000_ref2k` | L9 | q- | 0.002 | 0.849 | 0.998 | 0.002 | +1.48 |
| `split_silu_rate3_s4000_ref2k` | L9 | k+ | 0.000 | 0.833 | 1.000 | 0.000 | +3.97 |
| `split_silu_rate3_s4000_ref2k` | L9 | k- | 0.000 | 0.842 | 1.000 | 0.000 | +3.77 |
| `split_silu_rate3_s4000_ref2k` | L14 | q+ | 0.000 | 0.985 | 1.000 | 0.000 | +3.05 |
| `split_silu_rate3_s4000_ref2k` | L14 | q- | 0.003 | 0.981 | 0.997 | 0.003 | +3.08 |
| `split_silu_rate3_s4000_ref2k` | L14 | k+ | 0.000 | 1.000 | 1.000 | 0.000 | +4.34 |
| `split_silu_rate3_s4000_ref2k` | L14 | k- | 0.002 | 0.998 | 0.998 | 0.002 | +4.00 |

## Live pairs

Channels by how many of a side's two poles fire on these documents (rate above 0.001), and the mirror cosine and pre-activation correlation of the pairs where both live (a dead pole's row gets no gradient through the KL and drifts, so the aggregate untying above mixes in dead rows).

| run | layer | side | channels with 2 / 1 / 0 live poles | mirror cos, both live | corr, both live | mirror cos, one live |
|---|---|---|---|---:|---:|---:|
| `split_silu_s4000_ref2k` | L4 | q | 1.00 / 0.00 / 0.00 | 0.99 | -1.00 | 0.33 |
| `split_silu_s4000_ref2k` | L4 | k | 1.00 / 0.00 / 0.00 | 0.99 | -0.99 | — |
| `split_silu_s4000_ref2k` | L9 | q | 1.00 / 0.00 / 0.00 | 0.99 | -0.99 | 0.59 |
| `split_silu_s4000_ref2k` | L9 | k | 1.00 / 0.00 / 0.00 | 0.99 | -0.99 | — |
| `split_silu_s4000_ref2k` | L14 | q | 1.00 / 0.00 / 0.00 | 0.98 | -0.99 | 0.68 |
| `split_silu_s4000_ref2k` | L14 | k | 1.00 / 0.00 / 0.00 | 0.99 | -0.99 | — |
| `split_silu_rate0.3_s4000_ref2k` | L4 | q | 0.73 / 0.20 / 0.08 | 0.98 | -0.98 | 0.95 |
| `split_silu_rate0.3_s4000_ref2k` | L4 | k | 0.98 / 0.01 / 0.01 | 0.96 | -0.92 | -0.35 |
| `split_silu_rate0.3_s4000_ref2k` | L9 | q | 0.93 / 0.07 / 0.00 | 0.94 | -0.97 | 0.88 |
| `split_silu_rate0.3_s4000_ref2k` | L9 | k | 1.00 / 0.00 / 0.00 | 0.96 | -0.92 | -0.26 |
| `split_silu_rate0.3_s4000_ref2k` | L14 | q | 0.84 / 0.09 / 0.07 | 0.97 | -0.97 | 0.95 |
| `split_silu_rate0.3_s4000_ref2k` | L14 | k | 0.94 / 0.00 / 0.05 | 0.96 | -0.92 | -0.18 |
| `split_silu_rate1_s4000_ref2k` | L4 | q | 0.14 / 0.32 / 0.54 | 0.95 | -0.97 | 0.93 |
| `split_silu_rate1_s4000_ref2k` | L4 | k | 0.81 / 0.03 / 0.16 | 0.86 | -0.80 | -0.07 |
| `split_silu_rate1_s4000_ref2k` | L9 | q | 0.12 / 0.40 / 0.49 | 0.90 | -0.95 | 0.90 |
| `split_silu_rate1_s4000_ref2k` | L9 | k | 0.82 / 0.05 / 0.13 | 0.91 | -0.87 | 0.43 |
| `split_silu_rate1_s4000_ref2k` | L14 | q | 0.20 / 0.31 / 0.49 | 0.95 | -0.96 | 0.94 |
| `split_silu_rate1_s4000_ref2k` | L14 | k | 0.78 / 0.03 / 0.20 | 0.91 | -0.85 | 0.13 |
| `split_silu_rate3_s4000_ref2k` | L4 | q | 0.00 / 0.01 / 0.99 | — | — | 0.90 |
| `split_silu_rate3_s4000_ref2k` | L4 | k | 0.06 / 0.04 / 0.90 | 0.54 | -0.36 | 0.39 |
| `split_silu_rate3_s4000_ref2k` | L9 | q | 0.00 / 0.01 / 0.99 | 0.94 | -0.91 | 0.80 |
| `split_silu_rate3_s4000_ref2k` | L9 | k | 0.04 / 0.07 / 0.89 | 0.47 | -0.37 | 0.43 |
| `split_silu_rate3_s4000_ref2k` | L14 | q | 0.00 / 0.01 / 0.99 | — | — | 0.35 |
| `split_silu_rate3_s4000_ref2k` | L14 | k | 0.00 / 0.00 / 1.00 | — | — | 0.80 |

## Negative lobes

For SiLU poles: each side's share of its |act| mass from pre-activations at or below the threshold (the lobe, where the pole counts as not firing), and the layer's attention KL on these documents with SiLU and with ReLU in its place (the lobes cut, nothing retrained).

| run | layer | lobe q+ | lobe q− | lobe k+ | lobe k− | layer KL (SiLU) | layer KL (lobes cut) |
|---|---|---:|---:|---:|---:|---:|---:|
| `split_silu_s4000_ref2k` | L4 | 0.205 | 0.216 | 0.244 | 0.237 | 0.0050 | 0.0093 |
| `split_silu_s4000_ref2k` | L9 | 0.258 | 0.254 | 0.244 | 0.236 | 0.0039 | 0.0110 |
| `split_silu_s4000_ref2k` | L14 | 0.187 | 0.153 | 0.243 | 0.241 | 0.0049 | 0.0115 |
| `split_silu_rate0.3_s4000_ref2k` | L4 | 0.648 | 0.611 | 0.573 | 0.615 | 0.0153 | 1.1726 |
| `split_silu_rate0.3_s4000_ref2k` | L9 | 0.829 | 0.853 | 0.589 | 0.637 | 0.0168 | 1.8346 |
| `split_silu_rate0.3_s4000_ref2k` | L14 | 0.741 | 0.734 | 0.638 | 0.615 | 0.0159 | 1.0304 |
| `split_silu_rate1_s4000_ref2k` | L4 | 0.837 | 0.796 | 0.824 | 0.833 | 0.0376 | 2.3050 |
| `split_silu_rate1_s4000_ref2k` | L9 | 0.986 | 0.974 | 0.793 | 0.848 | 0.0357 | 2.1215 |
| `split_silu_rate1_s4000_ref2k` | L14 | 0.895 | 0.892 | 0.823 | 0.819 | 0.0353 | 1.3679 |
| `split_silu_rate3_s4000_ref2k` | L4 | 0.937 | 0.973 | 0.971 | 0.997 | 0.0160 | 1.9969 |
| `split_silu_rate3_s4000_ref2k` | L9 | 0.994 | 0.991 | 1.000 | 1.000 | 0.0193 | 1.9170 |
| `split_silu_rate3_s4000_ref2k` | L14 | 0.991 | 0.931 | 1.000 | 0.946 | 0.0057 | 1.6752 |

## Cards: `split_silu_rate0.3_s4000_ref2k`

Each card shows the split's four pole sides, then `tga_rerun_s4000_ref2k`'s channel of the same index.

### L4 kv4 c13 (query head 8): 0.7% of the layer's work

pairing shares ++ 0.36 · +− 0.06 · −+ 0.49 · −− 0.08; mirror cos q 0.88, k 0.93; co-firing q 0.000, k 0.000; rates q 0.00/0.00, k 0.79/0.09

- **k+**
  - `+8.14` , they certainly won't mourn him. But they⟪ are⟫ mourning
  - `+7.73` . This option was undesirable to Guillermo; he⟪ was⟫ not
  - `+7.57`  all? Everyone does it, sure, but that⟪'s⟫ no
  - `+7.44` . But, it doesn’t have to be this⟪ way⟫!
  - `+7.34`  a diverse system (like aquaculture), it⟪ is⟫ more
- **k-**
  - `+2.87`  transits point to sadness? Look for a prolonged⟪ Saturn⟫ transit
  - `+2.56` ulating hormone) followed by LH (Lutein⟪izing⟫ hormone
  - `+2.54`  A formal work-up using imaging studies such as s⟪ialog⟫ram
  - `+2.01`  game (one of my personal favs), tr⟪ampoline⟫ time
  - `+1.94`  genus Lilium, which is part of the L⟪ili⟫ace
- **q+**
  - `+2.71`  film its authenticity, also its imperfections, which⟪ are⟫ easy
  - `+1.41`  going higher tomorrow), how much historical daily data would⟪ be⟫ optimal
  - `+1.36`  bad publicity. At some point in time, it⟪ was⟫ stated
  - `+1.22`  departure from the NBA. The truth is, it⟪ was⟫ a
  - `+1.16`  case that he's not such a big deal and⟪ that⟫ they
- **q-**
  - `+2.99` . I put a fat washer on top of each⟪ bolt⟫,
  - `+2.70`  as strong so for instance I had my dd on⟪ cl⟫omid
  - `+2.24`  size to specify your model and data used to run⟪ back⟫ tests
  - `+2.17`  genomic similarity than is reliably provided by single-enzyme⟪ PF⟫GE
  - `+1.80`  transit. Carry out the astrological indicators from the⟪ trans⟫its
- *canonical k+*
  - `+7.08` , they certainly won't mourn him. But they⟪ are⟫ mourning
  - `+6.51`  shifted. At the end of the day, I⟪ am⟫ here
  - `+6.49`  two concepts. In this analogy, activity is what⟪ is⟫ keeps
  - `+6.37`  coach in reference to him is a compliment. He⟪ is⟫ lacking
  - `+6.03`  it's how TV works. It's what we⟪'re⟫ used
- *canonical q+*
  - `+9.83`  Donald Sterling's departure from the NBA. The truth⟪ is⟫,
  - `+9.12`  transits to your Moon and Venus. Exactly what⟪ is⟫ the
  - `+8.68`  individual success which leads to collective success. Their mission⟪ is⟫ to
  - `+8.62`  coach in reference to him is a compliment. He⟪ is⟫ lacking
  - `+8.46`  mechanisms that govern proteostasis.⏎⏎We⟪ are⟫ conducting

### L4 kv4 c96 (query head 8): 0.5% of the layer's work

pairing shares ++ 0.43 · +− 0.20 · −+ 0.21 · −− 0.15; mirror cos q 0.77, k 0.92; co-firing q 0.000, k 0.001; rates q 0.01/0.00, k 0.25/0.47

- **k+**
  - `+6.17`  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem
  - `+5.90`  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary
  - `+5.61`  slide off like water off a duck's back.)⏎⏎⟪This⟫ is
  - `+5.56`  Diseases, 13(3), 520.⏎⏎⟪To⟫ the
  - `+5.36`  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new
- **k-**
  - `+4.85` Reasons to Reconsider Building a Solar-P⟪owered⟫ Tiny
  - `+4.62`  individual to individual.⏎⏎The blockage of saliv⟪ary⟫ flow
  - `+4.56` , on average, 37% of global heat⟪-related⟫ deaths
  - `+4.20`  develop underground stems called stolons. All l⟪ilies⟫ are
  - `+4.13`  everyone had their own zoning and ordinances. In St⟪.⟫ Louis
- **q+**
  - `+4.46`  This Article⏎⏎⏎Highlight and copy the desired format.⏎⏎⟪E⟫ID
  - `+2.38` ass way of saying Kid Taylor got some love from⟪ T⟫SN
  - `+2.05`  the flowers to identify lilies and orchids.⏎⏎⏎⟪   ⟫ L
  - `+1.94` . Returns contaminated water to local water bodies. ⟪3⟫.
  - `+1.86` quero air base will support P3 surveillance and⟪ E⟫3
- **q-**
  - `-0.37` s to Reconsider Building a Solar-Powered⟪ Tiny⟫ House
  - `-1.05` izomes. These are classified as terrestrial. L⟪ilies⟫ grow
  - `-1.50` 30,000 to cover the development of the mobile⟪ application⟫.⏎⏎
  - `-1.73`     Just like Clomid; Soya Isofl⟪av⟫ones
  - `-1.77`  a land of mush. This mush clogged the⟪ drill⟫ bit
- *canonical k+*
  - `+6.31`  a wood screw could go into and stay put.⏎⏎⟪So⟫ instead
  - `+6.23`  efficiency by consolidating costs as well as manufacturing.⟪ This⟫ option
  - `+6.09`  the middle of people wanting to start a war.⟪ Then⟫ it
  - `+6.06`  and less likely to observe safety precautions. Furthermore,⟪ as⟫ tourists
  - `+5.98`  we tend to learn from our mistakes, and hence⟪,⟫ we
- *canonical q+*
  - `+5.82`  well-established system to study proteins and protein complexes,⟪ ⟫and
  - `+5.82`  efficiency by consolidating costs as well as manufacturing.⟪ This⟫ option
  - `+5.70`  the middle of people wanting to start a war.⟪ Then⟫ it
  - `+5.46`  off guard—and sometimes careless—while on vacation.⟪ Finally⟫,
  - `+5.44`  a scoundrel. Well her opinion, but⟪ such⟫ int

### L4 kv4 c73 (query head 8): 0.4% of the layer's work

pairing shares ++ 0.33 · +− 0.11 · −+ 0.44 · −− 0.13; mirror cos q 0.90, k 0.93; co-firing q 0.000, k 0.000; rates q 0.01/0.00, k 0.29/0.13

- **k+**
  - `+6.93`  rant that was surreptitiously recorded on tape⟪.⏎⏎⟫The
  - `+6.82`  -- score two for young men with unisex names⟪.)⏎⏎⟫This
  - `+6.73` s, if they could have very long legs underneath⟪.⏎⏎⟫I
  - `+6.57`  the first of many dominoes begins to fall⟪.⏎⏎⟫F
  - `+6.29`  patients in their 40s or 50s⟪.⏎⟫Increased
- **k-**
  - `+3.09`  a Youtube Partner in 2009. As an⟪ active⟫ user
  - `+3.05`  locally.⏎⏎share¦improve this answer⏎I⟪ up⟫v
  - `+2.86`  was an effort to determine the impact of human-ca⟪used⟫ climate
  - `+2.82`  universe. Its more pressure than Montreal because of an⟪ ing⟫lor
  - `+2.37` ed from Nutrition and Mental Illness⏎⏎by the⟪ late⟫ Carl
- **q+**
  - `+6.80`  thinking about taking over the counter items to boost fertility⟪.⏎⏎⟫   
  - `+4.19`  shape, and has tons of space inside the desktop⟪.⏎⏎⟫IKE
  - `+3.57`  performance art about the need for a more educated America⟪.⏎⏎⟫We
  - `+3.20` : Reactions, Regulations and Compartmentalization⟪⏎⏎⟫Ac
  - `+3.00`  conversation. This helps you to communicate on mutual ground⟪.⏎⏎⟫Pre
- **q-**
  - `+1.18`  end of the choruses).  Definitely their worst⟪ A⟫-side
  - `+0.35`  refused to rent apartments to black people, or the⟪ time⟫ be
  - `+0.35`  desk and office furniture section, I found this adjustable⟪ A⟫-
  - `+0.32`  L O P M E N T + D E⟪ S⟫ I
  - `+0.25`  to be a gas to watch Hall tear up the⟪ O⟫HL
- *canonical k+*
  - `+4.15`  is no aberration.⏎The Biblical story of creation⟪ itself⟫ assigns
  - `+4.11`  start a war. Then it just gets horrible from⟪ there⟫
  - `+4.06`  would die from it. The general consensus should then⟪ be⟫;
  - `+3.94`  the working channels.⏎⏎Small stones are removed directly,⟪ whereas⟫ large
  - `+3.85`  hard top veneer, it goes into a land⟪ of⟫ mush
- *canonical q+*
  - `+9.88` The menu has defnitely gotten more sophisticated for⟪ kids⟫,
  - `+9.84`  after becoming major for sure.⏎⏎3. Hobo⟪ Brazil⟫⏎⏎
  - `+9.69`  but that's no logic at all. "Canadian⟪ soil⟫"
  - `+9.67`  multiple eggs but they won't be so mature where⟪ as⟫ later
  - `+9.66`  their video content.⏎⏎"People don't search Youtube for⟪ veteran⟫ info

### L9 kv2 c65 (query head 4): 1.6% of the layer's work

pairing shares ++ 0.93 · +− 0.04 · −+ 0.03 · −− 0.00; mirror cos q 0.91, k 0.89; co-firing q 0.000, k 0.000; rates q 1.00/0.00, k 0.42/0.04

- **k+**
  - `+4.49`  the Uranus transit.⏎⏎Some common manifestations of ⟪ด⟫ู
  - `+4.19` 3201/eid1303.041085.⏎⟪APA⟫ Johnson
  - `+4.12` ⏎⏎12,202pages on⏎this wiki⏎⟪Add⟫ New
  - `+3.89`  from the barbaric deviation of his philosophy.⏎⏎⏎an⟪ilk⟫ur
  - `+3.69`  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,
- **k-**
  - `+1.61`  also grow from underground tubers and rhizomes⟪.⟫ These
  - `+1.52`  life is not expressing your potential or in case you⟪ are⟫ ignoring
  - `+1.51`  completely. There were just a lot of things that⟪ didn⟫'t
  - `+1.42`  traffic from the outside, but setup a VPN and⟪ do⟫ it
  - `+1.28`  hard to find. Youtube is a search engine,⟪ and⟫ video
- **q+**
  - `+11.10`  this article as:"Communication and Individual Perception," in⟪ The⟫ Business
  - `+11.05` , 13(3), 520.⏎⏎To⟪ the⟫ Editor
  - `+11.04`  Minutes ago!⏎⏎The Fiery Cross Reviews⏎⏎ ⟪ •⟫ Tat
  - `+10.95` (s) (2022). An amphipath⟪ic⟫ hel
  - `+10.87`  those lacking protein in their diets or who have a⟪ high⟫ corn
- **q-**
  - `+1.03`  Store Concepts Paper FIN 571 Guillermo Furniture Store⟪ Concepts⟫ Paper
  - `-0.02` . I've reposted it below.⏎⏎  •⟪ So⟫ya
  - `-0.03`  on the whole it's exhausting and a little disappointing⟪.⏎⏎⟫ 
  - `-0.03` cherichia coli Cluster Evaluation. Emerging Infectious⟪ Diseases⟫.
  - `-0.03`  Bergen⏎  • Postal Address⏎    Postb⟪oks⟫ 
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

### L9 kv6 c58 (query head 13): 1.5% of the layer's work

pairing shares ++ 0.00 · +− 0.01 · −+ 0.03 · −− 0.96; mirror cos q 0.08, k 0.90; co-firing q 0.000, k 0.000; rates q 0.00/1.00, k 0.17/0.54

- **k+**
  - `+3.89`  to free speech in a social club. And there⟪ is⟫ no
  - `+2.44`  is an annoying bit of faux-gravitas that⟪ has⟫ the
  - `+2.36` 9. Stardust Light (Less Vocal)⏎ ⟪ ⟫10
  - `+2.34`  is their labellum, or lip, which⟪ is⟫ a
  - `+2.34`  short (ish) blog post. Also it would⟪ be⟫ very
- **k-**
  - `+4.23`  both concepts, but a place like Chuck E.⟪ Cheese⟫'s
  - `+4.14` ? Probably you were under the influence of a Uran⟪us⟫ transit
  - `+4.07`  song that IS tied to the series and is about⟪ Rock⟫ Lee
  - `+4.01`  facing similar problems Guillermo decided to look at his⟪ competition⟫ and
  - `+3.85`  inspiration⏎⏎One feature that I really wanted in a⟪ standing⟫ desk
- **q+**
  - `+0.97`  a whorl of three sepals and a⟪ wh⟫or
  - `+0.09`  think she spent just as much time getting drinks as⟪ she⟫ did
  - `+0.05` 3,000) or slipping (1 in ⟪6⟫,
  - `-0.00`  to save his furniture business.⏎⏎Guillermo needed⟪ to⟫ establish
  - `-0.00`  with a difference of 35” to make up⟪ for⟫ in
- **q-**
  - `+12.26`  for the mentally challenged. Remi (Vincent⟪-G⟫u
  - `+12.13` ' players' showers and told them to admire the⟪ "⟫beautiful
  - `+12.13`  that clasp onto trees. These types are classified⟪ as⟫ ep
  - `+12.11` 1 is required for nuclear pore complex biogenesis in⟪ S⟫.
  - `+12.07`  on public health. 4. Raises fish on⟪ pel⟫leted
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

### L9 kv5 c22 (query head 10): 0.6% of the layer's work

pairing shares ++ 0.89 · +− 0.08 · −+ 0.02 · −− 0.00; mirror cos q 0.51, k 0.88; co-firing q 0.002, k 0.013; rates q 1.00/0.00, k 0.35/0.32

- **k+**
  - `+4.40` ? What are the implications of making this decision?⏎⏎⟪The⟫ Real
  - `+4.19`  fruitless investigative efforts (1). However, whether⟪ the⟫ sub
  - `+4.17`  Leaf Logo encrusted across his sternum.⟪ The⟫ microscopic
  - `+4.17`  of his philosophy.⏎⏎⏎anilkurup said...⏎⏎⟪The⟫ allegation
  - `+4.10`  research community and for biomedical applications.⏎⏎In⟪ the⟫ News
- **k-**
  - `+4.20`  everyone had their own zoning and ordinances. In St⟪.⟫ Louis
  - `+3.64`  are classified as terrestrial. Lilies grow from f⟪les⟫hy
  - `+3.20`  I got six, 3” long, ⟪1⟫/
  - `+2.97`  Escherichia coli Cluster Evaluation. Emerging Infect⟪ious⟫ Diseases
  - `+2.84`  of dying from accidental drowning (1 in 1⟪,⟫000
- **q+**
  - `+10.47`  comatoast and rosehill. Not to mention⟪ players⟫ here
  - `+10.47`  title role was a risk that paid off, giving⟪ the⟫ film
  - `+10.42`  about menu, or experience. There's a difference⟪ between⟫ being
  - `+10.36`  try to swim to the top? For shame.⏎⏎⟪For⟫ lack
  - `+10.32`  manufacturing process was not only efficient but was also effective⟪ in⟫ reducing
- **q-**
  - `+0.71`  able to build 30 in Atlanta and only two⟪ in⟫ St
  - `+0.56` als. Lily flowers typically have six stamens⟪ within⟫ each
  - `+0.44`  the drill bit quickly, so I had to back⟪ out⟫ a
  - `+0.19`  was Faking Normal by Courtney C. Stevens.⟪ I⟫ loved
  - `+0.11`  wet), I think she spent just as much time⟪ getting⟫ drinks
- *canonical k+*
  - `+5.99`  a different city who you have to get approvals from⟪.⏎⏎⟫Q
  - `+5.79`  identify with?⏎The shy, book nerd character haha⟪.⟫ The
  - `+5.77`  be so mature where as later would be more mature⟪.⟫ I
  - `+5.41` ermo’s position as a leader in the furniture market⟪.⟫ The
  - `+5.39`  hedonistic culture, and myriad potential victims.⏎⟪ ⟫ •
- *canonical q+*
  - `+6.21`  species that grow in a range of habitats. The⟪ l⟫ily
  - `+6.10`  simply to make a better cocktail.⏎⏎Cocktails⟪ like⟫ the
  - `+6.04` ermo’s second option came from one of the very⟪ companies⟫,
  - `+6.02`  until you get the best interval prediction that is closest⟪ to⟫ yesterday
  - `+6.02` Before I started building, I too wanted to build⟪ a⟫ solar

### L14 kv4 c108 (query head 9): 0.3% of the layer's work

pairing shares ++ 0.08 · +− 0.50 · −+ 0.05 · −− 0.36; mirror cos q 0.95, k -0.03; co-firing q 0.000, k 0.035; rates q 0.00/0.03, k 0.03/1.00

- **k+**
  - `+2.22` Escherichia coli Cluster Evaluation⏎⏎Cite⟪ This⟫ Article
  - `+1.93` 8, 2014⏎⏎Sisterhood of⟪ the⟫ World
  - `+1.79` , updated September 29, 2019,⟪ last⟫ accessed
  - `+1.72`  by University at Albany, SUNY⏎Site Menu⟪ �⟫�
  - `+1.67` ALL 2014⏎⏎⏎Issue link:⏎⏎Contents of⟪ this⟫ Issue
- **k-**
  - `+9.62`  at the joys of a Christmas to come?⏎⏎⏎Of⟪ course⟫ it
  - `+9.55`  two for young men with unisex names.)⏎⏎This⟪ means⟫ some
  - `+9.49`  mousse and meringues were also victims.⟪ But⟫,
  - `+9.47` , but were just enough to keep me reading.⟪ And⟫ I
  - `+9.24` 't as simple as you might think.⏎⏎Because I⟪ know⟫ so
- **q+**
  - `+0.83` ? Would soy balance me out?⏎no reactions⏎⏎⟪comments⟫ (
  - `+0.77` After the six holes were drilled, I set up⟪ the⟫ desk
  - `+0.71`  with your sysadmins about a VPN connection.⏎⏎share⟪¦⟫im
  - `+0.32` 979 Pages⏎Status : Available For Download⏎Last⟪ checked⟫ :
  - `+0.01` ⏎⏎Almost Unknown⏎Dopamine excess⏎Ser⟪ine⟫ excess
- **q-**
  - `+4.88`  towns disconnected from the bustle and fast-paced lifestyle⟪ of⟫ the
  - `+4.86`  out that this solar tiny house article is probably one⟪ of⟫ the
  - `+3.24` , with higher education experiencing it’s own groundhog⟪ day⟫ –
  - `+2.90`  the Dallas area cofounded a company that would exempl⟪ify⟫ what
  - `+2.79`  -- his racism was an open secret for years,⟪ like⟫ the
- *canonical k+*
  - `+8.82` ? Would soy balance me out?⏎no reactions⏎⏎⟪comments⟫ (
  - `+8.58` ugaku — solarblade @ 6:12⟪ am⟫⏎⏎⏎
  - `+8.47` WIRE) -- 12/26/201⟪2⟫ --
  - `+8.35`  2019-04-16 23:⟪17⟫⏎⏎⏎
  - `+8.07`  site⏎⏎Please enter a legal issue and/or a⟪ location⟫⏎⏎
- *canonical q+*
  - `+15.55`  Youtube Layout⏎⏎⏎Austin, TX -- (SBW⟪IRE⟫)
  - `+15.33` ? Would soy balance me out?⏎no reactions⏎⏎⟪comments⟫ (
  - `+15.31` ugaku — solarblade @ 6:12⟪ am⟫⏎⏎⏎
  - `+15.12`  Tatiana⏎    2019-04-⟪16⟫ 
  - `+14.92`  it was a production server.)⏎⏎share¦improve⟪ this⟫ answer

### L14 kv1 c23 (query head 3): 0.3% of the layer's work

pairing shares ++ 0.40 · +− 0.53 · −+ 0.01 · −− 0.06; mirror cos q 0.74, k 0.83; co-firing q 0.000, k 0.024; rates q 1.00/0.00, k 0.09/0.86

- **k+**
  - `+4.47`  very long legs underneath.⏎⏎I chose a TV unit⟪ -⟫ the
  - `+4.18`  personal favs), trampoline time, obstacle course⟪ -⟫ the
  - `+3.95`  defenceman Taylor Doherty is also going⟪ --⟫ score
  - `+3.94`  The truth is, it was a long time coming⟪ --⟫ his
  - `+3.84`  No one would argue anyplace in Texas is popular⟪--⟫1
- **k-**
  - `+7.19`  on your USA location's firewall & forward port ⟪338⟫9
  - `+7.17`  Metabolism: Reactions, Regulations and⟪ Comp⟫artment
  - `+6.94`  sensitivity⏎Histapenia – copper excess⏎Hist⟪adel⟫ia
  - `+6.91`  all retire the Making Boys Into Men trope that it⟪ rolls⟫ out
  - `+6.91`  6,500). Nowhere does the National⟪ Safety⟫ Council
- **q+**
  - `+8.37`  were flowing.⏎⏎Here's part of that discussion:⏎⏎⟪Q⟫:
  - `+7.97`  as your friends'/family's/clients' legal⟪ expert⟫,
  - `+7.96`  through tabletop games, more sophisticated menus, toys,⟪ etc⟫.
  - `+7.85`  Tiny House⏎⏎Photo courtesy of Chris Tack⏎⏎⟪1⟫)
  - `+7.82`  I know. Everyone is living together at Fraser's⟪ Ridge⟫.
- **q-**
  - `+0.37` 3⏎⏎Gandhi, the patron saint of⟪ misogyn⟫ists
  - `+0.18`  is one of the largest, comprised of more than⟪ ⟫30
  - `-0.00` 7. Otona wa Wakatte Kuren⟪ai⟫ (
  - `-0.00`  and a little disappointing.⏎⏎  • Melissa ♥ Dog⟪ Lover⟫ ♥
  - `-0.00`  relevant to how they choose a restaurant for family dining⟪ occasions⟫.
- *canonical k+*
  - `+5.73` 20:21⏎⏎    And the story continues.⟪ ♥⟫Listening
  - `+5.54`  simply wouldn't endure what you have to go through⟪ [⟫in
  - `+5.30`  much data you need, at what frequency.⏎⏎share⟪¦⟫im
  - `+5.30`  him know that he had appeared on Ty Dolla⟪ $⟫ign
  - `+5.15`  with your sysadmins about a VPN connection.⏎⏎share⟪¦⟫im
- *canonical q+*
  - `+10.19`  and a little disappointing.⏎⏎  • Melissa ♥ Dog⟪ Lover⟫ ♥
  - `+9.99` )⏎  5. Shin•Seishun⟪ Son⟫om
  - `+9.63`  an orchid flower has a solid column in the⟪ center⟫ of
  - `+9.49`  and flexibility in the knowledge that tomorrow may be entirely⟪ different⟫.
  - `+9.42`  fraction of what we could face if emissions continue to⟪ grow⟫ unchecked

### L14 kv2 c58 (query head 4): 0.3% of the layer's work

pairing shares ++ 0.09 · +− 0.47 · −+ 0.08 · −− 0.37; mirror cos q 0.94, k 0.70; co-firing q 0.000, k 0.004; rates q 0.02/0.01, k 0.05/0.90

- **k+**
  - `+3.29`  Shiritsu Ebisu Chuugaku — solarblade⟪ @⟫ 
  - `+2.88`  with your sysadmins about a VPN connection.⏎⏎share⟪¦⟫im
  - `+2.86`  much data you need, at what frequency.⏎⏎share⟪¦⟫im
  - `+2.82`  2007;13(3):520.⏎⟪AMA⟫ Johnson
  - `+2.56` 979 Pages⏎Status : Available For Download⏎Last⟪ checked⟫ :
- **k-**
  - `+6.66`  stuff back in the day, you could hardly do⟪ it⟫ now
  - `+6.38`  you look to develop a high frequency trading model?⟪ If⟫ yes
  - `+6.25`  and Gabrielle are discovered in bed, the first⟪ of⟫ many
  - `+6.12`  also victims. But, it doesn’t have to⟪ be⟫ this
  - `+6.01`  over him too much and too soon, then try⟪ to⟫ build
- **q+**
  - `+8.73`  : 21 Minutes ago!⏎⏎The Fiery Cross⟪ Reviews⟫⏎⏎
  - `+8.10`  Youtube Layout⏎⏎⏎Austin, TX -- (SBW⟪IRE⟫)
  - `+7.85`  Ebisu Chuugaku — solarblade @ ⟪6⟫:
  - `+7.44`  site⏎⏎Please enter a legal issue and/or a⟪ location⟫⏎⏎
  - `+6.13` . 2007;13(3):520⟪.⏎⟫AMA
- **q-**
  - `+1.73`  a smartass way of saying Kid Taylor got some⟪ love⟫ from
  - `+1.67`  as simple as you might think.⏎⏎Because I know⟪ so⟫ many
  - `+1.58`  is not worth it, simply to make a better⟪ cocktail⟫.⏎⏎
  - `+1.54`  TV looks like a real TV guide, with a⟪ timeline⟫ and
  - `+1.49` . He's obnoxious and trying to build a⟪ team⟫ that
- *canonical k+*
  - `+8.16`  need, at what frequency.⏎⏎share¦improve⟪ this⟫ answer
  - `+8.02`  if it was a production server.)⏎⏎share¦im⟪prove⟫ this
  - `+7.83` ⏎this wiki⏎Add New Page⏎⏎Ad blocker⟪ interference⟫ detected
  - `+7.66`  Tatiana⏎    2019-04-⟪16⟫ 
  - `+6.96`  me out?⏎no reactions⏎⏎comments (7)⏎⏎⟪ ⟫ •
- *canonical q+*
  - `+14.75` ⏎this wiki⏎Add New Page⏎⏎Ad blocker⟪ interference⟫ detected
  - `+13.83`  site⏎⏎Please enter a legal issue and/or a⟪ location⟫⏎⏎
  - `+13.61`  need, at what frequency.⏎⏎share¦improve⟪ this⟫ answer
  - `+13.59` ? Would soy balance me out?⏎no reactions⏎⏎⟪comments⟫ (
  - `+13.54` ⏎Number of Pages : 979 Pages⏎Status⟪ :⟫ Available


## Cards: `split_silu_rate3_s4000_ref2k`

Each card shows the split's four pole sides, then `tga_rerun_s4000_ref2k`'s channel of the same index.

### L4 kv3 c26 (query head 7): 0.6% of the layer's work

pairing shares ++ 0.09 · +− 0.05 · −+ 0.55 · −− 0.30; mirror cos q -0.72, k 0.81; co-firing q 0.000, k 0.000; rates q 0.00/0.00, k 1.00/0.00

- **k+**
  - `+11.22`  way that I think it should be shifted. At⟪ the⟫ end
  - `+11.22`  advent of Man and India is no aberration.⏎⟪The⟫ Biblical
  - `+11.22`  as the main source of our country’s food.⟪ The⟫ norm
  - `+11.21`  Leaf Logo encrusted across his sternum.⟪ The⟫ microscopic
  - `+11.21`  whites in particular, help make a great cocktail.⟪ The⟫ main
- **k-**
  - `-0.00` ” to make up for in leg height.⏎⏎In⟪ the⟫ desk
  - `-0.00`  as the main source of our country’s food.⟪ The⟫ norm
  - `-0.00` ? What are the implications of making this decision?⏎⏎⟪The⟫ Real
  - `-0.00`  research community and for biomedical applications.⏎⏎In⟪ the⟫ News
  - `-0.00`  risk from the calamitous effects of climate change.⟪ The⟫ new
- **q+**
  - `+1.40`  Probably you were under the influence of a Uranus⟪ transit⟫.
  - `+0.52`  diagnosed as schizophrenic. A comprehensive list of possible⟪ causes⟫ for
  - `+0.44` , Hess, Sunoco and Susser have fueled⟪ speculation⟫ about
  - `+0.10`  the Kansas weather just isn't dependable. So since⟪ she⟫'s
  - `-0.10`  ×⏎⏎I do know how to connect remotely to⟪ another⟫ Server
- **q-**
  - `-29.30`  your potential or in case you are ignoring the interior⟪ voice⟫ within
  - `-30.15`  giving the boots to Leaf brass. However his days⟪ were⟫ over
  - `-30.31`  you there on the wire, hands flat, arms⟪ out⟫,
  - `-30.60`  ago.⏎  • What dynamics are you trying to⟪ capture⟫?
  - `-31.38`  socially conscious, running a school for impoverished kids in⟪ India⟫.⏎⏎
- *canonical k+*
  - `+5.43`  to implode. Put those two into the smolder⟪ing⟫ ca
  - `+4.91` ’s text are sections added by the editor to define⟪ and⟫ explain
  - `+4.89`  houses, I feel it's important to take a⟪ look⟫ at
  - `+4.53`  L O P M E N T + D E⟪ S⟫ I
  - `+4.47` ell Brothers Studios⏎Martell Brothers Studios, LLC⟪ is⟫ an
- *canonical q+*
  - `+9.99`  a wider research community and for biomedical applications⟪.⏎⏎⟫In
  - `+9.69`  in front of the users."⏎⏎Martell Brothers Studios⟪'⟫ Ind
  - `+9.03`  they look up to". ⏎⏎Tru Def⟪ has⟫ been
  - `+8.98`  committed in the United States, although the information provided⟪ here⟫ will
  - `+8.69`  so that Colombia becomes the regional hub for operations.⟪ On⟫ 

### L4 kv2 c96 (query head 5): 0.4% of the layer's work

pairing shares ++ 0.19 · +− 0.33 · −+ 0.21 · −− 0.27; mirror cos q 0.86, k 0.82; co-firing q 0.000, k 0.000; rates q 0.00/0.00, k 0.12/0.16

- **k+**
  - `+8.97`  don't search Youtube for veteran info," said Carey⟪.⟫ "
  - `+8.83`  to back out a few times for each hole.⏎⏎⟪After⟫ the
  - `+8.35`  pretext of humanitarian operations. In October 2008⟪,⟫ heavily
  - `+8.20`  ask if it was time for the party yet.⟪ Eventually⟫ I
  - `+7.96` 's is more of a special occasion thing," he⟪ adds⟫.
- **k-**
  - `+8.74`  is not really to determine “whether such isolates⟪ are⟫ truly
  - `+8.39`  every type of species of seafood, facts about sustainable⟪ fisheries⟫ and
  - `+8.29` . For example, some of the most socially impactful⟪ disorders⟫ -
  - `+8.07`  want to incorporate the amount of data that covers different⟪ market⟫ cycles
  - `+7.89`  Problems⏎⏎There are several problems related to crimes against⟪ tourists⟫ that
- **q+**
  - `+1.12`  drinks, as well as desserts," Tristano⟪ says⟫.
  - `+0.97` .⏎⏎"People don't search Youtube for veteran info,"⟪ said⟫ Carey
  - `+0.26`  for the Caribbean, Central and South America. In⟪ May⟫ 
  - `-0.19` 's demand; it's about the red tape.⏎⏎⟪A⟫:
  - `-0.34` ogenic climate change-related heat impacts from natural trends.⟪ Results⟫ showed
- **q-**
  - `-0.23`  is not really to determine “whether such isolates⟪ are⟫ truly
  - `-0.36`  want to incorporate the amount of data that covers different⟪ market⟫ cycles
  - `-0.57` . For example, some of the most socially impactful⟪ disorders⟫ -
  - `-0.62`  Problems⏎⏎There are several problems related to crimes against⟪ tourists⟫ that
  - `-0.69`  there since the advent of Man and India is no⟪ aberr⟫ation
- *canonical k+*
  - `+6.24`  I tried to get the girls to take a nap⟪ so⟫ they
  - `+5.78`  to.  I actually found myself enjoying every minute⟪ of⟫ this
  - `+5.06`  so it didn't turn me off completely. There⟪ were⟫ just
  - `+4.92`  defective judgment, headaches, insomnia, fatigue, leth⟪arg⟫y
  - `+4.82`  for their #OutOfTheBlue Campaign and he naturally⟪ made⟫ a
- *canonical q+*
  - `+7.54` : not cranky and whiny). But they⟪ were⟫ so
  - `+6.38`  phase has significantly quieted, then attention can be⟪ turned⟫ towards
  - `+6.08`  include convulsions, irritability, difficulty in⟪ concentrating⟫,
  - `+5.72`  didn't turn me off completely. There were just⟪ a⟫ lot
  - `+5.71` ) mans the piano and directs the singers. Martin⟪ (⟫Alex

### L4 kv2 c118 (query head 4): 0.4% of the layer's work

pairing shares ++ 0.18 · +− 0.32 · −+ 0.20 · −− 0.30; mirror cos q 0.87, k 0.80; co-firing q 0.000, k 0.000; rates q 0.00/0.00, k 0.10/0.11

- **k+**
  - `+7.86`  forecasting and backcasting(reverse data) until there is⟪ a⟫ result
  - `+6.48`  deterioration occurs and the person may be believed to have⟪ a⟫ "
  - `+6.28`  the wrong place at the wrong time, targeted as⟪ an⟫ easy
  - `+5.90` oted. When Tucker scored last night he was giving⟪ the⟫ boots
  - `+5.85`  haha. The female who is so clueless that⟪ the⟫ guy
- **k-**
  - `+7.04` 979 Pages⏎Status : Available For Download⏎Last⟪ checked⟫ :
  - `+6.91`  5006 Bergen⏎  • Postal Address⏎⟪   ⟫ Post
  - `+6.52`  Peacock, Esq. on April 29⟪,⟫ 
  - `+6.42`  Professor, updated September 29, 2019⟪,⟫ last
  - `+6.02`  The INSEKT bureau +WORK from Buis⟪jes⟫ En
- **q+**
  - `+0.06` . I enjoyed the book, but I enjoyed the⟪ movie⟫ that
  - `-0.66`  US intention in Colombia is to expand its covert intelligence⟪ operations⟫ across
  - `-0.69`  context (e.g., localized vs. multist⟪ate⟫ clusters
  - `-0.79`  coincides...then use this day as starting reference⟪ point⟫ for
  - `-0.95` ipped with this data, the scientists ran simulated scenarios⟪ to⟫ tease
- **q-**
  - `+0.57`  +WORK from Buisjes En Beugels⟪ in⟫ Rotterdam
  - `-0.15` .⏎⏎Before I started building, I too wanted to⟪ build⟫ a
  - `-0.18`  farming can absolutely be sustainable and an incredible part of⟪ a⟫ diverse
  - `-0.46`  Cocktails⏎⏎Information on the use of egg whites⟪ in⟫ cocktail
  - `-0.61` /B⏎    5006 Bergen⏎  •⟪ Postal⟫ Address
- *canonical k+*
  - `+6.07`  now. But, when he saw someone he knew⟪ he⟫ should
  - `+5.25`  refused to rent apartments to black people, or the⟪ time⟫ be
  - `+5.19` ouin). When Martin and Gabrielle are discovered⟪ in⟫ bed
  - `+5.07` , in the wrong place at the wrong time,⟪ targeted⟫ as
  - `+4.63`  where the art of love-making was declared the revelation⟪ of⟫ the
- *canonical q+*
  - `+7.82`  one of several scenarios:⏎⏎  • The tourist is⟪ an⟫ accidental
  - `+7.75`  go through hell. I mean he did do something⟪ stupid⟫.
  - `+7.11`  farmed fish into nearby waterways, where they⟪ may⟫ behave
  - `+7.04`  that sexually assaulted females should commit suicide by some grotes⟪que⟫ means
  - `+6.45`  third party application, I think it would be less⟪ secure⟫ of

### L9 kv6 c15 (query head 13): 0.4% of the layer's work

pairing shares ++ 0.23 · +− 0.27 · −+ 0.23 · −− 0.28; mirror cos q -0.98, k 0.93; co-firing q 0.000, k 0.000; rates q 0.00/0.00, k 0.00/0.00

- **k+**
  - `-0.03`  pulls in hundreds of videos for vets, and put⟪ it⟫ right
  - `-0.03`  or from slender roots that sprout leaves from the⟪ tips⟫.
  - `-0.03` , Abusing and thinking about taking over the counter⟪ items⟫ to
  - `-0.04`  involve the countries most at risk from the calamitous⟪ effects⟫ of
  - `-0.04`  only other close ally in the region, under the⟪ pretext⟫ of
- **k-**
  - `-0.02` 3.041085.⏎APA Johnson, J.⟪ R⟫.
  - `-0.03` .” The FDA states that all eggs should be cooked⟪ for⟫ at
  - `-0.03`  response to this threat to their security.⏎⏎Military changes⟪⏎⏎⟫The
  - `-0.04` ish and swollen.⏎⏎Diagnosis of the condition is⟪ made⟫ by
  - `-0.04`  fnding success with the family segment are those⟪ that⟫ appeal
- **q+**
  - `-1.57`  false bulbs that grow leaves, or from slender roots⟪ that⟫ spr
  - `-2.30`  in eggs, is a tightly wound molecule and when⟪ it⟫ is
  - `-2.36` , a project to provide veterans with news and information⟪ using⟫ internet
  - `-2.43`  challenge and I will continue everyday".⏎⏎These two individuals⟪ have⟫ come
  - `-2.55`  furniture, keeping an open mind to what could be⟪ used⟫ as
- **q-**
  - `+1.21`  salivary flow gives rise to swelling and pain⟪ of⟫ the
  - `-0.17`  FDA states that all eggs should be cooked for at⟪ least⟫ 
  - `-0.42` , and just like her Mama thoroughly enjoys her birthday⟪.⟫ She
  - `-0.50`  the vast Orchidaceae family. Lilies⟪ are⟫ part
  - `-0.57`  this answer⏎⏎Both your outbound firewall/router and the⟪ firewall⟫/router
- *canonical k+*
  - `+5.68`  -- I could be wrong, but I wouldn't⟪ bet⟫ on
  - `+5.53` 9, last accessed July 7, 202⟪0⟫,⏎⏎
  - `+5.43` ing/⏎⏎Other suggestions?⏎⏎share¦improve this⟪ question⟫⏎
  - `+5.08` 19912018, as the scientists wrote in the⟪ study⟫.⏎⏎
  - `+4.96`  Center for permission to reprint.⏎Following Dr. P⟪fe⟫iffer
- *canonical q+*
  - `+11.42` that our results are relevant for a wider⟪ research⟫ community
  - `+10.64`  although the information provided here will no doubt benefit those⟪ readers⟫ dealing
  - `+10.56` --will occur in the coming months.⏎⏎CSP⟪ Daily⟫ News
  - `+10.29`  television network using Youtube as their primary platform. More⟪ information⟫ about
  - `+10.11` 3):520. doi:10.3201⟪/e⟫id

### L9 kv2 c120 (query head 4): 0.4% of the layer's work

pairing shares ++ 0.12 · +− 0.00 · −+ 0.84 · −− 0.03; mirror cos q 0.33, k 0.60; co-firing q 0.000, k 0.000; rates q 0.00/0.00, k 0.00/0.00

- **k+**
  - `-0.04`  if we dont do something about climate change or adapt⟪,⟫ said
  - `-0.04` ’s data state that raw eggs are a common risk⟪,⟫ however
  - `-0.05` 's never occurred to me to search Youtube for info⟪,⟫ because
  - `-0.05` 9 requests the the USA server's internal IP address⟪,⟫ which
  - `-0.05`  be brought women to the Clippers' players' showers⟪ and⟫ told
- **k-**
  - `-0.02`  These are classified as terrestrial. Lilies grow from⟪ f⟫les
  - `-0.02`  generate results in 5 days intervals(within ⟪3⟫ months
  - `-0.02` civilian’ contractors. The Palanquero⟪ air⟫ base
  - `-0.02` 6 3-7 but no later than ⟪4⟫-
  - `-0.02`  in Brl1 is required for nuclear pore complex⟪ bi⟫ogenesis
- **q+**
  - `-0.24` . Instead, an orchid flower has a solid⟪ column⟫ in
  - `-0.26` 2 prevent the escape of farmed fish into nearby⟪ water⟫ways
  - `-0.26`  fevers and chills may be present. P⟪us⟫ can
  - `-0.27` 5006 Bergen⏎  • Postal Address⏎   ⟪ Post⟫b
  - `-0.27` . raise important issues regarding molecular profiling as an epidemi⟪ologic⟫ tool
- **q-**
  - `-4.79`  put it right in front of the users."⏎⏎Mart⟪ell⟫ Brothers
  - `-4.84`  is played on ice.⏎  2. Can⟪ T⟫SN
  - `-4.84` ). Even <100% similarity may be compatible with⟪ point⟫-source
  - `-4.93` .⏎⏎Related Problems⏎⏎There are several problems related to⟪ crimes⟫ against
  - `-5.01` illermo Furniture Store Concepts Paper FIN 571 Guill⟪ermo⟫ Furniture
- *canonical k+*
  - `+5.63`  fisheries and farmed seafood, etc.⏎⏎haag⟪and⟫sons
  - `+5.48`  Section 7 speech). There is no right to⟪ free⟫ speech
  - `+5.05`  a Solar-Powered Tiny House⏎⏎Solar-P⟪owered⟫ Tiny
  - `+4.76` Less Vocal)⏎  8. Hobo Brazil⟪ (⟫Less
  - `+4.61`  much time getting drinks as she did playing!⏎⏎Happy⟪ ⟫4
- *canonical q+*
  - `+5.01`  a smokestack in Kansas City.⏎⏎The sun sets⟪ behind⟫ a
  - `+4.85`  office is in USA. I need to connect to⟪ a⟫ Server
  - `+4.37` Now, to totally torture the hockey/pop music analogy⟪,⟫ does
  - `+4.19`  enjoyed the movie that much more. ⏎2.⟪ What⟫ is
  - `+4.13`  no Cinderella” by a long shot.⏎⏎2⟪.⟫ O

### L9 kv1 c75 (query head 2): 0.4% of the layer's work

pairing shares ++ 0.25 · +− 0.28 · −+ 0.23 · −− 0.25; mirror cos q 0.91, k -0.90; co-firing q 0.000, k 0.000; rates q 0.00/0.00, k 0.00/0.00

- **k+**
  - `+1.30`  is hard to resist⏎⏎Gabrielle Marion-R⟪iv⟫ard
  - `+0.33`  decision about your build.⏎⏎9 Reasons to⟪ Re⟫consider
  - `+0.20`  a where there's demand; it's about the⟪ red⟫ tape
  - `+0.20`  academic and athletic achievements. Additionally, the res-⟪ t⟫aurants
  - `-0.01` , finger, stempniak and van r⟪yn⟫.
- **k-**
  - `-0.07` ators and laser fibers are used through the working channels⟪.⏎⏎⟫Small
  - `-0.07`  is rated at 1 in 5000 odds⟪.⟫ Even
  - `-0.07`  corridor. New York City and Boston are not growing⟪.⏎⏎⟫Q
  - `-0.08`  the league will transform them into quasi-governmental agencies⟪.⏎⏎⟫And
  - `-0.08`  giving playing time to those who should be booted⟪.⟫ When
- **q+**
  - `+3.21`  sacred offering at temples adorned with erotic sculptures.⏎R⟪it⟫ual
  - `-0.27` ! Rock Lee⏎⏎I’ve reviewed themes for N⟪AR⟫UTO
  - `-1.01`  inglorious past that haunts each man that⟪ l⟫aces
  - `-1.14` 23:17⏎⏎⏎  • Nichole (Dir⟪r⟫ty
  - `-1.48`  including in a recent (and a second not-so⟪-re⟫cent
- **q-**
  - `+0.27` ai (Less Vocal)⏎  8. Hob⟪o⟫ Brazil
  - `-0.28` ⏎⏎When it became time to drill, just how⟪ vac⟫uous
  - `-0.28`  we might be just treating the symptoms, leaving the⟪ gaping⟫ wound
  - `-1.48` 's almost as if Taylor Hall is to John T⟪ava⟫res
  - `-1.57`  Show author(s) (2022). An amph⟪ip⟫ath
- *canonical k+*
  - `+5.58` ilate the vitamin. Symptoms often begin with weakness,⟪ list⟫lessness
  - `+5.56`  educated America.⏎⏎We couldn't agree more, and⟪ rest⟫ assured
  - `+5.53`  What sets orchids apart from lilies is their⟪ lab⟫ell
  - `+5.29`  a where there's demand; it's about the⟪ red⟫ tape
  - `+5.20` , Tru performed his best set yet at the⟪ Raw⟫ Artist
- *canonical q+*
  - `+12.41` ! Rock Lee⏎⏎I’ve reviewed themes for N⟪AR⟫UTO
  - `+11.89`  including in a recent (and a second not-so⟪-re⟫cent
  - `+11.66`  their academic and athletic achievements. Additionally, the res⟪-⟫ t
  - `+11.56`  decision about your build.⏎⏎9 Reasons to⟪ Re⟫consider
  - `+10.82`  molecule and when it is shaken or beaten, it⟪ unr⟫av

### L14 kv0 c6 (query head 1): 1.4% of the layer's work

pairing shares ++ 0.29 · +− 0.46 · −+ 0.09 · −− 0.15; mirror cos q -0.47, k 0.85; co-firing q 0.000, k 0.000; rates q 0.00/0.00, k 0.00/1.00

- **k+**
  - `-0.01`  flexibility in the knowledge that tomorrow may be entirely different⟪.⟫ One
  - `-0.01`  of illness is small, can be a daunting task⟪.⟫ Management
  - `-0.01`  of building and living in a solar-powered tiny house⟪.⟫ What
  - `-0.01`  ways to go crazy and be diagnosed as schizophrenic⟪.⟫ A
  - `-0.01`  the writer didn't mention what were his moderated views⟪.⟫ I
- **k-**
  - `+11.07`  just treating the symptoms, leaving the gaping wound untouched⟪.⟫ A
  - `+11.07` water to reduce the impact they have on the environment⟪.⏎⏎⟫Before
  - `+11.07`  the writer didn't mention what were his moderated views⟪.⟫ I
  - `+11.07`  not worth it, simply to make a better cocktail⟪.⏎⏎⟫C
  - `+11.05`  and that they were forced into overhyping him⟪.⏎⏎⟫(S
- **q+**
  - `-28.45`  him know that he had appeared on Ty Dolla⟪ $⟫ign
  - `-28.90` ). When Martin and Gabrielle are discovered in bed⟪,⟫ the
  - `-29.71` )?⏎From a fan-girl point of view, Kas⟪ie⟫ West
  - `-29.80` Number of Pages : 979 Pages⏎Status :⟪ Available⟫ For
  - `-29.88` Less Vocal)⏎  9. Stardust Light⟪ (⟫Less
- **q-**
  - `+2.73`  Manta military base in Ecuador from 18 September⟪,⟫ the
  - `+2.37`  Problem of Crimes Against Tourists⏎⏎This guide addresses⟪ tourist⟫ crime
  - `+1.67`  the article. I definitely do think solar energy and⟪ tiny⟫ houses
  - `+1.57` ID Johnson JR. Escherichia coli Cluster⟪ Evaluation⟫.
  - `+1.14` ⏎⏎One’s perspective determines how they view the world⟪.⟫ The
- *canonical k+*
  - `+5.33`  there since the advent of Man and India is no⟪ aberr⟫ation
  - `+4.88`  characteristic of a lily flower. Instead, an⟪ orch⟫id
  - `+4.76` , Pepsi producers reached out to him to do an⟪ imp⟫rompt
  - `+4.66`  cocktails that use eggs are flips, sours and⟪ eg⟫gn
  - `+4.64`  to keep you, but on the whole it's⟪ exhausting⟫ and
- *canonical q+*
  - `+11.20`  no logic at all. "Canadian soil" is⟪ an⟫ annoying
  - `+10.39`  from Guillermo. With the increase in infrastructure came⟪ an⟫ influx
  - `+10.27`  Public Entities?⏎⏎You know, it's not exactly⟪ an⟫ insane
  - `+10.18`  of cocktails. In many classic cocktails, eggs were⟪ an⟫ important
  - `+10.17`  tailored to the listener or readers’ needs such that⟪ an⟫ association

### L14 kv3 c71 (query head 6): 1.4% of the layer's work

pairing shares ++ 0.35 · +− 0.42 · −+ 0.10 · −− 0.13; mirror cos q 0.45, k 0.80; co-firing q 0.000, k 0.000; rates q 0.00/0.00, k 0.00/1.00

- **k+**
  - `-0.01`  just treating the symptoms, leaving the gaping wound untouched⟪.⟫ A
  - `-0.01`  of building and living in a solar-powered tiny house⟪.⟫ What
  - `-0.01` bie space so that I could keep the desktop clear⟪.⟫ The
  - `-0.01`  the writer didn't mention what were his moderated views⟪.⟫ I
  - `-0.01`  how much data you should incorporate in your research effort⟪.⟫ You
- **k-**
  - `+11.12`  the context of a short (ish) blog post⟪.⟫ Also
  - `+11.12`  of the blue that surprised, shocked or stunned you⟪?⟫ Probably
  - `+11.11`  one of the worst i've ever put out there⟪.⟫ Rather
  - `+11.09`  and that they were forced into overhyping him⟪.⏎⏎⟫(S
  - `+11.08`  and we both had a vision to change the world⟪.⟫ Then
- **q+**
  - `-29.30`  mobile application.⏎⏎More information can be found at⏎⏎⟪About⟫ Mart
  - `-29.38` One of the film’s flaws is actually how good⟪-hearted⟫ everyone
  - `-30.02`  extended.⏎⏎IKEA funtimes⏎⏎I lugged⟪ the⟫ two
  - `-30.21`  worst A-side after becoming major for sure.⏎⏎3⟪.⟫ Hob
  - `-30.50`  able to build 30 in Atlanta and only two⟪ in⟫ St
- **q-**
  - `+2.93` March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation
  - `+2.68` ⏎⏎Crimes Against Tourists⏎⏎Guide No.⟪26⟫ (
  - `+2.19`  Groovies⏎⏎⏎⏎In my last blog post I argued⟪ that⟫ after
  - `+1.51`  Growth?⏎⏎⏎Angel Abcede, Senior Editor/Tob⟪acco⟫,
  - `+1.29` Issue link:⏎⏎Contents of this Issue⏎⏎⏎Page ⟪29⟫ of
- *canonical k+*
  - `+5.08`  is primeau, colton orr, ex⟪el⟫by
  - `+4.98`  cocktails that use eggs are flips, sours and⟪ eg⟫gn
  - `+4.74`  from the barbaric deviation of his philosophy.⏎⏎⏎an⟪ilk⟫ur
  - `+4.67`  for minor variables like this. –  chris⟪ay⟫cock
  - `+4.29`  to brunch at the Blue Moose? It's am⟪az⟫eb
- *canonical q+*
  - `+8.87`  A N T D E V E L O P⟪ M⟫ E
  - `+7.71`  at the wonderful venue Gas Monkey Live and put on⟪ an⟫ outstanding
  - `+7.35`  to create/change/update items on that Server.⏎⏎Thanks⟪ in⟫ advanced
  - `+6.98`  of cocktails. In many classic cocktails, eggs were⟪ an⟫ important
  - `+6.66` 2007). Escherichia coli Cluster Evaluation⟪.⟫ Emerging

### L14 kv0 c88 (query head 1): 0.4% of the layer's work

pairing shares ++ 0.24 · +− 0.26 · −+ 0.24 · −− 0.25; mirror cos q 0.98, k 0.32; co-firing q 0.000, k 0.000; rates q 0.00/0.00, k 0.00/0.00

- **k+**
  - `-0.00`  the league will transform them into quasi-governmental agencies⟪.⏎⏎⟫And
  - `-0.00` water to reduce the impact they have on the environment⟪.⏎⏎⟫Before
  - `-0.00`  sanctity he assigned to wedlock is well known⟪.⏎⟫It
  - `-0.01`  who try to swim to the top? For shame⟪.⏎⏎⟫For
  - `-0.01`  and applies themselves," Jednorowicz notes.⟪ "⟫I
- **k-**
  - `-0.00`  their desire for love to a movie made with them⟪.⏎⏎⟫C
  - `-0.01` water to reduce the impact they have on the environment⟪.⏎⏎⟫Before
  - `-0.01`  to any more risk than regular day-to-day living⟪.⏎⏎⟫Now
  - `-0.01`  who try to swim to the top? For shame⟪.⏎⏎⟫For
  - `-0.01`  a gymnastics party with all her friends from school⟪!⏎⏎⟫Get
- **q+**
  - `+5.84`  the same amount of time. I called Haag⟪ and⟫ Sons
  - `+2.74` ed Policing⏎⏎Powerd by University at Albany⟪,⟫ SUN
  - `+1.42` , seriously. Deadspin compiled a list of tweets⟪ about⟫ free
  - `+0.04`  able to build 30 in Atlanta and only two⟪ in⟫ St
  - `-0.10`  Vocal)⏎  10. Shin•Seish⟪un⟫ Son
- **q-**
  - `+9.52`  behind a smokestack in Kansas City.⏎⏎The sun⟪ sets⟫ behind
  - `+1.21`  others (quite often musical abilities), she caught Arch⟪amb⟫ault
  - `-2.37` , guide and teaches the necessary habits for winning.⟪ Brian⟫ Burke
  - `-2.87`  in several ways: “1. Removes unsustainable quantities⟪ of⟫ water
  - `-3.11`  soldiers in an operation 575 kilometres southeast of Lima⟪,⟫ where
- *canonical k+*
  - `+6.82`  is the weekly visit. You have to sat-⟪ is⟫fy
  - `+6.52`  gods and recorded in elaborate detail in the kama⟪ sut⟫ras
  - `+6.43`  that they were forced into overhyping him.⏎⏎⟪(S⟫er
  - `+5.75`  half the continent without refuelling. The Puerto⟪ Sal⟫gar
  - `+5.71` ⏎⏎Almost Unknown⏎Dopamine excess⏎Ser⟪ine⟫ excess
- *canonical q+*
  - `+9.59`  livestock. 5. Fails tohaag⟪and⟫sons
  - `+8.83` ed Policing⏎⏎Powerd by University at Albany⟪,⟫ SUN
  - `+8.61`  kick starts production of FSH (Follic⟪le⟫-st
  - `+7.78`  Light (Less Vocal)⏎  10. Shin⟪•⟫Se
  - `+7.47` ia coli Cluster Evaluation. Emerg Infect Dis.⟪ ⟫200

