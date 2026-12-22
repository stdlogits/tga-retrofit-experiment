# Pole-split TGA on allenai/olmicro-810m-base

32 held-out documents, 512 tokens.

## Fidelity

| run | init layer KL | final layer KL (frozen) | e2e KL | e2e Δloss |
|---|---:|---:|---:|---:|
| `split_silu_s4000_ref2k` | 0.6669 | 0.0049 | 0.0005 | +0.0004 |
| `split_relu_s4000_ref2k` | 0.6669 | 0.0053 | 0.0005 | +0.0005 |
| `tga_rerun_s4000_ref2k` | 0.8747 | 0.0600 | 0.0042 | +0.0038 |

## Where the work goes

Share of |work| by pole pairing, and the pairing's signed work (positive: it moves attention the way the score's sign says, toward keys whose pole is up for `++`/`−−`, away from them for `+−`/`−+`).

| run | layer | ++ | +− | −+ | −− | signed ++ / +− / −+ / −− |
|---|---|---:|---:|---:|---:|---|
| `split_silu_s4000_ref2k` | L4 | 0.332 | 0.202 | 0.207 | 0.259 | +0.24 / +0.14 / +0.14 / +0.16 |
| `split_silu_s4000_ref2k` | L9 | 0.323 | 0.213 | 0.212 | 0.252 | +0.22 / +0.14 / +0.14 / +0.15 |
| `split_silu_s4000_ref2k` | L14 | 0.319 | 0.199 | 0.209 | 0.274 | +0.23 / +0.14 / +0.15 / +0.18 |
| `split_relu_s4000_ref2k` | L4 | 0.359 | 0.180 | 0.170 | 0.290 | +0.24 / +0.13 / +0.12 / +0.17 |
| `split_relu_s4000_ref2k` | L9 | 0.358 | 0.189 | 0.162 | 0.291 | +0.23 / +0.14 / +0.12 / +0.16 |
| `split_relu_s4000_ref2k` | L14 | 0.345 | 0.167 | 0.179 | 0.309 | +0.25 / +0.13 / +0.13 / +0.19 |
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
| `split_relu_s4000_ref2k` | L4 | q | 0.999 (0.991) | 0.819 | 0.819 | 0.99 | 0.51 / 0.49 | 0.004 | -1.00 |
| `split_relu_s4000_ref2k` | L4 | k | 0.997 (0.989) | 0.811 | 0.811 | 1.00 | 0.49 / 0.51 | 0.008 | -1.00 |
| `split_relu_s4000_ref2k` | L9 | q | 0.999 (0.997) | 0.818 | 0.817 | 0.99 | 0.49 / 0.50 | 0.004 | -1.00 |
| `split_relu_s4000_ref2k` | L9 | k | 0.998 (0.991) | 0.798 | 0.797 | 1.00 | 0.48 / 0.51 | 0.008 | -1.00 |
| `split_relu_s4000_ref2k` | L14 | q | 0.998 (0.958) | 0.773 | 0.772 | 1.00 | 0.47 / 0.53 | 0.006 | -1.00 |
| `split_relu_s4000_ref2k` | L14 | k | 0.996 (0.980) | 0.782 | 0.782 | 1.00 | 0.49 / 0.50 | 0.010 | -1.00 |

## Cards: `split_silu_s4000_ref2k`

Each card shows the split's four pole sides, then `tga_rerun_s4000_ref2k`'s channel of the same index.

### L4 kv1 c105 (query head 3): 0.6% of the layer's work

pairing shares ++ 0.81 · +− 0.10 · −+ 0.08 · −− 0.01; mirror cos q -0.61, k 0.95; co-firing q 0.000, k 0.056; rates q 1.00/0.00, k 0.40/0.61

- **k+**
  - `+5.34`  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary
  - `+5.32`  take to address the problem and to evaluate responses.⟪ The⟫ guide
  - `+5.24`  we could face if emissions continue to grow unchecked.⏎⏎⟪The⟫ effects
  - `+5.09`  delusions of grandeur with lack of insight.⟪ The⟫ patient
  - `+5.08`  as the main source of our country’s food.⟪ The⟫ norm
- **k-**
  - `+2.33` Frame leg set, called GALANT.⏎⏎The GAL⟪ANT⟫ A
  - `+2.31` , some of the most socially impactful disorders - Alzheimer⟪’s⟫ disease
  - `+1.84`  to have a "psychiatric illness" or Alzheimer⟪’s⟫ disease
  - `+1.83`  consist of three petals and three sepals. Lily⟪ flowers⟫ typically
  - `+1.75`  were forced to fall. In order for Guillermo⟪’s⟫ Furniture
- **q+**
  - `+8.04`  coups d'etat in Latin America since ⟪200⟫0
  - `+7.19`  genus Lilium, which is part of the L⟪ili⟫ace
  - `+7.11` opes ranges from 1.1 to 1⟪.⟫3
  - `+7.11`  go through the internet? If its on the same⟪ network⟫ you
  - `+6.95`  School of Hygiene & Tropical Medicine and the University⟪ of⟫ Bern
- **q-**
  - `-0.09` , updated September 29, 2019,⟪ last⟫ accessed
  - `-0.16`  taking over the counter items to boost fertility.⏎⏎   ⟪ So⟫ya
  - `-0.16`  genomic similarity than is reliably provided by single-enzyme⟪ PF⟫GE
  - `-0.18`  Oct / Nov 2009⏎⏎Pin It⏎⏎⟪FR⟫FI
  - `-0.18` 12 am⏎⏎⏎Track Listing⏎⏎  1.⟪ Go⟫!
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

### L4 kv4 c96 (query head 9): 0.5% of the layer's work

pairing shares ++ 0.74 · +− 0.14 · −+ 0.09 · −− 0.03; mirror cos q 0.70, k 0.99; co-firing q 0.000, k 0.021; rates q 1.00/0.00, k 0.42/0.58

- **k+**
  - `+4.92`  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem
  - `+4.48`  Diseases, 13(3), 520.⏎⏎⟪To⟫ the
  - `+4.47`  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary
  - `+4.37`  manufacturing approach could sell similar products at lower prices.⏎⏎⟪In⟫ addition
  - `+4.36`  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term
