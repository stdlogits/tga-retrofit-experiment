# Stage 4 Unit Cards: allenai/olmicro-810m-base — `r3_b+1_s4k`

Frozen pre-norm SiLU DGA (NoPE), 64 held-out DCLM docs. Each featured unit shows its S-lens & R-lens weight reads (trained vs. ICA init, with cosines in the residual metric), its top key firings `⟪ ⟫`, and its top attention events `⟦query⟧ → ⟪key⟫`.

## Per-layer population summary (student forward pass)

| layer | firing rate (z > b) | key PR | work PR |
|---|---:|---:|---:|
| L4 | 0.144 | 34.4 | 22.8 |
| L9 | 0.144 | 35.5 | 19.7 |
| L14 | 0.149 | 34.4 | 23.6 |

## Featured units (top by work share per KV head)

### L4 kv0

#### L4 kv0 c86 (head h1) — work 0.015, rate 0.151 | cos(k, init)=0.08, cos(q, init)=0.03, cos(k, q)=-0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably ·  disparate ·  glance ·  therefore ·  weeks ·  months ·  probably ·  intend  *(init: Which · What · Que · hol · Do)*
- `key S_z`:  widen ·  months · \xading ·  enact ·  weeks ·  freshly ·  glance ·  disparate  *(init: Which · What ·  Which · Do ·  What)*
- `key R`:  […]\n\n ·  ...\n\n ·  —\n\n ·  ...\n · ...\n ·  …\n\n ·  ..."\n ·  :\n  *(init: ?\n · ?( · ?"\n · ? · ?</)*
- `key R_z`: ...\n · ....\n\n · ...\n\n ·  ...\n\n · ....\n · Gary ·  Ultra · bio  *(init: ?\n · ?( · ? · ?" · ?"\n)*
- `query S`: holding ·  austerity · peech ·  mist · worker · speech ·  Meeting · Cc  *(init:  asking ·  question ·  wondering ·  asks ·  ask)*
- `query S_z`: peech · holding · Cc · speech · that ·  austerity · verty · mute  *(init:  question ·  asking ·  wondering ·  answers · cpy)*
- `query R`: ched ·  \xa0 · \xa0 · zen · bish ·  regular · gere ·  mbox  *(init:  futuro · Future · ansi · nia ·  Future)*
- `query R_z`: ched ·  \xa0 ·  strictly · zen · opleft · gere · 就 ·  M  *(init: Future ·  Wonder · Quiet · Wonder ·  feasible)*

**Top keys:**

-  stress, posture, and exercise may help to prevent⟪ headaches⟫.⏎It
-  – Go! Go! Here We Go! Rock⟪ Lee⟫/Oton
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
- Is there a website to advise you when best to⟪ take⟫ si and
-  beginning by describing the problem and reviewing the factors that⟪ contribute⟫ to it
-  'let's do it!' and then it happened⟪".⟫ ⏎⏎
- 2009⏎⏎Expelled from its Manta military⟪ base⟫ in Ecuador
- 8⏎⏎Why Indian Idol 4 is such a⟪ compelling⟫ show⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  justice. This is what the police represent⟦.⏎⏎⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.34, h0)
- ,' settling their differences as friends and allies⟦.⏎⏎⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.35, h0)
-  war start.⏎⏎Us china trade war start⟦Did⟧  →  ⟪﻿⟫Us  (0.58, h0)
-  alarming new research published in Nature Climate Change⟦.⟧  →  -Related Deaths to Climate Change⟪⏎⏎⟫The  (0.54, h1)
-  13(3), 520.⏎⏎⟦To⟧  →  ⟪⏎⏎⟫Volume  (0.27, h0)
- 719 852 1023?⏎⏎⏎⏎⏎⏎⏎⟦How⟧  →  ⟪A⟫pt  (0.19, h1)

#### L4 kv0 c34 (head h1) — work 0.015, rate 0.169 | cos(k, init)=0.24, cos(q, init)=0.25, cos(k, q)=+0.56

**Lens reads (trained; init in parentheses):**

