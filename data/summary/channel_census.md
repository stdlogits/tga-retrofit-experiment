# Channel census: does ICA or TGA use every channel, and which channels are junk?

`analysis/channel_census/`. Olmicro-810M-base (3 NoPE attention layers, 8 KV heads of 128, `G = 2`) and Qwen3.5-2B
(6 attention layers, 2 KV heads of 256 with RoPE on the first 64 dims, `G = 4`); Olmo-Hybrid-7B appears only through
the blind ratings. Four bases: the teacher's native coordinates (post `k_norm`), a Haar rotation, the Stage 1 ICA (all
three on the unmodified teacher, its RoPE and attention included), and canonical TGA (`tga_unpinq_posqg_s4000_ref2k`,
`tga_canon_ica_s2k`, in the retrofit's own q, k and attention). 16 held-out documents (odd calibration docs), the
teacher's cached layer inputs for every basis (so TGA is measured locally, one layer swapped in).

## What is measured per channel

For a basis with coordinates `a` and directions `v` (`k_s − μ = Σ_c a_{s,c} v_c`), the channel's exact logit term is
`L_c[t,s] = scale · (q_t · RoPE_s(v_c)) · (a_{s,c} − m_c)` with `m_c` its mean, which the logits contain exactly
(under RoPE too; under NoPE `m_c` is softmax-invariant). From it:

- **work**: mean `|Σ_s A_ts L_c[t,s] − mean_{s≤t} L_c[t,s]|`, the blind check's logit work made exact under RoPE;
- **single ablation**: attention KL when `L_c` is removed (the channel mean-ablated);
- **keep-top-n**: attention KL when every channel outside the top `n` by work is ablated at once, also with the kept
  channels' term rescaled by the best of nine temperatures (to tell information from sharpness);
- **sink / self share**: the share of the channel's per-key work that lands on key position 0 / on `s = t`;
- **kurtosis** of `a_c` over held-out keys, and for ICA **split-half stability**: the channel's best `|corr|` with any
  channel of an ICA refitted on other documents, scored on documents neither fit saw (a second Haar rotation is the
  null).

## Results

| | Olmicro native | rotated | ICA | TGA | Qwen native | rotated | ICA | TGA |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| null / dead channels | 0% | 0% | 2% | 1% | 0% | 0% | 1% | 0% |
| workless (< 0.1 × uniform share) | 3% | 0% | 0% | 0% | 1% | 0% | 0% | 0% |
| channels for 50% / 90% of work (median head) | 29 / 98 | 48 / 109 | 42 / 104 | 42 / 104 | 56 / 194 | 100 / 218 | 82 / 205 | 89 / 212 |
| work PR over the corpus | 61 | 115 | 102 | 99 | 116 | 234 | 193 | 212 |
| attention KL keeping the top ¾ by work | .10 | .20 | .20 | .15 | .06 | .19 | .18 | .16 |
| channels needed for KL ≤ .01 | all | all | all | all | 240 | all | all | all |
| sink share > .5 | 1% | 2% | 4% | 0% | 0% | 0% | 2% | 0% |
| kurtosis < 1 | 99% | 100% | 54% | 3% | 99% | 100% | 36% | 3% |

The retrofit's own local attention KL (teacher vs TGA) is .057 (Olmicro) and .067 (Qwen3.5-2B), median over heads.

1. **No basis leaves channels dead.** ICA's only dead channels are the covariance null space (1–2% here; ~32% on
   Olmo-Hybrid-7B, whose cards were sampled from live channels). TGA turns nothing off: key pass rates sit at
   .41–.59 (5th–95th percentile; the pin centres them), query pass rates at .36–.97, no `q_gain` below .2. The TGA
   channels that started in ICA's null space carry 0.76–0.99× a channel's mean work, with ordinary sink and self
   shares; nothing in this census marks them as sinks.
2. **The attention uses nearly every channel, in every basis.** 90% of the summed work takes 104 of 128 channels in
   Olmicro and 205–212 of 256 in Qwen3.5-2B for ICA and TGA. Dropping the bottom quarter by work costs .15–.20 nats of
   attention KL, 2–3× the whole retrofit's error, and the best temperature recovers almost none of it, so the
   low-work channels carry information, not just sharpness. The README's work PR (23–25 of 128, 45–51 of 256) is per
   query: each attention decision rides on about a fifth of the channels, but different decisions use different
   ones, and over the corpus every channel works.
3. **ICA doesn't concentrate the work; the native basis does.** ICA's work is about as spread as a random rotation's
   (Qwen3.5-2B: 205 vs 218 channels for 90%), while the native coordinates are the most compact in both models
   (*speculation:* `k_norm`'s per-channel gains, which make a few native channels large, not meaningful: native
   channels are near-Gaussian).
