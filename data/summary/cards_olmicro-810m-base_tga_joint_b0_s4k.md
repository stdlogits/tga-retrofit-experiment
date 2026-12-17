# Stage 4 Unit Cards: allenai/olmicro-810m-base — `tga_joint_b0_s4k`

Frozen pre-norm SiLU DGA (NoPE), 64 held-out DCLM docs. Each featured unit shows its S-lens & R-lens weight reads (trained vs. ICA init, with cosines in the residual metric), its top key firings `⟪ ⟫`, and its top attention events `⟦query⟧ → ⟪key⟫`.

## Per-layer population summary (student forward pass)

| layer | firing rate (z > b) | key PR | work PR |
|---|---:|---:|---:|
| L4 | 0.492 | 17.1 | 25.0 |
| L9 | 0.489 | 17.2 | 21.8 |
| L14 | 0.492 | 18.3 | 24.7 |

## Featured units (top by work share per KV head)

### L4 kv0

#### L4 kv0 c86 (head h1) — work 0.026, rate 0.444 | cos(k, init)=0.36, cos(q, init)=0.63, cos(k, q)=-0.09

**Lens reads (trained; init in parentheses):**

- `key S`: "}\n\n · ']},\n · "}),\n · \']", · ']],\n · ])), · ?"\n\n\n\n · ")},\n  *(init: tbody · )))))\n · ")},\n · ))),\n ·  )),\n)*
- `key S_z`: . · , · .parametrize · .\n · .\n\n · _pll · pps · _SA  *(init:  the ·  The · tbody · The · .)*
- `key R`:  myself ·  ourselves ·  half · fits ·  busiest · ither · -) ·  herself  *(init: ideos · ilst · intage ·  moreover · ellt)*
- `key R_z`:  half · PlainText · fits · .) ·  cynical ·  nothing · _tf · ither  *(init: ideos ·  MY · ("__ · [:] · _aspect)*
- `query S`:  cleanly ·  anywhere ·  inevitably ·  anymore ·  hopefully ·  radically ·  understandably ·  presumably  *(init:  shy ·  migrant ·  mesmer ·  Shrine ·  protr)*
- `query S_z`:  cleanly ·  anywhere ·  inevitably ·  blindly ·  openly ·  anymore ·  personally ·  quietly  *(init:  migrant ·  Gorgeous ·  Shrine ·  weir ·  protr)*
- `query R`:  center · ely · -center ·  and ·  during ·  when ·  fiber ·  Center  *(init:  and · -based ·  of ·  by · led)*
- `query R_z`: -center ·  center · ely ·  during · . ·  to ·  and ·  fiber  *(init:  and ·  of ·  by · -based · ,)*

**Top keys:**

-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  in Atlanta and only two in St. Louis.⟪ The⟫ different counties
-  level — men who could think and act independently.⟪ The⟫ totalitarian system
-  now a $1.5 billion dollar franchise.⟪ The⟫ company just
-  the contents of the data structure that it protects.⟪ The⟫ global FS
- , it is unlikely you would die from it.⟪ The⟫ general consensus
- . "You don't understand do you? And⟪ the⟫ world isn

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  keep her head down. At least there⟦ was⟧  →   head down. At least there⟪ was⟫ no  (0.65, h1)
- -size enterprises are still vulnerable. There remains⟦ the⟧  →   are still vulnerable. There remains⟪ the⟫ difficulty  (0.25, h1)
-  drinking fountain in there too (that's⟦ why⟧  →   in there too (that's⟪ why⟫ her  (0.53, h1)
-  want that to happen to anyone? I⟦ sure⟧  →   to happen to anyone? I⟪ sure⟫ don  (0.58, h1)
- ), forming the basis for setting up a⟦ number⟧  →   the basis for setting up a⟪ number⟫ of  (0.62, h1)
-  their interaction with their companion stars. There⟦ is⟧  →   with their companion stars. There⟪ is⟫ growing  (0.44, h1)

#### L4 kv0 c80 (head h1) — work 0.015, rate 0.445 | cos(k, init)=0.44, cos(q, init)=0.36, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  JAN · >P · \'")\n · Wa · wa · UMAN · )'\n · :'\n  *(init:  reset · _update · /update · Reset ·  Updates)*
- `key S_z`: ’: · '\\ · '\n · \'")\n · \'",\n · ;&# · xDA · >@  *(init: /update · _update ·  reset ·  ↓ ·  Slut)*
- `key R`:  —\n\n · nan · ney · dio · \']", · apr · ¦M ·  Lyrics  *(init: ayo ·  Translation · ilar · micro · EXPECT)*
- `key R_z`: nan · 162 ·  SO ·  "/", · ney · /profile ·  ------------------------------------------------ ·  Massage  *(init: 388 · _TRANSL ·  sr ·  Translation ·  diffusion)*
- `query S`:  recently ·  soon ·  Soon ·  yesterday · Soon ·  sidelines ·  lately ·  allegedly  *(init: olut ·  Build · =value · .visibility · IMAGE)*
- `query S_z`:  sidelines · 员 ·  recently ·  sua · 些 · requently · keit · uably  *(init: olut · .visibility ·  Build · IMAGE · =value)*
- `query R`: il · ustomed ·  town ·  pattern ·  soit · -pattern ·  patterns · ched  *(init: gain ·  stability · tlement · ican ·  subtly)*
- `query R_z`: ustomed · il ·  а ·  CHECK · <link ·  Heck ·  DESC · CHECK  *(init:  stability ·  subtly ·  generally · tlement · 更新)*

**Top keys:**

-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
-  on⏎⏎What's Happening⏎⏎The Biggest Stories⟪ Of⟫ The Week
-  Duct ¦ Endoscopic Salivary Surgery ¦⟪ Sal⟫ivary
- Saturday, November 8, 2014⏎⏎⟪S⟫isterhood
-  SUNY⏎Site Menu ▼⏎⏎Crimes⟪ Against⟫ Tourists
-  Bergen⏎⏎proteome dynamics and control⟪ of⟫ proteost
-  "favorite" misintepreted Scripture passages⟪⏎⏎⟫One of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . ⏎⏎My group is interested in⟦ how⟧  →   and control of proteostasis⟪⏎⏎⟫Each  (0.48, h1)
-  for black holes of stellar mass or greater⟦.⏎⟧  →   2011⏎⏎Black Hole⟪⏎⏎⟫A  (0.32, h0)
-  justice. This is what the police represent⟦.⏎⏎⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.25, h0)
-  would continue to prioritize cybersecurity and data privacy⟦.⏎⏎⟧  →  rief of Year 2018⟪⏎⏎⟫As  (0.16, h1)
-  $10⏎Minimum option price⏎⏎How⟦ does⟧  →  ⏎Minimum option price⏎⏎How⟪ does⟫ binary  (0.67, h1)
-  much their business is worth.⏎⏎Here are⟦ five⟧  →  ’s your business worth?⏎⏎Five⟪ things⟫ business  (0.33, h1)

#### L4 kv0 c96 (head h1) — work 0.015, rate 0.518 | cos(k, init)=0.04, cos(q, init)=0.18, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  personality ·  tonight ·  evolve ·  visions ·  personalities ·  environments ·  traditionally · \timage  *(init:  Sik ·  mish ·  Hemisphere · Fluid ·  Hosting)*
- `key S_z`:  personality ·  outpost · \timage ·  visions ·  binaries ·  prowess ·  lexical ·  snaps  *(init:  Hemisphere ·  Sik ·  Heads · subnet ·  mish)*
- `key R`: ROSS ·  ADS · chef ·  Surround · ntag · sville · naz · .ua  *(init: aste · idy · dration · olated · ardy)*
- `key R_z`:  ADS ·  veniam · uale · ROSS ·  multic · Advisor ·  deter ·  vapor  *(init: aste · idy ·  merges ·  doctrines · .docker)*
- `query S`: )\n\n\n\n · ?\n\n\n\n\n\n · \n\n\n\n ·  .\n\n\n\n · )\n\n\n\n\n\n · """\n\n · \n\n\n\n\n · )))\n\n\n  *(init:  Sik · -Th · .mixin ·  Tip ·  Mis)*
- `query S_z`: \n\n\n\n · он ·  .\n\n\n\n · )\n\n\n\n · ?\n\n\n\n\n\n · .Binary · ime · Multip  *(init: .mixin ·  Sik · _tip · .getHost · module)*
- `query R`: uelles · phies ·  exchanges · oram · ocard · lesh · inters · ialog  *(init: aims · aware ·  brainstorm · icast · adden)*
- `query R_z`: uelles · aterial · oram ·  exchanges · _swap · softmax · iable · .resize  *(init: aware ·  brainstorm · aims ·  conceptual ·  merges)*

**Top keys:**

- E help file will be ammended so the⟪ evils⟫ that ⏎
- " is an inadequate and misleading diagnosis."Disper⟪ceptions⟫ of unknown
-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
- ing protein dynamics - a “life⟪ record⟫” of
-  does not give accurate prediction.⏎⏎(1) generate⟪ results⟫ in 
-  to talk about some trends we're seeing.⏎⏎On⟪ Risk⟫⏎⏎Last
-  illness is small, can be a daunting task.⟪ Management⟫ will always
-  person at a time, through 1) immediate⟪ medical⟫, financial

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . Roofing materials are extravagant not neglect⟦ing⟧  →  ing materials are extravagant not neglect⟪ing⟫ to  (0.72, h1)
-  reach a height of 35-5⟦/⟧  →   height of 35-5⟪/⟫8  (0.97, h1)
- ,202pages on⏎this wiki⏎⟦Add⟧  →  pages on⏎this wiki⏎⟪Add⟫ New  (0.88, h1)
-  cryptography to secure and verify transactions, as⟦ well⟧  →   secure and verify transactions, as⟪ well⟫ as  (0.69, h1)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →   Nov 2009⏎⏎Pin⟪ It⟫⏎⏎  (0.92, h1)
- ):520. doi:10.320⟦1⟧  →  . doi:10.320⟪1⟫/e  (0.83, h1)

#### L4 kv0 c45 (head h1) — work 0.014, rate 0.453 | cos(k, init)=0.53, cos(q, init)=0.54, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`: .It · AH ·  Ibid ·  Ast · :I · .O · ---</ · ,img  *(init: 568 · \x0c\n · .Images · 566 · IGO)*
- `key S_z`: ---</ · \tfi ·  Ibid · .getElementById ·  ^^ · .</ ·  apa · emsp  *(init: .Images · IGO · \x0c · 568 · .¦)*
- `key R`: fix · am ·  Said · olio · ð · ol · continued · quoted  *(init: ORG ·  UR · lassen · QL · jos)*
- `key R_z`: % · quoted ·  BASIC ·  Iraqi · ..< · trans · fix ·  ladder  *(init:  UR · ORG ·  lax ·  specify ·  shows)*
- `query S`:  Indoor ·  spacious ·  addict ·  Possible ·  apartment ·  hostage ·  indoor ·  inspiring  *(init: (region ·  lens ·  blob ·  object ·  animation)*
- `query S_z`:  Indoor · &( · izzly ·  & · ([\\ · & · ------------------------------------------------ · (offset  *(init:  lens ·  released · (region ·  map ·  Journal)*
- `query R`:  bondage · aq ·  politics · quoted ·  unresolved · lando · ioned ·  Politics  *(init: ulary ·  files · boxed · lim · ers)*
- `query R_z`:  bondage · aq ·  fights ·  worsening ·  hvordan ·  unresolved ·  politics · quoted  *(init:  SEE · ulary ·  RECT ·  files · /contact)*

**Top keys:**

- ⏎Male Luna Moth, Megan McCarty141⟪.jpg⟫⏎Act
-  that can be sustained effortlessly for hours on end.[⟪1⟫] Sam
- ⏎⏎⏎  • Nichole (DirrtyH⟪)⏎⟫    
- Prev 1 4 5 6 ⟪18⟫ Next⏎
-  44 23⏎  • Visitor Address⏎⟪   ⟫ Thorm
-  • F A L L 2 0 ⟪1⟫ 4
-  Closed⏎    • Priority: Major⏎    •⟪ Resolution⟫: Fixed
- le Leaf Hell⏎⏎12,202pages on⏎⟪this⟫ wiki⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you need, at what frequency.⏎⏎share⟦¦⟧  →  ing/⏎⏎Other suggestions?⏎⏎share⟪¦⟫im  (0.39, h1)
-  simply allow RDC connections locally.⏎⏎share⟦¦⟧  →  .⏎⏎Thanks in advanced!!⏎⏎share⟪¦⟫im  (0.27, h1)
- , you'll find more options.⏎⏎share⟦¦⟧  →   without any data loss.⏎⏎share⟪¦⟫im  (0.48, h1)
-  review⏎  • Show author(s)⟦ (⟧  →   pages.⏎Academic literature review⟪⏎⟫   (0.24, h0)
-  using Youtube as their primary platform. More⟦ information⟧  →  More information can be found at⟪⏎⏎⟫About  (0.39, h1)
-  • Melissa ♥ Dog Lover ♥ Martin⏎⟦   ⟧  →  !⏎⏎The Fiery Cross Reviews⟪⏎⏎⟫   (0.13, h0)

### L4 kv1

#### L4 kv1 c124 (head h3) — work 0.031, rate 0.356 | cos(k, init)=0.47, cos(q, init)=0.84, cos(k, q)=-0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  the · \tthe ·  The · nThe · The ·  fundamentally ·  This · This  *(init: tbody · ")},\n · ']},\n · )},\n · nThe)*
- `key S_z`: tbody · From ·  \u200b\u200b · forth ·  These · gather ·  these · These  *(init: tbody ·  the ·  The · The · nThe)*
- `key R`: oretical ·  slightest · ...)\n ·  PORT · ARAM · upy ·  same · YL  *(init:  there · edian ·  newIndex ·  what ·  here)*
- `key R_z`: —is · _TAB · —we · ])\r\n ·  does ·  PORT · sections · upy  *(init:  there ·  what ·  newIndex ·  ASS ·  theoretical)*
- `query S`:  daily · \tbr · \tpart · -br ·  internally ·  regional ·  city · (internal  *(init:  car ·  small ·  short ·  rain · \tis)*
- `query S_z`: \tbr · -br · -General · (dom · (internal · (Binary · _val · -wall  *(init: \tis · \tbe ·  car ·  Separate ·  small)*
- `query R`:  and · , · -sub ·  sub · -class ·  to · -rich · -based  *(init:  and · -core · rock · -sub · -level)*
- `query R_z`:  and · , · -sub ·  sub · -g ·  to · /sub · /b  *(init:  and · -t · -sub · -core ·  sub)*

**Top keys:**

-  take to address the problem and to evaluate responses.⟪ The⟫ guide addresses
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  manufacturing approach could sell similar products at lower prices.⏎⏎⟪In⟫ addition,
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  we could face if emissions continue to grow unchecked.⏎⏎⟪The⟫ effects of
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ! Here We Go! Rock Lee/O⟦ton⟧  →  ⟪K⟫ur  (0.71, h3)
- amatha (Sanskrit; also⟦ orth⟧  →  ⟪Psych⟫ology  (0.64, h3)
-  major players such as Speedway, Hess,⟦ Sun⟧  →  ⟪What⟫ Are  (0.77, h3)
-  by a lack of Vitamin B3 (⟦ni⟧  →  ⟪Thursday⟫,  (0.50, h3)
- (). The first method in invoked when a⟦ dat⟧  →  ⟪Uploaded⟫ image  (0.68, h3)
-  prepared with care, but no warranty,⟦ express⟧  →  ⟪Learn⟫ About  (0.55, h3)

#### L4 kv1 c44 (head h3) — work 0.018, rate 0.419 | cos(k, init)=0.38, cos(q, init)=0.46, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`: .\n\n\n\n\n · .\r\n\r\n · .\n\n\n ·  🙂\n\n · .).\n\n · .''\n\n · "\n\n\n · !\n\n\n  *(init: testdata · )\n\n\n\n · ]\n\n\n\n · '\n\n\n\n ·  :\n\n\n\n)*
- `key S_z`: .\n\n\n\n\n · ..\n\n · .;\n · %.\n\n · ().\n · .\r\n\r\n · .\n\n\n · 。\n\n  *(init: testdata · dating · logout · Hide · (tk)*
- `key R`:  también ·  Student · weis · notated · atomy ·  também · oomla ·  Yourself  *(init: weis · ltk · marks · mine · struments)*
- `key R_z`:  también · weis ·  Student ·  Mot ·  Introduction ·  Published · etheless · oomla  *(init: weis · .le · ltk · marks · UILTIN)*
- `query S`:  characterize · "/>\n ·  spacious ·  homeowners ·  sidewalks ·  shores ·  envis ·  owners  *(init: \t\t\n\t\n ·         \n    \n · (ss ·  Tat ·  tst)*
- `query S_z`: "/>\n ·  envis · =""/>\n · />\n · /*. · %). · /use ·  }]\n  *(init:  gst ·  tst ·  Tat ·  Gst · \t\t\n\t\n)*
- `query R`:  These ·  Their · These ·  They · Their ·  Society · och · rey  *(init: ress · orno · hawk · ually ·  approached)*
- `query R_z`:  These · These ·  Although · .black · Although ·  Society ·  This ·  They  *(init: -lo · -t ·  approached · ress · /s)*

**Top keys:**

-  the flowers to identify lilies and orchids.⏎⏎⏎⟪   ⟫ Lilies
-  central means by which totalitarian regimes control their populace.⏎⏎⟪To⟫ do this
- , so don't let this article discourage you!⏎⏎⟪So⟫ You Think
- um and the brain stem(diancephalon).⏎⏎⟪The⟫ cortex is
-  My experience tells me that this is a mistake.⏎⟪My⟫ prescription for
- -induced climate change is killing humans around the world.⏎⏎⟪More⟫ than one
- iae. eLIFE. 43 pages.⏎⟪Ac⟫ademic literature
- edit: I failed you, I’m sorry)⏎⟪Short⟫ note:

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  achieved through direct negotiations with its Arab neighbors⟦.⏎⏎⟧  →   lifting of the existing embargo.⏎⏎⟪   ⟫ Since  (0.39, h3)
-  cerebellum controls our coordination and balance⟦.⏎⏎⟧  →   stem(diancephalon).⏎⏎⟪The⟫ cortex  (0.28, h3)
-  The patient gradually progresses toward dementia and paralysis⟦.⏎⏎⟧  →   deprivation⏎Heavy metal toxicity⏎⏎⟪Less⟫ Well  (0.54, h3)
-  will lay more eggs in a favorable climate⟦.⏎⏎⏎⟧  →   more eggs in a favorable climate⟪.⏎⏎⏎⟫Each  (0.67, h2)
-  to cover the development of the mobile application⟦.⏎⏎⟧  →   to distribute their video content.⏎⏎⟪"People⟫ don  (0.42, h3)
-  ever so slightly and settled down with satisfaction⟦.⏎⏎⟧  →  anworthy amusement. ⏎⏎⟪Cut⟫ to  (0.23, h3)

#### L4 kv1 c77 (head h2) — work 0.016, rate 0.422 | cos(k, init)=0.66, cos(q, init)=0.68, cos(k, q)=+0.34

**Lens reads (trained; init in parentheses):**

- `key S`: cid · Man · ################################################################ · _AUTHOR · .sequence · ######################################################################## ·  Man · """\r\n  *(init: """\r\n · """\r\n\r\n · ################################################################################\n · """\n · "\r\n\r\n\r\n)*
- `key S_z`: cid · .sequence · ################################################################ · youtu · _AUTHOR · Autor · ######################################################################## · ################################################  *(init: """\r\n · ################################################################ · ----------\n\n · """\n · ############################################################)*
- `key R`:  /\n\n · assy · ua · \n\n · uat · iter ·  $\n\n ·  Non  *(init: isnan · ATUS · logo · pek · eras)*
- `key R_z`: //\n\n · ()\n\n ·  $\n\n ·  //\n\n · $\n\n ·  /\n\n · \n\n · /\n\n  *(init:  Orchestra · Following · ahas · isnan · datatype)*
- `query S`:  soon ·  allegedly ·  spotlight ·  mankind ·  precious ·  pioneer ·  mighty ·  finally  *(init:  recently ·  THIS ·  yesterday ·  Thursday ·  awesome)*
- `query S_z`:  Rage ·  sidelines · GLOBAL ·  \xa0 · Critical ·  spotlight · ecome · Own  *(init:  THIS ·  spotlight ·  recently ·  Thursday ·  brief)*
- `query R`: \n\n ·  sui ·  gratuit · Wiki ·  …\n\n · alse ·  Computer · …\n\n  *(init: đ · \n\n · : ·  Exercises · \n)*
- `query R_z`: \n\n ·  gratuit ·  sui · -a ·  artificial · Wiki ·  Computer · (System  *(init:  rectangular ·  Exercises · đ · : · \n\n)*

**Top keys:**

-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
- ⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald Sterling⟪,⟫ Free Speech
- 5020 Bergen⏎⏎proteome dynamics⟪ and⟫ control of
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
-  HADOOP-1269⏎⏎DFS Scalability⟪:⟫ namen
-  OR⏎⏎Center for Problem-Oriented Policing⟪⏎⏎⟫Powerd
-  For LinkedIn's Endorsements⏎⏎David Berkowitz⟪ is⟫ vice president
- ” is the Most Ridiculous Thing I’ve⟪ ⟫Heard

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  $10⏎Minimum option price⏎⏎How⟦ does⟧  →  ⏎Minimum option price⏎⏎How⟪ does⟫ binary  (0.31, h2)
-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.97, h2)
-  for the materials that you need.⏎⏎House⟦ Ren⟧  →  Home Ren⟪ovation⟫ Ideas  (0.96, h3)
-  the Most Ridiculous Thing I’ve⟦ ⟧  →   Ridiculous Thing I’ve⟪ ⟫He  (0.79, h2)
-  period only 2-3 years;⏎⏎⟦G⟧  →  G⟪yn⟫o  (0.71, h3)
-  useful).⏎⏎I come to talk about the⟦ passive⟧  →  Earn⟪ money⟫ …  (0.36, h2)

#### L4 kv1 c71 (head h2) — work 0.013, rate 0.523 | cos(k, init)=0.24, cos(q, init)=0.40, cos(k, q)=+0.48

**Lens reads (trained; init in parentheses):**