- `key S`:  cultivating ·  emerging ·  pioneering ·  empowering ·  exclusive ·  fostering ·  thriving ·  innovative  *(init: submitted · naires · "} ·  recruits ·  bureau)*
- `key S_z`:  cultivating ·  exclusive ·  sect ·  pioneering ·  fostering ·  empowering ·  cultivate ·  unleash  *(init: naires · submitted · \\[ · uces · imation)*
- `key R`:  people ·  building ·  each ·  eating ·  saying · he ·  Zero ·  she  *(init: -hidden · Hidden ·  />\\ ·  Finch · enth)*
- `key R_z`:  eating ·  rooms ·  people ·  building · -t · -building ·  infant ·  phrases  *(init:  watching · Adapter ·  jeg ·  Cricket · 809)*
- `query S`:  Wellness ·  Build ·  NGO · Build ·  refine ·  nurturing ·  builds · Discover  *(init:  kidnapped ·  prisoner · Capture ·  kidnapping ·  abducted)*
- `query S_z`:  Wellness ·  SECRET · Build ·  Build · smouth ·  WOM ·  MIN ·  Resorts  *(init:  kidnapped · Capture ·  abducted ·  kidnapping ·  abduction)*
- `query R`:  hierarchy ·  level ·  Level ·  achievable ·  Levels ·  eating ·  levels · ular  *(init: tree ·  midway · -taking · bus ·  reluctantly)*
- `query R_z`:  eating ·  pleasantly ·  hierarchy ·  eat ·  achievable · (level ·  level ·  Mata  *(init: tree · Tree · -taking ·  midway ·  reluctantly)*

**Top keys:**

- 6.’⏎‘You will be briefed on the⟪ functions⟫ of your
-  to stop Gabrielle and Martin but to set ground⟪ rules⟫. Sophie
-  to take off simultaneously. It will have its own⟪ casinos⟫, restaurants
-  push their brand "Tru Society" and their⟪ clothing⟫ line "
- 2) through long term help focused on building and⟪ encouraging⟫ strong,
-  a person who directs, guide and teaches the necessary⟪ habits⟫ for winning
-  Sons in hopes of hearing a little bit about their⟪ practices⟫ and story
-  onto your blog.⏎3. Answer the 10⟪ questions⟫ you’ve

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  United States committed itself to maintaining Israel's⟦ qualitative⟧  →   committed itself to maintaining Israel's⟪ qualitative⟫ edge  (0.93, h1)
-  to Haze.⏎⏎How's Haze⟦ doing⟧  →  aze.⏎⏎How's Haze⟪ doing⟫?⏎  (0.76, h1)
- elle and Martin but to set ground rules⟦.⟧  →   and Martin but to set ground⟪ rules⟫.  (0.47, h1)
-  reporters, “We’re always looking for⟦ innovative⟧  →   “We’re always looking for⟪ innovative⟫ ways  (0.81, h1)
-  an impromptu Pepsi commercial for their⟦ #⟧  →  romptu Pepsi commercial for their⟪ #⟫OutOf  (0.62, h1)
- . It will have its own casinos,⟦ restaurants⟧  →   will have its own casinos,⟪ restaurants⟫,  (0.81, h1)

#### L4 kv0 c84 (head h1) — work 0.015, rate 0.148 | cos(k, init)=0.40, cos(q, init)=0.59, cos(k, q)=+0.70

**Lens reads (trained; init in parentheses):**

- `key S`: .''\n\n ·  Wir ·  Links ·  Comments · ___\n\n · ,…\n\n · ######\n ·  \\\n\n  *(init: ?>\n\n · _svg ·  Worm · ;"></ · })\n\n\n)*
- `key S_z`:  Comments ·  Links ·  Wir · .yml · ;&# · Posted · .Co · ────────  *(init: ;"></ · puties · ~= · _svg · blings)*
- `key R`:  wir · slash ·  headings · stad · ¦# ·  futuro · dates ·  footing  *(init:  Teen ·  badges · RID ·  inspiration · tes)*
- `key R_z`:  wir ·  heading ·  headings ·  Proposition ·  Got · Got ·  OSP ·  footing  *(init:  Teen ·  badges ·  URLs ·  inspiration · RID)*
- `query S`:  topic ·  Tag ·  topics ·  Wir · nak ·  Comments ·  Links ·  Wander  *(init:  blog ·  repost ·  article ·  Artikel · -()*
- `query S_z`:  Comments ·  Tag · nak ·  <! ·  topic ·  Robertson ·  & ·  Links  *(init:  Artikel · MainThread · -( ·  artikel ·  repost)*
- `query R`: slash · /topic · entities ·  Comments ·  Politics ·  wir · heading · apa  *(init:  Comments ·  Contributor · /thread ·  reprint ·  repost)*
- `query R_z`: /topic · .Thread · olicies ·  Politics ·  headings ·  Comments ·  wir ·  factual  *(init:  Comments · -comments ·  Contributor · /thread ·  Compilation)*

**Top keys:**

-  reprint.⏎Following Dr. Pfeiffer’s text⟪ are⟫ sections added
- ma⏎⏎Comparative Studies⏎Culture · List of⟪ Topics⟫⏎⏎D
-  US global militarization / FRFI 211 Oct⟪ /⟫ Nov 
- Contents of this Issue⏎⏎⏎Page 29 of ⟪75⟫⏎⏎2
-  investment dollars were flowing.⏎⏎Here's part of that⟪ discussion⟫:⏎⏎Q
-  University at Albany, SUNY⏎Site Menu �⟪�⟫⏎⏎Cr
-  top of this page. I've reposted it⟪ below⟫.⏎⏎ 
- 'll see Ben's responses called out in each⟪ section⟫ of the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  simply allow RDC connections locally.⏎⏎share⟦¦⟧  →  .⏎⏎Thanks in advanced!!⏎⏎share⟪¦⟫im  (0.46, h1)
-  this page. I've reposted it⟦ below⟧  →  . I've reposted it⟪ below⟫.⏎⏎  (0.83, h1)
-  you need, at what frequency.⏎⏎share⟦¦⟧  →  ing/⏎⏎Other suggestions?⏎⏎share⟪¦⟫im  (0.37, h1)
- , you'll find more options.⏎⏎share⟦¦⟧  →   without any data loss.⏎⏎share⟪¦⟫im  (0.54, h1)
- amin’ Groovies⏎⏎⏎⏎In my last⟦ blog⟧  →   Groovies⏎⏎⏎⏎In my last⟪ blog⟫ post  (0.93, h1)
- ative Studies⏎Culture · List of Topics⟦⏎⏎⟧  →  ⏎Culture · List of Topics⟪⏎⏎⟫D  (0.16, h1)

#### L4 kv0 c126 (head h1) — work 0.015, rate 0.176 | cos(k, init)=0.32, cos(q, init)=0.39, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`:  lawyers ·  legislators ·  healthcare ·  sunlight ·  laptops ·  legisl ·  hunting ·  Chile  *(init:  judging ·  Judaism ·  Boise ·  openly ·  Heidi)*
- `key S_z`:  legisl ·  legislators ·  Chile · aptops ·  Plastic ·  laptops ·  sunlight ·  ACM  *(init:  Judaism ·  Heidi ·  Boise ·  judging ·  Spielberg)*
- `key R`:  and ·  AND · -like · /L · /ph · -type · /math · /R  *(init: illion · allen ·  his · rine · .after)*
- `key R_z`:  AND ·  and · ,and · -cl · -induced · _and · and · -like  *(init: ,and ·  Fen · illion ·  Creek · .after)*
- `query S`:  legis ·  legislative ·  legislation · *c ·  lizard ·  legislators ·  legisl · _space  *(init:  quarterback ·  J ·  guy ·  quarterbacks · .J)*
- `query S_z`:  legis · *c ·  legislative · _space ·  lizard ·  legisl ·  Legislative ·  legislation  *(init:  J ·  quarterback · -gay ·  quarterbacks ·  j)*
- `query R`: board · ogue · edin · tement · pen · oval · ings · ray  *(init: his · him ·  his · ard ·  coron)*
- `query R_z`: Pen · pen · Europe ·  SOL · =s ·  impuls · ogue ·  blister  *(init:  casts ·  coron · LOBAL · ard ·  TRACE)*

**Top keys:**

-  is going to mourn Donald Sterling's departure from the⟪ NBA⟫. The
-  to build a team that is meant for vintage-era⟪ hockey⟫. What
-  Guillermo has been producing high quality products, mainly⟪ chairs⟫ and tables
-  anything you read about Tavares not being the⟪ NHL⟫'s No
-  stress, posture, and exercise may help to prevent⟪ headaches⟫.⏎It
-  delivery has left the bowler's hand. In⟪ cricket⟫ this is
- Vincent-Guillaume Otis) mans the⟪ piano⟫ and directs
-  sets orchids apart from lilies is their lab⟪ell⟫um,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ids apart from lilies is their lab⟦ell⟧  →   from lilies is their lab⟪ell⟫um  (0.97, h1)
-  followed by LH (Luteinizing⟦ hormone⟧  →  imulating hormone) followed by⟪ LH⟫ (  (0.64, h1)
-  don't." He straightens out a⟦ claw⟧  →  ." He straightens out a⟪ claw⟫ from  (0.86, h1)
-  bases in the two countries.⏎⏎Venez⟦uel⟧  →   its Manta military base in⟪ Ecuador⟫ from  (0.26, h1)
-  As good as Ethier is with his⟦ bat⟧  →   as Ethier is with his⟪ bat⟫,  (0.98, h1)
-  three main areas: the cortex(cere⟦br⟧  →   has three main areas: the⟪ cortex⟫(c  (0.56, h1)

### L4 kv1

#### L4 kv1 c30 (head h3) — work 0.046, rate 0.131 | cos(k, init)=0.33, cos(q, init)=0.84, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  Basically · \tthe ·  apparently ·  This ·  These ·  basically ·  THIS · Basically  *(init: tbody · nThe ·  The ·  quint · The)*
- `key S_z`:  Basically ·  propio ·  inter ·  harb ·  Sevent · How ·  apparently ·  How  *(init:  The ·  the · tbody · The · nThe)*
- `key R`: ARSE · byss · emarks ·  ...)\n · UMP · oretical ·  newIndex ·  ##  *(init:  now ·  newIndex ·  what ·  there ·  recent)*
- `key R_z`: umbs · emarks ·  ## ·  fairly · stry ·  newIndex · \n        \n        \n · dst  *(init:  what ·  newIndex ·  now ·  humble ·  there)*
- `query S`:  regional ·  Dubai ·  daily ·  weird ·  highly ·  crappy ·  rs ·  biz  *(init:  regional ·  narrow ·  Region ·  Regional · Regional)*
- `query S_z`:  Dubai ·  regional ·  daily · \tcfg ·  rs ·  Gujarat ·  ic ·  intra  *(init:  regional · /general ·  narrow ·  privately ·  SMALL)*
- `query R`: -sub ·  and ·  sub · -level · -ch · -column ·  this · ,  *(init:  and ·  either · , · -sub ·  this)*
- `query R_z`: -sub · -ch · -g · /b ·  sub ·  this ·  and · -h  *(init:  and · , ·  this ·  it · -sub)*

**Top keys:**

-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  which nothing, not even light, can escape.⟪ The⟫ theory of
-  manufacturing approach could sell similar products at lower prices.⏎⏎⟪In⟫ addition,
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- s following American disillusionment with Egyptian President⟦ Gam⟧  →  ⟪Ele⟫ven  (0.44, h3)
- 600 ‘civilian’ contractors. The⟦ Pal⟧  →  ⟪Col⟫omb  (0.68, h3)
-  is a cavity filled with with glue and⟦ saw⟧  →  ⟪Simple⟫ Adjustable  (0.50, h3)
- Brazil edition only)⏎  4.⟦ Stard⟧  →  ⟪K⟫ur  (0.67, h3)
-  by a lack of Vitamin B3 (⟦ni⟧  →  ⟪Thursday⟫,  (0.44, h3)
-  major players such as Speedway, Hess,⟦ Sun⟧  →  ⟪What⟫ Are  (0.72, h3)

#### L4 kv1 c82 (head h3) — work 0.040, rate 0.044 | cos(k, init)=0.15, cos(q, init)=0.10, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`: -wide ·  stuff · shoot ·  soon ·  isn · -person ·  invented ·  Well  *(init: FW ·  QC · JA · GT ·  Rt)*
- `key S_z`:  bon · -wide · shoot · _embed · uiltin · oulder ·  blind · cloud  *(init: FW · JA ·  Rt ·  QC · WG)*
- `key R`:  from ·  the ·  when · , · :\n\n ·  either ·  this ·  between  *(init: ...] ·  diff · irc ·  their · ifi)*
- `key R_z`:  when ·  from ·  the ·  to ·  with ·  between ·  just · ,  *(init:  diff · 100 · -approved · ...] ·  despite)*
- `query S`:  Europe ·  automated ·  technologies ·  village ·  technology ·  Automated ·  develops ·  evolution  *(init:  Genetic ·  Global ·  NG ·  GF ·  graphical)*
- `query S_z`:  Logs ·  Europe ·  automated ·  Automated ·  members ·  village ·  develops ·  ven  *(init:  Generic ·  GF · GraphQL ·  graphical ·  LANG)*
- `query R`:  and · , · 's ·  to ·  of · -rich ·  with ·  history  *(init: esus · arde · lasses · аз · true)*
- `query R_z`: , ·  and ·  to · 's ·  of ·  as · -rich ·  with  *(init: esus · 793 · lasses · /world · arde)*

**Top keys:**

-  others. Thereâ€™s no doubt that may⟪ people⟫ are trying
-  whereas the methods that that it invokes (chooseTarget⟪)⟫ takes only
-  obese, many years recommend a medical compression murray⟪ to⟫ make g
-  with Martell TV, we can make our application⟪ data⟫-mine
-  all teary eyed and reminiscent, I burrp⟪,⟫ I mean
- ” bolts, to pierce from the toop⟪ surface⟫ all the
-  the cerebellum and the brain stem(diance⟪ph⟫alon).⏎⏎
-  gradually progresses toward dementia and paralysis.⏎⏎Pellagra⟪:⟫ A disease

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , I will recommend using PEAR's⟦ Net⟧  →  ⟪Take⟫ the  (0.71, h3)
- ⏎Noble Eightfold Path⏎The⟦ Five⟧  →  ⟪Psych⟫ology  (0.79, h3)
-  a result of this there has arisen the⟦ new⟧  →  ⟪Tag⟫ Archives  (0.61, h3)
-  of the Canadian Army.”⏎⏎Currently the “⟦Res⟧  →  ⟪Canadian⟫ high  (0.58, h3)
- ⏎⏎Powerd by University at Albany,⟦ SUN⟧  →  ⟪201⟫5  (0.83, h3)
-  caused by hormones, which act over the⟦ plac⟧  →  ⟪G⟫yn  (0.77, h3)

#### L4 kv1 c78 (head h3) — work 0.017, rate 0.150 | cos(k, init)=0.45, cos(q, init)=0.69, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`: ']\n\n\n · "\n\n\n · .).\n\n ·  ).\n\n · )\n\n\n\n · ')\n\n\n · .''\n\n · );\n\n\n\n  *(init: '\n\n\n\n · }\n\n\n\n · \n\n\n\n · )\n\n\n\n · ()\n\n\n\n)*
- `key S_z`: .\n\n\n\n\n · ']\n\n\n · '];\n\n ·  []\n\n\n · '));\n\n · );\n\n\n\n · ());\n\n · "\n\n\n  *(init: ()\n\n\n\n · ()\n\n\n · '\n\n\n\n · \r\n\r\n\r\n · .\n\n\n\n\n)*
- `key R`: semble · utsche · olest · alyze · weis · atre · atomy ·  Selected  *(init: atomy · weis · alog · etheless · atre)*
- `key R_z`: olest · .le · weis · utsche ·  complic · atomy · oubted ·  Employee  *(init: etheless · awei · weis · AGEMENT · xiety)*
- `query S`: "/>\n · =""/>\n · ?\n\n\n\n ·  ;)\n\n · ).\n\n\n\n · .\n\n\n\n · \t \n ·  🙂\n\n  *(init:  skeptical ·  ideology ·  analyzing ·  vandalism ·  stressing)*
- `query S_z`: "/>\n · =""/>\n · \t \n · ::\n\n ·  <\n · ?\n\n\n\n · '+\n ·  .\n  *(init: xz ·  vandalism · IZED ·  jag · яз)*
- `query R`: еб ·  These · :) · :- · och · *: · .social · :  *(init: burg · NES · ue · afari · orno)*
- `query R_z`: The ·  These ·  The · :- · :) ·  Bio · .social · (f  *(init: The · /s · Moh · burg · In)*

**Top keys:**

-  about sustainable fisheries and farmed seafood, etc.⏎⏎⟪ha⟫agand
-  the flowers to identify lilies and orchids.⏎⏎⏎⟪   ⟫ Lilies
-  want us to explain first that they are cryptocurrencies.⏎⏎⟪1⟫. What
- ⏎⏎Factors Contributing to Crimes Against Tourists⏎⏎⏎⟪Tour⟫ism is
- um and the brain stem(diancephalon).⏎⏎⟪The⟫ cortex is
- iae. eLIFE. 43 pages.⏎⟪Ac⟫ademic literature
-  etymology of śamatha and shiney:⏎⏎⟪The⟫ Tibetan term
-  auditory phantasm; it is the worst.⏎⏎⟪「⟫ W-

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  cerebellum controls our coordination and balance⟦.⏎⏎⟧  →   stem(diancephalon).⏎⏎⟪The⟫ cortex  (0.23, h3)
- 2. Being broke is no joke haha⟦⏎⟧  →   read I've been reading.⏎⟪4⟫.  (0.38, h3)
- , latching the armor parts in place⟦.⏎⏎⟧  →   taken its form on Earth.⏎⏎⟪I⟫ finish  (0.31, h3)
-  rice in order to gain 20%⟦?⏎⏎⏎⏎⟧  →   kgs. Of rice?⏎⏎⏎⏎⟪⏎⏎⏎⟫548  (0.76, h3)
-  up there forever. Activity is not enough⟦.⏎⏎⏎⟧  →   action/activity conundrum.⏎⏎⏎⟪1⟫.  (0.63, h3)
-  Thessalonians 3:10⟦⏎⏎⟧  →   John 12:8⏎⏎⟪These⟫ words  (0.87, h3)

#### L4 kv1 c0 (head h2) — work 0.016, rate 0.153 | cos(k, init)=0.17, cos(q, init)=0.49, cos(k, q)=+0.67

**Lens reads (trained; init in parentheses):**

- `key S`: .]\n\n · })\r\n\r\n · 稿 · /***************************************************************************\n · _RESULTS · )"\n\n · )\n\n\n\n\n ·  "")\n\n  *(init: guest ·  OP · Tags ·  NST ·  emailing)*
- `key S_z`:  título · PageIndex · 稿 · _RESULTS · subtitle · _fig ·  BELOW · UDA  *(init: Tags · guest · Posts · ederland · .twimg)*
- `key R`: oru · tram · rq · ertext · adb ·  Sug · isnan · étique  *(init: ungen · anka · soever ·  undef · richt)*
- `key R_z`: rq ·  Proposition ·  hugs ·  Rudd ·  Fri · ats · tram · vertise  *(init:  ESC · ungen · anka ·  """\n · Att)*
- `query S`:  !\n\n ·  ...\n\n · ,…\n\n · "/>\n\n · .]\n\n · ....\n\n · ...\n\n\n · ,...\n\n  *(init:  \\\n · ....\n · ;}\n\n · ,...\n · (\n)*
- `query S_z`: _border · 稿 ·  !\n\n · ’\n\n · Diese · </ · izzle ·  \\\n\n  *(init:  \\\n · <\n · (\n ·  ---\n · (\r\n)*
- `query R`: oru · :\n\n · :\n ·  œ · étique ·  signific ·  droit · :\n\n\n  *(init:  poste · Quote ·  Quote · /msg · inker)*
- `query R_z`: oru ·  droit ·  signific ·  œ · :\n · étique ·  Lac · \n\n\n\n\n\n  *(init: Quote ·  Arduino ·  BOARD ·  compile · notations)*

**Top keys:**

- ⏎⏎⏎  • Nichole (DirrtyH⟪)⏎⟫    
- 9, last accessed July 7, 202⟪0⟫,⏎⏎Next
- The Biggest Stories Of The Week (August 3⟪,⟫ 201
- : Bug⏎    • Status: Closed⏎   ⟪ •⟫ Priority:
-  a cynical street language, comes up every now and⟪ then⟫ in forums
- 'll see Ben's responses called out in each⟪ section⟫ of the
- share¦improve this question⏎⏎9 Answers ⟪9⟫⏎⏎up
- share¦improve this question⏎⏎2 Answers ⟪2⟫⏎⏎I

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  at what frequency.⏎⏎share¦improve⟦ this⟧  →  ?⏎⏎share¦improve this⟪ question⟫⏎  (0.64, h3)
-  a production server.)⏎⏎share¦improve⟦ this⟧  →  !!⏎⏎share¦improve this⟪ question⟫⏎⏎  (0.78, h3)
-  find more options.⏎⏎share¦improve⟦ this⟧  →  .⏎⏎share¦improve this⟪ question⟫⏎⏎  (0.78, h3)
-  ♥ Dog Lover ♥ Martin⏎    ⟦201⟧  →   Tatiana⏎    201⟪9⟫-  (0.47, h3)
- ⏎⏎⏎⏎    • Type: Bug⏎   ⟦ •⟧  →   • Type: Bug⏎   ⟪ •⟫ Status  (0.29, h2)
- Joeyray's Bar⏎Prev ⟦1⟧  →  ray's Bar⏎Prev ⟪1⟫   (0.79, h3)

### L4 kv2

#### L4 kv2 c70 (head h4) — work 0.028, rate 0.153 | cos(k, init)=0.56, cos(q, init)=0.86, cos(k, q)=+0.46

**Lens reads (trained; init in parentheses):**

- `key S`: 。\n · .\r\n\r\n · ])\r\n\r\n · '\r\n\r\n · }\r\n\r\n · ")]\n ·  ).\n\n · ');\n\n  *(init: )\n\n\n\n · \n\n\n\n · .\n\n\n\n · ')\n\n\n\n · "};\n\n)*
- `key S_z`:     \n ·     \r\n · ，\n · >;\n · .\r\n · 。\n ·  ()\n ·  ();\n  *(init:  '';\n\n · `;\n\n · .\n\n\n\n · `\n\n · >;\n)*
- `key R`: \xa0\xa0\xa0 · lean · eut · jad · eph · eva · odesk · rogen  *(init:  Sofa ·  Naturally · lean ·  \xa0 \xa0 · oop)*
- `key R_z`: 166 · odesk · RIPT ·  Keywords ·  Naturally ·  NAFTA · umper · Keyword  *(init:  Naturally ·  yok · Remark ·  \xa0 \xa0 ·  independently)*
- `query S`: \t   \n ·           \r\n · \n                \n · \n            \n · \t\t\t\n ·           \n · \n\t\t\t\n · \r\n            \r\n  *(init: \t   \n ·           \r\n · \n                \n · \t\t\t\t\t\t\t\n · \t\t\t\n)*
- `query S_z`:                 \n ·           \r\n ·             \r\n · \n                \n · \n            \n · \t\t\t\n ·           \n · \t\t\t\t\r\n  *(init:                 \r\n · \t\t\t\t\r\n · \t\t\t\t\t\t\t\n · \t\t\n ·           \r\n)*
- `query R`:  yourselves ·  yourself ·  Outputs · .ud ·  myself ·  Your · .pan · alle  *(init: alle ·  yourselves ·  Your ·  myself ·  :\n\n)*
- `query R_z`: 91 · .pan ·  nickel ·  输出 · .ud ·  Shows ·  Outputs · Joint  *(init: 91 · alle ·  nickel · •\n\n ·  Moving)*

**Top keys:**

-  They have been dubbed “the natural Clomid,”⟪⏎⟫    As
-  include⏎⏎Factors Contributing to Crimes Against Tourists⟪⏎⏎⏎⟫Tourism
-  by Courtney C. Stevens. I loved it.⟪ ⏎⟫8.
-  save him from the barbaric deviation of his philosophy⟪.⏎⏎⏎⟫anilk
-  of this Issue⏎⏎⏎Page 29 of 75⟪⏎⏎⟫2 
-  health, however, can cause serious complexes in males⟪.⏎⏎⟫deca
-  in the center of the flower that holds the pollen⟪.⏎⏎⏎⟫    Orch
-  But they are mourning his loss of "free speech⟪."⏎⏎⏎⟫Yeah,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  been dubbed “the natural Clomid,”⟦⏎⟧  →   “the natural Clomid,”⟪⏎⟫     (0.85, h5)
-  is to be sold up being for weeks⟦.⏎⏎⟧  →   your body needs even while searching⟪.⏎⏎⟫G  (0.25, h5)
-  the company jockeys for stability⟦.⏎⏎⟧  →   jockeys for stability⟪.⏎⏎⟫Being  (0.83, h5)
- ips, onions and the true lilies⟦.⏎⏎⏎⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.64, h4)
-  about how to earn cryptocurrencies, firewood⟦.⏎⏎⏎⟧  →   to earn cryptocurrencies, firewood⟪.⏎⏎⏎⟫2  (0.94, h4)
-  27 kgs. Of rice?⏎⏎⏎⏎⟦⏎⏎⏎⟧  →  27 kgs. Of rice⟪?⏎⏎⏎⏎⟫⏎⏎⏎  (0.48, h5)

#### L4 kv2 c57 (head h4) — work 0.017, rate 0.152 | cos(k, init)=0.14, cos(q, init)=0.50, cos(k, q)=+0.65

**Lens reads (trained; init in parentheses):**

- `key S`: +% · -categories · います · Pix · .\n\n\n\n\n\n\n\n\n\n · ;"></ ·  ----------------------------------------------------------------------\n ·  -------------------------------------------------------------------------\n  *(init: .type · .named · Sign ·  iteration · -centric)*
- `key S_z`: offee ·  otras · います · +% · /tags · _filters · ?page · cludes  *(init: .type · .named · .nlm · .peer · 结)*
- `key R`: LEEP · leep ·  UID · mine ·  Digest · entities · persistent ·  spoilers  *(init: activated · activ · \n · :L ·  ")*
- `key R_z`: LEEP · leep ·  Digest ·  UID ·  Nah ·  proactive ·  Lexus ·  portals  *(init: activated · :L ·  " · activ · Hero)*
- `query S`: .\n\n\n\n\n\n\n\n\n\n · Continue · ongs · .removeChild · /print ·  ----------------------------------------------------------------------\n · ……\n\n ·  ann  *(init:  🙂\n\n ·  !\n\n · !!!!\n\n ·  😉\n\n ·  !\n)*
- `query S_z`: Continue · .removeChild ·  pprint · ongs · threads · .\n\n\n\n\n\n\n\n\n\n · _forum · ünd  *(init: *\n ·  #\n · #####\n · ---</ · <\n)*
- `query R`: pain · entities · venues · -entity ·  pagination · binding ·  Idea · _creator  *(init: asan · yu ·  dryer · \xa0\n · amm)*
- `query R_z`: _creator ·  pagination · pain · binding · ItemImage · venues · -être · entity  *(init:  dryer ·  patio ·  HS ·  Hanna ·  FAQ)*

**Top keys:**

-  Pages : 979 Pages⏎Status : Available For⟪ Download⟫⏎Last
-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
-  by: Aoitenshi⏎⏎« Prev Chapter⟪ ¦⟫ Main Page
- The Biggest Stories Of The Week (August 3⟪,⟫ 201
- ⏎⏎⏎⏎    • Type: Bug⏎    • Status⟪:⟫ Closed⏎
- 5.⏎⏎All posts will be moved to my tumblr⟪ page⟫:⏎⏎Please
-  soy balance me out?⏎no reactions⏎⏎comments (⟪7⟫)⏎⏎ 
- .⏎⏎This is not another of those posts that you⟪ will⟫ find flooding

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  me out?⏎no reactions⏎⏎comments (⟦7⟧  →  ?⏎no reactions⏎⏎comments (⟪7⟫)⏎⏎  (0.84, h5)
-  Aoitenshi⏎⏎« Prev Chapter⟦ ¦⟧  →  enshi⏎⏎« Prev Chapter⟪ ¦⟫ Main  (0.75, h5)
-  • Type: Bug⏎    • Status⟦:⟧  →  ystem lock⏎⏎⏎⏎    • Type⟪:⟫ Bug  (0.53, h5)
-  Available For Download⏎Last checked : ⟦21⟧  →   Download⏎Last checked : ⟪21⟫ Minutes  (0.50, h5)
-  Emerging Infectious Diseases, 13(⟦3⟧  →   2007;13(⟪3⟫):  (0.21, h5)
- Prev 1 4 5 ⟦6⟧  →  Prev 1 4 ⟪5⟫   (0.43, h5)

#### L4 kv2 c76 (head h5) — work 0.015, rate 0.151 | cos(k, init)=0.28, cos(q, init)=0.54, cos(k, q)=+0.50

**Lens reads (trained; init in parentheses):**

- `key S`:  crab · ög · 460 ·  mand · hyp · Pink ·  Nikol · Daniel  *(init: oks · angan · Johnson · -grid ·  Nairobi)*
- `key S_z`: hyp ·  mand · loi · Daniel · 460 · cascade ·  Nikol ·  crab  *(init: oks · angan · -grid · Johnson · iang)*
- `key R`: as · rot · udeau · wood · ian · /L · -lat ·  (/  *(init:  Alias · ccb ·  maj · chts · ke)*
- `key R_z`: like · as · central · -lat · .after · ify · 然 · ovsky  *(init:  Alias ·  maj · Tail ·  alias ·  ",")*
- `query S`: Ka · Alpha · Ma · 724 · Rh ·  Alpha · 647 · ,alpha  *(init:  Chen ·  Moroccan ·  Colombian · Kr ·  Armenian)*
- `query S_z`: Ka · Alpha · Rh · 724 ·  Omaha · 647 ·  Laguna ·  Alpha  *(init:  Moreno ·  Chen ·  Mayer ·  Mori ·  Moroccan)*
- `query R`: ency · ®, ·  Jr ·  expans · etz ·  ® · ropol · ề  *(init: ropol · -Am ·  himself · iller · -Bold)*
- `query R_z`:  expans · ®, · ề ·  ru · Summon ·  Jak · ency ·  reducer  *(init: ropol · ung · iller · (tm ·  Kauf)*

**Top keys:**

- 1⏎⏎Samatha (Pāli), ś⟪am⟫atha (
-  genus Lilium, which is part of the L⟪ili⟫aceae
-  acquisitions between major players such as Speedway, Hess,⟪ Sun⟫oco and
- , Nearctic Saturniid moth in the family Saturn⟪i⟫idae
-  Center for permission to reprint.⏎Following Dr. P⟪fe⟫iffer’s
-  Paper Sonora, Mexico was the ideal location for⟪ Guill⟫ermo’s
- Would love a comment every so often <<⏎⏎Sh⟪ir⟫itsu Eb
-  we fall for it⏎⏎Reading through Aldous H⟪ux⟫ley‘s

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  so for instance I had my dd on⟦ cl⟧  →   meant to be a natural cl⟪omid⟫ but  (0.61, h5)
-  is no exception to this rule.⏎⏎K⟦uld⟧  →   on the first contestant - Kul⟪deep⟫ Singh  (0.09, h5)
- . This family includes hyacinths,⟦ tul⟧  →  . This family includes hyacin⟪ths⟫,  (0.13, h5)
-  etc.⏎⏎haagandsons8Ha⟦ag⟧  →  haagandsons8Ha⟪ag⟫ and  (0.19, h5)
- quite often musical abilities), she caught Arch⟦amb⟧  →   Marion-Rivard and Alexandre⟪ Land⟫ry  (0.14, h5)
-  chase their own. ⏎⏎Recently,⟦ Trev⟧  →   imagination. Tru Def and⟪ Trev⟫oy  (0.15, h5)

#### L4 kv2 c75 (head h4) — work 0.015, rate 0.210 | cos(k, init)=0.15, cos(q, init)=0.39, cos(k, q)=+0.68

**Lens reads (trained; init in parentheses):**

- `key S`:  strategies ·  strengths ·  Strategy ·  strategy ·  flawed ·  ambitious ·  dynamics · _strategy  *(init:  cultures ·  culture ·  cultural ·  Culture ·  Anthrop)*
- `key S_z`: /material · thesis ·  Rise ·  strateg · whelming · _strategy ·  strengths ·  cohesion  *(init:  cultures · ultural ·  anthropology ·  Anthrop · Culture)*
- `key R`:  seeds ·  Seeds ·  {_ ·  seed · ikk ·  Neural ·  seeded ·  Lamar  *(init: asha · afen ·  based ·  exchange ·  Random)*
- `key R_z`:  resistant · -support · -resistant · 支 ·  neural ·  Gonzalez · Gradient · (feed  *(init:  based · -based ·  hombre ·  Random · asha)*
- `query S`: Portfolio ·  narrative ·  frameworks · Complex ·  Strategy ·  fundamentally ·  evolving · Predict  *(init:  Because ·  conformity · Because ·  philosoph ·  milieu)*
- `query S_z`: softmax · Portfolio · Predict ·  Nested · _strategy · Complex · ogeneity ·  Regression  *(init:  conformity · Because ·  Because · because · tures)*
- `query R`: imb ·  deterministic ·  based ·  Artificial ·  Struct ·  Shah ·  shape ·  domain  *(init: apons · ukan ·  cogn · ally · onta)*
- `query R_z`:  deterministic ·  Artificial ·  Shah ·  github ·  based ·  shard · imb · Considering  *(init: ukan · apons ·  cogn · 310 ·  stew)*

**Top keys:**

-  portfolio management is often overlooked. It is a data⟪ assessment⟫ and management
-  non-functional proteins etc.. Distortion of this⟪ balance⟫ is detrimental
-  is reasonable.⏎⏎The process can also help you identify⟪ weaknesses⟫ in your
- ographically dispersed isolates, a higher degree of genomic⟪ similarity⟫ than is
-  you understand the difference between sampling size to specify your⟪ model⟫ and data
-  predicts that a sufficiently compact mass will deform spacetime⟪ to⟫ form a
-  coat of paint if it is not informed by an⟪ analytical⟫ approach to
-  tease out the anthropogenic climate change-related heat impacts⟪ from⟫ natural trends

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and the environment in which it will operate⟦ and⟧  →   it is not informed by an⟪ analytical⟫ approach  (0.31, h4)
-  to achieve. Do you look to develop⟦ a⟧  →   and data used to run back⟪ tests⟫ over  (0.23, h4)
- ome dynamics and control of prote⟦ost⟧  →  dynamics and control of prote⟪ost⟫asis  (0.65, h4)
-  the scientists ran simulated scenarios to tease out⟦ the⟧  →   data, the scientists ran simulated⟪ scenarios⟫ to  (0.26, h4)
-  isolates, a higher degree of genomic⟦ similarity⟧  →  ) will predictably detect additional⟪ differences⟫,  (0.42, h5)
- hism and psychotherapy⏎⏎Four Noble⟦ Truth⟧  →   and psychotherapy⏎⏎Four Noble⟪ Truth⟫s  (0.78, h4)

### L4 kv3

#### L4 kv3 c62 (head h7) — work 0.022, rate 0.148 | cos(k, init)=0.27, cos(q, init)=0.66, cos(k, q)=+0.47

**Lens reads (trained; init in parentheses):**

- `key S`:  🙂\n\n ·  😉\n\n · .]\n\n · .\n\n\n\n\n\n\n\n\n\n\n\n · '\n\n\n · ')\r\n\r\n · ....\n\n · \n\n\n\n\n\n\n\n\n  *(init: =logging · subs · """\n\n · bane · IMITER)*
- `key S_z`: 文章 ·  artículo · baru · .chdir · ikut · gtest ·  commentaire · forums  *(init: =logging · subs · lassian · Asked · UTC)*
- `key R`: undry ·  repost ·  hereby ·  spoilers ·  reprint · tran ·  Blog ·  clickable  *(init: inker ·  Wishlist · ollah ·  itself · redd)*
- `key R_z`:  repost ·  propagate ·  reprint · blog ·  sondern ·  IEEE ·  moderator ·  HERE  *(init: inker · -comment ·  Wishlist ·  gz ·  contrib)*
- `query S`:  🙂\n\n ·  😉\n\n · ....\n\n · \r\n\r\n\r\n\r\n ·  !\n\n · .]\n\n ·  Links ·  HERE  *(init:  rant ·  Comments ·  😉\n\n ·  🙂\n\n · ropped)*
- `query S_z`:  HERE ·  Links · _arrow · .Comment · _^ ·  🙂\n\n · \r\n\r\n\r\n\r\n · ....\n\n  *(init: ropped · Forgot ·  Comments · MainThread · !\\)*
- `query R`: -summary ·  summaries ·  Readers ·  futuro · rade ·  Links ·  herein ·  readers  *(init:  futuro ·  myself · my · I ·  filesize)*
- `query R_z`:  Readers ·  summaries · rade · -summary · Discussion ·  readers ·  Links ·  SUMMARY  *(init:  futuro · I ·  filesize ·  posts · /thread)*

**Top keys:**

-  easy and fast.⏎⏎This is not another of those⟪ posts⟫ that you
- .⏎⏎Thanks in advanced!!⏎⏎share¦improve this⟪ question⟫⏎⏎9
-  without any data loss.⏎⏎share¦improve this⟪ question⟫⏎⏎2
- ing/⏎⏎Other suggestions?⏎⏎share¦improve this⟪ question⟫⏎Care
-  houses go well together, so don't let this⟪ article⟫ discourage you
-  Integral · Esoteric · Meditation⏎⏎Part of a⟪ series⟫ on⏎⏎⏎
-  – Flamin’ Groovies⏎⏎⏎⏎In my last⟪ blog⟫ post I
-  These problems, which are beyond the scope of this⟪ guide⟫, include

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  at what frequency.⏎⏎share¦improve⟦ this⟧  →  ?⏎⏎share¦improve this⟪ question⟫⏎  (0.22, h7)
-  a VPN connection.⏎⏎share¦improve⟦ this⟧  →  !!⏎⏎share¦improve this⟪ question⟫⏎⏎  (0.18, h7)
-  find more options.⏎⏎share¦improve⟦ this⟧  →  .⏎⏎share¦improve this⟪ question⟫⏎⏎  (0.41, h7)
-  this page. I've reposted it⟦ below⟧  →   this page. I've repost⟪ed⟫ it  (0.27, h7)
- , such as calling foreign. will be⟦ updated⟧  →   as calling foreign. will be⟪ updated⟫ as  (0.60, h7)
-  parts. In a later post we will⟦ analyze⟧  →  . In a later post we⟪ will⟫ analyze  (0.29, h7)

#### L4 kv3 c117 (head h6) — work 0.015, rate 0.180 | cos(k, init)=0.37, cos(q, init)=0.25, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  inventions ·  artworks ·  emotions ·  physicians ·  foreigners ·  surgeons ·  researchers ·  researcher  *(init:  uh ·  Cloud ·  votre · 我们 ·  Wooden)*
- `key S_z`:  surgeons ·  artworks ·  tissues ·  surgeon ·  journals · Patients ·  physicians ·  researcher  *(init:  you ·  youre ·  votre ·  (); ·  uh)*
- `key R`:  of · -of ·  and · builder · Advisor · isphere · maker · 's  *(init:  also · also ·  that · auss ·  Jupiter)*
- `key R_z`:  of · -wise · -of ·  that · -tr · builder · -con ·  will  *(init:  also ·  Jupiter ·  that · also ·  shark)*
- `query S`:  meticulous ·  throughput ·  occupy ·  trajectory ·  pathology ·  entering ·  typography ·  trajectories  *(init:  ° ·  degree · ° ·  gt ·  votre)*
- `query S_z`:  occupy ·  theano ·  entering · -content ·  adorned ·  throughput ·  ingress ·  typography  *(init:  ° · ° ·  gt ·  ern ·  degree)*
- `query R`:  teardown · upt · eva ·  et ·  figures ·  prom ·  cells ·  disruption  *(init:  ?\n · ...\n\n\n · ...\n ·  ...\n ·  :\n)*
- `query R_z`:  disruption ·  teardown ·  cells ·  prom ·  disruptions ·  college ·  figures ·  Prom  *(init: ..\n · ....\n · ...\n ·  });\n ·  ?\n)*

**Top keys:**

-  spread out, the less impact each element of the⟪ business⟫ has.
-  Industry changes would need to be made. Like many⟪ companies⟫ facing similar
-  That’s where portfolio management comes in.⏎⏎In many⟪ organizations⟫, portfolio
- 1st cycle but from what I've read your⟪ body⟫ might react
-  L 2 0 1 4 Each⟪ location⟫ features a
- copy. Endoscopy is a process whereby the⟪ surgeon⟫ can look
-  sections added by the editor to define and explain each⟪ disorder⟫.)⏎⏎The
-  failure. ⏎⏎My group is interested in how⟪ cells⟫ control the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ’s where the story ended. Systems became⟦ data⟧  →  ’s where the story ended.⟪ Systems⟫ became  (0.70, h6)
- ). First, since all living organisms are⟦ related⟧  →  ). First, since all living⟪ organisms⟫ are  (0.42, h6)
-  and social consequences. CHAPTER 20 EM⟦OTION⟧  →   consequences. CHAPTER 20 EM⟪OTION⟫   (0.78, h7)
-  given another position as the company jock⟦e⟧  →   are given another position as the⟪ company⟫ j  (0.28, h6)
- 1 4 Each location features a schedule⟦ and⟧  →  ⟪Restaurant⟫ Development  (0.38, h6)
-  for ten minutes, I arrive at Depart⟦ure⟧  →   monorail heading to the⟪ headquarters⟫.⏎⏎  (0.26, h7)

#### L4 kv3 c19 (head h6) — work 0.015, rate 0.169 | cos(k, init)=0.33, cos(q, init)=0.64, cos(k, q)=+0.53

**Lens reads (trained; init in parentheses):**

- `key S`:  Clan ·  clan ·  roster · /team ·  clans ·  Elite ·  manpower ·  Industrial  *(init:  workforce ·  employees ·  worker ·  muscle ·  employee)*
- `key S_z`: /team ·  roster ·  Clan ·  caste ·  Elite ·  manpower ·  clan · teams  *(init:  workforce ·  worker ·  employees · _worker ·  labour)*
- `key R`:  salary ·  humanoid ·  salaries ·  physique ·  roster ·  outnumber ·  roles ·  dwar  *(init:  jobs ·  labour ·  workforce · jobs ·  wage)*
- `key R_z`:  humanoid ·  roles ·  salary ·  salaries ·  roster ·  staffing ·  athletes ·  wage  *(init:  Employees ·  Mourinho · .worker ·  workforce ·  workers)*
- `query S`:  PvP ·  fleets ·  roster ·  camar ·  fleet · (players ·  personality ·  warrior  *(init:  hydraulic ·  fleets ·  Equipment ·  boilers ·  vocational)*
- `query S_z`:  PvP · lvl ·  roster ·  fleets ·  camar · (players · veyor ·  combat  *(init: fleet ·  hydraulic ·  vocational ·  boilers · .manager)*
- `query R`: tees ·  each ·  wage ·  payroll · 他 ·  theirs ·  assignment ·  His  *(init:  employees ·  they ·  payroll ·  mort · employees)*
- `query R_z`:  wage ·  HR ·  payroll · tees ·  mortality ·  aff · 他 ·  assignment  *(init:  employees ·  employer ·  payroll ·  customers ·  Employer)*

**Top keys:**

-  of militarism. Until recently, the Canadian Armed⟪ Forces⟫ was popular
-  looks clearly different.⏎⏎He must be from the Leader⟪ class⟫. The
- ats 10 pieces of trash on a 23⟪ man⟫ roster.
-  anything you read about Tavares not being the⟪ NHL⟫'s No
-  a number of its holdings and a huge number of⟪ employees⟫.⏎⏎It
-  a schedule and score board that showcase local high school⟪ teams⟫. Each
-  communication, it is possible to mechanize the lower⟪ leadership⟫. As
- ⏎Buddhahood · Bodhisatt⟪va⟫⏎Four

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Colonel Ross Ermel, a⟦ commander⟧  →   the Saskatchewan government, the Canadian⟪ military⟫ is  (0.21, h7)
-  must be from the Leader class. The⟦ combat⟧  →  He must be from the Leader⟪ class⟫.  (0.14, h7)
-  "I'm a 60% disabled⟦ vet⟧  →   Works, a project to provide⟪ veterans⟫ with  (0.50, h7)
-  inglorious past that haunts each⟦ man⟧  →   that is meant for vintage-era⟪ hockey⟫.  (0.15, h7)
-  log. The namenode machine has⟦ ⟧  →   log. The namenode⟪ machine⟫ has  (0.50, h7)
-  is blind. I'm already a '⟦terror⟧  →   higher ups... And the actual⟪ military⟫.  (0.32, h7)

#### L4 kv3 c20 (head h7) — work 0.015, rate 0.164 | cos(k, init)=0.24, cos(q, init)=0.37, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  ghosts ·  Trilogy · Titan ·  Monster · spiel ·  Swiss ·  aliens ·  Welsh  *(init:  risk · ARAM · Josh ·  risking ·  Josh)*
- `key S_z`:  Swiss · innitus · wolf ·  volunt · spiel · Transformer · Normals · .templates  *(init: rief · ARAM ·  Skywalker · jandro ·  risk)*
- `key R`:  and ·  (/ · /S · -like · /non · ite · uzzi · lez  *(init:  Alam ·  his ·  son ·  himself ·  proph)*
- `key R_z`:  and ·  (/ ·  ( ·  almost · /S · -type · ite · ning  *(init:  son ·  proph · .Produ ·  Alam ·  Al)*
- `query S`:  cortical ·  whatever ·  oss ·  mainstream ·  testimony ·  emotionally ·  onstage · \tthe  *(init: His ·  Teaching ·  His · He · analysis)*
- `query S_z`:  cortical ·  whatever · &type · \tthe ·  tissue ·  Neuro · whatever ·  oss  *(init:  His · >` ·  Teaching ·  saya ·  Satoshi)*
- `query R`: graph ·  \u200b\u200b · AX ·  MOST ·  graph · Sketch · oser · croft  *(init: .linkedin · jal · project · herit · jah)*
- `query R_z`: Gu · Sketch ·  MOST · graph ·  graph · AX ·  perceived · _ESCAPE  *(init: _projects · CLIENT · Clients · Sketch · /projects)*

**Top keys:**

-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  – Go! Go! Here We Go! Rock⟪ Lee⟫/Oton
-  define and explain each disorder.)⏎⏎The term "sch⟪izophren⟫ia"
-  of first love is hard to resist⏎⏎Gabri⟪elle⟫ Marion-R
-  and then in forums.⏎⏎I suppose the claim that⟪ Gandhi⟫'s legacy
- !⏎⏎On April 1st, little Miss Gr⟪acen⟫ turned 
- ⏎A few black feathers landed on top of Vent⟪us⟫, some
-  of their Indiegogo project for "Mart⟪ell⟫ TV",

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  it was a long time coming -- his⟦ racism⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.40, h7)
-  is living together at Fraser's Ridge.⟦ Jamie⟧  →   like one big, ongoing Out⟪lander⟫ movie  (0.80, h7)
-  delusions of grandeur with lack of⟦ insight⟧  →   "psychiatric illness" or⟪ Alzheimer⟫’s  (0.29, h7)
-  have motives... Angels, Demons,⟦ Hy⟧  →   feathers landed on top of Vent⟪us⟫,  (0.34, h7)
-  relationship among tourists, local businesses, and⟦ host⟧  →  �⏎⏎Crimes Against Tour⟪ists⟫⏎⏎  (0.19, h7)
-  severe, and is constant rather than thro⟦bbing⟧  →   more prone to develop tension-type⟪ headaches⟫ more  (0.28, h7)

### L4 kv4

#### L4 kv4 c7 (head h9) — work 0.018, rate 0.011 | cos(k, init)=0.28, cos(q, init)=0.36, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  blond ·  Alexand ·  VM ·  recieved · ByteArray ·  bastard · .Results ·  cyan  *(init:  Many ·  fifteen ·  slid ·  eighteen ·  blind)*
- `key S_z`:  recieved ·  Alexand · dic ·  blond · .deep · 串 · srv · -send  *(init:  Many ·  slid · rieved ·  testified ·  fifteen)*
- `key R`:  when ·  each · amon · . ·  that · .\n\n · , · :  *(init: lobal ·  organis · organisation · gli · ".\n)*
- `key R_z`:  when ·  that · . ·  from · .\n\n ·  at · , ·  because  *(init: )))\n · "All ·  Bishop · "T · "D)*
- `query S`:  largely ·  traditionally ·  mainstream ·  principally ·  greatly ·  abound ·  mostly ·  prosper  *(init:  deposits ·  Emm ·  Barnett · .AutoField · adx)*
- `query S_z`:  largely ·  prosper ·  greatly ·  cortical ·  substantially ·  mainstream ·  dearly ·  abound  *(init: FixedSize · adx · Ã · .AutoField ·  erro)*
- `query R`:  and ·  with ·  which ·  for · -based · . · -oriented ·  ("  *(init:  nowrap ·  accountant ·  analyst ·  measurement ·  calculator)*
- `query R_z`:  and ·  with ·  for · . ·  making ·  which · -oriented · -based  *(init:  accountant ·  analyst ·  nowrap ·  magnesium ·  quadratic)*

**Top keys:**

-  Reference source index counter each time, the view that⟪ she⟫ is accustomed
- ayana Sutras⏎Vinaya · Ab⟪hid⟫hamma
- 3) "No one can see the kingdom of⟪ God⟫ unless they
-  transits point to sadness? Look for a prolonged⟪ Saturn⟫ transit.
-  Jun 4 '09 at 19:10⟪⏎⏎⟫If your
-  end of each instar, a small amount of⟪ silk⟫ is placed
-  in a freestyle session with Ty Dolla $⟪ign⟫. More
-  but not as strong so for instance I had my⟪ dd⟫ on cl

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 530 PART IV HIGHER FUNCTIONS A⟦ study⟧  →  ⟪Gain⟫ up  (0.75, h9)
-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.76, h9)
-  as visual memory, copying, drawing and⟦ rhythm⟧  →  ⟪Brain⟫ Injury  (0.57, h9)
-  defensively from Orlando Hudson, who won a⟦ Gold⟧  →  ⟪What⟫'s  (0.67, h9)
-  veneer is a cavity filled with with⟦ glue⟧  →  ⟪Simple⟫ Adjustable  (0.57, h9)
- ths will lay more eggs in a favorable⟦ climate⟧  →  ⟪Act⟫ias  (0.55, h9)

#### L4 kv4 c46 (head h8) — work 0.017, rate 0.135 | cos(k, init)=0.23, cos(q, init)=0.33, cos(k, q)=+0.63

**Lens reads (trained; init in parentheses):**

- `key S`: \tb · \tT · _tr · (m · (t · \tst · (p · Ca  *(init: (T · (W ·  T · -N ·  N)*
- `key S_z`: _tr · \tst ·  pp · Ca · \tb · >b ·  Pb ·  加  *(init:  T ·  N ·  S ·  W ·  P)*
- `key R`: cie · ids · boards · acks · umba · ims · ump · eter  *(init: ALLY · eph · jal · anned · sn)*
- `key R_z`: acks · antage · -g · cie · umba · 没 · op · iker  *(init: anned · sn · eph · ALLY ·  가)*
- `query S`:  δ · _tr ·  teng · (t · Ass ·  tap · ,T · App  *(init:  N ·  T · _N · :\n\n\n\n\n\n · T)*
- `query S_z`:  teng · _tr ·  δ ·  tap · Eff ·  с · .tr · ッ  *(init: S ·  S ·  N ·  T · T)*
- `query R`: erman · ken · oret · antage · avar · amen · ium · ulle  *(init: AO · eph · alted · inci · ocha)*
- `query R_z`: -doc · antage · cp · erman · amen · avar · ken · lw  *(init: AO ·  Allah · optimizer · _clone · alted)*

**Top keys:**

-  cortex.⏎⏎Preclinical studies in animal models involving b⟪bro⟫kers prim
-  will both the taps take to fill the tank (⟪le⟫akage
-       could conclude, that maybe he just didn't⟪ EN⟫JOY
-  so that I could keep the desktop clear. The⟪ IN⟫SEKT
- ¦improve this answer⏎Backtesting and Back⟪C⟫asting are
- ance⏎⏎The percent Daily Intake values used in⟪ DIG⟫ are based
-  for their academic and athletic achievements. Additionally, the⟪ res⟫- t
-  share value.⏎⏎Vivendi isn't around to⟪ le⟫ech off

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  30 in Atlanta and only two in⟦ St⟧  →  Trip first started building stores in⟪ St⟫.  (0.65, h8)
-  For shame.⏎⏎For lack of anything less⟦ c⟧  →  .⏎⏎For lack of anything less⟪ c⟫liche  (0.80, h8)
- ⏎⏎Like I said, I initially ⟦ass⟧  →   I said, I initially ⟪ass⟫umed  (0.78, h8)
- isu Chuugaku — solarblade @⟦ ⟧  →  ugaku — solarblade @⟪ ⟫6  (0.99, h8)
-  the sheen away from her work.⟦ Sur⟧  →  en away from her work.⟪ Sur⟫prising  (0.83, h8)
-  extended.⏎⏎IKEA funtimes⏎⏎I⟦ l⟧  →  IKEA funtimes⏎⏎I⟪ l⟫ugged  (0.69, h8)

#### L4 kv4 c98 (head h9) — work 0.014, rate 0.155 | cos(k, init)=0.32, cos(q, init)=0.42, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`: Our · And ·  Our ·  And · So · 'm ·  etc · ’m  *(init: .There · There · Entre · ENER · Tem)*
- `key S_z`: €™ · 还 ·  And · And · Only · … · Or ·  Or  *(init: .There · There · Entre ·  There ·  Themes)*
- `key R`: ADA · ETA · IG · ″ · UTO · FIN · OOT · think  *(init:  downside · con · ides · -Ch ·  PY)*
- `key R_z`: ADA · IG ·  carefully · think · ada · _TP · -------------------------------------------------------------------------------- ·  clue  *(init:  PY · -Ch ·  downside · con ·  imperfect)*
- `query S`:  unsettling ·  insists ·  technicians ·  hopefully ·  insisting ·  oddly ·  heck ·  personalities  *(init:  essentials ·  specifics ·  insights · ís ·  Foundations)*
- `query S_z`:  insists ·  unsettling ·  technicians ·  insisting ·  unaware ·  horrend ·  insistence ·  robotics  *(init: ís · dis ·  guise ·  digs ·  Foundations)*
- `query R`: :\n\n · .\n\n ·  their ·  organized · ,\n\n · 5 · —\n\n · Their  *(init:  —\n\n ·  isn · arde ·  aside ·  we)*
- `query R_z`: .\n\n · :\n\n · ,\n\n · 5 ·  organized ·  the ·  their · --\n\n  *(init:  isn ·  we ·  doesn · arde · _NOTE)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  as of November 1st 2015.⏎⏎⟪All⟫ posts will
- ational modifications, elimination of non-functional proteins⟪ etc⟫.. 
-  Pfeiffer, Ph.D., M.D.⏎⟪Our⟫ grateful acknowledgement
-  slide off like water off a duck's back.)⏎⏎⟪This⟫ is mostly
-  manufacturing approach could sell similar products at lower prices.⏎⏎⟪In⟫ addition,
-  children at the end of school-based athletic games.⟪ "⟫The award
-  poor man's porridge fit for the sewer.⟪ This⟫ is not

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- plasia of the breasts in men.⟦ This⟧  →   of the breasts in men.⟪ This⟫ is  (0.98, h8)
-  restaurants, supermarkets, theatres and hospital⟦.⏎⏎⟧  →   supermarkets, theatres and hospital⟪.⏎⏎⟫All  (0.99, h8)
- , rubbish, refuse and hockey excrement⟦.⏎⏎⟧  →  , refuse and hockey excrement⟪.⏎⏎⟫Le  (0.96, h8)
- , being Bitcoin and Ethereum the most recognized⟦.⏎⏎⟧  →   Bitcoin and Ethereum the most recognized⟪.⏎⏎⟫Meanwhile  (0.99, h8)
-  like water off a duck's back.)⏎⏎⟦This⟧  →   off a duck's back.)⏎⏎⟪This⟫ is  (0.99, h8)
-  November 1st 2015.⏎⏎⟦All⟧  →  1st 2015.⏎⏎⟪All⟫ posts  (0.99, h8)

#### L4 kv4 c88 (head h8) — work 0.013, rate 0.121 | cos(k, init)=-0.44, cos(q, init)=-0.46, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  commonplace ·  humanoid ·  understandably ·  Ironically · oproject ·  astounding · ochrome ·  synonymous  *(init: }"\n\n · "}\n · }")\n\n · .Span · )"\n\n)*
- `key S_z`: oproject · ochrome · atical · HomePage · .hardware · heiro · haft · ное  *(init: caffold · .share · allows · atest · .align)*
- `key R`: ología · eparator · \u200c · ând ·  variety ·  (*. · OCI · Ending  *(init:  actually ·  still ·  too ·  someone ·  literally)*
- `key R_z`:  dismissed · .# ·  variety ·  Jeremiah ·  belong · \u200c · EI · ología  *(init:  actually ·  literally ·  too ·  pretty ·  still)*
- `query S`:  weird ·  tonight ·  whore ·  vision ·  kinda ·  innovate ·  inventive · voice  *(init:  })\n\n\n · "}\n\n · })\n\n\n · ()))\n\n · }")\n\n)*
- `query S_z`:  whore · voice · quite ·  Awake ·  quartz ·  Byron ·  inventive ·  vision  *(init: .\n\n · ?\n\n · ]\n\n · .Cont · \n\n)*
- `query R`: ized · ised ·  sure ·  sort · ist ·  sorts · ’s ·  sebuah  *(init: aways · "She · permanent · esty · acles)*
- `query R_z`: ised ·  sort · ized ·  sure ·  sebuah ·  ( ·  ears ·  Truly  *(init: aways · permanent ·  downside · cur ·  Wilmington)*

**Top keys:**

-  a cryptocurrency? And blockchain?⏎⏎The official theory says⟪ that⟫ a cryptocurrency
-  the rage these days if you are an avid fan⟪ of⟫ cocktails.
-  elegant, showy flowers. Both are angios⟪perms⟫, or
-  ⏎8. What book character do you most identify⟪ with⟫?⏎The
-  can the letters of the word ‘BLOATING⟪’⟫ be arranged
-  long-promised punitive measures against $60 billion worth⟪ of⟫ Chinese goods
-  are two kinds of propaganda — rational propaganda in favor⟪ of⟫ action that
-  your network in the USA. This will allow you⟪ to⟫ remote into

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  activity? Whether that be in the guise⟦ of⟧  →   Whether that be in the guise⟪ of⟫ using  (0.98, h8)
- ? And blockchain?⏎⏎The official theory says⟦ that⟧  →   blockchain?⏎⏎The official theory says⟪ that⟫ a  (0.98, h8)
- ised punitive measures against $60 billion worth⟦ of⟧  →   measures against $60 billion worth⟪ of⟫ Chinese  (0.98, h8)
-  as your life is not an authentic expression⟦ of⟧  →   life is not an authentic expression⟪ of⟫ the  (1.00, h8)
- -speaker, eighty million people were deprived⟦ of⟧  →  , eighty million people were deprived⟪ of⟫ independent  (0.99, h8)
-  also the land where queens once copulated⟦ with⟧  →   land where queens once copulated⟪ with⟫ dead  (1.00, h8)

### L4 kv5

#### L4 kv5 c15 (head h11) — work 0.015, rate 0.173 | cos(k, init)=0.36, cos(q, init)=0.66, cos(k, q)=+0.63

**Lens reads (trained; init in parentheses):**

- `key S`:  dangerous ·  bad ·  devastating ·  damage ·  dangers ·  brutality ·  damaged · Bad  *(init:  bomb ·  vulnerabilities ·  Bomb ·  disasters ·  bombs)*
- `key S_z`: Bad ·  fatal ·  bad · bad ·  damage · Risk ·  Criminal ·  dangerous  *(init:  bomb ·  vulnerabilities ·  Bomb ·  bombs · bomb)*
- `key R`:  mitigation ·  Severity ·  severity ·  damaging · Severity ·  perpetrated ·  Symptoms ·  symptoms  *(init:  deton · fatal ·  deadliest ·  lethal ·  devastating)*
- `key R_z`:  mitigation ·  perpetrated ·  symptoms ·  mitigate ·  mitig ·  Severity ·  escalate ·  damaging  *(init:  deton ·  Prevention · fatal ·  explosives ·  terrorism)*
- `query S`:  dangerous ·  impunity ·  deadliest ·  devastating ·  deadly ·  brutality ·  severity ·  threat  *(init:  dangerous ·  threat ·  lethal ·  terrorists ·  violent)*
- `query S_z`:  impunity ·  dangerous ·  deadliest · ErrorHandler ·  notorious ·  offences ·  harmless ·  devastating  *(init:  terror ·  victims ·  threat ·  deadliest ·  victim)*
- `query R`:  deadliest · Severity ·  inflict ·  mitigation · /mit ·  ATTACK ·  Attack ·  attack  *(init:  victims ·  fatalities ·  Deaths ·  Victims ·  victim)*
- `query R_z`:  deadliest · Severity ·  inflict · .attack ·  mitigation ·  deadly ·  crimes ·  dangerous  *(init:  victims ·  fatalities ·  Victims ·  Deaths ·  victim)*

**Top keys:**

-  it can be thrust into these bony structures causing⟪ injury⟫.⏎⏎Types
- .⏎⏎Treatment is initially directed to halting any acute⟪ infection⟫ by the
-  Oppenheimer-Volkoff limit following a supern⟪ova⟫ explosion.⏎⏎
-  salmonella, it is unlikely you would die from⟪ it⟫. The
-  economic crimes (e.g., robbery, burglary)⟪ in⟫ some highly
-  might be just treating the symptoms, leaving the gaping⟪ wound⟫ untouched.
-  that the nature of the threat from cyber-crim⟪inals⟫ is changing
-  the place of clean air. The house was on⟪ fire⟫!⏎Rec

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  treating the symptoms, leaving the gaping wound⟦ untouched⟧  →   the symptoms, leaving the gaping⟪ wound⟫ untouched  (0.60, h11)
-  (e.g., robbery, burglary)⟦ in⟧  →   economic crimes (e.g.,⟪ robbery⟫,  (0.27, h11)
- .⏎⏎Skull fracture⏎⏎A skull fracture⟦ is⟧  →  Skull fracture⏎⏎A skull⟪ fracture⟫ is  (0.24, h11)
- mended so the evils that ⏎     ⟦ lur⟧  →   be ammended so the⟪ evils⟫ that  (0.69, h11)
-  getting food poisoning, or salmonella,⟦ is⟧  →   the risk of someone getting food⟪ poisoning⟫,  (0.38, h11)
-  it out of nowhere self-destructs during⟦ fierce⟧  →   of nowhere self-destructs during⟪ fierce⟫ climate  (0.84, h10)

#### L4 kv5 c100 (head h11) — work 0.014, rate 0.155 | cos(k, init)=0.30, cos(q, init)=0.64, cos(k, q)=+0.47

**Lens reads (trained; init in parentheses):**

- `key S`:  summarized · ************************************************ ·  Commentary ·  Chair ·  Museum · Hon · boxed · ました  *(init: "%( · '%( · Unary · CRY ·  "/",)*
- `key S_z`:  dernier · boxed · ました · .gca · #endif ·  Commentary ·  medal ·  terug  *(init:  %( · "%( · '%( · #{ · Unary)*
- `key R`:  spoiler · erve ·  spoilers ·  Sections · lay · minent · redo · brief  *(init:  topics ·  Topics · habi · /examples ·  why)*
- `key R_z`: erve ·  Professor ·  Sections ·  rescued ·  guiding · umn ·  titled · minent  *(init:  topics ·  Topics ·  why ·  Highlights ·  highlights)*
- `query S`:  artikel · IGHLIGHT · <hr · owy · gements · Archive · jon · Wow  *(init: Brief ·  commentary · posium ·  subtitle ·  artikel)*
- `query S_z`: <hr ·  artikel · gements · IGHLIGHT · gments · untos · rosis ·  artículo  *(init:  artikel · posium · Brief ·  subtitle · <hr)*
- `query R`: ansk ·  comment ·  editorial · otate ·  readers ·  commenting · richt ·  substantive  *(init:  content ·  Content · -summary ·  Contents ·  topics)*
- `query R_z`:  substantive ·  comment · -doc ·  editorial ·  readers ·  commenting · iked · otate  *(init:  content ·  Content · 内容 ·  topics ·  lectures)*

**Top keys:**

-  help you analyze your local problem. Finally, it⟪ provides⟫ a number
-  all the nitty gritty, I want to talk⟪ about⟫ some trends
- 'll see Ben's responses called out in each⟪ section⟫ of the
-  on the QB Inquirer, we will be telling⟪ you⟫ of it
-  In a later post we will analyze this terminology more⟪ thoroughly⟫. We
-  will not skip on my promise to continue the series⟪ on⟫ game writing
-  text are sections added by the editor to define and⟪ explain⟫ each disorder
-  some sectors.⏎⏎The review by Maier et al⟪ provides⟫ a window

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  telling you of it. We ⏎     ⟦ will⟧  →  quirer, we will be telling⟪ you⟫ of  (0.25, h11)
-  that those details are out of the way⟦,⟧  →   details are out of the way⟪,⟫ we  (0.58, h10)
-  two parts. In a later post we⟦ will⟧  →  . In a later post we⟪ will⟫ analyze  (0.68, h10)
-  analyze your local problem. Finally, it⟦ provides⟧  →   local problem. Finally, it⟪ provides⟫ a  (0.41, h10)
- We couldn't agree more, and rest⟦ assured⟧  →  't agree more, and rest⟪ assured⟫,  (0.72, h10)
-  service, so I can't really comment⟦ on⟧  →   so I can't really comment⟪ on⟫ the  (0.52, h10)

#### L4 kv5 c22 (head h10) — work 0.013, rate 0.043 | cos(k, init)=0.31, cos(q, init)=0.00, cos(k, q)=-0.15

**Lens reads (trained; init in parentheses):**

- `key S`: =read · _instr · _BREAK ·  Rare ·  Mortgage · _workers · _Enable · LETE  *(init:  })\n\n\n · __)\n\n\n · '\n\n\n · ...\n\n\n · …\n\n\n)*
- `key S_z`: =read · _BREAK · LETE · _instr · _workers · .transpose · ute ·  Mortgage  *(init:  princes · -functional ·  garment · %'\n ·  retailer)*
- `key R`: , ·  to ·  on ·  top ·  into · less · o · \n  *(init: essen · unter ·  specializing · radi · lim)*
- `key R_z`: , ·  to ·  top ·  on ·  into · less · . · -only  *(init: unter · lim ·  specializing · essen ·  anywhere)*
- `query S`:  shorten ·  broaden ·  newest ·  simplistic ·  actively ·  early ·  broader ·  accomplish  *(init:  geopol ·  fines ·  lobbying ·  Rockies ·  cheaper)*
- `query S_z`:  shorten ·  broaden ·  actively ·  newest ·  newly ·  purposely ·  simplistic ·  freely  *(init:  geopol ·  Trades ·  fines ·  lobbying ·  Rockies)*
- `query R`:  thus · \xa0\n · ...\n ·  ens · \xa0 · ...\n\n · 's ·  versus  *(init:  here · icularly ·  asset · udging · alling)*
- `query R_z`:  ens ·  thus · ...\n ·  Barcelona · う ·  ( ·  ahead ·  thereby  *(init:  asset · icularly · alling · udging · =color)*

**Top keys:**

-  defensive skills have been rapidly declining. As good as⟪ Eth⟫ier is
- ’s flaws is actually how good-hearted everyone is.⟪ Claire⟫’s biggest
-  out a few times for each hole.⏎⏎After the⟪ six⟫ holes were
-  frameworks of mutual cooperation were subsequently codified in a⟪ wider⟫ memorandum (
-  people develop side-effects such as stomach problems, and⟪ par⟫acetam
-  videos can be too hard to find. But with⟪ Mart⟫ell TV
-  is greater than that of their assets alone.⏎⏎A⟪ val⟫uator determines
-  case you are ignoring the interior voice within then your⟪ people⟫, job

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the quantity of water to be further added⟦ is⟧  →   quantity of water to be further⟪ added⟫ is  (0.46, h11)
-  be too hard to find. But with⟦ Mart⟧  →   hard to find. But with⟪ Mart⟫ell  (0.24, h10)
- . It was the first dictatorship in the⟦ present⟧  →   was the first dictatorship in the⟪ present⟫ period  (0.50, h10)
-  mutual cooperation were subsequently codified in a⟦ wider⟧  →   were subsequently codified in a⟪ wider⟫ memorandum  (0.39, h10)
-  can't pick just one. Anything by⟦ Kas⟧  →   pick just one. Anything by⟪ Kas⟫ie  (0.46, h10)
- , social, mid-core. The bottom⟦ fell⟧  →  , mid-core. The bottom⟪ fell⟫ out  (0.68, h10)

#### L4 kv5 c110 (head h11) — work 0.013, rate 0.149 | cos(k, init)=0.22, cos(q, init)=0.56, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`: ?>\n\n · .]\n\n ·  ...\n\n · .).\n\n · ,…\n\n · !).\n\n · ").\n\n · ....\n\n  *(init: １０ · -reply ·  gep · ้อ ·  コ)*
- `key S_z`:  ...\n\n · ….\n\n · !).\n\n · ?>\n\n · ....\n\n · ,…\n\n · ?)\n\n · ……\n\n  *(init:  gep · @hotmail · creativecommons · elpers · :right)*
- `key R`: alore ·  também ·  Blog ·  yourselves · ?: · -summary · olicited · bsites  *(init:  anywhere ·  here ·  anybody · zens · tes)*
- `key R_z`: alore ·  também ·  briefly ·  Creative · ? ·  Username ·  solve · olicited  *(init:  anywhere ·  here ·  hot ·  anyone ·  any)*
- `query S`:  ...\n\n · ...\n\n\n · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n · ,\n\n\n · ,...\n\n · -----------\n\n · ?>\n\n · ....\n\n  *(init: .net ·  permalink · _banner ·  esta · .I)*
- `query S_z`:  ...\n\n · Posted · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n · Đ · -----------\n\n · ,\n\n\n · -\n\n · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n  *(init: .net ·  permalink · malink ·  esta · .de)*
- `query R`:  Contributor ·  Article · brain ·  article ·  essay ·  Submission ·  Essay ·  Antwort  *(init:  Disqus · oter ·  Blogger ·  coment ·  Posting)*
- `query R_z`:  essay ·  Article ·  Essay ·  Submission · brain ·  article ·  artikel ·  disabling  *(init:  spam ·  Disqus ·  mast · oter ·  Blogger)*

**Top keys:**

-  Market Paperback⏎Number of Pages : 979 Pages⟪⏎⟫Status :
-  easy and fast.⏎⏎This is not another of those⟪ posts⟫ that you
-  without any data loss.⏎⏎share¦improve this⟪ question⟫⏎⏎2
- ing/⏎⏎Other suggestions?⏎⏎share¦improve this⟪ question⟫⏎Care
- .⏎⏎Thanks in advanced!!⏎⏎share¦improve this⟪ question⟫⏎⏎9
- Kurenai January 19, 2013⟪⏎⏎⟫Filed under
- ⏎  • Show author(s) (2022⟪).⟫ An amph
- enshi⏎⏎« Prev Chapter ¦ Main Page⏎⏎⟪Chapter⟫ 5

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- prove this answer⏎I upvoted⟦ this⟧  →  share¦improve this answer⟪⏎⏎⟫You  (0.20, h11)
-  frequency.⏎⏎share¦improve this answer⟦⏎⟧  →  13 at 12:14⟪⏎⏎⟫1  (0.61, h11)
-  Dog Lover ♥ Martin⏎    201⟦9⟧  →   Tatiana⏎    201⟪9⟫-  (0.14, h10)
-  • Show author(s) (2022⟦).⟧  →   author(s) (2022⟪).⟫ An  (0.54, h10)
- .⏎⏎This is not another of those posts⟦ that⟧  →  This is not another of those⟪ posts⟫ that  (0.69, h11)
- , you'll find more options.⏎⏎share⟦¦⟧  →  share¦improve this question⟪⏎⏎⟫2  (0.32, h11)

### L4 kv6

#### L4 kv6 c38 (head h13) — work 0.103, rate 0.083 | cos(k, init)=0.38, cos(q, init)=0.22, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  depressing ·  mentality ·  ironically ·  stupid ·  drastically ·  preferably ·  principally  *(init:  operate ·  altering ·  circulated ·  foul ·  operates)*
- `key S_z`:  dope ·  ironically · _about ·  hopefully ·  depressing ·  bitch ·  purposely ·  drastically  *(init:  foul ·  altering ·  ing ·  i ·  circulated)*
- `key R`:  "( · Research · crit · ayment · lä · ulu · \\\n · ansi  *(init:  against ·  Mayer · ard · helm ·  alors)*
- `key R_z`: pod ·  "( · -match · (an · Research · AG · Kid · crit  *(init:  alors ·  Mayer · helm ·  strike · (est)*
- `query S`:  arguably ·  hopefully ·  supposedly ·  presumably ·  probably ·  objectively ·  eventually ·  hum  *(init:  emb ·  helping · Organ ·  organ ·  dangerous)*
- `query S_z`:  arguably ·  eventually ·  supposedly ·  hopefully ·  undoubtedly ·  already ·  desperately ·  appropriately  *(init:  emb ·  pasta · Organ · bringing · -con)*
- `query R`: -- · \n\n ·  ( · ...\n\n · ... · </ ·  with · \n  *(init: alien · science · agem · .cleaned · order)*
- `query R_z`: -- ·  ( · --- ·  with · ... ·  reflex · \n\n · ...\n\n  *(init: alien · .cleaned · ة ·  meme · science)*

**Top keys:**

-  apply to you and calculate:⏎⏎*You must have⟪ javascript⟫ enabled on
- 1⏎⏎Part-Timing at Evil Organization⏎Author⟪ /⟫ Cherub
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
-  is concerned, especially if it comes easy and fast⟪.⏎⏎⟫This is
-  sewer. This is not going to get any better⟪ anytime⟫ soon.⏎⏎
-  'let's do it!' and then it happened⟪".⟫ ⏎⏎
-  of the flowers to identify lilies and orchids⟪.⏎⏎⏎⟫    L

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.90, h13)
- 0⏎up to 92%⏎Minimum⟦ deposit⟧  →  ⟪Gain⟫ up  (0.79, h13)
- Salivary Stones⏎⏎Salivary⟦ stones⟧  →  ⟪Select⟫ Page  (0.77, h13)
-  care, but no warranty, express or⟦ implied⟧  →  ⟪Learn⟫ About  (0.67, h13)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.84, h13)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  ⟪Crow⟫dfunding  (0.78, h13)

#### L4 kv6 c73 (head h13) — work 0.034, rate 0.122 | cos(k, init)=0.36, cos(q, init)=0.67, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  the ·  The ·  an ·  This ·  our · \tthe ·  It · The  *(init:  the · ...">\n · __))\n · %"),\n · ,),\n)*
- `key S_z`:  it ·  It ·  I ·  our ·  my ·  In ·  i · it  *(init:  the ·  The · the · The ·  THE)*
- `key R`:  future ·  latest ·  final ·  preliminary ·  highest ·  ultimate · oretical ·  slightest  *(init:  faces · ses ·  beginning · _faces ·  slightest)*
- `key R_z`:  ears ·  places ·  final ·  heart ·  latest ·  fully ·  highest ·  closely  *(init:  beginning ·  faces · __, · _faces ·  Ark)*
- `query S`:  anymore ·  anywhere ·  shores ·  kinda ·  outer ·  campuses ·  nicer ·  financially  *(init: perhaps ·  nowhere ·  anywhere ·  perhaps ·  wholly)*
- `query S_z`:  anymore ·  seper ·  anywhere ·  shores ·  externally ·  outer ·  anyone ·  letting  *(init: perhaps ·  semi · \tthe · 外 ·  pertaining)*
- `query R`: ...</ · fully · ually · ... · ..."\n\n · part · </ ·  part  *(init: \n ·  latest · ... ·  we ·  office)*
- `query R_z`: ...</ · ... · ...... · .... ·  part · -part · part · ..."\n\n  *(init:  we · \n · ... · ...... · ....)*

**Top keys:**

-  and open data, which brought value and purpose to⟪ the⟫ data—
- ) and the Sanskrit is Shamatha. In⟪ the⟫ case of
-  evaluate responses. The guide addresses tourist crimes committed in⟪ the⟫ United States
-  have not come across a song that IS tied to⟪ the⟫ series and
-  for disperceptions that cause schizophrenia is shown in⟪ the⟫ table below
-  See map.⏎⏎Life cycle[edit]⏎⏎Based on⟪ the⟫ climate in
- ecomastia will find on its own.⏎⏎In⟪ the⟫ obese,
-  was ringing right inside my head. Being greeted in⟪ the⟫ morning by

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  present, and especially an obsessive concern with⟦ the⟧  →   with past, conceptualization about⟪ the⟫ present  (0.39, h12)
-  half the continent without refuelling.⟦ The⟧  →   their security.⏎⏎Military changes⏎⏎⟪The⟫ new  (0.30, h12)
-  medical care for any specific health issues.⏎⏎⟦The⟧  →   BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values  (0.51, h12)
-  full display the flaws and the replicas.⟦ The⟧  →   Wilson is a horrible coach.⟪ The⟫ word  (0.36, h12)
-  common throughout the world but infrequent in⟦ the⟧  →  3 (niacin) in⟪ the⟫ diet  (0.18, h12)
-  average Joe uploading videos to the site.⟦ The⟧  →   uploading videos to the site.⟪ The⟫ videos  (0.23, h12)

#### L4 kv6 c45 (head h13) — work 0.029, rate 0.146 | cos(k, init)=0.45, cos(q, init)=0.81, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`: .] · .'] · (". · /'. · ."), · .is · .) · .")  *(init: .\r\n\r\n · 。 · /.\n\n · .< · =""/>\n)*
- `key S_z`: (". · .is ·  . · (".") · .+ · (). · .] · =".  *(init: .< · 。 · .</ ·  . ·  }.)*
- `key R`: \xa0\xa0\xa0 · \xa0\xa0 · \xa0 · \xa0\xa0\xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · uzu · que · ест  *(init: icity ·  Thus ·  However ·  Earlier ·  Even)*
- `key R_z`: ест · \xa0\xa0\xa0 ·  Catch · \xa0\xa0 · que ·     \n    \n    \n · мен ·  It  *(init:  However ·  Thus ·  Even · However ·  But)*
- `query S`:  smooth ·  smoothly ·  anymore ·  smoother ·  kinda ·  vibe ·  yeah · smooth  *(init:  understandably ·  thankfully ·  anymore ·  really ·  recently)*
- `query S_z`:  smooth ·  depending ·  dentro ·  smoother ·  smoothly · smooth · elseif · \tidx  *(init:  anymore ·  thankfully ·  também ·  really ·  meanwhile)*
- `query R`:  —\n\n · UCT · ptime ·  okay ·  Plus · but ·  But ·  :\n\n  *(init:  Paper · reas ·  —\n\n · :\n\n · Paper)*
- `query R_z`:  okay ·  Plus ·  But ·  Okay · but · Paper ·  바 · Checkout  *(init:  Paper · Paper ·  paper ·  Also ·  agrees)*

**Top keys:**

-  different.Understanding a situation comes to us first⟪.⟫ After that
-  value for tax or succession planning or an estate freeze⟪.⏎⏎⟫Determining
-  we have, this is the only one truly enjoyable⟪.⟫ It is
- , happy and engaged so everyone can enjoy the experience⟪.⟫ "This
-  health, however, can cause serious complexes in males⟪.⏎⏎⟫deca
-  of being wrong, since hockey is played on ice⟪.⏎⟫  
-  beliefs and values the greater disruptive the Uranus transit⟪.⏎⏎⟫Some common
-  etc.. Distortion of this balance is detrimental⟪.⟫ For example

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  by a slow decompression of the gland⟦.⟧  →   stone and swelling of the gland⟪.⟫ This  (0.21, h12)
-  well and not create false expectations through it⟦.⟧  →   perspective while working around their views⟪.⟫ This  (0.12, h12)
-  to be disrupted under the Uranus transit⟦.⟧  →   disrupted under the Uranus transit⟪.⟫ Therefore  (0.22, h12)
-  contents of the data structure that it protects⟦.⟧  →   the data structure that it protects⟪.⟫ The  (0.31, h12)
-  - which might just have been the case⟦.⟧  →   about this guy when he finished⟪.⟫ Often  (0.16, h12)
-  there can be as many as three generations⟦.⟧  →   produce only one generation per year⟪.⟫ These  (0.22, h12)

#### L4 kv6 c86 (head h12) — work 0.025, rate 0.163 | cos(k, init)=-0.15, cos(q, init)=0.62, cos(k, q)=+0.81

**Lens reads (trained; init in parentheses):**

- `key S`: feit · .jquery · ANTE ·  Jennings ·  })\n\n\n · Ranges · _MUTEX · ']))\n\n  *(init:  understandably ·  yesterday ·  kinda ·  usual ·  yeah)*
- `key S_z`: .jquery · feit · Ranges · adro · _MUTEX ·  Jennings · Trail · _SEQUENCE  *(init:  usual ·  understandably ·  yesterday ·  newbie ·  kinda)*
- `key R`: @a · gens · ed · baum · /profile · once ·  herself · inha  *(init: ''\n · ".\n ·  Logo · "... · "-)*
- `key R_z`: @a · gens · iffer · optic · ed · bestos · /profile · intl  *(init: _accounts · '' ·  Logo · >" ·  Account)*
- `query S`:  })\n\n\n · ']))\n\n · "])) · ")} · "}\n\n · ])), · ")))\n · .jquery  *(init:  })\n\n\n · })\r\n\r\n · })\n\n\n · ANTE · "}\n\n)*
- `query S_z`: .jquery · )][ · feit · )"> · ANTE · _MUTEX · ])), · ูล  *(init: ][/ · ANTE · 在线 · .stdin ·  })\n\n\n)*
- `query R`: ed · gens · ged · lein · @a · arry · …I · erek  *(init: isors ·  Aires · uppies · WebKit ·  corresponding)*
- `query R_z`: ed · gens · ged · @a · lein · erek ·  minerals · ieder  *(init: uppies · isors ·  pri · WebKit · र)*

**Top keys:**

-  is greater than that of their assets alone.⏎⏎A⟪ val⟫uator determines
- 35-5/8” when fully extended.⏎⏎⟪IKE⟫A fun
- a Solar-Powered Tiny House⏎⏎Solar-Powered⟪ Tiny⟫ House⏎⏎
- 30 years and his sons have been working haag⟪and⟫sons4
-  earn cryptocurrencies, firewood.⏎⏎⏎2. What is⟪ Pre⟫search?⏎⏎
-  going to need to find a way to work around⟪ Eth⟫ier's
- , everything about their profiles is suspect, including their⟪ End⟫orsements
-  each night, BUT A COMMAND. YES, A⟪ COMMAND⟫! An

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 45”. Without its legs, the L⟦ACK⟧  →   a TV unit - the L⟪ACK⟫.⏎⏎  (0.47, h12)
-  than that of their assets alone.⏎⏎A⟦ val⟧  →   value of a company. A⟪ val⟫uator  (0.28, h12)
-  quite did on my own. Endorse⟦ments⟧  →   longer career. My Endorse⟪ments⟫,  (0.26, h12)
-  harmful changes is determined. gyno⟦ nipples⟧  →   per pint of gyno⟪ nipples⟫ fat  (0.24, h12)
-  too hard to find. But with Mart⟦ell⟧  →   video, has partnered with Mart⟪ell⟫ Brothers  (0.26, h12)
-  modern dictatorships:⏎⏎⏎And from here H⟦ux⟧  →   propaganda. But first, H⟪ux⟫ley  (0.18, h12)

### L4 kv7

#### L4 kv7 c117 (head h14) — work 0.029, rate 0.147 | cos(k, init)=0.45, cos(q, init)=0.70, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`: !"\n\n · !”\n\n · .''\n\n · .'\n\n · ”.\n\n · .\'"\n\n · .’\n\n · `.\n\n  *(init: cite · DataType ·  attacked ·  emotions ·  exclaimed)*
- `key S_z`: ."\n\n · .”\n\n · !\n\n · !"\n\n · !”\n\n · .” · ".\n\n · ."  *(init: cite · !</ · .</ · DataType · .fromString)*
- `key R`:  hereby · reas · ETCH · />\\ · lt · dea ·  importantly · nothing  *(init: lator · :\n\n · .\n\n ·  About · inem)*
- `key R_z`: nothing · />\\ ·  nothing ·  Nothing ·  keyboards ·  How ·  Keyboard · lt  *(init: .\n\n · :\n\n ·  About · "),\n\n · lator)*
- `query S`: !!!!! · 。\n · !!!! ·  """. · !! · .. · %. · “.  *(init: “. · %). · .". · ]'). ·  {}'.)*
- `query S_z`: !!!!! · %. · .. ·  """. · 。\n · .? · !!!! · %!  *(init: ”. · “. · %). · `). · %.)*
- `query R`:  However · \xa0 · however ·  This ·  What ·  however ·  Does ·  Finally  *(init: :\n\n · \xa0 ·  :\n\n · \xa0\xa0 · \xa0\xa0\xa0)*
- `query R_z`:  However ·  This ·  Does ·  What ·  It ·  Basically · However ·  The  *(init: :\n\n ·  However · ：\n\n ·  "." · \ufeff\n\n)*

**Top keys:**

-  all our appliances are designed to run on AC too⟪.⏎⏎⟫I realized
-  not worth it, simply to make a better cocktail⟪.⏎⏎⟫Cock
-  health, however, can cause serious complexes in males⟪.⏎⏎⟫deca
-  point source is high enough to warrant epidemiologic investigation⟪.⟫ Second,
- 's a difference between being kid tolerant and kid friendly⟪."⟫ Indeed,
-  that attitude of yours. And that wont be fun⟪."⏎⟫I grit
- s, if they could have very long legs underneath⟪.⏎⏎⟫I chose
- -tech manufacturing approach could sell similar products at lower prices⟪.⏎⏎⟫In addition

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 47,183 to $218,202⟦.⟧  →   able to save his furniture business⟪.⏎⏎⟫Gu  (0.27, h14)
-  of snow or a tempest, maybe⟦.⟧  →   for the materials that you need⟪.⏎⏎⟫House  (0.62, h14)
-  do, and no harmful changes is determined⟦.⟧  →  ia will find on its own⟪.⏎⏎⟫In  (0.16, h14)
-  then laughed, messing with his own hair⟦.⟧  →   the direction of the news tower⟪.⏎⟫"  (0.18, h14)
- ol does work in a lot of people⟦.⟧  →   coffee - a caffeine withdrawal headache⟪.⏎⟫You  (0.23, h14)
-  meaning bringing their food to the table quickly⟦.⟧  →   being kid tolerant and kid friendly⟪."⟫ Indeed  (0.23, h14)

#### L4 kv7 c107 (head h14) — work 0.019, rate 0.140 | cos(k, init)=0.31, cos(q, init)=0.70, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`: :The · .''\n\n · "\n\n\n\n · 」\n\n · Bah · "\n\n\n · ?>\n\n · ).\n\n\n\n  *(init: ]'). · ')]\n · ").\n · )).\n · '))\n)*
- `key S_z`:  Conse ·  Sext ·  CCC · Bah · Adv ·  Penis ·  Cbd · .First  *(init: tbody · ]'). · '). ·  ==== · ’.)*
- `key R`: olest · ocate · oretical · dest · most · jem ·  Prel · marks  *(init: installer · #. ·  fierc ·  selves ·  dawn)*
- `key R_z`: olest · ocate · ำ · most · dest · ับ · ressed · -ups  *(init: installer ·  dawn ·  fierc ·  virtually ·  Dist)*
- `query S`:  hut ·  enc ·  mp ·  nexus ·  EN ·  Tow ·  ausp ·  eds  *(init:  lately ·  Short ·  Earlier ·  arguably ·  recently)*
- `query S_z`:  gleich ·  enc ·  Posted ·  mp ·  ausp ·  hut ·  SPE ·  нап  *(init:  \xad · ──────── · left · &nbsp ·  Earlier)*
- `query R`:  anything ·  anyone · oku ·  any · ·· ·  everything · ... ·  nature  *(init: \xa0 · thus · \n\n · : ·  thus)*
- `query R_z`:  anything ·  anyone ·  a ·  butt ·  any · ... ·  everything ·  google  *(init: \n\n · thus · : ·  quarters ·  further)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
- ist'. Besides what does it matter to you?"⏎⟪The⟫ man chuckled
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually
- hi ("concentration") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan term
- 7⏎⏎⏎Escherichia coli Cluster Evaluation⏎⏎⟪C⟫ite This
-  and justice. This is what the police represent.⏎⏎⟪The⟫ people who
-  what else is happening within your astrological chart.⟪ The⟫ emotional response

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ? Would soy balance me out?⏎no⟦ reactions⟧  →  ⟪S⟫oya  (0.58, h14)
-  the community.⏎⏎The American Heritage Dictionary of⟦ the⟧  →  ⟪Why⟫ “  (0.41, h14)
-  accessed July 7, 2020⟦,⏎⏎⟧  →  ⟪Communication⟫ and  (0.37, h14)
- 3), 520.⏎⏎To the Editor⟦:⟧  →  ⟪⏎⏎⟫Volume  (0.60, h15)
-  Leaf Hell⏎⏎12,202pages on⟦⏎⟧  →  ⟪Arm⟫chair  (0.55, h14)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.58, h14)

#### L4 kv7 c36 (head h15) — work 0.017, rate 0.158 | cos(k, init)=0.00, cos(q, init)=0.30, cos(k, q)=+0.45

**Lens reads (trained; init in parentheses):**

- `key S`: uD ·  therefore ·  understandably · éal ·  stare ·  glance · NOT ·  mainly  *(init: -url · ictured · Watch · (Photo · {:)*
- `key S_z`: uD · >@ · éal · edList · *\\ · ields · \\ · eneral  *(init: ictured · -url · _-_ · {: · (This)*
- `key R`:  —\n\n · iddleware · ensa · atrice · ATUS · olu · alyze · ynthesis  *(init: quette ·  Getty · .ly · ub · opic)*
- `key R_z`: ock ·  Northwestern ·  nop · ...\n\n\n\n\n\n · nofollow ·  nak · .Protocol ·  Slee  *(init: quette ·  Getty · 403 ·  orange · 253)*
- `query S`: ## · """ · FIX · Therefore · _CE · Below · KeyDown · ########################################  *(init:  !\n · !\r\n · ~\n · :)\n · ,...\n)*
- `query S_z`: """ · ## · KeyDown · grily · SKU · FIX ·  eius · _CE  *(init:  +\n ·  '\n ·  --\n ·  !\n · )(\n)*
- `query R`: "\n\n · ”\n\n · ..."\n\n · qua ·  dét · …”\n\n · ’\n\n · cka  *(init:  #: · N · .svg ·  ¦ · \tN)*
- `query R_z`: Summer · '\n\n · softmax · .stride · "\n\n · .includes · ,…\n\n ·  Drill  *(init:  >\n\n · .N · N ·  Logo · .PNG)*

**Top keys:**

- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
-  OR⏎⏎Center for Problem-Oriented Policing⟪⏎⏎⟫Powerd
- ⏎⏎Sisterhood of the World Bloggers Award⟪⏎⏎⟫I was
- ?⏎⏎Five things business owners need to know about valuation⟪⏎⏎⟫Read time
- 2012⏎⏎Gracen's 4th Birthday⟪!⏎⏎⟫On April
-  Concepts Paper FIN 571 Guillermo Furniture Store Concepts⟪ Paper⟫ Sonora
- 3 timeframes to roughly gauge bias of market now⟪.⟫ Similarly,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  checked : 21 Minutes ago!⏎⏎The⟦ Fi⟧  →  Read The Fiery Cross⟪ by⟫ Diana  (0.38, h15)
-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.93, h15)
-  the similar title.smoke⏎⏎Predator⟦ of⟧  →  Predator of Flame⟪⏎⏎⟫Good  (0.64, h15)
-  represent.⏎⏎The people who cry, “⟦Def⟧  →  Why “Defund the Police⟪”⟫ is  (0.40, h15)
-  sometimes careless—while on vacation. Finally⟦,⟧  →  , tourists are lucrative targets,⟪ since⟫ they  (0.21, h15)
-  rent apartments to black people, or the⟦ time⟧  →   for years, like the time⟪ he⟫ refused  (0.19, h15)

#### L4 kv7 c52 (head h15) — work 0.016, rate 0.166 | cos(k, init)=0.53, cos(q, init)=0.77, cos(k, q)=+0.77

**Lens reads (trained; init in parentheses):**

- `key S`: "Our · "Now · "She · “She · ：“ · "label · “He · "If  *(init: "Our · “Our · “We · "We · ：“)*
- `key S_z`: "Now · ：“ · "label ·  "\' · "Just · “For · "For · “There  *(init: "Our · “Our · “We · ：“ · "We)*
- `key R`: "\n · ”\n · ..."\n ·  ..."\n ·  "\n · "\r\n · \'"\n · ?"\n  *(init: ..."\n · "\n · ."\\ ·  ..."\n · ”\n\n)*
- `key R_z`: "\n · ..."\n ·  "\n · ."\n ·  [' · !"\n · "]\n · ”\n  *(init: ..."\n · ."\\ · "\n · "\n\n · …”\n\n)*
- `query S`: “In · ：“ · "Our · “She · “This · “There · “I · “Our  *(init: ：“ · “Our · "Our · “We · “I)*
- `query S_z`: ：“ · “In · “There · "Now · “She · "That · “That · "There  *(init: ：“ · “There · "Now · “We · “That)*
- `query R`: ?"\n · "\n · ..."\n · ”\n · ."\n ·  ..."\n · ()"\n ·  "\n  *(init: "\n · ."\n · ..."\n · ?"\n · ;"\n)*
- `query R_z`: ?"\n · "\n · ..."\n · ."\n · "]\n · ”\n · }"\n · ]"\n  *(init: ."\n · ..."\n · "\n · ?"\n · .”\n)*

**Top keys:**

-  and analyzed its methods. “Hitler’s dictatorship⟪,”⟫ he said
-  were with you, we gave you this rule:⟪ '⟫The one
-  pore complex biogenesis in S. cerevisiae⟪.⟫ eL
-  board has already expressed concern that "at this rate⟪ he⟫'s going
- 1. What is your favorite book to movie adaptation⟪?⏎⟫If I
-  romanized to shamatha) "calm ab⟪iding⟫," comprises
- . Otona wa Wakatte Kurenai⟪⏎⟫  
-  unsustainable quantities of water from rivers or ground sources.⟪ ⟫2.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you, we gave you this rule:⟦ '⟧  →   we gave you this rule:⟪ '⟫The  (0.40, h15)
- Hitler’s dictatorship,” he said,⟦ “⟧  →  . “Hitler’s dictatorship⟪,”⟫ he  (0.22, h15)
-  immediately accused the US of starting “the⟦ largest⟧  →   the US of starting “the⟪ largest⟫ trade  (0.68, h15)
-  from rivers or ground sources. 2⟦.⟧  →   water from rivers or ground sources⟪.⟫   (0.51, h15)
-  much more. ⏎2. What is⟦ your⟧  →   your favorite book to movie adaptation⟪?⏎⟫If  (0.42, h15)
-  board has already expressed concern that "at⟦ this⟧  →   already expressed concern that "at⟪ this⟫ rate  (0.56, h15)

### L9 kv0

#### L9 kv0 c95 (head h0) — work 0.110, rate 0.023 | cos(k, init)=0.06, cos(q, init)=0.19, cos(k, q)=-0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  --------------------------------------------------------------------------\n · .COL · icol ·                                                  · _Remove ·  ----------------------------------------------------------------------\n ·  ######################################################################## · Kelly  *(init: Config · '))\n\n\n · "\n\n\n · ).\n\n\n · ela)*
- `key S_z`:  McGr ·  Doming · _finalize ·  McCarthy ·                                                  · FormField · ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~ ·                                 \n  *(init: _env · Config · .asset · Env · .Alignment)*
- `key R`: quel ·  could ·  whose ·  would ·  which · which ·  belonging · kin  *(init: ENTS ·  Size · ocos ·  Worst · inus)*
- `key R_z`:  would ·  could ·  may ·  mesmo · quel ·  outros ·  couldn ·  didn  *(init: DF · ENTS · .Skip ·  Worst · _size)*
- `query S`:  abound ·  freaking ·  vastly ·  squarely ·  sheer ·  largely ·  arguably ·  somehow  *(init:  expansive ·  manipulating ·  engaging ·  streamlined ·  overarching)*
- `query S_z`:  sheer ·  footh ·  decidedly ·  sincer ·  squarely ·  frivol ·  abound ·  whim  *(init:  engaging ·  engaged ·  competit ·  engages ·  manipulating)*
- `query R`:  the ·  a ·  only ·  *** ·  just ·  up ·  [ ·  when  *(init: ieux ·  customization · onne ·  overall · weights)*
- `query R_z`:  the ·  *** ·  a ·  just ·  up ·  w ·  Vis ·  only  *(init:  customization ·  parameters ·  scoring ·  sua ·  customize)*

**Top keys:**

-  field (when Ramirez leaves next year) or even⟪ first⟫ base.⏎⏎
-  working channels.⏎⏎Small stones are removed directly, whereas⟪ large⟫ stones are
-  position as a leader in the furniture market. The⟪ third⟫ potential solution
-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
-  Needs⏎You are very active Higher You are inactive⟪ Lower⟫
- ⏎⏎Crimes Against Tourists⏎⏎Guide No.⟪26⟫ (200
- share¦improve this answer⏎Backtesting and⟪ Back⟫Casting
-  of this ode to the human spirit unfolds in a⟪ Montreal⟫ choir room

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 3):520. doi:10.⟦320⟧  →  ⟪⏎⏎⟫Volume  (0.85, h1)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.95, h0)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  ⟪Crow⟫dfunding  (0.91, h1)
- ⏎Add New Page⏎⏎Ad blocker interference⟦ detected⟧  →  ⟪Arm⟫chair  (0.86, h0)
- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.86, h0)
-  cerevisiae. eLIFE.⟦ ⟧  →  ⟪•⟫ E  (0.69, h0)

#### L9 kv0 c92 (head h1) — work 0.048, rate 0.125 | cos(k, init)=0.36, cos(q, init)=0.70, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`:  :) ·  (). ·  ;) · !!! · ''. ·  Mama · “. ·  ).  *(init:  meticulously ·  proliferation ·  longitudinal ·  unanimous ·  tirelessly)*
- `key S_z`:  __________________ · __[" · .elementAt ·  și ·  ;) · ???? · です ·  :(  *(init:  kinase ·  tqdm ·  whisk ·  seismic ·  longitudinal)*
- `key R`: /or ·  hence ·  consequently · ême · éri ·  although · although · .cls  *(init: monic · \xa0 · hap ·  hence ·  :\n\n\n\n)*
- `key R_z`: ême ·  flush · .cls · Ç ·  Mé ·  hence ·                                                     ·  acqu  *(init:  Therefore ·  hence · monic ·  Hence ·  :\n\n\n\n)*
- `query S`:  understandably ·  hopefully ·  thankfully ·  arguably ·  admittedly ·  squarely ·  largely ·  supposedly  *(init:  understandably ·  underway ·  abound ·  problematic ·  arguably)*
- `query S_z`:  understandably ·  admittedly ·  plutôt ·  thankfully ·  squarely ·  anyway ·  supposedly ·  arguably  *(init:  underway ·  trio ·  problematic ·  meticulously ·  intrigued)*
- `query R`: . · :\n\n · \n\n ·  ** · .\\ · .\n\n ·   \n · --\n\n  *(init: . · :\n\n ·  ** · :\n · \xa0)*
- `query R_z`: . · .\\ · :\n\n · .\n\n ·  ** ·   \n · \n\n · .[  *(init: . · .The ·  ** · :\n\n · :\n)*

**Top keys:**

-  need to convert your energy to use regular appliances⟪⏎⏎⟫Like I
-  means not letting mismatched socks get in the way⟪.⏎⏎⟫Wearing
- How a large protein complex assembles in a cell⟪.⏎⏎⟫MOL
- HL in terms of being a little overexposed⟪."⟫ That's
-  at the wrong time, targeted as an easy mark⟪.⏎⟫  •
-  from school!⏎⏎Gettin ready for the big party⟪!⏎⏎⟫We started
- Information on the use of egg whites in cocktail recipes⟪⏎⏎⟫Raw eggs
- true to his Jain philosophy of inwardly directed violence⟪).⏎⏎⟫Unfortunately,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  minimize your tax liability before a sale.⏎⏎⟦2⟧  →  iffering expectations can cause conflict⟪⏎⏎⟫It  (0.94, h1)
-  "justice vs. charity" argument.⏎⏎⟦2⟧  →  , John 12:8⟪⏎⏎⟫These  (0.65, h1)
-  A similar headache is also common if you⟦ don⟧  →   than others when stressed or anxious⟪.⟫ So  (0.23, h1)
-  the award’s logo onto your blog.⏎⟦3⟧  →   award’s logo onto your blog⟪.⏎⟫3  (0.76, h1)
- Private Actors, Who Can Do Whatever They⟦ Want⟧  →   This Mean Free Speech is Dead⟪?⏎⏎⟫Yes  (0.40, h1)
- , I can’t help but enjoy it⟦ nonetheless⟧  →  ella” by a long shot⟪.⏎⏎⟫2  (0.40, h1)

#### L9 kv0 c57 (head h0) — work 0.026, rate 0.103 | cos(k, init)=0.10, cos(q, init)=0.25, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`: \tThe · :The · -the · —the · "The · .The · THE · >The  *(init: ificant ·  parameters ·  parameter ·  monitored ·  duration)*
- `key S_z`: +" · *A · :A · ()+" · "A · *" · :The · .a  *(init: ificant · uated · aturing · _detected · .Init)*
- `key R`: ses · soever ·  aforementioned · oretical ·  slightest · ater · ysi ·  outset  *(init: Active · jah ·  myself ·  Active · aby)*
- `key R_z`: Sq ·  outset ·  Invalidate · ysi ·  typeId · =df ·  OH ·  satisfying  *(init: Active ·  Active ·  werden · (active ·  jag)*
- `query S`:  vastly ·  wildly ·  eclectic ·  swirling ·  shimmer ·  sheer ·  rampant ·  abound  *(init:  cycling ·  chatter ·  serene ·  rhythms ·  palp)*
- `query S_z`:  frivol ·  voyeur ·  stif ·  eclectic ·  shimmer ·  sheer ·  swirling ·  zeit  *(init:  cycling ·  palp · hythm ·  melanch ·  rhythm)*
- `query R`:  a · erek · uku ·  genuinely ·  living · unden · worthy ·  Living  *(init: winter ·  further ·  research ·  subs ·  upcoming)*
- `query R_z`:  a ·  genuinely ·  catalyst ·  Claude · erek · NEY · 时 ·  conducting  *(init:  subs · winter ·  winter ·  warming ·  retirement)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  and open data, which brought value and purpose to⟪ the⟫ data—
-  its base. When all the other things are on⟪ the⟫ unthinkable side
-  to ensure an increase in value or economic efficiency for⟪ the⟫ company.
-  metro Boston and not in metro New York. For⟪ the⟫ vast majority
-  way that I think it should be shifted. At⟪ the⟫ end of
-  including US-China trade talks, tariffs and impact on⟪ the⟫ China.
- ', as I don't see how PHP fits into⟪ the⟫ equation.⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  ⟪Crow⟫dfunding  (0.91, h1)
- ogenesis in S. cerevisiae.⟦ e⟧  →  ⟪•⟫ E  (0.76, h1)
- 3):520. doi:10.⟦320⟧  →  ⟪⏎⏎⟫Volume  (0.85, h1)
-  the community.⏎⏎The American Heritage Dictionary of⟦ the⟧  →  ⟪Why⟫ “  (0.69, h0)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.95, h0)
- , OR⏎⏎Center for Problem-Orient⟦ed⟧  →  ⟪201⟫5  (0.84, h0)

#### L9 kv0 c6 (head h0) — work 0.025, rate 0.151 | cos(k, init)=0.31, cos(q, init)=0.53, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  instead ·  However ·  Just ·  Remember ·  actually ·  wasn · Just ·  remembers  *(init:  freaking ·  partnered ·  originates ·  insists ·  impactful)*
- `key S_z`: .Try · shown · While ·  While · Rather · Below ·  Remember ·  =================  *(init: \tpadding ·  partnered · Highlighted · Experts ·  Mentor)*
- `key R`: ori · eward · mit · rei · zte · ji · ,),\n ·  sort  *(init: fax · ché · emb · cut · xic)*
- `key R_z`: mit · ori · ORIZ · iral · SORT · ,),\n · ji ·  facial  *(init: fax · emb · !< · :& · xic)*
- `query S`:  hopefully ·  largely ·  elsewhere ·  openly ·  understandably ·  squarely ·  frankly ·  easily  *(init:  recently ·  overview ·  understandably ·  elsewhere ·  lately)*
- `query S_z`:  aside ·  respectfully ·  closely ·  anyway ·  Aside ·  realistically ·  embarked ·  well  *(init:  embarked ·  clipboard ·  remarked · ovich ·  well)*
- `query R`:  I ·  Provided ·  unless · their ·  They ·  If ·  Their ·  provided  *(init: \n\n · :\n\n ·  This · https ·  https)*
- `query R_z`:  If ·  I ·  Provided ·  But ·  They ·  However ·  unless · .  *(init:  This ·  When ·  These · This ·  If)*

**Top keys:**

-  probably choose not to participate in talks planned for September⟪.This⟫ is the
-  we dont do something about climate change or adapt,⟪ said⟫ Ana V
- ⏎⏎Chapter 5: My First Sortie⏎⏎⟪We⟫ are finally
-  with the poor should always be through private charity.⏎⏎⟪However⟫, consider
- . Set 10 new questions for your nominees.⏎⟪So⟫ here goes
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  probably ease the pain in more people with headaches.⏎⟪However⟫, some
- ! Go! Here We Go! Rock Lee⏎⏎⟪I⟫’ve reviewed

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  products including fruit, pork, and steel⟦ pipes⟧  →   participate in talks planned for September⟪.This⟫ is  (0.29, h1)
-  been dubbed “the natural Clomid,”⟦⏎⟧  →  ⟪S⟫oya  (0.43, h1)
-  apart from each other and from other flowers⟦.⏎⏎⟧  →  ⟪The⟫ Difference  (0.53, h1)
-  needed to maintain consistency across different data structures⟦.⏎⏎⟧  →   None⏎    • Labels:⏎⏎⏎⟪     ⟫ I  (0.33, h1)
- ery Cross Reviews⏎⏎  • Tatiana⟦⏎⟧  →  The Fiery Cross Reviews⏎⏎⟪ ⟫ •  (0.36, h1)
-  is the United States’ second largest service⟦ industry⟧  →   and host governments and communities.⟪1⟫ It  (0.70, h1)

### L9 kv1

#### L9 kv1 c63 (head h3) — work 0.046, rate 0.033 | cos(k, init)=0.11, cos(q, init)=0.11, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`: _im · _il · Lib · _ro · _instr · _Time ·  Nach · *w  *(init:  mostly ·  murky ·  oddly ·  amid ·  roam)*
- `key S_z`: itra · _im · _Int ·  lact ·  Nach · *w · _il ·  OSError  *(init:  damit ·  rum ·  refr ·  amid · near)*
- `key R`: , · \n · \r\n\t\t\r\n · \r\n\t\r\n · \n\t\t\n ·  herself · \r\n · kin  *(init: zt · imes ·  met ·  mt ·  ●)*
- `key R_z`: \r\n\t\r\n · \r\n\t\t\r\n · , · \n\t\t\n · .RadioButton · \n\t\n · ce · oints  *(init:  mt · zt · imes · airie ·  ●)*
- `query S`:  arguably ·  supposedly ·  ostensibly ·  largely ·  freaking ·  downright ·  presumably ·  vastly  *(init:  lingering ·  highlights ·  largely ·  weird ·  mostly)*
- `query S_z`:  ostensibly ·  arguably ·  presumably ·  supposedly ·  erroneous ·  preferably · /xhtml ·  downright  *(init:  deserved ·  simplicity ·  lingering ·  suspense ·  worries)*
- `query R`:  above · follow ·  [ · оя · ichten ·  ..."\n ·  worth ·  conduct  *(init:  — ·  on · , ·  where ·  during)*
- `query R_z`: follow ·  Oct ·  to ·  above · )'),\n · оя ·  conduct · provided  *(init:  — · , · — ·  on ·  where)*

**Top keys:**

-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  that the result accurately reflects your company’s worth.⏎⏎⟪The⟫ most suitable
-  are still vulnerable. There remains the difficulty in delivering⟪ the⟫ same level
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
- niacin) in the diet or poor absorption of⟪ the⟫ vitamin.
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-   • Show author(s) (2022).⟪ The⟫ Nuclear P

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 3):520. doi:10.⟦320⟧  →  ⟪⏎⏎⟫Volume  (0.93, h3)
- . 6 Schattner, A⟦ (⟧  →  ⟪Gain⟫ up  (0.84, h3)
-  luna⏎(Linnaeus,⟦ ⟧  →  ⟪Act⟫ias  (0.90, h3)
-  For Download⏎Last checked : 21⟦ Minutes⟧  →  ⟪Read⟫ The  (0.86, h3)
-  starting reference point for forecasting? http://⟦www⟧  →  ⟪Take⟫ the  (0.89, h3)
-  FRFI 211 Oct / Nov ⟦200⟧  →  ⟪Col⟫omb  (0.87, h3)

#### L9 kv1 c100 (head h3) — work 0.020, rate 0.024 | cos(k, init)=-0.17, cos(q, init)=0.23, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  nostalg · !!!! ·  videog ·  stupidity ·  councillor ·  Yug ·  aren ·  shr  *(init:  primarily ·  vital ·  fundamentally ·  foundational ·  utilize)*
- `key S_z`:  Alexand ·  shr ·  Yug ·  mann ·  vídeo ·  strm ·  ObjectId ·  foll  *(init:  vibr ·  Vibr · connect ·  vib · (torch)*
- `key R`:  respectively ·  the ·  themselves ·  any ·  each ·  all ·  another · uis  *(init: orde · itizer · yas · rometer ·  Cheat)*
- `key R_z`:  the ·  Frau · 串 ·  all ·  a ·  met ·  another ·  enough  *(init: contr ·  Cheat · itizer · Fuel · orde)*
- `query S`:  largely ·  understandably ·  vastly ·  arguably ·  desperately ·  hopefully ·  abound ·  supposedly  *(init:  today ·  mainly ·  solely ·  nowadays ·  anymore)*
- `query S_z`:  largely ·  subtly ·  understandably ·  seemingly ·  purposely ·  desperately ·  outright ·  undoubtedly  *(init: \x92 ·  reperc ·  Whatsapp · otent ·  midfield)*
- `query R`: ense ·  [...]\n\n ·  provided · IDADE ·  {{ · &nbsp · \u200c ·  among  *(init: ester ·  cro ·  Hector ·  feature ·  )*
- `query R_z`: \u200c · .k ·  scrambled ·  {{ · ense · \u200b ·  provided · &nbsp  *(init:  Hector ·  cro · (features ·  β · _alpha)*

**Top keys:**

-  tourism venues have a “similar season to tourism,”⟪5⟫ for several
-  issues regarding molecular profiling as an epidemiologic tool (⟪1⟫). First
-  for more than a couple of days at a time⟪.⏎⏎⟫On average
- , tulips, onions and the true lilies⟪.⏎⏎⏎⟫    Lily
-  a better lifetime chance of dying from accidental drowning (⟪1⟫ in 
- Filed under: Shiritsu Ebisu Chuugaku⟪ —⟫ solarblade
-  relationship between her son and the young woman from developing⟪.⏎⏎⏎⟫One of
-  Sortie⏎⏎We are finally doing something evil-like⟪.⏎⏎⏎⟫It is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-   • Visitor Address⏎    Thorm⟦ø⟧  →  ⟪•⟫ E  (0.86, h3)
-  in "Gabrielle."⏎(Ent⟦ertainment⟧  →  ⟪Review⟫:  (0.94, h3)
- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.94, h3)
-  Portland, OR⏎⏎Center for Problem-O⟦rient⟧  →  ⟪201⟫5  (0.83, h3)
- —March 2007⏎⏎⏎Escher⟦ich⟧  →  ⟪⏎⏎⟫Volume  (0.98, h3)
-  in negotiations at this stage and will probably⟦ choose⟧  →  ⟪﻿⟫Us  (0.82, h3)

#### L9 kv1 c16 (head h2) — work 0.019, rate 0.149 | cos(k, init)=0.33, cos(q, init)=0.64, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`:  We · We · you ·  we · 我们 ·  You · You ·  you  *(init: (I · —I ·  measurements · initial · (i)*
- `key S_z`:  Sie · etes · ilians · kees · itan ·  kita · yer ·  ye  *(init: —I · initial · (I · iom · (i)*
- `key R`: ’s · 's ·  who · —who · ’S ·  could · who · ´s  *(init:  personally ·  skipped · cus · blink · self)*
- `key R_z`:  have · ’s · 's · 는 · —who ·  için · bmp ·  inadvertently  *(init:  personally ·  skipped ·  personn · blink ·  skip)*
- `query S`:  YOU ·  We ·  we · —we ·  WE · .we · We ·  you  *(init:  I · I ·  YOU ·  you · >I)*
- `query S_z`: —we · .we ·  we ·  you ·  YOU ·  We ·  ios · _we  *(init:  I · I ·  you · —I · you)*
- `query R`:  own ·  personally · verse · /company ·  herself · cee ·  Company ·  corporation  *(init:  personally · rlen · <![ ·  lucky · ís)*
- `query R_z`:  own · \x19 ·  personally · verse · /company ·  Katz ·  Corp · `s  *(init:  personally · ís · rlen ·  Farrell · <![)*

**Top keys:**

-  to person and the difference in perspectives impact the way⟪ you⟫ see your
- . An improvement in defense would surely help lower the⟪ team⟫'s 
-  derail negotiations or affect post-transition plans.⏎⏎Even if⟪ you⟫’re giving
-  which would sell at premium prices. Unfortunately, Guill⟪ermo⟫’s exclusively
-  me by making that kind of face! 」⏎⏎⟪I⟫ ignore the
-  a lot and despite the song having some of the⟪ group⟫’s worst
-  on AC too.⏎⏎I realized that if ⟪I⟫ was wiring
-  was characterized by deep friendship and mutual respect. Both⟪ countries⟫ are vibrant

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Guillermo’s distributors. One of Guill⟦ermo⟧  →  ’s headquarters were located from Guill⟪ermo⟫.  (0.11, h2)
-  to your content.⏎⏎As a writer,⟦ you⟧  →   content.⏎⏎As a writer,⟪ you⟫ should  (0.13, h2)
-  and 6,500 soldiers. The⟦ US⟧  →   from 18 September, the⟪ US⟫ has  (0.23, h2)
-  in the game. Moving forward, the⟦ Dodgers⟧  →   and bullpen have struggled, the⟪ Dodgers⟫'  (0.15, h2)
-  are ridiculously easy to make. But,⟦ I⟧  →  .⏎In the cold months,⟪ I⟫ can  (0.15, h2)
-  my head did not bump into anything.⏎⟦I⟧  →   kind of face! 」⏎⏎⟪I⟫ ignore  (0.26, h2)

#### L9 kv1 c113 (head h2) — work 0.016, rate 0.173 | cos(k, init)=0.45, cos(q, init)=0.54, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`:  programmes ·  specifications · organisms ·  artworks ·  corporations ·  configs ·  corporation ·  telecommunications  *(init:  behaviours ·  functionality ·  qualities ·  behaviors ·  functionalities)*
- `key S_z`:  configs · DataService ·  servic · AuthService · \tproject · 项目 · -products ·  Projects  *(init:  behaviours ·  behaviors ·  options · -process ·  movements)*
- `key R`: (s · (es ·  of · -of · es · [s · stress · -turned  *(init: /method · course · /devices · icer · ą)*
- `key R_z`: (s ·  of · (es ·  that · -of · [s · stress · makers  *(init: /method · course · ą · gel ·  weather)*
- `query S`:  device ·  devices ·  programmes ·  Device ·  Devices ·  projects ·  programme ·  Program  *(init:  technique ·  tactics ·  techniques ·  procedures ·  methods)*
- `query S_z`:  device ·  devices · Devices ·  programmes ·  Device ·  vessels ·  Devices ·  DEVICE  *(init:  methods · 方式 ·  tactics ·  options ·  method)*
- `query R`:  like · /packages · sa ·  Like · lain · ifter · iece ·  nearest  *(init:  involving · /method · setting ·  involve · at)*
- `query R_z`:  like · sa · /packages ·  Like · /modules · Like · /layouts · 此  *(init:  involving · setting ·  involve · /method · at)*

**Top keys:**

-  to struggle to plug in a few important ⟪items⟫ like my
-  USA. This will allow you to remote into any⟪ machine⟫ just as
-  the namenode log. The namenode⟪ machine⟫ has 
-  for the US air force and army. South American⟪ states⟫ immediately called
- , Abusing and thinking about taking over the counter⟪ items⟫ to boost
- , if I want you to visit and read the⟪ post⟫, but
-  first double A-side, I was curious how this⟪ track⟫ would do
-  and eggnog. Without the egg, these⟪ drinks⟫ are a

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  want to remote into.⏎⏎An even less⟦ secure⟧  →   the network.⏎⏎A less secure⟪ option⟫ would  (0.87, h3)
-  power and water infrastructure projects I propose smaller⟦ projects⟧  →   construct large power and water infrastructure⟪ projects⟫ I  (0.37, h2)
-  plans to look over too. With these⟦ plans⟧  →   considering style, there are different⟪ plans⟫ to  (0.70, h2)
-  already been wishing for or perhaps an unw⟦elcome⟧  →   your Venus is really a welcome⟪ experience⟫ that  (0.86, h3)
-  the league will transform them into quasi-government⟦al⟧  →   when the actor is a private⟪ entity⟫.  (0.23, h3)
-  safely.⏎She crawled ahead, passing a⟦ room⟧  →  She crawled ahead, passing a⟪ room⟫ with  (0.87, h2)

### L9 kv2

#### L9 kv2 c65 (head h4) — work 0.362, rate 0.001 | cos(k, init)=0.28, cos(q, init)=0.58, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  Retorna · _spi · _instr · _friend · _Enable · _bt · oure · _ant  *(init: ’ll ·  Heal · ambient · 'll · dens)*
- `key S_z`: _spi ·  frais ·  Retorna ·  Trit ·  Aires · _friend · ukt ·  Milit  *(init:  inve · -wage · undle · dens ·  Heal)*
- `key R`: ki ·  off ·  she ·  her ·  he ·  bases · \n · ymoon  *(init: GLOBALS · bilt ·  clue · chrift · rou)*
- `key R_z`: ki ·  off · ircular ·  eccentric ·  ser ·  Juni ·  metam · ce  *(init: GLOBALS ·  clue · bilt ·  Axe ·  denial)*
- `query S`:  largely ·  vastly ·  abound ·  arguably ·  radically ·  squarely ·  murky ·  wildly  *(init:  abound ·  freaking ·  largely ·  badass ·  waving)*
- `query S_z`:  frivol ·  largely ·  abound ·  squarely ·  worldly ·  arguably ·  vastly ·  trickle  *(init:  expres ·  Andreas · illow ·  Pearce ·  booths)*
- `query R`:  that · , ·  and ·  at · acco ·  flex ·  research · ony  *(init: On · -on · yne ·  our ·  On)*
- `query R_z`:  that · , ·  at ·  and ·  flex · ony ·  providing ·  Ba  *(init: On · -on ·  SB · IV ·  On)*

**Top keys:**

-  more lax with their standards. Whatâ€™'⟪ great⟫ is that
- . doi:10.3201/eid130⟪3⟫.041
-  said Jefferson, “it expects what never was and⟪ never⟫ will be
-  test the efficacy of such vac- cines have⟪ how⟫ does binary
-  an "LAN IP Address" –  Matt Jun⟪ ⟫4 '
-  more centralized role. "The menu has defnit⟪ely⟫ gotten more
-  6. Vigorous activity, e.g.⟪ significant⟫ amounts of
- , and Ontario, told reporters, “We’re⟪ always⟫ looking for

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Furthermore, we focused on examining the vari⟦-⟧  →  ⟪Gain⟫ up  (0.97, h4)
-  Lee⏎⏎I’ve reviewed themes for N⟦AR⟧  →  ⟪K⟫ur  (0.95, h4)
-  planes to Eastern Europe and ships to the⟦ Black⟧  →  ⟪Canadian⟫ high  (0.88, h4)
-   • Visitor Address⏎    Thorm⟦ø⟧  →  ⟪•⟫ E  (0.98, h4)
-  about climate change or adapt, said Ana⟦ V⟧  →  ⟪New⟫ Research  (0.93, h4)
-  found in North America from east of the⟦ Great⟧  →  ⟪Act⟫ias  (0.93, h4)

#### L9 kv2 c24 (head h4) — work 0.076, rate 0.133 | cos(k, init)=-0.05, cos(q, init)=-0.00, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`:  abound ·  murky ·  onslaught ·  vastly · -esque ·  largely ·  supposedly ·  hopefully  *(init: ']},\n · '))\n\n\n · １０ · ']))\n\n · )]\r\n)*
- `key S_z`: thouse · -esque · -alone · iasco · -existent · -ish ·  midst ·  torso  *(init: Monkey · KHTML · ighbours · ucket · icken)*
- `key R`: aux · ään ·  which · tica ·  cont · /ex ·  deny ·  affair  *(init:  their ·  parler ·  they ·  rumored · \']",)*
- `key R_z`:  experts ·  deny ·  cont · ään · -controls ·  Vil · tica ·  ax  *(init:  parler ·  jag ·  rumored · PrimaryKey ·  faut)*
- `query S`:  purposely ·  freaking ·  oddly ·  oasis ·  feas ·  almost ·  kinda ·  geared  *(init:  databases ·  clustered · 服务器 ·  bigger ·  competitiveness)*
- `query S_z`:  facets ·  oasis ·  feas ·  stif ·  plains ·  Essence ·  geared ·  oi  *(init:  clustered · 服务器 · _customer · _registry ·  collegiate)*
- `query R`: \x92 ·  entirely ·  just ·  purely · , · 's · anders · ‘s  *(init:  growth · Their ·  comun · identity · illos)*
- `query R_z`:  purely ·  entirely ·  just · \x92 ·  completely · , · ,o ·  totally  *(init: Repositories ·  leadership · ouncill ·  leaders ·  Intelli)*

**Top keys:**

-  vintage-era hockey. What-the-#@!%⟪#⟫ is prime
- ode throughput impacted becuase of global FSNames⟪ystem⟫ lock⏎⏎⏎⏎
- , for next week's Ivan Hlinka tour⟪ney⟫. (
-  00⏎⏎The cost of 15 kgs⟪.⟫ of sugar
- Ice cream cone cupcakes were a huge hit!⏎⏎Had⟪ley⟫ had a
-  the screen.⏎⏎‘Combatant No. 596⟪03⟫, please
-  American states immediately called an emergency meeting of UNAS⟪UR⟫ to discuss
-  6 18 Next⏎"yep news⟪ tower⟫. but

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  share predicts higher levels of product innova⟦-⟧  →  ⟪Gain⟫ up  (0.92, h4)
-  recorded in elaborate detail in the kama⟦ sut⟧  →  ⟪Thursday⟫,  (0.91, h4)
-  have been rapidly declining. As good as⟦ Eth⟧  →   but few realize that Andre Eth⟪ier⟫'s  (0.96, h4)
- , the total elapsed time taken by FS⟦Names⟧  →  cuase of global FSNames⟪ystem⟫ lock  (0.90, h4)
-  do is just use the search engine of⟦ Pre⟧  →  ⟪Earn⟫ money  (0.89, h4)
- itian (as appropriate) before changing your⟦ diet⟧  →  ⟪Learn⟫ About  (0.88, h4)

#### L9 kv2 c4 (head h4) — work 0.013, rate 0.086 | cos(k, init)=0.25, cos(q, init)=0.03, cos(k, q)=-0.16

**Lens reads (trained; init in parentheses):**

- `key S`: )\n\n\n\n\n\n · """\r\n\r\n · """\n\n\n ·  .\n\n\n\n · ucas · ?\n\n\n\n\n\n · ')\n\n\n\n · .\n\n\n\n\n\n\n\n\n\n\n\n  *(init: ...">\n · %)\n\n · )'],\n · '))\n\n\n · ?>\n\n)*
- `key S_z`:  数 · _literals ·  compareTo · quences · idel · .Integer · ucas ·  Nach  *(init: herits · ."\' · ?)\n · oir · RECT)*
- `key R`: , · 's · ’s · ( · - · reich · -free · -A  *(init: undi ·  pounds ·  edits ·  Act ·  Rolls)*
- `key R_z`: , · - · -A ·  cabin · reich · —the · ( · -free  *(init:  pounds ·  edits · "/>\n\n ·  Act ·  editing)*
- `query S`:  freaking ·  primarily ·  hugely ·  very ·  totally ·  brilliant ·  pretty ·  radically  *(init:  Lose · tenant ·  purchase · 881 ·  Lancaster)*
- `query S_z`:  totally ·  Completely ·  Fucking ·  entire ·  soaking ·  freaking ·  pretty ·  fucking  *(init:  accession · .GetName ·  Lose · Neill · tenant)*
- `query R`:  `{ ·  [...]\n\n · sap · ...\n\n\n · ‑ ·  `< · itness ·  -\n\n  *(init:  deposits ·  Registrar ·  deposit ·  Datum · lei)*
- `query R_z`:  `{ · sap · ‑ ·  `< ·  [...]\n\n ·  atleast ·  /\n ·  `[  *(init:  DataFrame ·  deposits · Immediately ·  Registrar · _SER)*

**Top keys:**

-  account to Target account.⏎  5. Thunder⟪bird⟫ will handle
-  in the solution?⏎⏎⏎⏎⏎⏎⏎In a mixture of ⟪60⟫ litres,
-  is if you have a VPN set up to the⟪ remote⟫ office,
-  greater than that of their assets alone.⏎⏎A val⟪uator⟫ determines the
-  link it does not sound applicable at all. The⟪ market⟫ cares very
-  going to happen with astrology transits. If your⟪ life⟫ is not
- , and video SEO techniques aren't obvious to the⟪ average⟫ Joe uploading
-  even first base.⏎⏎That being said, James L⟪oney⟫ is a

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 1. If the ratio is to be⟦ ⟧  →   of milk and water is ⟪2⟫ :  (0.42, h4)
-  Needs⏎You are very active Higher You⟦ are⟧  →   Example Energy Needs⏎You are⟪ very⟫ active  (0.69, h4)
- ? Choose a Jupiter transit. Carry out⟦ the⟧  →   it look happy? Choose a⟪ Jupiter⟫ transit  (0.10, h4)
-  all mails to new server automatically(as its⟦ the⟧  →   to new server automatically(as its⟪ the⟫ default  (0.08, h4)
-  have been rapidly declining. As good as⟦ Eth⟧  →   but few realize that Andre Eth⟪ier⟫'s  (0.96, h4)
-  targeted as an easy mark.⏎  •⟦ The⟧  →   several scenarios:⏎⏎  • The⟪ tourist⟫ is  (0.82, h4)

#### L9 kv2 c126 (head h4) — work 0.013, rate 0.148 | cos(k, init)=0.30, cos(q, init)=0.63, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  PhD ·  Ivan ·  Kol ·  Viktor ·  Carlos · HM · HG · Carlos  *(init:  reprint · Ross · Grant ·  paypal · firefox)*
- `key S_z`: adar ·  Carlos ·  Wol ·  zlib · Carlos · mr ·  Ivan · Chris  *(init: Grant · firefox ·  paypal · paypal ·  reprint)*
- `key R`: ’s · ’S · 's · istan · duk · soft ·  Case · zw  *(init: zy · \\_ · \x06 · edith ·  Una)*
- `key R_z`:  Documentation · soft · reasonable · VL ·  Cassidy · UART · Docs ·  Neville  *(init: \x06 ·  Una · ita · Pink ·  Pink)*
- `query S`:  guardians ·  electroly ·  artist ·  guardian ·  clar ·  artists ·  organizers ·  creative  *(init:  Angel · Angel ·  lawyer ·  angel · Or)*
- `query S_z`:  electroly ·  méd · /gui ·  cairo ·  clar ·  guardians ·  coronary · .controls  *(init:  Angel · Angel · vor ·  angel ·  gir)*
- `query R`: те · ичес ·  tensions ·  Steele · acb ·  myself ·  yourselves ·  their  *(init:  somebody · teen ·  oneself ·  the · Vectorizer)*
- `query R_z`: acb · ( · ичес · 055 · 035 ·  stumbling ·  Steele ·  Berg  *(init: Vectorizer ·  the ·  stumbling · pragma ·  those)*

**Top keys:**

- 26 (2004)⏎⏎by Ronald W. Gl⟪ensor⟫ & Kenneth
-  reactions⏎⏎comments (7)⏎⏎  • Hiya⟪ Claire⟫, I
- !%# is primeau, colton or⟪r⟫, ex
-  of highly similar but nonidentical clones.⏎⏎G⟪upt⟫a et
-  about their practices and story and got to talk to⟪ John⟫, who
-  second base, and is a downgrade defensively from Orlando⟪ Hudson⟫, who
-  Birthday!⏎⏎On April 1st, little Miss⟪ Gr⟫acen turned
-  and it's nowhere near as pithy as⟪ Todd⟫'s,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  residential center run by a progressive social worker⟦ named⟧  →  ⟪Review⟫:  (0.19, h5)
-  [Tulsa, Okla.-⟦based⟧  →  ⟪What⟫ Are  (0.16, h5)
- Solar-Powered Tiny House⏎⏎Photo courtesy⟦ of⟧  →   of my points below courtesy of⟪ Ben⟫ Root  (0.33, h4)
-  partially successful claim by Madden's original creator⟦,⟧  →  ⟪The⟫ Biggest  (0.23, h5)
-  worst offseason decisions, especially when a guy⟦ like⟧  →   a backup for injury-prone⟪ Fur⟫cal  (0.14, h5)
- 't even recognize anyone's names. Apart⟦ from⟧  →  ⟪Sunday⟫,  (0.13, h5)

### L9 kv3

#### L9 kv3 c74 (head h7) — work 0.021, rate 0.089 | cos(k, init)=0.10, cos(q, init)=0.15, cos(k, q)=-0.12

**Lens reads (trained; init in parentheses):**

- `key S`: The · >The · ()))\n\n · .The · '))\n\n · ])\r\n\r\n ·  The ·  the  *(init:  astounding ·  Congratulations ·  arrivals ·  Interestingly ·  correctly)*
- `key S_z`: tbody · .BACK · import · Fe · /The · -the · \tdef · >The  *(init: ipment ·  Congratulations ·  succesfully ·  arrivals ·  arrested)*
- `key R`: ses ·  slightest · oretical · irit · soever · ir ·  foregoing · ki  *(init:  given ·  captive · ithmetic · given · itus)*
- `key R_z`:  freaking · chr ·  Himal · vel · irit · '=> · -) · Clone  *(init:  captive · _named · ithmetic ·  given · given)*
- `query S`:  eclectic ·  freaking ·  vastly ·  hugely ·  glamorous ·  wildly ·  looming ·  purposely  *(init:  loaded ·  transport ·  fleet ·  carrier ·  airports)*
- `query S_z`:  eclectic ·  langue ·  helicopt ·  worldly ·  spraw · -Benz ·  Zika ·  splice  *(init:  airports · /port · -port ·  carrier ·  loaded)*
- `query R`:  movements ·  co ·  either · accom ·  over · mina · asant ·  Over  *(init:  navigation ·  kidnapping · orts · boats ·  kidnapped)*
- `query R_z`:  automatically · IV ·  Zh · _live ·  co · /w · STR · accom  *(init:  navigation ·  provisioning ·  kidnapping ·  maneuvers · boats)*

**Top keys:**

-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  for vets, and put it right in front of⟪ the⟫ users."⏎⏎
-  to ensure an increase in value or economic efficiency for⟪ the⟫ company.
-  way that I think it should be shifted. At⟪ the⟫ end of
-  or determine whether a buyer’s offer is reasonable.⏎⏎⟪The⟫ process can
-  power and water infrastructure projects I propose smaller projects on⟪ the⟫ village and
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to a Server there in order to create⟦/change⟧  →  ⟪Take⟫ the  (0.96, h7)
-  a security flaw in Facebook’s “View⟦ As⟧  →  ⟪Cy⟫ber  (0.81, h7)
- ด are a sudden surprise to find out⟦ you⟧  →  ⟪Have⟫ you  (0.90, h7)
-  convulsions, irritability, difficulty⟦ in⟧  →  ⟪Thursday⟫,  (0.80, h7)
-  spinal cord and controls survival functions, such⟦ as⟧  →  ⟪Brain⟫ Injury  (0.57, h7)
-  shouldn't take you long: Skylanders⟦:⟧  →  ⟪The⟫ Biggest  (0.71, h7)

#### L9 kv3 c92 (head h7) — work 0.018, rate 0.149 | cos(k, init)=0.33, cos(q, init)=0.74, cos(k, q)=+0.44

**Lens reads (trained; init in parentheses):**

- `key S`:  🙂\n\n · }\n\n\n\n ·  :)\n\n · "}\n\n ·  😉\n\n · .]\n\n · "/>\n\n · \u200b\n\n  *(init: STIT · ullo · éné · agini · Ein)*
- `key S_z`: Blog · edio · aways ·  UPDATED · bg · oval ·  Wiki · /blog  *(init: ++++++++++++++++ · echo · 邮箱 · Ein · Spe)*
- `key R`:  commenter ·  blog ·  moot · lain ·  recap ·  Patreon ·  Editors ·  tent  *(init:  here ·  HERE ·  below ·  herein · yk)*
- `key R_z`:  blog ·  speculation ·  commenter ·  Patreon ·  moot ·  wiki ·  Editors ·  préc  *(init:  here ·  HERE ·  below ·  herein ·  aqui)*
- `query S`:  blog · !\n\n\n · \n\n\n\n\n\n\n\n ·  Cow · }\n\n\n\n · )\n\n\n\n\n · \n\n\n\n\n · })\r\n\r\n  *(init:  Blog ·  blog ·  posts · ###\n\n ·  post)*
- `query S_z`: .getElementById ·  LOD · beh · bg · ellt ·  Cow · Alternatively ·  Rising  *(init:  artikel ·  posts · OUNCE · oday · posts)*
- `query R`:  commenter ·  coment ·  blog ·  Blog · forums ·  Writers ·  Komment ·  summit  *(init:  blog ·  Writers ·  Blog ·  bookmark · Anal)*
- `query R_z`:  Blog ·  blog ·  coment ·  commenter ·  Writers · forums ·  Patreon ·  Blogs  *(init:  blog ·  Writers · Anal ·  Blog ·  Anal)*

**Top keys:**

-  through all the nitty gritty, I want to⟪ talk⟫ about some
-  investment dollars were flowing.⏎⏎Here's part of that⟪ discussion⟫:⏎⏎Q
-  Pfeiffer’s text are sections added by the⟪ editor⟫ to define
-  and for biomedical applications.⏎⏎In the News⟪⏎⏎⟫How a
-  to which I actually want to post a response.⟪ So⟫ you get
- FRFI 211 October / November 2009⟪⏎⏎⟫Expelled
-  house owners want to build solar-powered tiny houses,⟪ I⟫ feel it
- hi, the patron saint of misogynists⏎⏎This⟪ article⟫, written

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  at what frequency.⏎⏎share¦improve⟦ this⟧  →   12:14⏎⏎1⟪ Answer⟫   (0.22, h6)
- ¦improve this answer⏎I up⟦v⟧  →  prove this answer⏎I up⟪v⟫oted  (0.26, h7)
-  the context of a short (ish)⟦ blog⟧  →   Groovies⏎⏎⏎⏎In my last⟪ blog⟫ post  (0.35, h7)
-  investment dollars were flowing.⏎⏎Here's part⟦ of⟧  →   thought the investment dollars were flowing⟪.⏎⏎⟫Here  (0.16, h6)
- Academic article⏎  • Show author⟦(s⟧  →  alization⏎⏎Academic article⟪⏎⟫   (0.21, h7)
-  took clomid :) good luck x⏎⏎⟦ ⟧  →  ?⏎no reactions⏎⏎comments (⟪7⟫)⏎⏎  (0.19, h6)

#### L9 kv3 c20 (head h7) — work 0.017, rate 0.177 | cos(k, init)=0.43, cos(q, init)=0.49, cos(k, q)=-0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  obesity ·  corruption ·  sculptures ·  corporations ·  desserts ·  educate · Education ·  vaccination  *(init:  Transportation ·  optical · )'],\n · Widget ·  Image)*
- `key S_z`:  obesity ·  desserts ·  Tobias ·  eros ·  Merch ·  gard ·  astrology ·  Sculpt  *(init: /dom · peaker · spinner · Spinner · OND)*
- `key R`: -related ·  and · /pol · /sc · -building · /dr · /fire · craft  *(init: -related · related ·  related · mers ·  Industry)*
- `key R_z`: -making · -building · /pol · /sc · /fire · -related · /cop · /dr  *(init: -related · related ·  related · Industry ·  Industry)*
- `query S`:  largely ·  vastly ·  dismal ·  Thursday ·  Friday ·  disastrous ·  downright ·  friday  *(init:  largely ·  vastly ·  freaking ·  primarily ·  wholly)*
- `query S_z`:  friday · _refer ·  Homepage · /xhtml ·  terminating ·  Friday ·  conceal · Saturday  *(init:  disastrous ·  rather · -good ·  Adj · iever)*
- `query R`: arte ·  finance ·  physically ·  sext · bu ·  harbour · ADS ·  physical  *(init: essions ·  growth ·  physical ·  services ·  entre)*
- `query R_z`: arte · bu ·  harbour ·  sext · ADS ·  physically ·  rd ·  Woo  *(init: essions · Hey · SEP · 业 ·  Services)*

**Top keys:**

-  worth?⏎⏎Five things business owners need to know about⟪ valuation⟫⏎⏎Read
- ⏎⏎As 2018 draws to a close,⟪ cybersecurity⟫ breaches continued
-  push their brand "Tru Society" and their⟪ clothing⟫ line "
-  a tendency to be more prone to develop tension-type⟪ headaches⟫ more easily
-  doesn't quite fit with the PHP part as migrating⟪ emails⟫ from one
-  is the train wreck that happens when everyone starts to⟪ sing⟫. But
-  Haag and Sons⏎⏎Making a living off of⟪ fishing⟫ seems to
-  two of the more advanced metrics used for analyzing field⟪ing⟫. Conversely

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  find as the main source of our country⟦’s⟧  →   ocean and its ecology. As⟪ fish⟫ farming  (0.26, h7)
- . Google controls more than 77%⟦ of⟧  →   browsing of users by the main⟪ search⟫ engines  (0.23, h7)
-  through a few years after high school where⟦ I⟧  →  . When did your loved for⟪ reading⟫ begin  (0.48, h7)
-  tendency to be more prone to develop tension⟦-type⟧  →   and exercise may help to prevent⟪ headaches⟫.⏎  (0.69, h6)
-  hormone) Which are both necessary to release⟦ Healthy⟧  →   cycle the more chance of multiple⟪ eggs⟫ but  (0.29, h7)
-  uncritical recipient of orders.”⏎⏎Today the⟦ art⟧  →   discusses the role and use of⟪ propaganda⟫.  (0.23, h7)

#### L9 kv3 c94 (head h7) — work 0.015, rate 0.171 | cos(k, init)=0.36, cos(q, init)=0.48, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  Colombia ·  Bulgaria ·  Colombian ·  Croatia ·  Birmingham ·  Yugoslavia ·  Japan ·  Tamil  *(init:  countries · Canada ·  California · California · -country)*
- `key S_z`:  Yugoslavia ·  Croatia ·  Bulgaria ·  Egypt ·  Colombia · Canada ·  Birmingham ·  Cambodia  *(init: Canada · -country ·  Belg ·  Peru · flag)*
- `key R`: -based ·  and · -like · -related · -only · -dominated · mart · ’s  *(init: wide ·  countryside · istan · -China ·  continents)*
- `key R_z`: -based · -dependent · -only · -like · -dominated ·  and · mart · -compatible  *(init:  countryside ·  continents ·  Country · Country ·  countries)*
- `query S`:  Headquarters ·  chunks ·  powerhouse ·  touchdowns ·  prowess · .framework ·  stance ·  propel  *(init:  countries · Countries ·  Geographic ·  continents ·  Europe)*
- `query S_z`: _deps · .framework ·  touchdowns · -wise ·  spokes · venient ·  euch ·  scept  *(init:  Geographic · Countries · nation ·  sailed ·  countries)*
- `query R`:  provinc · avs · osa ·  europe ·  WEST ·  English ·  Asian · ecs  *(init:  nation ·  countries ·  continent ·  country ·  overseas)*
- `query R_z`:  WEST ·  Hindus ·  provinc · .azure ·  whe ·  Indian ·  europe · Europe  *(init:  countries ·  country ·  overseas ·  continent ·  cities)*

**Top keys:**

-  primarily in budding ye⟪ast⟫ and 
-  do know how to connect remotely to another Server running⟪ Windows⟫ Server 
- organised its military infrastructure in South America so that⟪ Colombia⟫ becomes the
-  Soya Isoflavones are derived from so⟪ya⟫ beans.
-  come to talk about the passive generation of income through⟪ cryptocurrencies⟫, and
-  each section of the article. I definitely do think⟪ solar⟫ energy and
- The Martell TV application is in development for both⟪ iOS⟫ and Android
- ?⏎⏎A: No one would argue anyplace in⟪ Texas⟫ is popular

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  TV application is in development for both iOS⟦ and⟧  →   application is in development for both⟪ iOS⟫ and  (0.74, h7)
-  drawing 57.2 million visitors to⟦ the⟧  →  .1 It is the United⟪ States⟫’  (0.28, h7)
-  to extend it to other cities and towns⟦ in⟧  →  With the enthusiastic support of the⟪ Saskatchewan⟫ government  (0.45, h6)
- 1,200 people a day are moving⟦ to⟧  →   one would argue anyplace in⟪ Texas⟫ is  (0.49, h7)
-  of being wrong, since hockey is played⟦ on⟧  →   stop using that phrase "Canadian⟪ soil⟫"  (0.50, h7)
-  is required for nuclear pore complex biogenesis⟦ in⟧  →   budding ye⟪ast⟫ and  (0.41, h7)

### L9 kv4

#### L9 kv4 c75 (head h8) — work 0.059, rate 0.082 | cos(k, init)=0.12, cos(q, init)=0.18, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  aforementioned ·  considering ·  mentioned ·  sometimes ·  mentioning ·  showcasing ·  considered · Considering  *(init: _STORAGE ·  collaborators ·  surveillance ·  Collaboration · Repositories)*
- `key S_z`:  classname · ominated · inded · TypeName · etween · ivated · ented · .DoesNotExist  *(init: _STORAGE · arrison · -community · /community · /group)*
- `key R`:  very ·  other · nier ·  fellow ·  convers · antino ·  great ·  fine  *(init:  Bearing · urge · sek · Tube · }}"\n)*
- `key R_z`:  very · nier ·  war ·  narrow ·  other ·  fine · :hidden ·  convers  *(init: _SHARE ·  summar ·  helicopter · Tube · roles)*
- `query S`:  vastly ·  largely ·  abound ·  murky ·  soon ·  chron ·  wholly ·  caveat  *(init:  sole ·  autonomous ·  logistical ·  forearm ·  squads)*
- `query S_z`:  moot ·  chron ·  scant ·  quat ·  Sevent ·  thwart ·  contends ·  shortly  *(init:  forearm · yscale · alars · sole · \tgroup)*
- `query R`:  feelings ·  someone ·  international · ik · (ab ·  a · ADE · iks  *(init:  depend ·  dependent · -dependent · istically ·  loyalty)*
- `query R_z`:  feelings · (ab · ik · ADE ·  international ·  a · 559 ·  Sup  *(init:  depend · -dependent ·  dependent ·  subs ·  depends)*

**Top keys:**

-  defensive right fielders in the game. Moving forward⟪,⟫ the Dodgers
-  the furniture market. The third potential solution was discovered⟪ through⟫ communication with
-  to connect on LinkedIn because I don't know them⟪,⟫ but many
- ization of such volume through blockchain technology.⏎⏎To see⟪,⟫ no matter
-  monitor to measure medical health before beginning any other program⟪,⟫ the last
-  something other than tension-type headaches is suspected. Compared⟪ to⟫ migraine (
-  possible astrophysical reality.⏎Despite its invisible interior⟪,⟫ the presence
-  sine qua non for attaining peace in the region⟪,⟫ the United

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 5 Portland, OR⏎⏎Center for Problem⟦-O⟧  →  ⟪201⟫5  (0.96, h9)
- -Timing at Evil Organization⏎Author /⟦ Cher⟧  →  ⟪Chapter⟫   (0.95, h9)
-  Professor, updated September 29, ⟦201⟧  →  ⟪Communication⟫ and  (0.93, h9)
-  free 531 530 PART IV H⟦IG⟧  →  ⟪Gain⟫ up  (0.87, h9)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.92, h8)
- artmentalization⏎⏎Academic article⏎⟦ ⟧  →  ⟪•⟫ E  (0.75, h9)

#### L9 kv4 c58 (head h8) — work 0.045, rate 0.062 | cos(k, init)=-0.10, cos(q, init)=0.74, cos(k, q)=+0.19

**Lens reads (trained; init in parentheses):**

- `key S`:  The · The · \tThe ·  the · >The · -The · .The · :The  *(init: ,F · ,D · aban · "], · ],\n)*
- `key S_z`: _literals · ithe · tbody · _im · \tThe ·  The · =utf ·  thé  *(init: oly · olls ·  (), · ,D · ,)*
- `key R`:  likes · oretical ·  following · oret ·  entirety · oph ·  closest ·  fastest  *(init: sis · ikal ·  May · ctor · ums)*
- `key R_z`:  likes ·  closely ·  coming ·  larger · ologically · ocracy ·  fact ·  freaking  *(init: sis · istical · Collect ·  May · (sig)*
- `query S`:  angst ·  freaking ·  rampant ·  vastly ·  largely ·  impass ·  eclectic ·  frankly  *(init:  exacerbated ·  vastly ·  perv ·  grotes ·  radically)*
- `query S_z`:  angst ·  impass ·  spraw ·  renegot ·  trabal · inherits ·  frivol ·  incest  *(init:  intertw ·  immac ·  perv ·  bureaucr · _rgba)*
- `query R`:  and ·  pro · , ·  purely ·  at ·  only ·  kap ·  punct  *(init:  and ·  [ ·  research · , ·  nap)*
- `query R_z`:  purely ·  and ·  at · , ·  res ·  pro · Cap · -pro  *(init:  and ·  nap ·  [ · , ·  point)*

**Top keys:**

-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat
-  spot a LinkedIn spammer is seeing people who advertise⟪ the⟫ number of
-  during ovulation.⏎    FSH is released at⟪ the⟫ start of
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  to a villain. She creates the central conflict in⟪ the⟫ film when
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are
-  power and water infrastructure projects I propose smaller projects on⟪ the⟫ village and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , when he ordered tariffs on.A trade⟦ war⟧  →  ⟪﻿⟫Us  (0.29, h8)
-  Men trope that it rolls out every time⟦ it⟧  →  ⟪Wednesday⟫,  (0.42, h8)
-  I definitely do think solar energy and tiny⟦ houses⟧  →  ⟪Note⟫ from  (0.83, h8)
-  at Evil Organization⏎Author / Cherub⟦im⟧  →  ⟪Chapter⟫   (0.91, h8)
- 2015 Portland, OR⏎⏎Center for⟦ Problem⟧  →  ⟪201⟫5  (0.80, h9)
- ⏎  • Visitor Address⏎    Th⟦orm⟧  →  ⟪•⟫ E  (0.89, h9)

#### L9 kv4 c62 (head h9) — work 0.038, rate 0.189 | cos(k, init)=0.18, cos(q, init)=0.43, cos(k, q)=-0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  Busty ·  Walmart ·  jihadists ·  Bbw ·  glide ·  jihad ·  Fetish ·  shimmer  *(init: UNC · ...\n\n\n\n\n\n · Ek · ophil · ='+)*
- `key S_z`:  Glover ·  Heater ·  Suffolk ·  rval ·  bst ·  stutter ·  Bbw ·  Loft  *(init:  HS ·  epub · ophil · EIF · Dropdown)*
- `key R`: -like · /T · -equ · /L · /G ·  or · ph · /C  *(init: plain · agnet · OC · Assembler · Cover)*
- `key R_z`: -equ · /T · -like · /t · -project · /r · /m · -ex  *(init: .Element · agnet · plain · Cover · Assembler)*
- `query S`:  glorious ·  overwhelmingly ·  mainly ·  fearless ·  entirely ·  largely ·  wholly ·  lifestyle  *(init:  dangerous ·  protecting ·  powerful ·  freaking ·  protection)*
- `query S_z`:  effortless ·  awaiting ·  fearless ·  Healing ·  heel ·  humble ·  glorious ·  entirely  *(init: .profile ·  protecting ·  caching ·  hedge ·  Between)*
- `query R`:  yours ·  ours · ARD · ariat · abe · ECT ·  bara ·  theirs  *(init: artin ·  core · Init · uil · …))*
- `query R_z`: ARD · ECT · Infos ·  DROP ·  Perkins ·  bara ·  wag ·  mz  *(init: Init ·  Revel · .SC ·  core · artin)*

**Top keys:**

-  suicide by some grotesque means (true to his⟪ Jain⟫ philosophy of
- , but it's like one big, ongoing Out⟪lander⟫ movie or
-  people, or the time be brought women to the⟪ Clippers⟫' players
-  man that laces up those skates with that⟪ Leaf⟫ Logo enc
-  popular (and insightful) work, A Brave New⟪ World⟫, titled
-  to help them get back on their feet from the⟪ earthquake⟫ and chol
-  pulsed-field gel electrophoresis (PF⟪GE⟫) analysis
-  on your internet browser to use the DI calculator.⏎⏎⟪kJ⟫ per day

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- and insightful) work, A Brave New⟦ World⟧  →  ) work, A Brave New⟪ World⟫,  (0.89, h9)
-  production of FSH (Follic⟦le⟧  →   then kick starts production of F⟪SH⟫ (  (0.84, h9)
-  similar but nonidentical clones.⏎⏎G⟦upt⟧  →  520.⏎⏎To the Editor:⟪ Gupta⟫ et  (0.59, h9)
-  called into the army by the Governor and⟦ Roger⟧  →   like one big, ongoing Out⟪lander⟫ movie  (0.25, h9)
-  have motives... Angels, Demons,⟦ Hy⟧  →  ⟪Hell⟫'s  (0.53, h9)
- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.95, h9)

#### L9 kv4 c88 (head h8) — work 0.021, rate 0.178 | cos(k, init)=0.26, cos(q, init)=0.51, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`:  propaganda ·  supernatural ·  mastur ·  watchdog ·  controversial ·  Theme · Trump ·  martyr  *(init: JAVA · _assignment · .userid · _answer · .USER)*
- `key S_z`: {{{ ·  {{{ · 备注 ·  mastur · :hover ·  targ ·  timeStamp ·  Theme  *(init: _IDENTIFIER · /widgets · JAVA · Unavailable ·  akan)*
- `key R`: oph · -type ·  and ·  while ·  COPYRIGHT · esses · assin · /conf  *(init: essian ·  Sele · raf · ErrorException · ropol)*
- `key R_z`:  COPYRIGHT ·  Bless · oph ·  Kimber · Upper ·  Slayer ·  upper ·  poo  *(init:  Sele ·  må ·  DX · essian · ESS)*
- `query S`:  yesterday ·  stupid ·  anymore ·  basically ·  weird ·  somewhat ·  interesting ·  Interestingly  *(init:  weird ·  implied ·  Obama ·  HARD ·  dude)*
- `query S_z`:  Similarly ·  teh · Towards ·  Interestingly · upid ·  yesterday ·  Thus ·  stupid  *(init:  implied · Obama ·  HARD · (bar ·  LETTER)*
- `query R`:  specific · -specific ·  sucker ·  trial ·  very · trial ·  cycle ·  environment  *(init:  oral · wy ·  relationship · edi ·  Bis)*
- `query R_z`:  specific · -specific ·  very ·  VERY ·  sucker ·  extremely · trial ·  specially  *(init: wy ·  oral ·  Bis ·  relationship ·  paper)*

**Top keys:**

-  on full display the flaws and the replicas. The⟪ media⟫ itself is
-  make our application data-mine Youtube to create a⟪ Veterans⟫ channel that
-  a woman had anointed Jesus with some extremely expensive⟪ perfume⟫ as a
-  of LinkedIn. The easiest way to spot a LinkedIn⟪ spam⟫mer is
-  accepted⏎⏎Your best option would be set up a⟪ VPN⟫ back to
-  trying to capture? If you look to trade market⟪ cycles⟫ then you
-  stressed or anxious. So, if you have a⟪ tension⟫-type headache
-  powered by solar or wind. A one-meter-square⟪ solar⟫ panel could

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  less secure option would be to just set⟦ up⟧  →   option would be set up a⟪ VPN⟫ back  (0.79, h8)
-  Leaf organization, so they just puppet what⟦ the⟧  →   flaws and the replicas. The⟪ media⟫ itself  (0.40, h8)
-  data are you trying to analyze? Tick⟦,⟧  →   are you trying to analyze?⟪ Tick⟫,  (0.80, h8)
- Prince to Cap Haitian and building another⟦ major⟧  →   undertaken such as a building a⟪ rail⟫ line  (0.56, h8)
-  Specifically how propaganda is the central means by⟦ which⟧  →   discusses the role and use of⟪ propaganda⟫.  (0.49, h8)
-  she pulls Martin out of the choir and⟦ the⟧  →   she pulls Martin out of the⟪ choir⟫ and  (0.80, h8)

### L9 kv5

#### L9 kv5 c106 (head h10) — work 0.081, rate 0.023 | cos(k, init)=-0.05, cos(q, init)=-0.05, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`: STIT · )'],\n · /'. · ."""\n · !')\n\n · __)\n\n\n · 556 · "}\n\n  *(init:  understandably ·  officially ·  vastly ·  largely ·  mostly)*
- `key S_z`: ATAB · ้อ ·  func · gren · func ·  nn · .Split · .arr  *(init:  externally ·  personn ·  almost ·  amongst ·  toujours)*
- `key R`:  the · riot · cha ·  any · chet · -the ·  this · cid  *(init: inte · uve · inic · soles · Contents)*
- `key R_z`:  the ·  progressive · cid · -the ·  this · cha · riot ·  Proposition  *(init: inte · ortal · issenschaft · inic · -General)*
- `query S`:  freaking ·  abound ·  hopefully ·  understandably ·  whim ·  vastly ·  squarely ·  arguably  *(init:  largely ·  greatly ·  understandably ·  heavily ·  vastly)*
- `query S_z`:  spraw ·  whim ·  paperback ·  whims ·  oasis ·  thwart ·  hoops ·  bumper  *(init:  clich ·  frivol ·  kinds ·  later ·  reperc)*
- `query R`:  at ·  both ·  on · aggio ·  [ ·  a ·  using ·  the  *(init: oron · ?\n\n\n\n · YW ·  conven · awa)*
- `query R_z`:  at · 593 ·  Florida ·  on ·  both ·  Str ·  a ·  w  *(init: oron · .Windows · YW · awa ·  conven)*

**Top keys:**

-  far more lax with their standards. Whatâ€™⟪'⟫ great is
-  and put it right in front of the users."⏎⏎⟪Mart⟫ell Brothers
-  php statdard IMAP library.⏎⏎  ⟪1⟫. Write
-  for more than a couple of days at a time⟪.⏎⏎⟫On average
-  to do, and no harmful changes is determined.⟪ g⟫yno
-  what frequency.⏎⏎share¦improve this answer⏎⟪Back⟫testing and
-  struggle to find jobs and some may even become unemployed⟪.F⟫armers
- ?⏎⏎Ice cream cone cupcakes were a huge hit!⏎⏎⟪Had⟫ley had

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  luna⏎(Linnaeus,⟦ ⟧  →  ⟪Act⟫ias  (0.95, h10)
-  person- al and social consequences. CHAPTER⟦ ⟧  →  ⟪Gain⟫ up  (0.97, h10)
-  " -- 2 Thessalonians⟦ ⟧  →  ⟪Thursday⟫,  (0.95, h10)
- The Fiery Cross Reviews⏎⏎  •⟦ Tat⟧  →  ⟪Read⟫ The  (0.90, h10)
- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.98, h10)
- . Sophie (Mélissa Dés⟦orm⟧  →  ⟪Review⟫:  (0.92, h10)

#### L9 kv5 c22 (head h10) — work 0.036, rate 0.085 | cos(k, init)=0.28, cos(q, init)=-0.18, cos(k, q)=-0.07

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe ·  The ·  the · \tThe · The · :The · -The · nThe  *(init:  understandably ·  desperately ·  thankfully ·  specifically ·  traditionally)*
- `key S_z`: \tthe ·  \u200b\u200b · \tThe · -The · nThe ·  The · :The ·  nella  *(init: September ·  struggling ·  Kickstarter ·  successor ·  September)*
- `key R`:  slightest · oretical ·  following ·  outset ·  foregoing · erot · jk ·  ')'  *(init: ざ · \xa0 · .arg · rant · azed)*
- `key R_z`:  outset ·  ')' ·  BEN · jk ·  beans · ('/') · AttributeName ·  tanto  *(init: .arg ·  tilted · ざ ·  Evans · -formed)*
- `query S`:  freaking ·  arguably ·  largely ·  supposedly ·  abound ·  notoriously ·  tourist ·  understandably  *(init:  funding ·  leveraging ·  advocacy · Scaling ·  advocating)*
- `query S_z`:  \u200b\u200b ·  нуж ·  oportun ·  famously ·  langue ·  notoriously ·  helicopt ·  unten  *(init:  Schultz ·  SOS · Scaling · unding · .Support)*
- `query R`:  overseas · ERM ·  conducting ·  living ·  Spot · made ·  spin · asha  *(init: ieu · иг · oodle · oin · irit)*
- `query R_z`:  conducting · ERM ·  overseas · /w ·  spin · made ·  {{ ·  conduct  *(init: иг · ieu · oin · irit · oodle)*

**Top keys:**

-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  have not come across a song that IS tied to⟪ the⟫ series and
-  or determine whether a buyer’s offer is reasonable.⏎⏎⟪The⟫ process can
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  is part of the Liliaceae family.⟪ The⟫ orchid
- ” to make up for in leg height.⏎⏎In⟪ the⟫ desk and
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  that Jesus would be returning in the next⟦ few⟧  →  ⟪Thursday⟫,  (0.85, h10)
-  study and a climate change and health scientist⟦at⟧  →  ⟪New⟫ Research  (0.90, h10)
-  changed dramati- cally over the⟦ past⟧  →  ⟪Restaurant⟫ Development  (0.80, h10)
-  read?⏎I'll never read the Lord⟦ of⟧  →  ⟪This⟫ blog  (0.89, h10)
-  new-builds--will occur in the⟦ coming⟧  →  ⟪What⟫ Are  (0.90, h10)
-  luna⏎(Linnaeus,⟦ ⟧  →  ⟪Act⟫ias  (0.95, h10)

#### L9 kv5 c66 (head h10) — work 0.022, rate 0.161 | cos(k, init)=0.26, cos(q, init)=0.59, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  Aussie · Mex ·  Jew ·  shark ·  Brit ·  Lyme ·  Shark ·  Aster  *(init: California · (ErrorMessage ·  )),\n ·  Californ ·  india)*
- `key S_z`:  Pak ·  NZ ·  shark ·  IMM ·  aust ·  OWN ·  Jew ·  HOR  *(init:  Californ ·  canada · FAIL ·  Zealand ·  Auss)*
- `key R`:  ¦\\ · ’s · 's · ryn · ]{ · CLA ·  flap ·  parl  *(init: istan ·  continents · -China ·  continent ·  mainland)*
- `key R_z`: ]{ ·  ¦\\ ·  flap ·  tal · (cols · Kit · CLA · (lon  *(init:  continents · istan ·  continent · -China ·  mainland)*
- `query S`:  freaking ·  rampant ·  elsewhere ·  heavily ·  hates ·  grocery ·  vastly ·  mostly  *(init:  mainland ·  mainstream · usiness ·  cities ·  freaking)*
- `query S_z`:  hectic ·  reperc ·  hates · -mouth ·  mainland ·  everywhere ·  grocery ·  somewhere  *(init: usiness ·  mainland · odafone ·  Guinness ·  Billion)*
- `query R`:  overseas ·  Africa ·  globally ·  Canada ·  India ·  Africans ·  Britain ·  Brit  *(init: 中国 ·  America ·  Canada ·  India ·  worldwide)*
- `query R_z`:  Africa ·  Canada ·  Africans ·  globally ·  India ·  Brit ·  Britain ·  overseas  *(init: 中国 ·  Canada ·  America ·  Australia ·  Britain)*

**Top keys:**

-  to health, however, can cause serious complexes in⟪ males⟫.⏎⏎de
-  to heat, and how these mortality rates vary across⟪ countries⟫.⏎⏎Studies
-  headaches.⏎It usually occurs on both sides of your⟪ head⟫, and
-  from bases in the two countries.⏎⏎Venezuel⟪an⟫ President Chavez
- ?⏎⏎A: No one would argue anyplace in⟪ Texas⟫ is popular
-  posterior parietal cortex.⏎⏎Preclinical studies in⟪ animal⟫ models involving
-  comfy clothes and getting outdoors more.⏎⏎Here are my⟪ Mumbai⟫ Winter favourites
-  that Gandhi's legacy is responsible for misogynism in⟪ India⟫ is pre

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  ‘responsibility’ for the Caribbean,⟦ Central⟧  →  ised its military infrastructure in South⟪ America⟫ so  (0.22, h10)
-  out of Norway was interested in distribution in⟦ North⟧  →  ermo Furniture Store Concepts Paper Son⟪ora⟫,  (0.35, h10)
-  overly huge breasts are often not harmful to⟦ health⟧  →  plasia of the breasts in⟪ men⟫.  (0.55, h10)
- --1,200 people a day are⟦ moving⟧  →   one would argue anyplace in⟪ Texas⟫ is  (0.66, h10)
-  throughout the world but infrequent in the⟦ U⟧  →   world but infrequent in the⟪ U⟫.S  (0.73, h11)
- .⏎⏎I know those of you living in⟦ North⟧  →  :00 AM⏎⏎Winter in⟪ Mumbai⟫ is  (0.60, h10)

#### L9 kv5 c77 (head h10) — work 0.022, rate 0.151 | cos(k, init)=0.19, cos(q, init)=0.26, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  showcasing ·  highlighting ·  illustrating ·  showcases ·  showcased ·  featuring ·  highlight ·  underscores  *(init:  angst ·  outrageous ·  hilarious ·  commentary ·  emerges)*
- `key S_z`:  underscores ·  underscore · Wrapped ·  hearts ·  zeigt ·  showcasing ·  highlighting ·  backdrop  *(init:  monsters ·  hilarious ·  volcan ·  comedic ·  commentary)*
- `key R`:  oblivious · ense · !\n\n · ohan · :o · —one · enas · bre  *(init:  rud ·  Lorem · iterals ·  halluc · layer)*
- `key R_z`:  oblivious · :o · ense ·  kart · !\n\n · yx · enas · ست  *(init:  halluc · iterals ·  rud · Mock ·  Lorem)*
- `query S`:  caveat ·  workaround ·  thankfully ·  squarely ·  understandably ·  folks ·  thereafter ·  spirit  *(init:  applause ·  paintings ·  inhibition ·  omp ·  critiques)*
- `query S_z`: _through ·  spirit · -bodied ·  workaround ·  caveat ·  excursion ·  meanwhile · Meanwhile  *(init:  omp ·  applause ·  FFT ·  punto · figcaption)*
- `query R`:  example ·  Example ·  ours ·  old · #\n\n · example ·  ## · _example  *(init: faction · leaning ·  centr ·  NPCs · -Bar)*
- `query R_z`: #\n\n ·  example ·  ############ · imps ·  ## ·  Example · Old ·  old  *(init: faction · leaning ·  NPCs ·  centr ·  characters)*

**Top keys:**

- AdditionalBlock is blocked on the global FSNamesystem⟪ lock⟫ for all
-  have not come across a song that IS tied to⟪ the⟫ series and
-  with point-source spread when genetic drift exists within the⟪ reservoir⟫, leading
-  see the difference between these two concepts. In this⟪ analogy⟫, activity
-  combatants are standing in a row in front of⟪ him⟫.⏎I
-  the place of clean air. The house was on⟪ fire⟫!⏎Rec
-  a new Imap account, and name it Source⟪.⟫ [make
-  HE ROCKS DA SOCKS!!!⏎⏎But i watched⟪ elimination⟫ episode of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- AdditionalBlock() does not need to hold⟦ the⟧  →   on the global FSNamesystem⟪ lock⟫ for  (0.38, h11)
-  must weigh and balance the transits to⟦ your⟧  →   the Uranus transit for your⟪ Venus⟫ is  (0.33, h11)
- ch is complete, create a new account⟦ for⟧  →  map account, and name it⟪ Source⟫.  (0.64, h11)
- - ables described above in the Area⟦ arrangement⟧  →  les described above in the Area⟪ arrangement⟫.  (0.62, h11)
-  unclear, nor do we know how representative⟦ this⟧  →   However, whether the subclusters⟪ shown⟫ by  (0.15, h11)
-  maybe he just didn't ENJOY⟦ it⟧  →       enjoyed LET when he was⟪ five⟫.  (0.80, h10)

### L9 kv6

#### L9 kv6 c14 (head h13) — work 0.297, rate 0.008 | cos(k, init)=0.04, cos(q, init)=0.16, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`: STIT ·  Retorna · Attrib · ени · _friend · _routes · _instr · １０  *(init:  continually ·  thankfully ·  primarily ·  hopefully ·  recently)*
- `key S_z`: Attrib ·  Kamp · _Int ·  Freund · _friend ·  Aires ·  Retorna ·  Milit  *(init:  likewise ·  previously · 我们 ·  periodically ·  continually)*
- `key R`:  off · -off ·  she · \r\n ·  bases ·  leaves · bid ·  he  *(init: %.\n\n · ".\n\n · ().\n · "." · mour)*
- `key R_z`:  off · -off · chr ·  bases ·  leaves ·  ser ·  uit · &S  *(init: ".\n\n · %.\n\n · ").\n\n · .\n\n ·  García)*
- `query S`:  abound ·  largely ·  freaking ·  vastly ·  ostensibly ·  arguably ·  supposedly ·  understandably  *(init:  isActive ·  behaving ·  Dominion ·  startTime ·  consc)*
- `query S_z`:  abound ·  ostensibly ·  frivol ·  enormously ·  decidedly ·  sincer ·  supposedly ·  Ironically  *(init:  isActive ·  consc · .epoch ·  gameOver ·  Dominion)*
- `query R`:  dec ·  home ·  only ·  living ·  and · fully ·  over ·  band  *(init: Pen · (an · ital · ita · ".")*
- `query R_z`:  dec ·  only ·  automatically ·  and ·  dav ·  acc · fully ·  at  *(init: (an · Pen · fu · uous · Aware)*

**Top keys:**

-  packets of salt, each weighing 900 grams is⟪ Rs⟫. 
- 13 at 12:42⏎never heard of⟪ the⟫ term "
-  because you have hundreds of email accounts and going with⟪ the⟫ above mentioned
-  using Youtube as their primary platform. More information about⟪ the⟫ company can
-  inhibit your authentic self is going to be disrupted under⟪ the⟫ Uranus
-  primates and rabbits have suggested the feasibility of an⟪ Binary⟫ trading brokers
-  more lax with their standards. Whatâ€™'⟪ great⟫ is that
-  Ramirez's fielding issues, but few realize that⟪ Andre⟫ Ethier

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  planes to Eastern Europe and ships to the⟦ Black⟧  →  ⟪Canadian⟫ high  (0.93, h13)
- ." Trump's foreign policy, if there⟦ is⟧  →  ⟪﻿⟫Us  (0.95, h13)
-  community.⏎⏎The American Heritage Dictionary of the⟦ English⟧  →  ⟪Why⟫ “  (0.98, h13)
-  Without limitation, no warranty is given as⟦ to⟧  →  ⟪Learn⟫ About  (0.94, h13)
-  of this year was Faking Normal by⟦ Courtney⟧  →  ⟪This⟫ blog  (0.96, h13)
-  hour, totally wearing them out. Think⟦ rope⟧  →  ⟪Wednesday⟫,  (0.96, h13)

#### L9 kv6 c71 (head h13) — work 0.056, rate 0.080 | cos(k, init)=-0.24, cos(q, init)=0.32, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  fortunately ·  thankfully ·  understandably ·  reside ·  luckily ·  yeah ·  ubiquitous  *(init: ())),\n ·  }},\n · __))\n · ).\n\n\n\n ·  })),\n)*
- `key S_z`:  successors ·  reside ·  obsess ·  abide ·  residents ·  bliss ·  comrades ·  resides  *(init:  ""\r\n ·  Fasc · -------------</ · ())),\n ·  }},\n)*
- `key R`: , · &nbsp · '', · .locals · &quot · \xa0 · enses · inqu  *(init: kest ·  bun · borough ·  again ·  banda)*
- `key R_z`: , · &nbsp · '', · .locals · enses · /ml ·  cls · br  *(init:  bun ·  banda ·  effectively ·  living ·  again)*
- `query S`:  hopefully ·  supposedly ·  abound ·  squarely ·  anymore ·  largely ·  sadly ·  solely  *(init:  recently ·  hopefully ·  today ·  lately ·  yesterday)*
- `query S_z`:  anymore ·  supposedly ·  hopefully ·  blindly ·  squarely ·  solely ·  busy ·  preferably  *(init:  Fasc · igsaw ·  Realt ·  congrat ·  Chall)*
- `query R`:  learned · oma · LET · Tot · &# ·  recursively · ее · :<  *(init: pez ·  fiss · ampo · bole · opard)*
- `query R_z`: Tot · oma · &# ·  learned · \u200c · LET ·  recursively · FormField  *(init:  fiss · pez · _scalar · bole · AYER)*

**Top keys:**

- ⏎Site Menu ▼⏎⏎Crimes Against Tour⟪ists⟫⏎⏎Guide
- iki Volume 1⏎⏎Part-Timing at Evil⟪ Organization⟫⏎Author
-  to participate in talks planned for September.This is the⟪ start⟫ of the
-  military is partnering with Regina’s Public and Catholic school⟪ boards⟫ to provide
-  global militarization / FRFI 211 Oct /⟪ Nov⟫ 200
- ⏎only $10⏎Minimum option price⏎⏎How⟪ does⟫ binary options
- ry in "Gabrielle."⏎(Entertainment⟪ One⟫)⏎⏎There
-  both concepts, but a place like Chuck E.⟪ Cheese⟫'s is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- -1269⏎⏎DFS Scalability:⟦ nam⟧  →  ⟪Uploaded⟫ image  (0.98, h13)
-  2 0 1 4⟦ Each⟧  →  ⟪Restaurant⟫ Development  (0.84, h13)
-  to do for her birthday. Our house⟦ is⟧  →  ⟪Wednesday⟫,  (0.93, h13)
- !' and then it happened". ⏎⏎⟦Two⟧  →  ⟪"This⟫ all  (0.88, h13)
-  forced into overhyping him.⏎⏎(S⟦er⟧  →  ⟪Wednesday⟫,  (0.93, h13)
-  search engine of Presearch.⏎⏎But first⟦,⟧  →  ⟪Earn⟫ money  (0.83, h13)

#### L9 kv6 c56 (head h12) — work 0.047, rate 0.127 | cos(k, init)=0.21, cos(q, init)=0.30, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`:  🙂\n\n ·  😉\n\n · .It ·  stupidity · .They · Anyway ·  Anyway · Yeah  *(init: ël · lec · *l · whether · ín)*
- `key S_z`: ismo ·  itr · ität · /misc · \tvar ·  ini ·  Funny ·  FIXME  *(init: ； · ‐ · ‑ · \t        · \t )*
- `key R`:  The · iera · com ·  wasn ·  the · chie · nant · ى  *(init: quel · #$ ·  Cod · (code · Card)*
- `key R_z`: iera ·  The · com ·  Half ·  wasn · tier · ential ·  the  *(init:  Cod · Card · (code ·  Gö · quel)*
- `query S`:  Foley ·  Nigeria ·  DNA ·  WE ·  novelty ·  we ·  somewhat ·  selfie  *(init:  elsewhere ·  strangely ·  understandably ·  largely ·  abound)*
- `query S_z`:  Foley ·  się ·  Nigeria ·  sire ·  muito ·  inse ·  bile ·  TI  *(init:  tomorrow ·  roommate ·  wohl ·  predecessor ·  ancora)*
- `query R`: : · .: · tron · :- · :** · ",- · , ·  ,,  *(init: , · \n · \n\n ·  ( ·  ([)*
- `query R_z`: : · .: · :- · tron · ",- · :** ·  just · ,  *(init: , ·  ( · \n ·  ([ · \n\n)*

**Top keys:**

-  meals. The size and number, as well as⟪,⟫ symptoms of
-  far more lax with their standards. Whatâ€™⟪'⟫ great is
- -square solar panel could provide enough direct current (DC⟪),⟫ stored in
-  moths will lay more eggs in a favorable climate⟪.⏎⏎⏎⟫Each inst
- -viral drugs⏎Platelets deficient in MAO⟪ (⟫monoamine
- . S. delegation to the discussions, slated for⟪.Ch⟫ina immediately
- pees)?⏎⏎⏎⏎⏎⏎A shopkeeper purchased 415 kg⟪.⟫ of price
- ary eyed and reminiscent, I burrp, I⟪ mean⟫ thank you

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  70,177-189 7⟦ Pl⟧  →   in the Area arrangement. Br⟪ь⟫kers  (0.80, h12)
-  know about valuation⏎⏎Read time: ⟦3⟧  →  ⟪⏎⏎⟫Support  (0.96, h12)
- ⏎You are very active Higher You are⟦ inactive⟧  →   Needs⏎You are very active⟪ Higher⟫ You  (0.90, h12)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.97, h12)
-  12:14⏎⏎1 Answer ⟦1⟧  →  12:14⏎⏎1 Answer⟪ ⟫1  (0.37, h12)
- epidoptera⏎Family: Saturn⟦i⟧  →  ⟪Act⟫ias  (0.90, h12)

#### L9 kv6 c5 (head h12) — work 0.016, rate 0.155 | cos(k, init)=0.10, cos(q, init)=0.31, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`:  thus ·  seeming ·  therefore ·  moreover ·  seems ·  existed ·  Such ·  abound  *(init:  Andr ·  Arn · —or · .Av ·  Rpc)*
- `key S_z`:  Such · such · (which · Such ·  wells ·  seeming · which ·  latter  *(init:  Andr ·  Rpc · Rgb · "On · .res)*
- `key R`:  relics · ;y · uggy ·  relic ·  cus · upro · onia · eus  *(init: also ·  also · ctype · elib · they)*
- `key R_z`:  relics ·  cus ·  Turkey ·  "~ ·  Bullet · ;y · upro ·  relic  *(init: also ·  also · [" · ctype · \tdist)*
- `query S`:  surrounding ·  abound ·  brings ·  amidst ·  nearing ·  whereabouts ·  bringing ·  surrounds  *(init: .And · ;. ·  Am · Am ·  wasn)*
- `query S_z`:  confines ·  bordered ·  brings ·  surrounds · sofar ·  lest · depending ·  ought  *(init:  Pdf · ;. ·  Ud · .And ·  。)*
- `query R`: fully · ering ·  an · ered · \n · \xa0 · ively ·  aside  *(init:  also ·  however ·  furthermore ·  moreover ·  thus)*
- `query R_z`: fully ·  an · ering · ered · \n ·  aside · ively ·  a  *(init:  also ·  however ·  furthermore ·  indeed ·  thus)*

**Top keys:**

-  if you have a tension-type headache. But note⟪:⟫ you should
-  Tourists⏎⏎This guide addresses tourist crime, beginning⟪ by⟫ describing the
-  meals. The size and number, as well as⟪,⟫ symptoms of
-  alarming new research published in Nature Climate Change. Its⟪ a⟫ sobering
-  the morning but the side affects can be horrible where⟪ as⟫ if you
-  but the application also integrates with a website that serves⟪ to⟫ replace Youtube
- ⏎⏎Physiologic gynecomastia occurs⟪:⟫ in neon
-  skin, or peeling soaked wet textile items off⟪ said⟫ skin.⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to make a cheap political point. Below⟦ represent⟧  →   a cheap political point. Below⟪ represent⟫ some  (0.47, h12)
-  eggs but they won't be so mature⟦ where⟧  →   side affects can be horrible where⟪ as⟫ if  (0.43, h12)
-  toward dementia and paralysis.⏎⏎Pellagra⟦:⟧  →  Dementia paralytica:⟪ This⟫ is  (0.73, h12)
-  above mentioned method is not practical, then⟦ follow⟧  →   Thunderbird and you can follow⟪ same⟫ process  (0.42, h12)
-  where Huxley discusses the role and⟦ use⟧  →   Huxley discusses the role⟪ and⟫ use  (0.59, h12)
- s away from the atypical idol sound⟦ for⟧  →   A-side after becoming major for⟪ sure⟫.⏎⏎  (0.53, h12)

### L9 kv7

#### L9 kv7 c51 (head h14) — work 0.022, rate 0.185 | cos(k, init)=0.46, cos(q, init)=0.61, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`: Political ·  Chess ·  Pasta ·  garment ·  insect · political · Weapon ·  Tobacco  *(init: rotation ·  cycling ·  fought · signal ·  fundamental)*
- `key S_z`:  Chess ·  insect · Political · Chess ·  insects · .symbol · semblies · Keyboard  *(init: rotation · signal · sing ·  forks ·  Organ)*
- `key R`:  and · -related · -based · mens · folk · craft · /pol · /r  *(init: urface · mers ·  feud · ograms · aine)*
- `key R_z`: -related · -based ·  and · mens · /r · /t · folk · craft  *(init: urface ·  hobby ·  enthusiasts ·  feud ·  ener)*
- `query S`:  Mostly ·  downright ·  suspense ·  debate ·  planted ·  desperately ·  dismal ·  lacking  *(init:  rampant ·  intensely ·  desperately ·  cleanly ·  supposedly)*
- `query S_z`:  suspense ·  relegated ·  planted ·  Thema · issued · =date ·  dismal ·  missing  *(init:  hect · \x92 · \\Field ·  hous ·  midfield)*
- `query R`: offer ·  sext · issued ·  operative · kaar ·  fasc ·  hold · .issue  *(init:  fr · phys · ETO · BA · AX)*
- `query R_z`:  BR · offer ·  sext · issued ·  CR · 6 ·  operative ·  Rif  *(init:  fd ·  fr · AF · avage · BA)*

**Top keys:**

-  is to Hilary Duff.⏎⏎The Calgary Kingston⟪ hockey⟫ phenom
-  to build a team that is meant for vintage-era⟪ hockey⟫. What
-  push their brand "Tru Society" and their⟪ clothing⟫ line "
-  by home gardeners for their elegant, showy⟪ flowers⟫. Both
-  Guillermo has been producing high quality products, mainly⟪ chairs⟫ and tables
-  each section of the article. I definitely do think⟪ solar⟫ energy and
-  are happening or being done.⏎⏎⏎If we equate⟪ teaching⟫ and learning
- . When Uranus strikes you know it! In⟪ astrology⟫ Uranus

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  haunts each man that laces up⟦ those⟧  →   turns into a real ugly-looking⟪ hockey⟫ player  (0.32, h14)
-  in turn generated practical arrangements in both military⟦ and⟧  →   turn generated practical arrangements in both⟪ military⟫ and  (0.65, h15)
-  They have about thirty 50-foot hook⟦-and⟧  →   have about thirty 50-foot⟪ hook⟫-and  (0.48, h14)
- ulsa, Okla.-based]⟦ Qu⟧  →   News spent some time with c⟪-store⟫ development  (0.16, h14)
- : Insecta⏎Order: L⟦ep⟧  →  secta⏎Order: L⟪ep⟫id  (0.49, h14)
-  of the business has. Sports, shooters⟦,⟧  →   the business has. Sports,⟪ shooters⟫,  (0.34, h15)

#### L9 kv7 c44 (head h15) — work 0.018, rate 0.137 | cos(k, init)=0.41, cos(q, init)=0.86, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  the ·  The ·  an · The ·  a · \tThe ·  A ·  An  *(init: The · )]\n\n ·  the · '))\n\n · .”\n\n\n\n)*
- `key S_z`: が ·  M ·  An ·  A · tbody ·  S · An ·  TE  *(init:  the · the · The ·  The · \tThe)*
- `key R`:  host · langs · phans · rend ·  worn · od ·  usual ·  shortest  *(init: oret ·  following · assy · cept · oretical)*
- `key R_z`:  freaking · =admin · ixer · ANG · ük ·  SAF · .Optional · cid  *(init: oret ·  perfectly · assy ·  following · ARK)*
- `query S`:  blatantly ·  shimmer ·  swirling ·  squarely ·  rampant ·  cleanly ·  abound ·  solidarity  *(init:  cleanly ·  blatantly ·  shimmer ·  swirling ·  squarely)*
- `query S_z`:  intertw ·  tantal ·  Sevent ·  solidarity ·  adamant ·  decad ·  shimmer ·  thwart  *(init:  intertw ·  Velvet ·  blanc ·  bgcolor ·  candid)*
- `query R`:   ·  [ ·  N ·  t · , ·  homes ·  Zh ·  wid  *(init:  its ·  homes ·  N ·  § ·  `)*
- `query R_z`:  t ·  N · , ·  Zh ·   ·  ( ·  '\\ ·  [  *(init:  N ·  ` ·  § ·  almost ·  its)*

**Top keys:**

-  nits to pick:⏎⏎  1. For⟪ the⟫ love of
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
- ist'. Besides what does it matter to you?"⏎⟪The⟫ man chuckled
-  have not come across a song that IS tied to⟪ the⟫ series and
-  metro Boston and not in metro New York. For⟪ the⟫ vast majority
-  what else is happening within your astrological chart.⟪ The⟫ emotional response
-  Leaf Logo encrusted across his sternum.⟪ The⟫ microscopic media

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  email address has changed to⏎⏎Thanks lo⟦vel⟧  →  ⟪This⟫ blog  (0.85, h15)
-  area of psychopathology research. The⟦ ante⟧  →  ⟪Gain⟫ up  (0.51, h15)
-  You can go back historically when [T⟦ul⟧  →   can go back historically when [⟪T⟫ul  (0.40, h15)
- als. Lily flowers typically have six st⟦am⟧  →  ⟪The⟫ Difference  (0.59, h15)
- ia coli Cluster Evaluation⏎⏎Cite This⟦ Article⟧  →  ⟪⏎⏎⟫Volume  (0.79, h15)
-  12/26/2012 --⟦ Mart⟧  →  ⟪Crow⟫dfunding  (0.75, h15)

#### L9 kv7 c61 (head h14) — work 0.018, rate 0.174 | cos(k, init)=0.23, cos(q, init)=0.44, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  collagen ·  jihad ·  Tamil · Titan · Polygon ·  Sharks ·  Viking · Hugh  *(init: ’ét · ナ · usk ·  ав · Last)*
- `key S_z`: Hugh · agner ·  jihad ·  ballo · Eigen ·  Sharks ·  collagen ·  Wagner  *(init: ナ · ’ét · ου · qml ·  unsur)*
- `key R`: /St · /L ·  (/ · /P ·  (\\ · ® ·  themselves ·  aka  *(init: ‘s · ’s ·  moder · '</ · stab)*
- `key R_z`: /St · /L ·  (/ · ® · /P · ità · Elite · -required  *(init: ‘s · ’s ·  Moor ·  moder ·  Bahrain)*
- `query S`:  intensely ·  famously ·  extensively ·  mainstream ·  illegally ·  celebrity · .bootstrapcdn ·  hotel  *(init: {' · ()))\n\n · ={" · ={' · Fa)*
- `query S_z`:  unpaid · .bootstrapcdn · -party ·  hotel ·  hotels ·  famously ·  ego ·  underwater  *(init: armed ·  ع · {' · 934 ·  fa)*
- `query R`: ana · ANA · /body · ulist ·  Baron · ETO · uin · -health  *(init: olation ·  bist · uko · thinkable · {{{)*
- `query R_z`: ANA · ana · /body ·  bson ·  Baron ·  abb · BV · ulist  *(init:  bist · Ext ·  backward · Thr · olation)*

**Top keys:**

-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  define and explain each disorder.)⏎⏎The term "sch⟪izophren⟫ia"
-  is inherently unpredictable?⏎⏎Often times a transit of Uran⟪us⟫ will take
-  flowers.⏎⏎    Family and Genus⏎⏎    Orch⟪ids⟫ may be
-  and then in forums.⏎⏎I suppose the claim that⟪ Gandhi⟫'s legacy
-  that IS tied to the series and is about Rock⟪ Lee⟫ (who
-  sustained effortlessly for hours on end.[1] Sam⟪atha⟫ is a
- ia breast growth⏎⏎Physiologic gynecom⟪ast⟫ia occurs

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Soya Isoflavones are derived⟦ from⟧  →   to boost fertility.⏎⏎    So⟪ya⟫ Iso  (0.19, h14)
-  to mourn Donald Sterling's departure from the⟦ NBA⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.65, h14)
-  shouldn't take you long: Skylanders⟦:⟧  →  't take you long: Sky⟪landers⟫:  (0.88, h14)
-  I know. Everyone is living together at⟦ Fraser⟧  →   like one big, ongoing Out⟪lander⟫ movie  (0.42, h14)
- , Phalaenopsis, or moth⟦ orch⟧  →  aceae family. The orch⟪id⟫ plant  (0.22, h14)
-  for stability.⏎⏎Being aware of what planet⟦ Uran⟧  →   Uranus transit. When Uran⟪us⟫ strikes  (0.17, h14)

#### L9 kv7 c18 (head h14) — work 0.017, rate 0.153 | cos(k, init)=0.24, cos(q, init)=0.60, cos(k, q)=+0.60

**Lens reads (trained; init in parentheses):**

- `key S`:  !\n\n · .]\n\n · }\n\n\n\n · ,…\n\n · "}\n\n · /\n\n\n\n · \n\n\n\n\n · })\r\n\r\n  *(init: review ·  delic · .assertAlmostEqual · _ADC ·  QUEUE)*
- `key S_z`: notated · .Diff · .mid · TEE · Browse · udit · _stmt · .libs  *(init:  delic · review · preview · .invoke ·  griev)*
- `key R`:  clarified ·  Patreon · itters ·  🙂 ·  hopefully ·  methodology ·  clar ·  yourselves  *(init: illard · elas · andle ·  topic ·  topics)*
- `key R_z`:  clarified ·  🙂 ·  Patreon · itters · serter ·  methodology ·  gem ·  cave  *(init:  topics ·  topic · _spacing · flare ·  salle)*
- `query S`: ))))\n\n · \u200b\n\n · !\n\n\n · )))\n\n · })\r\n\r\n · ！\n\n · ...)\n\n · .”\n\n\n\n  *(init:  []\n\n · })\r\n\r\n · >>\n\n · ?!\n\n · ;\r\n\r\n)*
- `query S_z`: ...)\n\n · \u200b\n\n · Remarks · staticmethod ·  Fellowship · Contrib · BITS · Lastly  *(init:  []\n\n · iffs ·  []\n ·  []\r\n\r\n · CDATA)*
- `query R`:  clar ·  clarified ·  webinar · unpack ·  Forum ·  Patreon ·  meetup ·  ARTICLE  *(init:  elabor ·  readers ·  blog ·  discussion ·  Tumblr)*
- `query R_z`:  clarified ·  Patreon ·  ARTICLE ·  clar ·  Forum ·  webinar · unpack ·  Essays  *(init:  elabor ·  discussion ·  readers · caffe ·  blog)*

**Top keys:**

- feiffer’s text are sections added by the editor⟪ to⟫ define and
-  to address the problem and to evaluate responses. The⟪ guide⟫ addresses tourist
-  the awesome Home Power magazine. You'll see Ben⟪'s⟫ responses 
-  want to post a response. So you get both⟪.⟫ Lucky you
-  consultant Jim Fisher of IMST Corp., Houston,⟪ to⟫ see where
-  go through all the nitty gritty, I want⟪ to⟫ talk about
-  this answer⏎I upvoted this answer,⟪ but⟫ agree don
-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  investment dollars were flowing.⏎⏎Here's part⟦ of⟧  →   IMST Corp., Houston,⟪ to⟫ see  (0.17, h14)
-  at what frequency.⏎⏎share¦improve⟦ this⟧  →   12:14⏎⏎1⟪ Answer⟫   (0.31, h14)
- -powered tiny houses, I feel it's⟦ important⟧  →  't let this article discourage you⟪!⏎⏎⟫So  (0.08, h14)
-  the context of a short (ish)⟦ blog⟧  →   of a short (ish)⟪ blog⟫ post  (0.43, h14)
-  in two parts. In a later post⟦ we⟧  →   two parts. In a later⟪ post⟫ we  (0.41, h14)
- ⏎I upvoted this answer,⟦ but⟧  →   this answer⏎I upv⟪oted⟫ this  (0.16, h15)

### L14 kv0

#### L14 kv0 c30 (head h1) — work 0.033, rate 0.121 | cos(k, init)=0.31, cos(q, init)=0.74, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`: “. ·  -. · “, · +_ ·  :-) · ##\n · +. · !.  *(init: 890 · ."""\n · 89 · 880 · """\n)*
- `key S_z`:  -. · upd · +_ · __[" · .signals · {}_ · “, · =_("  *(init: otten · 890 · gens · crets · 130)*
- `key R`: \x08 ·  &# · \text · `` · Â · î ·  Figure · /or  *(init: s ·  itself · aurant · eller ·  certain)*
- `key R_z`: \x08 ·  Particularly ·  especially ·  Especially · +offset · \text · Â ·  Figure  *(init: 6 · ueue · URN · eller · solution)*
- `query S`:  freaking ·  abound ·  vastly ·  rampant ·  arguably ·  largely ·  looming ·  squarely  *(init:  freaking ·  vastly ·  looming ·  rampant ·  abound)*
- `query S_z`:  outpost ·  onward ·  blindly ·  propre ·  misogyn ·  frivol ·  stagnant ·  PvP  *(init:  filthy ·  PACK ·  ripple ·  makeshift ·  outbreak)*
- `query R`: Rated ·  scient ·  Williamson · PG ·  bureaucracy · alis · Notify ·  argparse  *(init:  bil ·  carn ·  Cruc ·  inf ·  (...)*
- `query R_z`: Rated ·  scient ·  Williamson · PG ·  bureaucracy · alis ·  unfamiliar · Notify  *(init:  bil ·  carn ·  (... ·  inf ·  endpoint)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
- 1 4 5 6 18 Next⟪⏎⟫"y

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-   • Show author(s) (202⟦2⟧  →   and control of proteostasis⟪⏎⏎⟫Each  (0.09, h1)
-  Peacock, Esq. on April⟦ ⟧  →  , Esq. on April⟪ ⟫29  (0.39, h0)
-  epidemiologically meaningful than the original cluster remains⟦ unclear⟧  →  3—March 2007⟪⏎⏎⏎⟫Es  (0.09, h1)
-  sun sets behind a smokestack in Kansas⟦ City⟧  →   a smokestack in Kansas City⟪.⏎⏎⟫The  (0.34, h1)
-  Immunol Immunopathol 70,⟦177⟧  →  . CHAPTER 20 EMOTION⟪ ⟫529  (0.17, h1)
- isu Chuugaku — solarblade @⟦ ⟧  →  ai January 19, ⟪201⟫3  (0.29, h0)

#### L14 kv0 c37 (head h0) — work 0.030, rate 0.162 | cos(k, init)=0.49, cos(q, init)=0.79, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  unconventional ·  unrealistic ·  longstanding ·  invalidated ·  comprehensive ·  complexities ·  establishes ·  knowledgeable  *(init:  unconventional · British ·  British ·  reasonable · reasonable)*
- `key S_z`: _UNSUPPORTED ·  dissatisfaction · UNUSED ·  Mutual · .Unsupported ·  uncertainties ·  unrealistic · unexpected  *(init:  unconventional · ouncy · reasonable · historic ·  unreasonable)*
- `key R`: ized · -looking · -minded · mente · ness · ities · /non · 性  *(init: -looking · ness ·  enough · /un ·  yet)*
- `key R_z`: ized · -looking · -minded · mente · 性 · IZED · ities · istically  *(init: -looking · /un · ness · NESS ·  enough)*
- `query S`:  basically ·  somehow ·  abound ·  looming ·  huge ·  thereafter ·  whatsoever ·  freaking  *(init:  …. ·  becomes ·  becoming ·  being ·  became)*
- `query S_z`:  becomes ·  are ·  sebuah ·  that ·  became ·  uncomment · です ·  tersebut  *(init:  avec ·  BE ·  eine ·  be · .mode)*
- `query R`:  discrete ·  commercially ·  normal ·  successful ·  soluble ·  Successful ·  selective · atically  *(init:  clinically ·  qualitative ·  socially ·  dimensional ·  qual)*
- `query R_z`:  discrete ·  commercially ·  normal ·  successful ·  soluble ·  Successful · usty ·  selective  *(init:  clinically ·  dimensional ·  socially ·  normal ·  realistic)*

**Top keys:**

-  You'll need to convert your energy to use⟪ regular⟫ appliances⏎⏎
- .⏎I am disappointed due to the fact that my⟪ worldly⟫ desire has
- , our perceptions are clouded by expectations.⏎⏎The⟪ customary⟫ forms and
-  challenging because of the limited accuracy and resolving power of⟪ conventional⟫ methods such
-  the Summer, I really keep my intake to the⟪ strict⟫ minimum to
- ,000 to take military training course⏎⏎With the⟪ enthusiastic⟫ support of
-  do automatically ⏎      without it.⏎      When asked⟪ respected⟫ members of
-  currencies, which can be exchanged and operated like any⟪ official⟫ currency,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  was going to struggle to plug in⟦ a⟧  →   realized was that, because⟪ regular⟫ homes  (0.57, h0)
-  Seattle Seahawks.⏎⏎We said that the argument⟦ was⟧  →  , it's not exactly an⟪ insane⟫ argument  (0.72, h0)
-  tell you why Indian Idol is becoming such⟦ a⟧  →   Idol 4 is such a⟪ compelling⟫ show  (0.98, h0)
-  material. Steel is the least expensive however⟦ less⟧  →   be. You can get an⟪ exquisite⟫ rooftop  (0.22, h0)
-  you want to remote into.⏎⏎An even⟦ less⟧  →   on the network.⏎⏎A less⟪ secure⟫ option  (0.87, h0)
-  making the code behind software, but not⟦ so⟧  →   hate it. Google is really⟪ amazing⟫ at  (0.67, h0)

#### L14 kv0 c91 (head h0) — work 0.028, rate 0.169 | cos(k, init)=0.21, cos(q, init)=0.42, cos(k, q)=+0.19

**Lens reads (trained; init in parentheses):**

- `key S`:  Incorpor · _datas · (resultado ·  deficiencies ·  adaptive · _attrib · _correction ·  Ded  *(init:  figuring · datasets ·  battleground ·  Molly ·  Shutdown)*
- `key S_z`: _datas · .dismiss · _correction ·  Incorpor ·  indic · indic · _enqueue · igidBody  *(init:  figuring · .until ·  battleground ·  RuntimeError · _Property)*
- `key R`: û ·  &# · \x08 · ё ·  `` · \\u · â ·  \\$  *(init: ting · .googleapis · ted · nic · nist)*
- `key R_z`: ё · û · Figure ·  ’ · \x08 ·  Figure · \\u · ô  *(init: ting · nic · nist · .googleapis · .regex)*
- `query S`:  freaking ·  rampant ·  vastly ·  abound ·  squarely ·  largely ·  arguably ·  mainly  *(init:  freaking ·  badass ·  looming ·  petty ·  rampant)*
- `query S_z`:  của ·  airy ·  omnip ·  blindly ·  bustling ·  commod ·  murky ·  amid  *(init:  gypsum ·  vera ·  petite ·  VIA ·  filetype)*
- `query R`: &apos · gie ·  rib · ...\n · obel · ...\n\n\n ·  situ · sek  *(init: ouce ·  \xad · verse · ″ · ′)*
- `query R_z`: &apos ·  rib · gie · obel ·  situ · ...\n · ...\n\n\n · pivot  *(init: ouce ·  \xad · verse ·  cbd · ′)*

**Top keys:**

-  Saturniinae.[1] It has a⟪ wings⟫pan of
-  into the smoldering cauldron of leaf⟪ medi⟫ocrity
-  JR. Escherichia coli Cluster Evaluation.⟪ Emer⟫g Infect
-  is conducive to crime, due to its nightlife,⟪ hed⟫onistic
-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  something about climate change or adapt, said Ana V⟪iced⟫o-C
- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Chest Lift surgery. In most females,⟦ G⟧  →  G⟪yn⟫o  (0.63, h1)
-  behavior of squirrel monkeys with frontal lesions is⟦ relevant⟧  →   HIGHER FUNCTIONS A study⟪ binary⟫options  (0.48, h1)
-  visual delusion, combined with an⟦ auditory⟧  →   in the morning by a visual⟪ del⟫usion  (0.73, h1)
-  sustainable fisheries and farmed seafood, etc⟦.⏎⏎⟧  →  Tag Archives:⟪ local⟫ seafood  (0.45, h0)
-  the earlier in the cycle the more chance⟦ of⟧  →   33 and I don't⟪ ov⟫ulate  (0.57, h1)
-  skills have been rapidly declining. As good⟦ as⟧  →  , but few realize that Andre⟪ Eth⟫ier  (0.73, h0)

#### L14 kv0 c15 (head h0) — work 0.018, rate 0.162 | cos(k, init)=0.41, cos(q, init)=0.56, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  incorporates ·  incorporated ·  incorporation ·  communicates ·  possesses ·  incorporating ·  utilizes ·  illustrating  *(init:  Determine ·  determine · etermine ·  initialize ·  determines)*
- `key S_z`:  initializes ·  divides ·  incorporated ·  recalls ·  incorporates ·  replaces · registers ·  understands  *(init:  recognize · istinguish ·  Determine ·  initialize · tell)*
- `key R`:  either ·  the ·  both ·  them · /display ·  some · heets ·  its  *(init: able ·  them · /dis · them · ability)*
- `key R_z`:  either · (ed · /display · either ·  both · heets ·  them ·  some  *(init: -in · /dis · /show · /watch · (ed)*
- `query S`:  terrorist ·  everybody ·  Also ·  ppl ·  solely ·  propaganda ·  itself ·  ideology  *(init:  YOU ·  therefore ·  Also ·  PLEASE ·  🙂)*
- `query S_z`:  Macedonia ·  Trent ·  Shemale ·  axiom ·  Forrest · ACHINE ·  ELEMENT · xoops  *(init:  vous ·  TestUtils · .bean ·  saya · Vous)*
- `query R`:  infiltr ·  deline ·  reint ·  priorit ·  assim ·  definitely ·  categor ·  inhab  *(init:  summar ·  togg ·  dred ·  homeschool ·  bef)*
- `query R_z`:  deline ·  infiltr ·  definitely ·  assim ·  priorit ·  actually ·  reint ·  inhab  *(init:  summar ·  preview ·  bef ·  togg ·  dred)*

**Top keys:**

-  should never start out asking how much data you should⟪ incorporate⟫ in your
-  climate in which they live, the Luna Moths⟪ produce⟫ differing numbers
-  The first method in invoked when a datanode⟪ confirms⟫ the presence
-  when he finished. Often you sense that the judges⟪ commit⟫ to their
- ved or funnel-shaped, but all lily flowers⟪ consist⟫ of three
-  striking an object such as a windshield or the brain⟪ undergo⟫es a
- nding success with the family segment are those that⟪ appeal⟫ to parents
-  or something. I don't know if what I⟪ listened⟫ to was

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  look to trade market cycles then you want⟦ to⟧  →   asking how much data you should⟪ incorporate⟫ in  (0.72, h0)
-  but this is rare. All orchid⟦ flowers⟧  →  , but all lily flowers⟪ consist⟫ of  (0.66, h0)
-  New Jersey or New York, the mo⟦ths⟧  →   live, the Luna Moths⟪ produce⟫ differing  (0.29, h0)
-  that he WORSHIPS it.⟦ We⟧  →   But our sources ⏎      could⟪ conclude⟫,  (0.30, h0)
-  acquire the global FSNamesystem lock because⟦ it⟧  →   structures. The individual lock will⟪ protect⟫ the  (0.20, h0)
-  like a traditional TV remote.⏎⏎"Youtube⟦ just⟧  →   like this is the developers will⟪ model⟫ the  (0.22, h0)

### L14 kv1

#### L14 kv1 c106 (head h3) — work 0.058, rate 0.121 | cos(k, init)=0.37, cos(q, init)=0.82, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`: “. ·  …. · ….\n\n ·  ..\n\n ·  --\n\n · \xa0\xa0 · !! · …..  *(init: !!)\n · !! · !!\n · !!\n\n ·  ..\n\n)*
- `key S_z`: \xa0\xa0 · \xa0\xa0\xa0 ·  --\n\n · ,. ·  (. · (.. ·  ..... · ….\n\n  *(init: !!)\n · !!. · .;\n · .." ·  [{\n)*
- `key R`: \xa0 · \xa0\xa0\xa0 ·  \xa0 \xa0 \xa0 \xa0 · \xa0\xa0\xa0\xa0 · \xa0\n · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0  *(init: Furthermore · ...\r\n · There · atte · ...\n\n)*
- `key R_z`: \xa0 ·  \xa0 \xa0 \xa0 \xa0 · \xa0\xa0\xa0 ·  […]\n\n · \xa0\n · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \ufeff · \xa0\xa0\xa0\xa0  *(init: There · “There · “So · “We · “If)*
- `query S`:  abound ·  unfortunately ·  hopefully ·  freaking ·  understandably ·  squarely ·  supposedly ·  HUGE  *(init:  HUGE ·  abound ·  angst ·  freaking ·  understandably)*
- `query S_z`:  yesterday ·  experi ·  ours ·  today ·  werd ·  donn ·  huh ·  addict  *(init:  seulement ·  neighbour ·  Seite ·  neighbor ·  weil)*
- `query R`: ...\n\n · ...\n\n\n ·  ...\n\n · ...\n ·  [...]\n\n ·  ... ·  â ·  ...\n  *(init:  ... · ... · … ·  … · ....)*
- `query R_z`: ...\n\n ·  [...]\n\n ·  ...\n\n · ....\n\n · ...\n\n\n · ...\n ·  ... ·  â  *(init:  ... · … ·  .... · .... · .....)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  together, so don't let this article discourage you⟪!⏎⏎⟫So You
-  Most Ridiculous Thing I’ve Heard⟪⏎⏎⟫You hear
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
- Twenty-Nine Medical Causes of “Schizophrenia⟪”⏎⏎⟫Excerpt
- Gandhi, the patron saint of misogynists⟪⏎⏎⟫This article
- ichia coli Cluster Evaluation⏎⏎Cite This Article⟪⏎⏎⏎⟫Highlight and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of Living in a Solar-Powered Tiny⟦ House⟧  →  't let this article discourage you⟪!⏎⏎⟫So  (0.52, h3)
-  whether they're obsessing over him too⟦ much⟧  →  Kid Taylor is Hall on wheels⟪...⏎⏎⟫It  (0.81, h3)
-  to sing. But its way more than⟦ that⟧  →  4 is such a compelling show⟪⏎⏎⟫Let  (0.59, h3)
-  to develop tension-type headaches more easily than⟦ others⟧  →   exercise may help to prevent headaches⟪.⏎⟫It  (0.87, h3)
-  thought the following claim sounds bit out of⟦ character⟧  →   the patron saint of misogynists⟪⏎⏎⟫This  (0.39, h3)
-  police,” are not thinking rationally at⟦ all⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.78, h3)

#### L14 kv1 c21 (head h2) — work 0.040, rate 0.104 | cos(k, init)=0.63, cos(q, init)=0.96, cos(k, q)=+0.00

**Lens reads (trained; init in parentheses):**

- `key S`: the ·  the · The · -the ·  The · >The · -The · \tThe  *(init: -the · >The · .The ·  the · —the)*
- `key S_z`: (The · THE · -the · _the · the · >The · -The · ,the  *(init: -the · >The ·  the · .The · the)*
- `key R`:  same · ses ·  aforementioned ·  entirety ·  simplest ·  easiest ·  following ·  latter  *(init:  same ·  following ·  entirety ·  easiest ·  slightest)*
- `key R_z`:  following ·  easiest ·  simplest ·  smallest ·  newest ·  same · ses ·  afore  *(init:  following ·  easiest ·  entirety ·  same ·  slightest)*
- `query S`: ""\n · _\n · =\n · =\n\n · “\n\n · */\n · 】 · ）\n  *(init: _\n · “\n\n · */\n · ==\n · =\n\n)*
- `query S_z`: =\n · ]- · “ · writers · "- · ""\n · [/ · 】  *(init: “ · ]- · =\n · 工 · ==\n)*
- `query R`: The · Im · At · Be · Is · If · St · Sup  *(init: The · Be · St · At · Is)*
- `query R_z`: Im · At · If · Is · For · The · As · In  *(init: Bo · Im · St · Con · At)*

