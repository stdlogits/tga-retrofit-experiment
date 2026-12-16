# Stage 4 Unit Cards: allenai/olmicro-810m-base — `r3_b0_s4k`

Frozen pre-norm SiLU DGA (NoPE), 64 held-out DCLM docs. Each featured unit shows its S-lens & R-lens weight reads (trained vs. ICA init, with cosines in the residual metric), its top key firings `⟪ ⟫`, and its top attention events `⟦query⟧ → ⟪key⟫`.

## Per-layer population summary (student forward pass)

| layer | firing rate (z > b) | key PR | work PR |
|---|---:|---:|---:|
| L4 | 0.490 | 15.9 | 24.8 |
| L9 | 0.483 | 16.4 | 20.1 |
| L14 | 0.482 | 17.2 | 26.4 |

## Featured units (top by work share per KV head)

### L4 kv0

#### L4 kv0 c119 (head h0) — work 0.065, rate 0.604 | cos(k, init)=0.34, cos(q, init)=-0.10, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  inventions ·  obsession ·  immigrants ·  fashionable ·  glance ·  craftsmanship ·  sorrow ·  argues  *(init:  Hello · ).\n\n\n\n · Hello · .attack · __':\r\n)*
- `key S_z`:  immigrants · shoot ·  obsession · 专 ·  inventions · achen ·  Gloss ·  yacht  *(init: .attack ·  Hello · Hello · hello ·  Este)*
- `key R`: :\n\n · :\n · : ·  and · :" ·  from · :The ·  (  *(init:  someone ·  people ·  from ·  you ·  some)*
- `key R_z`: : · :\n · :\n\n ·  from ·  and · :" ·  when ·  (  *(init:  someone ·  people ·  from ·  torch ·  some)*
- `query S`:  freaking ·  art ·  basically ·  understandably ·  supposedly ·  anywhere ·  recently ·  nearing  *(init:  Pé · Naz ·  Raqqa ·  Algeria · ANTE)*
- `query S_z`:  freaking ·  art ·  temporarily ·  strapped ·  nearing ·  finally ·  instead ·  basically  *(init:  Raqqa · icons ·  presidente ·  Pruitt ·  Pé)*
- `query R`: ifi ·  Meanwhile · con · apat · :\n\n ·  Score · :< ·  trois  *(init: aji · erial · ailed ·  script · icide)*
- `query R_z`: con ·  trois · iosis ·  Meanwhile ·  architect ·  three ·  while ·  Some  *(init:  condoms · aji · erial ·  script ·  Verd)*

**Top keys:**

-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
-  to talk about some trends we're seeing.⏎⏎On⟪ Risk⟫⏎⏎Last
- . He's obnoxious and trying to build a⟪ team⟫ that is
-  worth?⏎⏎Five things business owners need to know about⟪ valuation⟫⏎⏎Read
-  to deal with the poor should always be through private⟪ charity⟫.⏎⏎However
-  was removed from many cocktails was due to some bad⟪ publicity⟫. At
-  211 October / November 2009⏎⏎Exp⟪elled⟫ from its
-  kick-started the show with hazaar enthu⟪ introdu⟫ctions.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a mixture of 60 litres, the⟦ ratio⟧  →  Aptitude - All⟪igation⟫ Or  (0.68, h1)
-  complicated introduction, Hussain brought on the⟦ first⟧  →   show with hazaar enthu⟪ introdu⟫ctions  (0.41, h1)
-  many cocktails was due to some bad publicity⟦.⟧  →   cocktails was due to some bad⟪ publicity⟫.  (0.79, h1)
-  and swollen.⏎⏎Diagnosis of the condition⟦ is⟧  →   reddish and swollen.⏎⏎Di⟪agnosis⟫ of  (0.85, h1)
- therapy⏎⏎Four Noble Truths⏎N⟦oble⟧  →  ism and psychotherapy⏎⏎Four⟪ Noble⟫ Truth  (0.36, h1)
-  to get the girls to take a nap⟦ so⟧  →   get the girls to take a⟪ nap⟫ so  (0.78, h1)

