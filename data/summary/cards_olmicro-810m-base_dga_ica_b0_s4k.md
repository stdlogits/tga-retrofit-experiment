# Stage 4 Unit Cards: allenai/olmicro-810m-base — `dga_ica_b0_s4k`

Frozen pre-norm SiLU DGA (NoPE), 64 held-out DCLM docs. Each featured unit shows its S-lens & R-lens weight reads (trained vs. ICA init, with cosines in the residual metric), its top key firings `⟪ ⟫`, and its top attention events `⟦query⟧ → ⟪key⟫`.

## Per-layer population summary (student forward pass)

| layer | firing rate (z > b) | key PR | work PR |
|---|---:|---:|---:|
| L4 | 0.495 | 15.8 | 24.5 |
| L9 | 0.485 | 16.3 | 20.0 |
| L14 | 0.484 | 17.3 | 26.3 |

## Featured units (top by work share per KV head)

### L4 kv0

#### L4 kv0 c101 (head h0) — work 0.076, rate 0.610 | cos(k, init)=0.42, cos(q, init)=0.01, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  inventions ·  obsession ·  craftsmanship ·  Developing ·  emotions ·  argues ·  emotion ·  sorrow  *(init:  huge ·  Huge · 传 ·  fragmented ·  Vent)*
- `key S_z`:  produit · shoot ·  inventions ·  Portrait ·  Developing ·  Mechanical ·  obsession ·  embodiment  *(init: corner ·  fragmented · 传 ·  Huge · (arg)*
- `key R`: :\n · :\n\n · : ·  each · :" ·  and ·  from · :The  *(init:  said ·  instead ·  says ·  say ·  openings)*
- `key R_z`: : · :\n · :\n\n ·  from ·  ( · :" ·  each ·  and  *(init:  said ·  says ·  say ·  X · .Y)*
- `query S`:  today ·  temporarily ·  freaking ·  pleasures ·  art ·  recently ·  supposedly ·  specifically  *(init:  Coupons · _batch ·  quality · \tsize ·  deadlines)*
- `query S_z`:  temporarily ·  freaking ·  art ·  today ·  pleasures ·  cleanly ·  finally ·  neatly  *(init: _batch ·  Coupons · sql ·  copy ·  nfl)*
- `query R`: \xa0 ·  Ordinary ·  ordinary · \xa0\n · :\n\n ·  quoi ·  courte ·  diagram  *(init: chet · odash · embre · inside · Inside)*
- `query R_z`:  Ordinary ·  ordinary ·  courte ·  frustrated ·  quoi ·  diagram ·  ID · con  *(init: Learning · .q · Inside · .is ·  collusion)*

**Top keys:**

-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
- . He's obnoxious and trying to build a⟪ team⟫ that is
-  to talk about some trends we're seeing.⏎⏎On⟪ Risk⟫⏎⏎Last
-  worth?⏎⏎Five things business owners need to know about⟪ valuation⟫⏎⏎Read
-  will no doubt benefit those readers dealing with the problem⟪ abroad⟫.⏎⏎Related
-  to deal with the poor should always be through private⟪ charity⟫.⏎⏎However
-  211 October / November 2009⏎⏎Exp⟪elled⟫ from its
-  live, the Luna Moths produce differing numbers of⟪ generations⟫. In

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a mixture of 60 litres, the⟦ ratio⟧  →  Aptitude - All⟪igation⟫ Or  (0.73, h1)
- . Yes, it is the train wreck⟦ that⟧  →   Yes, it is the train⟪ wreck⟫ that  (0.83, h1)
-  many cocktails was due to some bad publicity⟦.⟧  →   cocktails was due to some bad⟪ publicity⟫.  (0.79, h1)
-  apart from lilies is their labell⟦um⟧  →   from lilies is their lab⟪ell⟫um  (0.92, h1)
- ? Do these people have a rational bone⟦ in⟧  →   Do these people have a rational⟪ bone⟫ in  (0.48, h1)
-  and swollen.⏎⏎Diagnosis of the condition⟦ is⟧  →   reddish and swollen.⏎⏎Di⟪agnosis⟫ of  (0.79, h1)

#### L4 kv0 c50 (head h0) — work 0.027, rate 0.384 | cos(k, init)=0.61, cos(q, init)=0.91, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`: nThe ·  The · The · \tthe ·  the · >The ·  This ·  THE  *(init:  The · The ·  the · .The · \tThe)*
- `key S_z`: tbody · nThe ·  This ·  In ·  A ·  a · This · irts  *(init:  the ·  The · The · the ·  THE)*
- `key R`:  he ·  whole ·  saying ·  three ·  humble ·  said ·  slightest · oretical  *(init: ideos ·  moreover · oretical · ("__ · ェ)*
- `key R_z`:  Mill ·  mill ·  humble ·  saying ·  says ·  he ·  pretty ·  Moon  *(init: ("__ ·  MY · /");\n · ideos · /")\n)*
- `query S`:  soon ·  highly ·  pioneer ·  recently ·  migrant ·  operate ·  Soon ·  helping  *(init:  blob ·  highly ·  coating ·  crops ·  operate)*
- `query S_z`:  migrant · ing ·  blind ·  guts ·  coating ·  highly ·  hottest ·  migrants  *(init:  ingress ·  migrant · ing ·  soaking ·  cleanly)*
- `query R`:  something · -center ·  and · ended · \xa0 ·  home · , ·  effectively  *(init:  and · -paying · -based ·  $( · -edge)*
- `query R_z`: -center · , ·  an ·  something · -paying ·  effectively · ended ·  from  *(init:  and · -paying ·  $( ·  from ·  ball)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.71, h0)
-  Brave New World, titled A Brave New⟦ World⟧  →  ⟪Tag⟫ Archives  (0.48, h0)
-  change in your job, such as your⟦ business⟧  →  ⟪Have⟫ you  (0.50, h0)
-  militarization / FRFI 211 Oct⟦ /⟧  →  ⟪Col⟫omb  (0.67, h1)
-  automnnunity Clm Immunol Immun⟦opath⟧  →  ⟪Gain⟫ up  (0.52, h0)
-  war start.⏎⏎Us china trade war start⟦Did⟧  →  ⟪﻿⟫Us  (0.64, h0)

#### L4 kv0 c127 (head h1) — work 0.017, rate 0.403 | cos(k, init)=-0.10, cos(q, init)=-0.04, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  some ·  maybe ·  basically ·  perhaps ·  what · ’ve ·  very · maybe  *(init: 25 ·  gender ·  Gender · \ttable · 47)*
- `key S_z`:  some ·  those ·  it ·  Some · 's ·  they ·  what ·  being  *(init:  testcase · \ttable ·  Gender · .dtype ·  Garland)*
- `key R`: soever · agine · ARAM · )._ ·  [...]\n\n · UBE ·  kind · inqu  *(init: ian · worker · ean · workers ·  bondage)*
- `key R_z`:  ___ ·  fancy ·  LOOK · FileType ·  Hey · agine ·  type · ís  *(init: worker · workers ·  bondage ·  worker · min)*
- `query S`:  ember ·  charismatic ·  amassed ·  xbmc ·  staging ·  timeframe ·  pristine ·  creatively  *(init: ...\n\n\n ·  Algeria · \n    \n\n · 25 · rays)*
- `query S_z`:  ember ·  xbmc ·  sammen ·  simplement ·  charismatic ·  Spacer ·  Reyes ·  bara  *(init: .dk · jadi · _generate · thed · heid)*
- `query R`: rate · late ·  nowhere · cheme ·  Nil · beh · ('{{ · анд  *(init: ield ·  labour ·  accommodations · reet · -Col)*
- `query R_z`:  Nil · _locked ·  Kod ·  fiberglass · ('{{ ·  Cyril · (depend · (COM  *(init:  accommodations · (mat ·  labour · ield · EC)*

**Top keys:**

-  "Gabrielle."⏎(Entertainment One)⏎⏎⟪There⟫ is an
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  Week (August 3, 2013)⏎⏎⟪The⟫ summer is
-  AM⏎⏎Winter in Mumbai is something to celebrate.⟪ To⟫ savour
- ', as I don't see how PHP fits into⟪ the⟫ equation.⏎⏎
-  sun sets behind a smokestack in Kansas City.⏎⏎⟪The⟫ sun sets
- ab”, Haitians can solve their problems, and⟪ the⟫ people of
- ⏎⏎With the enthusiastic support of the Saskatchewan government,⟪ the⟫ Canadian military

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- -10 15:11⏎⏎   ⟦ So⟧  →   15:11⏎⏎   ⟪ So⟫ far  (0.66, h1)
-  against suspects, wishing to avoid problems or⟦ a⟧  →  , wishing to avoid problems or⟪ a⟫ return  (0.72, h1)
-  eggs are all the rage these days if⟦ you⟧  →   all the rage these days if⟪ you⟫ are  (0.57, h1)
-  4! I have no idea how⟦ that⟧  →  ! I have no idea how⟪ that⟫ is  (0.74, h1)
-  many people are endorsing others in hopes of⟦ a⟧  →   are endorsing others in hopes of⟪ a⟫ reciprocal  (0.52, h1)
-  folding, post-translational modifications,⟦ ⟧  →   post-translational modifications,⟪ ⟫elim  (0.29, h1)

#### L4 kv0 c108 (head h1) — work 0.017, rate 0.466 | cos(k, init)=0.24, cos(q, init)=0.62, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`:  platforms · Alabama ·  conglomer ·  telecommunications ·  satellite · -platform ·  tiles ·  salon  *(init:  parfait ·  dri ·  HDF ·  garg ·  Perf)*
- `key S_z`: .ManyToManyField ·  AngularFire · Alabama · acro · _terminal ·  grou ·  WN ·  Quartz  *(init:  parfait ·  garg ·  tqdm ·  _: ·  trab)*
- `key R`: Their ·  reportedly · igos ·  formerly · /St · /MM · üssen · zier  *(init:  REALLY · ́ · -esque ·  break · -ish)*
- `key R_z`:  reportedly ·  stddev · /MM ·  typically ·  aka · üssen · /St · .clients  *(init:  REALLY · -esque · -ish ·  Adv · Andy)*
- `query S`:  rivers · River · \tgrid · SQL · (nb ·  River · Grammar · .sms  *(init:  forests ·  floors ·  metabolism ·  agriculture ·  rivers)*
- `query S_z`: River · SQL · Grammar · pard · _NC · (nb · fiber · .sms  *(init:  metabolism ·  grinding ·  floors ·  subtree ·  dungeons)*
- `query R`:  tiles · ville ·  Invalidate · /Sub · jug · /St ·  Founded · /L  *(init:  (/ · /sl ·  while · icz · /tab)*
- `query R_z`:  tiles · Tile ·  Invalidate · /Sub · /St ·  Founded ·  , · /D  *(init:  while · /sl ·  (/ ·  worker · -workers)*

**Top keys:**

- ⏎⏎Jim Fisher (CSP Daily News / Convenience⟪ Stores⟫)⏎⏎Jim
-  name it Source. [make sure you select IM⟪AP⟫ as protocol
-  anything you read about Tavares not being the⟪ NHL⟫'s No
-  and Cocktails⏎⏎Information on the use of egg⟪ whites⟫ in cocktail
- astia is a benign hyperplasia of the⟪ breasts⟫ in men
-  an incredible part of a diverse system (like aqu⟪ac⟫ulture),
-  (75%) are found in the submandib⟪ular⟫ gland duct
- : Insecta⏎Order: Lepid⟪opt⟫era⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-   1. Make a new I⟦map⟧  →   as migrating emails from one I⟪map⟫ to  (0.20, h1)
-  the Giants (the two teams atop the⟦ NL⟧  →   (the two teams atop the⟪ NL⟫ West  (0.65, h1)
-  threads, the total elapsed time taken by⟦ FS⟧  →   the total elapsed time taken by⟪ FS⟫Names  (0.34, h1)
-  and restoring normal anatomy and physiology to the⟦ gland⟧  →   in the submandibular⟪ gland⟫ duct  (0.32, h1)
- ities of Living in a Solar-Powered⟦ Tiny⟧  →  Part of the appeal of tiny⟪ houses⟫ is  (0.35, h1)
-  They have been dubbed “the natural Cl⟦omid⟧  →   been dubbed “the natural Cl⟪omid⟫,”  (0.53, h1)

### L4 kv1

#### L4 kv1 c30 (head h3) — work 0.097, rate 0.456 | cos(k, init)=0.51, cos(q, init)=0.79, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`:  However ·  enact ·  arguably · However ·  fortunately ·  hopefully ·  considerably · Soon  *(init: tbody · nThe ·  The ·  quint · The)*
- `key S_z`: Rather ·  enact ·  However · >Note ·  considerably · However ·  Inter ·  widen  *(init:  The ·  the · tbody · The · nThe)*
- `key R`:  trop ·  also · UR ·  analyzes ·  tables · ARC ·  medium ·  ty  *(init:  now ·  newIndex ·  what ·  there ·  recent)*
- `key R_z`:  also ·  literally ·  ty ·  trop ·  :)\n · ]')\n · .startswith ·  empath  *(init:  what ·  newIndex ·  now ·  humble ·  there)*
- `query S`:  Europe ·  indicates ·  indicated ·  TW ·  internally ·  today ·  mechanisms ·  indicate  *(init:  regional ·  narrow ·  Region ·  Regional · Regional)*
- `query S_z`:  TW ·  indicates ·  Europe ·  head ·  internally · \tserver ·  internal · \tpart  *(init:  regional · /general ·  narrow ·  privately ·  SMALL)*
- `query R`:  and ·  to · , · -rich · \n\n · ... ·  it · \n  *(init:  and ·  either · , · -sub ·  this)*
- `query R_z`:  and ·  to · , · -rich ·  it ·  a ·  for ·  that  *(init:  and · , ·  this ·  it · -sub)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  manufacturing approach could sell similar products at lower prices.⏎⏎⟪In⟫ addition,
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , I will recommend using PEAR's⟦ Net⟧  →  ⟪Take⟫ the  (0.74, h3)
- ⏎Noble Eightfold Path⏎The⟦ Five⟧  →  ⟪Psych⟫ology  (0.77, h3)
- ogenesis in S. cerevisiae.⟦ e⟧  →  ⟪•⟫ E  (0.55, h3)
- ⏎Format Type : Mass Market Paperback⏎⟦Number⟧  →  ⟪Read⟫ The  (0.77, h3)
-  options 100 free 531 530⟦ PART⟧  →  ⟪Gain⟫ up  (0.81, h3)
-  stones (75%) are found in the⟦ sub⟧  →  ⟪Select⟫ Page  (0.72, h3)

#### L4 kv1 c82 (head h2) — work 0.021, rate 0.431 | cos(k, init)=-0.01, cos(q, init)=0.13, cos(k, q)=+0.39

**Lens reads (trained; init in parentheses):**

- `key S`: ！” · .…\n\n ·  ”\n\n · ersen · >\n\n\n · .”\n\n\n\n · ",\n\n · .\r\n\r\n  *(init: FW ·  QC · JA · GT ·  Rt)*
- `key S_z`: ！” · ersen · oram · inear · orious · _import · .…\n\n · 円  *(init: FW · JA ·  Rt ·  QC · WG)*
- `key R`: stant · ism · ()")\n · ered ·  where · Mar · -M ·  Mystery  *(init: ...] ·  diff · irc ·  their · ifi)*
- `key R_z`: ered · -M · stant · ()")\n ·  where ·  Mongo · STS ·  Esk  *(init:  diff · 100 · -approved · ...] ·  despite)*
- `query S`:  guys ·  arguably ·  nutshell ·  chron ·  soul ·  wealth ·  guts ·  traditionally  *(init: NZ ·  HB · ง ·  Z ·  EZ)*
- `query S_z`:  nutshell ·  guts ·  chron ·  arguably ·  wealth ·  soul ·  companions ·  NPCs  *(init:  EZ ·  HB · NZ ·  구 ·  HBO)*
- `query R`: , ·  on ·  wherever ·  ( ·  here ·  where · anth ·  from  *(init: HT · drawing · holds · miner ·  Ethi)*
- `query R_z`: , ·  on ·  wherever ·  ( ·  that ·  from ·  here ·  when  *(init:  somewhat · -trigger · .cfg ·  newPos · drawing)*

**Top keys:**

-  refuse and hockey excrement.⏎⏎Leafland⟪ is⟫ a mess
-  Contributing to Crimes Against Tourists⏎⏎⏎Tourism⟪ is⟫ an interactive
-  effortlessly for hours on end.[1] Samatha⟪ is⟫ a subset
-  never quite did on my own. Endorsements⟪ have⟫ become so
-  bad for the software giant very quickly.⏎⏎Activision⟪,⟫ on the
-  2011⏎⏎Black Hole⏎⏎A black hole⟪ is⟫ a region
- monoamine oxidase)⏎Dementia paralytica⟪:⟫ This is
- . YES! ADDICTED TO IT. LET⟪ is⟫ eviler

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  I know. Everyone is living together at⟦ Fraser⟧  →  ery Cross by Diana Gabald⟪on⟫ Online  (0.38, h2)
- Find a Lawyer⏎⏎More Options⏎⏎Donald⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.79, h2)
- ⏎Minimum option price⏎⏎How does binary⟦ options⟧  →   option price⏎⏎How does binary⟪ options⟫ brokers  (0.66, h2)
-  from the astrological influence. Having a⟦ Uran⟧  →  Often times a transit of Uran⟪us⟫ will  (0.11, h2)
-  Clomid; Soya Isoflav⟦ones⟧  →   Soya Isoflavones⟪ are⟫ derived  (0.24, h2)
- Factors Contributing to Crimes Against Tourists⟦⏎⏎⏎⟧  →  uting to Crimes Against Tourists⟪⏎⏎⏎⟫Tour  (0.74, h2)

#### L4 kv1 c78 (head h3) — work 0.012, rate 0.419 | cos(k, init)=0.59, cos(q, init)=0.59, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`: ?\n\n\n · )\n\n\n · \r\n\r\n\r\n · !\n\n\n · "\n\n\n · ']\n\n\n · .\n\n\n · )\r\n\r\n\r\n  *(init: '\n\n\n\n · }\n\n\n\n · \n\n\n\n · )\n\n\n\n · ()\n\n\n\n)*
- `key S_z`: ?\n\n\n · \r\n\r\n\r\n · )\n\n\n · !\n\n\n · \n\n\n · "\n\n\n ·  []\n\n\n · .\n\n\n  *(init: ()\n\n\n\n · ()\n\n\n · '\n\n\n\n · \r\n\r\n\r\n · .\n\n\n\n\n)*
- `key R`: alyze · atomy · atre ·  · · weis ·  ¦ ·  también · etheless  *(init: atomy · weis · alog · etheless · atre)*
- `key R_z`: weis · etheless · .le ·  también · , ·  webdriver ·  ¦ · atomy  *(init: etheless · awei · weis · AGEMENT · xiety)*
- `query S`:  []\n\n ·  ;)\n\n ·  ''\n\n · "/>\n\n ·  }}\n\n ·  {}\r\n\r\n · \t   \n · ?\n\n\n\n  *(init:  skeptical ·  ideology ·  analyzing ·  vandalism ·  stressing)*
- `query S_z`:  []\n\n · "/>\n · (...)\n ·  ''\n\n ·  [...]\n\n ·  }}\n\n · ----------\n · ?\n\n\n\n  *(init: xz ·  vandalism · IZED ·  jag · яз)*
- `query R`: S · ali · west · These · Brief · I · alyze · -Z  *(init: burg · NES · ue · afari · orno)*
- `query R_z`: The · (S · /s · This · These · Although · S · -The  *(init: The · /s · Moh · burg · In)*

**Top keys:**

-  him from the barbaric deviation of his philosophy.⏎⏎⏎⟪an⟫ilkur
-  of rational discourse is exploited in modern dictatorships:⏎⏎⏎⟪And⟫ from here
- um and the brain stem(diancephalon).⏎⏎⟪The⟫ cortex is
- , so don't let this article discourage you!⏎⏎⟪So⟫ You Think
- rp, I mean thank you, Indian Idol!⏎⏎⏎⟪m⟫egan said
- ⏎⏎Factors Contributing to Crimes Against Tourists⏎⏎⏎⟪Tour⟫ism is
-  Ethics in Communication⏎⏎Back to: Business Management⏎⏎⟪One⟫’s perspective
-  about sustainable fisheries and farmed seafood, etc.⏎⏎⟪ha⟫agand

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  infection⏎Huntington's chorea⟦⏎⏎⟧  →   deprivation⏎Heavy metal toxicity⏎⏎⟪Less⟫ Well  (0.60, h3)
-  suspect stolen identity. You call the police⟦.⏎⏎⟧  →  . You notify the police.⏎⏎⟪Your⟫ children  (0.12, h3)
- 2. Being broke is no joke haha⟦⏎⟧  →   read I've been reading.⏎⟪4⟫.  (0.45, h3)
- -backcasting-and-difference-forecasting⟦/⏎⏎⟧  →   does not give accurate prediction.⏎⏎⟪(⟫1  (0.36, h3)
- , heart rate, consciousness and alertness⟦.⏎⏎⟧  →   copying, drawing and rhythm.⏎⏎⟪The⟫ frontal  (0.20, h3)
-  ever so slightly and settled down with satisfaction⟦.⏎⏎⟧  →  ng with an Irish jig.⏎⏎⟪Instant⟫ly  (0.25, h3)

#### L4 kv1 c41 (head h2) — work 0.011, rate 0.420 | cos(k, init)=0.41, cos(q, init)=0.73, cos(k, q)=+0.44

**Lens reads (trained; init in parentheses):**

- `key S`: -progress ·  blog · reviews · Blog · aphael · canvas ·  celebr · FIN  *(init:  Embed ·  Additional · iphertext · Additional · threads)*
- `key S_z`: aphael · /feed · reviews · edited · raquo · }@ · ######################################################## · _RESULTS  *(init:  Embed · threads · iphertext ·  Additional ·  Edited)*
- `key R`: ('../../ · emia · olu ·  Scholarship ·  Transcript ·  Topic · ibus · ynet  *(init:  reality ·  ¦\n\n ·  Editorial ·  Reality · a)*
- `key R_z`:  Scholarship · Ng ·  scholarship · (Op · emia ·  chatt ·  Article · serialize  *(init:  reality ·  ¦\n\n ·  Editorial ·  thi ·  On)*
- `query S`:  NOW ·  soon ·  finally ·  today ·  spotlight ·  Recently ·  yesterday · -now  *(init:  yesterday ·  soon ·  today ·  Yesterday ·  spotlight)*
- `query S_z`:  NOW ·  finally · -now ·  now · inky · .only ·  soon · last  *(init:  yesterday · .News ·  NEWS ·  Yesterday ·  finally)*
- `query R`:  sui ·  Software ·  satur ·  gratuit ·  Copyright · cy · Software · ’:  *(init:  Post · : · Post · tri · \n)*
- `query R_z`:  sui ·  sys ·  Artificial ·  gratuit ·  Software ·  cyber · Software ·  satur  *(init:  molded · : ·  After ·  Post · ¦\n)*

**Top keys:**

- The Biggest Stories Of The Week (August 3⟪,⟫ 201
- -21, 2015 Portland, OR⏎⏎⟪Center⟫ for Problem
-  HADOOP-1269⏎⏎DFS Scalability⟪:⟫ namen
- 5020 Bergen⏎⏎proteome dynamics⟪ and⟫ control of
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
-  2014⏎⏎Sisterhood of the World⟪ Blog⟫gers Award
- . (2007). Escherichia coli⟪ Cluster⟫ Evaluation.
-  Perception," in The Business Professor, updated September ⟪29⟫, 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.98, h2)
-  QB Inquirer, we will be telling⟦ you⟧  →  quirer, we will be telling⟪ you⟫ of  (0.41, h2)
-  solarblade @ 6:12 am⟦⏎⏎⏎⟧  →   @ 6:12 am⟪⏎⏎⏎⟫Track  (0.91, h2)
-  and 27 kgs. Of rice⟦?⏎⏎⏎⏎⟧  →  27 kgs. Of rice⟪?⏎⏎⏎⏎⟫⏎⏎⏎  (0.61, h2)
-  represent.⏎⏎The people who cry, “⟦Def⟧  →  Why “Def⟪und⟫ the  (0.92, h3)
-  a newly created block. The second method⟦ in⟧  →  Block(). The first method in⟪ invoked⟫ when  (0.34, h2)

### L4 kv2

#### L4 kv2 c10 (head h4) — work 0.062, rate 0.674 | cos(k, init)=0.08, cos(q, init)=0.24, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  inventions ·  warriors ·  argues ·  capsules ·  acceler ·  engineer ·  VM · -person  *(init:  NL ·  blog ·  Sphere · (posts ·  posts)*
- `key S_z`:  Yug · babel · ByteArray ·  acceler · DIG · .Results ·  sociales ·  VM  *(init:  posts ·  Sphere ·  NL ·  Leaves ·  weblog)*
- `key R`:  the ·  this ·  on · amon · anker · , ·  each · ard  *(init:  feed ·  Archive ·  zig ·  Zero ·  archive)*
- `key R_z`:  the ·  this ·  on · , · amon ·  in ·  from · ard  *(init:  Archive ·  zig ·  archive ·  Zero ·  feed)*
- `query S`:  suddenly ·  sorrow ·  freaking ·  oddly ·  scared ·  temporarily ·  abrupt ·  diary  *(init:  journalism ·  journalists ·  advocacy ·  inspiring ·  documenting)*
- `query S_z`:  sorrow ·  abrupt ·  suddenly ·  diary ·  freaking ·  temporarily ·  seri ·  adversely  *(init:  Rencontres · logo · _echo ·  icons ·  bloggers)*
- `query R`:  customers · land ·  customer ·  pure ·  saying ·  buyer ·  labor · cont  *(init: み ·  Blog ·  (@ ·  muse ·  nightly)*
- `query R_z`:  customers ·  making ·  pure ·  customer ·  buyer ·  buyers ·  asking ·  saying  *(init: み ·  bos ·  gatherings ·  Bra ·  Aph)*

**Top keys:**

- 2009⏎⏎Expelled from its Manta military⟪ base⟫ in Ecuador
-  eyes, but what comes into my view is a⟪ woman⟫ crying tears
-  include⏎⏎Factors Contributing to Crimes Against Tourists⟪⏎⏎⏎⟫Tourism
- ogo project for "Martell TV", a free⟪ mobile⟫ application to
-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
- . The house was on fire!⏎Recalling her⟪ training⟫ from school
-  where Huxley discusses the role and use of⟪ propaganda⟫. Specifically

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . of rice is Rs. 572⟦.⟧  →  Aptitude - All⟪igation⟫ Or  (0.94, h4)
- The people who cry, “Defund⟦ the⟧  →   people who cry, “Def⟪und⟫ the  (0.30, h4)
-  9780440221661⏎Format⟦ Type⟧  →   Cross by Diana Gabaldon⟪ Online⟫⏎⏎⏎⏎  (0.72, h4)
- hism and psychotherapy⏎⏎Four Noble⟦ Truth⟧  →   and psychotherapy⏎⏎Four Noble⟪ Truth⟫s  (0.60, h4)
-  does binary options brokers make money⏎⏎Instant⟦ payments⟧  →   options brokers make money⏎⏎Instant⟪ payments⟫⏎⏎  (0.52, h4)
- , but with a big pending lawsuit related⟦ to⟧  →  , but with a big pending⟪ lawsuit⟫ related  (0.87, h4)

#### L4 kv2 c127 (head h5) — work 0.029, rate 0.381 | cos(k, init)=0.01, cos(q, init)=-0.11, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · nThe ·  The · The ·  This ·  the · THE ·  THE  *(init:  declaring ·  Jean ·  labeled ·  disclose ·  stare)*
- `key S_z`:  a · It ·  It ·  This ·  it ·  an · This ·  this  *(init:  declaring ·  disclose · † ·  Jean ·  einer)*
- `key R`: oretical ·  whole ·  latter ·  […]\n\n ·  …\n\n · atre · ’re · verted  *(init: ilate ·  Pas ·  landed · .Direct · flower)*
- `key R_z`: verted ·  […]\n\n ·  whole · Â ·  …\n\n ·  ...\n\n · Ã · \xadt  *(init:  être ·  Pas ·  bare ·  landed ·  regardless)*
- `query S`:  cleanly ·  recently ·  cleaning ·  slender ·  communicate ·  mentor ·  newly ·  extremely  *(init: Kevin ·  Kevin ·  iterations · rc ·  Kirby)*
- `query S_z`:  cleanly ·  slender ·  newly ·  Newly ·  freshly ·  cleaning ·  communicate ·  recently  *(init: rc · Kevin ·  Kevin ·  irc ·  Kirby)*
- `query R`:  echt ·  arms · man · Rom · ville · Aff · Editable · etting  *(init: ios · ped · asso · uran · PED)*
- `query R_z`: Rom · Moon ·  echt · Aff ·  Man ·  arms ·  buck · Man  *(init: ped ·  resisting · ios ·  masturbation ·  prostate)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Most stones (75%) are found in⟦ the⟧  →   (75%) are found in⟪ the⟫ sub  (0.38, h5)
- IRE) -- 12/26/⟦201⟧  →   -- 12/26/⟪201⟫2  (0.44, h5)
-  into complexes, get modified and eliminated.⟦ By⟧  →  maintain proteostasis.⟪ To⟫ answer  (0.27, h5)
-  lawless behavior? Definition of police:⏎⏎⟦A⟧  →   behavior? Definition of police:⏎⏎⟪A⟫ body  (0.65, h5)
-  moths will lay more eggs in a⟦ favorable⟧  →   only one generation per year.⟪ These⟫ reach  (0.06, h5)
- : Charlie Riedel (AP)⏎⏎⟦New⟧  →  -Related Deaths to Climate Change⟪⏎⏎⟫The  (0.26, h5)

#### L4 kv2 c70 (head h4) — work 0.020, rate 0.508 | cos(k, init)=0.67, cos(q, init)=0.79, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`: """\r\n · `;\n ·  organizer · ?;\n\n · `;\n\n ·  gastrointestinal ·  outputFile ·  topLevel  *(init: )\n\n\n\n · \n\n\n\n · .\n\n\n\n · ')\n\n\n\n · "};\n\n)*
- `key S_z`: `;\n · """\r\n · ?;\n\n · }`;\n · `;\n\n · .`);\n · """\n ·  addTo  *(init:  '';\n\n · `;\n\n · .\n\n\n\n · `\n\n · >;\n)*
- `key R`: nas · ups ·  Thumbnails · arma · .qq · ată · aren ·  Trailer  *(init:  Sofa ·  Naturally · lean ·  \xa0 \xa0 · oop)*
- `key R_z`: Remark · ups · nas · 130 · China ·  Trailer ·  Crusher · mot  *(init:  Naturally ·  yok · Remark ·  \xa0 \xa0 ·  independently)*
- `query S`: __))\n · (),\r\n · ++){\n · \n                \n · \t   \n · (\r\n · ()))\n ·           \r\n  *(init: \t   \n ·           \r\n · \n                \n · \t\t\t\t\t\t\t\n · \t\t\t\n)*
- `query S_z`: (),\r\n · __))\n · (),\n ·                 \n · ++){\n · ();\n · \n                \n · (\r\n  *(init:                 \r\n · \t\t\t\t\r\n · \t\t\t\t\t\t\t\n · \t\t\n ·           \r\n)*
- `query R`:  Outputs ·  Output · -output ·  Your · alle · Your · .ud ·  [\n\n  *(init: alle ·  yourselves ·  Your ·  myself ·  :\n\n)*
- `query R_z`:  Confidence ·  输出 ·  Outputs · -output ·  Output ·  chuck · 91 ·  Uncle  *(init: 91 · alle ·  nickel · •\n\n ·  Moving)*

**Top keys:**

-  to disagree,' settling their differences as friends and allies⟪.⏎⏎⟫    At
-  health, however, can cause serious complexes in males⟪.⏎⏎⟫deca
-  of tea and 27 kgs. Of rice⟪?⏎⏎⏎⏎⟫⏎⏎⏎548
- , tulips, onions and the true lilies⟪.⏎⏎⏎⟫    Lily
-  save him from the barbaric deviation of his philosophy⟪.⏎⏎⏎⟫anilk
-  email address has changed to⏎⏎Thanks lovelies⟪!⏎⏎⏎⟫Saturday,
-  But they are mourning his loss of "free speech⟪."⏎⏎⏎⟫Yeah,
- dhi ("concentration") meditation practices.[2⟪]⏎⏎⏎⟫The Tibetan

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  27 kgs. Of rice?⏎⏎⏎⏎⟦⏎⏎⏎⟧  →   kgs. Of rice?⏎⏎⏎⏎⟪⏎⏎⏎⟫548  (0.66, h4)
-  center of the flower that holds the pollen⟦.⏎⏎⏎⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.42, h4)
-  has changed to⏎⏎Thanks lovelies⟦!⏎⏎⏎⟧  →   to⏎⏎Thanks lovelies⟪!⏎⏎⏎⟫Saturday  (0.99, h4)
-  from the barbaric deviation of his philosophy⟦.⏎⏎⏎⟧  →   barbaric deviation of his philosophy⟪.⏎⏎⏎⟫an  (0.96, h4)
- , which are easy enough to live with⟦.⏎⏎⏎⟧  →   are easy enough to live with⟪.⏎⏎⏎⟫Much  (0.88, h4)
-  will lay more eggs in a favorable climate⟦.⏎⏎⏎⟧  →   Luna moth)⏎Jump to:⟪ navigation⟫,  (0.48, h4)

#### L4 kv2 c57 (head h4) — work 0.017, rate 0.444 | cos(k, init)=0.50, cos(q, init)=0.76, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`:  blog · .net ·  comment ·  bgcolor · Update · 598 ·  email ·  Blog  *(init: .type · .named · Sign ·  iteration · -centric)*
- `key S_z`: .net · datable · /functions · creativecommons ·  commentaire ·  _\n\n ·  bgcolor · 598  *(init: .type · .named · .nlm · .peer · 结)*
- `key R`:  Attach · APS · activated · activ ·  Digest · IAS ·  UNDER ·  *\n\n  *(init: activated · activ · \n · :L ·  ")*
- `key R_z`:  Attach ·  Digest · activated ·  * ·  MIN ·  UNDER ·  diff ·  citations  *(init: activated · :L ·  " · activ · Hero)*
- `query S`: .''\n\n ·        \n · \n \n ·           \n · %\n ·  \t\n · ,...\n\n · .bn  *(init:  🙂\n\n ·  !\n\n · !!!!\n\n ·  😉\n\n ·  !\n)*
- `query S_z`: ---</ · _forum · о · %\n ·           \n · .bn ·  \t\n ·        \n  *(init: *\n ·  #\n · #####\n · ---</ · <\n)*
- `query R`: ?\n\n\n\n ·  ?\n · redd · iner · ?\n ·  rulings · hud · \xa0\n  *(init: asan · yu ·  dryer · \xa0\n · amm)*
- `query R_z`:  rulings ·  iw ·  ?\n · ?\n\n\n\n · iner ·  grap · /topic · redd  *(init:  dryer ·  patio ·  HS ·  Hanna ·  FAQ)*

**Top keys:**

-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
-  FSNamesystem lock⏎⏎⏎⏎    • Type: Bug⟪⏎⟫    •
-  of November 1st 2015.⏎⏎All⟪ posts⟫ will be
- ⏎⏎⏎Escherichia coli Cluster Evaluation⏎⏎C⟪ite⟫ This Article
- ai January 19, 2013⏎⏎Filed⟪ under⟫: Shir
- ⏎Number of Pages : 979 Pages⏎Status⟪ :⟫ Available For
-  1hr duration.⏎Start Test⏎⏎   Time⟪ Left⟫ : 
- Five things business owners need to know about valuation⏎⏎⟪Read⟫ time:

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  4 '09 at 19:⟦10⟧  →  .)⏎⏎share¦improve this⟪ answer⟫⏎⏎  (0.13, h4)
-  out?⏎no reactions⏎⏎comments (7⟦)⏎⏎⟧  →  no reactions⏎⏎comments (7⟪)⏎⏎⟫   (0.73, h4)
- ing/⏎⏎Other suggestions?⏎⏎share¦im⟦prove⟧  →  Other suggestions?⏎⏎share¦im⟪prove⟫ this  (0.95, h4)
- 'll find more options.⏎⏎share¦im⟦prove⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (0.60, h4)
-  you, Indian Idol!⏎⏎⏎megan said⟦...⏎⏎⟧  →   Indian Idol!⏎⏎⏎megan said⟪...⏎⏎⟫i  (0.47, h4)
-  his philosophy.⏎⏎⏎anilkurup said⟦...⏎⏎⟧  →  .⏎⏎⏎anilkurup said⟪...⏎⏎⟫The  (0.36, h5)

### L4 kv3

#### L4 kv3 c4 (head h7) — work 0.056, rate 0.651 | cos(k, init)=0.30, cos(q, init)=0.03, cos(k, q)=+0.00

**Lens reads (trained; init in parentheses):**

- `key S`:  inventions ·  hypocrisy ·  obsession ·  BIG · shoot ·  investigates ·  gadget ·  sorrow  *(init:  ...\n\n · )\n\n\n\n\n · .\n\n\n\n ·  \\\n\n · >\n\n\n\n)*
- `key S_z`: shoot · _embed ·  inventions · .Results ·  incarn ·  hypocrisy · ocrisy · 008  *(init: inator · !!\n ·  ...\n\n ·  \\\n\n ·  echo)*
- `key R`: :\n\n · :\n · : · , ·  each ·  and · anker ·  the  *(init:  everything ·  you · uest · argent ·  someone)*
- `key R_z`: , · : · :\n\n ·  the ·  from · :\n ·  and ·  each  *(init:  everything ·  makes ·  you ·  making ·  make)*
- `query S`:  usually ·  probably ·  oddly ·  largely ·  commonly ·  arguably ·  certainly ·  always  *(init:  YOU ·  Someone ·  fuck ·  shit ·  Fuck)*
- `query S_z`:  thats ·  luck ·  usually ·  muster ·  certainly ·  gladly ·  themselves ·  cleanly  *(init:  pubkey ·  YOU ·  Fuck · [… ·  coment)*
- `query R`:  abl ·  business ·  honor ·  flush · adden ·  bios · uk ·  clap  *(init: lah · fuck · au · ="../../ · craft)*
- `query R_z`:  flush ·  business ·  abl ·  honor ·  honors ·  businesses · 感 ·  bios  *(init: lah ·  Craft ·  commun · fuck ·  guests)*

**Top keys:**

-  211 October / November 2009⏎⏎Exp⟪elled⟫ from its
-  include⏎⏎Factors Contributing to Crimes Against Tourists⟪⏎⏎⏎⟫Tourism
- ai⏎⏎As it’s the group’s first double⟪ A⟫-side,
-  for your nominees.⏎So here goes!⏎⏎The Book⟪ Travel⟫ers Questions
-  equate teaching and learning in HE to a balancing⟪ act⟫, walking
-  tons of space inside the desktop.⏎⏎IKEA hunting⟪⏎⏎⟫I went
-  some trends we're seeing.⏎⏎On Risk⏎⏎Last⟪ quarter⟫ I pointed
-  take si and what dosage?⏎⏎I have really long⟪ cycles⟫ at the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Thomas Jefferson:⏎⏎“If a nation expects to⟦ be⟧  →   Thomas Jefferson:⏎⏎“If a nation⟪ expects⟫ to  (0.85, h7)
-  Public Stadium Authority actually is a government entity⟦,⟧  →   Leagues or Teams Public Entities⟪?⏎⏎⟫You  (0.72, h7)
-  been to brunch at the Blue Moose?⟦ It⟧  →   to brunch at the Blue Moose⟪?⟫ It  (0.59, h7)
-  but I have not come across a song⟦ that⟧  →   Lee⏎⏎I’ve reviewed themes⟪ for⟫ N  (0.22, h7)
-  it’s own groundhog day – December⟦ ⟧  →   experiencing it’s own groundhog⟪ day⟫ –  (0.60, h7)
-  Jesus, if Roger didn't go through⟦ hell⟧  →   like one big, ongoing Out⟪lander⟫ movie  (0.47, h7)

#### L4 kv3 c15 (head h7) — work 0.033, rate 0.415 | cos(k, init)=0.41, cos(q, init)=0.44, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · nThe · >The ·  The · The · This · \tThe ·  This  *(init:  cave ·  homers ·  GraphQL ·  Snapchat ·  Simpsons)*
- `key S_z`: tbody · 」\n\n ·  -->\n · _transfer · '\r\n · "]}\n · This · ="">\n  *(init:  homers ·  cave ·  GraphQL · Elf · InstanceId)*
- `key R`: lessly ·  saying · oretical ·  really · PRI ·  newer ·  he · usted  *(init: -like · -ish · CES ·  upgraded · .Builder)*
- `key R_z`:  saying · lessly ·  literally ·  truly ·  most ·  really ·  full ·  where  *(init:  upgraded · -like · -ish ·  pretty ·  DAYS)*
- `query S`:  soon ·  spacious ·  restless ·  mysterious ·  Soon ·  ambitious ·  homemade ·  shy  *(init:  LOVE ·  videos ·  teamwork ·  gameplay ·  Game)*
- `query S_z`:  restless ·  spacious ·  soon ·  worldly ·  mysterious ·  homemade ·  hostage ·  abrupt  *(init:  LOVE ·  Game ·  teamwork ·  PLAY ·  game)*
- `query R`: , ·  when ·  someone · ely ·  made · -colored ·  saying ·  what  *(init: tin · -using · .Response ·  survival ·  field)*
- `query R_z`: , ·  made ·  when ·  someone · made ·  what ·  What ·  frustrated  *(init: -using · .Response · -field ·  Loft ·  Miles)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
- hi ("concentration") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan term

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  does binary options brokers make money⏎⏎Instant⟦ payments⟧  →  ⟪Gain⟫ up  (0.69, h6)
-  behind a smokestack in Kansas City.⏎⟦Photo⟧  →  ⟪New⟫ Research  (0.66, h7)
- Powerd by University at Albany, SUN⟦Y⟧  →  ⟪201⟫5  (0.65, h6)
-  a schedule and score board that showcase local⟦ high⟧  →  ⟪Restaurant⟫ Development  (0.50, h6)
-  activity and the chance to play⏎⏎566⟦946⟧  →  ⟪Say⟫ it  (0.62, h7)
-  stress, posture, and exercise may help⟦ to⟧  →  ⟪This⟫   (0.46, h7)

#### L4 kv3 c5 (head h7) — work 0.016, rate 0.411 | cos(k, init)=0.51, cos(q, init)=0.60, cos(k, q)=+0.37

**Lens reads (trained; init in parentheses):**

- `key S`: _RESULTS · Blog · xDA ·  Announcement ·  blog · stitutions ·  🙂\n\n · VOKE  *(init: Blog · EMAIL ·  blogging · /twitter · wj)*
- `key S_z`: xDA · _RESULTS · stitutions · (Current · ört · _BOTTOM · htdocs · UREMENT  *(init: Blog · EMAIL · wj · iasm · /twitter)*
- `key R`:  Blog ·  Posts ·  sondern ·  posts ·  Sister · ra · wagon · /blog  *(init:  bloggers ·  (@ · anno · @ · @gmail)*
- `key R_z`:  Blog ·  Sister ·  upload · minent ·  sondern ·  posts ·  NS · csrf  *(init:  bloggers ·  The ·  MOCK ·  THE ·  (@)*
- `query S`:  Lounge ·  NEWS · _^ ·  rant ·  YOU ·  UID ·  🙂\n\n · Exclusive  *(init: EEEE ·  😉\n\n ·  🙂\n\n · ….\n\n · Topic)*
- `query S_z`: _^ ·  UID ·  GRAT ·  NEWS · IVED ·  Lounge ·  Españ ·  welcome  *(init: EEEE · {{{ · ixel · _EDITOR · _Resource)*
- `query R`:  Blog ·  below ·  posts · ioned · privileged ·  way · _below ·  Topics  *(init: =create ·  Topics ·  topic ·  topics ·  Guest)*
- `query R_z`:  Blog · _below · privileged ·  Nikki ·  below ·  posts ·  Dean · Blog  *(init: =create ·  topics ·  topic ·  upload ·  Guest)*

**Top keys:**

- .⏎⏎The Daily Intake Calculators provided on this⟪ website⟫ have been
-  easy and fast.⏎⏎This is not another of those⟪ posts⟫ that you
-  will be moved to my tumblr page:⏎⏎Please follow⟪ me⟫ there!⏎⏎
-  promise to continue the series on game writing on Wednesday⟪,⟫ yet Chuck
-  · Esoteric · Meditation⏎⏎Part of a series⟪ on⟫⏎⏎⏎B
-  without any data loss.⏎⏎share¦improve this⟪ question⟫⏎⏎2
-  – Flamin’ Groovies⏎⏎⏎⏎In my last⟪ blog⟫ post I
-  mistakes. It turns out that this solar tiny house⟪ article⟫ is probably

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Other suggestions?⏎⏎share¦improve this⟦ question⟧  →  ?⏎⏎share¦improve this⟪ question⟫⏎  (0.52, h7)
-  Answers 9⏎⏎up vote 2⟦ down⟧  →   in advanced!!⏎⏎share¦im⟪prove⟫ this  (0.62, h6)
- amin’ Groovies⏎⏎⏎⏎In my last⟦ blog⟧  →   Groovies⏎⏎⏎⏎In my last⟪ blog⟫ post  (0.84, h7)
-  have a control over your server, I⟦ will⟧  →  improve this question⏎⏎2⟪ Answers⟫   (0.18, h7)
-  you, Indian Idol!⏎⏎⏎megan said⟦...⏎⏎⟧  →   02, 2008⟪⏎⏎⟫Why  (0.20, h6)
- : Shiritsu Ebisu Chuugaku⟦ —⟧  →   2013⏎⏎Filed under⟪:⟫ Shir  (0.50, h7)

#### L4 kv3 c18 (head h7) — work 0.016, rate 0.491 | cos(k, init)=0.54, cos(q, init)=0.79, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`:  Researchers ·  researchers · Researchers ·  authors ·  literature ·  Books ·  Literature ·  report  *(init: =read ·  Publication · .ncbi ·  Ü · References)*
- `key S_z`: -http · _reports · _recent ·  Researchers · .ncbi · udit ·  IPCC · onest  *(init: .ncbi ·  Publication · References · —— · ural)*
- `key R`:  publication ·  Publication ·  published ·  summar ·  publishing ·  scholarly ·  publications ·  publishes  *(init:  cover ·  publication ·  pages ·  covers ·  articles)*
- `key R_z`:  publication ·  Publication ·  publications ·  published ·  publishes ·  publish ·  recommending ·  publishing  *(init:  pages ·  publication ·  articles ·  covers ·  cover)*
- `query S`: 析 ·  teardown · -guide · Researchers ·  supplements ·  researchers · _reports ·  explanation  *(init:  analysis · Analysis ·  Analysis ·  analyzed · 析)*
- `query S_z`: 析 · uide ·  teardown · -guide · ORIZED · /articles · _reports ·  Reviewed  *(init: 析 ·  rhet · uide · Analysis ·  analysis)*
- `query R`:  blog ·  article ·  Summary · ikh ·  DOI · -summary ·  summary ·  Article  *(init:  researcher ·  research ·  Study ·  study ·  thesis)*
- `query R_z`:  blog ·  journal ·  Summary ·  article ·  recommended ·  summary ·  Article ·  blogs  *(init:  researcher ·  research ·  study ·  empirical ·  journal)*

**Top keys:**

-  below courtesy of Ben Root from the awesome Home Power⟪ magazine⟫. You
-  Rita Banerji's book "Sex and Power⟪".⟫ But when
-  seems too facile to be useful. Mashable last⟪ week⟫ ran an
-  according to alarming new research published in Nature Climate Change⟪.⟫ Its a
- , Regulations and Compartmentalization⏎⏎Academic⟪ article⟫⏎ 
-  some sectors.⏎⏎The review by Maier et al⟪ provides⟫ a window
-  Deadspin compiled a list of tweets about free speech⟪.⟫ A newspaper
- 's part of that discussion:⏎⏎Q: In CSP⟪ magazine⟫ earlier this

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 18, as the scientists wrote in the⟦ study⟧  →  , according to alarming new research⟪ published⟫ in  (0.21, h7)
- .⏎⏎The review by Maier et al⟦ provides⟧  →   review by Maier et al⟪ provides⟫ a  (0.33, h7)
-  useful. Mashable last week ran an⟦ op⟧  →   be useful. Mashable last⟪ week⟫ ran  (0.37, h7)
- SP—April '14, p.⟦63⟧  →   discussion:⏎⏎Q: In CSP⟪ magazine⟫ earlier  (0.31, h7)
-  • Show author(s) (2022⟦).⟧  →   pages.⏎Academic literature review⟪⏎⟫   (0.19, h7)
-  and Power". But when I read the⟦ introduction⟧  →   read Rita Banerji's⟪ book⟫ "  (0.47, h7)

### L4 kv4

#### L4 kv4 c7 (head h8) — work 0.038, rate 0.481 | cos(k, init)=0.44, cos(q, init)=0.12, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  extravagant · #######\n · pathname ·  starvation ·  humanitarian ·  millionaire ·  nutshell ·  eyewitness  *(init:  Many ·  fifteen ·  slid ·  eighteen ·  blind)*
- `key S_z`: pathname · #######\n ·  -------------------------------------------------------------------------\n ·  Accessed · ######\n ·  rencontre ·  selectedItem ·  Silicone  *(init:  Many ·  slid · rieved ·  testified ·  fifteen)*
- `key R`:  outr · overe ·  (; ·    ·  () ·  ► · dorf · \u200b  *(init: lobal ·  organis · organisation · gli · ".\n)*
- `key R_z`:  () · (t ·  ( ·  outr · (m ·  gast ·  (; ·     *(init: )))\n · "All ·  Bishop · "T · "D)*
- `query S`:  intention ·  kinda ·  literally ·  basically ·  lack ·  extremely ·  arguably ·  kind  *(init:  te ·  Te ·  Nit ·  TN ·  Tennessee)*
- `query S_z`:  lack · just ·  sort ·  literally ·  blind ·  kind ·  JUST ·  intention  *(init:  te ·  Die · .tx · mt ·  mt)*
- `query R`: stant · ene ·  mort · ita · -based ·  on · ament · ning  *(init: -exc · ening ·  into · _into · lobal)*
- `query R_z`: -h · stant · -break ·  on · -based · stantial · -p · ene  *(init:  within · -exc · ening ·  PEN ·  inside)*

**Top keys:**

-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
-  • Drill⏎⏎Total Cost: $140⏎⏎C⟪ubby⟫ inspiration⏎⏎
- ⏎Noble Eightfold Path⏎The Five Pre⟪cepts⟫⏎N
-  any better anytime soon.⏎⏎Vesa is a good⟪ goalie⟫ and he
- While it's true that both the starting rotation and⟪ bullpen⟫ have struggled
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
-  come to talk about the passive generation of income through⟪ cryptocurrencies⟫, and
- 3⏎⏎Gandhi, the patron saint of⟪ misogyn⟫ists⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  point to sadness? Look for a prolonged⟦ Saturn⟧  →   sadness? Look for a prolonged⟪ Saturn⟫ transit  (0.99, h8)
- ya Isoflavones are derived from⟦ so⟧  →  S⟪oya⟫ Iso  (0.75, h8)
-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.87, h9)
-  attentional dysfunctions predict social deficits in⟦ opt⟧  →   cines have how does binary⟪ options⟫ brokers  (0.37, h8)
-  simply to make a better cocktail.⏎⏎C⟦ock⟧  →   you are an avid fan of⟪ cocktails⟫.  (0.32, h8)
-  not actually wood - inside the birch⟦ vene⟧  →  ⟪Simple⟫ Adjustable  (0.60, h9)

#### L4 kv4 c86 (head h8) — work 0.024, rate 0.518 | cos(k, init)=0.07, cos(q, init)=0.37, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably ·  anywhere ·  largely ·  awesome ·  looming ·  endlessly ·  onstage ·  vaguely  *(init: ngoing ·  published · -progress · Minutes ·  dood)*
- `key S_z`: -ish ·  simplement ·  overshadow ·  anywhere ·  onstage ·  looming ·  catchy ·  vaguely  *(init: ngoing ·  under ·  proceedings ·  dood ·  rounding)*
- `key R`:  Uncategorized · .so · ensa ·  —\n\n · ???\n\n · gether ·  \\\n · thought  *(init: ling · double ·  too ·  again · apest)*
- `key R_z`: thought · .st · _ns · sx · dj · ???\n\n · <p · ,st  *(init:  too ·  again · ling · double · Double)*
- `query S`:  hopefully ·  supposedly ·  arguably ·  kinda ·  presumably ·  meaningless ·  seemingly ·  sparkle  *(init:  manuscript ·  pioneer ·  pioneers ·  manuscripts ·  magnificent)*
- `query S_z`:  supposedly ·  hopefully ·  vaguely ·  kinda ·  thereafter ·  arguably ·  seemingly ·  fucking  *(init:  manuscript ·  pages ·  pioneers ·  craftsmanship · noise)*
- `query R`:  which ·  gal ·  upon ·  neighborhood ·  bearing ·  fulfillment ·  like ·  mel  *(init:  Prairie ·  systems ·  together · ru · feeds)*
- `query R_z`:  which ·  gal ·  bearing ·  upon ·  fulfillment ·  mel ·  like ·  neighborhood  *(init:  Athens ·  systems ·  Prairie ·  together ·  compilation)*

**Top keys:**

-  2008⏎⏎Kid Taylor is Hall on wheels⟪...⏎⏎⟫It's
-  Migration', as I don't see how PHP fits⟪ into⟫ the equation
-  20.⏎⏎Any advice? Would soy balance me⟪ out⟫?⏎no
-  exhausted and you donor have the means to have it⟪ fixed⟫ or renovated
-  and told them to admire the "beautiful black bodies⟪."⏎⏎⟫Yeah,
-  to play⏎⏎5669463776_afe945⟪920⟫c_b
-  help the Haitian people, one person at a⟪ time⟫, through
-  Tourists⏎⏎This guide addresses tourist crime, beginning⟪ by⟫ describing the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  couple, who happen to have intellectual disabilities⟦.⏎⏎⟧  →   who happen to have intellectual disabilities⟪.⏎⏎⟫Gab  (1.00, h8)
-  from the proteostasis failure. ⟦⏎⏎⟧  →   proteostasis failure. ⟪⏎⏎⟫My  (0.98, h8)
-  means by which totalitarian regimes control their populace⟦.⏎⏎⟧  →   which totalitarian regimes control their populace⟪.⏎⏎⟫To  (0.98, h8)
-  learn about it, it would be chaos⟦.⏎⟧  →   it, it would be chaos⟪.⏎⟫       (0.98, h8)
-  they were forced into overhyping him⟦.⏎⏎⟧  →   forced into overhyping him⟪.⏎⏎⟫(S  (1.00, h8)
-  are doomed. It’s Chazistan⟦ everywhere⟧  →  . It’s Chazistan⟪ everywhere⟫.⏎⏎  (1.00, h8)

#### L4 kv4 c98 (head h9) — work 0.018, rate 0.450 | cos(k, init)=0.31, cos(q, init)=0.62, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`: .But · But · .So · So · Sur · .Th ·  Sur ·  So  *(init: .There · There · Entre · ENER · Tem)*
- `key S_z`: Sur · But · .Th · .But · .There ·  Let ·  er · .Al  *(init: .There · There · Entre ·  There ·  Themes)*
- `key R`: fish · isty · ge · iche · emarks · bur · ikki ·  analyzes  *(init:  downside · con · ides · -Ch ·  PY)*
- `key R_z`: fish · bur · emarks · ge ·  there · isty ·  Treasure · ance  *(init:  PY · -Ch ·  downside · con ·  imperfect)*
- `query S`:  understandably ·  folks ·  basically ·  however ·  quite ·  essentially ·  perhaps ·  unfortunately  *(init:  essentials ·  specifics ·  insights · ís ·  Foundations)*
- `query S_z`:  however ·  guise ·  folks · however ·  quite ·  However ·  essentially ·  basically  *(init: ís · dis ·  guise ·  digs ·  Foundations)*
- `query R`:  also ·  here ·  there ·  we · \xa0 ·  actually ·  certainly ·  they  *(init:  —\n\n ·  isn · arde ·  aside ·  we)*
- `query R_z`:  also ·  there ·  we ·  here ·  it ·  certainly ·  isn ·  actually  *(init:  isn ·  we ·  doesn · arde · _NOTE)*

**Top keys:**

- , stempniak and van ryn.⟪ Th⟫ats 
-  dissemination of highly similar but nonidentical clones.⏎⏎⟪G⟫upta
- , so don't let this article discourage you!⏎⏎⟪So⟫ You Think
-  him from the barbaric deviation of his philosophy.⏎⏎⏎⟪an⟫ilkur
-  try to swim to the top? For shame.⏎⏎⟪For⟫ lack of
-  stem from the proteostasis failure. ⏎⏎⟪My⟫ group is
-  central means by which totalitarian regimes control their populace.⏎⏎⟪To⟫ do this
- -oriented” speech and thereby, enhance communication skills.⏎⏎⟪An⟫ audience comes

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  or seems to come from your neck.⟦ So⟧  →  ⟪This⟫   (0.45, h9)
- us is the planet of unpredictability;⟦ so⟧  →  ⟪Have⟫ you  (0.55, h9)
- ⏎⏎by Renee Miller Google⏎   ⟦ Look⟧  →  ⟪The⟫ Difference  (0.69, h9)
-  Idol is becoming such a compelling show.⟦ Yes⟧  →  ⟪Sunday⟫,  (0.57, h9)
-  every now and then in forums.⏎⏎I⟦ suppose⟧  →  ⟪Thursday⟫,  (0.42, h9)
- , and incidences of, crime.⟦ Indeed⟧  →   incidences of, crime.⟪ Indeed⟫,  (0.20, h9)

#### L4 kv4 c46 (head h8) — work 0.015, rate 0.456 | cos(k, init)=0.26, cos(q, init)=0.38, cos(k, q)=+0.51

**Lens reads (trained; init in parentheses):**

- `key S`: -transform · (man · -b ·  sp · -de ·  Lib ·  lib · \tdev  *(init: (T · (W ·  T · -N ·  N)*
- `key S_z`: -def · -transform · -de ·  Lib · -b · (tr · \tlib · _bin  *(init:  T ·  N ·  S ·  W ·  P)*
- `key R`: board · eter · -board ·  board · ident · ampton · -of · per  *(init: ALLY · eph · jal · anned · sn)*
- `key R_z`: -s · -of · Ops ·  board · ident · -op · -board ·  mid  *(init: anned · sn · eph · ALLY ·  가)*
- `query S`: Tr ·  Magic · /plugins ·  zk · exec · =val · Mods · (bind  *(init:  N ·  T · _N · :\n\n\n\n\n\n · T)*
- `query S_z`: /plugins ·  zk · Tr · .Cont · _MUT · ---\n · exec · Mods  *(init: S ·  S ·  N ·  T · T)*
- `query R`: ended · uth · ifetime · —I · entin · ág · unga ·  such  *(init: AO · eph · alted · inci · ocha)*
- `query R_z`: .")\n · ended · cp · .GetKey · —I · ifetime · rients · .Mutable  *(init: AO ·  Allah · optimizer · _clone · alted)*

**Top keys:**

- , yes we know, that it isn't any⟪ al⟫mighty spirit
-  disaster waiting to implode. Put those two into the⟪ sm⟫oldering
-  their profile with words like "expert" and "⟪g⟫uru"
-  top? For shame.⏎⏎For lack of anything less⟪ c⟫liche,
- financial.com/support/documentation/numxl/tips-and⟪-tr⟫icks/back
-  and those to whom it is addressed, and non⟪-r⟫ational propaganda
-  integrated component of the Canadian Army.”⏎⏎Currently the “⟪Res⟫erve Co
-  of a companion piece to last year’s Master of⟪ Man⟫, hence

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  we implement the above proposal, both add⟦Stored⟧  →   consume CPU the most are add⟪Stored⟫Block  (0.12, h9)
- ing information in memory as well as category⟦-confirm⟧  →   as homogenous and privilege category⟪-confirm⟫ing  (0.24, h9)
- 7 speech). There is no right to⟦ free⟧  →  . There is no right to⟪ free⟫ speech  (0.26, h9)
- , mayonnaise, mousse and⟦ m⟧  →  onnaise, mousse and⟪ m⟫ering  (0.23, h9)
-  Second World War, Hitler’s Minister for⟦ Arm⟧  →  ⟪Tag⟫ Archives  (0.46, h9)
- , chaperone-mediated folding, post⟦-trans⟧  →  aperone-mediated folding, post⟪-trans⟫l  (0.21, h9)

### L4 kv5

#### L4 kv5 c22 (head h11) — work 0.052, rate 0.608 | cos(k, init)=0.22, cos(q, init)=0.22, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`: .transactions ·  inventions ·  villages ·  yacht ·  vm ·  craftsmanship ·  arteries ·  Committees  *(init:  })\n\n\n · __)\n\n\n · '\n\n\n · ...\n\n\n · …\n\n\n)*
- `key S_z`: .transactions · scopy ·  Histogram ·  yacht ·  arteries · CRET · (Debug · venes  *(init:  princes · -functional ·  garment · %'\n ·  retailer)*
- `key R`:  and ·  from · , · :\n\n · :\n ·  by ·  that ·  the  *(init: essen · unter ·  specializing · radi · lim)*
- `key R_z`:  from ·  and · , ·  that ·  by · -based ·  the ·  when  *(init: unter · lim ·  specializing · essen ·  anywhere)*
- `query S`:  tiny ·  traditionally ·  freaking ·  oddly ·  terrifying ·  lingering ·  anymore ·  officially  *(init: zw ·  Strategies ·  USDA ·  Lifestyle ·  conject)*
- `query S_z`:  propio ·  tiny ·  freaking ·  lingering ·  cleanly ·  fearing ·  secretly ·  psychologically  *(init: zw ·  unten ·  Cary ·  USDA · .ws)*
- `query R`: olest ·  world · got ·  billion ·  escaped ·  refining · prompt ·  million  *(init:  business · =false ·  biz · osed ·  Business)*
- `query R_z`:  refining · olest ·  escaped ·  billion · got ·  garden ·  Forest ·  forest  *(init:  business ·  businesses · =false ·  aerospace ·  biz)*

**Top keys:**

- 4⏎⏎Sisterhood of the World Bloggers⟪ Award⟫⏎⏎I
-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  to allow Youtube and users to create customized television-style⟪ channels⟫ of their
- ‘You will be briefed on the functions of your⟪ suit⟫, as
- Buddhism and psychotherapy⏎⏎Four Noble⟪ Truth⟫s⏎
- . He's obnoxious and trying to build a⟪ team⟫ that is
- fy everyone if you're going to be a family⟪ restaurant⟫. It
-  predict what exactly is inherently unpredictable?⏎⏎Often times a⟪ transit⟫ of Uran

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .⏎⏎Pellagra: A disease caused⟦ by⟧  →   dementia and paralysis.⏎⏎Pell⟪agra⟫:  (0.85, h11)
- therapy⏎⏎Four Noble Truths⏎N⟦oble⟧  →   psychotherapy⏎⏎Four Noble Truth⟪s⟫⏎  (0.44, h11)
-  recorded on tape.⏎⏎The only way that⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.48, h11)
-  the nomination! ⏎⏎Here are the⟦ rules⟧  →  hood of the World Bloggers⟪ Award⟫⏎⏎  (0.60, h11)
-  I know. Everyone is living together at⟦ Fraser⟧  →   like one big, ongoing Out⟪lander⟫ movie  (0.86, h11)
-  trade war in economic history to date”⟦ and⟧  →   of starting “the largest trade⟪ war⟫ in  (0.26, h11)

#### L4 kv5 c66 (head h11) — work 0.021, rate 0.381 | cos(k, init)=0.09, cos(q, init)=0.13, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · \tThe ·  This ·  The · >The · nThe · The · _the  *(init:  guesses ·  insects ·  micro · Guess ·  brewing)*
- `key S_z`:  This ·  It · It ·  These · These · \tthe ·  There · There  *(init: Guess ·  brushes ·  guesses ·  brewing ·  micro)*
- `key R`: atre · oretical · ARAM · ’re · ”\n ·  whole · gra · opr  *(init: \xa0 · .\n\n · \xa0\n · \ufeff\n\n · \xa0\xa0)*
- `key R_z`: ([])\n · pr ·  Sy · _Int · ,y ·  humble ·  AV ·  []\n  *(init: \xa0 · .\n\n · \ufeff\n\n · . ·  further)*
- `query S`:  shy ·  eager ·  upfront ·  pulling ·  quirky ·  loosely ·  orchestrated ·  innocent  *(init: ReadWrite · -review ·  editorial · _and · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n)*
- `query S_z`:  eager ·  itch ·  shy ·  heated ·  eius ·  upfront ·  DIY ·  mash  *(init: ReadWrite · okit · -review · ört · _and)*
- `query R`:  customers ·  customer ·  arts ·  clients ·  commissions ·  to · olla ·  manually  *(init: itar · @s ·  blackout · UNT · @m)*
- `query R_z`:  customers ·  customer ·  to ·  arts ·  commissions ·  buyers ·  clients · Postal  *(init: _hp · _consumer ·  Consumer ·  BLACK ·  blackout)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.56, h11)
-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.68, h11)
-  does binary options brokers make money⏎⏎Instant⟦ payments⟧  →  ⟪Gain⟫ up  (0.69, h11)
-  5 6 18 Next⏎⟦"⟧  →  ⟪Hell⟫'s  (0.45, h11)
-  properly functional and avoid accumulating damaged proteins.⟦ This⟧  →  ⟪•⟫ E  (0.31, h10)
-  for Problem-Oriented Policing⏎⏎⟦Power⟧  →  ⟪201⟫5  (0.45, h11)

#### L4 kv5 c1 (head h10) — work 0.016, rate 0.465 | cos(k, init)=0.33, cos(q, init)=0.39, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`: */\n\n · ")]\n · ="">\n · ">\n\n ·  */\n\n · *)\n\n · "]\n · />.\n\n  *(init: ,\n\n\n\n ·  Ann · \n  \n ·  Kardashian ·  ann)*
- `key S_z`: />.\n\n · ','=',' · еч · """)\n · .dart · -->\n\n · ")]\n · (define  *(init:  dej · stash ·  Linkedin ·  crossword · 今)*
- `key R`: apa · “He · ITER · ITA · ?” · ”? · kit ·  Cubs  *(init:  :( · otope · asn ·  Monaco · otts)*
- `key R_z`:  Tuesday · wer · apa · ((- · !!!!\n\n ·  Cubs · ocop ·  wedding  *(init:  :( · Given ·  Autism ·  Monaco ·  Artist)*
- `query S`:  hopefully ·  murky ·  brilliant ·  bleak ·  fortunate ·  yeah ·  staunch ·  keen  *(init:  inspiration ·  lovely · 人 ·  strangers ·  Heavenly)*
- `query S_z`:  fortunate ·  staunch ·  hopefully ·  murky ·  lust ·  omnip ·  keen ·  fucking  *(init:  blessed · _people ·  tutti · neath · 人)*
- `query R`:  underwater ·  either ·  practically ·  that ·  live ·  essentially ·  astronomical ·  which  *(init:  trivia ·  infinity ·  colored ·  living ·  richest)*
- `query R_z`:  that ·  practically ·  underwater ·  the ·  either ·  essentially ·  astronomical ·  oxygen  *(init:  trivia ·  infinity ·  help ·  creatures ·  shade)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  art about the need for a more educated America.⏎⏎⟪We⟫ couldn't
-  of space inside the desktop.⏎⏎IKEA hunting⏎⏎⟪I⟫ went to
- The lights are on⏎⏎What's Happening⏎⏎⟪The⟫ Biggest Stories
-  come home at night. You call the police.⏎⏎⟪We⟫ turn to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ynamics and control of proteostasis⏎⏎⟦Each⟧  →  ⟪•⟫ E  (0.53, h10)
-  I'm all for solar power. I⟦ just⟧  →   all for solar power. I⟪ just⟫ want  (0.50, h10)
-  to sort it out. In the event⟦ that⟧  →   it out. In the event⟪ that⟫ the  (0.61, h10)
-  each year.4 Growth in tourism,⟦ however⟧  →  .4 Growth in tourism,⟪ however⟫,  (0.59, h10)
-  comment on the security aspect of it,⟦ but⟧  →   the security aspect of it,⟪ but⟫ since  (0.62, h10)
-  531 530 PART IV HIG⟦HER⟧  →  ⟪Gain⟫ up  (0.64, h10)

#### L4 kv5 c15 (head h11) — work 0.015, rate 0.454 | cos(k, init)=0.67, cos(q, init)=0.78, cos(k, q)=+0.37

**Lens reads (trained; init in parentheses):**

- `key S`:  dangerous ·  disasters ·  dangers ·  violence ·  threats ·  catastrophe ·  danger ·  threaten  *(init:  bomb ·  vulnerabilities ·  Bomb ·  disasters ·  bombs)*
- `key S_z`: Danger ·  disasters ·  Violence ·  dangers ·  violence · juries ·  shocks ·  hazard  *(init:  bomb ·  vulnerabilities ·  Bomb ·  bombs · bomb)*
- `key R`:  severity ·  perpetrated ·  inflicted ·  Prevention ·  Severity · -ca ·  mild ·  prevention  *(init:  deton · fatal ·  deadliest ·  lethal ·  devastating)*
- `key R_z`:  perpetrated ·  Prevention ·  inflicted ·  prevention ·  escalate · -ca ·  severity ·  exacerbated  *(init:  deton ·  Prevention · fatal ·  explosives ·  terrorism)*
- `query S`:  dangerous ·  dangers ·  harmless ·  severe ·  deadliest ·  lethal ·  deadly ·  terrorism  *(init:  dangerous ·  threat ·  lethal ·  terrorists ·  violent)*
- `query S_z`:  harmless ·  deadliest ·  dangers · >alert ·  dangerous ·  Terrorism ·  severe ·  lethal  *(init:  terror ·  victims ·  threat ·  deadliest ·  victim)*
- `query R`: Severity ·  severity ·  trauma ·  Severity ·  hazards · severity ·  fatalities ·  victims  *(init:  victims ·  fatalities ·  Deaths ·  Victims ·  victim)*
- `query R_z`:  trauma · Severity ·  severity ·  fatalities · severity ·  terrorism ·  Severity ·  hazards  *(init:  victims ·  fatalities ·  Victims ·  Deaths ·  victim)*

**Top keys:**

-  the place of clean air. The house was on⟪ fire⟫!⏎Rec
- As 2018 draws to a close, cybersecurity⟪ breaches⟫ continued unab
-  to increased opportunities for, and incidences of,⟪ crime⟫. Indeed
- .⏎⏎The Gandhi I knew would have said that sexually⟪ assaulted⟫ females should
- . Brain injury can occur when the head has been⟪ struck⟫ usually by
-  convincing a bar or restaurant owner that the risk of⟪ illness⟫ is small
-  to help them get back on their feet from the⟪ earthquake⟫ and chol
- .⏎⏎Treatment is initially directed to halting any acute⟪ infection⟫ by the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  evils that ⏎      lurk inside will⟦ be⟧  →   be ammended so the⟪ evils⟫ that  (0.46, h11)
- , it is unlikely you would die from⟦ it⟧  →   luck, you did get salmon⟪ella⟫,  (0.26, h11)
-  (e.g., robbery, burglary)⟦ in⟧  →   economic crimes (e.g.,⟪ robbery⟫,  (0.20, h11)
-  treating the symptoms, leaving the gaping wound⟦ untouched⟧  →   the symptoms, leaving the gaping⟪ wound⟫ untouched  (0.78, h11)
-  of Ventus, some sudden pain was⟦ brought⟧  →   of Ventus, some sudden⟪ pain⟫ was  (0.90, h11)
-  on their feet from the earthquake and chol⟦era⟧  →   feet from the earthquake and chol⟪era⟫ epidemic  (0.49, h10)

### L4 kv6

#### L4 kv6 c38 (head h13) — work 0.078, rate 0.546 | cos(k, init)=0.34, cos(q, init)=0.28, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  Harbour ·  essence ·  mentality ·  hopefully ·  vivid ·  orthodox ·  contrasting ·  analys  *(init:  operate ·  altering ·  circulated ·  foul ·  operates)*
- `key S_z`:  Harbour ·  toi ·  analys ·  tong ·  goto ·  mismatch · ',\n ·  quint  *(init:  foul ·  altering ·  ing ·  i ·  circulated)*
- `key R`: [sub · kok · ogr · ême · -o · \\\n · enti · erb  *(init:  against ·  Mayer · ard · helm ·  alors)*
- `key R_z`: -o ·  Ag · enti · [sub · ême · ogr · erb · Ag  *(init:  alors ·  Mayer · helm ·  strike · (est)*
- `query S`:  argues ·  speculate ·  speculated ·  argue ·  opportunity ·  operate ·  soak ·  healer  *(init:  emb ·  helping · Organ ·  organ ·  dangerous)*
- `query S_z`:  soak ·  argues ·  healer ·  soaking ·  argue ·  speculate ·  pressured ·  easily  *(init:  emb ·  pasta · Organ · bringing · -con)*
- `query R`:  table ·  with · -- ·  saying · --- ·  theory · worth ·  in  *(init: alien · science · agem · .cleaned · order)*
- `query R_z`: -- ·  table ·  with ·  saying ·  in ·  that · --- ·  theory  *(init: alien · .cleaned · ة ·  meme · science)*

**Top keys:**

-  thrive due to the abundant supply of cheap timber paired⟪ with⟫ relatively cheap
-  a person who directs, guide and teaches the necessary⟪ habits⟫ for winning
-  were to ever learn about it, it would be⟪ chaos⟫.⏎     
- ists⏎⏎This guide addresses tourist crime, beginning by⟪ describing⟫ the problem
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
- as in a whiplash injury) without direct⟪ external⟫ trauma to
-  voice sounded as if it was ringing right inside my⟪ head⟫. Being
-  It led to customer loss, legal actions and shareholder⟪ revolt⟫. There

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.90, h13)
- Salivary Stones⏎⏎Salivary⟦ stones⟧  →  ⟪Select⟫ Page  (0.79, h13)
- Minimum deposit⏎only $10⏎Minimum⟦ option⟧  →  ⟪Gain⟫ up  (0.74, h13)
-  care, but no warranty, express or⟦ implied⟧  →  ⟪Learn⟫ About  (0.73, h13)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.86, h13)
-  growth⏎⏎Physiologic gynecom⟦ast⟧  →  ⟪G⟫yn  (0.69, h13)

#### L4 kv6 c73 (head h13) — work 0.056, rate 0.439 | cos(k, init)=-0.04, cos(q, init)=0.41, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe ·  hopefully ·  ironically ·  arguably ·  desperately ·  purposely · maybe · nThe  *(init:  the · ...">\n · __))\n · %"),\n · ,),\n)*
- `key S_z`: -ce ·  it ·  \u200b\u200b ·  btw ·  purposely ·  ironically · \tthat · \tthe  *(init:  the ·  The · the · The ·  THE)*
- `key R`: ember · "... ·  ¦\r\n ·  Ink ·  slightest ·  EXPRESS ·  ¦\n · ippo  *(init:  faces · ses ·  beginning · _faces ·  slightest)*
- `key R_z`:  Ink · )))\n · \t    ·  "( ·  ¦\n ·                \n · ">\n ·   \n  *(init:  beginning ·  faces · __, · _faces ·  Ark)*
- `query S`:  hum ·  precarious ·  burgeoning ·  VERY ·  prosper ·  merely ·  thereafter ·  ostensibly  *(init: perhaps ·  nowhere ·  anywhere ·  perhaps ·  wholly)*
- `query S_z`:  hum ·  prosper ·  precarious ·  thereafter ·  albeit ·  VERY ·  thereby ·  Sevent  *(init: perhaps ·  semi · \tthe · 外 ·  pertaining)*
- `query R`: eenth · ti · \xa0 · mes · (s · ... ·  objectively · ned  *(init: \n ·  latest · ... ·  we ·  office)*
- `query R_z`: eenth · ti · ... · \t   ·  Newest · mes · -dependent · (s  *(init:  we · \n · ... · ...... · ....)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  which nothing, not even light, can escape.⟪ The⟫ theory of
-  and then it happened". ⏎⏎Two guys from⟪ the⟫ Dallas area

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 0⏎up to 92%⏎Minimum⟦ deposit⟧  →  ⟪Gain⟫ up  (0.73, h13)
- can do". I firmly believe that “⟦Ay⟧  →  ⟪Ay⟫iti  (0.69, h12)
- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.90, h13)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  ⟪Crow⟫dfunding  (0.77, h13)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.86, h13)
-  enthusiastic support of the Saskatchewan government, the⟦ Canadian⟧  →  ⟪Canadian⟫ high  (0.68, h12)

#### L4 kv6 c47 (head h12) — work 0.030, rate 0.481 | cos(k, init)=-0.20, cos(q, init)=0.58, cos(k, q)=+0.53

**Lens reads (trained; init in parentheses):**

- `key S`: .Ch · 函数 ·  scientific ·  brit · .MIN · Philip · !. ·  programming  *(init:  })\n\n\n · "}\n\n · '))\n\n\n · })\n\n\n · )'],\n)*
- `key S_z`: .MIN · .VAL · licer ·  Mathematic · )))) · !. · -. · ?.  *(init: "}\n\n · }"\n\n · __)\n\n ·  })\n\n\n · ?\n\n)*
- `key R`: ordion · nation · nas · @mail · atom ·  Niet · common · as  *(init: rier ·  passed · ]¦[ · ressing · )][)*
- `key R_z`: nation ·  Niet · @mail ·  bson ·  latin · atom · national · international  *(init:  passed · rier · ressing ·  off · )][)*
- `query S`: "}\n\n · ']}\n · ")} · ())))\n · "]\n\n · ))))\n\n · )}\n\n · ()]\n\n  *(init:  })\n\n\n · "}\n\n · })\n\n\n · ']))\n\n · ()))\n\n)*
- `query S_z`: "}\n\n · ！」 · ())))\n · ")} · __()\n · ()]\n\n · "]\n\n · ()")\n  *(init: ANTE · ูล · ?\n\n · "}\n\n ·  })\n\n\n)*
- `query R`:  furthermore · following · optic · ohl ·  preferably ·  dinosaurs ·  also ·  Wit  *(init: ajar ·  Aires · ihn ·  pri · asley)*
- `query R_z`:  dinosaurs ·  Wit · optic ·  preferably ·  especially ·  furthermore · ohl · following  *(init:  pri · ajar · _timer · ihn · asley)*

**Top keys:**

-  data) until there is a result that coincides⟪...⟫then use
- proteostasis.⏎⏎We are conducting our research⟪ ⟫primarily
- . Click here to read our full website disclaimer.⏎⏎⟪Calculate⟫ your Daily
-  is in USA. I need to connect to a⟪ Server⟫ there in
-  Mixture Test⏎⏎Test Instructions :⏎⏎1. The⟪ Test⟫ is 
-  your house. Immediately you call the police.⏎⏎You⟪’ve⟫ been rear
- 2007;13(3):520.⏎AMA⟪ Johnson⟫ JR.
- . Wampler, PhD⏎In Creole⟪ kap⟫ab 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Trade War? But Trump is also playing⟦ with⟧  →  ? But Trump is also playing⟪ with⟫ fire  (0.76, h12)
-  loud partying next door that keeps you⟦ up⟧  →  ing next door that keeps you⟪ up⟫ into  (0.68, h12)
-  is, that we have unveiled the power⟦ of⟧  →   that we have unveiled the power⟪ of⟫ LET  (0.52, h12)
-   I actually found myself enjoying every minute⟦ of⟧  →   actually found myself enjoying every minute⟪ of⟫ this  (0.58, h12)
-  relationship based on common values and was characterized⟦ by⟧  →   on common values and was characterized⟪ by⟫ deep  (0.72, h12)
-  generating reasonable returns and whose value is greater⟦ than⟧  →   returns and whose value is greater⟪ than⟫ that  (0.46, h12)

