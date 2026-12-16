# Stage 4 Unit Cards: allenai/olmicro-810m-base — `r3_b+2_s4k`

Frozen pre-norm SiLU DGA (NoPE), 64 held-out DCLM docs. Each featured unit shows its S-lens & R-lens weight reads (trained vs. ICA init, with cosines in the residual metric), its top key firings `⟪ ⟫`, and its top attention events `⟦query⟧ → ⟪key⟫`.

## Per-layer population summary (student forward pass)

| layer | firing rate (z > b) | key PR | work PR |
|---|---:|---:|---:|
| L4 | 0.009 | 91.8 | 25.5 |
| L9 | 0.009 | 96.1 | 22.0 |
| L14 | 0.011 | 94.5 | 25.2 |

## Featured units (top by work share per KV head)

### L4 kv0

#### L4 kv0 c56 (head h0) — work 0.024, rate 0.000 | cos(k, init)=0.18, cos(q, init)=-0.08, cos(k, q)=-0.33

**Lens reads (trained; init in parentheses):**

- `key S`: accumulator · _DELTA · .cookies · _delta · authorization · gba · _serializer ·  denomin  *(init: 71 · 81 · 45 · 85 · 84)*
- `key S_z`: _DELTA · verified · (sqrt · .cookies · _fold · _serializer · .breakpoints · _delta  *(init: 71 · 81 · 85 · 80 · 79)*
- `key R`:  Platt · atable · uations · ullah · ateur ·  Heller · itecture ·  ca  *(init: rig · -strong · innacle · rms · amu)*
- `key R_z`:  Platt ·  Heller · itecture · atable ·  steer ·  ca · .track · ernote  *(init: fps · rms · mot · -strong · focused)*
- `query S`:  understandably ·  abruptly ·  desperately ·  kinds ·  enact ·  misery ·  suddenly ·  heavily  *(init: ９ · ８ · １０ · 13 · 14)*
- `query S_z`: \xading ·  abruptly ·  understandably ·  desperately ·  razor ·  enact ·  haze ·  misery  *(init: ９ · ８ · enso · ７ · 088)*
- `query R`:  —\n\n · —\n\n · KF · bung · KP ·  ourselves ·  Contributor · efault  *(init: th · yo · ettel · ths · öl)*
- `query R_z`:  —\n\n · —\n\n · KF · KP · Init · Jun · — · —is  *(init: yo · th · extra · mandatory · Bring)*

**Top keys:**

- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  we could face if emissions continue to grow unchecked.⏎⏎⟪The⟫ effects of
-  take to address the problem and to evaluate responses.⟪ The⟫ guide addresses
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  very companies, who were responsible for his troubles.⏎⏎⟪The⟫ Foreign company

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  gland area is reddish and swollen.⏎⏎⟦Di⟧  →   is reddish and swollen.⏎⏎⟪Di⟫agnosis  (0.70, h1)
-  values, deep friendship and mutual respect.⏎⏎⏎⟦ ⟧  →   deep friendship and mutual respect.⏎⏎⏎⟪ ⟫ •  (0.50, h1)
-  Brave New World, titled A Brave New⟦ World⟧  →  ⟪Tag⟫ Archives  (0.45, h0)
-  S. needs China more than vice versa⟦.⏎⏎⟧  →  ﻿⟪Us⟫ china  (0.16, h1)
-  how to earn cryptocurrencies, firewood.⏎⏎⏎⟦2⟧  →   first that they are cryptocurrencies.⏎⏎⟪1⟫.  (0.19, h1)
-  child’s sons is related to me?⏎⏎⏎⏎⏎⏎⟦A⟧  →   sons is related to me?⏎⏎⏎⏎⏎⏎⟪A⟫ and  (0.30, h1)

#### L4 kv0 c81 (head h1) — work 0.022, rate 0.000 | cos(k, init)=0.02, cos(q, init)=0.03, cos(k, q)=-0.79

**Lens reads (trained; init in parentheses):**

- `key S`: ========\n · teams · /layout · LOS · /company · Biz · BOOK · _projects  *(init: eo · ENA · amate · ihar · model)*
- `key S_z`: /layout · .jobs · /company · BOOK · _flag · UDENT · etails · navigate  *(init: ITION · ing · ENA · amate · naire)*
- `key R`: serial · še ·  armed ·  abduction ·  erect ·  Arms ·  serial · uta  *(init: ean · oth · hton ·  Bra · .baidu)*
- `key R_z`:  abduction ·  mental ·  Wol ·  armed ·  erect ·  mentally ·  freedom ·  burgl  *(init:  Bra ·  Ell · -hole ·  absentee · _grad)*
- `query S`:  nutrient ·  chemicals ·  nutrients ·  chemical ·  ingredient ·  Acid ·  acid ·  ingredients  *(init:  Catholic ·  Buddhist ·  mother ·  brother ·  symbol)*
- `query S_z`:  nutrient ·  chemicals ·  nutrients ·  Acid ·  acid ·  ingredient ·  chemical ·  hormone  *(init:  Catholic ·  crater ·  alphabetical ·  Buddhist ·  Greece)*
- `query R`:  chemistry ·  conductivity ·  chem ·  layer ·  chemicals ·  molecules ·  chemical ·  moisture  *(init:  hue · variant · oku ·  rou ·  Stephens)*
- `query R_z`:  chemistry ·  conductivity ·  chem ·  moisture ·  chemicals · chemistry ·  oxidation ·  molecules  *(init:  hue ·  symbol ·  rou · ewis · variant)*

**Top keys:**

- For lack of anything less cliche, it's⟪ going⟫ to be
-  a lack of Vitamin B3 (niacin)⟪ in⟫ the diet
- water and the solution titrated with thorium nit⟪rate⟫. They
- . Employs hormones, antibiotics and aquatic bioc⟪ides⟫ that damage
-  cooked for at least 6 minutes to kill any⟪ bacteria⟫. Then
-  anoxic brain injury is caused by a lack of⟪ oxygen⟫ to the
-  or sugar in the day time, and a fruit⟪ infusion⟫ before bedtime
-  over the gland seem to help the process. If⟪ bacteria⟫ infect the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the solution titrated with thorium nit⟦rate⟧  →   titrated with thorium nit⟪rate⟫.  (0.75, h1)
-  current (DC), stored in a high⟦ eff⟧  →  DC), stored in a high⟪ eff⟫eci  (0.95, h1)
- Drug intoxications⏎Folic acid/B⟦12⟧  →  ations⏎Folic acid/B⟪12⟫ deficiency  (0.96, h1)
-  I knew that solar panels provide DC energy⟦,⟧  →   I knew that solar panels provide⟪ DC⟫ energy  (0.34, h1)
-  dribbles during stormy climate. Paint⟦s⟧  →  . Pick all-climate type⟪ paint⟫ to  (0.66, h1)
-  The main protein (ovalbumin),⟦ in⟧  →   main protein (ovalbumin⟪),⟫ in  (0.24, h1)

#### L4 kv0 c71 (head h1) — work 0.022, rate 0.000 | cos(k, init)=-0.04, cos(q, init)=-0.04, cos(k, q)=-0.70

**Lens reads (trained; init in parentheses):**

