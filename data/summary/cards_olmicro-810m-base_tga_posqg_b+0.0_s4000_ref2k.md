# Stage 4 Unit Cards: allenai/olmicro-810m-base — `tga_posqg_b+0.0_s4000_ref2k`

Frozen pre-norm SiLU DGA (NoPE), 64 held-out DCLM docs. Each featured unit shows its S-lens & R-lens weight reads (trained vs. ICA init, with cosines in the residual metric), its top key firings `⟪ ⟫`, and its top attention events `⟦query⟧ → ⟪key⟫`.

## Per-layer population summary (student forward pass)

| layer | firing rate (z > b) | key PR | work PR |
|---|---:|---:|---:|
| L4 | 0.502 | 18.2 | 18.2 |
| L9 | 0.503 | 17.6 | 18.6 |
| L14 | 0.494 | 18.6 | 17.3 |

## Featured units (top by work share per KV head)

### L4 kv0

#### L4 kv0 c126 (head h0) — work 0.050, rate 0.472 | cos(k, init)=0.14, cos(q, init)=0.15, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  blunt ·  depressing · NEWS ·  nutshell ·  manuals · shr ·  patch ·  vm  *(init:  judging ·  Judaism ·  Boise ·  openly ·  Heidi)*
- `key S_z`: NEWS ·  Dating · shr ·  iar · ustomed · ittance ·  Witnesses ·  SCSI  *(init:  Judaism ·  Heidi ·  Boise ·  judging ·  Spielberg)*
- `key R`:  where ·  said ·  he · Â ·  […]\n\n ·  saying ·  Young · usted  *(init: illion · allen ·  his · rine · .after)*
- `key R_z`:  that ·  where ·  said ·  says · Â ·  Young · CU ·  saying  *(init: ,and ·  Fen · illion ·  Creek · .after)*
- `query S`:  UserProfile ·  tamil · _office · spirit ·  novels ·  artworks ·  Colony ·  twenties  *(init: Young ·  Young ·  boss ·  funny ·  crew)*
- `query S_z`:  tamil ·  Colony · CellValue ·  Prototype ·  obt · _office · _SENSOR ·  UserProfile  *(init: -game · Game · game ·  Game ·  rider)*
- `query R`: , · / · ' · -adjust · -m · -g · /ex · /re  *(init: his · he ·  mpl · off ·  path)*
- `query R_z`: , · / · -m · -adjust · -g · /ex · /m · /re  *(init: _path · .getPath · 路径 ·  path · \\t)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
- hi ("concentration") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan term
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ADOOP-1269⏎⏎DFS Scal⟦ability⟧  →  ⟪Uploaded⟫ image  (0.60, h0)
-  21 Minutes ago!⏎⏎The Fiery⟦ Cross⟧  →  ⟪Read⟫ The  (0.38, h0)
-  hence the similar title.smoke⏎⏎Pred⟦ator⟧  →  ⟪Pred⟫ator  (0.48, h0)
-  8, 2014⏎⏎S⟦ister⟧  →   to⏎⏎Thanks lovelies⟪!⏎⏎⏎⟫Saturday  (0.35, h0)
- Find a Lawyer⏎⏎More Options⏎⏎Donald⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.99, h1)
-  HIGHER FUNCTIONS A study binaryoptions⟦ brokers⟧  →  ⟪Gain⟫ up  (0.33, h0)