- **k-**
  - `+2.49` ?⏎⏎The Realities of Living in a Solar-P⟪owered⟫ Tiny
  - `+2.43`  an infectious reality that is not accidental in “Gab⟪ri⟫elle
  - `+2.26`  individual to individual.⏎⏎The blockage of saliv⟪ary⟫ flow
  - `+2.23` .⏎⏎2. Otona wa Wakatte K⟪uren⟫ai
  - `+2.07`  everyone had their own zoning and ordinances. In St⟪.⟫ Louis
- **q+**
  - `+9.78`  perennials, but most of these are herb⟪aceous⟫,
  - `+9.01`  judgment, headaches, insomnia, fatigue, letharg⟪y⟫,
  - `+8.59` ⏎⏎MOL200 Metabolism: Re⟪actions⟫,
  - `+8.47`  exam, and radiologic imaging. A formal work⟪-up⟫ using
  - `+8.40` 2006, the US Navy conducted exercises involving four⟪ ships⟫ with
- **q-**
  - `-0.21`  the impracticality and expense of better performing technologies⟪.⟫ Sequential
  - `-0.24`  location's subnet & simply allow RDC connections locally⟪.⏎⏎⟫share
  - `-0.24` acen turned 4! I have no idea how⟪ that⟫ is
  - `-0.25`  translation of new proteins, chaperone-mediated folding⟪,⟫ post
  - `-0.25`  can take to address the problem and to evaluate responses⟪.⟫ The
- *canonical k+*
  - `+6.31`  a wood screw could go into and stay put.⏎⏎⟪So⟫ instead
  - `+6.23`  efficiency by consolidating costs as well as manufacturing.⟪ This⟫ option
  - `+6.09`  the middle of people wanting to start a war.⟪ Then⟫ it
  - `+6.06`  and less likely to observe safety precautions. Furthermore,⟪ as⟫ tourists
  - `+5.98`  we tend to learn from our mistakes, and hence⟪,⟫ we
- *canonical q+*
  - `+8.21`  opportunities for, and incidences of, crime.⟪ Indeed⟫,
  - `+8.18`  perceive and assume what we may think is happening.⟪ Therefore⟫,
  - `+7.91`  the society he was born and brought up. Even⟪ then⟫ I
  - `+7.73`  from fleshy bulbs comprised of overlapping scales,⟪ and⟫ some
  - `+7.53` , it's not exactly an insane argument. In⟪ fact⟫,

### L4 kv4 c88 (query head 8): 0.3% of the layer's work

pairing shares ++ 0.07 · +− 0.08 · −+ 0.35 · −− 0.51; mirror cos q 0.70, k 0.99; co-firing q 0.100, k 0.014; rates q 0.11/0.99, k 0.49/0.51

- **k+**
  - `+4.81` A: Yes, but not in metro Boston and⟪ not⟫ in
  - `+4.73`  from side to side to maintain balance and well,⟪ to⟫ be
  - `+4.15`  how I did that. haha So I would say⟪ for⟫ as
  - `+4.06`  to free speech in a social club. And there⟪ is⟫ no
  - `+4.05`  livestock. 5. Fails tohaag⟪and⟫sons
- **k-**
  - `+3.60`  of ดูดวง วัน⟪เ⟫ด
  - `+2.93`  it is not worth it, simply to make a⟪ better⟫ cocktail
  - `+2.90`  like Chuck E. Cheese's is more of a⟪ special⟫ occasion
  - `+2.72`  have seen this when he decided to play king of⟪ the⟫ castle
  - `+2.63`  the best interval prediction that is closest to yesterday's⟪ closing⟫ value
- **q+**
  - `+3.53`  some develop underground stems called stolons. All⟪ l⟫ilies
  - `+3.19`  when fully extended.⏎⏎IKEA funtimes⏎⏎I⟪ l⟫ugged
  - `+3.16`  65K views and 200+ comments.⟪ Tr⟫u
  - `+3.03`  league will transform them into quasi-governmental agencies.⏎⏎⟪And⟫ if
  - `+3.03` , we can get down to why eggs, and⟪ egg⟫ whites
- **q-**
  - `+10.16`  are given another position as the company jocke⟪ys⟫ for
  - `+10.08`  prized by home gardeners for their elegant, show⟪y⟫ flowers
  - `+10.06`  sudden meal-time swelling is followed by a slow decom⟪pression⟫ of
  - `+9.86` ."Disperceptions of unknown cause" is a⟪ better⟫ term
  - `+9.79`  who plays hard and applies themselves," Jednorow⟪icz⟫ notes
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

### L9 kv6 c117 (query head 12): 1.2% of the layer's work

pairing shares ++ 0.72 · +− 0.12 · −+ 0.14 · −− 0.02; mirror cos q 0.92, k 0.97; co-firing q 0.002, k 0.025; rates q 1.00/0.00, k 0.46/0.54

