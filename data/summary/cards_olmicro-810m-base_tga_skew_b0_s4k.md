# Stage 4 Unit Cards: allenai/olmicro-810m-base — `tga_skew_b0_s4k`

Frozen pre-norm SiLU DGA (NoPE), 64 held-out DCLM docs. Each featured unit shows its S-lens & R-lens weight reads (trained vs. ICA init, with cosines in the residual metric), its top key firings `⟪ ⟫`, and its top attention events `⟦query⟧ → ⟪key⟫`.

## Per-layer population summary (student forward pass)

| layer | firing rate (z > b) | key PR | work PR |
|---|---:|---:|---:|
| L4 | 0.495 | 16.9 | 24.3 |
| L9 | 0.491 | 16.9 | 21.6 |
| L14 | 0.494 | 18.0 | 24.4 |

## Featured units (top by work share per KV head)

### L4 kv0

#### L4 kv0 c127 (head h1) — work 0.027, rate 0.443 | cos(k, init)=0.04, cos(q, init)=-0.01, cos(k, q)=-0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  the · ']},\n · "}\n\n · \']", · "}),\n · The · ):- · ])),  *(init: bel · -bel · implementation · Bel ·  invasion)*
- `key S_z`: . · , · .\n · pps · .parametrize · .\n\n · \n · \n\n  *(init: bel · -bel · bear ·  invasion · _act)*
- `key R`: fits ·  herself ·  myself ·  ourselves ·  half · indsight ·  nothing ·  pity  *(init: 动 · int · uhn · ouncer · ante)*
- `key R_z`: fits ·  half ·  pity ·  nothing ·  clot · .) · indsight ·  cynical  *(init: 动 · int ·  breathing · -int · .respond)*
- `query S`:  understandably ·  innovate ·  bleak ·  strangely ·  oddly ·  blindly ·  suddenly ·  believable  *(init:  ltd · EI ·  Linda ·  ا · ,length)*
- `query S_z`:  understandably ·  blindly ·  innovate ·  bullied ·  believable ·  mundane ·  poking ·  obsessed  *(init:  ltd · EI · .el ·  ا · ับ)*
- `query R`:  Center · ness · .si ·  poll ·  centers ·  Centre · bro ·  center  *(init: aiser · uhn · iris · !? · Intro)*
- `query R_z`:  Center ·  Centre ·  avenues · perse · .si ·  Norris ·  tomato ·  poll  *(init: Intro · aiser ·  vic · Suite · !?)*

**Top keys:**

- . "You don't understand do you? And⟪ the⟫ world isn
-  now a $1.5 billion dollar franchise.⟪ The⟫ company just
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  the contents of the data structure that it protects.⟪ The⟫ global FS
-  in Atlanta and only two in St. Louis.⟪ The⟫ different counties
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  US is negotiating for a military base. Meanwhile,⟪ the⟫ US has
-  level — men who could think and act independently.⟪ The⟫ totalitarian system

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  keep her head down. At least there⟦ was⟧  →   head down. At least there⟪ was⟫ no  (0.47, h1)
-  investors thanked them (well, most⟦ of⟧  →   them (well, most⟪ of⟫ them  (0.71, h1)
- cock Jan 15 '13 at ⟦12⟧  →   15 '13 at ⟪12⟫:  (0.58, h1)
-  rooftop is so exhausted and you donor have⟦ the⟧  →   so exhausted and you donor have⟪ the⟫ means  (0.78, h1)
-  great at making user interfaces. I've⟦ been⟧  →   making user interfaces. I've⟪ been⟫ using  (0.30, h1)
-  is missing. You suspect stolen identity.⟦ You⟧  →  . You suspect stolen identity.⟪ You⟫ call  (0.07, h1)

#### L4 kv0 c48 (head h1) — work 0.015, rate 0.439 | cos(k, init)=0.56, cos(q, init)=0.76, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  JAN · \'")\n · >P · >} · Wa · UMAN · esis · )'\n  *(init: \n                    \n · Dating · ()})\n · ,…\n\n ·  ''\n\n)*
- `key S_z`: )</ · \'")\n · >} · qx · IED · xDA · '\\ ·  JAN  *(init: Dating · )</ · dest · \n                    \n ·  pts)*
- `key R`: nan · ney · ?\n\n\n\n · \r\n · '\r\n ·  His · dio · steen  *(init: ?\n · ?: · ?</ · ? · ?\r\n)*
- `key R_z`: nan · \r\n\r\n · ney ·  bytes ·  Arrays ·  alleges ·  Pl ·  Mage  *(init: ?\n · ? · ?: · ？ · ?q)*
- `query S`:  recently ·  soon ·  allegedly ·  arguably ·  weekend ·  Soon · uably · Soon  *(init:  world ·  understandably ·  somehow ·  disparate ·  recently)*
- `query S_z`:  hora ·  sidelines ·  hereby · uably · する ·  recently · requently · yet  *(init:  queer ·  somehow ·  backstory ·  spotlight ·  brainstorm)*
- `query R`: ustomed ·  pattern · il ·  patterns ·  town · -pattern · /check · pla  *(init: il ·  (“ ·  “ · ’s ·  soit)*
- `query R_z`: ustomed ·  а · /check · CHECK ·  sä ·  pattern · <link ·  patterns  *(init: il · favicon · IL ·  Meer ·  soit)*

**Top keys:**

-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
- Y⏎Site Menu ▼⏎⏎Crimes Against⟪ Tour⟫ists⏎⏎
- Saturday, November 8, 2014⏎⏎⟪S⟫isterhood
-  Duct ¦ Endoscopic Salivary Surgery ¦⟪ Sal⟫ivary
-     5020 Bergen⏎⏎proteome ⟪d⟫ynamics and
-  are on⏎⏎What's Happening⏎⏎The Biggest⟪ Stories⟫ Of The
-  a location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎⟪Donald⟫ Sterling,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . ⏎⏎My group is interested in⟦ how⟧  →   and control of proteostasis⟪⏎⏎⟫Each  (0.49, h1)
-  for black holes of stellar mass or greater⟦.⏎⟧  →   2011⏎⏎Black Hole⟪⏎⏎⟫A  (0.33, h0)
-  fisheries and farmed seafood, etc.⏎⏎⟦ha⟧  →   seafood⏎⏎The Local Catch:⟪ Ha⟫ag  (0.30, h1)
-  would continue to prioritize cybersecurity and data privacy⟦.⏎⏎⟧  →  Cyber Security⟪ -⟫ De  (0.13, h1)
-  otherwise it looks comical - and II⟦4⟧  →  8⏎⏎Why Indian Idol ⟪4⟫ is  (0.82, h1)
-  justice. This is what the police represent⟦.⏎⏎⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.27, h0)

#### L4 kv0 c77 (head h1) — work 0.015, rate 0.446 | cos(k, init)=0.67, cos(q, init)=0.80, cos(k, q)=+0.75

**Lens reads (trained; init in parentheses):**

- `key S`:  disasters ·  damage ·  Damage ·  damaged ·  violence ·  dangerous ·  disastrous ·  outraged  *(init:  shootings ·  destruction ·  collisions ·  disasters ·  massacre)*
- `key S_z`:  Damage ·  riots ·  foul ·  outraged ·  disasters ·  Violence ·  abusive ·  damage  *(init:  shootings ·  bombings ·  destruction ·  massacre ·  accidents)*
- `key R`:  severity ·  inflicted ·  perpetrated ·  victims ·  Severity ·  damaging ·  retaliation · severity  *(init:  inflicted ·  retaliation ·  severity ·  retali ·  damaging)*
- `key R_z`:  inflicted ·  victims ·  perpetrated ·  severity ·  caused · severity ·  victim ·  retaliation  *(init:  inflicted ·  perpetrated ·  retaliation ·  destroying ·  killing)*
- `query S`:  violence ·  terrible ·  horrific ·  injury ·  dangerous ·  violent ·  threats ·  nasty  *(init:  violent ·  violence ·  brutality ·  dangerous ·  violently)*
- `query S_z`:  violence ·  injury ·  terrible ·  threats ·  violent ·  injuries ·  Injury ·  terrorism  *(init:  violent ·  violence ·  brutality ·  violently ·  attacks)*
- `query R`:  severity ·  damaging ·  inflicted ·  perpetrated ·  inflict · Severity ·  Severity ·  damages  *(init:  inflicted ·  inflict ·  perpetrated ·  damaging ·  severity)*
- `query R_z`:  inflicted ·  perpetrated ·  damaging ·  severity ·  inflict ·  severe ·  devastating ·  Severity  *(init:  inflicted ·  perpetrated ·  inflict ·  damaging ·  devastating)*

**Top keys:**

-  breaches continued unabated to make headlines and causing widespread⟪ damages⟫ to enterprises
-  the theft to the police.⏎⏎Your car window is⟪ smashed⟫ and someone
-  it can be thrust into these bony structures causing⟪ injury⟫.⏎⏎Types
- .⏎⏎The Gandhi I knew would have said that sexually⟪ assaulted⟫ females should
- loys hormones, antibiotics and aquatic biocides that⟪ damage⟫ local ecosystems
-  as tourists’ numbers grow, so too can local⟪ hostility⟫ toward tourists
-  different segments of the rooftop is exceptionally proposed if the⟪ harm⟫ is not
-  will always state that the risk of someone getting food⟪ poisoning⟫, or

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of the rooftop is exceptionally proposed if the⟦ harm⟧  →   rooftop is exceptionally proposed if the⟪ harm⟫ is  (0.69, h1)
-  (1 in 1,000),⟦ storm⟧  →   in 1,000),⟪ storm⟫-related  (0.98, h1)
- Contusion or Concussion⏎⏎A cont⟦usion⟧  →   or Concussion⏎⏎A cont⟪usion⟫ or  (0.39, h1)
-  the police.⏎⏎Your car window is smashed⟦ and⟧  →   police.⏎⏎Your car window is⟪ smashed⟫ and  (0.55, h1)
-  social games, and EA took the axe⟦ to⟧  →  , and EA took the axe⟪ to⟫ a  (0.61, h1)
-  two weeks when their website and Apps suffered⟦ the⟧  →   September, attackers exploited a security⟪ flaw⟫ in  (0.09, h1)

#### L4 kv0 c3 (head h1) — work 0.014, rate 0.448 | cos(k, init)=0.43, cos(q, init)=0.66, cos(k, q)=+0.58

**Lens reads (trained; init in parentheses):**

- `key S`:  Archive ·  archives ·  ^^ ·  Links ·  Wrap · boxed · _svg · .svg  *(init:  Links ·  webpage ·  archives · "/>\n\n ·  posts)*
- `key S_z`:  ^^ · boxed · #region · ログ · ++++++++++++++++ · ———————————————— · allery · 글  *(init:  Links ·  posts · .svg · blings · .sun)*
- `key R`: :\n\n\n · \n\n\n\n\n\n\n ·  tras · tram · urls · reas · :\n\n\n\n · -summary  *(init: associ · :// · ORG ·  past · :\n\n\n\n)*
- `key R_z`:  tras · min ·  Nex ·  trans · urls · \n\n\n\n\n\n\n · trans ·  summaries  *(init: associ · ORG ·  Best · Truth ·  directly)*
- `query S`:  archives ·  Archive · MainThread ·  hiatus · boxed ·  community · _embed ·  artikel  *(init:  blog ·  Artikel ·  article ·  URLs ·  artikel)*
- `query S_z`: MainThread · boxed ·  artikel · <!-- ·  Artikel ·  ¦_¦ · .removeChild · _^  *(init:  Artikel ·  blog ·  artikel · -( · -article)*
- `query R`:  Pages ·  Comments · Pages · strap ·  pages · -pages ·  Contributor · beit  *(init: /article · dad · /template · -comments ·  article)*
- `query R_z`:  Comments ·  Pages · Pages · -pages ·  pages · beit ·  Page ·  disagreement  *(init: -comments · /template · /article ·  RSS · .Page)*

**Top keys:**

-  there. Rather than hide it away, I'm⟪ including⟫ rebutt
-  Pfeiffer’s text are sections added by the⟪ editor⟫ to define
-  at the top of this page. I've repost⟪ed⟫ it below
- ⏎⏎⏎  • Nichole (DirrtyH⟪)⏎⟫    
-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
-  has a challenge out to which I actually want to⟪ post⟫ a response
- ing/⏎⏎Other suggestions?⏎⏎share¦improve this⟪ question⟫⏎Care
- .⏎⏎Thanks in advanced!!⏎⏎share¦improve this⟪ question⟫⏎⏎9

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you need, at what frequency.⏎⏎share⟦¦⟧  →  ing/⏎⏎Other suggestions?⏎⏎share⟪¦⟫im  (0.43, h1)
-  this page. I've reposted it⟦ below⟧  →  . I've reposted it⟪ below⟫.⏎⏎  (0.84, h1)
-  VPN connection.⏎⏎share¦improve this⟦ answer⟧  →  .)⏎⏎share¦improve this⟪ answer⟫⏎⏎  (0.38, h1)
-  you, Indian Idol!⏎⏎⏎megan said⟦...⏎⏎⟧  →   Indian Idol!⏎⏎⏎megan said⟪...⏎⏎⟫i  (0.73, h1)
- , you'll find more options.⏎⏎share⟦¦⟧  →   without any data loss.⏎⏎share⟪¦⟫im  (0.49, h1)
- ative Studies⏎Culture · List of Topics⟦⏎⏎⟧  →   · Meditation⏎⏎Part of a⟪ series⟫ on  (0.31, h1)

### L4 kv1

#### L4 kv1 c25 (head h3) — work 0.032, rate 0.388 | cos(k, init)=0.53, cos(q, init)=0.78, cos(k, q)=-0.00

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe ·  the ·  largely · nThe ·  substantive ·  \u200b\u200b ·  apparently ·  The  *(init:  The · nThe ·  the · The · tbody)*
- `key S_z`:  \u200b\u200b · \u200b\u200b · MESS · From · tbody · beit ·  substantive · ================================================================  *(init:  the ·  The · The · the ·  a)*
- `key R`:  slightest · oretical · ARB · venge ·  suf ·  PORT · CUS ·  same  *(init: oretical · icia ·  newIndex ·  past ·  what)*
- `key R_z`: —we ·  too ·  ¦= ·  slightest ·  congr · —is ·  CBC ·  tangent  *(init: oretical ·  newIndex ·  what ·  theoretical · icia)*
- `query S`: \tbr ·  retail · \tpart ·  internally ·  migrants ·  TW ·  indoors ·  internal  *(init:  regional ·  small ·  narrow ·  Small ·  SMALL)*
- `query S_z`: \tbr ·  Guil · _FR · _val · _MAN · ,date ·  Inn · \tpart  *(init:  small ·  span ·  plac ·  panc ·  bon)*
- `query R`:  and · , · 's · -sub ·  to · -rich · -based · -type  *(init:  this ·  and ·  either · -sub · -level)*
- `query R_z`:  and · , · -sub ·  to · 's · -rich · -based · -type  *(init:  this ·  and · -sub · /b ·  either)*

**Top keys:**

-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  take to address the problem and to evaluate responses.⟪ The⟫ guide addresses
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  manufacturing approach could sell similar products at lower prices.⏎⏎⟪In⟫ addition,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎Powerd by University at Albany,⟦ SUN⟧  →  ⟪201⟫5  (0.85, h3)
- ! Here We Go! Rock Lee/O⟦ton⟧  →  ⟪K⟫ur  (0.70, h3)
-  by a lack of Vitamin B3 (⟦ni⟧  →  ⟪Thursday⟫,  (0.48, h3)
-  major players such as Speedway, Hess,⟦ Sun⟧  →  ⟪What⟫ Are  (0.77, h3)
- amatha (Sanskrit; also⟦ orth⟧  →  ⟪Psych⟫ology  (0.66, h3)
-  caused by hormones, which act over the⟦ plac⟧  →  ⟪G⟫yn  (0.75, h3)

#### L4 kv1 c9 (head h3) — work 0.018, rate 0.428 | cos(k, init)=0.62, cos(q, init)=0.70, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`: .\n\n\n\n\n · )\n\n\n · "\n\n\n · }\n\n\n\n · }\n\n\n ·  ).\n\n · .\n\n\n ·  🙂\n\n  *(init: '\n\n\n\n · )\n\n\n\n · \n\n\n\n · ?\n\n\n · ()\n\n\n\n)*
- `key S_z`: .\n\n\n\n\n ·  []\n\n\n · )\n\n\n · 。\n\n · "\n\n\n · >\n\n\n\n · \n\n\n · \u200b\n\n  *(init: ()\n\n\n\n · \r\n\r\n\r\n · ?\n\n\n · \n\n\n · \n\n\n\n)*
- `key R`: weis ·  Contributor ·  también ·  Student · oj · .le · eward ·  intelig  *(init: weis · :</ · adays · ]</ · atomy)*
- `key R_z`: weis ·  intelig ·  Anch ·  Employee · .le ·  Contributor ·  también · )¦(  *(init: weis · AGEMENT · :</ · .le · :**)*
- `query S`:  [])\n\n · =""/>\n · "/>\n ·  []\n\n ·  ''\n\n ·  ;)\n\n · ?\n\n\n\n · ♪\n\n  *(init: (txt ·  🙂\n\n ·  stares ·  Sting ·  Zack)*
- `query S_z`: "/>\n · =""/>\n ·  []\n\n ·  :]\n ·  [])\n\n ·  }]\n ·  []\n · ?\n\n\n\n  *(init: ::\n\n · (txt · \t \n ·  Stokes ·  decis)*
- `query R`:  These · : · ront ·  ** ·  Bio · - · These · еб  *(init: ette · еб · ifier · ified · ombies)*
- `query R_z`:  These · Although ·  Bio · - · These ·  Although · Bio · :  *(init: Min · The ·  Ultra · ombies · ifier)*

**Top keys:**

-  Tiny House⏎⏎Photo courtesy of Chris Tack⏎⏎⟪1⟫) You
- ⏎⏎Factors Contributing to Crimes Against Tourists⏎⏎⏎⟪Tour⟫ism is
-  him from the barbaric deviation of his philosophy.⏎⏎⏎⟪an⟫ilkur
- um and the brain stem(diancephalon).⏎⏎⟪The⟫ cortex is
-  want us to explain first that they are cryptocurrencies.⏎⏎⟪1⟫. What
-  about sustainable fisheries and farmed seafood, etc.⏎⏎⟪ha⟫agand
-  to know when determining the value of your company.⏎⏎⟪1⟫. D
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  The patient gradually progresses toward dementia and paralysis⟦.⏎⏎⟧  →   deprivation⏎Heavy metal toxicity⏎⏎⟪Less⟫ Well  (0.48, h3)
- , heart rate, consciousness and alertness⟦.⏎⏎⟧  →   copying, drawing and rhythm.⏎⏎⟪The⟫ frontal  (0.26, h3)
-  is a healthy way for your writing process⟦.⏎⏎⟧  →   to communicate on mutual ground.⏎⏎⟪Pre⟫under  (0.25, h3)
- 2. Being broke is no joke haha⟦⏎⟧  →   read I've been reading.⏎⟪4⟫.  (0.44, h3)
-  she needed to get down and hopefully out⟦.⏎⟧  →   close the door behind her.⏎⟪Think⟫.  (0.50, h3)
-  and all the things she got to do⟦!⏎⏎⟧  →   all her friends from school!⏎⏎⟪Get⟫tin  (0.52, h3)

#### L4 kv1 c109 (head h2) — work 0.013, rate 0.512 | cos(k, init)=0.08, cos(q, init)=0.19, cos(k, q)=+0.46

**Lens reads (trained; init in parentheses):**

- `key S`: ANTE · inear · _THREADS · _parallel · 円 · losures · oric · .SP  *(init: &A · -art · -good · -call · _don)*
- `key S_z`: ANTE · _THREADS · losures · inear · oric · .norm · 円 · _parallel  *(init: &A · _don · -art · -call · InThe)*
- `key R`:  when ·  either · .\n\n · .)\n\n ·  everyone · ressing ·  M · erek  *(init: tractor ·  feet · /-- · ust ·  required)*
- `key R_z`:  when · .)\n\n · ressing ·  it · .\n\n ·  everyone ·  either · erek  *(init:  feet · tractor · (Z ·  required · ust)*
- `query S`:  strength ·  doll ·  relates ·  Strength ·  treasure ·  person ·  technique ·  blob  *(init:  bad ·  short ·  Short ·  Low ·  votre)*
- `query S_z`:  Escort ·  strength ·  Strength ·  Raid ·  SIGNAL ·  doll ·  villain ·  blacks  *(init:  middle ·  Low ·  votre ·  pro ·  ex)*
- `query R`:  on ·  from · ... ·  here ·  against ·  all ·  somewhere ·  you  *(init:  ...\n\n ·  [...]\n\n ·  yet ·  \n\n\n · ième)*
- `query R_z`:  on ·  from ·  all · ... ·  like ·  of ·  against ·  somewhere  *(init:  aids · ième · .GetData ·  ...\n\n · zed)*

**Top keys:**

-  night, BUT A COMMAND. YES, A COMMAND⟪!⟫ An evil
- () still needs to acquire the global FSNamesystem⟪ lock⟫ because it
-  with such men; thanks to modern methods of communication⟪,⟫ it is
- , James Loney is a pretty good defensive first⟪ baseman⟫, and
-  is going to be disrupted under the Uranus transit⟪.⟫ Therefore a
-  one-meter-square solar panel could provide enough direct current⟪ (⟫DC),
- ademic literature review⏎  • Show author(s)⟪ (⟫2022
- , lethargy, deteriorated hygiene emotional instability⟪,⟫ depression,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  modern technical development can dispense with such⟦ men⟧  →   at the lowest level — men⟪ who⟫ could  (0.64, h3)
-  them to be gone for good... Do⟦ you⟧  →   it concerns me? Do you⟪ really⟫ want  (0.44, h3)
-  imbalance⏎Leucine, histidine⟦ imbalance⟧  →  ysis therapy⏎Serotonin imbalance⟪⏎⟫Le  (0.83, h3)
-  or slipping (1 in 6,⟦500⟧  →  1 in 1,000⟪),⟫ storm  (0.13, h2)
- -governmental agencies.⏎⏎And if they aren⟦'t⟧  →  't, the team isn't⟪,⟫ and  (0.45, h3)
-  flow and past results. Different earnings-based⟦ approaches⟧  →   business.⏎⏎Earnings-based methods⟪⏎⏎⟫These  (0.19, h2)

#### L4 kv1 c55 (head h2) — work 0.013, rate 0.436 | cos(k, init)=0.53, cos(q, init)=0.76, cos(k, q)=+0.53

**Lens reads (trained; init in parentheses):**

- `key S`: Pix · banner · Blog ·  HuffPost · Featured ·  Stories ·  Please · .abspath  *(init: edited ·  moderator · Additional · _EDIT ·  Additional)*
- `key S_z`: ibraries · .abspath · jom · Featured · NOWLED · GMT · >>>>>>> · banner  *(init: edited ·  moderator · embros · _resolution ·  Cartoon)*
- `key R`: :\n\n\n · ambda · ife ·  accrued ·  Prairie ·  perpetual · oru ·  Sug  *(init: wa · a ·  reality · middleware · wort)*
- `key R_z`:  Proposition ·  accrued · rangle · .\n\n\n\n\n\n\n\n\n\n · Nam · cargo ·  touches ·  Prairie  *(init: wa ·  reality · a ·  societal · .Name)*
- `query S`:  hiatus ·  rant ·  deserves ·  hopefully ·  NEWS ·  Please ·  angst · Want  *(init:  yesterday ·  NEWS ·  today ·  Award ·  NOW)*
- `query S_z`: Want · ongs · REV · WG ·  hiatus ·  Died · onder ·  Rated  *(init: .News ·  NEWS · IGHLIGHT ·  Award · ournal)*
- `query R`: pective · pec ·  ¦\n\n · Pages · Powered ·  parte ·  "... ·  molded  *(init: : · ’: ·  Post · pective · ':)*
- `query R_z`: pective ·  molded ·  ¦\n\n ·  FR · pec · Pages · Powered ·  parte  *(init: : ·  molded ·  Lex · :* · pective)*

**Top keys:**

-  2013) - News -⏎Switch Lights⏎⏎⟪The⟫ lights are
- 29, 2019, last accessed July ⟪7⟫, 
- : Bug⏎    • Status: Closed⏎   ⟪ •⟫ Priority:
-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
- , and Other Things People Don't Get⏎⏎By⟪ William⟫ Peacock
- :Maple Leaf Hell⏎⏎12,202pages⟪ on⟫⏎this
- 211 Oct / Nov 2009⏎⏎Pin It⟪⏎⏎⟫FRFI
- . Emerg Infect Dis. 2007;⟪13⟫(3

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- -forecasting/⏎⏎Other suggestions?⏎⏎share⟦¦⟧  →  ing/⏎⏎Other suggestions?⏎⏎share⟪¦⟫im  (0.71, h2)
-  that Server.⏎⏎Thanks in advanced!!⏎⏎share⟦¦⟧  →  .⏎⏎Thanks in advanced!!⏎⏎share⟪¦⟫im  (0.74, h2)
-  article as:"Communication and Individual Perception,"⟦ in⟧  →   Perception⏎⏎Cite this article⟪ as⟫:"  (0.47, h2)
- 2013) - News -⏎Switch Lights⟦⏎⏎⟧  →  3) - News -⏎Switch⟪ Lights⟫⏎⏎  (0.83, h2)
-  Closed⏎    • Priority: Major⏎⟦   ⟧  →   • Status: Closed⏎   ⟪ •⟫ Priority  (0.51, h3)
- ? Would soy balance me out?⏎no⟦ reactions⟧  →   soy balance me out?⏎no⟪ reactions⟫⏎⏎  (0.66, h2)

### L4 kv2

#### L4 kv2 c88 (head h4) — work 0.031, rate 0.423 | cos(k, init)=0.77, cos(q, init)=0.93, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`: \n  \n ·  ();\n · `;\n · 。\n · };\n\n · ，\n · `;\n\n · }\r\n\r\n  *(init: )\n\n\n\n · "};\n\n · .\n\n\n\n · \n\n\n\n · };\n\n)*
- `key S_z`: `;\n · ，\n ·  ();\n · \n  \n · `;\n\n ·  };\n ·     \n · }`;\n  *(init: \n  \n · `\r\n · .`);\n · }`;\n · >;\n)*
- `key R`: \xa0 · \xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0 · kar ·  Naturally · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0\xa0 ·  \xa0 \xa0  *(init:  Sofa ·  Thumbnails · ruz · Remark ·  \xa0 \xa0)*
- `key R_z`:  Naturally · kar ·  Therefore ·  \\\n\n · Therefore ·  Desmond ·  Obviously · ].\n\n  *(init: Remark ·  Naturally · ]\n\n ·  yok ·  Remark)*
- `query S`: \n                \n · \t   \n · [\n · __))\n ·           \r\n · \n            \n · \t\t\t\n ·    \r\n  *(init: \t   \n · \n                \n ·           \r\n · \t\t\n\t\t\n · \t\t\t\n)*
- `query S_z`: \n                \n · [\n ·           \r\n · \n            \n · (),\r\n ·                 \r\n · (\r\n ·                 \n  *(init:                 \r\n · \t\t\t\t\r\n ·           \r\n · \t\t\t\t\t\t\t\n · \n                \n)*
- `query R`:  yourselves ·  Your ·  yourself · Your · alle ·  Outputs · .ud ·  Output  *(init: alle ·  Your ·  yourselves · LEAN ·  Outputs)*
- `query R_z`: 91 · .ud ·  Your ·  nickel ·  Outputs ·  Output · Your ·  [\n\n  *(init: 91 · alle ·  nickel · LEAN · .pan)*

**Top keys:**

- ceptions that cause schizophrenia is shown in the table below⟪.⏎⏎⟫Causes
-  facts about sustainable fisheries and farmed seafood, etc⟪.⏎⏎⟫haag
-  health, however, can cause serious complexes in males⟪.⏎⏎⟫deca
-  to be that person they look up to". ⟪⏎⏎⟫Tru
-  They have been dubbed “the natural Clomid,”⟪⏎⟫    As
-  save him from the barbaric deviation of his philosophy⟪.⏎⏎⏎⟫anilk
-  to disagree,' settling their differences as friends and allies⟪.⏎⏎⟫    At
-  a result, our perceptions are clouded by expectations⟪.⏎⏎⟫The customary

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  center of the flower that holds the pollen⟦.⏎⏎⏎⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.48, h4)
-  been dubbed “the natural Clomid,”⟦⏎⟧  →   “the natural Clomid,”⟪⏎⟫     (0.87, h5)
-  and the companies direct costs would decrease significantly⟦.⏎⏎⟧  →   companies direct costs would decrease significantly⟪.⏎⏎⟫Overall  (0.38, h5)
-  S. needs China more than vice versa⟦.⏎⏎⟧  →   needs China more than vice versa⟪.⏎⏎⟫Timeline  (0.67, h5)
-  about how to earn cryptocurrencies, firewood⟦.⏎⏎⏎⟧  →   to earn cryptocurrencies, firewood⟪.⏎⏎⏎⟫2  (0.95, h4)
-  from the barbaric deviation of his philosophy⟦.⏎⏎⏎⟧  →   barbaric deviation of his philosophy⟪.⏎⏎⏎⟫an  (0.96, h4)

#### L4 kv2 c34 (head h4) — work 0.023, rate 0.520 | cos(k, init)=0.38, cos(q, init)=0.19, cos(k, q)=+0.41

**Lens reads (trained; init in parentheses):**

- `key S`:  primarily ·  guys ·  understandably ·  predictable ·  kinds ·  simplicity ·  greet · identify  *(init:  restriction ·  restrictive · 399 · Endpoint ·  methodologies)*
- `key S_z`:  serve ·  serving ·  outfit · identify ·  grip ·  serves ·  package · status  *(init:  restrictive ·  restriction ·  Borders · 399 · Disposition)*
- `key R`: zech ·  \n \n · iare · iddleware · .ua · alth · atrice ·  manoe  *(init:  measles ·  mee · combe · IFE · LIN)*
- `key R_z`: _pat · iare · zech ·  \n \n ·  Package · 662 · _POINTER ·  β  *(init:  measles · LIN · afari ·  mee · combe)*
- `query S`: ”). · ')\r\n · ')\r\n\r\n · "))\n\n · ")\r\n · :");\n · */\n\n · ");\n\n\n  *(init:  creek · _Address ·  Nurse ·  Connie ·  cla)*
- `query S_z`: ”). · ')\r\n · :");\n · ')\n · /'. · ")\r\n · )?\n\n · ");\n  *(init: >@ · _Address ·  creek · .sg ·  Connie)*
- `query R`: istrator · obble · ynchronously · adol · urgeon · ench · enburg · LineEdit  *(init: exclusive · lecture · shared · und · essential)*
- `query R_z`: LineEdit · istrator · obble · Utility · ynchronously ·  cocci · oenix ·  Mim  *(init: exclusive · lecture · essential · GetValue · _port)*

**Top keys:**

-  of ⏎      time. The mentioning of the command⟪ sends⟫ shivers
-  nice knowing you guys" i cough before ending the⟪ call⟫. "
-  take si and what dosage?⏎⏎I have really long⟪ cycles⟫ at the
- I'm not sure what you mean by 'PHP⟪ Email⟫ Migration',
- : Gupta et al. raise important issues regarding molecular⟪ profiling⟫ as an
-  Each location features a schedule and score board that showcase⟪ local⟫ high school
- )⏎⏎New research is quantifying the rate at which⟪ intense⟫ summer heat
- . Truman extended recognition to the new state. This⟪ act⟫ marked the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  materials to sort it out. In the⟦ event⟧  →   sort it out. In the⟪ event⟫ that  (0.59, h5)
- ⏎⏎9 Answers 9⏎⏎up vote⟦ ⟧  →   Answers 9⏎⏎up vote⟪ ⟫2  (0.57, h5)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  , TX -- (SBW⟪IRE⟫)  (0.86, h4)
-  choice should slide off like water off a⟦ duck⟧  →   slide off like water off a⟪ duck⟫'s  (0.72, h5)
- , “it expects what never was and⟦ never⟧  →  it expects what never was and⟪ never⟫ will  (0.25, h5)
-  any data loss.⏎⏎share¦improve⟦ this⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (0.74, h4)

#### L4 kv2 c40 (head h5) — work 0.019, rate 0.487 | cos(k, init)=0.39, cos(q, init)=0.49, cos(k, q)=+0.37

**Lens reads (trained; init in parentheses):**

- `key S`:  })\n\n\n · ANTE ·  ^= · "}\n\n ·  ----------------------------------------------------------------------\n · ')])\n · ...">\n · ерж  *(init: ")} · )'],\n · tbody · ！」 · ")},\n)*
- `key S_z`: ANTE ·  ^= · ерж · .parametrize · loo · _BLOCKS · _pll · pps  *(init: tbody ·  the · The ·  The · ']],)*
- `key R`: ressing ·  herself · dig · erved · .)\n\n ·  eff · .) ·  fool  *(init: _REAL · OID · urret · [:] · _truth)*
- `key R_z`: ressing · .)\n\n · dig · .) ·  eff ·  Pitt · prisingly ·  sl  *(init: _REAL ·  Crystal · _truth ·  Far · [:])*
- `query S`:  freaking ·  weird ·  soon ·  hope ·  indie ·  abound ·  hopefully ·  sparkle  *(init:  spacious ·  mature ·  moist ·  majestic ·  Europe)*
- `query S_z`:  freaking ·  Indy ·  daring ·  brav ·  Possible ·  Lightweight ·  ripple ·  oasis  *(init:  moist ·  spacious ·  butto ·  larg ·  stout)*
- `query R`:  telling ·  labor ·  it ·  centers ·  tells ·  saying ·  tell ·  com  *(init: -based ·  and · -rich · ely · -edge)*
- `query R_z`:  telling ·  it ·  tells · 610 ·  tell ·  com · cribed ·  says  *(init: -based · -rich · -only ·  and · ely)*

**Top keys:**

-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  level — men who could think and act independently.⟪ The⟫ totalitarian system
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  in Atlanta and only two in St. Louis.⟪ The⟫ different counties
-  and go over and talk and what not, in⟪ the⟫ middle of
-  now a $1.5 billion dollar franchise.⟪ The⟫ company just
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are
-  the contents of the data structure that it protects.⟪ The⟫ global FS

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  if a doctor examines you (apart⟦ from⟧  →   doctor examines you (apart⟪ from⟫ some  (0.71, h5)
-  possible to mechanize the lower leadership.⟦ As⟧  →   one man. . . .⟪ Earlier⟫ dict  (0.13, h5)
-  bitter which he showed he was, was⟦ a⟧  →   which he showed he was,⟪ was⟫ a  (0.38, h4)
- gs., 67Kgs., ⟦42⟧  →   78 Kgs., ⟪43⟫ K  (0.27, h5)
-  them (well, most of them⟦ did⟧  →   billion dollar franchise. The company⟪ just⟫ lever  (0.12, h5)
-  secure of all options -- I could be⟦ wrong⟧  →   all options -- I could be⟪ wrong⟫,  (0.30, h5)

#### L4 kv2 c114 (head h4) — work 0.017, rate 0.423 | cos(k, init)=0.53, cos(q, init)=0.77, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`: -other · /projects ·  NOW · Thread ·  amidst ·  Til · atch · Grad  *(init: /[ ·  Balt ·  uint ·  Sem · occup)*
- `key S_z`: pleted · /projects · یر · atch · _issues · -other · --[ · '\\  *(init: /[ · pleted · theses · --[ · \text)*
- `key R`: ?\n\n\n · ?\n\n\n\n ·  —\n\n ·  cis · fit ·  #: · ako · )?$  *(init: ITER · iter ·  eta · Alchemy · ức)*
- `key R_z`:  cis · pricing · )?$ ·  Coaching · hei · fit ·  Encryption · -info  *(init: ITER · ]\r\n · Gem ·  vestib · mu)*
- `query S`:  looming ·  Soon ·  wisely ·  crumbling ·  soon · Soon ·  chic ·  injustice  *(init:  injustice ·  Soon · Soon ·  soon ·  precious)*
- `query S_z`: conde · atching · éal · raise ·  fleece · _vis · iert · lad  *(init: \xading · uably ·  viele · session ·  glance)*
- `query R`: alle · ideo · }¦ ·  ¦ · bi ·  Regular · ¦ · ile  *(init:  colour · \n ·  mould · archive · äll)*
- `query R_z`: alle · (xpath · }¦ ·  ¦ · ideo · bi · BI · -  *(init: paring ·  mould · _norm · äll ·  și)*

**Top keys:**

-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
- ” is the Most Ridiculous Thing I’ve⟪ ⟫Heard
-  OR⏎⏎Center for Problem-Oriented Policing⟪⏎⏎⟫Powerd
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
- 2012⏎⏎Gracen's 4th Birthday⟪!⏎⏎⟫On April
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- elle’ tale of first love is hard to resist⟪⏎⏎⟫Gabri
-  HADOOP-1269⏎⏎DFS Scalability⟪:⟫ namen

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  thank you, Indian Idol!⏎⏎⏎megan⟦ said⟧  →  , Indian Idol!⏎⏎⏎megan⟪ said⟫...⏎⏎  (0.30, h4)
-  would continue to prioritize cybersecurity and data privacy⟦.⏎⏎⟧  →  rief of Year 2018⟪⏎⏎⟫As  (0.47, h4)
-  for black holes of stellar mass or greater⟦.⏎⟧  →   2011⏎⏎Black Hole⟪⏎⏎⟫A  (0.45, h4)
- ' skills with a simple click, seems⟦ too⟧  →   For LinkedIn's Endorsements⟪⏎⏎⟫David  (0.54, h4)
-  from the proteostasis failure. ⟦⏎⏎⟧  →   and control of proteostasis⟪⏎⏎⟫Each  (0.57, h4)
- . You call the police.⏎⏎We turn⟦ to⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.40, h4)