4. **ICA's junk is its near-Gaussian half.** 54% of Olmicro's and 36% of Qwen3.5-2B's live ICA channels have
   kurtosis below 1 (by layer 13–63%: most in Qwen3.5-2B's middle layers and Olmicro's last). Stability tracks kurtosis (r = .81, .85): median stability
   .40 and .45, 7–10% of channels at ≥ .9, 53–61% below .5 where two Haar rotations sit (median .35–.36). The
   unstable, near-Gaussian channels carry 36–46% of the work. In the uniform blind sample, ICA channels with kurtosis
   ≥ 1 read clean 73–93% of the time (junk 7%), those below 1 like rotated units (junk 53%, clean 13%); the 18
   junk-rated ICA units have median kurtosis 0.3 and stability .27.
5. **Part of that is the fit's sample size.** Two ICAs fitted on disjoint sets of 64 documents, against two on 240–256:

   | head | 64 docs: median / ≥ .9 / < .5 | 240–256 docs: median / ≥ .9 / < .5 |
   |---|---|---|
   | Olmicro L4 kv6 | .66 / 23% / 37% | .83 / 38% / 18% |
   | Olmicro L9 kv1 | .59 / 10% / 44% | .80 / 32% / 20% |
   | Olmicro L14 kv3 | .34 / 0% / 71% | .47 / 11% / 55% |
   | Qwen3.5-2B L11 kv1 | .27 / 1% / 79% | .48 / 6% / 51% |
   | Qwen3.5-2B L23 kv0 | .71 / 25% / 38% | .87 / 43% / 23% |

   With four times the data, Olmicro L4 and L9 and Qwen3.5-2B L23 become mostly identifiable (61–66% of channels
   ≥ .7); Olmicro L14 and Qwen3.5-2B L11, the layers with the most near-Gaussian channels (63%, 60%), stay half
   unidentifiable. Stage 1 fits on 64 documents, so its basis is undertrained except where the keys really are
   near-Gaussian.
6. **TGA doesn't repair an arbitrary start; it inherits it.** Its channels are non-Gaussian by construction (97% with
   kurtosis ≥ 1: SiLU makes every channel one-sided), so kurtosis no longer marks junk. Blind-rated TGA units grown from
   an ICA channel with stability < .5 read clean 32% of the time (junk 38%), from .5–.9 47%, from ≥ .9 80% (n = 40, 15,
   5). TGA's junk sits in its low-work channels (junk 50% in the bottom two work terciles, 10% in the top), and §7.2's
   cross-basis alignment (median `max |corr|` .47–.60 at equal KL) says the objective doesn't choose the units: the
   start does.
7. **A few channels specialize in the sink.** TGA's sink share has median .02, 99th percentile .28–.38, and a handful
   of channels above .7 (Olmicro L9 kv2/kv6, Qwen3.5-2B L11/L15).

## The query side under grouped attention

`query_side.py`: each key channel c of the key-fitted ICA is read by the dual query coordinate c of every query head in
its group (G = 2 Olmicro, 4 Qwen3.5-2B). Per channel, over 16 held-out documents:

| | Olmicro-810M | Qwen3.5-2B |
|---|---:|---:|
| query coordinate c across heads sharing the key: median token-wise \|corr\| (> .8 / < .3) | .71 (29% / 7%) | .71 (30% / 1%) |
| top head's share of the channel's work: median (uniform) | .58 (.50) | .34 (.25) |
| channels one head dominates (share > .8) | 5% | 0% |
| corr(key kurtosis, mean query kurtosis) over channels | +.59 | +.52 |
| channels with key kurtosis ≥ 1 but every query head's < 1 | 30% | 37% |

A key channel is one object read by G related but different query channels, and the work splits across them; which
channels are identifiable differs by side. In the blind ratings (primary head only), the two sides of a unit mostly
read alike: one rater pair's key score against the other pair's query score correlates .72–.78 for ICA, .65–.70 for TGA
and .38–.43 for rotated units, against .90–.94 for one side across the pairs; 1–5% of units read clean on one side and
junk on the other.

## Why a channel's two sides read alike

Nothing in a channel forces its key read and its query read to agree: under NoPE (and at lag 0 under RoPE) the logit is
`xₜᵀ B xₛ` with `B = W_qᵀ W_k`, and channel c contributes `(u_c·xₜ)(v_c·xₛ)` with unrelated rows u_c, v_c. They agree when
the head's form is symmetric and positive, a similarity search ("attend to positions like me"): then B's eigenbasis has
u_c = v_c, and in any dual basis (keys by W, queries by W⁻ᵀ) a query coordinate at a position is a positive-definite
congruence of the key coordinates there, so each channel's two sides correlate positively.

