# Stage 4 Unit Cards: allenai/olmicro-810m-base — `dga_joint_b0_s4k`

Frozen pre-norm SiLU DGA (NoPE), 64 held-out DCLM docs. Each featured unit shows its S-lens & R-lens weight reads (trained vs. ICA init, with cosines in the residual metric), its top key firings `⟪ ⟫`, and its top attention events `⟦query⟧ → ⟪key⟫`.

## Per-layer population summary (student forward pass)

| layer | firing rate (z > b) | key PR | work PR |
|---|---:|---:|---:|
| L4 | 0.493 | 16.1 | 25.0 |
| L9 | 0.483 | 16.4 | 20.0 |
| L14 | 0.483 | 17.5 | 26.1 |

## Featured units (top by work share per KV head)

### L4 kv0

#### L4 kv0 c16 (head h1) — work 0.073, rate 0.603 | cos(k, init)=0.35, cos(q, init)=0.17, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  inventions ·  fashionable ·  sorrow ·  predictable ·  obsession ·  personality ·  glance ·  similarities  *(init: STIT · .service · .userService ·  Hospitals · Workers)*
- `key S_z`:  fashionable ·  inventions ·  submissive ·  intermitt ·  gadget ·  gloss ·  blinds ·  continuity  *(init: .service ·  Hospitals · Workers · Football ·  Citizens)*
- `key R`: :\n · :\n\n · : · :" ·  (\n\n · entre · :The ·  and  *(init:  errone · por ·  domestically · ”\n · ometers)*
- `key R_z`: : · :\n · :\n\n ·  ( · :" · :The ·  and · :.  *(init:  errone ·  responsibly ·  illegally ·  unlaw · -ph)*
- `query S`:  cleanly ·  darkness ·  intentions ·  strangely ·  probably ·  existed ·  tiny ·  intention  *(init:  mankind ·  business ·  businesses ·  homeland ·  government)*
- `query S_z`:  cleanly ·  darkness ·  intentions ·  continue ·  lightly ·  destiny ·  continuing ·  meaning  *(init:  business ·  government ·  homeland ·  mankind ·  Church)*
- `query R`:  between ·  because ·  somewhere · ovah ·  late ·  during ·  before · -touch  *(init: CTYPE · ISK ·  dereg · _modify · holds)*
- `query R_z`:  because ·  during ·  before ·  between ·  somewhere · ovah ·  late ·  sometime  *(init: _modify ·  regulated · -abortion · ">\\ · CTYPE)*

**Top keys:**

-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
-  take si and what dosage?⏎⏎I have really long⟪ cycles⟫ at the
-  to talk about some trends we're seeing.⏎⏎On⟪ Risk⟫⏎⏎Last
-  211 October / November 2009⏎⏎Exp⟪elled⟫ from its
-  worth?⏎⏎Five things business owners need to know about⟪ valuation⟫⏎⏎Read
- : Gupta et al. raise important issues regarding molecular⟪ profiling⟫ as an
- . He's obnoxious and trying to build a⟪ team⟫ that is
-  to deal with the poor should always be through private⟪ charity⟫.⏎⏎However

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  in the cycle the more chance of multiple⟦ eggs⟧  →  33 and I don't ov⟪ulate⟫ till  (0.17, h0)
-  apart from lilies is their labell⟦um⟧  →   from lilies is their lab⟪ell⟫um  (0.94, h1)
- . Yes, it is the train wreck⟦ that⟧  →   Yes, it is the train⟪ wreck⟫ that  (0.79, h1)
-  about some trends we're seeing.⏎⏎On⟦ Risk⟧  →   trends we're seeing.⏎⏎On⟪ Risk⟫⏎⏎  (0.80, h1)
- The people who cry, “Defund⟦ the⟧  →   people who cry, “Def⟪und⟫ the  (0.48, h1)
-  to read our full website disclaimer.⏎⏎Calculate⟦ your⟧  →   Nutrients⏎⏎Calculate Your BMI⟪⏎⏎⟫DI  (0.56, h1)

#### L4 kv0 c86 (head h0) — work 0.037, rate 0.376 | cos(k, init)=0.47, cos(q, init)=0.90, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`: nThe ·  The · The ·  the ·  This · \tthe · >The · This  *(init: tbody · )))))\n · ")},\n · ))),\n ·  )),\n)*
- `key S_z`: tbody · nThe ·  \u200b\u200b ·  This · It · する ·  a ·  an  *(init:  the ·  The · tbody · The · .)*
- `key R`:  whole ·  latest ·  said ·  he ·  saying ·  humble ·  say · cus  *(init: ideos · ilst · intage ·  moreover · ellt)*
- `key R_z`:  says ·  said ·  actually ·  so ·  saying ·  literally ·  humble ·  also  *(init: ideos ·  MY · ("__ · [:] · _aspect)*
- `query S`:  recently ·  soon ·  currently ·  supposedly ·  presumably ·  helping ·  hopefully ·  arguably  *(init:  recently ·  soon ·  patch ·  blob ·  highly)*
- `query S_z`:  recently ·  supposedly · ing ·  guts ·  newly ·  currently ·  soon ·  helping  *(init: ing ·  migrant ·  are ·  oasis ·  guts)*
- `query R`: \xa0 · , · -center ·  something ·  and ·  center · 's ·  from  *(init: \xa0 · ended ·  film ·  something ·  really)*
- `query R_z`: , · -center ·  something ·  ( ·  and ·  center ·  from · —and  *(init:  an · ended ·  a ·  something ·  film)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.68, h0)
-  Brave New World, titled A Brave New⟦ World⟧  →  ⟪Tag⟫ Archives  (0.52, h0)
-  change in your job, such as your⟦ business⟧  →  ⟪Have⟫ you  (0.48, h0)
- 19, 2013⏎⏎Filed under⟦:⟧  →  ⟪K⟫ur  (0.51, h1)
-  war start.⏎⏎Us china trade war start⟦Did⟧  →  ⟪﻿⟫Us  (0.65, h0)
-  militarization / FRFI 211 Oct⟦ /⟧  →  ⟪Col⟫omb  (0.54, h1)

#### L4 kv0 c31 (head h1) — work 0.022, rate 0.476 | cos(k, init)=0.20, cos(q, init)=0.29, cos(k, q)=+0.51

**Lens reads (trained; init in parentheses):**

- `key S`:  sexually ·  tobacco ·  malt ·  lawn ·  Crimea ·  tidal · Florida ·  influenza  *(init: graphql ·  GraphQL · GST ·  Garn ·  GST)*
- `key S_z`: .randint · ={" · .bc · ład ·  Malays · elaide · _battery · berries  *(init: graphql ·  GraphQL ·  Garn ·  garn ·  gore)*
- `key R`:  babes · Their · ishops ·  ect · INV · Normals · .Queue · SCO  *(init: igi · ield · ritte · Special · igit)*
- `key R_z`:  (* · .Queue · ")( ·  ect · ocity · zM · ishops ·  \\(  *(init: Special ·  SPECIAL · ategory · ritte · YP)*
- `query S`:  Muslims ·  cities ·  rivers ·  sea ·  farmers ·  agricultural ·  agriculture ·  millions  *(init: -g ·  fat · -G ·  Giant · \tg)*
- `query S_z`:  Muslims ·  sea ·  Vikings ·  farmers · cities ·  Agricultural ·  million ·  athletes  *(init: -G · -g ·  Giant · \tg · G)*
- `query R`:  (. · ware · /column · -cond · lug · foreign · ystem · ocity  *(init: /categories · uber · /category ·  estimated ·  feared)*
- `query R_z`:  (. · foreign · /column ·  Prest ·  ra · -cond ·  MEP · -at  *(init: '}\n · /categories ·  feared · Categories · /category)*

**Top keys:**

-  an incredible part of a diverse system (like aqu⟪ac⟫ulture),
- , occasional walking, e.g. drivers, assembly⟪ line⟫ workers⏎
-  via balance of different activities like translation of new⟪ proteins⟫, ch
- ) Which are both necessary to release Healthy Eggs during⟪ ov⟫ulation.⏎
-  cord and controls survival functions, such as breathing,⟪ heart⟫ rate,
- ⏎⏎The cost of 15 kgs. of⟪ sugar⟫ is Rs
-  has been producing high quality products, mainly chairs and⟪ tables⟫, which
- linka tourney. (Frontenacs def⟪enc⟫eman Taylor

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  products including fruit, pork, and steel⟦ pipes⟧  →   fruit, pork, and steel⟪ pipes⟫.W  (0.93, h1)
-  production of FSH (Follic⟦le⟧  →   of FSH (Fol⟪lic⟫le  (0.29, h1)
-  for marketers spanning the media & entertainment,⟦ retail⟧  →   spanning the media & entertainment,⟪ retail⟫,  (0.89, h1)
-  you select IMAP as protocol and NOT⟦ POP⟧  →   IMAP as protocol and NOT⟪ POP⟫]⏎  (0.77, h1)
-  Heavy activity e.g. farmers, labour⟦ers⟧  →   e.g. farmers, labour⟪ers⟫,  (0.60, h1)
-  technical means for the domination of its own⟦ country⟧  →   for the domination of its own⟪ country⟫.  (0.70, h1)

#### L4 kv0 c81 (head h1) — work 0.018, rate 0.498 | cos(k, init)=0.46, cos(q, init)=0.36, cos(k, q)=+0.67

**Lens reads (trained; init in parentheses):**

- `key S`:  community ·  GDPR ·  industry · .experimental ·  Entrepreneur ·  blog ·  YA ·  academia  *(init: ryn · ２０ ·  Newsletter · -contrib · anut)*
- `key S_z`: .experimental · xDA · +% ·  NCAA ·  YA ·  Geoff · .OS · /env  *(init:  Patreon · _shuffle · Donate · ="../../ ·  Newsletter)*
- `key R`: zie ·  Proposal · lius · lio · odia · rarian ·  » · lify  *(init: who · urgeon ·  Choir · itia · .Publish)*
- `key R_z`:  Proposition ·  stakeholders · rarian ·  Proposal · rq ·  clic ·  proposing ·  proposes  *(init: .Publish ·  recycl · Invite ·  Collabor ·  Publish)*
- `query S`:  communities ·  landscape ·  community ·  GDPR ·  globally ·  Colleges · +% ·  Geography  *(init:  PACK ·  Newsletter ·  announce ·  Patreon ·  Reviews)*
- `query S_z`: +% ·  Cosmos ·  Geography · Nation ·  Colleges ·  Nationwide ·  GDPR · andscape  *(init:  Newsletter ·  PACK ·  Patreon · ublisher ·  donated)*
- `query R`: LC · moid · /package · rene · stuff · -cert · yle · rangle  *(init: ellation ·  Blaze ·  moderator · hal ·  Blog)*
- `query R_z`:  flourishing · -cert ·  uphe ·  kale · (Node · LC ·  aio ·  nerd  *(init:  Blaze ·  moderator · ellation ·  FINAL ·  Blog)*

**Top keys:**

-  OR⏎⏎Center for Problem-Oriented Policing⟪⏎⏎⟫Powerd
- .⏎⏎The Daily Intake Calculators provided on this⟪ website⟫ have been
-  mistakes. It turns out that this solar tiny house⟪ article⟫ is probably
-  our results are relevant for a wider research⟪ community⟫ and for
- rief of Year 2018⏎⏎As 201⟪8⟫ draws to
-  arrival of Christmas and never really delivering, with higher⟪ education⟫ experiencing it
-  on my promise to continue the series on game writing⟪ on⟫ Wednesday,
-  · Esoteric · Meditation⏎⏎Part of a series⟪ on⟫⏎⏎⏎B

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , the leading science authority for managing the⟦ nation⟧  →   leading science authority for managing the⟪ nation⟫’s  (0.79, h1)
-  liability. Click here to read our full⟦ website⟧  →   Click here to read our full⟪ website⟫ disclaimer  (0.38, h1)
- ⏎Martell Brothers Studios, LLC is⟦ an⟧  →   -- Martell Brothers Studios,⟪ LLC⟫ is  (0.23, h1)
-  build-up of US military power in the⟦ region⟧  →  ised its military infrastructure in South⟪ America⟫ so  (0.40, h1)
-  Christmas and never really delivering, with higher⟦ education⟧  →   never really delivering, with higher⟪ education⟫ experiencing  (0.85, h1)
- Other suggestions?⏎⏎share¦improve this⟦ question⟧  →  ?⏎⏎share¦improve this⟪ question⟫⏎  (0.71, h1)

### L4 kv1

#### L4 kv1 c124 (head h3) — work 0.072, rate 0.440 | cos(k, init)=0.38, cos(q, init)=0.79, cos(k, q)=-0.02

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  arguably ·  enact ·  However ·  largely ·  sincerely · However ·  widely  *(init: tbody · ")},\n · ']},\n · )},\n · nThe)*
- `key S_z`: Rather ·  enact ·  Thankfully ·  considerably ·  sincerely · _about ·  \u200b\u200b · However  *(init: tbody ·  the ·  The · The · nThe)*
- `key R`:  â · ”: ·  так · gne · ANA ·  analyzes ·  trop · lijk  *(init:  there · edian ·  newIndex ·  what ·  here)*
- `key R_z`:  â ·  :)\n ·  trop ·  :( ·  analyzes ·  ty ·  так ·  medium  *(init:  there ·  what ·  newIndex ·  ASS ·  theoretical)*
- `query S`:  village ·  TW · \ttree ·  yesterday · \tpart ·  ten · (tm ·  mainly  *(init:  car ·  small ·  short ·  rain · \tis)*
- `query S_z`: \tpart ·  TW · (tm · \tbr ·  head · \ttree ·  thereof · -General  *(init: \tis · \tbe ·  car ·  Separate ·  small)*
- `query R`:  and · , ·  to · \n\n · -sub · ... · \n · 's  *(init:  and · -core · rock · -sub · -level)*
- `query R_z`:  and ·  to · , · -sub · ... ·  sub · \n\n ·  this  *(init:  and · -t · -sub · -core ·  sub)*

**Top keys:**

-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  which nothing, not even light, can escape.⟪ The⟫ theory of
-  manufacturing approach could sell similar products at lower prices.⏎⏎⟪In⟫ addition,
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , I will recommend using PEAR's⟦ Net⟧  →  ⟪Take⟫ the  (0.75, h3)
-  Chuugaku — solarblade @ ⟦6⟧  →  ⟪K⟫ur  (0.72, h3)
- ⏎Noble Eightfold Path⏎The⟦ Five⟧  →  ⟪Psych⟫ology  (0.76, h3)
-  gland duct with the rest being in the⟦ par⟧  →  ⟪Select⟫ Page  (0.72, h3)
-  found in North America from east of the⟦ Great⟧  →  ⟪Act⟫ias  (0.64, h3)
-  major players such as Speedway, Hess,⟦ Sun⟧  →  ⟪What⟫ Are  (0.76, h3)

#### L4 kv1 c71 (head h2) — work 0.034, rate 0.447 | cos(k, init)=0.22, cos(q, init)=0.37, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`: NEWS · spiel ·  Thesis · VM · otropic · MAN · (slice ·  Pressure  *(init: _HP · chip ·  Pump ·  Configuration · PHP)*
- `key S_z`: oram · _import · otropic · ">< · roit · ！” · blob · .cs  *(init: _HP · chip · .share · .! ·  funcion)*
- `key R`: -M · ]\n\n ·  where · stant · ()")\n ·  actually · "]\n\n · éric  *(init:  Rounds · ở ·  BOTH · erre · Will)*
- `key R_z`: -M · ]\n\n · "])\n\n · ])\n\n ·  where ·  Dave ·  literally · "]\n\n  *(init: Will ·  throughout · .Full ·  dés · -J)*
- `query S`:  essence ·  soul ·  guts ·  patch ·  nutshell ·  blob ·  souls ·  woman  *(init: (ip ·  RECT ·  Chlor · SYSTEM ·  emits)*
- `query S_z`:  nutshell ·  guts ·  soul ·  patch ·  bridge ·  essence ·  snaps ·  learn  *(init: .getBlock ·  RECT ·  UNICODE · SYSTEM · (ip)*
- `query R`:  on · , ·  from · -type ·  of ·  and ·  agent · ended  *(init:  rounds ·  Rounds · round · iy · upt)*
- `query R_z`:  on · , ·  from ·  of · -type · -h · -def · 9  *(init: June ·  rounds ·  June ·  Rounds · round)*

**Top keys:**

-  refuse and hockey excrement.⏎⏎Leafland⟪ is⟫ a mess
-  12/26/2012 -- Martell⟪ Brothers⟫ Studios,
-  great cocktail. The main protein (ovalbumin⟪),⟫ in eggs
-  Topics⏎⏎Dharma wheel 1⏎⏎Samatha⟪ (⟫Pā
-  For LinkedIn's Endorsements⏎⏎David Berkowitz⟪ is⟫ vice president
- .⏎Words appear on the screen.⏎⏎‘Combatant⟪ No⟫. 
- ⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald Sterling⟪,⟫ Free Speech
-  Contributing to Crimes Against Tourists⏎⏎⏎Tourism⟪ is⟫ an interactive

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  I know. Everyone is living together at⟦ Fraser⟧  →  ery Cross by Diana Gabald⟪on⟫ Online  (0.36, h2)
-  can take instruction in enriched classes like “⟦Media⟧  →  ⟪Canadian⟫ high  (0.56, h2)
-  in exploiting human weaknesses. The modus⟦ operand⟧  →  ⟪Cy⟫ber  (0.54, h2)
-  clearly different.⏎⏎He must be from the⟦ Leader⟧  →  ⟪Chapter⟫   (0.20, h2)
- , I mean thank you, Indian Idol⟦!⏎⏎⏎⟧  →   mean thank you, Indian Idol⟪!⏎⏎⏎⟫m  (0.54, h2)
-  lax with their standards. Whatâ€™⟦'⟧  →   their standards. Whatâ€™⟪'⟫ great  (0.61, h2)

#### L4 kv1 c6 (head h2) — work 0.015, rate 0.555 | cos(k, init)=0.20, cos(q, init)=0.05, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`:  unnoticed · -reviewed ·  awaiting ·  newPos ·  simply ·  plag · います ·  ultimately  *(init: ."\n\n\n · …\n\n\n · '))\n\n\n ·  })\n\n\n · })\n\n\n)*
- `key S_z`: .fetchone · います · ENSIONS · -reviewed ·  título · 以上 ·  plag · уг  *(init: .\n\n\n\n · 一页 ·  django · ."\n\n\n ·  Britann)*
- `key R`: rir · riad · macros · iego · .bc · 。「 ·  anzeigen · )._  *(init:  blister ·  Whether · änge · AIL · areth)*
- `key R_z`: .To ·  rund ·  anzeigen · .rad · rir ·  flea ·  frame · 。<  *(init:  blister ·  Whether ·  whether · Whether ·  barrel)*
- `query S`: })", · })\r\n\r\n · ")} · "]). · ูล · :") ·  })\n\n\n · ")),  *(init: )'],\n · …\n\n\n ·  ...\n\n\n\n · ,...\n\n ·  -*-\n)*
- `query S_z`: })", · ='') · ))? · .lbl · ูล · "]); ·                                                                          · /'.  *(init: ASHINGTON · tplib · WASHINGTON · ,last ·  Cosby)*
- `query R`: inx ·  Rit ·  wz · '): · dns ·  '. · ombok · odos  *(init:  rejo ·  Sons ·  Shorts ·  nation · andan)*
- `query R_z`:  wz ·  Rit ·  CONTEXT · inx · ['_ · dns · xmm · '):  *(init: (None ·  Unlike ·  rejo ·  nation ·  Shorts)*

**Top keys:**

-  to your network in the USA. This will allow⟪ you⟫ to remote
- bies were to ever learn about it, it would⟪ be⟫ chaos.⏎
-  join in the NATO build-up against Russia, announced⟪ it⟫ would be
-  four times as long to finish this one as it⟪ did⟫ the other
-  Guillermo’s Furniture Store to thrive due to the⟪ abundant⟫ supply of
-  you mean by 'PHP Email Migration', as I⟪ don⟫'t see
-  the big party!⏎⏎We started the day off by⟪ going⟫ to Church
-  a relationship based on common values and was characterized by⟪ deep⟫ friendship and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  I know. Everyone is living together at⟦ Fraser⟧  →  ery Cross by Diana Gabald⟪on⟫ Online  (0.36, h2)
- , here is the sample workflow for Mozilla⟦ Thunder⟧  →  , microsoft outlook, Mozilla Thunder⟪bird⟫,  (0.86, h3)
- 3389 (RDC) on your⟦ USA⟧  →   up port forwarding on the USA⟪ router⟫ to  (0.63, h3)
-  2000 node cluster and measuring nam⟦en⟧  →  DFS Scalability: namen⟪ode⟫ throughput  (0.90, h3)
-  Have you ever been to brunch at the⟦ Blue⟧  →   and then heading to the Blue⟪ Moose⟫ for  (0.93, h3)
-  settling their differences as friends and allies.⏎⏎⟦   ⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.32, h2)

#### L4 kv1 c44 (head h3) — work 0.013, rate 0.425 | cos(k, init)=0.46, cos(q, init)=0.56, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\r\n\r\n · !\n\n\n · "\n\n\n · ?\n\n\n · )\n\n\n · .\n\n\n · }\n\n\n\n · .\n\n\n\n\n  *(init: testdata · )\n\n\n\n · ]\n\n\n\n · '\n\n\n\n ·  :\n\n\n\n)*
- `key S_z`: !\n\n\n · \r\n\r\n\r\n · \n    \n · \n\n\n · .).\n\n · ?\n\n\n · .\n\n\n\n\n · .\n\n\n  *(init: testdata · dating · logout · Hide · (tk)*
- `key R`:  también · atomy · etheless · alyze · atre · ]</ ·  também · .le  *(init: weis · ltk · marks · mine · struments)*
- `key R_z`: etheless ·  también · .le · atomy ·  também · crease · oomla · ]</  *(init: weis · .le · ltk · marks · UILTIN)*
- `query S`:  ;)\n\n · ?\n\n\n\n · "/>\n · ♪\n\n ·  []\n\n ·  ''\n\n · =\n\n ·  ?>\n  *(init: \t\t\n\t\n ·         \n    \n · (ss ·  Tat ·  tst)*
- `query S_z`: "/>\n · ?\n\n\n\n ·  []\n\n · (...)\n · =""/>\n · =\n\n · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n ·  &\n  *(init:  gst ·  tst ·  Tat ·  Gst · \t\t\n\t\n)*
- `query R`: S · och · (S · rett · -S · bens · /S · arg  *(init: ress · orno · hawk · ually ·  approached)*
- `query R_z`: (S · S · The · -S · /s · Someone · /S · .controller  *(init: -lo · -t ·  approached · ress · /s)*

**Top keys:**

-  him from the barbaric deviation of his philosophy.⏎⏎⏎⟪an⟫ilkur
- iae. eLIFE. 43 pages.⏎⟪Ac⟫ademic literature
-  of rational discourse is exploited in modern dictatorships:⏎⏎⏎⟪And⟫ from here
- rp, I mean thank you, Indian Idol!⏎⏎⏎⟪m⟫egan said
- , so don't let this article discourage you!⏎⏎⟪So⟫ You Think
- um and the brain stem(diancephalon).⏎⏎⟪The⟫ cortex is
-  about sustainable fisheries and farmed seafood, etc.⏎⏎⟪ha⟫agand
- ie⏎⏎We are finally doing something evil-like.⏎⏎⏎⟪It⟫ is morning

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 2. Being broke is no joke haha⟦⏎⟧  →   read I've been reading.⏎⟪4⟫.  (0.46, h3)
- . You report the theft to the police⟦.⏎⏎⟧  →  . You notify the police.⏎⏎⟪Your⟫ children  (0.47, h3)
- , heart rate, consciousness and alertness⟦.⏎⏎⟧  →   for emotional and personality traits.⏎⏎⟪The⟫ cere  (0.20, h3)
-  city who you have to get approvals from⟦.⏎⏎⟧  →   and Boston are not growing.⏎⏎⟪Q⟫:  (0.49, h3)
-  The patient gradually progresses toward dementia and paralysis⟦.⏎⏎⟧  →   deprivation⏎Heavy metal toxicity⏎⏎⟪Less⟫ Well  (0.48, h3)
- -backcasting-and-difference-forecasting⟦/⏎⏎⟧  →   does not give accurate prediction.⏎⏎⟪(⟫1  (0.36, h3)

### L4 kv2

#### L4 kv2 c5 (head h4) — work 0.061, rate 0.670 | cos(k, init)=0.20, cos(q, init)=0.43, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  inventions · -person ·  villages ·  BIG ·  skills ·  Cells ·  weil ·  rituals  *(init: cid ·  convened ·  therefore ·  Therefore ·  🙂\n\n)*
- `key S_z`:  sociales · .Results · babel · DIG ·  SIGNAL · -person ·  Yug ·  acceler  *(init: cid · ================================================================================ · apters · CONTENT · posium)*
- `key R`:  the ·  this · anker · amon ·  on · ard · :\n · -on  *(init: apro · cancel ·  Subject ·  Summary · ază)*
- `key R_z`:  the ·  this ·  on · , · -on · amon · anker · ard  *(init:  Summary · cancel · apro · -summary · _client)*
- `query S`:  suddenly ·  strangely ·  ironically ·  oddly ·  understandably ·  sadly ·  shy ·  quirky  *(init:  proposals ·  proposal ·  insight ·  glance ·  understandably)*
- `query S_z`:  suddenly ·  ironically ·  strangely ·  sadly ·  shy ·  sorrow ·  possibly ·  juste  *(init:  proposals ·  glance ·  flurry ·  proposal ·  über)*
- `query R`:  pure ·  commissions ·  person ·  hyp ·  commission ·  purely ·  remin ·  patient  *(init:  colour ·  color · paring ·  Color · color)*
- `query R_z`:  pure ·  purely ·  commissions ·  person ·  remin ·  Gary ·  hyp ·  commission  *(init: paring ·  color ·  colour ·  Color · color)*

**Top keys:**

- 2009⏎⏎Expelled from its Manta military⟪ base⟫ in Ecuador
-  eyes, but what comes into my view is a⟪ woman⟫ crying tears
- . Peak⏎⏎The Problem of Crimes Against Tourists⟪⏎⏎⟫This guide
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
- As 2018 draws to a close, cybersecurity⟪ breaches⟫ continued unab
-  of ⏎      time. The mentioning of the command⟪ sends⟫ shivers
-  project for "Martell TV", a free mobile⟪ application⟫ to allow
-  of “Schizophrenia”⏎⏎Excerpted from⟪ Nutrition⟫ and Mental

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  is Rs. 572. What is⟦ the⟧  →  Aptitude - All⟪igation⟫ Or  (0.83, h4)
- The people who cry, “Defund⟦ the⟧  →  Why “Defund the Police⟪”⟫ is  (0.29, h4)
- 21 Minutes ago!⏎⏎The Fiery Cross⟦ Reviews⟧  →   Cross by Diana Gabaldon⟪ Online⟫⏎⏎⏎⏎  (0.46, h4)
- , onions and the true lilies.⏎⏎⏎⟦   ⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.72, h4)
- -forecasting/⏎⏎Other suggestions?⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.86, h4)
-  of Uranus is definitely an unexpected change⟦ in⟧  →   the influence of a Uranus⟪ transit⟫.  (0.25, h4)

#### L4 kv2 c69 (head h5) — work 0.031, rate 0.363 | cos(k, init)=0.41, cos(q, init)=0.81, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · The ·  The · nThe · \tThe · >The ·  THE ·  This  *(init: tbody · ")} · )))))\n · })"\n · ()))\n\n)*
- `key S_z`:  a · This ·  This · It ·  an · \tthe ·  It ·  A  *(init: tbody ·  the · The ·  The · the)*
- `key R`: oretical ·  whole · ’re ·  same ·  slightest ·  term ·  general · ь  *(init: _REAL · +": · ideos · OID · urret)*
- `key R_z`: 里 ·  whole ·  gym · letic ·  far ·  seemingly ·  Gym · ’t  *(init: _REAL · +": · urret · _near · ideos)*
- `query S`:  Soon · Soon ·  sincerely ·  meticulously ·  soul ·  soon ·  solely ·  soak  *(init:  soon ·  cleanly ·  Europe ·  blunt ·  Soon)*
- `query S_z`:  soak ·  sincerely ·  soaking ·  forehead ·  cine ·  conceivable ·  freely ·  Soon  *(init:  cleanly ·  stout ·  neatly ·  blunt ·  brav)*
- `query R`: ely ·  terms · -based ·  term · ists · arse ·  and ·  survival  *(init: -based ·  and · ely · -rich ·  terms)*
- `query R_z`: ely · -based ·  grass ·  Mort ·  terms ·  fully ·  phrases ·  distingu  *(init: -based · -rich ·  and ·  with · ely)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ians can solve their problems, and the⟦ people⟧  →  ⟪Ay⟫iti  (0.65, h5)
-  clear that a woman had anointed Jesus⟦ with⟧  →  ⟪Thursday⟫,  (0.61, h4)
- IRE) -- 12/26/⟦201⟧  →   -- 12/26/⟪201⟫2  (0.44, h5)
-  format.⏎⏎EID Johnson JR. Es⟦cher⟧  →  ⟪⏎⏎⟫Volume  (0.40, h4)
-  features a schedule and score board that showcase⟦ local⟧  →  ⟪Restaurant⟫ Development  (0.43, h5)
-  go for information on sustainable seafood in the⟦ US⟧  →  ⟪Tag⟫ Archives  (0.25, h5)

#### L4 kv2 c50 (head h4) — work 0.023, rate 0.451 | cos(k, init)=0.79, cos(q, init)=0.88, cos(k, q)=+0.39

**Lens reads (trained; init in parentheses):**

- `key S`: `;\n\n · `;\n ·  '';\n\n · .`);\n ·  "";\n\n · };\n\n ·  ();\n · (),\n\n  *(init: "};\n\n · ".\n\n\n\n · .\n\n\n\n ·  ..\n\n · .\r\n\r\n)*
- `key S_z`: `;\n · `;\n\n · .`);\n · }`;\n · ，\n ·  '';\n\n ·  ();\n · (),\n\n  *(init: =============\n · `;\n\n ·   \r\n ·  \n\n\n · ==============\n)*
- `key R`: nas · \xa0 ·  \\\n\n · \u200b\n\n · \xa0\xa0 · kar · thus · arma  *(init: ruz · ören ·  swo · iid · oop)*
- `key R_z`:  \\\n\n · .art · .legend · Remark · kar ·  Therefore ·  instagram · See  *(init:  Remark · .nodeName ·  Obviously · invest · [item)*
- `query S`: __))\n · \t   \n · ++){\n ·           \r\n · );\r\n · \n                \n · ();\n · {\n  *(init:           \r\n · \t\t\t\t\t\r\n ·  Boundary · oundary · \t\t\t\t\t\n)*
- `query S_z`: __))\n · ();\n · ++){\n · );\r\n · \t   \n ·           \r\n · {\n · (),\r\n  *(init: oundary · \t\t\t\t\t\r\n ·           \r\n · \t\t\t\t\r\n · //\n)*
- `query R`: .ud ·  myself ·  Yours ·  yourselves ·  Your ·  [\n\n · alle ·  Implementation  *(init: alle ·  myself · lef · chema ·  clergy)*
- `query R_z`: .ud ·  [\n\n ·  clergy · 91 · elite ·  Moving ·  Implementation ·  Guitar  *(init:  clergy · alle · 91 · chema ·  nickel)*

**Top keys:**

-  health, however, can cause serious complexes in males⟪.⏎⏎⟫deca
-  facts about sustainable fisheries and farmed seafood, etc⟪.⏎⏎⟫haag
-  to disagree,' settling their differences as friends and allies⟪.⏎⏎⟫    At
- ceptions that cause schizophrenia is shown in the table below⟪.⏎⏎⟫Causes
-  stages of their lives and as their activity level varies⟪.⏎⏎⟫A very
-  to be that person they look up to". ⟪⏎⏎⟫Tru
-  of tea and 27 kgs. Of rice⟪?⏎⏎⏎⏎⟫⏎⏎⏎548
- , tulips, onions and the true lilies⟪.⏎⏎⏎⟫    Lily

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ips, onions and the true lilies⟦.⏎⏎⏎⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.74, h4)
-  the percentage of sugar in the solution?⏎⏎⏎⏎⟦⏎⏎⏎⟧  →   material (in rupees)?⟪⏎⏎⏎⏎⏎⏎⟫A  (0.31, h5)
-  been dubbed “the natural Clomid,”⟦⏎⟧  →   “the natural Clomid,”⟪⏎⟫     (0.95, h5)
-  and the companies direct costs would decrease significantly⟦.⏎⏎⟧  →   companies direct costs would decrease significantly⟪.⏎⏎⟫Overall  (0.31, h5)
-  S. needs China more than vice versa⟦.⏎⏎⟧  →   needs China more than vice versa⟪.⏎⏎⟫Timeline  (0.62, h5)
-  does not necessarily assure you the correct prediction⟦.⏎⏎⟧  →   necessarily assure you the correct prediction⟪.⏎⏎⟫Understanding  (0.46, h5)

#### L4 kv2 c54 (head h4) — work 0.015, rate 0.432 | cos(k, init)=0.49, cos(q, init)=0.39, cos(k, q)=+0.32

**Lens reads (trained; init in parentheses):**

- `key S`:  NOW · Thread · Reset ·  conceptual ·  remix ·  awhile ·  Heller ·  Enlight  *(init:  __(' · 。（ ·  _(' · (Photo · (P)*
- `key S_z`: rotate · indsight ·  KeyEvent ·  Heller · Thread · Reset · raquo · halt  *(init:  __(' · 。（ ·  _(' · .thumb · (Edit)*
- `key R`: ран · otate · ock · ikon · ABEL · ucs ·  cis · erview  *(init: )... ·  sway · undra ·  thereof · ,:])*
- `key R_z`: ран · otate ·  Playoff · .tem · 置 · ock ·  cis · ikon  *(init: ,:] ·  sway · )... · undra · )*)*
- `query S`: \t   \n · \n                        \n · )))\n\n\n · éal · ***\n ·  +\n\n ·  \t\n ·  memb  *(init:  Inhal ·  article ·  archives ·  caut ·  edited)*
- `query S_z`:  memb · conde · lad · orative ·  histo · \n                        \n · stro · ispens  *(init:  Inhal ·  caut ·  edited · ewriter ·  article)*
- `query R`: ideo · School · alse · }¦ · seen · gi ·  mét · ycle  *(init:  fuller · umo ·  thumbnail ·  publisher ·  Copyright)*
- `query R_z`: _success · School · seen · _CHILD · ycle · }¦ ·  recursos · ideo  *(init:  thumbnail ·  publisher · .....\n\n ·  fuller ·  Insider)*

**Top keys:**

-  OR⏎⏎Center for Problem-Oriented Policing⟪⏎⏎⟫Powerd
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- 2012⏎⏎Gracen's 4th Birthday⟪!⏎⏎⟫On April
- ” is the Most Ridiculous Thing I’ve⟪ ⟫Heard
- geny.onishchenko@uib.no⏎⟪ ⟫ • Phone
- elle’ tale of first love is hard to resist⟪⏎⏎⟫Gabri
-  2014⏎⏎Sisterhood of the World⟪ Blog⟫gers Award
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  thank you, Indian Idol!⏎⏎⏎megan⟦ said⟧  →  , Indian Idol!⏎⏎⏎megan⟪ said⟫...⏎⏎  (0.35, h4)
-  would continue to prioritize cybersecurity and data privacy⟦.⏎⏎⟧  →  rief of Year 2018⟪⏎⏎⟫As  (0.41, h4)
- 44 23⏎  • Visitor Address⟦⏎⟧  →  ishchenko@uib.no⟪⏎⟫   (0.53, h4)
- 719 852 1023?⏎⏎⏎⏎⏎⏎⏎⟦How⟧  →  Apt⟪itude⟫ -  (0.33, h4)
-  the Most Ridiculous Thing I’ve⟦ ⟧  →   Ridiculous Thing I’ve⟪ ⟫He  (0.87, h5)
-  do it!' and then it happened".⟦ ⟧  →  !' and then it happened".⟪ ⟫⏎⏎  (0.89, h5)

