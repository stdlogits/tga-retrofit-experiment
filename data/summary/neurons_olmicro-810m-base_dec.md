# The pole split as neurons: allenai/olmicro-810m-base

32 held-out documents, 512 tokens; 256 neurons per head (the `+` poles, then the `−`). A neuron is live if it fires on more than 0.001 of tokens.

## Fidelity

| run | decoder | λ | final layer KL (frozen) | e2e KL | e2e Δloss |
|---|---|---:|---:|---:|---:|
| `split_relu_s4000_ref2k` | fixed | 0 | 0.0053 | 0.0005 | +0.0005 |
| `split_relu_dec_s4000_ref2k` | learned | 0 | 0.0030 | 0.0004 | +0.0007 |
| `split_relu_rate0.3_s4000_ref2k` | fixed | 0.3 | 0.0239 | 0.0020 | +0.0019 |
| `split_relu_dec_rate0.3_s4000_ref2k` | learned | 0.3 | 0.0255 | 0.0019 | +0.0022 |
| `split_relu_rate1_s4000_ref2k` | fixed | 1 | 0.1097 | 0.0087 | +0.0094 |
| `split_relu_dec_rate1_s4000_ref2k` | learned | 1 | 0.1105 | 0.0084 | +0.0090 |
| `split_relu_rate3_s4000_ref2k` | fixed | 3 | 0.2437 | 0.0190 | +0.0195 |
| `split_relu_dec_rate3_s4000_ref2k` | learned | 3 | 0.2384 | 0.0184 | +0.0197 |

## Sparsity

Per side and head: neurons firing per token (of 256), the neurons carrying 90% of a token's written mass (over tokens where any fires), the share of tokens where none fires (silent), the mean rate, the dead share, first-token neurons per head (silent past `skip`, firing at the first position: not counted as dead), and the share of the side's neuron work in its top 3% of neurons; then dense neurons (rate over 50%) as a share of live ones and the share of the side's work they carry. Rates and work count positions past `skip`.