- `key S`: ANTE · 円 · _THREADS · _parallel · Ans · inear · ерж · oric  *(init: _HP · chip ·  Pump ·  Configuration · PHP)*
- `key S_z`: ANTE · _THREADS · 円 · ерж · ulares · .transpose · inear · _parallel  *(init: _HP · chip · .share · .! ·  funcion)*
- `key R`: .\n\n · .)\n\n · ).\n\n · ennis · hib · elen · sk · fty  *(init:  Rounds · ở ·  BOTH · erre · Will)*
- `key R_z`: .\n\n · .)\n\n · ).\n\n · ennis · hib · .[ · elen · .).\n\n  *(init: Will ·  throughout · .Full ·  dés · -J)*
- `query S`:  strength ·  obtain ·  acquire ·  Strength ·  Vehicle ·  issuing ·  skill ·  barrel  *(init: (ip ·  RECT ·  Chlor · SYSTEM ·  emits)*
- `query S_z`:  strength · .realm · .object ·  Vehicle ·  barrel ·  Strength ·  Escort ·  spaced  *(init: .getBlock ·  RECT ·  UNICODE · SYSTEM · (ip)*
- `query R`:  on ·  from ·  like ·  all ·  against ·  everywhere ·  eyes · h  *(init:  rounds ·  Rounds · round · iy · upt)*
- `query R_z`:  on ·  from ·  like ·  all ·  Jonah · .( ·  to · .J  *(init: June ·  rounds ·  June ·  Rounds · round)*

**Top keys:**

-  dispense with such men; thanks to modern methods⟪ of⟫ communication,
-  the global FSNamesystem lock. startFile()⟪ and⟫ closeFile
-  can reach a height of 35-5/⟪8⟫” when
-  night, BUT A COMMAND. YES, A COMMAND⟪!⟫ An evil
-  to need to find a way to work around Eth⟪ier⟫'s problems
-  recognize what He's doing in the here and now⟪."⟫ Essentially,
-  one-meter-square solar panel could provide enough direct current⟪ (⟫DC),
-  I will recommend using PEAR's Net_IMAP⟪ library⟫, which

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  modern technical development can dispense with such⟦ men⟧  →   at the lowest level — men⟪ who⟫ could  (0.44, h3)
-  responded, "If you don't look⟦ at⟧  →   "If you don't look⟪ at⟫ things  (0.42, h2)
-  them to be gone for good... Do⟦ you⟧  →   wanted to protect? Do you⟪ want⟫ them  (0.54, h3)
-  a fat washer on top of each bolt⟦,⟧  →  1/4” bolts,⟪ to⟫ pier  (0.26, h3)
-  biggest franchises in North America and Europe.⟦ Call⟧  →  : Swap Force and Call of⟪ Duty⟫.  (0.66, h3)
-  one-meter-square solar panel could provide enough⟦ direct⟧  →   production facilities let us encourage direct⟪ current⟫-based  (0.93, h3)

### L4 kv2

#### L4 kv2 c50 (head h4) — work 0.029, rate 0.432 | cos(k, init)=0.75, cos(q, init)=0.86, cos(k, q)=+0.39

**Lens reads (trained; init in parentheses):**

- `key S`: \n  \n ·  ();\n · };\n\n ·  "";\n\n · `;\n\n · 。\n ·  '';\n\n · "};\n\n  *(init: "};\n\n · ".\n\n\n\n · .\n\n\n\n ·  ..\n\n · .\r\n\r\n)*
- `key S_z`: ，\n · `;\n ·  ();\n · `;\n\n ·     \n · ?;\n\n · \n  \n ·     \r\n  *(init: =============\n · `;\n\n ·   \r\n ·  \n\n\n · ==============\n)*
- `key R`: \xa0 · \xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0\xa0\xa0 · oop ·  \xa0 \xa0 ·  Otherwise · kar  *(init: ruz · ören ·  swo · iid · oop)*
- `key R_z`:  Otherwise ·  \\\n\n ·  BSD · kar ·  Naturally · See · oop ·  Desmond  *(init:  Remark · .nodeName ·  Obviously · invest · [item)*
- `query S`: \t   \n · \n                \n ·           \r\n · \t\t\n · [\n · \t\t\t\n · __))\n ·    \r\n  *(init:           \r\n · \t\t\t\t\t\r\n ·  Boundary · oundary · \t\t\t\t\t\n)*
- `query S_z`: \n                \n · (),\r\n · \t   \n · \t\t\n · [\n ·           \r\n ·                 \n · ();\n  *(init: oundary · \t\t\t\t\t\r\n ·           \r\n · \t\t\t\t\r\n · //\n)*
- `query R`:  yourselves · alle ·  yourself ·  Your · .ud ·  Outputs · Your ·  Yours  *(init: alle ·  myself · lef · chema ·  clergy)*
- `query R_z`: .ud · alle · 91 · JD · .setY · .isArray ·  Outputs ·  Your  *(init:  clergy · alle · 91 · chema ·  nickel)*

**Top keys:**

-  facts about sustainable fisheries and farmed seafood, etc⟪.⏎⏎⟫haag
-  health, however, can cause serious complexes in males⟪.⏎⏎⟫deca
-  include⏎⏎Factors Contributing to Crimes Against Tourists⟪⏎⏎⏎⟫Tourism
-  They have been dubbed “the natural Clomid,”⟪⏎⟫    As
-  to talk about how to earn cryptocurrencies, firewood⟪.⏎⏎⏎⟫2.
-  Sortie⏎⏎We are finally doing something evil-like⟪.⏎⏎⏎⟫It is
- ceptions that cause schizophrenia is shown in the table below⟪.⏎⏎⟫Causes
-  to disagree,' settling their differences as friends and allies⟪.⏎⏎⟫    At

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  been dubbed “the natural Clomid,”⟦⏎⟧  →   “the natural Clomid,”⟪⏎⟫     (0.92, h5)
- ips, onions and the true lilies⟦.⏎⏎⏎⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.74, h4)
-  the percentage of sugar in the solution?⏎⏎⏎⏎⟦⏎⏎⏎⟧  →   material (in rupees)?⟪⏎⏎⏎⏎⏎⏎⟫A  (0.24, h5)
-  from the barbaric deviation of his philosophy⟦.⏎⏎⏎⟧  →   barbaric deviation of his philosophy⟪.⏎⏎⏎⟫an  (0.97, h4)
-  about how to earn cryptocurrencies, firewood⟦.⏎⏎⏎⟧  →   to earn cryptocurrencies, firewood⟪.⏎⏎⏎⟫2  (0.95, h4)
- -China trade war and Trump tariffs as talks⟦.⏎⏎⟧  →   war and Trump tariffs as talks⟪.⏎⏎⟫Wall  (0.29, h5)

#### L4 kv2 c66 (head h4) — work 0.021, rate 0.532 | cos(k, init)=0.31, cos(q, init)=0.21, cos(k, q)=+0.37

**Lens reads (trained; init in parentheses):**

- `key S`:  primarily ·  scientific ·  understandably ·  kinds ·  guys ·  figured · identify ·  SMALL  *(init:  accent ·  Clarkson · clin ·  Prix ·  Genre)*
- `key S_z`: /account · _near · known · hyp · inspect ·  conoc · #create · _COR  *(init:  accent ·  Prix ·  Genre ·  Clarkson ·  Gauge)*
- `key R`: zech · oppins · atrice · apolis · iddleware ·  manoe · modo · .ua  *(init: awe · uale ·  favour · aw · лож)*
- `key R_z`:  insn ·  در ·  llvm · _filepath · zech · [msg · _pat · naz  *(init: awe · Aw · aw · uale ·  complication)*
- `query S`: ”). · :? · ,’’ · .\r\n\r\n · ?). · /", · ");\n\n\n · "),  *(init: Degree · Deadline · _SS ·  Degree · odem)*
- `query S_z`: :? · IMITER · ”). · ,’’ · /", · "); · ”? · ?  *(init: Degree ·  volont · Deadline ·  Degree · _SS)*
- `query R`:  Pir · oise · uC · .GetCurrent · adora · 非 · gli · obble  *(init: scale · не · "She ·  ballo · bone)*
- `query R_z`: 非 ·  Pir · .GetCurrent · amenti · د · FileName ·  设 · .Configure  *(init:  ballo ·  knit · не ·  salads ·  nomin)*

**Top keys:**

-  of ⏎      time. The mentioning of the command⟪ sends⟫ shivers
- ⏎⏎I'm not sure what you mean by '⟪PHP⟫ Email Migration
-  to advise you when best to take si and what⟪ dosage⟫?⏎⏎I
-  exhausted and you donor have the means to have it⟪ fixed⟫ or renovated
-  to break into your house. Immediately you call the⟪ police⟫.⏎⏎You
- ostasis⏎⏎Each cell must keep millions of⟪ protein⟫ molecules properly
- In technical analysis, we may use confluence of⟪ direction⟫ for 
-  is preposterous. First of all, his⟪ attitude⟫ towards women

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to sort it out. In the event⟦ that⟧  →   sort it out. In the⟪ event⟫ that  (0.46, h5)
-  I could be wrong, but I wouldn⟦'t⟧  →   of all options -- I could⟪ be⟫ wrong  (0.13, h5)
-  any data loss.⏎⏎share¦improve⟦ this⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (0.78, h4)
- , “it expects what never was and⟦ never⟧  →  it expects what never was and⟪ never⟫ will  (0.31, h5)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  , TX -- (SBW⟪IRE⟫)  (0.77, h4)
-  within a few weeks, rarely persists for⟦ many⟧  →  generally resolves spontaneously within a⟪ few⟫ weeks  (0.82, h5)

#### L4 kv2 c69 (head h5) — work 0.019, rate 0.484 | cos(k, init)=0.29, cos(q, init)=0.10, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  })\n\n\n · ANTE ·  ^= · ()")\n · …\n\n\n · "}\n\n · __)\n\n\n · ')])\n  *(init: tbody · ")} · )))))\n · })"\n · ()))\n\n)*
- `key S_z`: ANTE · .parametrize ·  ^= · ерж · _BLOCKS · ITHUB · pps · ::-  *(init: tbody ·  the · The ·  The · the)*
- `key R`: ressing · dig ·  herself · >All ·  there · erved ·  eff · .)\n\n  *(init: _REAL · +": · ideos · OID · urret)*
- `key R_z`: ressing · dig · >All ·  sl · .)\n\n ·  eff · -facing · pillar  *(init: _REAL · +": · urret · _near · ideos)*
- `query S`:  freaking ·  kinda ·  badass ·  weird ·  supposedly ·  rampant ·  innovate ·  thankfully  *(init:  soon ·  cleanly ·  Europe ·  blunt ·  Soon)*
- `query S_z`:  freaking ·  badass ·  freak ·  rampant ·  kinda ·  fucking ·  incredibly ·  brav  *(init:  cleanly ·  stout ·  neatly ·  blunt ·  brav)*
- `query R`:  reports · umpt · ...\n\n ·  labor ·  telling ·  since ·  report ·  here  *(init: -based ·  and · ely · -rich ·  terms)*
- `query R_z`:  reports ·  telling ·  rad ·  since · cribed ·  technical · 710 ·  Skip  *(init: -based · -rich ·  and ·  with · ely)*

**Top keys:**

-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  level — men who could think and act independently.⟪ The⟫ totalitarian system
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  in Atlanta and only two in St. Louis.⟪ The⟫ different counties
-  up huge money to assist with the liberation, and⟪ the⟫ company raised
-  and go over and talk and what not, in⟪ the⟫ middle of
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are
-  the contents of the data structure that it protects.⟪ The⟫ global FS

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ) or slipping (1 in 6⟦,⟧  →   drowning (1 in 1⟪,⟫000  (0.22, h5)
-  them to be gone for good... Do⟦ you⟧  →   to protect? Do you want⟪ them⟫ to  (0.09, h5)
-  not come home at night. You call⟦ the⟧  →   and checking doors. You call⟪ the⟫ police  (0.04, h5)
- ., 67Kgs., 42⟦ K⟧  →   class is recorded as 54⟪ K⟫gs  (0.11, h5)
-  possible to mechanize the lower leadership.⟦ As⟧  →   one man. . . .⟪ Earlier⟫ dict  (0.12, h5)
-  life is not expressing your potential or in⟦ case⟧  →   not expressing your potential or in⟪ case⟫ you  (0.39, h5)

#### L4 kv2 c42 (head h4) — work 0.016, rate 0.532 | cos(k, init)=0.05, cos(q, init)=0.16, cos(k, q)=-0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  kinds ·  widely ·  understandably ·  operate ·  folks ·  stuff ·  guys ·  helping  *(init: (tf ·  Jeremy · illon ·  Therm · .Admin)*
- `key S_z`:  how ·  creature ·  spanning ·  stint ·  regarding ·  lineup ·  shopping ·  kinds  *(init:  ¦\\ · (tf ·  Jeremy · ',' · ighb)*
- `key R`: nt · ador · ROSS · nas ·  \n · adora · ?\n\n\n\n ·  ¦\n  *(init: ither · .begin ·  Sinai ·  LARGE ·  Tenn)*
- `key R_z`: nt ·  the · ador · the ·  differently ·  prosecuted · nts ·  judgments  *(init: ither ·  LARGE · mysql · .begin · _mysql)*
- `query S`: ################################################################################\n ·  Anc · ({})\n · namespace · ')\r\n · Deletes · awaii · /**\n  *(init: brightness · pv ·  Nombre · xmax ·  Lexington)*
- `query S_z`: namespace · =end · _whitespace · xAA · Deletes ·  Anc · /**\n · awaii  *(init: brightness · EMA · xmax · vant · ometrics)*
- `query R`: otate · into · enstein · unik · ]:= ·  consenting · emption · aye  *(init:  Shore · ISTR ·  Shall · istar · shore)*
- `query R_z`: otate ·  cf · emption · enstein · ]:= · rottle · )': · ')->  *(init:  Shore ·  Manufacturers · .quantity · ISTR ·  Manufacturer)*

**Top keys:**

-  “Schizophrenia”⏎⏎Excerpted from Nutrition⟪ and⟫ Mental Ill
-  you some day.⏎Oh, but I, babe⟪,⟫ I’m
- ⏎⏎DFS Scalability: namenode throughput impacted⟪ be⟫cuase
- Instant payments⏎⏎High density environments Their person- al⟪ and⟫ social consequences
-  Lawyer⏎⏎More Options⏎⏎Donald Sterling, Free Speech⟪,⟫ and Other
- Part of a series on⏎⏎⏎Buddhism⟪ and⟫ psychology⏎
- 5020 Bergen⏎⏎proteome dynamics⟪ and⟫ control of
-  a website to advise you when best to take si⟪ and⟫ what dosage

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  materials to sort it out. In the⟦ event⟧  →   sort it out. In the⟪ event⟫ that  (0.72, h5)
-  last was 34 days previous was ⟦33⟧  →   the moment, last was ⟪34⟫ days  (0.65, h5)
-  Binary options 100 free 531 ⟦530⟧  →   CHAPTER 20 EMOTION ⟪529⟫ Binary  (0.40, h5)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  , TX -- (SBW⟪IRE⟫)  (0.77, h4)
- ⏎⏎9 Answers 9⏎⏎up vote⟦ ⟧  →   Answers 9⏎⏎up vote⟪ ⟫2  (0.62, h5)
-  sums of money and other valuables.⟦ Second⟧  →  ,”5 for several reasons.⟪ First⟫,  (0.85, h5)

### L4 kv3

#### L4 kv3 c81 (head h7) — work 0.025, rate 0.434 | cos(k, init)=0.31, cos(q, init)=-0.06, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`:  the ·  The · The · the · )))), · …the · -the ·  THE  *(init: tbody ·  )),\n · "]),\n · )',' · ')),\n)*
- `key S_z`: . · .parametrize · ANTE · , · __', · NoSuch · _pll · umerator  *(init: tbody ·  the ·  The · The · the)*
- `key R`: ither · ])** · ).</ · -) · )” ·  latter ·  others · oretical  *(init: ели ·  herself · oretical · acas · edith)*
- `key R_z`:  Pitt · ither · ])** ·  Bert · ).</ · .) · .NONE ·  BIT  *(init:  fileType ·  simplest · prisingly · ели · Issues)*
- `query S`:  understandably ·  strangely ·  oddly ·  thankfully ·  weird ·  ironically ·  innovate ·  tweaking  *(init:  shy ·  helping ·  vastly ·  soon ·  pervasive)*
- `query S_z`:  admittedly ·  unsure ·  legitimately ·  makeshift ·  purely ·  dentro ·  somewhere ·  understandably  *(init:  Gorgeous ·  shy ·  vastly ·  pervasive ·  cozy)*
- `query R`: urv · .“ · .” ·  organizations · . · ." · ano · .\\"  *(init:  something · -based ·  truly · aba ·  somewhere)*
- `query R_z`: .“ · . · ." · .And ·  organizations · .\n · .\\" · ."),\n  *(init:  something ·  truly · -based ·  literally ·  effectively)*

**Top keys:**

-  now a $1.5 billion dollar franchise.⟪ The⟫ company just
- id flower has a solid column in the center of⟪ the⟫ flower that
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
- able, shi, and in the case of⟪ the⟫ Sanskrit
-  and go over and talk and what not, in⟪ the⟫ middle of
-  in Atlanta and only two in St. Louis.⟪ The⟫ different counties
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  the contents of the data structure that it protects.⟪ The⟫ global FS

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  drama. The interesting parts were few and⟦ far⟧  →   The interesting parts were few and⟪ far⟫ between  (0.76, h7)
-  with anybody’s enlightened self-interest, but⟦ is⟧  →  , and non-rational propaganda⟪ that⟫ is  (0.29, h7)
-  just as much time getting drinks as she⟦ did⟧  →  ), I think she spent just⟪ as⟫ much  (0.28, h7)
-  them (well, most of them⟦ did⟧  →  them (well, most of⟪ them⟫ did  (0.32, h7)
-  cryptography to secure and verify transactions, as⟦ well⟧  →   secure and verify transactions, as⟪ well⟫ as  (0.69, h7)
-  about a where there's demand; it⟦'s⟧  →  Q: So it's not⟪ about⟫ a  (0.18, h7)

#### L4 kv3 c65 (head h7) — work 0.022, rate 0.414 | cos(k, init)=0.56, cos(q, init)=0.54, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`: \n\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n\n · NOT · _RESULTS · \n\n\n\n\n\n\n ·     \n    \n    \n · (f · \t   \n  *(init: .DataFrame · akh ·  documentary · ={{ · _dependencies)*
- `key S_z`: .${ · _RESULTS · UBLISH · {% · (QWidget · <! · 邮箱 · .!  *(init: .DataFrame · ={{ · "></ · .sup · .crt)*
- `key R`: isha · nek ·  Proposal · :\n\n\n · sla ·  Proposed ·  propos ·  proposal  *(init: isl · rael · oggle ·  Osborne · rog)*
- `key R_z`: :N ·  propos · *math · isha · _PARAMS ·  Proposal · natal · uploads  *(init: .linalg · :NO · rael · .logo · ¦null)*
- `query S`:  LLP · ُ · 您 ·  ic · و · 388 ·  HERE · ,\\\n  *(init:  Zoom ·  carbon ·  Lever ·  Carbon ·  Hum)*
- `query S_z`: _PC ·  $($ ·  diesem · /dom · ُ ·  noqa ·  LLP · ,\\\n  *(init:  Zoom ·  Spiral · /cloud ·  Hum · Hum)*
- `query R`: marked · nofollow · MS ·  sé · ...] ·  "> ·  Latest ·  ►  *(init: vit ·  +\n\n · igm · upt ·  vídeo)*
- `query R_z`: marked ·  MOS · MS · nofollow ·  -->\n\n ·  SEE ·  >\n ·  sé  *(init: vit ·  Stuart ·  vídeo ·  Indigenous · .video)*

**Top keys:**

-  at Albany, SUNY⏎Site Menu ▼⟪⏎⏎⟫Crimes
-  Integral · Esoteric · Meditation⏎⏎Part of a⟪ series⟫ on⏎⏎⏎
-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
- geny.onishchenko@uib.no⏎⟪ ⟫ • Phone
-  $1000⏎up to 92%⏎Minimum⟪ deposit⟫⏎only
-  a legal issue and/or a location⏎⏎Find a⟪ Lawyer⟫⏎⏎More
-  Youtube Layout⏎⏎⏎Austin, TX -- (SBW⟪IRE⟫) --
-  server to another , without any data loss.⏎⏎share⟪¦⟫improve

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- -forecasting/⏎⏎Other suggestions?⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.68, h7)
-  if it was a production server.)⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.51, h7)
-  another , without any data loss.⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.75, h7)
- ? Would soy balance me out?⏎no⟦ reactions⟧  →   soy balance me out?⏎no⟪ reactions⟫⏎⏎  (0.79, h7)
-  FSNamesystem lock⏎⏎⏎⏎    • Type⟦:⟧  →  Uploaded⟪ image⟫ for  (0.71, h6)
-  values, deep friendship and mutual respect.⏎⏎⏎⟦ ⟧  →   deep friendship and mutual respect.⏎⏎⏎⟪ ⟫ •  (0.82, h7)

#### L4 kv3 c43 (head h6) — work 0.019, rate 0.561 | cos(k, init)=0.01, cos(q, init)=0.08, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  kinds ·  traditionally · often ·  simplicity ·  doctrine · #create ·  scientific ·  believable  *(init: _Pro · ADIUS · 846 · nero · attro)*
- `key S_z`: #create · _calendar · PROCESS · implements ·  dynasty ·  emple ·  positional ·  specials  *(init: ADIUS · _Pro · [df · ATIONS · Merit)*
- `key R`: atrice · nage · apolis · ocrates · camp · .ua · atron · alth  *(init: enne · ten · ерж · otoxic ·  harmon)*
- `key R_z`:  cauliflower · ocrates ·  Ç · -auth ·  kcal ·  handic ·  Throws · camp  *(init: enne · attrs ·  harmon ·  indicators · ナ)*
- `query S`: /", · }_ · ？” · >',\n · :");\n · ";\n · "}) ·  "").  *(init: )': · ))), · })", · ?>\n\n · ."\n\n\n)*
- `query S_z`: /", · $$ · ";\n · ？” · }_ · >',\n · ”; · ';\n  *(init: astically · )': · })", · ))), · :]:\n)*
- `query R`: etwork · aho · LES · UTO · ktor · jah · unos · lite  *(init: lland · otas · actable · оч · odos)*
- `query R_z`: etwork · .Validate ·  Sara · aho · jah ·  Irene ·  REQ · xoops  *(init: lland · ollipop · _tensor · actable ·  Aws)*

**Top keys:**

- .⏎⏎That said, there are a few MAP migration⟪ tools⟫ that can
- A few black feathers landed on top of Ventus⟪,⟫ some sudden
-  that they are cryptocurrencies.⏎⏎1. What is a⟪ cryptocurrency⟫? And
- . The house was on fire!⏎Recalling her⟪ training⟫ from school
- up vote 2 down vote accepted⏎⏎Your best⟪ option⟫ would be
- ⏎⏎Why Indian Idol 4 is such a compelling⟪ show⟫⏎⏎Let
-  Lilies and orchids are prized by home garden⟪ers⟫ for their
-  time deciding what to do for her birthday. Our⟪ house⟫ is way

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  materials to sort it out. In the⟦ event⟧  →   sort it out. In the⟪ event⟫ that  (0.54, h6)
-  cryptography to secure and verify transactions, as⟦ well⟧  →   secure and verify transactions, as⟪ well⟫ as  (0.69, h7)
-  out, small wiggles from side⟦ to⟧  →  , arms out, small w⟪igg⟫les  (0.23, h6)
-  draft choice should slide off like water off⟦ a⟧  →   draft choice should slide off like⟪ water⟫ off  (0.46, h6)
-  drama. The interesting parts were few and⟦ far⟧  →   The interesting parts were few and⟪ far⟫ between  (0.76, h7)
-  I could be wrong, but I wouldn⟦'t⟧  →   secure of all options -- I⟪ could⟫ be  (0.09, h6)

#### L4 kv3 c71 (head h7) — work 0.018, rate 0.534 | cos(k, init)=0.47, cos(q, init)=0.34, cos(k, q)=+0.47

**Lens reads (trained; init in parentheses):**

- `key S`: __)\n\n\n · .sz ·  ^= · _estimators · -----------\n · _THREADS ·  })\n\n\n · Ans  *(init:  Tyson ·  Blockchain · ...">\n ·  Elon ·  Io)*
- `key S_z`: _THREADS ·  ^= · -----------\n · _pll · .Router · _estimators · .FLOAT · .sz  *(init:  Tyson ·  Elon · economic ·  Io ·  Geographic)*
- `key R`: -covered · lessly ·  when · -cover · – · .apache ·  covers ·  covering  *(init: -connected ·  Billion ·  billionaire ·  mano ·  hvor)*
- `key R_z`: -covered · .apache ·  when · STDOUT · – · -cover · -only · elenium  *(init: -connected ·  hvor ·  Billion ·  billionaire ·  hacker)*
- `query S`:  freaking ·  ppl ·  tallest ·  Idaho ·  Walmart ·  eat ·  Weight ·  hotter  *(init:  Walmart ·  bitcoin ·  cryptocurrency · Crypto ·  crypto)*
- `query S_z`:  eliminar ·  frameborder · .pic ·  Beet ·  menjadi ·  sudah ·  Attached ·  sangat  *(init:  Walmart ·  bitcoin ·  cryptocurrency · bitcoin ·  Nets)*
- `query R`: h · What · -covered ·  stump ·  stake ·  all ·  what ·  mort  *(init: tm · ial ·  sunk ·  billions · BP)*
- `query R_z`: What ·  stake · h ·  stump ·  all · -covered ·  aide ·  вс  *(init: BP ·  图 · _verification ·  sunk ·  Img)*

**Top keys:**

-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  level — men who could think and act independently.⟪ The⟫ totalitarian system
-  started building stores in St. Louis and Atlanta.⟪ The⟫ markets were
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  is a sure check for this kind of material.⟪ The⟫ higher the
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually
-  intelligence operations across the region and control natural resources.⟪ The⟫ US has
-  Skylanders: Swap Force and Call of Duty.⟪ The⟫ two are

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  assistants even at the lowest level — men⟦ who⟧  →   Earlier dictators needed highly qualified⟪ assistants⟫ even  (0.17, h7)
-  the ratio is to be 1 :⟦ ⟧  →   of milk and water is ⟪2⟫ :  (0.19, h6)
- her looking like someone was torturing him⟦ slowly⟧  →  her looking like someone was tort⟪uring⟫ him  (0.41, h7)
-  birch veneer is a cavity filled⟦ with⟧  →   birch veneer is a⟪ cavity⟫ filled  (0.52, h7)
-  But, when he saw someone he knew⟦ he⟧  →  . But, when he saw⟪ someone⟫ he  (0.23, h6)
-  from His perspective, you won't recognize⟦ what⟧  →   His perspective, you won't⟪ recognize⟫ what  (0.31, h7)

### L4 kv4

#### L4 kv4 c70 (head h8) — work 0.022, rate 0.528 | cos(k, init)=0.32, cos(q, init)=0.18, cos(k, q)=+0.59

**Lens reads (trained; init in parentheses):**

- `key S`: cosity ·  sagen · anken · OperationException ·  incontro · ataires · ерж ·  ^=  *(init: _the ·  Theo · :The · nThe · .The)*
- `key S_z`: cosity · .parametrize · ерж ·  sagen · endir ·  compareTo · /vnd · ataires  *(init: The ·  The · -the · _the · the)*
- `key R`:  when ·  what ·  just ·  even ·  either · ji ·  many ·  something  *(init: gra · ild · ember · AREST · ся)*
- `key R_z`:  when ·  what ·  just ·  even · ji ·  either ·  something ·  it  *(init: gra ·  MX · AREST · .T · ."))*
- `query S`:  continual ·  utter ·  versa ·  especial ·  arguably ·  unbearable ·  hate ·  overrun  *(init:  theory ·  Theory ·  technician ·  theor ·  theoretically)*
- `query S_z`:  versa ·  especial ·  undone ·  boon · 至 ·  whereas · (at · æk  *(init: _the · /the · -the ·  theory · the)*
- `query R`: -most · quate · 's · -going · stant · cribed · -side · ward  *(init: ting · ted · ical · orical · ological)*
- `query R_z`: -most · quate · cribed · -going ·  top · -side · -only · 's  *(init: orical · ological · ical · ted · ting)*

**Top keys:**

-  thanks to modern methods of communication, it is possible⟪ to⟫ mechanize
-  to work around Ethier's problems, and that⟪ could⟫ mean a
-  lot of people. So, it is probably best⟪ to⟫ see how
-  do that stuff back in the day, you could⟪ hardly⟫ do it
-  Net_IMAP library, which has some features missing⟪ in⟫ php stat
-  look at things from His perspective, you won't⟪ recognize⟫ what He
- .⏎The Biblical story of creation itself assigns secondary status⟪ to⟫ woman and
-  chart. The emotional response noticed in the chart can⟪ often⟫ mean in

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  modern methods of communication, it is possible⟦ to⟧  →   of communication, it is possible⟪ to⟫ mechan  (0.52, h8)
- uring him slowly - which might just have⟦ been⟧  →   slowly - which might just have⟪ been⟫ the  (0.97, h8)
-  Even using Chin-lung Hu would be⟦ better⟧  →   Chin-lung Hu would be⟪ better⟫ right  (0.95, h8)
-  and going with the above mentioned method is⟦ not⟧  →   with the above mentioned method is⟪ not⟫ practical  (0.97, h8)
- 't do that stuff back in the day⟦,⟧  →   that stuff back in the day⟪,⟫ you  (0.99, h8)
- ie Gignac), is as close⟦ as⟧  →  ignac), is as close⟪ as⟫ we  (0.96, h8)

#### L4 kv4 c50 (head h8) — work 0.018, rate 0.549 | cos(k, init)=-0.24, cos(q, init)=0.08, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`:  wakeup ·  Parkway ·  designation ·  hookup · authorization · abcdefghijklmnopqrstuvwxyz ·  badass ·  uprising  *(init: .M · (m · ,m · \tm · >M)*
- `key S_z`:  Parkway · .rating · ialized · abcdefghijklmnopqrstuvwxyz · ByUsername · ibox ·  simplement · uxe  *(init: .M · ,m · M · מ · m)*
- `key R`: 稿 ·  sinon · andbox · ayo · Rest · amaha · OperationException · ollah  *(init: ioned ·  Madness ·  \u200b\u200b · kur ·  M)*
- `key R_z`:  christian · ► · -cigarettes ·  Restoration ·  airstrikes · ollah · ReturnValue ·  Hamp  *(init:  M · kur · ioned ·  sure ·  Madness)*
- `query S`:  sizable ·  kinda ·  supposedly ·  hopefully ·  vaguely ·  basically ·  solely ·  meaningless  *(init: (m · \tm · -M · -m · >M)*
- `query S_z`:  sizable ·  vaguely ·  assorted ·  striving ·  likewise ·  supposedly ·  solely ·  vicinity  *(init: -M · -m · M · \tm · m)*
- `query R`:  neighborhood ·  upon ·  neighbourhood ·  fulfillment · .it ·  seeing ·  assured ·  aff  *(init: ufact ·  Madness · =M · ultip · .exports)*
- `query R_z`:  neighborhood ·  upon ·  seeing ·  fulfillment ·  assured ·  Ces ·  neighbourhood ·  aff  *(init: =M ·  Madness · /M · ultip · oney)*

**Top keys:**

-  forecasting? http://www.spiderfinancial.com/support⟪/documentation⟫/num
- dom: Animalia⏎Phylum: Arthrop⟪oda⟫⏎Class
-  — rational propaganda in favor of action that is conson⟪ant⟫ with the
-  shocked or stunned you? Probably you were under the⟪ influence⟫ of a
-  arms out, small wiggles from side to⟪ side⟫ to maintain
- ism: Reactions, Regulations and Compartmental⟪ization⟫⏎⏎Ac
-  or Alzheimer’s disease. Symptoms can include convuls⟪ions⟫, irrit
- ake, mayers, finger, stempni⟪ak⟫ and van

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  ally in the region, under the pretext⟦ of⟧  →   the region, under the pretext⟪ of⟫ humanitarian  (0.96, h8)
-  http://www.spiderfinancial.com/support⟦/documentation⟧  →  www.spiderfinancial.com/support⟪/documentation⟫/  (1.00, h8)
- -gravitas that has the added irrit⟦ant⟧  →  itas that has the added irrit⟪ant⟫ of  (0.99, h8)
-  walking, e.g. drivers, assembly⟦ line⟧  →   e.g. drivers, assembly⟪ line⟫ workers  (1.00, h8)
- , small wiggles from side to⟦ side⟧  →   wiggles from side to⟪ side⟫ to  (0.98, h8)
-  TO IT. LET is eviler than⟦ nicotine⟧  →  . LET is eviler than⟪ nicotine⟫ or  (1.00, h8)

#### L4 kv4 c26 (head h8) — work 0.015, rate 0.469 | cos(k, init)=0.52, cos(q, init)=0.65, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`:  armies ·  understandably ·  largely ·  lawyers ·  subtly ·  sadly ·  arsenal ·  rethink  *(init:  advance ·  compete ·  automate ·  reflecting ·  specialize)*
- `key S_z`:  ancora ·  memcpy ·  simplement ·  armies · %. · .codec · %， · lags  *(init:  compete ·  boasted · advance ·  complic ·  advance)*
- `key R`: ette · UTION · IAN · vos ·  eventual · tere · FIN ·  afterward  *(init:  Meanwhile · ture · etti · similar · elmet)*
- `key R_z`:  unfortunately ·  :-) ·  Marino ·  accordingly · .\n\n\n\n\n\n\n\n ·  would · FIN · ))  *(init:  Meanwhile ·  Nina · etti ·  However · similar)*
- `query S`:  sch ·  richest ·  wire ·  Mirror ·  brush ·  resin ·  resend ·  graphic  *(init: Add · Conf ·  Div ·  Conf · Community)*
- `query S_z`:  sch ·  Mirror ·  resend ·  wire ·  triang ·  rif ·  rek ·  richest  *(init: Add ·  Conf ·  CONF · -grand · Conf)*
- `query R`: ette · ha · etti · yb · ombie · Upon · elle · age  *(init: etti · ella · y · cast · EEDED)*
- `query R_z`: Upon ·  agrees ·  elong · Coord · ombie · ha ·  Ko · .true  *(init: etti · cast · ella · _assoc · Cast)*

**Top keys:**

-  TV works. It's what we're used to⟪."⏎⏎⟫The Mart
-  for unexpecting newbies to trample over⟪.⏎⟫     Zack
-  by wearing warmer, comfy clothes and getting outdoors more⟪.⏎⏎⟫Here are
-  as clear that he and Gabrielle have a connection⟪.⏎⏎⟫The difficulty
-  the sidelines. More groanworthy amusement. ⟪⏎⏎⟫Cut to
-  modifications, elimination of non-functional proteins etc⟪..⟫ Dist
-  his costs rose and his prices were forced to fall⟪.⟫ In order
-  that no one can change unless specific conditions are met⟪.⏎⏎⟫Blah

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  that he and Gabrielle have a connection⟦.⏎⏎⟧  →   and Gabrielle have a connection⟪.⏎⏎⟫The  (0.98, h8)
-  city who you have to get approvals from⟦.⏎⏎⟧  →   you have to get approvals from⟪.⏎⏎⟫Q  (0.92, h8)
-  and the companies direct costs would decrease significantly⟦.⏎⏎⟧  →   companies direct costs would decrease significantly⟪.⏎⏎⟫Overall  (0.80, h8)
-  two for young men with unisex names⟦.)⏎⏎⟧  →   young men with unisex names⟪.)⏎⏎⟫This  (0.97, h8)
-  however, can cause serious complexes in males⟦.⏎⏎⟧  →   can cause serious complexes in males⟪.⏎⏎⟫de  (0.91, h8)
-  the company jockeys for stability⟦.⏎⏎⟧  →   jockeys for stability⟪.⏎⏎⟫Being  (0.98, h8)

#### L4 kv4 c14 (head h8) — work 0.015, rate 0.464 | cos(k, init)=0.09, cos(q, init)=0.29, cos(k, q)=+0.58

**Lens reads (trained; init in parentheses):**

- `key S`: -groups · /B · Fl · -list ·  gr · \tB ·  lab · (B  *(init: 水 · _serv ·  fres · 675 ·  abs)*
- `key S_z`: Fl · -B · _B · \tdev · _FL · _st · _N · (B  *(init:  fres ·  fav · 水 ·  dó ·  abs)*
- `key R`: alyze ·  Cousins · `\\ · bed · archs ·  Centers ·  vs · ARS  *(init: others · Others · kaar ·  others · aire)*
- `key R_z`: 455 · `\\ ·  Cousins ·  Volt · 546 · phone ·  Cologne ·  Centers  *(init: Account ·  tab · others · ocratic ·  dismissal)*
- `query S`: ."),\n · Fl · '),\n\n · !).\n\n ·  })),\n · .'),\n · ]);\n\n · ');\n\n  *(init:  })\n\n\n · })\n\n\n · """\n\n\n · '))\n\n\n · __)\n\n\n)*
- `query S_z`: ."),\n · Fl · .”\n\n · .Fl · ')),\n · '),\n\n · ]);\n\n ·  })),\n  *(init: qx · """\n\n\n · ]\n\n\n · ZF · ',{')*
- `query R`: iele · UCH · ORIZ · my · ividad · cab · >alert · .enumer  *(init: atorium · /he · +S · “She · hof)*
- `query R_z`: _info · \tz · ORIZ ·  х · iele · >alert · ERGE · ividad  *(init:  recreate ·  HCI · +y ·  Wah · _wf)*

**Top keys:**

-  forecasting methods to predict(say daily data-whether⟪ S⟫&P is
- DI Calculator Disclaimer⏎⏎The values provided by the Daily⟪ Int⟫ake Calcul
- )⏎Jump to: navigation, search⏎Luna⟪ Mo⟫th⏎
-  make it all right.⏎⏎Shake some Action –⟪ Fl⟫amin’
-  Oct / Nov 2009⏎⏎Pin It⏎⏎⟪FR⟫FI 
-  LLC is pleased to announce the launch of their ⟪Ind⟫iegogo
-  to define and explain each disorder.)⏎⏎The term "⟪sch⟫izophrenia
-  ⏎      time. The mentioning of the command sends⟪ sh⟫ivers down

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ):520. doi:10.320⟦1⟧  →  . doi:10.320⟪1⟫/e  (1.00, h8)
-  without any data loss.⏎⏎share¦im⟦prove⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (1.00, h8)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  , TX -- (SBW⟪IRE⟫)  (1.00, h8)
-  materials to sort it out. In the⟦ event⟧  →   sort it out. In the⟪ event⟫ that  (0.99, h8)
- ⏎⏎12,202pages on⏎this⟦ wiki⟧  →  ,202pages on⏎this⟪ wiki⟫⏎  (1.00, h8)
-  balance me out?⏎no reactions⏎⏎comments⟦ (⟧  →   out?⏎no reactions⏎⏎comments⟪ (⟫7  (1.00, h8)

### L4 kv5

#### L4 kv5 c99 (head h10) — work 0.022, rate 0.487 | cos(k, init)=0.49, cos(q, init)=0.39, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  })\n\n\n · )'],\n · "}\n\n ·  ^= · "}),\n · ')])\n · …\n\n\n · __)\n\n\n  *(init: tbody · The ·  The · ")},\n · >The)*
- `key S_z`: .parametrize ·  ^= · ANTE · -----------\n · .\n · _pll · .nextToken · ерж  *(init:  The · The ·  the · tbody · >The)*
- `key R`: .)\n\n · ressing ·  pity · lessly ·  ourselves ·  myself ·  when ·  half  *(init: oretical · ideos · isses ·  newIndex · [:])*
- `key R_z`: .)\n\n ·  when · ressing ·  pity ·  it ·  half · .) · prisingly  *(init:  newIndex · _np · oretical · prisingly · [:])*
- `query S`:  kinda ·  drastically ·  freaking ·  weird ·  thankfully ·  murky ·  bleak ·  brilliant  *(init:  soon ·  temporarily ·  scary ·  vastly ·  keen)*
- `query S_z`:  freaking ·  kinda ·  blurry ·  stagnant ·  fucking ·  drastically ·  ripple ·  feas  *(init:  temporarily ·  pals ·  blindly ·  shed ·  blind)*
- `query R`: -only ·  alone ·  business ·  entirely · ability ·  worth · avo · Continue  *(init:  it ·  home ·  that ·  which ·  naturally)*
- `query R_z`: -only ·  alone ·  Maui ·  entirely ·  business ·  purely · ologists ·  solely  *(init:  it ·  that ·  the ·  which ·  home)*

**Top keys:**

-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  level — men who could think and act independently.⟪ The⟫ totalitarian system
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  in Atlanta and only two in St. Louis.⟪ The⟫ different counties
-  your link it does not sound applicable at all.⟪ The⟫ market cares
- , it is unlikely you would die from it.⟪ The⟫ general consensus
-  risk from the calamitous effects of climate change.⟪ The⟫ new study
-  intelligence operations across the region and control natural resources.⟪ The⟫ US has

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ) or even first base.⏎⏎That being⟦ said⟧  →   even first base.⏎⏎That being⟪ said⟫,  (0.66, h10)
-  secure of all options -- I could be⟦ wrong⟧  →   a third party application, I⟪ think⟫ it  (0.94, h11)
- , price point for kids is important as⟦ is⟧  →   point for kids is important as⟪ is⟫ being  (0.83, h10)
-  of faux-gravitas that has the⟦ added⟧  →  -gravitas that has the⟪ added⟫ irrit  (0.53, h10)
-  I read NOTHING... I don't know⟦ how⟧  →   NOTHING... I don't know⟪ how⟫ I  (0.67, h10)
-  was torturing him slowly - which might⟦ just⟧  →  uring him slowly - which might⟪ just⟫ have  (0.56, h10)

#### L4 kv5 c67 (head h11) — work 0.016, rate 0.448 | cos(k, init)=0.66, cos(q, init)=0.76, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`:  buildings ·  campus ·  rooms ·  apartment ·  hospital ·  apartments ·  room ·  restaurant  *(init:  rooms ·  town · -room ·  palace ·  campus)*
- `key S_z`:  rooms ·  apartment ·  Rooms ·  apartments ·  indoor ·  bunker ·  campus ·  cellar  *(init: unker ·  rooms · -room ·  courthouse ·  palace)*
- `key R`:  site · rooms ·  Located ·  bricks ·  area ·  located · -site ·  basement  *(init:  Located ·  located ·  visitors ·  location ·  Visitors)*
- `key R_z`:  bricks ·  located ·  basement ·  tenants ·  site ·  Located ·  facilities ·  amenities  *(init:  located ·  visitors ·  Located ·  location ·  bricks)*
- `query S`:  buildings ·  architectural ·  Buildings ·  building ·  campus ·  renovations ·  architecture ·  landlords  *(init:  landlords ·  toasted ·  renovations ·  pied ·  downtown)*
- `query S_z`:  buildings ·  HVAC · /place ·  Buildings ·  renovations ·  landlord ·  architectural ·  landlords  *(init:  pied ·  toasted ·  landlords ·  renovations · town)*
- `query R`:  buildings ·  sites ·  vacancy ·  tenants ·  renovated · upal ·  vacancies ·  site  *(init:  buildings ·  renovated ·  mansion ·  Buildings ·  Rooms)*
- `query R_z`:  buildings ·  tenants ·  renovated ·  vacancy ·  vacancies ·  renovation ·  residential ·  amenities  *(init:  buildings ·  renovated ·  amenities ·  mansion ·  renovation)*

**Top keys:**

- ian’ contractors. The Palanquero air⟪ base⟫ will support
-  act on their feelings. Both live at a residential⟪ center⟫ run by
-  smoke spreading in the place of clean air. The⟪ house⟫ was on
-  year letting them take the dirt while roaming inside my⟪ flat⟫. As
- , San Francisco or Seattle, try building [a⟪ store⟫] and
-  Mexico was the ideal location for Guillermo’s Furniture⟪ Store⟫ to thrive
-  and I ride a monorail heading to the⟪ headquarters⟫.⏎⏎At
- ?⏎⏎I am sitting in South Africa. Our Head⟪ office⟫ is in

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  feelings. Both live at a residential center⟦ run⟧  →  . Both live at a residential⟪ center⟫ run  (0.61, h11)
- . The Puerto Salgar air base will⟦ be⟧  →  . The Puerto Salgar air⟪ base⟫ will  (0.38, h11)
-  and let herself fall down on the garage⟦’s⟧  →   was a window just above a⟪ garage⟫ the  (0.53, h11)
-  woman screaming in terror at the house next⟦ door⟧  →   woman screaming in terror at the⟪ house⟫ next  (0.45, h11)
- . With permitting and approvals, [new⟦ sites⟧  →   Seattle, try building [a⟪ store⟫]  (0.36, h11)
-  standing work e.g. waiter, house⟦keeping⟧  →   work e.g. waiter,⟪ house⟫keeping  (0.38, h11)

#### L4 kv5 c108 (head h11) — work 0.016, rate 0.492 | cos(k, init)=0.27, cos(q, init)=0.12, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`:  kinds ·  guys ·  SMALL ·  ostensibly ·  seeks ·  supposedly ·  scientific ·  specifically  *(init:  ceremony ·  Ceremony ·  demonstration ·  ceremonial ·  Episcopal)*
- `key S_z`: \tto ·  serving · MER ·  serve ·  toward ·  Purpose ·  onto · plain  *(init:  ceremony ·  Ceremony · eworthy · istle ·  ceremonial)*
- `key R`: atrice · iens · zech · iland ·  volta · apolis · ntag · alth  *(init:  procedure · winter ·  Procedures ·  Procedure · unda)*
- `key R_z`: atrice ·  notify ·  eSports · zend ·  pcs ·  dbs · ationToken · textfield  *(init: winter ·  procedure ·  winter ·  Procedures · WARD)*
- `query S`: '))\n\n\n · !).\n\n · ?\n\n\n\n\n\n · ()")\n · ."\n\n\n · .")\r\n · /\n\n\n · %"),\n  *(init:  Historic · _declaration ·  tradition · 948 · owy)*
- `query S_z`: ()")\n · :'+ · WindowSize · .prefix · ='. · ."\n\n\n · !).\n\n · :")\n  *(init: _declaration ·  Historic · owy ·  ceremonies ·  decorations)*
- `query R`: ymb · (private · ysize ·  sizing · (profile · race · ivals · .profile  *(init: geb ·  kits · uyo ·  item · egov)*
- `query R_z`: (profile · .profile ·  clo · (private · profile · ITAL ·  sizing · ymb  *(init: geb ·  committees ·  kits · committee · .sum)*

**Top keys:**

- I'm not sure what you mean by 'PHP⟪ Email⟫ Migration',
-  of ⏎      time. The mentioning of the command⟪ sends⟫ shivers
-  HADOOP-1269⏎⏎DFS Scalability⟪:⟫ namen
- A few black feathers landed on top of Ventus⟪,⟫ some sudden
-  we seen those things on the Internet. Banners⟪,⟫ pop-ups
-  moth)⏎Jump to: navigation, search⏎L⟪una⟫ Moth
- ⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald Sterling⟪,⟫ Free Speech
- ivary Stones⏎⏎Salivary stones are present⟪ in⟫ about 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  materials to sort it out. In the⟦ event⟧  →   sort it out. In the⟪ event⟫ that  (0.94, h10)
-  choice should slide off like water off a⟦ duck⟧  →   slide off like water off a⟪ duck⟫'s  (0.92, h11)
- , “it expects what never was and⟦ never⟧  →  it expects what never was and⟪ never⟫ will  (0.79, h10)
- Status : Available For Download⏎Last checked⟦ :⟧  →   Available For Download⏎Last checked⟪ :⟫   (0.72, h10)
- , giving the film its authenticity, also⟦ its⟧  →   the film its authenticity, also⟪ its⟫ imper  (0.60, h10)
-  from Saskatchewan eastward through central Quebec to⟦ Nova⟧  →   States to northern Mexico and from⟪ Saskatchewan⟫ east  (0.46, h11)

#### L4 kv5 c105 (head h11) — work 0.014, rate 0.448 | cos(k, init)=0.63, cos(q, init)=0.75, cos(k, q)=+0.32

**Lens reads (trained; init in parentheses):**

- `key S`:  crisis ·  irritating ·  annoying ·  toxic ·  nuisance ·  troubles ·  risks ·  vulnerability  *(init:  difficulties ·  problems ·  hardships ·  troubles ·  Challenges)*
- `key S_z`: ValidationError · ArgumentException ·  Toxic · -errors ·  toxic ·  errorMsg ·  nuisance · ErrorException  *(init:  difficulties ·  troubles ·  problems ·  hardships ·  woes)*
- `key R`:  affecting ·  severity ·  causing ·  caused ·  exacerbated ·  Prevention ·  severe · -ca  *(init:  plag · -ca ·  severity ·  exacerbated ·  conditions)*
- `key R_z`:  affecting ·  exacerbated ·  caused ·  causing ·  forcing ·  Prevention ·  prevention · -ca  *(init:  exacerbated ·  plag · -ca ·  conditions ·  afflict)*
- `query S`:  severe ·  harmless ·  worst ·  severity ·  exacerbated ·  dangerous ·  worsening ·  fears  *(init:  worsening ·  Relief · ething ·  worst ·  relief)*
- `query S_z`: acerb ·  severe · Severity ·  harmless · .Warning · ivors ·  severity ·  worsening  *(init: ething · acerb ·  worsening ·  Relief ·  symptom)*
- `query R`:  severity ·  symptoms ·  Severity · Severity ·  aggrav ·  afflict ·  victims · severity  *(init:  symptoms ·  afflict ·  problems ·  disease ·  pain)*
- `query R_z`:  symptoms ·  severity ·  aggrav ·  Severity ·  distress ·  torment ·  afflict · severity  *(init:  symptoms ·  problems ·  afflict ·  distress ·  trauma)*

**Top keys:**

- As 2018 draws to a close, cybersecurity⟪ breaches⟫ continued unab
- .⏎⏎The Gandhi I knew would have said that sexually⟪ assaulted⟫ females should
- –without an authoritative, trained presence to confront law⟪lessness⟫–we
-  of the very companies, who were responsible for his⟪ troubles⟫.⏎⏎The
-  of UNASUR to discuss their response to this⟪ threat⟫ to their
-  20 minutes respectively. However, there is a⟪ leakage⟫ at the
-  boost its value and take steps to minimize your tax⟪ liability⟫ before a
-  crimes or to testify against suspects, wishing to avoid⟪ problems⟫ or a

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  evils that ⏎      lurk inside will⟦ be⟧  →   be ammended so the⟪ evils⟫ that  (0.49, h11)
-  believing that by so doing regional tensions would⟦ be⟧  →   believing that by so doing regional⟪ tensions⟫ would  (0.91, h11)
-  the rooftop is exceptionally proposed if the harm⟦ is⟧  →   rooftop is exceptionally proposed if the⟪ harm⟫ is  (0.62, h11)
-  problem and reviewing the factors that contribute to⟦ it⟧  →  ists⏎⏎This guide addresses tourist⟪ crime⟫,  (0.44, h11)
-  and sialograms. If the infection⟦ is⟧  →   directed to halting any acute⟪ infection⟫ by  (0.35, h11)
- UR to discuss their response to this threat⟦ to⟧  →   discuss their response to this threat⟪ to⟫ their  (0.59, h10)

### L4 kv6

#### L4 kv6 c122 (head h13) — work 0.024, rate 0.441 | cos(k, init)=0.47, cos(q, init)=0.70, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`: ") · ”). · .” · ”。 · ]." · vo ·  document · `).  *(init: Probably · 手 ·  probably ·  multim ·  ToDo)*
- `key S_z`: .” · ") · ." · ”). · ”. · `). · vo · ]."  *(init: 手 ·  multim · .tags · "/></ · Probably)*
- `key R`:  —\n\n · =com · oa · sat · xon ·  however ·  catch · catch  *(init: ity ·  However · cale ·  however · icity)*
- `key R_z`: =com ·  obviously ·  entend · Mari ·  Essentially ·  catch ·  although ·  however  *(init:  However · However ·  hs ·  however ·  Although)*
- `query S`:  weird ·  ();\n ·  .... ·  guys ·  kinda ·  nevertheless ·  anymore ·  Therefore  *(init:  summarize ·  workflow ·  summarizes · "};\n\n ·  civilization)*
- `query S_z`: >";\n ·  ();\n ·  .... · ();\n · >"; · ();\n\n ·  …. ·  ";\n  *(init:  summarize ·  summarizes ·  generalize ·  reviewed · thesize)*
- `query R`:  Also ·  also ·  agrees ·  "** · :\n\n · also ·  okay · Also  *(init:  paper ·  Paper · Paper · paper · -paper)*
- `query R_z`:  agrees ·  Also ·  okay ·  pardon ·  agree ·  Okay · Also ·  also  *(init:  paper ·  Paper · Paper · paper · -,)*

**Top keys:**

-  point source is high enough to warrant epidemiologic investigation⟪.⟫ Second,
-  making it difficult to identify and protect from potential threats⟪.⟫ From some
- 12018, as the scientists wrote in the study⟪.⏎⏎⟫Equipped
-  of being wrong, since hockey is played on ice⟪.⏎⟫  
-  flexibility in the knowledge that tomorrow may be entirely different⟪.⟫ One such
-  find as the main source of our country’s food⟪.⟫ The norm
-  valuation or determine whether a buyer’s offer is reasonable⟪.⏎⏎⟫The process
-  that Leaf Logo encrusted across his sternum⟪.⟫ The microscopic

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  is very important, especially for large families⟦."⟧  →   important, especially for large families⟪."⟫ Family  (0.19, h13)
-  put it right in front of the users⟦."⏎⏎⟧  →   believe I know what people want⟪."⏎⏎⟫War  (0.40, h13)
-  does not necessarily assure you the correct prediction⟦.⏎⏎⟧  →   you to be for someone else⟪.⏎⏎⟫To  (0.41, h13)
-  practical arrangements in both military and civilian fields⟦.⟧  →   regional tensions would be significantly reduced⟪.⟫ After  (0.22, h12)
-  position as a leader in the furniture market⟦.⟧  →   companies direct costs would decrease significantly⟪.⏎⏎⟫Overall  (0.21, h13)
-  tries to introduce changes to global searches online⟦.⏎⏎⟧  →   Bitcoin and Ethereum the most recognized⟪.⏎⏎⟫Meanwhile  (0.26, h13)

#### L4 kv6 c95 (head h12) — work 0.022, rate 0.476 | cos(k, init)=0.31, cos(q, init)=0.43, cos(k, q)=+0.61

**Lens reads (trained; init in parentheses):**

- `key S`: Gram · gc · Train ·  Gy ·  UserProfile · Socket ·  Harmony · Farm  *(init:  Jonathan · Joseph ·  Joseph · Jonathan ·  mentor)*
- `key S_z`: Gram ·  Hund · _GC · unicorn ·  Gram · hua · CFG · ',\r\n  *(init:  Jonathan · Joseph · loy ·  Joseph · Jonathan)*
- `key R`: -like · ite · -style · om · ish · uit · Id · id  *(init: boro ·  himself · -su ·  amid · Corp)*
- `key R_z`: -like · om · ite · Pr · Id · -style · uit · ,  *(init:  amid · boro · [k · -su · -derived)*
- `query S`:  sparkle ·  kinda ·  badass ·  gadget ·  infant ·  teach ·  pioneer ·  nowadays  *(init:  Jonathan · azu ·  meticulously ·  Rahman · izzo)*
- `query S_z`:  Buddhist ·  gadget ·  sparkle ·  Gibson ·  badass ·  teach ·  attain ·  photons  *(init: azu ·  Jonathan · oux ·  Townsend · Junior)*
- `query R`: -like · iki · -type · urt · emic · he · \\\n · ament  *(init: boro · es · ville ·  himself · omo)*
- `query R_z`: -like · -type · / · /S · \\\n · /C · 2 · iki  *(init: boro ·  bpy · -K · -Pacific · ville)*

**Top keys:**

- harma⏎Samsara · Rebirth · Sh⟪un⟫yata
-  Moth⏎Male Luna Moth, Megan McC⟪arty⟫141.jpg
-  Prescription for Haiti⏎⏎By Peter J. W⟪ampler⟫, PhD
-  128 products including fruit, pork, and steel⟪ pipes⟫.Washington
- - taurants have a reading program and a Meat⟪head⟫ of the
- , it concluded a secret deal with Colombian President Uri⟪be⟫, allowing
-  hard to resist⏎⏎Gabrielle Marion-Riv⟪ard⟫ and Alexandre
- . 59603, please head towards Departure⟪ Ward⟫ 6

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  below.⏎⏎  • Soya Isofl⟦av⟧  →  Soya Isofl⟪av⟫ones  (0.68, h12)
-  and building another major airport in Cap Hait⟦ian⟧  →  au Prince to Cap Hait⟪ian⟫ and  (0.65, h12)
-  like the Pisco Sour and Whisky⟦ Sour⟧  →  ocktails like the Pisco⟪ Sour⟫ and  (0.48, h12)
-  Aspirin Research trials suggest that aspir⟦in⟧  →   painkillers. Aspir⟪in⟫ Research  (0.71, h12)
- 't pick just one. Anything by Kas⟦ie⟧  →  -girl point of view, Kas⟪ie⟫ West  (0.80, h12)
- ment with Egyptian President Gamal Abdel N⟦asser⟧  →   Egyptian President Gamal Abdel N⟪asser⟫'s  (0.58, h12)

#### L4 kv6 c12 (head h13) — work 0.018, rate 0.447 | cos(k, init)=0.66, cos(q, init)=0.69, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`: \tand · —and · \tthe · \tor · ,and ·  -, · -and · —the  *(init: ,and · \tand · —and · -and · !--)*
- `key S_z`:  and · \tand · 和 · -and · ,and · \tor ·  和 · :&  *(init:  and · ,and · \tand · -and · !--)*
- `key R`: ça · /or · ipt · phan · amba ·  consequently ·  squeez · SetName  *(init:  afterward ·  \u200b\u200b ·  afterwards · ists ·  consequently)*
- `key R_z`:  squeez ·  those · ipt · ça ·  consequently ·  "__ · мож ·  forget  *(init:  afterward · geom ·  consequently ·  nobody ·  afterwards)*
- `query S`:  albeit ·  thereby ·  perhaps ·  particularly ·  probably ·  ultimately ·  hum ·  brother  *(init:  relating ·  importantly ·  although ·  albeit ·  brothers)*
- `query S_z`:  albeit ·  thereby · _blk ·  importantly ·  and ·  Clarke ·  relative ·  particularly  *(init:  or ·  importantly ·  whilst ·  albeit · rand)*
- `query R`: /or ·  thus ·  then ·  ultimately ·  perhaps ·  various ·  ultimate ·  others  *(init:  then · /or ·  others ·  thus ·  other)*
- `query R_z`: /or ·  ultimately ·  perhaps ·  thus ·  ultimate ·  various ·  arguably ·  then  *(init:  then · /or ·  others ·  maybe ·  other)*

**Top keys:**

-  rare that one week brings so much financial news,⟪ and⟫ rather than
-  kapab”, Haitians can solve their problems,⟪ and⟫ the people
-  house is way too small to do anything here,⟪ and⟫ I couldn
- It usually occurs on both sides of your head,⟪ and⟫ often spreads
-  thinking takes place. It has four lobes,⟪ and⟫ two hem
-  so well because it’s feisty, quick,⟪ and⟫ fun to
-  talk about the passive generation of income through cryptocurrencies,⟪ and⟫ all you
- .⏎⏎I finish breakfast, wear my school uniform,⟪ and⟫ go to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  attacks usually cause a one-sided headache,⟦ and⟧  →   headache is usually less severe,⟪ and⟫ is  (0.25, h12)
-  Call of Duty is a perennial beast,⟦ and⟧  →   fell out of social games,⟪ and⟫ EA  (0.31, h12)
-  is a pretty good defensive first baseman,⟦ and⟧  →   of position at second base,⟪ and⟫ is  (0.35, h12)
-  has a direct impact on all sectors,⟦ and⟧  →   type of decentralized search engine,⟪ and⟫ it  (0.34, h12)
-  clean my house pre and post party,⟦ and⟧  →   small to do anything here,⟪ and⟫ I  (0.24, h12)
-  Haiti rise from the hearts, minds,⟦ and⟧  →   from the hearts, minds,⟪ and⟫ hands  (0.36, h12)

#### L4 kv6 c62 (head h12) — work 0.018, rate 0.419 | cos(k, init)=0.23, cos(q, init)=-0.33, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`:  the · -the · \tthe · THE ·  THE · /the · -The · _the  *(init:  real ·  stuff ·  protects ·  addict ·  purely)*
- `key S_z`:  pela ·  oleh · -the · (entities · /the · -The ·  their · _the  *(init:  real ·  probl ·  mount · ´s ·  somewhat)*
- `key R`:  way ·  slightest · ynthesis · Aligned ·  upcoming · yme · kdir · .future  *(init: atas · \n \n ·  &# · etting ·  Fé)*
- `key R_z`:  way · kdir · EventListener · Aligned ·  surrounding ·  Belmont · .future ·  upcoming  *(init: flux ·  du ·  \t\t ·  Fé ·  Jesus)*
- `query S`:  highly ·  prevailing ·  largely ·  keen ·  portray ·  extremely ·  thereby ·  pristine  *(init: 342 · ру · у · ool · _serv)*
- `query S_z`:  prevailing ·  portray ·  most ·  utmost ·  glaring ·  thereby · -like ·  highly  *(init: ool · albums · (. · 342 · у)*
- `query R`: \n · fully ·  ears ·  town ·  grass ·  nature ·   \n · \n\n  *(init: Alchemy · atas · inux · ettes · iability)*
- `query R_z`: \n ·  grass ·  ears ·  town ·   \n ·         \n ·    \n · -o  *(init: Alchemy · SetUp ·  Barth · iability · iership)*

**Top keys:**

- ', as I don't see how PHP fits into⟪ the⟫ equation.⏎⏎
-  See map.⏎⏎Life cycle[edit]⏎⏎Based on⟪ the⟫ climate in
-  and open data, which brought value and purpose to⟪ the⟫ data—
-  have not come across a song that IS tied to⟪ the⟫ series and
-  Entrepreneurs. Trevoy's inspiration comes from⟪ the⟫ importance of
- ?⏎⏎⏎Q: You sound optimistic and pessimistic at⟪ the⟫ same time
-  power and water infrastructure projects I propose smaller projects on⟪ the⟫ village and
-  to John, who enthusiastically launched into a conversation about⟪ the⟫ harsh winter

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  shi, and in the case of⟦ the⟧  →  atha. In the case of⟪ the⟫ Tibetan  (0.50, h12)
-  physiology to the gland. Direct treatment of⟦ the⟧  →  .⏎⏎Definitive treatment of⟪ the⟫ stones  (0.23, h12)
-  approximately nine to eleven weeks later. In⟦ the⟧  →   June to early July. In⟪ the⟫ northeastern  (0.52, h12)
-  characters, and there's just enough in⟦ the⟧  →   didn't need to be in⟪ the⟫ book  (0.23, h12)
- 1000⏎up to 92%⏎⟦Minimum⟧  →  ⟪Gain⟫ up  (0.67, h13)
-  care, but no warranty, express or⟦ implied⟧  →  ⟪Learn⟫ About  (0.67, h13)

### L4 kv7

#### L4 kv7 c118 (head h15) — work 0.021, rate 0.471 | cos(k, init)=0.00, cos(q, init)=0.24, cos(k, q)=+0.60

**Lens reads (trained; init in parentheses):**

- `key S`:  largely ·  understandably ·  mainly ·  primarily ·  guys ·  desperately ·  kinds ·  almost  *(init:  )),\n · ")},\n · %"),\n · ))),\n · )'],\n)*
- `key S_z`:  lugar ·  tutti ·  straight ·  largely ·  desperately ·  understandably ·  almost ·  retour  *(init: <th · <td · exter ·  د ·  )),\n)*
- `key R`: ensa · iddleware ·  forwards · oute · pike · yat · \n \n · atrice  *(init: .Sm · 载 · ailing · elter · \xa0\xa0\xa0\xa0)*
- `key R_z`:  forwards · .alignment · ensa ·  clarified ·  Syracuse · _nm · Accessor · atatype  *(init:  Lopez · .core · .Sm · elter ·  Stations)*
- `query S`: ='# · ))? · 946 · )\\ · xfa · .")\r\n ·  ")) · """\r\n\r\n  *(init: 894 · ":{\n · ูล · ')],\n · "):\r\n)*
- `query S_z`: ='# · ))? · )\\ · /{}/ · /forms · xfa · _vect · ','#  *(init: 894 · ":{\n · xDB · _TRI · Warnings)*
- `query R`: acie · enburg · cil ·  thaw · \']", · ensa · iez ·  Nagar  *(init:  &\n · elson ·  dint ·  \\\\\n · .xx)*
- `query R_z`: acie ·  Nagar · .mongo · (PyObject · probante · enderror · .spacing · .pref  *(init:  \\\\\n · .xx · elson ·  &\n · $\n)*

**Top keys:**

-  exhausted and you donor have the means to have it⟪ fixed⟫ or renovated
-  I don't ovulate till after day 20⟪.⏎⏎⟫Any advice
- ivary Stones⏎⏎Salivary stones are present⟪ in⟫ about 
- 3 timeframes to roughly gauge bias of market now⟪.⟫ Similarly,
-  to ever learn about it, it would be chaos⟪.⏎⟫      However
- )⏎⏎New research is quantifying the rate at which⟪ intense⟫ summer heat
-  i would like to know is..........can i⟪ connect⟫ to another
- 2011⏎⏎Black Hole⏎⏎A black hole is⟪ a⟫ region of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  in MLB in UZR and UZR⟦/⟧  →   in UZR and UZR⟪/⟫150  (0.94, h15)
-  should slide off like water off a duck⟦'s⟧  →   should slide off like water off⟪ a⟫ duck  (0.57, h14)
-  materials to sort it out. In the⟦ event⟧  →   sort it out. In the⟪ event⟫ that  (0.65, h14)
-  Answers 9⏎⏎up vote 2⟦ down⟧  →  9⏎⏎up vote 2⟪ down⟫ vote  (0.23, h15)
-  without any data loss.⏎⏎share¦im⟦prove⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (0.41, h14)
- ? Would soy balance me out?⏎no⟦ reactions⟧  →  ⟪S⟫oya  (0.64, h14)

#### L4 kv7 c40 (head h14) — work 0.021, rate 0.457 | cos(k, init)=0.56, cos(q, init)=0.73, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`: .\r\n\r\n · /'. · `.\n\n · ")\r\n\r\n · '\r\n\r\n · ]]\n\n · }\r\n\r\n · ").\n\n  *(init: .\r\n\r\n ·  */\n\n · "\n\n\n · ']\r\n\r\n · "};\n\n)*
- `key S_z`: /'. · .\r\n\r\n · .")]\n · /")\n · .\n\n · `.\n\n · 。\n\n · ?\n\n  *(init:  */\n\n · `;\n · .\r\n\r\n · ",\n\n · >';\n\n)*
- `key R`: ++. · /.\n\n · ». · .\n\n ·  "". · 。\n\n · %.\n\n · .".  *(init:  :\n\n · ():\n\n · odox · ":\n\n · dea)*
- `key R_z`: /.\n\n · 。\n\n · ++. · %.\n\n · .\n\n · 。 · %. ·  "".  *(init: -----------\n\n · ():\n\n ·  :\n\n · -----\n\n · (dataset)*
- `query S`: %). · ]))) · !!!!! · \t\t\n\t\t\n · __)) · >(). ·  """. · .".  *(init: */\n\n · });\n\n · }`\n · `;\n\n · '));\n\n)*
- `query S_z`: %). · >(). · %. · """. · 。” ·  """. ·  {}'. · ])))  *(init: }`\n · `;\n ·  -->\n · `;\n\n · """.)*
- `query R`: \xa0 · \xa0\xa0 · ueil ·  commissioned · UCT · ubo ·  Umb · \xa0\xa0\xa0  *(init: \xa0 · ueil · uits · UCT ·  Stat)*
- `query R_z`:  Karl ·  Umb ·  The ·  commissioned ·  SMTP ·  Kom · .stat ·  resigned  *(init:  Cous · ueil ·  Which ·  ACK ·  Stat)*