#### L4 kv6 c53 (head h12) — work 0.030, rate 0.583 | cos(k, init)=0.21, cos(q, init)=0.50, cos(k, q)=+0.66

**Lens reads (trained; init in parentheses):**

- `key S`:  dope ·  ironically ·  too ·  bucks ·  Too ·  basically ·  already ·  souvent  *(init: (""), · romo · Reports · ']], · :"))*
- `key S_z`: ndo ·  to ·  dope ·  too ·  Exclusive · <tr ·  souvent · \tthat  *(init:  Commerce · Reports · php · ]',\n · (""),)*
- `key R`: anh ·  ...\n · oppins ·  [… · &amp · resco · lä · ritt  *(init: x · Node · gba · esda ·  Beit)*
- `key R_z`: .% · .Control · anh ·  POSSIBILITY · _CY · \tO · .unbind · _CHARACTER  *(init: Node · .Threading · x · esda ·  Luxembourg)*
- `query S`:  basically ·  largely ·  yeah ·  ironically ·  oddly ·  supposedly ·  understandably ·  weird  *(init:  widely ·  mainly ·  pioneering ·  pioneer ·  immigrants)*
- `query S_z`:  ironically ·  yeah ·  basically ·  supposedly ·  reportedly ·  oddly ·  roam ·  largely  *(init:  widely · igrants ·  immigrants ·  pastors ·  richest)*
- `query R`:  Controlled ·  controlled · contrib ·  › ·  Restricted ·  slender · \x80\x99 ·  downtown  *(init: ereo ·  \n ·  organised ·  pel · yen)*
- `query R_z`:  Controlled · \x08 ·  controlled ·  Restricted ·  slender ·  LA ·  fiber · Advisor  *(init:  pel ·         \n ·                   \n · ereo ·                  \n)*

**Top keys:**

- Increased behavioral deterioration occurs and the person may be believed⟪ to⟫ have a
-  those Using, Abusing and thinking about taking over⟪ the⟫ counter items
-  Migration', as I don't see how PHP fits⟪ into⟫ the equation
-  thrive due to the abundant supply of cheap timber paired⟪ with⟫ relatively cheap
-  fire but filled with a column of smoke that seemed⟪ to⟫ come in
-  into anything.⏎I am disappointed due to the fact⟪ that⟫ my worldly
- . "i know you're here! its amazing⟪ how⟫ you kick
-  is a horrible coach. The word coach in reference⟪ to⟫ him is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  filled with a column of smoke that seemed⟦ to⟧  →   a column of smoke that seemed⟪ to⟫ come  (0.74, h12)
- -speaker, eighty million people were deprived⟦ of⟧  →  , eighty million people were deprived⟪ of⟫ independent  (0.60, h12)
- .⏎⏎Your children’s bicycles are stolen out⟦ of⟧  →   children’s bicycles are stolen out⟪ of⟫ your  (0.75, h12)
- . Are there any popular books you refuse⟦ to⟧  →   there any popular books you refuse⟪ to⟫ read  (0.61, h12)
-  deterioration occurs and the person may be believed⟦ to⟧  →   and the person may be believed⟪ to⟫ have  (0.78, h12)
-  activity? Whether that be in the guise⟦ of⟧  →   Whether that be in the guise⟪ of⟫ using  (0.55, h12)

### L4 kv7

#### L4 kv7 c107 (head h14) — work 0.060, rate 0.476 | cos(k, init)=0.32, cos(q, init)=0.73, cos(k, q)=+0.50

**Lens reads (trained; init in parentheses):**

- `key S`: ===========\n ·  Generates · .This ·  Okay ·  Accordingly ·  vm ·  Disconnect ·  spacious  *(init: ]'). · ')]\n · ").\n · )).\n · '))\n)*
- `key S_z`: ===========\n ·  ¦\n · Turning · ：\n\n · ：\n · .This ·  Generates ·  votre  *(init: tbody · ]'). · '). ·  ==== · ’.)*
- `key R`:  FULL ·  said · \xa0 ·  saturated ·  saying ·  People ·  where ·  says  *(init: installer · #. ·  fierc ·  selves ·  dawn)*
- `key R_z`:  FULL ·  says ·  where ·  people ·  People ·  that ·  saying ·  Tus  *(init: installer ·  dawn ·  fierc ·  virtually ·  Dist)*
- `query S`:  hopefully ·  patch · ´s ·  eds ·  soak ·  sincerely ·  Patch ·  innocent  *(init:  lately ·  Short ·  Earlier ·  arguably ·  recently)*
- `query S_z`: ´s ·  eds ·  soak ·  alors ·  Patch ·  patch ·  haben ·  votre  *(init:  \xad · ──────── · left · &nbsp ·  Earlier)*
- `query R`:  really ·  terms · -box · tractor · -colored ·  breath · ue · asks  *(init: \xa0 · thus · \n\n · : ·  thus)*
- `query R_z`:  really ·  vraiment · -box ·  terms ·  Ba ·  butt · prising ·  quarters  *(init: \n\n · thus · : ·  quarters ·  further)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
- hi ("concentration") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan term
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 13(3), 520.⏎⏎To⟦ the⟧  →  ⟪⏎⏎⟫Volume  (0.63, h15)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.70, h14)
-  and order of the community.⏎⏎The American⟦ Heritage⟧  →  ⟪Why⟫ “  (0.46, h14)
-  for Guillermo’s Furniture Store to thrive⟦ due⟧  →  ⟪Gu⟫ill  (0.59, h14)
-  from each other and from other flowers.⏎⏎⟦   ⟧  →  ⟪The⟫ Difference  (0.48, h14)
- ? Would soy balance me out?⏎no⟦ reactions⟧  →  ⟪S⟫oya  (0.51, h14)