#### L4 kv0 c50 (head h0) — work 0.034, rate 0.383 | cos(k, init)=0.60, cos(q, init)=0.88, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`: nThe · \tthe ·  The ·  This · The ·  the · >The · This  *(init:  The · The ·  the · .The · \tThe)*
- `key S_z`: tbody · nThe ·  \u200b\u200b ·  This · This · It · uring · .When  *(init:  the ·  The · The · the ·  THE)*
- `key R`:  said ·  saying ·  whole ·  he ·  past ·  humble ·  also ·  FULL  *(init: ideos ·  moreover · oretical · ("__ · ェ)*
- `key R_z`:  said ·  says ·  saying ·  FULL ·  actually ·  humble ·  also ·  so  *(init: ("__ ·  MY · /");\n · ideos · /")\n)*
- `query S`:  soon ·  recently ·  helping ·  supposedly ·  presumably ·  Soon ·  hopefully ·  eager  *(init:  blob ·  highly ·  coating ·  crops ·  operate)*
- `query S_z`:  migrant · ing ·  soon ·  helping ·  blind ·  recently ·  eager ·  guts  *(init:  ingress ·  migrant · ing ·  soaking ·  cleanly)*
- `query R`: \xa0 ·  $( · -center ·  something · ended · arest · , ·  theory  *(init:  and · -paying · -based ·  $( · -edge)*
- `query R_z`:  $( · -center ·  something · , · arest · ended ·  increment ·  theory  *(init:  and · -paying ·  $( ·  from ·  ball)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.69, h0)
-  Brave New World, titled A Brave New⟦ World⟧  →  ⟪Tag⟫ Archives  (0.54, h0)
-  change in your job, such as your⟦ business⟧  →  ⟪Have⟫ you  (0.50, h0)
-  militarization / FRFI 211 Oct⟦ /⟧  →  ⟪Col⟫omb  (0.64, h1)
-  war start.⏎⏎Us china trade war start⟦Did⟧  →  ⟪﻿⟫Us  (0.62, h0)
-  to connect remotely to another Server running Windows⟦ Server⟧  →  ⟪Take⟫ the  (0.50, h0)

#### L4 kv0 c97 (head h1) — work 0.018, rate 0.494 | cos(k, init)=0.31, cos(q, init)=0.74, cos(k, q)=+0.72

**Lens reads (trained; init in parentheses):**

- `key S`: ankind ·  mankind ·  civilization ·  humanity ·  gods ·  civilizations ·  societal ·  poverty  *(init:  love · Love ·  loves ·  Love ·  LOVE)*
- `key S_z`: ankind ·  destin · Enemies ·  monde ·  gods ·  poverty ·  existential · ortality  *(init: Love ·  love ·  Love ·  loves ·  Desire)*
- `key R`: SCO ·  \u200b\u200b · ”\n · arium ·  nowhere · SCI · [ii · ution  *(init: inst · ucci · angu ·  renew ·  renewal)*
- `key R_z`:  beings · [ii · Scientists ·  nowhere ·  cyc ·  careg · SCO · SCI  *(init: inst · ucci ·  renewal ·  renew ·  Renew)*
- `query S`:  mankind ·  societal ·  world · ankind ·  humanity ·  civilization ·  beings ·  peoples  *(init:  eternal ·  Romantic ·  Allah ·  romantic ·  emotional)*
- `query S_z`: ankind · .country ·  mankind ·  sea ·  Peoples ·  gods ·  humanity ·  universe  *(init:  LORD · Relationship ·  eternal ·  romantic ·  cherish)*
- `query R`:  \u200b\u200b · throp · ”\n · ,’” · ronic · -social ·  entertain · eter  *(init: opo ·  hers · ocos · Shared ·  Gardens)*
- `query R_z`: -social ·  entertain ·  refugees · throp ·  entert · )'\n · -cultural ·  pets  *(init:  emotional · opo ·  expressed · Cycle ·  fleeting)*

**Top keys:**

-  frontal lobe is considered a center for emotional and⟪ personality⟫ traits.⏎⏎
- ative has spelled such an allegation.⏎His philosophy of⟪ man⟫- woman
-  about mentally and physically challenged adults and their desire for⟪ love⟫ to a
-  Three Jewels⏎⏎Key Concepts⏎Three marks of⟪ existence⟫⏎Sk
-  state, the beginning of a relationship based on common⟪ values⟫, deep
-  is the central means by which totalitarian regimes control their⟪ populace⟫.⏎⏎To
-  isn't blind... Think of is as sweet pure⟪ bliss⟫ and ignorance
-  we find as the main source of our country’s⟪ food⟫. The

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  creation itself assigns secondary status to woman and⟦ she⟧  →   creation itself assigns secondary status to⟪ woman⟫ and  (0.46, h1)
-  you loved? Everyone you cared or have⟦ ever⟧  →  ? Everyone you cared or have⟪ ever⟫ wanted  (0.75, h1)
-  claim that Canadians owe their “liberty⟦”⟧  →   that Canadians owe their “lib⟪erty⟫”  (0.56, h1)
-  Jefferson, “it expects what never was⟦ and⟧  →   “it expects what never was⟪ and⟫ never  (0.51, h1)
-  be a better place. I believe God⟦ has⟧  →   a better place. I believe⟪ God⟫ has  (0.72, h1)
-  obsessive concern with past, conceptualization about⟦ the⟧  →   with past, conceptualization about⟪ the⟫ present  (0.15, h1)

#### L4 kv0 c108 (head h1) — work 0.017, rate 0.468 | cos(k, init)=0.27, cos(q, init)=0.60, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`:  Laguna ·  McLaren ·  LF ·  Gard ·  conglomer ·  WN ·  salon ·  satellite  *(init:  parfait ·  dri ·  HDF ·  garg ·  Perf)*
- `key S_z`:  Laguna · ográf ·  WN ·  AngularFire ·  LF ·  Rifle ·  McLaren ·  Gard  *(init:  parfait ·  garg ·  tqdm ·  _: ·  trab)*
- `key R`:  reportedly ·  formerly · Their · /MM · ike · .clients · istan · oldown  *(init:  REALLY · ́ · -esque ·  break · -ish)*
- `key R_z`:  reportedly · .clients ·  holdings · /MM ·  rang ·  cannons · izziness ·  Specialists  *(init:  REALLY · -esque · -ish ·  Adv · Andy)*
- `query S`:  fragments ·  revenues ·  daily · Fonts · River ·  irregular ·  churches ·  rivers  *(init:  forests ·  floors ·  metabolism ·  agriculture ·  rivers)*
- `query S_z`: Fonts ·  fragments · fiber · ssql · GLOBALS · River · Surface ·  revenues  *(init:  metabolism ·  grinding ·  floors ·  subtree ·  dungeons)*
- `query R`: ville ·  tiles · maid · etti ·  and ·  (/ · /L · /sp  *(init:  (/ · /sl ·  while · icz · /tab)*
- `query R_z`:  tiles · Tile · maid · /sp ·  tile · ville ·  Tile · /L  *(init:  while · /sl ·  (/ ·  worker · -workers)*

**Top keys:**

-  anything you read about Tavares not being the⟪ NHL⟫'s No
-  and Cocktails⏎⏎Information on the use of egg⟪ whites⟫ in cocktail
- . Sequential use of multiple methods (such as PF⟪GE⟫ with additional
-  achieve. Do you look to develop a high frequency⟪ trading⟫ model?
- ⏎⏎Jim Fisher (CSP Daily News / Convenience⟪ Stores⟫)⏎⏎Jim
-  is going to mourn Donald Sterling's departure from the⟪ NBA⟫. The
-  Imap server can be done so easily with ANY⟪ imap⟫ client software
-  an incredible part of a diverse system (like aqu⟪ac⟫ulture),

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-   1. Make a new I⟦map⟧  →   as migrating emails from one I⟪map⟫ to  (0.20, h1)
-  threads, the total elapsed time taken by⟦ FS⟧  →   the total elapsed time taken by⟪ FS⟫Names  (0.43, h1)
-  production of FSH (Follic⟦le⟧  →   then kick starts production of F⟪SH⟫ (  (0.40, h1)
-  a stadium nor favorable tax treatment for the⟦ league⟧  →   a government entity, but the⟪ NFL⟫ isn  (0.25, h1)
-  to migraine (the other common type of⟦ headache⟧  →   more prone to develop tension-type⟪ headaches⟫ more  (0.29, h1)
-  and restoring normal anatomy and physiology to the⟦ gland⟧  →   in the submandibular⟪ gland⟫ duct  (0.36, h1)

### L4 kv1

#### L4 kv1 c30 (head h3) — work 0.095, rate 0.453 | cos(k, init)=0.53, cos(q, init)=0.77, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  enact ·  However · However ·  hopefully · Soon ·  widen ·  fortunately ·  arguably  *(init: tbody · nThe ·  The ·  quint · The)*
- `key S_z`:  enact · Rather ·  However · >Note ·  OMIT ·  widen · However ·  Uns  *(init:  The ·  the · tbody · The · nThe)*
- `key R`:  trop ·  also ·  tables · face ·  ty · ARC · UR ·  Young  *(init:  now ·  newIndex ·  what ·  there ·  recent)*
- `key R_z`:  trop ·  ty ·  also ·  literally · face ·  Young ·  pretty · ]))\n  *(init:  what ·  newIndex ·  now ·  humble ·  there)*
- `query S`:  Europe ·  indicates ·  twenty ·  indicated ·  village ·  wall ·  today ·  soon  *(init:  regional ·  narrow ·  Region ·  Regional · Regional)*
- `query S_z`:  head ·  Europe ·  TW ·  indicates ·  internal ·  village ·  indicated ·  twenty  *(init:  regional · /general ·  narrow ·  privately ·  SMALL)*
- `query R`:  and · , ·  to · -rich · ... · -based ·  it · \n\n  *(init:  and ·  either · , · -sub ·  this)*
- `query R_z`:  and · , ·  to · -rich ·  it ·  of · -based ·  a  *(init:  and · , ·  this ·  it · -sub)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  manufacturing approach could sell similar products at lower prices.⏎⏎⟪In⟫ addition,
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
- hi ("concentration") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan term

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , I will recommend using PEAR's⟦ Net⟧  →  ⟪Take⟫ the  (0.74, h3)
- ⏎Noble Eightfold Path⏎The⟦ Five⟧  →  ⟪Psych⟫ology  (0.77, h3)
- ogenesis in S. cerevisiae.⟦ e⟧  →  ⟪•⟫ E  (0.56, h3)
-  stones (75%) are found in the⟦ sub⟧  →  ⟪Select⟫ Page  (0.73, h3)
-  spirit unfolds in a Montreal choir room at⟦ Muse⟧  →  ⟪Review⟫:  (0.70, h3)
- ⏎Format Type : Mass Market Paperback⏎⟦Number⟧  →  ⟪Read⟫ The  (0.77, h3)

#### L4 kv1 c82 (head h2) — work 0.018, rate 0.432 | cos(k, init)=-0.02, cos(q, init)=0.12, cos(k, q)=+0.37

**Lens reads (trained; init in parentheses):**

- `key S`: .…\n\n · ！” ·  ”\n\n · >\n\n\n · .”\n\n\n\n · @\n\n · .\r\n\r\n · _REGISTER  *(init: FW ·  QC · JA · GT ·  Rt)*
- `key S_z`: ！” · inear · _import · ersen · .…\n\n · oram · 円 · >\n\n\n  *(init: FW · JA ·  Rt ·  QC · WG)*
- `key R`: ()")\n · isto · ism · ered · stant ·  where ·  Stories · Mar  *(init: ...] ·  diff · irc ·  their · ifi)*
- `key R_z`: ered · ()")\n · -M · isto ·  Mongo ·  where ·  baru ·  Mystery  *(init:  diff · 100 · -approved · ...] ·  despite)*
- `query S`:  guys ·  arguably ·  guts ·  soul ·  nutshell ·  basically ·  wealth ·  personality  *(init: NZ ·  HB · ง ·  Z ·  EZ)*
- `query S_z`:  nutshell ·  guts ·  companions ·  NPCs ·  soul ·  arguably ·  wealth ·  guys  *(init:  EZ ·  HB · NZ ·  구 ·  HBO)*
- `query R`: , ·  on ·  wherever ·  ( ·  here ·  from ·  and · anth  *(init: HT · drawing · holds · miner ·  Ethi)*
- `query R_z`: , ·  ( ·  on ·  wherever ·  that ·  of ·  here ·  from  *(init:  somewhat · -trigger · .cfg ·  newPos · drawing)*

**Top keys:**

-  Contributing to Crimes Against Tourists⏎⏎⏎Tourism⟪ is⟫ an interactive
-  bad for the software giant very quickly.⏎⏎Activision⟪,⟫ on the
-  never quite did on my own. Endorsements⟪ have⟫ become so
-  refuse and hockey excrement.⏎⏎Leafland⟪ is⟫ a mess
- monoamine oxidase)⏎Dementia paralytica⟪:⟫ This is
- . YES! ADDICTED TO IT. LET⟪ is⟫ eviler
-  Nov 2009⏎⏎Pin It⏎⏎FRFI⟪ ⟫211 October
-  effortlessly for hours on end.[1] Samatha⟪ is⟫ a subset

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Find a Lawyer⏎⏎More Options⏎⏎Donald⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.81, h2)
-  from the astrological influence. Having a⟦ Uran⟧  →  Often times a transit of Uran⟪us⟫ will  (0.10, h2)
- ⏎Minimum option price⏎⏎How does binary⟦ options⟧  →   option price⏎⏎How does binary⟪ options⟫ brokers  (0.71, h2)
-  Clomid; Soya Isoflav⟦ones⟧  →   Soya Isoflavones⟪ are⟫ derived  (0.27, h2)
- Factors Contributing to Crimes Against Tourists⟦⏎⏎⏎⟧  →  uting to Crimes Against Tourists⟪⏎⏎⏎⟫Tour  (0.78, h2)
-  I know. Everyone is living together at⟦ Fraser⟧  →  . Everyone is living together at⟪ Fraser⟫'s  (0.28, h2)

#### L4 kv1 c78 (head h3) — work 0.012, rate 0.422 | cos(k, init)=0.59, cos(q, init)=0.60, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`: !\n\n\n · ?\n\n\n · \r\n\r\n\r\n · .\n\n\n · .\n\n\n\n\n · )\n\n\n · }\n\n\n\n · ']\n\n\n  *(init: '\n\n\n\n · }\n\n\n\n · \n\n\n\n · )\n\n\n\n · ()\n\n\n\n)*
- `key S_z`: !\n\n\n · \r\n\r\n\r\n · .\n\n\n\n\n ·  []\n\n\n · \n\n\n · ?\n\n\n · .\n\n\n · \n    \n  *(init: ()\n\n\n\n · ()\n\n\n · '\n\n\n\n · \r\n\r\n\r\n · .\n\n\n\n\n)*
- `key R`:  también · atomy ·  também ·  ¦ · weis · .le ·  Student · alyze  *(init: atomy · weis · alog · etheless · atre)*
- `key R_z`:  también ·  CAL · .le ·  Anch · oubted · weis ·  também ·  webdriver  *(init: etheless · awei · weis · AGEMENT · xiety)*
- `query S`:  ;)\n\n ·  []\n\n · ?\n\n\n\n · ♪\n\n ·  ''\n\n ·  {}\r\n\r\n ·  [])\n\n ·  :)\n\n  *(init:  skeptical ·  ideology ·  analyzing ·  vandalism ·  stressing)*
- `query S_z`:  []\n\n · "/>\n · ?\n\n\n\n · =""/>\n ·  []\n · ♪\n\n ·  ;)\n\n ·  ''\n\n  *(init: xz ·  vandalism · IZED ·  jag · яз)*
- `query R`: These · west ·  These · Brief · - · I · -The · ront  *(init: burg · NES · ue · afari · orno)*
- `query R_z`: The · These · -The ·  These · This · Although · - · /s  *(init: The · /s · Moh · burg · In)*

**Top keys:**

-  him from the barbaric deviation of his philosophy.⏎⏎⏎⟪an⟫ilkur
- um and the brain stem(diancephalon).⏎⏎⟪The⟫ cortex is
- , so don't let this article discourage you!⏎⏎⟪So⟫ You Think
-  is dictated by, and appeals to, passion.⏎⏎⟪To⟫ highlight the
- Seishun Sonomono (Less Vocal)⏎⏎⟪1⟫. Go
-  any (I haven't up till now)⏎⏎   ⟪ And⟫ about doses
- 14:7, John 12:8⏎⏎⟪These⟫ words of
- iae. eLIFE. 43 pages.⏎⟪Ac⟫ademic literature

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 2. Being broke is no joke haha⟦⏎⟧  →   read I've been reading.⏎⟪4⟫.  (0.52, h3)
-  infection⏎Huntington's chorea⟦⏎⏎⟧  →   deprivation⏎Heavy metal toxicity⏎⏎⟪Less⟫ Well  (0.64, h3)
- , heart rate, consciousness and alertness⟦.⏎⏎⟧  →   for emotional and personality traits.⏎⏎⟪The⟫ cere  (0.20, h3)
-  city who you have to get approvals from⟦.⏎⏎⟧  →   and Boston are not growing.⏎⏎⟪Q⟫:  (0.56, h3)
- . You report the theft to the police⟦.⏎⏎⟧  →  . You notify the police.⏎⏎⟪Your⟫ children  (0.45, h3)
-  is a healthy way for your writing process⟦.⏎⏎⟧  →   a “preunderstanding”.⏎⏎⟪As⟫ humans  (0.23, h3)

#### L4 kv1 c41 (head h2) — work 0.011, rate 0.419 | cos(k, init)=0.47, cos(q, init)=0.73, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`:  🙂\n\n ·  blog ·  kein · Blog · aphael · .abspath ·  naar · reviews  *(init:  Embed ·  Additional · iphertext · Additional · threads)*
- `key S_z`: aphael · raquo ·  naar · .abspath · }@ · >.</ ·  kein · wj  *(init:  Embed · threads · iphertext ·  Additional ·  Edited)*
- `key R`: olu · emia · ibus ·  chatt · ('../../ · :\n\n\n ·  horizon · i  *(init:  reality ·  ¦\n\n ·  Editorial ·  Reality · a)*
- `key R_z`:  chatt ·  woke ·  Transfer · olu ·  Defines · (Op · emia · Nam  *(init:  reality ·  ¦\n\n ·  Editorial ·  thi ·  On)*
- `query S`:  NOW ·  finally ·  soon ·  today · uably · probably ·  NEWS · 'r  *(init:  yesterday ·  soon ·  today ·  Yesterday ·  spotlight)*
- `query S_z`:  finally ·  NOW · .only · last · -ci · ecome ·  \xa0 · reviews  *(init:  yesterday · .News ·  NEWS ·  Yesterday ·  finally)*
- `query R`:  Software ·  sui ·  satur ·  Artificial · Software · itr ·  Articles ·  Systems  *(init:  Post · : · Post · tri · \n)*
- `query R_z`:  Software ·  Artificial ·  sui · Software ·  Articles ·  cyber ·  satur ·  sys  *(init:  molded · : ·  After ·  Post · ¦\n)*

**Top keys:**

- The Biggest Stories Of The Week (August 3⟪,⟫ 201
- -21, 2015 Portland, OR⏎⏎⟪Center⟫ for Problem
-  HADOOP-1269⏎⏎DFS Scalability⟪:⟫ namen
-  : 21 Minutes ago!⏎⏎The Fiery Cross⟪ Reviews⟫⏎⏎ 
- 5020 Bergen⏎⏎proteome dynamics⟪ and⟫ control of
-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
-  wa Wakatte Kurenai January 19⟪,⟫ 201
-  Perception," in The Business Professor, updated September ⟪29⟫, 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.97, h2)
-  and 27 kgs. Of rice⟦?⏎⏎⏎⏎⟧  →  27 kgs. Of rice⟪?⏎⏎⏎⏎⟫⏎⏎⏎  (0.66, h2)
- .⏎⏎More information can be found at⏎⏎⟦About⟧  →   information can be found at⏎⏎⟪About⟫ Mart  (0.32, h2)
-  for the materials that you need.⏎⏎House⟦ Ren⟧  →  Home Ren⟪ovation⟫ Ideas  (0.95, h3)
- , and exercise may help to prevent headaches⟦.⏎⟧  →   exercise may help to prevent headaches⟪.⏎⟫It  (0.91, h2)
- -forecasting/⏎⏎Other suggestions?⏎⏎share⟦¦⟧  →  ing/⏎⏎Other suggestions?⏎⏎share⟪¦⟫im  (0.62, h2)

### L4 kv2

#### L4 kv2 c64 (head h4) — work 0.043, rate 0.680 | cos(k, init)=0.15, cos(q, init)=0.33, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  inventions ·  rituals ·  engineer ·  bots ·  engineers ·  bot ·  skills ·  weil  *(init:  digital ·  AI ·  technology ·  digitally · Digital)*
- `key S_z`:  发 · babel ·  SIGNAL · 数字 · -elect · DIG · \tvirtual ·  ét  *(init:  digital ·  digitally · digital · Digital · ftware)*
- `key R`:  the · anker ·  this ·  vs · amon · , · ard ·  and  *(init:  powered ·  Powered ·  revolutions ·  revolution ·  assistants)*
- `key R_z`:  the ·  this · , · anker · ard ·  in ·  these ·  on  *(init:  powered ·  Powered ·  revolutions ·  assistants ·  chess)*
- `query S`:  casually ·  art ·  artistic ·  artifact ·  study ·  downtown ·  cultural ·  meticulous  *(init:  automated · tasks ·  Automated · created ·  automate)*
- `query S_z`:  itemprop ·  casually ·  study ·  art ·  attached ·  attach ·  Extra · 份  *(init: ibrary · created · space ·  augmented · tasks)*
- `query R`: wn · isson · ordin ·  tast ·  due · anos ·  scr ·  spoiled  *(init:  automation ·  Automation ·  automate ·  automat ·  automated)*
- `query R_z`: wn ·  due ·  examination ·  layoffs ·  scr · Due ·  interruptions ·  com  *(init:  automation ·  automated ·  Automation ·  automate · Automation)*

**Top keys:**

- . Peak⏎⏎The Problem of Crimes Against Tourists⟪⏎⏎⟫This guide
- As 2018 draws to a close, cybersecurity⟪ breaches⟫ continued unab
-  come to talk about the passive generation of income through⟪ cryptocurrencies⟫, and
- ogo project for "Martell TV", a free⟪ mobile⟫ application to
-  what is different is dependent upon your own astrological⟪ chart⟫ which reveals
- : Gupta et al. raise important issues regarding molecular⟪ profiling⟫ as an
-  eyes, but what comes into my view is a⟪ woman⟫ crying tears
- . For many years, we were collecting and creating⟪ data⟫—and that

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Despite having the interpretation from the Moon and⟦ Venus⟧  →   sadness? Look for a prolonged⟪ Saturn⟫ transit  (0.27, h5)
- .⏎⏎The Foreign company use of technology to⟦ streamline⟧  →  .⏎⏎The Foreign company use of⟪ technology⟫ to  (0.80, h4)
-  to save as they are the solid ones⟦.⏎⏎⟧  →   as they are the solid ones⟪.⏎⏎⟫Rep  (0.41, h5)
-  heard.⏎⏎Who is in favor of having⟦ no⟧  →   people who cry, “Def⟪und⟫ the  (0.28, h4)
-  9780440221661⏎Format⟦ Type⟧  →   Cross by Diana Gabaldon⟪ Online⟫⏎⏎⏎⏎  (0.73, h4)
- -control is in the process of becoming a⟦ science⟧  →   in the process of becoming a⟪ science⟫.  (0.65, h4)

#### L4 kv2 c10 (head h5) — work 0.033, rate 0.403 | cos(k, init)=0.07, cos(q, init)=0.26, cos(k, q)=+0.37

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe ·  This · nThe · This ·  The · The · .This · >The  *(init:  NL ·  blog ·  Sphere · (posts ·  posts)*
- `key S_z`:  This · This · nThe · .This · >This · \tthe · \tThis ·  this  *(init:  posts ·  Sphere ·  NL ·  Leaves ·  weblog)*
- `key R`:  whole ·  really ·  also · lessly ·  saying ·  still ·  he ·  where  *(init:  feed ·  Archive ·  zig ·  Zero ·  archive)*
- `key R_z`:  where ·  pretty ·  really ·  also ·  still ·  Z ·  FULL ·  humble  *(init:  Archive ·  zig ·  archive ·  Zero ·  feed)*
- `query S`:  eager ·  soon ·  meticulously · Soon ·  pioneer ·  desperately ·  Soon ·  shy  *(init:  Twitter ·  Seminar · SHORT ·  Films · Twitter)*
- `query S_z`:  eager ·  patiently ·  devoid · Soon ·  soon ·  blindly ·  desperately ·  meticulously  *(init: SHORT ·  Twitter ·  snippets · .popup ·  Seminar)*
- `query R`: ely · \xa0 ·  terms ·  survival ·  term · lessly · \xa0\xa0 · ty  *(init:  archives ·  formats ·  archive ·  format · lip)*
- `query R_z`: ely ·  terms ·  survival ·  Nou · made ·  grass ·  term ·  termination  *(init:  archives · lip ·  Eu ·  archive ·  summar)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ians can solve their problems, and the⟦ people⟧  →  ⟪Ay⟫iti  (0.64, h5)
-  clear that a woman had anointed Jesus⟦ with⟧  →  ⟪Thursday⟫,  (0.52, h4)
-  Lawyer⏎⏎More Options⏎⏎Donald Sterling,⟦ Free⟧  →  ⟪Skip⟫ to  (0.49, h4)
- ers Questions: ⏎⏎1. What⟦ is⟧  →  ⟪This⟫ blog  (0.34, h4)
-  features a schedule and score board that showcase⟦ local⟧  →  ⟪Restaurant⟫ Development  (0.46, h5)
-  format.⏎⏎EID Johnson JR. Es⟦cher⟧  →  ⟪⏎⏎⟫Volume  (0.35, h4)

#### L4 kv2 c123 (head h5) — work 0.019, rate 0.514 | cos(k, init)=0.25, cos(q, init)=0.58, cos(k, q)=+0.74

**Lens reads (trained; init in parentheses):**

- `key S`:  GDPR ·  Colleges ·  Recently ·  Chronicles ·  hiatus · Recently ·  HuffPost ·  Forbes  *(init: _rat · _ELEMENTS · STIT · φ · رو)*
- `key S_z`: ucson · boxed · Github · Lastly · DATES ·  Chronicles · $$$$ · UBL  *(init: OLVE · REGISTER · _ELEMENTS · -syntax · rement)*
- `key R`: ^^ · :\n\n\n · uates · nge ·  dear · COVID · alic ·  https  *(init: itur · iego ·  sinon · elay · reat)*
- `key R_z`: ^^ · nge · COVID ·  COVID ·  cherry · alic ·  Canvas ·  Proposition  *(init: itur · cuts · .Notify · length · elay)*
- `query S`: Recently · }))\n\n ·  Geek ·  Recently ·  Today ·  Kickstarter ·  recently ·  seminar  *(init:  hiatus ·  THIS ·  article ·  :) · _EOL)*
- `query S_z`: Recently · .week ·  TRADE ·  wishlist · >.</ · #endif · ernity · ardown  *(init: _EOL · blings ·  hiatus · .chdir ·  article)*
- `query R`: LOY ·  dr · uct · bian ·  cherry · trl ·  ourselves ·  Dr  *(init: paged · -summary · anth · OOM · subject)*
- `query R_z`:  cherry · (QWidget ·  dr · bian ·  Dr · /blog · uct ·  Ru  *(init: paged · .Zoom ·  SIGN · -summary · OOM)*

**Top keys:**

-  to go for information on sustainable seafood in the US⟪,⟫ they are
- 2018⏎⏎As 2018 draws to a⟪ close⟫, cybersecurity
-  below courtesy of Ben Root from the awesome Home Power⟪ magazine⟫. You
-  assist an NGO working in rural Haiti⟪.⟫ I have
-  to announce the launch of their Indiegogo⟪ project⟫ for "
-  everyone, I will have two blog posts this week⟪!⟫ Because I
-  consultant Jim Fisher of IMST Corp., Houston,⟪ to⟫ see where
-  too facile to be useful. Mashable last week⟪ ran⟫ an op

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  clean water. I have visited Haiti four⟦ times⟧  →  . I have visited Haiti four⟪ times⟫ to  (0.49, h5)
-  me of K. K. Shah in⟦ our⟧  →   K. K. Shah in⟪ our⟫ neighborhood  (0.43, h5)
-  Fisher of IMST Corp., Houston,⟦ to⟧  →   IMST Corp., Houston,⟪ to⟫ see  (0.43, h5)
-  change, according to alarming new research published⟦ in⟧  →  iedel (AP)⏎⏎New⟪ research⟫ is  (0.17, h5)
-  the nation’s marine fisheries.” Here you⟦ can⟧  →   on sustainable seafood in the US⟪,⟫ they  (0.18, h5)
- Martell Brothers Studios' Indiegogo⟦ project⟧  →   and information using internet video,⟪ has⟫ partnered  (0.12, h5)

#### L4 kv2 c57 (head h4) — work 0.015, rate 0.454 | cos(k, init)=0.43, cos(q, init)=0.72, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`:  \xa0 · 은 ·  email ·  Twitter ·  _\n\n · 278 · .net ·  sit  *(init: .type · .named · Sign ·  iteration · -centric)*
- `key S_z`:  _\n\n ·  \xa0 ·  permalink · 은 · _INLINE · =email · ,line · .COLOR  *(init: .type · .named · .nlm · .peer · 结)*
- `key R`: ذ · atures · FORMAT · orent · formats ·  Comment · activated ·  *\n\n  *(init: activated · activ · \n · :L ·  ")*
- `key R_z`: atures · VENT ·  Digest · FORMAT ·  fmt · activated · vection ·  activated  *(init: activated · :L ·  " · activ · Hero)*
- `query S`: \n \n · .''\n\n ·        \n · .bn · \n  \n ·           \n · :\n\n\n · \n   \n  *(init:  🙂\n\n ·  !\n\n · !!!!\n\n ·  😉\n\n ·  !\n)*
- `query S_z`: .bn ·  présent · \n \n ·        \n ·           \n ·  #\n ·  \t\n · %\n  *(init: *\n ·  #\n · #####\n · ---</ · <\n)*
- `query R`: \xa0\n · ?\n\n\n\n · ups · readcrumbs ·  ?\n · iner · umper · ?\n  *(init: asan · yu ·  dryer · \xa0\n · amm)*
- `query R_z`: ups · readcrumbs ·  grap ·  rulings · ?\n\n\n\n · Iterator · iner · станов  *(init:  dryer ·  patio ·  HS ·  Hanna ·  FAQ)*

**Top keys:**

-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
-  Online⏎⏎⏎⏎Title : The Fiery Cross⏎Author⟪ :⏎⟫Rating :⏎
-  of November 1st 2015.⏎⏎All⟪ posts⟫ will be
- geny.onishchenko@uib.no⏎⟪ ⟫ • Phone
-  Closed⏎    • Priority: Major⏎    •⟪ Resolution⟫: Fixed
- ai January 19, 2013⏎⏎Filed⟪ under⟫: Shir
-  Peacock, Esq. on April 29⟪,⟫ 201
- ichia coli Cluster Evaluation⏎⏎Cite This Article⟪⏎⏎⏎⟫Highlight and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  15 '13 at 12:⟦42⟧  →   '13 at 12:⟪14⟫⏎⏎  (0.45, h5)
-  4 '09 at 19:⟦10⟧  →   in advanced!!⏎⏎share¦im⟪prove⟫ this  (0.12, h4)
- ?⏎no reactions⏎⏎comments (7)⏎⏎⟦ ⟧  →  no reactions⏎⏎comments (7⟪)⏎⏎⟫   (0.49, h4)
-  lock⏎⏎⏎⏎    • Type: Bug⏎⟦   ⟧  →   FSNamesystem lock⏎⏎⏎⏎   ⟪ •⟫ Type  (0.31, h5)
- 2013) - News -⏎Switch Lights⟦⏎⏎⟧  →  3) - News -⏎Switch⟪ Lights⟫⏎⏎  (0.76, h4)
-  about valuation⏎⏎Read time: 3⟦ minutes⟧  →  ⏎⏎Read time: 3⟪ minutes⟫⏎⏎⏎  (0.35, h4)

### L4 kv3

#### L4 kv3 c4 (head h7) — work 0.058, rate 0.621 | cos(k, init)=0.31, cos(q, init)=0.02, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  inventions ·  obsession ·  invented ·  investigates ·  gadget · Wow ·  argues ·  fashionable  *(init:  ...\n\n · )\n\n\n\n\n · .\n\n\n\n ·  \\\n\n · >\n\n\n\n)*
- `key S_z`: shoot ·  inventions · _EXTERN ·  investigates · Encrypt ·  adress ·  gadget · 008  *(init: inator · !!\n ·  ...\n\n ·  \\\n\n ·  echo)*
- `key R`: :\n\n · :\n · : ·  and · , ·  from · anker ·  by  *(init:  everything ·  you · uest · argent ·  someone)*
- `key R_z`: , ·  from ·  and ·  by · : ·  on · :\n\n ·  in  *(init:  everything ·  makes ·  you ·  making ·  make)*
- `query S`:  greatly ·  usually ·  largely ·  cleanly ·  commonly ·  sizable ·  mostly ·  darkness  *(init:  YOU ·  Someone ·  fuck ·  shit ·  Fuck)*
- `query S_z`:  fur ·  cleanly ·  greatly ·  noch ·  darkness ·  normally ·  sizable ·  usually  *(init:  pubkey ·  YOU ·  Fuck · [… ·  coment)*
- `query R`:  abl · äh · abl ·  inh · adden ·  end · alem ·  photo  *(init: lah · fuck · au · ="../../ · craft)*
- `query R_z`:  abl ·  Brasil ·  inh · abl ·  end ·  photo · ((\n · äh  *(init: lah ·  Craft ·  commun · fuck ·  guests)*

**Top keys:**

-  rather complicated introduction, Hussain brought on the first⟪ contestant⟫ - Kul
-  211 October / November 2009⏎⏎Exp⟪elled⟫ from its
-  this fall, I'm feeling good about a gun⟪ analogy⟫. 
-  take si and what dosage?⏎⏎I have really long⟪ cycles⟫ at the
-  this ode to the human spirit unfolds in a Montreal⟪ choir⟫ room at
-  eyes, but what comes into my view is a⟪ woman⟫ crying tears
-  what is different is dependent upon your own astrological⟪ chart⟫ which reveals
- ai⏎⏎As it’s the group’s first double⟪ A⟫-side,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Thomas Jefferson:⏎⏎“If a nation expects to⟦ be⟧  →   Thomas Jefferson:⏎⏎“If a nation⟪ expects⟫ to  (0.90, h7)
- agra: A disease caused by a lack⟦ of⟧  →   dementia and paralysis.⏎⏎Pell⟪agra⟫:  (0.78, h7)
-  -- 2 Thessalonians ⟦3⟧  →   -- 2 Thessalon⟪ians⟫   (0.43, h7)
-  Public Stadium Authority actually is a government entity⟦,⟧  →   Leagues or Teams Public Entities⟪?⏎⏎⟫You  (0.65, h7)
- . You can't do that stuff back⟦ in⟧  →   like one big, ongoing Out⟪lander⟫ movie  (0.59, h7)
-  no exception to this rule.⏎⏎Kuld⟦ip⟧  →  . Often you sense that the⟪ judges⟫ commit  (0.32, h7)

#### L4 kv3 c15 (head h7) — work 0.029, rate 0.396 | cos(k, init)=0.39, cos(q, init)=0.37, cos(k, q)=+0.34

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · nThe · >The ·  The · The · THE ·  the ·  THE  *(init:  cave ·  homers ·  GraphQL ·  Snapchat ·  Simpsons)*
- `key S_z`: tbody · Proceed · nThe · _transfer ·  \u200b\u200b · }', ·  an ·  a  *(init:  homers ·  cave ·  GraphQL · Elf · InstanceId)*
- `key R`:  he · lessly ·  saying ·  term · oretical ·  humble ·  whole ·  terms  *(init: -like · -ish · CES ·  upgraded · .Builder)*
- `key R_z`:  literally ·  saying · lessly ·  humble ·  says ·  he ·  terms ·  pretty  *(init:  upgraded · -like · -ish ·  pretty ·  DAYS)*
- `query S`:  shimmer ·  soon ·  harming ·  sparkle ·  freaking ·  exclusive ·  thrive ·  mesmer  *(init:  LOVE ·  videos ·  teamwork ·  gameplay ·  Game)*
- `query S_z`:  embark ·  whereabouts ·  thrive ·  harming ·  eer ·  mesmer ·  planting · bard  *(init:  LOVE ·  Game ·  teamwork ·  PLAY ·  game)*
- `query R`:  literally · -colored ·  survival · \xa0 ·  truly ·  and ·  someone ·  effectively  *(init: tin · -using · .Response ·  survival ·  field)*
- `query R_z`:  literally · -t · , ·  truly ·  effectively ·  someone · -centered ·  killed  *(init: -using · .Response · -field ·  Loft ·  Miles)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  behind a smokestack in Kansas City.⏎⟦Photo⟧  →  ⟪New⟫ Research  (0.64, h7)
-  billion worth of US goods, including.⟦ Forex⟧  →  ⟪﻿⟫Us  (0.52, h7)
-  does binary options brokers make money⏎⏎Instant⟦ payments⟧  →  ⟪Gain⟫ up  (0.62, h6)
- 1 4 Each location features a schedule⟦ and⟧  →  ⟪Restaurant⟫ Development  (0.48, h6)
- 4 is such a compelling show⏎⏎Let⟦ me⟧  →  ⟪Sunday⟫,  (0.57, h7)
-  Action, activity and the chance to play⟦⏎⏎⟧  →  ⟪Say⟫ it  (0.67, h6)

#### L4 kv3 c62 (head h7) — work 0.016, rate 0.453 | cos(k, init)=0.41, cos(q, init)=0.59, cos(k, q)=+0.37

**Lens reads (trained; init in parentheses):**

- `key S`: \n\n\n\n\n\n\n\n\n · )\n\n\n\n\n ·  ?>\n · ]:\n\n\n · \n\n\n\n\n\n\n\n\n\n · !')\n\n · .chdir · !")\n\n  *(init: =logging · subs · """\n\n · bane · IMITER)*
- `key S_z`: >.</ ·  ?>\n · ]:\n\n\n · .chdir · ',\r\n · ;"></ · \n\n\n\n\n\n\n\n\n · \xa0\n  *(init: =logging · subs · lassian · Asked · UTC)*
- `key R`:  ↓ ·  yourselves · :\n\n\n\n · *: · :\n\n\n ·  ↑ ·  Yourself · :\n\n  *(init: inker ·  Wishlist · ollah ·  itself · redd)*
- `key R_z`:  ↓ · :\n\n\n\n ·  ↑ · \n\n    \n · (K · *K · *: · CHASE  *(init: inker · -comment ·  Wishlist ·  gz ·  contrib)*
- `query S`: ,...\n · ,...\n\n ·  +\n · ,\\\n ·  ...\n\n · )}\n\n · .mp · /dom  *(init:  rant ·  Comments ·  😉\n\n ·  🙂\n\n · ropped)*
- `query S_z`: ,...\n · /dom ·  +\n · .mp · ...\n · igsaw · )(\n ·  ()\n  *(init: ropped · Forgot ·  Comments · MainThread · !\\)*
- `query R`: aminer ·  extrad · boxed · rangle · chains ·  Gö · binding · ftar  *(init:  futuro ·  myself · my · I ·  filesize)*
- `query R_z`: boxed ·  Gö ·  clerk · rangle · chains · binding ·  Samuel ·  extrad  *(init:  futuro · I ·  filesize ·  posts · /thread)*

**Top keys:**

- ichia coli Cluster Evaluation⏎⏎Cite This Article⟪⏎⏎⏎⟫Highlight and
-  at Albany, SUNY⏎Site Menu ▼⟪⏎⏎⟫Crimes
- .⏎⏎All posts will be moved to my tumblr page⟪:⏎⏎⟫Please follow
- ? Visit our professional site⏎⏎Please enter a legal⟪ issue⟫ and/or
-  narrative about your information ecosystem.⏎⏎Ask the Following Questions⟪:⏎⏎⟫  •
- 979 Pages⏎Status : Available For Download⏎Last⟪ checked⟫ : 
- August 3, 2013) - News⟪ -⏎⟫Switch Lights
-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  15 '13 at 12:⟦42⟧  →   what frequency.⏎⏎share¦im⟪prove⟫ this  (0.13, h7)
-  sysadmins about a VPN connection.⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.28, h7)
- ;13(3):520. doi⟦:⟧  →  13(3):520.⟪ doi⟫:  (0.35, h7)
- 's exhausting and a little disappointing.⏎⏎ ⟦ •⟧  →   : Available For Download⏎Last⟪ checked⟫ :  (0.56, h7)
-  article as:"Communication and Individual Perception,"⟦ in⟧  →   Perception⏎⏎Cite this article⟪ as⟫:"  (0.62, h7)
- ?⏎no reactions⏎⏎comments (7)⏎⏎⟦ ⟧  →  no reactions⏎⏎comments (7⟪)⏎⏎⟫   (0.54, h7)

#### L4 kv3 c18 (head h7) — work 0.015, rate 0.479 | cos(k, init)=0.52, cos(q, init)=0.74, cos(k, q)=+0.39

**Lens reads (trained; init in parentheses):**

- `key S`:  Researchers ·  researchers ·  report ·  authors ·  Books ·  seminar ·  reports ·  thesis  *(init: =read ·  Publication · .ncbi ·  Ü · References)*
- `key S_z`: Reports · izados · -http ·  report · doc · .htm · _recent ·  Researchers  *(init: .ncbi ·  Publication · References · —— · ural)*
- `key R`:  publication ·  Publication ·  summar ·  published ·  publishing ·  publishes ·  titled ·  publications  *(init:  cover ·  publication ·  pages ·  covers ·  articles)*
- `key R_z`:  publication ·  Publication ·  publications ·  titled ·  published ·  publishes ·  publish ·  entitled  *(init:  pages ·  publication ·  articles ·  covers ·  cover)*
- `query S`:  researchers ·  analyzes · Analysis ·  Researchers · 析 · Researchers ·  analysis ·  argues  *(init:  analysis · Analysis ·  Analysis ·  analyzed · 析)*
- `query S_z`: 析 · _reports · uide · ORIZED ·  teardown · STRACT ·  analyzes ·  supplements  *(init: 析 ·  rhet · uide · Analysis ·  analysis)*
- `query R`:  Summary ·  article ·  DOI ·  heated ·  blog ·  Study ·  summary ·  journal  *(init:  researcher ·  research ·  Study ·  study ·  thesis)*
- `query R_z`:  journal ·  heated ·  Symposium ·  blog ·  Summary ·  discusses ·  article ·  summary  *(init:  researcher ·  research ·  study ·  empirical ·  journal)*

**Top keys:**

-  below courtesy of Ben Root from the awesome Home Power⟪ magazine⟫. You
- , Regulations and Compartmentalization⏎⏎Academic⟪ article⟫⏎ 
-  have to buy and read Rita Banerji's⟪ book⟫ "Sex
-  according to alarming new research published in Nature Climate Change⟪.⟫ Its a
-  of "free speech."⏎⏎⏎Yeah, seriously. Dead⟪spin⟫ compiled a
-  some sectors.⏎⏎The review by Maier et al⟪ provides⟫ a window
-  seems too facile to be useful. Mashable last⟪ week⟫ ran an
-  '14, p.63], we ran a⟪ story⟫ on rising

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  • Show author(s) (2022⟦).⟧  →   pages.⏎Academic literature review⟪⏎⟫   (0.19, h7)
- 18, as the scientists wrote in the⟦ study⟧  →  , according to alarming new research⟪ published⟫ in  (0.18, h7)
- .⏎⏎The review by Maier et al⟦ provides⟧  →   review by Maier et al⟪ provides⟫ a  (0.43, h7)
- SP—April '14, p.⟦63⟧  →  —April '14, p⟪.⟫63  (0.32, h7)
-  and Power". But when I read the⟦ introduction⟧  →   read Rita Banerji's⟪ book⟫ "  (0.45, h7)
-  useful. Mashable last week ran an⟦ op⟧  →   useful. Mashable last week⟪ ran⟫ an  (0.35, h7)

### L4 kv4

#### L4 kv4 c7 (head h8) — work 0.030, rate 0.495 | cos(k, init)=0.33, cos(q, init)=-0.07, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  humanitarian · pathname ·  Rohingya ·  Ironically ·  extravagant · SelectedItem ·  eyewitness ·  selectedItem  *(init:  Many ·  fifteen ·  slid ·  eighteen ·  blind)*
- `key S_z`: pathname · ulton ·  RaisedButton · ideographic · #######\n · IBAction ·  baise · marshaller  *(init:  Many ·  slid · rieved ·  testified ·  fifteen)*
- `key R`:    · overe ·  outr ·  (; · quin ·  (*. · OUS · 任  *(init: lobal ·  organis · organisation · gli · ".\n)*
- `key R_z`:    ·  outr ·  (; · 任 · overe ·  (*. ·  ( · quin  *(init: )))\n · "All ·  Bishop · "T · "D)*
- `query S`: okay · just ·  intention ·  kinda ·  weird ·  stupid ·  basically ·  astonishing  *(init:  te ·  Te ·  Nit ·  TN ·  Tennessee)*
- `query S_z`: just · okay · why · whether ·  JUST ·  continual ·  intention ·  needless  *(init:  te ·  Die · .tx · mt ·  mt)*
- `query R`: stant · ously · -long ·  mort · ced · verted ·  sure · ely  *(init: -exc · ening ·  into · _into · lobal)*
- `query R_z`: stant · -long ·  mort · ously · -p · -most · -con · -T  *(init:  within · -exc · ening ·  PEN ·  inside)*

**Top keys:**

- While it's true that both the starting rotation and⟪ bullpen⟫ have struggled
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
-  come to talk about the passive generation of income through⟪ cryptocurrencies⟫, and
- 3⏎⏎Gandhi, the patron saint of⟪ misogyn⟫ists⏎⏎
-  any better anytime soon.⏎⏎Vesa is a good⟪ goalie⟫ and he
- ⏎Noble Eightfold Path⏎The Five Pre⟪cepts⟫⏎N
-  been struck usually by striking an object such as a⟪ windshield⟫ or the
-  The location is conducive to crime, due to its⟪ nightlife⟫, hed

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  attentional dysfunctions predict social deficits in⟦ opt⟧  →   cines have how does binary⟪ options⟫ brokers  (0.40, h8)
-  simply to make a better cocktail.⏎⏎C⟦ock⟧  →   the use of egg whites in⟪ cocktail⟫ recipes  (0.41, h8)
-  point to sadness? Look for a prolonged⟦ Saturn⟧  →   sadness? Look for a prolonged⟪ Saturn⟫ transit  (0.99, h8)
-  reposted it below.⏎⏎  • So⟦ya⟧  →  S⟪oya⟫ Iso  (0.50, h8)
- . There's a difference between being kid⟦ tolerant⟧  →  's a difference between being kid⟪ tolerant⟫ and  (1.00, h8)
-  it's like one big, ongoing Out⟦lander⟧  →   like one big, ongoing Out⟪lander⟫ movie  (1.00, h8)

#### L4 kv4 c86 (head h8) — work 0.023, rate 0.536 | cos(k, init)=0.09, cos(q, init)=0.35, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably ·  anywhere · -ish ·  largely ·  badass ·  awesome ·  vaguely ·  incredibly  *(init: ngoing ·  published · -progress · Minutes ·  dood)*
- `key S_z`:  simplement · -ish · -license ·  seulement · bbox ·  overshadow ·  backers ·  badass  *(init: ngoing ·  under ·  proceedings ·  dood ·  rounding)*
- `key R`:  —\n\n · gether · .so · thought · ???\n\n · ansa ·  Uncategorized · ourt  *(init: ling · double ·  too ·  again · apest)*
- `key R_z`: thought · ???\n\n · _ns · sx ·  Restoration · .so · ,\n\n\n\n · ►  *(init:  too ·  again · ling · double · Double)*
- `query S`:  supposedly ·  hopefully ·  sparkle ·  kinda ·  presumably ·  arguably ·  meaningless ·  seemingly  *(init:  manuscript ·  pioneer ·  pioneers ·  manuscripts ·  magnificent)*
- `query S_z`:  supposedly ·  vaguely ·  portraying ·  sparkle ·  depicting ·  seemingly ·  kinda ·  envisioned  *(init:  manuscript ·  pages ·  pioneers ·  craftsmanship · noise)*
- `query R`:  upon ·  gal ·  which ·  neighborhood ·  bearing · -like ·  wherein ·  like  *(init:  Prairie ·  systems ·  together · ru · feeds)*
- `query R_z`:  upon ·  gal ·  which ·  like · Upon ·  bearing ·  wherein · -like  *(init:  Athens ·  systems ·  Prairie ·  together ·  compilation)*

**Top keys:**

-  value for tax or succession planning or an estate freeze⟪.⏎⏎⟫Determining
-  engaging young couple, who happen to have intellectual disabilities⟪.⏎⏎⟫Gabri
-  to play⏎⏎5669463776_afe945⟪920⟫c_b
-  Migration', as I don't see how PHP fits⟪ into⟫ the equation
-  and that they were forced into overhyping him⟪.⏎⏎⟫(Ser
-  thrive due to the abundant supply of cheap timber paired⟪ with⟫ relatively cheap
-  modifications, elimination of non-functional proteins etc⟪..⟫ Dist
-  and told them to admire the "beautiful black bodies⟪."⏎⏎⟫Yeah,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  ally in the region, under the pretext⟦ of⟧  →   the region, under the pretext⟪ of⟫ humanitarian  (0.96, h8)
-  means by which totalitarian regimes control their populace⟦.⏎⏎⟧  →   which totalitarian regimes control their populace⟪.⏎⏎⟫To  (0.98, h8)
-  from the proteostasis failure. ⟦⏎⏎⟧  →   proteostasis failure. ⟪⏎⏎⟫My  (0.99, h8)
-  couple, who happen to have intellectual disabilities⟦.⏎⏎⟧  →   who happen to have intellectual disabilities⟪.⏎⏎⟫Gab  (1.00, h8)
-  tax or succession planning or an estate freeze⟦.⏎⏎⟧  →   succession planning or an estate freeze⟪.⏎⏎⟫Determin  (0.99, h8)
-  is a supplier component and body the fire⟦.⟧  →   supplier component and body the fire⟪.⟫ However  (1.00, h8)

#### L4 kv4 c46 (head h9) — work 0.023, rate 0.437 | cos(k, init)=0.19, cos(q, init)=0.50, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  eds ·  Bam ·  Sec · (opt · -prop ·  CR ·  vm ·  Ac  *(init: (T · (W ·  T · -N ·  N)*
- `key S_z`: (opt · Third ·  Sec · _const · tbody ·  Imp · _cal · Const  *(init:  T ·  N ·  S ·  W ·  P)*
- `key R`: board · boards · -board · eter ·  board · ge · et · ember  *(init: ALLY · eph · jal · anned · sn)*
- `key R_z`: -board ·  board · ge · stant · boards ·  boards · board · em  *(init: anned · sn · eph · ALLY ·  가)*
- `query S`:  continual ·  staunch · ´s ·  murky ·  bleak ·  angst ·  queer ·  vicious  *(init:  dragon ·  MD ·  IR · （ ·  Ez)*
- `query S_z`: ´s ·  continual ·  staunch ·  vicious ·  queer ·  stray ·  frail ·  cleanly  *(init:  XB · VG ·  Gl · _{ ·  IR)*
- `query R`:  and · \n\n ·  with · ...\n\n · , · \n ·  where · ...  *(init: 12 · ana · ended ·  Ya · uest)*
- `query R_z`:  and ·  with · \n\n · , ·  for · -h ·  that ·  by  *(init: 21 · 12 ·  rolled ·  embedding · .G)*

**Top keys:**

-  Albany, SUNY⏎Site Menu ▼⏎⏎⟪Cr⟫imes Against
-  / November 2009⏎⏎Expelled from its⟪ M⟫anta military
- -Nine Medical Causes of “Schizophrenia”⏎⏎⟪Ex⟫cerpted
-  The mentioning of the command sends shivers down their⟪ sp⟫ines.
-  trash, rubbish, refuse and hockey excrement.⏎⏎⟪Le⟫afl
- ony structures causing injury.⏎⏎Types of head injuries:⏎⏎⟪Cont⟫usion or
- , however, can cause serious complexes in males.⏎⏎⟪de⟫ca cycle
-  7803⏎    5020 Bergen⏎⏎⟪pro⟫teome

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.85, h9)
-  resolving power of conventional methods such as pul⟦sed⟧  →  ⟪⏎⏎⟫Volume  (0.57, h9)
-  al and social consequences. CHAPTER 20⟦ EM⟧  →  ⟪Gain⟫ up  (0.72, h9)
-  FSH (Follicle-st⟦im⟧  →  ⟪S⟫oya  (0.53, h9)
-  as visual memory, copying, drawing and⟦ rhythm⟧  →  ⟪Brain⟫ Injury  (0.68, h9)
- :⏎⏎A body of government employees trained in⟦ methods⟧  →  ⟪Why⟫ “  (0.64, h9)

#### L4 kv4 c98 (head h8) — work 0.017, rate 0.467 | cos(k, init)=0.25, cos(q, init)=0.37, cos(k, q)=+0.48

**Lens reads (trained; init in parentheses):**

- `key S`: Perhaps ·  Perhaps · .We · .They ·  huge ·  WE · .There · Much  *(init: .There · There · Entre · ENER · Tem)*
- `key S_z`: .They ·  estamos · .There ·  inve · .She · .We ·  Weiss · Quite  *(init: .There · There · Entre ·  There ·  Themes)*
- `key R`: pecific ·  rushes · IG · OTS ·  specifically · IOS · iska · ISA  *(init:  downside · con · ides · -Ch ·  PY)*
- `key R_z`:  rushes · IG ·  rush · pecific ·  specifically ·  ell ·  Pis · _RSA  *(init:  PY · -Ch ·  downside · con ·  imperfect)*
- `query S`:  ost ·  pier ·  Perhaps ·  portrays ·  ow · Perhaps ·  Pres ·  OW  *(init: ,T · Th ·  Т · /T · \tT)*
- `query S_z`: ow · row ·  ost ·  pier · unt · Unt · pe ·  ow  *(init: T ·  T ·  Т · ,T · .T)*
- `query R`: ea · soever · ev ·  \u200b\u200b · eva · oe · ada · oot  *(init: eva · orem · ev · reas · zia)*
- `query R_z`: ea ·  Harlem ·  enim ·  Julian ·  Ohio · ada ·  FTP · pecial  *(init: atham · eva ·  conveniently ·  neutrality · IAS)*

**Top keys:**

-  wear my school uniform, and go to school.⏎⏎⟪I⟫ attend my
-  into your house. Immediately you call the police.⏎⏎⟪You⟫’ve been
-  gun analogy. ⏎⏎EA is a shotgun.⟪ They⟫ try to
-  to provide basic military training to high school students.⏎⏎⟪Students⟫ who complete
-  PLACE in our ⏎      nation's schools!" He⟪ then⟫ continued to
-  and score board that showcase local high school teams.⟪ Each⟫ month,
- " is a better term. 1.⏎If⟪ we⟫ include fe
-  technology to increase transparency, efficiency, and collaboration.⟪ We⟫ adopted strategic

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  tiny house would use solar energy.⟦ I⟧  →   would use solar energy.⟪ I⟫ knew  (0.68, h8)
-  increase labor rates as well as costs.⟦ This⟧  →   rates as well as costs.⟪ This⟫ lead  (0.60, h8)
- sons4with him for over sixteen.⟦ They⟧  →  with him for over sixteen.⟪ They⟫ have  (0.98, h8)
-  out of low-paying part-time jobs.⟦ While⟧  →   low-paying part-time jobs.⟪ While⟫ Saskatchewan  (0.98, h8)
-  to those who should be booted.⟦ When⟧  →   who should be booted.⟪ When⟫ Tucker  (0.97, h8)
-  avoiding fruitless investigative efforts (1).⟦ However⟧  →  less investigative efforts (1).⟪ However⟫,  (0.98, h8)

### L4 kv5

#### L4 kv5 c22 (head h11) — work 0.043, rate 0.590 | cos(k, init)=0.23, cos(q, init)=0.27, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  suggestions ·  inventions · .transactions ·  craftsmanship ·  villages ·  argues ·  configuring ·  evolving  *(init:  })\n\n\n · __)\n\n\n · '\n\n\n · ...\n\n\n · …\n\n\n)*
- `key S_z`: .transactions · scopy · shoot ·  apprentice · .instances · lections · .Script · arbon  *(init:  princes · -functional ·  garment · %'\n ·  retailer)*
- `key R`:  and ·  from · , · :\n · :\n\n · : ·  on · -based  *(init: essen · unter ·  specializing · radi · lim)*
- `key R_z`:  from ·  and · , ·  that · -based ·  on ·  when ·  by  *(init: unter · lim ·  specializing · essen ·  anywhere)*
- `query S`:  lingering ·  oddly ·  magically ·  anymore ·  psychologically ·  temporarily ·  objectively ·  radically  *(init: zw ·  Strategies ·  USDA ·  Lifestyle ·  conject)*
- `query S_z`:  propio ·  magically ·  lingering ·  Smithsonian ·  MISSING ·  you ·  psychologically ·  temporarily  *(init: zw ·  unten ·  Cary ·  USDA · .ws)*
- `query R`:  agent ·  person ·  account · olest · emark ·  honor ·  Getty ·  gard  *(init:  business · =false ·  biz · osed ·  Business)*
- `query R_z`:  gard ·  garden ·  refining ·  account · olest ·  person ·  buyer · -selling  *(init:  business ·  businesses · =false ·  aerospace ·  biz)*

**Top keys:**

- Buddhism and psychotherapy⏎⏎Four Noble⟪ Truth⟫s⏎
-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  up on this because this is my 1st⟪ cycle⟫ but from
-  patient gradually progresses toward dementia and paralysis.⏎⏎Pell⟪agra⟫: A
-  to creating and contributing to the narrative about your information⟪ ecosystem⟫.⏎⏎Ask
-  police represent.⏎⏎The people who cry, “Def⟪und⟫ the police
-  Main Page⏎⏎Chapter 5: My First Sort⟪ie⟫⏎⏎We
-  to allow Youtube and users to create customized television-style⟪ channels⟫ of their

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .⏎⏎Pellagra: A disease caused⟦ by⟧  →   dementia and paralysis.⏎⏎Pell⟪agra⟫:  (0.91, h11)
- therapy⏎⏎Four Noble Truths⏎N⟦oble⟧  →   psychotherapy⏎⏎Four Noble Truth⟪s⟫⏎  (0.48, h11)
-  recorded on tape.⏎⏎The only way that⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.55, h11)
- .⏎⏎The objective of a business communicator is⟦ to⟧  →  .⏎⏎The objective of a business⟪ communicator⟫ is  (0.78, h11)
-  There's a difference between being kid tolerant⟦ and⟧  →  's a difference between being kid⟪ tolerant⟫ and  (0.81, h11)
- . These types are classified as epiphy⟦tes⟧  →   These types are classified as ep⟪iphy⟫tes  (0.75, h11)

#### L4 kv5 c1 (head h10) — work 0.025, rate 0.434 | cos(k, init)=0.30, cos(q, init)=0.36, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`: tbody · */\n\n · ！” · ="">\n · >\n\n\n\n · .…\n\n ·  The · '])\n\n  *(init: ,\n\n\n\n ·  Ann · \n  \n ·  Kardashian ·  ann)*
- `key S_z`: tbody · ！” · />.\n\n · ','=',' · ！」 · $")\n · >\n\n\n\n · -->\n\n  *(init:  dej · stash ·  Linkedin ·  crossword · 今)*
- `key R`: kit · ?” · ”? · ITA · ITER ·  wedding · _X · \r\n  *(init:  :( · otope · asn ·  Monaco · otts)*
- `key R_z`:  wedding · _X ·  funeral ·  mill ·  olduğ · .J ·  Cubs · icient  *(init:  :( · Given ·  Autism ·  Monaco ·  Artist)*
- `query S`:  lust ·  hopefully ·  bleak ·  keen ·  bliss ·  blind ·  murky ·  brilliant  *(init:  inspiration ·  lovely · 人 ·  strangers ·  Heavenly)*
- `query S_z`:  lust ·  blind · shoot ·  keen ·  fortunate ·  blindly ·  murky ·  staunch  *(init:  blessed · _people ·  tutti · neath · 人)*
- `query R`:  which ·  that ·  underwater ·  and ·  either ·  killed ·  while ·  the  *(init:  trivia ·  infinity ·  colored ·  living ·  richest)*
- `query R_z`:  that ·  the ·  which ·  underwater ·  killed ·  practically ·  and ·  while  *(init:  trivia ·  infinity ·  help ·  creatures ·  shade)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  we could face if emissions continue to grow unchecked.⏎⏎⟪The⟫ effects of
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  Leaf Logo encrusted across his sternum.⟪ The⟫ microscopic media

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ynamics and control of proteostasis⏎⏎⟦Each⟧  →  ⟪•⟫ E  (0.54, h10)
-  531 530 PART IV HIG⟦HER⟧  →  ⟪Gain⟫ up  (0.57, h10)
-  wiki⏎Add New Page⏎⏎Ad blocker⟦ interference⟧  →  ⟪Arm⟫chair  (0.65, h10)
-  police because we want safety and justice.⟦ This⟧  →  ⟪Why⟫ “  (0.26, h10)
- The Problem of Crimes Against Tourists⏎⏎⟦This⟧  →  ⟪201⟫5  (0.31, h10)
- ⏎A few black feathers landed on top⟦ of⟧  →  ⟪Hell⟫'s  (0.51, h10)

#### L4 kv5 c127 (head h11) — work 0.017, rate 0.411 | cos(k, init)=-0.00, cos(q, init)=-0.02, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · THE ·  THIS · _the ·  THE · (the · \tThe · nThe  *(init: Second · だ · skb ·                 · .We)*
- `key S_z`: \tthe ·  a ·  it ·  an ·  It ·  This · It ·  freshly  *(init: だ ·                 · skb · ция · ccess)*
- `key R`:  latest · atre · etro · oretical ·  ..."\n · gra ·  whole · apro  *(init: oud · aidu ·  subsystem ·  issue · aims)*
- `key R_z`:  latest ·  bare · etro · _SUBJECT · "s · apro · ustomer ·  mid  *(init:  shipment ·  issue · /kg ·  issued ·  KM)*
- `query S`:  understandably ·  desperately ·  hopefully ·  basically ·  heavily ·  maybe ·  desperate · maybe  *(init:  hij · _BUSY ·  readily ·  highways ·  requirement)*
- `query S_z`:  desperately · \tthe ·  heavily ·  basically ·  desperate ·  protr ·  essentially ·  understandably  *(init:  hij · _BUSY ·  Hij ·  Gst · IZED)*
- `query R`:  (\r\n ·  forwards · (cm ·  Food · xff ·  ¦\r\n · idge · ench  *(init: aign · ochen ·  Tickets ·  tickets ·  ticket)*
- `query R_z`: xff ·  (\r\n · (cm · (speed · (x ·  forwards ·  Cyber ·  Thursday  *(init:  PP ·  tickets · ochen ·  ticket ·  Nach)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
-  which nothing, not even light, can escape.⟪ The⟫ theory of
-  dark smoke spreading in the place of clean air.⟪ The⟫ house was
-  for Guillermo’s Furniture Store to thrive due to⟪ the⟫ abundant supply
-  student for their academic and athletic achievements. Additionally,⟪ the⟫ res-

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of ⏎      time. The mentioning of⟦ the⟧  →        time. The mentioning of⟪ the⟫ command  (0.26, h11)
-  November 8, 2014⏎⏎⟦S⟧  →  8, 2014⏎⏎⟪S⟫ister  (0.32, h11)
-  4:32 PM⏎⏎Kick the⟦ l⟧  →  :32 PM⏎⏎Kick the⟪ l⟫out  (0.36, h11)
- 5 6 18 Next⏎"⟦y⟧  →  6 18 Next⏎"⟪y⟫ep  (0.31, h11)
-  or stunned you? Probably you were under⟦ the⟧  →   you? Probably you were under⟪ the⟫ influence  (0.38, h10)
-  that the truly Biblical way to deal with⟦ the⟧  →   truly Biblical way to deal with⟪ the⟫ poor  (0.20, h10)

#### L4 kv5 c43 (head h11) — work 0.014, rate 0.475 | cos(k, init)=0.15, cos(q, init)=0.10, cos(k, q)=+0.00

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe ·  THIS · THE ·  THE · \tA · …the ·  the · \tThe  *(init: [], · [,] ·  studying ·  Battery · .Flags)*
- `key S_z`:  a ·  an · \tA · -a · ?f ·  A · /be · -dem  *(init: [,] · [], · <td · discard · ught)*
- `key R`: etc ·  volta · etro · eter ·  BASIS · LLL · Stored · ether  *(init: führ · omba · ativ ·  Reflect · .only)*
- `key R_z`:  wil ·  Bapt ·  wicked ·  מ · stored · Systems · _vm ·  sinful  *(init:  Legends · führ ·  acids · .only · .dense)*
- `query S`: .'''\n · )'],\n · IMITER · _accounts · '),\n · "},\n · splash · ']],\n  *(init:  Statistics ·  diagon · (fm · dtype · ][-)*
- `query S_z`: splash · IMITER · CID · .calc · .'''\n · =` · ']],\n · _accounts  *(init: dtype ·  diagon · ussia · diag · RESSED)*
- `query R`: uja ·  Doctrine ·  crest · 径 · anges ·  characteristic ·  Lorem · _prim  *(init:  supers · /chart · Hope ·  Dak · hope)*
- `query R_z`:  crest ·  Doctrine · _prim · uja ·  characteristic · .region ·  Crud ·  turkey  *(init:  Dak ·  supers ·  grub ·  Led · /chart)*

**Top keys:**

-  has been struck usually by striking an object such as⟪ a⟫ windshield or
-  all her friends from school!⏎⏎Gettin ready for⟪ the⟫ big party
-  a sufficiently compact mass will deform spacetime to form⟪ a⟫ black hole
- e Miller Google⏎    Look at the center of⟪ the⟫ flowers to
-  to a progression of symptoms due to blockage of⟪ the⟫ saliv
-  instantly appeared embarrassed at the welcome. Dressed in⟪ a⟫ pathan
-  office is in USA. I need to connect to⟪ a⟫ Server there
-  police.⏎⏎You hear a woman screaming in terror at⟪ the⟫ house next

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  secure of all options -- I could be⟦ wrong⟧  →   a third party application, I⟪ think⟫ it  (0.94, h11)
- , you'll find more options.⏎⏎share⟦¦⟧  →   question⏎⏎2 Answers 2⟪⏎⏎⟫I  (0.39, h11)
- 1-2 respectively in those categories in⟦ the⟧  →   the more advanced metrics used for⟪ analyzing⟫ field  (0.21, h11)
-  threatening phone call. You notify the police⟦.⏎⏎⟧  →   scene. You call the police⟪.⏎⏎⟫You  (0.12, h11)
-  speaking, writing, reading and calculating.⟦ The⟧  →   and the left.⏎⏎The left⟪ hemisphere⟫ is  (0.23, h11)
-  clean my house pre and post party,⟦ and⟧  →   my house pre and post party⟪,⟫ and  (0.46, h11)

### L4 kv6

#### L4 kv6 c38 (head h13) — work 0.080, rate 0.522 | cos(k, init)=0.33, cos(q, init)=0.16, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  Hopefully ·  bitch · hopefully ·  firstly ·  GANG ·  dope · _about  *(init:  operate ·  altering ·  circulated ·  foul ·  operates)*
- `key S_z`: @mail · @\n ·              \n · >@ · _about ·  Hopefully · ---------------- ·  ................  *(init:  foul ·  altering ·  ing ·  i ·  circulated)*
- `key R`: \ufeff\n · \\\n ·   \n · UTO ·  \\\r\n ·  ¦\n · स ·  Grass  *(init:  against ·  Mayer · ard · helm ·  alors)*
- `key R_z`: \\\n ·  Ng ·   \n · \ufeff\n ·  Grass · =[\n · ême ·         \n  *(init:  alors ·  Mayer · helm ·  strike · (est)*
- `query S`:  Quickly ·  hopefully ·  hope ·  today ·  finally ·  understandably ·  probably ·  angst  *(init:  emb ·  helping · Organ ·  organ ·  dangerous)*
- `query S_z`:  Quickly ·  Immediately ·  finally ·  already · ´s ·  Thank ·  hope ·  blindly  *(init:  emb ·  pasta · Organ · bringing · -con)*
- `query R`: finity · \n\n · :\n\n · \n · CU · yi · \xa0\n · WWW  *(init: alien · science · agem · .cleaned · order)*
- `query R_z`: CU ·  Cu · finity · \n\n · Review ·  upright · Kim ·  ++\n  *(init: alien · .cleaned · ة ·  meme · science)*

**Top keys:**

- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
-  Volume 1⏎⏎Part-Timing at Evil Organization⟪⏎⟫Author /
-  Abcede, Senior Editor/Tobacco, CSP⟪⏎⏎⟫Jim Fisher
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- elle’ tale of first love is hard to resist⟪⏎⏎⟫Gabri
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •
-  <<⏎⏎Shiritsu Ebisu Chuugaku⟪ –⟫ Go!
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.90, h13)
- 0⏎up to 92%⏎Minimum⟦ deposit⟧  →  ⟪Gain⟫ up  (0.77, h13)
-  do it!' and then it happened".⟦ ⟧  →  ⟪"This⟫ all  (0.72, h13)
-  approach could sell similar products at lower prices⟦.⏎⏎⟧  →  ⟪Gu⟫ill  (0.51, h13)
-  meals. The size and number, as⟦ well⟧  →  ⟪Select⟫ Page  (0.74, h13)
-  balance me out?⏎no reactions⏎⏎comments⟦ (⟧  →  ⟪S⟫oya  (0.70, h13)

#### L4 kv6 c73 (head h13) — work 0.037, rate 0.413 | cos(k, init)=0.09, cos(q, init)=0.32, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · nThe · _the ·  hopefully · InThe · \tThe ·  the ·  arguably  *(init:  the · ...">\n · __))\n · %"),\n · ,),\n)*
- `key S_z`:  it · \tthe · -ce ·  and ·  \u200b\u200b ·  It ·  our · %-  *(init:  the ·  The · the · The ·  THE)*
- `key R`: ember · cus · ARE ·  Ink · "... ·  slightest · "s ·  continu  *(init:  faces · ses ·  beginning · _faces ·  slightest)*
- `key R_z`:  Ink ·  "__ · \t    ·  tan · .${ ·  gray · )))\n ·  "(  *(init:  beginning ·  faces · __, · _faces ·  Ark)*
- `query S`:  hum ·  overwhelmingly ·  murky ·  buzz ·  nearing ·  unsettling ·  compelling ·  lingering  *(init: perhaps ·  nowhere ·  anywhere ·  perhaps ·  wholly)*
- `query S_z`:  hum ·  overwhelmingly ·  prosper ·  coveted ·  fuzz ·  bait ·  unsettling ·  nearing  *(init: perhaps ·  semi · \tthe · 外 ·  pertaining)*
- `query R`: ...] · (s · ...</ · ... · ..."\n\n · </ · ..." · ....  *(init: \n ·  latest · ... ·  we ·  office)*
- `query R_z`: (s · ...] · ...</ · ... · ..... · .... · ..."\n\n · ..."  *(init:  we · \n · ... · ...... · ....)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
-  sun sets behind a smokestack in Kansas City.⏎⏎⟪The⟫ sun sets
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  which nothing, not even light, can escape.⟪ The⟫ theory of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  full display the flaws and the replicas.⟦ The⟧  →   Wilson is a horrible coach.⟪ The⟫ word  (0.40, h12)
-  accuracy or completeness of the information provided by⟦ the⟧  →  , is given in connection with⟪ the⟫ Daily  (0.19, h12)
-  against Gandhi. If yes, I guess⟦ the⟧  →   up. Even then I thought⟪ the⟫ following  (0.23, h12)
- August 3, 2013)⏎⏎⟦The⟧  →  ⏎⏎What's Happening⏎⏎⟪The⟫ Biggest  (0.32, h12)
-  present, and especially an obsessive concern with⟦ the⟧  →   with past, conceptualization about⟪ the⟫ present  (0.45, h12)
-  that grow in a range of habitats.⟦ The⟧  →   Liliaceae family.⟪ The⟫ orch  (0.43, h12)

#### L4 kv6 c53 (head h12) — work 0.035, rate 0.512 | cos(k, init)=0.13, cos(q, init)=0.57, cos(k, q)=+0.78

**Lens reads (trained; init in parentheses):**

- `key S`:  sustained ·  sustain ·  sustaining ·  outcome ·  influences ·  overlooked ·  overwhelming ·  makeup  *(init: (""), · romo · Reports · ']], · :"))*
- `key S_z`: arrison ·  sustained ·  makeup · hold · bound · Outcome · -mort ·  liner  *(init:  Commerce · Reports · php · ]',\n · (""),)*
- `key R`: acies · aravel · upt ·  Christie · vang · reater · acey ·  recess  *(init: x · Node · gba · esda ·  Beit)*
- `key R_z`: acies ·  Christie · -blocking ·  recess · ень · .Ag · aravel ·  ag  *(init: Node · .Threading · x · esda ·  Luxembourg)*
- `query S`:  largely ·  understandably ·  widely ·  vastly ·  seemingly ·  arguably ·  troubling ·  endlessly  *(init:  widely ·  mainly ·  pioneering ·  pioneer ·  immigrants)*
- `query S_z`:  garner ·  largely ·  widely ·  seemingly ·  understandably ·  convinc ·  vastly ·  purposely  *(init:  widely · igrants ·  immigrants ·  pastors ·  richest)*
- `query R`: ingly · isse · atel ·  ag · -inv · kip · isp ·  mr  *(init: ereo ·  \n ·  organised ·  pel · yen)*
- `query R_z`:  ag · ,\\\n · -inv ·  itr ·  mag ·  CV ·  mr · cv  *(init:  pel ·         \n ·                   \n · ereo ·                  \n)*

**Top keys:**

-  thrive due to the abundant supply of cheap timber paired⟪ with⟫ relatively cheap
-  misogynists⏎⏎This article, written curiously in⟪ a⟫ cynical street
-  to take military training course⏎⏎With the enthusiastic support⟪ of⟫ the Saskatchewan
-  Migration', as I don't see how PHP fits⟪ into⟫ the equation
-  other close ally in the region, under the pretext⟪ of⟫ humanitarian operations
-  were to ever learn about it, it would be⟪ chaos⟫.⏎     
-  Chuck E. Cheese's is more of a special⟪ occasion⟫ thing,"
-  - Alzheimer’s disease and Parkinson’s disease - stem⟪ from⟫ the prote

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  ally in the region, under the pretext⟦ of⟧  →   the region, under the pretext⟪ of⟫ humanitarian  (0.70, h12)
- ekro though, who finds a purpose⟦ in⟧  →   though, who finds a purpose⟪ in⟫ it  (0.66, h12)
- .[1] Samatha is a subset⟦ of⟧  →  ] Samatha is a subset⟪ of⟫ the  (0.73, h12)
-  to the abundant supply of cheap timber paired⟦ with⟧  →   abundant supply of cheap timber paired⟪ with⟫ relatively  (0.80, h12)
-  deterioration occurs and the person may be believed⟦ to⟧  →   and the person may be believed⟪ to⟫ have  (0.81, h12)
- . Cheese's is more of a special⟦ occasion⟧  →  's is more of a special⟪ occasion⟫ thing  (0.68, h12)

#### L4 kv6 c47 (head h12) — work 0.023, rate 0.505 | cos(k, init)=-0.67, cos(q, init)=0.54, cos(k, q)=+0.56

**Lens reads (trained; init in parentheses):**

- `key S`:  México · ® ·  ($) · .! · !!!!! ·  .... · .Th ·  TM  *(init:  })\n\n\n · "}\n\n · '))\n\n\n · })\n\n\n · )'],\n)*
- `key S_z`:  ($) · .! · .cur · .EX ·  )( ·  .... ·  México · 。（  *(init: "}\n\n · }"\n\n · __)\n\n ·  })\n\n\n · ?\n\n)*
- `key R`:  EXPRESS · áo · ziel ·  permalink · aters · ARS · phys · str  *(init: rier ·  passed · ]¦[ · ressing · )][)*
- `key R_z`: chool ·  Niet ·  φ · pedia ·  COM · ziel ·  latin ·  pens  *(init:  passed · rier · ressing ·  off · )][)*
- `query S`:  })\n\n\n · ))))\n\n · })\r\n\r\n · ])\r\n\r\n · )))\n\n · })\n\n\n · ))\r\n\r\n ·  )\r\n\r\n  *(init:  })\n\n\n · "}\n\n · })\n\n\n · ']))\n\n · ()))\n\n)*
- `query S_z`: .parametrize · ()")\n · ={} · ))))\n\n ·  )\r\n\r\n · )))\n\n ·  ^= · ANTE  *(init: ANTE · ูล · ?\n\n · "}\n\n ·  })\n\n\n)*
- `query R`: ид · inha · isors · ',)\n ·  pri · /OR · imum ·  Aires  *(init: ajar ·  Aires · ihn ·  pri · asley)*
- `query R_z`: ид · isors ·  pri ·  Vid ·  wr ·  Sevilla · ',)\n ·  Dalton  *(init:  pri · ajar · _timer · ihn · asley)*

**Top keys:**

- The Five Precepts⏎Nirvāna⟪ ·⟫ Three Jew
-  yet. Eventually I just gave up.⏎⏎Playing games⟪!⏎⏎⟫Finally party
- 1 or 2. Being broke is no joke⟪ haha⟫⏎6
- 567 624 719 852 1023⟪?⏎⏎⏎⏎⟫⏎⏎⏎How
-  I've reposted it below.⏎⏎  • So⟪ya⟫ Isofl
-  complex assembles in a cell.⏎⏎MOL222⟪ ⟫Experimental Molecular
-  enjoyed LET when he was five. But our sources⟪ ⏎⟫      could
-  The condition in which things are happening or being done⟪.⏎⏎⏎⟫If we

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- inizing hormone) Which are both necessary⟦ to⟧  →   hormone) Which are both necessary⟪ to⟫ release  (0.69, h12)
-   Listening to this though fits Rock so⟦ well⟧  →   to this though fits Rock so⟪ well⟫ because  (0.64, h12)
- . What book character do you most identify⟦ with⟧  →   book character do you most identify⟪ with⟫?⏎  (0.57, h12)
-  a wood screw could go into and stay⟦ put⟧  →   screw could go into and stay⟪ put⟫.⏎⏎  (0.67, h12)
-  mass you have the more calories your body⟦ needs⟧  →   have the more calories your body⟪ needs⟫ even  (0.65, h12)
-  an average adult diet of 8,⟦700⟧  →   adult diet of 8,⟪700⟫ kil  (0.74, h12)

### L4 kv7

#### L4 kv7 c107 (head h14) — work 0.052, rate 0.484 | cos(k, init)=0.30, cos(q, init)=0.72, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`:  Okay ·  pioneer · ===========\n ·  originates ·  disappears ·  Generates ·  reside ·  nutshell  *(init: ]'). · ')]\n · ").\n · )).\n · '))\n)*
- `key S_z`: ===========\n ·  Generates · Turning ·  Turning ·  swell ·  votre · .When ·  Disconnect  *(init: tbody · ]'). · '). ·  ==== · ’.)*
- `key R`:  said ·  saturated ·  TAS ·  says · strap ·  People · , ·  where  *(init: installer · #. ·  fierc ·  selves ·  dawn)*
- `key R_z`: , ·  says ·  where ·  said ·  FULL ·  People ·  advent ·  people  *(init: installer ·  dawn ·  fierc ·  virtually ·  Dist)*
- `query S`:  Patch · ´s ·  patch ·  soak ·  hopefully ·  sincerely ·  inj ·  oss  *(init:  lately ·  Short ·  Earlier ·  arguably ·  recently)*
- `query S_z`: ´s ·  Patch ·  soak ·  votre ·  haben ·  muito · icl ·  기  *(init:  \xad · ──────── · left · &nbsp ·  Earlier)*
- `query R`: ue ·  terms · tractor · -box ·  really · tracted ·  Terms ·  butt  *(init: \xa0 · thus · \n\n · : ·  thus)*
- `query R_z`:  butt ·  Ba ·  What ·  ba ·  vraiment · -box · amination ·  terms  *(init: \n\n · thus · : ·  quarters ·  further)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
- hi ("concentration") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan term
-  new questions for your nominees.⏎So here goes!⏎⏎⟪The⟫ Book Travel
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 13(3), 520.⏎⏎To⟦ the⟧  →  ⟪⏎⏎⟫Volume  (0.62, h15)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.71, h14)
- , I mean thank you, Indian Idol⟦!⏎⏎⏎⟧  →   mean thank you, Indian Idol⟪!⏎⏎⏎⟫m  (0.48, h15)
-  Component/s: None⏎    • Labels⟦:⏎⏎⏎⟧  →  Uploaded⟪ image⟫ for  (0.34, h15)
- ? Would soy balance me out?⏎no⟦ reactions⟧  →  ⟪S⟫oya  (0.56, h14)
-  to find the real problems affecting the Dodgers⟦.⏎⏎⟧  →  ⟪What⟫'s  (0.42, h14)

#### L4 kv7 c117 (head h14) — work 0.017, rate 0.451 | cos(k, init)=0.58, cos(q, init)=0.83, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`:  therefore ·  understandably · !". ·  '). ·  ensued · ]). ·  very · !).  *(init: cite · DataType ·  attacked ·  emotions ·  exclaimed)*
- `key S_z`:  '). · ).</ · ]). · `). · !". · "). · ]]. · ”.  *(init: cite · !</ · .</ · DataType · .fromString)*
- `key R`: NAL · iani · 。\n\n · onto · reas · apro · ич ·  Submitted  *(init: lator · :\n\n · .\n\n ·  About · inem)*
- `key R_z`: 。\n\n · NAL · /.\n\n ·  reconsider · odafone · ич ·  saline ·  SATA  *(init: .\n\n · :\n\n ·  About · "),\n\n · lator)*
- `query S`: “. · .". · %). · ")). · ')). · !". · )]. · '].  *(init: “. · %). · .". · ]'). ·  {}'.)*
- `query S_z`: “. · %. · ”. · %). · """. · .". · ']. · ".  *(init: ”. · “. · %). · `). · %.)*
- `query R`: \xa0 ·  :\n\n · xit · \xa0\xa0\xa0 · \xa0\xa0 · :\n\n ·  However ·  🙂\n\n  *(init: :\n\n · \xa0 ·  :\n\n · \xa0\xa0 · \xa0\xa0\xa0)*
- `query R_z`:  However ·  ""\n\n ·  Nicolas · .cbo ·  🙂\n\n · \ufeff\n\n · {\n\n ·  Though  *(init: :\n\n ·  However · ：\n\n ·  "." · \ufeff\n\n)*

**Top keys:**

-  not worth it, simply to make a better cocktail⟪.⏎⏎⟫Cock
-  symptoms of stones, will vary from individual to individual⟪.⏎⏎⟫The block
-  to disagree,' settling their differences as friends and allies⟪.⏎⏎⟫    At
-  to discuss their response to this threat to their security⟪.⏎⏎⟫Military changes
-  I thought the following claim sounds bit out of character⟪.⏎⏎⟫The Gandhi
-  this radiation for black holes of stellar mass or greater⟪.⏎⟫Objects whose
-  chase their dreams as they chase their own. ⟪⏎⏎⟫Recently,
- -tech manufacturing approach could sell similar products at lower prices⟪.⏎⏎⟫In addition

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to increase labor rates as well as costs⟦.⟧  →   sell similar products at lower prices⟪.⏎⏎⟫In  (0.54, h14)
-  further withdrawal headache develops, and so on⟦.⟧  →   coffee - a caffeine withdrawal headache⟪.⏎⟫You  (0.50, h14)
-  lithotripsy before endoscopic removal⟦.⟧  →   are used through the working channels⟪.⏎⏎⟫Small  (0.17, h14)
- ,000 eggs has the salmonella bacteria⟦.⟧  →   simply to make a better cocktail⟪.⏎⏎⟫C  (0.45, h14)
- , a position he has no business playing⟦.⟧  →  , whose range continues to decline⟪.⏎⏎⟫R  (0.47, h14)
-  practical arrangements in both military and civilian fields⟦.⟧  →  -Israel Peace Treaty (1979⟪).⏎⏎⟫     (0.14, h14)

#### L4 kv7 c36 (head h15) — work 0.016, rate 0.417 | cos(k, init)=0.33, cos(q, init)=0.67, cos(k, q)=+0.49

**Lens reads (trained; init in parentheses):**

- `key S`: Editor · Rub · featured · Featured ·  rss ·  podcast · Fill · badge  *(init: -url · ictured · Watch · (Photo · {:)*
- `key S_z`: Fill · Featured ·  rss · embros · Rub · RunLoop · -logo · Editor  *(init: ictured · -url · _-_ · {: · (This)*
- `key R`: atus · atte ·  bele · iterator · anine · zza · atism · oru  *(init: quette ·  Getty · .ly · ub · opic)*
- `key R_z`: iterator ·  nl ·  bele · _bindings · atus · .blue ·  bounced · atism  *(init: quette ·  Getty · 403 ·  orange · 253)*
- `query S`:  !\n · ,...\n · !\r\n ·  --\n · !'\n · ..\n · ***\n · Learn  *(init:  !\n · !\r\n · ~\n · :)\n · ,...\n)*
- `query S_z`: ...\n · !\r\n · ,...\n ·  !\n ·  --\n ·  #\n · 글 · …\n  *(init:  +\n ·  '\n ·  --\n ·  !\n · )(\n)*
- `query R`: opa · Topic · stra · .: ·  brighter ·  Logo ·  Topic · Else  *(init:  #: · N · .svg ·  ¦ · \tN)*
- `query R_z`: .: ·  Logo · productName · (Op ·  brighter · Topic · CustomAttributes · _articles  *(init:  >\n\n · .N · N ·  Logo · .PNG)*

**Top keys:**

- Filed under: Shiritsu Ebisu Chuugaku⟪ —⟫ solarblade
- The Fiery Cross Reviews⏎⏎  • Tatiana⟪⏎⟫    
- , 2013) - News -⏎Switch Lights⟪⏎⏎⟫The lights
-  Things People Don't Get⏎⏎By William Peacock⟪,⟫ Esq
- ite this article as:"Communication and Individual Perception,"⟪ in⟫ The Business
- ?⏎⏎Five things business owners need to know about valuation⟪⏎⏎⟫Read time
- iming at Evil Organization⏎Author / Cherubim⟪⏎⟫Translated by
-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- improve this question⏎⏎9 Answers ⟦9⟧  →   this question⏎⏎9 Answers ⟪9⟫⏎⏎  (0.64, h15)
-  you need, at what frequency.⏎⏎share⟦¦⟧  →  Other suggestions?⏎⏎share¦im⟪prove⟫ this  (0.33, h15)
- , you'll find more options.⏎⏎share⟦¦⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (0.34, h15)
-  thank you, Indian Idol!⏎⏎⏎megan⟦ said⟧  →  , Indian Idol!⏎⏎⏎megan⟪ said⟫...⏎⏎  (0.43, h15)
- 19, 2013⏎⏎Filed under⟦:⟧  →  , 2013⏎⏎Filed⟪ under⟫:  (0.38, h15)
- 2013) - News -⏎Switch Lights⟦⏎⏎⟧  →  ) - News -⏎Switch Lights⟪⏎⏎⟫The  (0.51, h14)

#### L4 kv7 c40 (head h14) — work 0.016, rate 0.494 | cos(k, init)=0.42, cos(q, init)=0.78, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`: ]))\r\n · )))) · ])) · We · .")]\n · >". · ')) · ')]  *(init: 356 · 试 ·  För · Vu · vrier)*
- `key S_z`: .")]\n · )))) · ]))\r\n · >". · ')) · ')] · ')} · orious  *(init: 试 ·  För · 356 ·  Bek ·  Perr)*
- `key R`: ered ·  hooked · UED · ». · [out ·  young · PACE · .Maybe  *(init:  power ·  Power ·  POWER · powered · bidden)*
- `key R_z`: ered · .Maybe ·  hooked ·  asks ·  offering ·  more · give ·  quite  *(init:  power · powered ·  bucks ·  money ·  Tub)*
- `query S`:  basically ·  maybe ·  Basically ·  scared ·  essentially ·  perhaps ·  ec ·  etc  *(init: >";\n\n · ']);\n\n · ));\n\n · .")\n\n · ];\n\n)*
- `query S_z`:  hvordan ·  basically ·  được ·  "") · ") · ++) ·  ents ·  können  *(init: ",\n\n · >";\n\n · ];\n\n · >"; · …)\n\n)*
- `query R`: RES ·  both ·  various ·  when ·  vary ·  where ·  besides ·  dedicated  *(init:  either ·  aside · cbc ·  when ·  depending)*
- `query R_z`:  give ·  make ·  vary ·  besides ·  differentiate · RES ·  when ·  various  *(init:  depending ·  vary ·  when ·  either ·  alleviate)*

**Top keys:**

-  rolls out every time it covers a Hockey Canada team⟪?⟫ Believe it
-  first started building stores in St. Louis and Atlanta⟪.⟫ The markets
-  800 plus 600 ‘civilian’ contractors⟪.⟫ The Pal
- true to his Jain philosophy of inwardly directed violence⟪).⏎⏎⟫Unfortunately,
-  specificity, thereby avoiding fruitless investigative efforts (1⟪).⟫ However,
-  typically carry large sums of money and other valuables⟪.⟫ Second,
-  film’s flaws is actually how good-hearted everyone is⟪.⟫ Claire’s
-  the role modern communication plays in the spread of propaganda⟪.⟫ But first

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of money and other valuables. Second⟦,⟧  →  , tourists are lucrative targets,⟪ since⟫ they  (0.20, h14)
- . Similarly, in September 2019⟦,⟧  →   of the Marriot hotels exposed⟪.⟫ As  (0.41, h15)
-  Johnson administration in the late 1960⟦s⟧  →  al Abdel Nasser's policies⟪.⟫ During  (0.39, h15)
-  English Language⏎⏎Who really is in favor⟦ of⟧  →   confront crime and lawless behavior⟪?⟫ Definition  (0.83, h15)
-  thereby improving resolving power (2). Third⟦,⟧  →   resolving power (2). Third⟪,⟫ even  (0.13, h14)
-  about Manny Ramirez's fielding issues,⟦ but⟧  →   all know about his health issues⟪.⟫ While  (0.49, h15)

### L9 kv0

#### L9 kv0 c92 (head h0) — work 0.166, rate 0.479 | cos(k, init)=0.23, cos(q, init)=0.40, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  ;)\n\n ·  🙂\n\n ·  :)\n\n ·  ).\n\n ·  :)\n · _;\n\n ·  😉\n\n · @\n\n  *(init:  meticulously ·  proliferation ·  longitudinal ·  unanimous ·  tirelessly)*
- `key S_z`: ."""\n ·  ================================================= ·  );\n ·  !=\n ·  ================================= · .";\n · _;\n\n · ."""\n\n  *(init:  kinase ·  tqdm ·  whisk ·  seismic ·  longitudinal)*
- `key R`:  affili ·  afford · fish ·  sorted ·  analytic · snippet · ph · ¦(  *(init: monic · \xa0 · hap ·  hence ·  :\n\n\n\n)*
- `key R_z`:  affili ·  Café ·  Slam ·  afford ·  analytic · con ·  sorted · ¦[  *(init:  Therefore ·  hence · monic ·  Hence ·  :\n\n\n\n)*
- `query S`:  hopefully ·  abound ·  freaking ·  largely ·  squarely ·  understandably ·  somehow ·  vastly  *(init:  abound ·  understandably ·  blockbuster ·  onslaught ·  notoriously)*
- `query S_z`:  squarely ·  abound ·  somehow ·  whim ·  freaking ·  shimmer ·  hopefully ·  sheer  *(init:  Shutterstock ·  brilliance ·  overshadow ·  plateau ·  abound)*
- `query R`:  *** ·  only ·  over ·  when ·  [ ·  provided ·  basically ·  Over  *(init: . · .\n\n · :\n\n · itious ·  that)*
- `query R_z`:  *** ·  only ·  provided ·  fully ·  basically ·  when ·  over ·  Over  *(init: . · .\n\n · itious ·  that ·  but)*

**Top keys:**

-  need to convert your energy to use regular appliances⟪⏎⏎⟫Like I
- How a large protein complex assembles in a cell⟪.⏎⏎⟫MOL
-  from school!⏎⏎Gettin ready for the big party⟪!⏎⏎⟫We started
-  response to this threat to their security.⏎⏎Military changes⟪⏎⏎⟫The new
-  starting with ...⏎⏎Does This Mean Free Speech is Dead⟪?⏎⏎⟫Yes,
- ic deviation of his philosophy.⏎⏎⏎anilkurup⟪ said⟫...⏎⏎The
-  important issues regarding molecular profiling as an epidemiologic tool⟪ (⟫1).
-  Volume 1⏎⏎Part-Timing at Evil Organization⟪⏎⟫Author /

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 0⏎up to 92%⏎Minimum⟦ deposit⟧  →  ⟪Gain⟫ up  (0.89, h0)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.96, h0)
-  a security flaw in Facebook’s “View⟦ As⟧  →  ⟪Cy⟫ber  (0.83, h0)
-  dynamics and control of proteost⟦asis⟧  →  ⟪•⟫ E  (0.77, h1)
-  growth⏎⏎Physiologic gynecom⟦ast⟧  →  ⟪G⟫yn  (0.85, h0)
- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.84, h0)

#### L9 kv0 c57 (head h0) — work 0.060, rate 0.425 | cos(k, init)=0.01, cos(q, init)=0.22, cos(k, q)=-0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  mainly ·  radically ·  considerably ·  understandably ·  largely ·  purposely ·  hopefully · \tthe  *(init: ificant ·  parameters ·  parameter ·  monitored ·  duration)*
- `key S_z`:  considerably ·  markedly ·  toujours ·  adalah ·  purposely ·  radically ·  deliberately ·  principally  *(init: ificant · uated · aturing · _detected · .Init)*
- `key R`: \xa0 · ‑ · \xa0\n ·  Horton · por ·  slightest ·  QPainter ·  following  *(init: Active · jah ·  myself ·  Active · aby)*
- `key R_z`:  Horton · ‑ · .opendaylight ·  QPainter · ERVICE ·  RES ·  Tooth · Inspectable  *(init: Active ·  Active ·  werden · (active ·  jag)*
- `query S`:  downright ·  abound ·  lately ·  vastly ·  burgeoning ·  eclectic ·  rampant ·  desperately  *(init:  cycling ·  chatter ·  serene ·  rhythms ·  palp)*
- `query S_z`:  downright ·  predomin ·  whim ·  ephem ·  egreg ·  eclectic ·  horrend ·  bgcolor  *(init:  cycling ·  palp · hythm ·  melanch ·  rhythm)*
- `query R`: ddb · , · wid ·  poss · asha · dec ·  favorite ·  opportunities  *(init: winter ·  further ·  research ·  subs ·  upcoming)*
- `query R_z`: ddb · . · , ·  poss · wid · dec ·  vi ·  opportunities  *(init:  subs · winter ·  winter ·  warming ·  retirement)*

**Top keys:**

- One’s perspective determines how they view the world.⟪ The⟫ speaker or
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  Carey Martell, CEO of the company. "⟪The⟫ biggest problem
-  space so that I could keep the desktop clear.⟪ The⟫ INSE
-  have not come across a song that IS tied to⟪ the⟫ series and
-  take military training course⏎⏎With the enthusiastic support of⟪ the⟫ Saskatchewan government
- ). First, since all living organisms are related,⟪ the⟫ goal of
-  I did more and more research to figure out how⟪ the⟫ different pieces

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  retail, travel, and CPG industries⟦.⏎⏎⟧  →  ⟪Not⟫ So  (0.81, h1)
- ;13(3):520. doi⟦:⟧  →  ⟪⏎⏎⟫Volume  (0.82, h1)
- iffer, Ph.D., M.D.⏎⟦Our⟧  →  ⟪Thursday⟫,  (0.82, h1)
-  accessed July 7, 2020⟦,⏎⏎⟧  →  ⟪Communication⟫ and  (0.74, h1)
- ogenesis in S. cerevisiae.⟦ e⟧  →  ⟪•⟫ E  (0.75, h1)
-  -- 12/26/2012⟦ --⟧  →  ⟪Crow⟫dfunding  (0.81, h1)

#### L9 kv0 c89 (head h1) — work 0.026, rate 0.508 | cos(k, init)=0.25, cos(q, init)=0.30, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`:  sparkle ·  HUGE ·  nicer ·  booze ·  weird ·  guessing ·  crappy ·  hinted  *(init:  ks ·  creams · +'\\ ·  iz ·  vz)*
- `key S_z`: _counters ·  dbName ·  Canucks ·  CHUNK ·  smokers ·  chests ·  getName ·  creo  *(init: +'\\ ·  ks · otland ·  thermo ·  iz)*
- `key R`:  ante ·  but · ieee ·  gaz ·  or ·  Prescott ·  breakout ·  ann  *(init:  alone ·  or ·  and · resp ·  Alone)*
- `key R_z`:  ante · ieee ·  antim ·  gaz · Turkey ·  :-) ·  ann ·  but  *(init:  and ·  alone ·  or · resp ·  AND)*
- `query S`:  freaking ·  kinda ·  pretty ·  mostly ·  sparkle ·  arguably ·  supposedly ·  stuff  *(init:  hopefully ·  traditionally ·  mainly ·  mostly ·  unfortunately)*
- `query S_z`:  soaking ·  frivol ·  soak ·  spanking ·  pretty ·  sparkle ·  lust ·  sill  *(init:  tolerate ·  curtain ·  sometimes ·  inquire · tributes)*
- `query R`: ...\n ·  ...\n ·  something ·  [ · ...\n\n ·  blah ·  whatever ·  off  *(init: vers · ached ·  second ·  Secondly · Second)*
- `query R_z`: ...\n ·  something ·  ...\n ·  [ · ...\n\n · ++++ ·  match ·  blah  *(init: ached ·  fixes · vers ·  Secondly ·  Low)*

**Top keys:**

- , rather than provide power lines and large-scale alternating⟪ current⟫ power production
-  in a way that it can connect to the current⟪ source⟫ Imap
-  good to know at least one person from Napan⟪ee⟫ has,
-  about a gun analogy. ⏎⏎EA is a⟪ shotgun⟫. They
-  function...a cup a day, even bypassing⟪ the⟫ night cap
- inizing hormone) Which are both necessary to release⟪ Healthy⟫ Eggs during
-  but agree don't forward all RDP traffic from⟪ the⟫ outside,
-  thing you take is to be sold up being for⟪ weeks⟫.⏎⏎A

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  described in (2), (3)⟦ or⟧  →   addition to work described in (⟪2⟫),  (0.27, h1)
-  their profile with words like "expert"⟦ and⟧  →   peppers their profile with words like⟪ "⟫expert  (0.43, h1)
- logical indicators from the transits point to⟦ sadness⟧  →   forecast? Can it look happy⟪?⟫ Choose  (0.66, h1)
- 't ENJOY it, but he⟦ WAS⟧  →   maybe he just didn't EN⟪JO⟫Y  (0.33, h1)
-  build 30 in Atlanta and only two⟦ in⟧  →   able to build 30 in⟪ Atlanta⟫ and  (0.53, h1)
- 1 in 3,000) or⟦ slipping⟧  →  1,000), storm-related⟪ (⟫1  (0.58, h1)

#### L9 kv0 c117 (head h1) — work 0.021, rate 0.489 | cos(k, init)=0.04, cos(q, init)=0.37, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`: ,** · و · 공 · ,\\ · ód ·  &# · “, · )">  *(init:  tool ·  tech ·  he · tech ·  Tool)*
- `key S_z`: inand · __', · notated · arton ·  &# · 공 · ,** · roud  *(init: tech · who · ,it ·  he · jr)*
- `key R`: }}\n\n · urf · lian ·  ¦\n\n · :\n\n\n · ertext ·  -\n\n ·  Id  *(init: ’s · ’re ·  himself · inaire · ’S)*
- `key R_z`: }}\n\n ·  ¦\n\n ·  Id · [ID · lian ·  sistema · .setCursor · idding  *(init: ’s ·  STR · ’re · STR · '_)*
- `query S`: """\r\n\r\n · """\n\n · */\n\n · ')\r\n\r\n · """\n\n\n · '))\n\n\n · )]\n\n · ))\r\n\r\n  *(init: ######################################## ·  baseUrl · ######################################################################## · ################################ · ='#)*
- `query S_z`: """\r\n\r\n · */\n\n · """\n\n · ,...\n\n · """\n\n\n · ...\n\n\n\n\n\n · '''\n\n · ".\n\n\n\n  *(init: ################################ · -tab · builtin ·  baseUrl · updated)*
- `query R`: lesi · pite · èle · -error ·  Hello · ’: · ):\\ ·  Him  *(init: —he · oir ·  his · nop · ,.)*
- `query R_z`:  і · -error · )x · lesi · **: · ): · '): · .error  *(init: —he · 。 · ,. · . · —with)*

**Top keys:**

-  questions to help you analyze your local problem. Finally⟪,⟫ it provides
-  Brothers Studios, LLC is pleased to announce the launch⟪ of⟫ their 
-  school student for their academic and athletic achievements. Additionally⟪,⟫ the res
- Photo: Charlie Riedel (AP)⏎⏎New⟪ research⟫ is quant
-  tea is Rs. 1615 and the cost⟪ of⟫ 22
-  differences, thereby improving resolving power (2). Third⟪,⟫ even if
- 's not provable using this specific reference.⏎⏎3⟪)⟫ "No
-  vehicle leaves the scene. You call the police.⏎⏎⟪You⟫ hear a

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and in the case of the Sanskrit⟦,⟧  →   the first syllable, sh⟪i⟫,  (0.36, h1)
-  who played the best; it's about⟦ who⟧  →   is not about who played the⟪ best⟫;  (0.63, h1)
-  many as three generations. These are spaced⟦ every⟧  →   adulthood from early June to early⟪ July⟫.  (0.15, h1)
-  - News -⏎Switch Lights⏎⏎The lights⟦ are⟧  →  ⟪The⟫ Biggest  (0.53, h1)
-  accidental victim, in the wrong place at⟦ the⟧  →   accidental victim, in the wrong⟪ place⟫ at  (0.62, h1)
- I’ve reviewed themes for NARUTO⟦,⟧  →  ’ve reviewed themes for NAR⟪UTO⟫,  (0.79, h1)

### L9 kv1

#### L9 kv1 c22 (head h3) — work 0.055, rate 0.393 | cos(k, init)=0.10, cos(q, init)=0.06, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · …the · (the · —the · ,the · _the · THE · /the  *(init:  nonexistent ·  oneself ·  none · -existent ·  whatsoever)*
- `key S_z`:  teh ·  nella ·  inte ·  existe · ilst · —a ·  øns · InThe  *(init:  nada ·  none · none · OrDefault · exact)*
- `key R`:  slightest ·  following ·  latest ·  same · irs ·  beginning · oretical · yang  *(init: yssey · continent · @mail · akes · crest)*
- `key R_z`: yang · oints · chemes ·  slightest · Akt · .k ·  outset · perm  *(init: continent · . · @mail · yssey · crest)*
- `query S`:  downright ·  abound ·  hopefully ·  arguably ·  freaking ·  hefty ·  looming ·  largely  *(init:  abide ·  prayer ·  scared ·  rumor ·  screwed)*
- `query S_z`:  downright ·  hearty ·  intact ·  hefty ·  abound ·  outright ·  staunch ·  touted  *(init: .bid · .on ·  ordin ·  onMouse ·  raison)*
- `query R`:  [ ·  favorites ·  research ·  features ·  impress ·  worth · Filled ·  w  *(init:  anywhere ·  thereof ·  across ·  anyway ·  alive)*
- `query R_z`:  [ ·  favorites ·  w · ому ·  impress · Filled ·  favored ·  worth  *(init:  anywhere ·  across ·  anyway · None ·  of)*

**Top keys:**

-  I did more and more research to figure out how⟪ the⟫ different pieces
-  and open data, which brought value and purpose to⟪ the⟫ data—
-  Business Management⏎⏎One’s perspective determines how they view⟪ the⟫ world.
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  have not come across a song that IS tied to⟪ the⟫ series and
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ;13(3):520. doi⟦:⟧  →  ⟪⏎⏎⟫Volume  (0.84, h3)
-  search for minor variables like this. –⟦ ⟧  →  ⟪Take⟫ the  (0.80, h3)
- 19, 2013⏎⏎Filed under⟦:⟧  →  ⟪K⟫ur  (0.86, h3)
-  is to Hilary Duff.⏎⏎The⟦ Calgary⟧  →  ⟪Wednesday⟫,  (0.88, h3)
- Schizophrenia”⏎⏎Excerpted from⟦ Nutrition⟧  →  ⟪Thursday⟫,  (0.84, h3)
-  in negotiations at this stage and will probably⟦ choose⟧  →  ⟪﻿⟫Us  (0.87, h3)

#### L9 kv1 c63 (head h3) — work 0.037, rate 0.596 | cos(k, init)=0.28, cos(q, init)=0.12, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  videog ·  weren ·  abound ·  atroc ·  HUGE ·  onstage ·  yeah ·  wellbeing  *(init:  mostly ·  murky ·  oddly ·  amid ·  roam)*
- `key S_z`:  videog ·  Byrne ·  vídeo · ität · ınd ·  Hond ·  hav · srv  *(init:  damit ·  rum ·  refr ·  amid · near)*
- `key R`: ...\n\n\n · Reviewer · kap · ’ · hare ·  themselves ·  which · etermin  *(init: zt · imes ·  met ·  mt ·  ●)*
- `key R_z`: Reviewer ·  Frau · kap · ...\n\n\n · çu · zet ·  sch ·  amis  *(init:  mt · zt · imes · airie ·  ●)*
- `query S`:  arguably ·  presumably ·  largely ·  somewhat ·  ironically ·  supposedly ·  hopefully ·  strangely  *(init:  lingering ·  highlights ·  largely ·  weird ·  mostly)*
- `query S_z`:  presumably ·  oasis ·  hostage ·  ironically ·  fortunately ·  somewhat ·  purposely · rather  *(init:  deserved ·  simplicity ·  lingering ·  suspense ·  worries)*
- `query R`:  provided ·  describes ·  ..."\n · holm ·  phrases ·  given · Nova ·  series  *(init:  — ·  on · , ·  where ·  during)*
- `query R_z`:  describes ·  provided ·  Providing ·  provides · Describe ·  phrases · Provide · Provid  *(init:  — · , · — ·  on ·  where)*

**Top keys:**

- . Finally, it provides a number of measures your⟪ agency⟫ can take
-  50s.⏎Increased behavioral deterioration occurs and the⟪ person⟫ may be
-  an engaging young couple, who happen to have intellectual⟪ disabilities⟫.⏎⏎Gab
-  Probably you were under the influence of a Uranus⟪ transit⟫. When
- ING JAVA Page 1068 1038 Java⟪TM⟫ 2
-  tolerant and kid friendly." Indeed, restaurant operators f⟪nd⟫ing success
-  a tendency to be more prone to develop tension-type⟪ headaches⟫ more easily
- The Gandhi I knew would have said that sexually assaulted⟪ females⟫ should commit

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  than a couple of days at a time⟦.⏎⏎⟧  →   couple of days at a time⟪.⏎⏎⟫On  (0.85, h2)
-  Business Professor, updated September 29,⟦ ⟧  →  ⟪Communication⟫ and  (0.89, h2)
-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  ⟪Ele⟫ven  (0.84, h3)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.92, h3)
-  attackers exploited a security flaw in Facebook’s⟦ “⟧  →  ⟪Cy⟫ber  (0.76, h3)
-  change or adapt, said Ana Viced⟦o⟧  →  ⟪New⟫ Research  (0.80, h3)

#### L9 kv1 c13 (head h2) — work 0.015, rate 0.476 | cos(k, init)=0.28, cos(q, init)=0.66, cos(k, q)=+0.60

**Lens reads (trained; init in parentheses):**

- `key S`:  insight ·  folks ·  rant ·  GDPR ·  blog ·  lately ·  journalism ·  understandably  *(init:  Sax · _PY · NoSuch · Ap · rado)*
- `key S_z`:  Archives · /lists ·  UPDATED · .nz ·  grad · -email ·  journalism ·  GDPR  *(init:  Sax · Memo · _PY ·  Memo · .SO)*
- `key R`: :\n\n · ucs ·  ** · :\n\n\n ·  yourselves ·  Figures · ):\n\n · wares  *(init: PageIndex ·  hopefully · ’ll ·  summaries · hopefully)*
- `key R_z`:  Figures ·  Pacific · !)\n\n ·  anonym · ucs ·  Comic ·  reprint ·  printer  *(init:  summaries ·  hopefully · PageIndex ·  enlightened ·  summary)*
- `query S`:  blog ·  email ·  reading ·  Tech ·  tech ·  reader ·  posted ·  Archives  *(init:  article ·  commentary ·  articles ·  post ·  narrative)*
- `query S_z`:  Archives · /lists ·  reddit · -mail ·  Commentary ·  Reddit ·  email · Reader  *(init: notes · Note ·  Bulletin · >> ·  memo)*
- `query R`: avid · prech ·  pand · pez · caffe ·  Forums · enso · rer  *(init: readcrumbs · andering ·  reader ·  herein ·  pand)*
- `query R_z`: avid · caffe · prech ·  pand · ivel ·  caffe ·  MEDIA ·  gep  *(init: andering ·  Cliff · readcrumbs ·  summaries ·  analyses)*

**Top keys:**

- ⏎⏎The Problem of Crimes Against Tourists⏎⏎This⟪ guide⟫ addresses tourist
-  news everyone, I will have two blog posts this⟪ week⟫! Because
- .⏎⏎The Daily Intake Calculators provided on this⟪ website⟫ have been
-  coming months.⏎⏎CSP Daily News spent some time⟪ with⟫ c-store
- hi, the patron saint of misogynists⏎⏎This⟪ article⟫, written
-  Pfeiffer’s text are sections added by the⟪ editor⟫ to define
- :⏎⏎Please follow me there!⏎⏎Also, my email⟪ address⟫ has changed
- 's responses called out in each section of the⟪ article⟫. I

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  development of the mobile application.⏎⏎More information⟦ can⟧  →   of the mobile application.⏎⏎More⟪ information⟫ can  (0.71, h2)
-  for NARUTO, but I have⟦ not⟧  →   for NARUTO, but⟪ I⟫ have  (0.44, h2)
- improve this answer⏎I upv⟦oted⟧  →   this answer⏎I upv⟪oted⟫ this  (0.52, h2)
-  liability. Click here to read our full⟦ website⟧  →   Intake Calculators or this⟪ website⟫.  (0.39, h2)
-  the context of a short (ish)⟦ blog⟧  →   of a short (ish)⟪ blog⟫ post  (0.41, h2)
- ee has, huh?)⏎⏎While we're⟦ here⟧  →  , huh?)⏎⏎While we're⟪ here⟫,  (0.68, h2)

#### L9 kv1 c96 (head h2) — work 0.013, rate 0.412 | cos(k, init)=0.66, cos(q, init)=0.76, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  researchers ·  nowadays ·  influences ·  researcher ·  Researchers ·  understandably ·  drawings ·  involvement  *(init:  undergraduate ·  influenced ·  incorporation ·  sophistication ·  usefulness)*
- `key S_z`: .,\n · /activity · Dependencies · \xa0\n · ,\n ·  ,\n · erview · `,\n  *(init:  dissatisfaction ·  dependence · employment ·  incorporation ·  undergraduate)*
- `key R`: ALAR · lus · alg · their · —\n\n · nero ·  PLACE · uai  *(init: nero · their · ency · They · listen)*
- `key R_z`:  PLACE · ALAR · —\n\n · .cat ·  strat ·  Kid · lus · .future  *(init: nero · listen ·  Garr · https ·  Hawkins)*
- `query S`: \n \n ·      \r\n ·  HIV ·  Furniture ·  SharePoint ·  boundary ·  furniture ·  driveway  *(init: \n \n ·  watershed ·  upholstery ·  aggregation ·  Structure)*
- `query S_z`:                             \n · Conv · \t\t\t\t\t\t\t\n · 요 · --------------- ·      \r\n ·  Pastor · \n \n  *(init:  watershed · .forEach · .structure ·  ................................ ·  Phrase)*
- `query R`:  impress ·  yourselves · olid ·  Measurements · aggio ·  impressed · _measure · [url  *(init: 11 ·  impress · \xa0 · and ·  And)*
- `query R_z`: If ·  If ·  impress ·  impressed ·  Measurements · _measure · Only · _CHILD  *(init: 11 ·  impress ·  And · And · and)*

**Top keys:**

-  spontaneously within a period only 2-3 years⟪;⏎⏎⟫Gyn
-  These associations increase the effective impact of your message overall⟪.⏎⟫Perspectives
-  stay balanced up there forever. Activity is not enough⟪.⏎⏎⏎⟫Is e
-  the central means by which totalitarian regimes control their populace⟪.⏎⏎⟫To do
-  Sortie⏎⏎We are finally doing something evil-like⟪.⏎⏎⏎⟫It is
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
-  (edit: I failed you, I’m sorry⟪)⏎⟫Short note
-  this radiation for black holes of stellar mass or greater⟪.⏎⟫Objects whose

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the Truman administration's partiality towards Israel⟦.⏎⏎⟧  →   administration's partiality towards Israel⟪.⏎⏎⟫     (0.40, h2)
-  her son and the young woman from developing⟦.⏎⏎⏎⟧  →   and the young woman from developing⟪.⏎⏎⏎⟫One  (0.41, h2)
-  up there forever. Activity is not enough⟦.⏎⏎⏎⟧  →   the action/activity conundrum⟪.⏎⏎⏎⟫1  (0.38, h2)
- , I believe I know what people want⟦."⏎⏎⟧  →  's what we're used to⟪."⏎⏎⟫The  (0.35, h2)
- expecting newbies to trample over⟦.⏎⟧  →   newbies to trample over⟪.⏎⟫      (0.27, h2)
-  necessary to release Healthy Eggs during ovulation⟦.⏎⟧  →   “the natural Clomid,”⟪⏎⟫     (0.40, h2)

### L9 kv2

#### L9 kv2 c65 (head h4) — work 0.377, rate 0.480 | cos(k, init)=0.41, cos(q, init)=0.53, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`:  murky ·  hopefully ·  hefty ·  vastly ·  largely ·  mainly ·  hugely ·  looming  *(init: ’ll ·  Heal · ambient · 'll · dens)*
- `key S_z`:  glamour ·  horrend ·  flurry ·  blanc ·  murky · bdb · expire ·  sevent  *(init:  inve · -wage · undle · dens ·  Heal)*
- `key R`: /ex ·  `[ ·  (` ·  ax ·  Auss ·  et ·  exert · kop  *(init: GLOBALS · bilt ·  clue · chrift · rou)*
- `key R_z`:  ax · /ex ·  py · kop ·  exert · _ax ·  Auss · Official  *(init: GLOBALS ·  clue · bilt ·  Axe ·  denial)*
- `query S`:  vastly ·  freaking ·  radically ·  shimmer ·  abound ·  largely ·  heavily ·  wholly  *(init:  abound ·  freaking ·  largely ·  badass ·  waving)*
- `query S_z`:  frivol ·  trickle ·  shimmer ·  omnip ·  razor ·  ripple ·  tribal ·  pearl  *(init:  expres ·  Andreas · illow ·  Pearce ·  booths)*
- `query R`:  and · , ·  that ·  at ·  onto ·  ba ·  flex · -based  *(init: On · -on · yne ·  our ·  On)*
- `query R_z`:  and · , ·  that ·  at ·  ba ·  flex · -pass · -based  *(init: On · -on ·  SB · IV ·  On)*

**Top keys:**

-  vintage-era hockey. What-the-#@!%⟪#⟫ is prime
- ode throughput impacted becuase of global FSNames⟪ystem⟫ lock⏎⏎⏎⏎
-  the screen.⏎⏎‘Combatant No. 596⟪03⟫, please
-  often <<⏎⏎Shiritsu Ebisu Chuug⟪aku⟫ – Go
-  the family segment are those that appeal to parents fr⟪st⟫ by id
-  phase in US global militarization / FRFI ⟪211⟫ Oct /
-  protein complex assembles in a cell.⏎⏎MOL⟪222⟫ Experimental
-  romanized to shamatha) "calm ab⟪iding⟫," comprises

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  least expensive however less kept up with.⟦ Rec⟧  →  ⟪Home⟫ Ren  (0.90, h4)
- ulating hormone) followed by LH (L⟦ute⟧  →  ⟪S⟫oya  (0.91, h4)
-  compression camouflage and other binding to Nice Breast⟦ R⟧  →  ⟪G⟫yn  (0.94, h4)
-  Lee⏎⏎I’ve reviewed themes for N⟦AR⟧  →  ⟪K⟫ur  (0.95, h4)
-  to implode. Put those two into the⟦ sm⟧  →  ⟪Arm⟫chair  (0.92, h4)
-  average adult diet of 8,700⟦ kil⟧  →  ⟪Learn⟫ About  (0.90, h4)

#### L9 kv2 c120 (head h5) — work 0.043, rate 0.505 | cos(k, init)=0.41, cos(q, init)=0.15, cos(k, q)=-0.01

**Lens reads (trained; init in parentheses):**

- `key S`: ))),\n · )'),\n ·  ),\r\n · )),\r\n · ),\r\n · ])\r\n\r\n · "),\r\n · "}),\n  *(init: ORIES · IBILITY ·                                                           ·                                                             ·  VARIABLE)*
- `key S_z`:  ),\r\n · . · \r\n · \n · \n\n · ")),\n · )),\r\n · ]",\n  *(init: IBILITY ·  INTERRUPTION · LING · ORIES · ATTER)*
- `key R`: idi · apo · eri · ilig ·  Depos · ission ·  Highlands · akit  *(init: thon · oro · .nasa ·  alike · eler)*
- `key R_z`: idi ·  Highlands · apo · ¬ ·  Slim · ilig · ission · =[  *(init:  disap · .nasa · business · aset ·  também)*
- `query S`:  somehow ·  hopefully ·  supposedly ·  basically ·  freaking ·  arguably ·  sadly ·  vastly  *(init: 66 · ;. · …. · ,. ·  🙂)*
- `query S_z`:  somehow ·  Ironically ·  fragile ·  Somehow ·  selfish ·  supposedly ·  intact ·  basically  *(init: ,. · ½ · -. · …. ·  BLOCK)*
- `query R`: \xa0 · , ·  for ·  calling ·  ( ·  at ·  basically ·  probably  *(init:  also ·  Also ·  vice ·  likewise ·  similarly)*
- `query R_z`: \xa0 · , ·  for ·  ( ·  calling ·  at ·  basically ·  pl  *(init:  Also ·  also ·  vice ·  similarly ·  likewise)*

**Top keys:**

-  for ten minutes, I arrive at Departure Ward⟪ ⟫6.⏎⏎
- , hence the similar title.smoke⏎⏎Predator⟪ of⟫ Flame⏎⏎
-  a number of measures your agency can take to address⟪ the⟫ problem and
- especially if birth control was applied). Another common manifestation⟪ of⟫ a transit
- , on the other hand, is a sniper rifle⟪.⟫ The company
- . Along with it was a list of top markets⟪ for⟫ growth that
-  have not come across a song that IS tied to⟪ the⟫ series and
-  represent.⏎⏎The people who cry, “Defund⟪ the⟫ police,”

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Instructions :⏎⏎1. The Test is ⟦1⟧  →  ⟪A⟫pt  (0.89, h5)
-  many local governments, is in the midst⟦ of⟧  →  ⟪The⟫ City  (0.86, h5)
-  Gupta et al. raise important issues regarding⟦ molecular⟧  →  ⟪⏎⏎⟫Volume  (0.80, h5)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.96, h5)
- Why Indian Idol 4 is such a⟦ compelling⟧  →  ⟪Sunday⟫,  (0.87, h5)
- inae.[1] It has a⟦ wings⟧  →  ⟪Act⟫ias  (0.86, h5)

#### L9 kv2 c4 (head h4) — work 0.022, rate 0.493 | cos(k, init)=0.14, cos(q, init)=0.06, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  thinks ·  yeah ·  Afterwards ·  afterwards ·  wanna ·  haha ·  proposes ·  sadly  *(init: ...">\n · %)\n\n · )'],\n · '))\n\n\n · ?>\n\n)*
- `key S_z`:  après · ajas · .after · .POST ·  xpos ·  Params ·  thirds · 923  *(init: herits · ."\' · ?)\n · oir · RECT)*
- `key R`: able · ivable · liest · ably · fully · elle · -exclusive · most  *(init: undi ·  pounds ·  edits ·  Act ·  Rolls)*
- `key R_z`: able · ivable ·  resort · fully · liest · ably · /f ·  bidder  *(init:  pounds ·  edits · "/>\n\n ·  Act ·  editing)*
- `query S`:  thats ·  says ·  Its · says ·  its ·  thinks · Its ·  whats  *(init:  Lose · tenant ·  purchase · 881 ·  Lancaster)*
- `query S_z`:  thats ·  its ·  Its · 's · Its ·  says ·  has ·  theres  *(init:  accession · .GetName ·  Lose · Neill · tenant)*
- `query R`: lander · linger ·  live ·  living · Generation ·  clinically · creenshot ·  Happ  *(init:  deposits ·  Registrar ·  deposit ·  Datum · lei)*
- `query R_z`: lander · linger ·  clinically ·  approximate · ervers · Generation ·  Happ · creenshot  *(init:  DataFrame ·  deposits · Immediately ·  Registrar · _SER)*

**Top keys:**

- Ice cream cone cupcakes were a huge hit!⏎⏎Had⟪ley⟫ had a
- 3?⏎⏎⏎⏎⏎⏎⏎How is my father’s wife’s⟪ grandfather⟫’s only
-  efficacy of such vac- cines have how does⟪ binary⟫ options brokers
-  global FSNamesystem lock. startFile() and⟪ close⟫File()
-  be telling you of the LET command. That's⟪ right⟫... the
-  result that coincides...then use this day as⟪ starting⟫ reference point
-  to participate in talks planned for September.This is the⟪ start⟫ of the
- -meditated slogging. If it connects thats⟪ great⟫, otherwise

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  in a social club. And there is⟦ no⟧  →  7 speech). There is no⟪ right⟫ to  (0.66, h4)
-  vulnerability in a Google+ API. As⟦ a⟧  →   for possible fraudulent transactions as a⟪ fallout⟫ of  (0.59, h4)
-  energy requirements:⏎⏎Example Energy Needs Example Energy⟦ Needs⟧  →   energy requirements:⏎⏎Example Energy Needs⟪ Example⟫ Energy  (0.81, h4)
- , and the better for you to save⟦ as⟧  →  . View at the web as⟪ probably⟫ the  (0.34, h4)
-  that. haha So I would say for⟦ as⟧  →  I've loved reading for as⟪ long⟫ as  (0.87, h4)
-  As a positive note on how to reduce⟦ that⟧  →  .⏎⏎Conscientiously targeting that⟪ belly⟫ fat  (0.48, h4)

#### L9 kv2 c24 (head h4) — work 0.018, rate 0.479 | cos(k, init)=-0.28, cos(q, init)=-0.00, cos(k, q)=-0.02

**Lens reads (trained; init in parentheses):**

- `key S`:  mainly ·  mostly ·  basically ·  quite ·  largely ·  probably ·  perhaps · been  *(init: ']},\n · '))\n\n\n · １０ · ']))\n\n · )]\r\n)*
- `key S_z`: %, · \tand ·  és · <tr ·  sido · eded ·  and · ,and  *(init: Monkey · KHTML · ighbours · ucket · icken)*
- `key R`: \x92 · vey ·  &# · &# · &quot · idget · iland ·  indef  *(init:  their ·  parler ·  they ·  rumored · \']",)*
- `key R_z`: \x0c\n · \x92 · reek · Inspectable ·  пор · _srv · vey ·  indef  *(init:  parler ·  jag ·  rumored · PrimaryKey ·  faut)*
- `query S`:  largely ·  admittedly ·  hopefully ·  supposedly ·  arguably ·  understandably ·  basically ·  presumably  *(init:  databases ·  clustered · 服务器 ·  bigger ·  competitiveness)*
- `query S_z`:  fashioned ·  admittedly ·  supposedly ·  presumably ·  (?) ·  plausible ·  largely · -esque  *(init:  clustered · 服务器 · _customer · _registry ·  collegiate)*
- `query R`: mes ·  Steele · -produced · -looking · HR · HQ · bay · ERIC  *(init:  growth · Their ·  comun · identity · illos)*
- `query R_z`: mes ·  Steele · -produced · HR · -looking · .CG · ERIC ·  Peach  *(init: Repositories ·  leadership · ouncill ·  leaders ·  Intelli)*

**Top keys:**

-  for Guillermo’s Furniture Store to thrive due to⟪ the⟫ abundant supply
-  Sterling's departure from the NBA. The truth is⟪,⟫ it was
-  and causing widespread damages to enterprises. The truth is⟪ that⟫ the nature
- , but being a Mommy does that to you⟪.⟫ Time seems
- Part of the appeal of tiny houses is the fact⟪ that⟫ they can
-  up every now and then in forums.⏎⏎I suppose⟪ the⟫ claim that
-  school student for their academic and athletic achievements. Additionally⟪,⟫ the res
-  real problems affecting the Dodgers.⏎⏎While it's true⟪ that⟫ both the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  2. Very sedentary,⟦ with⟧  →  ⟪Learn⟫ About  (0.82, h4)
-  0 1 4 Each location⟦ features⟧  →  ⟪Restaurant⟫ Development  (0.89, h4)
- : zhi-gnas). According to⟦ Jam⟧  →  ⟪Psych⟫ology  (0.90, h4)
-  first base.⏎⏎That being said, James⟦ L⟧  →  ⟪What⟫'s  (0.74, h4)
-  behavior of squirrel monkeys with frontal lesions is⟦ relevant⟧  →  ⟪Gain⟫ up  (0.86, h4)
-  pollen.⏎⏎⏎    Orchids may grow from⟦ f⟧  →  ⟪The⟫ Difference  (0.77, h4)

### L9 kv3

#### L9 kv3 c89 (head h7) — work 0.071, rate 0.554 | cos(k, init)=0.19, cos(q, init)=0.20, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  nostalg ·  swirling ·  ignor ·  Yug ·  Hubb ·  videog ·  Sinatra ·  wearable  *(init:  blah ·  cocci · blah ·  chicken ·  hubby)*
- `key S_z`:  Hubb ·  gol ·  Turnbull ·  Hond ·  Pony ·  Sinatra ·  entrev · riott  *(init:  cocci ·  blah · .php · blah ·  chicken)*
- `key R`:  and ·  such ·  or ·  themselves ·  that ·  which ·  whose · etermin  *(init: ¦ ·  everybody · oster · pe ·  unf)*
- `key R_z`:  and ·  that ·  such ·  pic ·  before ·  the ·  around ·  or  *(init: neighbors · .neighbors ·  says ·  everybody ·  saying)*
- `query S`:  glorious ·  freaking ·  hopefully ·  badass ·  supposedly ·  understandably ·  beautiful ·  mainly  *(init:  politicians ·  doctors ·  unemployed ·  preaching ·  moms)*
- `query S_z`:  glorious ·  badass ·  disrespectful ·  eclectic ·  supposedly ·  freaking ·  rocked ·  owner  *(init:  unemployed ·  answering ·  Presidential ·  Presidency ·  Uncle)*
- `query R`:  Prince ·  Queen ·  â · opt · poss · Â ·  King ·  impress  *(init:  phrases ·  slogans ·  slogan ·  reassuring ·  ga)*
- `query R_z`: PL · _tags ·  Prince ·  Queen · poss · _live · opt · Â  *(init:  phrases ·  garbage ·  ga ·  phrase ·  slogans)*

**Top keys:**

-  the place of clean air. The house was on⟪ fire⟫!⏎Rec
-  Beijing today March 23 announced plans for retaliatory⟪ tariffs⟫ on $
-  20 minutes respectively. However, there is a⟪ leakage⟫ at the
- land⏎Salivary Stones⏎⏎Salivary⟪ stones⟫ are present
-  pleased to announce the launch of their Indieg⟪ogo⟫ project for
-  Probably you were under the influence of a Uranus⟪ transit⟫. When
-  patient gradually progresses toward dementia and paralysis.⏎⏎Pell⟪agra⟫: A
- . But they are mourning his loss of "free⟪ speech⟫."⏎⏎⏎Yeah

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you this rule: 'The one who⟦ is⟧  →  ⟪Thursday⟫,  (0.72, h7)
-  recognized.⏎⏎Meanwhile, the blockchain is⟦ a⟧  →   most recognized.⏎⏎Meanwhile, the⟪ blockchain⟫   (0.67, h7)
-  a security flaw in Facebook’s “View⟦ As⟧  →  ⟪Cy⟫ber  (0.83, h7)
-  shouldn't take you long: Skylanders⟦:⟧  →  ⟪The⟫ Biggest  (0.61, h7)
-  to a Server there in order to create⟦/change⟧  →  ⟪Take⟫ the  (0.95, h7)
-  read?⏎I'll never read the Lord⟦ of⟧  →  ⟪This⟫ blog  (0.46, h7)

#### L9 kv3 c74 (head h7) — work 0.046, rate 0.388 | cos(k, init)=0.19, cos(q, init)=0.07, cos(k, q)=-0.09

**Lens reads (trained; init in parentheses):**

- `key S`: …the ·  The · \tthe · :The · The · nThe · .The · >The  *(init:  astounding ·  Congratulations ·  arrivals ·  Interestingly ·  correctly)*
- `key S_z`: tbody · .EXIT · :The · .the · nThe · .The ·  The · The  *(init: ipment ·  Congratulations ·  succesfully ·  arrivals ·  arrested)*
- `key R`: oretical ·  following ·  contrary ·  slightest · oria ·  outset ·  aforementioned · alf  *(init:  given ·  captive · ithmetic · given · itus)*
- `key R_z`:  contrary ·  Kent ·  outset · oria · pty · ortal ·  Kashmir · oretical  *(init:  captive · _named · ithmetic ·  given · given)*
- `query S`:  abound ·  largely ·  squarely ·  hopefully ·  hugely ·  freaking ·  vastly ·  rampant  *(init:  loaded ·  transport ·  fleet ·  carrier ·  airports)*
- `query S_z`:  \u200b\u200b ·  squarely ·  нуж ·  worldly ·  abound ·  hearty ·  thwart ·  petty  *(init:  airports · /port · -port ·  carrier ·  loaded)*
- `query R`:  over ·  using ·  live · mina ·  Zh ·  conducting ·  utilizing ·  enhancements  *(init:  navigation ·  kidnapping · orts · boats ·  kidnapped)*
- `query R_z`:  Zh ·  using ·  conducting ·  over ·  live ·  utilizing · \\xf ·  enhancements  *(init:  navigation ·  provisioning ·  kidnapping ·  maneuvers · boats)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  Carey Martell, CEO of the company. "⟪The⟫ biggest problem
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  and open data, which brought value and purpose to⟪ the⟫ data—
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to a Server there in order to create⟦/change⟧  →  ⟪Take⟫ the  (0.95, h7)
- 2. HADOOP-1269⟦⏎⏎⟧  →  ⟪Uploaded⟫ image  (0.92, h7)
-  years, like the time he refused to⟦ rent⟧  →  ⟪Skip⟫ to  (0.76, h7)
- ments feature, a way to recommend connections⟦'⟧  →  ⟪Not⟫ So  (0.81, h7)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.90, h7)
-  I'm aware of:⏎⏎1) "⟦The⟧  →  ⟪Thursday⟫,  (0.87, h7)

#### L9 kv3 c10 (head h7) — work 0.020, rate 0.474 | cos(k, init)=0.28, cos(q, init)=0.69, cos(k, q)=+0.53

**Lens reads (trained; init in parentheses):**

- `key S`:  atoms ·  genes · (numbers ·  smokers ·  Pokemon ·  infants ·  murdering ·  rivers  *(init:  beautiful ·  beauty ·  lovely ·  beautifully ·  Beauty)*
- `key S_z`: .Keys · _station · .getBytes · (numbers · atoms ·  TextField ·                         · (outputs  *(init:  beauty · ouston ·  Beauty ·  divine · blue)*
- `key R`:  etc ·  (' ·  blah · osten · etc ·  nearby ·  ta · ,...\n  *(init:  transl · thon · 造 · (static · ori)*
- `key R_z`:  olduğ ·  occupation ·  ta ·  blah · =e ·  (' · Johnny · ulton  *(init: 造 ·  poets ·  transl · .port ·  embroidered)*
- `query S`:  tunnel · (T ·  transmit ·  tunnels ·  allocating ·  Tunnel ·  murdering · 取  *(init:  flood · .lineTo ·  floods · _longitude · cao)*
- `query S_z`:  tunnel ·  transmit · 取 · _ring ·  hun · alyzed · .double ·  Tunnel  *(init:  flood · .lineTo ·  floods · atoms · ForeColor)*
- `query R`:  refuse ·  '% · ihad ·  Clause · rape ·  \\"% · rest ·  '--  *(init: ysi · imag · arest ·  vegetation ·  God)*
- `query R_z`:  '< ·  '% · 'ils ·  refuse · .ref ·  refused ·  '-- · predicate  *(init:  circum ·  God · imag · God · ysi)*

**Top keys:**

-  column in the center of the flower that holds the⟪ pollen⟫.⏎⏎⏎   
-  the present, and especially an obsessive concern with the⟪ future⟫. This
-  anoxic brain injury is caused by a lack of⟪ oxygen⟫ to the
-  showers and told them to admire the "beautiful black⟪ bodies⟫."⏎⏎Yeah
- .⏎⏎You find that your neighbor’s daughter has been⟪ raped⟫ when she
- 3 litres of sugar solutions containing 4% of⟪ sugar⟫. What
-  attackers exploited a security flaw in Facebook’s “View⟪ As⟫” button
-  lucrative targets, since they typically carry large sums of⟪ money⟫ and other

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ization about the present, and especially an⟦ obsessive⟧  →   thoughts are principally an obsessive concern⟪ with⟫ past  (0.29, h7)
- -stimulating hormone) followed by LH⟦ (⟧  →  Follicle-stim⟪ulating⟫ hormone  (0.22, h7)
-  as visual memory, copying, drawing and⟦ rhythm⟧  →   memory, copying, drawing and⟪ rhythm⟫.⏎⏎  (0.82, h7)
-  the center of the flower that holds the⟦ pollen⟧  →   of the flower that holds the⟪ pollen⟫.⏎⏎⏎  (0.87, h7)
-  and told them to admire the "beautiful⟦ black⟧  →   them to admire the "beautiful⟪ black⟫ bodies  (0.44, h7)
-  to analyze? Tick, compressed, bid⟦/⟧  →   analyze? Tick, compressed,⟪ bid⟫/  (0.77, h7)

#### L9 kv3 c92 (head h7) — work 0.019, rate 0.495 | cos(k, init)=0.16, cos(q, init)=0.64, cos(k, q)=+0.46

**Lens reads (trained; init in parentheses):**

- `key S`:  consultancy ·  GDPR ·  grassroots ·  boutique ·  coaching ·  etiquette ·  retrospective ·  consultant  *(init: STIT · ullo · éné · agini · Ein)*
- `key S_z`: Reviews ·  Assoc ·  Archives · GRA ·  Reviewed · Extensions · gtest · _CUSTOM  *(init: ++++++++++++++++ · echo · 邮箱 · Ein · Spe)*
- `key R`: :\n\n\n ·  clipboard ·  Cases · CEL ·  limp ·  earnest · ^. ·  twee  *(init:  here ·  HERE ·  below ·  herein · yk)*
- `key R_z`: CEL ·  Cases ·  clipboard ·  limp · ^. ·  Comic ·  hiatus ·  horizon  *(init:  here ·  HERE ·  below ·  herein ·  aqui)*
- `query S`: }))\n\n · :])\n · })\n\n · }))\n · ']))\n\n · .]\n\n · ！\n\n · ))\r\n\r\n  *(init:  Blog ·  blog ·  posts · ###\n\n ·  post)*
- `query S_z`: :])\n · ！\n\n · !)\n\n · ]).\n · />.\n · !\n\n · Reviews · !\n  *(init:  artikel ·  posts · OUNCE · oday · posts)*
- `query R`:  Tumblr · elah · vel · athon · ych · velop ·  website ·  bookmark  *(init:  blog ·  Writers ·  Blog ·  bookmark · Anal)*
- `query R_z`:  Tumblr · velop ·  Patreon · ych · vel · elah · -Requested ·  nerd  *(init:  blog ·  Writers · Anal ·  Blog ·  Anal)*

**Top keys:**

- ⏎⏎The Problem of Crimes Against Tourists⏎⏎This⟪ guide⟫ addresses tourist
- 's responses called out in each section of the⟪ article⟫. I
-  nominated for the Sisterhood of the World Bloggers⟪ Award⟫ by ⏎
-  to announce the launch of their Indiegogo⟪ project⟫ for "
-  I will not skip on my promise to continue the⟪ series⟫ on game
- agandsons8Haag and Sons, our⟪ local⟫ seafood supplier
-  c-store development and site-assessment consultant Jim Fisher⟪ of⟫ IMST
- ⏎⏎    So far, the weakest book in the⟪ series⟫. This

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and misleading diagnosis."Disperceptions of⟦ unknown⟧  →  ⟪Thursday⟫,  (0.64, h7)
- ism is an interactive relationship among tourists,⟦ local⟧  →  ⟪201⟫5  (0.51, h7)
- . It is truly the most ridiculous thing⟦ I⟧  →  ulous Thing I’ve He⟪ard⟫⏎⏎  (0.88, h7)
-  mobile application.⏎⏎More information can be found⟦ at⟧  →  ell Brothers Studios' Indieg⟪ogo⟫ project  (0.09, h7)
- , all our appliances are designed to run⟦ on⟧  →   at least) are wired for⟪ AC⟫,  (0.50, h7)
- ) "The poor you will always have⟦ with⟧  →  ⟪Thursday⟫,  (0.45, h7)

### L9 kv4

#### L9 kv4 c62 (head h9) — work 0.073, rate 0.482 | cos(k, init)=0.13, cos(q, init)=0.43, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  glamorous ·  sparkle ·  murky ·  swirling ·  Busty ·  shimmer ·  Fetish ·  foyer  *(init: UNC · ...\n\n\n\n\n\n · Ek · ophil · ='+)*
- `key S_z`:  creampie ·  Suffolk ·  Rosenstein · ffield ·  Mystic ·  nackt ·  Crosby ·  kneeling  *(init:  HS ·  epub · ophil · EIF · Dropdown)*
- `key R`:  or · /r · /s · /m ·  and · /j · -equ · /p  *(init: plain · agnet · OC · Assembler · Cover)*
- `key R_z`: /r · /s · /m · /b · /j · /p · /pr · /c  *(init: .Element · agnet · plain · Cover · Assembler)*
- `query S`:  freaking ·  largely ·  mostly ·  abound ·  cleanly ·  squarely ·  primarily ·  glorious  *(init:  dangerous ·  protecting ·  powerful ·  freaking ·  protection)*
- `query S_z`:  cleanly ·  freaking ·  feared ·  priceless ·  Ironically ·  squarely ·  heal ·  glorious  *(init: .profile ·  protecting ·  caching ·  hedge ·  Between)*
- `query R`:  honor ·  happily · idor ·  contact ·  Honor ·  pro ·  open ·  when  *(init: artin ·  core · Init · uil · …))*
- `query R_z`:  honor ·  happily ·  Honor ·  pro ·  contact · idor ·  Unlock ·  Ez  *(init: Init ·  Revel · .SC ·  core · artin)*

**Top keys:**

-  suicide by some grotesque means (true to his⟪ Jain⟫ philosophy of
-  stress, posture, and exercise may help to prevent⟪ headaches⟫.⏎It
- : Gupta et al. raise important issues regarding molecular⟪ profiling⟫ as an
-  each section of the article. I definitely do think⟪ solar⟫ energy and
-  is, it was a long time coming -- his⟪ racism⟫ was an
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
- , but it's like one big, ongoing Out⟪lander⟫ movie or
-  popular (and insightful) work, A Brave New⟪ World⟫, titled

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.86, h9)
- ently false claim that Canadians owe their “⟦lib⟧  →  ⟪Canadian⟫ high  (0.66, h9)
-  companion piece to last year’s Master of⟦ Man⟧  →  ⟪Pred⟫ator  (0.75, h9)
- ⏎⏎The lights are on⏎⏎What's⟦ Happ⟧  →  ⟪The⟫ Biggest  (0.83, h9)
-  Cap Haitian or the Artib⟦on⟧  →  ⟪Ay⟫iti  (0.76, h9)
- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.94, h9)

#### L9 kv4 c43 (head h8) — work 0.054, rate 0.473 | cos(k, init)=0.17, cos(q, init)=0.40, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`:  futuristic · …the · _verified · .transitions ·  underwater ·  Guatemala ·  mastur · .background  *(init: ()))\n\n · '))\n\n · )'],\n · ")\r\n · """\r\n\r\n)*
- `key S_z`: _verified · _Context · _literals · .transitions · .responseText · _unregister · /problems · _intersect  *(init: @\n ·  Voc · CV · cv · )`\n)*
- `key R`:  only ·  holidays ·  likes · iento ·  first · oph ·  ONLY · [:]  *(init: half · -than ·  internally · -half · flu)*
- `key R_z`:  only ·  holidays · =o · iento · Sk ·  assumptions ·  simply ·  merely  *(init:  internally · half ·  qualifying ·  fluores ·  ice)*
- `query S`:  abound ·  vastly ·  largely ·  rampant ·  angst ·  touted ·  blatantly ·  burgeoning  *(init:  vastly ·  hugely ·  envis ·  genuinely ·  glor)*
- `query S_z`:  backstory ·  itself ·  abound ·  touted ·  angst ·  caveat ·  centerpiece ·  geared  *(init: 新增 · 院 ·  envis ·  vive ·  Vect)*
- `query R`:  on ·  during ·  as ·  against ·  at ·  by ·  before ·  along  *(init: uku ·  research · achen · izable · thal)*
- `query R_z`:  on ·  during ·  as ·  by ·  at ·  before ·  along ·  with  *(init:  flashed · izable ·  DEF ·  deficits · 559)*

**Top keys:**

-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
-  to a villain. She creates the central conflict in⟪ the⟫ film when
-  spot a LinkedIn spammer is seeing people who advertise⟪ the⟫ number of
-  have not come across a song that IS tied to⟪ the⟫ series and
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  inhibit your authentic self is going to be disrupted under⟪ the⟫ Uranus
-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat
- . How can you do it is simple. If⟪ the⟫ number of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  believed to have a "psychiatric illness⟦"⟧  →  ⟪Thursday⟫,  (0.59, h8)
-  not letting mismatched socks get in the⟦ way⟧  →  ⟪Cele⟫brate  (0.58, h8)
- ary Stones⏎⏎Salivary stones are⟦ present⟧  →  ⟪Select⟫ Page  (0.84, h8)
-  focused on examining the vari- ables⟦ described⟧  →  ⟪Gain⟫ up  (0.62, h8)
-  on common values, deep friendship and mutual⟦ respect⟧  →  ⟪Ele⟫ven  (0.66, h8)
- ecomastia is a benign hyperpl⟦asia⟧  →  ⟪G⟫yn  (0.68, h8)

#### L9 kv4 c58 (head h8) — work 0.052, rate 0.381 | cos(k, init)=0.24, cos(q, init)=0.39, cos(k, q)=-0.04

**Lens reads (trained; init in parentheses):**

- `key S`: ）， · !), · “, · __), ·  ?, · », · )， · ?,  *(init: ,F · ,D · aban · "], · ],\n)*
- `key S_z`: ， ·  ， · ）， · », · ”, · !), · __), · ”，  *(init: oly · olls ·  (), · ,D · ,)*
- `key R`:  nowrap ·    \n · rift · ¹ · DS · anter ·   \n · erin  *(init: sis · ikal ·  May · ctor · ums)*
- `key R_z`: ¹ · rift ·    \n ·  QtWidgets · DS ·  thereby · anter · .alignment  *(init: sis · istical · Collect ·  May · (sig)*
- `query S`:  looming ·  squarely ·  vastly ·  largely ·  hostage ·  wholly ·  hugely ·  moot  *(init:  exacerbated ·  vastly ·  perv ·  grotes ·  radically)*
- `query S_z`:  hostage ·  looming ·  hostages ·  jitter ·  squarely ·  moot · thumbs ·  thumbs  *(init:  intertw ·  immac ·  perv ·  bureaucr · _rgba)*
- `query R`:  beef ·  Ke ·  feedback · iks ·  Resident · nist ·  Feedback ·  En  *(init:  and ·  [ ·  research · , ·  nap)*
- `query R_z`:  beef ·  Ke ·  Ba · iks ·  British ·  ATT ·  Resident · DT  *(init:  and ·  nap ·  [ · , ·  point)*

**Top keys:**

-  the time he refused to rent apartments to black people⟪,⟫ or the
-  has taken its form on Earth.⏎⏎I finish breakfast⟪,⟫ wear my
- . Peak⏎⏎The Problem of Crimes Against Tourists⟪⏎⏎⟫This guide
- , American President Truman extended recognition to the new state⟪,⟫ the beginning
-  QB. It allowed ⏎      variables to equal something⟪,⟫ now something
-  dosage?⏎⏎I have really long cycles at the moment⟪,⟫ last was
-  shape, and has tons of space inside the desktop⟪.⏎⏎⟫IKEA
-  solar power isn't as simple as you might think⟪.⏎⏎⟫Because I

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- To the Editor: Gupta et al.⟦ raise⟧  →  ⟪⏎⏎⟫Volume  (0.84, h8)
- 23⏎  • Visitor Address⏎   ⟦ Th⟧  →  ⟪•⟫ E  (0.82, h9)
-  free 531 530 PART IV H⟦IG⟧  →  ⟪Gain⟫ up  (0.82, h9)
- ," in The Business Professor, updated September⟦ ⟧  →  ⟪Communication⟫ and  (0.95, h8)
- -Timing at Evil Organization⏎Author /⟦ Cher⟧  →  ⟪Chapter⟫   (0.94, h9)
- ographically romanized to shamatha) "⟦cal⟧  →  ⟪Psych⟫ology  (0.86, h8)

#### L9 kv4 c12 (head h8) — work 0.032, rate 0.517 | cos(k, init)=0.06, cos(q, init)=0.37, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  nin ·  Nin ·  omnip · DON ·  lon ·  DON ·  peu ·  stint  *(init: 253 · alem · alam · arth · ham)*
- `key S_z`: ronics · DON · ordo · íd · ordin · pson · IDI · ód  *(init: arth · illard · chal · halt · ará)*
- `key R`: &quot ·  - · itle · ew · oples · c · idget ·  &\n  *(init: ep ·  ** · support · ** · onde)*
- `key R_z`:  Inv · c ·  - · oples · Inv · -G · ew · &quot  *(init: support ·  formulate · -vous · supports · ep)*
- `query S`: """\r\n\r\n · """\n\n · ]\r\n\r\n · ')\r\n\r\n · ))\r\n\r\n · ])\r\n\r\n · })\n\n\n · ()))\n\n  *(init: ):\r\n\r\n · ){\n · ={\n · ()){\n · })\n\n\n)*
- `query S_z`: """\r\n\r\n · (', · """\n\n · ='+ · '''\r\n · ="+ · ,'% · ...\n\n\n\n\n\n  *(init: ={ · ={\n · {\n · Var · 806)*
- `query R`:  bun · igor · ك · soever · APS · elm · adero ·  goog  *(init: hana · cola · Collapse · utta · lama)*
- `query R_z`:  bun · ك ·  Integral ·  goog ·  Pear ·  स · APS · ูล  *(init: hana · x ·  appropriation · Collapse · lama)*

**Top keys:**

-  ¦ Endoscopic Salivary Surgery ¦ Saliv⟪ary⟫ Gland
-  moment, last was 34 days previous was ⟪33⟫ and I
-  Look at the center of the flowers to identify l⟪ilies⟫ and orch
-  between major players such as Speedway, Hess, Sun⟪oco⟫ and Sus
- ⏎Phylum: Arthropoda⏎Class:⟪ In⟫secta
-  Go! Here We Go! Rock Lee/Oton⟪a⟫ wa Wak
- ⏎⏎The sun sets behind a smokestack in Kansas⟪ City⟫.⏎⏎The
-  Dodgers are now 11-16 and only the⟪ Astros⟫ have a

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ary Stones⏎⏎Salivary stones are⟦ present⟧  →  ⟪Select⟫ Page  (0.84, h8)
- , I can’t help but enjoy it⟦ nonetheless⟧  →   can’t help but enjoy it⟪ nonetheless⟫.  (0.16, h8)
- ecomastia is a benign hyperpl⟦asia⟧  →  ⟪G⟫yn  (0.68, h8)
-  type or style of Buddhist meditation or concentration⟦ practices⟧  →  ⟪Psych⟫ology  (0.31, h8)
-  believed to have a "psychiatric illness⟦"⟧  →  ⟪Thursday⟫,  (0.59, h8)
-  have exceptional individual success which leads to collective⟦ success⟧  →   have exceptional individual success which leads⟪ to⟫ collective  (0.26, h8)

### L9 kv5

#### L9 kv5 c46 (head h10) — work 0.080, rate 0.595 | cos(k, init)=0.05, cos(q, init)=0.37, cos(k, q)=-0.04

**Lens reads (trained; init in parentheses):**

- `key S`: STIT · 558 · /'. ·  Trot · .Put ·  Pir · .'. · 556  *(init:  opportunities ·  prospects ·  consequences ·  impression ·  Opportunity)*
- `key S_z`: 558 · STIT · <? · aires · .'. · 560 · ût · 588  *(init:  prospects ·  impression ·  Quest ·  SUBSTITUTE · inion)*
- `key R`: rant ·  such ·  being ·  until · (self ·  too ·  and · utan  *(init:  Osborne ·  afforded ·  offered · aries · sonian)*
- `key R_z`: rant ·  Frau · utan ·  until · 串 · (self ·  too ·  being  *(init:  Osborne ·  offered ·  pap ·  outlined ·  afforded)*
- `query S`:  freaking ·  largely ·  supposedly ·  understandably ·  arguably ·  hopefully ·  traditionally ·  someday  *(init:  partly ·  understandably ·  adequately ·  deepen ·  sadly)*
- `query S_z`:  \u200b\u200b ·  famously ·  toujours ·  defiant ·  oasis ·  someday ·  supposedly ·  oportun  *(init: mediately ·  itens ·  deepen · Immediately ·  Immediately)*
- `query R`:  favorite · Favorite ·  living · favorite ·  unofficial ·  on ·  aboard ·  a  *(init:  research · 任务 ·  DIY ·  mission ·  answers)*
- `query R_z`:  favorite · Favorite · favorite ·  unofficial ·  semi ·  a ·  Intern ·  on  *(init: 任务 · affe · illus ·  DIY ·  research)*

**Top keys:**

-  Probably you were under the influence of a Uranus⟪ transit⟫. When
-  an engaging young couple, who happen to have intellectual⟪ disabilities⟫.⏎⏎Gab
-  $10⏎Minimum option price⏎⏎How does binary⟪ options⟫ brokers make
- .⏎⏎CSP Daily News spent some time with c⟪-store⟫ development and
-  the place of clean air. The house was on⟪ fire⟫!⏎Rec
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
-  article. I definitely do think solar energy and tiny⟪ houses⟫ go well
-  helix in Brl1 is required for nuclear⟪ pore⟫ complex bi

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a security flaw in Facebook’s “View⟦ As⟧  →  ⟪Cy⟫ber  (0.93, h10)
-  are anchored in liberal traditions; both began⟦ as⟧  →  ⟪Ele⟫ven  (0.87, h10)
- 1068 1038 JavaTM ⟦2⟧  →  ⟪Gain⟫ up  (0.91, h10)
-  maintain the peace, safety, and order⟦ of⟧  →  ⟪Why⟫ “  (0.89, h10)
-  luna⏎(Linnaeus,⟦ ⟧  →  ⟪Act⟫ias  (0.88, h10)
-  2015 Portland, OR⏎⏎Center⟦ for⟧  →  ⟪201⟫5  (0.92, h10)

#### L9 kv5 c22 (head h10) — work 0.070, rate 0.461 | cos(k, init)=0.24, cos(q, init)=0.16, cos(k, q)=-0.04

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · —the · :The · …the · THE · (the · nThe · -The  *(init:  understandably ·  desperately ·  thankfully ·  specifically ·  traditionally)*
- `key S_z`: :The ·  nella · ~~~~~~~~~~~~~~~~ · —the ·  wrest · nThe ·  jong ·  Bringing  *(init: September ·  struggling ·  Kickstarter ·  successor ·  September)*
- `key R`:  slightest ·  following · oretical ·  outset · urge ·  &# ·  likes · —he  *(init: ざ · \xa0 · .arg · rant · azed)*
- `key R_z`:  outset ·  slightest ·  BEN · ational ·  hardest ·  cosm ·  clay · urge  *(init: .arg ·  tilted · ざ ·  Evans · -formed)*
- `query S`:  abound ·  hopefully ·  freaking ·  supposedly ·  anymore ·  arguably ·  somehow ·  badass  *(init:  funding ·  leveraging ·  advocacy · Scaling ·  advocating)*
- `query S_z`:  abound ·  anymore ·  supposedly ·  touted ·  anyway ·  whim ·  badass ·  purposely  *(init:  Schultz ·  SOS · Scaling · unding · .Support)*
- `query R`: oin ·  these ·  here · Init ·  our ·  besides · erte ·  ours  *(init: ieu · иг · oodle · oin · irit)*
- `query R_z`: oin · Init ·  besides ·  these · .isdigit ·  here ·  Beyond · erte  *(init: иг · ieu · oin · irit · oodle)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  consequences. CHAPTER 20 EMOTION ⟦529⟧  →  ⟪Gain⟫ up  (0.96, h10)
- IRE) -- 12/26/⟦201⟧  →  ⟪Crow⟫dfunding  (0.88, h11)
-  Address" –  Matt Jun 4⟦ '⟧  →  ⟪Take⟫ the  (0.88, h10)
-  variables like this. –  chris⟦ay⟧  →  ⟪Take⟫ the  (0.92, h11)
-  5 6 18 Next⏎⟦"⟧  →  ⟪Hell⟫'s  (0.74, h10)
- ⏎⏎Predator of Flame⏎⏎Laura a⟦woke⟧  →  ⟪Pred⟫ator  (0.91, h10)

#### L9 kv5 c121 (head h10) — work 0.015, rate 0.412 | cos(k, init)=0.47, cos(q, init)=0.67, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  thus ·  wholly ·  therefore ·  duly ·  decidedly ·  belong ·  sadly  *(init: """\r\n\r\n · """\n\n\n · ...\n\n\n\n\n\n ·  ]\n\n\n · '))\n\n\n)*
- `key S_z`: ottom · iday · -hidden · .qual · ="../../../ · ../../ · deep · elect  *(init: iran · Resize · drag · ----- ·  '=',)*
- `key R`:  —\n\n · urm · WM · **\n\n · itia · olutely · eid ·  sund  *(init:  @@ · ema · INET · AGES · aria)*
- `key R_z`: eid · olutely · WM · itia ·  GN ·  noc ·  bun ·  —\n\n  *(init:  @@ ·  FAQs · ema · aria · AGES)*
- `query S`: .”\n\n\n\n · …\n\n\n · \x0c\n · ."\n\n\n\n · \n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n · .\n\n\n\n\n\n\n\n\n\n · ...\n\n\n\n  *(init:  lately ·  THIS ·  lurking ·  recently ·  sadly)*
- `query S_z`: \x0c\n · 글 · .”\n\n\n\n · änner · …\n\n\n ·  ==== ·  […]\n\n · ...\n\n\n\n  *(init:  +++ ·  Welcome ·  welcome ·  aussi · Nota)*
- `query R`: iode · redo · Annotations · plex · #\\ · \\( ·  wedding ·  ace  *(init:  readers ·  tod ·  reader ·  că ·  Visitor)*
- `query R_z`: Annotations ·  ace ·  µ ·  metab ·  Sul · _MAC ·  spiral · iode  *(init:  tod · Ya ·  readers ·  Visitor ·  că)*

**Top keys:**

-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
-  OR⏎⏎Center for Problem-Oriented Policing⟪⏎⏎⟫Powerd
-  institution with a 2 week history of chills⟪ and⟫ non-product
-  Salivary Surgery ¦ Salivary Gland⟪⏎⟫Saliv
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
-  moth)⏎Jump to: navigation, search⏎L⟪una⟫ Moth
- 2011⏎⏎Black Hole⏎⏎A black hole is⟪ a⟫ region of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , every weight is gyno nipples⟦ fat⟧  →  Gyno nipples fat inverted⟪⏎⏎⟫types  (0.67, h11)
-  5. Fails tohaag⟦and⟧  →   Catch: Haag and Sons⟪⏎⏎⟫Making  (0.58, h11)
-  presence of a newly created block. The⟦ second⟧  →   getAdditionalBlock(). The first⟪ method⟫ in  (0.23, h10)
-  of seven military bases – three naval,⟦ and⟧  →   military bases – three naval,⟪ and⟫ two  (0.40, h10)
-  vac- cines have how does binary⟦ options⟧  →  10⏎Minimum option price⏎⏎⟪How⟫ does  (0.19, h10)
-  further they spread out, the less impact⟦ each⟧  →  , but the further they spread⟪ out⟫,  (0.20, h10)

#### L9 kv5 c127 (head h10) — work 0.014, rate 0.537 | cos(k, init)=0.28, cos(q, init)=0.61, cos(k, q)=+0.44

**Lens reads (trained; init in parentheses):**

- `key S`:  global ·  globalization ·  pandemic ·  sustainable ·  international ·  globally ·  sustainability ·  academia  *(init: schedule ·  landscape ·  narrative ·  roadmap ·  progress)*
- `key S_z`: -commerce · rchive · lopedia · Europe ·  Pathfinder ·  pandemic ·  europe ·  Cosmos  *(init: ipeline · schedule ·  resumes · chedules ·  moderated)*
- `key R`:  someday ·  nation ·  hiatus ·  nations ·  worldwide · angen ·  Years · apat  *(init: alta ·  trend ·  progress · ihu ·  Progress)*
- `key R_z`:  Years ·  hiatus ·  prognosis · iven ·  nations ·  adopt ·  someday ·  tier  *(init:  trend ·  Progress ·  progresses ·  progress · alta)*
- `query S`:  disillusion ·  feminist ·  Recomm · _UNSUPPORTED · lopedia ·  ######################################################################## ·  ecosystems ·  Education  *(init: )'],\n · ód · \n\n\n\n\n\n\n\n ·  Entrepreneur · __()\n\n)*
- `query S_z`:  Recomm · _UNSUPPORTED · lopedia ·  ============================================================== ·  ######################################################################## · Extensions · .*;\n\n ·  Allies  *(init: ód · Similar · .topic · -collapse · (BuildContext)*
- `query R`:  nowadays ·  globalization · itarian ·  modern ·  europ ·  worldwide ·  implementations ·  today  *(init:  modern ·  mainstream ·  current · itarian ·  rise)*
- `query R_z`:  europ ·  nowadays · itarian ·  globalization · Fold ·  implementations ·  EU ·  worldwide  *(init:  modern ·  rise ·  Hollywood ·  mainstream ·  current)*

**Top keys:**

-  already supported three coups d'etat in Latin⟪ America⟫ since 
-  arrival of Christmas and never really delivering, with higher⟪ education⟫ experiencing it
-  Enlightenment⏎Paramis · Meditation⏎⏎Buddh⟪ism⟫ by Region
- ⏎⏎    So far, the weakest book in the⟪ series⟫. This
-  are related, the goal of genomic profiling in public⟪ health⟫ epidemiology
- . I am concerned that many recent discussions about helping⟪ Haiti⟫ have focused
-  place to go for information on sustainable seafood in the⟪ US⟫, they
-  tariffs on.A trade war would be problematic for the⟪ region⟫, not

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .You will read this book because you're⟦ already⟧  →  , the weakest book in the⟪ series⟫.  (0.51, h10)
- ⏎⏎Comparative Studies⏎Culture · List⟦ of⟧  →   by Region⏎⏎Schools of⟪ Buddhism⟫⏎  (0.49, h10)
-  three coups d'etat in Latin⟦ America⟧  →  ps d'etat in Latin⟪ America⟫ since  (0.50, h11)
- ally collapsed compact objects as a possible ast⟦roph⟧  →   compact objects as a possible ast⟪roph⟫ysical  (0.86, h11)
- If we equate teaching and learning in⟦ HE⟧  →   equate teaching and learning in⟪ HE⟫ to  (0.40, h11)
-  of 2018 remained at a consistent⟦ pace⟧  →   which made headlines in 201⟪8⟫.  (0.15, h10)

### L9 kv6

#### L9 kv6 c56 (head h13) — work 0.361, rate 0.510 | cos(k, init)=0.23, cos(q, init)=0.17, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  hoped ·  moreover ·  mainly ·  oddly ·  yeah ·  largely ·  striving  *(init: ël · lec · *l · whether · ín)*
- `key S_z`:  moreover · whether ·  differed ·  obtains ·  hoped ·  whether ·  beside ·  oneself  *(init: ； · ‐ · ‑ · \t        · \t )*
- `key R`: enses ·  fro ·  ups · pler · -date · ondon ·  slash · ymoon  *(init: quel · #$ ·  Cod · (code · Card)*
- `key R_z`:  ups · enses ·  fro · pler ·  slash ·  incompatible · ymoon · ondon  *(init:  Cod · Card · (code ·  Gö · quel)*
- `query S`:  largely ·  abound ·  vastly ·  freaking ·  supposedly ·  arguably ·  hopefully ·  mostly  *(init:  sopr ·  Shel ·  orchest ·  Prel ·  lantern)*
- `query S_z`:  abound ·  Ironically ·  supposedly ·  eer ·  largely ·  squarely ·  frivol ·  ironically  *(init:  Shel ·  sopr ·  orchest ·  parc ·  laisse)*
- `query R`:  basically ·  dec ·  automatically ·  only ·  actually ·  over ·  essentially ·  home  *(init: cheon · CO · aco · oven · ovid)*
- `query R_z`:  automatically ·  basically ·  dec ·  only ·  essentially ·  actually ·  also ·  directly  *(init: cheon · IV · * · CO · 章)*

**Top keys:**

-  ⏎⏎1. What is your favorite book to⟪ movie⟫ adaptation?⏎
-  TV console hack⏎⏎⏎⏎  • IKEA LACK⟪ TV⟫ unit.
- ⏎only $10⏎Minimum option price⏎⏎How⟪ does⟫ binary options
-  An amphipathic helix in Brl⟪1⟫ is required
-  00⏎⏎The cost of 15 kgs⟪.⟫ of sugar
-   3. Hobo Brazil (Brazil edition⟪ only⟫)⏎ 
- armed livestock. 5. Fails toha⟪ag⟫andsons
-  unknown and doubtless varies in relation to pretest⟪ probability⟫, depending

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ing/⏎⏎Other suggestions?⏎⏎share¦im⟦prove⟧  →  ⟪Take⟫ the  (0.96, h12)
-  diet of 8,700 kiloj⟦ou⟧  →  ⟪Learn⟫ About  (0.98, h12)
-  a fan-girl point of view, Kas⟦ie⟧  →  ⟪This⟫ blog  (0.96, h13)
- adoop Common⏎  2. H⟦ADO⟧  →  ⟪Uploaded⟫ image  (0.98, h12)
-  community.⏎⏎The American Heritage Dictionary of the⟦ English⟧  →  ⟪Why⟫ “  (0.98, h13)
-  a lime-green, Nearctic Saturniid⟦ moth⟧  →  ⟪Act⟫ias  (0.96, h13)

#### L9 kv6 c14 (head h13) — work 0.051, rate 0.422 | cos(k, init)=0.28, cos(q, init)=0.39, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  understandably ·  desperately ·  mainly ·  largely ·  recently ·  arguably ·  hefty  *(init:  continually ·  thankfully ·  primarily ·  hopefully ·  recently)*
- `key S_z`:  selectively ·  sincerely ·  processo ·  desperately ·  mistakenly ·  nevertheless ·  presumably ·  preferably  *(init:  likewise ·  previously · 我们 ·  periodically ·  continually)*
- `key R`:  [...]\n\n · ‑ · mont · soever · \x92 · vey · в ·  evid  *(init: %.\n\n · ".\n\n · ().\n · "." · mour)*
- `key R_z`: ‑ ·  [...]\n\n ·  Consequently ·  -----------------------------------------------------------------------------\n · _fonts · .AddItem · although · \x0c\n  *(init: ".\n\n · %.\n\n · ").\n\n · .\n\n ·  García)*
- `query S`:  supposedly ·  hopefully ·  seemingly ·  solely ·  somehow ·  openly ·  allegedly ·  potentially  *(init:  isActive ·  behaving ·  Dominion ·  startTime ·  consc)*
- `query S_z`:  thereof ·  supposedly ·  seemingly ·  knowingly ·  momentarily ·  temporarily ·  solely ·  openly  *(init:  isActive ·  consc · .epoch ·  gameOver ·  Dominion)*
- `query R`:  Steele ·  resident · dating ·  crab ·  matching · FU · ating ·  Ive  *(init: Pen · (an · ital · ita · ".")*
- `query R_z`:  Steele ·  crab ·  matching ·  Ive ·  Seen · dating · /r · <u  *(init: (an · Pen · fu · uous · Aware)*

**Top keys:**

- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
- elle’ tale of first love is hard to resist⟪⏎⏎⟫Gabri
-  America so that Colombia becomes the regional hub for operations⟪.⟫ On 
-  point source is high enough to warrant epidemiologic investigation⟪.⟫ Second,
- % of the population though most stones are asymptomatic⟪.⟫ Most stones
-  making it difficult to identify and protect from potential threats⟪.⟫ From some
- ash injury) without direct external trauma to the head⟪.⟫ Many brain

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and was characterized by deep friendship and mutual⟦ respect⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.86, h12)
- , R. These areas that receive projections⟦ from⟧  →  ⟪Gain⟫ up  (0.94, h13)
-  and crime prevention and detection and authorized to⟦ maintain⟧  →  ⟪Why⟫ “  (0.82, h13)
-  mentally challenged. Remi (Vincent⟦-G⟧  →  ⟪Review⟫:  (0.83, h13)
- , Slovakia, for next week's Ivan⟦ H⟧  →  ⟪Wednesday⟫,  (0.95, h13)
-  with care, but no warranty, express⟦ or⟧  →  ⟪Learn⟫ About  (0.88, h13)

#### L9 kv6 c86 (head h12) — work 0.018, rate 0.496 | cos(k, init)=0.00, cos(q, init)=-0.15, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`: consult ·  Growth ·  rural ·  scouting ·  ambitious · Work ·  worship · zw  *(init:  Samantha · .proxy ·  Athena · avra ·  Albania)*
- `key S_z`: consult · zw · hor · BACK · uja · itics · romise ·  Glory  *(init:  abdomen · .proxy ·  Samantha ·  Athena ·  senha)*
- `key R`: assen · \\: · <strong · '¦ · mek · &quot · vasion · <span  *(init: awei ·  itself · ique · .Mask · ates)*
- `key R_z`: assen · mek · \\: · vasion · .complete · oodles ·  Ans · <span  *(init: awei · etimes · .Mask · Hugh · ique)*
- `query S`: })\n\n\n · )]\n\n · ()))\n\n · })\r\n\r\n · '))\n\n\n · ]\r\n\r\n · ))\r\n\r\n · )}\n\n  *(init:  She · .They ·  They · they · She)*
- `query S_z`: \\[ · ."]\n · ).\r\n · ).[ · .@ · ")( · .\r\n · )).\n  *(init:  Nicaragua · they ·  ellos · .They · jquery)*
- `query R`: ounty · square · ?] ·  ...) · \']")\n · oretical · udem ·  urg  *(init:  has ·  is ·  are ·  can ·  will)*
- `query R_z`:  eql · ounty · \']")\n · square · ?] · _Info · "}, · _H  *(init:  has ·  is ·  are ·  can ·  have)*