**Top keys:**

-  all our appliances are designed to run on AC too⟪.⏎⏎⟫I realized
- true to his Jain philosophy of inwardly directed violence⟪).⏎⏎⟫Unfortunately,
-  deal with the poor should always be through private charity⟪.⏎⏎⟫However,
-  Huxley discusses the role and use of propaganda⟪.⟫ Specifically how
- heimer-Volkoff limit following a supernova explosion⟪.⏎⏎⟫More than
-  into my view is a woman crying tears of blood⟪.⏎⏎⟫「 Why
-  point source is high enough to warrant epidemiologic investigation⟪.⟫ Second,
-  the etymology of śamatha and shiney⟪:⏎⏎⟫The Tibetan

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  been tampered with and money is missing⟦.⟧  →   door. You call the police⟪.⏎⏎⟫You  (0.11, h14)
-  nation’s headquarters were located from Guillermo⟦.⟧  →   sell similar products at lower prices⟪.⏎⏎⟫In  (0.57, h14)
- , a position he has no business playing⟦.⟧  →  , whose range continues to decline⟪.⏎⏎⟫R  (0.44, h14)
- ed earnings or cash flow and past results⟦.⟧  →   fair market value of the business⟪.⏎⏎⟫E  (0.21, h14)
-  is going to happen with astrology transits⟦.⟧  →   greater disruptive the Uranus transit⟪.⏎⏎⟫Some  (0.13, h14)
-  well and not create false expectations through it⟦.⟧  →   strong and receptive to your content⟪.⏎⏎⟫As  (0.15, h14)

#### L4 kv7 c116 (head h14) — work 0.018, rate 0.430 | cos(k, init)=0.70, cos(q, init)=0.78, cos(k, q)=+0.47

**Lens reads (trained; init in parentheses):**

- `key S`:  ).\n\n · })\n\n · ]\n\n\n\n · ").\n\n ·  :)\n\n · ."\n\n\n\n · }\n\n\n\n · )\n\n\n\n\n  *(init:  }\n\n\n\n · \t\n\t\n · }}\n\n · "\n\n\n\n · ]\n\n\n\n)*
- `key S_z`: }}\n\n · ..."\n\n · !!!!\n\n ·  ).\n\n ·  })\n\n · });\n\n · …”\n\n · ///\n\n  *(init: \t\n\t\n · }}\n\n ·  ”\n\n ·  \n\n\n\n · \u200b\n\n)*
- `key R`: **\n\n · :** · **\n · **: · _: · ++\n\n · *: ·  \xa0 \xa0 \xa0 \xa0  *(init: **\n\n · ]\n\n · **\n · astr · ”\n\n)*
- `key R_z`: :** · **\n\n · **\n · **: · ++\n\n · .DataSource · _: ·  maxSize  *(init: **\n\n · ]\n\n · **\n · )\n\n · astr)*
- `query S`:  🙂\n\n · .]\n\n ·  :)\n\n · ~\n\n ·  😉\n\n · ,.\n\n · ").\n\n · 。\n  *(init: /.\n\n ·  []\r\n\r\n ·  {}\n\n\n ·  []\n\n ·  []\n\n\n)*
- `query S_z`: 。\n · 。\n\n · ,.\n\n · %).\n\n · /.\n\n · ♪\n\n · %.\n\n · )!\n  *(init:  []\n\n ·  []\r\n\r\n · /.\n\n ·  [];\n\n ·  []\n\n\n)*
- `query R`: :** · ?: · :* · : · :? · **: · *: · :\n\n  *(init: :** · : · :* · ]: · :?)*
- `query R_z`: :** · :* · :? · **: · : · ?: ·  These · ]:  *(init: :** · : · :* · ]: · :?)*

**Top keys:**

-  center of our Milky Way.⏎⏎Stellar black holes⟪⏎⏎⟫In theory
-  and from other flowers.⏎⏎    Family and Genus⟪⏎⏎⟫    Orch
-  response to this threat to their security.⏎⏎Military changes⟪⏎⏎⟫The new
-  gradually progresses toward dementia and paralysis.⏎⏎Pellagra⟪:⟫ A disease
-  from school!⏎⏎Gettin ready for the big party⟪!⏎⏎⟫We started
-  tons of space inside the desktop.⏎⏎IKEA hunting⟪⏎⏎⟫I went
-  deviation of his philosophy.⏎⏎⏎anilkurup said⟪...⏎⏎⟫The allegation
-  for the materials that you need.⏎⏎House Renovation⟪⏎⏎⟫Never go

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  day. Not all caffeinated of course⟦.⏎⏎⟧  →  Tea, and more tea⟪.⏎⟫All  (0.55, h15)
-  Values for Australia and New Zealand.⏎⏎Step⟦ ⟧  →   daily intake.⏎⏎Step 1⟪:⟫   (0.43, h15)
-  and all the things she got to do⟦!⏎⏎⟧  →  tin ready for the big party⟪!⏎⏎⟫We  (0.44, h15)
-  center of the flower that holds the pollen⟦.⏎⏎⏎⟧  →   three petals and three sepals⟪.⟫ Lily  (0.35, h15)
-  agencies, that makes them ...⏎⏎Private Actors⟦,⟧  →   Leagues or Teams Public Entities⟪?⏎⏎⟫You  (0.42, h15)
-  infection⏎Huntington's chorea⟦⏎⏎⟧  →   metal toxicity⏎⏎Less Well-known⟪⏎⟫Psych  (0.52, h15)

#### L4 kv7 c86 (head h15) — work 0.017, rate 0.532 | cos(k, init)=0.34, cos(q, init)=0.06, cos(k, q)=+0.57

**Lens reads (trained; init in parentheses):**

- `key S`:  })\n\n\n · Ans · "}\n\n · ANTE · -----------\n · />.\n\n · __)\n\n\n · ."\n\n\n  *(init: ()))\n\n · ")} · />.\n\n · ？」 ·  })\n\n\n)*
- `key S_z`: ANTE · -----------\n · ерж ·  ^= · loo · .parametrize · Ans · _modal  *(init: . · .\n · .\n\n · ？」 · IBUTES)*
- `key R`: ressing ·  eff ·  when ·  herself · dig ·  ourselves ·  we · ,  *(init:  quarters ·  half ·  unnamed · unami ·  aspect)*
- `key R_z`: ressing ·  eff ·  when · dig ·  herself · .)\n\n ·  we ·  ourselves  *(init:  quarters ·  half ·  aspect ·  quarter ·  Aspect)*
- `query S`:  Europeans · (images ·  people ·  folks ·  richest ·  Supporting ·  helping ·  doing  *(init: ])); · ')). · .") · ]))) · '));)*
- `query S_z`: (images ·  hacer ·  Supporting ·  autres ·  Doing ·  Europeans ·  it ·  do  *(init: ])); · .") · ')). · ); · ));)*
- `query R`:  here · h · aba ·  eyes ·  anywhere · -rich ·  fingers ·  quarters  *(init:  thus ·  moreover ·  furthermore ·  therefore ·  itself)*
- `query R_z`:  a · ###############################################################################\n · h ·  quarters ·  fingers ·  h ·  eager ·  %%  *(init:  thus ·  moreover ·  Thus ·  furthermore ·  therefore)*

**Top keys:**