#### L4 kv7 c36 (head h14) — work 0.018, rate 0.395 | cos(k, init)=0.36, cos(q, init)=0.76, cos(k, q)=+0.48

**Lens reads (trained; init in parentheses):**

- `key S`: featured · NOT · FIXME ·  JAN ·  GOLD · Editor · ='# · Watch  *(init: -url · ictured · Watch · (Photo · {:)*
- `key S_z`: featured · ='# · <style · .gold · Fill · =search · FIXME ·  rss  *(init: ictured · -url · _-_ · {: · (This)*
- `key R`:  sinc · else · anine ·  eds · ife · lobals · iego ·  '&'  *(init: quette ·  Getty · .ly · ub · opic)*
- `key R_z`: else ·  sinc · iterator · .blue ·  nl · idebar · ,module · ↑  *(init: quette ·  Getty · 403 ·  orange · 253)*
- `query S`: .\n\n\n\n\n\n\n\n\n\n · "?>\n · .…\n\n ·  !\n\n · ← · ......\n\n ·  […]\n\n ·  gep  *(init:  !\n\n ·  🙂\n\n ·  😉\n\n · .\n\n\n\n\n\n\n\n\n\n · .''\n\n)*
- `query S_z`: .\n\n\n\n\n\n\n\n\n\n · ← ·  gep · "?>\n · .…\n\n · >Title · 邮箱 ·                 \n\n  *(init: !</ · -[ · "?>\n · {{{ ·  gep)*
- `query R`: antha · # · NS · <- · ': ·  Topic · *: ·  Subjects  *(init: \xa0\xa0\xa0 · ny · \xa0\n · \xa0\xa0 · \xa0\xa0\xa0\xa0)*
- `query R_z`: NS ·  NN · :N · # ·  NS · antha ·  Categories · <-  *(init: \xa0\xa0\xa0 · ny · \n\n\n\n\n\n\n\n\n ·  Categories · \xa0\xa0)*

**Top keys:**

- August 3, 2013) - News⟪ -⏎⟫Switch Lights
-  : 21 Minutes ago!⏎⏎The Fiery Cross⟪ Reviews⟫⏎⏎ 
-  Shiritsu Ebisu Chuugaku — solarblade⟪ @⟫ 6
- ite this article as:"Communication and Individual Perception,"⟪ in⟫ The Business
-  Johnson JR. Escherichia coli Cluster Evaluation⟪.⟫ Emerg
- ?⏎⏎Five things business owners need to know about valuation⟪⏎⏎⟫Read time
-  legal issue and/or a location⏎⏎Find a Lawyer⟪⏎⏎⟫More Options
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- -forecasting/⏎⏎Other suggestions?⏎⏎share⟦¦⟧  →   the 2-minute tour ×⟪⏎⏎⟫In  (0.68, h14)
-  thank you, Indian Idol!⏎⏎⏎megan⟦ said⟧  →   02, 2008⟪⏎⏎⟫Why  (0.34, h14)
- improve this question⏎⏎9 Answers ⟦9⟧  →   this question⏎⏎9 Answers ⟪9⟫⏎⏎  (0.65, h15)
-  transit.⏎⏎Some common manifestations of ด⟦ู⟧  →  Some common manifestations of ด⟪ู⟫ด  (0.84, h15)
- , you'll find more options.⏎⏎share⟦¦⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (0.31, h15)
- , such as calling foreign. will be⟦ updated⟧  →   as calling foreign. will be⟪ updated⟫ as  (0.58, h15)

#### L4 kv7 c117 (head h14) — work 0.017, rate 0.495 | cos(k, init)=0.57, cos(q, init)=0.83, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably ·  therefore ·  consequently ·  adequately ·  extremely ·  essentially ·  obviously ·  themselves  *(init: cite · DataType ·  attacked ·  emotions ·  exclaimed)*
- `key S_z`:  '). · `). · %) ·  adequately ·  themselves · ”) ·  ""). ·  NotImplementedError  *(init: cite · !</ · .</ · DataType · .fromString)*
- `key R`: ». · 。\n\n · NAL · zf · ourt · zoek · LOUD ·  Firstly  *(init: lator · :\n\n · .\n\n ·  About · inem)*
- `key R_z`: 。\n\n · sal ·  Firstly · zf · /.\n\n · NAL · .Pe · UserID  *(init: .\n\n · :\n\n ·  About · "),\n\n · lator)*
- `query S`: :])\n ·  {}'. · */\n · """. · )]. · “. · )]\r\n · .".  *(init: “. · %). · .". · ]'). ·  {}'.)*
- `query S_z`: """. ·  {}'. · %. · ']. · ()]. · “. · {}'. · ”.  *(init: ”. · “. · %). · `). · %.)*
- `query R`: :\n\n · xit · gether ·  :\n\n · UCT ·  🙂\n\n · –\n\n · \xa0  *(init: :\n\n · \xa0 ·  :\n\n · \xa0\xa0 · \xa0\xa0\xa0)*
- `query R_z`:  However · {\n\n ·  🙂\n\n · .cbo ·  ""\n\n · ：\n\n ·  "." · \t\n\n  *(init: :\n\n ·  However · ：\n\n ·  "." · \ufeff\n\n)*

**Top keys:**

-  not worth it, simply to make a better cocktail⟪.⏎⏎⟫Cock
-  to disagree,' settling their differences as friends and allies⟪.⏎⏎⟫    At
-  to discuss their response to this threat to their security⟪.⏎⏎⟫Military changes
-  facts about sustainable fisheries and farmed seafood, etc⟪.⏎⏎⟫haag
-  symptoms of stones, will vary from individual to individual⟪.⏎⏎⟫The block
-  I thought the following claim sounds bit out of character⟪.⏎⏎⟫The Gandhi
-  you can follow same process on any other client too⟪.⏎⏎⟫  
-  post, but that the information can be really useful⟪).⏎⏎⟫I come

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to increase labor rates as well as costs⟦.⟧  →   sell similar products at lower prices⟪.⏎⏎⟫In  (0.55, h14)
-  further withdrawal headache develops, and so on⟦.⟧  →   coffee - a caffeine withdrawal headache⟪.⏎⟫You  (0.47, h14)
-  do, and no harmful changes is determined⟦.⟧  →   your body needs even while searching⟪.⏎⏎⟫G  (0.22, h14)
-  well and not create false expectations through it⟦.⟧  →   strong and receptive to your content⟪.⏎⏎⟫As  (0.20, h14)
- ier's defensive skills have been rapidly declining⟦.⟧  →  , whose range continues to decline⟪.⏎⏎⟫R  (0.30, h15)
- ,000 eggs has the salmonella bacteria⟦.⟧  →   simply to make a better cocktail⟪.⏎⏎⟫C  (0.45, h14)

#### L4 kv7 c2 (head h15) — work 0.014, rate 0.565 | cos(k, init)=0.28, cos(q, init)=0.35, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`: nox · دي · entin · uxe · &D · #, · apel ·  denomin  *(init: onne · ryn · _coeffs · REA · iska)*
- `key S_z`: nox · دي · entin · inand · #, · +') · apel · edor  *(init: onne · inite · onta · adius · _accel)*
- `key R`:  gilt · nement · iego · ationToken · odial ·  Observable · ."\n\n\n\n · sse  *(init:  Passed · .Sm · ailer · aseline · aler)*
- `key R_z`:  bt ·  gilt · .EMAIL · ationToken · _icons · ."\n\n\n\n · _circle · _dec  *(init:  Passed · _Get ·  passed · 095 · 096)*
- `query S`: )'],\n · ')}\n · \')")\n ·  )),\n · ']}\n · "},\n · ")},\n · })\n\n\n  *(init: )'],\n · ')}\n · ))):\n · ')):\n ·  )),\n)*
- `query S_z`: "};\n · )'],\n · )],\n ·  )),\n · ')}\n · "},\n · '},\n · ],\r\n  *(init: уст · ')):\n · ":{\n · '):\r\n · "]:\n)*
- `query R`:   \n\n\n ·   \n ·    \n ·  recur · [\n · \r\n · \n  \n · enas  *(init: ?;\n · {\n ·  &\n ·  \\\\\n · ivery)*
- `query R_z`:   \n ·    \n ·   \n\n\n · \n        \n ·  grp ·  recur · \n  \n ·   \r\n  *(init: {\n ·  \\\\\n ·  ix · .{ ·  {\n)*

**Top keys:**

- 0⏎    • Component/s: None⏎   ⟪ •⟫ Labels:⏎⏎⏎
-  of 22kgs. of rice is Rs⟪.⟫ 572
-  and verify transactions, as well as to be able⟪ to⟫ control the
-  This act marked the beginning of a relationship based on⟪ common⟫ values and
-  Orchidaceae family. Lilies are part⟪ of⟫ the genus
-  You call the police.⏎⏎You hear a woman screaming⟪ in⟫ terror at
-  mean by 'PHP Email Migration', as I don⟪'t⟫ see how
-  Head office is in USA. I need to connect⟪ to⟫ a Server

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  justice. This is what the police represent⟦.⏎⏎⟧  →   This is what the police represent⟪.⏎⏎⟫The  (0.58, h15)
-  can the letters of the word ‘B⟦LOAT⟧  →   letters of the word ‘B⟪LOAT⟫ING  (0.87, h15)
-  settling their differences as friends and allies.⏎⏎⟦   ⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.19, h15)
- : None⏎    • Labels:⏎⏎⏎     ⟦ I⟧  →  Uploaded⟪ image⟫ for  (0.33, h15)
- , onions and the true lilies.⏎⏎⏎⟦   ⟧  →   their elegant, showy flowers⟪.⟫ Both  (0.22, h15)
-  same process on any other client too.⏎⏎⟦ ⟧  →   on any other client too.⏎⏎⟪ ⟫   (0.36, h15)

### L9 kv0

#### L9 kv0 c92 (head h0) — work 0.239, rate 0.452 | cos(k, init)=0.26, cos(q, init)=0.43, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  sparkle ·  Helping ·  shimmer ·  colourful ·  Quickly ·  Sho ·  summar · :The  *(init:  meticulously ·  proliferation ·  longitudinal ·  unanimous ·  tirelessly)*
- `key S_z`: ("""\n ·  ================================================= ·  Brigham ·  ;;\n ·  __________________ · _;\n ·  OMIT · ===========\n  *(init:  kinase ·  tqdm ·  whisk ·  seismic ·  longitudinal)*
- `key R`: oretical ·  outset · mite · apo · atri · oph · Aff · çon  *(init: monic · \xa0 · hap ·  hence ·  :\n\n\n\n)*
- `key R_z`: _estimators · (eval · con ·  flush ·  outset · .scal · ERVICE ·  Slim  *(init:  Therefore ·  hence · monic ·  Hence ·  :\n\n\n\n)*
- `query S`:  hopefully ·  abound ·  largely ·  squarely ·  vastly ·  freaking ·  understandably ·  arguably  *(init:  abound ·  understandably ·  blockbuster ·  onslaught ·  notoriously)*
- `query S_z`:  squarely ·  abound ·  whim ·  sheer ·  shimmer ·  hopefully ·  somehow ·  supposedly  *(init:  Shutterstock ·  brilliance ·  overshadow ·  plateau ·  abound)*
- `query R`:  over ·  [ ·  when ·  only ·  *** ·  provided ·  Over ·  opportunities  *(init: . · .\n\n · :\n\n · itious ·  that)*
- `query R_z`:  *** ·  over ·  only ·  provided ·  when · .\n\n ·  [ ·  providing  *(init: . · .\n\n · itious ·  that ·  but)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  have not come across a song that IS tied to⟪ the⟫ series and
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.95, h0)
- ;13(3):520. doi⟦:⟧  →  ⟪⏎⏎⟫Volume  (0.82, h1)
-  dynamics and control of proteost⟦asis⟧  →  ⟪•⟫ E  (0.78, h1)
- 0⏎up to 92%⏎Minimum⟦ deposit⟧  →  ⟪Gain⟫ up  (0.88, h0)
-  a security flaw in Facebook’s “View⟦ As⟧  →  ⟪Cy⟫ber  (0.83, h0)
-  retail, travel, and CPG industries⟦.⏎⏎⟧  →  ⟪Not⟫ So  (0.79, h1)

#### L9 kv0 c117 (head h1) — work 0.023, rate 0.478 | cos(k, init)=0.05, cos(q, init)=0.36, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`:  &# · ód · و · \\_ ·  / ·  \xa0 ·  –\n\n · \n\n\n\n\n\n\n\n\n  *(init:  tool ·  tech ·  he · tech ·  Tool)*
- `key S_z`:  &# · ][/ · ód ·  / · /dom · oom · ::* · ecom  *(init: tech · who · ,it ·  he · jr)*
- `key R`: urf · }}\n\n ·  ¦\n\n · ocking · ?\n\n\n\n ·  &# · ¦\n\n · ...\n\n\n  *(init: ’s · ’re ·  himself · inaire · ’S)*
- `key R_z`: }}\n\n ·  ¦\n\n · ocking · ']\r\n\r\n · ¦\n\n · \n\n    \n · xDF · ]]\n\n  *(init: ’s ·  STR · ’re · STR · '_)*
- `query S`: """\r\n\r\n · """\n\n · */\n\n · ...\n\n\n\n\n\n · '))\n\n\n · """\n\n\n · ")\n\n\n · })\n\n\n  *(init: ######################################## ·  baseUrl · ######################################################################## · ################################ · ='#)*
- `query S_z`: """\r\n\r\n · """\n\n · ...\n\n\n\n\n\n · */\n\n · ,...\n\n · """\n\n\n · "\n\n\n · '''\n\n  *(init: ################################ · -tab · builtin ·  baseUrl · updated)*
- `query R`: ircles · owa · -error · hurst · ipop ·  Him · amina ·  Into  *(init: —he · oir ·  his · nop · ,.)*
- `query R_z`: -error · ircles · 】 · RunLoop · )-( · '): · .error ·  cm  *(init: —he · 。 · ,. · . · —with)*

**Top keys:**

-  Brothers Studios, LLC is pleased to announce the launch⟪ of⟫ their 
- frames to roughly gauge bias of market now. Similarly⟪,⟫ if we
- 's not provable using this specific reference.⏎⏎3⟪)⟫ "No
-  questions to help you analyze your local problem. Finally⟪,⟫ it provides
- Hadoop Common'⏎  1. Hadoop⟪ Common⟫⏎ 
- -samutpada · Karma⏎⏎Practices⟪ and⟫ Attainment
-  vehicle leaves the scene. You call the police.⏎⏎⟪You⟫ hear a
-  Evil Organization⏎Author / Cherubim⏎Translated⟪ by⟫: A

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and in the case of the Sanskrit⟦,⟧  →   the first syllable, sh⟪i⟫,  (0.29, h1)
-  block. The second method in invoked when⟦ a⟧  →   invoked when a datanode⟪ confirms⟫ the  (0.36, h1)
- 2 producing more than $100 billion in⟦ revenues⟧  →   supporting 204 million jobs,⟪2⟫ producing  (0.80, h1)
-  many as three generations. These are spaced⟦ every⟧  →   be seen approximately nine to eleven⟪ weeks⟫ later  (0.13, h1)
-  about who played the best; it's⟦ about⟧  →   is not about who played the⟪ best⟫;  (0.30, h1)
-  - News -⏎Switch Lights⏎⏎The lights⟦ are⟧  →  ⟪The⟫ Biggest  (0.45, h1)

#### L9 kv0 c89 (head h1) — work 0.020, rate 0.509 | cos(k, init)=0.21, cos(q, init)=0.24, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`:  sparkle ·  showroom ·  hinted ·  obtains ·  HUGE ·  lightweight ·  mimic ·  booze  *(init:  ks ·  creams · +'\\ ·  iz ·  vz)*
- `key S_z`: _counters ·  zenith ·  blacks ·  dbName ·  chests ·  sweetheart ·  crusher ·  mimic  *(init: +'\\ ·  ks · otland ·  thermo ·  iz)*
- `key R`:  ante ·  but ·  and · ieee ·  gaz ·  antim · appe · and  *(init:  alone ·  or ·  and · resp ·  Alone)*
- `key R_z`:  ante ·  antim · ipo · Turkey · ieee · appe ·  BAT ·  turkey  *(init:  and ·  alone ·  or · resp ·  AND)*
- `query S`:  freaking ·  basically ·  arguably ·  supposedly ·  mostly ·  abound ·  quite ·  largely  *(init:  hopefully ·  traditionally ·  mainly ·  mostly ·  unfortunately)*
- `query S_z`:  frivol ·  soaking ·  clums ·  geared ·  sill ·  quite ·  sized ·  lust  *(init:  tolerate ·  curtain ·  sometimes ·  inquire · tributes)*
- `query R`: ...\n · .\n ·  also ·  as ·  ` ·  both · :\n ·  "  *(init: vers · ached ·  second ·  Secondly · Second)*
- `query R_z`: .\n · ...\n ·  as ·  also ·  ` ·  both · .\n\n ·  whatever  *(init: ached ·  fixes · vers ·  Secondly ·  Low)*

**Top keys:**

- , rather than provide power lines and large-scale alternating⟪ current⟫ power production
- SH is released at the start of the menstrual cycle⟪;⟫
-  in a way that it can connect to the current⟪ source⟫ Imap
- ably detect additional differences, thereby improving resolving power (⟪2⟫). Third
- use solar energy. I knew that solar panels provide⟪ DC⟫ energy,
-  good to know at least one person from Napan⟪ee⟫ has,
-  arms out, small wiggles from side to⟪ side⟫ to maintain
-  about a gun analogy. ⏎⏎EA is a⟪ shotgun⟫. They

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  year. These reach adulthood from early June⟦ to⟧  →  . These reach adulthood from early⟪ June⟫ to  (0.87, h1)
-  build 30 in Atlanta and only two⟦ in⟧  →   able to build 30 in⟪ Atlanta⟫ and  (0.54, h1)
-  their profile with words like "expert"⟦ and⟧  →   peppers their profile with words like⟪ "⟫expert  (0.50, h1)
-  and in the case of the Sanskrit⟦,⟧  →   the first syllable, sh⟪i⟫,  (0.29, h1)
-  swelling into false bulbs that grow leaves,⟦ or⟧  →  tes and their roots grow either⟪ horizontally⟫,  (0.65, h1)
- logical indicators from the transits point to⟦ sadness⟧  →   forecast? Can it look happy⟪?⟫ Choose  (0.67, h1)

#### L9 kv0 c104 (head h1) — work 0.018, rate 0.471 | cos(k, init)=0.22, cos(q, init)=0.72, cos(k, q)=+0.63

**Lens reads (trained; init in parentheses):**

- `key S`:  blog ·  GDPR ·  blogs ·  journalism ·  rant ·  Insights ·  understandably ·  neuroscience  *(init: _HEADERS · STIT · 408 · ambre · .drawText)*
- `key S_z`: boxed · Blog ·  GUIDE · udos · #endif · ICY ·  journalism ·  welcome  *(init: ++++++++++++++++ · 글 · /thread ·  Komment ·  deb)*
- `key R`: :\n\n · ():\n\n · :\n\n\n ·  :\n\n · ):\n\n ·  :)\n\n ·  ** ·  ):\n\n  *(init: hopefully · ern ·  below · Hopefully ·  Hopefully)*
- `key R_z`:  :)\n\n ·  ):\n\n ·  :\n\n · ():\n\n · ):\n\n ·  Fall ·  WG ·  🙂\n\n  *(init: Hopefully ·  Hopefully · hopefully ·  below ·  fullest)*
- `query S`:  thankfully ·  understandably ·  hopefully ·  offline ·  neuroscience ·  recently ·  GDPR ·  journalism  *(init:  blog · My · !I ·  therefore ·  My)*
- `query S_z`:  offline ·  Recommend ·  Editorial · /features ·  welcome ·  recommends · Seriously ·  GDPR  *(init: JUST ·  EDIT ·  Please · -example · Sorry)*
- `query R`: :\n\n · ：\n\n · :\n\n\n · :\r\n\r\n · ():\n\n · ):\n\n · ']):\n · ]:\n\n  *(init:  please ·  herein · ewith · ，请 ·  reader)*
- `query R_z`: ：\n\n · ']):\n · :\n\n · ]):\n · ]):\r\n ·  :)\n\n · ():\n\n · ):\n\n  *(init:  please · please ·  :)\n\n · .)\n\n ·  PLEASE)*

**Top keys:**

-  news everyone, I will have two blog posts this⟪ week⟫! Because
-  future, though. Let's talk about the recent⟪ past⟫.⏎⏎So
-  for the Sisterhood of the World Bloggers Award⟪ by⟫ ⏎Thanks
-  its liability. Click here to read our full website⟪ disclaimer⟫.⏎⏎Calculate
-  coming months.⏎⏎CSP Daily News spent some time⟪ with⟫ c-store
-  to announce the launch of their Indiegogo⟪ project⟫ for "
- Test Instructions :⏎⏎1. The Test is 1⟪hr⟫ duration.⏎
- 8⏎⏎As 2018 draws to a close⟪,⟫ cybersecurity breaches

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  their primary platform. More information about the⟦ company⟧  →  .⏎⏎More information can be found⟪ at⟫⏎⏎  (0.25, h1)
-  Regulations and Compartmentalization⏎⏎Ac⟦ademic⟧  →  omedical applications.⏎⏎In the News⟪⏎⏎⟫How  (0.71, h1)
- ⏎  4. Moderate activity,⟦ walking⟧  →  3. Light activity, occasional⟪ walking⟫,  (0.18, h1)
-  black people, or the time be brought⟦ women⟧  →   refused to rent apartments to black⟪ people⟫,  (0.31, h1)
-  and misleading diagnosis."Disperceptions of⟦ unknown⟧  →   diagnosis."Disperceptions of⟪ unknown⟫ cause  (0.34, h1)
-  AC, all our appliances are designed to⟦ run⟧  →   all our appliances are designed to⟪ run⟫ on  (0.21, h0)

### L9 kv1

#### L9 kv1 c22 (head h3) — work 0.053, rate 0.381 | cos(k, init)=0.11, cos(q, init)=0.11, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · …the · (the · ,the · —the · /the · _the ·  teh  *(init:  nonexistent ·  oneself ·  none · -existent ·  whatsoever)*
- `key S_z`:  teh · —a · ’a ·  nella · —an ·  ima · 'a ·  tha  *(init:  nada ·  none · none · OrDefault · exact)*
- `key R`:  following ·  slightest · ses ·  latest ·  same ·  outset · oretical ·  beginning  *(init: yssey · continent · @mail · akes · crest)*
- `key R_z`: oints · yang ·  outset · .k · Avg · &E ·  virtue · verted  *(init: continent · . · @mail · yssey · crest)*
- `query S`:  downright ·  hopefully ·  abound ·  hefty ·  arguably ·  questionable ·  freaking ·  staunch  *(init:  abide ·  prayer ·  scared ·  rumor ·  screwed)*
- `query S_z`:  hearty ·  downright ·  hefty ·  intact ·  staunch ·  ripe ·  zeal ·  touted  *(init: .bid · .on ·  ordin ·  onMouse ·  raison)*
- `query R`:  [ · Filled ·  worth ·  impress ·  w ·  ` ·  favorites ·  conduct  *(init:  anywhere ·  thereof ·  across ·  anyway ·  alive)*
- `query R_z`:  [ · Filled ·  w ·  worth ·  impress ·  conduct ·  favorites ·  `  *(init:  anywhere ·  across ·  anyway · None ·  of)*

**Top keys:**

-  I did more and more research to figure out how⟪ the⟫ different pieces
-  and open data, which brought value and purpose to⟪ the⟫ data—
-  have not come across a song that IS tied to⟪ the⟫ series and
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  Business Management⏎⏎One’s perspective determines how they view⟪ the⟫ world.
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  up call to do something about it.⏎⏎We expect⟪ the⟫ proportion of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ;13(3):520. doi⟦:⟧  →  ⟪⏎⏎⟫Volume  (0.85, h3)
-  like this. –  chrisay⟦cock⟧  →  ⟪Take⟫ the  (0.81, h3)
- 1269⏎⏎DFS Scalability: nam⟦en⟧  →  ⟪Uploaded⟫ image  (0.87, h3)
-  For Download⏎Last checked : 21⟦ Minutes⟧  →  ⟪Read⟫ The  (0.97, h3)
- ⏎  • Visitor Address⏎    Th⟦orm⟧  →  ⟪•⟫ E  (0.85, h3)
- Schizophrenia”⏎⏎Excerpted from⟦ Nutrition⟧  →  ⟪Thursday⟫,  (0.84, h3)

#### L9 kv1 c63 (head h3) — work 0.046, rate 0.594 | cos(k, init)=0.27, cos(q, init)=0.15, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  videog ·  nostalg ·  atroc ·  onstage ·  vm ·  wellbeing ·  tod ·  cuz  *(init:  mostly ·  murky ·  oddly ·  amid ·  roam)*
- `key S_z`: ität ·  videog · _funcs · _snd ·  vídeo ·  Witt ·  foll · clud  *(init:  damit ·  rum ·  refr ·  amid · near)*
- `key R`: ...\n\n\n · Reviewer · ’ · etermin · kap ·  the ·  against ·  which  *(init: zt · imes ·  met ·  mt ·  ●)*
- `key R_z`:  Frau ·  the · , · kap · ’ ·  Figure ·  all · Reviewer  *(init:  mt · zt · imes · airie ·  ●)*
- `query S`:  largely ·  arguably ·  freaking ·  somewhat ·  vastly ·  radically ·  oddly ·  ostensibly  *(init:  lingering ·  highlights ·  largely ·  weird ·  mostly)*
- `query S_z`:  presumably ·  largely ·  somewhat ·  arguably ·  freaking ·  ostensibly ·  ironically ·  waged  *(init:  deserved ·  simplicity ·  lingering ·  suspense ·  worries)*
- `query R`: ault ·  series · …)\n\n ·  Provided · -series ·  provided ·  mentioned · Nova  *(init:  — ·  on · , ·  where ·  during)*
- `query R_z`: Describe ·  series ·  Blind ·  provided · -series ·  Provided ·  Providing ·  provides  *(init:  — · , · — ·  on ·  where)*

**Top keys:**

- . Finally, it provides a number of measures your⟪ agency⟫ can take
-  Probably you were under the influence of a Uranus⟪ transit⟫. When
- The Gandhi I knew would have said that sexually assaulted⟪ females⟫ should commit
- ING JAVA Page 1068 1038 Java⟪TM⟫ 2
-  modus operandi was to establish relationships with the⟪ target⟫ and then
-  issues regarding molecular profiling as an epidemiologic tool (⟪1⟫). First
-  how that is even possible, but being a Mom⟪my⟫ does that
-  50s.⏎Increased behavioral deterioration occurs and the⟪ person⟫ may be

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.94, h2)
-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  ⟪Ele⟫ven  (0.85, h3)
-  weeks when their website and Apps suffered the⟦ “⟧  →  ⟪Cy⟫ber  (0.83, h3)
-  For Download⏎Last checked : 21⟦ Minutes⟧  →  ⟪Read⟫ The  (0.97, h3)
- ⏎Actias luna⏎(Lin⟦na⟧  →  ⟪Act⟫ias  (0.85, h3)
-  Business Professor, updated September 29,⟦ ⟧  →  ⟪Communication⟫ and  (0.89, h2)

#### L9 kv1 c96 (head h2) — work 0.016, rate 0.407 | cos(k, init)=0.66, cos(q, init)=0.77, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  researchers ·  Researchers ·  researcher ·  nowadays ·  research ·  recently ·  therefore ·  lately  *(init:  undergraduate ·  influenced ·  incorporation ·  sophistication ·  usefulness)*
- `key S_z`: .,\n · hire · -makers · erview · ;</ · Behaviour · /repository · \xa0\n  *(init:  dissatisfaction ·  dependence · employment ·  incorporation ·  undergraduate)*
- `key R`: ALAR · alg · lus · their · uai · —\n\n · etc · -place  *(init: nero · their · ency · They · listen)*
- `key R_z`:  PLACE · ALAR · \x0c\n · .instances · lus · .ur · uai ·  strat  *(init: nero · listen ·  Garr · https ·  Hawkins)*
- `query S`:  Furniture ·  SharePoint ·  furniture ·  watershed ·  boundary ·  Record ·  furnishings ·  shareholder  *(init: \n \n ·  watershed ·  upholstery ·  aggregation ·  Structure)*
- `query S_z`:  watershed ·  Pastor ·                             \n ·  SharePoint ·  Furniture ·  furniture ·  boundary ·  Kendrick  *(init:  watershed · .forEach · .structure ·  ................................ ·  Phrase)*
- `query R`:  impress ·  yourselves · aggio · apiro ·  Upon ·  impressed · hud ·  If  *(init: 11 ·  impress · \xa0 · and ·  And)*
- `query R_z`:  impress ·  If · If ·  impressed ·  Upon · (R · apiro · aggio  *(init: 11 ·  impress ·  And · And · and)*

**Top keys:**

-  spontaneously within a period only 2-3 years⟪;⏎⏎⟫Gyn
-  These associations increase the effective impact of your message overall⟪.⏎⟫Perspectives
-  stay balanced up there forever. Activity is not enough⟪.⏎⏎⏎⟫Is e
-  that attitude of yours. And that wont be fun⟪."⏎⟫I grit
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
-  Sortie⏎⏎We are finally doing something evil-like⟪.⏎⏎⏎⟫It is
-  this radiation for black holes of stellar mass or greater⟪.⏎⟫Objects whose
-  the central means by which totalitarian regimes control their populace⟪.⏎⏎⟫To do

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  her son and the young woman from developing⟦.⏎⏎⏎⟧  →   and the young woman from developing⟪.⏎⏎⏎⟫One  (0.40, h2)
-  the Truman administration's partiality towards Israel⟦.⏎⏎⟧  →   administration's partiality towards Israel⟪.⏎⏎⟫     (0.39, h2)
-  up there forever. Activity is not enough⟦.⏎⏎⏎⟧  →   the action/activity conundrum⟪.⏎⏎⏎⟫1  (0.36, h2)
- , I believe I know what people want⟦."⏎⏎⟧  →  's what we're used to⟪."⏎⏎⟫The  (0.32, h2)
-  modest arrangements for the materials that you need⟦.⏎⏎⟧  →   for the materials that you need⟪.⏎⏎⟫House  (0.83, h2)
-  necessary to release Healthy Eggs during ovulation⟦.⏎⟧  →   “the natural Clomid,”⟪⏎⟫     (0.39, h2)

#### L9 kv1 c71 (head h2) — work 0.015, rate 0.416 | cos(k, init)=0.28, cos(q, init)=0.64, cos(k, q)=+0.34

**Lens reads (trained; init in parentheses):**

- `key S`:  '..', · ód ·  \u200b\u200b · ®, · nad · ‑ · #, · &nbsp  *(init: .GL · ám · datasets ·  subtype ·  WebSocket)*
- `key S_z`: ód ·  '..', ·  '=', · -hidden · raquo · ="# · onda · NDAR  *(init: utm ·  subtype · (slug · .GL · éd)*
- `key R`:  ¦\n\n ·  —\n\n ·  « ·  » ·   \n\n\n · itemap ·   \n\n · \n \n  *(init: chie · .Comparator ·  Share ·  share ·  SHARE)*
- `key R_z`:  ¦\n\n ·  « ·  » ·  —\n\n ·  EXEC · 「 ·   \n\n ·  *\n\n  *(init: .Comparator ·  OVER · Originally ·  parsley · .published)*
- `query S`: .”\n\n\n\n · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n ·  Nag · .)\n\n\n\n · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n · )._ · »\n\n · ęd  *(init:  post ·  Post ·  Blog ·  Dust ·  blog)*
- `query S_z`: ęd · ddd · ód · mond ·  » · edral · -dess · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n  *(init:  vowel ·  Bulletin ·  oat · Moder ·  vide)*
- `query R`: fin ·  FORM · plet · IVA · ORA · thren ·  encore ·  Cond  *(init: ][/ ·  bookmark ·  misc · icont ·  forum)*
- `query R_z`: fin ·  FORM · plet ·  ace · Cond · thren · IVA ·  Padres  *(init:  fence · .Float ·  misc ·  spinner ·  forum)*

**Top keys:**

-  1. Hadoop Common⏎  2⟪.⟫ HADO
-  classification⏎Kingdom: Animalia⏎Phylum⟪:⟫ Arthrop
- cherichia coli Cluster Evaluation⏎⏎Cite This⟪ Article⟫⏎⏎⏎Highlight
- The Biggest Stories Of The Week (August 3⟪,⟫ 201
-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
-  at Albany, SUNY⏎Site Menu ▼⟪⏎⏎⟫Crimes
-  legal issue and/or a location⏎⏎Find a Lawyer⟪⏎⏎⟫More Options
-  Abcede, Senior Editor/Tobacco, CSP⟪⏎⏎⟫Jim Fisher

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- -difference-forecasting/⏎⏎Other suggestions⟦?⏎⏎⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.79, h3)
-  from the barbaric deviation of his philosophy⟦.⏎⏎⏎⟧  →  Thursday⟪,⟫ January  (0.92, h3)
-  person from Napanee has, huh⟦?)⏎⏎⟧  →  Wednesday⟪,⟫ August  (0.96, h3)
-  the presence of a newly created block.⟦ The⟧  →  Block() and getAdditionalBlock⟪().⟫ The  (0.19, h2)
- share¦improve this question⏎⏎9⟦ Answers⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.47, h3)
-  thank you, Indian Idol!⏎⏎⏎megan⟦ said⟧  →  Sunday⟪,⟫ November  (0.57, h3)

### L9 kv2

#### L9 kv2 c65 (head h4) — work 0.335, rate 0.477 | cos(k, init)=0.36, cos(q, init)=0.54, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  largely ·  hefty ·  vastly ·  mainly ·  looming ·  wholly ·  abound  *(init: ’ll ·  Heal · ambient · 'll · dens)*
- `key S_z`: dba ·  weave ·  widen ·  weil ·  hive ·  heal ·  flurry ·  lure  *(init:  inve · -wage · undle · dens ·  Heal)*
- `key R`:  et ·  chains · aux ·  `[ · quared ·  ET ·  QtGui · CS  *(init: GLOBALS · bilt ·  clue · chrift · rou)*
- `key R_z`:  ax ·  chains ·  QtGui ·  ET ·  exc ·  et · 7 ·  QtWidgets  *(init: GLOBALS ·  clue · bilt ·  Axe ·  denial)*
- `query S`:  squarely ·  largely ·  vastly ·  wholly ·  abound ·  arguably ·  looming ·  murky  *(init:  abound ·  freaking ·  largely ·  badass ·  waving)*
- `query S_z`:  worldly ·  squarely ·  trickle ·  wholly ·  blindly ·  cleanly ·  frivol ·  paving  *(init:  expres ·  Andreas · illow ·  Pearce ·  booths)*
- `query R`: , ·  that ·  onto ·  and ·  at ·  ba ·  on · -on  *(init: On · -on · yne ·  our ·  On)*
- `query R_z`: , ·  that ·  and ·  at ·  ba ·  of · -on ·  on  *(init: On · -on ·  SB · IV ·  On)*

**Top keys:**

-  vintage-era hockey. What-the-#@!%⟪#⟫ is prime
- ode throughput impacted becuase of global FSNames⟪ystem⟫ lock⏎⏎⏎⏎
-  often <<⏎⏎Shiritsu Ebisu Chuug⟪aku⟫ – Go
- ⏎⏎Crimes Against Tourists⏎⏎Guide No.⟪26⟫ (200
-  00⏎⏎The cost of 15 kgs⟪.⟫ of sugar
-  the screen.⏎⏎‘Combatant No. 596⟪03⟫, please
- 2014⏎⏎Sisterhood of the World Blog⟪gers⟫ Award⏎⏎
- ocrinologist can only diagnose if there is a supplier⟪ component⟫ and body

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to was something from the other book or⟦ v⟧  →  ⟪Read⟫ The  (0.95, h4)
-  After US president Donald Trump moved to launch⟦ long⟧  →  ⟪﻿⟫Us  (0.95, h4)
- ulating hormone) followed by LH (L⟦ute⟧  →  ⟪S⟫oya  (0.90, h4)
-  a building a rail line from Port ⟦au⟧  →  ⟪Ay⟫iti  (0.91, h4)
-  least expensive however less kept up with.⟦ Rec⟧  →  ⟪Home⟫ Ren  (0.90, h4)
- 1 Furthermore, we focused on examining the⟦ vari⟧  →  ⟪Gain⟫ up  (0.96, h4)

#### L9 kv2 c118 (head h5) — work 0.090, rate 0.493 | cos(k, init)=0.24, cos(q, init)=0.41, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  brilliance ·  stronghold ·  glamour ·  shortcomings ·  sparkle ·  heartfelt ·  downright ·  crappy  *(init:  overclock ·  incompetence ·  deterioration ·  degradation ·  devastation)*
- `key S_z`: _PROGRESS · _corners · lucent · .Void ·  insiders ·  adress · .hstack ·  natives  *(init:  overturn ·  overclock · classified ·  incompet ·  retention)*
- `key R`: /ext · iest ·  against ·  of · /com · able ·  through · -most  *(init: ibilit · osp · both · ibles · itu)*
- `key R_z`: /ext · iest ·  of · able · /d ·  through · -d · esh  *(init: ibilit · osp · Grant · both ·  must)*
- `query S`:  thus ·  very ·  somewhat ·  thereby ·  somehow ·  weird ·  freaking ·  hugely  *(init:  freaking ·  enormous ·  greater ·  impending ·  rampant)*
- `query S_z`:  thereby ·  thus ·  itself ·  ours ·  it ·  aber ·  somewhat ·  very  *(init: absolute ·  absolute ·  greater ·  increased ·  duplicate)*
- `query R`: \xa0 ·  basically ·  absolutely ·  flex ·  definitely ·  practically ·  literally ·  largely  *(init:  gravity ·  temperature ·  security ·  verbal ·  controls)*
- `query R_z`:  basically ·  absolutely ·  flex ·  literally ·  obviously ·  definitely ·  largely ·  practically  *(init:  gravity ·  discrimination ·  oxygen ·  losses · .ak)*

**Top keys:**

- 97 seconds. FSNamesystem.getAdditionalBlock is⟪ blocked⟫ on the
- 3?⏎⏎⏎⏎⏎⏎⏎How is my father’s wife’s⟪ grandfather⟫’s only
-      enjoyed LET when he was five. But our⟪ sources⟫ ⏎     
- ary duct. The blockage gives rise to back⟪-up⟫ of saliva
- ational propaganda that is not consonant with anybody’s⟪ enlightened⟫ self-interest
-  by single-enzyme PFGE is necessary to improve⟪ specificity⟫, thereby
-  medium to large scale disruption to enterprise’s infrastructure,⟪ integrity⟫ compromise and
-  cells and under conditions of proteostasis ⟪failure⟫ we 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  unnecessary drama. The interesting parts were few⟦ and⟧  →  ⟪Read⟫ The  (0.92, h4)
- Ad blocker interference detected!⏎⏎⏎⏎Oh boy.⟦ Its⟧  →  ⟪Arm⟫chair  (0.96, h4)
- On Risk⏎⏎Last quarter I pointed out⟦ the⟧  →  ⟪The⟫ Biggest  (0.65, h4)
- 8⏎⏎Why Indian Idol 4 is⟦ such⟧  →  ⟪Sunday⟫,  (0.88, h5)
- ?⏎⏎At the point when your rooftop is⟦ so⟧  →  ⟪Home⟫ Ren  (0.88, h5)
- ers Questions: ⏎⏎1. What⟦ is⟧  →  ⟪This⟫ blog  (0.94, h4)

#### L9 kv2 c120 (head h4) — work 0.028, rate 0.469 | cos(k, init)=0.35, cos(q, init)=0.09, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  basically ·  mainly ·  radically ·  fundamentally ·  largely ·  mostly ·  understandably ·  merely  *(init: ORIES · IBILITY ·                                                           ·                                                             ·  VARIABLE)*
- `key S_z`:  sido ·  của ·  evidently ·  ， ·  simply ·  roadside · %, ·  telah  *(init: IBILITY ·  INTERRUPTION · LING · ORIES · ATTER)*
- `key R`: vey · \x92 · aped · alte · idget · ？」 ·  &# · mue  *(init: thon · oro · .nasa ·  alike · eler)*
- `key R_z`: \x0c\n ·  MILF · aped ·  RTL ·  REGISTER · vey · MT · melon  *(init:  disap · .nasa · business · aset ·  também)*
- `query S`:  hopefully ·  understandably ·  largely ·  supposedly ·  arguably ·  thankfully ·  admittedly ·  ostensibly  *(init: TN · III · 15 · NN · 37)*
- `query S_z`:  supposedly ·  hopefully ·  presumably ·  admittedly ·  understandably ·  thankfully ·  ostensibly ·  arguably  *(init: NN · III · TR · 15 ·         \t)*
- `query R`: bill · inate ·  relu · Research · aben · inth · aj ·  Kre  *(init: /OR · ucci · silver · Impl · amas)*
- `query R_z`:  relu · bill · aj · inate ·  Kre ·  Peach ·  SST · H  *(init: silver ·  Lisbon · Deserializer · (PRO · ª)*

**Top keys:**

-  for Guillermo’s Furniture Store to thrive due to⟪ the⟫ abundant supply
-  communication plays in the spread of propaganda. But first⟪,⟫ Hux
- acies meant anything in post-independence India. However⟪,⟫ his own
- . To savour and enjoy with abandon. Because⟪,⟫ of all
-  not bump into anything.⏎I am disappointed due to⟪ the⟫ fact that
- , but I enjoyed the movie that much more.⟪ ⏎⟫2.
-  values and was characterized by deep friendship and mutual respect⟪.⟫ Both countries
-  school student for their academic and athletic achievements. Additionally⟪,⟫ the res

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  0 1 4 Each location⟦ features⟧  →  ⟪Restaurant⟫ Development  (0.89, h4)
- : zhi-gnas). According to⟦ Jam⟧  →  ⟪Psych⟫ology  (0.90, h4)
-  behavior of squirrel monkeys with frontal lesions is⟦ relevant⟧  →  ⟪Gain⟫ up  (0.85, h4)
- Austin, TX -- (SBWIRE⟦)⟧  →  ⟪Crow⟫dfunding  (0.97, h4)
-  • Visitor Address⏎    Thormø⟦hl⟧  →  ⟪•⟫ E  (0.88, h4)
- Salivary stones are present in about⟦ ⟧  →  ⟪Select⟫ Page  (0.77, h4)

#### L9 kv2 c87 (head h5) — work 0.016, rate 0.505 | cos(k, init)=0.02, cos(q, init)=0.01, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  a · (a · _ · ِ · } ·  ( · ( ·  the  *(init:  LoginForm · 用户名 · Telephone ·  quarterbacks ·  quarterback)*
- `key S_z`: of · for · " ·  ( · ato · 元 · } · Ga  *(init:  quarterbacks ·  Turing · -terminal ·  quarterback ·  LoginForm)*
- `key R`: àng · soever · oj · ROADCAST ·  foll · ws · od ·  Types  *(init:  Golden ·  Bridges · essenger ·  Grand · Senator)*
- `key R_z`: àng · ROADCAST ·  Types ·  修改 · .sg · ILON ·  і · -HT  *(init:  Golden · Senator ·  Bridges ·  Grand · essenger)*
- `query S`: """\r\n\r\n · """\n\n · """\n\n\n · ...\n\n\n\n\n\n · ')\r\n\r\n · IMITER ·  -*-\n · ()))\n\n  *(init: $', · ！” · """\r\n\r\n · 990 · :',)*
- `query S_z`: IMITER · formatted ·  -*-\n · /upload · """\r\n\r\n · @author · -Requested · ############################################################  *(init:  Buccaneers · ."\' · Republican · WASHINGTON · Longitude)*
- `query R`: û · owi · ū · MET · ámara · ixa · UED · -desktop  *(init: tement ·  voter · ior ·  Hitler · ('=)*
- `query R_z`: ū · û · _heads · MET · Metadata · .Allow · tplib · .buttons  *(init: tement ·  Bayern · President ·  Hitler ·  Bordeaux)*

**Top keys:**

-  a sufficiently compact mass will deform spacetime to form⟪ a⟫ black hole
-  where you can track down the fitting materials to sort⟪ it⟫ out.
- 's the future, though. Let's talk about⟪ the⟫ recent past
-  to a progression of symptoms due to blockage of⟪ the⟫ saliv
-  as the writer-director was researching her idea for⟪ the⟫ film.⏎⏎
- ?⏎⏎⏎Angel Abcede, Senior Editor/Tobacco⟪,⟫ CSP⏎⏎
-  the beginning of ⏎      time. The mentioning of⟪ the⟫ command sends
-  trying to break into your house. Immediately you call⟪ the⟫ police.⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.89, h5)
-  the book to keep you, but on⟦ the⟧  →  ⟪Read⟫ The  (0.48, h5)
-  cryptocurrency determined in two parts. In a⟦ later⟧  →  ⟪Earn⟫ money  (0.58, h5)
-  accomplish what you are describing. I'm⟦ the⟧  →  ⟪Take⟫ the  (0.68, h5)
-  fitting materials to sort it out. In⟦ the⟧  →  ⟪Home⟫ Ren  (0.67, h5)
-  real problems affecting the Dodgers.⏎⏎While it⟦'s⟧  →  ⟪What⟫'s  (0.57, h5)

### L9 kv3

#### L9 kv3 c89 (head h7) — work 0.068, rate 0.568 | cos(k, init)=0.19, cos(q, init)=0.23, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  nostalg ·  ignor ·  videog ·  swirling ·  Yug ·  addicted ·  Saddam ·  violin  *(init:  blah ·  cocci · blah ·  chicken ·  hubby)*
- `key S_z`:  Hond ·  Pony ·  Hubb ·  gol ·  infix ·  VIR ·  Coconut ·  Gaut  *(init:  cocci ·  blah · .php · blah ·  chicken)*
- `key R`:  and ·  such ·  or ·  which ·  whose ·  that ·  being · imension  *(init: ¦ ·  everybody · oster · pe ·  unf)*
- `key R_z`:  and ·  that ·  such ·  before ·  which · imension ·  being ·  or  *(init: neighbors · .neighbors ·  says ·  everybody ·  saying)*
- `query S`:  freaking ·  glorious ·  hopefully ·  beautiful ·  understandably ·  beautifully ·  supposedly ·  eclectic  *(init:  politicians ·  doctors ·  unemployed ·  preaching ·  moms)*
- `query S_z`:  disrespectful ·  glorious ·  eclectic ·  lifestyle ·  rocking ·  oasis ·  rocked ·  voyeur  *(init:  unemployed ·  answering ·  Presidential ·  Presidency ·  Uncle)*
- `query R`:  full · poss · UB · atrice · uffer · inct · emes · ont  *(init:  phrases ·  slogans ·  slogan ·  reassuring ·  ga)*
- `query R_z`: PL · UB · .string · poss · ESP ·  full · emes ·  also  *(init:  phrases ·  garbage ·  ga ·  phrase ·  slogans)*

**Top keys:**

-  the place of clean air. The house was on⟪ fire⟫!⏎Rec
-  Beijing today March 23 announced plans for retaliatory⟪ tariffs⟫ on $
-  of Crimes Against Tourists⏎⏎This guide addresses tourist⟪ crime⟫, beginning
-  is, it was a long time coming -- his⟪ racism⟫ was an
-  is related to me?⏎⏎⏎⏎⏎⏎A and B are two⟪ taps⟫ which can
- land⏎Salivary Stones⏎⏎Salivary⟪ stones⟫ are present
-  pleased to announce the launch of their Indieg⟪ogo⟫ project for
- tails⏎⏎Information on the use of egg whites in⟪ cocktail⟫ recipes⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- A valuator determines the company’s value⟦ by⟧  →   value of the business.⏎⏎E⟪arnings⟫-based  (0.88, h7)
-  a security flaw in Facebook’s “View⟦ As⟧  →  ⟪Cy⟫ber  (0.78, h7)
-  you this rule: 'The one who⟦ is⟧  →  ⟪Thursday⟫,  (0.77, h7)
- .⏎⏎Meanwhile, the blockchain is a⟦ shared⟧  →   most recognized.⏎⏎Meanwhile, the⟪ blockchain⟫   (0.49, h7)
-  black hole of more than 4 ⟦million⟧  →  ⟪Saturday⟫,  (0.50, h7)
-  is empty initially, how much time will⟦ both⟧  →  ?⏎⏎⏎⏎⏎⏎A and B are two⟪ taps⟫ which  (0.61, h7)

#### L9 kv3 c74 (head h7) — work 0.058, rate 0.406 | cos(k, init)=0.26, cos(q, init)=0.15, cos(k, q)=-0.05

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · nThe · …the · :The ·  The · >The · The · .The  *(init:  astounding ·  Congratulations ·  arrivals ·  Interestingly ·  correctly)*
- `key S_z`: tbody · .EXIT ·  Jah · nThe · _Static ·  sulla ·  -------------------------------------------------------------------------\n · ===========\n  *(init: ipment ·  Congratulations ·  succesfully ·  arrivals ·  arrested)*
- `key R`:  following · oretical · oria ·  aforementioned · ortal ·  slightest ·  ensuing ·  resulting  *(init:  given ·  captive · ithmetic · given · itus)*
- `key R_z`:  Kent · ortal · _np · gi · pty ·  accompanying ·  Kashmir · dart  *(init:  captive · _named · ithmetic ·  given · given)*
- `query S`:  abound ·  hopefully ·  largely ·  squarely ·  rampant ·  freaking ·  hugely ·  somehow  *(init:  loaded ·  transport ·  fleet ·  carrier ·  airports)*
- `query S_z`:  \u200b\u200b ·  hearty ·  thwart ·  squarely ·  нуж ·  abound ·  cleanly ·  worldly  *(init:  airports · /port · -port ·  carrier ·  loaded)*
- `query R`:  using · mina ·  amenities ·  over ·  Val ·  enhancements ·  utilizing ·  Zh  *(init:  navigation ·  kidnapping · orts · boats ·  kidnapped)*
- `query R_z`:  Zh ·  Val ·  using ·  conducting · \\xf ·  utilizing ·  amenities ·  enhancements  *(init:  navigation ·  provisioning ·  kidnapping ·  maneuvers · boats)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  Carey Martell, CEO of the company. "⟪The⟫ biggest problem
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  or determine whether a buyer’s offer is reasonable.⏎⏎⟪The⟫ process can

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to a Server there in order to create⟦/change⟧  →  ⟪Take⟫ the  (0.96, h7)
- 2. HADOOP-1269⟦⏎⏎⟧  →  ⟪Uploaded⟫ image  (0.94, h7)
- ments feature, a way to recommend connections⟦'⟧  →  ⟪Not⟫ So  (0.81, h7)
-  I'm aware of:⏎⏎1) "⟦The⟧  →  ⟪Thursday⟫,  (0.89, h7)
-  years, like the time he refused to⟦ rent⟧  →  ⟪Skip⟫ to  (0.77, h7)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.90, h7)