### L4 kv3

#### L4 kv3 c81 (head h7) — work 0.024, rate 0.399 | cos(k, init)=0.67, cos(q, init)=0.77, cos(k, q)=+0.34

**Lens reads (trained; init in parentheses):**

- `key S`: \n\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n · ######\n · ---</ · """\r\n · ####\n ·  🙂\n\n · \n\n\n\n\n\n\n\n\n\n  *(init: """\r\n\r\n · ":{\n · '''\r\n · )\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n\n)*
- `key S_z`: {% · ---</ · {\n · ={\n · ({\r\n · </ · PageIndex · ',{\n  *(init: ={ · ={{ · {% · -archive · /tags)*
- `key R`:  Disqus · else · sla ·  posts ·  repost ·  Articles · .lu ·  Proposed  *(init:  Disqus ·  Editorial · amble ·  ↑ ·  ↓)*
- `key R_z`:  Disqus ·  posts ·  moderators ·  repost · ¦null ·  weblog ·  Articles · *N  *(init:  Editorial ·  URLs · Prop · ]\n\n ·  Disqus)*
- `query S`:  derp ·  HERE ·  NEWS ·  votre ·  naar · \\s · Vous ·  NG  *(init:  🙂\n\n ·  HERE ·  Therefore ·  repost ·  Artikel)*
- `query S_z`: Showing ·  naar · \\s · Vous · _^ · 글 · MainThread · (QWidget  *(init:  HERE ·  Artikel · MainThread · _^ ·  naar)*
- `query R`: Discussion ·  Discussion ·  Latest ·  Discussions ·  Discuss ·  discussion · ? ·  roundup  *(init:  futuro ·  synopsis · -summary ·  myself · @)*
- `query R_z`: Discussion ·  Discussion ·  Discussions ·  Discuss ·  Latest ·  discusses ·  roundup ·  discussion  *(init:  futuro ·  Discuss · Discussion ·  discusses · @)*

**Top keys:**

-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
-  at Albany, SUNY⏎Site Menu ▼⟪⏎⏎⟫Crimes
- geny.onishchenko@uib.no⏎⟪ ⟫ • Phone
-  without any data loss.⏎⏎share¦improve this⟪ question⟫⏎⏎2
- .⏎⏎Thanks in advanced!!⏎⏎share¦improve this⟪ question⟫⏎⏎9
-  Integral · Esoteric · Meditation⏎⏎Part of a⟪ series⟫ on⏎⏎⏎
- ichia coli Cluster Evaluation⏎⏎Cite This Article⟪⏎⏎⏎⟫Highlight and
- ing/⏎⏎Other suggestions?⏎⏎share¦improve this⟪ question⟫⏎Care

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- -forecasting/⏎⏎Other suggestions?⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.75, h7)
-  if it was a production server.)⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.51, h7)
- , you'll find more options.⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.59, h7)
-  out?⏎no reactions⏎⏎comments (7⟦)⏎⏎⟧  →  no reactions⏎⏎comments (7⟪)⏎⏎⟫   (0.56, h7)
-  values, deep friendship and mutual respect.⏎⏎⏎⟦ ⟧  →   deep friendship and mutual respect.⏎⏎⏎⟪ ⟫ •  (0.81, h7)
- , such as calling foreign. will be⟦ updated⟧  →   as calling foreign. will be⟪ updated⟫ as  (0.47, h7)

#### L4 kv3 c61 (head h7) — work 0.023, rate 0.421 | cos(k, init)=0.45, cos(q, init)=0.74, cos(k, q)=-0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  the ·  The · __', · The · )'), · \']", · ']], · $",  *(init: )'],\n ·  )),\n · ")} · tbody · "}),\n)*
- `key S_z`: __', · , · imenti · )'), · \']", · _', · @test · $",  *(init:  the · tbody ·  The · The · .EXIT)*
- `key R`: irling · ])** ·  basics ·  latter ·  theirs · oretical · illed · ither  *(init: ogram ·  herself · \ufeff\n ·  explorer ·  simplest)*
- `key R_z`: ])** · irling ·  basics · .IsNull · ).\\ ·  CBD · illed · .");\n\n  *(init: ogram ·  explorer · \ufeff\n ·  simplest ·  most)*
- `query S`:  shy ·  strangely ·  largely ·  soon ·  thankfully ·  luckily ·  cozy ·  questionable  *(init:  growing ·  sprawling ·  bloody ·  towering ·  rugged)*
- `query S_z`:  shy ·  strangely ·  cozy ·  luckily ·  worldly ·  believes ·  beforehand ·  snug  *(init:  sprawling ·  bloody ·  shed ·  shedding ·  growing)*
- `query R`: -based ·  history · led ·  this ·  terms ·  everywhere · -colored ·  here  *(init: -based ·  effectively · aba ·  truly ·  something)*
- `query R_z`: -based ·  this ·  history · -centered ·  everywhere ·  it ·  terms ·  existence  *(init: -based ·  truly ·  effectively ·  understandably ·  something)*

**Top keys:**

-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  in Atlanta and only two in St. Louis.⟪ The⟫ different counties
-  now a $1.5 billion dollar franchise.⟪ The⟫ company just
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  level — men who could think and act independently.⟪ The⟫ totalitarian system
-  Leaf Logo encrusted across his sternum.⟪ The⟫ microscopic media
-  the contents of the data structure that it protects.⟪ The⟫ global FS
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  billion worth of US goods, including.⟦ Forex⟧  →  ⟪﻿⟫Us  (0.54, h7)
-  meant for vintage-era hockey. What-the⟦-⟧  →   for vintage-era hockey. What⟪-the⟫-  (0.55, h7)
-  behind a smokestack in Kansas City.⏎⟦Photo⟧  →  ⟪New⟫ Research  (0.59, h7)
-  reassures that our results are⟦ ⟧  →   that our results are⟪ ⟫relevant  (0.17, h7)
- , [new sites are] few and⟦ far⟧  →  new sites are] few and⟪ far⟫ between  (0.57, h7)
-  activity and the chance to play⏎⏎566⟦946⟧  →  ⟪Say⟫ it  (0.69, h7)

#### L4 kv3 c12 (head h6) — work 0.017, rate 0.491 | cos(k, init)=0.52, cos(q, init)=0.43, cos(k, q)=+0.45

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably ·  simplicity ·  thankfully ·  therefore ·  currently ·  anywhere ·  clarity ·  tonight  *(init: status · TZ · _formats · -style · ,L)*
- `key S_z`: self ·  silently · accept · -seat · apters ·  quietly ·  presence ·  clearer  *(init: status · _formats · Nota · cases · _REMOVE)*
- `key R`: atrice · ágina ·  € · apolis ·  —\n\n · ?\n\n\n\n ·  ₹ · ☆  *(init: ☆ · unge · ilan · vale ·  format)*
- `key R_z`: --------------------------------------------------------------------------\n ·  € ·  ₹ ·  dece · ☆ ·  κ ·  Norwich · api  *(init: aternion · _ssl · algo ·  {_ · .Err)*
- `query S`: ?\n\n\n\n\n\n · }))\n\n ·  })\n\n\n · ')\r\n\r\n · })\n\n\n · .).\n\n · ']\n\n\n · .’”\n\n  *(init: .]\n\n · .''\n\n · “\n\n · ?\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n)*
- `query S_z`: ?\n\n\n\n\n\n · ()]\n\n · .\n\n\n\n\n\n\n\n\n\n\n\n · >';\n\n · ’.\n\n · ]:\n\n\n · .).\n\n · !”\n\n  *(init: emsp · \n\n\n\n\n\n\n\n\n · ocese · “\n\n · éal)*
- `query R`: utta · /Math · alyzer · iolet · unik · xeb · RET · 在线  *(init: opus ·  Nich · stras ·  insulated ·  springs)*
- `query R_z`:  Rit ·  nanop ·  Newsp · öße · BIG · /Math ·  CSRF · bff  *(init:  chef · .math ·  tricky · /src ·  insulated)*

**Top keys:**

-  Store Concepts Paper FIN 571 Guillermo Furniture Store⟪ Concepts⟫ Paper Son
-  often <<⏎⏎Shiritsu Ebisu Chuug⟪aku⟫ – Go
-  moth)⏎Jump to: navigation, search⏎L⟪una⟫ Moth
- o de Aku no Soshiki Volume ⟪1⟫⏎⏎Part
-  is Hall on wheels...⏎⏎It's almost as if⟪ Taylor⟫ Hall is
-  of first love is hard to resist⏎⏎Gabri⟪elle⟫ Marion-R
- 2012⏎⏎Gracen's 4th Birthday⟪!⏎⏎⟫On April
- ⏎⏎Sisterhood of the World Bloggers Award⟪⏎⏎⟫I was

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , “it expects what never was and⟦ never⟧  →   Jefferson, “it expects what⟪ never⟫ was  (0.42, h6)
-  should slide off like water off a duck⟦'s⟧  →   slide off like water off a⟪ duck⟫'s  (0.42, h6)
-  out, small wiggles from side⟦ to⟧  →   there on the wire, hands⟪ flat⟫,  (0.21, h6)
-  19, 2013⏎⏎Filed⟦ under⟧  →  , 2013⏎⏎Filed⟪ under⟫:  (0.73, h7)
- -square solar panel could provide enough direct current⟦ (⟧  →   A one-meter-square solar panel⟪ could⟫ provide  (0.16, h6)
- 2013) - News -⏎Switch Lights⟦⏎⏎⟧  →  3) - News -⏎Switch⟪ Lights⟫⏎⏎  (0.65, h6)

#### L4 kv3 c10 (head h6) — work 0.017, rate 0.464 | cos(k, init)=0.71, cos(q, init)=0.80, cos(k, q)=+0.55

**Lens reads (trained; init in parentheses):**

- `key S`:  city ·  buildings ·  town ·  campus ·  district ·  City ·  District ·  municipalities  *(init:  neighborhoods ·  town ·  District ·  city · City)*
- `key S_z`:  District ·  city ·  district ·  City ·  municipalities ·  buildings ·  venue ·  roof  *(init:  District ·  neighborhoods ·  Township · City ·  district)*
- `key R`:  residents ·  inhabitants ·  inhabited · Residents ·  Residents ·  drainage ·  Located ·  location  *(init:  residents ·  area · Residents ·  Located · -area)*
- `key R_z`:  residents ·  drainage ·  inhabitants ·  Residents · Residents ·  located ·  location ·  Located  *(init:  residents ·  area · Residents · -city ·  city)*
- `query S`:  downtown ·  Downtown ·  shoreline ·  hallway ·  situated ·  district ·  neighbors ·  onsite  *(init:  municipality ·  neighbours ·  parish ·  District ·  tower)*
- `query S_z`:  shoreline ·  provinc ·  district ·  zoning ·  parking ·  situated ·  condominium ·  Prairie  *(init:  neighbours ·  Highlands ·  municipality ·  Township ·  parish)*
- `query R`:  residents ·  neighbor ·  tenant ·  neighbors ·  Residents ·  trespass ·  tenants ·  resident  *(init:  residents · Residents ·  Residents ·  town ·  cada)*
- `query R_z`:  residents ·  tenants ·  Residents ·  tenant ·  trespass ·  residential ·  resident ·  neighbor  *(init:  residents ·  Residents · Residents ·  zoning ·  tenants)*

**Top keys:**

-  police.⏎⏎You see a suspicious character walking across private⟪ property⟫, looking
- 're tough. With permitting and approvals, [new⟪ sites⟫ are]
-  Maybe if she could find another way to the first⟪ floor⟫. Where
- . But there are plans to extend it to other⟪ cities⟫ and towns
-  2 0 1 4 Each location⟪ features⟫ a schedule
-  my clothes, and I head towards Fureai⟪ Park⟫.⏎⏎Confirm
-  respectively. However, there is a leakage at the⟪ bottom⟫ which can
-  large enough to oblige snowflakes inside your⟪ home⟫. Pick

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  way.⏎There was a window just above⟦ a⟧  →  There was a window just above⟪ a⟫ garage  (0.16, h7)
- .⏎⏎You see a suspicious character walking across⟦ private⟧  →   see a suspicious character walking across⟪ private⟫ property  (0.69, h7)
-  no one is around, I walk through⟦ the⟧  →   I head towards Fureai⟪ Park⟫.⏎⏎  (0.43, h7)
-  it failed miserably. Seattle's Public⟦ Stadium⟧  →  -recent) lawsuit against the⟪ Seattle⟫ Seahawks  (0.37, h7)
- ⏎    Thormøhlens gate⟦ ⟧  →   Thormøhlens gate⟪ ⟫53  (0.56, h7)
-  and incorporated areas … everyone had their own⟦ zoning⟧  →   areas … everyone had their own⟪ zoning⟫ and  (0.08, h6)

### L4 kv4

#### L4 kv4 c33 (head h8) — work 0.019, rate 0.430 | cos(k, init)=0.58, cos(q, init)=0.82, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably ·  nevertheless · fortunately · Obviously · Nevertheless ·  obviously ·  Obviously ·  ;)  *(init:  emphasize ·  complex ·  confess ·  specialize ·  communities)*
- `key S_z`: ompiler ·  ;) · [:]\n · ErrorMsg · fortunately ·              \n ·  GridLayout · }")  *(init:  Legion ·  confess · RTL ·  complex ·  Advance)*
- `key R`: else · \xa0\xa0\xa0 · \xa0\xa0\xa0\xa0 · they ·  \xa0 · ukt ·  :-) ·  Would  *(init:  Meanwhile · elmet · etheless · \ufeff\n\n ·  Similarly)*
- `key R_z`:  :-) · else ·  Would ·  If · уд · UDP ·  Individual ·  imu  *(init:  Meanwhile · \ufeff\n\n ·  :-) ·  However ·  :))*
- `query S`:  computer ·  Conference ·  conference ·  conf ·  ec ·  advance ·  Mirror ·  teleport  *(init:  drastic ·  forest ·  unfortunately ·  wilderness ·  Marsh)*
- `query S_z`: peech ·  conf ·  teleport ·  langue · \t\t\t\t\n · advance · .resource ·  Conference  *(init:  Marsh ·  wilderness · fortunately ·  marsh ·  greenhouse)*
- `query R`: aging ·  yourselves · by ·  eastern · y · cap · yb ·  homme  *(init: y · etti · nut · tie · rd)*
- `query R_z`:  eastern · aging · Eastern ·  homme ·  alert ·  Eastern · \xading · Joint  *(init: Eastern · etti · making · -n · y)*

**Top keys:**

-  by wearing warmer, comfy clothes and getting outdoors more⟪.⏎⏎⟫Here are
- s, if they could have very long legs underneath⟪.⏎⏎⟫I chose
-  really get any (I haven't up till now⟪)⏎⏎⟫    And
-  not worth it, simply to make a better cocktail⟪.⏎⏎⟫Cock
-  over time as tissues swell and bleed within the head⟪.⏎⏎⟫The anatomy
-  casinos, restaurants, supermarkets, theatres and hospital⟪.⏎⏎⟫All of
-  TV works. It's what we're used to⟪."⏎⏎⟫The Mart
-  that no one can change unless specific conditions are met⟪.⏎⏎⟫Blah

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  apart from each other and from other flowers⟦.⏎⏎⟧  →   each other and from other flowers⟪.⏎⏎⟫     (0.98, h8)
-  their lives and as their activity level varies⟦.⏎⏎⟧  →   and as their activity level varies⟪.⏎⏎⟫A  (0.92, h8)
-  two for young men with unisex names⟦.)⏎⏎⟧  →   young men with unisex names⟪.)⏎⏎⟫This  (0.97, h8)
-  the result accurately reflects your company’s worth⟦.⏎⏎⟧  →   accurately reflects your company’s worth⟪.⏎⏎⟫The  (0.91, h8)
- , but the other one looks clearly different⟦.⏎⏎⟧  →   the other one looks clearly different⟪.⏎⏎⟫He  (0.99, h8)
-  if they could have very long legs underneath⟦.⏎⏎⟧  →   could have very long legs underneath⟪.⏎⏎⟫I  (0.95, h8)

#### L4 kv4 c94 (head h8) — work 0.015, rate 0.578 | cos(k, init)=0.12, cos(q, init)=0.26, cos(k, q)=+0.40

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably ·  subconscious ·  countryside ·  Zuckerberg ·  dearly ·  aujourd ·  constantly ·  overwhelmingly  *(init: Of ·  Of · OF · -of ·  OF)*
- `key S_z`: _userdata · ное ·  Zuckerberg ·  aujourd ·  waktu · ường · ><![ · ewriter  *(init:  OF ·  Of · Of ·  of · -of)*
- `key R`:  Blonde · ampus · lius · tica · GRES · lijke · ldb · _ns  *(init:  course ·  courses ·  sorts · soever · OperationException)*
- `key R_z`: TextInput ·  Blonde · _ns ·  Mojo · ritis ·  belong · ► · myp  *(init:  course ·  courses ·  Courses · _interest ·  Nim)*
- `query S`:  kinda ·  envisioned ·  enormous ·  countryside ·  extravagant ·  savage ·  sparkle ·  murky  *(init:  occupy ·  occupies ·  occupation ·  occupying · OF)*
- `query S_z`:  countryside ·  extravagant ·  savage ·  envisioned ·  instantiation ·  enormous ·  kinda ·  murky  *(init: -of ·  Of · Of ·  OF · of)*
- `query R`:  \u200b\u200b · \x80\x99 · 素 ·  than · ths · ampus ·  wol ·  might  *(init:  course · elia · itat · interest · -course)*
- `query R_z`: \x80\x99 · 素 ·  om ·  \u200b\u200b ·  than ·  wol ·  ent ·  might  *(init:  course ·  Io · mercial · -course · elia)*

**Top keys:**

- 57.2 million visitors to the nation each year⟪.⟫4 Growth
-  axonal-dendric connections known as synapses⟪.⟫ When brain
-  “preunderstanding”.⏎⏎As humans, we tend⟪ to⟫ learn from
-  careening around the set. The camera focussed⟪ on⟫ a sw
- Distortion of this balance is detrimental. For example⟪,⟫ some of
-  spreading in the place of clean air. The house⟪ was⟫ on fire
- I am sitting in South Africa. Our Head office⟪ is⟫ in USA
-  of the valuation and the company’s characteristics, such⟪ as⟫ its profitability

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  between these two concepts. In this analogy⟦,⟧  →   two concepts. In this analogy⟪,⟫ activity  (0.98, h8)
-  all living organisms are related, the goal⟦ of⟧  →   organisms are related, the goal⟪ of⟫ genomic  (1.00, h8)
-  Friday amid escalating economic tensions between the two⟦ countries⟧  →   escalating economic tensions between the two⟪ countries⟫.  (0.98, h8)
-  rod-like optical device. The outside diameter⟦ of⟧  →   optical device. The outside diameter⟪ of⟫ the  (0.96, h8)
- krit is Shamatha. In the case⟦ of⟧  →   Shamatha. In the case⟪ of⟫ the  (1.00, h8)
-  the place of clean air. The house⟦ was⟧  →   of clean air. The house⟪ was⟫ on  (0.96, h8)

#### L4 kv4 c109 (head h8) — work 0.014, rate 0.540 | cos(k, init)=0.05, cos(q, init)=0.21, cos(k, q)=+0.39

**Lens reads (trained; init in parentheses):**

- `key S`:  charismatic ·  instructional · authorization ·  hookup ·  Parkway ·  mommy ·  authorization · thesized  *(init:  Jah ·  Interfaces ·  xlim ·  Gian ·  interfaces)*
- `key S_z`: pository ·  Parkway · authorization · Formatting · ificación · itori · .experimental · .hardware  *(init:  Jah ·  Interfaces ·  Gian ·  DHCP ·  xlim)*
- `key R`: \u200e · <- · chedulers · cheng · rowsable · \u200c ·  \n ·  Culture  *(init: ais ·  \\` · .qu · kea · imat)*
- `key R_z`: cheng · \u200c · <- ·  Rodrig ·  Shades ·  Culture · \u200e · 798  *(init:  \\` · .qu · ais · \n\n\n\n\n\n\n\n\n\n ·  lui)*
- `query S`:  understandably ·  purely ·  mainly ·  sizable ·  basically ·  recently ·  solely ·  merely  *(init:  judges ·  judge ·  judged ·  interfaces · dialog)*
- `query S_z`: thesized ·  purely ·  alone ·  themselves ·  yourself ·  organized ·  geared ·  sizable  *(init:  judges ·  judge ·  dialogs ·  quarters ·  Judges)*
- `query R`: rical · /ag · \xa0 ·  plaats · (par · ization · buzz · .it  *(init: erv ·  kidding · ox · 象 · odiac)*
- `query R_z`: rical ·  grated · /ag · (par ·  plaats ·  tand · .ag · Within  *(init: erv ·  seize · Manage · invert · \n\n\n\n\n\n\n\n\n\n)*

**Top keys:**

-  to transfer Full amount of data(All subfolders⟪)⟫ from one
- 1269⏎⏎DFS Scalability: namenode⟪ throughput⟫ impacted be
- ofs?⏎⏎At the point when your rooftop is so⟪ exhausted⟫ and you
-  at a time, through 1) immediate medical⟪,⟫ financial,
-  recently nominated for the Sisterhood of the World Blog⟪gers⟫ Award by
-  collaboration. We adopted strategic initiatives, including performance management⟪,⟫ asset management
- s to Reconsider Building a Solar-Powered⟪ Tiny⟫ House⏎⏎
-  to allow Youtube and users to create customized television-style⟪ channels⟫ of their

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Test Instructions :⏎⏎1. The Test is⟦ ⟧  →   :⏎⏎1. The Test is⟪ ⟫1  (0.99, h8)
-  solar-powered tiny house, using a compost⟦ing⟧  →   tiny house, using a compost⟪ing⟫ toilet  (0.98, h8)
- -school, we decided to have a gymn⟦astics⟧  →   we decided to have a gymn⟪astics⟫ party  (0.93, h8)
-  time, through 1) immediate medical⟦,⟧  →   through 1) immediate medical⟪,⟫ financial  (0.97, h8)
- ⏎Scientific classification⏎Kingdom:⟦ Animal⟧  →  ific classification⏎Kingdom:⟪ Animal⟫ia  (1.00, h8)
-  Full amount of data(All subfolders⟦)⟧  →   of data(All subfolders⟪)⟫ from  (0.99, h8)

#### L4 kv4 c46 (head h9) — work 0.014, rate 0.456 | cos(k, init)=0.49, cos(q, init)=0.46, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`:  Cob ·  Ha · Ha · .Al · .And ·  crow · Occ ·  cob  *(init: .There · Int · .Here · .As · In)*
- `key S_z`: \tconst ·  Cob ·  const · .Cont · Occ · .Al ·  Ha · .ne  *(init: In · .There · As · .Inter · .As)*
- `key R`: ert ·  there · est · ance · ings · ework · ast ·  though  *(init: IOS · -Ch ·  downside · -L · ver)*
- `key R_z`: ert ·  there ·  it ·  when ·  we ·  though · ast ·  how  *(init: -Ch · -L · -H ·  downside · -C)*
- `query S`:  shores ·  presumably ·  perhaps ·  folks ·  geared ·  goodies ·  hopefully ·  abound  *(init:  However · !). ·  folks ·  :) ·  noting)*
- `query S_z`:  shores ·  goodies ·  celui ·  geared ·  expense ·  freeing ·  meanwhile ·  envelop  *(init:  However · !? · ís ·  eBook · ）。)*
- `query R`:  here ·  also · , ·  it ·  only ·  we ·  there ·  and  *(init:  —\n\n · \xa0\xa0\xa0 ·  Research ·  isn ·  Scientific)*
- `query R_z`:  it · , ·  also ·  here ·  we ·  only ·  there ·  all  *(init:  isn · _NOTE ·  doesn ·  —\n\n ·  Consider)*

**Top keys:**

- , stempniak and van ryn.⟪ Th⟫ats 
-  losing gyno removal surgery korea out.⏎⏎⟪Con⟫scientiously
-  bit was attaching the desktop to the leg frame!⏎⏎⟪Tr⟫icky,
-  try to swim to the top? For shame.⏎⏎⟪For⟫ lack of
-  opinion took the sheen away from her work.⟪ Sur⟫prising how
-  taking over the counter items to boost fertility.⏎⏎   ⟪ So⟫ya Iso
-  no one can change unless specific conditions are met.⏎⏎⟪Bl⟫ah,
- opathol 70,177-189 7⟪ Pl⟫carella

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  does work in a lot of people.⟦ So⟧  →   in a lot of people.⟪ So⟫,  (0.78, h8)
-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.86, h9)
-  it as accessing the afterlife. But⟦ it⟧  →   accessing the afterlife. But⟪ it⟫'s  (0.95, h8)
-  possible to mechanize the lower leadership.⟦ As⟧  →   mechanize the lower leadership.⟪ As⟫ a  (0.96, h8)
-  earnings or cash flow and past results.⟦ Different⟧  →   cash flow and past results.⟪ Different⟫ earnings  (0.77, h8)
-  everyone had their own zoning and ordinances.⟦ In⟧  →   their own zoning and ordinances.⟪ In⟫ St  (0.79, h8)

### L4 kv5

#### L4 kv5 c37 (head h10) — work 0.025, rate 0.466 | cos(k, init)=0.59, cos(q, init)=0.70, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`: "}),\n ·  })\n\n\n · )'],\n ·  ^= · "}\n\n · ')])\n · ','=', ·  })),\n  *(init: ")} · )'],\n · ")},\n · )))), · ']},\n)*
- `key S_z`: .parametrize ·  ^= · .\n · ANTE · .\n\n · . · ()")\n · ','=',  *(init:  The ·  the · The · tbody · >The)*
- `key R`:  pity · ressing ·  ourselves · lessly ·  myself · claimer ·  half ·  others  *(init: intage · oretical · ideos · prt · eature)*
- `key R_z`: ressing ·  pity · .)\n\n ·  eff ·  it · pillar ·  half · .)  *(init: intage · oretical · prt · [:] ·  Bert)*
- `query S`:  freaking ·  scary ·  blindly ·  instantly ·  blurry ·  abound ·  weird ·  trash  *(init:  temporarily ·  iris ·  smoothly ·  Dubai ·  CCTV)*
- `query S_z`:  blurry ·  trash ·  ripple ·  freaking ·  blindly ·  protr ·  freeing ·  surfing  *(init:  temporarily ·  smoothly ·  shed ·  clearing ·  CCTV)*
- `query R`:  that ·  courses ·  it ·  which ·  saying ·  really · lessly ·  full  *(init:  home ·  it ·  naturally ·  effectively ·  either)*
- `query R_z`:  that ·  it ·  courses ·  which ·  asking ·  saying ·  naturally · .That  *(init:  it ·  home ·  a ·  that ·  an)*

**Top keys:**

-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  level — men who could think and act independently.⟪ The⟫ totalitarian system
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  in Atlanta and only two in St. Louis.⟪ The⟫ different counties
- , it is unlikely you would die from it.⟪ The⟫ general consensus
-  risk from the calamitous effects of climate change.⟪ The⟫ new study
-  intelligence operations across the region and control natural resources.⟪ The⟫ US has

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  year) or even first base.⏎⏎That⟦ being⟧  →   or even first base.⏎⏎That⟪ being⟫ said  (0.59, h10)
-  to mechanize the lower leadership. As⟦ a⟧  →   mechanize the lower leadership.⟪ As⟫ a  (0.10, h10)
-  of faux-gravitas that has the⟦ added⟧  →  -gravitas that has the⟪ added⟫ irrit  (0.50, h10)
- , price point for kids is important as⟦ is⟧  →   point for kids is important as⟪ is⟫ being  (0.79, h10)
-  them into quasi-governmental agencies.⏎⏎And⟦ if⟧  →   quasi-governmental agencies.⏎⏎And⟪ if⟫ they  (0.47, h10)
-  debt and investors thanked them (well⟦,⟧  →   investors thanked them (well⟪,⟫ most  (0.34, h10)

#### L4 kv5 c100 (head h11) — work 0.017, rate 0.509 | cos(k, init)=0.34, cos(q, init)=0.17, cos(k, q)=+0.37

**Lens reads (trained; init in parentheses):**

- `key S`:  ostensibly ·  understandably ·  primarily ·  sorrow ·  kinds ·  presence ·  feared ·  illnesses  *(init:  Clear · Clear ·  approached ·  linear · Email)*
- `key S_z`:  fed · plain ·  waits · Cascade ·  feared ·  presence ·  serve ·  feed  *(init:  Clear ·  approached · Clear · Email · .mid)*
- `key R`: atrice · iddleware ·  \n ·  \n \n · zech · nas · iens · ateg  *(init: ifs · lore ·  Together ·  Icons · uations)*
- `key R_z`:  GmbH · -window ·  specializing · className ·  Identifier · atrice ·  EV ·  Pharmaceuticals  *(init: FORM ·  Buddy ·  Considering ·  Consider ·  });\n)*
- `query S`: """\n\n\n · """\n\n · /\n\n\n · STIT · ?\n\n\n\n\n\n · 946 · ']\r\n\r\n · éné  *(init:  analyst ·  Analyst ·  defender ·  Expert · Reviews)*
- `query S_z`: hdl · éné · STIT · _ly · """\n\n\n · <table · """\n\n · Joined  *(init:  defender ·  selon ·  analyst · Reviews ·  snd)*
- `query R`: ueue · pace · nage ·  Sind · odu · aes · ienne · islation  *(init:  teammate ·  colleague ·  disagree ·  colleagues · odi)*
- `query R_z`: ueue · islation ·  Sind ·  benches ·  Partition ·  Pipe · =file · uart  *(init:  colleague ·  teammate ·  colleagues ·  disagree ·  disagreement)*

**Top keys:**