### L4 kv3

#### L4 kv3 c71 (head h7) — work 0.071, rate 0.632 | cos(k, init)=0.21, cos(q, init)=0.17, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  inventions ·  invented ·  hypocrisy ·  obsession ·  gadget ·  similarities ·  fashionable ·  evolve  *(init:  Tyson ·  Blockchain · ...">\n ·  Elon ·  Io)*
- `key S_z`:  inventions · shoot · .Results ·  hypocrisy ·  gadget ·  invention · .DisplayName · plants  *(init:  Tyson ·  Elon · economic ·  Io ·  Geographic)*
- `key R`: :\n\n ·  and · : · :\n · , ·  from ·  the ·  each  *(init: -connected ·  Billion ·  billionaire ·  mano ·  hvor)*
- `key R_z`: , ·  and ·  from · : ·  in · :\n\n ·  the · :\n  *(init: -connected ·  hvor ·  Billion ·  billionaire ·  hacker)*
- `query S`:  freaking ·  supposedly ·  officially ·  gameplay ·  strangely ·  kinda ·  purposely ·  folks  *(init:  Walmart ·  bitcoin ·  cryptocurrency · Crypto ·  crypto)*
- `query S_z`:  freaking ·  эт ·  purposely ·  gameplay ·  cleanly ·  purely ·  magically ·  supposedly  *(init:  Walmart ·  bitcoin ·  cryptocurrency · bitcoin ·  Nets)*
- `query R`:  field ·  here ·  fields · Visibility · field · cone · hem ·  posed  *(init: tm · ial ·  sunk ·  billions · BP)*
- `query R_z`:  fields · Visibility ·  field ·  posed · posed · KO · cone · -field  *(init: BP ·  图 · _verification ·  sunk ·  Img)*

**Top keys:**

-  211 October / November 2009⏎⏎Exp⟪elled⟫ from its
-  take si and what dosage?⏎⏎I have really long⟪ cycles⟫ at the
- Buddhism and psychotherapy⏎⏎Four Noble⟪ Truth⟫s⏎
-  – Go! Go! Here We Go! Rock⟪ Lee⟫/Oton
- , can cause serious complexes in males.⏎⏎deca⟪ cycle⟫ results bold
- . The house was on fire!⏎Recalling her⟪ training⟫ from school
-  a compelling show. Yes, it is the train⟪ wreck⟫ that happens
-  popular (and insightful) work, A Brave New⟪ World⟫, titled

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Thomas Jefferson:⏎⏎“If a nation expects to⟦ be⟧  →   Thomas Jefferson:⏎⏎“If a nation⟪ expects⟫ to  (0.93, h7)
- agra: A disease caused by a lack⟦ of⟧  →   dementia and paralysis.⏎⏎Pell⟪agra⟫:  (0.69, h7)
-  IS tied to the series and is about⟦ Rock⟧  →  ! Here We Go! Rock⟪ Lee⟫/O  (0.28, h7)
-  is living together at Fraser's Ridge.⟦ Jamie⟧  →   like one big, ongoing Out⟪lander⟫ movie  (0.91, h7)
- , however, can cause serious complexes in⟦ males⟧  →  ⏎⏎types of gynecom⟪ast⟫ia  (0.44, h7)
-  about taking over the counter items to boost⟦ fertility⟧  →   over the counter items to boost⟪ fertility⟫.⏎⏎  (0.32, h7)

#### L4 kv3 c81 (head h6) — work 0.028, rate 0.378 | cos(k, init)=0.37, cos(q, init)=0.82, cos(k, q)=+0.32

**Lens reads (trained; init in parentheses):**

- `key S`:  The · tbody · The · nThe ·  THE · \tthe ·  the · \tThe  *(init: tbody ·  )),\n · "]),\n · )',' · ')),\n)*
- `key S_z`: tbody ·  a ·  an · ------\n\n · Proceed ·  A · ="">\n ·  ///\n  *(init: tbody ·  the ·  The · The · the)*
- `key R`:  term · oretical ·  saying · essen ·  humble ·  really · opr · etically  *(init: ели ·  herself · oretical · acas · edith)*
- `key R_z`:  saying ·  really ·  humble ·  term ·  pretty · ressed ·  faire · prisingly  *(init:  fileType ·  simplest · prisingly · ели · Issues)*
- `query S`:  lately ·  sparkle ·  lust ·  blind ·  soon ·  shy ·  slim ·  oasis  *(init:  sparkle ·  shy ·  soaking ·  spacious ·  oasis)*
- `query S_z`:  blind ·  lust ·  wrist ·  oasis ·  thwart ·  protr ·  welding ·  sift  *(init:  soaking ·  oasis ·  sift ·  soaked ·  shy)*
- `query R`: \xa0 · \xa0\n ·  and ·  customer · -center · , ·  kitchen ·  center  *(init:  and ·  terms ·  effectively ·  from · -and)*
- `query R_z`:  kitchen · \xa0 · -center · , ·  and ·  when ·  customer ·  customers  *(init:  and · -and ·  effectively ·  terms ·  from)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  does binary options brokers make money⏎⏎Instant⟦ payments⟧  →  ⟪Gain⟫ up  (0.65, h6)
- Powerd by University at Albany, SUN⟦Y⟧  →  ⟪201⟫5  (0.64, h6)
-  behind a smokestack in Kansas City.⏎⟦Photo⟧  →  ⟪New⟫ Research  (0.57, h7)
- ⏎⏎Raw eggs are all the rage these⟦ days⟧  →  ⟪Written⟫ by  (0.51, h6)
-  Action, activity and the chance to play⟦⏎⏎⟧  →  ⟪Say⟫ it  (0.67, h6)
-  Tristano, executive vice president at⟦ Techn⟧  →  ⟪Restaurant⟫ Development  (0.40, h6)

#### L4 kv3 c9 (head h7) — work 0.023, rate 0.485 | cos(k, init)=0.27, cos(q, init)=0.35, cos(k, q)=+0.64

**Lens reads (trained; init in parentheses):**

- `key S`:  tweaks · leshooting · Proposal · nek · rtype · Reviews · _RESULTS · .]\n\n  *(init:  Recommendations ·  Additional ·  detections ·  DETAILS · .Extensions)*
- `key S_z`: gtest · rtype · nek · utils · .libs · OLVE · Lastly · bursement  *(init:  DETAILS ·  detections · .sensor · _SWITCH ·  THIRD)*
- `key R`:  Cases ·  :)\n\n · .pair · urgeon ·  Tool · rq · anon ·  Case  *(init:  ourselves · ocate · awai · rid · omat)*
- `key R_z`:  Cases ·  :)\n\n ·  Nag ·  ;)\n\n · .First · ———————————————— · rq · 371  *(init: ocate · awai ·  using ·  approving · rid)*
- `query S`: !).\n\n · ").\n\n · .).\n\n · '\n\n\n ·  tweaks · '}\n\n · .]\n\n · .''\n\n  *(init:  prototype · Pair · Hint ·  Pair ·  trio)*
- `query S_z`: !).\n\n · eper · Suggestions · REFERENCE · .).\n\n · ").\n\n · '\n\n\n · ...]\n\n  *(init: Hint · Impl ·  STRUCT ·  Prototype ·  Proto)*
- `query R`:  ourselves ·  yourself ·  yourselves · pret ·  tarn ·  Cases · еб · :\n\n  *(init:  component ·  Addition ·  Component · bron · component)*
- `query R_z`:  mint ·  instantiated ·  tarn ·  ourselves ·  IP · Dic · pret ·  Cases  *(init:  Addition ·  component · (torch · (component ·  ingredient)*

**Top keys:**

-  can take to address the problem and to evaluate responses⟪.⟫ The guide
-  out to which I actually want to post a response⟪.⟫ So you
-  you why Indian Idol is becoming such a compelling show⟪.⟫ Yes,
- 'm including rebuttals to each one of my⟪ points⟫ below courtesy
- up vote 2 down vote accepted⏎⏎Your best⟪ option⟫ would be
-  language, comes up every now and then in forums⟪.⏎⏎⟫I suppose
- casting-and-difference-forecasting/⏎⏎Other suggestions⟪?⏎⏎⟫share¦
-  Brothers Studios, LLC is pleased to announce the launch⟪ of⟫ their 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  leaves next year) or even first base⟦.⏎⏎⟧  →   the real problems affecting the Dodgers⟪.⏎⏎⟫While  (0.52, h7)
-  structures already have their own lock. My⟦ proposal⟧  →   Bug⏎    • Status:⟪ Closed⟫⏎  (0.43, h7)
-  of climate change. The new study,⟦ while⟧  →   change. The new study,⟪ while⟫ rough  (0.10, h7)
- ell Brothers Studios' Indiegogo project⟦ is⟧  →   of their Indiegogo⟪ project⟫ for  (0.09, h7)
- -difference-forecasting/⏎⏎Other suggestions⟦?⏎⏎⟧  →  -forecasting/⏎⏎Other suggestions⟪?⏎⏎⟫share  (0.63, h7)
-  truly the most ridiculous thing I’ve heard⟦.⏎⏎⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.47, h7)

#### L4 kv3 c65 (head h7) — work 0.018, rate 0.414 | cos(k, init)=0.55, cos(q, init)=0.56, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`: \n\n\n\n\n\n\n\n\n · """\r\n · \n\n\n\n\n\n\n\n\n\n · ."""\n\n · )\n\n\n\n\n · """\r\n\r\n · '''\r\n · :\n\n\n  *(init: .DataFrame · akh ·  documentary · ={{ · _dependencies)*
- `key S_z`: UBLISH · """\r\n · /tags · '''\r\n · ."""\n\n · \n\n\n\n\n\n\n\n\n · (\n\n · :\n\n\n  *(init: .DataFrame · ={{ · "></ · .sup · .crt)*
- `key R`: *: · sla · :\n\n\n · :N · *N · undry · isha ·   \n\n\n  *(init: isl · rael · oggle ·  Osborne · rog)*
- `key R_z`: :N · *N · *: ·  LIST ·  passionately · isha · ceive · _crossentropy  *(init: .linalg · :NO · rael · .logo · ¦null)*
- `query S`: ,\\\n · ?>\n · ematics · ,...\n · ,...\n\n ·  '\n\n ·  \n            \n · ?>\n\n  *(init:  Zoom ·  carbon ·  Lever ·  Carbon ·  Hum)*
- `query S_z`: ,\\\n · ematics · Showing ·  Britann ·  noqa ·  ons · ,...\n · уд  *(init:  Zoom ·  Spiral · /cloud ·  Hum · Hum)*
- `query R`: marked · .await ·  Latest · mot · nofollow · bes · boxed · MS  *(init: vit ·  +\n\n · igm · upt ·  vídeo)*
- `query R_z`: marked · .await · mot ·  FS ·  -->\n\n ·  Linda · )* · andatory  *(init: vit ·  Stuart ·  vídeo ·  Indigenous · .video)*

**Top keys:**

-  at Albany, SUNY⏎Site Menu ▼⟪⏎⏎⟫Crimes
-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
- FRFI 211 October / November 2009⟪⏎⏎⟫Expelled
-  $1000⏎up to 92%⏎Minimum⟪ deposit⟫⏎only
-  Integral · Esoteric · Meditation⏎⏎Part of a⟪ series⟫ on⏎⏎⏎
-  Youtube Layout⏎⏎⏎Austin, TX -- (SBW⟪IRE⟫) --
- Escherichia coli Cluster Evaluation⏎⏎Cite⟪ This⟫ Article⏎⏎⏎
- 1⏎⏎Part-Timing at Evil Organization⏎Author⟪ /⟫ Cherub

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- -forecasting/⏎⏎Other suggestions?⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.73, h7)
-  if it was a production server.)⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.54, h7)
- ⏎Buddhism and psychotherapy⟦⏎⏎⟧  →  Psychology⟪ Wiki⟫⏎⏎⏎  (0.68, h7)
- Austin, TX -- (SBWIRE⟦)⟧  →  , TX -- (SBW⟪IRE⟫)  (0.87, h7)
-  FSNamesystem lock⏎⏎⏎⏎    • Type⟦:⟧  →  Uploaded⟪ image⟫ for  (0.78, h6)
- , you'll find more options.⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.62, h7)

### L4 kv4

#### L4 kv4 c70 (head h8) — work 0.042, rate 0.502 | cos(k, init)=0.38, cos(q, init)=0.30, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  arguably ·  onstage ·  understandably ·  ironically ·  overarching ·  colourful ·  endlessly ·  markedly  *(init: _the ·  Theo · :The · nThe · .The)*
- `key S_z`:  whopping ·  onstage ·  nutshell ·  markedly ·  notwithstanding ·  wherein ·  ironically ·  Thankfully  *(init: The ·  The · -the · _the · the)*
- `key R`: \xa0\n · \xa0 ·  \xa0 ·  \xa0 \xa0 · inki · \ufeff · \xa0\xa0 · gether  *(init: gra · ild · ember · AREST · ся)*
- `key R_z`:  \xa0 · \xa0\n · inki · 任 · \xa0 · \ufeff ·  \xa0 \xa0 ·  soit  *(init: gra ·  MX · AREST · .T · ."))*
- `query S`:  supposedly ·  kinda ·  arguably ·  weird ·  hopefully ·  astonishing ·  thing ·  pioneer  *(init:  theory ·  Theory ·  technician ·  theor ·  theoretically)*
- `query S_z`:  continual ·  thing ·  owning ·  supposedly ·  kinda ·  itself ·  astonishing ·  stray  *(init: _the · /the · -the ·  theory · the)*
- `query R`:  mort ·  af ·  which ·  when ·  upon ·  on · alls · ...\n\n  *(init: ting · ted · ical · orical · ological)*
- `query R_z`:  af ·  when ·  which ·  mort ·  as ·  upon ·  on ·  (  *(init: orical · ological · ical · ted · ting)*

**Top keys:**

- ain and Chang kick-started the show with h⟪azaar⟫ enthu
- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
-  so don't let this article discourage you!⏎⏎So⟪ You⟫ Think You
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  of the flowers to identify lilies and orchids⟪.⏎⏎⏎⟫    L
- , one person at a time, through 1⟪)⟫ immediate medical
-  how can we predict what exactly is inherently unpredictable?⏎⏎⟪Often⟫ times a

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  S. needs China more than vice versa⟦.⏎⏎⟧  →   needs China more than vice versa⟪.⏎⏎⟫Timeline  (1.00, h8)
-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.85, h9)
- 530 PART IV HIGHER FUNCTIONS A⟦ study⟧  →  ⟪Gain⟫ up  (0.72, h9)
-  nhs you can't find this much⟦.⟧  →   you can't find this much⟪.⟫ Medic  (0.96, h8)
- , the inner surface of the skull contains⟦ rib⟧  →  ⟪Brain⟫ Injury  (0.59, h9)
-  1 4 Each location features a⟦ schedule⟧  →  ⟪Restaurant⟫ Development  (0.54, h9)

#### L4 kv4 c26 (head h8) — work 0.019, rate 0.553 | cos(k, init)=0.22, cos(q, init)=0.27, cos(k, q)=+0.57

**Lens reads (trained; init in parentheses):**

