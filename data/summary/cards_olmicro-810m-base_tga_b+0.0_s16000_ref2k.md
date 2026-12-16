# Stage 4 Unit Cards: allenai/olmicro-810m-base — `tga_b+0.0_s16000_ref2k`

Frozen pre-norm SiLU DGA (NoPE), 64 held-out DCLM docs. Each featured unit shows its S-lens & R-lens weight reads (trained vs. ICA init, with cosines in the residual metric), its top key firings `⟪ ⟫`, and its top attention events `⟦query⟧ → ⟪key⟫`.

## Per-layer population summary (student forward pass)

| layer | firing rate (z > b) | key PR | work PR |
|---|---:|---:|---:|
| L4 | 0.507 | 19.1 | 19.5 |
| L9 | 0.512 | 18.6 | 20.5 |
| L14 | 0.498 | 19.6 | 19.9 |

## Featured units (top by work share per KV head)

### L4 kv0

#### L4 kv0 c126 (head h0) — work 0.048, rate 0.456 | cos(k, init)=0.13, cos(q, init)=0.14, cos(k, q)=+0.19

**Lens reads (trained; init in parentheses):**

- `key S`:  depressing ·  blunt · NEWS ·  nutshell · nThe ·  vm ·  manuals ·  Much  *(init:  judging ·  Judaism ·  Boise ·  openly ·  Heidi)*
- `key S_z`: NEWS ·  Dating · ittance · shr · ustomed ·  sortie ·  iar · /report  *(init:  Judaism ·  Heidi ·  Boise ·  judging ·  Spielberg)*
- `key R`:  where ·  saying ·  said ·  […]\n\n · Â ·  he ·  that ·  Young  *(init: illion · allen ·  his · rine · .after)*
- `key R_z`:  that ·  where ·  says ·  said ·  saying ·  kitchen · Â ·  Young  *(init: ,and ·  Fen · illion ·  Creek · .after)*
- `query S`:  UserProfile ·  artworks ·  tamil ·  novels ·  afternoon ·  twenties · _office ·  Colony  *(init: Young ·  Young ·  boss ·  funny ·  crew)*
- `query S_z`:  obt ·  tamil ·  Colony · CellValue · VILLE ·  appName ·  UserProfile ·  Prototype  *(init: -game · Game · game ·  Game ·  rider)*
- `query R`: , · / · ' · -adjust · -m · -g · ( · /re  *(init: his · he ·  mpl · off ·  path)*
- `query R_z`: , · / · -m · . · /m · /s · /re · -in  *(init: _path · .getPath · 路径 ·  path · \\t)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
- hi ("concentration") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan term
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ADOOP-1269⏎⏎DFS Scal⟦ability⟧  →  ⟪Uploaded⟫ image  (0.62, h0)
-  21 Minutes ago!⏎⏎The Fiery⟦ Cross⟧  →  ⟪Read⟫ The  (0.44, h0)
-  hence the similar title.smoke⏎⏎Pred⟦ator⟧  →  ⟪Pred⟫ator  (0.50, h0)
- Find a Lawyer⏎⏎More Options⏎⏎Donald⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.99, h1)
-  Brave New World, titled A Brave New⟦ World⟧  →  ⟪Tag⟫ Archives  (0.45, h0)
- ⏎Minimum option price⏎⏎How does binary⟦ options⟧  →  ⟪Gain⟫ up  (0.36, h0)