#### L4 kv0 c127 (head h0) — work 0.047, rate 0.467 | cos(k, init)=-0.06, cos(q, init)=-0.04, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`: NEWS ·  blunt ·  manuals · shr ·  depressing ·  nutshell ·  ingenious ·  vm  *(init: 25 ·  gender ·  Gender · \ttable · 47)*
- `key S_z`: shr · NEWS ·  Dating · ittance · ustomed ·  Witnesses ·  SCSI · atching  *(init:  testcase · \ttable ·  Gender · .dtype ·  Garland)*
- `key R`:  he ·  where ·  said · Â ·  […]\n\n ·  Young · : ·  He  *(init: ian · worker · ean · workers ·  bondage)*
- `key R_z`:  that ·  where ·  said ·  says · Â ·  Moon ·  Young · CU  *(init: worker · workers ·  bondage ·  worker · min)*
- `query S`:  a ·  an ·  the · ”) ·  they ·  A ·  his · ’m  *(init: .Write · avi ·  Lama ·  gu · _utf)*
- `query S_z`: : · ] ·  a · ) · / ·  - ·  to · -  *(init:  gj · aju · .Write · _spi ·  Fitzgerald)*
- `query R`:  kind ·  KIND · sort · afa ·  theirs · thin ·  things ·  sorts  *(init: passes · urn · usch · rador · nge)*
- `query R_z`:  KIND · afa · _geom ·  kind · ooo · _js · _CP · <v  *(init: passes ·  passing · #plt ·  Sass ·  Imp)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
- hi ("concentration") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan term

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  free encyclopedia⏎  (Redirected⟦ from⟧  →  ⟪Act⟫ias  (0.70, h1)
-  5020 Bergen⏎⏎proteome⟦ ⟧  →  ⟪•⟫ E  (0.42, h0)
- -China trade war Us china trade war start⟦.⏎⏎⟧  →  ⟪﻿⟫Us  (0.60, h0)
- Thanks lovelies!⏎⏎⏎Saturday, November⟦ ⟧  →  ⟪This⟫ blog  (0.37, h0)
-  the company jockeys for stability⟦.⏎⏎⟧  →  ⟪Have⟫ you  (0.39, h0)
- . of rice is Rs. 572⟦.⟧  →  Aptitude - All⟪igation⟫ Or  (0.47, h0)

#### L4 kv0 c108 (head h0) — work 0.026, rate 0.470 | cos(k, init)=0.19, cos(q, init)=0.67, cos(k, q)=+0.40

**Lens reads (trained; init in parentheses):**

- `key S`:  tiles · -football ·  Tower ·  colony ·  infants ·  armies · Tower ·  tower  *(init:  parfait ·  dri ·  HDF ·  garg ·  Perf)*
- `key S_z`: -football ·  tiles · ultan · Tower ·  WN ·  Tower ·  Grammy · Flutter  *(init:  parfait ·  garg ·  tqdm ·  _: ·  trab)*
- `key R`: bing · idd · ette · igos · zk · enga · lets · Their  *(init:  REALLY · ́ · -esque ·  break · -ish)*
- `key R_z`: /weather · bing · /gr · zk ·  held · íd · .While ·  issued  *(init:  REALLY · -esque · -ish ·  Adv · Andy)*
- `query S`: .gstatic · (Conv · dives · _station ·  Sea ·  Galaxy ·  Stations · .pg  *(init:  rivers ·  Sonic ·  Gaga ·  Rocket ·  Bulgaria)*
- `query S_z`: .gstatic ·  Stations · (Conv · .pg · .addTab · dives · _station · carousel  *(init:  Romanian ·  Rocket ·  PHP ·  Sonic · eca)*
- `query R`: ierz · ê ·  \u200b\u200b · .hu ·  frenzy · record ·  Extensions · innen  *(init:  lands · _home ·  [( ·  pragma · illions)*
- `query R_z`:  frenzy · -centric ·  }\n · -dominated · Python · Returns · ê · /fire  *(init: _home · fire ·  lands ·  [( · /fire)*

**Top keys:**

-  anything you read about Tavares not being the⟪ NHL⟫'s No
-  to build a team that is meant for vintage-era⟪ hockey⟫. What
- : Insecta⏎Order: Lepid⟪opt⟫era⏎
- astia is a benign hyperplasia of the⟪ breasts⟫ in men
-  helix in Brl1 is required for nuclear⟪ pore⟫ complex bi
-  when a DFSClient request a new block for a⟪ file⟫.⏎⏎     
-  is going to mourn Donald Sterling's departure from the⟪ NBA⟫. The
-  FSH is released at the start of the menstrual⟪ cycle⟫;

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  production of FSH (Follic⟦le⟧  →   of FSH (Fol⟪lic⟫le  (0.34, h1)
-  examle, microsoft outlook, Mozilla Thunder⟦bird⟧  →  , microsoft outlook, Mozilla Thunder⟪bird⟫,  (0.52, h1)
- ars go through five instars before coc⟦oon⟧  →   through five instars before coc⟪oon⟫ing  (0.86, h1)
-  being wrong, since hockey is played on⟦ ice⟧  →  , since hockey is played on⟪ ice⟫.⏎  (0.90, h1)
- ) (2022). The Nuclear P⟦ore⟧  →  rl1 is required for nuclear⟪ pore⟫ complex  (0.67, h1)
-  genera that are part of the vast Orch⟦id⟧  →   and Genus⏎⏎    Orch⟪ids⟫ may  (0.25, h1)

#### L4 kv0 c75 (head h0) — work 0.014, rate 0.500 | cos(k, init)=0.13, cos(q, init)=0.39, cos(k, q)=+0.44

**Lens reads (trained; init in parentheses):**

- `key S`:  behaviors ·  synchronization · -notification ·  transformations · arging ·  transformation · Maintenance · Handling  *(init:  focus ·  focusing ·  focused ·  emphasize ·  focuses)*
- `key S_z`: arging · aging · -notification · ynchronization · etration ·  synchronization · apsulation ·  Charging  *(init:  focus ·  focused ·  focusing ·  focuses ·  attention)*
- `key R`: -and ·  themselves ·  nature · ipline · /un ·  {}. · lessly ·  of  *(init:  attention ·  attent ·  devoted ·  Attention ·  dedicated)*
- `key R_z`: -and ·  nature · /un ·  within · -dis ·  of · ipline ·  recipient  *(init:  attention ·  attent ·  devoted ·  dedicated · -focused)*
- `query S`:  effective · effective · Effective ·  Effective · \tcursor · average · accessible ·  invisible  *(init:  nurturing ·  inherently · Growing ·  physiological ·  challenges)*
- `query S_z`: asurement · aging · Effective · accessible · \tcursor · -pos · effective · attended  *(init: bindings ·  roles ·  trusts · oriasis ·  physiological)*
- `query R`:  {}. · 于 ·  (). ·  within ·  somewhere ·  for ·  in · -shift  *(init:  to · onium ·  experiment · \xa0\n ·  ground)*
- `query R_z`:  {}. ·  within · 于 ·  in ·  for ·  (). · -shift ·  to  *(init:  to · onium · Kent ·  experiment ·  at)*

**Top keys:**

-  degree of genetic similarity and the probability of point-source⟪ spread⟫ is unknown
-  Buddhist meditation or concentration practices designed to enhance sustained voluntary⟪ attention⟫, and
-  while on vacation, and less likely to observe safety⟪ precautions⟫. Furthermore
-  is changing, becoming increasingly invisible, menacing and the⟪ attack⟫ surface broad
-  Conventions are used to create expectations for conduct or⟪ behavior⟫.⏎⏎While
-  worth?⏎⏎Five things business owners need to know about⟪ valuation⟫⏎⏎Read
- ened, and we wanted to leverage technology to increase⟪ transparency⟫, efficiency
-  frequency.⏎⏎share¦improve this answer⏎Back⟪testing⟫ and Back

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  where the story ended. Systems became data⟦ dumping⟧  →   story ended. Systems became data⟪ dumping⟫ grounds  (0.91, h1)
-  takes about five days to a week to⟦ complete⟧  →   underside of leaves, and they⟪ incub⟫ate  (0.31, h0)
-  cell must keep millions of protein molecules⟦ properly⟧  →  dynamics and control of prote⟪ost⟫asis  (0.29, h1)
-  that can be sustained effortlessly for hours on⟦ end⟧  →   be sustained effortlessly for hours on⟪ end⟫.[  (0.39, h1)
- , the willingness of restaurants to bring kids⟦ in⟧  →   willingness of restaurants to bring kids⟪ in⟫ has  (0.40, h1)
-  to report crimes or to testify against suspects⟦,⟧  →   likely to report crimes or to⟪ testify⟫ against  (0.33, h1)

### L4 kv1

#### L4 kv1 c30 (head h3) — work 0.057, rate 0.624 | cos(k, init)=0.44, cos(q, init)=0.29, cos(k, q)=+0.49

**Lens reads (trained; init in parentheses):**

- `key S`:  precious · 您 ·  sevent ·  Sevent ·  Bam · ===========\n ·  ive · \tthe  *(init: tbody · nThe ·  The ·  quint · The)*
- `key S_z`: 您 · 种 · Thank · -transitional ·  sevent ·  eql · ===========\n ·  Sevent  *(init:  The ·  the · tbody · The · nThe)*
- `key R`: , · ! · )L · jem · -free · " · -type · —a  *(init:  now ·  newIndex ·  what ·  there ·  recent)*
- `key R_z`: , · -free · ! · —a · - · -type · ) · .  *(init:  what ·  newIndex ·  now ·  humble ·  there)*
- `query S`:  nov · \tserver · outfile ·  UserProfile · UpdateTime · NETWORK · \tcol ·  outfile  *(init:  regional ·  narrow ·  Region ·  Regional · Regional)*
- `query S_z`:  nov ·  Graduate · UpdateTime ·  displayName · outfile · _SU · Depart · udson  *(init:  regional · /general ·  narrow ·  privately ·  SMALL)*
- `query R`: , ·  and · ' · -g · -m · / · /re · -adjust  *(init:  and ·  either · , · -sub ·  this)*
- `query R_z`: , · -m · -g · /s · /re · / · -in ·  and  *(init:  and · , ·  this ·  it · -sub)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  manufacturing approach could sell similar products at lower prices.⏎⏎⟪In⟫ addition,
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Brazil edition only)⏎  4.⟦ Stard⟧  →  ⟪K⟫ur  (0.79, h3)
- , I will recommend using PEAR's⟦ Net⟧  →  ⟪Take⟫ the  (0.74, h3)
-  Western countries in an arms embargo to the⟦ Middle⟧  →  ⟪Ele⟫ven  (0.57, h3)
-  No.26 (2004)⏎⏎by⟦ Ronald⟧  →  ⟪201⟫5  (0.75, h3)
- HER FUNCTIONS A study binaryoptions brokers org⟦ Peters⟧  →  ⟪Gain⟫ up  (0.78, h3)
- ⏎Format Type : Mass Market Paperback⏎⟦Number⟧  →  ⟪Read⟫ The  (0.84, h3)

#### L4 kv1 c79 (head h3) — work 0.051, rate 0.624 | cos(k, init)=0.18, cos(q, init)=0.04, cos(k, q)=-0.17

**Lens reads (trained; init in parentheses):**

- `key S`: ===========\n ·  precious ·  Sevent ·  Bam ·  sevent · Are ·  ive · 种  *(init:  accomplish ·  recognizable ·  breathtaking ·  anticipation ·  nurture)*
- `key S_z`: 种 · Thank ·  eql · ===========\n · 您 · ("""\n · orpor ·  sevent  *(init:  groundwork ·  anticipation ·  animate ·  recognizable ·  initiate)*
- `key R`: , · " · -type · ! · ' · )L · - · jem  *(init:  !" · enda · \xa0 · laus · -minded)*
- `key R_z`: , · - · ! · -type · . · -free · / · —a  *(init:  !" · -minded · -born ·  XP ·  spikes)*
- `query S`:  a ·  At ·  an ·  In ·  my ·  I · At ·  they  *(init:  entrepreneur ·  competitor ·  incumbent · -author · result)*
- `query S_z`:  of · - ·  to · / ·  as ·  - ·  in ·  with  *(init:  between · -between · -founder ·  competitor · craper)*
- `query R`:  things ·  kind · ooo ·  theirs · ones · afa ·  KIND · ...]  *(init: aac ·  the ·  nobody · atology ·  experimentation)*
- `query R_z`: _geom · ə · ooo ·  discrete ·  a · tems · afa · _CP  *(init:  the · aac ·  nobody ·  inexperienced ·  experimentation)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  manufacturing approach could sell similar products at lower prices.⏎⏎⟪In⟫ addition,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  provided by the Daily Intake Calculators⟦.⏎⏎⟧  →   for any specific health issues.⏎⏎⟪The⟫ Daily  (0.28, h3)
-  does not necessarily assure you the correct prediction⟦.⏎⏎⟧  →   to be for someone else.⏎⏎⟪To⟫ comprehend  (0.24, h3)
-  for Car Accidents⏎⏎Brain Injury Lawyers⟦⏎⏎⟧  →  Brain Injury Lawyers⏎⏎⟪In⟫jury  (0.84, h3)
-  if a doctor examines you (apart⟦ from⟧  →   examination will be normal apart from⟪ the⟫ muscles  (0.59, h3)
- , November 8, 2014⟦⏎⏎⟧  →  ⟪This⟫ blog  (0.53, h2)
-  more calories your body needs even while searching⟦.⏎⏎⟧  →   flatten the chestbreast.⏎⏎⟪You⟫ should  (0.34, h3)

#### L4 kv1 c32 (head h3) — work 0.028, rate 0.592 | cos(k, init)=0.11, cos(q, init)=0.09, cos(k, q)=-0.19

**Lens reads (trained; init in parentheses):**

- `key S`:  thankfully ·  hopefully ·  understandably ·  envisioned ·  fortunately ·  preferring ·  burgeoning ·  Thankfully  *(init: >). · GameObject · }") · }') · ）。)*
- `key S_z`:  thankfully ·  preferring ·  fortunately ·  Thankfully ·  gladly ·  beforehand ·  envisioned ·  devoid  *(init: $. · }') · >). · -validator · GameObject)*
- `key R`:  :)\n\n ·  Somebody · уч ·  very · estar ·  VERY · meld ·  nonetheless  *(init: /.\n\n · ittel · ateur · achat · :\n\n)*
- `key R_z`:  :)\n\n ·  Somebody ·  :) ·  :)\n · bolt ·  VERY ·  ;)\n\n ·  very  *(init: .\n\n · /.\n\n · achat · :\n\n ·  Thankfully)*
- `query S`: .validator · AuthService · _folder · versible · asename · cosystem · AttributeName · lastname  *(init:  overall · \ttotal · -average ·  accuracy ·  attendance)*
- `query S_z`: .validator · versible · asename · voie · AttributeName · ści · AuthService · _folder  *(init:  attendance · overall · ortality · /style ·  upwards)*
- `query R`: Bring ·   \n ·  (" · :\n · linger ·  when · 子 · allah  *(init: ."\n\n · ."\n · :\n\n ·  both · ounding)*
- `query R_z`: Bring · 子 ·  when ·   \n ·  (" · :\n · The ·  derechos  *(init: ."\n\n · ."\n · .";\n · ="\n · .'\n\n)*

**Top keys:**

-  meals. The size and number, as well as⟪,⟫ symptoms of
-  hotels exposed. As details of the breach emerge,⟪ this⟫ appears to
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
- , it doesn’t have to be this way!⟪ With⟫ a little
- ). First, since all living organisms are related,⟪ the⟫ goal of
- ⏎⏎With the enthusiastic support of the Saskatchewan government,⟪ the⟫ Canadian military
- 2 The Complete Reference source index counter each time,⟪ the⟫ view that
-  the madness. That's the future, though.⟪ Let⟫'s talk

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you cared or have ever wanted to protect⟦?⟧  →   really want everyone you loved?⟪ Everyone⟫ you  (0.17, h3)
- .⏎⏎For lack of anything less cliche⟦,⟧  →   him.⏎⏎(Seriously,⟪ anything⟫ you  (0.45, h3)
-  a Google+ API. As a response⟦,⟧  →   breach. Also, earlier,⟪ Google⟫ identified  (0.49, h3)
- . Up-to-date as you will be⟦,⟧  →   the financial plan permits you,⟪ look⟫ for  (0.24, h3)
- 0 Bergen⏎⏎proteome d⟦ynamics⟧  →  ⟪•⟫ E  (0.59, h3)
-  making me all teary eyed and reminiscent⟦,⟧  →  .⏎⏎For jogging my childhood memory⟪ thus⟫ and  (0.11, h3)

#### L4 kv1 c82 (head h2) — work 0.025, rate 0.616 | cos(k, init)=0.04, cos(q, init)=0.07, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`: -person ·  Isn · STIT ·  Essays ·  Essay ·  Wen ·  Man ·  Investing  *(init: FW ·  QC · JA · GT ·  Rt)*
- `key S_z`: STIT · lections ·  <? · .Par ·  Essay ·  Essays · Connell ·  soph  *(init: FW · JA ·  Rt ·  QC · WG)*
- `key R`:  the ·  this ·  each · :\n\n · ist ·  Stories · :\n ·  either  *(init: ...] ·  diff · irc ·  their · ifi)*
- `key R_z`:  the ·  this ·  Stories ·  each · -the · ist ·  either ·  by  *(init:  diff · 100 · -approved · ...] ·  despite)*
- `query S`:  fullName · NETWORK ·  COMPUT ·  tamil · pageTitle · moduleName · AuthService · intval  *(init: NZ ·  HB · ง ·  Z ·  EZ)*
- `query S_z`:  COMPUT · moduleName · .percent · NETWORK ·  fullName · AuthService · _Remove ·  tamil  *(init:  EZ ·  HB · NZ ·  구 ·  HBO)*
- `query R`:  and · ' · [ · , · -m · ( · /re · /D  *(init: HT · drawing · holds · miner ·  Ethi)*
- `query R_z`:  and · ' · -m · /re · -d · /s · /d · /D  *(init:  somewhat · -trigger · .cfg ·  newPos · drawing)*

**Top keys:**

-  detected!⏎⏎⏎⏎Oh boy. Its a disaster 6⟪ games⟫ in.
-  <<⏎⏎Shiritsu Ebisu Chuugaku⟪ –⟫ Go!
-  consequences. CHAPTER 20 EMOTION 529 Binary⟪ options⟫ 100
-  series on game writing on Wednesday, yet Chuck Wend⟪ig⟫ has a
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
-  gradually progresses toward dementia and paralysis.⏎⏎Pellagra⟪:⟫ A disease
-  reality that is not accidental in “Gabrielle⟪,”⟫ Canadian filmmaker
-  2011⏎⏎Black Hole⏎⏎A black hole⟪ is⟫ a region

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 0⏎up to 92%⏎Minimum⟦ deposit⟧  →  up to 92%⏎Minimum⟪ deposit⟫⏎  (0.89, h2)
- 3):520. doi:10.⟦320⟧  →  520. doi:10.⟪320⟫1  (0.70, h2)
- Find a Lawyer⏎⏎More Options⏎⏎Donald⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.76, h2)
-  pieces of trash on a 23 man⟦ roster⟧  →   trash on a 23 man⟪ roster⟫.  (0.44, h2)
-  confluence of direction for 3 time⟦frames⟧  →   of direction for 3 time⟪frames⟫ to  (0.67, h2)
-  in North America from east of the Great⟦ Plains⟧  →  ⟪Act⟫ias  (0.69, h2)

### L4 kv2

#### L4 kv2 c17 (head h4) — work 0.035, rate 0.450 | cos(k, init)=0.02, cos(q, init)=0.08, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`: :The · .The · nThe · >The · \tthe ·  The · THE · The  *(init: But ·  But · However ·  However ·  cows)*
- `key S_z`: ===========\n ·  CHAPTER · tbody · ：\n\n · .…\n\n · :The · ==========\n · thead  *(init:  But ·  but · But · but · However)*
- `key R`:  Young · \ufeff\n ·  Zero ·  TAS · /cop ·  People ·  he · \ufeff  *(init: vig · ially · assign ·  however · ibble)*
- `key R_z`:  Young · ]\n\n ·  Z · /cop ·  Zero ·  TAS · \n\n ·  Unt  *(init: assign ·  line ·  however ·  increasingly ·  heavily)*
- `query S`:  a ·  an ·  the · ”) ·  his · \r\n\t\t\r\n ·  A ·  He  *(init:  raised ·  basically · -ish ·  So · Abs)*
- `query S_z`: \\ · ] · ) ·   ·  a · / ·  to · >  *(init:  raised · inct · ys ·  hemos · ful)*
- `query R`: afa ·  kind ·  KIND · thin ·  things ·  shortest · ------+ · ...]  *(init: \xa0 · itar ·  module ·  Module · /mit)*
- `query R_z`: afa ·  KIND · ə · _js · _geom · ffee · tems · स  *(init: Metric · _module · FIT ·  interns · /cal)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.98, h4)
- dynamics and control of proteostasis⟦⏎⏎⟧  →   and control of proteostasis⟪⏎⏎⟫Each  (0.67, h4)
- , I mean thank you, Indian Idol⟦!⏎⏎⏎⟧  →   mean thank you, Indian Idol⟪!⏎⏎⏎⟫m  (0.91, h4)
- ⏎⏎How does binary options brokers make money⟦⏎⏎⟧  →  ⏎only $10⏎Minimum⟪ option⟫ price  (0.30, h4)
- . of rice is Rs. 572⟦.⟧  →  Aptitude - All⟪igation⟫ Or  (0.83, h4)
-  approach could sell similar products at lower prices⟦.⏎⏎⟧  →   sell similar products at lower prices⟪.⏎⏎⟫In  (0.60, h4)

#### L4 kv2 c127 (head h4) — work 0.034, rate 0.444 | cos(k, init)=0.05, cos(q, init)=0.03, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`: :The · .The · nThe · >The ·  The · The · \tthe · THE  *(init:  declaring ·  Jean ·  labeled ·  disclose ·  stare)*
- `key S_z`: tbody · ===========\n · .…\n\n · ！” ·  ”\n\n ·  CHAPTER · ==========\n · :The  *(init:  declaring ·  disclose · † ·  Jean ·  einer)*
- `key R`:  Young · \ufeff\n · /cop ·  he ·  TAS ·  People ·  said ·  Astr  *(init: ilate ·  Pas ·  landed · .Direct · flower)*
- `key R_z`:  Young ·  Z · ]\n\n · /cop ·  TAS · \ufeff\n ·  Lightning ·  Teen  *(init:  être ·  Pas ·  bare ·  landed ·  regardless)*
- `query S`:  tamil ·  cities · _office ·  virt ·  sorrow ·  rivers ·  Eternal ·  artworks  *(init: College · Fresh ·  hospitalized ·  college ·  shrine)*
- `query S_z`:  tamil · _office ·  Bucc · orpor · UpdateTime ·  sopr · VILLE · \tport  *(init:  Bau · College · Inicio · (signature · MIC)*
- `query R`: , ·  and · / · ' · -adjust · -g · . · -m  *(init:  World ·  Worlds · ổ · hold · asis)*
- `query R_z`: , · / · -m · . · -g · /s · /re · -in  *(init:  World ·  Worlds · ổ ·  furnishings · asis)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . CHAPTER 20 EMOTION 529⟦ Binary⟧  →  ⟪Gain⟫ up  (0.29, h4)
-  Lawyer⏎⏎More Options⏎⏎Donald Sterling,⟦ Free⟧  →  ⟪Skip⟫ to  (0.45, h4)
-  together at Fraser's Ridge. Jamie gets⟦ called⟧  →  ⟪Read⟫ The  (0.66, h4)
- inae.[1] It has a⟦ wings⟧  →  -green, Nearctic Saturniid⟪ moth⟫ in  (0.51, h4)
-     5020 Bergen⏎⏎prote⟦ome⟧  →  5020 Bergen⏎⏎prote⟪ome⟫   (0.70, h4)
-  Page⏎Add New Page Talk0⏎⏎⏎⟦Trans⟧  →  ⟪Psych⟫ology  (0.33, h4)

#### L4 kv2 c101 (head h5) — work 0.015, rate 0.529 | cos(k, init)=0.09, cos(q, init)=0.21, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`: We · .We · However ·  We ·  However · >We · .This · __':\r\n  *(init:  unsettling ·  primarily ·  how ·  decades ·  combating)*
- `key S_z`: __':\r\n · >We · __':\n · __":\n · ":\r\n · /.\n\n · .We · We  *(init:  scripted ·  how ·  combating ·  decades ·  fields)*
- `key R`:  but ·  here · eft ·  certainly ·  there ·  But ·  always ·  lately  *(init:  Channel · IAN ·  record · -channel · engl)*
- `key R_z`:  but ·  here ·  certainly ·  there ·  always ·  But ·  obviously ·  simply  *(init: -channel ·  brave ·  Channel ·  meilleur ·  European)*
- `query S`: .H · YOUR · .Here · Here · My · His · Your · This  *(init: 743 · 973 · .’”\n\n ·  })\n\n\n · 860)*
- `query S_z`: .Here · .H · Here · YOUR ·  Here · .h · — · 100  *(init: 743 · /node · 973 · edition · 607)*
- `query R`: eft · bef · forth ·  things ·  shortest · mighty · mit · dn  *(init: adh · ALES · olver · gil ·  slog)*
- `query R_z`: bef · eft · forth · =max · mighty · mit · dig ·  shortest  *(init:  despite · ALES · ูล · gil ·  although)*

**Top keys:**

-  in 2018, after the Dutch government gave⟪.A⟫ brief guide
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- ⏎⏎I’ve reviewed themes for NARUTO,⟪ but⟫ I have
-  in a solar-powered tiny house is a bad idea⟪;⟫ I'm
- schizophrenia" is an inadequate and misleading diagnosis⟪."⟫Disper
-  of heat-related deaths to continue to grow if we⟪ dont⟫ do something
-  minutes⏎⏎⏎As a business owner, you can have⟪ many⟫ reasons for
-  works. It's what we're used to."⏎⏎⟪The⟫ Martell

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 2018, after the Dutch government gave⟦.A⟧  →  , after the Dutch government gave⟪.A⟫ brief  (0.46, h5)
-  to release Healthy Eggs during ovulation.⏎⟦   ⟧  →   Healthy Eggs during ovulation.⏎⟪   ⟫ F  (0.47, h5)
-  The size and number, as well as⟦,⟧  →   and number, as well as⟪,⟫ symptoms  (0.80, h5)
-  warplanes are bombing Iraq and Syria.⟦ And⟧  →   of militarism. Until recently⟪,⟫ the  (0.12, h5)
-  ideas of being acquired by a larger company⟦.G⟧  →   being acquired by a larger company⟪.G⟫u  (0.52, h5)
-  it, simply to make a better cocktail⟦.⏎⏎⟧  →   simply to make a better cocktail⟪.⏎⏎⟫C  (0.57, h5)

#### L4 kv2 c49 (head h4) — work 0.014, rate 0.510 | cos(k, init)=0.23, cos(q, init)=0.37, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`:  Therefore · Interestingly ·  confirms ·  unfortunately · fortunately ·  Interestingly · Therefore ·  Definitely  *(init: :") · .") · *)" · .Av · LEV)*
- `key S_z`: fortunately · .right · Interestingly ·  Checked ·  confirms ·  !== ·  Lastly ·  Interestingly  *(init: .problem · LEV · .getP · lev · ?))*
- `key R`: isty ·  conclus · erve ·  Study ·  proof ·  herself ·  quarters ·  someone  *(init:  scientifically · hei · iedad · reamble · uste)*
- `key R_z`:  quarters ·  conclus · -loop ·  evidence · erve ·  help · -develop ·  proof  *(init:  scientifically ·  proficient · REL ·  Problems ·  Subcommittee)*
- `query S`:  WRONG ·  wrong ·  wondering ·  pitfalls ·  wondered ·  Wrong · ulings ·  misleading  *(init:  convened ·  briefing ·  intrigued ·  summary ·  recently)*
- `query S_z`: ulings · _operations ·  WRONG · _method ·  comparator · otence · arat ·  pitfalls  *(init:  nr ·  summary ·  convened · abble ·  arbit)*
- `query R`:  things ·  thing ·  noses ·  neither · nor ·  blind ·  forward ·  ambiguity  *(init:  conven ·  —\n\n ·  Ezra ·  Generator · lew)*
- `query R_z`: pq ·  ambiguity ·  things ·  noses · (correct ·  guiding ·  successful ·  caller  *(init:  conven ·  Ezra ·  Cara ·  cropping ·  photons)*

**Top keys:**

-  remains unclear, nor do we know how representative this⟪ experience⟫ is.
-  feel it's important to take a look at the⟪ realities⟫ of building
-  there has to be an analysis of the root causes⟪,⟫ otherwise we
-  doses there is no set amount it's trial and⟪ error⟫ but I
- ' great is that it's pretty easy to tell⟪.⟫ You know
-  Scalability: namenode throughput impacted becu⟪ase⟫ of global
-  crimes against tourists that may call for separate analyses and⟪ responses⟫. These
-  answer⏎Backtesting and BackCasting are entirely⟪ different⟫ animals.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  varies in relation to pretest probability,⟦ depending⟧  →   probability of point-source spread is⟪ unknown⟫ and  (0.25, h4)
-  above proposal, both addStoredBlock()⟦ and⟧  →  .⏎⏎      My proposal is to⟪ implement⟫ a  (0.08, h4)
-  the facts, so you can make an⟦ informed⟧  →   make sure you have the facts⟪,⟫ so  (0.29, h4)
-  game mechanics online, and it remedies one⟦ of⟧  →   game mechanics online, and it⟪ remedies⟫ one  (0.37, h4)
- interpret it as accessing the afterlife.⟦ But⟧  →   through private charity.⏎⏎However,⟪ consider⟫ the  (0.09, h4)
-  on the network.⏎⏎A less secure option⟦ would⟧  →   to your network in the USA⟪.⟫ This  (0.20, h4)

### L4 kv3

#### L4 kv3 c15 (head h6) — work 0.048, rate 0.454 | cos(k, init)=0.48, cos(q, init)=0.14, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`: nThe · .…\n\n · .The · :The · ===========\n · >The ·  Thesis · THE  *(init:  cave ·  homers ·  GraphQL ·  Snapchat ·  Simpsons)*
- `key S_z`: tbody · .…\n\n · ===========\n ·  >>\n\n · 」\n\n · ------\n\n · @\n\n · NEWS  *(init:  homers ·  cave ·  GraphQL · Elf · InstanceId)*
- `key R`:  really ·  saying ·  he ·  where ·  FULL ·  truly ·  actually · lessly  *(init: -like · -ish · CES ·  upgraded · .Builder)*
- `key R_z`:  really ·  where ·  truly ·  most · \n\n ·  FULL ·  saying ·  actually  *(init:  upgraded · -like · -ish ·  pretty ·  DAYS)*
- `query S`:  tamil · _office ·  UserProfile ·  cities ·  evenings ·  freshwater ·  settlements ·  sorrow  *(init:  movie ·  Movie ·  Teens ·  song · Movie)*
- `query S_z`: VILLE ·  tamil · _office · 监 ·  Colony ·  Bair ·  Spart ·  Guatemala  *(init: Movie ·  movie ·  Movie ·  MTV · Love)*
- `query R`: , ·  and · ' · / · -adjust · -m · . · -g  *(init:  Adventure · Adventure ·  adventure ·  Loft ·  Quarter)*
- `query R_z`: , · -m · / · . · -g · -in · -adjust · /re  *(init:  Adventure ·  Loft · Adventure ·  adventure · Arc)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  does binary options brokers make money⏎⏎Instant⟦ payments⟧  →   options brokers make money⏎⏎Instant⟪ payments⟫⏎⏎  (0.69, h7)
-  hence the similar title.smoke⏎⏎Pred⟦ator⟧  →  ⟪Pred⟫ator  (0.31, h6)
-  blog post I argued that after decades of⟦ debate⟧  →  ⟪Say⟫ it  (0.40, h6)
- 2015 Portland, OR⏎⏎Center for⟦ Problem⟧  →  ⟪201⟫5  (0.51, h7)
-  Store Concepts Paper FIN 571 Guillermo⟦ Furniture⟧  →  ⟪Gu⟫ill  (0.58, h6)
-  21 Minutes ago!⏎⏎The Fiery⟦ Cross⟧  →  ery Cross by Diana Gabald⟪on⟫ Online  (0.69, h6)

#### L4 kv3 c17 (head h6) — work 0.046, rate 0.453 | cos(k, init)=0.21, cos(q, init)=0.19, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`: nThe · .The · :The · .…\n\n · ===========\n ·  Thesis · THE · >The  *(init:  printing ·  collisions ·  sieve ·  bricks ·  complains)*
- `key S_z`: tbody · .…\n\n · ===========\n ·  >>\n\n · ------\n\n ·  Thesis · 」\n\n · NEWS  *(init:  sieve ·  printing · isman · encryption ·  complains)*
- `key R`:  really ·  saying ·  he ·  where ·  FULL · \n\n ·  truly ·  actually  *(init: hir · .\n\n ·  hur · vard · eroon)*
- `key R_z`:  really · \n\n ·  where ·  truly ·  most ·  says ·  saying ·  FULL  *(init:  hur · .\n\n ·  However · vard ·  :)\n\n)*
- `query S`:  a ·  an · ”) · ） · ']) ·  A ·  the ·  they  *(init:  frustration · .But · .).\n\n ·  frustrated · loon)*
- `query S_z`: ) ·  a ·  - · ] · : · - · / · >  *(init: loon · .shtml · 関 · ullet · .But)*
- `query R`:  kind ·  KIND ·  theirs ·  things · OTO · thin ·  shortest · aviest  *(init: ego · alars ·  affirmative · aba ·  wondering)*
- `query R_z`:  KIND · ə · _geom · _CP · ooo · ,),\n ·  kind · _js  *(init:  wondering ·  whenever ·  affirmative · alars ·  admittedly)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  5020 Bergen⏎⏎proteome⟦ ⟧  →  ⟪•⟫ E  (0.59, h7)
-  Action, activity and the chance to play⟦⏎⏎⟧  →  ⟪Say⟫ it  (0.75, h7)
-  stress, posture, and exercise may help⟦ to⟧  →  ⟪This⟫   (0.63, h7)
-  binary options brokers make money⏎⏎Instant payments⟦⏎⏎⟧  →  up to 92%⏎Minimum⟪ deposit⟫⏎  (0.44, h7)
-  of knowledgeable and passionate fisheries. Fish Watch⟦ is⟧  →  ⟪Tag⟫ Archives  (0.35, h7)
- age and best time to take?⏎⏎Is⟦ there⟧  →  ⟪S⟫oya  (0.55, h7)

#### L4 kv3 c53 (head h6) — work 0.014, rate 0.501 | cos(k, init)=0.24, cos(q, init)=0.43, cos(k, q)=+0.44

**Lens reads (trained; init in parentheses):**

- `key S`:  businesses ·  automobiles ·  Businesses ·  agricultural ·  organisms ·  computers ·  vocational ·  automobile  *(init:  engineering ·  technological ·  engineers · engineering · Engineering)*
- `key S_z`:  homem · .products ·  writeTo · \tREG · _shop ·  Computers · _estimator · achines  *(init:  engineering ·  engineers · Engineering · engineering · otechnology)*
- `key R`: ”\n ·  inputs · ”— ·  Inputs · -using · MLS · Input ·  using  *(init:  engineering ·  Engineer ·  Engineering ·  Engineers · /engine)*
- `key R_z`: -using ·  using ·  inputs ·  relationships ·  Inputs ·  x ·  Relationships ·  graph  *(init:  Engineer ·  engineering ·  Engineering · Engineering ·  Engineers)*
- `query S`:  输入 · VENTORY ·  automobiles ·  sklearn ·  tableName · \tpc ·  salesman · 输入  *(init:  industrial ·  architectural ·  Autodesk · surface ·  semiconductor)*
- `query S_z`:  sklearn · VENTORY ·  输入 · SetColor · 正确 · .Schema · /generated · (samples  *(init:  Autodesk ·  CNC ·  problème · urface ·  manufact)*
- `query R`:  {}. · nex ·  records · mons · hausen · ificial · iens · ilia  *(init:  engineering ·  Engineering · Engineering ·  engineers ·  Engineers)*
- `query R_z`:  {}. · nex · mons · ificial ·  records · iesen · hausen · erais  *(init:  engineering · Engineering ·  Engineering ·  engineers ·  Engineers)*

**Top keys:**

-  the methods depending on available information and the type of⟪ business⟫ and transaction
- ermo has been producing high quality products, mainly chairs⟪ and⟫ tables,
-  to the brain may occur at the time of the⟪ accident⟫, or
-  way for your writing process.⏎⏎The objective of a⟪ business⟫ communicator is
- usions of grandeur with lack of insight. The⟪ patient⟫ gradually progresses
- pest, maybe. In case you are licensed⟪ builder⟫ considering style
-  source of our country’s food. The norm for⟪ farming⟫ fish is
-  levels of product innova- tions in some⟪ sectors⟫.⏎⏎The

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  assurance that the result accurately reflects your company⟦’s⟧  →   that the result accurately reflects your⟪ company⟫’s  (0.10, h6)
-  an interactive relationship among tourists, local businesses⟦,⟧  →   relationship among tourists, local businesses⟪,⟫ and  (0.16, h6)
-  errors and costs while significantly increasing the amount⟦ of⟧  →   consolidating costs as well as⟪ manufacturing⟫.  (0.15, h6)
-  higher levels of product innova- t⟦ions⟧  →   share predicts higher levels of product⟪ innov⟫a  (0.28, h6)
-  full website disclaimer.⏎⏎Calculate your Daily Int⟦ake⟧  →   be relied upon as medical or⟪ dietary⟫ advice  (0.15, h7)
- must keep millions of protein molecules properly functional⟦ and⟧  →   of proteostasis⏎⏎Each⟪ cell⟫   (0.20, h6)

#### L4 kv3 c16 (head h7) — work 0.013, rate 0.575 | cos(k, init)=0.09, cos(q, init)=0.07, cos(k, q)=-0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  suggestions ·  hypocrisy ·  soon ·  caveat ·  pleasures ·  innovation ·  confirm ·  suggestion  *(init: <(), · ACCOUNT · ्र ·  Frog · >Last)*
- `key S_z`: -tank ·  Simulator ·  embedding ·  Callback ·  também ·  validation · ocrisy · _popup  *(init: >Last · <(), ·  QUEST ·  Inches · _exempt)*
- `key R`: : · astro · :\n · :\n\n · nek · , · arde · 's  *(init: anos · uale ·  exchange · ano · uco)*
- `key R_z`: : · astro · :\n · , ·  with ·  regarding · :\n\n · arde  *(init: .sale · anos ·  surrender ·  Moral ·  exchange)*
- `query S`:  a ·  an · ']) · ） · "]) ·  my ·  He ·  A  *(init:  smartphone · _user ·  iq · (dec ·  sneakers)*
- `query S_z`: : · ) · ] · > ·  a ·  - · / · \\  *(init:  smartphone ·  sneakers · .qq · (dec ·  iq)*
- `query R`:  theirs ·  kind ·  KIND · ifs ·  things · afa ·  ifs · ones  *(init: obox ·  privately ·  verbally ·  stump · iani)*
- `query R_z`: _js · afa ·  KIND · _geom · ---------------------------------------------------------------------------- ·  ifs · ooo ·  peoples  *(init:  privately ·  verbally ·  pen · obox ·  stump)*

**Top keys:**

-  been retweeting as some sort of online performance⟪ art⟫ about the
- ists⏎⏎This article, written curiously in a⟪ cynical⟫ street language
-  often <<⏎⏎Shiritsu Ebisu Chuug⟪aku⟫ – Go
-  series on game writing on Wednesday, yet Chuck Wend⟪ig⟫ has a
-  future, though. Let's talk about the recent⟪ past⟫.⏎⏎So
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
- (2) combine 3 months forecasting and back⟪casting⟫(reverse data
- ."⏎(Entertainment One)⏎⏎There is an infectious⟪ reality⟫ that is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . of rice is Rs. 572⟦.⟧  →  Aptitude - All⟪igation⟫ Or  (0.42, h7)
-  been to brunch at the Blue Moose?⟦ It⟧  →   to brunch at the Blue Moose⟪?⟫ It  (0.79, h7)
-  it, simply to make a better cocktail⟦.⏎⏎⟧  →  , can be a daunting task⟪.⟫ Management  (0.26, h7)
-  is a supplier component and body the fire⟦.⟧  →   supplier component and body the fire⟪.⟫ However  (0.32, h7)
- The American Heritage Dictionary of the English Language⟦⏎⏎⟧  →   Heritage Dictionary of the English Language⟪⏎⏎⟫Who  (0.27, h7)
-  nomination! ⏎⏎Here are the rules⟦:⏎⟧  →  hood of the World Bloggers⟪ Award⟫⏎⏎  (0.37, h7)

### L4 kv4

#### L4 kv4 c81 (head h8) — work 0.032, rate 0.576 | cos(k, init)=-0.01, cos(q, init)=0.12, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably ·  dearly ·  commonplace ·  overwhelmingly ·  firsthand ·  badass ·  ironically ·  amazingly  *(init:  pulls ·  huge ·  pulled ·  pack ·  crates)*
- `key S_z`:  dearly · pathname ·  firsthand ·  simplement ·  commonplace ·  offseason ·  seulement ·  Weinstein  *(init: , ·  crates · ,user · ,arg · ,st)*
- `key R`: ► ·  \xa0 · pte ·  » · OST · mage ·  supposed · Experiment  *(init: gie · king · ug · ls · land)*
- `key R_z`: ► ·  xo · _ns · -js ·  Restoration ·  \xa0 ·  belong ·  clap  *(init: king · strt · gie · ug · CKER)*
- `query S`:  a ·  an ·  they ·  H · 'm ·  my ·  He ·  At  *(init: Gre · erguson · Trigger · vk ·  turf)*
- `query S_z`:  M ·  to ·  of ·  a · to ·  - ·  H · s  *(init: vk · , · erguson ·  meget · Gre)*
- `query R`:  kind ·  things ·  KIND ·  ifs ·  kinds · eron · ones · ils  *(init: INGS · king · aging · /he · young)*
- `query R_z`:  ifs ·  KIND · _geom ·  kind · <v ·  logical ·  things · tems  *(init: king · upper · aging · young · INGS)*

**Top keys:**

-  governments, is in the midst of a data re⟪naissance⟫. For
-  shocked or stunned you? Probably you were under the⟪ influence⟫ of a
-  helping Haiti have focused on large programs and government intervention⟪.⟫ My experience
- ated to make headlines and causing widespread damages to enterprises⟪.⟫ The truth
-  they typically carry large sums of money and other valu⟪ables⟫. Second
-  Migration', as I don't see how PHP fits⟪ into⟫ the equation
- Increased behavioral deterioration occurs and the person may be believed⟪ to⟫ have a
-  was removed from many cocktails was due to some bad⟪ publicity⟫. At

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you’ve ever been poor, you know⟦ that⟧  →   ever been poor, you know⟪ that⟫ IKE  (1.00, h8)
-  is small, can be a daunting task⟦.⟧  →  , can be a daunting task⟪.⟫ Management  (0.97, h8)
-  couple, who happen to have intellectual disabilities⟦.⏎⏎⟧  →   who happen to have intellectual disabilities⟪.⏎⏎⟫Gab  (1.00, h8)
-  have focused on large programs and government intervention⟦.⟧  →   on large programs and government intervention⟪.⟫ My  (0.99, h8)
-  tariffs on $3 billion of US imports⟦.⟧  →   $3 billion of US imports⟪.⟫ The  (1.00, h8)
-  that Colombia becomes the regional hub for operations⟦.⟧  →   becomes the regional hub for operations⟪.⟫ On  (1.00, h8)

#### L4 kv4 c68 (head h8) — work 0.029, rate 0.578 | cos(k, init)=0.09, cos(q, init)=0.15, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably ·  commonplace ·  overwhelmingly ·  desperately ·  dearly ·  badass ·  amazingly ·  supposedly  *(init: rome · illi · ри · acier · izar)*
- `key S_z`:  simplement ·  commonplace · pathname ·  dearly ·  firsthand ·  paperback · existent ·  offseason  *(init: ly · ome · ive · ious · rome)*
- `key R`: ► · 稿 ·  \xa0 · \u200c ·  » · Experiment · OST · \xa0  *(init: xic · akis · eto · otto · ount)*
- `key R_z`: ► · _ns · \u200c · Experiment ·  \xa0 · -js · 稿 ·      *(init: xic · onal ·  impost ·  cocos · ounding)*
- `query S`:  fullName ·  innovate · AuthService ·  sorrow ·  evenings ·  vieux ·  tamil ·  inventions  *(init:  Bulgaria ·  butterfly ·  jewellery ·  hypocrisy ·  gigantic)*
- `query S_z`:  fullName · intval · AuthService · UpdateTime ·  automat ·  tamil · VILLE · FullName  *(init:  whims ·  pixmap ·  butterfly ·  fruity ·  Hydra)*
- `query R`:  and · ' · , · heet · -adjust · /re · -m · [  *(init: -like · (ph · ès ·  after · ruc)*
- `query R_z`:  and · -m · /re · ' · , · /s · -adjust · /ex  *(init:  after · (ph ·  with · -like · ruc)*

**Top keys:**

-  governments, is in the midst of a data re⟪naissance⟫. For
-  shocked or stunned you? Probably you were under the⟪ influence⟫ of a
-  was removed from many cocktails was due to some bad⟪ publicity⟫. At
-  they typically carry large sums of money and other valu⟪ables⟫. Second
- ment For LinkedIn's Endorsements⏎⏎David Berk⟪owitz⟫ is vice
- ated to make headlines and causing widespread damages to enterprises⟪.⟫ The truth
-  cheap political point. Below represent some I'm aware⟪ of⟫:⏎⏎1
-  Migration', as I don't see how PHP fits⟪ into⟫ the equation

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of the group’s worst singers at the⟦ forefront⟧  →   group’s worst singers at the⟪ forefront⟫,  (1.00, h8)
-  and ignorance. And there's always a⟦ loophole⟧  →  . And there's always a⟪ loophole⟫ out  (1.00, h8)
-  such as your business quickly scans the blog⟦osphere⟧  →   your business quickly scans the blog⟪osphere⟫ of  (1.00, h8)
-  walking, e.g. drivers, assembly⟦ line⟧  →   e.g. drivers, assembly⟪ line⟫ workers  (1.00, h8)
- ism and psychotherapy⏎⏎Four Noble Truth⟦s⟧  →   psychotherapy⏎⏎Four Noble Truth⟪s⟫⏎  (0.94, h8)
-  rather than go through all the nitty⟦ gritty⟧  →   go through all the nitty⟪ gritty⟫,  (1.00, h8)

#### L4 kv4 c47 (head h8) — work 0.018, rate 0.456 | cos(k, init)=0.20, cos(q, init)=0.33, cos(k, q)=+0.41

**Lens reads (trained; init in parentheses):**

- `key S`:  Venezuelan · .Bitmap ·  Astros ·  Boris ·  Polyester ·  Deutsche ·  Arbeits ·  NYPD  *(init:  Orlando ·  Manhattan ·  Panda ·  Philips ·  Slovakia)*
- `key S_z`: ulton ·  Arbeits ·  AngularFire ·  Astros ·  Buccaneers · .Bitmap · Palindrome · ideographic  *(init:  Manhattan ·  Orlando ·  Panda ·  Finnish ·  Philips)*
- `key R`:  (< ·  (. ·  (> · /L ·  ( · /C · /ph ·  and  *(init: apore ·  actually ·  Santana · ville · -like)*
- `key R_z`:  ( ·  (. ·  (< · -based · ( ·  (> · /G · -like  *(init:  actually ·  allow ·  effectively · -like ·  Santana)*
- `query S`: \tV · \tb · \tM · [in · (M · \tB · (V · \tr  *(init:  Norway ·  Oman · Fran ·  Nordic · Min)*
- `query S_z`: \tV · [in · \tb · \tM ·  SAL · (M · (V · (res  *(init:  Milano · mans · ylon ·  Portug · Min)*
- `query R`: irs · erial · oriously · op · id · men · less · /P  *(init: stad · shire · /Y · yre · -Y)*
- `query R_z`: /P · -B · op · id · /A ·  / · /G · -C  *(init: -Y ·  lets · -P · -European · -educated)*

**Top keys:**

-  on your internet browser to use the DI calculator.⏎⏎⟪kJ⟫ per day
- as · Mahayana Sutras⏎Vin⟪aya⟫ · Ab
-  a better cocktail.⏎⏎Cocktails like the P⟪isco⟫ Sour and
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
- While it's true that both the starting rotation and⟪ bullpen⟫ have struggled
- .g. blocksMap, datanodeMap,⟪ leases⟫, needed
-  A formal work-up using imaging studies such as s⟪ialog⟫ram,
-  different ways can the letters of the word ‘B⟪LOAT⟫ING’

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  genera that are part of the vast Orch⟦id⟧  →   are part of the vast Orch⟪id⟫ace  (0.70, h8)
- secta⏎Order: Lepid⟦opt⟧  →  ⏎Order: Lepid⟪opt⟫era  (1.00, h8)
- . They have about thirty 50-foot⟦ hook⟧  →   have about thirty 50-foot⟪ hook⟫-and  (0.99, h8)
-  simply to make a better cocktail.⏎⏎C⟦ock⟧  →   the use of egg whites in⟪ cocktail⟫ recipes  (0.46, h8)
- 8,700 kilojoules (⟦kJ⟧  →   to use the DI calculator.⏎⏎⟪kJ⟫ per  (0.37, h8)
- ⏎⏎Several valuation methods are commonly used.⟦ Val⟧  →   business owners need to know about⟪ valuation⟫⏎⏎  (0.31, h8)

#### L4 kv4 c98 (head h9) — work 0.014, rate 0.557 | cos(k, init)=0.24, cos(q, init)=0.05, cos(k, q)=-0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  epub ·  Pou ·  fluffy ·  scri ·  Scri · \tcol ·  jac ·  astro  *(init: .There · There · Entre · ENER · Tem)*
- `key S_z`:  epub ·  Pou ·  Scri ·  Cro ·  Maur ·  sple ·  sopr ·  Suffolk  *(init: .There · There · Entre ·  There ·  Themes)*
- `key R`: ton ·  Meanwhile · beer · tre · usted · aston ·  ain · ging  *(init:  downside · con · ides · -Ch ·  PY)*
- `key R_z`:  Meanwhile · 345 · tre · -st ·  mpl ·  autres · aston ·  Could  *(init:  PY · -Ch ·  downside · con ·  imperfect)*
- `query S`:  a ·  In ·  an ·  A ·  O · ِ ·  the ·  H  *(init:  essentials ·  specifics ·  insights · ís ·  Foundations)*
- `query S_z`:   · e · a · - ·    · td · o ·  S  *(init: ís · dis ·  guise ·  digs ·  Foundations)*
- `query R`: thin · ether · rog · ooo ·  theirs · ses ·  hers · tl  *(init:  —\n\n ·  isn · arde ·  aside ·  we)*
- `query R_z`: ooo ·  jb · ether · thin · ft · verts · mins · tl  *(init:  isn ·  we ·  doesn · arde · _NOTE)*

**Top keys:**

- FI 211 Oct / Nov 2009⏎⏎⟪Pin⟫ It⏎⏎
-  dissemination of highly similar but nonidentical clones.⏎⏎⟪G⟫upta
-  Albany, SUNY⏎Site Menu ▼⏎⏎⟪Cr⟫imes Against
-  trash, rubbish, refuse and hockey excrement.⏎⏎⟪Le⟫afl
-  solar masses at the center of our Milky Way.⏎⏎⟪St⟫ellar black
- , however, can cause serious complexes in males.⏎⏎⟪de⟫ca cycle
- al cortex.⏎⏎Preclinical studies in animal models involving⟪ b⟫brokers
- , we saw over 500 million customers of the⟪ Mar⟫riot hotels

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .onishchenko@uib.no⏎⟦ ⟧  →  ⟪•⟫ E  (0.86, h9)
-  m automnnunity Clm Immunol⟦ Immun⟧  →  nnunity Clm Immunol⟪ Immun⟫opath  (0.98, h8)
-  do it!' and then it happened".⟦ ⟧  →  ⟪"This⟫ all  (0.43, h9)
-  as a building a rail line from Port⟦ ⟧  →  ⟪Ay⟫iti  (0.34, h9)
-  and athletic achievements. Additionally, the res⟦-⟧  →  ⟪Restaurant⟫ Development  (0.40, h9)
-  still there) ?⏎⏎⏎⏎⏎⏎⏎A person spends⟦ ⟧  →  ⟪A⟫pt  (0.35, h9)

### L4 kv5

#### L4 kv5 c127 (head h10) — work 0.040, rate 0.431 | cos(k, init)=0.05, cos(q, init)=-0.01, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`: tbody · .…\n\n · .The · nThe · @\n\n · >The · The · 」\n\n  *(init: Second · だ · skb ·                 · .We)*
- `key S_z`: tbody · .…\n\n · ！” · ="">\n · @\n\n · >\n\n\n\n · 」\n\n · ？”  *(init: だ ·                 · skb · ция · ccess)*
- `key R`:  really ·  said · opr · kit · ”\n\n ·  he ·  saying ·  Moon  *(init: oud · aidu ·  subsystem ·  issue · aims)*
- `key R_z`:  said ·  literally ·  says ·  Moon ·  really ·  that · \n\n ·  Esk  *(init:  shipment ·  issue · /kg ·  issued ·  KM)*
- `query S`:  tamil ·  UserProfile ·  freshwater · _office ·  innovate · \tserver · PopupMenu ·  cities  *(init:  Priority · sj ·  packet ·  hemat · priority)*
- `query S_z`:  tamil · 监 · VILLE · PopupMenu ·  COMPUT · _ENCODE · _SENSOR ·  Bucc  *(init: sj ·  mise · icast ·  hemat · datap)*
- `query R`: , · ' · / · -adjust ·  and · . · -m · -g  *(init: AEA · arger ·  flagship · ROP · .by)*
- `query R_z`: , · / · -m · . · -adjust · ' · -g · /ex  *(init:  very ·  within ·  competent ·  flagship ·  disparity)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  we could face if emissions continue to grow unchecked.⏎⏎⟪The⟫ effects of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.70, h11)
- ⏎Minimum option price⏎⏎How does binary⟦ options⟧  →   option price⏎⏎How does binary⟪ options⟫ brokers  (0.45, h10)
- ⏎⏎Total Cost: $140⏎⏎C⟦ubby⟧  →  ⟪Simple⟫ Adjustable  (0.59, h10)
-  it in terms of ‘potential’, like⟦ promising⟧  →  ⟪Say⟫ it  (0.54, h10)
-  Menu ▼⏎⏎Crimes Against Tour⟦ists⟧  →  �⏎⏎Crimes Against Tour⟪ists⟫⏎⏎  (0.49, h10)
- 2 0 1 4 Each⟦ location⟧  →  0 1 4 Each⟪ location⟫ features  (0.47, h10)

#### L4 kv5 c66 (head h10) — work 0.033, rate 0.429 | cos(k, init)=0.34, cos(q, init)=0.16, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`: .The · tbody · .…\n\n · nThe · >The · The ·  The · @\n\n  *(init:  guesses ·  insects ·  micro · Guess ·  brewing)*
- `key S_z`: tbody · ！” · .…\n\n · ="">\n · @\n\n · ？” · ------\n\n · ("""\n  *(init: Guess ·  brushes ·  guesses ·  brewing ·  micro)*
- `key R`:  said ·  he ·  really · ”\n\n ·  saying · kit ·  Moon ·  where  *(init: \xa0 · .\n\n · \xa0\n · \ufeff\n\n · \xa0\xa0)*
- `key R_z`:  that ·  Moon ·  literally ·  said ·  says ·  where ·  pretty · –  *(init: \xa0 · .\n\n · \ufeff\n\n · . ·  further)*
- `query S`:  a ·  an ·  the ·  A ·  my · ”) · ’m · ）  *(init:  😉\n\n · \n      \n · \t\t\r\n\t\t\r\n · !). ·  🙂\n\n)*
- `query S_z`:  a · ) · > · / · : · ] · - ·  to  *(init:  ;) · \n      \n ·  :-) · \t\t\r\n\t\t\r\n · ?))*
- `query R`:  kind ·  things ·  theirs · afa ·  KIND · ones ·  sorts ·  shortest  *(init: :\n\n ·  unge · ():\n\n · ctors · ":\n\n)*
- `query R_z`: afa · _geom ·  KIND ·  sorts · ə · ooo ·  things ·  kind  *(init: descr · ():\n\n ·  agreed · :",\n ·  Samoa)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  we could face if emissions continue to grow unchecked.⏎⏎⟪The⟫ effects of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  5020 Bergen⏎⏎proteome⟦ ⟧  →  ⟪•⟫ E  (0.56, h10)
-  the Most Ridiculous Thing I’ve⟦ ⟧  →  ⟪Why⟫ “  (0.57, h11)
- , we saw medium to large scale disruption⟦ to⟧  →  ⟪Cy⟫ber  (0.44, h11)
-  binary options brokers make money⏎⏎Instant payments⟦⏎⏎⟧  →  ⟪Gain⟫ up  (0.32, h11)
-  going to mourn Donald Sterling's departure from⟦ the⟧  →   mourn Donald Sterling's departure from⟪ the⟫ NBA  (0.34, h10)
- rielle."⏎(Entertainment One)⏎⏎⟦There⟧  →  ⟪Review⟫:  (0.34, h10)

#### L4 kv5 c15 (head h11) — work 0.015, rate 0.475 | cos(k, init)=0.44, cos(q, init)=0.66, cos(k, q)=+0.47

**Lens reads (trained; init in parentheses):**

- `key S`:  furious ·  dangerous ·  brutality ·  scandals ·  thugs ·  disasters ·  debacle ·  damage  *(init:  bomb ·  vulnerabilities ·  Bomb ·  disasters ·  bombs)*
- `key S_z`:  furious · 异常 ·  Terror ·  brutality · .exception ·  scandals ·  demons ·  paranoid  *(init:  bomb ·  vulnerabilities ·  Bomb ·  bombs · bomb)*
- `key R`:  perpetrated ·  inflicted ·  Severity ·  caused ·  severity · escal ·  retaliation ·  worse  *(init:  deton · fatal ·  deadliest ·  lethal ·  devastating)*
- `key R_z`:  perpetrated ·  caused ·  inflicted ·  blamed ·  escalate · -ca ·  exacerbated ·  fatal  *(init:  deton ·  Prevention · fatal ·  explosives ·  terrorism)*
- `query S`:  dangerous ·  dangers ·  blamed ·  attackers ·  violent ·  severe ·  menacing ·  vicious  *(init:  dangerous ·  threat ·  lethal ·  terrorists ·  violent)*
- `query S_z`:  dangerous ·  Dangerous · >alert ·  attackers ·  impunity ·  dangers · acerb · caught  *(init:  terror ·  victims ·  threat ·  deadliest ·  victim)*
- `query R`: Severity ·  Severity ·  victims · escal ·  severity ·  symptoms ·  perpetrators · ronic  *(init:  victims ·  fatalities ·  Deaths ·  Victims ·  victim)*
- `query R_z`:  victims ·  perpetrators ·  fatalities ·  torment ·  symptoms · Severity ·  Severity · severity  *(init:  victims ·  fatalities ·  Victims ·  Deaths ·  victim)*

**Top keys:**

-  the place of clean air. The house was on⟪ fire⟫!⏎Rec
-  the Middle East, believing that by so doing regional⟪ tensions⟫ would be
-  will always state that the risk of someone getting food⟪ poisoning⟫, or
-  with remarkable acuteness, he described the Nazi⟪ tyranny⟫ and analyzed
- –without an authoritative, trained presence to confront law⟪lessness⟫–we
-  structures causing injury.⏎⏎Types of head injuries:⏎⏎Cont⟪usion⟫ or Conc
-  ¦ Salivary Gland⏎Salivary⟪ Stones⟫⏎⏎Sal
-  the Marriot hotels exposed. As details of the⟪ breach⟫ emerge,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  believing that by so doing regional tensions would⟦ be⟧  →   believing that by so doing regional⟪ tensions⟫ would  (0.88, h11)
- usion or Concussion⏎⏎A contusion⟦ or⟧  →  Types of head injuries:⏎⏎Cont⟪usion⟫ or  (0.34, h11)
- uteness, he described the Nazi tyranny⟦ and⟧  →  ess, he described the Nazi⟪ tyranny⟫ and  (0.54, h11)
-  (e.g., robbery, burglary)⟦ in⟧  →   economic crimes (e.g.,⟪ robbery⟫,  (0.16, h11)
-  the door and got out. The flames⟦ were⟧  →   door and got out. The⟪ flames⟫ were  (0.52, h11)
-  evils that ⏎      lurk inside will⟦ be⟧  →   be ammended so the⟪ evils⟫ that  (0.47, h11)

#### L4 kv5 c20 (head h11) — work 0.013, rate 0.564 | cos(k, init)=0.10, cos(q, init)=0.22, cos(k, q)=+0.32

**Lens reads (trained; init in parentheses):**

- `key S`:  ^= · _estimators ·  生命周期 · .dashboard · cao · <iostream · 수 · (TreeNode  *(init:  scientific · scientific · Calcul ·  calculation ·  numerical)*
- `key S_z`:  ^= · .dashboard · _estimators · .nextToken · _THREADS · 在线 · .Std · .FLOAT  *(init:  scientific · Calcul ·  numerical · scientific ·  Scientific)*
- `key R`: lessly ·  earned ·  ribbon ·  courses · ides ·  since ·  ever · unter  *(init: uses ·  computational · isplay · imbus ·  illustration)*
- `key R_z`:  earned ·  courses ·  ribbon ·  since ·  when · ides · .)\n · -only  *(init:  computational ·  RAM ·  Computational · (cid · uses)*
- `query S`: _color · .setColor · -color · .dashboard · _DIRS ·  impe · _FRAMEBUFFER · akedirs  *(init:  ores ·  banks ·  banking ·  costly ·  fires)*
- `query S_z`: .dashboard · akedirs · .createElement · _DIRS · .setColor · ormap · laden · WINDOWS  *(init: _nbr ·  ores ·  idle ·  sap ·  fires)*
- `query R`:  dev · leri · _cast · lement · azon · atically · !).\n\n · .).\n\n  *(init:  employees ·  projects · xon ·  entrepreneurial ·  compete)*
- `query R_z`: leri ·  Javascript ·  dev · !).\n\n · _cast · !), · ln ·  tracks  *(init:  employees ·  entrepreneurial ·  civic ·  entrepreneurs ·  projects)*

**Top keys:**

-  level — men who could think and act independently.⟪ The⟫ totalitarian system
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  started building stores in St. Louis and Atlanta.⟪ The⟫ markets were
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  and costs while significantly increasing the amount of production.⟪ The⟫ initial costs
-  intelligence operations across the region and control natural resources.⟪ The⟫ US has
-  what else is happening within your astrological chart.⟪ The⟫ emotional response

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  highly qualified assistants even at the lowest level⟦ —⟧  →   Earlier dictators needed highly qualified⟪ assistants⟫ even  (0.43, h11)
- 't look at things from His perspective,⟦ you⟧  →   "If you don't look⟪ at⟫ things  (0.29, h11)
-  your lifetime that inhibit your authentic self is⟦ going⟧  →   then your people, job,⟪ or⟫ places  (0.16, h11)
- 2, then the quantity of water to⟦ be⟧  →  2, then the quantity of⟪ water⟫ to  (0.28, h11)
-  just as much time getting drinks as she⟦ did⟧  →   think she spent just as much⟪ time⟫ getting  (0.50, h11)
-  do that stuff back in the day,⟦ you⟧  →  . You can't do that⟪ stuff⟫ back  (0.20, h11)

### L4 kv6

#### L4 kv6 c73 (head h13) — work 0.048, rate 0.545 | cos(k, init)=0.24, cos(q, init)=0.14, cos(k, q)=+0.49

**Lens reads (trained; init in parentheses):**

