# Stage 4 Unit Cards: allenai/olmicro-810m-base — `tga_unpinq_posqg_s4000_ref2k`

Frozen pre-norm SiLU DGA (NoPE), 64 held-out DCLM docs. Each featured unit shows its S-lens & R-lens weight reads (trained vs. ICA init, with cosines in the residual metric), its top key firings `⟪ ⟫`, and its top attention events `⟦query⟧ → ⟪key⟫`.

## Per-layer population summary (student forward pass)

| layer | firing rate (z > b) | key PR | work PR |
|---|---:|---:|---:|
| L4 | 0.495 | 16.8 | 24.5 |
| L9 | 0.491 | 17.0 | 22.6 |
| L14 | 0.493 | 18.0 | 24.6 |

## Featured units (top by work share per KV head)

### L4 kv0

#### L4 kv0 c127 (head h1) — work 0.021, rate 0.426 | cos(k, init)=-0.02, cos(q, init)=-0.02, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  the ·  a · The ·  The · …the ·  an · the ·  THE  *(init: 25 ·  gender ·  Gender · \ttable · 47)*
- `key S_z`: , · . · ][/ · > · use ·         ·     · .\n  *(init:  testcase · \ttable ·  Gender · .dtype ·  Garland)*
- `key R`: -) · fits · indsight · infos ·  undis · irling ·  foreseeable · ！」  *(init: ian · worker · ean · workers ·  bondage)*
- `key R_z`: fits ·  undis ·  half · private · indsight · \tinfo · ！」 ·  nothing  *(init: worker · workers ·  bondage ·  worker · min)*
- `query S`:  understandably ·  innovate ·  bleak ·  mundane ·  believable ·  admittedly ·  academia ·  strangely  *(init: ...\n\n\n ·  Algeria · \n    \n\n · 25 · rays)*
- `query S_z`:  admittedly ·  mundane ·  believable ·  academia ·  understandably ·  ember ·  experimented ·  innovate  *(init: .dk · jadi · _generate · thed · heid)*
- `query R`: auce · .si · roke · anos · cape · (te · (ib ·  poll  *(init: ield ·  labour ·  accommodations · reet · -Col)*
- `query R_z`: .“ · (te · Operand · (clone ·  avenues · (sv ·  tomato · (ib  *(init:  accommodations · (mat ·  labour · ield · EC)*

**Top keys:**

- . "You don't understand do you? And⟪ the⟫ world isn
-  up huge money to assist with the liberation, and⟪ the⟫ company raised
-  the contents of the data structure that it protects.⟪ The⟫ global FS
-  do some construction.⏎⏎Attaching top to bottom⏎⏎⟪The⟫ tricky bit
-  in Atlanta and only two in St. Louis.⟪ The⟫ different counties
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  US is negotiating for a military base. Meanwhile,⟪ the⟫ US has
-  and go over and talk and what not, in⟪ the⟫ middle of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  great at making user interfaces. I've⟦ been⟧  →   making user interfaces. I've⟪ been⟫ using  (0.42, h1)
-  thing," he adds. "What we⟦'re⟧  →   he adds. "What we⟪'re⟫ trying  (0.55, h1)
-  keep her head down. At least there⟦ was⟧  →   head down. At least there⟪ was⟫ no  (0.50, h1)
-  namenode performance. There are quite⟦ a⟧  →  ode performance. There are quite⟪ a⟫ few  (0.44, h1)
-  against suspects, wishing to avoid problems or⟦ a⟧  →  , wishing to avoid problems or⟪ a⟫ return  (0.57, h1)
-  rooftop is so exhausted and you donor have⟦ the⟧  →   so exhausted and you donor have⟪ the⟫ means  (0.67, h1)

#### L4 kv0 c84 (head h1) — work 0.016, rate 0.424 | cos(k, init)=0.41, cos(q, init)=0.60, cos(k, q)=+0.39

**Lens reads (trained; init in parentheses):**

- `key S`:  Links · FIXME ·  esta ·  webpage ·  btw ·  blog · ---</ · EDIT  *(init: ?>\n\n · _svg ·  Worm · ;"></ · })\n\n\n)*
- `key S_z`:  Links · ---</ · FIXME · EDIT ·  esta · #region · _blog · .getElementById  *(init: ;"></ · puties · ~= · _svg · blings)*
- `key R`: :\n\n\n · ...\n\n\n · quote · ol · \n\n\n\n\n\n\n ·  spoilers · urls · relude  *(init:  Teen ·  badges · RID ·  inspiration · tes)*
- `key R_z`: <\n · 918 ·  BOARD · quoted ·  Es · cription ·  shortly ·  Proposition  *(init:  Teen ·  badges ·  URLs ·  inspiration · RID)*
- `query S`:  blog ·  discussion ·  yesterday ·  today · (s · 02 ·  Possible ·  tutorial  *(init:  blog ·  repost ·  article ·  Artikel · -()*
- `query S_z`:  Artikel ·  <! · (dot ·  isl · /thread · ------------------------------------------------ · MainThread · (QWidget  *(init:  Artikel · MainThread · -( ·  artikel ·  repost)*
- `query R`:  pages · -board ·  Page · Pages · eds · ingo ·  Pages · eded  *(init:  Comments ·  Contributor · /thread ·  reprint ·  repost)*
- `query R_z`: .board ·  Page ·  pages ·  BOARD · -page · Board · Pages ·  discusses  *(init:  Comments · -comments ·  Contributor · /thread ·  Compilation)*

**Top keys:**

-  Aoitenshi⏎⏎« Prev Chapter ¦ Main⟪ Page⟫⏎⏎Chapter
-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
- le Leaf Hell⏎⏎12,202pages on⏎⟪this⟫ wiki⏎
-  has a challenge out to which I actually want to⟪ post⟫ a response
- ⏎⏎⏎  • Nichole (DirrtyH⟪)⏎⟫    
-  at Albany, SUNY⏎Site Menu ▼⟪⏎⏎⟫Crimes
- this wiki⏎Add New Page⏎Add New Page⟪ Talk⟫0⏎⏎⏎
-  Closed⏎    • Priority: Major⏎    •⟪ Resolution⟫: Fixed

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you need, at what frequency.⏎⏎share⟦¦⟧  →  ing/⏎⏎Other suggestions?⏎⏎share⟪¦⟫im  (0.39, h1)
-  simply allow RDC connections locally.⏎⏎share⟦¦⟧  →  .⏎⏎Thanks in advanced!!⏎⏎share⟪¦⟫im  (0.31, h1)
- , you'll find more options.⏎⏎share⟦¦⟧  →   without any data loss.⏎⏎share⟪¦⟫im  (0.47, h1)
-  you, Indian Idol!⏎⏎⏎megan said⟦...⏎⏎⟧  →   Indian Idol!⏎⏎⏎megan said⟪...⏎⏎⟫i  (0.80, h1)
-  this page. I've reposted it⟦ below⟧  →  . I've reposted it⟪ below⟫.⏎⏎  (0.83, h1)
- enshi⏎⏎« Prev Chapter ¦ Main⟦ Page⟧  →  ⏎⏎« Prev Chapter ¦ Main⟪ Page⟫⏎⏎  (0.89, h1)

#### L4 kv0 c21 (head h1) — work 0.015, rate 0.503 | cos(k, init)=-0.15, cos(q, init)=0.39, cos(k, q)=+0.46

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably ·  celebr ·  anywhere ·  consequently ·  desperately ·  experimentation · status ·  predominantly  *(init: .isEmpty ·  syll · _templates · .getTag ·  halftime)*
- `key S_z`:  celebr · iscrim · status · _near · xmlns · _since · (QtGui · erca  *(init:  xsi ·  syll · .isEmpty ·  halftime · _templates)*
- `key R`: iddleware · vary · atrice · lette · stra · iego · icorn · lett  *(init:  themselves ·  herself · untas ·  received · her)*
- `key R_z`:  Encore · vary · uje · iego · /{ · xxxxxxxx · _ns · ICODE  *(init:  received ·  receive ·  themselves · something ·  herself)*
- `query S`: 894 · _SC · ertest · 540 · =query · UTES · dcc · 734  *(init: """\r\n\r\n · --------------------------------------------------------------------------\n · ataires · """\n\n · /\n\n\n)*
- `query S_z`: ertest · UTES · =query · ='# · 540 · 894 · _SC · ceeded  *(init: ataires · ythe · --------------------------------------------------------------------------\n · øy · ulado)*
- `query R`: Than · аст · ceph · UDA · igit · stuff ·  Than · inters  *(init: PIO · ean · mor · ucz · inois)*
- `query R_z`: Than · buff ·                                                                                                 ·  Lotto ·  THAN · ERNEL ·                                   · stuff  *(init: untary · PIO ·  harb · .nl · ucz)*

**Top keys:**

-  to break into your house. Immediately you call the⟪ police⟫.⏎⏎You
-  Head office is in USA. I need to connect⟪ to⟫ a Server
-  tell you why Indian Idol is becoming such a compelling⟪ show⟫. Yes
- All subfolders) from one imap server to another⟪ ,⟫ without any
- ⏎⏎Information on the use of egg whites in cocktail⟪ recipes⟫⏎⏎Raw
-  Mexico was the ideal location for Guillermo’s Furniture⟪ Store⟫ to thrive
- 18 September, the US has reorganised its⟪ military⟫ infrastructure in
-  of Crimes Against Tourists⏎⏎This guide addresses tourist⟪ crime⟫, beginning

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , “it expects what never was and⟦ never⟧  →  , “it expects what never⟪ was⟫ and  (0.51, h1)
-  Server.⏎⏎Thanks in advanced!!⏎⏎share¦⟦im⟧  →  Thanks in advanced!!⏎⏎share¦⟪im⟫prove  (0.66, h1)
- Status : Available For Download⏎Last checked⟦ :⟧  →   : Available For Download⏎Last⟪ checked⟫ :  (0.47, h1)
-  should slide off like water off a duck⟦'s⟧  →   slide off like water off a⟪ duck⟫'s  (0.74, h1)
-  is a complex process—part science,⟦ part⟧  →   complex process—part science,⟪ part⟫ art  (0.81, h1)
-  , without any data loss.⏎⏎share¦⟦im⟧  →   any data loss.⏎⏎share¦⟪im⟫prove  (0.73, h1)

#### L4 kv0 c108 (head h1) — work 0.015, rate 0.454 | cos(k, init)=0.39, cos(q, init)=0.59, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`: _terminal ·  Barn ·  carpet ·  Alpine · _extraction ·  overlays ·  Trainer ·  textiles  *(init:  parfait ·  dri ·  HDF ·  garg ·  Perf)*
- `key S_z`: _extraction · _terminal ·  Alpine · .addEdge · _WRAP · _transactions · entai ·  Alfred  *(init:  parfait ·  garg ·  tqdm ·  _: ·  trab)*
- `key R`:  themselves · Their · igos · zier ·  reportedly · idd · zą · -Sah  *(init:  REALLY · ́ · -esque ·  break · -ish)*
- `key R_z`:  reportedly ·  rides ·  effectively · -Sah ·  ridden · zier · ycles · -covered  *(init:  REALLY · -esque · -ish ·  Adv · Andy)*
- `query S`:  tangled · _NC · TG · toolbar ·  NAFTA ·  luxurious · tz · _short  *(init:  forests ·  floors ·  metabolism ·  agriculture ·  rivers)*
- `query S_z`: _NC · edelta · toolbar · Grammar · tz ·  tangled · TG ·  NAFTA  *(init:  metabolism ·  grinding ·  floors ·  subtree ·  dungeons)*
- `query R`: ramer ·  (/ · .nl · etti ·  and ·  helps · worker · slave  *(init:  (/ · /sl ·  while · icz · /tab)*
- `query R_z`:  helps · .nl · ramer ·  (/ · slave ·  tiles ·  clothing · worker  *(init:  while · /sl ·  (/ ·  worker · -workers)*

**Top keys:**

-  similarity than is reliably provided by single-enzyme PF⟪GE⟫ is necessary
-  of the Liliaceae family. The orch⟪id⟫ plant family
- ⏎⏎One feature that I really wanted in a standing⟪ desk⟫ is some
-  sustained effortlessly for hours on end.[1] Sam⟪atha⟫ is a
- ) is a lime-green, Nearctic Saturniid⟪ moth⟫ in the
-  dashboard and search engine with one modeled on a television⟪ guide⟫ timeline.
-  and Cocktails⏎⏎Information on the use of egg⟪ whites⟫ in cocktail
- astia is a benign hyperplasia of the⟪ breasts⟫ in men

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- -Powered Tiny House⏎⏎Solar-Powered⟦ Tiny⟧  →  Part of the appeal of tiny⟪ houses⟫ is  (0.24, h1)
-  being acquired by a larger company.Gu⟦ill⟧  →   at premium prices. Unfortunately,⟪ Guill⟫ermo  (0.17, h1)
- 30% busy. Profiling the nam⟦en⟧  →   node cluster and measuring namen⟪ode⟫ performance  (0.31, h1)
-  steps.⏎⏎You can use PHP_Im⟦ap⟧  →   its the default behavior for IM⟪AP⟫ account  (0.13, h1)
-  center of our Milky Way.⏎⏎Stellar⟦ black⟧  →   spacetime to form a black⟪ hole⟫.  (0.11, h1)
-  in which they live, the Luna Mo⟦ths⟧  →  -green, Nearctic Saturniid⟪ moth⟫ in  (0.34, h1)

### L4 kv1

#### L4 kv1 c30 (head h3) — work 0.035, rate 0.382 | cos(k, init)=0.48, cos(q, init)=0.83, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · nThe ·  fundamentally ·  meticulously · The ·  The ·  the · However  *(init: tbody · nThe ·  The ·  quint · The)*
- `key S_z`: tbody · irma · Under · dock · From ·  \u200b\u200b · nist ·  under  *(init:  The ·  the · tbody · The · nThe)*
- `key R`: ette ·  slightest · oretical · —he · —we ·  newIndex · essa · ESA  *(init:  now ·  newIndex ·  what ·  there ·  recent)*
- `key R_z`: —we · —is · —I ·  II · Finder · -Fi ·  too ·  newIndex  *(init:  what ·  newIndex ·  now ·  humble ·  there)*
- `query S`: \tserver ·  genomic ·  TW · -General ·  regulatory · \tconn · \tevent ·  regional  *(init:  regional ·  narrow ·  Region ·  Regional · Regional)*
- `query S_z`:  Guil · -General · \tbr · \tconn · \tdev · .common · \tserver ·  craw  *(init:  regional · /general ·  narrow ·  privately ·  SMALL)*
- `query R`:  and · , · -sub ·  sub · 's · -rich · ... ·  to  *(init:  and ·  either · , · -sub ·  this)*
- `query R_z`:  and · , · -sub ·  sub · -g · -rich ·  Sub ·  to  *(init:  and · , ·  this ·  it · -sub)*

**Top keys:**

-  take to address the problem and to evaluate responses.⟪ The⟫ guide addresses
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  thought the following claim sounds bit out of character.⏎⏎⟪The⟫ Gandhi I
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  we could face if emissions continue to grow unchecked.⏎⏎⟪The⟫ effects of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ! Here We Go! Rock Lee/O⟦ton⟧  →  ⟪K⟫ur  (0.70, h3)
-  major players such as Speedway, Hess,⟦ Sun⟧  →  ⟪What⟫ Are  (0.80, h3)
- amatha (Sanskrit; also⟦ orth⟧  →  ⟪Psych⟫ology  (0.68, h3)
-  stones (75%) are found in the⟦ sub⟧  →  ⟪Select⟫ Page  (0.71, h3)
-  by a lack of Vitamin B3 (⟦ni⟧  →  ⟪Thursday⟫,  (0.46, h3)
- 600 ‘civilian’ contractors. The⟦ Pal⟧  →  ⟪Col⟫omb  (0.65, h3)

#### L4 kv1 c78 (head h3) — work 0.016, rate 0.422 | cos(k, init)=0.52, cos(q, init)=0.62, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`: "\n\n\n · )\n\n\n · .\n\n\n · .''\n\n · ?\n\n\n ·  ).\n\n · !\n\n\n · .\n\n\n\n\n  *(init: '\n\n\n\n · }\n\n\n\n · \n\n\n\n · )\n\n\n\n · ()\n\n\n\n)*
- `key S_z`: )\n\n\n · "\n\n\n · .\n\n\n\n\n ·  []\n\n\n · \n\n\n · ".\n\n · .\n\n\n · !\n\n\n  *(init: ()\n\n\n\n · ()\n\n\n · '\n\n\n\n · \r\n\r\n\r\n · .\n\n\n\n\n)*
- `key R`: weis ·  también ·  Student ·  Published · olest · atomy ·  Contributor · ainless  *(init: atomy · weis · alog · etheless · atre)*
- `key R_z`: weis ·  Published ·  también · *(( · \tbuf · olest ·  intelig ·  Student  *(init: etheless · awei · weis · AGEMENT · xiety)*
- `query S`:  :]\n · )).\n ·  }]\n · :)\n ·  [])\n\n ·  ''\n\n · "/>\n · ]})\n  *(init:  skeptical ·  ideology ·  analyzing ·  vandalism ·  stressing)*
- `query S_z`:  }]\n ·  :]\n · "/>\n ·  )]\n · {})\n · )).\n ·  []\n · =""/>\n  *(init: xz ·  vandalism · IZED ·  jag · яз)*
- `query R`:  These · \xa0\xa0\xa0\xa0 · These · ali · ? · \xa0\xa0\xa0 · och · ront  *(init: burg · NES · ue · afari · orno)*
- `query R_z`:  These · Although · The · These ·  Although ·  The ·  Bio · ali  *(init: The · /s · Moh · burg · In)*

**Top keys:**

- ⏎⏎Factors Contributing to Crimes Against Tourists⏎⏎⏎⟪Tour⟫ism is
- iae. eLIFE. 43 pages.⏎⟪Ac⟫ademic literature
-  Tiny House⏎⏎Photo courtesy of Chris Tack⏎⏎⟪1⟫) You
-  him from the barbaric deviation of his philosophy.⏎⏎⏎⟪an⟫ilkur
- edit: I failed you, I’m sorry)⏎⟪Short⟫ note:
-  about sustainable fisheries and farmed seafood, etc.⏎⏎⟪ha⟫agand
-  the flowers to identify lilies and orchids.⏎⏎⏎⟪   ⟫ Lilies
-  want us to explain first that they are cryptocurrencies.⏎⏎⟪1⟫. What

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  The patient gradually progresses toward dementia and paralysis⟦.⏎⏎⟧  →   deprivation⏎Heavy metal toxicity⏎⏎⟪Less⟫ Well  (0.48, h3)
- . You report the theft to the police⟦.⏎⏎⟧  →  . You notify the police.⏎⏎⟪Your⟫ children  (0.57, h3)
-  the epitimy of HELL!!!!!⟦ ⏎⟧  →   ⏎      Shore movies. ⏎⟪    ⟫ We  (0.91, h3)
- 2. Being broke is no joke haha⟦⏎⟧  →   read I've been reading.⏎⟪4⟫.  (0.44, h3)
-  cerebellum controls our coordination and balance⟦.⏎⏎⟧  →   stem(diancephalon).⏎⏎⟪The⟫ cortex  (0.28, h3)
-  she needed to get down and hopefully out⟦.⏎⟧  →   close the door behind her.⏎⟪Think⟫.  (0.43, h3)

#### L4 kv1 c41 (head h2) — work 0.015, rate 0.420 | cos(k, init)=0.33, cos(q, init)=0.76, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`: ######################################################## · ######################################################################## ·  enactment · Blog · ################################################ · -progress · creativecommons · cid  *(init:  Embed ·  Additional · iphertext · Additional · threads)*
- `key S_z`: ######################################################## · ######################################################################## · @ · ################################################################ · ################################################ ·  naar · @mail · youtu  *(init:  Embed · threads · iphertext ·  Additional ·  Edited)*
- `key R`:  Topic ·  Uncategorized ·  >>\n\n ·  formerly ·  /\n\n · atatype ·  aforementioned ·  raison  *(init:  reality ·  ¦\n\n ·  Editorial ·  Reality · a)*
- `key R_z`:  Scholarship ·  >>\n\n · (Op · Ng · atatype · @\n\n ·  raison · ]<<  *(init:  reality ·  ¦\n\n ·  Editorial ·  thi ·  On)*
- `query S`:  soon ·  today ·  yesterday ·  hopefully ·  Soon ·  finally ·  NOW ·  tonight  *(init:  yesterday ·  soon ·  today ·  Yesterday ·  spotlight)*
- `query S_z`:  soon ·  sidelines ·  NOW ·  today ·  finally · uably · IZED · June  *(init:  yesterday · .News ·  NEWS ·  Yesterday ·  finally)*
- `query R`: \n\n ·  gratuit · anth · Wiki ·  sui ·  Article · -colored ·  Articles  *(init:  Post · : · Post · tri · \n)*
- `query R_z`:  gratuit · \n\n · Wiki ·  sui ·  FAC ·  Articles ·  artificial ·  Article  *(init:  molded · : ·  After ·  Post · ¦\n)*

**Top keys:**

-  For LinkedIn's Endorsements⏎⏎David Berkowitz⟪ is⟫ vice president
- The Biggest Stories Of The Week (August 3⟪,⟫ 201
- 5669463776_afe945920c_b⟪ (⟫1)⏎⏎
- ⏎⏎⏎Highlight and copy the desired format.⏎⏎EID⟪ Johnson⟫ JR.
-  OR⏎⏎Center for Problem-Oriented Policing⟪⏎⏎⟫Powerd
-  in US global militarization / FRFI 211⟪ Oct⟫ / Nov
- ari⏎⏎Would love a comment every so often <<⟪⏎⏎⟫Shir
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.97, h2)
- -forecasting/⏎⏎Other suggestions?⏎⏎share⟦¦⟧  →  ing/⏎⏎Other suggestions?⏎⏎share⟪¦⟫im  (0.63, h2)
- 21 Minutes ago!⏎⏎The Fiery Cross⟦ Reviews⟧  →   Cross by Diana Gabaldon⟪ Online⟫⏎⏎⏎⏎  (0.55, h2)
-  can be sustained effortlessly for hours on end⟦.[⟧  →  Psychology⟪ Wiki⟫⏎⏎⏎  (0.43, h2)
- , such as calling foreign. will be⟦ updated⟧  →   as calling foreign. will be⟪ updated⟫ as  (0.21, h2)
- .⏎⏎More information can be found at⏎⏎⟦About⟧  →   information can be found at⏎⏎⟪About⟫ Mart  (0.31, h2)

#### L4 kv1 c82 (head h2) — work 0.013, rate 0.509 | cos(k, init)=0.05, cos(q, init)=0.05, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`: ANTE · inear · 円 · _parallel · )'],\n · ":{\n · _THREADS ·  })\n\n\n  *(init: FW ·  QC · JA · GT ·  Rt)*
- `key S_z`: ANTE · inear · _THREADS · .norm · losures · 円 · _parallel · oric  *(init: FW · JA ·  Rt ·  QC · WG)*
- `key R`:  when · .\n\n ·  there · ressing ·  everyone · .[ · .)\n\n ·  each  *(init: ...] ·  diff · irc ·  their · ifi)*
- `key R_z`:  when · ressing · .)\n\n · .\n\n ·  there · .[ ·  it ·  everyone  *(init:  diff · 100 · -approved · ...] ·  despite)*
- `query S`:  strength ·  mankind ·  treasure ·  basically ·  villain ·  heaven ·  guys ·  learn  *(init: NZ ·  HB · ง ·  Z ·  EZ)*
- `query S_z`:  villain ·  strength ·  duel ·  Escort ·  heaven ·  quests ·  verge ·  villains  *(init:  EZ ·  HB · NZ ·  구 ·  HBO)*
- `query R`:  all ·  on · .\n\n · ... · , · ...\n\n ·  somewhere · .  *(init: HT · drawing · holds · miner ·  Ethi)*
- `query R_z`:  all ·  on ·  All · . · .\n\n · , · .( ·  somewhere  *(init:  somewhat · -trigger · .cfg ·  newPos · drawing)*

**Top keys:**

-  night, BUT A COMMAND. YES, A COMMAND⟪!⟫ An evil
-  with such men; thanks to modern methods of communication⟪,⟫ it is
-  to need to find a way to work around Eth⟪ier⟫'s problems
-  is going to be disrupted under the Uranus transit⟪.⟫ Therefore a
-  can reach a height of 35-5/⟪8⟫” when
- File() still needs to acquire the global FSNames⟪ystem⟫ lock because
- ., 67Kgs., 42 Kgs⟪.⟫ and 
-  one-meter-square solar panel could provide enough direct current⟪ (⟫DC),

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  or slipping (1 in 6,⟦500⟧  →  1 in 3,000⟪)⟫ or  (0.19, h2)
-  level — men who could think and act⟦ independently⟧  →   men who could think and act⟪ independently⟫.  (0.17, h2)
-  imbalance⏎Leucine, histidine⟦ imbalance⟧  →  ysis therapy⏎Serotonin imbalance⟪⏎⟫Le  (0.92, h3)
-  startFile() and closeFile() still⟦ needs⟧  →  AdditionalBlock() does not need⟪ to⟫ hold  (0.56, h3)
-  loved? Everyone you cared or have ever⟦ wanted⟧  →   you really want everyone you loved⟪?⟫ Everyone  (0.22, h2)
-  to call one a mid morning, or⟦ mid⟧  →   decide to call one a mid⟪ morning⟫,  (0.90, h3)

### L4 kv2

#### L4 kv2 c70 (head h4) — work 0.030, rate 0.421 | cos(k, init)=0.70, cos(q, init)=0.92, cos(k, q)=+0.44

**Lens reads (trained; init in parentheses):**

- `key S`: \n  \n ·  ();\n · }\r\n\r\n ·     \n · };\n\n · `;\n · .\r\n\r\n ·     \r\n  *(init: )\n\n\n\n · \n\n\n\n · .\n\n\n\n · ')\n\n\n\n · "};\n\n)*
- `key S_z`: `;\n ·     \n ·  ();\n ·     \r\n ·  };\n · }`;\n · \n  \n · `;\n\n  *(init:  '';\n\n · `;\n\n · .\n\n\n\n · `\n\n · >;\n)*
- `key R`: \xa0 · kar · \xa0\xa0 · nas · arna ·  \ufeff · mus ·  Today  *(init:  Sofa ·  Naturally · lean ·  \xa0 \xa0 · oop)*
- `key R_z`: kar ·  Today · .art ·  aujourd · .*\n\n · 130 · !\n\n · mus  *(init:  Naturally ·  yok · Remark ·  \xa0 \xa0 ·  independently)*
- `query S`: \n                \n · \t   \n · __))\n ·    \r\n ·                 \r\n · \t\t\t\n · \n      \n · \n            \n  *(init: \t   \n ·           \r\n · \n                \n · \t\t\t\t\t\t\t\n · \t\t\t\n)*
- `query S_z`: \n                \n ·                 \r\n · (),\r\n ·                 \n · ();\n · \t   \n · \t\t\t\t\r\n ·     \r\n  *(init:                 \r\n · \t\t\t\t\r\n · \t\t\t\t\t\t\t\n · \t\t\n ·           \r\n)*
- `query R`: alle ·  yourselves ·  Your ·  Outputs ·  yourself · .ud · Your · LEAN  *(init: alle ·  yourselves ·  Your ·  myself ·  :\n\n)*
- `query R_z`: alle · 91 · .ud ·  Outputs ·  输出 ·  Your · LEAN ·  Shows  *(init: 91 · alle ·  nickel · •\n\n ·  Moving)*

**Top keys:**

-  save him from the barbaric deviation of his philosophy⟪.⏎⏎⏎⟫anilk
-  health, however, can cause serious complexes in males⟪.⏎⏎⟫deca
-  facts about sustainable fisheries and farmed seafood, etc⟪.⏎⏎⟫haag
-  to talk about how to earn cryptocurrencies, firewood⟪.⏎⏎⏎⟫2.
-  of tea and 27 kgs. Of rice⟪?⏎⏎⏎⏎⟫⏎⏎⏎548
-  email address has changed to⏎⏎Thanks lovelies⟪!⏎⏎⏎⟫Saturday,
-  to disagree,' settling their differences as friends and allies⟪.⏎⏎⟫    At
-  Sortie⏎⏎We are finally doing something evil-like⟪.⏎⏎⏎⟫It is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ips, onions and the true lilies⟦.⏎⏎⏎⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.79, h4)
-  from the barbaric deviation of his philosophy⟦.⏎⏎⏎⟧  →   barbaric deviation of his philosophy⟪.⏎⏎⏎⟫an  (0.96, h4)
-  about how to earn cryptocurrencies, firewood⟦.⏎⏎⏎⟧  →   to earn cryptocurrencies, firewood⟪.⏎⏎⏎⟫2  (0.95, h4)
- , which are easy enough to live with⟦.⏎⏎⏎⟧  →   are easy enough to live with⟪.⏎⏎⏎⟫Much  (0.87, h4)
- , I mean thank you, Indian Idol⟦!⏎⏎⏎⟧  →   mean thank you, Indian Idol⟪!⏎⏎⏎⟫m  (0.92, h4)
-  27 kgs. Of rice?⏎⏎⏎⏎⟦⏎⏎⏎⟧  →   kgs. Of rice?⏎⏎⏎⏎⟪⏎⏎⏎⟫548  (0.65, h4)

#### L4 kv2 c57 (head h4) — work 0.019, rate 0.431 | cos(k, init)=0.52, cos(q, init)=0.81, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`:  blog · 29 · .net ·  Posted · :list · 527 · 005 ·  listed  *(init: .type · .named · Sign ·  iteration · -centric)*
- `key S_z`:  Posted · Toggle · .COLOR · .net · :list · typedef · .VERTICAL ·  %(  *(init: .type · .named · .nlm · .peer · 结)*
- `key R`:  spoiler · activ · ذ · یر ·  UNDER · :L ·  medio ·  Same  *(init: activated · activ · \n · :L ·  ")*
- `key R_z`:  UNDER ·  Digest ·  español ·  medio · 方 · fluid · wa · .games  *(init: activated · :L ·  " · activ · Hero)*
- `query S`:           \n ·            \n · ---</ ·               \n · \n   \n ·        \n · \n \n ·  \t\n  *(init:  🙂\n\n ·  !\n\n · !!!!\n\n ·  😉\n\n ·  !\n)*
- `query S_z`: ---</ ·  présent ·  ()\n ·           \n ·  <\n · *\n ·            \n · о  *(init: *\n ·  #\n · #####\n · ---</ · <\n)*
- `query R`: iner · +\n\n · ?\n\n\n\n · yu ·  Earlier ·  ?\n · \xa0\n · af  *(init: asan · yu ·  dryer · \xa0\n · amm)*
- `query R_z`: 79 · 89 · 59 · 58 · 98 · iner ·  Earlier ·  jur  *(init:  dryer ·  patio ·  HS ·  Hanna ·  FAQ)*

**Top keys:**

-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
- ⏎Number of Pages : 979 Pages⏎Status⟪ :⟫ Available For
-  of global FSNamesystem lock⏎⏎⏎⏎    • Type⟪:⟫ Bug⏎
- 1⏎⏎Part-Timing at Evil Organization⏎Author⟪ /⟫ Cherub
-  Action, activity and the chance to play⏎⏎566⟪946⟫3776
-  of November 1st 2015.⏎⏎All⟪ posts⟫ will be
-  Infect Dis. 2007;13(3⟪):⟫520.⏎
-  is 1hr duration.⏎Start Test⏎⏎  ⟪ Time⟫ Left :

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you need, at what frequency.⏎⏎share⟦¦⟧  →  Other suggestions?⏎⏎share¦im⟪prove⟫ this  (0.68, h4)
-  if it was a production server.)⏎⏎share⟦¦⟧  →   in advanced!!⏎⏎share¦im⟪prove⟫ this  (0.70, h4)
-  out?⏎no reactions⏎⏎comments (7⟦)⏎⏎⟧  →  no reactions⏎⏎comments (7⟪)⏎⏎⟫   (0.53, h4)
- ⏎⏎⏎⏎    • Type: Bug⏎   ⟦ •⟧  →  ystem lock⏎⏎⏎⏎    • Type⟪:⟫ Bug  (0.56, h5)
- , you'll find more options.⏎⏎share⟦¦⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (0.61, h4)
-  The Fiery Cross⏎Author :⏎Rating⟦ :⏎⟧  →  ery Cross⏎Author :⏎Rating⟪ :⏎⟫ISBN  (0.65, h5)

#### L4 kv2 c98 (head h5) — work 0.019, rate 0.505 | cos(k, init)=0.10, cos(q, init)=0.10, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`:  guys ·  understandably ·  largely ·  kinds ·  existence ·  currently ·  primarily ·  folks  *(init: .be ·  Being ·  being ·  ego · being)*
- `key S_z`:  ABOUT ·  lugar ·  existence ·  civic · about ·  held ·  brought ·  ident  *(init:  be · .be · bed ·  being ·  been)*
- `key R`: zech · atrice · traits ·  Coun · .soft · drm ·  —\n\n · healthy  *(init: itech · oded · leys · ptime · autiful)*
- `key R_z`: traits · zech · _nm · usan · _defaults · drm ·  Coun · (shared  *(init: noticed ·  noticed ·  consciously · itech · 121)*
- `query S`: ");\n\n\n · __()\n\n · )"\n\n · ";\n\n\n · ');\n\n\n · "\r\n\r\n\r\n · '\n\n\n\n · ();\n\n\n  *(init:  Maduro · 46 · mad · isan · artz)*
- `query S_z`: ";\n\n\n · __()\n\n · ");\n\n\n · )"\n\n · ');\n\n\n · />.\n\n · atisch ·  );\n\n\n  *(init:  Maduro · artz · isd ·  doi · jad)*
- `query R`: ilver · antis · rats · islation · IPA · irse · 。「 · atura  *(init:  others ·  buz · lassian · others · unes)*
- `query R_z`: ilver · islation ·  Yuan · 。「 · lder · etur · rats · AIT  *(init:  buz · lassian ·  others · l ·  presses)*

**Top keys:**

-  to advise you when best to take si and what⟪ dosage⟫?⏎⏎I
-  of ⏎      time. The mentioning of the command⟪ sends⟫ shivers
- :7, John 12:8⏎⏎These⟪ words⟫ of Jesus
-  exhausted and you donor have the means to have it⟪ fixed⟫ or renovated
-  each disorder.)⏎⏎The term "schizophrenia"⟪ is⟫ an inadequate
-  use of egg whites in cocktail recipes⏎⏎Raw eggs⟪ are⟫ all the
- This guide addresses tourist crime, beginning by describing the⟪ problem⟫ and reviewing
- I do know how to connect remotely to another Server⟪ running⟫ Windows Server

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Thanks in advanced!!⏎⏎share¦improve⟦ this⟧  →   in advanced!!⏎⏎share¦im⟪prove⟫ this  (0.77, h4)
-  materials to sort it out. In the⟦ event⟧  →   sort it out. In the⟪ event⟫ that  (0.69, h5)
-  any data loss.⏎⏎share¦improve⟦ this⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (0.66, h4)
- Austin, TX -- (SBWIRE⟦)⟧  →  , TX -- (SBW⟪IRE⟫)  (0.86, h4)
- , “it expects what never was and⟦ never⟧  →   “it expects what never was⟪ and⟫ never  (0.22, h4)
-  choice should slide off like water off a⟦ duck⟧  →   slide off like water off a⟪ duck⟫'s  (0.78, h4)

#### L4 kv2 c28 (head h5) — work 0.017, rate 0.507 | cos(k, init)=0.43, cos(q, init)=0.21, cos(k, q)=+0.46

**Lens reads (trained; init in parentheses):**

- `key S`:  ^= · __)\n\n\n ·  })\n\n\n · _BLOCKS · ()")\n ·  ----------------------------------------------------------------------\n · .Router · _REDIRECT  *(init: ophil · =t ·  anne · ijo · solver)*
- `key S_z`:  ^= · _BLOCKS · .Router · ерж · _REDIRECT · .Std · ANTE · -----------\n  *(init: ophil · applicant · >:: ·  anne · =t)*
- `key R`: hof · pard ·  since · ressing · änge ·  when · eldom · dig  *(init: lessly · ressing · \n\n · most ·  onto)*
- `key R_z`:  since · hof · ressing ·  when ·  sl · eldom · icularly · dig  *(init: lessly · ressing · \n\n ·  to · most)*
- `query S`:  Brazil ·  Europe ·  Honestly ·  freaking ·  snow ·  jet ·  abound ·  hope  *(init:  ki · eri ·  cris ·  pv ·  diagonal)*
- `query S_z`:  ult · 报 ·  Honestly ·  Brazil · bard ·  predic · 主 ·  daring  *(init: .dst ·  ki ·  cris ·  pv · agu)*
- `query R`: -rich ·  features ·  against ·  Against · arest ·  broke · ely · ended  *(init: asin ·  played · acin · amel ·  kick)*
- `query R_z`: -rich ·  features · Since ·  h ·  tells · arest ·  jan · cribed  *(init:  played ·  kick ·  waktu · =f ·  Bangalore)*