| run | layer | side | firing per token | carry 90% | silent | mean rate | dead | first-token per head | work in top 3% | dense / live | dense work |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `split_relu_s4000_ref2k` | L4 | q | 128.3 | 81.3 | 0.000 | 0.501 | 0.003 | 0.0 | 0.151 | 0.50 | 0.71 |
| `split_relu_s4000_ref2k` | L4 | k | 127.9 | 82.8 | 0.000 | 0.499 | 0.000 | 0.0 | 0.099 | 0.50 | 0.49 |
| `split_relu_s4000_ref2k` | L9 | q | 128.3 | 81.6 | 0.000 | 0.501 | 0.004 | 0.0 | 0.236 | 0.50 | 0.75 |
| `split_relu_s4000_ref2k` | L9 | k | 127.9 | 82.9 | 0.000 | 0.500 | 0.000 | 0.0 | 0.178 | 0.50 | 0.46 |
| `split_relu_s4000_ref2k` | L14 | q | 130.1 | 77.7 | 0.000 | 0.508 | 0.005 | 0.0 | 0.218 | 0.51 | 0.72 |
| `split_relu_s4000_ref2k` | L14 | k | 127.0 | 82.4 | 0.000 | 0.496 | 0.000 | 0.0 | 0.155 | 0.46 | 0.46 |
| `split_relu_dec_s4000_ref2k` | L4 | q | 128.0 | 80.9 | 0.000 | 0.500 | 0.006 | 0.0 | 0.178 | 0.50 | 0.77 |
| `split_relu_dec_s4000_ref2k` | L4 | k | 128.1 | 82.9 | 0.000 | 0.500 | 0.000 | 0.0 | 0.079 | 0.51 | 0.50 |
| `split_relu_dec_s4000_ref2k` | L9 | q | 128.7 | 81.2 | 0.000 | 0.503 | 0.000 | 0.0 | 0.213 | 0.50 | 0.82 |
| `split_relu_dec_s4000_ref2k` | L9 | k | 128.1 | 83.1 | 0.000 | 0.500 | 0.000 | 0.0 | 0.135 | 0.50 | 0.49 |
| `split_relu_dec_s4000_ref2k` | L14 | q | 125.0 | 79.5 | 0.000 | 0.488 | 0.008 | 0.0 | 0.224 | 0.49 | 0.86 |
| `split_relu_dec_s4000_ref2k` | L14 | k | 128.1 | 83.0 | 0.000 | 0.500 | 0.000 | 0.0 | 0.087 | 0.51 | 0.50 |
| `split_relu_rate0.3_s4000_ref2k` | L4 | q | 89.6 | 55.6 | 0.000 | 0.350 | 0.100 | 0.0 | 0.231 | 0.25 | 0.56 |
| `split_relu_rate0.3_s4000_ref2k` | L4 | k | 92.9 | 59.2 | 0.000 | 0.363 | 0.095 | 0.8 | 0.202 | 0.30 | 0.63 |
| `split_relu_rate0.3_s4000_ref2k` | L9 | q | 88.8 | 55.8 | 0.000 | 0.347 | 0.157 | 0.0 | 0.324 | 0.30 | 0.69 |
| `split_relu_rate0.3_s4000_ref2k` | L9 | k | 90.2 | 57.7 | 0.000 | 0.352 | 0.150 | 0.6 | 0.281 | 0.33 | 0.64 |
| `split_relu_rate0.3_s4000_ref2k` | L14 | q | 77.4 | 48.7 | 0.000 | 0.302 | 0.258 | 0.0 | 0.291 | 0.29 | 0.69 |
| `split_relu_rate0.3_s4000_ref2k` | L14 | k | 77.5 | 49.5 | 0.000 | 0.303 | 0.212 | 0.0 | 0.215 | 0.31 | 0.66 |
| `split_relu_dec_rate0.3_s4000_ref2k` | L4 | q | 81.3 | 49.6 | 0.000 | 0.318 | 0.089 | 0.0 | 0.301 | 0.22 | 0.62 |
| `split_relu_dec_rate0.3_s4000_ref2k` | L4 | k | 88.0 | 54.2 | 0.000 | 0.344 | 0.084 | 2.1 | 0.187 | 0.33 | 0.75 |
| `split_relu_dec_rate0.3_s4000_ref2k` | L9 | q | 81.3 | 49.4 | 0.000 | 0.317 | 0.141 | 0.0 | 0.382 | 0.24 | 0.76 |
| `split_relu_dec_rate0.3_s4000_ref2k` | L9 | k | 86.5 | 54.5 | 0.000 | 0.338 | 0.124 | 1.1 | 0.262 | 0.35 | 0.64 |
| `split_relu_dec_rate0.3_s4000_ref2k` | L14 | q | 68.6 | 42.0 | 0.000 | 0.268 | 0.254 | 0.0 | 0.390 | 0.21 | 0.71 |
| `split_relu_dec_rate0.3_s4000_ref2k` | L14 | k | 74.3 | 47.4 | 0.000 | 0.290 | 0.225 | 0.4 | 0.192 | 0.38 | 0.82 |
| `split_relu_rate1_s4000_ref2k` | L4 | q | 39.9 | 25.3 | 0.000 | 0.156 | 0.420 | 0.0 | 0.315 | 0.13 | 0.42 |
| `split_relu_rate1_s4000_ref2k` | L4 | k | 40.6 | 25.8 | 0.000 | 0.159 | 0.366 | 1.0 | 0.280 | 0.13 | 0.42 |
| `split_relu_rate1_s4000_ref2k` | L9 | q | 43.2 | 27.4 | 0.000 | 0.169 | 0.488 | 0.0 | 0.447 | 0.17 | 0.59 |
| `split_relu_rate1_s4000_ref2k` | L9 | k | 42.5 | 27.2 | 0.000 | 0.166 | 0.465 | 0.5 | 0.385 | 0.17 | 0.46 |
| `split_relu_rate1_s4000_ref2k` | L14 | q | 37.3 | 23.8 | 0.000 | 0.146 | 0.549 | 0.0 | 0.417 | 0.19 | 0.62 |
| `split_relu_rate1_s4000_ref2k` | L14 | k | 37.2 | 23.7 | 0.000 | 0.145 | 0.516 | 0.0 | 0.322 | 0.19 | 0.51 |
| `split_relu_dec_rate1_s4000_ref2k` | L4 | q | 35.6 | 22.3 | 0.000 | 0.139 | 0.292 | 0.0 | 0.364 | 0.07 | 0.39 |
| `split_relu_dec_rate1_s4000_ref2k` | L4 | k | 37.7 | 23.9 | 0.000 | 0.147 | 0.234 | 3.0 | 0.253 | 0.13 | 0.44 |
| `split_relu_dec_rate1_s4000_ref2k` | L9 | q | 39.1 | 24.5 | 0.000 | 0.153 | 0.372 | 0.0 | 0.468 | 0.10 | 0.58 |
| `split_relu_dec_rate1_s4000_ref2k` | L9 | k | 39.7 | 25.3 | 0.000 | 0.155 | 0.342 | 5.5 | 0.327 | 0.15 | 0.40 |
| `split_relu_dec_rate1_s4000_ref2k` | L14 | q | 33.7 | 21.3 | 0.000 | 0.132 | 0.493 | 0.0 | 0.452 | 0.13 | 0.55 |
| `split_relu_dec_rate1_s4000_ref2k` | L14 | k | 35.1 | 22.3 | 0.000 | 0.137 | 0.430 | 0.5 | 0.248 | 0.17 | 0.50 |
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