- `key S`: .Country ·  diamonds ·  Frozen · Frozen · 尔 · _called · ={" · asin  *(init:  fingerprints ·  foot ·  feather ·  feet · shape)*
- `key S_z`: .Country · <label · ulsive · ANTITY · 输 ·  Frozen · Frozen · _maximum  *(init:  fingerprints · shape ·  feet ·  toes ·  feather)*
- `key R`: zew · atem · Residents · lav · ache · {name · уг ·  ".\n  *(init:  protr ·  tighten ·  fingers ·  grip ·  flex)*
- `key R_z`: Residents · atem ·  denies · _managed ·  professionals ·  ".\n ·  deny · lav  *(init:  fingers ·  protr ·  flex ·  tighten ·  claw)*
- `query S`:  herein ·  artikel ·  reprint · 文章 ·  critique ·  aquí ·  repost ·  Please  *(init:  foot ·  mechanical ·  feather · -foot ·  tactile)*
- `query S_z`:  artikel · 文章 ·  aquí ·  herein · .gca ·  reprint · VOKE ·  Donate  *(init:  foot · -foot ·  mechanical ·  feather · shape)*
- `query R`:  Blog ·  article ·  articles ·  Article ·  my ·  blog ·  Copyright ·  reprint  *(init:  tactile ·  flex ·  ergonomic ·  Moments ·  protr)*
- `query R_z`:  Blog ·  article ·  Article ·  articles ·  blog · /blog ·  Copyright ·  Advocate  *(init:  tactile ·  flex ·  stiffness ·  awkward ·  ergonomic)*

**Top keys:**

-  called out in each section of the article.⟪ I⟫ definitely do
-  has a challenge out to which I actually want to⟪ post⟫ a response
-  top of this page. I've reposted it⟪ below⟫.⏎⏎ 
- ing/⏎⏎Other suggestions?⏎⏎share¦improve this⟪ question⟫⏎Care
-  Abcede, Senior Editor/Tobacco, CSP⟪⏎⏎⟫Jim Fisher
- .⏎⏎Thanks in advanced!!⏎⏎share¦improve this⟪ question⟫⏎⏎9
-  easy and fast.⏎⏎This is not another of those⟪ posts⟫ that you
-  without any data loss.⏎⏎share¦improve this⟪ question⟫⏎⏎2

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  at what frequency.⏎⏎share¦improve⟦ this⟧  →  ?⏎⏎share¦improve this⟪ question⟫⏎  (0.15, h1)
-  this page. I've reposted it⟦ below⟧  →  . I've reposted it⟪ below⟫.⏎⏎  (0.58, h1)
-  Compartmentalization⏎⏎Academic article⟦⏎⟧  →  artmentalization⏎⏎Academic⟪ article⟫⏎  (0.44, h1)
-  answer⏎I upvoted this answer⟦,⟧  →   this answer⏎I upv⟪oted⟫ this  (0.38, h1)
-  the context of a short (ish)⟦ blog⟧  →   of a short (ish)⟪ blog⟫ post  (0.58, h1)
-  you, Indian Idol!⏎⏎⏎megan said⟦...⏎⏎⟧  →   Indian Idol!⏎⏎⏎megan said⟪...⏎⏎⟫i  (0.59, h1)

#### L4 kv0 c83 (head h1) — work 0.021, rate 0.002 | cos(k, init)=0.12, cos(q, init)=0.05, cos(k, q)=-0.74

**Lens reads (trained; init in parentheses):**

- `key S`:  Dimensions ·  Adv · !).\n\n ·  ])\n\n ·  })\n\n\n · /print ·  Responsive ·  [])\n\n  *(init: ика ·  yc ·  krist · _datos ·  valu)*
- `key S_z`:  Dimensions ·  YORK · setLayout · ULATE ·  Responsive ·  ylabel ·  Adv · Responsive  *(init: ика ·  yc · .imgur ·  krist ·  valu)*
- `key R`:  Workspace ·  firma ·  Noise · witter ·  workspace ·  œ · sheets · cheid  *(init: ес · argins · PEG · assets ·  respectively)*
- `key R_z`:  workspace ·  Workspace ·  thermostat ·  turbulence ·  firma ·  airy ·  neoliberal ·  ergonomic  *(init: ес ·  intercourse · PEG ·  npc · CAS)*
- `query S`:  kill ·  stolen ·  thieves · Kill ·  Kill ·  killing ·  treasure ·  killed  *(init:  landlords ·  Infrastructure · capital ·  infrastructure · Infrastructure)*
- `query S_z`:  stolen ·  thieves ·  kill · Kill ·  inmate ·  jihadist ·  murderer ·  jihadists  *(init: .validate ·  (_, · [:, · _health · capital)*
- `query R`:  mutil · worm ·  ransom ·  decryption ·  kidn ·  slaughter ·  regenerate ·  underground  *(init: ware · men · enor · -at · loth)*
- `query R_z`:  mutil · worm ·  ransom ·  decryption ·  slaughter ·  kidn ·  hunt ·  hunting  *(init: -at · ware ·  Ville · /assets · men)*

**Top keys:**

-  what frequency.⏎⏎share¦improve this answer⏎⟪Back⟫testing and
- Q: You sound optimistic and pessimistic at the⟪ same⟫ time.⏎⏎
-  available information and the type of business and transaction.⟪ Each⟫ method may
-  appliances⏎⏎Like I said, I initially ass⟪umed⟫ my tiny
-  Is there a sustainable maintenance schedule?⏎  • Is⟪ there⟫ a cooperative
-  Nutrient Reference Values for Australia and New Zealand.⏎⏎⟪Step⟫ 2
-  mature. I hope that's right it's definitely⟪ along⟫ this lines
-  in a lot of people. So, it is⟪ probably⟫ best to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ; major economic crimes (e.g.,⟦ robbery⟧  →   economic crimes (e.g.,⟪ robbery⟫,  (0.70, h1)
-  called into the army by the Governor and⟦ Roger⟧  →   together at Fraser's Ridge.⟪ Jamie⟫ gets  (0.33, h0)
-  have with you ... " -- Matthew ⟦26⟧  →   you ... " -- Matthew ⟪26⟫:  (0.90, h1)
- ulating hormone) followed by LH (L⟦ute⟧  →  ) followed by LH (L⟪ute⟫in  (0.74, h1)
-  next new IP, Bungie's⟦ Destiny⟧  →   IP, Bungie's⟪ Destiny⟫,  (0.86, h1)
- I'll never read the Lord of the⟦ Rings⟧  →   never read the Lord of the⟪ Rings⟫ books  (0.69, h1)

### L4 kv1

#### L4 kv1 c127 (head h2) — work 0.029, rate 0.000 | cos(k, init)=0.05, cos(q, init)=-0.01, cos(k, q)=-0.14

**Lens reads (trained; init in parentheses):**

- `key S`: она · .arr ·  admins · .vocab ·  multit ·  Gand ·  fullName · sitemap  *(init: ento ·  showcase ·  Perez · .namespace ·  mais)*
- `key S_z`: она · .vocab · sitemap · =lambda · 编辑 ·  cél · sass ·  multit  *(init: .namespace ·  mais · ento · Filed · .driver)*
- `key R`: ateur · istor ·  (` ·  these ·  vs ·  (' · roc · inski  *(init:  some · chein · iana ·  onto · aysia)*
- `key R_z`: istor · ateur ·  (' · this ·  (` · tick ·  these ·  this  *(init:  SOME ·  some ·  aw ·  rel ·  occasionally)*
- `query S`:  realistically ·  incentive ·  sizable ·  lust ·  revel ·  caveat ·  ledge ·  mitigate  *(init: vertise · Requires ·  Replies · Recogn · .Sm)*
- `query S_z`:  revel ·  realistically ·  lust ·  ledge ·  ventured ·  eventual ·  incentive ·  stealth  *(init: vertise ·  WHETHER ·  Replies · _PORTS · icit)*
- `query R`: hol ·  wherever ·  here · ances · ance · uded · holm ·  Agent  *(init: Signature · idious ·  biting · roc · etimes)*
- `query R_z`:  wherever · hol ·  admittedly · uded ·  Agent · holm ·  here · ances  *(init: Signature · etimes ·  Occupational ·  biting · _VALID)*

**Top keys:**

-  evaluate responses. The guide addresses tourist crimes committed in⟪ the⟫ United States
-  Leaf Logo encrusted across his sternum.⟪ The⟫ microscopic media
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually
-  mooch off others or the government. However,⟪ the⟫ church of
-  as the main source of our country’s food.⟪ The⟫ norm for
-  and costs while significantly increasing the amount of production.⟪ The⟫ initial costs
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  what else is happening within your astrological chart.⟪ The⟫ emotional response

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , but separate and live independently after that⟦.⟧  →   only one generation per year.⟪ These⟫ reach  (0.07, h2)
- , targeted as an easy mark.⏎ ⟦ •⟧  →   of several scenarios:⏎⏎  •⟪ The⟫ tourist  (0.37, h2)
-  IKEA wood is not actually wood -⟦ inside⟧  →   and has tons of space inside⟪ the⟫ desktop  (0.75, h3)
-  his philosophy.⏎⏎⏎anilkurup said⟦...⏎⏎⟧  →  ⟪Thursday⟫,  (0.26, h2)
-  the US is negotiating for a military base⟦.⟧  →   the pretext of humanitarian operations.⟪ In⟫ October  (0.08, h2)
- . This option was undesirable to Guillermo⟦;⟧  →  ’s exclusively did not last;⟪ a⟫ competitor  (0.47, h3)

#### L4 kv1 c14 (head h3) — work 0.025, rate 0.000 | cos(k, init)=-0.06, cos(q, init)=0.00, cos(k, q)=-0.14

**Lens reads (trained; init in parentheses):**

- `key S`: φ · (IM · (''). · .IsNotNull · .instant · .Speed · (latitude · .FloatField  *(init: oux · _reload · &quot ·  kun · TB)*
- `key S_z`: .instant · φ · ()-> · .FloatField · .IsNotNull · .Float · .Speed · .Vertex  *(init: , · &quot · entes · oux · _reload)*
- `key R`: istor · ateur ·  the · atan ·  habil · inski · neau · amon  *(init: licit · ze ·  some ·  played · kest)*
- `key R_z`: istor ·  habil ·  the · atan · ateur · neau ·  expressing ·  based  *(init:  some ·  referring ·  played · ل ·  focusing)*
- `query S`:  crawling ·  negotiate ·  negotiation ·  creeping ·  negotiated ·  clustered ·  erratic ·  awakening  *(init:  Am · Am ·  appName · AMS · AIM)*
- `query S_z`:  crawling ·  creeping ·  negotiate · booking ·  clustered ·  cadre ·  meddling ·  clustering  *(init:  appName · מ ·  Am · \tmain · Am)*
- `query R`: hev · heat · uit · Approved · Reviewed · hip · kr · astic  *(init: , ·  complication ·  flown · itu · \n\t\t\n)*
- `query R_z`: hev · Approved · heat · astic · ricing · omething · Ele · (table  *(init: , ·  complication ·  ICE · \n\t\t\n · \n\t\t\t\n)*

**Top keys:**

-  as the main source of our country’s food.⟪ The⟫ norm for
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  we could face if emissions continue to grow unchecked.⏎⏎⟪The⟫ effects of
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  whites in particular, help make a great cocktail.⟪ The⟫ main protein
-  take to address the problem and to evaluate responses.⟪ The⟫ guide addresses
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 25%). These stones give rise to a⟦ progression⟧  →  ⟪Select⟫ Page  (0.64, h3)
- , is in the midst of a data⟦ re⟧  →  ⟪The⟫ City  (0.74, h3)
-  long term consequences.⏎⏎Anoxic brain injury⟦⏎⏎⟧  →  Contusion or Concussion⏎⏎⟪A⟫ cont  (0.52, h3)
- ials, but most of these are herb⟦aceous⟧  →   in a range of habitats.⟪ The⟫ l  (0.14, h3)
- ia is a benign hyperplasia of⟦ the⟧  →   a benign hyperplasia of⟪ the⟫ breasts  (0.40, h3)
-  the peace, safety, and order of⟦ the⟧  →  , safety, and order of⟪ the⟫ community  (0.45, h3)

#### L4 kv1 c103 (head h3) — work 0.024, rate 0.000 | cos(k, init)=0.08, cos(q, init)=-0.01, cos(k, q)=-0.34

**Lens reads (trained; init in parentheses):**

- `key S`: authorization · _rate · _headers · tensorflow · eros · _username · =wx · _process  *(init: prehensive · imits · hibited · _subset · icast)*
- `key S_z`: _headers · .sensor · eros · PACKAGE · Joined · -Requested · =wx · _ordered  *(init: imits · fullscreen · mploy · ownload · icast)*
- `key R`: eshire ·  Presidency · azon · /Sh · egov · ernes · -margin · ingham  *(init: phies · angkan · ollo ·  clin ·  Gat)*
- `key R_z`: eshire ·  Presidency ·  %> · Outer ·  steer ·  openssl ·  Eb · byterian  *(init:  Gat · .");\n\n ·  clin · Ps · phies)*
- `query S`:  widely ·  internationally ·  Fish ·  WHICH ·  physically ·  globally ·  physical · Fish  *(init:  restrained ·  rehabilitation · Master ·  restrain ·  Trainer)*
- `query S_z`:  WHICH · .How ·  {}. ·  Whether ·  Fish ·  internationally · ;. ·  widely  *(init:  restrained · trimmed · breaker · Master ·  restrain)*
- `query R`:  Plan · azo ·  theres ·  recognizes ·  laws · itized · ’s ·  Act  *(init: /disable · few · oux · aries · successfully)*
- `query R_z`:  recognizes ·  theres ·  Plan ·  is ·  Act ·  laws ·  Django ·  meets  *(init: /disable · few ·  offers · successfully · acist)*

**Top keys:**

-  wider research community and for biomedical applications.⏎⏎⟪In⟫ the News
-  manufacturing approach could sell similar products at lower prices.⏎⏎⟪In⟫ addition,
-  central means by which totalitarian regimes control their populace.⏎⏎⟪To⟫ do this
-  we could face if emissions continue to grow unchecked.⏎⏎⟪The⟫ effects of
-  optimistic view of how much their business is worth.⏎⏎⟪Here⟫ are five
-  the region, under the pretext of humanitarian operations.⟪ In⟫ October 
-  works. It's what we're used to."⏎⏎⟪The⟫ Martell
-  it tries to introduce changes to global searches online.⏎⏎⟪The⟫ creation of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  there can be as many as three generations⟦.⟧  →   only one generation per year.⟪ These⟫ reach  (0.25, h3)
-  easily than others when stressed or anxious.⟦ So⟧  →   come from your neck. So⟪,⟫ some  (0.52, h3)
-  well-suited for biochemical and genetic work⟦.⟧  →   mathematical modeling.⟪ Although⟫ budding  (0.19, h3)
- 't know how I did that. haha⟦ So⟧  →   questions for your nominees.⏎So⟪ here⟫ goes  (0.53, h3)
-  in the centers of most galaxies. In⟦ particular⟧  →   its interaction with other matter.⟪ Astr⟫onom  (0.10, h3)
-  usually through bleeding and swelling of brain tissue⟦.⏎⏎⟧  →   can have long term consequences.⏎⏎⟪An⟫oxic  (0.37, h3)

#### L4 kv1 c108 (head h3) — work 0.022, rate 0.000 | cos(k, init)=0.02, cos(q, init)=-0.03, cos(k, q)=-0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  pots · opoulos · plants · loops ·  Mol ·  nod ·  Bott · /cloud  *(init:  examinations ·  corpus ·  pee ·  mistakes ·  babies)*
- `key S_z`: opoulos · loops · .Popen · plants · /cloud ·  pun ·  pots ·  Lips  *(init: _suite · quotes · _summary ·  corpus ·  pee)*
- `key R`: amon · inski ·  the · nas ·  these · want · n · athon  *(init:  mour · ilyn · ker ·  Vs · ока)*
- `key R_z`: amon · want ·  the · inski ·  this ·  in ·  wanting ·  these  *(init:  while ·  mour ·  ker · ker ·  WHILE)*
- `query S`: /ar · ARI ·  Ar · -ar · _fr · ERA ·  Ari · Ar  *(init:  dataset ·  datasets ·  completed · -office · 902)*
- `query S_z`: /ar · _fr · ARI · ari ·  Argentine · -ar · ERA · iere  *(init:  issu ·  fallout · isol ·  isolated · opl)*
- `query R`: Minor · minor · uld · /components · ical ·  \u200b\u200b · usto · rible  *(init: DOI · inar · chas · unker · Mal)*
- `query R_z`: Minor · /components · minor · ANDARD · -engine · rible ·  prin · _minor  *(init:  PI ·  bourgeois · aking · Abr · Mal)*

**Top keys:**

-  evaluate responses. The guide addresses tourist crimes committed in⟪ the⟫ United States
-  as the main source of our country’s food.⟪ The⟫ norm for
- 's not exactly an insane argument. In fact,⟪ the⟫ argument has
-  that the result accurately reflects your company’s worth.⏎⏎⟪The⟫ most suitable
-  to ensure an increase in value or economic efficiency for⟪ the⟫ company.
-  mooch off others or the government. However,⟪ the⟫ church of
-  synch is complete, create a new account for⟪ the⟫ target server
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- How it works?⏎⏎⏎the price movement direction⟦⏎⏎⏎⟧  →   seconds⏎⏎How it works?⏎⏎⏎⟪the⟫ price  (0.69, h3)
- , efficiency, and collaboration. We adopted⟦ strategic⟧  →   But over time, our strategic⟪ objectives⟫ broad  (0.82, h3)
-  to earn cryptocurrencies, firewood.⏎⏎⏎2⟦.⟧  →   they are cryptocurrencies.⏎⏎1.⟪ What⟫ is  (0.97, h3)
-  ... " -- John 3:3⟦⏎⏎⟧  →  ians 3:10⏎⏎⟪This⟫ passage  (0.49, h3)
-  them into quasi-governmental agencies.⏎⏎And⟦ if⟧  →   of speech protection would be if⟪ the⟫ NBA  (0.40, h3)
-  the patron saint of misogynists⏎⏎This⟦ article⟧  →  17, 2013⏎⏎⟪G⟫and  (0.62, h3)

### L4 kv2

#### L4 kv2 c121 (head h4) — work 0.034, rate 0.000 | cos(k, init)=-0.12, cos(q, init)=0.01, cos(k, q)=-0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  inventions · .Results · som ·  simulations ·  Servers · 函数 ·  suggestions · ByteArray  *(init: 871 · 400 · 390 · 413 ·  thousands)*
- `key S_z`: dic · .Results · 函数 · ByteArray · 串 ·  arrows ·  Encoder · scopy  *(init:  thousands ·  thousand · 400 · 871 · million)*
- `key R`:  the ·  from ·  each ·  against · amon · , ·  when · -based  *(init: irl · /qu · /lists · ilen ·  fit)*
- `key R_z`:  the ·  from ·  when ·  at ·  each ·  against ·  based · -based  *(init: /qu · irl ·  AV ·  AVG ·  fit)*
- `query S`:                                            · \\",\\" · 608 ·                                                      · \t\t      · $", · \t\t\t\t\t\t\t ·  "*",  *(init: (size · (limit ·  Size ·  biggest ·  size)*
- `query S_z`:  "*", · \t\t\t\t\t\t\t\t\t\t\t · \t\t      ·                                            ·  qué ·                              · \t\t\t\t\t\t\t · _SPE  *(init: .isfile · (size · (limit ·  Celebrity ·  Size)*
- `query R`: indo · zano · /document · chia · velope · edx ·  Minority ·  convertible  *(init: streams · allah · ines · land ·  exceeded)*
- `query R_z`: zano · edx · .uri ·  Minority · indo · velope ·  legally · /document  *(init:  bomb ·  exceeds · streams · /device ·  exploded)*

**Top keys:**

-  as the main source of our country’s food.⟪ The⟫ norm for
-  mass if sufficiently compressed would become a black hole.⟪ The⟫ Sun would
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  is a sure check for this kind of material.⟪ The⟫ higher the
- atory tariffs on $3 billion of US imports.⟪ The⟫ list covers
-  events, such as heat waves and droughts.⟪ The⟫ new investigation
-  is part of the Liliaceae family.⟪ The⟫ orchid
- One’s perspective determines how they view the world.⟪ The⟫ speaker or

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  young woman with Williams syndrome, which causes⟦ some⟧  →   A charismatic young woman with Williams⟪ syndrome⟫,  (0.48, h4)
-  had 40 server handler threads. server⟦Threads⟧  →   generated by the profiler. server⟪Threads⟫40  (0.22, h5)
-  houses is the fact that they can enable⟦ you⟧  →   do think solar energy and tiny⟪ houses⟫ go  (0.30, h4)
-  biggest difference between EA and Activision.⟦ Given⟧  →   difference between EA and Activision⟪.⟫ Given  (0.27, h4)
- urenai⏎⏎As it’s the group⟦’s⟧  →  ai⏎⏎As it’s the⟪ group⟫’s  (0.24, h4)
- .⏎⏎EID Johnson JR. Escher⟦ich⟧  →  7⏎⏎⏎Escherichia⟪ coli⟫ Cluster  (0.50, h4)

#### L4 kv2 c81 (head h5) — work 0.031, rate 0.000 | cos(k, init)=0.04, cos(q, init)=0.00, cos(k, q)=-0.15

**Lens reads (trained; init in parentheses):**

- `key S`: accumulator · _neurons · favicon · .instrument · (''). ·  FileSystem · copies · /Product  *(init: Third ·  III ·  Third · Three ·  Three)*
- `key S_z`: .instrument · favicon ·  FileSystem · ApiKey · _neurons · _DELTA · sitemap · /Product  *(init: 3 · Third ·  III ·  Third ·  third)*
- `key R`: ateur · dea · atrice · tick · s · nas ·  Rounds · nen  *(init: rd · -quarters ·  ContentView · lle · .amazonaws)*
- `key R_z`: ateur · tick · 767 · estring ·  Rounds ·  chops ·  Throws ·  python  *(init: rd · -quarters ·  ContentView · lle · .amazonaws)*
- `query S`:  bicycles ·  trendy ·  pleasures ·  bicycle ·  babys ·  bridges ·  cyclist ·  shy  *(init:  Daly · Toyota ·  CBD · _two ·  Toyota)*
- `query S_z`:  babys ·  bicycles ·  cyclist ·  bridges ·  whore ·  bicycle ·  bicy ·  bystand  *(init:  Daly · 2 · Toyota ·  Toyota · _second)*
- `query R`: ail ·  Anyway · ots · anda · arsed · woke · reed · Anyway  *(init: nd · /apis · ACING · nds · usterity)*
- `query R_z`:  Anyway · ail · Anyway ·  moist · arsed · ots · andan · anda  *(init: nd · ACING · ран · acing · /generated)*

**Top keys:**

-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  as the main source of our country’s food.⟪ The⟫ norm for
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  whites in particular, help make a great cocktail.⟪ The⟫ main protein
-  one of the most prominent in exploiting human weaknesses.⟪ The⟫ modus
-  take to address the problem and to evaluate responses.⟪ The⟫ guide addresses

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  moths will lay more eggs in a⟦ favorable⟧  →  ⟪Act⟫ias  (0.08, h5)
- , four nits to pick:⏎⏎ ⟦ ⟧  →   nits to pick:⏎⏎ ⟪ ⟫1  (0.22, h4)
- ians can solve their problems, and the⟦ people⟧  →  ⟪Ay⟫iti  (0.51, h5)
-  being acquired by a larger company.Gu⟦ill⟧  →   save his furniture business.⏎⏎Gu⟪ill⟫ermo  (0.09, h5)
-  face lower sales in their biggest foreign market⟦.The⟧  →  , after the Dutch government gave⟪.A⟫ brief  (0.23, h5)
-  who would announce the end of dinner in⟦ the⟧  →   announce the end of dinner in⟪ the⟫ Shah  (0.14, h5)

#### L4 kv2 c98 (head h4) — work 0.023, rate 0.000 | cos(k, init)=0.05, cos(q, init)=-0.03, cos(k, q)=-0.39

**Lens reads (trained; init in parentheses):**

- `key S`: __, ·  certainly ·  Brick ·  Spart · ْ ·  Bout ·  north ·  Otto  *(init: .be ·  Being ·  being ·  ego · being)*
- `key S_z`:  Otto ·  Bout ·  Pais ·  Brick · __, ·  Ub · _nb · Clickable  *(init:  be · .be · bed ·  being ·  been)*
- `key R`: acie ·  to ·  distance ·  both · volent · cil ·  fur ·  head  *(init: itech · oded · leys · ptime · autiful)*
- `key R_z`:  to ·  head · acie ·  fur ·  distance ·  shape ·  ins ·  cycle  *(init: noticed ·  noticed ·  consciously · itech · 121)*
- `query S`: Ark · [{ ·  Rath ·                                                                              ·  eine · geom · MK ·  Princess  *(init:  delivery · .' ·  Task · .Dict · delivery)*
- `query S_z`: [{ · Ark · geom · ,None ·  https ·  eine ·  Rath ·  HDC  *(init: .Dict · .' · (Return · delivery · action)*
- `query R`:  [\n\n · ween ·  Relevant ·  granddaughter · foundland · .ud · plevel · anova  *(init: iver · :update · urable · ATO · ivery)*
- `query R_z`:  [\n\n ·  MyClass ·  Relevant ·  Grandma · _PLATFORM · .parents · _TOPIC · .relationship  *(init: urable · :update · (cv · iver ·  perfected)*

**Top keys:**

-  to any more risk than regular day-to-day living⟪.⏎⏎⟫Now that
-  a result, our perceptions are clouded by expectations⟪.⏎⏎⟫The customary
-  facts about sustainable fisheries and farmed seafood, etc⟪.⏎⏎⟫haag
- -year old Casey Blake, whose range continues to decline⟪.⏎⏎⟫Raf
-  to be that person they look up to". ⟪⏎⏎⟫Tru
-  insight. The patient gradually progresses toward dementia and paralysis⟪.⏎⏎⟫Pell
- ators and laser fibers are used through the working channels⟪.⏎⏎⟫Small stones
-  stages of their lives and as their activity level varies⟪.⏎⏎⟫A very

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .6 billion in debt and investors thanked⟦ ⟧  →   billion in debt and investors thanked⟪ ⟫them  (0.65, h5)
-  morning by a visual delusion, combined⟦ ⟧  →   a visual delusion, combined⟪ ⟫with  (0.93, h5)
-  ideas of being acquired by a larger company⟦.G⟧  →   able to save his furniture business⟪.⏎⏎⟫Gu  (0.50, h4)
-  first before trying an anti-inflammatory painkiller⟦.⏎⟧  →   coffee - a caffeine withdrawal headache⟪.⏎⟫You  (0.29, h4)
-  including biochemistry, genetics⟦ ⟧  →  ostasis, is achieved via⟪ ⟫balance  (0.24, h5)
-  dubbed “the natural Clomid,”⏎⟦   ⟧  →   “the natural Clomid,”⟪⏎⟫     (0.49, h5)

#### L4 kv2 c56 (head h4) — work 0.022, rate 0.000 | cos(k, init)=0.05, cos(q, init)=0.21, cos(k, q)=-0.61

**Lens reads (trained; init in parentheses):**

- `key S`: .Country · 尔 · Alabama ·  conqu · toDouble ·  Mexicans · Different ·  secs  *(init:  Interstate · Mine ·  MRI ·  I · myfile)*
- `key S_z`: .Country ·  secs · .servers · .setType · ANTITY · ppers · 尔 · sterol  *(init:  I · I ·  Interstate ·  me · Mine)*
- `key R`: -\\ ·  merchants ·  з · .</ ·  piece ·  micro · \\', · Neighbors  *(init: oker · alle ·  anom ·  comforts ·  provisional)*
- `key R_z`:  з ·  merchants · .</ · -\\ ·  marketed ·  recognize ·  mic ·  minus  *(init:  anom ·  upholstery · oker ·  provisional ·  bourgeois)*
- `query S`: .\n\n\n\n\n\n\n\n\n\n · .''\n\n · -guide ·  repost · _arrow ·  -------------------------------------------------------------------------\n · ****\n ·  ----------------------------------------------------------------------\n  *(init:  Becky ·  🙂\n\n ·  Checklist ·  knee · ...\r\n)*
- `query S_z`: _arrow · Showing ·  Posted · -guide · _hover ·  pprint ·  -------------------------------------------------------------------------\n ·  disponible  *(init: Showing ·  knee · _box · ...\r\n · ...\\)*
- `query R`: \xa0 ·  Blog · urname ·  bibli · \xa0\n · rio ·  bibliography ·  Bibli  *(init: atts · acie ·  semp · iet · afs)*
- `query R_z`:  bibli ·  Blog · urname ·  grap ·  bibliography ·  blogger ·  hashtags ·  Bibli  *(init: iet · atts ·  semp ·  colle · acie)*

**Top keys:**

-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
-  Peacock, Esq. on April 29⟪,⟫ 201
-  by: Aoitenshi⏎⏎« Prev Chapter⟪ ¦⟫ Main Page
-  Shiritsu Ebisu Chuugaku — solarblade⟪ @⟫ 6
- , 2019, last accessed July 7⟪,⟫ 202
- ite This Article⏎⏎⏎Highlight and copy the desired format⟪.⏎⏎⟫EID
- 9463776_afe945920c_b (⟪1⟫)⏎⏎I
- :Maple Leaf Hell⏎⏎12,202pages⟪ on⟫⏎this

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  article⏎  • Show author(s)⟦ (⟧  →    • Show author(s)⟪ (⟫202  (0.15, h4)
- forecasting/⏎⏎Other suggestions?⏎⏎share¦⟦im⟧  →  ing/⏎⏎Other suggestions?⏎⏎share⟪¦⟫im  (0.21, h4)
-  4 '09 at 19:⟦10⟧  →   in advanced!!⏎⏎share¦im⟪prove⟫ this  (0.16, h4)
-  you, Indian Idol!⏎⏎⏎megan said⟦...⏎⏎⟧  →   Indian Idol!⏎⏎⏎megan said⟪...⏎⏎⟫i  (0.50, h4)
-  his philosophy.⏎⏎⏎anilkurup said⟦...⏎⏎⟧  →  .⏎⏎⏎anilkurup said⟪...⏎⏎⟫The  (0.55, h4)
- , such as calling foreign. will be⟦ updated⟧  →   war Us china trade war start⟪.⏎⏎⟫Us  (0.23, h4)

### L4 kv3

#### L4 kv3 c115 (head h6) — work 0.031, rate 0.000 | cos(k, init)=-0.23, cos(q, init)=0.20, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  tent ·  Principle ·  principle ·  perhaps ·  Tent ·  Probably ·  probably ·  Perhaps  *(init: yro · ryn · .checkBox · (serializer ·  Stamina)*
- `key S_z`:  eius ·  Toe ·  Sign · text ·  tent ·  Lose ·  Principle · bard  *(init: yro · ighter ·  Stamina · [df · (serializer)*
- `key R`: fully ·  \\' ·  on ·  that · tero ·  top · lessly · ét  *(init: ерж · qid · plural · Than ·  Ere)*
- `key R_z`:  that ·  on ·  \\' ·  to ·  sub ·  top ·  through · tero  *(init: qid ·  Shar · Gender ·  harmon ·  republican)*
- `query S`:  -*-\n · 903 · nestjs ·  LoginForm · "]= · ']= · bcrypt ·  Definitions  *(init: .Inf · (TreeNode · _RS · :\n\n\n\n\n\n · :]:\n)*
- `query S_z`: -Requested · nestjs ·  -*-\n · 903 · ']= · "]= · ONGODB · .pyplot  *(init: ussia · .Tasks · 036 · +": ·  {{{)*
- `query R`: лат ·  inne · urr ·  REQ · aje ·  América ·  Lei · ALES  *(init: wert · forgettable · lland ·  congratulations · aroo)*
- `query R_z`: лат ·  REQ ·  inne · aje ·  América · urr ·  Lei ·  Moore  *(init: ombre ·  numerator · 839 ·  pomp · forgettable)*

**Top keys:**

-  to any more risk than regular day-to-day living⟪.⏎⏎⟫Now that
-  a result, our perceptions are clouded by expectations⟪.⏎⏎⟫The customary
-  for the party yet. Eventually I just gave up⟪.⏎⏎⟫Playing games
-  US forces to operate from bases in the two countries⟪.⏎⏎⟫Venez
- -year old Casey Blake, whose range continues to decline⟪.⏎⏎⟫Raf
- , it's not provable using this specific reference⟪.⏎⏎⟫3)
-  of them did) with bumping the share value⟪.⏎⏎⟫Viv
- + parent company decided to shut down Google+ entirely⟪.⏎⏎⟫Overall,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎Instant payments⏎⏎High density environments Their⟦ person⟧  →   payments⏎⏎High density environments Their⟪ person⟫-  (0.41, h6)
- ⏎    5020 Bergen⏎⏎pro⟦te⟧  →   5020 Bergen⏎⏎pro⟪te⟫ome  (0.58, h6)
- Find a Lawyer⏎⏎More Options⏎⏎Donald⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.93, h6)
-  a living off of fishing seems to be⟦ an⟧  →  Making a living off of fishing⟪ seems⟫ to  (0.53, h6)
-  times as long to finish this one as⟦ it⟧  →   the series. This book dragged⟪ on⟫ and  (0.12, h6)
-  quite a few "Calls dropped" messages⟦ in⟧  →   cluster and measuring namenode⟪ performance⟫.  (0.16, h6)

#### L4 kv3 c20 (head h7) — work 0.030, rate 0.000 | cos(k, init)=-0.08, cos(q, init)=0.37, cos(k, q)=-0.63

**Lens reads (trained; init in parentheses):**

- `key S`: .Country · >Login · 输 · .temperature ·  diamonds · .threshold · .pin · .crypto  *(init:  risk · ARAM · Josh ·  risking ·  Josh)*
- `key S_z`: .Country · .pin · 输 · .threshold · .xlabel · .temperature · KeyType · /boot  *(init: rief · ARAM ·  Skywalker · jandro ·  risk)*
- `key R`:  ".\n · atab · ErrorException · zew ·  "-"\n · .Unknown · lav · azon  *(init:  Alam ·  his ·  son ·  himself ·  proph)*
- `key R_z`:  ".\n · .Unknown · jquery ·  .\n ·  fv ·  vc ·  ErrorHandler · come  *(init:  son ·  proph · .Produ ·  Alam ·  Al)*
- `query S`:  recently · Our ·  filmmaker ·  Our · Recently ·  herein ·  authors ·  advice  *(init: His ·  Teaching ·  His · He · analysis)*
- `query S_z`:  herein ·  filmmaker · elves ·  recently · Recently ·  artikel ·  authors · Our  *(init:  His · >` ·  Teaching ·  saya ·  Satoshi)*
- `query R`:  myself ·  presently ·  my ·  Professor ·  herein ·  Thesis · _blog · itches  *(init: .linkedin · jal · project · herit · jah)*
- `query R_z`: _blog ·  Professor ·  Thesis ·  presently ·  herein ·  fortunate · -blog ·  myself  *(init: _projects · CLIENT · Clients · Sketch · /projects)*

**Top keys:**

-  were also suggested to check their bank and credit card⟪ records⟫ for possible
- ing to make reference to the supports that structure its⟪ base⟫. When
-  for Haiti⏎⏎By Peter J. Wampler⟪,⟫ PhD⏎
-  Things People Don't Get⏎⏎By William Peacock⟪,⟫ Esq
-  rather than go through all the nitty gritty,⟪ I⟫ want to
-  adapt, said Ana Vicedo-Cabrera⟪,⟫ the first
- Follicle-stimulating hormone) followed⟪ by⟫ LH (
-  Ronald W. Glensor & Kenneth J. Peak⟪⏎⏎⟫The Problem

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 18, as the scientists wrote in the⟦ study⟧  →  , according to alarming new research⟪ published⟫ in  (0.19, h7)
-  as well as desserts," Tristano⟦ says⟧  →   executive vice president at Technomic⟪.⟫ "  (0.19, h7)
-  proteostasis. To answer these questions⟦ we⟧  →  asis failure. ⏎⏎My⟪ group⟫ is  (0.37, h7)
- .⏎⏎The review by Maier et al⟦ provides⟧  →   review by Maier et al⟪ provides⟫ a  (0.44, h7)
-  already have their own lock. My proposal⟦ is⟧  →  1860 seconds.⏎⏎      My⟪ proposal⟫ is  (0.19, h7)
- -difference-forecasting/⏎⏎Other suggestions⟦?⏎⏎⟧  →  -forecasting/⏎⏎Other suggestions⟪?⏎⏎⟫share  (0.43, h7)

#### L4 kv3 c100 (head h7) — work 0.030, rate 0.000 | cos(k, init)=0.03, cos(q, init)=-0.19, cos(k, q)=-0.28

**Lens reads (trained; init in parentheses):**

- `key S`:  (_, ·  Greater ·  scient · _spi · ْ ·  NUMBER ·  MediaPlayer · \tto  *(init:  marches ·  mitochondrial · ARED · ivalence ·  spectrum)*
- `key S_z`:  REGARD · _spi · ClientId ·  :, ·  (_, ·  scient · _load · .forName  *(init: ARED ·  marches · ivalence · expand ·  dich)*
- `key R`:  se · acle · .RadioButton ·  \\' ·  fibre ·  bases · ilate · hev  *(init: egal · ates ·  ;\n\n\n ·  Peel ·  multipart)*
- `key R_z`:  assert ·  \\' ·  se · .RadioButton · =\\" ·  ballistic ·  fibre ·  outs  *(init:  ellipt · ates ·  upwards ·  ;\n\n\n ·  Peel)*
- `query S`: !"\n · ))] · ."). · !.\n\n · !"\n\n · .”\n · )"\n\n · -focused  *(init: (Menu · rement · .Non · -Line · DateTime)*
- `query S_z`: :bold · _scope · !"\n · ))] · ."). · -focused · .”\n · ."\n  *(init: rement · (Menu · .Non · -Line ·  ParseException)*
- `query R`:  consolid · FFE · \xa0\xa0\xa0\xa0\xa0\xa0\xa0 · BAR · atory ·  Mass ·  Business · omb  *(init:  formats · eway · ulu · oru · uri)*
- `query R_z`: BAR ·  consolid · ,args ·  hamstring ·  hesitant ·  Chains ·  Muscle · .mass  *(init:  formats · eway ·  accompanied · avourite ·  deb)*

**Top keys:**

-  This keeps their attention strong and receptive to your content⟪.⏎⏎⟫As a
-  of them did) with bumping the share value⟪.⏎⏎⟫Viv
-  fluids a day. Not all caffeinated of course⟪.⏎⏎⟫nothing like
-  to any more risk than regular day-to-day living⟪.⏎⏎⟫Now that
- -year old Casey Blake, whose range continues to decline⟪.⏎⏎⟫Raf
-  Definitely their worst A-side after becoming major for sure⟪.⏎⏎⟫3.
-  insight. The patient gradually progresses toward dementia and paralysis⟪.⏎⏎⟫Pell
-  US forces to operate from bases in the two countries⟪.⏎⏎⟫Venez

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of the flower that holds the pollen.⏎⏎⏎⟦   ⟧  →   each other and from other flowers⟪.⏎⏎⟫     (0.20, h7)
- , how do we get it there?⏎⟦ ⟧  →   ecosystem.⏎⏎Ask the Following Questions⟪:⏎⏎⟫   (0.83, h7)
- , since hockey is played on ice.⏎⟦ ⟧  →  , four nits to pick⟪:⏎⏎⟫   (0.66, h7)
- : So where do you see growth happening⟦?⏎⏎⏎⟧  →   Editor/Tobacco, CSP⟪⏎⏎⟫Jim  (0.28, h7)
-  companies direct costs would decrease significantly.⏎⏎Overall⟦,⟧  →   able to save his furniture business⟪.⏎⏎⟫Gu  (0.24, h7)
-  This helps you to communicate on mutual ground⟦.⏎⏎⟧  →  Next Article: Ethics in Communication⟪⏎⏎⟫Back  (0.14, h7)

#### L4 kv3 c36 (head h7) — work 0.025, rate 0.000 | cos(k, init)=0.05, cos(q, init)=0.13, cos(k, q)=-0.63

**Lens reads (trained; init in parentheses):**

- `key S`:  controlling · .Country ·  timid · role · touch ·  Diameter ·  chor · cision  *(init:  Instead · ']> · Instead ·  suggested ·  drastic)*
- `key S_z`: .Country · cision · ANTITY · role · sterol · touch ·  Diameter · Controllers  *(init: ']> · Instead ·  Instead ·  undone ·  Tumblr)*
- `key R`: ajaran · еж · borne ·  against · ome ·  banking ·  forg · ationally  *(init:  Mercury · ars ·  users · :? ·  Rectangle)*
- `key R_z`: ajaran · \\f ·  banking ·  pen · еж ·  avoidance · bucket ·  aware  *(init:  Mercury ·  Rectangle ·  users · :? · -office)*
- `query S`:  YOU ·  NEWS ·  😉\n\n ·  🙂\n\n ·  awesome ·  repost · _RESULTS ·  Posted  *(init: !"\n · !")\n · !'\n · .')\n\n · !')\n)*
- `query S_z`:  Posted · _RESULTS · _hover ·  NEWS ·  YOU ·  repost ·  Links · _SHOW  *(init: recipes · likes · !"\n · !'\n · !")\n)*
- `query R`:  posts · your ·  Blog ·  posting ·  your ·  posted ·  Your · #  *(init: mina · nde · mine ·  Wich ·  Formatting)*
- `query R_z`:  posts ·  posting ·  Blog ·  posted ·  topics · your ·  hashtags · #  *(init:  Mutable ·  GMT ·  Crafting ·  homemade ·  bella)*

**Top keys:**

- ai January 19, 2013⏎⏎Filed⟪ under⟫: Shir
-  by: Aoitenshi⏎⏎« Prev Chapter⟪ ¦⟫ Main Page
-  legal issue and/or a location⏎⏎Find a Lawyer⟪⏎⏎⟫More Options
-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
-  211 Oct / Nov 2009⏎⏎Pin⟪ It⟫⏎⏎FR
-  II⏎⏎Joeyray's Bar⏎Prev ⟪1⟫ 4
- ing/⏎⏎Other suggestions?⏎⏎share¦improve this⟪ question⟫⏎Care
- .⏎⏎Thanks in advanced!!⏎⏎share¦improve this⟪ question⟫⏎⏎9

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you, Indian Idol!⏎⏎⏎megan said⟦...⏎⏎⟧  →   Indian Idol!⏎⏎⏎megan said⟪...⏎⏎⟫i  (0.36, h7)
- , such as calling foreign. will be⟦ updated⟧  →   as calling foreign. will be⟪ updated⟫ as  (0.64, h7)
-  this answer⏎I upvoted this⟦ answer⟧  →  !!⏎⏎share¦improve this⟪ question⟫⏎⏎  (0.15, h7)
-  Compartmentalization⏎⏎Academic article⟦⏎⟧  →  omedical applications.⏎⏎In the News⟪⏎⏎⟫How  (0.72, h7)
-  transit.⏎⏎Some common manifestations of ด⟦ู⟧  →  Some common manifestations of ด⟪ู⟫ด  (0.67, h7)
-  you need, at what frequency.⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.29, h7)

### L4 kv4

#### L4 kv4 c73 (head h8) — work 0.016, rate 0.000 | cos(k, init)=0.01, cos(q, init)=0.01, cos(k, q)=-0.46

**Lens reads (trained; init in parentheses):**

- `key S`: 558 ·  Exec · .arr · Leg · -prop ·  imm · 148 · 156  *(init:  community ·  complex ·  communities ·  confess · Lou)*
- `key S_z`:  Exec · .arr · Leg · 558 ·  imm · Gener · -prop ·  Leg  *(init:  confess ·  Legion ·  community ·  Advance ·  legion)*
- `key R`: agle · amon · -phase ·  the · n · ular ·  this · this  *(init:  Meanwhile · \ufeff\n\n · iline · ired · etti)*
- `key R_z`: -phase ·  this · ular · agle · this ·  the · n · amon  *(init: \ufeff\n\n · etti ·  Meanwhile ·  happy ·  Our)*
- `query S`:  ninth ·  QA · 92 ·  nine ·  QT ·  qa · qd ·  q  *(init:  forest · 49 ·  Marsh ·  wilderness ·  drastic)*
- `query S_z`:  qa ·  QA ·  autos ·  QT ·  quartz ·  seq ·  ninth · qd  *(init:  Marsh · Drug ·  wilderness · 49 ·  marsh)*
- `query R`: phe ·  loft ·  remark ·  finishing ·  quo · ee · /qt ·  kitty  *(init: etti · y · nut · oo · tie)*
- `query R_z`: phe ·  remark · /qt ·  remind · .q ·  kitty ·  Ne ·  finishing  *(init: etti · Eastern ·  assertFalse · Ass · -n)*

**Top keys:**

-  synch is complete, create a new account for⟪ the⟫ target server
-  most ideal choice where you can get modest arrangements for⟪ the⟫ materials that
- , A COMMAND! An evil ⏎      command from⟪ the⟫ epitim
-  in 2009. As an active user of⟪ the⟫ site,
-  that bravado you'll bring out unwanted attention from⟪ the⟫ higher ups
-  and go over and talk and what not, in⟪ the⟫ middle of
-  would be easy to promise a solution to that in⟪ the⟫ context of
-  the program students will be eligible to be enrolled in⟪ the⟫ regular Canadian

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  pre and post party, and everyone knew⟦ the⟧  →   post party, and everyone knew⟪ the⟫ start  (0.98, h8)
-  wouldn't agree. I know I'm⟦ the⟧  →   agree. I know I'm⟪ the⟫ minority  (0.99, h8)
-  of fishing seems to be an occupation of⟦ the⟧  →   seems to be an occupation of⟪ the⟫ past  (0.99, h8)
-  where the art of love-making was declared⟦ the⟧  →   art of love-making was declared⟪ the⟫ revelation  (1.00, h8)
-  health issues. While he's been on⟦ the⟧  →  . While he's been on⟪ the⟫ DL  (0.98, h8)
- ; the posterior zone is referred to as⟦ the⟧  →   posterior zone is referred to as⟪ the⟫ posterior  (0.73, h8)

#### L4 kv4 c14 (head h8) — work 0.014, rate 0.000 | cos(k, init)=0.06, cos(q, init)=-0.02, cos(k, q)=-0.72

**Lens reads (trained; init in parentheses):**

- `key S`:  location ·  development ·  element ·  elements ·  connection ·  Program ·  implementation ·  process  *(init: ulan · 466 · :result · 134 · 166)*
- `key S_z`:  element · element ·  elements ·  present ·  Element · Process ·  location · .COM  *(init: ulan · abler · :result · eref ·  there)*
- `key R`: isons · ials ·  physical ·  physically ·  Physical · ibri ·  practical · Physical  *(init: せ · arb · uilder ·  Sabha ·  Nak)*
- `key R_z`: 流 ·  physical ·  physically · isons ·  practical ·  saturation · ials ·  Physical  *(init:  Nak · arb · oleans · .plan ·  negotiate)*
- `query S`:  mush ·  drones ·  shoppers ·  Sne ·  puff ·  shr ·  Mush ·  drip  *(init:  rare · erner · urar · there · 166)*
- `query S_z`:  mush ·  Sne ·  drones ·  drip ·  fizz ·  puff · bish ·  nag  *(init: there · irl · arer · urar · eref)*
- `query R`: ier · gle · yer · sters · iness · ши · igg · ka  *(init: pherd · ften · arb · ittle · vely)*
- `query R_z`: ier · ka · gle · sters ·  Shack · igg · éd · iness  *(init: pherd · ften · vely · hetto ·  trays)*

**Top keys:**

-  • Drill⏎⏎Total Cost: $140⏎⏎C⟪ubby⟫ inspiration⏎⏎
-  poem that Gandhi was anti Dalit and a sc⟪ound⟫rel.
-  best know cocktails that use eggs are flips, s⟪ours⟫ and eg
-  and "guru" or the dreaded "n⟪inja⟫." In
- . Put those two into the smoldering ca⟪uld⟫ron of
-  we might be just treating the symptoms, leaving the⟪ gaping⟫ wound untouched
-  seems to be an occupation of the past, of⟪ quaint⟫ island towns
-  sure.⏎⏎3. Hobo Brazil⏎⏎What a⟪ funky⟫ song this

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Gandhi was anti Dalit and a sc⟦ound⟧  →   anti Dalit and a sc⟪ound⟫rel  (0.97, h8)
- , and it's nowhere near as p⟦ith⟧  →   it's nowhere near as p⟪ith⟫y  (0.95, h8)
-  character haha. The female who is so⟦ clue⟧  →  . The female who is so⟪ clue⟫less  (0.99, h8)
-  that people should find work and not moo⟦ch⟧  →   should find work and not moo⟪ch⟫ off  (1.00, h8)
- . Your goal should involve informing, coax⟦ing⟧  →   goal should involve informing, coax⟪ing⟫ or  (0.97, h8)
- er, it goes into a land of⟦ mush⟧  →   it goes into a land of⟪ mush⟫.  (0.99, h8)

#### L4 kv4 c30 (head h8) — work 0.014, rate 0.000 | cos(k, init)=-0.00, cos(q, init)=0.02, cos(k, q)=-0.67

**Lens reads (trained; init in parentheses):**

- `key S`:  rest ·  always ·  simply ·  reint ·  simpl ·  sanct ·  scores ·  formulations  *(init:  video · \tsp · \tserver ·  Video ·  server)*
- `key S_z`: scores ·  compil · -host ·  sanct ·  scores ·  simpl ·  reint · capitalize  *(init: \tsp · \tU · seg · /V ·  video)*
- `key R`: hift ·  unanimous · lessly · ym ·  those · !: · ех ·  busy  *(init: ores · empt · CORD · ed ·  molest)*
- `key R_z`:  praise · ym ·  unanimous · hift ·  room ·  humanity · -room · ibilities  *(init: CORD · ores · empt · ook ·  molest)*
- `query S`:  California ·  NBA ·  Sweden ·  Israeli · \tB ·  Boston ·  Indians ·  Brazilian  *(init: SV · Serv ·  Serv ·  SV · seg)*
- `query S_z`: stellung ·  California ·  NBA ·  Confederate ·  Israeli ·  iPod ·  ruby ·  Boston  *(init:  SV · SV ·  Serv · Vs · Serv)*
- `query R`: IDS · 's ·  Noir · amic · illus · mid ·  utiliz ·  pied  *(init: aub · eting · enna · ed ·  Hundreds)*
- `query R_z`:  Noir ·  utiliz ·  dioxide ·  frustrated · 's ·  swing ·  Gro · -based  *(init: aub · eting · enna ·  comm ·  Hundreds)*

**Top keys:**

- ?⏎I can't pick just one. Anything by⟪ Kas⟫ie West
- 'm feeling good about a gun analogy. ⏎⏎⟪EA⟫ is a
- . R. (2007). Escherich⟪ia⟫ coli Cluster
-  propaganda and why we fall for it⏎⏎Reading through⟪ Ald⟫ous H
-  1999, Afghanistan and Libya. Currently,⟪ Canadian⟫ warplanes
- , and it remedies one of the major flaws of⟪ LinkedIn⟫.⏎⏎The
- als to each one of my points below courtesy of⟪ Ben⟫ Root from
-  had originally been used by other compilers, aside from⟪ QB⟫. It

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  earlier, Google identified a vulnerability in a⟦ Google⟧  →   Google identified a vulnerability in a⟪ Google⟫+  (0.62, h8)
-  different features and applications among them, being⟦ Bitcoin⟧  →   and applications among them, being⟪ Bitcoin⟫ and  (0.95, h8)
-  neighbors.⏎⏎    Believing that a strong⟦ Israel⟧  →      Believing that a strong⟪ Israel⟫ is  (0.58, h8)
-  quarter I pointed out the biggest difference between⟦ EA⟧  →   pointed out the biggest difference between⟪ EA⟫ and  (0.99, h8)
-  with satisfaction.⏎⏎This reminded me of K⟦.⟧  →  .⏎⏎This reminded me of K⟪.⟫ K  (0.84, h8)
-  under the Uranus transit. Therefore a⟦ Jupiter⟧  →   it look happy? Choose a⟪ Jupiter⟫ transit  (0.57, h8)

#### L4 kv4 c119 (head h8) — work 0.014, rate 0.000 | cos(k, init)=0.03, cos(q, init)=-0.06, cos(k, q)=-0.87

**Lens reads (trained; init in parentheses):**

- `key S`:  ch ·  th ·  pack · \tch · Z ·  z ·  Kn ·  sh  *(init:  By · By · .By ·  Byrne · ュ)*
- `key S_z`:  mt · ld · ь · ms · Z · ts ·  z · \tch  *(init:  By ·  by · By · -by · .By)*
- `key R`: ings · sters · house · wig · up · fish · iness · ered  *(init: own · ots · ful · town · osto)*
- `key R_z`: sters · out · ings · mill · erville · erk · iest · up  *(init:  SL ·  Fol ·  gamma · town · Featured)*
- `query S`:  implementation ·  Implementation · implementation ·  representation · Implementation ·  verification ·  evolutionary ·  representative  *(init:  Byrne ·  resumes ·  By ·  Resp · _verts)*
- `query S_z`:  representative · experimental · representation ·  representation · Experimental ·  Experimental ·  implementation · production  *(init:  Byrne ·  by ·  resumes ·  By · rush)*
- `query R`: ally · antly · ary · ized · ist · ization · ations · aceous  *(init: ields · town · (es · quia · dit)*
- `query R_z`: antly · ally · aceous · ary · ized · ations · /con · ization  *(init:  tactics ·  intentional · olarity ·  popular · Nature)*

**Top keys:**

-  direct current (DC), stored in a high eff⟪eci⟫ency lithium
- " is an inadequate and misleading diagnosis."Disper⟪ceptions⟫ of unknown
-  stones and relief of the obstructed duct.⏎⏎Def⟪init⟫ive treatment
-  is necessary to improve specificity, thereby avoiding fruitless⟪ investigative⟫ efforts (
-  assembles in a cell.⏎⏎MOL222 ⟪Experimental⟫ Molecular Biology
- of communication) that members expect are called “con⟪ventions⟫”. Con
- , Beijing today March 23 announced plans for retali⟪atory⟫ tariffs on
- ? ⏎⏎Without a police presence–without an⟪ authoritative⟫, trained

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  (DC), stored in a high eff⟦eci⟧  →  ), stored in a high eff⟪eci⟫ency  (0.91, h8)
-  room. But it did not seem to⟦ dissip⟧  →   But it did not seem to⟪ dissip⟫ate  (1.00, h8)
- 't bet on it if it was a⟦ production⟧  →   on it if it was a⟪ production⟫ server  (0.98, h8)
- , we focused on examining the vari-⟦ ab⟧  →   focused on examining the vari-⟪ ab⟫les  (0.88, h8)
-  Is the process for gathering data aligned with⟦ operational⟧  →   process for gathering data aligned with⟪ operational⟫ workflows  (0.94, h8)
- u Malik narrowed his eyes - deep in⟦ concentration⟧  →   narrowed his eyes - deep in⟪ concentration⟫ about  (1.00, h8)

### L4 kv5

#### L4 kv5 c23 (head h10) — work 0.020, rate 0.000 | cos(k, init)=-0.08, cos(q, init)=0.12, cos(k, q)=-0.31

**Lens reads (trained; init in parentheses):**

- `key S`: /print · llib · (''). · .GetEnumerator ·  brilliance · /full · asename · accumulator  *(init:  adjustments ·  change ·  changes ·  Change ·  adjust)*
- `key S_z`: .GetEnumerator · /full · asename · .instrument · llib · urlencode · favicon · sitemap  *(init:  change ·  adjustments ·  Change ·  changes · -change)*
- `key R`:  vs · ateur · s ·  versus · atrice · own ·  chops ·  amis  *(init: /add · /change ·  resh · /remove ·  redesign)*
- `key R_z`:  vs · ateur ·  chops ·  amis · 串 · 767 · ational ·  versus  *(init: /add ·  resh ·  inplace · Percent ·  radically)*
- `query S`:  differed ·  recieved ·  Saudi ·  spatial ·  intra ·  stated ·  lacked ·  disputed  *(init:  adjust ·  revised ·  adjusted ·  adjusting ·  adjustments)*
- `query S_z`: した ·  hatte ·  recieved · _SUCCESS ·  differed ·  ACTIVE ·  Saudi · 显示  *(init:  adjusted ·  revised ·  adjust ·  adjusting ·  Adjust)*
- `query R`: \xa0\n · ”\n · "\n · в · ports ·  ".\n ·  or ·  reporting  *(init: /change · /add ·  drastic ·  drastically ·  newName)*
- `query R_z`: """\n · в · """\n\n · "))\n · GIS ·  remotely ·  satisf · */\n\n  *(init: /change ·  drastic ·  drastically · /add ·  newName)*

**Top keys:**

-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually
- 800 plus 600 ‘civilian’ contractors.⟪ The⟫ Palan
-  and costs while significantly increasing the amount of production.⟪ The⟫ initial costs
-  as the main source of our country’s food.⟪ The⟫ norm for
-  one of the most prominent in exploiting human weaknesses.⟪ The⟫ modus
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  we could face if emissions continue to grow unchecked.⏎⏎⟪The⟫ effects of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  change is killing humans around the world.⏎⏎⟦More⟧  →   killing humans around the world.⏎⏎⟪More⟫ than  (0.51, h10)
-  trying to capture is the weekly visit.⟦ You⟧  →   capture is the weekly visit.⟪ You⟫ have  (0.37, h10)
-  money⏎⏎Instant payments⏎⏎High density environments⟦ Their⟧  →  Instant payments⏎⏎High density environments⟪ Their⟫ person  (0.36, h10)
- ynamics and control of proteostasis⏎⏎⟦Each⟧  →  ⟪•⟫ E  (0.56, h10)
-  sell similar products at lower prices.⏎⏎In⟦ addition⟧  →   products at lower prices.⏎⏎In⟪ addition⟫,  (0.65, h10)
-  a pretty fairly clean, straightforward profile without⟦ a⟧  →   fairly clean, straightforward profile without⟪ a⟫ ton  (0.58, h10)

#### L4 kv5 c79 (head h11) — work 0.017, rate 0.000 | cos(k, init)=-0.20, cos(q, init)=0.13, cos(k, q)=-0.18

**Lens reads (trained; init in parentheses):**

- `key S`: accumulator · <Vertex · _neurons · _caps · (latitude · _DX · _allocation · _seqs  *(init:  consolation · ionage · _auc · .Boolean · ancement)*
- `key S_z`: uales · _DELTA · <Vertex · .experimental · _caps · acionales · _neurons · .setScale  *(init:  consolation · ancement · ionage · >(). ·  Prescott)*
- `key R`: ateur · itzer · atable · amas · awi · dea · nen · inski  *(init: iper · flowers ·  also ·  pred ·  achieved)*
- `key R_z`: ateur · 767 · itzer ·  invalidate ·  Throws · ernote · 618 · atable  *(init: iper · flowers ·  also ·  pred ·  is)*
- `query S`:  Opinion ·  spoof ·  amusing ·  cute ·  fun ·  funny ·  witty ·  nightlife  *(init: ,it · —it · -it ·  pervasive ·  harms)*
- `query S_z`:  Opinion ·  spoof ·  amusing ·  HuffPost ·  nightlife ·  cute ·  sitcom ·  jeder  *(init: ,it · swire · -it · —it · .scalar)*
- `query R`: inaire · aling ·  curves ·  partners ·  curve · inke · aled ·  cute  *(init:  dissertation ·  Study ·  study · study ·  Research)*
- `query R_z`:  comedian ·  curves · aling ·  Simpsons · criminal · inaire ·  cute ·  partners  *(init:  dissertation ·  romantic ·  study ·  iv · study)*

**Top keys:**

-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  as the main source of our country’s food.⟪ The⟫ norm for
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  Leaf Logo encrusted across his sternum.⟪ The⟫ microscopic media
-  take to address the problem and to evaluate responses.⟪ The⟫ guide addresses
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually
-  one of the most prominent in exploiting human weaknesses.⟪ The⟫ modus

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  how many different ways can the letters of⟦ the⟧  →   different ways can the letters of⟪ the⟫ word  (0.45, h11)
-  police because we want safety and justice.⟦ This⟧  →   we want safety and justice.⟪ This⟫ is  (0.26, h10)
- romptu Pepsi commercial for their #OutOf⟦The⟧  →   Pepsi commercial for their #OutOf⟪The⟫Blue  (0.41, h10)
-  keeping us awake at night, bubbles to⟦ the⟧  →   keeping us awake at night,⟪ bubbles⟫ to  (0.26, h10)
- ⏎⏎Total Cost: $140⏎⏎C⟦ubby⟧  →  ⟪Simple⟫ Adjustable  (0.39, h10)
-  talk about how to earn cryptocurrencies, fire⟦wood⟧  →  ⟪Earn⟫ money  (0.23, h10)

#### L4 kv5 c127 (head h11) — work 0.017, rate 0.000 | cos(k, init)=0.07, cos(q, init)=-0.07, cos(k, q)=-0.69

**Lens reads (trained; init in parentheses):**

- `key S`: PRINT ·  Coverage ·  ESPN ·  positioning ·  PLUS ·  Executive · Executive · VIEW  *(init: Second · だ · skb ·                 · .We)*
- `key S_z`: PRINT · verse · ecided ·  Desk · frontend ·  ESPN · VIEW ·  Coverage  *(init: だ ·                 · skb · ция · ccess)*
- `key R`:  Beat · aphael · rail ·  Swing ·  Wireless ·  swing · -invalid ·  Piano  *(init: oud · aidu ·  subsystem ·  issue · aims)*
- `key R_z`:  swing ·  disability ·  Disability ·  wireless · rail ·  wheelchair ·  Glasses · 电  *(init:  shipment ·  issue · /kg ·  issued ·  KM)*
- `query S`:  bacteria ·  microbial ·  microbes ·  agriculture ·  algae ·  Animal ·  bacterial ·  animal  *(init:  hij · _BUSY ·  readily ·  highways ·  requirement)*
- `query S_z`:  microbial · minecraft ·  famine ·  algae ·  bacteria ·  microbes ·  mushrooms ·  respawn  *(init:  hij · _BUSY ·  Hij ·  Gst · IZED)*
- `query R`:  food · Species ·  farmers ·  slaughter ·  fermentation ·  species ·  slaughtered ·  Species  *(init: aign · ochen ·  Tickets ·  tickets ·  ticket)*
- `query R_z`:  farmers ·  food ·  fermentation ·  livestock ·  slaughter ·  microbial ·  slaughtered ·  agricultural  *(init:  PP ·  tickets · ochen ·  ticket ·  Nach)*

**Top keys:**

-  the latter part of the Johnson administration in the late⟪ ⟫1960
-  your writing process.⏎⏎The objective of a business communicator⟪ is⟫ to help
- ZR/150, two of the more advanced metrics⟪ used⟫ for analyzing
- ya Isoflavones are derived from soya⟪ beans⟫. They
- pillars tend to wander around before finally settling on⟪ eating⟫ the particular
- agandsons2 prevent the escape of farmed⟪ fish⟫ into nearby
-  tips. Orchids may also grow from underground tub⟪ers⟫ and rh
-  its covert intelligence operations across the region and control natural⟪ resources⟫. The

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  – copper excess⏎Histadelia Py⟦rol⟧  →   excess⏎Histadelia Py⟪rol⟫uria  (0.63, h11)
-  intelligence operations across the region and control natural⟦ resources⟧  →   across the region and control natural⟪ resources⟫.  (0.69, h11)
- flavones are derived from soya⟦ beans⟧  →  avones are derived from so⟪ya⟫ beans  (0.31, h11)
-  humid hell, or wet and cool fungi⟦ growing⟧  →   hell, or wet and cool⟪ fungi⟫ growing  (0.88, h11)
-  the ocean and its ecology. As fish⟦ farming⟧  →   ocean and its ecology. As⟪ fish⟫ farming  (0.23, h11)
-  for nuclear pore complex biogenesis in S⟦.⟧  →   budding ye⟪ast⟫ and  (0.50, h11)

#### L4 kv5 c44 (head h11) — work 0.016, rate 0.000 | cos(k, init)=0.04, cos(q, init)=-0.06, cos(k, q)=-0.57

**Lens reads (trained; init in parentheses):**

- `key S`: .Country ·  smoked ·  possession ·  Tobacco · 尔 ·  batter · Alabama ·  tobacco  *(init:  arrested ·  jailed ·  prosecuted ·  incarceration ·  arrest)*
- `key S_z`: .Country ·  secs · ANTITY ·  derog ·  batter · cision · .setValue · infer  *(init:  arrested ·  prosecuted ·  jailed ·  accused ·  incarceration)*
- `key R`: -record · ,and · Neighbors · ache ·  recognition ·  record · zew ·  against  *(init: dia ·  forensic ·  traditional ·  FIFO ·  custody)*
- `key R_z`: ,and ·  stared ·  Bedrooms ·  recognize ·  merchants · .</ ·  recognition ·  minus  *(init:  forensic ·  criminal ·  traditional ·  custody ·  FIFO)*
- `query S`:  archives ·  Artikel ·  gratitude ·  Please ·  Este · <div ·  thanks ·  Patreon  *(init:  accused ·  Prosecutor ·  Arrest ·  Denied ·  prosecutor)*
- `query S_z`:  Artikel ·  archives ·  Patreon · <div ·  gratitude ·  pubb · .de · Submit  *(init:  Prosecutor ·  prosecutor ·  accused ·  Denied ·  Arrest)*
- `query R`:  Disqus ·  Newsletter ·  Blog · Я · nofollow · toc ·  Sponsor · Poster  *(init:  prisons ·  Prosec ·  forensic ·  prosec ·  courtroom)*
- `query R_z`:  Newsletter · Poster ·  Blog ·  Disqus ·  Thank · nofollow ·  Blogger ·  MLA  *(init:  prisons ·  jails ·  prison ·  criminal ·  forensic)*

**Top keys:**

-  Shiritsu Ebisu Chuugaku — solarblade⟪ @⟫ 6
- ing/⏎⏎Other suggestions?⏎⏎share¦improve this⟪ question⟫⏎Care
-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
-  Peacock, Esq. on April 29⟪,⟫ 201
- .⏎⏎Thanks in advanced!!⏎⏎share¦improve this⟪ question⟫⏎⏎9
-  by: Aoitenshi⏎⏎« Prev Chapter⟪ ¦⟫ Main Page
-  without any data loss.⏎⏎share¦improve this⟪ question⟫⏎⏎2
-  deviation of his philosophy.⏎⏎⏎anilkurup said⟪...⏎⏎⟫The allegation

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  answer⏎I upvoted this answer⟦,⟧  →  ⏎I upvoted this⟪ answer⟫,  (0.23, h11)
- , such as calling foreign. will be⟦ updated⟧  →   as calling foreign. will be⟪ updated⟫ as  (0.70, h10)
-  need, at what frequency.⏎⏎share¦⟦im⟧  →   at 12:14⏎⏎⟪1⟫ Answer  (0.09, h11)
-  the admin welcome message at the top of⟦ this⟧  →  no reactions⏎⏎comments (7⟪)⏎⏎⟫   (0.12, h11)
-  you, Indian Idol!⏎⏎⏎megan said⟦...⏎⏎⟧  →   Indian Idol!⏎⏎⏎megan said⟪...⏎⏎⟫i  (0.79, h10)
-  Ebisu Chuugaku — solarblade⟦ @⟧  →   a comment every so often <<⟪⏎⏎⟫Sh  (0.16, h11)

### L4 kv6

#### L4 kv6 c127 (head h13) — work 0.062, rate 0.000 | cos(k, init)=-0.06, cos(q, init)=0.16, cos(k, q)=-0.21

**Lens reads (trained; init in parentheses):**

- `key S`: urray ·  AE · entin · _ZERO ·  TOTAL ·  NW · _certificate ·  Administr  *(init:  HV ·  graphs · -event ·  Graph ·  ver)*
- `key S_z`: _certificate · _APPLICATION · urray ·  Tracker · :user · ,True ·  AE · _COUNTER  *(init:  HV · -event · graph ·  ver ·  hv)*
- `key R`: /OR · volent · ).' · o · .RadioButton · ерж · )[' ·  leave  *(init: aments · ity · entes · ample · aul)*
- `key R_z`: ).' ·  leave ·  sq ·  fuera · .RadioButton · volent · .Place ·  wre  *(init: aments ·  oud · arming · busters · aul)*
- `query S`:  Unique ·  unique ·  outbreak ·  urban ·  objectively ·  vulnerability ·  understandably ·  provocative  *(init: 36 ·  feeds ·  Fiber · ‘s ·  rivers)*
- `query S_z`:  outbreak ·  Unique ·  unique ·  weir ·  universally ·  provocative ·  vulnerability ·  unusually  *(init:  Fiber ·  feeds · 36 · .frames · essenger)*
- `query R`:  (** ·  (" ·  (> · bers · itive · :\n\n · elman ·  (“  *(init: main · .main · ör · ng · –\n\n)*
- `query R_z`:  (" · (z ·  (** · \n\n\n\n\n\n · itive ·  (> · bers ·  www  *(init: main · .main · ör · ng · OKEN)*

**Top keys:**

-  a result, our perceptions are clouded by expectations⟪.⏎⏎⟫The customary
-  to any more risk than regular day-to-day living⟪.⏎⏎⟫Now that
-  number of its holdings and a huge number of employees⟪.⏎⏎⟫It's
-  US forces to operate from bases in the two countries⟪.⏎⏎⟫Venez
-  all our appliances are designed to run on AC too⟪.⏎⏎⟫I realized
- s, if they could have very long legs underneath⟪.⏎⏎⟫I chose
-  I go back and scan the rest of their profiles⟪.⏎⏎⟫I agree
- -year old Casey Blake, whose range continues to decline⟪.⏎⏎⟫Raf

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  ease the pain in more people with headaches⟦.⏎⟧  →   coffee - a caffeine withdrawal headache⟪.⏎⟫You  (0.21, h13)
-  is a healthy way for your writing process⟦.⏎⏎⟧  →   strong and receptive to your content⟪.⏎⏎⟫As  (0.12, h13)
-  position as a leader in the furniture market⟦.⟧  →   able to save his furniture business⟪.⏎⏎⟫Gu  (0.16, h13)
- , designed for the new open source internet⟦.⏎⏎⟧  →   Bitcoin and Ethereum the most recognized⟪.⏎⏎⟫Meanwhile  (0.11, h13)
-  their lives and as their activity level varies⟦.⏎⏎⟧  →   and as their activity level varies⟪.⏎⏎⟫A  (0.33, h13)
-  objects as a possible astrophysical reality⟦.⏎⟧  →   holes of stellar mass or greater⟪.⏎⟫Objects  (0.19, h13)

#### L4 kv6 c125 (head h12) — work 0.038, rate 0.001 | cos(k, init)=0.21, cos(q, init)=-0.61, cos(k, q)=-0.78

**Lens reads (trained; init in parentheses):**

- `key S`: ))))\n\n ·  ])\n\n ·  )\r\n\r\n · )))\n\n · ANTE · ])):\n · ()")\n ·  })\n\n\n  *(init:  cumbersome ·  myriad ·  venture ·  commonplace ·  enormously)*
- `key S_z`: 在线 · .stdin · _BIN · ANTE · (ERR ·  ^= · )): · _MR  *(init:  cumbersome ·  myriad ·  commonplace ·  Eck ·  dames)*
- `key R`: ibles · orable · atable ·  esp ·  somebody · orary ·  ration · ib  *(init: ulous · dag ·  requisite · into ·  innoc)*
- `key R_z`: ibles ·  ration ·  esp · orable · patibility · ib · atable ·  h  *(init:  upward · ulous · dag · —but ·  requisite)*
- `query S`:  kinda ·  hopefully ·  mainly ·  largely ·  supposedly ·  weird ·  basically ·  presumably  *(init: ANTE · )))))\n · ))))\n\n · )))) · ")})*
- `query S_z`:  kinda ·  coined ·  shit ·  gonna ·  vaguely ·  admittedly ·  widely ·  hopefully  *(init: ANTE · _consum · inue · )))) · Dim)*
- `query R`: ikon ·  neighbourhood · iki · pong · atel · \\/ · deg ·  aff  *(init:  into · into ·  nonetheless ·  INTO · ed)*
- `query R_z`: (ag ·  aff · -inv ·  ag · deg · \tl · \x08 · \\/  *(init:  into · into ·  Ajax · —but ·  elsewhere)*

**Top keys:**

-  poet, Ms Meena Knadasamy. She⟪ alleged⟫ in the
-  Needs Example Energy Needs⏎You are very active Higher⟪ You⟫ are inactive
- .⏎⏎Q: So it's not about a where⟪ there⟫'s demand
-  genuine structure, and the better for you to save⟪ as⟫ they are
- y:⏎⏎The Tibetan term is shiné [shi⟪-ne⟫] (
-  casting"...and your point being? Just glimpsing⟪ over⟫ your link
-  pick:⏎⏎  1. For the love of⟪ pe⟫at,
-  analyze this terminology more thoroughly. We have come to⟪ talk⟫ about how

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  is quite sudden and feels like a col⟦ic⟧  →   sudden and feels like a col⟪ic⟫.  (0.62, h12)
- 0 1 4 Each location features⟦ a⟧  →  1 4 Each location features⟪ a⟫ schedule  (0.45, h12)
-  brokers org Peters and Ploog on⟦ the⟧  →   Peters and Ploog on⟪ the⟫ social  (0.48, h12)
-  proposal is to implement a finer grain locking⟦ model⟧  →   to implement a finer grain locking⟪ model⟫ in  (0.75, h12)
-  he⏎     enjoyed LET when he was⟦ five⟧  →       enjoyed LET when he was⟪ five⟫.  (0.73, h12)
- . raise important issues regarding molecular profiling as⟦ an⟧  →   important issues regarding molecular profiling as⟪ an⟫ epidemi  (0.73, h12)

#### L4 kv6 c74 (head h12) — work 0.037, rate 0.000 | cos(k, init)=0.04, cos(q, init)=0.62, cos(k, q)=-0.63

**Lens reads (trained; init in parentheses):**

- `key S`:  vaguely ·  largely ·  principally ·  ironically ·  weird ·  meaningless ·  mainly ·  presumably  *(init: .dequeue · _below ·  Maj · totalCount ·  startIndex)*
- `key S_z`:  vaguely ·  dope ·  prospective · mirror ·  weil ·  principally ·  approving ·  parti  *(init: _below · .dequeue ·  Maj · italize ·  Degrees)*
- `key R`: GRES · ROUT · &C ·  toolbox · ş · emachine ·  &\n ·  mét  *(init: ayo ·  SECOND · aye · leave · orra)*
- `key R_z`: GRES · .Source ·  mét · Accessor · Linked ·  unint ·  cognitive · emachine  *(init:  wen ·  SECOND · Democrats · ighter ·  Spend)*
- `query S`: ANTE ·  })\n\n\n · "}\n\n · ']))\n\n · "]\n\n · ()]\n\n · ")} · )]\n\n  *(init: Ans · ...">\n ·  ^= · )?$ · WARDED)*
- `query S_z`: ANTE · . · )"> · )][ · ?\n\n · 在线 · '])[ · .parametrize  *(init: WARDED · .setSelection · .dequeue · .xlabel · .parametrize)*
- `query R`:  corresponding · ihn · ajar ·  Aires ·  again ·  itself ·  myself · again  *(init: aidu ·  Candidates ·  candidates ·  careers ·  dogs)*
- `query R_z`:  corresponding · ihn · ajar ·  peptides · .middle ·  Aires · GING ·  hamburger  *(init:  aide ·  Candidates ·  candidates · aidu ·  careers)*

**Top keys:**

-  is greater than that of their assets alone.⏎⏎A⟪ val⟫uator determines
- . Despite having the interpretation from the Moon and Venus⟪ trans⟫its does
- 30 years and his sons have been working haag⟪and⟫sons4
- a Solar-Powered Tiny House⏎⏎Solar-Powered⟪ Tiny⟫ House⏎⏎
-  some develop underground stems called stolons. All⟪ l⟫ilies are
-  to $218,202. This possibility could regain⟪ Guill⟫ermo’s
- , everything about their profiles is suspect, including their⟪ End⟫orsements
-  do, and no harmful changes is determined. g⟪yn⟫o nipples

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- bellum controls our coordination and balance.⏎⏎⟦The⟧  →   stem(diancephalon).⏎⏎⟪The⟫ cortex  (0.16, h12)
-  not come home at night. You call⟦ the⟧  →   house next door. You call⟪ the⟫ police  (0.12, h12)
-  harmful changes is determined. gyno⟦ nipples⟧  →  .⏎⏎You should gyno⟪ nipples⟫ fat  (0.21, h12)
-  for a military base. Meanwhile, the⟦ US⟧  →   southeast of Lima, where the⟪ US⟫ is  (0.18, h12)
-  than that of their assets alone.⏎⏎A⟦ val⟧  →   of their assets alone.⏎⏎A⟪ val⟫uator  (0.29, h12)
- , because it's hard to find.⟦ Youtube⟧  →   a website that serves to replace⟪ Youtube⟫'s  (0.19, h12)

#### L4 kv6 c68 (head h12) — work 0.030, rate 0.000 | cos(k, init)=-0.07, cos(q, init)=-0.13, cos(k, q)=-0.45

**Lens reads (trained; init in parentheses):**

- `key S`:  integ · sass · suspend · Stub · _DURATION · agenta · kke · .vocab  *(init:  money ·  Money ·  Price · Price ·  funds)*
- `key S_z`: sass · Stub · .vocab · suspend ·  integ · agenta · .Dict · _BINDING  *(init:  Funds ·  funds · Price ·  money ·  Money)*
- `key R`:  these · these · ateur · note · this · inski ·  (** · nen  *(init: ishing · argon · qu · worth · ever)*
- `key R_z`: this ·  these · these · note · ateur · -length ·  admir ·  such  *(init: argon · qu ·  qu · writing · ishing)*
- `query S`:  simulator ·  Internet ·  Therefore · _file ·  automatic ·  automatically ·  separator ·  able  *(init:  Pay ·  cash · .Pay · Pay ·  Cash)*
- `query S_z`:  separator ·  automatic · _file ·  freezes ·  simulator · _FILE · .separator ·  Therefore  *(init:  $ · $ ·  Pay · Price ·  £)*
- `query R`: chan · acker · acters · ANCES ·  zab ·  foundations · actor · agus  *(init: smith · shake · house · bourg · houses)*
- `query R_z`: acker ·  zab · chan ·  foundations · (factor · ANCES · acters ·  mechanisms  *(init: smith · shake · verage · /kg · ########################################)*

**Top keys:**

-  evaluate responses. The guide addresses tourist crimes committed in⟪ the⟫ United States
-  Hitler, to explore the role modern communication plays in⟪ the⟫ spread of
-  would be easy to promise a solution to that in⟪ the⟫ context of
-  for disperceptions that cause schizophrenia is shown in⟪ the⟫ table below
-  would do.  I love how sung first in⟪ the⟫ song because
-  and open data, which brought value and purpose to⟪ the⟫ data—
-  symptom of a few of the violations that occurred in⟪ the⟫ body.
- ) and the Sanskrit is Shamatha. In⟪ the⟫ case of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and act independently. The totalitarian system in⟦ the⟧  →   It was the first dictatorship in⟪ the⟫ present  (0.34, h12)
-  the Raw Artist Dallas Season Opener at⟦ the⟧  →   performed his best set yet at⟪ the⟫ Raw  (0.33, h12)
-  present, and especially an obsessive concern with⟦ the⟧  →   with past, conceptualization about⟪ the⟫ present  (0.43, h12)
-  beside the road. You report it to⟦ the⟧  →  . You report the theft to⟪ the⟫ police  (0.32, h12)
-  I enjoyed the book, but I enjoyed⟦ the⟧  →  If I Stay. I enjoyed⟪ the⟫ book  (0.47, h12)
-  for a stadium nor favorable tax treatment for⟦ the⟧  →  -so-recent) lawsuit against⟪ the⟫ Seattle  (0.10, h12)

### L4 kv7

#### L4 kv7 c47 (head h14) — work 0.040, rate 0.000 | cos(k, init)=0.07, cos(q, init)=0.07, cos(k, q)=-0.40

**Lens reads (trained; init in parentheses):**

- `key S`: ِ · entin ·  (_, · _ZERO · _can · _schedule · Kent · ordin  *(init:  Dems ·  poder ·  sogar ·  yeah ·  Devils)*
- `key S_z`: ModelIndex · ِ ·  Bras · :user · _epoch · Inactive · _can · <style  *(init:  Dems ·  sogar ·  poder · Vote ·  Voter)*
- `key R`: ACLE · volent ·  sob · ).' ·  leave · )[' ·  se ·  integration  *(init:  Blues · ies · ords · ATO · osa)*
- `key R_z`:  leave · ).' · ACLE ·  magnet · _ov ·  sh ·  fuera ·  se  *(init: ע ·  known ·  gard ·  Blues · diag)*
- `query S`:  burgeoning · -grow ·  havoc ·  stronghold ·  inherent ·  bleak ·  precarious ·  essence  *(init: _ta · MISS · .constraint · .sms · _TIMESTAMP)*
- `query S_z`: -grow ·  havoc · eature ·  burgeoning ·  kommen ·  stronghold ·  outskirts ·  conseguir  *(init: .constraint · _ONLY · _TIMESTAMP · MISS · .ver)*
- `query R`: ?\n\n · rooms · ?"\n\n · holm · berg · ?!\n\n · .\n\n · rene  *(init:  also · aled · ugin · opus ·  neither)*
- `query R_z`: ?\n\n ·  Kim · ?"\n\n · berg · ?!\n\n · rooms · holm ·  aquí  *(init:  also · aled · ;& ·  intelligent ·  collided)*

**Top keys:**

-  to any more risk than regular day-to-day living⟪.⏎⏎⟫Now that
-  of them did) with bumping the share value⟪.⏎⏎⟫Viv
- -year old Casey Blake, whose range continues to decline⟪.⏎⏎⟫Raf
-  US forces to operate from bases in the two countries⟪.⏎⏎⟫Venez
-  conversation. This helps you to communicate on mutual ground⟪.⏎⏎⟫Preunder
- s, if they could have very long legs underneath⟪.⏎⏎⟫I chose
-  all our appliances are designed to run on AC too⟪.⏎⏎⟫I realized
-  I go back and scan the rest of their profiles⟪.⏎⏎⟫I agree

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of snow or a tempest, maybe⟦.⟧  →   for the materials that you need⟪.⏎⏎⟫House  (0.57, h14)
-  as salaries, utilities, taxes and insurance⟦.⟧  →   who were responsible for his troubles⟪.⏎⏎⟫The  (0.27, h14)
- -rated defensive right fielders in the game⟦.⟧  →  , whose range continues to decline⟪.⏎⏎⟫R  (0.19, h14)
-  first before trying an anti-inflammatory painkiller⟦.⏎⟧  →  ⟪This⟫   (0.32, h14)
-  well and not create false expectations through it⟦.⟧  →   strong and receptive to your content⟪.⏎⏎⟫As  (0.17, h14)
-  just walk away and learn from your mistakes⟦."⏎⟧  →   the direction of the news tower⟪.⏎⟫"  (0.15, h14)

#### L4 kv7 c0 (head h15) — work 0.028, rate 0.000 | cos(k, init)=0.00, cos(q, init)=0.03, cos(k, q)=-0.17

**Lens reads (trained; init in parentheses):**

- `key S`: ´s ·  increase ·  tent ·  Tent ·  increases ·  patients ·  principle ·  pure  *(init: rin · Consider · jav · squ · caf)*
- `key S_z`: Fade · _FILL ·  tent ·  Tent ·  cialis ·  ie ·  taper ·  increase  *(init: enery · blem · glas · Consider · GHz)*
- `key R`:  integration ·  top · ur ·  highest · o ·  every ·  everywhere ·  each  *(init:  or · 或 ·  oder · iras ·  else)*
- `key R_z`:  sub ·  on · -cr ·  top ·  integration ·  every ·  \\' ·  dumb  *(init:  or · ,[ · 或 · tif ·  oder)*
- `query S`: (\r\n ·  ",\n · (\n · \'",\n · ",\r\n · ("\n · ",\n · ;',\n  *(init:  If · If · "If · \tif · .If)*
- `query S_z`:  ",\n · (\n · (\r\n · ",\r\n · ?',\n · \'",\n · ;',\n · ,"\n  *(init: \tif ·  If · If ·  if · .If)*
- `query R`: izes · ieber · ampp · licate · ilib · )</ · llum · dad  *(init:  yourself ·  or ·  you ·  consider ·  your)*
- `query R_z`: izes · 631 · licate · -Based · fillna · Lab · ieber · ilib  *(init:  consider ·  or ·  decide · ?= ·  you)*

**Top keys:**

-  a result, our perceptions are clouded by expectations⟪.⏎⏎⟫The customary
- , it's not provable using this specific reference⟪.⏎⏎⟫3)
-  can be thrust into these bony structures causing injury⟪.⏎⏎⟫Types of
-  to manipulate their mobile device like a traditional TV remote⟪.⏎⏎⟫"Youtube
-  US forces to operate from bases in the two countries⟪.⏎⏎⟫Venez
-  to any more risk than regular day-to-day living⟪.⏎⏎⟫Now that
- s, if they could have very long legs underneath⟪.⏎⏎⟫I chose
-  I go back and scan the rest of their profiles⟪.⏎⏎⟫I agree

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  that IS tied to the series and is⟦ about⟧  →   tied to the series and is⟪ about⟫ Rock  (0.39, h15)
- og on the social behavior of squirrel monkeys⟦ with⟧  →   on the social behavior of squirrel⟪ monkeys⟫ with  (0.30, h15)
-  CPU the most are addStoredBlock()⟦ and⟧  →   the most are addStoredBlock⟪()⟫ and  (0.50, h15)
-  blamed the team's poor start on everything⟦ from⟧  →   team's poor start on everything⟪ from⟫ the  (0.59, h15)
- % similarity may be compatible with point-source⟦ spread⟧  →   may be compatible with point-source⟪ spread⟫ when  (0.27, h15)
-  year. These reach adulthood from early June⟦ to⟧  →  . These reach adulthood from early⟪ June⟫ to  (0.65, h15)

#### L4 kv7 c72 (head h15) — work 0.021, rate 0.000 | cos(k, init)=-0.01, cos(q, init)=-0.15, cos(k, q)=-0.57

**Lens reads (trained; init in parentheses):**

- `key S`:  futile ·  attempting ·  multitude ·  immensely ·  trying ·  augmentation ·  brutal · _criteria  *(init: 551 · 387 ·  tested · MessageBox · 580)*
- `key S_z`: .Context ·  ForeignKey ·  adipisicing ·  lambda · loyment ·  augmentation · rador · boarding  *(init: MessageBox · 551 · Skip ·  MessageBox · 387)*
- `key R`: .\n\n\n · ).\n\n\n · ,...\n\n · ...\n\n\n · .\n\n · ).\n\n · ,…\n\n · ...\n\n  *(init: aza · aus ·  discre ·  Deal · bdb)*
- `key R_z`: .\n\n\n · ).\n\n\n · .\n\n · ,...\n\n · ).\n\n · ,…\n\n · ().\n · ...\n\n  *(init:  Deal · aus ·  self · 经 · aza)*
- `query S`:  ).\n\n ·  :)\n\n ·  ..\n\n · ").\n\n · ......\n\n · .\n\n\n\n ·  🙂\n\n ·  😉\n\n  *(init:  tolerated ·  agreed · bases ·  designed ·  technologies)*
- `query S_z`: %.\n\n · *\n\n · @\n\n · (),\n\n · ...\n\n ·  []\n\n ·  .\n\n · (\n\n  *(init:  PROVIDED · aces · ACES · OUNDS · EXIST)*
- `query R`: :** · ]** · **: · ** · )** · *: · :* · :</  *(init:  themselves · lev ·  together ·  into ·  through)*
- `query R_z`: :** · **: · ]** · ** · :* · *: · )** · **,  *(init:  themselves ·  appear ·  define · lev ·  through)*

**Top keys:**

-  center of our Milky Way.⏎⏎Stellar black holes⟪⏎⏎⟫In theory
-  yet. Eventually I just gave up.⏎⏎Playing games⟪!⏎⏎⟫Finally party
-  him from the barbaric deviation of his philosophy.⏎⏎⏎⟪an⟫ilkur
-  talk about how to earn cryptocurrencies, firewood.⏎⏎⏎⟪2⟫. What
-  a thick creamy soup to celebrate Winter⏎⏎Soup time⟪.⏎⟫In the
- : So where do you see growth happening?⏎⏎⏎Q⟪:⟫ You sound
-  response to this threat to their security.⏎⏎Military changes⟪⏎⏎⟫The new
-  to guide these efforts?⏎⏎Conduct a Data Inventory⟪⏎⏎⟫Keep in

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  center of the flower that holds the pollen⟦.⏎⏎⏎⟧  →   three petals and three sepals⟪.⟫ Lily  (0.33, h15)
-  and all the things she got to do⟦!⏎⏎⟧  →  tin ready for the big party⟪!⏎⏎⟫We  (0.53, h15)
-  day. Not all caffeinated of course⟦.⏎⏎⟧  →  Tea, and more tea⟪.⏎⟫All  (0.30, h15)
- , I mean thank you, Indian Idol⟦!⏎⏎⏎⟧  →   mean thank you, Indian Idol⟪!⏎⏎⏎⟫m  (0.47, h15)
-  her son and the young woman from developing⟦.⏎⏎⏎⟧  →   are easy enough to live with⟪.⏎⏎⏎⟫Much  (0.38, h15)
- . I've reposted it below.⏎⏎⟦ ⟧  →  've reposted it below.⏎⏎⟪ ⟫ •  (0.30, h15)

#### L4 kv7 c121 (head h14) — work 0.020, rate 0.000 | cos(k, init)=0.03, cos(q, init)=-0.11, cos(k, q)=-0.68

**Lens reads (trained; init in parentheses):**

- `key S`:  diamonds · .temperature · .refresh ·  screamed · .Country · _salt ·  Lotto ·  park  *(init: ."\n\n\n · .")\n\n · .MESSAGE ·  cruis · ]\n\n\n)*
- `key S_z`: .temperature · .refresh · .Country · 输 · ObjectId ·  Lotto · .Driver · .listdir  *(init: RESSED ·  cruis · .MESSAGE · -Regular · -initial)*
- `key R`:  ".\n · zew ·  macro · iesen · .record ·  villagers · teen ·  homeowners  *(init:  X ·  familiar · *X · lam ·  ourselves)*
- `key R_z`:  villagers ·  homeowners ·  ".\n ·  mort · iesen · .They ·  teenagers · .record  *(init:  X ·  familiar ·  El ·  eff · *X)*
- `query S`:  discussion ·  commentary · posium ·  reflections ·  article ·  lately ·  blog ·  herein  *(init: Trip · Beth ·  cub · Andy · Mike)*
- `query S_z`: posium ·  discussion ·  Commentary ·  commentary ·  reflections ·  article ·  herein ·  posted  *(init: cox · lex · Trip ·  cub · Andy)*
- `query R`:  yourself ·  ourselves · ).\n\n\n ·  Summary ·  yourselves ·  synopsis · rij ·  article  *(init: ettes · ing · aires · SSERT · ed)*
- `query R_z`:  synopsis ·  Summary ·  roundup ·  article · .\n\n\n\n\n\n\n\n\n\n\n\n · ).\n\n\n · /blog ·  summary  *(init: SSERT · ahan · COMPLETE · bol · ::<)*

**Top keys:**

- ¦improve this answer⏎⏎As vpetersson⟪ mentioned⟫, it
-  called out in each section of the article.⟪ I⟫ definitely do
-  top of this page. I've reposted it⟪ below⟫.⏎⏎ 
-  These problems, which are beyond the scope of this⟪ guide⟫, include
-  Things People Don't Get⏎⏎By William Peacock⟪,⟫ Esq
-  seems too facile to be useful. Mashable last⟪ week⟫ ran an
- ! Here We Go! Rock Lee⏎⏎I’ve⟪ reviewed⟫ themes for
-  – Flamin’ Groovies⏎⏎⏎⏎In my last⟪ blog⟫ post I

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the context of a short (ish)⟦ blog⟧  →   Groovies⏎⏎⏎⏎In my last⟪ blog⟫ post  (0.26, h14)
-  this answer⏎I upvoted this⟦ answer⟧  →  ⏎I upvoted this⟪ answer⟫,  (0.12, h15)
- 19912018, as the scientists wrote⟦ in⟧  →   University of Bern, in a⟪ statement⟫.  (0.08, h14)
-  months.⏎⏎CSP Daily News spent some⟦ time⟧  →   months.⏎⏎CSP Daily News⟪ spent⟫ some  (0.38, h14)
-  facile to be useful. Mashable last⟦ week⟧  →   be useful. Mashable last⟪ week⟫ ran  (0.54, h14)
-  this page. I've reposted it⟦ below⟧  →  . I've reposted it⟪ below⟫.⏎⏎  (0.15, h14)

### L9 kv0

#### L9 kv0 c68 (head h1) — work 0.070, rate 0.000 | cos(k, init)=0.03, cos(q, init)=0.06, cos(k, q)=-0.09

**Lens reads (trained; init in parentheses):**

- `key S`: infeld · olin · PIN · vocab · .cod · Grid · contrib · xec  *(init: １０ · ูล · AUSE · .Ar · ени)*
- `key S_z`: infeld · .cod · Cog · grid ·  Servlet · FAIL ·  culpa ·  urlparse  *(init: Everybody ·  PrintWriter · .WriteLine ·  şi · attery)*
- `key R`:  the ·  another · 见 · raj · owie · (self · 特 ·  this  *(init: rat · undry · ENGINE · except ·  Wire)*
- `key R_z`: (self · 见 · 特 ·  this · *self · bai · 头 ·  the  *(init: rat ·  Wire · slug · !=" · ENGINE)*
- `query S`:  largely ·  vastly ·  supposedly ·  understandably ·  desperately ·  mostly ·  abound ·  hopefully  *(init: .We ·  YORK · -we · usiness ·  We)*
- `query S_z`:  largely ·  supposedly ·  desperately ·  thankfully ·  admittedly ·  vastly ·  abound ·  wildly  *(init:  está ·  YORK · lags · —we · -us)*
- `query R`: \n · \n\n ·  â ·  defence ·  blah ·  ` ·  Component ·  “  *(init:  right · odata ·  RIGHT · inger · few)*
- `query R_z`: \n · \n\n ·  Component ·  â ·  ` ·  defence ·  -> · .<  *(init:  right · .So ·  RIGHT · .But · few)*

**Top keys:**

-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  to ensure an increase in value or economic efficiency for⟪ the⟫ company.
-  have not come across a song that IS tied to⟪ the⟫ series and
-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat
-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
-  and open data, which brought value and purpose to⟪ the⟫ data—
-  affect post-transition plans.⏎⏎Even if you’re giving⟪ the⟫ company to
-  I did more and more research to figure out how⟪ the⟫ different pieces

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ;13(3):520. doi⟦:⟧  →  ⟪⏎⏎⟫Volume  (0.80, h1)
-  frontal lesions is relevant here.⏎⏎5 will⟦ be⟧  →  ⟪Gain⟫ up  (0.84, h1)
-  in the midst of a data renaissance⟦.⟧  →  ⟪The⟫ City  (0.87, h1)
- : None⏎    • Labels:⏎⏎⏎     ⟦ I⟧  →  ⟪Uploaded⟫ image  (0.76, h1)
- Definitely young adult contemporary. I am⟦ ⟧  →  ⟪This⟫ blog  (0.71, h1)
-  whites in cocktail recipes⏎⏎Raw eggs are⟦ all⟧  →  ⟪Written⟫ by  (0.85, h1)

#### L9 kv0 c28 (head h0) — work 0.061, rate 0.000 | cos(k, init)=0.09, cos(q, init)=0.04, cos(k, q)=-0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  solely ·  oneself ·  pure ·  principle ·  partly ·  principles ·  downtown ·  itself  *(init: Od · Des · _LD · .De · ANTE)*
- `key S_z`:  Treaty · inciple ·  iTunes ·  Vale ·  Pact · mute ·  sidelines · pure  *(init:  Escorts · иль · liament ·  PTS · Deaths)*
- `key R`: sey ·  se ·  leaves · ON · se · ,"\n · ,& · \n  *(init: 货 · lag · iment · quelle · adia)*
- `key R_z`: sey · ON ·  electro · Includes ·  leaves ·  dec ·  inc · /off  *(init: 货 ·  exciting · iment ·  Gand · lag)*
- `query S`:  hopefully ·  abound ·  thankfully ·  somehow ·  arguably ·  understandably ·  vastly ·  oddly  *(init: "])\r\n · ')\n\n\n\n · """\n\n\n · )'],\n · éc)*
- `query S_z`:  shame ·  thankfully ·  whim ·  abound ·  admittedly ·  eer ·  shy ·  somehow  *(init:  président · icine · TRIES ·  viewDidLoad · _UNUSED)*
- `query R`: ** · -if ·  escalating ·  myself · angu ·  contour · zell · 串  *(init: ceph ·  thrown ·  calculation ·  forecasting ·  dac)*
- `query R_z`: -if ·  contour ·  shimmer · 串 ·  smack ·  escalating · -k ·  San  *(init: ceph ·  thrown ·  forecasting ·  dac ·  AUTHORS)*

**Top keys:**

-  of them did) with bumping the share value⟪.⏎⏎⟫Viv
-  to any more risk than regular day-to-day living⟪.⏎⏎⟫Now that
-  all concerning the "justice vs. charity" argument⟪.⏎⏎⟫2)
-  position as the company jockeys for stability⟪.⏎⏎⟫Being aware
-  like “Media and Communications” or “Environmental Studies⟪.”⏎⏎⟫Colonel
-  corridor. New York City and Boston are not growing⟪.⏎⏎⟫Q:
-  I go back and scan the rest of their profiles⟪.⏎⏎⟫I agree
-  to manipulate their mobile device like a traditional TV remote⟪.⏎⏎⟫"Youtube

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ? Would soy balance me out?⏎no⟦ reactions⟧  →  ⟪S⟫oya  (0.77, h0)
- fe945920c_b (1)⏎⏎⟦I⟧  →  ⟪Say⟫ it  (0.73, h0)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  ⟪Crow⟫dfunding  (0.93, h0)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.92, h0)
-  At times the two countries have 'ag⟦reed⟧  →  ⟪Ele⟫ven  (0.71, h0)
-  informed, innovative, and insightful decision-making⟦.⏎⏎⟧  →  ⟪The⟫ City  (0.44, h0)

#### L9 kv0 c95 (head h0) — work 0.040, rate 0.000 | cos(k, init)=0.01, cos(q, init)=0.12, cos(k, q)=-0.12

**Lens reads (trained; init in parentheses):**

- `key S`: really ·  lots ·  mostly ·  lot ·  kind · Â ·  soul ·  omnip  *(init: Config · '))\n\n\n · "\n\n\n · ).\n\n\n · ela)*
- `key S_z`: brain · suite ·  stall · instant ·  wann ·  bele ·  volt ·  sneak  *(init: _env · Config · .asset · Env · .Alignment)*
- `key R`:  quien · antas · -off · asu · iele ·  figura ·  Arrays ·  such  *(init: ENTS ·  Size · ocos ·  Worst · inus)*
- `key R_z`:  quien · -off ·  muster · vue · asu · antas ·  Proposition ·  figura  *(init: DF · ENTS · .Skip ·  Worst · _size)*
- `query S`:  helicopt ·  sheer ·  indiscrim ·  decidedly ·  somewhat ·  tantal ·  vastly ·  footh  *(init:  expansive ·  manipulating ·  engaging ·  streamlined ·  overarching)*
- `query S_z`:  helicopt ·  souha ·  nå ·  indiscrim ·  footh ·  glfw ·  refere ·  Evel  *(init:  engaging ·  engaged ·  competit ·  engages ·  manipulating)*
- `query R`:  the ·  your ·  fully ·  full ·  *** ·  only · SCI · onne  *(init: ieux ·  customization · onne ·  overall · weights)*
- `query R_z`:  the ·  fully ·  *** ·  at ·  full ·  only ·  Vis ·  your  *(init:  customization ·  parameters ·  scoring ·  sua ·  customize)*

**Top keys:**

-  a longer career. My Endorsements, however⟪,⟫ encapsulate
-  party that every 5 seconds they would come out⟪ and⟫ ask if
-  come together, I found out that solar power isn⟪'t⟫ as simple
- , being Bitcoin and Ethereum the most recognized.⏎⏎Meanwhile⟪,⟫ the blockchain
-  range of habitats. The lily family, however⟪,⟫ is part
-  years, keeping us awake at night, bubbles to⟪ the⟫ surface.
-  when your rooftop is so exhausted and you donor have⟪ the⟫ means to
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  cerevisiae. eLIFE.⟦ ⟧  →  ⟪•⟫ E  (0.73, h0)
-  Visit our professional site⏎⏎Please enter a⟦ legal⟧  →  ⟪Skip⟫ to  (0.78, h0)
- ) - News -⏎Switch Lights⏎⏎The⟦ lights⟧  →  ⟪The⟫ Biggest  (0.89, h0)
-  retail, travel, and CPG industries⟦.⏎⏎⟧  →  ⟪Not⟫ So  (0.81, h1)
-  Emerg Infect Dis. 2007⟦;⟧  →  ⟪⏎⏎⟫Volume  (0.90, h1)
- ,2 producing more than $100 billion⟦ in⟧  →  ⟪201⟫5  (0.71, h0)

#### L9 kv0 c87 (head h1) — work 0.023, rate 0.000 | cos(k, init)=0.00, cos(q, init)=-0.09, cos(k, q)=-0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  Tre ·  ins ·  Ut ·  Pent ·  ir · ´s ·  tre ·  Bij  *(init:  horribly ·  unmist · \\xff ·  spanking ·  midnight)*
- `key S_z`:  Tre ·  Ire · iene ·  TORT ·  Ut ·  înt ·  Knee ·  Pent  *(init: .stamp · aaaaaaaa ·  unsus · basename ·  spel)*
- `key R`:  off · arest ·  integration · off · -off · ters ·  exact · sembles  *(init: achment · rede · fab · sequences ·  they)*
- `key R_z`:  off · .Remote ·  metam · arest · Dept · ":\n ·  come ·  closely  *(init: achment ·  wz ·  bad · sequences · dead)*
- `query S`:  experimenting ·  butterflies ·  groundbreaking ·  scholarships ·  touchdowns ·  overflowing ·  powerhouse ·  onslaught  *(init: iska · １０ · 315 · 112 · ANTE)*
- `query S_z`:  butterflies ·  leukemia ·  localtime ·  touchdowns ·  regenerated ·  scholarships ·  blackout ·  Champagne  *(init: また · iske · iska · 735 · 315)*
- `query R`: .\n ·  etc ·  (" · \n ·  according · . · .\n\n · ).  *(init: '</ · thon · askan · ]</ · %</)*
- `query R_z`: . · .\n ·  (" · .Some · 。 · ). ·  according · .\n\n  *(init: '</ · askan · ・ · /"\n\n ·  berth)*

**Top keys:**

-  to manipulate their mobile device like a traditional TV remote⟪.⏎⏎⟫"Youtube
- water to reduce the impact they have on the environment⟪.⏎⏎⟫Before I
-  search engine, designed for the new open source internet⟪.⏎⏎⟫Google,
-  shape, and has tons of space inside the desktop⟪.⏎⏎⟫IKEA
-  casinos, restaurants, supermarkets, theatres and hospital⟪.⏎⏎⟫All of
-  habit, we drink something warm and herbal before bed⟪).⏎⟫In the
-  the central means by which totalitarian regimes control their populace⟪.⏎⏎⟫To do
-  of them did) with bumping the share value⟪.⏎⏎⟫Viv

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Private Actors, Who Can Do Whatever They⟦ Want⟧  →   This Mean Free Speech is Dead⟪?⏎⏎⟫Yes  (0.51, h1)
-  breathing, heart rate, consciousness and alert⟦ness⟧  →  , copying, drawing and rhythm⟪.⏎⏎⟫The  (0.15, h1)
-  you up into the wee hours of the⟦ night⟧  →   looking in windows and checking doors⟪.⟫ You  (0.17, h1)
-  Are there any popular books you refuse to⟦ read⟧  →   is your favorite genre to read⟪?⏎⟫Def  (0.23, h1)
-  accessible and usable within and outside of the⟦ organization⟧  →  , and what are we missing⟪?⏎⟫   (0.25, h1)
-  condition in which things are happening or being⟦ done⟧  →  , typically to achieve an aim⟪⏎⏎⟫1  (0.68, h1)

### L9 kv1

#### L9 kv1 c17 (head h3) — work 0.042, rate 0.000 | cos(k, init)=0.03, cos(q, init)=-0.02, cos(k, q)=-0.10

**Lens reads (trained; init in parentheses):**

- `key S`: .capacity ·  fullName · infeld ·  infrastructure ·  organs · llib · PIN ·  bic  *(init:  Investigations ·  attention ·  investigations ·  indication ·  directions)*
- `key S_z`: .capacity · infeld · .argsort ·  fullName · CoreApplication · apiKey · favicon · xlabel  *(init: .Hand · oint · Pointer ·  Investigations ·  Permission)*
- `key R`:  and ·  the ·  that ·  vs · elle · TS · rier ·  this  *(init:  how ·  matters ·  everything ·  each ·  ranges)*
- `key R_z`:  the ·  that ·  this · TS · elle ·  Operation · rier · ellar  *(init:  how ·  matters ·  everything ·  trim ·  deben)*
- `query S`:  largely ·  oddly ·  heavily ·  vastly ·  freaking ·  abound ·  burgeoning ·  arguably  *(init:  insight ·  guidelines ·  interested ·  seems ·  intend)*
- `query S_z`:  goof ·  dwind ·  linger ·  slick · -esque ·  wreak ·  stray ·  heavily  *(init: orthand · Reminder ·  consists ·  petition ·  sich)*
- `query R`: \\_ ·  [[ ·  eventually ·  gradually · omid · \\xa · ## ·  now  *(init:  regarding ·  about ·  to ·  concerning ·  towards)*
- `query R_z`: \\_ ·  [[ ·  gradually · \\xa · omid · ## ·  eventually · .k  *(init:  regarding ·  to ·  about ·  concerning ·  for)*

**Top keys:**

-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  to ensure an increase in value or economic efficiency for⟪ the⟫ company.
-  and open data, which brought value and purpose to⟪ the⟫ data—
-  affect post-transition plans.⏎⏎Even if you’re giving⟪ the⟫ company to
-  power and water infrastructure projects I propose smaller projects on⟪ the⟫ village and
-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat
-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  as starting reference point for forecasting? http⟦://⟧  →  ⟪Take⟫ the  (0.87, h3)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.95, h3)
-  FRFI 211 Oct / Nov ⟦200⟧  →  ⟪Col⟫omb  (0.89, h3)
- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.92, h3)
-  change or adapt, said Ana Viced⟦o⟧  →  ⟪New⟫ Research  (0.75, h3)
-  counter each time, the view that she⟦ is⟧  →  ⟪Gain⟫ up  (0.83, h3)

#### L9 kv1 c63 (head h3) — work 0.027, rate 0.000 | cos(k, init)=-0.11, cos(q, init)=0.01, cos(k, q)=-0.13

**Lens reads (trained; init in parentheses):**

- `key S`: sp · ک ·  Sp · ك · ап ·  ap ·  wr · tp  *(init:  mostly ·  murky ·  oddly ·  amid ·  roam)*
- `key S_z`: wrap · 推 · apat · ader ·  wr · sp · 键 · ک  *(init:  damit ·  rum ·  refr ·  amid · near)*
- `key R`: -off · ropa · off · elic · umed · pected · antee · hat  *(init: zt · imes ·  met ·  mt ·  ●)*
- `key R_z`: -off · umed ·  Parsons ·  carrot ·  Chan · citation · .invalidate ·  Variable  *(init:  mt · zt · imes · airie ·  ●)*
- `query S`:  undoubtedly ·  ostensibly ·  arguably ·  overarching ·  supposedly ·  presumably ·  indispensable ·  advisable  *(init:  lingering ·  highlights ·  largely ·  weird ·  mostly)*
- `query S_z`:  indispensable ·  advisable ·  undoubtedly ·  makeshift ·  envis ·  resembled · oubtedly ·  ingenious  *(init:  deserved ·  simplicity ·  lingering ·  suspense ·  worries)*
- `query R`:  to · 到 · Filled · akah ·  register · enth · cratch ·  о  *(init:  — ·  on · , ·  where ·  during)*
- `query R_z`:  to · 到 ·  о · ]))\r\n · Filled · ALE · akah ·  ε  *(init:  — · , · — ·  on ·  where)*

**Top keys:**

-  He sold 225 kg. of rice at Rs⟪.⟫ 28
- ell TV", a free mobile application to allow Youtube⟪ and⟫ users to
-  recorded in elaborate detail in the kama sutras⟪ and⟫ prostitution was
-  make up for in leg height.⏎⏎In the desk⟪ and⟫ office furniture
-  Lawyers⏎⏎Car accidents are a leading cause of head⟪ and⟫ brain injuries
-  water infrastructure projects I propose smaller projects on the village⟪ and⟫ even single
-  however, has also led to increased opportunities for,⟪ and⟫ incidences
- , but the end product is incredibly valuable to creating⟪ and⟫ contributing to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  For Download⏎Last checked : 21⟦ Minutes⟧  →  ⟪Read⟫ The  (0.84, h3)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.83, h2)
- —March 2007⏎⏎⏎Escher⟦ich⟧  →  ⟪⏎⏎⟫Volume  (0.96, h3)
-  about valuation⏎⏎Read time: 3⟦ minutes⟧  →  ⟪⏎⏎⟫Support  (0.75, h3)
-  TX -- (SBWIRE) --⟦ ⟧  →  ⟪Crow⟫dfunding  (0.87, h3)
- 3, 2013) - News⟦ -⏎⟧  →  ⟪The⟫ Biggest  (0.79, h3)

#### L9 kv1 c32 (head h3) — work 0.019, rate 0.000 | cos(k, init)=0.09, cos(q, init)=0.06, cos(k, q)=-0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  increased ·  Increased ·  principle ·  increase ·  traffic ·  constant ·  ir ·  increasing  *(init:  clean ·  sustainability ·  breaks ·  goal ·  cleanup)*
- `key S_z`: izont ·  lead ·  horns · _traffic ·  Daily ·  call · _due · abinet  *(init:  cleanup · (clean · embed ·  breaks ·  Base)*
- `key R`: \n · hev · ,"\n · ells · ..."\n · o · enas · ose  *(init: oop · avia · alla ·  liners · itz)*
- `key R_z`: \n · hev · ,"\n · enas · ells ·  LSD · ..."\n ·  core  *(init:  sacrificing · Bonus · .commit · bonus ·  slider)*
- `query S`:  increasingly ·  decidedly ·  understandably ·  clinicians ·  uphe ·  largely ·  elsewhere ·  perhaps  *(init:  glam ·  veggies ·  cred ·  slick · gb)*
- `query S_z`:  uphe ·  consc ·  fraught ·  summar ·  clinicians ·  aujourd ·  spokesperson ·  lur  *(init:  signin ·  Elm · Icons ·  glam ·  scrub)*
- `query R`: .)\n\n · ).\n\n · . · ę · ‘s · ?)\n\n · .).\n\n · â  *(init: Mixin · ave ·  fans ·  conserv · arness)*
- `query R_z`: . · .)\n\n · ę · ).\n\n · .) · ?)\n\n · &# · )`  *(init: Mixin · ave ·  fans ·  gains ·  conserv)*

**Top keys:**

-  to manipulate their mobile device like a traditional TV remote⟪.⏎⏎⟫"Youtube
-  that no one can change unless specific conditions are met⟪.⏎⏎⟫Blah
-  of them did) with bumping the share value⟪.⏎⏎⟫Viv
-  US forces to operate from bases in the two countries⟪.⏎⏎⟫Venez
-  part-time, fully integrated component of the Canadian Army⟪.”⏎⏎⟫Currently the
-  all concerning the "justice vs. charity" argument⟪.⏎⏎⟫2)
-  a different city who you have to get approvals from⟪.⏎⏎⟫Q:
-  I go back and scan the rest of their profiles⟪.⏎⏎⟫I agree

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  needed to maintain consistency across different data structures⟦.⏎⏎⟧  →   None⏎    • Labels:⏎⏎⏎⟪     ⟫ I  (0.59, h3)
- .2 million visitors to the nation each⟦ year⟧  →   and host governments and communities.⟪1⟫ It  (0.46, h3)
-  other flowers.⏎⏎    Family and Genus⟦⏎⏎⟧  →   other and from other flowers.⏎⏎⟪   ⟫ Family  (0.46, h3)
-  and its effect on American companies. The⟦ U⟧  →  's Tweet Just Start a U⟪.⟫ S  (0.57, h3)
- risaycock Jan 15 '13⟦ at⟧  →  ⟪Take⟫ the  (0.29, h3)
-  sun sets behind a smokestack in Kansas⟦ City⟧  →   a smokestack in Kansas City⟪.⏎⏎⟫The  (0.80, h3)

#### L9 kv1 c99 (head h2) — work 0.019, rate 0.000 | cos(k, init)=0.08, cos(q, init)=-0.14, cos(k, q)=-0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  caveat ·  pots ·  revel ·  videog ·  atroc ·  Pir ·  pir · Addon  *(init:  helps ·  encourages ·  encourage ·  triggering ·  triggers)*
- `key S_z`: Addon ·  videog ·  vídeo ·  revel ·  pots ·  onload ·  caveat ·  weiter  *(init:  leds ·  hud ·  zur ·  humour ·  encourage)*
- `key R`:  the ·  some ·  until ·  this ·  such ·  though ·  where ·  against  *(init: zie · elight · azi · ffect · enas)*
- `key R_z`:  the ·  some ·  this ·  until · (self ·  such ·  against ·  all  *(init:  dramatically · elight ·  promoting ·  us · zie)*
- `query S`: LIN · """\r\n\r\n · ')\r\n\r\n · ."""\n\n · """\n\n\n · '''\n\n · _fe · '\r\n\r\n  *(init:  leverage ·  indicators ·  leveraging ·  triggering ·  indicator)*
- `query S_z`:  <% · .exec · .fn · LIN · emon · (loss · .MIN · (KeyEvent  *(init:  indicators ·  leverage ·  indicator · trigger ·  Trigger)*
- `query R`:  itself · athi · nick · hardt · linger ·  patriarch ·  -> ·  powerhouse  *(init:  effects · effects ·  Effects ·  effect ·  reducing)*
- `query R_z`:  patriarch · hardt · athi ·  Nvidia ·  powerhouse ·  itself · -centric ·  TypeScript  *(init:  reducing ·  effects · effects ·  Effects ·  affect)*

**Top keys:**

-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat
-  police.⏎⏎You hear a woman screaming in terror at⟪ the⟫ house next
-       Shore movies. ⏎     We can't say⟪ the⟫ same for
-  be set up a VPN back to your network in⟪ the⟫ USA.
-  and open data, which brought value and purpose to⟪ the⟫ data—
-  affect post-transition plans.⏎⏎Even if you’re giving⟪ the⟫ company to
-  isn't stopping anytime soon. "I just want⟪ the⟫ world to
-  to ensure an increase in value or economic efficiency for⟪ the⟫ company.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  running a 2000 node cluster and⟦ measuring⟧  →   2000 node cluster and⟪ measuring⟫ nam  (0.27, h3)
-  a Lawyer⏎⏎More Options⏎⏎Donald Sterling⟦,⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.74, h2)
-  money⏎⏎Instant payments⏎⏎High density environments⟦ Their⟧  →  Instant payments⏎⏎High density environments⟪ Their⟫ person  (0.85, h2)
-  four. There was just a lot of⟦ unnecessary⟧  →   There was just a lot of⟪ unnecessary⟫ drama  (0.67, h2)
-  reminder of the mess were in, and⟦ yet⟧  →   sobering reminder of the mess⟪ were⟫ in  (0.75, h3)
-  in Canada.[3] There have been⟦ sightings⟧  →  .[3] There have been⟪ sightings⟫ as  (0.79, h2)

### L9 kv2

#### L9 kv2 c65 (head h4) — work 0.127, rate 0.006 | cos(k, init)=0.15, cos(q, init)=0.36, cos(k, q)=-0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  a ·  an · ]\r\n\r\n ·  A · ']}\n · ])\r\n\r\n · ']\n\n ·  the  *(init: ’ll ·  Heal · ambient · 'll · dens)*
- `key S_z`: ALS · aa · Ra ·  este · els · IRE · el · ara  *(init:  inve · -wage · undle · dens ·  Heal)*
- `key R`: ocard · kit · ]/ · /OR ·  easiest · _PT · alus · agnostic  *(init: GLOBALS · bilt ·  clue · chrift · rou)*
- `key R_z`: kit ·  Kobe ·  splash · KN · ROME · BEL · _PT ·  QUESTION  *(init: GLOBALS ·  clue · bilt ·  Axe ·  denial)*
- `query S`:  V ·  iov ·  Vol ·  optical ·  Ob · -V ·  overt ·  ov  *(init:  abound ·  freaking ·  largely ·  badass ·  waving)*
- `query S_z`:  iov ·  V ·  Vol ·  Vertical · (Output · -V ·  Oliv ·  Victor  *(init:  expres ·  Andreas · illow ·  Pearce ·  booths)*
- `query R`:  that ·  provid ·  ya · oso ·  credit · razier ·  whether ·  loads  *(init: On · -on · yne ·  our ·  On)*
- `query R_z`:  that ·  provid ·  ya ·  flex · , ·  at ·  credit ·  w  *(init: On · -on ·  SB · IV ·  On)*

**Top keys:**

-  intelligence operations across the region and control natural resources.⟪ The⟫ US has
-  or determine whether a buyer’s offer is reasonable.⏎⏎⟪The⟫ process can
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  decided to shut down Google+ entirely.⏎⏎Overall,⟪ the⟫ breaches of
-  systems that can be powered by solar or wind.⟪ A⟫ one-meter
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are
-  are bombing Iraq and Syria. And last week,⟪ the⟫ Conservative government

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  (2004)⏎⏎by Ronald W.⟦ Gl⟧  →  ⟪201⟫5  (0.98, h4)
-  about climate change or adapt, said Ana⟦ V⟧  →  ⟪New⟫ Research  (0.93, h4)
-  challenged. Remi (Vincent-G⟦u⟧  →  ⟪Review⟫:  (0.83, h4)
-  A study binaryoptions brokers org Peters and⟦ P⟧  →  ⟪Gain⟫ up  (0.91, h4)
-   • Visitor Address⏎    Thorm⟦ø⟧  →  ⟪•⟫ E  (0.96, h4)
- -gnas). According to Jamgon Kong⟦tr⟧  →  ⟪Psych⟫ology  (0.92, h4)

#### L9 kv2 c80 (head h4) — work 0.121, rate 0.000 | cos(k, init)=-0.10, cos(q, init)=-0.08, cos(k, q)=-0.14

**Lens reads (trained; init in parentheses):**

- `key S`: ,F ·  lent · ,int ·  Paid · ,True ·  OFF ·  LOCAL · _bet  *(init: _DELAY · _SHADOW ·  lashes ·  Ebola · thinkable)*
- `key S_z`: uploaded ·  LOCAL ·  frais ·  Intent ·  TOTAL · ,True ·  PROVIDED · _bet  *(init: thinkable · Reached · idot · _SHADOW · orelease)*
- `key R`: \n ·  unp · ells · ..."\n · ,...\n · ,"\n ·  core ·  &\n  *(init:  cloud · iously · еб · uren · rå)*
- `key R_z`:  unp · \n ·  lethal · ，\n ·  CORE · ells ·  core ·  fur  *(init: iously ·  keyboard ·  cloud · uren · _URL)*
- `query S`:  shame ·  mantra ·  endure ·  disgrace ·  comrades · (create ·  Dare ·  dance  *(init: 155 · 675 · _SHADOW · 375 · ala)*
- `query S_z`:  shame ·  neigh ·  Dare ·  dee ·  disgrace · dance ·  achie ·  mantra  *(init: _SHADOW · asl · Aligned ·  Wahl · ahl)*
- `query R`: ’s · atri · /load · 's · urs · ’re · pt · `s  *(init:  herself ·  spokeswoman · ova · allah ·  incons)*
- `query R_z`: ’s · /load · atri · `s · ’re · urs · pt · 's  *(init: unteers ·  mayoría ·  WhatsApp ·  officials · ombok)*

**Top keys:**

-  the site, I believe I know what people want⟪."⏎⏎⟫Warrior
-  of them did) with bumping the share value⟪.⏎⏎⟫Viv
- ues a decentralization of such volume through blockchain technology⟪.⏎⏎⟫To see
-  to any more risk than regular day-to-day living⟪.⏎⏎⟫Now that
-  all concerning the "justice vs. charity" argument⟪.⏎⏎⟫2)
-  and make sure we remain sustainable in the long term⟪.”⏎⏎⟫He touted
- + parent company decided to shut down Google+ entirely⟪.⏎⏎⟫Overall,
-  position as the company jockeys for stability⟪.⏎⏎⟫Being aware

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and creating data—and that’s where the⟦ story⟧  →  ⟪The⟫ City  (0.93, h4)
- 530 PART IV HIGHER FUNCTIONS A⟦ study⟧  →  ⟪Gain⟫ up  (0.96, h4)
- artmentalization⏎⏎Academic article⏎⟦ ⟧  →  ⟪•⟫ E  (0.83, h4)
- . Around a black hole there is a⟦ math⟧  →  ⟪Saturday⟫,  (0.88, h4)
-  it connects thats great, otherwise it looks⟦ com⟧  →  ⟪Sunday⟫,  (0.90, h4)
- ?⏎⏎share¦improve this question⏎⟦Care⟧  →  ⟪Take⟫ the  (0.83, h4)

#### L9 kv2 c119 (head h4) — work 0.053, rate 0.000 | cos(k, init)=-0.12, cos(q, init)=-0.01, cos(k, q)=-0.28

**Lens reads (trained; init in parentheses):**

- `key S`: 'I · Ln · "I ·  А · А ·  Preparation ·  preparation ·  φ  *(init:  researched ·  experimented ·  researchers ·  researching ·  experimentation)*
- `key S_z`: uação · avigation · _ADMIN · Didn ·  Preparation · _BINDING · .arr · .argsort  *(init:  experimented ·  disappeared ·  collaborated ·  residences ·  executed)*
- `key R`:  each ·  vs · mtree · rimp ·  which · 示 · ² ·  lorem  *(init:  sang · ser ·  .\n\n ·  Gio · .what)*
- `key R_z`: mtree · rimp · .Edit ·  each ·  lorem · 示 · Haunted · elles  *(init:  .\n\n · .what · .sat · "))\n\n ·  sang)*
- `query S`:  blatantly ·  black ·  freaking ·  cyber ·  blatant ·  beautiful ·  whatsoever ·  gigantic  *(init:  redevelopment ·  competitiveness ·  countryside · pageTitle ·  ecosystems)*
- `query S_z`:  black ·  Black ·  bottled ·  heavenly · -colored · cold ·  cyber · -black  *(init:  countryCode · _capabilities ·  defaultValue · _cleanup · ParameterValue)*
- `query R`: Whats · talk · icious · Talk · ons · CC · pics ·  its  *(init: quets · qua · quence · \n\n · stime)*
- `query R_z`: Whats · talk · Talk · \\- · CC · pics · icious · -g  *(init: quence · . · quets · NEW · qua)*

**Top keys:**

-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
-  affect post-transition plans.⏎⏎Even if you’re giving⟪ the⟫ company to
-  may behave as invasive species and spread disease.” While⟪ the⟫ fear of
-  have not come across a song that IS tied to⟪ the⟫ series and
-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat
-  Leaf Logo encrusted across his sternum.⟪ The⟫ microscopic media

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  average adult diet of 8,700⟦ kil⟧  →  ⟪Learn⟫ About  (0.92, h4)
- 3):520. doi:10.⟦320⟧  →  ⟪⏎⏎⟫Volume  (0.94, h4)
-  email address has changed to⏎⏎Thanks lo⟦vel⟧  →  ⟪This⟫ blog  (0.89, h4)
-  e-learning is nothing but a new coat⟦ of⟧  →  ⟪Say⟫ it  (0.87, h4)
-  clear that a woman had anointed Jesus⟦ with⟧  →  ⟪Thursday⟫,  (0.78, h4)
-  is down!" i roar⏎A few⟦ black⟧  →  ⟪Hell⟫'s  (0.94, h4)

#### L9 kv2 c87 (head h5) — work 0.051, rate 0.000 | cos(k, init)=0.27, cos(q, init)=-0.21, cos(k, q)=-0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  Burg ·  Toronto ·  bully ·  offend ·  myth ·  Chore ·  Story · Toronto  *(init:  LoginForm · 用户名 · Telephone ·  quarterbacks ·  quarterback)*
- `key S_z`:  Chore ·  bord ·  Burgess ·  chore · sonian ·  Toronto · -shot ·  Burg  *(init:  quarterbacks ·  Turing · -terminal ·  quarterback ·  LoginForm)*
- `key R`:  a ·  an · Only ·  Only · m ·  estr ·  only · adora  *(init:  Golden ·  Bridges · essenger ·  Grand · Senator)*
- `key R_z`:  a ·  experts ·  Immediately ·  oil ·  an ·  Encyclopedia ·  elbow ·  arm  *(init:  Golden · Senator ·  Bridges ·  Grand · essenger)*
- `query S`:  sadly ·  hopefully ·  basically ·  somehow ·  Ironically ·  freaking ·  vastly ·  oddly  *(init: $', · ！” · """\r\n\r\n · 990 · :',)*
- `query S_z`:  sadly ·  Ironically ·  seriously ·  somehow ·  basically ·  angst ·  werd ·  guts  *(init:  Buccaneers · ."\' · Republican · WASHINGTON · Longitude)*
- `query R`: \xa0 · \xa0\n ·  basically ·  probably · \x92 ·  (< ·  (“ ·  pl  *(init: tement ·  voter · ior ·  Hitler · ('=)*
- `query R_z`: \xa0 ·  basically ·  probably ·  (< · \x92 ·  pl ·  Basically · \xa0\n  *(init: tement ·  Bayern · President ·  Hitler ·  Bordeaux)*

**Top keys:**

-  consider the background: All the references make clear that⟪ a⟫ woman had
-  indicating that, with geographically dispersed isolates,⟪ a⟫ higher degree
- , and incidences of, crime. Indeed,⟪ a⟫ long-established
-  should involve informing, coaxing or encouraging them.⟪ A⟫ smart way
-  of social games, and EA took the axe to⟪ a⟫ number of
-  how they choose a restaurant for family dining occasions.⟪ A⟫ comfortable atmosphere
-  treating the symptoms, leaving the gaping wound untouched.⟪ A⟫ strategic initiative
- ures that our results are relevant for⟪ a⟫ wider research

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎Brain Injury Lawyers⏎⏎Car accidents are⟦ a⟧  →  ⟪Brain⟫ Injury  (0.87, h5)
-  at Albany, SUNY⏎Site Menu⟦ �⟧  →  ⟪201⟫5  (0.92, h5)
-  we were collecting and creating data—and that⟦’s⟧  →  ⟪The⟫ City  (0.77, h5)
- ;13(3):520. doi⟦:⟧  →  ⟪⏎⏎⟫Volume  (0.79, h5)
- edirected from Luna moth)⏎Jump to⟦:⟧  →  ⟪Act⟫ias  (0.80, h5)
-  unnecessary drama. The interesting parts were few⟦ and⟧  →  ⟪Read⟫ The  (0.69, h5)

### L9 kv3

#### L9 kv3 c27 (head h7) — work 0.045, rate 0.000 | cos(k, init)=-0.01, cos(q, init)=0.06, cos(k, q)=-0.11

**Lens reads (trained; init in parentheses):**

- `key S`: ®, ·  infrastructure ·  omnip ·  carbon ·  trilogy ·  paradigm ·  carcinoma ·  bic  *(init: _AV · osten ·  Efficient · 346 · _STORAGE)*
- `key S_z`: avigation ·  rien ·  cél ·  Playoff · favicon ·  bic ·  acres · infeld  *(init: _STORAGE · TOTAL · _reserved · RequiredMixin · APIView)*
- `key R`:  vs ·  and · owie ·  such ·  each · lassen ·  derechos ·  this  *(init: iu · essen · apan · uhan ·  vulnerability)*
- `key R_z`: 特 ·  this ·  such ·  derechos · auer · mtree · 见 · Reflection  *(init:  brute ·  defensive · iu ·  vulnerability ·  Mercy)*
- `query S`:  largely ·  guise ·  folks ·  streets ·  shy ·  staple ·  traditionally ·  abound  *(init:  warrior ·  teammate ·  warriors ·  athleticism ·  muscle)*
- `query S_z`:  panties ·  guise ·  underwear ·  streets ·  diapers ·  actresses ·  activists ·  roommate  *(init:  teammate ·  goalie ·  warrior · woo ·  lineback)*
- `query R`: ала · 女 · fol ·  heb ·  Flyers · imi ·  heroine ·  hers  *(init:  performance ·  Performance ·  specialization ·  wear · performance)*
- `query R_z`: 女 ·  Flyers · ButtonDown · ала ·  poop ·  用户 ·  Lori · fol  *(init:  performance ·  Performance ·  performing · -performance · performance)*

**Top keys:**

-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat
-  to ensure an increase in value or economic efficiency for⟪ the⟫ company.
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  power and water infrastructure projects I propose smaller projects on⟪ the⟫ village and
-  and open data, which brought value and purpose to⟪ the⟫ data—
-       Shore movies. ⏎     We can't say⟪ the⟫ same for

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ?⏎⏎⏎⏎⏎⏎In how many different ways can the⟦ letters⟧  →  ⟪A⟫pt  (0.57, h7)
-  book character do you most identify with?⏎⟦The⟧  →  ⟪This⟫ blog  (0.52, h7)
-  to a Server there in order to create⟦/change⟧  →  ⟪Take⟫ the  (0.92, h7)
- 'm aware of:⏎⏎1) "The⟦ poor⟧  →  ⟪Thursday⟫,  (0.71, h7)
-  we saw over 500 million customers of⟦ the⟧  →  ⟪Cy⟫ber  (0.55, h7)
-  Management⏎⏎One’s perspective determines how they⟦ view⟧  →  ⟪Communication⟫ and  (0.68, h7)

#### L9 kv3 c83 (head h7) — work 0.020, rate 0.000 | cos(k, init)=0.21, cos(q, init)=-0.41, cos(k, q)=-0.08

**Lens reads (trained; init in parentheses):**

- `key S`: .generated · _estimators · ANTE · ullo · _regex · _COUNTER · .Inf · .rectangle  *(init: .He ·  handgun ·  homicide ·  Hire ·  actor)*
- `key S_z`: _COUNTER · tplib · .generated · /commons · .detect · .pop · #import · IFICATIONS  *(init:  Cena ·  handgun ·  homicide ·  Hire ·  pistol)*
- `key R`: ).\\ · .amazon · instein · .manual · dis · irt · .apache ·  #@  *(init: actor · actors ·  his · alsy · ).\n\n)*
- `key R_z`: .apache · .amazon · .manual · ).\\ · instein · TextInput · .clf · (Enum  *(init: actor · actors ·  actor · Actor · ).)*
- `query S`:  })\n\n\n · })\n\n\n · })\r\n\r\n · .)\n\n\n\n · '}\n\n · ']))\n\n · …\n\n\n · )\n\n\n\n  *(init: _ACT · SendMessage · peng · _Set · _velocity)*
- `query S_z`: …)\n\n ·  />\n\n ·  -*-\n\n · BITS · uestra · ']== · .writerow · ."\n\n\n\n  *(init: ROKE · _ten · ------- · _flight ·  compareTo)*
- `query R`: olid ·  gid · hen · iode · mite ·  Sal ·  Monday ·  sour  *(init:  personality ·  Personality ·  personalities · leon ·  masculinity)*
- `query R_z`: olid ·  gid · hen ·  Sal ·  Bug ·  DA ·  Frem ·  frm  *(init:  personalities ·  personality ·  Personality ·  Ronnie ·  Characters)*

**Top keys:**

-  pulls Martin out of the choir and the residential home⟪ to⟫ stop the
-  all folders from Source account to Target account.⏎ ⟪ ⟫5.
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- Site Menu ▼⏎⏎Crimes Against Tourists⟪⏎⏎⟫Guide No
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  Salivary Gland⏎Salivary Stones⟪⏎⏎⟫Saliv
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , every weight is gyno nipples⟦ fat⟧  →  Gyno nipples fat⟪ inverted⟫⏎⏎  (0.55, h7)
-  vac- cines have how does binary⟦ options⟧  →  How does binary options brokers make⟪ money⟫⏎⏎  (0.20, h7)
- ed it below.⏎⏎  • Soya⟦ Iso⟧  →  Soya Isofl⟪av⟫ones  (0.35, h7)
- 5. Fails tohaagand⟦sons⟧  →   Catch: Haag and Sons⟪⏎⏎⟫Making  (0.28, h7)
-  them (well, most of them⟦ did⟧  →  6 billion in debt and investors⟪ thanked⟫   (0.60, h7)
-  had already collapsed, blocking her way in⟦ this⟧  →   through a hole in the floor⟪.⟫ Around  (0.14, h7)

#### L9 kv3 c34 (head h7) — work 0.019, rate 0.000 | cos(k, init)=0.02, cos(q, init)=0.11, cos(k, q)=-0.33

**Lens reads (trained; init in parentheses):**

- `key S`: 558 ·  incon ·  φ ·  kle ·  scares · nod ·  nun · /print  *(init:  intervention ·  intentions ·  invocation ·  iconic ·  prowess)*
- `key S_z`: FAIL · .Notify · .invoke ·  nun · obble ·  vag ·  submodule · ำ  *(init: _defs ·  intervention ·  Launcher · fails ·  predis)*
- `key R`:  each · (self ·  the · ュ ·  self · quiv · chet · elle  *(init: ault · ort · oit · ouri · )**)*
- `key R_z`: (self · quiv ·  self · 见 ·  this ·  the · ュ ·  Frau  *(init: External ·  external ·  External ·  spl · external)*
- `query S`:  Gladiator ·  quarterback ·  Winning ·  Motors ·  Cars ·  armies · CPU ·  beef  *(init:  λ · """\r\n\r\n · ')\r\n\r\n · ')\n\n\n · "\n\n\n)*
- `query S_z`:  Gladiator ·  Motors · (vs ·  Winning ·  quarterback ·  Steak ·  agricult ·  Yankees  *(init: _CY · ARY · ção · AUT · _sin)*
- `query R`:  GDP ·  Dynasty ·  Surge ·  dynasty · Dyn ·  Corvette ·  dyn · linear  *(init: ufact · oppins ·  dow · ा · ents)*
- `query R_z`:  GDP ·  Dynasty ·  Corvette ·  dynasty ·  Surge ·  dyn · linear ·  economic  *(init: ufact · ा ·  dow ·  revers ·  ang)*

**Top keys:**

-  in 2009. As an active user of⟪ the⟫ site,
-  to ensure an increase in value or economic efficiency for⟪ the⟫ company.
- 3 and drawing 57.2 million visitors to⟪ the⟫ nation each
-  be set up a VPN back to your network in⟪ the⟫ USA.
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are
-  affect post-transition plans.⏎⏎Even if you’re giving⟪ the⟫ company to
- --1,200 people a day are moving to⟪ the⟫ state,
-  also tends to involve the countries most at risk from⟪ the⟫ calamitous

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  not being the NHL's No. ⟦1⟧  →   Tavares not being the⟪ NHL⟫'s  (0.45, h6)
-  socially impactful disorders - Alzheimer’s disease and⟦ Parkinson⟧  →   disorders - Alzheimer’s disease and⟪ Parkinson⟫’s  (0.44, h7)
-  Kasie West. Everyone usually just says⟦ Harry⟧  →  ⟪This⟫ blog  (0.57, h7)
-  Oppenheimer-Volkoff limit following⟦ a⟧  →  heimer-Volkoff limit following⟪ a⟫ supern  (0.36, h7)
-  Activision. Given that both have military⟦ shooters⟧  →  . Given that both have military⟪ shooters⟫ coming  (0.67, h6)
- , but the NFL isn't, the⟦ team⟧  →   the NFL isn't, the⟪ team⟫ isn  (0.45, h6)

#### L9 kv3 c74 (head h7) — work 0.019, rate 0.001 | cos(k, init)=-0.07, cos(q, init)=0.28, cos(k, q)=-0.64

**Lens reads (trained; init in parentheses):**

- `key S`: """\n\n\n · }\n\n\n · ']\n\n\n · }\n\n\n\n · ]\n\n\n · "\n\n\n ·  }\n\n\n · ."\n\n\n  *(init:  astounding ·  Congratulations ·  arrivals ·  Interestingly ·  correctly)*
- `key S_z`: ographical · èles · gettext ·  Estates · erin · Months ·  HOLDERS · verified  *(init: ipment ·  Congratulations ·  succesfully ·  arrivals ·  arrested)*
- `key R`: phans · -process · dac ·  blackmail ·  transplant ·  Seed · grow · cript  *(init:  given ·  captive · ithmetic · given · itus)*
- `key R_z`:  skincare · -process ·  flor ·  meddling ·  bons ·  architects · growth · dac  *(init:  captive · _named · ithmetic ·  given · given)*
- `query S`:  speeds · speed ·  velocities · Motor ·  dancers ·  fleet ·  helicopters ·  framerate  *(init:  loaded ·  transport ·  fleet ·  carrier ·  airports)*
- `query S_z`:  QTimer · Motor ·  riders ·  UFC · speed ·  dancers ·  helicopters ·  speeds  *(init:  airports · /port · -port ·  carrier ·  loaded)*
- `query R`:  locom ·  equipment ·  stopwatch ·  equipments ·  physically ·  patrol ·  synchronized ·  pedestrians  *(init:  navigation ·  kidnapping · orts · boats ·  kidnapped)*
- `query R_z`:  locom ·  swimming ·  paddle ·  equipment ·  pedestrians ·  vibrator ·  stopwatch ·  melee  *(init:  navigation ·  provisioning ·  kidnapping ·  maneuvers · boats)*

**Top keys:**

-  Complicating matters is the fact that many entrepreneurs⟪ have⟫ an overly
- , a close ally of the Conservative government in Ottawa⟪,⟫ is lav
-  dynamics?⏎⏎When you answer those question you should most⟪ likely⟫ have a
-  Calculators.⏎⏎The Australian Food and Grocery Council limits⟪ its⟫ liability.
-  need to be in the book. This is the⟪ first⟫ time reading
-  pick just one. Anything by Kasie West.⟪ Everyone⟫ usually just
-  goal of genomic profiling in public health epidemiology is⟪ not⟫ really to
-  game (one of my personal favs), tr⟪ampoline⟫ time,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a time as well as a team of⟦ longer⟧  →   50-foot hook-and-line⟪ boats⟫ that  (0.24, h7)
- ⏎  4. Moderate activity,⟦ walking⟧  →  3. Light activity, occasional⟪ walking⟫,  (0.35, h7)
- one of my personal favs), tr⟦ampoline⟧  →   wearing them out. Think rope⟪ climbing⟫ and  (0.20, h7)
- , type or style of Buddhist meditation or⟦ concentration⟧  →   or style of Buddhist meditation or⟪ concentration⟫ practices  (0.37, h7)
-  there on the wire, hands flat,⟦ arms⟧  →   the wire, hands flat,⟪ arms⟫ out  (0.27, h6)
-  conducted exercises involving four ships with 60⟦ fighter⟧  →   involving four ships with 60⟪ fighter⟫ planes  (0.81, h7)

### L9 kv4

#### L9 kv4 c104 (head h8) — work 0.053, rate 0.000 | cos(k, init)=-0.01, cos(q, init)=0.01, cos(k, q)=-0.25

**Lens reads (trained; init in parentheses):**

- `key S`:  Vale ·  Tre · _one · _app · /in · ,True · _ne · _it  *(init: """\r\n\r\n · """\n\n\n · ...">\n · ...\n\n\n\n\n\n · "\r\n\r\n\r\n)*
- `key S_z`:  Vale ·  PROVIDED ·  frais · JOIN ·  glBegin · _values ·  TITLE · _app  *(init: iona · bilt · lington · .uk · IVO)*
- `key R`: \n · ells ·  legal ·  bases ·  fur ·  blur ·  base · esh  *(init: CMP · elpers · indi · ieties ·  acres)*
- `key R_z`: \n · ells ·  blur · ,\n ·  legal ·  fur ·  base ·  leaf  *(init:  renters ·  publisher · Editor · indi · .Geometry)*
- `query S`:  kinda ·  blatantly ·  folks ·  staunch ·  glean ·  heavily ·  burgeoning ·  blatant  *(init:  Katherine · tenant ·  Cust ·  collateral ·  Isabel)*
- `query S_z`:  tink ·  sangat ·  piss ·  slapped ·  Mick ·  fick ·  flam ·  dildo  *(init: uset · ToOne · verified · tenant ·  Jefferson)*
- `query R`: osa · igt · ` · ABA ·  promotions ·  offseason · -A ·  k  *(init: sts · Vault ·  private ·  Acres ·  secret)*
- `query R_z`: -s · osa · ` · -A · igt · ABA ·  promotions ·  k  *(init: sts · FormField · Vault · .Minimum ·  Acres)*

**Top keys:**

-  the site, I believe I know what people want⟪."⏎⏎⟫Warrior
-  insight. The patient gradually progresses toward dementia and paralysis⟪.⏎⏎⟫Pell
- , it's not provable using this specific reference⟪.⏎⏎⟫3)
-  to any more risk than regular day-to-day living⟪.⏎⏎⟫Now that
- + parent company decided to shut down Google+ entirely⟪.⏎⏎⟫Overall,
- true to his Jain philosophy of inwardly directed violence⟪).⏎⏎⟫Unfortunately,
-  to dissemination of highly similar but nonidentical clones⟪.⏎⏎⟫Gupt
- iyaku no Cinderella” by a long shot⟪.⏎⏎⟫2.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ? Would soy balance me out?⏎no⟦ reactions⟧  →  ⟪S⟫oya  (0.68, h9)
-  in Kansas City.⏎Photo: Charlie R⟦ied⟧  →  ⟪New⟫ Research  (0.88, h9)
-  (2004)⏎⏎by Ronald W.⟦ Gl⟧  →  ⟪201⟫5  (0.84, h9)
- 5669463776_afe945920⟦c⟧  →  ⟪Say⟫ it  (0.93, h9)
-  for minor variables like this. – ⟦ ch⟧  →  ⟪Take⟫ the  (0.63, h9)
- ⏎⏎How it works?⏎⏎⏎the price movement⟦ direction⟧  →  ⟪Gain⟫ up  (0.83, h9)

#### L9 kv4 c74 (head h8) — work 0.052, rate 0.000 | cos(k, init)=0.07, cos(q, init)=-0.14, cos(k, q)=-0.35

**Lens reads (trained; init in parentheses):**

- `key S`:  largely ·  hopefully ·  omnip ·  aren ·  arguably ·  blindly ·  preferably ·  ahead  *(init: """\n\n\n · '))\n\n\n · ='+ · .Binary · ificacion)*
- `key S_z`:  (> ·  (~ ·  seguir ·  predic ·  omnip ·  Yup ·  onsite ·  oi  *(init: _TRIANGLES · 481 · _objs · 568 · .Dir)*
- `key R`: \x92 ·  \n · &quot · idget · &# ·   \n · ...\n\n\n · ュ  *(init: (s · andle · IFF ·  storytelling · impse)*
- `key R_z`:  \n · idget · \x92 ·  forsk · -window · &# ·  [...]\n\n ·   \n  *(init: (s ·  storytelling · }], · IFF · Narr)*
- `query S`:  folks ·  churches ·  practitioners ·  motivations ·  battling ·  backstory ·  detailing ·  literally  *(init: chn · olith · frag · ết · cao)*
- `query S_z`:  churches ·  suing ·  practitioners ·  cites ·  labeled ·  legislature ·  detailing ·  blacks  *(init: ime · lyph · frag ·  wz · iens)*
- `query R`: aso · Later ·  Later ·  especially · elin ·  eventually ·  vill ·  internally  *(init: ة ·  focusing ·  V ·  inherently ·  narrative)*
- `query R_z`: Later · aso ·  especially ·  Later ·  ser ·  vill ·  EPA ·  eventually  *(init: ة ·  focusing ·  inherently · etry ·  Nat)*

**Top keys:**

-  using Youtube as their primary platform. More information about⟪ the⟫ company can
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  port 3389 although you can change this.⏎⏎⟪The⟫ other option
-  because you have hundreds of email accounts and going with⟪ the⟫ above mentioned
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are
-  during ovulation.⏎    FSH is released at⟪ the⟫ start of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  believed to have a "psychiatric illness⟦"⟧  →  ⟪Thursday⟫,  (0.61, h8)
-  present period of modern technical development, a⟦ dictatorship⟧  →   predecessors in history. It was⟪ the⟫ first  (0.36, h8)
-  the vari- ables described above in⟦ the⟧  →  ⟪Gain⟫ up  (0.50, h8)
- omid; Soya Isoflavones⟦ work⟧  →  ⟪S⟫oya  (0.37, h8)
-  him, even the most vituperative⟦ has⟧  →  ⟪Thursday⟫,  (0.24, h8)
-  clueless that the guy is into her⟦.⟧  →  , book nerd character haha.⟪ The⟫ female  (0.17, h8)

#### L9 kv4 c58 (head h8) — work 0.041, rate 0.000 | cos(k, init)=-0.09, cos(q, init)=0.55, cos(k, q)=-0.15

**Lens reads (trained; init in parentheses):**

- `key S`: ン ·  it · \td · td ·  Me ·  me ·  him ·  IT  *(init: ,F · ,D · aban · "], · ],\n)*
- `key S_z`: ン · に · ons · tin · 'n · ’n · med ·  SIM  *(init: oly · olls ·  (), · ,D · ,)*
- `key R`: \n · utz · ew · \r\n ·  privilege · &E · chrift · aired  *(init: sis · ikal ·  May · ctor · ums)*
- `key R_z`: \n ·  privilege · utz · chrift · \r\n · alach · &E · Verified  *(init: sis · istical · Collect ·  May · (sig)*
- `query S`:  sheer ·  overarching ·  looming ·  wholly ·  homeowners ·  Hartford ·  vastly ·  obscured  *(init:  exacerbated ·  vastly ·  perv ·  grotes ·  radically)*
- `query S_z`:  Morrow ·  Auckland ·  uphill ·  Akron ·  Hartford ·  Haupt ·  Covent ·  POSS  *(init:  intertw ·  immac ·  perv ·  bureaucr · _rgba)*
- `query R`:  floor ·  ..."\n ·  … · Cap · ld ·  entirely ·  regardless · ries  *(init:  and ·  [ ·  research · , ·  nap)*
- `query R_z`:  floor ·  regardless · Cap · ld ·  entirely ·  … ·  with · Cre  *(init:  and ·  nap ·  [ · , ·  point)*

**Top keys:**

-  1. If the ratio is to be ⟪1⟫ : 
-  I really wanted in a standing desk is some cub⟪bie⟫ space so
-  financial news, but what does it all mean?⏎⏎⟪It⟫'s rare
-  the site, I believe I know what people want⟪."⏎⏎⟫Warrior
-  insight. The patient gradually progresses toward dementia and paralysis⟪.⏎⏎⟫Pell
-  the new type of the uncritical recipient of orders⟪.”⏎⏎⟫Today the
-  have the more calories your body needs even while searching⟪.⏎⏎⟫Gyn
-  like “Media and Communications” or “Environmental Studies⟪.”⏎⏎⟫Colonel

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- -Timing at Evil Organization⏎Author /⟦ Cher⟧  →  ⟪Chapter⟫   (0.94, h9)
- ," in The Business Professor, updated September⟦ ⟧  →  ⟪Communication⟫ and  (0.95, h8)
- To the Editor: Gupta et al.⟦ raise⟧  →  ⟪⏎⏎⟫Volume  (0.80, h8)
- 5 Portland, OR⏎⏎Center for Problem⟦-O⟧  →  ⟪201⟫5  (0.89, h9)
- ⏎  • Visitor Address⏎    Th⟦orm⟧  →  ⟪•⟫ E  (0.90, h9)
- ographically romanized to shamatha) "⟦cal⟧  →  ⟪Psych⟫ology  (0.86, h8)

#### L9 kv4 c118 (head h9) — work 0.023, rate 0.000 | cos(k, init)=0.08, cos(q, init)=-0.05, cos(k, q)=-0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  a ·  I ·  an ·  they ·  you ·  her ·  You ·  do  *(init: """\n\n\n · __)\n\n\n · })\n\n\n ·  })\n\n\n · '))\n\n\n)*
- `key S_z`: UY · å · 方 ·  Ah ·  查 · ably ·  Say ·  \xa0 \xa0 \xa0 \xa0  *(init: .period · Animation · Iteration · .Percent · _COMPLETED)*
- `key R`: ius · imar · eking · -handed · edException ·  Poss · ":{\n · tingham  *(init: olated · cape · ardo · ystem ·  spit)*
- `key R_z`: qw · -handed · oping ·  Batch · ius ·  batch · kv · _fw  *(init: 987 · icipants · icient · olated ·  spit)*
- `query S`:  Tree ·  conflicting ·  nicer · _TREE ·  freelance · flex ·  ethnic ·  Federal  *(init: La · ithmetic · ög · .Inf · Ale)*
- `query S_z`: flex · icate · _TREE · -commit · .compress ·  freelance ·  -*- · Weekly  *(init: .INTER ·  Grain · .avg ·  Wasser · .period)*
- `query R`:  physical ·  tape ·  Physical ·  Phys ·  artwork ·  logistical · physical ·  physically  *(init:  October · adol · Fizz ·  deliveries ·  brewed)*
- `query R_z`:  physical ·  tape ·  Physical ·  Phys ·  logistical ·  art ·  produit ·  audio  *(init: Fizz ·  drip ·  slowdown ·  yum · adol)*

**Top keys:**

-  push their brand "Tru Society" and their⟪ clothing⟫ line "
- A with a tape measure and started looking around at⟪ furniture⟫, keeping
- ) is a lime-green, Nearctic Saturniid⟪ moth⟫ in the
- ," comprises a suite, type or style of Buddhist⟪ meditation⟫ or concentration
-  doesn't quite fit with the PHP part as migrating⟪ emails⟫ from one
-  achieve their potential through education, environmental restoration, sustainable⟪ agriculture⟫, reliable
-  by home gardeners for their elegant, showy⟪ flowers⟫. Both
-  to build a team that is meant for vintage-era⟪ hockey⟫. What

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  in turn generated practical arrangements in both military⟦ and⟧  →   turn generated practical arrangements in both⟪ military⟫ and  (0.81, h8)
-  tourists, local businesses, and host governments⟦ and⟧  →  , local businesses, and host⟪ governments⟫ and  (0.75, h8)
-  being done.⏎⏎⏎If we equate teaching⟦ and⟧  →   done.⏎⏎⏎If we equate⟪ teaching⟫ and  (0.80, h8)
-  capital on machines and 22 per cent⟦ on⟧  →   per cent of his capital on⟪ machines⟫ and  (0.84, h8)
-  tape measure and started looking around at furniture⟦,⟧  →   measure and started looking around at⟪ furniture⟫,  (0.71, h8)
-  about China's economy and its effect on⟦ American⟧  →   as concerns grow about China's⟪ economy⟫ and  (0.45, h8)

### L9 kv5

#### L9 kv5 c2 (head h10) — work 0.089, rate 0.000 | cos(k, init)=-0.06, cos(q, init)=0.10, cos(k, q)=-0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  Yup ·  omnip ·  escalation ·  scars · ®, ·  infrastructure · .capacity ·  acres  *(init: )}\n\n · };\n\n · ?>\n\n ·  .\n\n\n\n · @\n\n)*
- `key S_z`:  incap ·  Yup · avigation · copies · favicon · .capacity ·  idx ·  acres  *(init:  }; · onclick · asting ·  },\n · eners)*
- `key R`:  vs · owie ·  each · ュ · all · TS ·  exactly ·  \n  *(init: skin · ulers · again ·  faces ·  again)*
- `key R_z`:  \n ·  vs · ellar · 特 · mtree · ュ · 见 ·  self  *(init: skin ·  auf · ulers ·  faces ·  Infect)*
- `query S`:  abound ·  largely ·  tourist ·  freaking ·  understandably ·  arguably ·  supposedly ·  downright  *(init:  inflammatory ·  annoyance ·  viewers ·  Defensive ·  pollution)*
- `query S_z`:  tourist ·  anecd ·  abound ·  touted ·  downright ·  bumper ·  believable ·  garner  *(init:  persec · visitor ·  Cancel ·  migraine ·  irritation)*
- `query R`:  couple · asy ·  suspects ·  overnight ·  recently ·  yesterday ·  she ·  overseas  *(init: idine · osit ·  VOC · ugin ·  us)*
- `query R_z`:  suspects ·  overnight · =query · asy ·  beach ·  wool ·  chest ·  overseas  *(init:  PSD ·  DX ·  CSS · idine ·  in)*

**Top keys:**

-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  or determine whether a buyer’s offer is reasonable.⏎⏎⟪The⟫ process can
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat
-  to ensure an increase in value or economic efficiency for⟪ the⟫ company.
-       Shore movies. ⏎     We can't say⟪ the⟫ same for
-  your link it does not sound applicable at all.⟪ The⟫ market cares

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  up to 114 mm (4⟦.⟧  →  ⟪Act⟫ias  (0.92, h10)
-  gain 20%?⏎⏎⏎⏎⏎⏎⏎One litre⟦ of⟧  →  ⟪A⟫pt  (0.94, h10)
-  26:11, Mark 14⟦:⟧  →  ⟪Thursday⟫,  (0.89, h10)
-  of this year was Faking Normal by⟦ Courtney⟧  →  ⟪This⟫ blog  (0.85, h10)
- ⏎⏎Predator of Flame⏎⏎Laura a⟦woke⟧  →  ⟪Pred⟫ator  (0.89, h10)
-  consequences. CHAPTER 20 EMOTION ⟦529⟧  →  ⟪Gain⟫ up  (0.90, h10)

#### L9 kv5 c106 (head h10) — work 0.036, rate 0.002 | cos(k, init)=0.21, cos(q, init)=-0.26, cos(k, q)=-0.45

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  firstly ·  Helping ·  Soon ·  helping ·  largely ·  inkl ·  knowingly  *(init:  understandably ·  officially ·  vastly ·  largely ·  mostly)*
- `key S_z`:  inkl ·  rejo ·  memb ·  nett ·  Chall · avs ·  els ·  predomin  *(init:  externally ·  personn ·  almost ·  amongst ·  toujours)*
- `key R`: por ·  &# · &# ·  Review · \n \n ·  reversal ·  \n · &nbsp  *(init: inte · uve · inic · soles · Contents)*
- `key R_z`:  \n ·  reversal · Inspectable · UTOR ·  exhaust ·  &# ·  --- · &#  *(init: inte · ortal · issenschaft · inic · -General)*
- `query S`:  storefront ·  staples ·  whim ·  sheer ·  clums ·  Flesh ·  tremendous ·  squarely  *(init:  largely ·  greatly ·  understandably ·  heavily ·  vastly)*
- `query S_z`:  staples ·  Flesh ·  aver ·  storefront ·  counterparts ·  stools · Insn ·  toaster  *(init:  clich ·  frivol ·  kinds ·  later ·  reperc)*
- `query R`:  the · _live ·  live · mina · å · osta ·  Pra ·  co  *(init: oron · ?\n\n\n\n · YW ·  conven · awa)*
- `query R_z`: _live ·  the ·  at ·  live · å · 155 ·  Pra ·  automatically  *(init: oron · .Windows · YW · awa ·  conven)*

**Top keys:**

-  Guillermo Furniture Store Concepts Paper Sonora, Mexico⟪ was⟫ the ideal
-  scared? Why won’t you leave? 」⏎⏎⟪Her⟫ voice sounded
-  <<⏎⏎Shiritsu Ebisu Chuugaku⟪ –⟫ Go!
-  by striking an object such as a windshield or the⟪ brain⟫ undergoes
-  SUNY⏎Site Menu ▼⏎⏎Crimes⟪ Against⟫ Tourists
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  amazing how you kick i tired man when he is⟪ down⟫!" i
-  Cluster Evaluation⏎⏎Cite This Article⏎⏎⏎Highlight and⟪ copy⟫ the desired

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  after another, including against Yugoslavia in ⟦199⟧  →  ⟪Canadian⟫ high  (0.78, h10)
-  luna⏎(Linnaeus,⟦ ⟧  →  ⟪Act⟫ias  (0.94, h10)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.97, h10)
-  article as:"Communication and Individual Perception,"⟦ in⟧  →  ⟪Communication⟫ and  (0.89, h11)
-  to know about valuation⏎⏎Read time:⟦ ⟧  →  ⟪⏎⏎⟫Support  (0.87, h10)
- 2018⏎⏎As 2018 draws⟦ to⟧  →  ⟪Cy⟫ber  (0.91, h10)

#### L9 kv5 c31 (head h10) — work 0.024, rate 0.000 | cos(k, init)=-0.03, cos(q, init)=0.04, cos(k, q)=-0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  Pir ·  Gand · 558 · llib · Addon · Credential ·  escalation · /print  *(init:  Kids ·  Qual ·  qualifications · ,J ·  (~)*
- `key S_z`: unwrap ·  submodule · _enc · ина · Addon · Expired · Credential · .instrument  *(init:  hc ·  Qual · .case · students · _DETECT)*
- `key R`:  the · (self ·  themselves ·  each ·  vs ·  such ·  self · quiv  *(init: 4 · +\n ·  prere · ché · +\n\n)*
- `key R_z`: (self ·  the · quiv · 串 ·  self · 示 ·  such ·  this  *(init:  babe · ('../../../ · 4 · Girl ·  girls)*
- `query S`:  familiar ·  smallest ·  traditionally ·  simplest ·  Illinois ·  NCAA ·  Ohio ·  continually  *(init:  Pc · 975 · KN · .RadioButton · ôn)*
- `query S_z`:  trong ·  NCAA · iliar ·  Illinois ·  Ohio ·  smallest ·  familiar ·  turtles  *(init:  Pc · न · ュ · ôn · 相)*
- `query R`:  mankind ·  everyone · ż ·  everybody · zą ·  deflate ·  planner ·  system  *(init:  Colleges ·  colleges · uant · POWER ·  chromosome)*
- `query R_z`:  mankind · ż ·  everyone ·  deflate · HV ·  planner · zą · _bal  *(init:  Colleges ·  dar ·  . ·  suspend · POWER)*

**Top keys:**

-  to ensure an increase in value or economic efficiency for⟪ the⟫ company.
-  be set up a VPN back to your network in⟪ the⟫ USA.
-  affect post-transition plans.⏎⏎Even if you’re giving⟪ the⟫ company to
-  and open data, which brought value and purpose to⟪ the⟫ data—
- 3 and drawing 57.2 million visitors to⟪ the⟫ nation each
-       Shore movies. ⏎     We can't say⟪ the⟫ same for
-  in 2009. As an active user of⟪ the⟫ site,
-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of what planet Uranus is transiting⟦ in⟧  →   dependent upon your own astrological⟪ chart⟫ which  (0.30, h10)
-  and control of proteostasis⏎⏎Each⟦ cell⟧  →   of proteostasis⏎⏎Each⟪ cell⟫   (0.40, h10)
- If we equate teaching and learning in⟦ HE⟧  →   equate teaching and learning in⟪ HE⟫ to  (0.42, h11)
-  throughout the world but infrequent in the⟦ U⟧  →   world but infrequent in the⟪ U⟫.S  (0.58, h10)
- .You will read this book because you're⟦ already⟧  →  , the weakest book in the⟪ series⟫.  (0.47, h10)
-  and thinking about taking over the counter items⟦ to⟧  →  ⟪S⟫oya  (0.44, h10)

#### L9 kv5 c116 (head h10) — work 0.019, rate 0.000 | cos(k, init)=0.04, cos(q, init)=-0.05, cos(k, q)=-0.34

**Lens reads (trained; init in parentheses):**

- `key S`: cript ·  Eff · tokens · ussion ·  gif ·  messages ·  done ·  message  *(init: ============= · _bal · VISIBLE · .allow ·  :",)*
- `key S_z`: tokens · ussion · cript · :ss · .req ·  Gear ·  gifs ·  gif  *(init: .allow · аж · .getParent · ============= · .Dep)*
- `key R`:  Rounds ·  grat ·  écrit ·  rounds · variants ·  onstage ·  muzzle · amel  *(init:  [ · ottes ·  installation ·  [, ·  …)*
- `key R_z`:  grenades ·  Rounds ·  bols ·  grat ·  wearable · variants · _nc ·  muzzle  *(init:  [ · ottes ·  installation ·  telling ·  warned)*
- `query S`:  residents ·  Elves ·  local · -local ·  rural ·  sheds ·  urban · _pci  *(init: (tp · ('= ·  设置 · _HEADERS ·  {')*
- `query S_z`: .Bus ·  Elves · _pci · RICT · .null · unix · scss ·  residents  *(init: .vertices ·  Removes · 请输入 · .leave · ('\\\\)*
- `query R`:  town ·  nearby ·  campus ·  downtown ·  city ·  hometown ·  towns ·  local  *(init: amb · [,] ·  ': · -cost · _ctrl)*
- `query R_z`:  town ·  campus ·  downtown ·  city ·  hometown ·  nearby ·  mansion ·  towns  *(init: amb · _ctrl · [,] ·  ': · acobian)*

**Top keys:**

- 9. Stardust Light (Less Vocal)⏎ ⟪ ⟫10.
-  similar products at lower prices.⏎⏎In addition, Son⟪ora⟫ began to
- ian or the Artibonite Val⟪ley⟫ (perhaps
- . But there are plans to extend it to other⟪ cities⟫ and towns
-  my clothes, and I head towards Fureai⟪ Park⟫.⏎⏎Confirm
-  be an occupation of the past, of quaint island⟪ towns⟫ disconnected from
- ?⏎⏎I am sitting in South Africa. Our Head⟪ office⟫ is in
-  I know. Everyone is living together at Fraser's⟪ Ridge⟫. Jamie

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Haitian and building another major airport in⟦ Cap⟧  →  au Prince to Cap Hait⟪ian⟫ and  (0.44, h11)
-  map for ten minutes, I arrive at⟦ Depart⟧  →  , please head towards Departure⟪ Ward⟫   (0.59, h11)
-  on their feelings. Both live at a⟦ residential⟧  →   feelings. Both live at a⟪ residential⟫ center  (0.63, h11)
-  team that's headed over to Piest⟦any⟧  →  's headed over to Piest⟪any⟫,  (0.58, h11)
- . Everyone is living together at Fraser's⟦ Ridge⟧  →   is living together at Fraser's⟪ Ridge⟫.  (0.73, h11)
-  of Guillermo’s competitors currently only operating⟦ out⟧  →   prices.⏎⏎In addition, Son⟪ora⟫ began  (0.24, h10)

### L9 kv6

#### L9 kv6 c14 (head h13) — work 0.166, rate 0.000 | cos(k, init)=-0.16, cos(q, init)=0.10, cos(k, q)=-0.27

**Lens reads (trained; init in parentheses):**

- `key S`:  totally ·  therefore ·  Cle ·  learnt ·  breathe · ‘s ·  paid · amt  *(init:  continually ·  thankfully ·  primarily ·  hopefully ·  recently)*
- `key S_z`:  sua · amt · ogenerated · odynam ·  daar · ________ · 应 ·  dut  *(init:  likewise ·  previously · 我们 ·  periodically ·  continually)*
- `key R`: &nbsp ·  *,\n · anch · alk ·  &# · atural · kr · /oauth  *(init: %.\n\n · ".\n\n · ().\n · "." · mour)*
- `key R_z`: /oauth · atural ·  Juni ·  Depends · Setter · &nbsp · alk ·  synthetic  *(init: ".\n\n · %.\n\n · ").\n\n · .\n\n ·  García)*
- `query S`:  vastly ·  largely ·  abound ·  arguably ·  hugely ·  greatly ·  wildly ·  extraordinarily  *(init:  isActive ·  behaving ·  Dominion ·  startTime ·  consc)*
- `query S_z`:  folly ·  fearful ·  vastly ·  frivol ·  abound ·  thereof ·  aficion ·  extraordinarily  *(init:  isActive ·  consc · .epoch ·  gameOver ·  Dominion)*
- `query R`: fully ·  over ·  acc ·  dav ·  dec ·  home ·  more ·  several  *(init: Pen · (an · ital · ita · ".")*
- `query R_z`:  acc ·  over · fully ·  dav ·  more ·  dec · 成 · tu  *(init: (an · Pen · fu · uous · Aware)*

**Top keys:**

- , and put it right in front of the users⟪."⏎⏎⟫Martell
-  like “Media and Communications” or “Environmental Studies⟪.”⏎⏎⟫Colonel
-  the new type of the uncritical recipient of orders⟪.”⏎⏎⟫Today the
-  how he would be able to save his furniture business⟪.⏎⏎⟫Guill
-  to dissemination of highly similar but nonidentical clones⟪.⏎⏎⟫Gupt
-  a complete clone of your email account on both servers⟪.⏎⏎⟫Alternately
-  to discuss their response to this threat to their security⟪.⏎⏎⟫Military changes
-  idea how much data you need, at what frequency⟪.⏎⏎⟫share¦

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  express or implied, is given in connection⟦ with⟧  →  ⟪Learn⟫ About  (0.92, h13)
- ⏎⏎Pali Suttas · Mah⟦ay⟧  →  ⟪Psych⟫ology  (0.96, h13)
-  hour, totally wearing them out. Think⟦ rope⟧  →  ⟪Wednesday⟫,  (0.95, h13)
-  planes to Eastern Europe and ships to the⟦ Black⟧  →  ⟪Canadian⟫ high  (0.87, h13)
- ." Trump's foreign policy, if there⟦ is⟧  →  ⟪﻿⟫Us  (0.91, h13)
- , R. 1 Furthermore, we⟦ focused⟧  →  ⟪Gain⟫ up  (0.96, h13)

#### L9 kv6 c0 (head h12) — work 0.100, rate 0.000 | cos(k, init)=0.02, cos(q, init)=-0.12, cos(k, q)=-0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  workspace ·  spaces · 제 · Suit · space ·  section · 空 ·  sections  *(init: '))\n\n\n · ()))\n\n · .""" · )'],\n ·  LoginForm)*
- `key S_z`: 空 · power · tract · space · suit ·  Suit ·  spaces ·  Acts  *(init: NotSupportedException ·  Roosevelt ·  Eag ·  Sequential · .xlabel)*
- `key R`:  and ·  Either ·  Both · both · Both ·  However · IVA · however  *(init: atica · Out · acie ·  Out · .GetProperty)*
- `key R_z`: ORIZATION · 和 · .cookies ·  Either · IVA · ivable · 935 · Come  *(init: atica · Out ·  Out · "On · .GetProperty)*
- `query S`:  abound ·  greatly ·  desperately ·  hopefully ·  somewhat ·  admittedly ·  largely ·  continually  *(init: .$$ · .""" ·  ``( · ."""\n\n ·  Fifth)*
- `query S_z`:  contempor ·  predomin ·  aren ·  paving ·  clums ·  admittedly ·  geared ·  severed  *(init:  radix ·  Fifth ·  Longitude ·  Jed ·  ``()*
- `query R`:  figure ·  ` · \\_ · \n ·  ’ ·  figures · hai · rica  *(init: asma ·  qualifying ·  _____ ·  *\n\n\n ·  []\r\n)*
- `query R_z`: \\_ ·  ` ·  `. ·  figure ·  ’ · <br ·  `\\ · hai  *(init:  _____ · [] ·  qualifying ·  []\r\n · ?\r\n)*

**Top keys:**

-  make up for in leg height.⏎⏎In the desk⟪ and⟫ office furniture
-  Who uses this data and is there value to creating⟪ and⟫ maintaining it
-  important to take a look at the realities of building⟪ and⟫ living in
-  2) through long term help focused on building⟪ and⟫ encouraging strong
-  stakeholders engaged and the environment in which it will operate⟪ and⟫ a belief
-  a website to advise you when best to take si⟪ and⟫ what dosage
-  season and work can be effortlessly done without any snow⟪ and⟫ downpour
-  attitude isn't surprising considering the society he was born⟪ and⟫ brought up

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  like goto my pc. (I actually⟦ haven⟧  →  ⟪Take⟫ the  (0.93, h12)
- ⏎only $10⏎Minimum option price⟦⏎⏎⟧  →  ⟪Gain⟫ up  (0.86, h12)
-  ago!⏎⏎The Fiery Cross Reviews⏎⏎⟦ ⟧  →  ⟪Read⟫ The  (0.87, h12)
-  average adult diet of 8,700⟦ kil⟧  →  ⟪Learn⟫ About  (0.83, h12)
-  star whose remnant core exceeds the Opp⟦en⟧  →  ⟪Saturday⟫,  (0.89, h12)
-  852 1023?⏎⏎⏎⏎⏎⏎⏎How⟦ is⟧  →  ⟪A⟫pt  (0.94, h12)

#### L9 kv6 c56 (head h13) — work 0.020, rate 0.007 | cos(k, init)=0.16, cos(q, init)=0.14, cos(k, q)=-0.34

**Lens reads (trained; init in parentheses):**

- `key S`: +, ·  hopefully ·  widely ·  Yet ·  reportedly · ?, ·  Soon · maybe  *(init: ël · lec · *l · whether · ín)*
- `key S_z`: -vs · -side ·  dece ·  (~ ·  memb · dif · +, · Opts  *(init: ； · ‐ · ‑ · \t        · \t )*
- `key R`: &quot ·  \n · ''\n ·  nowrap · &nbsp · \n \n ·  reverse · \x80\x99  *(init: quel · #$ ·  Cod · (code · Card)*
- `key R_z`:  \n ·  --- · .Department · Inspectable ·  nowrap ·  reverse · uplicates ·  Más  *(init:  Cod · Card · (code ·  Gö · quel)*
- `query S`:  hopefully ·  somehow ·  supposedly ·  basically ·  somewhat ·  almost ·  frankly ·  purposely  *(init:  sopr ·  Shel ·  orchest ·  Prel ·  lantern)*
- `query S_z`: 同时 ·  stressful ·  somehow ·  honestly · -setting ·  hesitant ·  angst · .settings  *(init:  Shel ·  sopr ·  orchest ·  parc ·  laisse)*
- `query R`: оя · ……\n\n ·  her ·  Einsatz ·  grounding ·  advisers ·  ALSO · ined  *(init: cheon · CO · aco · oven · ovid)*
- `query R_z`: TC · ined · ……\n\n · оя ·  grounding ·  ALSO · igned ·  advisers  *(init: cheon · IV · * · CO · 章)*

**Top keys:**

- elle’ tale of first love is hard to resist⟪⏎⏎⟫Gabri
-  impacted becuase of global FSNamesystem lock⟪⏎⏎⏎⏎⟫    •
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •
- 1 4 5 6 18 Next⟪⏎⟫"y
- aku — solarblade @ 6:12 am⟪⏎⏎⏎⟫Track Listing
-  of the flowers to identify lilies and orchids⟪.⏎⏎⏎⟫    L
- ⏎⏎The lights are on⏎⏎What's Happening⟪⏎⏎⟫The Biggest
-  sets behind a smokestack in Kansas City.⏎Photo⟪:⟫ Charlie R

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  more abstract vector spaces we need to generalize⟦ the⟧  →  ⟪Gain⟫ up  (0.87, h13)
- artmentalization⏎⏎Academic article⏎⟦ ⟧  →  ⟪•⟫ E  (0.85, h13)
-  of material. The higher the check is⟦,⟧  →  ⟪Home⟫ Ren  (0.81, h13)
-  20,000 eggs has the salmon⟦ella⟧  →  ⟪Written⟫ by  (0.82, h13)
- ) in the diet or poor absorption of⟦ the⟧  →  ⟪Thursday⟫,  (0.82, h13)
-  the violations that occurred in the body.⟦ Therefore⟧  →  ⟪G⟫yn  (0.91, h13)

#### L9 kv6 c86 (head h13) — work 0.020, rate 0.000 | cos(k, init)=-0.10, cos(q, init)=0.05, cos(k, q)=-0.15

**Lens reads (trained; init in parentheses):**

- `key S`: .arr · ен ·  nod ·  Didn ·  lik ·  scar · car · doesn  *(init:  Samantha · .proxy ·  Athena · avra ·  Albania)*
- `key S_z`:  ogr · rar · .arr ·  antic ·  randint ·  Jar ·  ini · _enc  *(init:  abdomen · .proxy ·  Samantha ·  Athena ·  senha)*
- `key R`: all ·  and ·  without ·  all ·  the ·  until ·  themselves ·  if  *(init: awei ·  itself · ique · .Mask · ates)*
- `key R_z`:  without · all ·  until · 062 · -time ·  all ·  the · -headed  *(init: awei · etimes · .Mask · Hugh · ique)*
- `query S`:  responses ·  predominantly · /response ·  predominant ·  psycho ·  personality ·  POWER ·  Majority  *(init:  software ·  panel ·  panels ·  propaganda ·  Software)*
- `query S_z`: /response ·  pesos ·  Majority ·  POWER ·  responses ·  expansion ·  psycho · _POWER  *(init:  Catalyst ·  github · MetaData ·  panels ·  APIs)*
- `query R`:  consumed ·  stakes · ASC ·  apost · iances ·  Este ·  Stick ·  matching  *(init:  has ·  are ·  may ·  is ·  consists)*
- `query R_z`:  Este ·  Stick ·  consumed ·  apost ·  matching · ASC ·  stick · け  *(init:  has ·  are ·  consists ·  may ·  is)*

**Top keys:**

-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
-  affect post-transition plans.⏎⏎Even if you’re giving⟪ the⟫ company to
-  to ensure an increase in value or economic efficiency for⟪ the⟫ company.
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  have not come across a song that IS tied to⟪ the⟫ series and
-  be set up a VPN back to your network in⟪ the⟫ USA.
-  end product is incredibly valuable to creating and contributing to⟪ the⟫ narrative about
-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  administration, the previous American policy on arms⟦ supplies⟧  →   countries in an arms embargo to⟪ the⟫ Middle  (0.57, h13)
-  point for forecasting? http://www.sp⟦ider⟧  →  ⟪Take⟫ the  (0.89, h13)
-  in "Gabrielle."⏎(Ent⟦ertainment⟧  →  ⟪Review⟫:  (0.90, h13)
-  leech off Activision anymore, CEO⟦ Bobby⟧  →  ⟪The⟫ Biggest  (0.91, h13)
-  meant for vintage-era hockey. What-the⟦-⟧  →   vintage-era hockey. What-the⟪-⟫#@  (0.66, h12)
-  Taylor got some love from TSN's⟦ Sports⟧  →  ⟪Wednesday⟫,  (0.86, h13)

### L9 kv7

#### L9 kv7 c94 (head h15) — work 0.039, rate 0.000 | cos(k, init)=0.12, cos(q, init)=-0.11, cos(k, q)=-0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  acres ·  paralyzed · ®, ·  carbon ·  nin · avigation ·  trilogy ·  stub  *(init: Elizabeth · _CONFIGURATION ·  Elizabeth · JECTION · abella)*
- `key S_z`: avigation ·  acres ·  agon ·  incap · copies · imagin ·  stub ·  Servlet  *(init: Escort · 束 ·  ceremonies · ughters ·  cones)*
- `key R`:  each ·  the ·  vs · 见 ·  respectively ·  another · tsky · UGE  *(init:  pé ·  Gothic · iple ·  tertiary · EDITOR)*
- `key R_z`: 见 · 特 · auer · ),\n ·  the · lsen ·  each ·  this  *(init:  Gothic ·  pé · EDITOR · .symmetric ·  tertiary)*
- `query S`:  questionable ·  Ironically ·  ironically ·  vendors ·  ubiquitous ·  freaking ·  abound ·  quirky  *(init:  Basil ·  Palace · Anne ·  Bowen ·  Thames)*
- `query S_z`:  hashtags ·  vendors ·  Jewelry ·  mogul ·  stranger ·  Ironically ·  strangers ·  questionable  *(init:  Thames ·  Bowen ·  Basil ·  Suffolk · castle)*
- `query R`:  ourselves · ** ·  ** ·  international · **( ·  INTERNATIONAL ·  Fleming ·  outlaw  *(init:  inspector · alleries ·  studio ·  Inspector ·  inspections)*
- `query R_z`:  RF ·  INTERNATIONAL ·  Fleming ·  outlaw · -for · **( · ** ·  international  *(init:  inspector · alleries ·  inspections ·  Gothic · *u)*

**Top keys:**

-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  to ensure an increase in value or economic efficiency for⟪ the⟫ company.
-       Shore movies. ⏎     We can't say⟪ the⟫ same for
-  port 3389 although you can change this.⏎⏎⟪The⟫ other option
-  Leaf Logo encrusted across his sternum.⟪ The⟫ microscopic media

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . Roofing materials are extravagant not neglect⟦ing⟧  →  ⟪Home⟫ Ren  (0.64, h15)
-  • Component/s: None⏎    •⟦ Labels⟧  →  ⟪Uploaded⟫ image  (0.63, h14)
-  longer being barefooted and for once⟦ in⟧  →  ⟪Cele⟫brate  (0.57, h15)
-  email address has changed to⏎⏎Thanks lo⟦vel⟧  →  ⟪This⟫ blog  (0.81, h15)
-  art. Complicating matters is the⟦ fact⟧  →  . Complicating matters is⟪ the⟫ fact  (0.47, h14)
-  (Redirected from Luna moth)⏎⟦Jump⟧  →  ⟪Act⟫ias  (0.82, h14)

#### L9 kv7 c41 (head h14) — work 0.025, rate 0.000 | cos(k, init)=-0.04, cos(q, init)=0.21, cos(k, q)=-0.57

**Lens reads (trained; init in parentheses):**

- `key S`:  😉\n\n ·  🙂\n\n ·  :)\n\n · }))\n · \n\t\t\t\t\n · )>\n · !!)\n · }}\n  *(init:  rather ·  perhaps ·  nicer ·  mint ·  nice)*
- `key S_z`: NESS · OLD · Lastly · .os ·  Lastly · ember · ESS · 518  *(init: _FROM · _sources ·  più · .social ·  BASE)*
- `key R`:  observer · anke · put · wig ·  SHIPPING ·  complimentary · pak · endum  *(init: lfw ·  etc · NST · ASF ·  plus)*
- `key R_z`:  observer ·  SHIPPING · uggestions ·  drift ·  watchers ·  observers ·  complimentary ·  placebo  *(init: lfw · NST · 景 ·  +( · ASF)*
- `query S`:  Guitar · violent · (player ·  cock ·  fist · Fight · Songs ·  songs  *(init: STIT · stdio · $', · '''\n\n ·                                       )*
- `query S_z`:  Guitar · violent · aurant · (player · Fight · .feed ·  fist ·  Armed  *(init: staticmethod · anager · GLenum · .randrange · \tstatic)*
- `query R`:  sexually ·  prey · .getText ·  rape ·  food · icket · sex · arty  *(init: asio · elan · national · nation · -national)*
- `query R_z`:  rape ·  sexually ·  menggunakan ·  rhythm ·  prey · AB · MJ ·  cricket  *(init: national · asio · recogn · -national · nation)*

**Top keys:**

-  these efforts?⏎⏎Conduct a Data Inventory⏎⏎Keep⟪ in⟫ mind this
-  Guillermo has been producing high quality products, mainly⟪ chairs⟫ and tables
-  connections endorsed him for are blogging, social media,⟪ journalism⟫, and
- , writing, reading and calculating. The right controls⟪ visual⟫-spatial
-  when a DFSClient request a new block for a⟪ file⟫.⏎⏎     
- . The list covers 128 products including fruit,⟪ pork⟫, and
-  and tourism; major economic crimes (e.g.,⟪ robbery⟫, burglary
-  plug in a few important items like my⟪ laptop⟫.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  guise of using technology as a replacement for⟦ instruments⟧  →   using technology as a replacement for⟪ instruments⟫ that  (0.54, h14)
- , compressed, bid/ask vs.⟦ trades⟧  →  , bid/ask vs.⟪ trades⟫,  (0.81, h14)
-  J. Peak⏎⏎The Problem of Crimes⟦ Against⟧  →  �⏎⏎Crimes Against Tour⟪ists⟫⏎⏎  (0.60, h14)
-  is so clueless that the guy is⟦ into⟧  →   is so clueless that the⟪ guy⟫ is  (0.36, h14)
-  or no strenuous activity, e.g⟦.⟧  →   with little or no strenuous⟪ activity⟫,  (0.41, h15)
- . Lily flowers typically have six stam⟦ens⟧  →   flowers typically have six stam⟪ens⟫ within  (0.70, h14)

#### L9 kv7 c66 (head h14) — work 0.024, rate 0.000 | cos(k, init)=-0.05, cos(q, init)=0.08, cos(k, q)=-0.57

**Lens reads (trained; init in parentheses):**

- `key S`:  getMax · asin · .getMax · _maximum · .maximum · -Un ·  totaled · (currency  *(init:  spoof ·  onward ·  undergoing ·  magnificent ·  astonishing)*
- `key S_z`: .maximum ·  getMax · _planes · .getMax · _maximum · .setType · .getClient · .Country  *(init: MOVED · (dot · .xx · subseteq · golden)*
- `key R`:  famously ·  e ·  natural ·  refuse ·  ///< ·  isolation · esen · elong  *(init: outh · str · tl · specified · orts)*
- `key R_z`:  e ·  refuse · Char ·  natural · Declared · =====\n · ">% · Stored  *(init: outh · str · (str · tl · specified)*
- `query S`:  blog ·  comment ·  lately ·  commentary ·  article ·  discussion ·  helpful ·  blogs  *(init: ***\n\n · !!!\n\n · },\n\n · ]\r\n\r\n · ATORS)*
- `query S_z`:  Editors ·  blog ·  repost ·  bloggers ·  comment ·  meantime ·  fellowship ·  spoiler  *(init: ATORS · dney · _Base · vis · .Version)*
- `query R`:  blog ·  Blog · -blog ·  coment ·  commenter ·  Forum ·  repost ·  readers  *(init:  abbreviation ·  acronym · ODO ·  abbreviated ·  abbrev)*
- `query R_z`:  blog ·  Blog · -blog ·  Forum ·  Patreon ·  coment ·  repost ·  forum  *(init:  abbreviation ·  acronym ·  abbreviated ·  abbrev · ='')*

**Top keys:**

- , at what frequency.⏎⏎share¦improve this⟪ answer⟫⏎Back
-  Pfeiffer’s text are sections added by the⟪ editor⟫ to define
-  deviation of his philosophy.⏎⏎⏎anilkurup said⟪...⏎⏎⟫The allegation
- 'll find more options.⏎⏎share¦improve this⟪ answer⟫⏎⏎As
-  was a production server.)⏎⏎share¦improve this⟪ answer⟫⏎⏎You
-  where he thought the investment dollars were flowing.⏎⏎Here⟪'s⟫ part of
-  – Flamin’ Groovies⏎⏎⏎⏎In my last⟪ blog⟫ post I
-  there. Rather than hide it away, I'm⟪ including⟫ rebutt

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  at what frequency.⏎⏎share¦improve⟦ this⟧  →   12:14⏎⏎1⟪ Answer⟫   (0.31, h14)
- Academic article⏎  • Show author⟦(s⟧  →  ademic article⏎  • Show⟪ author⟫(s  (0.25, h14)
- ¦improve this answer⏎I up⟦v⟧  →  prove this answer⏎I up⟪v⟫oted  (0.43, h14)
-  this page. I've reposted it⟦ below⟧  →  . I've reposted it⟪ below⟫.⏎⏎  (0.22, h15)
-  determined in two parts. In a later⟦ post⟧  →   two parts. In a later⟪ post⟫ we  (0.51, h14)
-  the context of a short (ish)⟦ blog⟧  →   of a short (ish)⟪ blog⟫ post  (0.29, h14)

#### L9 kv7 c4 (head h15) — work 0.021, rate 0.000 | cos(k, init)=0.08, cos(q, init)=-0.15, cos(k, q)=-0.27

**Lens reads (trained; init in parentheses):**

- `key S`:  ballistic ·  Rand ·  principle · _is ·  Vale ·  Principle · _bit ·  WIN  *(init: ])\r\n · ]))\r\n · )]\r\n · ']))\n\n · )]\n\n)*
- `key S_z`: appid · _PTR · bill ·  Rand · dio ·  Valor · _bit ·  Vale  *(init: >-- · exclude · anford · ewed ·  #-)*
- `key R`: \n · lessly · \n\n ·  – · umes ·  excuses · \r\n ·  face  *(init: letcher · kest · ,the · …the · age)*
- `key R_z`: \n · lessly ·  – ·  TO · \n\n · umes ·  intr ·  excuses  *(init: ,the · Marcus ·  arg ·  cbo · 启)*
- `query S`:  HUGE ·  woman ·  brutal ·  molecule ·  Populate ·  huge · baby ·  scaffold  *(init:  conflicts · war ·  conflict ·  communities ·  wounds)*
- `query S_z`:  exemple ·  molecule ·  scaffold ·  Slave ·  hashmap ·  vascular ·  Recru ·  Populate  *(init: war · Christopher ·  Scholar · ustum · knife)*
- `query R`:  early ·  When ·  At · али · .Simple · early · anten · :\n\n\n  *(init:  blunt · (method ·  tools ·  directly · -ground)*
- `query R_z`:  When ·  At · .Simple ·  Mapper · али ·  Minneapolis ·  salsa · _At  *(init: (method ·  blunt ·  directly ·  tools ·  direct)*

**Top keys:**

-  to disagree,' settling their differences as friends and allies⟪.⏎⏎⟫    At
-  Definitely their worst A-side after becoming major for sure⟪.⏎⏎⟫3.
-  insight. The patient gradually progresses toward dementia and paralysis⟪.⏎⏎⟫Pell
-  duct and the gland area is reddish and swollen⟪.⏎⏎⟫Diagnosis
- , it's not provable using this specific reference⟪.⏎⏎⟫3)
-  This is not going to get any better anytime soon⟪.⏎⏎⟫Vesa
-  the site, I believe I know what people want⟪."⏎⏎⟫Warrior
-  are spaced every eight to ten weeks beginning in March⟪.⏎⏎⟫Females

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ,' settling their differences as friends and allies⟦.⏎⏎⟧  →   their differences as friends and allies⟪.⏎⏎⟫     (0.22, h14)
-  they work in pretty much an identical manner⟦.⏎⟧  →   counter items to boost fertility.⏎⏎⟪   ⟫ So  (0.09, h14)
- ai January 19, 2013⟦⏎⏎⟧  →   19, 2013⟪⏎⏎⟫Filed  (0.62, h14)
-  doing something, typically to achieve an aim⟦⏎⏎⟧  →  , typically to achieve an aim⟪⏎⏎⟫1  (0.49, h15)
-  here, four nits to pick:⏎⏎⟦ ⟧  →   four nits to pick:⏎⏎⟪ ⟫   (0.36, h15)
-  flowers to identify lilies and orchids⟦.⏎⏎⏎⟧  →   identify lilies and orchids⟪.⏎⏎⏎⟫     (0.51, h15)

### L14 kv0

#### L14 kv0 c48 (head h1) — work 0.044, rate 0.000 | cos(k, init)=0.14, cos(q, init)=-0.15, cos(k, q)=-0.28

**Lens reads (trained; init in parentheses):**

- `key S`:  taper ·  foyer ·  tub ·  bart ·  termed ·  poet ·  coined ·  butto  *(init: 012 ·  Car · _vehicle · _STYLE · ARS)*
- `key S_z`:  kaufen ·  sele ·  ciclo ·  porta ·  filt ·  Chron · _filt ·  aute  *(init: _STYLE · _UUID ·  ------------- ·  Killing ·  BUTTON)*
- `key R`: ...</ · acus · later ·  her · &eacute · optional · -& · .eng  *(init: allery · er · rip ·  lights ·  dedication)*
- `key R_z`: .eng · _bases · ,& · ...</ ·  →\n\n ·  =>\n · acus · -&  *(init: GO · allery ·  lights · loses ·  dedication)*
- `query S`:  looming ·  freaking ·  downright ·  abound ·  vastly ·  probably ·  hopefully ·  heavily  *(init: .getText · ------------------------------------------------ · STIT · 137 · scribed)*
- `query S_z`:  equally ·  irres ·  escapes ·  exagger ·  improvis ·  uneasy ·  wilderness · curities  *(init: _CELL · .Keys · getText · .tagName · charAt)*
- `query R`: VPN · •\n\n ·  chuck · apons ·  ster ·  Silicon · pace ·  anonymity  *(init:  sider · igans ·  Lantern · ken ·  Attachment)*
- `query R_z`: VPN · •\n\n ·  chuck ·  ster ·  Silicon ·  padding · apons · Sil  *(init:  bel · SK ·  yard ·  Scr · 857)*

**Top keys:**

-  I too wanted to build a solar-powered tiny house⟪.⟫ But as
-  just treating the symptoms, leaving the gaping wound untouched⟪.⟫ A strategic
-  be if the NBA were a quasi-governmental agency⟪.⟫ Wait ...⏎⏎
-  of illness is small, can be a daunting task⟪.⟫ Management will
-  clearly different.⏎⏎He must be from the Leader class⟪.⟫ The combat
-  evils that ⏎      lurk inside will be erased⟪.⟫ There lies
-  Huxley discusses the role and use of propaganda⟪.⟫ Specifically how
-  suspects, wishing to avoid problems or a return trip⟪.⟫6 Tour

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  lawlessness–we are doomed. It⟦’s⟧  →   looking in windows and checking doors⟪.⟫ You  (0.05, h1)
-  the Egypt-Israel Peace Treaty (1979⟦).⏎⏎⟧  →   deep friendship and mutual respect.⏎⏎⏎⟪ ⟫ •  (0.16, h1)
-  wrong, since hockey is played on ice⟦.⏎⟧  →   four nits to pick:⏎⏎⟪ ⟫   (0.07, h1)
-  In fact, the argument has been made⟦ before⟧  →  . on April 29,⟪ ⟫201  (0.08, h1)
-  more of a special occasion thing," he⟦ adds⟧  →   themselves," Jednorowicz⟪ notes⟫.  (0.19, h1)
-  not the only culinary creation to suffer this⟦ fate⟧  →  Written by Ingredient⟪⏎⏎⟫E  (0.15, h1)

#### L14 kv0 c25 (head h0) — work 0.031, rate 0.000 | cos(k, init)=0.06, cos(q, init)=-0.20, cos(k, q)=-0.09

**Lens reads (trained; init in parentheses):**

- `key S`: _routes · _instr · -mediated · _attrib · _rhs ·  DISCLAIMED ·  penalties ·  Retorna  *(init: 265 · Network · 295 ·  Parties ·  network)*
- `key S_z`: _rhs · coded · orderby · -mediated · TabIndex · _matched · _attrib · _manual  *(init:  readFile ·  worship ·  Parties · "http · ________________________________)*
- `key R`: s · later · un ·  her ·  she ·  his · Std ·  hers  *(init: kek · ation · rd · istic · те)*
- `key R_z`: Std · .nih ·  counter · s · .appspot · ISED ·  then · .nlm  *(init: ation · istic · их · bas · kek)*
- `query S`: """\r\n\r\n · ')\r\n\r\n · ()))\n\n · """\n\n · """\n\n\n · ])\r\n\r\n · '))\n\n\n · ())\r\n\r\n  *(init: ako · б · рос · ENE · _names)*
- `query S_z`: .…\n\n · ,...\n\n · ！\n\n · ())\n\n\n ·  ...\n\n · ())\r\n\r\n · ()\r\n\r\n\r\n ·  {\r\n  *(init: _dns · _Form · Species ·  Aurora · alez)*
- `query R`: xac ·  methodologies ·  freedoms · ți ·  inherit · ategories ·  classifications · reatest  *(init: women ·  women ·  congreg · ..."\n · [].)*
- `query R_z`:  methodologies · lists · ategories · reatest · xac ·  ¦\\ · atures · loquent  *(init:  congreg · women ·  non · etwork ·  stations)*

**Top keys:**

-  I too wanted to build a solar-powered tiny house⟪.⟫ But as
-  travels to Haiti thinking about how best to help Haiti⟪.⟫ I am
-  a simple click, seems too facile to be useful⟪.⟫ Mashable
-  data, prove data value, and create data resilience⟪?⟫ At what
-  just treating the symptoms, leaving the gaping wound untouched⟪.⟫ A strategic
-  evils that ⏎      lurk inside will be erased⟪.⟫ There lies
-  of illness is small, can be a daunting task⟪.⟫ Management will
-  pitching staff to Frank and Jamie McCourt's divorce⟪.⟫ But you

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Kansas City.⏎⏎The sun sets behind a⟦ smoke⟧  →  The sun sets behind a smoke⟪stack⟫ in  (0.80, h0)
-  book (if not, what’s your⟦ favorite⟧  →  . Did you have a favorite⟪ childhood⟫ book  (0.36, h0)
-  was going to struggle to plug in⟦ a⟧  →   realized was that, because⟪ regular⟫ homes  (0.55, h0)
- ization about the present, and especially an⟦ obsessive⟧  →   Our thoughts are principally an obsessive⟪ concern⟫ with  (0.67, h0)
-   I kind of like the nature of⟦ the⟧  →   nice, but some of the⟪ melodies⟫ between  (0.22, h0)
-  submandibular gland duct with the⟦ rest⟧  →   Most stones (75%) are⟪ found⟫ in  (0.61, h0)

#### L14 kv0 c54 (head h1) — work 0.025, rate 0.000 | cos(k, init)=-0.04, cos(q, init)=0.14, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  a · ْ · 1 ·  an · ´s · ि · -s ·  they  *(init:  achieving ·  achieved ·  achieve ·  achieves ·  Achie)*
- `key S_z`: itized · ized · izes · ization · igated · ueling · imated · veled  *(init:  achieving ·  achieved ·  Achie ·  arriving ·  achie)*
- `key R`: ses · sing · immer · ustralian · xffffff · rait · dition ·  narrow  *(init: “She · holding · eeper · "She · anzi)*
- `key R_z`: xffffff · sing ·  narrow · ction · dition · atics · immer ·  possible  *(init: “She · holding · eeper · "She · lst)*
- `query S`: `.\n\n · ']);\n\n · )).\n · ])\r\n\r\n · ']}\n ·      \n\n · }))\n\n · !");\n\n  *(init: 586 · ]])\n\n · (TreeNode · .Le · Le)*
- `query S_z`: ?). ·                                                                                                 · ))? · /.\n · }}} · ''. · '});\n · DEFINED  *(init:  Sutton · :last ·  VALUES · .MONTH · aceous)*
- `query R`: ———— · ———————— ·  —\n\n ·  Game · orem · ———————————————— · noc · EventListener  *(init: ARENT ·  obt ·  Duchess ·  maiden · udit)*
- `query R_z`: ———— ·  Game · ———————— · ducers · lying · EventListener · noc · lers  *(init: ARENT ·  Duchess ·  sac ·  obt ·  Estate)*

**Top keys:**

-  continue the series on game writing on Wednesday, yet⟪ Chuck⟫ Wendig
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
- .)⏎⏎This is mostly a smartass way of saying⟪ Kid⟫ Taylor got
- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
- . Everyone is living together at Fraser's Ridge.⟪ Jamie⟫ gets called
-  a place for both concepts, but a place like⟪ Chuck⟫ E.
-  one looks clearly different.⏎⏎He must be from the⟪ Leader⟫ class.
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , you could hardly do it now.⟦ But⟧  →   the army by the Governor and⟪ Roger⟫ is  (0.59, h1)
-  flaws is actually how good-hearted everyone is⟦.⟧  →   piano and directs the singers.⟪ Martin⟫ (  (0.11, h1)
- , I believe I know what people want⟦."⏎⏎⟧  →  /26/2012 --⟪ Mart⟫ell  (0.20, h1)
-  a message board has already expressed concern that⟦ "⟧  →  , 2008⏎⏎Kid⟪ Taylor⟫ is  (0.30, h1)
-  them into quasi-governmental agencies.⏎⏎And⟦ if⟧  →   tape.⏎⏎The only way that⟪ Sterling⟫'s  (0.28, h1)
-  listen to.  I actually found myself⟦ enjoying⟧  →   to the series and is about⟪ Rock⟫ Lee  (0.40, h1)

#### L14 kv0 c17 (head h1) — work 0.024, rate 0.000 | cos(k, init)=0.02, cos(q, init)=0.09, cos(k, q)=-0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  tea ·  bar · {n ·  ant ·  Th · {i · \tT · _n  *(init:  amounts ·  amount · amount ·  lamps ·  lamp)*
- `key S_z`:  kaufen · _thread · (mm · (cache ·  bar · _lock · /order ·  hen  *(init: .amount ·  amounts ·  Lamp ·  lamps · amount)*
- `key R`:  both · other ·  their · others ·  she · ét ·  visible ·  everyone  *(init: plier · ly · ening ·  xlink ·  infield)*
- `key R_z`:  both ·  visible · ét · other ·  their · Avg · arith ·  say  *(init: plier ·  xlink · ening ·  infield · lients)*
- `query S`: ')\r\n\r\n · """\r\n\r\n · ]\r\n\r\n · ))\r\n\r\n · ()))\n\n · ])\r\n\r\n · ())\r\n\r\n · )]\n\n  *(init: _Remove · arend · oure · 137 · AREN)*
- `query S_z`: }@ · #!/ · ugal · 718 · pre ·  ])\n\n · 022 · )r  *(init:  calle · idders · .randrange · getter · incre)*
- `query R`: udev · trib · trak · \\- · Creature ·  TestUtils ·  imperialism · oref  *(init:  arbit · Jeff · .amount ·  Joomla ·  ListItem)*
- `query R_z`: udev · Creature · \\- · ormsg · trib · trak ·  strand ·  cep  *(init:  arbit · /Game · .amount · Jeff ·  Joomla)*

**Top keys:**

-  you to live a more environmentally-friendly and sustainable life⟪.⟫ Many people
-  is a complex process—part science, part art⟪.⟫ Complic
-  just treating the symptoms, leaving the gaping wound untouched⟪.⟫ A strategic
- ards, and practitioners this transformation is more than welcome⟪.⟫ This is
-  be if the NBA were a quasi-governmental agency⟪.⟫ Wait ...⏎⏎
-  a simple click, seems too facile to be useful⟪.⟫ Mashable
-  evils that ⏎      lurk inside will be erased⟪.⟫ There lies
-  exemplifies the Canadian elite’s embrace of militarism⟪.⟫ Until recently

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  can make a feminine contour. Code of⟦ G⟧  →  G⟪yn⟫o  (0.61, h0)
- , and CPG industries.⏎⏎LinkedIn's⟦ End⟧  →  ment For LinkedIn's Endorse⟪ments⟫⏎⏎  (0.50, h0)
-  migrating emails from one Imap to another⟦ I⟧  →   as migrating emails from one I⟪map⟫ to  (0.75, h0)
-  made, but it failed miserably.⟦ Seattle⟧  →  cent) lawsuit against the Seattle⟪ Seahawks⟫.⏎⏎  (0.59, h1)
-  a website to advise you when best to⟦ take⟧  →  S⟪oya⟫ Iso  (0.78, h0)
-  San Francisco or Seattle, try building [⟦a⟧  →  What Are the Hot Markets for⟪ Convenience⟫ Store  (0.43, h0)

### L14 kv1

#### L14 kv1 c26 (head h3) — work 0.052, rate 0.000 | cos(k, init)=0.18, cos(q, init)=-0.20, cos(k, q)=-0.37

**Lens reads (trained; init in parentheses):**

- `key S`:  rhythm ·  poison ·  remedies ·  boon ·  Interface ·  Talent ·  tone ·  rhythms  *(init:  Reese · DEVICE · 224 ·  Rebecca ·  recycling)*
- `key S_z`:  rhythm · ainter · hythm ·  Pact ·  oxide ·  descent ·  Ethan ·  Talent  *(init: Recipes ·  Reese · itches · insurance · eties)*
- `key R`: ore ·  whole ·  above · \n ·  same ·  entire ·  following ·  full  *(init: ermann · Ã · erset · viso · uv)*
- `key R_z`: \n · ore ·  whole · erc ·  full ·  above ·  either ·  conduct  *(init: ='${ · ermann · viso ·                                                                   · ☆)*
- `query S`:  HUGE ·  anymore ·  abound ·  freaking ·  angst ·  yeah ·  huge ·  basically  *(init: ."""\n · """\r\n\r\n · """\n\n\n · """\n · """\r\n)*
- `query S_z`:  muito ·  uh ·  oi ·  etc ·  lol ·  plutôt ·  ppl · …..  *(init:  Freund · _DEPEND · (MouseEvent · urer · _EOF)*
- `query R`: \xad ·  … · ¬ · \xa0\xa0\xa0 ·  “… ·  [...]\n\n · \xa0 · ‐  *(init: 's · "-- ·  (' ·  (" · --)*
- `query R_z`: \xad · ¬ ·  \xad · ¦ · \xads · „ · (\n\n ·  …  *(init:  (" ·  (' · "-- · 's ·  (--)*

**Top keys:**

-  enough in the book to keep you, but on⟪ the⟫ whole it
-  read the leaflet which comes with the medicine packet⟪ for⟫ a list
-  hinting at the joys of a Christmas to come⟪?⏎⏎⏎⟫Of course
- ization of rational discourse is exploited in modern dictatorships⟪:⏎⏎⏎⟫And from
-  But they are mourning his loss of "free speech⟪."⏎⏎⏎⟫Yeah,
-  Sortie⏎⏎We are finally doing something evil-like⟪.⏎⏎⏎⟫It is
-  imperfections, which are easy enough to live with⟪.⏎⏎⏎⟫Much of
-  Most Ridiculous Thing I’ve Heard⟪⏎⏎⟫You hear

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you scared? Why won’t you leave⟦?⟧  →   woman crying tears of blood.⏎⏎⟪「⟫ Why  (0.72, h3)
- ale then we can start to see the⟦ difference⟧  →   joys of a Christmas to come⟪?⏎⏎⏎⟫Of  (0.47, h3)
-  not letting mismatched socks get in the⟦ way⟧  →  Here are my Mumbai Winter favourites⟪ :⏎⏎⟫en  (0.58, h3)
-  who is unwilling to work shall not eat⟦.'⟧  →  14:7 reads: "⟪ ...⟫ and  (0.39, h3)
-  your link it does not sound applicable at⟦ all⟧  →  share¦improve this answer⟪⏎⟫Back  (0.26, h3)
-  them to the will of one man.⟦ .⟧  →   the will of one man.⟪ .⟫ .  (0.57, h3)

#### L14 kv1 c47 (head h2) — work 0.044, rate 0.000 | cos(k, init)=0.14, cos(q, init)=-0.68, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`: _IO ·  Lloyd · STIT · /H · KR · .Ok · 588 · 860  *(init: ARR · _THREADS · ILA · 958 · Animal)*
- `key S_z`:  Lloyd · acionales · _WRONLY · Norm ·  QLineEdit · REG · ORY · -solid  *(init: ILA · !, · (xpath · _thread ·  WHERE)*
- `key R`:  some ·  the ·  plenty ·  these ·  any · lots ·  including ·  a  *(init: onas · …) · ...) · imest · TEX)*
- `key R_z`:  some ·  plenty ·  including · lots ·  along ·  which ·  whatever ·  lots  *(init: onas · TEX ·  lover · …) · ...))*
- `query S`: “\n\n · 》 · "- · \u200b\n\n · !!!\n · ???\n\n · ""\n · ==\n  *(init: """\r\n\r\n · _sequence · .generated · """\n\n · ayo)*
- `query S_z`: "- · “\n\n · 》 · ~/ · ¦= · ==\n · [/ · writers  *(init: oute · _submit · _queryset · onal · anine)*
- `query R`: Be · The · Bo · Go · As · St · At · De  *(init:  = ·  Till ·  \\% · porno ·  $)*
- `query R_z`: We · Im · Bo · Do · Al · At · As · Com  *(init: porno ·  lay ·  \\ · mojom ·  Till)*

**Top keys:**

- You find a grow-op in your rental. You⟪ call⟫ the police
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  American President Truman extended recognition to the new state,⟪ the⟫ beginning of
-  would be easy to promise a solution to that in⟪ the⟫ context of
-  continue everyday".⏎⏎These two individuals have come together for⟪ the⟫ sole purpose
-  ⏎⏎Here are the rules:⏎2. Post⟪ the⟫ award’s
-  consoles arrive. Ah, the madness. That's⟪ the⟫ future,
-  up every now and then in forums.⏎⏎I suppose⟪ the⟫ claim that

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ative Studies⏎Culture · List of Topics⟦⏎⏎⟧  →  Noble Eightfold Path⏎⟪The⟫ Five  (0.99, h2)
-  of highly similar but nonidentical clones⟦.⏎⏎⟧  →  3), 520.⏎⏎To⟪ the⟫ Editor  (0.19, h2)
-  Disco lights flashed. Everyone perked up⟦.⏎⏎⟧  →   show. Yes, it is⟪ the⟫ train  (0.93, h2)
-  for sure.⏎⏎3. Hobo Brazil⟦⏎⏎⟧  →   a song that IS tied to⟪ the⟫ series  (0.33, h2)
-  a period only 2-3 years⟦;⏎⏎⟧  →   by hormones, which act over⟪ the⟫ plac  (0.98, h2)
-  experience tells me that this is a mistake⟦.⏎⟧  →   can solve their problems, and⟪ the⟫ people  (0.94, h2)

#### L14 kv1 c44 (head h2) — work 0.034, rate 0.000 | cos(k, init)=0.04, cos(q, init)=-0.19, cos(k, q)=-0.15

**Lens reads (trained; init in parentheses):**

- `key S`: Serialized · REFERENCES · SocketAddress · _WRAP · _NAMESPACE · ############################################################################ · Artifact · ############################################################  *(init: \tsize ·  city · \tbody · City ·  size)*
- `key S_z`:  frameborder · resolver · .getService · _nullable ·  StringBuffer · _NAMESPACE · .shutdown · modifiers  *(init: \tsize · ,size · _load · =size ·  city)*
- `key R`:  aforementioned · Don ·  original ·  experimental ·  Don ·  above ·  easiest ·  origin  *(init: \xa0 · \xa0\n ·  \xa0 \xa0 \xa0 \xa0 ·  \xa0 · \xa0\xa0)*
- `key R_z`:  experimental · Don ·  Don ·  ongoing ·  interaction ·  original · 以 · .want  *(init: \xa0\n · \xa0 ·  \xa0 \xa0 \xa0 \xa0 ·  \xa0 ·  $\\)*
- `query S`:  cock ·  gig ·  Ecc ·  tub ·  Ox ·  Rob · -int ·  ox  *(init: 40 · 30 · 880 · 840 · 740)*
- `query S_z`:  cock · cl ·  Ox ·  Rob · Rain ·  Rain ·  Rip · -ag  *(init: .status · istency · ability · arma ·  Accuracy)*
- `query R`: op · am · ag · ol · ro · om · en · av  *(init: :I ·  best · vron · CTOR · ORIES)*
- `query R_z`: qu · ag · ol · op · en · um · om · am  *(init: :I · CTOR ·  best · idge · vron)*

**Top keys:**

-  restaurant owner that the risk of illness is small,⟪ can⟫ be a
-  around at furniture, keeping an open mind to what⟪ could⟫ be used
-  lifestyle factors such as stress, posture, and exercise⟪ may⟫ help to
-  Google⏎    Look at the center of the flowers⟪ to⟫ identify l
-  mention what were his moderated views. I suppose just⟪ to⟫ confirm this
-  engaged so everyone can enjoy the experience. "This⟪ could⟫ be done
-  local, wild-caught fish. While fish farming⟪ can⟫ absolutely be
-  of your company.⏎⏎1. Differing expectations⟪ can⟫ cause conflict

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  her idea for the film.⏎⏎As Arch⟦amb⟧  →   engaging young couple, who happen⟪ to⟫ have  (0.65, h2)
-  is not really to determine “whether such⟦ isol⟧  →   health epidemiology is not really⟪ to⟫ determine  (0.41, h2)
-  would sell at premium prices. Unfortunately,⟦ Guill⟧  →   for Guillermo’s Furniture Store⟪ to⟫ thrive  (0.60, h2)
-  separate and live independently after that. These⟦ cater⟧  →   Canada and northern regions, they⟪ can⟫ live  (0.20, h2)
- i, and in the case of the⟦ Sans⟧  →   Buddhist meditation or concentration practices designed⟪ to⟫ enhance  (0.26, h2)
- -inflammatory painkillers, rather than par⟦acet⟧  →   posture, and exercise may help⟪ to⟫ prevent  (0.36, h2)

#### L14 kv1 c45 (head h2) — work 0.033, rate 0.020 | cos(k, init)=0.14, cos(q, init)=-0.32, cos(k, q)=-0.08

**Lens reads (trained; init in parentheses):**

- `key S`: у · ])\r\n\r\n · -the · '\r\n\r\n ·  )\r\n\r\n · ))\r\n\r\n · :', ·  the  *(init:  )\r\n\r\n ·  ).\n\n ·  )\n\n\n ·  )\r\n ·  tc)*
- `key S_z`:  '+' · =' · ('# · ('(' · !=' ·  '(' ·  ### ·  '['  *(init:  SCSI ·  apo · orz · 203 ·  Ralph)*
- `key R`: ses ·  same ·  entire ·  sheer ·  actual ·  various · /of ·  rest  *(init:  earth ·  Earth ·  eventual ·  reached · osph)*
- `key R_z`: /of ·  sheer ·  various · ses ·  actual · tems · 者 ·  prime  *(init:  earth ·  Earth ·  reached · osph ·  spacecraft)*
- `query S`:  freaking ·  basically ·  somehow ·  rampant ·  tremendously ·  supposedly ·  desperately ·  constantly  *(init: """\n · """\r\n\r\n · """\n\n · """\r\n · ."""\n)*
- `query S_z`:  irritated ·  mentality ·  realizing ·  randomized ·  mentioning ·  iterating ·  wasting ·  frustrated  *(init: AW · иг · \\M · VAR · AAC)*
- `query R`:  "** ·  their ·  themselves ·  whole ·  already ·  $ · ogne ·  fibers  *(init: ON · N · × · W · 0)*
- `query R_z`:  "** ·  already ·  whole · isé ·  themselves ·  fibers ·  their · ogne  *(init: ON · × · Ah · x · γ)*

**Top keys:**

-  be sending 200 Canadian military trainers to Ukraine.⏎⏎⟪The⟫ $2
-  metro Boston and not in metro New York. For⟪ the⟫ vast majority
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  emotional response noticed in the chart can often mean in⟪ the⟫ event the
-  would not be a disaster for China, mainly because⟪ the⟫ U.
-  type of the uncritical recipient of orders.”⏎⏎Today⟪ the⟫ art of
- ) lawsuit against the Seattle Seahawks.⏎⏎We said that⟪ the⟫ argument was
- , it is unlikely you would die from it.⟪ The⟫ general consensus

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , and the first big releases of of⟦ the⟧  →  , 2013)⏎⏎The⟪ summer⟫ is  (0.44, h2)
-  2015 Portland, OR⏎⏎Center⟦ for⟧  →  2015 Portland, OR⏎⏎⟪Center⟫ for  (0.60, h2)
-  also recognize a local high school student for⟦ their⟧  →   teams. Each month, the⟪ units⟫ also  (0.14, h2)
-  games in. Only if Brian Burke with⟦ his⟧  →   games in. Only if Brian⟪ Burke⟫ with  (0.20, h2)
- inja." In such cases, everything about⟦ their⟧  →  .⏎⏎LinkedIn's Endorsements⟪ feature⟫,  (0.05, h2)
- ).⏎In the Summer, I really keep⟦ my⟧  →   the day time, and a⟪ fruit⟫ infusion  (0.08, h2)

### L14 kv2

#### L14 kv2 c75 (head h5) — work 0.030, rate 0.000 | cos(k, init)=0.29, cos(q, init)=-0.58, cos(k, q)=-0.53

**Lens reads (trained; init in parentheses):**

- `key S`: _routes · _ACC · AREN · ertation · onde ·  AS · ام · oure  *(init: AREN · _dimension · ayo · _variance · Config)*
- `key S_z`: ascript ·  asia · .sprites · _pack · _EXTENSIONS ·  projet · _submit · _ACC  *(init: _DOCUMENT · .notification ·  UserProfile · .UPDATE · Configure)*
- `key R`: allery · \n ·  co ·  full ·  )\n ·  equivalent · abl · \n\n  *(init: edly ·  range ·  worst ·  Range · ounded)*
- `key R_z`: \n · \n\n ·  pr ·  co · iento ·  stress ·  )\n ·  cast  *(init:  range ·  Range ·  borderline ·  worst · 75)*
- `query S`:  largely ·  decidedly ·  wholly ·  downright ·  squarely ·  officially ·  arguably ·  desperately  *(init: """\r\n\r\n · ()))\n\n · """\n\n · """\n · ."""\n)*
- `query S_z`:  Easily · .bootstrapcdn ·  unwitting ·  Highly ·  reportedly · asily · Ultimately ·  highly  *(init: 873 · amon · 723 · .proj · olas)*
- `query R`:  \u200b ·  » ·  Cbd ·  cbd · ¶ · <br · \u200c · \u200b  *(init:  worse ·  Bedrooms ·  median ·  Snapdragon · ivic)*
- `query R_z`:  \u200b · \u200c · ¶ ·  cbd ·  » ·  Cbd · <br · \u200b  *(init:  worse · }' ·  moderately ·  Bedrooms · ivic)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
- 211 Oct / Nov 2009⏎⏎Pin It⟪⏎⏎⟫FRFI
- Twenty-Nine Medical Causes of “Schizophrenia⟪”⏎⏎⟫Excerpt
-  wiki⏎Add New Page⏎⏎Ad blocker interference detected⟪!⏎⏎⏎⏎⟫Oh boy
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
- 's do it!' and then it happened". ⟪⏎⏎⟫Two guys
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎only $10⏎Minimum option price⟦⏎⏎⟧  →   $10⏎Minimum option price⟪⏎⏎⟫How  (0.70, h5)
-  and/or a location⏎⏎Find a Lawyer⟦⏎⏎⟧  →   a location⏎⏎Find a Lawyer⟪⏎⏎⟫More  (0.30, h5)
-  than a couple of days at a time⟦.⏎⏎⟧  →  ⟪This⟫   (0.52, h4)
-  person they look up to". ⏎⏎⟦Tr⟧  →   great heights beyond imagination. Tr⟪u⟫ Def  (0.81, h5)
- pest, maybe. In case you are⟦ ⟧  →   maybe. In case you are⟪ ⟫licensed  (0.28, h5)
-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.71, h4)

#### L14 kv2 c6 (head h5) — work 0.019, rate 0.000 | cos(k, init)=0.07, cos(q, init)=0.00, cos(k, q)=-0.17

**Lens reads (trained; init in parentheses):**

- `key S`:  App ·  Te ·  app ·  IT ·  tutor ·  Tour ·  TV · و  *(init: ORA · 560 · аг · _rectangle · ANTE)*
- `key S_z`: Tour ·  QApplication ·  Ents ·  voy ·  Tour ·  tutor ·  useState · UIT  *(init: ORA · _collision · ARRY · _ARROW · inha)*
- `key R`: ′ · _hi · omi ·  , ·  #{ ·  – ·  land · vere  *(init:  adjacent ·  nearest · bk · previous ·  preceding)*
- `key R_z`: _hi ·  , ·  ( · omi ·  – ·  : ·  land ·  #{  *(init:  adjacent · bk · previous · <_ · /comments)*
- `query S`:  rampant ·  abound ·  outright ·  cleanly ·  mainstream ·  blatant ·  staunch ·  blatantly  *(init: """\n · """\r\n\r\n · """\n\n · ."""\n · """\n\n\n)*
- `query S_z`:  overrun ·  cleanly ·  outskirts ·  cleanliness ·  intact ·  plush ·  staple ·  staples  *(init: _collision · (vertex · _bucket · uckles · _ports)*
- `query R`:  Eag ·  imaginable ·  usually ·  gal · agem ·  outside ·  everyday · wort  *(init:  aggress · igans · arie · ング · acent)*
- `query R_z`:  Eag ·  imaginable ·  usually ·  gal · agem ·  outside ·  everyday · wort  *(init:  aggress · arie · ング ·  outside · icious)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- Site Menu ▼⏎⏎Crimes Against Tourists⟪⏎⏎⟫Guide No
-  wiki⏎Add New Page⏎⏎Ad blocker interference detected⟪!⏎⏎⏎⏎⟫Oh boy
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
-  Salivary Gland⏎Salivary Stones⟪⏎⏎⟫Saliv
-  Master of Man, hence the similar title.smoke⟪⏎⏎⟫Predator
- Information on the use of egg whites in cocktail recipes⟪⏎⏎⟫Raw eggs

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , then how much did he spend on⟦ machines⟧  →  age is still there) ?⟪⏎⏎⏎⏎⏎⏎⏎⟫A  (0.24, h5)
-  keeps their attention strong and receptive to your⟦ content⟧  →   the effective impact of your message⟪ overall⟫.⏎  (0.43, h5)
-  or an Accredited Practising Dietitian⟦ (⟧  →   Accredited Practising Dietitian⟪ (⟫as  (0.83, h5)
-  general consensus should then be; eating raw⟦ eggs⟧  →   it is not worth it,⟪ simply⟫ to  (0.44, h5)
- ⏎Order: Lepidoptera⟦⏎⟧  →  : Lepidoptera⟪⏎⟫Family  (0.23, h5)
- Her voice sounded as if it was ringing⟦ right⟧  →   sounded as if it was ringing⟪ right⟫ inside  (0.59, h5)

#### L14 kv2 c2 (head h4) — work 0.019, rate 0.000 | cos(k, init)=-0.01, cos(q, init)=0.17, cos(k, q)=-0.38

**Lens reads (trained; init in parentheses):**

- `key S`:  Sass ·  sut ·  TAS ·  Bag ·  aide ·  SAS ·  meme ·  textiles  *(init: ")},\n · ')}\n · $t · "No · ."""\n)*
- `key S_z`:  REP ·  Sass ·  Bras ·  Slee ·  SIMD ·  acl ·  fds ·  ASA  *(init: "No · "Not · .No · No ·  Martinez)*
- `key R`: udas ·  Cbd ·  \\% · _hi ·  ® ·  legal ·  analogy ·  :  *(init:  nor ·  anymore ·  anywhere ·  any ·  necessarily)*
- `key R_z`:  Cbd · _hi ·  \\% · udas ·  \\$ ·  legal ·  ® ·  :  *(init:  nor ·  anymore ·  necessarily ·  anywhere ·  whatsoever)*
- `query S`: (T · """\r\n\r\n · _answer · К · .Qu · """\n · .W · ."""\n  *(init: .Y · _no ·  No · "No · .K)*
- `query S_z`: vertex ·  Vertex ·  vertex · Vertex · -height ·  initialize ·  vertices · _constant  *(init: ,no ·  No · \tno · :no · "No)*
- `query R`:  little · start ·  start ·  attention ·  tiny · pin ·  Little ·  worlds  *(init:  just ·  simply ·  nor ·  nothing ·  least)*
- `query R_z`:  little ·  Little ·  start · start · =start · =target ·  starting ·  starts  *(init:  just ·  simply ·  minim ·  nor ·  least)*

**Top keys:**

-  shape, and has tons of space inside the desktop⟪.⏎⏎⟫IKEA
-  But first, Huxley’s definition of propaganda⟪:⏎⏎⟫There are
-  insight. The patient gradually progresses toward dementia and paralysis⟪.⏎⏎⟫Pell
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  wiki⏎Add New Page⏎⏎Ad blocker interference detected⟪!⏎⏎⏎⏎⟫Oh boy
-  Master of Man, hence the similar title.smoke⟪⏎⏎⟫Predator
- 211 Oct / Nov 2009⏎⏎Pin It⟪⏎⏎⟫FRFI

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  body then kick starts production of FSH⟦ (⟧  →   kick starts production of FSH⟪ (⟫F  (0.84, h4)
- ⏎⏎High density environments Their person- al⟦ and⟧  →   density environments Their person- al⟪ and⟫ social  (0.71, h4)
-  found myself enjoying every minute of this and⟦ definitely⟧  →   enjoying every minute of this and⟪ definitely⟫ is  (0.55, h4)
-  fluid. The brain works by sending neuro⟦-⟧  →   The brain works by sending neuro⟪-⟫chemical  (0.65, h4)
-  core exceeds the Oppenheimer-Volk⟦off⟧  →   the Oppenheimer-Volk⟪off⟫ limit  (0.59, h4)
-  enough to keep me reading. And I⟦ will⟧  →   keep me reading. And I⟪ will⟫ admit  (0.43, h4)

#### L14 kv2 c107 (head h5) — work 0.017, rate 0.000 | cos(k, init)=-0.09, cos(q, init)=0.04, cos(k, q)=-0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  plane ·  sprite ·  planes ·  mildly ·  largely ·  tend ·  heading ·  vaguely  *(init: On · -On ·  On · -on ·  ON)*
- `key S_z`:  plane · mute ·  consts ·  Plane ·  SIMD ·  planes ·  RID ·  Isle  *(init: -on · On · /on · -On ·  ON)*
- `key R`:  / · udas ·  - · izia · _hi · tex · itos ·  (  *(init: wards · /off ·  behalf · boarding ·  occasion)*
- `key R_z`:  ( ·  - · _hi ·  / · tex · udas · flt · itos  *(init: /off ·  commentaire · (on · SIDE · wards)*
- `query S`: """\r\n\r\n · ]\r\n\r\n · """\n\n · ()))\n\n · ])\r\n\r\n · ")\r\n · }")\n\n · """\n  *(init:  impactful ·  increasingly ·  inevitably ·  intentionally ·  invaluable)*
- `query S_z`:  ¦\n ·  ¦\r\n · License ·  License · iones ·  =>\n · ICE · ام  *(init: .setFocus · DisplayName · challenge · FullPath ·  fingerprints)*
- `query R`:  wholly ·  Totally ·  totally ·  SAME ·  Entire · onymous ·  whole ·  entire  *(init:  globally ·  outside ·  online ·  outdoors ·  abroad)*
- `query R_z`:  Totally ·  totally ·  wholly ·  Entire ·  FullName · FULL ·  FULL ·  whole  *(init:  globally ·  outside ·  outdoors ·  online ·  worldwide)*

**Top keys:**

-  to be that person they look up to". ⟪⏎⏎⟫Tru
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  the information provided by the Daily Intake Calculators⟪.⏎⏎⟫The Australian
-  and it remedies one of the major flaws of LinkedIn⟪.⏎⏎⟫The best
- 211 Oct / Nov 2009⏎⏎Pin It⟪⏎⏎⟫FRFI
-  facts about sustainable fisheries and farmed seafood, etc⟪.⏎⏎⟫haag
- ⏎⏎The lights are on⏎⏎What's Happening⟪⏎⏎⟫The Biggest
-  Gynecomastia will find on its own⟪.⏎⏎⟫In the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  about 97 seconds. FSNamesystem⟦.get⟧  →   addStoredBlock() and get⟪Additional⟫Block  (0.20, h4)
-  He continually stated other commands that were less⟦ ⏎⟧  →   newbies to trample over⟪.⏎⟫      (0.05, h4)
- -74), the Camp David Accords⟦ (⟧  →  ), the Camp David Accords⟪ (⟫197  (0.61, h4)
-  years and his sons have been working ha⟦ag⟧  →   his sons have been working ha⟪ag⟫and  (0.41, h4)
-  simply allow RDC connections locally.⏎⏎share⟦¦⟧  →   was a production server.)⏎⏎share⟪¦⟫im  (0.37, h4)
- , leading to dissemination of highly similar but⟦ non⟧  →   to dissemination of highly similar but⟪ non⟫ident  (0.46, h4)

### L14 kv3

#### L14 kv3 c85 (head h7) — work 0.031, rate 0.000 | cos(k, init)=0.11, cos(q, init)=-0.19, cos(k, q)=-0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  now ·  some ·  done ·  there ·  Now ·  things · Now · now  *(init: Expression ·  Construction ·  Tennessee ·  construction · Construction)*
- `key S_z`: now · ensure · \tnow · sure ·  Now · Now · own · .exists  *(init: Expression ·  Construction ·  Resize ·  Construct · agation)*
- `key R`:  behalf ·  whole · eyer ·  entire · eking · lessly · /from · fully  *(init: reeze · icient · resa · uler · inha)*
- `key R_z`: iating · -même · tems ·  sorte ·  behalf · fully · eking · arily  *(init: reeze · icient ·  Gal · orgen · resa)*
- `query S`: "\r\n\r\n\r\n · ()))\n\n · )\r\n\r\n\r\n · )\n\n\n\n\n · ]\n\n\n\n · ')\n\n\n\n · \r\n\r\n\r\n · '\n\n\n\n  *(init: _username · Option · ап · \tK · $password)*
- `query S_z`: ernational · ERICAN · american · frican ·  […]\n\n · European · LEGAL · Another  *(init: \twrite ·  Button ·  Calls ·  Username ·  Timer)*
- `query R`:  proverb · /delete · /th · ses ·  handful · iminal · .named ·  shovel  *(init:  weekly ·  charges ·  mascara · weekly ·  vouchers)*
- `query R_z`: /delete ·  proverb · /th ·  superhero · .named ·  shovel · ented ·  wave  *(init:  weekly ·  email ·  Comey · weekly ·  SQL)*

**Top keys:**

-  secure of all options -- I could be wrong,⟪ but⟫ I wouldn
-  raw egg, by convincing a bar or restaurant owner⟪ that⟫ the risk
-  manipulate their mobile device like a traditional TV remote.⏎⏎⟪"⟫Youtube just
-  the day, you could hardly do it now.⟪ But⟫, when
-  this ode to the human spirit unfolds in a Montreal⟪ choir⟫ room at
-  questions for your nominees.⏎So here goes!⏎⏎The⟪ Book⟫ Travelers
- , I change into the combatant suit in the⟪ locker⟫ room.⏎
- ora began to expand and grow due to a large⟪ retailer⟫ whose nation

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  already. In fact... Your existence is⟦ a⟧  →  . And there's always a⟪ loophole⟫ out  (0.70, h7)
-  the young woman from developing.⏎⏎⏎One of⟦ the⟧  →   creates the central conflict in the⟪ film⟫ when  (0.21, h7)
-  the context of a short (ish)⟦ blog⟧  →   of a short (ish)⟪ blog⟫ post  (0.71, h6)
-  (2007). Escherichia⟦ coli⟧  →  . Escherichia coli⟪ Cluster⟫ Evaluation  (0.31, h7)
-  And blockchain?⏎⏎The official theory says that⟦ a⟧  →  .⏎⏎1. What is a⟪ cryptocurrency⟫?  (0.50, h7)
- -sided headache, and many people with a⟦ migraine⟧  →   of coffee - a caffeine withdrawal⟪ headache⟫.⏎  (0.17, h7)

#### L14 kv3 c60 (head h6) — work 0.028, rate 0.000 | cos(k, init)=-0.03, cos(q, init)=-0.02, cos(k, q)=-0.52

**Lens reads (trained; init in parentheses):**

- `key S`:  few · know · veral ·  sure · have ·  a ·  know · maybe  *(init:  unw ·  Ung · _Un · ु · >w)*
- `key S_z`: onder · liest · hower · lest · 763 · clude · eker · want  *(init:  unw ·  Ung · Invest ·  Wert ·  protester)*
- `key R`: /disable · rer · -eyed · iggers · /how · igger · LY · SOR  *(init: ed · edy · ulsive · ь · herits)*
- `key R_z`: iggers · OrCreate · SOR · rer · /disable ·  little ·  negative · .xlim  *(init: edy · ed · ulsive · (ro · herits)*
- `query S`: Communication ·  communication ·  communications ·  Communication ·  media ·  tech · /dev ·  reading  *(init:  freaking ·  weird ·  unwanted ·  protesters ·  atroc)*
- `query S_z`: /dev · .IO · Reading · Communication · (media · Audio ·  sexual ·  reading  *(init:  unw ·  irrit ·  unh ·  Irr ·  uncont)*
- `query R`:  consum · uria ·  limb · port · ogue ·  recreational · 流 · oustic  *(init:  cord ·  imp ·  Mun ·  uw ·  uns)*
- `query R_z`:  consum ·  limb ·  recreational · uria · 流 · ogue · oustic · 水  *(init:  cord ·  Mun ·  imp ·  UW ·  Van)*

**Top keys:**

-  the contents of the data structure that it protects.⟪ The⟫ global FS
-  whiny phase. It's good to know at⟪ least⟫ one person
-  the transits to your Moon and Venus. Exactly⟪ what⟫ is the
-  had to back out a few times for each hole⟪.⏎⏎⟫After the
-  secure of all options -- I could be wrong,⟪ but⟫ I wouldn
- , refer to "peace" and "pacification⟪".⟫ The meaning
-  achieve their potential through education, environmental restoration, sustainable⟪ agriculture⟫, reliable
-  of Crimes Against Tourists⏎⏎This guide addresses tourist⟪ crime⟫, beginning

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  potential through education, environmental restoration, sustainable⟦ agriculture⟧  →   education, environmental restoration, sustainable⟪ agriculture⟫,  (0.87, h6)
-  my promise to continue the series on game⟦ writing⟧  →   to continue the series on game⟪ writing⟫ on  (0.74, h6)
-  work (unless it's Section 7⟦ speech⟧  →  unless it's Section 7⟪ speech⟫).  (0.55, h6)
- u Def has been on rampage with his⟦ music⟧  →   has been on rampage with his⟪ music⟫ career  (0.75, h6)
- . The third potential solution was discovered through⟦ communication⟧  →   third potential solution was discovered through⟪ communication⟫ with  (0.89, h6)
- other-oriented” speech and thereby, enhance⟦ communication⟧  →  ” speech and thereby, enhance⟪ communication⟫ skills  (0.67, h6)

#### L14 kv3 c59 (head h7) — work 0.026, rate 0.000 | cos(k, init)=-0.02, cos(q, init)=0.09, cos(k, q)=-0.62

**Lens reads (trained; init in parentheses):**

- `key S`:  now ·  situation ·  further ·  overall ·  there · There ·  own ·  actually  *(init: yi · Chinese · Hy · Por · ani)*
- `key S_z`: scenario · -eff · Expect · Away · -being · However · none · HERE  *(init: yi · sgi · Por · Hy · (poly)*
- `key R`: 功 · bsites ·  » · ually · ances ·  busy · η ·  pot  *(init: fter · abit ·  Master · udit · abd)*
- `key R_z`: 功 · ually · bsites ·  busy ·  pot · QRS · η ·  »  *(init: fter ·  Master · abit · abd ·  PGA)*
- `query S`:  butterflies ·  baseball ·  Japanese ·  chickens ·  infant ·  chimpan ·  chicken ·  Philippines  *(init:  ERP · Develop · Systems · ERP ·  Programs)*
- `query S_z`:  chimpan ·  butterflies ·  chickens ·  CDs ·  monkeys ·  Philippines ·  chicken ·  catcher  *(init: ERP ·  ERP · Develop ·  Rao ·  universities)*
- `query R`:  famously ·  ..."\n · ..."\n ·  ..."\n\n · ..."\n\n · ...",\n · ...</ · ()"\n  *(init:  reforms ·  architecture ·  implementations ·  upgrading ·  specialization)*
- `query R_z`:  famously ·  ..."\n ·  ..."\n\n · ..."\n ·  pol · ..."\n\n · ()"\n · ...",\n  *(init:  architecture ·  reforms ·  modelling ·  implementations ·  upgrading)*

**Top keys:**

-  Each method may yield a different value; the highest⟪ of⟫ these values
-  11 years. There's no telling what these⟪ two⟫ will do
-  have to clean my house pre and post party,⟪ and⟫ everyone knew
-  of the contents of the data structure that it protects⟪.⟫ The global
- omotor epilepsy⏎Cerebral allergy⏎W⟪heat⟫-gluten
-  This family includes hyacinths, tulips,⟪ onions⟫ and the
-  the only culinary creation to suffer this fate, the⟪ Caesar⟫ salad,
- leted feed made with unsustainable ingredients, such as GMO⟪ soy⟫beans and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . The list covers 128 products including⟦ fruit⟧  →   list covers 128 products including⟪ fruit⟫,  (0.90, h6)
- , microsoft outlook, Mozilla Thunderbird,⟦ Apple⟧  →   outlook, Mozilla Thunderbird,⟪ Apple⟫ Mail  (0.52, h6)
-  the Nutrient Reference Values for Australia and⟦ New⟧  →  rient Reference Values for Australia and⟪ New⟫ Zealand  (0.73, h6)
-  unsustainable ingredients, such as GMO soybeans⟦ and⟧  →   with unsustainable ingredients, such as⟪ GMO⟫ soy  (0.33, h6)
-  Isoflavones are derived from so⟦ya⟧  →  avones are derived from so⟪ya⟫ beans  (0.29, h6)
-  epilepsy⏎Cerebral allergy⏎W⟦heat⟧  →  Cerebral allergy⏎W⟪heat⟫-gl  (0.81, h6)

#### L14 kv3 c115 (head h7) — work 0.023, rate 0.000 | cos(k, init)=0.02, cos(q, init)=-0.18, cos(k, q)=-0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  a ·  })\n\n\n · ']) · ]: · ") · ')) ·  result · ]))  *(init:  elf ·  bio ·  earth · Iraq · /c)*
- `key S_z`: (required · (expected · (remove · (Exception · Requires · >+ · (add · (setting  *(init:  earth · /the ·  Fiscal · _core ·  Russ)*
- `key R`:  vit · ORMAT · (er · onna · peak · AAF · getting · istically  *(init: ennie · etsy ·  same · atura · ли)*
- `key R_z`:  vit · (er · ORMAT · getting · peak · AAF · istically · most  *(init: ennie · ITOR · atura · ли · etsy)*
- `query S`:  Le · \tl · (y ·  Y ·  y ·  Cy ·  Ne ·  Num  *(init: ()))\n\n · ')\r\n\r\n · '))\n\n\n · ])\r\n\r\n · """\r\n\r\n)*
- `query S_z`:  Kel ·  Cy ·  Num ·  Ne ·  Ph ·  Cl · _ad ·  Kn  *(init:  enhancement · :T · enh · ongs · рат)*
- `query R`: )-- · \\_ · &# · ...\n\n\n · -/ ·  &# ·  â · archy  *(init: :@ · red · ashes · REW · ack)*
- `query R_z`: &# · \\_ · )-- · -/ · iffer · igo · egan ·  century  *(init: rys · elen · ack · ư ·  FAA)*

**Top keys:**

-  covers a Hockey Canada team? Believe it or not⟪,⟫ there are
-  the Pisco Sour and Whisky Sour are not⟪ the⟫ only culinary
- 26 (2004)⏎⏎by Ronald W. Gl⟪ensor⟫ & Kenneth
-  Article⏎⏎⏎Highlight and copy the desired format.⏎⏎E⟪ID⟫ Johnson JR
-  November 2009⏎⏎Expelled from its M⟪anta⟫ military base
-  colton orr, exelby, com⟪ato⟫ast and
-  sensitivity⏎Histapenia – copper excess⏎Hist⟪adel⟫ia Py
- omial name⏎Actias luna⏎(Lin⟪na⟫eus,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  than that of their assets alone.⏎⏎A⟦ val⟧  →   of a company. A val⟪uator⟫ may  (0.54, h7)
-  direct impact on all sectors, and from⟦ Pre⟧  →   use the search engine of Pre⟪search⟫.⏎⏎  (0.39, h7)
- , etc.⏎⏎haagandsons8⟦Ha⟧  →  ⏎⏎The Local Catch: Ha⟪ag⟫ and  (0.76, h7)
-  everyone knew the start and stop time.⟦ Gr⟧  →  , 2012⏎⏎Gr⟪acen⟫'s  (0.61, h7)
-  that it can connect to the current source⟦ I⟧  →   as migrating emails from one I⟪map⟫ to  (0.76, h7)
-  any almighty spirit ⏎      who N⟦ek⟧  →   say the same for Nek⟪ro⟫ though  (0.77, h7)

### L14 kv4

#### L14 kv4 c27 (head h9) — work 0.021, rate 0.000 | cos(k, init)=-0.09, cos(q, init)=0.44, cos(k, q)=-0.48

**Lens reads (trained; init in parentheses):**

- `key S`: Grid ·  Grid ·  Robinson · 310 ·  replication · grid · Transform ·  subst  *(init: $a · .a · ))\r\n\r\n · """\r\n\r\n · ela)*
- `key S_z`:  subst ·  Robinson · dispatch · Dispatch · _PREFIX · Disconnect · ificates · _placeholder  *(init: maze · \ta · า · aha · .pa)*
- `key R`:  some ·  the · some ·  any ·  someone ·  their ·  a ·  an  *(init: eron ·  particular ·  completely · resse · hawk)*
- `key R_z`:  some · some ·  someone ·  the ·  their ·  any ·  an ·  a  *(init:  completely ·  partially · /an · eron ·  particularly)*
- `query S`:  kinda ·  freaking ·  HUGE ·  very ·  MANY ·  totally ·  huge ·  purely  *(init:  kinda ·  horrific ·  freaking ·  whatsoever ·  somehow)*
- `query S_z`: “Our ·  noe ·  Allah ·  Our ·  youtube ·  shear · Our · their  *(init: ewing · “Our ·  noe · (each ·  toute)*
- `query R`: /her · .single · stood ·  precise ·  exact · Single · lify · single  *(init:  an ·  An · An · -an ·  our)*
- `query R_z`: /her · .single · stood ·  precise ·  exact · lify · Single ·  very  *(init:  an ·  An · An · -an ·  ano)*

**Top keys:**

- You find a grow-op in your rental. You⟪ call⟫ the police
-       Shore movies. ⏎     We can't say⟪ the⟫ same for
-  has been on rampage with his music career. Just⟪ the⟫ past two
-  your link it does not sound applicable at all.⟪ The⟫ market cares
- ab”, Haitians can solve their problems, and⟪ the⟫ people of
-  is why we do what we do! Then,⟪ the⟫ realization that
-  as the main source of our country’s food.⟪ The⟫ norm for
-  you to visit and read the post, but that⟪ the⟫ information can

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ode shows that the methods the consume CPU⟦ the⟧  →   that the methods the consume CPU⟪ the⟫ most  (0.90, h9)
-  but such intemperate opinion took the⟦ she⟧  →   intemperate opinion took the⟪ she⟫en  (0.93, h9)
-  ⏎      were given these response. "⟦he⟧  →   were given these response. "⟪he⟫he  (0.59, h9)
-  30    : 00⏎⏎⟦The⟧  →      : 00⏎⏎⟪The⟫ cost  (0.57, h9)
- , Abusing and thinking about taking over⟦ the⟧  →  using and thinking about taking over⟪ the⟫ counter  (0.91, h9)
- )⏎⏎1. Go! Go! Here⟦ We⟧  →  . Go! Go! Here⟪ We⟫ Go  (0.53, h9)

#### L14 kv4 c78 (head h9) — work 0.021, rate 0.000 | cos(k, init)=0.20, cos(q, init)=-0.28, cos(k, q)=-0.31

**Lens reads (trained; init in parentheses):**

- `key S`: BC · .COL · Partition · #---------------------------------------------------------------------------- · ANTE · ificacion · )).\n · ionales  *(init:  envision ·  disruptions ·  computational ·  presum ·  resolving)*
- `key S_z`: ransition · ProgressBar · _TERM · .CASCADE · @register · velop · _COMPLETED · _TRIANGLES  *(init:  resolving · _enc ·  resolved ·  incapac ·  expulsion)*
- `key R`: nox · are · icom · ane ·  division · .none · amen · jer  *(init: otti ·  repro · izable · tails ·  feasible)*
- `key R_z`: amen · can · 所 · .Flow · icom · CAN ·  periodic · ane  *(init: otti ·  repro ·  feasible · _correct · bose)*
- `query S`:  hefty ·  abound ·  burgeoning ·  looming ·  rampant ·  questionable ·  arguably ·  eclectic  *(init: """\r\n\r\n · ()))\n\n · ."""\n · """\n\n · """\n\n\n)*
- `query S_z`: ewing ·  curator ·  healer ·  hefty ·  shear ·  heel ·  anxious ·  eager  *(init: 796 · ISTR · inium · 718 · aciones)*
- `query R`: odom · eros · bet ·  half ·  Comp · itness · obre ·  local  *(init:  its ·  his ·  Cupertino · his ·  my)*
- `query R_z`:  Comp · odom ·  past · itness · eros ·  much · losing · obre  *(init:  its ·  either ·  some ·  both ·  his)*

**Top keys:**

-  it would be very silly. However, in order⟪ to⟫ solve a
-  restaurant owner that the risk of illness is small,⟪ can⟫ be a
-  of the major flaws of LinkedIn.⏎⏎The best way⟪ to⟫ appreciate the
-  have a connection.⏎⏎The difficulty comes when they try⟪ to⟫ act on
-  that one day, the QB.EXE help file⟪ will⟫ be am
-  Only if Brian Burke with his super thick cranium⟪ could⟫ have seen
-  family member, you may require a third-party valuation⟪ to⟫ ease conflict
-  planet of unpredictability; so, just how can⟪ we⟫ predict what

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Fisher of IMST Corp., Houston,⟦ to⟧  →   IMST Corp., Houston,⟪ to⟫ see  (0.81, h9)
- enone⏎⏎An Endocrinologist can⟦ only⟧  →  ⏎⏎An Endocrinologist can⟪ only⟫ diagnose  (0.45, h9)
-  can be a daunting task. Management will⟦ always⟧  →   a daunting task. Management will⟪ always⟫ state  (0.56, h9)
-  - Alzheimer’s disease and Parkinson’s disease⟦ -⟧  →  ’s disease and Parkinson’s disease⟪ -⟫ stem  (0.72, h9)
-  are sections added by the editor to define⟦ and⟧  →   added by the editor to define⟪ and⟫ explain  (0.66, h9)
- kind whom the Canadian media will build up⟦,⟧  →   the Canadian media will build up⟪,⟫ then  (0.62, h9)

#### L14 kv4 c58 (head h8) — work 0.021, rate 0.000 | cos(k, init)=0.12, cos(q, init)=-0.18, cos(k, q)=-0.20

**Lens reads (trained; init in parentheses):**

- `key S`:  her · 1 · His ·  his · Her · \tdone · his · use  *(init:  Temperature · PERATURE · Temperature · _PRICE · .SIZE)*
- `key S_z`: oined · 称 · adds · lose · _find · Runs · runs · own  *(init: PERATURE · .SIZE · RATE ·  Speedway · rightness)*
- `key R`: ered · reas · geries · /disable · apes · nger · ″ · chure  *(init: esser · less ·  affairs · this · tle)*
- `key R_z`: geries · chure · ered · /generated · larg · lay · nger · apes  *(init: grown · irected · ków ·  hides ·  hanging)*
- `query S`:  hopefully ·  abound ·  freaking ·  somehow ·  burgeoning ·  HUGE ·  arguably ·  unfortunately  *(init: ()))\n\n · """\r\n\r\n · )]\n\n · ')\r\n\r\n · """\n)*
- `query S_z`:  pun ·  geen ·  redux ·  amongst ·  comedian ·  bic ·  hilarious ·  debating  *(init: ее · URE · URNS · <' ·  ⇒)*
- `query R`:  Techn · 자 ·  earnest · аг ·  the · ou · ет · ante  *(init: zia · anut · ai ·  worse · auss)*
- `query R_z`: 자 ·  Techn ·  earnest · аг · ет · ou ·  very ·  recreational  *(init: auss ·  rho ·  Aspect · dtype · zia)*

**Top keys:**

-  prediction⏎Free demo account⏎with $1000⟪⏎⟫up to
- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This
- Here's part of that discussion:⏎⏎Q: In⟪ CSP⟫ magazine earlier
- ... the command that ⏎      was taken out of⟪ Pandora⟫'s Box
-  is Hall on wheels...⏎⏎It's almost as if⟪ Taylor⟫ Hall is
- . Everyone is living together at Fraser's Ridge.⟪ Jamie⟫ gets called
-  a compelling show⏎⏎Let me quickly tell you why⟪ Indian⟫ Idol is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and loss of trust of its data.⟦ Crypt⟧  →   of trust of its data.⟪ Crypt⟫ocurrency  (0.95, h9)
-  inferred through its interaction with other matter.⟦ Astr⟧  →   its interaction with other matter.⟪ Astr⟫onom  (0.90, h9)
- From a fan-girl point of view,⟦ Kas⟧  →   fan-girl point of view,⟪ Kas⟫ie  (1.00, h9)
-  But it's clear from the conversation with⟦ Nic⟧  →  's clear from the conversation with⟪ Nic⟫odem  (0.90, h9)
-  our local seafood supplier, is located in⟦ Oak⟧  →   seafood supplier, is located in⟪ Oak⟫ Island  (0.92, h9)
-  The bottom fell out of social games,⟦ and⟧  →  ision. Given that both have⟪ military⟫ shooters  (0.14, h8)

#### L14 kv4 c105 (head h9) — work 0.019, rate 0.000 | cos(k, init)=-0.05, cos(q, init)=-0.12, cos(k, q)=-0.56

**Lens reads (trained; init in parentheses):**

- `key S`:  myriad ·  abound ·  entire ·  undoubtedly ·  lately ·  understandably ·  therefore ·  everything  *(init: IOS · .prefix · _IOS · 580 · -strokes)*
- `key S_z`:  myList ·  tangent ·  itemName · 'user ·  newPath · _finished ·  waypoints ·  waypoint  *(init: -strokes · _IOS · _while · idious · ++])*
- `key R`: -même ·  dedicated ·  further ·  sw ·  ultimately ·  organic ·  daar · ality  *(init:  made ·  imperative · 件 ·  part · otope)*
- `key R_z`: -même ·  sw ·  dedicated ·  daar ·  organic · ality · ième ·  pan  *(init:  made ·  imperative · 件 · otope · Catch)*
- `query S`:  Gal ·  Am ·  Def ·  Al ·  Int ·  Cal ·  Ad ·  Pre  *(init:  industries · 310 ·  industry · _RADIUS ·  architectures)*
- `query S_z`:  Cont ·  Def · Bel ·  Bal ·  Bel ·  BL ·  Gal ·  PL  *(init: Radius ·  Bradford · onomies · .series ·  bree)*
- `query R`: &# · ğ ·  &# · got ·  someone · 级 · ?\n\n\n · \\-  *(init:  another ·  something ·  quite ·  a · another)*
- `query R_z`: got · ğ · &# · 级 · \\- ·  scram · 823 · zure  *(init:  quite ·  arguably ·  something ·  another ·  notoriously)*

**Top keys:**

-  disaster waiting to implode. Put those two into the⟪ sm⟫oldering
- , which can make a feminine contour. Code of⟪ G⟫ynecom
-  many different ways can the letters of the word ‘⟪B⟫LOATING
-  if Taylor Hall is to John Tavares as⟪ M⟫iley Cyrus
-  of teamwork and passion as to push their brand "⟪Tr⟫u Society
- 2014 4:32 PM⏎⏎Kick the⟪ l⟫out out
-  Endoscopic Salivary Surgery ¦ Salivary⟪ G⟫land⏎
-  substance containing millions of microscopic fibers suspended in cerebro⟪sp⟫inal fluid

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  China. The US campaign began in ⟦201⟧  →   The US campaign began in ⟪201⟫8  (0.97, h9)
- . I've been using Youtube since ⟦200⟧  →  've been using Youtube since ⟪200⟫6  (1.00, h9)
-  through bleeding and swelling of brain tissue.⏎⏎⟦Sk⟧  →   and swelling of brain tissue.⏎⏎⟪Sk⟫ull  (0.98, h9)
-  understanding were signed (1981, ⟦198⟧  →   signed (1981, ⟪198⟫8  (0.77, h9)
- prits. Similarly, in September ⟦201⟧  →  . Similarly, in September ⟪201⟫9  (0.48, h9)
-  of the Conservative government in Ottawa, is⟦ lav⟧  →   Conservative government in Ottawa, is⟪ lav⟫ishing  (0.98, h9)

### L14 kv5

#### L14 kv5 c38 (head h10) — work 0.035, rate 0.000 | cos(k, init)=0.02, cos(q, init)=-0.06, cos(k, q)=-0.34

**Lens reads (trained; init in parentheses):**

- `key S`:  plane ·  Bet ·  Port · Lot · vt ·  Plane ·  net ·  Mate  *(init:  subsection ·  Sub · Sub · _process · Processing)*
- `key S_z`: Lot ·  때 ·  BIT ·  consts ·  REP ·  UE ·  plane ·  Mate  *(init:  subsection · _process ·  Formatting · processing ·  formatted)*
- `key R`: \n\n · \n ·  tem · ListGroup · udas ·  casts · aday ·  Cbd  *(init: fee ·  fee · traction · inary ·  gravity)*
- `key R_z`: \n\n · \n ·  tem · ListGroup · aday ·  casts · _hi ·  Cbd  *(init: fee ·  fee · traction · inary · unexpected)*
- `query S`: Fant · .COL · =[" ·  Fant · _crypto · (gr ·  """\r\n\r\n · ("{  *(init:  notification ·  Lastly · ulu ·  dollar · QUEUE)*
- `query S_z`:  Fant · Fant · getCurrent ·  getCurrent ·  gren ·  france · _crypto · (fetch  *(init: icing · ENDOR ·  QUEUE · ueue · UNDLE)*
- `query R`: its ·  itself · änd · /from ·  wishes · hw · others · "..  *(init:  backup ·  needed ·  proceeds ·  data ·  tas)*
- `query R_z`: its ·  itself · hw · /from ·  *)\n ·  wishes · änd · rib  *(init:  backup ·  data · yy ·  needed ·  updates)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
- Twenty-Nine Medical Causes of “Schizophrenia⟪”⏎⏎⟫Excerpt
-  shape, and has tons of space inside the desktop⟪.⏎⏎⟫IKEA
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
- August 3, 2013) - News⟪ -⏎⟫Switch Lights
-  the information provided by the Daily Intake Calculators⟪.⏎⏎⟫The Australian

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  (monoamine oxidase)⏎Dementia⟦ par⟧  →   17, 2006⟪⏎⏎⟫Twenty  (0.20, h10)
-  kick starts production of FSH (F⟦ol⟧  →  Soya Isoflavones⟪⏎⏎⟫Dos  (0.39, h10)
-  the cold months, I can call a⟦ ste⟧  →  Celebrate the chill⟪⏎⏎⟫8  (0.25, h10)
-  US soldiers of the Task Force ‘New⟦ Hor⟧  →   Oct / Nov 2009⟪⏎⏎⟫Pin  (0.44, h10)
-  infectious reality that is not accidental in “⟦Gab⟧  →   first love is hard to resist⟪⏎⏎⟫Gab  (0.42, h10)
-  building a rail line from Port au⟦ ⟧  →  Ayiti Kapab⟪⏎⏎⟫My  (0.38, h10)

#### L14 kv5 c30 (head h11) — work 0.032, rate 0.000 | cos(k, init)=0.20, cos(q, init)=-0.09, cos(k, q)=-0.27

**Lens reads (trained; init in parentheses):**

- `key S`:  artist · _DIRECTORY · _CHANNEL ·  Technology ·  Industry ·  UNIVERSITY ·  technology ·  artistic  *(init:  Dave ·  PERSON ·  EACH ·  attributes · Attributes)*
- `key S_z`: otics ·  TITLE · _DIRECTORY · FIELDS ·  asia ·  TYPES · TYPES · .database  *(init:  EACH ·  Each · -defined ·  PERSON ·  Actress)*
- `key R`:  / ·  equivalent · \n ·  , ·  .\n · \n\n ·  ¡ ·  &  *(init: mel · panic · arching · igious ·  state)*
- `key R_z`: \n ·  / ·  , ·  .\n · \n\n ·  equivalent ·  : ·  ¡  *(init: mel · מ ·  acum ·  state · arching)*
- `query S`:  supposedly ·  rampant ·  understandably ·  blatantly ·  desperately ·  freaking ·  squarely ·  downright  *(init: ()))\n\n · """\r\n\r\n · """\n · """\n\n · ."""\n)*
- `query S_z`:  hurting ·  vacation ·  losers ·  freshmen ·  survivor ·  mush ·  loser ·  hurts  *(init: OLUM · AREN · .Keys · 924 · _BUTTON)*
- `query R`: mall · ALS ·  younger ·  verses · /foo · landers · Early ·  suck  *(init:  Worship ·  Speech · GTK · atten · atk)*
- `query R_z`: mall · ALS ·  younger ·  verses · /foo · landers ·  knowing · Early  *(init: GTK ·  Worship · 声 · atten · fea)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- 's do it!' and then it happened". ⟪⏎⏎⟫Two guys
- Twenty-Nine Medical Causes of “Schizophrenia⟪”⏎⏎⟫Excerpt
-  and it remedies one of the major flaws of LinkedIn⟪.⏎⏎⟫The best
-  together, so don't let this article discourage you⟪!⏎⏎⟫So You
-  wiki⏎Add New Page⏎⏎Ad blocker interference detected⟪!⏎⏎⏎⏎⟫Oh boy
-  Master of Man, hence the similar title.smoke⟪⏎⏎⟫Predator
-  Page⏎⏎Chapter 5: My First Sortie⟪⏎⏎⟫We are

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  best to see how you get on with⟦ par⟧  →   exercise may help to prevent headaches⟪.⏎⟫It  (0.45, h10)
- celeration movement (as in a wh⟦ipl⟧  →  Brain Injury Lawyers⟪⏎⏎⟫In  (0.47, h10)
- Defund the police,” are not thinking⟦ r⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.34, h10)
-  Sun would suffer this fate if it were⟦ shr⟧  →   2011⏎⏎Black Hole⟪⏎⏎⟫A  (0.22, h10)
- ulsa, Okla.-based]⟦ Qu⟧  →   Hot Markets for Convenience Store Growth⟪?⏎⏎⏎⟫Angel  (0.25, h10)
-  pollen.⏎⏎⏎    Orchids may grow from⟦ f⟧  →   Between Orchids & Lilies⟪⏎⏎⟫by  (0.34, h10)

#### L14 kv5 c41 (head h10) — work 0.029, rate 0.000 | cos(k, init)=-0.04, cos(q, init)=-0.22, cos(k, q)=-0.34

**Lens reads (trained; init in parentheses):**

- `key S`: _instr · 975 · -unused · Future · Unused · _future ·  sighed · 681  *(init:  care ·  ret ·  Care ·  cared ·  Set)*
- `key S_z`: _instr · unbind ·  hend · Unused · -unused ·  renamed · mouseover ·  Futures  *(init:  ended ·  care ·  led · ided · ency)*
- `key R`: \n · , · …I · : · \n\n · / · ... · -g  *(init:  mainly ·  mostly · ered ·  primarily · rolled)*
- `key R_z`: \n · : · , · \n\n · ... · —I · (Current · /  *(init:  mainly ·  mostly · mostly ·  primarily · rolled)*
- `query S`:  Charl ·  Tv ·  Stef ·  Đ ·  kap ·  Dex ·  Vel ·  pelic  *(init:  capabilities ·  capability ·  alright ·  possibilities ·  whatsoever)*
- `query S_z`:  Charl · .Temp · _typ ·  Pv ·  Vel ·  Dex ·  kap ·  descr  *(init:  capabilities · matter · ettings · capabilities ·  Capability)*
- `query R`:  etc ·  _, · <small ·  namely ·  _: · ., ·  graves ·  _)  *(init:  as ·  in ·  to ·  though ·  but)*
- `query R_z`: 而 ·  namely · ., ·  ate ·  _: · <small ·  getline ·  _,  *(init:  as ·  in ·  to ·  though ·  but)*

**Top keys:**

-  Harry S. Truman extended recognition to the new state⟪.⟫ This act
-  flexibility in the knowledge that tomorrow may be entirely different⟪.⟫ One such
-  evils that ⏎      lurk inside will be erased⟪.⟫ There lies
-  on vacation, and less likely to observe safety precautions⟪.⟫ Furthermore,
-  the book contains proper references for that claim against Gandhi⟪.⟫ If yes
-  you why Indian Idol is becoming such a compelling show⟪.⟫ Yes,
-  of building and living in a solar-powered tiny house⟪.⟫ What are
-  the role modern communication plays in the spread of propaganda⟪.⟫ But first

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the center of the flower, while C⟦yp⟧  →   Between Orchids & Lilies⟪⏎⏎⟫by  (0.40, h10)
-  direct negotiations with its Arab neighbors.⏎⏎   ⟦ Bel⟧  →   administration's partiality towards Israel⟪.⏎⏎⟫     (0.15, h10)
-  stakes, it’s helpful to hire a⟦ char⟧  →  ⟪⏎⏎⟫Support  (0.44, h10)
-  by participating in a freestyle session with⟦ Ty⟧  →   and then it happened". ⟪⏎⏎⟫Two  (0.38, h10)
-  self is going to be disrupted under the⟦ Uran⟧  →   predict what exactly is inherently unpredictable⟪?⏎⏎⟫Often  (0.22, h10)
-  - the LACK.⏎⏎I measured my⟦ el⟧  →  Simple Adjustable Standing Desk⟪⏎⏎⟫The  (0.27, h10)

#### L14 kv5 c46 (head h10) — work 0.027, rate 0.000 | cos(k, init)=0.06, cos(q, init)=-0.28, cos(k, q)=-0.54

**Lens reads (trained; init in parentheses):**

- `key S`: :'+ · 590 · 556 · 640 · 810 · cri · ив · ür  *(init:  inclusion ·  indulge ·  inclusive ·  exercise ·  Exercise)*
- `key S_z`: .const · 854 ·  hasta · Vert · 796 · .WaitFor · 830 · eced  *(init:  inclusion ·  inclusive · inclusive ·  indulge ·  infiltration)*
- `key R`: theless · ":[" · ropolitan · &p · '))) · "))) · iginal · antly  *(init:  whichever ·  this · apore · struments · ful)*
- `key R_z`: '))) · antly ·  whats · cribed · _times · plied ·  enim · ")))  *(init:  whichever ·  this ·  removeAll ·  Rounds · scribed)*
- `query S`:  petty ·  abound ·  goodies ·  hefty ·  burgeoning ·  blatantly ·  kinda ·  nasty  *(init: At ·  At · !', ·  Ga ·  In)*
- `query S_z`:  mileage ·  Beirut ·  mocker ·  spiel ·  rebate ·  libre ·  werk ·  volley  *(init: ,in ·  Join ·  Ga ·  From · /at)*
- `query R`:  and ·  but ·  or ·  which ·  as ·  whereas ·  etc ·  while  *(init:  our ·  these ·  the ·  your · the)*
- `query R_z`:  and ·  but ·  or ·  which ·  as ·  whereas ·  while ·  albeit  *(init:  our ·  these ·  the · tras ·  teh)*

**Top keys:**

-  be done for the poor on a political/structural⟪ level⟫ and that
-  Most stones can be successfully treated by the endoscopic⟪ technique⟫. Sometimes
- 'm including rebuttals to each one of my⟪ points⟫ below courtesy
- ⏎⏎Information on the use of egg whites in cocktail⟪ recipes⟫⏎⏎Raw
-  TV application is in development for both iOS and Android⟪ devices⟫, but
-  it. This is a healthy way for your writing⟪ process⟫.⏎⏎The
-  The norm for farming fish is very harmful to the⟪ environment⟫ in several
-  Hall tear up the OHL for the next two⟪ seasons⟫.⏎⏎(

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . These are spaced every eight to ten⟦ weeks⟧  →   are spaced every eight to ten⟪ weeks⟫ beginning  (0.14, h10)
-  engaged enough to want to read the next⟦ one⟧  →   to want to read the next⟪ one⟫,  (0.21, h10)
- ’ve been amazing if she lead the entire⟦ time⟧  →   amazing if she lead the entire⟪ time⟫.  (0.16, h10)
-  Avril has outgrown her whiny⟦ phase⟧  →   has outgrown her whiny⟪ phase⟫.  (0.29, h10)
-  missing in php statdard IMAP⟦ library⟧  →   PEAR's Net_IMAP⟪ library⟫,  (0.10, h10)
- ystem lock for all those 1860⟦ seconds⟧  →   for all those 1860⟪ seconds⟫.⏎⏎  (0.40, h10)

### L14 kv6

#### L14 kv6 c37 (head h12) — work 0.039, rate 0.000 | cos(k, init)=0.11, cos(q, init)=-0.16, cos(k, q)=-0.41

**Lens reads (trained; init in parentheses):**

- `key S`: .BLUE ·  ir ·  ap ·  Bai ·  Austral ·  IPL ·  samsung · ANTE  *(init: 93 · 99 · (rc · 399 · =val)*
- `key S_z`: .BLUE · asyarakat ·  Austral ·  Moines ·  Cres ·  akan ·  BET · orang  *(init: rapy · (proj · _refs · xima · 399)*
- `key R`: \n · \n\n ·  equivalent ·  her ·  inter ·  conduct ·  ten ·  non  *(init:  astronaut · rette ·  evac ·  evacuation · /export)*
- `key R_z`: \n · \n\n · .Linear ·  inter ·  conduct ·  traffic ·  non ·  equivalent  *(init:  evac ·  evacuation ·  astronaut ·  terrestrial · rette)*
- `query S`:  supposedly ·  largely ·  ostensibly ·  openly ·  somewhat ·  dozens ·  allegedly ·  outright  *(init: б · """\n · 990 · 880 · inas)*
- `query S_z`: %- · Ease · 责 ·  Elig ·  booths ·  uphol ·  OMIT ·  cush  *(init:  triples · ifndef · /foo · inas ·  nunca)*
- `query R`:  suf · uro · preneur · some · uner ·  might · ject · ``  *(init: iges ·  assumptions ·  projected ·  assuming ·  assumption)*
- `query R_z`:  suf · preneur · some · uro ·  might · actually · pot ·  displayName  *(init:  assuming ·  assumptions ·  projected ·  presumably ·  Imagine)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  not worth it, simply to make a better cocktail⟪.⏎⏎⟫Cock
- Twenty-Nine Medical Causes of “Schizophrenia⟪”⏎⏎⟫Excerpt
-  language, comes up every now and then in forums⟪.⏎⏎⟫I suppose
- water to reduce the impact they have on the environment⟪.⏎⏎⟫Before I
-  evolving into informed, innovative, and insightful decision-making⟪.⏎⏎⟫For those
-  Master of Man, hence the similar title.smoke⟪⏎⏎⟫Predator
-  hell, or wet and cool fungi growing intermission⟪.⏎⏎⟫Once a

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-   Find your daily activity level:⏎⏎ ⟦ ⟧  →   individual recommended daily intake.⏎⏎Step⟪ ⟫1  (0.33, h12)
-  of Guillermo’s distributors. One of⟦ Guill⟧  →   able to save his furniture business⟪.⏎⏎⟫Gu  (0.14, h12)
- ⏎  • Show author(s) (⟦202⟧  →   and control of proteostasis⟪⏎⏎⟫Each  (0.12, h12)
-  their profile headline. I personally reject about⟦ ⟧  →   headline. I personally reject about⟪ ⟫75  (0.79, h12)
-  than that of their assets alone.⏎⏎A⟦ val⟧  →   owners need to know about valuation⟪⏎⏎⟫Read  (0.12, h12)
-  fisheries and farmed seafood, etc.⏎⏎⟦ha⟧  →   Catch: Haag and Sons⟪⏎⏎⟫Making  (0.25, h12)

#### L14 kv6 c86 (head h12) — work 0.032, rate 0.000 | cos(k, init)=0.01, cos(q, init)=0.07, cos(k, q)=-0.39

**Lens reads (trained; init in parentheses):**

- `key S`: _instr ·  telecommunications ·  novels ·  parliamentary · torrent ·  iterative ·  novelist ·  textiles  *(init:  LO · 244 · wb · 240 · 250)*
- `key S_z`: _instr · TabIndex · suffix · UNCT · _suffix ·  novels · productName · trial  *(init: ubic · getitem ·  EXISTS ·  includ · ウ)*
- `key R`: _ · - · \n · : · \n\n · , · / · -g  *(init:  optionally ·  varied · ́ ·  input ·  datasets)*
- `key R_z`: _ · \n · : · \n\n · - · , · / · \n \n  *(init:  optionally ·  varied ·  datasets ·  dataset ·  input)*
- `query S`:  weird ·  kinda ·  freaking ·  amidst ·  staunch ·  stuff ·  resides ·  lol  *(init: $\\ ·  Forms · Note · Standard ·  $()*
- `query S_z`:  LOL ·  lol ·  flips ·  flip ·  hmm ·  didnt ·  till ·  emulate  *(init:  Reference · vided · _notes ·  Browse ·  Forms)*
- `query R`: expo · etc · nt · ones · umb ·  etc · aut · 'h  *(init:  optionally ·  include ·  informational ·  includes ·  inclusion)*
- `query R_z`: nt · expo · umb · ones · etc · igue · aut · -r  *(init:  optionally ·  include ·  broadly ·  includes ·  inclusion)*

**Top keys:**

- ceptions of unknown cause" is a better term.⟪ ⟫1.⏎
-  of the command sends shivers down their spines⟪.⟫ They ⏎
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  next week's Ivan Hlinka tourney.⟪ (⟫Fronten
-  on common values, deep friendship and mutual respect.⏎⏎⏎⟪ ⟫ • United
- 's do it!' and then it happened". ⟪⏎⏎⟫Two guys
-  email address has changed to⏎⏎Thanks lovelies⟪!⏎⏎⏎⟫Saturday,
-  response. So you get both. Lucky you.⟪ (⟫edit:

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  While he's been on the DL,⟦ ⟧  →  's been on the DL,⟪ ⟫36  (0.29, h12)
-  This month in December, we saw over⟦ ⟧  →   in December, we saw over⟪ ⟫500  (0.62, h12)
-  to date. The researchers sourced data from⟦ ⟧  →  . The researchers sourced data from⟪ ⟫732  (0.32, h12)
-  against Russia, announced it would be sending⟦ ⟧  →  , announced it would be sending⟪ ⟫200  (0.74, h12)
-  on food is rated at 1 in⟦ ⟧  →   choking on food is rated at⟪ ⟫1  (0.36, h12)
-  documentary for his upcoming album that now has⟦ ⟧  →   his upcoming album that now has⟪ ⟫65  (0.88, h12)

#### L14 kv6 c117 (head h12) — work 0.028, rate 0.000 | cos(k, init)=0.02, cos(q, init)=0.04, cos(k, q)=-0.40

**Lens reads (trained; init in parentheses):**

- `key S`: Holiday · PIN · Inventory · Carol · INF · Wizard ·  Wizard · Fraction  *(init:  mum ·  ppl ·  alot ·  huge ·  hut)*
- `key S_z`: Holiday · Credential · phoneNumber ·  fullName · -download ·  UserProfile · PIN · Regression  *(init:  mum ·  camer ·  upto ·  hut ·  Bam)*
- `key R`:  the ·  a · able ·  some ·  these ·  any ·  those ·  enough  *(init:  uptime ·  UNIX ·  unix · ollen · Attendance)*
- `key R_z`:  some · able ·  the ·  such ·  a · some ·  those ·  being  *(init:  unix ·  UNIX ·  uptime · Attendance ·  Anal)*
- `query S`:  vastly ·  looming ·  freaking ·  hefty ·  downright ·  staunch ·  kinda ·  burgeoning  *(init:  girl · Ok ·  girls ·  muslim ·  scared)*
- `query S_z`:  boils ·  joys ·  bild ·  behaves ·  behaving ·  brings ·  joy ·  Lets  *(init:  forget · (sign · .NOT ·  forgot · /class)*
- `query R`:  needs ·  Needs · _be ·  Must ·  natural ·  worth ·  awake ·  necessities  *(init:  ppl ·  girls ·  Girls ·  overcrow ·  motto)*
- `query R_z`:  needs ·  Needs · _be ·  worth ·  Must · /be ·  paramount ·  awake  *(init:  overcrow ·  saying ·  everytime ·  Girls ·  repet)*

**Top keys:**

-  and justice. This is what the police represent.⏎⏎⟪The⟫ people who
-  has been on rampage with his music career. Just⟪ the⟫ past two
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  sun sets behind a smokestack in Kansas City.⏎⏎⟪The⟫ sun sets
-  Week (August 3, 2013)⏎⏎⟪The⟫ summer is
- ab”, Haitians can solve their problems, and⟪ the⟫ people of
-  is why we do what we do! Then,⟪ the⟫ realization that
- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .⏎⏎The anatomy of a brain injury⏎⏎⟦The⟧  →   anatomy of a brain injury⏎⏎⟪The⟫ brain  (0.29, h12)
-  job, such as your business quickly scans⟦ the⟧  →   such as your business quickly scans⟪ the⟫ blog  (0.89, h12)
- On Risk⏎⏎Last quarter I pointed out⟦ the⟧  →  ⏎⏎Last quarter I pointed out⟪ the⟫ biggest  (0.56, h12)
-  face if emissions continue to grow unchecked.⏎⏎⟦The⟧  →   emissions continue to grow unchecked.⏎⏎⟪The⟫ effects  (0.13, h12)
-  30    : 00⏎⏎⟦The⟧  →      : 00⏎⏎⟪The⟫ cost  (0.58, h12)
-  blocker interference detected!⏎⏎⏎⏎Oh boy. Its⟦ a⟧  →   detected!⏎⏎⏎⏎Oh boy. Its⟪ a⟫ disaster  (0.96, h12)

#### L14 kv6 c5 (head h13) — work 0.027, rate 0.000 | cos(k, init)=-0.06, cos(q, init)=0.25, cos(k, q)=-0.07

**Lens reads (trained; init in parentheses):**

- `key S`: 1 · -h · -S · H · -H · L · -s · -R  *(init: \tO · /O · -number · StartTime · import)*
- `key S_z`: els · ¬ · -l · ows · -h · Rs · -s · ized  *(init: :Number · 环 · /O · avour ·  TWO)*
- `key R`: ses · anks · sing · uns · ft · ecn · 辑 · obe  *(init:  kinds ·  dozen ·  types ·  unrelated · -related)*
- `key R_z`: anks · geries · sing · ği · htub ·  Single · ecn · enticator  *(init:  kinds ·  types ·  dozen ·  unrelated · ,type)*
- `query S`:  aforementioned ·  supposedly ·  freaking ·  horrifying ·  amidst ·  rightfully ·  admittedly ·  undoubtedly  *(init: \')")\n · ()))\n\n · """\n · ."""\n · ()))\r\n)*
- `query S_z`:  ├── ·  FML · そして · Regarding · /MIT · +++ · Instantiate ·  Regarding  *(init: _DEFINED · 116 · entic · 515 · IDs)*
- `query R`:  the · uit · ethe ·  a · dom ·  any · olut ·  both  *(init:  aspects ·  anc ·  genres ·  kinds ·  other)*
- `query R_z`:  the · ethe · uit · dom ·  a ·  foreign · olut · ouce  *(init:  aspects ·  constituent ·  various ·  subsets ·  kinds)*

**Top keys:**

-  35-5/8” when fully extended⟪.⏎⏎⟫IKEA
-  two teams atop the NL West) rank 1⟪-⟫2 respectively
-  a complete clone of your email account on both servers⟪.⏎⏎⟫Alternately
-  of the contents of the data structure that it protects⟪.⟫ The global
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
- prising how a learned woman like her understood Gandhi such⟪.⏎⟫As for
-  two into the smoldering cauldron of⟪ leaf⟫ mediocr
- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  from here on in. He should be⟦ thankful⟧  →   media itself is in bed with⟪ Leaf⟫ organization  (0.27, h13)
-  able to continue with normal activities if you⟦ have⟧  →   symptoms, or something other than⟪ tension⟫-type  (0.18, h13)
-  it's pretty easy to tell. You⟦ know⟧  →   way to appreciate the value of⟪ End⟫orse  (0.18, h13)
-  main character as more as side main).⟦ ⟧  →   to the series and is about⟪ Rock⟫ Lee  (0.19, h13)
-  nor favorable tax treatment for the league will⟦ transform⟧  →   no right to free speech at⟪ work⟫ (  (0.12, h13)
-  the central conflict in the film when she⟦ pulls⟧  →   made with them.⏎⏎Casting⟪ Marion⟫-R  (0.17, h13)

### L14 kv7

#### L14 kv7 c122 (head h15) — work 0.105, rate 0.000 | cos(k, init)=-0.05, cos(q, init)=0.14, cos(k, q)=-0.11

**Lens reads (trained; init in parentheses):**

- `key S`:  IList · _RUNTIME · UserID · (IN · _int · IO · _IO ·  IO  *(init: /'. · foundland · TLS · IFO · ！”)*
- `key S_z`:  때 ·  IList ·  IID ·  Vale ·  Gon · _RUNTIME ·  Sequential · _ROUT  *(init: zheimer · foundland · SMTP · umbnails · LOOR)*
- `key R`:  \\( · \n ·  space ·  ten ·  equivalent ·  #{ ·  she ·  bl  *(init:  S · sons · heet · emi · fed)*
- `key R_z`:  \\( ·  space · errupted · \n ·  pattern · ListGroup · .Trans ·  ten  *(init: dynamic · *S ·  S · emi ·  dav)*
- `query S`:  freaking ·  abound ·  somehow ·  folks ·  looming ·  stuff ·  angst ·  bliss  *(init:  everything ·  awaiting ·  something · …the · Anything)*
- `query S_z`:  itself ·  paints ·  lust ·  nutrit ·  meantime ·  livelihood ·  ALERT ·  thereof  *(init:  apologise ·  tracing ·  ‘ ·  advert · “That)*
- `query R`: \xa0 · \n\n · \xa0\n · \n · \xa0\xa0 · …\n\n ·  \xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0  *(init: \xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0 ·  \xa0 · \xa0\xa0\xa0)*
- `query R_z`: \n\n · \xa0 · \xa0\n · \n · \xa0\xa0 · …\n\n · ,\n\n · -\n\n  *(init: \xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 ·  \xa0 · ‘s · \xa0\xa0\xa0\xa0\xa0\xa0\xa0)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  together, so don't let this article discourage you⟪!⏎⏎⟫So You
-  evolving into informed, innovative, and insightful decision-making⟪.⏎⏎⟫For those
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- 's do it!' and then it happened". ⟪⏎⏎⟫Two guys
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
- Information on the use of egg whites in cocktail recipes⟪⏎⏎⟫Raw eggs
-  Master of Man, hence the similar title.smoke⟪⏎⏎⟫Predator

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  but it must begin immediately.⏎Infrastructure in⟦ Haiti⟧  →  ab⏎⏎My Prescription for Haiti⟪⏎⏎⟫By  (0.44, h15)
-  implications of making this decision?⏎⏎The Real⟦ities⟧  →  't let this article discourage you⟪!⏎⏎⟫So  (0.36, h15)
-  socks get in the way.⏎⏎Wearing⟦ socks⟧  →  Celebrate the chill⟪⏎⏎⟫8  (0.44, h15)
-  called GALANT.⏎⏎The GALANT A⟦-leg⟧  →  Simple Adjustable Standing Desk⟪⏎⏎⟫The  (0.18, h15)
-  a buyer’s offer is reasonable.⏎⏎The⟦ process⟧  →  .⏎⏎What’s your business worth⟪?⏎⏎⟫Five  (0.21, h15)
-  two countries.⏎⏎Venezuelan President⟦ Chavez⟧  →   Oct / Nov 2009⟪⏎⏎⟫Pin  (0.25, h15)

#### L14 kv7 c25 (head h15) — work 0.046, rate 0.000 | cos(k, init)=0.04, cos(q, init)=0.21, cos(k, q)=-0.17

**Lens reads (trained; init in parentheses):**

- `key S`:  utterly ·  plane ·  routinely ·  unpleasant ·  percept ·  principle ·  blatant ·  Plane  *(init:  H · H ·  G · >G · >H)*
- `key S_z`:  consts ·  subtotal ·  plane ·  Plane ·  compte ·  plat ·  polite · _plane  *(init: >G ·  G ·  H · G · :H)*
- `key R`: \n · \n\n ·  ’ ·  those · ops ·  bl ·  spec ·  Cbd  *(init: IVE · itter · ive · OME · -wave)*
- `key R_z`: \n · \n\n ·  ’ ·  those · \n\n\n\n\n\n ·  either · ops ·  spec  *(init: -wave · IVE · .O ·  wave · itter)*
- `query S`: ')\r\n\r\n · ')] · ')}\n · """\r\n\r\n · ()))\n\n · ')\r\n · :', · ")\r\n\r\n  *(init: éc · π · _K · Kn ·  Ecc)*
- `query S_z`: /: · }@ · '} · ']+ · ')} · '] · ]$ · '}}  *(init: Sketch ·  Sketch · gio · rq · fried)*
- `query R`: \n · \n\n · \n\n\n · \r\n · "\n · '\n · \n    \n · \n\n\n\n  *(init: \r\n · \n · </ · \n\n · \n\n\n)*
- `query R_z`: \n · \n\n · '\n · \n\n\n · \r\n · \n    \n · ()\n · \n\n\n\n  *(init: \r\n · \n · \r\n\r\n · </ · \n\n)*

**Top keys:**

-  I have accepted that challenge and I will continue everyday⟪".⏎⏎⟫These two
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  shape, and has tons of space inside the desktop⟪.⏎⏎⟫IKEA
-  Canadians owe their “liberty” to the military⟪.⏎⏎⟫Since the
-  the information provided by the Daily Intake Calculators⟪.⏎⏎⟫The Australian
-  and it remedies one of the major flaws of LinkedIn⟪.⏎⏎⟫The best
- ues a decentralization of such volume through blockchain technology⟪.⏎⏎⟫To see
-  evolving into informed, innovative, and insightful decision-making⟪.⏎⏎⟫For those

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  disappointing.⏎⏎  • Melissa ♥ Dog Lover⟦ ♥⟧  →  !⏎⏎The Fiery Cross Reviews⟪⏎⏎⟫   (0.23, h15)
- im⏎Translated by: Aoitens⟦hi⟧  →   Soshiki Volume 1⟪⏎⏎⟫Part  (0.60, h15)
-  Otona wa Wakatte Kuren⟦ai⟧  →  ayami Monogatari⟪⏎⏎⟫Would  (0.32, h15)
-  energy requirements:⏎⏎Example Energy Needs Example Energy⟦ Needs⟧  →   Nutrients⏎⏎Calculate Your BMI⟪⏎⏎⟫DI  (0.10, h15)
-  Arthropoda⏎Class: Insect⟦a⟧  →  From Wikipedia, the free encyclopedia⟪⏎⟫   (0.37, h15)
- essed with this genre right now.⟦ ⟧  →   to⏎⏎Thanks lovelies⟪!⏎⏎⏎⟫Saturday  (0.19, h15)

#### L14 kv7 c97 (head h15) — work 0.038, rate 0.000 | cos(k, init)=0.00, cos(q, init)=-0.06, cos(k, q)=-0.33

**Lens reads (trained; init in parentheses):**

- `key S`: osph · 590 · Pri ·  Ni ·  Wol · 556 ·  ("< · ห  *(init:  Un · Un ·  don ·  Inv ·  Ne)*
- `key S_z`:  ("< ·  Fir ·  SIL ·  Pul ·  Psr ·  Spir ·  Ferr ·  Pri  *(init:  non ·  Un ·  don ·  nov ·  kn)*
- `key R`:  theirs · \n · .pm · \\t · \n\n · -In · -F · inke  *(init:  ourselves · ets · CDF · oste · als)*
- `key R_z`: .pm · \n · \\t · \n\n ·  theirs ·  {}\\ · \\n · \\s  *(init: CDF · ets · oste ·  ourselves · inf)*
- `query S`: /) · ...) ·  :) · …) · >). ·  ;) · !) ·  }]  *(init:  stuff ·  freaking ·  derp ·  weird ·  fucking)*
- `query S_z`: ¦. · ...) · /) · __) ·  }] · 】, · (_) ·  ')'  *(init:  PRES · LEEP ·  realloc · egot ·  Fuck)*
- `query R`: \xa0\n · \xa0\xa0 · \u200b\n\n · \xa0\xa0\xa0 · \ufeff\n\n · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0\xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0  *(init: \n\n\n ·  please · ;$ ·  *( ·  (*)*
- `query R_z`: \u200b\n\n · \ufeff\n\n · \xa0\n · \xa0\xa0 · \xa0\xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 ·  aka ·  :)\n\n  *(init: \n\n\n ·  please · ;$ ·  *( ·  (*)*

**Top keys:**

-  from some tenderness of the muscles around the head⟪ when⟫ a headache
-  risk of illness is small, can be a daunting⟪ task⟫. Management
-  and yet another wake up call to do something about⟪ it⟫.⏎⏎We
- ical - and II4 is no exception to this⟪ rule⟫.⏎⏎K
-  process will likely take decades – but it must begin⟪ immediately⟫.⏎Infrastructure
-  definitely do think solar energy and tiny houses go well⟪ together⟫, so
-  using a ready made instant soup mix from time to⟪ time⟫, especially
-  work together unselfishly and achieve great heights beyond⟪ imagination⟫. Tr

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  left field (when Ramirez leaves next year⟦)⟧  →  ung Hu would be better right⟪ now⟫.⏎⏎  (0.29, h15)
- amens characteristic of a lily flower⟦.⟧  →   that set them apart from each⟪ other⟫ and  (0.51, h15)
-  ones who try to swim to the top⟦?⟧  →   over him too much and too⟪ soon⟫,  (0.32, h15)
-  largest collection of heat mortality figures to date⟦.⟧  →   up call to do something about⟪ it⟫.⏎⏎  (0.41, h15)
-  its the default behavior for IMAP account⟦)⟧  →   default behavior for IMAP account⟪)⟫ Once  (0.56, h15)
-  contains proper references for that claim against Gandhi⟦.⟧  →  ically misogynistic by present day⟪ standards⟫.  (0.23, h15)

#### L14 kv7 c14 (head h14) — work 0.035, rate 0.000 | cos(k, init)=0.22, cos(q, init)=-0.23, cos(k, q)=-0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  interesting · interesting ·  general ·  companies ·  company ·  instrument ·  industry · heartbeat  *(init: isc · ISC · permissions · 311 ·  Filter)*
- `key S_z`: graphic ·  blocker · abbreviation ·  constructor · constructor · -anchor ·  archivo · .general  *(init: permissions · _friends · isc · ISC · _interfaces)*
- `key R`: rastructure · izes ·  res · sembles · /compiler ·  fine · еж ·  Near  *(init: -growing ·  minority · afari · relay · .seed)*
- `key R_z`: rastructure · izes ·  res · /compiler · Detailed ·  Near · iert · Typ  *(init:  minority ·  choir · -growing · afari · .filter)*
- `query S`:  moi ·  totally ·  propaganda ·  Totally ·  lesbian ·  THEIR ·  Motorola ·  Basically  *(init: б · ENE · AREN · eros · éné)*
- `query S_z`:  Autism · atica ·  Lesbian · iei ·  Biological · _THE ·  Nude ·  Leslie  *(init: uren · indow · onesia · permissions · _samples)*
- `query R`:  foregoing · verse ·  facile · adies · -----\n ·  third ·  piss · puts  *(init: women · subscriptions · kest ·  Afro ·  congreg)*
- `query R_z`: verse ·  foregoing · puts ·  facile · adies ·  piss · -----\n · vers  *(init: subscriptions ·  congreg ·  Afro ·  religious · -Muslim)*

**Top keys:**

-  Being broke is no joke haha⏎6. What⟪ book⟫ would you
-  LinkedIn.⏎⏎The best way to appreciate the value of⟪ End⟫orsements
-  height at 45”. Without its legs, the⟪ L⟫ACK TV
- !"⏎I call after her before returning my attention to⟪ H⟫aze.⏎⏎
-  him.⏎⏎(Seriously, anything you read about⟪ T⟫avares
- .⏎⏎I change my clothes, and I head towards⟪ F⟫ureai
- .⏎⏎The $2,000 incentive for participating in⟪ Co⟫op the
-  serves a purpose", we can conclude ⏎      that⟪ N⟫ekro

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to celebrate Winter⏎⏎Soup time.⏎In⟦ the⟧  →   herbal before bed).⏎In the⟪ Summer⟫,  (0.82, h14)
- , everything about their profiles is suspect,⟦ including⟧  →   way to appreciate the value of⟪ End⟫orse  (0.59, h14)
-  such volume through blockchain technology.⏎⏎To see⟦,⟧  →  wood.⏎⏎⏎2. What is⟪ Pre⟫search  (0.29, h14)
- ’s operation.’⏎⏎Walking while checking the map⟦ for⟧  →  59603, please head towards⟪ Depart⟫ure  (0.52, h14)
-  authentic self is going to be disrupted under⟦ the⟧  →   under the influence of a Uran⟪us⟫ transit  (0.15, h14)
-  commands that were less ⏎      eviler⟦ than⟧  →   will be telling you of the⟪ LET⟫ command  (0.14, h14)