- I'm not sure what you mean by 'PHP⟪ Email⟫ Migration',
- ia”⏎⏎Excerpted from Nutrition and Mental Ill⟪ness⟫⏎⏎by
-  Page⏎Add New Page Talk0⏎⏎⏎Transpersonal⟪ Psychology⟫: Integral
- ⏎⏎Information on the use of egg whites in cocktail⟪ recipes⟫⏎⏎Raw
- .⏎⏎What’s your business worth?⏎⏎Five things business⟪ owners⟫ need to
-  ⏎      hope that one day, the QB.EX⟪E⟫ help file
-  source of our country’s food. The norm for⟪ farming⟫ fish is
-  skip on my promise to continue the series on game⟪ writing⟫ on Wednesday

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  materials to sort it out. In the⟦ event⟧  →   sort it out. In the⟪ event⟫ that  (0.96, h10)
-  should slide off like water off a duck⟦'s⟧  →   slide off like water off a⟪ duck⟫'s  (0.93, h11)
- , “it expects what never was and⟦ never⟧  →  it expects what never was and⟪ never⟫ will  (0.83, h10)
-  adore you have already been wishing for or⟦ perhaps⟧  →   have already been wishing for or⟪ perhaps⟫ an  (0.89, h10)
- pan of up to 114 mm⟦ (⟧  →   up to 114 mm⟪ (⟫4  (0.47, h11)
- ,202pages on⏎this wiki⏎⟦Add⟧  →  pages on⏎this wiki⏎⟪Add⟫ New  (0.88, h10)

#### L4 kv5 c2 (head h11) — work 0.015, rate 0.416 | cos(k, init)=0.61, cos(q, init)=0.75, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`:  🙂\n\n · ({\r\n ·  Aut · ---</ ·  О ·  Artikel ·  NG · :-  *(init: creativecommons · "?>\n · \n\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n ·  🙂\n\n)*
- `key S_z`: ({\r\n · .</ ·  ![ · ---</ · :</ · baru · 。</ · :-  *(init: creativecommons · "?>\n · https ·  Posted ·  #\n)*
- `key R`: za ·  Publisher ·  Contributor ·  Proposed · onian ·  Editorial · sla · ETA  *(init: IST ·  Publisher ·  Editorial ·  editorial · gra)*
- `key R_z`: /comments ·  concise ·  artikel · blog ·  publish · states ·  Contributor · here  *(init:  Editorial ·  Publisher · IST ·  Journal ·  editorial)*
- `query S`: _banner ·  Hive ·  NG · :p ·  PJ · .net ·  layout ·  Grid  *(init:  permalink · .net ·  esta ·  JE ·  Artikel)*
- `query S_z`: _banner ·  permalink · {{{ · :flutter ·  Hive · /perl · :p · Submit  *(init:  permalink · .net ·  Artikel ·  esta · _POST)*
- `query R`:  posted ·  posting ·  posts ·  artikel ·  Kimber · -post ·  Posting ·  posters  *(init:  editorial ·  Editorial ·  Disqus ·  article ·  Article)*
- `query R_z`:  Kimber ·  posted ·  posters ·  posting ·  artikel ·  Posting ·  posts · -post  *(init:  Editorial ·  editorial ·  article ·  artikel ·  Disqus)*

**Top keys:**

- .⏎⏎Thanks in advanced!!⏎⏎share¦improve this⟪ question⟫⏎⏎9
-  without any data loss.⏎⏎share¦improve this⟪ question⟫⏎⏎2
- adoop Common⏎  2. HADOOP⟪-⟫1269
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- ing/⏎⏎Other suggestions?⏎⏎share¦improve this⟪ question⟫⏎Care
-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
-  easy and fast.⏎⏎This is not another of those⟪ posts⟫ that you
- Kurenai January 19, 2013⟪⏎⏎⟫Filed under

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you need, at what frequency.⏎⏎share⟦¦⟧  →  13 at 12:14⟪⏎⏎⟫1  (0.31, h11)
-  sysadmins about a VPN connection.⏎⏎share⟦¦⟧  →   question⏎⏎9 Answers 9⟪⏎⏎⟫up  (0.17, h11)
- , you'll find more options.⏎⏎share⟦¦⟧  →  share¦improve this question⟪⏎⏎⟫2  (0.30, h11)
-  Lover ♥ Martin⏎    2019⟦-⟧  →  -10 15:11⟪⏎⏎⟫     (0.30, h11)
-  the admin welcome message at the top of⟦ this⟧  →  no reactions⏎⏎comments (7⟪)⏎⏎⟫   (0.26, h11)
-  you, Indian Idol!⏎⏎⏎megan said⟦...⏎⏎⟧  →   Indian Idol!⏎⏎⏎megan said⟪...⏎⏎⟫i  (0.80, h10)

#### L4 kv5 c68 (head h11) — work 0.015, rate 0.431 | cos(k, init)=0.72, cos(q, init)=0.81, cos(k, q)=+0.41

**Lens reads (trained; init in parentheses):**

- `key S`:  rooms ·  courtyard ·  downtown ·  town ·  room ·  campus ·  apartments ·  venue  *(init:  rooms · -room ·  courtyard ·  room ·  Rooms)*
- `key S_z`:  rooms ·  courtyard ·  room ·  indoor · 城 ·  Rooms ·  apartments ·  rooftop  *(init:  rooms ·  courtyard · 城 ·  Rooms · -room)*
- `key R`:  location ·  where ·  locations ·  site · where ·  area ·  sites ·  Located  *(init:  Located ·  area ·  buildings ·  location ·  located)*
- `key R_z`:  locations ·  location ·  where · where ·  located ·  sites ·  area · (where  *(init:  buildings ·  area ·  Located ·  located ·  portals)*
- `query S`:  downtown ·  surroundings ·  courtyard ·  halls ·  residents ·  landlords ·  Airbnb ·  renovations  *(init:  renovations ·  district ·  District ·  buildings ·  landlords)*
- `query S_z`: /place ·  halls ·  Airbnb ·  TripAdvisor ·  Located ·  surroundings ·  landlords ·  Yelp  *(init:  renovations · .maps ·  Located · District ·  seaside)*
- `query R`:  town ·  buildings ·  hostel ·  amenities ·  Places ·  landmarks ·  renovated ·  sites  *(init:  amenities ·  residents ·  landmarks ·  occupied ·  occupancy)*
- `query R_z`:  buildings ·  amenities ·  renovated ·  hostel ·  landmarks ·  Places ·  residential ·  town  *(init:  amenities ·  landmarks ·  GIS ·  excavation ·  buildings)*

**Top keys:**

-  my clothes, and I head towards Fureai⟪ Park⟫.⏎⏎Confirm
- ian’ contractors. The Palanquero air⟪ base⟫ will support
- ? It just stood there in the middle of the⟪ room⟫. But
-  ode to the human spirit unfolds in a Montreal choir⟪ room⟫ at Muse
-  front door. They are trying to break into your⟪ house⟫. Immediately
-  year letting them take the dirt while roaming inside my⟪ flat⟫. As
-  Thormøhlens gate 53 A/B⟪⏎⟫    
- ⏎⏎I lugged the two items back to my⟪ office⟫, to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  no one is around, I walk through⟦ the⟧  →   I head towards Fureai⟪ Park⟫.⏎⏎  (0.66, h11)
- . The Puerto Salgar air base will⟦ be⟧  →   The Palanquero air⟪ base⟫ will  (0.39, h11)
-  feelings. Both live at a residential center⟦ run⟧  →  . Both live at a residential⟪ center⟫ run  (0.63, h11)
-  woman screaming in terror at the house next⟦ door⟧  →   woman screaming in terror at the⟪ house⟫ next  (0.43, h11)
-  and let herself fall down on the garage⟦’s⟧  →   was a window just above a⟪ garage⟫ the  (0.69, h11)
-  location is conducive to crime, due to⟦ its⟧  →   easy mark.⏎  • The⟪ location⟫ is  (0.26, h11)

### L4 kv6

#### L4 kv6 c41 (head h12) — work 0.047, rate 0.560 | cos(k, init)=0.45, cos(q, init)=0.39, cos(k, q)=+0.58

**Lens reads (trained; init in parentheses):**

- `key S`: upload ·  toi · iew ·  reach ·  thou ·  mentality ·  Universe ·  fuck  *(init:  ecological ·  nov ·  ec ·  approx ·  ecology)*
- `key S_z`:  toi · iew · upload ·  goto · .Write · <tr ·  Persistence · ành  *(init:  ecological · ..... ·  approx ·  nov · 解)*
- `key R`: \n\n · . · shore ·  emoc · оз · \n ·  Met · ento  *(init: rodu · icles · ended · h · ying)*
- `key R_z`: . · \n\n · shore ·  emoc ·  affirm · Pod · ento ·  Met  *(init: rodu ·  Jasper ·  refute · roducing · Scroll)*
- `query S`:  originates ·  widely ·  hopefully ·  largely ·  kinda ·  vastly ·  sparkle ·  drastically  *(init:  drastically ·  escalate ·  ecological ·  ecology ·  colonization)*
- `query S_z`:  originates ·  widen ·  widely ·  prevailing ·  cornerstone ·  broaden ·  persist ·  wanna  *(init:  drastically ·  escalate ·  colonization ·  ecological · :index)*
- `query R`: -box · \n · iki · \\\n ·  neighbourhood · vest ·  fibre · yk  *(init:   \n · rodu · ivist · entre ·   \n\n)*
- `query R_z`: \\\n · -box ·  commit · -o · -commit ·  cartesian · -hole · \n\t\t\n  *(init:   \n · rodu ·   \n\n · ivist ·  hunter)*

**Top keys:**

-  a person who directs, guide and teaches the necessary⟪ habits⟫ for winning
- harma⏎Samsara · Rebirth · Sh⟪un⟫yata
-  our data, prove data value, and create data⟪ resilience⟫? At
-  was to establish relationships with the target and then eventually⟪ execute⟫ the malware
- , values, ethics, beliefs, and plans to⟪ cope⟫ with challenges
-  (perhaps a green electric train system powered by roof⟪ top⟫ solar).
-  and ignorance. And there's always a loophole out⟪ of⟫ the contract
-  'The one who is unwilling to work shall not⟪ eat⟫.' "

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.91, h13)
- Minimum deposit⏎only $10⏎Minimum⟦ option⟧  →  ⟪Gain⟫ up  (0.79, h13)
-  care, but no warranty, express or⟦ implied⟧  →  ⟪Learn⟫ About  (0.66, h13)
- , 2014 4:32⟦ PM⟧  →  ⟪Skip⟫ to  (0.40, h12)
- Salivary Stones⏎⏎Salivary⟦ stones⟧  →  ⟪Select⟫ Page  (0.76, h13)
-  three times per week targeting the major ingredient⟦ groups⟧  →  ⟪G⟫yn  (0.45, h12)

#### L4 kv6 c48 (head h13) — work 0.030, rate 0.422 | cos(k, init)=0.71, cos(q, init)=0.88, cos(k, q)=+0.34

**Lens reads (trained; init in parentheses):**

- `key S`: .\r\n\r\n ·  (). · ."). · .). · ”。 · ”. · .". · !.  *(init: ”。 ·  ]). · .). · ."). · .\r\n\r\n)*
- `key S_z`: ”. · .). · (). · $. · !. · .\\ · `. ·  ).  *(init: 。 · .). · . ·  }. ·  .)*
- `key R`: erte ·  hereby ·  Enough ·  Springs · pond ·  Neither · oa ·  Attached  *(init: icity ·  Even ·  However ·  Thus ·  Earlier)*
- `key R_z`: erte · Mari ·  However ·  It · xdd ·  it ·  Decode ·  Swamp  *(init:  However ·  Even ·  It ·  Thus ·  Rather)*
- `query S`:  thankfully ·  anymore ·  nevertheless ·  Therefore ·  therefore · Therefore ·  Basically ·  understandably  *(init: ");\n\n · "};\n\n · ');\n\n · ();\n\n ·  anymore)*
- `query S_z`: Therefore ·  Therefore ·  muy ·  nevertheless ·  daar ·  … · ();\n\n ·  thankful  *(init: ();\n\n · ");\n\n ·  [];\n · .prototype · ();\n)*
- `query R`:  also ·  agrees ·  here ·  moreover ·  sorry ·  furthermore · also · UCT  *(init: reas ·  Paper ·  —\n\n ·  moreover ·  Also)*
- `query R_z`:  agrees ·  sorry ·  agree ·  aunt ·  Also ·  okay ·  moreover ·  also  *(init:  Paper · Paper ·  agrees ·  Also · .listen)*

**Top keys:**

-  I thought the following claim sounds bit out of character⟪.⏎⏎⟫The Gandhi
-  we have, this is the only one truly enjoyable⟪.⟫ It is
-  to sing. But its way more than that too⟪.⏎⏎⟫Take last
-  feisty, quick, and fun to listen to⟪.⟫  I
-  regarding molecular profiling as an epidemiologic tool (1⟪).⟫ First,
-  out to which I actually want to post a response⟪.⟫ So you
-  These associations increase the effective impact of your message overall⟪.⏎⟫Perspectives
-  the central means by which totalitarian regimes control their populace⟪.⏎⏎⟫To do

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  costs while significantly increasing the amount of production⟦.⟧  →   who were responsible for his troubles⟪.⏎⏎⟫The  (0.16, h13)
-  does not necessarily assure you the correct prediction⟦.⏎⏎⟧  →   you to be for someone else⟪.⏎⏎⟫To  (0.45, h13)
-  middle of people wanting to start a war⟦.⟧  →   you could hardly do it now⟪.⟫ But  (0.18, h13)
-  I can’t help but enjoy it nonetheless⟦.⟧  →  -side after becoming major for sure⟪.⏎⏎⟫3  (0.23, h13)
-  well and not create false expectations through it⟦.⟧  →   perspective while working around their views⟪.⟫ This  (0.11, h12)
-  wood screw could go into and stay put⟦.⏎⏎⟧  →  /8” when fully extended⟪.⏎⏎⟫IKE  (0.20, h13)

#### L4 kv6 c97 (head h12) — work 0.020, rate 0.461 | cos(k, init)=0.38, cos(q, init)=0.24, cos(k, q)=+0.39

**Lens reads (trained; init in parentheses):**

- `key S`:  the · \tthe · -the ·  THE · the · …the ·  The · \tThe  *(init: .""" · ))),\n · ")} · "}),\n · ='.)*
- `key S_z`: \t\t\t\t\t\t    · \t\t\t\t\t\t · 731 · \t · to · an · ial · \t     *(init:  the · the ·  THE · -the ·  The)*
- `key R`:  ears · istic · irling ·  ear · eos ·  future ·  slightest · )”  *(init: ses · bars · anine ·  opposite ·  beginning)*
- `key R_z`:  ear · =o ·  ears · istic · RNA · Bounding · _params ·  devil  *(init:  beginning ·  cattle · bars · ses ·  opposite)*
- `query S`:  totally ·  largely ·  merely · maybe ·  blatantly ·  mostly ·  perhaps ·  admittedly  *(init:  although ·  Although ·  Though ·  thus ·  nevertheless)*
- `query S_z`:  totally ·  too ·  nearly ·  already ·  admittedly ·  indeed ·  letting · -too  *(init:  ................................ ·  the ·  which ·  Although · .the)*
- `query R`:  ours · alleries ·  hers ·  yours · ough · ;t · iday ·  theirs  *(init: -rich ·  against · ually ·  fair ·  not)*
- `query R_z`: alleries · ;t · -info · 29 · ough · iday ·  ours ·  loose  *(init: -rich ·  not ·  fair ·  continuing ·  against)*

**Top keys:**

-  and open data, which brought value and purpose to⟪ the⟫ data—
-  compatible with point-source spread when genetic drift exists within⟪ the⟫ reservoir,
-  and over and over again, only hinting at⟪ the⟫ joys of
-  power and water infrastructure projects I propose smaller projects on⟪ the⟫ village and
-  a disaster waiting to implode. Put those two into⟪ the⟫ smolder
-  most ideal choice where you can get modest arrangements for⟪ the⟫ materials that
-  that bravado you'll bring out unwanted attention from⟪ the⟫ higher ups
-  synch is complete, create a new account for⟪ the⟫ target server

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  not come home at night. You call⟦ the⟧  →   the night. You eventually call⟪ the⟫ police  (0.18, h12)
-  has a solid column in the center of⟦ the⟧  →  ed platform at the center of⟪ the⟫ flower  (0.35, h12)
-  his bat, he's actually one of⟦ the⟧  →  ael Furcal is one of⟪ the⟫ better  (0.30, h12)
-  shi, and in the case of⟦ the⟧  →  atha. In the case of⟪ the⟫ Tibetan  (0.47, h12)
-  up the desk, lined it up with⟦ the⟧  →   desk, lined it up with⟪ the⟫ frame  (0.25, h12)
-  of the methods depending on available information and⟦ the⟧  →   the purpose of the valuation and⟪ the⟫ company  (0.11, h12)

#### L4 kv6 c63 (head h12) — work 0.019, rate 0.385 | cos(k, init)=0.40, cos(q, init)=0.28, cos(k, q)=+0.47

**Lens reads (trained; init in parentheses):**

- `key S`: nThe · \tThe · >The · \tthe ·  The ·  It · It · The  *(init:  kinda ·  uh ·  wasn ·  helping ·  officially)*
- `key S_z`:  or ·  by ·  to ·  and · ,)\n ·  ¦¦\n ·  as ·  &&\n  *(init:  kinda ·  wasn ·  uh ·  throughout ·  alright)*
- `key R`:  recent ·  general · thin ·  ourselves · usted ·  newer ·  what · con  *(init:  neighbourhood · root ·  next ·  process ·  neighborhood)*
- `key R_z`:  what · Con · con · ♥ ·  honestly ·  soon ·  DARK · What  *(init: root ·  class ·  tires ·  next · ikki)*
- `query S`:  Roberts ·  owl ·  ost ·  RC ·  bold · (s ·  automation ·  regression  *(init:  Utt · _roll ·  ^= · ][/ · _TH)*
- `query S_z`:  Roberts ·  owl ·  RC · \\r · <br · (minutes · (rec ·  magna  *(init:  Utt · ][/ · uart · _roll · dd)*
- `query R`: centers · aber ·  centers ·  medium · nik · Center · 456 ·  favor  *(init: iness · ies · most · enn · ful)*
- `query R_z`: centers ·  medium · 456 · Center · aber ·  jewelry ·  centers · ammad  *(init: iness · enn · ies ·  rash ·  initially)*

**Top keys:**

- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- One’s perspective determines how they view the world.⟪ The⟫ speaker or
- ab”, Haitians can solve their problems, and⟪ the⟫ people of
- 1. What is a cryptocurrency? And blockchain?⏎⏎⟪The⟫ official theory
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  sun sets behind a smokestack in Kansas City.⏎⏎⟪The⟫ sun sets

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  by the Daily Intake Calculators.⏎⏎⟦The⟧  →   for any specific health issues.⏎⏎⟪The⟫ Daily  (0.41, h12)
-  to 1.3 millimeters.⟦ The⟧  →  , rod-like optical device.⟪ The⟫ outside  (0.21, h12)
-  to celebrate Winter⏎⏎Soup time.⏎In⟦ the⟧  →   and herbal before bed).⏎In⟪ the⟫ Summer  (0.45, h12)
- ric connections can be disturbed or broken.⏎⏎⟦The⟧  →   and bleed within the head.⏎⏎⟪The⟫ anatomy  (0.31, h12)
-  construction.⏎⏎Attaching top to bottom⏎⏎⟦The⟧  →   set, called GALANT.⏎⏎⟪The⟫ GAL  (0.34, h12)
-  half the continent without refuelling.⟦ The⟧  →   their security.⏎⏎Military changes⏎⏎⟪The⟫ new  (0.33, h12)

### L4 kv7

#### L4 kv7 c70 (head h14) — work 0.026, rate 0.444 | cos(k, init)=0.56, cos(q, init)=0.87, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`: ”.\n\n · `.\n\n · ')} · .\r\n\r\n · ").\n\n · ]]\n\n · :") · .).\n\n  *(init:  "),\n · !',\n ·  '). · ."),\n · 。\n)*
- `key S_z`: .\n\n · ')} · /'. · `.\n\n · ”.\n\n · /")\n · ".\n\n · .”\n\n  *(init: .</ · cite · ).</ · 。</ · iten)*
- `key R`: LAY · ». · /.\n\n · reas · istinguished · lat · REW ·  "".  *(init: .\n\n · apro · :\n\n · ourt ·  About)*
- `key R_z`: /.\n\n ·  Deze · 。\n\n · %.\n\n · 165 · LAY · istinguished · 85  *(init: .\n\n · [url · apro · (\n\n ·  Also)*
- `query S`: %). · !!!!! · \t\t\n\t\t\n ·  :) · .". · “. ·  """. ·  ].  *(init: !). · %). · ."). · ?). · “.)*
- `query S_z`: %). · %. ·  ]. ·  {}'. · .? ·  """. · !!!!! · .".  *(init: %). · “. · `). · ”. ·  {}'.)*
- `query R`: \xa0 · \xa0\xa0 · \xa0\xa0\xa0 · :\n\n · \xa0\n · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 ·  Solution · ueil  *(init: \xa0 · :\n\n · \xa0\xa0 · \xa0\xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0)*
- `query R_z`:  The ·  Karl ·  However ·  "." ·  While ·  It ·  This ·  Although  *(init:  The · :\n\n ·  However · \xa0 ·  Karl)*

**Top keys:**

-  all our appliances are designed to run on AC too⟪.⏎⏎⟫I realized
-  the central means by which totalitarian regimes control their populace⟪.⏎⏎⟫To do
-  point source is high enough to warrant epidemiologic investigation⟪.⟫ Second,
-  not worth it, simply to make a better cocktail⟪.⏎⏎⟫Cock
-  and told them to admire the "beautiful black bodies⟪."⏎⏎⟫Yeah,
-  part-time, fully integrated component of the Canadian Army⟪.”⏎⏎⟫Currently the
- 12018, as the scientists wrote in the study⟪.⏎⏎⟫Equipped
- -tech manufacturing approach could sell similar products at lower prices⟪.⏎⏎⟫In addition

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , a position he has no business playing⟦.⟧  →  , whose range continues to decline⟪.⏎⏎⟫R  (0.57, h14)
-  to increase labor rates as well as costs⟦.⟧  →   sell similar products at lower prices⟪.⏎⏎⟫In  (0.54, h14)
-  effortlessly done without any snow and downpour⟦.⟧  →   for the materials that you need⟪.⏎⏎⟫House  (0.36, h14)
-  practical arrangements in both military and civilian fields⟦.⟧  →  -Israel Peace Treaty (1979⟪).⏎⏎⟫     (0.17, h14)
-  well and not create false expectations through it⟦.⟧  →   strong and receptive to your content⟪.⏎⏎⟫As  (0.17, h14)
-  do, and no harmful changes is determined⟦.⟧  →  ia will find on its own⟪.⏎⏎⟫In  (0.20, h14)

#### L4 kv7 c110 (head h15) — work 0.017, rate 0.423 | cos(k, init)=0.43, cos(q, init)=0.74, cos(k, q)=+0.58

**Lens reads (trained; init in parentheses):**

- `key S`: 글 ·  twitter · gov · 585 · Verdana · Autor · .chdir · 稿  *(init: 作者 ·  krist · efd · @pytest · sounds)*
- `key S_z`: 글 · PageIndex · gov · ftype · unsubscribe · tgl · Autor · SIGN  *(init: 作者 · efd · ederland ·  krist · getAttribute)*
- `key R`:  urls · ettel · )\n\n\n · \n\n\n · dee · config ·  Du · \n\n\n\n\n\n\n  *(init:  ^\n ·  ++\n · uber · relude · aser)*
- `key R_z`:  urls · )\n\n\n · 402 ·  Du ·  yaml ·  sudo · \n\n\n ·  udp  *(init:  ++\n ·  *\n · ++\n ·  ^\n · ++)\n)*
- `query S`:  Please ·  comments ·  Comments ·  comment ·  esta · mqtt · itas · 글  *(init:  :)\n\n ·  😉\n\n ·  ;)\n\n ·  :)\n ·  🙂\n\n)*
- `query S_z`: mqtt · 글 · itas ·  Comments · creativecommons · inions ·  \\\n · ;"></  *(init:  :)\n · #\n ·  ***\n · ()"\n · :)\n)*
- `query R`:  >>\n\n · \n\n · luent ·  *\n\n · \xa0\xa0\xa0\xa0 · figure · lu · finite  *(init:  #: · \xa0\xa0\xa0\xa0 · *: ·  · · .:)*
- `query R_z`: luent · lu · \n\n\n\n\n\n\n\n ·  >>\n\n ·  *\n\n ·  destinations ·  }} · figure  *(init:  #: · .: · figure · *: · /feed)*

**Top keys:**

-  wiki⏎Add New Page⏎Add New Page Talk⟪0⟫⏎⏎⏎Trans
-  Shiritsu Ebisu Chuugaku — solarblade⟪ @⟫ 6
- Contents of this Issue⏎⏎⏎Page 29 of ⟪75⟫⏎⏎2
- 520. doi:10.3201/eid⟪130⟫3.
-  Aoitenshi⏎⏎« Prev Chapter ¦ Main⟪ Page⟫⏎⏎Chapter
-  entirely different animals. –  Shelagh Jan ⟪15⟫ '13
-  mean thank you, Indian Idol!⏎⏎⏎megan said⟪...⏎⏎⟫i haven
-  • Status: Closed⏎    • Priority: Major⟪⏎⟫    •

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  –  Shelagh Jan 15 '⟦13⟧  →  aycock Jan 15 '⟪13⟫ at  (0.21, h15)
-  Address" –  Matt Jun 4⟦ '⟧  →   –  Matt Jun 4⟪ '⟫09  (0.55, h15)
- , you'll find more options.⏎⏎share⟦¦⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (0.35, h15)
- ⏎    2019-04-⟦20⟧  →  -10 15:11⟪⏎⏎⟫     (0.29, h15)
-  Hell⏎⏎12,202pages on⏎⟦this⟧  →  12,202pages on⏎⟪this⟫ wiki  (0.72, h15)
- aku — solarblade @ 6:⟦12⟧  →   — solarblade @ 6⟪:⟫12  (0.28, h15)

#### L4 kv7 c97 (head h15) — work 0.017, rate 0.528 | cos(k, init)=0.26, cos(q, init)=0.46, cos(k, q)=+0.67

**Lens reads (trained; init in parentheses):**

- `key S`: _estimators ·  adipisicing ·  acidity ·  Stamina · _attack ·  reduces · _timeout · _station  *(init: asaki · )¦¦ · :])\n · .$$ · ()]\n\n)*
- `key S_z`: _estimators ·  adipisicing · _xlabel · _AGENT · .Flags · PROTO · _station · .Driver  *(init: )¦¦ · =path · asaki · esty · rored)*
- `key R`: .. ·  h · hof · ).\n ·  [ · ides · ). · h  *(init: s · unique · arb · heits · rij)*
- `key R_z`: .. ·  h · hof · ).\n · ). · ides · h ·  Virgin  *(init: arb · unique · heits · rox · rij)*
- `query S`:  draining · \tclient ·  Doctors ·  Haley ·  Lack ·  melting ·  emulate ·  chopping  *(init:  Required ·  Penal ·  forbidden · .program · required)*
- `query S_z`: .mongodb ·  Gloves ·  scattering · .StringVar · \tclient ·  Doctors ·  Median ·  amsterdam  *(init:  Penal ·  Baton · .program · lient ·  discrimin)*
- `query R`: enders · ?)\n ·  (... · ides ·  somehow ·  Could · ).\n ·  blah  *(init: .\n · .\n\n ·  association ·  Django ·  associates)*
- `query R_z`:  Could · enders ·  gives · ).\n · ?)\n ·  could ·  h ·  blah  *(init: .\n · .\n\n ·  association ·  Django ·  associates)*

**Top keys:**

-  level — men who could think and act independently.⟪ The⟫ totalitarian system
-  their own zoning and ordinances. In St. Louis⟪,⟫ you go
- .g. farmers, labourers, high-performance athletes⟪⏎⟫  
-  change to left field (when Ramirez leaves next year⟪)⟫ or even
-  used depending on whether earnings are expected to be stable⟪ in⟫
-  Normal by Courtney C. Stevens. I loved it⟪.⟫ ⏎8
-  unwelcome experience as your husband of 13 years⟪ suddenly⟫ informs you
- If you don't look at things from His perspective⟪,⟫ you won

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  work e.g. waiter, housekeeping⟦,⟧  →  , e.g. seated office⟪ work⟫,  (0.22, h15)
-  assistants even at the lowest level — men⟦ who⟧  →   at the lowest level — men⟪ who⟫ could  (0.12, h15)
-  for example, an excess of snow or⟦ a⟧  →   example, an excess of snow⟪ or⟫ a  (0.30, h15)
-  His perspective, you won't recognize what⟦ He⟧  →  't look at things from His⟪ perspective⟫,  (0.41, h15)
- -related (1 in 3,000⟦)⟧  →  1,000), storm-related⟪ (⟫1  (0.56, h15)
-  to call one a mid morning, or⟦ mid⟧  →   decide to call one a mid⟪ morning⟫,  (0.78, h15)

#### L4 kv7 c127 (head h15) — work 0.016, rate 0.472 | cos(k, init)=-0.10, cos(q, init)=-0.08, cos(k, q)=+0.62

**Lens reads (trained; init in parentheses):**

- `key S`: }))\n\n ·  []\r\n\r\n · .]\n\n · ')\r\n\r\n · \n\n\n\n\n\n\n\n\n · .\r\n\r\n ·  ”\n\n ·  []\n\n  *(init:  scripting ·  getLogger ·  vague ·  verbose ·  nasty)*
- `key S_z`:  []\r\n\r\n ·  []\n\n · .*\n\n · }))\n\n · .]\n\n · .\r\n\r\n ·  ”\n\n · ###\n  *(init: manual ·  scripting ·  getLogger ·  varchar ·  verbose)*
- `key R`:  —\n\n · indo ·  NON · suit · »\n\n · etri · étique · Tro  *(init:  Redistributions · arters · isk ·  leaves · Pid)*
- `key R_z`: Tro ·  NON ·  Nel · indo · _DOUBLE · iasco ·  cozy ·  COUNTY  *(init: Pid · (o ·  Redistributions · isk · arters)*
- `query S`: ").\n\n · )\n\n\n\n\n · ?\n\n\n\n\n\n · .\n\n\n\n\n\n\n\n\n\n\n\n ·  ])\n\n · .")\n\n · )\n\n\n\n\n\n\n\n · !).\n\n  *(init:  Generates ·  Thus ·  registering ·  issuing ·  synthes)*
- `query S_z`: .\n\n\n\n\n\n\n\n\n\n\n\n · ...)\n\n · ").\n\n · )\n\n\n\n\n · )\n\n\n\n\n\n\n\n · ...]\n\n · ”.\n\n · !).\n\n  *(init:  Generates ·  "-> · Assembler ·  registering · creens)*
- `query R`: etri · bsites · rir · ,** ·  Charg · chet ·  œ · iza  *(init: ests ·  yourself · üss ·  War · igue)*
- `query R_z`: ，在 · ,status · ，并 · _DOUBLE · ]:\n\n\n · rir · adan · (double  *(init: ests ·  War · ..\n\n · üss · ..\n)*

**Top keys:**

-  such a compelling show⏎⏎Let me quickly tell you⟪ why⟫ Indian Idol
-  to announce the launch of their Indiegogo⟪ project⟫ for "
-  identify lilies and orchids.⏎⏎⏎    Lilies⟪ and⟫ orchids
-  on the QB Inquirer, we will be telling⟪ you⟫ of it
-  follow-up to his popular (and insightful) work⟪,⟫ A Brave
-  disorder.)⏎⏎The term "schizophrenia" is⟪ an⟫ inadequate and
-  Luna Moth (Actias luna) is⟪ a⟫ lime-green
-  I want us to explain first that they are cryptocurrencies⟪.⏎⏎⟫1.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- quirer, we will be telling you of⟦ it⟧  →   we will be telling you of⟪ it⟫.  (0.55, h15)
- . You call the police.⏎⏎We turn⟦ to⟧  →   call the police.⏎⏎We turn⟪ to⟫ police  (0.78, h15)
-  self-interest of those who make it and⟦ those⟧  →   the enlightened self-interest of those⟪ who⟫ make  (0.55, h15)
- 1⏎⏎My "favorite" misint⟦ep⟧  →  My "favorite" misint⟪ep⟫ret  (0.44, h15)
-  our full website disclaimer.⏎⏎Calculate your Daily⟦ Int⟧  →   values provided by the Daily Int⟪ake⟫ Calcul  (0.14, h15)
- . I enjoyed the book, but I⟦ enjoyed⟧  →   Stay. I enjoyed the book⟪,⟫ but  (0.28, h15)

### L9 kv0

#### L9 kv0 c36 (head h0) — work 0.095, rate 0.485 | cos(k, init)=0.58, cos(q, init)=0.83, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · ']))\n\n · "}\n\n · '))\n\n · __)\n\n\n · """\r\n\r\n · })\n\n\n · '))\n\n\n  *(init: tbody · ==========\n · *******\n · ()))\n\n · })\r\n\r\n)*
- `key S_z`: ierrez · ANTE · formatted · USE · loo · 수 · 033 ·  -*-\n  *(init:  the · tbody · the · -the · The)*
- `key R`: ses · =o ·  BIT ·  damn ·  Pitt ·  ben ·  #@ · encent  *(init: ses ·  above ·  aforementioned ·  latter · oretical)*
- `key R_z`:  BIT · =o ·  Pitt · %M ·  Sk · cnt ·  ben · \tcnt  *(init:  above ·  aforementioned · ses · oretical · claimer)*
- `query S`:  vastly ·  freaking ·  largely ·  abound ·  understandably ·  somehow ·  squarely ·  arguably  *(init:  eclectic ·  shimmer ·  vastly ·  swirling ·  flurry)*
- `query S_z`:  footh ·  shimmer ·  frivol ·  flurry ·  airst ·  gleich ·  zeit ·  slew  *(init:  frivol ·  puff ·  gleich ·  splice ·  langue)*
- `query R`:  a ·  co ·  the ·  only ·  over ·  either ·  your ·  wast  *(init:  a ·  % ·  co · unden · ija)*
- `query R_z`:  a ·  the ·  co ·  only ·  automatically ·  over ·  * ·  providing  *(init:  a ·  % · ierung ·  automatically ·  co)*

**Top keys:**

-  for vets, and put it right in front of⟪ the⟫ users."⏎⏎
-  because you have hundreds of email accounts and going with⟪ the⟫ above mentioned
-  continue everyday".⏎⏎These two individuals have come together for⟪ the⟫ sole purpose
- ? Look for a prolonged Saturn transit. Despite having⟪ the⟫ interpretation from
-  sales in their biggest foreign market.The Trump administration sees⟪ the⟫ trade war
-  find new recruits and make sure we remain sustainable in⟪ the⟫ long term
-  are still vulnerable. There remains the difficulty in delivering⟪ the⟫ same level
-  transaction. Each method may yield a different value;⟪ the⟫ highest of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Emerg Infect Dis. 2007⟦;⟧  →  ⟪⏎⏎⟫Volume  (0.87, h1)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.97, h0)
- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.89, h0)
-  cerevisiae. eLIFE.⟦ ⟧  →  ⟪•⟫ E  (0.76, h0)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  ⟪Crow⟫dfunding  (0.89, h1)
-  quote from Thomas Jefferson:⏎⏎“If a nation⟦ expects⟧  →  ⟪Tag⟫ Archives  (0.76, h0)

#### L9 kv0 c121 (head h1) — work 0.027, rate 0.479 | cos(k, init)=0.46, cos(q, init)=0.86, cos(k, q)=+0.44

**Lens reads (trained; init in parentheses):**

- `key S`:  velocities ·  meticulously ·  longitudinal ·  cardiovascular ·  comprehensive ·  hypertension ·  reconnaissance ·  streamlined  *(init:  understandably ·  meticulously ·  incredibly ·  burgeoning ·  predominantly)*
- `key S_z`:  StreamReader · _completion · .concatenate ·  velocities ·  venez ·  longitudinal ·                                             · .ResponseBody  *(init:  passionately ·  throughput ·  vehement ·  exceptionally ·  longitudinal)*
- `key R`: ).\n\n · .\n\n · ,.\n\n · ).</ · ).\n · ). · ).\n\n\n · /.\n\n  *(init: —\n\n · .\n\n · bard · asio ·  —\n\n)*
- `key R_z`: ).\n\n · .\n\n · ,.\n\n · ). · ).</ · ).\n · ].\n\n · /.\n  *(init: .\n\n · —\n\n · bard ·  Furthermore ·  Therefore)*
- `query S`:  onslaught ·  understandably ·  burgeoning ·  unnecessarily ·  underway ·  brilliance ·  brilliantly ·  abound  *(init:  onslaught ·  understandably ·  underway ·  brilliance ·  unnecessarily)*
- `query S_z`:  uncompressed · unfinished ·  perseverance ·  archetype ·  competency ·  responsibilities · autocomplete ·  firepower  *(init:  brilliance ·  reiterated ·  underway ·  unparalleled ·  arrogance)*
- `query R`: .\n\n · ).\n\n · .\n · ).\n · ). · :\n\n · .\n\n\n\n · .\r\n\r\n  *(init: .\n\n · . · .\n · :\n\n · .\n\n\n\n)*
- `query R_z`: .\n\n · .\n · ).\n\n · ). · ).\n · .[ · .\n\n\n\n · .");\n  *(init: .\n\n · . · .\n · .\n\n\n\n · .[)*

**Top keys:**

-  a better lifetime chance of dying from accidental drowning (⟪1⟫ in 
-  for greatness and he isn't stopping anytime soon.⟪ "⟫I just
-  so clueless that the guy is into her.⟪ ⏎⟫9.
-  command from the epitimy of HELL!!!!!⟪ ⏎⟫      And
-  insight. The patient gradually progresses toward dementia and paralysis⟪.⏎⏎⟫Pell
-  Definitely their worst A-side after becoming major for sure⟪.⏎⏎⟫3.
-  lemonade and specialty drinks, as well as desserts⟪,"⟫ Trist
-  relationship between her son and the young woman from developing⟪.⏎⏎⏎⟫One of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , I can’t help but enjoy it⟦ nonetheless⟧  →  ella” by a long shot⟪.⏎⏎⟫2  (0.37, h1)
-  I know I'm the minority in this⟦ situation⟧  →  . Being broke is no joke⟪ haha⟫⏎  (0.29, h1)
- , as well as desserts," Trist⟦ano⟧  →   themselves," Jednorowicz⟪ notes⟫.  (0.25, h1)
-  or slipping (1 in 6,⟦500⟧  →   of dying from accidental drowning (⟪1⟫ in  (0.41, h1)
-  we could face if emissions continue to grow⟦ unchecked⟧  →   about climate change or adapt,⟪ said⟫ Ana  (0.44, h1)
-  some develop underground stems called stolons⟦.⟧  →   the flower that holds the pollen⟪.⏎⏎⏎⟫     (0.27, h1)

#### L9 kv0 c81 (head h1) — work 0.020, rate 0.500 | cos(k, init)=-0.05, cos(q, init)=0.05, cos(k, q)=-0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  largely ·  outright ·  preferably ·  oddly ·  squarely ·  arguably ·  consist ·  supposedly  *(init: ')}\n · ()))\n\n · )'],\n · STIT ·  )),\n)*
- `key S_z`:  consist ·  outright ·  hover ·  plaster ·  headings ·  consisting ·  handing ·  Phill  *(init:  ': · olumn ·  स · • ·  ・)*
- `key R`:  staples · lington ·  \n · UTOR ·  &# ·  Solic ·  [...]\n\n · terra  *(init:  ]\n ·  $\n ·  ]]\n ·  _\n · $\n)*
- `key R_z`:  miser · lington ·  staples · /title ·  gost ·  Solic · IZ · UTOR  *(init:  ]]\n ·  $\n ·  ]\n · ]]\n · ]\n)*
- `query S`: ()))\n\n · """\r\n\r\n · '))\n\n · """\n · """\n\n · '})\n\n · '])\n\n · ')\r\n\r\n  *(init: """\r\n\r\n · !"\n · )]\n\n ·  :\r\n · ,F)*
- `query S_z`: """\n · ."""\n · ...">\n · """\r\n · ()))\n\n · **\n\n · '})\n\n ·  """\r\n  *(init: ."]\n ·  +\r\n · <table · ="\n ·  :\r\n)*
- `query R`: off · [,] ·  Off · OF · Off ·  Outlet · offs · beth  *(init:  ]\n ·  $\n · '\n · "\n · my)*
- `query R_z`: off · Off · [axis · _ass ·  hors · OF ·  Off ·  Outlet  *(init:  $\n ·  ]\n · %\n · '\n · )'\n)*

**Top keys:**