- `key S`:  disproportionately ·  understandably · sanitize ·  sophistication ·  subtly ·  simplement ·  libertine · GraphQL  *(init:  advance ·  compete ·  automate ·  reflecting ·  specialize)*
- `key S_z`:  simplement · .dylib · ści · sanitize ·  disproportionately · abcdefghijklmnopqrstuvwxyz · ibbean · iciencies  *(init:  compete ·  boasted · advance ·  complic ·  advance)*
- `key R`: ienne · ourt · rowser · ollah · ând · antium · IAN · rape  *(init:  Meanwhile · ture · etti · similar · elmet)*
- `key R_z`: .websocket ·  Nass ·  Upon · ollah · ienne ·  Fortress ·  reconstructed · adb  *(init:  Meanwhile ·  Nina · etti ·  However · similar)*
- `query S`:  vaguely ·  ironically ·  murky ·  blatantly ·  desperately ·  kinda ·  freaking ·  precarious  *(init: Add · Conf ·  Div ·  Conf · Community)*
- `query S_z`:  vaguely ·  ironically ·  murky ·  wreckage ·  angrily ·  precarious ·  reminiscent ·  indirectly  *(init: Add ·  Conf ·  CONF · -grand · Conf)*
- `query R`: ize · asti ·  `` ·  `' · (Scene ·  `- · ру ·      *(init: etti · ella · y · cast · EEDED)*
- `query R_z`: ize · (Scene ·  `` ·     ·  `' · Upon · 身 ·  Upon  *(init: etti · cast · ella · _assoc · Cast)*

**Top keys:**

- , just like a perfect black body in thermodynamics⟪.⟫ Quantum mechanics
-  to disputes, derail negotiations or affect post-transition plans⟪.⏎⏎⟫Even if
-  pitching staff to Frank and Jamie McCourt's divorce⟪.⟫ But you
- , vomiting, dizziness and problems remembering or concentrating⟪.⟫ It can
-  etc.. Distortion of this balance is detrimental⟪.⟫ For example
-  of being wrong, since hockey is played on ice⟪.⏎⟫  
- ated to make headlines and causing widespread damages to enterprises⟪.⟫ The truth
- ibility’ for the Caribbean, Central and South America⟪.⟫ In May

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  wrong, since hockey is played on ice⟦.⏎⟧  →   since hockey is played on ice⟪.⏎⟫   (1.00, h8)
-  slipping (1 in 6,500⟦).⟧  →  1 in 6,500⟪).⟫ Now  (0.98, h8)
- , derail negotiations or affect post-transition plans⟦.⏎⏎⟧  →   negotiations or affect post-transition plans⟪.⏎⏎⟫Even  (0.96, h8)
-  their “liberty” to the military⟦.⏎⏎⟧  →  liberty” to the military⟪.⏎⏎⟫Since  (0.99, h8)
-  about the need for a more educated America⟦.⏎⏎⟧  →   need for a more educated America⟪.⏎⏎⟫We  (0.98, h8)
-  so doing regional tensions would be significantly reduced⟦.⟧  →   regional tensions would be significantly reduced⟪.⟫ After  (0.99, h8)

#### L4 kv4 c73 (head h8) — work 0.015, rate 0.439 | cos(k, init)=0.65, cos(q, init)=0.46, cos(k, q)=+0.63

**Lens reads (trained; init in parentheses):**

- `key S`: \tT ·  SH ·  Ac · .W · Pre ·  Pre ·  Am ·  PART  *(init: PRO ·  Com · Com · -de · .Cont)*
- `key S_z`:  Ran ·  ram · =T · \tT ·  Am ·  En ·  p · Pre  *(init: Proceed · PRO · -de ·  Com · .Cont)*
- `key R`: est · boards · fully · board · emaker ·  shoots · iter ·  next  *(init: er · ert · isc · ally · ions)*
- `key R_z`: est ·  that · boards ·  dumb ·  in · fully ·  kel · -of  *(init:  dumb · iple · 义 · ert · tre)*
- `query S`: \tb · \tT · \tW · -W · (w · .B · >B ·  MO  *(init: .COL ·  MO · _SOL · Operations · .mod)*
- `query S_z`: \tb · \tW · T ·  T · \tT · -W · o · ッ  *(init: .COL ·  MO · _SOL · _DISPLAY · .Pop)*
- `query R`: ef · aways · >// · cores · ummies · gings · alg · chas  *(init: ive · ions · hips · /Add · ary)*
- `query R_z`: ummies · ef · cores · >// · aways · inning · igers · jectives  *(init: hips · /Add · ions · ary · /add)*

**Top keys:**

-  legs underneath.⏎⏎I chose a TV unit - the⟪ L⟫ACK.⏎⏎
-  earn cryptocurrencies, firewood.⏎⏎⏎2. What is⟪ Pre⟫search?⏎⏎
-       could conclude, that maybe he just didn't⟪ EN⟫JOY
- .⏎⏎The $2,000 incentive for participating in⟪ Co⟫op the
- ⏎⏎⏎Track Listing⏎⏎  1. Go!⟪ Go⟫! Here
- .⏎⏎Calculate your Daily Intake Needs⏎⏎Use the⟪ DI⟫ calculator to
-  up there forever. Activity is not enough.⏎⏎⏎Is⟪ e⟫-learning caught
-  there a website to advise you when best to take⟪ si⟫ and what

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the Tibetan, the first syllable,⟦ sh⟧  →  y:⏎⏎The Tibetan term is⟪ shin⟫é  (0.15, h9)
-  realized that if I was wiring⟦ my⟧  →  that if I was wiring⟪ my⟫ tiny  (0.37, h9)
-  extended.⏎⏎IKEA funtimes⏎⏎I⟦ l⟧  →  IKEA funtimes⏎⏎I⟪ l⟫ugged  (0.91, h8)
- , that we have unveiled the power of⟦ LET⟧  →   we have unveiled the power of⟪ LET⟫.  (0.09, h9)
- 6 just because that's the days I⟦ took⟧  →   because that's the days I⟪ took⟫ cl  (0.14, h9)
-  or (4) above⏎⏎The daily⟦ int⟧  →  .⏎⏎Calculate your Daily Intake⟪ Needs⟫⏎⏎  (0.18, h9)

#### L4 kv4 c50 (head h8) — work 0.015, rate 0.511 | cos(k, init)=-0.02, cos(q, init)=0.12, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`:  Fetish ·  makeover ·  Cocktail · igator · _animation ·  Invitation ·  redemption ·  Parkway  *(init: .M · (m · ,m · \tm · >M)*
- `key S_z`: igator ·  Fetish · =format · _checkpoint · ucción · ktion ·  getInput · submission  *(init: .M · ,m · M · מ · m)*
- `key R`: inand · cheng ·  Shutterstock · /inc ·    · ® · lobe · egov  *(init: ioned ·  Madness ·  \u200b\u200b · kur ·  M)*
- `key R_z`: () · /inc · cheng · 1 · inand ·  Shutterstock ·  nineteenth · 01  *(init:  M · kur · ioned ·  sure ·  Madness)*
- `query S`:  inception ·  coined ·  invented · okay ·  suggestion ·  possible ·  beginner ·  pointless  *(init: (m · \tm · -M · -m · >M)*
- `query S_z`:  inception ·  possible ·  coined ·  basis · okay ·  fulfilling ·  implying ·  tips  *(init: -M · -m · M · \tm · m)*
- `query R`: , · /check · -type ·  on · ál ·  with ·  labour · ós  *(init: ufact ·  Madness · =M · ultip · .exports)*
- `query R_z`: , · /check · -type ·  on ·  with ·  for · -ending ·  og  *(init: =M ·  Madness · /M · ultip · oney)*

**Top keys:**

-  best set yet at the Raw Artist Dallas Season Op⟪ener⟫ at the
- -Rivard and Alexandre Landry in "Gab⟪ri⟫elle."⏎
-  Main Page⏎⏎Chapter 5: My First Sort⟪ie⟫⏎⏎We
-  arrangements for the materials that you need.⏎⏎House Ren⟪ovation⟫⏎⏎Never
-  you!⏎⏎So You Think You Want A Solar-P⟪owered⟫ Tiny House
-  school students.⏎⏎Students who complete the new Canadian Army⟪ Primary⟫ Reserve Co
-  SUNY⏎Site Menu ▼⏎⏎Crimes⟪ Against⟫ Tourists
-  work, A Brave New World, titled A Brave⟪ New⟫ World Re

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  yet at the Raw Artist Dallas Season Op⟦ener⟧  →   the Raw Artist Dallas Season Op⟪ener⟫ at  (0.99, h8)
-  the word ‘BLOATING’ be⟦ arranged⟧  →   ‘BLOATING’ be⟪ arranged⟫?⏎⏎⏎⏎  (1.00, h8)
-  my favorite books of this year was F⟦aking⟧  →   books of this year was F⟪aking⟫ Normal  (1.00, h8)
-  The US has already supported three coups⟦ d⟧  →   has already supported three coups⟪ d⟫'  (1.00, h8)
-  useful).⏎⏎I come to talk about the⟦ passive⟧  →  I come to talk about the⟪ passive⟫ generation  (1.00, h8)
-  the new type of the uncritical recipient⟦ of⟧  →   type of the uncritical recipient⟪ of⟫ orders  (0.96, h8)

### L4 kv5

#### L4 kv5 c99 (head h10) — work 0.039, rate 0.391 | cos(k, init)=0.44, cos(q, init)=0.81, cos(k, q)=+0.41

**Lens reads (trained; init in parentheses):**

- `key S`:  The · The · nThe · >The · :The ·  THE · .The · tbody  *(init: tbody · The ·  The · ")},\n · >The)*
- `key S_z`: tbody · ','=',' · ！” · .…\n\n · .tif · .EXIT · ="">\n · 。  *(init:  The · The ·  the · tbody · >The)*
- `key R`: oretical · ”\n · opr · gra · kit · "\r\n · \r\n\t\t\r\n · \r\n  *(init: oretical · ideos · isses ·  newIndex · [:])*
- `key R_z`: \r\n\t\t\r\n ·  funeral · Flight · .J ·  Mia ·  Moon ·  Jet ·  Lightning  *(init:  newIndex · _np · oretical · prisingly · [:])*
- `query S`:  lust ·  blindly ·  bleak ·  vastly ·  bliss ·  hopefully ·  blind ·  murky  *(init:  soon ·  temporarily ·  scary ·  vastly ·  keen)*
- `query S_z`:  lust ·  blind ·  blindly ·  omnip ·  bliss ·  vastly ·  wisely ·  murky  *(init:  temporarily ·  pals ·  blindly ·  shed ·  blind)*
- `query R`:  millions ·  which ·  naturally ·  and ·  killed ·  home ·  underwater ·  (  *(init:  it ·  home ·  that ·  which ·  naturally)*
- `query R_z`:  killed ·  that ·  the ·  ( ·  which ·  millions ·  naturally ·  and  *(init:  it ·  that ·  the ·  which ·  home)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  as the main source of our country’s food.⟪ The⟫ norm for
-  we could face if emissions continue to grow unchecked.⏎⏎⟪The⟫ effects of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.69, h11)
-  does binary options brokers make money⏎⏎Instant⟦ payments⟧  →  ⟪Gain⟫ up  (0.67, h11)
- ynamics and control of proteostasis⏎⏎⟦Each⟧  →  ⟪•⟫ E  (0.50, h10)
-  wiki⏎Add New Page⏎⏎Ad blocker⟦ interference⟧  →  ⟪Arm⟫chair  (0.68, h10)
- ⏎A few black feathers landed on top⟦ of⟧  →  ⟪Hell⟫'s  (0.52, h10)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.44, h11)

#### L4 kv5 c85 (head h11) — work 0.026, rate 0.569 | cos(k, init)=0.33, cos(q, init)=0.18, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  suggestions ·  proposal ·  proposing ·  proposed ·  evolving ·  propose ·  proposals ·  suggestion  *(init:  twisting ·  twists ·  breeding ·  sinking ·  digging)*
- `key S_z`: shoot ·  proposed ·  elusive · ittal · lection ·  resignation ·  suggestion ·  drawback  *(init:  twisting · icrobial ·  breeding ·  sinking · ping)*
- `key R`:  from ·  and · , ·  for · :\n\n · -based ·  in · :  *(init:  Eventually · \xa0 · :\n\n · ::\n\n · \xa0\xa0)*
- `key R_z`: , ·  from ·  and ·  for ·  in ·  that · -based ·  when  *(init:  Eventually · ::\n\n · :\n\n ·  Indeed · Eventually)*
- `query S`:  oddly ·  inadvertently ·  quirky ·  unwitting ·  strangely ·  unnamed ·  soon ·  Weird  *(init: _signup ·  isso · /story ·  Heidi · ูล)*
- `query S_z`:  unwitting ·  oddly ·  inadvertently ·  MISSING ·  unnamed ·  secretly ·  subreddit ·  quirky  *(init: _signup ·  isso · /story · ReadWrite · .sock)*
- `query R`: olla ·  people ·  autob ·  users ·  participants · imens ·  score · aba  *(init: itar · rgan · itis · CUS · stor)*
- `query R_z`:  people · olla ·  users ·  garden ·  prompted · getElementsByTagName ·  participants ·  auto  *(init: itar · rgan · CUS · Mapping · itis)*

**Top keys:**

-  connections' skills with a simple click, seems too⟪ facile⟫ to be
-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  police represent.⏎⏎The people who cry, “Def⟪und⟫ the police
-  series on game writing on Wednesday, yet Chuck Wend⟪ig⟫ has a
-  has been tapped as the the next teenage wunder⟪kind⟫ whom the
-  cause is what I call the action/activity conund⟪rum⟫.⏎⏎⏎1
-  should never start out asking how much data you should⟪ incorporate⟫ in your
-  by their second-round PFGE were more epidemiologically⟪ meaningful⟫ than the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a Lawyer⏎⏎More Options⏎⏎Donald Sterling⟦,⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.79, h11)
-  18th century by John Michell⟦ and⟧  →  18th century by John Mich⟪ell⟫ and  (0.72, h11)
-  on Gandhi , is vile and absolute nonsense⟦.⟧  →   philosophy of inwardly directed violence⟪).⏎⏎⟫Unfortunately  (0.37, h11)
-  I'm feeling good about a gun analogy⟦.⟧  →  'm feeling good about a gun⟪ analogy⟫.  (0.62, h11)
-  nor do we know how representative this experience⟦ is⟧  →   do we know how representative this⟪ experience⟫ is  (0.56, h11)
-  writing on Wednesday, yet Chuck Wendig⟦ has⟧  →   on Wednesday, yet Chuck Wend⟪ig⟫ has  (0.77, h11)

#### L4 kv5 c108 (head h10) — work 0.017, rate 0.639 | cos(k, init)=0.31, cos(q, init)=0.33, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`:  presence ·  begun ·  specifically ·  consequently ·  primarily ·  anywhere ·  standout ·  disappointed  *(init:  ceremony ·  Ceremony ·  demonstration ·  ceremonial ·  Episcopal)*
- `key S_z`:  begun ·  presence · focused ·  standby ·  catcher · alm · edor · .fix  *(init:  ceremony ·  Ceremony · eworthy · istle ·  ceremonial)*
- `key R`: atrice · s ·  Rencontres · ateur · nock · isseur · _icons · 待  *(init:  procedure · winter ·  Procedures ·  Procedure · unda)*
- `key R_z`:  Rencontres · _icons · .handlers · 角 ·  Heller ·  Collect ·  Commands · isseur  *(init: winter ·  procedure ·  winter ·  Procedures · WARD)*
- `query S`: 946 · ."""\n\n · _formula · """\n\n · .""" · .checkBox · """\r\n\r\n · 931  *(init: 958 · STRUCTIONS · eworthy · agna · 878)*
- `query S_z`: 946 · _formula · .COMP · AGMA · /^ · NoSuch · .""" · ?\n\n  *(init: eworthy · HeaderView · esy · ially · STRUCTIONS)*
- `query R`:  preload · icken · cir · ellen · inth · spo · uelve · preload  *(init: станов · aroo ·  procedure · Performed · minent)*
- `query R_z`:  preload · inth · uelve ·  Kra ·  DAR · iname · cir · icken  *(init: станов ·  procedure · Performed · aroo · procedure)*

**Top keys:**

-  the family Saturniidae, subfamily Saturn⟪i⟫inae
-  to open up port 3389 (RDC⟪)⟫ on your
- deep Singh, who instantly appeared embarrassed at the welcome⟪.⟫ Dressed
-  a new Imap account, and name it Source⟪.⟫ [make
-  trade war. After US president Donald Trump moved to⟪ launch⟫ long-prom
- mg clomid (if I make Sense) lol⟪⏎⏎⟫    And
-  a direct impact on all sectors, and from Pre⟪search⟫ pursues
-  a black hole was found by Karl Schwarzschild⟪ in⟫ 191

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- In how many different ways can the letters⟦ of⟧  →   how many different ways can the⟪ letters⟫ of  (0.80, h11)
-  will struggle to find jobs and some may⟦ even⟧  →   struggle to find jobs and some⟪ may⟫ even  (0.40, h10)
-  long before it begins to rain. In⟦ case⟧  →   tempest, maybe. In⟪ case⟫ you  (0.33, h10)
-  You notify the police.⏎⏎Your children’s⟦ bicycles⟧  →   the police.⏎⏎Your children’s⟪ bicycles⟫ are  (0.88, h11)
-  an idiot and go over and talk and⟦ what⟧  →   and go over and talk and⟪ what⟫ not  (0.56, h10)
-  a more formal and concrete content. In⟦ addition⟧  →   formal and concrete content. In⟪ addition⟫ to  (0.60, h10)

#### L4 kv5 c67 (head h11) — work 0.014, rate 0.442 | cos(k, init)=0.73, cos(q, init)=0.83, cos(k, q)=+0.39

**Lens reads (trained; init in parentheses):**

- `key S`:  rooms ·  buildings ·  room ·  campus · -room ·  classroom ·  facility ·  classrooms  *(init:  rooms ·  town · -room ·  palace ·  campus)*
- `key S_z`:  rooms ·  room · -room ·  Rooms ·  campground ·  buildings ·  basement ·  indoor  *(init: unker ·  rooms · -room ·  courthouse ·  palace)*
- `key R`:  site ·  bricks ·  Located ·  facilities ·  location ·  walls ·  located · rooms  *(init:  Located ·  located ·  visitors ·  location ·  Visitors)*
- `key R_z`:  bricks ·  located ·  facilities ·  site ·  amenities · -site ·  sites ·  buildings  *(init:  located ·  visitors ·  Located ·  location ·  bricks)*
- `query S`:  Buildings ·  buildings ·  halls ·  Campus ·  landlords · -site ·  renovations ·  landlord  *(init:  landlords ·  toasted ·  renovations ·  pied ·  downtown)*
- `query S_z`:  Buildings · -campus ·  halls ·  landlords ·  buildings · /place ·  landlord ·  Campus  *(init:  pied ·  toasted ·  landlords ·  renovations · town)*
- `query R`:  buildings ·  amenities ·  vacancy ·  occupancy ·  vacancies ·  tenant ·  residential ·  tenants  *(init:  buildings ·  renovated ·  mansion ·  Buildings ·  Rooms)*
- `query R_z`:  buildings ·  amenities ·  residential ·  tenants ·  vacancy ·  vacancies ·  tenant ·  Residential  *(init:  buildings ·  renovated ·  amenities ·  mansion ·  renovation)*

**Top keys:**

-  act on their feelings. Both live at a residential⟪ center⟫ run by
- , San Francisco or Seattle, try building [a⟪ store⟫] and
-  smoke spreading in the place of clean air. The⟪ house⟫ was on
- ian’ contractors. The Palanquero air⟪ base⟫ will support
-  year letting them take the dirt while roaming inside my⟪ flat⟫. As
-  front door. They are trying to break into your⟪ house⟫. Immediately
-  Mexico was the ideal location for Guillermo’s Furniture⟪ Store⟫ to thrive
-  my clothes, and I head towards Fureai⟪ Park⟫.⏎⏎Confirm

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  feelings. Both live at a residential center⟦ run⟧  →  . Both live at a residential⟪ center⟫ run  (0.62, h11)
- . The Puerto Salgar air base will⟦ be⟧  →  . The Puerto Salgar air⟪ base⟫ will  (0.36, h11)
- . With permitting and approvals, [new⟦ sites⟧  →   Seattle, try building [a⟪ store⟫]  (0.44, h11)
-  woman screaming in terror at the house next⟦ door⟧  →   in terror at the house next⟪ door⟫.  (0.45, h11)
-  the place of clean air. The house⟦ was⟧  →   place of clean air. The⟪ house⟫ was  (0.77, h11)
-  her birthday. Our house is way too⟦ small⟧  →   do for her birthday. Our⟪ house⟫ is  (0.70, h11)

### L4 kv6

#### L4 kv6 c122 (head h13) — work 0.051, rate 0.538 | cos(k, init)=-0.06, cos(q, init)=-0.06, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`: 54 · fb · 38 · 58 ·  fur · 53 · 74 ·  Fac  *(init: Probably · 手 ·  probably ·  multim ·  ToDo)*
- `key S_z`: @email ·  -------------------------------------------------------------------------\n · fb · .mc · *_ · 580 · \x92 ·  fur  *(init: 手 ·  multim · .tags · "/></ · Probably)*
- `key R`: \\\r\n ·  \\\r\n · ernes · (\r\n · UTO · etag · ulu · pty  *(init: ity ·  However · cale ·  however · icity)*
- `key R_z`:  Christie · ernes · (\r\n · -flight · encias · rieved ·  ag ·  emoc  *(init:  However · However ·  hs ·  however ·  Although)*
- `query S`:  stuff ·  huh ·  slapped ·  already ·  finally ·  supposedly ·  heal ·  insists  *(init:  summarize ·  workflow ·  summarizes · "};\n\n ·  civilization)*
- `query S_z`:  huh ·  already ·  slapped ·  fend ·  whopping ·  acknow ·  persists ·  heal  *(init:  summarize ·  summarizes ·  generalize ·  reviewed · thesize)*
- `query R`: ead ·  Complex ·  II · Complex · ? ·  movie · ?\n\n ·  ballpark  *(init:  paper ·  Paper · Paper · paper · -paper)*
- `query R_z`:  II · ead ·  movie ·  Complex ·  semantic ·  ballpark · Complex ·  rough  *(init:  paper ·  Paper · Paper · paper · -,)*

**Top keys:**

-   • Phone+47 55 58 ⟪44⟫ 23
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
-  thrive due to the abundant supply of cheap timber paired⟪ with⟫ relatively cheap
- Contents of this Issue⏎⏎⏎Page 29 of ⟪75⟫⏎⏎2
-  Migration', as I don't see how PHP fits⟪ into⟫ the equation
-  to take military training course⏎⏎With the enthusiastic support⟪ of⟫ the Saskatchewan
-  is concerned, especially if it comes easy and fast⟪.⏎⏎⟫This is
-  Moth⏎Male Luna Moth, Megan McC⟪arty⟫141.jpg

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.92, h13)
- 0⏎up to 92%⏎Minimum⟦ deposit⟧  →  ⟪Gain⟫ up  (0.77, h13)
-  care, but no warranty, express or⟦ implied⟧  →  ⟪Learn⟫ About  (0.74, h13)
-  balance me out?⏎no reactions⏎⏎comments⟦ (⟧  →  ⟪S⟫oya  (0.71, h13)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.86, h13)
- ⏎⏎Salivary stones are present in⟦ about⟧  →  ⟪Select⟫ Page  (0.64, h13)

#### L4 kv6 c75 (head h13) — work 0.049, rate 0.466 | cos(k, init)=0.19, cos(q, init)=0.44, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`:  vm ·  VOL ·  VM ·  iconic ·  pioneer ·  eds ·  hype ·  Defendant  *(init: In · There · Pr ·  In · >In)*
- `key S_z`:  vm ·  VOL ·  Bbw ·  VM ·  Defendant ·  Malik ·  Univ ·  Prophet  *(init: The · In · There · For ·  The)*
- `key R`: ton · , · ” · burgh · -colored · â ·  Academy · usted  *(init:  anyone ·  anything · prisingly ·  things ·  really)*
- `key R_z`: , ·  kitchen ·  Snake ·  Stewart · -ch ·  buried · -type · most  *(init: prisingly ·  anyone ·  literally ·  anything ·  pretty)*
- `query S`:  objectively ·  solo ·  mentor ·  principle ·  politics ·  helping ·  theory ·  critical  *(init:  opportunity ·  increasingly ·  intentionally ·  ritual ·  typically)*
- `query S_z`:  solo ·  Learn ·  principle ·  objectively ·  theory ·  discretionary ·  oppression ·  treaty  *(init:  intentionally ·  opportunity ·  roam ·  issuance ·  increasingly)*
- `query R`:  of ·  (\\ · istically · , ·  when ·  ( · ward ·  (+  *(init: ... ·  we ·  rich · fully · lessly)*
- `query R_z`:  of · , ·  when ·  ( · -ass ·  that ·  (\\ · /s  *(init:  rich · ... ·  we · prisingly · -rich)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  is not going to get any better anytime soon.⏎⏎⟪V⟫esa is
- types of gynecomastia breast growth⏎⏎⟪Phys⟫iologic
- -Nine Medical Causes of “Schizophrenia”⏎⏎⟪Ex⟫cerpted
-  forces to operate from bases in the two countries.⏎⏎⟪V⟫enezuel
-  manufacturing approach could sell similar products at lower prices.⏎⏎⟪In⟫ addition,
- ) -- 12/26/2012 --⟪ Mart⟫ell Brothers
-  them did) with bumping the share value.⏎⏎⟪V⟫ivendi

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , hence the similar title.smoke⏎⏎⟦Pred⟧  →  ⟪Pred⟫ator  (0.61, h13)
- Minimum deposit⏎only $10⏎Minimum⟦ option⟧  →  ⟪Gain⟫ up  (0.80, h13)
-  tied to the series and is about Rock⟦ Lee⟧  →  ⟪K⟫ur  (0.38, h13)
-  of first love is hard to resist⏎⏎⟦Gab⟧  →  ⟪Review⟫:  (0.59, h13)
-  the counter items to boost fertility.⏎⏎   ⟦ So⟧  →  ⟪S⟫oya  (0.21, h13)
-  21 Minutes ago!⏎⏎The Fiery⟦ Cross⟧  →  ⟪Read⟫ The  (0.51, h13)

#### L4 kv6 c64 (head h12) — work 0.032, rate 0.592 | cos(k, init)=0.37, cos(q, init)=0.25, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`:  intro ·  probably ·  principally ·  hopefully ·  purposely ·  nutshell ·  mainly ·  Usually  *(init:  spanning ·  amazing ·  reveal ·  showcased ·  innovate)*
- `key S_z`:  intro ·  nutshell ·  btw ·  purposely ·  dope ·  kinky · -haired ·  whore  *(init:  spanning · captures · Unique ·  reveal ·  reveals)*
- `key R`: crit ·   \n ·  ¦\n · lä · .au · urv ·  &\n ·    \n  *(init:  gameplay · 't · IGN · Theme ·  stories)*
- `key R_z`: .*( · ι · crit ·    \n ·                 \n · pod · athroom ·         \n  *(init: 't ·  gameplay · Insp ·  "__ ·  truly)*
- `query S`:  suddenly ·  probably ·  mainly ·  basically ·  sincerely ·  chiefly ·  overarching ·  widely  *(init:  reveal ·  spanning ·  reveals ·  masterpiece ·  playful)*
- `query S_z`:  sincerely ·  suddenly ·  vaguely ·  chiefly ·  probably ·  widely ·  basically ·  mainly  *(init:  reveal ·  spanning ·  reveals ·  playful ·  showcase)*
- `query R`: .it · umpt · \n\n · -like · -rich · o · izz · !\n\n  *(init: Insp · ancy ·  inspired ·  themselves ·  true)*
- `query R_z`: .it · umpt · -rich · -like · \n\n ·  grit ·  work · !\n\n  *(init: Insp ·  inspired · ancy ·  truly ·  true)*

**Top keys:**

-  Sortie⏎⏎We are finally doing something evil-like⟪.⏎⏎⏎⟫It is
- Students who complete the new Canadian Army Primary Reserve Co⟪-op⟫ Program will
-  of heat-related deaths to continue to grow if we⟪ dont⟫ do something
- ain and Chang kick-started the show with h⟪azaar⟫ enthu
-  peace or pacification in this context is that normally⟪ our⟫ mind is
- ⏎⏎⏎⏎  • IKEA LACK TV unit.⟪ ($⟫50)⏎⏎⏎
-  include⏎⏎Factors Contributing to Crimes Against Tourists⟪⏎⏎⏎⟫Tourism
- , she let herself fall out of the bed instead⟪ of⟫ standing up

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Salivary Stones⏎⏎Salivary⟦ stones⟧  →  ⟪Select⟫ Page  (0.75, h13)
-  for Guillermo’s Furniture Store to thrive⟦ due⟧  →  ⟪Gu⟫ill  (0.70, h13)
- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.68, h12)
- 0⏎up to 92%⏎Minimum⟦ deposit⟧  →  ⟪Gain⟫ up  (0.77, h13)
- 3):520. doi:10.⟦320⟧  →  520. doi:10.⟪320⟫1  (0.74, h12)
-  according to alarming new research published in Nature⟦ Climate⟧  →   alarming new research published in Nature⟪ Climate⟫ Change  (0.82, h12)

#### L4 kv6 c117 (head h12) — work 0.030, rate 0.412 | cos(k, init)=-0.07, cos(q, init)=0.30, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · InThe ·  radically · -ish ·  arguably ·  vastly ·  understandably · \tThe  *(init:  the · 321 · )"). · "):\n · ;">\n)*
- `key S_z`:  it ·  by · -ish ·  and · -ce · %- · \tthe · -this  *(init:  the · the · -the ·  THE · ;">\n)*
- `key R`: "... ·  slightest · unto ·  continu ·  EXPRESS · _${ ·  analyzed · ember  *(init: ses · oning ·  slightest ·  evening · ypical)*
- `key R_z`: \t    · \t  ·  ${ · vip · _${ · \t   ·  cocos · .${  *(init: oning · ypical ·  beginning ·  evening · ses)*
- `query S`:  insist ·  keen ·  messy ·  bold ·  crappy ·  principally ·  sparkle ·  staunch  *(init:  thus ·  Though · Though ·  geared ·  nevertheless)*
- `query S_z`:  insist ·  flesh ·  sentimental ·  keen ·  darling ·  messy ·  staunch ·  staple  *(init:  Though ·  thus ·  which ·  toward ·  though)*
- `query R`:  gal · ... · ...\n ·  everywhere · ers · ...\n\n ·  wherever · t  *(init:  against ·  parties ·  continuing · ward ·  West)*
- `query R_z`:  gal · ... ·  everywhere ·  Gal · ...\n ·  wherever ·  to ·  James  *(init:  West ·  continuing · 9 ·  parties · West)*

**Top keys:**

-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
- ab”, Haitians can solve their problems, and⟪ the⟫ people of
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
-  sun sets behind a smokestack in Kansas City.⏎⏎⟪The⟫ sun sets
-  which nothing, not even light, can escape.⟪ The⟫ theory of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  • United States⏎⏎⏎    Eleven minutes after⟦ the⟧  →  Eleven minutes after⟪ the⟫ proclamation  (0.60, h12)
-  by the Daily Intake Calculators.⏎⏎⟦The⟧  →   for any specific health issues.⏎⏎⟪The⟫ Daily  (0.37, h12)
- August 3, 2013)⏎⏎⟦The⟧  →  ⏎⏎What's Happening⏎⏎⟪The⟫ Biggest  (0.33, h12)
-  planned for September.This is the start of⟦ the⟧  →  ⏎⏎This is the start of⟪ the⟫ US  (0.46, h12)
-  behind a smokestack in Kansas City.⏎⏎⟦The⟧  →  Related Deaths to Climate Change⏎⏎⟪The⟫ sun  (0.57, h12)
-  people, by the people, and for⟦ the⟧  →   by the people, and for⟪ the⟫ people  (0.20, h12)

### L4 kv7

#### L4 kv7 c116 (head h15) — work 0.037, rate 0.509 | cos(k, init)=0.37, cos(q, init)=0.45, cos(k, q)=+0.32

**Lens reads (trained; init in parentheses):**

- `key S`:  disappears ·  protects ·  cleaning ·  sensed ·  wells ·  migrate ·  differed ·  twisting  *(init:  }\n\n\n\n · \t\n\t\n · }}\n\n · "\n\n\n\n · ]\n\n\n\n)*
- `key S_z`:  disappears ·  migrate ·  wells · ===========\n ·  twisting ·  swell ·  Performs ·  votre  *(init: \t\n\t\n · }}\n\n ·  ”\n\n ·  \n\n\n\n · \u200b\n\n)*
- `key R`:  devoted ·  said · mes · tres · auss ·  where · People · vest  *(init: **\n\n · ]\n\n · **\n · astr · ”\n\n)*
- `key R_z`:  devoted · . ·  where · People · , ·  People ·  people · mes  *(init: **\n\n · ]\n\n · **\n · )\n\n · astr)*
- `query S`:  Helping ·  helping ·  harming ·  THIS ·  MANY ·  soaking · Connecting ·  Creating  *(init: %).\n\n · ,.\n\n ·  ;)\n\n · %.\n\n ·  {}\r\n\r\n)*
- `query S_z`: Connecting ·  Helping ·  soaking ·  THESE ·  being · connecting · apses ·  doesnt  *(init: %).\n\n · %.\n\n · ,.\n\n ·  []\r\n\r\n ·  [];\n\n)*
- `query R`: \xa0 · : · \xa0\n · ...\n\n · :\n\n · ?\n\n ·  eyes ·  \xa0 \xa0  *(init: :** · **\n\n · : · \n\n · #:)*
- `query R_z`: : · ...\n\n ·  eyes · \xa0 ·  David · …\n\n ·   · ?)\n\n  *(init: **\n\n · :** · : ·  Requirements · \n\n)*

**Top keys:**

-  means not letting mismatched socks get in the way⟪.⏎⏎⟫Wearing
-  include⏎⏎Factors Contributing to Crimes Against Tourists⟪⏎⏎⏎⟫Tourism
-  of the flowers to identify lilies and orchids⟪.⏎⏎⏎⟫    L
- How a large protein complex assembles in a cell⟪.⏎⏎⟫MOL
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •
- true to his Jain philosophy of inwardly directed violence⟪).⏎⏎⟫Unfortunately,
-  the US-China trade war Us china trade war start⟪.⏎⏎⟫Us china
-  you are pregnant (especially if birth control was applied⟪).⟫ Another common

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 13(3), 520.⏎⏎To⟦ the⟧  →  ⟪⏎⏎⟫Volume  (0.59, h15)
-  American Heritage Dictionary of the English Language⏎⏎⟦Who⟧  →   confront crime and lawless behavior⟪?⟫ Definition  (0.61, h15)
- , I mean thank you, Indian Idol⟦!⏎⏎⏎⟧  →   mean thank you, Indian Idol⟪!⏎⏎⏎⟫m  (0.46, h15)
-  Component/s: None⏎    • Labels⟦:⏎⏎⏎⟧  →  ⟪Uploaded⟫ image  (0.34, h15)
-  to find the real problems affecting the Dodgers⟦.⏎⏎⟧  →  ⟪What⟫'s  (0.42, h14)
- ing/⏎⏎Other suggestions?⏎⏎share¦im⟦prove⟧  →  Other suggestions?⏎⏎share¦im⟪prove⟫ this  (0.50, h14)

#### L4 kv7 c86 (head h14) — work 0.025, rate 0.499 | cos(k, init)=0.61, cos(q, init)=0.53, cos(k, q)=+0.59

**Lens reads (trained; init in parentheses):**

- `key S`: 。” · 。\n · ！” ·  ).\n\n ·  ).\n · .''\n\n · @\n\n · "]\n\n  *(init: ()))\n\n · ")} · />.\n\n · ？」 ·  })\n\n\n)*
- `key S_z`: 。” · ！” · }`\n · 。\n · .”\n · ！」 · }.\n · .=  *(init: . · .\n · .\n\n · ？」 · IBUTES)*
- `key R`:  here ·  quarters ·  really ·  where ·  asks · !\n ·  quarter ·  safest  *(init:  quarters ·  half ·  unnamed · unami ·  aspect)*
- `key R_z`:  quarters ·  here ·  there ·  quarter ·  asks ·  up ·  where ·  that  *(init:  quarters ·  half ·  aspect ·  quarter ·  Aspect)*
- `query S`:  abound ·  scared ·  hopefully ·  perhaps ·  patch ·  plentiful ·  mentality ·  basically  *(init:  criticized ·  criticised ·  underrated ·  implications ·  refusal)*
- `query S_z`:  abound ·  Disconnect ·  cheeks ·  easily ·  bridges ·  lets ·  wil ·  instinct  *(init: parison ·  compared · ersion ·  underrated ·  regardless)*
- `query R`:  also ·  when ·  anyone ·  because ·  the ·  says ·  face ·  said  *(init: rax ·  anyone ·  however ·  hunger ·  nevertheless)*
- `query R_z`:  also ·  the ·  when ·  says ·  anyone ·  because ·  that ·  it  *(init: rax ·  anyone ·  hunger ·  however ·  nevertheless)*

**Top keys:**

- ⏎⏎Photo courtesy of Chris Tack⏎⏎1)⟪ You⟫'ll 
- , and incidences of, crime. Indeed,⟪ a⟫ long-established
- ; it's about the red tape.⏎⏎A:⟪ You⟫ can go
-  Leaf Logo encrusted across his sternum.⟪ The⟫ microscopic media
-  differences, thereby improving resolving power (2). Third⟪,⟫ even if
- , on the other hand, is a sniper rifle⟪.⟫ The company
-  as manufacturing. This option was undesirable to Guillermo⟪;⟫ he was
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  than the original cluster remains unclear, nor⟦ do⟧  →   meaningful than the original cluster remains⟪ unclear⟫,  (0.16, h14)
-  to sort it out. In the event⟦ that⟧  →   it out. In the event⟪ that⟫ the  (0.33, h14)
-  again" as "born from above."⟦ Two⟧  →   problems with this passage. One⟪,⟫ I  (0.89, h15)
- —and sometimes careless—while on vacation.⟦ Finally⟧  →   and other valuables. Second⟪,⟫ tourists  (0.42, h15)
-  occasions. A comfortable atmosphere is very important⟦,⟧  →   a restaurant for family dining occasions⟪.⟫ A  (0.14, h14)
-  played on ice.⏎  2.⟦ Can⟧  →   soil" once and for all⟪?⟫ Everyone  (0.23, h14)

#### L4 kv7 c120 (head h14) — work 0.025, rate 0.503 | cos(k, init)=0.53, cos(q, init)=0.00, cos(k, q)=+0.53

**Lens reads (trained; init in parentheses):**

- `key S`:  serving · status · without ·  housed ·  anywhere ·  fulfill ·  primarily ·  presence  *(init:  understandably ·  noted ·  millennia ·  began ·  therefore)*
- `key S_z`: without · _{ ·  toda · ég · (force ·  without · .none · \tto  *(init:  how ·  indeed ·  however ·  what ·  understandably)*
- `key R`: iddleware · iego · soever · ayo ·  eds · IGNAL · ("~/ · iswa  *(init: mia · llib · oho ·  ** · ată)*
- `key R_z`: ("~/ · atings · 串 ·  ndarray · Votes · IGNAL · (ErrorMessage · .common  *(init:  sterile · mas · _me · oho ·  apa)*
- `query S`: ${ · ='# · '''\r\n ·  -----------------------------------------------------------------------------\n · ...\n\n\n\n\n\n · @[ · ==========\n · ======\n  *(init: ”) ·  ""). · }) · ]))) · ']))*
- `query S_z`: ${ · ='# · @[ · JKLM · ======\n · @\\ · '''\r\n · orget  *(init: ”) · ） · >. · }) · ']))*
- `query R`:  rout ·  rop · aternity · inks ·  suf · dap · uelve ·  <->  *(init: ：\n\n · :\n\n ·  :\n\n\n\n · :\n\n\n\n ·  —\n\n)*
- `query R_z`: aternity · stu ·  rout ·  Radeon ·  rop · %@ · uelve · stasy  *(init: ：\n\n ·  pancre · ：\n ·  :\n\n\n\n ·  Nick)*

**Top keys:**

-     Thormøhlens gate 53 A⟪/B⟫⏎   
-  datanode confirms the presence of a newly created⟪ block⟫. The
-  authorized to maintain the peace, safety, and order⟪ of⟫ the community
-  may be from one of several genera that are part⟪ of⟫ the vast
-  for certain stores where you can track down the fitting⟪ materials⟫ to sort
-  allow Youtube and users to create customized television-style channels⟪ of⟫ their favorite
- ⏎Author :⏎Rating :⏎ISBN : 978044⟪022⟫1661
-  her. To thick dark smoke spreading in the place⟪ of⟫ clean air

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  detection and authorized to maintain the peace,⟦ safety⟧  →   authorized to maintain the peace,⟪ safety⟫,  (0.36, h15)
-  dragged on and on and on... It⟦ took⟧  →   dragged on and on and on⟪...⟫ It  (0.15, h14)
-  to sort it out. In the event⟦ that⟧  →   it out. In the event⟪ that⟫ the  (0.33, h14)
-  a newly created block. The second method⟦ in⟧  →   presence of a newly created block⟪.⟫ The  (0.12, h14)
-  to listen to.  I actually found⟦ myself⟧  →   fun to listen to. ⟪ I⟫ actually  (0.18, h14)
-  avoid accumulating damaged proteins. This condition,⟦ known⟧  →   damaged proteins. This condition,⟪ known⟫ as  (0.19, h14)

#### L4 kv7 c113 (head h15) — work 0.021, rate 0.434 | cos(k, init)=0.27, cos(q, init)=0.37, cos(k, q)=+0.19

**Lens reads (trained; init in parentheses):**

- `key S`:  mainly ·  largely ·  basically ·  arguably ·  radically ·  widely · \tthe ·  THIS  *(init: ']}\n · '}),\n · ']},\n · }`);\n · )},\n)*
- `key S_z`:  radically ·  mainly ·  most ·  Ironically ·  basically ·  btw ·  these · Along  *(init: tbody · \'")\n ·  The · The · \'",\n)*
- `key R`:  так ·  latter · ARAM ·  newer · }}} ·  recent · ”: · ROUT  *(init: gun · parts · urret ·  selves · jal)*
- `key R_z`:  так ·  Santo · }}} ·  newer ·  UM ·  Tut · _PATCH · (mapping  *(init: urret · \tdist ·  ASS · parts · gun)*
- `query S`:  largely ·  seemingly ·  understandably ·  almost ·  wildly ·  arguably ·  extremely ·  overwhelmingly  *(init: often ·  simple ·  insists ·  highly ·  often)*
- `query S_z`:  largely ·  seemingly ·  almost ·  wildly ·  massively ·  overwhelmingly ·  extremely ·  most  *(init:  nearly ·  will · 将 ·  insists ·  relies)*
- `query R`: \xa0 ·  [...]\n\n ·  \xa0 ·  \xa0 \xa0 · ét · ,...\n\n ·  themselves ·  happening  *(init: \xa0 ·  \xa0 ·  itself · fully · osal)*
- `query R_z`:  [...]\n\n · —but ·  likely ·  \xa0 · ,& · /google · —and · (percent  *(init:  \xa0 ·  Clark · osal · % ·  be)*

**Top keys:**

-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  to mourn Donald Sterling's departure from the NBA.⟪ The⟫ truth is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  in about 1.3% of⟦ the⟧  →   1.3% of⟪ the⟫ population  (0.79, h15)
-  going to mourn Donald Sterling's departure from⟦ the⟧  →   mourn Donald Sterling's departure from⟪ the⟫ NBA  (0.57, h15)
-  brokers org Peters and Ploog on⟦ the⟧  →   Peters and Ploog on⟪ the⟫ social  (0.77, h15)
-  brain injuries. Brain injury can occur when⟦ the⟧  →  . Brain injury can occur when⟪ the⟫ head  (0.71, h15)
- perceptions that cause schizophrenia is shown in⟦ the⟧  →   that cause schizophrenia is shown in⟪ the⟫ table  (0.47, h15)
- 13(3), 520.⏎⏎To⟦ the⟧  →  ⟪⏎⏎⟫Volume  (0.59, h15)

### L9 kv0

#### L9 kv0 c53 (head h0) — work 0.210, rate 0.445 | cos(k, init)=0.44, cos(q, init)=0.88, cos(k, q)=-0.04

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · (the · —the · …the · THE ·  Helping ·  mainly ·  firstly  *(init: ()))\n\n · )]\n\n · ==========\n · """\r\n\r\n · ()]\n\n)*
- `key S_z`:  __________________ · avax ·  OMIT ·  xv ·  Micha · 稍 ·  uniqu · 传  *(init: tbody · -the ·              · .EXIT · ー)*
- `key R`:  following · oretical ·  outset · atr · oph · inos · erin · por  *(init: ses ·  following ·  latter · claimer · sit)*
- `key R_z`: \teval · ini ·  outset · SERVICE · (eval · inos · çon · ERVICE  *(init:  Maj ·  outset · Lite · /',\n · ses)*
- `query S`:  hopefully ·  largely ·  abound ·  squarely ·  vastly ·  freaking ·  somehow ·  arguably  *(init:  abound ·  vastly ·  hopefully ·  largely ·  squarely)*
- `query S_z`:  squarely ·  whim ·  sheer ·  abound ·  somehow ·  supposedly ·  touted ·  hopefully  *(init:  frivol ·  eclectic ·  zeit ·  clums ·  abound)*
- `query R`:  only ·  *** ·  over ·  when ·  provided ·  either ·  fully ·  the  *(init:  a ·  either ·  the ·  big ·  when)*
- `query R_z`:  *** ·  only ·  providing ·  provided ·  the · .\n\n ·  fully ·  over  *(init:  a ·  *** ·  just ·  the ·  when)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  Carey Martell, CEO of the company. "⟪The⟫ biggest problem
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  and open data, which brought value and purpose to⟪ the⟫ data—

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ;13(3):520. doi⟦:⟧  →  ⟪⏎⏎⟫Volume  (0.84, h1)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.96, h0)
- 1000⏎up to 92%⏎⟦Minimum⟧  →  ⟪Gain⟫ up  (0.85, h0)
- ogenesis in S. cerevisiae.⟦ e⟧  →  ⟪•⟫ E  (0.77, h1)
-  a security flaw in Facebook’s “View⟦ As⟧  →  ⟪Cy⟫ber  (0.83, h0)
- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.90, h0)

#### L9 kv0 c75 (head h1) — work 0.037, rate 0.529 | cos(k, init)=0.25, cos(q, init)=0.44, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`:  brunette ·  villagers ·  billionaire ·  redhead ·  villages ·  brilliance ·  condos ·  youngster  *(init:  meticulously ·  orchestrated ·  understandably ·  automation ·  normalization)*
- `key S_z`:  Gemini ·  redhead ·  villagers ·  condos ·  brunette ·  Celebrity ·  Gwen · Scalars  *(init: RunLoop ·  parsed ·  normalization ·  overturned ·  semantic)*
- `key R`:  when ·  that · fully · ipo ·  the ·  and ·  your ·  you  *(init:  Then ·  then ·  furthermore ·  —\n\n · —\n\n)*
- `key R_z`:  when · ipo ·  that ·  the · fully ·  capped · azo ·  your  *(init:  Then ·  furthermore · —\n\n ·  hence ·  thereby)*
- `query S`:  burgeoning ·  understandably ·  freaking ·  arguably ·  desperately ·  probably ·  abound ·  hopefully  *(init:  understandably ·  admittedly ·  meticulously ·  arguably ·  invariably)*
- `query S_z`:  desperate ·  fearless ·  helpless ·  geared ·  burgeoning ·  unnecessarily ·  anyway ·  problematic  *(init: _stub · .eql ·  overturned ·  inputStream ·  reopened)*
- `query R`:  ** ·  also · ...\n ·  (** ·  probably · ![ · azo · \xa0  *(init: . · .\\ · :\n · +. · .[)*
- `query R_z`:  ** · ![ ·  also ·  probably · azo ·  just ·  (** · ...\n  *(init: . · .\\ · .The · .[ · .<)*

**Top keys:**

-  means not letting mismatched socks get in the way⟪.⏎⏎⟫Wearing
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
-  transit for your Venus an abrupt love affair can erupt⟪.⟫ Or your
-  patients in their 40s or 50s⟪.⏎⟫Increased behavioral
-  just as much time getting drinks as she did playing⟪!⏎⏎⟫Happy 
-  lavishing resources on military training, parents in Regina⟪ complain⟫ that they
-  go a long way for parents. Sixty-seven⟪ percent⟫ of consum
-  if we dont do something about climate change or adapt⟪,⟫ said Ana

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to sadness? Look for a prolonged Saturn⟦ transit⟧  →   happy? Choose a Jupiter transit⟪.⟫ Carry  (0.46, h1)
-  some develop underground stems called stolons⟦.⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.30, h1)
-  trying to keep up with the big kids⟦.⟧  →   cone cupcakes were a huge hit⟪!⏎⏎⟫Had  (0.48, h1)
-  kids by making lemonade and specialty drinks⟦,⟧  →   menus, toys, etc.⟪,"⟫ says  (0.19, h1)
-  require more food energy than a sedent⟦ary⟧  →   level varies.⏎⏎A very active⟪ teenager⟫,  (0.65, h1)
-  transform them into quasi-governmental agencies.⏎⏎⟦And⟧  →   quasi-governmental agency. Wait⟪ ...⏎⏎⟫Are  (0.43, h1)

#### L9 kv0 c28 (head h1) — work 0.022, rate 0.490 | cos(k, init)=0.20, cos(q, init)=0.42, cos(k, q)=+0.40

**Lens reads (trained; init in parentheses):**

- `key S`: (the ·  the · ं ·  a · ِ · 】【 · \tthe · +/  *(init: STIT · .NUM · UNC · １０ · _AV)*
- `key S_z`: ं · +/ ·  ・ · [@ ·  uniqu · ِ · ('', · ・  *(init: .NUM ·  SOLD · ENCED · Accepted · .proj)*
- `key R`: nement · him · idth · "\n · ''\n ·  fours · ene · &quot  *(init:  ]]\n ·  ]\n ·  _\n · $\n · ocs)*
- `key R_z`: nement · 'acc · maxlength · Extractor · "\n\n\n\n · otions · .Permission · Lets  *(init:  ]]\n ·  _\n · ]]\n ·  \\\\\n ·  ]\n)*
- `query S`: """\r\n\r\n · """\n\n · """\n · '''\r\n · ,...\n\n · ."""\n\n · """\r\n · ()))\n\n  *(init: ,F · _AC · 590 · ",- · !"\n)*
- `query S_z`: """\r\n\r\n · ('- · .COL · ={\n · ("% · """\n · ("- · ('%  *(init: %S · ECH ·  Pol · _AG · _AC)*
- `query R`: owa ·  him · him · &amp · "\r\n · </ · bold · alam  *(init:  _\n ·  ]\n · ि · </ ·  ]\r\n)*
- `query R_z`:  uw · ")\n\n · "\r\n\r\n · owa ·  '? · alam · )', · "\r\n  *(init:  _\n ·  {}\n ·  ]\n · ि ·  u)*

**Top keys:**

-  cryptocurrency is a digital currency, designed to function as⟪ a⟫ means of
-  Australia and New Zealand.⏎⏎Step 2: Select⟪ the⟫ values that
-  the bed instead of standing up, to crawl underneath⟪ the⟫ poisonous smoke
-  is..........can i connect to another Server through⟪ the⟫ internet?
- You’ve been rear-ended. The other vehicle leaves⟪ the⟫ scene.
- ylum: Arthropoda⏎Class: Insect⟪a⟫⏎Order
-  propaganda in favor of action that is consonant with⟪ the⟫ enlightened self
-  fact or process of doing something, typically to achieve⟪ an⟫ aim⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the presence of a newly created block.⟦ The⟧  →  AdditionalBlock(). The first method⟪ in⟫ invoked  (0.41, h1)
-  United States around New Jersey or New York⟦,⟧  →   produce only one generation per year⟪.⟫ These  (0.17, h1)
- I’ve reviewed themes for NARUTO⟦,⟧  →  ’ve reviewed themes for NAR⟪UTO⟫,  (0.74, h1)
-  property, looking in windows and checking doors⟦.⟧  →   vehicle leaves the scene. You⟪ call⟫ the  (0.09, h1)
-  30    : 00⏎⏎⟦The⟧  →  ⟪A⟫pt  (0.60, h1)
-  dynamics and control of proteost⟦asis⟧  →  ⟪•⟫ E  (0.78, h1)

#### L9 kv0 c58 (head h1) — work 0.019, rate 0.466 | cos(k, init)=0.50, cos(q, init)=0.52, cos(k, q)=+0.58

**Lens reads (trained; init in parentheses):**

- `key S`:  HERE ·  rant ·  therefore ·  understandably ·  journalism ·  blog ·  consultancy ·  decidedly  *(init: ้อ · ################################################################################\n · /***************************************************************************\n · /\n\n\n\n · ************************************************)*
- `key S_z`: _border · #endif · ETA ·  Uncategorized · boxed · DITION ·  Info ·  TERM  *(init: _NEXT · /thread ·  questa · intersect · Edited)*
- `key R`: ():\n\n ·  :\n\n · :\n\n · ：\n\n · :\n\n\n · urgeon · :\n\n\n\n ·  Jury  *(init:  :)\n\n · ):\n\n · ]:\n\n ·  :) · own)*
- `key R_z`:  :\n\n ·  Jury · ():\n\n · ：\n\n · entai · urgeon · :\n\n\n\n · :]\n\n  *(init:  :)\n\n ·  :) · ]:\n\n ·  ;)\n\n · '):\n)*
- `query S`:  therefore ·  thankfully · Our ·  understandably ·  author ·  unfortunately ·  fascinating ·  recently  *(init:  firstly ·  therefore · IRST · ORIGINAL ·  welcome)*
- `query S_z`:  therefore · HERE ·  concludes · ifndef ·  Editorial ·  welcome ·  following ·  however  *(init:  glfw · IRST · ifndef · dirname · ederland)*
- `query R`: ald · ：\n\n · ():\n\n · eming ·  :)\n\n · /.\n\n ·  please ·  PLEASE  *(init:  reader ·  herein · .).\n\n ·  Visitor ·  readers)*
- `query R_z`:  :)\n\n ·  PLEASE · /.\n\n · eming · ']):\n · **** · ：\n\n · ！\n\n  *(init: .)\n\n · .).\n\n ·  outlined ·  herein · ).\n\n)*

**Top keys:**

-  out to which I actually want to post a response⟪.⟫ So you
-  for the Sisterhood of the World Bloggers Award⟪ by⟫ ⏎Thanks
-  than hide it away, I'm including rebutt⟪als⟫ to each
-  future, though. Let's talk about the recent⟪ past⟫.⏎⏎So
-  coming months.⏎⏎CSP Daily News spent some time⟪ with⟫ c-store
-  to announce the launch of their Indiegogo⟪ project⟫ for "
-  its liability. Click here to read our full website⟪ disclaimer⟫.⏎⏎Calculate
-  you why Indian Idol is becoming such a compelling show⟪.⟫ Yes,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎  4. Moderate activity,⟦ walking⟧  →  3. Light activity, occasional⟪ walking⟫,  (0.21, h1)
-  refused to rent apartments to black people,⟦ or⟧  →   secret for years, like the⟪ time⟫ he  (0.31, h1)
-  Mark 14:7, John ⟦12⟧  →  11, Mark 14:⟪7⟫,  (0.41, h1)
-  I enjoyed the movie that much more.⟦ ⏎⟧  →   to movie adaptation?⏎If I⟪ Stay⟫.  (0.50, h1)
-  detail in the kama sutras and⟦ prostitution⟧  →   the art of love-making was⟪ declared⟫ the  (0.35, h1)
- .⏎If we include fevers, environmental⟦ pains⟧  →  .⏎If we include fevers⟪,⟫ environmental  (0.43, h1)