**Top keys:**

- )⏎  8. Hobo Brazil (Less⟪ Vocal⟫)⏎ 
-  and farmed seafood, etc.⏎⏎haagand⟪sons⟫8Ha
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
-  call the action/activity conundrum.⏎⏎⏎1.⟪ The⟫ fact or
-  567 624 719 852 102⟪3⟫?⏎⏎⏎⏎⏎⏎⏎
-  A L L 2 0 1 ⟪4⟫ Each location
-  Three Jewels⏎⏎Key Concepts⏎Three marks of⟪ existence⟫⏎Sk
-  Google, you'll find more options.⏎⏎share¦⟪im⟫prove this

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  5. Fails tohaag⟦and⟧  →   Local Catch: Haag and⟪ Sons⟫⏎⏎  (0.98, h13)
- megan said...⏎⏎i haven't seen⟦ indian⟧  →   2008⏎⏎Why Indian⟪ Idol⟫   (0.53, h13)
-  purpose", we can conclude ⏎      that⟦ N⟧  →   say the same for Nek⟪ro⟫ though  (0.71, h13)
-  sysadmins about a VPN connection.⏎⏎share⟦¦⟧  →  Thanks in advanced!!⏎⏎share¦⟪im⟫prove  (0.26, h13)
- can do". I firmly believe that “⟦Ay⟧  →  Ay⟪iti⟫ Kap  (0.90, h13)
-  the smoldering cauldron of⟦ leaf⟧  →   excrement.⏎⏎Leafl⟪and⟫ is  (0.86, h13)