-  closeFile() still needs to acquire the global FS⟪Names⟫ystem lock
-  for each hole.⏎⏎After the six holes were drilled⟪,⟫ I set
-  can be too hard to find. But with Mart⟪ell⟫ TV,
-  level — men who could think and act independently.⟪ The⟫ totalitarian system
-  India.⏎⏎Martin’s mother, Claire (Marie⟪ G⟫ignac
-  could mean a position change to left field (when⟪ Ramirez⟫ leaves next
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  … everyone had their own zoning and ordinances. In⟪ St⟫. Louis

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  them to be gone for good... Do⟦ you⟧  →   it concerns me? Do you⟪ really⟫ want  (0.19, h15)
-  to call one a mid morning, or⟦ mid⟧  →   decide to call one a mid⟪ morning⟫,  (0.82, h15)
- ense with such men; thanks to modern⟦ methods⟧  →   own country. Through technical devices⟪ like⟫ the  (0.30, h15)
-  mother, Claire (Marie Gign⟦ac⟧  →   named Laurent (Benoît⟪ G⟫ou  (0.08, h15)
- 8) and the Egypt-Israel Peace Treaty⟦ (⟧  →   Israel and Syria (1973⟪-⟫74  (0.46, h15)
- 3,000) or slipping (1⟦ in⟧  →   (1 in 3,⟪000⟫)  (0.25, h15)

### L9 kv0

#### L9 kv0 c53 (head h0) — work 0.121, rate 0.307 | cos(k, init)=0.66, cos(q, init)=0.90, cos(k, q)=-0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  the ·  THE · \tThe · —the · -the ·  The · The · >The  *(init: ()))\n\n · )]\n\n · ==========\n · """\r\n\r\n · ()]\n\n)*
- `key S_z`: _pa · .a · tbody · .opendaylight ·  a · []" · \t\t\t\t\t\t · onta  *(init: tbody · -the ·              · .EXIT · ー)*
- `key R`:  following · ses · oretical ·  slightest ·  same ·  outset · tas · irt  *(init: ses ·  following ·  latter · claimer · sit)*
- `key R_z`:  outset · ses · hm ·  following · irt · conc · tas · ortic  *(init:  Maj ·  outset · Lite · /',\n · ses)*
- `query S`:  abound ·  hopefully ·  largely ·  vastly ·  arguably ·  freaking ·  squarely ·  understandably  *(init:  abound ·  vastly ·  hopefully ·  largely ·  squarely)*
- `query S_z`:  sheer ·  eclectic ·  flurry ·  footh ·  nestled ·  frankly ·  trickle ·  whim  *(init:  frivol ·  eclectic ·  zeit ·  clums ·  abound)*
- `query R`:  a ·  " ·  only ·  the ·  “ ·  over ·  when ·  ***  *(init:  a ·  either ·  the ·  big ·  when)*
- `query R_z`:  the ·  a ·  *** ·  " ·  only ·  ` ·  when ·  providing  *(init:  a ·  *** ·  just ·  the ·  when)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  and open data, which brought value and purpose to⟪ the⟫ data—
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  may behave as invasive species and spread disease.” While⟪ the⟫ fear of
-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  cerevisiae. eLIFE.⟦ ⟧  →  ⟪•⟫ E  (0.80, h0)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.97, h0)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  ⟪Crow⟫dfunding  (0.93, h1)
-  Emerg Infect Dis. 2007⟦;⟧  →  ⟪⏎⏎⟫Volume  (0.87, h1)
- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.88, h0)
-  retail, travel, and CPG industries⟦.⏎⏎⟧  →  ⟪Not⟫ So  (0.80, h1)

#### L9 kv0 c75 (head h1) — work 0.025, rate 0.500 | cos(k, init)=0.42, cos(q, init)=0.66, cos(k, q)=+0.50

**Lens reads (trained; init in parentheses):**

- `key S`: ValidationError · .generated ·  Rodriguez · >'). · .transform ·  ValidationError ·  artisans · InternalServerError  *(init:  meticulously ·  orchestrated ·  understandably ·  automation ·  normalization)*
- `key S_z`: .INTEGER · ethylene · .generated · ValidationError ·  Rodriguez · astically · IFICATIONS · fern  *(init: RunLoop ·  parsed ·  normalization ·  overturned ·  semantic)*
- `key R`: :\n\n · .\n\n · ,.\n\n · /.\n\n · ).\n\n · :\r\n\r\n · 。\n\n · %.\n\n  *(init:  Then ·  then ·  furthermore ·  —\n\n · —\n\n)*
- `key R_z`: .\n\n · /.\n\n · ,.\n\n · 。\n\n · :\n\n · %.\n\n ·  further · ).\n\n  *(init:  Then ·  furthermore · —\n\n ·  hence ·  thereby)*
- `query S`:  burgeoning ·  understandably ·  overwhelmingly ·  onslaught ·  extraordinarily ·  problematic ·  underway ·  arguably  *(init:  understandably ·  admittedly ·  meticulously ·  arguably ·  invariably)*
- `query S_z`:  revelations ·  notwithstanding ·  psychologists ·  underway ·  sophistication ·  counterparts ·  synonymous ·  accomplished  *(init: _stub · .eql ·  overturned ·  inputStream ·  reopened)*
- `query R`: :\n\n · :\n · . · .\n\n ·  ** · ：\n\n · ：\n · :\r\n\r\n  *(init: . · .\\ · :\n · +. · .[)*
- `query R_z`: . · :\n\n · :\n · .\n\n · ：\n\n · ：\n · .[ · ():\n  *(init: . · .\\ · .The · .[ · .<)*

**Top keys:**

-  the period 19912018, as the scientists⟪ wrote⟫ in the
-  lemonade and specialty drinks, as well as desserts⟪,"⟫ Trist
-  is going to be disrupted under the Uranus transit⟪.⟫ Therefore a
-  Andre Ethier's defensive skills have been rapidly declining⟪.⟫ As good
- uous the surface the inside of IKEA furniture is⟪.⟫ As soon
-  to improve specificity, thereby avoiding fruitless investigative efforts⟪ (⟫1).
-  or a way out of low-paying part-time jobs⟪.⟫ While Saskatchewan
-  relationship between her son and the young woman from developing⟪.⏎⏎⏎⟫One of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  cally over the past 50 years⟦,⟧  →   themselves," Jednorowicz⟪ notes⟫.  (0.24, h1)
-  results. Different earnings-based approaches are used⟦ depending⟧  →   the type of business and transaction⟪.⟫ Each  (0.31, h1)
-  cult ⏎      devoted to it, and⟦ we⟧  →  ORSHIPS it. We⟪ know⟫ he  (0.22, h1)
-  some develop underground stems called stolons⟦.⟧  →   the flower that holds the pollen⟪.⏎⏎⏎⟫     (0.36, h1)
- "People don't search Youtube for veteran info⟦,"⟧  →   their layout again," said Carey⟪.⟫ "  (0.21, h1)
-  poorer countries with underdeveloped infrastructures⟦,⟧  →   about climate change or adapt,⟪ said⟫ Ana  (0.31, h1)

#### L9 kv0 c39 (head h1) — work 0.019, rate 0.538 | cos(k, init)=0.18, cos(q, init)=0.32, cos(k, q)=+0.48

**Lens reads (trained; init in parentheses):**

- `key S`:  输入 · _estimators ·  adipisicing · _PREF · Certificates · .legend · _invalid · 输入  *(init: velocity · _charge ·  Velocity · _motion ·  velocity)*
- `key S_z`: .legend ·  adipisicing · _PREF ·  输入 · _ylabel · _xlabel ·  dbname · .getSize  *(init: velocity · _motion ·  Delay ·  dq · .req)*
- `key R`: ;"\n ·  etc · )"\n ·  [ · "\n ·  Majesty · ."\n ·  [%  *(init: *\n · "\n ·  thru · []\n · ="\n)*
- `key R_z`: )"\n · ;"\n ·  Majesty · ; · \n\t\t\t\t\n ·  ante ·  ".\n · ."\n  *(init: *\n ·  dq · ="\n · Same · Pitch)*
- `query S`:  freaking ·  instantly ·  sparkle ·  kinda ·  poke ·  Persons ·  strongly ·  vastly  *(init:  ).\n · }) ·  ) · )= ·  )\n)*
- `query S_z`:  Persons ·  Phon ·  NV ·  Dont ·  airst · .ind · (tm ·  nat  *(init:  ) · _spec ·  № ·  }. · 特)*
- `query R`:  [ ·  ..."\n · "\n ·  ..\n ·  blah ·  ".\n · ..."\n ·  ...\n  *(init:  ?\n · ?\n · mit ·  ?? ·  .\n)*
- `query R_z`:  [ ·  []\n · "\n ·  ".\n · ;"\n ·  ..\n · ."\n · ?"\n  *(init: ?\n ·  ?\n · mit ·  ?? ·  +++)*

**Top keys:**

-  are used depending on whether earnings are expected to be⟪ stable⟫ in
-  ALL THE CONTESTANTS DRESSED LIKE i don⟪no⟫ wtf
-  of sport or strenuous activity in addition to work⟪ described⟫ in (
-  and only two in St. Louis. The different⟪ counties⟫ and incorporated
-  profile with words like "expert" and "g⟪uru⟫" or
-  man. . . . Earlier dictators needed highly⟪ qualified⟫ assistants even
-  lacking protein in their diets or who have a high⟪ corn⟫ diet or
- , neither public funds for a stadium nor favorable tax⟪ treatment⟫ for the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  described in (2), (3)⟦ or⟧  →   activity in addition to work described⟪ in⟫ (  (0.25, h1)
-  the lowest level — men who could think⟦ and⟧  →   lowest level — men who could⟪ think⟫ and  (0.32, h1)
-  funds for a stadium nor favorable tax treatment⟦ for⟧  →  , neither public funds for a⟪ stadium⟫ nor  (0.55, h1)
-  swelling into false bulbs that grow leaves,⟦ or⟧  →  tes and their roots grow either⟪ horizontally⟫,  (0.71, h1)
-  in St. Louis. The different counties⟦ and⟧  →   St. Louis. The different⟪ counties⟫ and  (0.51, h1)
-  (1 in 1,000),⟦ storm⟧  →   lifetime chance of dying from accidental⟪ drowning⟫ (  (0.56, h1)

#### L9 kv0 c7 (head h1) — work 0.018, rate 0.445 | cos(k, init)=0.19, cos(q, init)=0.29, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`:  nevertheless ·  seemingly · ‘s · Yet ·  perhaps ·  Yet ·  therefore · \t\r\n\t\r\n  *(init: \']"). · IFO · /'. · iosis · ")).)*
- `key S_z`: ]") · thon ·  \xa0 · ournal · >.</ ·  \xa0 \xa0 ·  ه ·  /></  *(init:  Warcraft · uous · iosis · ame · azard)*
- `key R`: ：\n\n · :\n\n\n · ():\n\n · :\n\n · :\r\n\r\n · ?\n\n\n\n · ...\n\n ·  :\n\n  *(init:  itself · hq · candidates ·  hos · arendra)*
- `key R_z`: ：\n\n · :\n\n\n · ():\n\n · :\r\n\r\n · :\n\n\n\n ·  :\n\n\n\n · :\n\n · ':\n\n  *(init: hq · candidates ·  itself ·  hos · /**)*
- `query S`: "}\n\n · ])\r\n\r\n · ))\r\n\r\n · )]\n\n · */\n\n · })\n\n · '))\n\n\n · })\n\n\n  *(init: """\n\n · """\n ·  -*-\n · """\r\n\r\n · """\n\n\n)*
- `query S_z`: "}\n\n · */\n\n · .")\n\n · #\n\n · )]\n\n · __)\n\n · ")\n\n\n · }))\n\n  *(init:  -*-\n · _Command · xDD · .…\n\n · _lb)*
- `query R`: ():\n\n · ：\n\n · :\r\n\r\n · :\n\n · ald · ':\n\n · plit · eft  *(init: hurst · rimon · ()` · atre · cloth)*
- `query R_z`: ():\n\n · ：\n\n · "x · :\r\n\r\n · '):\n · ':\n\n · ']:\n ·  :\n\n  *(init: cloth · ()` · hurst ·  Burma · rimon)*

**Top keys:**

-  Brothers Studios, LLC is pleased to announce the launch⟪ of⟫ their 
-  human-induced climate change is killing humans around the world⟪.⏎⏎⟫More than
- frames to roughly gauge bias of market now. Similarly⟪,⟫ if we
-  my network. But what i would like to know⟪ is⟫..........
-  reality that is not accidental in “Gabrielle⟪,”⟫ Canadian filmmaker
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
-  Huxley discusses the role and use of propaganda⟪.⟫ Specifically how
-  boards to provide basic military training to high school students⟪.⏎⏎⟫Students who

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- -interest of those who make it and those⟦ to⟧  →   rational propaganda in favor of action⟪ that⟫ is  (0.13, h1)
-  the people, by the people, and⟦ for⟧  →   of the people, by the⟪ people⟫,  (0.76, h1)
- 3) - News -⏎Switch Lights⏎⏎⟦The⟧  →  3) - News -⏎Switch⟪ Lights⟫⏎⏎  (0.62, h1)
-  than $100 billion in revenues,3⟦ and⟧  →   more than $100 billion in⟪ revenues⟫,  (0.20, h1)
-  didn't have to clean my house pre⟦ and⟧  →   have to clean my house pre⟪ and⟫ post  (0.55, h1)
-  nature of the film from being about mentally⟦ and⟧  →   of the film from being about⟪ mentally⟫ and  (0.34, h1)

### L9 kv1

#### L9 kv1 c56 (head h3) — work 0.038, rate 0.442 | cos(k, init)=0.58, cos(q, init)=0.73, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`: ени · ()))\n\n · 033 · ャ ·  -*-\n · })\r\n\r\n · .opendaylight · ANTE  *(init: ()))\n\n · })\r\n\r\n · -the · ')}\n · -The)*
- `key S_z`: ени · 033 · USE ·  -*-\n · _QU · _SOCKET · ENE · rena  *(init: -the · /The · -The · the ·  the)*
- `key R`: ses ·  rest ·  so · oret ·  following ·  same · unbind · opo  *(init: ses ·  corresponding ·  latter ·  aforementioned ·  respective)*
- `key R_z`: \tcnt · _CE · unbind ·  Cam · cnt ·  $$$ ·  so · AIM  *(init:  aforementioned · ses ·  corresponding ·  latter · %A)*
- `query S`:  arguably ·  freaking ·  hopefully ·  largely ·  presumably ·  supposedly ·  ostensibly ·  downright  *(init:  squarely ·  arguably ·  abound ·  hefty ·  freaking)*
- `query S_z`:  presumably ·  arguably ·  indirectly · /xhtml ·  paving ·  slated ·  ostensibly ·  evidently  *(init:  flere ·  slated ·  Tow ·  envis ·  whopping)*
- `query R`:  favorite ·  above · оя ·  to ·  home ·  [ · osemite ·  favorites  *(init: оя · osemite · iff ·  favorite ·  w)*
- `query R_z`:  to · оя ·  above · osemite ·  favorite ·  equivalent ·  parameter · \\xa  *(init: оя · osemite · iff ·  w ·  favorite)*

**Top keys:**

-  for vets, and put it right in front of⟪ the⟫ users."⏎⏎
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  find new recruits and make sure we remain sustainable in⟪ the⟫ long term
-  Paraguay allow US forces to operate from bases in⟪ the⟫ two countries
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are
-  are still vulnerable. There remains the difficulty in delivering⟪ the⟫ same level
- , or from slender roots that sprout leaves from⟪ the⟫ tips.
-  Moon and Venus transits does not necessarily assure you⟪ the⟫ correct prediction

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.95, h2)
-  For Download⏎Last checked : 21⟦ Minutes⟧  →  ⟪Read⟫ The  (0.93, h3)
-  starting reference point for forecasting? http://⟦www⟧  →  ⟪Take⟫ the  (0.88, h3)
-  Action, activity and the chance to play⟦⏎⏎⟧  →  ⟪Say⟫ it  (0.96, h3)
- . 6 Schattner, A⟦ (⟧  →  ⟪Gain⟫ up  (0.86, h3)
-  • Phone+47 55 58⟦ ⟧  →  ⟪•⟫ E  (0.86, h3)

#### L9 kv1 c18 (head h3) — work 0.016, rate 0.435 | cos(k, init)=0.10, cos(q, init)=0.27, cos(k, q)=+0.39

**Lens reads (trained; init in parentheses):**

- `key S`: &gt ·  '..', ·  \u200b\u200b · &nbsp · و ·  freely · #, · +,  *(init: ')}\n · )]\n\n · ()))\n\n ·  })\n\n\n · })\n\n\n)*
- `key S_z`:  '..', · __( · &gt · </ · #, · &nbsp · ход · <head  *(init:  $# · 정 ·  स · const · yp)*
- `key R`: ewidth ·  nowrap · \u200c ·  —\n\n ·  Á · đ ·  » · і  *(init: ANTED · tested · elyn · UTH · omes)*
- `key R_z`:  Á · \u200c · і ·  » · ewidth · μ · <hr ·  extingu  *(init: CLUSION · hx · tested · ANTED ·  ?\n\n)*
- `query S`: """\r\n\r\n · __()\n\n · })\r\n\r\n · ?\n\n\n\n\n\n · ')\r\n\r\n · ...\n\n\n\n\n\n · __)\n\n\n · "\r\n\r\n\r\n  *(init: ...\n\n\n\n\n\n · ')\r\n\r\n · ()))\n\n · :', ·  :",)*
- `query S_z`: -------------</ · __()\n\n · __()\n · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n · ({})\n · umat ·  """\r\n\r\n · (',')\n  *(init: '= · ム · =@ · ']= · :',)*
- `query R`:  slightest · ircles · pn ·  α ·  slopes · LEASE · rections · yre  *(init: '? · icorn · urls · \tnamespace · _CTX)*
- `query R_z`:  α ·  τ · "x · rections · ircles · pn ·  і · {x  *(init: '? · ))? ·  ?\n\n · "? · \tnamespace)*

**Top keys:**

-  1. Hadoop Common⏎  2⟪.⟫ HADO
-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
- , American President Truman extended recognition to the new state⟪,⟫ the beginning
- 2011⏎⏎Black Hole⏎⏎A black hole is⟪ a⟫ region of
-  news everyone, I will have two blog posts this⟪ week⟫! Because
- What's Happening⏎⏎The Biggest Stories Of The⟪ Week⟫ (August
-  are angiosperms, or flowering plants, and⟪ are⟫ easily confused
-  or stunned you? Probably you were under the influence⟪ of⟫ a Uran

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  vac- cines have how does binary⟦ options⟧  →   option price⏎⏎How does binary⟪ options⟫ brokers  (0.78, h2)
-  to rent apartments to black people, or⟦ the⟧  →   secret for years, like the⟪ time⟫ he  (0.93, h3)
-  conditions are met.⏎⏎Blah, blah⟦,⟧  →   are met.⏎⏎Blah,⟪ blah⟫,  (0.73, h3)
-  the presence of a newly created block.⟦ The⟧  →   and getAdditionalBlock(). The⟪ first⟫ method  (0.76, h3)
- Less Vocal)⏎  9. Stard⟦ust⟧  →    8. Hobo⟪ Brazil⟫ (  (0.30, h3)
- .This is the start of the US-China⟦ trade⟧  →   the start of the US-China⟪ trade⟫ war  (0.49, h2)

#### L9 kv1 c111 (head h2) — work 0.015, rate 0.432 | cos(k, init)=0.59, cos(q, init)=0.55, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`: \n \n ·   \n    \n · \n  \n · \n   \n · \n     \n ·  \n    \n ·      \r\n · ._\n\n  *(init: })\n\n\n · ');\n\n\n · "};\n\n · )])\n\n · ')\n\n\n\n)*
- `key S_z`:      \r\n · -\n · ######\n · \n  \n ·   \r\n · \n \n · `;\n · \n     \n  *(init: \n  \n · \n    \n\n · \n\t\n ·   \n    \n · \n    \n)*
- `key R`:  ** · :\n\n\n ·  ``` ·  (** · :\n\n · ``` · They · antis  *(init: thy · ALK ·  ** · ITY ·  \\%)*
- `key R_z`: :\n\n\n ·  ** ·  ![ ·  • · They ·  (** ·  ``` · antis  *(init:                   · ALK · ITY ·  \\% · MENTS)*
- `query S`: \n \n ·  video ·  organise ·      \r\n ·  hire ·  Record ·  furniture ·  Video  *(init: \n \n ·  Shawn · @\n\n · \n\t\n ·   \n    \n)*
- `query S_z`: \n \n ·      \r\n ·  divid ·  Notice ·  Bulletin ·  organise ·  Record ·  ...\r\n  *(init:  Shawn · \n \n · \t \n ·  \n    \n · \n\t\n)*
- `query R`:  http · (http · raud ·  https ·  impress ·  www · [url · https  *(init:  corpor · nton ·  Acts ·  fname · smith)*
- `query R_z`:  http · (http · raud · And · https ·  https · _and ·  And  *(init:  fname ·  corpor ·  Acts · nton ·  regex)*

**Top keys:**

-  that we can do automatically ⏎      without it.⏎⟪     ⟫ When asked
-  time on Google, you'll find more options.⏎⏎⟪share⟫¦im
-  for the nomination! ⏎⏎Here are the rules⟪:⏎⟫2.
-  bet on it if it was a production server.)⏎⏎⟪share⟫¦im
-  on common values, deep friendship and mutual respect.⏎⏎⏎⟪ ⟫ • United
-  unknown cause" is a better term. 1⟪.⏎⟫If we
- 1 4 5 6 18 Next⟪⏎⟫"y
-  Sortie⏎⏎We are finally doing something evil-like⟪.⏎⏎⏎⟫It is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  than a couple of days at a time⟦.⏎⏎⟧  →   couple of days at a time⟪.⏎⏎⟫On  (0.87, h2)
-  her son and the young woman from developing⟦.⏎⏎⏎⟧  →   are easy enough to live with⟪.⏎⏎⏎⟫Much  (0.45, h2)
-  a max_queue_size of 4000⟦).⏎⏎⟧  →   new block for a file.⏎⏎⟪     ⟫ I  (0.58, h3)
- , I mean thank you, Indian Idol⟦!⏎⏎⏎⟧  →   mean thank you, Indian Idol⟪!⏎⏎⏎⟫m  (0.45, h2)
-  masses at the center of our Milky Way⟦.⏎⏎⟧  →   the center of our Milky Way⟪.⏎⏎⟫St  (0.58, h2)
-  about how to earn cryptocurrencies, firewood⟦.⏎⏎⏎⟧  →   to earn cryptocurrencies, firewood⟪.⏎⏎⏎⟫2  (0.74, h2)

#### L9 kv1 c55 (head h2) — work 0.015, rate 0.559 | cos(k, init)=0.41, cos(q, init)=0.37, cos(k, q)=+0.44

**Lens reads (trained; init in parentheses):**

- `key S`: _estimators · .ASCII · .Utilities · .generated · umno · UserDefaults · .UTC · SendMessage  *(init: '))\n\n\n · />.\n\n · …\n\n\n · .”\n\n\n\n · ']))\n\n)*
- `key S_z`: .ASCII · _examples · _TIMESTAMP · .generated · _intersection · _VENDOR · _EXPR · .Utilities  *(init: -download · _arguments · kish · owan · userID)*
- `key R`: #elif ·  FEMA ·  pro · -pro ·  when ·  Clinton ·  bureaucr ·  detention  *(init: pe · again ·  another ·  Mr ·  again)*
- `key R_z`: #elif ·  FEMA · -pro ·  bureaucr ·  proponents ·  pro ·  detention · (pro  *(init: pe · fec ·  Mr ·  "${ ·  deco)*
- `query S`:  voxel ·  vandalism ·  stuff ·  infrastructure ·  instrumentation ·  imagery ·  mentality ·  investigators  *(init: 417 · chars · Sam · kh · KER)*
- `query S_z`:  voxel ·  pornstar ·  Patterson ·  pipelines ·  limestone ·  extracted ·  apresent ·  Atlanta  *(init: panies · chars · KER ·  usernames · 458)*
- `query R`: \xa0 · geh ·  Pra · nev ·  directly ·  Braun · eprom ·  Geb  *(init: \xa0\n · rew · rez · ooled · bish)*
- `query R_z`:  Geh ·  Braun ·  Funk ·  Geb · geh ·  Pra ·  Graf · ii  *(init: -U · rew · Sm · rear · Entr)*

**Top keys:**

- " or the dreaded "ninja." In such⟪ cases⟫, everything
-  steps.⏎⏎You can use PHP_Imap library⟪ too⟫ but if
-  list of possible side-effects and cautions. For⟪ example⟫, if
- , bid/ask vs. trades, order book⟪ dynamics⟫?⏎⏎When
-  most identify with?⏎The shy, book nerd character⟪ haha⟫. The
- , it goes into a land of mush. This⟪ mush⟫ clogged
-  as close as we get to a villain. She⟪ creates⟫ the central
- . Youtube is a search engine, and video SEO⟪ techniques⟫ aren't

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  happy? Choose a Jupiter transit. Carry⟦ out⟧  →   Choose a Jupiter transit. Carry⟪ out⟫ the  (0.42, h3)
- ystem lock. startFile() and close⟦File⟧  →  Namesystem lock. startFile⟪()⟫ and  (0.57, h3)
-  bid/ask vs. trades, order⟦ book⟧  →  , compressed, bid/ask⟪ vs⟫.  (0.41, h3)
-  time to drill, just how vacuous⟦ the⟧  →   to drill, just how vac⟪uous⟫ the  (0.79, h2)
-  Louis. The different counties and incorporated areas⟦ …⟧  →   The different counties and incorporated areas⟪ …⟫ everyone  (0.79, h2)
- _IMAP library, which has some features⟦ missing⟧  →   library, which has some features⟪ missing⟫ in  (0.39, h2)

### L9 kv2

#### L9 kv2 c97 (head h4) — work 0.118, rate 0.521 | cos(k, init)=0.42, cos(q, init)=0.35, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`: ])\r\n\r\n · "}\n\n · )'],\n · ]\r\n ·  a · ))\n\n · ']))\n\n · ()))\n\n  *(init:  largely ·  mainly ·  mostly ·  quite ·  vastly)*
- `key S_z`: ies · "]= · ers ·  -*-\n · berg ·         ·  • · ile  *(init:  rhe ·  scant ·  lest ·  Cair ·  frail)*
- `key R`:  stato · oint · omat · _asc ·  sorts · eking ·  ero · sy  *(init:  wir ·  given ·  Rotterdam ·  Portug · ceu)*
- `key R_z`:  stato · _asc · \tcnt · 。( · ']},\n · oint · ]," · ."]\n  *(init:  Rotterdam ·  Portug ·  wir ·  given · ,it)*
- `query S`:  arguably ·  largely ·  abound ·  squarely ·  vastly ·  Ironically ·  ostensibly ·  notoriously  *(init:  crisp ·  Appalach ·  ingr ·  prag ·  pepp)*
- `query S_z`:  Vienna ·  Manila ·  Gibraltar ·  Barcl ·  bona ·  Parad ·  grotes ·  daar  *(init: ecd · ähr ·  culp ·  Hond ·  ingr)*
- `query R`:  that · , ·  at ·  and ·  Ba ·  flex ·  research ·  international  *(init:  favourite · ak · ada · adas · agini)*
- `query R_z`:  that · , ·  at ·  Ba ·  and ·  flex ·  directly · razier  *(init: adas · ak · Probe ·  Gerr ·  Alg)*

**Top keys:**

-  using Youtube as their primary platform. More information about⟪ the⟫ company can
- 13 at 12:42⏎never heard of⟪ the⟫ term "
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  the above mentioned method is not practical, then follow⟪ the⟫ below steps
- . Therefore a Jupiter transit can bring you blessings of⟪ the⟫ items is
-  are still vulnerable. There remains the difficulty in delivering⟪ the⟫ same level
-  would not be a disaster for China, mainly because⟪ the⟫ U.
-  during ovulation.⏎    FSH is released at⟪ the⟫ start of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  (2004)⏎⏎by Ronald W.⟦ Gl⟧  →  ⟪201⟫5  (0.98, h4)
-  Lee⏎⏎I’ve reviewed themes for N⟦AR⟧  →  ⟪K⟫ur  (0.94, h4)
-  study binaryoptions brokers org Peters and P⟦lo⟧  →  ⟪Gain⟫ up  (0.94, h4)
- ⏎  • Postal Address⏎    Post⟦b⟧  →  ⟪•⟫ E  (0.95, h4)
- The Fiery Cross Reviews⏎⏎  •⟦ Tat⟧  →  ⟪Read⟫ The  (0.90, h4)
-  about climate change or adapt, said Ana⟦ V⟧  →  ⟪New⟫ Research  (0.92, h4)

#### L9 kv2 c42 (head h5) — work 0.111, rate 0.484 | cos(k, init)=0.28, cos(q, init)=0.57, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`: _metric · _vol · texture · _gradients · """\n\n\n ·  Api ·  Evalu · Utility  *(init: (resultado ·  execute · (result ·  configure ·  evaluate)*
- `key S_z`: _metric · _validation · .validators · .Deserialize · _gradients · _vol · .algorithm · .func  *(init:  deserialize · (resultado ·  execute ·  configure · execute)*
- `key R`: /dis ·  CreateTable · /conf · -free ·  against · ade · /change · ance  *(init: /send · /remove · /re · /prom · /rem)*
- `key R_z`: /dis ·  supervise ·  CreateTable · /conf · >:: · /tr ·  placements · .Comparator  *(init: /re · /send · /mit · /add · /remove)*
- `query S`:  vastly ·  hugely ·  purposely ·  freaking ·  hopefully ·  ironically ·  greatly ·  basically  *(init:  actually · actually · Actually ·  Actually ·  purposely)*
- `query S_z`:  hypoc ·  circum ·  faut ·  verbally ·  vil ·  purposely ·  logically · 稍  *(init: Actually ·  porque · actually ·  to ·  Actually)*
- `query R`: ying ·  flex ·  making · , ·  checking ·  putting ·  going ·  hemorrh  *(init:  realize ·  audition ·  check ·  put ·  write)*
- `query R_z`:  flex · ying ·  putting ·  checking ·  Hmm ·  making ·  placing · ,  *(init:  satisfy ·  check ·  put ·  get ·  realize)*

**Top keys:**

- ell TV, we can make our application data-m⟪ine⟫ Youtube to
- LIFE. 43 pages.⏎Academic literature⟪ review⟫⏎ 
-  bolts by flipping the frame over.⏎⏎After centere⟪ing⟫ the frame
- . ⏎8. What book character do you most⟪ identify⟫ with?⏎
-  in some time training sessions remember muscle is metabolically⟪ active⟫ so the
- improve this answer⏎Backtesting and BackC⟪asting⟫ are entirely
- 2, then the quantity of water to be further⟪ added⟫ is:⏎⏎⏎⏎⏎⏎
-  first broken into smaller pieces by laser lithotri⟪psy⟫ before end

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .⏎⏎Vivendi isn't around to⟦ le⟧  →  ⟪The⟫ Biggest  (0.73, h4)
- , is in the midst of a data⟦ re⟧  →  ⟪The⟫ City  (0.96, h4)
-  cricket this is called pre-meditated⟦ s⟧  →  ⟪Sunday⟫,  (0.86, h4)
-  a recent (and a second not-so⟦-re⟧  →  ⟪Skip⟫ to  (0.66, h4)
-  held, and it's nowhere near as⟦ p⟧  →  ⟪Not⟫ So  (0.87, h4)
- iedel (AP)⏎⏎New research is⟦ quant⟧  →  ⟪New⟫ Research  (0.94, h4)

#### L9 kv2 c49 (head h4) — work 0.031, rate 0.412 | cos(k, init)=0.57, cos(q, init)=0.62, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`: however · /) ·  anymore ·  today ·  nowadays ·  mainly ·  however ·  guys  *(init:  understandably ·  researched ·  technology ·  onslaught ·  collaborated)*
- `key S_z`: /) · rangle · ...) · >) · )” · skills · .mx · iasco  *(init:  collaborated ·  counterparts ·  songwriter ·  experimented ·  analyzer)*
- `key R`: antal · \xa0\n ·  xmlns · ». ·  infix · ilon · ру ·  Serg  *(init: ». · « · 。\n\n ·  sat · /.\n\n)*
- `key R_z`:  Ridley ·  xmlns ·  Serg · _supplier · ». ·  QString · for · ListNode  *(init: 。\n\n · « · Christian · ». · .\n\n)*
- `query S`:  onslaught ·  craftsmanship ·  archetype ·  makeover ·  envisioned ·  flagship ·  glamorous ·  centerpiece  *(init:  countryCode ·  candidacy ·  postseason ·  Worce ·  Assass)*
- `query S_z`:  appName · DeviceInfo ·  Canadiens ·  archetype ·  Assange · .NONE · fieldName ·  Jacqueline  *(init:  Assass · .nodeName ·  countryCode · abcdefghijklmnop ·  arcpy)*
- `query R`: .\n\n · . ·  creations · *M · .M · \n\n ·  straight · [^  *(init: rim ·  primaries · rans · astes · ANS)*
- `query R_z`: .\n\n · . · .M · *M ·  creations ·  invalidated · [^ · .O  *(init: !!!\n\n · rim · ^\\ · (cf ·  primaries)*

**Top keys:**

- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
-  need to convert your energy to use regular appliances⟪⏎⏎⟫Like I
-  one imap server to another , without any data loss⟪.⏎⏎⟫share¦
-  starting with ...⏎⏎Does This Mean Free Speech is Dead⟪?⏎⏎⟫Yes,
-  making it difficult to identify and protect from potential threats⟪.⟫ From some
-  America so that Colombia becomes the regional hub for operations⟪.⟫ On 
-  to improve specificity, thereby avoiding fruitless investigative efforts⟪ (⟫1).
-  new-builds--will occur in the coming months⟪.⏎⏎⟫CSP

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  sun sets behind a smokestack in Kansas⟦ City⟧  →   a smokestack in Kansas City⟪.⏎⏎⟫The  (0.96, h4)
-  is truly the most ridiculous thing I’ve⟦ heard⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.76, h4)
-  why Indian Idol is becoming such a compelling⟦ show⟧  →  4 is such a compelling show⟪⏎⏎⟫Let  (0.77, h4)
-  on machines and material (in rupees⟦)?⟧  →  age is still there) ?⟪⏎⏎⏎⏎⏎⏎⏎⟫A  (0.62, h4)
- 's independence on 14 May 194⟦8⟧  →   14 May 1948⟪,⟫ American  (0.89, h4)
-  trade war start.⏎⏎Us china trade war⟦ start⟧  →   war Us china trade war start⟪.⏎⏎⟫Us  (0.48, h4)

#### L9 kv2 c95 (head h4) — work 0.028, rate 0.417 | cos(k, init)=0.12, cos(q, init)=0.19, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`:  framework ·  frameworks ·  variants ·  barrage ·  variant ·  powerhouse ·  UserProfile ·  personality  *(init:  preferably ·  plaster ·  fiberglass ·  openly ·  loosely)*
- `key S_z`:  variants · \tfiles · DataSet · _game ·  handlers ·  UserProfile ·  Prototype · DataBase  *(init:  xmlns ·  burner ·  Malone ·  Rockefeller ·  NodeList)*
- `key R`:  that · aux ·  belonging · izes · /person · (s · /system · ets  *(init: :</ · : · .</ · :\n ·  Insider)*
- `key R_z`:  that · izes ·  of · /con · /person ·  for · /art · aux  *(init: :</ · : · .</ ·  Insider · :\n)*
- `query S`:  nowadays ·  tourist ·  abound ·  obsolete ·  questionable ·  ubiquitous ·  burgeoning ·  mainstream  *(init:  Failure ·  unknown ·  weekend ·  proven ·  Enterprises)*
- `query S_z`: -gray · -grey ·  Career ·  railway · _birth ·  cyber · .consumer ·  brewery  *(init: _NETWORK ·  Failure · ONY · .learn · (news)*
- `query R`: ’s · ful · acco · 's ·  entirely · , ·  box ·  military  *(init:  poss ·  whether · core · nin ·  opportunities)*
- `query R_z`: ’s · ful · 대 ·  entirely · 's ·  military · -rich ·  Wil  *(init:  Dorothy ·  poss ·  opportunities ·  viol ·  si)*

**Top keys:**

-  what is different is dependent upon your own astrological⟪ chart⟫ which reveals
-  their brand "Tru Society" and their clothing⟪ line⟫ "Auf
- Among them, four are wearing the same combatant⟪ suits⟫, but
- ⏎⏎Information on the use of egg whites in cocktail⟪ recipes⟫⏎⏎Raw
- My "favorite" misintepreted Scripture⟪ passages⟫⏎⏎One
-  transparency, efficiency, and collaboration. We adopted strategic⟪ initiatives⟫, including
-  now. Similarly, if we use time series forecasting⟪ methods⟫ to predict
-  holes of stellar mass or greater.⏎Objects whose gravity⟪ field⟫ is too

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  they are the solid ones.⏎⏎Repainting⟦ different⟧  →  ⟪Home⟫ Ren  (0.10, h5)
-  lock is still needed to maintain consistency across⟦ different⟧  →  , etc. Many of these⟪ data⟫ structures  (0.09, h5)
-  already been wishing for or perhaps an unw⟦elcome⟧  →   your Venus is really a welcome⟪ experience⟫ that  (0.74, h4)
-  outlook, Mozilla Thunderbird, Apple Mail⟦ client⟧  →   so easily with ANY imap client⟪ software⟫ as  (0.51, h4)
- . A valuator may use one or⟦ more⟧  →  ⟪⏎⏎⟫Support  (0.29, h5)
-  the context of a short (ish)⟦ blog⟧  →  ovies⏎⏎⏎⏎In my last blog⟪ post⟫ I  (0.53, h4)

### L9 kv3

#### L9 kv3 c27 (head h7) — work 0.026, rate 0.454 | cos(k, init)=0.45, cos(q, init)=0.81, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · ierrez · ANTE · """\r\n\r\n · ']))\n\n ·  ----------------------------------------------------------------------\n · xAE ·  })\n\n\n  *(init: .The · ()))\n\n · The · >The · -the)*
- `key S_z`: ierrez · USE · ANTE · 033 · .Integer · .generated · formatted ·  -*-\n  *(init: -the · .The · :The · -The · /The)*
- `key R`: ses · ocratic ·  ben · asa ·  #@ ·  Kent · BLE · -my  *(init: ses ·  aforementioned · oretical · oret ·  above)*
- `key R_z`: =o ·  $$$ · (py ·  ben · asa ·  Kent · ocratic · 我的  *(init:  aforementioned · ses ·  above · oret ·  foregoing)*
- `query S`:  freaking ·  largely ·  vastly ·  hopefully ·  glorious ·  understandably ·  abound ·  angst  *(init:  eclectic ·  hopefully ·  abound ·  squarely ·  purposely)*
- `query S_z`:  \u200b\u200b ·  miser ·  PvP ·  Inflate ·  pasture ·  staples ·  Shaman ·  eer  *(init:  langue ·  eclectic ·  spraw ·  voyeur ·  impass)*
- `query R`:  over ·  open ·  using ·  conducting · eprom ·  blindly ·  Over · fully  *(init:  either ·  live · _live ·  using ·  a)*
- `query R_z`:  conducting · _live ·  blindly · eprom ·  using · Upon · vanized ·  Blind  *(init:  either ·  *** · _live ·  automatically ·  live)*

**Top keys:**

-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are
-  because you have hundreds of email accounts and going with⟪ the⟫ above mentioned
-  are still vulnerable. There remains the difficulty in delivering⟪ the⟫ same level

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  shouldn't take you long: Skylanders⟦:⟧  →  ⟪The⟫ Biggest  (0.75, h7)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.91, h7)
-  to a Server there in order to create⟦/change⟧  →  ⟪Take⟫ the  (0.96, h7)
- ulsions, irritability, difficulty in⟦ concentrating⟧  →  ⟪Thursday⟫,  (0.69, h7)
-  53 A/B⏎    500⟦6⟧  →  ⟪•⟫ E  (0.61, h7)
- .⏎⏎3) "No one can see⟦ the⟧  →  ⟪Thursday⟫,  (0.70, h7)

#### L9 kv3 c68 (head h6) — work 0.019, rate 0.528 | cos(k, init)=0.14, cos(q, init)=0.36, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  thing ·  largely ·  Yup ·  meal ·  scared ·  bully ·  omnip ·  goofy  *(init: RB · ög · orman · ",- · STIT)*
- `key S_z`: -( ·  ― · &lt · -, ·  plag ·  Rick ·  pla · ก  *(init: _least · <Vertex · _sat · acts · orman)*
- `key R`: &quot ·  \\\n · ² · `\n ·  staples ·  nowrap · ₂ ·  pá  *(init: listing ·  times · ('../../../ · istically · emsp)*
- `key R_z`:  torso · ² ·  pá ·  staples · ₂ · ₁ ·           · ...",\n  *(init: ('../../../ · listing · istically · msp · ('../../)*
- `query S`: """\r\n\r\n · ')\r\n\r\n · """\n\n · ()))\n\n · """\n\n\n · })\n\n\n · '))\n\n · '))\n\n\n  *(init: """\r\n\r\n · ()))\n\n · ')\r\n\r\n · ')}\n · )]\n\n)*
- `query S_z`: """\n\n\n · """\n\n · """\n · """\r\n\r\n · ,...\n\n · ()))\n\n · ')\r\n\r\n · };\n\n  *(init: /fa · การ · ệ · 975 · lymp)*
- `query R`: sect · lob · xe · eo · loys · mites · .Rotate · moid  *(init: ivol ·  Voc ·  reservation · +', · alar)*
- `query R_z`: .Rotate · xe · sect ·  submar · lob · States ·  xen · .Push  *(init: +', · + · Sport ·  reservation ·  Voc)*

**Top keys:**

-  Immediately you call the police.⏎⏎You’ve been rear⟪-ended⟫. The
-  the cost of 17 kgs. of tea⟪ is⟫ Rs.
-  office work, reading⏎  3. Light⟪ activity⟫, occasional
-  have we seen those things on the Internet. B⟪anners⟫, pop
- . Brain injury can occur when the head has been⟪ struck⟫ usually by
-  Some of the best know cocktails that use eggs are⟪ flips⟫, s
-  to identify lilies and orchids.⏎⏎⏎    L⟪ilies⟫ and orch
-  1.⏎If we include fevers, environmental⟪ pains⟫, and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  want that to happen to anyone? I⟦ sure⟧  →   actual military. Now do you⟪ want⟫ that  (0.24, h7)
-  again" as "born from above."⟦ Two⟧  →   as "born from above."⟪ Two⟫,  (0.32, h6)
- iyaku no Cinderella” by a⟦ long⟧  →   no Cinderella” by a⟪ long⟫ shot  (0.71, h7)
-  them (well, most of them⟦ did⟧  →  6 billion in debt and investors⟪ thanked⟫   (0.51, h7)
-  less secure of all options -- I could⟦ be⟧  →   on the security aspect of it⟪,⟫ but  (0.19, h7)
- , such as your business quickly scans the⟦ blog⟧  →   as your business quickly scans the⟪ blog⟫osphere  (0.95, h6)

#### L9 kv3 c15 (head h7) — work 0.018, rate 0.427 | cos(k, init)=0.50, cos(q, init)=0.63, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`: Coal ·  Mormon · apr ·  Spar ·  Tamil ·  Coal · Saudi ·  ASD  *(init:  Australian ·  internet · Internet ·  Internet · ustralian)*
- `key S_z`: Coal ·  Spar ·  پ · apr · 购 · ataka ·  CFL ·  Mormon  *(init: ustralian ·  Australian · levision · ustralia ·  BBC)*
- `key R`: -related · core · emics · PACE · ® ·  (/ · alte · .Lib  *(init: ’s · -sponsored ·  Incorporated · -br ·  Logo)*
- `key R_z`: -related · .Lib ·  Lover · emics · -ST · PACE · Official · duration  *(init: -sponsored · -br · ’s ·  Incorporated ·  Logo)*
- `query S`:  heavily ·  mainly ·  freaking ·  largely ·  chiefly ·  mainstream ·  mostly ·  loosely  *(init:  citizens ·  pew ·  skies ·  wholly ·  pixels)*
- `query S_z`: 外 · ющ · 内 · Beginning · \tof ·  central · \tfirst ·  afraid  *(init: eful · ющ ·  Pew · \tof ·  FIG)*
- `query R`: Trad · ENT · chet ·  Guid ·  wol · ursors · ented · {{{  *(init: ninger · isme · ARD · ard · sek)*
- `query R_z`: Trad · ursors · ENT ·  wol ·  Brush ·  cannabis ·  Guid · {{{  *(init: overnment · ARD ·  Bom · ard · isme)*

**Top keys:**

- , retail, travel, and CPG industries.⏎⏎⟪LinkedIn⟫'s End
- 3—March 2007⏎⏎⏎Escherich⟪ia⟫ coli Cluster
-  Enlightenment⏎Paramis · Meditation⏎⏎Buddh⟪ism⟫ by Region
-  I've reposted it below.⏎⏎  • So⟪ya⟫ Isofl
-  high school students.⏎⏎Students who complete the new Canadian⟪ Army⟫ Primary Reserve
-  define and explain each disorder.)⏎⏎The term "sch⟪izophren⟫ia"
-  is to Hilary Duff.⏎⏎The Calgary Kingston⟪ hockey⟫ phenom
-  each section of the article. I definitely do think⟪ solar⟫ energy and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ya Isoflavones are derived from⟦ so⟧  →  S⟪oya⟫ Iso  (0.37, h7)
- 't seen indian idol, i don't⟦ even⟧  →   said...⏎⏎i haven't seen⟪ indian⟫ idol  (0.31, h7)
- : Lepidoptera⏎Family⟦:⟧  →   (Redirected from Luna⟪ moth⟫)⏎  (0.43, h7)
-  originally been used by other compilers, aside⟦ from⟧  →   hope that one day, the⟪ QB⟫.EX  (0.50, h7)
-  below steps.⏎⏎You can use PHP_⟦Im⟧  →   be done so easily with ANY⟪ imap⟫ client  (0.24, h7)
- ⏎Theravāda · Mah⟦ā⟧  →   Buddhism⏎Theravā⟪da⟫ ·  (0.37, h7)

#### L9 kv3 c125 (head h7) — work 0.016, rate 0.493 | cos(k, init)=0.64, cos(q, init)=0.72, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`:  Campus ·  campus ·  Chattanooga · Warehouse ·  Warehouse ·  Stadium ·  city · City  *(init: City ·  Park ·  park ·  palace · House)*
- `key S_z`:  Mesa · _CENTER ·  Chattanooga ·  park ·  Mines · Vertices ·  Valley · houses  *(init: House · City ·  Riverside · irmingham ·  park)*
- `key R`:  Located ·  vicinity ·  locations ·  frequ ·  located · Located ·  location ·  area  *(init:  situated ·  located ·  vicinity ·  location ·  facilities)*
- `key R_z`:  Located ·  locations · Located ·  located ·  vicinity ·  frequ ·  neighb · _area  *(init:  situated ·  located ·  facilities ·  frequ ·  vicinity)*
- `query S`:  supposedly ·  dangerously ·  vastly ·  desperately ·  hopefully ·  nightly ·  graffiti ·  immediately  *(init:  pathname · pathname ·  redevelopment ·  intentional ·  Greater)*
- `query S_z`:  URL · page · ppelin · Urls ·  pathname · pathname · linkedin ·  Located  *(init: >/< ·  pathname ·  DOI · pathname ·  Planner)*
- `query R`:  locations · locations ·  buildings ·  Locations ·  location ·  landmarks ·  downtown · location  *(init:  campuses ·  locations ·  sites ·  home · locations)*
- `query R_z`:  locations · locations ·  Locations ·  buildings ·  landmarks ·  LOCATION ·  downtown · location  *(init:  campuses ·  sites ·  locations ·  residences ·  airports)*

**Top keys:**

-  I know. Everyone is living together at Fraser's⟪ Ridge⟫. Jamie
-  my clothes, and I head towards Fureai⟪ Park⟫.⏎⏎Confirm
- , allowing US Southern Command the use of seven military⟪ bases⟫ – three
- ⏎⏎I lugged the two items back to my⟪ office⟫, to
-  act on their feelings. Both live at a residential⟪ center⟫ run by
-  smoke spreading in the place of clean air. The⟪ house⟫ was on
-  another Server running Windows Server 2003 on my⟪ network⟫. But
-  hear a woman screaming in terror at the house next⟪ door⟫. You

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  minutes, I arrive at Departure Ward⟦ ⟧  →   head towards Departure Ward ⟪6⟫.’  (0.87, h7)
-  Opener at the wonderful venue Gas Monkey⟦ Live⟧  →   Season Opener at the wonderful⟪ venue⟫ Gas  (0.26, h7)
-  to act on their feelings. Both live⟦ at⟧  →   on their feelings. Both live⟪ at⟫ a  (0.18, h7)
-  Cap Haitian and building another major airport⟦ in⟧  →   line from Port au ⟪Prince⟫ to  (0.24, h7)
-  a woman screaming in terror at the house⟦ next⟧  →   woman screaming in terror at the⟪ house⟫ next  (0.29, h7)
-  did not seem to dissipate or fill⟦ the⟧  →   there in the middle of the⟪ room⟫.  (0.47, h7)

### L9 kv4

#### L9 kv4 c89 (head h8) — work 0.070, rate 0.334 | cos(k, init)=0.25, cos(q, init)=0.83, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  the ·  The ·  an · The · \tThe ·  they · the · nThe  *(init: ()))\n\n · '))\n\n · """\r\n\r\n · )]\n\n · "))\n\n)*
- `key S_z`: ällt ·  an · tbody · lags · onna · isen · erno · ides  *(init: .EXIT · .tail · _lb · .opendaylight · getNode)*
- `key R`:  same ·  kind ·  following ·  latter · chy · 're · ’ll ·  slightest  *(init: ses · den ·  likes ·  entire · +":)*
- `key R_z`:  kind ·  same · 't ·  reason · 'll · 're ·  very ·  dreaded  *(init: ses · den · covers · +": ·  entire)*
- `query S`:  vastly ·  largely ·  freaking ·  squarely ·  abound ·  looming ·  arguably ·  hugely  *(init:  angst ·  vastly ·  looming ·  freaking ·  sheer)*
- `query S_z`:  werd ·  moot ·  Hartford ·  faut ·  chron ·  Rath ·  quand ·  vastly  *(init:  angst ·  faut ·  impass ·  spraw ·  chatt)*
- `query R`:  pro ·  Pro · DMI · Cap ·  Cap ·  Prop ·  a · ries  *(init:  entirely ·  really ·  Abr ·  completely ·  Vis)*
- `query R_z`: Cap ·  Prop ·  Pro ·  PRO ·  Cap ·  pro · Terminate ·  providing  *(init:  entirely ·  Abr ·  completely ·  purely ·  really)*

**Top keys:**

-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  may behave as invasive species and spread disease.” While⟪ the⟫ fear of
-  and open data, which brought value and purpose to⟪ the⟫ data—
-  metro Boston and not in metro New York. For⟪ the⟫ vast majority
-  not bump into anything.⏎I am disappointed due to⟪ the⟫ fact that
- ” to make up for in leg height.⏎⏎In⟪ the⟫ desk and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Professor, updated September 29, ⟦201⟧  →  ⟪Communication⟫ and  (0.93, h9)
- ⏎  • Visitor Address⏎    Th⟦orm⟧  →  ⟪•⟫ E  (0.89, h9)
- -Timing at Evil Organization⏎Author /⟦ Cher⟧  →  ⟪Chapter⟫   (0.94, h9)
- To the Editor: Gupta et al.⟦ raise⟧  →  ⟪⏎⏎⟫Volume  (0.84, h8)
-  free 531 530 PART IV H⟦IG⟧  →  ⟪Gain⟫ up  (0.87, h9)
- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.93, h9)

#### L9 kv4 c111 (head h8) — work 0.038, rate 0.531 | cos(k, init)=-0.10, cos(q, init)=0.16, cos(k, q)=+0.48

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · ']))\n\n · __)\n\n\n · ."\n\n\n · """\n\n\n ·  })\n\n\n · })\n\n\n · '))\n\n\n  *(init:  hates ·  hate ·  stupidity ·  invent ·  tries)*
- `key S_z`: ierrez ·  ^= · .generated · USE · .stdin · ANTE · .SK · _VENDOR  *(init: ,image · .rating · .xy · \tal · .XML)*
- `key R`:  assumption ·  assumptions · =o ·  when · claimer ·  just · tier ·  ben  *(init: inside · cai · nap ·  flavours · OC)*
- `key R_z`:  assumptions · =o ·  assumption ·  Capcom ·  when ·  just ·  Reed ·  ben  *(init:  complied · QC · nap · (meta ·  Juda)*
- `query S`:  freaking ·  literally ·  weird ·  somehow ·  cleanly ·  stuff ·  meaningless ·  heavily  *(init:  AH ·  haha ·  bla ·  html ·  basically)*
- `query S_z`:  smelling ·  whites ·  literally ·  intent ·  meaningless ·  exiting ·  steals ·  flashed  *(init:  AH ·  allot ·  READ ·  GREAT · ALLY)*
- `query R`:  finally ·  eventually ·  basically ·  also ·  essentially ·  now ·  then · elin  *(init: OC · ”\n\n · oj · -story · oton)*
- `query R_z`:  finally ·  basically ·  eventually ·  now ·  also ·  essentially · Later ·  Later  *(init: OC ·  Publication · (writer ·  excludes ·  exclude)*

**Top keys:**

-  the above mentioned method is not practical, then follow⟪ the⟫ below steps
-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
- . Therefore a Jupiter transit can bring you blessings of⟪ the⟫ items is
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  to measure medical health before beginning any other program,⟪ the⟫ last thing
-  her narrow-mindedness and overprotectiveness. Around⟪ the⟫ edges
-  inside of IKEA furniture is. As soon as⟪ the⟫ bit breaks
-  a mixture of 60 litres, the ratio of⟪ milk⟫ and water

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  PHP_Imap library too but if⟦ you⟧  →   servers.⏎⏎Alternately if you⟪ have⟫ to  (0.19, h8)
-  her narrow-mindedness and overprotectiveness⟦.⟧  →   how good-hearted everyone is.⟪ Claire⟫’s  (0.61, h8)
-  2, then the quantity of water⟦ to⟧  →  2, then the quantity of⟪ water⟫ to  (0.53, h8)
- ilies are perennials, but most⟦ of⟧  →   stems called stolons.⟪ All⟫ l  (0.25, h8)
-  of IKEA furniture is. As soon⟦ as⟧  →  When it became time to drill⟪,⟫ just  (0.08, h8)
-  the interpretation from the Moon and Venus trans⟦its⟧  →   the interpretation from the Moon and⟪ Venus⟫ trans  (0.23, h8)

#### L9 kv4 c33 (head h8) — work 0.036, rate 0.459 | cos(k, init)=0.36, cos(q, init)=0.27, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`:  mainly ·  largely ·  hopefully ·  primarily ·  staunch ·  hefty ·  widely ·  squarely  *(init:  glance · inkle ·  curled ·  stint ·  seemed)*
- `key S_z`: &lt · &nbsp · nad ·  Chall ·  seri · coat · -cap · anchor  *(init: inkle · ipped · edly · ned · lod)*
- `key R`: &quot · \n \n ·  reversal · ...\n\n\n ·  &# · idget ·  revers ·  reverse  *(init: acie · \n \n · cker · esc · gether)*
- `key R_z`: &quot · \n \n ·  reversal · _WINDOW · eg ·  rew · idget ·  exhaust  *(init: acie · esc ·  the · cker · \n \n)*
- `query S`: """\r\n\r\n · """\n\n · })\r\n\r\n · '''\r\n · ')\r\n\r\n · '''\n\n · '\r\n\r\n · ())\r\n\r\n  *(init: )]\n\n · ')\r\n\r\n · '))\n\n · ');\n\n · "}\n\n)*
- `query S_z`: .Cmd · """\r\n\r\n · '''\r\n · ,'% · ",- · ='# · ('+ · ."\r\n  *(init: >'). · -loader · Exception · ella · cripts)*
- `query R`: LEASE · ña · well ·  integral · äng · работ ·  bun ·  ::=  *(init: gles ·  <>\n · ames ·  hitch · amar)*
- `query R_z`: LEASE ·  integral ·  Integral ·  Platt · integral · etimes ·  bun · Born  *(init: gles ·  <>\n · Ticks · _ALIGN ·  Trailer)*

**Top keys:**

-  console hack⏎⏎⏎⏎  • IKEA LACK TV⟪ unit⟫. ($
- 2011⏎⏎Black Hole⏎⏎A black hole is⟪ a⟫ region of
-  institution with a 2 week history of chills⟪ and⟫ non-product
- ep news tower. but looks like someone already is⟪ here⟫. It
-  best time to take?⏎⏎Is there a website to⟪ advise⟫ you when
- )⏎⏎I will find a way⏎To get to⟪ you⟫ some day
-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
-  14 May 1948, American President Truman⟪ extended⟫ recognition to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  January 19, 2013⏎⏎⟦Filed⟧  →  ⟪K⟫ur  (0.91, h8)
- The introduction of what is for all intents⟦ and⟧  →   introduction of what is for all⟪ intents⟫ and  (0.97, h8)
-  he was five. But our sources ⏎⟦     ⟧  →  ample over.⏎     Zack',⟪ when⟫ asked  (0.17, h8)
- accountants.com/what-is-backcasting⟦-and⟧  →  pakaccountants.com/what⟪-is⟫-back  (0.29, h8)
-  suffer anymore humiliation or pain. You wont⟦ have⟧  →   off right here and you wont⟪ have⟫ to  (0.11, h8)
- , a further withdrawal headache develops, and⟦ so⟧  →   further withdrawal headache develops, and⟪ so⟫ on  (0.30, h8)

#### L9 kv4 c20 (head h9) — work 0.017, rate 0.384 | cos(k, init)=0.56, cos(q, init)=0.59, cos(k, q)=-0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  embraced ·  showcased ·  incorporation ·  embraces ·  incorporating ·  deploying ·  incorporated ·  incorporate  *(init:  propelled ·  launching ·  acquiring ·  acquired ·  launched)*
- `key S_z`:  surrendered ·  shaped ·  apologise ·  complying ·  revert ·  scramble ·  prepend ·  settling  *(init:  acquired ·  booked · .consume ·  laying ·  propelled)*
- `key R`: /read · /release · /create · /edit · /rec · /rem · enance · (ed  *(init: /cop · /store · lists · /man ·  into)*
- `key R_z`: /read · /create · /release · /rec · /edit · ся · enance · /get  *(init: /man · lists · /cop · /store · /prom)*
- `query S`:  successfully ·  purposely ·  hastily ·  actually ·  constantly ·  properly ·  whim ·  gladly  *(init: Carol ·  Sher · Leon · Blank ·  Carl)*
- `query S_z`: Successfully · 所 ·  hastily ·  Automatically ·  mieux ·  successfully ·  SHOULD ·  properly  *(init:  LSB ·  Sher · Blank ·  Scalars ·  Krish)*
- `query R`:  read ·  actually ·  getting ·  filling ·  making ·  encrypt ·  being ·  provision  *(init:  manufacture ·  making ·  actually ·  being ·  cheated)*
- `query R_z`:  read ·  getting ·  encrypt ·  impart ·  get ·  decom ·  invo ·  actually  *(init:  making ·  manufacture ·  uploading ·  cheated ·  being)*

**Top keys:**

- ". ⏎⏎Two guys from the Dallas area cof⟪ounded⟫ a company
-  human weaknesses. The modus operandi was to⟪ establish⟫ relationships with
- ⏎    Look at the center of the flowers to⟪ identify⟫ lilies
-  climate in which they live, the Luna Moths⟪ produce⟫ differing numbers
-  ⏎      And so it is, that we have⟪ unveiled⟫ the power
- ” (1) (they are), but to⟪ define⟫ the degree
-  collection of heat mortality figures to date. The researchers⟪ sourced⟫ data from
-  trading model? If yes it makes no sense to⟪ incorporate⟫ price intelligence

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  emotional response within your chart you must weigh⟦ and⟧  →   response within your chart you must⟪ weigh⟫ and  (0.83, h8)
-  pioneer societies; and both are still absorbing⟦ and⟧  →   societies; and both are still⟪ absorbing⟫ and  (0.80, h8)
-  think about having no trained professionals to “⟦maint⟧  →   prevention and detection and authorized to⟪ maintain⟫ the  (0.78, h9)
-  as a “warrior nation” and⟦ routinely⟧  →  keepers.” Now Prime Minister Harper⟪ describes⟫ Canada  (0.72, h8)
- , we experience the emotions as we perceive⟦ and⟧  →   we experience the emotions as we⟪ perceive⟫ and  (0.67, h8)
- born from above." Two, we often⟦ mis⟧  →   I understand that the original Greek⟪ renders⟫ the  (0.23, h9)

### L9 kv5

#### L9 kv5 c6 (head h10) — work 0.084, rate 0.457 | cos(k, init)=0.52, cos(q, init)=0.91, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · ierrez · ANTE · ени · 수 · """\r\n\r\n · "}\n\n ·  -*-\n  *(init: ()))\n\n · .The · })\r\n\r\n · ])\n\n · '))\n\n)*
- `key S_z`: ierrez · ени · 수 · USE · chts · ANTE · ufe ·                          *(init: -the · .The · /The · -The · :The)*
- `key R`: ses · oreach · acci · ocratic ·  reason ·  my · oret ·  same  *(init: oret · ses ·  aforementioned · oretical ·  slightest)*
- `key R_z`: acci ·  meu ·  ]) · oreach ·  masking · ses · rottle ·  $$$  *(init:  aforementioned · oret ·  slightest · ses ·  foregoing)*
- `query S`:  freaking ·  hopefully ·  abound ·  arguably ·  supposedly ·  understandably ·  largely ·  squarely  *(init:  freaking ·  abound ·  squarely ·  hopefully ·  arguably)*
- `query S_z`:  whim ·  supposedly ·  eer ·  hustle ·  Bedrooms ·  hometown ·  oasis ·  itching  *(init:  langue ·  indiscrim ·  oasis ·  Zika ·  \u200b\u200b)*
- `query R`:  at ·  a ·  using ·  favorite ·  both ·  the ·  our ·  flash  *(init:  Spot ·  a ·  the ·  spot ·  living)*
- `query R_z`:  at ·  Florida ·  Str ·  a ·  the ·  using ·  both ·  ***  *(init:  a ·  the ·  Spot ·  *** ·  Str)*

**Top keys:**

-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
- , it is unlikely you would die from it.⟪ The⟫ general consensus
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  desserts," Tristano says. "Overall,⟪ the⟫ willingness of
- ? Look for a prolonged Saturn transit. Despite having⟪ the⟫ interpretation from

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  for nuclear pore complex biogenesis in S⟦.⟧  →  ⟪•⟫ E  (0.90, h10)
-  Mass Market Paperback⏎Number of Pages :⟦ ⟧  →  ⟪Read⟫ The  (0.92, h10)
- eyray's Bar⏎Prev 1⟦ ⟧  →  ⟪Hell⟫'s  (0.97, h10)
-  luna⏎(Linnaeus,⟦ ⟧  →  ⟪Act⟫ias  (0.87, h10)
-  loss.⏎⏎share¦improve this question⟦⏎⏎⟧  →  ⟪Take⟫ the  (0.95, h10)
-  gain 20%?⏎⏎⏎⏎⏎⏎⏎One litre⟦ of⟧  →  ⟪A⟫pt  (0.94, h10)

#### L9 kv5 c74 (head h11) — work 0.016, rate 0.496 | cos(k, init)=0.02, cos(q, init)=0.26, cos(k, q)=-0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  largely ·  hopefully ·  squarely ·  arguably ·  today ·  fundamentally ·  mundane ·  understandably  *(init:  Netherlands ·  ACLU ·  Cavs ·  Northeast · WAIT)*
- `key S_z`:  mundane ·  moistur ·  marching ·  cleanly ·  caucus ·  aujourd ·  soaking ·  freaking  *(init: WAIT · iscrim · ispens ·  Netherlands ·  Indies)*
- `key R`: ...\n\n\n · vant · ule · anos · addy · /class · izar · olver  *(init:  ones · ее ·  taraf ·  members ·  itself)*
- `key R_z`: vsp · ...\n\n\n · ule · 945 · olver · anos · izar · stack  *(init: _FRONT ·  members · ее · members ·  Members)*
- `query S`: """\r\n\r\n · ')\r\n\r\n · '))\n\n · ()))\n\n · """\n\n\n · '))\n\n\n · """\n\n · """\n  *(init: ()))\n\n · """\r\n\r\n · )]\n\n · '))\n\n · ))\n\n)*
- `query S_z`: """\n · ."""\n · ()")\n · """\n\n\n · """\r\n\r\n · """\r\n · />.\n\n · '''\r\n  *(init: :The · .The · "The · /The · >The)*
- `query R`: iswa · -Day ·  dac · anel · owa · OU · -san ·  scand  *(init:  slightest · oretical · ses ·  latter ·  smallest)*
- `query R_z`:  dac · iswa · _da ·  Ré · -san · fsp · OU · owa  *(init:  slightest ·  gente ·  smallest · oretical · amentals)*

**Top keys:**

-  Each location features a schedule and score board that showcase⟪ local⟫ high school
-  the background: All the references make clear that a⟪ woman⟫ had an
-  the rate at which intense summer heat brought on by⟪ human⟫-induced climate
-  Editor: Gupta et al. raise important issues regarding⟪ molecular⟫ profiling as
-  to another Server running Windows Server 2003 on⟪ my⟫ network.
-  compilers, aside from QB. It allowed ⏎     ⟪ variables⟫ to equal
- ’s perspective determines how they view the world. The⟪ speaker⟫ or writer
-  on the use of egg whites in cocktail recipes⏎⏎⟪Raw⟫ eggs are

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a short (ish) blog post.⟦ Also⟧  →  ?⏎⏎⏎Of course it would be⟪ easy⟫ to  (0.98, h11)
- ¦improve this question⏎⏎9 Answers⟦ ⟧  →  improve this question⏎⏎9⟪ Answers⟫   (0.55, h10)
-  another , without any data loss.⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.60, h11)
- The introduction of what is for all intents⟦ and⟧  →   introduction of what is for all⟪ intents⟫ and  (0.80, h11)
-  balance me out?⏎no reactions⏎⏎comments⟦ (⟧  →  ⟪S⟫oya  (0.47, h11)
-  ⏎      IT. YES! ADDICT⟦ED⟧  →  , but he WAS ADDICT⟪ED⟫ TO  (0.30, h11)

#### L9 kv5 c19 (head h10) — work 0.015, rate 0.447 | cos(k, init)=0.53, cos(q, init)=0.76, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  Cyber · Music ·  Sports · Tra · LAN · Football ·  sports · Camp  *(init:  transportation ·  Transportation ·  entertainment ·  telecommunications ·  religious)*
- `key S_z`: _topics · .Java · UGC · Tra ·  Jame · LAN · :System ·  SPORT  *(init: -radio · communications ·  Transportation · editing ·  entertainment)*
- `key R`:  traditionally ·  notoriously ·  personals ·  Basics ·  fundamentals · -related · ocalypse ·  typically  *(init: bers · ilit ·  output · related · -intensive)*
- `key R_z`:  traditionally ·  ohne ·  notoriously ·  Basics · .forms · ocalypse ·  encompasses ·  evolves  *(init: -intensive ·  enthusiasts ·  output ·  GRID · bers)*
- `query S`:  traditional ·  freaking ·  traditionally ·  mainstream ·  essential · essential ·  civilian · traditional  *(init:  traditional ·  civilian ·  medieval · ieval ·  professional)*
- `query S_z`: essential · ieval ·  Enemies ·  traditional · commercial · ersistent ·  essential ·  Traditional  *(init: ieval · -transitional ·  civilian ·  Medieval ·  medieval)*
- `query R`:  […] ·  cannabis · […] ·  radio · ero ·  terrorism ·  fie ·  Cannabis  *(init:  radio · арт ·  […] ·  filmm · ero)*
- `query R_z`:  cannabis ·  […] · […] ·  terrorism ·  ASP ·  Cannabis ·  fie ·  Martial  *(init:  radio ·  filmm · арт · ero ·  […])*

**Top keys:**

-  arrival of Christmas and never really delivering, with higher⟪ education⟫ experiencing it
-  Enlightenment⏎Paramis · Meditation⏎⏎Buddh⟪ism⟫ by Region
- ol, probably ease the pain in more people with⟪ headaches⟫.⏎However
-  of militarism. Until recently, the Canadian Armed⟪ Forces⟫ was popular
- ⏎⏎Jim Fisher (CSP Daily News / Convenience⟪ Stores⟫)⏎⏎Jim
- ⏎⏎As 2018 draws to a close,⟪ cybersecurity⟫ breaches continued
- . The discovery of neutron stars sparked interest in grav⟪itation⟫ally collapsed
- . Sorry. Total trash, rubbish, refuse and⟪ hockey⟫ excrement

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  continue with normal activities if you have a⟦ tension⟧  →   (the other common type of⟪ headache⟫ that  (0.53, h10)
-  of not knowing your time and space in⟦ pro⟧  →   trash, rubbish, refuse and⟪ hockey⟫ ex  (0.39, h10)
- uddhism by Region⏎⏎Schools⟦ of⟧  →   · Meditation⏎⏎Buddh⟪ism⟫ by  (0.42, h10)
- , I will recommend using PEAR's⟦ Net⟧  →   be done so easily with ANY⟪ imap⟫ client  (0.32, h10)
-  gaping wound untouched. A strategic initiative for⟦ e⟧  →   never really delivering, with higher⟪ education⟫ experiencing  (0.72, h10)
-  news, information about every type of species⟦ of⟧  →   wild-caught fish. While⟪ fish⟫ farming  (0.24, h10)

#### L9 kv5 c121 (head h11) — work 0.014, rate 0.445 | cos(k, init)=0.72, cos(q, init)=0.82, cos(k, q)=+0.50

**Lens reads (trained; init in parentheses):**

- `key S`:  campus ·  city ·  town ·  lake ·  storefront · -site ·  sites ·  site  *(init:  Park ·  park ·  parks · Park ·  Garden)*
- `key S_z`: -site ·  Lake · iseum ·  malls · site · -room ·  airport · Lake  *(init:  park ·  Park ·  parks · Park · -yard)*
- `key R`:  locations ·  location ·  sites ·  Located ·  located ·  vicinity ·  where · where  *(init:  area ·  where · where ·  location ·  located)*
- `key R_z`:  locations ·  location ·  sites ·  located · sites ·  Located ·  Locations ·  situated  *(init:  located ·  location ·  area ·  Located ·  overlooking)*
- `query S`:  venues ·  located ·  locations ·  venue ·  sites · -local ·  city ·  regions  *(init:  malls ·  Rooms ·  rooms ·  Campus ·  hectares)*
- `query S_z`: -local ·  venues ·  located ·  Located ·  acres ·  Regions ·  locations ·  hectares  *(init: =root · _place ·  Haus ·  malls ·  Rooms)*
- `query R`:  sites ·  locations ·  location ·  site ·  headquarters · locations ·  Sites · sites  *(init:  locations ·  location ·  Location ·  sites · locations)*
- `query R_z`:  sites ·  locations ·  location ·  site · sites ·  Sites · Sites ·  Locations  *(init:  locations ·  location ·  sites ·  LOCATION ·  Locations)*

**Top keys:**

-  I know. Everyone is living together at Fraser's⟪ Ridge⟫. Jamie
-  another Server running Windows Server 2003 on my⟪ network⟫. But
- ian’ contractors. The Palanquero air⟪ base⟫ will support
-  my clothes, and I head towards Fureai⟪ Park⟫.⏎⏎Confirm
-  Maybe if she could find another way to the first⟪ floor⟫. Where
- ⏎⏎I lugged the two items back to my⟪ office⟫, to
-  act, walking on a tightrope between two⟪ buildings⟫ in a
- ard⏎⏎You hear someone prying at your front⟪ door⟫. They

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  map for ten minutes, I arrive at⟦ Depart⟧  →  , please head towards Departure⟪ Ward⟫   (0.48, h11)
-  line from Port au Prince to⟦ Cap⟧  →   line from Port au ⟪Prince⟫ to  (0.46, h11)
-  Opener at the wonderful venue Gas Monkey⟦ Live⟧  →   Season Opener at the wonderful⟪ venue⟫ Gas  (0.36, h11)
-  to act on their feelings. Both live⟦ at⟧  →   a Montreal choir room at Muse⟪,⟫ an  (0.53, h10)
-  zone is the somatosensory cortex⟦;⟧  →  . The ante- rior⟪ zone⟫ is  (0.31, h11)
- . Everyone is living together at Fraser's⟦ Ridge⟧  →   is living together at Fraser's⟪ Ridge⟫.  (0.66, h11)

### L9 kv6

#### L9 kv6 c0 (head h13) — work 0.130, rate 0.412 | cos(k, init)=0.28, cos(q, init)=0.39, cos(k, q)=-0.07

**Lens reads (trained; init in parentheses):**

- `key S`: )'],\n · ']], · "},\n · \']", · )))), · ])), · ']},\n · %"),\n  *(init: )\n\n\n\n\n · )\n\n\n\n · )\n\n\n\n\n\n · ]\n\n\n\n · )\n\n\n\n\n\n\n\n)*
- `key S_z`: \']", · ']], · ;", · ')), · __', · }", · ()], ·  -*-\n  *(init: \n\n\n\n\n\n\n\n\n · .*;\n\n · )\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n\n\n · .\n\n\n\n)*
- `key R`:  therefore · \']", ·  fortunately · etheless · agini ·  kidding · akening ·  importantly  *(init: onium · /apis · protein · chy · ysz)*
- `key R_z`: Mot ·  Mot · etheless · ________________________________________________________________ · mot · \']", ·  therefore · ":"/  *(init: onium · protein · /apis · Scr · ysz)*
- `query S`:  abound ·  vastly ·  ostensibly ·  largely ·  supposedly ·  decidedly ·  arguably ·  hopefully  *(init:  imminent ·  abound ·  eclectic ·  looming ·  pinnacle)*
- `query S_z`:  atroc ·  ostensibly ·  predomin ·  decidedly ·  egreg ·  thereof ·  indiscrim ·  actively  *(init:  complet ·  culmination ·  epit ·  climax ·  imminent)*
- `query R`:  only ·  living ·  to · fully ·  over · accom ·  dec ·  contin  *(init: iore ·  and · ante ·   ·  Fig)*
- `query R_z`:  to ·  only · fully · accom ·  completely ·  contin ·  over ·  Geoffrey  *(init:  and · ante · What ·  Secondly · Fig)*

**Top keys:**

- ues a decentralization of such volume through blockchain technology⟪.⏎⏎⟫To see
- ash injury) without direct external trauma to the head⟪.⟫ Many brain
-  venue Gas Monkey Live and put on an outstanding performance⟪.⟫ The same
-  to any more risk than regular day-to-day living⟪.⏎⏎⟫Now that
-  and make sure we remain sustainable in the long term⟪.”⏎⏎⟫He touted
-  the lowest-rated defensive right fielders in the game⟪.⟫ Moving forward
-  to manipulate their mobile device like a traditional TV remote⟪.⏎⏎⟫"Youtube
-  US forces to operate from bases in the two countries⟪.⏎⏎⟫Venez

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  express or implied, is given in connection⟦ with⟧  →  ⟪Learn⟫ About  (0.95, h13)
-  work showed black holes were a generic prediction⟦ of⟧  →  ⟪Saturday⟫,  (0.84, h13)
-  on the social behavior of squirrel monkeys with⟦ frontal⟧  →  ⟪Gain⟫ up  (0.92, h13)
-  2 week history of chills and⟦ non⟧  →  ⟪This⟫   (0.97, h13)
-  about climate change or adapt, said Ana⟦ V⟧  →  ⟪New⟫ Research  (0.92, h13)
-  Donald Trump moved to launch long-promised⟦ punitive⟧  →  ⟪﻿⟫Us  (0.82, h13)

#### L9 kv6 c73 (head h13) — work 0.128, rate 0.542 | cos(k, init)=0.32, cos(q, init)=0.47, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`: _HEADERS · ()))\n\n · _estimators · .generated · _THREADS · éné · ierrez · SendMessage  *(init: ()))\n\n · "\n\n\n · '))\n\n\n ·  )\r\n\r\n · ):\r\n\r\n)*
- `key S_z`: ories · USE · ierrez · _runner · _HEADERS · URNS · _THREADS · .Engine  *(init: clude · avors · trieve · ller · érieur)*
- `key R`: -off · off · auce · ivel ·  off ·  vill · är ·  Ab  *(init: ients · iente · rase · ugin · ponent)*
- `key R_z`: -off ·  Capcom · ,:,: · ui · ivel ·  spindle · .isActive ·  vill  *(init: rase · ponent · iente ·  icy ·  safety)*
- `query S`:  freaking ·  vastly ·  largely ·  abound ·  understandably ·  glorious ·  tourist ·  supposedly  *(init:  viewpoint ·  vagina ·  tourist ·  streets ·  vibe)*
- `query S_z`:  healer ·  cavern ·  nervous ·  gleich ·  savoir ·  Inflate ·  spiel ·  earnest  *(init:  vagina ·  voz · .skin ·  Sabb ·  Sheikh)*
- `query R`:  just ·  actually ·  directly · , ·  whatever ·  home ·  also ·  personal  *(init:  herself ·  indirectly ·  alive ·  implicitly ·  Passive)*
- `query R_z`:  just ·  actually ·  directly ·  automatically ·  adjud · ulfilled ·  whatever · ,  *(init:  implicitly ·  indirectly ·  Passive · IV ·  IV)*

**Top keys:**

- , it is probably best to see how you get⟪ on⟫ with par
- pour. Ensure that all artwork occupations end not long⟪ before⟫ it begins
- Imap library too but if you have a control⟪ over⟫ your server
-  disrupted under the Uranus transit. Therefore a Jupiter⟪ transit⟫ can bring
- ier's problems, and that could mean a position⟪ change⟫ to left
-  devoted to it, and we know, yes we⟪ know⟫, that
-  '13 at 12:42⏎never heard⟪ of⟫ the term
- Serotonin imbalance⏎Leucine, histidine⟪ imbalance⟫⏎Inter

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ators or this website. Without limitation,⟦ no⟧  →  ⟪Learn⟫ About  (0.93, h13)
-  Available For Download⏎Last checked : ⟦21⟧  →  ⟪Read⟫ The  (0.93, h13)
- ." Trump's foreign policy, if there⟦ is⟧  →  ⟪﻿⟫Us  (0.92, h13)
- :⏎⏎“If a nation expects to be ignorant⟦ and⟧  →  ⟪Tag⟫ Archives  (0.89, h13)
-  And let me just tell you it was⟦ well⟧  →  ⟪Wednesday⟫,  (0.92, h13)
-  Sutras⏎Vinaya · Ab⟦hid⟧  →  ⟪Psych⟫ology  (0.85, h13)

#### L9 kv6 c103 (head h13) — work 0.032, rate 0.453 | cos(k, init)=0.04, cos(q, init)=0.45, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`:  squarely ·  duly ·  largely ·  fundamentally ·  desperately ·  officially ·  purely ·  today  *(init: )?\n · })\r\n · },\n · });\n · '};\n)*
- `key S_z`: &amp · &nbsp · &gt · &lt · vertis ·  tant ·  plag · 】【  *(init: prefs ·  scn · '? · ussy · ?',\n)*
- `key R`: terra ·  \n · &# ·  &# · UTOR ·  [...]\n\n · <br · <!--  *(init: getting · ban · kest ·  lineup · ."+)*
- `key R_z`: <br · <!-- ·  sulfur · <hr · FO · UTOR ·  Waterproof · <p  *(init: getting ·  lineup · Poly ·  banda · ."+)*
- `query S`: """\r\n\r\n · """\n\n · }")\n\n · '))\n\n\n · ')\r\n\r\n ·  })\n\n\n · }"\n\n · ])\r\n\r\n  *(init: })\n\n\n · '))\n\n\n · """\n\n\n · ')\n\n\n · ()))\n\n)*
- `query S_z`: import · """\n\n · """\r\n\r\n · """\n · }")\n\n · }"\n\n · '))\n\n\n · '''\r\n  *(init: Config · Cookie · const · Cat ·  CONFIG)*
- `query R`: cuts · inode · iode ·  Ladies ·  sist · inbox ·  Heb · oice  *(init: IDEO · ól · PS · sect · duce)*
- `query R_z`: cuts · inode ·  Ladies · iode ·  IO ·  Heb · indrome ·  sist  *(init: duce · "} · IDEO · sect · pose)*

**Top keys:**

-  institution with a 2 week history of chills⟪ and⟫ non-product
- Information on the use of egg whites in cocktail recipes⟪⏎⏎⟫Raw eggs
-  human-induced climate change is killing humans around the world⟪.⏎⏎⟫More than
- You hear someone prying at your front door.⟪ They⟫ are trying
-  from which nothing, not even light, can escape⟪.⟫ The theory
- % of the population though most stones are asymptomatic⟪.⟫ Most stones
- The poor you will always have with you ... "⟪ --⟫ Matthew 
-  accidents are a leading cause of head and brain injuries⟪.⟫ Brain injury

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  symptoms of stones, will vary from individual⟦ to⟧  →  ⟪Select⟫ Page  (0.94, h13)
-  soy balance me out?⏎no reactions⏎⏎⟦comments⟧  →  ⟪S⟫oya  (0.99, h13)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.75, h13)
-  or the brain undergoes a sudden acceleration⟦/de⟧  →  ⟪Brain⟫ Injury  (0.80, h13)
-  on game writing on Wednesday, yet Chuck⟦ Wend⟧  →  ⟪Pred⟫ator  (0.98, h12)
- ED TO ⏎      IT. YES!⟦ ADD⟧  →   but he WAS ADDICTED⟪ TO⟫ ⏎  (0.43, h13)