### L9 kv1

#### L9 kv1 c56 (head h3) — work 0.060, rate 0.420 | cos(k, init)=0.19, cos(q, init)=0.68, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe ·  hopefully · …the ·  thankfully ·  amidst ·  albeit ·  MUCH · /the  *(init: ()))\n\n · })\r\n\r\n · -the · ')}\n · -The)*
- `key S_z`:  Micha ·  existe ·  heav ·  teh · avs · .the ·  nella ·  theres  *(init: -the · /The · -The · the ·  the)*
- `key R`: oretical · alf · erin · inus · ...\n\n · tas · yang ·  same  *(init: ses ·  corresponding ·  latter ·  aforementioned ·  respective)*
- `key R_z`: PAL ·  Highly · yang · alf · wil · inus · _connect · minecraft  *(init:  aforementioned · ses ·  corresponding ·  latter · %A)*
- `query S`:  arguably ·  largely ·  abound ·  hopefully ·  vastly ·  downright ·  burgeoning ·  supposedly  *(init:  squarely ·  arguably ·  abound ·  hefty ·  freaking)*
- `query S_z`:  arguably ·  intact ·  abound ·  slated ·  wohl ·  presumably ·  touted ·  squarely  *(init:  flere ·  slated ·  Tow ·  envis ·  whopping)*
- `query R`:  [ ·  [, ·  w · osemite ·  worth · &quot ·  research · conj  *(init: оя · osemite · iff ·  favorite ·  w)*
- `query R_z`:  [ ·  w · provide · conj · provided · osemite ·  providing ·  Oct  *(init: оя · osemite · iff ·  w ·  favorite)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  I feel it's important to take a look at⟪ the⟫ realities of
-  was ringing right inside my head. Being greeted in⟪ the⟫ morning by
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  starting reference point for forecasting? http://⟦www⟧  →  ⟪Take⟫ the  (0.89, h3)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.94, h2)
-  weeks when their website and Apps suffered the⟦ “⟧  →  ⟪Cy⟫ber  (0.80, h3)
- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.95, h3)
- . 6 Schattner, A⟦ (⟧  →  ⟪Gain⟫ up  (0.87, h3)
- The lights are on⏎⏎What's Happ⟦ening⟧  →  ⟪The⟫ Biggest  (0.80, h2)

#### L9 kv1 c124 (head h3) — work 0.037, rate 0.572 | cos(k, init)=0.16, cos(q, init)=0.15, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  onstage ·  videog ·  cuz · -esque · Cols ·  Busty ·  dames ·  grinned  *(init:  monks · revolution ·  drunken ·  police ·  brothers)*
- `key S_z`: Cols · VertexUvs · Lbl · ilig · _funcs · _indx · ków · ität  *(init: revolution · erver · weigh ·  monks · _ghost)*
- `key R`:  all · -first ·  that ·  until ·  either · etermin · , · riz  *(init: -group · PS · ...\n ·  group · ps)*
- `key R_z`:  all ·  propre ·  that · , ·  a ·  until · /pre ·  the  *(init: _instance · pect ·  were · -group · PS)*
- `query S`:  largely ·  arguably ·  hopefully ·  freaking ·  abound ·  burgeoning ·  understandably ·  somewhat  *(init:  burgeoning ·  bizarre ·  surrounding ·  phenomenal · whose)*
- `query S_z`:  geared ·  arguably ·  clums ·  obsess ·  fundament ·  penchant ·  angst ·  touted  *(init: declspec · 其他 · whose ·  GLOBAL ·  når)*
- `query R`:  eventually ·  here ·  with ·  above ·  followed · \xa0 ·  also ·  research  *(init:  people ·  units ·  fellow ·  folks ·  PEOPLE)*
- `query R_z`:  eventually ·  with ·  here ·  also ·  followed ·  above ·  repeatedly ·  to  *(init:  people ·  subject ·  folks · (units · LAG)*

**Top keys:**

-  the family segment are those that appeal to parents fr⟪st⟫ by id
- ING JAVA Page 1068 1038 Java⟪TM⟫ 2
-  how that is even possible, but being a Mom⟪my⟫ does that
-  agree more, and rest assured, as your friends⟪'/⟫family's
- The Gandhi I knew would have said that sexually assaulted⟪ females⟫ should commit
-  to determine the value of a company. A val⟪uator⟫ may use
-  profiles.⏎⏎I agree with Todd that many people are⟪ endorsing⟫ others in
-  Change. Its a sobering reminder of the mess⟪ were⟫ in,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  friends'/family's/clients' legal⟦ expert⟧  →   rest assured, as your friends⟪'/⟫family  (0.89, h3)
-  producing more than $100 billion in revenues⟦,⟧  →   supporting 204 million jobs,⟪2⟫ producing  (0.84, h3)
-  than that of their assets alone.⏎⏎A⟦ val⟧  →   of a company. A val⟪uator⟫ may  (0.88, h3)
- 1/eid1303.041085⟦.⏎⟧  →  520. doi:10.⟪320⟫1  (0.50, h3)
-  again" as "born from above."⟦ Two⟧  →   problems with this passage. One⟪,⟫ I  (0.94, h3)
-  happy and engaged so everyone can enjoy the⟦ experience⟧  →   those that appeal to parents fr⟪st⟫ by  (0.53, h3)

#### L9 kv1 c106 (head h2) — work 0.017, rate 0.407 | cos(k, init)=0.58, cos(q, init)=0.79, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  helpful ·  hopefully ·  abound ·  harmed ·  helping ·  mainly · Probably ·  whatsoever  *(init: \t   \n · \t \n · \n \n · -----------\n\n ·      \r\n)*
- `key S_z`: ,… · urous · .where · ,... · ,. · .picture · ,\\ · abouts  *(init: -\n · \t \n · \t   \n ·                 \r\n ·                             \n)*
- `key R`: lus · .\n\n\n ·  nowrap · ansa · ALAR ·   \n\n\n · .relative · wal  *(init:  `% · idon ·  remin ·  `$ · ansa)*
- `key R_z`:  Santo · .kwargs ·  Phillies · _socket · _datas ·  ftp · lus ·  Walnut  *(init: 945 · ALLOC ·  `% · idon ·  remin)*
- `query S`:  binder ·  agitation ·  Paint ·  boundary ·  furniture ·  banner ·  dend · Behaviour  *(init:  furniture ·  Furniture ·  orientation · orientation ·  shitty)*
- `query S_z`:  binder ·  agitation ·  Paint ·  Birch ·  Broadcast ·  Barnes ·  boundary ·  dend  *(init:  furniture ·  Furniture · urniture ·  recogn ·  Residents)*
- `query R`:  impress · aggio · hud · [url · olid · gree ·  impressed · yny  *(init:  impress · hud · ** · [url · https)*
- `query R_z`:  impress · [url ·  impressed · aggio · [ ·  And ·  ring ·  If  *(init:  impress · hud · --- ·  If · **)*

**Top keys:**

-  stay balanced up there forever. Activity is not enough⟪.⏎⏎⏎⟫Is e
-  (edit: I failed you, I’m sorry⟪)⏎⟫Short note
-  Sortie⏎⏎We are finally doing something evil-like⟪.⏎⏎⏎⟫It is
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
-  of the flowers to identify lilies and orchids⟪.⏎⏎⏎⟫    L
-  that attitude of yours. And that wont be fun⟪."⏎⟫I grit
-  favorite videos, then share those videos with their friends⟪.⏎⏎⟫"It's
-  spontaneously within a period only 2-3 years⟪;⏎⏎⟫Gyn

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the Truman administration's partiality towards Israel⟦.⏎⏎⟧  →   administration's partiality towards Israel⟪.⏎⏎⟫     (0.34, h2)
-  center of the flower that holds the pollen⟦.⏎⏎⏎⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.42, h2)
-  her son and the young woman from developing⟦.⏎⏎⏎⟧  →   are easy enough to live with⟪.⏎⏎⏎⟫Much  (0.51, h2)
-  modest arrangements for the materials that you need⟦.⏎⏎⟧  →   for the materials that you need⟪.⏎⏎⟫House  (0.87, h2)
-  in which things are happening or being done⟦.⏎⏎⏎⟧  →   the action/activity conundrum⟪.⏎⏎⏎⟫1  (0.44, h2)
-  been dubbed “the natural Clomid,”⟦⏎⟧  →   “the natural Clomid,”⟪⏎⟫     (0.69, h2)

#### L9 kv1 c92 (head h2) — work 0.013, rate 0.410 | cos(k, init)=0.64, cos(q, init)=0.65, cos(k, q)=+0.32

**Lens reads (trained; init in parentheses):**

- `key S`: -------------</ · ilm ·  funding ·  Funding · -hidden · éal ·  Grad · \t   \n  *(init:  hopefully ·  recently ·  today ·  finally ·  currently)*
- `key S_z`: -------------</ · ilm · -hidden · AUT · adius · ,module · }}{{ · etu  *(init:  are ·  is ·  this · \tis ·  and)*
- `key R`: ?\n\n\n\n ·  ¦\n\n ·  —\n\n · ayo · ?\n\n\n · »\n\n · …\n\n\n\n · awa  *(init: ?\n\n\n\n · oy · alu · **\n\n · ös)*
- `key R_z`:  ¦\n\n · PEAR · awa · WM ·  🙂\n\n · …\n\n\n\n · ?\n\n\n\n · ayo  *(init: nx · alu · &# · olutely · **\n\n)*
- `query S`:  dazz · 、、 ·  wann ·  humble ·  ¥ ·  Himal ·  imminent · \u200c  *(init:  HERE ·  hopefully ·  elsewhere ·  whim ·  lately)*
- `query S_z`: 、、 · elem · iframe · 其中 · >` · incipal · badge · äge  *(init:  HERE ·  página ·  usted ·  Bookmark · rchive)*
- `query R`: plex · ]] · `` ·  Ace · )x ·  serve ·  ace · Cached  *(init: `` ·  pand ·  bookmark ·  Archive ·  series)*
- `query R_z`: ]] ·  Ace · )x ·  ace ·  serve · plex · x · ``  *(init: `` ·  pand ·  bookmark · ')\n\n\n\n ·  Archive)*

**Top keys:**

- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- 's Happening⏎⏎The Biggest Stories Of The Week⟪ (⟫August 
- Site Menu ▼⏎⏎Crimes Against Tourists⟪⏎⏎⟫Guide No
-  HADOOP-1269⏎⏎DFS Scalability⟪:⟫ namen
-  Salivary Gland⏎Salivary Stones⟪⏎⏎⟫Saliv
-  Bergen⏎⏎proteome dynamics and control⟪ of⟫ proteost
- ⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald Sterling⟪,⟫ Free Speech
- My "favorite" misintepreted Scripture⟪ passages⟫⏎⏎One

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  it below.⏎⏎  • Soya Iso⟦fl⟧  →  Soya Isofl⟪av⟫ones  (0.57, h2)
- , every weight is gyno nipples⟦ fat⟧  →  Gyno nipples⟪ fat⟫ inverted  (0.60, h2)
- ationally at all. It is truly the⟦ most⟧  →  und the Police” is the⟪ Most⟫ Rid  (0.24, h2)
-  such vac- cines have how does⟦ binary⟧  →  Minimum option price⏎⏎How does⟪ binary⟫ options  (0.62, h2)
-  from the barbaric deviation of his philosophy⟦.⏎⏎⏎⟧  →  Thursday⟪,⟫ January  (0.91, h3)
- . R. (2007). Es⟦cher⟧  →  EID Johnson JR. Es⟪cher⟫ich  (0.24, h2)

### L9 kv2

#### L9 kv2 c95 (head h5) — work 0.164, rate 0.482 | cos(k, init)=0.09, cos(q, init)=0.41, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  Wallpaper ·  germany ·  twenties ·  Hungary ·  Deutschland ·  Wow ·  vampires ·  Germany  *(init:  preferably ·  plaster ·  fiberglass ·  openly ·  loosely)*
- `key S_z`: _volume · Utils · .keywords ·  Wallpaper ·  marzo ·  Hungary · .volume ·  Hooks  *(init:  xmlns ·  burner ·  Malone ·  Rockefeller ·  NodeList)*
- `key R`:  [ · ’ · zw ·  `[ ·  or ·  and ·  ([ · -cl  *(init: :</ · : · .</ · :\n ·  Insider)*
- `key R_z`:  [ · . · nant · ’ ·  Slim · -cl · Figure · -d  *(init: :</ · : · .</ ·  Insider · :\n)*
- `query S`:  freaking ·  hopefully ·  somehow ·  weird ·  hugely ·  vastly ·  basically ·  oddly  *(init:  obtain ·  Obtain ·  obtains ·  obtaining ·  allowable)*
- `query S_z`:  freaking ·  selfish ·  somehow ·  geared ·  hugely ·  basically ·  somewhat ·  whim  *(init:  obtain ·  Obtain ·  obtains ·  obtaining ·  duplic)*
- `query R`: \xa0 · , ·  basically · fully ·  literally · nat ·  pro ·  (  *(init:  credit · \xa0 ·  fresh ·  figures ·  PIX)*
- `query R_z`:  literally · , ·  basically · \xa0 ·  ( · nat ·  pro ·  putting  *(init:  PIX ·  fresh ·  credit ·  pressing ·  alors)*

**Top keys:**

- 3?⏎⏎⏎⏎⏎⏎⏎How is my father’s wife’s⟪ grandfather⟫’s only
- LIFE. 43 pages.⏎Academic literature⟪ review⟫⏎ 
-  when the namenode had 40 server handler⟪ threads⟫. server
-  my clothes, and I head towards Fureai⟪ Park⟫.⏎⏎Confirm
- and is a mess, Ron Wilson is a horrible⟪ coach⟫. The
-  I know. Everyone is living together at Fraser's⟪ Ridge⟫. Jamie
-  is the reason. A charismatic young woman with Williams⟪ syndrome⟫, which
- 4⏎⏎Sisterhood of the World Bloggers⟪ Award⟫⏎⏎I

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- entary, with little or no stren⟦uous⟧  →  ⟪Learn⟫ About  (0.89, h5)
- inae.[1] It has a⟦ wings⟧  →  ⟪Act⟫ias  (0.86, h5)
-  Available For Download⏎Last checked : ⟦21⟧  →  ⟪Read⟫ The  (0.89, h5)
-  article as:"Communication and Individual Perception,"⟦ in⟧  →  ⟪Communication⟫ and  (0.92, h5)
- -like.⏎⏎⏎It is morning.⏎I open⟦ my⟧  →  ⟪Chapter⟫   (0.82, h5)
- )wasdissolvedinwater and⟦ the⟧  →  ⟪Gain⟫ up  (0.80, h5)

#### L9 kv2 c97 (head h4) — work 0.152, rate 0.471 | cos(k, init)=0.17, cos(q, init)=0.39, cos(k, q)=-0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  have ·  has ·  thus · ’ve · have ·  our ·  had ·  this  *(init:  largely ·  mainly ·  mostly ·  quite ·  vastly)*
- `key S_z`:  of · of ·  have ·  by ·  and ·  has ·  with ·  to  *(init:  rhe ·  scant ·  lest ·  Cair ·  frail)*
- `key R`: &C · đ · \xa0\n · vey · » ·  chance ·  \n · ching  *(init:  wir ·  given ·  Rotterdam ·  Portug · ceu)*
- `key R_z`: ching ·  MCS · » ·  possibly · _cpp · ={\n · &C ·  potentially  *(init:  Rotterdam ·  Portug ·  wir ·  given · ,it)*
- `query S`:  arguably ·  squarely ·  oddly ·  abound ·  downright ·  supposedly ·  strangely ·  Ironically  *(init:  crisp ·  Appalach ·  ingr ·  prag ·  pepp)*
- `query S_z`:  squarely ·  arguably ·  dearly ·  así ·  atroc ·  horrend ·  frivol ·  aujourd  *(init: ecd · ähr ·  culp ·  Hond ·  ingr)*
- `query R`:  that ·  and ·  at · , ·  onto · -g · -lo ·  favorite  *(init:  favourite · ak · ada · adas · agini)*
- `query R_z`:  that ·  and · -g ·  at · , · -lo · -c ·  Ba  *(init: adas · ak · Probe ·  Gerr ·  Alg)*

**Top keys:**

-  Business Management⏎⏎One’s perspective determines how they view⟪ the⟫ world.
- ⏎⏎This guide addresses tourist crime, beginning by describing⟪ the⟫ problem and
-  have not come across a song that IS tied to⟪ the⟫ series and
- ⏎⏎by Renee Miller Google⏎    Look at⟪ the⟫ center of
-  take military training course⏎⏎With the enthusiastic support of⟪ the⟫ Saskatchewan government
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  one of my points below courtesy of Ben Root from⟪ the⟫ awesome Home
-  I came across a section where Huxley discusses⟪ the⟫ role and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Lee⏎⏎I’ve reviewed themes for N⟦AR⟧  →  ⟪K⟫ur  (0.95, h4)
-   • Visitor Address⏎    Thorm⟦ø⟧  →  ⟪•⟫ E  (0.98, h4)
-  (2004)⏎⏎by Ronald W.⟦ Gl⟧  →  ⟪201⟫5  (0.97, h4)
- ness⏎⏎by the late Carl C.⟦ P⟧  →  ⟪Thursday⟫,  (0.98, h4)
- : zhi-gnas). According to⟦ Jam⟧  →  ⟪Psych⟫ology  (0.91, h4)
-  and resolving power of conventional methods such as⟦ pul⟧  →  ⟪⏎⏎⟫Volume  (0.93, h4)

#### L9 kv2 c72 (head h4) — work 0.083, rate 0.490 | cos(k, init)=0.24, cos(q, init)=0.57, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`: -esque ·  downright ·  hopefully ·  staunch ·  murky ·  awaits ·  striving ·  frankly  *(init: inkel · Kar · Robin · hawk · Man)*
- `key S_z`: -esque ·  nackt ·  Knicks · ensely · _own ·  Mystic · hrs ·  liken  *(init: inkel · imen · hton · rien · inker)*
- `key R`: /ex · ioni ·  glyc · )' ·  acquainted · 's · its · fully  *(init:  Jr · oppins · aren · alling · .scope)*
- `key R_z`:  glyc ·  acquainted · ivable · Forget · ioni · django · )' · /ex  *(init:  Jr · .scope ·  peng · July ·  WA)*
- `query S`:  freaking ·  strangely ·  truly ·  largely ·  purely ·  Art ·  rampant ·  oddly  *(init:  Mountain ·  Nik ·  inner ·  autumn ·  Mey)*
- `query S_z`:  trance ·  or ·  Tribal ·  Infantry ·  tribal ·  worldly ·  Art ·  нуж  *(init:  Nik ·  Morgan ·  Mountain ·  magn ·  Mey)*
- `query R`:  ba ·  home ·  suppl ·  happy ·  {{ · , · lander ·  overt  *(init: Neal ·  Campos · lander ·  Schmidt · ,)*
- `query R_z`:  ba ·  suppl ·  Hmm ·  {{ ·  Larry ·  happy ·  o · ,  *(init:  Schmidt · Neal ·  Campos ·  Bob · )`\n)*

**Top keys:**

- ode throughput impacted becuase of global FSNames⟪ystem⟫ lock⏎⏎⏎⏎
- Ice cream cone cupcakes were a huge hit!⏎⏎Had⟪ley⟫ had a
-  vintage-era hockey. What-the-#@!%⟪#⟫ is prime
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
- ING JAVA Page 1068 1038 Java⟪TM⟫ 2
- , which has some features missing in php statd⟪ard⟫ IMAP
-  M.D.⏎Our grateful acknowledgement to the Princeton Bio⟪ Brain⟫ Center for
-  livestock. 5. Fails tohaag⟪and⟫sons2

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  as a building a rail line from Port⟦ ⟧  →  ⟪Ay⟫iti  (0.80, h4)
-  derived from the Nutrient Reference Values for⟦ Australia⟧  →  ⟪Learn⟫ About  (0.87, h4)
- artmentalization⏎⏎Academic article⏎⟦ ⟧  →  ⟪•⟫ E  (0.89, h4)
-  clear that a woman had anointed Jesus⟦ with⟧  →  ⟪Thursday⟫,  (0.86, h4)
- th, Megan McCarty141.jpg⏎⟦Act⟧  →  Act⟪ias⟫ l  (0.96, h4)
- 1000⏎up to 92%⏎⟦Minimum⟧  →  ⟪Gain⟫ up  (0.94, h4)

#### L9 kv2 c91 (head h4) — work 0.076, rate 0.488 | cos(k, init)=0.12, cos(q, init)=0.17, cos(k, q)=-0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  overarching ·  mundane ·  hefty ·  hopefully ·  brilliantly ·  predominantly ·  largely ·  downright  *(init:  thankfully ·  amidst ·  hopefully ·  vastly ·  thereby)*
- `key S_z`:  horrend ·  glob ·  broaden ·  frivol ·  overst ·  vicinity ·  mundane ·  traumat  *(init:  aboard ·  atop ·  onto ·  toward ·  thru)*
- `key R`: &quot · &# · \x80\x99 ·  &# · \x92 · etch · rod · &nbsp  *(init: mere ·  candid ·  Da ·  whit · reece)*
- `key R_z`: Inspectable ·  DS · &# · etch · \x80\x99 · \x92 · quine ·  Als  *(init:  Da ·  whit ·  candid · mere · Feat)*
- `query S`:  understandably ·  arguably ·  abound ·  largely ·  ostensibly ·  hopefully ·  questionable ·  overwhelmingly  *(init:  unlike ·  toward ·  towards ·  via · -from)*
- `query S_z`:  paperback ·  thereafter ·  arguably ·  clientele · iasco ·  ostensibly ·  understandably ·  notoriously  *(init: #from ·  from · -from · _of ·  against)*
- `query R`:  another ·  efforts ·  that · fully ·  effectively · ERO ·  Eff ·  hands  *(init:  its ·  strict ·  those ·  another ·  conventions)*
- `query R_z`:  effectively ·  that ·  Eff ·  directly ·  efforts · 985 · 成 · fully  *(init:  strict ·  those ·  its ·  conventions · /on)*

**Top keys:**

-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  US-China trade war Us china trade war start.⏎⏎⟪Us⟫ china trade
-  can’t you hear me call?⏎⏎Shake some⟪ action⟫’s what
-     Look at the center of the flowers to identify⟪ l⟫ilies and
-  teams. Each month, the units also recognize a⟪ local⟫ high school
-  song that IS tied to the series and is about⟪ Rock⟫ Lee (
-  way to deal with the poor should always be through⟪ private⟫ charity.⏎⏎
-  till after day 20.⏎⏎Any advice? Would⟪ soy⟫ balance me

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-   (Redirected from Luna moth⟦)⏎⟧  →  ⟪Act⟫ias  (0.93, h4)
- . At times the two countries have '⟦ag⟧  →  ⟪Ele⟫ven  (0.93, h4)
- To the Editor: Gupta et al.⟦ raise⟧  →  ⟪⏎⏎⟫Volume  (0.92, h4)
-  Heaton, R. These areas that⟦ receive⟧  →  ⟪Gain⟫ up  (0.71, h4)
-  and misleading diagnosis."Disperceptions of⟦ unknown⟧  →  ⟪Thursday⟫,  (0.89, h4)
-  0 1 4 Each location⟦ features⟧  →  ⟪Restaurant⟫ Development  (0.89, h4)

### L9 kv3

#### L9 kv3 c27 (head h7) — work 0.070, rate 0.433 | cos(k, init)=0.45, cos(q, init)=0.76, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`: :The · …the · >The · nThe · .The · The ·  The · “The  *(init: .The · ()))\n\n · The · >The · -the)*
- `key S_z`:  mastur ·  Jah · ~~~~~~~~~~~~~~~~ · $")\n · tbody ·  sulla · ({})\n ·  -------------------------------------------------------------------------\n  *(init: -the · .The · :The · -The · /The)*
- `key R`:  following · oretical · oria ·  resulting ·  aforementioned ·  recently ·  supposedly ·  hottest  *(init: ses ·  aforementioned · oretical · oret ·  above)*
- `key R_z`:  following · MING ·  perceived ·  Biz · ortal · oria ·  Yi ·  contrary  *(init:  aforementioned · ses ·  above · oret ·  foregoing)*
- `query S`:  freaking ·  hugely ·  largely ·  hopefully ·  vastly ·  Ironically ·  squarely ·  startling  *(init:  eclectic ·  hopefully ·  abound ·  squarely ·  purposely)*
- `query S_z`:  \u200b\u200b ·  hugely ·  Ironically ·  thwart ·  freaking ·  eer ·  caucus ·  worldly  *(init:  langue ·  eclectic ·  spraw ·  voyeur ·  impass)*
- `query R`:  using · DG ·  conducting ·  conduct ·  over · favorite ·  favorite ·  alo  *(init:  either ·  live · _live ·  using ·  a)*
- `query R_z`:  using ·  conducting ·  Florida · DG ·  Zh ·  Gr ·  conduct · Zh  *(init:  either ·  *** · _live ·  automatically ·  live)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  Carey Martell, CEO of the company. "⟪The⟫ biggest problem
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to a Server there in order to create⟦/change⟧  →  ⟪Take⟫ the  (0.96, h7)
- 2. HADOOP-1269⟦⏎⏎⟧  →  ⟪Uploaded⟫ image  (0.92, h7)
-  I'm aware of:⏎⏎1) "⟦The⟧  →  ⟪Thursday⟫,  (0.90, h7)
- ments feature, a way to recommend connections⟦'⟧  →  ⟪Not⟫ So  (0.83, h7)
- , November 8, 2014⟦⏎⏎⟧  →  ⟪This⟫ blog  (0.86, h7)
- ด are a sudden surprise to find out⟦ you⟧  →  ⟪Have⟫ you  (0.92, h7)

#### L9 kv3 c35 (head h7) — work 0.037, rate 0.529 | cos(k, init)=0.32, cos(q, init)=0.61, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  stupidity ·  yelling ·  sexy ·  ugly ·  grinned ·  stupid ·  violin ·  blond  *(init:  tweet ·  tweeting ·  emails ·  tweeted ·  tweets)*
- `key S_z`:  intelig ·  QByteArray · 684 ·  COOKIE · .nickname · ASSWORD ·  Pawn ·  gol  *(init: leftrightarrow · _guide ·  EMAIL ·  tweet ·  emails)*
- `key R`:  and ·  or · able ·  etc ·  ($ ·  such ·  yet ·  though  *(init: ® ·  thereof · -bin · ) ·  label)*
- `key R_z`:  and ·  or · able ·  before ·  though ·  ($ ·  (?) · ,  *(init: ) · ® · lesson · -link · -bin)*
- `query S`:  desperately ·  abound ·  powerhouse ·  onslaught ·  oasis ·  plentiful ·  heavily ·  questionable  *(init:  waving ·  answering ·  elbow · (predictions ·  answered)*
- `query S_z`:  oasis ·  powerhouse ·  unmistak ·  Peninsula ·  stagnant ·  plentiful ·  hometown ·  priceless  *(init:  Expires ·  USERS · .MEDIA · .pub ·  answered)*
- `query R`: \xa0\n ·  death · \xa0 ·  their · known ·  CPR · .impl ·  Death  *(init:  print · print ·  Print ·  printed ·  word)*
- `query R_z`:  death ·  CPR · .impl ·  Death ·  opinions · getParameter · Death ·  bankruptcy  *(init:  print · print ·  Print ·  printed ·  discounts)*

**Top keys:**

-  convincing a bar or restaurant owner that the risk of⟪ illness⟫ is small
-  a Gold Glove last year yet was not offered⟪ arbitration⟫. De
-  transits point to sadness? Look for a prolonged⟪ Saturn⟫ transit.
-  incidents alone, with only our resourcefulness, and⟪ guns⟫. Believe
-  encrusted across his sternum. The microscopic⟪ media⟫ attention puts
- , and delusions of grandeur with lack of⟪ insight⟫. The
-  to 3 litres of sugar solutions containing 4⟪%⟫ of sugar
-  frame, I marked the holes with a pen.⏎⏎⟪Black⟫ hole⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a security flaw in Facebook’s “View⟦ As⟧  →  ⟪Cy⟫ber  (0.79, h7)
-  police? Do these people have a rational⟦ bone⟧  →   Do these people have a rational⟪ bone⟫ in  (0.92, h7)
-  been the case. And may God strike⟦ me⟧  →   been the case. And may⟪ God⟫ strike  (0.48, h6)
-  you to take suggestions, keep your audience⟦’s⟧  →  ⟪Communication⟫ and  (0.75, h7)
-  and you have a better lifetime chance of⟦ dying⟧  →   have a better lifetime chance of⟪ dying⟫ from  (0.51, h7)
-  left hemisphere is often the dominant structure and⟦ controls⟧  →  ⟪Brain⟫ Injury  (0.77, h7)

#### L9 kv3 c68 (head h6) — work 0.022, rate 0.626 | cos(k, init)=0.10, cos(q, init)=0.37, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`:  Yup ·  today ·  carbs ·  bot ·  guy ·  lots ·  carbon ·  woman  *(init: RB · ög · orman · ",- · STIT)*
- `key S_z`:  ole · ilion · -legged · -small ·  bot · crap · ?id ·  Yup  *(init: _least · <Vertex · _sat · acts · orman)*
- `key R`: ュ · lassen · eln · ew ·  \n            \n · ین ·  derechos · idget  *(init: listing ·  times · ('../../../ · istically · emsp)*
- `key R_z`:  \n            \n · ew · Ref · lassen · ュ · 特 · eln · ین  *(init: ('../../../ · listing · istically · msp · ('../../)*
- `query S`: """\r\n\r\n · """\n\n · """\n · ."""\n · ()))\n\n · )]\n\n ·  -*-\n · ')\r\n\r\n  *(init: """\r\n\r\n · ()))\n\n · ')\r\n\r\n · ')}\n · )]\n\n)*
- `query S_z`:  -*-\n · ção · tbody · _runner · IMITER · STIT · ."""\n · avras  *(init: /fa · การ · ệ · 975 · lymp)*
- `query R`: iesen · rames · _sdk ·  .\n · anan · .': · ernal ·  ',  *(init: ivol ·  Voc ·  reservation · +', · alar)*
- `query R_z`: _sdk · iesen ·  ', ·  .\n · Merchant ·  ). · rames · .':  *(init: +', · + · Sport ·  reservation ·  Voc)*

**Top keys:**

-  Time Left : 00 : 30   ⟪ :⟫ 00
-  ingredients, such as GMO soybeans and the waste⟪ products⟫ of factory
-  Tibetan term is shiné [shi-ne] (⟪shi⟫-gnas
-  action that is consonant with the enlightened self-interest⟪ of⟫ those who
-  able to control the creation of new units of a⟪ particular⟫ cryptocurrency.
- :17⏎⏎⏎  • Nichole (Dirr⟪ty⟫H)⏎
-  producers reached out to him to do an imprompt⟪u⟫ Pepsi commercial
-  otherwise hot and humid hell, or wet and cool⟪ fungi⟫ growing inter

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  5020 Bergen⏎⏎proteome⟦ ⟧  →   5020 Bergen⏎⏎pro⟪te⟫ome  (0.29, h6)
-  money⏎⏎Instant payments⏎⏎High density environments⟦ Their⟧  →  ⏎⏎Instant payments⏎⏎High density⟪ environments⟫ Their  (0.45, h6)
-  items off said skin.⏎⏎I know those⟦ of⟧  →   textile items off said skin.⏎⏎⟪I⟫ know  (0.40, h7)
- -10 15:11⏎⏎   ⟦ So⟧  →  ery Cross by Diana Gabald⟪on⟫ Online  (0.21, h7)
-  Riedel (AP)⏎⏎New research⟦ is⟧  →  New Research⟪ Links⟫   (0.51, h7)
- 0 1 4 Each location features⟦ a⟧  →  ⟪Restaurant⟫ Development  (0.24, h6)

#### L9 kv3 c89 (head h7) — work 0.015, rate 0.446 | cos(k, init)=0.63, cos(q, init)=0.55, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`:  ::: · Grad · >.</ ·  Grad · \x0c\n · éal ·  amidst · .”\n\n\n\n  *(init: hope ·  countdown · frag ·  Hope · ())))\n)*
- `key S_z`:  ::: · -------------</ · Grad ·  hend · éal · >.</ · aternity · ece  *(init: rising · frag · }\\ ·  deliber ·  Grad)*
- `key R`: ?\n\n\n\n · ?\n\n\n · **\n\n · eday · \n\n\n\n\n\n\n · boxed ·  Signed · :\n\n\n  *(init: ?\n\n\n\n · itemap ·  scientifically · UNG ·  anew)*
- `key R_z`: ?\n\n\n\n · ?\n\n\n · eday · //\n\n · boxed · ??\n\n · \n\n\n\n\n\n\n · finalize  *(init:  scientifically · itemap · UNG ·  errors · INTR)*
- `query S`:  rightly ·  thus · /) · ...) · ."\n\n\n\n ·  así ·  Perhaps · …)  *(init: ”。 · '}\n\n · })\r\n\r\n · ())))\n · ...])*
- `query S_z`: \xading · ...) · )— · -) · ]*) · /) · }], ·  />  *(init:  Pdf · osals · ]*) ·  Asked · **)*
- `query R`:  Fate · Â · .parallel · ]] ·  fate · dic ·  Ace ·  Cbd  *(init:  Friday · cake · urge · akah ·  premiere)*
- `query R_z`:  Ace ·  Fate · ]] · Â · dic · .parallel ·  carb ·  Cbd  *(init: cake ·  Friday ·  premiere · akah · .intent)*

**Top keys:**

- ID Johnson JR. Escherichia coli Cluster⟪ Evaluation⟫. Emer
- 5020 Bergen⏎⏎proteome dynamics⟪ and⟫ control of
- Site Menu ▼⏎⏎Crimes Against Tourists⟪⏎⏎⟫Guide No
- . HADOOP-1269⏎⏎DFS Scal⟪ability⟫: nam
-  2013⏎⏎Gandhi, the patron⟪ saint⟫ of misogyn
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- uxley on propaganda and why we fall for it⟪⏎⏎⟫Reading through
-  "favorite" misintepreted Scripture passages⟪⏎⏎⟫One of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , J. R. (2007⟦).⟧  →   Escherichia coli Cluster⟪ Evaluation⟫.  (0.54, h7)
- , every weight is gyno nipples⟦ fat⟧  →  Gyno nipples fat⟪ inverted⟫⏎⏎  (0.59, h7)
-  vac- cines have how does binary⟦ options⟧  →  How does binary options brokers make⟪ money⟫⏎⏎  (0.34, h7)
-  in Communication⏎⏎Back to: Business Management⟦⏎⏎⟧  →   article as:"Communication and Individual⟪ Perception⟫,"  (0.38, h7)
- ationally at all. It is truly the⟦ most⟧  →  ” is the Most Ridic⟪ulous⟫ Thing  (0.20, h7)
- iedel (AP)⏎⏎New research is⟦ quant⟧  →  New Research Links 37⟪%⟫ of  (0.36, h7)

### L9 kv4

#### L9 kv4 c89 (head h8) — work 0.104, rate 0.412 | cos(k, init)=0.31, cos(q, init)=0.83, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  The · The · …the · >The · :The · nThe · \tthe ·  THE  *(init: ()))\n\n · '))\n\n · """\r\n\r\n · )]\n\n · "))\n\n)*
- `key S_z`:  Valent ·  Judges ·  unzip · _CTX · typedef · .tests · timeout · :The  *(init: .EXIT · .tail · _lb · .opendaylight · getNode)*
- `key R`:  following ·  same · oretical ·  slightest ·  entirety ·  simplest ·  latest ·  most  *(init: ses · den ·  likes ·  entire · +":)*
- `key R_z`:  same ·  usual ·  most ·  simplest ·  very ·  following · oretical · .Begin  *(init: ses · den · covers · +": ·  entire)*
- `query S`:  vastly ·  largely ·  hopefully ·  looming ·  hugely ·  mostly ·  freaking ·  Mostly  *(init:  angst ·  vastly ·  looming ·  freaking ·  sheer)*
- `query S_z`:  moot ·  thwart ·  looming ·  hiatus ·  vastly ·  hugely ·  whim ·  petty  *(init:  angst ·  faut ·  impass ·  spraw ·  chatt)*
- `query R`:  Pra ·  pro ·  really ·  human ·  purely ·  traveling ·  directly ·  Pro  *(init:  entirely ·  really ·  Abr ·  completely ·  Vis)*
- `query R_z`:  Pra ·  purely ·  religious ·  pro ·  really ·  directly ·  Pro ·  Sh  *(init:  entirely ·  Abr ·  completely ·  purely ·  really)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat
-  See map.⏎⏎Life cycle[edit]⏎⏎Based on⟪ the⟫ climate in
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  save his career. Almost any player that comes to⟪ the⟫ Bluehole

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  from Thomas Jefferson:⏎⏎“If a nation expects⟦ to⟧  →  ⟪Tag⟫ Archives  (0.76, h9)
- ⏎  • Visitor Address⏎    Th⟦orm⟧  →  ⟪•⟫ E  (0.91, h9)
-  Professor, updated September 29, ⟦201⟧  →  ⟪Communication⟫ and  (0.94, h9)
- 5669463776_afe945920⟦c⟧  →  ⟪Say⟫ it  (0.95, h9)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.93, h9)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.95, h8)