**Top keys:**

-  level — men who could think and act independently.⟪ The⟫ totalitarian system
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  in Atlanta and only two in St. Louis.⟪ The⟫ different counties
-  and go over and talk and what not, in⟪ the⟫ middle of
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are
-  intelligence operations across the region and control natural resources.⟪ The⟫ US has
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  to a villain. She creates the central conflict in⟪ the⟫ film when

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  possible to mechanize the lower leadership.⟦ As⟧  →   . . . Earlier dictators⟪ needed⟫ highly  (0.13, h5)
-  ratio is to be 1 : ⟦2⟧  →   water is 2 : ⟪1⟫.  (0.23, h5)
-  from His perspective, you won't recognize⟦ what⟧  →   His perspective, you won't⟪ recognize⟫ what  (0.14, h4)
-  had their own zoning and ordinances. In⟦ St⟧  →   own zoning and ordinances. In⟪ St⟫.  (0.12, h5)
-  as Ethier is with his bat,⟦ he⟧  →   Ethier is with his bat⟪,⟫ he  (0.10, h5)
- , TX -- (SBWIRE)⟦ --⟧  →  , TX -- (SBW⟪IRE⟫)  (0.84, h4)

### L4 kv3

#### L4 kv3 c117 (head h7) — work 0.020, rate 0.397 | cos(k, init)=-0.18, cos(q, init)=0.08, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  the ·  The · The · the · …the ·  THE · /the · -the  *(init:  uh ·  Cloud ·  votre · 我们 ·  Wooden)*
- `key S_z`: caf · , · ultip ·  mö · _COMM ·  the ·  a · .  *(init:  you ·  youre ·  votre ·  (); ·  uh)*
- `key R`: oretical ·  latter · )._ · -) · indsight · irling ·  rest · )”  *(init:  also · also ·  that · auss ·  Jupiter)*
- `key R_z`:  passing · indsight · grading · criptive · fits ·  factual · flows ·  INFORMATION  *(init:  also ·  Jupiter ·  that · also ·  shark)*
- `query S`:  understandably · maybe ·  weird ·  objectively ·  admittedly ·  experimenting ·  technically ·  blatantly  *(init:  votre ·  Db ·  est ·  atl · essay)*
- `query S_z`:  admittedly ·  respawn · inya ·  relocated ·  toured ·  understandably ·  technically · maybe  *(init:  votre · essay ·  atl ·  est ·  개)*
- `query R`: ano · .“ · data · eve ·  organisations ·  themselves · arn ·  datas  *(init: ...\n\n\n ·  ...\n · ,...\n · ...\n ·  ..\n)*
- `query R_z`: .“ · /win ·  Victor ·  recognised · .And · spd · ." · data  *(init:  ...\n · ...\n · ..\n · …\n ·  ..\n)*

**Top keys:**