#### L9 kv6 c34 (head h13) — work 0.027, rate 0.458 | cos(k, init)=0.13, cos(q, init)=-0.01, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`:  largely ·  ultimately ·  albeit ·  primarily ·  particularly ·  hopefully ·  probably ·  perhaps  *(init: )))\n\n\n · )\n\n\n\n\n · )\n\n\n\n\n\n · })\n\n\n · )\n\n\n\n)*
- `key S_z`:  particularly ·  likewise · particularly · \xa0\xa0 ·  albeit · -wise ·  likely ·  \u200b\u200b  *(init: ??\n\n · "/>\n\n · \n\n\n\n\n\n\n\n\n\n\n\n · )\n\n\n\n\n\n\n\n · `\r\n)*
- `key R`: &# · ’: · sie · &quot · sl · )” · rika · \\u  *(init: aky ·  ↑ · arus · hay · reas)*
- `key R_z`: sie · sl · atemala · ’: · npos · &S · \\u · ;s  *(init:  ↑ · protein · aky ·  ↓ ·  Re)*
- `query S`:  understandably ·  purposely ·  elsewhere ·  abound ·  wisely ·  largely ·  wildly ·  hopefully  *(init: Gre · })\n\n\n · __)\n\n\n · '))\n\n\n · ')\n\n\n)*
- `query S_z`:  wasn ·  unaware ·  others ·  wisely ·  umbrella ·  purposely ·  aren · -lite  *(init: dc · _shutdown · `\\ · _decode ·  DC)*
- `query R`: &amp · ’s · Fragment · 页 ·  traps ·  thinking · .ly ·  along  *(init: onde · hang · 2 · bbe · where)*
- `query R_z`: 页 · Fragment ·  Esp ·  traps ·  Additionally · .some · igious ·  appeals  *(init: "H · Where · hang · .enabled · HOOK)*

**Top keys:**

-  meals. The size and number, as well as⟪,⟫ symptoms of
-  fits into the equation.⏎⏎That said, there are⟪ a⟫ few MAP
- ousse and meringues were also victims. But⟪,⟫ it doesn
-  The handle was warm, but not hot, so⟪ she⟫ opened the
-  day, you could hardly do it now. But⟪,⟫ when he
-  to mid-size enterprises are still vulnerable. There remains⟪ the⟫ difficulty in
-  could be used as a desktop. A lot of⟪ the⟫ TV consoles
-  by, and appeals to, passion.⏎⏎To highlight⟪ the⟫ importance of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  person- al and social consequences. CHAPTER⟦ ⟧  →  ⟪Gain⟫ up  (0.97, h13)
-  FRFI 211 Oct / Nov ⟦200⟧  →  ⟪Col⟫omb  (0.96, h13)
-   chrisaycock Jan 15⟦ '⟧  →  ⟪Take⟫ the  (0.82, h13)
- , activity and the chance to play⏎⏎⟦566⟧  →  ⟪Say⟫ it  (0.98, h13)
-  gate 53 A/B⏎    ⟦500⟧  →  ⟪•⟫ E  (0.94, h13)
-  571 Guillermo Furniture Store Concepts Paper⟦ Son⟧  →  ⟪Gu⟫ill  (0.95, h13)

### L9 kv7

#### L9 kv7 c106 (head h15) — work 0.024, rate 0.424 | cos(k, init)=0.40, cos(q, init)=0.61, cos(k, q)=-0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  the ·  an ·  a · \tthe · the · -the ·  their ·  THE  *(init:  the ·  The · The · \tThe · the)*
- `key S_z`:  an · ’ ·  a ·  their · ance · ' · pare · ewis  *(init:  the · the ·  The · The · \tThe)*
- `key R`: ses · ser ·  ensuing · )# ·  slightest ·  seri ·  same · zer  *(init: edException ·  previously · annel · oret · ook)*
- `key R_z`: _cnt · ser ·  Mech · zer · )# ·  seri · .# · blk  *(init:  previously · ARK · OH ·  perfectly ·  examined)*
- `query S`:  abound ·  vastly ·  startling ·  downright ·  thwart ·  sheer ·  wildly ·  arguably  *(init:  cleanly ·  abound ·  squarely ·  blatantly ·  mainstream)*
- `query S_z`:  spanking ·  thwart ·  Gdk ·  dint ·  unmistak ·  envis ·  Tow ·  Zot  *(init:  intertw ·  cleanly ·  fundament ·  corrobor ·  candid)*
- `query R`:  over ·   · , ·  w ·  " ·  followed ·  unofficial ·  yay  *(init:  over · , ·  almost · -over ·  `)*
- `query R_z`:  over ·  w · , ·  wr ·  yay · 有效 ·  " ·    *(init:  over ·  almost · , · -over ·  waved)*