- **k+**
  - `+5.09`  St. Louis. The different counties and incorporated areas⟪ …⟫ everyone
  - `+4.30`  her understood Gandhi such.⏎As for misogyny,⟪ well⟫ it
  - `+4.14`  relationship between her son and the young woman from developing⟪.⏎⏎⏎⟫One
  - `+3.69`  vacation, and less likely to observe safety precautions.⟪ Furthermore⟫,
  - `+3.69`  up the OHL for the next two seasons.⏎⏎⟪(⟫Now
- **k-**
  - `+2.67`  overall draft choice should slide off like water off a⟪ duck⟫'s
  - `+2.62`  time. I had a hard time deciding what to⟪ do⟫ for
  - `+2.54`  pleased to announce the launch of their Indieg⟪ogo⟫ project
  - `+2.52`  cranium could have seen this when he decided to⟪ play⟫ king
  - `+2.47` , the leading science authority for managing the nation’s⟪ marine⟫ fisheries
- **q+**
  - `+7.28`  provide a high level of service, meaning bringing their⟪ food⟫ to
  - `+6.91` als and a whorl of three brightly colored⟪ petals⟫.
  - `+6.90`  wrong time, targeted as an easy mark.⏎ ⟪ •⟫ The
  - `+6.50`  of farmed fish into nearby waterways, where⟪ they⟫ may
  - `+6.47`  recommend everyone read?⏎I can't pick just one⟪.⟫ Anything
- **q-**
  - `+0.58` •Seishun Sonomono (Subculture⟪ edition⟫ only
  - `+0.39`  Dog Lover ♥ Martin⏎    2019-⟪04⟫-
  - `+0.36`  E L O P M E N T + D⟪ E⟫ S
  - `+0.33`  to inspire others to chase their dreams as they chase⟪ their⟫ own
  - `+0.26` 43 pages.⏎Academic literature review⏎  •⟪ Show⟫ author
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

### L9 kv2 c120 (query head 4): 0.9% of the layer's work

pairing shares ++ 0.82 · +− 0.09 · −+ 0.08 · −− 0.01; mirror cos q 0.72, k 0.96; co-firing q 0.006, k 0.024; rates q 1.00/0.01, k 0.52/0.49

- **k+**
  - `+3.74`  one, so it didn't turn me off completely⟪.⟫ There
  - `+3.35`  forefront, I can’t help but enjoy it nonetheless⟪.⟫ 
  - `+2.89` apanee has, huh?)⏎⏎While we're here⟪,⟫ four
  - `+2.89`  party, and everyone knew the start and stop time⟪.⟫ Gr
  - `+2.86` .⏎⏎Now that those details are out of the way⟪,⟫ we
- **k-**
  - `+2.94`  call to do something about it.⏎⏎We expect the⟪ proportion⟫ of
  - `+2.67`  Having a Uranus transit for your Venus an abrupt⟪ love⟫ affair
  - `+2.66`  with Martell TV, we can make our application⟪ data⟫-m
  - `+2.65` copy. Endoscopy is a process whereby the⟪ surgeon⟫ can
  - `+2.64`  their experience as indicating that, with geographically dispersed⟪ isol⟫ates
- **q+**
  - `+5.82` Austin, TX -- (SBWIRE) --⟪ ⟫12
  - `+5.30` 21 Minutes ago!⏎⏎The Fiery Cross Reviews⏎⏎⟪ ⟫ •
  - `+5.20` stack in Kansas City.⏎Photo: Charlie Ried⟪el⟫ (
  - `+5.03` . It turns out that this solar tiny house article⟪ is⟫ probably
  - `+4.86` itsu Ebisu Chuugaku — solarblade @⟪ ⟫6
- **q-**
  - `+0.80`  sets behind a smokestack in Kansas City.⏎⏎The⟪ sun⟫ sets
  - `+0.31`  until there is a result that coincides...then⟪ use⟫ this
  - `+0.19`  Concepts Paper FIN 571 Guillermo Furniture Store Concepts⟪ Paper⟫ Son
  - `+0.16`  this answer⏎⏎Both your outbound firewall/router and the⟪ firewall⟫/router
  - `+0.16`  put it right in front of the users."⏎⏎Mart⟪ell⟫ Brothers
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

### L9 kv0 c4 (query head 0): 0.7% of the layer's work

pairing shares ++ 0.74 · +− 0.11 · −+ 0.13 · −− 0.02; mirror cos q 0.91, k 0.94; co-firing q 0.000, k 0.043; rates q 1.00/0.00, k 0.44/0.58

- **k+**
  - `+4.89`  not even a main character as more as side main⟪).⟫ 
  - `+4.64`  not worth it, simply to make a better cocktail⟪.⏎⏎⟫C
  - `+4.64`  ways to go crazy and be diagnosed as schizophrenic⟪.⟫ A
  - `+4.59`  specificity, thereby avoiding fruitless investigative efforts (1⟪).⟫ However
  - `+4.57`  that Leaf Logo encrusted across his sternum⟪.⟫ The
- **k-**
  - `+2.28` 3⏎⏎Filed under: Shiritsu Ebisu Chu⟪ug⟫aku
  - `+2.15` 2015 Portland, OR⏎⏎Center for Problem-O⟪rient⟫ed
  - `+2.12` วันเดือนปีเก⟪ิ⟫ด
  - `+2.09`  & simply allow RDC connections locally.⏎⏎share¦⟪im⟫prove
  - `+2.06`  5 seconds they would come out and ask if⟪ it⟫ was
- **q+**
  - `+6.36` orl of three sepals and a whor⟪l⟫ of
  - `+5.86`  then kick starts production of FSH (Fol⟪lic⟫le
  - `+5.84`  led to increased opportunities for, and incidences of⟪,⟫ crime
  - `+5.71` , deteriorated hygiene emotional instability, depression, and⟪ del⟫usions
  - `+5.64`  US Navy conducted exercises involving four ships with 60⟪ fighter⟫ planes
- **q-**
  - `-0.13`  know if what I listened to was something from the⟪ other⟫ book
  - `-0.13`  IKEA TV console hack⏎⏎⏎⏎  • IKEA⟪ L⟫ACK
  - `-0.15`  livestock. 5. Fails tohaag⟪and⟫sons
  - `-0.17`  3389 although you can change this.⏎⏎The⟪ other⟫ option
  - `-0.19` , rubbish, refuse and hockey excrement.⏎⏎Le⟪a⟫fl
- *canonical k+*
  - `+6.61`  meringues were also victims. But, it⟪ doesn⟫’t
  - `+5.80`  right it's definitely along this lines.⏎⏎    I⟪'ve⟫ been
  - `+5.31`  that he is causing you to be for someone else⟪.⏎⏎⟫To
  - `+5.14`  himself for greatness and he isn't stopping anytime soon⟪.⟫ "
  - `+4.93`  short (ish) blog post. Also it would⟪ be⟫ very
- *canonical q+*
  - `+3.76`  a whorl of three sepals and a⟪ wh⟫or
  - `+3.66`  sometimes careless—while on vacation. Finally, tourists⟪ are⟫ often
  - `+3.57`  from the league for a racist rant that was surre⟪pt⟫it
  - `+3.49` plus Had) for an hour, totally wearing them⟪ out⟫.
  - `+3.48`  needs. This means keeping their children busy, happy⟪ and⟫ engaged

### L14 kv2 c77 (query head 5): 0.9% of the layer's work

pairing shares ++ 0.69 · +− 0.23 · −+ 0.06 · −− 0.02; mirror cos q 0.68, k 0.99; co-firing q 0.000, k 0.024; rates q 1.00/0.00, k 0.47/0.54

- **k+**
  - `+4.19` by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎
  - `+4.06`  he naturally made a huge move by participating in a⟪ fre⟫estyle
  - `+3.88` teostasis.⏎⏎We are conducting our research ⟪prim⟫arily
  - `+3.81` ization / FRFI 211 Oct / Nov ⟪200⟫9
  - `+3.76` SBWIRE) -- 12/26/⟪201⟫2
