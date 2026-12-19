# Blind legibility check: Canonical TGA vs. Unretrofitted ICA vs. Random Rotation

`tga_retrofit/blind.py`: 276 cards (olmicro-810m-base, olmo-hybrid-7b, qwen3.5-2b), raters codex-luna, codex-terra, gemini-flash, gemini-neon. AUC is the chance a random unit of condition A outrates condition B (ties half), with 95% bootstrap CI over cards; `pooled` averages each card across raters.

## olmicro-810m-base: 30 TGA, 30 ICA, 30 rotated

| rater | TGA k / q / ov | ICA k / q / ov | Rot k / q / ov | ≥4 ov (TGA / ICA / Rot) | AUC TGA>Rot | AUC ICA>Rot | AUC TGA>ICA |
|---|---|---|---|---|---|---|---|
| codex-luna | 3.30 / 3.37 / 3.10 | 3.33 / 3.60 / 3.20 | 2.43 / 2.40 / 2.27 | 37% / 43% / 10% | 0.74 [0.62,0.85] | 0.76 [0.64,0.87] | 0.46 [0.33,0.60] |
| codex-terra | 3.13 / 3.20 / 3.00 | 3.17 / 3.27 / 3.07 | 2.23 / 2.40 / 2.03 | 33% / 47% / 10% | 0.69 [0.56,0.82] | 0.73 [0.60,0.84] | 0.49 [0.35,0.63] |
| gemini-flash | 3.03 / 3.20 / 2.93 | 2.90 / 3.10 / 3.07 | 1.93 / 2.00 / 1.93 | 33% / 40% / 7% | 0.73 [0.59,0.84] | 0.78 [0.66,0.88] | 0.47 [0.33,0.61] |
| gemini-neon | 3.30 / 3.20 / 3.07 | 3.23 / 3.60 / 3.50 | 2.13 / 2.33 / 2.07 | 37% / 53% / 10% | 0.73 [0.60,0.85] | 0.82 [0.71,0.91] | 0.40 [0.27,0.54] |
| pooled | 3.19 / 3.24 / 3.02 | 3.16 / 3.39 / 3.21 | 2.18 / 2.28 / 2.08 | 30% / 37% / 3% | 0.75 [0.62,0.87] | 0.84 [0.73,0.93] | 0.46 [0.31,0.60] |

- **Clean units (≥3 of 4 raters ≥4):** TGA `33%`, ICA `43%`, rotated `7%` (≥2 raters ≥4: TGA `33%`, ICA `47%`, rotated `10%`).
- **Pooled TGA vs. ICA by side:** keys AUC `0.51`, queries AUC `0.46`.

## olmo-hybrid-7b: 32 TGA, 32 ICA, 32 rotated

| rater | TGA k / q / ov | ICA k / q / ov | Rot k / q / ov | ≥4 ov (TGA / ICA / Rot) | AUC TGA>Rot | AUC ICA>Rot | AUC TGA>ICA |
|---|---|---|---|---|---|---|---|
| codex-luna | 2.72 / 3.25 / 2.72 | 3.22 / 3.09 / 3.03 | 2.72 / 2.88 / 2.66 | 16% / 41% / 22% | 0.53 [0.39,0.66] | 0.58 [0.45,0.71] | 0.44 [0.30,0.58] |
| codex-terra | 2.28 / 3.25 / 2.56 | 3.03 / 3.19 / 2.84 | 2.34 / 2.69 / 2.19 | 25% / 34% / 12% | 0.58 [0.45,0.71] | 0.62 [0.49,0.76] | 0.45 [0.31,0.59] |
| gemini-flash | 2.22 / 2.97 / 2.59 | 2.97 / 3.00 / 2.91 | 2.22 / 2.50 / 2.31 | 22% / 41% / 19% | 0.55 [0.41,0.69] | 0.62 [0.48,0.75] | 0.43 [0.30,0.57] |
| gemini-neon | 2.53 / 3.12 / 2.78 | 3.38 / 3.34 / 3.25 | 2.50 / 2.78 / 2.56 | 28% / 47% / 25% | 0.54 [0.40,0.67] | 0.65 [0.52,0.78] | 0.40 [0.26,0.54] |
| pooled | 2.44 / 3.15 / 2.66 | 3.15 / 3.16 / 3.01 | 2.45 / 2.71 / 2.43 | 16% / 38% / 9% | 0.56 [0.43,0.70] | 0.63 [0.49,0.76] | 0.43 [0.29,0.58] |