- `key S`:  Our · Our ·  our · ’m · \tthe · you ·  You ·  THE  *(init:  the · ...">\n · __))\n · %"),\n · ,),\n)*
- `key S_z`: ”. · ” · ". · ”) · ”, · ”的 · .” · ’S  *(init:  the ·  The · the · The ·  THE)*
- `key R`:  what ·  say ·  those ·  really ·  future ·  things ·  humble ·  basically  *(init:  faces · ses ·  beginning · _faces ·  slightest)*
- `key R_z`:  what ·  it ·  those ·  basically ·  them ·  fairly ·  a ·  one  *(init:  beginning ·  faces · __, · _faces ·  Ark)*
- `query S`:  a ·  an ·  the ·  A ·  they · -the ·  And · And  *(init: perhaps ·  nowhere ·  anywhere ·  perhaps ·  wholly)*
- `query S_z`:  a ·  - ·  to ·  as · - ·  of ·  A · /  *(init: perhaps ·  semi · \tthe · 外 ·  pertaining)*
- `query R`:  theirs ·  ifs ·  kind ·  KIND · rog · thin ·  shortest ·  things  *(init: \n ·  latest · ... ·  we ·  office)*
- `query R_z`:  logical ·  ifs · _geom ·  KIND · ooo · <v ·  reasonable · _js  *(init:  we · \n · ... · ...... · ....)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  Leaf Logo encrusted across his sternum.⟪ The⟫ microscopic media
-  works. It's what we're used to."⏎⏎⟪The⟫ Martell
- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the submandibular gland duct with⟦ the⟧  →  ⟪Select⟫ Page  (0.39, h13)
-  in the series. This book dragged on⟦ and⟧  →  ⟪Read⟫ The  (0.66, h13)
- conditions of proteostasis failure we⟦ ⟧  →  ⟪•⟫ E  (0.40, h13)
-  time, our strategic objectives broadened,⟦ and⟧  →  ⟪The⟫ City  (0.53, h13)
-  stress, posture, and exercise may help⟦ to⟧  →  ⟪This⟫   (0.56, h13)
-  and hacking concern persisted across all industries,⟦ the⟧  →  ⟪Cy⟫ber  (0.06, h13)

#### L4 kv6 c124 (head h12) — work 0.046, rate 0.623 | cos(k, init)=0.13, cos(q, init)=0.15, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  ironically ·  basically ·  supposedly ·  presumably ·  oddly ·  desperately ·  allegedly  *(init: _,\n · (-- · ...\r\n · ,"\n · ."\n\n\n)*
- `key S_z`:  purposely ·  ironically ·  dope ·  btw ·  guts ·  nutshell ·  hopefully ·  uh  *(init: _,\n · (-- · ...\r\n · -by · (_,)*
- `key R`: lä · pta · anka · pod · ″ · OST · ucc · pez  *(init: angel · gone · esity · oz · que)*
- `key R_z`: pod · lä · (an · athroom · Experiment · _pod ·                \n · ayment  *(init: angel · oz · _guess ·  caring ·  PED)*
- `query S`: ’m · 'm ·  a ·  In ·  It ·  an · And ·  A  *(init:  tall ·  tether · veral · (h ·  thinly)*
- `query S_z`: e · a · s · i · o · c · of · b  *(init: _,\n ·  tether · _All · .< · \tcont)*
- `query R`: thin · rog ·  ours · ft ·  theirs · ori ·  yours · sel  *(init: esk · ョ · fte · iyor · ennes)*
- `query R_z`: ft · wd · _else ·  ifs · tems · _js ·  distinctly · )(\n  *(init: esk · ョ · eggies · NodeType · iyor)*

**Top keys:**

- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
-  have not come across a song that IS tied to⟪ the⟫ series and
- cerpted from Nutrition and Mental Illness⏎⏎by⟪ the⟫ late Carl
-  See map.⏎⏎Life cycle[edit]⏎⏎Based on⟪ the⟫ climate in
-  December, we saw over 500 million customers of⟪ the⟫ Marriot
-  of heat-related deaths to continue to grow if we⟪ dont⟫ do something
-  and then it happened". ⏎⏎Two guys from⟪ the⟫ Dallas area
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the LET command. That's right...⟦ the⟧  →  ⟪It⟫'s  (0.39, h12)
-  reviewed themes for NARUTO, but⟦ I⟧  →  ⟪K⟫ur  (0.31, h12)
-  absorbing and integrating new immigrants. At times⟦ the⟧  →  ⟪Ele⟫ven  (0.36, h12)
- , since all living organisms are related,⟦ the⟧  →  ⟪⏎⏎⟫Volume  (0.31, h12)
- )⏎⏎The summer is winding down, and⟦ the⟧  →  ⟪The⟫ Biggest  (0.33, h12)
-  and below-average depression. To specify which⟦ of⟧  →  ⟪Gain⟫ up  (0.49, h12)

#### L4 kv6 c38 (head h12) — work 0.039, rate 0.628 | cos(k, init)=0.32, cos(q, init)=0.09, cos(k, q)=-0.00

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  ironically ·  basically ·  desperately ·  oddly ·  presumably ·  purposely ·  guts  *(init:  operate ·  altering ·  circulated ·  foul ·  operates)*
- `key S_z`:  purposely ·  ironically ·  guts ·  dope ·  nutshell ·  hopefully · ize ·  Quickly  *(init:  foul ·  altering ·  ing ·  i ·  circulated)*
- `key R`: lä · pta · anka · OST · pod · ″ · ayment · pez  *(init:  against ·  Mayer · ard · helm ·  alors)*
- `key R_z`: pod · lä · (an · >";\n · athroom ·  boxes · ayment · .Source  *(init:  alors ·  Mayer · helm ·  strike · (est)*
- `query S`:  Recently ·  Interestingly · Nevertheless ·  Nevertheless ·  tomorrow ·  Generally ·  Occasionally · Interestingly  *(init:  operate ·  operates ·  operated ·  utilizes ·  utilize)*
- `query S_z`:  Recently ·  Interestingly ·  obten · Thank ·  positively ·  Occasionally · Nevertheless ·  Immediately  *(init:  utilise ·  utilizes ·  utilized ·  utilize ·  operates)*
- `query R`: , · p · -m · -in · / · ( · /re · -g  *(init:  util · pez · empo ·  various ·  precisely)*
- `query R_z`: -m · , · -in · p · / · /re · -re · /s  *(init: (est ·  precisely ·  vital ·  util ·  various)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  apply to you and calculate:⏎⏎*You must have⟪ javascript⟫ enabled on
- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
-  have not come across a song that IS tied to⟪ the⟫ series and
-  of heat-related deaths to continue to grow if we⟪ dont⟫ do something
- cerpted from Nutrition and Mental Illness⏎⏎by⟪ the⟫ late Carl
-  Alzheimer’s disease and Parkinson’s disease - stem from⟪ the⟫ proteost
-  one is going to mourn Donald Sterling's departure from⟪ the⟫ NBA.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  student for their academic and athletic achievements.⟦ Additionally⟧  →  ⟪Restaurant⟫ Development  (0.39, h12)
-  character as more as side main). ⟦ Listening⟧  →   more as side main). ⟪ Listening⟫ to  (0.22, h12)
-  war start.⏎⏎Us china trade war start⟦Did⟧  →  ⟪﻿⟫Us  (0.47, h12)
-  in the midst of a data renaissance⟦.⟧  →  ⟪The⟫ City  (0.68, h13)
- ca cycle results boldenone⏎⏎An⟦ End⟧  →  ⟪G⟫yn  (0.36, h12)
-  density environments Their person- al and social⟦ consequences⟧  →  ⟪Gain⟫ up  (0.65, h13)

#### L4 kv6 c78 (head h12) — work 0.031, rate 0.627 | cos(k, init)=0.08, cos(q, init)=0.11, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  ironically ·  presumably ·  supposedly ·  basically ·  dope ·  allegedly ·  desperately  *(init: Stack ·  sword ·  blades ·  cock ·  Blade)*
- `key S_z`:  dope ·  ironically ·  purposely ·  nutshell ·  guts ·  hopefully ·  btw · \tthat  *(init:  Ghost · Stack ·  Blade ·  blades · .Stack)*
- `key R`: lä · OST · anka · pta · pod · ″ · ucc ·  neighbourhood  *(init: er · fish · leg · eren · smith)*
- `key R_z`: pod · lä · (an ·                \n · .Source · Experiment · SourceType · .*(  *(init: fish · leg ·  AZ · er · scroll)*
- `query S`: .nickname · ayas · -bot ·  lecturer ·  beetle · _neurons · ToggleButton ·  getHeight  *(init:  cock ·  crashed ·  bombed ·  Ghost ·  Cock)*
- `query S_z`: ToggleButton · _connector · -bot · .nickname · ayas · uales · .instrument ·  getHeight  *(init:  cock ·  bombed ·  Cock ·  rocked ·  dive)*
- `query R`: :\n · :\n\n · .\n\n · : · , ·  in · auce · sville  *(init: iness · smith · ers · hawk · erman)*
- `query R_z`: :\n ·  in · :\n\n · .\n\n · : ·  when · .\n · ,  *(init: 180 · thro · .nn · iness ·  Valley)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
-  See map.⏎⏎Life cycle[edit]⏎⏎Based on⟪ the⟫ climate in
-  December, we saw over 500 million customers of⟪ the⟫ Marriot
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  apply to you and calculate:⏎⏎*You must have⟪ javascript⟫ enabled on
-  in 2009. As an active user of⟪ the⟫ site,
-  a disaster waiting to implode. Put those two into⟪ the⟫ smolder

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 1 is required for nuclear pore complex bi⟦ogenesis⟧  →  ⟪•⟫ E  (0.28, h12)
- ism and psychotherapy⏎⏎Four Noble Truth⟦s⟧  →   psychotherapy⏎⏎Four Noble Truth⟪s⟫⏎  (0.62, h12)
-  china trade war start.⏎⏎Us china trade⟦ war⟧  →  ⟪﻿⟫Us  (0.70, h13)
-  of more than 4 million solar⟦ masses⟧  →  ⟪Saturday⟫,  (0.34, h12)
- . These types are classified as epiphy⟦tes⟧  →   types are classified as epiphy⟪tes⟫ and  (0.33, h12)
-  dead)?⏎From a fan-girl point of⟦ view⟧  →  From a fan-girl point of⟪ view⟫,  (0.45, h12)

### L4 kv7

#### L4 kv7 c107 (head h14) — work 0.043, rate 0.483 | cos(k, init)=0.28, cos(q, init)=0.25, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  ”\n\n · ===========\n · NEWS · Emb ·  Emb · 」\n\n · .''\n\n · .…\n\n  *(init: ]'). · ')]\n · ").\n · )).\n · '))\n)*
- `key S_z`:  ”\n\n · ===========\n · 」\n\n · Publication · NEWS · ？” ·  :\n\n · ！”  *(init: tbody · ]'). · '). ·  ==== · ’.)*
- `key R`:  FULL ·  Young · SPORT · \ufeff\n ·  safest ·  Tus ·  asks ·  scrolled  *(init: installer · #. ·  fierc ·  selves ·  dawn)*
- `key R_z`:  Tus ·  asks · CU ·  tells · SPORT ·  quarters ·  FULL ·  scrolled  *(init: installer ·  dawn ·  fierc ·  virtually ·  Dist)*
- `query S`:  a · ） ·  an · ”) · ] · ']) ·  A · \r\n\t\t\r\n  *(init:  lately ·  Short ·  Earlier ·  arguably ·  recently)*
- `query S_z`: ] · ) · : · > · } ·  a ·  - · /  *(init:  \xad · ──────── · left · &nbsp ·  Earlier)*
- `query R`:  kind ·  KIND ·  shortest · rog · thin · ooo ·  things · ones  *(init: \xa0 · thus · \n\n · : ·  thus)*
- `query R_z`: ooo · ə ·  KIND · _js · /__ · RES ·  shortest · afa  *(init: \n\n · thus · : ·  quarters ·  further)*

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

-  Action, activity and the chance to play⟦⏎⏎⟧  →  ⟪Say⟫ it  (0.69, h14)
-  can we predict what exactly is inherently unpredictable⟦?⏎⏎⟧  →  ⟪Have⟫ you  (0.49, h14)
-  5020 Bergen⏎⏎proteome⟦ ⟧  →  ⟪•⟫ E  (0.56, h14)
-  informed, innovative, and insightful decision-making⟦.⏎⏎⟧  →  ⟪The⟫ City  (0.48, h14)
- , Senior Editor/Tobacco, CSP⟦⏎⏎⟧  →  ⟪What⟫ Are  (0.65, h14)
-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  ⟪Ele⟫ven  (0.44, h14)

#### L4 kv7 c7 (head h14) — work 0.033, rate 0.478 | cos(k, init)=0.09, cos(q, init)=-0.03, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  ”\n\n · NEWS · ===========\n ·  Emb · Emb · .This ·  Inspir ·  Disconnect  *(init: Our ·  Our ·  We · We · .We)*
- `key S_z`:  ”\n\n · NEWS · ===========\n · ？” · MBER · ！” · Publication ·  :\n\n  *(init:  We · We ·  Our · Our ·  we)*
- `key R`:  FULL ·  Tus ·  asks · SPORT · \ufeff\n ·  really · umph · quis  *(init:  ourselves ·  our ·  Our ·  we · Our)*
- `key R_z`:  Tus ·  asks ·  tells ·  most ·  FULL ·  asked ·  says · CU  *(init:  our ·  ourselves ·  We ·  Our ·  we)*
- `query S`:  tamil · _office · Prototype ·  december ·  BACKGROUND ·  Prototype ·  artworks · .YELLOW  *(init:  yourself ·  prosperity ·  themselves ·  ourselves ·  myriad)*
- `query S_z`:  tamil · CellValue ·  więcej · _office · cción ·  BACKGROUND · _SENSOR · .YELLOW  *(init:  themselves ·  yourself ·  equally ·  look ·  Builders)*
- `query R`: , · ' · / · ( · /re · -m · -adjust · .  *(init:  yourselves ·  yourself ·  here ·  lucky ·  ourselves)*
- `query R_z`: , · / · -m · ' · /re · . · ( · /s  *(init:  yourselves · ungen ·  here ·  yourself · .sel)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
- hi ("concentration") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan term
-  talk about some trends we're seeing.⏎⏎On Risk⟪⏎⏎⟫Last quarter
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and order of the community.⏎⏎The American⟦ Heritage⟧  →  ⟪Why⟫ “  (0.47, h14)
- ⏎Minimum option price⏎⏎How does binary⟦ options⟧  →   option price⏎⏎How does binary⟪ options⟫ brokers  (0.64, h14)
- Escherichia coli Cluster Evaluation⏎⏎⟦C⟧  →  ⟪⏎⏎⟫Volume  (0.58, h15)
- Find a Lawyer⏎⏎More Options⏎⏎Donald⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.77, h14)
-  of egg whites in cocktail recipes⏎⏎Raw⟦ eggs⟧  →  ⟪Written⟫ by  (0.51, h14)
-  and farmed seafood, etc.⏎⏎ha⟦ag⟧  →  ⟪Tag⟫ Archives  (0.12, h14)