- **k-**
  - `+2.49` Reasons to Reconsider Building a Solar-P⟪owered⟫ Tiny
  - `+2.25` , or establish a VPN tunnel into the USA location⟪'s⟫ subnet
  - `+2.20` After the six holes were drilled, I set up⟪ the⟫ desk
  - `+2.14`  a prolonged Saturn transit. Despite having the interpretation from⟪ the⟫ Moon
  - `+2.05`  and Atlanta. The markets were underserved then.⟪ But⟫ starting
- **q+**
  - `+12.78`  hundreds of videos for vets, and put it right⟪ in⟫ front
  - `+12.74` ogenesis in S. cerevisiae. eL⟪IFE⟫.
  - `+12.56`  12:42⏎never heard of the term⟪ "⟫back
  - `+12.39`  Monkey Live and put on an outstanding performance. The⟪ same⟫ weekend
  - `+12.05`  2007;13(3):520.⏎⟪AMA⟫ Johnson
- **q-**
  - `+0.23`  operate from bases in the two countries.⏎⏎Venez⟪uel⟫an
  - `+0.15`  trash, rubbish, refuse and hockey excrement.⏎⏎⟪Le⟫a
  - `+0.05`  proteins and protein complexes, and is extremely well⟪-su⟫ited
  - `+0.02`  back to my office, to do some construction.⏎⏎⟪Att⟫aching
  - `-0.02`  Paper FIN 571 Guillermo Furniture Store Concepts Paper⟪ Son⟫ora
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

### L14 kv1 c23 (query head 3): 0.8% of the layer's work

pairing shares ++ 0.62 · +− 0.22 · −+ 0.09 · −− 0.07; mirror cos q 0.61, k 0.88; co-firing q 0.000, k 0.053; rates q 1.00/0.00, k 0.52/0.50

- **k+**
  - `+3.98`  TX -- (SBWIRE) -- 12⟪/⟫26
  - `+3.93` ⏎⏎⏎Issue link:⏎⏎Contents of this Issue⏎⏎⏎Page⟪ ⟫29
  - `+3.82`  by University at Albany, SUNY⏎Site Menu⟪ �⟫�
  - `+3.78`  6:12 am⏎⏎⏎Track Listing⏎⏎ ⟪ ⟫1
  - `+3.66`  this question⏎⏎9 Answers 9⏎⏎up vote⟪ ⟫2
- **k-**
  - `+2.76`  eggs could lead to serious illness from salmonella.”⟪ The⟫ FDA
  - `+2.68`  he refused to rent apartments to black people, or⟪ the⟫ time
  - `+2.64`  may behave as invasive species and spread disease.” While⟪ the⟫ fear
  - `+2.64`  of Bern, in a statement. So far,⟪ the⟫ average
  - `+2.62`  lot of things that didn't need to be in⟪ the⟫ book
- **q+**
  - `+15.70`  and a little disappointing.⏎⏎  • Melissa ♥ Dog⟪ Lover⟫ ♥
  - `+14.22`  G N • F A L L 2 ⟪0⟫ 
  - `+13.33`  2013⏎⏎Filed under: Shiritsu Eb⟪isu⟫ Chu
  - `+13.15`     As they work in pretty much an identical manner⟪.⏎⟫   
  - `+12.95` cherichia coli Cluster Evaluation. Emerging Infectious⟪ Diseases⟫,
- **q-**
  - `+0.34`  the "thought police." And Popehat's been⟪ ret⟫weet
  - `+0.21` ⏎Careful! You may become the victim of⟪ over⟫fit
  - `+0.21`  such a big deal and that they were forced into⟪ over⟫hyp
  - `+0.07`  sure you have the facts, so you can make⟪ an⟫ informed
  - `+0.01`  or who have a high corn diet or are unable⟪ to⟫ assim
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

### L14 kv3 c72 (query head 7): 0.7% of the layer's work

pairing shares ++ 0.70 · +− 0.20 · −+ 0.08 · −− 0.02; mirror cos q 0.75, k 0.97; co-firing q 0.015, k 0.038; rates q 1.00/0.01, k 0.43/0.59

- **k+**
  - `+3.99`  What sets orchids apart from lilies is their⟪ lab⟫ell
  - `+3.96` ic helix in Brl1 is required for⟪ nuclear⟫ pore
  - `+3.83` Y⏎Site Menu ��⏎⏎Crimes Against⟪ Tour⟫ists
  - `+3.64`  launch of their Indiegogo project for "⟪Mart⟫ell
  - `+3.60`  chills may be present. Pus can be⟪ milk⟫ed
- **k-**
  - `+2.10`  make Sense) lol⏎⏎    And days you take⟪ it⟫ on
  - `+2.07`  you want to remote into.⏎⏎An even less secure⟪ option⟫,
  - `+1.97`  well as did not like the ideas of being acquired⟪ by⟫ a
  - `+1.88`  the day, you could hardly do it now.⟪ But⟫,
  - `+1.87`  have to get approvals from.⏎⏎Q: So where⟪ do⟫ you
- **q+**
  - `+9.20`  review⏎  • Show author(s) (202⟪2⟫).
  - `+8.79`  period 19912018, as the scientists wrote⟪ in⟫ the
  - `+8.02` ."⏎⏎Martell Brothers Studios' Indiegogo project⟪ is⟫ asking
  - `+7.98`  instead, I got six, 3” long⟪,⟫ 
  - `+7.98`  no Cinderella” by a long shot.⏎⏎2⟪.⟫ O
- **q-**
  - `+0.68` ,500 soldiers. The US Fourth Naval Fleet,⟪ disb⟫anded
  - `+0.61`  the pollen.⏎⏎⏎    Orchids may grow from f⟪les⟫hy
  - `+0.53` " or Alzheimer’s disease. Symptoms can include conv⟪uls⟫ions
  - `+0.48`  '13 at 12:14⏎⏎1 Answer⟪ ⟫1
  - `+0.47` -18 hockey team that's headed over to P⟪iest⟫any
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