-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  now a $1.5 billion dollar franchise.⟪ The⟫ company just
-  and go over and talk and what not, in⟪ the⟫ middle of
- . "You don't understand do you? And⟪ the⟫ world isn
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  the contents of the data structure that it protects.⟪ The⟫ global FS
-  in Atlanta and only two in St. Louis.⟪ The⟫ different counties
- , it is unlikely you would die from it.⟪ The⟫ general consensus

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  meant for vintage-era hockey. What-the⟦-⟧  →   vintage-era hockey. What-the⟪-⟫#@  (0.47, h7)
-  Sanskrit, the first two syllables⟦,⟧  →  able, shi, and⟪ in⟫ the  (0.14, h7)
-  drama. The interesting parts were few and⟦ far⟧  →   The interesting parts were few and⟪ far⟫ between  (0.55, h7)
-  options -- I could be wrong, but⟦ I⟧  →   all options -- I could be⟪ wrong⟫,  (0.10, h7)
-  them (well, most of them⟦ did⟧  →  them (well, most of⟪ them⟫ did  (0.34, h7)
- relevant for a wider research community and for⟦ ⟧  →   that our results are⟪ ⟫relevant  (0.07, h6)

#### L4 kv3 c80 (head h7) — work 0.016, rate 0.508 | cos(k, init)=0.38, cos(q, init)=0.12, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`:  ^= · )'],\n · ...">\n ·  )),\n · .sz · -----------\n · "}\n\n ·  })\n\n\n  *(init:  Revolutionary ·  boosted ·  Story · _target ·  revolution)*
- `key S_z`:  ^= · -----------\n · _THREADS · ANTE · _REPLY · .nextToken · _pll · .dart  *(init: _target · _entries ·  Responses ·  Revolutionary ·  boosted)*
- `key R`: -covered · .apache ·  covering ·  covers · ed · -cover ·  cover ·  eff  *(init: any · fter · esty · -writing · unter)*
- `key R_z`: .apache · -covered · STDOUT · ressing ·  eff ·  covering · -cover · ed  *(init: -writing · any · fter · esty · .writer)*
- `query S`:  freaking ·  ppl ·  liken ·  usually ·  coz ·  helping ·  greatly ·  bloody  *(init: $headers · stime ·  PIL · .login ·  reloading)*
- `query S_z`:  coz ·  chevy ·  bola ·  crow · (ps ·  liken ·  sangat · .Html  *(init: $headers · stime · \tlogging ·  PIL · exec)*
- `query R`: -covered · h · most ·  about ·  easiest ·  flush ·  buried · ended  *(init: azzi · izr ·  logical ·  amen · .inc)*
- `query R_z`: -covered ·  easiest ·  h · h ·  flush ·  buried ·  about · .Required  *(init: azzi · .= ·  logical · .utilities ·  amen)*

**Top keys:**

-  level — men who could think and act independently.⟪ The⟫ totalitarian system
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  in Atlanta and only two in St. Louis.⟪ The⟫ different counties
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  now a $1.5 billion dollar franchise.⟪ The⟫ company just
-  Leaf Logo encrusted across his sternum.⟪ The⟫ microscopic media
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually
-  intelligence operations across the region and control natural resources.⟪ The⟫ US has

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 't look at things from His perspective,⟦ you⟧  →   look at things from His perspective⟪,⟫ you  (0.14, h6)
-  the ratio is to be 1 :⟦ ⟧  →   is 2 : 1⟪.⟫ If  (0.16, h6)
-  slender roots that sprout leaves from the⟦ tips⟧  →   from slender roots that sprout⟪ leaves⟫ from  (0.13, h7)
-  qualified assistants even at the lowest level —⟦ men⟧  →  ators needed highly qualified assistants even⟪ at⟫ the  (0.23, h7)
-  by Courtney C. Stevens. I loved⟦ it⟧  →   of my favorite books of this⟪ year⟫ was  (0.19, h7)
- ing the frame, I marked the holes⟦ with⟧  →   surface all the way through the⟪ holes⟫ in  (0.16, h6)

#### L4 kv3 c26 (head h7) — work 0.016, rate 0.511 | cos(k, init)=0.15, cos(q, init)=0.20, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably ·  kinds ·  almost ·  consequently ·  ahead ·  therefore ·  simplicity ·  admittedly  *(init:  teens ·  ahead ·  lurking ·  Teens ·  Ahead)*
- `key S_z`:  ahead ·  consequently ·  almost · formerly · almost · activo · epend ·  admittedly  *(init:  Ahead ·  également ·  ahead ·  biologist · /trunk)*
- `key R`: nas ·  volta ·  —\n\n · atrice · aqu · apolis · vant ·  `\\  *(init: andro · assen · logo · ож · Logo)*
- `key R_z`:  aqu · nas · vant · zheimer ·  `\\ · .Instance · ileaks · naz  *(init: andro · Logo · eax ·  swirl ·  resh)*
- `query S`: ']\r\n\r\n · .).\n\n · """\r\n · !).\n\n · """\n\n · !.\n\n · .\r\n\r\n · ?\n\n\n\n\n\n  *(init: /I ·  '! · """\r\n\r\n · .Def · =(')*
- `query S_z`: """\r\n · .).\n\n · !.\n\n · IBUTE · """\n\n · !).\n\n · ']\r\n\r\n · ERVED  *(init: ?( · =(' · /f ·  elsif · =()*
- `query R`: uve · undry · /Card · oice · obble · esk · cold · eu  *(init: ayo ·  unnamed · weise · Naming ·  Pussy)*
- `query R_z`: cold · (send · obble ·  doc · eu · uve · öße · ")),  *(init: Naming · _lab ·  capitalists · .pivot · .future)*

**Top keys:**

-  "schizophrenia" is an inadequate and misleading⟪ diagnosis⟫."Dis
-  when best to take si and what dosage?⏎⏎I⟪ have⟫ really long
- up vote 2 down vote accepted⏎⏎Your best⟪ option⟫ would be
- After two straight losses to Milwaukee, the Dodgers are⟪ now⟫ 11
-  present in about 1.3% of the⟪ population⟫ though most
-  on wheels...⏎⏎It's almost as if Taylor Hall⟪ is⟫ to John
- Actias luna female sjh.JPG⏎Scient⟪ific⟫ classification⏎
-  $140⏎⏎Cubby inspiration⏎⏎One feature that⟪ I⟫ really wanted

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .⏎⏎Thanks in advanced!!⏎⏎share¦im⟦prove⟧  →   in advanced!!⏎⏎share¦im⟪prove⟫ this  (0.73, h7)
- , “it expects what never was and⟦ never⟧  →   Jefferson, “it expects what⟪ never⟫ was  (0.35, h6)
-  without any data loss.⏎⏎share¦im⟦prove⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (0.65, h7)
-  out, small wiggles from side⟦ to⟧  →  , arms out, small w⟪igg⟫les  (0.48, h7)
-  choice should slide off like water off a⟦ duck⟧  →   slide off like water off a⟪ duck⟫'s  (0.90, h7)
-  drama. The interesting parts were few and⟦ far⟧  →   The interesting parts were few and⟪ far⟫ between  (0.55, h7)

#### L4 kv3 c25 (head h7) — work 0.014, rate 0.456 | cos(k, init)=0.41, cos(q, init)=0.73, cos(k, q)=+0.44

**Lens reads (trained; init in parentheses):**

- `key S`: 556 · ################################################################################\n ·  ######################################################################## · gtest ·  NOW · /Linux · ######################################################################## · WG  *(init: ircraft · """\r\n · lld · _df · '''\r\n)*
- `key S_z`: gtest · gota · VOKE ·  ######################################################################## · #{ · _tool · FFFFFF ·  inout  *(init: UBLISH · arton · /tags · (Frame · Register)*
- `key R`: ...\n\n\n · ?\n\n\n · lew · nek · lio · !\n\n\n ·  Licence ·  histor  *(init: atos ·  Citation · ENDER · peat ·  Length)*
- `key R_z`:  histor · lew · /doc · !< · '])\n\n\n · !\n\n\n · 078 ·  IEEE  *(init: DESCRIPTION · adapt · enuity ·  Roc ·  KNOW)*
- `query S`:  inventions ·  THESE · uably · SION · ilestone ·  PRIVATE · \n\n\n\n\n\n\n\n\n ·  Meanwhile  *(init:  therefore ·  hereby ·  Therefore ·  -----------------------------------------------------------------------------\n · éal)*
- `query S_z`: SION · ilestone · eper · rtype · ublisher · ...\n\n ·  ========================================================================= ·  -----------------------------------------------------------------------------\n  *(init:  hereby ·  THESE ·  ============================================================== · \xading · éal)*
- `query R`:  Brief · brief ·  brief · lient · leck ·  OR · MS ·  Esp  *(init: UCT ·  Brief · era · tri · nofollow)*
- `query R_z`:  Brief ·  brief · brief ·  OR ·  Excellence ·  Esp · MS ·  credential  *(init: /search · nofollow ·  NSS ·  discusses ·  Essay)*

**Top keys:**

-  2020,⏎⏎Next Article: Ethics in Communication⟪⏎⏎⟫Back to
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
-  for Haiti⏎⏎By Peter J. Wampler⟪,⟫ PhD⏎
-  OR⏎⏎Center for Problem-Oriented Policing⟪⏎⏎⟫Powerd
-  mistakes. It turns out that this solar tiny house⟪ article⟫ is probably
-  Abhidhamma⏎⏎Comparative Studies⏎Culture⟪ ·⟫ List of
-  a legal issue and/or a location⏎⏎Find a⟪ Lawyer⟫⏎⏎More

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  would continue to prioritize cybersecurity and data privacy⟦.⏎⏎⟧  →  rief of Year 2018⟪⏎⏎⟫As  (0.29, h7)
-  stones, will vary from individual to individual⟦.⏎⏎⟧  →  land⏎Salivary Stones⟪⏎⏎⟫Sal  (0.25, h7)
-  leaves next year) or even first base⟦.⏎⏎⟧  →   the real problems affecting the Dodgers⟪.⏎⏎⟫While  (0.50, h7)
-  $10⏎Minimum option price⏎⏎How⟦ does⟧  →  10⏎Minimum option price⏎⏎⟪How⟫ does  (0.30, h7)
- ” speech and thereby, enhance communication skills⟦.⏎⏎⟧  →  Next Article: Ethics in Communication⟪⏎⏎⟫Back  (0.20, h7)
-  justice. This is what the police represent⟦.⏎⏎⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.36, h7)

### L4 kv4

#### L4 kv4 c73 (head h8) — work 0.020, rate 0.570 | cos(k, init)=0.04, cos(q, init)=0.20, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`:  dearly ·  Venezuelan ·  Weinstein ·  sincer · ografia ·  horribly ·  humane ·  firsthand  *(init:  community ·  complex ·  communities ·  confess · Lou)*
- `key S_z`: _whitespace · ografia ·  Weinstein ·  Venezuelan ·  incontro · .hardware ·  humane ·  dearly  *(init:  confess ·  Legion ·  community ·  Advance ·  legion)*
- `key R`: RON · eparator ·  Professor · lectron ·  xo · ponsive · 辑 · upon  *(init:  Meanwhile · \ufeff\n\n · iline · ired · etti)*
- `key R_z`:  Professor · lectron ·  dismissal · eparator · Professor ·  Hud ·  characteristic ·  Mozart  *(init: \ufeff\n\n · etti ·  Meanwhile ·  happy ·  Our)*
- `query S`:  kinda ·  inherent ·  continual ·  purely ·  merely ·  solely ·  pure ·  ironically  *(init:  forest · 49 ·  Marsh ·  wilderness ·  drastic)*
- `query S_z`:  continual ·  oneself ·  purely ·  inherent ·  portraying ·  pure · pure ·  inventive  *(init:  Marsh · Drug ·  wilderness · 49 ·  marsh)*
- `query R`: \xa0 ·  itself ·  themselves ·  mort ·  himself ·  apart ·  ende · onen  *(init: etti · y · nut · oo · tie)*
- `query R_z`:  mort ·  ende ·  apart ·  alot · -most ·  itself · \xa0 ·  many  *(init: etti · Eastern ·  assertFalse · Ass · -n)*

**Top keys:**

-  is no aberration.⏎The Biblical story of creation⟪ itself⟫ assigns secondary
-  when a guy like Felipe Lopez went for less money⟪.⟫ Even using
-  were deprived of independent thought. It was thereby possible⟪ to⟫ subject them
-  finally settling on eating the particular plant they are on⟪.⟫ These cater
-  the working channels.⏎⏎Small stones are removed directly,⟪ whereas⟫ large stones
-  and whose value is greater than that of their assets⟪ alone⟫.⏎⏎A
- fitting if you search for minor variables like this⟪.⟫ – 
-  "I'm a 60% disabled vet myself⟪.⟫ It's

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  surface the inside of IKEA furniture is⟦.⟧  →   inside of IKEA furniture is⟪.⟫ As  (0.90, h8)
-  her narrow-mindedness and overprotectiveness⟦.⟧  →  -mindedness and overprotectiveness⟪.⟫ Around  (0.94, h8)
-  aberration.⏎The Biblical story of creation⟦ itself⟧  →  .⏎The Biblical story of creation⟪ itself⟫ assigns  (0.99, h8)
-  modern methods of communication, it is possible⟦ to⟧  →   of communication, it is possible⟪ to⟫ mechan  (0.74, h8)
- at 3:12 in this vid⟦).⟧  →  3:12 in this vid⟪).⟫ You  (0.97, h8)
-  Activision has coming to retail this year⟦.⟧  →   has coming to retail this year⟪.⟫ It  (0.96, h8)

#### L4 kv4 c98 (head h9) — work 0.016, rate 0.459 | cos(k, init)=0.22, cos(q, init)=0.55, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`:  meticulously ·  understandably · .But · fortunately ·  Unfortunately ·  undoubtedly · Obviously ·  accordingly  *(init: .There · There · Entre · ENER · Tem)*
- `key S_z`: `,\n · .',\n · .",\n · }",\n · `. · `). · ows · ).\r\n  *(init: .There · There · Entre ·  There ·  Themes)*
- `key R`:  fortunately ·  jedoch · ette · eo · reas ·  afterward ·  &= · ilde  *(init:  downside · con · ides · -Ch ·  PY)*
- `key R_z`:  jedoch ·  fortunately ·  represents · fortunately · cli ·  corresponds ·  &= ·  unfortunately  *(init:  PY · -Ch ·  downside · con ·  imperfect)*
- `query S`:  elsewhere ·  anywhere ·  muddy ·  desperate ·  eer ·  filmmakers ·  desperately ·  understandably  *(init:  essentials ·  specifics ·  insights · ís ·  Foundations)*
- `query S_z`:  muddy ·  yet ·  elsewhere ·  embodiment ·  beige ·  alors ·  filmmakers ·  Stafford  *(init: ís · dis ·  guise ·  digs ·  Foundations)*
- `query R`: :\n\n · .\n\n ·  nothing ·  —\n\n · iam ·  afterward · —\n\n ·  **  *(init:  —\n\n ·  isn · arde ·  aside ·  we)*
- `query R_z`: .\n\n · :\n\n ·  nothing · iam ·  undoubtedly ·  consider ·  Administrative ·  unfortunately  *(init:  isn ·  we ·  doesn · arde · _NOTE)*

**Top keys:**

-  such as salaries, utilities, taxes and insurance.⟪ However⟫, labor
-  perceive and assume what we may think is happening.⟪ Therefore⟫, as
-  will likely take decades – but it must begin immediately⟪.⏎⟫Infrastructure in
-  TV works. It's what we're used to⟪."⏎⏎⟫The Mart
-  a wood screw could go into and stay put.⏎⏎⟪So⟫ instead,
-  legacies meant anything in post-independence India.⟪ However⟫, his
-  a wider research community and for biomedical applications⟪.⏎⏎⟫In the
-  the sidelines. More groanworthy amusement. ⟪⏎⏎⟫Cut to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  apart from each other and from other flowers⟦.⏎⏎⟧  →   each other and from other flowers⟪.⏎⏎⟫     (0.99, h8)
-  one can change unless specific conditions are met⟦.⏎⏎⟧  →   change unless specific conditions are met⟪.⏎⏎⟫Bl  (0.94, h8)
-  research community and for biomedical applications⟦.⏎⏎⟧  →   and for biomedical applications⟪.⏎⏎⟫In  (0.96, h8)
-  their lives and as their activity level varies⟦.⏎⏎⟧  →   and as their activity level varies⟪.⏎⏎⟫A  (0.87, h8)
-  type of the uncritical recipient of orders⟦.”⏎⏎⟧  →   the uncritical recipient of orders⟪.”⏎⏎⟫Today  (0.96, h8)
-  The patient gradually progresses toward dementia and paralysis⟦.⏎⏎⟧  →   gradually progresses toward dementia and paralysis⟪.⏎⏎⟫P  (0.94, h8)

#### L4 kv4 c127 (head h8) — work 0.015, rate 0.523 | cos(k, init)=0.02, cos(q, init)=0.07, cos(k, q)=+0.41

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably ·  primarily ·  congreg ·  designation ·  charismatic · architecture ·  homeland ·  fundamentally  *(init: Com · (X · bew · Cow ·  Mach)*
- `key S_z`: pository · #, · irmware · Formatting · authorization · WXYZ · apel · avigation  *(init: bew ·  Mach · es · Cow ·  fences)*
- `key R`: \u200c · ldb · ourt · unik ·  Hamp · 稿 · ront · ayo  *(init: edo · ially · enza · esian · dcc)*
- `key R_z`: \u200c ·  Hamp ·  ================================================================= ·  ---------------- ·  deserialize · EI · ront ·  ------------------------------------------------------------------------------------------------  *(init:  Partial ·  part ·  pent · enza · ially)*
- `query S`:  understandably ·  beautiful ·  kinda ·  mainly ·  basically ·  primarily ·  vaguely ·  arguably  *(init:  Roberto · 329 · (dx · *dx ·  Ken)*
- `query S_z`: thesized · izing ·  vaguely ·  understandably ·  beautiful ·  kinda ·  convincing ·  charismatic  *(init:  Roberto ·  Kens ·  Exodus · cura ·  wes)*
- `query R`:     ·  neighborhood · izia ·  plaats ·  neighbourhood ·    · 立 · itat  *(init: inters ·  Partial · ivre · Owned · edo)*
- `query R_z`:     ·  plaats ·  Comple ·    ·  neighborhood · Upon · izia · 身  *(init:  Partial ·  partly · /tutorial ·  complete · Owned)*

**Top keys:**

-  exhausted and you donor have the means to have it⟪ fixed⟫ or renovated
-  shocked or stunned you? Probably you were under the⟪ influence⟫ of a
-  mass will deform spacetime to form a black hole⟪.⟫ Around a
-  want to transfer Full amount of data(All sub⟪folders⟫) from
-  door. They are trying to break into your house⟪.⟫ Immediately you
-  elegant, showy flowers. Both are angios⟪perms⟫, or
-  luna⏎(Linnaeus, 175⟪8⟫)⏎⏎The
-  HADOOP-1269⏎⏎DFS Scalability⟪:⟫ namen

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and yellow eating up the walls around her⟦.⟧  →   eating up the walls around her⟪.⟫ To  (1.00, h8)
-  little past data does not give accurate prediction⟦.⏎⏎⟧  →   data does not give accurate prediction⟪.⏎⏎⟫(  (0.99, h8)
- ⏎(Linnaeus, 175⟦8⟧  →  innaeus, 175⟪8⟫)⏎⏎  (1.00, h8)
-  to increase transparency, efficiency, and collaboration⟦.⟧  →   transparency, efficiency, and collaboration⟪.⟫ We  (1.00, h8)
-  stunned you? Probably you were under the⟦ influence⟧  →  ? Probably you were under the⟪ influence⟫ of  (1.00, h8)
-  Action, activity and the chance to play⟦⏎⏎⟧  →   activity and the chance to play⟪⏎⏎⟫566  (1.00, h8)

#### L4 kv4 c12 (head h8) — work 0.014, rate 0.439 | cos(k, init)=0.07, cos(q, init)=0.08, cos(k, q)=+0.58

**Lens reads (trained; init in parentheses):**

- `key S`: -st · (st · St ·  St · _st · \tB · \tp · \tb  *(init:  Sax · 45 · _value · อ · 675)*
- `key S_z`: -st · _st · St · (st · \tst · Fl ·  St · -b  *(init:  Sax · **: ·  fres ·  MyClass · _posts)*
- `key R`: iter · em · board · alyze · im · ifies · erg · light  *(init: uai · .getLog · aire · deen · ularity)*
- `key R_z`: light · em · ifies · im · ag · iter · erg · -in  *(init: .getLog ·  tab · gency · quiring · ocrine)*
- `query S`: Mac · $b · )',' · рав · _SC · ол · _met · Fl  *(init: 945 · __)\n\n\n ·  })\n\n\n ·  .\n\n\n\n · ".\n\n\n\n)*
- `query S_z`: )',' · рав · _met · formatted · Mac · $b · _ACTIVITY · ?\n\n  *(init: 945 · ersen ·  Mahm · 546 · 745)*
- `query R`: agger · sheet · rir · ripp · IFF · LD ·  Led · ongo  *(init: ApiClient · Equ · odia ·  equ · aket)*
- `query R_z`: sheet · LD · ----\n · rir · ripp ·  Led ·  LD · agger  *(init: Equ ·  equ · .equ · ApiClient ·  Equ)*

**Top keys:**

-  make it all right.⏎⏎Shake some Action –⟪ Fl⟫amin’
-  The mentioning of the command sends shivers down their⟪ sp⟫ines.
-  solar masses at the center of our Milky Way.⏎⏎⟪St⟫ellar black
-  Albany, SUNY⏎Site Menu ▼⏎⏎⟪Cr⟫imes Against
- ony structures causing injury.⏎⏎Types of head injuries:⏎⏎⟪Cont⟫usion or
- rgmp.. OMG WTF WAS UP WITH ALL THE⟪ CON⟫TESTANTS
-  Oct / Nov 2009⏎⏎Pin It⏎⏎⟪FR⟫FI 
-  no one can change unless specific conditions are met.⏎⏎⟪Bl⟫ah,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎12,202pages on⏎this⟦ wiki⟧  →  ,202pages on⏎this⟪ wiki⟫⏎  (1.00, h8)
- edirected from Luna moth)⏎Jump to⟦:⟧  →   from Luna moth)⏎Jump to⟪:⟫ navigation  (0.96, h8)
- ):520. doi:10.320⟦1⟧  →  . doi:10.320⟪1⟫/e  (1.00, h8)
-  balance me out?⏎no reactions⏎⏎comments⟦ (⟧  →   out?⏎no reactions⏎⏎comments⟪ (⟫7  (1.00, h8)
-  15 '13 at 12:⟦14⟧  →   '13 at 12:⟪14⟫⏎⏎  (1.00, h8)
- ⏎⏎9 Answers 9⏎⏎up vote⟦ ⟧  →   Answers 9⏎⏎up vote⟪ ⟫2  (1.00, h8)

### L4 kv5

#### L4 kv5 c108 (head h11) — work 0.019, rate 0.488 | cos(k, init)=0.35, cos(q, init)=0.30, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`:  anywhere ·  kinds ·  understandably ·  desperately ·  admittedly ·  supposedly ·  almost ·  specifically  *(init:  ambiance · _TRANSFORM ·  convened · structor ·  constraints)*
- `key S_z`:  anywhere ·  admittedly ·  kinds · between ·  almost · -ish ·  certainly · something  *(init: _TRANSFORM ·  ambiance · recision · directive · structor)*
- `key R`: atrice · zech · iland · SCO · mah · nas · apolis · Strategy  *(init:  Yours ·  struct ·  Whisper · atrice · emit)*
- `key R_z`: atrice ·  handic ·  impair ·  evidenced · mah · zech ·  brace ·  specializing  *(init: pired ·  Speakers ·  Yours ·  meetup ·  inh)*
- `query S`: eva · fra · /\n\n\n · än · %B · ersed · :'+ · .lbl  *(init: Req · 396 · levant · Required · û)*
- `query S_z`: submitted · .lbl · :'+ · %B · verages · .fn · ités · ":[-  *(init: levant · patible · Req · minster · umed)*
- `query R`: ymb · obble · irit ·  atas · maf · ERE · 隐藏 · rive  *(init: orp ·  Aires · emit · imonials · ymb)*
- `query R_z`:  atas · obble ·  Slots · msgs · 隐藏 · ymb ·  hacking · GNUC  *(init: orp ·  inhal ·  colleg ·  Silva ·  Tup)*

**Top keys:**

- I'm not sure what you mean by 'PHP⟪ Email⟫ Migration',
-  of ⏎      time. The mentioning of the command⟪ sends⟫ shivers
-  for 3 timeframes to roughly gauge bias of⟪ market⟫ now.
-  we seen those things on the Internet. Banners⟪,⟫ pop-ups
-  HADOOP-1269⏎⏎DFS Scalability⟪:⟫ namen
-  exhausted and you donor have the means to have it⟪ fixed⟫ or renovated
- ⏎⏎I do know how to connect remotely to another⟪ Server⟫ running Windows
-  I don't ovulate till after day 20⟪.⏎⏎⟫Any advice

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  materials to sort it out. In the⟦ event⟧  →   sort it out. In the⟪ event⟫ that  (0.95, h10)
-  should slide off like water off a duck⟦'s⟧  →   slide off like water off a⟪ duck⟫'s  (0.70, h11)
- , “it expects what never was and⟦ never⟧  →  it expects what never was and⟪ never⟫ will  (0.64, h10)
- , giving the film its authenticity, also⟦ its⟧  →   the film its authenticity, also⟪ its⟫ imper  (0.58, h10)
-  of all options -- I could be wrong⟦,⟧  →   a third party application, I⟪ think⟫ it  (0.66, h11)
- ⏎Status : Available For Download⏎Last⟦ checked⟧  →   : Available For Download⏎Last⟪ checked⟫ :  (0.71, h10)

#### L4 kv5 c22 (head h10) — work 0.018, rate 0.506 | cos(k, init)=0.28, cos(q, init)=0.12, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`: )'],\n ·  ^= ·  })\n\n\n · "}),\n · "}\n\n · ()")\n · />.\n\n · ','=',  *(init:  })\n\n\n · __)\n\n\n · '\n\n\n · ...\n\n\n · …\n\n\n)*
- `key S_z`:  ^= · .parametrize · ANTE · ()")\n · -----------\n · .portal · />.\n\n · .Std  *(init:  princes · -functional ·  garment · %'\n ·  retailer)*
- `key R`: ressing ·  pity ·  eff ·  when · dig ·  myself ·  everyone ·  someone  *(init: essen · unter ·  specializing · radi · lim)*
- `key R_z`: ressing ·  when · STDOUT ·  eff ·  pity · dig · pillar · criptive  *(init: unter · lim ·  specializing · essen ·  anywhere)*
- `query S`:  freaking ·  weird ·  scary ·  scared ·  abound ·  bigger ·  officially ·  glorious  *(init:  geopol ·  fines ·  lobbying ·  Rockies ·  cheaper)*
- `query S_z`:  freaking ·  trash ·  color ·  weight ·  legit ·  freeing ·  abound ·  Helpful  *(init:  geopol ·  Trades ·  fines ·  lobbying ·  Rockies)*
- `query R`:  business ·  only ·  it ·  entirely ·  image · .That ·  courses ·  people  *(init:  here · icularly ·  asset · udging · alling)*
- `query R_z`:  business · .That ·  it ·  only ·  entirely ·  image ·  courses · -only  *(init:  asset · icularly · alling · udging · =color)*

**Top keys:**

-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  level — men who could think and act independently.⟪ The⟫ totalitarian system
-  in Atlanta and only two in St. Louis.⟪ The⟫ different counties
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  intelligence operations across the region and control natural resources.⟪ The⟫ US has
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
- , it is unlikely you would die from it.⟪ The⟫ general consensus
-  risk from the calamitous effects of climate change.⟪ The⟫ new study

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , price point for kids is important as⟦ is⟧  →   point for kids is important as⟪ is⟫ being  (0.81, h10)
-  of faux-gravitas that has the⟦ added⟧  →  -gravitas that has the⟪ added⟫ irrit  (0.54, h10)
-  people were deprived of independent thought. It⟦ was⟧  →   deprived of independent thought. It⟪ was⟫ thereby  (0.31, h10)
-  'terrorist'. Besides what does it⟦ matter⟧  →  ist'. Besides what does it⟪ matter⟫ to  (0.68, h10)
-  bitter which he showed he was, was⟦ a⟧  →   he showed he was, was⟪ a⟫ display  (0.39, h10)
-  work around Ethier's problems, and⟦ that⟧  →   Ethier's problems, and⟪ that⟫ could  (0.25, h10)

#### L4 kv5 c1 (head h10) — work 0.015, rate 0.410 | cos(k, init)=0.33, cos(q, init)=0.32, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`:  The · The ·  THE · :The · …the ·  the · nThe · >The  *(init: ,\n\n\n\n ·  Ann · \n  \n ·  Kardashian ·  ann)*
- `key S_z`: ”. ·  如 · .tif · Ä · ». ·  Alle · . · (il  *(init:  dej · stash ·  Linkedin ·  crossword · 今)*
- `key R`:  slightest · oretical · ubs ·  continu · fts ·  unfortunately · apy ·  “  *(init:  :( · otope · asn ·  Monaco · otts)*
- `key R_z`:  unfortunately ·  Essay · fortunately ·  fanc · apy · opened ·  essay ·  obviously  *(init:  :( · Given ·  Autism ·  Monaco ·  Artist)*
- `query S`:  murky ·  thankfully ·  omnip ·  erratic ·  mundane ·  brilliant ·  lust ·  drastically  *(init:  inspiration ·  lovely · 人 ·  strangers ·  Heavenly)*
- `query S_z`:  omnip ·  crystal ·  murky ·  lust ·  thankfully ·  mundane ·  tweaks ·  spiritual  *(init:  blessed · _people ·  tutti · neath · 人)*
- `query R`:  while ·  or ·  While · nik ·  and ·  classified · Paper · :\n\n  *(init:  trivia ·  infinity ·  colored ·  living ·  richest)*
- `query R_z`:  While ·  while · Paper ·  classified ·  Adams ·  PIX ·  (+ ·  ()\n\n  *(init:  trivia ·  infinity ·  help ·  creatures ·  shade)*

**Top keys:**

-  take to address the problem and to evaluate responses.⟪ The⟫ guide addresses
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  may behave as invasive species and spread disease.” While⟪ the⟫ fear of
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  what else is happening within your astrological chart.⟪ The⟫ emotional response
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to sort it out. In the event⟦ that⟧  →   it out. In the event⟪ that⟫ the  (0.59, h10)
-  change is killing humans around the world.⏎⏎⟦More⟧  →   killing humans around the world.⏎⏎⟪More⟫ than  (0.39, h10)
-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.70, h11)
- , and insightful decision-making.⏎⏎For those⟦ of⟧  →   insightful decision-making.⏎⏎For those⟪ of⟫ us  (0.37, h10)
-  531 530 PART IV HIG⟦HER⟧  →  ⟪Gain⟫ up  (0.63, h10)
-  at night. You call the police.⏎⏎⟦We⟧  →  . You call the police.⏎⏎⟪We⟫ turn  (0.52, h10)

#### L4 kv5 c110 (head h11) — work 0.014, rate 0.418 | cos(k, init)=0.51, cos(q, init)=0.75, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`:  blog · -article ·  Artikel ·  Blog ·  article ·  Please · (http · !!!!  *(init: １０ · -reply ·  gep · ้อ ·  コ)*
- `key S_z`: -article ·  comentario ·  Artikel · <!-- · @return ·  commentaire · .Thread · /blog  *(init:  gep · @hotmail · creativecommons · elpers · :right)*
- `key R`: za ·  Editorial ·  Topic · forum · das ·  Discussion · ETA ·  Contributor  *(init:  anywhere ·  here ·  anybody · zens · tes)*
- `key R_z`: blog · /comments ·  Editorial · za ·  Publish ·  publish ·  citations · forum  *(init:  anywhere ·  here ·  hot ·  anyone ·  any)*
- `query S`:  Hive · _banner · /perl ·  permalink ·  posting ·  NG · ="../../ ·  Please  *(init: .net ·  permalink · _banner ·  esta · .I)*
- `query S_z`: /perl · _banner ·  permalink · :flutter ·  Hive · malink · (QWidget · Submit  *(init: .net ·  permalink · malink ·  esta · .de)*
- `query R`:  posts ·  posted ·  vot ·  Disqus ·  posting ·  Posting · forum ·  Blogger  *(init:  Disqus · oter ·  Blogger ·  coment ·  Posting)*
- `query R_z`:  posts ·  posted ·  posting ·  vot ·  Disqus ·  Posting ·  Blogger · forum  *(init:  spam ·  Disqus ·  mast · oter ·  Blogger)*

**Top keys:**

-  easy and fast.⏎⏎This is not another of those⟪ posts⟫ that you
- .⏎⏎Thanks in advanced!!⏎⏎share¦improve this⟪ question⟫⏎⏎9
-  without any data loss.⏎⏎share¦improve this⟪ question⟫⏎⏎2
-  has a challenge out to which I actually want to⟪ post⟫ a response
-  mistakes. It turns out that this solar tiny house⟪ article⟫ is probably
- ing/⏎⏎Other suggestions?⏎⏎share¦improve this⟪ question⟫⏎Care
-  – Flamin’ Groovies⏎⏎⏎⏎In my last⟪ blog⟫ post I
- ⏎⏎⏎  • Nichole (DirrtyH⟪)⏎⟫    

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  15 '13 at 12:⟦14⟧  →   minor variables like this. –⟪ ⟫ ch  (0.25, h11)
- improve this answer⏎I upv⟦oted⟧  →  !!⏎⏎share¦improve this⟪ question⟫⏎⏎  (0.15, h11)
- , you'll find more options.⏎⏎share⟦¦⟧  →   question⏎⏎2 Answers 2⟪⏎⏎⟫I  (0.32, h11)
-  Ebisu Chuugaku — solarblade⟦ @⟧  →  atari⏎⏎Would love a⟪ comment⟫ every  (0.21, h11)
- 9-04-20 20:⟦21⟧  →  !⏎⏎The Fiery Cross Reviews⟪⏎⏎⟫   (0.09, h11)
-  you, Indian Idol!⏎⏎⏎megan said⟦...⏎⏎⟧  →   Indian Idol!⏎⏎⏎megan said⟪...⏎⏎⟫i  (0.80, h10)

### L4 kv6

#### L4 kv6 c73 (head h13) — work 0.041, rate 0.398 | cos(k, init)=0.23, cos(q, init)=0.56, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe ·  the · _the ·  The ·  THE · /the · nThe · -The  *(init:  the · ...">\n · __))\n · %"),\n · ,),\n)*
- `key S_z`: \tthe · _the · /the · InThe · -the ·  By · -The · nThe  *(init:  the ·  The · the · The ·  THE)*
- `key R`: hone · ember · eto ·  slightest ·  general ·  saying · yn · yny  *(init:  faces · ses ·  beginning · _faces ·  slightest)*
- `key R_z`:  th ·  what ·  marrow · eto ·  L ·  ears ·  saying ·  JP  *(init:  beginning ·  faces · __, · _faces ·  Ark)*
- `query S`:  hum ·  objectively ·  precious ·  publicly ·  hopefully ·  humanity ·  mature ·  deflect  *(init: perhaps ·  nowhere ·  anywhere ·  perhaps ·  wholly)*
- `query S_z`:  hum ·  deflect ·  urb ·  mature ·  prosper ·  fully ·  publicly ·  objectively  *(init: perhaps ·  semi · \tthe · 外 ·  pertaining)*
- `query R`: </ · -rich · vest · -- · ...</ · ... · ----- ·  riches  *(init: \n ·  latest · ... ·  we ·  office)*
- `query R_z`: </ · -- · -rich · ----- · vest · ...</ · --- · ...  *(init:  we · \n · ... · ...... · ....)*

**Top keys:**

- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  and open data, which brought value and purpose to⟪ the⟫ data—
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  way that I think it should be shifted. At⟪ the⟫ end of
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.89, h13)
- 1000⏎up to 92%⏎⟦Minimum⟧  →  ⟪Gain⟫ up  (0.69, h13)
-  care, but no warranty, express or⟦ implied⟧  →  ⟪Learn⟫ About  (0.69, h13)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.85, h13)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  ⟪Crow⟫dfunding  (0.73, h13)
- . The new study, while rough around⟦ the⟧  →  ⟪New⟫ Research  (0.35, h12)

#### L4 kv6 c45 (head h13) — work 0.031, rate 0.420 | cos(k, init)=0.60, cos(q, init)=0.79, cos(k, q)=+0.37

**Lens reads (trained; init in parentheses):**

- `key S`: .\r\n\r\n ·  ).\n\n · '\r\n\r\n · @\n\n · ")\r\n\r\n · .")\n\n · .");\n\n · ');\n\n  *(init: .\r\n\r\n · 。 · /.\n\n · .< · =""/>\n)*
- `key S_z`: .\r\n\r\n · .\r\n · #\n\n · '})\n · .</ · 。</ · @\n\n · .");\n\n  *(init: .< · 。 · .</ ·  . ·  }.)*
- `key R`: oa ·  hereby · audi ·  however · oft · FFE ·  Attached ·  edit  *(init: icity ·  Thus ·  However ·  Earlier ·  Even)*
- `key R_z`:  However ·  edit ·  éc ·  however ·  Obviously ·  wohl ·  obviously · However  *(init:  However ·  Thus ·  Even · However ·  But)*
- `query S`:  ...\r\n · \r\n\r\n\r\n ·  Basically ·  \n \n ·  Meanwhile ·  basically ·  yeah · %'\n  *(init:  understandably ·  thankfully ·  anymore ·  really ·  recently)*
- `query S_z`:  ...\r\n · %'\n · \r\n\r\n\r\n · `. · !!!\n ·  \r\n · "];\n ·  [];\n  *(init:  anymore ·  thankfully ·  também ·  really ·  meanwhile)*
- `query R`: :\n\n ·  :\n\n ·  —\n\n · ?\n\n · –\n\n ·  Here ·  But · ：\n\n  *(init:  Paper · reas ·  —\n\n · :\n\n · Paper)*
- `query R_z`:  aunt ·  But ·  :\n\n · :\n\n ·  However ·  Here ·  Also · ：\n\n  *(init:  Paper · Paper ·  paper ·  Also ·  agrees)*

**Top keys:**

-  with a mere 30% humidity qualifies as such⟪.⏎⟫We love
-  I thought the following claim sounds bit out of character⟪.⏎⏎⟫The Gandhi
-  post, but that the information can be really useful⟪).⏎⏎⟫I come
-  deal with the poor should always be through private charity⟪.⏎⏎⟫However,
-  - stem from the proteostasis failure. ⟪⏎⏎⟫My group
-  to sing. But its way more than that too⟪.⏎⏎⟫Take last
-  beliefs and values the greater disruptive the Uranus transit⟪.⏎⏎⟫Some common
-  the central means by which totalitarian regimes control their populace⟪.⏎⏎⟫To do

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  put it right in front of the users⟦."⏎⏎⟧  →   believe I know what people want⟪."⏎⏎⟫War  (0.34, h13)
-  does not necessarily assure you the correct prediction⟦.⏎⏎⟧  →   you to be for someone else⟪.⏎⏎⟫To  (0.35, h13)
-  position as a leader in the furniture market⟦.⟧  →   able to save his furniture business⟪.⏎⏎⟫Gu  (0.19, h13)
-  is very important, especially for large families⟦."⟧  →   important, especially for large families⟪."⟫ Family  (0.21, h13)
-  laser fibers are used through the working channels⟦.⏎⏎⟧  →   relief of the obstructed duct⟪.⏎⏎⟫Def  (0.33, h13)
-  S. needs China more than vice versa⟦.⏎⏎⟧  →  , after the Dutch government gave⟪.A⟫ brief  (0.21, h13)

#### L4 kv6 c99 (head h12) — work 0.017, rate 0.534 | cos(k, init)=0.08, cos(q, init)=0.75, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`: fec · :'+ ·  Fuk ·  fec ·  Kö ·  Nak ·  Dek ·  EXCEPTION  *(init:  very ·  cents ·  fairly ·  paragraphs ·  bucks)*
- `key S_z`: :'+ · fec ·  Dek ·  tearDown ·  EXCEPTION · lo · raquo ·  Fuk  *(init:  cents · bable ·  fairly ·  bucks ·  abstraction)*
- `key R`: aster ·  deactivate · acies · isl · ajan · agar ·  Fac · ASTER  *(init: \x80 · pace · road · об · achel)*
- `key R_z`:  deactivate · aster · acies ·  Fac ·  Ski · ajan · agar ·  recess  *(init: € ·  allowable · amics · \x80 ·  cosm)*
- `query S`:  largely ·  mainly ·  ironically ·  presumably ·  understandably ·  hopefully ·  widely ·  obviously  *(init:  largely ·  hopefully ·  mainly ·  principally ·  supposedly)*
- `query S_z`:  ironically ·  vaguely ·  admittedly ·  envisioned ·  widely ·  presumably ·  mainly ·  obviously  *(init:  vaguely ·  purposely ·  supposedly ·  ironically ·  glance)*
- `query R`: \n \n · UTO ·  \n · itat ·  sav ·  ### · ODO · itize  *(init: UTO · &C ·  sav · &amp · .it)*
- `query R_z`:  ### ·  sav · \x08 · \t\n · _TODO ·  deactivate · /oauth · ,\\\n  *(init: (ag ·  aff ·  ag · CRC · .it)*

**Top keys:**

-  thrive due to the abundant supply of cheap timber paired⟪ with⟫ relatively cheap
-  Chuck E. Cheese's is more of a special⟪ occasion⟫ thing,"
- ?⏎⏎⏎⏎⏎⏎⏎548 567 624 719 ⟪852⟫ 102
-  as I don't see how PHP fits into the⟪ equation⟫.⏎⏎That
-  just enough to keep me reading. And I will⟪ admit⟫, by
-  fire but filled with a column of smoke that seemed⟪ to⟫ come in
-  other close ally in the region, under the pretext⟪ of⟫ humanitarian operations
- ists⏎⏎This guide addresses tourist crime, beginning by⟪ describing⟫ the problem

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to keep me reading. And I will⟦ admit⟧  →   me reading. And I will⟪ admit⟫,  (0.87, h12)
- .⏎⏎Your children’s bicycles are stolen out⟦ of⟧  →   children’s bicycles are stolen out⟪ of⟫ your  (0.76, h12)
-  ally in the region, under the pretext⟦ of⟧  →   the region, under the pretext⟪ of⟫ humanitarian  (0.66, h12)
-  to the abundant supply of cheap timber paired⟦ with⟧  →   abundant supply of cheap timber paired⟪ with⟫ relatively  (0.82, h12)
-  on the social behavior of squirrel monkeys with⟦ frontal⟧  →   social behavior of squirrel monkeys with⟪ frontal⟫ lesions  (0.78, h12)
-  and EA took the axe to a number⟦ of⟧  →   took the axe to a number⟪ of⟫ its  (0.68, h12)

#### L4 kv6 c59 (head h12) — work 0.016, rate 0.579 | cos(k, init)=0.19, cos(q, init)=0.21, cos(k, q)=+0.61

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably ·  principally ·  largely ·  very ·  primarily ·  mainly ·  mostly ·  supposedly  *(init: 387 ·  documentary ·  respondent ·  compiling · 378)*
- `key S_z`: ’y · _focus · same · ize · inition ·  pund ·  configs · qml  *(init:  compiling ·  respondent · 387 ·  domicile · _FILL)*
- `key R`: &C · ritt · etat ·  Independ · ippo · anka · +S · opp  *(init: soever · undry · itable ·  Err · ayout)*
- `key R_z`: gx · ritt ·  lr · _scheme · cosystem · _ros · \tps · :update  *(init: ayout ·  Estado ·  Consort · unched ·  Err)*
- `query S`:  today ·  mainly ·  fulfill ·  soon ·  understandably ·  nowadays ·  merely ·  sensed  *(init: Respond ·  investigations ·  investigation ·  survey ·  pap)*
- `query S_z`:  fulfill ·  constitute ·  today ·  assorted ·  sensed ·  nowadays ·  glance · ize  *(init:  pap · Respond · oll · 387 · OSP)*
- `query R`:  neighbourhood ·  neighborhood · etat · &amp ·  aff · \n \n · k · UTO  *(init: dens ·  Osw · den · routine · ian)*
- `query R_z`:  aff · k · kc · CRC ·  neighborhood · -body ·  unint · \n     \n  *(init: dens · -ios · den · timezone ·  Ellis)*

**Top keys:**

-  The Test is 1hr duration.⏎Start Test⟪⏎⏎⟫   Time
-  to transfer Full amount of data(All subfolders⟪)⟫ from one
-  of general relativity predicts that a sufficiently compact mass⟪ will⟫ deform spac
-  a quote from Thomas Jefferson:⏎⏎“If a nation expects⟪ to⟫ be ignorant
-  20.⏎⏎Any advice? Would soy balance me⟪ out⟫?⏎no
-  Common⏎  2. HADOOP-⟪126⟫9⏎⏎
- ? http://www.spiderfinancial.com/support/documentation⟪/⟫numxl
-  of ⏎      time. The mentioning of the command⟪ sends⟫ shivers

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ism and psychotherapy⏎⏎Four Noble Truth⟦s⟧  →   psychotherapy⏎⏎Four Noble Truth⟪s⟫⏎  (0.66, h12)
-  Thomas Jefferson:⏎⏎“If a nation expects to⟦ be⟧  →  :⏎⏎“If a nation expects to⟪ be⟫ ignorant  (0.72, h12)
-  with fire. Beijing is unlikely to capit⟦ulate⟧  →  . Beijing is unlikely to capit⟪ulate⟫ in  (0.81, h12)
- ademic article⏎  • Show author(s⟦)⟧  →  ⏎  • Show author(s⟪)⟫ (  (0.55, h12)
- ARUTO, but I have not come⟦ across⟧  →  , but I have not come⟪ across⟫ a  (0.58, h12)
- .JPG⏎Scientific classification⏎Kingdom⟦:⟧  →  Scientific classification⏎Kingdom⟪:⟫ Animal  (0.77, h12)

### L4 kv7

#### L4 kv7 c117 (head h14) — work 0.027, rate 0.442 | cos(k, init)=0.54, cos(q, init)=0.88, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`: .\r\n\r\n · ”.\n\n ·  '). · :") ·  ""). ·  ).\n\n · .).\n\n · !".  *(init: cite · DataType ·  attacked ·  emotions ·  exclaimed)*
- `key S_z`:  '). · 。</ ·  ""). · ".\n\n · ).\n\n · /'. · .\n\n · ).</  *(init: cite · !</ · .</ · DataType · .fromString)*
- `key R`: /.\n\n · reas · .\n\n · 。\n\n · elpers ·  hereby · %.\n\n · afil  *(init: lator · :\n\n · .\n\n ·  About · inem)*
- `key R_z`: /.\n\n · 。\n\n · %.\n\n · elpers · .\n\n · 165 ·  Deze · 94  *(init: .\n\n · :\n\n ·  About · "),\n\n · lator)*
- `query S`: “. · .". · %). · !!!!! ·  """. · %. ·  ]. · !".  *(init: “. · %). · .". · ]'). ·  {}'.)*
- `query S_z`: %. · “. · %). · ”. · .". · ". · !!!!! ·  """.  *(init: ”. · “. · %). · `). · %.)*
- `query R`: \xa0 · \xa0\xa0 · \xa0\xa0\xa0 · :\n\n ·  However ·  Finally · –\n\n · ible  *(init: :\n\n · \xa0 ·  :\n\n · \xa0\xa0 · \xa0\xa0\xa0)*
- `query R_z`:  However ·  Karl ·  Although ·  It ·  While · ________________________________ ·  Finally ·  This  *(init: :\n\n ·  However · ：\n\n ·  "." · \ufeff\n\n)*

**Top keys:**

-  not worth it, simply to make a better cocktail⟪.⏎⏎⟫Cock
-  I thought the following claim sounds bit out of character⟪.⏎⏎⟫The Gandhi
- -tech manufacturing approach could sell similar products at lower prices⟪.⏎⏎⟫In addition
-  to disagree,' settling their differences as friends and allies⟪.⏎⏎⟫    At
- 12018, as the scientists wrote in the study⟪.⏎⏎⟫Equipped
-  post, but that the information can be really useful⟪).⏎⏎⟫I come
-  the central means by which totalitarian regimes control their populace⟪.⏎⏎⟫To do
-  you can follow same process on any other client too⟪.⏎⏎⟫  

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to increase labor rates as well as costs⟦.⟧  →   sell similar products at lower prices⟪.⏎⏎⟫In  (0.61, h14)
- , a position he has no business playing⟦.⟧  →  , whose range continues to decline⟪.⏎⏎⟫R  (0.52, h14)
-  of snow or a tempest, maybe⟦.⟧  →   for the materials that you need⟪.⏎⏎⟫House  (0.67, h14)
-  practical arrangements in both military and civilian fields⟦.⟧  →  -Israel Peace Treaty (1979⟪).⏎⏎⟫     (0.19, h14)
-  link it does not sound applicable at all⟦.⟧  →  agh Jan 15 '13⟪ at⟫   (0.24, h14)
- ol does work in a lot of people⟦.⟧  →   coffee - a caffeine withdrawal headache⟪.⏎⟫You  (0.23, h14)

#### L4 kv7 c2 (head h15) — work 0.022, rate 0.471 | cos(k, init)=0.04, cos(q, init)=0.03, cos(k, q)=-0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  largely ·  mainly ·  understandably ·  primarily ·  guys ·  mostly ·  widely ·  specifically  *(init: onne · ryn · _coeffs · REA · iska)*
- `key S_z`:  largely ·  mainly ·  primarily ·  lugar ·  purely ·  figured ·  almost ·  mostly  *(init: onne · inite · onta · adius · _accel)*
- `key R`: ensa · atatype ·  [...]\n\n · iddleware ·  Coun ·  forwards · subject ·  neighbourhood  *(init:  Passed · .Sm · ailer · aseline · aler)*
- `key R_z`: atatype ·  forwards · .two · /utils · Western · Won · ensa ·  pcs  *(init:  Passed · _Get ·  passed · 095 · 096)*
- `query S`: ."\n\n\n · )))\n\n · ()))\n\n ·  })\n\n\n · "}\n\n · .)\n\n\n\n · ']);\n\n · ');\n\n  *(init: )'],\n · ')}\n · ))):\n · ')):\n ·  )),\n)*
- `query S_z`: ."\n\n\n · .\n\n · )))\n\n · "}\n\n · }"\n\n · $")\n · ']);\n\n ·  })\n\n\n  *(init: уст · ')):\n · ":{\n · '):\r\n · "]:\n)*
- `query R`: rier ·  inher ·  inherit ·  {}),\n · .call · riers ·  Borders · rames  *(init: ?;\n · {\n ·  &\n ·  \\\\\n · ivery)*
- `query R_z`: rier ·  inher ·  {}),\n ·  Loader · .= · .TIME ·  inherit · .call  *(init: {\n ·  \\\\\n ·  ix · .{ ·  {\n)*

**Top keys:**

- 3 timeframes to roughly gauge bias of market now⟪.⟫ Similarly,
- , last was 34 days previous was 33⟪ and⟫ I don
-  we seen those things on the Internet. Banners⟪,⟫ pop-ups
-  14 May 1948, American President Truman⟪ extended⟫ recognition to
-  I’ve Heard⏎⏎You hear someone pr⟪ying⟫ at your
-  to resist⏎⏎Gabrielle Marion-Rivard⟪ and⟫ Alexandre Land
-  Store Concepts Paper Sonora, Mexico was the ideal⟪ location⟫ for Guill
- 4th Birthday!⏎⏎On April 1st,⟪ little⟫ Miss Gr

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .⏎⏎Thanks in advanced!!⏎⏎share¦im⟦prove⟧  →   in advanced!!⏎⏎share¦im⟪prove⟫ this  (0.49, h14)
-  without any data loss.⏎⏎share¦im⟦prove⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (0.39, h14)
-  materials to sort it out. In the⟦ event⟧  →   sort it out. In the⟪ event⟫ that  (0.65, h14)
-  self-interest of those who make it and⟦ those⟧  →   the enlightened self-interest of those⟪ who⟫ make  (0.54, h15)
-  choice should slide off like water off a⟦ duck⟧  →   slide off like water off a⟪ duck⟫'s  (0.51, h14)
- ? Would soy balance me out?⏎no⟦ reactions⟧  →   soy balance me out?⏎no⟪ reactions⟫⏎⏎  (0.77, h15)

#### L4 kv7 c36 (head h15) — work 0.019, rate 0.396 | cos(k, init)=0.47, cos(q, init)=0.70, cos(k, q)=+0.50

**Lens reads (trained; init in parentheses):**

- `key S`:  NEWS ·  remix · Editor ·  hiatus · banner · editor ·  rss · WG  *(init: -url · ictured · Watch · (Photo · {:)*
- `key S_z`:  gep · /favicon · ้อ · {: ·  rss · youtu · editor · &page  *(init: ictured · -url · _-_ · {: · (This)*
- `key R`: .lu · yn · else ·  foregoing · арт · atus · elo · awa  *(init: quette ·  Getty · .ly · ub · opic)*
- `key R_z`:  medio · else ·  udp · .m ·  yaml · elo · арт · 403  *(init: quette ·  Getty · 403 ·  orange · 253)*
- `query S`: talk ·  THIS ·  !\n · iasco ·  NEWS ·  antics · ´s ·  más  *(init:  !\n · !\r\n · ~\n · :)\n · ,...\n)*
- `query S_z`: talk · azione ·  !\n · Ltd · :)\n · ***\n · )(\n ·  <\n  *(init:  +\n ·  '\n ·  --\n ·  !\n · )(\n)*
- `query R`: \xa0 ·  \xa0 \xa0 ·  >>\n\n · \xa0\xa0\xa0\xa0 ·  #: ·  \xa0 · \xa0\xa0 · \xa0\xa0\xa0  *(init:  #: · N · .svg ·  ¦ · \tN)*
- `query R_z`: .: ·  \xa0 \xa0 ·  \xa0 ·  >\n\n ·  GS ·  >>\n\n ·  #: ·  │  *(init:  >\n\n · .N · N ·  Logo · .PNG)*

**Top keys:**

- , 2013) - News -⏎Switch Lights⟪⏎⏎⟫The lights
- geny.onishchenko@uib.no⏎⟪ ⟫ • Phone
- Translated by: Aoitenshi⏎⏎« Prev⟪ Chapter⟫ ¦ Main
-  Shiritsu Ebisu Chuugaku — solarblade⟪ @⟫ 6
- Issue link:⏎⏎Contents of this Issue⏎⏎⏎Page ⟪29⟫ of 
-  at Albany, SUNY⏎Site Menu ▼⟪⏎⏎⟫Crimes
-  : 21 Minutes ago!⏎⏎The Fiery Cross⟪ Reviews⟫⏎⏎ 
-  Johnson JR. Escherichia coli Cluster Evaluation⟪.⟫ Emerg

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , such as calling foreign. will be⟦ updated⟧  →   as calling foreign. will be⟪ updated⟫ as  (0.58, h15)
-  you need, at what frequency.⏎⏎share⟦¦⟧  →  Other suggestions?⏎⏎share¦im⟪prove⟫ this  (0.33, h15)
-  thank you, Indian Idol!⏎⏎⏎megan⟦ said⟧  →   02, 2008⟪⏎⏎⟫Why  (0.31, h14)
-  if it was a production server.)⏎⏎share⟦¦⟧  →   in advanced!!⏎⏎share¦im⟪prove⟫ this  (0.25, h15)
- , you'll find more options.⏎⏎share⟦¦⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (0.24, h15)
-  of his philosophy.⏎⏎⏎anilkurup⟦ said⟧  →   17, 2013⟪⏎⏎⟫G  (0.31, h15)

#### L4 kv7 c107 (head h15) — work 0.018, rate 0.527 | cos(k, init)=0.20, cos(q, init)=0.46, cos(k, q)=+0.49

**Lens reads (trained; init in parentheses):**

- `key S`:  })\n\n\n · ANTE · "}\n\n · __)\n\n\n · ','=', · ":{\n ·  ^= · ."\n\n\n  *(init: ]'). · ')]\n · ").\n · )).\n · '))\n)*
- `key S_z`: ANTE · ерж · -----------\n ·  ^= · _BLOCKS · _modal · .parametrize · .UPDATE  *(init: tbody · ]'). · '). ·  ==== · ’.)*
- `key R`:  when · ressing · dig ·  eff ·  ourselves ·  it · -related ·  herself  *(init: installer · #. ·  fierc ·  selves ·  dawn)*
- `key R_z`:  when · ressing ·  eff ·  it · dig ·  we · -related · .)\n\n  *(init: installer ·  dawn ·  fierc ·  virtually ·  Dist)*
- `query S`:  weird ·  deserves ·  deserve ·  doesnt ·  harming ·  innocent · connecting ·  things  *(init:  may · ’ve ·  Want · >Note ·  largely)*
- `query S_z`:  it · .ensure ·  do · connecting ·  doesnt ·  does ·  hacer · (images  *(init: >Note · 場 ·  may · +: · ’s)*
- `query R`:  anywhere · h ·  literally ·  anything ·  fingers ·  really ·  somewhere ·  itself  *(init: \xa0 · \xa0\n · \xa0\xa0\xa0 · \xa0\xa0 ·  \xa0)*
- `query R_z`:  The ·  literally ·  fingers · h ·  anywhere ·  quarters ·  a ·  anything  *(init: \xa0\n ·  \xa0 · >>\n\n · \xa0 · identally)*

**Top keys:**

- Block() does not need to hold the global FS⟪Names⟫ystem lock
-  going to need to find a way to work around⟪ Eth⟫ier's
-  put it right in front of the users."⏎⏎Mart⟪ell⟫ Brothers Studios
-  thanks to modern methods of communication, it is possible⟪ to⟫ mechanize
-  … everyone had their own zoning and ordinances. In⟪ St⟫. Louis
-  few times for each hole.⏎⏎After the six holes⟪ were⟫ drilled,
-  creates the central conflict in the film when she pulls⟪ Martin⟫ out of
-  characteristic of a lily flower. Instead, an⟪ orch⟫id flower

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to be gone for good... Do you⟦ want⟧  →   protect? Do you want them⟪ to⟫ be  (0.38, h15)
-  thanked them (well, most of⟦ them⟧  →  them (well, most of⟪ them⟫ did  (0.56, h15)
-  to call one a mid morning, or⟦ mid⟧  →   decide to call one a mid⟪ morning⟫,  (0.81, h15)
-  to modern methods of communication, it is⟦ possible⟧  →   can dispense with such men⟪;⟫ thanks  (0.15, h15)
-  adore you have already been wishing for or⟦ perhaps⟧  →   have already been wishing for or⟪ perhaps⟫ an  (0.52, h15)
-  His perspective, you won't recognize what⟦ He⟧  →  't look at things from His⟪ perspective⟫,  (0.44, h15)

### L9 kv0

#### L9 kv0 c92 (head h0) — work 0.068, rate 0.464 | cos(k, init)=0.26, cos(q, init)=0.52, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  })\n\n\n ·  ----------------------------------------------------------------------\n · ---------------------------------------------------------------------- · "}\n\n · \')")\n · ----------------------------------------------------------------------\n · ".\n\n\n\n · }")\n\n  *(init:  meticulously ·  proliferation ·  longitudinal ·  unanimous ·  tirelessly)*
- `key S_z`: =end · ---------------------------------------------------------------------- ·  ----------------------------------------------------------------------\n ·                                                                                             · ------------------------------------------------ ·                             · ----------------------------------------------------------------------\n ·  --------------------  *(init:  kinase ·  tqdm ·  whisk ·  seismic ·  longitudinal)*
- `key R`: iali · uely · iamo · reau · oki · engu · conciliation ·  caveat  *(init: monic · \xa0 · hap ·  hence ·  :\n\n\n\n)*
- `key R_z`:  caveat · conciliation · uely · _sort ·  fim · etheless · iali · 。\n\n  *(init:  Therefore ·  hence · monic ·  Hence ·  :\n\n\n\n)*
- `query S`:  hopefully ·  abound ·  understandably ·  somehow ·  largely ·  vastly ·  elsewhere ·  thankfully  *(init:  abound ·  understandably ·  blockbuster ·  onslaught ·  notoriously)*
- `query S_z`:  whim ·  caveat ·  elsewhere ·  overshadow ·  shimmer ·  abound ·  renegot ·  unten  *(init:  Shutterstock ·  brilliance ·  overshadow ·  plateau ·  abound)*
- `query R`: .\n\n · :\n\n ·  *** ·  provided · fully ·  just ·  that ·  I  *(init: . · .\n\n · :\n\n · itious ·  that)*
- `query R_z`: .\n\n ·  *** ·  just · . ·  provided ·  simply ·  I ·  that  *(init: . · .\n\n · itious ·  that ·  but)*

**Top keys:**

-  off guard—and sometimes careless—while on vacation.⟪ Finally⟫, tourists
-  blog post. Also it would be very silly.⟪ However⟫, in
-  games, more sophisticated menus, toys, etc.⟪,"⟫ says Darren
-  league will transform them into quasi-governmental agencies.⏎⏎⟪And⟫ if they
-  saying as much by Business Editor Todd Wasserman.⟪ Yet⟫ this feature
-  we dont do something about climate change or adapt,⟪ said⟫ Ana V
- , thereby avoiding fruitless investigative efforts (1).⟪ However⟫, whether
-  and not mooch off others or the government.⟪ However⟫, the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎Add New Page⏎⏎Ad blocker interference⟦ detected⟧  →  ⟪Arm⟫chair  (0.89, h0)
- ? Would soy balance me out?⏎no⟦ reactions⟧  →  ⟪S⟫oya  (0.83, h0)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  ⟪Crow⟫dfunding  (0.94, h0)
-  Available For Download⏎Last checked : ⟦21⟧  →  ⟪Read⟫ The  (0.78, h0)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.98, h0)
- 0⏎up to 92%⏎Minimum⟦ deposit⟧  →  ⟪Gain⟫ up  (0.89, h0)

#### L9 kv0 c89 (head h0) — work 0.043, rate 0.536 | cos(k, init)=0.20, cos(q, init)=0.31, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · ']))\n\n · _estimators · """\n\n\n · ."\n\n\n · '))\n\n · __)\n\n\n · )]\n\n  *(init:  ks ·  creams · +'\\ ·  iz ·  vz)*
- `key S_z`: ories · .Engine · _EXPR · _THREADS · .SK · ierrez · Scoped · verages  *(init: +'\\ ·  ks · otland ·  thermo ·  iz)*
- `key R`:  when · tier · #elif · !: · .protobuf · .bat · .conv ·  Storm  *(init:  alone ·  or ·  and · resp ·  Alone)*
- `key R_z`:  when · .conv · #elif · .protobuf ·  Storm · .bat · =o ·  Amnesty  *(init:  and ·  alone ·  or · resp ·  AND)*
- `query S`:  freaking ·  flurry ·  sparkle ·  lust ·  glorious ·  pleasures ·  shimmer ·  vastly  *(init:  traditionally ·  mostly ·  harsh ·  aspects · both)*
- `query S_z`:  spanking ·  Shepard ·  Spit ·  smelling ·  splice ·  airst ·  lust ·  nipples  *(init: both ·  quat ·  ambush ·  dich · those)*
- `query R`:  inf ·  co · osta ·  either ·  Prote ·  your ·  only ·  too  *(init:  either ·  conventional ·  both ·  Traditional ·  purely)*
- `query R_z`:  co ·  inf · osta ·  Prote ·  too ·  either ·  Pra ·  only  *(init:  either ·  purely ·  conventional ·  both · either)*

**Top keys:**

- ? Can it look happy? Choose a Jupiter transit⟪.⟫ Carry out
- 13 at 12:42⏎never heard of⟪ the⟫ term "
-  in each of the bolts. I put a fat⟪ washer⟫ on top
-  account to Target account.⏎  5. Thunder⟪bird⟫ will handle
-  it's hard to find. Youtube is a search⟪ engine⟫, and
-  dribbles during stormy climate. Paints dry⟪ quickly⟫ during this
-  term.”⏎⏎He touted a career in the Reserves⟪ as⟫ an
-  option is if you have a VPN set up to⟪ the⟫ remote office

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  happy? Choose a Jupiter transit. Carry⟦ out⟧  →   Exactly what is the overall forecast⟪?⟫ Can  (0.36, h1)
-  the NFL isn't, the team isn⟦'t⟧  →   isn't, the team isn⟪'t⟫,  (0.44, h1)
-  described in (2), (3)⟦ or⟧  →   activity in addition to work described⟪ in⟫ (  (0.30, h1)
-  swelling into false bulbs that grow leaves,⟦ or⟧  →  tes and their roots grow either⟪ horizontally⟫,  (0.67, h1)
-  build 30 in Atlanta and only two⟦ in⟧  →   able to build 30 in⟪ Atlanta⟫ and  (0.67, h1)
-  spent just as much time getting drinks as⟦ she⟧  →   she spent just as much time⟪ getting⟫ drinks  (0.41, h1)

#### L9 kv0 c117 (head h1) — work 0.028, rate 0.451 | cos(k, init)=0.09, cos(q, init)=0.53, cos(k, q)=+0.41

**Lens reads (trained; init in parentheses):**

- `key S`:  largely ·  currently ·  fundamentally ·  increasingly ·  desperately ·  primarily ·  understandably ·  decidedly  *(init:  tool ·  tech ·  he · tech ·  Tool)*
- `key S_z`: &nbsp ·  plag ·  toda ·  \u200b\u200b ·  predic ·  aujourd ·  ¦_¦ · &amp  *(init: tech · who · ,it ·  he · jr)*
- `key R`: ?\n\n\n\n · \u200c ·  &# · &nbsp ·   \n\n\n · &quot ·  [...]\n\n · \n \n  *(init: ’s · ’re ·  himself · inaire · ’S)*
- `key R_z`: \u200c ·  \n        \n ·    \n\n ·  {\n\n · <Client ·   \n\n\n ·  /\n\n · .white  *(init: ’s ·  STR · ’re · STR · '_)*
- `query S`: """\r\n\r\n · """\n\n · ?\n\n\n\n\n\n · =cv ·  })\n\n\n · ")\n\n\n · })\n\n\n · ...\n\n\n\n\n\n  *(init: ######################################## ·  baseUrl · ######################################################################## · ################################ · ='#)*
- `query S_z`: =cv · ='# · .\n\n\n\n\n\n\n\n\n\n\n\n · """\r\n\r\n · #---------------------------------------------------------------- · ",- · ############################################################################ · ,'%  *(init: ################################ · -tab · builtin ·  baseUrl · updated)*
- `query R`:  Hello · Hello · inode ·   \n  \n · lesi · rod · imony · uos  *(init: —he · oir ·  his · nop · ,.)*
- `query R_z`: Hello ·   \n  \n ·  Hello ·  MGM · {\n\n · inode · ')) ·  noc  *(init: —he · 。 · ,. · . · —with)*

**Top keys:**

-  institution with a 2 week history of chills⟪ and⟫ non-product
-  human-induced climate change is killing humans around the world⟪.⏎⏎⟫More than
- 2011⏎⏎Black Hole⏎⏎A black hole is⟪ a⟫ region of
-  will be ammended so the evils that ⏎⟪     ⟫ lurk
- ated to make headlines and causing widespread damages to enterprises⟪.⟫ The truth
-  America so that Colombia becomes the regional hub for operations⟪.⟫ On 
-  Brothers Studios, LLC is pleased to announce the launch⟪ of⟫ their 
-  we wanted to leverage technology to increase transparency, efficiency⟪,⟫ and collaboration

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Version/s: None⏎    • Fix⟦ Version⟧  →  ⏎    • Affects Version⟪/s⟫:  (0.59, h1)
-  Jefferson, “it expects what never was⟦ and⟧  →   said Jefferson, “it expects⟪ what⟫ never  (0.55, h1)
-  of the people, by the people,⟦ and⟧  →   of the people, by the⟪ people⟫,  (0.72, h1)
- 3) - News -⏎Switch Lights⏎⏎⟦The⟧  →  3) - News -⏎Switch⟪ Lights⟫⏎⏎  (0.66, h1)
-  three generations. These are spaced every eight⟦ to⟧  →  . These are spaced every eight⟪ to⟫ ten  (0.36, h1)
-  alchohol, or Pauly ⏎⟦     ⟧  →   alchohol, or Pa⟪uly⟫ ⏎  (0.62, h1)

#### L9 kv0 c91 (head h1) — work 0.020, rate 0.416 | cos(k, init)=0.43, cos(q, init)=0.74, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`:  Harmony · _UNLOCK ·  Disco ·  Hib ·  Loy ·  Din ·  Philips · Tw  *(init: aptive · ög · ür · iad · oins)*
- `key S_z`: _UNLOCK ·  Disco · _INTR · _Se · _Al ·  XCT · isé · succ  *(init: ibri · umer · Ident · iad · êtes)*
- `key R`:  ..., · ™ · ®, · !, ·  (), ·  ® ·  "," · ®  *(init: oid · ograph ·  ® · OID · rogate)*
- `key R_z`: !, ·  (), · ™ ·  ..., · ®, ·  "," ·  Ltd · (),  *(init: 004 · oid · rogate ·  debacle · Quote)*
- `query S`:  seemingly ·  ostensibly ·  officially ·  merely ·  undoubtedly ·  Perhaps ·  Patricia ·  admittedly  *(init:  CL ·  TM ·  Hu ·  CA ·  United)*
- `query S_z`:  Patricia ·  Sect ·  Halo ·  Trio ·  Rey ·  United ·  Foster ·  Harrison  *(init:  Aug ·  CL ·  DIS ·  Atl ·  TM)*
- `query R`:  T ·  E ·  termed ·  L ·  D ·  Care ·  called ·  Act  *(init: odore ·  unnamed ·  L · {}_ · }</)*
- `query R_z`:  T ·  termed ·  E ·  L ·  Tec · .setdefault ·  Care ·  Act  *(init:  L · 此 ·  Snow · {}_ ·  Sec)*

**Top keys:**

-  on the species. For example, Phalaen⟪opsis⟫, or
-  August 18, 2013, with Disney⟪ Infinity⟫ and the
-  the cofounder of a product called Yippie⟪Move⟫ that can
-  is leagues better than “Karikeiyaku⟪ no⟫ Cinderella
-  better cocktail.⏎⏎Cocktails like the Pisco⟪ Sour⟫ and Wh
-  the continent without refuelling. The Puerto Sal⟪gar⟫ air base
- ulsa, Okla.-based] Quik⟪Trip⟫ first started
- 8)⏎⏎The Luna Moth (Actias l⟪una⟫) is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the center of the flower, while C⟦yp⟧  →   For example, Phalaen⟪opsis⟫,  (0.50, h1)
- : Skylanders: Swap Force and Call⟦ of⟧  →   take you long: Skylanders⟪:⟫ Swap  (0.29, h1)
-  on the DL, 36-year old⟦ Jame⟧  →   fallen behind the curve. Blake⟪ De⟫W  (0.19, h1)
- ocktails like the Pisco Sour and⟦ Wh⟧  →  Cocktails like the P⟪isco⟫ Sour  (0.35, h1)
-  adjustable A-Frame leg set, called⟦ GAL⟧  →  -Frame leg set, called⟪ GAL⟫ANT  (0.24, h1)
-  in Cap Haitian or the Art⟦ib⟧  →   rail line from Port au⟪ ⟫Prince  (0.17, h1)

### L9 kv1

#### L9 kv1 c63 (head h3) — work 0.030, rate 0.336 | cos(k, init)=0.26, cos(q, init)=0.11, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`: .), · .", · /, · ."), · “, · &, · __), · ;,  *(init:  mostly ·  murky ·  oddly ·  amid ·  roam)*
- `key S_z`: , · ., · ;, · .), · ， · ,’’ · /, · .  *(init:  damit ·  rum ·  refr ·  amid · near)*
- `key R`: /or · /OR · arine · uai ·  perhaps ·  indeed ·  hence · pray  *(init: zt · imes ·  met ·  mt ·  ●)*
- `key R_z`: arine ·  perhaps · /OR · /or ·  hence ·  meet · uai ·  indeed  *(init:  mt · zt · imes · airie ·  ●)*
- `query S`:  arguably ·  largely ·  supposedly ·  abound ·  ostensibly ·  understandably ·  presumably ·  downright  *(init:  lingering ·  highlights ·  largely ·  weird ·  mostly)*
- `query S_z`:  evidently ·  eagerly ·  undoubtedly ·  indispensable ·  shattered ·  sophisticated ·  makeshift ·  picturesque  *(init:  deserved ·  simplicity ·  lingering ·  suspense ·  worries)*
- `query R`:  [ ·  '' ·  favorite ·  favourite ·  ` ·  favorites ·  [[ · ...\n\n\n  *(init:  — ·  on · , ·  where ·  during)*
- `query R_z`: ]))\r\n ·  '' · "))\r\n · [R · )\r\n\r\n\r\n · [w · _OC · 591  *(init:  — · , · — ·  on ·  where)*

**Top keys:**

-  the time he refused to rent apartments to black people⟪,⟫ or the
-  true that both the starting rotation and bullpen have struggled⟪,⟫ the Dodgers
-  and creating data—and that’s where the story ended⟪.⟫ Systems became
-  making it difficult to identify and protect from potential threats⟪.⟫ From some
-  like promising the arrival of Christmas and never really delivering⟪,⟫ with higher
-  of the recipe, providing unmatched texture and mouthfeel⟪.⟫ Some of
-  and were used to drinking lots of caffeine-rich drinks⟪,⟫ such as
-  music, but his body heaved ever so slightly⟪ and⟫ settled down

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 3):520. doi:10.⟦320⟧  →  ⟪⏎⏎⟫Volume  (0.87, h3)
-  For Download⏎Last checked : 21⟦ Minutes⟧  →  ⟪Read⟫ The  (0.96, h3)
-  TX -- (SBWIRE) --⟦ ⟧  →  ⟪Crow⟫dfunding  (0.93, h3)
- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.95, h3)
-  luna⏎(Linnaeus,⟦ ⟧  →  ⟪Act⟫ias  (0.88, h3)
-  FRFI 211 Oct / Nov ⟦200⟧  →  ⟪Col⟫omb  (0.88, h3)

#### L9 kv1 c30 (head h3) — work 0.021, rate 0.551 | cos(k, init)=0.51, cos(q, init)=0.25, cos(k, q)=+0.39

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · _estimators · _regex · ']))\n\n · umno · __)\n\n\n · ANTE · """\n\n\n  *(init:  Luckily ·  Also · Im ·  SHE · .Im)*
- `key S_z`: ierrez · ANTE · EndPoint · .generated · _EXPR · =plt · tplib · Scoped  *(init:  Ipsum ·  не ·  uk ·  Loving ·  SHE)*
- `key R`:  when ·  aside · ecd · =o ·  assumption ·  assumptions · #elif · -pro  *(init: enz ·  my ·  prise ·  when ·  shit)*
- `key R_z`:  when · =o · ecd ·  Capcom · -pro ·  assumptions · #elif ·  FLAGS  *(init: enz ·  resale ·  when ·  )\r\n\r\n ·  the)*
- `query S`:  freaking ·  sparkle ·  weird ·  stuff ·  folks ·  nerd ·  poking ·  pretty  *(init:  dont ·  ppl ·  guy ·  mom ·  guys)*
- `query S_z`:  blew ·  poking ·  airst ·  poke ·  blowing ·  soaking ·  suing ·  mop  *(init:  dont ·  ppl ·  doesnt ·  lept ·  tv)*
- `query R`:  here ·  above ·  followed ·  eventually ·  home ·  later ·  this · azine  *(init: [,] · .… ·  yrs ·  haha · .my)*
- `query R_z`:  here ·  above ·  implied ·  followed ·  this · azine ·  eventually ·  later  *(init: [,] · .... · .same · .… ·  messed)*

**Top keys:**

-  clone of your email account on both servers.⏎⏎Altern⟪ately⟫ if you
-  have a VPN set up to the remote office,⟪ (⟫
- " or the dreaded "ninja." In such⟪ cases⟫, everything
-  it became time to drill, just how vacuous⟪ the⟫ surface the
-  actually how good-hearted everyone is. Claire’s biggest⟪ sin⟫ is her
-  list of possible side-effects and cautions. For⟪ example⟫, if
-  disrupted under the Uranus transit. Therefore a Jupiter⟪ transit⟫ can bring
-  your link it does not sound applicable at all.⟪ The⟫ market cares

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  happy? Choose a Jupiter transit. Carry⟦ out⟧  →   Choose a Jupiter transit. Carry⟪ out⟫ the  (0.39, h3)
-  the ratio is to be 1 :⟦ ⟧  →   water is 2 : ⟪1⟫.  (0.57, h3)
-   • What type of data are you⟦ trying⟧  →   to capture? If you look⟪ to⟫ trade  (0.72, h3)
-  the NFL isn't, the team isn⟦'t⟧  →   isn't, the team isn⟪'t⟫,  (0.19, h3)
-  or have ever wanted to protect? Do⟦ you⟧  →   concerns me? Do you really⟪ want⟫ everyone  (0.61, h3)
-  a few times for each hole.⏎⏎After⟦ the⟧  →   had to back out a few⟪ times⟫ for  (0.07, h2)

#### L9 kv1 c12 (head h3) — work 0.019, rate 0.437 | cos(k, init)=-0.17, cos(q, init)=0.35, cos(k, q)=+0.34

**Lens reads (trained; init in parentheses):**

- `key S`:  just ·  currently · &nbsp ·  \u200b\u200b ·  today ·  what ·  mainly ·  hopefully  *(init: \n\n    \n · tha · __()\n\n · uhan · ighet)*
- `key S_z`: &nbsp · &amp · &gt · 】【 ·  \u200b\u200b · &lt · </ · ,\\  *(init: hidden · ighet · ythe · uhan · =title)*
- `key R`: &quot ·  &# · ?\n\n\n\n · &nbsp · &# ·  `{ ·  nowrap · ...\n\n\n  *(init: ld · øj ·  juste ·  mortal · abras)*
- `key R_z`: μ ·  ¦\n\n · 」\n\n ·  Á ·  `{ · &nbsp · &# · ‑  *(init: ld ·  mortal ·  GAR · (ft ·  juste)*
- `query S`: """\r\n\r\n · """\n\n · ?\n\n\n\n\n\n · '''\n\n · '''\r\n · ')\r\n\r\n · */\n\n · '))\n\n\n  *(init:  :", ·  Infinite · _Line · _decimal · _cal)*
- `query S_z`: currentIndex · -------------</ · =end · """\r\n\r\n · '''\r\n · '''\n\n · ,'% · --+  *(init: _sentence · _circle · Entered · _creation · =int)*
- `query R`: "x ·  slopes · lesi · inode ·  α · LEASE · {x · rections  *(init:  needing ·  ," ·  wich · lesc · README)*
- `query R_z`:  α · "x · {x · alpha ·  slopes · rections ·  las · ApiClient  *(init:  needing ·  requires ·  requiring ·  ," ·  wich)*

**Top keys:**

-  do know how to connect remotely to another Server running⟪ Windows⟫ Server 
-  institution with a 2 week history of chills⟪ and⟫ non-product
-  analysis, we may use confluence of direction for⟪ ⟫3 time
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- ?⏎⏎After two straight losses to Milwaukee, the Dodgers⟪ are⟫ now 
-  skip on my promise to continue the series on game⟪ writing⟫ on Wednesday
-  Miller Google⏎    Look at the center of the⟪ flowers⟫ to identify
-  Whites and Cocktails⏎⏎Information on the use of⟪ egg⟫ whites in

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Jefferson, “it expects what never was⟦ and⟧  →   Jefferson, “it expects what⟪ never⟫ was  (0.36, h3)
-  Answers 9⏎⏎up vote 2⟦ down⟧  →  9 Answers 9⏎⏎up⟪ vote⟫   (0.66, h3)
-  the people, by the people, and⟦ for⟧  →   of the people, by the⟪ people⟫,  (0.73, h3)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  ⟪Crow⟫dfunding  (0.93, h3)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.56, h3)
-  N T + D E S I G⟦ N⟧  →  Restaurant Development &⟪ Design⟫⏎⏎  (0.61, h2)

#### L9 kv1 c96 (head h2) — work 0.016, rate 0.404 | cos(k, init)=0.60, cos(q, init)=0.77, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`: \t \n · \n \n ·  ,\n ·  \n \n ·  -->\n · ._\n\n · _\n · -----------\n\n  *(init:  undergraduate ·  influenced ·  incorporation ·  sophistication ·  usefulness)*
- `key S_z`: -\n · \t \n ·                             \n · `,\n ·  ,\n ·  \r\n · =\n · \xa0\n  *(init:  dissatisfaction ·  dependence · employment ·  incorporation ·  undergraduate)*
- `key R`: \xa0\xa0\xa0\xa0 · they · They · \xa0\xa0\xa0 · —\n\n · ALAR · Their · ansa  *(init: nero · their · ency · They · listen)*
- `key R_z`: They · —\n\n · ingroup · ansa · ● · ALAR ·  Sailor ·  gü  *(init: nero · listen ·  Garr · https ·  Hawkins)*
- `query S`:  servants ·  residents ·  Residents ·  recogn ·  paints ·  paint · \n \n ·  substantially  *(init: \n \n ·  watershed ·  upholstery ·  aggregation ·  Structure)*
- `query S_z`:  recogn ·  Residents · \n \n · .attach ·  Restr · .record · \t \n ·  advertisement  *(init:  watershed · .forEach · .structure ·  ................................ ·  Phrase)*
- `query R`:  impress · ault ·  http ·  Weber · OLS · https · aggio · ivos  *(init: 11 ·  impress · \xa0 · and ·  And)*
- `query R_z`:  Weber ·  impress ·  http ·  If · (Note · ombres · ault · https  *(init: 11 ·  impress ·  And · And · and)*

**Top keys:**

- ceptions that cause schizophrenia is shown in the table below⟪.⏎⏎⟫Causes
-  Sortie⏎⏎We are finally doing something evil-like⟪.⏎⏎⏎⟫It is
-  is what I call the action/activity conundrum⟪.⏎⏎⏎⟫1.
-  imperfections, which are easy enough to live with⟪.⏎⏎⏎⟫Much of
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
- hol, or Pauly ⏎      Shore movies.⟪ ⏎⟫     We
-  burrp, I mean thank you, Indian Idol⟪!⏎⏎⏎⟫megan
- . Peak⏎⏎The Problem of Crimes Against Tourists⟪⏎⏎⟫This guide

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  her son and the young woman from developing⟦.⏎⏎⏎⟧  →   are easy enough to live with⟪.⏎⏎⏎⟫Much  (0.41, h2)
-  center of the flower that holds the pollen⟦.⏎⏎⏎⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.38, h2)
-  up there forever. Activity is not enough⟦.⏎⏎⏎⟧  →   the action/activity conundrum⟪.⏎⏎⏎⟫1  (0.26, h2)
-  about how to earn cryptocurrencies, firewood⟦.⏎⏎⏎⟧  →   to earn cryptocurrencies, firewood⟪.⏎⏎⏎⟫2  (0.82, h2)
-  been dubbed “the natural Clomid,”⟦⏎⟧  →   “the natural Clomid,”⟪⏎⟫     (0.59, h2)
-  the Truman administration's partiality towards Israel⟦.⏎⏎⟧  →   administration's partiality towards Israel⟪.⏎⏎⟫     (0.31, h2)

### L9 kv2

#### L9 kv2 c65 (head h4) — work 0.121, rate 0.518 | cos(k, init)=0.25, cos(q, init)=0.59, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`: 993 · \ttp · loo · 807 · 850 · 665 · 897 · 944  *(init: ’ll ·  Heal · ambient · 'll · dens)*
- `key S_z`: 993 · 665 · 897 · loo · 944 ·  Rapids · rox · yper  *(init:  inve · -wage · undle · dens ·  Heal)*
- `key R`: able ·  with · places · , ·  clue · -era · -off ·  till  *(init: GLOBALS · bilt ·  clue · chrift · rou)*
- `key R_z`:  Ard · able ·  with ·  leagues · [A · -standing · , · -off  *(init: GLOBALS ·  clue · bilt ·  Axe ·  denial)*
- `query S`:  freaking ·  vastly ·  purely ·  very ·  omnip ·  highly ·  rightfully ·  shimmer  *(init:  abound ·  freaking ·  largely ·  badass ·  waving)*
- `query S_z`:  Kaz ·  nor · /how ·  kaz ·  Vor ·  kok ·  vor ·  kho  *(init:  expres ·  Andreas · illow ·  Pearce ·  booths)*
- `query R`:  pr · , · acco ·  directly ·  Open · ney ·  happy ·  open  *(init: On · -on · yne ·  our ·  On)*
- `query R_z`:  pr ·  directly ·  glad ·  readily · , ·  happy · razier ·  attn  *(init: On · -on ·  SB · IV ·  On)*

**Top keys:**

-  each other for 11 years. There's no⟪ telling⟫ what these
- old the expense of your development when it out of⟪ nowhere⟫ self-destruct
- , which has some features missing in php statd⟪ard⟫ IMAP
-  for weeks.⏎⏎A couple of beginner exercises for in⟪ research⟫ to get
-  ALL THE CONTESTANTS DRESSED LIKE i don⟪no⟫ wtf
-  dynamics?⏎⏎When you answer those question you should most⟪ likely⟫ have a
-  narrow-mindedness and overprotectiveness. Around the⟪ edges⟫
-  likely to endorse others. Thereâ€™s no⟪ doubt⟫ that may

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  article as:"Communication and Individual Perception,"⟦ in⟧  →  ⟪Communication⟫ and  (0.86, h4)
-  a recent (and a second not-so⟦-re⟧  →  ⟪Skip⟫ to  (0.72, h4)
- secta⏎Order: Lepid⟦opt⟧  →  ⟪Act⟫ias  (0.90, h4)
-  average adult diet of 8,700⟦ kil⟧  →  ⟪Learn⟫ About  (0.89, h4)
- 2018⏎⏎As 2018 draws⟦ to⟧  →  ⟪Cy⟫ber  (0.95, h4)
-  but remember a powerful is known than not⟦ at⟧  →  ⟪G⟫yn  (0.86, h4)

#### L9 kv2 c119 (head h4) — work 0.064, rate 0.387 | cos(k, init)=0.48, cos(q, init)=0.47, cos(k, q)=-0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  today ·  yesterday ·  nowadays ·  hopefully ·  preferably ·  overarching ·  arguably · however  *(init:  researched ·  experimented ·  researchers ·  researching ·  experimentation)*
- `key S_z`: ...) · /) · )” · +) · “, ·  […] · …) ·  ;)  *(init:  experimented ·  disappeared ·  collaborated ·  residences ·  executed)*
- `key R`: aped ·  xmlns · quet · antal · duk · wh · atoon · DEX  *(init:  sang · ser ·  .\n\n ·  Gio · .what)*
- `key R_z`:  xmlns ·  Serg · _supplier ·  Ridley ·  ESA · aped ·  Kath · utherland  *(init:  .\n\n · .what · .sat · "))\n\n ·  sang)*
- `query S`:  abound ·  arguably ·  onslaught ·  commonplace ·  understandably ·  clientele ·  questionable ·  worthwhile  *(init:  redevelopment ·  competitiveness ·  countryside · pageTitle ·  ecosystems)*
- `query S_z`: optgroup ·  campground ·  Canadiens ·  crowdfunding · ictured ·  attendees ·  nodeName ·  candidacy  *(init:  countryCode · _capabilities ·  defaultValue · _cleanup · ParameterValue)*
- `query R`: .\n\n · . · , · \n\n ·  personnel · .\n ·  backup · [  *(init: quets · qua · quence · \n\n · stime)*
- `query R_z`: . · .\n\n · , · \n\n · .\n · [ · !\n\n ·  Lov  *(init: quence · . · quets · NEW · qua)*

**Top keys:**

- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
-  making it difficult to identify and protect from potential threats⟪.⟫ From some
-  one imap server to another , without any data loss⟪.⏎⏎⟫share¦
- -tech manufacturing approach could sell similar products at lower prices⟪.⏎⏎⟫In addition
-  favorite videos, then share those videos with their friends⟪.⏎⏎⟫"It's
-  leverage technology to increase transparency, efficiency, and collaboration⟪.⟫ We adopted
-  post, but that the information can be really useful⟪).⏎⏎⟫I come
- ash injury) without direct external trauma to the head⟪.⟫ Many brain

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  sun sets behind a smokestack in Kansas⟦ City⟧  →   a smokestack in Kansas City⟪.⏎⏎⟫The  (0.97, h4)
-  and was characterized by deep friendship and mutual⟦ respect⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.76, h4)
-  is truly the most ridiculous thing I’ve⟦ heard⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.79, h4)
-  VPN connection.⏎⏎share¦improve this⟦ answer⟧  →  share¦improve this answer⟪⏎⏎⟫You  (0.45, h4)
- , Slovakia, for next week's Ivan⟦ H⟧  →  ⟪Wednesday⟫,  (0.89, h4)
-  why Indian Idol is becoming such a compelling⟦ show⟧  →  4 is such a compelling show⟪⏎⏎⟫Let  (0.69, h4)

#### L9 kv2 c120 (head h5) — work 0.059, rate 0.504 | cos(k, init)=0.36, cos(q, init)=0.18, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`: ])\r\n\r\n · ]))\r\n · ))\r\n · )))\r\n · "))\r\n ·  )),\n · }))\n · "}\n\n  *(init: ORIES · IBILITY ·                                                           ·                                                             ·  VARIABLE)*
- `key S_z`: . ·  )),\n · "}),\n · ")] · ')),\n · ")),\n · __)\n · "))\r\n  *(init: IBILITY ·  INTERRUPTION · LING · ORIES · ATTER)*
- `key R`: ."]\n · apo · idi · edy · achu ·  ani · oz · iesel  *(init: thon · oro · .nasa ·  alike · eler)*
- `key R_z`: ."]\n ·  Café · .SM · oz · -H ·  Cubs · flt ·  Hob  *(init:  disap · .nasa · business · aset ·  também)*
- `query S`:  Ironically ·  squarely ·  angst ·  abound ·  arguably ·  somehow ·  freaking ·  vastly  *(init: 66 · ;. · …. · ,. ·  🙂)*
- `query S_z`:  selfish ·  CSR ·  Spacer ·  specular ·  nutshell ·  handshake ·  skulls ·  Blacks  *(init: ,. · ½ · -. · …. ·  BLOCK)*
- `query R`: \xa0 · , ·  and ·  ( ·  at ·  for ·  only ·  when  *(init:  also ·  Also ·  vice ·  likewise ·  similarly)*
- `query R_z`:  ( ·  and · , · \xa0 ·  for ·  at ·  only ·  directly  *(init:  Also ·  also ·  vice ·  similarly ·  likewise)*

**Top keys:**

- About Martell Brothers Studios⏎Martell Brothers Studios⟪,⟫ LLC is
-  participate in talks planned for September.This is the start⟪ of⟫ the US
-  for ten minutes, I arrive at Departure Ward⟪ ⟫6.⏎⏎
-  boost fertility.⏎⏎    Soya Isoflavones⟪ are⟫ derived from
- . Along with it was a list of top markets⟪ for⟫ growth that
- , on the other hand, is a sniper rifle⟪.⟫ The company
-  want to remote into.⏎⏎An even less secure option⟪,⟫ if all
-  Award⏎⏎I was recently nominated for the Sisterhood⟪ of⟫ the World

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Instructions :⏎⏎1. The Test is ⟦1⟧  →  ⟪A⟫pt  (0.87, h5)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.96, h5)
-  are present in about 1.3⟦%⟧  →  ⟪Select⟫ Page  (0.90, h5)
- inae.[1] It has a⟦ wings⟧  →  ⟪Act⟫ias  (0.87, h5)
-  owners need to know about valuation⏎⏎Read⟦ time⟧  →  ⟪⏎⏎⟫Support  (0.86, h5)
-  University at Albany, SUNY⏎Site⟦ Menu⟧  →  ⟪201⟫5  (0.88, h5)

#### L9 kv2 c92 (head h5) — work 0.031, rate 0.424 | cos(k, init)=0.36, cos(q, init)=0.76, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  barrage ·  personality ·  variants ·  powerhouse ·  melodies ·  workflow ·  mundane ·  personalities  *(init:  solutions ·  Solutions ·  supplements ·  Solution ·  supplement)*
- `key S_z`:  variants ·  barrage ·  trophy ·  melodies ·  Prototype ·  variant ·  drafts · logfile  *(init:  solutions ·  supplements ·  Solutions ·  Solution ·  supplement)*
- `key R`: (s · (es ·  of · [s · izes · /con · ats · /method  *(init: aren · rections ·  foll · Advertisement ·  which)*
- `key R_z`:  of · (s · /con · izes · [s · /pr · /int · izations  *(init: aren · rections ·  honoring ·  INST ·  infrared)*
- `query S`:  burgeoning ·  bizarre ·  mainstream ·  freaking ·  mundane ·  boring ·  older ·  weird  *(init:  mainstream ·  Several · Critical · Several ·  fewer)*
- `query S_z`:  perverse ·  boring · male · -inverse · -gray ·  bizarre ·  bland · whose  *(init: Several · olicited ·  Separate · explicit · Critical)*
- `query R`:  means ·  piece ·  entity ·  panels ·  panel ·  picture ·  media ·  scenario  *(init:  cases ·  means ·  article ·  procedure ·  scenario)*
- `query R_z`:  means ·  entity ·  pathway ·  media · -cap ·  panels ·  piece ·  panel  *(init:  means ·  cases ·  criteria ·  scenario ·  procedure)*

**Top keys:**

-  what is different is dependent upon your own astrological⟪ chart⟫ which reveals
- . There are quite a few "Calls dropped"⟪ messages⟫ in the
- ⏎⏎Information on the use of egg whites in cocktail⟪ recipes⟫⏎⏎Raw
- Among them, four are wearing the same combatant⟪ suits⟫, but
- ⏎⏎The Problem of Crimes Against Tourists⏎⏎This⟪ guide⟫ addresses tourist
-  or distorting its meaning to make a cheap political⟪ point⟫. Below
-  their brand "Tru Society" and their clothing⟪ line⟫ "Auf
-  transparency, efficiency, and collaboration. We adopted strategic⟪ initiatives⟫, including

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  already been wishing for or perhaps an unw⟦elcome⟧  →   your Venus is really a welcome⟪ experience⟫ that  (0.68, h4)
-  you why Indian Idol is becoming such a⟦ compelling⟧  →   4 is such a compelling⟪ show⟫⏎⏎  (0.50, h5)
-  they are the solid ones.⏎⏎Repainting⟦ different⟧  →  ⟪Home⟫ Ren  (0.12, h5)
- . A valuator may use one or⟦ more⟧  →  ⟪⏎⏎⟫Support  (0.22, h5)
-  I go back and scan the rest of⟦ their⟧  →  ⟪Not⟫ So  (0.16, h5)
-  lock is still needed to maintain consistency across⟦ different⟧  →   lock for each one of these⟪ data⟫ structures  (0.08, h5)

### L9 kv3

#### L9 kv3 c74 (head h7) — work 0.027, rate 0.472 | cos(k, init)=0.11, cos(q, init)=0.13, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · ']))\n\n · ierrez ·  })\n\n\n · """\r\n\r\n · '))\n\n\n · "}\n\n · })\n\n\n  *(init:  astounding ·  Congratulations ·  arrivals ·  Interestingly ·  correctly)*
- `key S_z`: ierrez · ANTE · .Integer · USE · ени ·  -*-\n · formatted · .generated  *(init: ipment ·  Congratulations ·  succesfully ·  arrivals ·  arrested)*
- `key R`:  ben ·  mia ·  assumptions ·  anecd · asa · oret · ses · -my  *(init:  given ·  captive · ithmetic · given · itus)*
- `key R_z`:  assumptions ·  ben ·  masking · =o ·  BER ·  mia ·  $$$ · \tcnt  *(init:  captive · _named · ithmetic ·  given · given)*
- `query S`:  freaking ·  hopefully ·  eclectic ·  believable ·  understandably ·  glorious ·  abound ·  largely  *(init:  loaded ·  transport ·  fleet ·  carrier ·  airports)*
- `query S_z`:  spanking ·  mentality ·  eclectic ·  psychotic ·  langue ·  miser ·  hearty ·  believable  *(init:  airports · /port · -port ·  carrier ·  loaded)*
- `query R`: eprom ·  credit ·  Adv ·  using ·  a ·  either · fully · elin  *(init:  navigation ·  kidnapping · orts · boats ·  kidnapped)*
- `query R_z`: eprom ·  Adv · _str ·  using ·  a ·  automatically ·  credit · vanized  *(init:  navigation ·  provisioning ·  kidnapping ·  maneuvers · boats)*

**Top keys:**

-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
- ? Look for a prolonged Saturn transit. Despite having⟪ the⟫ interpretation from
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  the above mentioned method is not practical, then follow⟪ the⟫ below steps

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  door. They are trying to break into⟦ your⟧  →  ⟪Why⟫ “  (0.83, h7)
-  convulsions, irritability, difficulty⟦ in⟧  →  ⟪Thursday⟫,  (0.84, h7)
-  should slide off like water off a duck⟦'s⟧  →  ⟪Wednesday⟫,  (0.79, h7)
- ⏎⏎5669463776_afe945⟦920⟧  →  ⟪Say⟫ it  (0.87, h7)
-  to a Server there in order to create⟦/change⟧  →  ⟪Take⟫ the  (0.96, h7)
-  shouldn't take you long: Skylanders⟦:⟧  →  ⟪The⟫ Biggest  (0.68, h7)

#### L9 kv3 c34 (head h6) — work 0.019, rate 0.515 | cos(k, init)=0.14, cos(q, init)=0.34, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  largely ·  thing ·  omnip ·  ubiquitous ·  ostensibly ·  what ·  oddly ·  whatever  *(init:  intervention ·  intentions ·  invocation ·  iconic ·  prowess)*
- `key S_z`:  entr ·  ― · contained · &lt · component ·  _¦ ·  ance · -(  *(init: _defs ·  intervention ·  Launcher · fails ·  predis)*
- `key R`:  \\\n · &quot · eree · ewidth ·  [...]\n\n ·  nowrap · ...\n\n\n ·  \n  *(init: ault · ort · oit · ouri · )**)*
- `key R_z`:  torso ·  \\\n · ewidth · eree ·  Españ · &quot ·  [...]\n\n ·  barr  *(init: External ·  external ·  External ·  spl · external)*
- `query S`: """\r\n\r\n · ')\r\n\r\n · """\n\n · """\n\n\n · '))\n\n\n · })\n\n\n · ()))\n\n ·  })\n\n\n  *(init: """\r\n\r\n · "\n\n\n · """\n\n · ,...\n\n · """\n\n\n)*
- `query S_z`: """\n\n\n · """\r\n\r\n · """\n\n · .\n\n\n\n\n\n\n\n\n\n\n\n · __)\n\n\n · '))\n\n\n · ')\r\n\r\n ·  ...\n\n\n\n  *(init: zon · ＞ · lh · areth · ção)*
- `query R`: phans · mite · .foundation · -bit · legen · bit · oti · emo  *(init: oppins · orth · alez · outes · alue)*
- `query R_z`: phans · -bit ·  PWM · .foundation · bit · mite ·  Jessie · bite  *(init: alez · oppins ·  ancestral · orth · (serv)*

**Top keys:**

-  those things on the Internet. Banners, pop⟪-ups⟫, dubious
-  research is quantifying the rate at which intense summer⟪ heat⟫ brought on
-  a schedule and score board that showcase local high school⟪ teams⟫. Each
-  console hack⏎⏎⏎⏎  • IKEA LACK TV⟪ unit⟫. ($
-  travel, and CPG industries.⏎⏎LinkedIn's End⟪orse⟫ments feature
-  keep millions of protein molecules properly functional and avoid accumulating⟪ damaged⟫ proteins.
-  in invoked when a datanode confirms the presence⟪ of⟫ a newly
-  a website to advise you when best to take si⟪ and⟫ what dosage

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . 1 overall draft choice should slide⟦ off⟧  →  1 overall draft choice should slide⟪ off⟫ like  (0.45, h7)
- iyaku no Cinderella” by a⟦ long⟧  →   no Cinderella” by a⟪ long⟫ shot  (0.51, h7)
-  want that to happen to anyone? I⟦ sure⟧  →   actual military. Now do you⟪ want⟫ that  (0.25, h7)
-  again" as "born from above."⟦ Two⟧  →   3:3⏎⏎Two⟪ problems⟫ with  (0.26, h6)
-  of seven military bases – three naval,⟦ and⟧  →   military bases – three naval,⟪ and⟫ two  (0.49, h6)
-  of Presearch.⏎⏎But first, and⟦ not⟧  →   engine of Presearch.⏎⏎But⟪ first⟫,  (0.57, h7)

#### L9 kv3 c81 (head h7) — work 0.018, rate 0.457 | cos(k, init)=0.65, cos(q, init)=0.80, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`:  city ·  cities ·  campus ·  downtown ·  City ·  park ·  Lake ·  Campus  *(init:  park ·  Park ·  neighborhoods ·  parks ·  campus)*
- `key S_z`:  park ·  Plaza ·  Park ·  city ·  parks ·  Lake ·  City ·  Township  *(init:  park ·  neighborhoods · Center ·  Lake ·  Park)*
- `key R`:  vicinity ·  locations ·  location ·  area ·  frequ · where ·  inhabited ·  where  *(init:  area ·  vicinity · -area ·  areas · _area)*
- `key R_z`:  locations ·  frequ ·  area ·  location ·  vicinity ·  inhabited ·  located ·  walls  *(init:  vicinity ·  area · -area · _area ·  areas)*
- `query S`:  supposedly ·  constantly ·  graffiti ·  Occupy ·  temporarily ·  ideally ·  vastly ·  desperately  *(init:  city ·  City ·  rivers ·  urban · City)*
- `query S_z`: ppelin · (Page ·  Occupy · icago · /groups · airie · *width ·  Chicago  *(init:  City ·  city · airie · City ·  township)*
- `query R`:  locations ·  location ·  Locations · locations ·  Location · location ·  downtown · Locations  *(init:  locations ·  location · locations ·  Locations ·  streets)*
- `query R_z`:  locations ·  Locations ·  location · Locations · locations · _locations ·  LOCATION ·  downtown  *(init:  locations ·  location ·  Locations ·  geographical · locations)*

**Top keys:**

- ian or the Artibonite Val⟪ley⟫ (perhaps
-  I know. Everyone is living together at Fraser's⟪ Ridge⟫. Jamie
-  my clothes, and I head towards Fureai⟪ Park⟫.⏎⏎Confirm
-  police.⏎⏎You see a suspicious character walking across private⟪ property⟫, looking
-  another Server running Windows Server 2003 on my⟪ network⟫. But
-  Maybe if she could find another way to the first⟪ floor⟫. Where
- , but it failed miserably. Seattle's Public⟪ Stadium⟫ Authority actually
- , allowing US Southern Command the use of seven military⟪ bases⟫ – three

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  minutes, I arrive at Departure Ward⟦ ⟧  →   head towards Departure Ward ⟪6⟫.’  (0.81, h7)
-  or the Artibonite ⟦Val⟧  →   or the Artibon⟪ite⟫   (0.42, h7)
-  Opener at the wonderful venue Gas Monkey⟦ Live⟧  →  ener at the wonderful venue Gas⟪ Monkey⟫ Live  (0.24, h7)
-  is the somatosensory cortex;⟦ the⟧  →   research. The ante- r⟪ior⟫ zone  (0.47, h7)
- .⏎⏎You see a suspicious character walking across⟦ private⟧  →   see a suspicious character walking across⟪ private⟫ property  (0.74, h7)
-  or from slender roots that sprout leaves⟦ from⟧  →   either horizontally, swelling into false⟪ bulbs⟫ that  (0.11, h7)

#### L9 kv3 c59 (head h7) — work 0.016, rate 0.463 | cos(k, init)=0.47, cos(q, init)=0.77, cos(k, q)=+0.49

**Lens reads (trained; init in parentheses):**

- `key S`:  expensive ·  costly ·  wealth ·  cash ·  money · Money · money ·  funds  *(init:  wealth ·  money ·  salary ·  cash ·  Money)*
- `key S_z`: 金额 ·  funds ·  cash · Money ·  monetary ·  Funds · -money ·  salary  *(init:  salary ·  monetary ·  salaries ·  cash ·  funds)*
- `key R`:  (£ ·  ($ ·  bills ·  purchases ·  deposits ·  prices ·  deposited ·  purchased  *(init:  quantities ·  collected ·  confiscated ·  accumulated ·  gradients)*
- `key R_z`:  bills ·  (£ ·  purchases ·  purchasing ·  prices ·  ($ ·  Prices ·  Discounts  *(init:  gradients ·  confiscated ·  quantities ·  bills ·  gradient)*
- `query S`:  drinks ·  lucrative ·  flavor ·  monetary ·  petty ·  merchant ·  cash ·  miser  *(init:  husbands ·  lien ·  monetary ·  costly · trade)*
- `query S_z`:  merchant ·  monetary ·  가 · 结 · rition · 가 ·  drinks · prices  *(init:  lien ·  gün ·  cuanto ·  merchant ·  █████)*
- `query R`:  money ·  finances ·  funds ·  finance ·  financial · money ·  cash ·  monetary  *(init:  money ·  finances ·  financial ·  payments ·  monetary)*
- `query R_z`:  money ·  funds ·  MONEY ·  monetary ·  financial · money · Money ·  Money  *(init:  money ·  finances ·  payments ·  monetary ·  financial)*

**Top keys:**

-  tourists are lucrative targets, since they typically carry large⟪ sums⟫ of money
-  packets of salt, each weighing 900 grams is⟪ Rs⟫. 
- .⏎⏎Your bank account has been tampered with and⟪ money⟫ is missing
- ).  Many people will require different amounts of food⟪ energy⟫ at various
-  compromise and loss of trust of its data. Crypt⟪ocurrency⟫ mining malware
-  play with the desire of people in terms of getting⟪ money⟫ is concerned
-  Normally though maybe 1 or 2. Being⟪ broke⟫ is no
-  just leveraged about $4.6 billion in⟪ debt⟫ and investors

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  targets, since they typically carry large sums⟦ of⟧  →  , since they typically carry large⟪ sums⟫ of  (0.48, h6)
-  bank account has been tampered with and⟦ money⟧  →   has been tampered with and⟪ money⟫ is  (0.70, h7)
-  that it could have been sold and the⟦ money⟧  →   could have been sold and the⟪ money⟫ given  (0.39, h6)
- gs. of sugar is Rs. ⟦255⟧  →   kgs. of sugar is⟪ Rs⟫.  (0.36, h6)
-  diet of 8,700 kiloj⟦ou⟧  →   8,700 kiloj⟪ou⟫les  (0.56, h6)
-  of them did) with bumping the⟦ share⟧  →   did) with bumping the⟪ share⟫ value  (0.71, h7)

### L9 kv4

#### L9 kv4 c58 (head h8) — work 0.062, rate 0.375 | cos(k, init)=0.05, cos(q, init)=0.59, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  an · They ·  they ·  the ·  a ·  They ·  It · they  *(init: ,F · ,D · aban · "], · ],\n)*
- `key S_z`: ällt · lags · ALES · illo · nze · ichte · quals · alis  *(init: oly · olls ·  (), · ,D · ,)*
- `key R`:  kind ·  reason ·  pretty · ’re ·  sort · ’t · 're · chy  *(init: sis · ikal ·  May · ctor · ums)*
- `key R_z`:  kind ·  reason · 't · ’t ·  pretty ·  KIND ·  sort · ching  *(init: sis · istical · Collect ·  May · (sig)*
- `query S`:  largely ·  squarely ·  abound ·  vastly ·  looming ·  freaking ·  sheer ·  hopefully  *(init:  exacerbated ·  vastly ·  perv ·  grotes ·  radically)*
- `query S_z`:  inkl ·  ook ·  faut ·  chron ·  moot ·  caucus ·  Saudis ·  zeit  *(init:  intertw ·  immac ·  perv ·  bureaucr · _rgba)*
- `query R`:  pro ·  Resident ·  directly ·  traveling ·  poss ·  ba ·  Ba ·  providing  *(init:  and ·  [ ·  research · , ·  nap)*
- `query R_z`:  pro ·  directly ·  poss ·  Ba ·  providing ·  purely ·  PRO ·  Resident  *(init:  and ·  nap ·  [ · , ·  point)*

**Top keys:**

-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
- ” to make up for in leg height.⏎⏎In⟪ the⟫ desk and
-  not bump into anything.⏎I am disappointed due to⟪ the⟫ fact that
-  up every now and then in forums.⏎⏎I suppose⟪ the⟫ claim that
-  one of the most prominent in exploiting human weaknesses.⟪ The⟫ modus
- , meaning bringing their food to the table quickly.⟪ The⟫ little things

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Professor, updated September 29, ⟦201⟧  →  ⟪Communication⟫ and  (0.93, h9)
- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.95, h9)
- -Timing at Evil Organization⏎Author /⟦ Cher⟧  →  ⟪Chapter⟫   (0.94, h9)
- To the Editor: Gupta et al.⟦ raise⟧  →  ⟪⏎⏎⟫Volume  (0.83, h8)
- ographically romanized to shamatha) "⟦cal⟧  →  ⟪Psych⟫ology  (0.80, h8)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.94, h8)

#### L9 kv4 c43 (head h8) — work 0.032, rate 0.522 | cos(k, init)=0.25, cos(q, init)=0.53, cos(k, q)=+0.51

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · ']))\n\n ·  })\n\n\n · __)\n\n\n · }")\n\n · """\r\n\r\n · ."\n\n\n · '))\n\n\n  *(init: ()))\n\n · '))\n\n · )'],\n · ")\r\n · """\r\n\r\n)*
- `key S_z`: ierrez · .generated · .stdin · ANTE · formatted · losures · IMITER · verages  *(init: @\n ·  Voc · CV · cv · )`\n)*
- `key R`:  assumptions · =o ·  Storm ·  assumption ·  Golden ·  when · claimer ·  just  *(init: half · -than ·  internally · -half · flu)*
- `key R_z`:  assumptions · =o ·  Storm ·  assumption ·  Capcom · -pro ·  FLAGS · )'],\n  *(init:  internally · half ·  qualifying ·  fluores ·  ice)*
- `query S`:  freaking ·  literally ·  mainstream ·  meaningless ·  cleanly ·  rampant ·  burgeoning ·  lingering  *(init:  vastly ·  hugely ·  envis ·  genuinely ·  glor)*
- `query S_z`:  emitting ·  unrelated ·  spectra ·  unrest ·  immersion ·  energies ·  mediums ·  exposures  *(init: 新增 · 院 ·  envis ·  vive ·  Vect)*
- `query R`:  finally · aso ·  eventually · elin · Later ·  Later ·  before ·  later  *(init: uku ·  research · achen · izable · thal)*
- `query R_z`: aso · Later ·  finally ·  eventually ·  before ·  Later · elin · tec  *(init:  flashed · izable ·  DEF ·  deficits · 559)*

**Top keys:**

-  the above mentioned method is not practical, then follow⟪ the⟫ below steps
-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
-  it became time to drill, just how vacuous⟪ the⟫ surface the
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  Jupiter transit. Carry out the astrological indicators from⟪ the⟫ transits
-  port 3389 although you can change this.⏎⏎⟪The⟫ other option
-  to a villain. She creates the central conflict in⟪ the⟫ film when
-  to measure medical health before beginning any other program,⟪ the⟫ last thing

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  your link it does not sound applicable at⟦ all⟧  →   link it does not sound applicable⟪ at⟫ all  (0.20, h8)
-  breaks through the hard top veneer,⟦ it⟧  →   through the hard top veneer⟪,⟫ it  (0.13, h8)
- _IMAP library, which has some features⟦ missing⟧  →   library, which has some features⟪ missing⟫ in  (0.09, h8)
-  or more of the methods depending on available⟦ information⟧  →   more of the methods depending on⟪ available⟫ information  (0.40, h8)
-  any other program, the last thing you⟦ take⟧  →   always monitor to measure medical health⟪ before⟫ beginning  (0.13, h8)
-  then the quantity of water to be further⟦ added⟧  →   quantity of water to be further⟪ added⟫ is  (0.18, h8)

#### L9 kv4 c54 (head h8) — work 0.027, rate 0.476 | cos(k, init)=0.15, cos(q, init)=0.45, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`:  hefty ·  hopefully ·  mainly ·  scared ·  oddly ·  proudly ·  omnip ·  desperately  *(init:  phenomenon ·  voyage ·  route ·  vector ·  irrespective)*
- `key S_z`:  colle · 总 ·  Cors · coat ·  rejo · {\\ ·  sail · &lt  *(init:  pci · cos ·  voyage ·  Visa ·  Dao)*
- `key R`: &quot · \n \n · itle · idget ·  &# · &nbsp · ...\n\n\n · Donate  *(init: example ·  Sterling · DDL · opia ·  example)*
- `key R_z`: &quot · itle · idget · \n \n ·  Error · -w ·  Organizer · _WINDOW  *(init: example · /example · ダ · _routing ·  redirect)*
- `query S`: """\r\n\r\n · """\n\n · '''\n\n · ]\r\n\r\n · '''\r\n · })\n\n\n · '\r\n\r\n · /\n\n\n  *(init:  Roman · Roman · =cv · Ge ·  Forex)*
- `query S_z`: (', · ,'% · .calc · .Cmd · (',' · :". · .COL · '''\r\n  *(init:  Forex · Roman ·  Roman · roz · IVEN)*
- `query R`:  bun · LEASE · respond ·  Born · Born · orne · well ·  ::=  *(init:  exemple · udem · plen · ttp · cta)*
- `query R_z`:  bun · LEASE · _capability · Born · respond ·  Born ·  integral · RunLoop  *(init: plen · ForeignKey · cta · fixture · CoreApplication)*

**Top keys:**

- -productive cough. Attention to lifestyle factors such as⟪ stress⟫, posture
-  have we seen those things on the Internet. B⟪anners⟫, pop
-  the pitching staff to Frank and Jamie McCourt's⟪ divorce⟫. But
-  to allow Youtube and users to create customized television-style⟪ channels⟫ of their
-  Some of the best know cocktails that use eggs are⟪ flips⟫, s
-  console hack⏎⏎⏎⏎  • IKEA LACK TV⟪ unit⟫. ($
-  Look at the center of the flowers to identify l⟪ilies⟫ and orch
- ⏎⏎⏎Transpersonal Psychology: Integral · Esoteric ·⟪ Meditation⟫⏎⏎Part

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- The introduction of what is for all intents⟦ and⟧  →   introduction of what is for all⟪ intents⟫ and  (0.92, h8)
- , “it expects what never was and⟦ never⟧  →  , “it expects what never⟪ was⟫ and  (0.75, h8)
- ary Stones⏎⏎Salivary stones are⟦ present⟧  →  ⟪Select⟫ Page  (0.83, h8)
-  balance me out?⏎no reactions⏎⏎comments⟦ (⟧  →   out?⏎no reactions⏎⏎comments⟪ (⟫7  (0.46, h8)
-  January 19, 2013⏎⏎⟦Filed⟧  →  ⟪K⟫ur  (0.91, h8)
-  slide off like water off a duck's⟦ back⟧  →  ⟪Wednesday⟫,  (0.59, h8)

#### L9 kv4 c25 (head h9) — work 0.019, rate 0.433 | cos(k, init)=0.42, cos(q, init)=0.63, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`: Ak ·  Kelly ·  Mik ·  Beck ·  Kok ·  COL · Jack · Ruby  *(init: Gr ·  Gr · Give · Emily ·  Jeff)*
- `key S_z`: Ak ·  Beck ·  Kelly ·  @{ ·  CMP ·  Ak · Silver ·  MK  *(init: Give · Executable · Hero ·  Hero · real)*
- `key R`: ’s · ´s · din · -Z · .escape · 's · VL ·  Jr  *(init: ijn · icus ·  Honour ·  plur · uba)*
- `key R_z`: -Z · -J ·  Mc ·  Kv · ´s · -P · -K · .escape  *(init:  swords ·  Watkins ·  Km · onth · ijn)*
- `query S`:  merely ·  freaking ·  basically ·  abound ·  squarely ·  arguably ·  admittedly ·  just  *(init:  dear · !!!! ·  just ·  😉\n\n ·  Just)*
- `query S_z`:  like ·  attorney ·  lawyer ·  attorneys · +: ·  hire ·  Like ·  Attorney  *(init: !!!! ·  dear · !: ·  hire · +:)*
- `query R`:  his ·  their ·  our ·  these ·  somebody · our ·  whoever ·  the  *(init:  somebody ·  dear ·  everybody ·  whoever ·  guy)*
- `query R_z`: Ob ·  these ·  our ·  the ·  N ·  Z ·  P ·  his  *(init:  Danny ·  BJ ·  Johannes ·  Geoffrey ·  Draco)*

**Top keys:**

-  of like Pandora, but for video sharing," said⟪ Carey⟫ Martell
- ⏎⏎Guide No.26 (2004)⏎⏎by⟪ Ronald⟫ W.
-  supplier, is located in Oak Island, NC.⟪ John⟫ Haag
- , Senior Editor/Tobacco, CSP⏎⏎Jim⟪ Fisher⟫ (C
-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This
- Family: Saturniidae⏎Genus:⟪ Act⟫ias⏎
- is) mans the piano and directs the singers.⟪ Martin⟫ (Alex
-  reactions⏎⏎comments (7)⏎⏎  • Hiya⟪ Claire⟫, I

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  playing. Signing him to be a backup⟦ for⟧  →   36-year old Jamey⟪ Carroll⟫ has  (0.16, h9)
-  a rather complicated introduction, Hussain brought⟦ on⟧  →  . Both hosts Hussain and⟪ Chang⟫ kick  (0.62, h9)
-  don't search Youtube for veteran info,"⟦ said⟧  →   changed their layout again," said⟪ Carey⟫.  (0.31, h8)
- I call after her before returning my attention⟦ to⟧  →   black feathers landed on top of⟪ Vent⟫us  (0.40, h8)
-  to leech off Activision anymore,⟦ CEO⟧  →   software giant very quickly.⏎⏎Activ⟪ision⟫,  (0.27, h9)
- ney. (Frontenacs defenc⟦eman⟧  →  , 2008⏎⏎Kid⟪ Taylor⟫ is  (0.12, h9)

### L9 kv5

#### L9 kv5 c106 (head h10) — work 0.057, rate 0.448 | cos(k, init)=0.34, cos(q, init)=0.17, cos(k, q)=-0.06

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · '))\n\n · …\n\n\n · '))\n\n\n · ']))\n\n · .\n\n\n · )]\n\n · "}\n\n  *(init:  understandably ·  officially ·  vastly ·  largely ·  mostly)*
- `key S_z`:                         ·  -*-\n · 033 · ENE · \t\t\t\t\t · INUE · ierrez ·            *(init:  externally ·  personn ·  almost ·  amongst ·  toujours)*
- `key R`: ses ·  del ·  //= · ason · &S · cid ·  $# · rew  *(init: inte · uve · inic · soles · Contents)*
- `key R_z`:  $# · ön · Wildcard · cid ·  //= · Suppress ·  Auburn ·  $$$  *(init: inte · ortal · issenschaft · inic · -General)*
- `query S`:  abound ·  understandably ·  vastly ·  freaking ·  largely ·  hopefully ·  arguably ·  blatantly  *(init:  largely ·  greatly ·  understandably ·  heavily ·  vastly)*
- `query S_z`:  intermitt ·  renegot ·  footh ·  frivol ·  clich ·  storefront ·  unmist ·  sheer  *(init:  clich ·  frivol ·  kinds ·  later ·  reperc)*
- `query R`:  a ·  conduct ·  str ·  conducting ·  flex · argas ·  at ·  effectively  *(init: oron · ?\n\n\n\n · YW ·  conven · awa)*
- `query R_z`:  str ·  a ·  conducting ·  Advantage ·  flex · argas · NEY ·  conduct  *(init: oron · .Windows · YW · awa ·  conven)*

**Top keys:**

-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  are still vulnerable. There remains the difficulty in delivering⟪ the⟫ same level
-       Shore movies. ⏎     We can't say⟪ the⟫ same for
-  or determine whether a buyer’s offer is reasonable.⏎⏎⟪The⟫ process can
-  nits to pick:⏎⏎  1. For⟪ the⟫ love of
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  runway will be the longest in Colombia at⟦ ⟧  →  ⟪Col⟫omb  (0.89, h10)
-  from Thomas Jefferson:⏎⏎“If a nation expects⟦ to⟧  →  ⟪Tag⟫ Archives  (0.94, h10)
-  and B are two taps which can fill⟦ a⟧  →  ⟪A⟫pt  (0.92, h10)
-  up to 114 mm (4⟦.⟧  →  ⟪Act⟫ias  (0.96, h10)
-  one US-led war after another, including⟦ against⟧  →  ⟪Canadian⟫ high  (0.90, h10)
- . Sophie (Mélissa Dés⟦orm⟧  →  ⟪Review⟫:  (0.86, h10)

#### L9 kv5 c120 (head h10) — work 0.017, rate 0.497 | cos(k, init)=0.42, cos(q, init)=0.77, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`:  Sports ·  sports ·  internet · Children · Internet ·  Brewers ·  Children · _topics  *(init:  entertainment ·  Transportation ·  leisure ·  healthcare ·  transportation)*
- `key S_z`: _topics · .DATA · uetooth · ***** · /libs ·  Sports · bite · /gen  *(init:  leisure · ownt ·  entertainment ·  Rotary ·  Leisure)*
- `key R`: -related ·  fundamentals · /pol ·  nowadays ·  personals · /music ·  profession ·  enclave  *(init: orne ·  pursuits · fol · pek ·  Inform)*
- `key R_z`: -related ·  enclave · /pol · Greg · Chuck ·  profession · milliseconds · -independent  *(init:  habits · Ass ·  objectively · .SE · orne)*
- `query S`:  someday ·  mainstream ·  freaking ·  vastly ·  anywhere ·  somewhere ·  citizens ·  ancient  *(init:  traditionally ·  mainstream ·  traditional ·  primarily ·  overwhelmingly)*
- `query S_z`: iever ·  Enemies ·  Places ·  stationary · ieval · Enemies ·  Creatures · essential  *(init:  outgoing ·  traditionally ·  traditional ·  Companion ·  Medieval)*
- `query R`:  profess ·  aviation ·  aerospace · ero ·  healthcare ·  […] ·  intellectual · BA  *(init: ero ·  healthcare ·  filmm ·  physical ·  music)*
- `query R_z`:  profess ·  aviation ·  aerospace · ero · (ss ·  automotive ·  filmm ·  intellect  *(init: ero ·  filmm ·  healthcare ·  aviation ·  music)*

**Top keys:**

-  of militarism. Until recently, the Canadian Armed⟪ Forces⟫ was popular
- Phylum: Arthropoda⏎Class: In⟪sect⟫a⏎
-  arrival of Christmas and never really delivering, with higher⟪ education⟫ experiencing it
-  to find. Youtube is a search engine, and⟪ video⟫ SEO techniques
-  has the added irritant of being wrong, since⟪ hockey⟫ is played
-  Enlightenment⏎Paramis · Meditation⏎⏎Buddh⟪ism⟫ by Region
- . The discovery of neutron stars sparked interest in grav⟪itation⟫ally collapsed
-  the leading science authority for managing the nation’s marine⟪ fisheries⟫.” Here

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- : Insecta⏎Order: L⟦ep⟧  →  Class: Insecta⏎⟪Order⟫:  (0.20, h11)
-  of not knowing your time and space in⟦ pro⟧  →   trash, rubbish, refuse and⟪ hockey⟫ ex  (0.36, h10)
-  It is the United States’ second largest⟦ service⟧  →   the United States’ second largest⟪ service⟫ industry  (0.42, h11)
- , the leading science authority for managing the⟦ nation⟧  →  , the leading science authority for⟪ managing⟫ the  (0.14, h11)
-  militarism. Until recently, the Canadian⟦ Armed⟧  →   the Saskatchewan government, the Canadian⟪ military⟫ is  (0.25, h11)
-  your loved for reading begin?⏎I've⟦ loved⟧  →  . When did your loved for⟪ reading⟫ begin  (0.73, h10)

#### L9 kv5 c25 (head h10) — work 0.016, rate 0.507 | cos(k, init)=0.33, cos(q, init)=0.27, cos(k, q)=-0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  grocery ·  mankind ·  predominant ·  mundane ·  ubiquitous ·  homeland ·  cooking ·  staunch  *(init:  beginning ·  beginnings ·  entrepreneurial ·  effortless ·  unpredictable)*
- `key S_z`:  Coal ·  PARTIC ·  currentItem ·  grocery ·  caucus ·  aujourd ·  possessions ·  vulgar  *(init:  lonely ·  independent ·  startX ·  Beginning · _short)*
- `key R`:  whom · ...\n\n\n ·  (` ·  staples · istor ·  Its ·  (\\ ·  Lorem  *(init:  strain ·  forever ·  (“ · zept ·  (::)*
- `key R_z`: istor · mongodb ·  staples ·  (` · indhoven ·  whom ·  ({ ·  pá  *(init:  strain · zept ·  forever ·  Sunrise ·  tolerant)*
- `query S`: """\r\n\r\n · """\n\n · ])\r\n\r\n · ')\r\n\r\n · ))\r\n\r\n · ');\n\n\n · ])\n\n · ]\r\n\r\n  *(init: ')\r\n\r\n · ])\r\n\r\n · ]\r\n\r\n · ))\r\n\r\n ·  !\n\n)*
- `query S_z`: ');\n\n\n · """\n\n · """\r\n\r\n · ?)\n\n · """\n\n\n · ."\n\n\n · .")\n\n · """\n  *(init: ##\n ·  ##\n ·  +\n\n · oj · -------\n)*
- `query R`: ve · rido · umm ·  sociale · ré · gid ·  Thur · vé  *(init: odore · у ·  Republic · ận · つ)*
- `query R_z`: ve · rido · umm · ré ·  sociale · gid · pas · illed  *(init: 约 · (owner ·  Tales ·  docking · _rec)*

**Top keys:**

-  a schedule and score board that showcase local high school⟪ teams⟫. Each
- 's Endorsements feature, a way to recommend⟪ connections⟫' skills
-  a 2000 node cluster and measuring namen⟪ode⟫ performance.
-  via balance of different activities like translation of new⟪ proteins⟫, ch
- Tourism is an interactive relationship among tourists, local⟪ businesses⟫, and
- -up of saliva behind the stone and swelling of the⟪ gland⟫. This
-  compilers, aside from QB. It allowed ⏎     ⟪ variables⟫ to equal
-  to break into your house. Immediately you call the⟪ police⟫.⏎⏎You

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ¦improve this question⏎⏎9 Answers⟦ ⟧  →  ⟪Take⟫ the  (0.33, h10)
-  soy balance me out?⏎no reactions⏎⏎⟦comments⟧  →  ⟪S⟫oya  (0.52, h11)
-  school credits. According to a Saskatchewan government⟦ press⟧  →   high school credits. According to⟪ a⟫ Saskatchewan  (0.34, h11)
- pan of up to 114 mm⟦ (⟧  →  ⟪Act⟫ias  (0.95, h10)
-  of water from rivers or ground sources.⟦ ⟧  →   environment in several ways: “⟪1⟫.  (0.72, h10)
-  any data loss.⏎⏎share¦improve⟦ this⟧  →  ⟪Take⟫ the  (0.27, h11)

#### L9 kv5 c10 (head h10) — work 0.016, rate 0.450 | cos(k, init)=0.65, cos(q, init)=0.82, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  city ·  town ·  village ·  villages ·  cities ·  downtown ·  houses · -town  *(init:  park ·  parks ·  Park · Park ·  sanctuary)*
- `key S_z`:  salle · House · -room ·  Haus · houses ·  city · Center · City  *(init:  park ·  salle ·  parks ·  Park · 城)*
- `key R`:  location ·  locations ·  located ·  vicinity ·  Located ·  inaccessible · Located · located  *(init:  vicinity ·  location ·  where · where ·  locations)*
- `key R_z`:  locations ·  location ·  located ·  Located · Located ·  accessible ·  situated ·  inaccessible  *(init:  located ·  vicinity ·  location ·  locations ·  situated)*
- `query S`:  graffiti ·  mural ·  vibe ·  bustling ·  staff ·  storefront ·  trendy ·  anymore  *(init:  graffiti ·  crews ·  municipal ·  town ·  mural)*
- `query S_z`:  mural ·  graffiti ·  fir ·  Occupy · ffiti · abouts · .room ·  widgets  *(init: .dep ·  QHBoxLayout · quer · _mgr · VBoxLayout)*
- `query R`:  downtown ·  nearby ·  upstairs ·  campus ·  town ·  onsite ·  downstairs ·  home  *(init:  town ·  downtown ·  nearby ·  city ·  upstairs)*
- `query R_z`:  downtown ·  campus ·  upstairs ·  onsite ·  nearby ·  town ·  downstairs ·  chapel  *(init:  downtown ·  town ·  nearby ·  city ·  upstairs)*

**Top keys:**

-  in a Montreal choir room at Muse, an arts⟪ center⟫ for the
- ?⏎⏎I am sitting in South Africa. Our Head⟪ office⟫ is in
-  my clothes, and I head towards Fureai⟪ Park⟫.⏎⏎Confirm
-  I know. Everyone is living together at Fraser's⟪ Ridge⟫. Jamie
- ⏎⏎I lugged the two items back to my⟪ office⟫, to
- ian’ contractors. The Palanquero air⟪ base⟫ will support
-  smoke spreading in the place of clean air. The⟪ house⟫ was on
- ic helix in Brl1 is required for⟪ nuclear⟫ pore complex

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  map for ten minutes, I arrive at⟦ Depart⟧  →  , please head towards Departure⟪ Ward⟫   (0.60, h11)
-  Opener at the wonderful venue Gas Monkey⟦ Live⟧  →   at the wonderful venue Gas Monkey⟪ Live⟫ and  (0.24, h11)
-  to act on their feelings. Both live⟦ at⟧  →   a Montreal choir room at Muse⟪,⟫ an  (0.53, h10)
-  line from Port au Prince to⟦ Cap⟧  →   line from Port au ⟪Prince⟫ to  (0.39, h11)
- . Everyone is living together at Fraser's⟦ Ridge⟧  →   is living together at Fraser's⟪ Ridge⟫.  (0.70, h11)
-  is the somatosensory cortex;⟦ the⟧  →  . The ante- rior⟪ zone⟫ is  (0.86, h11)

### L9 kv6

#### L9 kv6 c14 (head h13) — work 0.133, rate 0.514 | cos(k, init)=0.22, cos(q, init)=0.20, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · STIT · _estimators · """\n\n\n · _HEADERS · ANTE · """\r\n\r\n · ерж  *(init:  continually ·  thankfully ·  primarily ·  hopefully ·  recently)*
- `key S_z`: .Engine · ANTE · ерж · ucch · expr · IMITER · USE · :hidden  *(init:  likewise ·  previously · 我们 ·  periodically ·  continually)*
- `key R`: -ar · illus · riot · iali · -san · – · nev · ill  *(init: %.\n\n · ".\n\n · ().\n · "." · mour)*
- `key R_z`: -ar ·  Boeing ·  Weber · \tcnt ·  pai · 196 · illus · –  *(init: ".\n\n · %.\n\n · ").\n\n · .\n\n ·  García)*
- `query S`:  freaking ·  vastly ·  abound ·  somehow ·  largely ·  somewhat ·  supposedly ·  sheer  *(init:  isActive ·  behaving ·  Dominion ·  startTime ·  consc)*
- `query S_z`:  propre ·  zenith ·  eer ·  Inflate ·  veil ·  monstr ·  wes ·  erst  *(init:  isActive ·  consc · .epoch ·  gameOver ·  Dominion)*
- `query R`:  home ·  actually ·  personal ·  automatically ·  fully ·  entirely ·  whatever ·  basically  *(init: Pen · (an · ital · ita · ".")*
- `query R_z`:  automatically ·  Travis ·  actually ·  completely ·  entirely ·  fully ·  larger · flt  *(init: (an · Pen · fu · uous · Aware)*

**Top keys:**

- , and some develop underground stems called stolons⟪.⟫ All l
-  obvious to the average Joe uploading videos to the site⟪.⟫ The videos
-  features missing in php statdard IMAP library⟪.⏎⏎⟫  
-  for you to save as they are the solid ones⟪.⏎⏎⟫Repainting
-  the frame, and dropped in each of the bolts⟪.⟫ I put
- ekro praises to each night, BUT A COMMAND⟪.⟫ YES,
-  is going to be disrupted under the Uranus transit⟪.⟫ Therefore a
-  relationship between her son and the young woman from developing⟪.⏎⏎⏎⟫One of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ." Trump's foreign policy, if there⟦ is⟧  →  ⟪﻿⟫Us  (0.92, h13)
-  should slide off like water off a duck⟦'s⟧  →  ⟪Wednesday⟫,  (0.92, h13)
- ators or this website. Without limitation,⟦ no⟧  →  ⟪Learn⟫ About  (0.86, h13)
-  millions of microscopic fibers suspended in cerebro⟦sp⟧  →  ⟪Brain⟫ Injury  (0.95, h13)
-  nation expects to be ignorant and free,”⟦ said⟧  →  ⟪Tag⟫ Archives  (0.93, h13)
-  a cavity filled with with glue and saw⟦d⟧  →  ⟪Simple⟫ Adjustable  (0.80, h13)

#### L9 kv6 c56 (head h13) — work 0.118, rate 0.500 | cos(k, init)=0.03, cos(q, init)=0.08, cos(k, q)=-0.02

**Lens reads (trained; init in parentheses):**

- `key S`:  an ·  a · ")), · ())), · ']], · ])), · \']", · ')])\n  *(init: ël · lec · *l · whether · ín)*
- `key S_z`: ADED · __', · , · tbody · ")), · ())), · ultip · \']",  *(init: ； · ‐ · ‑ · \t        · \t )*
- `key R`:  technically · oint · 'll ·  conserv · conc · ACHED ·  recent · ](\n  *(init: quel · #$ ·  Cod · (code · Card)*
- `key R_z`:  technically · _CE · ACHED · "],[" ·  chall ·  conserv · oint · conc  *(init:  Cod · Card · (code ·  Gö · quel)*
- `query S`:  largely ·  hopefully ·  vastly ·  squarely ·  abound ·  mostly ·  supposedly ·  ostensibly  *(init:  sopr ·  Shel ·  orchest ·  Prel ·  lantern)*
- `query S_z`:  frivol ·  ideally ·  ostensibly ·  preferably ·  Ironically ·  notoriously ·  squarely ·  purposely  *(init:  Shel ·  sopr ·  orchest ·  parc ·  laisse)*
- `query R`:  based ·  at ·  when ·  from ·  only ·  over ·  locally · fully  *(init: cheon · CO · aco · oven · ovid)*
- `query R_z`:  based ·  at ·  from · CV ·  providing ·  when ·  only · -based  *(init: cheon · IV · * · CO · 章)*

**Top keys:**

-  way that I think it should be shifted. At⟪ the⟫ end of
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  decided to shut down Google+ entirely.⏎⏎Overall,⟪ the⟫ breaches of
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
- , it is unlikely you would die from it.⟪ The⟫ general consensus
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  enough in the book to keep you, but on⟪ the⟫ whole it
-  analysis, workflow calibration, and strategic alignment. On⟪ the⟫ surface,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Ebisu Chuugaku — solarblade⟦ @⟧  →  ⟪K⟫ur  (0.93, h12)
- ⏎⏎Pali Suttas · Mah⟦ay⟧  →  ⟪Psych⟫ology  (0.92, h13)
-   • Visitor Address⏎    Thorm⟦ø⟧  →  ⟪•⟫ E  (0.94, h12)
- this wiki⏎Add New Page⏎⏎Ad⟦ blocker⟧  →  ⟪Arm⟫chair  (0.96, h12)
-  Endorsements⏎⏎David Berkowitz is⟦ vice⟧  →  ⟪Not⟫ So  (0.99, h13)
-  adapt, said Ana Vicedo-C⟦abr⟧  →  ⟪New⟫ Research  (0.97, h13)

#### L9 kv6 c7 (head h13) — work 0.021, rate 0.484 | cos(k, init)=0.18, cos(q, init)=0.22, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  largely ·  mainly ·  greatly ·  basically ·  squarely ·  gladly ·  very ·  highly  *(init: )',' · １０ · iska · ени · Ak)*
- `key S_z`:  котор · 】【 ·  Chall · 正 ·  usted · .bootstrapcdn ·  Quickly ·  duly  *(init: EMPTY · _compat · _EMPTY · ACS ·  HDC)*
- `key R`: ...\n\n\n · \n \n · alty · UTOR · ANCH · ...\n · &quot ·  &#  *(init: obi ·  ...)\n · ogy · atics · ën)*
- `key R_z`: UTOR · anc · ANCH · HEMA ·  QApplication · alty · \n \n ·  bride  *(init:  toler · --------\n · ---------\n · gars ·  ...)\n)*
- `query S`: ')\r\n\r\n · """\r\n\r\n · }")\n\n · ))\r\n\r\n · )]\n\n · ")\r\n\r\n · """\n\n · '))\n\n\n  *(init: 770 · _Max · 85 · 816 · 700)*
- `query S_z`: .")\n\n · }")\n\n · >";\n\n · .).\n\n · >';\n\n · !).\n\n · ."\n\n\n · )]\n\n  *(init: _Max · .cos · _HS · IMATE · HEIGHT)*
- `query R`: lesi ·  ::= ·  Ladies · oice · .edu ·  Ox · ield · manda  *(init:  vrij · POWER · elage · holds ·  glColor)*
- `query R_z`: lesi ·  Ox · .edu ·  Ladies · oice · manda ·  MX ·  ::=  *(init:  vrij · mn ·  glColor ·  fromDate · POWER)*

**Top keys:**

- omatic. Most stones (75%) are found in⟪ the⟫ submand
-  the cost of 17 kgs. of tea⟪ is⟫ Rs.
-  know is..........can i connect to another Server⟪ through⟫ the internet
-  for the big party!⏎⏎We started the day off⟪ by⟫ going to
-  draws to a close, cybersecurity breaches continued unabated⟪ to⟫ make headlines
-  transfer Full amount of data(All subfolders)⟪ from⟫ one imap
-  Susser have fueled speculation about where growth--both⟪ through⟫ M&A
-  exercise may help to prevent headaches.⏎It usually occurs⟪ on⟫ both sides

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ¦improve this question⏎⏎9 Answers⟦ ⟧  →  ⟪Take⟫ the  (0.73, h13)
-  balance me out?⏎no reactions⏎⏎comments⟦ (⟧  →  ⟪S⟫oya  (0.84, h13)
-  institution with a 2 week history of⟦ ch⟧  →  ⟪This⟫   (0.98, h13)
-  from the pitching staff to Frank and Jamie⟦ McC⟧  →  ⟪What⟫'s  (0.96, h13)
- ED TO ⏎      IT. YES!⟦ ADD⟧  →   but he WAS ADDICTED⟪ TO⟫ ⏎  (0.37, h13)
-  or the brain undergoes a sudden acceleration⟦/de⟧  →  ⟪Brain⟫ Injury  (0.79, h13)

#### L9 kv6 c71 (head h12) — work 0.021, rate 0.403 | cos(k, init)=-0.04, cos(q, init)=0.20, cos(k, q)=+0.19

**Lens reads (trained; init in parentheses):**

- `key S`:  freaking ·  adamant ·  understandably ·  outright ·  :) ·  misogyn ·  HUGE ·  angst  *(init: ())),\n ·  }},\n · __))\n · ).\n\n\n\n ·  })),\n)*
- `key S_z`:  '.', · _-_ ·  adamant · !? · OrUpdate · 】, · Endian · ();"  *(init:  ""\r\n ·  Fasc · -------------</ · ())),\n ·  }},\n)*
- `key R`:  therefore · aron · /or ·  moreover ·  importantly ·  fortunately ·  although · roi  *(init: kest ·  bun · borough ·  again ·  banda)*
- `key R_z`:  therefore ·  importantly ·  moreover ·  although · aron ·  fortunately · Comm ·  unfortunately  *(init:  bun ·  banda ·  effectively ·  living ·  again)*
- `query S`:  abound ·  hopefully ·  supposedly ·  somehow ·  ironically ·  basically ·  largely ·  recently  *(init:  today ·  yesterday ·  Today ·  HERE ·  therefore)*
- `query S_z`:  amongst ·  obviously ·  specifically ·  already ·  nevertheless ·  ironically ·  muito ·  always  *(init:  HERE ·  today ·  \u200b\u200b · iasco ·  yesterday)*
- `query R`: \xa0 ·  Rel · ,** ·  Imagine ·  “ ·  Inv ·  rel ·  `"  *(init:  ‘ · alo ·  My ·  ’ ·  Ten)*
- `query R_z`: \xa0 ·  Ted ·  Rel ·  Imagine ·  Inv ·  IDC ·  contour · ,**  *(init:  ‘ · alo ·  ’ ·  « ·  Mell)*

**Top keys:**

-       lurk inside will be erased. There lies⟪,⟫ one command
-  she lead the entire time.  It is nice⟪,⟫ but some
-  day, you could hardly do it now. But⟪,⟫ when he
-  occurs most commonly after meals. The size and number⟪,⟫ as well
-  Eep! 」⏎⏎I could hear another voice⟪,⟫ but my
-  may call for separate analyses and responses. These problems⟪,⟫ which are
-  the Shah household with a series of carefully punctuated⟪,⟫ loud bel
-  venue Gas Monkey Live and put on an outstanding performance⟪.⟫ The same

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  is accustomed to seeing in the mirror.⟦ From⟧  →  ⟪Gain⟫ up  (0.88, h13)
-  forced into overhyping him.⏎⏎(S⟦er⟧  →  ⟪Wednesday⟫,  (0.92, h13)
-  6 18 Next⏎"y⟦ep⟧  →  ⟪Hell⟫'s  (0.94, h13)
- -1269⏎⏎DFS Scalability:⟦ nam⟧  →  ⟪Uploaded⟫ image  (0.99, h13)
-  to sort it out. In the event⟦ that⟧  →  ⟪Home⟫ Ren  (0.87, h13)
-  2 0 1 4⟦ Each⟧  →  ⟪Restaurant⟫ Development  (0.87, h13)

### L9 kv7

#### L9 kv7 c44 (head h15) — work 0.025, rate 0.500 | cos(k, init)=0.41, cos(q, init)=0.42, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`: ierrez · xAE · ()))\n\n · ANTE · "}\n\n · ']))\n\n · IFO · USE  *(init: The · )]\n\n ·  the · '))\n\n · .”\n\n\n\n)*
- `key S_z`: ierrez · USE · Scoped · ANTE · AGMA · ENE ·  ^= · expr  *(init:  the · the · The ·  The · \tThe)*
- `key R`: -my · =o · cid · sy ·  #@ · oit ·  BER · ас  *(init: oret ·  following · assy · cept · oretical)*
- `key R_z`:  BER · =o ·  OPTIONAL ·  Capcom ·  masking · -my · cid ·  actu  *(init: oret ·  perfectly · assy ·  following · ARK)*
- `query S`:  freaking ·  abound ·  startling ·  sparkle ·  vastly ·  shimmer ·  burgeoning ·  arguably  *(init:  cleanly ·  blatantly ·  shimmer ·  swirling ·  squarely)*
- `query S_z`:  unmistak ·  spanking ·  liken ·  verge ·  thwart ·  shimmer ·  sparkle ·  whistlebl  *(init:  intertw ·  Velvet ·  blanc ·  bgcolor ·  candid)*
- `query R`:  over ·  Over · eprom ·  co ·  on · -over · , · Over  *(init:  its ·  homes ·  N ·  § ·  `)*
- `query R_z`:  over · eprom ·  Over · -over ·  co · 真 · Over ·  vi  *(init:  N ·  ` ·  § ·  almost ·  its)*