-  Look at the center of the flowers to identify l⟪ilies⟫ and orch
- 9⏎⏎Expelled from its Manta military base⟪ in⟫ Ecuador from
-  knowing you guys" i cough before ending the call⟪.⟫ "i
-  this when he decided to play king of the castle⟪.⟫ He's
-  hack⏎⏎⏎⏎  • IKEA LACK TV unit⟪.⟫ ($50
-  the moment, last was 34 days previous was⟪ ⟫33 and
-  18, 2013, with Disney Infinity⟪ and⟫ the train
-  the time he refused to rent apartments to black people⟪,⟫ or the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Jefferson, “it expects what never was⟦ and⟧  →   said Jefferson, “it expects⟪ what⟫ never  (0.48, h1)
-  didn't have to clean my house pre⟦ and⟧  →   have to clean my house pre⟪ and⟫ post  (0.90, h1)
-  balance me out?⏎no reactions⏎⏎comments⟦ (⟧  →  ⟪S⟫oya  (0.47, h1)
-  the people, by the people, and⟦ for⟧  →   of the people, by the⟪ people⟫,  (0.40, h1)
-  Answers 9⏎⏎up vote 2⟦ down⟧  →   in advanced!!⏎⏎share¦im⟪prove⟫ this  (0.46, h1)
-  You wont have to worry about life and⟦ it⟧  →   anymore humiliation or pain. You⟪ wont⟫ have  (0.20, h1)

#### L9 kv0 c99 (head h1) — work 0.019, rate 0.389 | cos(k, init)=0.74, cos(q, init)=0.78, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`: ]]\n\n · )}\n\n · )])\n\n · ]]\n · }\r\n\r\n · })\n\n · }}\n · }))\n\n  *(init: })\n\n\n · )]\n\n · }\n\n\n · })\n\n · '))\n\n)*
- `key S_z`: )`\n · ]] · }}\n · ]]\n ·  ]] · }}} · ).</ · .")\r\n  *(init: ...)\n\n · \xa0\n · }}\n · }}\n\n · ]]\n)*
- `key R`: \xa0\xa0\xa0\xa0 ·  ¦ · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0\xa0 ·  ¦\n\n · \xa0\xa0\xa0\xa0\xa0\xa0\xa0 · ى · \xa0\xa0  *(init: ¦$ · ¦\n\n · gs · %\n\n · ]:=)*
- `key R_z`:  ¦ ·                        · *: ·  ¦\n\n ·                    ·  *\n\n · grunt ·                       *(init: ¦\n\n · ¦$ · %\n\n · :* · gs)*
- `query S`:  hopefully ·  vastly ·  understandably ·  ironically ·  nostalgia ·  ...\r\n ·  thankfully ·  desperately  *(init:  :)\n\n · ~\n\n · })\n\n ·  ;)\n\n · ))))\n\n)*
- `query S_z`:  ...\r\n · [:]\n ·  ¦¦\n · "\'\n ·  ^\n ·  []\n\n · \\\r\n ·  <>\n  *(init:  []\n\n ·  ...\r\n ·  []\r\n\r\n ·  »\n\n · ==\n)*
- `query R`: \n\n · \n\n\n · ???\n\n · \n · \n\n\n\n · [S · \u200b\n\n · ?\n\n\n\n  *(init: \n\n · \n\n\n · \n · ?: · ???\n\n)*
- `query R_z`: \n\n · ???\n\n ·  ""\n\n · \n\n\n · \u200b\n\n · [S ·  []\n\n · \n\n\n\n  *(init: \n\n · \n\n\n · \u200b\n\n · ???\n\n · %\n\n)*

**Top keys:**

-  out?⏎no reactions⏎⏎comments (7)⏎⏎ ⟪ •⟫ Hiya
-  deviation of his philosophy.⏎⏎⏎anilkurup said⟪...⏎⏎⟫The allegation
-  mean thank you, Indian Idol!⏎⏎⏎megan said⟪...⏎⏎⟫i haven
-  • Component/s: None⏎    • Labels:⏎⏎⏎⟪     ⟫ I have
- ishun Sonomono (Less Vocal)⏎⏎1⟪.⟫ Go!
-  are beyond the scope of this guide, include⏎⏎⟪Factors⟫ Contributing
-  the similar title.smoke⏎⏎Predator of Flame⟪⏎⏎⟫Laura a
-  bet on it if it was a production server.)⏎⏎⟪share⟫¦im

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- UUU HE ROCKS DA SOCKS⟦!!!⏎⏎⟧  →  , Indian Idol!⏎⏎⏎megan⟪ said⟫...⏎⏎  (0.50, h1)
-  simply allow RDC connections locally.⏎⏎share⟦¦⟧  →   in advanced!!⏎⏎share¦im⟪prove⟫ this  (0.13, h1)
-  I took clomid :) good luck x⟦⏎⏎⟧  →   balance me out?⏎no reactions⟪⏎⏎⟫comments  (0.30, h1)
-  you need, at what frequency.⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.30, h1)
- , you'll find more options.⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.42, h1)
-   • Melissa ♥ Dog Lover ♥ Martin⟦⏎⟧  →    • Tatiana⏎   ⟪ ⟫201  (0.14, h1)

### L9 kv1

#### L9 kv1 c72 (head h3) — work 0.049, rate 0.339 | cos(k, init)=0.65, cos(q, init)=0.65, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`: The ·  The ·  the · .The · -the · >The · /The · -The  *(init: ()))\n\n · })\r\n\r\n · IFO ·  -*-\n · ')}\n)*
- `key S_z`: 033 · tbody · .opendaylight · _COMM ·                         · _SOCKET · ени · _lb  *(init: -the · -The ·  the · /The · .The)*
- `key R`: ses ·  following ·  same · oret · oretical ·  rest · od ·  slightest  *(init: ses ·  aforementioned ·  corresponding ·  above ·  latter)*
- `key R_z`:  worst · ses · ovah · /")\n · oret ·  rest ·  worse · cnt  *(init:  aforementioned · [:] ·  above ·  sprawling · ses)*
- `query S`:  arguably ·  largely ·  hopefully ·  vastly ·  ostensibly ·  abound ·  supposedly ·  freaking  *(init:  hefty ·  eclectic ·  topp ·  sleek ·  slated)*
- `query S_z`:  ostensibly ·  arguably ·  presumably ·  reportedly ·  envis ·  slated ·  prevalent · /xhtml  *(init:  footh ·  Hearth ·  WON ·  ’ ·  Stellar)*
- `query R`:  [ ·  w ·  favorite ·  research ·  worth · оя · ichten · provided  *(init:  [, · оя ·  [ ·  fi ·  OFF)*
- `query R_z`:  w · provide ·  [ · provided · osemite ·  providing ·  Adam ·  El  *(init: оя ·  [ ·  OFF ·  Fors ·  [,)*

**Top keys:**

-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat
-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
-  power and water infrastructure projects I propose smaller projects on⟪ the⟫ village and
-  during ovulation.⏎    FSH is released at⟪ the⟫ start of
-  and open data, which brought value and purpose to⟪ the⟫ data—
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.98, h3)
-  starting reference point for forecasting? http://⟦www⟧  →  ⟪Take⟫ the  (0.89, h3)
-  For Download⏎Last checked : 21⟦ Minutes⟧  →  ⟪Read⟫ The  (0.92, h3)
-  Landry in "Gabrielle."⏎⟦(⟧  →  ⟪Review⟫:  (0.93, h3)
- —March 2007⏎⏎⏎Escher⟦ich⟧  →  ⟪⏎⏎⟫Volume  (0.97, h3)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.93, h2)

#### L9 kv1 c30 (head h2) — work 0.018, rate 0.372 | cos(k, init)=0.63, cos(q, init)=0.75, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`: Behaviour · !!!! · ,… ·  :-) ·  adaptation · behavior ·                             \n · shader  *(init:  influenced ·  influences ·  influence ·  association · .resolution)*
- `key S_z`:                             \n · behavior · ,… · ________________________________ · Behaviour · Assembler · shader · _shader  *(init: .resolution · affected · .picture · quarters ·  parentheses)*
- `key R`: lus · uzu · alus · ALAR · \xa0\xa0 · alta · mall · quito  *(init: their · nero · êm ·  themselves · ).\n\n)*
- `key R_z`: .kwargs ·  meets ·  Walnut · _placement · quito · uzu ·  Phillies · \ty  *(init:  Gos · listen · nero · But · .\n\n)*
- `query S`:  armor ·  asthma ·  paints ·  artillery ·  distraction ·  substantially ·  armour ·  asphalt  *(init: \n \n ·  aggregation ·  upholstery ·  Structure ·  attribution)*
- `query S_z`: .attach ·  Attach · Attribute ·  Massage · massage ·  asthma · _atts ·  divid  *(init:  ................................ ·  Attr · ---------------- · ParameterValue ·  suffix)*
- `query R`:  impress ·  Upon · 11 ·  If · ault ·  When ·  On · rite  *(init: 11 · \xa0 ·  When · \n\n ·  impress)*
- `query R_z`:  If · 11 ·  Upon ·  impress ·  When · 13 · rite · If  *(init: 11 ·  When · When ·  impress ·  If)*

**Top keys:**

-  stay balanced up there forever. Activity is not enough⟪.⏎⏎⏎⟫Is e
-  Sortie⏎⏎We are finally doing something evil-like⟪.⏎⏎⏎⟫It is
-  unknown cause" is a better term. 1⟪.⏎⟫If we
- , but I enjoyed the movie that much more.⟪ ⏎⟫2.
-  form of sacred offering at temples adorned with erotic sculptures⟪.⏎⟫Rit
-  (edit: I failed you, I’m sorry⟪)⏎⟫Short note
- . Peak⏎⏎The Problem of Crimes Against Tourists⟪⏎⏎⟫This guide
-  These associations increase the effective impact of your message overall⟪.⏎⟫Perspectives

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  her son and the young woman from developing⟦.⏎⏎⏎⟧  →   are easy enough to live with⟪.⏎⏎⏎⟫Much  (0.51, h2)
-  up there forever. Activity is not enough⟦.⏎⏎⏎⟧  →   the action/activity conundrum⟪.⏎⏎⏎⟫1  (0.37, h2)
-  word ‘BLOATING’ be arranged⟦?⏎⏎⏎⏎⟧  →  age is still there) ?⟪⏎⏎⏎⏎⏎⏎⏎⟫A  (0.41, h2)
-  the Truman administration's partiality towards Israel⟦.⏎⏎⟧  →   their differences as friends and allies⟪.⏎⏎⟫     (0.35, h2)
-  center of the flower that holds the pollen⟦.⏎⏎⏎⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.39, h2)
-  from the barbaric deviation of his philosophy⟦.⏎⏎⏎⟧  →   barbaric deviation of his philosophy⟪.⏎⏎⏎⟫an  (0.68, h2)

#### L9 kv1 c73 (head h3) — work 0.017, rate 0.545 | cos(k, init)=0.59, cos(q, init)=0.51, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · _estimators · ']))\n\n · __)\n\n\n · .generated · SendMessage · Certificates · umno  *(init: ()))\n\n · """\n\n\n · '))\n\n\n · """\r\n\r\n · ))\r\n\r\n)*
- `key S_z`: gings · endants · USE · ierrez · .generated · scribed · ANTE · 929  *(init: Products · __':\n · verified · isors · askets)*
- `key R`:  Golden ·  when ·  pass · kest · enn · =o ·  Capcom · elier  *(init:  when · Seat · STA · atic ·  protective)*
- `key R_z`:  Capcom · =o ·  pass ·  when ·  Storm ·  Golden ·  camper · elier  *(init:  when · Seat · STA · Conv · When)*
- `query S`:  freaking ·  weird ·  sparkle ·  lust ·  stuff ·  vastly ·  nerd ·  glorious  *(init: ()))\n\n · !!!!\n\n · """\r\n\r\n ·  MYSQL · ))))\n\n)*
- `query S_z`:  dipping ·  suing ·  lust ·  invokes ·  dips ·  pillow ·  cavern ·  airst  *(init:  MYSQL · .sqrt · .fm ·  pakistan ·  Dresses)*
- `query R`:  home · -home ·  here ·  above ·  required · andom ·  band ·  eventually  *(init: [,] ·  Same · '</ · -san · rank)*
- `query R_z`:  required · -home ·  here · andom ·  above ·  implied ·  match ·  matched  *(init:  Same · .same · [,] · -san ·  _____)*

**Top keys:**

-  option is if you have a VPN set up to⟪ the⟫ remote office
-  php statdard IMAP library.⏎⏎  ⟪1⟫. Write
-  Therefore a Jupiter transit can bring you blessings of the⟪ items⟫ is best
- 2, then the quantity of water to be further⟪ added⟫ is:⏎⏎⏎⏎⏎⏎
- . In case there is a shot at going up⟪ the⟫ rooftop yourself
-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
-  it became time to drill, just how vacuous⟪ the⟫ surface the
-  that aspirin, at full dose, is probably⟪ the⟫ most effective

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  happy? Choose a Jupiter transit. Carry⟦ out⟧  →   Choose a Jupiter transit. Carry⟪ out⟫ the  (0.32, h3)
-  post party, and everyone knew the start⟦ and⟧  →   party, and everyone knew the⟪ start⟫ and  (0.90, h3)
-  or have ever wanted to protect? Do⟦ you⟧  →   concerns me? Do you really⟪ want⟫ everyone  (0.58, h3)
-  the ratio is to be 1 :⟦ ⟧  →   water is 2 : ⟪1⟫.  (0.33, h3)
-   • What type of data are you⟦ trying⟧  →   to capture? If you look⟪ to⟫ trade  (0.65, h3)
- . startFile() and closeFile()⟦ still⟧  →   getAdditionalBlock() does not⟪ need⟫ to  (0.73, h3)

#### L9 kv1 c29 (head h2) — work 0.016, rate 0.470 | cos(k, init)=0.67, cos(q, init)=0.86, cos(k, q)=+0.68

**Lens reads (trained; init in parentheses):**

- `key S`:  cities ·  countryside ·  lakes ·  city ·  Midwest ·  urban ·  suburb ·  NYC  *(init:  London ·  Riverside · London ·  Papua · Radians)*
- `key S_z`:  Midlands ·  cities ·  lakes ·  Lakes ·  seaside · Seattle ·  Riverside ·  Dallas  *(init:  Riverside ·  Papua ·  LATIN ·  Norfolk ·  Netherlands)*
- `key R`: where ·  where ·  hosting · isphere ·  Where ·  hosts · Where · Republic  *(init:  where · where ·  suburbs ·  areas ·  area)*
- `key R_z`: where ·  where · Where · isphere ·  Where ·  hosting · Republic ·  suburbs  *(init:  suburbs ·  countries ·  where · where ·  hemisphere)*
- `query S`:  cities ·  city ·  countryside ·  London ·  countries ·  beaches ·  coastal ·  suburb  *(init:  cities ·  London ·  city · London ·  rivers)*
- `query S_z`:  beaches ·  London ·  Southampton ·  Pennsylvania · .country ·  seaside ·  cities · 北  *(init: London ·  London ·  city ·  Midlands ·  Rome)*
- `query R`:  hosting ·  environments ·  environment ·  inhabitants ·  env ·  towns ·  host ·  hosts  *(init:  inhabited ·  country ·  hosting ·  continent ·  inhabitants)*
- `query R_z`:  environments · country ·  hosting ·  env · -wide ·  harb ·  environment ·  inhabitants  *(init: country ·  country ·  inhabited ·  climates ·  hosting)*

**Top keys:**

-  sitting in South Africa. Our Head office is in⟪ USA⟫. I
-  there are plans to extend it to other cities and⟪ towns⟫ in Saskatchewan
-  among tourists, local businesses, and host governments and⟪ communities⟫.1
- 1,200 people a day are moving to the⟪ state⟫, so
-  to heat, and how these mortality rates vary across⟪ countries⟫.⏎⏎Studies
- massive black holes exist in the centers of most⟪ galaxies⟫. In
-  for the US air force and army. South American⟪ states⟫ immediately called
- 571 Guillermo Furniture Store Concepts Paper Sonora,⟪ Mexico⟫ was the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  ode to the human spirit unfolds in a⟦ Montreal⟧  →   the human spirit unfolds in a⟪ Montreal⟫ choir  (0.97, h2)
- 200 people a day are moving to the⟦ state⟧  →   a day are moving to the⟪ state⟫,  (0.64, h2)
-  prices.⏎⏎In addition, Sonora began⟦ to⟧  →   prices.⏎⏎In addition, Son⟪ora⟫ began  (0.39, h2)
- , not least for South East Asia,⟦ which⟧  →  , not least for South East⟪ Asia⟫,  (0.67, h2)
-  there are plans to extend it to other⟦ cities⟧  →   plans to extend it to other⟪ cities⟫ and  (0.73, h2)
-  black holes have also been discovered in neighboring⟦ galaxies⟧  →   exist in the centers of most⟪ galaxies⟫.  (0.44, h2)

### L9 kv2

#### L9 kv2 c102 (head h5) — work 0.124, rate 0.486 | cos(k, init)=0.28, cos(q, init)=0.60, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`: .Fixed · ANTE · _DELAY · HOOK · .Fl · ()))\n\n · _Remove · Delay  *(init:  portrays ·  beautifully ·  freaking ·  abound ·  portraying)*
- `key S_z`: ANTE · .Fixed · .Integer · 円 · ucch · .Binary · _PRIVATE · HOOK  *(init:  Bolivia ·  behaves ·  behaving ·  Vogue ·  vida)*
- `key R`: lichkeit · erb · oci · ade · abl ·  or ·  of ·  #@  *(init: 话 · etti · ).__ · loff · ând)*
- `key R_z`: oci · lichkeit · acy ·  of · – · abl · .apache ·  assumption  *(init: 话 · cação ·  Bru · etti · loff)*
- `query S`:  freaking ·  sheer ·  very ·  strangely ·  oddly ·  purely ·  hugely ·  vastly  *(init:  pretty ·  portraying ·  very ·  physical ·  visual)*
- `query S_z`:  upper · ’es ·  paternal · 稍 · \tthe ·  bloody ·  Upper ·  airst  *(init: visual ·  portraying ·  Produ ·  buoy · (media)*
- `query R`: \xa0 · , ·  flex ·  ( ·  [ ·  and ·  pro ·  at  *(init: \xa0 · ota · \xa0\n ·  comps ·  At)*
- `query R_z`: , ·  flex ·  ( ·  Hmm · HTTPS ·  True · \xa0 ·  and  *(init:  At ·  __ ·  und ·  Und · \xa0)*

**Top keys:**

-  with paracetamol first before trying an anti⟪-inflammatory⟫ painkiller
- () still needs to acquire the global FSNamesystem⟪ lock⟫ because it
-  that belly fat to the key. As a positive⟪ note⟫ on how
- -scale alternating current power production facilities let us encourage direct⟪ current⟫-based home
-  make conversation. This helps you to communicate on mutual⟪ ground⟫.⏎⏎Pre
-  isn't blind... Think of is as sweet pure⟪ bliss⟫ and ignorance
-  tax treatment for the league will transform them into quasi⟪-government⟫al agencies
- ell TV, we can make our application data-m⟪ine⟫ Youtube to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  e-learning is nothing but a new coat⟦ of⟧  →  ⟪Say⟫ it  (0.86, h4)
-  Trade War? But Trump is also playing⟦ with⟧  →  ⟪﻿⟫Us  (0.89, h4)
-  held, and it's nowhere near as⟦ p⟧  →  ⟪Not⟫ So  (0.86, h4)
-  or the brain undergoes a sudden acceleration⟦/de⟧  →  ⟪Brain⟫ Injury  (0.88, h4)
-  but it failed miserably. Seattle's⟦ Public⟧  →   Sports Leagues or Teams Public⟪ Entities⟫?⏎⏎  (0.46, h4)
-  ¦ Main Page⏎⏎Chapter 5:⟦ My⟧  →  ⟪Chapter⟫   (0.93, h4)

#### L9 kv2 c40 (head h4) — work 0.096, rate 0.486 | cos(k, init)=0.35, cos(q, init)=-0.03, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`: ')])\n ·  the · ")} ·  a ·  an · )'],\n · ')] · \')")\n  *(init:  the · the · -sh ·  The · ')),\n)*
- `key S_z`: tbody · }}" ·         · . ·             · ] · ']} · _SOCKET  *(init:  the · the · of ·  with ·  for)*
- `key R`: eking ·  technically · 'll ·  "]" · ses · xEF · oint ·  slightest  *(init: —is · ancel · sonian · Wnd · %%\n)*
- `key R_z`:  "]" · eking · xEF ·  ve ·  Herr ·  Charset ·  technically ·  OPTIONAL  *(init: Wnd ·  MessageBox · AVE · _cp · %%\n)*
- `query S`:  arguably ·  largely ·  squarely ·  primarily ·  ostensibly ·  notoriously ·  understandably ·  vastly  *(init:  Ar · Al ·  Al · fl · Fl)*
- `query S_z`:  wohl ·  notoriously · formerly ·  arguably · -thumb ·  ostensibly ·  bureaucr ·  formerly  *(init: /ag · fl · /pol ·  Ar · -fl)*
- `query R`:  at ·  that · , ·  Ba ·  tourist ·  directly ·  ba · -oriented  *(init: his · acia · tem · pbs · bs)*
- `query R_z`:  at ·  that ·  Ba · , · -oriented ·  directly ·  tourist ·  ba  *(init: tem · pbs · acia · nz · _interp)*

**Top keys:**

-  using Youtube as their primary platform. More information about⟪ the⟫ company can
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
- ? Look for a prolonged Saturn transit. Despite having⟪ the⟫ interpretation from
-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat
-  nits to pick:⏎⏎  1. For⟪ the⟫ love of
-  would not be a disaster for China, mainly because⟪ the⟫ U.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Lee⏎⏎I’ve reviewed themes for N⟦AR⟧  →  ⟪K⟫ur  (0.95, h4)
-  (2004)⏎⏎by Ronald W.⟦ Gl⟧  →  ⟪201⟫5  (0.98, h4)
- ⏎  • Postal Address⏎    Post⟦b⟧  →  ⟪•⟫ E  (0.94, h4)
-  study binaryoptions brokers org Peters and P⟦lo⟧  →  ⟪Gain⟫ up  (0.94, h4)
- : zhi-gnas). According to⟦ Jam⟧  →  ⟪Psych⟫ology  (0.86, h4)
- ness⏎⏎by the late Carl C.⟦ P⟧  →  ⟪Thursday⟫,  (0.98, h4)

#### L9 kv2 c18 (head h4) — work 0.043, rate 0.443 | cos(k, init)=0.51, cos(q, init)=0.58, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  along ·  mainly ·  aside ·  revealed ·  across ·  revealing ·  largely ·  around  *(init:  throughout ·  gripping ·  along ·  rewarding ·  inspiring)*
- `key S_z`:  along · ended · inded ·  alone · along · aring · ending ·  ranging  *(init: ighting · ielding · -growing ·  gripping · igrate)*
- `key R`: WARDS · /from · wards ·  various ·  either · sci · Compat · /by  *(init: gether ·  the ·  either · /from · /at)*
- `key R_z`: WARDS · achi · sci · /from · CHAIN ·  various ·  providing · uffman  *(init:  the · gether · Slow · .tool ·  multiple)*
- `query S`:  abound ·  believable ·  relate ·  widen ·  revealing ·  darling ·  undeniable ·  reveal  *(init:  contribution ·  responding ·  contributions ·  attachment ·  supplementation)*
- `query S_z`:  revealed ·  declaration ·  narrowing ·  carve ·  widening ·  carving ·  divul ·  relate  *(init:  attachment ·  contribution ·  contraction ·  contributions ·  bindings)*
- `query R`:  from ·  by ·  with ·  of ·  that ·  to ·  on ·  against  *(init:  from ·  on ·  against ·  of ·  into)*
- `query R_z`:  by ·  from ·  of ·  to ·  with ·  that ·  towards ·  and  *(init:  from ·  on ·  of ·  against ·  towards)*

**Top keys:**

-  due to heat, and how these mortality rates vary⟪ across⟫ countries.⏎⏎
- , as a result, our perceptions are clouded⟪ by⟫ expectations.⏎⏎
-  reassures that our results are relevant⟪ for⟫ a wider
- -source spread is unknown and doubtless varies in relation⟪ to⟫ pretest
-  occupation of the past, of quaint island towns disconnected⟪ from⟫ the bust
-  I have not come across a song that IS tied⟪ to⟫ the series
-  Claire, I am by no means well trained up⟪ on⟫ this because
-  will read this book because you're already deeply involved⟪ in⟫ the story

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . Roofing materials are extravagant not neglect⟦ing⟧  →  ing materials are extravagant not neglect⟪ing⟫ to  (0.82, h4)
-  intemperate opinion took the sheen⟦ away⟧  →  perate opinion took the sheen⟪ away⟫ from  (0.46, h4)
-  results. Different earnings-based approaches are used⟦ depending⟧  →   or more of the methods depending⟪ on⟫ available  (0.56, h4)
- 're already deeply involved in the story and⟦ invested⟧  →   because you're already deeply involved⟪ in⟫ the  (0.35, h4)
-  find if a doctor examines you (ap⟦art⟧  →  's examination will be normal apart⟪ from⟫ the  (0.68, h4)
-  have not come across a song that IS⟦ tied⟧  →  ⟪K⟫ur  (0.85, h4)

#### L9 kv2 c92 (head h4) — work 0.028, rate 0.423 | cos(k, init)=0.57, cos(q, init)=0.50, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`:  mundane ·  powerhouse ·  homeowners ·  barrage ·  personality ·  variants ·  genome ·  framework  *(init:  resource ·  device ·  technology ·  stream ·  resources)*
- `key S_z`:  Prototype ·  Seam · DataBase ·  variants ·  DataSet ·  modem ·  DOMAIN ·  genome  *(init:  trophy ·  trophies ·  logfile ·  shader ·  codec)*
- `key R`:  that · (s ·  and ·  belonging · izes · /person · /system · ets  *(init:  that · owitz ·  Dann · acks · ups)*
- `key R_z`:  that · izes ·  of · (s · /person · ats · /con · /art  *(init:  that · owitz · .Factory ·  Dann · /person)*
- `query S`:  ubiquitous ·  nowadays ·  dubious ·  questionable ·  mainstream ·  weird ·  abound ·  destructive  *(init:  pharmaceutical ·  catastrophic ·  biological ·  psychedelic ·  destructive)*
- `query S_z`:  obesity ·  consumer ·  discontent ·  neb · -enabled ·  unfavorable ·  NEWS ·  COMMON  *(init:  cryptographic ·  gastrointestinal ·  pharmaceutical ·  neurological ·  biological)*
- `query R`: ’s · acco ·  entirely · ss · ess · ary · -rich ·  box  *(init: ’s · -type · ists · -related · -specific)*
- `query R_z`: ss · ’s · ################################################################ · ess ·  entirely · -rich · ary ·  There  *(init: -type ·  spe · ists ·  practices ·  apocalypse)*

**Top keys:**

-  what is different is dependent upon your own astrological⟪ chart⟫ which reveals
- %) are found in the submandibular gland⟪ duct⟫ with the
-  carbon coating wraps me again, latching the armor⟪ parts⟫ in place
-  block. The second method in invoked when a DFS⟪Client⟫ request a
- ⏎⏎Information on the use of egg whites in cocktail⟪ recipes⟫⏎⏎Raw
-  holes of stellar mass or greater.⏎Objects whose gravity⟪ field⟫ is too
- ologic investigation. Second, definitive assessment of genetic similarity⟪ relationships⟫ is challenging
-  ROCKS DA SOCKS!!!⏎⏎But i watched elimination⟪ episode⟫ of s

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  lock is still needed to maintain consistency across⟦ different⟧  →   lock for each one of these⟪ data⟫ structures  (0.09, h5)
-  already been wishing for or perhaps an unw⟦elcome⟧  →   your Venus is really a welcome⟪ experience⟫ that  (0.68, h4)
-  paint to stop dribbles during stormy⟦ climate⟧  →   self-destructs during fierce climate⟪ conditions⟫,  (0.83, h4)
-  outlook, Mozilla Thunderbird, Apple Mail⟦ client⟧  →   so easily with ANY imap client⟪ software⟫ as  (0.63, h4)
-  you why Indian Idol is becoming such a⟦ compelling⟧  →   4 is such a compelling⟪ show⟫⏎⏎  (0.48, h5)
-  you go a mile and it's a⟦ different⟧  →  ⟪What⟫ Are  (0.16, h5)

### L9 kv3

#### L9 kv3 c35 (head h7) — work 0.031, rate 0.417 | cos(k, init)=0.66, cos(q, init)=0.77, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`: ierrez · ()))\n\n ·  -*-\n · *******\n · ]))\r\n · "]))\n · ANTE · \')")\n  *(init: ()))\n\n · )]\n\n · })\r\n\r\n · ]))\r\n · '))\n\n)*
- `key S_z`: ierrez · tbody · chts · 033 ·  -*-\n · ('=' · ени · ANTE  *(init: :The · .The · -the · The · the)*
- `key R`: ses · oret ·  rest · oretical · ocratic · BLE · oint ·  same  *(init: ses ·  aforementioned ·  following · oretical ·  latter)*
- `key R_z`:  Kent · (cnt · BLE · \tcnt · oint ·  $$$ ·  //= · asa  *(init:  aforementioned · ses · oretical ·  following ·  easiest)*
- `query S`:  freaking ·  hugely ·  vastly ·  abound ·  glorious ·  hopefully ·  eclectic ·  largely  *(init:  eclectic ·  Zika ·  glamorous ·  vastly ·  flagship)*
- `query S_z`:  spraw ·  \u200b\u200b ·  PvP ·  eclectic ·  hearty ·  matchups ·  matchup ·  glamorous  *(init:  langue ·  splice ·  Zika ·  helicopt ·  draped)*
- `query R`:  using ·  a ·  live · _live ·  Zh · eprom ·  credit · using  *(init:  co ·  either ·  '${ ·  automatically ·  over)*
- `query R_z`:  using ·  Zh · _live ·  a · IV ·  leveraging · eprom ·  Val  *(init:  automatically ·  using · Over ·  either ·  Over)*

**Top keys:**

-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  or determine whether a buyer’s offer is reasonable.⏎⏎⟪The⟫ process can
- , it is unlikely you would die from it.⟪ The⟫ general consensus

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ด are a sudden surprise to find out⟦ you⟧  →  ⟪Have⟫ you  (0.91, h7)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.92, h7)
-  convulsions, irritability, difficulty⟦ in⟧  →  ⟪Thursday⟫,  (0.85, h7)
-  headaches, vomiting, dizziness and problems⟦ remembering⟧  →  ⟪Brain⟫ Injury  (0.77, h7)
-  shouldn't take you long: Skylanders⟦:⟧  →  ⟪The⟫ Biggest  (0.68, h7)
-  I'm aware of:⏎⏎1) "⟦The⟧  →  ⟪Thursday⟫,  (0.90, h7)

#### L9 kv3 c3 (head h7) — work 0.020, rate 0.450 | cos(k, init)=0.74, cos(q, init)=0.79, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`:  city ·  cities ·  Portland ·  Tucson ·  campus ·  London ·  downtown · Portland  *(init:  Louisville ·  cities ·  city · Denver · incinnati)*
- `key S_z`:  Junction ·  Tucson · ucson ·  Portland ·  Petersburg · .city ·  Mesa ·  city  *(init:  Louisville · Portland · .City ·  Moines · Denver)*
- `key R`:  where · where ·  vicinity ·  locations ·  Where · (where ·  location ·  inaccessible  *(init:  where · where · -area · (where ·  area)*
- `key R_z`:  where · (where · where ·  locations ·  vicinity ·  Where · Where ·  inaccessible  *(init: (where ·  where · where · -area ·  locations)*
- `query S`:  supposedly ·  vastly ·  desperately ·  Mormons ·  constantly ·  hateful ·  graffiti ·  cities  *(init:  city ·  cities ·  rivers ·  Cities ·  City)*
- `query S_z`: .Concat · .firstname · ffff ·  bombed ·  Bloomberg ·  mmap · (lon · gable  *(init:  City ·  city · .Concat · cities · .city)*
- `query R`:  locations ·  location · locations ·  Locations ·  Location · Locations · Location · _locations  *(init:  locations ·  geographical ·  geographic ·  location ·  cities)*
- `query R_z`:  locations ·  Locations ·  location · _locations · Locations · locations ·  geographical · Location  *(init:  geographical ·  geographic ·  locations ·  cities ·  counties)*

**Top keys:**

-  another Server running Windows Server 2003 on my⟪ network⟫. But
-  of this ode to the human spirit unfolds in a⟪ Montreal⟫ choir room
-  my clothes, and I head towards Fureai⟪ Park⟫.⏎⏎Confirm
-  similar products at lower prices.⏎⏎In addition, Son⟪ora⟫ began to
- . But there are plans to extend it to other⟪ cities⟫ and towns
-  a good goalie and he needs to get out of⟪ Toronto⟫ to save
- ⏎⏎I lugged the two items back to my⟪ office⟫, to
- ic helix in Brl1 is required for⟪ nuclear⟫ pore complex

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  conscious, running a school for impoverished kids⟦ in⟧  →   the human spirit unfolds in a⟪ Montreal⟫ choir  (0.58, h6)
-  operating out of Norway was interested in distribution⟦ in⟧  →   competitors currently only operating out of⟪ Norway⟫ was  (0.25, h7)
-  or the Artibonite ⟦Val⟧  →   or the Artibon⟪ite⟫   (0.43, h7)
-  But there are plans to extend it to⟦ other⟧  →   Program” is only offered in⟪ Regina⟫.  (0.45, h7)
- ant of being wrong, since hockey is⟦ played⟧  →   stop using that phrase "Canadian⟪ soil⟫"  (0.49, h7)
-  sitting in South Africa. Our Head office⟦ is⟧  →  ?⏎⏎I am sitting in South⟪ Africa⟫.  (0.52, h7)

#### L9 kv3 c47 (head h7) — work 0.019, rate 0.479 | cos(k, init)=0.46, cos(q, init)=0.85, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`:  muslim ·  Asian ·  Tamil · Muslim ·  Islamic · Languages · Islamic · irates  *(init:  muslim ·  Muslims ·  Muslim · Muslim ·  Islamic)*
- `key S_z`: irates · cimal · abis · ICODE · okers · rene · apanese · _languages  *(init:  muslim ·  Muslims ·  Muslim · Muslim ·  Islamic)*
- `key R`: .newaxis · aal · apy · Accent · ERN ·  banned ·  nation · ophile  *(init: -dominated · heimer · avian · techn · -leaning)*
- `key R_z`:  blends · aal · Accent ·  banned · Course · apy ·  mixes ·  technologies  *(init: -dominated · techn · heimer ·  Techn · avian)*
- `query S`:  mainstream ·  mainland ·  powerhouse ·  heavily ·  sporting ·  indoors · incoming ·  fierce  *(init:  ethnic ·  cultural ·  ancient ·  religions ·  unnatural)*
- `query S_z`: *_ ·  sporting · autiful ·  Lover ·  Sporting · incoming ·  euch ·  sports  *(init:  ethnic ·  ethn ·  Disease ·  religions · *_)*
- `query R`: langs · aso ·  genres · asp ·  specialization ·  specialty ·  genre · uno  *(init:  ethnicity ·  diversity ·  Islamic ·  ethnic ·  Muslim)*
- `query R_z`: Muslim · langs ·  Genre · Genre ·  Muslim · Islamic ·  genre ·  genres  *(init:  Islamic ·  diversity ·  ethnic ·  ethnicity ·  Muslim)*

**Top keys:**

- ' showers and told them to admire the "beautiful⟪ black⟫ bodies."⏎⏎
-  never read the Lord of the Rings books, high⟪ fantasy⟫
- -based home systems that can be powered by solar or⟪ wind⟫. A
-  embarrassed at the welcome. Dressed in a path⟪an⟫ suit that
-  pelleted feed made with unsustainable ingredients, such as⟪ GMO⟫ soybeans
-  Vigorous activity, e.g. significant amounts of⟪ sport⟫ or stren
-  compromise and loss of trust of its data. Crypt⟪ocurrency⟫ mining malware
-  cups of warm fluids a day. Not all caffe⟪inated⟫ of course

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  heavily armed soldiers from the Task Force with⟦ Chin⟧  →   soldiers from the Task Force with⟪ Chin⟫ook  (0.78, h7)
-  my day with a cuppa. Green⟦ or⟧  →   day with a cuppa.⟪ Green⟫ or  (0.87, h7)
-  rather than provide power lines and large-scale⟦ alternating⟧  →   provide power lines and large-scale⟪ alternating⟫ current  (0.58, h7)
-  unsustainable ingredients, such as GMO soybeans⟦ and⟧  →   unsustainable ingredients, such as GMO⟪ soy⟫beans  (0.45, h7)
-  example, if you are pregnant or breast⟦-⟧  →  , if you are pregnant or⟪ breast⟫-  (0.81, h7)
-  the Lord of the Rings books, high⟦ fantasy⟧  →   of the Rings books, high⟪ fantasy⟫  (0.74, h7)

#### L9 kv3 c27 (head h6) — work 0.017, rate 0.529 | cos(k, init)=0.07, cos(q, init)=0.24, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  plight ·  thing ·  blatant ·  ostensibly ·  piece ·  largely ·  goofy ·  congreg  *(init:  kind ·  ple ·  Ack · ristol · bek)*
- `key S_z`:  plag · phot ·  aujourd ·  congreg ·  langu · qml ·  outfit ·  plight  *(init:  ple ·  Ack · iscopal · remark · ristol)*
- `key R`: ...\n\n\n · &quot ·  staples ·  barr ·  \\\n ·  pá · itness ·  ................  *(init: anno ·  involve ·  Méd · anyl ·  chew)*
- `key R_z`:  barr ·  staples ·           ·  REGARD ·  pá · ID · -file ·  ................  *(init:  involve · 'label ·  chew ·  conven ·  trou)*
- `query S`: ')\r\n\r\n · ()))\n\n · """\r\n\r\n · '))\n\n\n · })\n\n\n · ]\r\n\r\n · """\n\n · ))\r\n\r\n  *(init: .')\n\n · >\n\n\n · })\n\n\n · })\r\n\r\n ·  }\n\n\n)*
- `query S_z`: ')\r\n\r\n · """\n\n\n · ()))\n\n · __)\n\n\n · '))\n\n\n · ');\n\n\n · ')\n\n\n · ]\n\n\n  *(init: PARTMENT · gtest · Dept · .Notification · /gtest)*
- `query R`: yth · sect · \n                        \n · ou · ANTI · mite · .GetText ·  scatter  *(init: .events · las · pour · quer · lass)*
- `query R_z`: .GetText ·  scatter ·  ipc · yth · \n                        \n · ou · .Evaluate · .scatter  *(init:  Hers · las · .events ·  WOM · quer)*