## Cards: `split_relu_s4000_ref2k`

Each card shows the split's four pole sides, then `tga_rerun_s4000_ref2k`'s channel of the same index.

### L4 kv0 c28 (query head 0): 0.5% of the layer's work

pairing shares ++ 0.78 · +− 0.22 · −+ 0.00 · −− 0.00; mirror cos q 0.06, k 1.00; co-firing q 0.000, k 0.006; rates q 1.00/0.00, k 0.44/0.56

- **k+**
  - `+3.91` 13(3):520. doi:10.⟪320⟫1
  - `+3.83`  – Go! Go! Here We Go! Rock⟪ Lee⟫/O
  - `+3.76`  take to address the problem and to evaluate responses.⟪ The⟫ guide
  - `+3.63`  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,
  - `+3.48`  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new
- **k-**
  - `+2.57` I upvoted this answer, but agree don⟪'t⟫ forward
  - `+2.54`  everyone had their own zoning and ordinances. In St⟪.⟫ Louis
  - `+2.52`  drill, just how vacuous the surface the inside⟪ of⟫ IKE
  - `+2.46` , and is extremely well-suited for biochemical⟪ and⟫ genetic
  - `+2.40`  • First, think about your end goal, what⟪ are⟫ you
- **q+**
  - `+12.70` , and Other Things People Don't Get⏎⏎By⟪ William⟫ Pe
  - `+12.40`  posts will be moved to my tumblr page:⏎⏎Please⟪ follow⟫ me
  - `+12.29`  Diseases, 13(3), 520.⏎⏎⟪To⟫ the
  - `+12.21`  this article as:"Communication and Individual Perception," in⟪ The⟫ Business
  - `+12.17` pages on⏎this wiki⏎Add New Page⏎⏎⟪Ad⟫ blocker
- **q-**
  - `+0.00`  Diana Gabaldon Online⏎⏎⏎⏎Title : The Fi⟪ery⟫ Cross
  - `+0.00`  2006⏎⏎Twenty-Nine Medical Causes of⟪ “⟫Sch
  - `+0.00` ALL 2014⏎⏎⏎Issue link:⏎⏎Contents of⟪ this⟫ Issue
  - `+0.00` geny.onishchenko@uib.no⏎⟪ ⟫ •
  - `+0.00` ⏎⏎Dosage and best time to take?⏎⏎Is⟪ there⟫ a
- *canonical k+*
  - `+6.27` ⏎Last checked : 21 Minutes ago!⏎⏎The⟪ Fi⟫ery
  - `+6.18` a Solar-Powered Tiny House⏎⏎Solar-Powered⟪ Tiny⟫ House
  - `+6.03`  shot.⏎⏎2. Otona wa Wakatte⟪ K⟫uren
  - `+5.92` 13(3):520.⏎AMA Johnson JR.⟪ Es⟫cher
  - `+5.68`  Duct ¦ Endoscopic Salivary Surgery ¦⟪ Sal⟫iv
- *canonical q+*
  - `+9.47` —March 2007⏎⏎⏎Escherichia⟪ coli⟫ Cluster
  - `+8.92` ivary Surgery ¦ Salivary Gland⏎⟪Sal⟫iv
  - `+8.56` ⏎⏎proteome dynamics and control of⟪ prote⟫ost
  - `+8.36` 's do it!' and then it happened". ⟪⏎⏎⟫Two
  - `+8.29`  language, comes up every now and then in forums⟪.⏎⏎⟫I

### L4 kv4 c12 (query head 8): 0.5% of the layer's work

pairing shares ++ 0.00 · +− 0.00 · −+ 0.32 · −− 0.68; mirror cos q 0.30, k 1.00; co-firing q 0.005, k 0.005; rates q 0.01/1.00, k 0.50/0.50

- **k+**
  - `+3.39` leshy bulbs comprised of overlapping scales, and some⟪ develop⟫ underground
  - `+3.03`  team of longer boats that go out for the same⟪ amount⟫ of
  - `+3.00`  places in your lifetime that inhibit your authentic self is⟪ going⟫ to
  - `+2.96` , and dropped in each of the bolts. I⟪ put⟫ a
  - `+2.96`  for the party that every 5 seconds they would⟪ come⟫ out
- **k-**
  - `+3.40`  But they are mourning his loss of "free speech⟪."⏎⏎⏎⟫Yeah
  - `+3.36`  the Sisterhood of the World Bloggers Award by⟪ ⏎⟫Thanks
  - `+3.14`  brand "Tru Society" and their clothing line⟪ "⟫Auf
  - `+3.13` There is an infectious reality that is not accidental in⟪ “⟫Gab
  - `+3.11`  children at the end of school-based athletic games.⟪ "⟫The
- **q+**
  - `+2.06` :⏎⏎Contents of this Issue⏎⏎⏎Page 29 of⟪ ⟫75
  - `+1.40`  dying from accidental drowning (1 in 1,⟪000⟫),
  - `+1.24`  <<⏎⏎Shiritsu Ebisu Chuugaku⟪ –⟫ Go
  - `+1.20`  tends to happen in poorer countries with underdeveloped⟪ infra⟫structures
  - `+1.15` 19-21, 2015 Portland, OR⟪⏎⏎⟫Center
- **q-**
  - `+10.23`  to dissemination of highly similar but nonidentical clones⟪.⏎⏎⟫G
  - `+10.05`  the most vituperative has spelled such an allegation⟪.⏎⟫His
  - `+10.02`  going to mourn Donald Sterling's departure from the NBA⟪.⟫ The
  - `+10.00`  transits does not necessarily assure you the correct prediction⟪.⏎⏎⟫Understanding
  - `+9.99`  network check with your sysadmins about a VPN connection⟪.⏎⏎⟫share
- *canonical k+*
  - `+5.49` oted this answer, but agree don't forward all⟪ R⟫DP
  - `+5.35`  Oct / Nov 2009⏎⏎Pin It⏎⏎⟪FR⟫FI
  - `+5.10`  in pretty much an identical manner.⏎    Just like⟪ Cl⟫omid
  - `+5.10`  flowers to identify lilies and orchids.⏎⏎⏎   ⟪ L⟫ilies
  - `+4.99`  make it all right.⏎⏎Shake some Action –⟪ Fl⟫amin