**Top keys:**

-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
- ? Look for a prolonged Saturn transit. Despite having⟪ the⟫ interpretation from
-  will upload all mails to new server automatically(as its⟪ the⟫ default behavior
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  back out a few times for each hole.⏎⏎After⟪ the⟫ six holes
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
- , or from slender roots that sprout leaves from⟪ the⟫ tips.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  cerevisiae. eLIFE.⟦ ⟧  →  ⟪•⟫ E  (0.88, h14)
- WIRE) -- 12/26⟦/⟧  →  ⟪Crow⟫dfunding  (0.93, h14)
- ies!⏎⏎⏎Saturday, November 8,⟦ ⟧  →  ⟪This⟫ blog  (0.88, h14)
-  Professor, updated September 29, ⟦201⟧  →  ⟪Communication⟫ and  (0.88, h14)
-  (Redirected from Luna moth)⏎⟦Jump⟧  →  ⟪Act⟫ias  (0.79, h14)
-  wiki⏎Add New Page⏎⏎Ad blocker⟦ interference⟧  →  ⟪Arm⟫chair  (0.75, h14)

#### L9 kv7 c83 (head h14) — work 0.020, rate 0.407 | cos(k, init)=0.58, cos(q, init)=0.75, cos(k, q)=+0.40

**Lens reads (trained; init in parentheses):**