#### L4 kv0 c127 (head h0) — work 0.046, rate 0.451 | cos(k, init)=-0.06, cos(q, init)=-0.04, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`: NEWS ·  manuals ·  blunt ·  depressing ·  vm ·  nutshell · shr ·  Much  *(init: 25 ·  gender ·  Gender · \ttable · 47)*
- `key S_z`: NEWS ·  Dating · shr ·  sortie · ittance ·  SCSI · /report ·  Witnesses  *(init:  testcase · \ttable ·  Gender · .dtype ·  Garland)*
- `key R`:  where ·  said ·  saying · Â ·  […]\n\n ·  he ·  that ·  Young  *(init: ian · worker · ean · workers ·  bondage)*
- `key R_z`:  that ·  where ·  says ·  said ·  saying ·  kitchen · Â · CU  *(init: worker · workers ·  bondage ·  worker · min)*
- `query S`:  a ·  an ·  they ·  the · ”) ·  A · ’m ·  his  *(init: .Write · avi ·  Lama ·  gu · _utf)*
- `query S_z`: : · / ·  to ·  - · ) · - · ] ·  a  *(init:  gj · aju · .Write · _spi ·  Fitzgerald)*
- `query R`:  kind ·  KIND · sort · afa ·  things · thin ·  theirs ·  sorts  *(init: passes · urn · usch · rador · nge)*
- `query R_z`:  KIND · afa · ooo · _js · _CP ·  kind · _geom ·  ONE  *(init: passes ·  passing · #plt ·  Sass ·  Imp)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
- hi ("concentration") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan term
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  5020 Bergen⏎⏎proteome⟦ ⟧  →  ⟪•⟫ E  (0.41, h0)
-  free encyclopedia⏎  (Redirected⟦ from⟧  →  ⟪Act⟫ias  (0.60, h1)
- -China trade war Us china trade war start⟦.⏎⏎⟧  →  ⟪﻿⟫Us  (0.63, h0)
- Thanks lovelies!⏎⏎⏎Saturday, November⟦ ⟧  →  ⟪This⟫ blog  (0.35, h0)
-  Alexandre Landry in "Gabrielle⟦."⏎⟧  →  ⟪Review⟫:  (0.58, h0)
-  justice. This is what the police represent⟦.⏎⏎⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.40, h0)

#### L4 kv0 c108 (head h1) — work 0.022, rate 0.474 | cos(k, init)=0.21, cos(q, init)=0.53, cos(k, q)=+0.45

**Lens reads (trained; init in parentheses):**

- `key S`:  Tower ·  tower · Tower ·  tiles ·  panels ·  tile ·  Panels ·  CDs  *(init:  parfait ·  dri ·  HDF ·  garg ·  Perf)*
- `key S_z`:  Tower · Tower ·  tower ·  tiles ·  Panels ·  tile ·  Grammy ·  terminals  *(init:  parfait ·  garg ·  tqdm ·  _: ·  trab)*
- `key R`: idd · ERC · íd · igos · held · bing · ette ·  Basics  *(init:  REALLY · ́ · -esque ·  break · -ish)*
- `key R_z`: ERC ·  issued · íd ·  held ·  routinely · idd ·  intermitt · issued  *(init:  REALLY · -esque · -ish ·  Adv · Andy)*
- `query S`: .handle ·  parliament ·  Parliament ·  Tet ·  tiled ·  MP · liament · levelname  *(init:  forests ·  floors ·  metabolism ·  agriculture ·  rivers)*
- `query S_z`: .handle · (Cl · liament · ='',\n · .pg ·  tiled · Pg · fcntl  *(init:  metabolism ·  grinding ·  floors ·  subtree ·  dungeons)*
- `query R`:  Riders ·  rider ·  Adds · .hu ·  Extensions · idd · .Flat · igid  *(init:  (/ · /sl ·  while · icz · /tab)*
- `query R_z`:  rider ·  Riders ·  Adds · xpath ·  tiles · Tile ·  frenzy ·  olig  *(init:  while · /sl ·  (/ ·  worker · -workers)*

**Top keys:**

-  when a DFSClient request a new block for a⟪ file⟫.⏎⏎     
-  to build a team that is meant for vintage-era⟪ hockey⟫. What
- ) is a lime-green, Nearctic Saturniid⟪ moth⟫ in the
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  is to Hilary Duff.⏎⏎The Calgary Kingston⟪ hockey⟫ phenom
- astia is a benign hyperplasia of the⟪ breasts⟫ in men
-  family. Lilies are part of the genus Lil⟪ium⟫, which
-  helix in Brl1 is required for nuclear⟪ pore⟫ complex bi

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  production of FSH (Follic⟦le⟧  →   then kick starts production of F⟪SH⟫ (  (0.42, h1)
-  being wrong, since hockey is played on⟦ ice⟧  →  , since hockey is played on⟪ ice⟫.⏎  (0.86, h1)
- ) (2022). The Nuclear P⟦ore⟧  →  rl1 is required for nuclear⟪ pore⟫ complex  (0.67, h1)
-  lip, which is a uniquely-shaped pet⟦al⟧  →   which is a uniquely-shaped pet⟪al⟫.  (0.32, h1)
-  followed by a slow decompression of the⟦ gland⟧  →   in the submandibular⟪ gland⟫ duct  (0.33, h1)
-  DFSClient request a new block for a⟦ file⟧  →   request a new block for a⟪ file⟫.⏎⏎  (0.76, h1)

#### L4 kv0 c75 (head h1) — work 0.014, rate 0.506 | cos(k, init)=0.08, cos(q, init)=0.24, cos(k, q)=+0.46

**Lens reads (trained; init in parentheses):**

- `key S`:  burdens ·  payment ·  payments · Payment ·  burden ·  imposed ·  turnover ·  transactions  *(init:  focus ·  focusing ·  focused ·  emphasize ·  focuses)*
- `key S_z`: etration · arging · Payment ·  burdens ·  turnover ·  payments · ulsion ·  payment  *(init:  focus ·  focused ·  focusing ·  focuses ·  attention)*
- `key R`:  themselves · -and ·  another · /by ·  recipient · .ly · yst ·  methods  *(init:  attention ·  attent ·  devoted ·  Attention ·  dedicated)*
- `key R_z`:  within · -and ·  another ·  during ·  methods ·  oleh ·  unwitting · -the  *(init:  attention ·  attent ·  devoted ·  dedicated · -focused)*
- `query S`:  suspension ·  continuous ·  retention ·  lashes ·  deployed ·  imposed ·  lay ·  paying  *(init:  focus ·  passions ·  attention ·  focusing ·  passion)*
- `query S_z`:  suspension · binding · Binding ·  Bound ·  continuous · pressure ·  binding ·  Continuous  *(init:  focus ·  attention · -focus ·  Attention ·  focusing)*
- `query R`:  into ·  onto · ayers · ayer ·  multiple · -outs · AGAIN ·  wave  *(init:  attention ·  devoted ·  Attention ·  focus · Attention)*
- `query R_z`:  multiple · ayers · ayer ·  onto ·  into · -outs ·  wave · AGAIN  *(init:  attention ·  Attention ·  devoted ·  focus · Attention)*

**Top keys:**

-  degree of genetic similarity and the probability of point-source⟪ spread⟫ is unknown
-  provides victims, as tourists are more prone to taking⟪ risks⟫ while on
-  that are usually the good ones and giving playing time⟪ to⟫ those who
-  is changing, becoming increasingly invisible, menacing and the⟪ attack⟫ surface broad
-  that’s where the story ended. Systems became data⟪ dumping⟫ grounds,
-  to a balancing act, walking on a tightro⟪pe⟫ between two
-  Buddhist meditation or concentration practices designed to enhance sustained voluntary⟪ attention⟫, and
- ama sutras and prostitution was a form of sacred⟪ offering⟫ at temples

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  where the story ended. Systems became data⟦ dumping⟧  →   story ended. Systems became data⟪ dumping⟫ grounds  (0.87, h1)
-  man that don't involve laying the body⟦ on⟧  →   don't involve laying the body⟪ on⟫  (0.77, h1)
-  for e-learning is nothing but a new⟦ coat⟧  →  -learning is nothing but a new⟪ coat⟫ of  (0.91, h1)
-  it up with the frame, and dropped⟦ in⟧  →   with the frame, and dropped⟪ in⟫ each  (0.75, h1)
-  ten weeks beginning in March.⏎⏎Females⟦ lay⟧  →   beginning in March.⏎⏎Females⟪ lay⟫   (0.84, h1)
-  people should find work and not mooch⟦ off⟧  →   find work and not mooch⟪ off⟫ others  (0.65, h1)

### L4 kv1

#### L4 kv1 c30 (head h3) — work 0.054, rate 0.595 | cos(k, init)=0.42, cos(q, init)=0.31, cos(k, q)=+0.51

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe ·  precious · nThe · THE ·  Sevent ·  Perhaps ·  arguably ·  sevent  *(init: tbody · nThe ·  The ·  quint · The)*
- `key S_z`: 您 · Thank ·  sevent ·  THESE ·  wreak · Granted ·  ive · -transitional  *(init:  The ·  the · tbody · The · nThe)*
- `key R`: , · )L · -free · jem ·  himself · -colored · ! · -type  *(init:  now ·  newIndex ·  what ·  there ·  recent)*
- `key R_z`: , · -free · ! · )L · —a · -type · / · .  *(init:  what ·  newIndex ·  now ·  humble ·  there)*
- `query S`: \tserver ·  nov · \tcol · _simple · outfile ·  UserProfile ·  Rare · UpdateTime  *(init:  regional ·  narrow ·  Region ·  Regional · Regional)*
- `query S_z`:  nov · _SU ·  Graduate · \tcol · \tserver · UpdateTime ·  obt · _GLOBAL  *(init:  regional · /general ·  narrow ·  privately ·  SMALL)*
- `query R`: , ·  and · ' · -m · -g · / · /re · -in  *(init:  and ·  either · , · -sub ·  this)*
- `query R_z`: , · -m · /s · / · -g · /re · -in · -d  *(init:  and · , ·  this ·  it · -sub)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  sun sets behind a smokestack in Kansas City.⏎⏎⟪The⟫ sun sets
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  (2004)⏎⏎by Ronald W.⟦ Gl⟧  →  ⟪201⟫5  (0.64, h3)
- HER FUNCTIONS A study binaryoptions brokers org⟦ Peters⟧  →  ⟪Gain⟫ up  (0.76, h3)
- Brazil edition only)⏎  4.⟦ Stard⟧  →  ⟪K⟫ur  (0.69, h3)
- ⏎Format Type : Mass Market Paperback⏎⟦Number⟧  →  ⟪Read⟫ The  (0.89, h3)
- 3⏎    5020 Bergen⏎⏎⟦pro⟧  →  ⟪•⟫ E  (0.75, h3)
- . HADOOP-1269⏎⏎⟦DFS⟧  →  ⟪Uploaded⟫ image  (0.61, h3)

#### L4 kv1 c79 (head h3) — work 0.054, rate 0.620 | cos(k, init)=0.16, cos(q, init)=0.04, cos(k, q)=-0.11

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · Are · nThe ·  twenty ·  precious · :The · Wow ·  Bam  *(init:  accomplish ·  recognizable ·  breathtaking ·  anticipation ·  nurture)*
- `key S_z`: ===========\n · Thank · Inter · ("""\n · \tex · atisf ·  \n\n\n\n ·  Twenty  *(init:  groundwork ·  anticipation ·  animate ·  recognizable ·  initiate)*
- `key R`: , · )L · -type · " · jem · \n · -colored · -free  *(init:  !" · enda · \xa0 · laus · -minded)*
- `key R_z`: , · -free · -type · . · ! · -m · - · )  *(init:  !" · -minded · -born ·  XP ·  spikes)*
- `query S`:  At ·  a ·  In ·  To ·  an ·  I · At ·  my  *(init:  entrepreneur ·  competitor ·  incumbent · -author · result)*
- `query S_z`:  to ·  of · - ·  with ·  To ·  as ·  OF · /  *(init:  between · -between · -founder ·  competitor · craper)*
- `query R`:  things · ...] · ones ·  theirs · ooo ·  what ·  others · afa  *(init: aac ·  the ·  nobody · atology ·  experimentation)*
- `query R_z`: _geom · ə ·  a · ffee · ooo · tems · ft · _CP  *(init:  the · aac ·  nobody ·  inexperienced ·  experimentation)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  sun sets behind a smokestack in Kansas City.⏎⏎⟪The⟫ sun sets
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  for Car Accidents⏎⏎Brain Injury Lawyers⟦⏎⏎⟧  →  Brain Injury Lawyers⏎⏎⟪In⟫jury  (0.79, h3)
-  Of The Week (August 3,⟦ ⟧  →   (August 3, ⟪201⟫3  (0.88, h3)
-  provided by the Daily Intake Calculators⟦.⏎⏎⟧  →   for any specific health issues.⏎⏎⟪The⟫ Daily  (0.35, h3)
-  climate change is killing humans around the world⟦.⏎⏎⟧  →  Related Deaths to Climate Change⏎⏎⟪The⟫ sun  (0.39, h3)
-  if a doctor examines you (apart⟦ from⟧  →   examination will be normal apart from⟪ the⟫ muscles  (0.60, h3)
-  the midst of a data renaissance.⟦ For⟧  →   of a data renaissance.⟪ For⟫ many  (0.59, h3)

#### L4 kv1 c82 (head h2) — work 0.034, rate 0.522 | cos(k, init)=-0.00, cos(q, init)=0.02, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  Isn · -person ·  Software · -Man ·  Thesis · (slice ·  Man ·  Film  *(init: FW ·  QC · JA · GT ·  Rt)*
- `key S_z`: -Man ·  produit · .Extension · .Par · MAN · (slice ·  Isn ·  Essay  *(init: FW · JA ·  Rt ·  QC · WG)*
- `key R`: :\n\n · :\n ·  Stories ·  each · \ufeff\n\n ·  the · \xa0\n · ard  *(init: ...] ·  diff · irc ·  their · ifi)*
- `key R_z`:  the ·  Stories · :\n\n · :\n ·  each · ard · \ufeff\n\n · fter  *(init:  diff · 100 · -approved · ...] ·  despite)*
- `query S`:  tamil ·  nov · _simple ·  cities · _office · spirit · NETWORK ·  mundane  *(init: NZ ·  HB · ง ·  Z ·  EZ)*
- `query S_z`:  tamil ·  nov · VILLE · _volume · \tport · .YELLOW · CellValue · UpdateTime  *(init:  EZ ·  HB · NZ ·  구 ·  HBO)*
- `query R`: , · ' · -m · -adjust · / · . · ( ·  and  *(init: HT · drawing · holds · miner ·  Ethi)*
- `query R_z`: , · -m · . · / · ' · -in · ( · -adjust  *(init:  somewhat · -trigger · .cfg ·  newPos · drawing)*

**Top keys:**

-  detected!⏎⏎⏎⏎Oh boy. Its a disaster 6⟪ games⟫ in.
-  For LinkedIn's Endorsements⏎⏎David Berkowitz⟪ is⟫ vice president
-  <<⏎⏎Shiritsu Ebisu Chuugaku⟪ –⟫ Go!
-  series on game writing on Wednesday, yet Chuck Wend⟪ig⟫ has a
-  2011⏎⏎Black Hole⏎⏎A black hole⟪ is⟫ a region
- ⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald Sterling⟪,⟫ Free Speech
-  reality that is not accidental in “Gabrielle⟪,”⟫ Canadian filmmaker
- Twenty-Nine Medical Causes of “Schizophrenia⟪”⏎⏎⟫Excerpt

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Oh boy. Its a disaster 6⟦ games⟧  →  . Its a disaster 6⟪ games⟫ in  (0.75, h2)
- Minimum option price⏎⏎How does binary options⟦ brokers⟧  →   price⏎⏎How does binary options⟪ brokers⟫ make  (0.59, h2)
-  21 Minutes ago!⏎⏎The Fiery⟦ Cross⟧  →  Read The Fiery Cross⟪ by⟫ Diana  (0.65, h3)
-  my pet peeves is the misuse of⟦ Scripture⟧  →   misintepreted Scripture⟪ passages⟫⏎⏎  (0.90, h3)
- Find a Lawyer⏎⏎More Options⏎⏎Donald⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.77, h2)
-  similar title.smoke⏎⏎Predator of⟦ Flame⟧  →  Predator of Flame⟪⏎⏎⟫Good  (0.97, h3)

#### L4 kv1 c127 (head h2) — work 0.029, rate 0.512 | cos(k, init)=-0.12, cos(q, init)=0.08, cos(k, q)=-0.04

**Lens reads (trained; init in parentheses):**

- `key S`: -Man ·  Isn · MAN · -person ·  Software ·  Man · Man · (slice  *(init: ento ·  showcase ·  Perez · .namespace ·  mais)*
- `key S_z`: -Man · MAN ·  produit ·  Clim · .Par ·  VOL · \tcol · string  *(init: .namespace ·  mais · ento · Filed · .driver)*
- `key R`: :\n\n ·  Stories · \ufeff\n\n · :\n · \xa0\n ·  >>\n\n ·  each · ard  *(init:  some · chein · iana ·  onto · aysia)*
- `key R_z`:  Stories · \ufeff\n\n ·  >>\n\n · ard · :\n\n · isto ·  (\n\n ·  dramatically  *(init:  SOME ·  some ·  aw ·  rel ·  occasionally)*
- `query S`:  a ·  an ·  A ·  He ·  his ·  they ·  It ·  he  *(init: vertise · Requires ·  Replies · Recogn · .Sm)*
- `query S_z`:  a · / ·  to ·  - ·  A ·  To · To · :  *(init: vertise ·  WHETHER ·  Replies · _PORTS · icit)*
- `query R`:  kind ·  KIND · ones · sort · rog ·  ifs ·  kinds ·  theirs  *(init: Signature · idious ·  biting · roc · etimes)*
- `query R_z`:  KIND ·  kind ·  ifs · ones ·  sort · _geom · _js · <v  *(init: Signature · etimes ·  Occupational ·  biting · _VALID)*

**Top keys:**

-  detected!⏎⏎⏎⏎Oh boy. Its a disaster 6⟪ games⟫ in.
-  For LinkedIn's Endorsements⏎⏎David Berkowitz⟪ is⟫ vice president
-  series on game writing on Wednesday, yet Chuck Wend⟪ig⟫ has a
-  <<⏎⏎Shiritsu Ebisu Chuugaku⟪ –⟫ Go!
-  2011⏎⏎Black Hole⏎⏎A black hole⟪ is⟫ a region
- ⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald Sterling⟪,⟫ Free Speech
-  reality that is not accidental in “Gabrielle⟪,”⟫ Canadian filmmaker
-  a gun analogy. ⏎⏎EA is a shotgun⟪.⟫ They try

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.97, h2)
-  blue that surprised, shocked or stunned you⟦?⟧  →   surprised, shocked or stunned you⟪?⟫ Probably  (0.80, h2)
- , and exercise may help to prevent headaches⟦.⏎⟧  →   exercise may help to prevent headaches⟪.⏎⟫It  (0.88, h2)
- ⏎⏎How does binary options brokers make money⟦⏎⏎⟧  →   price⏎⏎How does binary options⟪ brokers⟫ make  (0.30, h2)
-  score board that showcase local high school teams⟦.⟧  →   that showcase local high school teams⟪.⟫ Each  (0.57, h2)
-  apart from each other and from other flowers⟦.⏎⏎⟧  →   each other and from other flowers⟪.⏎⏎⟫     (0.26, h2)

### L4 kv2

#### L4 kv2 c17 (head h4) — work 0.034, rate 0.426 | cos(k, init)=0.01, cos(q, init)=0.07, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`: :The · .The · nThe ·  The · >The · The · \tthe · THE  *(init: But ·  But · However ·  However ·  cows)*
- `key S_z`:  CHAPTER · ：\n\n · tbody · NEWS · ！” · ===========\n · \t\r\n\t\r\n ·  ”\n\n  *(init:  But ·  but · But · but · However)*
- `key R`:  Young ·  said ·  People · Â · usted · \ufeff\n ·  saying · \n\n  *(init: vig · ially · assign ·  however · ibble)*
- `key R_z`:  Young ·  Z · \n\n · ]\n\n ·  said ·  kitchen ·  people ·  People  *(init: assign ·  line ·  however ·  increasingly ·  heavily)*
- `query S`:  a ·  an ·  the · ”) · ']) · \r\n\t\t\r\n ·  A ·  his  *(init:  raised ·  basically · -ish ·  So · Abs)*
- `query S_z`: \\ ·   ·  - · / ·  to · : · ) ·  a  *(init:  raised · inct · ys ·  hemos · ful)*
- `query R`: afa ·  kind ·  KIND ·  things · thin ·  shortest ·  theirs · स  *(init: \xa0 · itar ·  module ·  Module · /mit)*
- `query R_z`: afa ·  KIND · ə · _geom · स · _js · tems ·  kind  *(init: Metric · _module · FIT ·  interns · /cal)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  works. It's what we're used to."⏎⏎⟪The⟫ Martell
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , I mean thank you, Indian Idol⟦!⏎⏎⏎⟧  →   mean thank you, Indian Idol⟪!⏎⏎⏎⟫m  (0.92, h4)
- . of rice is Rs. 572⟦.⟧  →  Aptitude - All⟪igation⟫ Or  (0.80, h4)
-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.98, h4)
-  from the proteostasis failure. ⟦⏎⏎⟧  →   and control of proteostasis⟪⏎⏎⟫Each  (0.50, h4)
-  13(3), 520.⏎⏎⟦To⟧  →  520. doi:10.⟪320⟫1  (0.18, h4)
- concentration") meditation practices.[2]⏎⏎⏎⟦The⟧  →   for hours on end.[1⟪]⟫ Sam  (0.12, h4)

#### L4 kv2 c127 (head h4) — work 0.032, rate 0.422 | cos(k, init)=0.04, cos(q, init)=0.03, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`: :The · .The · nThe · >The ·  The · The · \tthe · THE  *(init:  declaring ·  Jean ·  labeled ·  disclose ·  stare)*
- `key S_z`:  CHAPTER · tbody · ！” · ===========\n · ：\n\n ·  ”\n\n · NEWS · ==========\n  *(init:  declaring ·  disclose · † ·  Jean ·  einer)*
- `key R`:  Young ·  said ·  People · \ufeff\n ·  saying · usted ·  he · Â  *(init: ilate ·  Pas ·  landed · .Direct · flower)*
- `key R_z`:  Young ·  Z ·  said ·  people · ]\n\n ·  kitchen ·  People · \n\n  *(init:  être ·  Pas ·  bare ·  landed ·  regardless)*
- `query S`:  tamil · _office ·  UserProfile ·  afternoon ·  sorrow ·  fallout ·  novels ·  Prototype  *(init: College · Fresh ·  hospitalized ·  college ·  shrine)*
- `query S_z`:  tamil · orpor · \tport · VILLE ·  weitere ·  Prototype ·  Colony ·  sopr  *(init:  Bau · College · Inicio · (signature · MIC)*
- `query R`: , · / ·  and · ' · . · -adjust · -m · -g  *(init:  World ·  Worlds · ổ · hold · asis)*
- `query R_z`: , · . · / · -m · -in · /s · /re · -g  *(init:  World ·  Worlds · ổ ·  furnishings · asis)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  works. It's what we're used to."⏎⏎⟪The⟫ Martell
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  531 530 PART IV HIG⟦HER⟧  →  ⟪Gain⟫ up  (0.66, h4)
-  Page⏎Add New Page Talk0⏎⏎⏎⟦Trans⟧  →  ⟪Psych⟫ology  (0.43, h4)
-  Lawyer⏎⏎More Options⏎⏎Donald Sterling,⟦ Free⟧  →  ⟪Skip⟫ to  (0.53, h4)
-  together at Fraser's Ridge. Jamie gets⟦ called⟧  →  ⟪Read⟫ The  (0.72, h4)
-  hence the similar title.smoke⏎⏎Pred⟦ator⟧  →  Predator of Flame⟪⏎⏎⟫Good  (0.23, h4)
-  April 1st, little Miss Gr⟦acen⟧  →  ⟪Wednesday⟫,  (0.35, h4)

#### L4 kv2 c101 (head h5) — work 0.015, rate 0.507 | cos(k, init)=0.00, cos(q, init)=0.07, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`: >The · .The · nThe · :The · .This · >This · The · We  *(init:  unsettling ·  primarily ·  how ·  decades ·  combating)*
- `key S_z`: __':\r\n · >We · ===========\n · __':\n · .This · __":\n · /she · ===\n  *(init:  scripted ·  how ·  combating ·  decades ·  fields)*
- `key R`:  here ·  recent ·  certainly ·  lately ·  always · eft ·  but ·  recently  *(init:  Channel · IAN ·  record · -channel · engl)*
- `key R_z`:  certainly ·  always ·  here ·  obviously ·  but ·  keyword ·  lately ·  there  *(init: -channel ·  brave ·  Channel ·  meilleur ·  European)*
- `query S`: YOUR · Your · 你 · !) · 'll ·  YOUR · .H · ==  *(init: 743 · 973 · .’”\n\n ·  })\n\n\n · 860)*
- `query S_z`: == · =_ · :\\ · = · -> ·  yours · — ·  =  *(init: 743 · /node · 973 · edition · 607)*
- `query R`: eft · bef ·  hereby ·  things ·  fool · mighty ·  shortest · SELF  *(init: adh · ALES · olver · gil ·  slog)*
- `query R_z`: eft ·  fool · bef · .RES · csi · give ·  breadcrumbs · ached  *(init:  despite · ALES · ูล · gil ·  although)*

**Top keys:**

-  take to address the problem and to evaluate responses.⟪ The⟫ guide addresses
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  works. It's what we're used to."⏎⏎⟪The⟫ Martell
-  we could face if emissions continue to grow unchecked.⏎⏎⟪The⟫ effects of
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  The size and number, as well as⟦,⟧  →   and number, as well as⟪,⟫ symptoms  (0.62, h5)
- 700 kilojoules (kJ).⟦ ⟧  →  ojoules (kJ).⟪ ⟫ Many  (0.83, h5)
- 2018, after the Dutch government gave⟦.A⟧  →  , after the Dutch government gave⟪.A⟫ brief  (0.38, h5)
-  quick, and fun to listen to.⟦ ⟧  →   and fun to listen to.⟪ ⟫ I  (0.49, h5)
-  to release Healthy Eggs during ovulation.⏎⟦   ⟧  →   Healthy Eggs during ovulation.⏎⟪   ⟫ F  (0.50, h5)
- elimination of non-functional proteins etc..⟦ ⟧  →  ostasis, is achieved via⟪ ⟫balance  (0.69, h5)

#### L4 kv2 c93 (head h4) — work 0.015, rate 0.529 | cos(k, init)=0.15, cos(q, init)=0.26, cos(k, q)=+0.52

**Lens reads (trained; init in parentheses):**

- `key S`:  trials ·  monitoring · Monitoring ·  randomized ·  trained ·  optimizing ·  training ·  degradation  *(init:  CAT · ETO ·  CBC ·  Eval · %c)*
- `key S_z`:  trials ·  randomized · itized · _trials · -trained ·  pesticide ·  Trials ·  trained  *(init:  to · %c ·  CAT ·  CBC · ach)*
- `key R`: Intensity · nev · ."</ · ис ·  themselves · hythm ·  testers · atches  *(init: script ·  Casting · دي ·  Script · ownload)*
- `key R_z`: 黑 ·  CreateTable ·  testers · -test ·  sessions · nev ·  assertTrue · apache  *(init:  temporarily · script · .cuda ·  Grass ·  Help)*
- `query S`:  efficacy ·  treatments ·  evolving ·  forecasting ·  sklearn ·  blasting · Benefits · .filter  *(init:  degradation ·  repair ·  deficiencies ·  deficit ·  deficits)*
- `query S_z`:  sklearn · .filter · trained ·  treatments ·  efficacy · Validators · .query · .score  *(init: .repaint ·  slope · slope ·  deficit · -pencil)*
- `query R`:  tune · ificial ·  instead ·  compared ·  patch ·  testing ·  patches ·  versus  *(init: Instance · eler ·  coached · ered ·  fences)*
- `query R_z`:  compared · ificial ·  tune ·  instead · -testing ·  testing ·  patch ·  test  *(init: _VERBOSE · Instance ·  fences ·  coached ·  Knox)*

**Top keys:**

-  implementing layered defenses, tools with artificial intelligence and machine⟪ learning⟫, establishing
- : Gupta et al. raise important issues regarding molecular⟪ profiling⟫ as an
-  market cycles then you want to incorporate the amount of⟪ data⟫ that covers
-  strategic objectives broadened, and we wanted to leverage⟪ technology⟫ to increase
-  need is to be empowered to achieve their potential through⟪ education⟫, environmental
-  categorized groups as homogenous and privilege category-confirming⟪ information⟫ in memory
- . Youtube is a search engine, and video SEO⟪ techniques⟫ aren't
-  can dispense with such men; thanks to modern⟪ methods⟫ of communication

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ense with such men; thanks to modern⟦ methods⟧  →   such men; thanks to modern⟪ methods⟫ of  (0.24, h4)
-  invest by implementing layered defenses, tools with⟦ artificial⟧  →   implementing layered defenses, tools with⟪ artificial⟫ intelligence  (0.82, h4)
- , antibiotics and aquatic biocides that⟦ damage⟧  →   antibiotics and aquatic biocides⟪ that⟫ damage  (0.27, h4)
-  information in memory as well as category-confirm⟦ing⟧  →  ogenous and privilege category-confirming⟪ information⟫ in  (0.59, h4)
-  by single-enzyme PFGE is necessary⟦ to⟧  →   by single-enzyme PFGE⟪ is⟫ necessary  (0.20, h4)
-  exposure that has resulted from recent human-induced⟦ warming⟧  →   has resulted from recent human-induced⟪ warming⟫,  (0.11, h4)

### L4 kv3

#### L4 kv3 c15 (head h7) — work 0.048, rate 0.447 | cos(k, init)=0.51, cos(q, init)=0.16, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`: NEWS ·  Thesis · 我们 · nThe · ===========\n ·  Software ·  manuals · Our  *(init:  cave ·  homers ·  GraphQL ·  Snapchat ·  Simpsons)*
- `key S_z`: NEWS · ===========\n ·  Thesis · tbody · .…\n\n · }', · \t\r\n\t\r\n · \r\n    \r\n  *(init:  homers ·  cave ·  GraphQL · Elf · InstanceId)*
- `key R`:  really ·  where ·  saying · \n\n ·  FULL ·  he ·  actually ·  truly  *(init: -like · -ish · CES ·  upgraded · .Builder)*
- `key R_z`:  where · \n\n ·  that ·  really · , ·  truly ·  actually ·  most  *(init:  upgraded · -like · -ish ·  pretty ·  DAYS)*
- `query S`:  inventions · _office ·  freshwater ·  artworks ·  UserProfile ·  twenties · spirit ·  tamil  *(init:  LOVE ·  videos ·  teamwork ·  gameplay ·  Game)*
- `query S_z`: _office ·  tamil ·  Colony ·  obt ·  więcej ·  artworks · VILLE · NETWORK  *(init:  LOVE ·  Game ·  teamwork ·  PLAY ·  game)*
- `query R`: , · . · / · ' · -m · -g · -in · -adjust  *(init: tin · -using · .Response ·  survival ·  field)*
- `query R_z`: , · . · / · -m · -in · /ex · -g · /re  *(init: -using · .Response · -field ·  Loft ·  Miles)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  does binary options brokers make money⏎⏎Instant⟦ payments⟧  →   options brokers make money⏎⏎Instant⟪ payments⟫⏎⏎  (0.59, h7)
-  hence the similar title.smoke⏎⏎Pred⟦ator⟧  →  ⟪Pred⟫ator  (0.32, h7)
- Find a Lawyer⏎⏎More Options⏎⏎Donald⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.78, h6)
-  assembles in a cell.⏎⏎MOL⟦222⟧  →  ⟪•⟫ E  (0.43, h6)
-  for Problem-Oriented Policing⏎⏎⟦Power⟧  →   for Problem-Oriented Pol⟪icing⟫⏎⏎  (0.51, h7)
- inae.[1] It has a⟦ wings⟧  →  -green, Nearctic Saturniid⟪ moth⟫ in  (0.47, h7)

#### L4 kv3 c17 (head h7) — work 0.047, rate 0.449 | cos(k, init)=0.21, cos(q, init)=0.09, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`: NEWS ·  Thesis · ===========\n · nThe · 我们 ·  Software ·  manuals · THE  *(init:  printing ·  collisions ·  sieve ·  bricks ·  complains)*
- `key S_z`: ===========\n · NEWS ·  Thesis · .…\n\n · \t\r\n\t\r\n · \r\n    \r\n · tbody ·  >>\n\n  *(init:  sieve ·  printing · isman · encryption ·  complains)*
- `key R`:  where ·  really · \n\n ·  saying ·  FULL ·  he · , ·  actually  *(init: hir · .\n\n ·  hur · vard · eroon)*
- `key R_z`: \n\n ·  where · , ·  that ·  really ·  truly ·  actually ·  says  *(init:  hur · .\n\n ·  However · vard ·  :)\n\n)*
- `query S`:  a ·  an ·  the ·  they · ”) ·  A ·  his · '])  *(init: _bins · _RSA · _lib · uft · _sku)*
- `query S_z`: ) ·  a ·  to · ] · / · : · > · }  *(init: _lib · _reserved · globals · uft · _sku)*
- `query R`:  kind ·  KIND · thin ·  things · ones ·  theirs · aviest · ils  *(init:  unless ·  aside · rint ·  whenever · UNT)*
- `query R_z`:  KIND · _js · )(\n · ə · afa · _geom · aviest · ooo  *(init:  unless ·  if ·  whenever ·  whichever · rint)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  5020 Bergen⏎⏎proteome⟦ ⟧  →  ⟪•⟫ E  (0.56, h7)
-  Action, activity and the chance to play⟦⏎⏎⟧  →  ⟪Say⟫ it  (0.69, h7)
-  of knowledgeable and passionate fisheries. Fish Watch⟦ is⟧  →  ⟪Tag⟫ Archives  (0.37, h7)
-  for black holes of stellar mass or greater⟦.⏎⟧  →   2011⏎⏎Black Hole⟪⏎⏎⟫A  (0.34, h7)
-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.76, h7)
-  binary options brokers make money⏎⏎Instant payments⟦⏎⏎⟧  →  up to 92%⏎Minimum⟪ deposit⟫⏎  (0.57, h7)

#### L4 kv3 c53 (head h6) — work 0.016, rate 0.505 | cos(k, init)=0.15, cos(q, init)=0.32, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`:  businesses ·  bacteria ·  consumers · _shop ·  creatures · Adult ·  transformed · organisms  *(init:  engineering ·  technological ·  engineers · engineering · Engineering)*
- `key S_z`: _shop · ableObject · .persistent · (forms · aging · /Application · avity · apeut  *(init:  engineering ·  engineers · Engineering · engineering · otechnology)*
- `key R`: ”— · []. · .”\n · ”\n ·  autonom · Humans · Behavior ·  humans  *(init:  engineering ·  Engineer ·  Engineering ·  Engineers · /engine)*
- `key R_z`:  relationships · -dis · Humans ·  autonom ·  cann ·  humans · []. ·  Relationships  *(init:  Engineer ·  engineering ·  Engineering · Engineering ·  Engineers)*
- `query S`:  tableName ·  inventory · _valid · (transaction · VENTORY · .preventDefault · Merchant · (forms  *(init:  industrial ·  architectural ·  Autodesk · surface ·  semiconductor)*
- `query S_z`: Merchant · .preventDefault · .Modified ·  tableName · ments · /entities · _valid · (forms  *(init:  Autodesk ·  CNC ·  problème · urface ·  manufact)*
- `query R`: aca · iens · ож ·  chain · ilia ·  {}. ·  discharge · [].  *(init:  engineering ·  Engineering · Engineering ·  engineers ·  Engineers)*
- `query R_z`: aca ·  discharge · ож ·  {}. · []. ·  incarceration ·  frenzy · inden  *(init:  engineering · Engineering ·  Engineering ·  engineers ·  Engineers)*

**Top keys:**

-  - a “life record” of proteins within⟪ cells⟫ including when
- Tourism is an interactive relationship among tourists, local⟪ businesses⟫, and
-  can have many reasons for wanting to know what your⟪ company⟫ is worth
-  being kid tolerant and kid friendly." Indeed, restaurant⟪ operators⟫ fnd
-  ensure an increase in value or economic efficiency for the⟪ company⟫. Guill
-  and Ploog on the social behavior of squirrel⟪ monkeys⟫ with frontal
-  your G.P. or an Accredited Practising⟪ Diet⟫itian (
- .⏎⏎CSP Daily News spent some time with c⟪-store⟫ development and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the company’s value by reviewing forecasted⟦ earnings⟧  →  ’s value by reviewing forecasted⟪ earnings⟫ or  (0.16, h6)
-  proteostasis⏎⏎Each cell must⟦ keep⟧  →   of proteostasis⏎⏎Each⟪ cell⟫   (0.54, h7)
-  high level of service, meaning bringing their⟦ food⟧  →  're going to be a family⟪ restaurant⟫.  (0.45, h7)
-  make money attentional dysfunctions predict social⟦ deficits⟧  →   attentional dysfunctions predict social⟪ deficits⟫ in  (0.29, h7)
-  especially if you can easily develop 30⟦ stores⟧  →  . For the vast majority of⟪ chains⟫ that  (0.28, h6)
-  an interactive relationship among tourists, local businesses⟦,⟧  →   relationship among tourists, local businesses⟪,⟫ and  (0.18, h6)

#### L4 kv3 c18 (head h7) — work 0.014, rate 0.504 | cos(k, init)=0.25, cos(q, init)=0.41, cos(k, q)=+0.50

**Lens reads (trained; init in parentheses):**

- `key S`:  Books ·  Literature ·  ebook ·  books ·  suggested ·  published ·  suggestions ·  book  *(init: =read ·  Publication · .ncbi ·  Ü · References)*
- `key S_z`:  Explanation · OURCES · maries ·  Ebook · PageIndex · rowsing · _published ·  ISBN  *(init: .ncbi ·  Publication · References · —— · ural)*
- `key R`:  prompts ·  scientific ·  Contents ·  scientifically ·  ingest ·  contents · ITER ·  library  *(init:  cover ·  publication ·  pages ·  covers ·  articles)*
- `key R_z`:  prompts · HELP ·  Prometheus ·  recommending ·  Dart ·  HELP ·  scholarly ·  scientific  *(init:  pages ·  publication ·  articles ·  covers ·  cover)*
- `query S`: _published ·  prose ·  wording ·  Explanation ·  quotations · _clear ·  novelist · ,.\n\n  *(init:  analysis · Analysis ·  Analysis ·  analyzed · 析)*
- `query S_z`: _published · PageIndex ·  Engl ·  Explanation · SOURCE · maries · OURCES ·  Ebook  *(init: 析 ·  rhet · uide · Analysis ·  analysis)*
- `query R`: acin ·  spec · ich · .Metadata ·  Besch · bib ·  Personally · asting  *(init:  researcher ·  research ·  Study ·  study ·  thesis)*
- `query R_z`:  spec · acin · =text ·  suggestions ·  Vermont ·  cider · .Metadata · ationale  *(init:  researcher ·  research ·  study ·  empirical ·  journal)*

**Top keys:**

- -caused climate change, according to alarming new research⟪ published⟫ in Nature
- My "favorite" misintepreted Scripture⟪ passages⟫⏎⏎One
-  trying an anti-inflammatory painkiller.⏎Always read the⟪ leaf⟫let which
- , Regulations and Compartmentalization⏎⏎Academic⟪ article⟫⏎ 
- ⏎⏎The values provided by the Daily Intake Calcul⟪ators⟫ are approximate
- 9. Are there any popular books you refuse to⟪ read⟫?⏎I
-  Deadspin compiled a list of tweets about free speech⟪.⟫ A newspaper
- 's responses called out in each section of the⟪ article⟫. I

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  new research published in Nature Climate Change.⟦ Its⟧  →  , according to alarming new research⟪ published⟫ in  (0.24, h7)
-  and order of the community.⏎⏎The American⟦ Heritage⟧  →   of the community.⏎⏎The American⟪ Heritage⟫ Dictionary  (0.80, h7)
-  are pregnant or breast-feeding, there⟦ are⟧  →  killer.⏎Always read the leaf⟪let⟫ which  (0.19, h7)
- .⏎⏎The review by Maier et al⟦ provides⟧  →   review by Maier et al⟪ provides⟫ a  (0.53, h7)
- ⏎  • Show author(s) (⟦202⟧  →   pages.⏎Academic literature review⟪⏎⟫   (0.45, h7)
- 3:3⏎⏎Two problems with this⟦ passage⟧  →   misintepreted Scripture⟪ passages⟫⏎⏎  (0.24, h7)

### L4 kv4

#### L4 kv4 c81 (head h8) — work 0.033, rate 0.582 | cos(k, init)=-0.04, cos(q, init)=0.13, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably ·  desperately ·  commonplace ·  overwhelmingly ·  dearly ·  supposedly ·  arguably ·  ironically  *(init:  pulls ·  huge ·  pulled ·  pack ·  crates)*
- `key S_z`:  dearly ·  firsthand ·  simplement ·  commonplace ·  seulement · existent · pathname ·  offseason  *(init: , ·  crates · ,user · ,arg · ,st)*
- `key R`: ► · pte ·  » · OST ·  \xa0 · mage · Experiment · _ns  *(init: gie · king · ug · ls · land)*
- `key R_z`: ► ·  xo · _ns · -js ·  belong ·  clap ·  mug · PrimaryKey  *(init: king · strt · gie · ug · CKER)*
- `query S`:  a ·  an ·  He ·  they ·  the ·  A ·  he ·  his  *(init: Gre · erguson · Trigger · vk ·  turf)*
- `query S_z`: / ·  a ·  to ·  - · : · to · - · a  *(init: vk · , · erguson ·  meget · Gre)*
- `query R`:  kind ·  KIND ·  ifs ·  theirs ·  kinds · thin · rog ·  things  *(init: INGS · king · aging · /he · young)*
- `query R_z`:  ifs ·  KIND · _js · _geom ·  kind · ooo · tems · _meter  *(init: king · upper · aging · young · INGS)*

**Top keys:**

-  governments, is in the midst of a data re⟪naissance⟫. For
-  shocked or stunned you? Probably you were under the⟪ influence⟫ of a
-  helping Haiti have focused on large programs and government intervention⟪.⟫ My experience
-  the rage these days if you are an avid fan⟪ of⟫ cocktails.
-  Migration', as I don't see how PHP fits⟪ into⟫ the equation
- Increased behavioral deterioration occurs and the person may be believed⟪ to⟫ have a
-  they typically carry large sums of money and other valu⟪ables⟫. Second
- ated to make headlines and causing widespread damages to enterprises⟪.⟫ The truth

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you’ve ever been poor, you know⟦ that⟧  →   ever been poor, you know⟪ that⟫ IKE  (1.00, h8)
- , and exercise may help to prevent headaches⟦.⏎⟧  →   exercise may help to prevent headaches⟪.⏎⟫It  (1.00, h8)
-  profiling as an epidemiologic tool (1⟦).⟧  →   an epidemiologic tool (1⟪).⟫ First  (1.00, h8)
-  is small, can be a daunting task⟦.⟧  →  , can be a daunting task⟪.⟫ Management  (0.99, h8)
-  that Colombia becomes the regional hub for operations⟦.⟧  →   becomes the regional hub for operations⟪.⟫ On  (1.00, h8)
-  from the proteostasis failure. ⟦⏎⏎⟧  →   proteostasis failure. ⟪⏎⏎⟫My  (0.97, h8)

#### L4 kv4 c68 (head h8) — work 0.031, rate 0.582 | cos(k, init)=0.10, cos(q, init)=0.13, cos(k, q)=-0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably ·  desperately ·  commonplace ·  overwhelmingly ·  supposedly ·  relentlessly ·  ironically ·  badass  *(init: rome · illi · ри · acier · izar)*
- `key S_z`:  simplement · existent ·  commonplace ·  dearly ·  seulement ·  firsthand ·  relentlessly ·  understandably  *(init: ly · ome · ive · ious · rome)*
- `key R`: ► ·  » · _ns · pte · OST · Experiment · 稿 ·  following  *(init: xic · akis · eto · otto · ount)*
- `key R_z`: _ns · ► · -js ·  belong · Experiment ·  xo · ADING · _ta  *(init: xic · onal ·  impost ·  cocos · ounding)*
- `query S`:  evenings ·  innovate · outfile ·  invent ·  afternoon ·  evening ·  novels ·  inventions  *(init:  Bulgaria ·  butterfly ·  jewellery ·  hypocrisy ·  gigantic)*
- `query S_z`: outfile · UpdateTime · ancybox · \tport ·  futures · _volume ·  tamil ·  Evening  *(init:  whims ·  pixmap ·  butterfly ·  fruity ·  Hydra)*
- `query R`: , · ' · -g · -adjust · -m · / · -in · /re  *(init: -like · (ph · ès ·  after · ruc)*
- `query R_z`: , · -m · -in · -g · / · /re · /ex · '  *(init:  after · (ph ·  with · -like · ruc)*

**Top keys:**

-  governments, is in the midst of a data re⟪naissance⟫. For
-  the rage these days if you are an avid fan⟪ of⟫ cocktails.
-  shocked or stunned you? Probably you were under the⟪ influence⟫ of a
-  first love for an engaging young couple, who happen⟪ to⟫ have intellectual
-  helping Haiti have focused on large programs and government intervention⟪.⟫ My experience
- ated to make headlines and causing widespread damages to enterprises⟪.⟫ The truth
-  cheap political point. Below represent some I'm aware⟪ of⟫:⏎⏎1
-  your attention vaguely (ok, if I want you⟪ to⟫ visit and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . The interesting parts were few and far⟦ between⟧  →   interesting parts were few and far⟪ between⟫,  (1.00, h8)
-  of the group’s worst singers at the⟦ forefront⟧  →   group’s worst singers at the⟪ forefront⟫,  (1.00, h8)
-  and ignorance. And there's always a⟦ loophole⟧  →  . And there's always a⟪ loophole⟫ out  (1.00, h8)
-  rather than go through all the nitty⟦ gritty⟧  →   go through all the nitty⟪ gritty⟫,  (1.00, h8)
-  such as your business quickly scans the blog⟦osphere⟧  →   your business quickly scans the blog⟪osphere⟫ of  (1.00, h8)
-  after decades of debate and proselyt⟦izing⟧  →   of debate and proselyt⟪izing⟫ about  (0.98, h8)

#### L4 kv4 c47 (head h8) — work 0.016, rate 0.445 | cos(k, init)=0.12, cos(q, init)=0.22, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`:  Plasma ·  Surveillance ·  Venezuel ·  Arn ·  sinh · .Bitmap ·  polyester ·  Polyester  *(init:  Orlando ·  Manhattan ·  Panda ·  Philips ·  Slovakia)*
- `key S_z`:  sinh ·  Venezuel · ulton ·  Plasma ·  Arn ·  ethanol ·  Universidad ·  Arbeits  *(init:  Manhattan ·  Orlando ·  Panda ·  Finnish ·  Philips)*
- `key R`:  (< ·  and · /L · /non · /div · /ph ·  (> · /C  *(init: apore ·  actually ·  Santana · ville · -like)*
- `key R_z`:  and ·  (< · /div · /j · /non ·  ( · -based · /L  *(init:  actually ·  allow ·  effectively · -like ·  Santana)*
- `query S`: \tb · *b · \tB · (V · Lib · -In · \tV · \tC  *(init:  Norway ·  Oman · Fran ·  Nordic · Min)*
- `query S_z`: *b · Lib · \tb · \tV · /lib · (V · -lib · \tB  *(init:  Milano · mans · ylon ·  Portug · Min)*
- `query R`: ur · , · less · oriously · ir · -g · ol · men  *(init: stad · shire · /Y · yre · -Y)*
- `query R_z`: ur · -g · , · -B · cludes · less · -in · -T  *(init: -Y ·  lets · -P · -European · -educated)*

**Top keys:**

-  on your internet browser to use the DI calculator.⏎⏎⟪kJ⟫ per day
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
- uttas · Mahayana Sutras⏎⟪Vin⟫aya ·
-  • Drill⏎⏎Total Cost: $140⏎⏎C⟪ubby⟫ inspiration⏎⏎
- .g. blocksMap, datanodeMap,⟪ leases⟫, needed
-  • Show author(s) (2022). An⟪ amph⟫ipath
-  you? Probably you were under the influence of a⟪ Uran⟫us transit
-  Cyrus is to Hilary Duff.⏎⏎The Calgary⟪ Kingston⟫ hockey phen

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  simply to make a better cocktail.⏎⏎C⟦ock⟧  →   the use of egg whites in⟪ cocktail⟫ recipes  (0.40, h8)
-  it below.⏎⏎  • Soya Iso⟦fl⟧  →  Soya⟪ Iso⟫fl  (0.23, h9)
-  Daily Intake Calculators.⏎⏎The Australian⟦ Food⟧  →  ake Calculators.⏎⏎The Australian⟪ Food⟫ and  (1.00, h8)
-  it Source. [make sure you select⟦ IM⟧  →  All subfolders) from one⟪ imap⟫ server  (0.32, h8)
-  quasi-governmental agency. Wait ...⏎⏎Are⟦ Sports⟧  →  al agency. Wait ...⏎⏎Are⟪ Sports⟫ Le  (0.98, h8)
- secta⏎Order: Lepid⟦opt⟧  →  ⏎Order: Lepid⟪opt⟫era  (1.00, h8)

#### L4 kv4 c7 (head h8) — work 0.015, rate 0.557 | cos(k, init)=0.13, cos(q, init)=-0.01, cos(k, q)=-0.37

**Lens reads (trained; init in parentheses):**

- `key S`: \tcol ·  Emerging ·  Colon ·  colon ·  Farm ·  col ·  Pou ·  epub  *(init:  Many ·  fifteen ·  slid ·  eighteen ·  blind)*
- `key S_z`: \tcol · icol ·  Pou ·  Colon ·  Maur · comb ·  epub · ,col  *(init:  Many ·  slid · rieved ·  testified ·  fifteen)*
- `key R`: ton ·  Meanwhile · aston · ize · tre · /New · beer · usted  *(init: lobal ·  organis · organisation · gli · ".\n)*
- `key R_z`:  Meanwhile · -st · 345 ·  may ·  is · tre ·  Could · aston  *(init: )))\n · "All ·  Bishop · "T · "D)*
- `query S`:  supposedly ·  primarily ·  largely ·  mainly ·  hopefully ·  mostly ·  presumably ·  basically  *(init:  te ·  Te ·  Nit ·  TN ·  Tennessee)*
- `query S_z`:  supposedly ·  itself ·  noteworthy ·  sizable ·  admittedly ·  themselves · entimes ·  wholly  *(init:  te ·  Die · .tx · mt ·  mt)*
- `query R`: (be · anos · -before · ingular ·  something · _connect ·  certain ·  proof  *(init: -exc · ening ·  into · _into · lobal)*
- `query R_z`: (be · -before · ingular · _gc · (COM ·  waking · fila · _sg  *(init:  within · -exc · ening ·  PEN ·  inside)*

**Top keys:**

- FI 211 Oct / Nov 2009⏎⏎⟪Pin⟫ It⏎⏎
-  dissemination of highly similar but nonidentical clones.⏎⏎⟪G⟫upta
-  Albany, SUNY⏎Site Menu ▼⏎⏎⟪Cr⟫imes Against
- -the-#@!%# is primeau,⟪ col⟫ton or
- -Nine Medical Causes of “Schizophrenia”⏎⏎⟪Ex⟫cerpted
- , we saw over 500 million customers of the⟪ Mar⟫riot hotels
-  Singh, who instantly appeared embarrassed at the welcome.⟪ D⟫ressed in
-  no one can change unless specific conditions are met.⏎⏎⟪Bl⟫ah,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . These types are classified as epiphy⟦tes⟧  →  ⟪The⟫ Difference  (0.36, h9)
-  few black feathers landed on top of Vent⟦us⟧  →  ⟪Hell⟫'s  (0.47, h9)
-  panel could provide enough direct current (DC⟦),⟧  →  ⟪Ay⟫iti  (0.49, h9)
-  the headquarters, I change into the combat⟦ant⟧  →  ⟪Chapter⟫   (0.47, h9)
-  eat.' " -- 2 Thess⟦alon⟧  →  ⟪Thursday⟫,  (0.67, h9)
-  the chance to play⏎⏎566946377⟦6⟧  →   to play⏎⏎566946377⟪6⟫_a  (0.51, h9)

### L4 kv5

#### L4 kv5 c127 (head h11) — work 0.044, rate 0.416 | cos(k, init)=0.02, cos(q, init)=0.04, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`: nThe · :The · >The ·  The ·  vm · .The · The · tbody  *(init: Second · だ · skb ·                 · .We)*
- `key S_z`: tbody ·  vm · 」\n\n · Addresses ·  Transformers ·  hb ·  UTF · NEWS  *(init: だ ·                 · skb · ция · ccess)*
- `key R`:  he ·  past · lessly ·  said ·  himself ·  saying · He ·  Astr  *(init: oud · aidu ·  subsystem ·  issue · aims)*
- `key R_z`:  says ·  literally · CU · , · pr ·  Astr ·  said ·  restaurant  *(init:  shipment ·  issue · /kg ·  issued ·  KM)*
- `query S`: \tserver ·  melodies ·  UserProfile ·  tamil ·  twenties ·  december ·  Colony ·  novels  *(init:  hij · _BUSY ·  readily ·  highways ·  requirement)*
- `query S_z`:  tamil ·  Colony ·  obt · \tserver ·  UserProfile · Depart ·  sopr · 监  *(init:  hij · _BUSY ·  Hij ·  Gst · IZED)*
- `query R`: , · -adjust ·  and · -g · / · . · /ex · '  *(init: aign · ochen ·  Tickets ·  tickets ·  ticket)*
- `query R_z`: , · . · / · /ex · -g · -m · -in · -adjust  *(init:  PP ·  tickets · ochen ·  ticket ·  Nach)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  as the main source of our country’s food.⟪ The⟫ norm for

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 2 0 1 4 Each⟦ location⟧  →  ⟪Restaurant⟫ Development  (0.38, h11)
- Find a Lawyer⏎⏎More Options⏎⏎Donald⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.71, h10)
-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.61, h11)
- ⏎Minimum option price⏎⏎How does binary⟦ options⟧  →   option price⏎⏎How does binary⟪ options⟫ brokers  (0.46, h10)
-  hence the similar title.smoke⏎⏎Pred⟦ator⟧  →  Predator⟪ of⟫ Flame  (0.23, h11)
-  the letters of the word ‘BLOAT⟦ING⟧  →   letters of the word ‘B⟪LOAT⟫ING  (0.61, h11)

#### L4 kv5 c66 (head h11) — work 0.035, rate 0.416 | cos(k, init)=0.35, cos(q, init)=0.06, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`: nThe · >The · :The ·  The · .The · The ·  vm · tbody  *(init:  guesses ·  insects ·  micro · Guess ·  brewing)*
- `key S_z`: tbody ·  vm · 」\n\n ·  Transformers · Addresses · nThe ·  UTF · _vm  *(init: Guess ·  brushes ·  guesses ·  brewing ·  micro)*
- `key R`: lessly ·  he ·  said ·  saying ·  past ·  really · United ·  himself  *(init: \xa0 · .\n\n · \xa0\n · \ufeff\n\n · \xa0\xa0)*
- `key R_z`: , ·  says ·  that · CU ·  literally ·  said ·  UK ·  restaurant  *(init: \xa0 · .\n\n · \ufeff\n\n · . ·  further)*
- `query S`:  a ·  an ·  the ·  they ·  he · ”) ·  his ·  He  *(init: ReadWrite · -review ·  editorial · _and · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n)*
- `query S_z`:  - ·   ·  to · - ·  a · / · : · )  *(init: ReadWrite · okit · -review · ört · _and)*
- `query R`:  kind ·  KIND · afa ·  theirs ·  shortest ·  things · ones · thin  *(init: itar · @s ·  blackout · UNT · @m)*
- `query R_z`: afa ·  KIND · _geom · ə ·  ruthless · tems ·  fairly · _faces  *(init: _hp · _consumer ·  Consumer ·  BLACK ·  blackout)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  as the main source of our country’s food.⟪ The⟫ norm for
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  5020 Bergen⏎⏎proteome⟦ ⟧  →  ⟪•⟫ E  (0.48, h11)
-  a Lawyer⏎⏎More Options⏎⏎Donald Sterling⟦,⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.75, h11)
-  binary options brokers make money⏎⏎Instant payments⟦⏎⏎⟧  →  ⟪Gain⟫ up  (0.42, h11)
-  the Most Ridiculous Thing I’ve⟦ ⟧  →  ⟪Why⟫ “  (0.56, h11)
-  5 6 18 Next⏎⟦"⟧  →  ⟪Hell⟫'s  (0.50, h11)
- , November 8, 2014⟦⏎⏎⟧  →  ⟪This⟫ blog  (0.29, h11)

#### L4 kv5 c15 (head h11) — work 0.015, rate 0.458 | cos(k, init)=0.40, cos(q, init)=0.64, cos(k, q)=+0.49

**Lens reads (trained; init in parentheses):**

- `key S`:  scandals ·  damaged ·  brutality ·  nasty ·  dangerous ·  furious ·  angry ·  scandal  *(init:  bomb ·  vulnerabilities ·  Bomb ·  disasters ·  bombs)*
- `key S_z`: 异常 ·  scandals ·  onError ·  furious ·  paranoid ·  narc · ServerError ·  vicious  *(init:  bomb ·  vulnerabilities ·  Bomb ·  bombs · bomb)*
- `key R`:  perpetrated ·  severity ·  inflicted · atron ·  Severity ·  Prevention ·  blamed · escal  *(init:  deton · fatal ·  deadliest ·  lethal ·  devastating)*
- `key R_z`:  perpetrated ·  blamed ·  inflicted ·  Prevention ·  escalate ·  caused ·  ruining ·  severity  *(init:  deton ·  Prevention · fatal ·  explosives ·  terrorism)*
- `query S`:  dangerous ·  severe ·  nasty ·  malicious ·  severity ·  blamed ·  violent ·  vicious  *(init:  dangerous ·  threat ·  lethal ·  terrorists ·  violent)*
- `query S_z`: >alert · Damage ·  severe ·  dangerous ·  severity ·  malicious · CVE · acerb  *(init:  terror ·  victims ·  threat ·  deadliest ·  victim)*
- `query R`:  severity ·  perpetrators · Severity ·  Severity ·  victims · ronic · escal · stab  *(init:  victims ·  fatalities ·  Deaths ·  Victims ·  victim)*
- `query R_z`:  perpetrators ·  victims ·  severity · Severity ·  toxic ·  Victims ·  Severity · severity  *(init:  victims ·  fatalities ·  Victims ·  Deaths ·  victim)*

**Top keys:**

-  the place of clean air. The house was on⟪ fire⟫!⏎Rec
- .⏎⏎The Gandhi I knew would have said that sexually⟪ assaulted⟫ females should
-  with remarkable acuteness, he described the Nazi⟪ tyranny⟫ and analyzed
- .⏎⏎Treatment is initially directed to halting any acute⟪ infection⟫ by the
-  will always state that the risk of someone getting food⟪ poisoning⟫, or
- –without an authoritative, trained presence to confront law⟪lessness⟫–we
-  from getting the axe from the league for a racist⟪ rant⟫ that was
-  for possible fraudulent transactions as a fallout of the data⟪ breach⟫. Also

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- uteness, he described the Nazi tyranny⟦ and⟧  →  ess, he described the Nazi⟪ tyranny⟫ and  (0.50, h11)
-  (e.g., robbery, burglary)⟦ in⟧  →   economic crimes (e.g.,⟪ robbery⟫,  (0.20, h11)
-  believing that by so doing regional tensions would⟦ be⟧  →   believing that by so doing regional⟪ tensions⟫ would  (0.84, h11)
-  the rooftop is exceptionally proposed if the harm⟦ is⟧  →   rooftop is exceptionally proposed if the⟪ harm⟫ is  (0.57, h11)
-  Concussion⏎⏎A contusion or concussion⟦ occurs⟧  →  Types of head injuries:⏎⏎Cont⟪usion⟫ or  (0.32, h11)
-  and sialograms. If the infection⟦ is⟧  →   directed to halting any acute⟪ infection⟫ by  (0.33, h11)

#### L4 kv5 c106 (head h11) — work 0.012, rate 0.495 | cos(k, init)=0.06, cos(q, init)=0.32, cos(k, q)=+0.53

**Lens reads (trained; init in parentheses):**

- `key S`:  truck ·  costly ·  manufactured ·  cheaper ·  trucks ·  Truck ·  expensive ·  liqu  *(init: 商品 ·  buys · BUY ·  дост · _store)*
- `key S_z`:  Freight ·  dealer ·  merchant · merchant ·  merchants ·  truck ·  wholesale ·  liqu  *(init: BUY ·  buys · _closure · Supplier · _eof)*
- `key R`:  royalties ·  costing · iglia · stops ·  invoice ·  invoices · pipes ·  paste  *(init: eny · ,value ·  Sell · (value · (Value)*
- `key R_z`:  royalties ·  invoices · Amazing ·  invoice ·  visc ·  sewage · stops ·  pipes  *(init:  Sale · ,value · Sale · (Value ·  Selling)*
- `query S`:  liqu ·  truck ·  distributor ·  Liqu ·  ripping ·  pipes ·  dealer ·  trucks  *(init:  eCommerce ·  Businesses ·  businesses ·  consumers · Business)*
- `query S_z`:  liqu ·  Liqu · .datas ·  Vlad · LAG · Tube ·  mastur · lycer  *(init:  eCommerce ·  bookstore ·  Businesses ·  Magento ·  Shopping)*
- `query R`:  pays · idth · peon ·  Pays ·  spat ·  wholes ·  extraction · î  *(init:  sales ·  selling ·  market ·  retail ·  Consumers)*
- `query R_z`:  pays ·  Pays · ultiply ·  extraction · idth ·  DataLoader · peon ·  upstream  *(init:  sales ·  retail ·  seller ·  buyer ·  sellers)*

**Top keys:**

-  with relatively cheap labor costs. Guillermo has been⟪ producing⟫ high quality
- . 4. Raises fish on pelleted feed⟪ made⟫ with unsustainable
-  approximately price per kg. should he sell the remaining⟪ rice⟫ in order
-  128 products including fruit, pork, and steel⟪ pipes⟫.Washington
-  between major players such as Speedway, Hess, Sun⟪oco⟫ and Sus
-  out of town to search for stores that sell modest⟪ materials⟫ would cause
-  building a rail line from Port au Prince⟪ to⟫ Cap Hait
- land⏎Salivary Stones⏎⏎Salivary⟪ stones⟫ are present

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the Artibonite Val⟦ley⟧  →   or the Artibon⟪ite⟫   (0.39, h11)
-  as GMO soybeans and the waste products⟦ of⟧  →   soybeans and the waste products⟪ of⟫ factory  (0.45, h10)
- , by studying their interaction with their companion⟦ stars⟧  →   studying their interaction with their companion⟪ stars⟫.  (0.58, h11)
-  will be the cost of 27 packets⟦,⟧  →   16 packets of salt,⟪ each⟫ weighing  (0.12, h11)
-  company use of technology to streamline the manufacturing⟦ process⟧  →   use of technology to streamline the⟪ manufacturing⟫ process  (0.40, h11)
-  5. Heavy activity e.g.⟦ farmers⟧  →  . Heavy activity e.g.⟪ farmers⟫,  (0.82, h11)

### L4 kv6

#### L4 kv6 c78 (head h13) — work 0.053, rate 0.618 | cos(k, init)=0.06, cos(q, init)=-0.10, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  ironically ·  largely ·  presumably ·  arguably ·  oddly ·  principally ·  desperately  *(init: Stack ·  sword ·  blades ·  cock ·  Blade)*
- `key S_z`:  dope ·  ironically ·  guts ·  purposely · avs ·  nutshell ·  btw ·  assorted  *(init:  Ghost · Stack ·  Blade ·  blades · .Stack)*
- `key R`: lä · &C · pta · OST · anka · ayment · ucc · kc  *(init: er · fish · leg · eren · smith)*
- `key R_z`: pod · ayment · .Source · .*( · kc ·                \n · ucc · _experiment  *(init: fish · leg ·  AZ · er · scroll)*
- `query S`:  so ·  So ·  also ·  only ·  what · And ·  Only ·  And  *(init: Bah ·                                      · 551 ·  Vish · 651)*
- `query S_z`:  as ·  with ·  that ·  so ·  where ·  has ·  also ·  when  *(init:                                      · ibus · Bah · \x19 · mailer)*
- `query R`:  things ·  those ·  what ·  everything ·  ifs · afa ·  others · ffee  *(init: け · aret · cock · antt · [,)*
- `query R_z`:  those ·  what ·  things · ffee ·  one ·  everything · afa ·  a  *(init: け · ."\n · hints · grep · aret)*

**Top keys:**

- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
-  have not come across a song that IS tied to⟪ the⟫ series and
-  a disaster waiting to implode. Put those two into⟪ the⟫ smolder
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  See map.⏎⏎Life cycle[edit]⏎⏎Based on⟪ the⟫ climate in
-  December, we saw over 500 million customers of⟪ the⟫ Marriot
-  Alzheimer’s disease and Parkinson’s disease - stem from⟪ the⟫ proteost
-  one is going to mourn Donald Sterling's departure from⟪ the⟫ NBA.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  up Your Roofs?⏎⏎At the point⟦ when⟧  →  ⟪Home⟫ Ren  (0.77, h13)
-  meals. The size and number, as⟦ well⟧  →  ⟪Select⟫ Page  (0.72, h13)
-  for Guillermo’s Furniture Store to thrive⟦ due⟧  →  ⟪Gu⟫ill  (0.66, h13)
-  category-confirming information in memory as well⟦ as⟧  →  ⟪Gain⟫ up  (0.39, h13)
- ley‘s follow-up to his popular (⟦and⟧  →  ⟪Tag⟫ Archives  (0.52, h13)
- ’ve reviewed themes for NARUTO,⟦ but⟧  →   themes for NARUTO,⟪ but⟫ I  (0.27, h13)

#### L4 kv6 c124 (head h12) — work 0.053, rate 0.617 | cos(k, init)=0.11, cos(q, init)=0.14, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  ironically ·  basically ·  desperately ·  presumably ·  mainly ·  purposely ·  oddly  *(init: _,\n · (-- · ...\r\n · ,"\n · ."\n\n\n)*
- `key S_z`:  purposely ·  ironically ·  dope ·  guts · _about ·  btw ·  Quickly ·  hopefully  *(init: _,\n · (-- · ...\r\n · -by · (_,)*
- `key R`: lä · pta · OST · anka · pez · ucc · ″ · &C  *(init: angel · gone · esity · oz · que)*
- `key R_z`: pod · lä · athroom · kc · ucc · ayment · crit ·                \n  *(init: angel · oz · _guess ·  caring ·  PED)*
- `query S`:  So ·  so · So ·  To ·  And ·  what · And ·  Only  *(init:  tall ·  tether · veral · (h ·  thinly)*
- `query S_z`:  To ·  to ·  as · to · To ·  so ·  With ·  As  *(init: _,\n ·  tether · _All · .< · \tcont)*
- `query R`:  those ·  things ·  ifs ·  everything · afa · ooo ·  what · SETS  *(init: esk · ョ · fte · iyor · ennes)*
- `query R_z`:  those ·  ifs · SETS · ffee · afa · ooo ·  a ·  everything  *(init: esk · ョ · eggies · NodeType · iyor)*

**Top keys:**

- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  have not come across a song that IS tied to⟪ the⟫ series and
-  a disaster waiting to implode. Put those two into⟪ the⟫ smolder
-  See map.⏎⏎Life cycle[edit]⏎⏎Based on⟪ the⟫ climate in
-  and then it happened". ⏎⏎Two guys from⟪ the⟫ Dallas area
-  December, we saw over 500 million customers of⟪ the⟫ Marriot
- cerpted from Nutrition and Mental Illness⏎⏎by⟪ the⟫ late Carl

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- amoto, environmental uncertainty predicts administrative innovation,⟦ and⟧  →  ⟪Gain⟫ up  (0.47, h12)
-  practices designed to enhance sustained voluntary attention,⟦ and⟧  →  ⟪Psych⟫ology  (0.36, h12)
-  after meals. The size and number,⟦ as⟧  →  ⟪Select⟫ Page  (0.44, h12)
-  if a doctor examines you (apart⟦ from⟧  →  ⟪This⟫   (0.32, h12)
- ’ve reviewed themes for NARUTO,⟦ but⟧  →   themes for NARUTO,⟪ but⟫ I  (0.41, h12)
- ” (1) (they are),⟦ but⟧  →  1) (they are),⟪ but⟫ to  (0.42, h12)

#### L4 kv6 c38 (head h12) — work 0.041, rate 0.611 | cos(k, init)=0.32, cos(q, init)=0.06, cos(k, q)=-0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  basically ·  ironically ·  oddly ·  recently ·  mainly ·  desperately ·  purposely  *(init:  operate ·  altering ·  circulated ·  foul ·  operates)*
- `key S_z`:  purposely ·  ironically ·  dope ·  guts ·  nutshell ·  Quickly ·  hopefully ·  btw  *(init:  foul ·  altering ·  ing ·  i ·  circulated)*
- `key R`: lä · pta · anka · OST · AGO · ″ · UTO · ucc  *(init:  against ·  Mayer · ard · helm ·  alors)*
- `key R_z`: pod ·  boxes · Kid · athroom · )))\n · ayment · .*( · lä  *(init:  alors ·  Mayer · helm ·  strike · (est)*
- `query S`:  inter ·  multif ·  daily ·  Fresh ·  Inter ·  micro ·  Analy ·  pure  *(init:  operate ·  operates ·  operated ·  utilizes ·  utilize)*
- `query S_z`:  multif ·  inter ·  Analy ·  Hyper ·  micro · -inter ·  Antib ·  Free  *(init:  utilise ·  utilizes ·  utilized ·  utilize ·  operates)*
- `query R`: -m · -g · /m · -d · / · -free · , · p  *(init:  util · pez · empo ·  various ·  precisely)*
- `query R_z`: -m · /m · -re · -d · /f · -s · /d · -g  *(init: (est ·  precisely ·  vital ·  util ·  various)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
-  have not come across a song that IS tied to⟪ the⟫ series and
-  a disaster waiting to implode. Put those two into⟪ the⟫ smolder
- cerpted from Nutrition and Mental Illness⏎⏎by⟪ the⟫ late Carl
-  and then it happened". ⏎⏎Two guys from⟪ the⟫ Dallas area
-  one is going to mourn Donald Sterling's departure from⟪ the⟫ NBA.
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 0⏎up to 92%⏎Minimum⟦ deposit⟧  →  ⟪Gain⟫ up  (0.90, h13)
- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.75, h13)
- ⏎⏎Samatha (Pāli),⟦ ś⟧  →  ⟪Psych⟫ology  (0.46, h12)
-     5020 Bergen⏎⏎prote⟦ome⟧  →  ⟪•⟫ E  (0.70, h13)
-  approach could sell similar products at lower prices⟦.⏎⏎⟧  →  ⟪Gu⟫ill  (0.60, h13)
-  hence the similar title.smoke⏎⏎Pred⟦ator⟧  →  ⟪Pred⟫ator  (0.79, h13)

#### L4 kv6 c1 (head h12) — work 0.035, rate 0.625 | cos(k, init)=0.12, cos(q, init)=0.11, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  ironically ·  recently ·  presumably ·  very ·  basically ·  oddly ·  supposedly  *(init:  gotten ·  Getting ·  getting · Getting ·  Get)*
- `key S_z`:  purposely ·  dope ·  ironically · ize ·  very ·  guts ·  hopefully ·  btw  *(init:  gotten · Getting ·  Get ·  get ·  Getting)*
- `key R`: lä · pta · anka · ″ · OST · UTO · &C · ippo  *(init: lies · tings · ting · son · "E)*
- `key R_z`: pod · .*( · .Source · kc · Organization ·                \n · (an · lä  *(init: "E · tings · lies ·  rid ·  ")*
- `query S`:  themselves ·  itself ·  oneself ·  yourself ·  ourselves ·  known ·  beforehand ·  anything  *(init:  getting ·  gotten ·  get ·  Getting ·  gets)*
- `query S_z`:  themselves ·  known ·  beforehand ·  itself ·  himself · uania · known ·  yourself  *(init:  get ·  gotten ·  getting · get ·  Get)*
- `query R`: , ·  in · . · .\n\n · .\n · :\n\n · :\n · lement  *(init: tings · TING · elah · eil ·  rid)*
- `query R_z`:  in · , · . · .\n · .\n\n · :\n · :\n\n ·  either  *(init: 268 · tings · TING ·  rid ·  Corinth)*

**Top keys:**

- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  December, we saw over 500 million customers of⟪ the⟫ Marriot
-  have not come across a song that IS tied to⟪ the⟫ series and
-  a disaster waiting to implode. Put those two into⟪ the⟫ smolder
-  See map.⏎⏎Life cycle[edit]⏎⏎Based on⟪ the⟫ climate in
-  one is going to mourn Donald Sterling's departure from⟪ the⟫ NBA.
-  in 2009. As an active user of⟪ the⟫ site,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-   Listening to this though fits Rock so⟦ well⟧  →   to this though fits Rock so⟪ well⟫ because  (0.76, h12)
- I do know how to connect remotely to⟦ another⟧  →  ⟪Take⟫ the  (0.63, h13)
-  means "can" or "can⟦ do⟧  →  ⟪Ay⟫iti  (0.68, h13)
-  have distinct features and cultural needs that set⟦ them⟧  →  ⟪The⟫ Difference  (0.63, h13)
- ubby inspiration⏎⏎One feature that I really⟦ wanted⟧  →  ⟪Simple⟫ Adjustable  (0.45, h13)
- ary Stones⏎⏎Salivary stones are⟦ present⟧  →  ⟪Select⟫ Page  (0.60, h13)

### L4 kv7

#### L4 kv7 c107 (head h14) — work 0.038, rate 0.463 | cos(k, init)=0.26, cos(q, init)=0.26, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`: ===========\n ·  ”\n\n · NEWS ·  Emb · Emb · 」\n\n ·  Inspir · .''\n\n  *(init: ]'). · ')]\n · ").\n · )).\n · '))\n)*
- `key S_z`:  ”\n\n · ===========\n · Publication · NEWS · 」\n\n ·  Emb ·  :\n\n · ？”  *(init: tbody · ]'). · '). ·  ==== · ’.)*
- `key R`:  FULL ·  really ·  Young · \ufeff ·  Tus · \ufeff\n · SPORT · ://  *(init: installer · #. ·  fierc ·  selves ·  dawn)*
- `key R_z`:  Tus ·  asks ·  tells ·  quarters ·  with · :// ·  FULL · CU  *(init: installer ·  dawn ·  fierc ·  virtually ·  Dist)*
- `query S`:  a ·  an · ） · ”) · ] ·  A ·  ] · '])  *(init:  lately ·  Short ·  Earlier ·  arguably ·  recently)*
- `query S_z`: ] · ) · : · } · > ·  - ·  a · ”的  *(init:  \xad · ──────── · left · &nbsp ·  Earlier)*
- `query R`:  kind ·  KIND · thin ·  shortest · rog ·  things · ooo · ones  *(init: \xa0 · thus · \n\n · : ·  thus)*
- `query R_z`: ə · ooo ·  KIND · _js · /__ · RES ·  shortest · _meter  *(init: \n\n · thus · : ·  quarters ·  further)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
- hi ("concentration") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan term
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  talk about some trends we're seeing.⏎⏎On Risk⟪⏎⏎⟫Last quarter

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Action, activity and the chance to play⟦⏎⏎⟧  →  ⟪Say⟫ it  (0.77, h14)
-  informed, innovative, and insightful decision-making⟦.⏎⏎⟧  →  ⟪The⟫ City  (0.61, h14)
-  5020 Bergen⏎⏎proteome⟦ ⟧  →  ⟪•⟫ E  (0.59, h14)
-  can we predict what exactly is inherently unpredictable⟦?⏎⏎⟧  →  ⟪Have⟫ you  (0.51, h14)
-  and fast-paced lifestyle of the modern economy⟦.⟧  →  ⟪Tag⟫ Archives  (0.47, h14)
-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  ⟪Ele⟫ven  (0.43, h14)

#### L4 kv7 c7 (head h14) — work 0.030, rate 0.470 | cos(k, init)=0.10, cos(q, init)=-0.02, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`: NEWS · ===========\n ·  ”\n\n ·  Emb · Emb · .This ·  Inspir ·  Disconnect  *(init: Our ·  Our ·  We · We · .We)*
- `key S_z`: NEWS ·  ”\n\n · ===========\n · Publication ·  Emb ·  :\n\n · MBER · 广  *(init:  We · We ·  Our · Our ·  we)*
- `key R`:  FULL ·  really ·  Tus ·  where · SPORT ·  \xa0 \xa0 \xa0 \xa0 ·  asks · ú  *(init:  ourselves ·  our ·  Our ·  we · Our)*
- `key R_z`:  Tus ·  asks ·  tells ·  with ·  quarters ·  FULL ·  most ·  asked  *(init:  our ·  ourselves ·  We ·  Our ·  we)*
- `query S`:  tamil · _office ·  afternoon · Prototype ·  BACKGROUND ·  december ·  projectName ·  Prototype  *(init:  yourself ·  prosperity ·  themselves ·  ourselves ·  myriad)*
- `query S_z`:  tamil ·  więcej · CellValue ·  BACKGROUND ·  Prototype · _ENCODE · Depart · .YELLOW  *(init:  themselves ·  yourself ·  equally ·  look ·  Builders)*
- `query R`: , · ' · / · . · ( · -m · /re · \n\n  *(init:  yourselves ·  yourself ·  here ·  lucky ·  ourselves)*
- `query R_z`: , · / · . · -m · /re · ' · ( · /s  *(init:  yourselves · ungen ·  here ·  yourself · .sel)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
- hi ("concentration") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan term
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  talk about some trends we're seeing.⏎⏎On Risk⟪⏎⏎⟫Last quarter

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and order of the community.⏎⏎The American⟦ Heritage⟧  →  ⟪Why⟫ “  (0.44, h14)
- Escherichia coli Cluster Evaluation⏎⏎⟦C⟧  →  ⟪⏎⏎⟫Volume  (0.64, h15)
-     5020 Bergen⏎⏎prote⟦ome⟧  →  ⟪•⟫ E  (0.35, h14)
- Find a Lawyer⏎⏎More Options⏎⏎Donald⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.83, h14)
-  of egg whites in cocktail recipes⏎⏎Raw⟦ eggs⟧  →  ⟪Written⟫ by  (0.55, h14)
- . CHAPTER 20 EMOTION 529⟦ Binary⟧  →  ⟪Gain⟫ up  (0.27, h14)

#### L4 kv7 c117 (head h15) — work 0.027, rate 0.544 | cos(k, init)=0.21, cos(q, init)=0.23, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  basically ·  Basically ·  realistically ·  seemed ·  pioneered ·  hoped ·  protects ·  simplest  *(init: cite · DataType ·  attacked ·  emotions ·  exclaimed)*
- `key S_z`:  hoped ·  pioneered ·  migrate ·  portray ·  simplest ·  recognizes ·  congratulate ·  Were  *(init: cite · !</ · .</ · DataType · .fromString)*
- `key R`:  precisely · tres · mf ·  localized · ään ·  sequ ·  TAS · pod  *(init: lator · :\n\n · .\n\n ·  About · inem)*
- `key R_z`:  precisely ·  Cartesian · mf · pod · tres ·  THE · –– ·  sequ  *(init: .\n\n · :\n\n ·  About · "),\n\n · lator)*
- `query S`:  a ·  an ·  they ·  my ·  A ·  has ·  his ·  this  *(init: (). ·  unnecessarily ·  monstrous ·  ""). ·  {}".)*
- `query S_z`:  to · ) ·  a ·  has ·  in ·  A ·  have ·  -  *(init: (). · _DEFINE · .annotations · """. · .innerHTML)*
- `query R`:  things ·  kind · ones ·  KIND · afa · thin ·  shortest ·  kinds  *(init: :\n\n ·  :\n\n · \xa0 · ():\n\n · ：\n\n)*
- `query R_z`: afa ·  KIND · ones ·  things · _geom · ə · _js ·  kind  *(init: :\n\n · ():\n\n · ：\n\n ·  :\n\n · ,\n\n)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  means not letting mismatched socks get in the way⟪.⏎⏎⟫Wearing
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  facts about sustainable fisheries and farmed seafood, etc⟪.⏎⏎⟫haag
-  of the flowers to identify lilies and orchids⟪.⏎⏎⏎⟫    L
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.93, h15)
- dynamics and control of proteostasis⟦⏎⏎⟧  →  ⟪•⟫ E  (0.67, h15)
-  13(3), 520.⏎⏎⟦To⟧  →  ⟪⏎⏎⟫Volume  (0.62, h15)
- : None⏎    • Labels:⏎⏎⏎     ⟦ I⟧  →  Uploaded⟪ image⟫ for  (0.47, h15)
- concentration") meditation practices.[2]⏎⏎⏎⟦The⟧  →  ⟪Psych⟫ology  (0.19, h15)
- , or seems to come from your neck⟦.⟧  →   exercise may help to prevent headaches⟪.⏎⟫It  (0.38, h15)