- **Clean units (≥3 of 4 raters ≥4):** TGA `19%`, ICA `41%`, rotated `16%` (≥2 raters ≥4: TGA `25%`, ICA `41%`, rotated `22%`).
- **Pooled TGA vs. ICA by side:** keys AUC `0.35`, queries AUC `0.50`.

## qwen3.5-2b: 30 TGA, 30 ICA, 30 rotated

| rater | TGA k / q / ov | ICA k / q / ov | Rot k / q / ov | ≥4 ov (TGA / ICA / Rot) | AUC TGA>Rot | AUC ICA>Rot | AUC TGA>ICA |
|---|---|---|---|---|---|---|---|
| codex-luna | 3.17 / 3.57 / 3.13 | 3.60 / 3.43 / 3.40 | 2.90 / 2.97 / 2.73 | 40% / 53% / 23% | 0.59 [0.44,0.72] | 0.64 [0.50,0.77] | 0.45 [0.31,0.59] |
| codex-terra | 3.00 / 3.53 / 3.13 | 3.57 / 3.43 / 3.40 | 2.50 / 2.77 / 2.47 | 47% / 57% / 20% | 0.62 [0.48,0.76] | 0.66 [0.52,0.79] | 0.45 [0.31,0.59] |
| gemini-flash | 3.00 / 3.27 / 3.17 | 3.27 / 3.23 / 3.17 | 2.07 / 2.50 / 2.17 | 50% / 53% / 17% | 0.71 [0.56,0.83] | 0.68 [0.55,0.81] | 0.49 [0.35,0.63] |
| gemini-neon | 3.30 / 3.27 / 3.30 | 3.60 / 3.50 / 3.50 | 2.50 / 3.07 / 2.70 | 60% / 60% / 27% | 0.62 [0.48,0.77] | 0.66 [0.52,0.79] | 0.45 [0.30,0.59] |
| pooled | 3.12 / 3.41 / 3.18 | 3.51 / 3.40 / 3.37 | 2.49 / 2.83 / 2.52 | 33% / 43% / 17% | 0.65 [0.50,0.79] | 0.65 [0.51,0.79] | 0.45 [0.31,0.60] |

- **Clean units (≥3 of 4 raters ≥4):** TGA `47%`, ICA `53%`, rotated `20%` (≥2 raters ≥4: TGA `53%`, ICA `60%`, rotated `23%`).
- **Pooled TGA vs. ICA by side:** keys AUC `0.41`, queries AUC `0.49`.

## pooled: 92 TGA, 92 ICA, 92 rotated

| rater | TGA k / q / ov | ICA k / q / ov | Rot k / q / ov | ≥4 ov (TGA / ICA / Rot) | AUC TGA>Rot | AUC ICA>Rot | AUC TGA>ICA |
|---|---|---|---|---|---|---|---|
| codex-luna | 3.05 / 3.39 / 2.98 | 3.38 / 3.37 / 3.21 | 2.68 / 2.75 / 2.55 | 30% / 46% / 18% | 0.61 [0.54,0.69] | 0.65 [0.58,0.73] | 0.45 [0.37,0.53] |
| codex-terra | 2.79 / 3.33 / 2.89 | 3.25 / 3.29 / 3.10 | 2.36 / 2.62 / 2.23 | 35% / 46% / 14% | 0.63 [0.55,0.71] | 0.67 [0.59,0.74] | 0.46 [0.38,0.55] |
| gemini-flash | 2.74 / 3.14 / 2.89 | 3.04 / 3.11 / 3.04 | 2.08 / 2.34 / 2.14 | 35% / 45% / 14% | 0.66 [0.58,0.74] | 0.69 [0.62,0.77] | 0.47 [0.38,0.55] |
| gemini-neon | 3.03 / 3.20 / 3.04 | 3.40 / 3.48 / 3.41 | 2.38 / 2.73 / 2.45 | 41% / 53% / 21% | 0.63 [0.54,0.70] | 0.70 [0.63,0.78] | 0.42 [0.34,0.50] |
| pooled | 2.90 / 3.26 / 2.95 | 3.27 / 3.31 / 3.19 | 2.38 / 2.61 / 2.34 | 26% / 39% / 10% | 0.65 [0.57,0.73] | 0.70 [0.62,0.77] | 0.45 [0.36,0.53] |