#### L9 kv4 c26 (head h9) — work 0.048, rate 0.533 | cos(k, init)=0.12, cos(q, init)=0.21, cos(k, q)=-0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  Busty ·  swirling ·  nostalg ·  Cumberland ·  Sultan ·  seminar ·  wizards ·  Nordic  *(init: ')\n\n\n\n · )\n\n\n\n\n\n\n\n · )\n\n\n\n ·         \n        \n        \n ·     \n    \n    \n)*
- `key S_z`: arrera · 598 ·  Cumberland ·  Rosenstein ·  Sullivan · clave ·  Sultan ·  Laguna  *(init: ews · weep · ewn · owns ·  funnel)*
- `key R`:  and ·  or · /r · riz · /pr · es · /s · race  *(init:  first ·  firstly ·  chart ·  begins ·  tableau)*
- `key R_z`: /pr ·  and · /r · /s · ierre ·  Pf · riz ·  or  *(init:  begins ·  paragraphs ·  paragraph ·  excerpts ·  tableau)*
- `query S`:  abound ·  freaking ·  largely ·  arguably ·  glorious ·  startling ·  rampant ·  shy  *(init:  evening ·  milieu ·  debunk ·  devoid ·  soften)*
- `query S_z`:  healer ·  abound ·  standalone ·  awaits ·  healing ·  heal ·  shy ·  soaking  *(init:  outro ·  verses ·  envelop ·  sop · wed)*
- `query R`: \xa0 · istro · ENE · enes ·  trained · idor · \xa0\n ·  third  *(init: -open · imb · animate ·  narration ·  cleans)*
- `query R_z`: istro ·  Verd · enes · ENE ·  trained ·  Bob ·  augmented · idor  *(init: -open ·  narrative ·  opening · _AG · imb)*

**Top keys:**

-  suicide by some grotesque means (true to his⟪ Jain⟫ philosophy of
- In the News⏎⏎How a large protein complex as⟪sembles⟫ in a
-  popular (and insightful) work, A Brave New⟪ World⟫, titled
-  on your internet browser to use the DI calculator.⏎⏎⟪kJ⟫ per day
-  convincing a bar or restaurant owner that the risk of⟪ illness⟫ is small
- ure Ward 6.’⏎‘You will be⟪ briefed⟫ on the
-  20 minutes respectively. However, there is a⟪ leakage⟫ at the
-  reactions, there must be a hundred ways to go⟪ crazy⟫ and be

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  progresses toward dementia and paralysis.⏎⏎Pell⟦agra⟧  →   dementia and paralysis.⏎⏎Pell⟪agra⟫:  (0.86, h9)
-  Cap Haitian or the Artib⟦on⟧  →  ⟪Ay⟫iti  (0.77, h9)
-  companion piece to last year’s Master of⟦ Man⟧  →  ⟪Pred⟫ator  (0.78, h9)
-  Individual Perception," in The Business Professor,⟦ updated⟧  →  ⟪Communication⟫ and  (0.89, h9)
-  forced into overhyping him.⏎⏎(S⟦er⟧  →  ⟪Wednesday⟫,  (0.89, h9)
-  beginning of ⏎      time. The mentioning⟦ of⟧  →  ⟪It⟫'s  (0.90, h9)

#### L9 kv4 c122 (head h8) — work 0.041, rate 0.464 | cos(k, init)=0.30, cos(q, init)=0.28, cos(k, q)=+0.37

**Lens reads (trained; init in parentheses):**

- `key S`:  })),\n ·  😉\n\n ·  🙂 ·                                                                                             · >'). · /'. · )))), · }".  *(init: because · Around · during ·  throughout ·  arises)*
- `key S_z`:                                                                                             · .responseText · _literal ·                                                                                                 ·  {{{ ·  })),\n ·  Verg · .parametrize  *(init: Around ·  ######################## · because ·  ############ ·  Around)*
- `key R`:  when ·  especially ·  kun · OPTIONS · oso ·  just · orne ·  assuming  *(init: ward · wards ·  modes · EZ ·  birth)*
- `key R_z`:  when ·  kun ·  assuming ·  bonne ·  just · _FALSE · oso ·  simply  *(init: ward · EZ ·  judging ·  stud ·  modes)*
- `query S`:  abound ·  hopefully ·  freaking ·  vastly ·  largely ·  hugely ·  folks ·  thankfully  *(init:  harsh ·  courage ·  campaigning ·  arrogance ·  backlash)*
- `query S_z`:  abound ·  whim ·  itself ·  bliss ·  folks ·  hugely ·  Ironically ·  freaking  *(init: -chair · guards ·  campaigned · chair · archy)*
- `query R`:  at ·  also ·  eventually ·  specifically ·  and · , ·  understandably ·  on  *(init:  before ·  during ·  because ·  when ·  since)*
- `query R_z`:  at ·  also ·  specifically · .\n\n ·  and ·  understandably ·  obviously · ,  *(init:  before ·  during ·  because ·  when ·  since)*

**Top keys:**

-  no doubt benefit those readers dealing with the problem abroad⟪.⏎⏎⟫Related Problems
-  Definitely their worst A-side after becoming major for sure⟪.⏎⏎⟫3.
-  method is not practical, then follow the below steps⟪.⏎⏎⟫You can
-  is port 3389 although you can change this⟪.⏎⏎⟫The other
- , and put it right in front of the users⟪."⏎⏎⟫Martell
- ermo’s position as a leader in the furniture market⟪.⟫ The third
-  harsh winter and what the warmth is bringing for them⟪.⟫ They’ve
-  using Chin-lung Hu would be better right now⟪.⏎⏎⟫We all

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  2. Being broke is no joke⟦ haha⟧  →  . Being broke is no joke⟪ haha⟫⏎  (0.76, h8)
-  achieve our goals. It is to be⟦ kept⟧  →  ⟪Communication⟫ and  (0.75, h8)
-  January 19, 2013⏎⏎⟦Filed⟧  →  ⟪K⟫ur  (0.91, h8)
-  believed to have a "psychiatric illness⟦"⟧  →  ⟪Thursday⟫,  (0.58, h8)
-  kapab”, Haitians can solve their⟦ problems⟧  →  ⟪Ay⟫iti  (0.71, h8)
- ary Stones⏎⏎Salivary stones are⟦ present⟧  →  ⟪Select⟫ Page  (0.81, h8)

#### L9 kv4 c125 (head h8) — work 0.023, rate 0.535 | cos(k, init)=0.24, cos(q, init)=0.09, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  innovate ·  nation ·  occupy ·  devote ·  stint ·  Orb ·  occupies ·  Ease  *(init: １０ · STIT · _estimators · bcrypt · .COL)*
- `key S_z`:  init ·  nucle · ód ·  ot ·  ix ·  dell · Ease ·  Forty  *(init: _cores · _RECV · _collision · scription · _receiver)*
- `key R`: egin · &quot · ...\n\n\n · ilater ·  Inv ·  sau ·  - ·  −  *(init:  or · acies · able · ector ·  eq)*
- `key R_z`:  Inv · egin · Inv ·  sau · ilater ·  − · enie · -seven  *(init:  eq · able · -in · acies · -)*
- `query S`: """\r\n\r\n · """\n\n · ög · })\r\n\r\n · )]\n\n · :', ·  :", · %)\n\n  *(init: relation · VERAGE · Functions · abled · USE)*
- `query S_z`: ög · :', · ",- · -", · :", · .stdin · """\r\n\r\n ·  :",  *(init: abled · relation · (system · /community · Configure)*
- `query R`: itter · uppe · arie · //' · adro ·  halves · rie ·  remainder  *(init: roz · odd · logg · .Ag ·  curs)*
- `query R_z`: uppe · itter · Seat · _HW ·  Half ·  PCIe · ewhat · itting  *(init: logg · odd · .Ag · roz ·  taxing)*

**Top keys:**

-  Five Precepts⏎Nirvāna ·⟪ Three⟫ Jewels
-  with a 2 week history of chills and⟪ non⟫-productive
- ⏎Phylum: Arthropoda⏎Class:⟪ In⟫secta
-  Otona wa Wakatte Kurenai (⟪Less⟫ Vocal)⏎
- I will find a way⏎To get to you⟪ some⟫ day.⏎
- elimination of non-functional proteins etc.. Dist⟪ortion⟫ of this
- 2011⏎⏎Black Hole⏎⏎A black hole is⟪ a⟫ region of
- More Options⏎⏎Donald Sterling, Free Speech, and⟪ Other⟫ Things People

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  fitting materials to sort it out. In⟦ the⟧  →   Your Roofs?⏎⏎At the⟪ point⟫ when  (0.55, h8)
- atte Kurenai January 19⟦,⟧  →  ⟪K⟫ur  (0.82, h8)
-  to come?⏎⏎⏎Of course it would be⟦ easy⟧  →  ⟪Say⟫ it  (0.28, h8)
-  LinkedIn's Endorsements⏎⏎David Berk⟦owitz⟧  →  ⟪Not⟫ So  (0.85, h8)
- I know those of you living in North⟦ India⟧  →  ⟪Cele⟫brate  (0.40, h8)
- Heard⏎⏎You hear someone prying⟦ at⟧  →  ⟪Why⟫ “  (0.59, h8)

### L9 kv5

#### L9 kv5 c6 (head h10) — work 0.155, rate 0.441 | cos(k, init)=0.40, cos(q, init)=0.90, cos(k, q)=+0.00

**Lens reads (trained; init in parentheses):**

- `key S`: :The · >The · -The · The ·  The · nThe · .The · …the  *(init: ()))\n\n · .The · })\r\n\r\n · ])\n\n · '))\n\n)*
- `key S_z`: tbody ·  iar · Laugh · ===========\n · Wrapped · .EXIT ·  Fuse · ~~~~~~~~~~~~~~~~  *(init: -the · .The · /The · -The · :The)*
- `key R`:  following ·  slightest · /container ·  outset · urge · oretical · —he · OX  *(init: oret · ses ·  aforementioned · oretical ·  slightest)*
- `key R_z`:  Kent · (Float · Kit · OX ·  outset · /container ·  kem · ¦(  *(init:  aforementioned · oret ·  slightest · ses ·  foregoing)*
- `query S`:  freaking ·  supposedly ·  hopefully ·  abound ·  arguably ·  understandably ·  squarely ·  downright  *(init:  freaking ·  abound ·  squarely ·  hopefully ·  arguably)*
- `query S_z`:  supposedly ·  freaking ·  whim ·  \u200b\u200b ·  oasis ·  squarely ·  abound ·  paperback  *(init:  langue ·  indiscrim ·  oasis ·  Zika ·  \u200b\u200b)*
- `query R`:  a ·  our ·  at ·  Str ·  the ·  favorite ·  living ·  using  *(init:  Spot ·  a ·  the ·  spot ·  living)*
- `query R_z`:  Str ·  Florida ·  a ·  at ·  the · /w · 593 ·  w  *(init:  a ·  the ·  Spot ·  *** ·  Str)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  or determine whether a buyer’s offer is reasonable.⏎⏎⟪The⟫ process can
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ?⏎⏎⏎⏎⏎⏎⏎The body weight of seven students⟦ of⟧  →  ⟪A⟫pt  (0.95, h10)
- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.99, h10)
-  read?⏎I'll never read the Lord⟦ of⟧  →  ⟪This⟫ blog  (0.88, h10)
-  luna⏎(Linnaeus,⟦ ⟧  →  ⟪Act⟫ias  (0.88, h10)
-  study and a climate change and health scientist⟦at⟧  →  ⟪New⟫ Research  (0.87, h10)
-  Mass Market Paperback⏎Number of Pages :⟦ ⟧  →  ⟪Read⟫ The  (0.92, h10)

#### L9 kv5 c8 (head h10) — work 0.026, rate 0.636 | cos(k, init)=0.31, cos(q, init)=0.29, cos(k, q)=-0.05

**Lens reads (trained; init in parentheses):**

- `key S`: !!!! ·  Viktor ·  Yug ·  Pir ·  GANG ·  videog ·  bon ·  !!  *(init:  mankind ·  worldwide ·  homeland ·  lately ·  industry)*
- `key S_z`:  Yug ·  VIR ·  QUI ·  Pir ·  bek ·  Naw ·  GANG ·  Pon  *(init:  mond · \tthe · /pm ·  OUR ·  lear)*
- `key R`:  each ·  and ·  (\\ ·  being · uter ·  please ·  such ·  respectively  *(init: -billion ·  ¦\\ ·  nation ·  nowadays ·  \\)*
- `key R_z`: 617 ·  each ·  plum · 062 ·  nullable ·  tal · -w ·  and  *(init: -billion ·  ¦\\ ·  nowadays ·  \\ ·  nations)*
- `query S`:  hopefully ·  largely ·  mostly ·  primarily ·  mainly ·  understandably ·  lately ·  arguably  *(init:  hopefully ·  lately ·  understandably ·  largely ·  arguably)*
- `query S_z`:  onslaught ·  mostly ·  primarily ·  speculated ·  hopefully ·  longtime ·  fundament ·  squarely  *(init:  seguir ·  anywhere ·  homeland ·  usted ·  decidedly)*
- `query R`:  husband · aus · hee ·  house · hus ·  husbands ·  boyfriend · aning  *(init:  nowadays ·  nation ·  tod ·  modern ·  overseas)*
- `query R_z`: aus ·  husband · hee · aning · hus ·  house ·  Judgment · aves  *(init:  nowadays ·  tod ·  nation ·  overseas ·  modern)*

**Top keys:**

-  is nice, but some of the melodies between the⟪ girls⟫ hurt my
-  have fueled speculation about where growth--both through M⟪&A⟫ and new
-  But bringing back the raw egg, by convincing a⟪ bar⟫ or restaurant
-  pleased to announce the launch of their Indieg⟪ogo⟫ project for
-  J. Wampler, PhD⏎In Cre⟪ole⟫ kapab
-  up on this because this is my 1st⟪ cycle⟫ but from
-  a better idea of the maps in the audience’s⟪ heads⟫ to make
- anium could have seen this when he decided to play⟪ king⟫ of the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  he WAS ADDICTED TO ⏎     ⟦ IT⟧  →       enjoyed LET when he was⟪ five⟫.  (0.74, h10)
-  to be in the book. This is⟦ the⟧  →  , the weakest book in the⟪ series⟫.  (0.64, h10)
-  on⏎⏎What's Happening⏎⏎The⟦ Biggest⟧  →  The Biggest Stories Of The⟪ Week⟫ (  (0.74, h10)
-  to expect from the astrological influence.⟦ Having⟧  →   aware of what planet Uranus⟪ is⟫ trans  (0.19, h10)
-  we got home from brunch, I tried⟦ to⟧  →   time deciding what to do for⟪ her⟫ birthday  (0.35, h10)
-  implementing layered defenses, tools with artificial intelligence⟦ and⟧  →   layered defenses, tools with artificial⟪ intelligence⟫ and  (0.68, h10)

#### L9 kv5 c127 (head h11) — work 0.018, rate 0.604 | cos(k, init)=0.04, cos(q, init)=0.23, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`: ก ·  Yup ·  ox ·  Nin ·  nin · (ad · 01 ·  omnip  *(init: """\r\n\r\n · .)\n\n\n\n · ()))\n\n · ...\n\n\n\n\n\n · ANTE)*
- `key S_z`: &lt · ก ·  &# ·  toc ·  irre · его · /x · NDAR  *(init: LoadIdentity · {" · UTDOWN ·  Truman ·  "?")*
- `key R`: ump ·   \n · رو ·  \n · ュ · olver · TS ·  drive  *(init: UDO ·  Options ·  option · iteration ·  exon)*
- `key R_z`: ump · coholic ·  torso ·  Hairst · -dis · TS · رو ·  subdiv  *(init: President · UDO ·  exon · ZZ ·  President)*
- `query S`: """\r\n\r\n · ')\r\n\r\n · """\n\n · )]\n\n · ]\r\n\r\n · /\n\n\n · """\n\n\n · '\r\n\r\n  *(init: """\r\n\r\n · ')\r\n\r\n · '''\r\n · """\n\n · """\r\n)*
- `query S_z`: import ·  */\n\n · "\n\n\n\n · """\r\n\r\n · """\n · """\n\n · ')\r\n\r\n · """\n\n\n  *(init: -President · -president · elfth · .nt · ４)*
- `query R`: erro · erator ·  contexts · eos · lectron ·   \n    \n · ereo · xe  *(init: ovah · isoft · erable · erre · xon)*
- `query R_z`: erro ·   \n    \n · 064 ·  SON ·  contexts ·  ses · erator ·  \n    \n  *(init:  folds · isoft ·  cancell ·  playoffs · ovah)*

**Top keys:**

-  classification⏎Kingdom: Animalia⏎Phylum⟪:⟫ Arthrop
-  signals across axonal-dendric connections known as⟪ syn⟫apses.
-  prying at your front door. They are trying⟪ to⟫ break into
- Buddhism and psychoanalysis⏎Budd⟪h⟫ism and
-  of 17 kgs. of tea is Rs⟪.⟫ 161
-  can escape. The theory of general relativity predicts⟪ that⟫ a sufficiently
- , showy flowers. Both are angiosperms⟪,⟫ or flowering
-  can be caused by hormones, which act over the⟪ plac⟫enta (

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to it, and we know, yes⟦ we⟧  →  iler than LET. For we⟪ know⟫ that  (0.59, h11)
-  than a couple of days at a time⟦.⏎⏎⟧  →   couple of days at a time⟪.⏎⏎⟫On  (0.83, h11)
-  up to 114 mm (4⟦.⟧  →  ⟪Act⟫ias  (0.95, h10)
-   : 00⏎⏎The cost of⟦ ⟧  →  ⟪A⟫pt  (0.96, h10)
-  them (well, most of them⟦ did⟧  →  6 billion in debt and investors⟪ thanked⟫   (0.36, h11)
-  pioneer societies; and both are still absorbing⟦ and⟧  →   societies; and both are still⟪ absorbing⟫ and  (0.79, h11)

#### L9 kv5 c97 (head h10) — work 0.012, rate 0.474 | cos(k, init)=0.44, cos(q, init)=0.53, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  officially ·  Often ·  almost ·  openly · often ·  oddly ·  often ·  apparently  *(init:  Annie · An ·  AE · _OD · Al)*
- `key S_z`: -al ·  Al ·  AW · -exp ·  Alf · -Al · 08 ·  Eg  *(init:  Ange ·  Annie · Ir ·  OA ·  Omn)*
- `key R`:  liqu · idi · uw · ñas · Inspectable · inqu ·  Lis · `,\n  *(init: prefer · _native · -", · _Man · AGE)*
- `key R_z`:  liqu · =head · ñas ·  Schema · Inspectable ·  Conj · _rs · NOWLED  *(init: =head · prefer · _Man · -", · _native)*
- `query S`:  abound ·  mainstream ·  openly ·  outright ·  objectively ·  commonplace ·  largely ·  layered  *(init: Toronto · -European ·  Toronto · -an · (an)*
- `query S_z`:  venir ·  reperc ·  beige ·  layered ·  abound ·  hect ·  horrend ·  adorn  *(init: .enterprise · -European · Toronto · -basket · _ENDIAN)*
- `query R`: vil ·  enf ·  polls ·  ab · mun ·  ect ·  nd · EXIT  *(init:  effort ·  encore · vil ·  Dudley ·  understanding)*
- `query R_z`:  enf ·  nd · vil · EXIT ·  ect ·  enn ·  ab · <!--  *(init:  effort ·  Dudley ·  encore · vil ·  understanding)*

**Top keys:**

-  days if you are an avid fan of cocktails.⟪ In⟫ many classic
-  the flowers to identify lilies and orchids.⏎⏎⏎⟪   ⟫ Lilies
-  how can we predict what exactly is inherently unpredictable?⏎⏎⟪Often⟫ times a
-  deeper to find the real problems affecting the Dodgers.⏎⏎⟪While⟫ it's
-  by the allure of the ocean and its ecology.⟪ As⟫ fish farming
-  central means by which totalitarian regimes control their populace.⏎⏎⟪To⟫ do this
- ake some Action – Flamin’ Groovies⏎⏎⏎⏎⟪In⟫ my last
-  manufacturing approach could sell similar products at lower prices.⏎⏎⟪In⟫ addition,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 5 Portland, OR⏎⏎Center for Problem⟦-O⟧  →  ⟪201⟫5  (0.97, h10)
- ates and rabbits have suggested the feasibility of⟦ an⟧  →  clinical studies in animal models involving⟪ b⟫bro  (0.41, h10)
-  variables like this. –  chris⟦ay⟧  →  ⟪Take⟫ the  (0.92, h11)
-  Def and Trevoy Pointer have put together⟦ an⟧  →  ⟪"This⟫ all  (0.67, h10)
-  times to research clean water and assist an⟦ ⟧  →  Ayiti⟪ Kap⟫ab  (0.49, h10)
-  and army. South American states immediately called⟦ an⟧  →  ⟪Col⟫omb  (0.74, h11)

### L9 kv6

#### L9 kv6 c73 (head h13) — work 0.290, rate 0.484 | cos(k, init)=0.11, cos(q, init)=0.50, cos(k, q)=-0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  moreover ·  hoped ·  elsewhere ·  mainly ·  furthermore ·  lately ·  soon  *(init: ()))\n\n · "\n\n\n · '))\n\n\n ·  )\r\n\r\n · ):\r\n\r\n)*
- `key S_z`:  successors ·  moreover ·  successor ·  furthermore ·  predecessor ·  differed ·  reluctance ·  vicinity  *(init: clude · avors · trieve · ller · érieur)*
- `key R`:  QtCore · ssa · /by · anton · clid · 否 · rix · /ns  *(init: ients · iente · rase · ugin · ponent)*
- `key R_z`:  QtCore · 否 · ssa · BU · /by · /licenses · .cls · clid  *(init: rase · ponent · iente ·  icy ·  safety)*
- `query S`:  abound ·  supposedly ·  hopefully ·  vastly ·  largely ·  somewhat ·  understandably ·  squarely  *(init:  viewpoint ·  vagina ·  tourist ·  streets ·  vibe)*
- `query S_z`:  abound ·  supposedly ·  somewhat ·  squarely ·  outpost ·  eer ·  oasis ·  presumably  *(init:  vagina ·  voz · .skin ·  Sabb ·  Sheikh)*
- `query R`:  when ·  for · , ·  directly ·  over ·  upon ·  just ·  from  *(init:  herself ·  indirectly ·  alive ·  implicitly ·  Passive)*
- `query R_z`:  when ·  for ·  directly · , ·  just ·  at ·  purely ·  entirely  *(init:  implicitly ·  indirectly ·  Passive · IV ·  IV)*

**Top keys:**

-   3. Hobo Brazil (Brazil edition⟪ only⟫)⏎ 
-  need to convert your energy to use regular appliances⟪⏎⏎⟫Like I
-  of Scripture to make points that it simply doesn't⟪ because⟫ of either
-  genre right now. Any suggestions ⟪send⟫ them
-  important issues regarding molecular profiling as an epidemiologic tool⟪ (⟫1).
-  TV console hack⏎⏎⏎⏎  • IKEA LACK⟪ TV⟫ unit.
-  3 timeframes to roughly gauge bias of market⟪ now⟫. Similarly
-  00⏎⏎The cost of 15 kgs⟪.⟫ of sugar

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a fan-girl point of view, Kas⟦ie⟧  →  ⟪This⟫ blog  (0.97, h13)
- Nirvāna · Three Jew⟦els⟧  →  ⟪Psych⟫ology  (0.94, h13)
- , express or implied, is given in⟦ connection⟧  →  ⟪Learn⟫ About  (0.97, h13)
-  in about 1.3% of⟦ the⟧  →  ⟪Select⟫ Page  (0.98, h13)
- ism." Trump's foreign policy, if⟦ there⟧  →  ⟪﻿⟫Us  (0.94, h13)
-  nation expects to be ignorant and free,”⟦ said⟧  →  ⟪Tag⟫ Archives  (0.95, h13)

#### L9 kv6 c126 (head h12) — work 0.115, rate 0.538 | cos(k, init)=0.10, cos(q, init)=0.24, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`: ’ve ·  whereby · 've · ´s ·  whopping ·  hugely ·  sheer ·  Having  *(init: And ·  And · “And · (and · "And)*
- `key S_z`: —with · —if ·  whereby · _of · ´s · .only · pecially · +:  *(init: And ·  And · “And · ,parent · ,and)*
- `key R`: /com · -first · istol · ordial · umer ·  abl · /not · Base  *(init: rette · ь · ret · rett · 893)*
- `key R_z`: istol · ordial · .Standard ·  abl · django · openssl ·  of · otten  *(init: rette · 893 · ь · ret · rett)*
- `query S`: ’ve ·  freaking · 've ·  whose ·  hugely ·  vastly ·  largely · ‘s  *(init: (and ·  And · And · …and · (which)*
- `query S_z`:  of · ,and ·  OF · ’s ·  and ·  by ·  whose ·  to  *(init:  and · (and ·  AND ·  And · and)*
- `query R`:  something ·  one ·  ‘ ·  ..."\n\n ·  an ·  truly ·  everything ·  yours  *(init: /or ·  hence ·  therefore ·  thus · /OR)*
- `query R_z`:  one ·  something ·  an ·  truly ·  ______ ·  genuinely ·  a ·  always  *(init: /or ·  hence ·  therefore ·  thus ·  other)*

**Top keys:**

-  meals. The size and number, as well as⟪,⟫ symptoms of
-  generally involve one of several scenarios:⏎⏎  • The⟪ tourist⟫ is an
-  on arms supplies was reversed with the lifting of the⟪ existing⟫ embargo.⏎⏎
-  achieved via balance of different activities like translation of⟪ new⟫ proteins,
-  TV", a free mobile application to allow Youtube and⟪ users⟫ to create
-  else.⏎⏎Q: So it's not about a⟪ where⟫ there's
-  2006⏎⏎Twenty-Nine Medical Causes of⟪ “⟫Schizophren
-  what the police represent.⏎⏎The people who cry,⟪ “⟫Defund

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  as medical or dietary advice nor to take⟦ the⟧  →  ⟪Learn⟫ About  (0.95, h12)
- ing/⏎⏎Other suggestions?⏎⏎share¦im⟦prove⟧  →  ⟪Take⟫ the  (0.95, h12)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.98, h12)
-  Both countries are vibrant democracies whose political⟦ and⟧  →  ⟪Ele⟫ven  (0.85, h12)
- olationism." Trump's foreign policy,⟦ if⟧  →  ⟪﻿⟫Us  (0.89, h12)
-  Complete Reference source index counter each time,⟦ the⟧  →  ⟪Gain⟫ up  (0.92, h12)

#### L9 kv6 c107 (head h13) — work 0.019, rate 0.443 | cos(k, init)=0.62, cos(q, init)=0.68, cos(k, q)=+0.39

**Lens reads (trained; init in parentheses):**

- `key S`:  therefore ·  homeland ·  thus · \n\n\n\n\n\n\n\n\n ·  HERE · ="../../ ·  journalism ·  HOME  *(init:  \u200b\u200b ·  This ·  therefore ·  desperately ·  Internet)*
- `key S_z`: =""> ·  Pathfinder · ="../../ ·  HOME · #endif · RARY · .chdir · \xa0\xa0  *(init:  Affero · 正 ·  \u200b\u200b ·  ...) ·  This)*
- `key R`: **\n\n · '>\n\n · ’\n\n · »\n\n ·  ¦\n\n · ¦\n\n ·  ‘ · isman  *(init: OLD · its · »\n\n · woke ·  Client)*
- `key R_z`: '>\n\n · :]\n\n · ’\n\n · ¦\n\n · »\n\n ·  ¦\n\n · **\n\n · //\n\n  *(init: OLD ·  Client · »\n\n · ICON · Client)*
- `query S`:  therefore ·  wonderful ·  HERE ·  thriving ·  recently ·  unfortunately ·  today · great  *(init:  dangerously ·  inevitable ·  disastrous ·  Giz ·  disaster)*
- `query S_z`: rchive ·  HERE · great · raising · serious · HERE · history · uary  *(init:  Fantastic · ざ · Archive ·  vra · FDA)*
- `query R`: ince · AY · isman · mere · inx · © ·  Dig · pez  *(init: :auto ·  pré · olf · acea ·  fiss)*
- `query R_z`: ince · AY ·  Dig ·  foss ·  ä · isman · -series ·  spiral  *(init: :auto ·  pré ·  fiss · acea · _STORAGE)*

**Top keys:**

- 's Happening⏎⏎The Biggest Stories Of The Week⟪ (⟫August 
-  E V E L O P M E N T⟪ +⟫ D E
- FRFI 211 October / November 2009⟪⏎⏎⟫Expelled
-  Aku no Soshiki Volume 1⏎⏎⟪Part⟫-Timing
- ⏎⏎Sisterhood of the World Bloggers Award⟪⏎⏎⟫I was
-  OR⏎⏎Center for Problem-Oriented Policing⟪⏎⏎⟫Powerd
-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
- 5020 Bergen⏎⏎proteome dynamics⟪ and⟫ control of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ationally at all. It is truly the⟦ most⟧  →  ” is the Most Ridic⟪ulous⟫ Thing  (0.69, h13)
-  Riedel (AP)⏎⏎New research⟦ is⟧  →  New Research⟪ Links⟫   (0.73, h13)
-  values, deep friendship and mutual respect.⏎⏎⏎⟦ ⟧  →  Ele⟪ven⟫ minutes  (0.91, h13)
- 7, 2020,⏎⏎Next Article⟦:⟧  →  Cite this article as:"⟪Communication⟫ and  (0.70, h13)
- ⏎Last checked : 21 Minutes ago⟦!⏎⏎⟧  →  Read⟪ The⟫ Fi  (0.32, h13)
-  of their Indiegogo project for⟦ "⟧  →  Crow⟪dfunding⟫ Project  (0.65, h13)

#### L9 kv6 c117 (head h12) — work 0.018, rate 0.506 | cos(k, init)=-0.04, cos(q, init)=0.11, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  onto · consult · -fed · zw ·  rural ·  sacrifice · -profit ·  Stard  *(init:  -*-\n · )'],\n · Ki · "}\n\n · })\n\n\n)*
- `key S_z`: atro · aku · romise · urge · uja · uced · uzzy · unto  *(init: Ki · kre · Rh · gc ·  ک)*
- `key R`: assen ·  Ans · ' · /part · vasion · aser · <strong · awah  *(init:  itself · [:- · race ·  themselves · мен)*
- `key R_z`: assen ·  Ans ·  VLC · vasion · ' ·  race · .complete · mek  *(init: [:- · everyone · мен · race · --------------------------------)*
- `query S`: })\n\n\n · ()))\n\n · '))\n\n\n · ))\r\n\r\n · ))\n\n\n · '))\n\n · })\r\n\r\n · )}\n\n  *(init: .The · -The · >The · :The · \tThe)*
- `query S_z`: \\[ · .@ · *@ · }@ · ."< · ."]\n · ).\n\n\n · ")(  *(init:  the · :The · .The · -The · \tThe)*
- `query R`: ounty · ()"\n · ()" ·  ...) · ?] · +] · square · oretical  *(init:  same ·  slightest · ses ·  above ·  opposite)*
- `query R_z`: ()" · ounty · ?] · _¦ · +] · +"] · \']")\n ·  ...)  *(init:  same ·  opposite ·  slightest ·  котор · ses)*

**Top keys:**

-  and farmed seafood, etc.⏎⏎haagand⟪sons⟫8Ha
-  567 624 719 852 102⟪3⟫?⏎⏎⏎⏎⏎⏎⏎
- )⏎  8. Hobo Brazil (Less⟪ Vocal⟫)⏎ 
-  A L L 2 0 1 ⟪4⟫ Each location
-  Three Jewels⏎⏎Key Concepts⏎Three marks of⟪ existence⟫⏎Sk
-  call the action/activity conundrum.⏎⏎⏎1.⟪ The⟫ fact or
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
-  Google, you'll find more options.⏎⏎share¦⟪im⟫prove this

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  5. Fails tohaag⟦and⟧  →   Local Catch: Haag and⟪ Sons⟫⏎⏎  (0.99, h13)
-  purpose", we can conclude ⏎      that⟦ N⟧  →   say the same for Nek⟪ro⟫ though  (0.81, h13)
-  with a new issue is called a “⟦pre⟧  →   on mutual ground.⏎⏎Preunder⟪standing⟫ –  (0.65, h13)
- Less Vocal)⏎  10. Shin⟦•⟧  →  5. Shin•Seish⟪un⟫ Son  (0.53, h13)
-  simply allow RDC connections locally.⏎⏎share⟦¦⟧  →  Thanks in advanced!!⏎⏎share¦⟪im⟫prove  (0.43, h13)
- megan said...⏎⏎i haven't seen⟦ indian⟧  →   2008⏎⏎Why Indian⟪ Idol⟫   (0.64, h13)

### L9 kv7

#### L9 kv7 c73 (head h14) — work 0.089, rate 0.489 | cos(k, init)=0.50, cos(q, init)=0.53, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  imprison ·  swirling ·  obsession ·  starvation ·  erotic ·  believable ·  murky ·  vampires  *(init:  rampant ·  murky ·  dangerous ·  ubiquitous ·  homeland)*
- `key S_z`:  starvation ·  imprison ·  ofstream ·  parody ·  rematch ·  erotic ·  Blowjob ·  reconnect  *(init:  imprison ·  rampant ·  polluted ·  obese ·  predator)*
- `key R`:  and · /L · /St · /con · /j ·  board ·  or · /res  *(init: /L · /social · /sp · /body ·  sociale)*
- `key R_z`:  and · /L · /con · /j · /en · /St · /z ·  En  *(init: /sp · /L · (fr · /l · /social)*
- `query S`:  arguably ·  freaking ·  abound ·  understandably ·  supposedly ·  hopefully ·  somehow ·  largely  *(init:  dangerously ·  rampant ·  supposedly ·  somehow ·  cleanly)*
- `query S_z`:  arguably ·  supposedly ·  abound ·  freaking ·  angst ·  understandably ·  decidedly ·  somehow  *(init:  dangerously ·  motel ·  glColor ·  underworld ·  cleanly)*
- `query R`:  fa · EL ·  band · onga ·  Render ·  ...)\n ·  EL · hus  *(init: avage · phys ·  social ·  ab ·  King)*
- `query R_z`:  fa · EL ·  EL ·  el ·  lawyers ·  Ches ·  ESP ·  Render  *(init: avage · tile · phys ·  King ·  ab)*