#### L4 kv7 c117 (head h15) — work 0.026, rate 0.565 | cos(k, init)=0.21, cos(q, init)=0.25, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  basically ·  realistically ·  protects ·  clearly ·  pioneered ·  seemed ·  logically ·  worlds  *(init: cite · DataType ·  attacked ·  emotions ·  exclaimed)*
- `key S_z`:  migrate ·  Were ·  disappears ·  pioneered ·  logically ·  congratulate ·  clearly ·  protects  *(init: cite · !</ · .</ · DataType · .fromString)*
- `key R`:  precisely · mf ·  sequ ·  Cartesian · ään · tres ·  (...) · .edu  *(init: lator · :\n\n · .\n\n ·  About · inem)*
- `key R_z`:  Cartesian ·  precisely ·  THE ·  sequ · mf ·  (...) ·  devoted · .edu  *(init: .\n\n · :\n\n ·  About · "),\n\n · lator)*
- `query S`:  a ·  they ·  an ·  A ·  has ·  this ·  It ·  have  *(init: (). ·  unnecessarily ·  monstrous ·  ""). ·  {}".)*
- `query S_z`:  a ·  to · ) ·  in ·  - ·  A ·  has · s  *(init: (). · _DEFINE · .annotations · """. · .innerHTML)*
- `query R`:  things · ones ·  kind ·  KIND · afa · thin ·  kinds ·  shortest  *(init: :\n\n ·  :\n\n · \xa0 · ():\n\n · ：\n\n)*
- `query R_z`:  KIND · afa ·  things · ones · _geom ·  kind ·  peoples · ə  *(init: :\n\n · ():\n\n · ：\n\n ·  :\n\n · ,\n\n)*

**Top keys:**

-  means not letting mismatched socks get in the way⟪.⏎⏎⟫Wearing
-  facts about sustainable fisheries and farmed seafood, etc⟪.⏎⏎⟫haag
-  of the flowers to identify lilies and orchids⟪.⏎⏎⏎⟫    L
-  much financial news, but what does it all mean⟪?⏎⏎⟫It's
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •
-  include⏎⏎Factors Contributing to Crimes Against Tourists⟪⏎⏎⏎⟫Tourism
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
-  shape, and has tons of space inside the desktop⟪.⏎⏎⟫IKEA

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.88, h15)
- dynamics and control of proteostasis⟦⏎⏎⟧  →  ⟪•⟫ E  (0.69, h15)
- : None⏎    • Labels:⏎⏎⏎     ⟦ I⟧  →  Uploaded⟪ image⟫ for  (0.44, h15)
- , and exercise may help to prevent headaches⟦.⏎⟧  →   exercise may help to prevent headaches⟪.⏎⟫It  (0.61, h15)
- , which are easy enough to live with⟦.⏎⏎⏎⟧  →   are easy enough to live with⟪.⏎⏎⏎⟫Much  (0.62, h15)
-  and especially an obsessive concern with the future⟦.⟧  →   an obsessive concern with the future⟪.⟫ This  (0.64, h15)

#### L4 kv7 c72 (head h15) — work 0.018, rate 0.571 | cos(k, init)=0.09, cos(q, init)=0.16, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  protects ·  basically ·  seemed ·  realistically ·  pioneered ·  operate ·  clearly ·  sensed  *(init: 551 · 387 ·  tested · MessageBox · 580)*
- `key S_z`:  migrate ·  protects ·  properly ·  recognizes ·  pioneered ·  whereby ·  avoids ·  cite  *(init: MessageBox · 551 · Skip ·  MessageBox · 387)*
- `key R`: ään ·  sequ · mf · mall · Browse · bios ·  Cartesian · tres  *(init: aza · aus ·  discre ·  Deal · bdb)*
- `key R_z`:  Cartesian ·  THE · ään ·  sequ · Browse · mf · .edu · agu  *(init:  Deal · aus ·  self · 经 · aza)*
- `query S`:  cornerstone · UpdateTime · _emails ·  BACKGROUND · \tserver ·  fullName ·  obsession · Prototype  *(init:  tolerated ·  agreed · bases ·  designed ·  technologies)*
- `query S_z`: UpdateTime ·  BACKGROUND · _latest · _SENSOR ·  initialValue ·  baseUrl · NSError · .YELLOW  *(init:  PROVIDED · aces · ACES · OUNDS · EXIST)*
- `query R`: , ·  and · ' · ( · . · : · /re · /  *(init:  themselves · lev ·  together ·  into ·  through)*
- `query R_z`: , · . · /re · -m · ( ·  and · / · '  *(init:  themselves ·  appear ·  define · lev ·  through)*

**Top keys:**

-  means not letting mismatched socks get in the way⟪.⏎⏎⟫Wearing
-  facts about sustainable fisheries and farmed seafood, etc⟪.⏎⏎⟫haag
-  flowing.⏎⏎Here's part of that discussion:⏎⏎Q⟪:⟫ In CSP
-  of the flowers to identify lilies and orchids⟪.⏎⏎⏎⟫    L
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
-  much financial news, but what does it all mean⟪?⏎⏎⟫It's
-  confront crime and lawless behavior? Definition of police⟪:⏎⏎⟫A body
- .  I love how sung first in the song⟪ because⟫ she had

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 3):520. doi:10.⟦320⟧  →  520. doi:10.⟪320⟫1  (0.76, h15)
-  structures outside the neocortex or send⟦ projections⟧  →  . These areas that receive projections⟪ from⟫ structures  (0.64, h15)
- Oh boy. Its a disaster 6⟦ games⟧  →  . Its a disaster 6⟪ games⟫ in  (0.93, h15)
-  "favorite" misintepreted⟦ Scripture⟧  →  " misintepreted⟪ Scripture⟫ passages  (0.92, h15)
- 21 Minutes ago!⏎⏎The Fiery Cross⟦ Reviews⟧  →   by Diana Gabaldon Online⟪⏎⏎⏎⏎⟫Title  (0.28, h15)
-  sustainable agriculture, reliable infrastructure, consistent food⟦ sources⟧  →  , reliable infrastructure, consistent food⟪ sources⟫,  (0.42, h15)

### L9 kv0

#### L9 kv0 c20 (head h1) — work 0.060, rate 0.593 | cos(k, init)=0.09, cos(q, init)=0.10, cos(k, q)=+0.00

**Lens reads (trained; init in parentheses):**

- `key S`:  emerges ·  sparkle ·  workspace ·  Deluxe ·  sketch ·  sucker · _supplier ·  glitter  *(init: LEAR · ９ · ('? · _HEADERS · UNC)*
- `key S_z`:  exporters · 166 ·  extractor · drawer · STER ·  Speakers ·  favourites · preci  *(init: LEAR ·  Gilles · (Expected ·  ((' · ((')*
- `key R`:  and · and ·  pity ·  but · OT · :// · advert · but  *(init: л · presence · .Configure ·  presence · /find)*
- `key R_z`:  and · and · OT ·  pity · :// · but ·  antim · -and  *(init: л · .Configure · presence · Configuration · -android)*
- `query S`:  a ·  an ·  his ·  they ·  he ·  her ·  their ·  I  *(init: )). · !). · ]'). · ]). · %).)*
- `query S_z`: " · ) · > · ] · ” · * · () · '  *(init:  []. · !). · *. · %). · .).)*
- `query R`: tas · #: · unto · /from ·  kind · eron · verter · WARDS  *(init:  says ·  seems ·  appears ·  note ·  I)*
- `query R_z`: /__ · paragus · =". · htub · tas · ---------------------------------------------------------------------------- ·  kind ·  KIND  *(init:  seems ·  says ·  appears ·  suggests ·  noted)*

**Top keys:**

- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  a better lifetime chance of dying from accidental drowning (⟪1⟫ in 
- 13(3):520. doi:10.⟪320⟫1/e
-  in 2018, after the Dutch government gave⟪.A⟫ brief guide
- ) lawsuit against the Seattle Seahawks.⏎⏎We said that⟪ the⟫ argument was
- , tulips, onions and the true lilies⟪.⏎⏎⏎⟫    Lily
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  inhibit your authentic self is going to be disrupted under⟪ the⟫ Uranus

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  apart from each other and from other flowers⟦.⏎⏎⟧  →  ⟪The⟫ Difference  (0.70, h1)
-  pulsed-field gel electrophoresis⟦ (⟧  →  520. doi:10.⟪320⟫1  (0.25, h1)
-  5 6 18 Next⏎⟦"⟧  →  ⟪Hell⟫'s  (0.83, h1)
-  so don't let this article discourage you⟦!⏎⏎⟧  →  ⟪Note⟫ from  (0.69, h1)
-  5020 Bergen⏎⏎proteome⟦ ⟧  →  ⟪•⟫ E  (0.79, h1)
- , and exercise may help to prevent headaches⟦.⏎⟧  →  ⟪This⟫   (0.67, h1)

#### L9 kv0 c77 (head h1) — work 0.059, rate 0.591 | cos(k, init)=0.11, cos(q, init)=0.18, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  sparkle ·  emerges ·  workspace ·  Deluxe ·  sketch ·  hinted ·  sucker ·  glitter  *(init: ('* · ('? · (cpu · _HEADERS · ("***)*
- `key S_z`:  exporters ·  extractor · drawer · 166 · STER ·  autos · 266 · Transformer  *(init: ('* · (* · (gs · （ · (env)*
- `key R`:  and · advert · and · :// · peria ·  pity ·  but · OT  *(init: ). · ), · ) · )* · )**)*
- `key R_z`:  and · and · advert · :// · OT ·  pity · peria ·  Atlas  *(init: ). · ), · ) · )* ·  ))*
- `query S`: outfile ·  outfile ·  Guatemala ·  nov ·  nostalgia ·  UserProfile ·  virt ·  december  *(init: (( ·  (( · （ ·  [( ·  （)*
- `query S_z`:  Guatemala · outfile · udson ·  december ·  Hudson · ynchron · Americ ·  Succ  *(init:  (( · (( ·  （ · (([ ·  (!()*
- `query R`: , · ' · \n · ( · [ · 's · \n\n · ’s  *(init: ), · ?). · ). · ?) · ).\n\n)*
- `query R_z`: ( · , · [ · ' · /m · /ex · \n · /re  *(init: ), · ). · ?). · ?) · ).\n\n)*

**Top keys:**

- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  a better lifetime chance of dying from accidental drowning (⟪1⟫ in 
-  in 2018, after the Dutch government gave⟪.A⟫ brief guide
- 13(3):520. doi:10.⟪320⟫1/e
-  inhibit your authentic self is going to be disrupted under⟪ the⟫ Uranus
- ) lawsuit against the Seattle Seahawks.⏎⏎We said that⟪ the⟫ argument was
- , tulips, onions and the true lilies⟪.⏎⏎⏎⟫    Lily
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 0 Bergen⏎⏎proteome d⟦ynamics⟧  →  ⟪•⟫ E  (0.81, h1)
- —March 2007⏎⏎⏎Escher⟦ich⟧  →  ⟪⏎⏎⟫Volume  (0.93, h1)
- us transit.⏎⏎Some common manifestations of ⟦ด⟧  →  ⟪Have⟫ you  (0.60, h1)
-  Think You Want A Solar-Powered Tiny⟦ House⟧  →  ⟪Note⟫ from  (0.77, h1)
- ”⏎⏎Excerpted from Nutrition and Mental⟦ Ill⟧  →  ⟪Thursday⟫,  (0.81, h1)
-  Portland, OR⏎⏎Center for Problem-O⟦rient⟧  →  ⟪201⟫5  (0.81, h1)

#### L9 kv0 c56 (head h0) — work 0.044, rate 0.634 | cos(k, init)=0.05, cos(q, init)=0.10, cos(k, q)=-0.19

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · ]))\r\n · ]\r\n · ()))\r\n · ))\r\n · /")\n · ()))\n · ']]\n  *(init:  }). · ()){\n · )))\n\n\n · '))\n\n\n · '])\n\n\n)*
- `key S_z`: RIC · iska · _Un · _CSR · _CRYPTO · '* · /")\n ·  Ф  *(init: .Simple · .priority ·  assertTrue · eled · .clear)*
- `key R`:  he · sis · same ·  she · cent ·  Worth ·  originating ·  ain  *(init: :",\n · :"\n · :");\n · :")\n · ":\n)*
- `key R_z`: sis · cent · SPA ·  yang · ']}\n ·  agreeing ·  considering ·  descon  *(init: :");\n · :"\n · :")\n · :",\n · :)*
- `query S`: outfile ·  outfile ·  evenings ·  glitter ·  cornerstone ·  mundane ·  misunderstood ·  tonight  *(init:  vendors ·  originate ·  extremes ·  exotic ·  speculated)*
- `query S_z`: станов · outfile ·  Lookup ·  outfile ·  CORPOR · UpdateTime · udson ·  december  *(init:  wildcard · Wildcard ·  originate ·  starters ·  gentleman)*
- `query R`: [ · , · ( · ' · /m · 's · ’s ·  and  *(init: :\n · :\n\n · : · :" · :.)*
- `query R_z`: ( · [ · /m · , · -m · /s · " · %  *(init: :\n · : · :" · :\n\n ·  namely)*

**Top keys:**

-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  to ensure an increase in value or economic efficiency for⟪ the⟫ company.
-  Leaf Logo encrusted across his sternum.⟪ The⟫ microscopic media
-  who is unwilling to work shall not eat.' "⟪ --⟫ 2
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  nits to pick:⏎⏎  1. For⟪ the⟫ love of
-  to a villain. She creates the central conflict in⟪ the⟫ film when

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . It's a buffet, plus o⟦me⟧  →  ⟪Wednesday⟫,  (0.83, h0)
- us transit.⏎⏎Some common manifestations of ⟦ด⟧  →  ⟪Have⟫ you  (0.81, h0)
-  Test is 1hr duration.⏎Start⟦ Test⟧  →  ⟪A⟫pt  (0.83, h0)
- this wiki⏎Add New Page⏎⏎Ad⟦ blocker⟧  →  ⟪Arm⟫chair  (0.87, h0)
-  At times the two countries have 'ag⟦reed⟧  →  ⟪Ele⟫ven  (0.74, h0)
-  Their person- al and social consequences.⟦ CHAPTER⟧  →  ⟪Gain⟫ up  (0.70, h0)

#### L9 kv0 c14 (head h0) — work 0.037, rate 0.634 | cos(k, init)=0.01, cos(q, init)=0.05, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · ]))\r\n · ))\r\n · ]\r\n · ()))\r\n · ")\r\n · ))\n\n · ()))\n  *(init: \\xf · /node ·  Tut ·  shuffle · –and)*
- `key S_z`: RIC · iska · _CSR · '* · _Un · ennis · =".$ · iostream  *(init: rapped · \\xf · olia · /node · 移到)*
- `key R`:  he · sis ·  she · same ·  considering · mony ·  originating · liches  *(init: ",( · \'," · vore · hol · UNT)*
- `key R_z`: sis ·  considering · SPA ·  yang · cent ·  agreeing ·  descon · ']}\n  *(init: ",( · ivet · \'," · how ·  convict)*
- `query S`:  a ·  an ·  their ·  his ·  her ·  the ·  they ·  its  *(init:  operating ·  possessions ·  successful ·  operate ·  Buildings)*
- `query S_z`: " · е · ” · ’ · a ·  a · ' · )  *(init:  advis ·  authored ·  Buildings ·  recipients ·  Productions)*
- `query R`: /from ·  kind · tas · vara · verter ·  KIND · ″ ·  sheer  *(init:  using ·  Using ·  based ·  due ·  relying)*
- `query R_z`:  kind ·  KIND · /from · verter · tas · vara ·  sheer · htub  *(init:  using ·  Using ·  based ·  USING ·  relying)*

**Top keys:**

-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  who is unwilling to work shall not eat.' "⟪ --⟫ 2
-  to ensure an increase in value or economic efficiency for⟪ the⟫ company.
-  Leaf Logo encrusted across his sternum.⟪ The⟫ microscopic media
-  center of our Milky Way.⏎⏎Stellar black holes⟪⏎⏎⟫In theory
- ist'. Besides what does it matter to you?"⏎⟪The⟫ man chuckled
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the community.⏎⏎The American Heritage Dictionary of⟦ the⟧  →  ⟪Why⟫ “  (0.67, h0)
-  draft choice should slide off like water off⟦ a⟧  →  ⟪Wednesday⟫,  (0.78, h0)
-  like the time he refused to rent apartments⟦ to⟧  →  ⟪Skip⟫ to  (0.76, h0)
- Predator of Flame⏎⏎Laura awoke⟦ to⟧  →  ⟪Pred⟫ator  (0.75, h0)
- with this genre right now. Any⟦ ⟧  →  ⟪This⟫ blog  (0.64, h0)
-  caused by a lack of Vitamin B3⟦ (⟧  →  ⟪Thursday⟫,  (0.58, h0)

### L9 kv1

#### L9 kv1 c63 (head h3) — work 0.045, rate 0.623 | cos(k, init)=0.22, cos(q, init)=0.00, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  onstage ·  kinda ·  awhile ·  nowadays ·  imagining ·  meanwhile ·  astounding ·  afterwards  *(init:  mostly ·  murky ·  oddly ·  amid ·  roam)*
- `key S_z`: VertexUvs · usses ·  jaar ·  ========================================================================= ·  onstage · leting ·  nineteen · avanaugh  *(init:  damit ·  rum ·  refr ·  amid · near)*
- `key R`:  “[ ·  ‘ ·  cap ·  either ·  “ ·  first · —but ·  stocking  *(init: zt · imes ·  met ·  mt ·  ●)*
- `key R_z`:  cap ·  ‘ ·  “[ ·  stocking · —but ·  Poz ·  FIRST · BODY  *(init:  mt · zt · imes · airie ·  ●)*
- `query S`:  a ·  an ·  they ·  his ·  their ·  its ·  her ·  he  *(init:  lingering ·  highlights ·  largely ·  weird ·  mostly)*
- `query S_z`: ) · " · > · ” · >() · ' · - ·  a  *(init:  deserved ·  simplicity ·  lingering ·  suspense ·  worries)*
- `query R`:  kind · ].[ ·  KIND · unto · tas · eron · (),' · rend  *(init:  — ·  on · , ·  where ·  during)*
- `query R_z`:  kind ·  KIND · /] · ]," ·  sort · uv · unto · /__  *(init:  — · , · — ·  on ·  where)*

**Top keys:**

-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  tolerant and kid friendly." Indeed, restaurant operators f⟪nd⟫ing success
-  area is reddish and swollen.⏎⏎Diagnosis of⟪ the⟫ condition is
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
- , local businesses, and host governments and communities.⟪1⟫ It is
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Action, activity and the chance to play⟦⏎⏎⟧  →  ⟪Say⟫ it  (0.96, h3)
-  Idol 4 is such a compelling show⟦⏎⏎⟧  →  ⟪Sunday⟫,  (0.79, h3)
-  Cyrus is to Hilary Duff.⏎⏎⟦The⟧  →  ⟪Wednesday⟫,  (0.87, h3)
- iculous Thing I’ve Heard⟦⏎⏎⟧  →  ⟪Why⟫ “  (0.90, h3)
- . Escherichia coli Cluster Evaluation⟦.⟧  →  ⟪⏎⏎⟫Volume  (0.73, h3)
-  the vari- ables described above in⟦ the⟧  →  ⟪Gain⟫ up  (0.65, h3)

#### L9 kv1 c96 (head h3) — work 0.045, rate 0.614 | cos(k, init)=0.15, cos(q, init)=0.16, cos(k, q)=-0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  onstage ·  kinda ·  awhile ·  haha ·  imagining ·  nowadays ·  astounding · Interestingly  *(init:  undergraduate ·  influenced ·  incorporation ·  sophistication ·  usefulness)*
- `key S_z`: VertexUvs · ormsg ·  jaar ·  ========================================================================= ·  onstage · usses · osas · leting  *(init:  dissatisfaction ·  dependence · employment ·  incorporation ·  undergraduate)*
- `key R`:  cap ·  “[ ·  ‘ ·  either ·  “ · —but ·  stocking ·  even  *(init: nero · their · ency · They · listen)*
- `key R_z`:  cap ·  stocking · —but ·  ‘ ·  “[ · ichte ·  Buddy ·  totally  *(init: nero · listen ·  Garr · https ·  Hawkins)*
- `query S`:  nostalgia ·  Québec ·  sophistication ·  evenings ·  migrants ·  Municip ·  nov ·  UserProfile  *(init:  anymore ·  nowadays ·  makeover ·  dangerously ·  responsibility)*
- `query S_z`: 监 · udson ·  Succ ·  Suk ·  december ·  migrants ·  Municip ·  Guatemala  *(init:  remake ·  goodbye ·  beforehand ·  responsibility · gpu)*
- `query R`: ' · , · [ · ( · 's · /re · $ ·  and  *(init: \n\n · .\n\n · . · :\n\n · ;)*
- `query R_z`: ' · ( · [ · /m · , · $ · /re · /s  *(init: . · .\n\n · \n\n · .\n · ;)*

**Top keys:**

-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually
-  area is reddish and swollen.⏎⏎Diagnosis of⟪ the⟫ condition is
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
- 's LinkedIn profile, which has several dozen endorsements.⟪ The⟫ top four
-  app can also display videos on HD TVs, allowing⟪ the⟫ user to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- —March 2007⏎⏎⏎Escher⟦ich⟧  →  ⟪⏎⏎⟫Volume  (0.99, h3)
-  Portland, OR⏎⏎Center for Problem-O⟦rient⟧  →  ⟪201⟫5  (0.95, h3)
-  2. HADOOP-126⟦9⟧  →  ⟪Uploaded⟫ image  (0.90, h3)
-  in "Gabrielle."⏎(Ent⟦ertainment⟧  →  ⟪Review⟫:  (0.97, h3)
- oshiki Volume 1⏎⏎Part-T⟦iming⟧  →  ⟪Chapter⟫   (0.82, h3)
-  course⏎⏎With the enthusiastic support of the⟦ Saskatchewan⟧  →  ⟪Canadian⟫ high  (0.92, h3)

#### L9 kv1 c22 (head h2) — work 0.025, rate 0.503 | cos(k, init)=0.17, cos(q, init)=0.15, cos(k, q)=-0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  Hait ·  ship ·  Sharks ·  church · The ·  shark ·  earthquakes ·  tanks  *(init:  nonexistent ·  oneself ·  none · -existent ·  whatsoever)*
- `key S_z`:  Hait ·  earthquakes ·  ship ·  Sharks ·  shark ·  amigo ·  Trout · ろ  *(init:  nada ·  none · none · OrDefault · exact)*
- `key R`: ير · gate · thus ·  ainsi · zw · ugh · ös · oy  *(init: yssey · continent · @mail · akes · crest)*
- `key R_z`: ير · thus · gate ·  ainsi · iks · zw · .retrieve ·  aj  *(init: continent · . · @mail · yssey · crest)*
- `query S`:  strife ·  virt ·  melodies · outfile ·  evenings ·  visas ·  inventions ·  migrants  *(init:  lots ·  endless ·  daily ·  nighttime ·  nonexistent)*
- `query S_z`: 监 ·  strife · outfile ·  Guatemala · atemala ·  Spart ·  migrants ·  spy  *(init:  tenth · .NULL ·  east ·  Thousand ·  CITY)*
- `query R`: , · /re · \n · /ex · /m · ' · /g · /s  *(init: \n ·  affairs · ously · igu ·  disturbances)*
- `query R_z`: , · /m · /ex · /re · /f · /g · /s · /p  *(init: \n · ized ·  affairs · ais · (ROOT)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  light and red and yellow eating up the walls around⟪ her⟫. To
-  means not letting mismatched socks get in the way⟪.⏎⏎⟫Wearing
-  person they look up to". ⏎⏎Tru⟪ Def⟫ has been
-  chance to play⏎⏎5669463776_afe⟪945⟫920c
-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  This is not going to get any better anytime soon⟪.⏎⏎⟫Vesa
-  Hall on wheels...⏎⏎It's almost as if Taylor⟪ Hall⟫ is to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  achieve great heights beyond imagination. Tru⟦ Def⟧  →   heights beyond imagination. Tru⟪ Def⟫ and  (0.93, h2)
-  for forecasting? http://www.spider⟦financial⟧  →  ? http://www.spider⟪financial⟫.com  (0.90, h2)
-  this rate he's going to become the⟦ Peyton⟧  →   he's going to become the⟪ Peyton⟫ Manning  (0.81, h2)
-  Menu ▼⏎⏎Crimes Against Tour⟦ists⟧  →  �⏎⏎Crimes Against Tour⟪ists⟫⏎⏎  (0.78, h2)
- , but a place like Chuck E.⟦ Cheese⟧  →   a place like Chuck E.⟪ Cheese⟫'s  (0.89, h2)
-  I know. Everyone is living together at⟦ Fraser⟧  →  . Everyone is living together at⟪ Fraser⟫'s  (0.86, h2)

#### L9 kv1 c122 (head h2) — work 0.017, rate 0.500 | cos(k, init)=0.11, cos(q, init)=0.02, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  Hait · The ·  The ·  water ·  ship · nThe ·  earthquakes ·  church  *(init:  unbearable ·  undeniable ·  arguably ·  allegedly ·  manifested)*
- `key S_z`:  Hait ·  earthquakes · dry ·  Trout · wood ·  ship · water ·  EMP  *(init:  unbearable ·  sacrifices · necessary ·  altar ·  decrypted)*
- `key R`: gate · ير · zw · thus · ugh · oy · ène · sto  *(init: ''\n ·  Sob · ains · .wait ·  satisf)*
- `key R_z`: gate · ير · thus · idding · zw ·  NF ·  aj · ène  *(init:  Sob · .wait · .after · ''\n · /frontend)*
- `query S`:  a ·  an ·  their ·  his · ) ·  they ·  her · ]  *(init: );\n\n\n\n · \n\n\n\n\n\n\n\n ·  narrative ·  narratives ·  }\n\n\n\n)*
- `query S_z`: ) · " · > · () · ” · \\) · ] · *  *(init:  inputStream ·  Plot · \ttarget · (Event · .event)*
- `query R`: unto · eron · /from ·  kind · tas · ,json · obar ·  KIND  *(init: /story · ously ·  plot ·  coding · /context)*
- `query R_z`: unto · ». ·  KIND · .MONTH · uras · gx · :item · tero  *(init: ously ·  coding · /context · /process ·  Passed)*

**Top keys:**

-  chance to play⏎⏎5669463776_afe⟪945⟫920c
- ⏎Site Menu ▼⏎⏎Crimes Against Tour⟪ists⟫⏎⏎Guide
-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  person they look up to". ⏎⏎Tru⟪ Def⟫ has been
- 6⏎⏎Twenty-Nine Medical Causes of “Sch⟪izophren⟫ia”⏎⏎
- S!!!⏎⏎But i watched elimination episode of srg⟪mp⟫.. OMG
-  both concepts, but a place like Chuck E.⟪ Cheese⟫'s is
-  Hall on wheels...⏎⏎It's almost as if Taylor⟪ Hall⟫ is to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a Lawyer⏎⏎More Options⏎⏎Donald Sterling⟦,⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.63, h2)
-  of:⏎⏎1) "The poor you⟦ will⟧  →   of:⏎⏎1) "The⟪ poor⟫ you  (0.65, h2)
-  soya beans. They have been dubbed⟦ “⟧  →  Soya Isoflav⟪ones⟫⏎⏎  (0.55, h2)
- , restaurant operators fnding success with⟦ the⟧  →   a place like Chuck E.⟪ Cheese⟫'s  (0.46, h2)
-  use of propaganda. Specifically how propaganda is⟦ the⟧  →  ldous Huxley on⟪ propaganda⟫ and  (0.53, h2)
- agandsons8Haag and Sons⟦,⟧  →  andsons8Haag and⟪ Sons⟫,  (0.33, h2)

### L9 kv2

#### L9 kv2 c118 (head h4) — work 0.074, rate 0.711 | cos(k, init)=0.09, cos(q, init)=0.18, cos(k, q)=-0.13

**Lens reads (trained; init in parentheses):**

- `key S`: Residents ·  Remember ·  residents ·  Deluxe · USART ·  Residents ·  USART ·  Luk  *(init:  overclock ·  incompetence ·  deterioration ·  degradation ·  devastation)*
- `key S_z`: USART ·  USART ·  Ramirez · üh ·  Luk · Residents · 919 ·  Fel  *(init:  overturn ·  overclock · classified ·  incompet ·  retention)*
- `key R`: , · ’s ·  This · etime ·  All · 's · hood · ô  *(init: ibilit · osp · both · ibles · itu)*
- `key R_z`: , ·  This · (feature · (re ·  Plenty ·  = · cuda ·  All  *(init: ibilit · osp · Grant · both ·  must)*
- `query S`:  an ·  a ·  An ·  A · An ·  the · 'm ·  At  *(init:  Increasing · Increasing ·  enormous ·  increasing ·  underlying)*
- `query S_z`: َ · ・ · }@ · − ·  \\ · w · "- · >=  *(init: normal ·  controlling ·  reducing ·  diminishing ·  containing)*
- `query R`: rew · /or ·  ..."\n\n ·  ours · tl · rog ·  ..."\n ·  theirs  *(init: ferences · ibilit ·  personal · ieties · -stock)*
- `query R_z`: rew · tl ·  thee · /] · ooo ·  teh ·  ..."\n\n · ]&  *(init: ibilit · ferences · -stock ·  personal · abilit)*

**Top keys:**

-  solution to that in the context of a short (⟪ish⟫) blog
-  vintage-era hockey. What-the-#@!%⟪#⟫ is prime
- 3?⏎⏎⏎⏎⏎⏎⏎How is my father’s wife’s⟪ grandfather⟫’s only
- 3201/eid1303.041085.⏎⟪APA⟫ Johnson,
-  test the efficacy of such vac- cines have⟪ how⟫ does binary
-  Main Page⏎⏎Chapter 5: My First Sort⟪ie⟫⏎⏎We
-  6 18 Next⏎"yep news⟪ tower⟫. but
- . S. delegation to the discussions, slated for⟪.Ch⟫ina immediately

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Intake Calculators.⏎⏎The Australian Food⟦ and⟧  →  ⟪Learn⟫ About  (0.91, h4)
-  relevant here.⏎⏎5 will be added to⟦ the⟧  →  ⟪Gain⟫ up  (0.89, h4)
-  easy to promise a solution to that in⟦ the⟧  →  ⟪Say⟫ it  (0.81, h4)
- . When all the other things are on⟦ the⟧  →  ⟪Home⟫ Ren  (0.89, h4)
- ugaku — solarblade @ 6⟦:⟧  →  ⟪K⟫ur  (0.94, h4)
-  to launch long-promised punitive measures against⟦ $⟧  →  ⟪﻿⟫Us  (0.93, h4)

#### L9 kv2 c77 (head h4) — work 0.064, rate 0.799 | cos(k, init)=0.11, cos(q, init)=0.12, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`: ,int · ,it ·  Retorna ·  tub · _top · _routes · _int · _friend  *(init: ewise ·  era · eties · emie · aa)*
- `key S_z`: ,int · apot · _top · _values ·  Retorna · _pot · ukt · oute  *(init: ewise · eties · ese · eries · emies)*
- `key R`:  her ·  off · olo · hev · /ex ·  his · \n · \r\n  *(init: alla · edic · alle · aca ·  science)*
- `key R_z`:  off · olo ·  flower · hev · /ex ·  animal ·  COLLECTION ·  her  *(init: edic · (Media · alla ·  modeled · 科)*
- `query S`:  their ·  some ·  also ·  things ·  have ·  its ·  has ·  having  *(init:  establishes ·  centers ·  centres ·  Da ·  characteristics)*
- `query S_z`:  some ·  there ·  have ·  their ·  themselves ·  having ·  has ·  also  *(init: xea ·  centers ·  Erica ·  rosa ·  centres)*
- `query R`:  either · ered ·  both ·  those ·  more · lei · /generated · ints  *(init: ' · ́ · ž · icht · iling)*
- `query R_z`:  either · ered ·  both ·  more ·  un · /generated ·  fine ·  closely  *(init: ' · ž · icht · iling · ği)*

**Top keys:**

-  the efficacy of such vac- cines have how⟪ does⟫ binary options
-  students of a class is recorded as 54 K⟪gs⟫., 
-  come to talk about how to earn cryptocurrencies, fire⟪wood⟫.⏎⏎⏎2
-  Guillermo’s distributors. One of Guillermo’s⟪ competitors⟫ currently only
-  For example, if you are pregnant or breast-⟪feeding⟫, there
-  of us who are data custodians, stew⟪ards⟫, and
-  investigative efforts (1). However, whether the sub⟪clusters⟫ shown by
-  my clothes, and I head towards Fureai⟪ Park⟫.⏎⏎Confirm

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  used to run back tests over. Those⟦ are⟧  →  ⟪Take⟫ the  (0.80, h4)
- 3, 2013)⏎⏎The summer⟦ is⟧  →  ⟪The⟫ Biggest  (0.91, h4)
-  news tower. but looks like someone already⟦ is⟧  →  ⟪Hell⟫'s  (0.89, h4)
-  but I have not come across a song⟦ that⟧  →  ⟪K⟫ur  (0.73, h4)
-  Maier et al provides a window on⟦ this⟧  →  ⟪Gain⟫ up  (0.87, h4)
-  out that this solar tiny house article is⟦ probably⟧  →  ⟪Note⟫ from  (0.80, h4)

#### L9 kv2 c119 (head h4) — work 0.061, rate 0.683 | cos(k, init)=0.12, cos(q, init)=0.16, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`:  murky ·  exotic ·  mundane ·  emotionally ·  Scandinavian ·  foreign ·  humorous ·  futuristic  *(init:  researched ·  experimented ·  researchers ·  researching ·  experimentation)*
- `key S_z`: ediator · Expiration ·  Colonial · ubishi ·  Emerald ·  colonial ·  Maced ·  Henrik  *(init:  experimented ·  disappeared ·  collaborated ·  residences ·  executed)*
- `key R`:  whose ·  which · which ·  belonging · aside · \u200b\n\n ·  Whoever · whose  *(init:  sang · ser ·  .\n\n ·  Gio · .what)*
- `key R_z`: aside ·  Whoever ·  whose ·  which ·  needing ·  preferring ·  exploiting ·  possessing  *(init:  .\n\n · .what · .sat · "))\n\n ·  sang)*
- `query S`:  blob ·  lite · spirit ·  yahoo ·  staple ·  heavy ·  orb ·  troll  *(init:  redevelopment ·  competitiveness ·  countryside · pageTitle ·  ecosystems)*
- `query S_z`:  union · Poster ·  Erot · _standard ·  yahoo · _hom · igidBody · _REUSE  *(init:  countryCode · _capabilities ·  defaultValue · _cleanup · ParameterValue)*
- `query R`:  and ·  or ·  vs ·  versus · -of · /non ·  themselves · /de  *(init: quets · qua · quence · \n\n · stime)*
- `query R_z`:  or ·  and · /non ·  versus · -of ·  vs · /st · /l  *(init: quence · . · quets · NEW · qua)*

**Top keys:**

-  important issues regarding molecular profiling as an epidemiologic tool⟪ (⟫1).
- .2 million visitors to the nation each year.⟪4⟫ Growth in
-  modifications, elimination of non-functional proteins etc⟪..⟫ Dist
-  need to convert your energy to use regular appliances⟪⏎⏎⟫Like I
-  vintage-era hockey. What-the-#@!%⟪#⟫ is prime
-  what the police represent.⏎⏎The people who cry,⟪ “⟫Defund
-  with ANY imap client software as well, for exam⟪le⟫, microsoft
-  how much data you need, at what frequency.⏎⏎⟪share⟫¦im

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  "favorite" misintepreted⟦ Scripture⟧  →  ⟪Thursday⟫,  (0.94, h4)
-  stop Gabrielle and Martin but to set⟦ ground⟧  →  ⟪Review⟫:  (0.86, h4)
- ⏎⏎For adults⏎⏎For children⏎⏎Energy⟦ Vari⟧  →  ⟪Learn⟫ About  (0.97, h4)
-  compelling show. Yes, it is the⟦ train⟧  →  ⟪Sunday⟫,  (0.95, h4)
- , is in the midst of a data⟦ re⟧  →  ⟪The⟫ City  (0.98, h4)
-  materials are extravagant not neglecting to make⟦ reference⟧  →  ⟪Home⟫ Ren  (0.85, h4)

#### L9 kv2 c59 (head h5) — work 0.061, rate 0.797 | cos(k, init)=0.07, cos(q, init)=0.20, cos(k, q)=+0.56

**Lens reads (trained; init in parentheses):**

- `key S`: ,int ·  Retorna · ,it · _friend · Tot ·  tub · _future ·  Pent  *(init: -growing · uspended ·  uploading · inging · graded)*
- `key S_z`: ,int · apot · _pot · _friend ·  McCabe ·  Retorna · _ENT · oute  *(init: ivated · outed · inding · outing · ivating)*
- `key R`:  her ·  off · /ex · /com ·  col ·  she · olo ·  his  *(init: asin · rais · CLAIM · gli · orny)*
- `key R_z`:  off · /ex ·  her · olo ·  flower · -c ·  animal · \n\t\t\n  *(init:  Grape · orny · rais · CLAIM · asin)*
- `query S`:  utterly ·  immediately ·  virt ·  Immediately ·  tomorrow ·  soon ·  potentially ·  visually  *(init:  waited ·  talked ·  relied ·  hinted · Waiting)*
- `query S_z`:  Shortly ·  synchron ·  virt ·  Virt ·  Eternal ·  visually · Shortly ·  racially  *(init: Waiting · drawing ·  settling ·  Looking ·  turned)*
- `query R`: , · /m · -m · : · / · /re · \n · -c  *(init:  into ·  onto ·  towards ·  from ·  on)*
- `query R_z`: , · /m · -m · / · : · /re · -c · /s  *(init:  into ·  towards ·  to ·  between ·  on)*

**Top keys:**

-  of us who are data custodians, stew⟪ards⟫, and
-  For example, if you are pregnant or breast-⟪feeding⟫, there
-  a Veterans channel that pulls in hundreds of videos for⟪ vets⟫, and
-  continued. While larger enterprises are possibly more secure,⟪ small⟫ to mid
-  government entity, but the NFL isn't, the⟪ team⟫ isn't
-  map for ten minutes, I arrive at Departure⟪ Ward⟫ 6
-  second option came from one of the very companies,⟪ who⟫ were responsible
-  more lax with their standards. Whatâ€™'⟪ great⟫ is that

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  whites in cocktail recipes⏎⏎Raw eggs are⟦ all⟧  →  ⟪Written⟫ by  (0.95, h5)
- 530 PART IV HIGHER FUNCTIONS A⟦ study⟧  →  ⟪Gain⟫ up  (0.91, h5)
- 30    : 00⏎⏎The⟦ cost⟧  →  ⟪A⟫pt  (0.95, h5)
-  be from one of several genera that are⟦ part⟧  →  ⟪The⟫ Difference  (0.81, h5)
-  book, but I enjoyed the movie that⟦ much⟧  →  ⟪This⟫ blog  (0.89, h5)
-  has a wingspan of up to ⟦114⟧  →  ⟪Act⟫ias  (0.85, h4)

### L9 kv3

#### L9 kv3 c105 (head h6) — work 0.047, rate 0.468 | cos(k, init)=-0.02, cos(q, init)=0.04, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`: :The · …the · .The · The · -The ·  The · \tThe · >The  *(init: loo · /App · Football ·  races · "P)*
- `key S_z`:  Hispanics · ~~~~~~~~~~~~~~~~ ·  Nach · :The ·  ancest ·  Inflate ·  unzip ·  efter  *(init: Football ·  races · /App ·  SPORT ·  Sports)*
- `key R`:  following ·  aforementioned · oretical ·  above · following · ory ·  afore · odor  *(init: chter · ifle · any · amos ·  disciplines)*
- `key R_z`:  following ·  aforementioned · éd ·  above · orb ·  Cooper ·  afore ·  accompanying  *(init:  disciplines ·  peacefully ·  professions ·  productivity ·  employment)*
- `query S`: outfile ·  outfile ·  virt ·  evenings ·  UserProfile ·  Suk ·  Guatemala ·  surre  *(init:  bustling ·  constantly ·  countless ·  mankind ·  thriving)*
- `query S_z`:  Suk · outfile ·  Cyril ·  outfile · Americ ·  Guatemala ·  december ·  surre  *(init:  trong ·  Armed ·  racket ·  manned ·  occupy)*
- `query R`: , · ( · /re · ' · 's · / · /m · ’s  *(init:  leisure ·  social ·  entertainment ·  chores ·  commerce)*
- `query R_z`: ( · , · /m · / · /re · /ex · /g · /d  *(init:  leisure ·  fighting ·  fight ·  recreation ·  chores)*

**Top keys:**

-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  have not come across a song that IS tied to⟪ the⟫ series and
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  or determine whether a buyer’s offer is reasonable.⏎⏎⟪The⟫ process can
-  be sending 200 Canadian military trainers to Ukraine.⏎⏎⟪The⟫ $2

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  beginning of ⏎      time. The mentioning⟦ of⟧  →  ⟪It⟫'s  (0.86, h7)
-     5020 Bergen⏎⏎prote⟦ome⟧  →  ⟪•⟫ E  (0.41, h6)
- —March 2007⏎⏎⏎Escher⟦ich⟧  →  ⟪⏎⏎⟫Volume  (0.59, h6)
-  I'm aware of:⏎⏎1) "⟦The⟧  →  ⟪Thursday⟫,  (0.89, h7)
-  I know. Everyone is living together at⟦ Fraser⟧  →  ⟪Read⟫ The  (0.36, h6)
- us operandi was to establish relationships with⟦ the⟧  →  ⟪Cy⟫ber  (0.82, h7)

#### L9 kv3 c74 (head h6) — work 0.046, rate 0.469 | cos(k, init)=0.13, cos(q, init)=-0.01, cos(k, q)=-0.05

**Lens reads (trained; init in parentheses):**

- `key S`: :The · …the · .The · -The · The ·  The · \tThe · >The  *(init:  astounding ·  Congratulations ·  arrivals ·  Interestingly ·  correctly)*
- `key S_z`:  Hispanics · ~~~~~~~~~~~~~~~~ ·  Nach ·  ancest · :The ·  efter ·  MSG ·  Chelsea  *(init: ipment ·  Congratulations ·  succesfully ·  arrivals ·  arrested)*
- `key R`:  following ·  aforementioned · oretical ·  above · following · ory ·  afore ·  resulting  *(init:  given ·  captive · ithmetic · given · itus)*
- `key R_z`:  following ·  aforementioned ·  above · éd · orb ·  accompanying ·  afore ·  most  *(init:  captive · _named · ithmetic ·  given · given)*
- `query S`:  a ·  an ·  his ·  the ·  their ·  her ·  they ·  my  *(init:  airports ·  airport ·  Airport ·  launching ·  launch)*
- `query S_z`: > · - · ) · " · ] ·  - · е · :  *(init:  airports ·  airport ·  Airport ·  navigator · [port)*
- `query R`:  kind · /from · tas · (),' · vara · ,json · unto · eron  *(init:  instructions · inder ·  steps ·  Borg ·  disemb)*
- `query R_z`:  kind ·  KIND · tas · /__ · uras · TYPE · (),' · DEPEND  *(init:  lunar ·  waypoints · departure ·  instructions ·  steps)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  be sending 200 Canadian military trainers to Ukraine.⏎⏎⟪The⟫ $2
-  or determine whether a buyer’s offer is reasonable.⏎⏎⟪The⟫ process can
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Site Menu ▼⏎⏎Crimes Against⟦ Tour⟧  →  ⟪201⟫5  (0.77, h7)
- Saturday, November 8, 201⟦4⟧  →  ⟪This⟫ blog  (0.75, h7)
- March 2007⏎⏎⏎Escherich⟦ia⟧  →  ⟪⏎⏎⟫Volume  (0.75, h7)
-  work out your individual recommended daily intake.⏎⏎⟦Step⟧  →  ⟪Learn⟫ About  (0.57, h7)
-  we saw medium to large scale disruption to⟦ enterprise⟧  →  ⟪Cy⟫ber  (0.74, h7)
- Predator of Flame⏎⏎Laura awoke⟦ to⟧  →  ⟪Pred⟫ator  (0.54, h6)

#### L9 kv3 c20 (head h7) — work 0.026, rate 0.650 | cos(k, init)=0.12, cos(q, init)=0.08, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  Yug · !!!! ·  Fib · 558 ·  Gand ·  pots ·  WON ·  pir  *(init:  Transportation ·  optical · )'],\n · Widget ·  Image)*
- `key S_z`:  Yug · 788 · '=> ·  Fib ·  mayoría ·  Gand · _enc ·  dic  *(init: /dom · peaker · spinner · Spinner · OND)*
- `key R`:  such ·  each ·  being ·  all · kap ·  the ·  Frau · chet  *(init: -related · related ·  related · mers ·  Industry)*
- `key R_z`:  Frau ·  being ·  all ·  the ·  without ·  each ·  around ·  this  *(init: -related · related ·  related · Industry ·  Industry)*
- `query S`:  tomorrow ·  beneficial ·  telecommunications ·  Recently ·  melodies ·  mornings ·  evenings ·  intellect  *(init:  largely ·  vastly ·  freaking ·  primarily ·  wholly)*
- `query S_z`:  Syracuse ·  Albuquerque ·  imread ·  surre ·  tomorrow · UTOR ·  Guatemala ·  visas  *(init:  disastrous ·  rather · -good ·  Adj · iever)*
- `query R`: , · \n · /m · : · 's · /re · / · \r\n  *(init: essions ·  growth ·  physical ·  services ·  entre)*
- `query R_z`: , · /m · : · / · /ex · \n · /re · /s  *(init: essions · Hey · SEP · 业 ·  Services)*

**Top keys:**

-  $10⏎Minimum option price⏎⏎How does binary⟪ options⟫ brokers make
-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  other than tension-type headaches is suspected. Compared to⟪ migraine⟫ (the
-  pulsed-field gel electrophoresis (PF⟪GE⟫) analysis
-  a composting toilet, and perhaps even collecting rain⟪water⟫ to reduce
-  free encyclopedia⏎  (Redirected from Luna⟪ moth⟫)⏎Jump
-  helix in Brl1 is required for nuclear⟪ pore⟫ complex bi
-  Probably you were under the influence of a Uranus⟪ transit⟫. When

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  0 1 4 Each location⟦ features⟧  →  ⟪Restaurant⟫ Development  (0.74, h7)
-  fat inverted to do 4-5⟦ cardio⟧  →  ⟪G⟫yn  (0.56, h7)
- 'm aware of:⏎⏎1) "The⟦ poor⟧  →  ⟪Thursday⟫,  (0.77, h7)
- .⏎⏎Step 1:  Find your⟦ daily⟧  →  ⟪Learn⟫ About  (0.51, h7)
-  we saw medium to large scale disruption to⟦ enterprise⟧  →  ⟪Cy⟫ber  (0.74, h7)
-  Management⏎⏎One’s perspective determines how they⟦ view⟧  →  ⟪Communication⟫ and  (0.69, h7)

#### L9 kv3 c118 (head h7) — work 0.024, rate 0.646 | cos(k, init)=0.19, cos(q, init)=0.01, cos(k, q)=-0.11

**Lens reads (trained; init in parentheses):**

- `key S`:  Yug · 558 · 788 ·  Gand ·  Fib · !!!! ·  Pir · Pot  *(init: STIT · ucch ·  -*-\n · ==========\n ·  :",)*
- `key S_z`: 788 ·  Yug ·  nn · '=> ·  mayoría ·  Gand · fib · 038  *(init: uent · ycler · ochen · itant · ampler)*
- `key R`:  being ·  such ·  each · ...\n\n\n ·  all · kap ·  the ·  quien  *(init:  splitting · yclic · Composer ·  prag · ardu)*
- `key R_z`:  Frau ·  being ·  all ·  without ·  the ·  each · kap ·  quien  *(init:  splitting ·  prag · Composer ·  GNU ·  simpl)*
- `query S`:  a ·  an · ] · ) · _ · } ·  A · A  *(init: LP · 表 ·  expression · kol · umno)*
- `query S_z`: s · * · is · $ · a · c · o · _  *(init: 表 · zych ·  repetitions · (Parser ·  parfait)*
- `query R`: /from · /or ·  optionally · /OR · (),' · verter · ].[ · rog  *(init:  complexity ·  flexibility ·  Complexity ·  syntax ·  simpl)*
- `query R_z`: /: ·  optionally · /from · /__ · verter · /, · htub · _plate  *(init:  flexibility ·  complexity ·  spices ·  Complexity ·  simpl)*

**Top keys:**

-  $10⏎Minimum option price⏎⏎How does binary⟪ options⟫ brokers make
-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  helix in Brl1 is required for nuclear⟪ pore⟫ complex bi
- ⏎Site Menu ▼⏎⏎Crimes Against Tour⟪ists⟫⏎⏎Guide
-  other than tension-type headaches is suspected. Compared to⟪ migraine⟫ (the
- . But it's clear from the conversation with Nic⟪odem⟫us,
-  to suffer this fate, the Caesar salad, holland⟪aise⟫, may
-  socially conscious, running a school for impoverished kids in⟪ India⟫.⏎⏎Martin

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ies!⏎⏎⏎Saturday, November 8,⟦ ⟧  →  ⟪This⟫ blog  (0.81, h7)
-  I'm aware of:⏎⏎1) "⟦The⟧  →  ⟪Thursday⟫,  (0.89, h7)
- ือนปีเกิด⟦ are⟧  →  ⟪Have⟫ you  (0.82, h7)
- 2. HADOOP-1269⟦⏎⏎⟧  →  ⟪Uploaded⟫ image  (0.88, h7)
- us operandi was to establish relationships with⟦ the⟧  →  ⟪Cy⟫ber  (0.82, h7)
- « Prev Chapter ¦ Main Page⏎⏎Chapter⟦ ⟧  →  ⟪Chapter⟫   (0.64, h7)

### L9 kv4

#### L9 kv4 c62 (head h8) — work 0.051, rate 0.678 | cos(k, init)=0.14, cos(q, init)=0.18, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  Retorna · torrent ·  Lithuania ·  Toni · _friend ·  Albania · uania ·  Slovakia  *(init: UNC · ...\n\n\n\n\n\n · Ek · ophil · ='+)*
- `key S_z`: apot ·  Retorna · uania ·  Toni · entai ·  Albania · _friend ·  Bij  *(init:  HS ·  epub · ophil · EIF · Dropdown)*
- `key R`:  off ·  his · :\r\n ·  already · \r\n · \r\n\t\t\r\n ·  drunk ·  quali  *(init: plain · agnet · OC · Assembler · Cover)*
- `key R_z`:  ski ·  off · Sig · \r\n\t\t\r\n · ACY · : ·  pas ·  blind  *(init: .Element · agnet · plain · Cover · Assembler)*
- `query S`:  an ·  its ·  a ·  their ·  also ·  having · 've ·  have  *(init:  super ·  freaking ·  Super ·  dangerous ·  chocolate)*
- `query S_z`:  to ·  with ·  from ·  as ·  To ·  From ·  all ·  by  *(init:  Super ·  super ·  chocolate ·  flash · super)*
- `query R`:  our · ered · ooo ·  a ·  those ·  an · oooo ·  reasonable  *(init:  E ·  fire ·  surprise ·  earth · pii)*
- `query R_z`: aches · ooo ·  our ·  a ·  an ·  reasonable · ered ·  EITHER  *(init:  E ·  Fire ·  fire ·  Magnus · Resolver)*

**Top keys:**

-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  because you have hundreds of email accounts and going with⟪ the⟫ above mentioned
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are
-  plan your estate and optimize tax treatment.⏎⏎Because of⟪ the⟫ complexity and
- ? Look for a prolonged Saturn transit. Despite having⟪ the⟫ interpretation from
-  isn't stopping anytime soon. "I just want⟪ the⟫ world to
-  own network, why would you want to go through⟪ the⟫ internet?

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  on the QB Inquirer, we will⟦ be⟧  →  ⟪It⟫'s  (0.83, h8)
-  the fact that my worldly desire has taken⟦ its⟧  →  ⟪Chapter⟫   (0.72, h8)
-  meant for vintage-era hockey. What-the⟦-⟧  →  ⟪Arm⟫chair  (0.75, h9)
-  stress, posture, and exercise may help⟦ to⟧  →  ⟪This⟫   (0.88, h8)
-  Stones⏎⏎Salivary stones are present⟦ in⟧  →  ⟪Select⟫ Page  (0.76, h8)
-  misintepreted Scripture passages⏎⏎⟦One⟧  →  ⟪Thursday⟫,  (0.83, h8)

#### L9 kv4 c58 (head h8) — work 0.050, rate 0.540 | cos(k, init)=-0.06, cos(q, init)=0.24, cos(k, q)=-0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  })),\n · })", · })"\n · )"\n · ))),\n · ♪\n\n · ="">\n ·  *)\n  *(init: ,F · ,D · aban · "], · ],\n)*
- `key S_z`: ầu · })", ·  })),\n ·  {{{ ·  Schwar ·  *)\n · .Horizontal ·  😉  *(init: oly · olls ·  (), · ,D · ,)*
- `key R`: oph · \xa0 ·  whose · \xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0 ·  realizes ·  did · éré  *(init: sis · ikal ·  May · ctor · ums)*
- `key R_z`:  Di ·  Liam · .di ·  did · oph ·  when · ù ·  Mari  *(init: sis · istical · Collect ·  May · (sig)*
- `query S`:  Guatemala ·  fict ·  advent · outfile ·  tomorrow ·  practicing ·  virt ·  evenings  *(init:  exacerbated ·  vastly ·  perv ·  grotes ·  radically)*
- `query S_z`:  Guatemala · daf · _super · ynchron · atemala ·  Westminster ·  Futures ·  imread  *(init:  intertw ·  immac ·  perv ·  bureaucr · _rgba)*
- `query R`: , · \n · /m · /re · \n\n · -c · ( · /  *(init:  and ·  [ ·  research · , ·  nap)*
- `query R_z`: , · /m · /re · -c · / · /d · /ex · /s  *(init:  and ·  nap ·  [ · , ·  point)*

**Top keys:**

-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  to a villain. She creates the central conflict in⟪ the⟫ film when
-  for vets, and put it right in front of⟪ the⟫ users."⏎⏎
-  See map.⏎⏎Life cycle[edit]⏎⏎Based on⟪ the⟫ climate in
-  port 3389 although you can change this.⏎⏎⟪The⟫ other option
-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat
-  would do.  I love how sung first in⟪ the⟫ song because
-  decided to shut down Google+ entirely.⏎⏎Overall,⟪ the⟫ breaches of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  governments, is in the midst of a⟦ data⟧  →  ⟪The⟫ City  (0.87, h8)
-  January 19, 2013⏎⏎⟦Filed⟧  →  ⟪K⟫ur  (0.89, h8)
-  argued that after decades of debate and pros⟦ely⟧  →  ⟪Say⟫ it  (0.87, h8)
- —March 2007⏎⏎⏎Escher⟦ich⟧  →  ⟪⏎⏎⟫Volume  (0.87, h8)
-  long time coming -- his racism was an⟦ open⟧  →  ⟪Skip⟫ to  (0.69, h8)
-  or renovated, get some down time to⟦ search⟧  →  ⟪Home⟫ Ren  (0.85, h8)

#### L9 kv4 c120 (head h9) — work 0.046, rate 0.679 | cos(k, init)=0.13, cos(q, init)=0.11, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`:  Retorna · uania ·  Lithuania · _instr · _filenames ·  Albania · torrent · _friend  *(init:  beneath · during ·  bra ·  Sah ·  ########################################################################)*
- `key S_z`:  Retorna · uania · entai · ени ·  Vale ·  Albania · apot ·  Bij  *(init:  ################ ·  Sah · aber · below ·  cerca)*
- `key R`: :\r\n · \r\n ·  his · : · \r\n\t\t\r\n · :\r\n\r\n ·  already · .Remote  *(init: ward · gether · wards · ides ·  regards)*
- `key R_z`: : · .Remote ·  ski · \r\n\t\t\r\n · ACY ·  just · :\r\n ·  volcan  *(init: ward ·  Ini ·  regards · gether ·  Disclaimer)*
- `query S`:  Nordic ·  wizards ·  glitter ·  wizard ·  sculptures ·  cornerstone · nickname ·  CORPOR  *(init:  Capability ·  capabilities · _candidates ·  assertions ·  endeavors)*
- `query S_z`:  CORPOR ·  Colleg · .COL ·  Evangel ·  MSC ·  COMPUT ·  Colombia · Crystal  *(init: agit ·  Capability · portunity · agement · igators)*
- `query R`:  and ·  or ·  versus ·  vs · -based · -like · -oriented · -related  *(init:  during ·  by ·  after ·  in ·  across)*
- `query R_z`:  and ·  or · /int · /pr · /st · -oriented · /f · -focused  *(init:  during ·  by ·  in ·  after ·  across)*

**Top keys:**

-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
-  because you have hundreds of email accounts and going with⟪ the⟫ above mentioned
-  plan your estate and optimize tax treatment.⏎⏎Because of⟪ the⟫ complexity and
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  look to trade market cycles then you want to incorporate⟪ the⟫ amount of
-  to a villain. She creates the central conflict in⟪ the⟫ film when
- 4 '09 at 19:10⏎⏎If⟪ your⟫ office is
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Site Menu ▼⏎⏎Crimes Against⟦ Tour⟧  →  ⟪201⟫5  (0.80, h9)
- this wiki⏎Add New Page⏎⏎Ad⟦ blocker⟧  →  ⟪Arm⟫chair  (0.75, h9)
-  I definitely do think solar energy and tiny⟦ houses⟧  →  ⟪Note⟫ from  (0.84, h8)
-  For LinkedIn's Endorsements⏎⏎David⟦ Berk⟧  →  ⟪Not⟫ So  (0.94, h9)
-  density environments Their person- al and social⟦ consequences⟧  →  ⟪Gain⟫ up  (0.91, h8)
-  benign hyperplasia of the breasts in⟦ men⟧  →  ⟪G⟫yn  (0.71, h8)

#### L9 kv4 c27 (head h8) — work 0.039, rate 0.540 | cos(k, init)=0.10, cos(q, init)=0.15, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  })),\n · })", · ))),\n · ="">\n · )!\n ·  *)\n · )"\n · ♪\n\n  *(init: An · ',)\n · A · )}\n\n ·  An)*
- `key S_z`: ầu ·  {{{ · })", ·  })),\n ·  😉 · .Horizontal · clipboard ·  *)\n  *(init:  isa · )a ·  an · /an · >a)*
- `key R`: \xa0 · oph · \xa0\xa0 ·  realizes · vos · lov · zap · \xa0\xa0\xa0  *(init: onomies · onomy · HUD ·  wholes · arb)*
- `key R_z`:  Di ·  Ober · lov ·  realizes ·  Florida · 786 · oph ·  did  *(init: HUD · onomies · _weather · onomy ·  funny)*
- `query S`:  a ·  an ·  his · ] ·  their ·  her · ) · 's  *(init:  iOS ·  angst ·  now ·  Ness ·  Teens)*
- `query S_z`: " · ” · () · * · ) · > · ] · $  *(init:  Ness ·  CES ·  Servlet ·  Sting · VES)*
- `query R`: /from · reas ·  finally · verter ·  possibly ·  kind ·  optionally · htub  *(init: .twitter · imit ·  also ·  only ·  primarily)*
- `query R_z`:  finely ·  supposed · /from · verter ·  possibly · /: · htub ·  sheer  *(init: .twitter ·  NOT ·  only ·  primarily · omic)*

**Top keys:**

-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  for vets, and put it right in front of⟪ the⟫ users."⏎⏎
-  to a villain. She creates the central conflict in⟪ the⟫ film when
-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat
-  See map.⏎⏎Life cycle[edit]⏎⏎Based on⟪ the⟫ climate in
-  I feel it's important to take a look at⟪ the⟫ realities of
-  decided to shut down Google+ entirely.⏎⏎Overall,⟪ the⟫ breaches of
-  port 3389 although you can change this.⏎⏎⟪The⟫ other option

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.98, h8)
-  innova- tions in some sectors⟦.⏎⏎⟧  →  ⟪Gain⟫ up  (0.69, h8)
-  Action, activity and the chance to play⟦⏎⏎⟧  →  ⟪Say⟫ it  (0.78, h8)
- atte Kurenai January 19⟦,⟧  →  ⟪K⟫ur  (0.85, h8)
- velies!⏎⏎⏎Saturday, November 8⟦,⟧  →  ⟪This⟫ blog  (0.64, h8)
- , TX -- (SBWIRE)⟦ --⟧  →  ⟪Crow⟫dfunding  (0.79, h8)

### L9 kv5

#### L9 kv5 c15 (head h10) — work 0.046, rate 0.721 | cos(k, init)=0.21, cos(q, init)=0.04, cos(k, q)=-0.14

**Lens reads (trained; init in parentheses):**

- `key S`: 558 · STIT · 556 · Pot · /'. · .'. ·  Trot ·  😉\n\n  *(init: >\n\n\n ·  Wool · +": · ?>\n\n · ubar)*
- `key S_z`: 558 · 556 · STIT · inar · gren · llib · ้อม · ænd  *(init: allax · coon · combe ·  Wool · actoring)*
- `key R`:  the ·  such · (self ·  this ·  Frau ·  until ·  each ·  being  *(init:  Herc · es · rames · -cap · -active)*
- `key R_z`:  Frau ·  the ·  this · (self · 串 · cha ·  until ·  without  *(init: -cap · -active ·  Herc · é · ogr)*
- `query S`:  an ·  a ·  I · ’m · 'm ·  An ·  my ·  he  *(init:  File ·  Spreadsheet ·  snapshot ·  problems ·  sensor)*
- `query S_z`: - · * · _ · e · s ·   · / · n  *(init:  File ·  TEST ·  sobre · (map ·  Image)*
- `query R`: /or · (),' · /OR · /from · …) · ].[ ·  optionally · ooo  *(init:  Full · utt ·  doubling ·  Modern ·  plagiarism)*
- `query R_z`: (),' · /] · ->_ · ;",\n · ooo · /or · 。。 · ]={  *(init:  Full ·  doubling ·  Modern ·  Conservation ·  conservation)*

**Top keys:**

-  $10⏎Minimum option price⏎⏎How does binary⟪ options⟫ brokers make
-  ways can the letters of the word ‘BLOAT⟪ING⟫’ be
-  an engaging young couple, who happen to have intellectual⟪ disabilities⟫.⏎⏎Gab
-  far more lax with their standards. Whatâ€™⟪'⟫ great is
-  your potential or in case you are ignoring the interior⟪ voice⟫ within then
-  other than tension-type headaches is suspected. Compared to⟪ migraine⟫ (the
-  2012⏎⏎Gracen's 4th⟪ Birthday⟫!⏎⏎On
-  HE ROCKS DA SOCKS!!!⏎⏎But i watched⟪ elimination⟫ episode of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  luna⏎(Linnaeus,⟦ ⟧  →  ⟪Act⟫ias  (0.96, h10)
-  runway will be the longest in Colombia at⟦ ⟧  →  ⟪Col⟫omb  (0.93, h10)
-  are conducting our research primarily in⟦ ⟧  →  ⟪•⟫ E  (0.77, h10)
- ies!⏎⏎⏎Saturday, November 8,⟦ ⟧  →  ⟪This⟫ blog  (0.94, h10)
-  And that wont be fun."⏎I grit⟦ my⟧  →  ⟪Hell⟫'s  (0.93, h10)
-  Business Professor, updated September 29,⟦ ⟧  →  ⟪Communication⟫ and  (0.90, h11)

#### L9 kv5 c106 (head h10) — work 0.042, rate 0.439 | cos(k, init)=0.30, cos(q, init)=0.15, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`: THE · …the · :The · The ·  THE · \tthe · nThe · .The  *(init:  understandably ·  officially ·  vastly ·  largely ·  mostly)*
- `key S_z`: THE ·  Brasil ·  McK · MLS ·  Sheffield ·  Sidney ·  Maui · nThe  *(init:  externally ·  personn ·  almost ·  amongst ·  toujours)*
- `key R`:  following · oretical ·  slightest ·  finest ·  biggest · oret · following ·  notoriously  *(init: inte · uve · inic · soles · Contents)*
- `key R_z`:  notoriously ·  developed ·  finest ·  famed · pled ·  Philippines ·  midst ·  outset  *(init: inte · ortal · issenschaft · inic · -General)*
- `query S`:  Cyber ·  Scotch ·  vampire ·  Nordic ·  rivers · Feb ·  Farm · spirit  *(init:  largely ·  greatly ·  understandably ·  heavily ·  vastly)*
- `query S_z`: (auth · Proj ·  Dra · 监 · _SPECIAL · nov · coh ·  Scotch  *(init:  clich ·  frivol ·  kinds ·  later ·  reperc)*
- `query R`:  and · ’s · 's · ' · /f · ’ · /l ·  or  *(init: oron · ?\n\n\n\n · YW ·  conven · awa)*
- `query R_z`: /f ·  and · /sub · /l ·  or · /m · /D · '  *(init: oron · .Windows · YW · awa ·  conven)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  is part of the Liliaceae family.⟪ The⟫ orchid
- ” to make up for in leg height.⏎⏎In⟪ the⟫ desk and
-  friends and allies.⏎⏎    At the same time that⟪ the⟫ United States
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  Carey Martell, CEO of the company. "⟪The⟫ biggest problem
-  save his career. Almost any player that comes to⟪ the⟫ Bluehole

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 'm aware of:⏎⏎1) "The⟦ poor⟧  →  ⟪Thursday⟫,  (0.77, h10)
-  00⏎⏎The cost of 15⟦ k⟧  →  ⟪A⟫pt  (0.87, h10)
-  happened". ⏎⏎Two guys from the⟦ Dallas⟧  →  ⟪"This⟫ all  (0.95, h10)
-  to mourn Donald Sterling's departure from the⟦ NBA⟧  →  ⟪Skip⟫ to  (0.75, h10)
-  (and insightful) work, A Brave⟦ New⟧  →  ⟪Tag⟫ Archives  (0.94, h10)
-  Isoflavones are derived from so⟦ya⟧  →  ⟪S⟫oya  (0.94, h10)

#### L9 kv5 c2 (head h10) — work 0.036, rate 0.724 | cos(k, init)=0.18, cos(q, init)=0.05, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`: 558 · STIT · 556 · .'. · /'. · Pot ·  Trot ·  😉\n\n  *(init: )}\n\n · };\n\n · ?>\n\n ·  .\n\n\n\n · @\n\n)*
- `key S_z`: 558 · STIT · 556 · gren · ้อม · llib · .Exec · .Split  *(init:  }; · onclick · asting ·  },\n · eners)*
- `key R`:  such ·  the ·  Frau ·  this · (self ·  until ·  being ·  quien  *(init: skin · ulers · again ·  faces ·  again)*
- `key R_z`:  Frau ·  the ·  this · 串 · (self ·  such ·  being ·  until  *(init: skin ·  auf · ulers ·  faces ·  Infect)*
- `query S`:  striving ·  decorative ·  wonderfully ·  surrounding ·  regained ·  afternoon ·  beneficial ·  brightly  *(init:  inflammatory ·  annoyance ·  viewers ·  Defensive ·  pollution)*
- `query S_z`: olvable ·  imread ·  synchron · accur · ynchron ·  racially ·  regained ·  obstruct  *(init:  persec · visitor ·  Cancel ·  migraine ·  irritation)*
- `query R`: , · /m · /re · /ex · / · /s · /d · /in  *(init: idine · osit ·  VOC · ugin ·  us)*
- `query R_z`: /m · , · /ex · / · /s · /d · /re · /in  *(init:  PSD ·  DX ·  CSS · idine ·  in)*

**Top keys:**

-  $10⏎Minimum option price⏎⏎How does binary⟪ options⟫ brokers make
-  far more lax with their standards. Whatâ€™⟪'⟫ great is
-  ways can the letters of the word ‘BLOAT⟪ING⟫’ be
-  an engaging young couple, who happen to have intellectual⟪ disabilities⟫.⏎⏎Gab
-  your potential or in case you are ignoring the interior⟪ voice⟫ within then
- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
-  other than tension-type headaches is suspected. Compared to⟪ migraine⟫ (the
-  struggle to find jobs and some may even become unemployed⟪.F⟫armers

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Heard⏎⏎You hear someone pr⟦ying⟧  →  ⟪Why⟫ “  (0.78, h10)
-  ran an op-ed saying as much by⟦ Business⟧  →  ⟪Not⟫ So  (0.76, h11)
-  evil-like.⏎⏎⏎It is morning.⏎I⟦ open⟧  →  ⟪Chapter⟫   (0.93, h10)
- ⏎Nirvāna · Three⟦ Jew⟧  →  ⟪Psych⟫ology  (0.69, h11)
- ridden⏎  2. Very sed⟦ent⟧  →  ⟪Learn⟫ About  (0.84, h10)
- .3 millimeters. The diameter includes⟦ optical⟧  →  ⟪Select⟫ Page  (0.60, h11)

#### L9 kv5 c22 (head h10) — work 0.035, rate 0.444 | cos(k, init)=0.25, cos(q, init)=0.03, cos(k, q)=-0.08

**Lens reads (trained; init in parentheses):**

- `key S`: THE · …the ·  THE · The · :The · \tthe · .The · nThe  *(init:  understandably ·  desperately ·  thankfully ·  specifically ·  traditionally)*
- `key S_z`:  Brigham ·  Brasil ·  Sidney · _HE ·  Sheffield · THE ·  Maui ·  Amer  *(init: September ·  struggling ·  Kickstarter ·  successor ·  September)*
- `key R`:  following ·  finest ·  slightest ·  biggest ·  latest ·  newest · following ·  notoriously  *(init: ざ · \xa0 · .arg · rant · azed)*
- `key R_z`:  notoriously ·  finest ·  famed · pled ·  midst ·  safest ·  developed ·  fortunes  *(init: .arg ·  tilted · ざ ·  Evans · -formed)*
- `query S`:  a ·  some ·  their ·  things ·  your ·  the ·  this ·  very  *(init:  funding ·  leveraging ·  advocacy · Scaling ·  advocating)*
- `query S_z`:                     ·  a ·  = ·  - ·  _) ·  some ·  with · 了  *(init:  Schultz ·  SOS · Scaling · unding · .Support)*
- `query R`:  fine · lays ·  individual · uras · lay ·  various ·  recent ·  our  *(init: ieu · иг · oodle · oin · irit)*
- `query R_z`:  fine · lays · uras · lay ·  individual · SETS ·  politically ·  various  *(init: иг · ieu · oin · irit · oodle)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  is part of the Liliaceae family.⟪ The⟫ orchid
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  friends and allies.⏎⏎    At the same time that⟪ the⟫ United States
- ” to make up for in leg height.⏎⏎In⟪ the⟫ desk and
-  save his career. Almost any player that comes to⟪ the⟫ Bluehole

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- We are conducting our research primarily⟦ in⟧  →  ⟪•⟫ E  (0.90, h10)
- 2. HADOOP-1269⟦⏎⏎⟧  →  ⟪Uploaded⟫ image  (0.85, h10)
- , November 8, 2014⟦⏎⏎⟧  →  ⟪This⟫ blog  (0.92, h10)
-  has changed dramati- cally over⟦ the⟧  →  ⟪Restaurant⟫ Development  (0.75, h10)
-  the view that she is accustomed to seeing⟦ in⟧  →  ⟪Gain⟫ up  (0.89, h10)
-  military training course⏎⏎With the enthusiastic support⟦ of⟧  →  ⟪Canadian⟫ high  (0.81, h10)

### L9 kv6

#### L9 kv6 c75 (head h12) — work 0.059, rate 0.661 | cos(k, init)=0.12, cos(q, init)=0.20, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`: }") · ']))\n\n ·  considered · :") · >") ·  }}" · '}) · ')])\n  *(init:  reported · ulant · 161 · 241 · .android)*
- `key S_z`: strate · iations ·  }}" · lease · (delete · >") · losures · .addAttribute  *(init: localhost ·  log · 001 · repository · ulant)*
- `key R`:  first ·  brute · edList · empo ·  FIRST · OCK ·  fine · xEF  *(init: ral ·  sequences ·  chaining · itia · inkel)*
- `key R_z`:  brute · ichte · empo ·  ret · xEF ·  FIRST ·  first · .NORMAL  *(init:  chaining · ral ·  sequences ·  blackout ·  recl)*
- `query S`:  only ·  actually ·  also ·  always ·  really ·  instead ·  things ·  basically  *(init:  indicate ·  indicating ·  indicates ·  illustrates ·  demonstrate)*
- `query S_z`: ably ·  times ·  follows ·  means ·  left ·  sure · iously · ingly  *(init:  indicate ·  indicates ·  indicated ·  indicating ·  imply)*
- `query R`:  those · ered ·  the ·  its ·  our ·  these · lays ·  things  *(init: :\n · :\n\n · : · :\r\n ·  whether)*
- `query R_z`:  those · ered ·  the ·  its · lays ·  our · -called ·  EITHER  *(init: : · :\n ·  that · :" · :\n\n)*

**Top keys:**

-  all know about Manny Ramirez's fielding issues,⟪ but⟫ few realize
- . The videos can be too hard to find.⟪ But⟫ with Mart
-  There's no telling what these two will do next⟪ but⟫ you should
-  connect on LinkedIn because I don't know them,⟪ but⟫ many others
-  to capture? If you look to trade market cycles⟪ then⟫ you want
- ’ continued. While larger enterprises are possibly more secure⟪,⟫ small to
-  and balance the transits to your Moon and Venus⟪.⟫ Exactly what
-  restrictions on the use of anti-inflammatory painkillers⟪.⟫ Aspir

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . But what i would like to know⟦ is⟧  →  ⟪Take⟫ the  (0.87, h13)
-  that surprised, shocked or stunned you?⟦ Probably⟧  →  ⟪Have⟫ you  (0.91, h12)
-  does it all mean?⏎⏎It's rare⟦ that⟧  →  ⟪The⟫ Biggest  (0.89, h12)
-  of chills and non-productive cough⟦.⟧  →  ⟪This⟫   (0.96, h13)
-  1.3% of the population⟦ though⟧  →  ⟪Select⟫ Page  (0.85, h12)
- .)⏎⏎The term "schizophrenia"⟦ is⟧  →  ⟪Thursday⟫,  (0.93, h13)

#### L9 kv6 c51 (head h13) — work 0.046, rate 0.747 | cos(k, init)=0.02, cos(q, init)=0.10, cos(k, q)=-0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  Retorna ·  lent ·  Herald · ,int ·  wage ·  int · \tint · _friend  *(init: '))\n\n\n · )'],\n · ]))\r\n · !')\n\n · \')")\n)*
- `key S_z`:  Retorna ·  frais ·  lent ·  TORT · ,int · _friend · _rent · _credentials  *(init: ltk · ereal · ifton · imer · ISTER)*
- `key R`:  bases ·  ser · \n ·  sub · .Remote ·  off · isch · ki  *(init: $\n · bler ·  ()\n · AVA ·  rencontr)*
- `key R_z`:  bases ·  ser · .Remote · AC · isch ·  \\% ·  sub ·  off  *(init:  fetch ·  Shepherd ·  rencontr · itary · $\n)*
- `query S`: 项目 ·  MSC ·  Nina ·  ros · Project ·  Project ·  Mao · _NM  *(init: Christian ·  brother ·  bee ·  Smith ·  Farmer)*
- `query S_z`: ログ · 项目 · _NM ·  Masc · MS · Misc · .Stream ·  MSC  *(init: 17 · Christian ·  Farmer ·  Smith · Bone)*
- `query R`:  etc ·  of · ’s · oretical ·  cannot · _of · of ·  will  *(init: stands ·  stands · habi · anel · arel)*
- `query R_z`: _of ·  of · alties ·  cannot · of · 가 · plus ·  couldn  *(init:  stands · stands · ("$ · habi · elsing)*

**Top keys:**

-  the conversation with Nicodemus, who as a⟪ Jew⟫ wouldn't
-  are ignoring the interior voice within then your people,⟪ job⟫, or
-  out the anthropogenic climate change-related heat impacts from⟪ natural⟫ trends.
-  TV, we can make our application data-mine⟪ Youtube⟫ to create
-  direct current-based home systems that can be powered by⟪ solar⟫ or wind
- -rated defensive right fielders in the game. Moving⟪ forward⟫, the
-  to develop tension-type headaches more easily than others when⟪ stressed⟫ or anxious
-  creates the central conflict in the film when she pulls⟪ Martin⟫ out of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎Find a Lawyer⏎⏎More Options⏎⏎⟦Donald⟧  →  ⟪Skip⟫ to  (0.98, h13)
- .smoke⏎⏎Predator of Flame⏎⏎⟦Laura⟧  →  ⟪Pred⟫ator  (0.84, h13)
-  5020 Bergen⏎⏎proteome⟦ ⟧  →  ⟪•⟫ E  (0.91, h13)
-  Year 2018⏎⏎As 201⟦8⟧  →  ⟪Cy⟫ber  (0.96, h13)
- this wiki⏎Add New Page⏎⏎Ad⟦ blocker⟧  →  ⟪Arm⟫chair  (0.98, h13)
-  3, 2013)⏎⏎The⟦ summer⟧  →  ⟪The⟫ Biggest  (0.92, h13)

#### L9 kv6 c80 (head h13) — work 0.041, rate 0.696 | cos(k, init)=0.00, cos(q, init)=-0.02, cos(k, q)=-0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  residents · Residents ·  Remember ·  Fortunately ·  reside ·  Residents ·  readers ·  Deluxe  *(init: "C · >C · (C · \tC · =C)*
- `key S_z`: USART ·  progen ·  robin ·  USART · Residents · üh ·  Robin ·  Scores  *(init:  Claus · <Class · KC ·  KC · "C)*
- `key R`: , · amel · -only · 's · ’s ·  This ·  These · >This  *(init:  arm ·  arms · arm · ox · pow)*
- `key R_z`: , · -only ·  This · >This · ublished · GPC · #include · amel  *(init:  arm ·  NFC ·  arms · #pragma · arm)*
- `query S`:  an ·  their ·  a ·  largely · ’re · 're ·  its ·  Their  *(init: "C · (C · >C · >c · \tC)*
- `query S_z`:  with ·  to ·  Greater · 're · ificant ·  and ·  an · arily  *(init: "C · >c · >C · "c · -c)*
- `query R`: fits ·  ours ·  fore ·  ..."\n\n · cor ·  evidence ·  foot · .googleapis  *(init: isti · worth ·  Deb · iras · don)*
- `query R_z`: fits ·  fore ·  foot · .${ ·  "<< ·  evidence ·  ";\n ·  scratch  *(init: ROM · .getInstance · worth · rom ·  quatre)*

**Top keys:**

-  mobile application.⏎⏎More information can be found at⏎⏎⟪About⟫ Martell
-  I have not come across a song that IS tied⟪ to⟫ the series
-  should commit suicide by some grotesque means (true⟪ to⟫ his Jain
-  cause you to become worn out and exhausted. View⟪ at⟫ the web
-  every eight to ten weeks beginning in March.⏎⏎F⟪emales⟫ lay 
-  about your build.⏎⏎9 Reasons to Re⟪consider⟫ Building 
-  highly popular tourism venues have a “similar season to⟪ tourism⟫,”5
- 3201/eid1303.041085.⏎⟪APA⟫ Johnson,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎Why Indian Idol 4 is such⟦ a⟧  →  ⟪Sunday⟫,  (0.93, h13)
- The term "schizophrenia" is⟦ an⟧  →  ⟪Thursday⟫,  (0.96, h13)
-  your audience’s interest in mind, practice⟦ “⟧  →  ⟪Communication⟫ and  (0.84, h13)
- asp onto trees. These types are classified⟦ as⟧  →  ⟪The⟫ Difference  (0.86, h13)
- ematical modeling. Although budding yeast is⟦ a⟧  →  ⟪•⟫ E  (0.92, h13)
-  portfolio management is often overlooked. It is⟦ a⟧  →  ⟪The⟫ City  (0.76, h13)

#### L9 kv6 c86 (head h13) — work 0.039, rate 0.660 | cos(k, init)=0.15, cos(q, init)=0.11, cos(k, q)=-0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  residents ·  reside ·  resides ·  residing ·  suited ·  Remember ·  Residents ·  readers  *(init:  Samantha · .proxy ·  Athena · avra ·  Albania)*
- `key S_z`:  USART ·  progen · USART ·  robin ·  suited ·  residents · Residents ·  Scores  *(init:  abdomen · .proxy ·  Samantha ·  Athena ·  senha)*
- `key R`: , · ’s · 's · amel · pected · ( · -only · \n\n  *(init: awei ·  itself · ique · .Mask · ates)*
- `key R_z`: , · pected · : · ( · GPC ·  Bes · 's · input  *(init: awei · etimes · .Mask · Hugh · ique)*
- `query S`: ToggleButton ·  scarf ·  fullName ·  villagers ·  orchest ·  Volunteers · .validator ·  voxel  *(init:  software ·  panel ·  panels ·  propaganda ·  Software)*
- `query S_z`: ToggleButton · .executor · unwrap · .validator · overnment · .inventory ·  Servlet ·  mayoría  *(init:  Catalyst ·  github · MetaData ·  panels ·  APIs)*
- `query R`:  from ·  based ·  that ·  when ·  and ·  besides ·  being ·  without  *(init:  has ·  are ·  may ·  is ·  consists)*
- `query R_z`:  based ·  without ·  from ·  besides ·  that ·  with ·  being ·  when  *(init:  has ·  are ·  consists ·  may ·  is)*

**Top keys:**

-  cerevisiae. eLIFE. 43⟪ pages⟫.⏎Ac
-  about your build.⏎⏎9 Reasons to Re⟪consider⟫ Building 
- () and getAdditionalBlock() does not need to⟪ hold⟫ the global
-  J. Wampler, PhD⏎In Cre⟪ole⟫ kapab
- There are two kinds of propaganda — rational propaganda in⟪ favor⟫ of action
- ⏎Minimum option price⏎⏎How does binary options brokers⟪ make⟫ money⏎⏎
-  cause you to become worn out and exhausted. View⟪ at⟫ the web
- 't exercise too much gynecomastia treatment⟪ diet⟫ uk n

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and control of proteostasis⏎⏎Each⟦ cell⟧  →  ⟪•⟫ E  (0.90, h13)
-  Daily Intake Calculators provided on this⟦ website⟧  →  ⟪Learn⟫ About  (0.89, h13)
- 2007⏎⏎⏎Escherichia coli⟦ Cluster⟧  →  ⟪⏎⏎⟫Volume  (0.99, h13)
- Y⏎Site Menu ▼⏎⏎Cr⟦imes⟧  →  ⟪201⟫5  (0.96, h13)
-  is winding down, and the first big⟦ releases⟧  →  ⟪The⟫ Biggest  (0.88, h13)
-  I definitely do think solar energy and tiny⟦ houses⟧  →  ⟪Note⟫ from  (0.93, h13)

### L9 kv7

#### L9 kv7 c44 (head h15) — work 0.061, rate 0.527 | cos(k, init)=0.37, cos(q, init)=0.23, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`: @\n\n ·  :)\n\n ·  ;)\n\n · )!\n · ~\n\n ·  😉\n\n ·  🙂\n\n ·  )\r\n\r\n  *(init: The · )]\n\n ·  the · '))\n\n · .”\n\n\n\n)*
- `key S_z`:  dansk · 影 · ~~~~~~~~~~~~~~~~ ·  pisc ·  Woj · _DM · ossier ·  Pou  *(init:  the · the · The ·  The · \tThe)*
- `key R`: oretical ·  famously · perf · MING · orb · wan · pir · (Z  *(init: oret ·  following · assy · cept · oretical)*
- `key R_z`: perf ·  York · MING · (Z ·  já · =z ·  Zurich · ZY  *(init: oret ·  perfectly · assy ·  following · ARK)*
- `query S`: outfile ·  outfile ·  virt ·  glitter ·  evenings ·  flute ·  december ·  videog  *(init:  cleanly ·  blatantly ·  shimmer ·  swirling ·  squarely)*
- `query S_z`: outfile ·  Cyril ·  december ·  outfile ·  Suk · Spy ·  Spart ·  Colony  *(init:  intertw ·  Velvet ·  blanc ·  bgcolor ·  candid)*
- `query R`: , ·  and · ( · ' · /ex · /re · [ · /m  *(init:  its ·  homes ·  N ·  § ·  `)*
- `query R_z`: , · ( · /m · /ex · / · /re · /g · [  *(init:  N ·  ` ·  § ·  almost ·  its)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  have not come across a song that IS tied to⟪ the⟫ series and
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  to help them get back on their feet from the⟪ earthquake⟫ and chol
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- —March 2007⏎⏎⏎Escher⟦ich⟧  →  ⟪⏎⏎⟫Volume  (0.85, h15)
-  socially impactful disorders - Alzheimer’s disease and⟦ Parkinson⟧  →  ⟪•⟫ E  (0.78, h15)
-  email address has changed to⏎⏎Thanks lo⟦vel⟧  →  ⟪This⟫ blog  (0.80, h15)
- als. Lily flowers typically have six st⟦am⟧  →  ⟪The⟫ Difference  (0.68, h15)
-  I know. Everyone is living together at⟦ Fraser⟧  →  ⟪Read⟫ The  (0.56, h15)
-  to connect remotely to another Server running Windows⟦ Server⟧  →  ⟪Take⟫ the  (0.74, h15)

#### L9 kv7 c20 (head h15) — work 0.046, rate 0.528 | cos(k, init)=0.20, cos(q, init)=0.07, cos(k, q)=-0.01

**Lens reads (trained; init in parentheses):**

- `key S`: @\n\n ·  :)\n\n ·  ;)\n\n · )!\n · ~\n\n ·  😉\n\n ·  )\r\n\r\n ·  🙂\n\n  *(init: อ · 星 · ０ ·  scand · 772)*
- `key S_z`:  dansk · 影 · ~~~~~~~~~~~~~~~~ ·  Woj ·  pisc · _DM · ossier · ầu  *(init: 星 ·  senza · 持 · 县 · す)*
- `key R`: oretical · perf ·  famously · orb · MING · (Z · oret · pir  *(init:  nor ·  anymore ·  anything ·  nada ·  neither)*
- `key R_z`: perf ·  York · (Z ·  já · MING · ZY · [Z · =z  *(init:  nor ·  anymore ·  nada ·  anything ·  neither)*
- `query S`:  a ·  an ·  his ·  their ·  they ·  my ·  I ·  the  *(init:  completely ·  reveals ·  utterly ·  Necessary ·  revealed)*
- `query S_z`: - · " · > · ” ·  - · ) · * · е  *(init: oleans ·  Necessary · Versions ·  reveals ·  teeth)*
- `query R`: tas ·  kind · eron ·  KIND · /from · ndl · ,json · nt  *(init:  simply ·  such · less · ne ·  rather)*
- `query R_z`:  KIND ·  kind · tas · eking · nt · xA · uras · 've  *(init:  * ·  simply ·  rather ·  _ ·  such)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  have not come across a song that IS tied to⟪ the⟫ series and
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  to help them get back on their feet from the⟪ earthquake⟫ and chol
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ies!⏎⏎⏎Saturday, November 8,⟦ ⟧  →  ⟪This⟫ blog  (0.88, h14)
-  binary options brokers make money⏎⏎Instant payments⟦⏎⏎⟧  →  ⟪Gain⟫ up  (0.72, h15)
-  14:7, John 12⟦:⟧  →  ⟪Thursday⟫,  (0.86, h15)
- 3, 2013) - News⟦ -⏎⟧  →  ⟪The⟫ Biggest  (0.72, h15)
-  detected!⏎⏎⏎⏎Oh boy. Its a disaster⟦ ⟧  →  ⟪Arm⟫chair  (0.83, h15)
- 's do it!' and then it happened⟦".⟧  →  ⟪"This⟫ all  (0.58, h15)

#### L9 kv7 c99 (head h14) — work 0.035, rate 0.497 | cos(k, init)=0.26, cos(q, init)=0.17, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  abound ·  murky ·  rampant ·  believable ·  obsession ·  desperately ·  looming ·  swirling  *(init: GridLayout · iendo · editable · dfunding · invoices)*
- `key S_z`:  reconnect ·  healer ·  hated ·  misleading ·  obsessed ·  rethink ·  erotic ·  obsession  *(init: Injector · _bid ·  webView · editable · invoices)*
- `key R`: /St · alen ·  (& ·  board · mith ·  boarded · /L ·  boards  *(init: ogl · Official · ICY · ential ·  diagrams)*
- `key R_z`:  (& · /St ·  harness ·  CSP · /en · ست · ograph · /l  *(init:  diagrams · Official · [ii · _xx · ogl)*
- `query S`: outfile ·  outfile ·  Suk ·  virt ·  december ·  UserProfile · -sponsored ·  Orb  *(init:  worldwide ·  terrifying ·  startling ·  jungle ·  intensely)*
- `query S_z`:  Suk ·  december · outfile ·  colomb · ７ · Americ · станов · Mult  *(init:  explosives ·  Jungle ·  spaceship ·  jungle ·  exploding)*
- `query R`: , · ' ·  and · /m · /re · /ex · ( · /g  *(init: .New ·  Ches ·  famously · isky ·  Brock)*
- `query R_z`: , · /m · /ex · /f · /re · / · /g · (  *(init: .New ·  Ches · avage · Over · Fantastic)*

**Top keys:**

-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  Chuugaku – Go! Go! Here We⟪ Go⟫! Rock
-  points below courtesy of Ben Root from the awesome Home⟪ Power⟫ magazine.
-  1st, little Miss Gracen turned ⟪4⟫! I
-  of a series on⏎⏎⏎Buddhism and⟪ psychology⟫⏎B
-  the influence of a Uranus transit. When Uran⟪us⟫ strikes you
-  to do is just use the search engine of Pre⟪search⟫.⏎⏎But
-  a compelling show. Yes, it is the train⟪ wreck⟫ that happens

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Find a Lawyer⏎⏎More Options⏎⏎Donald⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.99, h14)
- Add New Page Talk0⏎⏎⏎Transpersonal⟦ Psychology⟧  →   Page Talk0⏎⏎⏎Transpersonal⟪ Psychology⟫:  (0.66, h14)
- 2-3 years;⏎⏎Gynecom⟦ast⟧  →  ⏎⏎types of gynecom⟪ast⟫ia  (0.66, h14)
- ⏎  (Redirected from Luna⟦ moth⟧  →   (Redirected from Luna⟪ moth⟫)⏎  (0.96, h14)
- , but a place like Chuck E.⟦ Cheese⟧  →   a place like Chuck E.⟪ Cheese⟫'s  (0.86, h14)
- . HADOOP-1269⏎⏎⟦DFS⟧  →  ADOOP-1269⏎⏎⟪DFS⟫ Scal  (0.91, h14)

#### L9 kv7 c54 (head h14) — work 0.026, rate 0.495 | cos(k, init)=0.19, cos(q, init)=0.00, cos(k, q)=-0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  abound ·  murky ·  rampant ·  ubiquitous ·  looming ·  desperately ·  radically ·  obsession  *(init:  vibe ·  nearing ·  weekend ·  proposing ·  biggest)*
- `key S_z`:  reconnect ·  hated ·  misleading ·  healer ·  erotic ·  rethink ·  folly ·  BDSM  *(init:  weekends ·  weekend ·  leaning ·  leans ·  mix)*
- `key R`:  (& ·  board · /St ·  boarded · alen ·  boards · anna · -par  *(init: innen · igure · pool · allis ·  preco)*
- `key R_z`:  (& ·  harness · /en · /St ·  board · ograph · -par ·  Sp  *(init: igure ·  Startup · /& · fila · innen)*
- `query S`:  a ·  an ·  his ·  their ·  the ·  A ·  my ·  your  *(init:  liquidity ·  sleek ·  executives ·  fueled ·  deploy)*
- `query S_z`: ) · " · > · ] · * · - · : ·  -  *(init:  burner ·  coupe ·  Airbus ·  liquidity · werp)*
- `query R`: eron · /from · uras · ndl · eking · tems ·  kind · (),'  *(init:  competitiveness · 合 ·  weighing ·  competitive ·  competition)*
- `query R_z`: uras · eking ·  KIND · ndl · /__ · .CR · paragus · tems  *(init: 合 ·  competitiveness ·  profitability ·  competitive ·  competition)*

**Top keys:**

-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  Chuugaku – Go! Go! Here We⟪ Go⟫! Rock
-  one, it only emphasizes the importance of knowledgeable and⟪ passionate⟫ fisheries.
-  points below courtesy of Ben Root from the awesome Home⟪ Power⟫ magazine.
-  a compelling show. Yes, it is the train⟪ wreck⟫ that happens
-  is inherently unpredictable?⏎⏎Often times a transit of Uran⟪us⟫ will take
-  1st, little Miss Gracen turned ⟪4⟫! I
-  pleased to announce the launch of their Indieg⟪ogo⟫ project for

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . Hadoop Common⏎  2⟦.⟧  →   for project: 'Hadoop⟪ Common⟫'⏎  (0.63, h14)
-  going to mourn Donald Sterling's departure from⟦ the⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.64, h14)
-  -⏎Switch Lights⏎⏎The lights are on⟦⏎⏎⟧  →  3) - News -⏎Switch⟪ Lights⟫⏎⏎  (0.95, h14)
- Dharma wheel 1⏎⏎Samatha⟦ (⟧  →  harma wheel 1⏎⏎Sam⟪atha⟫ (  (0.89, h14)
-     So far, the weakest book in⟦ the⟧  →  ery Cross by Diana Gabald⟪on⟫ Online  (0.63, h14)
-  is Presearch?⏎⏎Presearch.org is⟦ a⟧  →   use the search engine of Pre⟪search⟫.⏎⏎  (0.50, h14)

### L14 kv0

#### L14 kv0 c37 (head h0) — work 0.070, rate 0.476 | cos(k, init)=0.12, cos(q, init)=0.23, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  pioneering ·  invariably ·  portraying ·  frustrations ·  illustrating ·  rampant ·  miscellaneous ·  inherently  *(init:  unconventional · British ·  British ·  reasonable · reasonable)*
- `key S_z`:  uncertainties ·  doctrines ·  motivations ·  dismissing ·  eliminating ·  eliminates · overrides ·  incorporates  *(init:  unconventional · ouncy · reasonable · historic ·  unreasonable)*
- `key R`:  &# ·  `` · \x08 ·  ``( · heets ·  `' · `` · lut  *(init: -looking · ness ·  enough · /un ·  yet)*
- `key R_z`: heets · uite ·  ``( ·  &# · \x08 · tion · け · ROKE  *(init: -looking · /un · ness · NESS ·  enough)*
- `query S`:  a ·  an ·  the ·  their ·  your · ’s ·  its ·  A  *(init:  …. ·  becomes ·  becoming ·  being ·  became)*
- `query S_z`: ” · " · ) · , ·  a · ’ · a · '  *(init:  avec ·  BE ·  eine ·  be · .mode)*
- `query R`: reas · upon · /from · rog · rogen ·  certain ·  convers ·  optionally  *(init:  clinically ·  qualitative ·  socially ·  dimensional ·  qual)*
- `query R_z`: /from · reas ·  convers · upon · rog · rogen · tems ·  various  *(init:  clinically ·  dimensional ·  socially ·  normal ·  realistic)*

**Top keys:**

- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
- ⏎⏎⏎Tourism is an interactive relationship among tourists,⟪ local⟫ businesses,
-  challenging because of the limited accuracy and resolving power of⟪ conventional⟫ methods such
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  be really useful).⏎⏎I come to talk about the⟪ passive⟫ generation of
-  I turn and run off in the direction of the⟪ news⟫ tower.⏎
-  CSP⏎⏎Jim Fisher (CSP Daily News /⟪ Convenience⟫ Stores)⏎⏎
-  $10⏎Minimum option price⏎⏎How does binary⟪ options⟫ brokers make

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  AC too.⏎⏎I realized that if⟦ ⟧  →   realized was that, because⟪ regular⟫ homes  (0.58, h0)
-  Chapter ¦ Main Page⏎⏎Chapter 5⟦:⟧  →  1⏎⏎Part-Timing at⟪ Evil⟫ Organization  (0.64, h0)
-  we can get down to why eggs,⟦ and⟧  →   recipe. But bringing back the⟪ raw⟫ egg  (0.24, h0)
- andsons8Haag and Sons,⟦ our⟧  →   Archives: local seafood⏎⏎The⟪ Local⟫ Catch  (0.31, h0)
- "Youtube just changed their layout again,"⟦ said⟧  →   but for video sharing," said⟪ Carey⟫ Mart  (0.91, h0)
-  travel, and CPG industries.⏎⏎LinkedIn⟦'s⟧  →  ment For LinkedIn's Endorse⟪ments⟫⏎⏎  (0.47, h0)

#### L14 kv0 c126 (head h0) — work 0.061, rate 0.472 | cos(k, init)=0.04, cos(q, init)=0.06, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`:  pioneering ·  invariably ·  inherently ·  rampant ·  frustrations ·  portraying ·  miscellaneous ·  illustrating  *(init:  thin ·  un ·  fat ·  s ·  tr)*
- `key S_z`:  uncertainties ·  doctrines ·  motivations ·  eliminates ·  eliminating ·  incorporates ·  dismissing ·  insensitive  *(init:  fat ·  thin ·  un ·  singled ·  able)*
- `key R`:  &# · \x08 ·  `` · heets ·  ``( · lut ·  `' ·  **  *(init: yal · ables · yne · ials · ABILITY)*
- `key R_z`: heets · uite · lut · ities · け · tion · \x08 ·  &#  *(init: yal · ables · yne · ials · ABILITY)*
- `query S`: outfile ·  Eternal ·  Intern ·  mundane ·  Spear ·  Bolton ·  cob ·  Cob  *(init:  basically ·  seperate ·  supposedly ·  HUGE ·  abound)*
- `query S_z`:  Futures · outfile · _office ·  Spart · _SENSOR ·  solvent · UTOR ·  Spear  *(init:  unidentified ·  motivational ·  dimensional ·  denote · .foundation)*
- `query R`: , · / · - · -type · : · . · ’s · 's  *(init:  waves ·  angles · alse · rand · bytes)*
- `query R_z`: , · / · /m · : · /s · . · /g · -type  *(init:  waves ·  angles · angles · nts · alse)*

**Top keys:**

- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
- ⏎⏎⏎Tourism is an interactive relationship among tourists,⟪ local⟫ businesses,
-  challenging because of the limited accuracy and resolving power of⟪ conventional⟫ methods such
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  be really useful).⏎⏎I come to talk about the⟪ passive⟫ generation of
-  consequences. CHAPTER 20 EMOTION 529 Binary⟪ options⟫ 100
- ."⏎(Entertainment One)⏎⏎There is an infectious⟪ reality⟫ that is
-  CSP⏎⏎Jim Fisher (CSP Daily News /⟪ Convenience⟫ Stores)⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , travel, and CPG industries.⏎⏎⟦LinkedIn⟧  →  ment For LinkedIn's Endorse⟪ments⟫⏎⏎  (0.53, h0)
- ⏎⏎    And the story continues. ♥⟦Listening⟧  →   Cross by Diana Gabaldon⟪ Online⟫⏎⏎⏎⏎  (0.46, h0)
- , every weight is gyno nipples⟦ fat⟧  →  Gyno nipples fat⟪ inverted⟫⏎⏎  (0.87, h0)
-  internet video, has partnered with Martell⟦ Brothers⟧  →  2012 -- Martell Brothers⟪ Studios⟫,  (0.67, h0)
-  the message you are about to send out⟦ well⟧  →   writer needs to make the message⟪ tailored⟫ to  (0.26, h0)
-  Charlie Riedel (AP)⏎⏎New⟦ research⟧  →  New Research⟪ Links⟫   (0.84, h0)

#### L14 kv0 c127 (head h1) — work 0.026, rate 0.482 | cos(k, init)=-0.03, cos(q, init)=-0.03, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  bee ·  ad ·  car ·  tag · m ·  m ·  am ·  an  *(init:  appropriately · portunity ·  opportunities ·  overcome ·  appropriate)*
- `key S_z`:  ad · <i ·  bee · (dr · >{{ · m ·  car ·  sw  *(init: portunity ·  Hose ·  sponge ·  overcome · .setProperty)*
- `key R`: âm · \u200b\n\n ·  &# · ITER · ât · \ufeff · utenberg ·  fucking  *(init: ть · aland · ourg ·  eyed · uche)*
- `key R_z`: âm · ITER ·  fucking · (er · atro · ât · \u200b\n\n · utenberg  *(init: ть · %%% ·  eyed · ourg · aland)*
- `query S`:  largely ·  arguably ·  ultimately ·  wholly ·  frankly ·  basically ·  abound ·  mainly  *(init: _b · .B · ARG · (B · .G)*
- `query S_z`:  technically ·  virtually ·  theoretically ·  foliage ·  potentially ·  worthwhile ·  personally ·  ultimately  *(init: ARG · ALLENG · Read · avel ·  ROUT)*
- `query R`:  conc ·  imp ·  thr ·  convention ·  cross ·  bl ·  pret ·  dis  *(init: ate · cope ·  Bride ·  Futures · inden)*
- `query R_z`:  conc ·  imp ·  thr ·  setting ·  present ·  cross ·  convention ·  bl  *(init: ate ·  Bride · cope ·  ga · PAT)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  and we both had a vision to change the world⟪.⟫ Then we
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- ubim⏎Translated by: Aoitenshi⟪⏎⏎⟫« Prev
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •
- Site Menu ▼⏎⏎Crimes Against Tourists⟪⏎⏎⟫Guide No
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . You call the police.⏎⏎We turn⟦ to⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.23, h1)
-  the key. As a positive note on⟦ how⟧  →   breast growth⏎⏎Physiologic⟪ g⟫yn  (0.08, h1)
- who’s not even a main character as⟦ more⟧  →   to the series and is about⟪ Rock⟫ Lee  (0.11, h1)
-  with a simple click, seems too facile⟦ to⟧  →   Fast — An Endorsement⟪ For⟫ LinkedIn  (0.29, h1)
-  prioritize cybersecurity and data privacy.⏎⏎Looking back⟦ at⟧  →   Security - De-brief of⟪ Year⟫   (0.24, h1)
-  day standards. And past is irrelevant anyway⟦ to⟧  →   is responsible for misogynism in⟪ India⟫ is  (0.29, h1)

#### L14 kv0 c125 (head h1) — work 0.026, rate 0.472 | cos(k, init)=0.02, cos(q, init)=-0.04, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  ad ·  bee ·  car ·  tag ·  am · m ·  gun ·  a  *(init: bes ·  probe ·  probes ·  proposal ·  epith)*
- `key S_z`:  ad · <i · .man · (dot ·  bee · Ban · m · (dr  *(init: bes ·  probes ·  probe ·  proph · filled)*
- `key R`: âm ·  &# · \u200b\n\n · ITER · ât · \\_ · \ufeff ·  fucking  *(init: uche · aland · 式 · rets · %%%)*
- `key R_z`: âm · ITER ·  fucking · atro · ât · î · uti · utenberg  *(init: %%% · uche · aland · medical · şt)*
- `query S`: OV · _DOC · ORG · Org · Vol · Arn ·  Arn ·  🙂\n\n  *(init: -g · _g · \tG · reg · arguments)*
- `query S_z`: _DOC · Org · ORG · Arn · OV · Vol · _Mod ·  Org  *(init: -reg · reg · Gs · _long ·  Battle)*
- `query R`: 1 ·  There · in ·  This · ES · dot ·  anonymously ·  The  *(init: pc · onde · ate · plate · mant)*
- `query R_z`:  There · 1 ·  deserialize ·  Only ·  This · ES · dot · ist  *(init: pc · plate ·  Pun · onde ·  PC)*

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

- artmentalization⏎⏎Academic article⏎⟦ ⟧  →   and control of proteostasis⟪⏎⏎⟫Each  (0.12, h1)
- dhi ("concentration") meditation practices⟦.[⟧  →   effortlessly for hours on end.[⟪1⟫]  (0.48, h1)
-  Immunol Immunopathol 70,⟦177⟧  →   al and social consequences. CHAPTER⟪ ⟫20  (0.16, h1)
- iculous Thing I’ve Heard⟦⏎⏎⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.35, h1)
-  copy the desired format.⏎⏎EID Johnson⟦ JR⟧  →  cherichia coli Cluster Evaluation⟪⏎⏎⟫C  (0.24, h1)
- , Free Speech, and Other Things People⟦ Don⟧  →  Skip to main content⏎⏎⟪Are⟫ you  (0.25, h1)

### L14 kv1

#### L14 kv1 c121 (head h3) — work 0.065, rate 0.585 | cos(k, init)=0.01, cos(q, init)=0.07, cos(k, q)=+0.47

**Lens reads (trained; init in parentheses):**

- `key S`:  🙂\n\n ·  🙂 · ‘s ·  décor ·  colourful ·  HUGE · ?! ·  cuz  *(init:  flame · 92 ·  pt ·  rage · jet)*
- `key S_z`:  lors ·  🙂\n\n ·  🙂 ·  IMG ·  décor ·  {}\\ ·  ~/ · ?!  *(init:  pronto ·  Wy ·  wy · clr · jet)*
- `key R`: \xa0 ·  \u200b\u200b · \u200b\n\n · &# · \xa0\n · \ufeff · ** ·  &#  *(init: gether · indsight · ″ · ———————————————— ·  seperate)*
- `key R_z`:  \u200b\u200b · \u200b\n\n · \xa0 · –– · ** · \ufeff · ’ · \u200b\u200b  *(init:  seperate · –and · ———————————————— ·  separate · indsight)*
- `query S`: !!!! · _DOC ·  Videos · Videos · _emb · ToggleButton ·  !!! · .You  *(init:  supposedly ·  Ironically ·  ostensibly ·  onslaught ·  hopefully)*
- `query S_z`:  Videos · .Results · _DOC · Videos · WORDS · Jump · ToggleButton · Words  *(init:  intellig ·  numbering ·  jed ·  keyst ·  Lotus)*
- `query R`:  with ·  from ·  besides ·  along ·  in ·  as ·  based ·  ahead  *(init: -about · ," · zug · ;" · -how)*
- `query R_z`:  from ·  with ·  as ·  in ·  along ·  at ·  for ·  to  *(init: -about · ," · -how · ;" · /material)*

**Top keys:**

-  in their body? ⏎⏎Without a police presence⟪–⟫without an
- im⏎Translated by: Aoitenshi⏎⏎⟪«⟫ Prev Chapter
- ., localized vs. multistate clusters). Even⟪ <⟫100%
-  hunters are far more likely to endorse others. There⟪â⟫€™s
-  Internet. Banners, pop-ups, dubious email⟪ …⟫ all spam
-  The truth is, it was a long time coming⟪ --⟫ his racism
- . More importantly, understand that managing a data portfolio⟪–⟫muchlike
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  like "expert" and "guru⟦"⟧  →   likely to endorse others. There⟪â⟫€™  (0.80, h3)
-  police,” are not thinking rationally at⟦ all⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.85, h3)
- Private Actors, Who Can Do Whatever They⟦ Want⟧  →   his loss of "free speech⟪."⏎⏎⏎⟫Yeah  (0.37, h3)
- , I can’t help but enjoy it⟦ nonetheless⟧  →   @ 6:12 am⟪⏎⏎⏎⟫Track  (0.58, h3)
-  that can be sustained effortlessly for hours on⟦ end⟧  →  ⏎Add New Page Talk0⟪⏎⏎⏎⟫Trans  (0.39, h3)
-  in a bit of a bad mood right⟦ now⟧  →   are finally doing something evil-like⟪.⏎⏎⏎⟫It  (0.68, h3)

#### L14 kv1 c62 (head h3) — work 0.064, rate 0.563 | cos(k, init)=0.13, cos(q, init)=0.29, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  colourful ·  HUGE ·  badass ·  GDPR · ….. · ‘s ·  décor ·  “…  *(init:  environments ·  environment ·  circumstances ·  environmental · Environmental)*
- `key S_z`:  wordpress ·  décor · .crt ·  OSX · jpeg ·  dataframe · ….. · underscore  *(init:  environments ·  circumstances · .events ·  environment · _EVENTS)*
- `key R`: \xa0 · \xa0\n · \u200b\n\n · \xa0\xa0 · \ufeff ·  \xa0 \xa0 \xa0 \xa0 ·  ($( ·  &#  *(init: .\n\n · ’.\n\n · *\n\n · .*\n\n · .’\n\n)*
- `key R_z`: \xa0 · \xa0\n · \u200b\n\n ·  ($( · –– · \ufeff · \xa0\xa0 ·  \xa0 \xa0 \xa0 \xa0  *(init: .\n\n · ’.\n\n · .’\n\n · '.\n\n · .*\n\n)*
- `query S`:  largely ·  ultimately ·  arguably ·  basically ·  frankly ·  abound ·  somehow ·  certainly  *(init:  squarely ·  abound ·  largely ·  decidedly ·  understandably)*
- `query S_z`:  technically ·  theoretically ·  certainly ·  absolutely ·  entirely ·  periodically ·  essentially ·  necessarily  *(init:  mañana ·  mysteries ·  watershed ·  afterward ·  signaled)*
- `query R`:  imp ·  pret ·  either ·  conc ·  thr ·  unf ·  almost ·  completely  *(init:  – ·  — · —in · —a · —the)*
- `query R_z`:  imp ·  conc ·  pret ·  thr ·  either ·  just ·  unf ·  once  *(init:  – ·  — · —not · —in · —a)*

**Top keys:**

-  hunters are far more likely to endorse others. There⟪â⟫€™s
- ., localized vs. multistate clusters). Even⟪ <⟫100%
-  The truth is, it was a long time coming⟪ --⟫ his racism
- oco and Susser have fueled speculation about where growth⟪--⟫both through
- im⏎Translated by: Aoitenshi⏎⏎⟪«⟫ Prev Chapter
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- . More importantly, understand that managing a data portfolio⟪–⟫muchlike
-  in their body? ⏎⏎Without a police presence⟪–⟫without an

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  people who invite me to connect on LinkedIn⟦ because⟧  →   likely to endorse others. There⟪â⟫€™  (0.91, h3)
-  our resourcefulness, and guns. Believe⟦ me⟧  →   ⏎⏎Without a police presence⟪–⟫without  (0.55, h3)
-  even a slight chance of speech protection would⟦ be⟧  →   his loss of "free speech⟪."⏎⏎⏎⟫Yeah  (0.28, h3)
-  side. You can’t stay balanced up⟦ there⟧  →   joys of a Christmas to come⟪?⏎⏎⏎⟫Of  (0.29, h3)
-  far between in those markets, as it⟦ is⟧  →   anyplace in Texas is popular⟪--⟫1  (0.44, h3)
-  is nothing there, so there is no⟦ problem⟧  →   are finally doing something evil-like⟪.⏎⏎⏎⟫It  (0.65, h3)

#### L14 kv1 c124 (head h3) — work 0.054, rate 0.604 | cos(k, init)=0.03, cos(q, init)=0.08, cos(k, q)=-0.02

**Lens reads (trained; init in parentheses):**

- `key S`:  🙂\n\n ·  🙂 ·  cuz ·  HUGE ·  ## · ‘s ·  😉\n\n ·  {}\\  *(init:  medications ·  Montgomery · ("- ·  PROGRAM · \tvalues)*
- `key S_z`:  {}\\ ·  🙂 ·  ## ·  🙂\n\n ·  ~/ ·  kB · ...\\ ·  $('#  *(init: 至 ·  ("< ·  <-- · _CERT · ="<)*
- `key R`:  \u200b\u200b ·  the ·  another · ** · \u200b\n\n ·  an · \xa0 ·  a  *(init: systems · s · ió · irse ·  \\\n\n)*
- `key R_z`:  \u200b\u200b ·  the ·  another ·  an ·  everyone ·  what · ** ·  about  *(init: systems · friends ·  {\\\n ·  \\\n\n ·  "+")*
- `query S`:  a ·  an ·  A ·  the ·  The · —a · A · 's  *(init: """\r\n\r\n · ()))\n\n · ')\r\n\r\n · ")\r\n\r\n · })\r\n\r\n)*
- `query S_z`: , · a ·  a ·  A · : ·  for ·  的 · )  *(init: appen · arena · ăm · anche · atum)*
- `query R`: /or · ...\n\n\n · reas · …\n\n\n ·  ..."\n\n · /from ·  …\n\n ·  the  *(init:  \\ ·  $\\ ·  \\\\ · \\ · \\t)*
- `query R_z`: /or · /from · reas · rogen ·  certain ·  ...) · rog · …\n\n\n  *(init:  \\ ·  $\\ ·  \\\\ · \\ · \\t)*