#### L9 kv6 c104 (head h12) — work 0.011, rate 0.518 | cos(k, init)=0.11, cos(q, init)=0.44, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  onto ·  gotta · _of · of · -of ·  cyn · \tof · ,to  *(init:  trop ·  Arc ·  Adapt ·  associations ·  categor)*
- `key S_z`: of · -of · ":"+ · _of · ://% · /of · cing · auge  *(init:  trop ·  Arc ·  incarn ·  traf ·  Adapt)*
- `key R`: -state · /ad · core · 状态 · VL · orges · /all · openssl  *(init: /unit · -phase · fast · ipher ·  right)*
- `key R_z`: 状态 · openssl · ennessee · == · -state · django · -TV · /ad  *(init:  trot · fast · ization ·  produit · .dist)*
- `query S`: /from · _of · -of · _OF · Of · of ·  of · -from  *(init: relation · (':', · #import · with · -add)*
- `query S_z`: -of ·  of · of · /from · _of ·  OF · /of · Of  *(init: with · -add · (':', · /of · _=)*
- `query R`:  whats ·  ..."\n\n ·  something · tem ·  theirs ·  ...) ·  „ · …"  *(init:  another · _% ·  trouble · ania ·  \\")*
- `query R_z`:  ____ ·  whats · tem · …" · [… ·  something ·  "\r\n ·  {}\\  *(init: _% ·  another ·  trouble ·  ____ · aws)*

**Top keys:**

-  proteostasis, is achieved via balance of⟪ different⟫ activities like
- ! In astrology Uranus is the planet of unpredict⟪ability⟫; so
-  our otherwise hot and humid hell, or wet and⟪ cool⟫ fungi growing
-  dead horses at religious ceremonies, where the art of⟪ love⟫-making was
-  2019-04-16 23:⟪17⟫⏎⏎⏎ 
-  the present, and especially an obsessive concern with the⟪ future⟫. This
-  At times the two countries have 'agreed to⟪ disagree⟫,' settling
- )⏎⏎I will find a way⏎To get to⟪ you⟫ some day

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  three sepals and a whorl⟦ of⟧  →   contain a whorl of⟪ three⟫ sep  (0.65, h12)
-  7 speech). There is no right⟦ to⟧  →  . There is no right to⟪ free⟫ speech  (0.81, h12)
-  talks planned for September.This is the start⟦ of⟧  →  ⏎⏎This is the start of⟪ the⟫ US  (0.98, h12)
- . We ⏎      will be telling you⟦ of⟧  →   we will be telling you of⟪ it⟫.  (0.88, h12)
- , shi, and in the case⟦ of⟧  →  atha. In the case of⟪ the⟫ Tibetan  (0.84, h12)
-  increased opportunities for, and incidences of⟦,⟧  →   for, and incidences of⟪,⟫ crime  (0.62, h12)

### L9 kv7

#### L9 kv7 c99 (head h14) — work 0.084, rate 0.492 | cos(k, init)=0.24, cos(q, init)=0.57, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  imprison ·  swirling ·  starvation ·  obsession ·  erotic ·  believable ·  rematch ·  murky  *(init: GridLayout · iendo · editable · dfunding · invoices)*
- `key S_z`:  ofstream ·  imprison ·  starvation ·  reconnect ·  rematch ·  erotic ·  Blowjob ·  Venezuel  *(init: Injector · _bid ·  webView · editable · invoices)*
- `key R`:  and · /L · /St ·  board ·  or · /en ·  but · ational  *(init: ogl · Official · ICY · ential ·  diagrams)*
- `key R_z`:  and · /en · /L · /St · /j · /z · /con · -oriented  *(init:  diagrams · Official · [ii · _xx · ogl)*
- `query S`:  abound ·  freaking ·  arguably ·  understandably ·  hopefully ·  supposedly ·  vastly ·  Ironically  *(init:  worldwide ·  terrifying ·  startling ·  jungle ·  intensely)*
- `query S_z`:  Ironically ·  abound ·  spanking ·  shy ·  angst ·  whim ·  damning ·  freaking  *(init:  explosives ·  Jungle ·  spaceship ·  jungle ·  exploding)*
- `query R`:  fa · EL ·  flash · omba · orna · /fa · Incomplete ·  PR  *(init: .New ·  Ches ·  famously · isky ·  Brock)*
- `query R_z`:  fa · EL · /fa ·  flash ·  el ·  Ches · Incomplete ·  PR  *(init: .New ·  Ches · avage · Over · Fantastic)*

**Top keys:**

-  an engaging young couple, who happen to have intellectual⟪ disabilities⟫.⏎⏎Gab
-  the pitching staff to Frank and Jamie McCourt's⟪ divorce⟫. But
-  pleased to announce the launch of their Indieg⟪ogo⟫ project for
-  of “Schizophrenia”⏎⏎Excerpted from⟪ Nutrition⟫ and Mental
-  primarily in budding ye⟪ast⟫ and 
- , passing by the crowds of students soliciting new⟪ members⟫ into their
-  each section of the article. I definitely do think⟪ solar⟫ energy and
-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  -⏎Switch Lights⏎⏎The lights are on⟦⏎⏎⟧  →  3) - News -⏎Switch⟪ Lights⟫⏎⏎  (0.96, h14)
- ies!⏎⏎⏎Saturday, November 8,⟦ ⟧  →  ⟪This⟫ blog  (0.87, h14)
-  Professor, updated September 29, ⟦201⟧  →  ⟪Communication⟫ and  (0.93, h14)
- IRE) -- 12/26/⟦201⟧  →  ⟪Crow⟫dfunding  (0.82, h14)
- 0⏎up to 92%⏎Minimum⟦ deposit⟧  →  ⟪Gain⟫ up  (0.72, h14)
-  lifetime chance of dying from accidental drowning (⟦1⟧  →  ⟪Written⟫ by  (0.49, h14)

#### L9 kv7 c44 (head h15) — work 0.034, rate 0.439 | cos(k, init)=0.43, cos(q, init)=0.62, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`: The ·  The ·  the ·  THE · >The · THE · …the · nThe  *(init: The · )]\n\n ·  the · '))\n\n · .”\n\n\n\n)*
- `key S_z`: が · .*\n · tbody · }}"\n · ]\n · >"\n · \x80 · '\n  *(init:  the · the · The ·  The · \tThe)*
- `key R`: od ·  host · odom · wan · pir ·  newPath ·  recently · mit  *(init: oret ·  following · assy · cept · oretical)*
- `key R_z`: ("( · gen · perf ·  newPath · wan ·  Kun ·  Wan · bits  *(init: oret ·  perfectly · assy ·  following · ARK)*
- `query S`:  vastly ·  abound ·  largely ·  angst ·  squarely ·  startling ·  Ironically ·  burgeoning  *(init:  cleanly ·  blatantly ·  shimmer ·  swirling ·  squarely)*
- `query S_z`:  thwart ·  angst ·  Ironically ·  shimmer ·  vastly ·  squarely ·  solidarity ·  touted  *(init:  intertw ·  Velvet ·  blanc ·  bgcolor ·  candid)*
- `query R`: , ·  and ·  " ·  basically ·  various ·  almost ·  house ·  essentially  *(init:  its ·  homes ·  N ·  § ·  `)*
- `query R_z`: , ·  and ·  almost ·  " ·  *** ·  basically ·  essentially ·  around  *(init:  N ·  ` ·  § ·  almost ·  its)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  12/26/2012 --⟦ Mart⟧  →  ⟪Crow⟫dfunding  (0.81, h15)
-  email address has changed to⏎⏎Thanks lo⟦vel⟧  →  ⟪This⟫ blog  (0.81, h15)
-  is more to come. And sweet baby⟦ Jesus⟧  →  ⟪Read⟫ The  (0.73, h15)
-  with bumping the share value.⏎⏎V⟦iv⟧  →   bumping the share value.⏎⏎⟪V⟫iv  (0.36, h15)
-  SUNY⏎Site Menu ▼⏎⏎⟦Cr⟧  →  ⟪201⟫5  (0.65, h15)
- cherichia coli Cluster Evaluation⏎⏎C⟦ite⟧  →  ⟪⏎⏎⟫Volume  (0.76, h15)

#### L9 kv7 c51 (head h14) — work 0.019, rate 0.463 | cos(k, init)=0.37, cos(q, init)=0.78, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`: Water · Digital · units ·  Agricultural ·  aquatic ·  Tamil · Tax ·  agricultural  *(init: rotation ·  cycling ·  fought · signal ·  fundamental)*
- `key S_z`: units · tax · Tax · turtle · ('* · Water ·  Fior ·  AIDS  *(init: rotation · signal · sing ·  forks ·  Organ)*
- `key R`: -related · osten · /games ·  interiors ·  studs ·  outdoors ·  Corpus · /game  *(init: urface · mers ·  feud · ograms · aine)*
- `key R_z`: -related · zM · /games · gL ·  interiors ·  Corpus · icides · /game  *(init: urface ·  hobby ·  enthusiasts ·  feud ·  ener)*
- `query S`: Fore · -New · Mex · ()* · _THE · :new · UND · .F  *(init:  rampant ·  intensely ·  desperately ·  cleanly ·  supposedly)*
- `query S_z`: ()* · 入 · Fore · 西 · .PL · UND · Mex · :new  *(init:  hect · \x92 · \\Field ·  hous ·  midfield)*
- `query R`: social · SEX · phys · ASTER · quin · /body · Social · AX  *(init:  fr · phys · ETO · BA · AX)*
- `query R_z`: SEX · AB ·  fr · social · BS · phys · Fr · Fran  *(init:  fd ·  fr · AF · avage · BA)*

**Top keys:**

- ostasis⏎⏎Each cell must keep millions of⟪ protein⟫ molecules properly
-  Guillermo has been producing high quality products, mainly⟪ chairs⟫ and tables
- ⏎⏎The cost of 15 kgs. of⟪ sugar⟫ is Rs
-  the allure of the ocean and its ecology. As⟪ fish⟫ farming continues
-  Kenneth J. Peak⏎⏎The Problem of Crimes Against⟪ Tour⟫ists⏎⏎
-  belief in the need for agility and flexibility in the⟪ knowledge⟫ that tomorrow
-  mobile application to allow Youtube and users to create customized⟪ television⟫-style channels
-  to build a team that is meant for vintage-era⟪ hockey⟫. What

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  your body into thinking its low on o⟦est⟧  →   into thinking its low on o⟪est⟫rogen  (0.93, h14)
- unts each man that laces up those⟦ sk⟧  →   turns into a real ugly-looking⟪ hockey⟫ player  (0.39, h14)
-  United States’ second largest service industry (⟦after⟧  →   the United States’ second largest⟪ service⟫ industry  (0.32, h15)
- : Insecta⏎Order: L⟦ep⟧  →  secta⏎Order: L⟪ep⟫id  (0.58, h14)
-  60 litres, the ratio of milk⟦ and⟧  →  60 litres, the ratio of⟪ milk⟫ and  (0.89, h15)
-  has. Sports, shooters, racing games⟦,⟧  →   the business has. Sports,⟪ shooters⟫,  (0.40, h15)

#### L9 kv7 c18 (head h14) — work 0.016, rate 0.459 | cos(k, init)=0.20, cos(q, init)=0.52, cos(k, q)=+0.52

**Lens reads (trained; init in parentheses):**

- `key S`:  HERE ·  blogs ·  Recently ·  Aussie ·  NOW ·  blog ·  Blog ·  GDPR  *(init: review ·  delic · .assertAlmostEqual · _ADC ·  QUEUE)*
- `key S_z`:  Wiki · ETA · _Resource · /lists · boxed · Nota · dlg ·  aquí  *(init:  delic · review · preview · .invoke ·  griev)*
- `key R`:  spoilers ·  please · uba ·  topic · APS ·  pending ·  reprint ·  browser  *(init: illard · elas · andle ·  topic ·  topics)*
- `key R_z`:  APA ·  pending ·  reprint ·  spoilers ·  please ·  browser ·  warmly ·  slip  *(init:  topics ·  topic · _spacing · flare ·  salle)*
- `query S`:  Aussie ·  LJ ·  week · ]]\n\n · HERE · }))\n\n ·  complain · })\n\n  *(init:  []\n\n · })\r\n\r\n · >>\n\n · ?!\n\n · ;\r\n\r\n)*
- `query S_z`:  LJ · nore · HERE · .SE ·  Aussie · OUTH ·  Browse · >.</  *(init:  []\n\n · iffs ·  []\n ·  []\r\n\r\n · CDATA)*
- `query R`:  webinar · afil ·  forum ·  website ·  reprint · ewith ·  blog ·  posted  *(init:  elabor ·  readers ·  blog ·  discussion ·  Tumblr)*
- `query R_z`:  webinar ·  forum ·  Forum ·  blog · afil ·  posted ·  website ·  reprint  *(init:  elabor ·  discussion ·  readers · caffe ·  blog)*