- **Clean units (≥3 of 4 raters ≥4):** TGA `33%`, ICA `46%`, rotated `14%` (≥2 raters ≥4: TGA `37%`, ICA `49%`, rotated `18%`).
- **Pooled TGA vs. ICA by side:** keys AUC `0.42`, queries AUC `0.49`.

## Rater agreement (Spearman on overall)

- `codex-luna` ~ `codex-terra`: 0.77 (n=276)
- `codex-luna` ~ `gemini-flash`: 0.78 (n=276)
- `codex-luna` ~ `gemini-neon`: 0.75 (n=276)
- `codex-terra` ~ `gemini-flash`: 0.81 (n=276)
- `codex-terra` ~ `gemini-neon`: 0.77 (n=276)
- `gemini-flash` ~ `gemini-neon`: 0.90 (n=276)

## Pooled overall by layer (TGA / ICA / rotated)

- `olmicro-810m-base` L4: 3.67 / 3.30 / 2.50
- `olmicro-810m-base` L9: 2.65 / 3.35 / 1.82
- `olmicro-810m-base` L14: 2.75 / 2.98 / 1.90
- `olmo-hybrid-7b` L3: 2.50 / 4.19 / 2.75
- `olmo-hybrid-7b` L7: 4.38 / 2.50 / 2.94
- `olmo-hybrid-7b` L11: 2.88 / 3.62 / 1.56
- `olmo-hybrid-7b` L15: 1.88 / 1.88 / 1.44
- `olmo-hybrid-7b` L19: 2.12 / 2.62 / 2.19
- `olmo-hybrid-7b` L23: 2.94 / 3.06 / 2.94
- `olmo-hybrid-7b` L27: 2.38 / 2.81 / 2.50
- `olmo-hybrid-7b` L31: 2.25 / 3.38 / 3.12
- `qwen3.5-2b` L3: 4.40 / 4.55 / 1.85
- `qwen3.5-2b` L7: 3.20 / 2.85 / 2.85
- `qwen3.5-2b` L11: 2.60 / 2.55 / 2.35
- `qwen3.5-2b` L15: 2.25 / 2.55 / 3.20
- `qwen3.5-2b` L19: 2.65 / 2.85 / 2.65
- `qwen3.5-2b` L23: 4.00 / 4.85 / 2.20

## Correlation of pooled overall with unit properties (Spearman)

- `tga` (n=92): work_share +0.33, best_head_share -0.03, r2_k +0.54, r2_q +0.59
- `ica` (n=92): work_share -0.00, best_head_share +0.06, r2_k +0.63, r2_q +0.50
- `rotated` (n=92): work_share -0.39, best_head_share -0.07, r2_k +0.09, r2_q +0.14

## Top-rated `tga` units