**Top keys:**

-  an engaging young couple, who happen to have intellectual⟪ disabilities⟫.⏎⏎Gab
-  the pitching staff to Frank and Jamie McCourt's⟪ divorce⟫. But
-  of “Schizophrenia”⏎⏎Excerpted from⟪ Nutrition⟫ and Mental
- , passing by the crowds of students soliciting new⟪ members⟫ into their
-  pleased to announce the launch of their Indieg⟪ogo⟫ project for
-  each section of the article. I definitely do think⟪ solar⟫ energy and
- . When Uranus strikes you know it! In⟪ astrology⟫ Uranus
- . Finally, it provides a number of measures your⟪ agency⟫ can take

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  -⏎Switch Lights⏎⏎The lights are on⟦⏎⏎⟧  →  3) - News -⏎Switch⟪ Lights⟫⏎⏎  (0.97, h14)
-  Professor, updated September 29, ⟦201⟧  →  ⟪Communication⟫ and  (0.92, h14)
- ies!⏎⏎⏎Saturday, November 8,⟦ ⟧  →  ⟪This⟫ blog  (0.88, h14)
- IRE) -- 12/26/⟦201⟧  →  ⟪Crow⟫dfunding  (0.86, h14)
-  to me?⏎⏎⏎⏎⏎⏎A and B are two⟦ taps⟧  →  ?⏎⏎⏎⏎⏎⏎A and B are two⟪ taps⟫ which  (0.95, h14)
-  lifetime chance of dying from accidental drowning (⟦1⟧  →  ⟪Written⟫ by  (0.48, h14)

#### L9 kv7 c106 (head h15) — work 0.023, rate 0.422 | cos(k, init)=0.51, cos(q, init)=0.69, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · —the · …the · (the ·  mainly ·  hefty · nThe ·  The  *(init:  the ·  The · The · \tThe · the)*
- `key S_z`: —a ·  a ·  \u200b\u200b · —the ·  是 ·  whose ·  the · nThe  *(init:  the · the ·  The · The · \tThe)*
- `key R`:  following ·  slightest ·  beginning · anch · thin · vey · ylon · por  *(init: edException ·  previously · annel · oret · ook)*
- `key R_z`: (et · roids · uron · _connect · uuid · ('/') · ffset · -cat  *(init:  previously · ARK · OH ·  perfectly ·  examined)*
- `query S`:  abound ·  squarely ·  vastly ·  downright ·  onslaught ·  radically ·  rampant ·  glamorous  *(init:  cleanly ·  abound ·  squarely ·  blatantly ·  mainstream)*
- `query S_z`:  bewild ·  unmistak ·  squarely ·  envis ·  thwart ·  abound ·  alors ·  fundament  *(init:  intertw ·  cleanly ·  fundament ·  corrobor ·  candid)*
- `query R`:  over · ceb ·  living ·  " · _checks ·  reliably ·  w ·    *(init:  over · , ·  almost · -over ·  `)*
- `query R_z`:  over · ceb ·  reliably · _checks ·  w ·  province ·  entirely ·  "  *(init:  over ·  almost · , · -over ·  waved)*

**Top keys:**

-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  have not come across a song that IS tied to⟪ the⟫ series and
-  sun sets behind a smokestack in Kansas City.⏎⏎⟪The⟫ sun sets
- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
-  causing widespread damages to enterprises. The truth is that⟪ the⟫ nature of
-  I came across a section where Huxley discusses⟪ the⟫ role and
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ies!⏎⏎⏎Saturday, November 8,⟦ ⟧  →  ⟪This⟫ blog  (0.88, h14)
-  cerevisiae. eLIFE.⟦ ⟧  →  ⟪•⟫ E  (0.77, h14)
- WIRE) -- 12/26⟦/⟧  →  ⟪Crow⟫dfunding  (0.88, h14)
-  Professor, updated September 29, ⟦201⟧  →  ⟪Communication⟫ and  (0.92, h14)
-  • Component/s: None⏎    •⟦ Labels⟧  →  ⟪Uploaded⟫ image  (0.71, h14)
-  (Redirected from Luna moth)⏎⟦Jump⟧  →  ⟪Act⟫ias  (0.73, h14)

#### L9 kv7 c123 (head h14) — work 0.021, rate 0.466 | cos(k, init)=0.41, cos(q, init)=0.57, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`:  malt · turtle ·  tub ·  protein · avra ·  Calories · ámara ·  Tamil  *(init: _HEADERS · 円 · _accel · ANTE · .COL)*
- `key S_z`: turtle · avra · _ring · urile · ={' · tax · Triple · tein  *(init: amics · .template · Ster · PELL ·  Raleigh)*
- `key R`: osten ·  illegally · eter · kul ·  '{ · /sn · /body · /sw  *(init: ER · dio ·  costing ·  outdoors ·  company)*
- `key R_z`:  illegally · zM ·  convict ·  '{ ·  Ahmed · Juan · osten ·  component  *(init: ER ·  costing ·  outdoors · ercial · dio)*
- `query S`: Fore · ,ch · Mex ·  на · _la ·  thy · Tax · =',  *(init:  showroom ·  NAFTA ·  premium ·  storefront ·  retail)*
- `query S_z`: =& · onald ·  на · Mex · "^ · =', · Fore · ,ch  *(init: _AES · odesk ·  privat · -Headers · .Term)*
- `query R`: went · ASTER · goto · /body · ocha · ibbon ·  fr ·  prey  *(init: ет ·  firma · oreal · UR · ICA)*
- `query R_z`: Fran · goto ·  fr · went ·  configs · ivement ·  ft · .cert  *(init: ет ·  firma · UR · Fr · ICA)*

**Top keys:**

-  Guillermo has been producing high quality products, mainly⟪ chairs⟫ and tables
-  when a DFSClient request a new block for a⟪ file⟫.⏎⏎     
- ostasis⏎⏎Each cell must keep millions of⟪ protein⟫ molecules properly
- ⏎⏎The cost of 15 kgs. of⟪ sugar⟫ is Rs
-  by home gardeners for their elegant, showy⟪ flowers⟫. Both
-  call. You notify the police.⏎⏎Your children’s⟪ bicycles⟫ are stolen
- 2 week history of chills and non-productive⟪ cough⟫. Attention
-  to allow Youtube and users to create customized television-style⟪ channels⟫ of their

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  been producing high quality products, mainly chairs⟦ and⟧  →   producing high quality products, mainly⟪ chairs⟫ and  (0.48, h15)
-  lily flowers consist of three petals and⟦ three⟧  →   lily flowers consist of three⟪ petals⟫ and  (0.71, h15)
-  60 litres, the ratio of milk⟦ and⟧  →  60 litres, the ratio of⟪ milk⟫ and  (0.89, h15)
-  major economic crimes (e.g., robbery⟦,⟧  →   economic crimes (e.g.,⟪ robbery⟫,  (0.57, h15)
-  hormone) Which are both necessary to release⟦ Healthy⟧  →   of FSH (Fol⟪lic⟫le  (0.28, h14)
-  They have about thirty 50-foot hook⟦-and⟧  →   have about thirty 50-foot⟪ hook⟫-and  (0.60, h15)

#### L9 kv7 c115 (head h15) — work 0.017, rate 0.515 | cos(k, init)=0.22, cos(q, init)=0.37, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`: _estimators · Certificates · Ascending · ASSWORD · UserDefaults · Weapon · _receiver · _DELAY  *(init:  Pokemon ·  Snapchat ·  famous ·  Vitamin ·  dreams)*
- `key S_z`: Certificates · Ascending · _intersection · .reverse · _estimators · .drawRect · _DELAY · .algorithm  *(init:  Hentai · Favorite ·  Pokemon · _birth · -cigaret)*
- `key R`:  or ·  and ·  but ·  when · [Z ·  ($( · aseline · ruta  *(init: conversion ·  famous ·  conversion · OMET ·  pict)*
- `key R_z`:  when ·  and ·  or · [Z ·  Storm · =o · _TC ·  but  *(init: conversion ·  famous · OMET ·  conversion ·  pict)*
- `query S`:  personality ·  literally ·  ability ·  believing ·  screaming ·  inability ·  strapped ·  attempting  *(init:  nicotine ·  dots ·  Snapchat ·  kissed ·  juice)*
- `query S_z`:  sweeping ·  Shepard ·  palms ·  personality · (one ·  heated ·  searcher ·  youths  *(init:  nicotine ·  barcode · pics · otine ·  porn)*
- `query R`:  inf ·  Later · ihanna · agi · corp · rying · _PACKAGE ·  co  *(init:  actually · asy · uce ·  depth · ced)*
- `query R_z`:  inf · _PACKAGE · rying · ihanna ·  Later · _pi ·  co · corp  *(init:  actually · asy · RYPT ·  Ricky · _UTF)*

**Top keys:**

- 2, then the quantity of water to be further⟪ added⟫ is:⏎⏎⏎⏎⏎⏎
-  too.⏎  4. Target account will be⟪ empty⟫ obviously,
- . . . . Earlier dictators needed highly qualified⟪ assistants⟫ even at
-  grow either horizontally, swelling into false bulbs that grow⟪ leaves⟫, or
-  case there is a shot at going up the rooftop⟪ yourself⟫, attempt
- , we often misinterpret it as accessing the after⟪life⟫. But
-  socially conscious, running a school for impoverished kids in⟪ India⟫.⏎⏎Martin
-  been discovered in neighboring galaxies. Observations of highly⟪ variable⟫ X-ray

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  swelling into false bulbs that grow leaves,⟦ or⟧  →  tes and their roots grow either⟪ horizontally⟫,  (0.72, h15)
-  thanks to modern methods of communication, it⟦ is⟧  →   dictators needed highly qualified assistants⟪ even⟫ at  (0.21, h15)
-  books you refuse to read?⏎I'll⟦ never⟧  →   any popular books you refuse to⟪ read⟫?⏎  (0.68, h14)
-  to view people's endorsements before I go⟦ back⟧  →   that I now tend to scroll⟪ down⟫ to  (0.50, h15)
-  just as much time getting drinks as she⟦ did⟧  →  !⏎⏎Hadley had a blast⟪ running⟫ around  (0.29, h15)
-  build 30 in Atlanta and only two⟦ in⟧  →   stores in St. Louis and⟪ Atlanta⟫.  (0.21, h15)

### L14 kv0

#### L14 kv0 c8 (head h0) — work 0.080, rate 0.508 | cos(k, init)=0.18, cos(q, init)=0.24, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  incorporation ·  illustrating ·  incorporating ·  adaptive ·  Adaptive ·  possesses ·  facilitated ·  facilitating  *(init:  downright ·  understandably ·  freaking ·  thankfully ·  startling)*
- `key S_z`: _instances · .instances · _ident ·  modifies ·  Discussions · covers ·  Adaptive ·  uncertainties  *(init:  commenting ·  Guidelines ·  Forbes ·  discredit ·  Dirk)*
- `key R`:  &# · \x08 ·  `` · &# · \\_ ·  \\$ · \\u · \\-  *(init: elic · strup · wart · orneys ·  blunt)*
- `key R_z`: \x08 ·  &# · \\_ · \\u · û ·  `` ·  \\$ ·  erectile  *(init: .sm · orneys · elic ·  blunt · &#)*
- `query S`:  freaking ·  abound ·  supposedly ·  purely ·  largely ·  badass ·  vastly ·  looming  *(init:  freaking ·  downright ·  understandably ·  Ironically ·  officially)*
- `query S_z`:  worldly ·  blindly ·  financially ·  purely ·  petty ·  painfully ·  magically ·  commod  *(init:  Footer ·  skeptic · mighty ·  Ironically ·  Illustrator)*
- `query R`:  \xad ·  […]\n\n ·  entr · .…\n\n ·  suck ·  Sanchez · permalink ·  Wise  *(init:  © · permalink ·  mailing · aldi ·  fortunately)*
- `query R_z`:  entr ·  \xad ·  […]\n\n ·  suck · .…\n\n ·  Wise ·  Sanchez · permalink  *(init:  © · permalink ·  mailing ·  wondering ·  fortunately)*

**Top keys:**

- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
-  be really useful).⏎⏎I come to talk about the⟪ passive⟫ generation of
-  I turn and run off in the direction of the⟪ news⟫ tower.⏎
-  of ⏎      time. The mentioning of the command⟪ sends⟫ shivers
- ⏎⏎⏎Highlight and copy the desired format.⏎⏎EID⟪ Johnson⟫ JR.
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  Menu ▼⏎⏎Crimes Against Tourists⏎⏎⟪Guide⟫ No.
-  inspiration⏎⏎One feature that I really wanted in a⟪ standing⟫ desk is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  have come to talk about how to earn⟦ cryptocurrencies⟧  →  I come to talk about the⟪ passive⟫ generation  (0.45, h0)
-  can get down to why eggs, and⟦ egg⟧  →  Written by Ingredient⏎⏎Egg⟪ Whites⟫ and  (0.50, h0)
-  important, especially for large families." Family⟦ dining⟧  →   choose a restaurant for family dining⟪ occasions⟫.  (0.62, h0)
-  of their profiles.⏎⏎I agree with Todd⟦ that⟧  →   profile, which has several dozen⟪ endorsements⟫.  (0.16, h0)
-  skills have been rapidly declining. As good⟦ as⟧  →  , but few realize that Andre⟪ Eth⟫ier  (0.77, h0)
- it expects what never was and never will⟦ be⟧  →  “If a nation expects to be⟪ ignorant⟫ and  (0.53, h0)

#### L14 kv0 c0 (head h0) — work 0.035, rate 0.434 | cos(k, init)=0.84, cos(q, init)=0.77, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  invalidated ·  progressives ·  supernatural ·  controversies ·  deficiencies ·  diagnostics ·  innovations ·  unconventional  *(init:  invalidated ·  innovations ·  deficiencies ·  DISCLAIMED ·  disruptions)*
- `key S_z`: .dependencies ·  POSIX ·  DISCLAIMED ·  invalidated ·  UNIVERS ·  progressives · PRECATED ·  residuals  *(init:  DISCLAIMED · ruptions ·  liabilities ·  invalidated ·  dissatisfaction)*
- `key R`: ized · ities · -minded · /non ·  minded · izing · ize · ity  *(init: ities · /non · ized · -looking · -minded)*
- `key R_z`: ized · -minded ·  minded · ities · /non · izing · cape · -looking  *(init: /non · ities · ized · -minded · -looking)*
- `query S`:  freaking ·  aforementioned ·  HUGE ·  whatsoever ·  amongst ·  aka ·  rampant ·  holistic  *(init:  democratic ·  hugely ·  whatsoever ·  freaking ·  purely)*
- `query S_z`: Regarding · specifier · .foundation · pgsql ·  Regarding · xee ·  construed ·  satisfies  *(init: pgsql ·  oslo ·  sean ·  democratic · .foundation)*
- `query R`:  regional · ouce ·  national ·  external ·  foreign ·  institutional ·  conventional ·  governmental  *(init:  quantitative · ouce ·  contemporary ·  european ·  modern)*
- `query R_z`:  regional ·  external ·  national · ouce ·  institutional ·  foreign ·  conventional ·  contemporary  *(init:  quantitative · ouce ·  contemporary ·  european ·  Daniels)*

**Top keys:**

-  CSP⏎⏎Jim Fisher (CSP Daily News /⟪ Convenience⟫ Stores)⏎⏎
- Add New Page Talk0⏎⏎⏎Transpersonal Psychology:⟪ Integral⟫ · Es
-  the symptoms, leaving the gaping wound untouched. A⟪ strategic⟫ initiative for
-  increase transparency, efficiency, and collaboration. We adopted⟪ strategic⟫ initiatives,
-  What I hadn't realized was that, because⟪ regular⟫ homes (
-  and trying to build a team that is meant for⟪ vintage⟫-era hockey
- , physical exam, and radiologic imaging. A⟪ formal⟫ work-up
-  impracticality and expense of better performing technologies.⟪ Sequential⟫ use of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  I was going to struggle to plug⟦ in⟧  →   realized was that, because⟪ regular⟫ homes  (0.65, h0)
- , conceptualization about the present, and⟦ especially⟧  →   an obsessive concern with past,⟪ conceptual⟫ization  (0.77, h0)
- . The bottom fell out of social games⟦,⟧  →  . The bottom fell out of⟪ social⟫ games  (0.24, h0)
- :⏎⏎⏎And from here Huxley discusses⟦ how⟧  →   here Huxley discusses how⟪ intentional⟫ and  (0.73, h0)
-  not always have Me." Nothing at all⟦ concerning⟧  →   the poor should always be through⟪ private⟫ charity  (0.64, h0)
- . Seattle's Public Stadium Authority actually is⟦ a⟧  →  Are Sports Leagues or Teams⟪ Public⟫ Entities  (0.45, h0)

#### L14 kv0 c123 (head h1) — work 0.025, rate 0.328 | cos(k, init)=-0.07, cos(q, init)=-0.40, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  freaking ·  helpless ·  capitalism ·  skeptical · “. ·  contradictory · !). ·  radically  *(init:  anomaly · Locations · ост · origin · Origin)*
- `key S_z`: !"); · >". · !, · erals · !. · !” · ”; · !"  *(init: .variant · iros · Locations · ост · _REFERER)*
- `key R`:  While · Each ·  The ·  For ·  If ·  When ·  whilst ·  Instead  *(init: long · al ·  undert · ь · ubi)*
- `key R_z`:  For ·  While ·  If ·  When · Each ·  The · Those ·  Although  *(init: testCase · і · ubi ·  undert · 进行)*
- `query S`:  freaking ·  supposedly ·  abound ·  downright ·  vastly ·  rampant ·  arguably ·  squarely  *(init: .B · """\r\n\r\n · (B · г · (T)*
- `query S_z`:  earthly ·  swinger ·  freaking ·  thereof ·  propio ·  supposedly ·  frivol ·  worldly  *(init: onth · Thanks · Cost · .V · thanks)*
- `query R`:  aluminum ·  labor ·  […]\n\n ·  jig · ibaba ·  flavors ·  Thur · ,...\n  *(init: ilee ·  cane · ate · mant · iker)*
- `query R_z`:  aluminum ·  labor ·  […]\n\n · ,...\n · ibaba ·  ”\n\n ·  jig · ighb  *(init: ilee ·  cane · /ec · ate · omite)*

**Top keys:**

-  evils that ⏎      lurk inside will be erased⟪.⟫ There lies
-  just treating the symptoms, leaving the gaping wound untouched⟪.⟫ A strategic
-  to dissemination of highly similar but nonidentical clones⟪.⏎⏎⟫Gupt
-  the writer didn't mention what were his moderated views⟪.⟫ I suppose
- water to reduce the impact they have on the environment⟪.⏎⏎⟫Before I
-  Huxley discusses the role and use of propaganda⟪.⟫ Specifically how
-  Canadians owe their “liberty” to the military⟪.⏎⏎⟫Since the
-  and the people of Haiti are capable of great things⟪.⟫ What they

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  5 6 18 Next⏎⟦"⟧  →  5 6 18 Next⟪⏎⟫"  (0.31, h0)
-  achieved through direct negotiations with its Arab neighbors⟦.⏎⏎⟧  →   deep friendship and mutual respect.⏎⏎⏎⟪ ⟫ •  (0.13, h1)
-  command sends shivers down their spines⟦.⟧  →   shivers down their spines⟪.⟫ They  (0.26, h1)
-  hear someone prying at your front door⟦.⟧  →   prying at your front door⟪.⟫ They  (0.28, h0)
-  expensive however less kept up with. Rec⟦ollect⟧  →   expensive however less kept up with⟪.⟫ Rec  (0.04, h1)
- _afe945920c_b (1⟦)⏎⏎⟧  →   activity and the chance to play⟪⏎⏎⟫566  (0.45, h1)

#### L14 kv0 c87 (head h0) — work 0.019, rate 0.448 | cos(k, init)=0.28, cos(q, init)=0.28, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`:  Clay ·  clay ·  maize ·  stutter ·  Juice ·  Dart ·  cache ·  stew  *(init:  obtain ·  amend ·  Obtain · ū · 003)*
- `key S_z`:  Clay ·  clay · cko · oste · ampoline · akte · ectomy · amar  *(init:  amend · 003 ·  obtain · -close · becue)*
- `key R`: -type · ‘s · ® · fish · ™ · -era · `s · olio  *(init: ings · rd · zens · 述 · able)*
- `key R_z`: -type · ouri · fish · ‘s · ® ·  (/ · iversary · .extern  *(init: 述 · ings ·  Waist · _dl ·  Plain)*
- `query S`: # · """\r\n\r\n · Th · St · -Th · [j ·  z ·  St  *(init: ');\n\n · ')\r\n\r\n · '))\n\n\n · ");\n\n\n ·  })\n\n\n)*
- `query S_z`: # · /z ·  utf · [j ·  z · ys · from · -Th  *(init: 549 · medium ·  {% · _voice · Thrown)*
- `query R`: \\" · {}_ · &gt · \\_ · than · \\u · .& · &quot  *(init: ogue · oha · .SM · (define · loff)*
- `query R_z`: \\" · {}_ · \\\\ · yper · egin · \\_ · umb · than  *(init: ogue · (define · _measure · .SM · hape)*

**Top keys:**

-  the gods and recorded in elaborate detail in the k⟪ama⟫ sutras
-  November 2009⏎⏎Expelled from its M⟪anta⟫ military base
- 's in pre-school, we decided to have a⟪ gymn⟫astics party
- , while Cypripedium, or lady’s⟪ slip⟫per orch
- .g. blocksMap, datanodeMap,⟪ leases⟫, needed
- , the cost of 17 kgs. of⟪ tea⟫ is Rs
-  amount of data(All subfolders) from one⟪ imap⟫ server to
-  of different activities like translation of new proteins, ch⟪aper⟫one-mediated

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the USA location's subnet & simply allow⟦ R⟧  →   port 3389 (R⟪DC⟫)  (0.88, h1)
-  tissue.⏎⏎Skull fracture⏎⏎A skull⟦ fracture⟧  →  ⏎⏎A contusion or concussion⟪ occurs⟫ when  (0.35, h0)
- ” by a long shot.⏎⏎2.⟦ O⟧  →   We Go! Rock Lee/O⟪ton⟫a  (0.44, h1)
-  that it can connect to the current source⟦ I⟧  →   as migrating emails from one I⟪map⟫ to  (0.46, h1)
-  there are some restrictions on the use of⟦ anti⟧  →   time.⏎⏎On average, anti⟪-inflammatory⟫ pain  (0.54, h0)
-  a gas to watch Hall tear up the⟦ O⟧  →   the Peyton Manning of the O⟪HL⟫ in  (0.72, h1)

### L14 kv1

#### L14 kv1 c38 (head h3) — work 0.099, rate 0.528 | cos(k, init)=0.51, cos(q, init)=0.46, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  blockbuster ·  décor ·  prm ·  Viktor ·  voyeur ·  GDPR ·  colourful ·  mold  *(init: """\n\n · """\r\n\r\n ·  ## ·  `% · %%\n)*
- `key S_z`:  décor · scalar ·  mold · Skeleton ·  outfile ·  absl ·  scaffold ·  violin  *(init: _FMT · Posted · .proj · Gov · _usr)*
- `key R`: \xa0 · \u200b\n\n · &# · \xa0\n ·  &# · \ufeff · â · \xa0\xa0  *(init:  \u200b\u200b · cape · rish · ’ · entities)*
- `key R_z`: \u200b\n\n · –– · \xa0 · \xa0\n · &# · \ufeff ·  \ufeff · â  *(init: entities · rish ·  \u200b\u200b ·  ($( · _-)*
- `query S`:  abound ·  freaking ·  downright ·  arguably ·  squarely ·  largely ·  supposedly ·  vastly  *(init:  freaking ·  squarely ·  badass ·  abound ·  folks)*
- `query S_z`:  irres ·  petty ·  abound ·  wohl ·  flurry ·  sideways ·  whim ·  clums  *(init:  caveat ·  debacle ·  whopping ·  guts ·  meanwhile)*
- `query R`: Â ·  &# ·  \xad ·  â · Ã · в · \x92 · â  *(init:  -- ·  &# · –– · &# ·  â)*
- `query R_z`: Â · Ã ·  â · â ·  \xad · в · \x92 ·  &#  *(init:  -- ·  &# · –– · &# · ``)*

**Top keys:**

-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
-  Problem of Crimes Against Tourists⏎⏎This guide addresses⟪ tourist⟫ crime,
-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al
- , 2013, with Disney Infinity and the⟪ train⟫ doesn't
-  roar⏎A few black feathers landed on top of⟪ Vent⟫us,
-  $34 billion worth of US goods, including.⟪ Forex⟫ statistics.
- ⏎⏎Information on the use of egg whites in cocktail⟪ recipes⟫⏎⏎Raw

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  I personally reject about 75% of⟦ people⟧  →   likely to endorse others. There⟪â⟫€™  (0.98, h3)
-  large families." Family dining has changed dram⟦ati⟧  →   parents frst by iden⟪-⟫ t  (0.34, h3)
-  options brokers make money⏎⏎Instant payments⏎⏎⟦High⟧  →   $10⏎Minimum option price⟪⏎⏎⟫How  (0.38, h3)
-  Bern, was an effort to determine the⟦ impact⟧  →   to continue to grow if we⟪ dont⟫ do  (0.55, h3)
-  police,” are not thinking rationally at⟦ all⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.82, h3)
- .⏎⏎How did the Dodgers defense get so⟦ bad⟧  →  What's wrong with the Dodgers⟪?⏎⏎⟫After  (0.66, h3)

#### L14 kv1 c87 (head h3) — work 0.065, rate 0.489 | cos(k, init)=0.92, cos(q, init)=0.62, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  ## · ## ·  $\\ · ‘s · #\\ · ： · ...] · '\r\n\r\n  *(init:  ## · ## · ： · '\r\n\r\n · ...])*
- `key S_z`:  ## · ('# · ## · @\\ ·  ∈ ·  ### · /: · :',  *(init: ، ·  ## ·  &# · ţi ·  şi)*
- `key R`: ️ · /= · /of · /OR · +- · /from · &, · **  *(init: ️ · /OR · /= · /from ·  \u200b\u200b)*
- `key R_z`: ât · ■ · -', · +- · /of · -) · 位 · /=  *(init: /OR · +- · ️ · /of · /=)*
- `query S`:  freaking ·  abound ·  kinda ·  basically ·  HUGE ·  understandably ·  mainly ·  blatantly  *(init:  abound ·  understandably ·  mainly ·  angst ·  thereof)*
- `query S_z`:  wohl ·  lol ·  ppl ·  colormap ·  très ·  plutôt ·  sebuah ·  muito  *(init:  seulement ·  \xad ·  neighbour ·  chaired ·  HERE)*
- `query R`: \\\\ ·  ___ ·  … · \u200b ·  â · ¦ ·  . ·  ;  *(init:  — ·  … ·  – · … ·  ...)*
- `query R_z`: \\\\ ·  … ·  ___ ·  ; ·  .. ·  . ·  --> ·  â  *(init:  — ·  – ·  -- ·  … · …)*

**Top keys:**

- ., localized vs. multistate clusters). Even⟪ <⟫100%
-  hunters are far more likely to endorse others. There⟪â⟫€™s
-  is what I call the action/activity conundrum⟪.⏎⏎⏎⟫1.
-  my view is a woman crying tears of blood.⏎⏎⟪「⟫ Why aren
- atari⏎⏎Would love a comment every so often⟪ <<⟫⏎⏎Sh
- . More importantly, understand that managing a data portfolio⟪–⟫muchlike
-  very long legs underneath.⏎⏎I chose a TV unit⟪ -⟫ the L
-  burrp, I mean thank you, Indian Idol⟪!⏎⏎⏎⟫megan

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  their profile with words like "expert"⟦ and⟧  →   likely to endorse others. There⟪â⟫€™  (0.83, h3)
- 1. The fact or process of doing⟦ something⟧  →   the action/activity conundrum⟪.⏎⏎⏎⟫1  (0.49, h3)
-  Eleven minutes after the proclamation of Israel's⟦ independence⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.63, h3)
-  a solid column in the center of the⟦ flower⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.80, h3)
-  and BackCasting are entirely different animals⟦.⟧  →  share¦improve this answer⟪⏎⟫Back  (0.38, h3)
-  run together. I think I mentioned this⟦ before⟧  →  -20 20:21⟪⏎⏎⟫     (0.23, h3)

#### L14 kv1 c125 (head h2) — work 0.041, rate 0.479 | cos(k, init)=0.02, cos(q, init)=-0.12, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  sorrow ·  solitude ·  siblings ·  rhythm ·  shadow ·  valley ·  ambient ·  rhythms  *(init:  Pad · Pad ·  pad · (val · .val)*
- `key S_z`:  descent ·  rains · sink ·  Rivers ·  rhythm ·  solitude ·  valley · Rain  *(init:  Pad · ypad · Pad · (rad ·  pad)*
- `key R`: 's · ’s ·  and · ley · on ·  from · -in · en  *(init: zzo · dings · ):\n\n ·  pas · )**)*
- `key R_z`: 's ·  and ·  from ·  with · on · ’s · ley · -in  *(init: ):\n\n · **\n\n ·  ?>\n\n ·  pas · zzo)*
- `query S`:  largely ·  overwhelmingly ·  arguably ·  primarily ·  predominantly ·  understandably ·  ostensibly ·  potentially  *(init: .Z · _int · (st · \tst · .st)*
- `query S_z`:  resulting ·  currencies ·  Americas ·  PARTICULAR ·  Indonesian ·  Argentina ·  journalistic ·  secara  *(init: .st · /st · .ct · \ttext · .tr)*
- `query R`:  the ·  $ ·  en ·  M ·  under ·  o ·  $( ·  a  *(init: s · umen · .c ·  "";\n\n · ate)*
- `query R_z`:  the ·  $ ·  M ·  under ·  o ·  en ·  A ·  more  *(init: s ·  "";\n\n · umen · .c · .uk)*

**Top keys:**

-  to each one of my points below courtesy of Ben⟪ Root⟫ from the
- -21, 2015 Portland, OR⏎⏎⟪Center⟫ for Problem
- istic attitude isn't surprising considering the society he was⟪ born⟫ and brought
-  Hall on wheels...⏎⏎It's almost as if Taylor⟪ Hall⟫ is to
-  reminder of the mess were in, and yet another⟪ wake⟫ up call
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
-  waiting to implode. Put those two into the sm⟪older⟫ing ca
-  employees. You could be interested in buying out a⟪ partner⟫. You

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  G.P. or an Accredited Pract⟦ising⟧  →   dietary advice nor to take the⟪ place⟫ of  (0.49, h2)
-  account has been tampered with and money⟦ is⟧  →  Your bank account has been tam⟪pered⟫ with  (0.11, h2)
-  alchohol, or Pauly ⏎⟦     ⟧  →   help file will be amm⟪ended⟫ so  (0.13, h2)
- , and the first big releases of of⟦ the⟧  →  , 2013)⏎⏎The⟪ summer⟫ is  (0.46, h2)
-  from which nothing, not even light,⟦ can⟧  →  ⏎⏎A black hole is a⟪ region⟫ of  (0.75, h2)
-  user interfaces. I've been using Youtube⟦ since⟧  →   hate it. Google is really⟪ amazing⟫ at  (0.16, h2)

#### L14 kv1 c15 (head h3) — work 0.031, rate 0.530 | cos(k, init)=0.41, cos(q, init)=0.39, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`:  carrot ·  wedding ·  experimenting ·  traveling ·  carrots ·  weddings ·  segment ·  camera  *(init:  truly ·  characters ·  character ·  creating ·  surrounding)*
- `key S_z`:  carrots ·  SAMPLE ·  carving · .Search ·  carrot ·  scrolls · .sample · .Car  *(init:  characters ·  travels ·  Characters ·  character ·  attending)*
- `key R`: ...\n\n ·  thing · ô · â · ...\n ·  […]\n\n · ,...\n\n ·  piece  *(init: ...\n\n ·  "... · ..."\n\n · ...\n\n\n · ...")*
- `key R_z`:  piece ·  excerpt · ties ·  […]\n\n · ô · igned ·  thing · one  *(init:  "... · —\n\n · ...\n\n ·  "~ · ..."\n\n)*
- `query S`:  understandably ·  folks ·  thereafter ·  anymore ·  experimenting ·  athleticism ·  stuff ·  everybody  *(init:  specifically ·  truly ·  unfortunately ·  thereafter ·  respectfully)*
- `query S_z`:  Weiner ·  afterward ·  erotica ·  repaint ·  Politico ·  carving ·  pavement ·  linewidth  *(init:  educators ·  SUCCESS ·  brethren ·  reside ·  resides)*
- `query R`: ...\n\n · ... · …\n\n · ...( · ....\n\n · … · ......\n\n · .…  *(init: … · ... · )... · ,…\n\n · ,…)*
- `query R_z`: ...\n\n · ...( · .… · ....\n\n · …\n\n · ......\n\n · … · ...  *(init: … · )... · ,…\n\n · ... ·  "...)*

**Top keys:**

-  to run back tests over. Those are entirely different⟪ animals⟫.⏎ 
-  below courtesy of Ben Root from the awesome Home Power⟪ magazine⟫. You
-  probably choose not to participate in talks planned for September⟪.This⟫ is the
-  the first of 30 co-authors on the⟪ study⟫ and a
-  attention that can be sustained effortlessly for hours on end⟪.[⟫1]
-  hinting at the joys of a Christmas to come⟪?⏎⏎⏎⟫Of course
- . And past is irrelevant anyway to define our present⟪ character⟫. I
-  to talk about how to earn cryptocurrencies, firewood⟪.⏎⏎⏎⟫2.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  in the knowledge that tomorrow may be entirely⟦ different⟧  →   joys of a Christmas to come⟪?⏎⏎⏎⟫Of  (0.83, h3)
-  and some develop underground stems called stol⟦ons⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.51, h3)
-  a decentralization of such volume through blockchain⟦ technology⟧  →   to earn cryptocurrencies, firewood⟪.⏎⏎⏎⟫2  (0.86, h3)
-  is her narrow-mindedness and overprotect⟦iveness⟧  →   and the young woman from developing⟪.⏎⏎⏎⟫One  (0.43, h3)
-  opinion took the sheen away from her⟦ work⟧  →   barbaric deviation of his philosophy⟪.⏎⏎⏎⟫an  (0.77, h3)
-  how propaganda was exploited with frightening effectiveness under⟦ Hitler⟧  →   is exploited in modern dictatorships⟪:⏎⏎⏎⟫And  (0.77, h3)

### L14 kv2

#### L14 kv2 c4 (head h5) — work 0.049, rate 0.515 | cos(k, init)=0.22, cos(q, init)=0.44, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`:  hardcoded ·  catchy ·  defective ·  faulty ·  vintage ·  crippling ·  flawless ·  basic  *(init:  Good · Good · High ·  good · high)*
- `key S_z`:  Default ·  basil ·  lowercase · .setDefault ·  frees ·  default · Fair ·  subclass  *(init: Good · .High ·  Good · _HIGH · high)*
- `key R`:  &# ·  `` · &# ·  â ·  \\$ ·  ``( · \x08 ·  ’  *(init: (er · most · ish · ness · -hearted)*
- `key R_z`:  &# ·  `` · ё ·  ($( ·  â ·  ’ ·  erectile ·  \\$  *(init: (er · -hearted · ish · most · ness)*
- `query S`:  freaking ·  rampant ·  downright ·  looming ·  abound ·  squarely ·  blatant ·  petty  *(init:  freaking ·  basically ·  downright ·  looming ·  mainly)*
- `query S_z`:  petty ·  fullest ·  murky ·  blindly ·  blatant ·  ripe ·  flurry ·  makeshift  *(init:  typical ·  Typical · permanent ·  primitive ·  persecuted)*
- `query R`:  suck · raft · ...\n · ++++++++ ·  […]\n\n · \\xa ·  outside ·  Farrell  *(init:  Old · EAR ·  Bad ·  gravity ·  Late)*
- `query R_z`:  suck · ...\n · ++++++++ · raft ·  outside ·  ...\n · \\xa · ,...\n  *(init:  Old · EAR ·  gravity ·  Bad ·  discrete)*

**Top keys:**

-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
- Find a Lawyer⏎⏎More Options⏎⏎Donald Sterling,⟪ Free⟫ Speech,
-  year’s Master of Man, hence the similar title⟪.sm⟫oke⏎⏎
-  the article. I definitely do think solar energy and⟪ tiny⟫ houses go
- 's what I know. Everyone is living together at⟪ Fraser⟫'s Ridge
-  cells including when and how proteins fold, assemble into⟪ complexes⟫, get

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  range continues to decline.⏎⏎Rafael⟦ Fur⟧  →   to decline.⏎⏎Rafael⟪ Fur⟫cal  (0.94, h4)
-  current (DC), stored in a high⟦ eff⟧  →  DC), stored in a high⟪ eff⟫eci  (0.92, h4)
- igne? Short answer: No, Av⟦ril⟧  →   mean Sidney Crosby is Avril⟪ Lav⟫igne  (0.58, h5)
-  “Environmental Studies.”⏎⏎Colonel Ross E⟦rm⟧  →   Studies.”⏎⏎Colonel Ross E⟪rm⟫el  (0.95, h4)
-  Arab support for a Middle East security pact⟦ fo⟧  →   for a Middle East security pact⟪ fo⟫resh  (0.96, h4)
-  made a huge move by participating in a⟦ fre⟧  →   huge move by participating in a⟪ fre⟫estyle  (0.68, h4)

#### L14 kv2 c51 (head h5) — work 0.024, rate 0.469 | cos(k, init)=0.43, cos(q, init)=0.24, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`: Perfect ·  Pure ·  partial ·  Mild ·  Perfect ·  mild ·  Partial · Pure  *(init: Pi ·  Te ·  Pil · T · Ot)*
- `key S_z`: Partial · .partial · ))== · ))+ · ,'% · Final · .Next ·  Lowest  *(init:  Pil ·  tu · Et · )] ·  Witt)*
- `key R`: most · ness · -hearted · (er · -minded · mente · ish · Enough  *(init:  fortunately ·  ultimately · onest ·  thou ·  if)*
- `key R_z`: most · -hearted · ness · -minded · (er · Enough · mente · jer  *(init:  fortunately ·  thou ·  ultimately · onest ·  unfortunately)*
- `query S`:  nobody ·  everybody · "". ·  everyone ·  psychology · 。（ ·  Everyone ·  psychologists  *(init: .”\n\n\n\n · <D · ]\r\n\r\n · Washington · /D)*
- `query S_z`: "". · .biz · 。（ · Ljava · pgsql · eprom · ])) ·  alguna  *(init: abeth · avad ·  outputPath · ervations · etic)*
- `query R`:  Small ·  Fine ·  Standard ·  Modern ·  Basic · Standard ·  Simple ·  bystand  *(init:  whereas ·  opposed ·  another ·  any ·  most)*
- `query R_z`:  Small ·  Fine ·  Standard · Standard ·  fortunately ·  Modern ·  Basic ·  vanilla  *(init:  whereas ·  opposed ·  unlike ·  most ·  plutôt)*

**Top keys:**

-  all countries can record the needed health-related metrics.⟪ Sadly⟫, this
- edit: I failed you, I’m sorry)⏎⟪Short⟫ note:
-  parent company decided to shut down Google+ entirely.⏎⏎⟪Overall⟫, the
-  York City and Boston are not growing.⏎⏎Q:⟪ Well⟫, there
-  what He's doing in the here and now."⟪ Essentially⟫, He
-  well as desserts," Tristano says. "⟪Overall⟫, the
-  company. Guillermo’s first found out that many⟪ smaller⟫ companies were
- us will take something different to you. Precis⟪ely⟫ what is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  in debt and investors thanked them (⟦well⟧  →   and investors thanked them (⟪well⟫,  (0.88, h4)
-  into overhyping him.⏎⏎(Ser⟦iously⟧  →  hyping him.⏎⏎(Ser⟪iously⟫,  (0.76, h4)
-  as pithy as Todd's,⟦ even⟧  →  ithy as Todd's,⟪ even⟫ though  (0.84, h4)
-  and Boston are not growing.⏎⏎Q:⟦ Well⟧  →   are not growing.⏎⏎Q:⟪ Well⟫,  (0.49, h4)
-  localized vs. multistate clusters).⟦ Even⟧  →  . multistate clusters).⟪ Even⟫ <  (0.24, h4)
-  attack feel sick or vomit. In⟦ general⟧  →   sick or vomit. In⟪ general⟫,  (0.57, h4)

#### L14 kv2 c34 (head h5) — work 0.022, rate 0.530 | cos(k, init)=0.81, cos(q, init)=0.50, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  tremendous ·  extremely ·  enormous ·  prominent ·  major ·  incredibly ·  massive ·  considerable  *(init:  comprehensive ·  minimum · prehensive ·  Comprehensive ·  maximum)*
- `key S_z`: minimal ·  minimal ·  minimum ·  Minimal · _simple ·  maximum · .Simple · -simple  *(init: _simple · .Simple · final · _HIGH · /latest)*
- `key R`:  enough · ebin · LY · mente · ily · HAS · loff ·  importantly  *(init:  enough · mente · emente · ebin · ening)*
- `key R_z`: ebin ·  enough · faction · HAS · urlencode ·  bestellen · emente · ensively  *(init:  enough · emente · ebin · mente ·  though)*
- `query S`:  abound ·  onslaught ·  blatantly ·  staunch ·  vastly ·  blatant ·  rampant ·  solidarity  *(init: ollar · tures · math · itures · WhiteSpace)*
- `query S_z`:  impunity ·  onslaught ·  Closure ·  arrogance ·  prevail ·  outcry ·  abound ·  pedals  *(init: WhiteSpace ·  Trades · rowser · ollar · ducers)*
- `query R`:  near ·  almost ·  roughly ·  more ·  practically ·  virtually ·  literally ·  deep  *(init:  largely ·  slowly ·  generally ·  eventually ·  greatly)*
- `query R_z`:  almost ·  more ·  practically ·  roughly ·  near ·  virtually ·  literally ·  much  *(init:  largely ·  generally ·  slowly ·  often ·  mostly)*

**Top keys:**

-  due to the abundant supply of cheap timber paired with⟪ relatively⟫ cheap labor
-  cluster and measuring namenode performance. There are⟪ quite⟫ a few
-  businesses that are generating reasonable returns and whose value is⟪ greater⟫ than that
- atari⏎⏎Would love a comment every so often⟪ <<⟫⏎⏎Sh
-  not an authentic expression of the beliefs and values the⟪ greater⟫ disruptive the
-  cycles at the moment, last was 34 days⟪ previous⟫ was 
-  on the wire, hands flat, arms out,⟪ small⟫ wigg
-  females should commit suicide by some grotesque means (⟪true⟫ to his

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to be utilized and that would make it⟦ significantly⟧  →   utilized and that would make it⟪ significantly⟫ simpler  (0.42, h5)
-  relationship based on common values and was characterized⟦ by⟧  →   relationship based on common values,⟪ deep⟫ friendship  (0.65, h5)
- -ended. The other vehicle leaves the scene⟦.⟧  →   to break into your house.⟪ Immediately⟫ you  (0.86, h5)
-  4 5 6 18⟦ Next⟧  →   5 6 18⟪ Next⟫⏎  (0.85, h5)
-  Shin•Seishun Sonomono⟦ (⟧  →   Wakatte Kurenai (⟪Less⟫ Vocal  (0.36, h5)
- ⏎You are very active Higher You are⟦ inactive⟧  →   Needs⏎You are very active⟪ Higher⟫ You  (0.49, h5)

#### L14 kv2 c96 (head h4) — work 0.018, rate 0.523 | cos(k, init)=0.26, cos(q, init)=0.15, cos(k, q)=+0.53

**Lens reads (trained; init in parentheses):**

- `key S`:  ship ·  device ·  vehicle ·  tagging ·  tag · -tag ·  devices ·  Device  *(init:  u ·  fl ·  ge · _cl ·  FL)*
- `key S_z`: ehicle · itag ·  ship · -tag · _events · aption · jets ·  tagging  *(init: Ã ·  ,' ·  thu ·  thi ·  &)*
- `key R`: edException · quired · 素 · ched · {: · nt · ued · ...</  *(init: ulle · pga · ottie · elas ·  herself)*
- `key R_z`: ched · 及 · 947 · ds · geries · sa · edException · .accept  *(init: ulle · ottie · ivery · pga · elas)*
- `query S`: rov · """\r\n\r\n · .SP · ijo · ificacion · Option · aga · 487  *(init: dd · '),\n · delta · .H · δ)*
- `query S_z`: rov · izacion · agent · acion · onde · coes · (vector · aga  *(init: field · .visibility · __ · .dd · ________)*
- `query R`: ua · em · eln ·  (/ ·  Banks ·  Armen ·  lands · emer  *(init: 1 ·  equal · 99 · ，则 ·  SUCH)*
- `query R_z`: ua ·  Banks · eln ·  (^ · em · 966 ·  Rabbit ·  Armen  *(init: 1 · 99 ·  SUCH ·  equal · ，则)*

**Top keys:**

-  major airport in Cap Haitian or the Art⟪ib⟫onite
- ; in response, His disciple Judas Isc⟪ari⟫ot had
- % profit in case of right prediction⏎Free demo⟪ account⟫⏎with
-  for your nominees.⏎So here goes!⏎⏎The Book⟪ Travel⟫ers Questions
-  progression of symptoms due to blockage of the sal⟪iv⟫ary duct
- ดูดวง วันเด⟪ือ⟫นป
-  a pathan suit that looked a little lepr⟪acha⟫unish
-  2015 Portland, OR⏎⏎Center for Problem⟪-O⟫riented

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  from Thomas Jefferson:⏎⏎“If a nation expects⟦ to⟧  →   Jefferson:⏎⏎“If a nation expects⟪ to⟫ be  (0.94, h4)
-  Saturniidae, subfamily Saturn⟦i⟧  →  era⏎Family: Saturni⟪ida⟫e  (0.18, h5)
- , insight may be garnered by an ex⟦eg⟧  →   may be garnered by an ex⟪eg⟫esis  (0.70, h4)
-  IP Address" –  Matt Jun ⟦4⟧  →  " –  Matt Jun ⟪4⟫ '  (0.64, h4)
-  FSH (Follicle-st⟦im⟧  →   (Follicle-st⟪im⟫ulating  (0.33, h5)
-  month, the units also recognize a local⟦ high⟧  →   the units also recognize a local⟪ high⟫ school  (0.49, h4)

### L14 kv3

#### L14 kv3 c101 (head h7) — work 0.111, rate 0.408 | cos(k, init)=0.72, cos(q, init)=0.73, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  psychedelic · Titan ·  Turbo ·  Plasma ·  Quran ·  Taxi ·  jihadists ·  plasma  *(init: Titan ·  psychedelic ·  titanium ·  jihadist ·  Turbo)*
- `key S_z`: .Azure ·  pylab · .BigInteger ·  ipc · Titan ·  gastric ·  CUDA ·  PyQt  *(init:  salope ·  torpedo ·  Milf ·  Trojan ·  Polyester)*
- `key R`:  &# ·  `` · \x08 · ?\n\n\n\n · sure ·   \n  \n ·  \\$ · /G  *(init: /OR · /oct · ® · htdocs · -era)*
- `key R_z`:  sendData ·  """\r\n · sure · SAT ·  MODIFY ·  LCS · Friendly · mentions  *(init: 수 · /oct · /G · ')== ·  """\r\n)*
- `query S`:  freaking ·  petty ·  rampant ·  downright ·  abound ·  badass ·  supposedly ·  eclectic  *(init:  freaking ·  badass ·  petty ·  rampant ·  looming)*
- `query S_z`:  petty ·  freaking ·  spinal ·  visceral ·  earthly ·  paternal ·  sans ·  beige  *(init:  Yellowstone ·  shemale ·  Rhino ·  semaphore ·  Shaman)*
- `query R`:  mult ·  multi ·  Mult ·  […]\n\n ·  bip ·  sem ·  fresh ·  ..."\n  *(init: ampus · \\_ · Rated ·  darn ·  ------------------------------------------------)*
- `query R_z`:  mult ·  multi ·  ..."\n ·  Mult ·  […]\n\n ·  sem ·  ...\n ·  ..."\n\n  *(init: \\_ · ampus ·  ..."\n · Rated ·  ..."\n\n)*

**Top keys:**

- . They ⏎      hope that one day, the⟪ QB⟫.EXE
-  you? Probably you were under the influence of a⟪ Uran⟫us transit
-  as pulsed-field gel electrophoresis (⟪PF⟫GE)
-  luna) is a lime-green, Nearctic⟪ Saturn⟫iid moth
-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This
-  are conducting our research primarily in b⟪udd⟫ing 
-  room.⏎When I put on the mask, the⟪ carbon⟫ coating wraps
-  the equation.⏎⏎That said, there are a few⟪ MAP⟫ migration tools

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 6,500). Nowhere does the⟦ National⟧  →   could lead to serious illness from⟪ salmon⟫ella  (0.22, h7)
- , " I feel it has NO PLACE⟦ in⟧  →   by other compilers, aside from⟪ QB⟫.  (0.34, h7)
- , Nearctic Saturniid moth in the⟦ family⟧  →  idoptera⏎Family:⟪ Saturn⟫i  (0.57, h7)
-  I'm the cofounder of a product⟦ called⟧  →   said, there are a few⟪ MAP⟫ migration  (0.57, h7)
-  letting him know that he had appeared on⟦ Ty⟧  →   a freestyle session with Ty⟪ Doll⟫a  (0.73, h7)
- yno nipples fat inverted for three times⟦ per⟧  →  4-5 cardio sessions per⟪ pint⟫ of  (0.86, h7)

#### L14 kv3 c72 (head h6) — work 0.037, rate 0.460 | cos(k, init)=0.24, cos(q, init)=0.41, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  swarm ·  onstage ·  workflow ·  blockbuster ·  warp ·  snapshots ·  layered ·  tags  *(init: 111 · elson · ín · 106 · 112)*
- `key S_z`:  (). · *. · –– · [class ·  translations ·  warp · ･ ·  signals  *(init: 106 ·  Sherman · icles · 104 ·  STM)*
- `key R`:  &# · `` · \text · \x08 · &# ·  ``( ·  `` ·  \\$  *(init: igure ·  Jungle · acci · аз · .unbind)*
- `key R_z`:  &# · \text · \x08 · `` ·  ``( ·  erectile ·  (...) · Both  *(init:  Jungle ·  Territory ·  Sharks · igure · аз)*
- `query S`:  abound ·  downright ·  vastly ·  desperately ·  looming ·  arguably ·  decidedly ·  outright  *(init:  petty ·  desperately ·  vastly ·  murky ·  ironically)*
- `query S_z`:  propre ·  conco ·  stif ·  onward ·  wreak ·  feas ·  juxtap ·  presup  *(init:  petty ·  stagnant ·  sever ·  envy ·  limbs)*
- `query R`: â ·  â · Â ·  ha · \u200b · -che ·  harbour ·  rev  *(init: (fs ·  FS ·  Sanders · imes · ilit)*
- `query R_z`: â ·  ha ·  â · Â ·  rev ·  harbour · -che ·  Maths  *(init: (fs · imes ·  FS · ilit ·  Sanders)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- 1 4 5 6 18 Next⟪⏎⟫"y
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- LAN IP Address" –  Matt Jun⟦ ⟧  →   Answers 9⏎⏎up vote⟪ ⟫2  (0.46, h7)
- . –  chrisaycock Jan⟦ ⟧  →    chrisaycock Jan⟪ ⟫15  (0.86, h7)
- isu Chuugaku — solarblade @⟦ ⟧  →  ugaku — solarblade @⟪ ⟫6  (0.27, h7)
-  Peacock, Esq. on April⟦ ⟧  →  , Esq. on April⟪ ⟫29  (0.60, h7)
-  four nits to pick:⏎⏎  ⟦1⟧  →   four nits to pick:⏎⏎⟪ ⟫   (0.35, h7)
- , 2019, last accessed July⟦ ⟧  →  2019, last accessed July⟪ ⟫7  (0.74, h7)

#### L14 kv3 c88 (head h6) — work 0.023, rate 0.485 | cos(k, init)=0.82, cos(q, init)=0.44, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`: """\n\n\n · ()))\n\n · """\r\n\r\n · '))\n\n\n · ')\r\n\r\n · '))\n\n · ])\r\n\r\n · ")\n\n\n  *(init: ')\r\n\r\n · ")\r\n\r\n · ")\n\n\n · ])\r\n\r\n · )\r\n\r\n\r\n)*
- `key S_z`: ()))\n\n · "))\r\n · '))\n\n\n · """\n\n\n · ']))\n\n ·  )),\n · """\n · ."\n\n\n  *(init: /'\n\n ·  Pro · Ex ·  '\n\n ·  }\n\n\n\n)*
- `key R`: otti · ive · â · û · ################################################################################\n · -type · ô · ape  *(init: -level · û · ô · otti ·  Visitor)*
- `key R_z`: otti · ive · uet · ################################################################################\n · ape · asper · ité ·  quarters  *(init: û · -level · ô ·  Visitor · apa)*
- `query S`:  freaking ·  understandably ·  supposedly ·  hugely ·  officially ·  worldly ·  unfortunately ·  ostensibly  *(init:  freaking ·  looming ·  understandably ·  quirky ·  arguably)*
- `query S_z`:  puberty ·  alphanumeric ·  earthly ·  sexual ·  worldly ·  unsuccessfully ·  oversized ·  eventual  *(init:  spoof ·  whistlebl ·  quirky ·  leaking ·  whistleblower)*
- `query R`:  crypt ·  Qu · asury ·  hunger ·  pol · qus · agens ·  ell  *(init:  Expanded ·  ir ·  Partial ·  disgr · beit)*
- `query R_z`:  Qu · asury · agens ·  crypt ·  pol ·  hunger · qus ·  incredibly  *(init:  Expanded ·  Partial ·  ir ·  disgr · beit)*

**Top keys:**

-  for more than a couple of days at a time⟪.⏎⏎⟫On average
-  to deal with a new issue is called a “⟪pre⟫understanding
-  your data. ⏎⏎We started this process in⟪ ⟫
-  is common throughout the world but infrequent in the⟪ U⟫.S.
-  front of the users."⏎⏎Martell Brothers Studios'⟪ Ind⟫iegogo
-  different animals.⏎  • First, think about your⟪ end⟫ goal,
- Calculate your Daily Intake Needs⏎⏎Use the DI⟪ calculator⟫ to work
-  and it helps that they've known each other for⟪ ⟫11 years

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  packet for a list of possible side-effects⟦ and⟧  →   leaflet which comes with the⟪ medicine⟫ packet  (0.22, h6)
-  would otherwise have no interest in joining the⟦ military⟧  →   have no interest in joining the⟪ military⟫,  (0.64, h6)
-  young woman from developing.⏎⏎⏎One of the⟦ film⟧  →   from developing.⏎⏎⏎One of the⟪ film⟫’s  (0.33, h6)
- us is definitely an unexpected change in your⟦ job⟧  →   definitely an unexpected change in your⟪ job⟫,  (0.91, h6)
- ian people, not its government or our⟦ government⟧  →  , not its government or our⟪ government⟫.  (0.78, h6)
-  another good sign? When someone peppers their⟦ profile⟧  →   sign? When someone peppers their⟪ profile⟫ with  (0.34, h6)

#### L14 kv3 c11 (head h7) — work 0.018, rate 0.501 | cos(k, init)=0.12, cos(q, init)=0.36, cos(k, q)=-0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  situation ·  changes ·  success ·  experience ·  existing ·  present ·  things ·  experiences  *(init: 100 · 75 · 101 · 76 · 80)*
- `key S_z`:  changes ·  situation ·  present ·  success ·  experience · \tcontinue ·  differences ·  situations  *(init: amines · .Assign · _queries · -nine · 100)*
- `key R`: iveness · fully · ake · nels · /generated · ively · lessly · lessness  *(init: th · graf · ную · est ·  static)*
- `key R_z`: iveness · /generated · nels · ively · fully · posts · lessness · ake  *(init: th · graf · ную ·  Static ·  static)*
- `query S`: """\r\n\r\n · """\n\n · ')\r\n\r\n · ()))\n\n · """\n · ")\r\n\r\n · ."""\n · """\n\n\n  *(init: """\r\n\r\n · """\n\n · """\n\n\n · ()))\n\n · ')\r\n\r\n)*
- `query S_z`: ories · USE · OUNT · """\n · vin · import · ."""\n · ENE  *(init: ason · ge · rece · review · WR)*
- `query R`: Ã · aseline · uchi · .chapter · pek · nown · lichkeit · Pressure  *(init: 100 ·  persona · 50 · 200 · ansa)*
- `query R_z`: aseline · _similarity · Resistance ·  Passing · GeV · Pressure · \tassert · Thickness  *(init: 100 · 50 · 200 · 500 · 70)*

**Top keys:**

- 000 to take military training course⏎⏎With the enthusiastic⟪ support⟫ of the
-  Colombian President Uribe, allowing US Southern Command the⟪ use⟫ of seven
-  "Aufstand". These two guys have exceptional individual⟪ success⟫ which leads
- Salivary Stones⏎⏎Salivary stones are⟪ present⟫ in about
- era epidemic; and 2) through long term⟪ help⟫ focused on
-  the total elapsed time taken by FSNamesystem.get⟪Additional⟫Block()
-  the reader or listener. These associations increase the effective⟪ impact⟫ of your
-  we are still talking about it in terms of ‘⟪potential⟫’, like

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .⏎⏎All posts will be moved to my⟦ tumblr⟧  →   posts will be moved to my⟪ tumblr⟫ page  (0.84, h6)
-  of those posts that you will find flooding⟦ the⟧  →   we seen those things on the⟪ Internet⟫.  (0.51, h7)
- yno nipples fat inverted for three times⟦ per⟧  →  4-5 cardio sessions per⟪ pint⟫ of  (0.86, h7)
- .⏎"i'm near death already"⟦ i⟧  →   nice knowing you guys" i⟪ cough⟫ before  (0.45, h7)
-  are entirely different animals. –  Shel⟦agh⟧  →   –  chrisaycock⟪ Jan⟫   (0.97, h7)
- , we saw medium to large scale disruption⟦ to⟧  →   headlines and causing widespread damages to⟪ enterprises⟫.  (0.61, h7)

### L14 kv4

#### L14 kv4 c86 (head h9) — work 0.037, rate 0.533 | cos(k, init)=0.29, cos(q, init)=0.50, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`:  hefty ·  herd ·  sheer ·  hype ·  heavy ·  heel ·  rampant ·  heav  *(init:  myList ·  Her ·  Sheffield ·  shear · Her)*
- `key S_z`:  heav ·  herd ·  heuristic ·  shear ·  exempt ·  heel ·  Sheila ·  Heal  *(init:  myList ·  Herz ·  Hebrew ·  MyClass ·  heuristic)*
- `key R`:  &# ·  \\$ ·  `` ·  â ·  ($( · &# · \\_ ·  ``(  *(init: imat · ingleton · ETHER ·  simples · few)*
- `key R_z`:  &# ·  ($( ·  \\$ ·  â ·  `` · â · \\_ ·  ``(  *(init: imat · ETHER · ingleton ·  simples · .hours)*
- `query S`:  freaking ·  purely ·  rampant ·  abound ·  looming ·  downright ·  supposedly ·  mainly  *(init:  freaking ·  weird ·  famous ·  eclectic ·  mundane)*
- `query S_z`:  our ·  sole ·  alleged ·  purely ·  mere ·  sheer ·  freaking ·  petty  *(init:  Grim ·  Famous ·  famous ·  superst ·  amateur)*
- `query R`:  ..."\n · ntity ·  […]\n\n · consts · ustral ·  thro · gie ·  [...]\n\n  *(init:  few · few ·  Past · hyp · .it)*
- `query R_z`:  ..."\n · ntity · consts ·  […]\n\n · ustral ·  Dek · codigo · gie  *(init:  few ·  Haus · /static · hyp · .it)*

**Top keys:**

-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  done.⏎⏎⏎If we equate teaching and learning in⟪ HE⟫ to a
-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
- . Finally, it provides a number of measures your⟪ agency⟫ can take
-  I turn and run off in the direction of the⟪ news⟫ tower.⏎
- This is the start of the US-China trade war⟪ Us⟫ china trade
-  the article. I definitely do think solar energy and⟪ tiny⟫ houses go
-  keep your audience’s interest in mind, practice “⟪other⟫-oriented”

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  appeal to parents frst by iden⟦-⟧  →   parents frst by iden⟪-⟫ t  (0.96, h9)
-  share predicts higher levels of product innova⟦-⟧  →   higher levels of product innova⟪-⟫ t  (0.97, h9)
-  U. S. needs China more than⟦ vice⟧  →   S. needs China more than⟪ vice⟫ versa  (0.75, h9)
-  manner.⏎    Just like Clomid;⟦ So⟧  →      Just like Clomid;⟪ So⟫ya  (0.53, h9)
-  next door that keeps you up into the⟦ wee⟧  →   that keeps you up into the⟪ wee⟫ hours  (0.88, h9)
-  helps that they've known each other for⟦ ⟧  →   they've known each other for⟪ ⟫11  (0.95, h9)

#### L14 kv4 c44 (head h8) — work 0.025, rate 0.415 | cos(k, init)=0.72, cos(q, init)=0.61, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  psychiatric ·  psychedelic ·  Plasma ·  volcanic ·  Colombian ·  Electro ·  Blockchain ·  blockchain  *(init:  Colombian · Georgia ·  Cognitive ·  Colombia ·  Polynomial)*
- `key S_z`:  volcanic ·  Colombian ·  Plastic ·  Colonial ·  psychiatric ·  Criminal ·  Presidential ·  Plasma  *(init:  Colombian ·  Cognitive ·  MATLAB ·  Colombia ·  Colleg)*
- `key R`: -only · -level · isation · iteit ·  vars · ization · ized · mens  *(init: -level · ische · ola · -induced · idade)*
- `key R_z`: iteit · -only · isation · -level · mens · ization · ized ·  vars  *(init: -level ·  grandma · ola · iteit · ische)*
- `query S`:  freaking ·  HUGE ·  badass ·  kinda ·  aka ·  hopefully ·  huge ·  scary  *(init:  freaking ·  hopefully ·  badass ·  somehow ·  supposedly)*
- `query S_z`:  aka ·  shemale ·  HUGE ·  freaking ·  Reggie ·  shady ·  pathetic ·  geen  *(init:  whistleblower ·  drummer ·  comedian ·  underrated ·  holog)*
- `query R`:  female · ()} ·  National · ouce ·  earnest · ueil ·  fresh · TypeInfo  *(init:  the ·  another ·  these ·  Mrs ·  Mr)*
- `query R_z`:  National · ()} · Indeed · TypeInfo ·  earnest ·  female · ++++++++ · ouce  *(init:  the · puts ·  another ·  Mrs ·  these)*

**Top keys:**

- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
-  social consequences. CHAPTER 20 EMOTION 529⟪ Binary⟫ options 
- ⏎⏎I'm not sure what you mean by '⟪PHP⟫ Email Migration
-  four skills that Todd's connections endorsed him for are⟪ blogging⟫, social
- is) mans the piano and directs the singers.⟪ Martin⟫ (Alex
-  widens.⏎Words appear on the screen.⏎⏎‘⟪Combat⟫ant No
-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This
-  a compelling show⏎⏎Let me quickly tell you why⟪ Indian⟫ Idol is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  not-so-recent) lawsuit against the⟦ Seattle⟧  →  -recent) lawsuit against the⟪ Seattle⟫ Seahawks  (0.62, h8)
- . The bottom fell out of social games⟦,⟧  →  , racing games, mobile,⟪ social⟫,  (0.24, h8)
- U HE ROCKS DA SOCKS!!!⏎⏎⟦But⟧  →  Let me quickly tell you why⟪ Indian⟫ Idol  (0.21, h8)
-  Ross Ermel, a commander of⟦ the⟧  →   of the Saskatchewan government, the⟪ Canadian⟫ military  (0.16, h8)
-  But it's clear from the conversation with⟦ Nic⟧  →  's clear from the conversation with⟪ Nic⟫odem  (0.95, h9)
-  and loss of trust of its data.⟦ Crypt⟧  →   of trust of its data.⟪ Crypt⟫ocurrency  (0.87, h9)

#### L14 kv4 c109 (head h9) — work 0.015, rate 0.532 | cos(k, init)=0.49, cos(q, init)=0.16, cos(k, q)=+0.39

**Lens reads (trained; init in parentheses):**

- `key S`: their · Her ·  her · she ·  some · Their ·  Her · His  *(init: She · she ·  She · Her · "She)*
- `key S_z`: his · their · Her · him · aits · Their · hear · her  *(init: she · “She · She · "She · thes)*
- `key R`: thing · ht ·  way · xious · lessly · ffect · ffects · owing  *(init:  tent · quiv ·  youngest ·  earliest · Portrait)*
- `key R_z`: thing · xious · ht ·  way · owing · echo ·  distinctly · ToMany  *(init: Portrait · prototype · .gif · anim · tright)*
- `query S`:  abound ·  wholly ·  sheer ·  onslaught ·  vastly ·  largely ·  beware ·  prevail  *(init:  embryo ·  Kerala ·  diary · Ek ·  sinh)*
- `query S_z`:  verge ·  ours ·  eve ·  sands ·  behave ·  nozzle ·  eius ·  youre  *(init: rait ·  Eva ·  embryo ·  Estonia ·  embryos)*
- `query R`:  over ·  just ·  juste ·  literally ·  precisely ·  at · esan · -même  *(init:  subt · 《 ·  tent ·  subclass ·  earliest)*
- `query R_z`:  over ·  just ·  juste ·  precisely ·  literally ·  at ·  entirely ·  tent  *(init:  subt ·  Kur ·  contour · basic ·  maps)*

**Top keys:**

-  in cocktail recipes⏎⏎Raw eggs are all the rage⟪ these⟫ days if
-  the United States, although the information provided here will⟪ no⟫ doubt benefit
-  a replacement for instruments that reside in an aging and⟪ some⟫
-  or wet and cool fungi growing intermission.⏎⏎Once⟪ a⟫ year,
- ⏎⏎Making a living off of fishing seems to be⟪ an⟫ occupation of
- 't hear it above the music, but his body⟪ he⟫aved ever
-  it was a long time coming -- his racism was⟪ an⟫ open secret
-  the stone and swelling of the gland. This occurs⟪ most⟫ commonly after

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  but such intemperate opinion took the⟦ she⟧  →   intemperate opinion took the⟪ she⟫en  (0.86, h9)
-  it above the music, but his body⟦ he⟧  →   the music, but his body⟪ he⟫aved  (0.97, h9)
-  States, although the information provided here will⟦ no⟧  →   although the information provided here will⟪ no⟫ doubt  (0.75, h9)
-  and it's sorrow. The choices are⟦ all⟧  →  's sorrow. The choices are⟪ all⟫ yours  (0.83, h9)
-  sound applicable at all. The market cares⟦ very⟧  →   at all. The market cares⟪ very⟫ little  (0.91, h9)
- )⏎⏎1. Go! Go! Here⟦ We⟧  →  . Go! Go! Here⟪ We⟫ Go  (0.40, h9)

#### L14 kv4 c18 (head h9) — work 0.015, rate 0.450 | cos(k, init)=0.40, cos(q, init)=0.45, cos(k, q)=+0.63

**Lens reads (trained; init in parentheses):**

- `key S`:  Organizations · Contract ·  Transformation ·  Operations ·  Activation ·  Connect · .AC ·  Transform  *(init: """\r\n\r\n · '''\r\n · Sub · """\r\n · ."""\n)*
- `key S_z`: ,...\n · .Allow · .Boolean · _Address · .Select · Offers · .Mark · .Address  *(init: /Sub ·  HY · acos · _PA · ().__)*
- `key R`:  indispensable ·  ≥ ·  Yourself ·  #: ·  surprising ·  · ·  × ·  ≤  *(init:  yourselves · ]** · ida ·  fiat ·  permalink)*
- `key R_z`:  ≥ ·  ≤ ·  indispensable ·  surprising ·  durable · érique ·  ✓ ·  #:  *(init: ]\\ · ']},\n ·  réal · _or · ]})*
- `query S`:  Remark ·  Aston · Remark ·  « · ‑ ·  Mét ·  Stella · Discover  *(init:  Unified ·  Ast ·  Corona ·  Pry ·  Cobra)*
- `query S_z`: Remark · BLACK ·  Stre ·  Aston ·  Remark · Playable ·  « ·  Origin  *(init: \tsuper ·  Cobra ·  soph · .getActive ·  Pry)*
- `query R`:  ≥ ·  Latest · oron ·  anywhere ·  Yourself ·  yourself · ...</ · XX  *(init: ashes ·  our ·  fiat ·  ourselves ·  yourselves)*
- `query R_z`:  anywhere ·  ≥ ·  Latest ·  Yourself ·  yourself · XX · lland · oron  *(init:  fiat ·  amid · ashes · ynamics ·  ourselves)*

**Top keys:**

-  1068 1038 JavaTM 2⟪ The⟫ Complete Reference
- ase of global FSNamesystem lock⏎⏎⏎⏎    •⟪ Type⟫: Bug
-  this article as:"Communication and Individual Perception," in⟪ The⟫ Business Professor
-  Download⏎Last checked : 21 Minutes ago!⏎⏎⟪The⟫ Fiery
- ⏎⏎12,202pages on⏎this wiki⏎⟪Add⟫ New Page
-  2013) - News -⏎Switch Lights⏎⏎⟪The⟫ lights are
- Escherichia coli Cluster Evaluation⏎⏎Cite⟪ This⟫ Article⏎⏎⏎
- pages on⏎this wiki⏎Add New Page⏎⟪Add⟫ New Page

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  soy balance me out?⏎no reactions⏎⏎⟦comments⟧  →   me out?⏎no reactions⏎⏎⟪comments⟫ (  (0.91, h8)
-  — solarblade @ 6:12⟦ am⟧  →  blade @ 6:12⟪ am⟫⏎⏎⏎  (0.94, h9)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  , TX -- (SBW⟪IRE⟫)  (0.96, h9)
-  of his philosophy.⏎⏎⏎anilkurup⟦ said⟧  →   philosophy.⏎⏎⏎anilkurup⟪ said⟫...⏎⏎  (0.96, h9)
-  thank you, Indian Idol!⏎⏎⏎megan⟦ said⟧  →  , Indian Idol!⏎⏎⏎megan⟪ said⟫...⏎⏎  (0.97, h9)
-  from Thomas Jefferson:⏎⏎“If a nation expects⟦ to⟧  →   Jefferson:⏎⏎“If a nation expects⟪ to⟫ be  (0.99, h9)

### L14 kv5

#### L14 kv5 c120 (head h11) — work 0.049, rate 0.489 | cos(k, init)=0.08, cos(q, init)=-0.04, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`:  bumper ·  swarm ·  soup ·  Bam ·  blob ·  blockbuster ·  stew ·  Doug  *(init:  abound ·  wildly ·  unfortunately ·  vastly ·  somehow)*
- `key S_z`:  Bam ·  soup ·  Doug ·  vest · soup ·  decode ·  Sweep ·  dome  *(init:  illustrator ·  Illustrator ·  dramatically ·  believable ·  exciting)*
- `key R`:  &# · &# · `` · \u200b\n\n ·  \\$ ·  ``( ·  `` · \\_  *(init:  `{ · nard ·  inaccur · mtree · /engine)*
- `key R_z`:  &# · –– · ё · &# · \u200b\n\n · â · `` ·  erectile  *(init:  inaccur · nard ·  `{ · mtree · /setup)*
- `query S`:  freaking ·  supposedly ·  hopefully ·  downright ·  understandably ·  mainly ·  looming ·  basically  *(init:  brilliantly ·  brilliant ·  downright ·  wildly ·  outright)*
- `query S_z`:  petty ·  freaking ·  supposedly ·  versa ·  smelling ·  pew ·  ironically ·  rightful  *(init:  Seen ·  brilliantly ·  NIGHT ·  Tomorrow ·  prototype)*
- `query R`:  […]\n\n · Ã ·  ...\n\n · ++++++++ · ...\n ·  &# ·  ...\n · &#  *(init:  Blender · imit · mont · ical ·  Olympus)*
- `query R_z`: ++++++++ · Ã ·  […]\n\n ·  ...\n\n ·  ...\n · ...\n · &# · \\xa  *(init:  Blender · mont · imit ·  commercially · ical)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
-  Most Ridiculous Thing I’ve Heard⟪⏎⏎⟫You hear
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
-  and we both had a vision to change the world⟪.⟫ Then we
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Of The Week (August 3,⟦ ⟧  →   (August 3, ⟪201⟫3  (0.85, h11)
- ⏎    • Fix Version/s: ⟦0⟧  →   2. HADOOP⟪-⟫126  (0.87, h10)
- lessness–we are doomed. It’s⟦ Ch⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.40, h10)
-  couple of attacks which made headlines in ⟦201⟧  →   De-brief of Year ⟪201⟫8  (0.62, h11)
- , and put it right in front of⟦ the⟧  →   pulls in hundreds of videos for⟪ vets⟫,  (0.39, h11)
- ally collapsed compact objects as a possible ast⟦roph⟧  →   6, 2011⟪⏎⏎⟫Black  (0.46, h10)

#### L14 kv5 c60 (head h11) — work 0.048, rate 0.425 | cos(k, init)=0.88, cos(q, init)=0.61, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  Gl ·  suk ·  ak ·  vr · dbl · Gl ·  Suk ·  dp  *(init:  ak · Gl ·  Gl · dbl ·  suk)*
- `key S_z`: .Br ·  suk · ogl ·  Gl · (gl · dbl · /gl ·  gj  *(init: /gl · ogl ·  suk ·  Gl · Gl)*
- `key R`: ves · ulators · ulations · oki · 'l · ri · per · ders  *(init:  neither · ann ·  someone · ict · aped)*
- `key R_z`: PIC · ves · ulations · ulators ·  Gio · oki · Pow · 'l  *(init: getText · loading ·  BOARD · indle · ict)*
- `query S`:  kinda ·  abound ·  freaking ·  prevail ·  vehement ·  prowess ·  looming ·  blatant  *(init:  freaking ·  kinda ·  badass ·  looming ·  abound)*
- `query S_z`:  vive ·  Vive ·  vero ·  pouvoir ·  vra ·  sui ·  acqu ·  beige  *(init:  volcanic ·  vero ·  beige ·  visceral ·  covenant)*
- `query R`:  suck ·  conc ·  tend ·  kick · ).( ·  non ·  diz ·  tends  *(init: ++++++++ ·  worth ·  compreh ·  Asked ·  breat)*
- `query R_z`:  conc ·  tend ·  suck · ).( ·  kick · avi · udu ·  non  *(init: ++++++++ ·  worth ·  compreh ·  sei ·  ®)*

**Top keys:**

-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
-  belch (at 3:12 in this⟪ vid⟫). You
-  enough.⏎⏎⏎Is e-learning caught in the glare and⟪ sway⟫ of simply
- . Wampler, PhD⏎In Creole⟪ kap⟫ab 
-  there a website to advise you when best to take⟪ si⟫ and what
-  of visitors in return for attracting your attention vaguely (⟪ok⟫, if
- ⏎⏎Winter in Mumbai is something to celebrate. To⟪ sav⟫our and
-  drinking fountain in there too (that's why her⟪ tut⟫u's

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  eyed and reminiscent, I burrp,⟦ I⟧  →  ary eyed and reminiscent, I⟪ bur⟫rp  (0.53, h11)
-  rain. In case there is a shot⟦ at⟧  →   effortlessly done without any snow and⟪ down⟫pour  (0.26, h11)
-  if you are pregnant or breast-feeding⟦,⟧  →   see how you get on with⟪ par⟫acet  (0.29, h11)
-  sysadmins about a VPN connection.⏎⏎share⟦¦⟧  →  Thanks in advanced!!⏎⏎share¦⟪im⟫prove  (0.59, h11)
-  the case of the Sanskrit, the⟦ first⟧  →   of the Tibetan, the first⟪ syll⟫able  (0.66, h11)
-  more sophisticated for kids, and certainly restaurants⟦ are⟧  →   appeal to parents frst by⟪ id⟫en  (0.32, h11)

#### L14 kv5 c127 (head h11) — work 0.032, rate 0.490 | cos(k, init)=-0.03, cos(q, init)=0.24, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`:  pervasive ·  amidst ·  elucid ·  infused ·  evoke ·  impending ·  perv ·  intrinsic  *(init: ₁ · ñ · ¹ ·  Gn · è)*
- `key S_z`:  excl ·  incl ·  abl ·  supra ·  imb · incl ·  pra ·  nella  *(init: 十 · ↓ · ₁ · ¹ · أ)*
- `key R`:  `` ·  &# ·  ``( · ...\n\n\n ·  particular · quired ·  entirety · AMED  *(init: rices ·  grad · iven · anter ·  capitals)*
- `key R_z`:  `` ·  particular · AMED · quired ·  ``( · plied · )set ·  Useful  *(init: rices ·  med ·  grad · iven · ments)*
- `query S`:  abound ·  supposedly ·  freaking ·  arguably ·  largely ·  squarely ·  rampant ·  vastly  *(init:  hopefully ·  somehow ·  thereof ·  thereby ·  abound)*
- `query S_z`:  supposedly ·  upbringing ·  wohl ·  filthy ·  abound ·  outpost ·  allegedly ·  painfully  *(init:  pero ·  postings ·  Buckley ·  pnl ·  proposing)*
- `query R`:  Buddy ·  irre ·  ostensibly · inaire ·  unwitting · oure · ício · .MODE  *(init:  ”\n\n · \text ·  Blanc · ()} ·  wh)*
- `query R_z`:  Buddy ·  irre · inaire ·  ostensibly · oure ·  unwitting · iku ·  […]\n\n  *(init: \text ·  ”\n\n ·  Blanc · ()} ·  wh)*

**Top keys:**

- Minimum deposit⏎only $10⏎Minimum option price⟪⏎⏎⟫How does
- 2 0 1 4 Each location features⟪ a⟫ schedule and
-  the Uranus transit.⏎⏎Some common manifestations of ⟪ด⟫ูด
-  the headquarters.⏎⏎At the headquarters, I change into⟪ the⟫ combatant
-  like many local governments, is in the midst of⟪ a⟫ data re
-  enter a legal issue and/or a location⏎⏎Find⟪ a⟫ Lawyer⏎⏎
-  limited accuracy and resolving power of conventional methods such as⟪ pul⟫sed-field
- ADOOP-1269⏎⏎DFS Scalability:⟪ nam⟫enode

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ing next door that keeps you up into⟦ the⟧  →   door that keeps you up into⟪ the⟫ wee  (0.81, h10)
-  job, such as your business quickly scans⟦ the⟧  →   such as your business quickly scans⟪ the⟫ blog  (0.89, h10)
-  dictators needed highly qualified assistants even at⟦ the⟧  →   needed highly qualified assistants even at⟪ the⟫ lowest  (0.70, h10)
-  syphilis which generally affects patients in⟦ their⟧  →  is which generally affects patients in⟪ their⟫   (0.71, h10)
- .⏎⏎At the headquarters, I change into⟦ the⟧  →   the headquarters, I change into⟪ the⟫ combat  (0.46, h10)
-  talk to John, who enthusiastically launched into⟦ a⟧  →   John, who enthusiastically launched into⟪ a⟫ conversation  (0.72, h10)

#### L14 kv5 c88 (head h11) — work 0.024, rate 0.555 | cos(k, init)=0.42, cos(q, init)=0.35, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  outright ·  staunch ·  downright ·  openly · incoming ·  kinda ·  refrain ·  frontline  *(init:  particulars ·  details ·  things ·  already · \tno)*
- `key S_z`: \tprogress ·  simult · incoming · Incoming ·  stems ·  blanks ·  preset ·  skirm  *(init: -any ·  details ·  particulars · _normals · .inner)*
- `key R`:  &# ·  both · wards · 件 ·  either ·  ’ ·  thought · road  *(init: gether ·  enough · fully · respect ·  allo)*
- `key R_z`:  both · wards ·  either · lessly · cludes ·  thought · ields · —even  *(init:  dam ·  allo · iley · istically ·  ander)*
- `query S`:  blatantly ·  abound ·  angst ·  unfortunately ·  heavily ·  Ironically ·  onslaught ·  blatant  *(init:  warned ·  outlined ·  garner ·  warns ·  hinted)*
- `query S_z`:  wreckage ·  drawers ·  Goldberg ·  likeness ·  Helmet ·  autopsy ·  paints ·  darkness  *(init:  exemp ·  contrad ·  signings ·  warned ·  meld)*
- `query R`: ienne · vale · fu · /Resources ·  verses ·  vv · at ·  Deluxe  *(init: asi ·  bef · 友 · icable ·  another)*
- `query R_z`: ienne · /Resources · fu ·  vv · vale ·  verses · -producing ·  against  *(init: /Resources ·  politically ·  bef · ery · icable)*

**Top keys:**

- , I am in a bit of a bad mood⟪ right⟫ now.⏎⏎
-  and to evaluate responses. The guide addresses tourist crimes⟪ committed⟫ in the
-  disorders - Alzheimer’s disease and Parkinson’s disease -⟪ stem⟫ from the
-  not a good GM. Together they are a disaster⟪ waiting⟫ to implode
-  is quantifying the rate at which intense summer heat⟪ brought⟫ on by
-  breaches of 2018 remained at a consistent pace⟪ compared⟫ to the
- ' Successful Entrepreneurs. Trevoy's inspiration⟪ comes⟫ from the
-  year’s Master of Man, hence the similar title⟪.sm⟫oke⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ?)⏎Can't really pick a favorite childhood⟦ book⟧  →  . Being broke is no joke⟪ haha⟫⏎  (0.59, h11)
-  at second base, and is a downgrade⟦ defensively⟧  →   base, and is a downgrade⟪ defensively⟫ from  (0.75, h11)
-  a headache is present).⏎Tests are not⟦ needed⟧  →   doctor's examination will be normal⟪ apart⟫ from  (0.49, h11)
-  with underdeveloped infrastructures, which⟦ also⟧  →  -related metrics. Sadly, this⟪ tends⟫ to  (0.91, h11)
-  good-hearted everyone is. Claire’s biggest⟦ sin⟧  →   have a connection.⏎⏎The difficulty⟪ comes⟫ when  (0.26, h11)
- , I guess the quality of his moderated⟦ views⟧  →  , his own misogynistic attitude⟪ isn⟫'t  (0.49, h11)

### L14 kv6

#### L14 kv6 c72 (head h13) — work 0.053, rate 0.421 | cos(k, init)=0.82, cos(q, init)=0.59, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`:  Structure ·  registration ·  publication ·  trajectory · \timage ·  ticket ·  structure · Simulation  *(init: Simulation · .Employee · Transformation ·  Transformation ·  registration)*
- `key S_z`: .Region · .resource ·  Route · gorithm · _TEAM · [line · .Rule · .subscription  *(init: .Program ·  Translation · Registration ·  registration · .booking)*
- `key R`: less · able · (s · mates · mate · -wise · sto · swith  *(init: less · able · (s · -wise · wide)*
- `key R_z`: less · mates · -wise · mate · able · (s · sto · courses  *(init: less · able · (s · z · -wise)*
- `query S`:  freaking ·  abound ·  somehow ·  rampant ·  supposedly ·  downright ·  badass ·  looming  *(init:  freaking ·  basically ·  officially ·  mainly ·  badass)*
- `query S_z`:  swinger ·  collider ·  personals ·  pixmap ·  getpid ·  propre ·  swamp ·  collage  *(init: incoming ·  civilian ·  propaganda ·  hive ·  Vice)*
- `query R`:  suck ·  nighttime · oland ·  molto · illac ·  Infos ·  Minister ·  annual  *(init: king · cription · ntity · raft ·  fire)*
- `query R_z`:  nighttime · oland ·  suck · ubre · illac ·  Infos ·  annual ·  molto  *(init: king · ntity · cription · raft ·  fire)*

**Top keys:**

- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
-  illness is small, can be a daunting task.⟪ Management⟫ will always
-  time and space in pro sports. He's a⟪ journey⟫man from
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
-  feels like a colic. Most often, sudden⟪ meal⟫-time swelling
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
-  difference between these two concepts. In this analogy,⟪ activity⟫ is what
-  heights beyond imagination. Tru Def and Trevoy⟪ Pointer⟫ have put

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  about a VPN connection.⏎⏎share¦im⟦prove⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.29, h13)
- 'll find more options.⏎⏎share¦im⟦prove⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.51, h13)
- , at what frequency.⏎⏎share¦im⟦prove⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.52, h13)
-  Up-to-date as you will be,⟦ you⟧  →   cash for pointless supplies that you⟪ donor⟫ actually  (0.62, h13)
-  soy balance me out?⏎no reactions⏎⏎⟦comments⟧  →   me out?⏎no reactions⏎⏎⟪comments⟫ (  (0.60, h13)
- o nipples fat inverted for three times per⟦ week⟧  →   Medicinally you should try to⟪ daytime⟫ in  (0.20, h13)

#### L14 kv6 c37 (head h12) — work 0.039, rate 0.366 | cos(k, init)=0.32, cos(q, init)=0.60, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  hefty ·  angst ·  (?) ·  founder ·  Stephan · “. ·  flagship ·  fabrication  *(init: ')] · Partition · Representation · Properties · Simulation)*
- `key S_z`: /demo · \\. · ¦. · “. · ^. · \\: · rophy ·  (?)  *(init: Representation · constitution · letion · ------------------------------ · --------)*
- `key R`: \text ·  &# · intree · 1 · <!-- · `` · <![ ·  **  *(init: fern · avl · porte · atr · ż)*
- `key R_z`: <!-- · \text · intree · 1 · 以下 · <![ · 200 · while  *(init: fern · avl · atr · porte · ż)*
- `query S`:  squarely ·  oddly ·  clums ·  downright ·  wildly ·  amid ·  hefty ·  abound  *(init:  cleanly ·  protr ·  instinct ·  unfortunately ·  disgust)*
- `query S_z`:  outf ·  Seems ·  grav · -too ·  Looks ·  эт ·  Didn ·  Guid  *(init:  uncon ·  Illustr ·  Obst ·  Constructs ·  Christoph)*
- `query R`: ...\n\n · \xa0 · nt · &nbsp ·  ...\n\n · Â · ...\n · an  *(init: elf ·  Leg · arm · ird ·  An)*
- `query R_z`: nt · ffer ·  Some · pot · ones · ource · h · pec  *(init: thin · istr ·  Leg · ird · emb)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
- Twenty-Nine Medical Causes of “Schizophrenia⟪”⏎⏎⟫Excerpt

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  invokes (chooseTarget) takes only about⟦ ⟧  →  chooseTarget) takes only about⟪ ⟫97  (0.53, h12)
- ⏎⏎9 Answers 9⏎⏎up vote⟦ ⟧  →   Answers 9⏎⏎up vote⟪ ⟫2  (0.96, h12)
-  that now has 65K views and⟦ ⟧  →   his upcoming album that now has⟪ ⟫65  (0.49, h12)
-  weeks beginning in March.⏎⏎Females lay⟦ ⟧  →   in March.⏎⏎Females lay⟪ ⟫100  (0.47, h12)
-  person- al and social consequences. CHAPTER⟦ ⟧  →   al and social consequences. CHAPTER⟪ ⟫20  (0.97, h12)
-  part of a single genus comprising only about⟦ ⟧  →   a single genus comprising only about⟪ ⟫100  (0.92, h12)

#### L14 kv6 c64 (head h13) — work 0.036, rate 0.430 | cos(k, init)=0.54, cos(q, init)=0.68, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`:  Case ·  case · Case ·  Deal ·  task ·  role ·  Role ·  display  *(init:  question ·  Parameter ·  parameter ·  component ·  Section)*
- `key S_z`:  Case ·  Deal · .case · Case · (build ·  case · (result · case  *(init:  question · (Display · (question · .Question · _OPTION)*
- `key R`: ings · mates · ability ·  &# · less · sto · alist · boards  *(init: (s · lets · (es · ings · isations)*
- `key R_z`: mates · ings · ability · sto · boards · mate · lists · /function  *(init: (s · lets ·  Dou · isations · builder)*
- `query S`:  freaking ·  badass ·  worldly ·  earthly ·  basically ·  petty ·  propaganda ·  miscellaneous  *(init:  propaganda ·  freaking ·  pioneer ·  badass ·  priceless)*
- `query S_z`:  militia ·  civilian ·  cmdline ·  earthly ·  erotica ·  framebuffer ·  Laundry ·  automotive  *(init: hardware ·  hardware ·  hormonal ·  Hardware · -media)*
- `query R`: ntity ·  bu ·  seemingly · consts ·  signature ·  FAQ · cents ·  intervention  *(init:  relationship ·  structure ·  solution ·  situation ·  arrangement)*
- `query R_z`: ntity ·  seemingly · consts ·  bu ·  FAQ ·  signature ·  intervention · ses  *(init:  structure ·  relationship ·  framework ·  solution ·  contribution)*

**Top keys:**

-  Menu ▼⏎⏎Crimes Against Tourists⏎⏎⟪Guide⟫ No.
-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
-  and hospital.⏎⏎All of this is part of a⟪ build⟫-up of
-  1 4 Each location features a schedule and⟪ score⟫ board that
-  physical exam, and radiologic imaging. A formal⟪ work⟫-up using
-  examining the vari- ables described above in the⟪ Area⟫ arrangement.
- , so you can make an informed decision about your⟪ build⟫.⏎⏎9
-       hope that one day, the QB.EXE⟪ help⟫ file will

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  rolls out every time it covers a Hockey⟦ Canada⟧  →   Sportscentre last night during a⟪ feature⟫ on  (0.29, h13)
- Seishun Sonomono (Sub⟦culture⟧  →   Stardust Light (Rock Lee⟪ edition⟫ only  (0.41, h13)
-  that tomorrow may be entirely different. One⟦ such⟧  →   gaping wound untouched. A strategic⟪ initiative⟫ for  (0.38, h13)
-  problems, which are beyond the scope of⟦ this⟧  →   Crimes Against Tourists⏎⏎This⟪ guide⟫ addresses  (0.58, h13)
-  and search engine with one modeled on a⟦ television⟧  →   TV looks like a real TV⟪ guide⟫,  (0.52, h13)
-  against Gandhi. If yes, I guess⟦ the⟧  →   book contains proper references for that⟪ claim⟫ against  (0.14, h13)

#### L14 kv6 c90 (head h13) — work 0.027, rate 0.554 | cos(k, init)=0.17, cos(q, init)=0.25, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  staunch ·  rampant ·  looming ·  pervasive ·  blatantly ·  amidst ·  vastly ·  catchy  *(init: :'+ · Craft · /'+ ·  fostering · '))\n\n\n)*
- `key S_z`:  faulty ·  shack ·  staunch ·  oversee ·  leaking ·  oversees ·  exempt ·  weaving  *(init: /'+ ·  centres ·  custom · Preview ·  getCurrent)*
- `key R`:  &# ·  `` · \\_ ·  ’ ·  \\$ ·  â ·  ``( · &nbsp  *(init: fully · lessly · though · ivy · wards)*
- `key R_z`:  &# ·  `` ·  ’ · \\_ ·  [= ·  â ·  \\$ ·  \\'  *(init: fully · though · ivy · lessly · wards)*
- `query S`:  freaking ·  abound ·  supposedly ·  mostly ·  hopefully ·  squarely ·  largely ·  looming  *(init:  Brewers ·  Benghazi ·  breweries ·  militias ·  influencers)*
- `query S_z`:  alors ·  supposedly ·  whoever ·  itself ·  abide ·  illegally ·  loudly ·  blindly  *(init:  Benghazi · ophilia ·  breweries ·  Brewer · ocoder)*
- `query R`: sek ·  Cheap ·  cheap · 【 ·  tog · cheap ·  Queen · raft  *(init:  locally ·  personally ·  nightly ·  headquartered ·  nationwide)*
- `query R_z`: sek ·  Cheap ·  cheap ·  Queen ·  tog · 【 · enza ·  Amazing  *(init:  locally ·  nightly ·  personally ·  under ·  nationwide)*

**Top keys:**

-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
- ADOOP-1269⏎⏎DFS Scalability:⟪ nam⟫enode
- Y⏎Site Menu ▼⏎⏎Crimes Against⟪ Tour⟫ists⏎⏎
-  the article. I definitely do think solar energy and⟪ tiny⟫ houses go
- ) -- 12/26/2012 --⟪ Mart⟫ell Brothers
-  to thrive due to the abundant supply of cheap timber⟪ paired⟫ with relatively
-  Luna Moth, Megan McCarty141.jpg⏎⟪Act⟫ias l

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 7;13(3):520.⟦ doi⟧  →  13(3):520.⟪ doi⟫:  (0.74, h13)
-  families." Family dining has changed dramati⟦-⟧  →   Family dining has changed dramati⟪-⟫ c  (0.34, h12)
- % disabled vet myself. It's never⟦ occurred⟧  →   vet myself. It's never⟪ occurred⟫ to  (0.57, h13)
- og on the social behavior of squirrel monkeys⟦ with⟧  →   20 EMOTION 529⟪ Binary⟫ options  (0.25, h13)
-  seen indian idol, i don't even⟦ recognize⟧  →   Saturday for instance. Both hosts⟪ Huss⟫ain  (0.21, h13)
-  Fixed⏎    • Affects Version/s⟦:⟧  →   image for project: 'H⟪adoop⟫ Common  (0.35, h13)

### L14 kv7

#### L14 kv7 c98 (head h14) — work 0.071, rate 0.495 | cos(k, init)=0.47, cos(q, init)=0.57, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  Mama ·  Deng ·  pave ·  paving ·  hype ·  Mack ·  Wag ·  Bail  *(init:  gladly ·  decidedly ·  gotta ·  hopefully ·  kinda)*
- `key S_z`:  Wanna ·  Bail ·  Tay ·  Yield ·  Mk ·  Cot ·  Mack ·  Deng  *(init:  essa ·  gotta ·  kunne ·  tha · (that)*
- `key R`:  &# · &# · \x08 ·  ``( · `` ·  `` ·  â · \u200b\n\n  *(init: \xa0 · va · \x92 ·  rate · vara)*
- `key R_z`:  &# · \x08 · ё ·  ``( · &# ·  â · \u200b\n\n · ô  *(init: va · \xa0 · vara · \x92 · atchet)*
- `query S`:  freaking ·  abound ·  supposedly ·  hopefully ·  mainly ·  looming ·  basically ·  downright  *(init:  abound ·  freaking ·  somehow ·  looming ·  hopefully)*
- `query S_z`:  freaking ·  petty ·  supposedly ·  whoever ·  selfish ·  propio ·  illegally ·  gladly  *(init:  wohl ·  whoever ·  weer ·  muzzle ·  kommen)*
- `query R`: \\xa ·  […]\n\n ·  happily · П · ++++++++ · ucks ·  "\n\n · ium  *(init: ****\n · /he · utch · ntity · ****)*
- `query R_z`: \\xa ·  happily · ++++++++ · П · ium ·  "\n\n ·  зап ·  […]\n\n  *(init: ****\n · utch · /he · **** ·  determin)*

**Top keys:**

-  examining the vari- ables described above in the⟪ Area⟫ arrangement.
-  p.63], we ran a story on rising⟪ multiples⟫. Along
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  COVID-19.⏎⏎What’s your business worth?⏎⏎⟪Five⟫ things business
-  one looks clearly different.⏎⏎He must be from the⟪ Leader⟫ class.
- , November 8, 2014⏎⏎S⟪ister⟫hood of
- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al
-  res- taurants have a reading program and a⟪ Meat⟫head of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  12:14⏎⏎1 Answer ⟦1⟧  →   the 2-minute tour ×⟪⏎⏎⟫In  (0.73, h15)
- improve this question⏎⏎9 Answers ⟦9⟧  →   the 2-minute tour ×⟪⏎⏎⟫I  (0.85, h15)
-  more options.⏎⏎share¦improve this⟦ answer⟧  →   the 2-minute tour ×⟪⏎⏎⟫I  (0.73, h15)
-  I took clomid :) good luck x⟦⏎⏎⟧  →  ?⏎no reactions⏎⏎comments (⟪7⟫)⏎⏎  (0.38, h14)
-  arrangements for the materials that you need.⏎⏎⟦House⟧  →   How to Pep up Your Ro⟪ofs⟫?⏎⏎  (0.23, h14)
-  deviation of his philosophy.⏎⏎⏎anilkur⟦up⟧  →   17, 2013⟪⏎⏎⟫G  (0.61, h15)

#### L14 kv7 c35 (head h15) — work 0.041, rate 0.407 | cos(k, init)=0.51, cos(q, init)=0.84, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  😉\n\n · —\n\n · ._\n\n · .*\n\n ·  vener ·  seminar ·  fuzzy ·  socioeconomic  *(init: ')]\n · IFO · $', · """\r\n\r\n · """\n\n)*
- `key S_z`: —\n\n · .*\n\n · (sem · ."\r\n · ._\n\n · .")]\n · ."""\n\n · .")\r\n  *(init: election · {( · (&( ·  Gul · eria)*
- `key R`:     · http · mq · `` ·         · :\\/\\/ · drop · \xa0  *(init:  pragma · eer · OM · obby · gies)*
- `key R_z`:     · mq ·         · http · drop · sit · The ·  Slate  *(init:  pragma · gies · ----------------------------------------------------------------------\n · OM ·  knots)*
- `query S`:  usual ·  \xad ·  nutrit ·  fuss ·  itself ·  outpatient ·  buoy ·  squirt  *(init:  livelihood ·  harming ·  bodily ·  cares ·  usual)*
- `query S_z`: 造 · _mem ·  suc ·  squir ·  мат · 见 · 所 ·  unl  *(init:  unl · _mem · け ·  cares · .mouse)*
- `query R`: \n · \n\n · \r\n · \n\n\n · "\n · \n\n\n\n · \n    \n · '\n  *(init: \n · \n\n · \r\n · \n\n\n · \n\n\n\n)*
- `query R_z`: \n · \n\n · \r\n · \n\n\n · "\n · '\n · \n\n\n\n · \n    \n  *(init: \n · \n\n · \r\n · \n\n\n\n · \n\n\n)*

**Top keys:**

-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- August 3, 2013) - News⟪ -⏎⟫Switch Lights
- elle’ tale of first love is hard to resist⟪⏎⏎⟫Gabri
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- 202pages on⏎this wiki⏎Add New Page⟪⏎⏎⟫Ad blocker

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  15 '13 at 12:⟦42⟧  →   the 2-minute tour ×⟪⏎⏎⟫In  (0.17, h15)
-  and a little disappointing.⏎⏎  • Melissa⟦ ♥⟧  →  -10 15:11⟪⏎⏎⟫     (0.37, h15)
-  be that person they look up to".⟦ ⟧  →   and then it happened". ⟪⏎⏎⟫Two  (0.64, h15)
-  of Living in a Solar-Powered Tiny⟦ House⟧  →  't let this article discourage you⟪!⏎⏎⟫So  (0.36, h15)
-  to this threat to their security.⏎⏎Military⟦ changes⟧  →   Oct / Nov 2009⟪⏎⏎⟫Pin  (0.39, h15)
- , e.g. drivers, assembly line⟦ workers⟧  →  Learn About Energy⟪⏎⏎⟫Learn  (0.16, h15)

#### L14 kv7 c43 (head h15) — work 0.033, rate 0.457 | cos(k, init)=0.78, cos(q, init)=0.62, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  Coron ·  Stainless ·  -----------------------------------------------------------------------------\n ·  Organisation ·  Dissertation · Workflow ·  Rational ·  Zo  *(init:  amidst ·  Ironically ·  burgeoning ·  looming ·  arguably)*
- `key S_z`: IMA · Estado · SignIn · RequestId · ('<? · ITION · INTEGER ·  IList  *(init:  Zot ·  Stem ·  Passport ·  Hugh ·  haze)*
- `key R`: _T · classic · &lt · -Class ·  vows · -L · /L · /T  *(init: ?\n\n\n\n ·  \u200b ·  dank · &nbsp · &#)*
- `key R_z`: _T · _L · -Class ·  "{ · -L · -T · _G · -Version  *(init: ?\n\n\n\n · ................................................................ ·  \u200b ·  dank · &#)*
- `query S`: """\r\n\r\n · """\n\n\n · '''\r\n · """\r\n · ')\r\n\r\n · )\r\n\r\n\r\n · "\r\n\r\n\r\n · """\n\n  *(init:  voyeur ·  hopefully ·  arguably ·  rampant ·  ubiquitous)*
- `query S_z`: /**\n · ult · (func · ertas · _gift · 692 · 448 ·  ############################################################################  *(init: utm · iffies ·  Zoe · foot ·  hamm)*
- `query R`: </ ·  ................................ · ?</ · *</ · )</ · :</ · &lt · \n\n\n  *(init: \n\n\n · \n · \n\n\n\n · \r\n · \n\n)*
- `query R_z`: </ ·  ................................ ·   \r\n · *</ · )</ · ?</ ·    · :</  *(init: \n\n\n · \n\n\n\n · \r\n · \n ·  ................................)*

**Top keys:**

- ⏎⏎DI Calculator Disclaimer⏎⏎The values provided by the⟪ Daily⟫ Intake
-  CSP⏎⏎Jim Fisher (CSP Daily News /⟪ Convenience⟫ Stores)⏎⏎
-  article as:"Communication and Individual Perception," in The⟪ Business⟫ Professor,
-  component of the Canadian Army.”⏎⏎Currently the “Res⟪erve⟫ Co-op
- , travel, and CPG industries.⏎⏎LinkedIn's⟪ End⟫orsements
-  and mutual respect.⏎⏎⏎  • United States⏎⏎⏎   ⟪ Eleven⟫ minutes after
- Add New Page Talk0⏎⏎⏎Transpersonal Psychology:⟪ Integral⟫ · Es
- ) work, A Brave New World, titled A⟪ Brave⟫ New World

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Calculate your Daily Intake Needs⏎⏎Use⟦ the⟧  →  ⏎⏎The values provided by the⟪ Daily⟫ Int  (0.37, h14)
-  Once synch is complete, create a⟦ new⟧  →   1. Make a new⟪ I⟫map  (0.18, h14)
-  SOCKS!!!⏎⏎But i watched elimination episode⟦ of⟧  →   it looks comical - and⟪ II⟫4  (0.30, h14)
-  term.”⏎⏎He touted a career in the⟦ Res⟧  →  .”⏎⏎Currently the “Reserve⟪ Co⟫-op  (0.24, h14)
-  transit.⏎⏎Some common manifestations of ด⟦ู⟧  →  Some common manifestations of ด⟪ู⟫ด  (0.67, h14)
-  underneath.⏎⏎I chose a TV unit -⟦ the⟧  →   keep the desktop clear. The⟪ IN⟫SE  (0.19, h14)

#### L14 kv7 c90 (head h14) — work 0.027, rate 0.463 | cos(k, init)=0.70, cos(q, init)=0.63, cos(k, q)=+0.51

**Lens reads (trained; init in parentheses):**

- `key S`:  Mg · \tV · [G · [D ·  DG · [M ·  Tut · [N  *(init: ,F · ,H · ,D · \tK · _QU)*
- `key S_z`: [G · .getS · .getP · [V ·  getC · [T · <C · <B  *(init:  Muj · [Z · [U · [V ·  Ou)*
- `key R`:  fois · orse · arm ·  ``( · Spoiler · umba ·  etc · (':')[  *(init: ippo · /F · igg · /Z · -quarters)*
- `key R_z`:  fois · (':')[ · undle · track · ả · orse ·  Perhaps · ToDelete  *(init: ippo · -F · /F · -G ·  нет)*
- `query S`:  banging ·  squirt ·  pumped ·  dopamine ·  salope ·  banana ·  narcotics ·  squeezing  *(init:  prisoner ·  banana ·  guy ·  prayer ·  inhibit)*
- `query S_z`: .GetString ·  salope ·  callee · _acquire ·  nipple · getString · _semaphore ·  Pour  *(init:  thai ·  prisoner ·  Lance ·  battalion ·  rushed)*
- `query R`:  (-- · --\n · ajaran · "-- · )-- · .TXT · --, · atz  *(init:  #{ · .TXT · orses · INDER ·  Mrs)*
- `query R_z`:  (-- · ajaran · --\n · "-- · atz · --, · .TXT · )--  *(init:  #{ · puts · .TXT ·  overt · went)*

**Top keys:**

-  Signing him to be a backup for injury-prone⟪ Fur⟫cal was
-  for her sibling and a long-distance relationship with boyfriend⟪ Raphael⟫ (S
-  are you trying to analyze? Tick, compressed,⟪ bid⟫/ask
-  the wire, hands flat, arms out, small⟪ w⟫iggles
-  say the earlier in the cycle the more chance of⟪ multiple⟫ eggs but
-  discovered in neighboring galaxies. Observations of highly variable⟪ X⟫-ray emission
-  set. The camera focussed on a swaying⟪ T⟫ullika
-  FSNamesystem has a few important data structures,⟪ e⟫.g.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  business playing. Signing him to be a⟦ backup⟧  →  itt is out of position at⟪ second⟫ base  (0.41, h14)
-  athletes⏎  6. Vigorous⟦ activity⟧  →    5. Heavy activity⟪ e⟫.g  (0.43, h14)
-  know that he had appeared on Ty Doll⟦a⟧  →  estyle session with Ty Dolla⟪ $⟫ign  (0.82, h14)
-  trying to analyze? Tick, compressed,⟦ bid⟧  →   analyze? Tick, compressed,⟪ bid⟫/  (0.63, h14)
-  is disturbed in an injury, these ax⟦onal⟧  →  -chemical signals across axonal⟪-d⟫end  (0.51, h14)
- 't be so mature where as later would⟦ be⟧  →   the cycle the more chance of⟪ multiple⟫ eggs  (0.57, h14)

