# Stage 4 Unit Cards: allenai/olmicro-810m-base — `tga_b+0.0_s4000_ref2k`

Frozen pre-norm SiLU DGA (NoPE), 64 held-out DCLM docs. Each featured unit shows its S-lens & R-lens weight reads (trained vs. ICA init, with cosines in the residual metric), its top key firings `⟪ ⟫`, and its top attention events `⟦query⟧ → ⟪key⟫`.

## Per-layer population summary (student forward pass)

| layer | firing rate (z > b) | key PR | work PR |
|---|---:|---:|---:|
| L4 | 0.503 | 18.3 | 18.4 |
| L9 | 0.506 | 17.7 | 19.8 |
| L14 | 0.493 | 18.6 | 18.7 |

## Featured units (top by work share per KV head)

### L4 kv0

#### L4 kv0 c126 (head h0) — work 0.050, rate 0.474 | cos(k, init)=0.14, cos(q, init)=0.14, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  blunt · NEWS ·  depressing ·  nutshell ·  patch ·  manuals · shr ·  widen  *(init:  judging ·  Judaism ·  Boise ·  openly ·  Heidi)*
- `key S_z`: NEWS ·  Dating · shr ·  iar · ustomed · ittance ·  Witnesses ·  sortie  *(init:  Judaism ·  Heidi ·  Boise ·  judging ·  Spielberg)*
- `key R`:  where ·  said ·  he ·  […]\n\n · Â ·  saying ·  Young ·  triple  *(init: illion · allen ·  his · rine · .after)*
- `key R_z`:  that ·  where ·  said ·  says ·  Young · Â ·  saying · CU  *(init: ,and ·  Fen · illion ·  Creek · .after)*
- `query S`:  UserProfile ·  tamil · _office · spirit ·  novels ·  artworks ·  Colony ·  Eternal  *(init: Young ·  Young ·  boss ·  funny ·  crew)*
- `query S_z`:  tamil · CellValue ·  Colony ·  obt ·  Prototype · _SENSOR · _office ·  UserProfile  *(init: -game · Game · game ·  Game ·  rider)*
- `query R`: , · / · ' · -adjust · -m · -g · /re · (  *(init: his · he ·  mpl · off ·  path)*
- `query R_z`: , · / · -m · -adjust · -g · /re · /m · /ex  *(init: _path · .getPath · 路径 ·  path · \\t)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
- hi ("concentration") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan term
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ADOOP-1269⏎⏎DFS Scal⟦ability⟧  →  ⟪Uploaded⟫ image  (0.61, h0)
-  21 Minutes ago!⏎⏎The Fiery⟦ Cross⟧  →  ⟪Read⟫ The  (0.42, h0)
-  hence the similar title.smoke⏎⏎Pred⟦ator⟧  →  ⟪Pred⟫ator  (0.51, h0)
-  8, 2014⏎⏎S⟦ister⟧  →   to⏎⏎Thanks lovelies⟪!⏎⏎⏎⟫Saturday  (0.33, h0)
-  HIGHER FUNCTIONS A study binaryoptions⟦ brokers⟧  →  ⟪Gain⟫ up  (0.33, h0)
- Find a Lawyer⏎⏎More Options⏎⏎Donald⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.99, h1)

#### L4 kv0 c127 (head h0) — work 0.048, rate 0.477 | cos(k, init)=-0.06, cos(q, init)=-0.04, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  blunt · NEWS ·  manuals · shr ·  nutshell ·  depressing ·  vm ·  widen  *(init: 25 ·  gender ·  Gender · \ttable · 47)*
- `key S_z`: NEWS ·  Dating · shr ·  Witnesses · ittance ·  sortie ·  SCSI · ustomed  *(init:  testcase · \ttable ·  Gender · .dtype ·  Garland)*
- `key R`:  where ·  he · Â ·  said ·  […]\n\n ·  Young · : ·  He  *(init: ian · worker · ean · workers ·  bondage)*
- `key R_z`:  that ·  where ·  says ·  said · Â ·  Young ·  Moon · CU  *(init: worker · workers ·  bondage ·  worker · min)*
- `query S`:  a ·  an ·  the ·  they · ”) ·  A ·  his · ’m  *(init: .Write · avi ·  Lama ·  gu · _utf)*
- `query S_z`: : · / ·  to ·  a · ) · ] ·  - · -  *(init:  gj · aju · .Write · _spi ·  Fitzgerald)*
- `query R`:  kind ·  KIND · sort ·  theirs · afa ·  things · thin ·  sorts  *(init: passes · urn · usch · rador · nge)*
- `query R_z`:  KIND · afa · ooo ·  kind · _geom · _CP · _js · <v  *(init: passes ·  passing · #plt ·  Sass ·  Imp)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
- hi ("concentration") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan term
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  free encyclopedia⏎  (Redirected⟦ from⟧  →  ⟪Act⟫ias  (0.73, h1)
-  5020 Bergen⏎⏎proteome⟦ ⟧  →  ⟪•⟫ E  (0.42, h0)
- -China trade war Us china trade war start⟦.⏎⏎⟧  →  ⟪﻿⟫Us  (0.61, h0)
- OP-1269⏎⏎DFS Scalability⟦:⟧  →  ⟪Uploaded⟫ image  (0.45, h0)
- Thanks lovelies!⏎⏎⏎Saturday, November⟦ ⟧  →  ⟪This⟫ blog  (0.36, h0)
-  the company jockeys for stability⟦.⏎⏎⟧  →  ⟪Have⟫ you  (0.40, h0)

#### L4 kv0 c108 (head h0) — work 0.026, rate 0.471 | cos(k, init)=0.20, cos(q, init)=0.67, cos(k, q)=+0.41

**Lens reads (trained; init in parentheses):**

- `key S`:  tiles ·  Tower ·  armies · -football · Blockchain ·  polymer · Tower ·  tile  *(init:  parfait ·  dri ·  HDF ·  garg ·  Perf)*
- `key S_z`: -football ·  tiles · Tower ·  WN · ultan ·  Tower · Flutter ·  Trident  *(init:  parfait ·  garg ·  tqdm ·  _: ·  trab)*
- `key R`: bing · ette · igos · idd · zk · lets · enga · Their  *(init:  REALLY · ́ · -esque ·  break · -ish)*
- `key R_z`: /gr · /weather · zk · bing ·  Pavilion · ERC · /fire · -like  *(init:  REALLY · -esque · -ish ·  Adv · Andy)*
- `query S`: .gstatic · (Conv · dives · _station ·  Galaxy ·  Sea ·  singing ·  Pokémon  *(init:  rivers ·  Sonic ·  Gaga ·  Rocket ·  Bulgaria)*
- `query S_z`: .gstatic ·  Stations · (Conv · .pg · .addTab · dives · _station · (cn  *(init:  Romanian ·  Rocket ·  PHP ·  Sonic · eca)*
- `query R`: ê · ierz ·  \u200b\u200b · .hu ·  frenzy ·  Extensions · record · itten  *(init:  lands · _home ·  [( ·  pragma · illions)*
- `query R_z`:  frenzy · -centric · Python · ê ·  }\n · -dominated · Returns · /fire  *(init: _home · fire ·  lands ·  [( · /fire)*

**Top keys:**

-  anything you read about Tavares not being the⟪ NHL⟫'s No
-  to build a team that is meant for vintage-era⟪ hockey⟫. What
- : Insecta⏎Order: Lepid⟪opt⟫era⏎
-  helix in Brl1 is required for nuclear⟪ pore⟫ complex bi
- astia is a benign hyperplasia of the⟪ breasts⟫ in men
-  when a DFSClient request a new block for a⟪ file⟫.⏎⏎     
-  is going to mourn Donald Sterling's departure from the⟪ NBA⟫. The
-  family. Lilies are part of the genus Lil⟪ium⟫, which

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  production of FSH (Follic⟦le⟧  →   of FSH (Fol⟪lic⟫le  (0.33, h1)
-  examle, microsoft outlook, Mozilla Thunder⟦bird⟧  →  , microsoft outlook, Mozilla Thunder⟪bird⟫,  (0.49, h1)
- , 1758)⏎⏎The Luna Mo⟦th⟧  →  ⏎Order: Lepid⟪opt⟫era  (0.57, h1)
- ) (2022). The Nuclear P⟦ore⟧  →  rl1 is required for nuclear⟪ pore⟫ complex  (0.65, h1)
-  being wrong, since hockey is played on⟦ ice⟧  →  , since hockey is played on⟪ ice⟫.⏎  (0.88, h1)
-  genera that are part of the vast Orch⟦id⟧  →   and Genus⏎⏎    Orch⟪ids⟫ may  (0.26, h1)

#### L4 kv0 c75 (head h0) — work 0.014, rate 0.499 | cos(k, init)=0.12, cos(q, init)=0.38, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`:  behaviors ·  synchronization · -notification ·  transformation · arging · Maintenance ·  transformations ·  transactions  *(init:  focus ·  focusing ·  focused ·  emphasize ·  focuses)*
- `key S_z`: arging · -notification · aging · etration · apsulation · ynchronization · attendance · ipation  *(init:  focus ·  focused ·  focusing ·  focuses ·  attention)*
- `key R`: -and ·  {}. ·  themselves · /un ·  nature ·  of · ipline · lessly  *(init:  attention ·  attent ·  devoted ·  Attention ·  dedicated)*
- `key R_z`: -and ·  nature · /un ·  of ·  within · -dis · ipline · /self  *(init:  attention ·  attent ·  devoted ·  dedicated · -focused)*
- `query S`:  effective · effective · Effective ·  Effective ·  accumulate · \tcursor ·  powerless · accessible  *(init:  nurturing ·  inherently · Growing ·  physiological ·  challenges)*
- `query S_z`: asurement · aging · accessible ·  accr · -pos · Effective · attended · alyzer  *(init: bindings ·  roles ·  trusts · oriasis ·  physiological)*
- `query R`:  {}. · 于 ·  (). ·  somewhere ·  within ·  in ·  for ·  .  *(init:  to · onium ·  experiment · \xa0\n ·  ground)*
- `query R_z`:  within ·  {}. · 于 ·  in ·  for ·  (). ·  to · -shift  *(init:  to · onium · Kent ·  experiment ·  at)*

**Top keys:**

-  degree of genetic similarity and the probability of point-source⟪ spread⟫ is unknown
-  while on vacation, and less likely to observe safety⟪ precautions⟫. Furthermore
-  Buddhist meditation or concentration practices designed to enhance sustained voluntary⟪ attention⟫, and
-  Conventions are used to create expectations for conduct or⟪ behavior⟫.⏎⏎While
-  worth?⏎⏎Five things business owners need to know about⟪ valuation⟫⏎⏎Read
-  data just to gather data? Is there a sustainable⟪ maintenance⟫ schedule?⏎
-  is changing, becoming increasingly invisible, menacing and the⟪ attack⟫ surface broad
- , whatever you can do to not fall off.⟪ Actions⟫ are the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  where the story ended. Systems became data⟦ dumping⟧  →   story ended. Systems became data⟪ dumping⟫ grounds  (0.90, h1)
-  cell must keep millions of protein molecules⟦ properly⟧  →  dynamics and control of prote⟪ost⟫asis  (0.29, h1)
-  that can be sustained effortlessly for hours on⟦ end⟧  →   be sustained effortlessly for hours on⟪ end⟫.[  (0.38, h1)
- , the willingness of restaurants to bring kids⟦ in⟧  →   willingness of restaurants to bring kids⟪ in⟫ has  (0.43, h1)
-  takes about five days to a week to⟦ complete⟧  →   underside of leaves, and they⟪ incub⟫ate  (0.29, h0)
-  to report crimes or to testify against suspects⟦,⟧  →   likely to report crimes or to⟪ testify⟫ against  (0.37, h1)

### L4 kv1

#### L4 kv1 c30 (head h3) — work 0.059, rate 0.610 | cos(k, init)=0.42, cos(q, init)=0.30, cos(k, q)=+0.51

**Lens reads (trained; init in parentheses):**

- `key S`:  precious · \tthe ·  Bam ·  Sevent ·  sevent · 您 ·  inspiring ·  ive  *(init: tbody · nThe ·  The ·  quint · The)*
- `key S_z`: 您 · 种 · Thank · -transitional ·  sevent ·  wreak ·  Bam ·  eql  *(init:  The ·  the · tbody · The · nThe)*
- `key R`: , · )L · ! · -free · jem · -type · —a · -colored  *(init:  now ·  newIndex ·  what ·  there ·  recent)*
- `key R_z`: , · -free · ! · —a · -type · )L · -re · -  *(init:  what ·  newIndex ·  now ·  humble ·  there)*
- `query S`:  nov · \tserver · outfile · _simple ·  UserProfile ·  Evening ·  evenings · \tdb  *(init:  regional ·  narrow ·  Region ·  Regional · Regional)*
- `query S_z`:  nov · Depart ·  obt · outfile ·  eql · _GLOBAL · .tool · -transitional  *(init:  regional · /general ·  narrow ·  privately ·  SMALL)*
- `query R`: , · ' · -m · -g ·  and · / · -in · /re  *(init:  and ·  either · , · -sub ·  this)*
- `query R_z`: , · -m · -g · -in · / · /s · /re · /m  *(init:  and · , ·  this ·  it · -sub)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Brazil edition only)⏎  4.⟦ Stard⟧  →  ⟪K⟫ur  (0.80, h3)
-  Western countries in an arms embargo to the⟦ Middle⟧  →  ⟪Ele⟫ven  (0.56, h3)
-  (2004)⏎⏎by Ronald W.⟦ Gl⟧  →  ⟪201⟫5  (0.70, h3)
-  stones (75%) are found in the⟦ sub⟧  →  ⟪Select⟫ Page  (0.81, h3)
- ?⏎⏎⏎Angel Abcede, Senior Editor/T⟦ob⟧  →  ⟪What⟫ Are  (0.87, h3)
- Four Noble Truths⏎Noble Eight⟦fold⟧  →  ⟪Psych⟫ology  (0.75, h3)

#### L4 kv1 c79 (head h3) — work 0.056, rate 0.616 | cos(k, init)=0.16, cos(q, init)=0.03, cos(k, q)=-0.16

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe ·  precious ·  ive ·  Bam ·  sevent ·  Sevent ·  Seems · :The  *(init:  accomplish ·  recognizable ·  breathtaking ·  anticipation ·  nurture)*
- `key S_z`:  sevent · 种 · Thank · tributes · -transitional · -ce ·  eql ·  encour  *(init:  groundwork ·  anticipation ·  animate ·  recognizable ·  initiate)*
- `key R`: , · )L · -type · ! · " · form · -free · jem  *(init:  !" · enda · \xa0 · laus · -minded)*
- `key R_z`: , · ! · -free · -type · . · - · —a · /  *(init:  !" · -minded · -born ·  XP ·  spikes)*
- `query S`:  a ·  an ·  In ·  At · In ·  To · ’m ·  A  *(init:  entrepreneur ·  competitor ·  incumbent · -author · result)*
- `query S_z`:  to ·  of · / · - ·  in ·  as ·  To · To  *(init:  between · -between · -founder ·  competitor · craper)*
- `query R`: ooo ·  theirs · ...] ·  kind · afa · rog ·  things ·  KIND  *(init: aac ·  the ·  nobody · atology ·  experimentation)*
- `query R_z`: _geom · ə · ooo · tems ·  discrete · oooo · ffee · afa  *(init:  the · aac ·  nobody ·  inexperienced ·  experimentation)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  sun sets behind a smokestack in Kansas City.⏎⏎⟪The⟫ sun sets
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  for Car Accidents⏎⏎Brain Injury Lawyers⟦⏎⏎⟧  →  Brain Injury Lawyers⏎⏎⟪In⟫jury  (0.81, h3)
-  Of The Week (August 3,⟦ ⟧  →   (August 3, ⟪201⟫3  (0.87, h3)
-  the company jockeys for stability⟦.⏎⏎⟧  →  ⟪Have⟫ you  (0.35, h3)
-  provided by the Daily Intake Calculators⟦.⏎⏎⟧  →   for any specific health issues.⏎⏎⟪The⟫ Daily  (0.32, h3)
-  climate change is killing humans around the world⟦.⏎⏎⟧  →   smokestack in Kansas City.⏎⏎⟪The⟫ sun  (0.36, h3)
- , November 8, 2014⟦⏎⏎⟧  →  1st 2015.⏎⏎⟪All⟫ posts  (0.40, h3)

#### L4 kv1 c82 (head h2) — work 0.030, rate 0.542 | cos(k, init)=0.01, cos(q, init)=0.04, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  Isn · -person ·  Essay ·  Thesis ·  Software · -Man · MAN ·  Wen  *(init: FW ·  QC · JA · GT ·  Rt)*
- `key S_z`: .Par ·  produit ·  Essay · .Extension · -Man ·  Wiki · PERSON · MAN  *(init: FW · JA ·  Rt ·  QC · WG)*
- `key R`: :\n\n · :\n ·  the ·  Stories ·  each · \ufeff\n\n ·  Samoa · ist  *(init: ...] ·  diff · irc ·  their · ifi)*
- `key R_z`:  the ·  this ·  Stories ·  Samoa · ered ·  each · :\n\n · :\n  *(init:  diff · 100 · -approved · ...] ·  despite)*
- `query S`:  fullName ·  tamil · NETWORK · UpdateTime ·  sorrow ·  UserProfile · pageTitle · .YELLOW  *(init: NZ ·  HB · ง ·  Z ·  EZ)*
- `query S_z`:  tamil ·  fullName ·  COMPUT · NETWORK · UpdateTime ·  więcej · .YELLOW · VILLE  *(init:  EZ ·  HB · NZ ·  구 ·  HBO)*
- `query R`: , · ' ·  and · -m · / · ( · /re · -adjust  *(init: HT · drawing · holds · miner ·  Ethi)*
- `query R_z`: , · -m · ' · / ·  and · /re · ( · .  *(init:  somewhat · -trigger · .cfg ·  newPos · drawing)*

**Top keys:**

-  detected!⏎⏎⏎⏎Oh boy. Its a disaster 6⟪ games⟫ in.
-  <<⏎⏎Shiritsu Ebisu Chuugaku⟪ –⟫ Go!
-  For LinkedIn's Endorsements⏎⏎David Berkowitz⟪ is⟫ vice president
-  series on game writing on Wednesday, yet Chuck Wend⟪ig⟫ has a
-  2011⏎⏎Black Hole⏎⏎A black hole⟪ is⟫ a region
- ⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald Sterling⟪,⟫ Free Speech
-  use of egg whites in cocktail recipes⏎⏎Raw eggs⟪ are⟫ all the
-  consequences. CHAPTER 20 EMOTION 529 Binary⟪ options⟫ 100

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  rabbits have suggested the feasibility of an Binary⟦ trading⟧  →   price⏎⏎How does binary options⟪ brokers⟫ make  (0.23, h2)
- Oh boy. Its a disaster 6⟦ games⟧  →  . Its a disaster 6⟪ games⟫ in  (0.69, h2)
-  my pet peeves is the misuse of⟦ Scripture⟧  →   misintepreted Scripture⟪ passages⟫⏎⏎  (0.92, h3)
- Find a Lawyer⏎⏎More Options⏎⏎Donald⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.70, h2)
-  deep friendship and mutual respect.⏎⏎⏎  •⟦ United⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.59, h2)
- 0 Bergen⏎⏎proteome d⟦ynamics⟧  →  ⟪•⟫ E  (0.46, h2)

#### L4 kv1 c127 (head h2) — work 0.027, rate 0.530 | cos(k, init)=-0.11, cos(q, init)=0.08, cos(k, q)=-0.03

**Lens reads (trained; init in parentheses):**

- `key S`: MAN ·  Isn · -Man · -person ·  Essay · Man ·  Man · \tcol  *(init: ento ·  showcase ·  Perez · .namespace ·  mais)*
- `key S_z`: .Par · MAN ·  Clim · -Man ·  produit ·  Essay · string ·  Wiki  *(init: .namespace ·  mais · ento · Filed · .driver)*
- `key R`:  Stories · \ufeff\n\n · :\n\n · stant ·  each · ist ·  Samoa ·  >>\n\n  *(init:  some · chein · iana ·  onto · aysia)*
- `key R_z`:  Stories ·  the · \ufeff\n\n ·  this ·  Samoa ·  dramatically · stant · ard  *(init:  SOME ·  some ·  aw ·  rel ·  occasionally)*
- `query S`:  a ·  an ·  A ·  He · 'm ·  It ·  they ·  his  *(init: vertise · Requires ·  Replies · Recogn · .Sm)*
- `query S_z`: / ·  a ·  to ·  A ·  - ·  To · a · To  *(init: vertise ·  WHETHER ·  Replies · _PORTS · icit)*
- `query R`:  kind ·  KIND · ones · sort · rog ·  kinds ·  theirs ·  ifs  *(init: Signature · idious ·  biting · roc · etimes)*
- `query R_z`:  KIND ·  kind ·  ifs · <v · afa ·  logical · ones · _geom  *(init: Signature · etimes ·  Occupational ·  biting · _VALID)*

**Top keys:**

-  detected!⏎⏎⏎⏎Oh boy. Its a disaster 6⟪ games⟫ in.
-  For LinkedIn's Endorsements⏎⏎David Berkowitz⟪ is⟫ vice president
-  series on game writing on Wednesday, yet Chuck Wend⟪ig⟫ has a
-  <<⏎⏎Shiritsu Ebisu Chuugaku⟪ –⟫ Go!
-  2011⏎⏎Black Hole⏎⏎A black hole⟪ is⟫ a region
- ⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald Sterling⟪,⟫ Free Speech
-  reality that is not accidental in “Gabrielle⟪,”⟫ Canadian filmmaker
-  use of egg whites in cocktail recipes⏎⏎Raw eggs⟪ are⟫ all the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  both are still absorbing and integrating new immigrants⟦.⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.81, h2)
-  blue that surprised, shocked or stunned you⟦?⟧  →   surprised, shocked or stunned you⟪?⟫ Probably  (0.86, h2)
- ⏎⏎How does binary options brokers make money⟦⏎⏎⟧  →   price⏎⏎How does binary options⟪ brokers⟫ make  (0.41, h2)
-  score board that showcase local high school teams⟦.⟧  →   that showcase local high school teams⟪.⟫ Each  (0.60, h2)
- , and exercise may help to prevent headaches⟦.⏎⟧  →   exercise may help to prevent headaches⟪.⏎⟫It  (0.80, h2)
-  apart from each other and from other flowers⟦.⏎⏎⟧  →  ⏎⏎by Renee Miller Google⟪⏎⟫     (0.35, h2)

### L4 kv2

#### L4 kv2 c17 (head h4) — work 0.036, rate 0.456 | cos(k, init)=0.03, cos(q, init)=0.08, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`: :The · .The · nThe · >The · \tthe ·  The · The · THE  *(init: But ·  But · However ·  However ·  cows)*
- `key S_z`:  CHAPTER · ===========\n · tbody · ：\n\n · .…\n\n · :The · ==========\n · ！”  *(init:  But ·  but · But · but · However)*
- `key R`:  Young ·  Zero · \ufeff\n · /cop ·  TAS ·  he ·  People ·  said  *(init: vig · ially · assign ·  however · ibble)*
- `key R_z`:  Young · ]\n\n ·  Z ·  Zero · /cop · \n\n ·  Unt ·  gym  *(init: assign ·  line ·  however ·  increasingly ·  heavily)*
- `query S`:  a ·  an ·  the ·  his · ”) · \r\n\t\t\r\n ·  He ·  they  *(init:  raised ·  basically · -ish ·  So · Abs)*
- `query S_z`: \\ ·  to ·   · / · ] ·  a · > · )  *(init:  raised · inct · ys ·  hemos · ful)*
- `query R`: afa ·  kind ·  KIND · thin ·  things ·  shortest · ------+ · ...]  *(init: \xa0 · itar ·  module ·  Module · /mit)*
- `query R_z`: afa ·  KIND · ə · _js · tems · ffee · स ·  kind  *(init: Metric · _module · FIT ·  interns · /cal)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.98, h4)
- , I mean thank you, Indian Idol⟦!⏎⏎⏎⟧  →   mean thank you, Indian Idol⟪!⏎⏎⏎⟫m  (0.91, h4)
- ⏎⏎How does binary options brokers make money⟦⏎⏎⟧  →  ⏎only $10⏎Minimum⟪ option⟫ price  (0.29, h4)
- dynamics and control of proteostasis⟦⏎⏎⟧  →   and control of proteostasis⟪⏎⏎⟫Each  (0.58, h4)
- . of rice is Rs. 572⟦.⟧  →  Aptitude - All⟪igation⟫ Or  (0.82, h4)
-  approach could sell similar products at lower prices⟦.⏎⏎⟧  →   sell similar products at lower prices⟪.⏎⏎⟫In  (0.60, h4)

#### L4 kv2 c127 (head h4) — work 0.034, rate 0.447 | cos(k, init)=0.04, cos(q, init)=0.02, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`: :The · .The · nThe · >The ·  The · The · \tthe · “The  *(init:  declaring ·  Jean ·  labeled ·  disclose ·  stare)*
- `key S_z`: tbody ·  ”\n\n ·  CHAPTER · ！” · ===========\n · .…\n\n · 。” · @\n\n  *(init:  declaring ·  disclose · † ·  Jean ·  einer)*
- `key R`:  Young · \ufeff\n ·  he · /cop ·  TAS ·  People ·  said ·  Teen  *(init: ilate ·  Pas ·  landed · .Direct · flower)*
- `key R_z`:  Young · ]\n\n ·  Z · /cop · \ufeff\n ·  Teen ·  TAS ·  Lightning  *(init:  être ·  Pas ·  bare ·  landed ·  regardless)*
- `query S`:  tamil ·  cities · _office ·  virt ·  Eternal ·  sorrow ·  rivers · spirit  *(init: College · Fresh ·  hospitalized ·  college ·  shrine)*
- `query S_z`:  tamil · orpor · VILLE ·  Bucc ·  sopr · _office · UpdateTime · \tport  *(init:  Bau · College · Inicio · (signature · MIC)*
- `query R`: , · / ·  and · ' · -adjust · -g · . · -m  *(init:  World ·  Worlds · ổ · hold · asis)*
- `query R_z`: , · / · . · -m · /s · -g · -in · /re  *(init:  World ·  Worlds · ổ ·  furnishings · asis)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . CHAPTER 20 EMOTION 529⟦ Binary⟧  →  ⟪Gain⟫ up  (0.29, h4)
-  Lawyer⏎⏎More Options⏎⏎Donald Sterling,⟦ Free⟧  →  ⟪Skip⟫ to  (0.44, h4)
-  together at Fraser's Ridge. Jamie gets⟦ called⟧  →  ⟪Read⟫ The  (0.63, h4)
- inae.[1] It has a⟦ wings⟧  →  -green, Nearctic Saturniid⟪ moth⟫ in  (0.46, h4)
-  April 1st, little Miss Gr⟦acen⟧  →  Gracen's 4th⟪ Birthday⟫!⏎⏎  (0.44, h4)
-  Page⏎Add New Page Talk0⏎⏎⏎⟦Trans⟧  →  ⟪Psych⟫ology  (0.31, h4)

#### L4 kv2 c101 (head h5) — work 0.015, rate 0.527 | cos(k, init)=0.11, cos(q, init)=0.23, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`: We · However · .We ·  However ·  We · Okay · /.\n\n · >We  *(init:  unsettling ·  primarily ·  how ·  decades ·  combating)*
- `key S_z`: __':\r\n · __":\n · __':\n · >We · ’.\n\n · ":\r\n · /.\n\n · We  *(init:  scripted ·  how ·  combating ·  decades ·  fields)*
- `key R`:  here ·  but · eft ·  there ·  always ·  certainly ·  But ·  lately  *(init:  Channel · IAN ·  record · -channel · engl)*
- `key R_z`:  here ·  but ·  there ·  always ·  certainly ·  But ·  simply ·  obviously  *(init: -channel ·  brave ·  Channel ·  meilleur ·  European)*
- `query S`: .H · .Here · Here · YOUR · This · My · Your · His  *(init: 743 · 973 · .’”\n\n ·  })\n\n\n · 860)*
- `query S_z`: .Here · .H · Here ·  Here · .By · 始 · YOUR · 100  *(init: 743 · /node · 973 · edition · 607)*
- `query R`: forth · eft ·  things · bef · mighty ·  shortest · dn · mit  *(init: adh · ALES · olver · gil ·  slog)*
- `query R_z`: forth · bef · eft · ут · =max · dig · mit · kal  *(init:  despite · ALES · ูล · gil ·  although)*

**Top keys:**

-  in 2018, after the Dutch government gave⟪.A⟫ brief guide
-  in a solar-powered tiny house is a bad idea⟪;⟫ I'm
- ⏎⏎I’ve reviewed themes for NARUTO,⟪ but⟫ I have
- schizophrenia" is an inadequate and misleading diagnosis⟪."⟫Disper
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  regarding molecular profiling as an epidemiologic tool (1⟪).⟫ First,
-  minutes⏎⏎⏎As a business owner, you can have⟪ many⟫ reasons for
-  be kept in mind that the situations may be different⟪.U⟫nderstanding

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 2018, after the Dutch government gave⟦.A⟧  →  , after the Dutch government gave⟪.A⟫ brief  (0.41, h5)
-  to release Healthy Eggs during ovulation.⏎⟦   ⟧  →   Healthy Eggs during ovulation.⏎⟪   ⟫ F  (0.43, h5)
-  warplanes are bombing Iraq and Syria.⟦ And⟧  →   of militarism. Until recently⟪,⟫ the  (0.13, h5)
-  ideas of being acquired by a larger company⟦.G⟧  →   being acquired by a larger company⟪.G⟫u  (0.52, h5)
-  put it right in front of the users⟦."⏎⏎⟧  →   like a traditional TV remote.⏎⏎⟪"⟫Youtube  (0.28, h5)
-  the raw egg back to the cocktail world⟦.⏎⏎⟧  →   simply to make a better cocktail⟪.⏎⏎⟫C  (0.45, h5)

#### L4 kv2 c49 (head h4) — work 0.015, rate 0.510 | cos(k, init)=0.24, cos(q, init)=0.37, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`: Interestingly ·  confirms ·  Therefore ·  Interestingly ·  unfortunately · fortunately · Therefore ·  clarified  *(init: :") · .") · *)" · .Av · LEV)*
- `key S_z`: fortunately · Interestingly ·  confirms · _close ·  Checked · .right ·  Interestingly ·  notified  *(init: .problem · LEV · .getP · lev · ?))*
- `key R`:  Study ·  someone · isty ·  proof ·  quarters ·  study · erve ·  conclus  *(init:  scientifically · hei · iedad · reamble · uste)*
- `key R_z`:  quarters ·  Study ·  evidence ·  studies ·  help ·  study ·  conclus ·  someone  *(init:  scientifically ·  proficient · REL ·  Problems ·  Subcommittee)*
- `query S`:  WRONG ·  wondering ·  wrong ·  wondered ·  Wrong ·  pitfalls ·  tasked ·  misleading  *(init:  convened ·  briefing ·  intrigued ·  summary ·  recently)*
- `query S_z`: ulings · _method · _operations ·  WRONG · otence ·  comparator · Direction ·  Exceptions  *(init:  nr ·  summary ·  convened · abble ·  arbit)*
- `query R`:  things ·  noses ·  thing ·  what ·  neither ·  forward ·  Americans ·  blind  *(init:  conven ·  —\n\n ·  Ezra ·  Generator · lew)*
- `query R_z`:  noses ·  things · pq ·  ambiguity ·  British ·  forward · (correct ·  neither  *(init:  conven ·  Ezra ·  Cara ·  cropping ·  photons)*

**Top keys:**

-  remains unclear, nor do we know how representative this⟪ experience⟫ is.
-  feel it's important to take a look at the⟪ realities⟫ of building
-  there has to be an analysis of the root causes⟪,⟫ otherwise we
-  doses there is no set amount it's trial and⟪ error⟫ but I
- ' great is that it's pretty easy to tell⟪.⟫ You know
-  usa vaccine, but as yet no human trials to⟪ test⟫ the efficacy
- 9⏎⏎DFS Scalability: namenode throughput⟪ impacted⟫ becu
-  crimes against tourists that may call for separate analyses and⟪ responses⟫. These

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  varies in relation to pretest probability,⟦ depending⟧  →   probability of point-source spread is⟪ unknown⟫ and  (0.22, h4)
-  above proposal, both addStoredBlock()⟦ and⟧  →  .⏎⏎      My proposal is to⟪ implement⟫ a  (0.07, h4)
-  the facts, so you can make an⟦ informed⟧  →   make sure you have the facts⟪,⟫ so  (0.29, h4)
- interpret it as accessing the afterlife.⟦ But⟧  →   through private charity.⏎⏎However,⟪ consider⟫ the  (0.10, h4)
-  whether the book contains proper references for that⟦ claim⟧  →   check whether the book contains proper⟪ references⟫ for  (0.29, h4)
- Here are five things you need to know⟦ when⟧  →   are five things you need to⟪ know⟫ when  (0.29, h4)

### L4 kv3

#### L4 kv3 c15 (head h7) — work 0.050, rate 0.455 | cos(k, init)=0.47, cos(q, init)=0.15, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`: ===========\n · .…\n\n ·  Thesis · NEWS · THE · nThe · Our · :The  *(init:  cave ·  homers ·  GraphQL ·  Snapchat ·  Simpsons)*
- `key S_z`: tbody · ===========\n · .…\n\n ·  >>\n\n · NEWS · 」\n\n ·  ”\n\n ·  Thesis  *(init:  homers ·  cave ·  GraphQL · Elf · InstanceId)*
- `key R`:  really ·  he ·  where ·  saying · \n\n ·  FULL ·  truly ·  actually  *(init: -like · -ish · CES ·  upgraded · .Builder)*
- `key R_z`: \n\n ·  where ·  really · , ·  most ·  truly ·  FULL ·  that  *(init:  upgraded · -like · -ish ·  pretty ·  DAYS)*
- `query S`:  freshwater ·  tamil · _office ·  artworks ·  inventions ·  Colony ·  UserProfile · spirit  *(init:  LOVE ·  videos ·  teamwork ·  gameplay ·  Game)*
- `query S_z`:  tamil · _office ·  Colony ·  więcej · CellValue ·  artworks · VILLE ·  UserProfile  *(init:  LOVE ·  Game ·  teamwork ·  PLAY ·  game)*
- `query R`: , · ' · / · . · -m · -adjust · -g · -in  *(init: tin · -using · .Response ·  survival ·  field)*
- `query R_z`: , · . · / · -m · -in · /ex · -g · -adjust  *(init: -using · .Response · -field ·  Loft ·  Miles)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  does binary options brokers make money⏎⏎Instant⟦ payments⟧  →   options brokers make money⏎⏎Instant⟪ payments⟫⏎⏎  (0.68, h7)
-  hence the similar title.smoke⏎⏎Pred⟦ator⟧  →  ⟪Pred⟫ator  (0.35, h6)
- Find a Lawyer⏎⏎More Options⏎⏎Donald⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.83, h6)
-  21 Minutes ago!⏎⏎The Fiery⟦ Cross⟧  →  ery Cross by Diana Gabald⟪on⟫ Online  (0.73, h6)
-  Store Concepts Paper FIN 571 Guillermo⟦ Furniture⟧  →  ⟪Gu⟫ill  (0.59, h6)
-  blog post I argued that after decades of⟦ debate⟧  →  ⟪Say⟫ it  (0.41, h6)