- `b4c59` olmicro-810m-base L4 kv0 c82 (tga, work 0.010), pooled 5.00 (k 5.00 / q 5.00): codex-luna 5: Speech, reporting, and attributed statements. | codex-terra 5: speech, reporting, and written utterances | gemini-flash 5: Keys and attends to speech, statements, utterances, and communication verbs across contexts | gemini-neon 5: Speech and reporting verbs attending to current or earlier verbal communication mentions
- `8wmwm` olmicro-810m-base L4 kv4 c18 (tga, work 0.008), pooled 5.00 (k 5.00 / q 5.00): codex-luna 5: Tokens beginning with u; queries attend back to the same token | codex-terra 5: u/U-initial token self-matching | gemini-flash 5: Self-attention channel specifically matching tokens that start with the letter u or U. | gemini-neon 5: self-attention on tokens starting with the letter u or U
- `ur7vf` olmo-hybrid-7b L7 kv23 c28 (tga, work 0.009), pooled 5.00 (k 5.00 / q 5.00): codex-luna 5: Keys country names and attends from country mentions to the same or another country. | codex-terra 5: country and place-name recurrence | gemini-flash 5: countries and nations: fires on country terms and links mentions to earlier mentions of the country | gemini-neon 5: matches country names and 'country/countries' to earlier mentions of the same country
- `8qz2n` qwen3.5-2b L3 kv1 c241 (tga, work 0.003), pooled 5.00 (k 5.00 / q 5.00): codex-luna 5: Comparatives and terms for change or difference. | codex-terra 5: comparative, difference, and change vocabulary | gemini-flash 5: Comparison, degree, increase, and difference words ('more', 'than', 'higher', 'different'), mostly self-attending | gemini-neon 5: Self-attends on comparative, difference, and change words ("different", "more", "less", "higher", "increasing", "than").
- `np5p3` qwen3.5-2b L23 kv0 c220 (tga, work 0.004), pooled 5.00 (k 4.75 / q 5.00): codex-luna 5: Keys T-initial subword tokens and attends back to the same token. | codex-terra 5: tokens beginning with T or t | gemini-flash 5: self-attention on tokens starting with the letter 'T' or 't' | gemini-neon 5: Self-attends (0 back) on tokens beginning with the letter T/t
- `xfjsv` olmicro-810m-base L4 kv5 c93 (tga, work 0.006), pooled 4.75 (k 4.25 / q 4.75): codex-luna 4: Tracks paired, contrasting, or coordinated items, often attending to the other member. | codex-terra 5: paired alternatives and comparative relations | gemini-flash 5: Pair/duality words (both, two, either) attending back to earlier paired items or contrasts | gemini-neon 5: Attends from dual referents (both, either, two) back to earlier paired or contrasted items

## Top-rated `ica` units

- `hq8u4` olmicro-810m-base L4 kv4 c123 (ica, work 0.007), pooled 5.00 (k 5.00 / q 5.00): codex-luna 5: Keys on “You/you” and links query occurrences to the preceding pronoun | codex-terra 5: second-person you self-attention | gemini-flash 5: Second-person pronoun 'You' self-attention and coreference | gemini-neon 5: Second-person pronoun "You" self-attending and linking to earlier sentence-initial "You"
- `vyxaf` olmo-hybrid-7b L3 kv24 c21 (ica, work 0.004), pooled 5.00 (k 5.00 / q 5.00): codex-luna 5: Paragraph and section breaks attend to the preceding heading | codex-terra 5: double-newline transitions after headings or questions | gemini-flash 5: paragraph breaks attending back to preceding heading and section-break double newlines | gemini-neon 5: Paragraph breaks attending back to the double-newline ending the section heading or title
- `xvxd2` olmo-hybrid-7b L3 kv15 c56 (ica, work 0.004), pooled 5.00 (k 5.00 / q 5.00): codex-luna 5: Keys and queries track past-tense auxiliaries, especially was and were. | codex-terra 5: past copula and auxiliary recurrence | gemini-flash 5: past-tense copula/auxiliary (was/were): fires on was/were and links to earlier was/were | gemini-neon 5: matches past-tense 'was'/'were' to earlier 'was'/'were' occurrences
- `vxxge` olmo-hybrid-7b L11 kv21 c116 (ica, work 0.010), pooled 5.00 (k 5.00 / q 5.00): codex-luna 5: Nonbreaking spaces and spacing boundaries | codex-terra 5: non-breaking-space self-matching | gemini-flash 5: Self-attention on non-breaking spaces (\xa0) | gemini-neon 5: Non-breaking space (U+00A0) self-attention
- `rm8v4` olmo-hybrid-7b L19 kv8 c120 (ica, work 0.005), pooled 5.00 (k 5.00 / q 5.00): codex-luna 5: Keys geographic places; queries often coordinate another place and attend to the preceding location. | codex-terra 5: geographic places and location-list continuation | gemini-flash 5: geographic places: keys mark locations, queries at conjunctions/commas attend to the preceding place | gemini-neon 5: keys geographic locations; queried at following conjunctions or commas to continue lists of places
- `vzp2m` qwen3.5-2b L3 kv1 c158 (ica, work 0.003), pooled 5.00 (k 5.00 / q 5.00): codex-luna 5: Tracks “first” and retrieves earlier first or ordinal mentions. | codex-terra 5: first and ordinal-temporal reference | gemini-flash 5: attends from 'first' (and sequence/ordinal words) to 'first' (self or earlier occurrence) | gemini-neon 5: Matches 'first' (and ordinal/start words) to itself or earlier occurrences of 'first' in context