**Top keys:**

-  way that I think it should be shifted. At⟪ the⟫ end of
-  metro Boston and not in metro New York. For⟪ the⟫ vast majority
-  nits to pick:⏎⏎  1. For⟪ the⟫ love of
- ” to make up for in leg height.⏎⏎In⟪ the⟫ desk and
-  up every now and then in forums.⏎⏎I suppose⟪ the⟫ claim that
-  desserts," Tristano says. "Overall,⟪ the⟫ willingness of
-  may behave as invasive species and spread disease.” While⟪ the⟫ fear of
-  and open data, which brought value and purpose to⟪ the⟫ data—

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- WIRE) -- 12/26⟦/⟧  →  ⟪Crow⟫dfunding  (0.89, h14)
-  Professor, updated September 29, ⟦201⟧  →  ⟪Communication⟫ and  (0.90, h14)
-  cerevisiae. eLIFE.⟦ ⟧  →  ⟪•⟫ E  (0.87, h14)
- ies!⏎⏎⏎Saturday, November 8,⟦ ⟧  →  ⟪This⟫ blog  (0.87, h14)
-  (Redirected from Luna moth)⏎⟦Jump⟧  →  ⟪Act⟫ias  (0.80, h14)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.67, h14)

#### L9 kv7 c28 (head h14) — work 0.021, rate 0.429 | cos(k, init)=0.71, cos(q, init)=0.85, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`: Canada · atemala · Australia ·  Colleges · China · Russian ·  Jamaica · SMS  *(init:  Germany ·  Greece ·  Russia · Germany ·  Argentina)*
- `key S_z`: Canada · ISMATCH · Unicode · SMS · China · atemala · irtschaft · .jquery  *(init:  Greece ·  Germany · Germany ·  Argentina ·  Austria)*
- `key R`: mens · -owned · -based · -aff · nick · /L · mers ·  itself  *(init: pedia · agna ·  itself · -born · sei)*
- `key R_z`: mens · -based · -owned ·  Renaissance · Fair · -aff · pedia ·  Fair  *(init: pedia · Fair · sei · omens · -born)*
- `query S`:  rampant ·  clientele ·  mainstream ·  flurry ·  interiors ·  primarily ·  predominantly ·  whims  *(init:  directives ·  suites ·  shards ·  clientele ·  translators)*
- `query S_z`:  rehears ·  prere ·  translators ·  extern ·  euch · 电 · .cls ·  Pres  *(init:  rehears ·  translators ·  directives ·  suites ·  shards)*
- `query R`:  stride · ensure · zee · undi ·  realised · dra · invalidate ·  dra  *(init: achen · asp ·  judgement · ault ·  Line)*
- `query R_z`:  stride · ensure ·  BC · invalidate · wcs · dra · zee · .adjust  *(init:  raj ·  judgement ·  Preservation · achen · ensure)*

**Top keys:**

-  primarily in budding ye⟪ast⟫ and 
- iding," comprises a suite, type or style of⟪ Buddhist⟫ meditation or
-  to build a team that is meant for vintage-era⟪ hockey⟫. What
-  is to Hilary Duff.⏎⏎The Calgary Kingston⟪ hockey⟫ phenom
-  military base in Ecuador from 18 September, the⟪ US⟫ has re
-  the enthusiastic support of the Saskatchewan government, the Canadian⟪ military⟫ is partnering
-  is a benign hyperplasia of the breasts in⟪ men⟫. This
-  I firmly believe that “Ayiti kapab”,⟪ Hait⟫ians can

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- unts each man that laces up those⟦ sk⟧  →   turns into a real ugly-looking⟪ hockey⟫ player  (0.49, h14)
-  nuclear pore complex biogenesis in S.⟦ cere⟧  →   budding ye⟪ast⟫ and  (0.29, h14)
-  are “maintained by NOAA Fisheries,⟦ the⟧  →   are “maintained by NOAA⟪ Fisheries⟫,  (0.53, h15)
- , a close ally of the Conservative government⟦ in⟧  →   military recruitment campaign as part of⟪ Saskatchewan⟫’s  (0.19, h15)
- -18 hockey team that's headed over⟦ to⟧  →   night during a feature on the⟪ Canadian⟫ under  (0.26, h15)
-  Fix Version/s: 0.14⟦.⟧  →   image for project: 'H⟪adoop⟫ Common  (0.40, h14)

#### L9 kv7 c108 (head h14) — work 0.016, rate 0.489 | cos(k, init)=0.27, cos(q, init)=0.25, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  homeland ·  Phill ·  entrepreneurial · &gt · .atom ·  inkl · 』 · __  *(init:  recently ·  solely ·  currently ·  newly ·  owner)*
- `key S_z`: .atom ·  Phill · /activity · __ · 』 · &gt · ¦[ ·  plag  *(init:  marriage ·  Hire ·  Valentine ·  lodged ·  Christ)*
- `key R`: soever · its ·  its · ptime · `\n · ?\n\n\n\n · ewidth · wap  *(init:  owner ·  mutil · itures · iture ·  ownership)*
- `key R_z`: `t · idend ·  SALE · <p · \tn ·  player · Player ·  dun  *(init:  robbed ·  mutil ·  deprived ·  owner ·  ownership)*
- `query S`: """\r\n\r\n · /\n\n\n · """\n\n\n · ?\n\n\n\n\n\n · ")\n\n\n · '))\n\n\n · """\n\n · "\r\n\r\n\r\n  *(init: 986 · had ·  Cobb · ABS · 937)*
- `query S_z`: /\n\n\n ·  -*-\n · """\n\n\n · import · "];\n · ,'% · ?\n\n\n\n\n\n · """\r\n\r\n  *(init: _today · had ·  Cobb · ABL · =https)*
- `query R`: ervo · xit ·  himself · cut ·  menace · OSC · urr ·  society  *(init:  matrimon ·  imbalance ·  fian · fect · .Model)*
- `query R_z`: ervo · OSC ·  menace ·  Г · Static ·  WX · .Clone · cut  *(init:  imbalance · .Model ·  matrimon ·  mortgages · PLICATE)*

**Top keys:**

-  ×⏎⏎I do know how to connect remotely to⟪ another⟫ Server running
- The cost of 15 kgs. of sugar⟪ is⟫ Rs.
- Part of a series on⏎⏎⏎Buddhism⟪ and⟫ psychology⏎
-  hack⏎⏎⏎⏎  • IKEA LACK TV unit⟪.⟫ ($50
-  at your front door. They are trying to break⟪ into⟫ your house
- 9⏎⏎Expelled from its Manta military base⟪ in⟫ Ecuador from
-  institution with a 2 week history of chills⟪ and⟫ non-product
- , American President Truman extended recognition to the new state⟪,⟫ the beginning

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- The introduction of what is for all intents⟦ and⟧  →   introduction of what is for all⟪ intents⟫ and  (0.73, h14)
-  Roofing materials are extravagant not neglecting⟦ to⟧  →   Roofing materials are extravagant not⟪ neglect⟫ing  (0.39, h14)
-  T A U R A N T D⟦ E⟧  →  Restaurant Development⟪ &⟫ Design  (0.45, h14)
- ¦improve this question⏎⏎9 Answers⟦ ⟧  →  ⟪Take⟫ the  (0.24, h14)
- 1 overall draft choice should slide off like⟦ water⟧  →  1 overall draft choice should slide⟪ off⟫ like  (0.40, h14)
-  on all sectors, and from Presearch⟦ purs⟧  →   sectors, and from Presearch⟪ purs⟫ues  (0.94, h14)

#### L9 kv7 c12 (head h14) — work 0.015, rate 0.429 | cos(k, init)=0.59, cos(q, init)=0.75, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`: \n\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n\n\n · \n\n\n\n\n · }\n\n\n\n · )\n\n\n\n\n ·  }\n\n\n\n · \n\n\n\n\n\n\n\n\n\n\n\n\n\n  *(init: ...\n\n\n\n\n\n ·  ...\n\n · -----------\n\n · .\n\n\n\n\n\n\n\n\n\n\n\n · ,...\n\n)*
- `key S_z`: .\n\n\n\n\n\n\n\n\n\n\n\n · Contrib · \n\n\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n · arih · \n\n\n\n\n  *(init: _download ·  Download · .xhtml · "?>\n · 下载)*
- `key R`:  permalink · PEC · CED · ē ·  *\n\n · rex · ONT · motion  *(init: \xa0\xa0 · ATOM ·  \xa0 ·  anytime · \xa0\n)*
- `key R_z`: ē · PEC ·  FileInfo ·  *\n\n · CED ·  CCC ·  enumerated · motion  *(init: ATOM ·  crusher ·  MEDIA · waves · .learning)*
- `query S`:  thrive ·  thriving ·  herein ·  mainly · ™ ·  today ·  usted ·  mainland  *(init:  mainly ·  mostly ·  novelty ·  thrive · ™)*
- `query S_z`: 요 ·  mois · iyor ·  daar · &nbsp · atr ·  ais ·  Elemental  *(init: (tm · &nbsp · ™ · \u200e ·  novelty)*
- `query R`:  Source ·  featured ·  source ·  Features · gra · \xa0\n ·  Contact ·  ...)\n  *(init: \xa0\n · \xa0 ·  Grave ·  FEATURE ·  Feature)*
- `query R_z`:  Features ·  featured ·  ifstream ·  SOURCE ·  dav ·  Source · HB · Features  *(init:  FEATURE ·  Grave · FEATURE ·  ". · Feature)*

**Top keys:**

- cherichia coli Cluster Evaluation⏎⏎Cite This⟪ Article⟫⏎⏎⏎Highlight
-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
- this wiki⏎Add New Page⏎Add New Page⟪ Talk⟫0⏎⏎⏎
- Filed under: Shiritsu Ebisu Chuugaku⟪ —⟫ solarblade
-  balance me out?⏎no reactions⏎⏎comments (7⟪)⏎⏎⟫  •
-  of November 1st 2015.⏎⏎All⟪ posts⟫ will be
-  without any data loss.⏎⏎share¦improve this⟪ question⟫⏎⏎2
-  at Albany, SUNY⏎Site Menu ▼⟪⏎⏎⟫Crimes

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- -forecasting/⏎⏎Other suggestions?⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.79, h14)
-  took clomid :) good luck x⏎⏎⟦ ⟧  →   soy balance me out?⏎no⟪ reactions⟫⏎⏎  (0.30, h14)
- , you'll find more options.⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.33, h14)
-  that Server.⏎⏎Thanks in advanced!!⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.74, h14)
- cuase of global FSNamesystem lock⟦⏎⏎⏎⏎⟧  →  Uploaded⟪ image⟫ for  (0.89, h14)
-  thank you, Indian Idol!⏎⏎⏎megan⟦ said⟧  →   November 02, 200⟪8⟫⏎⏎  (0.24, h14)

### L14 kv0

#### L14 kv0 c0 (head h0) — work 0.033, rate 0.472 | cos(k, init)=0.65, cos(q, init)=0.84, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`: """\n\n\n · '))\n\n\n · "\n\n\n · '])\n\n\n · ...\n\n\n\n\n\n · )\n\n\n\n\n\n · (resultado · .\n\n\n\n\n\n\n\n\n\n\n\n  *(init:  invalidated ·  innovations ·  deficiencies ·  DISCLAIMED ·  disruptions)*
- `key S_z`: .\n\n\n\n\n\n\n\n\n\n\n\n · .Static · _correction · '))\n\n\n · REFERENCES · abstractmethod · tensorflow · NoSuch  *(init:  DISCLAIMED · ruptions ·  liabilities ·  invalidated ·  dissatisfaction)*
- `key R`: /non · ness · -minded · -only · ity · -looking · /un · (er  *(init: ities · /non · ized · -looking · -minded)*
- `key R_z`: -minded · /non ·  IOS · -looking · ness · -only · /un · (er  *(init: /non · ities · ized · -minded · -looking)*
- `query S`:  freaking ·  basically ·  badass ·  purely ·  supposedly ·  whatsoever ·  abound ·  aka  *(init:  democratic ·  hugely ·  whatsoever ·  freaking ·  purely)*
- `query S_z`:  به ·  PDO · pgsql · ие · KHTML · quier ·  semua · そして  *(init: pgsql ·  oslo ·  sean ·  democratic · .foundation)*
- `query R`:  fresh ·  conditional ·  discrete ·  horizontal ·  vanilla ·  quantitative ·  categorical ·  technically  *(init:  quantitative · ouce ·  contemporary ·  european ·  modern)*
- `query R_z`:  vanilla ·  conditional ·  discrete ·  horizontal ·  technically ·  categorical ·  fresh ·  Horizontal  *(init:  quantitative · ouce ·  contemporary ·  european ·  Daniels)*

**Top keys:**

-  be really useful).⏎⏎I come to talk about the⟪ passive⟫ generation of
- ) work, A Brave New World, titled A⟪ Brave⟫ New World
-  widens.⏎Words appear on the screen.⏎⏎‘⟪Combat⟫ant No
-  component of the Canadian Army.”⏎⏎Currently the “Res⟪erve⟫ Co-op
-  CSP⏎⏎Jim Fisher (CSP Daily News /⟪ Convenience⟫ Stores)⏎⏎
-  they aren't public agencies, that makes them ...⏎⏎⟪Private⟫ Actors,
-  large-scale alternating current power production facilities let us encourage⟪ direct⟫ current-based
-  the symptoms, leaving the gaping wound untouched. A⟪ strategic⟫ initiative for

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you want to remote into.⏎⏎An even⟦ less⟧  →   on the network.⏎⏎A less⟪ secure⟫ option  (0.87, h0)
-  Seattle Seahawks.⏎⏎We said that the argument⟦ was⟧  →  , it's not exactly an⟪ insane⟫ argument  (0.75, h0)
-  bone in their body? ⏎⏎Without⟦ a⟧  →  ? Do these people have a⟪ rational⟫ bone  (0.56, h0)
-  favorite book now?)⏎Can't really pick⟦ a⟧  →  . Did you have a favorite⟪ childhood⟫ book  (0.39, h0)
-  run on AC too.⏎⏎I realized ⟦that⟧  →   realized was that, because⟪ regular⟫ homes  (0.50, h0)
-  to whom it is addressed, and non⟦-r⟧  →   are two kinds of propaganda —⟪ rational⟫ propaganda  (0.85, h0)

#### L14 kv0 c36 (head h0) — work 0.027, rate 0.467 | cos(k, init)=0.08, cos(q, init)=-0.01, cos(k, q)=+0.34

**Lens reads (trained; init in parentheses):**