**Top keys:**

-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  American President Truman extended recognition to the new state,⟪ the⟫ beginning of
- One’s perspective determines how they view the world.⟪ The⟫ speaker or
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  would be easy to promise a solution to that in⟪ the⟫ context of
-  on examining the vari- ables described above in⟪ the⟫ Area arrangement
-  was ringing right inside my head. Being greeted in⟪ the⟫ morning by

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- astics party with all her friends from school⟦!⏎⏎⟧  →   at that time of year,⟪ the⟫ Kansas  (0.96, h2)
-  experience tells me that this is a mistake⟦.⏎⟧  →   can solve their problems, and⟪ the⟫ people  (0.90, h2)
-  classes like “Media and Communications” or⟦ “⟧  →   take military training course⏎⏎With⟪ the⟫ enthusiastic  (0.26, h2)
- , I believe I know what people want⟦."⏎⏎⟧  →  , LLC is pleased to announce⟪ the⟫ launch  (0.28, h2)
- Experimental Molecular Biology II⏎⏎MOL200⟦ ⟧  →   biomedical applications.⏎⏎In⟪ the⟫ News  (0.44, h2)
-  a second or two what he's about⟦.⏎⏎⟧  →   this feature may be one of⟪ the⟫ best  (0.20, h2)

#### L14 kv1 c96 (head h2) — work 0.030, rate 0.123 | cos(k, init)=0.58, cos(q, init)=0.93, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  u ·  c ·  M ·  C ·  t · /u ·  T ·  s  *(init: orda · >S · JD · ño · gL)*
- `key S_z`:  ids · /u · _To · /U · \tu ·  M ·  Dt · /m  *(init: /vnd · JD · /logo · (codec · (sid)*
- `key R`:  be ·  generalize ·  stabilize ·  solve ·  clarify ·  localize · ister ·  utilize  *(init:  be ·  help · :\\ ·  generalize · -date)*
- `key R_z`:  solve ·  be ·  generalize ·  clarify ·  stabilize ·  localize ·  facilitate · -be  *(init:  be ·  help · :\\ ·  solve ·  accommodate)*
- `query S`: /h ·  Ecc ·  tub ·  cock · -ag · -grand ·  Nut · -ch  *(init:  cock ·  Ecc · /h ·  tub ·  arch)*
- `query S_z`: /con ·  Nut · -grand · -ag · cl ·  Pur · -con · con  *(init: /con ·  Nut · -grand ·  hyp ·  hus)*
- `query R`: am · ol · ur · op · or · ro · en · um  *(init: op · am · ur · ol · an)*
- `query R_z`: ol · ur · um · en · am · op · ro · ag  *(init: ag · ur · am · ol · op)*

**Top keys:**

-  if Taylor Hall is to John Tavares as⟪ M⟫iley Cyrus
-  Google⏎    Look at the center of the flowers⟪ to⟫ identify l
-  lifestyle factors such as stress, posture, and exercise⟪ may⟫ help to
-  it works. I know that I have more learning⟪ to⟫ do but
-  engaged so everyone can enjoy the experience. "This⟪ could⟫ be done
-  too high and it is not worth it, simply⟪ to⟫ make a
-  when determining the value of your company.⏎⏎1.⟪ D⟫iffering
-  fall out of the bed instead of standing up,⟪ to⟫ crawl underneath

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to see how you get on with par⟦acet⟧  →   posture, and exercise may help⟪ to⟫ prevent  (0.33, h2)
-  are easily confused, but lilies and⟦ orch⟧  →   at the center of the flowers⟪ to⟫ identify  (0.94, h2)
-  movie made with them.⏎⏎Casting Marion⟦-R⟧  →   tale of first love is hard⟪ to⟫ resist  (0.43, h2)
-  disease.” While the fear of eating wild⟦-ca⟧  →   a living off of fishing seems⟪ to⟫ be  (0.23, h2)
-  at⏎⏎About Martell Brothers Studios⏎⟦Mart⟧  →   Brothers Studios, LLC is pleased⟪ to⟫ announce  (0.52, h2)
-  completeness of the information provided by the Daily⟦ Int⟧  →   as medical or dietary advice nor⟪ to⟫ take  (0.62, h2)

#### L14 kv1 c49 (head h3) — work 0.029, rate 0.162 | cos(k, init)=0.26, cos(q, init)=0.58, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`: ™ ·  -- ·  '-- · ® ·  "-- ·  ## · ‘s · ('--  *(init: Mike ·  mike ·  quarry ·  bear ·  dell)*
- `key S_z`: ('-- ·  "-- ·  '-- ·  -- ·  &# · ™ · ("-- ·  "...  *(init:  dirig ·  quarry · indr · grund ·  mike)*
- `key R`: /OR · ️ · etc · /or · ** · /= · '- · rog  *(init:  etc · etc ·  which ·  viz · which)*
- `key R_z`:  possibly ·  perhaps · '- · /OR · cons · oucher · rog · _)  *(init: etc ·  which ·  etc ·  although ·  viz)*
- `query S`:  folks ·  decidedly ·  awhile ·  understandably ·  abound ·  touted ·  largely ·  nuanced  *(init:  distinctions ·  folks ·  startling ·  elsewhere · -thirds)*
- `query S_z`:  folks ·  consc ·  unmist ·  awhile ·  pundits ·  nosotros ·  moot ·  eles  *(init: addresses · orses ·  ounces ·  teaspoons · stocks)*
- `query R`: — ·  — · – ·  – · —in · —the · -- ·  --  *(init:  — · — ·  -- · —in · —the)*
- `query R_z`: — ·  — · —in · —not · – · —all · —the · —and  *(init:  — ·  -- · — · —in · —and)*

**Top keys:**

- . More importantly, understand that managing a data portfolio⟪–⟫muchlike
-  personal favs), trampoline time, obstacle course⟪ -⟫ the kids
-  in their body? ⏎⏎Without a police presence⟪–⟫without an
- oco and Susser have fueled speculation about where growth⟪--⟫both through
-  or our government. This process will likely take decades⟪ –⟫ but it
-  The truth is, it was a long time coming⟪ --⟫ his racism
-  defenceman Taylor Doherty is also going⟪ --⟫ score two
- Determining a company’s value is a complex process⟪—⟫part science

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  police presence–without an authoritative, trained⟦ presence⟧  →   ⏎⏎Without a police presence⟪–⟫without  (0.94, h3)
-  a data portfolio–muchlike a stock⟦ portfolio⟧  →   understand that managing a data portfolio⟪–⟫much  (0.51, h3)
-  night cap. Comes the monsoon or⟦ Winter⟧  →   to the strict minimum to function⟪...⟫a  (0.45, h3)
- This reminded me of K. K.⟦ Shah⟧  →   the hotties of the show⟪ -⟫ the  (0.25, h3)
- , to see where he thought the investment⟦ dollars⟧  →   have fueled speculation about where growth⟪--⟫both  (0.79, h3)
-  Taylor Doherty is also going --⟦ score⟧  →   Doherty is also going⟪ --⟫ score  (0.77, h3)

### L14 kv2

#### L14 kv2 c94 (head h5) — work 0.033, rate 0.157 | cos(k, init)=0.38, cos(q, init)=0.66, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  minimum ·  maximum ·  Perfect · minimum ·  mild ·  deep ·  Minimum ·  extreme  *(init:  accurately ·  swiftly ·  firmly ·  relentlessly ·  severely)*
- `key S_z`: Partial · final · .Simple · .final ·  lowest · minimum ·  minimum · lowest  *(init: IMPLIED ·  accurately ·  Surely ·  similarly ·  SIMPLE)*
- `key R`: bies · most · mente · est · ness · ebin · -hearted · LY  *(init: mente · ly · ily · ely ·  enough)*
- `key R_z`: bies · most · est · mente · ened · (er · ebin · -hearted  *(init: mente · ely · ily · WAYS · руг)*
- `query S`:  whatsoever ·  HUGE ·  aforementioned ·  empowerment ·  therein ·  kinda ·  badass ·  abound  *(init:  manpower ·  incompetence ·  onslaught ·  endeavors ·  empowerment)*
- `query S_z`: .iteritems ·  THESE ·  NotImplementedError ·  realiz ·  intrig ·  Begins · .foundation · ısı  *(init: .iteritems ·  INTERRUPTION ·  textbox ·  nosotros ·  NotImplementedError)*
- `query R`:  overall ·  general ·  simply · ses ·  total ·  direct ·  basic ·  Simply  *(init:  literally ·  basically ·  practically ·  almost ·  greatly)*
- `query R_z`:  overall ·  simply ·  general · ses ·  direct ·  total ·  specifically ·  Simply  *(init:  literally ·  practically ·  basically ·  virtually ·  almost)*

**Top keys:**

- us will take something different to you. Precis⟪ely⟫ what is
- -established relationship exists between increases in crime and tourism;⟪ major⟫ economic crimes
-  what He's doing in the here and now."⟪ Essentially⟫, He
-  it is unlikely you would die from it. The⟪ general⟫ consensus should
-  one person at a time, through 1)⟪ immediate⟫ medical,
-  TV unit. ($50)⏎⏎⏎  • Drill⏎⏎⟪Total⟫ Cost:
-  that I have more learning to do but on a⟪ basic⟫ level,
- edit: I failed you, I’m sorry)⏎⟪Short⟫ note:

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ences of, crime. Indeed, a⟦ long⟧  →  , crime. Indeed, a⟪ long⟫-established  (0.91, h4)
- ly Anu Malik narrowed his eyes -⟦ deep⟧  →  u Malik narrowed his eyes -⟪ deep⟫ in  (0.92, h4)
-  applications.⏎⏎In the News⏎⏎How a⟦ large⟧  →  In the News⏎⏎How a⟪ large⟫ protein  (0.84, h4)
- )⏎  9. Stardust Light⟦ (⟧  →  8. Hobo Brazil (⟪Less⟫ Vocal  (0.41, h5)
-  police.⏎⏎You get a threatening phone call⟦.⟧  →   to break into your house.⟪ Immediately⟫ you  (0.72, h5)
-  unlikely you would die from it. The⟦ general⟧  →   would die from it. The⟪ general⟫ consensus  (0.58, h4)

#### L14 kv2 c11 (head h4) — work 0.022, rate 0.150 | cos(k, init)=0.40, cos(q, init)=0.61, cos(k, q)=+0.50

**Lens reads (trained; init in parentheses):**

- `key S`: Mini ·  neo · Vintage · Neo ·  turbo ·  micro ·  Mini · Micro  *(init: Fin · riel · INF · 166 · 111)*
- `key S_z`: Mini ·  micro · 基 · mini ·  Mini ·  neo · Premium · micro  *(init: Kin · _floor · riel · ella · 966)*
- `key R`: eny · \x08 ·  &# ·  `` ·  himself · \\u · ``, · umpt  *(init: ously · 13 · ipple · 6 · ankind)*
- `key R_z`: eny · nof · BIND · idges · DOI · ).\\ · umpt · rib  *(init: 13 · 6 · ipple · 7 · 17)*
- `query S`:  freaking ·  perv ·  debunk ·  downright ·  superficial ·  pervasive ·  petty ·  blatant  *(init:  petty ·  freaking ·  shimmer ·  precious ·  skyrocket)*
- `query S_z`:  substant ·  encaps ·  perv ·  posit ·  opting ·  preempt ·  erot ·  epit  *(init:  fluct ·  surpass ·  extrav ·  substant ·  immac)*
- `query R`: iore · ocker · owe · ouro · ichel · ascar · frontend · )\\\n  *(init: ocker · -between ·  Firstly ·  &= · /from)*
- `query R_z`: iore · ocker ·  Wouldn · owe · )\\\n · frontend · ouro ·  Maxim  *(init: ocker · -between ·  operational · ucks ·  geological)*