#### L9 kv3 c92 (head h7) — work 0.019, rate 0.489 | cos(k, init)=0.20, cos(q, init)=0.68, cos(k, q)=+0.44

**Lens reads (trained; init in parentheses):**

- `key S`:  consultancy ·  coaching ·  seminar ·  GDPR ·  grassroots ·  hiatus ·  rant ·  consultant  *(init: STIT · ullo · éné · agini · Ein)*
- `key S_z`: Reviews · _CUSTOM ·  Assoc ·  Reviews · gtest ·  Reviewed ·  Archives ·  Submit  *(init: ++++++++++++++++ · echo · 邮箱 · Ein · Spe)*
- `key R`: :\n\n\n ·  limp · :< · emic · CEL ·  clipboard · ^. · )\n\n\n\n\n\n\n\n  *(init:  here ·  HERE ·  below ·  herein · yk)*
- `key R_z`: CEL · :]\n\n ·  limp ·  clipboard · )\n\n\n\n\n\n\n\n ·  Comic · ^. · :<  *(init:  here ·  HERE ·  below ·  herein ·  aqui)*
- `query S`: }))\n\n · })\n\n · :])\n · }))\n · }}\n · ]).\n · "}\n\n · }}\n\n  *(init:  Blog ·  blog ·  posts · ###\n\n ·  post)*
- `query S_z`: ]).\n · }}\n ·  ]]\n · />.\n · ============\n · :])\n · .biz · ！\n\n  *(init:  artikel ·  posts · OUNCE · oday · posts)*
- `query R`:  Tumblr ·  website ·  pseud · elah ·  bookmark ·  webinar · IMITER · athon  *(init:  blog ·  Writers ·  Blog ·  bookmark · Anal)*
- `query R_z`:  Tumblr · -Requested ·  nerd · IMITER ·  webinar ·  Patreon · INTR ·  pseud  *(init:  blog ·  Writers · Anal ·  Blog ·  Anal)*

**Top keys:**

- ⏎⏎The Problem of Crimes Against Tourists⏎⏎This⟪ guide⟫ addresses tourist
-  to announce the launch of their Indiegogo⟪ project⟫ for "
- 's responses called out in each section of the⟪ article⟫. I
-  I will not skip on my promise to continue the⟪ series⟫ on game
-  nominated for the Sisterhood of the World Bloggers⟪ Award⟫ by ⏎
-  coming months.⏎⏎CSP Daily News spent some time⟪ with⟫ c-store
-  management for your data. ⏎⏎We started this⟪ process⟫ in 
- sons8Haag and Sons, our local seafood⟪ supplier⟫, is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ."⏎⏎Martell Brothers Studios' Indieg⟦ogo⟧  →   of their Indiegogo⟪ project⟫ for  (0.20, h6)
- ism is an interactive relationship among tourists,⟦ local⟧  →  ⟪201⟫5  (0.53, h7)
-  and misleading diagnosis."Disperceptions of⟦ unknown⟧  →  ⟪Thursday⟫,  (0.65, h7)
- , all our appliances are designed to run⟦ on⟧  →  'd be wiring my house for⟪ DC⟫.  (0.39, h7)
-  the book, but I enjoyed the movie⟦ that⟧  →  ⟪This⟫ blog  (0.22, h7)
-  [a store] and see how available⟦ those⟧  →   Los Angeles, San Francisco or⟪ Seattle⟫,  (0.17, h7)

#### L9 kv3 c10 (head h7) — work 0.018, rate 0.476 | cos(k, init)=0.34, cos(q, init)=0.75, cos(k, q)=+0.53

**Lens reads (trained; init in parentheses):**