**Top keys:**

- im⏎Translated by: Aoitenshi⏎⏎⟪«⟫ Prev Chapter
-  hunters are far more likely to endorse others. There⟪â⟫€™s
- ., localized vs. multistate clusters). Even⟪ <⟫100%
-  Internet. Banners, pop-ups, dubious email⟪ …⟫ all spam
-  in their body? ⏎⏎Without a police presence⟪–⟫without an
-  St. Louis. The different counties and incorporated areas⟪ …⟫ everyone had
-  rest of Mark 14:7 reads: "⟪ ...⟫ and you
-  is meant for vintage-era hockey. What-the-⟪#@⟫!%

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  their profile with words like "expert"⟦ and⟧  →   likely to endorse others. There⟪â⟫€™  (0.82, h3)
- :21⏎⏎    And the story continues⟦.⟧  →  -20 20:21⟪⏎⏎⟫     (0.27, h3)
- amens characteristic of a lily flower⟦.⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.55, h3)
-  to see the difference between these two concepts⟦.⟧  →   things are happening or being done⟪.⏎⏎⏎⟫If  (0.24, h3)
- We said that the argument was made,⟦ but⟧  →   the coming days, starting with⟪ ...⏎⏎⟫Does  (0.34, h3)
- ’s not even a main character as more⟦ as⟧  →   @ 6:12 am⟪⏎⏎⏎⟫Track  (0.32, h3)