**Top keys:**

-  disaster waiting to implode. Put those two into the⟪ sm⟫oldering
-  Kailash let loose a belch (at⟪ ⟫3:
-  weeks when their website and Apps suffered the “s⟪oph⟫isticated
- SBWIRE) -- 12/26/⟪201⟫2 --
-  Sometimes the pain is quite sudden and feels like a⟪ col⟫ic.
-  to ten weeks beginning in March.⏎⏎Females lay⟪ ⟫100–
-  militarization / FRFI 211 Oct / Nov⟪ ⟫2009
- ⏎⏎Guide No.26 (2004)⏎⏎by⟪ Ronald⟫ W.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎9 Answers 9⏎⏎up vote⟦ ⟧  →   Answers 9⏎⏎up vote⟪ ⟫2  (0.99, h4)
-  that now has 65K views and⟦ ⟧  →   has 65K views and⟪ ⟫200  (0.72, h4)
-  their profile headline. I personally reject about⟦ ⟧  →   headline. I personally reject about⟪ ⟫75  (0.86, h4)
-  invokes (chooseTarget) takes only about⟦ ⟧  →  chooseTarget) takes only about⟪ ⟫97  (0.51, h4)
- Salivary stones are present in about⟦ ⟧  →  ary stones are present in about⟪ ⟫1  (0.96, h4)
-  As” button to take control of about⟦ ⟧  →   button to take control of about⟪ ⟫90  (0.84, h4)