#### L4 kv7 c72 (head h15) — work 0.019, rate 0.545 | cos(k, init)=0.05, cos(q, init)=0.12, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  basically ·  seemed ·  protects ·  pioneered ·  realistically ·  Basically ·  operate ·  traditionally  *(init: 551 · 387 ·  tested · MessageBox · 580)*
- `key S_z`:  migrate ·  hoped ·  pioneered ·  protects ·  portray ·  portrays ·  recognizes ·  motorists  *(init: MessageBox · 551 · Skip ·  MessageBox · 387)*
- `key R`: ään · tres ·  localized · mf ·  sequ ·  TAS · mart · bios  *(init: aza · aus ·  discre ·  Deal · bdb)*
- `key R_z`:  Cartesian · ään ·  precisely · umbs · pod · mm · tres · mes  *(init:  Deal · aus ·  self · 经 · aza)*
- `query S`:  UserProfile ·  Arrival ·  tamil · _simulation ·  BACKGROUND · Prototype · _emails · UpdateTime  *(init:  tolerated ·  agreed · bases ·  designed ·  technologies)*
- `query S_z`:  COMPUT · _SENSOR · UpdateTime ·  BACKGROUND · _latest ·  initialValue · Messenger ·  baseUrl  *(init:  PROVIDED · aces · ACES · OUNDS · EXIST)*
- `query R`: , ·  and · ' · ( · -m · . · : · /re  *(init:  themselves · lev ·  together ·  into ·  through)*
- `query R_z`: , · . · -m · ( · /re · / ·  and · :  *(init:  themselves ·  appear ·  define · lev ·  through)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  means not letting mismatched socks get in the way⟪.⏎⏎⟫Wearing
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
-  of the flowers to identify lilies and orchids⟪.⏎⏎⏎⟫    L
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  flowing.⏎⏎Here's part of that discussion:⏎⏎Q⟪:⟫ In CSP

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 3):520. doi:10.⟦320⟧  →  520. doi:10.⟪320⟫1  (0.68, h15)
-  "favorite" misintepreted⟦ Scripture⟧  →  " misintepreted⟪ Scripture⟫ passages  (0.92, h15)
- 21 Minutes ago!⏎⏎The Fiery Cross⟦ Reviews⟧  →   by Diana Gabaldon Online⟪⏎⏎⏎⏎⟫Title  (0.32, h15)
- Minimum deposit⏎only $10⏎Minimum⟦ option⟧  →  ⏎only $10⏎Minimum⟪ option⟫ price  (0.59, h15)
- Oh boy. Its a disaster 6⟦ games⟧  →  . Its a disaster 6⟪ games⟫ in  (0.91, h15)
-  2013) - News -⏎Switch⟦ Lights⟧  →  3) - News -⏎Switch⟪ Lights⟫⏎⏎  (0.44, h15)

### L9 kv0

#### L9 kv0 c20 (head h1) — work 0.053, rate 0.605 | cos(k, init)=0.07, cos(q, init)=0.11, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`:  sucker ·  emerges ·  sparkle ·  shortages ·  Hmm ·  Deluxe ·  glitter ·  powerhouse  *(init: LEAR · ９ · ('? · _HEADERS · UNC)*
- `key S_z`: eprom · vester ·  supers ·  exporters · preci · Suit ·  Speakers ·  favourites  *(init: LEAR ·  Gilles · (Expected ·  ((' · ((')*
- `key R`:  and ·  pity ·  but · agu · OT · but ·  Firstly · either  *(init: л · presence · .Configure ·  presence · /find)*
- `key R_z`:  and ·  pity · OT ·  Atlas · unya · but · agu · -and  *(init: л · .Configure · presence · Configuration · -android)*
- `query S`:  a ·  his ·  an ·  they ·  their ·  her ·  he ·  its  *(init: )). · !). · ]'). · ]). · %).)*
- `query S_z`: " · ) · ” · ] · () · \\) · > · >()  *(init:  []. · !). · *. · %). · .).)*
- `query R`: unto ·  kind · #: · tas · /__ · htub · /from · vara  *(init:  says ·  seems ·  appears ·  note ·  I)*
- `query R_z`: /__ ·  supposed · htub · =". · STA ·  kind · /: · uv  *(init:  seems ·  says ·  appears ·  suggests ·  noted)*

**Top keys:**

- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  a better lifetime chance of dying from accidental drowning (⟪1⟫ in 
-  inhibit your authentic self is going to be disrupted under⟪ the⟫ Uranus
-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
- 13(3):520. doi:10.⟪320⟫1/e
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  have not come across a song that IS tied to⟪ the⟫ series and
- 1. What is a cryptocurrency? And blockchain?⏎⏎⟪The⟫ official theory

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  server to another , without any data loss⟦.⏎⏎⟧  →  ⟪Take⟫ the  (0.56, h1)
-  (August 3, 2013⟦)⏎⏎⟧  →  ⟪The⟫ Biggest  (0.75, h1)
- 's do it!' and then it happened⟦".⟧  →  ⟪"This⟫ all  (0.88, h1)
- ates are truly related” (1)⟦ (⟧  →  ⟪⏎⏎⟫Volume  (0.53, h1)
-  5 6 18 Next⏎⟦"⟧  →  ⟪Hell⟫'s  (0.88, h1)
-  so don't let this article discourage you⟦!⏎⏎⟧  →  ⟪Note⟫ from  (0.76, h1)

#### L9 kv0 c77 (head h1) — work 0.052, rate 0.609 | cos(k, init)=0.09, cos(q, init)=0.16, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`:  sucker ·  sparkle ·  emerges ·  glitter ·  Deluxe ·  powerhouse ·  workspace ·  shortages  *(init: ('* · ('? · (cpu · _HEADERS · ("***)*
- `key S_z`:  supers · eprom ·  exporters · drawer ·  extractor ·  outfile · preci ·  Speakers  *(init: ('* · (* · (gs · （ · (env)*
- `key R`:  and ·  pity · agu · advert ·  but · unya · OT · either  *(init: ). · ), · ) · )* · )**)*
- `key R_z`:  and ·  pity · OT ·  Atlas · unya · agu · :* · advert  *(init: ). · ), · ) · )* ·  ))*
- `query S`:  Guatemala ·  nostalgia · outfile ·  Scandinavian ·  Hudson ·  UserProfile ·  Stard ·  Westminster  *(init: (( ·  (( · （ ·  [( ·  （)*
- `query S_z`: udson ·  Hudson ·  Guatemala · Americ · ynchron ·  Westminster · atemala ·  Lookup  *(init:  (( · (( ·  （ · (([ ·  (!()*
- `query R`: , · ' · ( · 's · \n · [ · /m · \n\n  *(init: ), · ?). · ). · ?) · ).\n\n)*
- `query R_z`: ( · /m · , · ' · /d · /s · $ · [  *(init: ), · ). · ?). · ?) · ).\n\n)*

**Top keys:**

- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  inhibit your authentic self is going to be disrupted under⟪ the⟫ Uranus
-  a better lifetime chance of dying from accidental drowning (⟪1⟫ in 
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  have not come across a song that IS tied to⟪ the⟫ series and
-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
- 1. What is a cryptocurrency? And blockchain?⏎⏎⟪The⟫ official theory
-  mass if sufficiently compressed would become a black hole.⟪ The⟫ Sun would

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- —March 2007⏎⏎⏎Escher⟦ich⟧  →  ⟪⏎⏎⟫Volume  (0.97, h1)
- us transit.⏎⏎Some common manifestations of ⟦ด⟧  →  ⟪Have⟫ you  (0.61, h1)
- /26/2012 -- Martell⟦ Brothers⟧  →  ⟪Crow⟫dfunding  (0.84, h1)
-  dynamics and control of proteost⟦asis⟧  →  ⟪•⟫ E  (0.81, h1)
-  should slide off like water off a duck⟦'s⟧  →  ⟪Wednesday⟫,  (0.88, h0)
- Salivary Stones⏎⏎Salivary⟦ stones⟧  →  ⟪Select⟫ Page  (0.82, h1)

#### L9 kv0 c56 (head h0) — work 0.036, rate 0.634 | cos(k, init)=0.00, cos(q, init)=0.08, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`: ']]\n ·  Porn · )')\n · :)\n ·  }))\n · ]))) · ]\r\n · ]]\n  *(init:  }). · ()){\n · )))\n\n\n · '))\n\n\n · '])\n\n\n)*
- `key S_z`: .PARAM ·  SERIAL ·  Porn · _Internal · Misc · _CRYPTO ·  Mental ·  Krish  *(init: .Simple · .priority ·  assertTrue · eled · .clear)*
- `key R`:  he · sis ·  she ·  etc · Mahon ·  Worth · omination · combined  *(init: :",\n · :"\n · :");\n · :")\n · ":\n)*
- `key R_z`: sis · omination · Mahon · Orm · combined ·  Worth · YSQL · types  *(init: :");\n · :"\n · :")\n · :",\n · :)*
- `query S`:  Hong ·  Nordic · Hong ·  Orig ·  stagn ·  dungeon · lbrace ·  Sinatra  *(init:  vendors ·  originate ·  extremes ·  exotic ·  speculated)*
- `query S_z`: lbrace ·  McCl · Hong · _sep ·  Norfolk ·  CORPOR · PLICATION · Orig  *(init:  wildcard · Wildcard ·  originate ·  starters ·  gentleman)*
- `query R`:  and · -b · ness ·  (\\ · awning · wood · -text · -moving  *(init: :\n · :\n\n · : · :" · :.)*
- `query R_z`: -b · -moving · /pr · 6 · /v · Submit · awning · -fixed  *(init: :\n · : · :" · :\n\n ·  namely)*

**Top keys:**

-  to ensure an increase in value or economic efficiency for⟪ the⟫ company.
-  a mess, Ron Wilson is a horrible coach.⟪ The⟫ word coach
-  to a villain. She creates the central conflict in⟪ the⟫ film when
-  racing games, mobile, social, mid-core.⟪ The⟫ bottom fell
- , meaning bringing their food to the table quickly.⟪ The⟫ little things
-  a belief in the need for agility and flexibility in⟪ the⟫ knowledge that
-  analysis, workflow calibration, and strategic alignment. On⟪ the⟫ surface,
-  is not an authentic expression of the beliefs and values⟪ the⟫ greater disruptive

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a fan-girl point of view, Kas⟦ie⟧  →  ⟪This⟫ blog  (0.77, h0)
-  of up to 114 mm (⟦4⟧  →  ⟪Act⟫ias  (0.79, h0)
-  Test is 1hr duration.⏎Start⟦ Test⟧  →  ⟪A⟫pt  (0.81, h0)
-  century by John Michell and Pierre-S⟦imon⟧  →  ⟪Saturday⟫,  (0.72, h0)
- 1000⏎up to 92%⏎⟦Minimum⟧  →  ⟪Gain⟫ up  (0.87, h0)
-  have with you ... " -- Matthew ⟦26⟧  →  ⟪Thursday⟫,  (0.72, h0)

#### L9 kv0 c122 (head h1) — work 0.035, rate 0.486 | cos(k, init)=0.05, cos(q, init)=0.16, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  largely ·  hopefully ·  arguably ·  radically ·  understandably ·  mainly ·  lately ·  decidedly  *(init:  orgy · Skeleton ·  circus ·  skeleton ·  notoriously)*
- `key S_z`:  Chall ·  radically ·  bewild ·  decidedly ·  insist ·  damned · -ish ·  heel  *(init: .calendar · Skeleton ·  Jahr ·  brace ·  histoire)*
- `key R`: \xa0 · ‑ · duit · \x92 · `` · mite · esz ·  Tooth  *(init: adol · nton · opoly · -like ·  comprised)*
- `key R_z`: ‑ · esz · Inspectable · `) · \x92 ·  Tooth · duit · ANCH  *(init:  worthy · -like · opoly ·  documenting ·  hell)*
- `query S`:  a ·  an · 'm · ’m ·  An ·  I ·  In ·  A  *(init:  freaking ·  burgeoning ·  pioneering ·  ubiquitous ·  abound)*
- `query S_z`: om ·  to · to · ly ·  - · To · al ·  To  *(init:  sebuah ·  ingenious ·  daring ·  pioneering ·  clever)*
- `query R`: ooo ·  ours · oooooooo · trl · oooo · cor · tl ·  yours  *(init:  piece ·  The · proto ·  something ·  fair)*
- `query R_z`: ooo ·  teh ·  thee · `] · /] · oooooooo · &nbsp · tl  *(init:  The · _when · proto ·  piece ·  THE)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  up every now and then in forums.⏎⏎I suppose⟪ the⟫ claim that
- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
- , 13(3), 520.⏎⏎To⟪ the⟫ Editor:
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  their academic and athletic achievements. Additionally, the res⟪-⟫ taurants
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  13(3), 520.⏎⏎⟦To⟧  →  ⟪⏎⏎⟫Volume  (0.69, h1)
- iffer, Ph.D., M.D.⏎⟦Our⟧  →  ⟪Thursday⟫,  (0.92, h1)
-  the midst of a data renaissance.⟦ For⟧  →  ⟪The⟫ City  (0.80, h1)
-  themes for NARUTO, but I⟦ have⟧  →  ⟪K⟫ur  (0.34, h1)
-  Communication⏎⏎Back to: Business Management⏎⏎⟦One⟧  →  ⟪Communication⟫ and  (0.78, h1)
-  Labels:⏎⏎⏎      I have been running a⟦ ⟧  →  ⟪Uploaded⟫ image  (0.48, h1)

### L9 kv1

#### L9 kv1 c63 (head h3) — work 0.041, rate 0.602 | cos(k, init)=0.23, cos(q, init)=0.01, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`:  onstage ·  hopefully ·  awhile ·  meanwhile ·  kinda ·  nowadays ·  lately ·  amazingly  *(init:  mostly ·  murky ·  oddly ·  amid ·  roam)*
- `key S_z`:  ========================================================================= · VertexUvs · usses ·  manera ·  eighteen ·  jaar ·  anyhow ·  onstage  *(init:  damit ·  rum ·  refr ·  amid · near)*
- `key R`:  “[ ·  either ·  “ ·  ‘ ·  cap · —\n\n · —but ·  only  *(init: zt · imes ·  met ·  mt ·  ●)*
- `key R_z`:  cap ·  “[ · —but ·  ‘ ·  “ ·  around ·  cop ·  either  *(init:  mt · zt · imes · airie ·  ●)*
- `query S`:  a ·  his ·  an ·  they ·  their ·  her ·  its ·  he  *(init:  lingering ·  highlights ·  largely ·  weird ·  mostly)*
- `query S_z`: " · > · ) · * · () · ” · ' · s  *(init:  deserved ·  simplicity ·  lingering ·  suspense ·  worries)*
- `query R`:  kind · unto ·  KIND · verter · (),' · ].[ · /from ·  sort  *(init:  — ·  on · , ·  where ·  during)*
- `query R_z`:  kind ·  KIND · uv · ]," ·  sort · verter · unto · TYPE  *(init:  — · , · — ·  on ·  where)*

**Top keys:**

-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
- , local businesses, and host governments and communities.⟪1⟫ It is
-  area is reddish and swollen.⏎⏎Diagnosis of⟪ the⟫ condition is
-  tolerant and kid friendly." Indeed, restaurant operators f⟪nd⟫ing success
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Action, activity and the chance to play⟦⏎⏎⟧  →  ⟪Say⟫ it  (0.97, h3)
- Gabrielle."⏎(Entertainment One⟦)⏎⏎⟧  →  ⟪Review⟫:  (0.93, h3)
- iculous Thing I’ve Heard⟦⏎⏎⟧  →  ⟪Why⟫ “  (0.92, h3)
-  Idol 4 is such a compelling show⟦⏎⏎⟧  →  ⟪Sunday⟫,  (0.80, h3)
-  / Nov 2009⏎⏎Pin It⟦⏎⏎⟧  →  ⟪Col⟫omb  (0.81, h3)
-  lights are on⏎⏎What's Happening⟦⏎⏎⟧  →  ⟪The⟫ Biggest  (0.69, h3)

#### L9 kv1 c96 (head h3) — work 0.040, rate 0.598 | cos(k, init)=0.14, cos(q, init)=0.13, cos(k, q)=-0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  onstage ·  kinda ·  thankfully ·  astounding ·  awhile ·  lately ·  HUGE  *(init:  undergraduate ·  influenced ·  incorporation ·  sophistication ·  usefulness)*
- `key S_z`:  essa · VertexUvs ·  onstage ·  jaar ·  eighteen ·  exemple ·  nineteen ·  Afterwards  *(init:  dissatisfaction ·  dependence · employment ·  incorporation ·  undergraduate)*
- `key R`:  “[ ·  either ·  “ ·  cap ·  only · —but ·  ‘ ·  first  *(init: nero · their · ency · They · listen)*
- `key R_z`:  cap ·  “[ · —but ·  cop ·  Matth ·  either ·  all ·  stocking  *(init: nero · listen ·  Garr · https ·  Hawkins)*
- `query S`:  Guatemala · outfile ·  nostalgia ·  evenings ·  UserProfile ·  strife ·  december ·  sophistication  *(init:  anymore ·  nowadays ·  makeover ·  dangerously ·  responsibility)*
- `query S_z`: 监 ·  Guatemala · udson ·  december · ynchron ·  Westminster · atemala · Americ  *(init:  remake ·  goodbye ·  beforehand ·  responsibility · gpu)*
- `query R`: , · ' · ( · /re · /m · $ · " · /ex  *(init: \n\n · .\n\n · . · :\n\n · ;)*
- `query R_z`: , · /m · ( · /ex · /re · " · $ · '  *(init: . · .\n\n · \n\n · .\n · ;)*

**Top keys:**

-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
- , local businesses, and host governments and communities.⟪1⟫ It is
-  tolerant and kid friendly." Indeed, restaurant operators f⟪nd⟫ing success
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  area is reddish and swollen.⏎⏎Diagnosis of⟪ the⟫ condition is
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  OR⏎⏎Center for Problem-Oriented⟦ Pol⟧  →  ⟪201⟫5  (0.86, h3)
-  2. HADOOP-126⟦9⟧  →  ⟪Uploaded⟫ image  (0.94, h3)
- —March 2007⏎⏎⏎Escher⟦ich⟧  →  ⟪⏎⏎⟫Volume  (0.98, h3)
-  history of chills and non-productive⟦ cough⟧  →  ⟪This⟫   (0.71, h3)
- oshiki Volume 1⏎⏎Part-T⟦iming⟧  →  ⟪Chapter⟫   (0.79, h3)
- ⏎Minimum option price⏎⏎How does binary⟦ options⟧  →  ⟪Gain⟫ up  (0.83, h3)

#### L9 kv1 c22 (head h2) — work 0.025, rate 0.499 | cos(k, init)=0.15, cos(q, init)=0.11, cos(k, q)=-0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  Hait · The ·  rod ·  The ·  ship ·  tanks ·  earthquakes ·  art  *(init:  nonexistent ·  oneself ·  none · -existent ·  whatsoever)*
- `key S_z`:  Hait ·  Trout ·  earthquakes ·  ship ·  earthquake · ろ ·  EMP ·  rod  *(init:  nada ·  none · none · OrDefault · exact)*
- `key R`: ير · gate · zw ·  ainsi · thus · ugh · oy · ös  *(init: yssey · continent · @mail · akes · crest)*
- `key R_z`: ير · thus · gate · PAL · _ut ·  aj · zw · ös  *(init: continent · . · @mail · yssey · crest)*
- `query S`:  virt · outfile ·  strife ·  outfile ·  evenings · -sponsored ·  inventions ·  hobby  *(init:  lots ·  endless ·  daily ·  nighttime ·  nonexistent)*
- `query S_z`: outfile · Spy · -sponsored ·  virt ·  spy ·  outfile ·  Spart ·  Cyril  *(init:  tenth · .NULL ·  east ·  Thousand ·  CITY)*
- `query R`: , · /re · ' ·  and · /m · /g · -specific · /ex  *(init: \n ·  affairs · ously · igu ·  disturbances)*
- `query R_z`: /m · , · /g · /re · /f · /ex · / · /s  *(init: \n · ized ·  affairs · ais · (ROOT)*

**Top keys:**

- ⏎Site Menu ▼⏎⏎Crimes Against Tour⟪ists⟫⏎⏎Guide
- ist'. Besides what does it matter to you?"⏎⟪The⟫ man chuckled
-  person they look up to". ⏎⏎Tru⟪ Def⟫ has been
-  chance to play⏎⏎5669463776_afe⟪945⟫920c
-  means not letting mismatched socks get in the way⟪.⏎⏎⟫Wearing
-  light and red and yellow eating up the walls around⟪ her⟫. To
-  in males.⏎⏎deca cycle results boldenone⟪⏎⏎⟫An End
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  from the London School of Hygiene &⟦ Tropical⟧  →   London School of Hygiene &⟪ Tropical⟫ Medicine  (0.95, h2)
-  achieve great heights beyond imagination. Tru⟦ Def⟧  →   heights beyond imagination. Tru⟪ Def⟫ and  (0.92, h2)
-  this rate he's going to become the⟦ Peyton⟧  →   he's going to become the⟪ Peyton⟫ Manning  (0.80, h2)
- Site Menu ▼⏎⏎Crimes Against⟦ Tour⟧  →   ▼⏎⏎Crimes Against⟪ Tour⟫ists  (1.00, h2)
-  for forecasting? http://www.spider⟦financial⟧  →  ? http://www.spider⟪financial⟫.com  (0.95, h2)
- 'm aware of:⏎⏎1) "The⟦ poor⟧  →   of:⏎⏎1) "The⟪ poor⟫ you  (0.90, h2)

#### L9 kv1 c15 (head h3) — work 0.024, rate 0.678 | cos(k, init)=0.05, cos(q, init)=0.25, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  wanna ·  Busty ·  cuz ·  Tue ·  sopr ·  Dungeon ·  ive ·  Bbw  *(init: The · :The ·  The · .The · the)*
- `key S_z`: _DM ·  Cf ·  fim · _snd · cname ·  Cv · xbc · ７  *(init: :The · the · The · .the ·  The)*
- `key R`: , · \r\n · \n · \r\n\t\r\n · \r\n\t\t\r\n · etermin · bird ·  of  *(init:  elle · ivet · mobile · nung · ium)*
- `key R_z`: , · /b · /c · \r\n\t\t\r\n ·  of · \r\n\t\r\n · bird ·  cabin  *(init:  elle · ivet · mobile · nung · ium)*
- `query S`:  whose ·  freaking · whose ·  to ·  an ·  To ·  my ·  in  *(init: "The · .The · —the · :The · -The)*
- `query S_z`: ific · ving · cluding · ual · ating ·  to · ivating · atic  *(init: -the · :The ·  the · ,the · -The)*
- `query R`:  ..."\n\n ·  ..."\n · ...</ ·  ...)\n ·  "\r\n ·  ...) ·  something ·  ..."  *(init: oretical ·  aforementioned ·  latter ·  first ·  foregoing)*
- `query R_z`:  ..."\n\n ·  "\r\n ·  ..."\n ·  teh ·  '\r\n ·  [… · tl ·  ..."  *(init:  aforementioned · oretical · ся ·  latter ·  original)*

**Top keys:**

- acen had a wonderful time, and just like her⟪ Mama⟫ thoroughly enjoys
-  every eight to ten weeks beginning in March.⏎⏎F⟪emales⟫ lay 
- .⏎⏎share¦improve this answer⏎⏎Both your⟪ outbound⟫ firewall/router
- -up using imaging studies such as sialogram,⟪ CT⟫, and
-  transits point to sadness? Look for a prolonged⟪ Saturn⟫ transit.
- The Gandhi I knew would have said that sexually assaulted⟪ females⟫ should commit
- ance⏎⏎The percent Daily Intake values used in⟪ DIG⟫ are based
-  The injury causes headaches, vomiting, dizziness and⟪ problems⟫ remembering or

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to analyze? Tick, compressed, bid⟦/⟧  →   analyze? Tick, compressed,⟪ bid⟫/  (0.91, h3)
-  beginning of ⏎      time. The mentioning⟦ of⟧  →  ⟪It⟫'s  (0.90, h3)
-  Catch: Haag and Sons⏎⏎Making⟦ a⟧  →  ⟪Tag⟫ Archives  (0.78, h3)
-  2009⏎⏎Expelled from its⟦ M⟧  →  ⟪Col⟫omb  (0.69, h3)
- -like.⏎⏎⏎It is morning.⏎I open⟦ my⟧  →  ⟪Chapter⟫   (0.88, h3)
-  from each other and from other flowers.⏎⏎⟦   ⟧  →  ⟪The⟫ Difference  (0.70, h3)

### L9 kv2

#### L9 kv2 c59 (head h4) — work 0.059, rate 0.742 | cos(k, init)=0.10, cos(q, init)=0.19, cos(k, q)=-0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  solely ·  rampant ·  striving ·  fierce ·  utterly ·  largely ·  fundament ·  staple  *(init: -growing · uspended ·  uploading · inging · graded)*
- `key S_z`:  Vale · _FILL ·  TORT ·  nike ·  Malone · _friend ·  frais ·  lent  *(init: ivated · outed · inding · outing · ivating)*
- `key R`: /ex · /com ·  bases ·  leaves ·  leaf · \n ·  off ·  col  *(init: asin · rais · CLAIM · gli · orny)*
- `key R_z`: /ex ·  leaves ·  bases · /com ·  leaf ·  off ·  flower · /  *(init:  Grape · orny · rais · CLAIM · asin)*
- `query S`: ToggleButton · !!!! · .validator ·  Arnold ·  cannabin ·  fullName · .nickname ·  consolid  *(init:  waited · Waiting ·  Waiting ·  hanging ·  connected)*
- `query S_z`: ToggleButton · .validator ·  Colleg ·  ????? · INCREMENT · /socket · .ValidationError · unwrap  *(init: Waiting · going · Going · Drawing ·  hanging)*
- `query R`:  and · , ·  the · able ·  upon ·  among ·  based ·  some  *(init:  onto ·  into ·  on ·  away · -on)*
- `query R_z`:  and · able ·  the ·  based ·  regardless · , ·  upon · a  *(init:  onto ·  into ·  on · -on ·  away)*

**Top keys:**

-  students.⏎⏎Students who complete the new Canadian Army Primary⟪ Reserve⟫ Co-op
-  the desktop clear. The INSEKT bureau +⟪WORK⟫ from B
- , passing by the crowds of students soliciting new⟪ members⟫ into their
-  is the reason. A charismatic young woman with Williams⟪ syndrome⟫, which
-  will produce only one generation per year. These reach⟪ adulthood⟫ from early
-  to do is just use the search engine of Pre⟪search⟫.⏎⏎But
-  offer shares to employees. You could be interested in⟪ buying⟫ out a
- . When Uranus strikes you know it! In⟪ astrology⟫ Uranus

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  wiki⏎Add New Page⏎⏎Ad blocker⟦ interference⟧  →  ⟪Arm⟫chair  (0.87, h4)
-  long time coming -- his racism was an⟦ open⟧  →  ⟪Skip⟫ to  (0.83, h5)
-  island towns disconnected from the bustle and⟦ fast⟧  →  ⟪Tag⟫ Archives  (0.89, h5)
- elled from its Manta military base in⟦ Ecuador⟧  →  ⟪Col⟫omb  (0.83, h4)
-  a schedule and score board that showcase local⟦ high⟧  →  ⟪Restaurant⟫ Development  (0.87, h5)
- ⏎Minimum option price⏎⏎How does binary⟦ options⟧  →  ⟪Gain⟫ up  (0.96, h4)

#### L9 kv2 c119 (head h4) — work 0.054, rate 0.642 | cos(k, init)=0.13, cos(q, init)=0.10, cos(k, q)=+0.45

**Lens reads (trained; init in parentheses):**

- `key S`:  Comb · \t\t\t\n ·  Murphy ·  extrapol ·                            \n · April ·                  \n ·                 \r\n  *(init:  researched ·  experimented ·  researchers ·  researching ·  experimentation)*
- `key S_z`:  Comb · ATOM ·  McGr · comb · ediator ·  Dresden · declspec ·  Murphy  *(init:  experimented ·  disappeared ·  collaborated ·  residences ·  executed)*
- `key R`: which ·  whose ·  котор · quel ·  (-- · .Support · who ·  which  *(init:  sang · ser ·  .\n\n ·  Gio · .what)*
- `key R_z`: that · .Support · which ·  котор ·  (-- ·  whose · quel ·  (...  *(init:  .\n\n · .what · .sat · "))\n\n ·  sang)*
- `query S`:  exotic ·  republican ·  Fusion ·  fusion ·  promotional ·  unconditional ·  federation ·  Crab  *(init:  redevelopment ·  competitiveness ·  countryside · pageTitle ·  ecosystems)*
- `query S_z`: ~~~~~~~~~~~~~~~~ · _sep ·  Fusion · -collar · ######################################################################## · Orig · coef ·  republican  *(init:  countryCode · _capabilities ·  defaultValue · _cleanup · ParameterValue)*
- `query R`:  and ·  etc ·  thereof ·  котор · /public ·  albeit ·  which · iry  *(init: quets · qua · quence · \n\n · stime)*
- `query R_z`: /em · /public · /con ·  thereof · Em ·  котор ·  albeit · /int  *(init: quence · . · quets · NEW · qua)*

**Top keys:**

-  need to convert your energy to use regular appliances⟪⏎⏎⟫Like I
- , local businesses, and host governments and communities.⟪1⟫ It is
-  issues regarding molecular profiling as an epidemiologic tool (⟪1⟫). First
- , hence the similar title.smoke⏎⏎Predator⟪ of⟫ Flame⏎⏎
-  – well-known, less-known, and almost unknown⟪⏎⟫Dementia
-  Binary options 100 free 531 530 PART⟪ IV⟫ HIG
-  you call the police.⏎⏎You’ve been rear-ended⟪.⟫ The other
-  had a hard time deciding what to do for her⟪ birthday⟫. Our

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 0⏎up to 92%⏎Minimum⟦ deposit⟧  →  ⟪Gain⟫ up  (0.95, h4)
- ⏎    5020 Bergen⏎⏎pro⟦te⟧  →  ⟪•⟫ E  (0.96, h4)
- Site Menu ▼⏎⏎Crimes Against⟦ Tour⟧  →  ⟪201⟫5  (0.97, h4)
- Five things business owners need to know about⟦ valuation⟧  →  ⟪⏎⏎⟫Support  (0.86, h4)
- , 2013) - News -⏎⟦Switch⟧  →  ⟪The⟫ Biggest  (0.98, h4)
- ? Would soy balance me out?⏎no⟦ reactions⟧  →  ⟪S⟫oya  (0.90, h4)

#### L9 kv2 c54 (head h5) — work 0.047, rate 0.613 | cos(k, init)=0.02, cos(q, init)=0.27, cos(k, q)=-0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  infancy ·  murky ·  Comb ·  Murphy ·  cooker ·  Metallic ·  February ·  Ribbon  *(init: .O · OU · Output · Vo · \tO)*
- `key S_z`:  cooker ·  Comb · CTRL ·  Hollow ·  Paulo ·  Shelby · comb ·  Murphy  *(init: =output ·  Oro ·  OU · OO ·  Outputs)*
- `key R`:  котор ·  whose · quel ·  which · which · \xa0 · izont ·  viz  *(init: chein · chat · pets · immel · heck)*
- `key R_z`:  котор · izont · quel ·  may · zew ·  whose ·  which ·  trades  *(init: chat · chein · pets · Chat · immel)*
- `query S`:  an ·  a ·  To · To ·  my ·  In ·  I ·  his  *(init: .O ·  SO ·  O ·  Vo · Vo)*
- `query S_z`: to · To ·  To ·  to · -to · но · ced · \tfor  *(init: .O ·  Vo · Vo ·  O · (o)*
- `query R`: tems ·  an ·  something · ooo ·  those · ça · trl ·  things  *(init: think · oley · oooo ·  deduct · ices)*
- `query R_z`:  an · tems · ooo · \tan · \ta ·  certain · .': · nt  *(init: think ·  deduct ·  reasonable · rgan · ifiable)*

**Top keys:**

-  for ten minutes, I arrive at Departure Ward⟪ ⟫6.⏎⏎
-  is the reason. A charismatic young woman with Williams⟪ syndrome⟫, which
-  to fall. In order for Guillermo’s Furniture⟪ Store⟫ to regain
-  and the cost of 22kgs. of⟪ rice⟫ is Rs
-  need to convert your energy to use regular appliances⟪⏎⏎⟫Like I
- , hence the similar title.smoke⏎⏎Predator⟪ of⟫ Flame⏎⏎
-  issues regarding molecular profiling as an epidemiologic tool (⟪1⟫). First
-  local seafood supplier, is located in Oak Island,⟪ NC⟫. John

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the midst of a data renaissance.⟦ For⟧  →  ⟪The⟫ City  (0.87, h4)
- ⏎only $10⏎Minimum option price⟦⏎⏎⟧  →  ⟪Gain⟫ up  (0.82, h4)
- TESTANTS DRESSED LIKE i donno⟦ w⟧  →  ⟪Sunday⟫,  (0.85, h4)
-  the fitting materials to sort it out.⟦ In⟧  →  ⟪Home⟫ Ren  (0.94, h4)
-  so much financial news, and rather than⟦ go⟧  →  ⟪The⟫ Biggest  (0.94, h4)
-  approximate only and should not be relied upon⟦ as⟧  →  ⟪Learn⟫ About  (0.88, h5)

#### L9 kv2 c77 (head h5) — work 0.047, rate 0.738 | cos(k, init)=0.07, cos(q, init)=0.13, cos(k, q)=-0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  fund ·  bible · ´s ·  partly ·  although ·  Way ·  principle ·  totally  *(init: ewise ·  era · eties · emie · aa)*
- `key S_z`: _FILL ·  fund ·  Vale ·  Viet · _friend ·  frais ·  Aires ·  Kamp  *(init: ewise · eties · ese · eries · emies)*
- `key R`: \n ·  bases · /ex · olo ·  leaves · ells · .’ · \r\n  *(init: alla · edic · alle · aca ·  science)*
- `key R_z`:  leaves ·  flower · /ex ·  bases · ells · .’ · olo ·  animal  *(init: edic · (Media · alla ·  modeled · 科)*
- `query S`:  their ·  have ·  also ·  these ·  some ·  themselves ·  our ·  a  *(init: _ma ·  asi · esa · erta · atra)*
- `query S_z`: aries ·  _) · (...) ·  )" ·  }}" · \')" · …) · __)  *(init: arte · _ma · esa ·  parte · erta)*
- `query R`:  either ·  various ·  fine ·  both ·  first ·  two · empo ·  more  *(init:  ment ·  weren · ivid ·  know ·  strict)*
- `query R_z`:  fine ·  either ·  about ·  various ·  both ·  finely · empo ·  more  *(init:  ment ·  know ·  strict · ivid ·  weren)*

**Top keys:**

- , passing by the crowds of students soliciting new⟪ members⟫ into their
-  trying to capture? If you look to trade market⟪ cycles⟫ then you
-  so I assumed I'd be wiring my house for⟪ DC⟫. What
-  we saw over 500 million customers of the Mar⟪riot⟫ hotels exposed
- , like the time he refused to rent apartments to⟪ black⟫ people,
-  Rock Lee⏎⏎I’ve reviewed themes for NAR⟪UTO⟫, but
-  Hall on wheels...⏎⏎It's almost as if Taylor⟪ Hall⟫ is to
-  to allow Youtube and users to create customized television-style⟪ channels⟫ of their

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  winding down, and the first big releases⟦ of⟧  →  ⟪The⟫ Biggest  (0.71, h4)
-  and Ploog on the social behavior⟦ of⟧  →  ⟪Gain⟫ up  (0.77, h4)
-  unnecessary drama. The interesting parts were few⟦ and⟧  →  ⟪Read⟫ The  (0.89, h4)
-  get yourself killed to soon with that attitude⟦ of⟧  →  ⟪Hell⟫'s  (0.68, h4)
-  used to run back tests over. Those⟦ are⟧  →  ⟪Take⟫ the  (0.71, h5)
- proteome dynamics and control⟦ of⟧  →  ⟪•⟫ E  (0.85, h4)

### L9 kv3

#### L9 kv3 c105 (head h7) — work 0.045, rate 0.434 | cos(k, init)=-0.00, cos(q, init)=0.13, cos(k, q)=-0.01

**Lens reads (trained; init in parentheses):**

- `key S`: :The · …the · \tthe · -The ·  The · The · .The · \tThe  *(init: loo · /App · Football ·  races · "P)*
- `key S_z`:  Hispanics ·  jej ·  efter ·  Inflate ·  Switzerland ·  Quart ·  Sheffield ·  Lah  *(init: Football ·  races · /App ·  SPORT ·  Sports)*
- `key R`:  following · oretical ·  aforementioned · following ·  above ·  Following ·  likes · ory  *(init: chter · ifle · any · amos ·  disciplines)*
- `key R_z`:  following ·  Following · ainting · éd ·  most ·  aforementioned · ologic · following  *(init:  disciplines ·  peacefully ·  professions ·  productivity ·  employment)*
- `query S`:  a ·  their ·  his ·  an ·  the ·  its ·  your ·  they  *(init:  anywhere ·  bustling ·  mainland ·  thriving ·  crippling)*
- `query S_z`:  With ·  with ·  - ·  a · With ·  his ·  _) ·  –  *(init:  [[] ·  Seamless ·  unmanned ·  overcrow ·  manned)*
- `query R`: uras · eron · ered · lay ·  our · lays ·  the · GEST  *(init:  leisure ·  social ·  recreational ·  activities ·  sports)*
- `query R_z`: uras · GEST · ered · lay · lays · eron · SETS · paragus  *(init:  recreational ·  leisure ·  gardening ·  recreation ·  martial)*

**Top keys:**

-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  have not come across a song that IS tied to⟪ the⟫ series and
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  Carey Martell, CEO of the company. "⟪The⟫ biggest problem
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  or determine whether a buyer’s offer is reasonable.⏎⏎⟪The⟫ process can

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  beginning of ⏎      time. The mentioning⟦ of⟧  →  ⟪It⟫'s  (0.92, h7)
- , November 8, 2014⟦⏎⏎⟧  →  ⟪This⟫ blog  (0.93, h7)
- us operandi was to establish relationships with⟦ the⟧  →  ⟪Cy⟫ber  (0.80, h7)
-  I'm aware of:⏎⏎1) "⟦The⟧  →  ⟪Thursday⟫,  (0.91, h7)
-  I know. Everyone is living together at⟦ Fraser⟧  →  ⟪Read⟫ The  (0.44, h6)
- 2. HADOOP-1269⟦⏎⏎⟧  →  ⟪Uploaded⟫ image  (0.93, h7)

#### L9 kv3 c74 (head h7) — work 0.043, rate 0.433 | cos(k, init)=0.16, cos(q, init)=0.04, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`: :The · …the · \tthe · -The ·  The · The · .The · \tThe  *(init:  astounding ·  Congratulations ·  arrivals ·  Interestingly ·  correctly)*
- `key S_z`:  Hispanics ·  jej ·  efter ·  Sheffield ·  Inflate ·  Switzerland ·  Quart ·  Lah  *(init: ipment ·  Congratulations ·  succesfully ·  arrivals ·  arrested)*
- `key R`:  following ·  aforementioned · oretical · following ·  above ·  Following ·  likes · ory  *(init:  given ·  captive · ithmetic · given · itus)*
- `key R_z`:  following ·  Following ·  most ·  aforementioned · éd · (z · ologic · ainting  *(init:  captive · _named · ithmetic ·  given · given)*
- `query S`: Dup ·  Colony ·  Suk ·  CORPOR ·  colony ·  Dup ·  Québec ·  Harvest  *(init:  loaded ·  transport ·  fleet ·  carrier ·  airports)*
- `query S_z`: .COL · coh ·  CORPOR · 统 · Dup ·  Colony ·  Suk ·  Projekt  *(init:  airports · /port · -port ·  carrier ·  loaded)*
- `query R`:  and ·  or · ' ·  versus · ’ ·  vs · < · /pr  *(init:  navigation ·  kidnapping · orts · boats ·  kidnapped)*
- `query R_z`:  and ·  or · /pr · /em · /int · ' · /f · <  *(init:  navigation ·  provisioning ·  kidnapping ·  maneuvers · boats)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  Carey Martell, CEO of the company. "⟪The⟫ biggest problem
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  or determine whether a buyer’s offer is reasonable.⏎⏎⟪The⟫ process can
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Site Menu ▼⏎⏎Crimes Against⟦ Tour⟧  →  ⟪201⟫5  (0.81, h7)
-  exploited a security flaw in Facebook’s “⟦View⟧  →  ⟪Cy⟫ber  (0.82, h7)
-  references make clear that a woman had an⟦ointed⟧  →  ⟪Thursday⟫,  (0.77, h7)
- March 2007⏎⏎⏎Escherich⟦ia⟧  →  ⟪⏎⏎⟫Volume  (0.79, h7)
- , November 8, 2014⟦⏎⏎⟧  →  ⟪This⟫ blog  (0.43, h6)
-  2. HADOOP-126⟦9⟧  →  ⟪Uploaded⟫ image  (0.74, h7)

#### L9 kv3 c20 (head h7) — work 0.026, rate 0.636 | cos(k, init)=0.09, cos(q, init)=0.05, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`:  Yug ·  Fib ·  Gand · Pot ·  pots · !!!! · 788 · 558  *(init:  Transportation ·  optical · )'],\n · Widget ·  Image)*
- `key S_z`: '=> · 788 ·  Yug ·  tun ·  nn ·  Fib ·  merg ·  Gand  *(init: /dom · peaker · spinner · Spinner · OND)*
- `key R`:  each ·  being · chet ·  such ·  quien · kap ·  the ·  Frau  *(init: -related · related ·  related · mers ·  Industry)*
- `key R_z`:  Frau ·  being · kap ·  quien ·  each ·  the ·  all · chet  *(init: -related · related ·  related · Industry ·  Industry)*
- `query S`:  tomorrow ·  evenings ·  intellect ·  inventions ·  virt ·  beneficial ·  mornings ·  telecommunications  *(init:  largely ·  vastly ·  freaking ·  primarily ·  wholly)*
- `query S_z`:  Syracuse · CellValue ·  Seoul · olvable ·  Municip · unicip · IntArray ·  surre  *(init:  disastrous ·  rather · -good ·  Adj · iever)*
- `query R`: , · /m · / · \n · : · /re · ( · /g  *(init: essions ·  growth ·  physical ·  services ·  entre)*
- `query R_z`: , · /m · / · /re · /s · : · /ex · /g  *(init: essions · Hey · SEP · 业 ·  Services)*

**Top keys:**

-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  $10⏎Minimum option price⏎⏎How does binary⟪ options⟫ brokers make
-  other than tension-type headaches is suspected. Compared to⟪ migraine⟫ (the
-  helix in Brl1 is required for nuclear⟪ pore⟫ complex bi
- . But it's clear from the conversation with Nic⟪odem⟫us,
-  long cycles at the moment, last was 34⟪ days⟫ previous was
-  to suffer this fate, the Caesar salad, holland⟪aise⟫, may
-  patient gradually progresses toward dementia and paralysis.⏎⏎Pell⟪agra⟫: A

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- กิด are a sudden surprise to⟦ find⟧  →  ⟪Have⟫ you  (0.91, h7)
- March 2007⏎⏎⏎Escherich⟦ia⟧  →  ⟪⏎⏎⟫Volume  (0.79, h7)
- Y⏎Site Menu ▼⏎⏎Cr⟦imes⟧  →  ⟪201⟫5  (0.58, h7)
-  we saw medium to large scale disruption to⟦ enterprise⟧  →  ⟪Cy⟫ber  (0.71, h7)
- .⏎⏎Step 1:  Find your⟦ daily⟧  →  ⟪Learn⟫ About  (0.54, h7)
-  fat inverted to do 4-5⟦ cardio⟧  →  ⟪G⟫yn  (0.51, h7)

#### L9 kv3 c118 (head h7) — work 0.022, rate 0.628 | cos(k, init)=0.19, cos(q, init)=0.01, cos(k, q)=-0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  Yug ·  Fib · 788 ·  Gand · Pot ·  pots · 558 ·  Pir  *(init: STIT · ucch ·  -*-\n · ==========\n ·  :",)*
- `key S_z`: 788 · '=> ·  Yug ·  nn ·  tun ·  Gaut · 663 ·  merg  *(init: uent · ycler · ochen · itant · ampler)*
- `key R`:  each ·  being · ...\n\n\n · chet ·  quien · kap ·  such ·  all  *(init:  splitting · yclic · Composer ·  prag · ardu)*
- `key R_z`:  Frau ·  being ·  all ·  each ·  quien · kap ·  the · able  *(init:  splitting ·  prag · Composer ·  GNU ·  simpl)*
- `query S`:  a ·  an · ] ·  A · } · He · ) · A  *(init: LP · 表 ·  expression · kol · umno)*
- `query S_z`: s · is · * · a · e · o · $ · i  *(init: 表 · zych ·  repetitions · (Parser ·  parfait)*
- `query R`: /from · (),' · /OR · /or · ].[ · thin ·  optionally · /:  *(init:  complexity ·  flexibility ·  Complexity ·  syntax ·  simpl)*
- `query R_z`: /: · _plate · (),' · htub · /__ · ()." · _vect · uzzer  *(init:  flexibility ·  complexity ·  spices ·  Complexity ·  simpl)*

**Top keys:**

-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  $10⏎Minimum option price⏎⏎How does binary⟪ options⟫ brokers make
- . But it's clear from the conversation with Nic⟪odem⟫us,
-  helix in Brl1 is required for nuclear⟪ pore⟫ complex bi
-  to suffer this fate, the Caesar salad, holland⟪aise⟫, may
- 2. Otona wa Wakatte Kuren⟪ai⟫⏎ 
- Ice cream cone cupcakes were a huge hit!⏎⏎Had⟪ley⟫ had a
-  socially conscious, running a school for impoverished kids in⟪ India⟫.⏎⏎Martin

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ies!⏎⏎⏎Saturday, November 8,⟦ ⟧  →  ⟪This⟫ blog  (0.84, h7)
-  I'm aware of:⏎⏎1) "⟦The⟧  →  ⟪Thursday⟫,  (0.91, h7)
- 2. HADOOP-1269⟦⏎⏎⟧  →  ⟪Uploaded⟫ image  (0.93, h7)
-  of ⏎      time. The mentioning of⟦ the⟧  →  ⟪It⟫'s  (0.75, h7)
- us operandi was to establish relationships with⟦ the⟧  →  ⟪Cy⟫ber  (0.80, h7)
-  shouldn't take you long: Skylanders⟦:⟧  →  ⟪The⟫ Biggest  (0.59, h7)

### L9 kv4

#### L9 kv4 c12 (head h9) — work 0.051, rate 0.569 | cos(k, init)=-0.06, cos(q, init)=0.07, cos(k, q)=-0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  glamorous ·  murky ·  evangelical ·  exotic ·  undergraduate ·  charming ·  hospitalized ·  provocative  *(init: 253 · alem · alam · arth · ham)*
- `key S_z`:  republican ·  Rohingya ·  McCartney ·  Motorcycle ·  ========================================================================= ·  McCl · ocache ·  motorcycle  *(init: arth · illard · chal · halt · ará)*
- `key R`: usted · agged · \u200b\n\n · many · arti · esto · mith · <fieldset  *(init: ep ·  ** · support · ** · onde)*
- `key R_z`:  Bu ·  Prest · .accuracy · -switch ·  Sn · ging · <fieldset · /pr  *(init: support ·  formulate · -vous · supports · ep)*
- `query S`: outfile ·  Guatemala ·  tomorrow ·  virt ·  december ·  Municip ·  surre ·  afternoon  *(init:  Lag ·  lac ·  Pol ·  tor ·  chlor)*
- `query S_z`: Americ ·  december ·  september ·  Guatemala · atemala · _super · daf ·  suc  *(init:  Hash ·  lac · anch · lav ·  Kag)*
- `query R`: , · /m · ( · /re · \n · /ex · 's · /  *(init: anoi · ;"></ · clone · orean ·  (),)*
- `query R_z`: , · /m · ( · /re · /ex · / · /s · -c  *(init: orean · ;"></ · .Locale ·  permutation · .getResult)*

**Top keys:**

-  need to convert your energy to use regular appliances⟪⏎⏎⟫Like I
-  See map.⏎⏎Life cycle[edit]⏎⏎Based on⟪ the⟫ climate in
-  the similar title.smoke⏎⏎Predator of Flame⟪⏎⏎⟫Laura a
- Site Menu ▼⏎⏎Crimes Against Tourists⟪⏎⏎⟫Guide No
- How a large protein complex assembles in a cell⟪.⏎⏎⟫MOL
-  center of our Milky Way.⏎⏎Stellar black holes⟪⏎⏎⟫In theory
-  of a series on⏎⏎⏎Buddhism and⟪ psychology⟫⏎B
-  Editor: Gupta et al. raise important issues regarding⟪ molecular⟫ profiling as

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎    5020 Bergen⏎⏎pro⟦te⟧  →  ⟪•⟫ E  (0.84, h9)
-  Page⏎Add New Page Talk0⏎⏎⏎⟦Trans⟧  →  ⟪Psych⟫ology  (0.82, h9)
- 30    : 00⏎⏎The⟦ cost⟧  →  ⟪A⟫pt  (0.85, h9)
-  on game writing on Wednesday, yet Chuck⟦ Wend⟧  →  ⟪Pred⟫ator  (0.86, h9)
-  Ridiculous Thing I’ve He⟦ard⟧  →  ⟪Why⟫ “  (0.94, h9)
- , 2013) - News -⏎⟦Switch⟧  →  ⟪The⟫ Biggest  (0.93, h9)

#### L9 kv4 c107 (head h9) — work 0.042, rate 0.570 | cos(k, init)=0.09, cos(q, init)=0.02, cos(k, q)=-0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  murky ·  glamorous ·  charming ·  exotic ·  evangelical ·  provocative ·  undergraduate ·  cynical  *(init: _utilities · 474 · textbox · CHK · GridLayout)*
- `key S_z`:  republican ·  Rohingya ·  Motorcycle ·  ========================================================================= ·  fracking ·  motorcycle · ocache ·  Rupert  *(init: textbox · BOOL · ivirus · _warning · WRAPPER)*
- `key R`: agged · usted · esto · quel · many ·  котор · rippling ·  wherein  *(init:  alguna ·  cats · othy · ニ · 以)*
- `key R_z`:  Bu ·  Prest · .accuracy · /pr · ging · >"+\n · lify · rippling  *(init:  cats ·  alguna · ニ · 以 · othy)*
- `query S`:  a ·  an ·  his · ] ·  he ·  her ·  It · }  *(init:  Abrams ·  FDA ·  asking ·  Asking ·  Take)*
- `query S_z`: is · * · " · s · } · > · = · ”  *(init:  adalah ·  Abrams · -html · bgcolor ·  crt)*
- `query R`: tas · verter · /from ·  kind · htub · (),' · eron ·  optionally  *(init:  soak · Today ·  today · 今 ·  Today)*
- `query R_z`: verter · htub · contained · /__ · ching · Sampling ·  kind ·  KIND  *(init:  soak · Today ·  Babe · ls · vsp)*

**Top keys:**

-  need to convert your energy to use regular appliances⟪⏎⏎⟫Like I
-  the similar title.smoke⏎⏎Predator of Flame⟪⏎⏎⟫Laura a
- How a large protein complex assembles in a cell⟪.⏎⏎⟫MOL
-  talk about some trends we're seeing.⏎⏎On Risk⟪⏎⏎⟫Last quarter
- Site Menu ▼⏎⏎Crimes Against Tourists⟪⏎⏎⟫Guide No
-  center of our Milky Way.⏎⏎Stellar black holes⟪⏎⏎⟫In theory
-  See map.⏎⏎Life cycle[edit]⏎⏎Based on⟪ the⟫ climate in
- Twenty-Nine Medical Causes of “Schizophrenia⟪”⏎⏎⟫Excerpt

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 2. HADOOP-1269⟦⏎⏎⟧  →  ⟪Uploaded⟫ image  (0.77, h9)
-  5020 Bergen⏎⏎proteome⟦ ⟧  →  ⟪•⟫ E  (0.81, h9)
-  binary options brokers make money⏎⏎Instant payments⟦⏎⏎⟧  →  ⟪Gain⟫ up  (0.81, h9)
-  Action, activity and the chance to play⟦⏎⏎⟧  →  ⟪Say⟫ it  (0.62, h9)
- velies!⏎⏎⏎Saturday, November 8⟦,⟧  →  ⟪This⟫ blog  (0.67, h9)
- ⏎⏎The cost of 15 kgs⟦.⟧  →  ⟪A⟫pt  (0.80, h9)

#### L9 kv4 c120 (head h9) — work 0.039, rate 0.730 | cos(k, init)=0.17, cos(q, init)=0.09, cos(k, q)=-0.11

**Lens reads (trained; init in parentheses):**

- `key S`:  Lithuania · _instr ·  ive ·  Slovakia ·  Retorna ·  eles ·  weiß · uania  *(init:  beneath · during ·  bra ·  Sah ·  ########################################################################)*
- `key S_z`: uania ·  Tecn ·  Lithuania ·  kaufen · üssen ·  Retorna ·  eles ·  Vale  *(init:  ################ ·  Sah · aber · below ·  cerca)*
- `key R`: , · \r\n · \n · : · /ex · :\r\n · \r\n\t\r\n · \r\n\t\t\r\n  *(init: ward · gether · wards · ides ·  regards)*
- `key R_z`: , · : · \r\n · \n · /ex · \r\n\t\r\n · \r\n\t\t\r\n · \n\t\t\n  *(init: ward ·  Ini ·  regards · gether ·  Disclaimer)*
- `query S`:  cleric · Carol ·  collagen · !!!! ·  wizards ·  Wizard ·  wizard · ToggleButton  *(init:  Capability ·  capabilities · _candidates ·  assertions ·  endeavors)*
- `query S_z`: Carol · ログ ·  collagen · Steel · élé · werk · 京 · riott  *(init: agit ·  Capability · portunity · agement · igators)*
- `query R`:  and ·  or ·  vs · -based ·  etc · ’s ·  but ·  versus  *(init:  during ·  by ·  after ·  in ·  across)*
- `query R_z`:  and ·  or · -based ·  vs ·  but ·  (* ·  (` · ification  *(init:  during ·  by ·  in ·  after ·  across)*

**Top keys:**

-  and as their activity level varies.⏎⏎A very active⟪ teenager⟫, for
- . Finally, it provides a number of measures your⟪ agency⟫ can take
-  want."⏎⏎Warrior Works, a project to provide⟪ veterans⟫ with news
- . This option was undesirable to Guillermo; he⟪ was⟫ not interested
-  would you want to go through the internet? If⟪ its⟫ on the
-  guy when he finished. Often you sense that the⟪ judges⟫ commit to
-  quasi-governmental agency. Wait ...⏎⏎Are Sports Le⟪agues⟫ or Teams
-  you getting into by installing solar panels? How will⟪ having⟫ a solar

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Portland, OR⏎⏎Center for Problem-O⟦rient⟧  →  ⟪201⟫5  (0.93, h9)
-  Rock Lee/Otona wa Wakatte⟦ ⟧  →  ⟪K⟫ur  (0.90, h9)
-  2007⏎⏎⏎Escherichia⟦ coli⟧  →  ⟪⏎⏎⟫Volume  (0.81, h9)
-  5020 Bergen⏎⏎proteome⟦ ⟧  →  ⟪•⟫ E  (0.81, h9)
-  18 Next⏎"yep news⟦ tower⟧  →  ⟪Hell⟫'s  (0.66, h9)
- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.99, h9)

#### L9 kv4 c62 (head h8) — work 0.038, rate 0.743 | cos(k, init)=0.16, cos(q, init)=0.11, cos(k, q)=-0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  Lithuania ·  Slovakia ·  Retorna · _instr ·  Guatemala ·  Vale ·  artisans · TabIndex  *(init: UNC · ...\n\n\n\n\n\n · Ek · ophil · ='+)*
- `key S_z`:  Lithuania ·  Slovakia · uania · üssen ·  Retorna ·  Tecn ·  Slovak ·  Vale  *(init:  HS ·  epub · ophil · EIF · Dropdown)*
- `key R`: , · \n · \r\n · : · \r\n\t\r\n · /ex · \r\n\t\t\r\n · \n\t\n  *(init: plain · agnet · OC · Assembler · Cover)*
- `key R_z`: , · : · \r\n · \r\n\t\r\n · \n · \r\n\t\t\r\n · \n\t\n · \n\t\t\n  *(init: .Element · agnet · plain · Cover · Assembler)*
- `query S`:  their ·  his ·  its ·  your ·  a ·  her ·  has ·  this  *(init:  super ·  freaking ·  Super ·  dangerous ·  chocolate)*
- `query S_z`:  his · ides ·  their ·  has ·  have ·  your ·  its ·  her  *(init:  Super ·  super ·  chocolate ·  flash · super)*
- `query R`:  either ·  both ·  first ·  more ·  various ·  physically ·  finally ·  fine  *(init:  E ·  fire ·  surprise ·  earth · pii)*
- `query R_z`:  ش ·  more ·  fine ·  supposed ·  congen ·  both ·  simply ·  potentially  *(init:  E ·  Fire ·  fire ·  Magnus · Resolver)*

**Top keys:**

-  at Departure Ward 6.⏎⏎There are already⟪ five⟫ people in
- ING’ be arranged?⏎⏎⏎⏎⏎⏎⏎The body weight of⟪ seven⟫ students of
-  and as their activity level varies.⏎⏎A very active⟪ teenager⟫, for
-  want."⏎⏎Warrior Works, a project to provide⟪ veterans⟫ with news
- . Somebody must’ve seen the fire yet. The⟪ firefighters⟫ had to
-  and below-average depression. To specify which of the⟪ sixteen⟫ values has
- alonians 3:10⏎⏎This passage is⟪ often⟫ used to
-  for a racist rant that was surreptitiously⟪ recorded⟫ on tape

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  beginning of ⏎      time. The mentioning⟦ of⟧  →  ⟪It⟫'s  (0.97, h9)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.94, h9)
-  games in. Only if Brian Burke with⟦ his⟧  →  ⟪Arm⟫chair  (0.92, h8)
- brokers primates and rabbits have suggested⟦ the⟧  →  ⟪Gain⟫ up  (0.73, h8)
-  J. Wampler, PhD⏎⟦In⟧  →  ⟪Ay⟫iti  (0.71, h9)
- Now can’t you hear me call?⏎⏎⟦Sh⟧  →  ⟪Say⟫ it  (0.80, h9)

### L9 kv5

#### L9 kv5 c106 (head h10) — work 0.037, rate 0.389 | cos(k, init)=0.33, cos(q, init)=0.14, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`: …the · \tthe · THE · The · :The ·  THE · -The ·  The  *(init:  understandably ·  officially ·  vastly ·  largely ·  mostly)*
- `key S_z`: nThe · THE · owej · :The ·  Sheffield · -The ·  THE · The  *(init:  externally ·  personn ·  almost ·  amongst ·  toujours)*
- `key R`:  following ·  slightest · oretical · following ·  aforementioned · oret ·  latest ·  biggest  *(init: inte · uve · inic · soles · Contents)*
- `key R_z`:  developed ·  outset · pled ·  finest ·  following ·  notoriously ·  clay ·  horrific  *(init: inte · ortal · issenschaft · inic · -General)*
- `query S`: THE ·  Cyber ·  rivers ·  River ·  PURE ·  river ·  Scotch ·  sky  *(init:  largely ·  greatly ·  understandably ·  heavily ·  vastly)*
- `query S_z`: Roy · Proj ·  Dra ·  Moist ·  réal · coh ·  Roy · \tsys  *(init:  clich ·  frivol ·  kinds ·  later ·  reperc)*
- `query R`: ’s · 's ·  and · `s · /L · hood · ´s · /new  *(init: oron · ?\n\n\n\n · YW ·  conven · awa)*
- `query R_z`: 's · ’s · /new · /L · `s · /f · hood ·  MsgBox  *(init: oron · .Windows · YW · awa ·  conven)*

**Top keys:**

-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  have not come across a song that IS tied to⟪ the⟫ series and
-  friends and allies.⏎⏎    At the same time that⟪ the⟫ United States
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  is part of the Liliaceae family.⟪ The⟫ orchid
-  or determine whether a buyer’s offer is reasonable.⏎⏎⟪The⟫ process can
-  Carey Martell, CEO of the company. "⟪The⟫ biggest problem

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 'm aware of:⏎⏎1) "The⟦ poor⟧  →  ⟪Thursday⟫,  (0.82, h10)
-     5020 Bergen⏎⏎prote⟦ome⟧  →  ⟪•⟫ E  (0.88, h10)
- emphasis mine):⏎⏎At his trial after the⟦ Second⟧  →  ⟪Tag⟫ Archives  (0.85, h10)
-  course⏎⏎With the enthusiastic support of the⟦ Saskatchewan⟧  →  ⟪Canadian⟫ high  (0.81, h10)
-  Isoflavones are derived from so⟦ya⟧  →  ⟪S⟫oya  (0.94, h10)
-  happened". ⏎⏎Two guys from the⟦ Dallas⟧  →  ⟪"This⟫ all  (0.93, h10)

#### L9 kv5 c15 (head h10) — work 0.033, rate 0.706 | cos(k, init)=0.20, cos(q, init)=0.07, cos(k, q)=-0.14

**Lens reads (trained; init in parentheses):**

- `key S`: 558 · STIT ·  Pir · Ein ·  Trot · Pot · .'. · 556  *(init: >\n\n\n ·  Wool · +": · ?>\n\n · ubar)*
- `key S_z`: 558 · Ein · STIT · .Split · 열 ·  Ein ·  Trot · ="+  *(init: allax · coon · combe ·  Wool · actoring)*
- `key R`:  each · (self ·  themselves ·  quien ·  such · 串 · chet ·  the  *(init:  Herc · es · rames · -cap · -active)*
- `key R_z`:  Frau · 串 · (self ·  shorten ·  stride ·  the ·  quien ·  each  *(init: -cap · -active ·  Herc · é · ogr)*
- `query S`:  an ·  a ·  An ·  I · 'm ·  A · An · ’m  *(init:  File ·  Spreadsheet ·  snapshot ·  problems ·  sensor)*
- `query S_z`:  - ·  + ·  E · - · To ·  o ·  H ·  **  *(init:  File ·  TEST ·  sobre · (map ·  Image)*
- `query R`: /or ·  ..."\n\n · …) · phans · …)\n\n · ooo · rew · /]  *(init:  Full · utt ·  doubling ·  Modern ·  plagiarism)*
- `query R_z`: /] ·  ',\n ·  ';\n · …) · ooo · …)\n\n · /or · }-{  *(init:  Full ·  doubling ·  Modern ·  Conservation ·  conservation)*

**Top keys:**

-  $10⏎Minimum option price⏎⏎How does binary⟪ options⟫ brokers make
-  2012⏎⏎Gracen's 4th⟪ Birthday⟫!⏎⏎On
- , but it's like one big, ongoing Out⟪lander⟫ movie or
-  an engaging young couple, who happen to have intellectual⟪ disabilities⟫.⏎⏎Gab
-  is related to me?⏎⏎⏎⏎⏎⏎A and B are two⟪ taps⟫ which can
-  other than tension-type headaches is suspected. Compared to⟪ migraine⟫ (the
-  Probably you were under the influence of a Uranus⟪ transit⟫. When
- -promised punitive measures against $60 billion worth of⟪ Chinese⟫ goods,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  November 8, 2014⏎⏎⟦S⟧  →  ⟪This⟫ blog  (0.84, h10)
-  Esq. on April 29,⟦ ⟧  →  ⟪Skip⟫ to  (0.84, h11)
-  luna⏎(Linnaeus,⟦ ⟧  →  ⟪Act⟫ias  (0.95, h10)
-  Business Professor, updated September 29,⟦ ⟧  →  ⟪Communication⟫ and  (0.87, h11)
-  meant for vintage-era hockey. What-the⟦-⟧  →  ⟪Arm⟫chair  (0.74, h11)
-  Intake Calculators.⏎⏎The Australian Food⟦ and⟧  →  ⟪Learn⟫ About  (0.66, h11)

#### L9 kv5 c22 (head h10) — work 0.033, rate 0.397 | cos(k, init)=0.28, cos(q, init)=0.04, cos(k, q)=-0.07

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · …the · THE · The ·  THE ·  The · :The · -The  *(init:  understandably ·  desperately ·  thankfully ·  specifically ·  traditionally)*
- `key S_z`:  Sheffield ·  Brasil · THE · nThe ·  Sidney · _HE · :The ·  THE  *(init: September ·  struggling ·  Kickstarter ·  successor ·  September)*
- `key R`:  following ·  slightest · following · oretical ·  latest ·  newest ·  biggest ·  finest  *(init: ざ · \xa0 · .arg · rant · azed)*
- `key R_z`:  safest ·  finest ·  notoriously ·  developed ·  Cary ·  following · pled ·  midst  *(init: .arg ·  tilted · ざ ·  Evans · -formed)*
- `query S`:  a ·  they ·  have ·  has ·  the ·  an ·  their ·  some  *(init:  funding ·  leveraging ·  advocacy · Scaling ·  advocating)*
- `query S_z`: " · > · ” · ) · - · : ·  - · ]  *(init:  Schultz ·  SOS · Scaling · unding · .Support)*
- `query R`: /from ·  kind ·  the ·  either ·  ** ·  various · unto · ,json  *(init: ieu · иг · oodle · oin · irit)*
- `query R_z`:  kind ·  ** ·  the · /from ·  supposed ·  either · uv · uras  *(init: иг · ieu · oin · irit · oodle)*

**Top keys:**

-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  have not come across a song that IS tied to⟪ the⟫ series and
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  friends and allies.⏎⏎    At the same time that⟪ the⟫ United States
-  is part of the Liliaceae family.⟪ The⟫ orchid
-  or determine whether a buyer’s offer is reasonable.⏎⏎⟪The⟫ process can
-  save his career. Almost any player that comes to⟪ the⟫ Bluehole

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Action, activity and the chance to play⟦⏎⏎⟧  →  ⟪Say⟫ it  (0.74, h10)
-  Moth (Actias luna)⟦ is⟧  →  ⟪Act⟫ias  (0.67, h10)
- Predator of Flame⏎⏎Laura awoke⟦ to⟧  →  ⟪Pred⟫ator  (0.83, h10)
-  military training course⏎⏎With the enthusiastic support⟦ of⟧  →  ⟪Canadian⟫ high  (0.87, h10)
-  the view that she is accustomed to seeing⟦ in⟧  →  ⟪Gain⟫ up  (0.87, h10)
- 's do it!' and then it happened⟦".⟧  →  ⟪"This⟫ all  (0.84, h10)

#### L9 kv5 c85 (head h10) — work 0.030, rate 0.387 | cos(k, init)=0.15, cos(q, init)=0.07, cos(k, q)=-0.32

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · …the · The ·  The · THE ·  THE · -The · :The  *(init:  Position ·  position · Position ·  Positioned ·  Positions)*
- `key S_z`: nThe · THE · -The · :The ·  THE ·  Sidney ·  Sheffield · The  *(init: levant · Receive ·  Position · Position · Associated)*
- `key R`:  following ·  slightest · oretical · following ·  biggest ·  aforementioned ·  newest ·  finest  *(init:  positions ·  Positions · mes ·  position · POSITION)*
- `key R_z`:  safest ·  finest ·  following ·  Cary ·  outset ·  developed ·  notoriously ·  biggest  *(init:  positions · mes ·  position ·  Positions · POSITION)*
- `query S`:  regeneration ·  intrig ·  outfile ·  responsiveness ·  inventions ·  videog ·  affordability ·  invocation  *(init:  Oman ·  diplomat ·  sovereign ·  deepen ·  principally)*
- `query S_z`: станов · _emb · ToggleButton ·  includ · attachment · _integration ·  regeneration ·  incarn  *(init:  stato · ppelin ·  diplomat ·  Oman ·  libero)*
- `query R`: able ·  the · ( ·  these · [ · /re · -m · ,  *(init:  married ·  my ·  spouses ·  mine ·  spouse)*
- `query R_z`: able · ( · -m · /m · (C · /ex ·  the · /re  *(init:  married ·  already · osph ·  existing · mes)*

**Top keys:**

-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  have not come across a song that IS tied to⟪ the⟫ series and
-  friends and allies.⏎⏎    At the same time that⟪ the⟫ United States
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  Carey Martell, CEO of the company. "⟪The⟫ biggest problem
-  or determine whether a buyer’s offer is reasonable.⏎⏎⟪The⟫ process can
-  Jain philosophy of inwardly directed violence).⏎⏎Unfortunately,⟪ the⟫ writer didn

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎Predator of Flame⏎⏎Laura a⟦woke⟧  →  ⟪Pred⟫ator  (0.94, h10)
- , 2013)⏎⏎The summer is⟦ winding⟧  →  ⟪The⟫ Biggest  (0.60, h10)
-  what comes into my view is a woman⟦ crying⟧  →  ⟪Chapter⟫   (0.80, h10)
-       time. The mentioning of the command⟦ sends⟧  →  ⟪It⟫'s  (0.58, h10)
-  2018⏎⏎As 2018⟦ draws⟧  →  ⟪Cy⟫ber  (0.91, h10)
-  0 1 4 Each location⟦ features⟧  →  ⟪Restaurant⟫ Development  (0.71, h10)

### L9 kv6

#### L9 kv6 c80 (head h13) — work 0.059, rate 0.609 | cos(k, init)=-0.01, cos(q, init)=-0.04, cos(k, q)=-0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  residents ·  reside ·  resides ·  residing ·  Residents ·  suited ·  Populate ·  readers  *(init: "C · >C · (C · \tC · =C)*
- `key S_z`:  progen · USART ·  robin ·  baud ·  Nos ·  suited ·  Jian ·  Robin  *(init:  Claus · <Class · KC ·  KC · "C)*
- `key R`: , · amel · \n\n · -only · 's · ’s · utes · ...  *(init:  arm ·  arms · arm · ox · pow)*
- `key R_z`: , · / · -only · amel · ( · wolf · \n\n · …the  *(init:  arm ·  NFC ·  arms · #pragma · arm)*
- `query S`:  a ·  an ·  they ·  It ·  I ·  it ·  his ·  things  *(init: "C · (C · >C · >c · \tC)*
- `query S_z`:  - · 0 ·  a · > ·  All ·  be · - · )  *(init: "C · >c · >C · "c · -c)*
- `query R`:  kind · eron ·  KIND · /from · ″ ·  possibly ·  kinds · tems  *(init: isti · worth ·  Deb · iras · don)*
- `query R_z`:  kind ·  HALF · nf · paragus ·  KIND · Sampling · uv ·  comply  *(init: ROM · .getInstance · worth · rom ·  quatre)*

**Top keys:**

-  highly popular tourism venues have a “similar season to⟪ tourism⟫,”5
-  that nothing should be done for the poor on a⟪ political⟫/structural
-  I have not come across a song that IS tied⟪ to⟫ the series
-  TSN once and for all retire the Making Boys⟪ Into⟫ Men trope
- There are two kinds of propaganda — rational propaganda in⟪ favor⟫ of action
-  J. Wampler, PhD⏎In Cre⟪ole⟫ kapab
-  detected!⏎⏎⏎⏎Oh boy. Its a disaster 6⟪ games⟫ in.
-  a number of its holdings and a huge number of⟪ employees⟫.⏎⏎It

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a shotgun. They try to touch everything⟦ they⟧  →  ⟪The⟫ Biggest  (0.95, h13)
-  15:11⏎⏎    So far⟦,⟧  →  ⟪Read⟫ The  (0.88, h13)
-  to the surface. How can we ensure⟦ and⟧  →  ⟪The⟫ City  (0.81, h13)
-  on the QB Inquirer, we will⟦ be⟧  →  ⟪It⟫'s  (0.90, h13)
-  are all the rage these days if you⟦ are⟧  →  ⟪Written⟫ by  (0.93, h13)
- with this genre right now. Any⟦ ⟧  →  ⟪This⟫ blog  (0.87, h13)

#### L9 kv6 c5 (head h12) — work 0.046, rate 0.490 | cos(k, init)=0.07, cos(q, init)=0.10, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`:  nevertheless ·  namely ·  therefore ·  apparently ·  perhaps ·  thus ·  recently ·  nonetheless  *(init:  Andr ·  Arn · —or · .Av ·  Rpc)*
- `key S_z`: ”; · ”) ·  namely ·  WHICH ·  latter · ,this ·  ""; · ”，  *(init:  Andr ·  Rpc · Rgb · "On · .res)*
- `key R`:  circular · ServerError · zet ·  firstly ·  Circular ·  `\\ · icus · https  *(init: also ·  also · ctype · elib · they)*
- `key R_z`:  circular ·  Circular ·  equip · zet · Trail · ServerError ·  rec ·  McCarthy  *(init: also ·  also · [" · ctype · \tdist)*
- `query S`:  a ·  an ·  I ·  It ·  he ·  they ·  his · It  *(init: .And · ;. ·  Am · Am ·  wasn)*
- `query S_z`: a · is · " · s · е · } · ) · ”  *(init:  Pdf · ;. ·  Ud · .And ·  。)*
- `query R`:  kind · (),' ·  eventual · eron · tas · /from · ″ · #:  *(init:  also ·  however ·  furthermore ·  moreover ·  thus)*
- `query R_z`:  kind ·  KIND · (),' · \tan · verter ·  sort · ()." · contained  *(init:  also ·  however ·  furthermore ·  indeed ·  thus)*

**Top keys:**

-  meals. The size and number, as well as⟪,⟫ symptoms of
-  may call for separate analyses and responses. These problems⟪,⟫ which are
-       lurk inside will be erased. There lies⟪,⟫ one command
- oco and Susser have fueled speculation about where growth⟪--⟫both through
-  want to post a response. So you get both⟪.⟫ Lucky you
-  alarming new research published in Nature Climate Change. Its⟪ a⟫ sobering
-  always state that the risk of someone getting food poisoning⟪,⟫ or salmon
-  mind, practice “other-oriented” speech and thereby⟪,⟫ enhance communication

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  war as part of an overall policy,⟦ a⟧  →  ⟪﻿⟫Us  (0.77, h12)
- hi, the patron saint of misogynists⟦⏎⏎⟧  →  ⟪Thursday⟫,  (0.91, h12)
- " misintepreted Scripture passages⟦⏎⏎⟧  →  ⟪Thursday⟫,  (0.88, h12)
-  Idol 4 is such a compelling show⟦⏎⏎⟧  →  ⟪Sunday⟫,  (0.90, h12)
-  from a qualified medical or health care professional⟦.⟧  →  ⟪Learn⟫ About  (0.92, h12)
-  a main character as more as side main⟦).⟧  →  ⟪K⟫ur  (0.85, h12)

#### L9 kv6 c86 (head h13) — work 0.046, rate 0.644 | cos(k, init)=0.08, cos(q, init)=0.03, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  reside ·  residents ·  resides ·  yeah ·  readers ·  residing ·  suited ·  notion  *(init:  Samantha · .proxy ·  Athena · avra ·  Albania)*
- `key S_z`:  progen ·  robin ·  baud · USART ·  USART ·  suited ·  vib ·  correspond  *(init:  abdomen · .proxy ·  Samantha ·  Athena ·  senha)*
- `key R`: , · amel · \n\n · ’s · \n · -only · ( · ...  *(init: awei ·  itself · ique · .Mask · ates)*
- `key R_z`: , · amel · ( · / · wolf · : · \n\n · -only  *(init: awei · etimes · .Mask · Hugh · ique)*
- `query S`:  malfunction · ToggleButton · _emb ·  orchest ·  fullName ·  videog · nickname ·  Exec  *(init:  software ·  panel ·  panels ·  propaganda ·  Software)*
- `query S_z`: _emb · ToggleButton ·  Colleg ·  работ ·  Exec ·  integ · INCREMENT ·  rencontr  *(init:  Catalyst ·  github · MetaData ·  panels ·  APIs)*
- `query R`:  and ·  that · , · able ·  from ·  with ·  whose ·  the  *(init:  has ·  are ·  may ·  is ·  consists)*
- `query R_z`: able ·  that ·  and · (C ·  with · -focused · lund · (  *(init:  has ·  are ·  consists ·  may ·  is)*

**Top keys:**

-  I have not come across a song that IS tied⟪ to⟫ the series
- -known, and almost unknown⏎Dementia paraly⟪tica⟫⏎Por
-  An amphipathic helix in Brl⟪1⟫ is required
-  your nominees.⏎So here goes!⏎⏎The Book Travel⟪ers⟫ Questions:
-  mobile application.⏎⏎More information can be found at⏎⏎⟪About⟫ Martell
-  cause you to become worn out and exhausted. View⟪ at⟫ the web
-  that nothing should be done for the poor on a⟪ political⟫/structural
-  J. Wampler, PhD⏎In Cre⟪ole⟫ kapab

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , 2013)⏎⏎The summer is⟦ winding⟧  →  ⟪The⟫ Biggest  (0.98, h13)
-  water to be further added is:⏎⏎⏎⏎⏎⏎The⟦ cost⟧  →  ⟪A⟫pt  (0.89, h13)
-  with a 2 week history of ch⟦ills⟧  →  ⟪This⟫   (0.97, h13)
-  and control of proteostasis⏎⏎Each⟦ cell⟧  →  ⟪•⟫ E  (0.90, h13)
- % of the population though most stones are⟦ asympt⟧  →  ⟪Select⟫ Page  (0.99, h13)
-  at least 6 minutes to kill any⟦ bacteria⟧  →  ⟪Written⟫ by  (0.92, h13)

#### L9 kv6 c51 (head h13) — work 0.044, rate 0.736 | cos(k, init)=-0.03, cos(q, init)=0.10, cos(k, q)=-0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  oneself ·  forefront ·  sheer ·  ongoing ·  although ·  towards ·  Although ·  courtyard  *(init: '))\n\n\n · )'],\n · ]))\r\n · !')\n\n · \')")\n)*
- `key S_z`:  frais ·  TORT · .localtime ·  localtime ·  lent ·  Retorna ·  setText · ,int  *(init: ltk · ereal · ifton · imer · ISTER)*
- `key R`:  her ·  bases ·  ser ·  traffic · \n · /ex ·  she · .Remote  *(init: $\n · bler ·  ()\n · AVA ·  rencontr)*
- `key R_z`:  ser · ."""\n · .Remote ·  issues · ).' ·  bases · .)\n ·  her  *(init:  fetch ·  Shepherd ·  rencontr · itary · $\n)*
- `query S`: 项目 ·  MSC · _SECURITY · .Student ·  Masc · Groups · Misc · Channels  *(init: Christian ·  brother ·  bee ·  Smith ·  Farmer)*
- `query S_z`: Hist · 项目 · .sex ·  MSC · Misc ·  Masc · _hist · _doc  *(init: 17 · Christian ·  Farmer ·  Smith · Bone)*
- `query R`:  of ·  etc ·  and ·  cannot ·  could · ’s ·  should ·  are  *(init: stands ·  stands · habi · anel · arel)*
- `query R_z`:  of ·  cannot ·  couldn ·  could ·  are ·  etc ·  or ·  shouldn  *(init:  stands · stands · ("$ · habi · elsing)*

**Top keys:**

- , passing by the crowds of students soliciting new⟪ members⟫ into their
-  are ignoring the interior voice within then your people,⟪ job⟫, or
- uldip launched into Jee Karda from Singh⟪ is⟫ Kinng
-  the conversation with Nicodemus, who as a⟪ Jew⟫ wouldn't
-  confirms the diagnosis of stones and rules out tumor and⟪ other⟫ diagnoses.⏎⏎
-  efficacy of such vac- cines have how does⟪ binary⟫ options brokers
-  spammer is seeing people who advertise the number of⟪ contacts⟫ they have
-  behavioral deterioration occurs and the person may be believed to⟪ have⟫ a "

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  3, 2013)⏎⏎The⟦ summer⟧  →  ⟪The⟫ Biggest  (0.94, h13)
-  8, 2014⏎⏎S⟦ister⟧  →  ⟪This⟫ blog  (0.98, h13)
- . HADOOP-1269⏎⏎⟦DFS⟧  →  ⟪Uploaded⟫ image  (0.92, h13)
-  but what comes into my view is a⟦ woman⟧  →  ⟪Chapter⟫   (0.98, h13)
- ⏎⏎Find a Lawyer⏎⏎More Options⏎⏎⟦Donald⟧  →  ⟪Skip⟫ to  (0.98, h13)
- ⏎⏎Instant payments⏎⏎High density environments Their⟦ person⟧  →  ⟪Gain⟫ up  (0.97, h13)

### L9 kv7

#### L9 kv7 c44 (head h15) — work 0.051, rate 0.517 | cos(k, init)=0.31, cos(q, init)=0.17, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  infancy ·  voyeur · )!\n ·  angst ·  romance ·  ;)\n\n · ~\n\n ·  Farm  *(init: The · )]\n\n ·  the · '))\n\n · .”\n\n\n\n)*
- `key S_z`:  dansk ·  Rath ·  soph ·  Soph · ossier ·  Mar ·  Zot ·  FONT  *(init:  the · the · The ·  The · \tThe)*
- `key R`: pir · eros · MING ·  controller · oretical ·  advent · ascending ·  expos  *(init: oret ·  following · assy · cept · oretical)*
- `key R_z`: perf · MING ·  controller · ascending ·  York · (Z ·  também · =z  *(init: oret ·  perfectly · assy ·  following · ARK)*
- `query S`: outfile ·  virt ·  outfile ·  evenings ·  nov ·  december ·  glitter ·  videog  *(init:  cleanly ·  blatantly ·  shimmer ·  swirling ·  squarely)*
- `query S_z`: станов · outfile ·  december ·  Suk ·  Cyril · ynchron ·  outfile · _RESP  *(init:  intertw ·  Velvet ·  blanc ·  bgcolor ·  candid)*
- `query R`: , · ( · ' · 's · [ · ’s · / · /re  *(init:  its ·  homes ·  N ·  § ·  `)*
- `query R_z`: ( · , · /m · / · -on · -m · -c · /re  *(init:  N ·  ` ·  § ·  almost ·  its)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  have not come across a song that IS tied to⟪ the⟫ series and
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  12/26/2012 --⟦ Mart⟧  →  ⟪Crow⟫dfunding  (0.91, h15)
- —March 2007⏎⏎⏎Escher⟦ich⟧  →  ⟪⏎⏎⟫Volume  (0.88, h15)
-  email address has changed to⏎⏎Thanks lo⟦vel⟧  →  ⟪This⟫ blog  (0.81, h15)
-  activity and the chance to play⏎⏎566⟦946⟧  →  ⟪Say⟫ it  (0.78, h14)
-  Probably you were under the influence of a⟦ Uran⟧  →  ⟪Have⟫ you  (0.58, h15)
- ⏎    5020 Bergen⏎⏎pro⟦te⟧  →  ⟪•⟫ E  (0.62, h15)

#### L9 kv7 c20 (head h15) — work 0.051, rate 0.524 | cos(k, init)=0.20, cos(q, init)=0.06, cos(k, q)=-0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  infancy ·  voyeur ·  angst ·  romance ·  murky ·  mainstream ·  Ironically ·  controversial  *(init: อ · 星 · ０ ·  scand · 772)*
- `key S_z`:  dansk ·  Rath ·  infancy ·  Zot ·  soph ·  voyeur · ──────── ·  submar  *(init: 星 ·  senza · 持 · 县 · す)*
- `key R`: pir ·  controller · MING · eros · thin · ascending · ph ·  food  *(init:  nor ·  anymore ·  anything ·  nada ·  neither)*
- `key R_z`:  controller · ascending · MING ·  também ·  LIS · =z ·  z · perf  *(init:  nor ·  anymore ·  nada ·  anything ·  neither)*
- `query S`:  a ·  an ·  his ·  they ·  the ·  their ·  he ·  I  *(init:  completely ·  reveals ·  utterly ·  Necessary ·  revealed)*
- `query S_z`: > ·  - · - · " ·     · : · ) ·     *(init: oleans ·  Necessary · Versions ·  reveals ·  teeth)*
- `query R`: eron ·  kind · tas · ,json · /from · uras ·  KIND · ].[  *(init:  simply ·  such · less · ne ·  rather)*
- `query R_z`:  KIND ·  kind · uras · eking ·  live · verter · nt · 're  *(init:  * ·  simply ·  rather ·  _ ·  such)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  have not come across a song that IS tied to⟪ the⟫ series and
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  See map.⏎⏎Life cycle[edit]⏎⏎Based on⟪ the⟫ climate in

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ies!⏎⏎⏎Saturday, November 8,⟦ ⟧  →  ⟪This⟫ blog  (0.93, h14)
- The poor you will always have with you⟦ ...⟧  →  ⟪Thursday⟫,  (0.80, h15)
-  environments Their person- al and social consequences⟦.⟧  →  ⟪Gain⟫ up  (0.71, h15)
- 3, 2013) - News⟦ -⏎⟧  →  ⟪The⟫ Biggest  (0.65, h15)
- WIRE) -- 12/26⟦/⟧  →  ⟪Crow⟫dfunding  (0.89, h14)
-  detected!⏎⏎⏎⏎Oh boy. Its a disaster⟦ ⟧  →  ⟪Arm⟫chair  (0.75, h15)

#### L9 kv7 c99 (head h14) — work 0.032, rate 0.601 | cos(k, init)=0.31, cos(q, init)=0.26, cos(k, q)=+0.32

**Lens reads (trained; init in parentheses):**

- `key S`:  incompetence ·  believable ·  hilarious ·  nostalg ·  trilogy ·  stupidity ·  sexy ·  HUGE  *(init: GridLayout · iendo · editable · dfunding · invoices)*
- `key S_z`:  incarn ·  renegot ·  postpon ·  culpa ·  appart ·  reconnect · .executor ·  nostalg  *(init: Injector · _bid ·  webView · editable · invoices)*
- `key R`:  and ·  this ·  such ·  the ·  being ·  among · hare ·  board  *(init: ogl · Official · ICY · ential ·  diagrams)*
- `key R_z`:  this ·  and ·  the ·  there · Western ·  being ·  among · 版本  *(init:  diagrams · Official · [ii · _xx · ogl)*
- `query S`:  outfile · outfile ·  december ·  virt ·  Suk ·  videog · -sponsored ·  UserProfile  *(init:  worldwide ·  terrifying ·  startling ·  jungle ·  intensely)*
- `query S_z`:  Suk ·  december · ７ ·  multic · Decor ·  COMPUT · станов · _wind  *(init:  explosives ·  Jungle ·  spaceship ·  jungle ·  exploding)*
- `query R`: , · ' ·  and · /m · -m · -specific · /ex · /g  *(init: .New ·  Ches ·  famously · isky ·  Brock)*
- `query R_z`: -m · /m · , · /ex · -c · / · /g · (  *(init: .New ·  Ches · avage · Over · Fantastic)*

**Top keys:**

-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  1st, little Miss Gracen turned ⟪4⟫! I
-  to do is just use the search engine of Pre⟪search⟫.⏎⏎But
-  August 18, 2013, with Disney⟪ Infinity⟫ and the
-  popular (and insightful) work, A Brave New⟪ World⟫, titled
-  article. I definitely do think solar energy and tiny⟪ houses⟫ go well
-  bar or restaurant owner that the risk of illness is⟪ small⟫, can
-  the influence of a Uranus transit. When Uran⟪us⟫ strikes you

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Find a Lawyer⏎⏎More Options⏎⏎Donald⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.97, h14)
-  So far, the weakest book in the⟦ series⟧  →  ery Cross by Diana Gabald⟪on⟫ Online  (0.91, h14)
- 2-3 years;⏎⏎Gynecom⟦ast⟧  →  ⏎⏎types of gynecom⟪ast⟫ia  (0.61, h14)
- ome dynamics and control of prote⟦ost⟧  →  dynamics and control of prote⟪ost⟫asis  (0.95, h14)
- and insightful) work, A Brave New⟦ World⟧  →  ) work, A Brave New⟪ World⟫,  (0.95, h14)
- 18, 2013, with Disney⟦ Infinity⟧  →   2013, with Disney⟪ Infinity⟫ and  (0.96, h14)

#### L9 kv7 c98 (head h14) — work 0.023, rate 0.599 | cos(k, init)=-0.03, cos(q, init)=0.00, cos(k, q)=-0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  incompetence ·  believable ·  HUGE ·  hilarious ·  trilogy ·  sexy ·  ridiculous ·  mediocre  *(init:  UserService ·  Policy · .transport ·  Trie · puty)*
- `key S_z`:  culpa ·  incarn ·  reconnect ·  renegot ·  mediocre ·  kidnapping ·  incompetence ·  cunning  *(init: .responseText · puty · .transport ·  Launcher ·  getPath)*
- `key R`:  and ·  this ·  among ·  the ·  such · hare ·  board ·  instead  *(init: its ·  Its · ptom · Its ·  tailored)*
- `key R_z`:  this ·  and ·  the ·  among ·  there · uropean · Western · 串  *(init: ptom ·  dt ·  tailored · .dt · Homepage)*
- `query S`:  a ·  an ·  his ·  their ·  the ·  A ·  my ·  your  *(init:  Tropical ·  Tun · ('? ·  tropical · Ali)*
- `query S_z`: " · ) · > ·  - ·  = · ] ·  ) · a  *(init:  Tropical ·  Tun ·  tun ·  '*' · Translated)*
- `query R`: eron · /from · (),' · uras · reas · ndl · nde ·  kind  *(init: rowsable · licit ·  Consumer ·  wake ·  Home)*
- `query R_z`: eking · uras · eron · getting ·  KIND · ndl ·  HALF · nde  *(init: licit · .Loader · _demand · demand · /users)*

**Top keys:**

-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  1st, little Miss Gracen turned ⟪4⟫! I
-  to do is just use the search engine of Pre⟪search⟫.⏎⏎But
-  bar or restaurant owner that the risk of illness is⟪ small⟫, can
-  Chuugaku – Go! Go! Here We⟪ Go⟫! Rock
-  August 18, 2013, with Disney⟪ Infinity⟫ and the
-  one, it only emphasizes the importance of knowledgeable and⟪ passionate⟫ fisheries.
-  the influence of a Uranus transit. When Uran⟪us⟫ strikes you

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  researchers from the London School of Hygiene⟦ &⟧  →   from the London School of Hy⟪giene⟫ &  (0.87, h14)
- . Hadoop Common⏎  2⟦.⟧  →   for project: 'Hadoop⟪ Common⟫'⏎  (0.54, h14)
-  going to mourn Donald Sterling's departure from⟦ the⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.67, h14)
- Dharma wheel 1⏎⏎Samatha⟦ (⟧  →  harma wheel 1⏎⏎Sam⟪atha⟫ (  (0.92, h14)
-  -⏎Switch Lights⏎⏎The lights are on⟦⏎⏎⟧  →  3) - News -⏎Switch⟪ Lights⟫⏎⏎  (0.98, h14)
-     So far, the weakest book in⟦ the⟧  →  ery Cross by Diana Gabald⟪on⟫ Online  (0.77, h14)

### L14 kv0

#### L14 kv0 c37 (head h0) — work 0.058, rate 0.480 | cos(k, init)=0.11, cos(q, init)=0.23, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  pioneering ·  freaking ·  invariably ·  understandably ·  rampant ·  portraying ·  supposedly ·  inherently  *(init:  unconventional · British ·  British ·  reasonable · reasonable)*
- `key S_z`:  uncertainties ·  doctrines ·  eliminates ·  eliminating ·  dismissing ·  inconsistencies ·  unrealistic ·  motivations  *(init:  unconventional · ouncy · reasonable · historic ·  unreasonable)*
- `key R`:  &# · \x08 ·  ``( · heets ·  `` ·  ** ·  `' · .channels  *(init: -looking · ness ·  enough · /un ·  yet)*
- `key R_z`: heets · uite · け · tion · sse · .channels · ROKE · lut  *(init: -looking · /un · ness · NESS ·  enough)*
- `query S`:  a ·  an ·  their ·  the ·  your · ’s ·  its ·  our  *(init:  …. ·  becomes ·  becoming ·  being ·  became)*
- `query S_z`: ” ·  a · , · ’ · 's · ) · " ·  with  *(init:  avec ·  BE ·  eine ·  be · .mode)*
- `query R`: reas · upon ·  various · /from ·  certain · rog · ️ · rogen  *(init:  clinically ·  qualitative ·  socially ·  dimensional ·  qual)*
- `query R_z`:  various · /from · reas · upon ·  convers · /of ·  certain · rogen  *(init:  clinically ·  dimensional ·  socially ·  normal ·  realistic)*

**Top keys:**

- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
- ⏎⏎⏎Tourism is an interactive relationship among tourists,⟪ local⟫ businesses,
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  challenging because of the limited accuracy and resolving power of⟪ conventional⟫ methods such
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  be really useful).⏎⏎I come to talk about the⟪ passive⟫ generation of
-  You'll need to convert your energy to use⟪ regular⟫ appliances⏎⏎
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Chapter ¦ Main Page⏎⏎Chapter 5⟦:⟧  →  1⏎⏎Part-Timing at⟪ Evil⟫ Organization  (0.74, h0)
-  AC too.⏎⏎I realized that if⟦ ⟧  →   realized was that, because⟪ regular⟫ homes  (0.60, h0)
- andsons8Haag and Sons,⟦ our⟧  →   Archives: local seafood⏎⏎The⟪ Local⟫ Catch  (0.39, h0)
-  travel, and CPG industries.⏎⏎LinkedIn⟦'s⟧  →  ment For LinkedIn's Endorse⟪ments⟫⏎⏎  (0.54, h0)
-  the minimization of rational discourse is exploited⟦ in⟧  →   is the central means by which⟪ totalitarian⟫ regimes  (0.25, h0)
- 13(3), 520.⏎⏎To⟦ the⟧  →  ichia coli Cluster Evaluation.⟪ Emer⟫g  (0.22, h0)

#### L14 kv0 c126 (head h0) — work 0.050, rate 0.478 | cos(k, init)=0.05, cos(q, init)=0.06, cos(k, q)=-0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  pioneering ·  invariably ·  freaking ·  understandably ·  rampant ·  inherently ·  supposedly ·  portraying  *(init:  thin ·  un ·  fat ·  s ·  tr)*
- `key S_z`:  uncertainties ·  eliminates ·  eliminating ·  doctrines ·  unrealistic ·  dismissing ·  motivations ·  frustrations  *(init:  fat ·  thin ·  un ·  singled ·  able)*
- `key R`:  &# · heets · \x08 ·  ** ·  ``( ·  `` · lut · sse  *(init: yal · ables · yne · ials · ABILITY)*
- `key R_z`: heets · uite · sse · tion · lut · け · ROKE ·  either  *(init: yal · ables · yne · ials · ABILITY)*
- `query S`: outfile ·  Intern ·  mundane ·  Eternal ·  Spear ·  cob ·  solitude ·  Bolton  *(init:  basically ·  seperate ·  supposedly ·  HUGE ·  abound)*
- `query S_z`:  Futures · _office · outfile · UTOR ·  Spart ·  solvent · _SENSOR ·  Intern  *(init:  unidentified ·  motivational ·  dimensional ·  denote · .foundation)*
- `query R`: , · / · - · 's · ’s · -type · . · (  *(init:  waves ·  angles · alse · rand · bytes)*
- `query R_z`: , · / · /m · /s · . · : · -type · -g  *(init:  waves ·  angles · angles · nts · alse)*

**Top keys:**

- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
- ⏎⏎⏎Tourism is an interactive relationship among tourists,⟪ local⟫ businesses,
-  challenging because of the limited accuracy and resolving power of⟪ conventional⟫ methods such
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  be really useful).⏎⏎I come to talk about the⟪ passive⟫ generation of
-  $10⏎Minimum option price⏎⏎How does binary⟪ options⟫ brokers make
- ."⏎(Entertainment One)⏎⏎There is an infectious⟪ reality⟫ that is
-  You'll need to convert your energy to use⟪ regular⟫ appliances⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , travel, and CPG industries.⏎⏎⟦LinkedIn⟧  →  ment For LinkedIn's Endorse⟪ments⟫⏎⏎  (0.64, h0)
- ⏎⏎    And the story continues. ♥⟦Listening⟧  →   Cross by Diana Gabaldon⟪ Online⟫⏎⏎⏎⏎  (0.54, h0)
-  Charlie Riedel (AP)⏎⏎New⟦ research⟧  →  New Research⟪ Links⟫   (0.80, h0)
- . This is a healthy way for your⟦ writing⟧  →   speech and thereby, enhance communication⟪ skills⟫.⏎⏎  (0.12, h0)
- ep! 」⏎⏎I could hear another⟦ voice⟧  →   as if it was ringing right⟪ inside⟫ my  (0.25, h0)
-  that showcase local high school teams. Each⟦ month⟧  →   schedule and score board that showcase⟪ local⟫ high  (0.35, h0)

#### L14 kv0 c125 (head h1) — work 0.027, rate 0.469 | cos(k, init)=0.02, cos(q, init)=-0.00, cos(k, q)=+0.00

**Lens reads (trained; init in parentheses):**

- `key S`:  car ·  am ·  a ·  is ·  tag ·  an · m ·  ad  *(init: bes ·  probe ·  probes ·  proposal ·  epith)*
- `key S_z`: <i · , ·  ad ·   · * · /, · m · (dot  *(init: bes ·  probes ·  probe ·  proph · filled)*
- `key R`: âm · \u200b\n\n ·  &# · ITER · \ufeff · ât ·  fucking · ё  *(init: uche · aland · 式 · rets · %%%)*
- `key R_z`: âm ·  fucking · ITER · atro · ё · ât · \u200b\n\n ·  sheer  *(init: %%% · uche · aland · medical · şt)*
- `query S`: OV · _DOC · ORG · Vol · Org · Arn · Ev · SV  *(init: -g · _g · \tG · reg · arguments)*
- `query S_z`: _DOC · OV · ORG · _Mod · ALLOC · Org · Vol · Jump  *(init: -reg · reg · Gs · _long ·  Battle)*
- `query R`: 1 · in ·  There · ES ·  This · 5 · 3 ·  The  *(init: pc · onde · ate · plate · mant)*
- `query R_z`:  There · ES ·  via ·  from · in · 1 ·  alongside ·  This  *(init: pc · plate ·  Pun · onde ·  PC)*

**Top keys:**

-  and we both had a vision to change the world⟪.⟫ Then we
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
-  response. So you get both. Lucky you.⟪ (⟫edit:
-  of the command sends shivers down their spines⟪.⟫ They ⏎
- Site Menu ▼⏎⏎Crimes Against Tourists⟪⏎⏎⟫Guide No
-  individual children at the end of school-based athletic games⟪.⟫ "The

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , Free Speech, and Other Things People⟦ Don⟧  →  Skip to main content⏎⏎⟪Are⟫ you  (0.24, h1)
- consider Building a Solar-Powered Tiny⟦ House⟧  →   houses go well together, so⟪ don⟫'t  (0.06, h1)
- isu Chuugaku — solarblade @⟦ ⟧  →  ai January 19, ⟪201⟫3  (0.35, h1)
- dhi ("concentration") meditation practices⟦.[⟧  →   effortlessly for hours on end.[⟪1⟫]  (0.59, h1)
-  about sustainable fisheries and farmed seafood,⟦ etc⟧  →   nation’s marine fisheries.” Here⟪ you⟫ can  (0.11, h1)
-  and applies themselves," Jednorowicz⟦ notes⟧  →  ⏎⏎FALL 2014⟪⏎⏎⏎⟫Issue  (0.18, h1)

#### L14 kv0 c127 (head h1) — work 0.025, rate 0.474 | cos(k, init)=-0.03, cos(q, init)=-0.01, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  car ·  ad ·  am ·  tag ·  bee ·  an ·  a · m  *(init:  appropriately · portunity ·  opportunities ·  overcome ·  appropriate)*
- `key S_z`:  ad · <i · , · m ·  Gar ·  car ·   ·  и  *(init: portunity ·  Hose ·  sponge ·  overcome · .setProperty)*
- `key R`: \u200b\n\n · âm · ITER ·  &# · \ufeff · ât ·  fucking · ––  *(init: ть · aland · ourg ·  eyed · uche)*
- `key R_z`: âm · ITER ·  fucking · atro · \u200b\n\n · )=" · ât · î  *(init: ть · %%% ·  eyed · ourg · aland)*
- `query S`:  largely ·  arguably ·  ultimately ·  frankly ·  basically ·  abound ·  mainly ·  purely  *(init: _b · .B · ARG · (B · .G)*
- `query S_z`:  technically ·  personally ·  obviously ·  theoretically ·  virtually ·  potentially ·  frankly ·  absolutely  *(init: ARG · ALLENG · Read · avel ·  ROUT)*
- `query R`:  imp ·  conc ·  bl ·  dis ·  cross ·  setting ·  thr ·  pret  *(init: ate · cope ·  Bride ·  Futures · inden)*
- `query R_z`:  imp ·  conc ·  setting ·  thr ·  cross ·  dis ·  present ·  bl  *(init: ate ·  Bride · cope ·  ga · PAT)*

**Top keys:**

-  and we both had a vision to change the world⟪.⟫ Then we
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- ubim⏎Translated by: Aoitenshi⟪⏎⏎⟫« Prev
-  of the command sends shivers down their spines⟪.⟫ They ⏎
-  response. So you get both. Lucky you.⟪ (⟫edit:
- Site Menu ▼⏎⏎Crimes Against Tourists⟪⏎⏎⟫Guide No
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  appreciate the value of Endorsements is⟦ to⟧  →   value of Endorsements is⟪ to⟫ browse  (0.38, h1)
-  themes for NARUTO, but I⟦ have⟧  →   NARUTO, but I⟪ have⟫ not  (0.21, h1)
-  couple of beginner exercises for in research to⟦ get⟧  →   of gynecomastia⟪ breast⟫ growth  (0.09, h1)
-  countries.⏎⏎Venezuelan President Chavez⟦ is⟧  →  Venezuelan President Chavez⟪ is⟫ clear  (0.16, h1)
- . You call the police.⏎⏎We turn⟦ to⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.20, h1)
- 4with him for over sixteen. They⟦ have⟧  →   has been in the business for⟪ ⟫30  (0.08, h1)

### L14 kv1

#### L14 kv1 c62 (head h3) — work 0.072, rate 0.523 | cos(k, init)=0.11, cos(q, init)=0.26, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  HUGE ·  colourful ·  GDPR ·  blockbuster ·  ppl ·  badass ·  angst ·  prm  *(init:  environments ·  environment ·  circumstances ·  environmental · Environmental)*
- `key S_z`:  wordpress ·  décor ·  GDPR ·  lors ·  “… ·  absl ·  Steven ·  Mohammad  *(init:  environments ·  circumstances · .events ·  environment · _EVENTS)*
- `key R`: \xa0 · \xa0\n · \u200b\n\n ·  &# · \ufeff · &# · \xa0\xa0 ·  "...  *(init: .\n\n · ’.\n\n · *\n\n · .*\n\n · .’\n\n)*
- `key R_z`: \xa0 · \u200b\n\n · \xa0\n · –– · \ufeff ·  ($( ·  "... · &#  *(init: .\n\n · ’.\n\n · .’\n\n · '.\n\n · .*\n\n)*
- `query S`:  largely ·  arguably ·  ultimately ·  frankly ·  abound ·  basically ·  wholly ·  somehow  *(init:  squarely ·  abound ·  largely ·  decidedly ·  understandably)*
- `query S_z`:  technically ·  theoretically ·  absolutely ·  certainly ·  entirely ·  frankly ·  personally ·  virtually  *(init:  mañana ·  mysteries ·  watershed ·  afterward ·  signaled)*
- `query R`:  either ·  pret ·  both ·  conc ·  imp ·  overs ·  imm ·  bl  *(init:  – ·  — · —in · —a · —the)*
- `query R_z`:  conc ·  either ·  pret ·  imp ·  both ·  thr ·  just ·  overs  *(init:  – ·  — · —not · —in · —a)*

**Top keys:**

-  hunters are far more likely to endorse others. There⟪â⟫€™s
- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al
- im⏎Translated by: Aoitenshi⏎⏎⟪«⟫ Prev Chapter
-  The truth is, it was a long time coming⟪ --⟫ his racism
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- This is the start of the US-China trade war⟪ Us⟫ china trade
-  Problem of Crimes Against Tourists⏎⏎This guide addresses⟪ tourist⟫ crime,
-  in their body? ⏎⏎Without a police presence⟪–⟫without an

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  people who invite me to connect on LinkedIn⟦ because⟧  →   likely to endorse others. There⟪â⟫€™  (0.95, h3)
-  equipped for this.⏎⏎It’s terrifying to⟦ think⟧  →   ⏎⏎Without a police presence⟪–⟫without  (0.68, h3)
-  even a slight chance of speech protection would⟦ be⟧  →   the coming days, starting with⟪ ...⏎⏎⟫Does  (0.29, h3)
- ovies⏎⏎⏎⏎In my last blog post I⟦ argued⟧  →   activity and the chance to play⟪⏎⏎⟫566  (0.40, h3)
- -gravitas that has the added irrit⟦ant⟧  →   Doherty is also going⟪ --⟫ score  (0.67, h3)
- , so a few folks were just sitting⟦ around⟧  →   always have with you ... "⟪ --⟫ Matthew  (0.35, h3)

#### L14 kv1 c121 (head h3) — work 0.069, rate 0.542 | cos(k, init)=-0.00, cos(q, init)=0.06, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`:  HUGE ·  ppl ·  badass ·  GDPR ·  blockbuster ·  colourful ·  colorful ·  angst  *(init:  flame · 92 ·  pt ·  rage · jet)*
- `key S_z`: columnName ·  lors ·  columnName ·  Hornets ·  Pillow ·  décor ·  Viktor ·  outfile  *(init:  pronto ·  Wy ·  wy · clr · jet)*
- `key R`: \xa0 · &# ·  &# · \u200b\n\n · \xa0\n · \ufeff ·  "... · ...\n\n  *(init: gether · indsight · ″ · ———————————————— ·  seperate)*
- `key R_z`: \u200b\n\n · \xa0 · &# · –– · \xa0\n ·  &# ·  "... · \ufeff  *(init:  seperate · –and · ———————————————— ·  separate · indsight)*
- `query S`: _DOC · !!!! ·  Videos · Videos · OV · !!!!\n\n · _Password · Js  *(init:  supposedly ·  Ironically ·  ostensibly ·  onslaught ·  hopefully)*
- `query S_z`: _DOC · .Results · Videos · Jump ·  Videos · WORDS · .ReadFile · _FLASH  *(init:  intellig ·  numbering ·  jed ·  keyst ·  Lotus)*
- `query R`:  besides ·  with · 1 ·  from ·  along ·  based ·  and ·  as  *(init: -about · ," · zug · ;" · -how)*
- `query R_z`:  with ·  besides ·  from ·  as ·  including ·  along ·  and ·  for  *(init: -about · ," · -how · ;" · /material)*

**Top keys:**

- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al
- This is the start of the US-China trade war⟪ Us⟫ china trade
-  reactions⏎⏎comments (7)⏎⏎  • Hiya⟪ Claire⟫, I
-  and rosehill. Not to mention players here before⟪ Burke⟫ arrived such
-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  times to research clean water and assist an NG⟪O⟫ working
- ⏎⏎Information on the use of egg whites in cocktail⟪ recipes⟫⏎⏎Raw

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  like "expert" and "guru⟦"⟧  →   likely to endorse others. There⟪â⟫€™  (0.77, h3)
-  police,” are not thinking rationally at⟦ all⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.89, h3)
- , I can’t help but enjoy it⟦ nonetheless⟧  →   @ 6:12 am⟪⏎⏎⏎⟫Track  (0.68, h3)
- Private Actors, Who Can Do Whatever They⟦ Want⟧  →   his loss of "free speech⟪."⏎⏎⏎⟫Yeah  (0.38, h3)
-  about sustainable fisheries and farmed seafood,⟦ etc⟧  →   fisheries and farmed seafood,⟪ etc⟫.⏎⏎  (0.45, h3)
-  that can be sustained effortlessly for hours on⟦ end⟧  →  ⏎Add New Page Talk0⟪⏎⏎⏎⟫Trans  (0.41, h3)

#### L14 kv1 c36 (head h3) — work 0.044, rate 0.548 | cos(k, init)=0.13, cos(q, init)=0.16, cos(k, q)=-0.00

**Lens reads (trained; init in parentheses):**

- `key S`:  🙂\n\n ·  HUGE ·  🙂 ·  “… ·  décor ·  ppl · ….. ·  😉\n\n  *(init:  [\n\n · (h · (use · '\r\n\r\n · (sh)*
- `key S_z`: _cfg · …” ·  IMG ·  JPG ·  outfile · …… ·  🙂\n\n ·  wordpress  *(init:  [\n\n ·  (\n\n · (\n\n · (use ·  [)*
- `key R`: \xa0 · \u200b\n\n · &# ·  &# ·  \u200b\u200b ·  "... · –– · \xa0\n  *(init: )\n\n · ...)\n\n · \n\n · ')\n\n · igure)*
- `key R_z`: –– · \u200b\n\n ·  "... ·  synonyms ·  \u200b\u200b ·  based · _- ·  ($(  *(init: )\n\n · ')\n\n · \n\n · ...)\n\n · **\n\n)*
- `query S`: @\n\n · !!!\n\n ·  !\n\n · ......\n\n · !!\n\n · \u200b\n\n · ('@ ·  )\r\n\r\n  *(init:  highlighting ·  aka ·  spotlight ·  Spotlight ·  highlights)*
- `query S_z`: INTR · ('@ · EXPR · ective ·  Ф · opa · 533 · ERING  *(init:  abbrev ·  pct ·  SOURCE ·  Inline ·  Bridge)*
- `query R`:  respective ·  commencement · likes ·  continuation · ———— ·  商 ·  correction ·  lieu  *(init: \xa0 · ...\n\n · \xa0\n · ...)\n\n · …\n\n)*
- `query R_z`: likes ·  continuation ·  commencement ·  termination · /** · /* ·  correction ·  /**  *(init: ...\n\n · \xa0 · ...)\n\n · …\n\n · \xa0\n)*

**Top keys:**

-  in their body? ⏎⏎Without a police presence⟪–⟫without an
- im⏎Translated by: Aoitenshi⏎⏎⟪«⟫ Prev Chapter
-  Internet. Banners, pop-ups, dubious email⟪ …⟫ all spam
-  The truth is, it was a long time coming⟪ --⟫ his racism
- This is the start of the US-China trade war⟪ Us⟫ china trade
-  hunters are far more likely to endorse others. There⟪â⟫€™s
- . More importantly, understand that managing a data portfolio⟪–⟫muchlike
- oco and Susser have fueled speculation about where growth⟪--⟫both through

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎Culture · List of Topics⏎⏎D⟦harma⟧  →  ⏎Nirvāna⟪ ·⟫ Three  (0.51, h3)
-  advertise the number of contacts they have in⟦ their⟧  →   likely to endorse others. There⟪â⟫€™  (0.89, h3)
-  deprivation⏎Heavy metal toxicity⏎⏎Less Well⟦-known⟧  →  Causes of Schizophrenia⟪ –⟫ well  (0.74, h3)
-  is unwilling to work shall not eat.'⟦ "⟧  →   always have with you ... "⟪ --⟫ Matthew  (0.67, h3)
-  section, I found this adjustable A-⟦Frame⟧  →  ACK TV unit. ($50⟪)⏎⏎⏎⟫   (0.23, h3)
-  businesses, and host governments and communities.⟦1⟧  →   and host governments and communities.⟪1⟫ It  (0.41, h3)

#### L14 kv1 c22 (head h3) — work 0.036, rate 0.621 | cos(k, init)=0.05, cos(q, init)=0.21, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  🙂\n\n ·  HUGE ·  🙂 ·  décor ·  ppl ·  thru ·  carbs ·  outfile  *(init:  Chand · ¹ · —they ·  constrained · .coeff)*
- `key S_z`:  outfile ·  lors ·  décor ·  🙂\n\n ·  INLINE ·  🙂 · ?! · …”  *(init: (coeff · .coeff · —they ·  Chand ·  constrained)*
- `key R`:  the ·  \u200b\u200b ·  some ·  another ·  its ·  such · ’ ·  a  *(init: \n\n\n\n\n\n · \n\n\n\n\n · .\n\n\n ·  \n\n\n · ?\n\n\n)*
- `key R_z`:  such ·  \u200b\u200b ·  the ·  being ·  some · ’ ·  everyone ·  its  *(init: \n\n\n\n\n\n · \n\n\n\n\n · .\n\n\n · ?\n\n\n ·  \n\n\n)*
- `query S`:  cob ·  mist ·  Intern · UTOR ·  frost ·  Cob ·  Eternal ·  suc  *(init:  hut ·  alot ·  resembl ·  bastard ·  chatt)*
- `query S_z`: UTOR ·  sinks ·  数 · _integration ·  suc ·  obten ·  Cob ·  sink  *(init: Mutex ·  chatt · _ARB ·  resembl ·  wart)*
- `query R`: , · - · . · ’s · 's · : · ( · /  *(init: ...\n\n\n · \n\n\n · .\n\n\n ·  \n\n\n · !\n\n\n)*
- `query R_z`: , · - · . · : · / · -m · ’s · /m  *(init: .\n\n\n · \n\n\n ·  \n\n\n · ...\n\n\n · !\n\n\n)*

**Top keys:**

- ., localized vs. multistate clusters). Even⟪ <⟫100%
-  Internet. Banners, pop-ups, dubious email⟪ …⟫ all spam
-  hunters are far more likely to endorse others. There⟪â⟫€™s
-  – Flamin’ Groovies⏎⏎⏎⏎In my last⟪ blog⟫ post I
-  in their body? ⏎⏎Without a police presence⟪–⟫without an
- im⏎Translated by: Aoitenshi⏎⏎⟪«⟫ Prev Chapter
-  of heat-related deaths to continue to grow if we⟪ dont⟫ do something
- . More importantly, understand that managing a data portfolio⟪–⟫muchlike

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  them, but many others are far more⟦ lax⟧  →   likely to endorse others. There⟪â⟫€™  (0.78, h3)
-  to threatening incidents alone, with only our⟦ resource⟧  →   ⏎⏎Without a police presence⟪–⟫without  (0.64, h3)
-  it’s feisty, quick, and⟦ fun⟧  →   @ 6:12 am⟪⏎⏎⏎⟫Track  (0.61, h3)
-  to increase spend for those kids by making⟦ lemon⟧  →   Sixty-seven percent of consum⟪-⟫ ers  (0.20, h3)
-  blunt, whatever you can do to not⟦ fall⟧  →   joys of a Christmas to come⟪?⏎⏎⏎⟫Of  (0.47, h3)
-  we're here, four nits to⟦ pick⟧  →  Kid Taylor is Hall on wheels⟪...⏎⏎⟫It  (0.51, h3)

### L14 kv2

#### L14 kv2 c94 (head h5) — work 0.038, rate 0.476 | cos(k, init)=0.06, cos(q, init)=0.17, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  lofty ·  rampant ·  largely ·  sheer ·  vastly ·  mainstream ·  downright ·  basically  *(init:  accurately ·  swiftly ·  firmly ·  relentlessly ·  severely)*
- `key S_z`:  hardcoded ·  Petty ·  partial ·  maximal ·  lofty · -simple ·  imperfect ·  deeper  *(init: IMPLIED ·  accurately ·  Surely ·  similarly ·  SIMPLE)*
- `key R`:  &# · (er · bies · iland · umpt ·  unab ·  `` · ebin  *(init: mente · ly · ily · ely ·  enough)*
- `key R_z`: (er ·  &# · bies · ebin · ened · iland · umpt ·  unab  *(init: mente · ely · ily · WAYS · руг)*
- `query S`:  largely ·  arguably ·  ultimately ·  abound ·  vastly ·  frankly ·  basically ·  somehow  *(init:  manpower ·  incompetence ·  onslaught ·  endeavors ·  empowerment)*
- `query S_z`:  technically ·  theoretically ·  potentially ·  absolutely ·  ultimately ·  eventually ·  tremendously ·  entirely  *(init: .iteritems ·  INTERRUPTION ·  textbox ·  nosotros ·  NotImplementedError)*
- `query R`:  both ·  either ·  almost ·  conc ·  bl ·  thr ·  pret ·  dis  *(init:  literally ·  basically ·  practically ·  almost ·  greatly)*
- `query R_z`:  almost ·  thr ·  both ·  conc ·  either ·  setting ·  bl ·  unf  *(init:  literally ·  practically ·  basically ·  virtually ·  almost)*

**Top keys:**

-  the article. I definitely do think solar energy and⟪ tiny⟫ houses go
- 4th Birthday!⏎⏎On April 1st,⟪ little⟫ Miss Gr
- Find a Lawyer⏎⏎More Options⏎⏎Donald Sterling,⟪ Free⟫ Speech,
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  shell of the original recipe. But bringing back the⟪ raw⟫ egg,
- atari⏎⏎Would love a comment every so often⟪ <<⟫⏎⏎Sh

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  they have on the environment.⏎⏎Before I⟦ started⟧  →   definitely do think solar energy and⟪ tiny⟫ houses  (0.36, h5)
- To the Editor: Gupta et al.⟦ raise⟧  →   Editor: Gupta et al.⟪ raise⟫ important  (0.65, h5)
- ) lawsuit against the Seattle Seahawks.⏎⏎We⟦ said⟧  →   starting with ...⏎⏎Does This Mean⟪ Free⟫ Speech  (0.24, h5)
-  beginning of a relationship based on common values⟦ and⟧  →   relationship based on common values,⟪ deep⟫ friendship  (0.57, h5)
-  cry, “Defund the police,”⟦ are⟧  →   “Defund the police,”⟪ are⟫ not  (0.15, h5)
-  we can get down to why eggs,⟦ and⟧  →   egg whites in cocktail recipes⏎⏎⟪Raw⟫ eggs  (0.32, h5)

#### L14 kv2 c13 (head h5) — work 0.030, rate 0.540 | cos(k, init)=0.06, cos(q, init)=0.04, cos(k, q)=+0.39

**Lens reads (trained; init in parentheses):**

- `key S`:  Bulk · bulk ·  prm ·  mal ·  Malcolm · Yellow ·  mature ·  yellow  *(init: 250 ·  properties · Rep · Jacob · Concept)*
- `key S_z`: yellow · Yellow · Draft ·  Malcolm ·  Draft ·  Crab · uplic ·  amber  *(init: _conversion · /contact · _depend · .attributes · ADING)*
- `key R`:  &# · &# · `` ·  and ·  `` · â · \x08 · Figure  *(init:  primarily ·  predominantly ·  mainly ·  solely · ically)*
- `key R_z`:  and · Figure ·  &# · â ·  payable · `` · &# · ist  *(init:  primarily ·  predominantly ·  mainly ·  solely ·  exclusively)*
- `query S`: Dup ·  Suk · StartTime · nickname · Ster · _Remove · outfile ·  doubled  *(init:  mathematics ·  extents ·  entirety ·  implications ·  coursework)*
- `query S_z`:  dolore · .Common ·  fullName · achen · intval · TEMP · INCREMENT · _DIM  *(init:  filePath ·  fullName · FullName · .Language ·  EAST)*
- `query R`: , · / · ( · - · /s · 's ·  and · .  *(init:  primarily ·  mainly ·  principally ·  mostly ·  chiefly)*
- `query R_z`: , · / · /s · /m ·  and · /re · ( · :  *(init:  primarily ·  mainly ·  mostly ·  principally ·  specifically)*

**Top keys:**

-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
- —March 2007⏎⏎⏎Escherichia⟪ coli⟫ Cluster Evaluation
-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
- . Finally, it provides a number of measures your⟪ agency⟫ can take
-  Guillermo has been producing high quality products, mainly⟪ chairs⟫ and tables
-  year’s Master of Man, hence the similar title⟪.sm⟫oke⏎⏎
-  primarily in budding ye⟪ast⟫ and 
-  school students.⏎⏎Students who complete the new Canadian Army⟪ Primary⟫ Reserve Co

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you call the police.⏎⏎You’ve been⟦ rear⟧  →   the police.⏎⏎You’ve been⟪ rear⟫-ended  (0.98, h4)
-  are two taps which can fill a tank⟦ individually⟧  →   taps which can fill a tank⟪ individually⟫ in  (0.55, h5)
-  reposted it below.⏎⏎  • So⟦ya⟧  →  S⟪oya⟫ Iso  (0.29, h5)
-  believe I know what people want."⏎⏎War⟦rior⟧  →  /2012 -- Martell⟪ Brothers⟫ Studios  (0.28, h5)
- 2,000 incentive for participating in Co⟦op⟧  →   who complete the new Canadian Army⟪ Primary⟫ Reserve  (0.44, h5)
- 't pick just one. Anything by Kas⟦ie⟧  →   point of view, Kasie⟪ West⟫ because  (0.88, h5)

#### L14 kv2 c100 (head h5) — work 0.028, rate 0.540 | cos(k, init)=-0.01, cos(q, init)=0.28, cos(k, q)=-0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  Turbo ·  Malcolm ·  barracks ·  Mari · scalar ·  sham ·  orchestr ·  Pork  *(init: Wonder · Witness ·  wonders ·  Wonder ·  Witness)*
- `key S_z`:  Milf ·  Malcolm ·  amber · Yellow ·  membr ·  Lahore ·  Mahmoud · Basket  *(init: Wonder ·  wonders · Witness · .getNumber ·  Witness)*
- `key R`:  &# · &# · `` ·  and ·  `` ·  \\$ · â · \x08  *(init: antan · graf · zia · llen · LY)*
- `key R_z`:  and ·  &# · â · Figure · `` · &# ·  \\$ ·  ``  *(init: antan · graf · zia · llen · ław)*
- `query S`:  a ·  A ·  the · ) ·  an · ”) · ] · ;)  *(init:  HUGE ·  horrific ·  Typical · ™ ·  Possible)*
- `query S_z`: ) · , · ' · ” · " ·  • · ’ · a  *(init:  Scientific ·  original · ™ · original ·  EMPTY)*
- `query R`: reas · upon · /from ·  the ·  convers · rogen ·  optionally · ️  *(init:  Big ·  ..."\n\n ·  Fresh ·  Seven · oooooooo)*
- `query R_z`: /from ·  convers · reas · rogen · upon · /of ·  optionally · tems  *(init:  Big ·  ultra ·  determin ·  Whole ·  ..."\n\n)*

**Top keys:**

-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
- ⏎⏎⏎Highlight and copy the desired format.⏎⏎EID⟪ Johnson⟫ JR.
- . Finally, it provides a number of measures your⟪ agency⟫ can take
-  Guillermo has been producing high quality products, mainly⟪ chairs⟫ and tables
- 's what I know. Everyone is living together at⟪ Fraser⟫'s Ridge
-  the free encyclopedia⏎  (Redirected from⟪ Luna⟫ moth)⏎
-  year’s Master of Man, hence the similar title⟪.sm⟫oke⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ell Brothers Studios to distribute their video content⟦.⏎⏎⟧  →  Crowdfunding Project to Make⟪ Better⟫ Youtube  (0.18, h5)
-  social consequences. CHAPTER 20 EMOTION⟦ ⟧  →  . CHAPTER 20 EMOTION⟪ ⟫529  (0.45, h5)
-  Melissa ♥ Dog Lover ♥ Martin⏎   ⟦ ⟧  →   • Tatiana⏎    ⟪201⟫9  (0.28, h5)
- LAN IP Address" –  Matt Jun⟦ ⟧  →   Address" –  Matt Jun⟪ ⟫4  (0.86, h5)
-  here, four nits to pick:⏎⏎⟦ ⟧  →  Wednesday⟪,⟫ August  (0.16, h5)
- . –  chrisaycock Jan⟦ ⟧  →    chrisaycock Jan⟪ ⟫15  (0.94, h5)

#### L14 kv2 c77 (head h5) — work 0.024, rate 0.475 | cos(k, init)=0.37, cos(q, init)=0.20, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  largely ·  rampant ·  sheer ·  vastly ·  downright ·  mainstream ·  lofty ·  squarely  *(init: High · high ·  High ·  high · Low)*
- `key S_z`:  Petty ·  hardcoded ·  lofty ·  bigot ·  petty ·  tiny ·  deeper ·  lighten  *(init: high · High · .High · .high ·  High)*
- `key R`:  &# ·  unab · umpt ·  `` · iland · &# · HIR · (er  *(init: ening · (er · ened · -hearted · /high)*
- `key R_z`:  &# · (er ·  unab · ebin · umpt · ened · prix · bies  *(init: (er · ening · /small · ened · -hearted)*
- `query S`: Gr · @\n\n · Golden · Fl · Dyn · \u200b\n\n · ♪\n\n · Activ  *(init:  freaking ·  downright ·  basically ·  abound ·  looming)*
- `query S_z`: EXPR · POL · opa · Dyn · Hom · Activ · amon · @[  *(init: 稍 ·  whatever ·  above ·  Typical ·  masih)*
- `query R`:  multitude ·  respective ·  ensuing · verts ·  Readonly ·  prediction ·  entirety ·  resultant  *(init:  Small ·  Large ·  small ·  Big ·  Petty)*
- `query R_z`:  Readonly ·  continuation ·  multitude ·  prediction ·  termination · verts ·  respective ·  violation  *(init:  Small ·  Large ·  small ·  Big ·  Petty)*

**Top keys:**

-  the article. I definitely do think solar energy and⟪ tiny⟫ houses go
- 4th Birthday!⏎⏎On April 1st,⟪ little⟫ Miss Gr
- Find a Lawyer⏎⏎More Options⏎⏎Donald Sterling,⟪ Free⟫ Speech,
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
- 2 0 1 4 Each location features⟪ a⟫ schedule and
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  shell of the original recipe. But bringing back the⟪ raw⟫ egg,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  are on⏎⏎What's Happening⏎⏎⟦The⟧  →  The⟪ Biggest⟫ Stories  (0.92, h5)
-  Lawyer⏎⏎More Options⏎⏎Donald Sterling,⟦ Free⟧  →  More Options⏎⏎Donald Sterling,⟪ Free⟫ Speech  (0.50, h5)
-  you!⏎⏎So You Think You Want A⟦ Solar⟧  →   It turns out that this solar⟪ tiny⟫ house  (0.76, h5)
- 0 1 4 Each location features⟦ a⟧  →  1 4 Each location features⟪ a⟫ schedule  (0.63, h5)
-  Their person- al and social consequences.⟦ CHAPTER⟧  →  10⏎Minimum option price⏎⏎⟪How⟫ does  (0.55, h5)
-  is pleased to announce the launch of their⟦ ⟧  →  Crowdfunding Project to Make⟪ Better⟫ Youtube  (0.54, h5)

### L14 kv3

#### L14 kv3 c121 (head h6) — work 0.059, rate 0.499 | cos(k, init)=0.06, cos(q, init)=0.02, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  pervasive ·  soup ·  swarm ·  ticking ·  blockbuster ·  Rosa ·  stew ·  spraying  *(init:  Mental · _VIRTUAL ·  Licensing · PX ·  Ninth)*
- `key S_z`:  Rosa ·  Mast ·  mast · >{{ ·  sweeps ·  soup · (hdr ·  overd  *(init: edBy · IDEO ·  Licensing ·  Mental ·  Institutes)*
- `key R`:  &# · \x08 ·  `` ·  \\$ · \\_ · &# ·  ``( ·  erectile  *(init: enticate · bind · lopedia · iliary · usan)*
- `key R_z`:  &# · \x08 ·  \\$ ·  ($( ·  `` · \\_ ·  ’ · ––  *(init: bind · enticate · lopedia · _Controller · ersen)*
- `query S`:  largely ·  arguably ·  frankly ·  abound ·  wholly ·  ultimately ·  vastly ·  solely  *(init:  animals ·  monsters ·  camera ·  music ·  movie)*
- `query S_z`:  frankly ·  technically ·  ironically ·  palate ·  weaving ·  weave ·  patience ·  solely  *(init:  Music ·  Characters ·  cameras ·  cards ·  Cards)*
- `query R`:  either ·  imp ·  overs ·  both ·  almost ·  thr ·  conc ·  dis  *(init: ett ·  audition · abilit · aina · anten)*
- `query R_z`:  either ·  imp ·  overs ·  setting ·  thr ·  almost ·  conc ·  dis  *(init:  receptive · guid · ynthesis ·  onload · SEE)*

**Top keys:**

- . Finally, it provides a number of measures your⟪ agency⟫ can take
-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  Prev Chapter ¦ Main Page⏎⏎Chapter 5:⟪ My⟫ First Sort
- fy everyone if you're going to be a family⟪ restaurant⟫. It
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- SBWIRE) -- 12/26/⟪201⟫2 --
- ery Cross Reviews⏎⏎  • Tatiana⏎   ⟪ ⟫2019

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  cry, “Defund the police,”⟦ are⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.15, h7)
- who’s not even a main character as⟦ more⟧  →  urenai January 19,⟪ ⟫201  (0.17, h6)
-  and sway of simply being an activity?⟦ Whether⟧  →   equate teaching and learning in⟪ HE⟫ to  (0.18, h6)
- To the Editor: Gupta et al.⟦ raise⟧  →  cherichia coli Cluster Evaluation⟪⏎⏎⟫C  (0.20, h6)
-  Public Entities?⏎⏎You know, it's⟦ not⟧  →  . on April 29,⟪ ⟫201  (0.17, h6)
-  items off said skin.⏎⏎I know those⟦ of⟧  →  :00 AM⏎⏎Winter in⟪ Mumbai⟫ is  (0.57, h7)

#### L14 kv3 c91 (head h7) — work 0.045, rate 0.502 | cos(k, init)=0.34, cos(q, init)=0.32, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  pervasive ·  Rosa ·  swarm ·  ticking ·  stew ·  soup ·  blockbuster ·  mast  *(init: ‘s ·  freaking ·  amidst ·  eclectic ·  notoriously)*
- `key S_z`:  Rosa ·  Mast ·  mast · >{{ ·  sweeps ·  Warren · (dom · Poster  *(init:  Rather · ‘s · rather ·  adopt ·  Hass)*
- `key R`:  &# · \x08 ·  \\$ ·  `` · \\_ · &# ·  ``( ·  ($(  *(init: ️ · vinc ·  &# · <strong · \x08)*
- `key R_z`:  &# · \x08 ·  \\$ ·  ($( ·  `` · \\_ · ё ·  erectile  *(init: ️ ·  &# · vinc · \x08 · <strong)*
- `query S`: @\n\n ·         \r\n\r\n · __\n\n ·         \n\n · ()))\n\n ·             \n\n · )}\n\n · ())\n\n  *(init:  freaking ·  badass ·  squarely ·  arguably ·  looming)*
- `query S_z`: opa · EXPR · IMAL · Hom · >@ · }@ · MH · ATIONAL  *(init:  mojo ·  Forbes ·  propio ·  bumper ·  domaine)*
- `query R`:  respective ·  discrete ·  successive · verts ·  rightful ·  persistent ·  resultant ·  consecutive  *(init: \u200c ·  cbd · ?\n\n\n\n · \u200b · <br)*
- `query R_z`:  discrete ·  respective ·  successive ·  continuation ·  sequential ·  consecutive ·  persistent ·  Bal  *(init: \u200c ·  cbd · \u200b · ?\n\n\n\n · <br)*

**Top keys:**

- . Finally, it provides a number of measures your⟪ agency⟫ can take
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  social consequences. CHAPTER 20 EMOTION 529⟪ Binary⟫ options 
-  Prev Chapter ¦ Main Page⏎⏎Chapter 5:⟪ My⟫ First Sort
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- SBWIRE) -- 12/26/⟪201⟫2 --
- fy everyone if you're going to be a family⟪ restaurant⟫. It
-  legal issue and/or a location⏎⏎Find a Lawyer⟪⏎⏎⟫More Options

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  are the implications of making this decision?⏎⏎⟦The⟧  →  . It turns out that this⟪ solar⟫ tiny  (0.18, h7)
- The people who cry, “Defund⟦ the⟧  →  Why “Defund the⟪ Police⟫”  (0.54, h7)
- 04-20 20:21⏎⏎⟦   ⟧  →  Read The Fiery Cross by⟪ Diana⟫ Gab  (0.16, h7)
-  Esq. on April 29,⟦ ⟧  →  . on April 29,⟪ ⟫201  (0.52, h6)
-  is high enough to warrant epidemiologic investigation⟦.⟧  →  520.⏎⏎To the Editor:⟪ Gupta⟫ et  (0.51, h7)
-  sophisticated menus, toys, etc.,"⟦ says⟧  →   plays hard and applies themselves,"⟪ Jed⟫nor  (0.71, h7)

#### L14 kv3 c122 (head h7) — work 0.043, rate 0.507 | cos(k, init)=-0.02, cos(q, init)=0.05, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  soup ·  pervasive ·  Rosa ·  spraying ·  blockbuster ·  stew ·  onstage ·  swarm  *(init: し ·  Shader · ene · Shader · ?\n\n\n)*
- `key S_z`:  Rosa ·  Mast · (dom ·  mast ·  soup · >{{ ·  campo · (hdr  *(init: し · _handler · Shader ·  Shader · oodle)*
- `key R`:  &# · \x08 ·  \\$ ·  `` · \\_ · &# · ?\n\n\n\n ·  ($(  *(init: written · empre · AIN · ennie · reich)*
- `key R_z`:  &# · \x08 ·  \\$ ·  ($( · \\_ ·  ’ ·  `` ·  erectile  *(init: written · AIN · romium · ennie · empre)*
- `query S`: _DOC · Wood ·  Jelly · Arn · Carol ·  Zig ·  Kol · WebView  *(init:  mainly ·  squarely ·  arguably ·  vastly ·  Ironically)*
- `query S_z`: _DOC · AuthService · Rol · _FLASH · ToggleButton · ログ · WebView ·  Lob  *(init: lite ·  Gary ·  sworn ·  amd ·  gibt)*
- `query R`:  besides ·  with ·  and ·  based ·  from · in · 's · bus  *(init: borg ·  [...]\n\n · &# · burg · ...\n)*
- `query R_z`:  besides ·  with ·  and ·  from ·  as ·  based ·  for ·  without  *(init: borg ·  [...]\n\n · burg · &# · ucks)*

**Top keys:**

- . Finally, it provides a number of measures your⟪ agency⟫ can take
-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  Prev Chapter ¦ Main Page⏎⏎Chapter 5:⟪ My⟫ First Sort
-  title.smoke⏎⏎Predator of Flame⏎⏎Laura⟪ a⟫woke to
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- SBWIRE) -- 12/26/⟪201⟫2 --
- fy everyone if you're going to be a family⟪ restaurant⟫. It

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  be sustained effortlessly for hours on end.[⟦1⟧  →  Psychology⟪ Wiki⟫⏎⏎⏎  (0.07, h7)
- consider Building a Solar-Powered Tiny⟦ House⟧  →   definitely do think solar energy and⟪ tiny⟫ houses  (0.20, h7)
- , that we have unveiled the power of⟦ LET⟧  →   that one day, the QB⟪.EX⟫E  (0.52, h7)
-  lovelies!⏎⏎⏎Saturday, November ⟦8⟧  →   lovelies!⏎⏎⏎Saturday,⟪ November⟫   (0.16, h7)
-  are incredibly relevant to how they choose a⟦ restaurant⟧  →   relevant to how they choose a⟪ restaurant⟫ for  (0.70, h6)
-  window on this exciting area of psychopath⟦ology⟧  →   20 EMOTION 529⟪ Binary⟫ options  (0.45, h7)

#### L14 kv3 c14 (head h7) — work 0.030, rate 0.477 | cos(k, init)=0.11, cos(q, init)=0.31, cos(k, q)=-0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  blatantly ·  psychedelic ·  badass ·  Viktor ·  cartel ·  volcanic ·  lesbian ·  fracking  *(init: 940 ·  pursuit ·  Molly ·  Luna · )\n\n\n\n\n\n\n\n)*
- `key S_z`:  volcanic ·  lexer ·  torpedo ·  Podesta ·  Barcl ·  gastric ·  VLAN ·  plywood  *(init:  Osw ·  Rutgers ·  Ebook ·  diplomacy ·  qemu)*
- `key R`: /OR · /oct · estring ·  rumours · уж · =bool · as ·  babe  *(init: -sama · incerely · setCurrent ·  anytime ·  Otherwise)*
- `key R_z`: уж · =bool · estring · /oct · beit · /OR · ifique ·  skip  *(init: incerely · -sama · setCurrent ·  Otherwise ·  anytime)*
- `query S`:  largely ·  arguably ·  abound ·  purely ·  basically ·  frankly ·  potentially ·  ultimately  *(init:  freaking ·  abound ·  arguably ·  somehow ·  looming)*
- `query S_z`:  technically ·  absolutely ·  potentially ·  virtually ·  tame ·  purely ·  totally ·  humble  *(init:  speculative · contained ·  rapport ·  QPixmap ·  onwards)*
- `query R`:  conc ·  non ·  sl ·  pret ·  foreign ·  thr ·  convention ·  cross  *(init:  the · і · ouce · ITA · 【)*
- `query R_z`:  conc ·  non ·  thr ·  sl ·  foreign ·  cross ·  pret ·  convention  *(init:  the · і · ouce · 【 ·  General)*

**Top keys:**

-  • Drill⏎⏎Total Cost: $140⏎⏎C⟪ubby⟫ inspiration⏎⏎
-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This
-  "Tru Society" and their clothing line "⟪Auf⟫stand".
- 20:21⏎⏎    And the story continues.⟪ ♥⟫Listening to
- Luna Moth⏎Male Luna Moth,⟪ Megan⟫ McCarty
-  you? Probably you were under the influence of a⟪ Uran⟫us transit
-  as pulsed-field gel electrophoresis (⟪PF⟫GE)
- . Wampler, PhD⏎In Creole⟪ kap⟫ab 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  was not only efficient but was also effective⟦ in⟧  →   Mexico was the ideal location for⟪ Guill⟫ermo  (0.10, h7)
-  murray to make gyno nipples⟦ fat⟧  →  Gyno nipples fat⟪ inverted⟫⏎⏎  (0.50, h7)
- , if we use time series forecasting methods⟦ to⟧  →   3 timeframes to roughly⟪ gauge⟫ bias  (0.61, h7)
-  Ventus, some sudden pain was brought⟦ to⟧  →   feathers landed on top of Vent⟪us⟫,  (0.32, h7)
-  great, otherwise it looks comical -⟦ and⟧  →   Saturday for instance. Both hosts⟪ Huss⟫ain  (0.44, h7)
-  that I really wanted in a standing desk⟦ is⟧  →   Cost: $140⏎⏎C⟪ubby⟫ inspiration  (0.35, h7)

### L14 kv4

#### L14 kv4 c80 (head h9) — work 0.031, rate 0.623 | cos(k, init)=0.04, cos(q, init)=0.24, cos(k, q)=+0.52

**Lens reads (trained; init in parentheses):**

- `key S`:  heel ·  heavy ·  raw · heavy ·  light ·  herd ·  gray ·  herbal  *(init: ‚ · dna ·  coco · !! · \tand)*
- `key S_z`: _hw ·  Herb · ycop ·  herb · (raw ·  rosa ·  hall · (hw  *(init: ‚ · \tand · dna · ’ · 로)*
- `key R`:  &# ·  ($( ·  â · â ·  ``( ·  (“ ·  ([ · &#  *(init: both ·  both ·  and · resp ·  respectively)*
- `key R_z`:  ($( ·  ([ ·  We · >We ·  (\\ ·  nackt · .We ·  â  *(init:  and · both · and · according ·  aka)*
- `query S`: Kim · Dup ·  lw · Wood ·  nik · Wei · _coll · _water  *(init:  nasty ·  nerd ·  nano ·  badass · -lite)*
- `query S_z`: _water · _lab · $sql · _sk · _SC · ログ ·  lw · /ws  *(init: nano ·  targ ·  nano ·  nan · young)*
- `query R`: 's ·  alone · ’s · -based · ucker ·  based ·  and ·  of  *(init:  and · age · and · acia · olie)*
- `query R_z`:  alone · 's ·  of ·  and · ’s · -based ·  based ·  made  *(init:  and · age · and ·  compared ·  ($)*

**Top keys:**

-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  done.⏎⏎⏎If we equate teaching and learning in⟪ HE⟫ to a
- .⏎Words appear on the screen.⏎⏎‘Combatant⟪ No⟫. 
-  title.smoke⏎⏎Predator of Flame⏎⏎Laura⟪ a⟫woke to
-  ▼⏎⏎Crimes Against Tourists⏎⏎Guide⟪ No⟫.26
-  blocker interference detected!⏎⏎⏎⏎Oh boy. Its a disaster⟪ ⟫6 games
-  this article as:"Communication and Individual Perception," in⟪ The⟫ Business Professor
-  is Kinng with an Irish jig.⏎⏎Instantly⟪ An⟫u Malik

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  centralized role. "The menu has def⟦nit⟧  →  . "The menu has def⟪nit⟫ely  (0.87, h9)
-  the 1037 APPLYING JAVA Page⟦ ⟧  →  1037 APPLYING JAVA Page⟪ ⟫106  (0.98, h9)
-  main search engines. Google controls more than⟦ ⟧  →   engines. Google controls more than⟪ ⟫77  (1.00, h9)
- . Trump's trade war began in January⟦ ⟧  →  's trade war began in January⟪ ⟫201  (0.92, h9)
- ler’s dictatorship,” he said, “⟦d⟧  →   dictatorship,” he said, “⟪d⟫iffer  (0.99, h9)
-  sell the remaining rice in order to gain⟦ ⟧  →   remaining rice in order to gain⟪ ⟫20  (0.94, h9)

#### L14 kv4 c54 (head h9) — work 0.027, rate 0.581 | cos(k, init)=0.08, cos(q, init)=0.26, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  herd ·  herbal ·  heel ·  exotic ·  raw ·  Myanmar ·  Herbal ·  heavy  *(init: 210 · 205 · ī · ré · 112)*
- `key S_z`:  Mechanical ·  Herb ·  Myanmar · ycop ·  Analog ·  mechanical ·  Weber ·  Human  *(init: ovic · itable · ivable · 205 · uel)*
- `key R`:  ($( ·  &# · \u200b\n\n ·  \\$ ·  â · â ·  (“ ·  ................................  *(init: 000 · 00 · goog ·  existence · kers)*
- `key R_z`:  ($( ·  (“ ·  (+ · â ·  We ·  â ·  (> · oretical  *(init: 000 · 00 · goog ·  antigen · ooo)*
- `query S`:  exotic ·  mythical ·  authentic ·  famous ·  intrinsic · /the · -The ·  comparable  *(init: ī · ël · ı ·  ki · è)*
- `query S_z`: organic · enticator · etical · Extreme ·  Derived · original ·  comparable ·  origin  *(init: ić · hoe · pio · mue ·  bom)*
- `query R`:  respective ·  occurrence ·  contribution ·  permanent ·  tiny · verts · /all ·  discrete  *(init:  thousand ·  hundred ·  million · 000 · 500)*
- `query R_z`:  occurrence · /all ·  respective ·  contribution ·  continuation ·  discrete ·  permanent ·  defence  *(init:  thousand ·  hundred ·  million · 000 ·  eighty)*

**Top keys:**

-  done.⏎⏎⏎If we equate teaching and learning in⟪ HE⟫ to a
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
- , 2015 Portland, OR⏎⏎Center for⟪ Problem⟫-Orient
- 2014⏎⏎⏎Issue link:⏎⏎Contents of this Issue⟪⏎⏎⏎⟫Page 
-  legal issue and/or a location⏎⏎Find a Lawyer⟪⏎⏎⟫More Options
-  article as:"Communication and Individual Perception," in The⟪ Business⟫ Professor,
-  The truth is that the nature of the threat from⟪ cyber⟫-crim

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  onto trees. These types are classified as⟦ ep⟧  →  . These types are classified as⟪ ep⟫iphy  (0.87, h9)
-  remarkable acuteness, he described the⟦ Nazi⟧  →  uteness, he described the⟪ Nazi⟫ tyranny  (0.70, h9)
-  below courtesy of Ben Root from the awesome⟦ Home⟧  →   of Ben Root from the awesome⟪ Home⟫ Power  (0.98, h9)
-  US has already supported three coups d⟦'⟧  →   already supported three coups d⟪'⟫etat  (0.89, h9)
-  office furniture section, I found this adjustable⟦ A⟧  →   section, I found this adjustable⟪ A⟫-  (0.89, h9)
- 6,500). Nowhere does the⟦ National⟧  →  500). Nowhere does the⟪ National⟫ Safety  (0.91, h9)

#### L14 kv4 c3 (head h9) — work 0.023, rate 0.609 | cos(k, init)=0.19, cos(q, init)=0.34, cos(k, q)=-0.20

**Lens reads (trained; init in parentheses):**

- `key S`:  heel ·  raw ·  crunchy ·  heavy ·  pervasive ·  queer ·  diesel ·  herbal  *(init: “Our · Her · ；\n · 112 · (hw)*
- `key S_z`:  Herb · _hw · (raw ·  elem · ycop ·  tcp ·  rosa · Legal  *(init: _hw · “Our · ”\n · (hw · iamo)*
- `key R`:  &# ·  ``( ·  ($( · &# ·  â · â ·  We · >We  *(init:  own ·  Another · other · /her · -other)*
- `key R_z`:  We ·  ($( · —we · >We ·  ``( · â ·  â ·  &#  *(init:  own · /her ·  Another · (other · Another)*
- `query S`:  somehow ·  basically ·  mostly ·  largely ·  mainly ·  supposedly ·  abound ·  Mostly  *(init:  somehow ·  kinda ·  basically ·  purely ·  mainly)*
- `query S_z`: which ·  now ·  which ·  Somehow ·  somehow ·  only ·  Whoever ·  whoever  *(init:  please ·  noe · (us · please ·  noi)*
- `query R`:  the ·  a ·  their ·  those ·  an ·  some ·  either ·  both  *(init:  our ·  their ·  the ·  another ·  Our)*
- `query R_z`:  the ·  a ·  their ·  some ·  those ·  an ·  either ·  both  *(init:  our ·  their ·  Our ·  the ·  another)*

**Top keys:**

-  done.⏎⏎⏎If we equate teaching and learning in⟪ HE⟫ to a
-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
- .⏎Words appear on the screen.⏎⏎‘Combatant⟪ No⟫. 
- . Finally, it provides a number of measures your⟪ agency⟫ can take
- This is the start of the US-China trade war⟪ Us⟫ china trade
-  The truth is that the nature of the threat from⟪ cyber⟫-crim
- ⏎⏎Cite This Article⏎⏎⏎Highlight and copy the⟪ desired⟫ format.⏎⏎
-  inspiration⏎⏎One feature that I really wanted in a⟪ standing⟫ desk is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  are easy enough to live with.⏎⏎⏎Much⟦ of⟧  →   reality that is not accidental in⟪ “⟫Gab  (0.60, h9)
-  and exhausted. View at the web as⟦ probably⟧  →   so exhausted and you donor have⟪ the⟫ means  (0.16, h9)
-  house would come together, I found out⟦ that⟧  →   article. I definitely do think⟪ solar⟫ energy  (0.27, h8)
- andsons4with him for over sixteen⟦.⟧  →   in Oak Island, NC.⟪ John⟫ Ha  (0.34, h8)
-  values, deep friendship and mutual respect.⏎⏎⏎⟦ ⟧  →   deep friendship and mutual respect.⏎⏎⏎⟪ ⟫ •  (0.36, h8)
-  and below-average depression. To specify which⟦ of⟧  →   HIGHER FUNCTIONS A study⟪ binary⟫options  (0.14, h8)

#### L14 kv4 c11 (head h8) — work 0.020, rate 0.482 | cos(k, init)=0.29, cos(q, init)=0.06, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`:  freaking ·  squarely ·  looming ·  blatantly ·  mainstream ·  pervasive ·  arguably ·  burgeoning  *(init:  Bristol ·  Saddam ·  Spielberg ·  Chattanooga ·  bikini)*
- `key S_z`:  nutritional ·  spinal ·  biblical ·  sporting ·  selfish ·  publicly ·  magically ·  psychotic  *(init:  Toshiba ·  Chattanooga ·  Spielberg ·  Cobra ·  Tunisia)*
- `key R`:  &# ·  some ·  the ·  their ·  our ·  several · \u200b\n\n ·  an  *(init:  vars · MD · ble · ´s · ville)*
- `key R_z`:  some ·  the ·  their ·  our ·  several ·  any ·  an ·  a  *(init:  vars · MD · ´s · beth · ble)*
- `query S`:  largely ·  arguably ·  frankly ·  ultimately ·  vastly ·  wholly ·  abound ·  purely  *(init:  freaking ·  hopefully ·  badass ·  somehow ·  HUGE)*
- `query S_z`:  technically ·  virtually ·  mandate ·  theoretically ·  patience ·  frankly ·  potentially ·  absolutely  *(init:  comedian ·  redux ·  gaan ·  underrated ·  renegot)*
- `query R`:  pret ·  conc ·  bl ·  imp ·  thr ·  unf ·  convention ·  setting  *(init:  the ·  these · imu ·  another · ————————)*
- `query R_z`:  conc ·  pret ·  thr ·  setting ·  imp ·  bl ·  unf ·  first  *(init:  the · imu ·  Baby ·  each · ######)*

**Top keys:**

-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  each section of the article. I definitely do think⟪ solar⟫ energy and
-  separate analyses and responses. These problems, which are⟪ beyond⟫ the scope
-  to build a team that is meant for vintage-era⟪ hockey⟫. What
- ⏎⏎We are finally doing something evil-like.⏎⏎⏎It⟪ is⟫ morning.⏎
- . Also it would be very silly. However,⟪ in⟫ order to
-  The truth is, it was a long time coming⟪ --⟫ his racism
-  is Hall on wheels...⏎⏎It's almost as if⟪ Taylor⟫ Hall is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  features a schedule and score board that showcase⟦ local⟧  →   schedule and score board that showcase⟪ local⟫ high  (0.72, h8)
-  the efficacy of such vac- cines⟦ have⟧  →   have suggested the feasibility of an⟪ Binary⟫ trading  (0.16, h8)
-  of dollars extra so that their children can⟦ take⟧  →   Catholic school boards to provide basic⟪ military⟫ training  (0.33, h8)
- To the Editor: Gupta et al.⟦ raise⟧  →   Editor: Gupta et al.⟪ raise⟫ important  (0.56, h8)
-  to this though fits Rock so well because⟦ it⟧  →   though fits Rock so well because⟪ it⟫’s  (0.13, h8)
- It's rare that one week brings so⟦ much⟧  →   the recent past.⏎⏎So much⟪ financial⟫ news  (0.71, h8)

### L14 kv5

#### L14 kv5 c14 (head h11) — work 0.042, rate 0.459 | cos(k, init)=0.06, cos(q, init)=0.19, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  abound ·  derp ·  kinda ·  freaking ·  goofy ·  looming ·  blatantly ·  angst  *(init:  linguistic ·  pioneering ·  Magnetic ·  Messaging ·  councillors)*
- `key S_z`: grunt ·  trg ·  sticky ·  spoof · sticky ·  imb ·  stip ·  disg  *(init:  Wiring ·  Dietary ·  linguistic ·  QPixmap ·  Sonia)*
- `key R`:  &# · &# · `` · \x1f ·  `` · \x08 · \u200b\n\n ·  ``(  *(init:  `_ ·  sensation · croll · uai · elon)*
- `key R_z`:  &# · \x1f · &# · ément · \x08 · <!-- · `` ·  ``  *(init:  sensation ·  smack ·  `_ · uai · croll)*
- `query S`:  largely ·  arguably ·  abound ·  frankly ·  vastly ·  ultimately ·  wholly ·  basically  *(init:  largely ·  wholly ·  decidedly ·  overarching ·  sadly)*
- `query S_z`:  technically ·  potentially ·  weave ·  patience ·  tame ·  frankly ·  ironically ·  weaving  *(init:  Youth · overall · repid ·  youth ·  independently)*
- `query R`:  bl ·  setting ·  pret ·  thr ·  conc ·  dis ·  convention ·  sl  *(init:  Cbd ·  nominated · ș · iminal · BJECT)*
- `query R_z`:  setting ·  thr ·  conc ·  bl ·  sl ·  dis ·  imp ·  convention  *(init:  Cbd ·  nominated · ș · .Many · BJECT)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  and we both had a vision to change the world⟪.⟫ Then we
- im⏎Translated by: Aoitenshi⏎⏎⟪«⟫ Prev Chapter
-  of the blue that surprised, shocked or stunned you⟪?⟫ Probably you
-  roar⏎A few black feathers landed on top of⟪ Vent⟫us,
-  continue the series on game writing on Wednesday, yet⟪ Chuck⟫ Wendig
-  2008⏎⏎Kid Taylor is Hall on wheels⟪...⏎⏎⟫It's
-  wiki⏎Add New Page⏎⏎Ad blocker interference detected⟪!⏎⏎⏎⏎⟫Oh boy

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  cry, “Defund the police,”⟦ are⟧  →  Heard⏎⏎You hear someone⟪ pr⟫ying  (0.28, h11)
-  to have fallen behind the curve. Blake⟦ De⟧  →  What's wrong with the Dodgers⟪?⏎⏎⟫After  (0.69, h10)
-  a little bit about their practices and story⟦ and⟧  →   amount of time. I called⟪ Ha⟫ag  (0.20, h11)
-  inspiring others and it helps that they've⟦ known⟧  →   imagination. Tru Def and⟪ Trev⟫oy  (0.15, h11)
-  University of Bern, in a statement.⟦ So⟧  →   to continue to grow if we⟪ dont⟫ do  (0.66, h11)
-  which made headlines in 2018.⟦ This⟧  →  Cyber Security - De-b⟪rief⟫ of  (0.45, h11)

#### L14 kv5 c122 (head h11) — work 0.033, rate 0.586 | cos(k, init)=-0.01, cos(q, init)=-0.03, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  pervasive ·  overt ·  amidst ·  abound ·  oft ·  opting ·  keen ·  impending  *(init:  Sé · 195 · OLUM · 'A ·  Fé)*
- `key S_z`:  clam ·  Fal ·  imap ·  ante ·  suc ·  defe ·  nb ·  imb  *(init:  '=' · ('../../ ·  '../../ ·  Mens · MEM)*
- `key R`:  &# ·  Cbd ·  `` · \\_ ·  â ·  \\$ · ?\n\n\n\n ·  \\<  *(init: s · isan · e · IAL · ohn)*
- `key R_z`:  &# ·  Cbd ·  â · \\_ · \n  \n ·  ([ ·  ’ ·  -  *(init: isan · IAL · MM · ohn ·  wur)*
- `query S`: !!!! ·  Yup ·  wasn · Well ·  workshop ·  Well · Anyway ·  ppl  *(init: """\r\n\r\n · ')\r\n\r\n · ()))\n\n · ")\r\n\r\n · '))\n\n\n)*
- `query S_z`: .Results ·  trabajo · roup · ToggleButton · .validator · obble · shell · _processors  *(init: Sign · .sm · Games · _dev · \tdelete)*
- `query R`:  with ·  the ·  besides ·  without ·  from ·  against ·  a ·  at  *(init: yal · share · ARA · olie ·  anon)*
- `query R_z`:  with ·  without ·  at ·  besides ·  from ·  against ·  that ·  across  *(init: .proto · share · yal · lv · lose)*

**Top keys:**

-  US-China trade war Us china trade war start.⏎⏎⟪Us⟫ china trade
-  "Tru Society" and their clothing line "⟪Auf⟫stand".
- ynecomastia breast growth⏎⏎Physiologic⟪ g⟫ynecom
-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  year’s Master of Man, hence the similar title⟪.sm⟫oke⏎⏎
-  amount of data(All subfolders) from one⟪ imap⟫ server to
-  of visitors in return for attracting your attention vaguely (⟪ok⟫, if
- —March 2007⏎⏎⏎Escherichia⟪ coli⟫ Cluster Evaluation

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  being for weeks.⏎⏎A couple of beginner⟦ exercises⟧  →   chestbreast.⏎⏎You should⟪ g⟫yn  (0.30, h11)
-  • Component/s: None⏎    •⟦ Labels⟧  →  9⏎⏎DFS Scalability:⟪ nam⟫en  (0.35, h11)
- , after the Dutch government gave.A brief⟦ guide⟧  →   Us china trade war start.⏎⏎⟪Us⟫ china  (0.36, h11)
- . In the northeastern United States around New⟦ Jersey⟧  →   making it one of the largest⟪ mo⟫ths  (0.25, h11)
- , Manitoba, and Ontario, told reporters⟦,⟧  →  ,000 incentive for participating in⟪ Co⟫op  (0.35, h11)
-  that's the days I took clomid⟦ :)⟧  →   (if I make Sense)⟪ lol⟫⏎⏎  (0.48, h11)

#### L14 kv5 c80 (head h11) — work 0.028, rate 0.607 | cos(k, init)=0.12, cos(q, init)=0.29, cos(k, q)=-0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  dazz ·  bolster ·  deflect ·  cf ·  nex ·  afflict ·  infused ·  upto  *(init:  Al · Al ·  Ad · En ·  En)*
- `key S_z`:  accr ·  nex ·  cf ·  prepaid ·  abducted ·  succ ·  enrol ·  furn  *(init:  א · א ·  ا ·  Ad ·  Ange)*
- `key R`: ...\n\n\n ·  `` ·  &# · &nbsp · ...</ · <strong · ...\n\n · ...\n  *(init: ponential · istrator · /dis ·  sorts · /ex)*
- `key R_z`: ...\n\n\n ·  `` · ...</ · <strong · ......\n\n ·  entirety ·  sensitive · \\u  *(init: /ex · ponential ·  Abe · planation · uator)*
- `query S`:  basically ·  possibly ·  mainly ·  those ·  sometimes ·  mostly ·  whose ·  their  *(init:  freaking ·  looming ·  purely ·  abound ·  petty)*
- `query S_z`:  that ·  with ·  their ·  above ·  semua · ” ·  those ·  means  *(init:  sui ·  pouvoir ·  socio · dbus ·  spinal)*
- `query R`:  the ·  a ·  certain ·  those ·  any ·  both ·  various ·  some  *(init: ++++++++ · ponent · structors ·  optical · ajaran)*
- `query R_z`:  the ·  a ·  certain ·  various ·  any ·  those ·  both ·  some  *(init: ++++++++ · ****\n · ponent ·  optical ·  industrial)*

**Top keys:**

-  make money attentional dysfunctions predict social deficits in⟪ opt⟫i ons
-  "Tru Society" and their clothing line "⟪Auf⟫stand".
-  cost of 15 kgs. of sugar is⟪ Rs⟫. 
-  copy the desired format.⏎⏎EID Johnson JR.⟪ Es⟫cherich
-  of heat-related deaths to continue to grow if we⟪ dont⟫ do something
- ADOOP-1269⏎⏎DFS Scalability:⟪ nam⟫enode
- fluence of direction for 3 timeframes to roughly⟪ gauge⟫ bias of
- . Wampler, PhD⏎In Creole⟪ kap⟫ab 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  such volume through blockchain technology.⏎⏎To see⟦,⟧  →  wood.⏎⏎⏎2. What is⟪ Pre⟫search  (0.38, h11)
-  are limited, here is the sample workflow⟦ for⟧  →   other open source alternatives, like⟪ im⟫aps  (0.42, h11)
-  other program, the last thing you take⟦ is⟧  →   chestbreast.⏎⏎You should⟪ g⟫yn  (0.18, h11)
-  has been on rampage with his music career⟦.⟧  →   achieve great heights beyond imagination.⟪ Tr⟫u  (0.22, h11)
-  1860 seconds.⏎⏎      My proposal⟦ is⟧  →  9⏎⏎DFS Scalability:⟪ nam⟫en  (0.37, h11)
-  into thinking its low on oestrogen⟦.⟧  →   identical manner.⏎    Just like⟪ Cl⟫omid  (0.19, h11)

#### L14 kv5 c58 (head h11) — work 0.028, rate 0.471 | cos(k, init)=0.18, cos(q, init)=0.12, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`:  abound ·  derp ·  angst ·  blatantly ·  goofy ·  kinda ·  thrive ·  freaking  *(init: Ba · .BigInteger ·  Av ·  Ba · _PY)*
- `key S_z`:  trg ·  spoof ·  derp ·  shim · grunt ·  sticky · sticky ·  inkl  *(init: .BigInteger ·  Baum ·  Astro · YELLOW ·  FAA)*
- `key R`:  &# · &# · \x1f · `` · \x08 · \u200b\n\n ·  `` · <!--  *(init: beth · ovo · town ·  Erect · etes)*
- `key R_z`:  &# · \x1f · &# · <!-- · \x08 · \u200b\n\n ·   \n  \n · ``  *(init: beth · ')-> · ovo · aviours ·  Erect)*
- `query S`: !!\n\n ·  🙂\n\n · !!!\n\n ·  😉\n\n ·  !\n\n · Cro · ♪\n\n · @\n\n  *(init:  freaking ·  hopefully ·  supposedly ·  understandably ·  unfortunately)*
- `query S_z`: Orig · IMP · INTR · Addr · Dyn · Hom · @interface · POP  *(init: connecting ·  interviewing ·  interviewed ·  giveaways ·  disrespectful)*
- `query R`: rollback · well · landing ·  bestselling · multiline · orb ·  Talks ·  Success  *(init: abe · 【 · ———— ·  both · ather)*
- `query R_z`: landing ·  Success ·  bestselling ·  Talks · multiline · orb · rollback ·  Raises  *(init: 【 · abe · ———— · imu ·  both)*

**Top keys:**

-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  roar⏎A few black feathers landed on top of⟪ Vent⟫us,
-  continue the series on game writing on Wednesday, yet⟪ Chuck⟫ Wendig
- im⏎Translated by: Aoitenshi⏎⏎⟪«⟫ Prev Chapter
-  2008⏎⏎Kid Taylor is Hall on wheels⟪...⏎⏎⟫It's
-  of the blue that surprised, shocked or stunned you⟪?⟫ Probably you
-  wiki⏎Add New Page⏎⏎Ad blocker interference detected⟪!⏎⏎⏎⏎⟫Oh boy

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  person they look up to". ⏎⏎⟦Tr⟧  →   great heights beyond imagination. Tr⟪u⟫ Def  (0.74, h11)
-  sustainable fisheries and farmed seafood, etc⟦.⏎⏎⟧  →   seafood⏎⏎The Local Catch:⟪ Ha⟫ag  (0.40, h11)
- ,” are not thinking rationally at all⟦.⟧  →  The people who cry, “⟪Def⟫und  (0.29, h11)
-  difference between being kid tolerant and kid friendly⟦."⟧  →   plays hard and applies themselves,"⟪ Jed⟫nor  (0.53, h11)
-  the materials that you need.⏎⏎House Ren⟦ovation⟧  →  Home Renovation⟪ Ideas⟫ –  (0.18, h11)
-  · List of Topics⏎⏎Dharma wheel⟦ ⟧  →  pages on⏎this wiki⏎⟪Add⟫ New  (0.23, h11)

### L14 kv6

#### L14 kv6 c123 (head h12) — work 0.054, rate 0.468 | cos(k, init)=0.03, cos(q, init)=0.08, cos(k, q)=-0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  cornerstone ·  workflow ·  artifact ·  centerpiece ·  onstage ·  spreadsheet ·  publication ·  masterpiece  *(init: ,D · gc · 740 ·  Shorts · 560)*
- `key S_z`:  waypoint · (fixture · _trial ·  Colony ·  colony ·  tournament ·  UserProfile · particle  *(init:  Shorts · loid · loop · .feed · nod)*
- `key R`: less · (s · -wise · able · mates · z · wise · mate  *(init: portun · ary · refs · walk · ed)*
- `key R_z`: -wise · less · (s · mates · able · z · wise · mate  *(init: walk · refs · edb · dir · portun)*
- `query S`: :'+ · \tO · Th · Fl · ()))\n\n · :"+ · """\r\n\r\n · Com  *(init: ()))\n\n · ."""\n · ín · ')}\n · ()))\r\n)*
- `query S_z`: iw · import · den · Sub · \tO · :'+ · _PRE · Por  *(init:  ц ·  xi · lands · Dept · LBL)*
- `query R`: ?s · nt · -/ · uste · ots · uiltin · asting ·  ...)\n  *(init: ammo ·  she ·  will · dee ·  Fior)*
- `query R_z`: nt · uste · -/ · ?s · /w · uiltin · (QObject ·  +\r\n  *(init:  are ·  will ·  Fior ·  Volunteers · itioner)*

**Top keys:**

- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
-  one looks clearly different.⏎⏎He must be from the⟪ Leader⟫ class.
-  heights beyond imagination. Tru Def and Trevoy⟪ Pointer⟫ have put
-  difference between these two concepts. In this analogy,⟪ activity⟫ is what
-  two into the smoldering cauldron of⟪ leaf⟫ mediocr
-  illness is small, can be a daunting task.⟪ Management⟫ will always

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  even a slight chance of speech protection would⟦ be⟧  →   at work (unless it's⟪ Section⟫   (0.22, h13)
-  from it. The general consensus should then⟦ be⟧  →   that the risk of someone getting⟪ food⟫ poisoning  (0.14, h13)
-  for the next two seasons.⏎⏎(Now⟦,⟧  →   to be a gas to watch⟪ Hall⟫ tear  (0.15, h13)
-  to find. Youtube is a search engine⟦,⟧  →   of like Pandora, but for⟪ video⟫ sharing  (0.07, h13)
-  Lymphokmes m automnnunity⟦ Cl⟧  →  6 Schattner, A⟪ (⟫199  (0.14, h12)
-  / Cherubim⏎Translated by:⟦ A⟧  →  Chapter⟪ ⟫5  (0.28, h12)

#### L14 kv6 c124 (head h13) — work 0.052, rate 0.472 | cos(k, init)=0.08, cos(q, init)=0.00, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  cornerstone ·  monster ·  publication ·  workflow ·  artifact ·  particle · particle ·  centerpiece  *(init: _o ·  options ·  pools ·  spots · \toptions)*
- `key S_z`:  waypoint ·  Colony ·  colony · .Region · _trial · particle · [test · .Rule  *(init:  auss · PEED · ands · Years · Positions)*
- `key R`: (s · less · able · mates · z · 别 · -wise · ’s  *(init:  \u200b\u200b · folio · anas · uman ·  womens)*
- `key R_z`: less · (s · mates · z · -wise · able · mate · sto  *(init:  womens · folio · uman · anas · imas)*
- `query S`:  !\n\n · !!!!\n\n · ...\n\n\n\n\n\n · !!\n\n · ,...\n\n · ???\n\n · !!!\n\n · @\n\n  *(init:  freaking ·  rampant ·  hopefully ·  supposedly ·  abound)*
- `query S_z`: ective · 934 · monic · olynomial · izacion · ERING · amon · Trading  *(init:  tipped ·  ventured ·  layered ·  geared ·  venture)*
- `query R`:  respective ·  successive ·  商 ·  violation ·  continuation ·  discrete ·  termination ·  requisite  *(init: eros ·  Stard · als · ito ·  arenas)*
- `query R_z`:  respective ·  violation ·  termination ·  continuation ·  successive ·  商 ·  marker ·  correction  *(init: eros ·  Stard · als · ito · stone)*

**Top keys:**

- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
-  one looks clearly different.⏎⏎He must be from the⟪ Leader⟫ class.
-  heights beyond imagination. Tru Def and Trevoy⟪ Pointer⟫ have put
-  to each one of my points below courtesy of Ben⟪ Root⟫ from the
-  examining the vari- ables described above in the⟪ Area⟫ arrangement.
-  difference between these two concepts. In this analogy,⟪ activity⟫ is what

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-   10. Shin•Seish⟦un⟧  →  . Shin•Seishun⟪ Son⟫om  (0.57, h13)
-  • Resolution: Fixed⏎    • A⟦ffects⟧  →   Priority: Major⏎    •⟪ Resolution⟫:  (0.35, h13)
-  Dog Lover ♥ Martin⏎    201⟦9⟧  →   Cross by Diana Gabaldon⟪ Online⟫⏎⏎⏎⏎  (0.11, h13)
-  and directs the singers. Martin (Alex⟦andre⟧  →   Marion-Rivard and Alexandre⟪ Land⟫ry  (0.82, h13)
-  all folders from Source account to Target account⟦.⏎⟧  →   you'll find more options.⏎⏎⟪share⟫¦  (0.72, h13)
-  soy balance me out?⏎no reactions⏎⏎⟦comments⟧  →   me out?⏎no reactions⏎⏎⟪comments⟫ (  (0.52, h13)

#### L14 kv6 c120 (head h13) — work 0.047, rate 0.461 | cos(k, init)=0.23, cos(q, init)=0.24, cos(k, q)=-0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  problematic ·  cornerstone ·  rampant ·  onstage ·  blockbuster ·  spotlight ·  powerhouse ·  flagship  *(init: \tmessage ·  message · measurement · (character ·  measurement)*
- `key S_z`:  variant ·  waypoint ·  handbook ·  troop · (fixture ·  suitcase ·  workload ·  cornerstone  *(init: (topic · measurement · (course · message · ,time)*
- `key R`:  &# ·  `` · &# · \x08 · `` · \\_ ·  \\$ · \x1f  *(init: .googleapis · osate · matic · sto · less)*
- `key R_z`:  &# ·  `` · &# · \\_ · \x08 ·  \\$ · mates · ``  *(init: .googleapis · osate · -oriented · -based · matic)*
- `query S`:  a ·  an ·  the ·  A · —a ·  The · The · the  *(init:  freaking ·  looming ·  basically ·  unfortunately ·  purely)*
- `query S_z`: , · a ·  a ·  an ·  the · A · ) ·  A  *(init:  civilian ·  semua ·  homemade ·  freaking ·  sebuah)*
- `query R`: /or · /from · reas · rog · rogen · phans ·  recent ·  initial  *(init:  technological ·  physical ·  discrete ·  regional ·  multim)*
- `query R_z`: /from · /or · rogen · rog · reas · /of · phans · .googlecode  *(init:  technological ·  physical ·  discrete ·  regional ·  multim)*

**Top keys:**

- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
-  examining the vari- ables described above in the⟪ Area⟫ arrangement.
-  Luna Moth, Megan McCarty141.jpg⏎⟪Act⟫ias l
-  I turn and run off in the direction of the⟪ news⟫ tower.⏎
-  not skip on my promise to continue the series on⟪ game⟫ writing on
- anium could have seen this when he decided to play⟪ king⟫ of the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  we can get down to why eggs,⟦ and⟧  →  ⏎⏎Information on the use of⟪ egg⟫ whites  (0.51, h13)
-  he got bought out. In our case⟦ of⟧  →  oldering cauldron of⟪ leaf⟫ medi  (0.32, h13)
-  don't search Youtube for veteran info,"⟦ said⟧  →   know what people want."⏎⏎War⟪rior⟫ Works  (0.35, h13)
- its to pick:⏎⏎  1.⟦ For⟧  →   to be a gas to watch⟪ Hall⟫ tear  (0.19, h13)
-  FUNCTIONS A study binaryoptions brokers org Peters⟦ and⟧  →   20 EMOTION 529⟪ Binary⟫ options  (0.23, h13)
-  there.⏎Among them, four are wearing⟦ the⟧  →   headquarters, I change into the⟪ combat⟫ant  (0.42, h13)

#### L14 kv6 c10 (head h13) — work 0.045, rate 0.455 | cos(k, init)=0.14, cos(q, init)=0.14, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`:  onstage ·  barrage ·  cornerstone ·  blockbuster ·  spotlight ·  troop ·  rampant ·  problematic  *(init: Action · Movie ·  action ·  Image ·  copy)*
- `key S_z`: (fixture ·  troop ·  waypoint ·  suitcase ·  motif ·  variant ·  sortie ·  barrage  *(init: Movie · copy ·  copy · (image · (copy)*
- `key R`:  &# ·  `` · &# · \x08 · `` · \\_ ·  \\$ · \x1f  *(init: emu ·  alias · .blob · ually · oints)*
- `key R_z`:  &# ·  `` · \x08 · &# · mates ·  erectile · \\_ · ``  *(init: emu ·  alias · .blob · oints · alsa)*
- `query S`:  bastard ·  hobby ·  innovate ·  melodies ·  solitude ·  sorrow ·  afternoon ·  mundane  *(init:  innovate ·  rampant ·  plentiful ·  murky ·  blatant)*
- `query S_z`:  solvent ·  Spear ·  Wend · outfile · .tool ·  Bair ·  Intern ·  Monument  *(init:  LOSS ·  Hurt ·  Lump ·  Lotus · expense)*
- `query R`: , · 's · ’s · / · : · . · - · -related  *(init:  behaviour ·  behavior ·  warfare ·  therapy · stuff)*
- `query R_z`: , · ’s · 's · / · : · /m · . · /s  *(init:  behavior ·  warfare ·  behaviour ·  therapy ·  suck)*

**Top keys:**

- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
-  social consequences. CHAPTER 20 EMOTION 529⟪ Binary⟫ options 
-  Luna Moth, Megan McCarty141.jpg⏎⟪Act⟫ias l
-  I turn and run off in the direction of the⟪ news⟫ tower.⏎
-  not skip on my promise to continue the series on⟪ game⟫ writing on
- anium could have seen this when he decided to play⟪ king⟫ of the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  is mostly a smartass way of saying⟦ Kid⟧  →  It's almost as if Taylor⟪ Hall⟫ is  (0.40, h13)
-  reposted it below.⏎⏎  • So⟦ya⟧  →  .⏎⏎Any advice? Would soy⟪ balance⟫ me  (0.71, h13)
-  social deficits in opti ons adults at⟦ risk⟧  →   20 EMOTION 529⟪ Binary⟫ options  (0.14, h13)
- , which can make a feminine contour.⟦ Code⟧  →   nipples fat inverted shaking. Men⟪ pane⟫ to  (0.10, h13)
-  arrangements for the materials that you need.⏎⏎⟦House⟧  →  Home Ren⟪ovation⟫ Ideas  (0.50, h13)
-  a large protein complex assembles in a⟦ cell⟧  →   protein complex assembles in a⟪ cell⟫.⏎⏎  (0.09, h13)

### L14 kv7

#### L14 kv7 c122 (head h15) — work 0.061, rate 0.516 | cos(k, init)=0.08, cos(q, init)=0.02, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  abound ·  hopefully ·  freaking ·  thankfully ·  squarely ·  understandably ·  sadly · ’ve  *(init: /'. · foundland · TLS · IFO · ！”)*
- `key S_z`:  autour · \u200b\u200b · ™ · .parent ·  meantime ·  above ·  everything ·  creates  *(init: zheimer · foundland · SMTP · umbnails · LOOR)*
- `key R`: \xa0 · \xa0\n · ...\n\n · \ufeff ·  &# · \xa0\xa0 · \u200b\n\n · &#  *(init:  S · sons · heet · emi · fed)*
- `key R_z`: \xa0 · \xa0\n · \ufeff · ...\n\n · \xa0\xa0 ·  &# · ....\n\n · \u200b\n\n  *(init: dynamic · *S ·  S · emi ·  dav)*
- `query S`:  largely ·  frankly ·  basically ·  arguably ·  ultimately ·  hopefully ·  certainly ·  abound  *(init:  everything ·  awaiting ·  something · …the · Anything)*
- `query S_z`:  technically ·  personally ·  absolutely ·  obviously ·  theoretically ·  certainly ·  virtually ·  entirely  *(init:  apologise ·  tracing ·  ‘ ·  advert · “That)*
- `query R`:  conc ·  imp ·  pret ·  dis ·  setting · \xa0\n ·  only ·  unf  *(init: \xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0 ·  \xa0 · \xa0\xa0\xa0)*
- `query R_z`:  conc ·  imp ·  pret ·  setting ·  only ·  first ·  thr ·  dis  *(init: \xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 ·  \xa0 · ‘s · \xa0\xa0\xa0\xa0\xa0\xa0\xa0)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- 's do it!' and then it happened". ⟪⏎⏎⟫Two guys
-  of this Issue⏎⏎⏎Page 29 of 75⟪⏎⏎⟫2 
-  email address has changed to⏎⏎Thanks lovelies⟪!⏎⏎⏎⟫Saturday,
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
-  together, so don't let this article discourage you⟪!⏎⏎⟫So You
-  Free Speech, and Other Things People Don't Get⟪⏎⏎⟫By William
-  The Week (August 3, 2013⟪)⏎⏎⟫The summer

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- : Haag and Sons⏎⏎Making a⟦ living⟧  →   Catch: Haag and Sons⟪⏎⏎⟫Making  (0.55, h15)
-  of orders.”⏎⏎Today the art of mind⟦-control⟧  →  Tag Archives: propaganda⟪⏎⏎⟫A  (0.26, h15)
-  Clomid; Soya Isoflav⟦ones⟧  →   “the natural Clomid,”⟪⏎⟫     (0.20, h15)
- uisjes En Beugels in Rotterdam⟦ is⟧  →  The IKEA TV console hack⟪⏎⏎⏎⏎⟫   (0.19, h15)
-  health issues.⏎⏎The Daily Intake Calcul⟦ators⟧  →  Learn About Energy⟪⏎⏎⟫Learn  (0.33, h15)
- 1.3% of the population though⟦ most⟧  →  land⏎Salivary Stones⟪⏎⏎⟫Sal  (0.35, h15)

#### L14 kv7 c120 (head h14) — work 0.054, rate 0.460 | cos(k, init)=0.16, cos(q, init)=0.13, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`:  looming ·  vastly ·  abound ·  rampant ·  pervasive ·  freaking ·  wildly ·  arguably  *(init:  elf · Florida ·  Oracle ·  Elves ·  blackjack)*
- `key S_z`:  Tow ·  yay ·  Helping ·  dossier ·  fwd ·  Peel ·  paving ·  Bless  *(init:  firefox ·  ELF ·  blackjack ·  Elves ·  flatten)*
- `key R`:  &# · \xa0 · \x08 · &# ·  `` · \u200b\n\n ·  \u200b · \text  *(init:  mismo · pedia · rames · /OR ·  mur)*
- `key R_z`:  &# · \x08 · ё · \xa0 ·  `` · –– ·  erectile ·  ’  *(init:  mur · _ENCODING · _OK ·  mismo · _RO)*
- `query S`:  largely ·  arguably ·  ultimately ·  abound ·  mainly ·  frankly ·  wholly ·  somehow  *(init:  freaking ·  questionable ·  supposedly ·  hopefully ·  allegedly)*
- `query S_z`:  technically ·  potentially ·  virtually ·  theoretically ·  several ·  eventually ·  obviously ·  absolutely  *(init:  hairstyle ·  nominate ·  misconception ·  controversy · pause)*
- `query R`:  conc ·  pret ·  thr ·  imp ·  dis ·  unf ·  cross ·  sl  *(init: 中国 · ———— · puts · .facebook ·  the)*
- `query R_z`:  conc ·  thr ·  pret ·  imp ·  setting ·  unf ·  dis ·  sl  *(init: puts · 中国 · imu ·  Python · gis)*

**Top keys:**

-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
- Actias luna) is a lime-green,⟪ Near⟫ctic Saturn
-  do it!' and then it happened". ⏎⏎⟪Two⟫ guys from
-  you? Probably you were under the influence of a⟪ Uran⟫us transit
-  roar⏎A few black feathers landed on top of⟪ Vent⟫us,
- , November 8, 2014⏎⏎S⟪ister⟫hood of
-  COVID-19.⏎⏎What’s your business worth?⏎⏎⟪Five⟫ things business
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ’s feisty, quick, and fun⟦ to⟧  →   to the series and is about⟪ Rock⟫ Lee  (0.28, h14)
- , it's going to be a gas⟦ to⟧  →   a smartass way of saying⟪ Kid⟫ Taylor  (0.31, h14)
- I'm a somewhat more active LinkedIn user⟦ and⟧  →   way to appreciate the value of⟪ End⟫orse  (0.62, h14)
- 4with him for over sixteen. They⟦ have⟧  →   has been in the business for⟪ ⟫30  (0.43, h14)
-  the efficacy of such vac- cines⟦ have⟧  →  10⏎Minimum option price⏎⏎⟪How⟫ does  (0.28, h14)
-  we are not equipped for this.⏎⏎It⟦’s⟧  →  we are doomed. It’s⟪ Ch⟫az  (0.40, h14)

#### L14 kv7 c66 (head h14) — work 0.044, rate 0.465 | cos(k, init)=0.09, cos(q, init)=0.09, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  looming ·  abound ·  vastly ·  rampant ·  pervasive ·  wildly ·  arguably ·  touted  *(init: /I · I · -I · \tI · :I)*
- `key S_z`:  dossier ·  yay ·  Tow ·  paving ·  fwd ·  bumper ·  haze ·  fuss  *(init: /I · :I ·  I · >I · I)*
- `key R`:  &# · \xa0 · \x08 · &# ·  `` · \u200b\n\n ·  \u200b · \text  *(init: heritance · 'll · AEA · arith · ffects)*
- `key R_z`:  &# · \x08 · \xa0 · ё ·  `` ·  ’ · &# · \u200b\n\n  *(init: heritance · 'll · 'm · AEA · icular)*
- `query S`: _DOC · OV · Cro · ORG · Vol ·  !\n\n ·  🙂\n\n · .COL  *(init: Equipment ·  thereafter ·  cumbersome ·  nevertheless ·  desperately)*
- `query S_z`: _DOC · Jump · _Mod · ORG · LOOP · Vol · _FLASH · OV  *(init: _patches · edata · revision · Equipment · ermen)*
- `query R`: in · ES ·  There ·  via · 1 ·  This · ™ ·  amidst  *(init:  The ·  Simply ·  Miss ·  everyone ·  Mr)*
- `query R_z`:  amidst ·  via ·  aka ·  and ·  amid · ES · _ ·  There  *(init:  The ·  Simply ·  Fortunately ·  NASA ·  everyone)*

**Top keys:**

-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  do it!' and then it happened". ⏎⏎⟪Two⟫ guys from
-  COVID-19.⏎⏎What’s your business worth?⏎⏎⟪Five⟫ things business
-  you? Probably you were under the influence of a⟪ Uran⟫us transit
- , November 8, 2014⏎⏎S⟪ister⟫hood of
-  Hall on wheels...⏎⏎It's almost as if Taylor⟪ Hall⟫ is to
-  to build a team that is meant for vintage-era⟪ hockey⟫. What

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  binary options brokers make money⏎⏎Instant payments⟦⏎⏎⟧  →  10⏎Minimum option price⏎⏎⟪How⟫ does  (0.43, h14)
-  is mostly a smartass way of saying⟦ Kid⟧  →  , 2008⏎⏎Kid⟪ Taylor⟫ is  (0.27, h14)
-  IS tied to the series and is about⟦ Rock⟧  →  ! Here We Go! Rock⟪ Lee⟫/O  (0.47, h14)
-  be sustained effortlessly for hours on end.[⟦1⟧  →   effortlessly for hours on end.[⟪1⟫]  (0.27, h14)
-  been dubbed “the natural Clomid,”⟦⏎⟧  →  ⟪S⟫oya  (0.26, h14)
-  starting “the largest trade war in economic⟦ history⟧  →   of the US-China trade war⟪ Us⟫ china  (0.24, h14)

#### L14 kv7 c2 (head h14) — work 0.042, rate 0.506 | cos(k, init)=0.25, cos(q, init)=0.37, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  WV ·  Moj ·  FOUR ·  Wol ·  VH ·  Mobil ·  Bail ·  Deng  *(init: _POINTS ·  Relationships · Points ·  Partnership · POINTS)*
- `key S_z`:  FOUR · Fourth · Agregar ·  IList ·  Huang · _TUN ·  VH ·  Dy  *(init:  Termin · _POINTS · Terms · Returning · Reporting)*
- `key R`:  \\$ · herits · \x08 · requ · /N · born · igg · idge  *(init: -General · /Layout · -To ·  Manager · /S)*
- `key R_z`: /Sub · herits · /N · \\t · born · gnore · requ · igg  *(init: -General · /Layout · -To ·  Manager · -T)*
- `query S`: ')\r\n\r\n · ()))\n\n · ))\r\n\r\n ·  )\r\n\r\n · '))\n\n ·             \n\n · ]\r\n\r\n · ))\n\n  *(init:  freaking ·  wholly ·  purely ·  Ironically ·  petty)*
- `query S_z`: 655 · opa · .For · 934 · 654 · 544 · }@ · IFIC  *(init:  SATA ·  McKenzie ·  VIA ·  Emotional ·  Michaels)*
- `query R`:  discrete ·  successive ·  respective ·  permanent ·  multis ·  mult ·  sequential ·  consecutive  *(init:  National ·  entire ·  slightest ·  Senate ·  Explorer)*
- `query R_z`:  discrete ·  partial ·  successive ·  permanent ·  sequential ·  mult ·  consecutive ·  quasi  *(init:  entire ·  National ·  Senate ·  Explorer ·  signature)*

**Top keys:**

-  primates and rabbits have suggested the feasibility of an⟪ Binary⟫ trading brokers
-  thats great, otherwise it looks comical - and⟪ II⟫4 is
-  LinkedIn.⏎⏎The best way to appreciate the value of⟪ End⟫orsements
-  you? Probably you were under the influence of a⟪ Uran⟫us transit
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
- , November 8, 2014⏎⏎S⟪ister⟫hood of
- .⏎Words appear on the screen.⏎⏎‘Combatant⟪ No⟫. 
-  expert, you'll hear plenty of questions about the⟪ First⟫ Amendment over

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  disrupted under the Uranus transit. Therefore⟦ a⟧  →   it look happy? Choose a⟪ Jupiter⟫ transit  (0.15, h14)
- :42⏎never heard of the term⟦ "⟧  →   You may become the victim of⟪ over⟫fit  (0.20, h14)
-  Hockey Canada beat stop using that phrase "⟦Canadian⟧  →   during a feature on the Canadian⟪ under⟫-  (0.69, h14)
- 's another good sign? When someone peppers⟦ their⟧  →   way to appreciate the value of⟪ End⟫orse  (0.29, h14)
-  caused by a lack of Vitamin B3⟦ (⟧  →   disease caused by a lack of⟪ Vitamin⟫ B  (0.61, h14)
-  for weeks.⏎⏎A couple of beginner exercises⟦ for⟧  →   surgery. In most females,⟪ G⟫yn  (0.24, h14)