- `key S`:  atoms ·  genes ·  destroying ·  infants ·  singing ·  murdering ·  missile ·  dioxide  *(init:  beautiful ·  beauty ·  lovely ·  beautifully ·  Beauty)*
- `key S_z`: .getBytes · atoms · _station · .Keys ·  atoms ·  missile · .getTitle · .temperature  *(init:  beauty · ouston ·  Beauty ·  divine · blue)*
- `key R`:  etc ·  (' ·  blah · osten · ,...\n · etc · [, ·  nearby  *(init:  transl · thon · 造 · (static · ori)*
- `key R_z`:  (' ·  ta ·  blah · 等 · Recognizer ·  olduğ · overnment · ulton  *(init: 造 ·  poets ·  transl · .port ·  embroidered)*
- `query S`:  tunnel ·  Tunnel · (T · 取 ·  transmit ·  tunnels · _m ·  nucle  *(init:  flood · .lineTo ·  floods · _longitude · cao)*
- `query S_z`: 取 ·  tunnel ·  Tunnel · _pool ·  Fountain · .dense · _ring ·  transmit  *(init:  flood · .lineTo ·  floods · atoms · ForeColor)*
- `query R`: Cause ·  refuse ·  '-- ·  Clause · .ibm ·  '< ·  '% · cause  *(init: ysi · imag · arest ·  vegetation ·  God)*
- `query R_z`: 'ils ·  '< · .ref · /ref ·  '-- ·  '% ·  refuse ·  '</  *(init:  circum ·  God · imag · God · ysi)*

**Top keys:**

-  showers and told them to admire the "beautiful black⟪ bodies⟫."⏎⏎Yeah
-  functions such as visual memory, copying, drawing and⟪ rhythm⟫.⏎⏎The
-  the present, and especially an obsessive concern with the⟪ future⟫. This
-  column in the center of the flower that holds the⟪ pollen⟫.⏎⏎⏎   
-  art of love-making was declared the revelation of the⟪ gods⟫ and recorded
-  layers of thick smoke. A face there, an⟪ arm⟫ here,
-  attackers exploited a security flaw in Facebook’s “View⟪ As⟫” button
-  Jesus a compliment by saying "You must be from⟪ God⟫ because Your

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ization about the present, and especially an⟦ obsessive⟧  →   thoughts are principally an obsessive concern⟪ with⟫ past  (0.31, h7)
-  as visual memory, copying, drawing and⟦ rhythm⟧  →   memory, copying, drawing and⟪ rhythm⟫.⏎⏎  (0.77, h7)
-  and told them to admire the "beautiful⟦ black⟧  →   them to admire the "beautiful⟪ black⟫ bodies  (0.44, h7)
- ulating hormone) followed by LH (L⟦ute⟧  →  Follicle-stim⟪ulating⟫ hormone  (0.19, h7)
-  lithium battery, to power LED lighting,⟦ therm⟧  →  , to power LED lighting,⟪ therm⟫oe  (0.84, h7)
-  the center of the flower that holds the⟦ pollen⟧  →   of the flower that holds the⟪ pollen⟫.⏎⏎⏎  (0.89, h7)

### L9 kv4

#### L9 kv4 c62 (head h9) — work 0.084, rate 0.485 | cos(k, init)=0.16, cos(q, init)=0.52, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  Fetish ·  Busty ·  glamorous ·  murky ·  fetish ·  Walmart ·  prostitutes ·  Suffolk  *(init: UNC · ...\n\n\n\n\n\n · Ek · ophil · ='+)*
- `key S_z`:  Suffolk ·  creampie ·  Fetish ·  Trotsky ·  Rupert ·  Rosenstein ·  frem ·  Mystic  *(init:  HS ·  epub · ophil · EIF · Dropdown)*
- `key R`:  or ·  and · -equ · /r · /L · /m · /j · /s  *(init: plain · agnet · OC · Assembler · Cover)*
- `key R_z`: /r · /m · /j · -equ · /s · /pr · /p · /T  *(init: .Element · agnet · plain · Cover · Assembler)*
- `query S`:  freaking ·  mostly ·  glorious ·  largely ·  Mostly ·  hopefully ·  thankfully ·  rampant  *(init:  dangerous ·  protecting ·  powerful ·  freaking ·  protection)*
- `query S_z`:  freaking ·  of ·  glorious ·  cleanly ·  minor ·  feared ·  priceless ·  Mostly  *(init: .profile ·  protecting ·  caching ·  hedge ·  Between)*
- `query R`: idor · king ·  happily · uil ·  Honor ·  honor ·  queen ·  Unlock  *(init: artin ·  core · Init · uil · …))*
- `query R_z`:  Honor ·  Unlock ·  flex ·  happily · idor ·  honor · king · _str  *(init: Init ·  Revel · .SC ·  core · artin)*

**Top keys:**

-  suicide by some grotesque means (true to his⟪ Jain⟫ philosophy of
-  is, it was a long time coming -- his⟪ racism⟫ was an
-  stress, posture, and exercise may help to prevent⟪ headaches⟫.⏎It
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
- th (Actias luna) is a lime⟪-green⟫, Near
- , but it's like one big, ongoing Out⟪lander⟫ movie or
- ? Probably you were under the influence of a Uran⟪us⟫ transit.
- : Gupta et al. raise important issues regarding molecular⟪ profiling⟫ as an

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  beginning of ⏎      time. The mentioning⟦ of⟧  →  ⟪It⟫'s  (0.91, h9)
-  Page⏎Add New Page Talk0⏎⏎⏎⟦Trans⟧  →  ⟪Psych⟫ology  (0.74, h9)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.85, h9)
-  companion piece to last year’s Master of⟦ Man⟧  →  ⟪Pred⟫ator  (0.77, h9)
-  you this rule: 'The one who⟦ is⟧  →  ⟪Thursday⟫,  (0.65, h9)
- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.94, h9)

#### L9 kv4 c58 (head h8) — work 0.069, rate 0.407 | cos(k, init)=0.31, cos(q, init)=0.65, cos(k, q)=+0.00

**Lens reads (trained; init in parentheses):**

- `key S`: …the · !), · ,the ·  ,, ·  imaginable · ?), ·  mainstream ·  overwhelmingly  *(init: ,F · ,D · aban · "], · ],\n)*
- `key S_z`:  ""), · ?), · !), · \'", · __), · ,,,, · ~, ·  }),  *(init: oly · olls ·  (), · ,D · ,)*
- `key R`: rift ·  following ·  slightest · \xa0 ·  resulting · \xa0\xa0 ·  pa · slow  *(init: sis · ikal ·  May · ctor · ums)*
- `key R_z`: rift ·  possibly · Registers · .mode · =pk ·  pa ·  Kent · slow  *(init: sis · istical · Collect ·  May · (sig)*
- `query S`:  vastly ·  largely ·  abound ·  wholly ·  squarely ·  murky ·  solely ·  looming  *(init:  exacerbated ·  vastly ·  perv ·  grotes ·  radically)*
- `query S_z`:  zeit ·  moot ·  inhab ·  hostage ·  omnip ·  uphe ·  sideways ·  sidewalks  *(init:  intertw ·  immac ·  perv ·  bureaucr · _rgba)*
- `query R`:  on ·  to ·  with ·  that ·  before ·  needs ·  along ·  suspected  *(init:  and ·  [ ·  research · , ·  nap)*
- `query R_z`:  to ·  on ·  with ·  needs ·  before ·  that ·  along ·  suspected  *(init:  and ·  nap ·  [ · , ·  point)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  I feel it's important to take a look at⟪ the⟫ realities of
-  Business Management⏎⏎One’s perspective determines how they view⟪ the⟫ world.
-  See map.⏎⏎Life cycle[edit]⏎⏎Based on⟪ the⟫ climate in
-  save his career. Almost any player that comes to⟪ the⟫ Bluehole
-  and open data, which brought value and purpose to⟪ the⟫ data—
-  M&A and new-builds--will occur in⟪ the⟫ coming months
- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  variables like this. –  chris⟦ay⟧  →  ⟪Take⟫ the  (0.81, h9)
-  571 Guillermo Furniture Store Concepts Paper⟦ Son⟧  →  ⟪Gu⟫ill  (0.85, h9)
-  January 19, 2013⏎⏎⟦Filed⟧  →  ⟪K⟫ur  (0.89, h8)
- -Timing at Evil Organization⏎Author /⟦ Cher⟧  →  ⟪Chapter⟫   (0.94, h9)
-  Professor, updated September 29, ⟦201⟧  →  ⟪Communication⟫ and  (0.93, h9)
- 5669463776_afe945920⟦c⟧  →  ⟪Say⟫ it  (0.96, h9)

#### L9 kv4 c32 (head h8) — work 0.036, rate 0.451 | cos(k, init)=-0.02, cos(q, init)=0.78, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`:  largely ·  chiefly ·  radically ·  kinds ·  staunch ·  keen ·  homeland ·  heed  *(init:  deep · Deep ·  Deep ·  sad · 33)*
- `key S_z`: nad · ód · HX · unda ·  ance · obile · coat · akan  *(init: Deep · manent · 节 · \\' ·  Deep)*
- `key R`: &quot · \n \n · ...\n\n\n · idget ·  reversal ·  &# · eg · &#  *(init: ROUT · otron ·  bun ·  file · ...\n\n\n)*
- `key R_z`: eg · \n \n ·  ¦\n\n · &quot · panse ·  Sec ·  rew · idget  *(init: ROUT ·  file · //\n\n ·  bun · Att)*
- `query S`: """\r\n\r\n · })\r\n\r\n · ())\r\n\r\n · """\n\n · ...\n\n\n\n\n\n · })\n\n\n · '''\r\n · '\r\n\r\n  *(init: \x0c\n · \t\t\n\t\n · epend · ',)\n · 节)*
- `query S_z`: ('+ · ("+ · """\r\n\r\n · ้อ · ...\n\n\n\n\n\n · '''\r\n · ."+ · :'+  *(init: epend · \x0c\n · \\' ·  '.') · 整)*
- `query R`:  bun · Born ·  Born ·  ::= · emotion · ustin · LEASE · etimes  *(init: ERM ·  Linda · érique · ikh · atif)*
- `query R_z`:  bun · Born · etimes ·  Born ·  Linda · emotion ·  Norm · -ren  *(init:  Linda · ERM ·  PAD · Benef · érique)*

**Top keys:**

-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
-  for Problem-Oriented Policing⏎⏎Powerd⟪ by⟫ University at
-  institution with a 2 week history of chills⟪ and⟫ non-product
- ⏎⏎The sun sets behind a smokestack in Kansas⟪ City⟫.⏎⏎The
- 2011⏎⏎Black Hole⏎⏎A black hole is⟪ a⟫ region of
- 0 Bergen⏎⏎proteome dynamics and⟪ control⟫ of prote
-  often <<⏎⏎Shiritsu Ebisu Chuug⟪aku⟫ – Go
-  Talk0⏎⏎⏎Transpersonal Psychology: Integral · Es⟪oteric⟫ · Meditation

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and in the case of the Sanskrit⟦,⟧  →  , the first syllable,⟪ sh⟫i  (0.26, h8)
-  the presence of a newly created block.⟦ The⟧  →   and getAdditionalBlock(). The⟪ first⟫ method  (0.79, h8)
-  he was five. But our sources ⏎⟦     ⟧  →   over.⏎     Zack', when⟪ asked⟫ how  (0.27, h8)
- 't know how I did that. haha⟦ So⟧  →   how I did that. haha⟪ So⟫ I  (0.08, h8)
-  100mg as less didn't work⟦ so⟧  →  mg as less didn't work⟪ so⟫ I  (0.21, h8)
-  are we gathering data just to gather data⟦?⟧  →   with operational workflows? Or,⟪ are⟫ we  (0.17, h8)

#### L9 kv4 c43 (head h8) — work 0.029, rate 0.525 | cos(k, init)=0.26, cos(q, init)=0.38, cos(k, q)=+0.40

**Lens reads (trained; init in parentheses):**

- `key S`:  })\n\n\n · """\n\n\n · _estimators · UserDefaults · __)\n\n\n · _regex ·  ----------------------------------------------------------------------\n · .generated  *(init: ()))\n\n · '))\n\n · )'],\n · ")\r\n · """\r\n\r\n)*
- `key S_z`: _literals · .generated · ierrez · .parametrize ·  ^= · .Std · .detect · ANTE  *(init: @\n ·  Voc · CV · cv · )`\n)*
- `key R`:  assumption ·  when ·  just · oph ·  assumptions ·  Jord · tier ·  simply  *(init: half · -than ·  internally · -half · flu)*
- `key R_z`:  assumptions ·  assumption · =o ·  camper ·  when ·  Capcom ·  just · ificant  *(init:  internally · half ·  qualifying ·  fluores ·  ice)*
- `query S`:  literally ·  weird ·  freaking ·  easily ·  meaningless ·  ability ·  immediately ·  folks  *(init:  vastly ·  hugely ·  envis ·  genuinely ·  glor)*
- `query S_z`:  literally ·  smelling ·  flashed ·  sped ·  drivers ·  instrumental ·  teasing ·  whites  *(init: 新增 · 院 ·  envis ·  vive ·  Vect)*
- `query R`:  finally ·  eventually ·  inf ·  Later ·  basically ·  meanwhile ·  later ·  essentially  *(init: uku ·  research · achen · izable · thal)*
- `query R_z`:  eventually ·  basically ·  inf ·  Later ·  finally ·  essentially · Later ·  however  *(init:  flashed · izable ·  DEF ·  deficits · 559)*

**Top keys:**

-  the above mentioned method is not practical, then follow⟪ the⟫ below steps
-  for vets, and put it right in front of⟪ the⟫ users."⏎⏎
- ’s flaws is actually how good-hearted everyone is.⟪ Claire⟫’s biggest
-  port 3389 although you can change this.⏎⏎⟪The⟫ other option
-  be disrupted under the Uranus transit. Therefore a⟪ Jupiter⟫ transit can
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  spot a LinkedIn spammer is seeing people who advertise⟪ the⟫ number of
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 4. Target account will be empty obviously⟦,⟧  →   too.⏎  4.⟪ Target⟫ account  (0.16, h8)
-  her narrow-mindedness and overprotectiveness⟦.⟧  →   how good-hearted everyone is.⟪ Claire⟫’s  (0.59, h8)
-  find. Youtube is a search engine,⟦ and⟧  →   it's hard to find.⟪ Youtube⟫ is  (0.45, h8)
-  heard of the term "back casting"...⟦and⟧  →  ¦improve this answer⏎⟪Back⟫testing  (0.26, h8)
-  Despite having the interpretation from the Moon and⟦ Venus⟧  →   the interpretation from the Moon and⟪ Venus⟫ trans  (0.38, h8)
-  clueless that the guy is into her⟦.⟧  →  The shy, book nerd character⟪ haha⟫.  (0.25, h8)

### L9 kv5

#### L9 kv5 c46 (head h10) — work 0.083, rate 0.607 | cos(k, init)=0.09, cos(q, init)=0.40, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`: STIT · /'. · 558 ·  Trot · jav · .'. · !')\n\n · IAM  *(init:  opportunities ·  prospects ·  consequences ·  impression ·  Opportunity)*
- `key S_z`: STIT · func · .= · <? · /'. · )!= · 588 · "]=  *(init:  prospects ·  impression ·  Quest ·  SUBSTITUTE · inion)*
- `key R`: rant ·  where ·  too ·  being ·  and ·  until ·  each ·  such  *(init:  Osborne ·  afforded ·  offered · aries · sonian)*
- `key R_z`: rant ·  Frau ·  the ·  too ·  when ·  until ·  before · utan  *(init:  Osborne ·  offered ·  pap ·  outlined ·  afforded)*
- `query S`:  freaking ·  understandably ·  someday ·  largely ·  supposedly ·  abound ·  glorious ·  squarely  *(init:  partly ·  understandably ·  adequately ·  deepen ·  sadly)*
- `query S_z`:  toujours ·  defiant ·  someday ·  oasis ·  savoir ·  miser ·  freaking ·  longtime  *(init: mediately ·  itens ·  deepen · Immediately ·  Immediately)*
- `query R`:  live ·  living ·  favorite ·  aboard ·  a ·  Vari · our · favorite  *(init:  research · 任务 ·  DIY ·  mission ·  answers)*
- `query R_z`:  live ·  Vari ·  a · favorite ·  aboard ·  favorite ·  on ·  living  *(init: 任务 · affe · illus ·  DIY ·  research)*

**Top keys:**

-  Probably you were under the influence of a Uranus⟪ transit⟫. When
-  an engaging young couple, who happen to have intellectual⟪ disabilities⟫.⏎⏎Gab
-  the Hockey Canada beat stop using that phrase "Canadian⟪ soil⟫" once
-  the place of clean air. The house was on⟪ fire⟫!⏎Rec
-  helix in Brl1 is required for nuclear⟪ pore⟫ complex bi
-  $10⏎Minimum option price⏎⏎How does binary⟪ options⟫ brokers make
-  is related to me?⏎⏎⏎⏎⏎⏎A and B are two⟪ taps⟫ which can
-  article. I definitely do think solar energy and tiny⟪ houses⟫ go well

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  And that wont be fun."⏎I grit⟦ my⟧  →  ⟪Hell⟫'s  (0.90, h10)
- 1068 1038 JavaTM ⟦2⟧  →  ⟪Gain⟫ up  (0.89, h10)
-  are anchored in liberal traditions; both began⟦ as⟧  →  ⟪Ele⟫ven  (0.86, h10)
- family Saturniinae.[1]⟦ It⟧  →  ⟪Act⟫ias  (0.80, h10)
-  read?⏎I'll never read the Lord⟦ of⟧  →  ⟪This⟫ blog  (0.87, h10)
-  a security flaw in Facebook’s “View⟦ As⟧  →  ⟪Cy⟫ber  (0.93, h10)