**Top keys:**

-  to identify lilies and orchids.⏎⏎⏎    L⟪ilies⟫ and orch
-  research is quantifying the rate at which intense summer⟪ heat⟫ brought on
- In technical analysis, we may use confluence of⟪ direction⟫ for 
- As 2018 draws to a close, cybersecurity⟪ breaches⟫ continued unab
-  search⏎Luna Moth⏎Male Luna Mo⟪th⟫, Megan
-  those things on the Internet. Banners, pop⟪-ups⟫, dubious
- You hear someone prying at your front door.⟪ They⟫ are trying
-  institution with a 2 week history of chills⟪ and⟫ non-product

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- iyaku no Cinderella” by a⟦ long⟧  →   no Cinderella” by a⟪ long⟫ shot  (0.70, h7)
- pan of up to 114 mm⟦ (⟧  →   up to 114 mm⟪ (⟫4  (0.43, h6)
-  Do these people have a rational bone in⟦ their⟧  →   Do these people have a rational⟪ bone⟫ in  (0.54, h6)
-  again" as "born from above."⟦ Two⟧  →   problems with this passage. One⟪,⟫ I  (0.22, h6)
-  cerevisiae. eLIFE.⟦ ⟧  →  iae. eLIFE.⟪ ⟫43  (0.52, h6)
-  to happen to anyone? I sure don⟦'t⟧  →   actual military. Now do you⟪ want⟫ that  (0.46, h6)

### L9 kv4

#### L9 kv4 c41 (head h8) — work 0.068, rate 0.390 | cos(k, init)=0.54, cos(q, init)=0.78, cos(k, q)=+0.39

**Lens reads (trained; init in parentheses):**

- `key S`: ierrez · ']))\n\n ·  the · ()))\n\n · /***************************************************************************\n · .opendaylight · ]))\r\n · })\r\n\r\n  *(init: """\r\n\r\n · ()))\n\n · """\n\n · }"\n\n · """\n\n\n)*
- `key S_z`: ierrez · Scoped · iciones · tbody · _whitespace · .opendaylight · 931 · _texts  *(init: _rwlock · .generated · _literal · Balancer · .getHost)*
- `key R`: oret · ses ·  same · ocratic ·  following ·  kind ·  sort · covers  *(init: %d ·  #@ · IOS · ients · ى)*
- `key R_z`: %H · covers ·  und ·  OPTIONAL · ocratic · …but · _ic ·  Pitt  *(init: %d ·  #@ · %H · IOS ·  IOS)*
- `query S`:  freaking ·  vastly ·  looming ·  abound ·  angst ·  sheer ·  largely ·  caveat  *(init:  angst ·  freaking ·  vastly ·  impass ·  kinda)*
- `query S_z`:  faut ·  perv ·  zeit ·  prick ·  thwart ·  shack ·  ook ·  moot  *(init:  impass ·  angst ·  lust ·  Sevent ·  incest)*
- `query R`:  pro ·  just ·  simply ·  their ·  kap ·  flex ·  with ·  providing  *(init:  Vis ·  simply ·  Gabri ·  either ·  your)*
- `query R_z`:  pro ·  just ·  simply ·  kap ·  providing ·  flex ·  merely ·  Pra  *(init:  Vis ·  Gabri ·  completely ·  purely ·  simply)*

**Top keys:**

-  using Youtube as their primary platform. More information about⟪ the⟫ company can
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat
- -breaches and hacking concern persisted across all industries,⟪ the⟫ overall trend
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  My profile is very text heavy, with descriptions about⟪ the⟫ positions I
- . Therefore a Jupiter transit can bring you blessings of⟪ the⟫ items is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Professor, updated September 29, ⟦201⟧  →  ⟪Communication⟫ and  (0.94, h9)
- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.95, h9)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.95, h8)
- ia coli Cluster Evaluation⏎⏎Cite This⟦ Article⟧  →  ⟪⏎⏎⟫Volume  (0.84, h8)
-  at Evil Organization⏎Author / Cherub⟦im⟧  →  ⟪Chapter⟫   (0.89, h8)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.90, h9)

#### L9 kv4 c93 (head h8) — work 0.026, rate 0.543 | cos(k, init)=0.25, cos(q, init)=0.60, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · '))\n\n\n ·  })\n\n\n · })\n\n\n · ']))\n\n · __)\n\n\n · """\n\n\n · ."\n\n\n  *(init: El · FB · Attachment · DMA ·  EL)*
- `key S_z`: .Engine ·  ^= · ierrez · ANTE · .generated ·  ----------------------------------------------------------------------\n · .Integer · _examples  *(init: -block · -= · 手机 · =img ·  eliminar)*
- `key R`:  assumptions ·  assumption ·  ben ·  Capcom · tier ·  First · acies ·  aside  *(init:  Papa ·  Stand · /or ·  topped · nos)*
- `key R_z`:  assumptions ·  Capcom · -pro ·  assumption · PyObject ·  ben · acies ·  camper  *(init:  Papa ·  José ·  topped ·  proving ·  Emanuel)*
- `query S`:  meaningless ·  intent ·  freaking ·  literally ·  weird ·  meaningful ·  pervasive ·  interpretation  *(init:  bright · multiple ·  huge ·  multiple ·  extremely)*
- `query S_z`:  intent ·  resolution ·  expressive ·  preservation ·  preserved · -available ·  purity ·  meaningless  *(init:  bright ·  emulate ·  basis · respect ·  super)*
- `query R`:  finally · elin ·  internally · aso ·  relationships · hof ·  basically ·  essentially  *(init: elin ·  Moody ·  flight ·  light · ko)*
- `query R_z`: elin · ensity ·  EPA ·  mappings ·  internally · aso · hof ·  finally  *(init: elin · ># ·  cortical ·  returns · 11)*

**Top keys:**

- dard IMAP library.⏎⏎  1.⟪ Write⟫ a for
- ’s flaws is actually how good-hearted everyone is.⟪ Claire⟫’s biggest
-  be disrupted under the Uranus transit. Therefore a⟪ Jupiter⟫ transit can
-  pen.⏎⏎Black hole⏎⏎When it became time to⟪ drill⟫, just
-  1 : 2, then the quantity of⟪ water⟫ to be
- "People don't search Youtube for veteran info," said⟪ Carey⟫. "
-  reduce that gyno nipples fat inverted fat always⟪ monitor⟫ to measure
-  to your content.⏎⏎As a writer, you should⟪ interpret⟫ the message

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  heard of the term "back casting"...⟦and⟧  →   at 12:42⏎⟪never⟫ heard  (0.22, h8)
-  emotional response within your chart you must weigh⟦ and⟧  →   response within your chart you must⟪ weigh⟫ and  (0.76, h8)
- AP library, which has some features missing⟦ in⟧  →  , I will recommend using P⟪EAR⟫'s  (0.30, h8)
-  her narrow-mindedness and overprotectiveness⟦.⟧  →   how good-hearted everyone is.⟪ Claire⟫’s  (0.56, h8)
-  of IKEA furniture is. As soon⟦ as⟧  →   pen.⏎⏎Black hole⏎⏎When⟪ it⟫ became  (0.07, h8)
-  but they won't be so mature where⟦ as⟧  →  -8! They say the⟪ earlier⟫ in  (0.77, h8)

#### L9 kv4 c14 (head h9) — work 0.022, rate 0.442 | cos(k, init)=0.62, cos(q, init)=0.71, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  PCs · Spanish ·  PC ·  cannabis · Python ·  poetry ·  polyester · Polygon  *(init:  cryptography · éc · ière ·  tobacco ·  tuberculosis)*
- `key S_z`: Spanish · pciones ·  cannabis · CPF · python · Football ·  Paperback ·  PCs  *(init:  cryptography · civil · typed · academic ·  tobacco)*
- `key R`: -related · /pol · stuff · /music · -dr · /dr · /software · -equ  *(init: -related · lac · aison · other · stuff)*
- `key R_z`: /pol · -related · stuff · /music · -equ · /software · -dr · andise  *(init: -related · lac · stuff · 413 · other)*
- `query S`:  freaking ·  crappy ·  rampant ·  blockbuster ·  obscure ·  mainstream ·  pioneering ·  forthcoming  *(init:  mainstream ·  rampant ·  freaking ·  worldly ·  local)*
- `query S_z`:  fears · opes · .compress ·  freshman ·  conflicting ·  Friday · picker ·  forthcoming  *(init:  worldly ·  Faster ·  Slow ·  bottled · Slow)*
- `query R`: entr ·  food ·  Martial · ิน · owe ·  financial ·  Phys ·  tape  *(init:  physical ·  gover · elt ·  Phys ·  financial)*
- `query R_z`:  Martial · _activate · entr · ิน · owe · lds ·  currency · atatype  *(init:  physical ·  planetary ·  financial · elt ·  gover)*

**Top keys:**

- ) is a lime-green, Nearctic Saturniid⟪ moth⟫ in the
- ostasis⏎⏎Each cell must keep millions of⟪ protein⟫ molecules properly
- ," comprises a suite, type or style of Buddhist⟪ meditation⟫ or concentration
- ⏎⏎The cost of 15 kgs. of⟪ sugar⟫ is Rs
-  night during a feature on the Canadian under-18⟪ hockey⟫ team that
-  to build a team that is meant for vintage-era⟪ hockey⟫. What
-  push their brand "Tru Society" and their⟪ clothing⟫ line "
-  doesn't quite fit with the PHP part as migrating⟪ emails⟫ from one

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  tape measure and started looking around at furniture⟦,⟧  →   measure and started looking around at⟪ furniture⟫,  (0.87, h8)
-  covers 128 products including fruit, pork⟦,⟧  →   128 products including fruit,⟪ pork⟫,  (0.46, h8)
-  currencies, which can be exchanged and operated⟦ like⟧  →   to explain first that they are⟪ cryptocurrencies⟫.⏎⏎  (0.20, h8)
-  in turn generated practical arrangements in both military⟦ and⟧  →   turn generated practical arrangements in both⟪ military⟫ and  (0.72, h8)
-  business quickly scans the blogosphere of business⟦ or⟧  →   quickly scans the blogosphere of⟪ business⟫ or  (0.56, h8)
-  how cells control the functional state of proteins⟦ and⟧  →   cells control the functional state of⟪ proteins⟫ and  (0.66, h8)

#### L9 kv4 c104 (head h9) — work 0.022, rate 0.422 | cos(k, init)=0.54, cos(q, init)=0.69, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  Mik ·  Kok ·  AK ·  Beck ·  Michael ·  nik ·  Mack · Trump  *(init:  Owen ·  Buck ·  Weaver ·  Vernon ·  Jensen)*
- `key S_z`: (mt ·  Kerry ·  Beck ·  CMP ·  Mik ·  Charl ·  Malik ·  Kok  *(init:  Owen ·  Weaver ·  Buck ·  Jensen ·  Wiley)*
- `key R`: ’s · ´s · 's · oline · din ·  Jr · ‘s · /L  *(init:  Jr · oun · any ·  jr · ji)*
- `key R_z`: ´s · -Z · -B · -J · -L · -K · ’s · appa  *(init:  Jr · any · oun · _possible ·  jr)*
- `query S`:  merely ·  basically ·  freaking ·  famed ·  aka ·  both ·  beautiful ·  HUGE  *(init:  ;)\n\n · Or ·  hug ·  bur · ..")*
- `query S_z`:  like ·  Like · +: · like · .." ·  About · yor · ,.  *(init: uch · .." ·  bud · aut · loh)*
- `query R`:  his ·  their ·  these ·  our · our ·  the ·  whatever · Ob  *(init:  his ·  him ·  somebody · arlo ·  whoever)*
- `query R_z`:  these ·  our ·  the · Ob ·  their ·  his ·  Mis · our  *(init:  Mike ·  doctors ·  Đ ·  McGregor ·  Steve)*

**Top keys:**

- , Senior Editor/Tobacco, CSP⏎⏎Jim⟪ Fisher⟫ (C
-  which is currently occupied by 36-year old Casey⟪ Blake⟫, whose
-  of like Pandora, but for video sharing," said⟪ Carey⟫ Martell
- ⏎⏎Guide No.26 (2004)⏎⏎by⟪ Ronald⟫ W.
-  reactions⏎⏎comments (7)⏎⏎  • Hiya⟪ Claire⟫, I
- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al
-  Hall on wheels...⏎⏎It's almost as if Taylor⟪ Hall⟫ is to
-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  playing. Signing him to be a backup⟦ for⟧  →   by 36-year old Casey⟪ Blake⟫,  (0.14, h9)
-  a rather complicated introduction, Hussain brought⟦ on⟧  →  . Both hosts Hussain and⟪ Chang⟫ kick  (0.69, h9)
-  to leech off Activision anymore,⟦ CEO⟧  →   software giant very quickly.⏎⏎Activ⟪ision⟫,  (0.34, h9)
-  don't search Youtube for veteran info,"⟦ said⟧  →   changed their layout again," said⟪ Carey⟫.  (0.32, h8)
-  piano and directs the singers. Martin (⟦Alex⟧  →  elle Marion-Rivard and⟪ Alexandre⟫ Land  (0.65, h9)
-  Illness⏎⏎by the late Carl C⟦.⟧  →  ness⏎⏎by the late Carl⟪ C⟫.  (0.76, h8)

### L9 kv5

#### L9 kv5 c46 (head h10) — work 0.076, rate 0.455 | cos(k, init)=0.52, cos(q, init)=0.84, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · ierrez · _HEADERS · ']))\n\n · ANTE · """\r\n\r\n · "}\n\n · ?\n\n\n\n\n\n  *(init: ()))\n\n · .The · })\r\n\r\n · .\n\n\n\n\n\n\n\n\n\n\n\n · """\r\n\r\n)*
- `key S_z`: ierrez · USE · 수 · /uploads · ANTE · ени · ufe ·                          *(init: .The · -the · :The · The · -The)*
- `key R`: ses · fy · ocratic ·  ]) ·  reason ·  //= ·  my · -my  *(init:  aforementioned · oretical ·  slightest ·  following ·  same)*
- `key R_z`: fy ·  ]) · (; ·  masking ·  meu ·  //= · 我的 · _CE  *(init:  aforementioned · oretical · oret ·  following ·  same)*
- `query S`:  freaking ·  hopefully ·  abound ·  arguably ·  supposedly ·  understandably ·  thankfully ·  largely  *(init:  freaking ·  oasis ·  shimmer ·  eclectic ·  sightings)*
- `query S_z`:  staples ·  Bedrooms ·  whim ·  somewhere ·  zeit ·  sideways ·  miser ·  hustle  *(init:  нуж ·  langue ·  defiant ·  oasis ·  tantal)*
- `query R`:  using · aggio ·  over ·  at · aso ·  both ·  Spot ·  a  *(init:  co · ija ·  a ·  '${ ·  Spot)*
- `query R_z`:  Str · 593 ·  using ·  Br · aggio ·  at ·  Florida ·  Pra  *(init:  using ·  at ·  a ·  Over ·  automatically)*

**Top keys:**

-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
- , it is unlikely you would die from it.⟪ The⟫ general consensus
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
- oscopic removal. Most stones can be successfully treated by⟪ the⟫ endoscopic
- ? Look for a prolonged Saturn transit. Despite having⟪ the⟫ interpretation from
-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  runway will be the longest in Colombia at⟦ ⟧  →  ⟪Col⟫omb  (0.93, h10)
-  gain 20%?⏎⏎⏎⏎⏎⏎⏎One litre⟦ of⟧  →  ⟪A⟫pt  (0.92, h10)
-  luna⏎(Linnaeus,⟦ ⟧  →  ⟪Act⟫ias  (0.91, h10)
-  from Thomas Jefferson:⏎⏎“If a nation expects⟦ to⟧  →  ⟪Tag⟫ Archives  (0.91, h10)
- 23⏎  • Visitor Address⏎   ⟦ Th⟧  →  ⟪•⟫ E  (0.92, h10)
-  worker named Laurent (Benoît G⟦ou⟧  →  ⟪Review⟫:  (0.91, h10)

#### L9 kv5 c66 (head h10) — work 0.017, rate 0.454 | cos(k, init)=0.72, cos(q, init)=0.85, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  city ·  cities ·  town ·  regions ·  suburb ·  downtown ·  village ·  City  *(init: incinnati · Denver ·  Louisville ·  cities · Atlanta)*
- `key S_z`:  city ·  cities · .city ·  Orleans ·  City ·  Auckland ·  Haus · City  *(init:  Louisville · Denver · City ·  Denver ·  City)*
- `key R`:  where ·  locations · where ·  location ·  Where ·  hosting ·  vicinity ·  located  *(init:  where · where · -area ·  location ·  locations)*
- `key R_z`:  locations ·  where ·  location ·  located · where · Where ·  Where ·  situated  *(init:  where · where · -area ·  locations ·  Where)*
- `query S`:  downtown ·  tourist ·  Downtown ·  crews ·  campuses ·  Airbnb ·  nightlife ·  city  *(init:  Downtown ·  campuses ·  downtown ·  rivers ·  rural)*
- `query S_z`:  BUS ·  crews · atown · 正在 ·  widgets ·  SUN ·  sitcom ·  Yelp  *(init:  metro ·  BUS ·  Metro ·  campuses ·  Campus)*
- `query R`:  town ·  nearby ·  city ·  downtown ·  south ·  towns ·  cities ·  North  *(init:  town ·  city ·  south ·  North ·  north)*
- `query R_z`:  town ·  South ·  downtown ·  south ·  city ·  North ·  nearby · South  *(init:  South ·  North ·  city ·  town ·  south)*

**Top keys:**

-  '09 at 19:10⏎⏎If your⟪ office⟫ is expecting
-  similar products at lower prices.⏎⏎In addition, Son⟪ora⟫ began to
-  of this ode to the human spirit unfolds in a⟪ Montreal⟫ choir room
- . But there are plans to extend it to other⟪ cities⟫ and towns
-  a good goalie and he needs to get out of⟪ Toronto⟫ to save
-  be an occupation of the past, of quaint island⟪ towns⟫ disconnected from
-  to date. The researchers sourced data from 732⟪ locations⟫ in 
-  multiples. Along with it was a list of top⟪ markets⟫ for growth

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  line from Port au Prince to⟦ Cap⟧  →   line from Port au ⟪Prince⟫ to  (0.45, h11)
-  map for ten minutes, I arrive at⟦ Depart⟧  →  , please head towards Departure⟪ Ward⟫   (0.53, h11)
-  and from Saskatchewan eastward through central Quebec⟦ to⟧  →   from Saskatchewan eastward through central⟪ Quebec⟫ to  (0.21, h11)
- ikTrip first started building stores in St⟦.⟧  →   back historically when [Tul⟪sa⟫,  (0.32, h11)
-  our local seafood supplier, is located in⟦ Oak⟧  →   the past, of quaint island⟪ towns⟫ disconnected  (0.35, h11)
-  sitting in South Africa. Our Head office⟦ is⟧  →   in South Africa. Our Head⟪ office⟫ is  (0.27, h11)

#### L9 kv5 c57 (head h10) — work 0.016, rate 0.452 | cos(k, init)=0.65, cos(q, init)=0.74, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`: Political · COL · Research ·  SEO ·  camer ·  COL · SEO · political  *(init:  agricultural ·  Television ·  Sport ·  telecommunications ·  medicine)*
- `key S_z`:  graf ·  camer · ช · creat ·  Tattoo · .Reg · SAT · ***  *(init:  SPORT ·  cricket ·  medicine ·  Sport · laughter)*
- `key R`:  traditionally · urt · nas ·  matures ·  nowadays ·  boils ·  personals · advisor  *(init: orne ·  buddies · urt · URT ·  pursuits)*
- `key R_z`:  pounding ·  matures · nas · Advice ·  enthusiast ·  boils ·  objectively · (enable  *(init:  buddies · orne · urt · URT ·  Enhancement)*
- `query S`:  mainstream ·  traditionally ·  freaking · sometimes ·  notoriously ·  ubiquitous ·  disastrous ·  sometimes  *(init:  traditionally ·  traditional ·  supposedly ·  mainstream ·  rampant)*
- `query S_z`: -transitional · ieval · ergency · _GENERIC · urous · や ·  Federal ·  federal  *(init:  nonexistent ·  traditional ·  Medieval ·  outgoing · healthy)*
- `query R`:  […] ·  filmm ·  radio ·  jour · entr · clc ·  GIS ·  crime  *(init:  healthcare ·  physical ·  radio ·  gover ·  health)*
- `query R_z`:  filmm · clc ·  […] ·  GIS ·  jour ·  radio · rypt · entr  *(init:  healthcare ·  radio ·  aviation ·  physical · ero)*

**Top keys:**

-  to increased opportunities for, and incidences of,⟪ crime⟫. Indeed
- ⏎⏎As 2018 draws to a close,⟪ cybersecurity⟫ breaches continued
- ," comprises a suite, type or style of Buddhist⟪ meditation⟫ or concentration
-  two of the more advanced metrics used for analyzing field⟪ing⟫. Conversely
- A body of government employees trained in methods of law⟪ enforcement⟫ and crime
-  practice “other-oriented” speech and thereby, enhance⟪ communication⟫ skills.⏎⏎
-  skip on my promise to continue the series on game⟪ writing⟫ on Wednesday
-  available⏎⏎Several valuation methods are commonly used. Val⟪uations⟫ can also

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  continue with normal activities if you have a⟦ tension⟧  →   (the other common type of⟪ headache⟫ that  (0.42, h10)
-  uncritical recipient of orders.”⏎⏎Today the⟦ art⟧  →   here Huxley discusses how⟪ propaganda⟫ was  (0.15, h10)
- ) that members expect are called “con⟦ventions⟧  →   customary forms and configurations (of⟪ communication⟫)  (0.54, h10)
-  Hockey Canada beat stop using that phrase "⟦Canadian⟧  →   on the Canadian under-18⟪ hockey⟫ team  (0.25, h10)
-  of not knowing your time and space in⟦ pro⟧  →   trash, rubbish, refuse and⟪ hockey⟫ ex  (0.49, h10)
-  remains the difficulty in delivering the same level⟦ of⟧  →  , they would continue to prioritize⟪ cybersecurity⟫ and  (0.38, h10)

#### L9 kv5 c21 (head h11) — work 0.015, rate 0.523 | cos(k, init)=0.15, cos(q, init)=0.20, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  today ·  tonight ·  squarely ·  largely ·  supposedly ·  kinds ·  thing ·  primarily  *(init: nis · pet · jas · yer · she)*
- `key S_z`:  plag · ‚ ·  aujourd ·  Phill ·  rum ·  \xad ·  peu · ข  *(init: pet · erox · esch · ides · Browse)*
- `key R`: terra · esz ·  Lorem ·  socialism · ² · iaz ·  Stap · walker  *(init: -count · idl · apur ·  prod · maal)*
- `key R_z`: esz ·  socialism ·  Lorem ·  prominently · ² · terra ·  Stap ·  torso  *(init:  tirelessly · apur · _xpath ·  Leaving ·  prod)*
- `query S`: """\r\n\r\n · ')\r\n\r\n · """\n\n\n · """\n · ")\r\n\r\n · '))\n\n · """\n\n · /\n\n\n  *(init: Pol ·  EI ·  AS · \tT ·  Hin)*
- `query S_z`: """\n\n\n · import · """\n · ."""\n · """\r\n\r\n · ')\r\n\r\n · .COL · ."""  *(init:  EI · .* · Flat ·  incl · °)*
- `query R`: thag · UDA ·  applications ·  Steele ·  remar ·  Applications · reau · 'i  *(init:  folds · olver · ören · ulis · pard)*
- `query R_z`: thag · UDA ·  Steele · websocket · apply · 'i ·  Ku ·  ORM  *(init:  folds ·  intensely ·  lens · ören ·  scour)*

**Top keys:**

- You hear someone prying at your front door.⟪ They⟫ are trying
- LinkedIn's Endorsements feature, a way to⟪ recommend⟫ connections'
-  to identify lilies and orchids.⏎⏎⏎    L⟪ilies⟫ and orch
-  Some of the best know cocktails that use eggs are⟪ flips⟫, s
- -productive cough. Attention to lifestyle factors such as⟪ stress⟫, posture
- ⏎⏎⏎Tourism is an interactive relationship among tourists,⟪ local⟫ businesses,
-  to play king of the castle. He's ob⟪noxious⟫ and trying
-  was an open secret for years, like the time⟪ he⟫ refused to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ¦improve this question⏎⏎9 Answers⟦ ⟧  →  ⟪Take⟫ the  (0.32, h11)
-  Jefferson:⏎⏎“If a nation expects to be⟦ ignorant⟧  →  “If a nation expects to be⟪ ignorant⟫ and  (0.66, h11)
-  balance me out?⏎no reactions⏎⏎comments⟦ (⟧  →  ⟪S⟫oya  (0.49, h11)
-  that occurred in the body. Therefore,⟦ alone⟧  →   in the body. Therefore,⟪ alone⟫ overly  (0.85, h11)
-  how hard they try, Google is inde⟦struct⟧  →   they try, Google is inde⟪struct⟫ible  (0.91, h11)
-  stop Gabrielle and Martin but to set⟦ ground⟧  →  elle and Martin but to set⟪ ground⟫ rules  (0.91, h11)

### L9 kv6

#### L9 kv6 c113 (head h13) — work 0.129, rate 0.536 | cos(k, init)=-0.02, cos(q, init)=0.34, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · ']))\n\n · _HEADERS · _estimators · STIT · ANTE · """\r\n\r\n · })\n\n\n  *(init:  Helping ·  helping ·  abound ·  caveat ·  believable)*
- `key S_z`: USE · ANTE · .Engine ·  ^= · 033 · ierrez · IMITER · _HEADERS  *(init:  combine ·  combines ·  Helping ·  differs ·  Want)*
- `key R`: -off ·  off ·  my · off · -san · -ar ·  Ab · -my  *(init: \xa0 · -side · \xa0\n ·  kos ·  Matter)*
- `key R_z`: -off · -ar ·  off ·  Capcom · ,:,: · off ·  assumptions · .MSG  *(init:  Temple ·  Planet · ,data ·  Matter ·  ws)*
- `query S`:  freaking ·  largely ·  vastly ·  basically ·  supposedly ·  greatly ·  hopefully ·  abound  *(init:  abound ·  decidedly ·  coveted ·  desirable ·  vastly)*
- `query S_z`:  cen ·  cavern · (er ·  slew ·  erst ·  searcher ·  limestone ·  healer  *(init:  coveted · -addons ·  embar · optgroup ·  котор)*
- `query R`:  whatever ·  home ·  just ·  automatically ·  personal ·  dec ·  point · ,  *(init:  living ·  adult ·  existing ·  international ·  politically)*
- `query R_z`:  whatever ·  automatically ·  just ·  immediately · ulfilled ·  dec ·  point ·  directly  *(init: Currently ·  politically ·  existing ·  Livingston ·  living)*

**Top keys:**

-  on how to reduce that gyno nipples fat⟪ inverted⟫ fat always
-  If the ratio is to be 1 : ⟪2⟫, then
- File() still needs to acquire the global FSNames⟪ystem⟫ lock because
-  disrupted under the Uranus transit. Therefore a Jupiter⟪ transit⟫ can bring
- , it is probably best to see how you get⟪ on⟫ with par
-  you have a control over your server, I will⟪ recommend⟫ using P
-  pulls in hundreds of videos for vets, and put⟪ it⟫ right in
-  '13 at 12:42⏎never heard⟪ of⟫ the term

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ators or this website. Without limitation,⟦ no⟧  →  ⟪Learn⟫ About  (0.92, h13)
- ." Trump's foreign policy, if there⟦ is⟧  →  ⟪﻿⟫Us  (0.92, h13)
- .⏎⏎Thanks in advanced!!⏎⏎share¦im⟦prove⟧  →  ⟪Take⟫ the  (0.94, h12)
-  NL in errors committed and first in un⟦earned⟧  →  ⟪What⟫'s  (0.95, h13)
- ing/⏎⏎Other suggestions?⏎⏎share¦im⟦prove⟧  →  ⟪Take⟫ the  (0.94, h12)
-  And let me just tell you it was⟦ well⟧  →  ⟪Wednesday⟫,  (0.92, h13)

#### L9 kv6 c114 (head h13) — work 0.128, rate 0.391 | cos(k, init)=0.12, cos(q, init)=0.18, cos(k, q)=-0.04

**Lens reads (trained; init in parentheses):**

- `key S`: )'],\n · ']], · \']", · "}, · )))), · )"). · "},\n · ]').  *(init:  meanwhile · whether ·  moreover · 09 · mmm)*
- `key S_z`: \']", · ()], · __', · _", · "}, · >', · "], · .',  *(init: ensively · IZES · ● · _notifier · ；)*
- `key R`:  fortunately · agini · alus · \']", ·  therefore ·  importantly · etheless · ardless  *(init: ож · ês · çu ·  recurs · inus)*
- `key R_z`:  fortunately · "],[" ·  importantly · etheless · ———————————————— · ________________________________________________________________ · "]= ·  Wimbledon  *(init: MU · cuda ·  Russell · ож · çu)*
- `query S`:  supposedly ·  hopefully ·  abound ·  vastly ·  ostensibly ·  largely ·  squarely ·  decidedly  *(init:  Inhal ·  inhal · ------------------------------------------------------------------------------------------------ ·  intermitt · [offset)*
- `query S_z`:  predomin ·  ostensibly ·  propio ·  motel ·  intimately ·  indiscrim ·  notoriously ·  thereof  *(init:  Inhal ·  inhal ·  Alexand · _exempt ·  Neb)*
- `query R`:  living ·  resident · fully ·  only ·  increasingly ·  live ·  over ·  Resident  *(init: CO · UNC · auc · ovid · oven)*
- `query R_z`:  resident · /st ·  increasingly ·  Burgess · fully ·  only ·  sufficiently ·  contin  *(init: CO · IV · auc · ovid · PASS)*

**Top keys:**

- ash injury) without direct external trauma to the head⟪.⟫ Many brain
-  venue Gas Monkey Live and put on an outstanding performance⟪.⟫ The same
-  would be sending 200 Canadian military trainers to Ukraine⟪.⏎⏎⟫The $
-  expert’s assistance to have it look decent once more⟪.⟫ Rooft
-  search engine, designed for the new open source internet⟪.⏎⏎⟫Google,
-  stellar black holes have also been discovered in neighboring galaxies⟪.⟫ Observations
-  US forces to operate from bases in the two countries⟪.⏎⏎⟫Venez
-  the lowest-rated defensive right fielders in the game⟪.⟫ Moving forward

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  on the social behavior of squirrel monkeys with⟦ frontal⟧  →  ⟪Gain⟫ up  (0.95, h13)
-  about climate change or adapt, said Ana⟦ V⟧  →  ⟪New⟫ Research  (0.94, h13)
-  Without limitation, no warranty is given as⟦ to⟧  →  ⟪Learn⟫ About  (0.94, h13)
- 23⏎  • Visitor Address⏎   ⟦ Th⟧  →  ⟪•⟫ E  (0.98, h13)
-  retail, travel, and CPG industries⟦.⏎⏎⟧  →  ⟪Not⟫ So  (0.93, h12)
- ish, Kuldip launched into J⟦ee⟧  →  ⟪Sunday⟫,  (0.96, h13)

#### L9 kv6 c110 (head h13) — work 0.027, rate 0.462 | cos(k, init)=0.10, cos(q, init)=0.18, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`:  squarely ·  primarily ·  largely ·  recently ·  desperately ·  hopefully ·  today ·  oddly  *(init:  cav ·  Cav · ucs · enguins ·  buzzing)*
- `key S_z`: &nbsp ·  usted ·  Phill · vertis ·  plac ·  seri ·  mData ·  posi  *(init: oystick · ucs · ocking ·  Cav · antic)*
- `key R`:  [...]\n\n · &# ·  &# · ``` · ее · UTOR · `` · <!--  *(init: iron ·  Livingston · ICIAL · arm · [__)*
- `key R_z`: <!-- · Train ·  [...]\n\n · _HOLD · &# · ``` · UTOR · FO  *(init:  LM · iron ·  Livingston · ICIAL · 键)*
- `query S`: """\r\n\r\n · '))\n\n\n · }")\n\n · """\n\n · """\n · }"\n\n · ")\n\n\n · """\n\n\n  *(init:  Cancer ·  cancer · Clusters ·  cancers · Cells)*
- `query S_z`: """\n · import · '))\n\n\n · """\r\n\r\n · }")\n\n · };\n\n · """\n\n · """\n\n\n  *(init:  Cancer · acus ·  Canadians · ucs · ocos)*
- `query R`:  Ladies · cuts · inode ·  Ox ·  sist · amp · IDEO · .edu  *(init: Sizes · worth · OLUTE · mere · cling)*
- `query R_z`:  Ladies · cuts ·  Ox · inode · .edu ·  Cond · IDEO · xe  *(init: Sizes · OLUTE · worth · cling · ided)*

**Top keys:**

-  institution with a 2 week history of chills⟪ and⟫ non-product
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
-  human-induced climate change is killing humans around the world⟪.⏎⏎⟫More than
- , but being a Mommy does that to you⟪.⟫ Time seems
-  responsible for misogynism in India is preposterous⟪.⟫ First of
-  for the Sisterhood of the World Bloggers Award⟪ by⟫ ⏎Thanks
- ?⏎⏎Five things business owners need to know about valuation⟪⏎⏎⟫Read time
- This is the start of the US-China trade war⟪ Us⟫ china trade

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  is the start of the US-China trade⟦ war⟧  →   of the US-China trade war⟪ Us⟫ china  (0.85, h12)
-  soy balance me out?⏎no reactions⏎⏎⟦comments⟧  →  ⟪S⟫oya  (0.99, h13)
-  on game writing on Wednesday, yet Chuck⟦ Wend⟧  →  ⟪Pred⟫ator  (0.99, h12)
-  bureau +WORK from Buisjes En⟦ Be⟧  →  ⟪Simple⟫ Adjustable  (0.74, h13)
-  or the brain undergoes a sudden acceleration⟦/de⟧  →  ⟪Brain⟫ Injury  (0.83, h13)
-  symptoms of stones, will vary from individual⟦ to⟧  →  ⟪Select⟫ Page  (0.93, h13)

#### L9 kv6 c27 (head h12) — work 0.027, rate 0.465 | cos(k, init)=0.05, cos(q, init)=0.11, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  arguably ·  albeit ·  unfortunately ·  basically ·  understandably ·  rightfully ·  wasn ·  Ironically  *(init: %"),\n · ']},\n · ?>\n\n · )\n\n\n\n\n · .\n\n\n\n\n\n\n\n\n\n)*
- `key S_z`:  adamant ·  tamp ·  thwart ·  spinal ·  albeit ·  whopping ·  wnd ·  onwards  *(init: igm · \n\n\n\n\n\n\n\n\n · -------------</ · >(). · ============)*
- `key R`: engu · iamo ·  fortunately · ’s ·  acidic · vertime ·  therefore · itemap  *(init:  again · undi ·  craw ·  pours · porte)*
- `key R_z`: 093 ·  histograms ·  helicopter · “There ·  acidic ·  careful ·  crane · fruit  *(init:  Cha ·  craw ·  maison ·  again ·  technology)*
- `query S`:  somehow ·  supposedly ·  hopefully ·  ironically ·  abound ·  basically ·  obviously ·  largely  *(init:  today · ´s ·  therefore ·  THIS ·  OUR)*
- `query S_z`:  obviously · Sometimes ·  always · entimes · always ·  muito · sometimes ·  nowadays  *(init: ,is · `s · -books ·  is · belongs)*
- `query R`: \xa0 ·  Inv ·  Rel ·  rel · ,** ·  Beck · felt ·  Imagine  *(init:  ‘ ·  ’ · alo ·  ' ·  )*
- `query R_z`:  Inv ·  Rel · \xa0 ·  Beck ·  rel · 697 ·  IDC ·  Imagine  *(init:  ‘ ·  ’ · alo ·  ' ·  '')*

**Top keys:**

-  epitimy of HELL!!!!! ⏎      And⟪ so⟫ it is
-  of the population though most stones are asymptomatic.⟪ Most⟫ stones (
-  rational discourse is exploited in modern dictatorships:⏎⏎⏎And⟪ from⟫ here H
-  as a fallout of the data breach. Also,⟪ earlier⟫, Google
-  Haiti have focused on large programs and government intervention.⟪ My⟫ experience tells
-  power isn't as simple as you might think.⏎⏎⟪Because⟫ I know
-  the region, under the pretext of humanitarian operations.⟪ In⟫ October 
- genetics and mathematical modeling.⟪ Although⟫ budding yeast

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  5 6 18 Next⏎⟦"⟧  →  ⟪Hell⟫'s  (0.98, h13)
-  is accustomed to seeing in the mirror.⟦ From⟧  →  ⟪Gain⟫ up  (0.84, h13)
-  suspect stolen identity. You call the police⟦.⏎⏎⟧  →  . You call the police.⏎⏎⟪You⟫ see  (0.12, h12)
-  forced into overhyping him.⏎⏎(S⟦er⟧  →  ⟪Wednesday⟫,  (0.91, h13)
- -10 15:11⏎⏎   ⟦ So⟧  →  ⟪Read⟫ The  (0.87, h13)
-  2 0 1 4⟦ Each⟧  →  ⟪Restaurant⟫ Development  (0.87, h13)

### L9 kv7

#### L9 kv7 c68 (head h15) — work 0.025, rate 0.414 | cos(k, init)=0.55, cos(q, init)=0.55, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  the ·  a · the ·  an ·  The · \tThe · -the · InThe  *(init: )]\n\n · ()))\n\n · '))\n\n · tbody ·  )),\n)*
- `key S_z`: tbody · ’ · "* · \\E · \t\t\t\t\t\t · \t\t\t\t · .': · '  *(init: the ·  the · The ·  The · \tThe)*
- `key R`: hone · ce · edException ·  host ·  previous · phans · )” · od  *(init:  following ·  perfectly · oret · roid · oretical)*
- `key R_z`: ce · =admin · hone · .) · Wildcard · 736 · -existing · edException  *(init:  perfectly ·  following · oret · =o ·  rapidly)*
- `query S`:  abound ·  vastly ·  startling ·  shimmer ·  thwart ·  arguably ·  squarely ·  glamorous  *(init:  cleanly ·  shimmer ·  blatantly ·  swirling ·  intertw)*
- `query S_z`:  unmistak ·  thwart ·  tantal ·  chiar ·  intertw ·  Stard ·  attest ·  нуж  *(init:  intertw ·  EEPROM ·  glBind ·  Velvet ·  Parkway)*
- `query R`:  over ·  " ·  Over ·  almost ·  ' · , · Over · ERM  *(init:  its ·  § ·  waved ·  N ·  ')*
- `query R_z`:  over ·  " ·  almost ·  Zh ·  Over ·  nearly · Over · -over  *(init:  § ·  waved ·  N ·  ` ·  its)*

**Top keys:**

-  nits to pick:⏎⏎  1. For⟪ the⟫ love of
-  realization that has been building in our collective guts over⟪ the⟫ years,
- , A COMMAND! An evil ⏎      command from⟪ the⟫ epitim
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  metro Boston and not in metro New York. For⟪ the⟫ vast majority
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
- ” to make up for in leg height.⏎⏎In⟪ the⟫ desk and
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ies!⏎⏎⏎Saturday, November 8,⟦ ⟧  →  ⟪This⟫ blog  (0.89, h14)
- WIRE) -- 12/26⟦/⟧  →  ⟪Crow⟫dfunding  (0.88, h14)
-  cerevisiae. eLIFE.⟦ ⟧  →  ⟪•⟫ E  (0.89, h14)
-  Professor, updated September 29, ⟦201⟧  →  ⟪Communication⟫ and  (0.93, h14)
-  2 Thessalonians 3⟦:⟧  →  ⟪Thursday⟫,  (0.68, h15)
-  (2004)⏎⏎by Ronald W.⟦ Gl⟧  →  ⟪201⟫5  (0.63, h15)

#### L9 kv7 c50 (head h14) — work 0.021, rate 0.433 | cos(k, init)=0.51, cos(q, init)=0.75, cos(k, q)=+0.45

**Lens reads (trained; init in parentheses):**

- `key S`:  article ·  artikel ·  comment · !!! ·  HERE ·  articles ·  blogs ·  Please  *(init: """\r\n\r\n · ...\n\n\n\n\n\n · """\n\n\n · ')\r\n\r\n · )]\n\n)*
- `key S_z`:  artikel ·  Links · threads · _download · /alert · =email · olls · reon  *(init:  """\n\n ·  """\r\n\r\n ·  :)\n\n ·  »\n\n ·  '\n\n)*
- `key R`: imit · uba ·  <$ · waves · itemap · neath · beer · .atomic  *(init: imit ·  \xa0 ·  Guest ·  Wagner · \xa0\xa0)*
- `key R_z`: .atomic · _writer · waves ·  Pet ·  pharmacist ·  TRAN ·  Gö ·  hive  *(init: imit ·  Guest ·  Wagner ·  AST ·  CCC)*
- `query S`:  sadly ·  mainly ·  interesting ·  mostly ·  lately ·  commentators ·  angst ·  elsewhere  *(init:  comment ·  commented ·  btw ·  commentators ·  blog)*
- `query S_z`:  comment ·  replies ·  aussi ·  NEWS ·  btw ·  discord ·  mote ·  commentators  *(init:  comment ·  commented ·  btw ·  commenting ·  comments)*
- `query R`: ...\n ·  sai ·  coment · ....\n ·  blog · )!\n ·  www ·  sol  *(init:  blog ·  article ·  coment ·  Blog · -blog)*
- `query R_z`:  coment ·  sai ·  blog ·  sol · ....\n · Net ·  forum · ...\n  *(init:  blog ·  article ·  Blog ·  ARTICLE ·  coment)*

**Top keys:**

- this wiki⏎Add New Page⏎Add New Page⟪ Talk⟫0⏎⏎⏎
- cherichia coli Cluster Evaluation⏎⏎Cite This⟪ Article⟫⏎⏎⏎Highlight
-  at Albany, SUNY⏎Site Menu ▼⟪⏎⏎⟫Crimes
-  a legal issue and/or a location⏎⏎Find a⟪ Lawyer⟫⏎⏎More
- 2015.⏎⏎All posts will be moved to my⟪ tumblr⟫ page:⏎⏎
- 211 Oct / Nov 2009⏎⏎Pin It⟪⏎⏎⟫FRFI
-  Evil Organization⏎Author / Cherubim⏎Translated⟪ by⟫: A
-  July 7, 2020,⏎⏎Next Article⟪:⟫ Ethics in

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you need, at what frequency.⏎⏎share⟦¦⟧  →  12:14⏎⏎1 Answer⟪ ⟫1  (0.29, h14)
- !!⏎⏎share¦improve this question⏎⏎⟦9⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.32, h14)
-  took clomid :) good luck x⏎⏎⟦ ⟧  →  no reactions⏎⏎comments (7⟪)⏎⏎⟫   (0.32, h14)
-  Ebisu Chuugaku — solarblade⟦ @⟧  →   Chuugaku — solarblade⟪ @⟫   (0.38, h14)
-  another , without any data loss.⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.80, h14)
-  needed to maintain consistency across different data structures⟦.⏎⏎⟧  →  Uploaded⟪ image⟫ for  (0.42, h14)

#### L9 kv7 c16 (head h15) — work 0.020, rate 0.532 | cos(k, init)=0.11, cos(q, init)=0.32, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`: Certificates · _estimators · ()))\n\n · """\n\n\n · UserDefaults · _DELAY · _regex · ']))\n\n  *(init:  suspects · essions ·  aroused ·  sexy ·  suspect)*
- `key S_z`: USE · ierrez · losures · .SK · Certificates · scribed · ANTE · ories  *(init: essions ·  tox ·  suspects ·  lying ·  deficit)*
- `key R`: auce · uet ·  flag · =o ·  instead ·  when ·  Gentle ·  Storm  *(init: alse ·  tast · pre · axe ·  phases)*
- `key R_z`: =o ·  flag · uet ·  Gentle · auce ·  Storm · _TC ·  when  *(init:  psychiatric · rxjs ·  tast ·  predefined · .intent)*
- `query S`:  freaking ·  sparkle ·  instantly ·  nearing ·  cleanly ·  vastly ·  staunch ·  largely  *(init: 005 · 357 ·  stripper · Option ·  penalties)*
- `query S_z`:  windshield ·  greens ·  warrant ·  Shepard ·  blew ·  smelling ·  heated ·  repaired  *(init: 005 ·  stripper · 357 ·  HANDLE ·  flushed)*
- `query R`:  unofficial ·  off ·  inf ·  fancy · ++++ ·  co · 真 ·  actually  *(init:  activations · odash · oden ·  [(' ·  barg)*
- `query R_z`:  unofficial · ++++ ·  off · 真 ·  brewing · _PACKAGE ·  OPTIONAL ·  Fancy  *(init:  activations · (il ·  deduction · oden ·  [(')*

**Top keys:**

-  too.⏎  4. Target account will be⟪ empty⟫ obviously,
- 2, then the quantity of water to be further⟪ added⟫ is:⏎⏎⏎⏎⏎⏎
-  this.⏎⏎The other option is if you have a⟪ VPN⟫ set up
-  pen.⏎⏎Black hole⏎⏎When it became time to⟪ drill⟫, just
- in Research trials suggest that aspirin, at full⟪ dose⟫, is
-  Guillermo’s distributors. One of Guillermo’s⟪ competitors⟫ currently only
-  the film when she pulls Martin out of the choir⟪ and⟫ the residential
- 9. Are there any popular books you refuse to⟪ read⟫?⏎I

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of IKEA furniture is. As soon⟦ as⟧  →  ⏎⏎When it became time to⟪ drill⟫,  (0.35, h14)
-  books you refuse to read?⏎I'll⟦ never⟧  →   any popular books you refuse to⟪ read⟫?⏎  (0.58, h14)
-  100mg as less didn't work⟦ so⟧  →   clomid 100mg as⟪ less⟫ didn  (0.52, h15)
- . Even using Chin-lung Hu would⟦ be⟧  →   Even using Chin-lung Hu⟪ would⟫ be  (0.23, h14)
-  from the transits point to sadness?⟦ Look⟧  →   Exactly what is the overall forecast⟪?⟫ Can  (0.12, h15)
-  Comes the monsoon or Winter and I⟦ drink⟧  →   keep my intake to the strict⟪ minimum⟫ to  (0.22, h15)

#### L9 kv7 c4 (head h15) — work 0.020, rate 0.493 | cos(k, init)=0.37, cos(q, init)=0.78, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`: )'],\n · ()]\n ·  )),\n · _SW ·  }],\n · ()],\n · ()))\r\n · ,...\n\n  *(init:  cycling ·  Cycling ·  negotiation ·  fought ·  negotiating)*
- `key S_z`: _SW · avr · cação · >/', · }/{ · __', · ionales · UGC  *(init:  Cycling · rotation ·  keyboards ·  negotiation ·  cycling)*
- `key R`: APO · agna · odont · aps ·  rarely · ’a · Off · /games  *(init: isto · folk · mers · craft ·  aisle)*
- `key R_z`:  rarely · APO · ’a · agna · Off ·  GG ·  seldom ·  Gew  *(init: folk ·  enthusiasts ·  ener · -using ·  aisle)*
- `query S`:  mainstream ·  burgeoning ·  iconic ·  rampant ·  freaking ·  thriving ·  HUGE ·  booming  *(init:  mainstream ·  burgeoning ·  rampant ·  freaking ·  primarily)*
- `query S_z`:  sporting ·  Bedrooms ·  Sporting ·  contiguous · ondrous · TING ·  Indie ·  versatile  *(init:  conducive ·  contiguous ·  mainstream ·  allied ·  Bedrooms)*
- `query R`:  living · ino · bens ·  Triple ·  schooling ·  Armstrong ·  sei · /go  *(init:  home ·  homes ·  living ·  outside · (home)*
- `query R_z`:  MM · ino ·  mm ·  Armstrong ·  Triple ·  pf ·  aviation ·  Mu  *(init:  home · (home ·  homes ·  mm · _mm)*

**Top keys:**

-  to build a team that is meant for vintage-era⟪ hockey⟫. What
-  Guillermo has been producing high quality products, mainly⟪ chairs⟫ and tables
-  is to Hilary Duff.⏎⏎The Calgary Kingston⟪ hockey⟫ phenom
-  and comfort are incredibly relevant to how they choose a⟪ restaurant⟫ for family
-  impact each element of the business has. Sports,⟪ shooters⟫, racing
- Factors Contributing to Crimes Against Tourists⏎⏎⏎Tour⟪ism⟫ is an
-  push their brand "Tru Society" and their⟪ clothing⟫ line "
- The official theory says that a cryptocurrency is a digital⟪ currency⟫, designed

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- unts each man that laces up those⟦ sk⟧  →   turns into a real ugly-looking⟪ hockey⟫ player  (0.39, h14)
-  franchises in North America and Europe. Call⟦ of⟧  →  : Swap Force and Call of⟪ Duty⟫.  (0.87, h14)
-  like any official currency, but these are⟦ not⟧  →   it differs from fiduciary⟪ money⟫ in  (0.38, h14)
-  your body into thinking its low on o⟦est⟧  →   into thinking its low on o⟪est⟫rogen  (0.91, h14)
-  being done.⏎⏎⏎If we equate teaching⟦ and⟧  →   done.⏎⏎⏎If we equate⟪ teaching⟫ and  (0.67, h15)
-  United States’ second largest service industry (⟦after⟧  →   the United States’ second largest⟪ service⟫ industry  (0.29, h15)

### L14 kv0

#### L14 kv0 c98 (head h0) — work 0.029, rate 0.446 | cos(k, init)=0.55, cos(q, init)=0.87, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`: """\n\n\n ·  RESERVED · '))\n\n\n · "\n\n\n · '])\n\n\n · (resultado ·  Elastic ·  """\n  *(init:  MPS ·  MOD · Tau ·  PET ·  Portsmouth)*
- `key S_z`:  RESERVED · ICENSE ·  """\n · PointF · (klass · .assertAlmostEqual · ENTA ·  ############################################################################  *(init:  Coconut ·  Leopard ·  Gef ·  Kang ·  Meadow)*
- `key R`: â ·  ® · mont · -L · -E · -G · ')-> · \\_  *(init: -La · /G · -Am · /OR · worth)*
- `key R_z`: ')-> ·  IOS · jer · -L · -G · -E · mont ·  ®  *(init: /G · -La · -Am · -G · /J)*
- `query S`:  freaking ·  squarely ·  somehow ·  looming ·  supposedly ·  admittedly ·  reportedly ·  badass  *(init: "];\n\n · !\n\n\n · )\n\n\n · %.\n\n · ");\n\n\n)*
- `query S_z`: PIO ·  Patel · そして ·  Qualcomm ·  Reggie ·  Oprah · oklyn ·  Musik  *(init: ICENSE · \ufeff\n\n · !. · ovi · 826)*
- `query R`: ouce · uit · ———— · #{ ·  Collins · ady · oman · recht  *(init: oman · ouce · abe · вер ·  Male)*
- `query R_z`: ouce · uit ·  Johnson · ———— ·  Collins · ady · recht ·  Amazing  *(init: ouce · oman · oose · bff ·  Johnson)*

**Top keys:**

-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
-  HIGHER FUNCTIONS A study binaryoptions brokers org⟪ Peters⟫ and P
-  of like Pandora, but for video sharing," said⟪ Carey⟫ Martell
- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al
-  "at this rate he's going to become the⟪ Peyton⟫ Manning of
-  checking the map for ten minutes, I arrive at⟪ Depart⟫ure Ward

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  don't search Youtube for veteran info,"⟦ said⟧  →   but for video sharing," said⟪ Carey⟫ Mart  (0.67, h0)
-  mean a position change to left field (⟦when⟧  →  , but few realize that Andre⟪ Eth⟫ier  (0.38, h0)
- .6 billion in debt and investors thanked⟦ ⟧  →   the software giant very quickly.⏎⏎⟪Activ⟫ision  (0.44, h0)
-  the film’s flaws is actually how good⟦-hearted⟧  →   by a progressive social worker named⟪ Laurent⟫ (  (0.26, h0)
-  phase. It's good to know at⟦ least⟧  →   analogy, does this mean Sidney⟪ Crosby⟫ is  (0.35, h0)
-  to be that person they look up to⟦".⟧  →   imagination. Tru Def and⟪ Trev⟫oy  (0.30, h0)

#### L14 kv0 c70 (head h0) — work 0.024, rate 0.457 | cos(k, init)=0.61, cos(q, init)=0.85, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  possesses ·  illustrating ·  incorporates ·  incorporated ·  incorporation ·  incorporate ·  systematically ·  involve  *(init:  recognizing ·  sensed ·  teachings ·  mistaken ·  ponder)*
- `key S_z`:  replaces ·  dismissed ·  recalls · Replacing ·  incorporates ·  recalling ·  incorporated ·  registering  *(init: emarks · lobby ·  recognizing · Pixmap · uling)*
- `key R`:  either · /release · /dis ·  them · either ·  both · ably · /rem  *(init: ed ·  them · ted · /display · (ed)*
- `key R_z`: /release · /dis ·  either · either · /rem · (ed ·  them · /create  *(init: (ed · ed ·  them · /display · ted)*
- `query S`:  folks ·  somehow ·  allegedly ·  supposedly ·  purposely ·  thereby ·  basically ·  invariably  *(init:  ppl ·  Kashmir ·  gentleman ·  anybody ·  YOU)*
- `query S_z`:  Company ·  axiom ·  Volk ·  Ecuador ·  Forrest ·  Meyer · ACHINE · .bean  *(init:  saya · ACHINE ·  ELEMENT · EDITOR ·  Kerry)*
- `query R`:  actually ·  located ·  not ·  situated ·  lev ·  suck ·  categor ·  раз  *(init:  priorit ·  dred ·  located ·  bef ·  sniff)*
- `query R_z`:  actually ·  not ·  located ·  situated ·  раз ·  summar ·  lev ·  ded  *(init:  located ·  priorit ·  actually ·  dred ·  bef)*

**Top keys:**

-  when he finished. Often you sense that the judges⟪ commit⟫ to their
-  eight to ten weeks beginning in March.⏎⏎Females⟪ lay⟫ 100
-  and 200+ comments. Tru is constantly⟪ align⟫ing himself
- 520.⏎⏎To the Editor: Gupta et al.⟪ raise⟫ important issues
-  the information provided here will no doubt benefit those readers⟪ dealing⟫ with the
- omid; Soya Isoflavones work by⟪ trick⟫ing your
-  startFile() and closeFile() still needs to⟪ acquire⟫ the global
- ," he adds. "What we're trying to⟪ capture⟫ is the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  they simply wouldn't endure what you have⟦ to⟧  →   growing, they simply wouldn't⟪ endure⟫ what  (0.82, h0)
-  should incorporate in your research effort. You⟦ should⟧  →   asking how much data you should⟪ incorporate⟫ in  (0.68, h0)
- . startFile() and closeFile()⟦ still⟧  →   structures. The individual lock will⟪ protect⟫ the  (0.13, h0)
-  New Jersey or New York, the mo⟦ths⟧  →   and northern regions, they can⟪ live⟫ up  (0.44, h0)
-  about the "thought police." And Pope⟦hat⟧  →   about free speech. A newspaper⟪ published⟫ a  (0.65, h0)
-  greater emphasis on defense, the Dodgers appear⟦ to⟧  →   emphasis on defense, the Dodgers⟪ appear⟫ to  (0.49, h0)

#### L14 kv0 c64 (head h1) — work 0.022, rate 0.492 | cos(k, init)=-0.14, cos(q, init)=-0.17, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably ·  downright ·  strangely ·  captivating ·  unnecessarily ·  longstanding ·  blatantly ·  glamorous  *(init: Th · 84 · BB · Mor · LL)*
- `key S_z`:  dissatisfaction ·  successors ·  eliminates ·  disrespectful ·  residing ·  sincerity ·  portraying ·  irrespective  *(init:  Estates · .wind · Deadline · Dead · rokes)*
- `key R`: &nbsp · &quot · <br ·  `{ ·  {@ · \u200c · &lt · s  *(init: ly · ality · ities · odynamics · ulate)*
- `key R_z`: &nbsp ·  {@ ·  `{ · <br · \u200c · volent · &quot · s  *(init: odynamics · aceutical · ulating · -General ·  Meth)*
- `query S`: """\r\n\r\n · ')\r\n\r\n · """\n\n · ))\r\n\r\n · ()))\n\n · ())\r\n\r\n · ")\r\n\r\n · ])\r\n\r\n  *(init: ")\r\n\r\n · .H · ])\n\n · ])\r\n\r\n · '})\n\n)*
- `query S_z`: """\r\n\r\n · ):\r\n\r\n · """\n\n · ')\r\n\r\n · import · ()))\n\n · """\n\n\n · )]\n\n  *(init: .Commit · URNS · Comments · WE · Rev)*
- `query R`:  · · [src · † ·  § ·  §§ · ptune · ¹ ·  —\n\n  *(init:  civ · ill ·  Kia ·  Coat · osta)*
- `query R_z`: ptune · † ·  Sind ·  §§ · =document · _VERIFY · [src · eland  *(init:  Hank ·  Fortune ·  Shah · ill · Detroit)*

**Top keys:**

-  of ⏎      time. The mentioning of the command⟪ sends⟫ shivers
-  that the methods the consume CPU the most are add⟪Stored⟫Block()
- In technical analysis, we may use confluence of⟪ direction⟫ for 
- Add New Page Talk0⏎⏎⏎Transpersonal Psychology:⟪ Integral⟫ · Es
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
- ⏎⏎DI Calculator Disclaimer⏎⏎The values provided by the⟪ Daily⟫ Intake
-  "Tru Society" and their clothing line "⟪Auf⟫stand".
-  Some of the best know cocktails that use eggs are⟪ flips⟫, s

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  changes is determined. gyno nipples⟦ fat⟧  →  Gyno nipples fat⟪ inverted⟫⏎⏎  (0.85, h0)
-  to Reconsider Building a Solar-P⟦owered⟧  →   You Want A Solar-Powered⟪ Tiny⟫ House  (0.16, h0)
-  In CSP magazine earlier this year [C⟦SP⟧  →  ⏎⏎Jim Fisher (CSP⟪ Daily⟫ News  (0.55, h0)
-  and office furniture section, I found this⟦ adjustable⟧  →  Simple Adjustable⟪ Standing⟫ Desk  (0.34, h0)
-  the crowds of students soliciting new members⟦ into⟧  →  1⏎⏎Part-Timing at⟪ Evil⟫ Organization  (0.56, h0)
-  like to know is..........can i⟦ connect⟧  →  I do know how to connect⟪ remotely⟫ to  (0.83, h0)

#### L14 kv0 c42 (head h0) — work 0.021, rate 0.514 | cos(k, init)=0.73, cos(q, init)=0.92, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  approvals ·  disappears ·  ambitions ·  developments ·  discoveries ·  similarities ·  frustrations · Americans  *(init:  Uses ·  grids ·  witches ·  losses · ANS)*
- `key S_z`: TRIES ·  approvals · clarations · Opens · URNS ·  declarations ·  ignores ·  disappears  *(init: TRIES ·  losses · IVES · ANS · inters)*
- `key R`: ’ · ' · hips · cape · auce · heets · peed · ervice  *(init: ’ · ' · heets · cape · ervice)*
- `key R_z`: ’ · cape · hips · ' · heets · auce · ervice · cales  *(init: ' · ’ · heets · ervice · ervices)*
- `query S`:  miscellaneous ·  worldly ·  mundane ·  inspirational ·  abound ·  purely ·  contradictory ·  supernatural  *(init:  mundane ·  miscellaneous ·  supernatural ·  inspirational ·  worldly)*
- `query S_z`:  motivational ·  Dietary · .managed · .foundation ·  inspirational ·  forestry · explained ·  multiplic  *(init:  Dietary ·  posix ·  powdered · .foundation ·  motivational)*
- `query R`: nts · -images ·  assets ·  genes ·  lesions ·  pixels ·  papers ·  peptides  *(init: nts ·  assets ·  variables ·  papers ·  goodies)*
- `query R_z`: nts · -images ·  assets ·  lesions ·  markers ·  papers ·  peptides ·  plates  *(init: nts ·  assets ·  variables ·  pixels ·  papers)*

**Top keys:**

-  muscles around the head when a headache is present).⏎⟪Tests⟫ are not
- ensor & Kenneth J. Peak⏎⏎The Problem of⟪ Crimes⟫ Against Tour
- , whatever you can do to not fall off.⟪ Actions⟫ are the
- odeMap, leases, neededReplication, pending⟪Creates⟫, heart
- , allowing US Southern Command the use of seven military⟪ bases⟫ – three
- ak and van ryn. Thats 10⟪ pieces⟫ of trash
-  of of the fall are right around the corner.⟪ Things⟫ kick off
-  p.63], we ran a story on rising⟪ multiples⟫. Along

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  for you to save as they are the⟦ solid⟧  →   search for stores that sell modest⟪ materials⟫ would  (0.20, h0)
-  on⏎⏎What's Happening⏎⏎The⟦ Biggest⟧  →  The Biggest⟪ Stories⟫ Of  (0.94, h0)
-  boost fertility.⏎⏎    Soya Isofl⟦av⟧  →  Soya Isoflav⟪ones⟫⏎⏎  (0.78, h0)
-  the information provided by the Daily Intake⟦ Calcul⟧  →   by the Daily Intake Calcul⟪ators⟫ are  (0.40, h0)
-  the Lord of the Rings books, high⟦ fantasy⟧  →   read the Lord of the Rings⟪ books⟫,  (0.39, h0)
- 's had a longer career. My End⟦orse⟧  →  ment For LinkedIn's Endorse⟪ments⟫⏎⏎  (0.14, h0)

### L14 kv1

#### L14 kv1 c91 (head h3) — work 0.039, rate 0.473 | cos(k, init)=0.49, cos(q, init)=0.70, cos(k, q)=+0.34

**Lens reads (trained; init in parentheses):**

- `key S`: ..\n\n\n\n ·  travelling ·  traveling · """\n\n\n ·  assemblies · ..\n\n ·  webpage · battle  *(init: erner · SendMessage · _CHANNELS · .ASCII · """\n\n\n)*
- `key S_z`: ..\n\n\n\n · .Configuration · ValueChanged ·  mongoose · ..\n\n · _Config · _confirm · _season  *(init: calendar · _calendar · _resize · ayscale · addEventListener)*
- `key R`: !\n\n · ...\n\n · .\n\n · ....\n\n · \u200b\n\n · ......\n\n · —\n\n · ;\n\n  *(init: !"\n\n · !\n\n · —that · .\n\n · —to)*
- `key R_z`: !\n\n · .\n\n · —\n\n · !!!\n\n · ;\n\n · ...\n\n · '.\n\n · ,.\n\n  *(init: !\n\n · !"\n\n · .\n\n · —to · —you)*
- `query S`:  abound ·  squarely ·  understandably ·  unfortunately ·  thankfully ·  arguably ·  decidedly ·  largely  *(init:  squarely ·  abound ·  folks ·  startling ·  frankly)*
- `query S_z`:  anatomy ·  responsibilities ·  lawmakers ·  carving ·  mañana ·  afterward ·  ancestors ·  watershed  *(init:  mañana ·  afterward · -maker ·  theaters ·  neighbors)*
- `query R`: ...\n\n\n · .\n\n\n · ...\n\n · .\n\n · ....\n\n · ,...\n\n · .\n\n\n\n ·  --  *(init:  -- · — ·  – · —a · --)*
- `query R_z`: .\n\n\n · .\n\n · ...\n\n\n · ...\n\n · .\n\n\n\n · ....\n\n ·  -- ·  ---  *(init:  -- · —a · — · —not · —which)*

**Top keys:**

-  Sortie⏎⏎We are finally doing something evil-like⟪.⏎⏎⏎⟫It is
-  to run back tests over. Those are entirely different⟪ animals⟫.⏎ 
-  starts to sing. But its way more than that⟪ too⟫.⏎⏎Take
-  odds of getting salmonella from an egg are extremely⟪ remote⟫ and you
-  of his legacies meant anything in post-independence⟪ India⟫. However
-  be just treating the symptoms, leaving the gaping wound⟪ untouched⟫. A
- , all our appliances are designed to run on AC⟪ too⟫.⏎⏎I
-  (as appropriate) before changing your diet or nutrition⟪ regimen⟫. You

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  treating the symptoms, leaving the gaping wound⟦ untouched⟧  →   joys of a Christmas to come⟪?⏎⏎⏎⟫Of  (0.80, h3)
- . This mush clogged the drill bit⟦ quickly⟧  →   through the holes in the frame⟪.⏎⏎⏎⟫I  (0.42, h3)
-  league will transform them into quasi-governmental⟦ agencies⟧  →   his loss of "free speech⟪."⏎⏎⏎⟫Yeah  (0.66, h3)
-  even if I headbutt her on the⟦ forehead⟧  →   are finally doing something evil-like⟪.⏎⏎⏎⟫It  (0.71, h3)
-  a decentralization of such volume through blockchain⟦ technology⟧  →   to earn cryptocurrencies, firewood⟪.⏎⏎⏎⟫2  (0.84, h3)
-  will both the taps take to fill the⟦ tank⟧  →  ’s sons is related to me⟪?⏎⏎⏎⏎⏎⏎⟫A  (0.47, h3)

#### L14 kv1 c108 (head h3) — work 0.030, rate 0.493 | cos(k, init)=0.24, cos(q, init)=0.50, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`: """\n\n · """\r\n\r\n · $\\ · $', · "\n\n\n · """\n\n\n · '))\n\n\n · :',  *(init: ..\n\n · ..\n · %%\n ·  ..\n\n · ']}\n)*
- `key S_z`: #include · #import · =plt · ['__ · *** · IMITER · ости · .pyplot  *(init: ..\n\n · ..\n ·  ..\n\n · ..."\n · %\n\n)*
- `key R`:  actual ·  aforementioned ·  same ·  said ·  other · /of · tas · said  *(init: ...\n\n\n · ...\r\n · ...\n · ...\n\n ·  ...\r\n)*
- `key R_z`:  actual ·  said · said · rgan ·  aforementioned · _', ·  desired ·  most  *(init: ...\r\n · -----\n · ...\n\n\n · When · ...\n)*
- `query S`:  freaking ·  supposedly ·  abound ·  basically ·  mainly ·  kinda ·  squarely ·  downright  *(init:  HUGE ·  yeah ·  angst ·  ppl ·  freaking)*
- `query S_z`:  splice ·  torso ·  sideways ·  alors ·  exemple ·  linker ·  quelle ·  infos  *(init:  ici · .what ·  today ·  tostring ·  seulement)*
- `query R`: ...\n\n\n ·  ...\n · â ·  â ·  ...\n\n · Â · Ã ·  Ã  *(init:  ... ·  … · ... · … · ....)*
- `query R_z`: â ·  ...\n ·  Ã ·  â · ...\n\n\n · Â · Ã ·  ...\n\n  *(init:  ... ·  .... · … · ..... · ....)*

**Top keys:**

-  and go over and talk and what not, in⟪ the⟫ middle of
- , and host governments and communities.1 It is⟪ the⟫ United States
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  Ms Meena Knadasamy. She alleged in⟪ the⟫ poem that
-  an annoying bit of faux-gravitas that has⟪ the⟫ added irrit
-  Swap Force and Call of Duty. The two are⟪ the⟫ biggest franchises
-  during ovulation.⏎    FSH is released at⟪ the⟫ start of
-  was ringing right inside my head. Being greeted in⟪ the⟫ morning by

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  know what's another good sign? When⟦ someone⟧  →   likely to endorse others. There⟪â⟫€™  (0.48, h3)
-  is to be sold up being for weeks⟦.⏎⏎⟧  →   find on its own.⏎⏎In⟪ the⟫ obese  (0.23, h2)
- ymology of śamatha and shiney⟦:⏎⏎⟧  →  ") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan  (0.54, h2)
-  phantasm; it is the worst⟦.⏎⏎⟧  →   my head. Being greeted in⟪ the⟫ morning  (0.53, h2)
-  city who you have to get approvals from⟦.⏎⏎⟧  →   people a day are moving to⟪ the⟫ state  (0.25, h2)
-  worst A-side after becoming major for sure⟦.⏎⏎⟧  →   a song that IS tied to⟪ the⟫ series  (0.37, h2)

#### L14 kv1 c16 (head h2) — work 0.028, rate 0.413 | cos(k, init)=0.77, cos(q, init)=0.94, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  u ·  kinda ·  gotta ·  c ·  ppl ·  yo ·  j ·  s  *(init: "S · *M · >N ·  T · *L)*
- `key S_z`: "M · >s · _To · -u · "T ·  u · /U · /u  *(init: ’T · _ms · ¦x · .ms · (gs)*
- `key R`:  be ·  solve · -be ·  generalize ·  clarify · BE · abb · enez  *(init:  be · :\\ ·  generalize · iams ·  exclude)*
- `key R_z`:  be ·  solve · -be ·  accommodate ·  clarify ·  bring ·  reach · enez  *(init:  be ·  exclude ·  solve ·  accommodate · :\\)*
- `query S`:  cock ·  harsh ·  fore ·  hind ·  arch ·  hence ·  scar ·  wrest  *(init:  cock ·  Ecc · /h ·  tub · (in)*
- `query S_z`: /con · (head ·  Nut · \tout · -ins · -grand ·  arch · -ch  *(init: /con ·  Nut ·  hus ·  hyp · -grand)*
- `query R`: am · or · op · om · ur · le · ol · ag  *(init: am · op · ol · ur · ro)*
- `query R_z`: am · om · um · ur · up · le · or · op  *(init: ol · ag · en · am · ur)*

**Top keys:**

-  restaurant owner that the risk of illness is small,⟪ can⟫ be a
- ,183 to $218,202. This possibility⟪ could⟫ regain Guill
-  Google⏎    Look at the center of the flowers⟪ to⟫ identify l
-  around at furniture, keeping an open mind to what⟪ could⟫ be used
-  engaged so everyone can enjoy the experience. "This⟪ could⟫ be done
-  local, wild-caught fish. While fish farming⟪ can⟫ absolutely be
-  central means by which totalitarian regimes control their populace.⏎⏎⟪To⟫ do this
-  of your company.⏎⏎1. Differing expectations⟪ can⟫ cause conflict

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- -inflammatory painkillers, rather than par⟦acet⟧  →   posture, and exercise may help⟪ to⟫ prevent  (0.44, h2)
-  and never will be.⏎⏎From here H⟦ux⟧  →   his time, Adolf Hitler,⟪ to⟫ explore  (0.37, h2)
-  separate and live independently after that. These⟦ cater⟧  →   about five days to a week⟪ to⟫ complete  (0.19, h2)
-  salmonella bacteria. The odds of getting⟦ salmon⟧  →   risk of illness is small,⟪ can⟫ be  (0.20, h2)
- . Sophie (Mélissa Dés⟦orm⟧  →   engaging young couple, who happen⟪ to⟫ have  (0.28, h2)
-  is not really to determine “whether such⟦ isol⟧  →   health epidemiology is not really⟪ to⟫ determine  (0.66, h2)

#### L14 kv1 c45 (head h3) — work 0.025, rate 0.443 | cos(k, init)=0.50, cos(q, init)=0.63, cos(k, q)=+0.32

**Lens reads (trained; init in parentheses):**

- `key S`:  \xad ·  …. ·  \u200b\u200b ·  \xa0 · \xa0\xa0 ·  .. · \t \n ·  Often  *(init:  ). ·  "). ·  ]. ·  ).\n\n ·  。)*
- `key S_z`:  \xa0 ·  />< ·  />\n ·  -. ·    · -. ·  /> ·  /.  *(init:  ). ·  ]. · .). ·  。 · ?).)*
- `key R`: \xa0 · Â · \xa0\n · \xa0\xa0 · \xa0\xa0\xa0 · \ufeff · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 ·  […]\n\n  *(init: \ufeff · \xa0 ·  \\\n · Â · \xa0\n)*
- `key R_z`:  […]\n\n · >>> ·  Because · Â · \u200b\n\n · \ufeff · liament · \xa0\xa0\xa0  *(init: \ufeff ·  \n\n ·  Because ·  \\\n ·  But)*
- `query S`:  HUGE ·  scary ·  unfortunately ·  hopefully ·  freaking ·  abound ·  hugely ·  huge  *(init:  alot ·  HUGE ·  etc ·  Ebay ·  roads)*
- `query S_z`:  click ·  Doc ·  donn ·  roller ·  .. ·  Too ·  changer ·  VERSION  *(init:  toc · _nb ·  roads ·  weiter ·  changer)*
- `query R`:  ...\n\n ·  [...]\n\n · Ã ·  […]\n\n ·  ...\n ·  …\n\n ·  ... · Â  *(init:  ... ·  -- ·  - ·  .. ·  —)*
- `query R_z`:  [...]\n\n ·  ...\n\n · Ã ·  […]\n\n ·  …\n\n · ....\n\n · ......\n\n ·  ...  *(init:  -- ·  --- ·  ... ·  — ·  -)*

**Top keys:**

-  together, so don't let this article discourage you⟪!⏎⏎⟫So You
-  "favorite" misintepreted Scripture passages⟪⏎⏎⟫One of
- ’s disease - stem from the proteostasis failure⟪.⟫ ⏎⏎
-  language, comes up every now and then in forums⟪.⏎⏎⟫I suppose
-  home gardeners for their elegant, showy flowers⟪.⟫ Both are
-  point source is high enough to warrant epidemiologic investigation⟪.⟫ Second,
-  to see where he thought the investment dollars were flowing⟪.⏎⏎⟫Here's
-  Huxley discusses the role and use of propaganda⟪.⟫ Specifically how

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  your server, I will recommend using P⟦EAR⟧  →   your email account on both servers⟪.⏎⏎⟫Altern  (0.07, h2)
-  to reduce the impact they have on the⟦ environment⟧  →  't let this article discourage you⟪!⏎⏎⟫So  (0.57, h3)
-  not letting mismatched socks get in the⟦ way⟧  →  Here are my Mumbai Winter favourites⟪ :⏎⏎⟫en  (0.60, h3)
-  consider what to do straightaway. Up⟦-to⟧  →  ⟪Home⟫ Ren  (0.08, h2)
-  plant families and have distinct features and cultural⟦ needs⟧  →   identify lilies and orchids⟪.⏎⏎⏎⟫     (0.58, h3)
-  to sing. But its way more than⟦ that⟧  →  4 is such a compelling show⟪⏎⏎⟫Let  (0.52, h3)

### L14 kv2

#### L14 kv2 c79 (head h5) — work 0.038, rate 0.446 | cos(k, init)=0.70, cos(q, init)=0.88, cos(k, q)=+0.19

**Lens reads (trained; init in parentheses):**

- `key S`: High ·  Mild · Extreme · Advanced ·  minimum ·  Final · Final ·  maximum  *(init: High ·  High · Great · high ·  moderate)*
- `key S_z`: _HIGH · .Simple · final · _FAR · Final ·  Final · _MIDDLE · .extra  *(init: High · _HIGH · .High · Great · .Simple)*
- `key R`: mente · -hearted · most · ness ·  enough · -minded · LY · (er  *(init: mente ·  enough · LY · (er · ly)*
- `key R_z`: -hearted · mente · Enough · -minded · (er · most · -standing · ness  *(init: (er · mente ·  enough · LY · Enough)*
- `query S`:  basically ·  somehow ·  freaking ·  HUGE ·  abound ·  supposedly ·  purely ·  hopefully  *(init:  abound ·  looming ·  freaking ·  somehow ·  purely)*
- `query S_z`:  alguna ·  estas ·  akan ·  removes ·  sebagai ·  nobody ·  masih ·  нет  *(init:  masih ·  becomes ·  above · Above ·  removes)*
- `query R`:  Fine ·  Big · ++++++++ ·  cheap ·  Petty ·  Large ·  ultra · Fine  *(init:  small ·  Big ·  Large ·  large ·  Petty)*
- `query R_z`:  Big ·  Fine ·  Petty · ++++++++ ·  Large · Fine ·  cheap ·  ultra  *(init:  small ·  large ·  Large ·  Big ·  Small)*

**Top keys:**

- 2) and the impracticality and expense of⟪ better⟫ performing technologies
-  than construct large power and water infrastructure projects I propose⟪ smaller⟫ projects on
- edit: I failed you, I’m sorry)⏎⟪Short⟫ note:
- -established relationship exists between increases in crime and tourism;⟪ major⟫ economic crimes
-  Energy Needs Example Energy Needs⏎You are very active⟪ Higher⟫ You are
-  John, who enthusiastically launched into a conversation about the⟪ harsh⟫ winter and
-  Vocal)⏎  8. Hobo Brazil (⟪Less⟫ Vocal)⏎
-  company. Guillermo’s first found out that many⟪ smaller⟫ companies were

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  machine you want to remote into.⏎⏎An⟦ even⟧  →   were on the network.⏎⏎A⟪ less⟫ secure  (0.72, h5)
-  Shin•Seishun Sonomono⟦ (⟧  →  8. Hobo Brazil (⟪Less⟫ Vocal  (0.35, h5)
- ⏎You are very active Higher You are⟦ inactive⟧  →   Needs⏎You are very active⟪ Higher⟫ You  (0.50, h5)
-  or concentrating. It can have can have⟦ long⟧  →  . It can have can have⟪ long⟫ term  (0.95, h4)
-  in a recent (and a second not⟦-so⟧  →   in a recent (and a⟪ second⟫ not  (0.38, h5)
-  strategy. Todd has a pretty fairly clean⟦,⟧  →  . Todd has a pretty fairly⟪ clean⟫,  (0.75, h4)

#### L14 kv2 c120 (head h5) — work 0.015, rate 0.360 | cos(k, init)=0.38, cos(q, init)=0.41, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`: “. ·  flawless · “, ·  chiefly · …" ·  “… ·  lofty ·  […]  *(init: .'''\n · ”。 · ）。 · :', · .'')*
- `key S_z`:  "\'. · …" · ↑ · *. ·  '*. · %; ·  "*. · ,’’  *(init: .” · ." · ”。 · ;"> · .'')*
- `key R`:  &# ·  While · while ·  nackt · izin · âm · \text · yne  *(init:  However ·  These ·  Meanwhile ·  Furthermore ·  While)*
- `key R_z`:  While ·  For · while ·  nackt ·  Several · yne ·  When ·  The  *(init:  If ·  For ·  However ·  While · For)*
- `query S`:  largely ·  squarely ·  vastly ·  rampant ·  openly ·  heavily ·  freaking ·  arguably  *(init:  Hartford ·  chuckled ·  unprecedented ·  Hampton ·  Nashville)*
- `query S_z`:  sleek ·  bridges ·  skyrocket ·  countert ·  outpost ·  backlight ·  restless ·  usher  *(init: .Utc · ekyll ·  Dalton · .HTML · ridged)*
- `query R`:  &# ·  Found · &nbsp ·  \u200b · \u200b ·  public · &# · geme  *(init: urd · Added ·  another ·  furthermore · apons)*
- `query R_z`:  Found · geme · public ·  public · ин ·  physically ·  hydr · п  *(init: Added · urd · stage ·  principal · CID)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
- Twenty-Nine Medical Causes of “Schizophrenia⟪”⏎⏎⟫Excerpt
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
-  - stem from the proteostasis failure. ⟪⏎⏎⟫My group
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . –  chrisaycock Jan⟦ ⟧  →    chrisaycock Jan⟪ ⟫15  (0.97, h5)
- LAN IP Address" –  Matt Jun⟦ ⟧  →   Address" –  Matt Jun⟪ ⟫4  (0.82, h5)
- , 2019, last accessed July⟦ ⟧  →  2019, last accessed July⟪ ⟫7  (0.61, h5)
-  balance me out?⏎no reactions⏎⏎comments⟦ (⟧  →   out?⏎no reactions⏎⏎comments⟪ (⟫7  (0.81, h5)
-  Peacock, Esq. on April⟦ ⟧  →  , Esq. on April⟪ ⟫29  (0.82, h5)
- Salivary stones are present in about⟦ ⟧  →  ary stones are present in about⟪ ⟫1  (0.72, h5)

#### L14 kv2 c88 (head h4) — work 0.015, rate 0.475 | cos(k, init)=0.62, cos(q, init)=0.78, cos(k, q)=+0.64

**Lens reads (trained; init in parentheses):**

- `key S`: '));\n\n · """\r\n\r\n · '''\n\n · */\n\n · '''\r\n · """\n\n · ".\n\n\n\n · ."),\n  *(init: "},\n · _GR · ---------------\n · ."""\n · Grid)*
- `key S_z`: croll · --------\n\n · draw · '));\n\n · },{" · _draw · .Flag · },\n  *(init: -scripts · /footer · -reference · _reference · -grid)*
- `key R`:  · · origin · elist · (s ·  Ś ·  ↓ ·  information · ssa  *(init: \n · arrant · quo ·  rep · lift)*
- `key R_z`: origin ·  information · ssa ·  Monk · elist ·  <!-- ·  【 ·  Ś  *(init:  tracking · \n · Military · arrant ·  Tracking)*
- `query S`:  worldwide ·  unfavorable ·  garlic ·  backyard ·  favorable ·  heartbreaking ·  waterfront ·  mainland  *(init: ()." · ,'# · \t\t\r\n ·  decrease · """\r\n\r\n)*
- `query S_z`:  "-// · .Default · -default · Allowed · ("../../ ·  Favorites · copyright · chw  *(init: _forward · _circle · .LEFT · _footer · ().")*
- `query R`:  ↓ · Alt · /left · 本 · _arrow · -left · /right ·  <!--  *(init:  ↓ ·  ✓ · thro ·  hrs · wich)*
- `query R_z`: /left · /right · Alt · ened · )(* · Wrong · (left · 563  *(init:  ↓ · lı ·  curled ·  ✓ ·  ✔)*

**Top keys:**

- ⏎this wiki⏎Add New Page⏎⏎Ad blocker⟪ interference⟫ detected!⏎⏎⏎⏎
- 3, 2013) - News -⏎Switch⟪ Lights⟫⏎⏎The
- ? Visit our professional site⏎⏎Please enter a legal⟪ issue⟫ and/or
-  : 21 Minutes ago!⏎⏎The Fiery Cross⟪ Reviews⟫⏎⏎ 
-  balance me out?⏎no reactions⏎⏎comments (7⟪)⏎⏎⟫  •
-  becuase of global FSNamesystem lock⏎⏎⏎⏎⟪   ⟫ • Type
- forecasting/⏎⏎Other suggestions?⏎⏎share¦improve⟪ this⟫ question⏎
- ⏎  (Redirected from Luna moth)⏎⟪Jump⟫ to:

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- /⏎⏎Other suggestions?⏎⏎share¦improve⟦ this⟧  →   suggestions?⏎⏎share¦improve⟪ this⟫ question  (0.93, h4)
-  soy balance me out?⏎no reactions⏎⏎⟦comments⟧  →   me out?⏎no reactions⏎⏎⟪comments⟫ (  (0.85, h4)
-  a production server.)⏎⏎share¦improve⟦ this⟧  →   advanced!!⏎⏎share¦improve⟪ this⟫ question  (0.45, h4)
-  find more options.⏎⏎share¦improve⟦ this⟧  →   options.⏎⏎share¦improve⟪ this⟫ answer  (0.40, h4)
-  from Thomas Jefferson:⏎⏎“If a nation expects⟦ to⟧  →   Jefferson:⏎⏎“If a nation expects⟪ to⟫ be  (0.96, h4)
-  2013) - News -⏎Switch⟦ Lights⟧  →  3) - News -⏎Switch⟪ Lights⟫⏎⏎  (1.00, h4)

#### L14 kv2 c50 (head h4) — work 0.014, rate 0.464 | cos(k, init)=0.59, cos(q, init)=0.75, cos(k, q)=+0.50

**Lens reads (trained; init in parentheses):**

- `key S`: Kim · él · Ros · Mos ·  Kim ·  Fischer · SAM ·  Sofia  *(init: 150 · Fin · Mo · 166 · Kim)*
- `key S_z`: él · kim · COMM · Kim · mos · Ros · マ · logen  *(init: IRM ·  minerals · 966 · Kin ·  principles)*
- `key R`:  herself · ized ·  himself · ian · isation · 6 · ities · ization  *(init: 7 · 6 · ously · 13 · 16)*
- `key R_z`:  herself · isation · ized · 6 · istic · oser ·  isnt ·  Haj  *(init: 7 · 13 · 6 · 16 · 12)*
- `query S`:  overarching ·  shimmer ·  meticulous ·  revital ·  petty ·  essence ·  bustling ·  eclectic  *(init:  shimmer ·  petty ·  precious ·  swiftly ·  fluct)*
- `query S_z`:  McInt ·  synthes ·  hsv · .enums ·  mús ·  revital ·  substant ·  réal  *(init:  getCurrent ·  McInt · .deep · lowest ·  infinit)*
- `query R`:  herself · ousel ·  &= · western · 01 · \x08 · © · -central  *(init:  &= · ocker · -between · /from · -depth)*
- `query R_z`: -central · 01 · western · ial ·  &= · icial · ousel ·  pivotal  *(init: ocker · -between · さい · 과 · -depth)*

**Top keys:**

-  Wakatte Kurenai January 19,⟪ ⟫2013
-  militarization / FRFI 211 Oct / Nov⟪ ⟫2009
-  appear on the screen.⏎⏎‘Combatant No.⟪ ⟫59603
- ⏎Actias luna female sjh.JPG⏎⟪Scient⟫ific classification
-  Kailash let loose a belch (at⟪ ⟫3:
- . CHAPTER 20 EMOTION 529 Binary options⟪ ⟫100 free
-  to work out your individual recommended daily intake.⏎⏎Step⟪ ⟫1:
-  for many months); in males during puberty (about⟪ ⟫50 to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎9 Answers 9⏎⏎up vote⟦ ⟧  →   Answers 9⏎⏎up vote⟪ ⟫2  (0.99, h4)
-  researchers sourced data from 732 locations in⟦ ⟧  →   data from 732 locations in⟪ ⟫43  (0.65, h4)
-  that now has 65K views and⟦ ⟧  →   has 65K views and⟪ ⟫200  (0.69, h4)
-  worth of Chinese goods, Beijing today March⟦ ⟧  →   Chinese goods, Beijing today March⟪ ⟫23  (0.91, h4)
-  the 1037 APPLYING JAVA Page⟦ ⟧  →  1037 APPLYING JAVA Page⟪ ⟫106  (0.58, h4)
-  Jan 15 '13 at 12⟦:⟧  →  15 '13 at 12⟪:⟫14  (0.37, h4)

### L14 kv3

#### L14 kv3 c64 (head h7) — work 0.053, rate 0.453 | cos(k, init)=0.66, cos(q, init)=0.81, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`: Titan ·  Tesla · Tesla ·  titanium ·  gastric · Apollo ·  Blockchain ·  cryptography  *(init:  Blockchain ·  blockchain ·  battery ·  laptop ·  Airport)*
- `key S_z`:  tensorflow · (SDL · Tesla ·  TensorFlow · tensorflow · .Azure · SQLite · .android  *(init:  Tattoo ·  Airport ·  Blockchain ·  Dolphin · Radio)*
- `key R`: urrent · ian ·  sendData · -powered · OTHER · -like · -induced · mentions  *(init: -related · borne · -induced · ic · -driven)*
- `key R_z`:  sendData · urrent · mentions · -powered · _ADD · ian · ughty · -like  *(init: borne · -related · -driven · -induced · -only)*
- `query S`:  freaking ·  petty ·  badass ·  rampant ·  basically ·  supposedly ·  weird ·  supreme  *(init:  freaking ·  badass ·  looming ·  petty ·  rampant)*
- `query S_z`: .singleton ·  Nike ·  vanilla ·  PSI ·  esa ·  japanese ·  paternal ·  firebase  *(init:  McKenzie ·  vanilla ·  Vanilla ·  humanoid · .foundation)*
- `query R`:  …. ·  physical · uit · ла ·  government · ITA ·  taxes · (--  *(init: ouce ·  discrete ·  optical ·  grocery ·  multim)*
- `query R_z`: ла ·  …. · еч · (-- · uit ·  taxes ·  both · theless  *(init: ouce ·  discrete ·  optical ·  grocery ·  government)*

**Top keys:**

-  for her sibling and a long-distance relationship with boyfriend⟪ Raphael⟫ (S
-  like this is the developers will model the look on⟪ Pandora⟫, which
-  plug in a few important items like my⟪ laptop⟫.
-  four skills that Todd's connections endorsed him for are⟪ blogging⟫, social
- -Frame leg set, called GALANT.⏎⏎The⟪ GAL⟫ANT A
-  and the cost of 22kgs. of⟪ rice⟫ is Rs
- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
- Here's part of that discussion:⏎⏎Q: In⟪ CSP⟫ magazine earlier

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  however less kept up with. Recollect⟦ that⟧  →   or steel for your material.⟪ Steel⟫ is  (0.35, h7)
-  by some really bad luck, you did⟦ get⟧  →   someone getting food poisoning, or⟪ salmon⟫ella  (0.27, h7)
-  if I was wiring my tiny house⟦ with⟧  →   I knew that solar panels provide⟪ DC⟫ energy  (0.24, h7)
- .of sugar, 21 kgs.⟦ of⟧  →   17 kgs. of⟪ tea⟫ is  (0.62, h7)
-  made, but it failed miserably.⟦ Seattle⟧  →  cent) lawsuit against the Seattle⟪ Seahawks⟫.⏎⏎  (0.49, h7)
- able, shi, and in the⟦ case⟧  →  shi-gnas) and the⟪ Sans⟫krit  (0.29, h7)

#### L14 kv3 c63 (head h7) — work 0.029, rate 0.435 | cos(k, init)=0.61, cos(q, init)=0.85, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`:  Wol ·  Wiley ·  Jewel ·  Wag ·  Wig ·  Wagner ·  Ryder ·  Rosa  *(init:  Benny · Johnson · Kevin · 492 · Van)*
- `key S_z`:  Ryder ·  Wiley ·  Wahl ·  Lodge · Wy · Solver ·  Voy ·  Jou  *(init:  Jersey ·  Jed ·  Kingston ·  Benny ·  Kan)*
- `key R`: \\_ ·  \\$ ·  [= · odon ·  Â · \x08 · —who · ``  *(init:  Jr · ’s · 's · ermann · akin)*
- `key R_z`:  [= · _W · \\_ · —who · -Man · ':{' · bob ·  \\$  *(init: -May ·  Jr · -K · ’s · brand)*
- `query S`:  squarely ·  Ironically ·  freaking ·  arguably ·  wholly ·  somehow ·  supposedly ·  ostensibly  *(init:  Putin ·  Mojo ·  whale · Joe ·  Rupert)*
- `query S_z`:  Rupert ·  Kong ·  Kane ·  Oculus ·  Casa ·  Blake · asonic ·  Otto  *(init:  Blake · asonic ·  Rupert ·  Ninja ·  Ray)*
- `query R`:  Chef · ery · ita · ucks ·  Powell ·  Davies ·  ® · chef  *(init:  ® · ery ·  Mr ·  Davies · ottle)*
- `query R_z`:  Chef ·  Davies ·  Lawrence · ery ·  Powell ·  Silva ·  Eli · ita  *(init:  ® ·  Chef · ery ·  Davies ·  Daniels)*

**Top keys:**

-  it's about who plays hard and applies themselves,"⟪ Jed⟫norow
- expecting newbies to trample over.⏎    ⟪ Zack⟫', when
- , Senior Editor/Tobacco, CSP⏎⏎Jim⟪ Fisher⟫ (C
- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al
-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This
-  an op-ed saying as much by Business Editor Todd⟪ Wass⟫erman.
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 't pick just one. Anything by Kas⟦ie⟧  →   point of view, Kasie⟪ West⟫ because  (0.92, h7)
-  is to browse people's profiles. Consider⟦ Todd⟧  →   as much by Business Editor Todd⟪ Wass⟫erman  (0.66, h7)
-  more sophisticated menus, toys, etc.⟦,"⟧  →   plays hard and applies themselves,"⟪ Jed⟫nor  (0.83, h6)
-  of Dallas' Successful Entrepreneurs.⟦ Trev⟧  →  . Tru Def and Trev⟪oy⟫ Pointer  (0.84, h7)
-  last year yet was not offered arbitration.⟦ De⟧  →   staff to Frank and Jamie McC⟪ourt⟫'s  (0.57, h7)
- . ⏎⏎Cut to a shot of⟦ K⟧  →  prachaunish, K⟪uld⟫ip  (0.49, h7)

#### L14 kv3 c71 (head h6) — work 0.021, rate 0.436 | cos(k, init)=-0.01, cos(q, init)=0.12, cos(k, q)=+0.49

**Lens reads (trained; init in parentheses):**

- `key S`:  blatantly ·  burgeoning ·  badass ·  murky ·  Ironically ·  glamorous ·  brilliantly ·  looming  *(init: omet · Sc · ос · ()))\n\n · ()]\n\n)*
- `key S_z`:  volcanic ·  Croat ·  whistlebl ·  Judaism ·  stabbing ·  frivol ·  nutrit ·  nicknamed  *(init: omet · illary · asa · chie ·  >\n)*
- `key R`: &nbsp ·  [...]\n\n · <br · &quot · ~~ · \x92 · &lt · ?\n\n\n\n  *(init: ′ · lam ·  » · [^ · ‘s)*
- `key R_z`: &nbsp · <br · ~~ ·  [...]\n\n · \u200c · 」\n\n · &lt · &quot  *(init: ′ · [^ ·  » · ■ ·  backed)*
- `query S`: ')\r\n\r\n · """\r\n\r\n · ))\r\n\r\n · ()))\n\n · '\r\n\r\n · )]\n\n · ])\r\n\r\n · """\n\n  *(init: """\r\n\r\n · ()))\n\n · ')\r\n\r\n · """\n\n · """\n\n\n)*
- `query S_z`: import ·  {\n · tbody · ############################################################ · culus ·  {\r\n · USE · 673  *(init:  ]\n\n\n · …\n\n\n · _tra ·  {\n\n ·  '''\n\n)*
- `query R`: ¹ · ₀ · adin ·  <![ · ₂ · quir ·  zest · ³  *(init: amb · jab ·  fur · opez · woke)*
- `query R_z`:  HOLDERS · ₀ · Hints · duce · quir · ripple ·  ≥ · .layer  *(init: opez ·  Tiles · amb · avadoc · zhou)*

**Top keys:**

-  of direction for 3 timeframes to roughly gauge⟪ bias⟫ of market
-  you? Probably you were under the influence of a⟪ Uran⟫us transit
- 's in pre-school, we decided to have a⟪ gymn⟫astics party
- . They ⏎      hope that one day, the⟪ QB⟫.EXE
- ⏎⏎I'm not sure what you mean by '⟪PHP⟫ Email Migration
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
- only $10⏎Minimum option price⏎⏎How does⟪ binary⟫ options brokers
- ⏎⏎I do know how to connect remotely to another⟪ Server⟫ running Windows

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  sessions per pint of gyno nipples⟦ fat⟧  →  Gyno nipples fat⟪ inverted⟫⏎⏎  (0.54, h7)
- Salivary stones are present in about⟦ ⟧  →  ary stones are present in about⟪ ⟫1  (0.51, h6)
- 6_afe945920c_b (⟦1⟧  →  fe945920c_b (⟪1⟫)⏎⏎  (0.66, h6)
-  Reserve Co-op Program will receive $2⟦,⟧  →  -op Program will receive $2⟪,⟫000  (0.41, h6)
- eyray's Bar⏎Prev 1⟦ ⟧  →  's Bar⏎Prev 1⟪ ⟫4  (0.58, h6)
-  Kansas City.⏎Photo: Charlie Ried⟦el⟧  →  .⏎Photo: Charlie Ried⟪el⟫ (  (0.30, h6)

#### L14 kv3 c13 (head h7) — work 0.020, rate 0.438 | cos(k, init)=0.63, cos(q, init)=0.73, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`:  trajectory ·  genome ·  ticket ·  cohort ·  diagnosis ·  workflow ·  handshake ·  pyramid  *(init: Model ·  Model ·  message ·  Method ·  view)*
- `key S_z`:  dynasty ·  bakery ·  diagnosis ·  launcher ·  pyramid ·  bitmap ·  genome · .fixture  *(init: Joint ·  Model ·  Joint ·  Variable ·  Balance)*
- `key R`: (s · (es · /method · buch · /event · 件 · inee · /framework  *(init: (s · /method · ings · /language · (es)*
- `key R_z`: (s · (es · /method · buch · inee · /module · /event · enary  *(init: /language · (s · /function · /response · /method)*
- `query S`:  miscellaneous ·  eclectic ·  badass ·  unfortunately ·  freaking ·  overarching ·  looming ·  questionable  *(init: Diagnostic · Democratic · _compute ·  therapeutic ·  diagnostic)*
- `query S_z`:  configurable ·  Homemade · -transitional · political · enticator · _personal ·  Poster ·  dysfunctional  *(init: Fitness · matcher · Authenticate · Diagnostic · Democratic)*
- `query R`:  degree ·  module ·  vara ·  series ·  cylinder · atrice · ntity ·  device  *(init:  relationship ·  paradigm ·  equations · avra ·  structure)*
- `query R_z`:  degree ·  cylinder ·  module · atrice ·  belt ·  configuration ·  device ·  vara  *(init:  paradigm ·  relationship ·  structure ·  framework ·  equations)*

**Top keys:**

-  knowledge that tomorrow may be entirely different. One such⟪ root⟫ cause is
-  factors that contribute to it. It then identifies a⟪ series⟫ of questions
-  sections added by the editor to define and explain each⟪ disorder⟫.)⏎⏎The
-  0 1 4 Each location features a⟪ schedule⟫ and score
- atha) "calm abiding," comprises a⟪ suite⟫, type
-  at all. "Canadian soil" is an annoying⟪ bit⟫ of faux
-  is to have a lock for each one of these⟪ data⟫ structures.
- k inside will be erased. There lies, one⟪ command⟫, so

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- -sided headache, and many people with a⟦ migraine⟧  →   of coffee - a caffeine withdrawal⟪ headache⟫.⏎  (0.20, h7)
-  already. In fact... Your existence is⟦ a⟧  →  . And there's always a⟪ loophole⟫ out  (0.81, h7)
-  step by step until you get to the⟦ other⟧  →   a tightrope between two⟪ buildings⟫ in  (0.81, h7)
-  experience that brings in a new and exciting⟦ adore⟧  →   for your Venus an abrupt love⟪ affair⟫ can  (0.11, h7)
-  3:3⏎⏎Two problems with⟦ this⟧  →  " misintepreted⟪ Scripture⟫ passages  (0.40, h7)
-  for Mozilla Thunderbird and you can follow⟦ same⟧  →   limited, here is the sample⟪ workflow⟫ for  (0.75, h7)

### L14 kv4

#### L14 kv4 c114 (head h8) — work 0.016, rate 0.460 | cos(k, init)=0.65, cos(q, init)=0.82, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  Turbo ·  Electro ·  Colombian ·  Thermal ·  psychedelic ·  raster ·  Plasma ·  cognitive  *(init:  Saddam ·  cybersecurity ·  titanium ·  psychedelic ·  Titanium)*
- `key S_z`:  Plastic ·  Thermal ·  Elastic ·  Colombian ·  Electro ·  Cognitive ·  ethanol ·  polyline  *(init:  mongodb ·  polyline · .Azure · /bootstrap ·  ballet)*
- `key R`: -only · ’s · -related ·  versus · -specific · -m · -level · 's  *(init: ville ·  vars · abad · beth · -only)*
- `key R_z`: -only · -related · -specific · -m · ’s · -level ·  versus · ische  *(init:  vars · ville · abad · MD · beth)*
- `query S`:  freaking ·  somehow ·  kinda ·  badass ·  hopefully ·  abound ·  HUGE ·  disgusting  *(init:  freaking ·  badass ·  abound ·  hopefully ·  HUGE)*
- `query S_z`:  autistic ·  Psychic ·  pancreatic ·  geen ·  gamer ·  Johan ·  psychic ·  comedian  *(init:  redux ·  youngest ·  underrated ·  maar ·  amongst)*
- `query R`:  the ·  these ·  a ·  an ·  Techn ·  some ·  each ·  another  *(init:  earnest ·  female ·  PHYS · ###### ·  the)*
- `query R_z`:  the ·  these ·  a ·  some ·  an ·  Techn ·  each ·  all  *(init:  earnest ·  PHYS · puts · ###### ·  Thur)*

**Top keys:**

- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
-  social consequences. CHAPTER 20 EMOTION 529⟪ Binary⟫ options 
- ⏎⏎Last quarter I pointed out the biggest difference between⟪ EA⟫ and Activ
-  similar title.smoke⏎⏎Predator of Flame⏎⏎⟪Laura⟫ awoke
-  poor you will always have with you ... " --⟪ Matthew⟫ 26
- Here's part of that discussion:⏎⏎Q: In⟪ CSP⟫ magazine earlier
- . Everyone is living together at Fraser's Ridge.⟪ Jamie⟫ gets called
-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Kasie West. Everyone usually just says⟦ Harry⟧  →   West. Everyone usually just says⟪ Harry⟫ Potter  (0.95, h9)
-  But it's clear from the conversation with⟦ Nic⟧  →  's clear from the conversation with⟪ Nic⟫odem  (0.96, h9)
- , Tru Def made his debut at⟦ SX⟧  →  u Def made his debut at⟪ SX⟫SW  (1.00, h9)
-  supported three coups d'etat in⟦ Latin⟧  →   coups d'etat in⟪ Latin⟫ America  (0.88, h9)
-  by John Michell and Pierre-Simon⟦ Lap⟧  →   Michell and Pierre-Simon⟪ Lap⟫lace  (0.98, h9)
- hist philosophy⏎Buddhism and⟦ psycho⟧  →  ⏎Buddhism and⟪ psycho⟫analysis  (0.94, h9)

#### L14 kv4 c67 (head h9) — work 0.016, rate 0.426 | cos(k, init)=0.64, cos(q, init)=0.75, cos(k, q)=+0.71

**Lens reads (trained; init in parentheses):**

- `key S`: \terror · .Boolean · error · Modify · (employee · .Employee · Compare · });\n\n  *(init:  Information · -information · Information ·  Government · Advertisement)*
- `key S_z`: .Boolean · Compare · error · _circle · Modify · \terror ·  Compare · .compare  *(init: Advertisement · -information ·  XMLHttpRequest · [href ·  QWidget)*
- `key R`: ffects ·  ✓ ·  #: ·  ↑ · xac · optional ·  ✔ ·  gratuit  *(init: \n · hift · FullScreen · /items · redo)*
- `key R_z`:  ✓ · ffects ·  ↑ · xac · :no · tracts · /no ·  #:  *(init: \n · conti ·  ¦ ·  conting ·  ✓)*
- `query S`:  mainly ·  beforehand ·  belong ·  Claim ·  nowadays ·  namely ·  yes ·  Everything  *(init: ,.\n\n · ----\n ·  „ · .': · ----\n\n)*
- `query S_z`:  Claim · Claim ·  ： · veal · .return · .common · explain · Move  *(init: _xy · _circle · -. · .getElementById · ,.)*
- `query R`:  No ·  no · oure · No · .no ·  Latest · PU · Nos  *(init: thro ·  ✓ · alter ·  Latest ·  streak)*
- `query R_z`:  No ·  no · No ·  preview · .no · _no · optional · PU  *(init:  ✓ · Deprecated ·  Latest · thro ·  lifting)*

**Top keys:**

-  becuase of global FSNamesystem lock⏎⏎⏎⏎⟪   ⟫ • Type
- % profit in case of right prediction⏎Free demo⟪ account⟫⏎with
- 3, 2013) - News -⏎Switch⟪ Lights⟫⏎⏎The
- ? Would soy balance me out?⏎no reactions⏎⏎⟪comments⟫ (7
- WIRE) -- 12/26/201⟪2⟫ -- Mart
-  a legal issue and/or a location⏎⏎Find a⟪ Lawyer⟫⏎⏎More
- Prev 1 4 5 6 ⟪18⟫ Next⏎
-  on⏎this wiki⏎Add New Page⏎⏎Ad⟪ blocker⟫ interference detected

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- DC connections locally.⏎⏎share¦improve⟦ this⟧  →   server.)⏎⏎share¦improve⟪ this⟫ answer  (0.42, h9)
-  soy balance me out?⏎no reactions⏎⏎⟦comments⟧  →   me out?⏎no reactions⏎⏎⟪comments⟫ (  (0.95, h8)
-  at what frequency.⏎⏎share¦improve⟦ this⟧  →   suggestions?⏎⏎share¦improve⟪ this⟫ question  (0.43, h8)
-  find more options.⏎⏎share¦improve⟦ this⟧  →   options.⏎⏎share¦improve⟪ this⟫ answer  (0.78, h9)
-  — solarblade @ 6:12⟦ am⟧  →  blade @ 6:12⟪ am⟫⏎⏎⏎  (0.94, h9)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  , TX -- (SBW⟪IRE⟫)  (0.98, h9)

#### L14 kv4 c3 (head h9) — work 0.015, rate 0.491 | cos(k, init)=0.45, cos(q, init)=0.68, cos(k, q)=+0.59

**Lens reads (trained; init in parentheses):**

- `key S`: _linear · Animal ·  Animal · _compute · Hyper ·  Advanced · variants · $a  *(init:  setups ·  alliances · _contacts ·  unreliable ·  workplaces)*
- `key S_z`: itives · _linear · inear · _TIMES · _common · .MODE · Axes · oretical  *(init:  alliances · .dependencies ·  accessories ·  attractions ·  favorites)*
- `key R`: ág · (tm · ationship · /framework ·  supporting · oop · inerary · essian  *(init: pace · alties · advisor · .ravel · .item)*
- `key R_z`: ág ·  supporting · ogy · (tm · .getID ·  Wich ·  hood · TRIES  *(init: pace · .item · alties · advisor · /key)*
- `query S`:  earthly ·  freaking ·  entire ·  sheer ·  various ·  huge ·  upper ·  miscellaneous  *(init: “Our ·  EVERY ·  healthy ·  upper · "Our)*
- `query S_z`: (my · (the ·  aller ·  Upper · -your · (raw · (My · (any  *(init: (any · (raw · exact · (real · "Our)*
- `query R`: â · )-- ·  ..."\n · oretical · ,...\n ·  â ·  [= ·  \\`  *(init: ones ·  side · â ·  basis · /all)*
- `query R_z`: )-- · â · (it · oretical ·  ..."\n ·  [= · emes · uary  *(init: ones ·  side · /all · (er ·  basis)*

**Top keys:**

-  different animals.⏎  • First, think about your⟪ end⟫ goal,
-  involves multiple battles. Each battle uses a particular US⟪ legal⟫ rationale,
-  propaganda that is not consonant with anybody’s enlightened⟪ self⟫-interest,
-  family of samādhi ("concentration")⟪ meditation⟫ practices.[
-  in some highly popular tourism venues have a “similar⟪ season⟫ to tourism
-  is to have a lock for each one of these⟪ data⟫ structures.
-  physical exam, and radiologic imaging. A formal⟪ work⟫-up using
-  administration's pursuit of Arab support for a Middle East⟪ security⟫ pact fo

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  is not consonant with anybody’s enlightened⟦ self⟧  →   consonant with anybody’s enlightened⟪ self⟫-interest  (0.76, h9)
- Noble Eightfold Path⏎The Five⟦ Pre⟧  →   Eightfold Path⏎The Five⟪ Pre⟫cepts  (0.89, h9)
- ally collapsed compact objects as a possible ast⟦roph⟧  →   compact objects as a possible ast⟪roph⟫ysical  (0.97, h9)
- 6,500 soldiers. The US Fourth⟦ Naval⟧  →  500 soldiers. The US Fourth⟪ Naval⟫ Fleet  (0.97, h9)
-  battles. Each battle uses a particular US⟦ legal⟧  →   Each battle uses a particular US⟪ legal⟫ rationale  (0.88, h9)
- Species: A. luna⏎Bin⟦omial⟧  →   A. luna⏎Bin⟪omial⟫ name  (0.98, h9)

#### L14 kv4 c39 (head h9) — work 0.014, rate 0.483 | cos(k, init)=0.51, cos(q, init)=0.64, cos(k, q)=+0.61

**Lens reads (trained; init in parentheses):**

- `key S`:  vastly ·  largely ·  solely ·  wholly ·  blatantly ·  somewhat ·  merely ·  greatly  *(init:  cara ·  CAT · аш · bra ·  bra)*
- `key S_z`:  flesh ·  shalt ·  Flesh ·  mau ·  ua · lesh ·  guru ·  mush  *(init:  cara · マ · bra · 可 · ş)*
- `key R`:  make · lessly · make · ´t ·  be · -make ·  actually · otate  *(init:  be ·  reinforce ·  make ·  couple · accom)*
- `key R_z`:  make · make · -make · _make ·  be · .fi · lessly ·  rede  *(init:  be ·  reinforce ·  strengthen ·  make ·  improve)*
- `query S`:  mainly ·  largely ·  somehow ·  mostly ·  hugely ·  somewhat ·  often ·  wholly  *(init:  peoples ·  muc ·  ni ·  mus ·  mandates)*
- `query S_z`:  may ·  user ·  ua ·  one ·  manual · may ·  ia ·  users  *(init:  ni ·  bi ·  mens ·  muc · ;m)*
- `query R`:  make ·  \u200b\u200b ·  maken · make · ename ·  decl · oad ·  making  *(init:  make ·  reason · aid · pheres ·  actually)*
- `query R_z`:  make ·  making ·  actually · make · eor · ename ·  maken ·  decl  *(init:  make ·  actually ·  reason · pheres · ename)*

**Top keys:**

-  use confluence of direction for 3 timeframes⟪ to⟫ roughly gauge
-  out. Be cautious in picking inadequate ones as it⟪ will⟫ just tw
-  inherently unpredictable?⏎⏎Often times a transit of Uranus⟪ will⟫ take something
- ’s text are sections added by the editor to define⟪ and⟫ explain each
-  to make sure you have the facts, so you⟪ can⟫ make an
-  guys from the Dallas area cofounded a company that⟪ would⟫ exemplify
-  and control of proteostasis⏎⏎Each cell ⟪must⟫ keep millions
-  Google⏎    Look at the center of the flowers⟪ to⟫ identify l

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to the table quickly. The little things⟦ can⟧  →   table quickly. The little things⟪ can⟫ go  (0.80, h9)
-  were just a lot of things that didn⟦'t⟧  →   a lot of things that didn⟪'t⟫ need  (0.91, h9)
-  sure you have the facts, so you⟦ can⟧  →   have the facts, so you⟪ can⟫ make  (0.83, h9)
-  size to specify your model and data used⟦ to⟧  →   specify your model and data used⟪ to⟫ run  (0.69, h9)
- ’s offer is reasonable.⏎⏎The process can⟦ also⟧  →   is reasonable.⏎⏎The process can⟪ also⟫ help  (0.41, h9)
-  claim by Madden's original creator, things⟦ could⟧  →   Madden's original creator, things⟪ could⟫ get  (0.66, h9)

### L14 kv5

#### L14 kv5 c94 (head h11) — work 0.051, rate 0.442 | cos(k, init)=0.69, cos(q, init)=0.90, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  ak ·  subdiv ·  Adri ·  Gl ·  Gr ·  suk ·  succ ·  Ap  *(init: Gr ·  pro ·  gr ·  Gr ·  De)*
- `key S_z`:  subdiv · .Br · ogl ·  refl ·  excl ·  Gl · succ ·  Extr  *(init:  pro ·  gr ·  con ·  De ·  Gr)*
- `key R`: ulations · ced · ulators · PIC · imax · dex · Evt · 'l  *(init: dest · PIC ·  hav · ulators · 'l)*
- `key R_z`: PIC · ulations · ulators · ced · Evt ·  Dou · ulated ·  stick  *(init:  У · Evt · PIC · ulators ·  hav)*
- `query S`:  freaking ·  abound ·  looming ·  downright ·  supposedly ·  invariably ·  somehow ·  blatant  *(init:  freaking ·  abound ·  kinda ·  looming ·  supposedly)*
- `query S_z`:  Pune ·  Ebony ·  vero ·  Unicorn ·  pouvoir ·  Über ·  Vive ·  celery  *(init:  beige ·  Vive ·  sui ·  mojo ·  visceral)*
- `query R`: ++++++++ ·  quasi · ponent ·  Extr ·  diz ·  conc · OutOf · ouce  *(init: ****\n ·  diz ·  suck · ++++++++ · structors)*
- `query R_z`: ++++++++ ·  conc · ponent ·  quasi ·  Extr · (-- · OutOf ·  determin  *(init: ****\n ·  diz · ++++++++ · ponent · structors)*

**Top keys:**

-  TV unit - the LACK.⏎⏎I measured my⟪ el⟫bo height
- # is primeau, colton orr,⟪ ex⟫elby
-  "Tru Society" and their clothing line "⟪Auf⟫stand".
-  of the most prominent in exploiting human weaknesses. The⟪ mod⟫us operand
-  but there are also other open source alternatives, like⟪ im⟫apsync
-  axe from the league for a racist rant that was⟪ surre⟫ptit
- . Rather than hide it away, I'm including⟪ rebut⟫tals
- ADOOP-1269⏎⏎DFS Scalability:⟪ nam⟫enode

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  simply allow RDC connections locally.⏎⏎share⟦¦⟧  →  Thanks in advanced!!⏎⏎share¦⟪im⟫prove  (0.82, h11)
- , you'll find more options.⏎⏎share⟦¦⟧  →   any data loss.⏎⏎share¦⟪im⟫prove  (0.98, h11)
-  if you are pregnant or breast-feeding⟦,⟧  →   see how you get on with⟪ par⟫acet  (0.27, h11)
-  rain. In case there is a shot⟦ at⟧  →   effortlessly done without any snow and⟪ down⟫pour  (0.22, h11)
-  you need, at what frequency.⏎⏎share⟦¦⟧  →  /⏎⏎Other suggestions?⏎⏎share¦⟪im⟫prove  (0.97, h11)
-  visual delusion, combined with an⟦ auditory⟧  →   in the morning by a visual⟪ del⟫usion  (0.91, h11)

#### L14 kv5 c13 (head h10) — work 0.026, rate 0.443 | cos(k, init)=0.71, cos(q, init)=0.77, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`:  Hamm · Farm · Han ·  Han · ."""\n\n · .'''\n ·  {}\n\n · \n    \n\n  *(init: ."""\n\n ·  }},\n ·  ],\n\n · '});\n · '};\n)*
- `key S_z`: änder ·  }},\n · Han · .Find · ählen · (hwnd · _imgs ·  Han  *(init: .*;\n\n · ，“ ·  }},\n ·  "";\n\n · '});\n)*
- `key R`: ### · lider · This · äng · meld · TED · ‘ · Ç  *(init: This ·     · The · “ · .loads)*
- `key R_z`: ### · lider · Could · TED · This · GIN · One · äng  *(init: This · Could · What · With · .loads)*
- `query S`:  intertw ·  Freder ·  revital ·  Dubai ·  detox ·  myth ·  myths ·  flirt  *(init: _cr · _coll ·  Coll ·  Cro · _crypto)*
- `query S_z`:  Freder ·  Mehr ·  Frem ·  JB ·  McGr ·  Marcel ·  CFG · .forms  *(init:  Freder ·  Comb ·  zw · zw ·  Mehr)*
- `query R`:  ...\r\n ·  fj ·  sens · iten · him ·  DEV · ...]\n\n ·  dev  *(init:  ...\r\n ·  graves ·  ...)\n ·  River ·  glob)*
- `query R_z`:  sens ·  DEV ·  fj ·  ids ·  dev ·  exist ·  foo ·  idi  *(init:  verse ·  concat ·  graves ·  nurs ·  Verse)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- ichia coli Cluster Evaluation⏎⏎Cite This Article⟪⏎⏎⏎⟫Highlight and
- ⏎⏎Please enter a legal issue and/or a location⟪⏎⏎⟫Find a
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •
- 2014⏎⏎⏎Issue link:⏎⏎Contents of this Issue⟪⏎⏎⏎⟫Page 
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  out?⏎no reactions⏎⏎comments (7⟦)⏎⏎⟧  →  Soya Isoflavones⟪⏎⏎⟫Dos  (0.29, h10)
- élissa Désormeaux-P⟦ou⟧  →   first love is hard to resist⟪⏎⏎⟫Gab  (0.20, h10)
-  as manufacturing. This option was undesirable to⟦ Guill⟧  →  Guillermo Furniture Store Essay⟪⏎⏎⟫Gu  (0.38, h10)
-  at what frequency.⏎⏎share¦improve⟦ this⟧  →   the 2-minute tour ×⟪⏎⏎⟫In  (0.26, h10)
-  a VPN connection.⏎⏎share¦improve⟦ this⟧  →   the 2-minute tour ×⟪⏎⏎⟫I  (0.33, h10)
-  from Orlando Hudson, who won a Gold⟦ Glo⟧  →  What's wrong with the Dodgers⟪?⏎⏎⟫After  (0.69, h10)

#### L14 kv5 c27 (head h10) — work 0.019, rate 0.439 | cos(k, init)=0.40, cos(q, init)=0.72, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`:  Radiation ·  Battery ·  batteries ·  Regression ·  radiation · Robot · simulation ·  battery  *(init:  distributions ·  validations ·  dissatisfaction ·  competitiveness ·  partitions)*
- `key S_z`: Regression · _regression ·  Radiation ·  Supplements ·  batteries · Compression · VENTORY · Indexes  *(init:  distributions ·  victories ·  dissatisfaction ·  competitions ·  Validates)*
- `key R`:  and · /co ·  of ·  while ·  based · ary · /sc · /work  *(init: olutions · ides · heets · ystems · inations)*
- `key R_z`: /co ·  and ·  of · ary · /sc · atic ·  whose ·  while  *(init: olutions · /actions · ides · /products · /functions)*
- `query S`:  abound ·  frankly ·  largely ·  angst ·  squarely ·  somewhat ·  mostly ·  somehow  *(init:  abound ·  angst ·  largely ·  folks ·  rampant)*
- `query S_z`:  respondents ·  entries ·  footnote ·  nomination ·  lecture ·  Episodes ·  audience · gene  *(init:  entries ·  linkage ·  holdings ·  intent · extent)*
- `query R`:  and ·  when ·  but ·  with ·  based ·  since ·  in ·  among  *(init:  in ·  and ·  as ·  when ·  with)*
- `query R_z`:  and ·  when ·  with ·  but ·  in ·  since ·  based ·  needed  *(init:  in ·  and ·  as ·  with ·  when)*

**Top keys:**

-  structure to guide these efforts?⏎⏎Conduct a Data⟪ Inventory⟫⏎⏎Keep
-  UZR/150, two of the more advanced⟪ metrics⟫ used for
- AdditionalBlock is blocked on the global FSNamesystem⟪ lock⟫ for all
-  our application data-mine Youtube to create a Veterans⟪ channel⟫ that pulls
- , announced it would be sending 200 Canadian military⟪ trainers⟫ to Ukraine
-  victim of overfitting if you search for minor⟪ variables⟫ like this
-  Armaments, Albert Speer, delivered a long⟪ speech⟫ in which
-  is a shared digital book that records all those⟪ transactions⟫ of a

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  struggle to plug in a few important⟦ ⟧  →   convert your energy to use regular⟪ appliances⟫⏎⏎  (0.95, h11)
-  period of modern technical development can dispense⟦ with⟧  →   Earlier dictators needed highly qualified⟪ assistants⟫ even  (0.77, h11)
- ative bodies, which in turn generated practical⟦ arrangements⟧  →  , which in turn generated practical⟪ arrangements⟫ in  (0.22, h10)
-  of sacred offering at temples adorned with erotic⟦ sculptures⟧  →   offering at temples adorned with erotic⟪ sculptures⟫.⏎  (0.25, h10)
-  issues regarding molecular profiling as an epidemiologic⟦ tool⟧  →   molecular profiling as an epidemiologic⟪ tool⟫ (  (0.60, h10)
- , otherwise we might be just treating the⟦ symptoms⟧  →   we might be just treating the⟪ symptoms⟫,  (0.51, h10)

#### L14 kv5 c75 (head h10) — work 0.018, rate 0.455 | cos(k, init)=0.46, cos(q, init)=0.70, cos(k, q)=+0.47

**Lens reads (trained; init in parentheses):**

- `key S`: —the ·  systematic ·  physical ·  establishing ·  characteristics ·  diverse ·  systematically ·  experimental  *(init: lex · Lex · 823 ·  Lex · \tX)*
- `key S_z`: clinical · perimental · ("../../ ·  Democratic ·  auxiliary · criteria ·             · compatible  *(init: ces · ets · lex ·  the ·  ces)*
- `key R`:  aforementioned ·  respective · odore ·  confines ·  afore ·  resulting ·  ensuing ·  particular  *(init:  same ·  latest ·  latter ·  following ·  newest)*
- `key R_z`:  aforementioned ·  resulting ·  confines ·  respective ·  pre ·  afore · yun ·  corresponding  *(init:  following ·  latest ·  newest ·  extent ·  fate)*
- `query S`:  miscellaneous ·  commonplace ·  flawless ·  burgeoning ·  worldly ·  downright ·  understandably ·  questionable  *(init: —the · -the · -century ·  accustomed ·  examine)*
- `query S_z`:  unfavorable ·  Fairfield · -health ·  accustomed ·  Fortune ·  unexpected ·  accompanying ·  publicity  *(init: -the · ,the ·  examine · :The · —the)*
- `query R`:  ensuing · /her ·  instant ·  unmistak · ienda ·  [... · ixmap ·  bulk  *(init: /her · -than · .appspot · agas ·  dreaded)*
- `query R_z`: /her ·  ensuing ·  instant · ixmap ·  unmistak · -than ·  Www ·  bulk  *(init: /her · agas ·  bulk · ixmap · -fashioned)*

**Top keys:**

-  was ringing right inside my head. Being greeted in⟪ the⟫ morning by
-  on examining the vari- ables described above in⟪ the⟫ Area arrangement
-  their own. ⏎⏎Recently, Trevoy made⟪ the⟫ front cover
-  our neighborhood who would announce the end of dinner in⟪ the⟫ Shah household
-  in your job, such as your business quickly scans⟪ the⟫ blogosphere
-  which, with remarkable acuteness, he described⟪ the⟫ Nazi tyranny
-  and go over and talk and what not, in⟪ the⟫ middle of
-  governments and communities.1 It is the United States⟪’⟫ second largest

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  job, such as your business quickly scans⟦ the⟧  →   such as your business quickly scans⟪ the⟫ blog  (0.87, h10)
-  the scientists ran simulated scenarios to tease out⟦ the⟧  →   ran simulated scenarios to tease out⟪ the⟫ anthrop  (0.23, h10)
- . ⏎⏎Recently, Trevoy made⟦ the⟧  →  ⏎⏎Recently, Trevoy made⟪ the⟫ front  (0.51, h10)
-  who would announce the end of dinner in⟦ the⟧  →   announce the end of dinner in⟪ the⟫ Shah  (0.60, h10)
-  about her second feature, Gabrielle changed⟦ the⟧  →   second feature, Gabrielle changed⟪ the⟫ nature  (0.66, h10)
-  over and talk and what not, in⟦ the⟧  →   talk and what not, in⟪ the⟫ middle  (0.58, h10)

### L14 kv6

#### L14 kv6 c24 (head h12) — work 0.043, rate 0.315 | cos(k, init)=0.59, cos(q, init)=0.84, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`: “. ·  Demo · didn · %! ·  Demon · +. · 。( ·  demo  *(init: "\r\n\r\n\r\n · "\n\n\n · ."\r\n · ”。 · /\n\n\n)*
- `key S_z`: 제 · Demo ·  Demo · %. · /demo · 。( · --> · .cm  *(init: 。 · ¦.\n · \ufeff\n ·  。 · -demo)*
- `key R`: \text · 1 · ** · \x08 · `` · \ufeff · << · ###  *(init: 10 · 1 · 3 · 200 · 11)*
- `key R_z`: 一个 · \text · << · ACP · ### · 1 · #### · \x08  *(init: 10 · 3 · 200 · 1 · 11)*
- `query S`:  Doesn ·  Seems ·  Yep ·  freaking ·  Yup ·  protr ·  clums ·  squarely  *(init:  Đ ·  Cro · .M ·  Р · .C)*
- `query S_z`:  Didn ·  Doesn · Dep · Opp · Typ ·  Isn · .em ·  Emm  *(init: Dep ·  Ev ·  Đ ·  Emm · Opp)*
- `query R`: amp · nt · 2 · 1 · an · c · emb · ord  *(init: amp · 2 · an · 1 · 3)*
- `query R_z`: nt · amp · 2 · c · 1 · an · onz · ord  *(init: amp · nt · 1 · 2 · an)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
-  on common values, deep friendship and mutual respect.⏎⏎⏎⟪ ⟫ • United
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
- 's do it!' and then it happened". ⟪⏎⏎⟫Two guys
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  part of a single genus comprising only about⟦ ⟧  →   a single genus comprising only about⟪ ⟫100  (0.92, h12)
-  the Dow Jones industrial average plunged more than⟦ ⟧  →   Jones industrial average plunged more than⟪ ⟫572  (0.72, h12)
-  net income would soar and increase more than⟦ ⟧  →   would soar and increase more than⟪ ⟫400  (0.65, h12)
-  that now has 65K views and⟦ ⟧  →   his upcoming album that now has⟪ ⟫65  (0.47, h12)
-  This month in December, we saw over⟦ ⟧  →   in December, we saw over⟪ ⟫500  (0.61, h12)
-  death from choking on food is rated at⟦ ⟧  →   choking on food is rated at⟪ ⟫1  (0.55, h12)

#### L14 kv6 c72 (head h13) — work 0.032, rate 0.443 | cos(k, init)=0.54, cos(q, init)=0.74, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  Structure ·  publication ·  connector ·  organizer · (country ·  transaction ·  Transformation · (fixture  *(init: (character ·  message · \tmessage · structure · (file)*
- `key S_z`: (fixture · (country · .Region · (folder · (dataset ·  functor · fraction ·  Fraction  *(init: movie · (character · /message · message · (team)*
- `key R`: -related · -specific · OTHER · less · swith · mate · wise · mast  *(init: -related · -based · sto · -oriented · osate)*
- `key R_z`: -related · -specific · OTHER · mate · less · swith · -wise · wise  *(init: -based · -oriented · -related · -Based · sto)*
- `query S`:  freaking ·  hopefully ·  supposedly ·  looming ·  downright ·  somehow ·  abound ·  rampant  *(init:  freaking ·  looming ·  mainstream ·  basically ·  rampant)*
- `query S_z`:  ruined ·  recieved ·  incoming · Incoming ·  restricting ·  unlimited · incoming ·  via  *(init:  civilian ·  homemade ·  own ·  popular ·  Pavilion)*
- `query R`:  foreign ·  the · lying ·  any ·  mult ·  food ·  whatever ·  an  *(init:  technological ·  physical ·  discrete ·  structural ·  multim)*
- `query R_z`:  the ·  foreign · lying ·  any ·  whatever ·  an ·  food ·  environmental  *(init:  technological ·  physical ·  structural ·  discrete ·  multim)*

**Top keys:**

-  difference between these two concepts. In this analogy,⟪ activity⟫ is what
-  two into the smoldering cauldron of⟪ leaf⟫ mediocr
-  right to free speech at work (unless it's⟪ Section⟫ 7
-  an interactive relationship among tourists, local businesses, and⟪ host⟫ governments and
-  Vigorous activity, e.g. significant amounts of⟪ sport⟫ or stren
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
-  accidental drowning (1 in 1,000),⟪ storm⟫-related (
-  through education, environmental restoration, sustainable agriculture, reliable⟪ infrastructure⟫, consistent

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  probably best to see how you get on⟦ with⟧  →   you take a further dose of⟪ pain⟫killer  (0.27, h13)
-  2009. As an active user⟦ of⟧  →  . That's more natural for⟪ video⟫ discovery  (0.19, h13)
-  sources. 2. Returns contaminated water⟦ to⟧  →   quantities of water from rivers or⟪ ground⟫ sources  (0.64, h13)
-  my pc. (I actually haven't⟦ used⟧  →  , you can use something like⟪ goto⟫ my  (0.69, h13)
-  high corn diet or are unable to assim⟦ilate⟧  →  . It primarily strikes those lacking⟪ protein⟫ in  (0.39, h13)
-  by some really bad luck, you did⟦ get⟧  →   that the risk of someone getting⟪ food⟫ poisoning  (0.52, h13)

#### L14 kv6 c96 (head h13) — work 0.021, rate 0.435 | cos(k, init)=0.77, cos(q, init)=0.85, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  portrayal ·  mission ·  journey ·  ventured ·  launched ·  formulated ·  ticket ·  trajectory  *(init:  Markets ·  streaming ·  markets · Bank · Market)*
- `key S_z`:  waypoint ·  benchmark · ventory ·  License · strategy · trajectory ·  trail · [state  *(init:  Markets ·  markets · Market ·  landing · rolled)*
- `key R`: (ed · lessly · uate · /use · /remove ·  them · [d · fully  *(init: uate · /display · (ed ·  them · /remove)*
- `key R_z`: (ed · uate · /use · /remove · [d · lessly · /display · /upload  *(init: (ed · /display · uate ·  them · /remove)*
- `query S`:  allegedly ·  supposedly ·  somehow ·  people ·  basically ·  understandably ·  folks ·  nowadays  *(init:  people ·  ppl ·  everybody · People · people)*
- `query S_z`:  olarak · 你 · People · 我们 · _people · 所 · VICE · Sweden  *(init: .role · idea · _people · People ·  estoy)*
- `query R`:  put ·  assim ·  categor ·  раз · mates ·  priorit ·  incub ·  lev  *(init:  put ·  sniff ·  actually ·  read ·  suck)*
- `query R_z`:  put ·  assim ·  раз ·  priorit ·  actually ·  deline ·  lev ·  portrayed  *(init:  put ·  actually ·  sniff ·  read ·  suck)*

**Top keys:**

-  little leprachaunish, Kuldip⟪ launched⟫ into J
-  there, so there is no problem even if I⟪ head⟫butt her
-  problem with other apps like this is the developers will⟪ model⟫ the look
-  down time to search for certain stores where you can⟪ track⟫ down the
-  home at night. You call the police.⏎⏎We⟪ turn⟫ to police
-  story and got to talk to John, who enthusiastically⟪ launched⟫ into a
-  ways to grow into a man that don't involve⟪ laying⟫ the body
-  a somewhat more active LinkedIn user and have in turn⟪ racked⟫ up quite

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  genuine structure, and the better for you⟦ to⟧  →   for certain stores where you can⟪ track⟫ down  (0.13, h13)
- belly of LinkedIn. The easiest way⟦ to⟧  →   that may people are trying to⟪ game⟫ the  (0.68, h13)
-  '13 at 12:42⏎⟦never⟧  →   the following points:⏎⏎  •⟪ Make⟫ sure  (0.10, h13)
-  any popular books you refuse to read?⏎⟦I⟧  →   Are there any popular books you⟪ refuse⟫ to  (0.19, h13)
- File() and closeFile() still needs⟦ to⟧  →  Block() does not need to⟪ hold⟫ the  (0.69, h13)
- lock is well known.⏎It is better⟦ to⟧  →   character. I just want to⟪ check⟫ whether  (0.34, h13)

#### L14 kv6 c10 (head h12) — work 0.018, rate 0.475 | cos(k, init)=0.52, cos(q, init)=0.85, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  does · does ·  may ·  will ·  is ·  was ·  Was ·  Does  *(init: Is · Are · "]= · Was ·  Is)*
- `key S_z`: does ·  does ·  Does · 可 · _does · は ·  will · OULD  *(init: Is · Was · was · Are · _is)*
- `key R`: nt · /is ·  not ·  indeed ·  supposed ·  be ·  NOT · not  *(init: nt ·  also ·  not ·  indeed ·  been)*
- `key R_z`: nt · /is ·  not ·  indeed ·  NOT · not ·  be ·  been  *(init: nt ·  also ·  not ·  been ·  become)*
- `query S`:  angst ·  thus ·  caveat ·  others ·  namely ·  MANY ·  itself ·  abound  *(init:  thus ·  angst ·  itself ·  stuff ·  whatsoever)*
- `query S_z`: elow ·  cual · quelle · others · “They ·  Others · .They ·  Feld  *(init: quelle ·  Others ·  cual ·  others · alars)*
- `query R`:  may ·  can ·  will ·  could ·  might ·  would ·  should ·  has  *(init:  may ·  might ·  will ·  would ·  could)*
- `query R_z`:  may ·  can ·  might ·  could ·  will ·  would ·  has ·  should  *(init:  might ·  may ·  could ·  can ·  will)*

**Top keys:**

- ,183 to $218,202. This possibility⟪ could⟫ regain Guill
- , but the other one looks clearly different.⏎⏎He⟪ must⟫ be from
- The Daily Intake Calculators provided on this website⟪ have⟫ been prepared
-  It is also the shortest of all. One that⟪ could⟫ feel like
-  sounds bit out of character.⏎⏎The Gandhi I knew⟪ would⟫ have said
-  average, 37% of global heat-related deaths⟪ could⟫ be blamed
-  by Business Editor Todd Wasserman. Yet this feature⟪ may⟫ be one
-  lifestyle factors such as stress, posture, and exercise⟪ may⟫ help to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and some may even become unemployed.Farm⟦ers⟧  →   harder life. Blue-collar workers⟪ will⟫ struggle  (0.46, h12)
-  % of current times and the companies direct⟦ costs⟧  →   insurance. However, labor times⟪ would⟫ decrease  (0.39, h12)
- uelling. The Puerto Salgar air⟦ base⟧  →   Palanquero air base⟪ will⟫ support  (0.62, h12)
-  that he WORSHIPS it.⟦ We⟧  →   Shore movies. ⏎     We⟪ can⟫'t  (0.33, h12)
- .⏎⏎A very active teenager, for example⟦,⟧  →   (kJ).  Many people⟪ will⟫ require  (0.63, h12)
-  don't represent open society. The past⟦ society⟧  →   character.⏎⏎The Gandhi I knew⟪ would⟫ have  (0.27, h12)

### L14 kv7

#### L14 kv7 c30 (head h15) — work 0.077, rate 0.443 | cos(k, init)=0.66, cos(q, init)=0.96, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  😉\n\n · ."\r\n · ~\n\n · .*\n\n · _\n\n · ._\n\n · \u200b\n\n ·  ;)\n\n  *(init: ."""\n\n · ."\r\n · ."""\n · """\r\n\r\n · """\n)*
- `key S_z`: .*\n\n · —\n\n · .*\n · `\r\n ·  $\n\n ·  ¦\n\n · ._\n\n · .")\r\n  *(init: .*\n\n · .”\n · .")]\n · :\r\n\r\n ·  ?>\n\n)*
- `key R`: \xa0 · Â · \xa0\xa0 · \xa0\n · \u200b\n\n ·     · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0\xa0  *(init:     · The · What · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 ·        )*
- `key R_z`: drop ·     · Â · \u200b\n\n · The · Because · This · Originally  *(init:     · The · What · If · After)*
- `query S`:  stuff ·  abound ·  nowadays ·  somehow ·  merely ·  priceless ·  nasty ·  itself  *(init:  stuff ·  itself ·  priceless ·  nasty ·  somehow)*
- `query S_z`: _mem · 户 ·  mover · 造 · 料 ·  suc · 及 ·  ime  *(init:  mover ·  Mouth ·  meantime · _mem ·  cares)*
- `query R`: \n · \n\n · \r\n · \n\n\n · \n\n\n\n · "\n · '\n · \n    \n  *(init: \n · \n\n · \n\n\n · \r\n · \n\n\n\n)*
- `query R_z`: \n · \n\n · \r\n · \n\n\n\n · \n\n\n · "\n · '\n · ()\n  *(init: \n · \n\n · \n\n\n\n · \r\n · \n\n\n)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •
- 202pages on⏎this wiki⏎Add New Page⟪⏎⏎⟫Ad blocker
- 's do it!' and then it happened". ⟪⏎⏎⟫Two guys
-  email address has changed to⏎⏎Thanks lovelies⟪!⏎⏎⏎⟫Saturday,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  15 '13 at 12:⟦42⟧  →   the 2-minute tour ×⟪⏎⏎⟫In  (0.28, h15)
-  of Living in a Solar-Powered Tiny⟦ House⟧  →   A Solar-Powered Tiny House⟪⏎⏎⟫Part  (0.31, h15)
-  and a little disappointing.⏎⏎  • Melissa⟦ ♥⟧  →  -10 15:11⟪⏎⏎⟫     (0.34, h15)
-  major for sure.⏎⏎3. Hobo⟦ Brazil⟧  →   @ 6:12 am⟪⏎⏎⏎⟫Track  (0.16, h15)
-  be that person they look up to".⟦ ⟧  →   and then it happened". ⟪⏎⏎⟫Two  (0.67, h15)
-  energy requirements:⏎⏎Example Energy Needs Example Energy⟦ Needs⟧  →  ) or (4) above⟪⏎⏎⟫The  (0.08, h15)

#### L14 kv7 c95 (head h14) — work 0.034, rate 0.473 | cos(k, init)=0.66, cos(q, init)=0.86, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  P ·  W · :S · =S ·  M ·  T ·  B ·  V  *(init:  H ·  M · H · >H ·  W)*
- `key S_z`: "G · .getP · [U · .getS · _BGR · =S · :P · [G  *(init:  H ·  M ·  R ·  W ·  G)*
- `key R`: hill · ida · -factor · igg · &R · oley · teen · -way  *(init: igh · igg · itter · IVE · yr)*
- `key R_z`: hill · GV · oley ·  "= · ODB · ida ·  fois · adox  *(init: igh · igg · -wave · MIT · BL)*
- `query S`:  freaking ·  supposedly ·  basically ·  petty ·  abound ·  pathetic ·  somehow ·  hugely  *(init:  freaking ·  petty ·  supposedly ·  abound ·  somehow)*
- `query S_z`:  Papua ·  Liebe ·  esa · ffffffff ·  quem ·  vera ·  Burlington ·  cerebral  *(init:  McKenzie · Personally ·  essa ·  ozone ·  Said)*
- `query R`: ajaran · (-- · otta ·  five ·  six ·  seven ·  three · "--  *(init: ****\n · "crypto · puts ·  diz · GLOBALS)*
- `query R_z`: otta · (-- · ajaran ·  six ·  five ·  seven · "-- ·  three  *(init: ****\n · "crypto · puts · adies ·  diz)*

**Top keys:**

-  little things can go a long way for parents.⟪ Six⟫ty-seven
-  transition. Activision's next new IP, B⟪ung⟫ie's
- . I'm the cofounder of a product called⟪ Y⟫ippie
-  Hypothyroidism⏎Drug intoxications⏎F⟪olic⟫ acid/B
-  expert, you'll hear plenty of questions about the⟪ First⟫ Amendment over
- 2018. This month in December, we saw⟪ over⟫ 500
- ed platform at the center of the flower, while⟪ C⟫yprip
-  not going to get any better anytime soon.⏎⏎V⟪esa⟫ is a

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- :42⏎never heard of the term⟦ "⟧  →  ¦improve this answer⏎⟪Back⟫testing  (0.22, h14)
- ella” by a long shot.⏎⏎2⟦.⟧  →   Lee⏎  2.⟪ O⟫ton  (0.37, h14)
-  in 3,000) or slipping⟦ (⟧  →  ,000), storm-related (⟪1⟫ in  (0.26, h14)
-  in addition to work described in (2⟦),⟧  →   addition to work described in (⟪2⟫),  (0.16, h14)
-  the frame, and dropped in each of⟦ the⟧  →  .⏎⏎So instead, I got⟪ six⟫,  (0.43, h14)
-  making me all teary eyed and reminiscent⟦,⟧  →  .⏎⏎This reminded me of K⟪.⟫ K  (0.13, h14)

#### L14 kv7 c83 (head h15) — work 0.032, rate 0.444 | cos(k, init)=0.61, cos(q, init)=0.95, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  structure · case ·  recipe ·  cases ·  case ·  Recipe ·  role · Center  *(init: Robin · RE · TP · RO ·  RT)*
- `key S_z`: case · AMPLE · /tasks · _classes ·  Recipe · cale · _SCORE · _cases  *(init: iness · _RT · _READY · _rep · Role)*
- `key R`: .\n\n · .\n ·  revolving · NESS · liness · esy ·  ment · e  *(init: NESS · .\n\n · .… · ity · ness)*
- `key R_z`: .\n\n · .\n · esy ·  ment ·  revolving · NESS ·  amen · isto  *(init: .\n\n ·  because ·  since · NESS · WW)*
- `query S`: /) ·  (?) ·  HUGE · …) ·  blockbuster · ...) ·  badass · ,,,  *(init: /) · …) · ...) ·  :) ·  ….)*
- `query S_z`: 】, · ¦. · __). · ,. · __) · ...) · /) · >;  *(init: ¦. · /) · ...) · __) · ,.)*
- `query R`: \xa0\n · \xa0 · \xa0\xa0 · \xa0\xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \u200b\n\n · \xa0\xa0\xa0\xa0 · \ufeff\n\n  *(init: \xa0\n · \xa0\xa0 · \xa0\xa0\xa0 · \xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0)*
- `query R_z`: \xa0\n · \ufeff\n\n · \u200b\n\n · .\n\n · -\n\n · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0\xa0 · \xa0\xa0  *(init: \xa0\n · \u200b\n\n · \xa0\xa0 · \ufeff\n\n · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0)*

**Top keys:**

-  and yet another wake up call to do something about⟪ it⟫.⏎⏎We
- keiyaku no Cinderella” by a long⟪ shot⟫.⏎⏎2
- . And past is irrelevant anyway to define our present⟪ character⟫. I
-  using a ready made instant soup mix from time to⟪ time⟫, especially
-  process will likely take decades – but it must begin⟪ immediately⟫.⏎Infrastructure
-  that’s all you need⏎To make it all⟪ right⟫.⏎⏎Sh
-  I am obsessed with this genre right⟪ now⟫. 
- 't recognize what He's doing in the here and⟪ now⟫." Essentially

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  left field (when Ramirez leaves next year⟦)⟧  →  ung Hu would be better right⟪ now⟫.⏎⏎  (0.52, h15)
-  He's doing in the here and now⟦."⟧  →  's doing in the here and⟪ now⟫."  (0.58, h15)
-  "Canadian soil" once and for all⟦?⟧  →  Canadian soil" once and for⟪ all⟫?  (0.55, h15)
-  largest collection of heat mortality figures to date⟦.⟧  →   up call to do something about⟪ it⟫.⏎⏎  (0.38, h15)
-  contains proper references for that claim against Gandhi⟦.⟧  →  ically misogynistic by present day⟪ standards⟫.  (0.27, h15)
- ary eyed and reminiscent, I burrp⟦,⟧  →   which might just have been the⟪ case⟫.  (0.51, h15)

#### L14 kv7 c40 (head h15) — work 0.025, rate 0.442 | cos(k, init)=0.66, cos(q, init)=0.94, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  gladly · ‘s ·  Easily ·  desperately ·  YOU · …it · ’ve ·  Lets  *(init: ê ·  Tou · Jay ·  bird ·  dye)*
- `key S_z`: ToDelete ·  kunne · 来 · xEA ·  Txt · 会 ·  Lets ·  essa  *(init: Viet ·  Tou ·  sei ·  sia · _CPU)*
- `key R`:  be ·  give ·  differentiate · \xa0 ·  make · ppers ·  see ·  accelerate  *(init:  be ·  \u200b\u200b ·  see · ting · ilers)*
- `key R_z`:  give ·  be ·  differentiate ·  make ·  see · ppers ·  infect ·  accelerate  *(init:  be ·  see ·  Egyptians · ilers ·  recall)*
- `query S`:  everything ·  stuff ·  mostly ·  basically ·  stupid ·  Mostly ·  everyone ·  thankfully  *(init:  stuff ·  everyone ·  everything ·  everybody ·  something)*
- `query S_z`:  remembers ·  remembering ·  remember ·  disabled ·  remedies · remember · -description ·  complains  *(init:  remembering ·  remembers · remember ·  makers ·  maker)*
- `query R`: .\n\n · .\n · ).\n\n · ).\n · '.\n\n · '.\n ·  .\n\n · ".\n\n  *(init: .\n\n · .\n · ).\n\n ·  .\n\n · ).\n)*
- `query R_z`: .\n\n · .\n · ).\n\n · ).\n · '.\n\n · ".\n\n · '.\n · >.\n  *(init: .\n\n · .\n · ).\n\n · ).\n · '.\n\n)*

**Top keys:**

-  local, wild-caught fish. While fish farming⟪ can⟫ absolutely be
-  was the ideal location for Guillermo’s Furniture Store⟪ to⟫ thrive due
-  inherently unpredictable?⏎⏎Often times a transit of Uranus⟪ will⟫ take something
- _afe945920c_b (1)⏎⏎I⟪ will⟫ find a
-  restaurant owner that the risk of illness is small,⟪ can⟫ be a
-  of generations. In Canada and northern regions, they⟪ can⟫ live up
-  is partnering with Regina’s Public and Catholic school boards⟪ to⟫ provide basic
-  the appeal of tiny houses is the fact that they⟪ can⟫ enable you

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  in a new and exciting adore you have⟦ already⟧  →   emotional response noticed in the chart⟪ can⟫ often  (0.17, h15)
-  to find a way to work around Eth⟦ier⟧  →   forward, the Dodgers are going⟪ to⟫ need  (0.08, h15)
-  about in a way that I never quite⟦ did⟧  →   but with the endorsements, I⟪ can⟫ tell  (0.17, h15)
-  you have to go through [in those⟦ markets⟧  →   IMST Corp., Houston,⟪ to⟫ see  (0.28, h15)
-  to be enrolled in the regular Canadian Army⟦ Reserve⟧  →   the program students will be eligible⟪ to⟫ be  (0.27, h15)
-  comes with a different cost and level of⟦ assurance⟧  →  As a business owner, you⟪ can⟫ have  (0.08, h15)