#### L14 kv1 c22 (head h3) — work 0.044, rate 0.619 | cos(k, init)=0.08, cos(q, init)=0.26, cos(k, q)=-0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  🙂\n\n ·  🙂 ·  HUGE · ‘s · ?! ·  cuz ·  thru ·  😉\n\n  *(init:  Chand · ¹ · —they ·  constrained · .coeff)*
- `key S_z`:  🙂 ·  {}\\ ·  ## ·  🙂\n\n · ?! · …… ·  lors ·  IMG  *(init: (coeff · .coeff · —they ·  Chand ·  constrained)*
- `key R`:  the ·  \u200b\u200b ·  a ·  another ·  some ·  its ·  an ·  any  *(init: \n\n\n\n\n\n · \n\n\n\n\n · .\n\n\n ·  \n\n\n · ?\n\n\n)*
- `key R_z`:  the ·  \u200b\u200b ·  such ·  a ·  any ·  an ·  some ·  these  *(init: \n\n\n\n\n\n · \n\n\n\n\n · .\n\n\n · ?\n\n\n ·  \n\n\n)*
- `query S`:  Eternal ·  virt ·  frost ·  bureaucratic ·  mundane ·  innovate ·  Intern ·  inter  *(init:  hut ·  alot ·  resembl ·  bastard ·  chatt)*
- `query S_z`:  suc · UTOR ·  frost ·  invade · _simple ·  Mint ·  Eternal ·  Intern  *(init: Mutex ·  chatt · _ARB ·  resembl ·  wart)*
- `query R`: , · - · / · . · -s · : · -only · -g  *(init: ...\n\n\n · \n\n\n · .\n\n\n ·  \n\n\n · !\n\n\n)*
- `query R_z`: , · / · - · /m · . · -s · -g · :  *(init: .\n\n\n · \n\n\n ·  \n\n\n · ...\n\n\n · !\n\n\n)*

**Top keys:**

-  in their body? ⏎⏎Without a police presence⟪–⟫without an
-  hunters are far more likely to endorse others. There⟪â⟫€™s
-  Internet. Banners, pop-ups, dubious email⟪ …⟫ all spam
- . More importantly, understand that managing a data portfolio⟪–⟫muchlike
- im⏎Translated by: Aoitenshi⏎⏎⟪«⟫ Prev Chapter
- ., localized vs. multistate clusters). Even⟪ <⟫100%
-  The truth is, it was a long time coming⟪ --⟫ his racism
-  or our government. This process will likely take decades⟪ –⟫ but it

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  with their standards. Whatâ€™'⟦ great⟧  →   likely to endorse others. There⟪â⟫€™  (0.71, h3)
-  area of psychopathology research. The⟦ ante⟧  →   in the Area arrangement. Br⟪ь⟫kers  (0.33, h3)
-  to threatening incidents alone, with only our⟦ resource⟧  →   ⏎⏎Without a police presence⟪–⟫without  (0.58, h3)
-  take you to do it. They're⟦ tough⟧  →   anyplace in Texas is popular⟪--⟫1  (0.42, h3)
- ate across the colony.⏎⏎For jogging my⟦ childhood⟧  →   someone was torturing him slowly⟪ -⟫ which  (0.19, h3)
- ).⏎⏎I come to talk about the passive⟦ generation⟧  →  , pop-ups, dubious email⟪ …⟫ all  (0.41, h3)

### L14 kv2

#### L14 kv2 c77 (head h5) — work 0.039, rate 0.491 | cos(k, init)=0.38, cos(q, init)=0.28, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`:  rampant ·  lofty ·  mainstream ·  sheer ·  largely ·  vastly ·  bigot ·  downright  *(init: High · high ·  High ·  high · Low)*
- `key S_z`:  Petty ·  hardcoded ·  bigot ·  maximal ·  simplex ·  lighter ·  imperfect ·  pristine  *(init: high · High · .High · .high ·  High)*
- `key R`:  &# ·  `` · (er · &# · umpt · \xa0 · \x08 ·  ’  *(init: ening · (er · ened · -hearted · /high)*
- `key R_z`:  &# · (er · umpt ·  `` · bies ·  ’ · ened ·  unab  *(init: (er · ening · /small · ened · -hearted)*
- `query S`: golden · Golden ·  golden ·  Golden · Dyn · ♪\n\n ·  Dyn · Classic  *(init:  freaking ·  downright ·  basically ·  abound ·  looming)*
- `query S_z`: golden · exit · EXPR · Dyn · Golden · INTR · _hdr · Exit  *(init: 稍 ·  whatever ·  above ·  Typical ·  masih)*
- `query R`:  respective ·  multitude · well · verts ·  dozen ·  occurrence ·  successive ·  prediction  *(init:  Small ·  Large ·  small ·  Big ·  Petty)*
- `query R_z`:  multitude ·  respective ·  promotion ·  occurrence ·  prediction · fails ·  violation · 而  *(init:  Small ·  Large ·  small ·  Big ·  Petty)*

**Top keys:**

-  the article. I definitely do think solar energy and⟪ tiny⟫ houses go
- Find a Lawyer⏎⏎More Options⏎⏎Donald Sterling,⟪ Free⟫ Speech,
- 4th Birthday!⏎⏎On April 1st,⟪ little⟫ Miss Gr
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
-  shell of the original recipe. But bringing back the⟪ raw⟫ egg,
-  with Regina’s Public and Catholic school boards to provide⟪ basic⟫ military training
-  water. I have visited Haiti four times to research⟪ clean⟫ water and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Lawyer⏎⏎More Options⏎⏎Donald Sterling,⟦ Free⟧  →  More Options⏎⏎Donald Sterling,⟪ Free⟫ Speech  (0.97, h4)
-  you!⏎⏎So You Think You Want A⟦ Solar⟧  →   It turns out that this solar⟪ tiny⟫ house  (0.70, h5)
-  Their person- al and social consequences.⟦ CHAPTER⟧  →  10⏎Minimum option price⏎⏎⟪How⟫ does  (0.39, h5)
-  more risk than regular day-to-day living⟦.⏎⏎⟧  →   egg whites in cocktail recipes⏎⏎⟪Raw⟫ eggs  (0.25, h5)
-  -⏎Switch Lights⏎⏎The lights are on⟦⏎⏎⟧  →  The⟪ Biggest⟫ Stories  (0.62, h5)
- , we gave you this rule: '⟦The⟧  →   of:⏎⏎1) "The⟪ poor⟫ you  (0.68, h5)