- `key S`:  🙂\n\n ·  comment · \n\n\n\n\n ·  Subscribe · "/>\n\n ·  Please · \n\n\n\n\n\n\n\n\n · \r\n\r\n\r\n  *(init: """\r\n\r\n · )]\n\n · ')\r\n\r\n · ...\n\n\n\n\n\n · -----------\n\n)*
- `key S_z`:  artikel ·  DOI · reon · .sep · .join · ellt · arih ·  Subscribe  *(init:  »\n\n ·  🙂\n\n · .....\n\n ·  []\n\n · »\n\n)*
- `key R`: uba · APS · ATT · imit · itemap ·  permalink · TS ·  Transcript  *(init:  \xa0 · \xa0\xa0 · \xa0\xa0\xa0 · waves · imit)*
- `key R_z`: ATT ·  Plugin · 05 ·  TE · uba · TS ·  Fallen ·  namespace  *(init: waves ·  Guest ·  \xa0 · imit · _EDGE)*
- `query S`:  sadly ·  mainly ·  thrive ·  understandably ·  mostly ·  arguably ·  angst ·  thriving  *(init:  comment ·  btw ·  commented ·  blog ·  THIS)*
- `query S_z`: yor · \u200e · embros ·  ../../ · -comments · badge ·  comment · rib  *(init:  comment ·  btw ·  commented ·  here ·  Blog)*
- `query R`:  coment ·  sai ·  comment ·  dav ·  Features ·  featured ·  commented ·  forum  *(init:  blog ·  coment ·  article ·  Blog · -blog)*
- `query R_z`:  coment ·  dav · forum ·  sai ·  commented · Visitor ·  Article ·  forum  *(init:  blog ·  article ·  coment ·  Blog ·  ARTICLE)*