#### L9 kv5 c106 (head h10) — work 0.065, rate 0.473 | cos(k, init)=0.41, cos(q, init)=0.12, cos(k, q)=-0.01

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe ·  portray · (the · —the · …the · THE · :The ·  looming  *(init:  understandably ·  officially ·  vastly ·  largely ·  mostly)*
- `key S_z`:  portray ·  Hispanics ·  Bringing ·  usher ·  Thom ·  Populate ·  coh ·  nella  *(init:  externally ·  personn ·  almost ·  amongst ·  toujours)*
- `key R`:  following ·  slightest · oretical ·  &# ·  outset ·  entirety ·  likes · ilk  *(init: inte · uve · inic · soles · Contents)*
- `key R_z`:  outset · ilk ·  slightest · olog · .enqueue · (et ·  &# ·  En  *(init: inte · ortal · issenschaft · inic · -General)*
- `query S`:  abound ·  hopefully ·  freaking ·  supposedly ·  arguably ·  anymore ·  vastly ·  somehow  *(init:  largely ·  greatly ·  understandably ·  heavily ·  vastly)*
- `query S_z`:  abound ·  touted ·  anymore ·  supposedly ·  whim ·  freaking ·  geared ·  purposely  *(init:  clich ·  frivol ·  kinds ·  later ·  reperc)*
- `query R`:  champion ·  besides ·  players · LED · ALLED · oin ·  here · ave  *(init: oron · ?\n\n\n\n · YW ·  conven · awa)*
- `query R_z`:  champion ·  besides · ALLED · LED ·  players ·  not ·  upgrading · ave  *(init: oron · .Windows · YW · awa ·  conven)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  Entrepreneurs. Trevoy's inspiration comes from⟪ the⟫ importance of
-  save his career. Almost any player that comes to⟪ the⟫ Bluehole
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  consequences. CHAPTER 20 EMOTION ⟦529⟧  →  ⟪Gain⟫ up  (0.95, h10)
-     5020 Bergen⏎⏎prote⟦ome⟧  →  ⟪•⟫ E  (0.84, h10)
-  2. HADOOP-126⟦9⟧  →  ⟪Uploaded⟫ image  (0.99, h10)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.99, h10)
-  News -⏎Switch Lights⏎⏎The lights are⟦ on⟧  →  ⟪The⟫ Biggest  (0.87, h10)
-  Lee⏎⏎I’ve reviewed themes for N⟦AR⟧  →  ⟪K⟫ur  (0.79, h10)

#### L9 kv5 c12 (head h10) — work 0.016, rate 0.478 | cos(k, init)=0.40, cos(q, init)=0.25, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  Often ·  almost ·  already · often ·  officially ·  openly ·  often ·  easily  *(init:  Annie · Allen · _OD · Al · En)*
- `key S_z`: і · 08 · 8 ·  Eg · As · -al ·  Al · -O  *(init:  Ange ·  Annie · employer · OA · Events)*
- `key R`: quin · inqu ·  hypers ·  DOI · ñas ·  Partner ·  SIDE · _side  *(init: AGE · prefer · _native · oplay · -",)*
- `key R_z`:  SIDE · ñas · quin ·  DOI ·  hypers ·  Sunderland ·  jose · _goto  *(init: prefer · AGE · -", · =head ·  screaming)*
- `query S`:  abound ·  mainstream ·  largely ·  vastly ·  commonplace ·  greatly ·  elsewhere ·  overwhelmingly  *(init: -an ·  herbal ·  Elder ·  Organic · (an)*
- `query S_z`:  hect ·  reperc ·  enorm ·  layered ·  abound ·  ley ·  hyster ·  commonplace  *(init: _er · -an · (an ·  Erotic ·  ponds)*
- `query R`:  enf · mun ·  ect ·  hyper ·  nd ·  ab ·  enlist · vil  *(init: abor ·  insult ·  open ·  interpersonal ·  elder)*
- `query R_z`:  enf ·  nd ·  ect ·  enlist ·  Ting ·  ab ·  <!-- · 915  *(init: abor ·  insult ·  open ·  outdoor ·  bil)*

**Top keys:**

-  days if you are an avid fan of cocktails.⟪ In⟫ many classic
-  manufacturing approach could sell similar products at lower prices.⏎⏎⟪In⟫ addition,
-  another wake up call to do something about it.⏎⏎⟪We⟫ expect the
-  central means by which totalitarian regimes control their populace.⏎⏎⟪To⟫ do this
- ake some Action – Flamin’ Groovies⏎⏎⏎⏎⟪In⟫ my last
- ! 」⏎⏎I ignore the auditory hallucination.⟪ There⟫ is nothing
-  painstakingly slow all that same time. I had⟪ a⟫ hard time
-  deeper to find the real problems affecting the Dodgers.⏎⏎⟪While⟫ it's

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 5 Portland, OR⏎⏎Center for Problem⟦-O⟧  →  ⟪201⟫5  (0.97, h10)
-  some of the most socially impactful disorders -⟦ Alzheimer⟧  →  ⟪•⟫ E  (0.89, h10)
- ates and rabbits have suggested the feasibility of⟦ an⟧  →  clinical studies in animal models involving⟪ b⟫bro  (0.43, h10)
-  and army. South American states immediately called⟦ an⟧  →  ⟪Col⟫omb  (0.72, h11)
- —March 2007⏎⏎⏎Escher⟦ich⟧  →  ⟪⏎⏎⟫Volume  (0.87, h10)
-  Def and Trevoy Pointer have put together⟦ an⟧  →  ⟪"This⟫ all  (0.68, h10)

#### L9 kv5 c121 (head h10) — work 0.015, rate 0.405 | cos(k, init)=0.42, cos(q, init)=0.68, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  therefore ·  thus ·  duly ·  nevertheless ·  belong ·  wholly ·  radically  *(init: """\r\n\r\n · """\n\n\n · ...\n\n\n\n\n\n ·  ]\n\n\n · '))\n\n\n)*
- `key S_z`: iday · hil · drag · ="../../../ · .qual · ../../ · Nota · sal  *(init: iran · Resize · drag · ----- ·  '=',)*
- `key R`:  ← ·  nowrap · onta ·  —\n\n ·  Bis · ?\n\n\n\n ·  barr · **\n\n  *(init:  @@ · ema · INET · AGES · aria)*
- `key R_z`:  ← ·  GN · .nt ·  Bis · onta ·  noc ·  Escorts ·  barr  *(init:  @@ ·  FAQs · ema · aria · AGES)*
- `query S`: \x0c\n · /or ·  duly · /her ·  urgently ·  Vatican ·  sadly ·  nowadays  *(init:  lately ·  THIS ·  lurking ·  recently ·  sadly)*
- `query S_z`: \x0c\n · 글 ·  +++ · änner · >>>>>>>> · /or · .want ·  fich  *(init:  +++ ·  Welcome ·  welcome ·  aussi · Nota)*
- `query R`: redo · chai ·  tod ·  wedding · pair · Annotations ·  halo ·  vou  *(init:  readers ·  tod ·  reader ·  că ·  Visitor)*
- `query R_z`: Annotations · chai ·  tod ·  Sid ·  halo ·  Sul ·  ace ·  wedding  *(init:  tod · Ya ·  readers ·  Visitor ·  că)*

**Top keys:**

-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
-  OR⏎⏎Center for Problem-Oriented Policing⟪⏎⏎⟫Powerd
-  Salivary Surgery ¦ Salivary Gland⟪⏎⟫Saliv
-  2. HADOOP-1269⏎⏎⟪DFS⟫ Scalability
-  institution with a 2 week history of chills⟪ and⟫ non-product
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  the free encyclopedia⏎  (Redirected from⟪ Luna⟫ moth)⏎
-  2012⏎⏎Gracen's 4th⟪ Birthday⟫!⏎⏎On

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , every weight is gyno nipples⟦ fat⟧  →  Gyno nipples fat inverted⟪⏎⏎⟫types  (0.64, h11)
-  vac- cines have how does binary⟦ options⟧  →  10⏎Minimum option price⏎⏎⟪How⟫ does  (0.30, h10)
-  5. Fails tohaag⟦and⟧  →   Catch: Haag and Sons⟪⏎⏎⟫Making  (0.58, h11)
-  below.⏎⏎  • Soya Isofl⟦av⟧  →  Soya Isoflavones⟪⏎⏎⟫Dos  (0.45, h11)
-  presence of a newly created block. The⟦ second⟧  →   getAdditionalBlock(). The first⟪ method⟫ in  (0.22, h10)
-  CSP magazine earlier this year [CSP⟦—⟧  →   Editor/Tobacco, CSP⟪⏎⏎⟫Jim  (0.61, h10)

### L9 kv6

#### L9 kv6 c56 (head h13) — work 0.259, rate 0.547 | cos(k, init)=0.30, cos(q, init)=0.19, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  hoped ·  yeah ·  oddly ·  mainly ·  largely ·  luckily ·  strangely  *(init: ël · lec · *l · whether · ín)*
- `key S_z`: ensely · whether ·  hoped · .only ·  oneself ·  differed ·  midst ·  succeeds  *(init: ； · ‐ · ‑ · \t        · \t )*
- `key R`:  ups ·  incompatible · ondon · pler · enses · ; · rique · -hit  *(init: quel · #$ ·  Cod · (code · Card)*
- `key R_z`:  ups ·  incompatible · ; · -hit · pler · ondon ·  enumerate · enses  *(init:  Cod · Card · (code ·  Gö · quel)*
- `query S`:  largely ·  mostly ·  freaking ·  hopefully ·  understandably ·  supposedly ·  mainly ·  arguably  *(init:  sopr ·  Shel ·  orchest ·  Prel ·  lantern)*
- `query S_z`:  frivol ·  supposedly ·  largely ·  mostly ·  preferably ·  Ironically ·  presumably ·  originals  *(init:  Shel ·  sopr ·  orchest ·  parc ·  laisse)*
- `query R`:  dec ·  automatically ·  basically ·  actually ·  also ·  band ·  research ·  at  *(init: cheon · CO · aco · oven · ovid)*
- `query R_z`:  automatically ·  dec ·  basically ·  also ·  at ·  actually ·  band ·  directly  *(init: cheon · IV · * · CO · 章)*

**Top keys:**

-  ⏎⏎1. What is your favorite book to⟪ movie⟫ adaptation?⏎
-  00⏎⏎The cost of 15 kgs⟪.⟫ of sugar
-   3. Hobo Brazil (Brazil edition⟪ only⟫)⏎ 
-       time. The mentioning of the command sends sh⟪ivers⟫ down their
-  meals. The size and number, as well as⟪,⟫ symptoms of
-  activity level:⏎⏎  1. None, e⟪.g⟫. bed
- 530 PART IV HIGHER FUNCTIONS A study binary⟪options⟫ brokers org
-  TV console hack⏎⏎⏎⏎  • IKEA LACK⟪ TV⟫ unit.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ing/⏎⏎Other suggestions?⏎⏎share¦im⟦prove⟧  →  ⟪Take⟫ the  (0.95, h12)
-  Johnson, J. R. (200⟦7⟧  →  ⟪⏎⏎⟫Volume  (0.90, h12)
-  • Visitor Address⏎    Thormø⟦hl⟧  →  ⟪•⟫ E  (0.95, h12)
- ⏎Actias luna⏎(Lin⟦na⟧  →  ⟪Act⟫ias  (0.88, h12)
- adoop Common⏎  2. H⟦ADO⟧  →  ⟪Uploaded⟫ image  (0.98, h12)
-  diet of 8,700 kiloj⟦ou⟧  →  ⟪Learn⟫ About  (0.97, h12)

#### L9 kv6 c14 (head h13) — work 0.127, rate 0.436 | cos(k, init)=0.33, cos(q, init)=0.37, cos(k, q)=-0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  moreover ·  recently ·  arguably ·  radically ·  abound ·  whatsoever ·  nevertheless  *(init:  continually ·  thankfully ·  primarily ·  hopefully ·  recently)*
- `key S_z`:  moreover ·  contrary ·  contends ·  reluctance ·  furthermore ·  consists ·  likewise ·  similarly  *(init:  likewise ·  previously · 我们 ·  periodically ·  continually)*
- `key R`: which ·  hence · mint · \xa0\n · ator · \xa0 ·  QtCore ·  phantom  *(init: %.\n\n · ".\n\n · ().\n · "." · mour)*
- `key R_z`:  hence · 否 · which · mint · IBC · utive ·  QtCore · so  *(init: ".\n\n · %.\n\n · ").\n\n · .\n\n ·  García)*
- `query S`:  abound ·  vastly ·  supposedly ·  decidedly ·  intensely ·  largely ·  ubiquitous ·  squarely  *(init:  isActive ·  behaving ·  Dominion ·  startTime ·  consc)*
- `query S_z`:  abound ·  cuckold ·  hostage ·  decidedly ·  captive ·  busy ·  supposedly ·  stagnant  *(init:  isActive ·  consc · .epoch ·  gameOver ·  Dominion)*
- `query R`:  purely · \xa0 ·  living ·  either ·  solely · esser ·  people ·  services  *(init: Pen · (an · ital · ita · ".")*
- `query R_z`:  purely ·  solely ·  either ·  lower ·  entirely · esser ·  living ·  people  *(init: (an · Pen · fu · uous · Aware)*

**Top keys:**

- 3 timeframes to roughly gauge bias of market now⟪.⟫ Similarly,
-  America so that Colombia becomes the regional hub for operations⟪.⟫ On 
-  point source is high enough to warrant epidemiologic investigation⟪.⟫ Second,
-  need to convert your energy to use regular appliances⟪⏎⏎⟫Like I
-  of Scripture to make points that it simply doesn't⟪ because⟫ of either
-  if we dont do something about climate change or adapt⟪,⟫ said Ana
-  fast by the allure of the ocean and its ecology⟪.⟫ As fish
-  their desire for love to a movie made with them⟪.⏎⏎⟫Casting

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , R. These areas that receive projections⟦ from⟧  →  ⟪Gain⟫ up  (0.95, h13)
-  in about 1.3% of⟦ the⟧  →  ⟪Select⟫ Page  (0.98, h13)
- , express or implied, is given in⟦ connection⟧  →  ⟪Learn⟫ About  (0.94, h13)
-  gain 20%?⏎⏎⏎⏎⏎⏎⏎One litre⟦ of⟧  →  ⟪A⟫pt  (0.92, h13)
-  Jewels⏎⏎Key Concepts⏎Three marks⟦ of⟧  →  ⟪Psych⟫ology  (0.95, h13)
-  process of doing something, typically to achieve⟦ an⟧  →  ⟪Say⟫ it  (0.94, h13)

#### L9 kv6 c71 (head h13) — work 0.028, rate 0.475 | cos(k, init)=-0.20, cos(q, init)=0.23, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  largely ·  nevertheless ·  albeit ·  mainly ·  desperately ·  probably ·  admittedly  *(init: ())),\n ·  }},\n · __))\n · ).\n\n\n\n ·  })),\n)*
- `key S_z`: etheless · oubtedly · Rather · Although · Quite ·  albeit · Though · Certainly  *(init:  ""\r\n ·  Fasc · -------------</ · ())),\n ·  }},\n)*
- `key R`: `` · &# · \x92 · &quot · ’: · ``, · uw · ansi  *(init: kest ·  bun · borough ·  again ·  banda)*
- `key R_z`: ``, · ’: · `` · \x92 · &# ·  ```\n · nym · ,’’  *(init:  bun ·  banda ·  effectively ·  living ·  again)*
- `query S`:  hopefully ·  blindly ·  supposedly ·  understandably ·  abound ·  wisely ·  purposely ·  elsewhere  *(init:  recently ·  hopefully ·  today ·  lately ·  yesterday)*
- `query S_z`:  blindly ·  wisely ·  whim ·  purposely ·  supposedly ·  Too ·  teamed ·  casually  *(init:  Fasc · igsaw ·  Realt ·  congrat ·  Chall)*
- `query R`: neo ·  Scr · ammo · osto · proof · confirmation · fur · plex  *(init: pez ·  fiss · ampo · bole · opard)*
- `query R_z`: Fragment ·  Scr · 899 · neo · ف · confirmation · (Sub ·  D  *(init:  fiss · pez · _scalar · bole · AYER)*

**Top keys:**

-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  student for their academic and athletic achievements. Additionally,⟪ the⟫ res-
-  space so that I could keep the desktop clear.⟪ The⟫ INSE
-  even a main character as more as side main).⟪ ⟫ Listening to
- One’s perspective determines how they view the world.⟪ The⟫ speaker or
- ⏎⏎With the enthusiastic support of the Saskatchewan government,⟪ the⟫ Canadian military
-  for Guillermo’s Furniture Store to thrive due to⟪ the⟫ abundant supply
- le and fast-paced lifestyle of the modern economy.⟪ Fortunately⟫ there are

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  binary options brokers make money⏎⏎Instant payments⟦⏎⏎⟧  →  ⟪Gain⟫ up  (0.93, h13)
- -1269⏎⏎DFS Scalability:⟦ nam⟧  →  ⟪Uploaded⟫ image  (0.99, h13)
-  Download⏎Last checked : 21 Minutes⟦ ago⟧  →  ⟪Read⟫ The  (0.96, h13)
-  2 0 1 4⟦ Each⟧  →  ⟪Restaurant⟫ Development  (0.86, h13)
-  of chills and non-productive cough⟦.⟧  →  ⟪This⟫   (0.94, h13)
- : zhi-gnas). According to⟦ Jam⟧  →  ⟪Psych⟫ology  (0.92, h13)

#### L9 kv6 c86 (head h13) — work 0.013, rate 0.500 | cos(k, init)=0.03, cos(q, init)=0.03, cos(k, q)=-0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  ambitious ·  uphold ·  Growth ·  sacrifice · consult ·  profits ·  clutter ·  politics  *(init:  Samantha · .proxy ·  Athena · avra ·  Albania)*
- `key S_z`: stdout · consult · hor · itics · _OFF · rq · uja · rowth  *(init:  abdomen · .proxy ·  Samantha ·  Athena ·  senha)*
- `key R`: assen · \\: · '¦ · amel · ' · <strong · paste · mek  *(init: awei ·  itself · ique · .Mask · ates)*
- `key R_z`: assen · \\: · mek · oodles · vasion · .complete · '¦ ·  race  *(init: awei · etimes · .Mask · Hugh · ique)*
- `query S`:  freaking ·  supposedly ·  largely ·  arguably ·  hopefully ·  questionable ·  somehow ·  strangely  *(init:  software ·  panel ·  panels ·  propaganda ·  Software)*
- `query S_z`:  supposedly ·  freaking ·  strangely ·  allegedly ·  preferably ·  whatever ·  somehow ·  questionable  *(init:  Catalyst ·  github · MetaData ·  panels ·  APIs)*
- `query R`:  unknow ·  when ·  about · owitz · breaker ·  related · /help ·  Broken  *(init:  has ·  are ·  may ·  is ·  consists)*
- `query R_z`:  when ·  unknow · breaker ·  Blind · /st ·  about · When ·  blind  *(init:  has ·  are ·  consists ·  may ·  is)*

**Top keys:**

- )⏎  8. Hobo Brazil (Less⟪ Vocal⟫)⏎ 
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
-  Three Jewels⏎⏎Key Concepts⏎Three marks of⟪ existence⟫⏎Sk
-  and farmed seafood, etc.⏎⏎haagand⟪sons⟫8Ha
-  lock⏎⏎⏎⏎    • Type: Bug⏎    •⟪ Status⟫: Closed
- ies!⏎⏎⏎Saturday, November 8, 201⟪4⟫⏎⏎S
-  hence the similar title.smoke⏎⏎Predator of⟪ Flame⟫⏎⏎Laura
-  A L L 2 0 1 ⟪4⟫ Each location

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  5. Fails tohaag⟦and⟧  →   Local Catch: Haag and⟪ Sons⟫⏎⏎  (0.98, h13)
-  simply allow RDC connections locally.⏎⏎share⟦¦⟧  →  Thanks in advanced!!⏎⏎share¦⟪im⟫prove  (0.44, h13)
- megan said...⏎⏎i haven't seen⟦ indian⟧  →   2008⏎⏎Why Indian⟪ Idol⟫   (0.56, h13)
- , you'll find more options.⏎⏎share⟦¦⟧  →   any data loss.⏎⏎share¦⟪im⟫prove  (0.66, h13)
- can do". I firmly believe that “⟦Ay⟧  →  Ay⟪iti⟫ Kap  (0.91, h13)
-  you need, at what frequency.⏎⏎share⟦¦⟧  →  /⏎⏎Other suggestions?⏎⏎share¦⟪im⟫prove  (0.63, h13)

### L9 kv7

#### L9 kv7 c99 (head h14) — work 0.083, rate 0.490 | cos(k, init)=0.25, cos(q, init)=0.52, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  imprison ·  swirling ·  believable ·  starvation ·  obsession ·  murky ·  erotic ·  immigrant  *(init: GridLayout · iendo · editable · dfunding · invoices)*
- `key S_z`:  starvation ·  imprison ·  rematch ·  reconnect ·  ofstream ·  erotic ·  deportation ·  Blowjob  *(init: Injector · _bid ·  webView · editable · invoices)*
- `key R`:  and · /en · /L · ational · anna · ist ·  (< · /j  *(init: ogl · Official · ICY · ential ·  diagrams)*
- `key R_z`:  and · /en · /j · /L · /z · ational · /con · /st  *(init:  diagrams · Official · [ii · _xx · ogl)*
- `query S`:  freaking ·  abound ·  understandably ·  arguably ·  supposedly ·  startling ·  vastly ·  hopefully  *(init:  worldwide ·  terrifying ·  startling ·  jungle ·  intensely)*
- `query S_z`:  Ironically ·  abound ·  freaking ·  clums ·  whim ·  spanking ·  damning ·  supposedly  *(init:  explosives ·  Jungle ·  spaceship ·  jungle ·  exploding)*
- `query R`:  fa · Incomplete · \xa0 ·  band ·  flash · /fa ·  undo · obar  *(init: .New ·  Ches ·  famously · isky ·  Brock)*
- `query R_z`:  fa · Incomplete · /fa ·  bargain ·  undo · EL ·  band ·  flash  *(init: .New ·  Ches · avage · Over · Fantastic)*

**Top keys:**

-  an engaging young couple, who happen to have intellectual⟪ disabilities⟫.⏎⏎Gab
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
-  Editor: Gupta et al. raise important issues regarding⟪ molecular⟫ profiling as
-  of “Schizophrenia”⏎⏎Excerpted from⟪ Nutrition⟫ and Mental
-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  the pitching staff to Frank and Jamie McCourt's⟪ divorce⟫. But
-  each section of the article. I definitely do think⟪ solar⟫ energy and
- . When Uranus strikes you know it! In⟪ astrology⟫ Uranus

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ies!⏎⏎⏎Saturday, November 8,⟦ ⟧  →  ⟪This⟫ blog  (0.86, h14)
-  -⏎Switch Lights⏎⏎The lights are on⟦⏎⏎⟧  →  3) - News -⏎Switch⟪ Lights⟫⏎⏎  (0.95, h14)
-  Professor, updated September 29, ⟦201⟧  →  ⟪Communication⟫ and  (0.91, h14)
-  lifetime chance of dying from accidental drowning (⟦1⟧  →  ⟪Written⟫ by  (0.55, h14)
- IRE) -- 12/26/⟦201⟧  →  ⟪Crow⟫dfunding  (0.83, h14)
- 0⏎up to 92%⏎Minimum⟦ deposit⟧  →  ⟪Gain⟫ up  (0.71, h14)

#### L9 kv7 c44 (head h15) — work 0.034, rate 0.445 | cos(k, init)=0.38, cos(q, init)=0.52, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`: The ·  The ·  the ·  THE · THE · >The · …the ·  a  *(init: The · )]\n\n ·  the · '))\n\n · .”\n\n\n\n)*
- `key S_z`: が · tbody · _'+ · ณ · \x80 · 其 · chez · .*\n  *(init:  the · the · The ·  The · \tThe)*
- `key R`: wan · od · mit ·  bases ·  supposed ·  host · Avg ·  newPath  *(init: oret ·  following · assy · cept · oretical)*
- `key R_z`: wan · mit · ("( · FAULT · gen · WAR ·  Kun · perf  *(init: oret ·  perfectly · assy ·  following · ARK)*
- `query S`:  vastly ·  angst ·  abound ·  largely ·  startling ·  Ironically ·  squarely ·  swirling  *(init:  cleanly ·  blatantly ·  shimmer ·  swirling ·  squarely)*
- `query S_z`:  angst ·  thwart ·  Ironically ·  shimmer ·  solidarity ·  swirling ·  vastly ·  Jewelry  *(init:  intertw ·  Velvet ·  blanc ·  bgcolor ·  candid)*
- `query R`: , ·  and ·  " · ardon ·  basically ·  various ·  *** ·  when  *(init:  its ·  homes ·  N ·  § ·  `)*
- `query R_z`: , ·  and ·  *** ·  " · ardon ·  basically ·  around ·  at  *(init:  N ·  ` ·  § ·  almost ·  its)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  have not come across a song that IS tied to⟪ the⟫ series and
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  12/26/2012 --⟦ Mart⟧  →  ⟪Crow⟫dfunding  (0.80, h15)
- cherichia coli Cluster Evaluation⏎⏎C⟦ite⟧  →  ⟪⏎⏎⟫Volume  (0.75, h15)
-  is more to come. And sweet baby⟦ Jesus⟧  →  ⟪Read⟫ The  (0.73, h15)
- 5669463776_afe945920⟦c⟧  →  ⟪Say⟫ it  (0.75, h15)
-  email address has changed to⏎⏎Thanks lo⟦vel⟧  →  ⟪This⟫ blog  (0.79, h15)
-  SUNY⏎Site Menu ▼⏎⏎⟦Cr⟧  →  ⟪201⟫5  (0.66, h15)

#### L9 kv7 c50 (head h14) — work 0.019, rate 0.504 | cos(k, init)=0.02, cos(q, init)=0.18, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  a ·  the ·  THE · ْ ·  this ·  an · ‘s ·  THIS  *(init: ño · ='+ · _noise · .Connect · ")})*
- `key S_z`:  a · =” · е · ْ · sb · ) ·  '' · 1  *(init: _noise ·  Falls · _quote · _shot · ")==)*
- `key R`:  ${ · \x92 · forward ·  [...]\n\n · soever · avar · war · `,\n  *(init: vang ·  WON · ises ·  DEFAULT ·  NOT)*
- `key R_z`: \tlib ·  ${ · .Notification · gener · forward · 球 · Texture · \ta  *(init:  WON ·  DEFAULT ·  NOT ·  scientifically · 172)*
- `query S`: """\r\n\r\n · """\n\n\n · """\n\n · ')\r\n\r\n · ()))\n\n · '))\n\n · '))\n\n\n · ")\r\n\r\n  *(init: ])\r\n\r\n · })\r\n\r\n · ]\r\n\r\n · ))\r\n\r\n · ')\r\n\r\n)*
- `query S_z`: """\n\n\n · """\r\n\r\n · """\n\n ·  -*-\n · """\n · '\n\n\n\n · ,...\n\n · .\n\n\n\n\n\n\n\n\n\n\n\n  *(init: IVITY · STRACT · abit · ?\n\n\n\n\n\n · USE)*
- `query R`: clas · uru · -Mobile · ри ·  moo · irts · ews · ục  *(init:  hypoc ·  navig ·  Sit · atters ·  infographic)*
- `query R_z`: clas · uru · ри · ат · brace · ục ·  moo · -Mobile  *(init:  hypoc ·  Sit ·  navig · _heap ·  DPI)*

**Top keys:**

-  sjh.JPG⏎Scientific classification⏎Kingdom⟪:⟫ Animalia
-  the company. "The biggest problem with other apps⟪ like⟫ this is
- , not even light, can escape. The theory⟪ of⟫ general rel
-  a brain injury⏎⏎The brain is several pounds of⟪ a⟫ jelly-like
-  in the National League. People have blamed the team⟪'s⟫ poor start
-  of a particular cryptocurrency. They are limited entries in⟪ a⟫ database that
-  neonates, mothers can be caused by hormones,⟪ which⟫ act over
-  invoked when a datanode confirms the presence of⟪ a⟫ newly created

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  how hard they try, Google is inde⟦struct⟧  →   they try, Google is inde⟪struct⟫ible  (0.88, h14)
-  to the spinal cord and controls survival functions⟦,⟧  →   cerebellum and the brain⟪ stem⟫(d  (0.29, h14)
-  the Blue Moose? It's amaz⟦eb⟧  →   Moose? It's amaz⟪eb⟫alls  (0.74, h14)
-  picking inadequate ones as it will just tw⟦of⟧  →   ones as it will just tw⟪of⟫old  (0.98, h14)
- ated by our own skin, or pe⟦eling⟧  →   our own skin, or pe⟪eling⟫ soaked  (0.30, h14)
-  curiosity, it was during the 196⟦0⟧  →  , it was during the ⟪196⟫0  (0.69, h14)

#### L9 kv7 c18 (head h14) — work 0.016, rate 0.454 | cos(k, init)=0.38, cos(q, init)=0.69, cos(k, q)=+0.46

**Lens reads (trained; init in parentheses):**

- `key S`:  recently ·  roundup ·  rant ·  Recently ·  blog ·  HERE ·  journalism ·  blogs  *(init: review ·  delic · .assertAlmostEqual · _ADC ·  QUEUE)*
- `key S_z`: /lists · _Resource ·  BELOW ·  Submitted ·  Archives ·  Wiki · dlg · 网  *(init:  delic · review · preview · .invoke ·  griev)*
- `key R`:  here ·  spoilers · onda ·  topic ·  please · -request ·  herein ·  clarified  *(init: illard · elas · andle ·  topic ·  topics)*
- `key R_z`:  clarified · CEL ·  here · -request ·  commenting ·  HERE ·  clarification ·  forum  *(init:  topics ·  topic · _spacing · flare ·  salle)*
- `query S`:  complaint ·  LJ ·  Aussie ·  😉\n\n ·  complaining ·  complain ·  complaints · }\r\n\r\n  *(init:  []\n\n · })\r\n\r\n · >>\n\n · ?!\n\n · ;\r\n\r\n)*
- `query S_z`:  LJ · nore · Links ·  complaint ·  sais · .help · ength ·  []\n\n  *(init:  []\n\n · iffs ·  []\n ·  []\r\n\r\n · CDATA)*
- `query R`:  blog ·  posted ·  nett ·  forum ·  Intr ·  Blog ·  webinar · ewith  *(init:  elabor ·  readers ·  blog ·  discussion ·  Tumblr)*
- `query R_z`:  blog ·  Intr ·  posted · caffe ·  Blog ·  pytest ·  webinar ·  forum  *(init:  elabor ·  discussion ·  readers · caffe ·  blog)*

**Top keys:**

-  easy and fast.⏎⏎This is not another of those⟪ posts⟫ that you
- share¦improve this answer⏎I upv⟪oted⟫ this answer
-  of the World Bloggers Award⏎⏎I was recently⟪ nominated⟫ for the
-  has a challenge out to which I actually want to⟪ post⟫ a response
-  there. Rather than hide it away, I'm⟪ including⟫ rebutt
-  to address the problem and to evaluate responses. The⟪ guide⟫ addresses tourist
-  acknowledgement to the Princeton Bio Brain Center for permission to⟪ reprint⟫.⏎Following
-  that in the context of a short (ish)⟪ blog⟫ post.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  this page. I've reposted it⟦ below⟧  →  . I've reposted it⟪ below⟫.⏎⏎  (0.35, h15)
- I upvoted this answer, but⟦ agree⟧  →  voted this answer, but⟪ agree⟫ don  (0.39, h14)
-  the investment dollars were flowing.⏎⏎Here's⟦ part⟧  →   dollars were flowing.⏎⏎Here's⟪ part⟫ of  (0.57, h14)
-  that claim against Gandhi. If yes,⟦ I⟧  →   to define our present character.⟪ I⟫ just  (0.09, h14)
-  determined in two parts. In a later⟦ post⟧  →   two parts. In a later⟪ post⟫ we  (0.78, h14)
-  the context of a short (ish)⟦ blog⟧  →   of a short (ish)⟪ blog⟫ post  (0.38, h14)

### L14 kv0

#### L14 kv0 c91 (head h0) — work 0.080, rate 0.523 | cos(k, init)=0.24, cos(q, init)=0.79, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  incorporation ·  Modern ·  systematically ·  captivating ·  motivations ·  influencing ·  diagnostics · Modern  *(init:  figuring · datasets ·  battleground ·  Molly ·  Shutdown)*
- `key S_z`:  incorporation ·  modifies ·  regulates ·  Modern · _successful ·  diagnostics ·  regulating ·  regulations  *(init:  figuring · .until ·  battleground ·  RuntimeError · _Property)*
- `key R`:  &# · \\_ · \x08 ·  `` · &# · &nbsp ·  \\$ ·  ``(  *(init: ting · .googleapis · ted · nic · nist)*
- `key R_z`: \\_ · \x08 ·  &# · ized · ist · ities ·  erectile ·  ``  *(init: ting · nic · nist · .googleapis · .regex)*
- `query S`:  freaking ·  looming ·  badass ·  vastly ·  abound ·  basically ·  supposedly ·  downright  *(init:  freaking ·  badass ·  looming ·  petty ·  rampant)*
- `query S_z`:  freaking ·  whatsoever ·  sebuah ·  openly ·  petty ·  officially ·  purely ·  oversees  *(init:  gypsum ·  vera ·  petite ·  VIA ·  filetype)*
- `query R`: emy ·  entr ·  organ ·  cbd · і ·  […]\n\n ·  ostensibly ·  \xad  *(init: ouce ·  \xad · verse · ″ · ′)*
- `query R_z`:  entr ·  organ · emy ·  […]\n\n ·  ostensibly · і ·  \xad · ouce  *(init: ouce ·  \xad · verse ·  cbd · ′)*

**Top keys:**

- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
-  I turn and run off in the direction of the⟪ news⟫ tower.⏎
-  of ⏎      time. The mentioning of the command⟪ sends⟫ shivers
-  be really useful).⏎⏎I come to talk about the⟪ passive⟫ generation of
- ⏎⏎DI Calculator Disclaimer⏎⏎The values provided by the⟪ Daily⟫ Intake
-  CSP⏎⏎Jim Fisher (CSP Daily News /⟪ Convenience⟫ Stores)⏎⏎
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  government, the Canadian military is partnering with Regina’s⟪ Public⟫ and Catholic

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- UTO, but I have not come across⟦ a⟧  →   Rock Lee⏎⏎I’ve reviewed⟪ themes⟫ for  (0.59, h0)
- andsons8Haag and Sons,⟦ our⟧  →   Archives: local seafood⏎⏎The⟪ Local⟫ Catch  (0.26, h0)
- ‘You will be briefed on the functions⟦ of⟧  →   appear on the screen.⏎⏎‘⟪Combat⟫ant  (0.36, h0)
-  and office furniture section, I found this⟦ adjustable⟧  →  Simple Adjustable⟪ Standing⟫ Desk  (0.42, h0)
-  San Francisco or Seattle, try building [⟦a⟧  →  What Are the Hot Markets for⟪ Convenience⟫ Store  (0.52, h0)
-  cryptocurrencies, firewood.⏎⏎⏎2. What⟦ is⟧  →  I come to talk about the⟪ passive⟫ generation  (0.46, h0)

#### L14 kv0 c30 (head h1) — work 0.027, rate 0.418 | cos(k, init)=0.38, cos(q, init)=0.63, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`: -------- ·  invalidated · )>= ·  protections ·  encaps · @$ · ******************** · *****\n  *(init: 890 · ."""\n · 89 · 880 · """\n)*
- `key S_z`: -------- · @$ · losures · )>= · €“ · )[" · gings · dings  *(init: otten · 890 · gens · crets · 130)*
- `key R`: û · \x08 · igure ·  ``( · –– · î · â · Â  *(init: s ·  itself · aurant · eller ·  certain)*
- `key R_z`: û · –– · igure · ё ·  ;)\n\n ·  '\r\n · î ·  как  *(init: 6 · ueue · URN · eller · solution)*
- `query S`:  freaking ·  abound ·  downright ·  rampant ·  squarely ·  blatant ·  looming ·  supposedly  *(init:  freaking ·  vastly ·  looming ·  rampant ·  abound)*
- `query S_z`:  makeshift ·  flurry ·  frivol ·  visceral ·  acknow ·  egreg ·  dangling ·  suppl  *(init:  filthy ·  PACK ·  ripple ·  makeshift ·  outbreak)*
- `query R`: ,...\n ·  extr · ...\n ·  Ã ·  tomb · htag · ...\n\n · з  *(init:  bil ·  carn ·  Cruc ·  inf ·  (...)*
- `query R_z`:  extr · ,...\n · з ·  tomb ·  Ã ·  admir ·  Doyle · )\n\n\n\n\n  *(init:  bil ·  carn ·  (... ·  inf ·  endpoint)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
-  and it helps that they've known each other for⟪ ⟫11 years
-  Individual Perception," in The Business Professor, updated September⟪ ⟫29,
- ceptions of unknown cause" is a better term.⟪ ⟫1.⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Peacock, Esq. on April⟦ ⟧  →  , Esq. on April⟪ ⟫29  (0.42, h0)
- eyray's Bar⏎Prev 1⟦ ⟧  →  eyray's Bar⏎Prev⟪ ⟫1  (0.40, h0)
-  sets behind a smokestack in Kansas City⟦.⏎⟧  →  -Related Deaths to Climate Change⟪⏎⏎⟫The  (0.30, h0)
-  Clm Immunol Immunopathol ⟦70⟧  →   al and social consequences. CHAPTER⟪ ⟫20  (0.12, h1)
-  12:14⏎⏎1 Answer ⟦1⟧  →    chrisaycock Jan⟪ ⟫15  (0.27, h0)
-  US Fourth Naval Fleet, disbanded in⟦ ⟧  →  . Between April and May ⟪200⟫6  (0.17, h0)

#### L14 kv0 c15 (head h0) — work 0.025, rate 0.474 | cos(k, init)=0.38, cos(q, init)=0.75, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  utilizes ·  unnecessarily ·  showcases ·  showcased ·  eliminates ·  embodies ·  portraying ·  invariably  *(init:  Determine ·  determine · etermine ·  initialize ·  determines)*
- `key S_z`:  eliminates ·  concludes ·  acknowledges ·  uncertainties ·  investigates ·  acknowledged ·  initializes · ENCIES  *(init:  recognize · istinguish ·  Determine ·  initialize · tell)*
- `key R`:  either · heets · ably ·  the · hift ·  some · /dis ·  a  *(init: able ·  them · /dis · them · ability)*
- `key R_z`:  either · heets · ably · chaft · /dis · ibly · hift ·  some  *(init: -in · /dis · /show · /watch · (ed)*
- `query S`:  thereby ·  somehow ·  dataArray ·  thereafter ·  fundament ·  nevertheless ·  abound ·  envis  *(init:  YOU ·  therefore ·  Also ·  PLEASE ·  🙂)*
- `query S_z`: 方式 ·  manière ·  nodeName ·  Lair ·  dataArray ·  Wenger ·  Venue ·  Flesh  *(init:  vous ·  TestUtils · .bean ·  saya · Vous)*
- `query R`:  located ·  actually ·  quietly ·  reportedly ·  consisting ·  literally ·  priorit ·  also  *(init:  summar ·  togg ·  dred ·  homeschool ·  bef)*
- `query R_z`:  located ·  actually ·  reportedly ·  quietly ·  also ·  literally ·  consisting ·  priorit  *(init:  summar ·  preview ·  bef ·  togg ·  dred)*

**Top keys:**

-  when he finished. Often you sense that the judges⟪ commit⟫ to their
-  poet, Ms Meena Knadasamy. She⟪ alleged⟫ in the
-  recipe. But bringing back the raw egg, by⟪ convincing⟫ a bar
-  should never start out asking how much data you should⟪ incorporate⟫ in your
- , there are a few MAP migration tools that can⟪ accomplish⟫ what you
-  to Jamgon Kongtrul, insight may be⟪ garnered⟫ by an
-  Canada as a “warrior nation” and routinely⟪ advances⟫ the reactionary
-  he was five. But our sources ⏎      could⟪ conclude⟫, that

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  for someone else.⏎⏎To comprehend the emotional⟦ response⟧  →  logical chart. The emotional response⟪ noticed⟫ in  (0.78, h0)
-  they simply wouldn't endure what you have⟦ to⟧  →   growing, they simply wouldn't⟪ endure⟫ what  (0.63, h0)
-  that he WORSHIPS it.⟦ We⟧  →   serves a purpose", we can⟪ conclude⟫ ⏎  (0.30, h0)
-  minutes to kill any bacteria. Then,⟦ they⟧  →   point in time, it was⟪ stated⟫ that  (0.34, h0)
- 40 server handler threads. serverThreads1⟦.html⟧  →   profiler. serverThreads40.html⟪ captures⟫ the  (0.68, h0)
- 't have focused on that, was trying⟦ to⟧  →   we often misinterpret it as⟪ accessing⟫ the  (0.25, h0)

#### L14 kv0 c32 (head h1) — work 0.024, rate 0.456 | cos(k, init)=0.31, cos(q, init)=0.55, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`:  ludicrous ·  meticulous ·  lofty ·  dismal ·  eclectic ·  cumbersome ·  precarious ·  majestic  *(init: _h · \th · _up · _ship · imat)*
- `key S_z`: ialized · ocations · ismatic · ENCIES · igmatic · minster · icrous ·  ludicrous  *(init: imat · yth · .tables · _ship · ह)*
- `key R`: -era · orld · /non ·  Uncategorized · @ · -looking · ‘s · ail  *(init: orn · ajar · ian ·  couple · thood)*
- `key R_z`: ail · -era · -fe · azard · -looking · .org ·  Greater · .multipart  *(init: orn · ajar ·  demonstr · .Attributes ·  wedding)*
- `query S`: ()))\n\n · """\r\n\r\n · ')\r\n\r\n · """\n\n · ))\r\n\r\n · ):\r\n\r\n · '))\n\n · ])\r\n\r\n  *(init: г · он · ."""\n · ол · Th)*
- `query S_z`: tbody · from · iple · import · aling · aled · ()))\n\n · olumn  *(init: ol · ri · rif ·  ret ·  O)*
- `query R`: -/ · \\- · vecs ·  slate · ucid ·  commodity · }` ·  ...)  *(init: zent · ovel · uc · cluster ·  l)*
- `query R_z`: -/ ·  commodity ·  slate ·  dimensional · ifecycle · vecs · }$ · \\-  *(init:  dispers ·  fiss · zent · -cluster ·  tri)*

**Top keys:**

-  • Drill⏎⏎Total Cost: $140⏎⏎C⟪ubby⟫ inspiration⏎⏎
-  may use confluence of direction for 3 time⟪frames⟫ to roughly
-  and trying to build a team that is meant for⟪ vintage⟫-era hockey
-  best know cocktails that use eggs are flips, s⟪ours⟫ and eg
- ! An evil ⏎      command from the epitim⟪y⟫ of H
-  stellar black hole is only likely to result from a⟪ heavyweight⟫ star whose
-  otherwise hot and humid hell, or wet and cool⟪ fungi⟫ growing inter
-  New Page⏎Add New Page Talk0⏎⏎⏎Trans⟪personal⟫ Psychology:

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- s blood flow to the brain. An⟦ an⟧  →   have long term consequences.⏎⏎An⟪oxic⟫ brain  (0.88, h0)
- 2. Otona wa Wakatte⟦ K⟧  →  tona wa Wakatte K⟪uren⟫ai  (0.53, h0)
-  that it can connect to the current source⟦ I⟧  →   as migrating emails from one I⟪map⟫ to  (0.54, h0)
- On April 1st, little Miss⟦ Gr⟧  →  , 2012⏎⏎Gr⟪acen⟫'s  (0.89, h0)
-  of Duty is a perennial beast, and⟦ Sky⟧  →  't take you long: Sky⟪landers⟫:  (0.81, h0)
-  than that of their assets alone.⏎⏎A⟦ val⟧  →   hire a chartered business val⟪uator⟫ to  (0.54, h0)

### L14 kv1

#### L14 kv1 c116 (head h3) — work 0.087, rate 0.534 | cos(k, init)=0.09, cos(q, init)=0.39, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`:  blockbuster ·  sparkle ·  angst ·  glitch ·  badass ·  voyeur ·  survivor ·  rant  *(init: Yeah ·  Hwy ·  Yeah ·  Clin ·  Firstly)*
- `key S_z`:  Sweep ·  survivor ·  garment · scalar ·  garments ·  carc ·  facial ·  countert  *(init:  Clin · Yeah ·  Hwy ·  Yeah ·  Vlad)*
- `key R`: \xa0 · \u200b\n\n · \xa0\n ·  &# · &# · \ufeff · \u200b · ...\n\n  *(init: © · `t · 't · oen · &#)*
- `key R_z`: \u200b\n\n · \xa0\n · \ufeff · \xa0 · &# ·  […]\n\n · â · \ufeff\n  *(init: © · &# · 't · `t · ´t)*
- `query S`:  freaking ·  abound ·  arguably ·  hopefully ·  supposedly ·  largely ·  downright ·  understandably  *(init:  kinda ·  alot ·  awhile ·  hopefully ·  freaking)*
- `query S_z`:  wohl ·  supposedly ·  werd ·  filesize ·  ironically ·  blindly ·  misogyn ·  irres  *(init:  alot ·  WE ·  abi ·  seper ·  testimon)*
- `query R`: â · Ã · Â · &# · ...\n\n ·  ...\n\n ·  â · ...\n  *(init: 's · \x92 · \'" · 'am · 't)*
- `query R_z`: Ã · â · Â · ...\n\n · &# ·  ...\n\n ·  â · ...\n  *(init: 's · \x92 · \'" · 'am · 't)*

**Top keys:**

-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
- , 2013, with Disney Infinity and the⟪ train⟫ doesn't
- Y⏎Site Menu ▼⏎⏎Crimes Against⟪ Tour⟫ists⏎⏎
-  this feature may be one of the best uses of⟪ game⟫ mechanics online
-  such a compelling show. Yes, it is the⟪ train⟫ wreck that
-  0 1 4 Each location features a⟪ schedule⟫ and score
- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al
-  Paper FIN 571 Guillermo Furniture Store Concepts Paper⟪ Son⟫ora,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  headline. I personally reject about 75⟦%⟧  →   likely to endorse others. There⟪â⟫€™  (0.94, h3)
-  those categories in the National League. It⟦ doesn⟧  →  What's wrong with the Dodgers⟪?⏎⏎⟫After  (0.62, h3)
-  that's given to individual children at the⟦ end⟧  →   achievements. Additionally, the res⟪-⟫ t  (0.86, h3)
-  Of The Week (August 3,⟦ ⟧  →   (August 3, ⟪201⟫3  (0.69, h3)
-  couple of attacks which made headlines in ⟦201⟧  →   De-brief of Year ⟪201⟫8  (0.38, h3)
-  Soya Isoflavones are derived⟦ from⟧  →  Soya Isoflavones⟪⏎⏎⟫Dos  (0.49, h3)

#### L14 kv1 c23 (head h3) — work 0.048, rate 0.548 | cos(k, init)=0.51, cos(q, init)=0.73, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  🙂\n\n ·  µ ·  ## ·  [\\ · ５ · ８ ·  Gol ·  $\\  *(init: ５ · """\r\n\r\n · """\n\n · ')\r\n\r\n · $\\)*
- `key S_z`: ８ ·  ## · ５ ·  [\\ · ７ ·  µ ·  PMID · _FMT  *(init: =` · ８ ·  '-- · $\\ ·  şi)*
- `key R`: _- · ’ · –– · ' · '- ·  synonyms · 待 · &#  *(init: ️ · amp · +_ · '- · enas)*
- `key R_z`: –– · _- · '- ·  Paid · cape ·  synonyms · 待 · —  *(init: +_ · '- · _" · ') · ']()*
- `query S`:  freaking ·  abound ·  frankly ·  kinda ·  vehement ·  squarely ·  petty ·  hefty  *(init:  abound ·  freaking ·  kinda ·  angst ·  vehement)*
- `query S_z`:  melee ·  spiel ·  gleich ·  tão ·  vehement ·  frivol ·  thereof ·  guts  *(init:  mmap ·  colormap ·  viz ·  selv · _iface)*
- `query R`:  \xad ·  ― · в ·  --> · \xad ·  â · \x08 · \\/  *(init:  -- ·  — · — · -- · –)*
- `query R_z`:  \xad ·  --> · в ·  ― ·  â · \xad ·  Ã · \\/  *(init:  -- ·  — · — · -- · –)*

**Top keys:**

- ., localized vs. multistate clusters). Even⟪ <⟫100%
-  hunters are far more likely to endorse others. There⟪â⟫€™s
- . More importantly, understand that managing a data portfolio⟪–⟫muchlike
-  my view is a woman crying tears of blood.⏎⏎⟪「⟫ Why aren
-  in their body? ⏎⏎Without a police presence⟪–⟫without an
- atari⏎⏎Would love a comment every so often⟪ <<⟫⏎⏎Sh
-  net income would soar and increase more than 400⟪ %⟫ from $
-  by an exegesis of the etymology of⟪ ś⟫amatha

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  I personally reject about 75% of⟦ people⟧  →   likely to endorse others. There⟪â⟫€™  (0.99, h3)
-  little disappointing.⏎⏎  • Melissa ♥ Dog⟦ Lover⟧  →   little disappointing.⏎⏎  • Melissa⟪ ♥⟫ Dog  (0.96, h3)
-  only)⏎  5. Shin•⟦Se⟧  →  )⏎  5. Shin⟪•⟫Se  (0.95, h3)
-  and Attainment⏎Buddhah⟦ood⟧  →  ⏎Nirvāna⟪ ·⟫ Three  (0.71, h3)
-  higher proportion of deaths; notable examples included⟦ Ecuador⟧  →  , during the period 199⟪120⟫18  (0.79, h3)
-  different city who you have to get approvals⟦ from⟧  →   The different counties and incorporated areas⟪ …⟫ everyone  (0.72, h3)