#### L14 kv2 c94 (head h5) — work 0.039, rate 0.492 | cos(k, init)=0.04, cos(q, init)=0.29, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`:  rampant ·  lofty ·  mainstream ·  sheer ·  largely ·  vastly ·  profound ·  superficial  *(init:  accurately ·  swiftly ·  firmly ·  relentlessly ·  severely)*
- `key S_z`:  Petty ·  hardcoded ·  maximal ·  imperfect ·  partial ·  simplex ·  freeing ·  pristine  *(init: IMPLIED ·  accurately ·  Surely ·  similarly ·  SIMPLE)*
- `key R`:  &# ·  `` · (er · \xa0 · &# · \x08 · umpt ·  ’  *(init: mente · ly · ily · ely ·  enough)*
- `key R_z`:  &# · (er ·  `` · bies · umpt ·  ’ · –– · ened  *(init: mente · ely · ily · WAYS · руг)*
- `query S`:  largely ·  basically ·  somehow ·  mostly ·  hopefully ·  supposedly ·  abound ·  understandably  *(init:  manpower ·  incompetence ·  onslaught ·  endeavors ·  empowerment)*
- `query S_z`:  those ·  themselves ·  likewise ·  sometimes ·  obviously ·  ourselves ·  whoever ·  meanwhile  *(init: .iteritems ·  INTERRUPTION ·  textbox ·  nosotros ·  NotImplementedError)*
- `query R`:  either ·  both ·  completely ·  imp ·  initially ·  even ·  entirely ·  ultimately  *(init:  literally ·  basically ·  practically ·  almost ·  greatly)*
- `query R_z`:  either ·  completely ·  both ·  imp ·  initially ·  entirely ·  even ·  just  *(init:  literally ·  practically ·  basically ·  virtually ·  almost)*

**Top keys:**

-  the article. I definitely do think solar energy and⟪ tiny⟫ houses go
- Find a Lawyer⏎⏎More Options⏎⏎Donald Sterling,⟪ Free⟫ Speech,
- 4th Birthday!⏎⏎On April 1st,⟪ little⟫ Miss Gr
- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
-  one person at a time, through 1)⟪ immediate⟫ medical,
-  with Regina’s Public and Catholic school boards to provide⟪ basic⟫ military training
-  shell of the original recipe. But bringing back the⟪ raw⟫ egg,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , we can get down to why eggs⟦,⟧  →   recipe. But bringing back the⟪ raw⟫ egg  (0.21, h5)
-  This Mean Free Speech is Dead?⏎⏎Yes⟦,⟧  →   starting with ...⏎⏎Does This Mean⟪ Free⟫ Speech  (0.29, h5)
-  they have on the environment.⏎⏎Before I⟦ started⟧  →   definitely do think solar energy and⟪ tiny⟫ houses  (0.35, h5)
-  Canadian Army Reserve, which the Canadian military⟦ describes⟧  →   who complete the new Canadian Army⟪ Primary⟫ Reserve  (0.40, h5)
-  a short (ish) blog post.⟦ Also⟧  →   and never really delivering, with⟪ higher⟫ education  (0.38, h5)
- who’s not even a main character as⟦ more⟧  →   (who’s not even a⟪ main⟫ character  (0.62, h5)

#### L14 kv2 c100 (head h5) — work 0.028, rate 0.575 | cos(k, init)=0.00, cos(q, init)=0.36, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  mild ·  Simple ·  hardcoded · Simple ·  major ·  simple ·  mainly ·  Mild  *(init: Wonder · Witness ·  wonders ·  Wonder ·  Witness)*
- `key S_z`:  fullName ·  deepcopy · _simple · .Simple ·  fullPath · Simple ·  Mild ·  Simple  *(init: Wonder ·  wonders · Witness · .getNumber ·  Witness)*
- `key R`:  enough ·  &# · mo · ily · /high · ebin ·  the · &#  *(init: antan · graf · zia · llen · LY)*
- `key R_z`:  enough · mo · faction · ebin · /high · Enough · ily · /max  *(init: antan · graf · zia · llen · ław)*
- `query S`:  For ·  a · For ·  the ·  -, ·  A · “, ·  The  *(init:  HUGE ·  horrific ·  Typical · ™ ·  Possible)*
- `query S_z`: ic · • · , ·  • ·  for · ), · for ·  For  *(init:  Scientific ·  original · ™ · original ·  EMPTY)*
- `query R`: /or ·  "\r\n ·  […]\n\n ·  yours · theless ·  ";\n ·  ",\n ·  …\n\n  *(init:  Big ·  ..."\n\n ·  Fresh ·  Seven · oooooooo)*
- `query R_z`: /or ·  "\r\n ·  ";\n · theless ·  ");\n ·  ');\n ·  ';\n · InstanceOf  *(init:  Big ·  ultra ·  determin ·  Whole ·  ..."\n\n)*

**Top keys:**

-  the article. I definitely do think solar energy and⟪ tiny⟫ houses go
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
-  with Regina’s Public and Catholic school boards to provide⟪ basic⟫ military training
- 4th Birthday!⏎⏎On April 1st,⟪ little⟫ Miss Gr
- Add New Page Talk0⏎⏎⏎Transpersonal Psychology:⟪ Integral⟫ · Es
-  cause serious complexes in males.⏎⏎deca cycle results⟪ bold⟫enone

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the long term.”⏎⏎He touted a career⟦ in⟧  →   who complete the new Canadian Army⟪ Primary⟫ Reserve  (0.24, h5)
-  is a bad idea; I'm all⟦ for⟧  →  ⏎⏎Part of the appeal of⟪ tiny⟫ houses  (0.24, h5)
-   • Soya Isoflavones⟦ and⟧  →  avones⏎⏎Dosage and⟪ best⟫ time  (0.33, h5)
- ."⏎⏎Warrior Works, a project to⟦ provide⟧  →  Crowdfunding Project to Make⟪ Better⟫ Youtube  (0.45, h5)
- House Renovation⏎⏎Never go through cash⟦ for⟧  →   ideal choice where you can get⟪ modest⟫ arrangements  (0.47, h5)
-  the crowds of students soliciting new members⟦ into⟧  →  1⏎⏎Part-Timing at⟪ Evil⟫ Organization  (0.61, h5)

#### L14 kv2 c13 (head h5) — work 0.027, rate 0.582 | cos(k, init)=0.09, cos(q, init)=0.20, cos(k, q)=+0.45

**Lens reads (trained; init in parentheses):**

- `key S`:  mild ·  Mild ·  Simple · Simple ·  hardcoded ·  basic ·  major ·  simple  *(init: 250 ·  properties · Rep · Jacob · Concept)*
- `key S_z`:  fullName · _simple · .Simple ·  Mild ·  Secondary ·  deepcopy ·  secondary · Simple  *(init: _conversion · /contact · _depend · .attributes · ADING)*
- `key R`:  enough · ily ·  the ·  &# · faction · bies ·  either · Enough  *(init:  primarily ·  predominantly ·  mainly ·  solely · ically)*
- `key R_z`:  enough · faction · Enough · ily ·  such · ener · bies · mo  *(init:  primarily ·  predominantly ·  mainly ·  solely ·  exclusively)*
- `query S`: nickname ·  fullName · fullname ·  lastname ·  clerk ·  Cumberland ·  malfunction · FullName  *(init:  mathematics ·  extents ·  entirety ·  implications ·  coursework)*
- `query S_z`:  fullName · FullName · nickname ·  lastname · .Results ·  Cumberland ·  deepcopy · fullName  *(init:  filePath ·  fullName · FullName · .Language ·  EAST)*
- `query R`:  with ·  from ·  and ·  besides ·  based ·  without ·  along ·  for  *(init:  primarily ·  mainly ·  principally ·  mostly ·  chiefly)*
- `query R_z`:  from ·  with ·  and ·  without ·  besides ·  for ·  in ·  based  *(init:  primarily ·  mainly ·  mostly ·  principally ·  specifically)*

**Top keys:**

-  the article. I definitely do think solar energy and⟪ tiny⟫ houses go
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
- atari⏎⏎Would love a comment every so often⟪ <<⟫⏎⏎Sh
- 4th Birthday!⏎⏎On April 1st,⟪ little⟫ Miss Gr
-  with Regina’s Public and Catholic school boards to provide⟪ basic⟫ military training
-  cause serious complexes in males.⏎⏎deca cycle results⟪ bold⟫enone
-  year’s Master of Man, hence the similar title⟪.sm⟫oke⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a Solar-Powered Tiny House⏎⏎⟦Solar⟧  →   It turns out that this solar⟪ tiny⟫ house  (0.27, h5)
-  are two taps which can fill a tank⟦ individually⟧  →   taps which can fill a tank⟪ individually⟫ in  (0.69, h5)
- 2,000 incentive for participating in Co⟦op⟧  →   who complete the new Canadian Army⟪ Primary⟫ Reserve  (0.38, h5)
-  inverted to do 4-5 cardio⟦ sessions⟧  →   males.⏎⏎deca cycle results⟪ bold⟫en  (0.35, h5)
-  about taking over the counter items to boost⟦ fertility⟧  →  avones⏎⏎Dosage and⟪ best⟫ time  (0.28, h5)
-  et al provides a window on this exciting⟦ area⟧  →   20 EMOTION 529⟪ Binary⟫ options  (0.25, h5)

### L14 kv3