**Top keys:**

-  easy and fast.⏎⏎This is not another of those⟪ posts⟫ that you
-  has a challenge out to which I actually want to⟪ post⟫ a response
-  pleased to announce the launch of their Indieg⟪ogo⟫ project for
-  at Albany, SUNY⏎Site Menu ▼⟪⏎⏎⟫Crimes
- will occur in the coming months.⏎⏎CSP Daily⟪ News⟫ spent some
-  of the World Bloggers Award⏎⏎I was recently⟪ nominated⟫ for the
-  – Flamin’ Groovies⏎⏎⏎⏎In my last⟪ blog⟫ post I
- cherichia coli Cluster Evaluation⏎⏎Cite This⟪ Article⟫⏎⏎⏎Highlight

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to cover the development of the mobile application⟦.⏎⏎⟧  →   the development of the mobile application⟪.⏎⏎⟫More  (0.26, h14)
-  top of this page. I've repost⟦ed⟧  →   message at the top of this⟪ page⟫.  (0.18, h15)
-  that claim against Gandhi. If yes,⟦ I⟧  →  Sex and Power". But when⟪ I⟫ read  (0.11, h14)
- Other suggestions?⏎⏎share¦improve this⟦ question⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.41, h14)
- !!⏎⏎share¦improve this question⏎⏎⟦9⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.40, h14)
-  the context of a short (ish)⟦ blog⟧  →   of a short (ish)⟪ blog⟫ post  (0.34, h14)