`like_matches_like.py`, the form in the whitened attention input (median over heads; chance scrambles the pairing):

| | Olmicro-810M | Qwen3.5-2B | Qwen3-1.7B-Base (dense, `dense_form.py`) |
|---|---:|---:|---:|
| symmetric share ‖sym B‖²/‖B‖² (chance) | .80 (.51) | .75 (.50) | .66 (.51) |
| positive share of the symmetric part (chance) | .79 (.50) | .72 (.50) | .67 (.50) |

Per channel, the token-wise correlation of query coordinate c with key coordinate c at the same position, median over
channels and heads (share > .5), and of their tuning curves over token types:

| basis | Olmicro token | tuning | Qwen3.5-2B token | tuning |
|---|---:|---:|---:|---:|
| native | +.50 (51%) | +.44 | +.30 (25%) | +.23 |
| rotated | +.50 (51%) | +.44 | +.35 (20%) | +.29 |
| ICA | +.41 (34%) | +.38 | +.26 (9%) | +.22 |
| TGA | +.61 (61%) | +.59 | +.44 (44%) | +.42 |

A rotation keeps the alignment (it is the head's), ICA's non-orthogonal unmixing loses some, TGA's training gains some.
Over the blind units, a channel whose sides tune alike has closer key and query ratings (Spearman with the rating gap
−.28 ICA, −.43 TGA, −.17 rotated).

`pairs.py`: over heads, symmetry ranks with the attention a query puts on earlier repeats of its own token (off the
sink and itself; Spearman +.76 Olmicro, +.86 Qwen3.5-2B). By eye, the most symmetric heads are duplicate-token and
same-entity heads (Olmicro L4 h8, sym .91: *Archambault* → the earlier *Archambault*, *Second,* → *First,*; it also
puts .86 on itself), and the least symmetric are induction heads (Olmicro L9 h12, sym .62: *or the* → *time*, the
token after the earlier *the*; *Ty Dolla $* → *ign*; Qwen3.5-2B L15 h7 and L11 h1 the same), whose query reads the
current token and whose key reads the token before it, so their sides read differently.

## By eye

- In almost every channel, ICA and TGA alike, the largest single query events go to the document's first token: that
  key is an outlier in every coordinate. A card that ranks events by work without excluding position 0 reads every
  channel as "attends to the document start"; the sink shares above say it is a small part of most channels' work.
- Stability and legibility come apart one channel at a time. Olmicro ICA L4 kv6 c62 (stability .96, kurtosis 12.6) reads
  as a mix on its keys (*gyno*, *in*, a comma, a paragraph break); ICA c22 and L9 kv1 c90 (stability ~.3, near-Gaussian)
  read as separators inside numbers and lists; the TGA units grown from them read as *have / has / had*, punctuation
  and *a / the*. Qwen3.5-2B's least stable head (L11 kv1): ICA c244 (top work, kurtosis 8) keys dates and timestamps,
  c60 (stability .88) personal pronouns, TGA c117 (top work) loosely *'s / be / to*, TGA c121 (a random draw) nothing
  clear. The census's rates hold over the sample; single channels can go either way.

## Limits

- Two models; Olmo-Hybrid-7B only through ratings. 16 documents for the census, 64 / 256 for the fits.
- TGA is measured locally (teacher inputs), not in the retrofitted model end to end.
- Mean ablation under RoPE keeps the mean key's positional term; keep-top-n ranks by work, a first-order order.
- The blind joins rest on 60 rated units per basis (two models); rates are ±15 points.
- Stability is best `|corr|` of component activations; it can't tell a channel split in two from one that isn't there.

## Reproducing

```bash
python analysis/channel_census/census.py olmicro-810m-base 16 data/census/olmicro.json
python analysis/channel_census/census.py qwen3.5-2b 16 data/census/qwen.json
python analysis/channel_census/stability.py olmicro-810m-base data/census/stab_olmicro.json
python analysis/channel_census/stability.py qwen3.5-2b data/census/stab_qwen.json
python analysis/channel_census/stab_n.py olmicro-810m-base 4:6 9:1 14:3
python analysis/channel_census/legibility.py . data/census/blind_rows.json
python analysis/channel_census/analyze.py && python analysis/channel_census/join.py
python analysis/channel_census/contexts.py olmicro-810m-base ica 4:6:62
python analysis/channel_census/query_side.py qwen3.5-2b
python analysis/channel_census/like_matches_like.py qwen3.5-2b && python analysis/channel_census/pairs.py qwen3.5-2b
python analysis/channel_census/dense_form.py Qwen/Qwen3-1.7B-Base
```

The census takes 40–90 s a model on Apple-silicon MPS; each refit pair in `stab_n.py` takes about a minute on CPU.