#### L14 kv3 c121 (head h6) — work 0.057, rate 0.494 | cos(k, init)=0.06, cos(q, init)=0.02, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  swarm ·  psychedelic ·  mast ·  blockbuster ·  soup ·  pantry ·  coaching ·  voyeur  *(init:  Mental · _VIRTUAL ·  Licensing · PX ·  Ninth)*
- `key S_z`:  Mast ·  mast ·  pantry · >{{ · (hdr ·  bombing ·  coaching ·  buffalo  *(init: edBy · IDEO ·  Licensing ·  Mental ·  Institutes)*
- `key R`:  &# · \x08 · \u200b\n\n · –– · â ·  `` ·  \\$ · ?\n\n\n\n  *(init: enticate · bind · lopedia · iliary · usan)*
- `key R_z`:  &# · –– · \x08 · â · ё ·  ’ · \u200b\n\n ·  ($(  *(init: bind · enticate · lopedia · _Controller · ersen)*
- `query S`:  largely ·  arguably ·  vastly ·  frankly ·  wholly ·  ultimately ·  abound ·  wildly  *(init:  animals ·  monsters ·  camera ·  music ·  movie)*
- `query S_z`:  bile ·  palate ·  taper ·  weaving ·  wage ·  weave ·  pantry ·  curtain  *(init:  Music ·  Characters ·  cameras ·  cards ·  Cards)*
- `query R`:  overs ·  either ·  setting ·  bl ·  thr ·  both ·  unf ·  tr  *(init: ett ·  audition · abilit · aina · anten)*
- `query R_z`:  setting ·  overs ·  thr ·  either ·  tr ·  bl ·  unf ·  almost  *(init:  receptive · guid · ynthesis ·  onload · SEE)*

**Top keys:**

-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
- . Finally, it provides a number of measures your⟪ agency⟫ can take
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- fy everyone if you're going to be a family⟪ restaurant⟫. It
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
-  to build a team that is meant for vintage-era⟪ hockey⟫. What
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
-  and it helps that they've known each other for⟪ ⟫11 years

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  willingness of restaurants to bring kids in has⟦ improved⟧  →   families." Family dining has changed⟪ dram⟫ati  (0.38, h7)
- Warrior Works, a project to provide⟦ veterans⟧  →   Works, a project to provide⟪ veterans⟫ with  (0.85, h6)
- To the Editor: Gupta et al.⟦ raise⟧  →  cherichia coli Cluster Evaluation⟪⏎⏎⟫C  (0.20, h6)
-  business for 30 years and his sons⟦ have⟧  →   has been in the business for⟪ ⟫30  (0.34, h6)
-  the first big releases of of the fall⟦ are⟧  →   Stories Of The Week (August⟪ ⟫3  (0.17, h6)
-  cry, “Defund the police,”⟦ are⟧  →   police represent.⏎⏎The people who⟪ cry⟫,  (0.10, h6)

#### L14 kv3 c14 (head h7) — work 0.053, rate 0.468 | cos(k, init)=0.13, cos(q, init)=0.37, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`:  psychedelic ·  blatantly ·  badass ·  cartel ·  jihadist ·  blockbuster ·  artillery ·  homeland  *(init: 940 ·  pursuit ·  Molly ·  Luna · )\n\n\n\n\n\n\n\n)*
- `key S_z`:  plywood ·  torpedo ·  cartel ·  Shiite ·  lexer ·  spinal ·  framebuffer ·  tavern  *(init:  Osw ·  Rutgers ·  Ebook ·  diplomacy ·  qemu)*
- `key R`: ?\n\n\n\n ·  &# · /OR ·  babe ·  `` · 수 · /oct ·  rumours  *(init: -sama · incerely · setCurrent ·  anytime ·  Otherwise)*
- `key R_z`: 수 · ?\n\n\n\n ·  babe ·  rects · =bool · /oct · adol · estring  *(init: incerely · -sama · setCurrent ·  Otherwise ·  anytime)*
- `query S`:  largely ·  abound ·  arguably ·  mainly ·  purely ·  solely ·  obviously ·  frankly  *(init:  freaking ·  abound ·  arguably ·  somehow ·  looming)*
- `query S_z`:  several ·  absolutely ·  technically ·  Absolutely ·  obviously ·  behind ·  virtually ·  potentially  *(init:  speculative · contained ·  rapport ·  QPixmap ·  onwards)*
- `query R`:  the ·  non ·  res ·  one ·  sl ·  two ·  foreign ·  conc  *(init:  the · і · ouce · ITA · 【)*
- `query R_z`:  the ·  non ·  res ·  one ·  sl ·  two ·  natural ·  conc  *(init:  the · і · ouce · 【 ·  General)*

**Top keys:**

-  • Drill⏎⏎Total Cost: $140⏎⏎C⟪ubby⟫ inspiration⏎⏎
-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This
-  "Tru Society" and their clothing line "⟪Auf⟫stand".
-  you? Probably you were under the influence of a⟪ Uran⟫us transit
-  as pulsed-field gel electrophoresis (⟪PF⟫GE)
- 20:21⏎⏎    And the story continues.⟪ ♥⟫Listening to
-  Problem of Crimes Against Tourists⏎⏎This guide addresses⟪ tourist⟫ crime,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-   • Soya Isoflavones⟦ and⟧  →  20.⏎⏎Any advice? Would⟪ soy⟫ balance  (0.15, h7)
-  with two performances, Pepsi producers reached out⟦ to⟧  →   imagination. Tru Def and⟪ Trev⟫oy  (0.30, h7)
- ’s not even a main character as more⟦ as⟧  →  ! Here We Go! Rock⟪ Lee⟫/O  (0.14, h7)
-  Guillermo’s competitors currently only operating out⟦ of⟧  →   Store Concepts Paper Sonora,⟪ Mexico⟫ was  (0.25, h7)
-  couple of beginner exercises for in research to⟦ get⟧  →   of gynecomastia⟪ breast⟫ growth  (0.16, h7)
- After a rather complicated introduction, Hussain⟦ brought⟧  →   Saturday for instance. Both hosts⟪ Huss⟫ain  (0.24, h7)

#### L14 kv3 c101 (head h7) — work 0.046, rate 0.472 | cos(k, init)=0.13, cos(q, init)=0.11, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`:  psychedelic ·  badass ·  blatantly ·  jihadist ·  cartel ·  artillery ·  glyph ·  homeland  *(init:  everybody ·  splitted ·  somebody ·  utilise · _customer)*
- `key S_z`:  plywood ·  spinal ·  torpedo ·  lexer ·  cartel ·  ballistic ·  Shiite ·  aboard  *(init:  splitted · _customer · (customer ·  Emit · [item)*
- `key R`: ?\n\n\n\n ·  &# · /OR ·  babe · 수 · /oct ·  `` · estring  *(init: iosa · brace · other · minus · wand)*
- `key R_z`: 수 · ?\n\n\n\n ·  rects ·  babe · /oct · adol · estring ·  dun  *(init: brace · pictured · iosa · minus ·  quelque)*
- `query S`: _DOC · Arn ·  Arn ·  !\n\n ·  Gym ·  Kol ·  🙂\n\n · _FLASH  *(init:  squarely ·  blatant ·  rampant ·  badass ·  freaking)*
- `query S_z`: _DOC · _FLASH · Arn · ログ · _water · dhcp · _FMT · Jump  *(init:  spray ·  Rpc ·  tattoo ·  sprayed ·  redeem)*
- `query R`:  vs ·  besides ·  based ·  with ·  and ·  from · -related ·  via  *(init:  payable ·  rumored · \\xa · stalk ·  Hawkins)*
- `query R_z`:  and ·  from ·  with ·  based ·  besides ·  vs ·  via ·  for  *(init:  payable ·  rumored · stalk · \\xa ·  blackmail)*

**Top keys:**

-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This
-  • Drill⏎⏎Total Cost: $140⏎⏎C⟪ubby⟫ inspiration⏎⏎
- 20:21⏎⏎    And the story continues.⟪ ♥⟫Listening to
-  "Tru Society" and their clothing line "⟪Auf⟫stand".
-  as pulsed-field gel electrophoresis (⟪PF⟫GE)
-  you? Probably you were under the influence of a⟪ Uran⟫us transit
- . Wampler, PhD⏎In Creole⟪ kap⟫ab 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .⏎⏎  • Melissa ♥ Dog Lover ♥⟦ Martin⟧  →   little disappointing.⏎⏎  • Melissa⟪ ♥⟫ Dog  (0.70, h7)
-  becoming major for sure.⏎⏎3. Hob⟦o⟧  →    3. Hobo⟪ Brazil⟫ (  (0.71, h7)
-  wish.⏎⏎No one is going to mourn⟦ Donald⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.88, h7)
-  is mostly a smartass way of saying⟦ Kid⟧  →  , 2008⏎⏎Kid⟪ Taylor⟫ is  (0.63, h7)
-  what is going to happen with astrology trans⟦its⟧  →  .⏎⏎Some common manifestations of ⟪ด⟫ู  (0.22, h7)
-  calories your body needs even while searching.⏎⏎⟦G⟧  →  G⟪yn⟫o  (0.32, h7)

#### L14 kv3 c91 (head h7) — work 0.044, rate 0.495 | cos(k, init)=0.30, cos(q, init)=0.32, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  swarm ·  pervasive ·  soup ·  mast ·  psychedelic ·  voyeur ·  coaching ·  blockbuster  *(init: ‘s ·  freaking ·  amidst ·  eclectic ·  notoriously)*
- `key S_z`:  Mast ·  mast · >{{ ·  Rosa ·  Warren ·  pantry ·  Shannon ·  coaching  *(init:  Rather · ‘s · rather ·  adopt ·  Hass)*
- `key R`:  &# · \x08 · \u200b\n\n ·  `` ·  \\$ · â · &# · \\_  *(init: ️ · vinc ·  &# · <strong · \x08)*
- `key R_z`:  &# · \x08 · –– · â · ё ·  ($( ·  \\$ · \u200b\n\n  *(init: ️ ·  &# · vinc · \x08 · <strong)*
- `query S`: @\n\n ·         \r\n\r\n ·         \n\n · ♪\n\n ·             \n\n · Activ · \u200b\n\n · Gr  *(init:  freaking ·  badass ·  squarely ·  arguably ·  looming)*
- `query S_z`: EXPR · Activ · opa · Hom · INTR · IMP · igr · @[  *(init:  mojo ·  Forbes ·  propio ·  bumper ·  domaine)*
- `query R`:  respective ·  ensuing ·  successive ·  requisite · verts ·  rightful ·  offending ·  商  *(init: \u200c ·  cbd · ?\n\n\n\n · \u200b · <br)*
- `query R_z`:  respective ·  occurrence ·  生命周期 ·  ensuing ·  successive · verts ·  violation · /Delete  *(init: \u200c ·  cbd · \u200b · ?\n\n\n\n · <br)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- . Finally, it provides a number of measures your⟪ agency⟫ can take
-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
-  and we both had a vision to change the world⟪.⟫ Then we
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- fy everyone if you're going to be a family⟪ restaurant⟫. It
-  is going to mourn Donald Sterling's departure from the⟪ NBA⟫. The

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Esq. on April 29,⟦ ⟧  →  . on April 29,⟪ ⟫201  (0.47, h6)
- . –  chrisaycock Jan⟦ ⟧  →    chrisaycock Jan⟪ ⟫15  (0.88, h7)
- philis which generally affects patients in their⟦ ⟧  →   which generally affects patients in their⟪ ⟫40  (0.81, h6)
- LAN IP Address" –  Matt Jun⟦ ⟧  →   Address" –  Matt Jun⟪ ⟫4  (0.55, h6)
- ," in The Business Professor, updated September⟦ ⟧  →   The Business Professor, updated September⟪ ⟫29  (0.49, h6)
-  person- al and social consequences. CHAPTER⟦ ⟧  →   al and social consequences. CHAPTER⟪ ⟫20  (0.72, h6)

### L14 kv4

#### L14 kv4 c11 (head h8) — work 0.029, rate 0.485 | cos(k, init)=0.30, cos(q, init)=0.10, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  freaking ·  pervasive ·  grocery ·  squarely ·  blockbuster ·  psychedelic ·  mainstream ·  wildly  *(init:  Bristol ·  Saddam ·  Spielberg ·  Chattanooga ·  bikini)*
- `key S_z`:  spinal ·  biblical ·  facial ·  civic ·  pancreatic ·  nutritional ·  grocery ·  psychotic  *(init:  Toshiba ·  Chattanooga ·  Spielberg ·  Cobra ·  Tunisia)*
- `key R`:  &# · \u200b\n\n ·  `` · ?\n\n\n\n · izin · &# ·  "... · ...\n\n\n  *(init:  vars · MD · ble · ´s · ville)*
- `key R_z`:  &# · izin · izing · \u200b\n\n · —\n\n · ized ·  ’ ·  "...  *(init:  vars · MD · ´s · beth · ble)*
- `query S`:  largely ·  arguably ·  ultimately ·  frankly ·  wholly ·  abound ·  basically ·  purely  *(init:  freaking ·  hopefully ·  badass ·  somehow ·  HUGE)*
- `query S_z`:  technically ·  absolutely ·  virtually ·  potentially ·  certainly ·  theoretically ·  entirely ·  personally  *(init:  comedian ·  redux ·  gaan ·  underrated ·  renegot)*
- `query R`:  conc ·  pret ·  bl ·  imp ·  sl ·  thr ·  cross ·  convention  *(init:  the ·  these · imu ·  another · ————————)*
- `query R_z`:  conc ·  sl ·  thr ·  imp ·  pret ·  bl ·  setting ·  cross  *(init:  the · imu ·  Baby ·  each · ######)*

**Top keys:**

-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  to build a team that is meant for vintage-era⟪ hockey⟫. What
-  each section of the article. I definitely do think⟪ solar⟫ energy and
-  is Hall on wheels...⏎⏎It's almost as if⟪ Taylor⟫ Hall is
-  Editor: Gupta et al. raise important issues regarding⟪ molecular⟫ profiling as
-  person at a time, through 1) immediate⟪ medical⟫, financial
- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
-  similar title.smoke⏎⏎Predator of Flame⏎⏎⟪Laura⟫ awoke

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- It's rare that one week brings so⟦ much⟧  →   the recent past.⏎⏎So much⟪ financial⟫ news  (0.72, h8)
- , R. 1 Furthermore, we⟦ focused⟧  →   HIGHER FUNCTIONS A study⟪ binary⟫options  (0.25, h8)
-  features a schedule and score board that showcase⟦ local⟧  →   schedule and score board that showcase⟪ local⟫ high  (0.69, h8)
-  of dollars extra so that their children can⟦ take⟧  →   Catholic school boards to provide basic⟪ military⟫ training  (0.27, h8)
- who’s not even a main character as⟦ more⟧  →   to the series and is about⟪ Rock⟫ Lee  (0.17, h8)
-  in there.⏎Among them, four are⟦ wearing⟧  →   headquarters, I change into the⟪ combat⟫ant  (0.40, h8)

#### L14 kv4 c18 (head h8) — work 0.024, rate 0.486 | cos(k, init)=0.04, cos(q, init)=0.06, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  freaking ·  pervasive ·  squarely ·  grocery ·  mainstream ·  looming ·  wildly ·  blockbuster  *(init: Austin · Angular ·  Angular ·  Indigenous ·  AI)*
- `key S_z`:  biblical ·  spinal ·  facial ·  grocery ·  civic ·  publicly ·  nutritional ·  immigrant  *(init: -aligned ·  Indigenous · Austin · aravel ·  Angular)*
- `key R`:  &# ·  `` · \u200b\n\n · &# · izin · ?\n\n\n\n · ...\n\n · Figure  *(init: .Args ·  whole ·  Whole · odon ·  vegan)*
- `key R_z`:  &# · izin · Figure ·  `` · \u200b\n\n ·  Figure ·  ’ ·  (...)  *(init:  vegan ·  Vegan · .Args ·  holistic ·  beneficiary)*
- `query S`: _DOC · Vol · OV · .COL ·  🙂\n\n ·  GC ·  Arn · Arn  *(init:  feminism ·  embracing ·  advocacy ·  transformative ·  activism)*
- `query S_z`: _DOC · PD · Vol · _Mod · Arn · Org ·  GC · ログ  *(init:  Advoc ·  vegan · oauth ·  OAuth ·  Vegan)*
- `query R`:  There ·  and · ite ·  vs · 1 ·  The ·  This · <  *(init:  activism ·  feminism ·  feminist ·  indie ·  fandom)*
- `query R_z`:  and ·  There · ite ·  Since ·  via ·  from ·  They · <  *(init:  fandom ·  ecology ·  activism ·  evolutionary ·  homeschool)*

**Top keys:**

-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  to build a team that is meant for vintage-era⟪ hockey⟫. What
- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
-  similar title.smoke⏎⏎Predator of Flame⏎⏎⟪Laura⟫ awoke
-  is Hall on wheels...⏎⏎It's almost as if⟪ Taylor⟫ Hall is
- 1 4 5 6 18 Next⟪⏎⟫"y
-  person at a time, through 1) immediate⟪ medical⟫, financial
-  each section of the article. I definitely do think⟪ solar⟫ energy and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  far more likely to endorse others. There⟦â⟧  →   likely to endorse others. There⟪â⟫€™  (0.69, h8)
-  be sustained effortlessly for hours on end.[⟦1⟧  →   effortlessly for hours on end.[⟪1⟫]  (0.57, h8)
- , subfamily Saturniinae.[⟦1⟧  →  family Saturniinae.[⟪1⟫]  (0.50, h8)
- . CHAPTER 20 EMOTION 529⟦ Binary⟧  →   20 EMOTION 529⟪ Binary⟫ options  (0.40, h8)
- q. on April 29, ⟦201⟧  →   on April 29, ⟪201⟫4  (0.96, h9)
- Kurenai January 19, ⟦201⟧  →  ai January 19, ⟪201⟫3  (0.83, h8)

#### L14 kv4 c80 (head h9) — work 0.023, rate 0.590 | cos(k, init)=0.11, cos(q, init)=0.21, cos(k, q)=+0.44

**Lens reads (trained; init in parentheses):**

- `key S`:  shear ·  heel · Her ·  herd · Our ·  Her · \tthe · (the  *(init: ‚ · dna ·  coco · !! · \tand)*
- `key S_z`:  shear ·  herb ·  Herb · “Our · Her ·  herd · _my · hear  *(init: ‚ · \tand · dna · ’ · 로)*
- `key R`:  ($( · xious ·  &# ·  (** · thing · Â · quals · /options  *(init: both ·  both ·  and · resp ·  respectively)*
- `key R_z`:  ($( · .We · xious · quals · thing · /options ·  We · rial  *(init:  and · both · and · according ·  aka)*
- `query S`:  jan · =my · \tsys · $a · _he ·  nik · fre · _sys  *(init:  nasty ·  nerd ·  nano ·  badass · -lite)*
- `query S_z`: _sys · =my · _race · \tsys ·  Ansi · (tex · \tkey ·  jan  *(init: nano ·  targ ·  nano ·  nan · young)*
- `query R`:  ($( · irs · oretical ·  entirety · ucker · /non · /th · oder  *(init:  and · age · and · acia · olie)*
- `query R_z`:  ($( · /th · /non · .He · /current · —he · -centered · /new  *(init:  and · age · and ·  compared ·  ($)*

**Top keys:**

-  done.⏎⏎⏎If we equate teaching and learning in⟪ HE⟫ to a
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  is Kinng with an Irish jig.⏎⏎Instantly⟪ An⟫u Malik
-  title.smoke⏎⏎Predator of Flame⏎⏎Laura⟪ a⟫woke to
-  the United States, although the information provided here will⟪ no⟫ doubt benefit
- .⏎Words appear on the screen.⏎⏎‘Combatant⟪ No⟫. 
-  in cocktail recipes⏎⏎Raw eggs are all the rage⟪ these⟫ days if
-  blocker interference detected!⏎⏎⏎⏎Oh boy. Its a disaster⟪ ⟫6 games

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  but such intemperate opinion took the⟦ she⟧  →   intemperate opinion took the⟪ she⟫en  (0.91, h9)
- ng with an Irish jig.⏎⏎Instantly⟦ An⟧  →   an Irish jig.⏎⏎Instantly⟪ An⟫u  (0.88, h9)
-  given another position as the company jock⟦e⟧  →   position as the company jock⟪e⟫ys  (0.99, h9)
-  the choruses).  Definitely their worst⟦ A⟧  →  uses).  Definitely their worst⟪ A⟫-side  (0.87, h9)
-  centralized role. "The menu has def⟦nit⟧  →  . "The menu has def⟪nit⟫ely  (0.65, h9)
- amsara · Rebirth · Shun⟦y⟧  →   · Rebirth · Shun⟪y⟫ata  (0.96, h9)

#### L14 kv4 c3 (head h9) — work 0.017, rate 0.572 | cos(k, init)=0.24, cos(q, init)=0.38, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`:  heel ·  herd · Our ·  shear ·  Our ·  our · Her · “Our  *(init: “Our · Her · ；\n · 112 · (hw)*
- `key S_z`: “Our ·  shear ·  Herb ·  heel ·  heaps ·  herd ·  heuristic · "Our  *(init: _hw · “Our · ”\n · (hw · iamo)*
- `key R`:  &# · —we · xious ·  ($( ·  ``( ·  â ·  (** ·  We  *(init:  own ·  Another · other · /her · -other)*
- `key R_z`: —we · xious · .We ·  We ·  ($( · .Our ·  we · athers  *(init:  own · /her ·  Another · (other · Another)*
- `query S`:  largely ·  somehow ·  basically ·  mostly ·  abound ·  supposedly ·  mainly ·  greatly  *(init:  somehow ·  kinda ·  basically ·  purely ·  mainly)*
- `query S_z`:  likewise ·  which ·  meanwhile ·  somehow ·  nowhere ·  only ·  now · which  *(init:  please ·  noe · (us · please ·  noi)*
- `query R`:  the ·  a ·  both ·  either ·  an ·  some ·  their ·  those  *(init:  our ·  their ·  the ·  another ·  Our)*
- `query R_z`:  the ·  a ·  both ·  either ·  some ·  an ·  their ·  those  *(init:  our ·  their ·  Our ·  the ·  another)*

**Top keys:**

-  done.⏎⏎⏎If we equate teaching and learning in⟪ HE⟫ to a
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  is Kinng with an Irish jig.⏎⏎Instantly⟪ An⟫u Malik
-  in cocktail recipes⏎⏎Raw eggs are all the rage⟪ these⟫ days if
- .⏎Words appear on the screen.⏎⏎‘Combatant⟪ No⟫. 
-  the United States, although the information provided here will⟪ no⟫ doubt benefit
- This is the start of the US-China trade war⟪ Us⟫ china trade
-  keep your audience’s interest in mind, practice “⟪other⟫-oriented”

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .⏎⏎We will respond to threatening incidents alone⟦,⟧  →   will respond to threatening incidents alone⟪,⟫ with  (0.55, h9)
-  a story on rising multiples. Along with⟦ it⟧  →  14, p.63],⟪ we⟫ ran  (0.63, h9)
-  an obsessive concern with the future. This⟦ means⟧  →   in this context is that normally⟪ our⟫ mind  (0.30, h9)
-  title role was a risk that paid off⟦,⟧  →   was a risk that paid off⟪,⟫ giving  (0.66, h9)
-  feathers landed on top of Ventus,⟦ some⟧  →   on top of Ventus,⟪ some⟫ sudden  (0.77, h9)
-  mature. I hope that's right it⟦'s⟧  →   up on this because this is⟪ my⟫   (0.41, h9)

### L14 kv5

#### L14 kv5 c14 (head h11) — work 0.051, rate 0.458 | cos(k, init)=0.06, cos(q, init)=0.16, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  dazz ·  derp ·  abound ·  helicopt ·  deflect ·  shimmer ·  goofy ·  glam  *(init:  linguistic ·  pioneering ·  Magnetic ·  Messaging ·  councillors)*
- `key S_z`:  trg ·  disg ·  imb ·  excl ·  incr ·  adr ·  recl ·  subdiv  *(init:  Wiring ·  Dietary ·  linguistic ·  QPixmap ·  Sonia)*
- `key R`:  &# ·  `` · `` · &# ·  ``( · \x1f · \x08 · \u200b\n\n  *(init:  `_ ·  sensation · croll · uai · elon)*
- `key R_z`:  &# · \x1f · ément ·  `` ·  ``( · `` · \x08 · ât  *(init:  sensation ·  smack ·  `_ · uai · croll)*
- `query S`:  largely ·  arguably ·  frankly ·  abound ·  basically ·  ultimately ·  wholly ·  vastly  *(init:  largely ·  wholly ·  decidedly ·  overarching ·  sadly)*
- `query S_z`:  technically ·  patience ·  virtually ·  fundament ·  periodically ·  palate ·  weave ·  weaving  *(init:  Youth · overall · repid ·  youth ·  independently)*
- `query R`:  conc ·  imp ·  pret ·  bl ·  dis ·  sl ·  unf ·  setting  *(init:  Cbd ·  nominated · ș · iminal · BJECT)*
- `query R_z`:  conc ·  imp ·  bl ·  dis ·  pret ·  setting ·  sl ·  thr  *(init:  Cbd ·  nominated · ș · .Many · BJECT)*

**Top keys:**

-  "Tru Society" and their clothing line "⟪Auf⟫stand".
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- im⏎Translated by: Aoitenshi⏎⏎⟪«⟫ Prev Chapter
-  roar⏎A few black feathers landed on top of⟪ Vent⟫us,
-  year’s Master of Man, hence the similar title⟪.sm⟫oke⏎⏎
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
-  Most Ridiculous Thing I’ve Heard⟪⏎⏎⟫You hear
- Gandhi, the patron saint of misogynists⟪⏎⏎⟫This article

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  cry, “Defund the police,”⟦ are⟧  →  Heard⏎⏎You hear someone⟪ pr⟫ying  (0.37, h11)
-  other program, the last thing you take⟦ is⟧  →   chestbreast.⏎⏎You should⟪ g⟫yn  (0.20, h11)
-  willingness of restaurants to bring kids in has⟦ improved⟧  →   families." Family dining has changed⟪ dram⟫ati  (0.28, h11)
-  a little bit about their practices and story⟦ and⟧  →   amount of time. I called⟪ Ha⟫ag  (0.23, h11)
-  to have fallen behind the curve. Blake⟦ De⟧  →  What's wrong with the Dodgers⟪?⏎⏎⟫After  (0.60, h10)
-  that inhibit your authentic self is going to⟦ be⟧  →   of what planet Uranus is⟪ trans⟫iting  (0.19, h11)

#### L14 kv5 c58 (head h11) — work 0.034, rate 0.467 | cos(k, init)=0.19, cos(q, init)=0.14, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  dazz ·  derp ·  abound ·  goofy ·  shimmer ·  helicopt ·  glam ·  traumat  *(init: Ba · .BigInteger ·  Av ·  Ba · _PY)*
- `key S_z`:  trg ·  disg ·  adr ·  subdiv · grunt ·  coop ·  supp ·  Bam  *(init: .BigInteger ·  Baum ·  Astro · YELLOW ·  FAA)*
- `key R`:  &# · &# · `` ·  `` · \x08 · \x1f · \u200b\n\n ·  ``(  *(init: beth · ovo · town ·  Erect · etes)*
- `key R_z`:  &# · \x1f · \x08 · <!-- · `` · ément · &# ·  ``(  *(init: beth · ')-> · ovo · aviours ·  Erect)*
- `query S`: @\n\n ·  !\n\n · !!\n\n · Cro · Gr · Dyn · Activ · !!!\n\n  *(init:  freaking ·  hopefully ·  supposedly ·  understandably ·  unfortunately)*
- `query S_z`: INTR · Orig · Assoc · Hom · Activ · Dyn · EXPR ·  Intr  *(init: connecting ·  interviewing ·  interviewed ·  giveaways ·  disrespectful)*
- `query R`: rollback · well · landing · orb ·  商 · multiline ·  bestselling · vert  *(init: abe · 【 · ———— ·  both · ather)*
- `query R_z`: rollback · landing · orb ·  Readonly · observ · multiline ·  bestselling · destruct  *(init: 【 · abe · ———— · imu ·  both)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  "Tru Society" and their clothing line "⟪Auf⟫stand".
- im⏎Translated by: Aoitenshi⏎⏎⟪«⟫ Prev Chapter
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
-  roar⏎A few black feathers landed on top of⟪ Vent⟫us,
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
- Twenty-Nine Medical Causes of “Schizophrenia⟪”⏎⏎⟫Excerpt
-  Most Ridiculous Thing I’ve Heard⟪⏎⏎⟫You hear

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  person they look up to". ⏎⏎⟦Tr⟧  →   great heights beyond imagination. Tr⟪u⟫ Def  (0.73, h11)
-  appeal to parents frst by iden⟦-⟧  →   parents frst by iden⟪-⟫ t  (0.35, h11)
- andsons4with him for over sixteen⟦.⟧  →   farmed seafood, etc.⏎⏎⟪ha⟫ag  (0.25, h11)
-  be able to save his furniture business.⏎⏎⟦Gu⟧  →  Gu⟪ill⟫ermo  (0.25, h11)
-  · List of Topics⏎⏎Dharma wheel⟦ ⟧  →  pages on⏎this wiki⏎⟪Add⟫ New  (0.18, h11)
-  formal work-up using imaging studies such as⟦ s⟧  →  -up using imaging studies such as⟪ s⟫ialog  (0.19, h11)

#### L14 kv5 c80 (head h11) — work 0.031, rate 0.598 | cos(k, init)=0.17, cos(q, init)=0.24, cos(k, q)=-0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  infused ·  adap ·  deflect ·  succ ·  upto ·  bolster ·  nex ·  ak  *(init:  Al · Al ·  Ad · En ·  En)*
- `key S_z`:  osp ·  adap ·  prepaid ·  sant ·  succ ·  Succ ·  supp ·  accr  *(init:  א · א ·  ا ·  Ad ·  Ange)*
- `key R`: ...\n\n\n · \\u · <strong · &nbsp ·  &# ·  `` · \\_ · wards  *(init: ponential · istrator · /dis ·  sorts · /ex)*
- `key R_z`: \\u · <strong · ...\n\n\n ·  particular · ulating · wards · entially · ش  *(init: /ex · ponential ·  Abe · planation · uator)*
- `query S`:  their ·  only ·  our ·  a ·  those ·  many ·  have ·  also  *(init:  freaking ·  looming ·  purely ·  abound ·  petty)*
- `query S_z`: ” ·  their ·  with ·  that · " ·  the · their ·  by  *(init:  sui ·  pouvoir ·  socio · dbus ·  spinal)*
- `query R`:  the ·  a ·  certain ·  various ·  those ·  its ·  their ·  any  *(init: ++++++++ · ponent · structors ·  optical · ajaran)*
- `query R_z`:  the ·  certain ·  a ·  various ·  new ·  its ·  any ·  those  *(init: ++++++++ · ****\n · ponent ·  optical ·  industrial)*

**Top keys:**

-  "Tru Society" and their clothing line "⟪Auf⟫stand".
-  make money attentional dysfunctions predict social deficits in⟪ opt⟫i ons
-  copy the desired format.⏎⏎EID Johnson JR.⟪ Es⟫cherich
-  earn cryptocurrencies, firewood.⏎⏎⏎2. What is⟪ Pre⟫search?⏎⏎
-  of heat-related deaths to continue to grow if we⟪ dont⟫ do something
-  cost of 15 kgs. of sugar is⟪ Rs⟫. 
- ADOOP-1269⏎⏎DFS Scalability:⟪ nam⟫enode
-  amount of data(All subfolders) from one⟪ imap⟫ server to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  such volume through blockchain technology.⏎⏎To see⟦,⟧  →  wood.⏎⏎⏎2. What is⟪ Pre⟫search  (0.34, h11)
-  has been on rampage with his music career⟦.⟧  →   achieve great heights beyond imagination.⟪ Tr⟫u  (0.22, h11)
- You should gyno nipples fat inverted⟦ to⟧  →   chestbreast.⏎⏎You should⟪ g⟫yn  (0.47, h11)
-  are limited, here is the sample workflow⟦ for⟧  →   other open source alternatives, like⟪ im⟫aps  (0.29, h11)
-  at least) are wired for AC,⟦ all⟧  →   convert your energy to use regular⟪ appliances⟫⏎⏎  (0.52, h11)
-  University of Bern, in a statement.⟦ So⟧  →   to continue to grow if we⟪ dont⟫ do  (0.65, h11)

#### L14 kv5 c120 (head h11) — work 0.029, rate 0.584 | cos(k, init)=0.03, cos(q, init)=-0.06, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  infused ·  nex ·  adap ·  deflect ·  glam ·  bolster ·  vl ·  nag  *(init:  att · Tac · At · _att · Att)*
- `key S_z`:  osp ·  sant ·  nex ·  adap ·  nag ·  stre ·  supp ·  prepaid  *(init: _att · vac · Tac ·  att · (att)*
- `key R`: \\u · ...\n\n\n ·  &# ·  `` ·  particular · <strong · &nbsp · wards  *(init: semblies · way · ynchronously · pects · gether)*
- `key R_z`: \\u ·  particular · wards · <strong · ulating · \\t · —I · ...\n\n\n  *(init: ynchronously · semblies · way ·  Beau ·  {\n)*
- `query S`: _ACT · _water · Dup · _tv · .COL · .USER · Vac · Tv  *(init:  manuscripts ·  recruitment ·  Volunteers ·  gentleman ·  investigations)*
- `query S_z`: _water · _tv · HSV · _logout · Vac · _TEMP · _jump · _MASTER  *(init:  membres ·  Sutton ·  Denn ·  Gunn ·  circumcision)*
- `query R`: 's · -only · ’s ·  vs · /non · -specific · ' · -based  *(init: iming ·  Association ·  per ·  under · Association)*
- `query R_z`: -only · /non · 's · /L · ’s · /S · -specific ·  of  *(init:  Association ·  under ·  per · iming · Association)*

**Top keys:**

-  make money attentional dysfunctions predict social deficits in⟪ opt⟫i ons
-  copy the desired format.⏎⏎EID Johnson JR.⟪ Es⟫cherich
-  "Tru Society" and their clothing line "⟪Auf⟫stand".
-  of heat-related deaths to continue to grow if we⟪ dont⟫ do something
-  US-China trade war Us china trade war start.⏎⏎⟪Us⟫ china trade
-  year’s Master of Man, hence the similar title⟪.sm⟫oke⏎⏎
- ADOOP-1269⏎⏎DFS Scalability:⟪ nam⟫enode
-  so that I could keep the desktop clear. The⟪ IN⟫SEKT

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , I will recommend using PEAR's⟦ Net⟧  →  .⏎⏎You can use PHP_⟪Im⟫ap  (0.40, h11)
-  arrangements for the materials that you need.⏎⏎⟦House⟧  →  Home⟪ Ren⟫ovation  (0.56, h11)
- Energy Variance⏎⏎The percent Daily Int⟦ake⟧  →  ⏎⏎For children⏎⏎Energy Vari⟪ance⟫⏎⏎  (0.68, h11)
-  up being for weeks.⏎⏎A couple of⟦ beginner⟧  →   nipples fat inverted⏎⏎types of⟪ g⟫yn  (0.14, h11)
- -induced warming, during the period 199⟦120⟧  →  , during the period 199⟪120⟫18  (0.72, h11)
-  Version/s: None⏎    • Fix⟦ Version⟧  →  ⏎    • Affects Version⟪/s⟫:  (0.77, h11)

### L14 kv6

#### L14 kv6 c123 (head h13) — work 0.048, rate 0.467 | cos(k, init)=0.01, cos(q, init)=0.09, cos(k, q)=-0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  onstage ·  flagship ·  powerhouse ·  spotlight ·  cornerstone ·  troop ·  notion ·  problematic  *(init: ,D · gc · 740 ·  Shorts · 560)*
- `key S_z`:  suitcase ·  waypoint ·  troop ·  sortie ·  onstage ·  takeover ·  lineup ·  launcher  *(init:  Shorts · loid · loop · .feed · nod)*
- `key R`:  &# ·  `` · &# · \x08 · `` · mates · \x1f ·  ’  *(init: portun · ary · refs · walk · ed)*
- `key R_z`:  &# ·  `` · mates · &# · fully · lessly ·  ’ · ё  *(init: walk · refs · edb · dir · portun)*
- `query S`:  a ·  an ·  the ·  A · —a · ’s · 's ·  their  *(init:  abound ·  commonplace ·  wholly ·  hopefully ·  vastly)*
- `query S_z`: , · " · ) · ” ·  a · a · ' · ’  *(init: vided ·  attendance ·  footnote ·  fie · face)*
- `query R`: reas · /from · rog · rogen · /or · upon · tems ·  the  *(init: ika ·  Stard · eros · king ·  Downing)*
- `query R_z`: /from · reas · rog · rogen · tems · /of · /or · upon  *(init:  Stard · ika · eros · king · datum)*

**Top keys:**

- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
-  heights beyond imagination. Tru Def and Trevoy⟪ Pointer⟫ have put
-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
- anium could have seen this when he decided to play⟪ king⟫ of the
-  not skip on my promise to continue the series on⟪ game⟫ writing on
-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  I turn and run off in the direction of the⟪ news⟫ tower.⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a message board has already expressed concern that⟦ "⟧  →  2008⏎⏎Kid Taylor is⟪ Hall⟫ on  (0.19, h13)
-  we can get down to why eggs,⟦ and⟧  →  ⏎⏎Information on the use of⟪ egg⟫ whites  (0.42, h13)
-  don't search Youtube for veteran info,"⟦ said⟧  →   but for video sharing," said⟪ Carey⟫ Mart  (0.35, h13)
-  he got bought out. In our case⟦ of⟧  →  oldering cauldron of⟪ leaf⟫ medi  (0.27, h13)
-  the piano and directs the singers. Martin⟦ (⟧  →   Marion-Rivard and Alexandre⟪ Land⟫ry  (0.70, h13)
-  Haze doing?⏎"Easy choice really⟦,⟧  →   amazing how you kick i tired⟪ man⟫ when  (0.14, h13)

#### L14 kv6 c10 (head h13) — work 0.040, rate 0.464 | cos(k, init)=0.15, cos(q, init)=0.10, cos(k, q)=+0.19

**Lens reads (trained; init in parentheses):**

- `key S`:  onstage ·  powerhouse ·  flagship ·  spotlight ·  troop ·  rampant ·  cornerstone ·  problematic  *(init: Action · Movie ·  action ·  Image ·  copy)*
- `key S_z`:  suitcase ·  troop ·  onstage ·  sortie ·  waypoint ·  takeover ·  launcher ·  barrage  *(init: Movie · copy ·  copy · (image · (copy)*
- `key R`:  &# · &# ·  `` · \x08 · mates · `` ·  ’ · fully  *(init: emu ·  alias · .blob · ually · oints)*
- `key R_z`:  &# · mates · fully ·  `` · lessly · &# ·  ’ · Figure  *(init: emu ·  alias · .blob · oints · alsa)*
- `query S`:  innovate ·  bastard ·  outdoors ·  solitude ·  Intern · outfile ·  fallout ·  afternoon  *(init:  innovate ·  rampant ·  plentiful ·  murky ·  blatant)*
- `query S_z`: outfile ·  solvent ·  Spear ·  Futures ·  abril ·  futures · _office · UTOR  *(init:  LOSS ·  Hurt ·  Lump ·  Lotus · expense)*
- `query R`: , · / · 's · ’s · : · - · . · (  *(init:  behaviour ·  behavior ·  warfare ·  therapy · stuff)*
- `query R_z`: , · / · : · . · /m · 's · ’s · -  *(init:  behavior ·  warfare ·  behaviour ·  therapy ·  suck)*

**Top keys:**

- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
-  heights beyond imagination. Tru Def and Trevoy⟪ Pointer⟫ have put
- anium could have seen this when he decided to play⟪ king⟫ of the
-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  not skip on my promise to continue the series on⟪ game⟫ writing on
-  to each one of my points below courtesy of Ben⟪ Root⟫ from the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  is mostly a smartass way of saying⟦ Kid⟧  →  , 2008⏎⏎Kid⟪ Taylor⟫ is  (0.40, h13)
-  make money attentional dysfunctions predict social⟦ deficits⟧  →   20 EMOTION 529⟪ Binary⟫ options  (0.24, h13)
-  got bought out. In our case of⟦ circa⟧  →  oldering cauldron of⟪ leaf⟫ medi  (0.27, h13)
-  and learn from your mistakes."⏎"nice⟦ tips⟧  →   amazing how you kick i tired⟪ man⟫ when  (0.18, h13)
- ⏎To make it all right.⏎⏎Sh⟦ake⟧  →   me call?⏎⏎Shake some⟪ action⟫’s  (0.34, h13)
- Youtube just changed their layout again," said⟦ Carey⟧  →   changed their layout again," said⟪ Carey⟫.  (0.34, h13)

#### L14 kv6 c32 (head h12) — work 0.033, rate 0.521 | cos(k, init)=0.14, cos(q, init)=0.19, cos(k, q)=-0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  being ·  Being ·  Was ·  was ·  Have · were ·  were ·  Were  *(init:  Warren · Worker ·  Worker · War ·  worker)*
- `key S_z`:  could ·  Could · could ·  Was · Could ·  Were · Were · were  *(init: Worker ·  Warren ·  Worker · .child · ())*
- `key R`:  &# · nt · ustin · tems · asts ·  \\$ ·  `` · \xa0  *(init:  indeed ·  likely ·  certainly ·  probably ·  undoubtedly)*
- `key R_z`:  &# · nt · ustin · tems · asts · /do · ossa · htub  *(init:  likely ·  undoubtedly ·  certainly ·  probably ·  indeed)*
- `query S`: Wood · _emb · _DOC ·  Dob · .Results · !!!! · OV · Don  *(init:  protestors ·  MANY ·  staunch ·  angst ·  ppl)*
- `query S_z`: .Results · _emb · _DOC · WORDS ·  DEVELO · Jump ·  Dob ·  Lob  *(init: alars · iros ·  quien ·  Saudis ·  cual)*
- `query R`: 's ·  with · ’s ·  and ·  based ·  of ·  from · '  *(init:  may ·  might ·  would ·  could ·  will)*
- `query R_z`:  with ·  of ·  and ·  from ·  to ·  based · 's ·  for  *(init:  might ·  may ·  could ·  can ·  would)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  take military training course⏎⏎With the enthusiastic support of⟪ the⟫ Saskatchewan government
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  and we both had a vision to change the world⟪.⟫ Then we
-  squirrel monkeys with frontal lesions is relevant here.⏎⏎5⟪ will⟫ be added
-  Scripture passages⏎⏎One of my pet peeves is⟪ the⟫ misuse of
- ⏎⏎DFS Scalability: namenode throughput impacted⟪ be⟫cuase
- . Pfeiffer’s text are sections added by⟪ the⟫ editor to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the mirror. From Equation 3.⟦ Smith⟧  →   lesions is relevant here.⏎⏎5⟪ will⟫ be  (0.16, h12)
-  assembles in a cell.⏎⏎MOL⟦222⟧  →  ⟪•⟫ E  (0.12, h12)
- 2004)⏎⏎by Ronald W. Gl⟦ensor⟧  →   Against Tourists⏎⏎Guide No⟪.⟫26  (0.19, h12)
- 2012 -- Martell Brothers Studios,⟦ LLC⟧  →  Crowdfunding Project⟪ to⟫ Make  (0.28, h12)
- 9463776_afe945920c⟦_b⟧  →   activity and the chance to play⟪⏎⏎⟫566  (0.83, h12)
-  Editor/Tobacco, CSP⏎⏎Jim⟦ Fisher⟧  →   Store Growth?⏎⏎⏎Angel Abcede⟪,⟫ Senior  (0.38, h12)

#### L14 kv6 c38 (head h12) — work 0.032, rate 0.533 | cos(k, init)=0.11, cos(q, init)=0.12, cos(k, q)=+0.57

**Lens reads (trained; init in parentheses):**

- `key S`:  Was ·  Being ·  being ·  Were · Was ·  was ·  Have ·  Be  *(init: becca · 方法 ·  Rebecca · äl · gradation)*
- `key S_z`:  Was · Could ·  Has · Was ·  Does ·  Could · Were · could  *(init:  arcpy · becca · achie · acie · ceeded)*
- `key R`:  &# · nt · ustin · tems · asts · htub ·  `` ·  \\$  *(init:  successfully ·  quickly ·  overcome ·  easily ·  safely)*
- `key R_z`: ustin · nt · tems ·  technically · htub · asts ·  &# ·  sheer  *(init:  successfully ·  quickly ·  overcome ·  safely ·  easily)*
- `query S`:  a ·  an ·  has ·  A ·  have · ) · ’s · ”)  *(init:  somehow ·  abound ·  hopefully ·  perhaps ·  largely)*
- `query S_z`: ” · : · ) · " · , · ; ·  • · .  *(init:  ways ·  perhaps ·  how ·  way ·  selves)*
- `query R`:  the ·  a · /or · reas ·  its · rogen · /from ·  their  *(init:  able ·  can ·  Can ·  successfully · 能)*
- `query R_z`: /or ·  the · rogen ·  a · /from · reas ·  its · ooo  *(init:  able ·  can ·  Can ·  successfully ·  Able)*

**Top keys:**

-  has been on rampage with his music career. Just⟪ the⟫ past two
- ⏎⏎DFS Scalability: namenode throughput impacted⟪ be⟫cuase
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  players here before Burke arrived such as blake,⟪ may⟫ers,
-  to rent apartments to black people, or the time⟪ be⟫ brought women
-  squirrel monkeys with frontal lesions is relevant here.⏎⏎5⟪ will⟫ be added
-  - which might just have been the case. And⟪ may⟫ God strike
-  take military training course⏎⏎With the enthusiastic support of⟪ the⟫ Saskatchewan government

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  making me all teary eyed and reminiscent⟦,⟧  →   have been the case. And⟪ may⟫ God  (0.45, h12)
-  The Complete Reference source index counter each time⟦,⟧  →   Reference source index counter each time⟪,⟫ the  (0.39, h12)
-  of a short (ish) blog post⟦.⟧  →   short (ish) blog post⟪.⟫ Also  (0.27, h12)
- ⏎⏎Ad blocker interference detected!⏎⏎⏎⏎Oh boy⟦.⟧  →   blocker interference detected!⏎⏎⏎⏎Oh boy⟪.⟫ Its  (0.39, h12)
-  profiling as an epidemiologic tool (1⟦).⟧  →  cherichia coli Cluster Evaluation⟪⏎⏎⟫C  (0.22, h12)
-  to police because we want safety and justice⟦.⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.28, h12)

### L14 kv7

#### L14 kv7 c122 (head h15) — work 0.068, rate 0.506 | cos(k, init)=0.10, cos(q, init)=0.03, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  abound ·  squarely ·  freaking ·  sadly ·  hopefully ·  looming ·  thankfully · ’ve  *(init: /'. · foundland · TLS · IFO · ！”)*
- `key S_z`:  earned · .parent · ™ ·  blanket ·  earns · \u200b\u200b ·  patiently ·  autour  *(init: zheimer · foundland · SMTP · umbnails · LOOR)*
- `key R`: \xa0 · \xa0\n · \ufeff ·  &# · ...\n\n · \u200b\n\n · \xa0\xa0 · &#  *(init:  S · sons · heet · emi · fed)*
- `key R_z`: \xa0 · \xa0\n · \ufeff · ...\n\n ·  &# · \xa0\xa0 · \u200b\n\n · ....\n\n  *(init: dynamic · *S ·  S · emi ·  dav)*
- `query S`:  largely ·  basically ·  ultimately ·  purely ·  frankly ·  certainly ·  arguably ·  somehow  *(init:  everything ·  awaiting ·  something · …the · Anything)*
- `query S_z`:  technically ·  personally ·  absolutely ·  certainly ·  several ·  virtually ·  entirely ·  surely  *(init:  apologise ·  tracing ·  ‘ ·  advert · “That)*
- `query R`:  imp ·  conc ·  pret ·  first ·  even ·  setting · \xa0\n ·  either  *(init: \xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0 ·  \xa0 · \xa0\xa0\xa0)*
- `query R_z`:  imp ·  conc ·  first ·  setting ·  pret ·  even ·  thr ·  unf  *(init: \xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 ·  \xa0 · ‘s · \xa0\xa0\xa0\xa0\xa0\xa0\xa0)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- 's do it!' and then it happened". ⟪⏎⏎⟫Two guys
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
-  of this Issue⏎⏎⏎Page 29 of 75⟪⏎⏎⟫2 
-  Free Speech, and Other Things People Don't Get⟪⏎⏎⟫By William
-  email address has changed to⏎⏎Thanks lovelies⟪!⏎⏎⏎⟫Saturday,
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  LH (Luteinizing hormone)⟦ Which⟧  →  Soya Isoflavones⟪⏎⏎⟫Dos  (0.21, h15)
- ia – well-known, less-known,⟦ and⟧  →   17, 2006⟪⏎⏎⟫Twenty  (0.34, h15)
- ’ve reviewed themes for NARUTO,⟦ but⟧  →   a comment every so often <<⟪⏎⏎⟫Sh  (0.13, h15)
-  1.3% of the population⟦ though⟧  →  land⏎Salivary Stones⟪⏎⏎⟫Sal  (0.35, h15)
-  bit out of character.⏎⏎The Gandhi I⟦ knew⟧  →   17, 2013⟪⏎⏎⟫G  (0.34, h15)
-  Winter favourites :⏎⏎enjoying the winter⟦ means⟧  →  Celebrate the chill⟪⏎⏎⟫8  (0.21, h15)

#### L14 kv7 c120 (head h14) — work 0.053, rate 0.468 | cos(k, init)=0.16, cos(q, init)=0.15, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  looming ·  cuz ·  pervasive ·  arguably ·  nearing ·  vastly ·  touted ·  blatantly  *(init:  elf · Florida ·  Oracle ·  Elves ·  blackjack)*
- `key S_z`:  Tow ·  Tough ·  Sevent ·  Nude ·  FOUR ·  Mack ·  Frequently ·  Bail  *(init:  firefox ·  ELF ·  blackjack ·  Elves ·  flatten)*
- `key R`:  &# · \x08 ·  `` · \xa0 ·  ``( · \text ·  \\$ · &#  *(init:  mismo · pedia · rames · /OR ·  mur)*
- `key R_z`:  &# · \x08 · ё · ecessarily ·  ``( · –– ·  `` ·  \\$  *(init:  mur · _ENCODING · _OK ·  mismo · _RO)*
- `query S`:  largely ·  arguably ·  ultimately ·  abound ·  wholly ·  potentially ·  frankly ·  purely  *(init:  freaking ·  questionable ·  supposedly ·  hopefully ·  allegedly)*
- `query S_z`:  technically ·  potentially ·  virtually ·  theoretically ·  absolutely ·  foliage ·  ultimately ·  eventually  *(init:  hairstyle ·  nominate ·  misconception ·  controversy · pause)*
- `query R`:  conc ·  thr ·  pret ·  convention ·  dis ·  setting ·  unf ·  imp  *(init: 中国 · ———— · puts · .facebook ·  the)*
- `query R_z`:  thr ·  conc ·  setting ·  unf ·  convention ·  dis ·  pret ·  imp  *(init: puts · 中国 · imu ·  Python · gis)*

**Top keys:**

-  primates and rabbits have suggested the feasibility of an⟪ Binary⟫ trading brokers
-  LinkedIn.⏎⏎The best way to appreciate the value of⟪ End⟫orsements
-  you? Probably you were under the influence of a⟪ Uran⟫us transit
-  do it!' and then it happened". ⏎⏎⟪Two⟫ guys from
-  one looks clearly different.⏎⏎He must be from the⟪ Leader⟫ class.
-  roar⏎A few black feathers landed on top of⟪ Vent⟫us,
- Actias luna) is a lime-green,⟪ Near⟫ctic Saturn
-  song that IS tied to the series and is about⟪ Rock⟫ Lee (

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  side main).  Listening to this though⟦ fits⟧  →   to the series and is about⟪ Rock⟫ Lee  (0.50, h14)
-  less cliche, it's going to⟦ be⟧  →   a smartass way of saying⟪ Kid⟫ Taylor  (0.45, h14)
-  back in the day, you could hardly⟦ do⟧  →   You can't do that stuff⟪ back⟫ in  (0.75, h14)
-  great is that it's pretty easy to⟦ tell⟧  →   way to appreciate the value of⟪ End⟫orse  (0.39, h14)
-  inspiring others and it helps that they've⟦ known⟧  →   then it happened". ⏎⏎⟪Two⟫ guys  (0.09, h14)
- 4with him for over sixteen. They⟦ have⟧  →   has been in the business for⟪ ⟫30  (0.42, h14)

#### L14 kv7 c124 (head h15) — work 0.052, rate 0.538 | cos(k, init)=0.03, cos(q, init)=0.07, cos(k, q)=-0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  heel ·  belong ·  relate ·  relates ·  plant ·  plants ·  project ·  behave  *(init:  Mild ·  Mil · 025 · Mot ·  mil)*
- `key S_z`: heel · cls · ^^ · tek ·  mel ·  plants · _cls · base  *(init:  MIL ·  mqtt ·  motivating · mqtt · 目)*
- `key R`: \xa0 · \xa0\n · \xa0\xa0 · \ufeff ·  Please · \u200b\n\n · ivities · at  *(init: inden ·  Second · sic ·  Logged · indle)*
- `key R_z`:  Please · ivities · \xa0\n · at · Please ·  settle · \ufeff · \xa0\xa0  *(init: inden ·  Second ·  Logged · indle ·  Heath)*
- `query S`:  obstruct ·  cob ·  invent ·  innovate ·  sorrow ·  inventions ·  Bolton ·  vase  *(init:  afforded ·  mornings ·  tucked ·  ought ·  meticulous)*
- `query S_z`: .tool ·  Bolton ·  obstruct ·  sinks ·  Invent ·  cob ·  suc · UTOR  *(init:  CURLOPT ·  acknowled · Lik · tingham ·  Kü)*
- `query R`: , · \n · \n\n · : · / · . · 's · ’s  *(init: \n\n\n · \n\n · \n · ...\n\n\n · \r\n)*
- `query R_z`: , · : · / · . · \n\n · \n · ’s · 's  *(init: \n\n\n · \n\n · \n \n · \r\n · \n)*

**Top keys:**

-  of this Issue⏎⏎⏎Page 29 of 75⟪⏎⏎⟫2 
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  email address has changed to⏎⏎Thanks lovelies⟪!⏎⏎⏎⟫Saturday,
-  is concerned, especially if it comes easy and fast⟪.⏎⏎⟫This is
- 's do it!' and then it happened". ⟪⏎⏎⟫Two guys
-  together, so don't let this article discourage you⟪!⏎⏎⟫So You
-  evolving into informed, innovative, and insightful decision-making⟪.⏎⏎⟫For those
- Information on the use of egg whites in cocktail recipes⟪⏎⏎⟫Raw eggs

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ivary Gland⏎Salivary⟦ Stones⟧  →  Select Page⟪⏎⏎⟫Sal  (0.79, h15)
-  a large protein complex assembles in a⟦ cell⟧  →   proteostasis failure. ⟪⏎⏎⟫My  (0.22, h15)
- 3⏎⏎Gandhi, the patron⟦ saint⟧  →   17, 2013⟪⏎⏎⟫G  (0.96, h15)
- casting(reverse data) until there is a⟦ result⟧  →   interval for predicting tomorrow's close⟪?⏎⏎⟫(  (0.28, h15)
-  marked the holes with a pen.⏎⏎Black⟦ hole⟧  →  The IKEA TV console hack⟪⏎⏎⏎⏎⟫   (0.18, h15)
-  imap server to another , without any data⟦ loss⟧  →   the 2-minute tour ×⟪⏎⏎⟫I  (0.82, h15)

#### L14 kv7 c126 (head h15) — work 0.044, rate 0.524 | cos(k, init)=0.02, cos(q, init)=-0.01, cos(k, q)=-0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  abound ·  hopefully ·  squarely ·  freaking ·  anymore ·  sadly ·  understandably ·  thankfully  *(init:  rather ·  almost ·  incarnation ·  basically ·  murky)*
- `key S_z`: ™ ·  meantime · \u200b\u200b ·  autour ·  earned ·  everything ·  ourselves ·  already  *(init:  incarnation ·  subsidiary ·  spear ·  enclosing ·  rather)*
- `key R`: \xa0 · \xa0\n · \ufeff · ...\n\n ·  &# · \xa0\xa0 · \u200b\n\n · ....\n\n  *(init: cott · \xa0 · ces · hole · phans)*
- `key R_z`: \xa0 · \xa0\n · \ufeff · ...\n\n · \xa0\xa0 · \u200b\n\n ·  certain · ....\n\n  *(init: cott · ces · \xa0 · hole · .Library)*
- `query S`: .COL · !!\n\n · !!!!\n\n · ORG · Cro · Vol · ♪\n\n · !!!\n\n  *(init: 769 · _int · 692 · [s ·  ++)*
- `query S_z`: ORG · CSR · Hom · _DIM · LINK · Addr · Vol · POP  *(init:  ++ · (evt ·  Vide · Aux · _SERIAL)*
- `query R`: \n\n · \n · \xa0 ·  This · \xa0\n ·  That · \xa0\xa0 ·  (“  *(init:    ·        ·            ·       ·     )*
- `query R_z`: \n\n ·  That ·  This ·  With ·  (“ ·  Here ·  Which · \n  *(init:    ·        ·            ·      ·          )*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- 's do it!' and then it happened". ⟪⏎⏎⟫Two guys
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
-  The Week (August 3, 2013⟪)⏎⏎⟫The summer
-  Free Speech, and Other Things People Don't Get⟪⏎⏎⟫By William
-  email address has changed to⏎⏎Thanks lovelies⟪!⏎⏎⏎⟫Saturday,
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- Gandhi, the patron saint of misogynists⟪⏎⏎⟫This article

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ivary Gland⏎Salivary⟦ Stones⟧  →  Select Page⟪⏎⏎⟫Sal  (0.79, h15)
-  have a rational bone in their body?⟦ ⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.68, h15)
-  Volume 1⏎⏎Part-Timing at⟦ Evil⟧  →   Soshiki Volume 1⟪⏎⏎⟫Part  (0.67, h15)
-  CPG industries.⏎⏎LinkedIn's Endorse⟦ments⟧  →   For LinkedIn's Endorsements⟪⏎⏎⟫David  (0.65, h15)
-  console hack⏎⏎⏎⏎  • IKEA L⟦ACK⟧  →  The IKEA TV console hack⟪⏎⏎⏎⏎⟫   (0.57, h15)
-  Kenneth J. Peak⏎⏎The Problem of⟦ Crimes⟧  →  ⏎⏎Crimes Against Tourists⟪⏎⏎⟫Guide  (0.22, h15)