- *canonical q+*
  - `+1.51`  disease - stem from the proteostasis failure.⟪ ⟫⏎⏎
  - `+1.03`  What sets orchids apart from lilies is their⟪ lab⟫ell
  - `+1.01`  V E L O P M E N T +⟪ D⟫ E
  - `+0.96`  start with the following points:⏎⏎  • Make sure⟪ you⟫ understand
  - `+0.90`  will continue everyday".⏎⏎These two individuals have come together⟪ for⟫ the

### L4 kv1 c15 (query head 2): 0.5% of the layer's work

pairing shares ++ 0.78 · +− 0.22 · −+ 0.00 · −− 0.00; mirror cos q 0.41, k 1.00; co-firing q 0.001, k 0.005; rates q 1.00/0.00, k 0.49/0.51

- **k+**
  - `+4.39`  to build a team that is meant for vintage-era⟪ hockey⟫.
  - `+3.64`  <<⏎⏎Shiritsu Ebisu Chuugaku⟪ –⟫ Go
  - `+3.62`  is to Hilary Duff.⏎⏎The Calgary Kingston⟪ hockey⟫ phen
  - `+3.61` tails⏎⏎Information on the use of egg whites in⟪ cocktail⟫ recipes
  - `+3.48` ’s interest in mind, practice “other-oriented”⟪ speech⟫ and
- **k-**
  - `+3.16`  haven't used this service, so I can't⟪ really⟫ comment
  - `+3.09`  bit breaks through the hard top veneer, it⟪ goes⟫ into
  - `+2.92` 've gone straight into 200mg which would be⟪ the⟫ 
  - `+2.90`  annoying bit of faux-gravitas that has the⟪ added⟫ irrit
  - `+2.75` , or lady’s slipper orchids, have⟪ a⟫ pouch
- **q+**
  - `+15.05` Please enter a legal issue and/or a location⏎⏎⟪Find⟫ a
  - `+14.95` oks 7803⏎    5020 Bergen⟪⏎⏎⟫pro
  - `+14.94` :12 am⏎⏎⏎Track Listing⏎⏎  1⟪.⟫ Go
  - `+14.21`  at Albany, SUNY⏎Site Menu ��⟪⏎⏎⟫Cr
  - `+14.19` 3776_afe945920c_b (1⟪)⏎⏎⟫I
- **q-**
  - `+1.04`  to free speech in a social club. And there⟪ is⟫ no
  - `+0.68`  short (ish) blog post. Also it would⟪ be⟫ very
  - `+0.66`  most identify with?⏎The shy, book nerd character⟪ haha⟫.
  - `+0.58` -5/8” when fully extended.⏎⏎IKE⟪A⟫ fun
  - `+0.42`  on can be cd 1-5 2⟪-⟫6
- *canonical k+*
  - `+5.15`  I said, I initially assumed my tiny⟪ house⟫ would
  - `+5.11`  the gaping wound untouched. A strategic initiative for e⟪-learning⟫ is
  - `+5.03`  from individual to individual.⏎⏎The blockage of sal⟪iv⟫ary
  - `+4.89`  shown in the table below.⏎⏎Causes of Sch⟪izophren⟫ia
  - `+4.79` .⏎⏎CSP Daily News spent some time with c⟪-store⟫ development
- *canonical q+*
  - `+7.02` . It's what we're used to."⏎⏎The⟪ Mart⟫ell
  - `+6.84`  greater disruptive the Uranus transit.⏎⏎Some common manifestations⟪ of⟫ 
  - `+6.71`  inspiration⏎⏎One feature that I really wanted in a⟪ standing⟫ desk
  - `+6.66`  easy enough to live with.⏎⏎⏎Much of this ode⟪ to⟫ the
  - `+6.61`  some develop underground stems called stolons. All⟪ l⟫ilies

### L9 kv6 c117 (query head 12): 1.9% of the layer's work

pairing shares ++ 0.89 · +− 0.11 · −+ 0.00 · −− 0.00; mirror cos q 0.10, k 0.97; co-firing q 0.003, k 0.013; rates q 1.00/0.00, k 0.45/0.55

- **k+**
  - `+4.33`  St. Louis. The different counties and incorporated areas⟪ …⟫ everyone
  - `+3.78`  relationship between her son and the young woman from developing⟪.⏎⏎⏎⟫One
  - `+3.26`  the NBA were a quasi-governmental agency. Wait⟪ ...⏎⏎⟫Are
  - `+3.25`  least one person from Napanee has, huh⟪?)⏎⏎⟫While
  - `+3.24`  hinting at the joys of a Christmas to come⟪?⏎⏎⏎⟫Of