#### L4 kv3 c17 (head h7) — work 0.048, rate 0.463 | cos(k, init)=0.20, cos(q, init)=0.08, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`: ===========\n ·  Thesis · .…\n\n · THE · NEWS · :The · nThe · .The  *(init:  printing ·  collisions ·  sieve ·  bricks ·  complains)*
- `key S_z`: ===========\n · .…\n\n · tbody ·  >>\n\n ·  Thesis · NEWS · 」\n\n ·  ”\n\n  *(init:  sieve ·  printing · isman · encryption ·  complains)*
- `key R`:  really ·  where · \n\n ·  he ·  saying ·  FULL ·  truly ·  Astr  *(init: hir · .\n\n ·  hur · vard · eroon)*
- `key R_z`: \n\n ·  where · , ·  really ·  truly ·  that ·  most ·  says  *(init:  hur · .\n\n ·  However · vard ·  :)\n\n)*
- `query S`:  a ·  an ·  his ·  the ·  they · ） · ”) ·  He  *(init: _bins · _RSA · _lib · uft · _sku)*
- `query S_z`: ) · ] ·  a ·  to · > · } · : ·    *(init: _lib · _reserved · globals · uft · _sku)*
- `query R`:  kind ·  KIND · thin ·  things · ones · rog ·  shortest · aviest  *(init:  unless ·  aside · rint ·  whenever · UNT)*
- `query R_z`:  KIND · )(\n ·  kind · _geom · ə · _js · eration · afa  *(init:  unless ·  if ·  whenever ·  whichever · rint)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  5020 Bergen⏎⏎proteome⟦ ⟧  →  ⟪•⟫ E  (0.57, h7)
-  Action, activity and the chance to play⟦⏎⏎⟧  →  ⟪Say⟫ it  (0.72, h6)
-  binary options brokers make money⏎⏎Instant payments⟦⏎⏎⟧  →  up to 92%⏎Minimum⟪ deposit⟫⏎  (0.45, h7)
-  of knowledgeable and passionate fisheries. Fish Watch⟦ is⟧  →  ⟪Tag⟫ Archives  (0.35, h7)
-  stress, posture, and exercise may help⟦ to⟧  →  ⟪This⟫   (0.59, h7)
-  data—and that’s where the story ended⟦.⟧  →  ⟪The⟫ City  (0.37, h6)

#### L4 kv3 c53 (head h6) — work 0.014, rate 0.502 | cos(k, init)=0.27, cos(q, init)=0.46, cos(k, q)=+0.45

**Lens reads (trained; init in parentheses):**

- `key S`:  businesses ·  automobiles ·  vocational ·  computers ·  organisms ·  agricultural ·  Businesses ·  plant  *(init:  engineering ·  technological ·  engineers · engineering · Engineering)*
- `key S_z`:  homem ·  vocational ·  writeTo · .products · ehicle · ("* · _exports ·  tableName  *(init:  engineering ·  engineers · Engineering · engineering · otechnology)*
- `key R`: ”— · ”\n ·  inputs ·  Inputs · ând · Input · MLS ·  licensed  *(init:  engineering ·  Engineer ·  Engineering ·  Engineers · /engine)*
- `key R_z`: -using ·  inputs ·  using · ptoms ·  Inputs · —in · —for · iga  *(init:  Engineer ·  engineering ·  Engineering · Engineering ·  Engineers)*
- `query S`: VENTORY ·  inventory ·  salesman ·  输入 · _valid · Inventory ·  tableName · cars  *(init:  industrial ·  architectural ·  Autodesk · surface ·  semiconductor)*
- `query S_z`: VENTORY · gressive · (samples ·  sklearn · .preventDefault · .Modified · .Schema · Classes  *(init:  Autodesk ·  CNC ·  problème · urface ·  manufact)*
- `query R`: nex ·  {}. · hausen · iens ·  records · ilia · ificial · inden  *(init:  engineering ·  Engineering · Engineering ·  engineers ·  Engineers)*
- `query R_z`: nex ·  {}. · inden · hausen · ificial · mons ·  perimeter ·  records  *(init:  engineering · Engineering ·  Engineering ·  engineers ·  Engineers)*

**Top keys:**

-  the methods depending on available information and the type of⟪ business⟫ and transaction
- ermo has been producing high quality products, mainly chairs⟪ and⟫ tables,
- Tourism is an interactive relationship among tourists, local⟪ businesses⟫, and
-  to the brain may occur at the time of the⟪ accident⟫, or
-  way for your writing process.⏎⏎The objective of a⟪ business⟫ communicator is
- pest, maybe. In case you are licensed⟪ builder⟫ considering style
- Each cell must keep millions of protein molecules properly⟪ functional⟫ and avoid
- fy everyone if you're going to be a family⟪ restaurant⟫. It

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  assurance that the result accurately reflects your company⟦’s⟧  →   that the result accurately reflects your⟪ company⟫’s  (0.11, h6)
-  an interactive relationship among tourists, local businesses⟦,⟧  →   relationship among tourists, local businesses⟪,⟫ and  (0.16, h6)
-  higher levels of product innova- t⟦ions⟧  →   share predicts higher levels of product⟪ innov⟫a  (0.29, h6)
-  errors and costs while significantly increasing the amount⟦ of⟧  →   consolidating costs as well as⟪ manufacturing⟫.  (0.15, h6)
-  become unemployed.Farmers may face lower⟦ sales⟧  →   may even become unemployed.Farm⟪ers⟫ may  (0.27, h6)
- must keep millions of protein molecules properly functional⟦ and⟧  →   of proteostasis⏎⏎Each⟪ cell⟫   (0.21, h6)

#### L4 kv3 c80 (head h7) — work 0.014, rate 0.549 | cos(k, init)=0.39, cos(q, init)=0.36, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`: __)\n\n\n ·  ^= · .sz ·  生命周期 · _estimators · _THREADS ·  })\n\n\n · ."\n\n\n  *(init:  Revolutionary ·  boosted ·  Story · _target ·  revolution)*
- `key S_z`:  ^= · _THREADS · .nextToken · .FLOAT · _estimators · .Std · .sz · .labels  *(init: _target · _entries ·  Responses ·  Revolutionary ·  boosted)*
- `key R`: -covered ·  covering ·  people · lessly ·  covers ·  ())\n ·  fl · ides  *(init: any · fter · esty · -writing · unter)*
- `key R_z`: -covered ·  drawing ·  fl ·  bol ·  covering ·  we · erved · ides  *(init: -writing · any · fter · esty · .writer)*
- `query S`: _estimators ·  ک · .pop · .Flags ·  Widgets · он · oric · .imshow  *(init: $headers · stime ·  PIL · .login ·  reloading)*
- `query S_z`:  ک · _estimators · .Flags ·  frameborder · .pop ·  Widgets · .setVertical · .getItems  *(init: $headers · stime · \tlogging ·  PIL · exec)*
- `query R`: gard ·  proven · 径 · лат ·  power ·  getattr · ients · {}.  *(init: azzi · izr ·  logical ·  amen · .inc)*
- `query R_z`: gard ·  proven · лат · leri · -testing · .How · tries ·  trials  *(init: azzi · .= ·  logical · .utilities ·  amen)*

**Top keys:**

-  level — men who could think and act independently.⟪ The⟫ totalitarian system
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually
-  intelligence operations across the region and control natural resources.⟪ The⟫ US has
-  started building stores in St. Louis and Atlanta.⟪ The⟫ markets were
-  your link it does not sound applicable at all.⟪ The⟫ market cares
- ualized sexual antics don't represent open society.⟪ The⟫ past society
-  Leaf Logo encrusted across his sternum.⟪ The⟫ microscopic media

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to grow into a man that don't⟦ involve⟧  →   it or not, there are⟪ ways⟫ to  (0.29, h7)
-  “Hitler’s dictatorship,” he said⟦,⟧  →  Hitler’s dictatorship,” he⟪ said⟫,  (0.26, h7)
-  Felipe Lopez went for less money. Even⟦ using⟧  →   Colletti's worst offseason⟪ decisions⟫,  (0.26, h7)
-  Kgs., 43 Kgs.,⟦ ⟧  →  ?⏎⏎⏎⏎⏎⏎⏎The body weight of⟪ seven⟫ students  (0.77, h7)
-  by Courtney C. Stevens. I loved⟦ it⟧  →   my favorite books of this year⟪ was⟫ F  (0.33, h7)
-  them (well, most of them⟦ did⟧  →  4.6 billion in debt⟪ and⟫ investors  (0.18, h6)

### L4 kv4

#### L4 kv4 c81 (head h8) — work 0.032, rate 0.577 | cos(k, init)=-0.02, cos(q, init)=0.13, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably ·  dearly ·  commonplace ·  overwhelmingly ·  amazingly ·  firsthand ·  ironically ·  supposedly  *(init:  pulls ·  huge ·  pulled ·  pack ·  crates)*
- `key S_z`:  dearly · pathname ·  firsthand ·  seulement ·  commonplace ·  simplement ·  offseason ·  Weinstein  *(init: , ·  crates · ,user · ,arg · ,st)*
- `key R`: ► · pte ·  \xa0 ·  supposed · OST ·  » · \xa0 ·  clap  *(init: gie · king · ug · ls · land)*
- `key R_z`: ► ·  xo · _ns · Individual ·  \xa0 ·  belong · -js ·  Restoration  *(init: king · strt · gie · ug · CKER)*
- `query S`:  a ·  an ·  they ·  the ·  He ·  At ·  her ·  A  *(init: Gre · erguson · Trigger · vk ·  turf)*
- `query S_z`:  to · to · / ·  a ·  M ·  of ·  To · :  *(init: vk · , · erguson ·  meget · Gre)*
- `query R`:  kind ·  KIND ·  ifs ·  things ·  kinds ·  theirs · eron · ils  *(init: INGS · king · aging · /he · young)*
- `query R_z`:  KIND ·  ifs ·  kind · _geom ·  logical · <v · tems · _js  *(init: king · upper · aging · young · INGS)*

**Top keys:**

-  governments, is in the midst of a data re⟪naissance⟫. For
-  shocked or stunned you? Probably you were under the⟪ influence⟫ of a
- ated to make headlines and causing widespread damages to enterprises⟪.⟫ The truth
-  Migration', as I don't see how PHP fits⟪ into⟫ the equation
-  helping Haiti have focused on large programs and government intervention⟪.⟫ My experience
-  ⏎8. What book character do you most identify⟪ with⟫?⏎The
- . What are you getting into by installing solar panels⟪?⟫ How will
-  unnecessary drama. The interesting parts were few and far⟪ between⟫, but

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you’ve ever been poor, you know⟦ that⟧  →   ever been poor, you know⟪ that⟫ IKE  (1.00, h8)
-  is small, can be a daunting task⟦.⟧  →  , can be a daunting task⟪.⟫ Management  (0.98, h8)
-  couple, who happen to have intellectual disabilities⟦.⏎⏎⟧  →   who happen to have intellectual disabilities⟪.⏎⏎⟫Gab  (1.00, h8)
-  from the proteostasis failure. ⟦⏎⏎⟧  →   proteostasis failure. ⟪⏎⏎⟫My  (0.96, h8)
-  have focused on large programs and government intervention⟦.⟧  →   on large programs and government intervention⟪.⟫ My  (1.00, h8)
-  is a supplier component and body the fire⟦.⟧  →   supplier component and body the fire⟪.⟫ However  (1.00, h8)

#### L4 kv4 c68 (head h8) — work 0.028, rate 0.575 | cos(k, init)=0.09, cos(q, init)=0.14, cos(k, q)=-0.02

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably ·  commonplace ·  overwhelmingly ·  dearly ·  desperately ·  amazingly ·  relentlessly ·  firsthand  *(init: rome · illi · ри · acier · izar)*
- `key S_z`: pathname ·  commonplace ·  simplement · existent ·  dearly ·  firsthand ·  offseason ·  seulement  *(init: ly · ome · ive · ious · rome)*
- `key R`: ► ·  \xa0 · :\n · 稿 ·  » · _ns · \u200c · pte  *(init: xic · akis · eto · otto · ount)*
- `key R_z`: ► · _ns · lero · \u200c ·  \xa0 · ADING · Individual · -js  *(init: xic · onal ·  impost ·  cocos · ounding)*
- `query S`:  innovate ·  evenings ·  inventions ·  fullName ·  mundane ·  sorrow · outfile ·  evening  *(init:  Bulgaria ·  butterfly ·  jewellery ·  hypocrisy ·  gigantic)*
- `query S_z`: UpdateTime ·  fullName · intval · outfile ·  tamil · VILLE ·  automat ·  settlements  *(init:  whims ·  pixmap ·  butterfly ·  fruity ·  Hydra)*
- `query R`: , · ' ·  and · -adjust · -g · -m · /re · heet  *(init: -like · (ph · ès ·  after · ruc)*
- `query R_z`: , · -m · /re · ' · -g · -in · -adjust · /ex  *(init:  after · (ph ·  with · -like · ruc)*

**Top keys:**

-  governments, is in the midst of a data re⟪naissance⟫. For
-  was removed from many cocktails was due to some bad⟪ publicity⟫. At
-  shocked or stunned you? Probably you were under the⟪ influence⟫ of a
-  they typically carry large sums of money and other valu⟪ables⟫. Second
-  unnecessary drama. The interesting parts were few and far⟪ between⟫, but
-  cheap political point. Below represent some I'm aware⟪ of⟫:⏎⏎1
- ated to make headlines and causing widespread damages to enterprises⟪.⟫ The truth
-  ⏎8. What book character do you most identify⟪ with⟫?⏎The

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and ignorance. And there's always a⟦ loophole⟧  →  . And there's always a⟪ loophole⟫ out  (1.00, h8)
-  of the group’s worst singers at the⟦ forefront⟧  →   group’s worst singers at the⟪ forefront⟫,  (1.00, h8)
- . The interesting parts were few and far⟦ between⟧  →   interesting parts were few and far⟪ between⟫,  (0.99, h8)
-  rather than go through all the nitty⟦ gritty⟧  →   go through all the nitty⟪ gritty⟫,  (1.00, h8)
-  such as your business quickly scans the blog⟦osphere⟧  →   your business quickly scans the blog⟪osphere⟫ of  (1.00, h8)
- ism and psychotherapy⏎⏎Four Noble Truth⟦s⟧  →   psychotherapy⏎⏎Four Noble Truth⟪s⟫⏎  (0.93, h8)

#### L4 kv4 c47 (head h8) — work 0.017, rate 0.453 | cos(k, init)=0.14, cos(q, init)=0.29, cos(k, q)=+0.41

**Lens reads (trained; init in parentheses):**

- `key S`:  Arn ·  Plasma ·  Surveillance ·  Venezuelan · .Bitmap ·  Astros ·  Tamil ·  Venezuel  *(init:  Orlando ·  Manhattan ·  Panda ·  Philips ·  Slovakia)*
- `key S_z`: ulton ·  Arbeits ·  Arn ·  Astros · .validators ·  Garc · .Bitmap ·  Venezuelan  *(init:  Manhattan ·  Orlando ·  Panda ·  Finnish ·  Philips)*
- `key R`:  (< · /L · /C · /non ·  and ·  (> · /G · worth  *(init: apore ·  actually ·  Santana · ville · -like)*
- `key R_z`:  (< · ( · / ·  ( · /G ·  and · - · /non  *(init:  actually ·  allow ·  effectively · -like ·  Santana)*
- `query S`: \tb · \tV · (V · _V · \tB · \tC · (M · \tM  *(init:  Norway ·  Oman · Fran ·  Nordic · Min)*
- `query S_z`: \tV · _V · \tb · (V · [in · \tM · *b · \tB  *(init:  Milano · mans · ylon ·  Portug · Min)*
- `query R`: oriously · ets · irs · cludes · men · arat · ARS · less  *(init: stad · shire · /Y · yre · -Y)*
- `query R_z`: cludes · arat · -B · frican · bere · -T · /P · pack  *(init: -Y ·  lets · -P · -European · -educated)*

**Top keys:**

-  on your internet browser to use the DI calculator.⏎⏎⟪kJ⟫ per day
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
- .g. blocksMap, datanodeMap,⟪ leases⟫, needed
-  a better cocktail.⏎⏎Cocktails like the P⟪isco⟫ Sour and
-  • Drill⏎⏎Total Cost: $140⏎⏎C⟪ubby⟫ inspiration⏎⏎
- uttas · Mahayana Sutras⏎⟪Vin⟫aya ·
-  Cyrus is to Hilary Duff.⏎⏎The Calgary⟪ Kingston⟫ hockey phen
-  A formal work-up using imaging studies such as s⟪ialog⟫ram,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  simply to make a better cocktail.⏎⏎C⟦ock⟧  →   the use of egg whites in⟪ cocktail⟫ recipes  (0.45, h8)
-  it below.⏎⏎  • Soya Iso⟦fl⟧  →   below.⏎⏎  • Soya⟪ Iso⟫fl  (0.25, h9)
-  Daily Intake Calculators.⏎⏎The Australian⟦ Food⟧  →  ake Calculators.⏎⏎The Australian⟪ Food⟫ and  (1.00, h8)
- . They have about thirty 50-foot⟦ hook⟧  →   have about thirty 50-foot⟪ hook⟫-and  (0.99, h8)
-  below steps.⏎⏎You can use PHP_⟦Im⟧  →  All subfolders) from one⟪ imap⟫ server  (0.24, h8)
- ’s helpful to hire a chartered business⟦ val⟧  →   business owners need to know about⟪ valuation⟫⏎⏎  (0.42, h8)

#### L4 kv4 c6 (head h9) — work 0.014, rate 0.602 | cos(k, init)=0.05, cos(q, init)=0.22, cos(k, q)=+0.50

**Lens reads (trained; init in parentheses):**

- `key S`:  maybe ·  really ·  seems ·  Maybe ·  seemed · ’ve ·  Only · maybe  *(init:  kul ·  cos ·  Kul ·  so ·  Cos)*
- `key S_z`:  Only ·  till ·  bring ·  Having ·  only ·  makes ·  brings ·  even  *(init:  so ·  kul ·  cos ·  Kul · asa)*
- `key R`:  very ·  too ·  what ·  those ·  three · fully ·  things ·  precisely  *(init: oot ·  far · alchemy ·  damn · awk)*
- `key R_z`:  very ·  what ·  those ·  too ·  three ·  them ·  precisely ·  how  *(init:  far · otlin · BoundingBox ·  ZX ·  reports)*
- `query S`:  things ·  actually ·  really ·  perhaps ·  certainly ·  therefore ·  definitely ·  maybe  *(init:  carne · clared · itte · 174 ·  Cheng)*
- `query S_z`:  else ·  things ·  also ·  ones ·  them ·  own ·  definitely ·  way  *(init: clared · itte · cheid ·  JC · _recv)*
- `query R`:  things ·  what ·  those ·  something ·  somebody ·  someone ·  everything ·  how  *(init: fully · putation ·  enough · aws ·  Scripts)*
- `query R_z`:  things ·  what ·  the ·  those ·  something ·  someone ·  it ·  them  *(init: putation ·  scripts · aws ·  ', · fully)*

**Top keys:**

-  Reference source index counter each time, the view that⟪ she⟫ is accustomed
-  as of November 1st 2015.⏎⏎⟪All⟫ posts will
-  a way out of low-paying part-time jobs.⟪ While⟫ Saskatchewan’s
-  they may behave as invasive species and spread disease.”⟪ While⟫ the fear
- , it doesn’t have to be this way!⟪ With⟫ a little
- , I initially assumed my tiny house would⟪ ⟫use solar
-  about valuation⏎⏎Read time: 3 minutes⏎⏎⏎⟪As⟫ a business
-  one person from Napanee has, huh?)⏎⏎⟪While⟫ we're

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  profiling in public health epidemiology is not⟦ really⟧  →  ⟪⏎⏎⟫Volume  (0.33, h9)
-  am obsessed with this genre⟦ right⟧  →  ⟪This⟫ blog  (0.46, h9)
-  stress, posture, and exercise may help⟦ to⟧  →  , posture, and exercise may⟪ help⟫ to  (0.49, h9)
- Raw eggs are all the rage these days⟦ if⟧  →  ⟪Written⟫ by  (0.51, h9)
- ⏎⏎This guide addresses tourist crime, beginning⟦ by⟧  →  ⟪201⟫5  (0.49, h9)
- ’ve reviewed themes for NARUTO,⟦ but⟧  →  ⟪K⟫ur  (0.26, h9)

### L4 kv5

#### L4 kv5 c127 (head h10) — work 0.046, rate 0.428 | cos(k, init)=0.04, cos(q, init)=-0.01, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`: nThe · >The · :The · The · tbody ·  The · .The ·  vm  *(init: Second · だ · skb ·                 · .We)*
- `key S_z`: tbody · 」\n\n · Addresses · .…\n\n ·  vm · ="">\n · ！” · nThe  *(init: だ ·                 · skb · ция · ccess)*
- `key R`:  he · lessly ·  said ·  past · ()")\n · United ·  trop ·  Astr  *(init: oud · aidu ·  subsystem ·  issue · aims)*
- `key R_z`:  said ·  Durham ·  says · CU ·  trop ·  UK · pr ·  literally  *(init:  shipment ·  issue · /kg ·  issued ·  KM)*
- `query S`:  tamil ·  UserProfile · PopupMenu · 监 ·  freshwater · \tserver ·  COMPUT ·  Québec  *(init:  Priority · sj ·  packet ·  hemat · priority)*
- `query S_z`:  tamil · 监 ·  COMPUT · VILLE · PopupMenu ·  Québec · _ENCODE ·  lup  *(init: sj ·  mise · icast ·  hemat · datap)*
- `query R`: , · ' ·  and · / · -adjust · . · -m · -  *(init: AEA · arger ·  flagship · ROP · .by)*
- `query R_z`: , · / · . · -m · ' · -adjust ·  and · /s  *(init:  very ·  within ·  competent ·  flagship ·  disparity)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Find a Lawyer⏎⏎More Options⏎⏎Donald⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.65, h10)
-  does binary options brokers make money⏎⏎Instant⟦ payments⟧  →   options brokers make money⏎⏎Instant⟪ payments⟫⏎⏎  (0.50, h11)
- 2 0 1 4 Each⟦ location⟧  →  0 1 4 Each⟪ location⟫ features  (0.32, h11)
-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.52, h11)
-  hence the similar title.smoke⏎⏎Pred⟦ator⟧  →  Pred⟪ator⟫ of  (0.35, h10)
- ⏎⏎Total Cost: $140⏎⏎C⟦ubby⟧  →  ⟪Simple⟫ Adjustable  (0.54, h10)

#### L4 kv5 c66 (head h11) — work 0.035, rate 0.416 | cos(k, init)=0.35, cos(q, init)=0.07, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`: nThe · >The · :The · The ·  The · .The · tbody ·  vm  *(init:  guesses ·  insects ·  micro · Guess ·  brewing)*
- `key S_z`: tbody · 」\n\n · .…\n\n · Addresses · nThe · @\n\n · ="">\n ·  vm  *(init: Guess ·  brushes ·  guesses ·  brewing ·  micro)*
- `key R`: lessly ·  said ·  he ·  saying · United ·  really ·  UK · ()")\n  *(init: \xa0 · .\n\n · \xa0\n · \ufeff\n\n · \xa0\xa0)*
- `key R_z`:  said · , ·  says ·  UK · CU ·  Durham · lessly ·  that  *(init: \xa0 · .\n\n · \ufeff\n\n · . ·  further)*
- `query S`:  a ·  an ·  the ·  they ·  he ·  his ·  He · ”)  *(init: ReadWrite · -review ·  editorial · _and · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n)*
- `query S_z`:  to ·   ·  a ·  - · / · ) · : · -  *(init: ReadWrite · okit · -review · ört · _and)*
- `query R`:  kind ·  KIND ·  things · afa · ones ·  theirs ·  shortest · ------+  *(init: itar · @s ·  blackout · UNT · @m)*
- `query R_z`:  KIND · afa · _geom · tems · )(\n ·  kind ·  ruthless · __.__  *(init: _hp · _consumer ·  Consumer ·  BLACK ·  blackout)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually
-  we could face if emissions continue to grow unchecked.⏎⏎⟪The⟫ effects of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  5020 Bergen⏎⏎proteome⟦ ⟧  →  ⟪•⟫ E  (0.51, h11)
-  the Most Ridiculous Thing I’ve⟦ ⟧  →  ⟪Why⟫ “  (0.55, h11)
-  binary options brokers make money⏎⏎Instant payments⟦⏎⏎⟧  →  ⟪Gain⟫ up  (0.36, h11)
-  a Lawyer⏎⏎More Options⏎⏎Donald Sterling⟦,⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.58, h11)
-  5 6 18 Next⏎⟦"⟧  →  ⟪Hell⟫'s  (0.52, h11)
-  New Page⏎Add New Page Talk0⟦⏎⏎⏎⟧  →  ⟪Psych⟫ology  (0.51, h11)

#### L4 kv5 c15 (head h11) — work 0.015, rate 0.472 | cos(k, init)=0.43, cos(q, init)=0.65, cos(k, q)=+0.48

**Lens reads (trained; init in parentheses):**

- `key S`:  furious ·  brutality ·  dangerous ·  scandals ·  angry ·  thugs ·  damage ·  disasters  *(init:  bomb ·  vulnerabilities ·  Bomb ·  disasters ·  bombs)*
- `key S_z`:  furious · 异常 ·  brutality ·  narc · .exception ·  scandals · .bad ·  volatility  *(init:  bomb ·  vulnerabilities ·  Bomb ·  bombs · bomb)*
- `key R`:  perpetrated ·  inflicted ·  retaliation ·  Severity ·  severity ·  caused · escal ·  worse  *(init:  deton · fatal ·  deadliest ·  lethal ·  devastating)*
- `key R_z`:  perpetrated ·  caused ·  inflicted ·  blamed · -ca ·  escalate ·  retaliation ·  causing  *(init:  deton ·  Prevention · fatal ·  explosives ·  terrorism)*
- `query S`:  dangerous ·  violent ·  severe ·  menacing ·  blamed ·  attackers ·  dangers ·  nasty  *(init:  dangerous ·  threat ·  lethal ·  terrorists ·  violent)*
- `query S_z`:  dangerous ·  impunity · >alert ·  Dangerous · Damage ·  menacing ·  attackers ·  Criminal  *(init:  terror ·  victims ·  threat ·  deadliest ·  victim)*
- `query R`:  perpetrators · ronic ·  victims · Severity · escal ·  severity ·  Severity ·  symptoms  *(init:  victims ·  fatalities ·  Deaths ·  Victims ·  victim)*
- `query R_z`:  perpetrators ·  victims ·  torment ·  FX · Severity ·  Victims ·  fatalities ·  symptoms  *(init:  victims ·  fatalities ·  Victims ·  Deaths ·  victim)*

**Top keys:**

-  the place of clean air. The house was on⟪ fire⟫!⏎Rec
-  the Middle East, believing that by so doing regional⟪ tensions⟫ would be
- –without an authoritative, trained presence to confront law⟪lessness⟫–we
-  with remarkable acuteness, he described the Nazi⟪ tyranny⟫ and analyzed
- .⏎⏎Treatment is initially directed to halting any acute⟪ infection⟫ by the
- . Brain injury can occur when the head has been⟪ struck⟫ usually by
- .⏎⏎The Gandhi I knew would have said that sexually⟪ assaulted⟫ females should
-  will always state that the risk of someone getting food⟪ poisoning⟫, or

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  believing that by so doing regional tensions would⟦ be⟧  →   believing that by so doing regional⟪ tensions⟫ would  (0.89, h11)
- usion or Concussion⏎⏎A contusion⟦ or⟧  →  Types of head injuries:⏎⏎Cont⟪usion⟫ or  (0.34, h11)
- uteness, he described the Nazi tyranny⟦ and⟧  →  ess, he described the Nazi⟪ tyranny⟫ and  (0.45, h11)
-  the door and got out. The flames⟦ were⟧  →   door and got out. The⟪ flames⟫ were  (0.54, h11)
-  (e.g., robbery, burglary)⟦ in⟧  →   economic crimes (e.g.,⟪ robbery⟫,  (0.17, h11)
-  pain of the gland. Sometimes the pain⟦ is⟧  →   flow gives rise to swelling and⟪ pain⟫ of  (0.46, h11)

#### L4 kv5 c12 (head h11) — work 0.013, rate 0.562 | cos(k, init)=0.17, cos(q, init)=0.34, cos(k, q)=+0.46

**Lens reads (trained; init in parentheses):**

- `key S`: (network · Network ·  slavery · population ·  networks · conn · -Mobile ·  Network  *(init:  psychologist · ,\n\n\n · "),\n\n ·  Perhaps ·  psychologists)*
- `key S_z`: (network · _VALIDATE · romosome ·  isValid · CREASE · ponential · _weight · -Mobile  *(init:  psychologist ·  psychologists · reetings · .pow · tures)*
- `key R`:  capacity · capacity · vod ·  pled · issippi · VERT · UPI ·  Capacity  *(init:  either · aur ·  face · urer ·  somewhere)*
- `key R_z`: -powered · -cap · VERT · issippi · capacity ·  capacity · -controlled ·  في  *(init:  an ·  pond · aur ·  somewhere · urer)*
- `query S`: (network · .Cluster · countries · (nums · /types ·  cfg ·  isConnected · _VALIDATE  *(init:  inexpensive ·  FDA ·  stressful ·  cheapest ·  beneficial)*
- `query S_z`: ISMATCH · .Cluster · (network · _ctl · _VALIDATE · _DOT · countries · /types  *(init:  FDA ·  localStorage ·  Volt ·  configFile · .lower)*
- `query R`: urities ·  subclasses ·  ihren · urity · strom ·  eligibility · ereg · .security  *(init:  dial · imen ·  trials ·  insurance · zt)*
- `query R_z`: .security · urities ·  eligibility ·  ihren ·  fraud ·  Entre ·  cof · .role  *(init:  dial ·  insurance ·  trials ·  insurers ·  Insurance)*

**Top keys:**

-  to find out you are pregnant (especially if birth⟪ control⟫ was applied
-  do it is simple. If the number of email⟪ accounts⟫ that you
-  come to talk about the passive generation of income through⟪ cryptocurrencies⟫, and
- ing your body into thinking its low on oest⟪rogen⟫. Your
- , datanodeMap, leases, neededRep⟪lication⟫, pending
-  and loss of trust of its data. Cryptocurrency⟪ mining⟫ malware was
-  excess⏎Prolactin excess⏎Dial⟪ysis⟫ therapy⏎
-  discovery of neutron stars sparked interest in gravitationally⟪ collapsed⟫ compact objects

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  are pregnant (especially if birth control was⟦ applied⟧  →   are pregnant (especially if birth⟪ control⟫ was  (0.92, h11)
-  a cryptocurrency is a digital currency, designed⟦ to⟧  →  The official theory says that a⟪ cryptocurrency⟫ is  (0.24, h11)
-  option is if you have a VPN set⟦ up⟧  →   option is if you have a⟪ VPN⟫ set  (0.25, h11)
-  deficits in opti ons adults at risk⟦ for⟧  →   opti ons adults at risk⟪ for⟫ schizophrenia  (0.30, h11)
-  so for instance I had my dd on⟦ cl⟧  →   meant to be a natural cl⟪omid⟫ but  (0.64, h11)
-  were also suggested to check their bank and⟦ credit⟧  →   suggested to check their bank and⟪ credit⟫ card  (0.49, h11)

### L4 kv6

#### L4 kv6 c124 (head h12) — work 0.056, rate 0.624 | cos(k, init)=0.09, cos(q, init)=0.15, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  ironically ·  basically ·  recently ·  guts ·  dope ·  presumably ·  mainly  *(init: _,\n · (-- · ...\r\n · ,"\n · ."\n\n\n)*
- `key S_z`:  dope ·  ironically ·  guts ·  purposely ·  btw ·  vaguely ·  nutshell ·  hopefully  *(init: _,\n · (-- · ...\r\n · -by · (_,)*
- `key R`: lä · pta · OST · ucc · anka · pez · &C · ″  *(init: angel · gone · esity · oz · que)*
- `key R_z`: pod · ucc · lä · kc · (an · athroom · _pod · Organization  *(init: angel · oz · _guess ·  caring ·  PED)*
- `query S`:  a ·  an ·  So ·  To · 'm ·  A ·  It · ’m  *(init:  tall ·  tether · veral · (h ·  thinly)*
- `query S_z`:  To ·  to · to · a · To ·  that ·  a ·  as  *(init: _,\n ·  tether · _All · .< · \tcont)*
- `query R`:  ifs · ooo · rog ·  things · phans · oooo · thin · ils  *(init: esk · ョ · fte · iyor · ennes)*
- `query R_z`: ooo ·  ifs · oooo · )(\n · _geom · RES · %M ·  reasonable  *(init: esk · ョ · eggies · NodeType · iyor)*

**Top keys:**

- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  have not come across a song that IS tied to⟪ the⟫ series and
-  a disaster waiting to implode. Put those two into⟪ the⟫ smolder
-  See map.⏎⏎Life cycle[edit]⏎⏎Based on⟪ the⟫ climate in
-  December, we saw over 500 million customers of⟪ the⟫ Marriot
-  read your body might react slightly better taking them in⟪ the⟫ morning but
-  apply to you and calculate:⏎⏎*You must have⟪ javascript⟫ enabled on

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- amoto, environmental uncertainty predicts administrative innovation,⟦ and⟧  →  ⟪Gain⟫ up  (0.51, h12)
-  practices designed to enhance sustained voluntary attention,⟦ and⟧  →  ⟪Psych⟫ology  (0.40, h12)
-  reviewed themes for NARUTO, but⟦ I⟧  →  ⟪K⟫ur  (0.27, h12)
-  the submandibular gland duct with⟦ the⟧  →  ⟪Select⟫ Page  (0.41, h12)
-  local high school teams. Each month,⟦ the⟧  →  ⟪Restaurant⟫ Development  (0.50, h12)
-  the LET command. That's right...⟦ the⟧  →  ⟪It⟫'s  (0.37, h12)

#### L4 kv6 c78 (head h13) — work 0.048, rate 0.614 | cos(k, init)=0.06, cos(q, init)=-0.06, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  ironically ·  mainly ·  largely ·  recently ·  presumably ·  dope ·  purposely  *(init: Stack ·  sword ·  blades ·  cock ·  Blade)*
- `key S_z`:  dope ·  ironically ·  purposely ·  guts ·  nutshell · avs ·  btw · `s  *(init:  Ghost · Stack ·  Blade ·  blades · .Stack)*
- `key R`: lä · &C · anka · OST · ucc · kc · pta ·  […  *(init: er · fish · leg · eren · smith)*
- `key R_z`: pod · kc · lä · .Source · .*( ·                \n · _experiment · Experiment  *(init: fish · leg ·  AZ · er · scroll)*
- `query S`: And ·  a ·  And ·  To ·  an ·  has ·  so ·  the  *(init: Bah ·                                      · 551 ·  Vish · 651)*
- `query S_z`:  as ·  to · to ·  with ·  that · td ·  To · -  *(init:                                      · ibus · Bah · \x19 · mailer)*
- `query R`:  things ·  others ·  what ·  ifs ·  yours ·  ours · yl · ooo  *(init: け · aret · cock · antt · [,)*
- `query R_z`: _CP · ooo ·  satisfy · fy · tems ·  things · yl · /is  *(init: け · ."\n · hints · grep · aret)*

**Top keys:**

- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
-  have not come across a song that IS tied to⟪ the⟫ series and
-  See map.⏎⏎Life cycle[edit]⏎⏎Based on⟪ the⟫ climate in
-  tourist crime, beginning by describing the problem and reviewing⟪ the⟫ factors that
-  Alzheimer’s disease and Parkinson’s disease - stem from⟪ the⟫ proteost
-  one is going to mourn Donald Sterling's departure from⟪ the⟫ NBA.
-  of heat-related deaths to continue to grow if we⟪ dont⟫ do something
-  Main Page⏎⏎Chapter 5: My First Sort⟪ie⟫⏎⏎We

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Bergen⏎⏎proteome dynamics⟦ and⟧  →  ⟪•⟫ E  (0.64, h13)
-  Store Concepts Paper Sonora, Mexico was⟦ the⟧  →  ⟪Gu⟫ill  (0.59, h13)
-  in the series. This book dragged on⟦ and⟧  →  ⟪Read⟫ The  (0.60, h13)
- ley‘s follow-up to his popular (⟦and⟧  →  ⟪Tag⟫ Archives  (0.59, h13)
- ium nitrate. They view categorized groups⟦ as⟧  →  ⟪Gain⟫ up  (0.33, h13)
- . The size and number, as well⟦ as⟧  →  ⟪Select⟫ Page  (0.60, h13)

#### L4 kv6 c38 (head h12) — work 0.041, rate 0.621 | cos(k, init)=0.31, cos(q, init)=0.06, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  ironically ·  oddly ·  basically ·  guts ·  presumably ·  recently ·  vaguely  *(init:  operate ·  altering ·  circulated ·  foul ·  operates)*
- `key S_z`:  dope ·  guts ·  ironically ·  purposely ·  nutshell ·  Quickly ·  vaguely ·  hopefully  *(init:  foul ·  altering ·  ing ·  i ·  circulated)*
- `key R`: lä · anka · pta · OST · AGO · ucc · &C · UTO  *(init:  against ·  Mayer · ard · helm ·  alors)*
- `key R_z`: pod · lä ·  boxes · .*( · athroom · .Source · kc ·                \n  *(init:  alors ·  Mayer · helm ·  strike · (est)*
- `query S`:  multif ·  sevent ·  fict ·  inter ·  randomly ·  custom ·  Virtual ·  virtual  *(init:  operate ·  operates ·  operated ·  utilizes ·  utilize)*
- `query S_z`:  multif · Thank ·  uint ·  Antib ·  exhilar ·  fict ·  sevent ·  larg  *(init:  utilise ·  utilizes ·  utilized ·  utilize ·  operates)*
- `query R`: -m · p · / · /re · /m · -g · jem · -d  *(init:  util · pez · empo ·  various ·  precisely)*
- `query R_z`: -m · / · /m · -re · p · /d · -g · /f  *(init: (est ·  precisely ·  vital ·  util ·  various)*

**Top keys:**

- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  have not come across a song that IS tied to⟪ the⟫ series and
-  a disaster waiting to implode. Put those two into⟪ the⟫ smolder
-  one is going to mourn Donald Sterling's departure from⟪ the⟫ NBA.
-  Alzheimer’s disease and Parkinson’s disease - stem from⟪ the⟫ proteost
-  See map.⏎⏎Life cycle[edit]⏎⏎Based on⟪ the⟫ climate in
-  of heat-related deaths to continue to grow if we⟪ dont⟫ do something

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.83, h13)
- 0⏎up to 92%⏎Minimum⟦ deposit⟧  →  ⟪Gain⟫ up  (0.90, h13)
- hism and psychotherapy⏎⏎Four Noble⟦ Truth⟧  →  ⟪Psych⟫ology  (0.75, h13)
- ⏎    The Group for those Using,⟦ Ab⟧  →   The Group for those Using,⟪ Ab⟫using  (0.40, h12)
- , hence the similar title.smoke⏎⏎⟦Pred⟧  →  ⟪Pred⟫ator  (0.40, h12)
-     5020 Bergen⏎⏎prote⟦ome⟧  →  ⟪•⟫ E  (0.64, h13)

#### L4 kv6 c1 (head h12) — work 0.035, rate 0.625 | cos(k, init)=0.11, cos(q, init)=0.11, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  ironically ·  dope ·  recently ·  stuff ·  purposely ·  hype ·  mentality  *(init:  gotten ·  Getting ·  getting · Getting ·  Get)*
- `key S_z`:  dope ·  purposely ·  nutshell · ize · _about ·  hopefully ·  ironically ·  guts  *(init:  gotten · Getting ·  Get ·  get ·  Getting)*
- `key R`: lä · anka · pta · ippo · &C · OST · ″ · pez  *(init: lies · tings · ting · son · "E)*
- `key R_z`: pod · .*( · .Source · lä · kc · AG · (an · athroom  *(init: "E · tings · lies ·  rid ·  ")*
- `query S`:  oneself ·  beneficial ·  known ·  useful ·  themselves ·  itself ·  himself ·  yourself  *(init:  getting ·  gotten ·  get ·  Getting ·  gets)*
- `query S_z`:  known · uania ·  himself ·  oneself ·  beneficial ·  themselves · known ·  herself  *(init:  get ·  gotten ·  getting · get ·  Get)*
- `query R`: , · . · \n ·  in · lement · .\n ·  pattern · \n\n  *(init: tings · TING · elah · eil ·  rid)*
- `query R_z`: , · . ·  in · .\n · \n · \n\n · -le · .\n\n  *(init: 268 · tings · TING ·  rid ·  Corinth)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
-  have not come across a song that IS tied to⟪ the⟫ series and
-  a disaster waiting to implode. Put those two into⟪ the⟫ smolder
-  one is going to mourn Donald Sterling's departure from⟪ the⟫ NBA.
-  in 2009. As an active user of⟪ the⟫ site,
-  December, we saw over 500 million customers of⟪ the⟫ Marriot
-  See map.⏎⏎Life cycle[edit]⏎⏎Based on⟪ the⟫ climate in

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Salivary Stones⏎⏎Salivary⟦ stones⟧  →  ⟪Select⟫ Page  (0.81, h13)
-  hence the similar title.smoke⏎⏎Pred⟦ator⟧  →  ⟪Pred⟫ator  (0.77, h13)
-  no warranty, express or implied, is⟦ given⟧  →  , express or implied, is⟪ given⟫ in  (0.44, h12)
-  china trade war start.⏎⏎Us china trade⟦ war⟧  →  ⟪﻿⟫Us  (0.64, h13)
-  are doomed. It’s Chazistan⟦ everywhere⟧  →  . It’s Chazistan⟪ everywhere⟫.⏎⏎  (0.64, h12)
-   Listening to this though fits Rock so⟦ well⟧  →   to this though fits Rock so⟪ well⟫ because  (0.72, h12)

### L4 kv7

#### L4 kv7 c107 (head h14) — work 0.042, rate 0.475 | cos(k, init)=0.28, cos(q, init)=0.26, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  ”\n\n · ===========\n · Emb · NEWS ·  Emb · .''\n\n · 」\n\n ·  Inspir  *(init: ]'). · ')]\n · ").\n · )).\n · '))\n)*
- `key S_z`:  ”\n\n · ===========\n · 」\n\n · Publication · ？” ·  :\n\n · NEWS ·  Emb  *(init: tbody · ]'). · '). ·  ==== · ’.)*
- `key R`:  FULL ·  Young · \ufeff\n · SPORT ·  safest ·  Tus ·  humble ·  scrolled  *(init: installer · #. ·  fierc ·  selves ·  dawn)*
- `key R_z`:  Tus ·  asks · CU ·  tells · SPORT ·  FULL · ]\n\n ·  quarters  *(init: installer ·  dawn ·  fierc ·  virtually ·  Dist)*
- `query S`:  a · ） ·  an · ”) · ] · ']) ·  they · .]  *(init:  lately ·  Short ·  Earlier ·  arguably ·  recently)*
- `query S_z`: ] · ) · : · } · > ·  a ·  ] · /  *(init:  \xad · ──────── · left · &nbsp ·  Earlier)*
- `query R`:  kind ·  KIND ·  shortest · rog · thin · ooo ·  things · ones  *(init: \xa0 · thus · \n\n · : ·  thus)*
- `query R_z`: ooo · ə ·  KIND · _js · RES · /__ ·  shortest · ----------------------------------------------------------------------------  *(init: \n\n · thus · : ·  quarters ·  further)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
- hi ("concentration") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan term
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  talk about some trends we're seeing.⏎⏎On Risk⟪⏎⏎⟫Last quarter
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Action, activity and the chance to play⟦⏎⏎⟧  →  ⟪Say⟫ it  (0.71, h14)
-  can we predict what exactly is inherently unpredictable⟦?⏎⏎⟧  →  ⟪Have⟫ you  (0.49, h14)
-  informed, innovative, and insightful decision-making⟦.⏎⏎⟧  →  ⟪The⟫ City  (0.48, h14)
-  5020 Bergen⏎⏎proteome⟦ ⟧  →  ⟪•⟫ E  (0.53, h14)
- , Senior Editor/Tobacco, CSP⟦⏎⏎⟧  →  ⟪What⟫ Are  (0.67, h14)
-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  ⟪Ele⟫ven  (0.42, h14)

#### L4 kv7 c7 (head h14) — work 0.033, rate 0.484 | cos(k, init)=0.09, cos(q, init)=-0.03, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  ”\n\n · NEWS · ===========\n · Emb ·  Emb · .This ·  Inspir ·  Disconnect  *(init: Our ·  Our ·  We · We · .We)*
- `key S_z`:  ”\n\n · ===========\n · NEWS · ？” ·  :\n\n · Publication · ！” · MBER  *(init:  We · We ·  Our · Our ·  we)*
- `key R`:  FULL ·  Tus · SPORT · \ufeff\n ·  asks · umph · quis ·  Young  *(init:  ourselves ·  our ·  Our ·  we · Our)*
- `key R_z`:  Tus ·  asks ·  tells ·  most ·  FULL ·  asked · SPORT ·  says  *(init:  our ·  ourselves ·  We ·  Our ·  we)*
- `query S`:  tamil · Prototype · _office ·  artworks ·  Prototype ·  BACKGROUND ·  december · CellValue  *(init:  yourself ·  prosperity ·  themselves ·  ourselves ·  myriad)*
- `query S_z`:  tamil · CellValue ·  więcej · cción ·  BACKGROUND ·  Prototype · Depart · _SENSOR  *(init:  themselves ·  yourself ·  equally ·  look ·  Builders)*
- `query R`: , · ' · / · ( · -m · /re · -adjust · .  *(init:  yourselves ·  yourself ·  here ·  lucky ·  ourselves)*
- `query R_z`: , · / · -m · . · /re · ' · ( · /s  *(init:  yourselves · ungen ·  here ·  yourself · .sel)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
- hi ("concentration") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan term
-  talk about some trends we're seeing.⏎⏎On Risk⟪⏎⏎⟫Last quarter
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and order of the community.⏎⏎The American⟦ Heritage⟧  →  ⟪Why⟫ “  (0.46, h14)
- ⏎Minimum option price⏎⏎How does binary⟦ options⟧  →   option price⏎⏎How does binary⟪ options⟫ brokers  (0.62, h14)
- Find a Lawyer⏎⏎More Options⏎⏎Donald⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.78, h14)
- Escherichia coli Cluster Evaluation⏎⏎⟦C⟧  →  ⟪⏎⏎⟫Volume  (0.59, h15)
- ⏎    5020 Bergen⏎⏎pro⟦te⟧  →  ⟪•⟫ E  (0.38, h14)
-  and farmed seafood, etc.⏎⏎ha⟦ag⟧  →  ⟪Tag⟫ Archives  (0.12, h14)

#### L4 kv7 c117 (head h15) — work 0.025, rate 0.562 | cos(k, init)=0.21, cos(q, init)=0.25, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  basically ·  clearly ·  realistically ·  protects ·  pioneered ·  seemed ·  logically ·  simplest  *(init: cite · DataType ·  attacked ·  emotions ·  exclaimed)*
- `key S_z`:  migrate ·  disappears ·  congratulate ·  Were ·  hoped ·  logically ·  clearly ·  pioneered  *(init: cite · !</ · .</ · DataType · .fromString)*
- `key R`:  precisely · mf ·  sequ ·  Cartesian · tres · ään ·  (...) · .edu  *(init: lator · :\n\n · .\n\n ·  About · inem)*
- `key R_z`:  Cartesian ·  precisely ·  THE · mf ·  sequ ·  The ·  devoted ·  (...)  *(init: .\n\n · :\n\n ·  About · "),\n\n · lator)*
- `query S`:  a ·  they ·  an ·  A ·  this ·  has ·  It · 这  *(init: (). ·  unnecessarily ·  monstrous ·  ""). ·  {}".)*
- `query S_z`:  to ·  a · ) ·  has ·  in ·  A · s ·  -  *(init: (). · _DEFINE · .annotations · """. · .innerHTML)*
- `query R`:  things ·  kind · ones ·  KIND · afa · thin ·  kinds ·  shortest  *(init: :\n\n ·  :\n\n · \xa0 · ():\n\n · ：\n\n)*
- `query R_z`:  KIND · afa · ones ·  things · _geom ·  kind · ə ·  peoples  *(init: :\n\n · ():\n\n · ：\n\n ·  :\n\n · ,\n\n)*

**Top keys:**

-  means not letting mismatched socks get in the way⟪.⏎⏎⟫Wearing
-  facts about sustainable fisheries and farmed seafood, etc⟪.⏎⏎⟫haag
-  of the flowers to identify lilies and orchids⟪.⏎⏎⏎⟫    L
-  much financial news, but what does it all mean⟪?⏎⏎⟫It's
-  include⏎⏎Factors Contributing to Crimes Against Tourists⟪⏎⏎⏎⟫Tourism
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
- true to his Jain philosophy of inwardly directed violence⟪).⏎⏎⟫Unfortunately,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.89, h15)
- dynamics and control of proteostasis⟦⏎⏎⟧  →  ⟪•⟫ E  (0.68, h15)
- : None⏎    • Labels:⏎⏎⏎     ⟦ I⟧  →  Uploaded⟪ image⟫ for  (0.43, h15)
- , which are easy enough to live with⟦.⏎⏎⏎⟧  →   are easy enough to live with⟪.⏎⏎⏎⟫Much  (0.64, h15)
- , and exercise may help to prevent headaches⟦.⏎⟧  →   exercise may help to prevent headaches⟪.⏎⟫It  (0.57, h15)
- , I mean thank you, Indian Idol⟦!⏎⏎⏎⟧  →   mean thank you, Indian Idol⟪!⏎⏎⏎⟫m  (0.39, h15)

#### L4 kv7 c72 (head h15) — work 0.017, rate 0.568 | cos(k, init)=0.09, cos(q, init)=0.16, cos(k, q)=+0.00

**Lens reads (trained; init in parentheses):**

- `key S`:  protects ·  basically ·  realistically ·  pioneered ·  seemed ·  clearly ·  operate ·  sensed  *(init: 551 · 387 ·  tested · MessageBox · 580)*
- `key S_z`:  migrate ·  protects ·  properly ·  pioneered ·  recognizes ·  avoids ·  clearly ·  whereby  *(init: MessageBox · 551 · Skip ·  MessageBox · 387)*
- `key R`: ään · mf ·  sequ · mall · Browse ·  Cartesian · .edu · bios  *(init: aza · aus ·  discre ·  Deal · bdb)*
- `key R_z`:  Cartesian ·  THE · ään ·  sequ · mf · mi · .edu ·  Pac  *(init:  Deal · aus ·  self · 经 · aza)*
- `query S`:  cornerstone · UpdateTime ·  Arrival ·  BACKGROUND · \tserver · _emails · Prototype ·  obsession  *(init:  tolerated ·  agreed · bases ·  designed ·  technologies)*
- `query S_z`: UpdateTime ·  BACKGROUND · _latest · _SENSOR ·  initialValue · NSError · VILLE ·  baseUrl  *(init:  PROVIDED · aces · ACES · OUNDS · EXIST)*
- `query R`: , ·  and · ' · ( · . · /re · : · /  *(init:  themselves · lev ·  together ·  into ·  through)*
- `query R_z`: , · . · /re · ( · -m · / · ' ·  and  *(init:  themselves ·  appear ·  define · lev ·  through)*

**Top keys:**

-  means not letting mismatched socks get in the way⟪.⏎⏎⟫Wearing
-  facts about sustainable fisheries and farmed seafood, etc⟪.⏎⏎⟫haag
-  flowing.⏎⏎Here's part of that discussion:⏎⏎Q⟪:⟫ In CSP
-  much financial news, but what does it all mean⟪?⏎⏎⟫It's
-  of the flowers to identify lilies and orchids⟪.⏎⏎⏎⟫    L
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
-  confront crime and lawless behavior? Definition of police⟪:⏎⏎⟫A body
-  include⏎⏎Factors Contributing to Crimes Against Tourists⟪⏎⏎⏎⟫Tourism

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 3):520. doi:10.⟦320⟧  →  520. doi:10.⟪320⟫1  (0.77, h15)
-  structures outside the neocortex or send⟦ projections⟧  →  . These areas that receive projections⟪ from⟫ structures  (0.67, h15)
- 21 Minutes ago!⏎⏎The Fiery Cross⟦ Reviews⟧  →   by Diana Gabaldon Online⟪⏎⏎⏎⏎⟫Title  (0.30, h15)
-  "favorite" misintepreted⟦ Scripture⟧  →  " misintepreted⟪ Scripture⟫ passages  (0.92, h15)
- Oh boy. Its a disaster 6⟦ games⟧  →  . Its a disaster 6⟪ games⟫ in  (0.92, h15)
- . What is your favorite book to movie⟦ adaptation⟧  →   is your favorite book to movie⟪ adaptation⟫?⏎  (0.65, h15)

### L9 kv0

#### L9 kv0 c20 (head h1) — work 0.055, rate 0.601 | cos(k, init)=0.08, cos(q, init)=0.11, cos(k, q)=-0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  emerges ·  sucker ·  workspace ·  sparkle ·  Deluxe ·  glitter · _supplier ·  recognizes  *(init: LEAR · ９ · ('? · _HEADERS · UNC)*
- `key S_z`: vester · 166 · eprom ·  exporters · STER · 266 ·  Speakers ·  favourites  *(init: LEAR ·  Gilles · (Expected ·  ((' · ((')*
- `key R`:  and ·  pity · and · OT · advert ·  but · :// · onym  *(init: л · presence · .Configure ·  presence · /find)*
- `key R_z`:  and ·  pity · OT · and · _encoder · :// · -and · benef  *(init: л · .Configure · presence · Configuration · -android)*
- `query S`:  a ·  an ·  his ·  they ·  their ·  her ·  he ·  its  *(init: )). · !). · ]'). · ]). · %).)*
- `query S_z`: " · ) · > · ” · ] · ' · \\) · ()  *(init:  []. · !). · *. · %). · .).)*
- `query R`: #: · unto · tas ·  kind · WARDS · /__ · eron ·  eventual  *(init:  says ·  seems ·  appears ·  note ·  I)*
- `query R_z`: =". · /__ · htub · /: · unto · ---------------------------------------------------------------------------- ·  HALF ·  kind  *(init:  seems ·  says ·  appears ·  suggests ·  noted)*

**Top keys:**

- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  a better lifetime chance of dying from accidental drowning (⟪1⟫ in 
- 13(3):520. doi:10.⟪320⟫1/e
-  on $34 billion worth of US goods, including⟪.⟫ Forex statistics
-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  inhibit your authentic self is going to be disrupted under⟪ the⟫ Uranus
- 1. What is a cryptocurrency? And blockchain?⏎⏎⟪The⟫ official theory

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  pulsed-field gel electrophoresis⟦ (⟧  →  520. doi:10.⟪320⟫1  (0.28, h1)
- 's do it!' and then it happened⟦".⟧  →  ⟪"This⟫ all  (0.88, h1)
- 12:14⏎⏎1 Answer 1⟦⏎⏎⟧  →  ⟪Take⟫ the  (0.66, h1)
-  (August 3, 2013⟦)⏎⏎⟧  →  ⟪The⟫ Biggest  (0.75, h1)
-  so don't let this article discourage you⟦!⏎⏎⟧  →  ⟪Note⟫ from  (0.65, h1)
-  5 6 18 Next⏎⟦"⟧  →  ⟪Hell⟫'s  (0.83, h1)

#### L9 kv0 c77 (head h1) — work 0.054, rate 0.601 | cos(k, init)=0.08, cos(q, init)=0.17, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  emerges ·  workspace ·  sparkle ·  sucker ·  glitter · _supplier ·  bosses ·  Deluxe  *(init: ('* · ('? · (cpu · _HEADERS · ("***)*
- `key S_z`: 166 · eprom ·  exporters · STER · vester · drawer · 266 ·  extractor  *(init: ('* · (* · (gs · （ · (env)*
- `key R`:  and ·  pity · advert · :// · and · :* · OT · ackets  *(init: ). · ), · ) · )* · )**)*
- `key R_z`:  and ·  pity · OT · advert · :* · and · :// ·  Atlas  *(init: ). · ), · ) · )* ·  ))*
- `query S`: outfile ·  Guatemala ·  nostalgia ·  Scandinavian ·  nov ·  virt ·  UserProfile ·  Municip  *(init: (( ·  (( · （ ·  [( ·  （)*
- `query S_z`:  Guatemala · ynchron · udson ·  Hudson · Americ · outfile · atemala ·  imread  *(init:  (( · (( ·  （ · (([ ·  (!()*
- `query R`: , · \n · ' · ( · \n\n · 's · [ · /re  *(init: ), · ?). · ). · ?) · ).\n\n)*
- `query R_z`: , · ( · /m · ' · /ex · /s · /re · \n  *(init: ), · ). · ?). · ?) · ).\n\n)*

**Top keys:**

- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  a particular US legal rationale, such as calling foreign⟪.⟫ will be
-  a better lifetime chance of dying from accidental drowning (⟪1⟫ in 
- 13(3):520. doi:10.⟪320⟫1/e
-  inhibit your authentic self is going to be disrupted under⟪ the⟫ Uranus
-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  new questions for your nominees.⏎So here goes!⏎⏎⟪The⟫ Book Travel

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- —March 2007⏎⏎⏎Escher⟦ich⟧  →  ⟪⏎⏎⟫Volume  (0.97, h1)
- 0 Bergen⏎⏎proteome d⟦ynamics⟧  →  ⟪•⟫ E  (0.78, h1)
- us transit.⏎⏎Some common manifestations of ⟦ด⟧  →  ⟪Have⟫ you  (0.56, h1)
- /26/2012 -- Martell⟦ Brothers⟧  →  ⟪Crow⟫dfunding  (0.84, h1)
-  Portland, OR⏎⏎Center for Problem-O⟦rient⟧  →  ⟪201⟫5  (0.82, h1)
-  Think You Want A Solar-Powered Tiny⟦ House⟧  →  ⟪Note⟫ from  (0.74, h1)

#### L9 kv0 c56 (head h0) — work 0.043, rate 0.644 | cos(k, init)=0.04, cos(q, init)=0.12, cos(k, q)=-0.17

**Lens reads (trained; init in parentheses):**

- `key S`: ']]\n · ]\r\n · ()))\n · ]))\r\n · ))\r\n · /")\n · ()])\n · ()))\r\n  *(init:  }). · ()){\n · )))\n\n\n · '))\n\n\n · '])\n\n\n)*
- `key S_z`: RIC · _CRYPTO · MM · '* · iska · _Un · $/ · ennis  *(init: .Simple · .priority ·  assertTrue · eled · .clear)*
- `key R`:  he · sis ·  she ·  Worth · same · cent ·  certainly ·  originating  *(init: :",\n · :"\n · :");\n · :")\n · ":\n)*
- `key R_z`: sis · cent ·  yang · ("." ·  agreeing ·  Worth · omination · SPA  *(init: :");\n · :"\n · :")\n · :",\n · :)*
- `query S`:  outfile · outfile ·  glitter ·  cornerstone ·  Nordic ·  evenings ·  intermitt ·  vampire  *(init:  vendors ·  originate ·  extremes ·  exotic ·  speculated)*
- `query S_z`:  CORPOR · станов ·  Lookup ·  outfile · outfile ·  Suk ·  Westminster ·  Univ  *(init:  wildcard · Wildcard ·  originate ·  starters ·  gentleman)*
- `query R`:  and · [ · ( · ' · able · /m · < · -on  *(init: :\n · :\n\n · : · :" · :.)*
- `query R_z`: [ · ( · /m ·  and · -m · -on · - · %  *(init: :\n · : · :" · :\n\n ·  namely)*

**Top keys:**

-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  to a villain. She creates the central conflict in⟪ the⟫ film when
-  to ensure an increase in value or economic efficiency for⟪ the⟫ company.
-  one who is unwilling to work shall not eat.'⟪ "⟫ -- 
-  Leaf Logo encrusted across his sternum.⟪ The⟫ microscopic media
-  different.⏎⏎He must be from the Leader class.⟪ The⟫ combatants
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . It's a buffet, plus o⟦me⟧  →  ⟪Wednesday⟫,  (0.84, h0)
-  Test is 1hr duration.⏎Start⟦ Test⟧  →  ⟪A⟫pt  (0.87, h0)
- , and almost unknown⏎Dementia par⟦aly⟧  →  ⟪Thursday⟫,  (0.83, h0)
-  At times the two countries have 'ag⟦reed⟧  →  ⟪Ele⟫ven  (0.78, h0)
- us transit.⏎⏎Some common manifestations of ⟦ด⟧  →  ⟪Have⟫ you  (0.73, h0)
-  Their person- al and social consequences.⟦ CHAPTER⟧  →  ⟪Gain⟫ up  (0.74, h0)

#### L9 kv0 c14 (head h0) — work 0.034, rate 0.637 | cos(k, init)=0.02, cos(q, init)=0.08, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`: ]\r\n · ']]\n · ))\r\n · ]))\r\n · ()))\n · ()))\r\n · ")\r\n · ()))\n\n  *(init: \\xf · /node ·  Tut ·  shuffle · –and)*
- `key S_z`: RIC · iska · '* · $/ · Mil · ennis · Vir · _Un  *(init: rapped · \\xf · olia · /node · 移到)*
- `key R`:  he · sis ·  she · same ·  Worth · mony · she ·  originating  *(init: ",( · \'," · vore · hol · UNT)*
- `key R_z`: sis ·  agreeing ·  initializing ·  yang · cent ·  considering · SPA ·  Worth  *(init: ",( · ivet · \'," · how ·  convict)*
- `query S`:  a ·  their ·  his ·  her ·  an ·  they ·  the ·  its  *(init:  operating ·  possessions ·  successful ·  operate ·  Buildings)*
- `query S_z`:  his · ’ · ” ·  a ·  her · " · a · '  *(init:  advis ·  authored ·  Buildings ·  recipients ·  Productions)*
- `query R`: /from · vara ·  kind · tas · unes ·  fellow · verter ·  KIND  *(init:  using ·  Using ·  based ·  due ·  relying)*
- `query R_z`:  kind · vara ·  fine ·  KIND · /from · unes · verter · tas  *(init:  using ·  Using ·  based ·  USING ·  relying)*

**Top keys:**

-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  to ensure an increase in value or economic efficiency for⟪ the⟫ company.
-  Leaf Logo encrusted across his sternum.⟪ The⟫ microscopic media
-  who is unwilling to work shall not eat.' "⟪ --⟫ 2
-  to a villain. She creates the central conflict in⟪ the⟫ film when
-  different.⏎⏎He must be from the Leader class.⟪ The⟫ combatants
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the community.⏎⏎The American Heritage Dictionary of⟦ the⟧  →  ⟪Why⟫ “  (0.67, h0)
-  draft choice should slide off like water off⟦ a⟧  →  ⟪Wednesday⟫,  (0.76, h0)
- with this genre right now. Any⟦ ⟧  →  ⟪This⟫ blog  (0.78, h0)
-  gathering data aligned with operational workflows? Or⟦,⟧  →  ⟪The⟫ City  (0.52, h0)
-  like the time he refused to rent apartments⟦ to⟧  →  ⟪Skip⟫ to  (0.75, h0)
- Predator of Flame⏎⏎Laura awoke⟦ to⟧  →  ⟪Pred⟫ator  (0.76, h0)

### L9 kv1

#### L9 kv1 c96 (head h3) — work 0.043, rate 0.620 | cos(k, init)=0.15, cos(q, init)=0.14, cos(k, q)=-0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  onstage ·  imagining ·  astounding ·  meanwhile · Interestingly ·  nowadays ·  thankfully ·  kinda  *(init:  undergraduate ·  influenced ·  incorporation ·  sophistication ·  usefulness)*
- `key S_z`:  onstage · VertexUvs · ormsg · avanaugh ·  jaar ·  eighteen ·  manera ·  nineteen  *(init:  dissatisfaction ·  dependence · employment ·  incorporation ·  undergraduate)*
- `key R`:  “[ ·  “ ·  cap ·  either · —but · —\n\n ·  ‘ · zet  *(init: nero · their · ency · They · listen)*
- `key R_z`:  cap ·  “[ · —but ·  stocking ·  “ ·  totally ·  Matth ·  Poz  *(init: nero · listen ·  Garr · https ·  Hawkins)*
- `query S`:  evenings ·  nostalgia ·  Guatemala · outfile ·  sophistication ·  nov ·  melodies ·  strife  *(init:  anymore ·  nowadays ·  makeover ·  dangerously ·  responsibility)*
- `query S_z`: 监 ·  Guatemala ·  december · udson ·  Westminster ·  Municip · outfile ·  Spart  *(init:  remake ·  goodbye ·  beforehand ·  responsibility · gpu)*
- `query R`: , · ' · /re · ( · [ · /m · $ · "  *(init: \n\n · .\n\n · . · :\n\n · ;)*
- `query R_z`: , · /m · ' · ( · /re · /ex · [ · /s  *(init: . · .\n\n · \n\n · .\n · ;)*

**Top keys:**

-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  tolerant and kid friendly." Indeed, restaurant operators f⟪nd⟫ing success
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
- , local businesses, and host governments and communities.⟪1⟫ It is
-  Change. Its a sobering reminder of the mess⟪ were⟫ in,
-  area is reddish and swollen.⏎⏎Diagnosis of⟪ the⟫ condition is
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-   2. HADOOP-⟦126⟧  →  ⟪Uploaded⟫ image  (0.95, h3)
-  OR⏎⏎Center for Problem-Oriented⟦ Pol⟧  →  ⟪201⟫5  (0.91, h3)
-  Bergen⏎  • Postal Address⏎   ⟦ Post⟧  →  ⟪•⟫ E  (0.88, h3)
-  course⏎⏎With the enthusiastic support of the⟦ Saskatchewan⟧  →  ⟪Canadian⟫ high  (0.93, h3)
- —March 2007⏎⏎⏎Escher⟦ich⟧  →  ⟪⏎⏎⟫Volume  (0.98, h3)
-  stunned you? Probably you were under the⟦ influence⟧  →  ⟪Have⟫ you  (0.85, h3)

#### L9 kv1 c63 (head h3) — work 0.040, rate 0.625 | cos(k, init)=0.22, cos(q, init)=0.01, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`:  onstage ·  meanwhile ·  imagining ·  investigates ·  investigated ·  awhile ·  nowadays ·  kinda  *(init:  mostly ·  murky ·  oddly ·  amid ·  roam)*
- `key S_z`:  ========================================================================= · ormsg ·  eighteen ·  jaar ·  onstage · VertexUvs · usses · avanaugh  *(init:  damit ·  rum ·  refr ·  amid · near)*
- `key R`:  “[ ·  “ ·  ‘ ·  either ·  cap · —\n\n · —but · zet  *(init: zt · imes ·  met ·  mt ·  ●)*
- `key R_z`:  “[ ·  cap · —but ·  “ ·  ‘ ·  stocking · zet ·  Bog  *(init:  mt · zt · imes · airie ·  ●)*
- `query S`:  a ·  they ·  his ·  an ·  their ·  its ·  her ·  he  *(init:  lingering ·  highlights ·  largely ·  weird ·  mostly)*
- `query S_z`: > · " · ) · s · >() ·  a ·  his · ”  *(init:  deserved ·  simplicity ·  lingering ·  suspense ·  worries)*
- `query R`:  kind ·  KIND · /from · unto · #: ·  sort · ].[ · tas  *(init:  — ·  on · , ·  where ·  during)*
- `query R_z`:  kind ·  KIND · uv · ]," ·  sort · FAULT · criptor · verter  *(init:  — · , · — ·  on ·  where)*

**Top keys:**

- , local businesses, and host governments and communities.⟪1⟫ It is
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  tolerant and kid friendly." Indeed, restaurant operators f⟪nd⟫ing success
-  area is reddish and swollen.⏎⏎Diagnosis of⟪ the⟫ condition is
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  different.⏎⏎He must be from the Leader class.⟪ The⟫ combatants
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Action, activity and the chance to play⟦⏎⏎⟧  →  ⟪Say⟫ it  (0.98, h3)
- 21, 2015 Portland, OR⟦⏎⏎⟧  →  ⟪201⟫5  (0.79, h3)
-  Idol 4 is such a compelling show⟦⏎⏎⟧  →  ⟪Sunday⟫,  (0.84, h3)
- Gabrielle."⏎(Entertainment One⟦)⏎⏎⟧  →  ⟪Review⟫:  (0.91, h3)
-  / Nov 2009⏎⏎Pin It⟦⏎⏎⟧  →  ⟪Col⟫omb  (0.82, h3)
-  lights are on⏎⏎What's Happening⟦⏎⏎⟧  →  ⟪The⟫ Biggest  (0.66, h3)

#### L9 kv1 c22 (head h2) — work 0.023, rate 0.501 | cos(k, init)=0.21, cos(q, init)=0.15, cos(k, q)=-0.11

**Lens reads (trained; init in parentheses):**

- `key S`:  chaos ·  schools ·  tourists ·  shipped ·  host ·  expose ·  chemicals ·  school  *(init:  nonexistent ·  oneself ·  none · -existent ·  whatsoever)*
- `key S_z`:  Hait ·  earthquakes ·  ship · psc · aos ·  schools · .Ship ·  ships  *(init:  nada ·  none · none · OrDefault · exact)*
- `key R`: ير ·   · oy ·  ainsi · imus · thus · inos · sto  *(init: yssey · continent · @mail · akes · crest)*
- `key R_z`: ير ·   · imus · thus ·  undoubtedly ·  aj · PAL ·  Controls  *(init: continent · . · @mail · yssey · crest)*
- `query S`:  virt ·  melodies ·  strife ·  Guatemala ·  visas ·  UserProfile ·  evenings ·  practicing  *(init:  lots ·  endless ·  daily ·  nighttime ·  nonexistent)*
- `query S_z`:  Guatemala · atemala · 监 ·  Syracuse · Americ ·  visas ·  migrants · CellValue  *(init:  tenth · .NULL ·  east ·  Thousand ·  CITY)*
- `query R`: , · \n · ' · /ex · /m · 's · /re · /g  *(init: \n ·  affairs · ously · igu ·  disturbances)*
- `query R_z`: , · /m · /ex · /g · /s · /f · /re · /c  *(init: \n · ized ·  affairs · ais · (ROOT)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- ist'. Besides what does it matter to you?"⏎⟪The⟫ man chuckled
-  means not letting mismatched socks get in the way⟪.⏎⏎⟫Wearing
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  have not come across a song that IS tied to⟪ the⟫ series and
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  achieve great heights beyond imagination. Tru⟦ Def⟧  →   heights beyond imagination. Tru⟪ Def⟫ and  (0.95, h2)
- . HADOOP-1269⏎⏎⟦DFS⟧  →  ADOOP-1269⏎⏎⟪DFS⟫ Scal  (0.96, h2)
-  for forecasting? http://www.spider⟦financial⟧  →  ? http://www.spider⟪financial⟫.com  (0.94, h2)
-  this rate he's going to become the⟦ Peyton⟧  →   he's going to become the⟪ Peyton⟫ Manning  (0.87, h2)
- , but a place like Chuck E.⟦ Cheese⟧  →   a place like Chuck E.⟪ Cheese⟫'s  (0.92, h2)
- —March 2007⏎⏎⏎Escher⟦ich⟧  →   2007⏎⏎⏎Escher⟪ich⟫ia  (0.79, h2)

#### L9 kv1 c15 (head h3) — work 0.023, rate 0.667 | cos(k, init)=0.06, cos(q, init)=0.28, cos(k, q)=-0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  wanna ·  cuz ·  twenties ·  Busty ·  Tue ·  ive ·  Bbw · ７  *(init: The · :The ·  The · .The · the)*
- `key S_z`:  fim · xbc · _DM · cname · ７ ·  kunt · _snd · xce  *(init: :The · the · The · .the ·  The)*
- `key R`: \r\n · \n · , · /c · /com · etermin · \r\n\t\r\n · ir  *(init:  elle · ivet · mobile · nung · ium)*
- `key R_z`: /c · /b · , · ircular ·  of ·  room · \r\n\t\r\n · \r\n\t\t\r\n  *(init:  elle · ivet · mobile · nung · ium)*
- `query S`:  For · 】【 · ific ·  whose ·  for · For ·  FOR ·  Every  *(init: "The · .The · —the · :The · -The)*
- `query S_z`: ific · hib · _{ · }_{ · ic · 、 · lic · rophic  *(init: -the · :The ·  the · ,the · -The)*
- `query R`:  ..."\n\n ·  ...)\n ·  ..."\n ·  ...) ·  "\r\n · ooo ·  ..." ·  '\n  *(init: oretical ·  aforementioned ·  latter ·  first ·  foregoing)*
- `query R_z`:  "\r\n ·  ..."\n\n · ‐ ·  '\r\n ·  '\n ·  ...) · -'+ · /]  *(init:  aforementioned · oretical · ся ·  latter ·  original)*

**Top keys:**

- acen had a wonderful time, and just like her⟪ Mama⟫ thoroughly enjoys
-  but not as strong so for instance I had my⟪ dd⟫ on cl
-  to determine the value of a company. A val⟪uator⟫ may use
-  every eight to ten weeks beginning in March.⏎⏎F⟪emales⟫ lay 
-  You should consider your personal circumstances and consult your G⟪.P⟫. or
- .⏎⏎share¦improve this answer⏎⏎Both your⟪ outbound⟫ firewall/router
- The Gandhi I knew would have said that sexually assaulted⟪ females⟫ should commit
-  tolerant and kid friendly." Indeed, restaurant operators f⟪nd⟫ing success

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to analyze? Tick, compressed, bid⟦/⟧  →   analyze? Tick, compressed,⟪ bid⟫/  (0.90, h3)
-  Catch: Haag and Sons⏎⏎Making⟦ a⟧  →  ⟪Tag⟫ Archives  (0.87, h3)
-  beginning of ⏎      time. The mentioning⟦ of⟧  →  ⟪It⟫'s  (0.88, h3)
-  From some recent attacks, we saw medium⟦ to⟧  →   some recent attacks, we saw⟪ medium⟫ to  (0.86, h3)
- -like.⏎⏎⏎It is morning.⏎I open⟦ my⟧  →  ⟪Chapter⟫   (0.90, h3)
-  2009⏎⏎Expelled from its⟦ M⟧  →  ⟪Col⟫omb  (0.74, h3)

### L9 kv2

#### L9 kv2 c119 (head h4) — work 0.065, rate 0.649 | cos(k, init)=0.14, cos(q, init)=0.17, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`:  Murphy ·  Comb ·  Laura ·  extrapol ·  Dresden ·  murky ·  Metallic ·  molecular  *(init:  researched ·  experimented ·  researchers ·  researching ·  experimentation)*
- `key S_z`:  McGr ·  Dresden · ediator · declspec ·  Murphy ·  Comb · kB · comb  *(init:  experimented ·  disappeared ·  collaborated ·  residences ·  executed)*
- `key R`: which ·  котор ·  which · quel ·  whose ·  (-- ·  belonging ·  viz  *(init:  sang · ser ·  .\n\n ·  Gio · .what)*
- `key R_z`:  котор · that · which · .Support ·  which ·  belonging ·  (-- · quel  *(init:  .\n\n · .what · .sat · "))\n\n ·  sang)*
- `query S`:  exotic ·  republican ·  fusion ·  Québec ·  NAFTA ·  federal ·  Fusion ·  glamorous  *(init:  redevelopment ·  competitiveness ·  countryside · pageTitle ·  ecosystems)*
- `query S_z`: _sep ·  Fusion ·  republican ·  fusion · _FLUSH ·  frem · _finalize · _legacy  *(init:  countryCode · _capabilities ·  defaultValue · _cleanup · ParameterValue)*
- `query R`:  and ·  or · /pol · /st ·  (" ·  versus · -equ · /new  *(init: quets · qua · quence · \n\n · stime)*
- `query R_z`:  or ·  and · /st · /em · /con · /pol · /pr · /div  *(init: quence · . · quets · NEW · qua)*

**Top keys:**

-  need to convert your energy to use regular appliances⟪⏎⏎⟫Like I
- , local businesses, and host governments and communities.⟪1⟫ It is
-  you call the police.⏎⏎You’ve been rear-ended⟪.⟫ The other
-  and the cost of 22kgs. of⟪ rice⟫ is Rs
-  issues regarding molecular profiling as an epidemiologic tool (⟪1⟫). First
-  had a hard time deciding what to do for her⟪ birthday⟫. Our
-  – well-known, less-known, and almost unknown⟪⏎⟫Dementia
-  clothes and getting outdoors more.⏎⏎Here are my Mumbai⟪ Winter⟫ favourites :⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  "favorite" misintepreted⟦ Scripture⟧  →  ⟪Thursday⟫,  (0.91, h4)
-  wellknown and second, none of his⟦ leg⟧  →  ⟪Thursday⟫,  (0.97, h4)
-  stop Gabrielle and Martin but to set⟦ ground⟧  →  ⟪Review⟫:  (0.91, h4)
-  comments well before the delivery has left the⟦ bow⟧  →  ⟪Sunday⟫,  (0.86, h4)
-  defensively from Orlando Hudson, who won a⟦ Gold⟧  →  ⟪What⟫'s  (0.89, h4)
-  ⏎      time. The mentioning of the⟦ command⟧  →  ⟪It⟫'s  (0.93, h4)

#### L9 kv2 c59 (head h5) — work 0.056, rate 0.760 | cos(k, init)=0.12, cos(q, init)=0.23, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`:  Fully ·  fund ·  lent ·  bible · _friend · Fully ·  Vale ·  Fund  *(init: -growing · uspended ·  uploading · inging · graded)*
- `key S_z`: _FILL ·  Vale · _friend ·  lent ·  Fund ·  frais · TOTAL · ,True  *(init: ivated · outed · inding · outing · ivating)*
- `key R`:  off · /ex ·  bases · /com ·  col · fol ·  leaves · olo  *(init: asin · rais · CLAIM · gli · orny)*
- `key R_z`: /ex ·  off ·  bases ·  flower · ."""\n ·  leaves ·  getC · olo  *(init:  Grape · orny · rais · CLAIM · asin)*
- `query S`:  utterly ·  Occasionally ·  temporarily ·  obstruct ·  continually ·  Shortly ·  unable ·  virt  *(init:  waited ·  talked ·  relied ·  hinted · Waiting)*
- `query S_z`:  voluntary ·  obstruct · Shortly ·  synchron ·  Shortly · olvable ·  interpolate ·  sharpen  *(init: Waiting · drawing ·  settling ·  Looking ·  turned)*
- `query R`: , · /m · /re · -c · /in · / · -g · -m  *(init:  into ·  onto ·  towards ·  from ·  on)*
- `query R_z`: , · /m · /in · -c · / · -m · /re · /s  *(init:  into ·  towards ·  to ·  between ·  on)*

**Top keys:**

-  is the reason. A charismatic young woman with Williams⟪ syndrome⟫, which
-  and rosehill. Not to mention players here before⟪ Burke⟫ arrived such
- ella.” The FDA states that all eggs should be⟪ cooked⟫ for at
-  students.⏎⏎Students who complete the new Canadian Army Primary⟪ Reserve⟫ Co-op
-  map for ten minutes, I arrive at Departure⟪ Ward⟫ 6
- . When Uranus strikes you know it! In⟪ astrology⟫ Uranus
-  the desktop clear. The INSEKT bureau +⟪WORK⟫ from B
-  offer shares to employees. You could be interested in⟪ buying⟫ out a

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , and almost unknown⏎Dementia par⟦aly⟧  →  ⟪Thursday⟫,  (0.98, h4)
-  can the letters of the word ‘B⟦LOAT⟧  →  ⟪A⟫pt  (0.79, h4)
-  weakest book in the series. This book⟦ dragged⟧  →  ⟪Read⟫ The  (0.86, h4)
-  wiki⏎Add New Page⏎⏎Ad blocker⟦ interference⟧  →  ⟪Arm⟫chair  (0.95, h4)
- There is an infectious reality that is not⟦ accidental⟧  →  ⟪Review⟫:  (0.81, h5)
- ⏎⏎proteome dynamics and⟦ control⟧  →  ⟪•⟫ E  (0.96, h4)

#### L9 kv2 c54 (head h5) — work 0.046, rate 0.621 | cos(k, init)=0.04, cos(q, init)=0.25, cos(k, q)=-0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  Murphy ·  Comb ·  murky ·  molecular ·  infancy ·  Dresden · \t\t\t\n ·  LeBron  *(init: .O · OU · Output · Vo · \tO)*
- `key S_z`:  Murphy ·  Comb ·  Dresden · declspec · (Log · ribbon · IRO · kB  *(init: =output ·  Oro ·  OU · OO ·  Outputs)*
- `key R`:  котор · quel ·  whose · aux ·  which · which ·  (-- · usted  *(init: chein · chat · pets · immel · heck)*
- `key R_z`:  котор · izont · .Support · quel · .Word ·  viz ·  may ·  which  *(init: chat · chein · pets · Chat · immel)*
- `query S`:  a ·  an ·  I ·  they ·  has ·  no ·  my ·  it  *(init: .O ·  SO ·  O ·  Vo · Vo)*
- `query S_z`: 0 ·  as · s · но · to · ly · ous · ed  *(init: .O ·  Vo · Vo ·  O · (o)*
- `query R`: tems · eron ·  kind ·  things · \tan ·  something ·  KIND · ooo  *(init: think · oley · oooo ·  deduct · ices)*
- `query R_z`: tems · \tan · _RC · qd · -. ·  kind · iteration ·  KIND  *(init: think ·  deduct ·  reasonable · rgan · ifiable)*

**Top keys:**

-  to fall. In order for Guillermo’s Furniture⟪ Store⟫ to regain
-  and the cost of 22kgs. of⟪ rice⟫ is Rs
-  map for ten minutes, I arrive at Departure⟪ Ward⟫ 6
-  is the reason. A charismatic young woman with Williams⟪ syndrome⟫, which
-  has three main areas: the cortex(cerebr⟪um⟫), the
- -known, and almost unknown⏎Dementia paraly⟪tica⟫⏎Por
-  need to convert your energy to use regular appliances⟪⏎⏎⟫Like I
-  use eggs are flips, sours and eggn⟪og⟫. Without

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  relevant here.⏎⏎5 will be added to⟦ the⟧  →  ⟪Gain⟫ up  (0.87, h5)
- . Rather than hide it away, I⟦'m⟧  →  ⟪Note⟫ from  (0.82, h5)
-  on the QB Inquirer, we will⟦ be⟧  →  ⟪It⟫'s  (0.74, h5)
-  of the World Bloggers Award⏎⏎I⟦ was⟧  →  ⟪This⟫ blog  (0.71, h5)
-  argue anyplace in Texas is popular--⟦1⟧  →  ⟪What⟫ Are  (0.92, h4)
- Predator of Flame⏎⏎Laura awoke⟦ to⟧  →  ⟪Pred⟫ator  (0.71, h5)

#### L9 kv2 c118 (head h4) — work 0.044, rate 0.669 | cos(k, init)=0.13, cos(q, init)=0.16, cos(k, q)=-0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  residents ·  resides · Residents ·  reside ·  resembles ·  Residents ·  Luckily ·  bliss  *(init:  overclock ·  incompetence ·  deterioration ·  degradation ·  devastation)*
- `key S_z`:  USART · USART ·  progen · Residents ·  appName ·  Ramirez ·  Springer ·  Globals  *(init:  overturn ·  overclock · classified ·  incompet ·  retention)*
- `key R`: , · " · -only · etime · ô · ’s ·  This · )  *(init: ibilit · osp · both · ibles · itu)*
- `key R_z`: , · " · -only · etime · ) · - · (feature ·  =  *(init: ibilit · osp · Grant · both ·  must)*
- `query S`:  an ·  An · An ·  As · >- ·  In · − · 'm  *(init:  Increasing · Increasing ·  enormous ·  increasing ·  underlying)*
- `query S_z`: (- · − · :: · *(- · >- · 、 · ・ · --  *(init: normal ·  controlling ·  reducing ·  diminishing ·  containing)*
- `query R`: /or · rew ·  ..."\n\n · rog ·  ours · OfClass · nt · izzo  *(init: ferences · ibilit ·  personal · ieties · -stock)*
- `query R_z`: izzo · ]& · '],\r\n · OfClass · /] · nt · redentials · POINTS  *(init: ibilit · ferences · -stock ·  personal · abilit)*

**Top keys:**

- , and delusions of grandeur with lack of⟪ insight⟫. The
-  solution to that in the context of a short (⟪ish⟫) blog
-  will produce only one generation per year. These reach⟪ adulthood⟫ from early
-  6 18 Next⏎"yep news⟪ tower⟫. but
-  Can TSN once and for all retire the Making⟪ Boys⟫ Into Men
- Ice cream cone cupcakes were a huge hit!⏎⏎Had⟪ley⟫ had a
-  nation's schools!" He then continued to say how⟪ Microsoft⟫ had left
-  the desktop clear. The INSEKT bureau +⟪WORK⟫ from B

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Intake Calculators.⏎⏎The Australian Food⟦ and⟧  →  ⟪Learn⟫ About  (0.90, h4)
-  November 8, 2014⏎⏎⟦S⟧  →  ⟪This⟫ blog  (0.98, h4)
-  the fitting materials to sort it out.⟦ In⟧  →  ⟪Home⟫ Ren  (0.89, h4)
-  Show author(s) (2022).⟦ An⟧  →  ⟪•⟫ E  (0.78, h4)
-  war start.⏎⏎Us china trade war start⟦Did⟧  →  ⟪﻿⟫Us  (0.97, h4)
-  share predicts higher levels of product innova⟦-⟧  →  ⟪Gain⟫ up  (0.91, h4)

### L9 kv3

#### L9 kv3 c105 (head h6) — work 0.047, rate 0.485 | cos(k, init)=-0.02, cos(q, init)=0.05, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`: :The · …the · .The · -The · The ·  The · \tThe · >The  *(init: loo · /App · Football ·  races · "P)*
- `key S_z`:  Hispanics ·  efter · ~~~~~~~~~~~~~~~~ ·  dansk ·  unzip ·  Chelsea ·  Somali ·  Nach  *(init: Football ·  races · /App ·  SPORT ·  Sports)*
- `key R`:  following ·  aforementioned · oretical ·  above ·  afore · ory · orb ·  preceding  *(init: chter · ifle · any · amos ·  disciplines)*
- `key R_z`:  following · orb ·  aforementioned · éd ·  above ·  Cooper ·  afore ·  hottest  *(init:  disciplines ·  peacefully ·  professions ·  productivity ·  employment)*
- `query S`: outfile ·  outfile ·  Suk ·  virt ·  UserProfile ·  surre ·  Guatemala ·  evenings  *(init:  bustling ·  constantly ·  countless ·  mankind ·  thriving)*
- `query S_z`:  Suk · outfile ·  Cyril · Americ ·  Spart ·  december ·  outfile · dob  *(init:  trong ·  Armed ·  racket ·  manned ·  occupy)*
- `query R`: , · ( · /re · ' · 's · / · /m · /ex  *(init:  leisure ·  social ·  entertainment ·  chores ·  commerce)*
- `query R_z`: ( · , · /m · /re · / · /ex · /g · /f  *(init:  leisure ·  fighting ·  fight ·  recreation ·  chores)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  be sending 200 Canadian military trainers to Ukraine.⏎⏎⟪The⟫ $2
-  works. It's what we're used to."⏎⏎⟪The⟫ Martell
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  beginning of ⏎      time. The mentioning⟦ of⟧  →  ⟪It⟫'s  (0.86, h7)
- , November 8, 2014⟦⏎⏎⟧  →  ⟪This⟫ blog  (0.95, h7)
-  I know. Everyone is living together at⟦ Fraser⟧  →  ⟪Read⟫ The  (0.40, h6)
- us operandi was to establish relationships with⟦ the⟧  →  ⟪Cy⟫ber  (0.81, h7)
-     5020 Bergen⏎⏎prote⟦ome⟧  →  5020 Bergen⏎⏎prote⟪ome⟫   (0.44, h6)
- —March 2007⏎⏎⏎Escher⟦ich⟧  →  ⟪⏎⏎⟫Volume  (0.51, h6)

#### L9 kv3 c74 (head h6) — work 0.046, rate 0.483 | cos(k, init)=0.14, cos(q, init)=-0.00, cos(k, q)=-0.07

**Lens reads (trained; init in parentheses):**

- `key S`: :The · …the · .The · -The · The ·  The · \tThe · >The  *(init:  astounding ·  Congratulations ·  arrivals ·  Interestingly ·  correctly)*
- `key S_z`:  Hispanics ·  efter · ~~~~~~~~~~~~~~~~ ·  Myanmar ·  dansk ·  MSG ·  Chelsea ·  Nach  *(init: ipment ·  Congratulations ·  succesfully ·  arrivals ·  arrested)*
- `key R`:  following ·  aforementioned · oretical ·  above ·  afore · ory ·  preceding · following  *(init:  given ·  captive · ithmetic · given · itus)*
- `key R_z`:  following ·  aforementioned · orb ·  above · éd ·  afore ·  accompanying ·  Cooper  *(init:  captive · _named · ithmetic ·  given · given)*
- `query S`:  a ·  an ·  his ·  their ·  the ·  her ·  my ·  they  *(init:  airports ·  airport ·  Airport ·  launching ·  launch)*
- `query S_z`: > · ) · " · - · е · ] · : ·  -  *(init:  airports ·  airport ·  Airport ·  navigator · [port)*
- `query R`: /from ·  kind · tas · (),' · vara · unto · ,json · eron  *(init:  instructions · inder ·  steps ·  Borg ·  disemb)*
- `query R_z`:  kind · /__ ·  KIND · uras · tas · TYPE · /from · vara  *(init:  lunar ·  waypoints · departure ·  instructions ·  steps)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  be sending 200 Canadian military trainers to Ukraine.⏎⏎⟪The⟫ $2
-  clear that he and Gabrielle have a connection.⏎⏎⟪The⟫ difficulty comes
-  or determine whether a buyer’s offer is reasonable.⏎⏎⟪The⟫ process can

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Saturday, November 8, 201⟦4⟧  →  ⟪This⟫ blog  (0.80, h7)
- Site Menu ▼⏎⏎Crimes Against⟦ Tour⟧  →  ⟪201⟫5  (0.77, h7)
-  exploited a security flaw in Facebook’s “⟦View⟧  →  ⟪Cy⟫ber  (0.71, h7)
- Predator of Flame⏎⏎Laura awoke⟦ to⟧  →  ⟪Pred⟫ator  (0.57, h6)
- avares not being the NHL's No⟦.⟧  →  ⟪Wednesday⟫,  (0.37, h7)
- .⏎⏎3) "No one can see⟦ the⟧  →  ⟪Thursday⟫,  (0.45, h6)

#### L9 kv3 c20 (head h7) — work 0.029, rate 0.643 | cos(k, init)=0.12, cos(q, init)=0.07, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`:  Yug · !!!! ·  Fib ·  Should · 558 ·  Gand ·  pots ·  pir  *(init:  Transportation ·  optical · )'],\n · Widget ·  Image)*
- `key S_z`:  Yug · '=> · 788 ·  Fib · 038 ·  mayoría ·  nn · 558  *(init: /dom · peaker · spinner · Spinner · OND)*
- `key R`:  such ·  being ·  each · kap ·  the ·  all · ...\n\n\n ·  Frau  *(init: -related · related ·  related · mers ·  Industry)*
- `key R_z`:  Frau ·  the ·  being ·  this ·  all · kap ·  without ·  such  *(init: -related · related ·  related · Industry ·  Industry)*
- `query S`:  tomorrow ·  intellect ·  beneficial ·  evenings ·  virt ·  telecommunications ·  inventions ·  mornings  *(init:  largely ·  vastly ·  freaking ·  primarily ·  wholly)*
- `query S_z`:  Syracuse · CellValue ·  Seoul · unicip ·  surre ·  Municip · _instr · outfile  *(init:  disastrous ·  rather · -good ·  Adj · iever)*
- `query R`: , · /m · / · /re · : · \n · ( · /g  *(init: essions ·  growth ·  physical ·  services ·  entre)*
- `query R_z`: , · /m · / · /re · /ex · : · /s · /g  *(init: essions · Hey · SEP · 业 ·  Services)*

**Top keys:**

-  $10⏎Minimum option price⏎⏎How does binary⟪ options⟫ brokers make
-  other than tension-type headaches is suspected. Compared to⟪ migraine⟫ (the
-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  pulsed-field gel electrophoresis (PF⟪GE⟫) analysis
-  helix in Brl1 is required for nuclear⟪ pore⟫ complex bi
-  Probably you were under the influence of a Uranus⟪ transit⟫. When
-  to suffer this fate, the Caesar salad, holland⟪aise⟫, may
-  popular (and insightful) work, A Brave New⟪ World⟫, titled

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Y⏎Site Menu ▼⏎⏎Cr⟦imes⟧  →  ⟪201⟫5  (0.60, h7)
-  0 1 4 Each location⟦ features⟧  →  ⟪Restaurant⟫ Development  (0.71, h7)
- 2007⏎⏎⏎Escherichia coli⟦ Cluster⟧  →  ⟪⏎⏎⟫Volume  (0.65, h7)
- .⏎⏎Step 1:  Find your⟦ daily⟧  →  ⟪Learn⟫ About  (0.53, h7)
- กิด are a sudden surprise to⟦ find⟧  →  ⟪Have⟫ you  (0.81, h7)
-  secret for years, like the time he⟦ refused⟧  →  ⟪Skip⟫ to  (0.81, h7)

#### L9 kv3 c118 (head h7) — work 0.027, rate 0.642 | cos(k, init)=0.17, cos(q, init)=0.01, cos(k, q)=-0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  Yug · 558 · !!!! · 788 ·  Fib ·  Gand ·  Pir · !!!!!  *(init: STIT · ucch ·  -*-\n · ==========\n ·  :",)*
- `key S_z`:  Yug · 788 ·  nn · 038 · '=> ·  prend ·  mayoría · 558  *(init: uent · ycler · ochen · itant · ampler)*
- `key R`:  such ·  being · ...\n\n\n ·  each · kap ·  the ·  all ·  too  *(init:  splitting · yclic · Composer ·  prag · ardu)*
- `key R_z`:  Frau ·  being ·  the ·  all ·  without · kap ·  such ·  this  *(init:  splitting ·  prag · Composer ·  GNU ·  simpl)*
- `query S`:  a ·  an · ] ·  A · ) · A · } · _  *(init: LP · 表 ·  expression · kol · umno)*
- `query S_z`: s · is · * · $ · a · o · e · е  *(init: 表 · zych ·  repetitions · (Parser ·  parfait)*
- `query R`: /from · /OR · /or · (),' ·  optionally · ].[ · thin · ″  *(init:  complexity ·  flexibility ·  Complexity ·  syntax ·  simpl)*
- `query R_z`: /: · /from · verter · (),' · /__ · htub ·  optionally · _plate  *(init:  flexibility ·  complexity ·  spices ·  Complexity ·  simpl)*

**Top keys:**

-  $10⏎Minimum option price⏎⏎How does binary⟪ options⟫ brokers make
-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  other than tension-type headaches is suspected. Compared to⟪ migraine⟫ (the
-  helix in Brl1 is required for nuclear⟪ pore⟫ complex bi
-  popular (and insightful) work, A Brave New⟪ World⟫, titled
-  to suffer this fate, the Caesar salad, holland⟪aise⟫, may
- ⏎Site Menu ▼⏎⏎Crimes Against Tour⟪ists⟫⏎⏎Guide
- . But it's clear from the conversation with Nic⟪odem⟫us,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ies!⏎⏎⏎Saturday, November 8,⟦ ⟧  →  ⟪This⟫ blog  (0.85, h7)
-  I'm aware of:⏎⏎1) "⟦The⟧  →  ⟪Thursday⟫,  (0.88, h7)
- 2. HADOOP-1269⟦⏎⏎⟧  →  ⟪Uploaded⟫ image  (0.94, h7)
-  of ⏎      time. The mentioning of⟦ the⟧  →  ⟪It⟫'s  (0.78, h7)
- us operandi was to establish relationships with⟦ the⟧  →  ⟪Cy⟫ber  (0.81, h7)
-  location⏎⏎Find a Lawyer⏎⏎More Options⟦⏎⏎⟧  →  ⟪Skip⟫ to  (0.66, h7)

### L9 kv4

#### L9 kv4 c62 (head h8) — work 0.042, rate 0.726 | cos(k, init)=0.15, cos(q, init)=0.14, cos(k, q)=-0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  Lithuania ·  Vale ·  Retorna ·  Slovakia ·  tapered · _filenames ·  kale · uania  *(init: UNC · ...\n\n\n\n\n\n · Ek · ophil · ='+)*
- `key S_z`:  Lithuania ·  Vale · uania ·  Retorna ·  Michele ·  NTN ·  Kale ·  Slovakia  *(init:  HS ·  epub · ophil · EIF · Dropdown)*
- `key R`: \r\n · \n · , · :\r\n ·  very · \r\n\t\r\n · escape ·  blind  *(init: plain · agnet · OC · Assembler · Cover)*
- `key R_z`: \r\n · , · \n ·  blind · Sig · \r\n\t\r\n · escape · :  *(init: .Element · agnet · plain · Cover · Assembler)*
- `query S`:  a ·  their ·  its ·  his ·  an ·  her ·  your ·  my  *(init:  super ·  freaking ·  Super ·  dangerous ·  chocolate)*
- `query S_z`:  his · 's · s ·  a ·  its ·  her ·  their ·  with  *(init:  Super ·  super ·  chocolate ·  flash · super)*
- `query R`:  fellow · reas ·  kind ·  possibly · DMI · htub ·  various ·  finally  *(init:  E ·  fire ·  surprise ·  earth · pii)*
- `query R_z`:  ش · DMI ·  potentially ·  more ·  finely ·  supposed · htub ·  fine  *(init:  E ·  Fire ·  fire ·  Magnus · Resolver)*

**Top keys:**

-  want."⏎⏎Warrior Works, a project to provide⟪ veterans⟫ with news
-  guy when he finished. Often you sense that the⟪ judges⟫ commit to
-  any better anytime soon.⏎⏎Vesa is a good⟪ goalie⟫ and he
-  is, it was a long time coming -- his⟪ racism⟫ was an
-  at Departure Ward 6.⏎⏎There are already⟪ five⟫ people in
-  an engaging young couple, who happen to have intellectual⟪ disabilities⟫.⏎⏎Gab
-  you getting into by installing solar panels? How will⟪ having⟫ a solar
- . Somebody must’ve seen the fire yet. The⟪ firefighters⟫ had to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  beginning of ⏎      time. The mentioning⟦ of⟧  →  ⟪It⟫'s  (0.96, h9)
- 23⏎  • Visitor Address⏎   ⟦ Th⟧  →  ⟪•⟫ E  (0.90, h9)
- OP-1269⏎⏎DFS Scalability⟦:⟧  →  ⟪Uploaded⟫ image  (0.60, h8)
- Now can’t you hear me call?⏎⏎⟦Sh⟧  →  ⟪Say⟫ it  (0.82, h9)
-  stress, posture, and exercise may help⟦ to⟧  →  ⟪This⟫   (0.89, h8)
-  the fact that my worldly desire has taken⟦ its⟧  →  ⟪Chapter⟫   (0.77, h8)

#### L9 kv4 c12 (head h9) — work 0.039, rate 0.565 | cos(k, init)=-0.11, cos(q, init)=0.07, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  glamorous ·  provocative ·  exotic ·  murky ·  sectarian ·  pioneering ·  fashionable ·  charming  *(init: 253 · alem · alam · arth · ham)*
- `key S_z`:  Suffolk ·  sectarian · CPF ·  fellowship ·  McCartney ·  pastoral ·  Rohingya ·  fracking  *(init: arth · illard · chal · halt · ará)*
- `key R`: aside · /St · usted · UST · esto ·  aside · <fieldset · sty  *(init: ep ·  ** · support · ** · onde)*
- `key R_z`: aside · <fieldset · Ex · legate ·  Sk · /pr · Kir ·  Ex  *(init: support ·  formulate · -vous · supports · ep)*
- `query S`: outfile ·  evenings ·  UserProfile ·  tomorrow ·  outfile ·  virt · _simple · -sponsored  *(init:  Lag ·  lac ·  Pol ·  tor ·  chlor)*
- `query S_z`: _predict · Americ ·  september · станов ·  Bulgaria ·  Spart · daf ·  suc  *(init:  Hash ·  lac · anch · lav ·  Kag)*
- `query R`: , · ( · /re · /m · 's · ' · ’s · [  *(init: anoi · ;"></ · clone · orean ·  (),)*
- `query R_z`: /m · , · ( · /re · /s · / · /g · -m  *(init: orean · ;"></ · .Locale ·  permutation · .getResult)*

**Top keys:**

- . Peak⏎⏎The Problem of Crimes Against Tourists⟪⏎⏎⟫This guide
-  the similar title.smoke⏎⏎Predator of Flame⟪⏎⏎⟫Laura a
- How a large protein complex assembles in a cell⟪.⏎⏎⟫MOL
- Twenty-Nine Medical Causes of “Schizophrenia⟪”⏎⏎⟫Excerpt
-  each section of the article. I definitely do think⟪ solar⟫ energy and
-  means not letting mismatched socks get in the way⟪.⏎⏎⟫Wearing
-  Volume 1⏎⏎Part-Timing at Evil Organization⟪⏎⟫Author /
-  of a series on⏎⏎⏎Buddhism and⟪ psychology⟫⏎B

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 3⏎    5020 Bergen⏎⏎⟦pro⟧  →  ⟪•⟫ E  (0.92, h9)
-  Page⏎Add New Page Talk0⏎⏎⏎⟦Trans⟧  →  ⟪Psych⟫ology  (0.85, h9)
-  on game writing on Wednesday, yet Chuck⟦ Wend⟧  →  ⟪Pred⟫ator  (0.86, h9)
-  I argued that after decades of debate and⟦ pros⟧  →  ⟪Say⟫ it  (0.85, h9)
-  love a comment every so often <<⏎⏎⟦Sh⟧  →  ⟪K⟫ur  (0.91, h9)
- 30    : 00⏎⏎The⟦ cost⟧  →  ⟪A⟫pt  (0.78, h9)

#### L9 kv4 c120 (head h9) — work 0.038, rate 0.720 | cos(k, init)=0.17, cos(q, init)=0.12, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  Lithuania ·  Vale ·  Retorna · uania · _filenames ·  wages · _instr ·  IndexError  *(init:  beneath · during ·  bra ·  Sah ·  ########################################################################)*
- `key S_z`: uania ·  Vale ·  Lithuania ·  Retorna · idel ·  Michele · itura ·  IndexError  *(init:  ################ ·  Sah · aber · below ·  cerca)*
- `key R`: \r\n · \n · , · :\r\n ·  commercially · :\r\n\r\n · /ex ·  unp  *(init: ward · gether · wards · ides ·  regards)*
- `key R_z`: \r\n · \n · , · : · .Remote · \r\n\t\r\n ·  commercially · :\r\n  *(init: ward ·  Ini ·  regards · gether ·  Disclaimer)*
- `query S`:  authoritarian · nickname ·  bluff ·  replication · Carol ·  college ·  malfunction ·  Nordic  *(init:  Capability ·  capabilities · _candidates ·  assertions ·  endeavors)*
- `query S_z`:  Colleg · riott · Holiday ·  Crab · ungeons · Validator · Carol ·  colleg  *(init: agit ·  Capability · portunity · agement · igators)*
- `query R`:  and ·  or ·  vs ·  versus ·  which · -based ·  that · -like  *(init:  during ·  by ·  after ·  in ·  across)*
- `query R_z`:  and ·  or · -oriented · -based ·  vs ·  versus · -friendly · -focused  *(init:  during ·  by ·  in ·  after ·  across)*

**Top keys:**

- . Finally, it provides a number of measures your⟪ agency⟫ can take
-  guy when he finished. Often you sense that the⟪ judges⟫ commit to
-  on the functions of your suit, as well as⟪ today⟫’s operation
-  want."⏎⏎Warrior Works, a project to provide⟪ veterans⟫ with news
-  you getting into by installing solar panels? How will⟪ having⟫ a solar
-  any better anytime soon.⏎⏎Vesa is a good⟪ goalie⟫ and he
-  dynamics of proteins and protein complexes in normal cells and⟪ under⟫ conditions
-  is, it was a long time coming -- his⟪ racism⟫ was an

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Powerd by University at Albany, SUN⟦Y⟧  →  ⟪201⟫5  (0.77, h9)
-  18 Next⏎"yep news⟦ tower⟧  →  ⟪Hell⟫'s  (0.75, h9)
-  2007⏎⏎⏎Escherichia⟦ coli⟧  →  ⟪⏎⏎⟫Volume  (0.75, h9)
- 0 Bergen⏎⏎proteome d⟦ynamics⟧  →  ⟪•⟫ E  (0.74, h9)
- 00⏎⏎The cost of 15 k⟦gs⟧  →  ⟪A⟫pt  (0.75, h9)
-  in The Business Professor, updated September ⟦29⟧  →  ⟪Communication⟫ and  (0.85, h9)

#### L9 kv4 c107 (head h9) — work 0.031, rate 0.563 | cos(k, init)=0.08, cos(q, init)=0.04, cos(k, q)=-0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  glamorous ·  provocative ·  murky ·  sectarian ·  exotic ·  fracking ·  charming ·  submissive  *(init: _utilities · 474 · textbox · CHK · GridLayout)*
- `key S_z`: CPF ·  Suffolk ·  sectarian ·  fracking ·  Rohingya ·  fellowship · ocache · smouth  *(init: textbox · BOOL · ivirus · _warning · WRAPPER)*
- `key R`: UST · usted · agged · 1 · /St · legate · lify · esto  *(init:  alguna ·  cats · othy · ニ · 以)*
- `key R_z`: legate · 1 · lify · aside · projects · Kir ·  Prest ·  Sk  *(init:  cats ·  alguna · ニ · 以 · othy)*
- `query S`:  a ·  an ·  his ·  their ·  the ·  her ·  has · )  *(init:  Abrams ·  FDA ·  asking ·  Asking ·  Take)*
- `query S_z`: > · * · " · () · ) · ” · = · >()  *(init:  adalah ·  Abrams · -html · bgcolor ·  crt)*
- `query R`: /from ·  kind · tems · eron · verter · htub · tas · uras  *(init:  soak · Today ·  today · 今 ·  Today)*
- `query R_z`:  naturally · verter · htub ·  finely ·  kind · tems · /from ·  KIND  *(init:  soak · Today ·  Babe · ls · vsp)*

**Top keys:**

- . Peak⏎⏎The Problem of Crimes Against Tourists⟪⏎⏎⟫This guide
-  the similar title.smoke⏎⏎Predator of Flame⟪⏎⏎⟫Laura a
- How a large protein complex assembles in a cell⟪.⏎⏎⟫MOL
- Twenty-Nine Medical Causes of “Schizophrenia⟪”⏎⏎⟫Excerpt
-  center of our Milky Way.⏎⏎Stellar black holes⟪⏎⏎⟫In theory
-  means not letting mismatched socks get in the way⟪.⏎⏎⟫Wearing
-  Volume 1⏎⏎Part-Timing at Evil Organization⟪⏎⟫Author /
- ?⏎⏎Five things business owners need to know about valuation⟪⏎⏎⟫Read time

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  advanced!!⏎⏎share¦improve this question⟦⏎⏎⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.52, h9)
- velies!⏎⏎⏎Saturday, November 8⟦,⟧  →  ⟪This⟫ blog  (0.81, h9)
- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.98, h9)
-  loss.⏎⏎share¦improve this question⟦⏎⏎⟧  →  ⟪Take⟫ the  (0.46, h9)
- ⏎⏎The cost of 15 kgs⟦.⟧  →  ⟪A⟫pt  (0.78, h9)
- Any advice? Would soy balance me out⟦?⏎⟧  →  ⟪S⟫oya  (0.72, h9)

### L9 kv5

#### L9 kv5 c15 (head h10) — work 0.045, rate 0.696 | cos(k, init)=0.22, cos(q, init)=0.08, cos(k, q)=-0.17

**Lens reads (trained; init in parentheses):**

- `key S`: 558 · STIT · .'. · 556 ·  Pir ·  😉\n\n · Ein · /'.  *(init: >\n\n\n ·  Wool · +": · ?>\n\n · ubar)*
- `key S_z`: 558 · .Split · STIT · 556 · .Println · Ein · ænd · ('{  *(init: allax · coon · combe ·  Wool · actoring)*
- `key R`:  such ·  the · (self ·  this ·  Frau ·  each ·  where ·  being  *(init:  Herc · es · rames · -cap · -active)*
- `key R_z`:  Frau ·  the ·  this · (self · 串 · cha ·  without ·  being  *(init: -cap · -active ·  Herc · é · ogr)*
- `query S`:  a ·  an ·  I ·  he · ’m · 'm ·  they ·  It  *(init:  File ·  Spreadsheet ·  snapshot ·  problems ·  sensor)*
- `query S_z`: - ·   · * · s · _ · td ·  - · is  *(init:  File ·  TEST ·  sobre · (map ·  Image)*
- `query R`: /or · (),' ·  optionally · ,json · /from · tas · …) ·  kind  *(init:  Full · utt ·  doubling ·  Modern ·  plagiarism)*
- `query R_z`: (),' · /] ·  kinda · ;",\n · wei · .'. · nf ·  sort  *(init:  Full ·  doubling ·  Modern ·  Conservation ·  conservation)*

**Top keys:**

-  an engaging young couple, who happen to have intellectual⟪ disabilities⟫.⏎⏎Gab
-  $10⏎Minimum option price⏎⏎How does binary⟪ options⟫ brokers make
-  2012⏎⏎Gracen's 4th⟪ Birthday⟫!⏎⏎On
-  Probably you were under the influence of a Uranus⟪ transit⟫. When
-  other than tension-type headaches is suspected. Compared to⟪ migraine⟫ (the
-  frequency.⏎⏎share¦improve this answer⏎Back⟪testing⟫ and Back
-  to 3 litres of sugar solutions containing 4⟪%⟫ of sugar
-  my clothes, and I head towards Fureai⟪ Park⟫.⏎⏎Confirm

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  luna⏎(Linnaeus,⟦ ⟧  →  ⟪Act⟫ias  (0.96, h10)
-  And that wont be fun."⏎I grit⟦ my⟧  →  ⟪Hell⟫'s  (0.95, h10)
-  Business Professor, updated September 29,⟦ ⟧  →  ⟪Communication⟫ and  (0.92, h11)
- ies!⏎⏎⏎Saturday, November 8,⟦ ⟧  →  ⟪This⟫ blog  (0.75, h11)
- 529 Binary options 100 free 531⟦ ⟧  →  ⟪Gain⟫ up  (0.78, h10)
-  Esq. on April 29,⟦ ⟧  →  ⟪Skip⟫ to  (0.84, h11)

#### L9 kv5 c106 (head h10) — work 0.039, rate 0.422 | cos(k, init)=0.30, cos(q, init)=0.15, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`: THE · …the · :The · The · \tthe ·  THE ·  The · .The  *(init:  understandably ·  officially ·  vastly ·  largely ·  mostly)*
- `key S_z`: THE · nThe · :The ·  Sheffield ·  THE ·  Sidney · owej ·  Brasil  *(init:  externally ·  personn ·  almost ·  amongst ·  toujours)*
- `key R`:  following ·  slightest · oretical ·  finest · oret · following ·  biggest ·  aforementioned  *(init: inte · uve · inic · soles · Contents)*
- `key R_z`:  outset ·  finest ·  notoriously ·  developed · pled ·  famed ·  clay ·  horrific  *(init: inte · ortal · issenschaft · inic · -General)*
- `query S`:  Cyber ·  Scotch ·  rivers ·  River ·  homes ·  coastal ·  Farm · Feb  *(init:  largely ·  greatly ·  understandably ·  heavily ·  vastly)*
- `query S_z`: (auth ·  Dra · Proj ·  Moist · _SPECIAL ·  Scotch · coh ·  Dez  *(init:  clich ·  frivol ·  kinds ·  later ·  reperc)*
- `query R`:  and · 's · ’s ·  of · /f · ' · /new · /l  *(init: oron · ?\n\n\n\n · YW ·  conven · awa)*
- `query R_z`: /f · /new · /sub · /l ·  or · /L · /m · /D  *(init: oron · .Windows · YW · awa ·  conven)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  is part of the Liliaceae family.⟪ The⟫ orchid
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
- ” to make up for in leg height.⏎⏎In⟪ the⟫ desk and
-  friends and allies.⏎⏎    At the same time that⟪ the⟫ United States
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  save his career. Almost any player that comes to⟪ the⟫ Bluehole

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 'm aware of:⏎⏎1) "The⟦ poor⟧  →  ⟪Thursday⟫,  (0.85, h10)
-  to mourn Donald Sterling's departure from the⟦ NBA⟧  →  ⟪Skip⟫ to  (0.71, h10)
-  Isoflavones are derived from so⟦ya⟧  →  ⟪S⟫oya  (0.94, h10)
-  and Activision. Given that both have⟦ military⟧  →  ⟪The⟫ Biggest  (0.66, h10)
-  00⏎⏎The cost of 15⟦ k⟧  →  ⟪A⟫pt  (0.84, h10)
-  saw over 500 million customers of the⟦ Mar⟧  →  ⟪Cy⟫ber  (0.77, h10)

#### L9 kv5 c2 (head h10) — work 0.037, rate 0.697 | cos(k, init)=0.16, cos(q, init)=0.03, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`: 558 · STIT · .'. ·  😉\n\n · 556 ·  Pir ·  🙂\n\n · /'.  *(init: )}\n\n · };\n\n · ?>\n\n ·  .\n\n\n\n · @\n\n)*
- `key S_z`: 558 · STIT · .Split · 556 ·  Password · _pagination · gren ·  pyplot  *(init:  }; · onclick · asting ·  },\n · eners)*
- `key R`:  such ·  the · (self ·  Frau ·  this ·  being ·  quien ·  each  *(init: skin · ulers · again ·  faces ·  again)*
- `key R_z`:  Frau ·  this ·  the · (self · 串 ·  such · aab ·  being  *(init: skin ·  auf · ulers ·  faces ·  Infect)*
- `query S`:  striving ·  decorative ·  beneficial ·  wonderfully ·  afternoon ·  virt ·  invent ·  surrounding  *(init:  inflammatory ·  annoyance ·  viewers ·  Defensive ·  pollution)*
- `query S_z`: olvable ·  imread ·  synchron · accur · ynchron ·  racially · _instr ·  extrad  *(init:  persec · visitor ·  Cancel ·  migraine ·  irritation)*
- `query R`: , · /m · /re · /ex · / · /s · -free · /d  *(init: idine · osit ·  VOC · ugin ·  us)*
- `query R_z`: /m · , · /ex · /s · / · /re · /d · /in  *(init:  PSD ·  DX ·  CSS · idine ·  in)*

**Top keys:**

-  $10⏎Minimum option price⏎⏎How does binary⟪ options⟫ brokers make
-  an engaging young couple, who happen to have intellectual⟪ disabilities⟫.⏎⏎Gab
-  my clothes, and I head towards Fureai⟪ Park⟫.⏎⏎Confirm
- 't exercise too much gynecomastia treatment⟪ diet⟫ uk n
-  2012⏎⏎Gracen's 4th⟪ Birthday⟫!⏎⏎On
-  is related to me?⏎⏎⏎⏎⏎⏎A and B are two⟪ taps⟫ which can
-  Probably you were under the influence of a Uranus⟪ transit⟫. When
-  in 2018, after the Dutch government gave⟪.A⟫ brief guide

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  ran an op-ed saying as much by⟦ Business⟧  →  ⟪Not⟫ So  (0.83, h11)
-  Heard⏎⏎You hear someone pr⟦ying⟧  →  ⟪Why⟫ “  (0.80, h10)
-  evil-like.⏎⏎⏎It is morning.⏎I⟦ open⟧  →  ⟪Chapter⟫   (0.95, h10)
-  of microscopic fibers suspended in cerebrosp⟦inal⟧  →  ⟪Brain⟫ Injury  (0.60, h11)
- ⏎Nirvāna · Three⟦ Jew⟧  →  ⟪Psych⟫ology  (0.64, h11)
- , and almost unknown⏎Dementia par⟦aly⟧  →  ⟪Thursday⟫,  (0.89, h10)

#### L9 kv5 c22 (head h10) — work 0.026, rate 0.426 | cos(k, init)=0.25, cos(q, init)=0.03, cos(k, q)=-0.07

**Lens reads (trained; init in parentheses):**

- `key S`: THE · …the ·  THE · \tthe · The · :The ·  The · -The  *(init:  understandably ·  desperately ·  thankfully ·  specifically ·  traditionally)*
- `key S_z`: THE ·  Sheffield · _HE ·  Sidney ·  THE ·  Amer ·  Brigham ·  Brasil  *(init: September ·  struggling ·  Kickstarter ·  successor ·  September)*
- `key R`:  following ·  slightest ·  latest ·  newest · following ·  finest ·  biggest · oretical  *(init: ざ · \xa0 · .arg · rant · azed)*
- `key R_z`:  notoriously ·  finest ·  safest ·  developed ·  following ·  famed · pled ·  midst  *(init: .arg ·  tilted · ざ ·  Evans · -formed)*
- `query S`:  some ·  a ·  their ·  several ·  things ·  only ·  have ·  your  *(init:  funding ·  leveraging ·  advocacy · Scaling ·  advocating)*
- `query S_z`:                     · already ·  with ·  considered ·  _) ·  = · \')" ·  some  *(init:  Schultz ·  SOS · Scaling · unding · .Support)*
- `query R`:  first ·  our ·  individual ·  the · lays ·  fine · lay ·  recent  *(init: ieu · иг · oodle · oin · irit)*
- `query R_z`:  first · lays ·  fine ·  individual ·  our ·  the ·  FIRST · lay  *(init: иг · ieu · oin · irit · oodle)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  is part of the Liliaceae family.⟪ The⟫ orchid
- ” to make up for in leg height.⏎⏎In⟪ the⟫ desk and
-  save his career. Almost any player that comes to⟪ the⟫ Bluehole
- --1,200 people a day are moving to⟪ the⟫ state,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- We are conducting our research primarily⟦ in⟧  →  ⟪•⟫ E  (0.83, h10)
-  military training course⏎⏎With the enthusiastic support⟦ of⟧  →  ⟪Canadian⟫ high  (0.76, h10)
-  Ridge. Jamie gets called into the army⟦ by⟧  →  . Everyone is living together at⟪ Fraser⟫'s  (0.25, h10)
-  the view that she is accustomed to seeing⟦ in⟧  →  ⟪Gain⟫ up  (0.84, h10)
-  of chills and non-productive cough⟦.⟧  →  ⟪This⟫   (0.85, h10)
- ers have identified numerous stellar black hole candidates⟦ in⟧  →  ⟪Saturday⟫,  (0.71, h10)

### L9 kv6

#### L9 kv6 c51 (head h12) — work 0.045, rate 0.742 | cos(k, init)=0.02, cos(q, init)=0.09, cos(k, q)=-0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  Herald ·  oneself ·  lent ·  quarter ·  Retorna ·  wage ·  Future ·  wages  *(init: '))\n\n\n · )'],\n · ]))\r\n · !')\n\n · \')")\n)*
- `key S_z`:  frais ·  TORT ·  Retorna ·  lent ·  Spend · (int · ,int ·  terms  *(init: ltk · ereal · ifton · imer · ISTER)*
- `key R`:  bases · /com ·  base ·  ser ·  she · ki · .Remote ·  sh  *(init: $\n · bler ·  ()\n · AVA ·  rencontr)*
- `key R_z`:  bases ·  ser · .Remote ·  base ·  issues · /com · ."""\n ·  sh  *(init:  fetch ·  Shepherd ·  rencontr · itary · $\n)*
- `query S`:  colleg ·  authoritarian · ToggleButton ·  Colleg ·  Hubbard ·  Marriott ·  Sinatra · nickname  *(init:  }),\n ·  )),\n · '),\n\n · '}),\n · ."),\n)*
- `query S_z`:  Colleg ·  colleg ·  Hubbard · ungeons · ToggleButton ·  folding · -------------- ·  Marriott  *(init:  }),\n · ster ·  {}),\n ·  ""),\n · ,))*
- `query R`:  and ·  whose ·  besides ·  aside ·  which · /class ·  vs · /  *(init: bler · claimer · ember ·  alias · ramid)*
- `query R_z`:  and ·  whose · /un ·  besides · / · 子 · -focused · /class  *(init: bler · Shell · Keywords · __, · ramid)*

**Top keys:**

-  are ignoring the interior voice within then your people,⟪ job⟫, or
-  meals. The size and number, as well as⟪,⟫ symptoms of
-  TV, we can make our application data-mine⟪ Youtube⟫ to create
-  the conversation with Nicodemus, who as a⟪ Jew⟫ wouldn't
-  Actions are the movements that take you forward, step⟪ by⟫ step until
- -rated defensive right fielders in the game. Moving⟪ forward⟫, the
-  the Hockey Canada beat stop using that phrase "Canadian⟪ soil⟫" once
- , was a display of not knowing your time and⟪ space⟫ in pro

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  3, 2013)⏎⏎The⟦ summer⟧  →  ⟪The⟫ Biggest  (0.95, h13)
- 2015 Portland, OR⏎⏎Center for⟦ Problem⟧  →  ⟪201⟫5  (0.98, h13)
-  8, 2014⏎⏎S⟦ister⟧  →  ⟪This⟫ blog  (0.97, h13)
-  schizophrenia. Heaton, R. These⟦ areas⟧  →  ⟪Gain⟫ up  (0.88, h13)
- this wiki⏎Add New Page⏎⏎Ad⟦ blocker⟧  →  ⟪Arm⟫chair  (0.98, h12)
- .⏎⏎Thanks in advanced!!⏎⏎share¦im⟦prove⟧  →  ⟪Take⟫ the  (0.96, h12)

#### L9 kv6 c80 (head h13) — work 0.044, rate 0.634 | cos(k, init)=0.03, cos(q, init)=-0.05, cos(k, q)=-0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  residents ·  reside ·  Populate ·  Remember ·  readers ·  Residents ·  Fortunately ·  progen  *(init: "C · >C · (C · \tC · =C)*
- `key S_z`:  progen · USART ·  Robin ·  robin ·  USART ·  Bram · Addr ·  Zum  *(init:  Claus · <Class · KC ·  KC · "C)*
- `key R`: , · 's · amel · ’s · -only · \n\n · ... · wolf  *(init:  arm ·  arms · arm · ox · pow)*
- `key R_z`: , · wolf · : · ( · 's · / · GPC · -only  *(init:  arm ·  NFC ·  arms · #pragma · arm)*
- `query S`:  things ·  also ·  very ·  some ·  a ·  they ·  its ·  really  *(init: "C · (C · >C · >c · \tC)*
- `query S_z`:  there ·  most ·  all ·  times ·  There ·  also ·  more · \twith  *(init: "C · >c · >C · "c · -c)*
- `query R`: ibi · tems ·  either · ake · ered ·  reasonable · fits · eron  *(init: isti · worth ·  Deb · iras · don)*
- `query R_z`: ibi · fits · ake · tems ·  either · SETS ·  reasonable ·  EITHER  *(init: ROM · .getInstance · worth · rom ·  quatre)*

**Top keys:**

-  J. Wampler, PhD⏎In Cre⟪ole⟫ kapab
-  highly popular tourism venues have a “similar season to⟪ tourism⟫,”5
-  mobile application.⏎⏎More information can be found at⏎⏎⟪About⟫ Martell
- ⏎⏎Car accidents are a leading cause of head and⟪ brain⟫ injuries.
-  I have not come across a song that IS tied⟪ to⟫ the series
- ? Probably you were under the influence of a Uran⟪us⟫ transit.
-  that nothing should be done for the poor on a⟪ political⟫/structural
-  as far south as central Florida. See map.⏎⏎⟪Life⟫ cycle[

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  stress, posture, and exercise may help⟦ to⟧  →  ⟪This⟫   (0.89, h13)
-  a shotgun. They try to touch everything⟦ they⟧  →  ⟪The⟫ Biggest  (0.96, h13)
-  on the QB Inquirer, we will⟦ be⟧  →  ⟪It⟫'s  (0.96, h13)
-  the Area arrangement. Brьkers order⟦ to⟧  →  ⟪Gain⟫ up  (0.88, h13)
- Predator of Flame⏎⏎Laura awoke⟦ to⟧  →  ⟪Pred⟫ator  (0.95, h13)
-  Bergen⏎⏎proteome dynamics⟦ and⟧  →  ⟪•⟫ E  (0.78, h13)

#### L9 kv6 c86 (head h13) — work 0.044, rate 0.639 | cos(k, init)=0.10, cos(q, init)=0.07, cos(k, q)=-0.02

**Lens reads (trained; init in parentheses):**

- `key S`:  reside ·  residents ·  yeah ·  residing ·  Populate ·  resides ·  readers ·  Remember  *(init:  Samantha · .proxy ·  Athena · avra ·  Albania)*
- `key S_z`: USART ·  progen ·  USART ·  robin · idos ·  Bram ·  vib ·  reside  *(init:  abdomen · .proxy ·  Samantha ·  Athena ·  senha)*
- `key R`: , · ’s · amel · 's · \n\n · wolf · ( · :  *(init: awei ·  itself · ique · .Mask · ates)*
- `key R_z`: , · : · wolf · ( · / · ’s · amel · .Per  *(init: awei · etimes · .Mask · Hugh · ique)*
- `query S`: ToggleButton ·  orchest · .Results · Credential ·  Colleg · _DOC ·  integ · ENGINE  *(init:  software ·  panel ·  panels ·  propaganda ·  Software)*
- `query S_z`: ToggleButton · /socket ·  Colleg · unwrap · ENGINE · .Results ·  Stuttgart · .registration  *(init:  Catalyst ·  github · MetaData ·  panels ·  APIs)*
- `query R`:  and ·  from ·  with ·  whose ·  besides ·  against ·  based ·  that  *(init:  has ·  are ·  may ·  is ·  consists)*
- `query R_z`:  and ·  with ·  from ·  based ·  besides ·  along ·  against ·  regardless  *(init:  has ·  are ·  consists ·  may ·  is)*

**Top keys:**

-  J. Wampler, PhD⏎In Cre⟪ole⟫ kapab
-  must be a hundred ways to go crazy and be⟪ diagnosed⟫ as schizophren
-  that nothing should be done for the poor on a⟪ political⟫/structural
-  I have not come across a song that IS tied⟪ to⟫ the series
-  cause you to become worn out and exhausted. View⟪ at⟫ the web
-  mobile application.⏎⏎More information can be found at⏎⏎⟪About⟫ Martell
-  An amphipathic helix in Brl⟪1⟫ is required
- ⏎⏎Car accidents are a leading cause of head and⟪ brain⟫ injuries.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Y⏎Site Menu ▼⏎⏎Cr⟦imes⟧  →  ⟪201⟫5  (0.98, h13)
- 2007⏎⏎⏎Escherichia coli⟦ Cluster⟧  →  ⟪⏎⏎⟫Volume  (0.98, h13)
-  with a 2 week history of ch⟦ills⟧  →  ⟪This⟫   (0.99, h13)
- ⏎⏎proteome dynamics and⟦ control⟧  →  ⟪•⟫ E  (0.91, h13)
-  65 per cent of his capital on⟦ machines⟧  →  ⟪A⟫pt  (0.88, h13)
-  is winding down, and the first big⟦ releases⟧  →  ⟪The⟫ Biggest  (0.89, h13)

#### L9 kv6 c109 (head h13) — work 0.041, rate 0.624 | cos(k, init)=0.08, cos(q, init)=0.21, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  reside ·  Populate ·  Deluxe ·  residents ·  Fortunately ·  Unfortunately ·  fortunately ·  residing  *(init: =wx · _Line · _variance · _SUS · FINITE)*
- `key S_z`: USART ·  progen · elize ·  robin · isbury · olum ·  Deluxe ·  USART  *(init: .rotate · .eval · .getAll · .setStyle · \tjava)*
- `key R`: , · \n\n · ’s · 's · -only · amel · ô · enses  *(init:  hei · awe · grily ·  Secondary · Secondary)*
- `key R_z`: , · ( · enses · (cf · \n\n · -only · wolf · :  *(init: grily · Secondary ·  Secondary ·  substance · .cursor)*
- `query S`: national · golden ·  golden · Golden ·  Golden ·  financial ·  global ·  exotic  *(init:  altering ·  protecting ·  destroying ·  altered ·  alters)*
- `query S_z`: national · Golden · golden · omal · -final · perial · secondary ·  Golden  *(init:  altering ·  altered ·  alters ·  taxing ·  sacrificing)*
- `query R`: arness · اف · ью · aba ·  relevance · ness ·  consciousness · tables  *(init: upo ·  Levine · uring ·  relevant ·  their)*
- `query R_z`: arness ·  abstraction ·  utility · اف ·  consciousness · /static ·  tables · tables  *(init:  Levine · uring · upo · -ap · -needed)*

**Top keys:**

- -known, and almost unknown⏎Dementia paraly⟪tica⟫⏎Por
- 3201/eid1303.041085.⏎⟪APA⟫ Johnson,
- ⏎Site Menu ▼⏎⏎Crimes Against Tour⟪ists⟫⏎⏎Guide
-  ⏎⏎1. What is your favorite book to⟪ movie⟫ adaptation?⏎
- .⏎⏎Shake some Action – Flamin’ Gro⟪ovies⟫⏎⏎⏎⏎In
- 4 4:32 PM⏎⏎Kick the l⟪out⟫ out,
-  the harsh winter and what the warmth is bringing for⟪ them⟫. They
- !%# is primeau, colton or⟪r⟫, ex

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , OR⏎⏎Center for Problem-Orient⟦ed⟧  →  ⟪201⟫5  (0.99, h13)
-  administration's pursuit of Arab support for a⟦ Middle⟧  →  ⟪Ele⟫ven  (0.87, h13)
-  1038 JavaTM 2 The⟦ Complete⟧  →  ⟪Gain⟫ up  (0.94, h13)
- , 2014⏎⏎Sisterhood⟦ of⟧  →  ⟪This⟫ blog  (0.94, h13)
-  Intake Calculators.⏎⏎The Australian Food⟦ and⟧  →  ⟪Learn⟫ About  (0.90, h13)
-  meant for vintage-era hockey. What-the⟦-⟧  →  ⟪Arm⟫chair  (0.97, h13)

### L9 kv7

#### L9 kv7 c44 (head h15) — work 0.057, rate 0.531 | cos(k, init)=0.35, cos(q, init)=0.22, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`: )!\n ·  ;)\n\n ·  :)\n\n · ~\n\n · @\n\n ·  :)\n ·  🙂\n\n · ::\n\n  *(init: The · )]\n\n ·  the · '))\n\n · .”\n\n\n\n)*
- `key S_z`:  dansk · ossier · ~~~~~~~~~~~~~~~~ · 影 · )!\n ·  Mar ·  Maurice ·  Pou  *(init:  the · the · The ·  The · \tThe)*
- `key R`: pir · oretical · eros ·  famously · perf · wan · MING · orb  *(init: oret ·  following · assy · cept · oretical)*
- `key R_z`: perf · MING ·  já ·  controller ·  York · (Z · =z · ascending  *(init: oret ·  perfectly · assy ·  following · ARK)*
- `query S`: outfile ·  outfile ·  glitter ·  virt ·  evenings ·  december ·  videog ·  nov  *(init:  cleanly ·  blatantly ·  shimmer ·  swirling ·  squarely)*
- `query S_z`: outfile ·  Cyril ·  Suk · станов ·  december ·  outfile ·  Colony · Decor  *(init:  intertw ·  Velvet ·  blanc ·  bgcolor ·  candid)*
- `query R`: , · ( · ' · [ ·  and · /re · 's · /m  *(init:  its ·  homes ·  N ·  § ·  `)*
- `query R_z`: , · ( · /m · [ · / · /re · -m · /ex  *(init:  N ·  ` ·  § ·  almost ·  its)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- —March 2007⏎⏎⏎Escher⟦ich⟧  →  ⟪⏎⏎⟫Volume  (0.91, h15)
-  12/26/2012 --⟦ Mart⟧  →  ⟪Crow⟫dfunding  (0.90, h15)
-  email address has changed to⏎⏎Thanks lo⟦vel⟧  →  ⟪This⟫ blog  (0.77, h15)
- als. Lily flowers typically have six st⟦am⟧  →  ⟪The⟫ Difference  (0.73, h15)
-  to connect remotely to another Server running Windows⟦ Server⟧  →  ⟪Take⟫ the  (0.79, h15)
-  below courtesy of Ben Root from the awesome⟦ Home⟧  →  ⟪Note⟫ from  (0.49, h15)

#### L9 kv7 c20 (head h15) — work 0.049, rate 0.533 | cos(k, init)=0.20, cos(q, init)=0.06, cos(k, q)=-0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  ;)\n\n · )!\n ·  :)\n\n · ~\n\n · @\n\n · ::\n\n ·  :)\n ·  🙂\n\n  *(init: อ · 星 · ０ ·  scand · 772)*
- `key S_z`:  dansk · ~~~~~~~~~~~~~~~~ · ossier ·  Maurice · 影 · )!\n · ầu ·  Schwar  *(init: 星 ·  senza · 持 · 县 · す)*
- `key R`: pir · MING · perf · oretical · /Z ·  famously · orb ·  controller  *(init:  nor ·  anymore ·  anything ·  nada ·  neither)*
- `key R_z`: perf · MING · =z · (Z ·  York ·  também ·  já ·  controller  *(init:  nor ·  anymore ·  nada ·  anything ·  neither)*
- `query S`:  a ·  an ·  his ·  my ·  I ·  they ·  the ·  A  *(init:  completely ·  reveals ·  utterly ·  Necessary ·  revealed)*
- `query S_z`: - · > · " ·  - · ” · ) · * · '  *(init: oleans ·  Necessary · Versions ·  reveals ·  teeth)*
- `query R`: tas ·  kind · eron ·  KIND · /from · ,json · ndl · nt  *(init:  simply ·  such · less · ne ·  rather)*
- `query R_z`:  KIND · eking · tas · nt ·  kind · xA · verter · uras  *(init:  * ·  simply ·  rather ·  _ ·  such)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  have not come across a song that IS tied to⟪ the⟫ series and
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  to help them get back on their feet from the⟪ earthquake⟫ and chol
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ies!⏎⏎⏎Saturday, November 8,⟦ ⟧  →  ⟪This⟫ blog  (0.85, h14)
-  binary options brokers make money⏎⏎Instant payments⟦⏎⏎⟧  →  ⟪Gain⟫ up  (0.63, h15)
- 2. HADOOP-1269⟦⏎⏎⟧  →  ⟪Uploaded⟫ image  (0.63, h15)
-  14:7, John 12⟦:⟧  →  ⟪Thursday⟫,  (0.74, h15)
- WIRE) -- 12/26⟦/⟧  →  ⟪Crow⟫dfunding  (0.89, h14)
-  under the influence of a Uranus transit⟦.⟧  →  ⟪Have⟫ you  (0.61, h15)

#### L9 kv7 c99 (head h14) — work 0.031, rate 0.572 | cos(k, init)=0.29, cos(q, init)=0.23, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`:  believable ·  obsessed ·  obsession ·  addicted ·  hilarious ·  swirling ·  brainstorm ·  incompetence  *(init: GridLayout · iendo · editable · dfunding · invoices)*
- `key S_z`:  addicted ·  reconnect ·  culpa ·  onclick ·  simmer ·  postpon ·  renegot ·  kidnapping  *(init: Injector · _bid ·  webView · editable · invoices)*
- `key R`:  and ·  board ·  among · hare ·  this ·  the ·  Arrays ·  vs  *(init: ogl · Official · ICY · ential ·  diagrams)*
- `key R_z`:  and ·  this ·  the ·  board · Western · 版本 ·  among ·  there  *(init:  diagrams · Official · [ii · _xx · ogl)*
- `query S`:  Suk · outfile ·  outfile ·  UserProfile ·  virt ·  videog · -sponsored ·  december  *(init:  worldwide ·  terrifying ·  startling ·  jungle ·  intensely)*
- `query S_z`:  Suk · ７ ·  COMPUT · Spy · Decor · станов ·  december · Comput  *(init:  explosives ·  Jungle ·  spaceship ·  jungle ·  exploding)*
- `query R`: , · ' ·  and · /ex · -specific · /m · 's · /g  *(init: .New ·  Ches ·  famously · isky ·  Brock)*
- `query R_z`: , · /m · /ex · -m · /f · ' · / · -c  *(init: .New ·  Ches · avage · Over · Fantastic)*

**Top keys:**

-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  1st, little Miss Gracen turned ⟪4⟫! I
-  to do is just use the search engine of Pre⟪search⟫.⏎⏎But
-  pleased to announce the launch of their Indieg⟪ogo⟫ project for
-  the influence of a Uranus transit. When Uran⟪us⟫ strikes you
-  bar or restaurant owner that the risk of illness is⟪ small⟫, can
-  both concepts, but a place like Chuck E.⟪ Cheese⟫'s is
-  Chuugaku – Go! Go! Here We⟪ Go⟫! Rock

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Find a Lawyer⏎⏎More Options⏎⏎Donald⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.98, h14)
- ome dynamics and control of prote⟦ost⟧  →  dynamics and control of prote⟪ost⟫asis  (0.93, h14)
- , but a place like Chuck E.⟦ Cheese⟧  →   a place like Chuck E.⟪ Cheese⟫'s  (0.86, h14)
- 2-3 years;⏎⏎Gynecom⟦ast⟧  →  ⏎⏎types of gynecom⟪ast⟫ia  (0.62, h14)
-  So far, the weakest book in the⟦ series⟧  →  ery Cross by Diana Gabald⟪on⟫ Online  (0.91, h14)
-  is just use the search engine of Pre⟦search⟧  →   use the search engine of Pre⟪search⟫.⏎⏎  (0.96, h14)

#### L9 kv7 c98 (head h14) — work 0.024, rate 0.573 | cos(k, init)=-0.00, cos(q, init)=0.00, cos(k, q)=-0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  obsessed ·  believable ·  obsession ·  incompetence ·  ridiculous ·  swirling ·  inventions ·  hilarious  *(init:  UserService ·  Policy · .transport ·  Trie · puty)*
- `key S_z`:  culpa ·  reconnect ·  addicted ·  kidnapping ·  simmer ·  incarn ·  stubborn ·  mediocre  *(init: .responseText · puty · .transport ·  Launcher ·  getPath)*
- `key R`:  and ·  among ·  board ·  this ·  vs · hare ·  amongst ·  version  *(init: its ·  Its · ptom · Its ·  tailored)*
- `key R_z`:  and ·  this ·  among ·  board ·  the · uropean ·  vs · hare  *(init: ptom ·  dt ·  tailored · .dt · Homepage)*
- `query S`:  a ·  an ·  their ·  his ·  the ·  your ·  A ·  my  *(init:  Tropical ·  Tun · ('? ·  tropical · Ali)*
- `query S_z`: ) · " · > · ] ·  = ·  - ·  a ·  )  *(init:  Tropical ·  Tun ·  tun ·  '*' · Translated)*
- `query R`: eron · uras · /if · ndl · reas · /from · nde ·  KIND  *(init: rowsable · licit ·  Consumer ·  wake ·  Home)*
- `query R_z`: uras · eking ·  KIND · /if · ndl · getting · LAY · nde  *(init: licit · .Loader · _demand · demand · /users)*

**Top keys:**

-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  1st, little Miss Gracen turned ⟪4⟫! I
-  one, it only emphasizes the importance of knowledgeable and⟪ passionate⟫ fisheries.
-  Chuugaku – Go! Go! Here We⟪ Go⟫! Rock
-  a compelling show. Yes, it is the train⟪ wreck⟫ that happens
-  bar or restaurant owner that the risk of illness is⟪ small⟫, can
-  the influence of a Uranus transit. When Uran⟪us⟫ strikes you
-  points below courtesy of Ben Root from the awesome Home⟪ Power⟫ magazine.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . Hadoop Common⏎  2⟦.⟧  →   for project: 'Hadoop⟪ Common⟫'⏎  (0.55, h14)
-  going to mourn Donald Sterling's departure from⟦ the⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.68, h14)
-  researchers from the London School of Hygiene⟦ &⟧  →   from the London School of Hy⟪giene⟫ &  (0.79, h14)
- Dharma wheel 1⏎⏎Samatha⟦ (⟧  →  harma wheel 1⏎⏎Sam⟪atha⟫ (  (0.93, h14)
-     So far, the weakest book in⟦ the⟧  →  ery Cross by Diana Gabald⟪on⟫ Online  (0.74, h14)
-  -⏎Switch Lights⏎⏎The lights are on⟦⏎⏎⟧  →  3) - News -⏎Switch⟪ Lights⟫⏎⏎  (0.98, h14)

### L14 kv0

#### L14 kv0 c37 (head h0) — work 0.062, rate 0.477 | cos(k, init)=0.11, cos(q, init)=0.22, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  pioneering ·  invariably ·  portraying ·  understandably ·  illustrating ·  miscellaneous ·  rampant ·  freaking  *(init:  unconventional · British ·  British ·  reasonable · reasonable)*
- `key S_z`:  uncertainties ·  doctrines ·  eliminating ·  eliminates ·  dismissing ·  motivations · overrides · ruptions  *(init:  unconventional · ouncy · reasonable · historic ·  unreasonable)*
- `key R`:  &# · \x08 · heets ·  ``( ·  `` · lut ·  `' ·  **  *(init: -looking · ness ·  enough · /un ·  yet)*
- `key R_z`: heets · uite · け · lut · s · 性 · sse · tion  *(init: -looking · /un · ness · NESS ·  enough)*
- `query S`:  a ·  an ·  the ·  A ·  their ·  its · ’s ·  your  *(init:  …. ·  becomes ·  becoming ·  being ·  became)*
- `query S_z`: , · ” ·  a · ) · " · a · ’ · 's  *(init:  avec ·  BE ·  eine ·  be · .mode)*
- `query R`: reas · rog · /from · upon · rogen · /or ·  optionally ·  certain  *(init:  clinically ·  qualitative ·  socially ·  dimensional ·  qual)*
- `query R_z`: /from · reas · rog · rogen · /of · upon ·  convers · tems  *(init:  clinically ·  dimensional ·  socially ·  normal ·  realistic)*

**Top keys:**

- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
- ⏎⏎⏎Tourism is an interactive relationship among tourists,⟪ local⟫ businesses,
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  challenging because of the limited accuracy and resolving power of⟪ conventional⟫ methods such
-  be really useful).⏎⏎I come to talk about the⟪ passive⟫ generation of
-  consequences. CHAPTER 20 EMOTION 529 Binary⟪ options⟫ 100
-  CSP⏎⏎Jim Fisher (CSP Daily News /⟪ Convenience⟫ Stores)⏎⏎
- ."⏎(Entertainment One)⏎⏎There is an infectious⟪ reality⟫ that is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  AC too.⏎⏎I realized that if⟦ ⟧  →   realized was that, because⟪ regular⟫ homes  (0.62, h0)
- andsons8Haag and Sons,⟦ our⟧  →   Archives: local seafood⏎⏎The⟪ Local⟫ Catch  (0.35, h0)
-  we can get down to why eggs,⟦ and⟧  →   recipe. But bringing back the⟪ raw⟫ egg  (0.25, h0)
-  travel, and CPG industries.⏎⏎LinkedIn⟦'s⟧  →  ment For LinkedIn's Endorse⟪ments⟫⏎⏎  (0.52, h0)
-  Chapter ¦ Main Page⏎⏎Chapter 5⟦:⟧  →  1⏎⏎Part-Timing at⟪ Evil⟫ Organization  (0.59, h0)
- 13(3), 520.⏎⏎To⟦ the⟧  →  ichia coli Cluster Evaluation.⟪ Emer⟫g  (0.17, h0)

#### L14 kv0 c126 (head h0) — work 0.055, rate 0.484 | cos(k, init)=0.04, cos(q, init)=0.06, cos(k, q)=-0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  pioneering ·  invariably ·  understandably ·  portraying ·  freaking ·  miscellaneous ·  inherently ·  rampant  *(init:  thin ·  un ·  fat ·  s ·  tr)*
- `key S_z`:  uncertainties ·  eliminates ·  eliminating ·  doctrines · overrides ·  motivations ·  dismissing · ruptions  *(init:  fat ·  thin ·  un ·  singled ·  able)*
- `key R`:  &# · heets · \x08 · lut ·  `` ·  ``( · sse · s  *(init: yal · ables · yne · ials · ABILITY)*
- `key R_z`: heets · lut · uite · sse · け · s · ities · tion  *(init: yal · ables · yne · ials · ABILITY)*
- `query S`: outfile ·  mundane ·  Intern ·  Eternal ·  cob ·  Spear ·  solitude ·  Bolton  *(init:  basically ·  seperate ·  supposedly ·  HUGE ·  abound)*
- `query S_z`: outfile ·  Spart · _office ·  Futures ·  solvent · _SENSOR · UTOR ·  Spear  *(init:  unidentified ·  motivational ·  dimensional ·  denote · .foundation)*
- `query R`: , · / · ’s · 's · - · : · . · -type  *(init:  waves ·  angles · alse · rand · bytes)*
- `query R_z`: , · / · /m · : · /s · . · /g · -g  *(init:  waves ·  angles · angles · nts · alse)*

**Top keys:**

- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
- ⏎⏎⏎Tourism is an interactive relationship among tourists,⟪ local⟫ businesses,
-  challenging because of the limited accuracy and resolving power of⟪ conventional⟫ methods such
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  consequences. CHAPTER 20 EMOTION 529 Binary⟪ options⟫ 100
-  be really useful).⏎⏎I come to talk about the⟪ passive⟫ generation of
- ."⏎(Entertainment One)⏎⏎There is an infectious⟪ reality⟫ that is
-  CSP⏎⏎Jim Fisher (CSP Daily News /⟪ Convenience⟫ Stores)⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , travel, and CPG industries.⏎⏎⟦LinkedIn⟧  →  ment For LinkedIn's Endorse⟪ments⟫⏎⏎  (0.59, h0)
- ep! 」⏎⏎I could hear another⟦ voice⟧  →   as if it was ringing right⟪ inside⟫ my  (0.28, h0)
-  Charlie Riedel (AP)⏎⏎New⟦ research⟧  →  New Research⟪ Links⟫   (0.81, h0)
-  is part of a build-up of US⟦ military⟧  →   increases the 250 US military⟪ operatives⟫ now  (0.41, h0)
- , every weight is gyno nipples⟦ fat⟧  →  Gyno nipples fat⟪ inverted⟫⏎⏎  (0.88, h0)
-  internet video, has partnered with Martell⟦ Brothers⟧  →  2012 -- Martell Brothers⟪ Studios⟫,  (0.69, h0)

#### L14 kv0 c125 (head h1) — work 0.026, rate 0.480 | cos(k, init)=0.02, cos(q, init)=-0.01, cos(k, q)=+0.00

**Lens reads (trained; init in parentheses):**

- `key S`:  am ·  car · m ·  was ·  is ·  ad ·  an ·  a  *(init: bes ·  probe ·  probes ·  proposal ·  epith)*
- `key S_z`: <i ·  ad · , · m · (dot · * ·   · .  *(init: bes ·  probes ·  probe ·  proph · filled)*
- `key R`: âm ·  &# · \u200b\n\n · ITER · ât ·  fucking · \ufeff · \\_  *(init: uche · aland · 式 · rets · %%%)*
- `key R_z`: âm · ITER ·  fucking · atro · ât · )=" · î ·  sheer  *(init: %%% · uche · aland · medical · şt)*
- `query S`: OV · _DOC · Vol · ORG · Arn · Ev · Org · SV  *(init: -g · _g · \tG · reg · arguments)*
- `query S_z`: _DOC · ORG · OV · _Mod · Arn · Org · Jump · Vol  *(init: -reg · reg · Gs · _long ·  Battle)*
- `query R`: 1 · in ·  There · ES · 3 ·  This · 5 · 2  *(init: pc · onde · ate · plate · mant)*
- `query R_z`:  There · ES · in · 1 · ist ·  This ·  from ·  deserialize  *(init: pc · plate ·  Pun · onde ·  PC)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  and we both had a vision to change the world⟪.⟫ Then we
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- Site Menu ▼⏎⏎Crimes Against Tourists⟪⏎⏎⟫Guide No
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •
-  response. So you get both. Lucky you.⟪ (⟫edit:

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , Free Speech, and Other Things People⟦ Don⟧  →  Skip to main content⏎⏎⟪Are⟫ you  (0.24, h1)
-  Immunol Immunopathol 70,⟦177⟧  →   al and social consequences. CHAPTER⟪ ⟫20  (0.18, h1)
- dhi ("concentration") meditation practices⟦.[⟧  →   effortlessly for hours on end.[⟪1⟫]  (0.51, h1)
- isu Chuugaku — solarblade @⟦ ⟧  →  ai January 19, ⟪201⟫3  (0.47, h1)
- artmentalization⏎⏎Academic article⏎⟦ ⟧  →   and control of proteostasis⟪⏎⏎⟫Each  (0.11, h1)
- 15 '13 at 12:14⟦⏎⏎⟧  →  ⟪Take⟫ the  (0.21, h1)

#### L14 kv0 c127 (head h1) — work 0.024, rate 0.481 | cos(k, init)=-0.04, cos(q, init)=-0.02, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  car ·  ad · m ·  bee ·  m ·  am ·  an ·  was  *(init:  appropriately · portunity ·  opportunities ·  overcome ·  appropriate)*
- `key S_z`:  ad · <i · m · , · . · ’ · ' ·  и  *(init: portunity ·  Hose ·  sponge ·  overcome · .setProperty)*
- `key R`: âm · \u200b\n\n · ITER ·  &# · \ufeff · ât ·  fucking · ––  *(init: ть · aland · ourg ·  eyed · uche)*
- `key R_z`: âm · ITER ·  fucking · atro · )=" · ât · (er · \u200b\n\n  *(init: ть · %%% ·  eyed · ourg · aland)*
- `query S`:  largely ·  arguably ·  ultimately ·  wholly ·  frankly ·  abound ·  basically ·  vastly  *(init: _b · .B · ARG · (B · .G)*
- `query S_z`:  technically ·  virtually ·  personally ·  foliage ·  theoretically ·  potentially ·  entirely ·  ultimately  *(init: ARG · ALLENG · Read · avel ·  ROUT)*
- `query R`:  imp ·  conc ·  pret ·  dis ·  bl ·  thr ·  cross ·  setting  *(init: ate · cope ·  Bride ·  Futures · inden)*
- `query R_z`:  imp ·  conc ·  thr ·  setting ·  dis ·  cross ·  bl ·  present  *(init: ate ·  Bride · cope ·  ga · PAT)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  and we both had a vision to change the world⟪.⟫ Then we
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- Site Menu ▼⏎⏎Crimes Against Tourists⟪⏎⏎⟫Guide No
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •
-  of the command sends shivers down their spines⟪.⟫ They ⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  cry, “Defund the police,”⟦ are⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.13, h1)
-  the key. As a positive note on⟦ how⟧  →   breast growth⏎⏎Physiologic⟪ g⟫yn  (0.08, h1)
-  with a simple click, seems too facile⟦ to⟧  →   Fast — An Endorsement⟪ For⟫ LinkedIn  (0.30, h1)
- who’s not even a main character as⟦ more⟧  →   to the series and is about⟪ Rock⟫ Lee  (0.14, h1)
-  countries.⏎⏎Venezuelan President Chavez⟦ is⟧  →  Venezuelan President Chavez⟪ is⟫ clear  (0.15, h1)
- 5: My First Sortie⏎⏎We⟦ are⟧  →   My First Sortie⏎⏎We⟪ are⟫ finally  (0.20, h1)

### L14 kv1

#### L14 kv1 c121 (head h3) — work 0.070, rate 0.534 | cos(k, init)=-0.00, cos(q, init)=0.06, cos(k, q)=+0.37

**Lens reads (trained; init in parentheses):**

- `key S`:  colourful ·  décor ·  HUGE ·  badass ·  blockbuster ·  GDPR ·  colorful ·  centerpiece  *(init:  flame · 92 ·  pt ·  rage · jet)*
- `key S_z`:  décor · underscore ·  IMG ·  lors ·  CSV ·  GDPR ·  absl ·  reloc  *(init:  pronto ·  Wy ·  wy · clr · jet)*
- `key R`: \xa0 · \xa0\n · \u200b\n\n ·  &# · &# · \ufeff · \xa0\xa0 · ––  *(init: gether · indsight · ″ · ———————————————— ·  seperate)*
- `key R_z`: \xa0 · \u200b\n\n · \xa0\n · –– · \ufeff · \xa0\xa0 · &# ·  \xa0 \xa0 \xa0 \xa0  *(init:  seperate · –and · ———————————————— ·  separate · indsight)*
- `query S`: _DOC · !!!! ·  Videos · Videos · _emb · OV · !!!!\n\n · _Password  *(init:  supposedly ·  Ironically ·  ostensibly ·  onslaught ·  hopefully)*
- `query S_z`: _DOC · .Results · Jump · WORDS · Videos ·  Videos · _emb · ToggleButton  *(init:  intellig ·  numbering ·  jed ·  keyst ·  Lotus)*
- `query R`:  with ·  besides ·  from · 1 ·  along ·  as ·  based · in  *(init: -about · ," · zug · ;" · -how)*
- `query R_z`:  from ·  with ·  as ·  besides ·  along ·  and ·  in ·  based  *(init: -about · ," · -how · ;" · /material)*

**Top keys:**

- im⏎Translated by: Aoitenshi⏎⏎⟪«⟫ Prev Chapter
-  hunters are far more likely to endorse others. There⟪â⟫€™s
-  The truth is, it was a long time coming⟪ --⟫ his racism
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- ., localized vs. multistate clusters). Even⟪ <⟫100%
-  in their body? ⏎⏎Without a police presence⟪–⟫without an
- oco and Susser have fueled speculation about where growth⟪--⟫both through
-  Internet. Banners, pop-ups, dubious email⟪ …⟫ all spam

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  like "expert" and "guru⟦"⟧  →   likely to endorse others. There⟪â⟫€™  (0.76, h3)
- Private Actors, Who Can Do Whatever They⟦ Want⟧  →   his loss of "free speech⟪."⏎⏎⏎⟫Yeah  (0.49, h3)
-  police,” are not thinking rationally at⟦ all⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.88, h3)
-  in a bit of a bad mood right⟦ now⟧  →   are finally doing something evil-like⟪.⏎⏎⏎⟫It  (0.68, h3)
- 3. Valuation methods can yield different⟦ numbers⟧  →  Read time: 3 minutes⟪⏎⏎⏎⟫As  (0.29, h3)
-  what I call the action/activity conund⟦rum⟧  →   joys of a Christmas to come⟪?⏎⏎⏎⟫Of  (0.53, h3)

#### L14 kv1 c62 (head h3) — work 0.067, rate 0.534 | cos(k, init)=0.12, cos(q, init)=0.28, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`:  colourful ·  HUGE ·  badass ·  blockbuster ·  GDPR ·  angst · ‘s ·  décor  *(init:  environments ·  environment ·  circumstances ·  environmental · Environmental)*
- `key S_z`:  décor ·  wordpress ·  GDPR ·  “… ·  IMG ·  colourful · underscore ·  testimon  *(init:  environments ·  circumstances · .events ·  environment · _EVENTS)*
- `key R`: \xa0 · \xa0\n · \u200b\n\n · \ufeff · \xa0\xa0 ·  &# · &# ·  \xa0 \xa0 \xa0 \xa0  *(init: .\n\n · ’.\n\n · *\n\n · .*\n\n · .’\n\n)*
- `key R_z`: \xa0 · \u200b\n\n · \xa0\n · –– · \ufeff · \xa0\xa0 ·  ($( ·  \xa0 \xa0 \xa0 \xa0  *(init: .\n\n · ’.\n\n · .’\n\n · '.\n\n · .*\n\n)*
- `query S`:  largely ·  arguably ·  ultimately ·  frankly ·  abound ·  basically ·  wholly ·  certainly  *(init:  squarely ·  abound ·  largely ·  decidedly ·  understandably)*
- `query S_z`:  technically ·  certainly ·  entirely ·  theoretically ·  absolutely ·  essentially ·  periodically ·  virtually  *(init:  mañana ·  mysteries ·  watershed ·  afterward ·  signaled)*
- `query R`:  either ·  pret ·  imp ·  both ·  conc ·  almost ·  thr ·  unf  *(init:  – ·  — · —in · —a · —the)*
- `query R_z`:  either ·  imp ·  conc ·  pret ·  both ·  thr ·  almost ·  just  *(init:  – ·  — · —not · —in · —a)*

**Top keys:**

-  hunters are far more likely to endorse others. There⟪â⟫€™s
- ., localized vs. multistate clusters). Even⟪ <⟫100%
-  The truth is, it was a long time coming⟪ --⟫ his racism
- im⏎Translated by: Aoitenshi⏎⏎⟪«⟫ Prev Chapter
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- oco and Susser have fueled speculation about where growth⟪--⟫both through
-  in their body? ⏎⏎Without a police presence⟪–⟫without an
- This is the start of the US-China trade war⟪ Us⟫ china trade

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  people who invite me to connect on LinkedIn⟦ because⟧  →   likely to endorse others. There⟪â⟫€™  (0.95, h3)
-  alone, with only our resourcefulness,⟦ and⟧  →   ⏎⏎Without a police presence⟪–⟫without  (0.53, h3)
-  even a slight chance of speech protection would⟦ be⟧  →   his loss of "free speech⟪."⏎⏎⏎⟫Yeah  (0.33, h3)
- -gravitas that has the added irrit⟦ant⟧  →   Doherty is also going⟪ --⟫ score  (0.63, h3)
- , so a few folks were just sitting⟦ around⟧  →   you will always have with you⟪ ...⟫ "  (0.31, h3)
-  if you’ve ever been poor, you⟦ know⟧  →  ACK TV unit. ($50⟪)⏎⏎⏎⟫   (0.36, h3)

#### L14 kv1 c36 (head h3) — work 0.040, rate 0.551 | cos(k, init)=0.12, cos(q, init)=0.18, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  🙂\n\n ·  décor ·  🙂 · ….. ·  “… · ‘s ·  colourful ·  HUGE  *(init:  [\n\n · (h · (use · '\r\n\r\n · (sh)*
- `key S_z`: …… ·  IMG · …” ·  … ·  décor · _cfg ·  Javascript ·  ____  *(init:  [\n\n ·  (\n\n · (\n\n · (use ·  [)*
- `key R`: \xa0 · \u200b\n\n · \xa0\n · \xa0\xa0 · &# · \ufeff · –– ·  \xa0 \xa0  *(init: )\n\n · ...)\n\n · \n\n · ')\n\n · igure)*
- `key R_z`: \xa0 · \u200b\n\n · –– ·  \xa0 \xa0 · \xa0\xa0 · \xa0\n ·  based ·  ($(  *(init: )\n\n · ')\n\n · \n\n · ...)\n\n · **\n\n)*
- `query S`: @\n\n · ('@ · Golden · !!!\n\n · Dyn ·  Nordic · !!\n\n · 655  *(init:  highlighting ·  aka ·  spotlight ·  Spotlight ·  highlights)*
- `query S_z`: ('@ · INTR · ective · _sep · -decoration ·  Ф · amon · Dyn  *(init:  abbrev ·  pct ·  SOURCE ·  Inline ·  Bridge)*
- `query R`: likes · ———— ·  commencement ·  ///< · /** ·  respective · /* ·  商  *(init: \xa0 · ...\n\n · \xa0\n · ...)\n\n · …\n\n)*
- `query R_z`: /** · likes ·  /** · /* ·  ///< ·  commencement · Pending ·  continuation  *(init: ...\n\n · \xa0 · ...)\n\n · …\n\n · \xa0\n)*

**Top keys:**

-  in their body? ⏎⏎Without a police presence⟪–⟫without an
-  The truth is, it was a long time coming⟪ --⟫ his racism
-  Internet. Banners, pop-ups, dubious email⟪ …⟫ all spam
- im⏎Translated by: Aoitenshi⏎⏎⟪«⟫ Prev Chapter
-  hunters are far more likely to endorse others. There⟪â⟫€™s
- oco and Susser have fueled speculation about where growth⟪--⟫both through
- . More importantly, understand that managing a data portfolio⟪–⟫muchlike
-  or our government. This process will likely take decades⟪ –⟫ but it

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎Dharma wheel 1⏎⏎Sam⟦atha⟧  →  ⏎Nirvāna⟪ ·⟫ Three  (0.30, h3)
-  someone peppers their profile with words like "⟦expert⟧  →   likely to endorse others. There⟪â⟫€™  (0.54, h3)
-  section, I found this adjustable A-⟦Frame⟧  →  ACK TV unit. ($50⟪)⏎⏎⏎⟫   (0.24, h3)
-  deprivation⏎Heavy metal toxicity⏎⏎Less Well⟦-known⟧  →  Causes of Schizophrenia⟪ –⟫ well  (0.72, h3)
-  specific conditions are met.⏎⏎Blah,⟦ blah⟧  →  , pop-ups, dubious email⟪ …⟫ all  (0.63, h3)
-  is unwilling to work shall not eat.'⟦ "⟧  →   always have with you ... "⟪ --⟫ Matthew  (0.62, h3)

#### L14 kv1 c124 (head h3) — work 0.040, rate 0.623 | cos(k, init)=0.02, cos(q, init)=0.06, cos(k, q)=-0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  🙂\n\n ·  🙂 ·  😉\n\n ·  HUGE ·  ## ·  cuz ·  ppl ·  thru  *(init:  medications ·  Montgomery · ("- ·  PROGRAM · \tvalues)*
- `key S_z`:  🙂\n\n ·  🙂 ·  {}\\ ·  ## ·  ~/ ·  $('# · ...\\ ·  absl  *(init: 至 ·  ("< ·  <-- · _CERT · ="<)*
- `key R`:  \u200b\u200b ·  the ·  another ·  a · ** ·  an · \u200b\n\n · &#  *(init: systems · s · ió · irse ·  \\\n\n)*
- `key R_z`:  \u200b\u200b ·  the ·  such ·  everyone ·  another ·  being ·  an ·  a  *(init: systems · friends ·  {\\\n ·  \\\n\n ·  "+")*
- `query S`:  a ·  an ·  A ·  the ·  my ·  his ·  The · \ta  *(init: """\r\n\r\n · ()))\n\n · ')\r\n\r\n · ")\r\n\r\n · })\r\n\r\n)*
- `query S_z`: a ·  a · , ·  A · : ·  an · ) ·  the  *(init: appen · arena · ăm · anche · atum)*
- `query R`: ...\n\n\n · reas · …\n\n\n ·  the ·  certain · /from ·  …\n\n · …)  *(init:  \\ ·  $\\ ·  \\\\ · \\ · \\t)*
- `query R_z`: reas · /from · rogen ·  certain · …\n\n\n · tems · /of · /or  *(init:  \\ ·  $\\ ·  \\\\ · \\ · \\t)*

**Top keys:**

- ., localized vs. multistate clusters). Even⟪ <⟫100%
- im⏎Translated by: Aoitenshi⏎⏎⟪«⟫ Prev Chapter
-  Internet. Banners, pop-ups, dubious email⟪ …⟫ all spam
-  hunters are far more likely to endorse others. There⟪â⟫€™s
-  in their body? ⏎⏎Without a police presence⟪–⟫without an
-  St. Louis. The different counties and incorporated areas⟪ …⟫ everyone had
-  rest of Mark 14:7 reads: "⟪ ...⟫ and you
-  $34 billion worth of US goods, including.⟪ Forex⟫ statistics.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  people who invite me to connect on LinkedIn⟦ because⟧  →   likely to endorse others. There⟪â⟫€™  (0.95, h3)
- We said that the argument was made,⟦ but⟧  →   the coming days, starting with⟪ ...⏎⏎⟫Does  (0.33, h3)
- :21⏎⏎    And the story continues⟦.⟧  →  -10 15:11⟪⏎⏎⟫     (0.27, h3)
-  is a fraction of what we could face⟦ if⟧  →   to continue to grow if we⟪ dont⟫ do  (0.62, h3)
- ’s not even a main character as more⟦ as⟧  →   @ 6:12 am⟪⏎⏎⏎⟫Track  (0.40, h3)
-  glare and sway of simply being an activity⟦?⟧  →   joys of a Christmas to come⟪?⏎⏎⏎⟫Of  (0.23, h3)

### L14 kv2

#### L14 kv2 c77 (head h5) — work 0.036, rate 0.486 | cos(k, init)=0.27, cos(q, init)=0.30, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  rampant ·  lofty ·  pervasive ·  mainstream ·  bigot ·  flawless ·  wildly ·  petty  *(init: High · high ·  High ·  high · Low)*
- `key S_z`:  Petty ·  bigot ·  deluxe ·  lighter ·  maximal ·  lofty ·  supreme ·  scant  *(init: high · High · .High · .high ·  High)*
- `key R`:  &# ·  `` · &# · \x08 · \text · `` · \xa0 ·  \\$  *(init: ening · (er · ened · -hearted · /high)*
- `key R_z`:  &# ·  `` · ё · \text · \x08 · `` ·  \\$ ·  ``(  *(init: (er · ening · /small · ened · -hearted)*
- `query S`:  historic ·  exotic ·  Historic · golden ·  promotional · Fatal ·  golden ·  cooperative  *(init:  freaking ·  downright ·  basically ·  abound ·  looming)*
- `query S_z`: national · 934 · intage · tring · Fatal ·  promotional · secondary · Critical  *(init: 稍 ·  whatever ·  above ·  Typical ·  masih)*
- `query R`: verts ·  prediction ·  defence ·  respective ·  successive ·  permanent ·  defense ·  continuation  *(init:  Small ·  Large ·  small ·  Big ·  Petty)*
- `query R_z`:  prediction ·  continuation ·  defence · verts ·  defense ·  occurrence ·  permanent ·  successive  *(init:  Small ·  Large ·  small ·  Big ·  Petty)*

**Top keys:**

- Find a Lawyer⏎⏎More Options⏎⏎Donald Sterling,⟪ Free⟫ Speech,
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
- 4th Birthday!⏎⏎On April 1st,⟪ little⟫ Miss Gr
-  the article. I definitely do think solar energy and⟪ tiny⟫ houses go
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  year’s Master of Man, hence the similar title⟪.sm⟫oke⏎⏎
- . Specifically how propaganda is the central means by which⟪ totalitarian⟫ regimes control

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  luna) is a lime-green,⟦ Near⟧  →  ) is a lime-green,⟪ Near⟫ctic  (0.79, h5)
-  Lawyer⏎⏎More Options⏎⏎Donald Sterling,⟦ Free⟧  →  More Options⏎⏎Donald Sterling,⟪ Free⟫ Speech  (0.55, h5)
-  I know. Everyone is living together at⟦ Fraser⟧  →   know. Everyone is living together⟪ at⟫ Fraser  (0.47, h5)
-  you!⏎⏎So You Think You Want A⟦ Solar⟧  →   It turns out that this solar⟪ tiny⟫ house  (0.76, h5)
-  got bought out. In our case of⟦ circa⟧  →   out. In our case of⟪ circa⟫   (0.23, h5)
- , our local seafood supplier, is located⟦ in⟧  →   local seafood supplier, is located⟪ in⟫ Oak  (0.49, h5)

#### L14 kv2 c100 (head h5) — work 0.034, rate 0.566 | cos(k, init)=-0.02, cos(q, init)=0.26, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  mainstream ·  mild ·  mainly ·  hardcoded ·  major ·  overly ·  basically ·  pure  *(init: Wonder · Witness ·  wonders ·  Wonder ·  Witness)*
- `key S_z`:  fullName ·  hardcoded · Simple ·  Mild ·  deepcopy ·  fullPath ·  mild ·  Simple  *(init: Wonder ·  wonders · Witness · .getNumber ·  Witness)*
- `key R`:  &# ·  enough · &# · `` · mo · ebin ·  \\$ · ily  *(init: antan · graf · zia · llen · LY)*
- `key R_z`:  enough · ebin · mo ·  &# · Enough · faction · /max · ữ  *(init: antan · graf · zia · llen · ław)*
- `query S`:  a ·  an ·  the ·  A ·  its ·  your · ) ·  their  *(init:  HUGE ·  horrific ·  Typical · ™ ·  Possible)*
- `query S_z`: , · ) ·  - ·  a ·  • · • · a · "  *(init:  Scientific ·  original · ™ · original ·  EMPTY)*
- `query R`: reas · /or · /from · rogen · rog · upon ·  optionally · phans  *(init:  Big ·  ..."\n\n ·  Fresh ·  Seven · oooooooo)*
- `query R_z`: /or · rogen · reas · /from · tems · rog ·  optionally · /of  *(init:  Big ·  ultra ·  determin ·  Whole ·  ..."\n\n)*

**Top keys:**

-  the article. I definitely do think solar energy and⟪ tiny⟫ houses go
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
- 4th Birthday!⏎⏎On April 1st,⟪ little⟫ Miss Gr
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
-  with Regina’s Public and Catholic school boards to provide⟪ basic⟫ military training
- Find a Lawyer⏎⏎More Options⏎⏎Donald Sterling,⟪ Free⟫ Speech,
-  and trying to build a team that is meant for⟪ vintage⟫-era hockey

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of making this decision?⏎⏎The Realities⟦ of⟧  →  ⏎⏎Part of the appeal of⟪ tiny⟫ houses  (0.34, h5)
-  it. The general consensus should then be⟦;⟧  →   Safety Council’s data state that⟪ raw⟫ eggs  (0.37, h5)
-  launch of their Indiegogo project⟦ for⟧  →  Crowdfunding Project to Make⟪ Better⟫ Youtube  (0.83, h5)
-   • Soya Isoflavones⟦ and⟧  →  avones⏎⏎Dosage and⟪ best⟫ time  (0.37, h5)
-  Manitoba, and Ontario, told reporters,⟦ “⟧  →   and Catholic school boards to provide⟪ basic⟫ military  (0.16, h5)
-  here, four nits to pick:⏎⏎⟦ ⟧  →   four nits to pick:⏎⏎⟪ ⟫   (0.13, h5)

#### L14 kv2 c13 (head h5) — work 0.031, rate 0.575 | cos(k, init)=0.06, cos(q, init)=0.04, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`:  mild ·  mainstream ·  mainly ·  hardcoded ·  major ·  HUGE ·  overly ·  basically  *(init: 250 ·  properties · Rep · Jacob · Concept)*
- `key S_z`:  fullName ·  Mild · _simple ·  fullPath ·  hardcoded ·  deepcopy ·  mild · Simple  *(init: _conversion · /contact · _depend · .attributes · ADING)*
- `key R`:  enough ·  &# ·  the ·  either · &# ·  some · mo ·  a  *(init:  primarily ·  predominantly ·  mainly ·  solely · ically)*
- `key R_z`:  enough · faction · ebin · mo · Enough ·  such ·  either · ener  *(init:  primarily ·  predominantly ·  mainly ·  solely ·  exclusively)*
- `query S`:  PURE · nickname · _simple ·  bastard ·  Nordic ·  Intern ·  medieval ·  mundane  *(init:  mathematics ·  extents ·  entirety ·  implications ·  coursework)*
- `query S_z`: _simple · FullName ·  fullName ·  TEMP ·  dolore · PURE ·  Spart ·  doubled  *(init:  filePath ·  fullName · FullName · .Language ·  EAST)*
- `query R`: , · / · - · ( · 's · : · -type · /s  *(init:  primarily ·  mainly ·  principally ·  mostly ·  chiefly)*
- `query R_z`: , · / · /m · /s · : · ( · - · .  *(init:  primarily ·  mainly ·  mostly ·  principally ·  specifically)*

**Top keys:**

-  the article. I definitely do think solar energy and⟪ tiny⟫ houses go
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
- 4th Birthday!⏎⏎On April 1st,⟪ little⟫ Miss Gr
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
- atari⏎⏎Would love a comment every so often⟪ <<⟫⏎⏎Sh
- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
-  with Regina’s Public and Catholic school boards to provide⟪ basic⟫ military training
-  p.63], we ran a story on rising⟪ multiples⟫. Along

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a Solar-Powered Tiny House⏎⏎⟦Solar⟧  →   It turns out that this solar⟪ tiny⟫ house  (0.24, h5)
-  review by Maier et al provides a⟦ window⟧  →  10⏎Minimum option price⏎⏎⟪How⟫ does  (0.35, h5)
-  up being for weeks.⏎⏎A couple of⟦ beginner⟧  →   for weeks.⏎⏎A couple of⟪ beginner⟫ exercises  (0.32, h5)
- 2,000 incentive for participating in Co⟦op⟧  →   who complete the new Canadian Army⟪ Primary⟫ Reserve  (0.54, h5)
-  reposted it below.⏎⏎  • So⟦ya⟧  →  S⟪oya⟫ Iso  (0.31, h5)
-  even a main character as more as side⟦ main⟧  →   main character as more as side⟪ main⟫).  (0.68, h5)

#### L14 kv2 c122 (head h5) — work 0.025, rate 0.483 | cos(k, init)=0.03, cos(q, init)=0.02, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  rampant ·  lofty ·  vastly ·  pervasive ·  squarely ·  mainstream ·  largely ·  sheer  *(init:  procedure ·  parameter ·  funds ·  funding ·  procedures)*
- `key S_z`:  Petty ·  deluxe ·  bigot ·  lofty ·  maximal ·  simplex ·  imperfect ·  pristine  *(init:  funds ·  Funds ·  afforded ·  allot · 区)*
- `key R`:  &# ·  `` · &# · \text · \xa0 · \x08 · `` ·  â  *(init: ials · ese · ides · “But · but)*
- `key R_z`:  &# ·  `` · \text · &# ·  â · \x08 · ё ·  ’  *(init: “But · ials · ese · ides ·  <>\n)*
- `query S`: !!!! ·  wasn ·  werd ·  loudly ·  blindly ·  AGAIN ·  soon ·  mostly  *(init: """\r\n\r\n · """\n · ')\r\n\r\n · """\n\n · ])\r\n\r\n)*
- `query S_z`:  perché ·  ahora ·  Wouldn · .How ·  Wells ·  Isn ·  loops ·  AGAIN  *(init: Wer · -know · _OM · FO · _SELF)*
- `query R`:  the ·  either ·  a ·  neither ·  both ·  being ·  repeatedly ·  besides  *(init: .partial ·  incomplete ·  homo · Incomplete ·  partial)*
- `query R_z`:  at ·  being ·  repeatedly ·  either ·  taken ·  besides ·  considering ·  around  *(init:  Exactly ·  partial ·  partially ·  incomplete · .partial)*

**Top keys:**

- Find a Lawyer⏎⏎More Options⏎⏎Donald Sterling,⟪ Free⟫ Speech,
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
- 4th Birthday!⏎⏎On April 1st,⟪ little⟫ Miss Gr
- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  year’s Master of Man, hence the similar title⟪.sm⟫oke⏎⏎
-  the article. I definitely do think solar energy and⟪ tiny⟫ houses go
- anta military base in Ecuador from 18 September,⟪ the⟫ US has

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .⏎⏎To the Editor: Gupta et al⟦.⟧  →   the Editor: Gupta et al⟪.⟫ raise  (0.33, h5)
-  Studios⏎Martell Brothers Studios, LLC⟦ is⟧  →  ell Brothers Studios, LLC is⟪ pleased⟫ to  (0.17, h5)
-  et al provides a window on this exciting⟦ area⟧  →   20 EMOTION 529⟪ Binary⟫ options  (0.29, h5)
- 20:21⏎⏎    And the story⟦ continues⟧  →  21⏎⏎    And the story⟪ continues⟫.  (0.22, h5)
-  off in the direction of the news tower⟦.⏎⟧  →  Joeyray's Bar⏎⟪Prev⟫   (0.55, h5)
-  Canadian Army Reserve, which the Canadian military⟦ describes⟧  →   who complete the new Canadian Army⟪ Primary⟫ Reserve  (0.31, h5)

### L14 kv3

#### L14 kv3 c121 (head h6) — work 0.057, rate 0.498 | cos(k, init)=0.06, cos(q, init)=0.02, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  swarm ·  blockbuster ·  pervasive ·  soup ·  psychedelic ·  Swarm ·  mast ·  warp  *(init:  Mental · _VIRTUAL ·  Licensing · PX ·  Ninth)*
- `key S_z`:  Mast ·  mast · >{{ ·  Rosa ·  warp ·  sweeps ·  Pascal ·  Whit  *(init: edBy · IDEO ·  Licensing ·  Mental ·  Institutes)*
- `key R`:  &# · \x08 · \u200b\n\n ·  \\$ ·  `` · –– · â · &#  *(init: enticate · bind · lopedia · iliary · usan)*
- `key R_z`:  &# · \x08 · –– · â ·  ($( ·  \\$ · ё ·  ’  *(init: bind · enticate · lopedia · _Controller · ersen)*
- `query S`:  largely ·  arguably ·  frankly ·  vastly ·  wholly ·  ultimately ·  abound ·  solely  *(init:  animals ·  monsters ·  camera ·  music ·  movie)*
- `query S_z`:  bile ·  weaving ·  palate ·  weave ·  curtain ·  taper ·  pantry ·  wage  *(init:  Music ·  Characters ·  cameras ·  cards ·  Cards)*
- `query R`:  either ·  overs ·  setting ·  bl ·  unf ·  thr ·  almost ·  imp  *(init: ett ·  audition · abilit · aina · anten)*
- `query R_z`:  setting ·  overs ·  either ·  thr ·  unf ·  almost ·  bl ·  immediately  *(init:  receptive · guid · ynthesis ·  onload · SEE)*

**Top keys:**

- . Finally, it provides a number of measures your⟪ agency⟫ can take
-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- fy everyone if you're going to be a family⟪ restaurant⟫. It
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
-  and it helps that they've known each other for⟪ ⟫11 years
- SBWIRE) -- 12/26/⟪201⟫2 --

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Warrior Works, a project to provide⟦ veterans⟧  →   Works, a project to provide⟪ veterans⟫ with  (0.87, h6)
- To the Editor: Gupta et al.⟦ raise⟧  →  cherichia coli Cluster Evaluation⟪⏎⏎⟫C  (0.20, h6)
-  willingness of restaurants to bring kids in has⟦ improved⟧  →   families." Family dining has changed⟪ dram⟫ati  (0.38, h7)
-  outlook for the year, even while caution⟦ing⟧  →   Stories Of The Week (August⟪ ⟫3  (0.14, h6)
-  Christmas and never really delivering, with higher⟦ education⟧  →   never really delivering, with higher⟪ education⟫ experiencing  (0.65, h7)
-  for participating in Coop the program is⟦ primarily⟧  →  .⏎⏎The $2,000⟪ incentive⟫ for  (0.22, h6)

#### L14 kv3 c91 (head h7) — work 0.050, rate 0.490 | cos(k, init)=0.33, cos(q, init)=0.32, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  swarm ·  blockbuster ·  pervasive ·  psychedelic ·  voyeur ·  soup ·  warp ·  stew  *(init: ‘s ·  freaking ·  amidst ·  eclectic ·  notoriously)*
- `key S_z`:  Mast ·  Rosa · >{{ ·  mast ·  warp ·  Scalar ·  Whit ·  fiat  *(init:  Rather · ‘s · rather ·  adopt ·  Hass)*
- `key R`:  &# · \x08 ·  `` ·  \\$ · &# · \u200b\n\n · \\_ · ?\n\n\n\n  *(init: ️ · vinc ·  &# · <strong · \x08)*
- `key R_z`:  &# · \x08 ·  ($( ·  \\$ · \\_ ·  `` ·  erectile · ё  *(init: ️ ·  &# · vinc · \x08 · <strong)*
- `query S`: @\n\n · \u200b\n\n ·         \r\n\r\n · ♪\n\n ·             \n\n · __\n\n · !!!\n\n ·         \n\n  *(init:  freaking ·  badass ·  squarely ·  arguably ·  looming)*
- `query S_z`: EXPR · opa · INTR · Activ · Hom · Dyn · amon · @[  *(init:  mojo ·  Forbes ·  propio ·  bumper ·  domaine)*
- `query R`:  respective ·  commencement ·  ensuing ·  requisite ·  occurrence · verts · well ·  prediction  *(init: \u200c ·  cbd · ?\n\n\n\n · \u200b · <br)*
- `query R_z`:  prediction ·  respective ·  occurrence · tod ·  commencement ·  生命周期 ·  violation · /Delete  *(init: \u200c ·  cbd · \u200b · ?\n\n\n\n · <br)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- . Finally, it provides a number of measures your⟪ agency⟫ can take
-  social consequences. CHAPTER 20 EMOTION 529⟪ Binary⟫ options 
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
-  continue the series on game writing on Wednesday, yet⟪ Chuck⟫ Wendig
-  legal issue and/or a location⏎⏎Find a Lawyer⟪⏎⏎⟫More Options
- fy everyone if you're going to be a family⟪ restaurant⟫. It

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Esq. on April 29,⟦ ⟧  →  . on April 29,⟪ ⟫201  (0.49, h6)
-  their academic and athletic achievements. Additionally,⟦ the⟧  →  ⟪Restaurant⟫ Development  (0.30, h6)
- LAN IP Address" –  Matt Jun⟦ ⟧  →   Address" –  Matt Jun⟪ ⟫4  (0.58, h6)
- . This is what the police represent.⏎⏎⟦The⟧  →  Why “Defund the⟪ Police⟫”  (0.25, h6)
-  burrp, I mean thank you,⟦ Indian⟧  →   2008⏎⏎Why Indian⟪ Idol⟫   (0.70, h7)
-  complete. After hatching, the cater⟦pill⟧  →   After hatching, the cater⟪pill⟫ars  (0.71, h6)

#### L14 kv3 c14 (head h7) — work 0.047, rate 0.464 | cos(k, init)=0.12, cos(q, init)=0.37, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  psychedelic ·  blatantly ·  badass ·  cartel ·  jihadist ·  blockbuster ·  artillery ·  Busty  *(init: 940 ·  pursuit ·  Molly ·  Luna · )\n\n\n\n\n\n\n\n)*
- `key S_z`:  plywood ·  torpedo ·  volcanic ·  Shiite ·  cartel ·  spinal ·  lexer ·  Firmware  *(init:  Osw ·  Rutgers ·  Ebook ·  diplomacy ·  qemu)*
- `key R`: ?\n\n\n\n ·  &# · /OR · 수 ·  babe ·  rumours · /oct · estring  *(init: -sama · incerely · setCurrent ·  anytime ·  Otherwise)*
- `key R_z`: 수 · ?\n\n\n\n ·  babe · estring · /oct · =bool ·  dun ·  rumours  *(init: incerely · -sama · setCurrent ·  Otherwise ·  anytime)*
- `query S`:  largely ·  abound ·  arguably ·  mainly ·  purely ·  obviously ·  solely ·  somehow  *(init:  freaking ·  abound ·  arguably ·  somehow ·  looming)*
- `query S_z`:  several ·  absolutely ·  obviously ·  technically ·  possibly ·  behind ·  Absolutely ·  apparently  *(init:  speculative · contained ·  rapport ·  QPixmap ·  onwards)*
- `query R`:  the ·  non ·  res ·  one ·  two ·  foreign ·  natural ·  three  *(init:  the · і · ouce · ITA · 【)*
- `query R_z`:  the ·  non ·  res ·  two ·  one ·  natural ·  three ·  foreign  *(init:  the · і · ouce · 【 ·  General)*

**Top keys:**

-  • Drill⏎⏎Total Cost: $140⏎⏎C⟪ubby⟫ inspiration⏎⏎
-  "Tru Society" and their clothing line "⟪Auf⟫stand".
-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This
-  social consequences. CHAPTER 20 EMOTION 529⟪ Binary⟫ options 
- . Wampler, PhD⏎In Creole⟪ kap⟫ab 
-  you? Probably you were under the influence of a⟪ Uran⟫us transit
- 20:21⏎⏎    And the story continues.⟪ ♥⟫Listening to
- . They ⏎      hope that one day, the⟪ QB⟫.EXE

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .⏎⏎    Soya Isoflavones⟦ are⟧  →  Soya Isofl⟪av⟫ones  (0.11, h7)
-  Calgary Kingston hockey phenom has been tapped⟦ as⟧  →  ary Duff.⏎⏎The Calgary⟪ Kingston⟫ hockey  (0.23, h7)
-  with two performances, Pepsi producers reached out⟦ to⟧  →   imagination. Tru Def and⟪ Trev⟫oy  (0.28, h7)
- ’s not even a main character as more⟦ as⟧  →  ! Here We Go! Rock⟪ Lee⟫/O  (0.16, h7)
- innaeus, 1758)⏎⏎⟦The⟧  →    (Redirected from⟪ Luna⟫ moth  (0.27, h7)
-  was not only efficient but was also effective⟦ in⟧  →   economic efficiency for the company.⟪ Guill⟫ermo  (0.09, h7)

#### L14 kv3 c101 (head h7) — work 0.039, rate 0.469 | cos(k, init)=0.12, cos(q, init)=0.12, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  psychedelic ·  badass ·  blatantly ·  jihadist ·  cartel ·  Viktor ·  artillery ·  psychiatric  *(init:  everybody ·  splitted ·  somebody ·  utilise · _customer)*
- `key S_z`:  plywood ·  torpedo ·  spinal ·  volcanic ·  cartel ·  Shiite ·  ballistic ·  lexer  *(init:  splitted · _customer · (customer ·  Emit · [item)*
- `key R`: ?\n\n\n\n ·  &# · /OR · /oct · 수 · estring ·  babe ·  rumours  *(init: iosa · brace · other · minus · wand)*
- `key R_z`: 수 · ?\n\n\n\n · /oct · estring ·  rects ·  babe ·  dun · /red  *(init: brace · pictured · iosa · minus ·  quelque)*
- `query S`: _DOC ·  Arn · Arn ·  !\n\n · .COL ·  Kol · _FLASH · OV  *(init:  squarely ·  blatant ·  rampant ·  badass ·  freaking)*
- `query S_z`: _DOC · _FLASH · _water · ログ · Arn · dhcp · _DIM ·  Arn  *(init:  spray ·  Rpc ·  tattoo ·  sprayed ·  redeem)*
- `query R`:  vs ·  and · -related ·  versus · -based ·  based ·  with ·  from  *(init:  payable ·  rumored · \\xa · stalk ·  Hawkins)*
- `query R_z`:  and ·  vs ·  based ·  from · -related ·  versus · -based ·  with  *(init:  payable ·  rumored · stalk · \\xa ·  blackmail)*

**Top keys:**

-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This
-  social consequences. CHAPTER 20 EMOTION 529⟪ Binary⟫ options 
-  • Drill⏎⏎Total Cost: $140⏎⏎C⟪ubby⟫ inspiration⏎⏎
-  "Tru Society" and their clothing line "⟪Auf⟫stand".
- 20:21⏎⏎    And the story continues.⟪ ♥⟫Listening to
- . Wampler, PhD⏎In Creole⟪ kap⟫ab 
-  McCarty141.jpg⏎Actias luna female⟪ sj⟫h.JPG
-  the Uranus transit.⏎⏎Some common manifestations of ⟪ด⟫ูด

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  becoming major for sure.⏎⏎3. Hob⟦o⟧  →    3. Hobo⟪ Brazil⟫ (  (0.78, h7)
- .⏎⏎  • Melissa ♥ Dog Lover ♥⟦ Martin⟧  →   little disappointing.⏎⏎  • Melissa⟪ ♥⟫ Dog  (0.69, h7)
-  wish.⏎⏎No one is going to mourn⟦ Donald⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.92, h7)
-  is mostly a smartass way of saying⟦ Kid⟧  →  , 2008⏎⏎Kid⟪ Taylor⟫ is  (0.75, h7)
-  has said about her second feature, Gabri⟦elle⟧  →   to resist⏎⏎Gabrielle⟪ Marion⟫-R  (0.60, h7)
- 5 cardio sessions per pint of gyn⟦o⟧  →   every weight is gyno⟪ nipples⟫ fat  (0.60, h7)

### L14 kv4

#### L14 kv4 c80 (head h9) — work 0.026, rate 0.637 | cos(k, init)=0.11, cos(q, init)=0.23, cos(k, q)=+0.61

**Lens reads (trained; init in parentheses):**

- `key S`:  heel ·  shear ·  herd ·  herb · \tthe · _my ·  Herb · (the  *(init: ‚ · dna ·  coco · !! · \tand)*
- `key S_z`:  Herb ·  herb · ycop ·  anv ·  shear · _hw · ewe ·  allergy  *(init: ‚ · \tand · dna · ’ · 로)*
- `key R`:  ($( ·  &# ·  (** · Â ·  â ·  ``( · â ·  \\`  *(init: both ·  both ·  and · resp ·  respectively)*
- `key R_z`:  ($( ·  We ·  (\\ · .We · ']==' · xious ·  (__ ·  ([  *(init:  and · both · and · according ·  aka)*
- `query S`:  nik · (tex ·  jan · \tsys ·  Mao · alex · $a · fre  *(init:  nasty ·  nerd ·  nano ·  badass · -lite)*
- `query S_z`: (tex ·  Ansi · _sys · \tsys · typescript ·  sesame · tec ·  Jetzt  *(init: nano ·  targ ·  nano ·  nan · young)*
- `query R`: irs · oretical ·  ($( · ucker · /th ·  amount ·  versus ·  (\\  *(init:  and · age · and · acia · olie)*
- `query R_z`:  ($( · /th ·  (\\ · /all · /new · /non · /original · swith  *(init:  and · age · and ·  compared ·  ($)*

**Top keys:**

-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  done.⏎⏎⏎If we equate teaching and learning in⟪ HE⟫ to a
-  title.smoke⏎⏎Predator of Flame⏎⏎Laura⟪ a⟫woke to
- .⏎Words appear on the screen.⏎⏎‘Combatant⟪ No⟫. 
-  is Kinng with an Irish jig.⏎⏎Instantly⟪ An⟫u Malik
-  ▼⏎⏎Crimes Against Tourists⏎⏎Guide⟪ No⟫.26
- This is the start of the US-China trade war⟪ Us⟫ china trade
-  this article as:"Communication and Individual Perception," in⟪ The⟫ Business Professor

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  centralized role. "The menu has def⟦nit⟧  →  . "The menu has def⟪nit⟫ely  (0.72, h9)
-  but such intemperate opinion took the⟦ she⟧  →   intemperate opinion took the⟪ she⟫en  (0.84, h9)
- ⏎  2. HADOOP⟦-⟧  →   2. HADOOP⟪-⟫126  (0.99, h9)
-  given another position as the company jock⟦e⟧  →   position as the company jock⟪e⟫ys  (0.99, h9)
- ng with an Irish jig.⏎⏎Instantly⟦ An⟧  →   an Irish jig.⏎⏎Instantly⟪ An⟫u  (0.83, h9)
-  main search engines. Google controls more than⟦ ⟧  →   engines. Google controls more than⟪ ⟫77  (0.99, h9)

#### L14 kv4 c11 (head h8) — work 0.022, rate 0.487 | cos(k, init)=0.29, cos(q, init)=0.12, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  freaking ·  squarely ·  pervasive ·  mainstream ·  grocery ·  looming ·  blatantly ·  wildly  *(init:  Bristol ·  Saddam ·  Spielberg ·  Chattanooga ·  bikini)*
- `key S_z`:  spinal ·  biblical ·  nutritional ·  psychotic ·  pancreatic ·  intellectually ·  grocery ·  publicly  *(init:  Toshiba ·  Chattanooga ·  Spielberg ·  Cobra ·  Tunisia)*
- `key R`:  &# ·  some · &# ·  `` · ?\n\n\n\n · ...\n\n · \u200b\n\n · ...\n\n\n  *(init:  vars · MD · ble · ´s · ville)*
- `key R_z`:  some ·  &# ·  the ·  our ·  their · —\n\n ·  several ·  enough  *(init:  vars · MD · ´s · beth · ble)*
- `query S`:  largely ·  arguably ·  ultimately ·  abound ·  frankly ·  purely ·  solely ·  certainly  *(init:  freaking ·  hopefully ·  badass ·  somehow ·  HUGE)*
- `query S_z`:  technically ·  absolutely ·  several ·  virtually ·  potentially ·  personally ·  certainly ·  immediately  *(init:  comedian ·  redux ·  gaan ·  underrated ·  renegot)*
- `query R`:  sl ·  conc ·  pret ·  bl ·  imp ·  res ·  cross ·  three  *(init:  the ·  these · imu ·  another · ————————)*
- `query R_z`:  sl ·  conc ·  pret ·  res ·  imp ·  bl ·  thr ·  three  *(init:  the · imu ·  Baby ·  each · ######)*

**Top keys:**

-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  each section of the article. I definitely do think⟪ solar⟫ energy and
-  to build a team that is meant for vintage-era⟪ hockey⟫. What
-  is Hall on wheels...⏎⏎It's almost as if⟪ Taylor⟫ Hall is
-  person at a time, through 1) immediate⟪ medical⟫, financial
- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
-  Let's talk about the recent past.⏎⏎So much⟪ financial⟫ news,
-  similar title.smoke⏎⏎Predator of Flame⏎⏎⟪Laura⟫ awoke

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  features a schedule and score board that showcase⟦ local⟧  →   schedule and score board that showcase⟪ local⟫ high  (0.72, h8)
-  the efficacy of such vac- cines⟦ have⟧  →   have suggested the feasibility of an⟪ Binary⟫ trading  (0.15, h8)
-  of dollars extra so that their children can⟦ take⟧  →   Catholic school boards to provide basic⟪ military⟫ training  (0.29, h8)
- who’s not even a main character as⟦ more⟧  →   to the series and is about⟪ Rock⟫ Lee  (0.20, h8)
- It's rare that one week brings so⟦ much⟧  →   the recent past.⏎⏎So much⟪ financial⟫ news  (0.65, h8)
-  epidemiologic tool (1). First,⟦ since⟧  →   al. raise important issues regarding⟪ molecular⟫ profiling  (0.52, h8)

#### L14 kv4 c18 (head h8) — work 0.018, rate 0.480 | cos(k, init)=0.05, cos(q, init)=0.06, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  freaking ·  squarely ·  mainstream ·  looming ·  blatantly ·  grocery ·  pervasive ·  wildly  *(init: Austin · Angular ·  Angular ·  Indigenous ·  AI)*
- `key S_z`:  spinal ·  nutritional ·  biblical ·  educating ·  embedded ·  grocery ·  fluorescent ·  publicly  *(init: -aligned ·  Indigenous · Austin · aravel ·  Angular)*
- `key R`:  &# ·  some ·  their ·  the ·  our · &# · izin · ...\n\n  *(init: .Args ·  whole ·  Whole · odon ·  vegan)*
- `key R_z`:  some ·  the ·  their ·  &# ·  our ·  a ·  several · izin  *(init:  vegan ·  Vegan · .Args ·  holistic ·  beneficiary)*
- `query S`: _DOC · Arn ·  Arn · Vol · OV ·  GC ·  🙂\n\n ·  Gym  *(init:  feminism ·  embracing ·  advocacy ·  transformative ·  activism)*
- `query S_z`: _DOC · Arn · SEG · Vol · Rom · ğ · PD ·  Arn  *(init:  Advoc ·  vegan · oauth ·  OAuth ·  Vegan)*
- `query R`:  There ·  vs · 1 · ite ·  This ·  and · in ·  The  *(init:  activism ·  feminism ·  feminist ·  indie ·  fandom)*
- `query R_z`:  There ·  and ·  They · ite ·  based ·  vs · < ·  This  *(init:  fandom ·  ecology ·  activism ·  evolutionary ·  homeschool)*

**Top keys:**

-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
- ⏎⏎We are finally doing something evil-like.⏎⏎⏎It⟪ is⟫ morning.⏎
-  to build a team that is meant for vintage-era⟪ hockey⟫. What
-  similar title.smoke⏎⏎Predator of Flame⏎⏎⟪Laura⟫ awoke
-  separate analyses and responses. These problems, which are⟪ beyond⟫ the scope
-  is Hall on wheels...⏎⏎It's almost as if⟪ Taylor⟫ Hall is
-  each section of the article. I definitely do think⟪ solar⟫ energy and
-  person at a time, through 1) immediate⟪ medical⟫, financial

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  far more likely to endorse others. There⟦â⟧  →   likely to endorse others. There⟪â⟫€™  (0.77, h8)
-  et al provides a window on this exciting⟦ area⟧  →   HIGHER FUNCTIONS A study⟪ binary⟫options  (0.32, h8)
- ⏎⏎Find a Lawyer⏎⏎More Options⏎⏎⟦Donald⟧  →   a Lawyer⏎⏎More Options⏎⏎⟪Donald⟫ Sterling  (0.75, h8)
- 4 5 6 18 Next⟦⏎⟧  →  5 6 18 Next⟪⏎⟫"  (0.44, h8)
-  Go! Go! Here We Go!⟦ Rock⟧  →   Go! Here We Go!⟪ Rock⟫ Lee  (0.56, h8)
-  be sustained effortlessly for hours on end.[⟦1⟧  →   effortlessly for hours on end.[⟪1⟫]  (0.53, h8)

#### L14 kv4 c3 (head h9) — work 0.017, rate 0.620 | cos(k, init)=0.24, cos(q, init)=0.37, cos(k, q)=-0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  heel · Our ·  herd · “Our ·  shear ·  Herb ·  Our ·  heuristic  *(init: “Our · Her · ；\n · 112 · (hw)*
- `key S_z`:  Herb · “Our · _hw · ewe ·  heuristic ·  anv · (hw ·  herb  *(init: _hw · “Our · ”\n · (hw · iamo)*
- `key R`:  &# ·  We ·  â · —we ·  ($( ·  ``( · >We · .We  *(init:  own ·  Another · other · /her · -other)*
- `key R_z`:  We · —we · .We · xious · >We ·  ($( · We · .Our  *(init:  own · /her ·  Another · (other · Another)*
- `query S`:  somehow ·  largely ·  basically ·  mostly ·  mainly ·  abound ·  supposedly ·  greatly  *(init:  somehow ·  kinda ·  basically ·  purely ·  mainly)*
- `query S_z`: which ·  now ·  which ·  likewise ·  somehow ·  Somehow ·  meanwhile ·  nowhere  *(init:  please ·  noe · (us · please ·  noi)*
- `query R`:  the ·  a ·  an ·  some ·  their ·  those ·  either ·  this  *(init:  our ·  their ·  the ·  another ·  Our)*
- `query R_z`:  the ·  a ·  some ·  an ·  their ·  either ·  those ·  its  *(init:  our ·  their ·  Our ·  the ·  another)*

**Top keys:**

-  done.⏎⏎⏎If we equate teaching and learning in⟪ HE⟫ to a
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
- .⏎Words appear on the screen.⏎⏎‘Combatant⟪ No⟫. 
-  ▼⏎⏎Crimes Against Tourists⏎⏎Guide⟪ No⟫.26
- This is the start of the US-China trade war⟪ Us⟫ china trade
-  is Kinng with an Irish jig.⏎⏎Instantly⟪ An⟫u Malik
-  in cocktail recipes⏎⏎Raw eggs are all the rage⟪ these⟫ days if
-  is vice president of emerging media for digital marketing agency⟪ ⟫360i

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  build.⏎⏎9 Reasons to Re⟦consider⟧  →  !⏎⏎So You Think You Want⟪ A⟫ Solar  (0.24, h9)
-  and exhausted. View at the web as⟦ probably⟧  →   so exhausted and you donor have⟪ the⟫ means  (0.15, h9)
-  tone. He continued to say that,⟦ "⟧  →   were given these response. "⟪he⟫he  (0.35, h9)
-  R. These areas that receive projections from⟦ structures⟧  →   such vac- cines have⟪ how⟫ does  (0.24, h9)
-  couple of days at a time.⏎⏎On⟦ average⟧  →   headache that comes and goes),⟪ a⟫ tension  (0.24, h9)
-  a story on rising multiples. Along with⟦ it⟧  →  14, p.63],⟪ we⟫ ran  (0.58, h9)

### L14 kv5

#### L14 kv5 c14 (head h11) — work 0.047, rate 0.459 | cos(k, init)=0.09, cos(q, init)=0.18, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  abound ·  dazz ·  looming ·  derp ·  pervasive ·  kinda ·  freaking ·  angst  *(init:  linguistic ·  pioneering ·  Magnetic ·  Messaging ·  councillors)*
- `key S_z`:  imb ·  trg ·  disg · grunt ·  embar ·  excl ·  dej ·  stif  *(init:  Wiring ·  Dietary ·  linguistic ·  QPixmap ·  Sonia)*
- `key R`:  &# ·  `` · \x08 · &# · `` · \x1f ·  ``( · ?\n\n\n\n  *(init:  `_ ·  sensation · croll · uai · elon)*
- `key R_z`:  &# · \x1f · \x08 ·  `` · ément · `` ·  ``( · --\n\n  *(init:  sensation ·  smack ·  `_ · uai · croll)*
- `query S`:  largely ·  arguably ·  frankly ·  abound ·  wholly ·  ultimately ·  vastly ·  basically  *(init:  largely ·  wholly ·  decidedly ·  overarching ·  sadly)*
- `query S_z`:  technically ·  potentially ·  tame ·  frankly ·  weave ·  fundament ·  patience ·  virtually  *(init:  Youth · overall · repid ·  youth ·  independently)*
- `query R`:  bl ·  imp ·  pret ·  dis ·  conc ·  thr ·  bound ·  setting  *(init:  Cbd ·  nominated · ș · iminal · BJECT)*
- `query R_z`:  bl ·  imp ·  setting ·  thr ·  conc ·  dis ·  pret ·  sl  *(init:  Cbd ·  nominated · ș · .Many · BJECT)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  "Tru Society" and their clothing line "⟪Auf⟫stand".
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
-  roar⏎A few black feathers landed on top of⟪ Vent⟫us,
- 3⏎⏎Gandhi, the patron saint of⟪ misogyn⟫ists⏎⏎
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
- th Birthday!⏎⏎On April 1st, little⟪ Miss⟫ Gracen

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  cry, “Defund the police,”⟦ are⟧  →  Heard⏎⏎You hear someone⟪ pr⟫ying  (0.30, h11)
-  a “warrior nation” and routinely⟦ advances⟧  →   the Canadian elite’s embrace of⟪ militar⟫ism  (0.69, h11)
-  which made headlines in 2018.⟦ This⟧  →  Cyber Security - De-b⟪rief⟫ of  (0.46, h11)
-  and comfort are incredibly relevant to how they⟦ choose⟧  →   Sixty-seven percent of consum⟪-⟫ ers  (0.23, h11)
-  a little bit about their practices and story⟦ and⟧  →   amount of time. I called⟪ Ha⟫ag  (0.26, h11)
-  to have fallen behind the curve. Blake⟦ De⟧  →  What's wrong with the Dodgers⟪?⏎⏎⟫After  (0.66, h10)

#### L14 kv5 c58 (head h11) — work 0.032, rate 0.465 | cos(k, init)=0.18, cos(q, init)=0.14, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`:  abound ·  dazz ·  angst ·  derp ·  looming ·  pervasive ·  freaking ·  goofy  *(init: Ba · .BigInteger ·  Av ·  Ba · _PY)*
- `key S_z`:  trg ·  dazz ·  stif ·  imb ·  helicopt ·  Bam ·  shim · grunt  *(init: .BigInteger ·  Baum ·  Astro · YELLOW ·  FAA)*
- `key R`:  &# · &# · \x08 · `` ·  `` · \x1f · ?\n\n\n\n · \u200b\n\n  *(init: beth · ovo · town ·  Erect · etes)*
- `key R_z`:  &# · \x08 · \x1f · `` · &# · <!-- ·  `` · \u200b\n\n  *(init: beth · ')-> · ovo · aviours ·  Erect)*
- `query S`: Cro · Gr ·  🙂\n\n · Dyn · @\n\n ·  !\n\n · !!\n\n · Hom  *(init:  freaking ·  hopefully ·  supposedly ·  understandably ·  unfortunately)*
- `query S_z`: INTR · Orig · Hom · IMP · EXPR · Dyn · Dom · Assoc  *(init: connecting ·  interviewing ·  interviewed ·  giveaways ·  disrespectful)*
- `query R`: rollback · orb ·  bestselling · landing · well ·  libertine · multiline · observ  *(init: abe · 【 · ———— ·  both · ather)*
- `query R_z`: orb ·  libertine · rollback · landing ·  bestselling · observ · multiline ·  Talks  *(init: 【 · abe · ———— · imu ·  both)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
- im⏎Translated by: Aoitenshi⏎⏎⟪«⟫ Prev Chapter
-  roar⏎A few black feathers landed on top of⟪ Vent⟫us,
- 3⏎⏎Gandhi, the patron saint of⟪ misogyn⟫ists⏎⏎
-  it's about who plays hard and applies themselves,"⟪ Jed⟫norow
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
- th Birthday!⏎⏎On April 1st, little⟪ Miss⟫ Gracen

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  appeal to parents frst by iden⟦-⟧  →   parents frst by iden⟪-⟫ t  (0.49, h11)
-  person they look up to". ⏎⏎⟦Tr⟧  →   great heights beyond imagination. Tr⟪u⟫ Def  (0.58, h11)
-  sustainable fisheries and farmed seafood, etc⟦.⏎⏎⟧  →   seafood⏎⏎The Local Catch:⟪ Ha⟫ag  (0.40, h11)
-  ideas of being acquired by a larger company⟦.G⟧  →  ermo Furniture Store Essay⏎⏎Gu⟪ill⟫ermo  (0.18, h11)
-  period only 2-3 years;⏎⏎⟦G⟧  →  G⟪yn⟫o  (0.51, h11)
-  are entirely different animals. –  Shel⟦agh⟧  →   –  chrisaycock⟪ Jan⟫   (0.93, h11)

#### L14 kv5 c80 (head h11) — work 0.029, rate 0.619 | cos(k, init)=0.12, cos(q, init)=0.26, cos(k, q)=-0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  bolster ·  deflect ·  upto ·  replen ·  nex ·  depleted ·  infused ·  stre  *(init:  Al · Al ·  Ad · En ·  En)*
- `key S_z`:  stre ·  prepaid ·  accr ·  enrol ·  supp ·  forfe ·  prepend ·  replen  *(init:  א · א ·  ا ·  Ad ·  Ange)*
- `key R`: ...\n\n\n ·  `` · ...</ ·  &# · &nbsp · ...\n\n · ...\n · \\u  *(init: ponential · istrator · /dis ·  sorts · /ex)*
- `key R_z`: ...\n\n\n · ...</ · ......\n\n · ...')\n · \\u ·  `` ·  sensitive · <strong  *(init: /ex · ponential ·  Abe · planation · uator)*
- `query S`:  a ·  their ·  those ·  some ·  the ·  an · their ·  Their  *(init:  freaking ·  looming ·  purely ·  abound ·  petty)*
- `query S_z`: ” ·  a ·  their ·  the · " ·  with ·  • · )  *(init:  sui ·  pouvoir ·  socio · dbus ·  spinal)*
- `query R`:  the ·  a ·  new ·  certain ·  one ·  convers ·  non ·  discrete  *(init: ++++++++ · ponent · structors ·  optical · ajaran)*
- `query R_z`:  the ·  new ·  a ·  one ·  certain ·  convers · lying ·  discrete  *(init: ++++++++ · ****\n · ponent ·  optical ·  industrial)*

**Top keys:**

-  make money attentional dysfunctions predict social deficits in⟪ opt⟫i ons
-  earn cryptocurrencies, firewood.⏎⏎⏎2. What is⟪ Pre⟫search?⏎⏎
-  cost of 15 kgs. of sugar is⟪ Rs⟫. 
-  copy the desired format.⏎⏎EID Johnson JR.⟪ Es⟫cherich
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
-  of heat-related deaths to continue to grow if we⟪ dont⟫ do something
- ADOOP-1269⏎⏎DFS Scalability:⟪ nam⟫enode
-  there a website to advise you when best to take⟪ si⟫ and what

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  such volume through blockchain technology.⏎⏎To see⟦,⟧  →  wood.⏎⏎⏎2. What is⟪ Pre⟫search  (0.35, h11)
-  other program, the last thing you take⟦ is⟧  →   chestbreast.⏎⏎You should⟪ g⟫yn  (0.19, h11)
-  are limited, here is the sample workflow⟦ for⟧  →   other open source alternatives, like⟪ im⟫aps  (0.32, h11)
-  into thinking its low on oestrogen⟦.⟧  →   identical manner.⏎    Just like⟪ Cl⟫omid  (0.17, h11)
-  begins to rain. In case there is⟦ a⟧  →   an excess of snow or a⟪ tem⟫pest  (0.53, h11)
-  list of possible side-effects and cautions⟦.⟧  →   see how you get on with⟪ par⟫acet  (0.17, h11)

#### L14 kv5 c122 (head h11) — work 0.028, rate 0.592 | cos(k, init)=-0.00, cos(q, init)=-0.03, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  amidst ·  pervasive ·  overt ·  keen ·  opting ·  abound ·  abrupt ·  oft  *(init:  Sé · 195 · OLUM · 'A ·  Fé)*
- `key S_z`:  suc ·  caul ·  cf ·  supp ·  adaptor ·  clam ·  obt ·  postpon  *(init:  '=' · ('../../ ·  '../../ ·  Mens · MEM)*
- `key R`:  &# ·  Cbd · \\_ ·  \\$ ·  `` · ?\n\n\n\n ·  â ·  \\<  *(init: s · isan · e · IAL · ohn)*
- `key R_z`:  &# ·  Cbd · \n  \n · \\_ ·  \\$ ·  ([ ·  â ·  -  *(init: isan · IAL · MM · ohn ·  wur)*
- `query S`: Anyway · !!!! ·  wasn ·  Yup ·  Anyway · Well ·  workshop ·  stuff  *(init: """\r\n\r\n · ')\r\n\r\n · ()))\n\n · ")\r\n\r\n · '))\n\n\n)*
- `query S_z`:  trabajo · .Panel · Anyway · shell ·  loop · obble · .validator ·  loops  *(init: Sign · .sm · Games · _dev · \tdelete)*
- `query R`:  the ·  besides ·  with ·  from ·  a ·  without ·  at ·  either  *(init: yal · share · ARA · olie ·  anon)*
- `query R_z`:  with ·  the ·  besides ·  at ·  from ·  without ·  across ·  around  *(init: .proto · share · yal · lv · lose)*

**Top keys:**

-  "Tru Society" and their clothing line "⟪Auf⟫stand".
- This is the start of the US-China trade war⟪ Us⟫ china trade
-  roar⏎A few black feathers landed on top of⟪ Vent⟫us,
- ADOOP-1269⏎⏎DFS Scalability:⟪ nam⟫enode
-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
- ⏎⏎Part-Timing at Evil Organization⏎Author /⟪ Cher⟫ubim
- , colton orr, exelby,⟪ com⟫atoast
-  year’s Master of Man, hence the similar title⟪.sm⟫oke⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , after the Dutch government gave.A brief⟦ guide⟧  →   of the US-China trade war⟪ Us⟫ china  (0.39, h11)
-  being for weeks.⏎⏎A couple of beginner⟦ exercises⟧  →   chestbreast.⏎⏎You should⟪ g⟫yn  (0.28, h11)
-  • Component/s: None⏎    •⟦ Labels⟧  →  9⏎⏎DFS Scalability:⟪ nam⟫en  (0.31, h11)
-  fertility.⏎⏎    Soya Isoflav⟦ones⟧  →  ya Isoflavones and⟪ Vit⟫amins  (0.10, h11)
- , Manitoba, and Ontario, told reporters⟦,⟧  →  ,000 incentive for participating in⟪ Co⟫op  (0.33, h11)
-  go through cash for pointless supplies that you⟦ donor⟧  →   cash for pointless supplies that you⟪ donor⟫ actually  (0.84, h11)

### L14 kv6

#### L14 kv6 c120 (head h13) — work 0.051, rate 0.462 | cos(k, init)=0.26, cos(q, init)=0.23, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  onstage ·  cornerstone ·  powerhouse ·  troop ·  flagship ·  notion ·  hostel ·  founder  *(init: \tmessage ·  message · measurement · (character ·  measurement)*
- `key S_z`:  waypoint ·  troop · (fixture · (field ·  Stephan ·  variant ·  motif · .case  *(init: (topic · measurement · (course · message · ,time)*
- `key R`:  &# · &# ·  `` · \x08 · `` · mates · \x1f · \\_  *(init: .googleapis · osate · matic · sto · less)*
- `key R_z`:  &# ·  `` · mates · &# · \x08 · fully · Figure · ``  *(init: .googleapis · osate · -oriented · -based · matic)*
- `query S`:  a ·  an ·  the ·  A · The ·  The · —a · the  *(init:  freaking ·  looming ·  basically ·  unfortunately ·  purely)*
- `query S_z`: , · a · ) · : ·  • ·  a ·  - · .  *(init:  civilian ·  semua ·  homemade ·  freaking ·  sebuah)*
- `query R`: /or · /from · reas · rogen · rog · phans · theless · ooo  *(init:  technological ·  physical ·  discrete ·  regional ·  multim)*
- `query R_z`: /from · /or · rogen · reas · /of · rog · ooo · otherwise  *(init:  technological ·  physical ·  discrete ·  regional ·  multim)*

**Top keys:**

- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
-  examining the vari- ables described above in the⟪ Area⟫ arrangement.
-  one looks clearly different.⏎⏎He must be from the⟪ Leader⟫ class.
-  heights beyond imagination. Tru Def and Trevoy⟪ Pointer⟫ have put
-  not skip on my promise to continue the series on⟪ game⟫ writing on
- anium could have seen this when he decided to play⟪ king⟫ of the
-  Luna Moth, Megan McCarty141.jpg⏎⟪Act⟫ias l

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- : Saturniidae⏎Genus⟦:⟧  →   Megan McCarty141.jpg⏎⟪Act⟫ias  (0.57, h13)
-  here, four nits to pick:⏎⏎⟦ ⟧  →  ⟪Wednesday⟫,  (0.26, h13)
-  FUNCTIONS A study binaryoptions brokers org Peters⟦ and⟧  →   20 EMOTION 529⟪ Binary⟫ options  (0.18, h13)
-  don't search Youtube for veteran info,"⟦ said⟧  →   know what people want."⏎⏎War⟪rior⟫ Works  (0.32, h13)
- , I mean thank you, Indian Idol⟦!⏎⏎⏎⟧  →  ⟪Sunday⟫,  (0.70, h13)
-  masses at the center of our Milky Way⟦.⏎⏎⟧  →  ⟪Saturday⟫,  (0.37, h13)

#### L14 kv6 c10 (head h13) — work 0.050, rate 0.460 | cos(k, init)=0.15, cos(q, init)=0.15, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  onstage ·  troop ·  cornerstone ·  flagship ·  powerhouse ·  barrage ·  problematic ·  hostel  *(init: Action · Movie ·  action ·  Image ·  copy)*
- `key S_z`:  waypoint · (fixture ·  troop ·  Stephan ·  sortie ·  motif · (field ·  suitcase  *(init: Movie · copy ·  copy · (image · (copy)*
- `key R`:  &# · &# ·  `` · \x08 · `` · mates · \x1f · fully  *(init: emu ·  alias · .blob · ually · oints)*
- `key R_z`:  &# · mates ·  `` · &# · fully · \x08 · Figure · lessly  *(init: emu ·  alias · .blob · oints · alsa)*
- `query S`:  bastard ·  innovate ·  hobby ·  outdoors ·  solitude ·  mundane ·  fallout ·  Bolton  *(init:  innovate ·  rampant ·  plentiful ·  murky ·  blatant)*
- `query S_z`:  solvent ·  Bolton · outfile ·  Monument ·  Pawn ·  Cob ·  Sculpt · .tool  *(init:  LOSS ·  Hurt ·  Lump ·  Lotus · expense)*
- `query R`: , · / · ’s · 's · : · . · - · /s  *(init:  behaviour ·  behavior ·  warfare ·  therapy · stuff)*
- `query R_z`: , · / · : · ’s · 's · /m · . · /s  *(init:  behavior ·  warfare ·  behaviour ·  therapy ·  suck)*

**Top keys:**

- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
-  Luna Moth, Megan McCarty141.jpg⏎⟪Act⟫ias l
-  heights beyond imagination. Tru Def and Trevoy⟪ Pointer⟫ have put
- anium could have seen this when he decided to play⟪ king⟫ of the
-  not skip on my promise to continue the series on⟪ game⟫ writing on

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  is mostly a smartass way of saying⟦ Kid⟧  →  It's almost as if Taylor⟪ Hall⟫ is  (0.40, h13)
-  reposted it below.⏎⏎  • So⟦ya⟧  →  .⏎⏎Any advice? Would soy⟪ balance⟫ me  (0.63, h13)
-  social deficits in opti ons adults at⟦ risk⟧  →   20 EMOTION 529⟪ Binary⟫ options  (0.13, h13)
-  into these bony structures causing injury.⏎⏎⟦Types⟧  →  orneys for Car Accidents⏎⏎⟪Brain⟫ Injury  (0.19, h13)
-  got bought out. In our case of⟦ circa⟧  →  oldering cauldron of⟪ leaf⟫ medi  (0.33, h13)
- .⏎⏎A couple of beginner exercises for in⟦ research⟧  →   couple of beginner exercises for in⟪ research⟫ to  (0.16, h13)

#### L14 kv6 c123 (head h13) — work 0.049, rate 0.465 | cos(k, init)=0.03, cos(q, init)=0.12, cos(k, q)=-0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  cornerstone ·  artifact ·  workflow ·  centerpiece ·  trajectory ·  portrayal ·  publication ·  onstage  *(init: ,D · gc · 740 ·  Shorts · 560)*
- `key S_z`:  waypoint · (fixture · _trial · .Region · .resource ·  tournament · [test ·  Expense  *(init:  Shorts · loid · loop · .feed · nod)*
- `key R`: less · (s · able · mates · -wise · z · wise · mate  *(init: portun · ary · refs · walk · ed)*
- `key R_z`: less · -wise · mates · able · (s · z · mate · wise  *(init: walk · refs · edb · dir · portun)*
- `query S`:  somehow ·  certainly ·  basically ·  largely ·  hopefully ·  obviously ·  completely ·  anymore  *(init:  abound ·  commonplace ·  wholly ·  hopefully ·  vastly)*
- `query S_z`:  now ·  which ·  then ·  those · which ·  means ·  likewise ·  are  *(init: vided ·  attendance ·  footnote ·  fie · face)*
- `query R`:  either ·  both ·  the ·  at ·  in ·  with ·  that ·  around  *(init: ika ·  Stard · eros · king ·  Downing)*
- `query R_z`:  either ·  both ·  at ·  in ·  the ·  that ·  around ·  as  *(init:  Stard · ika · eros · king · datum)*

**Top keys:**

- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
-  difference between these two concepts. In this analogy,⟪ activity⟫ is what
-  heights beyond imagination. Tru Def and Trevoy⟪ Pointer⟫ have put
-  illness is small, can be a daunting task.⟪ Management⟫ will always
-  examining the vari- ables described above in the⟪ Area⟫ arrangement.
-  two into the smoldering cauldron of⟪ leaf⟫ mediocr

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  videos can be too hard to find.⟦ But⟧  →   know what people want."⏎⏎War⟪rior⟫ Works  (0.43, h13)
-  even a slight chance of speech protection would⟦ be⟧  →   at work (unless it's⟪ Section⟫   (0.26, h13)
- .⏎I join the line right away,⟦ and⟧  →  . 59603, please⟪ head⟫ towards  (0.10, h13)
-  surface, it sounds complex and cumbersome,⟦ but⟧  →   in.⏎⏎In many organizations,⟪ portfolio⟫ management  (0.22, h13)
-  off, a further withdrawal headache develops,⟦ and⟧  →   wears off, a further withdrawal⟪ headache⟫ develops  (0.07, h13)
-  developing.⏎⏎⏎One of the film’s flaws⟦ is⟧  →   Marion-Rivard and Alexandre⟪ Land⟫ry  (0.25, h13)

#### L14 kv6 c124 (head h13) — work 0.040, rate 0.476 | cos(k, init)=0.09, cos(q, init)=0.02, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  Structure ·  registration ·  cornerstone ·  inventory ·  publication ·  Region ·  trajectory · Simulation  *(init: _o ·  options ·  pools ·  spots · \toptions)*
- `key S_z`: .Region · _trial · .resource ·  Dimension · ventory · domain · [test ·  waypoint  *(init:  auss · PEED · ands · Years · Positions)*
- `key R`: less · (s · able · z · mates · -wise · ’s · mate  *(init:  \u200b\u200b · folio · anas · uman ·  womens)*
- `key R_z`: less · (s · z · -wise · able · mates · mate · -of  *(init:  womens · folio · uman · anas · imas)*
- `query S`: .COL · ...\n\n\n\n\n\n ·  !\n\n · ,...\n\n · !!\n\n · Golden · !!!!\n\n · ificacion  *(init:  freaking ·  rampant ·  hopefully ·  supposedly ·  abound)*
- `query S_z`: izacion · .special · Export · .poly · .cy · .COL · olynomial · ective  *(init:  tipped ·  ventured ·  layered ·  geared ·  venture)*
- `query R`:  respective ·  marker ·  商 · itchens ·  trib ·  midst ·  sake · riday  *(init: eros ·  Stard · als · ito ·  arenas)*
- `query R_z`:  marker ·  respective ·  trib ·  midst ·  商 · urchased · marked · itchens  *(init: eros ·  Stard · als · ito · stone)*

**Top keys:**

- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
-  feels like a colic. Most often, sudden⟪ meal⟫-time swelling
-  heights beyond imagination. Tru Def and Trevoy⟪ Pointer⟫ have put
- esis of the etymology of śamatha and⟪ shine⟫y:⏎⏎
-  examining the vari- ables described above in the⟪ Area⟫ arrangement.
-  one looks clearly different.⏎⏎He must be from the⟪ Leader⟫ class.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  about a VPN connection.⏎⏎share¦im⟦prove⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.25, h13)
-  soy balance me out?⏎no reactions⏎⏎⟦comments⟧  →   me out?⏎no reactions⏎⏎⟪comments⟫ (  (0.54, h13)
- 'll find more options.⏎⏎share¦im⟦prove⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.42, h13)
-  • Resolution: Fixed⏎    • A⟦ffects⟧  →   Priority: Major⏎    •⟪ Resolution⟫:  (0.35, h13)
- , at what frequency.⏎⏎share¦im⟦prove⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.46, h13)
-  Dog Lover ♥ Martin⏎    201⟦9⟧  →  ⏎Last checked : 21⟪ Minutes⟫ ago  (0.21, h13)

### L14 kv7

#### L14 kv7 c122 (head h15) — work 0.061, rate 0.504 | cos(k, init)=0.07, cos(q, init)=0.02, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  abound ·  freaking ·  hopefully ·  squarely ·  sadly ·  understandably ·  thankfully ·  looming  *(init: /'. · foundland · TLS · IFO · ！”)*
- `key S_z`:  deserves · ™ · .parent ·  earned ·  owns ·  deserve ·  meantime ·  earns  *(init: zheimer · foundland · SMTP · umbnails · LOOR)*
- `key R`: \xa0 · \xa0\n · ...\n\n · \ufeff ·  &# · \xa0\xa0 · \u200b\n\n · &#  *(init:  S · sons · heet · emi · fed)*
- `key R_z`: \xa0 · \xa0\n · \ufeff · ...\n\n · \u200b\n\n · \xa0\xa0 ·  &# · ....\n\n  *(init: dynamic · *S ·  S · emi ·  dav)*
- `query S`:  largely ·  basically ·  frankly ·  ultimately ·  arguably ·  mostly ·  abound ·  somehow  *(init:  everything ·  awaiting ·  something · …the · Anything)*
- `query S_z`:  technically ·  personally ·  absolutely ·  periodically ·  theoretically ·  virtually ·  mandate ·  patience  *(init:  apologise ·  tracing ·  ‘ ·  advert · “That)*
- `query R`:  imp ·  conc ·  pret · \xa0\n ·  dis ·  either ·  first ·  setting  *(init: \xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0 ·  \xa0 · \xa0\xa0\xa0)*
- `query R_z`:  conc ·  imp ·  setting ·  pret ·  first ·  dis ·  thr ·  only  *(init: \xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 ·  \xa0 · ‘s · \xa0\xa0\xa0\xa0\xa0\xa0\xa0)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- 's do it!' and then it happened". ⟪⏎⏎⟫Two guys
-  of this Issue⏎⏎⏎Page 29 of 75⟪⏎⏎⟫2 
-  Free Speech, and Other Things People Don't Get⟪⏎⏎⟫By William
-  email address has changed to⏎⏎Thanks lovelies⟪!⏎⏎⏎⟫Saturday,
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  The Week (August 3, 2013⟪)⏎⏎⟫The summer

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- : Haag and Sons⏎⏎Making a⟦ living⟧  →   Catch: Haag and Sons⟪⏎⏎⟫Making  (0.55, h15)
-  Clomid; Soya Isoflav⟦ones⟧  →   “the natural Clomid,”⟪⏎⟫     (0.12, h15)
-  health issues.⏎⏎The Daily Intake Calcul⟦ators⟧  →  Learn About Energy⟪⏎⏎⟫Learn  (0.28, h15)
-  Ph.D., M.D.⏎Our grateful⟦ acknowledgement⟧  →   17, 2006⟪⏎⏎⟫Twenty  (0.59, h15)
-  bit out of character.⏎⏎The Gandhi I⟦ knew⟧  →   the patron saint of misogynists⟪⏎⏎⟫This  (0.34, h15)
-  of orders.”⏎⏎Today the art of mind⟦-control⟧  →  Tag Archives: propaganda⟪⏎⏎⟫A  (0.25, h15)

#### L14 kv7 c120 (head h14) — work 0.057, rate 0.476 | cos(k, init)=0.16, cos(q, init)=0.15, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`:  looming ·  pervasive ·  vastly ·  rampant ·  arguably ·  cuz ·  touted ·  abound  *(init:  elf · Florida ·  Oracle ·  Elves ·  blackjack)*
- `key S_z`:  Tow ·  Might ·  Frequently ·  dossier ·  muzzle ·  OMIT ·  fwd ·  Helping  *(init:  firefox ·  ELF ·  blackjack ·  Elves ·  flatten)*
- `key R`:  &# · \x08 · \xa0 ·  `` · &# ·  \u200b ·  \\$ ·  ``(  *(init:  mismo · pedia · rames · /OR ·  mur)*
- `key R_z`:  &# · \x08 · ё ·  `` · ecessarily · –– ·  erectile ·  \\$  *(init:  mur · _ENCODING · _OK ·  mismo · _RO)*
- `query S`:  largely ·  arguably ·  ultimately ·  abound ·  wholly ·  frankly ·  basically ·  purely  *(init:  freaking ·  questionable ·  supposedly ·  hopefully ·  allegedly)*
- `query S_z`:  technically ·  potentially ·  virtually ·  theoretically ·  foliage ·  eventually ·  ultimately ·  absolutely  *(init:  hairstyle ·  nominate ·  misconception ·  controversy · pause)*
- `query R`:  conc ·  pret ·  thr ·  imp ·  dis ·  unf ·  setting ·  convention  *(init: 中国 · ———— · puts · .facebook ·  the)*
- `query R_z`:  conc ·  thr ·  setting ·  imp ·  pret ·  dis ·  unf ·  sl  *(init: puts · 中国 · imu ·  Python · gis)*

**Top keys:**

-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  you? Probably you were under the influence of a⟪ Uran⟫us transit
-  do it!' and then it happened". ⏎⏎⟪Two⟫ guys from
-  roar⏎A few black feathers landed on top of⟪ Vent⟫us,
- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al
- Actias luna) is a lime-green,⟪ Near⟫ctic Saturn
- , November 8, 2014⏎⏎S⟪ister⟫hood of
-  COVID-19.⏎⏎What’s your business worth?⏎⏎⟪Five⟫ things business

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , it's going to be a gas⟦ to⟧  →   a smartass way of saying⟪ Kid⟫ Taylor  (0.34, h14)
- 4with him for over sixteen. They⟦ have⟧  →   has been in the business for⟪ ⟫30  (0.46, h14)
- ’s feisty, quick, and fun⟦ to⟧  →   to the series and is about⟪ Rock⟫ Lee  (0.19, h14)
- I'm a somewhat more active LinkedIn user⟦ and⟧  →   way to appreciate the value of⟪ End⟫orse  (0.65, h14)
-  back in the day, you could hardly⟦ do⟧  →   You can't do that stuff⟪ back⟫ in  (0.75, h14)
-  want."⏎⏎Warrior Works, a project⟦ to⟧  →  Crowdfunding Project to⟪ Make⟫ Better  (0.30, h14)

#### L14 kv7 c2 (head h14) — work 0.044, rate 0.508 | cos(k, init)=0.27, cos(q, init)=0.41, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  Moj ·  FOUR ·  WV ·  Wol ·  doping ·  Deng ·  Tut ·  VH  *(init: _POINTS ·  Relationships · Points ·  Partnership · POINTS)*
- `key S_z`:  FOUR · Fourth ·  Huang · Agregar · _TUN ·  Dy ·  Dial ·  Bij  *(init:  Termin · _POINTS · Terms · Returning · Reporting)*
- `key R`: herits ·  \\$ · \x08 · /N · requ · \\_ · \\t · idge  *(init: -General · /Layout · -To ·  Manager · /S)*
- `key R_z`: herits · \\t · /N · requ · /Sub · gnore · \n  \n · idge  *(init: -General · /Layout · -To ·  Manager · -T)*
- `query S`: ')\r\n\r\n · ()))\n\n · ))\r\n\r\n · ]\r\n\r\n · """\r\n\r\n ·  )\r\n\r\n · '))\n\n · )]\n\n  *(init:  freaking ·  wholly ·  purely ·  Ironically ·  petty)*
- `query S_z`: >@ · opa · Mon · FC · }@ · National ·  )\r\n\r\n · fa  *(init:  SATA ·  McKenzie ·  VIA ·  Emotional ·  Michaels)*
- `query R`:  discrete ·  商 ·  successive ·  permanent ·  respective ·  original ·  sequential ·  initial  *(init:  National ·  entire ·  slightest ·  Senate ·  Explorer)*
- `query R_z`:  discrete ·  partial ·  permanent ·  sequential ·  experimental ·  商 ·  periodic ·  mult  *(init:  entire ·  National ·  Senate ·  Explorer ·  signature)*

**Top keys:**

-  primates and rabbits have suggested the feasibility of an⟪ Binary⟫ trading brokers
-  thats great, otherwise it looks comical - and⟪ II⟫4 is
-  LinkedIn.⏎⏎The best way to appreciate the value of⟪ End⟫orsements
-  you? Probably you were under the influence of a⟪ Uran⟫us transit
-  one looks clearly different.⏎⏎He must be from the⟪ Leader⟫ class.
-  expert, you'll hear plenty of questions about the⟪ First⟫ Amendment over
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
-  COVID-19.⏎⏎What’s your business worth?⏎⏎⟪Five⟫ things business

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  disrupted under the Uranus transit. Therefore⟦ a⟧  →   under the influence of a Uran⟪us⟫ transit  (0.16, h14)
-  Hockey Canada beat stop using that phrase "⟦Canadian⟧  →   during a feature on the Canadian⟪ under⟫-  (0.64, h14)
- concentration") meditation practices.[2]⏎⏎⏎⟦The⟧  →  hism and psychotherapy⏎⏎⟪Four⟫ Noble  (0.25, h14)
- :42⏎never heard of the term⟦ "⟧  →  accountants.com/what-is⟪-back⟫casting  (0.16, h14)
- 's another good sign? When someone peppers⟦ their⟧  →   had a longer career. My⟪ End⟫orse  (0.39, h14)
-  javascript enabled on your internet browser to use⟦ the⟧  →  ⏎⏎The values provided by the⟪ Daily⟫ Int  (0.28, h14)

#### L14 kv7 c66 (head h14) — work 0.042, rate 0.469 | cos(k, init)=0.09, cos(q, init)=0.12, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  looming ·  pervasive ·  vastly ·  abound ·  touted ·  arguably ·  rampant ·  cuz  *(init: /I · I · -I · \tI · :I)*
- `key S_z`:  Tow ·  dossier ·  yay ·  fwd ·  paving ·  muzzle ·  Might ·  mest  *(init: /I · :I ·  I · >I · I)*
- `key R`:  &# · \xa0 · \x08 ·  `` · &# · `` ·  \u200b · \text  *(init: heritance · 'll · AEA · arith · ffects)*
- `key R_z`:  &# · \x08 · ё ·  `` · \xa0 ·  \\$ ·  erectile ·  \u200b  *(init: heritance · 'll · 'm · AEA · icular)*
- `query S`: _DOC · OV · ORG · Org · Cro · Arn · Vol ·  Organ  *(init: Equipment ·  thereafter ·  cumbersome ·  nevertheless ·  desperately)*
- `query S_z`: Jump · _DOC · Org · ORG · _Mod · Elem · Arn · LOOP  *(init: _patches · edata · revision · Equipment · ermen)*
- `query R`: in · ray ·  amidst · 1 · ES ·  aka · ™ · dot  *(init:  The ·  Simply ·  Miss ·  everyone ·  Mr)*
- `query R_z`:  amidst · in ·  aka · ES · ray ·  amid · bare · dot  *(init:  The ·  Simply ·  Fortunately ·  NASA ·  everyone)*

**Top keys:**

-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  you? Probably you were under the influence of a⟪ Uran⟫us transit
-  do it!' and then it happened". ⏎⏎⟪Two⟫ guys from
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  COVID-19.⏎⏎What’s your business worth?⏎⏎⟪Five⟫ things business
- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al
- , November 8, 2014⏎⏎S⟪ister⟫hood of
- .⏎Words appear on the screen.⏎⏎‘Combatant⟪ No⟫. 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  been dubbed “the natural Clomid,”⟦⏎⟧  →  ⟪S⟫oya  (0.19, h14)
-  is mostly a smartass way of saying⟦ Kid⟧  →  It's almost as if Taylor⟪ Hall⟫ is  (0.33, h14)
-  binary options brokers make money⏎⏎Instant payments⟦⏎⏎⟧  →  10⏎Minimum option price⏎⏎⟪How⟫ does  (0.37, h14)
-  IS tied to the series and is about⟦ Rock⟧  →  ! Here We Go! Rock⟪ Lee⟫/O  (0.47, h14)
-  starting “the largest trade war in economic⟦ history⟧  →   of the US-China trade war⟪ Us⟫ china  (0.21, h14)
- -04-20 20:21⟦⏎⏎⟧  →   Cross by Diana Gabaldon⟪ Online⟫⏎⏎⏎⏎  (0.21, h14)

