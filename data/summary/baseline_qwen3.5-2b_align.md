# Do retrofits from different bases learn the same units? (`align.py`)

16 held-out documents, teacher-forced; z per component and KV head. Each cell: median over components of the best |corr| in the other run / mean weighted by the first run's work share / share of components above 0.8.

| pair | L3 | L7 | L11 | L15 | L19 | L23 |
|---|---|---|---|---|---|---|
| trained ICA → trained native | 0.36 / 0.38 / 0.00 | 0.37 / 0.39 / 0.00 | 0.39 / 0.42 / 0.00 | 0.39 / 0.41 / 0.00 | 0.39 / 0.44 / 0.00 | 0.35 / 0.39 / 0.00 |
| untrained ICA → native axes (where they start) | 0.23 / 0.26 / 0.00 | 0.24 / 0.26 / 0.00 | 0.24 / 0.27 / 0.00 | 0.25 / 0.28 / 0.00 | 0.24 / 0.29 / 0.00 | 0.24 / 0.29 / 0.00 |
| trained native → untrained ICA (did native move toward ICA?) | 0.24 / 0.26 / 0.00 | 0.25 / 0.26 / 0.00 | 0.24 / 0.27 / 0.00 | 0.25 / 0.27 / 0.00 | 0.25 / 0.28 / 0.00 | 0.26 / 0.29 / 0.00 |
| trained ICA → native axes (did ICA move toward native?) | 0.28 / 0.31 / 0.00 | 0.30 / 0.32 / 0.00 | 0.32 / 0.35 / 0.00 | 0.31 / 0.33 / 0.00 | 0.34 / 0.37 / 0.00 | 0.31 / 0.34 / 0.00 |
| trained ICA → its own start | 0.83 / 0.82 / 0.70 | 0.82 / 0.81 / 0.62 | 0.79 / 0.78 / 0.47 | 0.80 / 0.79 / 0.52 | 0.77 / 0.74 / 0.33 | 0.76 / 0.75 / 0.27 |
| trained native → its own start | 0.85 / 0.87 / 0.88 | 0.85 / 0.86 / 0.80 | 0.82 / 0.85 / 0.65 | 0.84 / 0.85 / 0.70 | 0.83 / 0.84 / 0.68 | 0.88 / 0.87 / 0.91 |
| local-only 1000 steps: ICA → native | 0.39 / 0.41 / 0.00 | 0.39 / 0.40 / 0.00 | 0.41 / 0.44 / 0.00 | 0.42 / 0.44 / 0.00 | 0.42 / 0.46 / 0.01 | 0.37 / 0.42 / 0.00 |
| local-only 1000 steps: ICA → its own start | 0.80 / 0.80 / 0.48 | 0.78 / 0.77 / 0.34 | 0.76 / 0.75 / 0.19 | 0.77 / 0.76 / 0.28 | 0.73 / 0.73 / 0.19 | 0.73 / 0.73 / 0.15 |
| local-only 1000 steps: native → its own start | 0.80 / 0.81 / 0.49 | 0.82 / 0.83 / 0.66 | 0.80 / 0.82 / 0.53 | 0.80 / 0.81 / 0.52 | 0.79 / 0.80 / 0.44 | 0.84 / 0.85 / 0.84 |
| ICA: 1000 local steps → 300 + end to end | 0.94 / 0.94 / 1.00 | 0.94 / 0.94 / 1.00 | 0.92 / 0.92 / 0.99 | 0.92 / 0.92 / 1.00 | 0.91 / 0.90 / 0.98 | 0.90 / 0.90 / 0.97 |
| escaped ICA → escaped native | 0.25 / 0.28 / 0.00 | 0.26 / 0.28 / 0.00 | 0.27 / 0.29 / 0.00 | 0.26 / 0.29 / 0.00 | 0.27 / 0.32 / 0.00 | 0.26 / 0.30 / 0.00 |
| null: native axes → a random rotation | 0.25 / 0.35 / 0.00 | 0.26 / 0.35 / 0.00 | 0.26 / 0.38 / 0.00 | 0.29 / 0.36 / 0.00 | 0.33 / 0.40 / 0.00 | 0.33 / 0.34 / 0.00 |