- **k-**
  - `+3.01` ibular gland duct with the rest being in the⟪ par⟫ot
  - `+2.94`  Guillermo’s Furniture Store to thrive due to the⟪ abundant⟫ supply
  - `+2.82` iegogo project for "Martell TV", a⟪ free⟫ mobile
  - `+2.70`  is about Rock Lee (who’s not even a⟪ main⟫ character
  - `+2.66`  are all the rage these days if you are an⟪ avid⟫ fan
- **q+**
  - `+8.33` als and a whorl of three brightly colored⟪ petals⟫.
  - `+8.18`  secure, or establish a VPN tunnel into the USA⟪ location⟫'s
  - `+8.14` .⏎APA Johnson, J. R. (200⟪7⟫).
  - `+8.09`  your model and data used to run back tests over⟪.⟫ Those
  - `+7.56`  work (unless it's Section 7 speech).⟪ There⟫ is
- **q-**
  - `+1.63`  (Less Vocal)⏎  10. Shin•⟪Se⟫ish
  - `+1.13`  3,000) or slipping (1 in⟪ ⟫6
  - `+1.09` 's Section 7 speech). There is no right⟪ to⟫ free
  - `+1.04` stack in Kansas City.⏎⏎The sun sets behind a⟪ smoke⟫stack
  - `+0.79` 43 pages.⏎Academic literature review⏎  •⟪ Show⟫ author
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

### L9 kv6 c58 (query head 13): 1.6% of the layer's work

pairing shares ++ 0.00 · +− 0.00 · −+ 0.08 · −− 0.92; mirror cos q 0.14, k 0.95; co-firing q 0.000, k 0.012; rates q 0.00/1.00, k 0.50/0.50

- **k+**
  - `+3.46`  since hockey is played on ice.⏎  2⟪.⟫ Can
  - `+3.36`  incorporate price intelligence from 1 month ago.⏎ ⟪ •⟫ What
  - `+3.34`  network check with your sysadmins about a VPN connection⟪.⏎⏎⟫share
  - `+3.15` , to pierce from the toop surface all⟪ the⟫ way
  - `+2.93` one of my personal favs), trampoline time⟪,⟫ obstacle
- **k-**
  - `+2.93`  impact they have on the environment.⏎⏎Before I started⟪ building⟫,
  - `+2.92` .3% of the population though most stones are⟪ asympt⟫omatic
  - `+2.88`  of Heat-Related Deaths to Climate Change⏎⏎The⟪ sun⟫ sets
  - `+2.85`  invasive species and spread disease.” While the fear of⟪ eating⟫ wild
  - `+2.85`  inspiration⏎⏎One feature that I really wanted in a⟪ standing⟫ desk
- **q+**
  - `+0.00`  Diana Gabaldon Online⏎⏎⏎⏎Title : The Fi⟪ery⟫ Cross
  - `+0.00`  2006⏎⏎Twenty-Nine Medical Causes of⟪ “⟫Sch
  - `+0.00` ALL 2014⏎⏎⏎Issue link:⏎⏎Contents of⟪ this⟫ Issue
  - `+0.00` geny.onishchenko@uib.no⏎⟪ ⟫ •
  - `+0.00` ⏎⏎Dosage and best time to take?⏎⏎Is⟪ there⟫ a
- **q-**
  - `+10.46`  this article as:"Communication and Individual Perception," in⟪ The⟫ Business
  - `+9.96`  hyacinths, tulips, onions and the⟪ true⟫ l
  - `+9.91`  nonsense. None of the writings on him, even⟪ the⟫ most
  - `+9.75`  poor, you know that IKEA wood is not⟪ actually⟫ wood
  - `+9.63` 3):520. doi:10.3201⟪/e⟫id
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

### L9 kv2 c32 (query head 4): 1.5% of the layer's work

pairing shares ++ 0.00 · +− 0.00 · −+ 0.10 · −− 0.90; mirror cos q 0.08, k 0.96; co-firing q 0.001, k 0.007; rates q 0.00/1.00, k 0.52/0.48

- **k+**
  - `+2.70`  there is no set amount it's trial and error⟪ but⟫ I
  - `+2.68` . Otona wa Wakatte Kurenai⟪⏎⏎⟫As
  - `+2.60`  reading program and a Meathead of the Game award⟪ that⟫'s
  - `+2.59`  forecasting what is going to happen with astrology transits⟪.⟫ If
  - `+2.56` .⏎⏎We couldn't agree more, and rest assured⟪,⟫ as
- **k-**
  - `+2.80` less investigative efforts (1). However, whether the⟪ sub⟫clusters
  - `+2.74`  Here We Go! Rock Lee⏎⏎I’ve reviewed⟪ themes⟫ for
  - `+2.72`  center of the hockey universe. Its more pressure than⟪ Montreal⟫ because
  - `+2.67`  they aren't public agencies, that makes them ...⏎⏎⟪Private⟫ Actors
  - `+2.63`  is asking for $30,000 to cover the⟪ development⟫ of
- **q+**
  - `+1.02`  a smokestack in Kansas City.⏎⏎The sun sets⟪ behind⟫ a
  - `+0.68`  right to free speech in a social club. And⟪ there⟫ is
  - `+0.63`  Vocal)⏎⏎1. Go! Go! Here We⟪ Go⟫!
  - `+0.05`  amazing at making the code behind software, but not⟪ so⟫ great
  - `+0.00`  Diana Gabaldon Online⏎⏎⏎⏎Title : The Fi⟪ery⟫ Cross