#### L14 kv1 c81 (head h2) — work 0.034, rate 0.464 | cos(k, init)=0.40, cos(q, init)=0.69, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`: ......\n\n ·  ## · ???\n\n · .....\n\n ·  ..\n\n · !!!\n\n · ??\n\n · !!\n\n  *(init: µ · """\n\n\n · 119 · ############################################################ · "]=)*
- `key S_z`:  ## · ## · ......\n\n · *** · ???\n\n · ..\n\n · .....\n\n · ///\n\n  *(init: -= · µ · HttpResponse · Posted · }\\)*
- `key R`: ️ ·  same ·  &# · &, · /% · ¦ · &amp · quo  *(init: nels ·  ...\n ·  ?\n · (...)\n ·  ·)*
- `key R_z`: ️ · &, · /^ · /% ·  /* ·  prime · ,to ·  concise  *(init:  ?\n · (...)\n · \tsp · âm · lld)*
- `query S`: """\r\n\r\n · """\r\n · """\n · /\n\n\n\n · """\n\n\n · ...\n\n\n\n\n\n · """\n\n · })\r\n\r\n  *(init: """\r\n\r\n · })\n\n\n · "\r\n\r\n\r\n · """\n · """\n\n\n)*
- `query S_z`: @ · *\r\n · ]= · 删除 · }< · Error · {\n · /\n\n\n\n  *(init: http · amac · *\\ · svn · _bin)*
- `query R`: < · 10 · “ · 2 · 5 · 1 · _D · _S  *(init: _S · _P · _N · _O · _D)*
- `query R_z`: “ · 10 · Sup · Al · < · Le · _D · St  *(init: _S ·  anyhow · _space · _P · _N)*

**Top keys:**

- Page 29 of 75⏎⏎2 8⟪ •⟫ R E
- atari⏎⏎Would love a comment every so often⟪ <<⟫⏎⏎Sh
- cuase of global FSNamesystem lock⏎⏎⏎⏎   ⟪ •⟫ Type:
-  deep friendship and mutual respect.⏎⏎⏎  • United States⟪⏎⏎⏎⟫    Eleven
-  balance me out?⏎no reactions⏎⏎comments (7⟪)⏎⏎⟫  •
- ichia coli Cluster Evaluation. Emerg Infect Dis⟪.⟫ 200
-  vintage-era hockey. What-the-#@!%⟪#⟫ is prime
-  Test is 1hr duration.⏎Start Test⏎⏎⟪  ⟫ Time Left

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . I've reposted it below.⏎⏎⟦ ⟧  →   reactions⏎⏎comments (7)⏎⏎⟪ ⟫ •  (0.84, h3)
-  mutual respect.⏎⏎⏎  • United States⏎⏎⏎⟦   ⟧  →   respect.⏎⏎⏎  • United States⟪⏎⏎⏎⟫     (0.40, h3)
- 9-04-20 20:⟦21⟧  →   2019-04-⟪16⟫   (0.26, h3)
-  word ‘BLOATING’ be arranged⟦?⏎⏎⏎⏎⟧  →   water to be further added is⟪:⏎⏎⏎⏎⏎⏎⟫The  (0.20, h3)
- itsu Ebisu Chuugaku — solar⟦blade⟧  →  itsu Ebisu Chuugaku⟪ —⟫ solar  (0.42, h3)
-  · List of Topics⏎⏎Dharma wheel⟦ ⟧  →  ,201pages on⏎this⟪ wiki⟫⏎  (0.15, h3)

#### L14 kv1 c8 (head h2) — work 0.028, rate 0.489 | cos(k, init)=0.30, cos(q, init)=0.62, cos(k, q)=+0.19

**Lens reads (trained; init in parentheses):**

- `key S`:  cushion ·  intermitt ·  linger ·  ailments ·  ward ·  venture ·  ambient ·  migrants  *(init: ол · Ar ·  St · St · ()):)*
- `key S_z`:  grains ·  cushion ·  earnings ·  rollers ·  collo ·  intermitt ·  grain ·  erosion  *(init: -* · _clusters · ()): · *@ · flamm)*
- `key R`: ’s ·  and · 's · ble · -wise · cre · bed · -div  *(init: — · —from · -* · THING ·  fier)*
- `key R_z`: -wise ·  and ·  might · -c · -div · -rel ·  wise · ble  *(init: — · —from · —" · —with ·  contracts)*
- `query S`:  largely ·  looming ·  understandably ·  vastly ·  arguably ·  decidedly ·  hugely ·  ostensibly  *(init:  downright ·  decidedly ·  profoundly ·  indiscrim ·  tremendously)*
- `query S_z`:  sincer ·  barely ·  secara ·  scarcely ·  certainly ·  noticeably ·  initials ·  virtually  *(init:  abst ·  Tits ·  trous ·  trousers ·  consts)*
- `query R`: \n\n\n\n\n\n · iances ·  ¦\\ · \n\n\n\n ·  (\\ ·  [\\ ·  \\( · essa  *(init:  \\( ·  (\\ · \n · \n\n\n\n\n\n ·  those)*
- `query R_z`: iances · \n\n\n\n\n\n ·  ¦\\ ·  (\\ ·  \\( ·  [\\ · essa · \n\n\n\n  *(init: \n ·  \\( ·  (\\ ·  her ·  those)*

**Top keys:**

-  it to the police.⏎⏎Your bank account has been⟪ tam⟫pered with
-  raised its financial outlook for the year, even while⟪ caution⟫ing about
- uxley discusses how intentional and continual distraction and the⟪ minim⟫ization of
-  behave as invasive species and spread disease.” While the⟪ fear⟫ of eating
-  similarity may be compatible with point-source spread when genetic⟪ drift⟫ exists within
-  reminder of the mess were in, and yet another⟪ wake⟫ up call
-  Uranus will take something different to you. Prec⟪is⟫ely what
- , by convincing a bar or restaurant owner that the⟪ risk⟫ of illness

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ars tend to be gregarious for⟦ the⟧  →   lay more eggs in a favorable⟪ climate⟫.⏎⏎⏎  (0.10, h2)
-  of the threat from cyber-criminals⟦ is⟧  →   the threat from cyber-crim⟪inals⟫ is  (0.20, h2)
-  getting food poisoning, or salmonella,⟦ is⟧  →   restaurant owner that the risk of⟪ illness⟫ is  (0.12, h2)
-  not equipped for this.⏎⏎It’s terrifying⟦ to⟧  →   have a rational bone in their⟪ body⟫?  (0.04, h2)
-  in this context is that normally our mind⟦ is⟧  →   this context is that normally our⟪ mind⟫ is  (0.33, h2)
-  fish from a contaminated body of water is⟦ a⟧  →   and spread disease.” While the⟪ fear⟫ of  (0.10, h2)

### L14 kv2

#### L14 kv2 c94 (head h5) — work 0.039, rate 0.486 | cos(k, init)=0.33, cos(q, init)=0.68, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  deep ·  mild ·  minimum ·  minimal ·  extreme ·  extremely ·  maximum ·  partial  *(init:  accurately ·  swiftly ·  firmly ·  relentlessly ·  severely)*
- `key S_z`: Partial ·  partial · .Simple ·  minimum · final · _HIGH ·  Lowest · _least  *(init: IMPLIED ·  accurately ·  Surely ·  similarly ·  SIMPLE)*
- `key R`: most · mente ·  enough · ness · (er · LY · ly · -hearted  *(init: mente · ly · ily · ely ·  enough)*
- `key R_z`: most · mente · (er · -hearted · Enough ·  enough · ness · ened  *(init: mente · ely · ily · WAYS · руг)*
- `query S`:  kinda ·  whatsoever ·  freaking ·  somehow ·  HUGE ·  abound ·  anymore ·  aforementioned  *(init:  manpower ·  incompetence ·  onslaught ·  endeavors ·  empowerment)*
- `query S_z`:  masih ·  alguna · .iteritems ·  sudah ·  nosotros ·  filesize ·  presume ·  ese  *(init: .iteritems ·  INTERRUPTION ·  textbox ·  nosotros ·  NotImplementedError)*
- `query R`:  totally ·  nearly ·  overall ·  probably ·  greatly ·  obviously · fully ·  practically  *(init:  literally ·  basically ·  practically ·  almost ·  greatly)*
- `query R_z`:  totally ·  nearly ·  probably ·  greatly ·  obviously ·  overall ·  practically ·  definitely  *(init:  literally ·  practically ·  basically ·  virtually ·  almost)*

**Top keys:**

-  it is unlikely you would die from it. The⟪ general⟫ consensus should
- -established relationship exists between increases in crime and tourism;⟪ major⟫ economic crimes
-  one person at a time, through 1)⟪ immediate⟫ medical,
-  Boston and not in metro New York. For the⟪ vast⟫ majority of
-  not an authentic expression of the beliefs and values the⟪ greater⟫ disruptive the
-  what He's doing in the here and now."⟪ Essentially⟫, He
-  Haze.⏎⏎How's Haze doing?⏎"⟪Easy⟫ choice really
-  try to touch everything they possibly can, but the⟪ further⟫ they spread

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  or concentrating. It can have can have⟦ long⟧  →  . It can have can have⟪ long⟫ term  (0.95, h4)
- ish) blog post. Also it would⟦ be⟧  →  ?⏎⏎⏎Of course it would be⟪ easy⟫ to  (0.90, h5)
-  machine you want to remote into.⏎⏎An⟦ even⟧  →   were on the network.⏎⏎A⟪ less⟫ secure  (0.81, h5)
-  feelings of responsibility for her sibling and a⟦ long⟧  →   responsibility for her sibling and a⟪ long⟫-distance  (0.95, h4)
- ences of, crime. Indeed, a⟦ long⟧  →  , crime. Indeed, a⟪ long⟫-established  (0.90, h4)
-  unlikely you would die from it. The⟦ general⟧  →   would die from it. The⟪ general⟫ consensus  (0.74, h4)

#### L14 kv2 c77 (head h5) — work 0.037, rate 0.526 | cos(k, init)=0.35, cos(q, init)=0.64, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  hardcoded ·  defective ·  predominant ·  bigot ·  Mild ·  moderate ·  mild ·  maximal  *(init: High · high ·  High ·  high · Low)*
- `key S_z`:  Default · _simple ·  default ·  setCurrent ·  lowercase ·  secondary ·  Moderate · .setDefault  *(init: high · High · .High · .high ·  High)*
- `key R`:  &# ·  `` ·  â · ...\n\n\n ·  ’ · etting · 别 ·  erectile  *(init: ening · (er · ened · -hearted · /high)*
- `key R_z`:  &# ·  â ·  erectile ·  ’ · 别 ·  `` · etting ·  eps  *(init: (er · ening · /small · ened · -hearted)*
- `query S`:  freaking ·  downright ·  rampant ·  mainly ·  squarely ·  mainstream ·  abound ·  outright  *(init:  freaking ·  downright ·  basically ·  abound ·  looming)*
- `query S_z`:  permanently ·  illegally ·  primaries ·  petty ·  horny ·  outright ·  blindly ·  deadly  *(init: 稍 ·  whatever ·  above ·  Typical ·  masih)*
- `query R`:  Ultra · ++++++++ ·  […]\n\n ·  suck ·  ultra · ,...\n ·  Farrell ·  elder  *(init:  Small ·  Large ·  small ·  Big ·  Petty)*
- `query R_z`:  Ultra · ++++++++ ·  suck ·  elder ·  […]\n\n ·  ultra · \\xa ·  Farrell  *(init:  Small ·  Large ·  small ·  Big ·  Petty)*

**Top keys:**

-  the article. I definitely do think solar energy and⟪ tiny⟫ houses go
-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  cause serious complexes in males.⏎⏎deca cycle results⟪ bold⟫enone
-  school students.⏎⏎Students who complete the new Canadian Army⟪ Primary⟫ Reserve Co
- Find a Lawyer⏎⏎More Options⏎⏎Donald Sterling,⟪ Free⟫ Speech,
- ia coli Cluster Evaluation⏎⏎Cite This Article⏎⏎⏎⟪Highlight⟫ and copy

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  research to figure out how the different pieces⟦ of⟧  →  ⏎⏎Part of the appeal of⟪ tiny⟫ houses  (0.38, h5)
-  an exegesis of the etymology⟦ of⟧  →   Tibetan term for samatha is⟪ shine⟫y  (0.60, h5)
- ? Would soy balance me out?⏎no⟦ reactions⟧  →   soy balance me out?⏎no⟪ reactions⟫⏎⏎  (0.99, h5)
- share¦improve this question⏎⏎9⟦ Answers⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.64, h5)
-  if you’re giving the company to a⟦ family⟧  →   mind than potential buyers, family⟪ successors⟫,  (0.97, h5)
-  chrisaycock Jan 15 '⟦13⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.61, h5)

#### L14 kv2 c11 (head h4) — work 0.027, rate 0.489 | cos(k, init)=0.47, cos(q, init)=0.63, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`: Ros ·  ros ·  Ros · Spr ·  Rosa · Aut ·  duck · Ross  *(init: Fin · riel · INF · 166 · 111)*
- `key S_z`: Ros ·  Ros ·  ros · Spr · unpack ·  Rosa · _ros · Kir  *(init: Kin · _floor · riel · ella · 966)*
- `key R`:  &# · \\u ·  ``( · &# · â · \\- ·  herself ·  \\$  *(init: ously · 13 · ipple · 6 · ankind)*
- `key R_z`:  herself · \\u ·  himself · â ·  &# ·  ``( · \\- · ё  *(init: 13 · 6 · ipple · 7 · 17)*
- `query S`:  freaking ·  downright ·  blatantly ·  abound ·  looming ·  vastly ·  supposedly ·  understandably  *(init:  petty ·  freaking ·  shimmer ·  precious ·  skyrocket)*
- `query S_z`:  perv ·  juxtap ·  whistlebl ·  selfish ·  impecc ·  conco ·  intertw ·  eer  *(init:  fluct ·  surpass ·  extrav ·  substant ·  immac)*
- `query R`: ustomer · )\\\n · iore · ias · ucks · -life · isk · ocker  *(init: ocker · -between ·  Firstly ·  &= · /from)*
- `query R_z`: ias · ustomer · isk · ucks · )\\\n · ior · iore · -life  *(init: ocker · -between ·  operational · ucks ·  geological)*

**Top keys:**

-  and it helps that they've known each other for⟪ ⟫11 years
-  Individual Perception," in The Business Professor, updated September⟪ ⟫29,
-  your data. ⏎⏎We started this process in⟪ ⟫
- By William Peacock, Esq. on April⟪ ⟫29,
-  militarization / FRFI 211 Oct / Nov⟪ ⟫2009
-  Wakatte Kurenai January 19,⟪ ⟫2013
-  Paper FIN 571 Guillermo Furniture Store Concepts Paper⟪ Son⟫ora,
-  to ten weeks beginning in March.⏎⏎Females lay⟪ ⟫100–

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Jun 4 '09 at 19⟦:⟧  →  4 '09 at 19⟪:⟫10  (0.56, h4)
-  Jan 15 '13 at 12⟦:⟧  →  15 '13 at 12⟪:⟫42  (0.40, h4)
-  the 1037 APPLYING JAVA Page⟦ ⟧  →  1037 APPLYING JAVA Page⟪ ⟫106  (0.57, h4)
-  Haag has been in the business for⟦ ⟧  →   has been in the business for⟪ ⟫30  (0.94, h4)
-  Peacock, Esq. on April⟦ ⟧  →  , Esq. on April⟪ ⟫29  (0.90, h4)
- 2019-04-20 20⟦:⟧  →  -04-16 23⟪:⟫17  (0.30, h4)

#### L14 kv2 c121 (head h5) — work 0.026, rate 0.502 | cos(k, init)=-0.12, cos(q, init)=-0.07, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  Ship ·  ship ·  tag ·  Tag ·  bag ·  tagging ·  tags ·  bags  *(init: ***** · 500 · 990 · 890 · "]=)*
- `key S_z`: Ship · tag ·  Ship · ehicle · .band · 网 · Tags ·  Tag  *(init: _gender · ***** · WITHOUT · imenti · nego)*
- `key R`: uality ·  Former · omething · ched · quired · orra · osate · ain  *(init: FileType · atin · .go ·  (__ · freeze)*
- `key R_z`: uality ·  duly · ain · ched · omething · ut ·  Former · AIN  *(init:  (__ · FileType · 101 · .go · facts)*
- `query S`: """\r\n\r\n · г · """\n\n · """\n\n\n · ."""\n · ャ · ,F · """\n  *(init:  Our ·  our ·  presently ·  abound · Our)*
- `query S_z`: г · olumn · 493 · vin · iw · orda · ol · OUNT  *(init: Theory ·  Theory ·  Matter · cono · upert)*
- `query R`: ORB · Ã · tabs · izu · ."\' · .throw · odie · asp  *(init: Lower ·  Lower ·  lower · lower · upper)*
- `query R_z`:  ARISING · ."\' · INV · [in ·  st ·  endorsed · Stamped · men  *(init: Lower ·  Lower ·  lower ·  upper · lower)*

**Top keys:**

-  for your nominees.⏎So here goes!⏎⏎The Book⟪ Travel⟫ers Questions
- ’s interest in mind, practice “other-oriented”⟪ speech⟫ and thereby
-  Guillermo has been producing high quality products, mainly⟪ chairs⟫ and tables
-  amount of data(All subfolders) from one⟪ imap⟫ server to
- 34 days previous was 33 and I don't⟪ ov⟫ulate till
-  August, it concluded a secret deal with Colombian President⟪ Uri⟫be,
-  that laces up those skates with that Leaf⟪ Logo⟫ encr
-  sun sets behind a smokestack in Kansas City.⏎⟪Photo⟫: Charlie

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Lawyer⏎⏎More Options⏎⏎Donald Sterling,⟦ Free⟧  →  More Options⏎⏎Donald Sterling,⟪ Free⟫ Speech  (0.99, h4)
- Brain Injury Lawyers⏎⏎Car accidents are a⟦ leading⟧  →   Lawyers⏎⏎Car accidents are a⟪ leading⟫ cause  (0.95, h4)
-  luna) is a lime-green,⟦ Near⟧  →  ) is a lime-green,⟪ Near⟫ctic  (0.91, h4)
-  are on⏎⏎What's Happening⏎⏎⟦The⟧  →  The⟪ Biggest⟫ Stories  (0.96, h5)
- Transpersonal Psychology: Integral · Esoteric⟦ ·⟧  →  0⏎⏎⏎Transpersonal Psychology:⟪ Integral⟫ ·  (0.36, h4)
-  month, the units also recognize a local⟦ high⟧  →   and score board that showcase local⟪ high⟫ school  (0.47, h4)

### L14 kv3

#### L14 kv3 c69 (head h6) — work 0.060, rate 0.491 | cos(k, init)=0.40, cos(q, init)=0.70, cos(k, q)=+0.19

**Lens reads (trained; init in parentheses):**

- `key S`: ?>\n\n · """\n\n\n · ()))\n\n · ".\n\n\n\n · """\r\n\r\n · '))\n\n\n · """\n\n · ))\n\n\n  *(init: 111 · """\n\n\n · En · ".\n\n\n\n · 112)*
- `key S_z`: ()))\n\n · """\n\n\n · />.\n\n · ?>\n\n · '))\n\n\n · .$$ · """\n\n · ."""\n\n  *(init: antis · (mon · conda · 106 · .”\n\n\n\n)*
- `key R`: â · \x08 ·  \\$ · û ·  &# · \\_ · Â · ô  *(init: igure ·  Territory · .unbind · acci · /cop)*
- `key R_z`: â · û · \x08 · ################################################################################\n · ô · AFE · î · EMPL  *(init:  Territory · igure · /cop · .unbind · 6)*
- `query S`:  freaking ·  abound ·  supposedly ·  looming ·  downright ·  hopefully ·  understandably ·  desperately  *(init:  freaking ·  petty ·  vastly ·  looming ·  abound)*
- `query S_z`:  impass ·  innoc ·  makeshift ·  stagnant ·  poder ·  paving ·  whatever ·  lust  *(init:  stutter ·  stagnant ·  petty ·  impass ·  impecc)*
- `query R`:  fire ·  practically ·  either ·  hunger · asury ·  pol · =cv · qus  *(init:  Marsh ·  IPC · ilit · imiento ·  bil)*
- `query R_z`:  practically ·  fire ·  either · asury ·  hunger · =cv ·  pol ·  tomb  *(init:  Marsh · StreamReader · ilit ·  IPC ·  bil)*

**Top keys:**

-  and it helps that they've known each other for⟪ ⟫11 years
- and is a mess, Ron Wilson is a horrible⟪ coach⟫. The
-  in The Business Professor, updated September 29,⟪ ⟫2019
- ery Cross Reviews⏎⏎  • Tatiana⏎   ⟪ ⟫2019
-  your data. ⏎⏎We started this process in⟪ ⟫
- . Finally, it provides a number of measures your⟪ agency⟫ can take
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  has changed dramati- cally over the past⟪ ⟫50 years

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  read the leaflet which comes with the⟦ medicine⟧  →   leaflet which comes with the⟪ medicine⟫ packet  (0.78, h6)
- . She creates the central conflict in the⟦ film⟧  →   creates the central conflict in the⟪ film⟫ when  (0.58, h6)
-  are incredibly relevant to how they choose a⟦ restaurant⟧  →   relevant to how they choose a⟪ restaurant⟫ for  (0.79, h6)
- ons. All lilies are perenn⟦ials⟧  →   All lilies are perenn⟪ials⟫,  (0.68, h6)
-  propaganda:⏎⏎There are two kinds of propaganda⟦ —⟧  →  :⏎⏎There are two kinds of⟪ propaganda⟫ —  (0.34, h6)
-  "I'm a 60% disabled⟦ vet⟧  →  'm a 60% disabled⟪ vet⟫ myself  (0.83, h6)

#### L14 kv3 c66 (head h7) — work 0.059, rate 0.477 | cos(k, init)=0.23, cos(q, init)=0.49, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`:  Plasma ·  plasma ·  ros ·  Turbo ·  cyber ·  prm · _cam ·  coeffs  *(init:  Fe ·  iron ·  Ja · Fe ·  Ke)*
- `key S_z`: _cam ·  EL ·  Plasma ·  coeffs ·  plasma · _cfg ·  kre ·  ros  *(init:  Fe ·  Ja ·  Queen ·  Ke ·  iron)*
- `key R`:  &# · ?\n\n\n\n · &# ·  `` · \x08 ·  ................................ · \\- ·  ($(  *(init: -Fi · imap · velle · air · aldi)*
- `key R_z`: ?\n\n\n\n ·  ................................ ·  ($( ·  &# · &# ·  ([[ ·  ................ · \\-  *(init: -Fi · imap · velle · air · taire)*
- `query S`:  freaking ·  badass ·  rampant ·  abound ·  blatantly ·  downright ·  vastly ·  looming  *(init:  badass ·  freaking ·  looming ·  speculative ·  propaganda)*
- `query S_z`:  whistlebl ·  taboo ·  wohl ·  petty ·  psyche ·  shack ·  kosher · iasco  *(init: stackoverflow ·  Tantra ·  bottleneck ·  Bangalore ·  Podesta)*
- `query R`: \u200b ·  crypt · 【 · .loads ·  […]\n\n ·  Dé · ét ·  colum  *(init: mage · .arc ·  Techn · ———— ·  Chef)*
- `query R_z`:  crypt ·  […]\n\n · \u200b · 【 · .loads ·  [… · ét · .…\n\n  *(init: mage · .arc ·  Chef ·  Techn · nell)*

**Top keys:**

-  social consequences. CHAPTER 20 EMOTION 529⟪ Binary⟫ options 
- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
-  the Uranus transit.⏎⏎Some common manifestations of ⟪ด⟫ูด
-  year’s Master of Man, hence the similar title⟪.sm⟫oke⏎⏎
-  Luna Moth, Megan McCarty141.jpg⏎⟪Act⟫ias l
- . Wampler, PhD⏎In Creole⟪ kap⟫ab 
- ADOOP-1269⏎⏎DFS Scalability:⟪ nam⟫enode
- . They ⏎      hope that one day, the⟪ QB⟫.EXE

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  inhibit your authentic self is going to be⟦ disrupted⟧  →  .⏎⏎Some common manifestations of ⟪ด⟫ู  (0.17, h7)
-  are entirely different animals. –  Shel⟦agh⟧  →   –  chrisaycock⟪ Jan⟫   (0.96, h7)
- aton, R. These areas that receive⟦ projections⟧  →   20 EMOTION 529⟪ Binary⟫ options  (0.26, h7)
- atory tariffs on $3 billion of US⟦ imports⟧  →   Us china trade war start.⏎⏎⟪Us⟫ china  (0.43, h7)
-  come. And sweet baby Jesus, if⟦ Roger⟧  →   The Fiery Cross by Diana⟪ Gab⟫ald  (0.26, h7)
- 000 to cover the development of the mobile⟦ application⟧  →  Indiegogo project for "⟪Mart⟫ell  (0.26, h7)

#### L14 kv3 c14 (head h7) — work 0.051, rate 0.407 | cos(k, init)=0.33, cos(q, init)=0.64, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  psychedelic ·  jihadist ·  gastric ·  Venezuel ·  Kaepernick ·  jihadists ·  turbine ·  Viktor  *(init: 940 ·  pursuit ·  Molly ·  Luna · )\n\n\n\n\n\n\n\n)*
- `key S_z`:  gastric ·  ACPI ·  Guantanamo ·  Benghazi ·  Kaepernick ·  Venezuel ·  pylab · Lexer  *(init:  Osw ·  Rutgers ·  Ebook ·  diplomacy ·  qemu)*
- `key R`: -themed · -era · arium · /oct · adge · ette · ian · aco  *(init: -sama · incerely · setCurrent ·  anytime ·  Otherwise)*
- `key R_z`: mentions · -Free · ughty · _ADD · urrent · /py ·  PROCUREMENT · -themed  *(init: incerely · -sama · setCurrent ·  Otherwise ·  anytime)*
- `query S`:  freaking ·  aka ·  petty ·  badass ·  weird ·  kinda ·  gigantic ·  totally  *(init:  freaking ·  abound ·  arguably ·  somehow ·  looming)*
- `query S_z`:  autistic ·  VIA ·  vanilla ·  paternal ·  inflater ·  UEFA ·  esa ·  ascii  *(init:  speculative · contained ·  rapport ·  QPixmap ·  onwards)*
- `query R`: (-- · ouce · "crypto · ita · "-- · utsche · astr ·  #{  *(init:  the · і · ouce · ITA · 【)*
- `query R_z`: (-- · "crypto · theless · utsche · ouce · "-- · astr ·  Felix  *(init:  the · і · ouce · 【 ·  General)*

**Top keys:**

-  • Drill⏎⏎Total Cost: $140⏎⏎C⟪ubby⟫ inspiration⏎⏎
-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This
-  for her sibling and a long-distance relationship with boyfriend⟪ Raphael⟫ (S
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
- . They ⏎      hope that one day, the⟪ QB⟫.EXE
-  to confirm this point I have to buy and read⟪ Rita⟫ Baner
- ?⏎I can't pick just one. Anything by⟪ Kas⟫ie West
- Here's part of that discussion:⏎⏎Q: In⟪ CSP⟫ magazine earlier

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  offering at temples adorned with erotic sculptures.⏎⟦R⟧  →   I have to buy and read⟪ Rita⟫ Ban  (0.67, h7)
-  worst offseason decisions, especially when a guy⟦ like⟧  →   36-year old Jamey⟪ Carroll⟫ has  (0.26, h7)
- . The same weekend, he was contacted⟦ by⟧  →   SXSW with two performances,⟪ Pepsi⟫ producers  (0.31, h7)
-  in the way.⏎⏎Wearing socks.⏎⟦Ah⟧  →   in the way.⏎⏎Wearing⟪ socks⟫.⏎  (0.38, h7)
-  answer: No, Avril has out⟦grown⟧  →   analogy, does this mean Sidney⟪ Crosby⟫ is  (0.31, h7)
- )⏎  7. Otona⟦ wa⟧  →  2. Otona wa⟪ Wak⟫atte  (0.47, h7)

#### L14 kv3 c62 (head h7) — work 0.021, rate 0.528 | cos(k, init)=-0.04, cos(q, init)=0.53, cos(k, q)=-0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  changes ·  present ·  existing ·  experience ·  increase ·  change ·  success ·  areas  *(init:  HVAC ·  RT · .Val · RT ·  Raleigh)*
- `key S_z`:  changes · \tleft · Expected · selected · \tvalues · Close · expected ·  present  *(init:  HVAC ·  Raleigh ·  Precision · Salary · Ware)*
- `key R`: ake · lay · fully · nels · utterstock · oter · nings · [[  *(init: ング · ót · lected · phones ·  Nil)*
- `key R_z`: lay · nels · ake · oter · utterstock · fully · /generated · ives  *(init:  Nil · ング · phones ·  ж · ót)*
- `query S`: """\r\n\r\n · ."""\n · """\n · .B · """\n\n\n · г · ()))\n\n · """\n\n  *(init: 120 · UME · ."""\n · """\r\n\r\n · он)*
- `query S_z`: ories · OUNT · USE · г · ד · ENE · IMENT · 481  *(init: .Keys · UME · umes · OLUM · rium)*
- `query R`: aseline · Ã · ane · rev · el · -headed · ANE · in  *(init: ob ·  ta ·  Bedrooms · amine ·  Stateless)*
- `query R_z`: aseline · .linalg · Resistance · ane · do · 842 · .Ref ·  feat  *(init: vere ·  Pv · amine · SK · plr)*

**Top keys:**

-  Aku no Soshiki Volume 1⏎⏎⟪Part⟫-Timing
-  problem abroad.⏎⏎Related Problems⏎⏎There are several problems⟪ related⟫ to crimes
-  the total elapsed time taken by FSNamesystem.get⟪Additional⟫Block()
-  for all intents and purposes a military recruitment campaign as⟪ part⟫ of Saskatchewan
- Salivary Stones⏎⏎Salivary stones are⟪ present⟫ in about
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  E V E L O P M E N T⟪ +⟫ D E
-  Think You Want A Solar-Powered Tiny House⏎⏎⟪Part⟫ of the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- )⏎Jump to: navigation, search⏎⟦L⟧  →    (Redirected from⟪ Luna⟫ moth  (0.56, h7)
-  works?⏎⏎⏎the price movement direction⏎⏎⏎up⟦ to⟧  →  Gain up to ⟪92⟫%⏎  (0.85, h7)
- ed Policing⏎⏎Powerd by University⟦ at⟧  →  -21, 2015⟪ Portland⟫,  (0.44, h7)
- ⏎  2. Otona⟦ wa⟧  →   Rock Lee/Otona wa⟪ Wak⟫atte  (0.81, h7)
- , the cost of 17 kgs⟦.⟧  →   15 kgs. of⟪ sugar⟫ is  (0.72, h7)
-  than others when stressed or anxious. So⟦,⟧  →   lifestyle factors such as stress,⟪ posture⟫,  (0.21, h7)

### L14 kv4

#### L14 kv4 c38 (head h9) — work 0.039, rate 0.551 | cos(k, init)=0.13, cos(q, init)=0.48, cos(k, q)=+0.32

**Lens reads (trained; init in parentheses):**

- `key S`:  heavy ·  hefty ·  herd ·  heel ·  hype ·  sheer ·  heav ·  kinds  *(init: ]\r\n\r\n · ]\r\n · Connection · }\n\n\n · }\r\n\r\n)*
- `key S_z`:  heav ·  heuristic ·  shear ·  herd ·  heavy · (light · heavy ·  allergy  *(init: (connection · connections ·  connections · (arguments ·  Connections)*
- `key R`:  &# ·  ($( ·  â ·  \\$ · \x08 ·  `` · &# · \\-  *(init: sst · ial · yas ·  [[] · IONS)*
- `key R_z`:  ($( ·  &# ·  (\\ ·  â ·  \\$ · \x08 ·  ([ · \\-  *(init:  [[] · /history · sst · yas · eral)*
- `query S`:  freaking ·  abound ·  vastly ·  purely ·  supposedly ·  mainly ·  looming ·  wholly  *(init:  freaking ·  purely ·  basically ·  very ·  mainly)*
- `query S_z`:  raw ·  alleged ·  beige ·  sole ·  airy ·  petty ·  freaking ·  mere  *(init: their ·  our ·  very ·  shear ·  Our)*
- `query R`: ntity ·  ..."\n ·  hundred · ,...\n · GLOBALS · atel · (er · consts  *(init: isha ·  two · -one ·  paper · imentary)*
- `query R_z`:  ..."\n · ntity ·  hundred · ,...\n · GLOBALS ·  ex · atel · ...\n\n\n  *(init:  two · -one ·  paper · isha · imentary)*

**Top keys:**

-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
-  done.⏎⏎⏎If we equate teaching and learning in⟪ HE⟫ to a
-  ▼⏎⏎Crimes Against Tourists⏎⏎Guide⟪ No⟫.26
-  title.smoke⏎⏎Predator of Flame⏎⏎Laura⟪ a⟫woke to
-  keep your audience’s interest in mind, practice “⟪other⟫-oriented”
- This is the start of the US-China trade war⟪ Us⟫ china trade
- ous. First of all, his attitude towards women⟪ aren⟫'t well

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the weekly visit. You have to sat⟦-⟧  →   visit. You have to sat⟪-⟫ is  (0.97, h9)
-  it above the music, but his body⟦ he⟧  →   the music, but his body⟪ he⟫aved  (0.96, h9)
-  share predicts higher levels of product innova⟦-⟧  →   higher levels of product innova⟪-⟫ t  (0.96, h9)
-  helps that they've known each other for⟦ ⟧  →   they've known each other for⟪ ⟫11  (0.94, h9)
-  sell the remaining rice in order to gain⟦ ⟧  →   remaining rice in order to gain⟪ ⟫20  (0.94, h9)
-  but such intemperate opinion took the⟦ she⟧  →   intemperate opinion took the⟪ she⟫en  (0.88, h9)

#### L14 kv4 c11 (head h8) — work 0.020, rate 0.431 | cos(k, init)=0.51, cos(q, init)=0.67, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  psychedelic ·  GDPR ·  crunchy ·  detox ·  gardening ·  patriotic ·  demonic ·  autistic  *(init:  Bristol ·  Saddam ·  Spielberg ·  Chattanooga ·  bikini)*
- `key S_z`:  Constitutional ·  psychedelic ·  autistic ·  unconditional ·  digestive ·  GDPR ·  autoimmune ·  psychic  *(init:  Toshiba ·  Chattanooga ·  Spielberg ·  Cobra ·  Tunisia)*
- `key R`: -only · -ish · -level · ized · alex · illions · ische ·  ``(  *(init:  vars · MD · ble · ´s · ville)*
- `key R_z`: -only · -level · -ish · -minded · alex · ized · ische · istic  *(init:  vars · MD · ´s · beth · ble)*
- `query S`:  freaking ·  HUGE ·  kinda ·  hopefully ·  abound ·  basically ·  sadly ·  MANY  *(init:  freaking ·  hopefully ·  badass ·  somehow ·  HUGE)*
- `query S_z`:  likewise ·  pathetic ·  undefeated ·  aka ·  respective ·  MANY ·  nearing ·  HUGE  *(init:  comedian ·  redux ·  gaan ·  underrated ·  renegot)*
- `query R`:  another ·  the ·  fresh · omp ·  discrete ·  fine ·  scratch ·  regional  *(init:  the ·  these · imu ·  another · ————————)*
- `query R_z`:  perhaps ·  discrete ·  scratch ·  fresh · omp ·  another ·  the ·  some  *(init:  the · imu ·  Baby ·  each · ######)*

**Top keys:**

- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
-  comfy clothes and getting outdoors more.⏎⏎Here are my⟪ Mumbai⟫ Winter favourites
- Here's part of that discussion:⏎⏎Q: In⟪ CSP⟫ magazine earlier
-  song that IS tied to the series and is about⟪ Rock⟫ Lee (
- ... the command that ⏎      was taken out of⟪ Pandora⟫'s Box
- ⏎⏎Last quarter I pointed out the biggest difference between⟪ EA⟫ and Activ
-  fact that my worldly desire has taken its form on⟪ Earth⟫.⏎⏎I
-  the article. I definitely do think solar energy and⟪ tiny⟫ houses go

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- U HE ROCKS DA SOCKS!!!⏎⏎⟦But⟧  →  Let me quickly tell you why⟪ Indian⟫ Idol  (0.21, h8)
-  for a prolonged Saturn transit. Despite having⟦ the⟧  →   your astrological chart. The⟪ emotional⟫ response  (0.28, h8)
-  The bottom fell out of social games,⟦ and⟧  →  . The bottom fell out of⟪ social⟫ games  (0.17, h8)
-  Thunderbird and you can follow same process⟦ on⟧  →   here is the sample workflow for⟪ Mozilla⟫ Thunder  (0.23, h8)
-  I said, I initially assumed⟦ my⟧  →   article. I definitely do think⟪ solar⟫ energy  (0.13, h8)
-  for the same amount of time. I⟦ called⟧  →   in Oak Island, NC.⟪ John⟫ Ha  (0.58, h8)

#### L14 kv4 c108 (head h9) — work 0.018, rate 0.476 | cos(k, init)=0.21, cos(q, init)=0.61, cos(k, q)=+0.78

**Lens reads (trained; init in parentheses):**

- `key S`: .Today · !\n\n\n\n · Discover ·  worldwide ·  Worldwide ·  Information · 'hui ·  Overall  *(init: ---------------------------------------------------------------------- · _coll · Environmental · Identification · (gl)*
- `key S_z`: UBLISH · 'hui · inition · icana · .Today · CLAIM · ANDOM · ridged  *(init: .allowed · .authorization · .Modified · Advertisement · _recovery)*
- `key R`:  comprehensive · osphere ·  · ·  diversified ·  siè ·  miscellaneous ·  § ·  homepage  *(init: \n · FullScreen · fter · Extras · ifiable)*
- `key R_z`:  comprehensive ·  diversified ·  enduring · ABEL ·  homepage · yclopedia · .Abstract · xAC  *(init: \n · incr ·  blur · Extras · \n\n)*
- `query S`: Discover · iversity · 'hui · يل · Initializing · ../../ · ademic · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n  *(init:  „ ·  № ·  Hook ·  Mark ·  «)*
- `query S_z`: UBLISH · 'hui · ANDOM · GMT · iversity · REATE · itorio · ANDROID  *(init:  № ·  Mark · -online ·  WHEN · _original)*
- `query R`:  comprehensive ·  · ·  […] ·  Republic ·  versatile ·  [...] ·  bestselling ·  worldwide  *(init:  Latest · thro · PREC ·  indispensable ·  passer)*
- `query R_z`:  comprehensive ·  hallmark ·  throughout ·  worldwide ·  bestselling ·  versatile ·  durable ·  sovereign  *(init:  Latest ·  preview ·  indispensable · PREC ·  risen)*

**Top keys:**

-  · Esoteric · Meditation⏎⏎Part of a series⟪ on⟫⏎⏎⏎B
-  this article as:"Communication and Individual Perception," in⟪ The⟫ Business Professor
- Hadoop Common'⏎  1. Hadoop⟪ Common⟫⏎ 
-  2013) - News -⏎Switch Lights⏎⏎⟪The⟫ lights are
-  Download⏎Last checked : 21 Minutes ago!⏎⏎⟪The⟫ Fiery
- ⏎⏎⏎Page 29 of 75⏎⏎2 ⟪8⟫ • R
- cherichia coli Cluster Evaluation. Emerging Infectious⟪ Diseases⟫, 
- h.JPG⏎Scientific classification⏎Kingdom:⟪ Animal⟫ia⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  community.⏎⏎The American Heritage Dictionary of the⟦ English⟧  →  The American Heritage Dictionary of the⟪ English⟫ Language  (0.78, h8)
-  at what frequency.⏎⏎share¦improve⟦ this⟧  →   suggestions?⏎⏎share¦improve⟪ this⟫ question  (0.41, h8)
-  a VPN connection.⏎⏎share¦improve⟦ this⟧  →   advanced!!⏎⏎share¦improve⟪ this⟫ question  (0.23, h8)
-  leading science authority for managing the nation’s⟦ marine⟧  →   authority for managing the nation’s⟪ marine⟫ fisheries  (0.79, h9)
- 3) - News -⏎Switch Lights⏎⏎⟦The⟧  →   - News -⏎Switch Lights⏎⏎⟪The⟫ lights  (0.90, h8)
-  soy balance me out?⏎no reactions⏎⏎⟦comments⟧  →   me out?⏎no reactions⏎⏎⟪comments⟫ (  (0.92, h8)

#### L14 kv4 c77 (head h9) — work 0.015, rate 0.478 | cos(k, init)=0.33, cos(q, init)=0.63, cos(k, q)=+0.45

**Lens reads (trained; init in parentheses):**

- `key S`:  commonly ·  large ·  tedious ·  bastard ·  thick ·  badly ·  rare ·  weird  *(init:  practical ·  northern · Northern · Common ·  Practical)*
- `key S_z`: utch · EDIUM · ackson · PTION · reak · _adjust · 重 · utes  *(init:  Gross ·  northern · gross ·  practical ·  gross)*
- `key R`: ests · (tm · ist · MethodName · -type · stitute · ity · utschen  *(init: ities · ly · ity · ness · mente)*
- `key R_z`: -cl · stitute · utschen · -operative · -state · iid · ests · MethodName  *(init: ities · ity · ly · -looking · izable)*
- `query S`: -the · >A · ()))\n\n · (n · An · (T · (A · \ta  *(init:  political · —the · -the · …the ·  tremendous)*
- `query S_z`: -the · the · >A · An · tbody · .an · (a · \ta  *(init: \tsuper · /the · 大 · (super · \tpr)*
- `query R`: oretical · /th ·  presence · ‑ · esthetic · oret · awah · tri  *(init: oretical ·  quantitative ·  numerical ·  hypothetical · iline)*
- `query R_z`: oretical · /th ·  presence · esthetic · tri · awah · ','=', · __,  *(init: (er · -dimensional ·  quantitative · oretical ·  numerical)*

**Top keys:**

-  part of Saskatchewan’s school curriculum exemplifies the Canadian⟪ elite⟫’s embrace
-  favor of action that is consonant with the enlightened⟪ self⟫-interest of
-  some I'm aware of:⏎⏎1) "The⟪ poor⟫ you will
- ! An evil ⏎      command from the epitim⟪y⟫ of H
-  a duck's back.)⏎⏎This is mostly a smart⟪ass⟫ way of
-  poem that Gandhi was anti Dalit and a sc⟪ound⟫rel.
- ika Ganguly who has been appointed one of the⟪ hott⟫ies of
-  taking down the police? Do these people have a⟪ rational⟫ bone in

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ally collapsed compact objects as a possible ast⟦roph⟧  →   compact objects as a possible ast⟪roph⟫ysical  (0.97, h9)
-  and Carter administrations, it assisted in concluding⟦ dis⟧  →   administrations, it assisted in concluding⟪ dis⟫eng  (0.98, h9)
- . Well her opinion, but such int⟦em⟧  →   her opinion, but such int⟪em⟫perate  (0.98, h9)
-  - but Kailash let loose a⟦ bel⟧  →   Kailash let loose a⟪ bel⟫ch  (0.96, h9)
-  a family member, you may require a⟦ third⟧  →   member, you may require a⟪ third⟫-party  (0.82, h9)
-  as terrestrial. Lilies grow from f⟦les⟧  →   Orchids may grow from f⟪les⟫hy  (0.49, h9)

### L14 kv5

#### L14 kv5 c80 (head h11) — work 0.055, rate 0.407 | cos(k, init)=0.27, cos(q, init)=0.73, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  Gl ·  ak ·  suk · Gl · dbl ·  gl ·  subdiv ·  Suk  *(init:  Al · Al ·  Ad · En ·  En)*
- `key S_z`: ogl · .Br · dbl ·  suk · /gl ·  Gl · (gl · Gl  *(init:  א · א ·  ا ·  Ad ·  Ange)*
- `key R`: ulators · 'l · PIC · ulations · ulating · ulated · ves · Pow  *(init: ponential · istrator · /dis ·  sorts · /ex)*
- `key R_z`: PIC · Pow · ulating · ulators ·  Gio · Evt · ulated · ulations  *(init: /ex · ponential ·  Abe · planation · uator)*
- `query S`:  abound ·  freaking ·  vehement ·  looming ·  kinda ·  invariably ·  rampant ·  badass  *(init:  freaking ·  looming ·  purely ·  abound ·  petty)*
- `query S_z`:  domic ·  vero ·  beige ·  Ebony ·  visceral ·  emacs ·  sui ·  acknow  *(init:  sui ·  pouvoir ·  socio · dbus ·  spinal)*
- `query R`:  priorit ·  suck · ++++++++ · _funcs ·  quasi ·  tend ·  conc ·  diz  *(init: ++++++++ · ponent · structors ·  optical · ajaran)*
- `query R_z`:  priorit ·  tend · ++++++++ ·  conc ·  non · omm · ilit ·  suck  *(init: ++++++++ · ****\n · ponent ·  optical ·  industrial)*

**Top keys:**

-  there a website to advise you when best to take⟪ si⟫ and what
-  axe from the league for a racist rant that was⟪ surre⟫ptit
- .⏎⏎⏎    Lily flowers may be bowl, trumpet,⟪ recur⟫ved or
- them (well, most of them did) with⟪ bump⟫ing the
- ADOOP-1269⏎⏎DFS Scalability:⟪ nam⟫enode
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
-  find work is a good thing, it's not⟪ prov⟫able using
- . Rather than hide it away, I'm including⟪ rebut⟫tals

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  rain. In case there is a shot⟦ at⟧  →   is not that large enough to⟪ ob⟫lige  (0.24, h11)
-  if you are pregnant or breast-feeding⟦,⟧  →   see how you get on with⟪ par⟫acet  (0.25, h11)
- -governmental agencies.⏎⏎And if they aren⟦'t⟧  →   the league will transform them into⟪ quasi⟫-government  (0.60, h11)
- , they were able to build 30⟦ in⟧  →  Trip first started building stores in⟪ St⟫.  (0.40, h11)
- , and non-rational propaganda that is⟦ not⟧  →   in favor of action that is⟪ conson⟫ant  (0.71, h11)
-  sysadmins about a VPN connection.⏎⏎share⟦¦⟧  →  Thanks in advanced!!⏎⏎share¦⟪im⟫prove  (0.48, h11)

#### L14 kv5 c61 (head h11) — work 0.040, rate 0.461 | cos(k, init)=0.26, cos(q, init)=0.58, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`:  🙂\n\n ·  Turbo ·  Cobb ·  sag ·  turbo ·  postgres ·  coconut ·  Bootstrap  *(init: Res · Re · р ·  re · RR)*
- `key S_z`:  psycopg ·  deport ·  PyQt ·  Cobb ·  postgres · .csrf ·  adc · (Conv  *(init:  Rep · .res · RR ·  р ·  RE)*
- `key R`:  &# · ât · \u200b\n\n · â · –– · &# · \\_ ·  (...)  *(init:  R · =r · :r · (IR · (R)*
- `key R_z`: ât · –– · â ·  Again · \u200b\n\n ·  Î ·  ************************ ·  (...)  *(init: =r · :r ·  R · (IR · (R)*
- `query S`:  freaking ·  supposedly ·  petty ·  basically ·  hopefully ·  looming ·  understandably ·  mainly  *(init:  freaking ·  abound ·  basically ·  badass ·  petty)*
- `query S_z`:  physic ·  petty ·  personality ·  paternal ·  pouvoir ·  plaintiff ·  deflate ·  biopsy  *(init:  suo ·  spine ·  emacs ·  autistic ·  VIA)*
- `query R`: Ã · ++++++++ ·  ...\n ·  happily ·  ”\n\n ·  ...\n\n ·  Ã ·  Anonymous  *(init: ferences · ++++++++ ·  redhead ·  Regression · urdy)*
- `query R_z`: ++++++++ · Ã ·  happily ·  ”\n\n · ustralian ·  Ã ·  ...\n ·  Robinson  *(init: ferences · ++++++++ ·  redhead · iore ·  Regression)*

**Top keys:**

-  scored last night he was giving the boots to Leaf⟪ brass⟫. However
-  "Tru Society" and their clothing line "⟪Auf⟫stand".
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  belch (at 3:12 in this⟪ vid⟫). You
-  McCarty141.jpg⏎Actias luna female⟪ sj⟫h.JPG
- At the headquarters, I change into the combatant⟪ suit⟫ in the
-  continue the series on game writing on Wednesday, yet⟪ Chuck⟫ Wendig
-  Most Ridiculous Thing I’ve Heard⟪⏎⏎⟫You hear

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  already. In fact... Your existence is⟦ a⟧  →  . And there's always a⟪ loophole⟫ out  (0.82, h11)
- , and put it right in front of⟦ the⟧  →   pulls in hundreds of videos for⟪ vets⟫,  (0.27, h11)
- -mindedness and overprotectiveness. Around⟦ the⟧  →   out of the choir and the⟪ residential⟫ home  (0.28, h11)
- 't pick just one. Anything by Kas⟦ie⟧  →   point of view, Kasie⟪ West⟫ because  (0.88, h11)
-  to visit and read the post, but⟦ that⟧  →   you to visit and read the⟪ post⟫,  (0.50, h11)
- : Swap Force and Call of Duty.⟦ The⟧  →   the other hand, is a⟪ sniper⟫ rifle  (0.17, h11)

#### L14 kv5 c18 (head h11) — work 0.037, rate 0.571 | cos(k, init)=0.19, cos(q, init)=0.36, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`:  vastly ·  rampant ·  staunch ·  abound ·  looming ·  blatantly ·  downright ·  amidst  *(init:  don ·  Din ·  didn ·  wasn ·  doesn)*
- `key S_z`:  afflict ·  laden ·  endured ·  endanger ·  stif ·  dictates ·  issuing ·  dwind  *(init:  don ·  doesn ·  din ·  didn ·  Din)*
- `key R`:  &# · &nbsp · &# ·  `` · ...\n\n\n ·  \\$ · \\_ · \x08  *(init: 't · ’t · `t · ned · ;t)*
- `key R_z`:  &# · &nbsp · &# ·  `` · ...\n\n\n · &apos · \\_ ·  \\$  *(init: 't · ’t · `t · ;t · ned)*
- `query S`:  freaking ·  abound ·  vastly ·  arguably ·  downright ·  supposedly ·  mainly ·  looming  *(init:  basically ·  freaking ·  stuff ·  kinda ·  supposedly)*
- `query S_z`:  petty ·  freaking ·  painfully ·  supposedly ·  Shack ·  blindly ·  spoof ·  Spacer  *(init:  lesb ·  lasc ·  ppl ·  scares ·  Pais)*
- `query R`: в · ét ·  Termin ·  éc · 수 ·  Ultr ·  electrom ·  ultr  *(init:  cannot ·  never ·  wouldn ·  suck ·  couldn)*
- `query R_z`: в · ét ·  Termin ·  éc ·  electrom · Terminate · antha ·  Ultr  *(init:  cannot ·  never ·  wouldn ·  suck ·  didn)*

**Top keys:**

-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
- Y⏎Site Menu ▼⏎⏎Crimes Against⟪ Tour⟫ists⏎⏎
-  Luna Moth, Megan McCarty141.jpg⏎⟪Act⟫ias l
-  title.smoke⏎⏎Predator of Flame⏎⏎Laura⟪ a⟫woke to
- ishly and achieve great heights beyond imagination. Tru⟪ Def⟫ and Trev
-  My First Sortie⏎⏎We are finally doing something⟪ evil⟫-like.⏎⏎⏎
-   : 00⏎⏎The cost of 15⟪ k⟫gs.
-  roar⏎A few black feathers landed on top of⟪ Vent⟫us,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ative has spelled such an allegation.⏎His⟦ philosophy⟧  →   all, his attitude towards women⟪ aren⟫'t  (0.37, h11)
-  which can make a feminine contour. Code⟦ of⟧  →   breast growth⏎⏎Physiologic⟪ g⟫yn  (0.33, h11)
-  data. ⏎⏎We started this process⟦ in⟧  →  The City of⟪ To⟫pe  (0.50, h11)
-  Just the past two weeks alone, Tr⟦u⟧  →   heights beyond imagination. Tru⟪ Def⟫ and  (0.79, h11)
- .⏎⏎「 Why aren’t you scared?⟦ Why⟧  →   tears of blood.⏎⏎「 Why⟪ aren⟫’t  (0.82, h11)
-  Furthermore, we focused on examining the vari⟦-⟧  →   we focused on examining the vari⟪-⟫ ab  (0.60, h11)

#### L14 kv5 c37 (head h10) — work 0.024, rate 0.386 | cos(k, init)=0.54, cos(q, init)=0.94, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`:  glor · Thr ·  \u200b\u200b ·  slid ·  misogyn · \u200b\u200b ·  (?) ·  Thr  *(init: qp · ि ·  xc ·  xn · mn)*
- `key S_z`:  › · ・ · Thr · -gradient ·  -------\n · mn · -comments · emm  *(init:  xn ·  xc ·  xu · ि · frm)*
- `key R`: 1 · 3 · 5 · 4 · 2 · 8 · 10 · 7  *(init: 1 · 3 · 2 · 4 · 5)*
- `key R_z`: 1 · 4 · 5 · 3 · 30 · 8 · 7 · 2  *(init: 1 · 3 · 4 · 2 · 5)*
- `query S`:  vs ·  Jan ·  Jr ·  Capt ·  vol ·  Feb · \tv ·  Insp  *(init: \tv ·  vs ·  St · .v ·  inv)*
- `query S_z`:  Jan ·  vs ·  vol ·  nov ·  Ft ·  adj ·  Gen ·  Capt  *(init:  Ft ·  Jan ·  Gov ·  vol ·  adj)*
- `query R`: ½ · .x · ¼ · .X · . · .xx · ¾ · .,  *(init: ½ · .x · ¼ · .X · .)*
- `query R_z`: ½ · .x · ¼ · . · .X · .xx · ., · .%  *(init: ½ · .x · . · ¼ · .X)*

**Top keys:**

- ceptions of unknown cause" is a better term.⟪ ⟫1.⏎
-  how much historical daily data would be optimal(bet⟪ ⟫2 weeks
-  means well trained up on this because this is my⟪ ⟫1st
-  blocker interference detected!⏎⏎⏎⏎Oh boy. Its a disaster⟪ ⟫6 games
- .⏎⏎Females lay 100–300 eggs,⟪ ⟫4–
-  for many months); in males during puberty (about⟪ ⟫50 to
- . CHAPTER 20 EMOTION 529 Binary options⟪ ⟫100 free
- ’s logo onto your blog.⏎3. Answer the⟪ ⟫10 questions

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of up to 114 mm (⟦4⟧  →   a wingspan of up to⟪ ⟫114  (1.00, h10)
-  ranges from 1.1 to ⟦1⟧  →   from 1.1 to⟪ ⟫1  (0.34, h10)
-  • Fix Version/s: 0.⟦14⟧  →   2. HADOOP⟪-⟫126  (0.89, h10)
-  will be the longest in Colombia at ⟦3⟧  →   regional hub for operations. On⟪ ⟫14  (0.30, h10)
-  appear on the screen.⏎⏎‘Combatant⟦ No⟧  →   Chapter ¦ Main Page⏎⏎Chapter⟪ ⟫5  (0.34, h10)
-  doesn't help that the Dodgers are ⟦2⟧  →   atop the NL West) rank⟪ ⟫1  (0.46, h10)

### L14 kv6

#### L14 kv6 c11 (head h13) — work 0.048, rate 0.555 | cos(k, init)=0.20, cos(q, init)=0.32, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`:  boast ·  notion ·  Need ·  bake ·  amounted ·  staunch ·  cameo ·  wield  *(init:  fitted ·  usage ·  utilized ·  cater ·  crafted)*
- `key S_z`:  bake ·  cue ·  bound ·  bead ·  Need ·  Would · .case ·  soak  *(init:  fitted ·  cater ·  fittings ·  mattered ·  usage)*
- `key R`:  &# ·  `` ·  \\$ · \\_ ·  â · &# · \\- ·  ’  *(init: @author · tog · fully · <![ ·  mieux)*
- `key R_z`:  &# ·  `` ·  \\$ · \\_ · ё ·  ’ ·  â · \\-  *(init: @author · tog · <![ ·  mieux ·  synonym)*
- `query S`:  freaking ·  supposedly ·  abound ·  arguably ·  largely ·  vastly ·  basically ·  squarely  *(init:  nowadays ·  dictates ·  basically ·  thereafter ·  abound)*
- `query S_z`:  worldly ·  tribal ·  caucus ·  supposedly ·  eventual ·  petty ·  pedals ·  irres  *(init:  mantle · .are ·  estar ·  arsenal ·  Mistress)*
- `query R`: king ·  suck · idor ·  зап ·  […]\n\n · В · ог · .…\n\n  *(init:  capable ·  able ·  located ·  placed ·  also)*
- `query R_z`: king ·  suck ·  зап · idor · В ·  […]\n\n · ог ·  раз  *(init:  capable ·  located ·  able ·  placed ·  designed)*

**Top keys:**

-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
- -21, 2015 Portland, OR⏎⏎⟪Center⟫ for Problem
-  Luna Moth, Megan McCarty141.jpg⏎⟪Act⟫ias l
- ADOOP-1269⏎⏎DFS Scalability:⟪ nam⟫enode
- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
-  I turn and run off in the direction of the⟪ news⟫ tower.⏎
-  continue the series on game writing on Wednesday, yet⟪ Chuck⟫ Wendig

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ?⏎⏎⏎⏎⏎⏎A and B are two taps which⟦ can⟧  →   and B are two taps which⟪ can⟫ fill  (0.80, h12)
- ⏎Genus: Actias⏎Species⟦:⟧  →  idae⏎Genus:⟪ Act⟫ias  (0.38, h13)
- .⏎⏎I chose a TV unit - the⟦ L⟧  →  ⏎⏎⏎⏎  • IKEA L⟪ACK⟫ TV  (0.70, h13)
- atha and shiney:⏎⏎The Tibetan term⟦ is⟧  →  ymology of śamatha and⟪ shine⟫y  (0.58, h13)
-  more sophisticated for kids, and certainly restaurants⟦ are⟧  →   appeal to parents frst by⟪ id⟫en  (0.22, h13)
-  Dictionary of the English Language⏎⏎Who really⟦ is⟧  →   I’ve heard.⏎⏎Who is⟪ in⟫ favor  (0.44, h13)

#### L14 kv6 c120 (head h13) — work 0.047, rate 0.443 | cos(k, init)=0.44, cos(q, init)=0.66, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  transaction ·  ticket ·  registration ·  publication ·  cornerstone ·  trajectory ·  rule · \timage  *(init: \tmessage ·  message · measurement · (character ·  measurement)*
- `key S_z`: gorithm · .resource · .Region · _TEAM · .Rule · rule · .subscription · ventory  *(init: (topic · measurement · (course · message · ,time)*
- `key R`: less · able · -specific · swith · (s · 's · -related · ’s  *(init: .googleapis · osate · matic · sto · less)*
- `key R_z`: less · -wise · swith · mate · courses · able · -specific · sto  *(init: .googleapis · osate · -oriented · -based · matic)*
- `query S`:  freaking ·  downright ·  mostly ·  mainly ·  almost ·  supposedly ·  purely ·  somehow  *(init:  freaking ·  looming ·  basically ·  unfortunately ·  purely)*
- `query S_z`:  нуж ·  freaking ·  omnip ·  çok ·  irres ·  geen ·  almost ·  của  *(init:  civilian ·  semua ·  homemade ·  freaking ·  sebuah)*
- `query R`:  \u200b\u200b ·  federal ·  situ ·  discrete ·  parental · oland · adays ·  foreign  *(init:  technological ·  physical ·  discrete ·  regional ·  multim)*
- `query R_z`:  \u200b\u200b ·  situ ·  federal ·  parental ·  discrete · oland · bage ·  ..."  *(init:  technological ·  physical ·  discrete ·  regional ·  multim)*

**Top keys:**

- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
-  feels like a colic. Most often, sudden⟪ meal⟫-time swelling
-  difference between these two concepts. In this analogy,⟪ activity⟫ is what
- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
- esis of the etymology of śamatha and⟪ shine⟫y:⏎⏎
-  examining the vari- ables described above in the⟪ Area⟫ arrangement.
-  time and space in pro sports. He's a⟪ journey⟫man from
-  Problem of Crimes Against Tourists⏎⏎This guide addresses⟪ tourist⟫ crime,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  RDC connections locally.⏎⏎share¦im⟦prove⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.32, h13)
- 'll find more options.⏎⏎share¦im⟦prove⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.51, h13)
- , at what frequency.⏎⏎share¦im⟦prove⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.53, h13)
- atha and shiney:⏎⏎The Tibetan term⟦ is⟧  →  ymology of śamatha and⟪ shine⟫y  (0.58, h13)
-  surgery korea out.⏎⏎Conscientiously⟦ targeting⟧  →   times per week targeting the major⟪ ingredient⟫ groups  (0.35, h13)
-  material. Steel is the least expensive however⟦ less⟧  →   can either pick an artistic,⟪ block⟫ or  (0.26, h13)

#### L14 kv6 c73 (head h12) — work 0.032, rate 0.363 | cos(k, init)=0.50, cos(q, init)=0.79, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`:  hefty ·  complexion ·  theor ·  comrades ·  solidarity ·  (?) ·  characterization ·  procession  *(init: /\n\n\n · Description ·  illustration · (result · letion)*
- `key S_z`: /demo · (logging · -demo · emption ·  (%) · %; · $ ·  complexion  *(init: -demo · riterion · demo · letion · reaction)*
- `key R`: \text · 1 · 5 · intree · `` ·  thereof · 3 · tit  *(init: 1 · 19 · 28 · ally · 200)*
- `key R_z`: 5 · 1 · 200 · ---\n · \text · 14 · intree · 150  *(init: 19 · 28 · 11 · 200 · 12)*
- `query S`:  wasn ·  Seems ·  Didn ·  Doesn ·  outf ·  isn ·  opted ·  shimmer  *(init:  Emm ·  Đ ·  Cro ·  Ez ·  Doesn)*
- `query S_z`:  Didn ·  Wouldn ·  Isn ·  Doesn · ト ·  Cros ·  outf · .Mock  *(init:  Cros ·  Emm ·  Osw · Dep ·  Clim)*
- `query R`: nt · amp · uro · ing · ost · leave · ord · 2  *(init: amp · 1 · 2 · an · 3)*
- `query R_z`: nt · amp · ing · leave · uro · c · ost · 为空  *(init: amp · nt · 1 · an · 2)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- August 3, 2013) - News⟪ -⏎⟫Switch Lights
- 's do it!' and then it happened". ⟪⏎⏎⟫Two guys
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- LAN IP Address" –  Matt Jun⟦ ⟧  →   Address" –  Matt Jun⟪ ⟫4  (0.77, h12)
-  This month in December, we saw over⟦ ⟧  →   in December, we saw over⟪ ⟫500  (0.62, h12)
-  that now has 65K views and⟦ ⟧  →   his upcoming album that now has⟪ ⟫65  (0.52, h12)
-  invokes (chooseTarget) takes only about⟦ ⟧  →  chooseTarget) takes only about⟪ ⟫97  (0.49, h12)
-  part of a single genus comprising only about⟦ ⟧  →   a single genus comprising only about⟪ ⟫100  (0.94, h12)
- ash let loose a belch (at⟦ ⟧  →   loose a belch (at⟪ ⟫3  (0.70, h12)

#### L14 kv6 c38 (head h12) — work 0.027, rate 0.506 | cos(k, init)=0.14, cos(q, init)=0.53, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`:  Was ·  being ·  may ·  Being ·  Has ·  Be ·  was ·  BE  *(init: becca · 方法 ·  Rebecca · äl · gradation)*
- `key S_z`: が ·  BE · は · 为 ·  được ·  WAS · _DO ·  Has  *(init:  arcpy · becca · achie · acie · ceeded)*
- `key R`: asts · gets · ister · ́ · tems ·  optionally · ering · htub  *(init:  successfully ·  quickly ·  overcome ·  easily ·  safely)*
- `key R_z`: gets · asts · ister · ering · tems · htub · ses ·  optionally  *(init:  successfully ·  quickly ·  overcome ·  safely ·  easily)*
- `query S`:  abound ·  vastly ·  staunch ·  largely ·  openly ·  burgeoning ·  lately ·  bliss  *(init:  somehow ·  abound ·  hopefully ·  perhaps ·  largely)*
- `query S_z`:  resides ·  reside ·  Shortly ·  shortly ·  bless ·  likewise ·  opted · Shortly  *(init:  ways ·  perhaps ·  how ·  way ·  selves)*
- `query R`: nt ·  respectively ·  undergoing · cec · fac · \xa0 · amp ·  successfully  *(init:  able ·  can ·  Can ·  successfully · 能)*
- `query R_z`: nt ·  respectively ·  undergoing · cec · fac ·  successfully ·  further · amp  *(init:  able ·  can ·  Can ·  successfully ·  Able)*

**Top keys:**

-  for "Martell TV", a free mobile application⟪ to⟫ allow Youtube
-  is partnering with Regina’s Public and Catholic school boards⟪ to⟫ provide basic
-  wheels...⏎⏎It's almost as if Taylor Hall is⟪ to⟫ John T
- .⏎Our grateful acknowledgement to the Princeton Bio Brain Center⟪ for⟫ permission to
- .⏎Words appear on the screen.⏎⏎‘Combatant⟪ No⟫. 
-  Israel's right to exist within secure and recognized boundaries⟪ to⟫ be achieved
-  monkeys with frontal lesions is relevant here.⏎⏎5 will⟪ be⟫ added to
-  success which leads to collective success. Their mission is⟪ to⟫ inspire others

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  primary platform. More information about the company⟦ can⟧  →   the mobile application.⏎⏎More information⟪ can⟫ be  (0.35, h12)
-  torturing him slowly - which might just⟦ have⟧  →   him slowly - which might just⟪ have⟫ been  (0.62, h12)
-  grateful acknowledgement to the Princeton Bio Brain Center⟦ for⟧  →   to the Princeton Bio Brain Center⟪ for⟫ permission  (0.73, h12)
- 37% of global heat-related deaths could⟦ be⟧  →   of global heat-related deaths could⟪ be⟫ blamed  (0.56, h12)
-  Fisher of IMST Corp., Houston,⟦ to⟧  →   IMST Corp., Houston,⟪ to⟫ see  (0.85, h12)
- , keeping an open mind to what could⟦ be⟧  →   an open mind to what could⟪ be⟫ used  (0.68, h12)

### L14 kv7

#### L14 kv7 c43 (head h14) — work 0.072, rate 0.486 | cos(k, init)=0.20, cos(q, init)=0.51, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`:  Mama ·  looming ·  paving ·  Deng ·  pave ·  pioneering ·  pervasive ·  hype  *(init:  neighborhood ·  Neighborhood ·  neighborhoods ·  cornerback · Reset)*
- `key S_z`:  Parkway ·  Nylon ·  Huang ·  Mast ·  Deng ·  Meadow ·  Mavericks ·  Ebook  *(init:  neighborhood ·  Neighborhood · Mixin · ighborhood ·  neighborhoods)*
- `key R`:  &# · &# ·  `` · \x08 · `` ·  \\$ ·  ``( ·  â  *(init: xiety · arnation · king · owie · illion)*
- `key R_z`:  &# · \x08 ·  erectile · &# ·  \\$ ·  `` · ё · ``  *(init: king · xiety ·  hypothesis · arnation · /operator)*
- `query S`:  freaking ·  squarely ·  abound ·  supposedly ·  downright ·  mainly ·  arguably ·  looming  *(init:  freaking ·  officially ·  mainly ·  downright ·  infamous)*
- `query S_z`:  freaking ·  petty ·  supposedly ·  squarely ·  gladly ·  Footer ·  blindly ·  officially  *(init:  Footer ·  № ·  Clover ·  Fallout · oland)*
- `query R`: \\xa ·  happily ·  […]\n\n ·  gover · ++++++++ ·  Amazing ·  cele ·  ostensibly  *(init: modulo ·  G ·  Б ·  W ·  F)*
- `query R_z`: \\xa ·  happily ·  […]\n\n · ++++++++ ·  Amazing ·  gover ·  thumbs · ita  *(init: modulo ·  Б ·  П ·  tox ·  checksum)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  primates and rabbits have suggested the feasibility of an⟪ Binary⟫ trading brokers
- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
-  last accessed July 7, 2020,⏎⏎⟪Next⟫ Article:
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- 2014⏎⏎⏎Issue link:⏎⏎Contents of this Issue⟪⏎⏎⏎⟫Page 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  I took clomid :) good luck x⟦⏎⏎⟧  →  ?⏎no reactions⏎⏎comments (⟪7⟫)⏎⏎  (0.50, h14)
-  12:14⏎⏎1 Answer ⟦1⟧  →   the 2-minute tour ×⟪⏎⏎⟫In  (0.77, h15)
- improve this question⏎⏎9 Answers ⟦9⟧  →   the 2-minute tour ×⟪⏎⏎⟫I  (0.88, h15)
-  I mean thank you, Indian Idol!⏎⏎⏎⟦m⟧  →   02, 2008⟪⏎⏎⟫Why  (0.64, h15)
-  more options.⏎⏎share¦improve this⟦ answer⟧  →   the 2-minute tour ×⟪⏎⏎⟫I  (0.78, h15)
-  deviation of his philosophy.⏎⏎⏎anilkur⟦up⟧  →   17, 2013⟪⏎⏎⟫G  (0.63, h15)

#### L14 kv7 c25 (head h14) — work 0.046, rate 0.415 | cos(k, init)=0.36, cos(q, init)=0.66, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`:  W ·  T · \tV ·  V ·  U ·  O ·  Von ·  Tut  *(init:  H · H ·  G · >G · >H)*
- `key S_z`: .getZ · [U · _MUT · _BGR · .getS · <B ·  IList · [Z  *(init: >G ·  G ·  H · G · :H)*
- `key R`: /V · igg · isan · /F · -factor · -Class · hill · /S  *(init: IVE · itter · ive · OME · -wave)*
- `key R_z`: isan · /V · /F · igg · -Class · hill · -tier ·  нет  *(init: -wave · IVE · .O ·  wave · itter)*
- `query S`:  freaking ·  aforementioned ·  purely ·  questionable ·  supposedly ·  amongst ·  blatant ·  hopefully  *(init:  petty ·  freaking ·  aka ·  amongst ·  Mama)*
- `query S_z`:  secara ·  beige ·  inflater ·  geen ·  pour · .constant ·  aller ·  hele  *(init:  Papa ·  ozone ·  Ashton ·  vero ·  VIA)*
- `query R`: (-- ·  mult ·  triple ·  third · ajaran · "-- · third · phet  *(init: "crypto · phet · -----\n ·  slightest · ayah)*
- `query R_z`: (-- ·  third · "-- · ajaran · zip · third ·  mult ·  triple  *(init: "crypto · phet ·  slightest · -----\n ·  diz)*

**Top keys:**

-  LinkedIn.⏎⏎The best way to appreciate the value of⟪ End⟫orsements
-  try, Google is indestructible, but the⟪ Pre⟫search team
-  you? Probably you were under the influence of a⟪ Uran⟫us transit
- Actias luna) is a lime-green,⟪ Near⟫ctic Saturn
-  the wire, hands flat, arms out, small⟪ w⟫iggles
-  Signing him to be a backup for injury-prone⟪ Fur⟫cal was
- ellagra: A disease caused by a lack of⟪ Vitamin⟫ B3
-  expert, you'll hear plenty of questions about the⟪ First⟫ Amendment over

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- :42⏎never heard of the term⟦ "⟧  →  ¦improve this answer⏎⟪Back⟫testing  (0.27, h14)
-  be so mature where as later would be⟦ more⟧  →   the cycle the more chance of⟪ multiple⟫ eggs  (0.77, h14)
-  in a social club. And there is⟦ no⟧  →   hear plenty of questions about the⟪ First⟫ Amendment  (0.77, h14)
-  Hockey Canada beat stop using that phrase "⟦Canadian⟧  →   during a feature on the Canadian⟪ under⟫-  (0.70, h14)
-  we are not equipped for this.⏎⏎It⟦’s⟧  →  we are doomed. It’s⟪ Ch⟫az  (0.47, h14)
-  beginner exercises for in research to get massive⟦ with⟧  →   the brighter muscle groups while losing⟪ g⟫yn  (0.12, h14)

#### L14 kv7 c67 (head h15) — work 0.033, rate 0.399 | cos(k, init)=0.41, cos(q, init)=0.81, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`: ~\n\n · ...\n\n\n\n · \n\n\n\n\n\n\n\n\n · ."\n\n\n\n · \r\n\r\n\r\n · † · ~\n · üm  *(init:  disparity · \\"] ·  "... · 项目 · =my)*
- `key S_z`: ...\n\n\n\n · \n\n\n · † · \n\n\n\n\n\n\n\n\n · \r\n\r\n\r\n · üm · ~\n\n · ;\n\n\n\n\n  *(init: .hours ·  disparity ·  "... · "Yeah · _ary)*
- `key R`:  \n ·    \n · ** ·   \n · --- ·  ** · ``` · ``  *(init: neg · reserved ·  [_ · appropri · sing)*
- `key R_z`:    \n ·  \n · tu ·   \n · --- · <!-- ·  \r\n · ###  *(init: neg ·  [_ · -[ · indered · reserved)*
- `query S`:  thereafter ·  thus ·  thereof ·  merely ·  nevertheless ·  thereby ·  behave ·  undertaken  *(init:  presently ·  therein ·  merely ·  thereby ·  civilized)*
- `query S_z`:  selv ·  "]" ·  purse ·  heb · 置 · .ravel · /frame · olley  *(init:  hath · _already · 及 ·  hay ·  advertis)*
- `query R`: \n · \n\n · \n\n\n · \r\n · \n\n\n\n ·   \n ·  \n · \n    \n  *(init: \n · \n\n · \n\n\n · \r\n · \n\n\n\n)*
- `query R_z`: \n · \n\n · \n\n\n · \n\n\n\n · \r\n ·   \n ·  \n ·    \n  *(init: \n · \n\n · \n\n\n · \r\n · \n\n\n\n)*

**Top keys:**

- ichia coli Cluster Evaluation⏎⏎Cite This Article⟪⏎⏎⏎⟫Highlight and
-  deep friendship and mutual respect.⏎⏎⏎  • United States⟪⏎⏎⏎⟫    Eleven
- ⏎⏎Powerd by University at Albany, SUNY⟪⏎⟫Site Menu
-  Sortie⏎⏎We are finally doing something evil-like⟪.⏎⏎⏎⟫It is
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
-  burrp, I mean thank you, Indian Idol⟪!⏎⏎⏎⟫megan
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  email address has changed to⏎⏎Thanks lovelies⟪!⏎⏎⏎⟫Saturday,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- cede, Senior Editor/Tobacco,⟦ CSP⟧  →   Hot Markets for Convenience Store Growth⟪?⏎⏎⏎⟫Angel  (0.99, h15)
- Y it, but he WAS ADDICT⟦ED⟧  →   about LET, pleaded that he⟪⏎⟫      (0.17, h15)
- 1. The fact or process of doing⟦ something⟧  →   the action/activity conundrum⟪.⏎⏎⏎⟫1  (0.26, h15)
- 7⏎⏎⏎Escherichia coli Cluster⟦ Evaluation⟧  →  3—March 2007⟪⏎⏎⏎⟫Es  (0.76, h15)
- ensor & Kenneth J. Peak⏎⏎The⟦ Problem⟧  →  Y⏎Site Menu ▼⟪⏎⏎⟫Cr  (0.18, h15)
- 's independence on 14 May 194⟦8⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.58, h15)

#### L14 kv7 c34 (head h15) — work 0.027, rate 0.511 | cos(k, init)=0.63, cos(q, init)=0.80, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`: \u200b\n\n ·  rapper · ("\n ·  "\r\n · ="">\n ·  dads ·  nests ·  wastewater  *(init: ?>\n\n · ."""\n\n · ."\r\n · ."""\n · **\n\n)*
- `key S_z`: ="">\n · ("\n ·  "\r\n ·  ^\n · .rename ·  "\n ·  "))\n · ++)\n  *(init:  ?>\n\n · •\n\n · ++)\n · ♪\n\n · >";\n\n)*
- `key R`: \xa0 · ' · " · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 ·  himself ·     · \xa0\xa0\xa0\xa0\xa0\xa0\xa0 · ’  *(init:     · The · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · What · \xa0\xa0\xa0\xa0\xa0\xa0\xa0)*
- `key R_z`: " · What · Anyone · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · ' ·     · This · =============\n  *(init:     · What · The · If · How)*
- `query S`:  stuff ·  painful ·  something · ´s ·  boring ·  daily ·  harming ·  nasty  *(init:  stuff ·  priceless ·  nasty ·  itself ·  somehow)*
- `query S_z`: IELD · _print · BIND · bike · mpl ·  squir ·  pains · 造  *(init:  mover · 造 ·  cares ·  movers ·  sund)*
- `query R`: \n · \n\n · \r\n · "\n · "\n\n · ”\n\n · \n\n\n\n · ”\n  *(init: \n · \n\n · \r\n · \n\n\n · \n\n\n\n)*
- `query R_z`: \n · \n\n · \r\n · "\n\n · "\n · )\n\n · ()\n · )\n  *(init: \n · \n\n · \n\n\n\n · \r\n · \n\n\n)*

**Top keys:**

-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  Salivary Surgery ¦ Salivary Gland⟪⏎⟫Saliv
-  evolving into informed, innovative, and insightful decision-making⟪.⏎⏎⟫For those
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
-  Free Speech, and Other Things People Don't Get⟪⏎⏎⟫By William
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  is concerned, especially if it comes easy and fast⟪.⏎⏎⟫This is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  energy requirements:⏎⏎Example Energy Needs Example Energy⟦ Needs⟧  →   to read our full website disclaimer⟪.⏎⏎⟫Calculate  (0.09, h15)
-  15 '13 at 12:⟦42⟧  →   the 2-minute tour ×⟪⏎⏎⟫In  (0.25, h15)
-  guide these efforts?⏎⏎Conduct a Data⟦ Inventory⟧  →   innovative, and insightful decision-making⟪.⏎⏎⟫For  (0.25, h15)
-  of Living in a Solar-Powered Tiny⟦ House⟧  →  't let this article discourage you⟪!⏎⏎⟫So  (0.35, h15)
-  Vocal)⏎  8. Hobo⟦ Brazil⟧  →   Here We Go! Rock Lee⟪⏎⟫   (0.19, h15)
-  4 '09 at 19:⟦10⟧  →   the 2-minute tour ×⟪⏎⏎⟫I  (0.55, h15)