**Top keys:**

- cherichia coli Cluster Evaluation⏎⏎Cite This⟪ Article⟫⏎⏎⏎Highlight
-  at Albany, SUNY⏎Site Menu ▼⟪⏎⏎⟫Crimes
- this wiki⏎Add New Page⏎Add New Page⟪ Talk⟫0⏎⏎⏎
-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
-  July 7, 2020,⏎⏎Next Article⟪:⟫ Ethics in
- adoop Common'⏎  1. Hadoop Common⟪⏎⟫  
- August 3, 2013) - News⟪ -⏎⟫Switch Lights
-  21 Minutes ago!⏎⏎The Fiery Cross Reviews⟪⏎⏎⟫  •

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- -forecasting/⏎⏎Other suggestions?⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.83, h14)
- !!⏎⏎share¦improve this question⏎⏎⟦9⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.35, h14)
-  another , without any data loss.⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.78, h14)
-  took clomid :) good luck x⏎⏎⟦ ⟧  →   soy balance me out?⏎no⟪ reactions⟫⏎⏎  (0.30, h14)
-  Ebisu Chuugaku — solarblade⟦ @⟧  →   Chuugaku — solarblade⟪ @⟫   (0.26, h14)
-  thank you, Indian Idol!⏎⏎⏎megan⟦ said⟧  →   November 02, 200⟪8⟫⏎⏎  (0.25, h14)