- **q-**
  - `+8.51` 041085.⏎APA Johnson, J. R.⟪ (⟫200
  - `+7.97`  do something about climate change or adapt, said Ana⟪ V⟫iced
  - `+7.88` 13 at 12:42⏎never heard of⟪ the⟫ term
  - `+7.69` 44 23⏎  • Visitor Address⏎   ⟪ Th⟫orm
  - `+7.49` !!⏎⏎share¦improve this question⏎⏎9 Answers⟪ ⟫9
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

### L14 kv1 c23 (query head 3): 1.2% of the layer's work

pairing shares ++ 0.80 · +− 0.20 · −+ 0.00 · −− 0.00; mirror cos q 0.16, k 1.00; co-firing q 0.000, k 0.006; rates q 1.00/0.00, k 0.50/0.50

- **k+**
  - `+4.64`  capture is the weekly visit. You have to sat⟪-⟫ is
  - `+4.37`  by University at Albany, SUNY⏎Site Menu⟪ �⟫�
  - `+3.95`  TX -- (SBWIRE) -- 12⟪/⟫26
  - `+3.86`  The Business Professor, updated September 29, ⟪201⟫9
  - `+3.85`  participating in a freestyle session with Ty Dolla⟪ $⟫ign
- **k-**
  - `+2.63`  the song a lot and despite the song having some⟪ of⟫ the
  - `+2.59` 'm by no means saying that living in a solar⟪-powered⟫ tiny
  - `+2.53`  may think is happening. Therefore, as a result⟪,⟫ our
  - `+2.52`  that stuff back in the day, you could hardly⟪ do⟫ it
  - `+2.46`   • What dynamics are you trying to capture?⟪ If⟫ you
- **q+**
  - `+18.14`  and a little disappointing.⏎⏎  • Melissa ♥ Dog⟪ Lover⟫ ♥
  - `+17.47`  tolerant and kid friendly." Indeed, restaurant operators f⟪nd⟫ing
  - `+17.28`  of Hygiene & Tropical Medicine and the University of⟪ Bern⟫,
  - `+16.95`  stolons. All lilies are perenn⟪ials⟫,
  - `+16.78`     As they work in pretty much an identical manner⟪.⏎⟫   
- **q-**
  - `+0.16`  page. I've reposted it below.⏎⏎ ⟪ •⟫ So
  - `+0.00`  Diana Gabaldon Online⏎⏎⏎⏎Title : The Fi⟪ery⟫ Cross
  - `+0.00`  2006⏎⏎Twenty-Nine Medical Causes of⟪ “⟫Sch
  - `+0.00` ALL 2014⏎⏎⏎Issue link:⏎⏎Contents of⟪ this⟫ Issue
  - `+0.00` geny.onishchenko@uib.no⏎⟪ ⟫ •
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

### L14 kv3 c66 (query head 7): 1.0% of the layer's work

pairing shares ++ 0.79 · +− 0.21 · −+ 0.00 · −− 0.00; mirror cos q 0.17, k 1.00; co-firing q 0.000, k 0.006; rates q 1.00/0.00, k 0.47/0.53

- **k+**
  - `+4.38`  it's about who plays hard and applies themselves,"⟪ Jed⟫nor
  - `+4.00`  and rosehill. Not to mention players here before⟪ Burke⟫ arrived
  - `+3.88`  accidental in “Gabrielle,” Canadian filmmaker Louise⟪ Arch⟫amb
  - `+3.86`  like Pandora, but for video sharing," said Carey⟪ Mart⟫ell
  - `+3.85`  Paper Sonora, Mexico was the ideal location for⟪ Guill⟫ermo
- **k-**
  - `+2.77`  judgment, headaches, insomnia, fatigue, letharg⟪y⟫,
  - `+2.73`  orchid flower has a solid column in the center⟪ of⟫ the
  - `+2.72`  approvals, [new sites are] few and far⟪ between⟫ in
  - `+2.65`  lines.⏎⏎    I've been taking 2-⟪6⟫ just
  - `+2.62`  closing value...Then use this interval for predicting tomorrow⟪'s⟫ close
- **q+**
  - `+12.80`  to be aware what to expect from the astrological⟪ influence⟫.
  - `+12.79` .⏎⏎3. Hobo Brazil⏎⏎What a funky⟪ song⟫ this
  - `+12.77`  we get to a villain. She creates the central⟪ conflict⟫ in
  - `+12.66`  Nuclear Pore Complex: Birth, Life, and⟪ Death⟫ of
  - `+12.56` ths, tulips, onions and the true l⟪ilies⟫.⏎⏎⏎
- **q-**
  - `+0.00`  Diana Gabaldon Online⏎⏎⏎⏎Title : The Fi⟪ery⟫ Cross
  - `+0.00`  2006⏎⏎Twenty-Nine Medical Causes of⟪ “⟫Sch
  - `+0.00` ALL 2014⏎⏎⏎Issue link:⏎⏎Contents of⟪ this⟫ Issue
  - `+0.00` geny.onishchenko@uib.no⏎⟪ ⟫ •
  - `+0.00` ⏎⏎Dosage and best time to take?⏎⏎Is⟪ there⟫ a
- *canonical k+*
  - `+5.96`  third potential solution was discovered through communication with one of⟪ Guill⟫ermo
  - `+5.79`  application.⏎⏎More information can be found at⏎⏎About⟪ Mart⟫ell
  - `+5.56`  as they chase their own. ⏎⏎Recently,⟪ Trev⟫oy
  - `+5.38` .⏎⏎Families are quickly involved, not to stop⟪ Gabri⟫elle
  - `+5.28`  favorite books of this year was Faking Normal by⟪ Courtney⟫ C
- *canonical q+*
  - `+9.20`  how this track would do.  I love how⟪ sung⟫ first
  - `+9.09`  conversation about the harsh winter and what the warmth is⟪ bringing⟫ for
  - `+8.99` . Can TSN once and for all retire the⟪ Making⟫ Boys
  - `+8.83` ien Ricard), equally sensitive and socially conscious,⟪ running⟫ a
  - `+8.70`  were underserved then. But starting in the same⟪ time⟫ frame

### L14 kv5 c30 (query head 11): 1.0% of the layer's work

pairing shares ++ 0.00 · +− 0.00 · −+ 0.21 · −− 0.79; mirror cos q 0.10, k 1.00; co-firing q 0.000, k 0.006; rates q 0.00/1.00, k 0.51/0.50

- **k+**
  - `+2.74`  odds. Even if, by some really bad luck⟪,⟫ you
  - `+2.74` 'm by no means saying that living in a solar⟪-powered⟫ tiny
  - `+2.69` , or establish a VPN tunnel into the USA location⟪'s⟫ subnet
  - `+2.52`  correct prediction.⏎⏎Understanding your destiny is vital to forecasting⟪ what⟫ is
  - `+2.51`  that. haha So I would say for as long⟪ as⟫ I
- **k-**
  - `+4.41`  capture is the weekly visit. You have to sat⟪-⟫ is
  - `+4.16` ization / FRFI 211 Oct / Nov ⟪200⟫9
  - `+4.13`  The Business Professor, updated September 29, ⟪201⟫9
  - `+4.03` SBWIRE) -- 12/26/⟪201⟫2
  - `+3.77` , Esq. on April 29, ⟪201⟫4
- **q+**
  - `+0.00`  Diana Gabaldon Online⏎⏎⏎⏎Title : The Fi⟪ery⟫ Cross
  - `+0.00`  2006⏎⏎Twenty-Nine Medical Causes of⟪ “⟫Sch
  - `+0.00` ALL 2014⏎⏎⏎Issue link:⏎⏎Contents of⟪ this⟫ Issue
  - `+0.00` geny.onishchenko@uib.no⏎⟪ ⟫ •
  - `+0.00` ⏎⏎Dosage and best time to take?⏎⏎Is⟪ there⟫ a
- **q-**
  - `+14.96`  those kids by making lemonade and specialty drinks,⟪ as⟫ well
  - `+14.85`  the sheen away from her work. Surprising⟪ how⟫ a
  - `+14.82`  hundreds of videos for vets, and put it right⟪ in⟫ front
  - `+14.75`  of production. The initial costs would be substantial and⟪ in⟫ addition
  - `+14.65`  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same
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

