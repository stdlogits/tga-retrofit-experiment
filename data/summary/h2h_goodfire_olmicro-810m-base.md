# Head-to-Head: bTGA vs Goodfire 2× ReLU — allenai/olmicro-810m-base

## 1. Fidelity, Overhead & Sparsity

| run | method | RoPE | QK params | layer KL ↓ | e2e KL ↓ | e2e Δloss ↓ | med rate (Q/K) | active/tok (Q/K) | max rate (Q/K) | alive (Q/K) |
|---|---|---|---:|---:|---:|---:|---|---|---|---|
| `stga_qkica_pinq_sink_s4000` | btga | NoPE | 1.09× | 0.0674 | 0.0056 | +0.0056 | 51.9% / 49.4% | 67.2 / 63.6 | 71.3% / 67.3% | 100% / 100% |
| `stga_pinq_sink_s4000` | btga | NoPE | 1.09× | 0.0656 | 0.0056 | +0.0056 | 52.1% / 49.8% | 67.5 / 64.0 | 71.4% / 66.9% | 100% / 100% |
| `gf_cap7_s4000` | goodfire_qk | NoPE | 2.25× | 0.3047 | 0.0236 | +0.0234 | 6.0% / 7.0% | 14.7 / 18.0 | 9.6% / 13.8% | 100% / 100% |
| `gf_cap5_s4000` | goodfire_qk | NoPE | 2.25× | 0.3572 | 0.0276 | +0.0255 | 4.4% / 5.1% | 10.9 / 13.1 | 7.5% / 11.1% | 99% / 100% |

## 2. Goodfire Circuit Cleanliness & Credit Concentration (Strong Links A_T ≥ 0.30, s > 0, t ≥ 32)

| run | links | credit-wt rate (Q/K) | dense ≥20% credit (Q/K) | top-10 credit (Q/K) | pair share ↑ | cancel ↓ | n80 pos ↓ | n80 net ↓ | recon err |
|---|---:|---|---|---|---:|---:|---:|---:|---:|
| `stga_qkica_pinq_sink_s4000` | 11996 | 51.8% / 49.3% | 100.0% / 100.0% | 3.2% / 3.6% | 96.2% | 7.60× | 1740 | 48 | 5.0e-06 |
| `stga_pinq_sink_s4000` | 11996 | 51.9% / 49.5% | 100.0% / 100.0% | 3.2% / 3.6% | 96.3% | 6.77× | 1619 | 38 | 4.8e-06 |
| `gf_cap7_s4000` | 11996 | 6.0% / 7.2% | 0.0% / 0.0% | 2.3% / 2.7% | 100.0% | 2.07× | 129 | 22 | 5.7e-06 |
| `gf_cap5_s4000` | 11996 | 4.5% / 5.3% | 0.0% / 0.0% | 2.2% / 2.7% | 100.0% | 1.87× | 72 | 16 | 5.7e-06 |

## 3. Two-Seed Stability (Hungarian 1-to-1 Matched Held-Out Pearson r > 0.7)

| pair | method | Q stab (>0.7) ↑ | K stab (>0.7) ↑ | Q med r | K med r |
|---|---|---:|---:|---:|---:|
| `stga_qkica_pinq_sink_s4000` vs `btga_s4000_s1` | btga | 62.4% | 73.0% | 0.768 | 0.826 |
| `gf_cap7_s4000` vs `gf_cap7_s4000_s1` | goodfire_qk | 65.0% | 83.7% | 0.789 | 0.879 |

## 4. Per-Layer Breakdown

### `stga_qkica_pinq_sink_s4000` (btga, rope=False)

| layer | KL | act/tok Q/K | cw-rate Q/K | dense≥20% credit Q/K | pair share | cancel | n80 pos / net |
|---|---:|---|---|---|---:|---:|---|
| L4 | 0.0732 | 67.9/64.1 | 51.3%/49.2% | 100.0%/100.0% | 100.6% | 6.39× | 1647 / 46 |
| L9 | 0.0733 | 68.2/63.6 | 53.2%/49.4% | 100.0%/100.0% | 94.6% | 8.36× | 1798 / 49 |
| L14 | 0.0558 | 65.4/63.1 | 50.8%/49.1% | 100.0%/100.0% | 92.7% | 7.48× | 1740 / 50 |

### `stga_pinq_sink_s4000` (btga, rope=False)

| layer | KL | act/tok Q/K | cw-rate Q/K | dense≥20% credit Q/K | pair share | cancel | n80 pos / net |
|---|---:|---|---|---|---:|---:|---|
| L4 | 0.0713 | 68.4/64.6 | 51.5%/49.6% | 100.0%/100.0% | 101.4% | 5.51× | 1497 / 36 |
| L9 | 0.0713 | 68.5/64.1 | 53.4%/49.7% | 100.0%/100.0% | 94.5% | 7.58× | 1694 / 40 |
| L14 | 0.0543 | 65.6/63.3 | 50.9%/49.3% | 100.0%/100.0% | 92.8% | 6.47× | 1598 / 38 |

### `gf_cap7_s4000` (goodfire_qk, rope=False)

| layer | KL | act/tok Q/K | cw-rate Q/K | dense≥20% credit Q/K | pair share | cancel | n80 pos / net |
|---|---:|---|---|---|---:|---:|---|
| L4 | 0.3118 | 14.7/18.0 | 6.0%/7.1% | 0.0%/0.0% | 100.0% | 2.07× | 98 / 13 |
| L9 | 0.3316 | 15.2/17.8 | 6.1%/7.1% | 0.0%/0.0% | 100.0% | 2.05× | 162 / 32 |
| L14 | 0.2708 | 14.4/18.0 | 6.0%/7.3% | 0.0%/0.0% | 100.0% | 2.09× | 126 / 22 |

### `gf_cap5_s4000` (goodfire_qk, rope=False)

| layer | KL | act/tok Q/K | cw-rate Q/K | dense≥20% credit Q/K | pair share | cancel | n80 pos / net |
|---|---:|---|---|---|---:|---:|---|
| L4 | 0.3636 | 10.8/13.1 | 4.5%/5.2% | 0.0%/0.0% | 100.0% | 1.89× | 51 / 9 |
| L9 | 0.3884 | 11.3/13.1 | 4.6%/5.3% | 0.0%/0.0% | 100.0% | 1.84× | 98 / 24 |
| L14 | 0.3196 | 10.6/13.2 | 4.5%/5.4% | 0.0%/0.0% | 100.0% | 1.87× | 69 / 15 |