## Top-rated `rotated` units

- `6a47v` qwen3.5-2b L7 kv1 c10 (rotated, work 0.003), pooled 4.75 (k 4.50 / q 4.75): codex-luna 5: U.S. references, linking mentions of the United States and USA. | codex-terra 5: US and United States references | gemini-flash 4: Keys US mentions and on US/U.S. queries attends back to earlier US/USA/United States mentions. | gemini-neon 5: links mentions of the United States (US, U.S.) back to earlier mentions (US, USA, United States)
- `td2ph` olmo-hybrid-7b L31 kv10 c18 (rotated, work 0.001), pooled 4.50 (k 4.50 / q 4.75): codex-luna 5: Keys and queries fire on “the”; queries attend to that immediately preceding token. | codex-terra 5: self-attention on definite article the | gemini-flash 4: self-attends to 'the' at current position, especially following prepositions | gemini-neon 4: Self-attention on the definite article 'the', typically after prepositions before a specific noun or event
- `m9mda` qwen3.5-2b L15 kv1 c68 (rotated, work 0.003), pooled 4.50 (k 3.50 / q 4.50): codex-luna 4: Links split proper names and technical identifiers | codex-terra 5: repeated names and technical-token continuations | gemini-flash 4: induction channel for repeated multi-token proper names and model identifiers | gemini-neon 5: Induction channel copying continuation subwords of repeated multi-token proper names and codes
- `635w4` qwen3.5-2b L19 kv1 c144 (rotated, work 0.005), pooled 4.50 (k 4.50 / q 4.25): codex-luna 4: Tracks digits in numbers and dates, often retrieving earlier numeric fragments. | codex-terra 5: digits in numbers and year-like numerals | gemini-flash 4: tracks multi-digit numbers, years, and page numbers, linking later numbers back to earlier ones | gemini-neon 5: Keys digits in multi-digit numbers and attends from new numbers or years back to earlier numbers' digits
- `wcjws` olmicro-810m-base L4 kv0 c127 (rotated, work 0.006), pooled 4.00 (k 4.00 / q 4.00): codex-luna 4: Marks categories, contrasts, and divided types, often attending to a related term. | codex-terra 4: contrasts, type variants, and replacements | gemini-flash 4: Types, halves, variants, and dual or contrasting parts across keys and queries | gemini-neon 4: Links halves, dualities, types, and variants back to earlier mentions of related forms
- `q2r8r` olmo-hybrid-7b L27 kv26 c8 (rotated, work 0.001), pooled 4.00 (k 3.75 / q 4.00): codex-luna 4: Document and section formatting, especially headings and paragraph breaks | codex-terra 4: document heading and section-break boundary matcher | gemini-flash 4: Links titles, headers, and line breaks to preceding heading/section newlines | gemini-neon 4: Document titles, headings, bylines, and structured line breaks attending to nearby title or section breaks