#### L14 kv2 c21 (head h5) — work 0.021, rate 0.184 | cos(k, init)=0.25, cos(q, init)=0.56, cos(k, q)=+0.41

**Lens reads (trained; init in parentheses):**

- `key S`:  large ·  simple ·  big ·  basic · simple ·  huge ·  pure ·  Simple  *(init:  reasonable ·  consistent ·  convenient · Consider ·  inconsistency)*
- `key S_z`: -simple · simple · Simple ·  Simple ·  large ·  healthy ·  simple ·  easy  *(init: requent ·  tentative ·  inconsistency · venient · reasonable)*
- `key R`: ness ·  (> ·  (< · -ish · /high ·  but ·  and · -looking  *(init:  enough · ness · -looking ·  yet · ly)*
- `key R_z`:  (> ·  (< · ness ·  but · -ish · (er · -thinking ·  (  *(init: -looking ·  enough · ness ·  yet ·  Enough)*
- `query S`:  mostly ·  downright ·  Mostly ·  largely ·  mainly ·  totally ·  rampant ·  purely  *(init:  somewhat ·  largely ·  somehow ·  mostly ·  hugely)*
- `query S_z`:  plain ·  lasted ·  mostly ·  full ·  totally · mostly ·  Mostly ·  keeps  *(init:  Som ·  maint ·  another ·  Any · More)*
- `query R`:  profitable ·  cheaper ·  efficient ·  inefficient ·  unreliable ·  expensive ·  unclear ·  accurate  *(init:  profitable ·  successful ·  efficient ·  meaningful ·  accurate)*
- `query R_z`:  profitable ·  efficient ·  cheaper ·  inefficient ·  difficult ·  unclear ·  favorable ·  unreliable  *(init:  profitable ·  successful ·  meaningful ·  efficient ·  accurate)*

**Top keys:**

-  connections' skills with a simple click, seems too⟪ facile⟫ to be
-  cubbie space so that I could keep the desktop⟪ clear⟫. The
-  do for her birthday. Our house is way too⟪ small⟫ to do
-  bar or restaurant owner that the risk of illness is⟪ small⟫, can
-  of getting money is concerned, especially if it comes⟪ easy⟫ and fast
-  while working around their views. This keeps their attention⟪ strong⟫ and receptive
- , with a timeline and everything. That's more⟪ natural⟫ for video
-  There's a difference between being kid tolerant and kid⟪ friendly⟫." Indeed

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  skills with a simple click, seems too⟦ facile⟧  →   a simple click, seems too⟪ facile⟫ to  (0.75, h4)
-  her birthday. Our house is way too⟦ small⟧  →  . Our house is way too⟪ small⟫ to  (0.80, h4)
-  space so that I could keep the desktop⟦ clear⟧  →   that I could keep the desktop⟪ clear⟫.  (0.94, h4)
-  making the code behind software, but not⟦ so⟧  →   hate it. Google is really⟪ amazing⟫ at  (0.69, h5)
-  the ones who try to swim to the⟦ top⟧  →   who try to swim to the⟪ top⟫?  (0.79, h4)
-  be so mature where as later would be⟦ more⟧  →   but they won't be so⟪ mature⟫ where  (0.78, h5)

#### L14 kv2 c56 (head h5) — work 0.016, rate 0.197 | cos(k, init)=0.22, cos(q, init)=0.42, cos(k, q)=+0.40

**Lens reads (trained; init in parentheses):**

- `key S`: OV · DOC · 468 · ov · _IV · 492 · Bond · icol  *(init: 'h · änn · handler · uman · Id)*
- `key S_z`: 468 · _mov · \tmov · hesion · _doc · ów · DOC · _iv  *(init: unger · änn · handler · iker · ului)*
- `key R`: ic · -shaped · + · -type ·  and · -like · yr · {}  *(init:  —\n\n ·  😀 ·  ■ ·  🙂\n\n · ′)*
- `key R_z`: ic · /me ·  independ · ary · -shaped ·  independent · ically ·  Spare  *(init:  ■ ·  —\n\n ·  😀 ·  🙂\n\n ·  cbd)*
- `query S`: """\r\n\r\n · Th · г · éc · он · .B · ')\r\n\r\n · .T  *(init: """\r\n\r\n · ')\r\n\r\n · ]\r\n\r\n · """\n\n · ])\r\n\r\n)*
- `query S_z`:  Rep · res · Ret · rep · Th ·  ret · \tend · Res  *(init: oc · ort · ord ·  O ·  o)*
- `query R`: - · her · iera · g · ag · itt · =. · hel  *(init:  » · »\n\n ·  cbd · ăr ·  […])*
- `query R_z`: - · her · ag ·  homage · itt ·  Hunters · iera · -des  *(init:  » ·  lur ·  😉 ·  cbd ·  ■)*

**Top keys:**

-  from individual to individual.⏎⏎The blockage of sal⟪iv⟫ary flow
-  major airport in Cap Haitian or the Art⟪ib⟫onite
-  average adult diet of 8,700 kiloj⟪ou⟫les (
-  exchange (often discovery). But it differs from fid⟪uci⟫ary money
-  work shall not eat.' " -- 2 Th⟪ess⟫alonians
-  Reasons to Reconsider Building a Solar⟪-P⟫owered Tiny
-  anti-inflammatory painkillers, rather than paracet⟪am⟫ol,
-  operate from bases in the two countries.⏎⏎Venez⟪uel⟫an President

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  not eat.' " -- 2 Th⟦ess⟧  →  .' " -- 2 Th⟪ess⟫alon  (0.55, h4)
-  diet of 8,700 kiloj⟦ou⟧  →   8,700 kiloj⟪ou⟫les  (0.37, h4)
-  of anti-inflammatory painkillers. As⟦pir⟧  →  -inflammatory painkillers. As⟪pir⟫in  (0.75, h4)
-  hide it away, I'm including rebut⟦t⟧  →   away, I'm including rebut⟪t⟫als  (0.44, h4)
-  infection by the administration of antibiotics and s⟦ialog⟧  →   the administration of antibiotics and s⟪ialog⟫rams  (0.24, h4)
- 4) Lymphokmes m autom⟦nn⟧  →   Lymphokmes m autom⟪nn⟫unity  (0.73, h4)

### L14 kv3

#### L14 kv3 c69 (head h6) — work 0.027, rate 0.141 | cos(k, init)=0.45, cos(q, init)=0.79, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`: Ak · Ros · Po ·  nik · Rh ·  DP ·  ros ·  SV  *(init: 111 · """\n\n\n · En · ".\n\n\n\n · 112)*
- `key S_z`: Ros · Po · Alg · Tam ·  ROS · Pan ·  DP ·  lib  *(init: antis · (mon · conda · 106 · .”\n\n\n\n)*
- `key R`:  ($( · ô · âm · ât · â · igure ·  suf · \\-  *(init: igure ·  Territory · .unbind · acci · /cop)*
- `key R_z`:  ($( · ât · ô · âm · ё · œur · igure · \ufeff\n  *(init:  Territory · igure · /cop · .unbind · 6)*
- `query S`:  freaking ·  looming ·  vastly ·  petty ·  abound ·  murky ·  supposedly ·  eclectic  *(init:  freaking ·  petty ·  vastly ·  looming ·  abound)*
- `query S_z`:  detox ·  stil ·  jamais ·  vig ·  emoc ·  thirst ·  frivol ·  poder  *(init:  stutter ·  stagnant ·  petty ·  impass ·  impecc)*
- `query R`:  tess ·  fib · SOC ·  diz · (tf · =cv ·  gc ·  poly  *(init:  Marsh ·  IPC · ilit · imiento ·  bil)*
- `query R_z`:  tess ·  fib · SOC ·  diz · (tf · =cv ·  gc ·  gaz  *(init:  Marsh · StreamReader · ilit ·  IPC ·  bil)*

**Top keys:**

-  and it helps that they've known each other for⟪ ⟫11 years
-  has changed dramati- cally over the past⟪ ⟫50 years
- ery Cross Reviews⏎⏎  • Tatiana⏎   ⟪ ⟫2019
- . However, in many people, every weight is⟪ g⟫yno
- empniak and van ryn. Thats⟪ ⟫10 pieces
- ian people, one person at a time, through⟪ ⟫1)
-  to ten weeks beginning in March.⏎⏎Females lay⟪ ⟫100–
-  Wakatte Kurenai January 19,⟪ ⟫2013

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- isu Chuugaku — solarblade @⟦ ⟧  →  atte Kurenai January⟪ ⟫19  (0.30, h7)
-  US Fourth Naval Fleet, disbanded in⟦ ⟧  →   211 Oct / Nov ⟪200⟫9  (0.13, h7)
- . –  chrisaycock Jan⟦ ⟧  →    chrisaycock Jan⟪ ⟫15  (0.85, h7)
- 9, last accessed July 7,⟦ ⟧  →   last accessed July 7,⟪ ⟫202  (0.41, h7)
- philis which generally affects patients in their⟦ ⟧  →   which generally affects patients in their⟪ ⟫40  (0.79, h6)
- LAN IP Address" –  Matt Jun⟦ ⟧  →   Address" –  Matt Jun⟪ ⟫4  (0.49, h7)

#### L14 kv3 c72 (head h7) — work 0.024, rate 0.165 | cos(k, init)=0.59, cos(q, init)=0.68, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`:  blockchain ·  Blockchain · (grid ·  cartoon ·  polymer ·  smartphone · Blockchain ·  semiconductor  *(init:  tree · (tree ·  boat ·  bird · \ttree)*
- `key S_z`:  polymer ·  blockchain ·  college · (grid ·  Blockchain ·  lipid ·  polygon ·  tablet  *(init: -radio ·  radio · Wire · (tree ·  Airport)*
- `key R`: -only · -specific · -related · -based · ic · men · ized · worm  *(init: -related · borne · arith · roll · astic)*
- `key R_z`: borne · -only · works · /video · /math · keeping · men · -specific  *(init: borne · -related · arith · /pub · roll)*
- `query S`:  eclectic ·  questionable ·  understandably ·  overarching ·  freaking ·  arguably ·  decidedly ·  unfortunately  *(init:  freaking ·  rampant ·  looming ·  mainstream ·  pervasive)*
- `query S_z`:  anxiety ·  ominous ·  synonymous ·  advisory ·  cynical ·  stagn ·  eiusmod ·  nonexistent  *(init:  civilian ·  confusing ·  surplus ·  creeping ·  petty)*
- `query R`:  food ·  marine ·  geographical ·  maritime ·  technical · abeth ·  geographic ·  architectural  *(init:  optical ·  grocery ·  workplace ·  technological · (er)*
- `query R_z`:  food ·  marine ·  maritime ·  technical ·  geographical · abeth ·  geographic ·  veterinary  *(init:  optical ·  grocery ·  workplace ·  technological · (er)*

**Top keys:**

-  between being kid tolerant and kid friendly." Indeed,⟪ restaurant⟫ operators f
-  four skills that Todd's connections endorsed him for are⟪ blogging⟫, social
-  since all living organisms are related, the goal of⟪ genomic⟫ profiling in
- ’s Master of Man, hence the similar title.sm⟪oke⟫⏎⏎Pred
-  Problem of Crimes Against Tourists⏎⏎This guide addresses⟪ tourist⟫ crime,
-  each section of the article. I definitely do think⟪ solar⟫ energy and
-  night. You call the police.⏎⏎We turn to⟪ police⟫ because we
-  for the year, even while cautioning about the⟪ console⟫ transition.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  be done for the poor on a political⟦/⟧  →   done for the poor on a⟪ political⟫/  (0.74, h6)
- , such as your business quickly scans the⟦ blog⟧  →   as your business quickly scans the⟪ blog⟫osphere  (0.88, h6)
- . Both countries are vibrant democracies whose⟦ political⟧  →   countries are vibrant democracies whose⟪ political⟫ and  (0.88, h6)
-  there held fast by the allure of the⟦ ocean⟧  →   fast by the allure of the⟪ ocean⟫ and  (0.71, h6)
-  and Activision. Given that both have⟦ military⟧  →  ision. Given that both have⟪ military⟫ shooters  (0.71, h6)
- 1. What is a cryptocurrency? And⟦ blockchain⟧  →   What is a cryptocurrency? And⟪ blockchain⟫?⏎⏎  (0.67, h6)

#### L14 kv3 c120 (head h6) — work 0.023, rate 0.134 | cos(k, init)=-0.04, cos(q, init)=-0.07, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`: “. ·  ros ·  /. · +, · +. · *. ·  *. · “,  *(init:  Sally ·  EC ·  openness ·  Johannes ·  banks)*
- `key S_z`:  /. ·  '*. ·  [. · ‚ ·  traff · +, · .apps ·  "*.  *(init:  opens ·  openness ·  EOS ·  Johannes ·  ICO)*
- `key R`: etc · \text ·  &# · `` · <!-- ·  etc · \x08 · /or  *(init: ier ·  fortune · oded · egan · ode)*
- `key R_z`: etc · <!-- · gies · \text · arty · emode · duct · été  *(init: ier ·  fortune · Arrange · egan ·  amused)*
- `query S`:  abound ·  supposedly ·  vastly ·  desperately ·  wholly ·  hopefully ·  sadly ·  decidedly  *(init:  Pi · ">\\ · Pi · _RO · UI)*
- `query S_z`:  frivol ·  vil ·  lust · 稍 ·  sincer ·  atroc ·  langu ·  oppress  *(init: (tags · (op · (audio · (plot · (pdf)*
- `query R`:  alone ·  trades · icias · ço ·  rag · oker ·  mail ·  phot  *(init:  ** · ses · EEEE ·  politically · ピ)*
- `query R_z`:  alone · icias · \x92 ·  trades ·  wings · ço ·  rag · â  *(init: EEEE ·  ** ·  politically · ピ ·  Naturally)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
-  and we both had a vision to change the world⟪.⟫ Then we
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
-  of the command sends shivers down their spines⟪.⟫ They ⏎
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Kurenai January 19,⟦ ⟧  →  urenai January 19,⟪ ⟫201  (0.58, h6)
- Salivary stones are present in about⟦ ⟧  →  ary stones are present in about⟪ ⟫1  (0.56, h6)
-  than a couple of days at a time⟦.⏎⏎⟧  →   couple of days at a time⟪.⏎⏎⟫On  (0.51, h6)
-  Esq. on April 29,⟦ ⟧  →  . on April 29,⟪ ⟫201  (0.47, h6)
- ," in The Business Professor, updated September⟦ ⟧  →   The Business Professor, updated September⟪ ⟫29  (0.50, h6)
-  far more likely to endorse others. There⟦â⟧  →   likely to endorse others. There⟪â⟫€™  (0.39, h6)

#### L14 kv3 c66 (head h6) — work 0.022, rate 0.154 | cos(k, init)=0.30, cos(q, init)=0.43, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`: Ak ·  Arn · Kr · Titan · Hong ·  PAN · Cro · Ram  *(init:  Fe ·  iron ·  Ja · Fe ·  Ke)*
- `key S_z`:  PAN · Pan · Pad · _pan · Tan · (poly · Anth ·  Pan  *(init:  Fe ·  Ja ·  Queen ·  Ke ·  iron)*
- `key R`: ’s · -related · ?\n\n\n\n · 's · ankind · /G · -specific · ®  *(init: -Fi · imap · velle · air · aldi)*
- `key R_z`: ?\n\n\n\n · -La · ！」 · entrant · -related ·  ® · /G · ankind  *(init: -Fi · imap · velle · air · taire)*
- `query S`:  Hans ·  Han ·  Jackie ·  SAP ·  Pad · Han ·  Fall ·  pendant  *(init:  freaking ·  Putin ·  squarely ·  hefty ·  looming)*
- `query S_z`:  Fall ·  Conc ·  Han ·  Hans ·  Jackie ·  SAP ·  Sur ·  Pad  *(init:  Klaus ·  Shiv ·  Boiler ·  Jeremy ·  Quaternion)*
- `query R`: lama ·  Dit ·  Por ·  Lob ·  Mult ·  Sin ·  Mant · rug  *(init:  Ja ·  Ar ·  Mo ·  Ger ·  Ir)*
- `query R_z`: lama ·  Por ·  Dit ·  Sin ·  Lob ·  Mant ·  Mult ·  Dun  *(init:  Ja ·  Mo ·  Ar ·  Hor ·  Ol)*

**Top keys:**

- ⏎⏎Last quarter I pointed out the biggest difference between⟪ EA⟫ and Activ
-  had originally been used by other compilers, aside from⟪ QB⟫. It
- ? Probably you were under the influence of a Uran⟪us⟫ transit.
- , and it remedies one of the major flaws of⟪ LinkedIn⟫.⏎⏎The
-  and then in forums.⏎⏎I suppose the claim that⟪ Gandhi⟫'s legacy
-  I firmly believe that “Ayiti kapab”,⟪ Hait⟫ians can
-  was beginning to develop its diplomatic and political relations with⟪ Israel⟫, it
- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  more active LinkedIn user and have in turn⟦ racked⟧  →   one of the major flaws of⟪ LinkedIn⟫.⏎⏎  (0.21, h7)
-  without it.⏎      When asked respected members⟦ of⟧  →        However, today on the⟪ QB⟫ In  (0.34, h6)
- anilkurup said...⏎⏎The allegation⟦ on⟧  →  .⏎⏎I suppose the claim that⟪ Gandhi⟫'s  (0.22, h6)
-  can solve their problems, and the people⟦ of⟧  →   Kapab⏎⏎My Prescription for⟪ Haiti⟫⏎⏎  (0.63, h6)
-  the trigger for huge damage. Think of⟦ what⟧  →   the already partially successful claim by⟪ Madden⟫'s  (0.19, h6)
-  base. Meanwhile, the US has requested⟦ that⟧  →   it concluded a secret deal with⟪ Colombian⟫ President  (0.15, h6)

### L14 kv4

#### L14 kv4 c11 (head h8) — work 0.021, rate 0.172 | cos(k, init)=0.54, cos(q, init)=0.72, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  Turbo ·  psychedelic ·  Colombian ·  Plasma ·  Elastic ·  Plastic ·  plasma ·  Blockchain  *(init:  Bristol ·  Saddam ·  Spielberg ·  Chattanooga ·  bikini)*
- `key S_z`:  Plastic ·  volcanic ·  plastic ·  Plasma ·  Elastic ·  Thermal ·  Latinos ·  Titanium  *(init:  Toshiba ·  Chattanooga ·  Spielberg ·  Cobra ·  Tunisia)*
- `key R`: -only · -related · ’s · -type · -specific · -based · 's · -like  *(init:  vars · MD · ble · ´s · ville)*
- `key R_z`: -only · -related · -specific · ization · -type · men · isation · -based  *(init:  vars · MD · ´s · beth · ble)*
- `query S`:  HUGE ·  freaking ·  huge ·  hopefully ·  looming ·  arguably ·  somehow ·  abound  *(init:  freaking ·  hopefully ·  badass ·  somehow ·  HUGE)*
- `query S_z`:  HUGE ·  huge ·  hilarious ·  laughing ·  daunting ·  literally ·  whopping ·  literal  *(init:  comedian ·  redux ·  gaan ·  underrated ·  renegot)*
- `query R`:  local ·  individual ·  the ·  neighboring ·  foreign · ignon ·  memory ·  these  *(init:  the ·  these · imu ·  another · ————————)*
- `query R_z`:  local ·  individual ·  neighboring ·  foreign ·  the ·  memory ·  each · ignon  *(init:  the · imu ·  Baby ·  each · ######)*

**Top keys:**

-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This
- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
-  example, some of the most socially impactful disorders -⟪ Alzheimer⟫’s disease
- . Everyone is living together at Fraser's Ridge.⟪ Jamie⟫ gets called
- ... the command that ⏎      was taken out of⟪ Pandora⟫'s Box
-  four skills that Todd's connections endorsed him for are⟪ blogging⟫, social
-  social consequences. CHAPTER 20 EMOTION 529⟪ Binary⟫ options 
-  to build a team that is meant for vintage-era⟪ hockey⟫. What

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  leech off Activision anymore, CEO⟦ Bobby⟧  →   off Activision anymore, CEO⟪ Bobby⟫ Kot  (0.98, h9)
-  hockey/pop music analogy, does this mean⟦ Sidney⟧  →   music analogy, does this mean⟪ Sidney⟫ Crosby  (0.88, h9)
-  and loss of trust of its data.⟦ Crypt⟧  →   of trust of its data.⟪ Crypt⟫ocurrency  (0.90, h9)
-  this point I have to buy and read⟦ Rita⟧  →   I have to buy and read⟪ Rita⟫ Ban  (0.92, h9)
-  Kasie West. Everyone usually just says⟦ Harry⟧  →   West. Everyone usually just says⟪ Harry⟫ Potter  (0.98, h9)
- . This family includes hyacinths,⟦ tul⟧  →   family includes hyacinths,⟪ tul⟫ips  (0.89, h9)

#### L14 kv4 c115 (head h9) — work 0.018, rate 0.141 | cos(k, init)=0.25, cos(q, init)=0.60, cos(k, q)=+0.79

**Lens reads (trained; init in parentheses):**

- `key S`:  Recently ·  officially ·  freaking ·  mainly ·  unfortunately ·  lately ·  nowadays ·  recently  *(init: :" · Cost · :D · :'+ · kip)*
- `key S_z`:  Recently · /xhtml · Recently ·  lear ·  \u200b\u200b ·  embark ·  aan ·  officially  *(init: kip · lude · UDGE · rik · tres)*
- `key R`:  &# · \ufeff · \u200b ·  \u200b · &# · imit ·  #\n\n ·  №  *(init: respons ·  respons ·  Respons · не · ifference)*
- `key R_z`: \ufeff ·  #\n\n ·  \u200b · imit · lc ·  multipart · \u200b · <![  *(init: respons ·  respons · не · Respons ·  Respons)*
- `query S`:  mainly ·  Recently ·  officially ·  lately ·  nowadays ·  namely ·  amidst ·  luckily  *(init: ！ ·  !\n\n ·  ICT ·  ;\n\n · (),')*
- `query S_z`:  aan ·  Recently · Recently · `s · Have ·  according · today ·  Its  *(init:  SOS ·  Hari · 'hui · -Day · GMT)*
- `query R`: \u200b ·  \u200b · \ufeff · <![ · ?\n\n\n\n · 【 ·  yourselves · imit  *(init:  · · ăr ·  […] ·  » · \u200b)*
- `query R_z`: \u200b · \ufeff ·  \u200b · 【 · <![ · ?\n\n\n\n · imit · 】  *(init:  · · ăr ·  […] · <![ ·  ¦)*

**Top keys:**

-  and copy the desired format.⏎⏎EID Johnson JR⟪.⟫ Escher
- ⏎⏎⏎Page 29 of 75⏎⏎2 ⟪8⟫ • R
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  Brothers Studios, LLC is pleased to announce the launch⟪ of⟫ their 
- -China trade war Us china trade war start.⏎⏎Us⟪ china⟫ trade war
-  / Nov 2009⏎⏎Pin It⏎⏎FR⟪FI⟫ 211
- 3⏎    5020 Bergen⏎⏎prote⟪ome⟫ d
-  ▼⏎⏎Crimes Against Tourists⏎⏎Guide⟪ No⟫.26

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the materials that you need.⏎⏎House Ren⟦ovation⟧  →   that you need.⏎⏎House Ren⟪ovation⟫⏎⏎  (0.32, h9)
- only $10⏎Minimum option price⏎⏎⟦How⟧  →  10⏎Minimum option price⏎⏎⟪How⟫ does  (0.82, h9)
-  body needs even while searching.⏎⏎Gyn⟦o⟧  →   murray to make gyn⟪o⟫ nipples  (0.16, h9)
-     5020 Bergen⏎⏎prote⟦ome⟧  →  5020 Bergen⏎⏎prote⟪ome⟫   (0.95, h9)
- . needs China more than vice versa.⏎⏎⟦Timeline⟧  →   Us china trade war start.⏎⏎⟪Us⟫ china  (0.18, h9)
-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  ⟪Ele⟫ven  (0.34, h9)

#### L14 kv4 c69 (head h9) — work 0.016, rate 0.133 | cos(k, init)=0.25, cos(q, init)=0.54, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe ·  our · (the ·  Our ·  many · …the ·  very ·  Many  *(init: >The ·  The · -the · .The · _the)*
- `key S_z`: \tthe · (the ·  noe · -all · _the ·  alle ·  shear · -my  *(init: _the · >The ·  The · -the · ,the)*
- `key R`:  latter · thing ·  entire · xious · /her ·  particular ·  hundred · -way  *(init:  same ·  slightest · odor ·  easiest ·  following)*
- `key R_z`: thing ·  latter · xious ·  resulting ·  particular ·  hundred ·  entire · -way  *(init:  following ·  slightest ·  easiest ·  same · odor)*
- `query S`:  freaking ·  abound ·  looming ·  arguably ·  hopefully ·  vastly ·  burgeoning ·  squarely  *(init:  abound ·  MANY ·  HUGE · ’all ·  beware)*
- `query S_z`:  eer ·  rumored ·  alles ·  allege ·  MANY ·  whatsoever ·  fucking ·  beware  *(init:  Allison ·  noe ·  teh ·  toute ·  zwei)*
- `query R`: ils · .wr · olumn ·  latest · heck ·  next ·  last · atr  *(init:  we ·  our · 我们 · ahren · ours)*
- `query R_z`: ils · .wr ·  last · heck · olumn ·  latest ·  next · atr  *(init:  we · ahren · 我们 · ours · alles)*

**Top keys:**

-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  or determine whether a buyer’s offer is reasonable.⏎⏎⟪The⟫ process can
-  Unfortunately, Guillermo’s exclusively did not last;⟪ a⟫ competitor from
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  can be really useful).⏎⏎I come to talk about⟪ the⟫ passive generation
- 's LinkedIn profile, which has several dozen endorsements.⟪ The⟫ top four
-  space so that I could keep the desktop clear.⟪ The⟫ INSE

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- keiyaku no Cinderella” by⟦ a⟧  →  aku no Cinderella” by⟪ a⟫ long  (0.90, h9)
-  mechanics online, and it remedies one of⟦ the⟧  →  , and it remedies one of⟪ the⟫ major  (0.64, h9)
- ? Probably you were under the influence of⟦ a⟧  →   you were under the influence of⟪ a⟫ Uran  (0.81, h9)
-  placenta (generally resolves spontaneously within⟦ a⟧  →   (generally resolves spontaneously within⟪ a⟫ few  (0.96, h9)
-  I'm aware of:⏎⏎1) "⟦The⟧  →   aware of:⏎⏎1) "⟪The⟫ poor  (0.80, h9)
-  police.⏎⏎You’ve been rear-ended.⟦ The⟧  →  You’ve been rear-ended.⟪ The⟫ other  (0.74, h9)

#### L14 kv4 c44 (head h9) — work 0.014, rate 0.178 | cos(k, init)=0.05, cos(q, init)=0.11, cos(k, q)=+0.47

**Lens reads (trained; init in parentheses):**

- `key S`:  blob ·  heavy · heavy · -heavy ·  herd ·  heal ·  nerd · (light  *(init: /main · _DATE · ("- · _active · =`)*
- `key S_z`: (light · heavy ·  tailor · -grow · /light · .light · (window ·  hunter  *(init: /main · _DATE · _active · _base · _us)*
- `key R`:  and ·  (%) ·  (` ·  versus ·  themselves · ers · -m · er  *(init: \xa0 · Mode ·  craft · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0\xa0\xa0)*
- `key R_z`:  and · -m ·  (%) · -of · ers ·  (` · ble · -b  *(init:  craft ·  wives · .Month · Preferred · Mode)*
- `query S`:  hefty ·  freaking ·  sheer ·  downright ·  badass ·  abound ·  eclectic ·  queer  *(init:  women ·  People ·  people ·  beautiful ·  foreigners)*
- `query S_z`: -heavy · heavy ·  tour ·  queer ·  zeit ·  roam · ’re ·  herd  *(init:  People ·  Apple ·  YES ·  Patients ·  MOUSE)*
- `query R`: ship · itur · ther · oph · ,\\ ·  ** ·  `' · ‑  *(init:  she ·  supposedly ·  they · enia · emie)*
- `query R_z`: ship · itur · ther · oph · ,\\ · ‑ ·  ** ·  `'  *(init:  supposedly ·  she ·  they · (now ·  unexpectedly)*

**Top keys:**

- , November 8, 2014⏎⏎S⟪ister⟫hood of
-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
- , leases, neededReplication, pendingCreates,⟪ heart⟫beats
-  to each one of my points below courtesy of Ben⟪ Root⟫ from the
- Add New Page Talk0⏎⏎⏎Transpersonal Psychology:⟪ Integral⟫ · Es
-  done.⏎⏎⏎If we equate teaching and learning in⟪ HE⟫ to a
- Y⏎Site Menu ▼⏎⏎Crimes Against⟪ Tour⟫ists⏎⏎
-  Daily News spent some time with c-store development and⟪ site⟫-assessment

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  571 Guillermo Furniture Store Concepts Paper⟦ Son⟧  →   Guillermo Furniture Store Concepts Paper⟪ Son⟫ora  (0.93, h9)
-  8, 2014⏎⏎S⟦ister⟧  →  , 2014⏎⏎S⟪ister⟫hood  (0.90, h9)
-  below courtesy of Ben Root from the awesome⟦ Home⟧  →   of Ben Root from the awesome⟪ Home⟫ Power  (0.97, h9)
- ⏎⏎Instant payments⏎⏎High density environments Their⟦ person⟧  →   payments⏎⏎High density environments Their⟪ person⟫-  (0.78, h9)
-  you call the police.⏎⏎You’ve been⟦ rear⟧  →   the police.⏎⏎You’ve been⟪ rear⟫-ended  (0.94, h9)
-  Contributing to Crimes Against Tourists⏎⏎⏎⟦Tour⟧  →   to Crimes Against Tourists⏎⏎⏎⟪Tour⟫ism  (0.32, h9)

### L14 kv5

#### L14 kv5 c79 (head h10) — work 0.035, rate 0.111 | cos(k, init)=0.53, cos(q, init)=0.91, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`: ."\r\n · """\r\n\r\n · 。\n · ]\r\n\r\n · '\r\n\r\n · \ufeff\n · "\n\n\n · `.\n\n  *(init:  }},\n ·  {}\n\n · "]]\n · "]))\n · )")\n\n)*
- `key S_z`: \ufeff\n ·  »\n\n · "})\n ·  "\n ·  $\n\n ·  ***\n · \ufeff\n\n ·  ")"\n  *(init: .*;\n\n ·  »\n\n ·  }},\n · ¦\n ·  }}\n\n)*
- `key R`:     · agini ·  This · This ·  Nurs · © · ounty · at  *(init: This · The · Within · at · gree)*
- `key R_z`:  Beginning · starting · ![ ·  pragma · This · Given · ICA ·  Nurs  *(init: This · The · When · If · With)*
- `query S`:  Activ ·  Sty ·  CR ·  Coll ·  Stats ·  Cro · Activ ·  Cyber  *(init:  Coll · _cr · _coll ·  Cro · _crypto)*
- `query S_z`:  CR ·  Mehr ·  zd ·  Zar ·  Bellev ·  Freder ·  Activ ·  descr  *(init:  Mehr ·  Freder ·  zd ·  Rodr ·  zw)*
- `query R`:  graves · ory ·  modifier ·  River ·  pens ·  elig ·  futures ·  glob  *(init:  graves ·  River ·  glob ·  inline ·  nurs)*
- `query R_z`:  elig ·  protocol · ory ·  selectable ·  verse ·  hid ·  modifier ·  intox  *(init:  verse ·  concat ·  graves ·  nurs ·  selectable)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  evolving into informed, innovative, and insightful decision-making⟪.⏎⏎⟫For those
- August 3, 2013) - News⟪ -⏎⟫Switch Lights
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
- ious Diseases, 13(3), 520⟪.⏎⏎⟫To the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  as manufacturing. This option was undesirable to⟦ Guill⟧  →  Guillermo Furniture Store Essay⟪⏎⏎⟫Gu  (0.43, h10)
- ech off Activision anymore, CEO Bobby⟦ Kot⟧  →   on⏎⏎What's Happening⟪⏎⏎⟫The  (0.22, h10)
-  resources. The US has already supported three⟦ cou⟧  →   Oct / Nov 2009⟪⏎⏎⟫Pin  (0.41, h10)
-  it right in front of the users."⏎⏎⟦Mart⟧  →   Project to Make Better Youtube Layout⟪⏎⏎⏎⟫Austin  (0.65, h10)
-  that sprout leaves from the tips.⟦ Orch⟧  →   Between Orchids & Lilies⟪⏎⏎⟫by  (0.38, h10)
-  Hitler’s Minister for Armaments, Albert⟦ Spe⟧  →  Tag Archives: propaganda⟪⏎⏎⟫A  (0.26, h10)

#### L14 kv5 c102 (head h11) — work 0.030, rate 0.138 | cos(k, init)=0.17, cos(q, init)=0.43, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  suk ·  Gl ·  Adri ·  ak ·  Fr ·  vr ·  Suk ·  Gn  *(init:  Te ·  te ·  telemetry · \tT · >T)*
- `key S_z`:  resp ·  Adri · \tresp ·  succ ·  Succ ·  supp ·  abst ·  proc  *(init:  Templ ·  telemetry ·  templ · templ ·  ctxt)*
- `key R`: ced · imax · ves · enter · rice · bot · vertis · /div  *(init:  T · (IT · /T · =T · ,T)*
- `key R_z`: imax · ced · Evt · actors · ves · getText ·  Blanc · Pow  *(init: (IT ·  T · ,T · /T · =T)*
- `query S`:  badass ·  freaking ·  looming ·  hopefully ·  somehow ·  bullshit ·  basically ·  whatsoever  *(init:  Ebola ·  Sterling ·  Putin ·  ergonomic ·  dehydration)*
- `query S_z`:  bullshit ·  Fucking ·  adrenaline ·  Seriously ·  bottleneck ·  Hezbollah ·  propaganda ·  somewhere  *(init:  Weber ·  electrom ·  infrared ·  Emerson ·  amber)*
- `query R`:  **** · shops · **** ·  therefore ·  couldn · rog ·  totally · couldn  *(init: (-- ·  Techn ·  tropical ·  technology ·  technological)*
- `query R_z`:  **** · shops · **** · rog ·  couldn ·  therefore · broker ·  totally  *(init: (-- ·  Techn ·  technology ·  tropical ·  technological)*

**Top keys:**

- . Rather than hide it away, I'm including⟪ rebut⟫tals
-  the head. Many brain injuries are the result of⟪ bru⟫ising,
-  amount of data(All subfolders) from one⟪ imap⟫ server to
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
-  as strong so for instance I had my dd on⟪ cl⟫omid 
-  the show with hazaar enthu introductions.⟪ Disco⟫ lights flashed
-  for you to consider what to do straightaway.⟪ Up⟫-to-date
-  But bringing back the raw egg, by convincing a⟪ bar⟫ or restaurant

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  begins to rain. In case there is⟦ a⟧  →   an excess of snow or a⟪ tem⟫pest  (0.64, h11)
-  if you are pregnant or breast-feeding⟦,⟧  →   see how you get on with⟪ par⟫acet  (0.26, h11)
- )⏎  8. Hobo Brazil⟦ (⟧  →  ishun Sonomono (⟪Sub⟫culture  (0.78, h11)
- . Seattle's Public Stadium Authority actually is⟦ a⟧  →   be if the NBA were a⟪ quasi⟫-government  (0.82, h11)
- , I guess the quality of his moderated⟦ views⟧  →  , his own misogynistic attitude⟪ isn⟫'t  (0.47, h11)
-  to retail this year. It shouldn't⟦ take⟧  →   the biggest difference between EA and⟪ Activ⟫ision  (0.37, h11)

#### L14 kv5 c39 (head h11) — work 0.026, rate 0.180 | cos(k, init)=0.44, cos(q, init)=0.78, cos(k, q)=+0.32

**Lens reads (trained; init in parentheses):**

- `key S`:  refurb ·  glam ·  deflect ·  depleted ·  dup ·  traumat ·  subdiv ·  distort  *(init:  Determine ·  Traverse · \n        \n        \n · Evaluation · Balance)*
- `key S_z`:  refurb ·  trimming ·  succ ·  trav ·  depr ·  accr ·  dup ·  decl  *(init:  Traverse ·  undone · Balance ·  Determine ·  Availability)*
- `key R`:  &# · -- ·  of · abilities ·  and · ulation · /self · ellation  *(init: ibilities · ability · ality ·  Overrides · abilities)*
- `key R_z`: abilities ·  of · -- · ulation · ming ·  &# · ellation · /self  *(init: ibilities ·  Overrides · antages · inations · ekyll)*
- `query S`:  rampant ·  hopefully ·  freaking ·  downright ·  blatant ·  unfortunately ·  badass ·  abound  *(init:  inherent ·  drastic ·  pervasive ·  overarching ·  predominant)*
- `query S_z`:  Impress ·  drastic ·  dint ·  commod ·  unavoid ·  cameo ·  upfront ·  selfish  *(init:  Implicit ·  uncomp ·  detriment ·  implicit ·  drastic)*
- `query R`:  uptake · ownership ·  mileage ·  viability ·  growth ·  ration · Â ·  continuity  *(init:  relationship ·  determin ·  ― ·  effects ·  ([[)*
- `query R_z`:  uptake · ownership ·  mileage ·  growth ·  viability ·  ration ·  continuity ·  density  *(init:  relationship ·  determin ·  ([[ ·  ― ·  effects)*

**Top keys:**

-  degree of genetic similarity and the probability of point-source⟪ spread⟫ is unknown
- , and certainly restaurants are recognizing an opportunity to increase⟪ spend⟫ for those
-  worth?⏎⏎Five things business owners need to know about⟪ valuation⟫⏎⏎Read
-  from getting the axe from the league for a racist⟪ rant⟫ that was
-  cough. Attention to lifestyle factors such as stress,⟪ posture⟫, and
-  the reader or listener. These associations increase the effective⟪ impact⟫ of your
-  like translation of new proteins, chaperone-mediated⟪ folding⟫, post
-  these data structures. The individual lock will protect the⟪ integrity⟫ of the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 100% similarity may be compatible with point⟦-source⟧  →   and the probability of point-source⟪ spread⟫ is  (0.65, h11)
-  the implications of making this decision?⏎⏎The⟦ Real⟧  →   Tiny House⏎⏎Part of the⟪ appeal⟫ of  (0.30, h11)
-  be for someone else.⏎⏎To comprehend the⟦ emotional⟧  →   to expect from the astrological⟪ influence⟫.  (0.14, h11)
-  about to send out well and not create⟦ false⟧  →   members expect are called “con⟪ventions⟫”.  (0.09, h11)
-  or the brain undergoes a sudden acceleration⟦/de⟧  →   the brain undergoes a sudden⟪ acceleration⟫/de  (0.58, h11)
-  profiles is suspect, including their Endorse⟦ments⟧  →   profile, which has several dozen⟪ endorsements⟫.  (0.24, h11)

#### L14 kv5 c58 (head h11) — work 0.023, rate 0.158 | cos(k, init)=0.51, cos(q, init)=0.59, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`:  ak ·  Suk · Ak · Pe ·  Arn · Cro ·  vm ·  Ak  *(init: Ba · .BigInteger ·  Av ·  Ba · _PY)*
- `key S_z`:  EB ·  bro ·  Eb · Bat ·  Dob ·  CMP ·  xb ·  bst  *(init: .BigInteger ·  Baum ·  Astro · YELLOW ·  FAA)*
- `key R`: ish ·  versus · -ish · /G · /L · -B · illion ·  vs  *(init: beth · ovo · town ·  Erect · etes)*
- `key R_z`: USD · ish · -Man · -ish ·  strokeWidth ·  Handy · chat · /G  *(init: beth · ')-> · ovo · aviours ·  Erect)*
- `query S`:  squarely ·  rampant ·  abound ·  blatant ·  eclectic ·  freaking ·  petty ·  lofty  *(init:  freaking ·  hopefully ·  supposedly ·  understandably ·  unfortunately)*
- `query S_z`:  lighten ·  offending ·  emitting ·  secretive ·  deflate ·  respectful ·  untouched ·  disrespectful  *(init: connecting ·  interviewing ·  interviewed ·  giveaways ·  disrespectful)*
- `query R`: abe · EA ·  ee · /sdk ·  Columbia · adge ·  delays ·  whatever  *(init: abe · 【 · ———— ·  both · ather)*
- `query R_z`: abe ·  ee · EA · /sdk ·  Columbia ·  delays ·  whatever · adge  *(init: 【 · abe · ———— · imu ·  both)*

**Top keys:**

-  had originally been used by other compilers, aside from⟪ QB⟫. It
-  involving stolen personal and financial data with British Airways (⟪BA⟫) affected
- . Everyone is living together at Fraser's Ridge.⟪ Jamie⟫ gets called
- ⏎⏎Last quarter I pointed out the biggest difference between⟪ EA⟫ and Activ
-  continue the series on game writing on Wednesday, yet⟪ Chuck⟫ Wendig
- organised its military infrastructure in South America so that⟪ Colombia⟫ becomes the
-  roar⏎A few black feathers landed on top of⟪ Vent⟫us,
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  worth of US goods, including. Forex⟦ statistics⟧  →   Us china trade war start.⏎⏎⟪Us⟫ china  (0.50, h11)
- 't pick just one. Anything by Kas⟦ie⟧  →   point of view, Kasie⟪ West⟫ because  (0.81, h11)
-  at Fraser's Ridge. Jamie gets called⟦ into⟧  →  . Everyone is living together at⟪ Fraser⟫'s  (0.61, h11)
-  videos for vets, and put it right⟦ in⟧  →   a website that serves to replace⟪ Youtube⟫'s  (0.09, h11)
- , " I feel it has NO PLACE⟦ in⟧  →   by other compilers, aside from⟪ QB⟫.  (0.31, h11)
-  are entirely different animals. –  Shel⟦agh⟧  →   –  chrisaycock⟪ Jan⟫   (0.97, h11)

### L14 kv6

#### L14 kv6 c70 (head h12) — work 0.034, rate 0.125 | cos(k, init)=0.20, cos(q, init)=0.83, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`: “. · ”。 · ’. · 。 · ’) · “, ·  ): · !!  *(init:  Fail · Fail ·  fail ·  Assess · ْ)*
- `key S_z`: !, · \\: · `: · ’: · $: · “. · :> · ¦.  *(init:  Fail · Fail · >. · _fail ·  FAIL)*
- `key R`: 1 · ¹ ·  The · /= · while · edList · \text · Both  *(init: ackle · ive ·  Summers · erte · bac)*
- `key R_z`: while · edList · ¹ · Both · 1 · /apps · .cls · cas  *(init:  Summers · ackle ·  Despite · bac · .abort)*
- `query S`:  Seems ·  Doesn ·  Sevent ·  Ironically ·  Often ·  Quickly ·  Quite ·  stuff  *(init:  Doesn ·  Didn ·  Sevent ·  Yep · didn)*
- `query S_z`:  Opp · .How ·  Respond · Opp · .em ·  Doesn · Emer ·  Sevent  *(init:  Didn ·  Respond · +. ·  Sevent · Respond)*
- `query R`: 'h · ource · - · tl · ist · emb · h · nt  *(init: « · oid · an · oma · h)*
- `query R_z`: ource · 'h · ist · nt · tl · emb · - · ump  *(init: oma · oid · « · ort · ome)*

**Top keys:**

-  on common values, deep friendship and mutual respect.⏎⏎⏎⟪ ⟫ • United
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- ceptions of unknown cause" is a better term.⟪ ⟫1.⏎
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
- Gandhi, the patron saint of misogynists⟪⏎⏎⟫This article
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  person- al and social consequences. CHAPTER⟦ ⟧  →   al and social consequences. CHAPTER⟪ ⟫20  (0.94, h12)
-  memorandums of understanding were signed (⟦198⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.16, h12)
-  to date. The researchers sourced data from⟦ ⟧  →  . The researchers sourced data from⟪ ⟫732  (0.41, h12)
- 222 Experimental Molecular Biology II⏎⏎M⟦OL⟧  →   and control of proteostasis⟪⏎⏎⟫Each  (0.18, h12)
-  to play⏎⏎5669463776_a⟦fe⟧  →   activity and the chance to play⟪⏎⏎⟫566  (0.96, h12)
- Kurenai January 19, ⟦201⟧  →  urenai January 19,⟪ ⟫201  (0.45, h12)

#### L14 kv6 c73 (head h12) — work 0.031, rate 0.149 | cos(k, init)=0.36, cos(q, init)=0.81, cos(k, q)=+0.44

**Lens reads (trained; init in parentheses):**

- `key S`: Gr · """\r\n · """\n\n\n · él · /\n\n\n · """\n · """\r\n\r\n · ')\r\n\r\n  *(init: /\n\n\n · Description ·  illustration · (result · letion)*
- `key S_z`: ---\n · ...'\n · -------\n · ">\'\n · --------\n · +\n · _\n · :"\n  *(init: -demo · riterion · demo · letion · reaction)*
- `key R`: +) · nt · ’t · be · ½ · 4 ·   \n\n\n · 例如  *(init: 1 · 19 · 28 · ally · 200)*
- `key R_z`: 一个 · be · +) · 例如 · obs · aley · ’t ·   \n\n\n  *(init: 19 · 28 · 11 · 200 · 12)*
- `query S`:  Đ ·  Cust ·  Jos ·  Yup ·  Mim ·  Gloss ·  Rig ·  Mét  *(init:  Emm ·  Đ ·  Cro ·  Ez ·  Doesn)*
- `query S_z`:  Cust ·  Mej ·  Đ ·  Aleks ·  Elig ·  Gloss ·  Respons ·  Jos  *(init:  Cros ·  Emm ·  Osw · Dep ·  Clim)*
- `query R`: nt · amp ·  Lance · omer · htag · its · 2 · -a  *(init: amp · 1 · 2 · an · 3)*
- `query R_z`: nt ·  Lance · amp · htag · omer · -a · :- · asure  *(init: amp · nt · 1 · an · 2)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- tona wa Wakatte Kurenai January⟪ ⟫19,
-  Kailash let loose a belch (at⟪ ⟫3:
-  for more than a couple of days at a time⟪.⏎⏎⟫On average
- You should gyno nipples fat inverted to do⟪ ⟫4-
- ’s logo onto your blog.⏎3. Answer the⟪ ⟫10 questions
- acock, Esq. on April 29,⟪ ⟫2014
-  making user interfaces. I've been using Youtube since⟪ ⟫2006

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  net income would soar and increase more than⟦ ⟧  →  , labor times would decrease to⟪ ⟫20  (0.48, h12)
-  Values for Australia and New Zealand.⏎⏎Step⟦ ⟧  →   Australia and New Zealand.⏎⏎Step⟪ ⟫2  (0.37, h12)
-  their profile headline. I personally reject about⟦ ⟧  →   headline. I personally reject about⟪ ⟫75  (0.85, h12)
-  against Russia, announced it would be sending⟦ ⟧  →  , announced it would be sending⟪ ⟫200  (0.74, h12)
-  of the largest, comprised of more than⟦ ⟧  →   largest, comprised of more than⟪ ⟫30  (0.83, h12)
-  different animals. –  Shelagh Jan⟦ ⟧  →    chrisaycock Jan⟪ ⟫15  (0.60, h12)

#### L14 kv6 c66 (head h13) — work 0.029, rate 0.169 | cos(k, init)=0.24, cos(q, init)=0.70, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`:  registration ·  Structure ·  publication · Simulation ·  computation ·  simulation ·  Distribution ·  Simulation  *(init:  criticisms ·  fleets ·  therapies ·  theories ·  protections)*
- `key S_z`:  Expense · domains ·  registration ·  simulation ·  regulation ·  registrations ·  prediction ·  computation  *(init:  fleets · ughs · SETS ·  reforms · folios)*
- `key R`: less · mates · mate · (s · men · lots · sto · -of  *(init: ’ · ' · heets · cape · cale)*
- `key R_z`: mates · mate · less · makers · /process · /functions · sto · aments  *(init: ’ · ' · heets · cale · peaker)*
- `query S`:  freaking ·  abound ·  unfortunately ·  overarching ·  outright ·  nowadays ·  thankfully ·  looming  *(init:  HUGE ·  outright ·  rampant ·  horrific ·  mundane)*
- `query S_z`:  weekend ·  borderline ·  nowadays ·  homemade ·  shitty ·  sebuah · huge ·  outcry  *(init:  offending ·  GUI ·  FAILURE ·  Homemade ·  NPC)*
- `query R`:  asset ·  Member ·  molecule ·  member ·  species ·  garment ·  parcel ·  piece  *(init:  asset ·  item ·  species ·  molecule ·  garment)*
- `query R_z`:  asset ·  Member ·  molecule ·  member ·  species ·  garment ·  parcel ·  piece  *(init:  asset ·  item ·  species ·  molecule ·  garment)*

**Top keys:**

-  L 2 0 1 4 Each⟪ location⟫ features a
- ak and van ryn. Thats 10⟪ pieces⟫ of trash
- 's Endorsements feature, a way to recommend⟪ connections⟫' skills
- ekro USES LET. He continually stated other⟪ commands⟫ that were
-  to allow Youtube and users to create customized television-style⟪ channels⟫ of their
- , San Francisco or Seattle, try building [a⟪ store⟫] and
- . Finally, it provides a number of measures your⟪ agency⟫ can take
-  Here We Go! Rock Lee⏎⏎I’ve reviewed⟪ themes⟫ for N

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  10 pieces of trash on a ⟦23⟧  →  . Its a disaster 6⟪ games⟫ in  (0.39, h13)
-  Seattle's Public Stadium Authority actually is a⟦ government⟧  →   NBA were a quasi-governmental⟪ agency⟫.  (0.41, h13)
-  is now a $1.5 billion⟦ dollar⟧  →   axe to a number of its⟪ holdings⟫ and  (0.27, h13)
-  YES, A COMMAND! An evil ⏎⟦     ⟧  →   erased. There lies, one⟪ command⟫,  (0.22, h13)
- acetamol first before trying an anti⟦-inflammatory⟧  →  .⏎⏎On average, anti-inflammatory⟪ pain⟫kill  (0.36, h13)
- .⏎⏎(1) generate results in ⟦5⟧  →  fluence of direction for 3⟪ time⟫frames  (0.43, h13)

#### L14 kv6 c120 (head h13) — work 0.024, rate 0.170 | cos(k, init)=0.50, cos(q, init)=0.57, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  Structure · Fraction · (character · particle ·  Dimension ·  Fraction ·  column ·  processor  *(init: \tmessage ·  message · measurement · (character ·  measurement)*
- `key S_z`: .Track · .Region · (phase · [column ·  Phillip ·  Expense ·  Fraction · [edge  *(init: (topic · measurement · (course · message · ,time)*
- `key R`: less · -specific · -related · -level · swith · -based · able · OTHER  *(init: .googleapis · osate · matic · sto · less)*
- `key R_z`:  Nevertheless · less · -level ·  Nonetheless · -wise · swith · keeping · Anywhere  *(init: .googleapis · osate · -oriented · -based · matic)*
- `query S`:  amidst ·  freaking ·  somehow ·  downright ·  purely ·  nearing ·  almost ·  decidedly  *(init:  freaking ·  looming ·  basically ·  unfortunately ·  purely)*
- `query S_z`:  on ·  of ·  at ·  through ·  with ·  in ·  ineff · .constant  *(init:  civilian ·  semua ·  homemade ·  freaking ·  sebuah)*
- `query R`:  the ·  pare ·  some · attention ·  a ·  alike ·  territorial ·  regional  *(init:  technological ·  physical ·  discrete ·  regional ·  multim)*
- `query R_z`:  the ·  some ·  pare · attention ·  a ·  territorial ·  alike ·  aviation  *(init:  technological ·  physical ·  discrete ·  regional ·  multim)*

**Top keys:**

- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
- esis of the etymology of śamatha and⟪ shine⟫y:⏎⏎
-  for weeks.⏎⏎A couple of beginner exercises for in⟪ research⟫ to get
-  Problem of Crimes Against Tourists⏎⏎This guide addresses⟪ tourist⟫ crime,
-  a 2 week history of chills and non⟪-product⟫ive cough
-  difference between these two concepts. In this analogy,⟪ activity⟫ is what
-  two into the smoldering cauldron of⟪ leaf⟫ mediocr
-  if all else fails, you can use something like⟪ goto⟫ my pc

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  my pc. (I actually haven't⟦ used⟧  →  , you can use something like⟪ goto⟫ my  (0.57, h13)
-  good goalie and he needs to get out⟦ of⟧  →  oldering cauldron of⟪ leaf⟫ medi  (0.48, h13)
-  is not enough.⏎⏎⏎Is e-learning caught⟦ in⟧  →   concepts. In this analogy,⟪ activity⟫ is  (0.22, h13)
- . Believe me, we are not equipped⟦ for⟧  →   one trained to confront crime and⟪ law⟫less  (0.24, h13)
-  high corn diet or are unable to assim⟦ilate⟧  →  . It primarily strikes those lacking⟪ protein⟫ in  (0.50, h13)
-  to act on their feelings. Both live⟦ at⟧  →   in a Montreal choir room at⟪ Muse⟫,  (0.65, h13)

### L14 kv7

#### L14 kv7 c34 (head h15) — work 0.059, rate 0.099 | cos(k, init)=0.58, cos(q, init)=0.93, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`: ."\r\n · .*\n\n · _\n\n · ')\r\n\r\n ·  😉\n\n · ")\r\n\r\n · """\r\n\r\n · ._\n\n  *(init: ?>\n\n · ."""\n\n · ."\r\n · ."""\n · **\n\n)*
- `key S_z`:  **\n · .*\n\n · .*\n ·  >\n\n · *\n\n · `\r\n ·  *\n ·  "\r\n  *(init:  ?>\n\n · •\n\n · ++)\n · ♪\n\n · >";\n\n)*
- `key R`: \xa0 ·     · Â · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · `` · \xa0\xa0 · \xa0\xa0\xa0 · http  *(init:     · The · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · What · \xa0\xa0\xa0\xa0\xa0\xa0\xa0)*
- `key R_z`: \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · ACP · Â ·     · http · \xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0 · ey  *(init:     · What · The · If · How)*
- `query S`:  stuff ·  priceless ·  nasty ·  selfish ·  paints ·  nutrit ·  biz ·  awhile  *(init:  stuff ·  priceless ·  nasty ·  itself ·  somehow)*
- `query S_z`: 造 · _mem ·  mig ·  nutrit · pictured ·  mover · _print ·  misc  *(init:  mover · 造 ·  cares ·  movers ·  sund)*
- `query R`: \n · \n\n · \r\n · \n\n\n · "\n · \n\n\n\n · '\n · ()\n  *(init: \n · \n\n · \r\n · \n\n\n · \n\n\n\n)*
- `query R_z`: \n · \n\n · \r\n · \n\n\n\n · "\n · '\n · ()\n · )\n  *(init: \n · \n\n · \n\n\n\n · \r\n · \n\n\n)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
-  Free Speech, and Other Things People Don't Get⟪⏎⏎⟫By William
- 202pages on⏎this wiki⏎Add New Page⟪⏎⏎⟫Ad blocker
- ichia coli Cluster Evaluation⏎⏎Cite This Article⟪⏎⏎⏎⟫Highlight and
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  be that person they look up to".⟦ ⟧  →   and then it happened". ⟪⏎⏎⟫Two  (0.75, h15)
-  of Living in a Solar-Powered Tiny⟦ House⟧  →  't let this article discourage you⟪!⏎⏎⟫So  (0.40, h15)
-  15 '13 at 12:⟦42⟧  →   the 2-minute tour ×⟪⏎⏎⟫In  (0.25, h15)
- ⏎⏎Factors Contributing to Crimes Against Tour⟦ists⟧  →  ensor & Kenneth J. Peak⟪⏎⏎⟫The  (0.19, h15)
- 3. Valuation methods can yield different⟦ numbers⟧  →  .⏎⏎What’s your business worth⟪?⏎⏎⟫Five  (0.27, h15)
-  but it must begin immediately.⏎Infrastructure in⟦ Haiti⟧  →  ab⏎⏎My Prescription for Haiti⟪⏎⏎⟫By  (0.39, h15)

#### L14 kv7 c6 (head h15) — work 0.035, rate 0.123 | cos(k, init)=0.33, cos(q, init)=0.81, cos(k, q)=+0.19

**Lens reads (trained; init in parentheses):**

- `key S`: !) ·  ). · ]]. · '}) · }) · …) · !). · !  *(init: )! · ）。 · "]). · ?? · '));)*
- `key S_z`: ! · !) · ]]. ·  ). · ]] · "]. · ()? · %).  *(init: "]. · )! · ”). ·  ",", · ]).)*
- `key R`: об ·  The · aight ·  Various ·  Those · ``` ·  Then · ément  *(init: ordion · onium ·  That ·  A ·  **)*
- `key R_z`: ément · об ·  Those · _logger · ONS ·  stump ·  Then · Originally  *(init: ordion ·  That ·  Here ·  It · onium)*
- `query S`:  nevertheless ·  thereafter ·  therefore ·  consequently ·  thereby ·  somehow ·  thereof ·  anyhow  *(init:  thereafter ·  nevertheless ·  consequently ·  anyhow ·  therefore)*
- `query S_z`:  semantics ·  selv · /messages ·  however ·  appropriation ·  HOWEVER ·  accordingly ·  neighbour  *(init: /messages ·  semantics ·  "]" ·  neighbor ·  changer)*
- `query R`: \n\n\n · \n · \n\n · \n\n\n\n ·  \n\n\n ·   \n ·   \n\n ·     *(init:   \n ·  \n ·   \n\n ·  \n\n ·    \n)*
- `query R_z`: \n\n\n · \n\n\n\n · \n\n · \n ·  \n\n\n ·   \n\n ·   \n · \n\n\n\n\n\n  *(init:   \n ·  \n ·   \n\n ·  \n\n ·    \n)*

**Top keys:**

-  values and was characterized by deep friendship and mutual respect⟪.⟫ Both countries
-  of the command sends shivers down their spines⟪.⟫ They ⏎
-  burrp, I mean thank you, Indian Idol⟪!⏎⏎⏎⟫megan
-  save him from the barbaric deviation of his philosophy⟪.⏎⏎⏎⟫anilk
-  world. Then we said 'let's do it⟪!'⟫ and then
- bie space so that I could keep the desktop clear⟪.⟫ The IN
-  sounded as if it was ringing right inside my head⟪.⟫ Being greeted
-  they are cryptocurrencies.⏎⏎1. What is a cryptocurrency⟪?⟫ And blockchain

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Then we said 'let's do it⟦!'⟧  →   said 'let's do it⟪!'⟫ and  (0.85, h15)
-  word ‘BLOATING’ be arranged⟦?⏎⏎⏎⏎⟧  →  akage is still there)⟪ ?⟫⏎⏎⏎⏎⏎⏎⏎  (0.21, h15)
-  you scared? Why won’t you leave⟦?⟧  →  「 Why aren’t you scared⟪?⟫ Why  (0.25, h15)
-  blue that surprised, shocked or stunned you⟦?⟧  →   surprised, shocked or stunned you⟪?⟫ Probably  (0.88, h15)
- cede, Senior Editor/Tobacco,⟦ CSP⟧  →   Hot Markets for Convenience Store Growth⟪?⏎⏎⏎⟫Angel  (0.99, h15)
- ⏎⏎⏎    Eleven minutes after the proclamation of⟦ Israel⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.43, h15)

#### L14 kv7 c90 (head h15) — work 0.030, rate 0.172 | cos(k, init)=0.50, cos(q, init)=0.92, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`:  connection ·  context · connection ·  setup ·  role ·  check ·  continue ·  importance  *(init: Robin ·  Robin · RON · 88 · 438)*
- `key S_z`: anness · AKE · -role · connection · attend · -setup ·  connection · beans  *(init: Robin ·  Robin · RON · mony · ponsive)*
- `key R`: .\n\n · .\n ·  with ·  when ·  if ·  as ·  because ·  while  *(init: ness · NESS · ly · itous · elmet)*
- `key R_z`: .\n\n ·  when · .\n ·  because ·  as ·  with ·  if ·  since  *(init: itous ·  because ·  due · ness · NESS)*
- `query S`: ...) · …) · /) · +) · ….. · >). · .. ·  (?)  *(init: …) · /) · ...) ·  …. ·  :))*
- `query S_z`: ...) · ¦. · /) · +) · 】, · __) · …) · ,.  *(init: ¦. · ...) · 】, · ,. · __))*
- `query R`: \xa0\n · \u200b\n\n · \ufeff\n\n · \xa0\xa0 · -\n · -\n\n ·  .\n\n · \xa0\xa0\xa0  *(init: \xa0\n · \xa0\xa0 · \xa0 · \xa0\xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0)*
- `query R_z`: \u200b\n\n · \ufeff\n\n · \xa0\n · -\n\n · -\n ·  :)\n\n · !\n\n · \ufeff\n  *(init: \xa0\n · \xa0\xa0 · \u200b\n\n · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0\xa0)*

**Top keys:**

- ing himself for greatness and he isn't stopping anytime⟪ soon⟫. "
- 4! I have no idea how that is even⟪ possible⟫, but
- . But, it doesn’t have to be this⟪ way⟫! With
-  that solar power isn't as simple as you might⟪ think⟫.⏎⏎Because
-  winter means not letting mismatched socks get in the⟪ way⟫.⏎⏎W
-  they're obsessing over him too much and too⟪ soon⟫, then
- keiyaku no Cinderella” by a long⟪ shot⟫.⏎⏎2
-  then I thought the following claim sounds bit out of⟪ character⟫.⏎⏎The

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  largest collection of heat mortality figures to date⟦.⟧  →   up call to do something about⟪ it⟫.⏎⏎  (0.63, h15)
-  contains proper references for that claim against Gandhi⟦.⟧  →   standards. And past is irrelevant⟪ anyway⟫ to  (0.23, h15)
- , but that's no logic at all⟦.⟧  →  Canadian soil" once and for⟪ all⟫?  (0.34, h15)
-  left field (when Ramirez leaves next year⟦)⟧  →  ung Hu would be better right⟪ now⟫.⏎⏎  (0.32, h15)
-  in particular, help make a great cocktail⟦.⟧  →   doesn’t have to be this⟪ way⟫!  (0.33, h15)
-  only about 100 species and several hybrids⟦.⟧  →   that set them apart from each⟪ other⟫ and  (0.65, h15)

#### L14 kv7 c120 (head h14) — work 0.023, rate 0.128 | cos(k, init)=0.35, cos(q, init)=0.60, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  HM ·  JUL ·  Sharks ·  PG ·  Glam ·  Đ ·  Shark ·  TOK  *(init:  elf · Florida ·  Oracle ·  Elves ·  blackjack)*
- `key S_z`:  Tec ·  TOK · Pat · Dom ·  Px ·  GG · Gate · .Mock  *(init:  firefox ·  ELF ·  blackjack ·  Elves ·  flatten)*
- `key R`: /N · /M · /S · -P · /G · /P · /OR · /L  *(init:  mismo · pedia · rames · /OR ·  mur)*
- `key R_z`: /M · /N · -P · -Al · -O · /G · -G · /P  *(init:  mur · _ENCODING · _OK ·  mismo · _RO)*
- `query S`:  freaking ·  totally ·  wholly ·  largely ·  downright ·  blatantly ·  arguably ·  solely  *(init:  freaking ·  questionable ·  supposedly ·  hopefully ·  allegedly)*
- `query S_z`:  beside ·  totally ·  totaling ·  Totally ·  mote ·  Want ·  builtin ·  oi  *(init:  hairstyle ·  nominate ·  misconception ·  controversy · pause)*
- `query R`: oogle ·  Bravo · olar · amen ·  CreateTable · prite · Cmd · dart  *(init: 中国 · ———— · puts · .facebook ·  the)*
- `query R_z`:  CreateTable ·  Bravo · olar · Cmd · oogle · prite ·  WoW ·  PlayStation  *(init: puts · 中国 · imu ·  Python · gis)*

**Top keys:**

- . They ⏎      hope that one day, the⟪ QB⟫.EXE
-  one looks clearly different.⏎⏎He must be from the⟪ Leader⟫ class.
-  song that IS tied to the series and is about⟪ Rock⟫ Lee (
- ishly and achieve great heights beyond imagination. Tru⟪ Def⟫ and Trev
-  roar⏎A few black feathers landed on top of⟪ Vent⟫us,
-  quarter I pointed out the biggest difference between EA and⟪ Activ⟫ision.
-  primates and rabbits have suggested the feasibility of an⟪ Binary⟫ trading brokers
-  involving stolen personal and financial data with British Airways (⟪BA⟫) affected

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , not least for South East Asia,⟦ which⟧  →   Us china trade war start.⏎⏎⟪Us⟫ china  (0.40, h14)
-  on my own. Endorsements have⟦ become⟧  →   way to appreciate the value of⟪ End⟫orse  (0.40, h14)
-  Through blockchain technology, and with Artificial Intelligence⟦,⟧  →  wood.⏎⏎⏎2. What is⟪ Pre⟫search  (0.46, h14)
-  increasing the amount of production. The initial⟦ costs⟧  →   being acquired by a larger company⟪.G⟫u  (0.19, h14)
-  Bobby Kotick ponied up huge money⟦ to⟧  →   the biggest difference between EA and⟪ Activ⟫ision  (0.12, h14)
-  about LET, pleaded that he⏎    ⟦ enjoyed⟧  →   the community how they feel on⟪ LET⟫,  (0.27, h14)