- `key S`:  meticulous ·  pioneering ·  longstanding ·  captivating ·  burgeoning ·  ubiquitous ·  glamorous ·  overarching  *(init: oro · oso · oo · ño · Che)*
- `key S_z`:  dissatisfaction ·  particul ·  controversies ·  dysfunctional ·  versatility ·  portraying · -sponsored ·  repercussions  *(init: eten · osome · éo · though · oko)*
- `key R`: &nbsp ·  `{ · &quot · \u200c · <br · s · ` · &lt  *(init: cean · aurus · chie · ed · iate)*
- `key R_z`:  `{ · &nbsp · s · \u200c · <br · /man · zew ·  {@  *(init: cean · chie ·  gains ·  pudd · esan)*
- `query S`:  imminent ·  somehow ·  looming ·  rampant ·  visionary ·  sensational ·  Somehow ·  Ironically  *(init: ):\r\n\r\n · ."""\n · ()))\n\n · ')\r\n\r\n · .L)*
- `query S_z`:  Herman ·  Donna · _basename ·  uom · ONA · -origin ·  olan · ntag  *(init: hol · lor · tem · \tl · ble)*
- `query R`:  —\n\n · ptune ·  cbd ·  Aware · ,— · ouce · ?\n\n\n\n · */  *(init: io · odash · ohana · roit · oman)*
- `query R_z`: ptune ·  —\n\n · ,— ·  Aware · */ · ouce ·  cbd · variant  *(init: io · oco · odash · _od · roit)*

**Top keys:**

- Add New Page Talk0⏎⏎⏎Transpersonal Psychology:⟪ Integral⟫ · Es
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
-  may use confluence of direction for 3 time⟪frames⟫ to roughly
-  that the methods the consume CPU the most are add⟪Stored⟫Block()
-  and trying to build a team that is meant for⟪ vintage⟫-era hockey
-  of ⏎      time. The mentioning of the command⟪ sends⟫ shivers
-  HIGHER FUNCTIONS A study binaryoptions brokers org⟪ Peters⟫ and P
-  • Drill⏎⏎Total Cost: $140⏎⏎C⟪ubby⟫ inspiration⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  changes is determined. gyno nipples⟦ fat⟧  →  Gyno nipples fat⟪ inverted⟫⏎⏎  (0.90, h0)
-  wish.⏎⏎No one is going to mourn⟦ Donald⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.86, h0)
-  chase their own. ⏎⏎Recently,⟦ Trev⟧  →  . Tru Def and Trev⟪oy⟫ Pointer  (0.74, h0)
- Understanding your destiny is vital to forecasting what⟦ is⟧  →   we predict what exactly is inherently⟪ unpredictable⟫?⏎⏎  (0.49, h0)
- 1758)⏎⏎The Luna Moth (⟦Act⟧  →  Act⟪ias⟫ l  (0.57, h0)
-  [Tulsa, Okla.-⟦based⟧  →   acquisitions between major players such as⟪ Speedway⟫,  (0.28, h0)

#### L14 kv0 c24 (head h0) — work 0.025, rate 0.504 | cos(k, init)=0.65, cos(q, init)=0.56, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  accurately ·  overall ·  unnecessarily ·  overly ·  showcases ·  regardless ·  accurate ·  Inspired  *(init:  overarching ·  unparalleled · Ultimately ·  longstanding ·  inherently)*
- `key S_z`:  accur ·  inclus ·  uncovered ·  regardless · accur ·  Naturally · overrides ·  preserves  *(init: -available · -sponsored · Ultimately ·  optionally ·  uncertainties)*
- `key R`:  either · ably · fully · lessly ·  both · either · atively · ively  *(init:  either · theless ·  some ·  the · ously)*
- `key R_z`:  either · ably · fully · atively · either · ively · ibly · lessly  *(init:  either · OU · elier ·  some · enne)*
- `query S`:  abound ·  somehow ·  caveat ·  allegedly ·  whatsoever ·  basically ·  blatantly ·  largely  *(init:  wealth ·  detriment ·  circumstance ·  richness ·  revelations)*
- `query S_z`:  Lair ·  manière ·  injunction ·  ness ·  Mistress ·  Donne ·  Seller ·  manera  *(init:  richness ·  workings ·  circumstances ·  continuum ·  circumstance)*
- `query R`:  located ·  suck ·  obey ·  okay ·  Located ·  quietly ·  literally ·  initially  *(init:  over ·  backstage ·  everywhere ·  loosely ·  behind)*
- `query R_z`:  located ·  obey ·  okay ·  suck ·  Located ·  actually ·  literally ·  quietly  *(init:  over ·  loosely ·  backstage ·  everywhere ·  globally)*

**Top keys:**

- 」⏎⏎Her voice sounded as if it was ringing right⟪ inside⟫ my head
-  20 degrees with a mere 30% humidity⟪ qualifies⟫ as such
- 9⏎⏎DFS Scalability: namenode throughput⟪ impacted⟫ becu
- ved or funnel-shaped, but all lily flowers⟪ consist⟫ of three
-  know that IKEA wood is not actually wood -⟪ inside⟫ the bir
-  ⏎      had originally been used by other compilers,⟪ aside⟫ from QB
-  are sufficiently closely related that the probability of their deriving⟪ immediately⟫ from the
-  recovering from that, but with a big pending lawsuit⟪ related⟫ to its

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  for someone else.⏎⏎To comprehend the emotional⟦ response⟧  →  logical chart. The emotional response⟪ noticed⟫ in  (0.73, h0)
- . startFile() and closeFile()⟦ still⟧  →   structures. The individual lock will⟪ protect⟫ the  (0.14, h0)
-  all-climate type paint to stop drib⟦bles⟧  →   to oblige snowflakes⟪ inside⟫ your  (0.70, h0)
-  tissue.⏎⏎Skull fracture⏎⏎A skull⟦ fracture⟧  →  ⏎⏎A contusion or concussion⟪ occurs⟫ when  (0.43, h0)
-  but this is rare. All orchid⟦ flowers⟧  →  , but all lily flowers⟪ consist⟫ of  (0.65, h0)
-  the overall trend of ‘mega breaches’⟦ continued⟧  →  8 remained at a consistent pace⟪ compared⟫ to  (0.24, h0)

#### L14 kv0 c61 (head h0) — work 0.022, rate 0.503 | cos(k, init)=0.48, cos(q, init)=0.56, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  disadvantages ·  Needs ·  Uses ·  Standards ·  potentials ·  delights ·  dangers ·  developments  *(init:  competitiveness ·  uniqueness ·  commitments ·  functionalities · -V)*
- `key S_z`: TRIES · Opens · POINTS · _UNUSED ·  DAMAGES · (changes · CLUS · _consts  *(init:  Availability · Edition ·  uniqueness · YOUR · Availability)*
- `key R`: ' · ’ · ities · heets · heet · cape · /functions · avers  *(init: /values · odings · uality · abilities · maries)*
- `key R_z`: ' · heets · ities · cape · heet · ides · ’ · /functions  *(init: /values · maries · /actions · abilities · odings)*
- `query S`:  miscellaneous ·  mundane ·  contradictory ·  inspirational ·  investigative ·  eclectic ·  worldly ·  motivational  *(init:  inherent ·  drastic ·  rampant ·  mundane ·  stressful)*
- `query S_z`:  motivational ·  promotional ·  educational ·  IMPLIED ·  medicinal ·  Dietary · rylic ·  inspirational  *(init:  unrealistic ·  unintended · .failure ·  productive ·  parental)*
- `query R`:  motifs ·  papers ·  variables ·  markers ·  substances ·  figures ·  equations ·  filings  *(init:  tendencies ·  conditions ·  parameters ·  configurations ·  motives)*
- `query R_z`:  motifs ·  markers ·  papers ·  variables ·  filings ·  plates · statements ·  substances  *(init:  conditions ·  tendencies ·  parameters ·  configurations ·  motives)*

**Top keys:**

-  local problem. Finally, it provides a number of⟪ measures⟫ your agency
- ekro USES LET. He continually stated other⟪ commands⟫ that were
- My "favorite" misintepreted Scripture⟪ passages⟫⏎⏎One
-  1.⏎If we include fevers, environmental⟪ pains⟫, and
-  and plans to cope with challenges and scripts for behavioural⟪ hopes⟫. One
- , whatever you can do to not fall off.⟪ Actions⟫ are the
- , allowing US Southern Command the use of seven military⟪ bases⟫ – three
-  muscles around the head when a headache is present).⏎⟪Tests⟫ are not

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Despite having the interpretation from the Moon and⟦ Venus⟧  →  . Carry out the astrological⟪ indicators⟫ from  (0.58, h0)
-  for you to save as they are the⟦ solid⟧  →   With these plans come the suitable⟪ materials⟫ to  (0.15, h0)
-  or vomit. In general, unlike⟦ migraine⟧  →   throbbing. Also, migraine⟪ attacks⟫ usually  (0.55, h0)
-  have a lock for each one of these⟦ data⟧  →  ystem has a few important data⟪ structures⟫,  (0.47, h0)
-  outlook and asset mix.⏎⏎3. Val⟦uation⟧  →  2. A variety of valuation⟪ approaches⟫ are  (0.41, h0)
- , reading and calculating. The right controls⟦ visual⟧  →   the dominant structure and controls verbal⟪ functions⟫ such  (0.87, h0)

### L14 kv1

#### L14 kv1 c124 (head h3) — work 0.042, rate 0.475 | cos(k, init)=-0.00, cos(q, init)=-0.00, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  ## · ™ · ...] · ® · #\\ · ！ · ‘s · ．  *(init:  drain · two · Two ·  draining · ipa)*
- `key S_z`:  &# · #\\ ·  ## · \\\\" ·  '.' · "\\ ·  "," ·  "&  *(init: ipa · emme · two · ypsy · ffa)*
- `key R`: ️ ·  \u200b\u200b · rog · ¿ · /OR · amp · \x80\x99 · +-  *(init: peria · ogue ·  convenience · iffs · igue)*
- `key R_z`: ¿ · #! · VERY · +_ · what · rog · ■ · +-  *(init: peria ·  convenience ·  fif · ogue · ')):\n)*
- `query S`:  kinda ·  freaking ·  totally ·  alot ·  awhile ·  frankly ·  abound ·  understandably  *(init:  hopefully ·  Ironically ·  outright ·  supposedly ·  hugely)*
- `query S_z`:  dbName ·  nodeName ·  alot ·  vou ·  nosotros ·  decir ·  BOTH ·  lenght  *(init:  keyst ·  illeg ·  thro ·  Myth ·  Hav)*
- `query R`: \xad · – · ‑ ·  — · —— · … ·  \xad · —  *(init:  cho · imately · aim · -action · /max)*
- `query R_z`: \xad · – · —— · …… ·  — · — · … · ‑  *(init: imately ·  wh · /max ·  cho · -action)*

**Top keys:**

- . More importantly, understand that managing a data portfolio⟪–⟫muchlike
-  in their body? ⏎⏎Without a police presence⟪–⟫without an
- Determining a company’s value is a complex process⟪—⟫part science
- oco and Susser have fueled speculation about where growth⟪--⟫both through
-  or our government. This process will likely take decades⟪ –⟫ but it
-  The truth is, it was a long time coming⟪ --⟫ his racism
-  very long legs underneath.⏎⏎I chose a TV unit⟪ -⟫ the L
-  really keep my intake to the strict minimum to function⟪...⟫a cup

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  an authoritative, trained presence to confront law⟦lessness⟧  →   ⏎⏎Without a police presence⟪–⟫without  (0.93, h3)
-  "expert" and "guru"⟦ or⟧  →   likely to endorse others. There⟪â⟫€™  (0.76, h3)
- ...then use this day as starting reference⟦ point⟧  →   closest to yesterday's closing value⟪...⟫Then  (0.39, h3)
-  frame, and dropped in each of the⟦ bolts⟧  →   through the holes in the frame⟪.⏎⏎⏎⟫I  (0.71, h3)
-  a day, even bypassing the night⟦ cap⟧  →   to the strict minimum to function⟪...⟫a  (0.52, h3)
-  be from God because Your teachings are first⟦-rate⟧  →   you will always have with you⟪ ...⟫ "  (0.50, h3)

#### L14 kv1 c15 (head h3) — work 0.032, rate 0.479 | cos(k, init)=0.60, cos(q, init)=0.49, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`:  Color · Color ·  traveling · /color · —one · —which · —that · Segment  *(init:  truly ·  characters ·  character ·  creating ·  surrounding)*
- `key S_z`: Color · VAR · -saving · /color ·  REC ·  Archived · _seg · _sample  *(init:  characters ·  travels ·  Characters ·  character ·  attending)*
- `key R`: ôt · —with · ô · — · cano · bie · aka · ič  *(init: ...\n\n ·  "... · ..."\n\n · ...\n\n\n · ...")*
- `key R_z`: —with · — · ôt · —if · cano · ō · ič · —are  *(init:  "... · —\n\n · ...\n\n ·  "~ · ..."\n\n)*
- `query S`:  aftermath ·  onslaught ·  craftsmanship ·  centerpiece ·  abound ·  prowess ·  onstage ·  thereafter  *(init:  specifically ·  truly ·  unfortunately ·  thereafter ·  respectfully)*
- `query S_z`:  artisans · _indexes ·  polygons ·  architectures ·  microbes · ProcessEvent ·  afterward · owitz  *(init:  educators ·  SUCCESS ·  brethren ·  reside ·  resides)*
- `query R`:  – ·  — · — ·  -- · —a · —an · —the · —all  *(init: … · ... · )... · ,…\n\n · ,…)*
- `query R_z`: — ·  – ·  -- ·  — · —a · —all · —an · —the  *(init: … · )... · ,…\n\n · ... ·  "...)*

**Top keys:**

- . More importantly, understand that managing a data portfolio⟪–⟫muchlike
-  defenceman Taylor Doherty is also going⟪ --⟫ score two
- oco and Susser have fueled speculation about where growth⟪--⟫both through
-  I think it would be less secure of all options⟪ --⟫ I could
-  to run back tests over. Those are entirely different⟪ animals⟫.⏎ 
-  The truth is, it was a long time coming⟪ --⟫ his racism
-  attention that can be sustained effortlessly for hours on end⟪.[⟫1]
-  allowing US Southern Command the use of seven military bases⟪ –⟫ three naval

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Avril has outgrown her whiny⟦ phase⟧  →   Doherty is also going⟪ --⟫ score  (0.56, h3)
-  secure of all options -- I could be⟦ wrong⟧  →   be less secure of all options⟪ --⟫ I  (0.47, h3)
-  will never be finished. This is asset⟦ management⟧  →   understand that managing a data portfolio⟪–⟫much  (0.40, h3)
- ars, but separate and live independently after⟦ that⟧  →   more eggs in a favorable climate⟪.⏎⏎⏎⟫Each  (0.25, h3)
-  an authoritative, trained presence to confront law⟦lessness⟧  →   ⏎⏎Without a police presence⟪–⟫without  (0.93, h3)
- , and especially an obsessive concern with the⟦ future⟧  →   sustained effortlessly for hours on end⟪.[⟫1  (0.33, h3)

#### L14 kv1 c87 (head h3) — work 0.028, rate 0.482 | cos(k, init)=0.47, cos(q, init)=0.26, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`: """\r\n\r\n · '))\n\n\n · =cv · """\n\n\n · $', · "\n\n\n · $\\ · ')\n\n\n  *(init:  ## · ## · ： · '\r\n\r\n · ...])*
- `key S_z`: #include · =cv · $', · $\\ · #import · =$( · IMITER · ['__  *(init: ، ·  ## ·  &# · ţi ·  şi)*
- `key R`: ses · /of ·  actual · /from · tas ·  utmost · 案 · _',  *(init: ️ · /OR · /= · /from ·  \u200b\u200b)*
- `key R_z`: ses · _', ·  actual · /of · 案 ·  given · iams · rgan  *(init: /OR · +- · ️ · /of · /=)*
- `query S`:  freaking ·  abound ·  downright ·  supposedly ·  kinda ·  mainly ·  weird ·  blatantly  *(init:  abound ·  understandably ·  mainly ·  angst ·  thereof)*
- `query S_z`:  보 ·  npc ·  aujourd ·  gleich ·  котор ·  linker · 里 ·  inkl  *(init:  seulement ·  \xad ·  neighbour ·  chaired ·  HERE)*
- `query R`: â · &# ·  â · Â ·  &# · Ã · `` · ''  *(init:  — ·  … ·  – · … ·  ...)*
- `query R_z`: â · &# ·  â · Â · '' ·  Ã · Ã ·  &#  *(init:  — ·  – ·  -- ·  … · …)*

**Top keys:**

- , burglary) in some highly popular tourism venues have⟪ a⟫ “similar
-  an annoying bit of faux-gravitas that has⟪ the⟫ added irrit
-  was ringing right inside my head. Being greeted in⟪ the⟫ morning by
-  her opinion, but such intemperate opinion took⟪ the⟫ sheen
-  its base. When all the other things are on⟪ the⟫ unthinkable side
-  ignorance. And there's always a loophole out of⟪ the⟫ contract if
-  nation’s headquarters were located from Guillermo. With⟪ the⟫ increase in
-  project is asking for $30,000 to cover⟪ the⟫ development of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎  2. HADOOP⟦-⟧  →   2. HADOOP⟪-⟫126  (0.92, h2)
- , latching the armor parts in place⟦.⏎⏎⟧  →   phantasm; it is⟪ the⟫ worst  (0.21, h2)
- ymology of śamatha and shiney⟦:⏎⏎⟧  →  ") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan  (0.50, h2)
-  no Cinderella” by a long shot⟦.⏎⏎⟧  →   a song that IS tied to⟪ the⟫ series  (0.90, h2)
-  a period only 2-3 years⟦;⏎⏎⟧  →   by hormones, which act over⟪ the⟫ plac  (0.94, h2)
-  her before returning my attention to Haze⟦.⏎⏎⟧  →   I turn and run off in⟪ the⟫ direction  (0.89, h2)

#### L14 kv1 c69 (head h2) — work 0.024, rate 0.407 | cos(k, init)=0.61, cos(q, init)=0.81, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  u ·  ppl · -u ·  kinda ·  doesnt ·  gotta ·  oft ·  soon  *(init: \tK ·  W ·  U ·  X ·  u)*
- `key S_z`: -u · "M · /U · .getM ·  u · "T · .u · _u  *(init: ে ·  K ·  X ·  U ·  W)*
- `key R`:  be · ims · -be · be · BE · :\\ · eth ·  translate  *(init: ered · be ·  be · ying · urr)*
- `key R_z`:  be · -be · ims · }\\\\ · BE ·  clarify ·  reach ·  come  *(init: ered · be ·  be · ying · ering)*
- `query S`:  cock ·  hind ·  pig ·  gig ·  harsh ·  hence ·  wrest ·  chap  *(init:  cock ·  gig ·  kind ·  grand ·  fuck)*
- `query S_z`: /con · -ins ·  Nut · -grand ·  hus · (head ·  Hyp · hex  *(init:  cock ·  Ack · (out · -grand · /con)*
- `query R`: am · op · or · ur · ag · an · le · om  *(init: le · im · il · op · jo)*
- `query R_z`: am · up · um · ur · ro · op · om · le  *(init: let · im · le · il · jo)*

**Top keys:**

-  engaged so everyone can enjoy the experience. "This⟪ could⟫ be done
- , wild-caught fish. While fish farming can⟪ absolutely⟫ be sustainable
- .⏎⏎    Family and Genus⏎⏎    Orchids⟪ may⟫ be from
-  central means by which totalitarian regimes control their populace.⏎⏎⟪To⟫ do this
- HER FUNCTIONS A study binaryoptions brokers org Peters and⟪ P⟫loog
- ,183 to $218,202. This possibility⟪ could⟫ regain Guill
-  restaurant owner that the risk of illness is small,⟪ can⟫ be a
-  a decentralization of such volume through blockchain technology.⏎⏎⟪To⟫ see,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  separate and live independently after that. These⟦ cater⟧  →   about five days to a week⟪ to⟫ complete  (0.32, h2)
-  infection by the administration of antibiotics and s⟦ialog⟧  →   Gentle massages over the gland seem⟪ to⟫ help  (0.60, h2)
-  and never will be.⏎⏎From here H⟦ux⟧  →   his time, Adolf Hitler,⟪ to⟫ explore  (0.46, h2)
-  some really bad luck, you did get⟦ salmon⟧  →   risk of illness is small,⟪ can⟫ be  (0.16, h2)
- . Sophie (Mélissa Dés⟦orm⟧  →   engaging young couple, who happen⟪ to⟫ have  (0.33, h2)
-  often than not comparable to the large-scale⟦ monoc⟧  →  ught fish. While fish farming⟪ can⟫ absolutely  (0.39, h2)

### L14 kv2

#### L14 kv2 c4 (head h5) — work 0.038, rate 0.486 | cos(k, init)=0.51, cos(q, init)=0.49, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`: Advanced · .Standard ·  maximum ·  minimum · Perfect ·  Advanced · Free · Premium  *(init:  Good · Good · High ·  good · high)*
- `key S_z`:  DEFAULT · ,'% · Secondary · .partial · _FAR · _HIGH · .Standard · DEFAULT  *(init: Good · .High ·  Good · _HIGH · high)*
- `key R`: (er · LY · ness · Enough · mente · -minded ·  enough · ly  *(init: (er · most · ish · ness · -hearted)*
- `key R_z`: (er · Enough · -minded · -standing · ened · ening · mente · -hearted  *(init: (er · -hearted · ish · most · ness)*
- `query S`:  freaking ·  basically ·  supposedly ·  huge ·  looming ·  somehow ·  abound ·  purely  *(init:  freaking ·  basically ·  downright ·  looming ·  mainly)*
- `query S_z`:  unlimited ·  akan ·  removes ·  sebagai ·  implies ·  INCLUDING ·  alguna ·  maka  *(init:  typical ·  Typical · permanent ·  primitive ·  persecuted)*
- `query R`:  ultra ·  Massive ·  intermediate ·  Large ·  Petty ·  Intermediate ·  Small ·  Big  *(init:  Old · EAR ·  Bad ·  gravity ·  Late)*
- `query R_z`:  intermediate ·  Massive ·  Petty ·  Large ·  ultra ·  Intermediate ·  Fuller ·  massive  *(init:  Old · EAR ·  gravity ·  Bad ·  discrete)*

**Top keys:**

-  is a loophole. Now let's go onto a⟪ broader⟫ area.
-  the Summer, I really keep my intake to the⟪ strict⟫ minimum to
-  the victim of overfitting if you search for⟪ minor⟫ variables like
- 2) and the impracticality and expense of⟪ better⟫ performing technologies
-  large-scale alternating current power production facilities let us encourage⟪ direct⟫ current-based
- inizing hormone) Which are both necessary to release⟪ Healthy⟫ Eggs during
-  aberration.⏎The Biblical story of creation itself assigns⟪ secondary⟫ status to
-  John, who enthusiastically launched into a conversation about the⟪ harsh⟫ winter and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  machine you want to remote into.⏎⏎An⟦ even⟧  →   were on the network.⏎⏎A⟪ less⟫ secure  (0.75, h5)
- iyaku no Cinderella” by a⟦ long⟧  →   no Cinderella” by a⟪ long⟫ shot  (0.98, h4)
-  in a recent (and a second not⟦-so⟧  →   recent (and a second not⟪-so⟫-re  (0.33, h5)
-  be so mature where as later would be⟦ more⟧  →   but they won't be so⟪ mature⟫ where  (0.72, h5)
-  period of modern technical development can dispense⟦ with⟧  →   . . Earlier dictators needed⟪ highly⟫ qualified  (0.37, h5)
-  strategy. Todd has a pretty fairly clean⟦,⟧  →  . Todd has a pretty fairly⟪ clean⟫,  (0.67, h4)

#### L14 kv2 c34 (head h5) — work 0.017, rate 0.513 | cos(k, init)=0.69, cos(q, init)=0.51, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`:  basic ·  mild ·  simple · easy ·  small ·  Simple ·  partial ·  ample  *(init:  comprehensive ·  minimum · prehensive ·  Comprehensive ·  maximum)*
- `key S_z`: .Simple ·  partial · _simple · _least · Partial · _basic · /full · partial  *(init: _simple · .Simple · final · _HIGH · /latest)*
- `key R`:  enough ·  though · upon · ază · mente · entimes · faction · -handed  *(init:  enough · mente · emente · ebin · ening)*
- `key R_z`:  though ·  enough · entimes · faction · theless · upon · -handed · mente  *(init:  enough · emente · ebin · mente ·  though)*
- `query S`:  abound ·  freaking ·  rampant ·  blatant ·  vastly ·  staunch ·  blatantly ·  petty  *(init: ollar · tures · math · itures · WhiteSpace)*
- `query S_z`:  amplitude ·  Flesh ·  darken · _opacity ·  pedals ·  cleanliness ·  sandals ·  pixmap  *(init: WhiteSpace ·  Trades · rowser · ollar · ducers)*
- `query R`:  literally ·  almost ·  virtually ·  much ·  roughly ·  basically ·  practically ·  generally  *(init:  largely ·  slowly ·  generally ·  eventually ·  greatly)*
- `query R_z`:  literally ·  almost ·  virtually ·  roughly ·  much ·  practically ·  basically ·  generally  *(init:  largely ·  generally ·  slowly ·  often ·  mostly)*

**Top keys:**

-  what He's doing in the here and now."⟪ Essentially⟫, He
-  all countries can record the needed health-related metrics.⟪ Sadly⟫, this
-  even if I headbutt her on the forehead.⏎⟪Besides⟫, I
-  But it would not be a disaster for China,⟪ mainly⟫ because the
-  book dynamics?⏎⏎When you answer those question you should⟪ most⟫ likely have
-  is too high and it is not worth it,⟪ simply⟫ to make
-  most identify with?⏎The shy, book nerd character⟪ haha⟫. The
-  not seem to dissipate or fill the room,⟪ quite⟫ the opposite

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  free speech in a social club. And⟦ there⟧  →  ?⏎⏎Yes, though it has⟪ always⟫ been  (0.57, h5)
-  of all options -- I could be wrong⟦,⟧  →   options -- I could be wrong⟪,⟫ but  (0.51, h4)
-  as pithy as Todd's,⟦ even⟧  →  ithy as Todd's,⟪ even⟫ though  (0.80, h4)
-  in our ⏎      nation's schools!"⟦ He⟧  →        an evil tone. He⟪ continued⟫ to  (0.66, h5)
-  in debt and investors thanked them (⟦well⟧  →   and investors thanked them (⟪well⟫,  (0.83, h4)
- . This mush clogged the drill bit⟦ quickly⟧  →   mush clogged the drill bit⟪ quickly⟫,  (0.72, h4)

#### L14 kv2 c56 (head h4) — work 0.014, rate 0.484 | cos(k, init)=0.64, cos(q, init)=0.73, cos(k, q)=+0.66

**Lens reads (trained; init in parentheses):**

- `key S`: ...\n\n\n\n\n\n · ----\n · ,...\n\n · \n\n\n\n\n · """\r\n\r\n · '''\r\n · '),\n · '''\n\n  *(init: """\r\n\r\n · """\n\n · """\n · ."""\n\n · "},\n)*
- `key S_z`: ---------------\n · ----------\n · _UNIX · _join · onclick · .Flag · DROP · Joined  *(init: tabl · .Flag · .Modified · UBLISH · _password)*
- `key R`: ifié ·  Wrong ·  · · odon ·  Ś · reddit ·  dele · ț  *(init: \n · tle ·  sos · tempts · cloth)*
- `key R_z`: reddit ·  DPR · ifié ·  MEMBER ·  Articles · Bright ·  Wrong ·  dele  *(init: \n ·  marked ·  SN · tle · cloth)*
- `query S`:  worldwide ·  unfavorable ·  mainland ·  Learn ·  Flag ·  increasingly ·  heartbreaking ·  outdoor  *(init: 13 · .Flag · _recovery · _warning · =".$)*
- `query S_z`: .unlock · _destroy ·  Learn ·  "-// · -warning · MainWindow · _footer ·  Fork  *(init: .WaitFor · (identifier · -events · EventListener · .external)*
- `query R`: .my ·  Wrong ·  ↓ · Wrong · llib · ¦# · 我 · )(*  *(init:  Butter ·  overt · lays ·  robust ·  reel)*
- `query R_z`: )(* · Wrong · 我 · .my ·  Wrong ·  marked ·  ARTICLE ·  IMPORTANT  *(init:  overt ·  Butter ·  robust · lays ·  typename)*

**Top keys:**

- ⏎this wiki⏎Add New Page⏎⏎Ad blocker⟪ interference⟫ detected!⏎⏎⏎⏎
- 3, 2013) - News -⏎Switch⟪ Lights⟫⏎⏎The
- ⏎    • Resolution: Fixed⏎    • A⟪ffects⟫ Version/s
-  II⏎⏎Joeyray's Bar⏎Prev ⟪1⟫ 4
-  balance me out?⏎no reactions⏎⏎comments (7⟪)⏎⏎⟫  •
- ? Visit our professional site⏎⏎Please enter a legal⟪ issue⟫ and/or
- ugaku — solarblade @ 6:12⟪ am⟫⏎⏎⏎Track
-  loss.⏎⏎share¦improve this question⏎⏎2⟪ Answers⟫ 2

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ing/⏎⏎Other suggestions?⏎⏎share¦im⟦prove⟧  →  Other suggestions?⏎⏎share¦im⟪prove⟫ this  (0.77, h4)
-  soy balance me out?⏎no reactions⏎⏎⟦comments⟧  →   me out?⏎no reactions⏎⏎⟪comments⟫ (  (0.91, h4)
-  a VPN connection.⏎⏎share¦improve⟦ this⟧  →   connection.⏎⏎share¦improve⟪ this⟫ answer  (0.20, h4)
-  2013) - News -⏎Switch⟦ Lights⟧  →  3) - News -⏎Switch⟪ Lights⟫⏎⏎  (1.00, h4)
- 'll find more options.⏎⏎share¦im⟦prove⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (0.36, h4)
-  Thomas Jefferson:⏎⏎“If a nation expects to⟦ be⟧  →  :⏎⏎“If a nation expects to⟪ be⟫ ignorant  (0.78, h4)

#### L14 kv2 c44 (head h4) — work 0.014, rate 0.461 | cos(k, init)=0.54, cos(q, init)=0.70, cos(k, q)=+0.48

**Lens reads (trained; init in parentheses):**

- `key S`: Kim · él · MC · Comm · Ros ·  Kim · Mc · .K  *(init: berg · best · Ef · ')} · omega)*
- `key S_z`: Comm · COMM · MC · mic · COM ·  Charl · él · Kim  *(init: FILENAME · berg · essler · lijah · ensch)*
- `key R`: izations · ities ·  yourselves · 00 ·  herself · isation · ization · than  *(init: 2 · hub ·  kind · abel · uds)*
- `key R_z`: izations · isation · 00 · oser · _Sh · MES · ities · -functional  *(init: 2 · 6 · 7 · 9 · 8)*
- `query S`:  undeniable ·  revital ·  meticulous ·  petty ·  superficial ·  overarching ·  prevalent ·  shimmer  *(init:  freaking ·  downright ·  petty ·  staunch ·  sleek)*
- `query S_z`:  McInt · 重新 ·  réal ·  micro ·  initialised ·  revital ·  freezing · abcdefghijklmnop  *(init:  sterling ·  topp ·  baff ·  strm ·  colder)*
- `query R`: 00 ·  &= · idades · 01 · ocker · .deb · western · -central  *(init: gui · icial ·  better · icer · ynos)*
- `query R_z`: 00 · idades · 01 · -central ·  &= · .deb · western · ocker  *(init: gui ·  better · icial · icer · 과)*

**Top keys:**

-  Wakatte Kurenai January 19,⟪ ⟫2013
-  militarization / FRFI 211 Oct / Nov⟪ ⟫2009
-  Kailash let loose a belch (at⟪ ⟫3:
- SBWIRE) -- 12/26/⟪201⟫2 --
-  for many months); in males during puberty (about⟪ ⟫50 to
-  how much historical daily data would be optimal(bet⟪ ⟫2 weeks
-  appear on the screen.⏎⏎‘Combatant No.⟪ ⟫59603
- ง วันเดือนปี⟪เ⟫กิ

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎9 Answers 9⏎⏎up vote⟦ ⟧  →   Answers 9⏎⏎up vote⟪ ⟫2  (0.99, h4)
- ol Immunopathol 70,177⟦-⟧  →  opathol 70,177⟪-⟫189  (0.76, h4)
-  to date. The researchers sourced data from⟦ ⟧  →  . The researchers sourced data from⟪ ⟫732  (0.80, h4)
-  worth of Chinese goods, Beijing today March⟦ ⟧  →   Chinese goods, Beijing today March⟪ ⟫23  (0.94, h4)
-  invokes (chooseTarget) takes only about⟦ ⟧  →  chooseTarget) takes only about⟪ ⟫97  (0.62, h4)
-  death from choking on food is rated at⟦ ⟧  →   choking on food is rated at⟪ ⟫1  (0.54, h4)

### L14 kv3

#### L14 kv3 c101 (head h7) — work 0.039, rate 0.487 | cos(k, init)=0.78, cos(q, init)=0.77, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  gastric ·  Kaepernick · Tau ·  Baghdad ·  psychedelic · Tesla · Titan ·  titanium  *(init: Titan ·  psychedelic ·  titanium ·  jihadist ·  Turbo)*
- `key S_z`: Lexer · .Azure · ERNEL ·  gastric · .rabbit ·  pylab ·  Vulcan ·  psycopg  *(init:  salope ·  torpedo ·  Milf ·  Trojan ·  Polyester)*
- `key R`:  remainder · -era · aco · estring · graphic · urrent · uito ·  ----------------------------------------------------------------------\n  *(init: /OR · /oct · ® · htdocs · -era)*
- `key R_z`: .calls ·  sendData · graphic · urrent ·  PROCUREMENT ·  вс · mentions · estring  *(init: 수 · /oct · /G · ')== ·  """\r\n)*
- `query S`:  freaking ·  basically ·  badass ·  aka ·  petty ·  supreme ·  supposedly ·  gigantic  *(init:  freaking ·  badass ·  petty ·  rampant ·  looming)*
- `query S_z`:  inflater ·  vera ·  esa ·  PDO ·  ascii ·  firebase ·  Bison ·  vom  *(init:  Yellowstone ·  shemale ·  Rhino ·  semaphore ·  Shaman)*
- `query R`: (-- ·  ..."\n\n ·  PHYS ·  physical ·  darn ·  ..."\n ·  physic ·  bip  *(init: ampus · \\_ · Rated ·  darn ·  ------------------------------------------------)*
- `query R_z`: (-- ·  ..."\n\n ·  ..."\n · theless ·  physical ·  PHYS ·  physic ·  #{  *(init: \\_ · ampus ·  ..."\n · Rated ·  ..."\n\n)*

**Top keys:**

-  • Drill⏎⏎Total Cost: $140⏎⏎C⟪ubby⟫ inspiration⏎⏎
- . They ⏎      hope that one day, the⟪ QB⟫.EXE
-  "Tru Society" and their clothing line "⟪Auf⟫stand".
- ips-and-tricks/backward-forecast http://⟪pak⟫accountants
-  as pulsed-field gel electrophoresis (⟪PF⟫GE)
-  are conducting our research primarily in b⟪udd⟫ing 
- ance⏎⏎The percent Daily Intake values used in⟪ DIG⟫ are based
-  the equation.⏎⏎That said, there are a few⟪ MAP⟫ migration tools

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  unless specific conditions are met.⏎⏎Blah⟦,⟧  →   specific conditions are met.⏎⏎Bl⟪ah⟫,  (0.83, h7)
-  eyed and reminiscent, I burrp,⟦ I⟧  →   eyed and reminiscent, I bur⟪rp⟫,  (0.75, h7)
- -and-tricks/backward-forecast http⟦://⟧  →   forecasting? http://www.sp⟪ider⟫financial  (0.73, h7)
- )⏎  7. Otona⟦ wa⟧  →  2. Otona wa⟪ Wak⟫atte  (0.54, h7)
- , Nearctic Saturniid moth in the⟦ family⟧  →  idoptera⏎Family:⟪ Saturn⟫i  (0.39, h7)
- yno nipples fat inverted for three times⟦ per⟧  →  4-5 cardio sessions per⟪ pint⟫ of  (0.89, h7)

#### L14 kv3 c64 (head h7) — work 0.030, rate 0.440 | cos(k, init)=0.59, cos(q, init)=0.66, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`:  Jensen ·  Wagner · Ak ·  Wol ·  BK · .”\n\n\n\n ·  Mack ·  Volkswagen  *(init: RB · "\n\n\n · ?\n\n\n · ");\n\n\n · ryn)*
- `key S_z`:  Jensen ·  Lodge ·  Rosen ·  Wagner ·  Zuk · Solver ·  Zak ·  Washer  *(init: (rb ·  Ryder ·  Rug · ryn · (Tree)*
- `key R`: \\_ · —who ·  \\$ ·  [= · `` · ´s · odon · bob  *(init: isha ·  entire · ish · ivid · ovo)*
- `key R_z`: —who ·  [= · bob · ':[' · \\_ · ':{' ·  \\$ · /K  *(init: isha · reed · bob · nie ·  retour)*
- `query S`:  squarely ·  freaking ·  Ironically ·  looming ·  arguably ·  abound ·  somehow ·  downright  *(init: Jon ·  Jon · }))\n\n · Kevin ·  Erik)*
- `query S_z`:  Walt ·  Casa ·  Otto ·  Rupert ·  Blake ·  Kane ·  Alan · Angel  *(init:  Elliot ·  Claus · coon · Jon · INLINE)*
- `query R`:  Chef · ery ·  Davies ·  chef · chef · führ ·  ® ·  Lic  *(init:  Mr ·  Dr ·  everyone · ient ·  someone)*
- `query R_z`:  Chef ·  Davies ·  chef ·  Silva · ery ·  Professor ·  Lawrence · chef  *(init:  Mr ·  Dr ·  everyone ·  Professor ·  Liam)*

**Top keys:**

- expecting newbies to trample over.⏎    ⟪ Zack⟫', when
-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This
- , Senior Editor/Tobacco, CSP⏎⏎Jim⟪ Fisher⟫ (C
-  it's about who plays hard and applies themselves,"⟪ Jed⟫norow
- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al
-  similar title.smoke⏎⏎Predator of Flame⏎⏎⟪Laura⟫ awoke
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
-  an op-ed saying as much by Business Editor Todd⟪ Wass⟫erman.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  is to browse people's profiles. Consider⟦ Todd⟧  →   as much by Business Editor Todd⟪ Wass⟫erman  (0.59, h7)
-  more sophisticated menus, toys, etc.⟦,"⟧  →   plays hard and applies themselves,"⟪ Jed⟫nor  (0.83, h6)
-  of Dallas' Successful Entrepreneurs.⟦ Trev⟧  →  . Tru Def and Trev⟪oy⟫ Pointer  (0.84, h7)
- 't pick just one. Anything by Kas⟦ie⟧  →   point of view, Kasie⟪ West⟫ because  (0.87, h7)
- ⏎     enjoyed LET when he was five⟦.⟧  →   to trample over.⏎    ⟪ Zack⟫',  (0.70, h6)
-  last year yet was not offered arbitration.⟦ De⟧  →   staff to Frank and Jamie McC⟪ourt⟫'s  (0.56, h7)

#### L14 kv3 c46 (head h6) — work 0.019, rate 0.503 | cos(k, init)=0.53, cos(q, init)=0.33, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  Python ·  SOFTWARE ·  cybersecurity · /pol ·  PROGRAM ·  python · (data ·  INTERNATIONAL  *(init: Aqu · (resultado ·  evac · .Virtual ·  ValidationError)*
- `key S_z`: (Object ·  LOG ·  SOFTWARE ·  {@ · /pol · }\\\\ · _EVENT ·  Python  *(init: ICENSE ·  PyQt ·  evacuated ·  evac · .Virtual)*
- `key R`:  borne · rolling · -wise · wise · istically · ward · plays · -first  *(init: most · ische · ischer · Ã · hipster)*
- `key R_z`: -wise · ward · wise · rolling · -first · istically ·  borne · plays  *(init:  EO · ischer · ische · _OK ·  Î)*
- `query S`:  purely ·  mainly ·  freaking ·  basically ·  abound ·  mainstream ·  anymore ·  lately  *(init:  beforehand ·  lately ·  Ikea ·  illegally ·  casually)*
- `query S_z`: -wise ·  neither ·  também · Sidebar ·  bloggers ·  paginator ·  blogger ·  contrary  *(init:  IKE · NSString ·  parce ·  Sponsored ·  Serbia)*
- `query R`:  Susan · imiento ·  linear · /cmd ·  Sy ·  Sym ·  marble ·  Pret  *(init:  FO ·  Ö · quist ·  Lag ·  mosquito)*
- `query R_z`:  Susan · IENT ·  Pret · issement ·  Tent ·  linear · imiento · antly  *(init:  FO ·  Vi ·  VA ·  mosquito · quist)*

**Top keys:**

-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  on the functions of your suit, as well as⟪ today⟫’s operation
-  65K views and 200+ comments.⟪ Tr⟫u is
-  LinkedIn.⏎⏎The best way to appreciate the value of⟪ End⟫orsements
-  earn cryptocurrencies, firewood.⏎⏎⏎2. What is⟪ Pre⟫search?⏎⏎
-  song that IS tied to the series and is about⟪ Rock⟫ Lee (
- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
-  from the same point source is high enough to warrant⟪ epidemi⟫ologic investigation

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  on examining the vari- ables described⟦ above⟧  →   20 EMOTION 529⟪ Binary⟫ options  (0.34, h6)
-  such cases, everything about their profiles is⟦ suspect⟧  →   the best uses of game mechanics⟪ online⟫,  (0.12, h7)
-  to a villain. She creates the central⟦ conflict⟧  →   often musical abilities), she caught⟪ Arch⟫amb  (0.16, h7)
-  which would be most likely to suffer negative⟦ fallout⟧  →   Us china trade war start.⏎⏎⟪Us⟫ china  (0.39, h7)
- . Without limitation, no warranty is given⟦ as⟧  →   limitation, no warranty is given⟪ as⟫ to  (0.59, h6)
-  idiot and go over and talk and what⟦ not⟧  →      And the story continues.⟪ ♥⟫Listening  (0.49, h7)

#### L14 kv3 c82 (head h6) — work 0.019, rate 0.452 | cos(k, init)=0.64, cos(q, init)=0.69, cos(k, q)=+0.54

**Lens reads (trained; init in parentheses):**

- `key S`:  Compliance ·  hostility ·  stressing ·  ethnic ·  compliance ·  compatibility ·  instrumentation ·  elasticity  *(init:  ---------------------------------------------------------------------------- ·  Environment ·  Transport ·  transport · UREMENT)*
- `key S_z`:  stamina ·  elasticity ·  Customs ·  Dependencies ·  plaintext ·  customs ·  curvature ·  susceptibility  *(init: UIColor ·  ---------------------------------------------------------------------------- ·  continuity · _UTIL · .transport)*
- `key R`: /values · ability · abilities · /environment · /actions · /language · manship · /items  *(init: ality · fulness · /values · ability · anness)*
- `key R_z`: ability · abilities · /values · /language ·  Ansi · /actions · /environment · lessness  *(init: ality · ativity · /values · abilities · fulness)*
- `query S`:  understandably ·  undue ·  amidst ·  downright ·  freaking ·  manifested ·  looming ·  inherent  *(init:  influences ·  movement ·  Movement ·  negligible · movement)*
- `query S_z`:  kinetic · 移到 ·  uncertainties · /cm ·  covariance ·  kinetics ·  ~/. ·  endurance  *(init: Movement · urrencies · acting · utm · keeping)*
- `query R`: ché ·  cohesion · aison ·  vibration ·  azimuth ·  asym ·  travelled ·  alignment  *(init:  Tf ·  cohesion ·  Lambert ·  NEC · LB)*
- `query R_z`:  cohesion ·  asym ·  azimuth · ché ·  alignment · aison · nemonic ·  vibration  *(init:  Tf ·  cohesion ·  Lambert ·  NEC ·  freshness)*

**Top keys:**

-  cough. Attention to lifestyle factors such as stress,⟪ posture⟫, and
-  to experience. This list includes experiences, values,⟪ ethics⟫, beliefs
-  were an important part of the recipe, providing unmatched⟪ texture⟫ and mouth
-  into complexes, get modified and eliminated. By observing⟪ dynamics⟫ of proteins
-  and management strategy that encompasses life cycles, inventory,⟪ health⟫ checks,
-  Sixty-seven percent of consum- ers say that⟪ atmosphere⟫ and comfort
-  company’s characteristics, such as its profitability, future⟪ outlook⟫ and asset
- orsements feature, a way to recommend connections'⟪ skills⟫ with a

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  healthy citizens, business development, freedom of⟦ movement⟧  →  , business development, freedom of⟪ movement⟫,  (0.73, h6)
-  so I can't really comment on the⟦ security⟧  →   can't really comment on the⟪ security⟫ aspect  (0.86, h6)
-  important part of the recipe, providing unmatched⟦ texture⟧  →   of the recipe, providing unmatched⟪ texture⟫ and  (0.88, h6)
-  includes experiences, values, ethics, beliefs⟦,⟧  →   experiences, values, ethics,⟪ beliefs⟫,  (0.25, h6)
-  is not consonant with anybody’s enlightened⟦ self⟧  →   consonant with the enlightened self⟪-interest⟫ of  (0.75, h7)
-  percent of consum- ers say that atmosphere⟦ and⟧  →   of consum- ers say that⟪ atmosphere⟫ and  (0.34, h6)

### L14 kv4

#### L14 kv4 c106 (head h9) — work 0.019, rate 0.498 | cos(k, init)=0.70, cos(q, init)=0.55, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`: Her ·  Her · His · she · She · \tmy · \ta · My  *(init: My · Her ·  My · (my ·  Her)*
- `key S_z`: his · Her · .some · His · \tmy ·  Her · \ta · (my  *(init: (my ·  my · .Our ·  Her · Her)*
- `key R`: ighbor · upa · archy · \x92 · esthetic · rror · pes · pong  *(init: ptron · iversary · \x92 · inerary ·  ${)*
- `key R_z`: upa · ighbor · esthetic · editary · quals · .We · Portrait · IALIZED  *(init: ptron · \x1e · .ver ·  ${ · iversary)*
- `query S`:  purely ·  huge ·  very ·  somehow ·  kinda ·  sheer ·  totally ·  HUGE  *(init: “My ·  My ·  Our · "My · My)*
- `query S_z`: “Our · their · (the · same · Their · /the ·  noe ·  aller  *(init: “My · -my · "My ·  Qué · /the)*
- `query R`: ersion ·  underlying ·  war ·  Wich · /her · ighbor · /no ·  Her  *(init:  hundred ·  ${ · /-- · yclopedia · ${)*
- `query R_z`: ersion ·  Wich · ighbor ·  underlying · /her · /no ·  Her ·  war  *(init:  hundred ·  ${ · /-- · ¡ · ()})*

**Top keys:**

-  is Kinng with an Irish jig.⏎⏎Instantly⟪ An⟫u Malik
-  opinion, but such intemperate opinion took the⟪ she⟫en away
-  that disrupts blood flow to the brain. An⟪ an⟫oxic brain
-  will never be finished. This is asset management for⟪ your⟫ data.
- , we ⏎      were given these response. "⟪he⟫heh
-  Pfeiffer, Ph.D., M.D.⏎⟪Our⟫ grateful acknowledgement
-     Soya Isoflavones are derived from⟪ so⟫ya beans
-  all else fails, you can use something like goto⟪ my⟫ pc.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  but such intemperate opinion took the⟦ she⟧  →   intemperate opinion took the⟪ she⟫en  (0.86, h9)
-  6. Go! Go! Here⟦ We⟧  →  . Go! Go! Here⟪ We⟫ Go  (0.55, h9)
- s blood flow to the brain. An⟦ an⟧  →   flow to the brain. An⟪ an⟫oxic  (0.91, h9)
-  ⏎      were given these response. "⟦he⟧  →   were given these response. "⟪he⟫he  (0.61, h9)
- , refuse and hockey excrement.⏎⏎Le⟦a⟧  →   and hockey excrement.⏎⏎Le⟪a⟫fl  (0.78, h9)
- ng with an Irish jig.⏎⏎Instantly⟦ An⟧  →   an Irish jig.⏎⏎Instantly⟪ An⟫u  (0.82, h9)

#### L14 kv4 c44 (head h8) — work 0.017, rate 0.398 | cos(k, init)=0.53, cos(q, init)=0.57, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`:  diesel ·  Saddam ·  psychedelic ·  raster ·  Jelly ·  dopamine ·  Turbo ·  terra  *(init:  Colombian · Georgia ·  Cognitive ·  Colombia ·  Polynomial)*
- `key S_z`:  Puerto ·  asthma ·  raster ·  diesel ·  terra ·  ruby ·  Tcl · .Azure  *(init:  Colombian ·  Cognitive ·  MATLAB ·  Colombia ·  Colleg)*
- `key R`: ´s · ’s · 's · -specific · ware ·  versus ·  vars · -related  *(init: -level · ische · ola · -induced · idade)*
- `key R_z`: ´s · -specific · ’s · abad · edith · -related ·  Harr · 's  *(init: -level ·  grandma · ola · iteit · ische)*
- `query S`:  somehow ·  freaking ·  HUGE ·  arguably ·  hopefully ·  vastly ·  abound ·  daunting  *(init:  freaking ·  hopefully ·  badass ·  somehow ·  supposedly)*
- `query S_z`:  Jonas ·  Singleton ·  Gallagher ·  alan ·  Olsen ·  squash ·  volcanic ·  comedian  *(init:  whistleblower ·  drummer ·  comedian ·  underrated ·  holog)*
- `query R`:  the ·  these · abe · dom ·  each ·  a · rw · btn  *(init:  the ·  another ·  these ·  Mrs ·  Mr)*
- `query R_z`:  the ·  each ·  these · dom ·  a · rw · btn · abe  *(init:  the · puts ·  another ·  Mrs ·  these)*

**Top keys:**

- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
- . Everyone is living together at Fraser's Ridge.⟪ Jamie⟫ gets called
- ⏎⏎Last quarter I pointed out the biggest difference between⟪ EA⟫ and Activ
-  is Hall on wheels...⏎⏎It's almost as if⟪ Taylor⟫ Hall is
-  till after day 20.⏎⏎Any advice? Would⟪ soy⟫ balance me
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
-  song that IS tied to the series and is about⟪ Rock⟫ Lee (
-  Paper Sonora, Mexico was the ideal location for⟪ Guill⟫ermo’s

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of Guillermo’s distributors. One of⟦ Guill⟧  →  ermo’s distributors. One of⟪ Guill⟫ermo  (0.63, h9)
- , Tru Def made his debut at⟦ SX⟧  →  u Def made his debut at⟪ SX⟫SW  (0.99, h9)
-  how vacuous the surface the inside of⟦ IKE⟧  →  uous the surface the inside of⟪ IKE⟫A  (0.42, h9)
-  editor about the "thought police." And⟦ Pope⟧  →   the "thought police." And⟪ Pope⟫hat  (0.93, h9)
-  But it's clear from the conversation with⟦ Nic⟧  →  's clear from the conversation with⟪ Nic⟫odem  (0.97, h9)
-  hockey/pop music analogy, does this mean⟦ Sidney⟧  →   music analogy, does this mean⟪ Sidney⟫ Crosby  (0.90, h9)

#### L14 kv4 c113 (head h9) — work 0.015, rate 0.502 | cos(k, init)=0.45, cos(q, init)=0.47, cos(k, q)=+0.52

**Lens reads (trained; init in parentheses):**

- `key S`: Health · paper · rier · health · -high · woman · house · Knight  *(init:  mesh ·  jaw · sj ·  chunk ·  blob)*
- `key S_z`: rier · iday · han · zee · ahan · allas · house · mary  *(init: sj · jaw ·  mesh ·  jaw ·  knight)*
- `key R`:  gr · ault · ovsky · idth · er · eu · odge · iff  *(init: uld · enge · orld · esian · -era)*
- `key R_z`:  gr ·  centrally · /grpc · Introduction · .readyState · Notice · ,K ·  multipart  *(init: uld · enge · Posted · degree ·  OMIT)*
- `query S`:  sheer ·  hefty ·  largely ·  wreak ·  shy ·  beck ·  freaking · heavy  *(init:  weird ·  kinda ·  raw ·  sm ·  mainly)*
- `query S_z`: wer · rey ·  pr ·  Pan · igh · reak · -high ·  exon  *(init:  over ·  TW ·  tw ·  sm ·  tg)*
- `query R`: ...\n\n\n · hea · ‐ · ‑ · she ·  she · \\- · ocking  *(init:  interle · oods · eor · ...\n\n\n · eph)*
- `query R_z`: hea · she · imentary · ocking ·  she · ‐ · heck · ô  *(init:  interle · eor · oods · ...\n\n\n · eph)*

**Top keys:**

- 26 (2004)⏎⏎by Ronald W. Gl⟪ensor⟫ & Kenneth
-  ground rules. Sophie (Mélissa Dés⟪orm⟫eaux
- ⏎⏎Key Concepts⏎Three marks of existence⏎Sk⟪and⟫ha ·
-  Article⏎⏎⏎Highlight and copy the desired format.⏎⏎E⟪ID⟫ Johnson JR
-  something about climate change or adapt, said Ana V⟪iced⟫o-C
- selfishly and achieve great heights beyond imagination. Tr⟪u⟫ Def and
- ing covariation in judgment. 6 Sch⟪att⟫ner,
-  love a comment every so often <<⏎⏎Shir⟪itsu⟫ Ebisu

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Sophie (Mélissa Désorm⟦e⟧  →  Mélissa Désorm⟪e⟫aux  (0.90, h9)
-  Concepts⏎Three marks of existence⏎Sk⟦and⟧  →  Three marks of existence⏎Sk⟪and⟫ha  (0.94, h9)
-  have fallen behind the curve. Blake De⟦W⟧  →   behind the curve. Blake De⟪W⟫itt  (1.00, h9)
-  eat.' " -- 2 Thess⟦alon⟧  →   " -- 2 Thess⟪alon⟫ians  (0.99, h9)
-  climate change or adapt, said Ana V⟦iced⟧  →   or adapt, said Ana V⟪iced⟫o  (0.99, h9)
-  bases in the two countries.⏎⏎Venez⟦uel⟧  →   the two countries.⏎⏎Venez⟪uel⟫an  (0.96, h9)

#### L14 kv4 c36 (head h9) — work 0.014, rate 0.514 | cos(k, init)=0.26, cos(q, init)=0.14, cos(k, q)=+0.60

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · """\r\n\r\n · """\n\n · "]= · '})\n\n · ]\r\n\r\n · ')\r\n\r\n · ])\r\n\r\n  *(init: ”。 · "},\n · ？” · ."),\n · .".)*
- `key S_z`: "]= · }< · =end · _rules · tbody · ="+ · import · })(  *(init:  (). · !. · ── · +. · ”.)*
- `key R`:  other ·  the · other ·  particular ·  these ·  many · ё · /her  *(init:  The ·  This ·  They ·  Similarly ·  Though)*
- `key R_z`:  other · other ·  many · ё · /if · such ·  these · )\n\n\n\n\n\n\n\n  *(init:  The ·  This ·  Although ·  Though ·  They)*
- `query S`:  freaking ·  basically ·  supposedly ·  abound ·  mainly ·  largely ·  kinda ·  mostly  *(init: -signed · -One · Row · aron · .Order)*
- `query S_z`:  each ·  various ·  weaving ·  Inflate ·  afford ·  telling ·  chewing ·  explaining  *(init: -One · rowning · -one · -signed · -handed)*
- `query R`:  the ·  these ·  this ·  many ·  other ·  ..."\n · ......\n\n · gie  *(init:  these ·  this ·  some ·  fewer · planet)*
- `query R_z`:  the ·  these ·  this ·  many ·  other · ......\n\n ·  another ·  a  *(init:  some ·  these ·  this ·  many ·  fewer)*

**Top keys:**

-  The videos can be too hard to find. But⟪ with⟫ Martell
- never heard of the term "back casting"...and⟪ your⟫ point being
-  I think it should be shifted. At the end⟪ of⟫ the day
-  of production. The initial costs would be substantial and⟪ in⟫ addition the
- ." Family dining has changed dramati- cally⟪ over⟫ the past
- , the first syllable, shi, and⟪ in⟫ the case
-  Gandhi was anti Dalit and a scoundrel⟪.⟫ Well her
-  the delivery has left the bowler's hand.⟪ In⟫ cricket this

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  first syllable, shi, and⟦ in⟧  →  able, shi, and⟪ in⟫ the  (0.63, h9)
-  search Youtube for veteran info," said Carey⟦.⟧  →   for veteran info," said Carey⟪.⟫ "  (0.44, h9)
-  the 1037 APPLYING JAVA Page⟦ ⟧  →  1037 APPLYING JAVA Page⟪ ⟫106  (0.98, h9)
- 's foreign policy, if there is one⟦ at⟧  →   policy, if there is one⟪ at⟫ all  (0.66, h9)
-  read?⏎I'll never read the Lord⟦ of⟧  →  I'll never read the Lord⟪ of⟫ the  (0.92, h9)
-  life and it's sorrow. The choices⟦ are⟧  →   it's sorrow. The choices⟪ are⟫ all  (0.77, h9)

### L14 kv5

#### L14 kv5 c93 (head h11) — work 0.042, rate 0.462 | cos(k, init)=0.17, cos(q, init)=0.04, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  stup ·  Adri ·  Gl ·  subdiv ·  gri ·  Gr ·  suk ·  vr  *(init: \n                        \n ·         \n    \n · :\n\n\n\n\n\n · 56 · \t\t\r\n\t\t\r\n)*
- `key S_z`: ogl ·  resp ·  excl ·  subdiv · \tresp ·  supp · .Br ·  disg  *(init: \n                        \n · eg · ="\\ · \t\n\t\t\n ·         \n    \n)*
- `key R`: atto · ulations · ulators · PIC · ced · pp · ves · dex  *(init:  etc · ….. ·  …. · ential · rending)*
- `key R_z`: PIC · ulations · SIM · ulators · Evt · ulated ·  Ir · ced  *(init:  wr · ….. · izione · summary ·  summary)*
- `query S`:  abound ·  looming ·  freaking ·  somehow ·  downright ·  kinda ·  petty ·  hugely  *(init: ){\n · .H · """\n · ')}\n · """\r\n\r\n)*
- `query S_z`:  vero ·  Shir ·  Vive ·  vive ·  quasi ·  Pune ·  pou ·  quem  *(init: /></ · .DOWN · .Min · /min ·  ##)*
- `query R`:  Extr · ****\n ·  priorit ·  diz · ponent ·  suck · ouce · idor  *(init:  Worship · asu · aal · op · hel)*
- `query R_z`:  Extr · omm ·  priorit · ****\n · ponent · whel · ++++++++ · udu  *(init: asu ·  WARNING · mares · ema ·  complication)*

**Top keys:**

- . Rather than hide it away, I'm including⟪ rebut⟫tals
- # is primeau, colton orr,⟪ ex⟫elby
-  enough.⏎⏎⏎Is e-learning caught in the glare and⟪ sway⟫ of simply
-  7803⏎    5020 Bergen⏎⏎⟪pro⟫teome
-  as strong so for instance I had my dd on⟪ cl⟫omid 
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
-  Glove last year yet was not offered arbitration.⟪ De⟫Witt
- ia" is an inadequate and misleading diagnosis."Dis⟪per⟫ceptions of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  if you are pregnant or breast-feeding⟦,⟧  →   such as stomach problems, and⟪ par⟫acet  (0.27, h11)
-  simply allow RDC connections locally.⏎⏎share⟦¦⟧  →  Thanks in advanced!!⏎⏎share¦⟪im⟫prove  (0.77, h11)
-  rain. In case there is a shot⟦ at⟧  →   effortlessly done without any snow and⟪ down⟫pour  (0.28, h11)
- , you'll find more options.⏎⏎share⟦¦⟧  →   any data loss.⏎⏎share¦⟪im⟫prove  (0.98, h11)
-  eyed and reminiscent, I burrp,⟦ I⟧  →  ary eyed and reminiscent, I⟪ bur⟫rp  (0.51, h11)
-  you need, at what frequency.⏎⏎share⟦¦⟧  →  /⏎⏎Other suggestions?⏎⏎share¦⟪im⟫prove  (0.97, h11)

#### L14 kv5 c60 (head h11) — work 0.027, rate 0.486 | cos(k, init)=0.22, cos(q, init)=0.47, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`:  ak · Ak ·  Ak · (resultado · .\n\n\n\n\n\n\n\n\n\n\n\n · aptive ·  Adaptive ·  nik  *(init:  ak · Gl ·  Gl · dbl ·  suk)*
- `key S_z`:  ak · _PREF · .\n\n\n\n\n\n\n\n\n\n\n\n · (klass · Ak · aptive · ['__ · :"+  *(init: /gl · ogl ·  suk ·  Gl · Gl)*
- `key R`: ô ·  ``( · \x1d · ################################################################################\n ·  `` · _'+ · î · CAT  *(init:  neither · ann ·  someone · ict · aped)*
- `key R_z`: ')-> · ################################################################################\n · \x1d · _'+ · CAT · Witness · \x1c · IOS  *(init: getText · loading ·  BOARD · indle · ict)*
- `query S`:  freaking ·  supposedly ·  basically ·  eclectic ·  pervasive ·  supreme ·  badass ·  democratic  *(init:  freaking ·  kinda ·  badass ·  looming ·  abound)*
- `query S_z`:  democratic ·  firebase ·  esa ·  Berkeley ·  vera ·  autistic ·  japanese ·  vaccinated  *(init:  volcanic ·  vero ·  beige ·  visceral ·  covenant)*
- `query R`: abilit ·  "\n\n ·  ”\n\n ·  quasi ·  пол ·  physical ·  agr ·  determin  *(init: ++++++++ ·  worth ·  compreh ·  Asked ·  breat)*
- `query R_z`: abilit ·  пол ·  quasi ·  "\n\n ·  ”\n\n ·  stabil ·  agr ·  ann  *(init: ++++++++ ·  worth ·  compreh ·  sei ·  ®)*

**Top keys:**

-  "Tru Society" and their clothing line "⟪Auf⟫stand".
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- hisattva⏎Four Stages of Enlightenment⏎⟪Param⟫is ·
-  limited accuracy and resolving power of conventional methods such as⟪ pul⟫sed-field
-  are conducting our research primarily in b⟪udd⟫ing 
-  favorable tax treatment for the league will transform them into⟪ quasi⟫-governmental
-  for more than a couple of days at a time⟪.⏎⏎⟫On average
-  there.⏎Among them, four are wearing the same⟪ combat⟫ant suits

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- -governmental agencies.⏎⏎And if they aren⟦'t⟧  →   the league will transform them into⟪ quasi⟫-government  (0.56, h11)
-  or an Accredited Practising Dietitian⟦ (⟧  →   Accredited Practising Dietitian⟪ (⟫as  (0.83, h10)
-  search for minor variables like this. –⟦ ⟧  →   minor variables like this. –⟪ ⟫ ch  (0.63, h10)
-  exploited a security flaw in Facebook’s “⟦View⟧  →   security flaw in Facebook’s “⟪View⟫ As  (0.34, h10)
-  work. Surprising how a learned woman⟦ like⟧  →   Gandhi by the young poet,⟪ Ms⟫ Me  (0.31, h11)
-  in has improved. They have done a⟦ better⟧  →   visit. You have to sat⟪-⟫ is  (0.17, h11)

#### L14 kv5 c43 (head h10) — work 0.021, rate 0.443 | cos(k, init)=0.42, cos(q, init)=0.69, cos(k, q)=+0.49

**Lens reads (trained; init in parentheses):**

- `key S`:  Chamber ·  Battery ·  troll ·  pasture ·  chamber ·  lounge ·  glass ·  bread  *(init:  business ·  network ·  language ·  Business ·  technology)*
- `key S_z`:  Tours ·  congress · Congress ·  Chamber ·  telescope ·  bridge ·  Collector ·  PROCESS  *(init: business ·  BUSINESS ·  business · ISTORY ·  language)*
- `key R`:  without ·  with ·  while ·  and ·  since ·  as ·  whose ·  instead  *(init:  without ·  as ·  of ·  with · eer)*
- `key R_z`:  without ·  with ·  as ·  at ·  since ·  in ·  while ·  whose  *(init:  without ·  as ·  with ·  of · keeping)*
- `query S`:  abound ·  frankly ·  squarely ·  hopefully ·  angst ·  vastly ·  badass ·  freaking  *(init:  stuff ·  folks ·  hopefully ·  thereafter ·  whatsoever)*
- `query S_z`:  railing ·  decking ·  excursion ·  parses ·  keeper ·  linkage ·  tripod ·  pore  *(init:  mileage ·  browsers ·  linkage ·  legislature ·  footnote)*
- `query R`:  in ·  since ·  while ·  and ·  with ·  when ·  because ·  during  *(init:  in ·  and ·  as ·  but ·  with)*
- `query R_z`:  in ·  since ·  and ·  with ·  when ·  while ·  because ·  during  *(init:  in ·  and ·  as ·  with ·  but)*

**Top keys:**

- landers is now a $1.5 billion dollar⟪ franchise⟫. The
-  whites in cocktail recipes⏎⏎Raw eggs are all the⟪ rage⟫ these days
-  will receive $2,000 and two high school⟪ credits⟫. According
- , I too wanted to build a solar-powered tiny⟪ house⟫. But
-  scored last night he was giving the boots to Leaf⟪ brass⟫. However
-  that are part of the vast Orchidaceae⟪ family⟫. L
-  a close, cybersecurity breaches continued unabated to make⟪ headlines⟫ and causing
-  renovated, get some down time to search for certain⟪ stores⟫ where you

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Jesus would be returning in the next few⟦ years⟧  →   be returning in the next few⟪ years⟫,  (0.66, h10)
- . This is the first time reading the⟦ series⟧  →   is the first time reading the⟪ series⟫ that  (0.19, h10)
-  Lee (who’s not even a main⟦ character⟧  →  who’s not even a main⟪ character⟫ as  (0.56, h10)
-  I am obsessed with this⟦ genre⟧  →   obsessed with this⟪ genre⟫ right  (0.48, h10)
-  why Indian Idol is becoming such a compelling⟦ show⟧  →   Idol is becoming such a compelling⟪ show⟫.  (0.57, h10)
-  the Dodgers appear to have fallen behind the⟦ curve⟧  →   appear to have fallen behind the⟪ curve⟫.  (0.38, h10)

#### L14 kv5 c19 (head h10) — work 0.020, rate 0.403 | cos(k, init)=0.51, cos(q, init)=0.89, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`: Thr ·  Thr ·  Op ·  Thi ·  Steph · \t\t\n\t\t\n ·  Andr ·  slid  *(init:  Carlson · Gl · cu ·  Carson · 363)*
- `key S_z`:  stati ·  Andr · Thr ·  Thr ·  › ·  donn ·  Stam · ・  *(init:  Carlson ·  docker · _cg ·  Carson ·  chor)*
- `key R`: 1 · 5 · 3 · 4 · 2 · 7 · 25 · 10  *(init: 1 · 2 · 4 · 3 · 10)*
- `key R_z`: 1 · 5 · 3 · 25 · 4 · 7 · 2 · 30  *(init: 2 · 1 · 4 · 10 · 3)*
- `query S`:  vs ·  Jr ·  vol ·  lol ·  Capt ·  stagn ·  Insp ·  Jan  *(init:  Jr ·  vs ·  Feb ·  Jan ·  vol)*
- `query S_z`:  vol ·  Jan ·  vs ·  Ft ·  nov ·  Gov ·  adj ·  zh  *(init:  Jr ·  Jan ·  Feb ·  vs ·  Ft)*
- `query R`: ½ · .x · ¼ · .X · . · .xx · ¾ · .,  *(init: ½ · ¼ · .x · .X · .)*
- `query R_z`: ½ · .x · . · ¼ · .X · ., · .xx · ./  *(init: ½ · .x · ¼ · .X · .xx)*

**Top keys:**

- ceptions of unknown cause" is a better term.⟪ ⟫1.⏎
- .⏎⏎Females lay 100–300 eggs,⟪ ⟫4–
- %?⏎⏎⏎⏎⏎⏎⏎One litre of water was mixed to⟪ ⟫3 litres
-  and it helps that they've known each other for⟪ ⟫11 years
- 20 EMOTION 529 Binary options 100 free⟪ ⟫531 
-  how much historical daily data would be optimal(bet⟪ ⟫2 weeks
-  means well trained up on this because this is my⟪ ⟫1st
-  to work out your individual recommended daily intake.⏎⏎Step⟪ ⟫1:

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of up to 114 mm (⟦4⟧  →   a wingspan of up to⟪ ⟫114  (0.99, h10)
-  ranges from 1.1 to ⟦1⟧  →  ary stones are present in about⟪ ⟫1  (0.41, h10)
-  • Fix Version/s: 0.⟦14⟧  →   2. HADOOP⟪-⟫126  (0.82, h10)
-  will be the longest in Colombia at ⟦3⟧  →   regional hub for operations. On⟪ ⟫14  (0.34, h10)
- , and Skylanders is now a $⟦1⟧  →   Stories Of The Week (August⟪ ⟫3  (0.37, h10)
-  Find your daily activity level:⏎⏎  ⟦1⟧  →   your daily activity level:⏎⏎ ⟪ ⟫1  (0.59, h10)

### L14 kv6

#### L14 kv6 c37 (head h12) — work 0.040, rate 0.329 | cos(k, init)=0.33, cos(q, init)=0.55, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`: “. ·  prm · /demo ·  Demo ·  demo · \\: · — ·  ($)  *(init: ')] · Partition · Representation · Properties · Simulation)*
- `key S_z`: /demo · \\: · äm ·  Exam ·  Demo · ”; · — · "—  *(init: Representation · constitution · letion · ------------------------------ · --------)*
- `key R`: \text · \ufeff · 1 · ** · \x08 ·  &# · fully · 以下  *(init: fern · avl · porte · atr · ż)*
- `key R_z`: 1 · \text · \ufeff · 一个 · ially · ### · öt · 11  *(init: fern · avl · atr · porte · ż)*
- `query S`:  angst ·  Ironically ·  squarely ·  clums ·  freaking ·  blatantly ·  wasn ·  oddly  *(init:  cleanly ·  protr ·  instinct ·  unfortunately ·  disgust)*
- `query S_z`:  Emm ·  Didn ·  Isn ·  Ev ·  Cros ·  Doesn · lod · .How  *(init:  uncon ·  Illustr ·  Obst ·  Constructs ·  Christoph)*
- `query R`: amp · nt · 1 · an · 2 · ump · ural · orns  *(init: elf ·  Leg · arm · ird ·  An)*
- `query R_z`: nt · amp · ural · 1 · ump · an · ist · oper  *(init: thin · istr ·  Leg · ird · emb)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
- ceptions of unknown cause" is a better term.⟪ ⟫1.⏎
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  that now has 65K views and⟦ ⟧  →   has 65K views and⟪ ⟫200  (0.54, h12)
-  the Dow Jones industrial average plunged more than⟦ ⟧  →   Jones industrial average plunged more than⟪ ⟫572  (0.74, h12)
- ⏎  2. HADOOP⟦-⟧  →   2. HADOOP⟪-⟫126  (1.00, h12)
-  net income would soar and increase more than⟦ ⟧  →   would soar and increase more than⟪ ⟫400  (0.66, h12)
-  part of a single genus comprising only about⟦ ⟧  →   a single genus comprising only about⟪ ⟫100  (0.91, h12)
-  to seeing in the mirror. From Equation⟦ ⟧  →   al and social consequences. CHAPTER⟪ ⟫20  (0.24, h12)

#### L14 kv6 c127 (head h12) — work 0.031, rate 0.406 | cos(k, init)=0.07, cos(q, init)=0.17, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`:  Structure ·  task ·  structure ·  project ·  connection ·  Task ·  message ·  ticket  *(init: /y ·  SL · Di ·  sd · (sd)*
- `key S_z`:  Route ·  Region · .Track · \timage ·  route ·  Culture · .resource ·  Source  *(init:  spi ·  pulse ·  Spi · /y · .spin)*
- `key R`: less · mate · mates · (s · sto · able · lifting · lessness  *(init: ively · amat · lify · uated · ollow)*
- `key R_z`: less · mate · mates · lessness · UD · (s · -wise · boats  *(init: -sort · idy · ively · amat · ollow)*
- `query S`: """\r\n\r\n · '))\n\n\n · ()))\n\n · ')\r\n\r\n · """\n\n · "\n\n\n · })\n\n\n · ,F  *(init: ."""\n · """\r\n\r\n · ,...\n\n · """\n\n · )))\n\n)*
- `query S_z`: $', · "}, · ()), · USE · _DATA · =http · ENE · ela  *(init: icons · .Pr · chw · emics · rams)*
- `query R`:  zich ·  Was · ?>< · _was ·  shall · porno · offer · ând  *(init: enie · dee · resher · zar · zza)*
- `query R_z`:  zich ·  Was ·  WAS ·  precisa · _was ·  did · porno · ANY  *(init: enie · zar ·  is ·  did · resher)*

**Top keys:**

- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
-  feels like a colic. Most often, sudden⟪ meal⟫-time swelling
-  down time to search for certain stores where you can⟪ track⟫ down the
-  illness is small, can be a daunting task.⟪ Management⟫ will always
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
- In technical analysis, we may use confluence of⟪ direction⟫ for 
- ⏎⏎Center for Problem-Oriented Policing⏎⏎⟪Power⟫d by
-  record in the National League. People have blamed the⟪ team⟫'s poor

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and directs the singers. Martin (Alex⟦andre⟧  →   Marion-Rivard and Alexandre⟪ Land⟫ry  (0.93, h13)
-  in MAO (monoamine oxidase⟦)⏎⟧  →  , anti-viral drugs⏎⟪Plate⟫lets  (0.16, h13)
-  to save as they are the solid ones⟦.⏎⏎⟧  →   the materials that you need.⏎⏎⟪House⟫ Ren  (0.27, h13)
-  night, BUT A COMMAND. YES,⟦ A⟧  →   to each night, BUT A⟪ COMMAND⟫.  (0.46, h13)
- Less Vocal)⏎  9. Stard⟦ust⟧  →    4. Stardust⟪ Light⟫ (  (0.76, h13)
-  diagnoses.⏎⏎Treatment is initially directed to hal⟦ting⟧  →  ic. Most often, sudden⟪ meal⟫-time  (0.21, h13)

#### L14 kv6 c64 (head h13) — work 0.025, rate 0.416 | cos(k, init)=0.56, cos(q, init)=0.65, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`:  Case ·  Structure · \tmessage · Case · (state ·  message ·  Feature ·  connection  *(init:  question ·  Parameter ·  parameter ·  component ·  Section)*
- `key S_z`: (state · case · \tcase · state · Case · Section · .resource · (command  *(init:  question · (Display · (question · .Question · _OPTION)*
- `key R`: (s · less · alist · ings · liest · mates · /functions · /method  *(init: (s · lets · (es · ings · isations)*
- `key R_z`: (s · alist · less · liest · ings · sth · -setting · rant  *(init: (s · lets ·  Dou · isations · builder)*
- `query S`:  freaking ·  looming ·  petty ·  questionable ·  badass ·  scary ·  miscellaneous ·  worldly  *(init:  propaganda ·  freaking ·  pioneer ·  badass ·  priceless)*
- `query S_z`:  media · legal ·  proxy ·  bezier ·  forensic ·  automotive · political ·  crypto  *(init: hardware ·  hardware ·  hormonal ·  Hardware · -media)*
- `query R`:  series ·  framework ·  affair ·  regimen ·  timeline ·  situation ·  relationship ·  timeframe  *(init:  relationship ·  structure ·  solution ·  situation ·  arrangement)*
- `query R_z`:  framework ·  situation ·  affair ·  series ·  regimen ·  timeline ·  timeframe ·  relationship  *(init:  structure ·  relationship ·  framework ·  solution ·  contribution)*

**Top keys:**

-  These problems, which are beyond the scope of this⟪ guide⟫, include
-  our application data-mine Youtube to create a Veterans⟪ channel⟫ that pulls
- ing protein dynamics - a “life⟪ record⟫” of
- .⏎⏎An audience comes prepared with expectations and has a⟪ list⟫ of things
- A screen starts up before my eyes, and my⟪ field⟫ of vision
- , so you can make an informed decision about your⟪ build⟫.⏎⏎9
-  rifle. The company takes its time, picks its⟪ target⟫ and its
- It’s common for business owners to have a different⟪ value⟫ in mind

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a Jupiter transit. Carry out the astro⟦logical⟧  →   to expect from the astrological⟪ influence⟫.  (0.20, h13)
-  that tomorrow may be entirely different. One⟦ such⟧  →   gaping wound untouched. A strategic⟪ initiative⟫ for  (0.34, h13)
- our results are relevant for a wider⟦ research⟧  →   are relevant for a wider⟪ research⟫ community  (0.72, h13)
- -sided headache, and many people with a⟦ migraine⟧  →   throbbing. Also, migraine⟪ attacks⟫ usually  (0.29, h13)
-  and put on an outstanding performance. The⟦ same⟧  →  , Tru performed his best⟪ set⟫ yet  (0.24, h13)
-  application data-mine Youtube to create a⟦ Veterans⟧  →   TV, we can make our⟪ application⟫ data  (0.08, h13)

#### L14 kv6 c90 (head h13) — work 0.019, rate 0.495 | cos(k, init)=0.56, cos(q, init)=0.48, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`:  Intersection · Transformation · Processing · (weather · (surface ·  Transformation · .Document ·  Production  *(init: :'+ · Craft · /'+ ·  fostering · '))\n\n\n)*
- `key S_z`: (weather · /environment · =config · .Environment ·  ------------------------------------------------------------------------------------------------ · LineEdit ·  errorMessage ·  Intersection  *(init: /'+ ·  centres ·  custom · Preview ·  getCurrent)*
- `key R`: \n\n\n\n\n\n · istically ·  itself · ividad ·  freaking · USD · plays · ivamente  *(init: fully · lessly · though · ivy · wards)*
- `key R_z`: istically · \n\n\n\n\n\n · ividad ·  itself · IOS ·  freaking · ivamente · ей  *(init: fully · though · ivy · lessly · wards)*
- `query S`:  burgeoning ·  spirituality ·  rampant ·  literally ·  freaking ·  debilitating ·  badass ·  empowerment  *(init:  Brewers ·  Benghazi ·  breweries ·  militias ·  influencers)*
- `query S_z`:  pipelines ·  Battlefield · _latency · bellion ·  breweries ·  spirituality ·  Pavilion · Interfaces  *(init:  Benghazi · ophilia ·  breweries ·  Brewer · ocoder)*
- `query R`:  functionality ·  both · uit · unya ·  ostensibly ·  indirectly · .appspot ·  technology  *(init:  locally ·  personally ·  nightly ·  headquartered ·  nationwide)*
- `query R_z`:  functionality · unya ·  both ·  indirectly · .appspot · uit · ously ·  ostensibly  *(init:  locally ·  nightly ·  personally ·  under ·  nationwide)*

**Top keys:**

-  an interactive relationship among tourists, local businesses, and⟪ host⟫ governments and
-  checking the map for ten minutes, I arrive at⟪ Depart⟫ure Ward
- ivard in the title role was a risk that⟪ paid⟫ off,
- ision's next new IP, Bungie's⟪ Destiny⟫, is
-  stones give rise to a progression of symptoms due to⟪ block⟫age of
-  Canadian warplanes are bombing Iraq and Syria. And⟪ last⟫ week,
-  replicas. The media itself is in bed with Leaf⟪ organization⟫, so
-  more people with headaches.⏎However, some people develop⟪ side⟫-effects such

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  damage. Think of what Activision has⟦ coming⟧  →   Think of what Activision has⟪ coming⟫ to  (0.43, h13)
-  the U. S. needs China more⟦ than⟧  →   would not be a disaster for⟪ China⟫,  (0.29, h13)
-  by LH (Luteinizing hormone⟦)⟧  →  . Your body then kick starts⟪ production⟫ of  (0.29, h13)
- , as tourists’ numbers grow, so⟦ too⟧  →   Furthermore, as tourists’ numbers⟪ grow⟫,  (0.31, h13)
-  Youtube is a search engine, and video⟦ SEO⟧  →   don't search Youtube for veteran⟪ info⟫,"  (0.19, h13)
-  know I'm the minority in this situation⟦!⟧  →   know how I did that.⟪ haha⟫ So  (0.26, h13)

### L14 kv7

#### L14 kv7 c113 (head h15) — work 0.086, rate 0.423 | cos(k, init)=0.56, cos(q, init)=0.86, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  😉\n\n ·  ;)\n\n · —\n\n · ~\n\n · .")\r\n ·  🙂\n\n · ._\n\n · \u200b\n\n  *(init:  Mah ·  Nag ·  🙂\n\n ·  Naw · .N)*
- `key S_z`: —\n\n · .")\r\n · .*\n\n ·  =\n\n · .*;\n\n · .")]\n · ._\n\n ·  {\n\n\n  *(init:  Naw ·  McN ·  Mehr ·  nag ·  Naj)*
- `key R`: \xa0 · \u200b\n\n · Â ·  &# · \xa0\n · `` · \ufeff · î  *(init:  Nx · drop ·     · (M · (N)*
- `key R_z`: \u200b\n\n · Â · î · \xa0 · ein · The · âm · \ufeff  *(init:  Nx · Nx · drop · mun · (N)*
- `query S`:  stuff ·  abound ·  nowadays ·  somehow ·  merely ·  itself ·  usual ·  miscellaneous  *(init:  stuff ·  weird ·  selfish ·  nasty ·  fuss)*
- `query S_z`: 造 ·  mover · _mem ·  Mouth ·  suc · 户 ·  saver · bmp  *(init: 造 ·  sund ·  mig ·  mover · 报)*
- `query R`: \n · \n\n · \r\n · \n\n\n · \n\n\n\n · \n    \n · "\n · \r\n\r\n  *(init: \n · \n\n · \r\n · \n\n\n · \n\n\n\n)*
- `query R_z`: \n · \n\n · \r\n · \n\n\n · \n\n\n\n · \n    \n · "\n · \n            \n  *(init: \n\n · \n · \r\n · \n\n\n\n · \n\n\n)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
-  Free Speech, and Other Things People Don't Get⟪⏎⏎⟫By William
- 's do it!' and then it happened". ⟪⏎⏎⟫Two guys
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  15 '13 at 12:⟦42⟧  →   the 2-minute tour ×⟪⏎⏎⟫In  (0.25, h15)
-  be that person they look up to".⟦ ⟧  →   and then it happened". ⟪⏎⏎⟫Two  (0.63, h15)
-  of Living in a Solar-Powered Tiny⟦ House⟧  →  't let this article discourage you⟪!⏎⏎⟫So  (0.34, h15)
-  to avoid problems or a return trip.⟦6⟧  →  ensor & Kenneth J. Peak⟪⏎⏎⟫The  (0.15, h15)
-  marked the holes with a pen.⏎⏎Black⟦ hole⟧  →  The IKEA TV console hack⟪⏎⏎⏎⏎⟫   (0.16, h15)
-  to this threat to their security.⏎⏎Military⟦ changes⟧  →   Oct / Nov 2009⟪⏎⏎⟫Pin  (0.38, h15)

#### L14 kv7 c90 (head h14) — work 0.038, rate 0.402 | cos(k, init)=0.76, cos(q, init)=0.67, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  P · \tV ·  V ·  W · :T · ,P ·  M · _V  *(init: ,F · ,H · ,D · \tK · _QU)*
- `key S_z`: "P · [V · :T · :P · [F · \tV · "G · "F  *(init:  Muj · [Z · [U · [V ·  Ou)*
- `key R`: /F · /V · hill · /N · teen · -factor · -Class · -T  *(init: ippo · /F · igg · /Z · -quarters)*
- `key R_z`: /F · /N · -F ·  "= · -T · -W · hill · oley  *(init: ippo · -F · /F · -G ·  нет)*
- `query S`:  freaking ·  HUGE ·  basically ·  supposedly ·  Basically ·  petty ·  pathetic ·  gigantic  *(init:  prisoner ·  banana ·  guy ·  prayer ·  inhibit)*
- `query S_z`:  Lime ·  NIR ·  PSI ·  Mitsubishi ·  Shemale ·  Pou ·  Literal ·  Sour  *(init:  thai ·  prisoner ·  Lance ·  battalion ·  rushed)*
- `query R`:  seven ·  five ·  six ·  three ·  eight · puts ·  Eleven · esson  *(init:  #{ · .TXT · orses · INDER ·  Mrs)*
- `query R_z`:  six ·  three ·  five ·  seven · esson ·  eight · puts ·  Eleven  *(init:  #{ · puts · .TXT ·  overt · went)*

**Top keys:**

-  examining the vari- ables described above in the⟪ Area⟫ arrangement.
-  one looks clearly different.⏎⏎He must be from the⟪ Leader⟫ class.
-  LinkedIn.⏎⏎The best way to appreciate the value of⟪ End⟫orsements
- ed platform at the center of the flower, while⟪ C⟫yprip
-  legs underneath.⏎⏎I chose a TV unit - the⟪ L⟫ACK.⏎⏎
- !"⏎I call after her before returning my attention to⟪ H⟫aze.⏎⏎
-  try, Google is indestructible, but the⟪ Pre⟫search team
-  little things can go a long way for parents.⟪ Six⟫ty-seven

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the frame, and dropped in each of⟦ the⟧  →  .⏎⏎So instead, I got⟪ six⟫,  (0.40, h14)
- 12:42⏎never heard of the⟦ term⟧  →   this answer⏎Backtesting and⟪ Back⟫C  (0.20, h14)
- ella” by a long shot.⏎⏎2⟦.⟧  →   Lee⏎  2.⟪ O⟫ton  (0.35, h14)
- gs., 82 Kgs., ⟦67⟧  →  54 Kgs., 78⟪ K⟫gs  (0.33, h14)
- 's another good sign? When someone peppers⟦ their⟧  →   had a longer career. My⟪ End⟫orse  (0.38, h14)
-  has left the bowler's hand.⟦ In⟧  →   an Irish jig.⏎⏎Instantly⟪ An⟫u  (0.29, h14)

#### L14 kv7 c67 (head h15) — work 0.026, rate 0.452 | cos(k, init)=0.45, cos(q, init)=0.79, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  events ·  topic · Topic ·  church ·  video · connection · 88 · _project  *(init: Kitchen ·  Kitchen ·  nighttime · StartTime · (sync)*
- `key S_z`: _episode · _topics · _entities · -topic · Topic · cout · _IMAGE · -notes  *(init: (KEY ·  currentUser · SCALL ·  startTime ·  Kitchen)*
- `key R`: enan · .\n · .\n\n ·  affair · wide ·  with · [/ ·  spec  *(init: .\n\n · soever · things · .\n · ieee)*
- `key R_z`: enan · .\n · .\n\n · itan ·  spec · [/ ·  with · esy  *(init: .\n\n · .\n · things · ieee ·  because)*
- `query S`:  :) · /) · ...) ·  alot ·  HUGE ·  (?) · …) · ,,,  *(init: /) ·  :) · …) · ...) · ,,,)*
- `query S_z`: ¦. · ...) · __) · 】, · /) · __). · ,. · >]  *(init: /) · ¦. · 】, · ...) · ,,)*
- `query R`: \xa0\n · \xa0 · \xa0\xa0 · \xa0\xa0\xa0 · \u200b\n\n · -\n · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \ufeff\n\n  *(init: \xa0\n · \u200b\n\n · \xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \ufeff\n\n)*
- `query R_z`: \xa0\n · -\n · \ufeff\n\n ·  :)\n · -\n\n · \u200b\n\n · =\n · ..\n  *(init: \u200b\n\n · \xa0\n · \ufeff\n\n · -\n · .\n\n)*

**Top keys:**

-  and yet another wake up call to do something about⟪ it⟫.⏎⏎We
- ing himself for greatness and he isn't stopping anytime⟪ soon⟫. "
-  realities of building and living in a solar-powered tiny⟪ house⟫. What
-  I am obsessed with this genre right⟪ now⟫. 
-  start a war. Then it just gets horrible from⟪ there⟫
- 't recognize what He's doing in the here and⟪ now⟫." Essentially
- ical - and II4 is no exception to this⟪ rule⟫.⏎⏎K
-  using a ready made instant soup mix from time to⟪ time⟫, especially

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , but that's no logic at all⟦.⟧  →  Canadian soil" once and for⟪ all⟫?  (0.44, h15)
-  He's doing in the here and now⟦."⟧  →  's doing in the here and⟪ now⟫."  (0.60, h15)
-  largest collection of heat mortality figures to date⟦.⟧  →   up call to do something about⟪ it⟫.⏎⏎  (0.43, h15)
-  left field (when Ramirez leaves next year⟦)⟧  →  ung Hu would be better right⟪ now⟫.⏎⏎  (0.53, h15)
-  i don't even recognize anyone's names⟦.⟧  →   - and II4 is no⟪ exception⟫ to  (0.23, h15)
-  else is happening within your astrological chart⟦.⟧  →   insight to be aware what to⟪ expect⟫ from  (0.44, h15)

#### L14 kv7 c98 (head h15) — work 0.021, rate 0.479 | cos(k, init)=0.63, cos(q, init)=0.83, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  Her · :)\n ·  Your ·  Mama ·  Melissa · She · Your ·  My  *(init:  gladly ·  decidedly ·  gotta ·  hopefully ·  kinda)*
- `key S_z`:  ITS · _ACL · TPL ·  Printable · .GetText · _CPU · .BACK · ペ  *(init:  essa ·  gotta ·  kunne ·  tha · (that)*
- `key R`: \xa0 ·  :)\n\n · /AP ·  Â ·  \xa0 \xa0 \xa0 \xa0 · (er · \u200b\n\n · Â  *(init: \xa0 · va · \x92 ·  rate · vara)*
- `key R_z`:  :)\n\n · /AP ·  likely · Rs · .'\n\n · (er ·  rst · \xa0  *(init: va · \xa0 · vara · \x92 · atchet)*
- `query S`:  everyone ·  stuff ·  everything ·  everybody ·  weird ·  stupid ·  thankfully ·  basically  *(init:  stuff ·  weird ·  stupid ·  basically ·  kinda)*
- `query S_z`:  remembers ·  repaint · Everyone ·  dungeons ·  Everyone ·  birthdays ·  remembering ·  everyone  *(init:  smells ·  something ·  stupidity ·  pitfalls ·  itself)*
- `query R`: .\n\n · .\n · ).\n\n · ).\n ·  .\n\n · ".\n · ".\n\n · '.\n\n  *(init: .\n\n · .\n · ).\n\n · ).\n ·  .\n\n)*
- `query R_z`: .\n\n · .\n · ).\n\n · ).\n · ].\n\n · ".\n\n · ".\n · ].\n  *(init: .\n\n · .\n · ).\n\n · ).\n · 。\n\n)*

**Top keys:**

- , 13(3), 520.⏎⏎To⟪ the⟫ Editor:
-  was the ideal location for Guillermo’s Furniture Store⟪ to⟫ thrive due
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  not to participate in talks planned for September.This is⟪ the⟫ start of
-  more thoroughly. We have come to talk about how⟪ to⟫ earn cryptocurrencies
-  bring the raw egg back to the cocktail world.⏎⏎⟪The⟫ reason the
-  brain stem(diancephalon).⏎⏎The cortex is⟪ the⟫ center where
-  project is asking for $30,000 to cover⟪ the⟫ development of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you have to go through [in those⟦ markets⟧  →   IMST Corp., Houston,⟪ to⟫ see  (0.30, h15)
-  experience that brings in a new and exciting⟦ adore⟧  →   your Venus an abrupt love affair⟪ can⟫ erupt  (0.19, h15)
- ? What is the organization’s level of⟦ investment⟧  →  .⏎⏎Ask the Following Questions:⏎⏎⟪ ⟫ •  (0.14, h15)
-  of Norway was interested in distribution in North⟦ America⟧  →   into how he would be able⟪ to⟫ save  (0.06, h15)
-  to manipulate their mobile device like a traditional⟦ TV⟧  →   HD TVs, allowing the user⟪ to⟫ manipulate  (0.21, h15)
-  instruction in enriched classes like “Media and⟦ Communications⟧  →  ’s Public and Catholic school boards⟪ to⟫ provide  (0.08, h15)