### L14 kv0

#### L14 kv0 c30 (head h0) — work 0.066, rate 0.479 | cos(k, init)=0.27, cos(q, init)=0.53, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`:  invalidated ·  incorporation ·  incorporating ·  deficiencies ·  disruptions ·  adaptive ·  incorporates ·  Incorpor  *(init: 890 · ."""\n · 89 · 880 · """\n)*
- `key S_z`: _initialized · _deriv · variants · CustomAttributes · Replacing · .invalidate · _instances · PLICIT  *(init: otten · 890 · gens · crets · 130)*
- `key R`: \x08 ·  &# ·  ``( ·  `` ·  \\$ · &# · \\_ · û  *(init: s ·  itself · aurant · eller ·  certain)*
- `key R_z`: \x08 · û ·  ``( · \x1d ·  erectile ·  ................................ · /in · \\u  *(init: 6 · ueue · URN · eller · solution)*
- `query S`:  freaking ·  supposedly ·  purely ·  abound ·  rampant ·  vastly ·  looming ·  somehow  *(init:  freaking ·  looming ·  vastly ·  blockbuster ·  squarely)*
- `query S_z`:  civilian ·  Drupal ·  VIA ·  freaking ·  biome ·  commod ·  pouvoir ·  worldly  *(init:  kunne ·  outbreak ·  overflow ·  ledger ·  ripple)*
- `query R`:  ”\n\n · ++++++++ ·  â ·  ..."\n\n ·  \xad ·  entr ·  suck · \\xa  *(init:  ...\n · ,...\n ·  ..."\n · ...\n ·  ...\n\n)*
- `query R_z`:  ”\n\n · ++++++++ ·  â ·  ..."\n\n ·  entr ·  ..."\n ·  suck ·  "\n\n  *(init:  ...\n · ,...\n ·  ..."\n ·  ...\n\n · ...\n)*

**Top keys:**

- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
-  be really useful).⏎⏎I come to talk about the⟪ passive⟫ generation of
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- .⏎⏎5 will be added to the 1037⟪ APPLY⟫ING JAVA
- 2015 Portland, OR⏎⏎Center for Problem-O⟪rient⟫ed Pol
-  Saturniinae.[1] It has a⟪ wings⟫pan of
-  inspiration⏎⏎One feature that I really wanted in a⟪ standing⟫ desk is
-  into the smoldering cauldron of leaf⟪ medi⟫ocrity

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  skills have been rapidly declining. As good⟦ as⟧  →  , but few realize that Andre⟪ Eth⟫ier  (0.76, h0)
-  already. In fact... Your existence is⟦ a⟧  →  . And there's always a⟪ loophole⟫ out  (0.59, h0)
- 12:42⏎never heard of the⟦ term⟧  →  /tips-and-tricks/back⟪ward⟫-  (0.58, h0)
-  members expect are called “conventions”.⟦ Con⟧  →   members expect are called “con⟪ventions⟫”.  (0.80, h0)
-  that are growing, they simply wouldn't⟦ endure⟧  →  're tough. With permitting and⟪ approvals⟫,  (0.39, h0)
-  term consequences.⏎⏎Anoxic brain injury⏎⏎⟦An⟧  →   have long term consequences.⏎⏎An⟪oxic⟫ brain  (0.94, h0)

#### L14 kv0 c32 (head h1) — work 0.024, rate 0.478 | cos(k, init)=0.24, cos(q, init)=0.49, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  meticulous ·  cumbersome ·  longstanding ·  eclectic ·  simplistic ·  ludicrous ·  nuances ·  precarious  *(init: _h · \th · _up · _ship · imat)*
- `key S_z`: ENCIES · ocations ·  construed ·  dissatisfaction · igmatic · ialized ·  cherished · ulously  *(init: imat · yth · .tables · _ship · ह)*
- `key R`: heets · -era · peed · ource · -looking · @ · PUTE · IZE  *(init: orn · ajar · ian ·  couple · thood)*
- `key R_z`: heets · ource · IZE · PUTE · entric · ystem · -looking · ail  *(init: orn · ajar ·  demonstr · .Attributes ·  wedding)*
- `query S`: """\r\n\r\n · ')\r\n\r\n · ()))\n\n · ):\r\n\r\n · """\n\n · ])\r\n\r\n · ))\r\n\r\n · )]\n\n  *(init: г · он · ."""\n · ол · Th)*
- `query S_z`: import · tbody · ):\r\n\r\n · _te · func · =B · oran · uman  *(init: ol · ri · rif ·  ret ·  O)*
- `query R`:  ................................ · }` ·  &# · \\- · }$ ·  ................ · &nbsp · =@  *(init: zent · ovel · uc · cluster ·  l)*
- `query R_z`: }$ · `). · ¦= · ifecycle · érique · }` · \\- ·  DISCLAIMED  *(init:  dispers ·  fiss · zent · -cluster ·  tri)*

**Top keys:**

-  • Drill⏎⏎Total Cost: $140⏎⏎C⟪ubby⟫ inspiration⏎⏎
- ! An evil ⏎      command from the epitim⟪y⟫ of H
-  may use confluence of direction for 3 time⟪frames⟫ to roughly
-  stellar black hole is only likely to result from a⟪ heavyweight⟫ star whose
-  Our thoughts are principally an obsessive concern with past,⟪ conceptual⟫ization about
-  I’ve Heard⏎⏎You hear someone pr⟪ying⟫ at your
-  popular (and insightful) work, A Brave New⟪ World⟫, titled
-  Chang kick-started the show with hazaar ent⟪hu⟫ introductions

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- On April 1st, little Miss⟦ Gr⟧  →  , 2012⏎⏎Gr⟪acen⟫'s  (0.89, h0)
-  45”. Without its legs, the⟦ L⟧  →   a TV unit - the L⟪ACK⟫.⏎⏎  (0.80, h0)
-  (monoamine oxidase)⏎Dementia⟦ par⟧  →   almost unknown⏎Dementia par⟪aly⟫tica  (0.71, h0)
- 2. Otona wa Wakatte⟦ K⟧  →  tona wa Wakatte K⟪uren⟫ai  (0.49, h0)
- can do". I firmly believe that “⟦Ay⟧  →  Ay⟪iti⟫ Kap  (0.94, h0)
-  than that of their assets alone.⏎⏎A⟦ val⟧  →   hire a chartered business val⟪uator⟫ to  (0.55, h0)

#### L14 kv0 c125 (head h1) — work 0.023, rate 0.375 | cos(k, init)=0.00, cos(q, init)=-0.20, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  pioneering ·  badass ·  outrageous ·  rampant ·  freaking ·  officially ·  capability ·  goofy  *(init: bes ·  probe ·  probes ·  proposal ·  epith)*
- `key S_z`: _WARNING · !-- · Wildcard · %; ·  lineup ·  imaginary · -valid ·  -.  *(init: bes ·  probes ·  probe ·  proph · filled)*
- `key R`:  &# · `` · \x08 ·  `` ·   \n  \n ·  ** · \text · gia  *(init: uche · aland · 式 · rets · %%%)*
- `key R_z`: looking · gia · ACP · \x08 · keeping · `` · ALLY · gio  *(init: %%% · uche · aland · medical · şt)*
- `query S`:  abound ·  squarely ·  downright ·  blatantly ·  startling ·  rampant ·  looming ·  supposedly  *(init: -g · _g · \tG · reg · arguments)*
- `query S_z`:  settlers ·  outweigh ·  assail ·  penchant ·  oppress ·  stagnant ·  smelling ·  draped  *(init: -reg · reg · Gs · _long ·  Battle)*
- `query R`:  ogr ·  prog · 87 · rapy ·  mum · prog · mland · uit  *(init: pc · onde · ate · plate · mant)*
- `query R_z`:  ogr ·  prog · 87 · uit · mland · rapy · prog ·  offense  *(init: pc · plate ·  Pun · onde ·  PC)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- Twenty-Nine Medical Causes of “Schizophrenia⟪”⏎⏎⟫Excerpt
- Gandhi, the patron saint of misogynists⟪⏎⏎⟫This article
- ubim⏎Translated by: Aoitenshi⟪⏎⏎⟫« Prev
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
- August 3, 2013) - News⟪ -⏎⟫Switch Lights
- 's do it!' and then it happened". ⟪⏎⏎⟫Two guys

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Esq. on April 29,⟦ ⟧  →  . on April 29,⟪ ⟫201  (0.20, h0)
- 9, last accessed July 7,⟦ ⟧  →   last accessed July 7,⟪ ⟫202  (0.30, h0)
- Salivary stones are present in about⟦ ⟧  →  ary stones are present in about⟪ ⟫1  (0.43, h0)
-  the pretext of humanitarian operations. In October⟦ ⟧  →  . Between April and May ⟪200⟫6  (0.45, h0)
- ash let loose a belch (at⟦ ⟧  →   loose a belch (at⟪ ⟫3  (0.40, h0)
-  in March.⏎⏎Females lay 100⟦–⟧  →  .⏎⏎Females lay 100⟪–⟫300  (0.26, h0)

#### L14 kv0 c15 (head h0) — work 0.022, rate 0.478 | cos(k, init)=0.38, cos(q, init)=0.75, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  utilizes ·  unnecessarily ·  showcased ·  showcases ·  portraying ·  possesses ·  illustrating ·  actively  *(init:  Determine ·  determine · etermine ·  initialize ·  determines)*
- `key S_z`:  recalls ·  eliminates ·  specializes ·  investigates ·  concludes ·  recognizes ·  initializes ·  reminds  *(init:  recognize · istinguish ·  Determine ·  initialize · tell)*
- `key R`:  either · ably ·  both ·  the ·  some · fully · either ·  a  *(init: able ·  them · /dis · them · ability)*
- `key R_z`:  either · ably · either ·  some ·  neither · atively ·  the · ively  *(init: -in · /dis · /show · /watch · (ed)*
- `query S`:  dataArray ·  thereby ·  thereafter ·  Estate ·  Lair ·  dossier ·  therein ·  nevertheless  *(init:  YOU ·  therefore ·  Also ·  PLEASE ·  🙂)*
- `query S_z`:  Lair ·  Wenger ·  ELEMENT ·  nodeName ·  manière · 方式 ·  dataArray ·  jedoch  *(init:  vous ·  TestUtils · .bean ·  saya · Vous)*
- `query R`:  located ·  quietly ·  obey ·  consisting ·  actually ·  situated ·  reportedly ·  also  *(init:  summar ·  togg ·  dred ·  homeschool ·  bef)*
- `query R_z`:  located ·  actually ·  quietly ·  obey ·  also ·  consisting ·  reportedly ·  situated  *(init:  summar ·  preview ·  bef ·  togg ·  dred)*

**Top keys:**

-  when he finished. Often you sense that the judges⟪ commit⟫ to their
-  greeted in the morning by a visual delusion,⟪ combined⟫ with
-  who finds a purpose in it. He ⏎     ⟪ stated⟫ the following
-  plays hard and applies themselves," Jednorowicz⟪ notes⟫. "
- ved or funnel-shaped, but all lily flowers⟪ consist⟫ of three
-  exposed. As details of the breach emerge, this⟪ appears⟫ to be
-  Florida. See map.⏎⏎Life cycle[edit]⏎⏎⟪Based⟫ on the
- 520.⏎⏎To the Editor: Gupta et al.⟪ raise⟫ important issues

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 500). Nowhere does the National Safety⟦ Council⟧  →   from salmonella.” The FDA⟪ states⟫ that  (0.36, h0)
-  for someone else.⏎⏎To comprehend the emotional⟦ response⟧  →  logical chart. The emotional response⟪ noticed⟫ in  (0.84, h0)
-  that he WORSHIPS it.⟦ We⟧  →   serves a purpose", we can⟪ conclude⟫ ⏎  (0.44, h0)
-  they simply wouldn't endure what you have⟦ to⟧  →   growing, they simply wouldn't⟪ endure⟫ what  (0.70, h0)
-  but this is rare. All orchid⟦ flowers⟧  →  , but all lily flowers⟪ consist⟫ of  (0.67, h0)
- 40 server handler threads. serverThreads1⟦.html⟧  →   profiler. serverThreads40.html⟪ captures⟫ the  (0.68, h0)

### L14 kv1

#### L14 kv1 c116 (head h3) — work 0.080, rate 0.542 | cos(k, init)=0.12, cos(q, init)=0.42, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`:  sparkle ·  prm ·  stepping ·  jet ·  synth ·  blockbuster ·  angst ·  heal  *(init: Yeah ·  Hwy ·  Yeah ·  Clin ·  Firstly)*
- `key S_z`:  synth ·  Sweep ·  stepping ·  Stephan ·  prm ·  garments ·  countert ·  carc  *(init:  Clin · Yeah ·  Hwy ·  Yeah ·  Vlad)*
- `key R`: \xa0 · \u200b\n\n · \xa0\n ·  &# · \ufeff · ...\n\n · &# ·  ...\n\n  *(init: © · `t · 't · oen · &#)*
- `key R_z`: \u200b\n\n · \xa0\n · \xa0 · \ufeff · \n\n\n\n\n\n ·  […]\n\n ·  ($( · ...\n\n  *(init: © · &# · 't · `t · ´t)*
- `query S`:  freaking ·  abound ·  hopefully ·  squarely ·  arguably ·  supposedly ·  vastly ·  largely  *(init:  kinda ·  alot ·  awhile ·  hopefully ·  freaking)*
- `query S_z`:  wohl ·  irres ·  clums ·  filesize ·  alors ·  werd ·  bgcolor ·  unmist  *(init:  alot ·  WE ·  abi ·  seper ·  testimon)*
- `query R`: ...\n\n · ...\n\n\n · ...\n · â · Â · Ã ·  â ·  […]\n\n  *(init: 's · \x92 · \'" · 'am · 't)*
- `query R_z`: ...\n\n · â · ...\n · ...\n\n\n · Ã · Â ·  â · ......\n\n  *(init: 's · \x92 · \'" · 'am · 't)*

**Top keys:**

-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
- , 2013, with Disney Infinity and the⟪ train⟫ doesn't
-  such a compelling show. Yes, it is the⟪ train⟫ wreck that
-  this feature may be one of the best uses of⟪ game⟫ mechanics online
- Y⏎Site Menu ▼⏎⏎Crimes Against⟪ Tour⟫ists⏎⏎
-  0 1 4 Each location features a⟪ schedule⟫ and score
- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  that appeal to parents frst by id⟦en⟧  →   achievements. Additionally, the res⟪-⟫ t  (0.55, h3)
-  The easiest way to spot a LinkedIn spam⟦mer⟧  →   likely to endorse others. There⟪â⟫€™  (0.95, h3)
-  Of The Week (August 3,⟦ ⟧  →   (August 3, ⟪201⟫3  (0.71, h3)
-  a couple of attacks which made headlines in⟦ ⟧  →   2018⏎⏎As ⟪201⟫8  (0.43, h3)
-  onto your blog.⏎3. Answer the⟦ ⟧  →   of November 1st ⟪201⟫5  (0.51, h3)
-  turn to police because we want safety and⟦ justice⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.86, h3)

#### L14 kv1 c23 (head h3) — work 0.049, rate 0.555 | cos(k, init)=0.39, cos(q, init)=0.60, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  García ·  outfile ·  Psychiat ·  🙂\n\n ·  décor ·  Viktor ·  CORPOR ·  cybersecurity  *(init: ５ · """\r\n\r\n · """\n\n · ')\r\n\r\n · $\\)*
- `key S_z`:  García ·  Warsaw ·  [\\ · FSIZE ·  Psychiat ·  {}\\ ·  outfile · _FMT  *(init: =` · ８ ·  '-- · $\\ ·  şi)*
- `key R`:  \u200b\u200b · –– · lots · ’ ·  and · â ·  enough ·  such  *(init: ️ · amp · +_ · '- · enas)*
- `key R_z`: –– ·  being ·  attempting ·  such · cape · — · lots · visual  *(init: +_ · '- · _" · ') · ']()*
- `query S`:  abound ·  freaking ·  largely ·  supposedly ·  basically ·  frankly ·  arguably ·  mainly  *(init:  abound ·  freaking ·  kinda ·  angst ·  vehement)*
- `query S_z`:  spiel ·  guts ·  thereof ·  mucho ·  palate ·  infancy ·  meanwhile ·  itself  *(init:  mmap ·  colormap ·  viz ·  selv · _iface)*
- `query R`:  \xad ·  â ·  ― · в · Â · â · \xad · ‚  *(init:  -- ·  — · — · -- · –)*
- `query R_z`:  \xad · в ·  ― ·  â · Â · â · \xad · ‚  *(init:  -- ·  — · — · -- · –)*

**Top keys:**

- ., localized vs. multistate clusters). Even⟪ <⟫100%
-  hunters are far more likely to endorse others. There⟪â⟫€™s
- . More importantly, understand that managing a data portfolio⟪–⟫muchlike
-  in their body? ⏎⏎Without a police presence⟪–⟫without an
-  my view is a woman crying tears of blood.⏎⏎⟪「⟫ Why aren
-  Internet. Banners, pop-ups, dubious email⟪ …⟫ all spam
-  $34 billion worth of US goods, including.⟪ Forex⟫ statistics.
-  and rosehill. Not to mention players here before⟪ Burke⟫ arrived such

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  I personally reject about 75% of⟦ people⟧  →   likely to endorse others. There⟪â⟫€™  (0.97, h3)
- istic at the same time.⏎⏎A:⟦ Look⟧  →   The different counties and incorporated areas⟪ …⟫ everyone  (0.58, h3)
-  higher proportion of deaths; notable examples included⟦ Ecuador⟧  →  , during the period 199⟪120⟫18  (0.78, h3)
-  the enlightened self-interest of those who make⟦ it⟧  →  There are two kinds of propaganda⟪ —⟫ rational  (0.91, h3)
-  being Bitcoin and Ethereum the most recognized.⏎⏎⟦Meanwhile⟧  →  Blah, blah, blah⟪ …⟫ They  (0.47, h3)
- . I mean he did do something stupid⟦.⟧  →      And the story continues.⟪ ♥⟫Listening  (0.86, h3)

#### L14 kv1 c81 (head h3) — work 0.047, rate 0.445 | cos(k, init)=0.35, cos(q, init)=0.60, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`: """\r\n\r\n · '\r\n\r\n ·  ## · ')\r\n\r\n · ......\n\n · "\n\n\n · '''\n\n · '\n\n\n  *(init: µ · """\n\n\n · 119 · ############################################################ · "]=)*
- `key S_z`:  ## · '\r\n\r\n · '} ·  ### · '\n\n\n · ## · +'& · '})  *(init: -= · µ · HttpResponse · Posted · }\\)*
- `key R`: ️ · &, · /% · /OR · đ · ¦ · quo · //'  *(init: nels ·  ...\n ·  ?\n · (...)\n ·  ·)*
- `key R_z`: //' · ️ · &, · /% ·  given ·  Piet · /* · _(  *(init:  ?\n · (...)\n · \tsp · âm · lld)*
- `query S`:  ppl ·  HUGE ·  lol ·  activism ·  yeah ·  MANY ·  aka · ’all  *(init:  stuff ·  info ·  guy ·  alot ·  yeah)*
- `query S_z`:  lol ·  personne · .buf ·  ça ·  colormap ·  exemple ·  collider ·  tostring  *(init:  refs · .pc ·  ][ ·  usize ·  .')*
- `query R`: ¦ ·  ................................ ·  ___ ·  . ·  < ·  ## ·  #{ ·  {{  *(init:  ... ·  ...\n ·  .. · ...\n · ...)*
- `query R_z`: ¦ ·  << ·  . ·  <> ·  ................................ ·  #{ ·  ## ·  ___  *(init:  ... ·  .. ·  ...\n · .. ·  [...])*

**Top keys:**

-  hinting at the joys of a Christmas to come⟪?⏎⏎⏎⟫Of course
- atari⏎⏎Would love a comment every so often⟪ <<⟫⏎⏎Sh
-  on common values, deep friendship and mutual respect.⏎⏎⏎⟪ ⟫ • United
-  Sortie⏎⏎We are finally doing something evil-like⟪.⏎⏎⏎⟫It is
-  of this Issue⏎⏎⏎Page 29 of 75⟪⏎⏎⟫2 
- 20:21⏎⏎    And the story continues.⟪ ♥⟫Listening to
-  burrp, I mean thank you, Indian Idol⟪!⏎⏎⏎⟫megan
- ⏎Add New Page⏎Add New Page Talk0⟪⏎⏎⏎⟫Transpersonal

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- -04-20 20:21⟦⏎⏎⟧  →  -20 20:21⟪⏎⏎⟫     (0.40, h3)
-  S. Truman extended recognition to the new⟦ state⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.65, h3)
- . I've reposted it below.⏎⏎⟦ ⟧  →   reactions⏎⏎comments (7)⏎⏎⟪ ⟫ •  (0.81, h3)
-  condition in which things are happening or being⟦ done⟧  →   the action/activity conundrum⟪.⏎⏎⏎⟫1  (0.42, h3)
- ? When someone peppers their profile with words⟦ like⟧  →   likely to endorse others. There⟪â⟫€™  (0.87, h3)
-  packets, if each packet weighs 1⟦kg⟧  →  age is still there) ?⟪⏎⏎⏎⏎⏎⏎⏎⟫A  (0.20, h3)