## The decoder

Over live neurons: cos of each write direction to its start (`±e_c`); the mirror cos of a channel's two neurons (1 at the start) where both live; and each neuron's largest |cos| with another neuron's direction in its head, apart from its mirror partner (0 for the fixed decoder). Medians, with the 90th percentile of the overlap.

| run | layer | side | cos to start | mirror cos (both live) | overlap med (p90) |
|---|---|---|---:|---:|---:|
| `split_relu_s4000_ref2k` | L4 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_s4000_ref2k` | L4 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_s4000_ref2k` | L9 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_s4000_ref2k` | L9 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_s4000_ref2k` | L14 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_s4000_ref2k` | L14 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_dec_s4000_ref2k` | L4 | q | 0.86 | 1.00 | 0.15 (0.26) |
| `split_relu_dec_s4000_ref2k` | L4 | k | 0.87 | 0.99 | 0.10 (0.20) |
| `split_relu_dec_s4000_ref2k` | L9 | q | 0.86 | 1.00 | 0.14 (0.26) |
| `split_relu_dec_s4000_ref2k` | L9 | k | 0.86 | 0.99 | 0.10 (0.16) |
| `split_relu_dec_s4000_ref2k` | L14 | q | 0.83 | 0.99 | 0.19 (0.32) |
| `split_relu_dec_s4000_ref2k` | L14 | k | 0.84 | 0.99 | 0.11 (0.24) |
| `split_relu_rate0.3_s4000_ref2k` | L4 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_rate0.3_s4000_ref2k` | L4 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_rate0.3_s4000_ref2k` | L9 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_rate0.3_s4000_ref2k` | L9 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_rate0.3_s4000_ref2k` | L14 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_rate0.3_s4000_ref2k` | L14 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_dec_rate0.3_s4000_ref2k` | L4 | q | 0.80 | 0.98 | 0.17 (0.31) |
| `split_relu_dec_rate0.3_s4000_ref2k` | L4 | k | 0.87 | 0.98 | 0.16 (0.30) |
| `split_relu_dec_rate0.3_s4000_ref2k` | L9 | q | 0.81 | 0.99 | 0.17 (0.31) |
| `split_relu_dec_rate0.3_s4000_ref2k` | L9 | k | 0.87 | 0.98 | 0.17 (0.26) |
| `split_relu_dec_rate0.3_s4000_ref2k` | L14 | q | 0.77 | 0.96 | 0.21 (0.33) |
| `split_relu_dec_rate0.3_s4000_ref2k` | L14 | k | 0.85 | 0.95 | 0.20 (0.31) |
| `split_relu_rate1_s4000_ref2k` | L4 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_rate1_s4000_ref2k` | L4 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_rate1_s4000_ref2k` | L9 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_rate1_s4000_ref2k` | L9 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_rate1_s4000_ref2k` | L14 | q | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_rate1_s4000_ref2k` | L14 | k | 1.00 | 1.00 | 0.00 (0.00) |
| `split_relu_dec_rate1_s4000_ref2k` | L4 | q | 0.62 | 0.74 | 0.27 (0.43) |
| `split_relu_dec_rate1_s4000_ref2k` | L4 | k | 0.73 | 0.77 | 0.26 (0.39) |
| `split_relu_dec_rate1_s4000_ref2k` | L9 | q | 0.69 | 0.78 | 0.25 (0.42) |
| `split_relu_dec_rate1_s4000_ref2k` | L9 | k | 0.77 | 0.84 | 0.24 (0.38) |
| `split_relu_dec_rate1_s4000_ref2k` | L14 | q | 0.66 | 0.82 | 0.24 (0.41) |
| `split_relu_dec_rate1_s4000_ref2k` | L14 | k | 0.76 | 0.85 | 0.24 (0.36) |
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


## Pair cards: `split_relu_dec_rate1_s4000_ref2k`

The query–key pairs with the most net work in each layer: the query neuron's top contexts, then the key neuron's. `±c` names the axis a neuron started on.

### L4: q−46 of Q8 → k−46 of KV4: 0.4% of the layer's pair work

rates q 0.903, k 0.908; cos to start q 0.47, k 0.60

- **query**
  - `+3.44`  underneath.⏎⏎I chose a TV unit - the L⟪ACK⟫.⏎⏎
  - `+3.24`  in mind that the situations may be different.Under⟪standing⟫ a
  - `+3.18` -Powered Tiny House⏎⏎Part of the appeal of⟪ tiny⟫ houses
  - `+3.10` ⏎Sleep deprivation⏎Heavy metal toxicity⏎⏎Less Well⟪-known⟫⏎
  - `+3.02`  teamwork and passion as to push their brand "Tr⟪u⟫ Society
- **key**
  - `+5.01`  odds of getting salmonella from an egg are extremely⟪ remote⟫ and
  - `+4.50`  is responsible for misogynism in India is preposter⟪ous⟫.
  - `+4.44` ating costs as well as manufacturing. This option was⟪ undesirable⟫ to
  - `+4.43`  that the argument was made, but it failed miser⟪ably⟫.
  - `+4.39`  feel it's important to take a look at the⟪ realities⟫ of

### L4: q−47 of Q12 → k−47 of KV6: 0.4% of the layer's pair work

rates q 0.999, k 0.764; cos to start q 0.48, k 0.33

- **query**
  - `+6.67`  after day 20.⏎⏎Any advice? Would soy⟪ balance⟫ me
  - `+6.64`  of the article. I definitely do think solar energy⟪ and⟫ tiny
  - `+6.63`  we include fevers, environmental pains, and drug⟪ reactions⟫,
  - `+6.59`  Some of the best know cocktails that use eggs are⟪ flips⟫,
  - `+6.55`  to a Server there in order to create/change/update⟪ items⟫ on
- **key**
  - `+2.96`  context (e.g., localized vs. multist⟪ate⟫ clusters
  - `+2.77` -known, and almost unknown⏎Dementia paraly⟪tica⟫⏎
  - `+2.74`  to help the process. If bacteria infect the non⟪-moving⟫ saliva
  - `+2.67`  to connect to a Server there in order to create⟪/change⟫/update
  - `+2.61`  no right that protects an NBA owner from getting the⟪ axe⟫ from

### L4: q+18 of Q8 → k+18 of KV4: 0.3% of the layer's pair work

rates q 0.337, k 0.552; cos to start q 0.72, k 0.85

- **query**
  - `+4.14`  there are certain established players in the Northeast who are⟪ developing⟫.⏎⏎
  - `+3.58`  the other end (the server you are trying to⟪ connect⟫ to
  - `+3.54`  enough to warrant epidemiologic investigation. Second, definitive⟪ assessment⟫ of
  - `+3.50`  in mind that the situations may be different.Under⟪standing⟫ a
  - `+3.17`  the correct prediction.⏎⏎Understanding your destiny is vital to⟪ forecasting⟫ what
- **key**
  - `+4.19`  there are certain established players in the Northeast who are⟪ developing⟫.⏎⏎
  - `+3.82`  save his furniture business.⏎⏎Guillermo needed to⟪ establish⟫ a
  - `+3.82`  know so many would-be tiny house owners want to⟪ build⟫ solar
  - `+3.82`  are asymptomatic. Most stones (75%) are⟪ found⟫ in
  - `+3.81`  are you trying to achieve. Do you look to⟪ develop⟫ a

### L4: q+105 of Q3 → k+105 of KV1: 0.3% of the layer's pair work

rates q 1.000, k 0.981; cos to start q 0.46, k 0.69

- **query**
  - `+5.17` . Meanwhile, the US has requested that Uruguay and⟪ Par⟫aguay
  - `+5.06`  disease caused by a lack of Vitamin B3 (⟪ni⟫acin
  - `+4.67`  Orchids may also grow from underground tubers and⟪ rh⟫iz
  - `+4.65`  as pulsed-field gel electrophoresis (⟪PF⟫GE
  - `+4.55`  Show author(s) (2022). The Nuclear⟪ P⟫ore
- **key**
  - `+6.90`  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem
  - `+6.63`  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new
  - `+6.54`  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term
  - `+6.54`  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary
  - `+6.50`  we could face if emissions continue to grow unchecked.⏎⏎⟪The⟫ effects

### L9: q+67 of Q13 → k−119 of KV6: 0.6% of the layer's pair work

rates q 1.000, k 0.000; cos to start q 0.35, k 0.28

- **query**
  - `+4.87` , leading to dissemination of highly similar but nonident⟪ical⟫ clones
  - `+4.41`  or a return trip.6 Tourist crimes generally⟪ involve⟫ one
  - `+4.34`  stop time. Gracen had a wonderful time,⟪ and⟫ just
  - `+4.31`  cultural needs that set them apart from each other and⟪ from⟫ other
  - `+4.20`  an allegation.⏎His philosophy of man- woman relationship⟪ and⟫ the
- **key**
  - first-token neuron: fires at position 0 only, mean activation 12.66

### L9: q+117 of Q12 → k−119 of KV6: 0.5% of the layer's pair work

rates q 1.000, k 0.000; cos to start q 0.61, k 0.28

- **query**
  - `+3.62`  those kids by making lemonade and specialty drinks,⟪ as⟫ well
  - `+3.53`  can't really comment on the security aspect of it⟪,⟫ but
  - `+3.49`  probability, depending on the epidemiologic context (e⟪.g⟫.,
  - `+3.42`  incorporate the amount of data that covers different market cycles⟪.⏎⟫ 
  - `+3.30` amens within each flower. Some species have three⟪,⟫ but
- **key**
  - first-token neuron: fires at position 0 only, mean activation 12.66

### L9: q−35 of Q12 → k−119 of KV6: 0.4% of the layer's pair work

rates q 1.000, k 0.000; cos to start q 0.87, k 0.28

- **query**
  - `+6.07`  that discussion:⏎⏎Q: In CSP magazine earlier this⟪ year⟫ [
  - `+6.04`  in 5 days intervals(within 3 months⟪)⟫ until
  - `+6.02`  Guillermo’s competitors currently only operating out of Norway⟪ was⟫ interested
  - `+6.01`  smart way to reach a common ground with the audience⟪ is⟫ by
  - `+5.97`  the gland. Gentle massages over the gland seem to⟪ help⟫ the
- **key**
  - first-token neuron: fires at position 0 only, mean activation 12.66

### L9: q+106 of Q10 → k+106 of KV5: 0.4% of the layer's pair work

rates q 0.998, k 0.748; cos to start q 0.65, k 0.76

- **query**
  - `+3.97` %# is primeau, colton orr⟪,⟫ ex
  - `+3.79`  “whether such isolates are truly related” (⟪1⟫)
  - `+3.73` ⏎Status : Available For Download⏎Last checked :⟪ ⟫21
  - `+3.72` ilies.⏎⏎⏎    Lily flowers may be bowl, trumpet⟪,⟫ recur
  - `+3.68`  LACK.⏎⏎I measured my elbo height at⟪ ⟫45
- **key**
  - `+6.05`  research community and for biomedical applications.⏎⏎In⟪ the⟫ News
  - `+5.82` ? What are the implications of making this decision?⏎⏎⟪The⟫ Real
  - `+5.63`  nits to pick:⏎⏎  1. For⟪ the⟫ love
  - `+5.35`  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new
  - `+5.35` ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group

### L14: q+77 of Q5 → k−77 of KV2: 0.3% of the layer's pair work

rates q 0.993, k 0.944; cos to start q 0.52, k 0.70

- **query**
  - `+5.91` Before I started building, I too wanted to build⟪ a⟫ solar
  - `+5.86`  Candida infection⏎Huntington's chorea⟪⏎⏎⟫Almost
  - `+5.82`  12:42⏎never heard of the term⟪ "⟫back
  - `+5.71`  and costs while significantly increasing the amount of production.⟪ The⟫ initial
  - `+5.61`  that isn't significant. But when you start talking⟪ about⟫ Los
- **key**
  - `+5.21`  from individual to individual.⏎⏎The blockage of sal⟪iv⟫ary
  - `+5.14`  Landry in "Gabrielle."⏎(Ent⟪ertainment⟫ One
  - `+4.89` 34 days previous was 33 and I don't⟪ ov⟫ulate
  - `+4.80`  for your nominees.⏎So here goes!⏎⏎The Book⟪ Travel⟫ers
  - `+4.72` -and-tricks/backward-forecast http://pak⟪account⟫ants

### L14: q+34 of Q15 → k+34 of KV7: 0.2% of the layer's pair work

rates q 0.993, k 0.085; cos to start q 0.78, k 0.75

- **query**
  - `+9.09` ⏎    5006 Bergen⏎  • Postal⟪ Address⟫⏎
  - `+8.72`  excess⏎Serine excess⏎Prolactin⟪ excess⟫⏎
  - `+8.62` 2. Otona wa Wakatte Kuren⟪ai⟫⏎⏎
  - `+8.62`  Matt Jun 4 '09 at 19:⟪10⟫⏎⏎
  - `+8.56` , include⏎⏎Factors Contributing to Crimes Against Tour⟪ists⟫⏎⏎⏎
- **key**
  - `+5.09`  okay : Action, activity and the chance to play⟪⏎⏎⟫566
  - `+5.07` 202pages on⏎this wiki⏎Add New Page⟪⏎⏎⟫Ad
  - `+4.82` ome dynamics and control of proteostasis⟪⏎⏎⟫Each
  - `+4.77`  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin
  - `+4.75` Information on the use of egg whites in cocktail recipes⟪⏎⏎⟫Raw

### L14: q+96 of Q2 → k+96 of KV1: 0.2% of the layer's pair work

rates q 0.891, k 0.338; cos to start q 0.80, k 0.79

- **query**
  - `+5.37`  ground rules. Sophie (Mélissa Dés⟪orm⟫e
  - `+5.23`  any acute infection by the administration of antibiotics and s⟪ialog⟫rams
  - `+5.20`  required for nuclear pore complex biogenesis in S.⟪ cere⟫vis
  - `+5.19` Less Vocal)⏎  10. Shin•Se⟪ish⟫un
  - `+5.15`  epidemiology is not really to determine “whether such⟪ isol⟫ates
- **key**
  - `+5.03` ,183 to $218,202. This possibility⟪ could⟫ regain
  - `+4.93`  engaged so everyone can enjoy the experience. "This⟪ could⟫ be
  - `+4.80`  and Whisky Sour are not the only culinary creation⟪ to⟫ suffer
  - `+4.79` .⏎⏎    Family and Genus⏎⏎    Orchids⟪ may⟫ be
  - `+4.78` , wild-caught fish. While fish farming can⟪ absolutely⟫ be

### L14: q−99 of Q5 → k−77 of KV2: 0.2% of the layer's pair work

rates q 1.000, k 0.944; cos to start q 0.71, k 0.70

- **query**
  - `+6.93` 4th Birthday!⏎⏎On April 1st,⟪ little⟫ Miss
  - `+6.92`  from the bustle and fast-paced lifestyle of the⟪ modern⟫ economy
  - `+6.90` 2009⏎⏎Expelled from its Manta military⟪ base⟫ in
  - `+6.72`  might think.⏎⏎Because I know so many would-be⟪ tiny⟫ house
  - `+6.66` , like the time he refused to rent apartments to⟪ black⟫ people
- **key**
  - `+5.21`  from individual to individual.⏎⏎The blockage of sal⟪iv⟫ary
  - `+5.14`  Landry in "Gabrielle."⏎(Ent⟪ertainment⟫ One
  - `+4.89` 34 days previous was 33 and I don't⟪ ov⟫ulate
  - `+4.80`  for your nominees.⏎So here goes!⏎⏎The Book⟪ Travel⟫ers
  - `+4.72` -and-tricks/backward-forecast http://pak⟪account⟫ants


## Pair cards: `split_relu_dec_rate3_s4000_ref2k`

The query–key pairs with the most net work in each layer: the query neuron's top contexts, then the key neuron's. `±c` names the axis a neuron started on.

### L4: q−47 of Q12 → k−47 of KV6: 0.5% of the layer's pair work

rates q 0.963, k 0.690; cos to start q 0.55, k 0.22

- **query**
  - `+5.80`  inherently unpredictable?⏎⏎Often times a transit of Uranus⟪ will⟫ take
  - `+5.74`  many companies facing similar problems Guillermo decided to look⟪ at⟫ his
  - `+5.74` , but setup a VPN and do it from an⟪ "⟫LAN
  - `+5.67`  very long legs underneath.⏎⏎I chose a TV unit⟪ -⟫ the
  - `+5.65` asis, is achieved via balance of different activities⟪ like⟫ translation
- **key**
  - `+2.31`  of heat-related deaths to continue to grow if we⟪ dont⟫ do
  - `+2.29`  in 2009. As an active user of⟪ the⟫ site
  - `+2.28`  have not come across a song that IS tied to⟪ the⟫ series
  - `+2.08` , local businesses, and host governments and communities.⟪1⟫ It
  - `+2.08`  a disaster waiting to implode. Put those two into⟪ the⟫ sm

### L4: q−57 of Q2 → k+105 of KV1: 0.4% of the layer's pair work

rates q 1.000, k 0.921; cos to start q 0.78, k 0.59

- **query**
  - `+5.84`  change-related heat impacts from natural trends. Results showed⟪ that⟫,
  - `+5.70` Distortion of this balance is detrimental. For example⟪,⟫ some
  - `+5.65` -04-10 15:11⏎⏎   ⟪ So⟫ far
  - `+5.63`  a connection.⏎⏎The difficulty comes when they try to⟪ act⟫ on
  - `+5.61`  4 '09 at 19:10⏎⏎⟪If⟫ your
- **key**
  - `+5.45`  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new
  - `+5.20`  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem
  - `+5.04`  very companies, who were responsible for his troubles.⏎⏎⟪The⟫ Foreign
  - `+4.94`  works. It's what we're used to."⏎⏎⟪The⟫ Mart
  - `+4.92`  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary

### L4: q−30 of Q8 → k−30 of KV4: 0.4% of the layer's pair work

rates q 0.309, k 0.452; cos to start q 0.48, k 0.68

- **query**
  - `+4.08`  long it's going to take you to do it⟪.⟫ They
  - `+4.07`  or to testify against suspects, wishing to avoid problems⟪ or⟫ a
  - `+3.97`  is to help the audience simplify the content and understand⟪ it⟫ well
  - `+3.78`  difficulty comes when they try to act on their feelings⟪.⟫ Both
  - `+3.63`  and what not, in the middle of people wanting⟪ to⟫ start
- **key**
  - `+2.51` , assumptions, and expectations that are applied to deal⟪ with⟫ a
  - `+2.47`  report crimes or to testify against suspects, wishing to⟪ avoid⟫ problems
  - `+2.29`  keeping their children busy, happy and engaged so everyone⟪ can⟫ enjoy
  - `+2.24`  Too much or too little past data does not give⟪ accurate⟫ prediction
  - `+2.23` ⏎⏎Each cell must keep millions of protein molecules⟪ properly⟫ functional

### L4: q−48 of Q8 → k−48 of KV4: 0.4% of the layer's pair work

rates q 0.326, k 0.477; cos to start q 0.62, k 0.74

- **query**
  - `+5.06`  treatment for the league will transform them into quasi-government⟪al⟫ agencies
  - `+4.89`  society. The past society was also barbarically misogyn⟪istic⟫ by
  - `+4.84`  may be from one of several genera that are part⟪ of⟫ the
  - `+4.50`  really to determine “whether such isolates are truly⟪ related⟫”
  - `+4.41`  and genetic work. The evolutionary conservation of the prote⟪ost⟫asis
- **key**
  - `+3.19`  elegant, showy flowers. Both are angios⟪perms⟫,
  - `+2.99`  not comparable to the large-scale monoculture approach to⟪ agriculture⟫ we
  - `+2.96`  society. The past society was also barbarically misogyn⟪istic⟫ by
  - `+2.79`  (1). First, since all living organisms are⟪ related⟫,
  - `+2.66` . Wait ...⏎⏎Are Sports Leagues or Teams Public⟪ Entities⟫?⏎⏎

### L9: q−32 of Q4 → k−5 of KV2: 0.8% of the layer's pair work

rates q 1.000, k 0.000; cos to start q 0.50, k 0.03

- **query**
  - `+5.63`  proteins etc.. Distortion of this balance is⟪ detrimental⟫.
  - `+5.62`  the reader or listener. These associations increase the effective⟪ impact⟫ of
  - `+5.56`  part of the recipe, providing unmatched texture and mouth⟪feel⟫.
  - `+5.53`  change needed to ensure an increase in value or economic⟪ efficiency⟫ for
  - `+5.48`  43 countries around the world to estimate the mortality⟪ burdens⟫ associated
- **key**
  - first-token neuron: fires at position 0 only, mean activation 8.84

### L9: q+67 of Q13 → k+110 of KV6: 0.7% of the layer's pair work

rates q 1.000, k 0.000; cos to start q 0.42, k 0.41

- **query**
  - `+4.87`  stop Gabrielle and Martin but to set ground rules⟪.⟫ Sophie
  - `+4.80`  climate change-related heat impacts from natural trends. Results⟪ showed⟫ that
  - `+4.78`  tourists’ numbers grow, so too can local hostility⟪ toward⟫ tourists
  - `+4.76`  out of Norway was interested in distribution in North America⟪.⟫ In
  - `+4.66`  probability of point-source spread is unknown and doubtless⟪ varies⟫ in
- **key**
  - first-token neuron: fires at position 0 only, mean activation 13.00

### L9: q−58 of Q12 → k+110 of KV6: 0.5% of the layer's pair work

rates q 0.998, k 0.000; cos to start q 0.55, k 0.41

- **query**
  - `+4.71`  investment dollars were flowing.⏎⏎Here's part of that⟪ discussion⟫:⏎⏎
  - `+4.69`  suggestions?⏎⏎share¦improve this question⏎Care⟪ful⟫!
  - `+4.56`  for a more educated America.⏎⏎We couldn't agree⟪ more⟫,
  - `+4.48`  for permission to reprint.⏎Following Dr. Pfe⟪iffer⟫’s
  - `+4.43`  they are starting to run together. I think I⟪ mentioned⟫ this
- **key**
  - first-token neuron: fires at position 0 only, mean activation 13.00

### L9: q+117 of Q12 → k+110 of KV6: 0.5% of the layer's pair work

rates q 1.000, k 0.000; cos to start q 0.43, k 0.41

- **query**
  - `+3.13`  those kids by making lemonade and specialty drinks,⟪ as⟫ well
  - `+3.12`  FSH (Follicle-stimulating⟪ hormone⟫)
  - `+3.07` id flowers contain a whorl of three sep⟪als⟫ and
  - `+3.03` bastien Ricard), equally sensitive and socially conscious⟪,⟫ running
  - `+3.00`  prevent the escape of farmed fish into nearby water⟪ways⟫,
- **key**
  - first-token neuron: fires at position 0 only, mean activation 13.00

### L14: q+62 of Q3 → k+62 of KV1: 0.6% of the layer's pair work

rates q 0.843, k 0.594; cos to start q 0.68, k 0.75

- **query**
  - `+5.68` , giving the film its authenticity, also its imper⟪fections⟫,
  - `+5.57`  cause is what I call the action/activity conund⟪rum⟫.⏎⏎⏎
  - `+5.34`  orchids apart from lilies is their labell⟪um⟫,
  - `+5.22`  farming fish is very harmful to the environment in several⟪ ways⟫:
  - `+5.21`  and recorded in elaborate detail in the kama sut⟪ras⟫ and
- **key**
  - `+5.28` oco and Susser have fueled speculation about where growth⟪--⟫both
  - `+5.25`  The truth is, it was a long time coming⟪ --⟫ his
  - `+4.63`  allowing US Southern Command the use of seven military bases⟪ –⟫ three
  - `+4.61`  defenceman Taylor Doherty is also going⟪ --⟫ score
  - `+4.36` .6 Tourist crimes generally involve one of several⟪ scenarios⟫:⏎⏎

### L14: q−21 of Q3 → k−21 of KV1: 0.6% of the layer's pair work

rates q 0.983, k 0.862; cos to start q 0.71, k 0.35

- **query**
  - `+6.52`  small to do anything here, and I couldn't⟪ very⟫ well
  - `+6.45`  just as if you were on the network.⏎⏎A⟪ less⟫ secure
  - `+6.36`  mutual ground.⏎⏎Preunderstanding – A set of⟪ previously⟫ old
  - `+6.35` . But as I did more and more research to⟪ figure⟫ out
  - `+6.34`  The odds of getting salmonella from an egg are⟪ extremely⟫ remote
- **key**
  - `+4.37`  reactions⏎⏎comments (7)⏎⏎  • Hiya⟪ Claire⟫,
  - `+4.22`  and trying to build a team that is meant for⟪ vintage⟫-era
  - `+4.02`  that in the context of a short (ish)⟪ blog⟫ post
  - `+4.00`  sitting in South Africa. Our Head office is in⟪ USA⟫.
  - `+3.88` 'll need to convert your energy to use regular⟪ appliances⟫⏎⏎

### L14: q−25 of Q12 → k−25 of KV6: 0.5% of the layer's pair work

rates q 0.999, k 0.660; cos to start q 0.71, k 0.48

- **query**
  - `+6.93`  seen this when he decided to play king of the⟪ castle⟫.
  - `+6.92` armed livestock. 5. Fails toha⟪ag⟫and
  - `+6.80`  Groovies⏎⏎⏎⏎In my last blog post I argued⟪ that⟫ after
  - `+6.75`  cause schizophrenia is shown in the table below.⏎⏎Ca⟪uses⟫ of
  - `+6.74`  211 October / November 2009⏎⏎Exp⟪elled⟫ from
- **key**
  - `+4.03` anta military base in Ecuador from 18 September,⟪ the⟫ US
  - `+4.02`  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem
  - `+3.99`  Brothers Studios, LLC is pleased to announce the launch⟪ of⟫ their
  - `+3.94` 2 0 1 4 Each location features⟪ a⟫ schedule
  - `+3.89`  guys from the Dallas area cofounded a company that⟪ would⟫ exempl

### L14: q+72 of Q7 → k+72 of KV3: 0.5% of the layer's pair work

rates q 0.965, k 0.487; cos to start q 0.64, k 0.69

- **query**
  - `+4.27`  technology as a replacement for instruments that reside in an⟪ aging⟫ and
  - `+4.23`  What I hadn't realized was that, because⟪ regular⟫ homes
  - `+4.19` , but that's no logic at all. "⟪Canadian⟫ soil
  - `+4.07`  could regain Guillermo’s position as a leader in⟪ the⟫ furniture
  - `+4.05` Related Problems⏎⏎There are several problems related to crimes⟪ against⟫ tourists
- **key**
  - `+4.53`  done.⏎⏎⏎If we equate teaching and learning in⟪ HE⟫ to
  - `+4.50`  plan something outside at that time of year, the⟪ Kansas⟫ weather
  - `+4.31`  (in the USA at least) are wired for⟪ AC⟫,
  - `+4.26` isely what is different is dependent upon your own⟪ astro⟫logical
  - `+4.21`  Tourists⏎⏎⏎Tourism is an interactive relationship among⟪ tourists⟫,