#### L9 kv7 c98 (head h15) — work 0.018, rate 0.496 | cos(k, init)=0.19, cos(q, init)=0.18, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`:  widely ·  homeland ·  today ·  openly ·  largely ·  constantly ·  tonight ·  squarely  *(init:  UserService ·  Policy · .transport ·  Trie · puty)*
- `key S_z`:  electr ·  donn ·  haystack ·  homeland ·  inkl ·  stagn ·  Conscious ·  congreg  *(init: .responseText · puty · .transport ·  Launcher ·  getPath)*
- `key R`: /ns · \n \n · ?\n\n\n\n · lug · por ·  \n \n · mare · `\n  *(init: its ·  Its · ptom · Its ·  tailored)*
- `key R_z`: /ns · pagen ·  \n \n · Click ·  piercing · ITLE · mare · pike  *(init: ptom ·  dt ·  tailored · .dt · Homepage)*
- `query S`: })\n\n\n · """\r\n\r\n · ')\r\n\r\n ·  })\n\n\n · ])\n\n\n · '))\n\n\n · """\n\n · ')\n\n\n  *(init: (T ·  Tropical · ')\r\n\r\n · }\n\n\n · inic)*
- `query S_z`: ])\n\n\n · })\n\n\n · """\n\n\n · ')\n\n\n · ');\n\n\n · ]\n\n\n · ")\n\n\n ·  }\n\n\n  *(init:  yc · ('', · -Type · /lang · _(')*
- `query R`: IDES · LEASE · mite · ides · Chem ·  Steele ·  Ladies ·  luk  *(init: ibern ·  home · ilet · aku · INU)*
- `query R_z`: IDES · Chem · \\\\. · LEASE · ะ · ides ·  Steele ·  ipc  *(init: -trans · ibern ·  Moon · ][' · .Trans)*

**Top keys:**

-  beginning of ⏎      time. The mentioning of the⟪ command⟫ sends sh
- acco, CSP⏎⏎Jim Fisher (CSP Daily⟪ News⟫ / Convenience
-  do know how to connect remotely to another Server running⟪ Windows⟫ Server 
- ard⏎⏎You hear someone prying at your front⟪ door⟫. They
- -productive cough. Attention to lifestyle factors such as⟪ stress⟫, posture
-  Sunday August 18, 2013, with⟪ Disney⟫ Infinity and
-  of Heat-Related Deaths to Climate Change⏎⏎The⟪ sun⟫ sets behind
- ologic gynecomastia occurs: in neon⟪ates⟫, mothers

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  materials to sort it out. In the⟦ event⟧  →   Your Roofs?⏎⏎At the⟪ point⟫ when  (0.47, h14)
-  of seven military bases – three naval,⟦ and⟧  →   military bases – three naval,⟪ and⟫ two  (0.37, h14)
- ¦improve this question⏎⏎9 Answers⟦ ⟧  →  ¦improve this question⏎⏎⟪9⟫ Answers  (0.40, h15)
-  TX -- (SBWIRE) --⟦ ⟧  →   (SBWIRE) --⟪ ⟫12  (0.50, h14)
- The introduction of what is for all intents⟦ and⟧  →   introduction of what is for all⟪ intents⟫ and  (0.68, h14)
- /what-is-backcasting-and-difference⟦-⟧  →  accountants.com/what-is⟪-back⟫casting  (0.31, h15)

#### L9 kv7 c99 (head h14) — work 0.016, rate 0.490 | cos(k, init)=0.35, cos(q, init)=0.79, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`:  doubled ·  serialize ·  canceled ·  destroying ·  transmitting ·  evacuate ·  restarted ·  doubling  *(init: GridLayout · iendo · editable · dfunding · invoices)*
- `key S_z`:  serialize ·  multiplying · uplicated ·  doubled · multiply · certificate ·  restarted · -binding  *(init: Injector · _bid ·  webView · editable · invoices)*
- `key R`: 等 ·  (. ·  (' ·  etc ·  (& ·  (+ ·  [( · Ent  *(init: ogl · Official · ICY · ential ·  diagrams)*
- `key R_z`: 等 ·  (! ·  cbo ·  (. ·  glu · Senator ·  [( ·  (&  *(init:  diagrams · Official · [ii · _xx · ogl)*
- `query S`:  autoimmune ·  erotic ·  intensely ·  stadium ·  explosives ·  intestinal ·  tunnels ·  suede  *(init:  worldwide ·  terrifying ·  startling ·  jungle ·  intensely)*
- `query S_z`:  explos ·  autoimmune ·  GetString · (((( ·  MediaPlayer ·  xn ·  eros ·  Hogwarts  *(init:  explosives ·  Jungle ·  spaceship ·  jungle ·  exploding)*
- `query R`:  '-- ·  maka ·  (' ·  Brock · .New · Incomplete ·  bargain · isky  *(init: .New ·  Ches ·  famously · isky ·  Brock)*
- `query R_z`:  '-- ·  Afro ·  Moreno · .Loader ·  (' · Wilson · .New ·  Wilson  *(init: .New ·  Ches · avage · Over · Fantastic)*

**Top keys:**

-  lithium battery, to power LED lighting, thermoe⟪lectric⟫ refrigeration
-  functions such as visual memory, copying, drawing and⟪ rhythm⟫.⏎⏎The
- , heavily armed soldiers from the Task Force with Chin⟪ook⟫ helicopters supported
-  the Clippers' players' showers and told them to⟪ admire⟫ the "
- , but with a big pending lawsuit related to its⟪ NCAA⟫ games,
- opsis, or moth orchids, have a tooth⟪ed⟫ platform at
- ulating hormone) followed by LH (Lutein⟪izing⟫ hormone)
-  compressed, bid/ask vs. trades, order⟪ book⟫ dynamics?⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- -stimulating hormone) followed by LH⟦ (⟧  →  imulating hormone) followed by⟪ LH⟫ (  (0.67, h14)
-  shouldn't take you long: Skylanders⟦:⟧  →  't take you long: Sky⟪landers⟫:  (0.96, h14)
-  flower, while Cypripedium,⟦ or⟧  →   flower, while Cyprip⟪edium⟫,  (0.82, h14)
-  researchers from the London School of Hygiene⟦ &⟧  →   from the London School of Hy⟪giene⟫ &  (0.82, h14)
-  sure you select IMAP as protocol and⟦ NOT⟧  →   [make sure you select IM⟪AP⟫ as  (0.81, h15)
- -square solar panel could provide enough direct current⟦ (⟧  →   production facilities let us encourage direct⟪ current⟫-based  (0.53, h14)

### L14 kv0

#### L14 kv0 c15 (head h0) — work 0.032, rate 0.457 | cos(k, init)=0.44, cos(q, init)=0.74, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`:  utilizes ·  possesses ·  incorporates ·  illustrating ·  incorporation ·  incorporating ·  showcases ·  possessing  *(init:  Determine ·  determine · etermine ·  initialize ·  determines)*
- `key S_z`:  incorporates ·  recalls ·  initializes ·  evaluates ·  incorporated · Replacing ·  recalling · overrides  *(init:  recognize · istinguish ·  Determine ·  initialize · tell)*
- `key R`: /dis · ably ·  either · /display · /rem · /re ·  the · /release  *(init: able ·  them · /dis · them · ability)*
- `key R_z`: /dis · ably · /display · /rem ·  either · ibly · /en · /re  *(init: -in · /dis · /show · /watch · (ed)*
- `query S`:  somehow ·  freaking ·  vastly ·  supposedly ·  allegedly ·  invariably ·  solely ·  abound  *(init:  YOU ·  therefore ·  Also ·  PLEASE ·  🙂)*
- `query S_z`: 方式 ·  Kashmir ·  Forrest ·  Shemale ·  saya ·  Palestinians · .NONE ·  Baba  *(init:  vous ·  TestUtils · .bean ·  saya · Vous)*
- `query R`:  suck ·  раз ·  priorit ·  implant ·  actually ·  voluntarily ·  Residents ·  зап  *(init:  summar ·  togg ·  dred ·  homeschool ·  bef)*
- `query R_z`:  раз ·  suck ·  priorit ·  actually ·  implant ·  voluntarily ·  assim ·  not  *(init:  summar ·  preview ·  bef ·  togg ·  dred)*

**Top keys:**

-  when he finished. Often you sense that the judges⟪ commit⟫ to their
- , and I head towards Fureai Park.⏎⏎⟪Confirm⟫ing that
-  should never start out asking how much data you should⟪ incorporate⟫ in your
-  and 200+ comments. Tru is constantly⟪ align⟫ing himself
-  worst i've ever put out there. Rather than⟪ hide⟫ it away
-  behavior.⏎⏎While speaking or writing, you need to⟪ welcome⟫ the recipient
-  a cooperative governance structure to guide these efforts?⏎⏎Con⟪duct⟫ a Data
- -mediated folding, post-translational modifications, ⟪elim⟫ination of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  they simply wouldn't endure what you have⟦ to⟧  →   growing, they simply wouldn't⟪ endure⟫ what  (0.74, h0)
-  that he WORSHIPS it.⟦ We⟧  →   serves a purpose", we can⟪ conclude⟫ ⏎  (0.42, h0)
-  look to trade market cycles then you want⟦ to⟧  →   asking how much data you should⟪ incorporate⟫ in  (0.64, h0)
- File() and closeFile() still needs⟦ to⟧  →   structures. The individual lock will⟪ protect⟫ the  (0.21, h0)
- . Surprising how a learned woman like⟦ her⟧  →  ena Knadasamy. She⟪ alleged⟫ in  (0.42, h0)
-  is missing. You suspect stolen identity.⟦ You⟧  →   a threatening phone call. You⟪ notify⟫ the  (0.48, h0)

#### L14 kv0 c14 (head h0) — work 0.028, rate 0.426 | cos(k, init)=0.66, cos(q, init)=0.91, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  validations ·  optimizations ·  innovations ·  doctrines ·  approvals ·  complexes ·  disruptions ·  protections  *(init:  styles ·  conventions · IVES ·  grids ·  tests)*
- `key S_z`: .dependencies · ulares ·  Validates · clarations · folios · ruptions · IVES ·  Appeals  *(init: ventions · IVES · OTS · brids · (styles)*
- `key R`: cape · ’ · mith · heets · heet · ervice · phere · cope  *(init: ’ · ' · heets · cape · cope)*
- `key R_z`: cape · mith · ’ · heets · heet · /interfaces · cope · uits  *(init: ' · ’ · heets · ervices · cape)*
- `query S`:  abound ·  mundane ·  miscellaneous ·  freaking ·  rampant ·  purely ·  disgusting ·  burgeoning  *(init:  mundane ·  supernatural ·  miscellaneous ·  worldly ·  inspirational)*
- `query S_z`:  motivational ·  Dietary · .foundation · rylic · Pending ·  inspirational · grund ·  powdered  *(init:  multiplic ·  posix ·  powdered · .foundation ·  Dietary)*
- `query R`: nts ·  assets · tics ·  relatives ·  pixels ·  materials ·  genes ·  markers  *(init: nts ·  assets ·  papers ·  relations ·  variables)*
- `query R_z`:  assets ·  markers · nts ·  relatives · elements · tics ·  peptides ·  genes  *(init: nts ·  assets ·  papers ·  variables ·  relations)*

**Top keys:**

-  HIGHER FUNCTIONS A study binaryoptions brokers org⟪ Peters⟫ and P
-  has a few important data structures, e.g.⟪ blocks⟫Map,
-  muscles around the head when a headache is present).⏎⟪Tests⟫ are not
- ensor & Kenneth J. Peak⏎⏎The Problem of⟪ Crimes⟫ Against Tour
-  up the OHL for the next two seasons.⏎⏎⟪(⟫Now,
- , whatever you can do to not fall off.⟪ Actions⟫ are the
-  for the US air force and army. South American⟪ states⟫ immediately called
- . You may want to sell your business or offer⟪ shares⟫ to employees

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to take out. Be cautious in picking⟦ inadequate⟧  →  Never go through cash for pointless⟪ supplies⟫ that  (0.24, h0)
-  Saturn transit. Despite having the interpretation from⟦ the⟧  →  . Carry out the astrological⟪ indicators⟫ from  (0.47, h0)
-  (chooseTarget) takes only about ⟦97⟧  →  Block() is 1957⟪ seconds⟫ whereas  (0.85, h0)
-  though he's had a longer career.⟦ My⟧  →   profile, which has several dozen⟪ endorsements⟫.  (0.21, h0)
- , reading and calculating. The right controls⟦ visual⟧  →   the dominant structure and controls verbal⟪ functions⟫ such  (0.88, h0)
- it and a scoundrel. Well⟦ her⟧  →   absolute nonsense. None of the⟪ writings⟫ on  (0.59, h0)

#### L14 kv0 c37 (head h0) — work 0.023, rate 0.463 | cos(k, init)=0.50, cos(q, init)=0.77, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  ludicrous ·  compassionate ·  luxurious ·  simplistic ·  unconventional ·  comprehensive ·  ridiculous ·  delightful  *(init:  unconventional · British ·  British ·  reasonable · reasonable)*
- `key S_z`: finalize · implify · _PENDING · .Unsupported · precation · Fantastic · .assertIsInstance · implified  *(init:  unconventional · ouncy · reasonable · historic ·  unreasonable)*
- `key R`: -looking · /non · -minded · /un · (er · ity · ized · ness  *(init: -looking · ness ·  enough · /un ·  yet)*
- `key R_z`: -looking · /non · -minded · (er · /un · ized · 性 · ity  *(init: -looking · /un · ness · NESS ·  enough)*
- `query S`:  freaking ·  abound ·  somehow ·  looming ·  hopefully ·  totally ·  basically ·  hugely  *(init:  …. ·  becomes ·  becoming ·  being ·  became)*
- `query S_z`:  a ·  for ·  as ·  is ·  that ·  an ·  are · ’m  *(init:  avec ·  BE ·  eine ·  be · .mode)*
- `query R`:  successful ·  realistic ·  selective · usty ·  Successful ·  profitable ·  dimensional ·  flexible  *(init:  clinically ·  qualitative ·  socially ·  dimensional ·  qual)*
- `query R_z`:  successful ·  selective ·  realistic ·  dimensional ·  Successful ·  normal · usty ·  flexible  *(init:  clinically ·  dimensional ·  socially ·  normal ·  realistic)*

**Top keys:**

-  said that sexually assaulted females should commit suicide by some⟪ grotes⟫que means
- ) work, A Brave New World, titled A⟪ Brave⟫ New World
-  taking down the police? Do these people have a⟪ rational⟫ bone in
-  the Summer, I really keep my intake to the⟪ strict⟫ minimum to
-  and trying to build a team that is meant for⟪ vintage⟫-era hockey
-  You'll need to convert your energy to use⟪ regular⟫ appliances⏎⏎
-  gathering data just to gather data? Is there a⟪ sustainable⟫ maintenance schedule
-  the symptoms, leaving the gaping wound untouched. A⟪ strategic⟫ initiative for

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  machine you want to remote into.⏎⏎An⟦ even⟧  →   on the network.⏎⏎A less⟪ secure⟫ option  (0.80, h0)
-  material. Steel is the least expensive however⟦ less⟧  →  , you can either pick an⟪ artistic⟫,  (0.18, h0)
-  Seattle Seahawks.⏎⏎We said that the argument⟦ was⟧  →  , it's not exactly an⟪ insane⟫ argument  (0.63, h0)
-  already. In fact... Your existence is⟦ a⟧  →  . And there's always a⟪ loophole⟫ out  (0.65, h0)
- ationally at all. It is truly the⟦ most⟧  →   Police” is the Most Rid⟪ic⟫ulous  (0.43, h0)
-  astrology transits. If your life is⟦ not⟧  →   as your life is not an⟪ authentic⟫ expression  (0.79, h0)

#### L14 kv0 c92 (head h1) — work 0.022, rate 0.425 | cos(k, init)=0.43, cos(q, init)=0.59, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`: Suit ·  Mack ·  Cecil ·  Merr ·  Dy ·  Nay ·  Exhib ·  Sidney  *(init:  Viktor ·  Jenny ·  Martin · 38 ·  Kathy)*
- `key S_z`: Suit ·  Dy ·  Sidney · 862 ·  Bry · IAM ·  Cecil ·  TY  *(init:  Viktor ·  ApiResponse ·  Kathy ·  Vanderbilt ·  Martin)*
- `key R`: /Z · /G · /L · /K · -G · /N · \\_ · -L  *(init: worth · ths · thal · ณ · allery)*
- `key R_z`: /Z · /G · /W · /K · -G · /L · -L · /N  *(init: thal · =cv · /autoload · ณ · worth)*
- `query S`:  squarely ·  Ironically ·  arguably ·  abound ·  freaking ·  whereby ·  iconic ·  speculative  *(init: ):\r\n\r\n · )]\n\n · ])\r\n\r\n · ]}, · />.\n\n)*
- `query S_z`:  Kane ·  Cove ·  Charm ·  LIC ·  Emerald ·  Fab ·  Quarry ·  Sour  *(init: RSA · ]}, · Lee · Alan ·  Ken)*
- `query R`:  Hutch ·  Davies ·  Powell ·  Pry ·  Lic · #{ · _suffix · undy  *(init:  Mrs ·  psychologists ·  Ms ·  Powell ·  Davies)*
- `query R_z`:  Davies · _suffix ·  Hutch ·  Powell ·  Liam ·  Eli ·  Pry ·  Euler  *(init:  Davies ·  William ·  Andrew ·  Professor ·  Mrs)*

**Top keys:**

- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al
-  HIGHER FUNCTIONS A study binaryoptions brokers org⟪ Peters⟫ and P
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
-  of like Pandora, but for video sharing," said⟪ Carey⟫ Martell
-  propaganda and why we fall for it⏎⏎Reading through⟪ Ald⟫ous H
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
- expecting newbies to trample over.⏎    ⟪ Zack⟫', when
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  don't search Youtube for veteran info,"⟦ said⟧  →   but for video sharing," said⟪ Carey⟫ Mart  (0.58, h0)
-  is to browse people's profiles. Consider⟦ Todd⟧  →   as much by Business Editor Todd⟪ Wass⟫erman  (0.80, h1)
-  to be that person they look up to⟦".⟧  →   imagination. Tru Def and⟪ Trev⟫oy  (0.46, h1)
-  mean a position change to left field (⟦when⟧  →  , but few realize that Andre⟪ Eth⟫ier  (0.43, h0)
- . ⏎⏎Cut to a shot of⟦ K⟧  →  prachaunish, K⟪uld⟫ip  (0.49, h0)
-  totally torture the hockey/pop music analogy,⟦ does⟧  →  , 2008⏎⏎Kid⟪ Taylor⟫ is  (0.23, h1)

### L14 kv1

#### L14 kv1 c62 (head h3) — work 0.034, rate 0.475 | cos(k, init)=0.46, cos(q, init)=0.66, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`:  Morris ·  colorful ·  outfile ·  colourful ·  traveling ·  Swagger ·  sexy ·  travelling  *(init:  environments ·  environment ·  circumstances ·  environmental · Environmental)*
- `key S_z`: neighbors · Scrollbar ·  Morris ·  outfile · …"\n\n ·  Larson · columnName · _ASM  *(init:  environments ·  circumstances · .events ·  environment · _EVENTS)*
- `key R`: !\n\n · .\n\n · ...\n\n · —that · — · -- · —are · \u200b\n\n  *(init: .\n\n · ’.\n\n · *\n\n · .*\n\n · .’\n\n)*
- `key R_z`: !\n\n · .\n\n · — · —that · —are · ,.\n\n · —to · —is  *(init: .\n\n · ’.\n\n · .’\n\n · '.\n\n · .*\n\n)*
- `query S`:  abound ·  squarely ·  arguably ·  unfortunately ·  largely ·  understandably ·  decidedly ·  frankly  *(init:  squarely ·  abound ·  largely ·  decidedly ·  understandably)*
- `query S_z`:  anatomy ·  territory ·  watershed ·  pedigree ·  continents ·  persuasion ·  responsibilities ·  accents  *(init:  mañana ·  mysteries ·  watershed ·  afterward ·  signaled)*
- `query R`:  - · -- ·  -- · ...\n\n · — ·  – · –– · —that  *(init:  – ·  — · —in · —a · —the)*
- `query R_z`:  - · -- ·  -- · — · –– ·  – · —all · —that  *(init:  – ·  — · —not · —in · —a)*

**Top keys:**

-  to run back tests over. Those are entirely different⟪ animals⟫.⏎ 
-  odds of getting salmonella from an egg are extremely⟪ remote⟫ and you
-  First Sortie⏎⏎We are finally doing something evil⟪-like⟫.⏎⏎⏎It
-  big releases of of the fall are right around the⟪ corner⟫. Things
-  an attention that can be sustained effortlessly for hours on⟪ end⟫.[1
-  human-induced warming, during the period 199120⟪18⟫, as
-  were more epidemiologically meaningful than the original cluster remains⟪ unclear⟫, nor
-  definitely do think solar energy and tiny houses go well⟪ together⟫, so

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  down. At least there was no fire⟦ yet⟧  →   her way in this direction,⟪ too⟫.⏎  (0.30, h3)
-  suits, but the other one looks clearly⟦ different⟧  →   are finally doing something evil-like⟪.⏎⏎⏎⟫It  (0.54, h3)
-  police,” are not thinking rationally at⟦ all⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.81, h3)
- . This mush clogged the drill bit⟦ quickly⟧  →   through the holes in the frame⟪.⏎⏎⏎⟫I  (0.33, h3)
-  case that he's not such a big⟦ deal⟧  →  Kid Taylor is Hall on wheels⟪...⏎⏎⟫It  (0.71, h3)
- . In fact, the argument has been⟦ made⟧  →   it was a long time coming⟪ --⟫ his  (0.32, h3)

#### L14 kv1 c106 (head h3) — work 0.032, rate 0.453 | cos(k, init)=0.43, cos(q, init)=0.72, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`:  the ·  a · ` ·  The · the · The · \tthe ·  \r\n\r\n  *(init: !!)\n · !! · !!\n · !!\n\n ·  ..\n\n)*
- `key S_z`: ` ·  . ·                    ·  \n\n · \n\n · __( ·  \r\n\r\n · `\n\n  *(init: !!)\n · !!. · .;\n · .." ·  [{\n)*
- `key R`: ses · gree ·  actual ·  utmost · odos · -) ·  latter · ories  *(init: Furthermore · ...\r\n · There · atte · ...\n\n)*
- `key R_z`: ses · gree · liament · "P · ======= · "One · -) · So  *(init: There · “There · “So · “We · “If)*
- `query S`:  hopefully ·  freaking ·  unfortunately ·  abound ·  supposedly ·  understandably ·  basically ·  sadly  *(init:  HUGE ·  abound ·  angst ·  freaking ·  understandably)*
- `query S_z`:  VERSION ·  jumper ·  ici ·  link ·  respons ·  read ·  charset ·  aujourd  *(init:  seulement ·  neighbour ·  Seite ·  neighbor ·  weil)*
- `query R`: ...\n\n\n · \n\n\n · ...\n\n · ...\n ·  ...\n\n · \n\n\n\n ·  [...]\n\n ·  […]\n\n  *(init:  ... · ... · … ·  … · ....)*
- `query R_z`: ...\n\n\n · \n\n\n · \n\n\n\n · ...\n\n ·  ...\n\n · ...\n ·  [...]\n\n · ......\n\n  *(init:  ... · … ·  .... · .... · .....)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  together, so don't let this article discourage you⟪!⏎⏎⟫So You
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  for more than a couple of days at a time⟪.⏎⏎⟫On average
- ichia coli Cluster Evaluation⏎⏎Cite This Article⟪⏎⏎⏎⟫Highlight and
-  and for biomedical applications.⏎⏎In the News⟪⏎⏎⟫How a
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
-  Most Ridiculous Thing I’ve Heard⟪⏎⏎⟫You hear

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  your server, I will recommend using P⟦EAR⟧  →  , then follow the below steps⟪.⏎⏎⟫You  (0.08, h2)
- 1 server handler thread (with a max⟦_queue⟧  →   HADOOP-1269⟪⏎⏎⟫DFS  (0.12, h2)
-  plant families and have distinct features and cultural⟦ needs⟧  →   identify lilies and orchids⟪.⏎⏎⏎⟫     (0.61, h3)
- Saturday, November 8, 201⟦4⟧  →   to⏎⏎Thanks lovelies⟪!⏎⏎⏎⟫Saturday  (0.66, h3)
- aku no Cinderella” by a long⟦ shot⟧  →   @ 6:12 am⟪⏎⏎⏎⟫Track  (0.64, h3)
-  we can do automatically ⏎      without it⟦.⏎⟧  →   do automatically ⏎      without it⟪.⏎⟫       (0.60, h3)

#### L14 kv1 c96 (head h2) — work 0.028, rate 0.406 | cos(k, init)=0.65, cos(q, init)=0.96, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  kinda ·  amidst ·  soon · ’d ·  seemingly ·  gladly ·  ppl ·  gotta  *(init: orda · >S · JD · ño · gL)*
- `key S_z`:  ids · /U · /u · +C · +s · Cc · >s · "M  *(init: /vnd · JD · /logo · (codec · (sid)*
- `key R`:  be · -be ·  come · elay · abb · appers · imit · :\\  *(init:  be ·  help · :\\ ·  generalize · -date)*
- `key R_z`:  be · -be ·  solve ·  come ·  reach · BE ·  bring · :\\  *(init:  be ·  help · :\\ ·  solve ·  accommodate)*
- `query S`:  cock ·  arch ·  fore ·  pig ·  hind ·  harsh ·  ast ·  orn  *(init:  cock ·  Ecc · /h ·  tub ·  arch)*
- `query S_z`: /con · -ins ·  Nut ·  hus · -grand ·  arch ·  Hyp ·  jou  *(init: /con ·  Nut · -grand ·  hyp ·  hus)*
- `query R`: am · op · ol · or · an · ur · om · ro  *(init: op · am · ur · ol · an)*
- `query R_z`: am · ol · ur · om · op · um · ro · up  *(init: ag · ur · am · ol · op)*

**Top keys:**

- ,183 to $218,202. This possibility⟪ could⟫ regain Guill
-  engaged so everyone can enjoy the experience. "This⟪ could⟫ be done
-  restaurant owner that the risk of illness is small,⟪ can⟫ be a
-  around at furniture, keeping an open mind to what⟪ could⟫ be used
-  local, wild-caught fish. While fish farming⟪ can⟫ absolutely be
-  lifestyle factors such as stress, posture, and exercise⟪ may⟫ help to
- .⏎⏎    Family and Genus⏎⏎    Orchids⟪ may⟫ be from
-  of your company.⏎⏎1. Differing expectations⟪ can⟫ cause conflict

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and never will be.⏎⏎From here H⟦ux⟧  →   totalitarian regimes control their populace.⏎⏎⟪To⟫ do  (0.42, h2)
- . Sophie (Mélissa Dés⟦orm⟧  →   engaging young couple, who happen⟪ to⟫ have  (0.23, h2)
-  separate and live independently after that. These⟦ cater⟧  →   about five days to a week⟪ to⟫ complete  (0.15, h2)
- -inflammatory painkillers, rather than par⟦acet⟧  →   posture, and exercise may help⟪ to⟫ prevent  (0.37, h2)
-  need to find a way to work around⟦ Eth⟧  →   But you have to look deeper⟪ to⟫ find  (0.21, h2)
-  of Guillermo’s distributors. One of⟦ Guill⟧  →   using a high-tech manufacturing approach⟪ could⟫ sell  (0.08, h2)

#### L14 kv1 c23 (head h3) — work 0.027, rate 0.517 | cos(k, init)=0.53, cos(q, init)=0.68, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`: １０ · """\n\n\n · ８ · Javascript · ９ · =username ·  `% · ."""\n  *(init: ５ · """\r\n\r\n · """\n\n · ')\r\n\r\n · $\\)*
- `key S_z`: #plt ·  PMID · #import · =username · .proj · .SetToolTip ·  &= · '%(  *(init: =` · ８ ·  '-- · $\\ ·  şi)*
- `key R`:  \u200b\u200b ·  anywhere · cape ·  to · ted ·  hasattr · self ·  firstly  *(init: ️ · amp · +_ · '- · enas)*
- `key R_z`:  hasattr · cape ·  anywhere ·  to · ':\n\n ·  firstly · ted ·  \u200b\u200b  *(init: +_ · '- · _" · ') · ']()*
- `query S`:  supposedly ·  abound ·  freaking ·  vehement ·  squarely ·  kinda ·  basically ·  frankly  *(init:  abound ·  freaking ·  kinda ·  angst ·  vehement)*
- `query S_z`:  nosotros ·  nada ·  nephew ·  colormap ·  memcpy ·  certains ·  spiel ·  mucho  *(init:  mmap ·  colormap ·  viz ·  selv · _iface)*
- `query R`:  `" ·  (` · .\n\n · (** · [^ ·  (** ·  -- · (`  *(init:  -- ·  — · — · -- · –)*
- `query R_z`:  `" · .\n\n ·  (` · [^ · (** · (` ·  (^ ·  --  *(init:  -- ·  — · — · -- · –)*

**Top keys:**

-  and past results. Different earnings-based approaches are used⟪ depending⟫ on whether
- ., localized vs. multistate clusters). Even⟪ <⟫100%
- . More importantly, understand that managing a data portfolio⟪–⟫muchlike
-  a uniquely-shaped petal. The exact shape varies⟪ depending⟫ on the
-  in their body? ⏎⏎Without a police presence⟪–⟫without an
-  particular plant they are on. These caterpillars⟪ tend⟫ to be
-  With a little knowledge and proper technique, it is⟪ possible⟫ to bring
-  problem abroad.⏎⏎Related Problems⏎⏎There are several problems⟪ related⟫ to crimes

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  know what's another good sign? When⟦ someone⟧  →   lax with their standards. What⟪â⟫€™  (0.61, h3)
-  vet myself. It's never occurred to⟦ me⟧  →   content.⏎⏎"People don't search⟪ Youtube⟫ for  (0.42, h3)
-  police presence–without an authoritative, trained⟦ presence⟧  →   ⏎⏎Without a police presence⟪–⟫without  (0.94, h3)
- " and "pacification". The meaning⟦ of⟧  →  esis of the etymology of⟪ ś⟫am  (0.72, h3)
-  in St. Louis and Atlanta. The⟦ markets⟧  →   anyplace in Texas is popular⟪--⟫1  (0.37, h3)
-  and rest assured, as your friends'/⟦family⟧  →   rest assured, as your friends⟪'/⟫family  (0.85, h3)

### L14 kv2

#### L14 kv2 c77 (head h5) — work 0.041, rate 0.485 | cos(k, init)=0.62, cos(q, init)=0.87, cos(k, q)=+0.19

**Lens reads (trained; init in parentheses):**

- `key S`:  maximum ·  minimum ·  extreme ·  comprehensive ·  Mild ·  mild ·  partial ·  deep  *(init: High · high ·  High ·  high · Low)*
- `key S_z`: .Simple · Partial · _FAR · _HIGH ·  partial · final ·  Final · Final  *(init: high · High · .High · .high ·  High)*
- `key R`: most · mente · -hearted · ening · (er · ebin · ness · -minded  *(init: ening · (er · ened · -hearted · /high)*
- `key R_z`: most · ening · -hearted · (er · mente · -minded · -standing · ened  *(init: (er · ening · /small · ened · -hearted)*
- `query S`:  freaking ·  basically ·  HUGE ·  abound ·  kinda ·  looming ·  somehow ·  supposedly  *(init:  freaking ·  downright ·  basically ·  abound ·  looming)*
- `query S_z`:  alguna ·  uncomment ·  unsupported ·  unicode ·  removes · unsupported · apus · .iteritems  *(init: 稍 ·  whatever ·  above ·  Typical ·  masih)*
- `query R`:  Big · GLOBALS ·  Farrell · ses ·  Far ·  Petty ·  overall ·  Fine  *(init:  Small ·  Large ·  small ·  Big ·  Petty)*
- `query R_z`:  Big · ses ·  outer ·  Far · GLOBALS ·  Petty ·  Fuller · Big  *(init:  Small ·  Large ·  small ·  Big ·  Petty)*

**Top keys:**

-  Boston and not in metro New York. For the⟪ vast⟫ majority of
-  it is unlikely you would die from it. The⟪ general⟫ consensus should
-  not an authentic expression of the beliefs and values the⟪ greater⟫ disruptive the
-  is a loophole. Now let's go onto a⟪ broader⟫ area.
- -established relationship exists between increases in crime and tourism;⟪ major⟫ economic crimes
- 'll never read the Lord of the Rings books,⟪ high⟫ fantasy
-  Energy Needs Example Energy Needs⏎You are very active⟪ Higher⟫ You are
- 2) and the impracticality and expense of⟪ better⟫ performing technologies

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  machine you want to remote into.⏎⏎An⟦ even⟧  →   were on the network.⏎⏎A⟪ less⟫ secure  (0.78, h5)
-  Shin•Seishun Sonomono⟦ (⟧  →  8. Hobo Brazil (⟪Less⟫ Vocal  (0.32, h5)
- ⏎You are very active Higher You are⟦ inactive⟧  →   Needs⏎You are very active⟪ Higher⟫ You  (0.52, h5)
-  or concentrating. It can have can have⟦ long⟧  →  . It can have can have⟪ long⟫ term  (0.91, h4)
-  and make sure we remain sustainable in the⟦ long⟧  →   sure we remain sustainable in the⟪ long⟫ term  (0.96, h4)
- ril has outgrown her whiny phase⟦.⟧  →   is Avril Lavigne?⟪ Short⟫ answer  (0.42, h5)

#### L14 kv2 c11 (head h4) — work 0.018, rate 0.505 | cos(k, init)=0.32, cos(q, init)=0.57, cos(k, q)=+0.55

**Lens reads (trained; init in parentheses):**

- `key S`: 171 · $', · ()))\n\n · """\r\n\r\n · :'+ · -"+ · ela · ')\r\n\r\n  *(init: Fin · riel · INF · 166 · 111)*
- `key S_z`: inas · ENE · UME · ela · "< · $', · }< · ệ  *(init: Kin · _floor · riel · ella · 966)*
- `key R`: ses · ads ·  particular ·  appropriate · irl ·  same · ’re · abb  *(init: ously · 13 · ipple · 6 · ankind)*
- `key R_z`: ads · ov · ither ·  Javascript · ses ·  appropriate ·  finer · (),'  *(init: 13 · 6 · ipple · 7 · 17)*
- `query S`:  freaking ·  weird ·  kinda ·  perv ·  eer ·  supposedly ·  angst ·  ironically  *(init:  petty ·  freaking ·  shimmer ·  precious ·  skyrocket)*
- `query S_z`:  vests ·  inf ·  dispro ·  hic ·  ev ·  tym ·  aver ·  Gef  *(init:  fluct ·  surpass ·  extrav ·  substant ·  immac)*
- `query R`:  particular ·  tiny ·  clarity ·  utmost · pper · ustomer · \xa0\xa0 · _best  *(init: ocker · -between ·  Firstly ·  &= · /from)*
- `query R_z`:  particular ·  tiny ·  clarity ·  utmost ·  ah ·  manera · ')}} ·  certainly  *(init: ocker · -between ·  operational · ucks ·  geological)*

**Top keys:**

-  to bring kids in has improved. They have done⟪ a⟫ better job
- By William Peacock, Esq. on April⟪ ⟫29,
-  the bolts by flipping the frame over.⏎⏎After cent⟪ere⟫ing the
-  to⏎⏎Thanks lovelies!⏎⏎⏎Saturday, November⟪ ⟫8,
-  29, 2019, last accessed July⟪ ⟫7,
-  coach. The word coach in reference to him is⟪ a⟫ compliment.
- ol Immunopathol 70,177-189⟪ ⟫7 Pl
-  that Colombia becomes the regional hub for operations. On⟪ ⟫14 August

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- LAN IP Address" –  Matt Jun⟦ ⟧  →   Address" –  Matt Jun⟪ ⟫4  (0.63, h4)
- . –  chrisaycock Jan⟦ ⟧  →    chrisaycock Jan⟪ ⟫15  (0.90, h4)
-  America since 2000: Venezuela in⟦ ⟧  →   2000: Venezuela in⟪ ⟫200  (0.80, h4)
-  on food is rated at 1 in⟦ ⟧  →   is rated at 1 in⟪ ⟫500  (0.31, h4)
- Thanks lovelies!⏎⏎⏎Saturday, November⟦ ⟧  →  velies!⏎⏎⏎Saturday, November⟪ ⟫8  (0.46, h4)
-  that now has 65K views and⟦ ⟧  →   has 65K views and⟪ ⟫200  (0.64, h4)

#### L14 kv2 c58 (head h4) — work 0.015, rate 0.435 | cos(k, init)=0.55, cos(q, init)=0.83, cos(k, q)=+0.66

**Lens reads (trained; init in parentheses):**

- `key S`: """\r\n\r\n · ！\n\n · ".\n\n\n\n · */\n\n · '''\n\n · '));\n\n · ?>\n\n · ###\n\n  *(init: """\r\n\r\n · """\n\n\n · ############################################################ · */\n\n · "},\n)*
- `key S_z`: "),\n\n · ！\n\n · ,...\n\n · }));\n · %;\n · ,...\n · },\n · */\n\n  *(init: .Flag · -reference ·  Downloads · checkout · /footer)*
- `key R`:  Ś ·  · ·  \u200b · ifié ·  ................................ ·  Monk ·  ↓ ·  <![  *(init: theless · arrant · tempts · _border · tlement)*
- `key R_z`:  Monk ·  Ś ·  【 · :', · ifié ·  marked · 此 ·  improper  *(init: _border · arrant · .brand ·  marked · Peer)*
- `query S`:  worldwide ·  Flag ·  mainland ·  heartbreaking ·  favorable ·  Workflow ·  Everyday ·  unfavorable  *(init: .Flag ·  decrease · _recovery · 13 · .For)*
- `query S_z`: Allowed ·  Favorites · _destroy · _forward · _recovery · "This · _expiry · Allows  *(init: _forward · Allowed · _destroy ·  USD ·  Favorites)*
- `query R`:  Ś ·  ↓ ·  marked · Alt · _arrow ·  Instant · .my · redo  *(init:  ↓ ·  concise ·  ✓ · _below · wich)*
- `query R_z`:  marked ·  Ś ·  ↓ · /im · Alt ·  Instant ·  unequiv · _arrow  *(init:  ↓ · ın · _below ·  curled · _desc)*

**Top keys:**

- ⏎this wiki⏎Add New Page⏎⏎Ad blocker⟪ interference⟫ detected!⏎⏎⏎⏎
-  a legal issue and/or a location⏎⏎Find a⟪ Lawyer⟫⏎⏎More
-  becuase of global FSNamesystem lock⏎⏎⏎⏎⟪   ⟫ • Type
-  II⏎⏎Joeyray's Bar⏎Prev ⟪1⟫ 4
- 3, 2013) - News -⏎Switch⟪ Lights⟫⏎⏎The
-  : 21 Minutes ago!⏎⏎The Fiery Cross⟪ Reviews⟫⏎⏎ 
- Escherichia coli Cluster Evaluation⏎⏎Cite⟪ This⟫ Article⏎⏎⏎
- Contents of this Issue⏎⏎⏎Page 29 of ⟪75⟫⏎⏎2

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  at what frequency.⏎⏎share¦improve⟦ this⟧  →   suggestions?⏎⏎share¦improve⟪ this⟫ question  (0.40, h4)
-  a production server.)⏎⏎share¦improve⟦ this⟧  →   advanced!!⏎⏎share¦improve⟪ this⟫ question  (0.38, h4)
-  find more options.⏎⏎share¦improve⟦ this⟧  →   options.⏎⏎share¦improve⟪ this⟫ answer  (0.41, h4)
-  soy balance me out?⏎no reactions⏎⏎⟦comments⟧  →   me out?⏎no reactions⏎⏎⟪comments⟫ (  (0.85, h4)
-  Chuugaku — solarblade @ ⟦6⟧  →  aku — solarblade @ ⟪6⟫:  (0.97, h4)
-  from Thomas Jefferson:⏎⏎“If a nation expects⟦ to⟧  →   Jefferson:⏎⏎“If a nation expects⟪ to⟫ be  (0.97, h4)

#### L14 kv2 c60 (head h5) — work 0.013, rate 0.438 | cos(k, init)=0.69, cos(q, init)=0.75, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`:  plaster ·  psychedelic ·  mainstream ·  menuItem ·  systemic ·  Soil ·  instantiation ·  Fairfield  *(init:  brig · (resultado · 312 ·  Django ·  TensorFlow)*
- `key S_z`:  membr ·  menuItem · .startTime ·  Sidney · .foundation ·  ListItem ·  Macro ·  Templ  *(init:  brig · .foundation ·  Predicate ·  bestellen ·  ansible)*
- `key R`: ´s ·  ® ·  kosten · walker · ’s · ovo ·  versus · ankind  *(init: ovo · ankind ·  necessity · allen · uffman)*
- `key R_z`: ´s · ovo ·  ® ·  kosten · JS · ’s · walker ·  versus  *(init: ovo · ankind ·  necessity · allen · cir)*
- `query S`:  freaking ·  wholly ·  downright ·  rampant ·  mainstream ·  badass ·  squarely ·  eclectic  *(init:  aforementioned ·  amidst ·  badass ·  understandably ·  underrated)*
- `query S_z`:  compromised ·  genuine ·  compromising ·  compromise ·  authentic · enuine · owntown ·  perfected  *(init: そして · Discuss ·  discussing · .disconnect ·  interviewed)*
- `query R`: » · ———— ·  cbd · « · 【 ·  —\n\n · abe · imu  *(init:  the · uit · ———— · ———————— · EA)*
- `query R_z`: ———— · imu ·  Little · abe · 【 · ■ · » · lie  *(init: uit · imu ·  the · ———— · upon)*

**Top keys:**

- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
-  song that IS tied to the series and is about⟪ Rock⟫ Lee (
-  thats great, otherwise it looks comical - and⟪ II⟫4 is
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
- .)⏎⏎This is mostly a smartass way of saying⟪ Kid⟫ Taylor got
-  two into the smoldering cauldron of⟪ leaf⟫ mediocr
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
- ⏎⏎Last quarter I pointed out the biggest difference between⟪ EA⟫ and Activ

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ,177-189 7 Plcare⟦lla⟧  →   20 EMOTION 529⟪ Binary⟫ options  (0.35, h5)
-  bodies."⏎⏎Yeah, they certainly won't⟦ mourn⟧  →   one is going to mourn Donald⟪ Sterling⟫'s  (0.48, h5)
-  the accuracy or completeness of the information provided⟦ by⟧  →  ⏎⏎The values provided by the⟪ Daily⟫ Int  (0.38, h5)
- . (Frontenacs defenceman⟦ Taylor⟧  →  Frontenacs defenceman⟪ Taylor⟫ D  (0.46, h4)
- .6 billion in debt and investors thanked⟦ ⟧  →   pointed out the biggest difference between⟪ EA⟫ and  (0.13, h5)
-  research to figure out how the different pieces⟦ of⟧  →  ⏎⏎Part of the appeal of⟪ tiny⟫ houses  (0.38, h5)

### L14 kv3

#### L14 kv3 c14 (head h7) — work 0.048, rate 0.474 | cos(k, init)=0.37, cos(q, init)=0.78, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  Panasonic ·  botanical ·  Hollande ·  gastric ·  Kaepernick ·  cryptography ·  Lutheran ·  psychedelic  *(init: 940 ·  pursuit ·  Molly ·  Luna · )\n\n\n\n\n\n\n\n)*
- `key S_z`:  Panasonic · .BigInteger ·  Hollande · Lexer ·  Dissertation · .Azure · tensorflow · SQLite  *(init:  Osw ·  Rutgers ·  Ebook ·  diplomacy ·  qemu)*
- `key R`: ische · ette · loth · .timedelta · Nova · smouth · (Scene ·  remainder  *(init: -sama · incerely · setCurrent ·  anytime ·  Otherwise)*
- `key R_z`: ')-> · smouth · ische · Nova · (Scene · ette · (fixture · rete  *(init: incerely · -sama · setCurrent ·  Otherwise ·  anytime)*
- `query S`:  freaking ·  aforementioned ·  badass ·  abound ·  somehow ·  amongst ·  aka ·  petty  *(init:  freaking ·  abound ·  arguably ·  somehow ·  looming)*
- `query S_z`:  🙂 ·  Pune ·  inflater · asonic ·  dehydration ·  PSA ·  Reggie ·  PSI  *(init:  speculative · contained ·  rapport ·  QPixmap ·  onwards)*
- `query R`: (-- · ITA · ita · isha · adies · unks ·  ли ·  Microsoft  *(init:  the · і · ouce · ITA · 【)*
- `query R_z`: (-- ·  Ibid · theless · ITA · ita ·  ли · isha ·  Microsoft  *(init:  the · і · ouce · 【 ·  General)*

**Top keys:**

-  for her sibling and a long-distance relationship with boyfriend⟪ Raphael⟫ (S
-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This
- expecting newbies to trample over.⏎    ⟪ Zack⟫', when
-  • Drill⏎⏎Total Cost: $140⏎⏎C⟪ubby⟫ inspiration⏎⏎
- , I believe I know what people want."⏎⏎War⟪rior⟫ Works,
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
-  to confirm this point I have to buy and read⟪ Rita⟫ Baner
-  with c-store development and site-assessment consultant Jim⟪ Fisher⟫ of IM

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . The same weekend, he was contacted⟦ by⟧  →   SXSW with two performances,⟪ Pepsi⟫ producers  (0.32, h7)
-  making me all teary eyed and reminiscent⟦,⟧  →   me of K. K.⟪ Shah⟫ in  (0.22, h7)
-  and specialty drinks, as well as desserts⟦,"⟧  →   toys, etc.," says⟪ Darren⟫ Tr  (0.40, h7)
-  my pc. (I actually haven't⟦ used⟧  →  , you can use something like⟪ goto⟫ my  (0.73, h7)
-  developing.⏎⏎⏎One of the film’s flaws⟦ is⟧  →  rielle,” Canadian filmmaker Louise⟪ Arch⟫amb  (0.14, h7)
-  Felipe Lopez went for less money. Even⟦ using⟧  →   especially when a guy like Felipe⟪ Lopez⟫ went  (0.23, h7)

#### L14 kv3 c66 (head h6) — work 0.024, rate 0.478 | cos(k, init)=0.36, cos(q, init)=0.70, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`: ')\r\n\r\n · """\r\n\r\n · ))\r\n\r\n · '''\r\n · """\n\n\n · '))\n\n\n · ]\r\n\r\n · ])\r\n\r\n  *(init:  Fe ·  iron ·  Ja · Fe ·  Ke)*
- `key S_z`: '''\r\n · ))\r\n\r\n · '))\r\n · _RO · Le · ')\r\n\r\n · }"\n\n · ucas  *(init:  Fe ·  Ja ·  Queen ·  Ke ·  iron)*
- `key R`:  ® ·  ($( · vars · ism · ness · -G · -L · ár  *(init: -Fi · imap · velle · air · aldi)*
- `key R_z`:  ® · vars · -L · -G · CRT · -Z ·  BitSet · ism  *(init: -Fi · imap · velle · air · taire)*
- `query S`:  freaking ·  downright ·  supreme ·  oversees ·  flurry ·  looming ·  bliss ·  openly  *(init:  freaking ·  Putin ·  squarely ·  hefty ·  looming)*
- `query S_z`:  Zw ·  Zwe ·  Aus ·  Peach ·  Pas ·  Maui ·  Vive ·  pur  *(init:  Klaus ·  Shiv ·  Boiler ·  Jeremy ·  Quaternion)*
- `query R`:  Ros ·  Luc ·  Ol ·  Mc ·  Pert ·  Dist ·  Mo · lama  *(init:  Ja ·  Ar ·  Mo ·  Ger ·  Ir)*
- `query R_z`:  Ros ·  Luc ·  Ol ·  Pert ·  Bl ·  Mo ·  Ber ·  Mc  *(init:  Ja ·  Mo ·  Ar ·  Hor ·  Ol)*

**Top keys:**

-  earn cryptocurrencies, firewood.⏎⏎⏎2. What is⟪ Pre⟫search?⏎⏎
- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
-  of teamwork and passion as to push their brand "⟪Tr⟫u Society
-  Birthday!⏎⏎On April 1st, little Miss⟪ Gr⟫acen turned
-  copy the desired format.⏎⏎EID Johnson JR.⟪ Es⟫cherich
-  front of the users."⏎⏎Martell Brothers Studios'⟪ Ind⟫iegogo
- ade and specialty drinks, as well as desserts,"⟪ Tr⟫istano
-  had originally been used by other compilers, aside from⟪ QB⟫. It

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  sole purpose of inspiring others and it helps⟦ that⟧  →   imagination. Tru Def and⟪ Trev⟫oy  (0.28, h6)
-  as their primary platform. More information about⟦ the⟧  →  /26/2012 --⟪ Mart⟫ell  (0.17, h6)
-  the film’s flaws is actually how good⟦-hearted⟧  →   by a progressive social worker named⟪ Laurent⟫ (  (0.14, h6)
-  him. There is some fighting but I⟦ think⟧  →   together at Fraser's Ridge.⟪ Jamie⟫ gets  (0.54, h6)
-  to have fallen behind the curve. Blake⟦ De⟧  →   fallen behind the curve. Blake⟪ De⟫W  (0.65, h6)
-  companies direct costs would decrease significantly.⏎⏎Overall⟦,⟧  →   Mexico was the ideal location for⟪ Guill⟫ermo  (0.21, h6)

#### L14 kv3 c72 (head h7) — work 0.023, rate 0.440 | cos(k, init)=0.59, cos(q, init)=0.69, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  chemical ·  audio ·  blockchain ·  satellite · -graph ·  firearms ·  cybersecurity ·  motorcycle  *(init:  tree · (tree ·  boat ·  bird · \ttree)*
- `key S_z`: .graph · .audio · (Graph · -graph ·  satellite ·  lipid ·  Marine ·  Satellite  *(init: -radio ·  radio · Wire · (tree ·  Airport)*
- `key R`: -related · /video · keeping · chedulers · -intensive · ic · -only · summary  *(init: -related · borne · arith · roll · astic)*
- `key R_z`: -related · works · /video · keeping · -intensive · ic · READ · easy  *(init: borne · -related · arith · /pub · roll)*
- `query S`:  freaking ·  downright ·  decidedly ·  eclectic ·  mainstream ·  vastly ·  rampant ·  largely  *(init:  freaking ·  rampant ·  looming ·  mainstream ·  pervasive)*
- `query S_z`:  standards ·  graduate ·  liberal ·  outlook ·  complicated ·  upscale ·  federal ·  comprehensive  *(init:  civilian ·  confusing ·  surplus ·  creeping ·  petty)*
- `query R`:  …. · itized ·  […] ·  financial ·  guitar ·  radio ·  aviation ·  cannabis  *(init:  optical ·  grocery ·  workplace ·  technological · (er)*
- `query R_z`:  …. · itized ·  financial ·  radio ·  cannabis ·  aviation ·  guitar ·  fibre  *(init:  optical ·  grocery ·  workplace ·  technological · (er)*

**Top keys:**

-  tiny house. What are you getting into by installing⟪ solar⟫ panels?
-  night. You call the police.⏎⏎We turn to⟪ police⟫ because we
-  to build a team that is meant for vintage-era⟪ hockey⟫. What
-  Regina’s Public and Catholic school boards to provide basic⟪ military⟫ training to
-  an effort to determine the impact of human-caused⟪ climate⟫ change on
-  discuss their response to this threat to their security.⏎⏎⟪Military⟫ changes⏎⏎
- ⏎⏎As 2018 draws to a close,⟪ cybersecurity⟫ breaches continued
-  the problem and to evaluate responses. The guide addresses⟪ tourist⟫ crimes committed

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the article. I definitely do think solar⟦ energy⟧  →  . I definitely do think solar⟪ energy⟫ and  (0.76, h6)
-  would otherwise have no interest in joining the⟦ military⟧  →   have no interest in joining the⟪ military⟫,  (0.68, h6)
-  Steel is the least expensive however less kept⟦ up⟧  →  . You can get an exquisite⟪ rooftop⟫ out  (0.19, h7)
-  co-authors on the study and a⟦ climate⟧  →  ors on the study and a⟪ climate⟫ change  (0.79, h6)
-  which in turn generated practical arrangements in both⟦ military⟧  →   turn generated practical arrangements in both⟪ military⟫ and  (0.75, h6)
-  brain injury⏎⏎An injury that disrupts⟦ blood⟧  →  ⏎⏎An injury that disrupts⟪ blood⟫ flow  (0.62, h6)

#### L14 kv3 c100 (head h7) — work 0.020, rate 0.429 | cos(k, init)=0.57, cos(q, init)=0.81, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`:  hotel ·  plateau ·  genome ·  sauna ·  bakery ·  Hotel · Hotel ·  queue  *(init:  session ·  forum ·  campaign ·  Forum ·  subject)*
- `key S_z`:  bakery ·  sauna ·  kinase ·  peso ·  queue ·  classifier ·  daemon ·  elevator  *(init:  Forum ·  forum ·  legislature · ную ·  questionnaire)*
- `key R`: (s · arium · stress ·  series · untlet · /framework · lige ·  Series  *(init:  itself · arium ·  series · stead · ability)*
- `key R_z`: (s · untlet · stress · arium · lige ·  series · (es · /framework  *(init:  series · arium · stead · /forum ·  itself)*
- `query S`:  freaking ·  badass ·  looming ·  propaganda ·  questionable ·  hefty ·  messy ·  petty  *(init:  propaganda ·  ergonomic ·  firmware ·  biochemical ·  therapeutic)*
- `query S_z`: /the · (the · …the ·  merchandise ·  herpes · izza ·  Myanmar ·  Mexican  *(init:  Symfony · Chocolate ·  bakery ·  Bakery · irmware)*
- `query R`:  entire ·  body ·  timeline ·  volcano · (er ·  device ·  cylinder ·  relationship  *(init:  framework ·  system ·  relationship ·  scheme ·  device)*
- `query R_z`:  entire ·  timeline ·  body ·  volcano ·  cylinder ·  device ·  relationship ·  battery  *(init:  framework ·  paradigm ·  structure ·  scheme ·  device)*

**Top keys:**

-  infrastructure in South America so that Colombia becomes the regional⟪ hub⟫ for operations
-  and search engine with one modeled on a television guide⟪ timeline⟫. The
-  strategic initiative for e-learning is nothing but a new⟪ coat⟫ of paint
-  with point-source spread when genetic drift exists within the⟪ reservoir⟫, leading
- atha) "calm abiding," comprises a⟪ suite⟫, type
-  this ode to the human spirit unfolds in a Montreal⟪ choir⟫ room at
-  These problems, which are beyond the scope of this⟪ guide⟫, include
-  experience tells me that this is a mistake.⏎My⟪ prescription⟫ for helping

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- -sided headache, and many people with a⟦ migraine⟧  →   of coffee - a caffeine withdrawal⟪ headache⟫.⏎  (0.23, h7)
-  already. In fact... Your existence is⟦ a⟧  →  . And there's always a⟪ loophole⟫ out  (0.79, h7)
-  the young woman from developing.⏎⏎⏎One of⟦ the⟧  →   creates the central conflict in the⟪ film⟫ when  (0.25, h7)
-  for Mozilla Thunderbird and you can follow⟦ same⟧  →   limited, here is the sample⟪ workflow⟫ for  (0.84, h7)
-  and search engine with one modeled on a⟦ television⟧  →   that serves to replace Youtube's⟪ dashboard⟫ and  (0.41, h7)
- ities of Living in a Solar-Powered⟦ Tiny⟧  →   turns out that this solar tiny⟪ house⟫ article  (0.37, h7)

### L14 kv4

#### L14 kv4 c108 (head h9) — work 0.017, rate 0.461 | cos(k, init)=0.53, cos(q, init)=0.76, cos(k, q)=+0.69

**Lens reads (trained; init in parentheses):**

- `key S`: """\r\n\r\n · ."""\n ·  ');\n · '),\n · ."""\n\n · });\n · });\n\n · ,A  *(init: ---------------------------------------------------------------------- · _coll · Environmental · Identification · (gl)*
- `key S_z`: .Boolean ·  ');\n · ()],\n · .Modified · });\n · ,.\n\n · '),\n · .alignment  *(init: .allowed · .authorization · .Modified · Advertisement · _recovery)*
- `key R`:  <!-- ·  ✓ · ffects ·  ↑ ·  #: · odon ·  × · .partition  *(init: \n · FullScreen · fter · Extras · ifiable)*
- `key R_z`:  <!-- ·  ✓ ·  ↑ · ]( · prend · ffects ·  participates ·  ×  *(init: \n · incr ·  blur · Extras · \n\n)*
- `query S`:  mainly ·  mainland ·  \u200b\u200b ·  beforehand ·  chiefly ·  widely · ochrome ·  homeland  *(init:  „ ·  № ·  Hook ·  Mark ·  «)*
- `query S_z`: .common · veal · ochrome ·  QWidget ·  '';\n · ("../../ ·  Claim ·  Tell  *(init:  № ·  Mark · -online ·  WHEN · _original)*
- `query R`:  Latest ·  preview ·  Your ·  payable · ágina · icina ·  patriot · PU  *(init:  Latest · thro · PREC ·  indispensable ·  passer)*
- `query R_z`:  Latest ·  preview ·  payable ·  Your · icina ·  Railway ·  recur ·  Charlottesville  *(init:  Latest ·  preview ·  indispensable · PREC ·  risen)*

**Top keys:**

-  becuase of global FSNamesystem lock⏎⏎⏎⏎⟪   ⟫ • Type
-  2013) - News -⏎Switch Lights⏎⏎⟪The⟫ lights are
- ⏎⏎How does binary options brokers make money⏎⏎Instant⟪ payments⟫⏎⏎High
- WIRE) -- 12/26/201⟪2⟫ -- Mart
-  on⏎this wiki⏎Add New Page⏎⏎Ad⟪ blocker⟫ interference detected
- ? Would soy balance me out?⏎no reactions⏎⏎⟪comments⟫ (7
-  site⏎⏎Please enter a legal issue and/or a⟪ location⟫⏎⏎Find
- Number of Pages : 979 Pages⏎Status :⟪ Available⟫ For Download

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  soy balance me out?⏎no reactions⏎⏎⟦comments⟧  →   me out?⏎no reactions⏎⏎⟪comments⟫ (  (0.93, h8)
-  a production server.)⏎⏎share¦improve⟦ this⟧  →   advanced!!⏎⏎share¦improve⟪ this⟫ question  (0.39, h8)
- /⏎⏎Other suggestions?⏎⏎share¦improve⟦ this⟧  →   suggestions?⏎⏎share¦improve⟪ this⟫ question  (0.89, h8)
-  find more options.⏎⏎share¦improve⟦ this⟧  →   loss.⏎⏎share¦improve⟪ this⟫ question  (0.49, h8)
-  — solarblade @ 6:12⟦ am⟧  →  blade @ 6:12⟪ am⟫⏎⏎⏎  (0.95, h9)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  , TX -- (SBW⟪IRE⟫)  (0.99, h9)

#### L14 kv4 c11 (head h8) — work 0.017, rate 0.438 | cos(k, init)=0.47, cos(q, init)=0.73, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  cognitive ·  Cognitive ·  Catholics ·  Psychology ·  Colombian ·  Elastic ·  psychedelic ·  Genetic  *(init:  Bristol ·  Saddam ·  Spielberg ·  Chattanooga ·  bikini)*
- `key S_z`: (poly ·  Cognitive ·  Poly ·  cognitive ·  poly · .todos ·  Elastic · (HTTP  *(init:  Toshiba ·  Chattanooga ·  Spielberg ·  Cobra ·  Tunisia)*
- `key R`: -only · -specific · -level · -related · -type · ische · -themed · lical  *(init:  vars · MD · ble · ´s · ville)*
- `key R_z`: -only · -level · -specific · -related · -type · -driven · lical · ische  *(init:  vars · MD · ´s · beth · ble)*
- `query S`:  freaking ·  HUGE ·  hopefully ·  somehow ·  abound ·  badass ·  sadly ·  rightfully  *(init:  freaking ·  hopefully ·  badass ·  somehow ·  HUGE)*
- `query S_z`:  только · Regarding ·  discussing · そして · Granted ·  regarding ·  Regarding ·  approving  *(init:  comedian ·  redux ·  gaan ·  underrated ·  renegot)*
- `query R`:  the ·  these · bies · ignon ·  wooden ·  another ·  foreign ·  scratch  *(init:  the ·  these · imu ·  another · ————————)*
- `query R_z`:  the ·  these ·  wooden ·  scratch ·  foreign · ignon ·  teh · bies  *(init:  the · imu ·  Baby ·  each · ######)*

**Top keys:**

-  there.⏎Among them, four are wearing the same⟪ combat⟫ant suits
-  song that IS tied to the series and is about⟪ Rock⟫ Lee (
- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
- .⏎⏎The $2,000 incentive for participating in⟪ Co⟫op the
- Here's part of that discussion:⏎⏎Q: In⟪ CSP⟫ magazine earlier
-  the scenario when the namenode had 40⟪ server⟫ handler threads
-  a compelling show⏎⏎Let me quickly tell you why⟪ Indian⟫ Idol is
- ... the command that ⏎      was taken out of⟪ Pandora⟫'s Box

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , Tru Def made his debut at⟦ SX⟧  →  u Def made his debut at⟪ SX⟫SW  (0.99, h9)
-  whose range continues to decline.⏎⏎Raf⟦ael⟧  →   continues to decline.⏎⏎Raf⟪ael⟫ Fur  (0.97, h9)
-  considered in the 18th century by⟦ John⟧  →   the 18th century by⟪ John⟫ Mich  (0.97, h9)
-  But it's clear from the conversation with⟦ Nic⟧  →  's clear from the conversation with⟪ Nic⟫odem  (0.96, h9)
- ⏎Platelets deficient in MAO (⟦mono⟧  →  lets deficient in MAO (⟪mono⟫amine  (0.91, h9)
-  may also grow from underground tubers and⟦ rh⟧  →   grow from underground tubers and⟪ rh⟫iz  (0.96, h9)

#### L14 kv4 c3 (head h9) — work 0.015, rate 0.482 | cos(k, init)=0.29, cos(q, init)=0.64, cos(k, q)=+0.57

**Lens reads (trained; init in parentheses):**

- `key S`: (my · \tmy · Our · Her · _sum · she · -my · My  *(init: “Our · Her · ；\n · 112 · (hw)*
- `key S_z`: _sum · (my · .some · ume ·  ihre · =end · _learn · _ONE  *(init: _hw · “Our · ”\n · (hw · iamo)*
- `key R`: /her · /all · NaN ·  respective · /new · SEL · .Our · =true  *(init:  own ·  Another · other · /her · -other)*
- `key R_z`: /her · /all · .Our · NaN · =true · .We ·  damned · SEL  *(init:  own · /her ·  Another · (other · Another)*
- `query S`:  somehow ·  freaking ·  huge ·  kinda ·  totally ·  purely ·  basically ·  supposedly  *(init:  somehow ·  kinda ·  basically ·  purely ·  mainly)*
- `query S_z`: their ·  our ·  their ·  Our · (us · Their ·  Their · “Our  *(init:  please ·  noe · (us · please ·  noi)*
- `query R`:  other ·  their ·  his ·  ..."\n ·  entire · /her ·  our ·  bodily  *(init:  our ·  their ·  the ·  another ·  Our)*
- `query R_z`:  other ·  their ·  his · /her ·  entire ·  our ·  the ·  bodily  *(init:  our ·  their ·  Our ·  the ·  another)*

**Top keys:**

-  not, in the middle of people wanting to start⟪ a⟫ war.
-  make clear that a woman had anointed Jesus with⟪ some⟫ extremely expensive
-   • What is the business need? Who uses⟪ this⟫ data and
-  more research to figure out how the different pieces of⟪ my⟫ tiny house
-  using technology as a replacement for instruments that reside in⟪ an⟫ aging and
-  of non-functional proteins etc.. Distortion of⟪ this⟫ balance is
-  be able to control the creation of new units of⟪ a⟫ particular cryptocurrency
- aze doing?⏎"Easy choice really, clean up⟪ your⟫ act and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  in the middle of people wanting to start⟦ a⟧  →   middle of people wanting to start⟪ a⟫ war  (0.83, h9)
-  out, the less impact each element of⟦ the⟧  →   the less impact each element of⟪ the⟫ business  (0.67, h9)
-  years suddenly informs you that he is causing⟦ you⟧  →   informs you that he is causing⟪ you⟫ to  (0.47, h9)
-  but such intemperate opinion took the⟦ she⟧  →   intemperate opinion took the⟪ she⟫en  (0.88, h9)
-  or peeling soaked wet textile items off⟦ said⟧  →  eling soaked wet textile items off⟪ said⟫ skin  (0.44, h9)
- 22 per cent on raw materials. If⟦ ⟧  →   cent on raw materials. If⟪ ⟫20  (0.92, h9)

#### L14 kv4 c100 (head h9) — work 0.013, rate 0.513 | cos(k, init)=0.29, cos(q, init)=0.47, cos(k, q)=+0.60

**Lens reads (trained; init in parentheses):**

- `key S`:  template ·  net · (net · (file ·  dynamic ·  Parameter ·  mic ·  parameter  *(init:  spin ·  shell ·  mic · Shell ·  Shell)*
- `key S_z`: (net ·  NET ·  net · rett · /rest · _net · _particle ·  template  *(init: Shell ·  Shell ·  mic ·  spin · (shell)*
- `key R`:  themselves · izes ·  itself · atively · ât · lus · sembles · ally  *(init: uable · u · cil · ulary · tern)*
- `key R_z`: izes ·  themselves · atively · sembles · lus · ally · ance · -fashion  *(init: uable · ulary · u · using · cil)*
- `query S`:  operatives ·  potency ·  vehement ·  textile ·  retail ·  fabrication ·  primitives ·  microbes  *(init:  potency ·  primitives ·  paints ·  patrols ·  narcotics)*
- `query S_z`: /core ·  pcm ·  MODE ·  CORE ·  pod · \tnet ·  Psi ·  CPS  *(init:  powers ·  brass ·  pipes ·  forts ·  corps)*
- `query R`:  outs ·  moi ·  per ·  entirely · ath ·  themselves · iegel ·  ann  *(init: iki · aque ·  sous ·  ::= · imo)*
- `query R_z`:  moi ·  outs ·  per ·  entirely · ath ·  ann ·  themselves · iegel  *(init: iki · aque ·  sous ·  under · imo)*

**Top keys:**

-  to replace Youtube's dashboard and search engine with one⟪ modeled⟫ on a
-  not a good GM. Together they are a disaster⟪ waiting⟫ to implode
-  They view categorized groups as homogenous and privilege category⟪-confirm⟫ing information
-  looks clearly different.⏎⏎He must be from the Leader⟪ class⟫. The
-  like a thick creamy soup to celebrate Winter⏎⏎Soup⟪ time⟫.⏎In
-  on their feelings. Both live at a residential center⟪ run⟫ by a
-  funky song this one is!  Hobo Brazil⟪ kind⟫ of rev
-  terrestrial. Lilies grow from fleshy bulbs⟪ comprised⟫ of overlapping

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  for large families." Family dining has changed⟦ dram⟧  →   families." Family dining has changed⟪ dram⟫ati  (0.96, h9)
-  (monoamine oxidase)⏎Dementia⟦ par⟧  →  amine oxidase)⏎Dementia⟪ par⟫aly  (0.57, h9)
-  TV, we can make our application data⟦-m⟧  →   we can make our application data⟪-m⟫ine  (0.99, h9)
-  to pierce from the toop surface⟦ all⟧  →  ce from the toop surface⟪ all⟫ the  (0.84, h9)
-  three brightly colored petals. What sets orch⟦ids⟧  →   features and cultural needs that set⟪ them⟫ apart  (0.41, h9)
- ing information in memory as well as category⟦-confirm⟧  →   in memory as well as category⟪-confirm⟫ing  (0.56, h9)

### L14 kv5

#### L14 kv5 c80 (head h11) — work 0.060, rate 0.427 | cos(k, init)=0.33, cos(q, init)=0.82, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  ak ·  Adri ·  Gl ·  subdiv ·  suk ·  evac ·  Arn ·  succ  *(init:  Al · Al ·  Ad · En ·  En)*
- `key S_z`:  Adri · .Br ·  refl · ogl · /gl ·  resp · (resp · /exp  *(init:  א · א ·  ا ·  Ad ·  Ange)*
- `key R`: ulators · per · ri ·  Dou · PIC · ONA · pp · Evt  *(init: ponential · istrator · /dis ·  sorts · /ex)*
- `key R_z`: PIC ·  Dou · ulators · ONA · Evt · ence ·  dou · ulated  *(init: /ex · ponential ·  Abe · planation · uator)*
- `query S`:  freaking ·  badass ·  abound ·  looming ·  somehow ·  rampant ·  supposedly ·  allegedly  *(init:  freaking ·  looming ·  purely ·  abound ·  petty)*
- `query S_z`:  Pune ·  Silicone ·  silicone ·  Ebony ·  dehydration ·  Rhino ·  Unicorn ·  Ciudad  *(init:  sui ·  pouvoir ·  socio · dbus ·  spinal)*
- `query R`: ++++++++ · structors · ponent ·  chick · OutOf ·  non · рг · oure  *(init: ++++++++ · ponent · structors ·  optical · ajaran)*
- `query R_z`: ++++++++ · structors · ponent ·  non ·  chick ·  conc · OutOf ·  ann  *(init: ++++++++ · ****\n · ponent ·  optical ·  industrial)*

**Top keys:**

-  "Tru Society" and their clothing line "⟪Auf⟫stand".
- .g. blocksMap, datanodeMap,⟪ leases⟫, needed
-  of visitors in return for attracting your attention vaguely (⟪ok⟫, if
-  year’s Master of Man, hence the similar title⟪.sm⟫oke⏎⏎
- # is primeau, colton orr,⟪ ex⟫elby
-  Vitamins⏎    The Group for those Using,⟪ Ab⟫using and
-  but there are also other open source alternatives, like⟪ im⟫apsync
-  challenged. Remi (Vincent-Guillaume⟪ Ot⟫is)

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  oblige snowflakes inside your home⟦.⟧  →   however less kept up with.⟪ Rec⟫ollect  (0.27, h11)
-  if you are pregnant or breast-feeding⟦,⟧  →   see how you get on with⟪ par⟫acet  (0.26, h11)
- -governmental agencies.⏎⏎And if they aren⟦'t⟧  →   the league will transform them into⟪ quasi⟫-government  (0.65, h11)
-  such volume through blockchain technology.⏎⏎To see⟦,⟧  →  wood.⏎⏎⏎2. What is⟪ Pre⟫search  (0.33, h11)
-  birthday. She still talks about the gym⟦ and⟧  →   of my personal favs),⟪ tr⟫ampoline  (0.31, h11)
- , they were able to build 30⟦ in⟧  →  Trip first started building stores in⟪ St⟫.  (0.35, h11)

#### L14 kv5 c37 (head h10) — work 0.031, rate 0.411 | cos(k, init)=0.55, cos(q, init)=0.92, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`: Thr · .Ap · amu · şi · ، ·  Bootstrap ·  أ · Bootstrap  *(init: qp · ि ·  xc ·  xn · mn)*
- `key S_z`: ]¦[ · amu · şi · ``, · @[ · nika · ้ ·  >>=  *(init:  xn ·  xc ·  xu · ि · frm)*
- `key R`: 1 · 25 · 3 · 5 · 8 · 50 · 6 · 9  *(init: 1 · 3 · 2 · 4 · 5)*
- `key R_z`: 25 · 50 · 18 · 1 · 8 · 9 · 6 · 7  *(init: 1 · 3 · 4 · 2 · 5)*
- `query S`:  vs ·  Jr ·  glor ·  ie ·  stagn ·  lol ·  Capt ·  ppl  *(init: \tv ·  vs ·  St · .v ·  inv)*
- `query S_z`:  Jan ·  Ft ·  vol ·  zh ·  vs ·  nov ·  Gov ·  Insp  *(init:  Ft ·  Jan ·  Gov ·  vol ·  adj)*
- `query R`: ½ · .X · .x · ¼ · .xx · . · ., · ./  *(init: ½ · .x · ¼ · .X · .)*
- `query R_z`: ½ · .x · .X · ¼ · ., · . · .xx · ./  *(init: ½ · .x · . · ¼ · .X)*

**Top keys:**

- ceptions of unknown cause" is a better term.⟪ ⟫1.⏎
-  and it helps that they've known each other for⟪ ⟫11 years
- empniak and van ryn. Thats⟪ ⟫10 pieces
-  and insurance. However, labor times would decrease to⟪ ⟫20 %
- .⏎⏎Females lay 100–300 eggs,⟪ ⟫4–
- ian people, one person at a time, through⟪ ⟫1)
-  Issue⏎⏎⏎Page 29 of 75⏎⏎2⟪ ⟫8 •
-  Kailash let loose a belch (at⟪ ⟫3:

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of up to 114 mm (⟦4⟧  →   a wingspan of up to⟪ ⟫114  (0.99, h10)
-  will be the longest in Colombia at ⟦3⟧  →   regional hub for operations. On⟪ ⟫14  (0.34, h10)
-  ranges from 1.1 to ⟦1⟧  →   from 1.1 to⟪ ⟫1  (0.28, h10)
-  • Fix Version/s: 0.⟦14⟧  →   2. HADOOP⟪-⟫126  (0.78, h10)
-  four nits to pick:⏎⏎  ⟦1⟧  →   nits to pick:⏎⏎ ⟪ ⟫1  (0.42, h10)
- dard IMAP library.⏎⏎  ⟦1⟧  →   any other client too.⏎⏎ ⟪ ⟫1  (0.44, h10)

#### L14 kv5 c79 (head h10) — work 0.022, rate 0.449 | cos(k, init)=0.53, cos(q, init)=0.75, cos(k, q)=+0.34

**Lens reads (trained; init in parentheses):**

- `key S`:  Czech ·  🙂\n\n ·  :]\n ·  {\n\n\n ·  Kah · .\n\n\n\n\n\n\n\n\n\n · ("""\n ·  Hamm  *(init:  }},\n ·  {}\n\n · "]]\n · "]))\n · )")\n\n)*
- `key S_z`: ("""\n ·  "":\n ·  {\n\n\n ·  :]\n · .Timestamp ·  Borough ·  Czech ·  [("  *(init: .*;\n\n ·  »\n\n ·  }},\n · ¦\n ·  }}\n\n)*
- `key R`:     · at · NESS · ule · äng ·  nutshell · éré · ``  *(init: This · The · Within · at · gree)*
- `key R_z`:     · at · getConfig · ule ·  Merr · äng ·  ************************ · ."""  *(init: This · The · When · If · With)*
- `query S`:  crunchy ·  glamorous ·  Downtown ·  crappy ·  stainless ·  crowdfunding ·  Dubai ·  sparkle  *(init:  Coll · _cr · _coll ·  Cro · _crypto)*
- `query S_z`:  Freder ·  Marcel ·  Deutsche ·  Mehr ·  Rodrig · führ ·  CFG ·  Croatia  *(init:  Mehr ·  Freder ·  zd ·  Rodr ·  zw)*
- `query R`: ...] ·  Term · ...]\n\n ·  sens · ...\n\n\n ·  ...)\n ·  [...] ·  ...\r\n  *(init:  graves ·  River ·  glob ·  inline ·  nurs)*
- `query R_z`:  sens ·  cont ·  Term ·  valid · -force ·  protocol ·  concat ·  simp  *(init:  verse ·  concat ·  graves ·  nurs ·  selectable)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  evolving into informed, innovative, and insightful decision-making⟪.⏎⏎⟫For those
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
-  to ever learn about it, it would be chaos⟪.⏎⟫      However
- August 3, 2013) - News⟪ -⏎⟫Switch Lights

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  than a couple of days at a time⟦.⏎⏎⟧  →   couple of days at a time⟪.⏎⏎⟫On  (0.70, h10)
-  you need, at what frequency.⏎⏎share⟦¦⟧  →  14⏎⏎1 Answer 1⟪⏎⏎⟫You  (0.13, h10)
-  at⏎⏎About Martell Brothers Studios⏎⟦Mart⟧  →   Project to Make Better Youtube Layout⟪⏎⏎⏎⟫Austin  (0.55, h10)
-   • Melissa ♥ Dog Lover ♥ Martin⟦⏎⟧  →   by Diana Gabaldon Online⟪⏎⏎⏎⏎⟫Title  (0.16, h10)
-  term.”⏎⏎He touted a career in the⟦ Res⟧  →  000 to take military training course⟪⏎⏎⟫With  (0.63, h10)
-  US soldiers of the Task Force ‘New⟦ Hor⟧  →   Oct / Nov 2009⟪⏎⏎⟫Pin  (0.47, h10)

#### L14 kv5 c58 (head h11) — work 0.019, rate 0.465 | cos(k, init)=0.52, cos(q, init)=0.63, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`: Ak · Joseph ·  Ak ·  Joseph · Joe ·  EB · _E · Bean  *(init: Ba · .BigInteger ·  Av ·  Ba · _PY)*
- `key S_z`: Bean · Joseph ·  Beck ·  Joseph · Ak ·  EB ·  CAM · _E  *(init: .BigInteger ·  Baum ·  Astro · YELLOW ·  FAA)*
- `key R`: ’s · ita · /K · ´s · &# ·  versus · /L · ES  *(init: beth · ovo · town ·  Erect · etes)*
- `key R_z`: /K ·  desde · -K · JS · AMES · ita · /J · /L  *(init: beth · ')-> · ovo · aviours ·  Erect)*
- `query S`:  freaking ·  abound ·  squarely ·  rampant ·  eclectic ·  ironically ·  supposedly ·  wholly  *(init:  freaking ·  hopefully ·  supposedly ·  understandably ·  unfortunately)*
- `query S_z`:  Foster ·  settling ·  radiant ·  respectful ·  responsibly ·  affili ·  refine ·  secretive  *(init: connecting ·  interviewing ·  interviewed ·  giveaways ·  disrespectful)*
- `query R`: abe · 【 ·  Eli ·  […]\n\n ·  Chef · _align ·  Hughes · nell  *(init: abe · 【 · ———— ·  both · ather)*
- `query R_z`: abe ·  Eli ·  Chef ·  Hughes ·  events · _align · nell · .eng  *(init: 【 · abe · ———— · imu ·  both)*

**Top keys:**

- ⏎⏎Last quarter I pointed out the biggest difference between⟪ EA⟫ and Activ
- 3—March 2007⏎⏎⏎Escherich⟪ia⟫ coli Cluster
-  got their wish.⏎⏎No one is going to mourn⟪ Donald⟫ Sterling's
-  thats great, otherwise it looks comical - and⟪ II⟫4 is
-  Luna Moth, Megan McCarty141.jpg⏎⟪Act⟫ias l
-  continue the series on game writing on Wednesday, yet⟪ Chuck⟫ Wendig
-  why we fall for it⏎⏎Reading through Aldous⟪ H⟫uxley
- .⏎⏎"Youtube just changed their layout again," said⟪ Carey⟫. "

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .6 billion in debt and investors thanked⟦ ⟧  →   the software giant very quickly.⏎⏎⟪Activ⟫ision  (0.37, h11)
-  and costs while significantly increasing the amount of⟦ production⟧  →  . This option was undesirable to⟪ Guill⟫ermo  (0.12, h11)
-  a fan-girl point of view, Kas⟦ie⟧  →  -girl point of view, Kas⟪ie⟫ West  (0.28, h11)
-  the same amount of time. I called⟦ Ha⟧  →  ⏎⏎The Local Catch: Ha⟪ag⟫ and  (0.40, h11)
- .⏎⏎⏎One of the film’s flaws is⟦ actually⟧  →   often musical abilities), she caught⟪ Arch⟫amb  (0.19, h11)
-  satisfaction.⏎⏎This reminded me of K.⟦ K⟧  →  This reminded me of K.⟪ K⟫.  (0.18, h11)

### L14 kv6

#### L14 kv6 c73 (head h12) — work 0.046, rate 0.366 | cos(k, init)=0.44, cos(q, init)=0.85, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`: ')\r\n\r\n · ]\r\n\r\n · '\r\n\r\n · ')\n\n\n\n · ")\r\n\r\n · ()))\n\n · })\r\n\r\n · '\n\n\n\n  *(init: /\n\n\n · Description ·  illustration · (result · letion)*
- `key S_z`: "]: · 。 · $ · "}\n\n · '\r\n\r\n · \\[ · *: · $\n\n  *(init: -demo · riterion · demo · letion · reaction)*
- `key R`: Â · oretical · EMU · â · ACP · edral · –– · uated  *(init: 1 · 19 · 28 · ally · 200)*
- `key R_z`: EMU · ACP · Â · edral · –– · uated · oretical · iii  *(init: 19 · 28 · 11 · 200 · 12)*
- `query S`:  freaking ·  supposedly ·  squarely ·  openly ·  blatantly ·  Ironically ·  clums ·  oddly  *(init:  Emm ·  Đ ·  Cro ·  Ez ·  Doesn)*
- `query S_z`:  Didn ·  Osw · º ·  Ips ·  Oct · .Mock · imid ·  Doesn  *(init:  Cros ·  Emm ·  Osw · Dep ·  Clim)*
- `query R`: nt · amp · emia · tor · ogram · 1 · Â · Spoiler  *(init: amp · 1 · 2 · an · 3)*
- `query R_z`: nt · tor · ogram · Spoiler · emia · 220 · rogen · orta  *(init: amp · nt · 1 · an · 2)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
- acock, Esq. on April 29,⟪ ⟫2014
-  Individual Perception," in The Business Professor, updated September⟪ ⟫29,
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- LAN IP Address" –  Matt Jun⟦ ⟧  →   Address" –  Matt Jun⟪ ⟫4  (0.78, h12)
- . –  chrisaycock Jan⟦ ⟧  →    chrisaycock Jan⟪ ⟫15  (0.90, h12)
-  Peacock, Esq. on April⟦ ⟧  →  , Esq. on April⟪ ⟫29  (0.86, h12)
-  Martin⏎    2019-04⟦-⟧  →      2019-04⟪-⟫16  (0.37, h12)
-  part of a single genus comprising only about⟦ ⟧  →   a single genus comprising only about⟪ ⟫100  (0.92, h12)
- ash let loose a belch (at⟦ ⟧  →   loose a belch (at⟪ ⟫3  (0.68, h12)

#### L14 kv6 c120 (head h13) — work 0.032, rate 0.450 | cos(k, init)=0.54, cos(q, init)=0.74, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`: (character ·  Structure ·  outcome ·  publication ·  participant ·  listener ·  Outcome ·  transaction  *(init: \tmessage ·  message · measurement · (character ·  measurement)*
- `key S_z`: .Region · .solution · _TEAM · [item · gorithm ·  Expense · .Track · .Article  *(init: (topic · measurement · (course · message · ,time)*
- `key R`: less · -level · swith · -specific · able · lessness · -wise · -related  *(init: .googleapis · osate · matic · sto · less)*
- `key R_z`: less · -wise · -level · swith · lessness · -specific · -of · -only  *(init: .googleapis · osate · -oriented · -based · matic)*
- `query S`:  freaking ·  hopefully ·  somehow ·  supposedly ·  abound ·  basically ·  purely ·  amidst  *(init:  freaking ·  looming ·  basically ·  unfortunately ·  purely)*
- `query S_z`: そして ·  conseguir ·  akan · .multiply ·  incom · .listeners ·  geen ·  through  *(init:  civilian ·  semua ·  homemade ·  freaking ·  sebuah)*
- `query R`:  the ·  another ·  an ·  regional ·  discrete ·  a ·  both ·  pare  *(init:  technological ·  physical ·  discrete ·  regional ·  multim)*
- `query R_z`:  the ·  an ·  another ·  a ·  regional ·  these ·  both ·  discrete  *(init:  technological ·  physical ·  discrete ·  regional ·  multim)*

**Top keys:**

-  difference between these two concepts. In this analogy,⟪ activity⟫ is what
-  two into the smoldering cauldron of⟪ leaf⟫ mediocr
- esis of the etymology of śamatha and⟪ shine⟫y:⏎⏎
-  one trained to confront crime and lawless behavior?⟪ Definition⟫ of police
-  this feature may be one of the best uses of⟪ game⟫ mechanics online
-  amantadine, anti-viral drugs⏎⟪Plate⟫lets deficient
-  right to free speech at work (unless it's⟪ Section⟫ 7
-  examining the vari- ables described above in the⟪ Area⟫ arrangement.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  probably best to see how you get on⟦ with⟧  →   you take a further dose of⟪ pain⟫killer  (0.26, h13)
-  "If you don't look at things⟦ from⟧  →   saying "You must be from⟪ God⟫ because  (0.53, h13)
-  by some really bad luck, you did⟦ get⟧  →   that the risk of someone getting⟪ food⟫ poisoning  (0.49, h13)
-  my pc. (I actually haven't⟦ used⟧  →  , you can use something like⟪ goto⟫ my  (0.75, h13)
- –without an authoritative, trained presence to⟦ confront⟧  →   one trained to confront crime and⟪ law⟫less  (0.51, h13)
- atha. In the case of the Tibetan⟦,⟧  →  ymology of śamatha and⟪ shine⟫y  (0.50, h13)

#### L14 kv6 c72 (head h13) — work 0.021, rate 0.418 | cos(k, init)=0.51, cos(q, init)=0.80, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`: \tmessage ·  connection ·  Structure ·  Record · (file ·  Connection · student · Structure  *(init:  agent ·  Agent ·  animation ·  vehicle · Agent)*
- `key S_z`: .file · cycle · ,label · Line · \tmessage · _record · $file · record  *(init:  agent · Agent · (agent ·  Agent ·  Member)*
- `key R`: 's · ’s · (s · `s · less · sto · mate · mates  *(init: 's · ’s · (s · (es ·  population)*
- `key R_z`: (s · 's · less · `s · ’s · mate · sto · mates  *(init: 's · ’s · (s · /service ·  population)*
- `query S`:  freaking ·  scary ·  questionable ·  crappy ·  looming ·  murky ·  grocery ·  entire  *(init:  freaking ·  scary ·  crappy ·  HUGE ·  goofy)*
- `query S_z`: (the · ,the · \tthe · /the · icago · (The · -The · legal  *(init: (the · \tthe ·  toxic ·  youngest ·  mating)*
- `query R`:  kingdom ·  system ·  universe ·  body ·  organism ·  sistem ·  framework ·  programme  *(init:  organism ·  universe ·  system ·  site ·  regime)*
- `query R_z`:  kingdom ·  system ·  body ·  universe ·  organism ·  framework ·  sistem ·  corpus  *(init:  organism ·  universe ·  system ·  site ·  regime)*

**Top keys:**

-  dashboard and search engine with one modeled on a television⟪ guide⟫ timeline.
-  looked like smoke from around the room flowed toward the⟪ column⟫ to be
-  government entity, but the NFL isn't, the⟪ team⟫ isn't
-  PFGE were more epidemiologically meaningful than the original⟪ cluster⟫ remains unclear
- 8, American President Truman extended recognition to the new⟪ state⟫, the
-  Isoflavones and Vitamins⏎    The⟪ Group⟫ for those
-  well as today’s operation.’⏎⏎Walking while checking the⟪ map⟫ for ten
-  record in the National League. People have blamed the⟪ team⟫'s poor

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- anium. However, the inner surface of⟦ the⟧  →   of a brain injury⏎⏎The⟪ brain⟫ is  (0.10, h13)
-  that if I was wiring my⟦ tiny⟧  →   initially assumed my tiny⟪ house⟫ would  (0.20, h13)
-  Harry S. Truman extended recognition to the⟦ new⟧  →   Truman extended recognition to the new⟪ state⟫,  (0.86, h13)
-  its invisible interior, the presence of a⟦ black⟧  →  ⏎⏎Black Hole⏎⏎A black⟪ hole⟫ is  (0.42, h13)
- -mindedness and overprotectiveness. Around⟦ the⟧  →   of the choir and the residential⟪ home⟫ to  (0.25, h13)
-  for a stadium nor favorable tax treatment for⟦ the⟧  →   the NFL isn't, the⟪ team⟫ isn  (0.43, h13)

#### L14 kv6 c41 (head h13) — work 0.019, rate 0.445 | cos(k, init)=0.66, cos(q, init)=0.76, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  registration · target ·  journey · Target ·  Stream ·  Target ·  launched · Story  *(init:  Field ·  field · Field ·  Keller · Market)*
- `key S_z`: Target · search · solver · target ·  registration · Registration · domains · .search  *(init:  Markets · armacy · Market ·  Engines · TEAM)*
- `key R`: (ed · /use · /display · uate · lessly · fully · [d · /render  *(init: uate · /display ·  them · /remove · ivate)*
- `key R_z`: (ed · /use · /display · uate · /render · [d · /upload · /remove  *(init: uate · /display · /remove · ulate · /print)*
- `query S`:  understandably ·  people ·  basically ·  officially ·  mainly ·  supposedly ·  allegedly ·  folks  *(init: People ·  people ·  guys ·  People ·  YOU)*
- `query S_z`: idea ·  Company · (Property · (_) · People · _self · .bean ·  company  *(init: idea · People ·  estoy · Were ·  você)*
- `query R`:  suck ·  put ·  actually ·  sniff ·  spread ·  deline ·  read ·  audition  *(init:  put ·  reap ·  audition ·  re ·  actually)*
- `query R_z`:  actually ·  put ·  suck ·  spread ·  read ·  deline ·  sniff ·  portrayed  *(init:  put ·  actually ·  reap ·  harvest ·  read)*

**Top keys:**

-  story and got to talk to John, who enthusiastically⟪ launched⟫ into a
-  little leprachaunish, Kuldip⟪ launched⟫ into J
-  there, so there is no problem even if I⟪ head⟫butt her
-  problem with other apps like this is the developers will⟪ model⟫ the look
-  a somewhat more active LinkedIn user and have in turn⟪ racked⟫ up quite
-  sustainable life. Many people who want to go tiny⟪ dream⟫ of living
-  home at night. You call the police.⏎⏎We⟪ turn⟫ to police
-  ways to grow into a man that don't involve⟪ laying⟫ the body

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  books you refuse to read?⏎I'll⟦ never⟧  →   any popular books you refuse to⟪ read⟫?⏎  (0.21, h13)
-  as probably the most ideal choice where you⟦ can⟧  →   for certain stores where you can⟪ track⟫ down  (0.39, h13)
- File() and closeFile() still needs⟦ to⟧  →  Block() does not need to⟪ hold⟫ the  (0.70, h13)
-  modern methods of communication, it is possible⟦ to⟧  →  . It was thereby possible to⟪ subject⟫ them  (0.42, h13)
- belly of LinkedIn. The easiest way⟦ to⟧  →   that may people are trying to⟪ game⟫ the  (0.63, h13)
- ant suit in the locker room.⏎When⟦ I⟧  →   members into their clubs.⏎⏎I⟪ change⟫ my  (0.17, h13)

### L14 kv7

#### L14 kv7 c34 (head h15) — work 0.084, rate 0.405 | cos(k, init)=0.57, cos(q, init)=0.95, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  😉\n\n · ~\n\n · .")\r\n · .*\n\n · —\n\n · ._\n\n ·  ;)\n\n · \u200b\n\n  *(init: ?>\n\n · ."""\n\n · ."\r\n · ."""\n · **\n\n)*
- `key S_z`: .")\r\n · —\n\n · .*\n\n · .")]\n ·  >\n\n · .*\n · ._\n\n · .*;\n\n  *(init:  ?>\n\n · •\n\n · ++)\n · ♪\n\n · >";\n\n)*
- `key R`: \xa0 · \xa0\n · Â · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \u200b\n\n · `` · \xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0  *(init:     · The · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · What · \xa0\xa0\xa0\xa0\xa0\xa0\xa0)*
- `key R_z`: Originally ·     · Â · drop · \u200b\n\n · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · The · Those  *(init:     · What · The · If · How)*
- `query S`:  stuff ·  abound ·  nowadays ·  somehow ·  itself ·  priceless ·  hopefully ·  merely  *(init:  stuff ·  priceless ·  nasty ·  itself ·  somehow)*
- `query S_z`: 造 ·  mover · _mem ·  Mouth · _print · 户 ·  serves · .copy  *(init:  mover · 造 ·  cares ·  movers ·  sund)*
- `query R`: \n · \n\n · \r\n · \n\n\n · \n\n\n\n · "\n · \n    \n · '\n  *(init: \n · \n\n · \r\n · \n\n\n · \n\n\n\n)*
- `query R_z`: \n · \n\n · \r\n · \n\n\n · \n\n\n\n · "\n · '\n · \n    \n  *(init: \n · \n\n · \n\n\n\n · \r\n · \n\n\n)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •
- 's do it!' and then it happened". ⟪⏎⏎⟫Two guys
-  together, so don't let this article discourage you⟪!⏎⏎⟫So You
- ⏎⏎Powerd by University at Albany, SUNY⟪⏎⟫Site Menu
-  Free Speech, and Other Things People Don't Get⟪⏎⏎⟫By William

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of Living in a Solar-Powered Tiny⟦ House⟧  →  't let this article discourage you⟪!⏎⏎⟫So  (0.34, h15)
-  15 '13 at 12:⟦42⟧  →   the 2-minute tour ×⟪⏎⏎⟫In  (0.32, h15)
- 8” when fully extended.⏎⏎IKEA⟦ fun⟧  →  Simple Adjustable Standing Desk⟪⏎⏎⟫The  (0.27, h15)
-  be that person they look up to".⟦ ⟧  →   and then it happened". ⟪⏎⏎⟫Two  (0.65, h15)
-  major for sure.⏎⏎3. Hobo⟦ Brazil⟧  →   @ 6:12 am⟪⏎⏎⏎⟫Track  (0.17, h15)
-  sport or strenuous activity in addition to⟦ work⟧  →   Nutrients⏎⏎Calculate Your BMI⟪⏎⏎⟫DI  (0.11, h15)

#### L14 kv7 c120 (head h14) — work 0.033, rate 0.428 | cos(k, init)=0.54, cos(q, init)=0.81, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`: Phoenix · .Virtual · Poly ·  Polymer ·  Plastic · Football · Facebook · Analy  *(init:  elf · Florida ·  Oracle ·  Elves ·  blackjack)*
- `key S_z`: .Virtual · Poly · POL · CUSTOM · Phoenix · Atomic · .Import · ACCOUNT  *(init:  firefox ·  ELF ·  blackjack ·  Elves ·  flatten)*
- `key R`:  ® · ’s · ´s · -L · /L · /M · /N · /G  *(init:  mismo · pedia · rames · /OR ·  mur)*
- `key R_z`:  ® · -L · ´s · -Al · /L · /M · /N · -G  *(init:  mur · _ENCODING · _OK ·  mismo · _RO)*
- `query S`:  freaking ·  mainly ·  wholly ·  downright ·  questionable ·  totally ·  basically ·  hopefully  *(init:  freaking ·  questionable ·  supposedly ·  hopefully ·  allegedly)*
- `query S_z`:  qualifying ·  bonded ·  of · -alone ·  promo ·  builtin ·  original ·  fluoride  *(init:  hairstyle ·  nominate ·  misconception ·  controversy · pause)*
- `query R`: raft · opyright · %" · (Config ·  these · _align · mont · ét  *(init: 中国 · ———— · puts · .facebook ·  the)*
- `query R_z`: (Config · raft ·  these ·  Python · opyright · %" ·  Lawrence · (torch  *(init: puts · 中国 · imu ·  Python · gis)*

**Top keys:**

-  song that IS tied to the series and is about⟪ Rock⟫ Lee (
- .)⏎⏎This is mostly a smartass way of saying⟪ Kid⟫ Taylor got
-  get very bad for the software giant very quickly.⏎⏎⟪Activ⟫ision,
-  launch of their Indiegogo project for "⟪Mart⟫ell TV
- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
-  earn cryptocurrencies, firewood.⏎⏎⏎2. What is⟪ Pre⟫search?⏎⏎
-  Luna Moth, Megan McCarty141.jpg⏎⟪Act⟫ias l
-  the replicas. The media itself is in bed with⟪ Leaf⟫ organization,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Bobby Kotick ponied up huge money⟦ to⟧  →   the software giant very quickly.⏎⏎⟪Activ⟫ision  (0.13, h14)
-  and costs while significantly increasing the amount of⟦ production⟧  →   being acquired by a larger company⟪.G⟫u  (0.19, h14)
-  introduce changes to global searches online.⏎⏎The⟦ creation⟧  →  wood.⏎⏎⏎2. What is⟪ Pre⟫search  (0.41, h14)
-  he was, was a display of not⟦ knowing⟧  →   he was giving the boots to⟪ Leaf⟫ brass  (0.18, h14)
-  no doubt that may people are trying to⟦ game⟧  →   way to appreciate the value of⟪ End⟫orse  (0.39, h14)
-  less cliche, it's going to⟦ be⟧  →   a smartass way of saying⟪ Kid⟫ Taylor  (0.55, h14)

#### L14 kv7 c90 (head h15) — work 0.029, rate 0.430 | cos(k, init)=0.39, cos(q, init)=0.90, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  role ·  Role ·  topic ·  task ·  today ·  tasks ·  setup ·  topics  *(init: Robin ·  Robin · RON · 88 · 438)*
- `key S_z`: anness · -topic · -setup · _score · _title · OTION · cout · .task  *(init: Robin ·  Robin · RON · mony · ponsive)*
- `key R`: .\n\n · .\n · angled · Untitled · NESS · &# · thon · ©  *(init: ness · NESS · ly · itous · elmet)*
- `key R_z`: .\n\n · .\n · esy · ¿ · esty · Untitled · ми · angled  *(init: itous ·  because ·  due · ness · NESS)*
- `query S`: /) · ...) ·  :) · …) ·  (?) ·  ;) · +) · ,,,  *(init: …) · /) · ...) ·  …. ·  :))*
- `query S_z`: ¦. · ...) · /) · >). · 】, · __) · -) · __).  *(init: ¦. · ...) · 】, · ,. · __))*
- `query R`: \xa0\n · \xa0\xa0 · \xa0 · \u200b\n\n · \xa0\xa0\xa0 · \ufeff\n\n · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0\xa0\xa0  *(init: \xa0\n · \xa0\xa0 · \xa0 · \xa0\xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0)*
- `query R_z`: \xa0\n · \ufeff\n\n · \u200b\n\n · -\n\n ·  :)\n\n · \xa0\xa0\xa0 · \xa0\xa0 · -\n  *(init: \xa0\n · \xa0\xa0 · \u200b\n\n · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0\xa0)*

**Top keys:**

- . But, it doesn’t have to be this⟪ way⟫! With
-  that’s all you need⏎To make it all⟪ right⟫.⏎⏎Sh
-  and yet another wake up call to do something about⟪ it⟫.⏎⏎We
- ing himself for greatness and he isn't stopping anytime⟪ soon⟫. "
- 't recognize what He's doing in the here and⟪ now⟫." Essentially
-  winter means not letting mismatched socks get in the⟪ way⟫.⏎⏎W
-  features and cultural needs that set them apart from each⟪ other⟫ and from
-  that solar power isn't as simple as you might⟪ think⟫.⏎⏎Because

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  "Canadian soil" once and for all⟦?⟧  →  Canadian soil" once and for⟪ all⟫?  (0.57, h15)
-  He's doing in the here and now⟦."⟧  →  's doing in the here and⟪ now⟫."  (0.61, h15)
-  largest collection of heat mortality figures to date⟦.⟧  →   up call to do something about⟪ it⟫.⏎⏎  (0.47, h15)
-  left field (when Ramirez leaves next year⟦)⟧  →  ung Hu would be better right⟪ now⟫.⏎⏎  (0.42, h15)
-  its the default behavior for IMAP account⟦)⟧  →   default behavior for IMAP account⟪)⟫ Once  (0.75, h15)
-  contains proper references for that claim against Gandhi⟦.⟧  →   standards. And past is irrelevant⟪ anyway⟫ to  (0.32, h15)

#### L14 kv7 c25 (head h14) — work 0.025, rate 0.511 | cos(k, init)=0.33, cos(q, init)=0.61, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  O · -U ·  Ung ·  Hod ·  U ·  sut ·  Bij · :E  *(init:  H · H ·  G · >G · >H)*
- `key S_z`: UPI ·  FU · _BGR · FU ·  Ung · [U ·  Bij ·  IList  *(init: >G ·  G ·  H · G · :H)*
- `key R`: igg · oley · ippo · ODB · éré · ixel ·  whole · igner  *(init: IVE · itter · ive · OME · -wave)*
- `key R_z`: ODB · /Sub · oley · igg · ippo · GI · éré ·  "=  *(init: -wave · IVE · .O ·  wave · itter)*
- `query S`:  abound ·  supposedly ·  somehow ·  petty ·  freaking ·  purely ·  rampant ·  blatant  *(init:  petty ·  freaking ·  aka ·  amongst ·  Mama)*
- `query S_z`:  Chung ·  Leakage ·  Shall ·  cervical ·  Tran ·  NodeList ·  percussion ·  Burlington  *(init:  Papa ·  ozone ·  Ashton ·  vero ·  VIA)*
- `query R`: ajaran ·  Indeed · ijo ·  gossip · "-- · \\xa · DoubleClick · –\n\n  *(init: "crypto · phet · -----\n ·  slightest · ayah)*
- `query R_z`: IntArray · ijo · "-- ·  intra · ajaran ·  gossip · –\n\n · ored  *(init: "crypto · phet ·  slightest · -----\n ·  diz)*

**Top keys:**

-  not going to get any better anytime soon.⏎⏎V⟪esa⟫ is a
-  Hypothyroidism⏎Drug intoxications⏎F⟪olic⟫ acid/B
-  LinkedIn.⏎⏎The best way to appreciate the value of⟪ End⟫orsements
- ival and Chest Lift surgery. In most females,⟪ G⟫ynecom
- !"⏎I call after her before returning my attention to⟪ H⟫aze.⏎⏎
-  It can have can have long term consequences.⏎⏎An⟪oxic⟫ brain injury
-  devices like the radio and the loud-speaker,⟪ eighty⟫ million people
- I change my clothes, and I head towards F⟪ure⟫ai Park

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ella” by a long shot.⏎⏎2⟦.⟧  →   Lee⏎  2.⟪ O⟫ton  (0.34, h14)
-  delivery has left the bowler's hand⟦.⟧  →   leprachaunish,⟪ K⟫uld  (0.45, h14)
-  term consequences.⏎⏎Anoxic brain injury⏎⏎⟦An⟧  →   have long term consequences.⏎⏎An⟪oxic⟫ brain  (0.73, h14)
-  at 12:42⏎never heard⟦ of⟧  →   this answer⏎Backtesting and⟪ Back⟫C  (0.26, h14)
-  released at the start of the menstrual cycle⟦;⟧  →  imulating hormone) followed by⟪ LH⟫ (  (0.19, h14)
-  14:7 reads: " ...⟦ and⟧  →   upcoming burial; in response,⟪ His⟫ disciple  (0.26, h14)