#### L14 kv1 c40 (head h2) — work 0.027, rate 0.412 | cos(k, init)=0.13, cos(q, init)=0.78, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`: ‘s · …the ·  unfortunately ·  aforementioned ·  squarely ·  Unfortunately ·  understandably ·  entire  *(init:  myst ·  someone ·  somewhere ·  intent ·  initiative)*
- `key S_z`: (The ·  Meanwhile · 该 · …the ·  severed · _' ·  meanwhile ·  THEIR  *(init:  kullan ·  sponsored · .iteritems ·  lebih ·  merc)*
- `key R`:  entirety ·  aforementioned ·  entire ·  latest ·  most ·  brightest · \x80\x99 ·  slightest  *(init:  own · \x92 · \x80\x99 · ´ · ’)*
- `key R_z`:  most ·  brightest ·  aforementioned ·  entirety ·  widest ·  entire ·  safest ·  newest  *(init:  own · \x92 · ´ · mits · \x80\x99)*
- `query S`: 】【 · writers ·  freaking ·  earned ·  stumble · )— ·  damning ·  ignorant  *(init: “\n\n · ） · \u200b\n\n · !!!!\n\n · 】)*
- `query S_z`: writers · “ · )— · ]- · — · 】【 · 】 · enderror  *(init: ()[" · writers · ":{" · “ · [/)*
- `query R`: The · At · Be · If · As · not · Is · Not  *(init: The · St · An · Be · Do)*
- `query R_z`: If · As · At · The · not · Not · What · Is  *(init: St · Im · Com · Bo · An)*

**Top keys:**

-  American President Truman extended recognition to the new state,⟪ the⟫ beginning of
-  was ringing right inside my head. Being greeted in⟪ the⟫ morning by
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  Week (August 3, 2013)⏎⏎⟪The⟫ summer is
-  thought the following claim sounds bit out of character.⏎⏎⟪The⟫ Gandhi I
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- inals is changing, becoming increasingly invisible, menacing and⟪ the⟫ attack surface
- One’s perspective determines how they view the world.⟪ The⟫ speaker or

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  but my head did not bump into anything⟦.⏎⟧  →   phantasm; it is⟪ the⟫ worst  (0.44, h2)
-  Singh is Kinng with an Irish jig⟦.⏎⏎⟧  →  , who instantly appeared embarrassed at⟪ the⟫ welcome  (0.45, h2)
-  the Nazi tyranny and analyzed its methods.⟦ “⟧  →   propaganda. Specifically how propaganda is⟪ the⟫ central  (0.27, h2)
-  a second or two what he's about⟦.⏎⏎⟧  →   this feature may be one of⟪ the⟫ best  (0.28, h2)
-  and read Rita Banerji's book⟦ "⟧  →   then in forums.⏎⏎I suppose⟪ the⟫ claim  (0.32, h2)
-  every eight to ten weeks beginning in March⟦.⏎⏎⟧  →   in April and May, and⟪ the⟫ second  (0.31, h2)

### L14 kv2

#### L14 kv2 c94 (head h5) — work 0.043, rate 0.476 | cos(k, init)=0.31, cos(q, init)=0.67, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  mild ·  deep ·  extreme ·  minimal ·  minimum ·  maximum ·  extremely ·  major  *(init:  accurately ·  swiftly ·  firmly ·  relentlessly ·  severely)*
- `key S_z`: Partial · .Simple ·  partial · _HIGH · final ·  minimum · _least ·  secondary  *(init: IMPLIED ·  accurately ·  Surely ·  similarly ·  SIMPLE)*
- `key R`: mente · most ·  enough · ness · (er · LY · -hearted · ly  *(init: mente · ly · ily · ely ·  enough)*
- `key R_z`: mente · most · (er · -hearted · Enough ·  enough · ened · ening  *(init: mente · ely · ily · WAYS · руг)*
- `query S`:  abound ·  kinda ·  whatsoever ·  freaking ·  somehow ·  hopefully ·  HUGE ·  looming  *(init:  manpower ·  incompetence ·  onslaught ·  endeavors ·  empowerment)*
- `query S_z`:  masih ·  alguna · .iteritems ·  sudah ·  filesize ·  uncomment ·  presume ·  portrays  *(init: .iteritems ·  INTERRUPTION ·  textbox ·  nosotros ·  NotImplementedError)*
- `query R`:  nearly ·  totally ·  overall ·  slightly ·  very · GLOBALS ·  practically · fully  *(init:  literally ·  basically ·  practically ·  almost ·  greatly)*
- `query R_z`:  totally ·  nearly ·  slightly ·  very ·  practically ·  virtually ·  overall · fully  *(init:  literally ·  practically ·  basically ·  virtually ·  almost)*

**Top keys:**

- -established relationship exists between increases in crime and tourism;⟪ major⟫ economic crimes
-  not an authentic expression of the beliefs and values the⟪ greater⟫ disruptive the
-  it is unlikely you would die from it. The⟪ general⟫ consensus should
-  females should commit suicide by some grotesque means (⟪true⟫ to his
- edit: I failed you, I’m sorry)⏎⟪Short⟫ note:
- .⏎⏎Instantly Anu Malik narrowed his eyes -⟪ deep⟫ in concentration
-  one person at a time, through 1)⟪ immediate⟫ medical,
-  trash on a 23 man roster. Sorry.⟪ Total⟫ trash,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  machine you want to remote into.⏎⏎An⟦ even⟧  →   were on the network.⏎⏎A⟪ less⟫ secure  (0.82, h5)
- ish) blog post. Also it would⟦ be⟧  →  ?⏎⏎⏎Of course it would be⟪ easy⟫ to  (0.90, h5)
- ⏎You are very active Higher You are⟦ inactive⟧  →   Needs⏎You are very active⟪ Higher⟫ You  (0.57, h5)
- ril has outgrown her whiny phase⟦.⟧  →   is Avril Lavigne?⟪ Short⟫ answer  (0.45, h5)
-  or concentrating. It can have can have⟦ long⟧  →  . It can have can have⟪ long⟫ term  (0.94, h4)
-  Shin•Seishun Sonomono⟦ (⟧  →   Wakatte Kurenai (⟪Less⟫ Vocal  (0.38, h5)

#### L14 kv2 c77 (head h5) — work 0.041, rate 0.528 | cos(k, init)=0.22, cos(q, init)=0.59, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  defective ·  catchy ·  hardcoded ·  faulty ·  predominant ·  vintage ·  instantiate ·  exempt  *(init: High · high ·  High ·  high · Low)*
- `key S_z`:  simp ·  Default ·  subclass · (buff ·  defective · preset ·  exempt ·  furn  *(init: high · High · .High · .high ·  High)*
- `key R`:  &# ·  `` ·  â ·  \\$ ·  ’ · &# ·  ``( ·  erectile  *(init: ening · (er · ened · -hearted · /high)*
- `key R_z`:  &# ·  â ·  `` ·  ’ ·  erectile ·  \\$ ·  ($( · ё  *(init: (er · ening · /small · ened · -hearted)*
- `query S`:  freaking ·  downright ·  rampant ·  mainly ·  largely ·  squarely ·  supposedly ·  mainstream  *(init:  freaking ·  downright ·  basically ·  abound ·  looming)*
- `query S_z`:  petty ·  illegally ·  freaking ·  flurry ·  blindly ·  flawless ·  purely ·  outright  *(init: 稍 ·  whatever ·  above ·  Typical ·  masih)*
- `query R`:  […]\n\n · ++++++++ ·  Little · raft ·  suck ·  Farrell ·  Ultra ·  \u200b\u200b  *(init:  Small ·  Large ·  small ·  Big ·  Petty)*
- `query R_z`:  […]\n\n · ++++++++ ·  Little ·  suck · raft ·  Amazing ·  ...\n ·  Farrell  *(init:  Small ·  Large ·  small ·  Big ·  Petty)*

**Top keys:**

-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
-  the article. I definitely do think solar energy and⟪ tiny⟫ houses go
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  continue the series on game writing on Wednesday, yet⟪ Chuck⟫ Wendig
-  "Tru Society" and their clothing line "⟪Auf⟫stand".
- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
-  a place for both concepts, but a place like⟪ Chuck⟫ E.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  research to figure out how the different pieces⟦ of⟧  →   definitely do think solar energy and⟪ tiny⟫ houses  (0.39, h5)
-  an exegesis of the etymology⟦ of⟧  →   Tibetan term for samatha is⟪ shine⟫y  (0.58, h5)
- ? Would soy balance me out?⏎no⟦ reactions⟧  →   soy balance me out?⏎no⟪ reactions⟫⏎⏎  (0.99, h5)
- share¦improve this question⏎⏎9⟦ Answers⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.66, h5)
-  parents. Sixty-seven percent of consum⟦-⟧  →   Sixty-seven percent of consum⟪-⟫ ers  (0.64, h4)
-  current (DC), stored in a high⟦ eff⟧  →  DC), stored in a high⟪ eff⟫eci  (0.91, h4)

#### L14 kv2 c121 (head h5) — work 0.025, rate 0.515 | cos(k, init)=-0.12, cos(q, init)=-0.09, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  tag ·  Tag ·  bag ·  ship ·  tagging ·  Ship ·  tags ·  bags  *(init: ***** · 500 · 990 · 890 · "]=)*
- `key S_z`: tag · Ship · Tags ·  Ship ·  Tag · .band · (Tag ·  tagging  *(init: _gender · ***** · WITHOUT · imenti · nego)*
- `key R`: uality · ched · relude · omething ·  Former · nt · ain · rd  *(init: FileType · atin · .go ·  (__ · freeze)*
- `key R_z`: uality · AIN · ain · ched · omething · andi ·  duly · ut  *(init:  (__ · FileType · 101 · .go · facts)*
- `query S`: """\r\n\r\n · г · """\n\n · ."""\n · """\n\n\n · """\n · ャ · аг  *(init:  Our ·  our ·  presently ·  abound · Our)*
- `query S_z`: г · olumn · iw · OUNT · vin · ENG · .SP · IB  *(init: Theory ·  Theory ·  Matter · cono · upert)*
- `query R`: ORB · Ã · odie · tabs · izu · ."\' · ATCH · -  *(init: Lower ·  Lower ·  lower · lower · upper)*
- `query R_z`: INV · ."\' ·  obl · produ ·  ARISING · tabs · ASURE · ORB  *(init: Lower ·  Lower ·  lower ·  upper · lower)*

**Top keys:**

-  for your nominees.⏎So here goes!⏎⏎The Book⟪ Travel⟫ers Questions
- 34 days previous was 33 and I don't⟪ ov⟫ulate till
-  amount of data(All subfolders) from one⟪ imap⟫ server to
-  Guillermo has been producing high quality products, mainly⟪ chairs⟫ and tables
- ’s interest in mind, practice “other-oriented”⟪ speech⟫ and thereby
-  August, it concluded a secret deal with Colombian President⟪ Uri⟫be,
- ’s definition of propaganda:⏎⏎There are two kinds of⟪ propaganda⟫ — rational
-  house. What are you getting into by installing solar⟪ panels⟫? How

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  are on⏎⏎What's Happening⏎⏎⟦The⟧  →  The⟪ Biggest⟫ Stories  (0.97, h5)
-  FIN 571 Guillermo Furniture Store Concepts⟦ Paper⟧  →  illermo Furniture Store Concepts Paper⟪ FIN⟫   (0.72, h5)
-  year. These reach adulthood from early June⟦ to⟧  →   year. These reach adulthood from⟪ early⟫ June  (0.77, h5)
-  of their Indiegogo project for⟦ "⟧  →  Crowdfunding Project to Make⟪ Better⟫ Youtube  (0.85, h5)
- ishun Sonomono (Subculture⟦ edition⟧  →   Hobo Brazil (Brazil edition⟪ only⟫)⏎  (0.68, h5)
- ostasis⏎⏎Each cell must keep⟦ millions⟧  →  ⏎⏎Each cell must keep⟪ millions⟫ of  (0.85, h5)

#### L14 kv2 c82 (head h4) — work 0.016, rate 0.471 | cos(k, init)=0.23, cos(q, init)=0.39, cos(k, q)=+0.48

**Lens reads (trained; init in parentheses):**

- `key S`: Ross · \']." · .”\n\n\n\n · Ros · .$$ · ]'). ·  Ross · ++.  *(init: etri · -ar · far · eri · umn)*
- `key S_z`: ")] · .$$ · ).* · \\\\. · ))] · Ross · }". · ]').  *(init: =-=- · paramref · etri · ,:, · [:,:,)*
- `key R`:  though ·  although · \ufeff · Â · though · â · ât · Outside  *(init:  though ·  although ·  preferably · though ·  respectively)*
- `key R_z`:  though ·  although · Outside ·  however · ité ·  indeed · though · ícia  *(init:  although ·  though ·  preferably · though · with)*
- `query S`:  freaking ·  hugely ·  abound ·  somehow ·  downright ·  looming ·  supposedly ·  wildly  *(init:  folks ·  somewhat ·  visitor ·  crew ·  pretty)*
- `query S_z`:  pew ·  unmist ·  sightings ·  Abrams ·  wohl ·  blames ·  Somehow ·  wreak  *(init:  observer ·  work ·  brows ·  bem · vis)*
- `query R`:  though ·  however ·  Partial ·  Though · though ·  either ·  partial ·  because  *(init:  though ·  Though · though · Though ·  tho)*
- `query R_z`:  though ·  however ·  Partial ·  Though · though ·  either ·  because ·  here  *(init:  though ·  Though · Though · though ·  tho)*

**Top keys:**

-  can take to address the problem and to evaluate responses⟪.⟫ The guide
-  and we both had a vision to change the world⟪.⟫ Then we
-  would’ve been amazing if she lead the entire time⟪.⟫  It
- . There is no right to free speech at work⟪ (⟫unless it
-  just treating the symptoms, leaving the gaping wound untouched⟪.⟫ A strategic
-  of the command sends shivers down their spines⟪.⟫ They ⏎
- "Youtube just changed their layout again," said Carey⟪.⟫ "And
-  response. So you get both. Lucky you.⟪ (⟫edit:

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  it would not be a disaster for China⟦,⟧  →   not be a disaster for China⟪,⟫ mainly  (0.22, h4)
-  around to leech off Activision anymore⟦,⟧  →   leech off Activision anymore⟪,⟫ CEO  (0.24, h4)
-  or flowering plants, and are easily confused⟦,⟧  →   plants, and are easily confused⟪,⟫ but  (0.74, h4)
-  cases, everything about their profiles is suspect⟦,⟧  →   everything about their profiles is suspect⟪,⟫ including  (0.19, h4)
-  least one person from Napanee has⟦,⟧  →   person from Napanee has⟪,⟫ huh  (0.12, h4)
-  change are not felt equally around the globe⟦,⟧  →   not felt equally around the globe⟪,⟫ with  (0.62, h4)

### L14 kv3

#### L14 kv3 c69 (head h6) — work 0.099, rate 0.461 | cos(k, init)=0.36, cos(q, init)=0.71, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`: Ak ·  Gel · Gran ·  ipc ·  polymer · Titan ·  Turbo ·  cocoa  *(init: 111 · """\n\n\n · En · ".\n\n\n\n · 112)*
- `key S_z`:  ipc · .pb · .pa · Ajax · templ · /grpc · .validators ·  pylab  *(init: antis · (mon · conda · 106 · .”\n\n\n\n)*
- `key R`:  &# · \x08 ·  \\$ · â · \\_ ·  `` ·  ``( · ё  *(init: igure ·  Territory · .unbind · acci · /cop)*
- `key R_z`: â · ё · \x08 ·  \\$ · ât ·  ($( · igure · î  *(init:  Territory · igure · /cop · .unbind · 6)*
- `query S`:  freaking ·  abound ·  looming ·  eclectic ·  downright ·  vastly ·  petty ·  supposedly  *(init:  freaking ·  petty ·  vastly ·  looming ·  abound)*
- `query S_z`:  mest ·  pew ·  spoof ·  fart ·  pimp ·  clown ·  poder ·  pel  *(init:  stutter ·  stagnant ·  petty ·  impass ·  impecc)*
- `query R`:  bil ·  ICE ·  ect · ICE ·  tomb ·  pol · unks ·  practically  *(init:  Marsh ·  IPC · ilit · imiento ·  bil)*
- `query R_z`:  bil ·  ICE ·  ect ·  practically · ICE ·  tomb · ajaran ·  pol  *(init:  Marsh · StreamReader · ilit ·  IPC ·  bil)*

**Top keys:**

-  social consequences. CHAPTER 20 EMOTION 529⟪ Binary⟫ options 
-  room.⏎When I put on the mask, the⟪ carbon⟫ coating wraps
- . Finally, it provides a number of measures your⟪ agency⟫ can take
-  res- taurants have a reading program and a⟪ Meat⟫head of
-  four times to research clean water and assist an ⟪NG⟫O 
-  this ode to the human spirit unfolds in a Montreal⟪ choir⟫ room at
-  as pulsed-field gel electrophoresis (⟪PF⟫GE)
-  habits for winning. Brian Burke is not a good⟪ GM⟫. Together

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  "I'm a 60% disabled⟦ vet⟧  →  'm a 60% disabled⟪ vet⟫ myself  (0.82, h6)
-  complete. After hatching, the cater⟦pill⟧  →   After hatching, the cater⟪pill⟫ars  (0.69, h6)
-  and rhizomes. These are classified⟦ as⟧  →  . These types are classified as⟪ ep⟫iphy  (0.50, h6)
-  already. In fact... Your existence is⟦ a⟧  →  . And there's always a⟪ loophole⟫ out  (0.84, h7)
-  bodies. 3. Employs hormones⟦,⟧  →  . 3. Employs⟪ hormones⟫,  (0.80, h6)
-  dry and turns into a real ugly-looking⟦ hockey⟧  →   turns into a real ugly-looking⟪ hockey⟫ player  (0.66, h6)

#### L14 kv3 c14 (head h7) — work 0.038, rate 0.425 | cos(k, init)=0.28, cos(q, init)=0.64, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  psychedelic ·  jihadist ·  cortical ·  Viktor ·  cartel ·  fascist ·  artillery ·  plywood  *(init: 940 ·  pursuit ·  Molly ·  Luna · )\n\n\n\n\n\n\n\n)*
- `key S_z`:  Giuliani ·  Guantanamo ·  Hollande ·  salope ·  plywood ·  torpedo ·  Baltic ·  Rohingya  *(init:  Osw ·  Rutgers ·  Ebook ·  diplomacy ·  qemu)*
- `key R`: loff ·  espera · estring · /oct · burg · (Scene · (named · andard  *(init: -sama · incerely · setCurrent ·  anytime ·  Otherwise)*
- `key R_z`: (Scene ·  ''); · gist · -Le · -san · _repr ·  espera · estring  *(init: incerely · -sama · setCurrent ·  Otherwise ·  anytime)*
- `query S`:  freaking ·  aka ·  badass ·  supreme ·  visceral ·  collective ·  amongst ·  gigantic  *(init:  freaking ·  abound ·  arguably ·  somehow ·  looming)*
- `query S_z`:  Shia ·  Ebola · asonic ·  vf ·  inflater ·  VIA ·  raspberry ·  PSA  *(init:  speculative · contained ·  rapport ·  QPixmap ·  onwards)*
- `query R`: adies · (-- ·  gossip ·  #{ ·  Ramos · iro · lets · Selector  *(init:  the · і · ouce · ITA · 【)*
- `query R_z`: adies · (-- ·  gossip · theless ·  Ramos ·  #{ · iro · Selector  *(init:  the · і · ouce · 【 ·  General)*

**Top keys:**

-  • Drill⏎⏎Total Cost: $140⏎⏎C⟪ubby⟫ inspiration⏎⏎
-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
-  -- Recent acquisitions between major players such as Speedway,⟪ Hess⟫, Sun
- . They ⏎      hope that one day, the⟪ QB⟫.EXE
-  to confirm this point I have to buy and read⟪ Rita⟫ Baner
-  too.⏎⏎Take last Saturday for instance. Both hosts⟪ Huss⟫ain and
- Luna Moth⏎Male Luna Moth,⟪ Megan⟫ McCarty

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the family Saturniidae, sub⟦family⟧  →  ⏎Male Luna Moth,⟪ Megan⟫ McC  (0.41, h7)
-  is to browse people's profiles. Consider⟦ Todd⟧  →   as much by Business Editor Todd⟪ Wass⟫erman  (0.73, h7)
-  worst offseason decisions, especially when a guy⟦ like⟧  →   36-year old Jamey⟪ Carroll⟫ has  (0.28, h7)
- )⏎  7. Otona⟦ wa⟧  →  2. Otona wa⟪ Wak⟫atte  (0.55, h7)
- 4 is no exception to this rule.⏎⏎⟦K⟧  →  prachaunish, K⟪uld⟫ip  (0.75, h7)
- I can't pick just one. Anything⟦ by⟧  →   fan-girl point of view,⟪ Kas⟫ie  (0.66, h7)

#### L14 kv3 c66 (head h7) — work 0.025, rate 0.479 | cos(k, init)=0.34, cos(q, init)=0.41, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`:  Pre ·  cyber ·  CHILD ·  black ·  Pros ·  Black ·  pos · Pre  *(init:  Fe ·  iron ·  Ja · Fe ·  Ke)*
- `key S_z`: \tpos ·  Pos ·  coords · \tcom · /com ·  Pre ·  PRE ·  CHAR  *(init:  Fe ·  Ja ·  Queen ·  Ke ·  iron)*
- `key R`: edException · ?\n\n\n\n · chain ·  <![ · variant · &# ·  (** ·  tert  *(init: -Fi · imap · velle · air · aldi)*
- `key R_z`: vars · edException · variant ·  smack · air · chain ·  tert · さい  *(init: -Fi · imap · velle · air · taire)*
- `query S`:  rampant ·  blatantly ·  badass ·  downright ·  freaking ·  blatant ·  looming ·  radically  *(init:  badass ·  freaking ·  looming ·  speculative ·  propaganda)*
- `query S_z`:  swagger ·  taboo ·  glitch · /widget ·  stutter ·  wilt ·  traumat ·  outlaw  *(init: stackoverflow ·  Tantra ·  bottleneck ·  Bangalore ·  Podesta)*
- `query R`:  █████ · ■ · .loads · Sm · ORTH · 件 · kehr · .dr  *(init: mage · .arc ·  Techn · ———— ·  Chef)*
- `query R_z`: .loads · Sm · -ios · ■ ·  █████ · .PL · pole · 件  *(init: mage · .arc ·  Chef ·  Techn · nell)*

**Top keys:**

-  copy the desired format.⏎⏎EID Johnson JR.⟪ Es⟫cherich
-  social consequences. CHAPTER 20 EMOTION 529⟪ Binary⟫ options 
-  year’s Master of Man, hence the similar title⟪.sm⟫oke⏎⏎
- This is the start of the US-China trade war⟪ Us⟫ china trade
-  Luna Moth, Megan McCarty141.jpg⏎⟪Act⟫ias l
-  unselfishly and achieve great heights beyond imagination.⟪ Tr⟫u Def
-  LinkedIn.⏎⏎The best way to appreciate the value of⟪ End⟫orsements
-  the Uranus transit.⏎⏎Some common manifestations of ⟪ด⟫ูด

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  inhibit your authentic self is going to be⟦ disrupted⟧  →  .⏎⏎Some common manifestations of ⟪ด⟫ู  (0.17, h7)
-  March 23 announced plans for retaliatory⟦ tariffs⟧  →   Us china trade war start.⏎⏎⟪Us⟫ china  (0.33, h7)
-  are entirely different animals. –  Shel⟦agh⟧  →   –  chrisaycock⟪ Jan⟫   (0.96, h7)
- , " I feel it has NO PLACE⟦ in⟧  →   by other compilers, aside from⟪ QB⟫.  (0.42, h6)
- andsons4with him for over sixteen⟦.⟧  →  .⏎⏎haagandsons8⟪Ha⟫ag  (0.20, h6)
-  of clean air. The house was on⟦ fire⟧  →  ⏎⏎Predator of Flame⏎⏎⟪Laura⟫ a  (0.39, h7)

#### L14 kv3 c101 (head h7) — work 0.021, rate 0.384 | cos(k, init)=0.27, cos(q, init)=0.45, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  blockbuster ·  crappy ·  badass ·  crunchy ·  hefty ·  squarely ·  classy ·  psychedelic  *(init:  everybody ·  splitted ·  somebody ·  utilise · _customer)*
- `key S_z`:  blockbuster ·  collider ·  arcade ·  {}. ·  cartel · ，《 ·  capacitor · clinic  *(init:  splitted · _customer · (customer ·  Emit · [item)*
- `key R`: `` ·  &# · \x08 ·   \n  \n · \text · <!-- ·  `` ·  Shutterstock  *(init: iosa · brace · other · minus · wand)*
- `key R_z`: `` ·  Some ·  Shutterstock ·   \n  \n ·  Also ·  Though · \x08 ·  Shel  *(init: brace · pictured · iosa · minus ·  quelque)*
- `query S`:  abound ·  supposedly ·  freaking ·  squarely ·  largely ·  mostly ·  arguably ·  looming  *(init:  squarely ·  blatant ·  rampant ·  badass ·  freaking)*
- `query S_z`:  suede ·  sightings ·  respawn ·  smelling ·  swinger ·  smell ·  spoof ·  miser  *(init:  spray ·  Rpc ·  tattoo ·  sprayed ·  redeem)*
- `query R`:  catcher · conti ·  Occasionally · consts · Decl · Extras ·  cid ·  outdoors  *(init:  payable ·  rumored · \\xa · stalk ·  Hawkins)*
- `query R_z`:  catcher ·  Occasionally · consts · conti ·  cid · Extras · Decl · ер  *(init:  payable ·  rumored · stalk · \\xa ·  blackmail)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  Sortie⏎⏎We are finally doing something evil-like⟪.⏎⏎⏎⟫It is
- Twenty-Nine Medical Causes of “Schizophrenia⟪”⏎⏎⟫Excerpt
-  But they are mourning his loss of "free speech⟪."⏎⏎⏎⟫Yeah,
- Gandhi, the patron saint of misogynists⟪⏎⏎⟫This article
- ⏎Add New Page⏎Add New Page Talk0⟪⏎⏎⏎⟫Transpersonal
- . Peak⏎⏎The Problem of Crimes Against Tourists⟪⏎⏎⟫This guide
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  on machines and material (in rupees⟦)?⟧  →  age is still there) ?⟪⏎⏎⏎⏎⏎⏎⏎⟫A  (0.21, h7)
-  fighting but I think there is more to⟦ come⟧  →      And the story continues.⟪ ♥⟫Listening  (0.59, h7)
- ? Is there a sustainable maintenance schedule?⏎⟦ ⟧  →  .⏎⏎Ask the Following Questions:⏎⏎⟪ ⟫ •  (0.22, h6)
- iculous Thing I’ve Heard⟦⏎⏎⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.65, h7)
-  scared? Why won’t you leave?⟦ ⟧  →   woman crying tears of blood.⏎⏎⟪「⟫ Why  (0.49, h7)
-  of data that covers different market cycles.⏎⟦ ⟧  →   start with the following points:⏎⏎⟪ ⟫ •  (0.16, h6)

### L14 kv4

#### L14 kv4 c38 (head h9) — work 0.036, rate 0.549 | cos(k, init)=0.12, cos(q, init)=0.45, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`:  heavy ·  herd ·  hefty ·  hype ·  heel ·  heav · heavy ·  sheer  *(init: ]\r\n\r\n · ]\r\n · Connection · }\n\n\n · }\r\n\r\n)*
- `key S_z`:  heav ·  herd ·  heuristic ·  shear · (raw · (light ·  allergy ·  Heal  *(init: (connection · connections ·  connections · (arguments ·  Connections)*
- `key R`:  &# ·  ($( ·  â ·  \\$ · \x08 ·  `` · &# · \\_  *(init: sst · ial · yas ·  [[] · IONS)*
- `key R_z`:  ($( ·  &# ·  â ·  \\$ ·  (\\ · â ·  [= · ё  *(init:  [[] · /history · sst · yas · eral)*
- `query S`:  freaking ·  purely ·  abound ·  looming ·  mainly ·  downright ·  weird ·  supposedly  *(init:  freaking ·  purely ·  basically ·  very ·  mainly)*
- `query S_z`:  beige ·  airy ·  sole ·  raw ·  mere ·  petty ·  alleged ·  our  *(init: their ·  our ·  very ·  shear ·  Our)*
- `query R`:  ..."\n · ntity · consts · GLOBALS ·  hundred · ++++++++ · oph · (er  *(init: isha ·  two · -one ·  paper · imentary)*
- `query R_z`:  ..."\n · ntity · consts ·  hundred · ++++++++ · GLOBALS · oph · (er  *(init:  two · -one ·  paper · isha · imentary)*

**Top keys:**

-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
-  done.⏎⏎⏎If we equate teaching and learning in⟪ HE⟫ to a
-  ▼⏎⏎Crimes Against Tourists⏎⏎Guide⟪ No⟫.26
-  keep your audience’s interest in mind, practice “⟪other⟫-oriented”
-  title.smoke⏎⏎Predator of Flame⏎⏎Laura⟪ a⟫woke to
-  the article. I definitely do think solar energy and⟪ tiny⟫ houses go
-  I turn and run off in the direction of the⟪ news⟫ tower.⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  share predicts higher levels of product innova⟦-⟧  →   higher levels of product innova⟪-⟫ t  (0.96, h9)
-  appeal to parents frst by iden⟦-⟧  →   parents frst by iden⟪-⟫ t  (0.94, h9)
-  it above the music, but his body⟦ he⟧  →   the music, but his body⟪ he⟫aved  (0.96, h9)
- , neededReplication, pendingCreates,⟦ heart⟧  →  Replication, pendingCreates,⟪ heart⟫be  (0.68, h9)
- s blood flow to the brain. An⟦ an⟧  →   flow to the brain. An⟪ an⟫oxic  (0.95, h9)
-  trained up on this because this is my⟦ ⟧  →   on this because this is my⟪ ⟫1  (0.96, h9)

#### L14 kv4 c34 (head h8) — work 0.023, rate 0.484 | cos(k, init)=0.21, cos(q, init)=0.50, cos(k, q)=+0.32

**Lens reads (trained; init in parentheses):**

- `key S`:  psychedelic ·  criminal ·  automation ·  authoritarian ·  colonial ·  transformative ·  regulatory ·  blockbuster  *(init:  character ·  computer ·  network ·  instrument ·  artist)*
- `key S_z`:  colonial ·  Colonial ·  residential ·  plastic ·  fluorescent ·  conditional ·  criminal ·  Conditional  *(init:  character ·  operator ·  record ·  computer · .resource)*
- `key R`: ization · ized · izing · ly · isation · son · ities · ity  *(init: liness · ability · ovich · sto · ele)*
- `key R_z`: ization · izing · isation · ized · some · ly · son · ities  *(init: liness · ovich ·  Forgot · equal · sto)*
- `query S`:  freaking ·  blatantly ·  kinda ·  blatant ·  abound ·  downright ·  vastly ·  badass  *(init:  plentiful ·  vastly ·  rampant ·  freaking ·  worldly)*
- `query S_z`:  pathetic ·  blatant ·  kinda ·  atroc ·  applaud ·  petty ·  freaking ·  negro  *(init:  commod · imagin ·  tempor ·  marital ·  pelvic)*
- `query R`:  programming · illi ·  anyway ·  qualche ·  earnest ·  Fucking ·  practically ·  bil  *(init: structural ·  connectivity · illi ·  governance ·  structural)*
- `query R_z`:  programming · illi ·  qualche ·  anyway ·  indiv ·  Fucking ·  pres ·  bil  *(init: structural ·  connectivity · illi ·  governance ·  belle)*

**Top keys:**

-  social consequences. CHAPTER 20 EMOTION 529⟪ Binary⟫ options 
-  that nothing should be done for the poor on a⟪ political⟫/structural
-  Let's talk about the recent past.⏎⏎So much⟪ financial⟫ news,
-  person at a time, through 1) immediate⟪ medical⟫, financial
- yno nipples fat inverted fat always monitor to measure⟪ medical⟫ health before
- actions, Regulations and Compartmentalization⏎⏎Ac⟪ademic⟫ article⏎
-  for an engaging young couple, who happen to have⟪ intellectual⟫ disabilities.⏎⏎
-  fact that my worldly desire has taken its form on⟪ Earth⟫.⏎⏎I

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- It's rare that one week brings so⟦ much⟧  →   the recent past.⏎⏎So much⟪ financial⟫ news  (0.77, h8)
- a wa Wakatte Kurenai (⟦Less⟧  →   Go! Rock Lee (Less⟪ Vocal⟫)⏎  (0.56, h8)
- al agencies.⏎⏎And if they aren't⟦ public⟧  →   the NBA were a quasi-government⟪al⟫ agency  (0.16, h8)
-  there's demand; it's about the⟦ red⟧  →   demand; it's about the⟪ red⟫ tape  (0.50, h8)
- LIFE. 43 pages.⏎Ac⟦ademic⟧  →  . 43 pages.⏎Ac⟪ademic⟫ literature  (0.50, h8)
-  not knowing your time and space in pro⟦ sports⟧  →   your time and space in pro⟪ sports⟫.  (0.50, h8)

#### L14 kv4 c69 (head h9) — work 0.017, rate 0.478 | cos(k, init)=0.13, cos(q, init)=0.48, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`: Her ·  Her · His ·  her ·  His · Their ·  his · their  *(init: >The ·  The · -the · .The · _the)*
- `key S_z`: his · Her · His ·  Her · Their ·  His ·  his ·  her  *(init: _the · >The ·  The · -the · ,the)*
- `key R`: /her ·  dreaded · xious · /disable · -way · odore ·  specialised · thing  *(init:  same ·  slightest · odor ·  easiest ·  following)*
- `key R_z`:  dreaded · editary · ToMany · -called · Portrait · xious · quals · /her  *(init:  following ·  slightest ·  easiest ·  same · odor)*
- `query S`:  somehow ·  purely ·  solely ·  rightly ·  wholly ·  abound ·  sadly ·  kinda  *(init:  abound ·  MANY ·  HUGE · ’all ·  beware)*
- `query S_z`:  ours ·  shear ·  noe ·  heel ·  Said ·  behave · yet · “Our  *(init:  Allison ·  noe ·  teh ·  toute ·  zwei)*
- `query R`:  Our ·  Her · 【 ·  our ·  We ·  No ·  Expert · single  *(init:  we ·  our · 我们 · ahren · ours)*
- `query R_z`:  Our ·  We ·  Her ·  No · /she · 【 ·  our · NO  *(init:  we · ahren · 我们 · ours · alles)*

**Top keys:**

-  him from the barbaric deviation of his philosophy.⏎⏎⏎⟪an⟫ilkur
-  Pfeiffer, Ph.D., M.D.⏎⟪Our⟫ grateful acknowledgement
-  is Kinng with an Irish jig.⏎⏎Instantly⟪ An⟫u Malik
-  lurk inside will be erased. There lies,⟪ one⟫ command,
-  Ethics in Communication⏎⏎Back to: Business Management⏎⏎⟪One⟫’s perspective
- Total Cost: $140⏎⏎Cubby inspiration⏎⏎⟪One⟫ feature that
-  the recipe, providing unmatched texture and mouthfeel.⟪ Some⟫ of the
-  enjoyable. It is also the shortest of all.⟪ One⟫ that could

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-       were given these response. "he⟦he⟧  →   given these response. "he⟪he⟫h  (0.73, h9)
-  but such intemperate opinion took the⟦ she⟧  →   intemperate opinion took the⟪ she⟫en  (0.89, h9)
- )⏎⏎1. Go! Go! Here⟦ We⟧  →  . Go! Go! Here⟪ We⟫ Go  (0.36, h9)
-  sidelines. More groanworthy amusement.⟦ ⟧  →   an Irish jig.⏎⏎Instantly⟪ An⟫u  (0.45, h9)
-  advice? Would soy balance me out?⏎⟦no⟧  →   Would soy balance me out?⏎⟪no⟫ reactions  (0.72, h9)
-  understand that the original Greek renders the phrase⟦ "⟧  →   specific reference.⏎⏎3) "⟪No⟫ one  (0.54, h9)

#### L14 kv4 c30 (head h9) — work 0.015, rate 0.403 | cos(k, init)=0.33, cos(q, init)=0.47, cos(k, q)=+0.46

**Lens reads (trained; init in parentheses):**

- `key S`:  freaking ·  squarely ·  eclectic ·  bumper ·  grocery · …the ·  angst ·  abound  *(init: ......\n\n · ???\n\n · ……\n\n · ----\n\n · !!!\n\n)*
- `key S_z`:  {}. · …the ·  (). ·  […] · +. ·  🙂 ·  (?) · "".  *(init: ……\n\n · .*;\n\n · "?>\n · …\n\n\n\n ·  »\n\n)*
- `key R`:  &# · <!-- ·  [...] ·  ...)\n ·  ...\n\n\n\n ·  ... ·  While ·  {...  *(init: Both ·  ** · anter · Given · **)*
- `key R_z`: <!-- ·  Although ·  Because ·  While · Obviously · vak · Although · Because  *(init: Given · “The ·  "** · While · “To)*
- `query S`:  abound ·  freaking ·  hopefully ·  arguably ·  rampant ·  mainly ·  somehow ·  frankly  *(init:  Ahead ·  Today ·  Resolution ·  Restaurant ·  STREET)*
- `query S_z`:  ours ·  either ·  Either ·  own ·  Earlier ·  later ·  younger ·  only  *(init:  STREET · Stamped · Resolve · .Center ·  ARC)*
- `query R`:  some ·  many ·  a ·  several ·  one ·  hundreds ·  dozens · ----------------------------------------------------------------------  *(init: others ·  others · itemap · ever · ând)*
- `query R_z`:  some ·  many ·  several ·  one ·  a ·  hundreds ·  dozens · ----------------------------------------------------------------------  *(init: others ·  others · itemap ·  escalating ·   \n  \n)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- Gandhi, the patron saint of misogynists⟪⏎⏎⟫This article
-  Sortie⏎⏎We are finally doing something evil-like⟪.⏎⏎⏎⟫It is
- 1 4 5 6 18 Next⟪⏎⟫"y
-  together, so don't let this article discourage you⟪!⏎⏎⟫So You
- Twenty-Nine Medical Causes of “Schizophrenia⟪”⏎⏎⟫Excerpt
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  we can do automatically ⏎      without it⟦.⏎⟧  →   do automatically ⏎      without it⟪.⏎⟫       (0.71, h8)
- 4 5 6 18 Next⟦⏎⟧  →  5 6 18 Next⟪⏎⟫"  (0.57, h9)
-  Carey Martell, CEO of the company⟦.⟧  →  ell, CEO of the company⟪.⟫ "  (0.68, h9)
-  items on that Server.⏎⏎Thanks in advanced⟦!!⏎⏎⟧  →   that Server.⏎⏎Thanks in advanced⟪!!⏎⏎⟫share  (0.61, h9)
-  view is a woman crying tears of blood⟦.⏎⏎⟧  →   a woman crying tears of blood⟪.⏎⏎⟫「  (0.26, h9)
-  unknown cause" is a better term.⟦ ⟧  →  " is a better term.⟪ ⟫1  (0.90, h9)

### L14 kv5

#### L14 kv5 c80 (head h11) — work 0.051, rate 0.420 | cos(k, init)=0.26, cos(q, init)=0.63, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  Gl ·  ak ·  suk · Gl ·  gl · dbl ·  Adri ·  Gr  *(init:  Al · Al ·  Ad · En ·  En)*
- `key S_z`: ogl ·  Gl · /gl · dbl ·  suk · .Br · (gl · ков  *(init:  א · א ·  ا ·  Ad ·  Ange)*
- `key R`: 'l · ulators · ulating · ornings · u · ri · ders · Pow  *(init: ponential · istrator · /dis ·  sorts · /ex)*
- `key R_z`: 'l · ulating · Pow ·  Gio · ulators · Evt · PIC · ursively  *(init: /ex · ponential ·  Abe · planation · uator)*
- `query S`:  abound ·  freaking ·  invariably ·  kinda ·  rampant ·  looming ·  supposedly ·  arguably  *(init:  freaking ·  looming ·  purely ·  abound ·  petty)*
- `query S_z`:  domic ·  acknow ·  vive ·  visceral ·  pouvoir ·  vag ·  sui ·  invokes  *(init:  sui ·  pouvoir ·  socio · dbus ·  spinal)*
- `query R`:  suck ·  lingu ·  proportional ·  quasi · omm · aur ·  compreh · rek  *(init: ++++++++ · ponent · structors ·  optical · ajaran)*
- `query R_z`:  suck · omm ·  lingu ·  etc ·  proportional · rek · aur ·  quasi  *(init: ++++++++ · ****\n · ponent ·  optical ·  industrial)*

**Top keys:**

-  axe from the league for a racist rant that was⟪ surre⟫ptit
-  there a website to advise you when best to take⟪ si⟫ and what
-  find work is a good thing, it's not⟪ prov⟫able using
- ADOOP-1269⏎⏎DFS Scalability:⟪ nam⟫enode
- ⏎⏎Winter in Mumbai is something to celebrate. To⟪ sav⟫our and
- . Wampler, PhD⏎In Creole⟪ kap⟫ab 
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
- ers, high-performance athletes⏎  6.⟪ Vig⟫orous activity

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , and non-rational propaganda that is⟦ not⟧  →   in favor of action that is⟪ conson⟫ant  (0.66, h11)
-  more sophisticated for kids, and certainly restaurants⟦ are⟧  →   appeal to parents frst by⟪ id⟫en  (0.31, h11)
-  rain. In case there is a shot⟦ at⟧  →   is not that large enough to⟪ ob⟫lige  (0.28, h11)
-  if you are pregnant or breast-feeding⟦,⟧  →   see how you get on with⟪ par⟫acet  (0.25, h11)
- -governmental agencies.⏎⏎And if they aren⟦'t⟧  →   the league will transform them into⟪ quasi⟫-government  (0.58, h11)
-  didn't have to clean my house pre⟦ and⟧  →  't have to clean my house⟪ pre⟫ and  (0.47, h11)

#### L14 kv5 c18 (head h11) — work 0.046, rate 0.549 | cos(k, init)=0.17, cos(q, init)=0.25, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  exempt ·  acquiring ·  instantiate ·  hive ·  furn ·  inhab ·  fort ·  pervasive  *(init:  don ·  Din ·  didn ·  wasn ·  doesn)*
- `key S_z`:  furn ·  ipc ·  exempt ·  assim ·  fort ·  Stanton ·  acquiring ·  forn  *(init:  don ·  doesn ·  din ·  didn ·  Din)*
- `key R`:  &# ·  â ·  `` ·  ``( · &# ·  \\$ ·  ($( · ât  *(init: 't · ’t · `t · ned · ;t)*
- `key R_z`:  &# ·  â · ât ·  ($( ·  ``( ·  `` · –– ·  \\$  *(init: 't · ’t · `t · ;t · ned)*
- `query S`:  freaking ·  vastly ·  supposedly ·  petty ·  abound ·  downright ·  rampant ·  looming  *(init:  basically ·  freaking ·  stuff ·  kinda ·  supposedly)*
- `query S_z`:  petty ·  spinal ·  spine ·  freaking ·  loosely ·  pov ·  prosper ·  beige  *(init:  lesb ·  lasc ·  ppl ·  scares ·  Pais)*
- `query R`: consts · ajaran ·  […]\n\n ·  gover · \\xa ·  instruct ·  ...\n ·  Amazing  *(init:  cannot ·  never ·  wouldn ·  suck ·  couldn)*
- `query R_z`: ajaran · consts ·  instruct · \\xa ·  Amazing · omm ·  suck · Clickable  *(init:  cannot ·  never ·  wouldn ·  suck ·  didn)*

**Top keys:**

- . Finally, it provides a number of measures your⟪ agency⟫ can take
-  done.⏎⏎⏎If we equate teaching and learning in⟪ HE⟫ to a
-  headquarters.⏎⏎At the headquarters, I change into the⟪ combat⟫ant suit
-  copy the desired format.⏎⏎EID Johnson JR.⟪ Es⟫cherich
- ynecomastia breast growth⏎⏎Physiologic⟪ g⟫ynecom
-  roar⏎A few black feathers landed on top of⟪ Vent⟫us,
-  be chaos.⏎      However, today on the QB⟪ In⟫quirer,
-  Luna Moth, Megan McCarty141.jpg⏎⟪Act⟫ias l

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , I will recommend using PEAR's⟦ Net⟧  →  .⏎⏎You can use PHP_⟪Im⟫ap  (0.51, h11)
-  • Fix Version/s: 0.⟦14⟧  →   2. HADOOP⟪-⟫126  (0.87, h10)
-  which can make a feminine contour. Code⟦ of⟧  →   breast growth⏎⏎Physiologic⟪ g⟫yn  (0.34, h11)
- . Youtube is a search engine, and⟦ video⟧  →   That's more natural for video⟪ discovery⟫,  (0.36, h11)
-  whether a buyer’s offer is reasonable.⏎⏎⟦The⟧  →   to hire a chartered business⟪ val⟫uator  (0.40, h11)
-  of up to 114 mm (⟦4⟧  →   a wingspan of up to⟪ ⟫114  (1.00, h10)

#### L14 kv5 c61 (head h10) — work 0.042, rate 0.419 | cos(k, init)=0.15, cos(q, init)=0.06, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`:  blockbuster ·  crunchy ·  freaking ·  sparkle ·  bumper ·  swarm ·  shimmer ·  goofy  *(init: Res · Re · р ·  re · RR)*
- `key S_z`:  beige ·  comeback ·  devuelve ·  dej ·  deflect ·  crunchy ·  decode ·  slump  *(init:  Rep · .res · RR ·  р ·  RE)*
- `key R`:  &# · `` · \u200b\n\n · &# ·  `` ·  ``` · \ufeff · \x1f  *(init:  R · =r · :r · (IR · (R)*
- `key R_z`:  &# · \u200b\n\n · `` ·  ![ · <!-- · ément ·  Once · \x1f  *(init: =r · :r ·  R · (IR · (R)*
- `query S`:  eclectic ·  crunchy ·  freaking ·  blockbuster ·  downright ·  abound ·  arguably ·  badass  *(init:  Pr · .Pr · RR · Res ·  Arn)*
- `query S_z`:  crunchy ·  epilepsy ·  obesity ·  deform ·  Obesity ·  elabor ·  crackdown ·  CSRF  *(init:  dn ·  Res ·  Rest ·  Restr · Apr)*
- `query R`: --- · ...\n\n · ...\n\n\n · !-- · Spoiler ·  ``` · upy ·  ---  *(init: imar · otte · DER ·  accuses · ereo)*
- `query R_z`: --- ·  Although · Spoiler ·  Nevertheless · !-- ·  Moreover ·  nevertheless · although  *(init: ition · SIM · sn · imar ·  accuses)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- Site Menu ▼⏎⏎Crimes Against Tourists⟪⏎⏎⟫Guide No
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- Twenty-Nine Medical Causes of “Schizophrenia⟪”⏎⏎⟫Excerpt
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  last year yet was not offered arbitration.⟦ De⟧  →  What's wrong with the Dodgers⟪?⏎⏎⟫After  (0.70, h10)
-  planes to Eastern Europe and ships to the⟦ Black⟧  →  000 to take military training course⟪⏎⏎⟫With  (0.80, h10)
-  far more lax with their standards. What⟦â⟧  →   For LinkedIn's Endorsements⟪⏎⏎⟫David  (0.61, h10)
-  resources. The US has already supported three⟦ cou⟧  →   Oct / Nov 2009⟪⏎⏎⟫Pin  (0.40, h10)
-  solution was discovered through communication with one of⟦ Guill⟧  →  Guillermo Furniture Store Essay⟪⏎⏎⟫Gu  (0.29, h10)
-  the same amount of time. I called⟦ Ha⟧  →   Catch: Haag and Sons⟪⏎⏎⟫Making  (0.34, h10)

#### L14 kv5 c37 (head h10) — work 0.022, rate 0.383 | cos(k, init)=0.56, cos(q, init)=0.94, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`: Thr ·  \u200b\u200b ·  glor ·  Thr ·  (?) ·  slid ·  drastically · thr  *(init: qp · ि ·  xc ·  xn · mn)*
- `key S_z`: Thr · -gradient ·  stati ·  Thr ·  › ·  donn · 约 · (prop  *(init:  xn ·  xc ·  xu · ि · frm)*
- `key R`: 1 · 3 · 5 · 4 · 2 · 8 · 25 · 10  *(init: 1 · 3 · 2 · 4 · 5)*
- `key R_z`: 1 · 4 · 3 · 5 · 25 · 2 · 30 · 50  *(init: 1 · 3 · 4 · 2 · 5)*
- `query S`:  vs ·  Jan · \tv ·  vol ·  Jr ·  nov ·  Capt ·  ev  *(init: \tv ·  vs ·  St · .v ·  inv)*
- `query S_z`:  nov ·  Jan ·  vol ·  Ft ·  Gov ·  vs ·  Gen ·  adj  *(init:  Ft ·  Jan ·  Gov ·  vol ·  adj)*
- `query R`: ½ · .x · .X · ¼ · .xx · . · ¾ · .,  *(init: ½ · .x · ¼ · .X · .)*
- `query R_z`: ½ · .x · .X · ¼ · .xx · . · ., · ./  *(init: ½ · .x · . · ¼ · .X)*

**Top keys:**

-  how much historical daily data would be optimal(bet⟪ ⟫2 weeks
- ceptions of unknown cause" is a better term.⟪ ⟫1.⏎
- .⏎⏎Females lay 100–300 eggs,⟪ ⟫4–
-  is relevant here.⏎⏎5 will be added to the⟪ ⟫1037
- ’s logo onto your blog.⏎3. Answer the⟪ ⟫10 questions
-  means well trained up on this because this is my⟪ ⟫1st
-  for many months); in males during puberty (about⟪ ⟫50 to
- %?⏎⏎⏎⏎⏎⏎⏎One litre of water was mixed to⟪ ⟫3 litres

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of up to 114 mm (⟦4⟧  →   a wingspan of up to⟪ ⟫114  (1.00, h10)
-  ranges from 1.1 to ⟦1⟧  →   from 1.1 to⟪ ⟫1  (0.34, h10)
-  will be the longest in Colombia at ⟦3⟧  →   regional hub for operations. On⟪ ⟫14  (0.30, h10)
-  let loose a belch (at ⟦3⟧  →   loose a belch (at⟪ ⟫3  (0.86, h10)
-  appear on the screen.⏎⏎‘Combatant⟦ No⟧  →   Chapter ¦ Main Page⏎⏎Chapter⟪ ⟫5  (0.34, h10)
- , and Skylanders is now a $⟦1⟧  →   Stories Of The Week (August⟪ ⟫3  (0.44, h10)

### L14 kv6

#### L14 kv6 c11 (head h13) — work 0.052, rate 0.508 | cos(k, init)=0.19, cos(q, init)=0.18, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`:  boast ·  amounted ·  notion ·  bead ·  bake ·  soak ·  facade ·  cornerstone  *(init:  fitted ·  usage ·  utilized ·  cater ·  crafted)*
- `key S_z`:  bead · .case ·  bake ·  bound ·  variant ·  soak ·  Case ·  cue  *(init:  fitted ·  cater ·  fittings ·  mattered ·  usage)*
- `key R`:  &# ·  `` ·  \\$ · \\_ · \\- · &# · \x08 ·  ``(  *(init: @author · tog · fully · <![ ·  mieux)*
- `key R_z`:  &# ·  `` ·  \\$ · \\- · \\_ · ё · mates ·  ’  *(init: @author · tog · <![ ·  mieux ·  synonym)*
- `query S`:  freaking ·  supposedly ·  abound ·  vastly ·  largely ·  arguably ·  mostly ·  basically  *(init:  nowadays ·  dictates ·  basically ·  thereafter ·  abound)*
- `query S_z`:  illegally ·  worldly ·  freaking ·  civilian ·  petty ·  earthly ·  supposedly ·  tribal  *(init:  mantle · .are ·  estar ·  arsenal ·  Mistress)*
- `query R`:  […]\n\n · \\xa ·  \u200b\u200b · king · SEE ·  Amazing ·  suck ·  "\n\n  *(init:  capable ·  able ·  located ·  placed ·  also)*
- `query R_z`: \\xa · SEE · king ·  […]\n\n ·  Amazing ·  \u200b\u200b ·  "\n\n ·  suck  *(init:  capable ·  located ·  able ·  placed ·  designed)*

**Top keys:**

-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
-  Luna Moth, Megan McCarty141.jpg⏎⟪Act⟫ias l
- ADOOP-1269⏎⏎DFS Scalability:⟪ nam⟫enode
- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
-  I turn and run off in the direction of the⟪ news⟫ tower.⏎
-  examining the vari- ables described above in the⟪ Area⟫ arrangement.
-  this feature may be one of the best uses of⟪ game⟫ mechanics online

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  center for the mentally challenged. Remi⟦ (⟧  →   Marion-Rivard and Alexandre⟪ Land⟫ry  (0.76, h13)
- atha and shiney:⏎⏎The Tibetan term⟦ is⟧  →  ymology of śamatha and⟪ shine⟫y  (0.51, h13)
-  with the liberation, and the company raised⟦ its⟧  →   did) with bumping the⟪ share⟫ value  (0.76, h13)
-  and go to school.⏎⏎I attend my⟦ first⟧  →  Chapter 5: My First⟪ Sort⟫ie  (0.60, h13)
-  the love of peat, can reporters⟦ on⟧  →  concerned type on a⟪ message⟫ board  (0.47, h13)
- "People don't search Youtube for veteran info⟦,"⟧  →   but for video sharing," said⟪ Carey⟫ Mart  (0.41, h13)

#### L14 kv6 c120 (head h13) — work 0.045, rate 0.448 | cos(k, init)=0.38, cos(q, init)=0.49, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  trajectory ·  cornerstone ·  publication ·  inventory · \timage ·  registration ·  transaction ·  ticket  *(init: \tmessage ·  message · measurement · (character ·  measurement)*
- `key S_z`: .resource · ventory · .Region · inventory · gorithm ·  inventory · _TEAM · .Rule  *(init: (topic · measurement · (course · message · ,time)*
- `key R`: less · able · -wise · (s · swith · 's · -specific · ’s  *(init: .googleapis · osate · matic · sto · less)*
- `key R_z`: less · -wise · swith · able · z · (s · wise · mates  *(init: .googleapis · osate · -oriented · -based · matic)*
- `query S`:  freaking ·  downright ·  abound ·  looming ·  somehow ·  eclectic ·  rampant ·  blatantly  *(init:  freaking ·  looming ·  basically ·  unfortunately ·  purely)*
- `query S_z`:  marching ·  trickle ·  impecc ·  irres ·  propre ·  unmistak ·  inkl ·  outr  *(init:  civilian ·  semua ·  homemade ·  freaking ·  sebuah)*
- `query R`: ery ·  municipal ·  nighttime ·  whatever ·  regional · oland ·  parental ·  \u200b\u200b  *(init:  technological ·  physical ·  discrete ·  regional ·  multim)*
- `query R_z`: ery ·  \u200b\u200b ·  nighttime ·  regional ·  municipal ·  whatever · oland ·  lots  *(init:  technological ·  physical ·  discrete ·  regional ·  multim)*

**Top keys:**

- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
-  feels like a colic. Most often, sudden⟪ meal⟫-time swelling
-  difference between these two concepts. In this analogy,⟪ activity⟫ is what
-  a 2 week history of chills and non⟪-product⟫ive cough
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
-  illness is small, can be a daunting task.⟪ Management⟫ will always
-  examining the vari- ables described above in the⟪ Area⟫ arrangement.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  about a VPN connection.⏎⏎share¦im⟦prove⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.27, h13)
- , at what frequency.⏎⏎share¦im⟦prove⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.54, h13)
- 'll find more options.⏎⏎share¦im⟦prove⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.52, h13)
-  soy balance me out?⏎no reactions⏎⏎⟦comments⟧  →   me out?⏎no reactions⏎⏎⟪comments⟫ (  (0.55, h13)
-  Up-to-date as you will be,⟦ you⟧  →   cash for pointless supplies that you⟪ donor⟫ actually  (0.64, h13)
-  News -⏎Switch Lights⏎⏎The lights are⟦ on⟧  →  Switch Lights⏎⏎The lights are⟪ on⟫⏎⏎  (0.74, h13)

#### L14 kv6 c73 (head h12) — work 0.034, rate 0.365 | cos(k, init)=0.52, cos(q, init)=0.77, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  hefty ·  (?) ·  theor ·  spotlight ·  derp ·  ($) ·  demo ·  herd  *(init: /\n\n\n · Description ·  illustration · (result · letion)*
- `key S_z`: /demo ·  ($) ·  demo ·  Demo ·  "%. ·  commande · zion · \\:  *(init: -demo · riterion · demo · letion · reaction)*
- `key R`:  &# · 1 · intree · `` · \text · 4 · fully ·   \n  \n  *(init: 1 · 19 · 28 · ally · 200)*
- `key R_z`: 1 · intree · 4 · 5 · 200 · USD ·  &# · ``  *(init: 19 · 28 · 11 · 200 · 12)*
- `query S`:  Seems ·  Doesn ·  glitch ·  heck ·  Looks ·  Didn ·  weird ·  protr  *(init:  Emm ·  Đ ·  Cro ·  Ez ·  Doesn)*
- `query S_z`:  Didn ·  Doesn ·  Looks ·  эт · .How ·  Wouldn ·  Isn ·  Seems  *(init:  Cros ·  Emm ·  Osw · Dep ·  Clim)*
- `query R`: nt · amp · uro · ivo · orta · 为空 · utor · orns  *(init: amp · 1 · 2 · an · 3)*
- `query R_z`: nt · ivo · amp · 为空 · orta · uro · 499 · chn  *(init: amp · nt · 1 · an · 2)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
- August 3, 2013) - News⟪ -⏎⟫Switch Lights
- 's do it!' and then it happened". ⟪⏎⏎⟫Two guys

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  that now has 65K views and⟦ ⟧  →   his upcoming album that now has⟪ ⟫65  (0.52, h12)
- ash let loose a belch (at⟦ ⟧  →   loose a belch (at⟪ ⟫3  (0.69, h12)
-  the Dow Jones industrial average plunged more than⟦ ⟧  →   Jones industrial average plunged more than⟪ ⟫572  (0.79, h12)
-  net income would soar and increase more than⟦ ⟧  →   would soar and increase more than⟪ ⟫400  (0.62, h12)
-  This month in December, we saw over⟦ ⟧  →   in December, we saw over⟪ ⟫500  (0.60, h12)
- ⏎⏎9 Answers 9⏎⏎up vote⟦ ⟧  →   Answers 9⏎⏎up vote⟪ ⟫2  (0.95, h12)

#### L14 kv6 c38 (head h12) — work 0.030, rate 0.483 | cos(k, init)=0.13, cos(q, init)=0.49, cos(k, q)=+0.37

**Lens reads (trained; init in parentheses):**

- `key S`:  Being ·  being ·  Was ·  BE ·  Be ·  Has · Being ·  was  *(init: becca · 方法 ·  Rebecca · äl · gradation)*
- `key S_z`:  BE · が ·  WAS · 为 · は · BE ·  не ·  Be  *(init:  arcpy · becca · achie · acie · ceeded)*
- `key R`: asts · ́ · gets · tems · iland · ister · ses · ils  *(init:  successfully ·  quickly ·  overcome ·  easily ·  safely)*
- `key R_z`: asts · gets · ses · tems · ister · ering · ils ·  globally  *(init:  successfully ·  quickly ·  overcome ·  safely ·  easily)*
- `query S`:  vastly ·  freaking ·  staunch ·  largely ·  abound ·  kinda ·  basically ·  mostly  *(init:  somehow ·  abound ·  hopefully ·  perhaps ·  largely)*
- `query S_z`:  resides ·  bless ·  reside ·  becomes ·  WILL ·  likewise ·  Became ·  MUST  *(init:  ways ·  perhaps ·  how ·  way ·  selves)*
- `query R`: nt ·  undergoing · ’t · 't · /w ·  further · aks · cec  *(init:  able ·  can ·  Can ·  successfully · 能)*
- `query R_z`: nt ·  undergoing · 't · ’t · /w ·  further · aks · cec  *(init:  able ·  can ·  Can ·  successfully ·  Able)*

**Top keys:**

- ermo Furniture Store Concepts Paper Sonora, Mexico was⟪ the⟫ ideal location
-  has been on rampage with his music career. Just⟪ the⟫ past two
-  for "Martell TV", a free mobile application⟪ to⟫ allow Youtube
-  wheels...⏎⏎It's almost as if Taylor Hall is⟪ to⟫ John T
-  is a compliment. He is lacking the skills to⟪ be⟫ a leader
-  is partnering with Regina’s Public and Catholic school boards⟪ to⟫ provide basic
-  disconnected from the bustle and fast-paced lifestyle of⟪ the⟫ modern economy
- , only hinting at the joys of a Christmas⟪ to⟫ come?⏎⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  grateful acknowledgement to the Princeton Bio Brain Center⟦ for⟧  →   to the Princeton Bio Brain Center⟪ for⟫ permission  (0.75, h12)
- , keeping an open mind to what could⟦ be⟧  →   an open mind to what could⟪ be⟫ used  (0.70, h12)
-  want."⏎⏎Warrior Works, a project⟦ to⟧  →  Warrior Works, a project⟪ to⟫ provide  (0.35, h12)
-  in the furniture Industry changes would need to⟦ be⟧  →   furniture Industry changes would need to⟪ be⟫ made  (0.64, h12)
- -interest of those who make it and those⟦ to⟧  →   those who make it and those⟪ to⟫ whom  (0.68, h12)
-  compliment. He is lacking the skills to⟦ be⟧  →   He is lacking the skills to⟪ be⟫ a  (0.60, h12)

### L14 kv7

#### L14 kv7 c43 (head h14) — work 0.067, rate 0.476 | cos(k, init)=0.20, cos(q, init)=0.51, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  LGBTQ ·  looming ·  Mama ·  Busty ·  Jacket ·  paving ·  pioneering ·  Moj  *(init:  neighborhood ·  Neighborhood ·  neighborhoods ·  cornerback · Reset)*
- `key S_z`:  Parkway ·  Yield ·  Nylon ·  Mango ·  Ebook ·  LSTM ·  Lookup ·  mismatch  *(init:  neighborhood ·  Neighborhood · Mixin · ighborhood ·  neighborhoods)*
- `key R`:  &# · &# · \x08 ·  `` ·  \\$ · `` ·  erectile ·  ``(  *(init: xiety · arnation · king · owie · illion)*
- `key R_z`:  &# · \x08 ·  erectile · ё ·  \\$ · &# · ,\\\n ·  ``  *(init: king · xiety ·  hypothesis · arnation · /operator)*
- `query S`:  freaking ·  supposedly ·  abound ·  squarely ·  mainly ·  downright ·  looming ·  arguably  *(init:  freaking ·  officially ·  mainly ·  downright ·  infamous)*
- `query S_z`:  freaking ·  Spacer ·  petty ·  bumper ·  Footer ·  Skinny ·  coffin ·  helpless  *(init:  Footer ·  № ·  Clover ·  Fallout · oland)*
- `query R`: \\xa · raft ·  Eleven · ium · ...\n · ita ·  thumbs · geometry  *(init: modulo ·  G ·  Б ·  W ·  F)*
- `query R_z`: \\xa · raft ·  Eleven · ium ·  thumbs · ita · ++++++++ · geometry  *(init: modulo ·  Б ·  П ·  tox ·  checksum)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  last accessed July 7, 2020,⏎⏎⟪Next⟫ Article:
-  one looks clearly different.⏎⏎He must be from the⟪ Leader⟫ class.
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
- ⏎⏎12,202pages on⏎this wiki⏎⟪Add⟫ New Page
- (Redirected from Luna moth)⏎Jump to:⟪ navigation⟫, search

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  I took clomid :) good luck x⟦⏎⏎⟧  →  ?⏎no reactions⏎⏎comments (⟪7⟫)⏎⏎  (0.60, h14)
- /⏎⏎Other suggestions?⏎⏎share¦improve⟦ this⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.36, h15)
-  in advanced!!⏎⏎share¦improve this⟦ question⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.29, h14)
- -04-20 20:21⟦⏎⏎⟧  →   Cross by Diana Gabaldon⟪ Online⟫⏎⏎⏎⏎  (0.35, h14)
- ermo’s position as a leader in the⟦ furniture⟧  →   regain their place in the furniture⟪ Industry⟫ changes  (0.76, h14)
-  needed to maintain consistency across different data structures⟦.⏎⏎⟧  →  Uploaded image for project: '⟪H⟫adoop  (0.17, h14)

#### L14 kv7 c34 (head h15) — work 0.046, rate 0.435 | cos(k, init)=0.74, cos(q, init)=0.89, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  😉\n\n · \u200b\n\n ·  re ·  🙂\n\n ·  ;)\n\n ·  nem · .*\n\n ·  snow  *(init: ?>\n\n · ."""\n\n · ."\r\n · ."""\n · **\n\n)*
- `key S_z`: .*;\n\n · .rename · .*\n\n · ::\n\n · —\n\n ·  **\n ·  $\n\n · (sem  *(init:  ?>\n\n · •\n\n · ++)\n · ♪\n\n · >";\n\n)*
- `key R`: \xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0 ·  \u200b\u200b ·     · \xa0\xa0\xa0 · \xa0\n · \xa0\xa0\xa0\xa0\xa0\xa0\xa0  *(init:     · The · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · What · \xa0\xa0\xa0\xa0\xa0\xa0\xa0)*
- `key R_z`: \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 ·     · What · So · drop · kö · \xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0\xa0  *(init:     · What · The · If · How)*
- `query S`:  stuff ·  \xad · ´s ·  priceless ·  paints ·  selfish ·  harming ·  livelihood  *(init:  stuff ·  priceless ·  nasty ·  itself ·  somehow)*
- `query S_z`: 造 · _print · 配 ·  mig · pictured ·  squir · 户 · _mem  *(init:  mover · 造 ·  cares ·  movers ·  sund)*
- `query R`: \n · \n\n · \r\n · "\n · \n\n\n\n · \n\n\n · "\n\n · \xa0\n  *(init: \n · \n\n · \r\n · \n\n\n · \n\n\n\n)*
- `query R_z`: \n · \n\n · \r\n · "\n · \n\n\n\n · "\n\n · '\n · ()\n  *(init: \n · \n\n · \n\n\n\n · \r\n · \n\n\n)*

**Top keys:**

-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
-  Salivary Gland⏎Salivary Stones⟪⏎⏎⟫Saliv
-  Free Speech, and Other Things People Don't Get⟪⏎⏎⟫By William
- August 3, 2013) - News⟪ -⏎⟫Switch Lights
- 202pages on⏎this wiki⏎Add New Page⟪⏎⏎⟫Ad blocker

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of Living in a Solar-Powered Tiny⟦ House⟧  →  't let this article discourage you⟪!⏎⏎⟫So  (0.35, h15)
-  be that person they look up to".⟦ ⟧  →   and then it happened". ⟪⏎⏎⟫Two  (0.62, h15)
-  15 '13 at 12:⟦42⟧  →   the 2-minute tour ×⟪⏎⏎⟫In  (0.21, h15)
-  energy requirements:⏎⏎Example Energy Needs Example Energy⟦ Needs⟧  →   to read our full website disclaimer⟪.⏎⏎⟫Calculate  (0.08, h15)
- 2. A variety of valuation approaches are⟦ available⟧  →   owners need to know about valuation⟪⏎⏎⟫Read  (0.26, h15)
-  major for sure.⏎⏎3. Hobo⟦ Brazil⟧  →   19, 2013⟪⏎⏎⟫Filed  (0.21, h15)

#### L14 kv7 c25 (head h14) — work 0.044, rate 0.433 | cos(k, init)=0.20, cos(q, init)=0.50, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`:  Von · Ak ·  Mult ·  Sql ·  Turbo ·  Hyper ·  Ak ·  ak  *(init:  H · H ·  G · >G · >H)*
- `key S_z`: .Mult ·  Von · [Z · UInt ·  IList ·  Mult ·  Dim ·  MULTI  *(init: >G ·  G ·  H · G · :H)*
- `key R`: -type · essian · /F · /V · -class · /L · orse · /G  *(init: IVE · itter · ive · OME · -wave)*
- `key R_z`:  Fucking · essel · /F · essian ·  Fuck ·  lor · /V · -class  *(init: -wave · IVE · .O ·  wave · itter)*
- `query S`:  freaking ·  blatant ·  abound ·  purely ·  supposedly ·  questionable ·  rampant ·  blatantly  *(init:  petty ·  freaking ·  aka ·  amongst ·  Mama)*
- `query S_z`:  beige ·  incoming ·  sans ·  perpetual ·  incur ·  importing ·  acquiring ·  via  *(init:  Papa ·  ozone ·  Ashton ·  vero ·  VIA)*
- `query R`:  foreign ·  mult ·  multi ·  quasi ·  unrestricted ·  physical ·  medium ·  hyper  *(init: "crypto · phet · -----\n ·  slightest · ayah)*
- `query R_z`:  foreign ·  mult ·  quasi ·  multi ·  unrestricted ·  physical ·  normal ·  intermediate  *(init: "crypto · phet ·  slightest · -----\n ·  diz)*

**Top keys:**

-  namenode throughput impacted becuase of global⟪ FS⟫Namesystem
- , anti-viral drugs⏎Platelets deficient in⟪ MA⟫O (
-  LinkedIn.⏎⏎The best way to appreciate the value of⟪ End⟫orsements
- . They ⏎      hope that one day, the⟪ QB⟫.EXE
-  primates and rabbits have suggested the feasibility of an⟪ Binary⟫ trading brokers
-  size to specify your model and data used to run⟪ back⟫ tests over
-  the wire, hands flat, arms out, small⟪ w⟫iggles
- ya beans. They have been dubbed “the natural⟪ Cl⟫omid,”

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ¦improve this answer⏎Backtesting⟦ and⟧  →   model and data used to run⟪ back⟫ tests  (0.23, h14)
-  that is not consonant with anybody’s⟦ enlightened⟧  →   is consonant with the enlightened⟪ self⟫-interest  (0.85, h14)
- rogen. Your body then kick starts production⟦ of⟧  →   body into thinking its low on⟪ o⟫est  (0.33, h14)
-  of your company’s valuation or determine whether⟦ a⟧  →   member, you may require a⟪ third⟫-party  (0.65, h14)
-  too.⏎⏎  1. Make a⟦ new⟧  →   from one Imap to another⟪ I⟫map  (0.20, h14)
-  are trying to connect to) needs to⟦ allow⟧  →   location's subnet & simply allow⟪ R⟫DC  (0.10, h14)

#### L14 kv7 c123 (head h15) — work 0.029, rate 0.507 | cos(k, init)=0.01, cos(q, init)=0.11, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`: ‘s ·  anymore ·  nowadays ·  today ·  company ·  companies ·  lately ·  yesterday  *(init:  urban ·  Aad · abit · Urban ·  Urban)*
- `key S_z`: makers ·  businesses ·  companies ·  players · pictured · owners · said · 们  *(init: abit ·  Aad ·  MQTT ·  fiat · Urban)*
- `key R`: \xa0 · \ufeff ·  &# · &# · \u200b · \xa0\n ·  <![ ·  géné  *(init: گ · assadors · uum · ken ·  Fo)*
- `key R_z`: \ufeff ·  Last · [/ · \xa0 · posites ·  Surface ·  <![ ·  "&#  *(init: گ · assadors ·  Fo ·  proxies · ernote)*
- `query S`:  freaking ·  literally ·  anymore ·  basically ·  badass ·  abound ·  looming ·  understandably  *(init:  UAE ·  grey ·  highlighting ·  showcased ·  manually)*
- `query S_z`: thouse ·  pavement · quelle ·  literally ·  musician ·  porch ·  dinosaur ·  likewise  *(init: Trigger · ’am ·  RPG ·  & ·  Redirect)*
- `query R`: \xa0 · \xa0\n · \xa0\xa0 · .\n\n · \xa0\xa0\xa0 ·  .\n\n · :\n\n · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0  *(init: \xa0 · \xa0\xa0 ·  \xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0\xa0)*
- `query R_z`: \xa0\n · .\n\n · \xa0 · :\n\n · ).\n\n · \xa0\xa0 ·  .\n\n · ,\n\n  *(init: \xa0 · \xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 ·  \xa0 · \xa0\xa0\xa0)*

**Top keys:**

-  plays hard and applies themselves," Jednorowicz⟪ notes⟫. "
-  CPG industries.⏎⏎LinkedIn's Endorsements feature⟪,⟫ a way
-  sell your business or offer shares to employees. You⟪ could⟫ be interested
-  (edit: I failed you, I’m sorry⟪)⏎⟫Short note
- 32 PM⏎⏎Kick the lout out, they⟪ said⟫. They
-  sharing," said Carey Martell, CEO of the⟪ company⟫. "
-  The Week (August 3, 2013⟪)⏎⏎⟫The summer
-  that solar power isn't as simple as you might⟪ think⟫.⏎⏎Because

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  only about 100 species and several hybrids⟦.⟧  →   that set them apart from each⟪ other⟫ and  (0.69, h15)
-  subfamily Saturniinae.[1⟦]⟧  →   Saturniinae.[1⟪]⟫ It  (0.21, h15)
- ary eyed and reminiscent, I burrp⟦,⟧  →   which might just have been the⟪ case⟫.  (0.40, h15)
-  in particular, help make a great cocktail⟦.⟧  →   doesn’t have to be this⟪ way⟫!  (0.41, h15)
- haagandsons8Haag and⟦ Sons⟧  →   Catch: Haag and Sons⟪⏎⏎⟫Making  (0.42, h15)
-  last week ran an op-ed saying as⟦ much⟧  →   ran an op-ed saying as⟪ much⟫ by  (0.28, h15)

