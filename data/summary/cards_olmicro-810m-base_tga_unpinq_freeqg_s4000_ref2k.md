# Stage 4 Unit Cards: allenai/olmicro-810m-base — `tga_unpinq_freeqg_s4000_ref2k`

Frozen pre-norm SiLU DGA (NoPE), 64 held-out DCLM docs. Each featured unit shows its S-lens & R-lens weight reads (trained vs. ICA init, with cosines in the residual metric), its top key firings `⟪ ⟫`, and its top attention events `⟦query⟧ → ⟪key⟫`.

## Per-layer population summary (student forward pass)

| layer | firing rate (z > b) | key PR | work PR |
|---|---:|---:|---:|
| L4 | 0.495 | 16.8 | 24.5 |
| L9 | 0.491 | 17.0 | 22.6 |
| L14 | 0.493 | 18.0 | 24.6 |

## Featured units (top by work share per KV head)

### L4 kv0

#### L4 kv0 c127 (head h1) — work 0.021, rate 0.425 | cos(k, init)=-0.02, cos(q, init)=-0.02, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  the ·  a · The ·  The · …the ·  an · the ·  THE  *(init: 25 ·  gender ·  Gender · \ttable · 47)*
- `key S_z`: , · . · ][/ · > ·         · use ·     · "",  *(init:  testcase · \ttable ·  Gender · .dtype ·  Garland)*
- `key R`: -) · fits · indsight · infos ·  undis · irling ·  foreseeable ·  fabulous  *(init: ian · worker · ean · workers ·  bondage)*
- `key R_z`: fits ·  undis ·  half · private · indsight · ！」 · \tinfo ·  nothing  *(init: worker · workers ·  bondage ·  worker · min)*
- `query S`:  understandably ·  bleak ·  innovate ·  mundane ·  believable ·  admittedly ·  strangely ·  academia  *(init: ...\n\n\n ·  Algeria · \n    \n\n · 25 · rays)*
- `query S_z`:  admittedly ·  mundane ·  academia ·  believable ·  understandably ·  experimented ·  ember ·  bullied  *(init: .dk · jadi · _generate · thed · heid)*
- `query R`: auce · .si · roke · anos · cape · (te · (ib ·  poll  *(init: ield ·  labour ·  accommodations · reet · -Col)*
- `query R_z`: .“ · (te · Operand · (clone ·  avenues · (sv ·  tomato · (ib  *(init:  accommodations · (mat ·  labour · ield · EC)*

**Top keys:**

- . "You don't understand do you? And⟪ the⟫ world isn
-  up huge money to assist with the liberation, and⟪ the⟫ company raised
-  the contents of the data structure that it protects.⟪ The⟫ global FS
-  do some construction.⏎⏎Attaching top to bottom⏎⏎⟪The⟫ tricky bit
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  in Atlanta and only two in St. Louis.⟪ The⟫ different counties
-  US is negotiating for a military base. Meanwhile,⟪ the⟫ US has
-  and go over and talk and what not, in⟪ the⟫ middle of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  great at making user interfaces. I've⟦ been⟧  →   making user interfaces. I've⟪ been⟫ using  (0.42, h1)
-  thing," he adds. "What we⟦'re⟧  →   he adds. "What we⟪'re⟫ trying  (0.55, h1)
-  keep her head down. At least there⟦ was⟧  →   head down. At least there⟪ was⟫ no  (0.49, h1)
-  namenode performance. There are quite⟦ a⟧  →  ode performance. There are quite⟪ a⟫ few  (0.45, h1)
-  against suspects, wishing to avoid problems or⟦ a⟧  →  , wishing to avoid problems or⟪ a⟫ return  (0.58, h1)
-  rooftop is so exhausted and you donor have⟦ the⟧  →   so exhausted and you donor have⟪ the⟫ means  (0.67, h1)

#### L4 kv0 c84 (head h1) — work 0.016, rate 0.424 | cos(k, init)=0.41, cos(q, init)=0.60, cos(k, q)=+0.39

**Lens reads (trained; init in parentheses):**

- `key S`:  Links · FIXME ·  esta ·  webpage ·  btw · ---</ ·  blog · EDIT  *(init: ?>\n\n · _svg ·  Worm · ;"></ · })\n\n\n)*
- `key S_z`:  Links · ---</ · FIXME · EDIT ·  esta · #region · _blog · .getElementById  *(init: ;"></ · puties · ~= · _svg · blings)*
- `key R`: :\n\n\n · ...\n\n\n · quote · \n\n\n\n\n\n\n · ol ·  spoilers · urls · relude  *(init:  Teen ·  badges · RID ·  inspiration · tes)*
- `key R_z`: <\n · 918 ·  BOARD · quoted ·  shortly ·  Proposition · cription ·  Es  *(init:  Teen ·  badges ·  URLs ·  inspiration · RID)*
- `query S`:  blog ·  discussion ·  yesterday ·  today · (s · 02 ·  Possible ·  tutorial  *(init:  blog ·  repost ·  article ·  Artikel · -()*
- `query S_z`:  Artikel ·  <! · (dot ·  isl · /thread · ------------------------------------------------ · ---------------- · malink  *(init:  Artikel · MainThread · -( ·  artikel ·  repost)*
- `query R`:  pages ·  Page · -board · Pages · eds · ingo ·  Pages · policy  *(init:  Comments ·  Contributor · /thread ·  reprint ·  repost)*
- `query R_z`: .board ·  Page ·  pages · -page ·  BOARD · Board · Pages ·  discusses  *(init:  Comments · -comments ·  Contributor · /thread ·  Compilation)*

**Top keys:**

-  Aoitenshi⏎⏎« Prev Chapter ¦ Main⟪ Page⟫⏎⏎Chapter
-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
- le Leaf Hell⏎⏎12,202pages on⏎⟪this⟫ wiki⏎
- ⏎⏎⏎  • Nichole (DirrtyH⟪)⏎⟫    
-  has a challenge out to which I actually want to⟪ post⟫ a response
-  University at Albany, SUNY⏎Site Menu �⟪�⟫⏎⏎Cr
- this wiki⏎Add New Page⏎Add New Page⟪ Talk⟫0⏎⏎⏎
-  Closed⏎    • Priority: Major⏎    •⟪ Resolution⟫: Fixed

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you need, at what frequency.⏎⏎share⟦¦⟧  →  ing/⏎⏎Other suggestions?⏎⏎share⟪¦⟫im  (0.40, h1)
-  simply allow RDC connections locally.⏎⏎share⟦¦⟧  →  .⏎⏎Thanks in advanced!!⏎⏎share⟪¦⟫im  (0.31, h1)
- , you'll find more options.⏎⏎share⟦¦⟧  →   without any data loss.⏎⏎share⟪¦⟫im  (0.46, h1)
-  you, Indian Idol!⏎⏎⏎megan said⟦...⏎⏎⟧  →   Indian Idol!⏎⏎⏎megan said⟪...⏎⏎⟫i  (0.80, h1)
- enshi⏎⏎« Prev Chapter ¦ Main⟦ Page⟧  →  ⏎⏎« Prev Chapter ¦ Main⟪ Page⟫⏎⏎  (0.89, h1)
-  this page. I've reposted it⟦ below⟧  →  . I've reposted it⟪ below⟫.⏎⏎  (0.83, h1)

#### L4 kv0 c21 (head h1) — work 0.015, rate 0.501 | cos(k, init)=-0.15, cos(q, init)=0.39, cos(k, q)=+0.46

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably ·  celebr ·  anywhere ·  consequently ·  desperately ·  experimentation · status ·  predominantly  *(init: .isEmpty ·  syll · _templates · .getTag ·  halftime)*
- `key S_z`:  celebr · iscrim · status · _near · xmlns · _since · (QtGui · erca  *(init:  xsi ·  syll · .isEmpty ·  halftime · _templates)*
- `key R`: iddleware · vary · atrice · lette · stra · icorn · iego · lett  *(init:  themselves ·  herself · untas ·  received · her)*
- `key R_z`:  Encore · vary · uje · /{ · iego · xxxxxxxx · _ns ·  debe  *(init:  received ·  receive ·  themselves · something ·  herself)*
- `query S`: 894 · _SC · ertest · 540 · dcc · =query · UTES · ceeded  *(init: """\r\n\r\n · --------------------------------------------------------------------------\n · ataires · """\n\n · /\n\n\n)*
- `query S_z`: ertest · UTES · =query · 540 · ='# · 894 · _SC · ceeded  *(init: ataires · ythe · --------------------------------------------------------------------------\n · øy · ulado)*
- `query R`: Than · аст · UDA · ceph · igit · stuff ·  Than · inters  *(init: PIO · ean · mor · ucz · inois)*
- `query R_z`: Than · buff ·                                                                                                 · ERNEL ·  Lotto ·  THAN ·                                   · stuff  *(init: untary · PIO ·  harb · .nl · ucz)*

**Top keys:**

-  to break into your house. Immediately you call the⟪ police⟫.⏎⏎You
-  Head office is in USA. I need to connect⟪ to⟫ a Server
-  tell you why Indian Idol is becoming such a compelling⟪ show⟫. Yes
- ⏎⏎Information on the use of egg whites in cocktail⟪ recipes⟫⏎⏎Raw
- All subfolders) from one imap server to another⟪ ,⟫ without any
-  Mexico was the ideal location for Guillermo’s Furniture⟪ Store⟫ to thrive
- 18 September, the US has reorganised its⟪ military⟫ infrastructure in
-  of Crimes Against Tourists⏎⏎This guide addresses tourist⟪ crime⟫, beginning

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , “it expects what never was and⟦ never⟧  →  , “it expects what never⟪ was⟫ and  (0.52, h1)
-  Server.⏎⏎Thanks in advanced!!⏎⏎share¦⟦im⟧  →  Thanks in advanced!!⏎⏎share¦⟪im⟫prove  (0.65, h1)
- Status : Available For Download⏎Last checked⟦ :⟧  →   : Available For Download⏎Last⟪ checked⟫ :  (0.45, h1)
-  should slide off like water off a duck⟦'s⟧  →   slide off like water off a⟪ duck⟫'s  (0.74, h1)
-  is a complex process—part science,⟦ part⟧  →   complex process—part science,⟪ part⟫ art  (0.81, h1)
-  , without any data loss.⏎⏎share¦⟦im⟧  →   any data loss.⏎⏎share¦⟪im⟫prove  (0.73, h1)

#### L4 kv0 c108 (head h1) — work 0.015, rate 0.454 | cos(k, init)=0.39, cos(q, init)=0.59, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`: _terminal ·  Barn · _extraction ·  Alpine ·  overlays ·  carpet ·  cooperative ·  Trainer  *(init:  parfait ·  dri ·  HDF ·  garg ·  Perf)*
- `key S_z`: _extraction · _terminal ·  Alpine · _WRAP · .addEdge ·  Alfred · entai · _transactions  *(init:  parfait ·  garg ·  tqdm ·  _: ·  trab)*
- `key R`:  themselves · Their · igos · zier ·  reportedly · idd · -Sah · zą  *(init:  REALLY · ́ · -esque ·  break · -ish)*
- `key R_z`:  reportedly ·  rides · -Sah ·  effectively ·  ridden · ycles · zier · -covered  *(init:  REALLY · -esque · -ish ·  Adv · Andy)*
- `query S`:  tangled · _NC · TG ·  NAFTA · toolbar ·  luxurious · tz · _short  *(init:  forests ·  floors ·  metabolism ·  agriculture ·  rivers)*
- `query S_z`: _NC · edelta · toolbar · Grammar · tz ·  tangled ·  NAFTA · TG  *(init:  metabolism ·  grinding ·  floors ·  subtree ·  dungeons)*
- `query R`: ramer ·  (/ · .nl ·  and · etti ·  helps · worker ·  factor  *(init:  (/ · /sl ·  while · icz · /tab)*
- `query R_z`:  helps · .nl · ramer ·  (/ ·  tiles ·  clothing · worker ·  apartments  *(init:  while · /sl ·  (/ ·  worker · -workers)*

**Top keys:**

-  similarity than is reliably provided by single-enzyme PF⟪GE⟫ is necessary
-  of the Liliaceae family. The orch⟪id⟫ plant family
- ⏎⏎One feature that I really wanted in a standing⟪ desk⟫ is some
-  sustained effortlessly for hours on end.[1] Sam⟪atha⟫ is a
- ) is a lime-green, Nearctic Saturniid⟪ moth⟫ in the
-  dashboard and search engine with one modeled on a television⟪ guide⟫ timeline.
-  and Cocktails⏎⏎Information on the use of egg⟪ whites⟫ in cocktail
-  beans. They have been dubbed “the natural Cl⟪omid⟫,”⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- -Powered Tiny House⏎⏎Solar-Powered⟦ Tiny⟧  →  Part of the appeal of tiny⟪ houses⟫ is  (0.24, h1)
-  being acquired by a larger company.Gu⟦ill⟧  →   at premium prices. Unfortunately,⟪ Guill⟫ermo  (0.16, h1)
- 30% busy. Profiling the nam⟦en⟧  →   node cluster and measuring namen⟪ode⟫ performance  (0.30, h1)
-  steps.⏎⏎You can use PHP_Im⟦ap⟧  →   its the default behavior for IM⟪AP⟫ account  (0.13, h1)
-  in which they live, the Luna Mo⟦ths⟧  →  -green, Nearctic Saturniid⟪ moth⟫ in  (0.34, h1)
-  center of our Milky Way.⏎⏎Stellar⟦ black⟧  →   spacetime to form a black⟪ hole⟫.  (0.11, h1)

### L4 kv1

#### L4 kv1 c30 (head h3) — work 0.033, rate 0.373 | cos(k, init)=0.50, cos(q, init)=0.82, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`: nThe · \tthe ·  the · The ·  The ·  fundamentally ·  gradually ·  largely  *(init: tbody · nThe ·  The ·  quint · The)*
- `key S_z`: tbody · From · ated · uted ·  \u200b\u200b · Under · orough · dock  *(init:  The ·  the · tbody · The · nThe)*
- `key R`:  slightest · —we · oretical · ette · ESA · aria · —he · lijk  *(init:  now ·  newIndex ·  what ·  there ·  recent)*
- `key R_z`: —we · —is · —I ·  II · Finder · aria · -Fi ·  [])\n  *(init:  what ·  newIndex ·  now ·  humble ·  there)*
- `query S`:  TW · \tserver · (buffer ·  migrants · \tuser ·  regulatory ·  migrant ·  tractor  *(init:  regional ·  narrow ·  Region ·  Regional · Regional)*
- `query S_z`: \tlogger ·  Guil · (buffer · (cl · \tdev · -head · \tbr · _foot  *(init:  regional · /general ·  narrow ·  privately ·  SMALL)*
- `query R`:  and · , · -sub · 's · ... · ’s ·  sub ·  to  *(init:  and ·  either · , · -sub ·  this)*
- `query R_z`: , ·  and · -sub · 's ·  sub · -g ·  to · ...  *(init:  and · , ·  this ·  it · -sub)*

**Top keys:**

-  take to address the problem and to evaluate responses.⟪ The⟫ guide addresses
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  we could face if emissions continue to grow unchecked.⏎⏎⟪The⟫ effects of
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  manufacturing approach could sell similar products at lower prices.⏎⏎⟪In⟫ addition,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- amatha (Sanskrit; also⟦ orth⟧  →  ⟪Psych⟫ology  (0.68, h3)
- ! Here We Go! Rock Lee/O⟦ton⟧  →  ⟪K⟫ur  (0.70, h3)
-  major players such as Speedway, Hess,⟦ Sun⟧  →  ⟪What⟫ Are  (0.78, h3)
-  by a lack of Vitamin B3 (⟦ni⟧  →  ⟪Thursday⟫,  (0.46, h3)
-  stones (75%) are found in the⟦ sub⟧  →  ⟪Select⟫ Page  (0.70, h3)
- (). The first method in invoked when a⟦ dat⟧  →  ⟪Uploaded⟫ image  (0.74, h3)

#### L4 kv1 c78 (head h3) — work 0.016, rate 0.422 | cos(k, init)=0.53, cos(q, init)=0.61, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`: "\n\n\n · )\n\n\n ·  ).\n\n · .\n\n\n · ')\n\n\n · }\n\n\n · ']\n\n\n · .''\n\n  *(init: '\n\n\n\n · }\n\n\n\n · \n\n\n\n · )\n\n\n\n · ()\n\n\n\n)*
- `key S_z`: )\n\n\n · "\n\n\n ·  []\n\n\n · .\n\n\n\n\n · \n\n\n · ()\n\n\n · ();\n\n\n · ():\n  *(init: ()\n\n\n\n · ()\n\n\n · '\n\n\n\n · \r\n\r\n\r\n · .\n\n\n\n\n)*
- `key R`: weis ·  también · olest ·  Student · atomy ·  Published · .le ·  Contributor  *(init: atomy · weis · alog · etheless · atre)*
- `key R_z`: weis · olest ·  Published ·  también · .le ·  Mot · *(( ·  Employee  *(init: etheless · awei · weis · AGEMENT · xiety)*
- `query S`:  :]\n · :)\n ·  ''\n\n ·  }]\n ·  []\n\n ·  [])\n\n · \t   \n · =""/>\n  *(init:  skeptical ·  ideology ·  analyzing ·  vandalism ·  stressing)*
- `query S_z`:  :]\n ·  }]\n · =""/>\n ·  )\n · :)\n · "/>\n ·  []\n ·  []\n\n  *(init: xz ·  vandalism · IZED ·  jag · яз)*
- `query R`:  These · These · \xa0\xa0\xa0\xa0 · ali · ront · :. · ? ·  **  *(init: burg · NES · ue · afari · orno)*
- `query R_z`:  These · These · Although ·  Although · The ·  Bio ·  Agree · Bio  *(init: The · /s · Moh · burg · In)*

**Top keys:**

- ⏎⏎Factors Contributing to Crimes Against Tourists⏎⏎⏎⟪Tour⟫ism is
-  Tiny House⏎⏎Photo courtesy of Chris Tack⏎⏎⟪1⟫) You
- iae. eLIFE. 43 pages.⏎⟪Ac⟫ademic literature
-  him from the barbaric deviation of his philosophy.⏎⏎⏎⟪an⟫ilkur
-  about sustainable fisheries and farmed seafood, etc.⏎⏎⟪ha⟫agand
-  financial news, but what does it all mean?⏎⏎⟪It⟫'s rare
-  of rational discourse is exploited in modern dictatorships:⏎⏎⏎⟪And⟫ from here
- edit: I failed you, I’m sorry)⏎⟪Short⟫ note:

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  infection⏎Huntington's chorea⟦⏎⏎⟧  →   deprivation⏎Heavy metal toxicity⏎⏎⟪Less⟫ Well  (0.62, h3)
- . You report the theft to the police⟦.⏎⏎⟧  →  . You notify the police.⏎⏎⟪Your⟫ children  (0.56, h3)
-  cerebellum controls our coordination and balance⟦.⏎⏎⟧  →   stem(diancephalon).⏎⏎⟪The⟫ cortex  (0.27, h3)
-  the epitimy of HELL!!!!!⟦ ⏎⟧  →   ⏎      Shore movies. ⏎⟪    ⟫ We  (0.92, h3)
- 2. Being broke is no joke haha⟦⏎⟧  →   read I've been reading.⏎⟪4⟫.  (0.44, h3)
- 's right it's definitely along this lines⟦.⏎⏎⟧  →   I make Sense) lol⏎⏎⟪   ⟫ And  (0.54, h3)

#### L4 kv1 c41 (head h2) — work 0.015, rate 0.421 | cos(k, init)=0.33, cos(q, init)=0.76, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`: ######################################################## · ######################################################################## · ################################################ · Blog · ################################################################ ·  enactment · cid · -progress  *(init:  Embed ·  Additional · iphertext · Additional · threads)*
- `key S_z`: ######################################################## · ################################################################ · ################################################ · @ · ######################################################################## ·  Edited ·  naar · youtu  *(init:  Embed · threads · iphertext ·  Additional ·  Edited)*
- `key R`:  >>\n\n ·  /\n\n ·  Topic · DAQ · ako · _past ·  formerly · atatype  *(init:  reality ·  ¦\n\n ·  Editorial ·  Reality · a)*
- `key R_z`:  >>\n\n ·  Scholarship · @\n\n ·  /\n\n · Ng · (Op · Kim ·  Article  *(init:  reality ·  ¦\n\n ·  Editorial ·  thi ·  On)*
- `query S`:  soon ·  today ·  yesterday ·  hopefully ·  Soon ·  NOW ·  finally ·  tonight  *(init:  yesterday ·  soon ·  today ·  Yesterday ·  spotlight)*
- `query S_z`:  soon ·  NOW ·  sidelines ·  today ·  finally · June ·  diesem · reviews  *(init:  yesterday · .News ·  NEWS ·  Yesterday ·  finally)*
- `query R`: \n\n ·  sui ·  gratuit · Wiki · anth · -colored ·  artificial ·  Article  *(init:  Post · : · Post · tri · \n)*
- `query R_z`:  gratuit ·  sui · Wiki ·  artificial · \n\n ·  FAC ·  molded ·  Articles  *(init:  molded · : ·  After ·  Post · ¦\n)*

**Top keys:**

-  OR⏎⏎Center for Problem-Oriented Policing⟪⏎⏎⟫Powerd
- The Biggest Stories Of The Week (August 3⟪,⟫ 201
- 5669463776_afe945920c_b⟪ (⟫1)⏎⏎
-  in US global militarization / FRFI 211⟪ Oct⟫ / Nov
-  For LinkedIn's Endorsements⏎⏎David Berkowitz⟪ is⟫ vice president
- ⏎⏎⏎Highlight and copy the desired format.⏎⏎EID⟪ Johnson⟫ JR.
- ari⏎⏎Would love a comment every so often <<⟪⏎⏎⟫Shir
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.97, h2)
- -forecasting/⏎⏎Other suggestions?⏎⏎share⟦¦⟧  →  ing/⏎⏎Other suggestions?⏎⏎share⟪¦⟫im  (0.62, h2)
- .⏎⏎More information can be found at⏎⏎⟦About⟧  →   information can be found at⏎⏎⟪About⟫ Mart  (0.34, h2)
- 21 Minutes ago!⏎⏎The Fiery Cross⟦ Reviews⟧  →   Cross by Diana Gabaldon⟪ Online⟫⏎⏎⏎⏎  (0.57, h2)
- , such as calling foreign. will be⟦ updated⟧  →   as calling foreign. will be⟪ updated⟫ as  (0.21, h2)
-  and 27 kgs. Of rice⟦?⏎⏎⏎⏎⟧  →  27 kgs. Of rice⟪?⏎⏎⏎⏎⟫⏎⏎⏎  (0.66, h2)

#### L4 kv1 c82 (head h2) — work 0.013, rate 0.508 | cos(k, init)=0.06, cos(q, init)=0.06, cos(k, q)=+0.44

**Lens reads (trained; init in parentheses):**

- `key S`: inear · 円 · ANTE · _parallel ·  })\n\n\n · )'],\n · ีย · -cn  *(init: FW ·  QC · JA · GT ·  Rt)*
- `key S_z`: ANTE · inear · 円 · .norm · ีย · losures · _THREADS · _parallel  *(init: FW · JA ·  Rt ·  QC · WG)*
- `key R`:  when · .\n\n · ressing ·  there ·  each · fty · .[ · .)\n\n  *(init: ...] ·  diff · irc ·  their · ifi)*
- `key R_z`:  when · ressing · .)\n\n ·  it · .\n\n · .[ ·  there ·  to  *(init:  diff · 100 · -approved · ...] ·  despite)*
- `query S`:  villain ·  strength ·  mankind ·  learn ·  basically ·  villains ·  guys ·  heaven  *(init: NZ ·  HB · ง ·  Z ·  EZ)*
- `query S_z`:  villain ·  duel ·  strength ·  Escort ·  villains ·  mr ·  heaven ·  blacks  *(init:  EZ ·  HB · NZ ·  구 ·  HBO)*
- `query R`:  on ·  all · . ·  somewhere · .\n\n · , ·  here · ...  *(init: HT · drawing · holds · miner ·  Ethi)*
- `query R_z`:  all ·  on · . · .\n\n ·  somewhere · .( ·  All ·  like  *(init:  somewhat · -trigger · .cfg ·  newPos · drawing)*

**Top keys:**

-  night, BUT A COMMAND. YES, A COMMAND⟪!⟫ An evil
-  with such men; thanks to modern methods of communication⟪,⟫ it is
-  to need to find a way to work around Eth⟪ier⟫'s problems
-  is going to be disrupted under the Uranus transit⟪.⟫ Therefore a
- ., 67Kgs., 42 Kgs⟪.⟫ and 
- File() still needs to acquire the global FSNames⟪ystem⟫ lock because
-  can reach a height of 35-5/⟪8⟫” when
- 218,202. This possibility could regain Guillermo⟪’s⟫ position as

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  modern technical development can dispense with such⟦ men⟧  →   at the lowest level — men⟪ who⟫ could  (0.59, h3)
-  or slipping (1 in 6,⟦500⟧  →   (1 in 6,⟪500⟫).  (0.15, h2)
-  imbalance⏎Leucine, histidine⟦ imbalance⟧  →  ysis therapy⏎Serotonin imbalance⟪⏎⟫Le  (0.88, h3)
-  them to be gone for good... Do⟦ you⟧  →   it concerns me? Do you⟪ really⟫ want  (0.51, h3)
-  startFile() and closeFile() still⟦ needs⟧  →  AdditionalBlock() does not need⟪ to⟫ hold  (0.58, h3)
-  to call one a mid morning, or⟦ mid⟧  →   decide to call one a mid⟪ morning⟫,  (0.90, h3)

### L4 kv2

#### L4 kv2 c70 (head h4) — work 0.030, rate 0.421 | cos(k, init)=0.70, cos(q, init)=0.92, cos(k, q)=+0.44

**Lens reads (trained; init in parentheses):**

- `key S`: \n  \n · }\r\n\r\n ·  ();\n ·     \n · };\n\n · `;\n · .\r\n\r\n ·     \r\n  *(init: )\n\n\n\n · \n\n\n\n · .\n\n\n\n · ')\n\n\n\n · "};\n\n)*
- `key S_z`: `;\n ·     \n ·  ();\n ·     \r\n · \n  \n ·  };\n · }`;\n · ，\n  *(init:  '';\n\n · `;\n\n · .\n\n\n\n · `\n\n · >;\n)*
- `key R`: \xa0 · kar · \xa0\xa0 · nas · arna ·  Today ·  \ufeff · mus  *(init:  Sofa ·  Naturally · lean ·  \xa0 \xa0 · oop)*
- `key R_z`: kar ·  Today · .art ·  aujourd · 130 · .*\n\n · !\n\n · mus  *(init:  Naturally ·  yok · Remark ·  \xa0 \xa0 ·  independently)*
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
-  about how to earn cryptocurrencies, firewood⟦.⏎⏎⏎⟧  →   to earn cryptocurrencies, firewood⟪.⏎⏎⏎⟫2  (0.96, h4)
- , which are easy enough to live with⟦.⏎⏎⏎⟧  →   are easy enough to live with⟪.⏎⏎⏎⟫Much  (0.87, h4)
- , I mean thank you, Indian Idol⟦!⏎⏎⏎⟧  →   mean thank you, Indian Idol⟪!⏎⏎⏎⟫m  (0.93, h4)
-  been dubbed “the natural Clomid,”⟦⏎⟧  →   “the natural Clomid,”⟪⏎⟫     (0.89, h5)

#### L4 kv2 c57 (head h4) — work 0.019, rate 0.431 | cos(k, init)=0.53, cos(q, init)=0.81, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`:  blog · 29 · .net ·  Posted · 278 · :list · 005 · 378  *(init: .type · .named · Sign ·  iteration · -centric)*
- `key S_z`:  Posted · Toggle · .COLOR · .net · :list · typedef · .VERTICAL · NDAR  *(init: .type · .named · .nlm · .peer · 结)*
- `key R`:  spoiler · activ · ذ ·  UNDER · یر ·  Same ·  medio · :L  *(init: activated · activ · \n · :L ·  ")*
- `key R_z`:  UNDER ·  Digest ·  español ·  medio · 方 · wa ·  dual · .games  *(init: activated · :L ·  " · activ · Hero)*
- `query S`:           \n ·            \n ·               \n · ---</ · \n   \n ·        \n · \n \n ·  \t\n  *(init:  🙂\n\n ·  !\n\n · !!!!\n\n ·  😉\n\n ·  !\n)*
- `query S_z`: ---</ ·  présent ·  ()\n ·           \n ·  <\n · *\n ·            \n · *\r\n  *(init: *\n ·  #\n · #####\n · ---</ · <\n)*
- `query R`: iner · yu · +\n\n · ?\n\n\n\n ·  Earlier ·  ?\n · \xa0\n · af  *(init: asan · yu ·  dryer · \xa0\n · amm)*
- `query R_z`: 79 · 59 · 89 · 58 · 98 · iner ·  Earlier ·  REVIEW  *(init:  dryer ·  patio ·  HS ·  Hanna ·  FAQ)*

**Top keys:**

-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
- ⏎Number of Pages : 979 Pages⏎Status⟪ :⟫ Available For
- ⏎⏎⏎⏎    • Type: Bug⏎    • Status⟪:⟫ Closed⏎
- 1⏎⏎Part-Timing at Evil Organization⏎Author⟪ /⟫ Cherub
-  Action, activity and the chance to play⏎⏎566⟪946⟫3776
-  of November 1st 2015.⏎⏎All⟪ posts⟫ will be
-  Infect Dis. 2007;13(3⟪):⟫520.⏎
-  is 1hr duration.⏎Start Test⏎⏎  ⟪ Time⟫ Left :

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  15 '13 at 12:⟦42⟧  →   '13 at 12:⟪14⟫⏎⏎  (0.50, h5)
-  if it was a production server.)⏎⏎share⟦¦⟧  →   in advanced!!⏎⏎share¦im⟪prove⟫ this  (0.70, h4)
-  out?⏎no reactions⏎⏎comments (7⟦)⏎⏎⟧  →  no reactions⏎⏎comments (7⟪)⏎⏎⟫   (0.53, h4)
- ⏎⏎⏎⏎    • Type: Bug⏎   ⟦ •⟧  →  ystem lock⏎⏎⏎⏎    • Type⟪:⟫ Bug  (0.57, h5)
-  The Fiery Cross⏎Author :⏎Rating⟦ :⏎⟧  →  ery Cross⏎Author :⏎Rating⟪ :⏎⟫ISBN  (0.65, h5)
- , you'll find more options.⏎⏎share⟦¦⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (0.61, h4)

#### L4 kv2 c98 (head h5) — work 0.019, rate 0.500 | cos(k, init)=0.10, cos(q, init)=0.10, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`:  guys ·  understandably ·  largely ·  kinds ·  existence ·  primarily ·  currently ·  folks  *(init: .be ·  Being ·  being ·  ego · being)*
- `key S_z`:  ABOUT ·  lugar ·  existence ·  civic · about ·  ident ·  held ·  brought  *(init:  be · .be · bed ·  being ·  been)*
- `key R`: zech · atrice · traits ·  Coun · .soft · drm ·  neighbourhood ·  —\n\n  *(init: itech · oded · leys · ptime · autiful)*
- `key R_z`: traits · zech · _nm · _defaults · drm · usan ·  Coun · (shared  *(init: noticed ·  noticed ·  consciously · itech · 121)*
- `query S`: ");\n\n\n · __()\n\n · )"\n\n · ";\n\n\n · ');\n\n\n · "\r\n\r\n\r\n · '\n\n\n\n · ();\n\n\n  *(init:  Maduro · 46 · mad · isan · artz)*
- `query S_z`: ";\n\n\n · ");\n\n\n · __()\n\n · )"\n\n · ');\n\n\n · atisch · />.\n\n · })",  *(init:  Maduro · artz · isd ·  doi · jad)*
- `query R`: ilver · antis · rats · islation · IPA · irse · 。「 · atura  *(init:  others ·  buz · lassian · others · unes)*
- `query R_z`: ilver · islation ·  Yuan · 。「 · lder · etur · AIT · rats  *(init:  buz · lassian ·  others · l ·  presses)*

**Top keys:**

-  to advise you when best to take si and what⟪ dosage⟫?⏎⏎I
-  of ⏎      time. The mentioning of the command⟪ sends⟫ shivers
- :7, John 12:8⏎⏎These⟪ words⟫ of Jesus
-  exhausted and you donor have the means to have it⟪ fixed⟫ or renovated
-  use of egg whites in cocktail recipes⏎⏎Raw eggs⟪ are⟫ all the
-  each disorder.)⏎⏎The term "schizophrenia"⟪ is⟫ an inadequate
- This guide addresses tourist crime, beginning by describing the⟪ problem⟫ and reviewing
- I do know how to connect remotely to another Server⟪ running⟫ Windows Server

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Thanks in advanced!!⏎⏎share¦improve⟦ this⟧  →   in advanced!!⏎⏎share¦im⟪prove⟫ this  (0.77, h4)
-  materials to sort it out. In the⟦ event⟧  →   sort it out. In the⟪ event⟫ that  (0.69, h5)
-  any data loss.⏎⏎share¦improve⟦ this⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (0.65, h4)
- Austin, TX -- (SBWIRE⟦)⟧  →  , TX -- (SBW⟪IRE⟫)  (0.86, h4)
- , “it expects what never was and⟦ never⟧  →   “it expects what never was⟪ and⟫ never  (0.22, h4)
-  choice should slide off like water off a⟦ duck⟧  →   slide off like water off a⟪ duck⟫'s  (0.77, h4)

#### L4 kv2 c28 (head h5) — work 0.017, rate 0.511 | cos(k, init)=0.43, cos(q, init)=0.21, cos(k, q)=+0.46

**Lens reads (trained; init in parentheses):**

- `key S`:  ^= · __)\n\n\n ·  })\n\n\n · _BLOCKS ·  ----------------------------------------------------------------------\n · ()")\n · .Router · _REDIRECT  *(init: ophil · =t ·  anne · ijo · solver)*
- `key S_z`:  ^= · _BLOCKS · ерж · .Router · _REDIRECT · .Std · ANTE · .parametrize  *(init: ophil · applicant · >:: ·  anne · =t)*
- `key R`: hof · pard ·  since · ressing · änge ·  when · dig · icularly  *(init: lessly · ressing · \n\n · most ·  onto)*
- `key R_z`:  since · hof · ressing ·  when ·  sl · eldom · icularly · dig  *(init: lessly · ressing · \n\n ·  to · most)*
- `query S`:  Brazil ·  Europe ·  freaking ·  Honestly ·  snow ·  abound ·  hope ·  anymore  *(init:  ki · eri ·  cris ·  pv ·  diagonal)*
- `query S_z`:  ult ·  Honestly · 报 ·  Brazil · bard ·  daring ·  predic · 主  *(init: .dst ·  ki ·  cris ·  pv · agu)*
- `query R`: -rich ·  features ·  against · arest ·  Against ·  broke · ely ·  eyes  *(init: asin ·  played · acin · amel ·  kick)*
- `query R_z`: -rich ·  features · Since ·  tells · cribed · arest ·  jan ·  h  *(init:  played ·  kick ·  waktu · =f ·  Bangalore)*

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

-  possible to mechanize the lower leadership.⟦ As⟧  →   . . . Earlier dictators⟪ needed⟫ highly  (0.14, h5)
-  ratio is to be 1 : ⟦2⟧  →   water is 2 : ⟪1⟫.  (0.24, h5)
-  from His perspective, you won't recognize⟦ what⟧  →   His perspective, you won't⟪ recognize⟫ what  (0.14, h4)
-  had their own zoning and ordinances. In⟦ St⟧  →   own zoning and ordinances. In⟪ St⟫.  (0.12, h5)
-  as Ethier is with his bat,⟦ he⟧  →   Ethier is with his bat⟪,⟫ he  (0.10, h5)
- Austin, TX -- (SBWIRE⟦)⟧  →  , TX -- (SBW⟪IRE⟫)  (0.86, h4)

### L4 kv3

#### L4 kv3 c117 (head h7) — work 0.020, rate 0.398 | cos(k, init)=-0.17, cos(q, init)=0.08, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  the ·  The · The · the · …the ·  THE · /the · -the  *(init:  uh ·  Cloud ·  votre · 我们 ·  Wooden)*
- `key S_z`: caf · , ·  mö · ultip · _COMM ·  the ·  a · .  *(init:  you ·  youre ·  votre ·  (); ·  uh)*
- `key R`: oretical ·  latter · )._ · -) · indsight · irling ·  rest · )”  *(init:  also · also ·  that · auss ·  Jupiter)*
- `key R_z`:  passing · indsight · criptive · grading ·  factual · fits · flows · passed  *(init:  also ·  Jupiter ·  that · also ·  shark)*
- `query S`:  understandably · maybe ·  weird ·  objectively ·  admittedly ·  experimenting ·  technically ·  blatantly  *(init:  votre ·  Db ·  est ·  atl · essay)*
- `query S_z`:  admittedly · inya ·  respawn ·  relocated ·  toured ·  understandably ·  technically · maybe  *(init:  votre · essay ·  atl ·  est ·  개)*
- `query R`: ano · .“ · data · eve ·  organisations ·  themselves · arn ·  datas  *(init: ...\n\n\n ·  ...\n · ,...\n · ...\n ·  ..\n)*
- `query R_z`: .“ · /win ·  Victor ·  recognised · .And · spd · data · _ALREADY  *(init:  ...\n · ...\n · ..\n · …\n ·  ..\n)*

**Top keys:**

-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  now a $1.5 billion dollar franchise.⟪ The⟫ company just
-  and go over and talk and what not, in⟪ the⟫ middle of
- . "You don't understand do you? And⟪ the⟫ world isn
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  the contents of the data structure that it protects.⟪ The⟫ global FS
-  in Atlanta and only two in St. Louis.⟪ The⟫ different counties
-  the first syllable, shi, and in⟪ the⟫ case of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  meant for vintage-era hockey. What-the⟦-⟧  →   vintage-era hockey. What-the⟪-⟫#@  (0.46, h7)
-  Sanskrit, the first two syllables⟦,⟧  →  able, shi, and⟪ in⟫ the  (0.14, h7)
-  drama. The interesting parts were few and⟦ far⟧  →   The interesting parts were few and⟪ far⟫ between  (0.54, h7)
-  options -- I could be wrong, but⟦ I⟧  →   all options -- I could be⟪ wrong⟫,  (0.10, h7)
-  them (well, most of them⟦ did⟧  →  them (well, most of⟪ them⟫ did  (0.33, h7)
- relevant for a wider research community and for⟦ ⟧  →   that our results are⟪ ⟫relevant  (0.07, h6)

#### L4 kv3 c80 (head h7) — work 0.016, rate 0.509 | cos(k, init)=0.38, cos(q, init)=0.12, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`:  ^= · )'],\n · ...">\n ·  )),\n · .sz · -----------\n ·  })\n\n\n · "}\n\n  *(init:  Revolutionary ·  boosted ·  Story · _target ·  revolution)*
- `key S_z`:  ^= · -----------\n · _THREADS · ANTE · _REPLY · .nextToken · _pll · .dart  *(init: _target · _entries ·  Responses ·  Revolutionary ·  boosted)*
- `key R`: -covered · .apache ·  covering ·  covers · ed · -cover ·  cover ·  eff  *(init: any · fter · esty · -writing · unter)*
- `key R_z`: .apache · -covered · STDOUT · ressing ·  eff ·  covering · -cover · ed  *(init: -writing · any · fter · esty · .writer)*
- `query S`:  freaking ·  ppl ·  liken ·  usually ·  coz ·  helping ·  crow ·  greatly  *(init: $headers · stime ·  PIL · .login ·  reloading)*
- `query S_z`:  coz ·  chevy ·  crow ·  bola · (ps ·  liken ·  sangat · .Html  *(init: $headers · stime · \tlogging ·  PIL · exec)*
- `query R`: -covered · h · most ·  about ·  easiest · ended ·  flush ·  buried  *(init: azzi · izr ·  logical ·  amen · .inc)*
- `query R_z`: -covered ·  easiest ·  h ·  flush · h ·  buried · .Required · most  *(init: azzi · .= ·  logical · .utilities ·  amen)*

**Top keys:**

-  level — men who could think and act independently.⟪ The⟫ totalitarian system
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  in Atlanta and only two in St. Louis.⟪ The⟫ different counties
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  now a $1.5 billion dollar franchise.⟪ The⟫ company just
-  Leaf Logo encrusted across his sternum.⟪ The⟫ microscopic media
-  intelligence operations across the region and control natural resources.⟪ The⟫ US has
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the ratio is to be 1 :⟦ ⟧  →   is 2 : 1⟪.⟫ If  (0.16, h6)
- 't look at things from His perspective,⟦ you⟧  →   look at things from His perspective⟪,⟫ you  (0.14, h6)
-  slender roots that sprout leaves from the⟦ tips⟧  →   from slender roots that sprout⟪ leaves⟫ from  (0.13, h7)
-  qualified assistants even at the lowest level —⟦ men⟧  →  ators needed highly qualified assistants even⟪ at⟫ the  (0.23, h7)
-  by Courtney C. Stevens. I loved⟦ it⟧  →   of my favorite books of this⟪ year⟫ was  (0.19, h7)
- ing the frame, I marked the holes⟦ with⟧  →   surface all the way through the⟪ holes⟫ in  (0.16, h6)

#### L4 kv3 c26 (head h7) — work 0.016, rate 0.507 | cos(k, init)=0.15, cos(q, init)=0.21, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably ·  kinds ·  almost ·  consequently ·  ahead ·  therefore ·  admittedly ·  simplicity  *(init:  teens ·  ahead ·  lurking ·  Teens ·  Ahead)*
- `key S_z`:  ahead ·  consequently ·  almost · almost · formerly · activo · epend ·  admittedly  *(init:  Ahead ·  également ·  ahead ·  biologist · /trunk)*
- `key R`: nas ·  —\n\n ·  volta · atrice · aqu · apolis · vant ·  `\\  *(init: andro · assen · logo · ож · Logo)*
- `key R_z`: nas ·  aqu · vant · ileaks ·  `\\ · zheimer · .Instance · naz  *(init: andro · Logo · eax ·  swirl ·  resh)*
- `query S`: ']\r\n\r\n · .).\n\n · """\r\n · !).\n\n · """\n\n · !.\n\n · .\r\n\r\n · ?\n\n\n\n\n\n  *(init: /I ·  '! · """\r\n\r\n · .Def · =(')*
- `query S_z`: .).\n\n · """\r\n · IBUTE · !.\n\n · ERVED · """\n\n · _COMPILE · .ASCII  *(init: ?( · =(' · /f ·  elsif · =()*
- `query R`: uve · undry · /Card · oice · obble · esk · cold · eu  *(init: ayo ·  unnamed · weise · Naming ·  Pussy)*
- `query R_z`: cold · (send · uve · obble · eu · öße ·  doc ·  deve  *(init: Naming · _lab ·  capitalists · .pivot · .future)*

**Top keys:**

-  when best to take si and what dosage?⏎⏎I⟪ have⟫ really long
-  "schizophrenia" is an inadequate and misleading⟪ diagnosis⟫."Dis
- up vote 2 down vote accepted⏎⏎Your best⟪ option⟫ would be
- After two straight losses to Milwaukee, the Dodgers are⟪ now⟫ 11
-  $140⏎⏎Cubby inspiration⏎⏎One feature that⟪ I⟫ really wanted
-  present in about 1.3% of the⟪ population⟫ though most
- Actias luna female sjh.JPG⏎Scient⟪ific⟫ classification⏎
-  on wheels...⏎⏎It's almost as if Taylor Hall⟪ is⟫ to John

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .⏎⏎Thanks in advanced!!⏎⏎share¦im⟦prove⟧  →   in advanced!!⏎⏎share¦im⟪prove⟫ this  (0.73, h7)
- , “it expects what never was and⟦ never⟧  →   Jefferson, “it expects what⟪ never⟫ was  (0.35, h6)
-  without any data loss.⏎⏎share¦im⟦prove⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (0.65, h7)
-  choice should slide off like water off a⟦ duck⟧  →   slide off like water off a⟪ duck⟫'s  (0.90, h7)
-  out, small wiggles from side⟦ to⟧  →  , arms out, small w⟪igg⟫les  (0.49, h7)
-  drama. The interesting parts were few and⟦ far⟧  →   The interesting parts were few and⟪ far⟫ between  (0.54, h7)

#### L4 kv3 c25 (head h7) — work 0.014, rate 0.456 | cos(k, init)=0.41, cos(q, init)=0.73, cos(k, q)=+0.44

**Lens reads (trained; init in parentheses):**

- `key S`: 556 · ################################################################################\n ·  ######################################################################## · gtest ·  NOW · /Linux · ######################################################################## · WG  *(init: ircraft · """\r\n · lld · _df · '''\r\n)*
- `key S_z`: gtest · gota · VOKE ·  ######################################################################## · FFFFFF · #{ · _tool ·  inout  *(init: UBLISH · arton · /tags · (Frame · Register)*
- `key R`: ...\n\n\n · ?\n\n\n · lew · nek · lio · !\n\n\n ·  Licence · ilent  *(init: atos ·  Citation · ENDER · peat ·  Length)*
- `key R_z`:  histor · lew · /doc · !< · '])\n\n\n · !\n\n\n · 078 ·  IEEE  *(init: DESCRIPTION · adapt · enuity ·  Roc ·  KNOW)*
- `query S`:  inventions ·  THESE · SION · uably · ilestone ·  PRIVATE · \n\n\n\n\n\n\n\n\n ·  Meanwhile  *(init:  therefore ·  hereby ·  Therefore ·  -----------------------------------------------------------------------------\n · éal)*
- `query S_z`: SION · ilestone · eper · rtype · ublisher ·  -----------------------------------------------------------------------------\n · ...\n\n ·  =========================================================================  *(init:  hereby ·  THESE ·  ============================================================== · \xading · éal)*
- `query R`:  Brief · brief ·  brief · lient · leck ·  Esp · MS ·  OR  *(init: UCT ·  Brief · era · tri · nofollow)*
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
-  leaves next year) or even first base⟦.⏎⏎⟧  →   the real problems affecting the Dodgers⟪.⏎⏎⟫While  (0.49, h7)
-  $10⏎Minimum option price⏎⏎How⟦ does⟧  →  10⏎Minimum option price⏎⏎⟪How⟫ does  (0.30, h7)
- ” speech and thereby, enhance communication skills⟦.⏎⏎⟧  →  Next Article: Ethics in Communication⟪⏎⏎⟫Back  (0.20, h7)
-  justice. This is what the police represent⟦.⏎⏎⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.37, h7)

### L4 kv4

#### L4 kv4 c73 (head h8) — work 0.020, rate 0.570 | cos(k, init)=0.04, cos(q, init)=0.20, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`:  dearly ·  Venezuelan ·  Weinstein ·  humane ·  sincer ·  horribly · ografia ·  psychologically  *(init:  community ·  complex ·  communities ·  confess · Lou)*
- `key S_z`: _whitespace · ografia ·  Weinstein ·  humane ·  Venezuelan ·  incontro · .toFloat · .hardware  *(init:  confess ·  Legion ·  community ·  Advance ·  legion)*
- `key R`: eparator · RON ·  Professor · lectron · ponsive · 辑 ·  xo · upon  *(init:  Meanwhile · \ufeff\n\n · iline · ired · etti)*
- `key R_z`:  Professor · lectron · eparator ·  dismissal ·  Hud · Professor ·  characteristic ·  Mozart  *(init: \ufeff\n\n · etti ·  Meanwhile ·  happy ·  Our)*
- `query S`:  inherent ·  kinda ·  continual ·  purely ·  merely ·  pure ·  solely ·  sheer  *(init:  forest · 49 ·  Marsh ·  wilderness ·  drastic)*
- `query S_z`:  continual ·  oneself ·  purely ·  inherent ·  portraying ·  pure · pure ·  sheer  *(init:  Marsh · Drug ·  wilderness · 49 ·  marsh)*
- `query R`: \xa0 ·  itself ·  themselves ·  mort ·  apart ·  himself ·  ende · onen  *(init: etti · y · nut · oo · tie)*
- `query R_z`:  mort ·  ende ·  apart ·  alot · -most ·  itself · \xa0 ·  (  *(init: etti · Eastern ·  assertFalse · Ass · -n)*

**Top keys:**

-  is no aberration.⏎The Biblical story of creation⟪ itself⟫ assigns secondary
-  when a guy like Felipe Lopez went for less money⟪.⟫ Even using
-  were deprived of independent thought. It was thereby possible⟪ to⟫ subject them
-  finally settling on eating the particular plant they are on⟪.⟫ These cater
-  the working channels.⏎⏎Small stones are removed directly,⟪ whereas⟫ large stones
-  and whose value is greater than that of their assets⟪ alone⟫.⏎⏎A
-  "I'm a 60% disabled vet myself⟪.⟫ It's
-  other close ally in the region, under the pretext⟪ of⟫ humanitarian operations

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  surface the inside of IKEA furniture is⟦.⟧  →   inside of IKEA furniture is⟪.⟫ As  (0.91, h8)
-  her narrow-mindedness and overprotectiveness⟦.⟧  →  -mindedness and overprotectiveness⟪.⟫ Around  (0.94, h8)
-  modern methods of communication, it is possible⟦ to⟧  →   of communication, it is possible⟪ to⟫ mechan  (0.73, h8)
-  aberration.⏎The Biblical story of creation⟦ itself⟧  →  .⏎The Biblical story of creation⟪ itself⟫ assigns  (0.99, h8)
- at 3:12 in this vid⟦).⟧  →  3:12 in this vid⟪).⟫ You  (0.97, h8)
-  Activision has coming to retail this year⟦.⟧  →   has coming to retail this year⟪.⟫ It  (0.96, h8)

#### L4 kv4 c98 (head h8) — work 0.016, rate 0.458 | cos(k, init)=0.21, cos(q, init)=0.33, cos(k, q)=+0.49

**Lens reads (trained; init in parentheses):**

- `key S`:  meticulously ·  understandably · .But · fortunately ·  Unfortunately ·  undoubtedly · `,\n ·  milieu  *(init: .There · There · Entre · ENER · Tem)*
- `key S_z`: `,\n · .',\n · .",\n · }",\n · `. · `). · ows · ...',\n  *(init: .There · There · Entre ·  There ·  Themes)*
- `key R`:  fortunately ·  jedoch · ette · reas · eo ·  &= · ITA ·  afterward  *(init:  downside · con · ides · -Ch ·  PY)*
- `key R_z`:  jedoch ·  fortunately ·  represents · fortunately ·  &= · cli ·  corresponds ·  unfortunately  *(init:  PY · -Ch ·  downside · con ·  imperfect)*
- `query S`:  ec ·  overwrite ·  West ·  emotionally ·  warmly · .TRAN · .Web ·  outpatient  *(init: ,T · Th ·  Т · /T · \tT)*
- `query S_z`: .TRAN · .Web ·  ec · -West · _ec · egrate · nement ·  overwrite  *(init: T ·  T ·  Т · ,T · .T)*
- `query R`: via · arlo · dio · Mate · ived · tru ·  rejo · amb  *(init: eva · orem · ev · reas · zia)*
- `query R_z`: arlo · Mate · tru · via · -sl · _buy · .Block · Paginator  *(init: atham · eva ·  conveniently ·  neutrality · IAS)*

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
-  their lives and as their activity level varies⟦.⏎⏎⟧  →   and as their activity level varies⟪.⏎⏎⟫A  (0.87, h8)
-  one can change unless specific conditions are met⟦.⏎⏎⟧  →   change unless specific conditions are met⟪.⏎⏎⟫Bl  (0.94, h8)
-  research community and for biomedical applications⟦.⏎⏎⟧  →   and for biomedical applications⟪.⏎⏎⟫In  (0.96, h8)
-  take decades – but it must begin immediately⟦.⏎⟧  →   – but it must begin immediately⟪.⏎⟫Infrastructure  (0.85, h8)
- . It's what we're used to⟦."⏎⏎⟧  →  's what we're used to⟪."⏎⏎⟫The  (0.99, h8)

#### L4 kv4 c127 (head h8) — work 0.015, rate 0.522 | cos(k, init)=0.02, cos(q, init)=0.07, cos(k, q)=+0.41

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably ·  primarily ·  congreg ·  designation · architecture ·  charismatic ·  homeland · irmware  *(init: Com · (X · bew · Cow ·  Mach)*
- `key S_z`: pository · #, · irmware · authorization · Formatting · WXYZ · avigation · ificación  *(init: bew ·  Mach · es · Cow ·  fences)*
- `key R`: \u200c · ldb · ourt · unik ·  Hamp · 稿 · ront · ayo  *(init: edo · ially · enza · esian · dcc)*
- `key R_z`: \u200c ·  Hamp ·  ---------------- ·  ================================================================= ·  deserialize · ront · EI ·  **\n  *(init:  Partial ·  part ·  pent · enza · ially)*
- `query S`:  understandably ·  beautiful ·  kinda ·  mainly ·  basically ·  primarily ·  vaguely ·  gorgeous  *(init:  Roberto · 329 · (dx · *dx ·  Ken)*
- `query S_z`: thesized · izing ·  vaguely ·  understandably ·  beautiful ·  convincing ·  kinda ·  charismatic  *(init:  Roberto ·  Kens ·  Exodus · cura ·  wes)*
- `query R`:     · izia ·  neighborhood ·  plaats · 立 ·  neighbourhood ·    ·  Abstract  *(init: inters ·  Partial · ivre · Owned · edo)*
- `query R_z`:     ·  plaats ·  Comple · izia ·    ·  neighborhood · 身 · 立  *(init:  Partial ·  partly · /tutorial ·  complete · Owned)*

**Top keys:**

-  exhausted and you donor have the means to have it⟪ fixed⟫ or renovated
-  shocked or stunned you? Probably you were under the⟪ influence⟫ of a
- I'm not sure what you mean by 'PHP⟪ Email⟫ Migration',
-  mass will deform spacetime to form a black hole⟪.⟫ Around a
-  elegant, showy flowers. Both are angios⟪perms⟫, or
-  door. They are trying to break into your house⟪.⟫ Immediately you
-  HADOOP-1269⏎⏎DFS Scalability⟪:⟫ namen
-  luna⏎(Linnaeus, 175⟪8⟫)⏎⏎The

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and yellow eating up the walls around her⟦.⟧  →   eating up the walls around her⟪.⟫ To  (1.00, h8)
-  little past data does not give accurate prediction⟦.⏎⏎⟧  →   data does not give accurate prediction⟪.⏎⏎⟫(  (0.99, h8)
- ⏎(Linnaeus, 175⟦8⟧  →  innaeus, 175⟪8⟫)⏎⏎  (1.00, h8)
-  stunned you? Probably you were under the⟦ influence⟧  →  ? Probably you were under the⟪ influence⟫ of  (1.00, h8)
-  Action, activity and the chance to play⟦⏎⏎⟧  →   activity and the chance to play⟪⏎⏎⟫566  (1.00, h8)
-  to increase transparency, efficiency, and collaboration⟦.⟧  →   transparency, efficiency, and collaboration⟪.⟫ We  (1.00, h8)

#### L4 kv4 c12 (head h8) — work 0.014, rate 0.437 | cos(k, init)=0.07, cos(q, init)=0.09, cos(k, q)=+0.58

**Lens reads (trained; init in parentheses):**

- `key S`: -st · St · (st ·  St · _st · \tB · \tp · \tb  *(init:  Sax · 45 · _value · อ · 675)*
- `key S_z`: -st · St · _st · (st · \tst ·  St · Fl · -b  *(init:  Sax · **: ·  fres ·  MyClass · _posts)*
- `key R`: iter · em · board · alyze · im · ifies · light · erg  *(init: uai · .getLog · aire · deen · ularity)*
- `key R_z`: light · em · ifies · im · ag · iter · erg · -in  *(init: .getLog ·  tab · gency · quiring · ocrine)*
- `query S`: $b · Mac · )',' · рав · _met · DEC · ол · _SC  *(init: 945 · __)\n\n\n ·  })\n\n\n ·  .\n\n\n\n · ".\n\n\n\n)*
- `query S_z`: )',' · рав · _met · $b · Mac · formatted · _ACTIVITY · ?\n\n  *(init: 945 · ersen ·  Mahm · 546 · 745)*
- `query R`: agger · rir · sheet · IFF · ripp · LD · iej · ors  *(init: ApiClient · Equ · odia ·  equ · aket)*
- `query R_z`: sheet · LD · rir ·  Led · ----\n · ripp · agger · -info  *(init: Equ ·  equ · .equ · ApiClient ·  Equ)*

**Top keys:**

-  The mentioning of the command sends shivers down their⟪ sp⟫ines.
-  solar masses at the center of our Milky Way.⏎⏎⟪St⟫ellar black
-  make it all right.⏎⏎Shake some Action –⟪ Fl⟫amin’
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
- ⏎⏎9 Answers 9⏎⏎up vote⟦ ⟧  →   Answers 9⏎⏎up vote⟪ ⟫2  (1.00, h8)
-  15 '13 at 12:⟦14⟧  →   '13 at 12:⟪14⟫⏎⏎  (1.00, h8)

### L4 kv5

#### L4 kv5 c108 (head h11) — work 0.019, rate 0.484 | cos(k, init)=0.36, cos(q, init)=0.30, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`:  anywhere ·  kinds ·  understandably ·  desperately ·  supposedly ·  admittedly ·  almost ·  specifically  *(init:  ambiance · _TRANSFORM ·  convened · structor ·  constraints)*
- `key S_z`:  anywhere ·  admittedly ·  kinds ·  almost · between ·  together · -ish · something  *(init: _TRANSFORM ·  ambiance · recision · directive · structor)*
- `key R`: atrice · zech · iland · SCO · mah · apolis · Strategy · nas  *(init:  Yours ·  struct ·  Whisper · atrice · emit)*
- `key R_z`: atrice ·  handic ·  impair ·  evidenced · mah · zech · iland ·  brace  *(init: pired ·  Speakers ·  Yours ·  meetup ·  inh)*
- `query S`: /\n\n\n · eva · fra · än · %B · ersed · :'+ · .lbl  *(init: Req · 396 · levant · Required · û)*
- `query S_z`: submitted · .lbl · :'+ · verages · ":[- · %B · ités · .fn  *(init: levant · patible · Req · minster · umed)*
- `query R`: ymb · obble · irit ·  atas · maf · 隐藏 · ahl · ERE  *(init: orp ·  Aires · emit · imonials · ymb)*
- `query R_z`:  atas · obble · 隐藏 · msgs ·  Slots ·  hacking · ymb · .getFirst  *(init: orp ·  inhal ·  colleg ·  Silva ·  Tup)*

**Top keys:**

- I'm not sure what you mean by 'PHP⟪ Email⟫ Migration',
-  of ⏎      time. The mentioning of the command⟪ sends⟫ shivers
-  for 3 timeframes to roughly gauge bias of⟪ market⟫ now.
-  we seen those things on the Internet. Banners⟪,⟫ pop-ups
-  HADOOP-1269⏎⏎DFS Scalability⟪:⟫ namen
-  exhausted and you donor have the means to have it⟪ fixed⟫ or renovated
-  I don't ovulate till after day 20⟪.⏎⏎⟫Any advice
- , yeah.⏎Now can’t you hear me call⟪?⏎⏎⟫Shake

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  materials to sort it out. In the⟦ event⟧  →   sort it out. In the⟪ event⟫ that  (0.95, h10)
-  should slide off like water off a duck⟦'s⟧  →   slide off like water off a⟪ duck⟫'s  (0.71, h11)
- , “it expects what never was and⟦ never⟧  →  it expects what never was and⟪ never⟫ will  (0.64, h10)
- , giving the film its authenticity, also⟦ its⟧  →   the film its authenticity, also⟪ its⟫ imper  (0.58, h10)
-  of all options -- I could be wrong⟦,⟧  →   a third party application, I⟪ think⟫ it  (0.66, h11)
- ⏎Status : Available For Download⏎Last⟦ checked⟧  →   : Available For Download⏎Last⟪ checked⟫ :  (0.70, h10)

#### L4 kv5 c22 (head h10) — work 0.018, rate 0.509 | cos(k, init)=0.28, cos(q, init)=0.11, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`: )'],\n ·  ^= ·  })\n\n\n · "}),\n · "}\n\n · ()")\n · />.\n\n · ','=',  *(init:  })\n\n\n · __)\n\n\n · '\n\n\n · ...\n\n\n · …\n\n\n)*
- `key S_z`:  ^= · .parametrize · ANTE · ()")\n · -----------\n · .portal · .Std · />.\n\n  *(init:  princes · -functional ·  garment · %'\n ·  retailer)*
- `key R`: ressing ·  pity ·  eff ·  when · dig ·  myself ·  everyone ·  someone  *(init: essen · unter ·  specializing · radi · lim)*
- `key R_z`: ressing ·  when · STDOUT ·  eff ·  pity · pillar · dig ·  Pitt  *(init: unter · lim ·  specializing · essen ·  anywhere)*
- `query S`:  freaking ·  weird ·  scary ·  abound ·  scared ·  officially ·  glorious ·  bigger  *(init:  geopol ·  fines ·  lobbying ·  Rockies ·  cheaper)*
- `query S_z`:  freaking ·  trash ·  color ·  weight ·  nerd ·  Helpful ·  abound ·  legit  *(init:  geopol ·  Trades ·  fines ·  lobbying ·  Rockies)*
- `query R`:  business ·  only ·  it ·  entirely ·  image · .That ·  courses ·  people  *(init:  here · icularly ·  asset · udging · alling)*
- `query R_z`:  business · .That ·  it ·  only ·  entirely ·  image ·  courses · -only  *(init:  asset · icularly · alling · udging · =color)*

**Top keys:**

-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  level — men who could think and act independently.⟪ The⟫ totalitarian system
-  in Atlanta and only two in St. Louis.⟪ The⟫ different counties
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  intelligence operations across the region and control natural resources.⟪ The⟫ US has
- , it is unlikely you would die from it.⟪ The⟫ general consensus
-  risk from the calamitous effects of climate change.⟪ The⟫ new study

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , price point for kids is important as⟦ is⟧  →   point for kids is important as⟪ is⟫ being  (0.81, h10)
-  of faux-gravitas that has the⟦ added⟧  →  -gravitas that has the⟪ added⟫ irrit  (0.54, h10)
-  people were deprived of independent thought. It⟦ was⟧  →   deprived of independent thought. It⟪ was⟫ thereby  (0.31, h10)
-  'terrorist'. Besides what does it⟦ matter⟧  →  ist'. Besides what does it⟪ matter⟫ to  (0.68, h10)
-  bitter which he showed he was, was⟦ a⟧  →   he showed he was, was⟪ a⟫ display  (0.39, h10)
- s during fierce climate conditions, for example⟦,⟧  →   fierce climate conditions, for example⟪,⟫ an  (0.71, h10)

#### L4 kv5 c1 (head h10) — work 0.015, rate 0.404 | cos(k, init)=0.34, cos(q, init)=0.31, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`:  The · The ·  THE · :The · …the ·  the · nThe · >The  *(init: ,\n\n\n\n ·  Ann · \n  \n ·  Kardashian ·  ann)*
- `key S_z`: ”. · .tif ·  如 · Ä · ». ·  Alle · . · tbody  *(init:  dej · stash ·  Linkedin ·  crossword · 今)*
- `key R`:  slightest · oretical · ubs ·  continu · fts ·  unfortunately · apy · “He  *(init:  :( · otope · asn ·  Monaco · otts)*
- `key R_z`:  unfortunately ·  Essay · fortunately ·  fanc · apy · opened · Opened ·  ****  *(init:  :( · Given ·  Autism ·  Monaco ·  Artist)*
- `query S`:  murky ·  thankfully ·  omnip ·  lust ·  erratic ·  mundane ·  brilliant ·  drastically  *(init:  inspiration ·  lovely · 人 ·  strangers ·  Heavenly)*
- `query S_z`:  crystal ·  omnip ·  murky ·  lust ·  tweaks ·  thankfully ·  spiritual ·  mundane  *(init:  blessed · _people ·  tutti · neath · 人)*
- `query R`:  while ·  or ·  While · nik ·  and ·  classified ·  ()\n\n · Paper  *(init:  trivia ·  infinity ·  colored ·  living ·  richest)*
- `query R_z`:  While ·  while ·  classified · Paper ·  Adams ·  ()\n\n ·  (+ · While  *(init:  trivia ·  infinity ·  help ·  creatures ·  shade)*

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

-  to sort it out. In the event⟦ that⟧  →   it out. In the event⟪ that⟫ the  (0.60, h10)
-  change is killing humans around the world.⏎⏎⟦More⟧  →   killing humans around the world.⏎⏎⟪More⟫ than  (0.39, h10)
-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.69, h11)
-  531 530 PART IV HIG⟦HER⟧  →  ⟪Gain⟫ up  (0.63, h10)
- , and insightful decision-making.⏎⏎For those⟦ of⟧  →   insightful decision-making.⏎⏎For those⟪ of⟫ us  (0.37, h10)
-  reveals your individual fate or destiny. As⟦ soon⟧  →   individual fate or destiny. As⟪ soon⟫ as  (0.37, h10)

#### L4 kv5 c110 (head h11) — work 0.014, rate 0.420 | cos(k, init)=0.51, cos(q, init)=0.75, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`:  blog · -article ·  Artikel ·  Blog ·  Please ·  article · (http · !!!!  *(init: １０ · -reply ·  gep · ้อ ·  コ)*
- `key S_z`: -article ·  comentario ·  Artikel · <!-- · @return ·  commentaire · .Thread · Wiki  *(init:  gep · @hotmail · creativecommons · elpers · :right)*
- `key R`: za ·  Editorial ·  Topic · forum · das · /topic ·  Discussion · ETA  *(init:  anywhere ·  here ·  anybody · zens · tes)*
- `key R_z`: blog ·  Editorial · /comments · za ·  Publish ·  publish ·  citations · /topic  *(init:  anywhere ·  here ·  hot ·  anyone ·  any)*
- `query S`:  Hive · /perl · _banner ·  permalink ·  NG ·  posting · ="../../ ·  Please  *(init: .net ·  permalink · _banner ·  esta · .I)*
- `query S_z`: /perl · _banner ·  permalink · :flutter ·  Hive · malink · (QWidget · Submit  *(init: .net ·  permalink · malink ·  esta · .de)*
- `query R`:  posts ·  vot ·  Disqus ·  posted ·  posting ·  Posting · forum ·  Blogger  *(init:  Disqus · oter ·  Blogger ·  coment ·  Posting)*
- `query R_z`:  posts ·  posted ·  posting ·  vot ·  Disqus ·  Blogger ·  Posting · forum  *(init:  spam ·  Disqus ·  mast · oter ·  Blogger)*

**Top keys:**

-  easy and fast.⏎⏎This is not another of those⟪ posts⟫ that you
- .⏎⏎Thanks in advanced!!⏎⏎share¦improve this⟪ question⟫⏎⏎9
-  without any data loss.⏎⏎share¦improve this⟪ question⟫⏎⏎2
-  has a challenge out to which I actually want to⟪ post⟫ a response
-  mistakes. It turns out that this solar tiny house⟪ article⟫ is probably
-  – Flamin’ Groovies⏎⏎⏎⏎In my last⟪ blog⟫ post I
-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
- ing/⏎⏎Other suggestions?⏎⏎share¦improve this⟪ question⟫⏎Care

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  15 '13 at 12:⟦14⟧  →   minor variables like this. –⟪ ⟫ ch  (0.26, h11)
- improve this answer⏎I upv⟦oted⟧  →  !!⏎⏎share¦improve this⟪ question⟫⏎⏎  (0.15, h11)
- , you'll find more options.⏎⏎share⟦¦⟧  →   question⏎⏎2 Answers 2⟪⏎⏎⟫I  (0.32, h11)
-  Ebisu Chuugaku — solarblade⟦ @⟧  →  atari⏎⏎Would love a⟪ comment⟫ every  (0.21, h11)
- 9-04-20 20:⟦21⟧  →   Cross by Diana Gabaldon⟪ Online⟫⏎⏎⏎⏎  (0.09, h11)
-  you, Indian Idol!⏎⏎⏎megan said⟦...⏎⏎⟧  →   Indian Idol!⏎⏎⏎megan said⟪...⏎⏎⟫i  (0.80, h10)

### L4 kv6

#### L4 kv6 c73 (head h13) — work 0.041, rate 0.398 | cos(k, init)=0.23, cos(q, init)=0.56, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe ·  the · _the ·  The ·  THE · /the · -The · nThe  *(init:  the · ...">\n · __))\n · %"),\n · ,),\n)*
- `key S_z`: \tthe · /the · _the · InThe · -the ·  By · -The ·  THE  *(init:  the ·  The · the · The ·  THE)*
- `key R`: hone · ember · eto ·  slightest ·  general ·  saying · yn · egra  *(init:  faces · ses ·  beginning · _faces ·  slightest)*
- `key R_z`:  th ·  what ·  L · eto ·  marrow ·  ears ·  saying · ท  *(init:  beginning ·  faces · __, · _faces ·  Ark)*
- `query S`:  hum ·  objectively ·  precious ·  publicly ·  hopefully ·  mature ·  fully ·  deflect  *(init: perhaps ·  nowhere ·  anywhere ·  perhaps ·  wholly)*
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

- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.90, h13)
-  care, but no warranty, express or⟦ implied⟧  →  ⟪Learn⟫ About  (0.69, h13)
- 1000⏎up to 92%⏎⟦Minimum⟧  →  ⟪Gain⟫ up  (0.68, h13)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.85, h13)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  ⟪Crow⟫dfunding  (0.73, h13)
- . The new study, while rough around⟦ the⟧  →  ⟪New⟫ Research  (0.35, h12)

#### L4 kv6 c45 (head h13) — work 0.031, rate 0.420 | cos(k, init)=0.60, cos(q, init)=0.79, cos(k, q)=+0.37

**Lens reads (trained; init in parentheses):**

- `key S`: .\r\n\r\n ·  ).\n\n · '\r\n\r\n · @\n\n · ');\n\n · .");\n\n · ")\r\n\r\n · .")\n\n  *(init: .\r\n\r\n · 。 · /.\n\n · .< · =""/>\n)*
- `key S_z`: .\r\n\r\n · .\r\n · #\n\n · 。</ · '})\n · .</ · @\n\n · .");\n\n  *(init: .< · 。 · .</ ·  . ·  }.)*
- `key R`: oa ·  hereby · audi ·  however · FFE ·  Attached · oft ·  edit  *(init: icity ·  Thus ·  However ·  Earlier ·  Even)*
- `key R_z`:  However ·  éc ·  edit ·  however ·  Obviously ·  wohl ·  obviously · However  *(init:  However ·  Thus ·  Even · However ·  But)*
- `query S`:  ...\r\n · \r\n\r\n\r\n ·  Basically ·  \n \n ·  Meanwhile ·  basically · %'\n ·  yeah  *(init:  understandably ·  thankfully ·  anymore ·  really ·  recently)*
- `query S_z`:  ...\r\n · %'\n · \r\n\r\n\r\n · `. · !!!\n ·  \r\n ·  [];\n ·  ...  *(init:  anymore ·  thankfully ·  também ·  really ·  meanwhile)*
- `query R`: :\n\n ·  :\n\n ·  —\n\n ·  Here · –\n\n · ?\n\n ·  But · ：\n\n  *(init:  Paper · reas ·  —\n\n · :\n\n · Paper)*
- `query R_z`:  aunt ·  But ·  :\n\n ·  Here · :\n\n ·  However ·  Also · ：\n\n  *(init:  Paper · Paper ·  paper ·  Also ·  agrees)*

**Top keys:**

-  with a mere 30% humidity qualifies as such⟪.⏎⟫We love
-  I thought the following claim sounds bit out of character⟪.⏎⏎⟫The Gandhi
-  post, but that the information can be really useful⟪).⏎⏎⟫I come
-  deal with the poor should always be through private charity⟪.⏎⏎⟫However,
-  - stem from the proteostasis failure. ⟪⏎⏎⟫My group
-  to sing. But its way more than that too⟪.⏎⏎⟫Take last
-  beliefs and values the greater disruptive the Uranus transit⟪.⏎⏎⟫Some common
-  These associations increase the effective impact of your message overall⟪.⏎⟫Perspectives

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  put it right in front of the users⟦."⏎⏎⟧  →   believe I know what people want⟪."⏎⏎⟫War  (0.34, h13)
-  does not necessarily assure you the correct prediction⟦.⏎⏎⟧  →   you to be for someone else⟪.⏎⏎⟫To  (0.34, h13)
-  position as a leader in the furniture market⟦.⟧  →   able to save his furniture business⟪.⏎⏎⟫Gu  (0.19, h13)
-  is very important, especially for large families⟦."⟧  →   important, especially for large families⟪."⟫ Family  (0.21, h13)
-  laser fibers are used through the working channels⟦.⏎⏎⟧  →   relief of the obstructed duct⟪.⏎⏎⟫Def  (0.33, h13)
-  trade war with the world involves multiple battles⟦.⟧  →   needs China more than vice versa⟪.⏎⏎⟫Timeline  (0.17, h13)

#### L4 kv6 c99 (head h12) — work 0.017, rate 0.535 | cos(k, init)=0.08, cos(q, init)=0.76, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`: fec · :'+ ·  Fuk ·  fec ·  Kö ·  Nak ·  Dek · ł  *(init:  very ·  cents ·  fairly ·  paragraphs ·  bucks)*
- `key S_z`: :'+ · fec ·  Dek ·  tearDown · lo ·  fec ·  Fuk ·  EXCEPTION  *(init:  cents · bable ·  fairly ·  bucks ·  abstraction)*
- `key R`: aster ·  deactivate · acies · isl · agar · ajan ·  Fac · ASTER  *(init: \x80 · pace · road · об · achel)*
- `key R_z`:  deactivate · aster · acies ·  Fac ·  Ski · ajan · agar ·  recess  *(init: € ·  allowable · amics · \x80 ·  cosm)*
- `query S`:  largely ·  mainly ·  ironically ·  presumably ·  understandably ·  hopefully ·  widely ·  obviously  *(init:  largely ·  hopefully ·  mainly ·  principally ·  supposedly)*
- `query S_z`:  vaguely ·  ironically ·  admittedly ·  envisioned ·  widely ·  mainly ·  presumably ·  obviously  *(init:  vaguely ·  purposely ·  supposedly ·  ironically ·  glance)*
- `query R`: \n \n · UTO · itat ·  \n ·  sav ·  ### · ODO · itize  *(init: UTO · &C ·  sav · &amp · .it)*
- `query R_z`:  ### ·  sav · \x08 · _TODO · \t\n ·  deactivate · /oauth · ,\\\n  *(init: (ag ·  aff ·  ag · CRC · .it)*

**Top keys:**

-  thrive due to the abundant supply of cheap timber paired⟪ with⟫ relatively cheap
- ?⏎⏎⏎⏎⏎⏎⏎548 567 624 719 ⟪852⟫ 102
-  Chuck E. Cheese's is more of a special⟪ occasion⟫ thing,"
-  as I don't see how PHP fits into the⟪ equation⟫.⏎⏎That
-  just enough to keep me reading. And I will⟪ admit⟫, by
-  fire but filled with a column of smoke that seemed⟪ to⟫ come in
- ists⏎⏎This guide addresses tourist crime, beginning by⟪ describing⟫ the problem
-  other close ally in the region, under the pretext⟪ of⟫ humanitarian operations

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to keep me reading. And I will⟦ admit⟧  →   me reading. And I will⟪ admit⟫,  (0.87, h12)
- .⏎⏎Your children’s bicycles are stolen out⟦ of⟧  →   children’s bicycles are stolen out⟪ of⟫ your  (0.76, h12)
-  to the abundant supply of cheap timber paired⟦ with⟧  →   abundant supply of cheap timber paired⟪ with⟫ relatively  (0.82, h12)
-  ally in the region, under the pretext⟦ of⟧  →   the region, under the pretext⟪ of⟫ humanitarian  (0.66, h12)
-  on the social behavior of squirrel monkeys with⟦ frontal⟧  →   social behavior of squirrel monkeys with⟪ frontal⟫ lesions  (0.77, h12)
-  filled with a column of smoke that seemed⟦ to⟧  →   a column of smoke that seemed⟪ to⟫ come  (0.70, h12)

#### L4 kv6 c59 (head h12) — work 0.016, rate 0.580 | cos(k, init)=0.19, cos(q, init)=0.20, cos(k, q)=+0.61

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably ·  principally ·  largely ·  very ·  primarily ·  mainly ·  supposedly ·  mostly  *(init: 387 ·  documentary ·  respondent ·  compiling · 378)*
- `key S_z`: ’y · _focus · same · ize · inition ·  pund · qml ·  configs  *(init:  compiling ·  respondent · 387 ·  domicile · _FILL)*
- `key R`: &C · ritt · etat ·  Independ · ippo · anka · +S · opp  *(init: soever · undry · itable ·  Err · ayout)*
- `key R_z`: gx · ritt · _scheme · _ros · \tps ·  lr · cosystem · ';  *(init: ayout ·  Estado ·  Consort · unched ·  Err)*
- `query S`:  today ·  fulfill ·  soon ·  mainly ·  understandably ·  nowadays ·  merely ·  sensed  *(init: Respond ·  investigations ·  investigation ·  survey ·  pap)*
- `query S_z`:  fulfill ·  today ·  constitute ·  assorted ·  sensed ·  nowadays ·  glance · ize  *(init:  pap · Respond · oll · 387 · OSP)*
- `query R`:  neighborhood ·  neighbourhood · &amp ·  aff · etat · UTO · k · \n \n  *(init: dens ·  Osw · den · routine · ian)*
- `query R_z`:  aff · k · kc · CRC · -body ·  neighborhood ·  unint · \n     \n  *(init: dens · -ios · den · timezone ·  Ellis)*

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

- ism and psychotherapy⏎⏎Four Noble Truth⟦s⟧  →   psychotherapy⏎⏎Four Noble Truth⟪s⟫⏎  (0.67, h12)
-  Thomas Jefferson:⏎⏎“If a nation expects to⟦ be⟧  →  :⏎⏎“If a nation expects to⟪ be⟫ ignorant  (0.72, h12)
-  with fire. Beijing is unlikely to capit⟦ulate⟧  →  . Beijing is unlikely to capit⟪ulate⟫ in  (0.81, h12)
- ademic article⏎  • Show author(s⟦)⟧  →  ⏎  • Show author(s⟪)⟫ (  (0.55, h12)
- .JPG⏎Scientific classification⏎Kingdom⟦:⟧  →  Scientific classification⏎Kingdom⟪:⟫ Animal  (0.77, h12)
- ARUTO, but I have not come⟦ across⟧  →  , but I have not come⟪ across⟫ a  (0.58, h12)

### L4 kv7

#### L4 kv7 c117 (head h14) — work 0.027, rate 0.443 | cos(k, init)=0.54, cos(q, init)=0.87, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`: .\r\n\r\n · ”.\n\n ·  '). · :") ·  ""). · .).\n\n · !". ·  ).\n\n  *(init: cite · DataType ·  attacked ·  emotions ·  exclaimed)*
- `key S_z`:  '). · 。</ ·  ""). · /'. · ".\n\n · ).</ · ).\n\n · .\n\n  *(init: cite · !</ · .</ · DataType · .fromString)*
- `key R`: /.\n\n · reas · .\n\n · 。\n\n · elpers ·  hereby · %.\n\n · afil  *(init: lator · :\n\n · .\n\n ·  About · inem)*
- `key R_z`: /.\n\n · 。\n\n · %.\n\n · .\n\n · elpers · 165 ·  Deze · 94  *(init: .\n\n · :\n\n ·  About · "),\n\n · lator)*
- `query S`: “. · .". · %). · !!!!! ·  """. · %. ·  ]. · !".  *(init: “. · %). · .". · ]'). ·  {}'.)*
- `query S_z`: %. · “. · %). · .". · ”. · ". · !!!!! ·  """.  *(init: ”. · “. · %). · `). · %.)*
- `query R`: \xa0 · \xa0\xa0 · \xa0\xa0\xa0 · :\n\n ·  However · –\n\n ·  Finally · ible  *(init: :\n\n · \xa0 ·  :\n\n · \xa0\xa0 · \xa0\xa0\xa0)*
- `query R_z`:  However ·  Karl ·  Although ·  It ·  While ·  Finally ·  The ·  This  *(init: :\n\n ·  However · ：\n\n ·  "." · \ufeff\n\n)*

**Top keys:**

-  not worth it, simply to make a better cocktail⟪.⏎⏎⟫Cock
-  I thought the following claim sounds bit out of character⟪.⏎⏎⟫The Gandhi
-  to disagree,' settling their differences as friends and allies⟪.⏎⏎⟫    At
- -tech manufacturing approach could sell similar products at lower prices⟪.⏎⏎⟫In addition
- 12018, as the scientists wrote in the study⟪.⏎⏎⟫Equipped
-  the central means by which totalitarian regimes control their populace⟪.⏎⏎⟫To do
-  post, but that the information can be really useful⟪).⏎⏎⟫I come
-  you can follow same process on any other client too⟪.⏎⏎⟫  

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to increase labor rates as well as costs⟦.⟧  →   sell similar products at lower prices⟪.⏎⏎⟫In  (0.61, h14)
- , a position he has no business playing⟦.⟧  →  , whose range continues to decline⟪.⏎⏎⟫R  (0.52, h14)
-  of snow or a tempest, maybe⟦.⟧  →   for the materials that you need⟪.⏎⏎⟫House  (0.66, h14)
-  practical arrangements in both military and civilian fields⟦.⟧  →  -Israel Peace Treaty (1979⟪).⏎⏎⟫     (0.18, h14)
-  link it does not sound applicable at all⟦.⟧  →  agh Jan 15 '13⟪ at⟫   (0.24, h14)
- ol does work in a lot of people⟦.⟧  →   coffee - a caffeine withdrawal headache⟪.⏎⟫You  (0.23, h14)

#### L4 kv7 c2 (head h15) — work 0.022, rate 0.468 | cos(k, init)=0.04, cos(q, init)=0.02, cos(k, q)=-0.25

**Lens reads (trained; init in parentheses):**

- `key S`:  largely ·  mainly ·  understandably ·  primarily ·  guys ·  mostly ·  widely ·  desperately  *(init: onne · ryn · _coeffs · REA · iska)*
- `key S_z`:  largely ·  mainly ·  primarily ·  lugar ·  purely ·  almost ·  figured ·  mostly  *(init: onne · inite · onta · adius · _accel)*
- `key R`: ensa · atatype ·  [...]\n\n · iddleware ·  Coun ·  forwards · subject ·  neighbourhood  *(init:  Passed · .Sm · ailer · aseline · aler)*
- `key R_z`: atatype ·  forwards · .two · /utils · Western · Won · ensa ·  pcs  *(init:  Passed · _Get ·  passed · 095 · 096)*
- `query S`: ."\n\n\n · )))\n\n · ()))\n\n ·  })\n\n\n · "}\n\n · .)\n\n\n\n · ']);\n\n · !")\n\n  *(init: )'],\n · ')}\n · ))):\n · ')):\n ·  )),\n)*
- `query S_z`: ."\n\n\n · .\n\n · )))\n\n · "}\n\n · }"\n\n · ']);\n\n · $")\n ·  })\n\n\n  *(init: уст · ')):\n · ":{\n · '):\r\n · "]:\n)*
- `query R`: rier ·  inher ·  inherit ·  {}),\n · riers · .call ·  ourselves · rames  *(init: ?;\n · {\n ·  &\n ·  \\\\\n · ivery)*
- `query R_z`: rier ·  inher ·  {}),\n ·  Loader · .TIME · .= ·  inherit · .call  *(init: {\n ·  \\\\\n ·  ix · .{ ·  {\n)*

**Top keys:**

- , last was 34 days previous was 33⟪ and⟫ I don
- 3 timeframes to roughly gauge bias of market now⟪.⟫ Similarly,
-  we seen those things on the Internet. Banners⟪,⟫ pop-ups
-  14 May 1948, American President Truman⟪ extended⟫ recognition to
-  I’ve Heard⏎⏎You hear someone pr⟪ying⟫ at your
-  to resist⏎⏎Gabrielle Marion-Rivard⟪ and⟫ Alexandre Land
-  Store Concepts Paper Sonora, Mexico was the ideal⟪ location⟫ for Guill
- 4th Birthday!⏎⏎On April 1st,⟪ little⟫ Miss Gr

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .⏎⏎Thanks in advanced!!⏎⏎share¦im⟦prove⟧  →   in advanced!!⏎⏎share¦im⟪prove⟫ this  (0.50, h14)
-  without any data loss.⏎⏎share¦im⟦prove⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (0.39, h14)
-  materials to sort it out. In the⟦ event⟧  →   sort it out. In the⟪ event⟫ that  (0.65, h14)
-  self-interest of those who make it and⟦ those⟧  →   the enlightened self-interest of those⟪ who⟫ make  (0.54, h15)
-  choice should slide off like water off a⟦ duck⟧  →   slide off like water off a⟪ duck⟫'s  (0.50, h14)
- ? Would soy balance me out?⏎no⟦ reactions⟧  →   soy balance me out?⏎no⟪ reactions⟫⏎⏎  (0.79, h15)

#### L4 kv7 c36 (head h15) — work 0.019, rate 0.398 | cos(k, init)=0.47, cos(q, init)=0.71, cos(k, q)=+0.50

**Lens reads (trained; init in parentheses):**

- `key S`:  NEWS ·  remix · Editor · banner ·  hiatus · editor · {: ·  rss  *(init: -url · ictured · Watch · (Photo · {:)*
- `key S_z`:  gep · /favicon · {: · ้อ · editor ·  rss · youtu · &page  *(init: ictured · -url · _-_ · {: · (This)*
- `key R`: .lu · yn · else ·  foregoing · арт · atus · awa · elo  *(init: quette ·  Getty · .ly · ub · opic)*
- `key R_z`:  medio ·  udp · .m · else ·  yaml · арт · elo · 403  *(init: quette ·  Getty · 403 ·  orange · 253)*
- `query S`: talk ·  THIS ·  !\n · iasco ·  NEWS ·  antics ·  más · ´s  *(init:  !\n · !\r\n · ~\n · :)\n · ,...\n)*
- `query S_z`: talk · azione ·  !\n · :)\n · Ltd · ***\n · )(\n · ---</  *(init:  +\n ·  '\n ·  --\n ·  !\n · )(\n)*
- `query R`: \xa0 ·  \xa0 \xa0 · \xa0\xa0\xa0\xa0 ·  >>\n\n ·  #: ·  \xa0 · \xa0\xa0 · \xa0\xa0\xa0  *(init:  #: · N · .svg ·  ¦ · \tN)*
- `query R_z`: .: ·  \xa0 \xa0 ·  \xa0 ·  >\n\n ·  GS ·  >>\n\n ·  #: ·  │  *(init:  >\n\n · .N · N ·  Logo · .PNG)*

**Top keys:**

- , 2013) - News -⏎Switch Lights⟪⏎⏎⟫The lights
- geny.onishchenko@uib.no⏎⟪ ⟫ • Phone
-  Shiritsu Ebisu Chuugaku — solarblade⟪ @⟫ 6
- Translated by: Aoitenshi⏎⏎« Prev⟪ Chapter⟫ ¦ Main
- Issue link:⏎⏎Contents of this Issue⏎⏎⏎Page ⟪29⟫ of 
-  at Albany, SUNY⏎Site Menu ▼⟪⏎⏎⟫Crimes
-  : 21 Minutes ago!⏎⏎The Fiery Cross⟪ Reviews⟫⏎⏎ 
-  Johnson JR. Escherichia coli Cluster Evaluation⟪.⟫ Emerg

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , such as calling foreign. will be⟦ updated⟧  →   as calling foreign. will be⟪ updated⟫ as  (0.57, h15)
-  you need, at what frequency.⏎⏎share⟦¦⟧  →  Other suggestions?⏎⏎share¦im⟪prove⟫ this  (0.32, h15)
-  thank you, Indian Idol!⏎⏎⏎megan⟦ said⟧  →  , Indian Idol!⏎⏎⏎megan⟪ said⟫...⏎⏎  (0.35, h15)
-  if it was a production server.)⏎⏎share⟦¦⟧  →   in advanced!!⏎⏎share¦im⟪prove⟫ this  (0.25, h15)
- , you'll find more options.⏎⏎share⟦¦⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (0.23, h15)
-  of his philosophy.⏎⏎⏎anilkurup⟦ said⟧  →   17, 2013⟪⏎⏎⟫G  (0.32, h15)

#### L4 kv7 c107 (head h15) — work 0.018, rate 0.530 | cos(k, init)=0.20, cos(q, init)=0.46, cos(k, q)=+0.49

**Lens reads (trained; init in parentheses):**

- `key S`:  })\n\n\n · ANTE · "}\n\n · __)\n\n\n · ','=', · ":{\n ·  ^= · />.\n\n  *(init: ]'). · ')]\n · ").\n · )).\n · '))\n)*
- `key S_z`: ANTE · ерж ·  ^= · -----------\n · _BLOCKS · _modal · .parametrize · /DTD  *(init: tbody · ]'). · '). ·  ==== · ’.)*
- `key R`:  when · ressing · dig ·  eff ·  it ·  ourselves ·  herself · -related  *(init: installer · #. ·  fierc ·  selves ·  dawn)*
- `key R_z`:  when · ressing ·  eff ·  it · dig ·  we · -related · .)\n\n  *(init: installer ·  dawn ·  fierc ·  virtually ·  Dist)*
- `query S`:  weird ·  deserves ·  deserve ·  doesnt ·  harming ·  helping ·  innovate ·  things  *(init:  may · ’ve ·  Want · >Note ·  largely)*
- `query S_z`:  it · .ensure ·  do ·  does · connecting ·  doesnt ·  hacer · (images  *(init: >Note · 場 ·  may · +: · ’s)*
- `query R`:  anywhere · h ·  literally ·  fingers ·  anything ·  really ·  itself ·  somewhere  *(init: \xa0 · \xa0\n · \xa0\xa0\xa0 · \xa0\xa0 ·  \xa0)*
- `query R_z`:  fingers ·  literally ·  The · h ·  anywhere ·  quarters ·  a ·  it  *(init: \xa0\n ·  \xa0 · >>\n\n · \xa0 · identally)*

**Top keys:**

- Block() does not need to hold the global FS⟪Names⟫ystem lock
-  going to need to find a way to work around⟪ Eth⟫ier's
-  put it right in front of the users."⏎⏎Mart⟪ell⟫ Brothers Studios
-  … everyone had their own zoning and ordinances. In⟪ St⟫. Louis
-  few times for each hole.⏎⏎After the six holes⟪ were⟫ drilled,
-  thanks to modern methods of communication, it is possible⟪ to⟫ mechanize
-  creates the central conflict in the film when she pulls⟪ Martin⟫ out of
-  characteristic of a lily flower. Instead, an⟪ orch⟫id flower

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to be gone for good... Do you⟦ want⟧  →   protect? Do you want them⟪ to⟫ be  (0.40, h15)
-  thanked them (well, most of⟦ them⟧  →  them (well, most of⟪ them⟫ did  (0.57, h15)
-  to call one a mid morning, or⟦ mid⟧  →   decide to call one a mid⟪ morning⟫,  (0.80, h15)
-  to modern methods of communication, it is⟦ possible⟧  →   can dispense with such men⟪;⟫ thanks  (0.16, h15)
-  adore you have already been wishing for or⟦ perhaps⟧  →   have already been wishing for or⟪ perhaps⟫ an  (0.53, h15)
-  His perspective, you won't recognize what⟦ He⟧  →  't look at things from His⟪ perspective⟫,  (0.45, h15)

### L9 kv0

#### L9 kv0 c92 (head h0) — work 0.068, rate 0.462 | cos(k, init)=0.26, cos(q, init)=0.52, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  })\n\n\n ·  ----------------------------------------------------------------------\n · ---------------------------------------------------------------------- · \')")\n · "}\n\n · ----------------------------------------------------------------------\n · ".\n\n\n\n · }")\n\n  *(init:  meticulously ·  proliferation ·  longitudinal ·  unanimous ·  tirelessly)*
- `key S_z`: =end · ---------------------------------------------------------------------- ·  ----------------------------------------------------------------------\n ·                                                                                             · ------------------------------------------------ ·                             ·  -------------------- · ----------------------------------------------------------------------\n  *(init:  kinase ·  tqdm ·  whisk ·  seismic ·  longitudinal)*
- `key R`: iali · iamo · reau · uely · oki · engu · conciliation ·  caveat  *(init: monic · \xa0 · hap ·  hence ·  :\n\n\n\n)*
- `key R_z`:  caveat · conciliation · uely · _sort ·  fim · 。\n\n · etheless · iali  *(init:  Therefore ·  hence · monic ·  Hence ·  :\n\n\n\n)*
- `query S`:  hopefully ·  abound ·  understandably ·  somehow ·  largely ·  vastly ·  elsewhere ·  thankfully  *(init:  abound ·  understandably ·  blockbuster ·  onslaught ·  notoriously)*
- `query S_z`:  whim ·  caveat ·  elsewhere ·  overshadow ·  shimmer ·  abound ·  swirling ·  unten  *(init:  Shutterstock ·  brilliance ·  overshadow ·  plateau ·  abound)*
- `query R`: .\n\n · :\n\n ·  *** ·  provided ·  just ·  that · fully ·  I  *(init: . · .\n\n · :\n\n · itious ·  that)*
- `query R_z`: .\n\n ·  *** ·  just · . ·  provided ·  I ·  simply ·  that  *(init: . · .\n\n · itious ·  that ·  but)*

**Top keys:**

-  off guard—and sometimes careless—while on vacation.⟪ Finally⟫, tourists
-  blog post. Also it would be very silly.⟪ However⟫, in
-  saying as much by Business Editor Todd Wasserman.⟪ Yet⟫ this feature
-  games, more sophisticated menus, toys, etc.⟪,"⟫ says Darren
-  league will transform them into quasi-governmental agencies.⏎⏎⟪And⟫ if they
-  we dont do something about climate change or adapt,⟪ said⟫ Ana V
- , thereby avoiding fruitless investigative efforts (1).⟪ However⟫, whether
-  and not mooch off others or the government.⟪ However⟫, the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎Add New Page⏎⏎Ad blocker interference⟦ detected⟧  →  ⟪Arm⟫chair  (0.89, h0)
- ? Would soy balance me out?⏎no⟦ reactions⟧  →  ⟪S⟫oya  (0.83, h0)
-  Available For Download⏎Last checked : ⟦21⟧  →  ⟪Read⟫ The  (0.79, h0)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  ⟪Crow⟫dfunding  (0.94, h0)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.98, h0)
- 0⏎up to 92%⏎Minimum⟦ deposit⟧  →  ⟪Gain⟫ up  (0.89, h0)

#### L9 kv0 c89 (head h0) — work 0.043, rate 0.537 | cos(k, init)=0.20, cos(q, init)=0.31, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · ']))\n\n · _estimators · """\n\n\n · ."\n\n\n · )]\n\n · __)\n\n\n · '))\n\n  *(init:  ks ·  creams · +'\\ ·  iz ·  vz)*
- `key S_z`: .Engine · ories · _EXPR · _THREADS · .SK · ierrez · Scoped · verages  *(init: +'\\ ·  ks · otland ·  thermo ·  iz)*
- `key R`:  when · tier · #elif · !: · .protobuf · .bat · .conv ·  anecd  *(init:  alone ·  or ·  and · resp ·  Alone)*
- `key R_z`:  when · .conv · #elif · .protobuf ·  Storm · =o · .bat ·  tied  *(init:  and ·  alone ·  or · resp ·  AND)*
- `query S`:  freaking ·  flurry ·  sparkle ·  lust ·  glorious ·  pleasures ·  shimmer ·  vastly  *(init:  traditionally ·  mostly ·  harsh ·  aspects · both)*
- `query S_z`:  spanking ·  smelling ·  Spit ·  Shepard ·  splice ·  lust ·  airst ·  greens  *(init: both ·  quat ·  ambush ·  dich · those)*
- `query R`:  inf ·  co · osta ·  either ·  Prote ·  your ·  only ·  too  *(init:  either ·  conventional ·  both ·  Traditional ·  purely)*
- `query R_z`:  co ·  inf · osta ·  Prote ·  too ·  either ·  пол ·  Pra  *(init:  either ·  purely ·  conventional ·  both · either)*

**Top keys:**

- ? Can it look happy? Choose a Jupiter transit⟪.⟫ Carry out
- 13 at 12:42⏎never heard of⟪ the⟫ term "
-  in each of the bolts. I put a fat⟪ washer⟫ on top
-  account to Target account.⏎  5. Thunder⟪bird⟫ will handle
- 's hard to find. Youtube is a search engine⟪,⟫ and video
-  dribbles during stormy climate. Paints dry⟪ quickly⟫ during this
-  term.”⏎⏎He touted a career in the Reserves⟪ as⟫ an
-  her narrow-mindedness and overprotectiveness. Around⟪ the⟫ edges

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  happy? Choose a Jupiter transit. Carry⟦ out⟧  →   Exactly what is the overall forecast⟪?⟫ Can  (0.37, h1)
-  the NFL isn't, the team isn⟦'t⟧  →   isn't, the team isn⟪'t⟫,  (0.44, h1)
-  described in (2), (3)⟦ or⟧  →   activity in addition to work described⟪ in⟫ (  (0.28, h1)
-  swelling into false bulbs that grow leaves,⟦ or⟧  →  tes and their roots grow either⟪ horizontally⟫,  (0.69, h1)
-  build 30 in Atlanta and only two⟦ in⟧  →   able to build 30 in⟪ Atlanta⟫ and  (0.66, h1)
-  spent just as much time getting drinks as⟦ she⟧  →   she spent just as much time⟪ getting⟫ drinks  (0.41, h1)

#### L9 kv0 c117 (head h1) — work 0.028, rate 0.451 | cos(k, init)=0.09, cos(q, init)=0.53, cos(k, q)=+0.41

**Lens reads (trained; init in parentheses):**

- `key S`:  largely ·  currently ·  increasingly ·  fundamentally ·  desperately ·  primarily ·  understandably ·  decidedly  *(init:  tool ·  tech ·  he · tech ·  Tool)*
- `key S_z`: &nbsp ·  plag ·  toda ·  \u200b\u200b ·  predic ·  tant ·  aujourd · 】【  *(init: tech · who · ,it ·  he · jr)*
- `key R`: ?\n\n\n\n · \u200c · &nbsp ·  &# ·   \n\n\n · &quot ·  reversal · \n \n  *(init: ’s · ’re ·  himself · inaire · ’S)*
- `key R_z`: \u200c ·    \n\n ·  \n        \n ·  {\n\n · <Client ·   \n\n\n ·  /\n\n · .white  *(init: ’s ·  STR · ’re · STR · '_)*
- `query S`: """\r\n\r\n · """\n\n · ?\n\n\n\n\n\n · =cv ·  })\n\n\n · ")\n\n\n · ...\n\n\n\n\n\n · })\n\n\n  *(init: ######################################## ·  baseUrl · ######################################################################## · ################################ · ='#)*
- `query S_z`: =cv · ='# · .\n\n\n\n\n\n\n\n\n\n\n\n · #---------------------------------------------------------------- · """\r\n\r\n · ############################################################################ · ",- · hdl  *(init: ################################ · -tab · builtin ·  baseUrl · updated)*
- `query R`:  Hello · Hello · inode ·   \n  \n · lesi · rod · imony · uos  *(init: —he · oir ·  his · nop · ,.)*
- `query R_z`: Hello ·   \n  \n ·  Hello · {\n\n ·  MGM · inode ·  noc · '))  *(init: —he · 。 · ,. · . · —with)*

**Top keys:**

-  institution with a 2 week history of chills⟪ and⟫ non-product
- 2011⏎⏎Black Hole⏎⏎A black hole is⟪ a⟫ region of
-  human-induced climate change is killing humans around the world⟪.⏎⏎⟫More than
- ated to make headlines and causing widespread damages to enterprises⟪.⟫ The truth
-  will be ammended so the evils that ⏎⟪     ⟫ lurk
-  America so that Colombia becomes the regional hub for operations⟪.⟫ On 
-  Brothers Studios, LLC is pleased to announce the launch⟪ of⟫ their 
-  truth is, it was a long time coming --⟪ his⟫ racism was

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Version/s: None⏎    • Fix⟦ Version⟧  →  ⏎    • Affects Version⟪/s⟫:  (0.59, h1)
-  Jefferson, “it expects what never was⟦ and⟧  →   said Jefferson, “it expects⟪ what⟫ never  (0.53, h1)
-  of the people, by the people,⟦ and⟧  →   of the people, by the⟪ people⟫,  (0.73, h1)
- 3) - News -⏎Switch Lights⏎⏎⟦The⟧  →  3) - News -⏎Switch⟪ Lights⟫⏎⏎  (0.67, h1)
-  three generations. These are spaced every eight⟦ to⟧  →  . These are spaced every eight⟪ to⟫ ten  (0.37, h1)
- 't ENJOY it, but he⟦ WAS⟧  →   maybe he just didn't EN⟪JO⟫Y  (0.28, h1)

#### L9 kv0 c91 (head h1) — work 0.020, rate 0.414 | cos(k, init)=0.43, cos(q, init)=0.74, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`:  Harmony · _UNLOCK ·  Disco ·  Hib ·  Loy ·  Din · Snake ·  Xiaomi  *(init: aptive · ög · ür · iad · oins)*
- `key S_z`: _UNLOCK ·  Disco · _INTR · _Se · isé · _Al ·  XCT · succ  *(init: ibri · umer · Ident · iad · êtes)*
- `key R`:  ..., · ™ · ®, · !, ·  (), ·  "," ·  ® · ‘s  *(init: oid · ograph ·  ® · OID · rogate)*
- `key R_z`: !, ·  (), · ™ ·  "," ·  ..., ·  Ltd · ®, ·  Mat  *(init: 004 · oid · rogate ·  debacle · Quote)*
- `query S`:  seemingly ·  officially ·  merely ·  ostensibly ·  Patricia ·  undoubtedly ·  Perhaps ·  admittedly  *(init:  CL ·  TM ·  Hu ·  CA ·  United)*
- `query S_z`:  Patricia ·  Halo ·  Sect ·  United ·  Trio ·  assim ·  Stard ·  entitled  *(init:  Aug ·  CL ·  DIS ·  Atl ·  TM)*
- `query R`:  T ·  E ·  L ·  termed ·  D ·  Care ·  Act ·  called  *(init: odore ·  unnamed ·  L · {}_ · }</)*
- `query R_z`:  T ·  termed ·  E ·  L ·  Tec ·  Care · .setdefault ·  D  *(init:  L · 此 ·  Snow · {}_ ·  Sec)*

**Top keys:**

-  on the species. For example, Phalaen⟪opsis⟫, or
-  August 18, 2013, with Disney⟪ Infinity⟫ and the
-  the cofounder of a product called Yippie⟪Move⟫ that can
-  better cocktail.⏎⏎Cocktails like the Pisco⟪ Sour⟫ and Wh
-  is leagues better than “Karikeiyaku⟪ no⟫ Cinderella
-  the continent without refuelling. The Puerto Sal⟪gar⟫ air base
- ulsa, Okla.-based] Quik⟪Trip⟫ first started
- 8)⏎⏎The Luna Moth (Actias l⟪una⟫) is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the center of the flower, while C⟦yp⟧  →   For example, Phalaen⟪opsis⟫,  (0.50, h1)
- : Skylanders: Swap Force and Call⟦ of⟧  →   take you long: Skylanders⟪:⟫ Swap  (0.28, h1)
-  on the DL, 36-year old⟦ Jame⟧  →   fallen behind the curve. Blake⟪ De⟫W  (0.19, h1)
- ocktails like the Pisco Sour and⟦ Wh⟧  →  Cocktails like the P⟪isco⟫ Sour  (0.33, h1)
-  adjustable A-Frame leg set, called⟦ GAL⟧  →  -Frame leg set, called⟪ GAL⟫ANT  (0.23, h1)
-  in Cap Haitian or the Art⟦ib⟧  →   rail line from Port au⟪ ⟫Prince  (0.16, h1)

### L9 kv1

#### L9 kv1 c63 (head h3) — work 0.030, rate 0.334 | cos(k, init)=0.26, cos(q, init)=0.11, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`: .), · .", · /, · ."), · “, · &, · __), · ;,  *(init:  mostly ·  murky ·  oddly ·  amid ·  roam)*
- `key S_z`: , · ., · ;, · .), · ， · ,’’ · /, · .  *(init:  damit ·  rum ·  refr ·  amid · near)*
- `key R`: /or · /OR · arine · uai ·  perhaps ·  hence ·  indeed · pray  *(init: zt · imes ·  met ·  mt ·  ●)*
- `key R_z`: arine ·  perhaps · /or · /OR ·  hence ·  meet · uai ·  indeed  *(init:  mt · zt · imes · airie ·  ●)*
- `query S`:  arguably ·  largely ·  supposedly ·  abound ·  ostensibly ·  understandably ·  presumably ·  downright  *(init:  lingering ·  highlights ·  largely ·  weird ·  mostly)*
- `query S_z`:  evidently ·  eagerly ·  undoubtedly ·  indispensable ·  shattered ·  sophisticated ·  makeshift ·  presumably  *(init:  deserved ·  simplicity ·  lingering ·  suspense ·  worries)*
- `query R`:  [ ·  '' ·  favorite ·  ` ·  favourite ·  favorites ·  [[ · ...\n\n\n  *(init:  — ·  on · , ·  where ·  during)*
- `query R_z`: ]))\r\n ·  '' · "))\r\n · [R · )\r\n\r\n\r\n · [w · _OC · 591  *(init:  — · , · — ·  on ·  where)*

**Top keys:**

-  the time he refused to rent apartments to black people⟪,⟫ or the
-  true that both the starting rotation and bullpen have struggled⟪,⟫ the Dodgers
-  making it difficult to identify and protect from potential threats⟪.⟫ From some
-  and creating data—and that’s where the story ended⟪.⟫ Systems became
-  like promising the arrival of Christmas and never really delivering⟪,⟫ with higher
-  of the recipe, providing unmatched texture and mouthfeel⟪.⟫ Some of
-  music, but his body heaved ever so slightly⟪ and⟫ settled down
-  values and was characterized by deep friendship and mutual respect⟪.⟫ Both countries

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 3):520. doi:10.⟦320⟧  →  ⟪⏎⏎⟫Volume  (0.87, h3)
-  For Download⏎Last checked : 21⟦ Minutes⟧  →  ⟪Read⟫ The  (0.96, h3)
-  TX -- (SBWIRE) --⟦ ⟧  →  ⟪Crow⟫dfunding  (0.93, h3)
- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.95, h3)
-  luna⏎(Linnaeus,⟦ ⟧  →  ⟪Act⟫ias  (0.89, h3)
-  FRFI 211 Oct / Nov ⟦200⟧  →  ⟪Col⟫omb  (0.88, h3)

#### L9 kv1 c30 (head h3) — work 0.021, rate 0.551 | cos(k, init)=0.51, cos(q, init)=0.24, cos(k, q)=+0.39

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · _estimators · _regex · ']))\n\n · __)\n\n\n · umno · ANTE · """\n\n\n  *(init:  Luckily ·  Also · Im ·  SHE · .Im)*
- `key S_z`: ierrez · ANTE · EndPoint · .generated · _EXPR · tplib · Scoped · =plt  *(init:  Ipsum ·  не ·  uk ·  Loving ·  SHE)*
- `key R`:  when ·  aside · ecd · =o ·  assumption · #elif ·  assumptions · -pro  *(init: enz ·  my ·  prise ·  when ·  shit)*
- `key R_z`:  when · =o · ecd ·  Capcom · -pro ·  assumptions · #elif ·  FLAGS  *(init: enz ·  resale ·  when ·  )\r\n\r\n ·  the)*
- `query S`:  freaking ·  sparkle ·  weird ·  stuff ·  folks ·  nerd ·  poking ·  pretty  *(init:  dont ·  ppl ·  guy ·  mom ·  guys)*
- `query S_z`:  blew ·  poking ·  airst ·  poke ·  blowing ·  soaking ·  suing ·  mop  *(init:  dont ·  ppl ·  doesnt ·  lept ·  tv)*
- `query R`:  here ·  above ·  followed ·  home ·  eventually ·  later ·  this · azine  *(init: [,] · .… ·  yrs ·  haha · .my)*
- `query R_z`:  here ·  above ·  implied ·  followed ·  this · azine ·  eventually ·  later  *(init: [,] · .... · .same · .… ·  messed)*

**Top keys:**

-  clone of your email account on both servers.⏎⏎Altern⟪ately⟫ if you
-  have a VPN set up to the remote office,⟪ (⟫
- " or the dreaded "ninja." In such⟪ cases⟫, everything
-  it became time to drill, just how vacuous⟪ the⟫ surface the
-  narrow-mindedness and overprotectiveness. Around the⟪ edges⟫
-  list of possible side-effects and cautions. For⟪ example⟫, if
-  disrupted under the Uranus transit. Therefore a Jupiter⟪ transit⟫ can bring
-  your link it does not sound applicable at all.⟪ The⟫ market cares

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  happy? Choose a Jupiter transit. Carry⟦ out⟧  →   Choose a Jupiter transit. Carry⟪ out⟫ the  (0.39, h3)
-  the ratio is to be 1 :⟦ ⟧  →   water is 2 : ⟪1⟫.  (0.57, h3)
-   • What type of data are you⟦ trying⟧  →   to capture? If you look⟪ to⟫ trade  (0.71, h3)
-  the NFL isn't, the team isn⟦'t⟧  →   isn't, the team isn⟪'t⟫,  (0.22, h3)
-  or have ever wanted to protect? Do⟦ you⟧  →   concerns me? Do you really⟪ want⟫ everyone  (0.62, h3)
-  a few times for each hole.⏎⏎After⟦ the⟧  →   had to back out a few⟪ times⟫ for  (0.07, h2)

#### L9 kv1 c12 (head h3) — work 0.019, rate 0.436 | cos(k, init)=-0.17, cos(q, init)=0.35, cos(k, q)=+0.34

**Lens reads (trained; init in parentheses):**

- `key S`:  just ·  currently · &nbsp ·  \u200b\u200b ·  today ·  what ·  mainly ·  hopefully  *(init: \n\n    \n · tha · __()\n\n · uhan · ighet)*
- `key S_z`: &nbsp · &amp · &gt · 】【 · &lt ·  \u200b\u200b · </ · ,\\  *(init: hidden · ighet · ythe · uhan · =title)*
- `key R`: &quot ·  &# · ?\n\n\n\n · &nbsp · &# ·  `{ ·  nowrap · ...\n\n\n  *(init: ld · øj ·  juste ·  mortal · abras)*
- `key R_z`: μ ·  ¦\n\n · 」\n\n ·  Á ·  `{ · &nbsp · &# · ‑  *(init: ld ·  mortal ·  GAR · (ft ·  juste)*
- `query S`: """\r\n\r\n · """\n\n · '''\n\n · ?\n\n\n\n\n\n · ')\r\n\r\n · '''\r\n · */\n\n · '))\n\n\n  *(init:  :", ·  Infinite · _Line · _decimal · _cal)*
- `query S_z`: currentIndex · -------------</ · =end · """\r\n\r\n · '''\r\n · '''\n\n · ,'% · --+  *(init: _sentence · _circle · Entered · _creation · =int)*
- `query R`: "x ·  slopes · lesi · inode ·  α · LEASE · {x · MOVED  *(init:  needing ·  ," ·  wich · lesc · README)*
- `query R_z`:  α · "x · {x · alpha ·  slopes · rections ·  las · lesi  *(init:  needing ·  requires ·  requiring ·  ," ·  wich)*

**Top keys:**

-  do know how to connect remotely to another Server running⟪ Windows⟫ Server 
-  analysis, we may use confluence of direction for⟪ ⟫3 time
-  institution with a 2 week history of chills⟪ and⟫ non-product
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- ?⏎⏎After two straight losses to Milwaukee, the Dodgers⟪ are⟫ now 
-  skip on my promise to continue the series on game⟪ writing⟫ on Wednesday
-  Whites and Cocktails⏎⏎Information on the use of⟪ egg⟫ whites in
- 2011⏎⏎Black Hole⏎⏎A black hole is⟪ a⟫ region of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Answers 9⏎⏎up vote 2⟦ down⟧  →  9 Answers 9⏎⏎up⟪ vote⟫   (0.66, h3)
-  Jefferson, “it expects what never was⟦ and⟧  →   Jefferson, “it expects what⟪ never⟫ was  (0.36, h3)
-  the people, by the people, and⟦ for⟧  →   of the people, by the⟪ people⟫,  (0.74, h3)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  ⟪Crow⟫dfunding  (0.94, h3)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.57, h3)
-  N T + D E S I G⟦ N⟧  →  Restaurant Development &⟪ Design⟫⏎⏎  (0.62, h2)

#### L9 kv1 c96 (head h2) — work 0.016, rate 0.404 | cos(k, init)=0.60, cos(q, init)=0.77, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`: \t \n · \n \n ·  ,\n ·  \n \n ·  -->\n · ._\n\n · _\n ·  research  *(init:  undergraduate ·  influenced ·  incorporation ·  sophistication ·  usefulness)*
- `key S_z`: -\n · \t \n ·                             \n · `,\n ·  ,\n ·  \r\n · =\n · \xa0\n  *(init:  dissatisfaction ·  dependence · employment ·  incorporation ·  undergraduate)*
- `key R`: \xa0\xa0\xa0\xa0 · they · \xa0\xa0\xa0 · They · —\n\n · ALAR · Their · ansa  *(init: nero · their · ency · They · listen)*
- `key R_z`: They · —\n\n · ansa · ingroup · ● · ALAR ·  gü ·  Sailor  *(init: nero · listen ·  Garr · https ·  Hawkins)*
- `query S`:  residents ·  servants ·  Residents ·  recogn ·  paints · \n \n ·  paint ·  organise  *(init: \n \n ·  watershed ·  upholstery ·  aggregation ·  Structure)*
- `query S_z`:  recogn ·  Residents · .attach · \n \n ·  Restr · .record · \t \n ·  advertisement  *(init:  watershed · .forEach · .structure ·  ................................ ·  Phrase)*
- `query R`:  impress · ault ·  http ·  Weber · OLS · https · aggio ·  https  *(init: 11 ·  impress · \xa0 · and ·  And)*
- `query R_z`:  Weber ·  impress ·  http ·  If · (Note · ombres · ault · https  *(init: 11 ·  impress ·  And · And · and)*

**Top keys:**

- ceptions that cause schizophrenia is shown in the table below⟪.⏎⏎⟫Causes
-  Sortie⏎⏎We are finally doing something evil-like⟪.⏎⏎⏎⟫It is
-  is what I call the action/activity conundrum⟪.⏎⏎⏎⟫1.
-  imperfections, which are easy enough to live with⟪.⏎⏎⏎⟫Much of
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
- hol, or Pauly ⏎      Shore movies.⟪ ⏎⟫     We
-  burrp, I mean thank you, Indian Idol⟪!⏎⏎⏎⟫megan
-  (edit: I failed you, I’m sorry⟪)⏎⟫Short note

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  her son and the young woman from developing⟦.⏎⏎⏎⟧  →   are easy enough to live with⟪.⏎⏎⏎⟫Much  (0.43, h2)
-  center of the flower that holds the pollen⟦.⏎⏎⏎⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.38, h2)
-  up there forever. Activity is not enough⟦.⏎⏎⏎⟧  →   the action/activity conundrum⟪.⏎⏎⏎⟫1  (0.27, h2)
-  about how to earn cryptocurrencies, firewood⟦.⏎⏎⏎⟧  →   to earn cryptocurrencies, firewood⟪.⏎⏎⏎⟫2  (0.82, h2)
-  been dubbed “the natural Clomid,”⟦⏎⟧  →   “the natural Clomid,”⟪⏎⟫     (0.59, h2)
-  from the barbaric deviation of his philosophy⟦.⏎⏎⏎⟧  →   barbaric deviation of his philosophy⟪.⏎⏎⏎⟫an  (0.67, h2)

### L9 kv2

#### L9 kv2 c65 (head h4) — work 0.121, rate 0.519 | cos(k, init)=0.24, cos(q, init)=0.59, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`: 993 · \ttp · loo · 807 · 850 · 665 · 944 · 897  *(init: ’ll ·  Heal · ambient · 'll · dens)*
- `key S_z`: 993 · 665 · 897 · loo · 944 · yper · rox ·  Rapids  *(init:  inve · -wage · undle · dens ·  Heal)*
- `key R`: able ·  with · , · -era · places · -off ·  clue ·  till  *(init: GLOBALS · bilt ·  clue · chrift · rou)*
- `key R_z`:  Ard ·  with · able ·  leagues · [A · -off · , · -standing  *(init: GLOBALS ·  clue · bilt ·  Axe ·  denial)*
- `query S`:  freaking ·  vastly ·  very ·  purely ·  omnip ·  rightfully ·  highly ·  arguably  *(init:  abound ·  freaking ·  largely ·  badass ·  waving)*
- `query S_z`:  nor · /how ·  Kaz ·  Vor ·  kaz ·  vor ·  kok ·  oxy  *(init:  expres ·  Andreas · illow ·  Pearce ·  booths)*
- `query R`:  pr · , · acco ·  directly · ney ·  Open ·  happy ·  open  *(init: On · -on · yne ·  our ·  On)*
- `query R_z`:  pr ·  directly · , ·  glad ·  readily ·  happy · razier ·  str  *(init: On · -on ·  SB · IV ·  On)*

**Top keys:**

-  each other for 11 years. There's no⟪ telling⟫ what these
- old the expense of your development when it out of⟪ nowhere⟫ self-destruct
-  for weeks.⏎⏎A couple of beginner exercises for in⟪ research⟫ to get
- , which has some features missing in php statd⟪ard⟫ IMAP
-  ALL THE CONTESTANTS DRESSED LIKE i don⟪no⟫ wtf
-  dynamics?⏎⏎When you answer those question you should most⟪ likely⟫ have a
-  narrow-mindedness and overprotectiveness. Around the⟪ edges⟫
- , it is probably best to see how you get⟪ on⟫ with par

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  article as:"Communication and Individual Perception,"⟦ in⟧  →  ⟪Communication⟫ and  (0.86, h4)
-  a recent (and a second not-so⟦-re⟧  →  ⟪Skip⟫ to  (0.72, h4)
- secta⏎Order: Lepid⟦opt⟧  →  ⟪Act⟫ias  (0.89, h4)
-  average adult diet of 8,700⟦ kil⟧  →  ⟪Learn⟫ About  (0.90, h4)
- 2018⏎⏎As 2018 draws⟦ to⟧  →  ⟪Cy⟫ber  (0.95, h4)
-  but remember a powerful is known than not⟦ at⟧  →  ⟪G⟫yn  (0.86, h4)

#### L9 kv2 c119 (head h4) — work 0.065, rate 0.386 | cos(k, init)=0.48, cos(q, init)=0.46, cos(k, q)=-0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  today ·  yesterday ·  hopefully ·  overarching ·  preferably ·  nowadays ·  arguably · however  *(init:  researched ·  experimented ·  researchers ·  researching ·  experimentation)*
- `key S_z`: ...) · /) · )” · +) ·  […] · “, · …) · rangle  *(init:  experimented ·  disappeared ·  collaborated ·  residences ·  executed)*
- `key R`: aped ·  xmlns · duk · antal · quet · wh · DEX · mour  *(init:  sang · ser ·  .\n\n ·  Gio · .what)*
- `key R_z`:  Serg ·  xmlns ·  Ridley ·  ESA · _supplier · utherland ·  Kath · aped  *(init:  .\n\n · .what · .sat · "))\n\n ·  sang)*
- `query S`:  abound ·  arguably ·  onslaught ·  commonplace ·  clientele ·  understandably ·  aftermath ·  worthwhile  *(init:  redevelopment ·  competitiveness ·  countryside · pageTitle ·  ecosystems)*
- `query S_z`: optgroup ·  campground ·  Canadiens ·  attendees ·  crowdfunding ·  palate · ictured ·  thereof  *(init:  countryCode · _capabilities ·  defaultValue · _cleanup · ParameterValue)*
- `query R`: .\n\n · . · , · \n\n ·  personnel · .\n ·  backup ·  fell  *(init: quets · qua · quence · \n\n · stime)*
- `query R_z`: . · .\n\n · , · \n\n · .\n · [ · !\n\n ·  fell  *(init: quence · . · quets · NEW · qua)*

**Top keys:**

- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
-  making it difficult to identify and protect from potential threats⟪.⟫ From some
-  one imap server to another , without any data loss⟪.⏎⏎⟫share¦
-  leverage technology to increase transparency, efficiency, and collaboration⟪.⟫ We adopted
-  favorite videos, then share those videos with their friends⟪.⏎⏎⟫"It's
- -tech manufacturing approach could sell similar products at lower prices⟪.⏎⏎⟫In addition
-  can track down the fitting materials to sort it out⟪.⟫ In the
- ash injury) without direct external trauma to the head⟪.⟫ Many brain

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  sun sets behind a smokestack in Kansas⟦ City⟧  →   a smokestack in Kansas City⟪.⏎⏎⟫The  (0.97, h4)
-  and was characterized by deep friendship and mutual⟦ respect⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.77, h4)
-  is truly the most ridiculous thing I’ve⟦ heard⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.77, h4)
-  VPN connection.⏎⏎share¦improve this⟦ answer⟧  →  share¦improve this answer⟪⏎⏎⟫You  (0.44, h4)
- , Slovakia, for next week's Ivan⟦ H⟧  →  ⟪Wednesday⟫,  (0.88, h4)
-  why Indian Idol is becoming such a compelling⟦ show⟧  →  4 is such a compelling show⟪⏎⏎⟫Let  (0.71, h4)

#### L9 kv2 c120 (head h5) — work 0.058, rate 0.505 | cos(k, init)=0.36, cos(q, init)=0.18, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`: ])\r\n\r\n · ]))\r\n · ))\r\n · )))\r\n ·  )),\n · "))\r\n · }))\n · )'],\n  *(init: ORIES · IBILITY ·                                                           ·                                                             ·  VARIABLE)*
- `key S_z`: . ·  )),\n · "}),\n · ")] · ')),\n · __)\n · ")),\n · "))\r\n  *(init: IBILITY ·  INTERRUPTION · LING · ORIES · ATTER)*
- `key R`: ."]\n · apo · idi · edy · achu ·  ani · oz · iesel  *(init: thon · oro · .nasa ·  alike · eler)*
- `key R_z`: ."]\n ·  Café · .SM · oz · -H · flt ·  Cubs ·  Daly  *(init:  disap · .nasa · business · aset ·  também)*
- `query S`:  Ironically ·  squarely ·  arguably ·  angst ·  abound ·  somehow ·  freaking ·  vastly  *(init: 66 · ;. · …. · ,. ·  🙂)*
- `query S_z`:  selfish ·  CSR ·  Spacer ·  nutshell ·  skulls ·  specular ·  Skinny ·  handshake  *(init: ,. · ½ · -. · …. ·  BLOCK)*
- `query R`: \xa0 · , ·  and ·  ( ·  at ·  for ·  only ·  when  *(init:  also ·  Also ·  vice ·  likewise ·  similarly)*
- `query R_z`:  ( ·  and · , · \xa0 ·  for ·  at ·  only ·  directly  *(init:  Also ·  also ·  vice ·  similarly ·  likewise)*

**Top keys:**

- About Martell Brothers Studios⏎Martell Brothers Studios⟪,⟫ LLC is
-  participate in talks planned for September.This is the start⟪ of⟫ the US
-  for ten minutes, I arrive at Departure Ward⟪ ⟫6.⏎⏎
-  boost fertility.⏎⏎    Soya Isoflavones⟪ are⟫ derived from
- . Along with it was a list of top markets⟪ for⟫ growth that
-  want to remote into.⏎⏎An even less secure option⟪,⟫ if all
-  Award⏎⏎I was recently nominated for the Sisterhood⟪ of⟫ the World
- , on the other hand, is a sniper rifle⟪.⟫ The company

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Instructions :⏎⏎1. The Test is ⟦1⟧  →  ⟪A⟫pt  (0.88, h5)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.96, h5)
-  are present in about 1.3⟦%⟧  →  ⟪Select⟫ Page  (0.90, h5)
-  University at Albany, SUNY⏎Site⟦ Menu⟧  →  ⟪201⟫5  (0.88, h5)
-  owners need to know about valuation⏎⏎Read⟦ time⟧  →  ⟪⏎⏎⟫Support  (0.86, h5)
- inae.[1] It has a⟦ wings⟧  →  ⟪Act⟫ias  (0.87, h5)

#### L9 kv2 c92 (head h5) — work 0.031, rate 0.424 | cos(k, init)=0.36, cos(q, init)=0.76, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  barrage ·  personality ·  melodies ·  powerhouse ·  variants ·  mundane ·  workflow ·  personalities  *(init:  solutions ·  Solutions ·  supplements ·  Solution ·  supplement)*
- `key S_z`:  variants ·  barrage ·  trophy ·  melodies ·  Prototype ·  drafts ·  variant ·  soundtrack  *(init:  solutions ·  supplements ·  Solutions ·  Solution ·  supplement)*
- `key R`: (s · (es ·  of · izes · [s · /con · ats · lets  *(init: aren · rections ·  foll · Advertisement ·  which)*
- `key R_z`:  of · (s · /con · izes · [s · /pr · /int · izations  *(init: aren · rections ·  honoring ·  INST ·  infrared)*
- `query S`:  burgeoning ·  bizarre ·  mainstream ·  freaking ·  mundane ·  older ·  boring ·  weird  *(init:  mainstream ·  Several · Critical · Several ·  fewer)*
- `query S_z`:  boring · male ·  perverse · -inverse · -gray ·  bizarre ·  bland · whose  *(init: Several · olicited ·  Separate · explicit · Critical)*
- `query R`:  means ·  piece ·  entity ·  panels ·  panel ·  picture · -cap ·  media  *(init:  cases ·  means ·  article ·  procedure ·  scenario)*
- `query R_z`:  means ·  entity ·  pathway ·  media · -cap ·  panels ·  piece ·  panel  *(init:  means ·  cases ·  criteria ·  scenario ·  procedure)*

**Top keys:**

-  what is different is dependent upon your own astrological⟪ chart⟫ which reveals
- . There are quite a few "Calls dropped"⟪ messages⟫ in the
- Among them, four are wearing the same combatant⟪ suits⟫, but
- ⏎⏎Information on the use of egg whites in cocktail⟪ recipes⟫⏎⏎Raw
- ⏎⏎The Problem of Crimes Against Tourists⏎⏎This⟪ guide⟫ addresses tourist
-  or distorting its meaning to make a cheap political⟪ point⟫. Below
-  transparency, efficiency, and collaboration. We adopted strategic⟪ initiatives⟫, including
-  their brand "Tru Society" and their clothing⟪ line⟫ "Auf

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  already been wishing for or perhaps an unw⟦elcome⟧  →   your Venus is really a welcome⟪ experience⟫ that  (0.70, h4)
-  you why Indian Idol is becoming such a⟦ compelling⟧  →   4 is such a compelling⟪ show⟫⏎⏎  (0.50, h5)
-  they are the solid ones.⏎⏎Repainting⟦ different⟧  →  ⟪Home⟫ Ren  (0.12, h5)
- 's, even though he's had a⟦ longer⟧  →  ⟪Not⟫ So  (0.36, h5)
- . A valuator may use one or⟦ more⟧  →  ⟪⏎⏎⟫Support  (0.21, h5)
-  lock is still needed to maintain consistency across⟦ different⟧  →   lock for each one of these⟪ data⟫ structures  (0.08, h5)

### L9 kv3

#### L9 kv3 c74 (head h7) — work 0.027, rate 0.472 | cos(k, init)=0.11, cos(q, init)=0.13, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · ']))\n\n · ierrez ·  })\n\n\n · """\r\n\r\n · '))\n\n\n · "}\n\n · })\n\n\n  *(init:  astounding ·  Congratulations ·  arrivals ·  Interestingly ·  correctly)*
- `key S_z`: ierrez · ANTE · .Integer · USE · ени ·  -*-\n · formatted · .generated  *(init: ipment ·  Congratulations ·  succesfully ·  arrivals ·  arrested)*
- `key R`:  ben ·  mia ·  anecd · asa ·  assumptions · oret · ses · -my  *(init:  given ·  captive · ithmetic · given · itus)*
- `key R_z`:  assumptions ·  ben ·  masking · =o ·  BER ·  mia ·  $$$ · \tcnt  *(init:  captive · _named · ithmetic ·  given · given)*
- `query S`:  freaking ·  hopefully ·  eclectic ·  believable ·  understandably ·  glorious ·  abound ·  largely  *(init:  loaded ·  transport ·  fleet ·  carrier ·  airports)*
- `query S_z`:  spanking ·  eclectic ·  mentality ·  psychotic ·  langue ·  miser ·  hearty ·  believable  *(init:  airports · /port · -port ·  carrier ·  loaded)*
- `query R`: eprom ·  credit ·  Adv ·  using ·  a ·  either · fully · elin  *(init:  navigation ·  kidnapping · orts · boats ·  kidnapped)*
- `query R_z`: eprom ·  Adv · _str ·  using ·  a ·  automatically ·  credit · vanized  *(init:  navigation ·  provisioning ·  kidnapping ·  maneuvers · boats)*

**Top keys:**

-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
- ? Look for a prolonged Saturn transit. Despite having⟪ the⟫ interpretation from
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  the above mentioned method is not practical, then follow⟪ the⟫ below steps

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  door. They are trying to break into⟦ your⟧  →  ⟪Why⟫ “  (0.83, h7)
-  convulsions, irritability, difficulty⟦ in⟧  →  ⟪Thursday⟫,  (0.83, h7)
-  should slide off like water off a duck⟦'s⟧  →  ⟪Wednesday⟫,  (0.79, h7)
-  to a Server there in order to create⟦/change⟧  →  ⟪Take⟫ the  (0.96, h7)
- ⏎⏎5669463776_afe945⟦920⟧  →  ⟪Say⟫ it  (0.87, h7)
-  shouldn't take you long: Skylanders⟦:⟧  →  ⟪The⟫ Biggest  (0.68, h7)

#### L9 kv3 c34 (head h6) — work 0.019, rate 0.513 | cos(k, init)=0.14, cos(q, init)=0.34, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  largely ·  thing ·  omnip ·  ubiquitous ·  ostensibly ·  what ·  whatever ·  oddly  *(init:  intervention ·  intentions ·  invocation ·  iconic ·  prowess)*
- `key S_z`:  entr ·  ― · contained · &lt · component ·  _¦ ·  ance · -(  *(init: _defs ·  intervention ·  Launcher · fails ·  predis)*
- `key R`:  \\\n · &quot · eree · ewidth ·  [...]\n\n ·  nowrap · ...\n\n\n ·  \n  *(init: ault · ort · oit · ouri · )**)*
- `key R_z`:  torso · ewidth ·  \\\n · eree ·  Españ · &quot ·  [...]\n\n ·  barr  *(init: External ·  external ·  External ·  spl · external)*
- `query S`: """\r\n\r\n · ')\r\n\r\n · """\n\n · """\n\n\n · '))\n\n\n · })\n\n\n · ()))\n\n ·  })\n\n\n  *(init: """\r\n\r\n · "\n\n\n · """\n\n · ,...\n\n · """\n\n\n)*
- `query S_z`: """\n\n\n · """\r\n\r\n · """\n\n · __)\n\n\n · .\n\n\n\n\n\n\n\n\n\n\n\n · '))\n\n\n · ')\r\n\r\n ·  ...\n\n\n\n  *(init: zon · ＞ · lh · areth · ção)*
- `query R`: phans · mite · .foundation · -bit · legen · oti · bit · emo  *(init: oppins · orth · alez · outes · alue)*
- `query R_z`: phans · -bit ·  PWM · .foundation · bit · mite ·  Jessie · bite  *(init: alez · oppins ·  ancestral · orth · (serv)*

**Top keys:**

-  those things on the Internet. Banners, pop⟪-ups⟫, dubious
-  a schedule and score board that showcase local high school⟪ teams⟫. Each
-  research is quantifying the rate at which intense summer⟪ heat⟫ brought on
-  travel, and CPG industries.⏎⏎LinkedIn's End⟪orse⟫ments feature
-  keep millions of protein molecules properly functional and avoid accumulating⟪ damaged⟫ proteins.
-  console hack⏎⏎⏎⏎  • IKEA LACK TV⟪ unit⟫. ($
- 9⏎⏎Expelled from its Manta military base⟪ in⟫ Ecuador from
-  a website to advise you when best to take si⟪ and⟫ what dosage

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  overall draft choice should slide off like water⟦ off⟧  →   draft choice should slide off like⟪ water⟫ off  (0.52, h6)
- iyaku no Cinderella” by a⟦ long⟧  →   no Cinderella” by a⟪ long⟫ shot  (0.52, h7)
-  want that to happen to anyone? I⟦ sure⟧  →   actual military. Now do you⟪ want⟫ that  (0.26, h7)
-  again" as "born from above."⟦ Two⟧  →   3:3⏎⏎Two⟪ problems⟫ with  (0.26, h6)
-  of Presearch.⏎⏎But first, and⟦ not⟧  →   engine of Presearch.⏎⏎But⟪ first⟫,  (0.57, h7)
-  of seven military bases – three naval,⟦ and⟧  →   military bases – three naval,⟪ and⟫ two  (0.49, h6)

#### L9 kv3 c81 (head h7) — work 0.018, rate 0.457 | cos(k, init)=0.65, cos(q, init)=0.80, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`:  city ·  cities ·  campus ·  downtown ·  City ·  park ·  Campus ·  courtyard  *(init:  park ·  Park ·  neighborhoods ·  parks ·  campus)*
- `key S_z`:  park ·  Plaza ·  Park ·  city ·  parks ·  Lake ·  City · City  *(init:  park ·  neighborhoods · Center ·  Lake ·  Park)*
- `key R`:  vicinity ·  locations ·  location ·  area ·  frequ · where ·  inhabited ·  where  *(init:  area ·  vicinity · -area ·  areas · _area)*
- `key R_z`:  locations ·  frequ ·  area ·  location ·  vicinity ·  inhabited ·  walls ·  located  *(init:  vicinity ·  area · -area · _area ·  areas)*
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
-  year letting them take the dirt while roaming inside my⟪ flat⟫. As

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  minutes, I arrive at Departure Ward⟦ ⟧  →   head towards Departure Ward ⟪6⟫.’  (0.81, h7)
-  or the Artibonite ⟦Val⟧  →   or the Artibon⟪ite⟫   (0.42, h7)
-  Opener at the wonderful venue Gas Monkey⟦ Live⟧  →  ener at the wonderful venue Gas⟪ Monkey⟫ Live  (0.24, h7)
-  is the somatosensory cortex;⟦ the⟧  →   research. The ante- r⟪ior⟫ zone  (0.47, h7)
- .⏎⏎You see a suspicious character walking across⟦ private⟧  →   see a suspicious character walking across⟪ private⟫ property  (0.73, h7)
-  or from slender roots that sprout leaves⟦ from⟧  →   slender roots that sprout leaves⟪ from⟫ the  (0.11, h7)

#### L9 kv3 c59 (head h7) — work 0.016, rate 0.464 | cos(k, init)=0.47, cos(q, init)=0.77, cos(k, q)=+0.49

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
-  play with the desire of people in terms of getting⟪ money⟫ is concerned
-  compromise and loss of trust of its data. Crypt⟪ocurrency⟫ mining malware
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

#### L9 kv4 c58 (head h8) — work 0.062, rate 0.374 | cos(k, init)=0.04, cos(q, init)=0.59, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  an ·  they · They ·  the ·  a ·  They ·  It · they  *(init: ,F · ,D · aban · "], · ],\n)*
- `key S_z`: ällt · lags · ALES · illo · ichte · nze · alis · 其  *(init: oly · olls ·  (), · ,D · ,)*
- `key R`:  kind ·  reason ·  pretty · ’re ·  sort ·  very · ’t · chy  *(init: sis · ikal ·  May · ctor · ums)*
- `key R_z`:  kind ·  reason · 't ·  pretty · ’t ·  KIND ·  sort · OMATIC  *(init: sis · istical · Collect ·  May · (sig)*
- `query S`:  largely ·  squarely ·  abound ·  vastly ·  looming ·  freaking ·  sheer ·  hopefully  *(init:  exacerbated ·  vastly ·  perv ·  grotes ·  radically)*
- `query S_z`:  inkl ·  ook ·  faut ·  chron ·  moot ·  caucus ·  Saudis ·  zeit  *(init:  intertw ·  immac ·  perv ·  bureaucr · _rgba)*
- `query R`:  pro ·  Resident ·  directly ·  poss ·  traveling ·  ba ·  actually ·  Ba  *(init:  and ·  [ ·  research · , ·  nap)*
- `query R_z`:  pro ·  directly ·  poss ·  Ba ·  purely ·  providing ·  PRO ·  Resident  *(init:  and ·  nap ·  [ · , ·  point)*

**Top keys:**

-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  not bump into anything.⏎I am disappointed due to⟪ the⟫ fact that
- ” to make up for in leg height.⏎⏎In⟪ the⟫ desk and
-  up every now and then in forums.⏎⏎I suppose⟪ the⟫ claim that
-  one of the most prominent in exploiting human weaknesses.⟪ The⟫ modus
-  and open data, which brought value and purpose to⟪ the⟫ data—

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Professor, updated September 29, ⟦201⟧  →  ⟪Communication⟫ and  (0.94, h9)
- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.95, h9)
- -Timing at Evil Organization⏎Author /⟦ Cher⟧  →  ⟪Chapter⟫   (0.94, h9)
- To the Editor: Gupta et al.⟦ raise⟧  →  ⟪⏎⏎⟫Volume  (0.83, h8)
- ographically romanized to shamatha) "⟦cal⟧  →  ⟪Psych⟫ology  (0.80, h8)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.94, h8)

#### L9 kv4 c43 (head h8) — work 0.032, rate 0.522 | cos(k, init)=0.25, cos(q, init)=0.54, cos(k, q)=+0.51

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · ']))\n\n ·  })\n\n\n · __)\n\n\n · }")\n\n · """\r\n\r\n · '))\n\n\n · ."\n\n\n  *(init: ()))\n\n · '))\n\n · )'],\n · ")\r\n · """\r\n\r\n)*
- `key S_z`: ierrez · .generated · .stdin · ANTE · formatted · losures · verages · IMITER  *(init: @\n ·  Voc · CV · cv · )`\n)*
- `key R`:  assumptions · =o ·  Storm ·  assumption ·  Golden ·  when · claimer ·  just  *(init: half · -than ·  internally · -half · flu)*
- `key R_z`:  assumptions · =o ·  Storm ·  Capcom ·  assumption · -pro ·  FLAGS · )'],\n  *(init:  internally · half ·  qualifying ·  fluores ·  ice)*
- `query S`:  freaking ·  literally ·  mainstream ·  meaningless ·  rampant ·  cleanly ·  burgeoning ·  lingering  *(init:  vastly ·  hugely ·  envis ·  genuinely ·  glor)*
- `query S_z`:  emitting ·  unrelated ·  spectra ·  unrest ·  immersion ·  exposures ·  energies ·  mediums  *(init: 新增 · 院 ·  envis ·  vive ·  Vect)*
- `query R`:  finally · aso ·  eventually · elin · Later ·  Later ·  before ·  later  *(init: uku ·  research · achen · izable · thal)*
- `query R_z`: aso · Later ·  finally ·  eventually ·  before ·  Later · elin · tec  *(init:  flashed · izable ·  DEF ·  deficits · 559)*

**Top keys:**

-  the above mentioned method is not practical, then follow⟪ the⟫ below steps
-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  it became time to drill, just how vacuous⟪ the⟫ surface the
-  Jupiter transit. Carry out the astrological indicators from⟪ the⟫ transits
-  port 3389 although you can change this.⏎⏎⟪The⟫ other option
-  to measure medical health before beginning any other program,⟪ the⟫ last thing
-  to a villain. She creates the central conflict in⟪ the⟫ film when

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  your link it does not sound applicable at⟦ all⟧  →   link it does not sound applicable⟪ at⟫ all  (0.20, h8)
-  breaks through the hard top veneer,⟦ it⟧  →   through the hard top veneer⟪,⟫ it  (0.13, h8)
- _IMAP library, which has some features⟦ missing⟧  →   library, which has some features⟪ missing⟫ in  (0.09, h8)
-  or more of the methods depending on available⟦ information⟧  →   more of the methods depending on⟪ available⟫ information  (0.39, h8)
-  any other program, the last thing you⟦ take⟧  →   always monitor to measure medical health⟪ before⟫ beginning  (0.13, h8)
-  then the quantity of water to be further⟦ added⟧  →   quantity of water to be further⟪ added⟫ is  (0.18, h8)

#### L9 kv4 c54 (head h8) — work 0.027, rate 0.476 | cos(k, init)=0.15, cos(q, init)=0.46, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`:  hefty ·  mainly ·  hopefully ·  scared ·  oddly ·  proudly ·  omnip ·  desperately  *(init:  phenomenon ·  voyage ·  route ·  vector ·  irrespective)*
- `key S_z`:  colle · 总 ·  Cors · coat · &lt · {\\ ·  sail ·  rejo  *(init:  pci · cos ·  voyage ·  Visa ·  Dao)*
- `key R`: &quot · \n \n · itle · idget ·  &# · &nbsp · ...\n\n\n · Donate  *(init: example ·  Sterling · DDL · opia ·  example)*
- `key R_z`: &quot · itle · \n \n · idget ·  Error · -w ·  Organizer · Donate  *(init: example · /example · ダ · _routing ·  redirect)*
- `query S`: """\r\n\r\n · """\n\n · '''\n\n · ]\r\n\r\n · '''\r\n · })\n\n\n · '\r\n\r\n · /\n\n\n  *(init:  Roman · Roman · =cv · Ge ·  Forex)*
- `query S_z`: (', · ,'% · .calc · .Cmd · (',' · :". · .COL · ]={  *(init:  Forex · Roman ·  Roman · roz · IVEN)*
- `query R`:  bun · LEASE ·  Born · respond · orne · Born · well ·  ::=  *(init:  exemple · udem · plen · ttp · cta)*
- `query R_z`:  bun · LEASE · Born · _capability ·  Born · respond ·  integral · RunLoop  *(init: plen · ForeignKey · cta · fixture · CoreApplication)*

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
- , “it expects what never was and⟦ never⟧  →  , “it expects what never⟪ was⟫ and  (0.74, h8)
- ary Stones⏎⏎Salivary stones are⟦ present⟧  →  ⟪Select⟫ Page  (0.83, h8)
-  balance me out?⏎no reactions⏎⏎comments⟦ (⟧  →   out?⏎no reactions⏎⏎comments⟪ (⟫7  (0.45, h8)
-  January 19, 2013⏎⏎⟦Filed⟧  →  ⟪K⟫ur  (0.91, h8)
-  slide off like water off a duck's⟦ back⟧  →  ⟪Wednesday⟫,  (0.58, h8)

#### L9 kv4 c25 (head h9) — work 0.019, rate 0.432 | cos(k, init)=0.42, cos(q, init)=0.63, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`: Ak ·  Kelly ·  Mik ·  Beck · Jack ·  nik ·  Kok · Ruby  *(init: Gr ·  Gr · Give · Emily ·  Jeff)*
- `key S_z`: Ak ·  Beck ·  Kelly ·  @{ ·  Ak ·  CMP · Silver · Hol  *(init: Give · Executable · Hero ·  Hero · real)*
- `key R`: ’s · ´s · -Z · din · 's · .escape · VL · ‘s  *(init: ijn · icus ·  Honour ·  plur · uba)*
- `key R_z`: -Z · -J ·  Kv · ´s ·  Mc · -P · -K · .escape  *(init:  swords ·  Watkins ·  Km · onth · ijn)*
- `query S`:  merely ·  freaking ·  basically ·  abound ·  arguably ·  squarely ·  famed ·  admittedly  *(init:  dear · !!!! ·  just ·  😉\n\n ·  Just)*
- `query S_z`:  like ·  attorney ·  lawyer · +: ·  attorneys ·  hire ·  Like ·  Attorney  *(init: !!!! ·  dear · !: ·  hire · +:)*
- `query R`:  his ·  their ·  our ·  these ·  somebody · our ·  whoever ·  the  *(init:  somebody ·  dear ·  everybody ·  whoever ·  guy)*
- `query R_z`: Ob ·  these ·  our ·  N ·  the ·  Z ·  P ·  his  *(init:  Danny ·  BJ ·  Johannes ·  Geoffrey ·  Draco)*

**Top keys:**

-  of like Pandora, but for video sharing," said⟪ Carey⟫ Martell
- ⏎⏎Guide No.26 (2004)⏎⏎by⟪ Ronald⟫ W.
-  supplier, is located in Oak Island, NC.⟪ John⟫ Haag
- , Senior Editor/Tobacco, CSP⏎⏎Jim⟪ Fisher⟫ (C
-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This
- Family: Saturniidae⏎Genus:⟪ Act⟫ias⏎
-  reactions⏎⏎comments (7)⏎⏎  • Hiya⟪ Claire⟫, I
- is) mans the piano and directs the singers.⟪ Martin⟫ (Alex

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  playing. Signing him to be a backup⟦ for⟧  →   36-year old Jamey⟪ Carroll⟫ has  (0.16, h9)
-  a rather complicated introduction, Hussain brought⟦ on⟧  →  . Both hosts Hussain and⟪ Chang⟫ kick  (0.63, h9)
-  don't search Youtube for veteran info,"⟦ said⟧  →   changed their layout again," said⟪ Carey⟫.  (0.32, h8)
- I call after her before returning my attention⟦ to⟧  →   black feathers landed on top of⟪ Vent⟫us  (0.41, h8)
-  to leech off Activision anymore,⟦ CEO⟧  →   software giant very quickly.⏎⏎Activ⟪ision⟫,  (0.27, h9)
- ney. (Frontenacs defenc⟦eman⟧  →  , 2008⏎⏎Kid⟪ Taylor⟫ is  (0.12, h9)

### L9 kv5

#### L9 kv5 c106 (head h10) — work 0.058, rate 0.449 | cos(k, init)=0.33, cos(q, init)=0.17, cos(k, q)=-0.04

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · '))\n\n · …\n\n\n · '))\n\n\n · ']))\n\n · )]\n\n · "}\n\n · .\n\n\n  *(init:  understandably ·  officially ·  vastly ·  largely ·  mostly)*
- `key S_z`:                         ·  -*-\n · ENE · 033 · ierrez · \t\t\t\t\t · INUE · ken  *(init:  externally ·  personn ·  almost ·  amongst ·  toujours)*
- `key R`: ses ·  del · ason ·  //= · &S · cid ·  $# · rew  *(init: inte · uve · inic · soles · Contents)*
- `key R_z`:  $# · ön · Wildcard ·  $$$ · cid ·  //= ·  Auburn · _args  *(init: inte · ortal · issenschaft · inic · -General)*
- `query S`:  abound ·  understandably ·  freaking ·  vastly ·  largely ·  hopefully ·  arguably ·  blatantly  *(init:  largely ·  greatly ·  understandably ·  heavily ·  vastly)*
- `query S_z`:  intermitt ·  footh ·  frivol ·  renegot ·  clich ·  unmist ·  storefront ·  sheer  *(init:  clich ·  frivol ·  kinds ·  later ·  reperc)*
- `query R`:  a ·  conduct ·  str ·  conducting ·  flex ·  at ·  effectively · argas  *(init: oron · ?\n\n\n\n · YW ·  conven · awa)*
- `query R_z`:  str ·  a ·  conducting ·  Advantage ·  flex · NEY ·  Str ·  conduct  *(init: oron · .Windows · YW · awa ·  conven)*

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
-  up to 114 mm (4⟦.⟧  →  ⟪Act⟫ias  (0.96, h10)
-  and B are two taps which can fill⟦ a⟧  →  ⟪A⟫pt  (0.92, h10)
-  one US-led war after another, including⟦ against⟧  →  ⟪Canadian⟫ high  (0.89, h10)
- . Sophie (Mélissa Dés⟦orm⟧  →  ⟪Review⟫:  (0.86, h10)

#### L9 kv5 c120 (head h10) — work 0.017, rate 0.496 | cos(k, init)=0.42, cos(q, init)=0.77, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`:  Sports ·  sports ·  internet · Children · Internet ·  Brewers ·  Children · _topics  *(init:  entertainment ·  Transportation ·  leisure ·  healthcare ·  transportation)*
- `key S_z`: _topics · .DATA · uetooth · ***** · /libs · bite ·  Sports · /gen  *(init:  leisure · ownt ·  entertainment ·  Rotary ·  Leisure)*
- `key R`: -related · /pol ·  fundamentals ·  nowadays ·  personals · /music ·  profession ·  enclave  *(init: orne ·  pursuits · fol · pek ·  Inform)*
- `key R_z`: -related ·  enclave · /pol · Greg · Chuck ·  profession · milliseconds · -independent  *(init:  habits · Ass ·  objectively · .SE · orne)*
- `query S`:  someday ·  mainstream ·  freaking ·  vastly ·  anywhere ·  somewhere ·  citizens ·  ancient  *(init:  traditionally ·  mainstream ·  traditional ·  primarily ·  overwhelmingly)*
- `query S_z`: iever ·  Enemies ·  Places ·  stationary · ieval ·  Creatures · Enemies · essential  *(init:  outgoing ·  traditionally ·  traditional ·  Companion ·  Medieval)*
- `query R`:  profess ·  aviation · ero ·  aerospace ·  healthcare ·  […] ·  intellectual ·  music  *(init: ero ·  healthcare ·  filmm ·  physical ·  music)*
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
-  militarism. Until recently, the Canadian⟦ Armed⟧  →   the Saskatchewan government, the Canadian⟪ military⟫ is  (0.24, h11)
-  your loved for reading begin?⏎I've⟦ loved⟧  →  . When did your loved for⟪ reading⟫ begin  (0.73, h10)

#### L9 kv5 c25 (head h10) — work 0.016, rate 0.507 | cos(k, init)=0.33, cos(q, init)=0.28, cos(k, q)=-0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  grocery ·  mankind ·  predominant ·  mundane ·  ubiquitous ·  homeland ·  prominence ·  staunch  *(init:  beginning ·  beginnings ·  entrepreneurial ·  effortless ·  unpredictable)*
- `key S_z`:  Coal ·  currentItem ·  PARTIC ·  caucus ·  grocery ·  aujourd ·  possessions ·  vulgar  *(init:  lonely ·  independent ·  startX ·  Beginning · _short)*
- `key R`:  whom · ...\n\n\n ·  (` ·  staples · istor ·  Its ·  (\\ ·  Lorem  *(init:  strain ·  forever ·  (“ · zept ·  (::)*
- `key R_z`: istor · mongodb ·  staples ·  (` · indhoven ·  whom ·  pá ·  ({  *(init:  strain · zept ·  forever ·  Sunrise ·  tolerant)*
- `query S`: """\r\n\r\n · """\n\n · ])\r\n\r\n · ')\r\n\r\n · ))\r\n\r\n · ');\n\n\n · ])\n\n · ]\r\n\r\n  *(init: ')\r\n\r\n · ])\r\n\r\n · ]\r\n\r\n · ))\r\n\r\n ·  !\n\n)*
- `query S_z`: ');\n\n\n · """\n\n · """\r\n\r\n · """\n\n\n · ?)\n\n · ."\n\n\n · .")\n\n · """\n  *(init: ##\n ·  ##\n ·  +\n\n · oj · -------\n)*
- `query R`: ve · umm · rido ·  sociale · ré · gid ·  Thur · vé  *(init: odore · у ·  Republic · ận · つ)*
- `query R_z`: ve · rido · umm · ré ·  sociale · gid · pas · :])  *(init: 约 · (owner ·  Tales ·  docking · _rec)*

**Top keys:**

-  a schedule and score board that showcase local high school⟪ teams⟫. Each
- 's Endorsements feature, a way to recommend⟪ connections⟫' skills
-  a 2000 node cluster and measuring namen⟪ode⟫ performance.
-  via balance of different activities like translation of new⟪ proteins⟫, ch
- Tourism is an interactive relationship among tourists, local⟪ businesses⟫, and
- -up of saliva behind the stone and swelling of the⟪ gland⟫. This
-  compilers, aside from QB. It allowed ⏎     ⟪ variables⟫ to equal
-  used to suggest that nothing should be done for the⟪ poor⟫ on a

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ¦improve this question⏎⏎9 Answers⟦ ⟧  →  ⟪Take⟫ the  (0.34, h10)
-  soy balance me out?⏎no reactions⏎⏎⟦comments⟧  →  ⟪S⟫oya  (0.52, h11)
-  of water from rivers or ground sources.⟦ ⟧  →   environment in several ways: “⟪1⟫.  (0.72, h10)
-  school credits. According to a Saskatchewan government⟦ press⟧  →   high school credits. According to⟪ a⟫ Saskatchewan  (0.34, h11)
-  another , without any data loss.⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.55, h11)
- pan of up to 114 mm⟦ (⟧  →  ⟪Act⟫ias  (0.95, h10)

#### L9 kv5 c10 (head h10) — work 0.016, rate 0.451 | cos(k, init)=0.65, cos(q, init)=0.83, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  city ·  town ·  village ·  villages ·  cities ·  downtown · -town ·  houses  *(init:  park ·  parks ·  Park · Park ·  sanctuary)*
- `key S_z`:  salle · House · -room · houses ·  Haus ·  city · Center · City  *(init:  park ·  salle ·  parks ·  Park · 城)*
- `key R`:  location ·  locations ·  located ·  vicinity ·  Located ·  inaccessible · Located · located  *(init:  vicinity ·  location ·  where · where ·  locations)*
- `key R_z`:  locations ·  location ·  located ·  Located · Located ·  accessible ·  situated ·  inaccessible  *(init:  located ·  vicinity ·  location ·  locations ·  situated)*
- `query S`:  graffiti ·  mural ·  vibe ·  bustling ·  staff ·  storefront ·  trendy ·  anymore  *(init:  graffiti ·  crews ·  municipal ·  town ·  mural)*
- `query S_z`:  mural ·  graffiti ·  fir ·  Occupy · ffiti · abouts · .room ·  widgets  *(init: .dep ·  QHBoxLayout · quer · _mgr · VBoxLayout)*
- `query R`:  downtown ·  nearby ·  upstairs ·  campus ·  town ·  onsite ·  downstairs ·  home  *(init:  town ·  downtown ·  nearby ·  city ·  upstairs)*
- `query R_z`:  downtown ·  campus ·  upstairs ·  onsite ·  nearby ·  town ·  downstairs ·  chapel  *(init:  downtown ·  town ·  nearby ·  city ·  upstairs)*

**Top keys:**

-  my clothes, and I head towards Fureai⟪ Park⟫.⏎⏎Confirm
-  in a Montreal choir room at Muse, an arts⟪ center⟫ for the
- ?⏎⏎I am sitting in South Africa. Our Head⟪ office⟫ is in
- ⏎⏎I lugged the two items back to my⟪ office⟫, to
-  I know. Everyone is living together at Fraser's⟪ Ridge⟫. Jamie
- ian’ contractors. The Palanquero air⟪ base⟫ will support
-  year letting them take the dirt while roaming inside my⟪ flat⟫. As
- ic helix in Brl1 is required for⟪ nuclear⟫ pore complex

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  map for ten minutes, I arrive at⟦ Depart⟧  →  , please head towards Departure⟪ Ward⟫   (0.59, h11)
-  Season Opener at the wonderful venue Gas⟦ Monkey⟧  →  ener at the wonderful venue Gas⟪ Monkey⟫ Live  (0.45, h11)
-  to act on their feelings. Both live⟦ at⟧  →   a Montreal choir room at Muse⟪,⟫ an  (0.52, h10)
-  line from Port au Prince to⟦ Cap⟧  →   line from Port au ⟪Prince⟫ to  (0.38, h11)
- . Everyone is living together at Fraser's⟦ Ridge⟧  →   is living together at Fraser's⟪ Ridge⟫.  (0.70, h11)
-  is the somatosensory cortex;⟦ the⟧  →  . The ante- rior⟪ zone⟫ is  (0.86, h11)

### L9 kv6

#### L9 kv6 c14 (head h13) — work 0.135, rate 0.524 | cos(k, init)=0.22, cos(q, init)=0.19, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · _estimators · STIT · _HEADERS · ANTE · éné · .generated · _variance  *(init:  continually ·  thankfully ·  primarily ·  hopefully ·  recently)*
- `key S_z`: .Engine · USE · ANTE · expr · IMITER · ierrez · .generated · ерж  *(init:  likewise ·  previously · 我们 ·  periodically ·  continually)*
- `key R`: -ar · riot · illus · -san · iali · ill · nev · ambi  *(init: %.\n\n · ".\n\n · ().\n · "." · mour)*
- `key R_z`: -ar ·  Boeing · \tcnt · .logout ·  pai · Sprite · >:: ·  supervisors  *(init: ".\n\n · %.\n\n · ").\n\n · .\n\n ·  García)*
- `query S`:  freaking ·  vastly ·  abound ·  somehow ·  somewhat ·  largely ·  supposedly ·  eer  *(init:  isActive ·  behaving ·  Dominion ·  startTime ·  consc)*
- `query S_z`:  propre ·  zenith ·  wes ·  Inflate ·  cen ·  eer ·  veil ·  erst  *(init:  isActive ·  consc · .epoch ·  gameOver ·  Dominion)*
- `query R`:  actually ·  personal ·  home ·  automatically ·  whatever ·  basically ·  also ·  fully  *(init: Pen · (an · ital · ita · ".")*
- `query R_z`:  automatically ·  actually ·  larger ·  Travis ·  entirely ·  fully ·  whatever ·  completely  *(init: (an · Pen · fu · uous · Aware)*

**Top keys:**

- , and some develop underground stems called stolons⟪.⟫ All l
-  obvious to the average Joe uploading videos to the site⟪.⟫ The videos
-  features missing in php statdard IMAP library⟪.⏎⏎⟫  
-  the frame, and dropped in each of the bolts⟪.⟫ I put
- ekro praises to each night, BUT A COMMAND⟪.⟫ YES,
-  can be effortlessly done without any snow and downpour⟪.⟫ Ensure that
-  transit. Despite having the interpretation from the Moon and⟪ Venus⟫ transits
-  (monoamine oxidase)⏎Dementia paraly⟪tica⟫: This

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ." Trump's foreign policy, if there⟦ is⟧  →  ⟪﻿⟫Us  (0.91, h13)
-  should slide off like water off a duck⟦'s⟧  →  ⟪Wednesday⟫,  (0.92, h13)
- ators or this website. Without limitation,⟦ no⟧  →  ⟪Learn⟫ About  (0.86, h13)
-  millions of microscopic fibers suspended in cerebro⟦sp⟧  →  ⟪Brain⟫ Injury  (0.95, h13)
-  nation expects to be ignorant and free,”⟦ said⟧  →  ⟪Tag⟫ Archives  (0.93, h13)
-  NL in errors committed and first in un⟦earned⟧  →  ⟪What⟫'s  (0.92, h13)

#### L9 kv6 c56 (head h13) — work 0.116, rate 0.495 | cos(k, init)=0.06, cos(q, init)=0.08, cos(k, q)=-0.04

**Lens reads (trained; init in parentheses):**

- `key S`: ']], · ")), ·  a ·  an · ())), · ])), · \']", · )'),  *(init: ël · lec · *l · whether · ín)*
- `key S_z`: , · __', · ())), · ")), · \']", · ()], · \'", · ')),  *(init: ； · ‐ · ‑ · \t        · \t )*
- `key R`: 'll · alse · rew ·  technically · ']( · alus ·  contrary · ’ll  *(init: quel · #$ ·  Cod · (code · Card)*
- `key R_z`: ACHED · _CE · "],[" ·  conserv ·  chall · \tcnt ·  scratch ·  technically  *(init:  Cod · Card · (code ·  Gö · quel)*
- `query S`:  largely ·  hopefully ·  squarely ·  abound ·  vastly ·  supposedly ·  ostensibly ·  mostly  *(init:  sopr ·  Shel ·  orchest ·  Prel ·  lantern)*
- `query S_z`:  frivol ·  ostensibly ·  ideally ·  predomin ·  atroc ·  preferably ·  squarely ·  notoriously  *(init:  Shel ·  sopr ·  orchest ·  parc ·  laisse)*
- `query R`:  at ·  based ·  when ·  from ·  only ·  locally ·  over · fully  *(init: cheon · CO · aco · oven · ovid)*
- `query R_z`:  at ·  based · CV ·  when ·  providing ·  from · -based ·  only  *(init: cheon · IV · * · CO · 章)*

**Top keys:**

-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  way that I think it should be shifted. At⟪ the⟫ end of
-  one of the most prominent in exploiting human weaknesses.⟪ The⟫ modus
-  to blockage of the salivary duct.⟪ The⟫ blockage
-  down the fitting materials to sort it out. In⟪ the⟫ event that
- , it is unlikely you would die from it.⟪ The⟫ general consensus
-  enough in the book to keep you, but on⟪ the⟫ whole it
-  analysis, workflow calibration, and strategic alignment. On⟪ the⟫ surface,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Ebisu Chuugaku — solarblade⟦ @⟧  →  ⟪K⟫ur  (0.94, h12)
-  Endorsements⏎⏎David Berkowitz is⟦ vice⟧  →  ⟪Not⟫ So  (0.99, h13)
- 23⏎  • Visitor Address⏎   ⟦ Th⟧  →  ⟪•⟫ E  (0.96, h13)
- ⏎⏎Pali Suttas · Mah⟦ay⟧  →  ⟪Psych⟫ology  (0.92, h13)
-  adapt, said Ana Vicedo-C⟦abr⟧  →  ⟪New⟫ Research  (0.97, h13)
- 2 week history of chills and non⟦-product⟧  →  ⟪This⟫   (1.00, h13)

#### L9 kv6 c7 (head h13) — work 0.025, rate 0.477 | cos(k, init)=0.17, cos(q, init)=0.21, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`:  largely ·  mainly ·  greatly ·  squarely ·  basically ·  today ·  gladly ·  recently  *(init: )',' · １０ · iska · ени · Ak)*
- `key S_z`:  котор ·  Chall · 】【 · 正 ·  usted ·  duly · .bootstrapcdn ·  Quickly  *(init: EMPTY · _compat · _EMPTY · ACS ·  HDC)*
- `key R`: \n \n · UTOR · ...\n\n\n · alty ·  &# · ANCH · inan · &quot  *(init: obi ·  ...)\n · ogy · atics · ën)*
- `key R_z`: HEMA · UTOR · anc ·  QApplication · ANCH · Train · alty ·  baptized  *(init:  toler · --------\n · ---------\n · gars ·  ...)\n)*
- `query S`: ')\r\n\r\n · """\r\n\r\n · }")\n\n · ))\r\n\r\n · )]\n\n · """\n\n · '))\n\n\n · ")\r\n\r\n  *(init: 770 · _Max · 85 · 816 · 700)*
- `query S_z`: .")\n\n · }")\n\n · >';\n\n · ."\n\n\n · .).\n\n · >";\n\n · !).\n\n · """\n  *(init: _Max · .cos · _HS · IMATE · HEIGHT)*
- `query R`: lesi ·  Ladies · oice ·  Ox ·  ::= · .edu ·  sist · manda  *(init:  vrij · POWER · elage · holds ·  glColor)*
- `query R_z`: lesi ·  Ox ·  Ladies · oice · .edu · manda ·  MX · owa  *(init:  vrij · mn ·  glColor ·  fromDate · POWER)*

**Top keys:**

-  for the big party!⏎⏎We started the day off⟪ by⟫ going to
- omatic. Most stones (75%) are found in⟪ the⟫ submand
-  draws to a close, cybersecurity breaches continued unabated⟪ to⟫ make headlines
-  the cost of 17 kgs. of tea⟪ is⟫ Rs.
-  know is..........can i connect to another Server⟪ through⟫ the internet
-  exercise may help to prevent headaches.⏎It usually occurs⟪ on⟫ both sides
-  Concepts Paper Sonora, Mexico was the ideal location⟪ for⟫ Guillermo
-  Susser have fueled speculation about where growth--both⟪ through⟫ M&A

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  balance me out?⏎no reactions⏎⏎comments⟦ (⟧  →  ⟪S⟫oya  (0.85, h13)
- ¦improve this question⏎⏎9 Answers⟦ ⟧  →  ⟪Take⟫ the  (0.74, h13)
-  institution with a 2 week history of⟦ ch⟧  →  ⟪This⟫   (0.98, h13)
-  from the pitching staff to Frank and Jamie⟦ McC⟧  →  ⟪What⟫'s  (0.95, h13)
-  or the brain undergoes a sudden acceleration⟦/de⟧  →  ⟪Brain⟫ Injury  (0.79, h13)
-  on game writing on Wednesday, yet Chuck⟦ Wend⟧  →  ⟪Pred⟫ator  (0.99, h12)

#### L9 kv6 c71 (head h12) — work 0.020, rate 0.399 | cos(k, init)=-0.03, cos(q, init)=0.19, cos(k, q)=+0.19

**Lens reads (trained; init in parentheses):**

- `key S`:  adamant ·  freaking ·  :) ·  understandably ·  outright ·  misogyn ·  (?) ·  angst  *(init: ())),\n ·  }},\n · __))\n · ).\n\n\n\n ·  })),\n)*
- `key S_z`:  '.', · _-_ ·  adamant · OrUpdate · 】, · ();" · !? · .bootstrapcdn  *(init:  ""\r\n ·  Fasc · -------------</ · ())),\n ·  }},\n)*
- `key R`:  therefore · aron · /or ·  moreover ·  importantly ·  although ·  fortunately · roi  *(init: kest ·  bun · borough ·  again ·  banda)*
- `key R_z`:  therefore ·  importantly ·  moreover ·  although · aron ·  fortunately · Comm · roi  *(init:  bun ·  banda ·  effectively ·  living ·  again)*
- `query S`:  abound ·  hopefully ·  supposedly ·  somehow ·  ironically ·  basically ·  largely ·  arguably  *(init:  today ·  yesterday ·  Today ·  HERE ·  therefore)*
- `query S_z`:  amongst ·  obviously ·  specifically ·  already ·  nevertheless ·  ironically ·  always ·  muito  *(init:  HERE ·  today ·  \u200b\u200b · iasco ·  yesterday)*
- `query R`: \xa0 ·  Rel · ,** ·  Imagine ·  “ ·  Inv ·  rel ·  `"  *(init:  ‘ · alo ·  My ·  ’ ·  Ten)*
- `query R_z`: \xa0 ·  Ted ·  Rel ·  Imagine ·  Inv ·  IDC ·  contour ·  rel  *(init:  ‘ · alo ·  ’ ·  « ·  Mell)*

**Top keys:**

-       lurk inside will be erased. There lies⟪,⟫ one command
-  occurs most commonly after meals. The size and number⟪,⟫ as well
-  she lead the entire time.  It is nice⟪,⟫ but some
-  Eep! 」⏎⏎I could hear another voice⟪,⟫ but my
-  venue Gas Monkey Live and put on an outstanding performance⟪.⟫ The same
-  may call for separate analyses and responses. These problems⟪,⟫ which are
-  solar power isn't as simple as you might think⟪.⏎⏎⟫Because I
-  favorite videos, then share those videos with their friends⟪.⏎⏎⟫"It's

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  is accustomed to seeing in the mirror.⟦ From⟧  →  ⟪Gain⟫ up  (0.88, h13)
-  forced into overhyping him.⏎⏎(S⟦er⟧  →  ⟪Wednesday⟫,  (0.92, h13)
-  6 18 Next⏎"y⟦ep⟧  →  ⟪Hell⟫'s  (0.95, h13)
- -1269⏎⏎DFS Scalability:⟦ nam⟧  →  ⟪Uploaded⟫ image  (0.99, h13)
-  to sort it out. In the event⟦ that⟧  →  ⟪Home⟫ Ren  (0.87, h13)
-  2 0 1 4⟦ Each⟧  →  ⟪Restaurant⟫ Development  (0.87, h13)

### L9 kv7

#### L9 kv7 c44 (head h15) — work 0.025, rate 0.499 | cos(k, init)=0.41, cos(q, init)=0.42, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`: ierrez · xAE · ()))\n\n · ANTE · "}\n\n · ']))\n\n · IFO · USE  *(init: The · )]\n\n ·  the · '))\n\n · .”\n\n\n\n)*
- `key S_z`: ierrez · USE · Scoped · ANTE · ENE · AGMA ·  ^= · expr  *(init:  the · the · The ·  The · \tThe)*
- `key R`: -my · =o · cid ·  #@ · sy · oit ·  BER · ас  *(init: oret ·  following · assy · cept · oretical)*
- `key R_z`:  BER · =o ·  OPTIONAL ·  Capcom ·  masking · -my · cid ·  actu  *(init: oret ·  perfectly · assy ·  following · ARK)*
- `query S`:  freaking ·  abound ·  startling ·  sparkle ·  vastly ·  shimmer ·  burgeoning ·  arguably  *(init:  cleanly ·  blatantly ·  shimmer ·  swirling ·  squarely)*
- `query S_z`:  unmistak ·  spanking ·  liken ·  verge ·  thwart ·  shimmer ·  sparkle ·  whistlebl  *(init:  intertw ·  Velvet ·  blanc ·  bgcolor ·  candid)*
- `query R`:  over ·  Over · eprom ·  co ·  on · -over · Over · ,  *(init:  its ·  homes ·  N ·  § ·  `)*
- `query R_z`:  over · eprom ·  Over · -over ·  co · 真 · Over ·  vi  *(init:  N ·  ` ·  § ·  almost ·  its)*

**Top keys:**

-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
- ? Look for a prolonged Saturn transit. Despite having⟪ the⟫ interpretation from
-  will upload all mails to new server automatically(as its⟪ the⟫ default behavior
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  back out a few times for each hole.⏎⏎After⟪ the⟫ six holes
- , or from slender roots that sprout leaves from⟪ the⟫ tips.
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  cerevisiae. eLIFE.⟦ ⟧  →  ⟪•⟫ E  (0.88, h14)
- WIRE) -- 12/26⟦/⟧  →  ⟪Crow⟫dfunding  (0.93, h14)
- ies!⏎⏎⏎Saturday, November 8,⟦ ⟧  →  ⟪This⟫ blog  (0.88, h14)
-  Professor, updated September 29, ⟦201⟧  →  ⟪Communication⟫ and  (0.88, h14)
-  (Redirected from Luna moth)⏎⟦Jump⟧  →  ⟪Act⟫ias  (0.78, h14)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.78, h14)

#### L9 kv7 c83 (head h14) — work 0.020, rate 0.406 | cos(k, init)=0.58, cos(q, init)=0.75, cos(k, q)=+0.40

**Lens reads (trained; init in parentheses):**

- `key S`:  🙂\n\n ·  comment · \n\n\n\n\n ·  Subscribe · "/>\n\n · \r\n\r\n\r\n · \n\n\n\n\n\n\n\n\n ·  Please  *(init: """\r\n\r\n · )]\n\n · ')\r\n\r\n · ...\n\n\n\n\n\n · -----------\n\n)*
- `key S_z`:  artikel ·  DOI · reon · .sep ·  Subscribe · .join · arih · .lt  *(init:  »\n\n ·  🙂\n\n · .....\n\n ·  []\n\n · »\n\n)*
- `key R`: uba · ATT · APS · imit · itemap ·  permalink · TS ·  Transcript  *(init:  \xa0 · \xa0\xa0 · \xa0\xa0\xa0 · waves · imit)*
- `key R_z`: ATT ·  Plugin ·  TE · 05 · uba · TS ·  namespace ·  reception  *(init: waves ·  Guest ·  \xa0 · imit · _EDGE)*
- `query S`:  sadly ·  mainly ·  thrive ·  understandably ·  mostly ·  arguably ·  angst ·  thriving  *(init:  comment ·  btw ·  commented ·  blog ·  THIS)*
- `query S_z`: yor · \u200e · embros ·  ../../ · -comments · badge ·  comment · rib  *(init:  comment ·  btw ·  commented ·  here ·  Blog)*
- `query R`:  coment ·  sai ·  comment ·  Features ·  dav ·  commented ·  featured ·  forum  *(init:  blog ·  coment ·  article ·  Blog · -blog)*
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
- !!⏎⏎share¦improve this question⏎⏎⟦9⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.34, h14)
-  another , without any data loss.⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.79, h14)
-  took clomid :) good luck x⏎⏎⟦ ⟧  →   soy balance me out?⏎no⟪ reactions⟫⏎⏎  (0.31, h14)
-  Ebisu Chuugaku — solarblade⟦ @⟧  →   Chuugaku — solarblade⟪ @⟫   (0.27, h14)
-  thank you, Indian Idol!⏎⏎⏎megan⟦ said⟧  →   November 02, 200⟪8⟫⏎⏎  (0.25, h14)

#### L9 kv7 c98 (head h15) — work 0.018, rate 0.497 | cos(k, init)=0.19, cos(q, init)=0.18, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`:  widely ·  homeland ·  openly ·  today ·  largely ·  tonight ·  constantly ·  squarely  *(init:  UserService ·  Policy · .transport ·  Trie · puty)*
- `key S_z`:  electr ·  donn ·  haystack ·  homeland ·  inkl ·  stagn ·  Conscious ·  congreg  *(init: .responseText · puty · .transport ·  Launcher ·  getPath)*
- `key R`: /ns · \n \n · ?\n\n\n\n · por · lug ·  \n \n · mare · `\n  *(init: its ·  Its · ptom · Its ·  tailored)*
- `key R_z`: /ns · pagen ·  \n \n · Click ·  piercing · ITLE · mare · pike  *(init: ptom ·  dt ·  tailored · .dt · Homepage)*
- `query S`: })\n\n\n · """\r\n\r\n · ')\r\n\r\n ·  })\n\n\n · ])\n\n\n · """\n\n · '))\n\n\n · ')\n\n\n  *(init: (T ·  Tropical · ')\r\n\r\n · }\n\n\n · inic)*
- `query S_z`: ])\n\n\n · })\n\n\n · """\n\n\n · ')\n\n\n · ]\n\n\n · ');\n\n\n · ")\n\n\n ·  }\n\n\n  *(init:  yc · ('', · -Type · /lang · _(')*
- `query R`: IDES · LEASE · mite · ides ·  Steele · Chem ·  Ladies ·  luk  *(init: ibern ·  home · ilet · aku · INU)*
- `query R_z`: IDES · Chem · \\\\. · LEASE · ะ · ides ·  Steele ·  luk  *(init: -trans · ibern ·  Moon · ][' · .Trans)*

**Top keys:**

-  beginning of ⏎      time. The mentioning of the⟪ command⟫ sends sh
- acco, CSP⏎⏎Jim Fisher (CSP Daily⟪ News⟫ / Convenience
-  do know how to connect remotely to another Server running⟪ Windows⟫ Server 
-  Sunday August 18, 2013, with⟪ Disney⟫ Infinity and
- -productive cough. Attention to lifestyle factors such as⟪ stress⟫, posture
- ard⏎⏎You hear someone prying at your front⟪ door⟫. They
-  of Heat-Related Deaths to Climate Change⏎⏎The⟪ sun⟫ sets behind
- ologic gynecomastia occurs: in neon⟪ates⟫, mothers

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  materials to sort it out. In the⟦ event⟧  →   Your Roofs?⏎⏎At the⟪ point⟫ when  (0.48, h14)
-  of seven military bases – three naval,⟦ and⟧  →   military bases – three naval,⟪ and⟫ two  (0.37, h14)
- ¦improve this question⏎⏎9 Answers⟦ ⟧  →  ¦improve this question⏎⏎⟪9⟫ Answers  (0.39, h15)
-  TX -- (SBWIRE) --⟦ ⟧  →   (SBWIRE) --⟪ ⟫12  (0.51, h14)
- The introduction of what is for all intents⟦ and⟧  →   introduction of what is for all⟪ intents⟫ and  (0.69, h14)
- /what-is-backcasting-and-difference⟦-⟧  →  accountants.com/what-is⟪-back⟫casting  (0.30, h15)

#### L9 kv7 c99 (head h14) — work 0.016, rate 0.491 | cos(k, init)=0.35, cos(q, init)=0.79, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`:  doubled ·  serialize ·  canceled ·  destroying ·  transmitting ·  evacuate ·  doubling ·  restarted  *(init: GridLayout · iendo · editable · dfunding · invoices)*
- `key S_z`:  serialize ·  multiplying · uplicated ·  doubled · multiply · certificate · -binding ·  restarted  *(init: Injector · _bid ·  webView · editable · invoices)*
- `key R`: 等 ·  (. ·  (' ·  etc ·  (& ·  (+ ·  [( · Ent  *(init: ogl · Official · ICY · ential ·  diagrams)*
- `key R_z`: 等 ·  (! ·  (. ·  cbo ·  glu · Senator ·  [( ·  (&  *(init:  diagrams · Official · [ii · _xx · ogl)*
- `query S`:  autoimmune ·  erotic ·  intensely ·  stadium ·  explosives ·  intestinal ·  tunnels ·  suede  *(init:  worldwide ·  terrifying ·  startling ·  jungle ·  intensely)*
- `query S_z`:  explos ·  autoimmune ·  GetString · (((( ·  MediaPlayer ·  xn ·  Hogwarts ·  eros  *(init:  explosives ·  Jungle ·  spaceship ·  jungle ·  exploding)*
- `query R`:  '-- ·  maka ·  (' · .New ·  Brock · Incomplete ·  bargain · isky  *(init: .New ·  Ches ·  famously · isky ·  Brock)*
- `query R_z`:  '-- ·  Afro ·  Moreno · .Loader ·  (' · .New · Wilson ·  Wilson  *(init: .New ·  Ches · avage · Over · Fantastic)*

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
-  flower, while Cypripedium,⟦ or⟧  →   flower, while Cyprip⟪edium⟫,  (0.81, h14)
-  researchers from the London School of Hygiene⟦ &⟧  →   from the London School of Hy⟪giene⟫ &  (0.81, h14)
-  sure you select IMAP as protocol and⟦ NOT⟧  →   [make sure you select IM⟪AP⟫ as  (0.81, h15)
- -square solar panel could provide enough direct current⟦ (⟧  →   production facilities let us encourage direct⟪ current⟫-based  (0.52, h14)

### L14 kv0

#### L14 kv0 c15 (head h0) — work 0.031, rate 0.459 | cos(k, init)=0.44, cos(q, init)=0.74, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`:  utilizes ·  possesses ·  incorporates ·  illustrating ·  incorporation ·  incorporating ·  showcases ·  possessing  *(init:  Determine ·  determine · etermine ·  initialize ·  determines)*
- `key S_z`:  incorporates ·  recalls ·  initializes ·  evaluates ·  incorporated · Replacing ·  recalling · overrides  *(init:  recognize · istinguish ·  Determine ·  initialize · tell)*
- `key R`: ably · /dis ·  either · /display · /rem · /re ·  the · either  *(init: able ·  them · /dis · them · ability)*
- `key R_z`: ably · /dis ·  either · /display · /rem · ibly · /en · /re  *(init: -in · /dis · /show · /watch · (ed)*
- `query S`:  somehow ·  freaking ·  vastly ·  supposedly ·  allegedly ·  invariably ·  solely ·  wholly  *(init:  YOU ·  therefore ·  Also ·  PLEASE ·  🙂)*
- `query S_z`: 方式 ·  Forrest ·  Kashmir ·  Shemale ·  saya ·  Palestinians ·  axiom ·  Baba  *(init:  vous ·  TestUtils · .bean ·  saya · Vous)*
- `query R`:  suck ·  раз ·  priorit ·  implant ·  actually ·  voluntarily ·  inhab ·  Residents  *(init:  summar ·  togg ·  dred ·  homeschool ·  bef)*
- `query R_z`:  раз ·  suck ·  actually ·  priorit ·  assim ·  implant ·  voluntarily ·  not  *(init:  summar ·  preview ·  bef ·  togg ·  dred)*

**Top keys:**

-  when he finished. Often you sense that the judges⟪ commit⟫ to their
- , and I head towards Fureai Park.⏎⏎⟪Confirm⟫ing that
-  should never start out asking how much data you should⟪ incorporate⟫ in your
-  and 200+ comments. Tru is constantly⟪ align⟫ing himself
-  worst i've ever put out there. Rather than⟪ hide⟫ it away
-  behavior.⏎⏎While speaking or writing, you need to⟪ welcome⟫ the recipient
- -mediated folding, post-translational modifications, ⟪elim⟫ination of
-  a cooperative governance structure to guide these efforts?⏎⏎Con⟪duct⟫ a Data

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  they simply wouldn't endure what you have⟦ to⟧  →   growing, they simply wouldn't⟪ endure⟫ what  (0.74, h0)
-  that he WORSHIPS it.⟦ We⟧  →   serves a purpose", we can⟪ conclude⟫ ⏎  (0.41, h0)
-  look to trade market cycles then you want⟦ to⟧  →   asking how much data you should⟪ incorporate⟫ in  (0.63, h0)
-  of a newly created block. The second⟦ method⟧  →  Block(). The first method in⟪ invoked⟫ when  (0.89, h0)
- . Surprising how a learned woman like⟦ her⟧  →  ena Knadasamy. She⟪ alleged⟫ in  (0.40, h0)
-  is missing. You suspect stolen identity.⟦ You⟧  →   a threatening phone call. You⟪ notify⟫ the  (0.50, h0)

#### L14 kv0 c14 (head h0) — work 0.030, rate 0.429 | cos(k, init)=0.64, cos(q, init)=0.90, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  validations ·  optimizations ·  innovations ·  doctrines ·  approvals ·  protections ·  disruptions ·  collaborations  *(init:  styles ·  conventions · IVES ·  grids ·  tests)*
- `key S_z`: .dependencies · ulares ·  Validates · folios · clarations · ruptions · .subscriptions ·  Appeals  *(init: ventions · IVES · OTS · brids · (styles)*
- `key R`: cape · ’ · mith · heets · heet · ervice · phere · cope  *(init: ’ · ' · heets · cape · cope)*
- `key R_z`: cape · mith · heets · heet · /interfaces · ’ · cope · /messages  *(init: ' · ’ · heets · ervices · cape)*
- `query S`:  abound ·  mundane ·  freaking ·  miscellaneous ·  rampant ·  purely ·  disgusting ·  burgeoning  *(init:  mundane ·  supernatural ·  miscellaneous ·  worldly ·  inspirational)*
- `query S_z`:  motivational ·  Dietary · .foundation · rylic · Pending ·  inspirational ·  Buffered · Mining  *(init:  multiplic ·  posix ·  powdered · .foundation ·  Dietary)*
- `query R`: nts ·  assets ·  relatives · tics ·  materials ·  pixels ·  waves ·  goodies  *(init: nts ·  assets ·  papers ·  relations ·  variables)*
- `query R_z`:  assets ·  markers · nts ·  relatives · elements · tics ·  materials ·  waves  *(init: nts ·  assets ·  papers ·  variables ·  relations)*

**Top keys:**

-  HIGHER FUNCTIONS A study binaryoptions brokers org⟪ Peters⟫ and P
-  has a few important data structures, e.g.⟪ blocks⟫Map,
- ensor & Kenneth J. Peak⏎⏎The Problem of⟪ Crimes⟫ Against Tour
-  muscles around the head when a headache is present).⏎⟪Tests⟫ are not
-  up the OHL for the next two seasons.⏎⏎⟪(⟫Now,
- , whatever you can do to not fall off.⟪ Actions⟫ are the
-  for the US air force and army. South American⟪ states⟫ immediately called
- . You may want to sell your business or offer⟪ shares⟫ to employees

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to take out. Be cautious in picking⟦ inadequate⟧  →  Never go through cash for pointless⟪ supplies⟫ that  (0.23, h0)
-  Saturn transit. Despite having the interpretation from⟦ the⟧  →  . Carry out the astrological⟪ indicators⟫ from  (0.48, h0)
-  (chooseTarget) takes only about ⟦97⟧  →  Block() is 1957⟪ seconds⟫ whereas  (0.85, h0)
-  though he's had a longer career.⟦ My⟧  →   profile, which has several dozen⟪ endorsements⟫.  (0.22, h0)
- , reading and calculating. The right controls⟦ visual⟧  →   the dominant structure and controls verbal⟪ functions⟫ such  (0.88, h0)
-  in hundreds of videos for vets, and⟦ put⟧  →   a Veterans channel that pulls in⟪ hundreds⟫ of  (0.18, h0)

#### L14 kv0 c37 (head h0) — work 0.022, rate 0.464 | cos(k, init)=0.51, cos(q, init)=0.77, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  ludicrous ·  compassionate ·  luxurious ·  simplistic ·  comprehensive ·  ridiculous ·  delightful ·  unrealistic  *(init:  unconventional · British ·  British ·  reasonable · reasonable)*
- `key S_z`: finalize · implify · _PENDING · precation · .Unsupported · Fantastic · implified · .assertIsInstance  *(init:  unconventional · ouncy · reasonable · historic ·  unreasonable)*
- `key R`: -looking · /non · -minded · (er · /un · ity · ized · ness  *(init: -looking · ness ·  enough · /un ·  yet)*
- `key R_z`: -looking · /non · -minded · (er · /un · ized · 性 · ity  *(init: -looking · /un · ness · NESS ·  enough)*
- `query S`:  abound ·  freaking ·  somehow ·  looming ·  totally ·  hopefully ·  basically ·  largely  *(init:  …. ·  becomes ·  becoming ·  being ·  became)*
- `query S_z`:  a ·  for ·  as ·  is ·  an ·  that ·  are · ’m  *(init:  avec ·  BE ·  eine ·  be · .mode)*
- `query R`:  successful ·  realistic ·  profitable · usty ·  Successful ·  selective ·  dimensional ·  flexible  *(init:  clinically ·  qualitative ·  socially ·  dimensional ·  qual)*
- `query R_z`:  successful ·  realistic ·  selective ·  Successful ·  normal ·  dimensional · usty ·  profitable  *(init:  clinically ·  dimensional ·  socially ·  normal ·  realistic)*

**Top keys:**

-  said that sexually assaulted females should commit suicide by some⟪ grotes⟫que means
-  taking down the police? Do these people have a⟪ rational⟫ bone in
-  the Summer, I really keep my intake to the⟪ strict⟫ minimum to
-  and trying to build a team that is meant for⟪ vintage⟫-era hockey
- ) work, A Brave New World, titled A⟪ Brave⟫ New World
-  gathering data just to gather data? Is there a⟪ sustainable⟫ maintenance schedule
-  You'll need to convert your energy to use⟪ regular⟫ appliances⏎⏎
-  that many people are endorsing others in hopes of a⟪ reciprocal⟫ endorsement,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  machine you want to remote into.⏎⏎An⟦ even⟧  →   on the network.⏎⏎A less⟪ secure⟫ option  (0.82, h0)
-  material. Steel is the least expensive however⟦ less⟧  →  , you can either pick an⟪ artistic⟫,  (0.19, h0)
-  Seattle Seahawks.⏎⏎We said that the argument⟦ was⟧  →  , it's not exactly an⟪ insane⟫ argument  (0.63, h0)
-  already. In fact... Your existence is⟦ a⟧  →  . And there's always a⟪ loophole⟫ out  (0.61, h0)
- ationally at all. It is truly the⟦ most⟧  →   Police” is the Most Rid⟪ic⟫ulous  (0.43, h0)
-  astrology transits. If your life is⟦ not⟧  →   as your life is not an⟪ authentic⟫ expression  (0.77, h0)

#### L14 kv0 c92 (head h1) — work 0.022, rate 0.425 | cos(k, init)=0.43, cos(q, init)=0.60, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`: Suit ·  Mack ·  Merr ·  Exhib ·  Nay ·  Cecil ·  Sidney ·  Dy  *(init:  Viktor ·  Jenny ·  Martin · 38 ·  Kathy)*
- `key S_z`: Suit ·  Dy ·  Sidney ·  Bry · IAM · 862 ·  Cecil ·  Merr  *(init:  Viktor ·  ApiResponse ·  Kathy ·  Vanderbilt ·  Martin)*
- `key R`: /Z · /G · /L · /K · \\_ · -G · /N · -L  *(init: worth · ths · thal · ณ · allery)*
- `key R_z`: /Z · /G · /W · /K · -G · -L · /L · /N  *(init: thal · =cv · /autoload · ณ · worth)*
- `query S`:  squarely ·  Ironically ·  arguably ·  abound ·  speculative ·  iconic ·  whereby ·  freaking  *(init: ):\r\n\r\n · )]\n\n · ])\r\n\r\n · ]}, · />.\n\n)*
- `query S_z`:  Cove ·  Kane ·  Charm ·  LIC ·  Emerald ·  Fab ·  Gentle ·  PAL  *(init: RSA · ]}, · Lee · Alan ·  Ken)*
- `query R`:  Hutch ·  Davies ·  Pry ·  Powell · _suffix ·  Lic · #{ ·  Jones  *(init:  Mrs ·  psychologists ·  Ms ·  Powell ·  Davies)*
- `query R_z`:  Davies · _suffix ·  Hutch ·  Powell ·  Eli ·  Pry ·  Liam ·  Euler  *(init:  Davies ·  William ·  Andrew ·  Professor ·  Mrs)*

**Top keys:**

- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al
-  HIGHER FUNCTIONS A study binaryoptions brokers org⟪ Peters⟫ and P
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
-  of like Pandora, but for video sharing," said⟪ Carey⟫ Martell
-  propaganda and why we fall for it⏎⏎Reading through⟪ Ald⟫ous H
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
-  it's about who plays hard and applies themselves,"⟪ Jed⟫norow
- expecting newbies to trample over.⏎    ⟪ Zack⟫', when

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  don't search Youtube for veteran info,"⟦ said⟧  →   but for video sharing," said⟪ Carey⟫ Mart  (0.59, h0)
-  is to browse people's profiles. Consider⟦ Todd⟧  →   as much by Business Editor Todd⟪ Wass⟫erman  (0.80, h1)
-  to be that person they look up to⟦".⟧  →   imagination. Tru Def and⟪ Trev⟫oy  (0.46, h1)
-  mean a position change to left field (⟦when⟧  →  , but few realize that Andre⟪ Eth⟫ier  (0.43, h0)
- . ⏎⏎Cut to a shot of⟦ K⟧  →  prachaunish, K⟪uld⟫ip  (0.46, h0)
-  totally torture the hockey/pop music analogy,⟦ does⟧  →  , 2008⏎⏎Kid⟪ Taylor⟫ is  (0.23, h1)

### L14 kv1

#### L14 kv1 c62 (head h3) — work 0.033, rate 0.444 | cos(k, init)=0.43, cos(q, init)=0.64, cos(k, q)=+0.41

**Lens reads (trained; init in parentheses):**

- `key S`: Sample · _customer ·  Mesh · SAMPLE · .Customer ·  Morris ·  Sample · renderer  *(init:  environments ·  environment ·  circumstances ·  environmental · Environmental)*
- `key S_z`: _sentences · _SAMPLE · VAR · _customer ·  SAMPLE · SAMPLE ·  Syrians · _ENCODE  *(init:  environments ·  circumstances · .events ·  environment · _EVENTS)*
- `key R`: \xa0 · and · ; · —that · ' · ’ · —which · ...\n\n  *(init: .\n\n · ’.\n\n · *\n\n · .*\n\n · .’\n\n)*
- `key R_z`: and · —which · — · —that · —with · .\n\n · ; · !\n\n  *(init: .\n\n · ’.\n\n · .’\n\n · '.\n\n · .*\n\n)*
- `query S`:  abound ·  squarely ·  angst ·  folks ·  frankly ·  stuff ·  everybody ·  wholly  *(init:  squarely ·  abound ·  largely ·  decidedly ·  understandably)*
- `query S_z`:  printers · -maker ·  notebooks ·  sandwiches ·  indexes ·  embryos ·  neighbors ·  neighbor  *(init:  mañana ·  mysteries ·  watershed ·  afterward ·  signaled)*
- `query R`:  -- ·  - · -- ·  – · — · ...\n\n ·  — · —a  *(init:  – ·  — · —in · —a · —the)*
- `query R_z`:  -- ·  - · -- ·  – · , · — · —which · —all  *(init:  – ·  — · —not · —in · —a)*

**Top keys:**

-  to run back tests over. Those are entirely different⟪ animals⟫.⏎ 
-  but with a big pending lawsuit related to its NCAA⟪ games⟫, not
-  First Sortie⏎⏎We are finally doing something evil⟪-like⟫.⏎⏎⏎It
-  advertise the number of contacts they have in their profile⟪ headline⟫. I
-  below courtesy of Ben Root from the awesome Home Power⟪ magazine⟫. You
-  the first of 30 co-authors on the⟪ study⟫ and a
-  where queens once copulated with dead horses at religious⟪ ceremonies⟫, where
- new sites are] few and far between in those⟪ markets⟫, as

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Avril has outgrown her whiny⟦ phase⟧  →   Doherty is also going⟪ --⟫ score  (0.58, h3)
-  to find a way to work around Eth⟦ier⟧  →   we all know about his health⟪ issues⟫.  (0.19, h3)
-  in the knowledge that tomorrow may be entirely⟦ different⟧  →   joys of a Christmas to come⟪?⏎⏎⏎⟫Of  (0.82, h3)
-  most of the time, because they taste⟦ better⟧  →   to the strict minimum to function⟪...⟫a  (0.44, h3)
-  that protects an NBA owner from getting the⟦ axe⟧  →   his loss of "free speech⟪."⏎⏎⏎⟫Yeah  (0.57, h3)
-  how propaganda was exploited with frightening effectiveness under⟦ Hitler⟧  →   is exploited in modern dictatorships⟪:⏎⏎⏎⟫And  (0.77, h3)

#### L14 kv1 c106 (head h3) — work 0.031, rate 0.474 | cos(k, init)=0.44, cos(q, init)=0.71, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`:    \n\n ·   \n\n ·  a · '\r\n\r\n ·  \r\n\r\n ·  ..\n\n · ])\r\n\r\n · .a  *(init: !!)\n · !! · !!\n · !!\n\n ·  ..\n\n)*
- `key S_z`:  \r\n\r\n ·  \n\n · \r\n\r\n · ` ·    \n\n · \n\n ·   \n\n · ####  *(init: !!)\n · !!. · .;\n · .." ·  [{\n)*
- `key R`: -) · ses · eing · Moreover · oretical ·  _) · Your · odos  *(init: Furthermore · ...\r\n · There · atte · ...\n\n)*
- `key R_z`: -\n\n · -) · _) ·  //= · liament · Moreover · "C · "P  *(init: There · “There · “So · “We · “If)*
- `query S`:  hopefully ·  freaking ·  unfortunately ·  abound ·  heavily ·  supposedly ·  sadly ·  understandably  *(init:  HUGE ·  abound ·  angst ·  freaking ·  understandably)*
- `query S_z`:  jumper ·  respons ·  link ·  click ·  aujourd ·  experi ·  ici ·  read  *(init:  seulement ·  neighbour ·  Seite ·  neighbor ·  weil)*
- `query R`: ...\n\n\n · \n\n\n · ...\n\n ·  ...\n\n · ...\n ·  […]\n\n · ......\n\n ·  ...\n  *(init:  ... · ... · … ·  … · ....)*
- `query R_z`: ...\n\n\n · \n\n\n ·  ...\n\n · \n\n\n\n · ...\n\n · ......\n\n · ...\n · ....\n\n  *(init:  ... · … ·  .... · .... · .....)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  together, so don't let this article discourage you⟪!⏎⏎⟫So You
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- ichia coli Cluster Evaluation⏎⏎Cite This Article⟪⏎⏎⏎⟫Highlight and
-  for more than a couple of days at a time⟪.⏎⏎⟫On average
-  to disagree,' settling their differences as friends and allies⟪.⏎⏎⟫    At
- oks 7803⏎    5020 Bergen⟪⏎⏎⟫prote
-  or too little past data does not give accurate prediction⟪.⏎⏎⟫(1

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  library, which has some features missing in⟦ php⟧  →  , then follow the below steps⟪.⏎⏎⟫You  (0.18, h2)
-  server handler thread (with a max_queue⟦_size⟧  →   a new block for a file⟪.⏎⏎⟫       (0.13, h2)
- Saturday, November 8, 201⟦4⟧  →   to⏎⏎Thanks lovelies⟪!⏎⏎⏎⟫Saturday  (0.64, h3)
- ⏎⏎⏎    Eleven minutes after the proclamation of⟦ Israel⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.74, h3)
-  plant families and have distinct features and cultural⟦ needs⟧  →   identify lilies and orchids⟪.⏎⏎⏎⟫     (0.62, h3)
-  we can do automatically ⏎      without it⟦.⏎⟧  →   do automatically ⏎      without it⟪.⏎⟫       (0.63, h3)

#### L14 kv1 c81 (head h3) — work 0.027, rate 0.496 | cos(k, init)=0.45, cos(q, init)=0.70, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`:  ..\n\n · ......\n\n ·  ## · !!! · ???\n\n · ??\n\n · """\r\n\r\n ·  ()  *(init: µ · """\n\n\n · 119 · ############################################################ · "]=)*
- `key S_z`: ?: ·  ## ·  ..\n\n · 'https ·  '{} ·  -= · ......\n\n · ('{}  *(init: -= · µ · HttpResponse · Posted · }\\)*
- `key R`: ️ ·  &# · /% · ¦ ·  ...\n\n ·  ... · GEST · etat  *(init: nels ·  ...\n ·  ?\n · (...)\n ·  ·)*
- `key R_z`: ️ · ,to · /% ·  prime · emale ·  /* · .Place · ENAME  *(init:  ?\n · (...)\n · \tsp · âm · lld)*
- `query S`:  mainly ·  organisers ·  HUGE ·  ppl ·  lately ·  yeah ·  aka ·  clash  *(init:  stuff ·  info ·  guy ·  alot ·  yeah)*
- `query S_z`: .! ·  № ·  .' · _like ·  [... · .pc · ление ·  www  *(init:  refs · .pc ·  ][ ·  usize ·  .')*
- `query R`:  ¦ ·  › ·  · · \u200b ·  © ·  &# ·  : ·  {{  *(init:  ... ·  ...\n ·  .. · ...\n · ...)*
- `query R_z`:  ¦ ·  : ·  › ·  · ·  © ·  {{ · \u200b · ¦  *(init:  ... ·  .. ·  ...\n · .. ·  [...])*

**Top keys:**

- atari⏎⏎Would love a comment every so often⟪ <<⟫⏎⏎Sh
- Page 29 of 75⏎⏎2 8⟪ •⟫ R E
-  grandfather’s only child’s sons is related to me⟪?⏎⏎⏎⏎⏎⏎⟫A and
-  US global militarization / FRFI 211 Oct⟪ /⟫ Nov 
- 141.jpg⏎Actias luna female sjh⟪.JPG⟫⏎Scient
- cuase of global FSNamesystem lock⏎⏎⏎⏎   ⟪ •⟫ Type:
- 20:21⏎⏎    And the story continues.⟪ ♥⟫Listening to
-  New Page Talk0⏎⏎⏎Transpersonal Psychology: Integral⟪ ·⟫ Esoteric

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- itsu Ebisu Chuugaku — solar⟦blade⟧  →  itsu Ebisu Chuugaku⟪ —⟫ solar  (0.61, h3)
- . I've reposted it below.⏎⏎⟦ ⟧  →   reactions⏎⏎comments (7)⏎⏎⟪ ⟫ •  (0.74, h3)
- 1300, then how much did he⟦ spend⟧  →  age is still there) ?⟪⏎⏎⏎⏎⏎⏎⏎⟫A  (0.40, h3)
- 9-04-20 20:⟦21⟧  →  0221661⏎Format Type⟪ :⟫ Mass  (0.11, h3)
- Comparative Studies⏎Culture · List of⟦ Topics⟧  →  ⏎Nirvāna⟪ ·⟫ Three  (0.28, h3)
-  mutual respect.⏎⏎⏎  • United States⏎⏎⏎⟦   ⟧  →   respect.⏎⏎⏎  • United States⟪⏎⏎⏎⟫     (0.39, h3)

#### L14 kv1 c23 (head h3) — work 0.027, rate 0.508 | cos(k, init)=0.53, cos(q, init)=0.66, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`: Javascript · #plt · ８ ·  Javascript · １０ · 'url · _NM ·  `%  *(init: ５ · """\r\n\r\n · """\n\n · ')\r\n\r\n · $\\)*
- `key S_z`: #plt · #import · .proj · Javascript · =username · 'url ·  PMID · '%(  *(init: =` · ８ ·  '-- · $\\ ·  şi)*
- `key R`:  \u200b\u200b ·  to ·  hasattr · ted ·  anywhere · self · cape · lob  *(init: ️ · amp · +_ · '- · enas)*
- `key R_z`:  hasattr ·  to · ted ·  \u200b\u200b · cape ·  anywhere · ':\n\n ·  importantly  *(init: +_ · '- · _" · ') · ']()*
- `query S`:  supposedly ·  abound ·  vehement ·  squarely ·  decidedly ·  kinda ·  freaking ·  downright  *(init:  abound ·  freaking ·  kinda ·  angst ·  vehement)*
- `query S_z`:  nosotros ·  muchos ·  nada ·  certains ·  mucho ·  nephew ·  après ·  spiel  *(init:  mmap ·  colormap ·  viz ·  selv · _iface)*
- `query R`:  `" · .\n\n · (** ·  (** ·  -- · [^ ·  (` · (`  *(init:  -- ·  — · — · -- · –)*
- `query R_z`:  `" · .\n\n · (** · [^ ·  (` ·  -- ·  (** · (`  *(init:  -- ·  — · — · -- · –)*

**Top keys:**

-  and past results. Different earnings-based approaches are used⟪ depending⟫ on whether
- . More importantly, understand that managing a data portfolio⟪–⟫muchlike
-  countries with underdeveloped infrastructures, which also⟪ tends⟫ to involve
-  problem abroad.⏎⏎Related Problems⏎⏎There are several problems⟪ related⟫ to crimes
- ., localized vs. multistate clusters). Even⟪ <⟫100%
-  particular plant they are on. These caterpillars⟪ tend⟫ to be
-  breaches of 2018 remained at a consistent pace⟪ compared⟫ to the
-  in their body? ⏎⏎Without a police presence⟪–⟫without an

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  know what's another good sign? When⟦ someone⟧  →   lax with their standards. What⟪â⟫€™  (0.53, h3)
-  police presence–without an authoritative, trained⟦ presence⟧  →   ⏎⏎Without a police presence⟪–⟫without  (0.94, h3)
-  in St. Louis and Atlanta. The⟦ markets⟧  →   anyplace in Texas is popular⟪--⟫1  (0.36, h3)
-  vet myself. It's never occurred to⟦ me⟧  →   content.⏎⏎"People don't search⟪ Youtube⟫ for  (0.40, h3)
-  will never be finished. This is asset⟦ management⟧  →   understand that managing a data portfolio⟪–⟫much  (0.39, h3)
-  and rest assured, as your friends'/⟦family⟧  →   rest assured, as your friends⟪'/⟫family  (0.88, h3)

### L14 kv2

#### L14 kv2 c77 (head h5) — work 0.040, rate 0.482 | cos(k, init)=0.62, cos(q, init)=0.86, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`:  maximum ·  minimum ·  extreme ·  comprehensive ·  deep ·  Mild ·  partial ·  mild  *(init: High · high ·  High ·  high · Low)*
- `key S_z`: .Simple · _HIGH · _FAR · Partial · final ·  partial · _MIDDLE · _least  *(init: high · High · .High · .high ·  High)*
- `key R`: most · mente · -hearted · ening · (er · ness ·  enough · ebin  *(init: ening · (er · ened · -hearted · /high)*
- `key R_z`: most · ening · -hearted · (er · mente · -standing · -minded · Enough  *(init: (er · ening · /small · ened · -hearted)*
- `query S`:  freaking ·  basically ·  HUGE ·  kinda ·  abound ·  looming ·  somehow ·  huge  *(init:  freaking ·  downright ·  basically ·  abound ·  looming)*
- `query S_z`:  alguna ·  uncomment ·  removes ·  unicode ·  unsupported · unsupported ·  unlimited · .iteritems  *(init: 稍 ·  whatever ·  above ·  Typical ·  masih)*
- `query R`:  Big · GLOBALS ·  Far ·  Petty ·  Fuller ·  Farrell ·  big · Big  *(init:  Small ·  Large ·  small ·  Big ·  Petty)*
- `query R_z`:  Big ·  outer ·  Far ·  Fuller · GLOBALS ·  Petty · ses · Big  *(init:  Small ·  Large ·  small ·  Big ·  Petty)*

**Top keys:**

-  is a loophole. Now let's go onto a⟪ broader⟫ area.
- 'll never read the Lord of the Rings books,⟪ high⟫ fantasy
-  it is unlikely you would die from it. The⟪ general⟫ consensus should
- -established relationship exists between increases in crime and tourism;⟪ major⟫ economic crimes
-  Boston and not in metro New York. For the⟪ vast⟫ majority of
-  not an authentic expression of the beliefs and values the⟪ greater⟫ disruptive the
- 2) and the impracticality and expense of⟪ better⟫ performing technologies
-  try to touch everything they possibly can, but the⟪ further⟫ they spread

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  machine you want to remote into.⏎⏎An⟦ even⟧  →   were on the network.⏎⏎A⟪ less⟫ secure  (0.80, h5)
-  Shin•Seishun Sonomono⟦ (⟧  →  8. Hobo Brazil (⟪Less⟫ Vocal  (0.32, h5)
-  or concentrating. It can have can have⟦ long⟧  →  . It can have can have⟪ long⟫ term  (0.92, h4)
- ⏎You are very active Higher You are⟦ inactive⟧  →   Needs⏎You are very active⟪ Higher⟫ You  (0.52, h5)
-  and make sure we remain sustainable in the⟦ long⟧  →   sure we remain sustainable in the⟪ long⟫ term  (0.96, h4)
- ril has outgrown her whiny phase⟦.⟧  →   is Avril Lavigne?⟪ Short⟫ answer  (0.43, h5)

#### L14 kv2 c11 (head h4) — work 0.018, rate 0.513 | cos(k, init)=0.32, cos(q, init)=0.57, cos(k, q)=+0.55

**Lens reads (trained; init in parentheses):**

- `key S`: 171 · $', · ()))\n\n · """\r\n\r\n · :'+ · -"+ · '))\n\n\n · ')\r\n\r\n  *(init: Fin · riel · INF · 166 · 111)*
- `key S_z`: inas · ENE · UME · verages · $', · ']* · }< · ệ  *(init: Kin · _floor · riel · ella · 966)*
- `key R`: ses ·  particular · ads ·  appropriate ·  same · irl ·  more · ’re  *(init: ously · 13 · ipple · 6 · ankind)*
- `key R_z`: ov · ads · ses · ither ·  appropriate ·  more ·  Javascript · (),'  *(init: 13 · 6 · ipple · 7 · 17)*
- `query S`:  freaking ·  weird ·  kinda ·  perv ·  eer ·  supposedly ·  ironically ·  angst  *(init:  petty ·  freaking ·  shimmer ·  precious ·  skyrocket)*
- `query S_z`:  vests ·  dispro ·  inf ·  hic ·  tym ·  aver ·  ev ·  bpp  *(init:  fluct ·  surpass ·  extrav ·  substant ·  immac)*
- `query R`:  particular ·  tiny ·  clarity · pper ·  utmost · ablish ·  Small ·  certainly  *(init: ocker · -between ·  Firstly ·  &= · /from)*
- `query R_z`:  particular ·  tiny ·  clarity ·  utmost ·  certainly · ')}} ·  manera ·  ah  *(init: ocker · -between ·  operational · ucks ·  geological)*

**Top keys:**

-  to bring kids in has improved. They have done⟪ a⟫ better job
- By William Peacock, Esq. on April⟪ ⟫29,
-  to⏎⏎Thanks lovelies!⏎⏎⏎Saturday, November⟪ ⟫8,
-  the bolts by flipping the frame over.⏎⏎After cent⟪ere⟫ing the
-  29, 2019, last accessed July⟪ ⟫7,
- 't noticed already. In fact... Your existence is⟪ a⟫ loophole.
- ol Immunopathol 70,177-189⟪ ⟫7 Pl
-  to be bitter which he showed he was, was⟪ a⟫ display of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- LAN IP Address" –  Matt Jun⟦ ⟧  →   Address" –  Matt Jun⟪ ⟫4  (0.64, h4)
- . –  chrisaycock Jan⟦ ⟧  →    chrisaycock Jan⟪ ⟫15  (0.90, h4)
-  Martin⏎    2019-04⟦-⟧  →      2019-04⟪-⟫10  (0.18, h4)
- Thanks lovelies!⏎⏎⏎Saturday, November⟦ ⟧  →  velies!⏎⏎⏎Saturday, November⟪ ⟫8  (0.47, h4)
-  Peacock, Esq. on April⟦ ⟧  →  , Esq. on April⟪ ⟫29  (0.91, h4)
-  on food is rated at 1 in⟦ ⟧  →   is rated at 1 in⟪ ⟫500  (0.30, h4)

#### L14 kv2 c58 (head h4) — work 0.015, rate 0.437 | cos(k, init)=0.55, cos(q, init)=0.83, cos(k, q)=+0.67

**Lens reads (trained; init in parentheses):**

- `key S`: """\r\n\r\n · ".\n\n\n\n · ！\n\n · */\n\n · '));\n\n · '''\n\n · ?>\n\n · ###\n\n  *(init: """\r\n\r\n · """\n\n\n · ############################################################ · */\n\n · "},\n)*
- `key S_z`: ！\n\n · "),\n\n · }));\n · },\n · ,...\n · ,...\n\n · %;\n · */\n\n  *(init: .Flag · -reference ·  Downloads · checkout · /footer)*
- `key R`:  Ś ·  · · ifié ·  ................................ ·  \u200b ·  Monk ·  ↓ · utors  *(init: theless · arrant · tempts · _border · tlement)*
- `key R_z`:  Ś ·  Monk ·  marked · :', ·  【 · ifié · 此 ·  improper  *(init: _border · arrant · .brand ·  marked · Peer)*
- `query S`:  mainland ·  worldwide ·  heartbreaking ·  Workflow ·  Flag ·  favorable ·  Everyday ·  workflow  *(init: .Flag ·  decrease · _recovery · 13 · .For)*
- `query S_z`: Allowed ·  Favorites · MainWindow · _destroy · _expiry · _forward · ("../../ · _footer  *(init: _forward · Allowed · _destroy ·  USD ·  Favorites)*
- `query R`:  Ś ·  ↓ ·  marked · Alt · _arrow · .my · (er · mia  *(init:  ↓ ·  concise ·  ✓ · _below · wich)*
- `query R_z`:  marked ·  Ś ·  ↓ · /im · Alt · _arrow ·  wrongful ·  oa  *(init:  ↓ · ın · _below ·  curled · _desc)*

**Top keys:**

- ⏎this wiki⏎Add New Page⏎⏎Ad blocker⟪ interference⟫ detected!⏎⏎⏎⏎
-  a legal issue and/or a location⏎⏎Find a⟪ Lawyer⟫⏎⏎More
-  becuase of global FSNamesystem lock⏎⏎⏎⏎⟪   ⟫ • Type
-  : 21 Minutes ago!⏎⏎The Fiery Cross⟪ Reviews⟫⏎⏎ 
- 3, 2013) - News -⏎Switch⟪ Lights⟫⏎⏎The
-  II⏎⏎Joeyray's Bar⏎Prev ⟪1⟫ 4
- 4⏎⏎⏎Issue link:⏎⏎Contents of this Issue⏎⏎⏎⟪Page⟫ 29
- Escherichia coli Cluster Evaluation⏎⏎Cite⟪ This⟫ Article⏎⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  at what frequency.⏎⏎share¦improve⟦ this⟧  →   suggestions?⏎⏎share¦improve⟪ this⟫ question  (0.40, h4)
-  a production server.)⏎⏎share¦improve⟦ this⟧  →   advanced!!⏎⏎share¦improve⟪ this⟫ question  (0.38, h4)
-  find more options.⏎⏎share¦improve⟦ this⟧  →   options.⏎⏎share¦improve⟪ this⟫ answer  (0.39, h4)
-  soy balance me out?⏎no reactions⏎⏎⟦comments⟧  →   me out?⏎no reactions⏎⏎⟪comments⟫ (  (0.87, h4)
-  Chuugaku — solarblade @ ⟦6⟧  →  aku — solarblade @ ⟪6⟫:  (0.97, h4)
-  from Thomas Jefferson:⏎⏎“If a nation expects⟦ to⟧  →   Jefferson:⏎⏎“If a nation expects⟪ to⟫ be  (0.97, h4)

#### L14 kv2 c60 (head h5) — work 0.013, rate 0.432 | cos(k, init)=0.71, cos(q, init)=0.78, cos(k, q)=+0.19

**Lens reads (trained; init in parentheses):**

- `key S`:  plaster ·  Soil ·  mainstream ·  bigot ·  Mama ·  psychedelic ·  elder ·  Palestinian  *(init:  brig · (resultado · 312 ·  Django ·  TensorFlow)*
- `key S_z`: .startTime ·  membr · .foundation ·  Sidney ·  ListItem ·  menuItem ·  Macro ·  systemd  *(init:  brig · .foundation ·  Predicate ·  bestellen ·  ansible)*
- `key R`: ´s · ankind · ovo · ’s ·  versus ·  ® · cir ·  kosten  *(init: ovo · ankind ·  necessity · allen · uffman)*
- `key R_z`: ´s · ovo · JS ·  ® ·  versus · ’s · ankind ·  kosten  *(init: ovo · ankind ·  necessity · allen · cir)*
- `query S`:  freaking ·  downright ·  rampant ·  wholly ·  squarely ·  badass ·  mainstream ·  arguably  *(init:  aforementioned ·  amidst ·  badass ·  understandably ·  underrated)*
- `query S_z`:  compromised ·  compromise ·  compromising ·  genuine ·  compromises ·  founded · enuine ·  authentic  *(init: そして · Discuss ·  discussing · .disconnect ·  interviewed)*
- `query R`: ———— · » ·  cbd ·  —\n\n · abe · 【 · « ·  snapchat  *(init:  the · uit · ———— · ———————— · EA)*
- `query R_z`: ———— · imu · abe ·  Little · ■ · 【 · » ·  the  *(init: uit · imu ·  the · ———— · upon)*

**Top keys:**

- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
-  song that IS tied to the series and is about⟪ Rock⟫ Lee (
-  thats great, otherwise it looks comical - and⟪ II⟫4 is
- .)⏎⏎This is mostly a smartass way of saying⟪ Kid⟫ Taylor got
- ⏎⏎Last quarter I pointed out the biggest difference between⟪ EA⟫ and Activ
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
-  two into the smoldering cauldron of⟪ leaf⟫ mediocr

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  bodies."⏎⏎Yeah, they certainly won't⟦ mourn⟧  →   one is going to mourn Donald⟪ Sterling⟫'s  (0.48, h5)
- ,177-189 7 Plcare⟦lla⟧  →   20 EMOTION 529⟪ Binary⟫ options  (0.33, h5)
- .6 billion in debt and investors thanked⟦ ⟧  →   pointed out the biggest difference between⟪ EA⟫ and  (0.13, h5)
-  decision about your build.⏎⏎9 Reason⟦s⟧  →  ⏎⏎Part of the appeal of⟪ tiny⟫ houses  (0.30, h5)
-  the accuracy or completeness of the information provided⟦ by⟧  →  ⏎⏎The values provided by the⟪ Daily⟫ Int  (0.36, h5)
- . (Frontenacs defenceman⟦ Taylor⟧  →  Frontenacs defenceman⟪ Taylor⟫ D  (0.43, h4)

### L14 kv3

#### L14 kv3 c14 (head h7) — work 0.044, rate 0.479 | cos(k, init)=0.36, cos(q, init)=0.74, cos(k, q)=+0.19

**Lens reads (trained; init in parentheses):**

- `key S`:  Panasonic ·  gastric ·  Hollande ·  botanical ·  Kaepernick ·  cryptography · Titan ·  Lutheran  *(init: 940 ·  pursuit ·  Molly ·  Luna · )\n\n\n\n\n\n\n\n)*
- `key S_z`:  Panasonic · .BigInteger · Lexer ·  Hollande ·  Dissertation · .Azure · SQLite · .rabbit  *(init:  Osw ·  Rutgers ·  Ebook ·  diplomacy ·  qemu)*
- `key R`: ische · ette · loth · .timedelta · Nova · urrent ·  remainder · (Scene  *(init: -sama · incerely · setCurrent ·  anytime ·  Otherwise)*
- `key R_z`: ')-> · smouth · ische · Nova · rete · (Scene · urrent · ette  *(init: incerely · -sama · setCurrent ·  Otherwise ·  anytime)*
- `query S`:  freaking ·  aforementioned ·  aka ·  amongst ·  abound ·  badass ·  petty ·  basically  *(init:  freaking ·  abound ·  arguably ·  somehow ·  looming)*
- `query S_z`:  inflater ·  🙂 ·  Pune · asonic ·  PSA ·  dehydration ·  esa ·  PSI  *(init:  speculative · contained ·  rapport ·  QPixmap ·  onwards)*
- `query R`: (-- · ITA · ita · isha · adies ·  Vatican ·  Ibid · unks  *(init:  the · і · ouce · ITA · 【)*
- `query R_z`: (-- ·  Ibid · theless · ita · ITA ·  ли · isha · puts  *(init:  the · і · ouce · 【 ·  General)*

**Top keys:**

-  for her sibling and a long-distance relationship with boyfriend⟪ Raphael⟫ (S
-  • Drill⏎⏎Total Cost: $140⏎⏎C⟪ubby⟫ inspiration⏎⏎
- , I believe I know what people want."⏎⏎War⟪rior⟫ Works,
-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This
- expecting newbies to trample over.⏎    ⟪ Zack⟫', when
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
-  to confirm this point I have to buy and read⟪ Rita⟫ Baner
- ips-and-tricks/backward-forecast http://⟪pak⟫accountants

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  my pc. (I actually haven't⟦ used⟧  →  , you can use something like⟪ goto⟫ my  (0.75, h7)
- . The same weekend, he was contacted⟦ by⟧  →   SXSW with two performances,⟪ Pepsi⟫ producers  (0.32, h7)
-  Felipe Lopez went for less money. Even⟦ using⟧  →   especially when a guy like Felipe⟪ Lopez⟫ went  (0.25, h7)
-  making me all teary eyed and reminiscent⟦,⟧  →   me of K. K.⟪ Shah⟫ in  (0.25, h7)
- Casting are entirely different animals. –⟦ ⟧  →   forecasting? http://www.sp⟪ider⟫financial  (0.30, h7)
-  and specialty drinks, as well as desserts⟦,"⟧  →   toys, etc.," says⟪ Darren⟫ Tr  (0.38, h7)

#### L14 kv3 c66 (head h6) — work 0.027, rate 0.470 | cos(k, init)=0.36, cos(q, init)=0.71, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`: """\r\n\r\n · ')\r\n\r\n · Ak · ))\r\n\r\n · '''\r\n · """\n\n\n · '))\n\n\n · ]\r\n\r\n  *(init:  Fe ·  iron ·  Ja · Fe ·  Ke)*
- `key S_z`: '''\r\n · ))\r\n\r\n · _RO · '))\r\n · """\r\n\r\n · }"\n\n · ucas · Ram  *(init:  Fe ·  Ja ·  Queen ·  Ke ·  iron)*
- `key R`:  ® ·  ($( · vars · -L · ár · ism · -G · -La  *(init: -Fi · imap · velle · air · aldi)*
- `key R_z`:  ® · vars · -L · -La · -G · -Z · ár · CRT  *(init: -Fi · imap · velle · air · taire)*
- `query S`:  freaking ·  downright ·  supreme ·  looming ·  bliss ·  openly ·  aka ·  oversees  *(init:  freaking ·  Putin ·  squarely ·  hefty ·  looming)*
- `query S_z`:  Zw ·  Zwe ·  Pas ·  Peach ·  Maui ·  Raz ·  Vive ·  Boca  *(init:  Klaus ·  Shiv ·  Boiler ·  Jeremy ·  Quaternion)*
- `query R`:  Ros ·  Luc ·  Ol ·  Mc ·  Mo ·  Pert · lama ·  Dist  *(init:  Ja ·  Ar ·  Mo ·  Ger ·  Ir)*
- `query R_z`:  Ros ·  Luc ·  Ol ·  Mo ·  Pert ·  Lan ·  Ber ·  Mc  *(init:  Ja ·  Mo ·  Ar ·  Hor ·  Ol)*

**Top keys:**

- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
-  earn cryptocurrencies, firewood.⏎⏎⏎2. What is⟪ Pre⟫search?⏎⏎
-  of teamwork and passion as to push their brand "⟪Tr⟫u Society
- ?⏎I can't pick just one. Anything by⟪ Kas⟫ie West
-  Birthday!⏎⏎On April 1st, little Miss⟪ Gr⟫acen turned
-  copy the desired format.⏎⏎EID Johnson JR.⟪ Es⟫cherich
-  propaganda and why we fall for it⏎⏎Reading through⟪ Ald⟫ous H
-  had originally been used by other compilers, aside from⟪ QB⟫. It

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  put on an outstanding performance. The same⟦ weekend⟧  →   own. ⏎⏎Recently,⟪ Trev⟫oy  (0.18, h6)
-  the film’s flaws is actually how good⟦-hearted⟧  →   by a progressive social worker named⟪ Laurent⟫ (  (0.14, h6)
-  as their primary platform. More information about⟦ the⟧  →  /26/2012 --⟪ Mart⟫ell  (0.16, h6)
-  and specialty drinks, as well as desserts⟦,"⟧  →   plays hard and applies themselves,"⟪ Jed⟫nor  (0.33, h6)
-  in value or economic efficiency for the company⟦.⟧  →   Mexico was the ideal location for⟪ Guill⟫ermo  (0.20, h6)
-  him. There is some fighting but I⟦ think⟧  →   together at Fraser's Ridge.⟪ Jamie⟫ gets  (0.56, h6)

#### L14 kv3 c72 (head h7) — work 0.025, rate 0.439 | cos(k, init)=0.58, cos(q, init)=0.71, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  satellite ·  blockchain ·  chemical ·  audio ·  cybersecurity ·  cryptographic ·  firearms ·  semiconductor  *(init:  tree · (tree ·  boat ·  bird · \ttree)*
- `key S_z`: .audio · .graph · (Graph · -graph ·  lipid ·  satellite ·  Satellite ·  Marine  *(init: -radio ·  radio · Wire · (tree ·  Airport)*
- `key R`: -related · /video · ic · chedulers · -only · keeping · easy · -intensive  *(init: -related · borne · arith · roll · astic)*
- `key R_z`: -related · works · /video · easy · ic · READ · summary · writing  *(init: borne · -related · arith · /pub · roll)*
- `query S`:  freaking ·  downright ·  decidedly ·  eclectic ·  mainstream ·  vastly ·  rampant ·  largely  *(init:  freaking ·  rampant ·  looming ·  mainstream ·  pervasive)*
- `query S_z`:  liberal ·  standards ·  graduate ·  complicated ·  outlook · _COMPLEX ·  federal ·  regulating  *(init:  civilian ·  confusing ·  surplus ·  creeping ·  petty)*
- `query R`:  …. · itized ·  financial ·  radio ·  […] ·  aviation ·  guitar ·  […]\n\n  *(init:  optical ·  grocery ·  workplace ·  technological · (er)*
- `query R_z`:  …. ·  financial ·  radio · itized ·  aviation ·  cannabis ·  immigration ·  chemical  *(init:  optical ·  grocery ·  workplace ·  technological · (er)*

**Top keys:**

-  tiny house. What are you getting into by installing⟪ solar⟫ panels?
-  to build a team that is meant for vintage-era⟪ hockey⟫. What
-  night. You call the police.⏎⏎We turn to⟪ police⟫ because we
-  Regina’s Public and Catholic school boards to provide basic⟪ military⟫ training to
- ⏎⏎As 2018 draws to a close,⟪ cybersecurity⟫ breaches continued
-  discuss their response to this threat to their security.⏎⏎⟪Military⟫ changes⏎⏎
-  the problem and to evaluate responses. The guide addresses⟪ tourist⟫ crimes committed
-  an effort to determine the impact of human-caused⟪ climate⟫ change on

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the article. I definitely do think solar⟦ energy⟧  →  . I definitely do think solar⟪ energy⟫ and  (0.77, h6)
-  which in turn generated practical arrangements in both⟦ military⟧  →   turn generated practical arrangements in both⟪ military⟫ and  (0.77, h6)
-  Steel is the least expensive however less kept⟦ up⟧  →  . You can get an exquisite⟪ rooftop⟫ out  (0.20, h7)
-  would otherwise have no interest in joining the⟦ military⟧  →   have no interest in joining the⟪ military⟫,  (0.68, h6)
-  cord and controls survival functions, such as⟦ breathing⟧  →   controls survival functions, such as⟪ breathing⟫,  (0.91, h6)
- iques including biochemistry, gen⟦etics⟧  →   biochemistry, gen⟪etics⟫   (0.68, h6)

#### L14 kv3 c100 (head h7) — work 0.021, rate 0.432 | cos(k, init)=0.57, cos(q, init)=0.81, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`:  hotel ·  plateau ·  genome ·  sauna ·  bakery ·  Hotel ·  bomb · Hotel  *(init:  session ·  forum ·  campaign ·  Forum ·  subject)*
- `key S_z`:  bakery ·  sauna ·  kinase ·  cipher ·  queue ·  classifier ·  Classifier ·  elevator  *(init:  Forum ·  forum ·  legislature · ную ·  questionnaire)*
- `key R`: (s · arium ·  series · untlet · stress · /framework ·  itself ·  Series  *(init:  itself · arium ·  series · stead · ability)*
- `key R_z`: (s · untlet · stress · arium · lige ·  series · stead · /framework  *(init:  series · arium · stead · /forum ·  itself)*
- `query S`:  freaking ·  badass ·  looming ·  propaganda ·  questionable ·  messy ·  hefty ·  petty  *(init:  propaganda ·  ergonomic ·  firmware ·  biochemical ·  therapeutic)*
- `query S_z`: /the · (the · izza ·  merchandise ·  herpes · …the ·  Mexican ·  Mitsubishi  *(init:  Symfony · Chocolate ·  bakery ·  Bakery · irmware)*
- `query R`:  entire ·  body ·  timeline ·  volcano · (er ·  cylinder ·  device ·  triangle  *(init:  framework ·  system ·  relationship ·  scheme ·  device)*
- `query R_z`:  entire ·  body ·  volcano ·  timeline ·  cylinder ·  device ·  relationship ·  triangle  *(init:  framework ·  paradigm ·  structure ·  scheme ·  device)*

**Top keys:**

-  infrastructure in South America so that Colombia becomes the regional⟪ hub⟫ for operations
-  and search engine with one modeled on a television guide⟪ timeline⟫. The
-  strategic initiative for e-learning is nothing but a new⟪ coat⟫ of paint
-  this ode to the human spirit unfolds in a Montreal⟪ choir⟫ room at
-  These problems, which are beyond the scope of this⟪ guide⟫, include
- atha) "calm abiding," comprises a⟪ suite⟫, type
-  with point-source spread when genetic drift exists within the⟪ reservoir⟫, leading
-  the long stamens characteristic of a lily⟪ flower⟫. Instead

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- -sided headache, and many people with a⟦ migraine⟧  →   of coffee - a caffeine withdrawal⟪ headache⟫.⏎  (0.21, h7)
-  already. In fact... Your existence is⟦ a⟧  →  . And there's always a⟪ loophole⟫ out  (0.80, h7)
-  the young woman from developing.⏎⏎⏎One of⟦ the⟧  →   creates the central conflict in the⟪ film⟫ when  (0.24, h7)
-  for Mozilla Thunderbird and you can follow⟦ same⟧  →   limited, here is the sample⟪ workflow⟫ for  (0.83, h7)
- ities of Living in a Solar-Powered⟦ Tiny⟧  →   turns out that this solar tiny⟪ house⟫ article  (0.38, h7)
-  and search engine with one modeled on a⟦ television⟧  →   that serves to replace Youtube's⟪ dashboard⟫ and  (0.41, h7)

### L14 kv4

#### L14 kv4 c11 (head h8) — work 0.017, rate 0.442 | cos(k, init)=0.49, cos(q, init)=0.74, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  cognitive ·  Cognitive ·  Catholics ·  Psychology ·  psychedelic ·  Colombian ·  Elastic ·  Psychological  *(init:  Bristol ·  Saddam ·  Spielberg ·  Chattanooga ·  bikini)*
- `key S_z`: (poly ·  Cognitive ·  Poly ·  poly ·  cognitive · .todos · (SQL ·  Psychology  *(init:  Toshiba ·  Chattanooga ·  Spielberg ·  Cobra ·  Tunisia)*
- `key R`: -only · -specific · -level · -related · -type · lical · ische · alex  *(init:  vars · MD · ble · ´s · ville)*
- `key R_z`: -only · -specific · -level · -related · -type · -driven · lical · alex  *(init:  vars · MD · ´s · beth · ble)*
- `query S`:  freaking ·  HUGE ·  hopefully ·  somehow ·  abound ·  badass ·  arguably ·  aka  *(init:  freaking ·  hopefully ·  badass ·  somehow ·  HUGE)*
- `query S_z`:  только ·  unlike · そして ·  discussing ·  validating · Granted ·  approving ·  Granted  *(init:  comedian ·  redux ·  gaan ·  underrated ·  renegot)*
- `query R`:  the ·  these · ignon · bies ·  foreign · enheim ·  another ·  scratch  *(init:  the ·  these · imu ·  another · ————————)*
- `query R_z`:  the ·  these ·  scratch ·  foreign · ignon ·  wooden · enheim ·  freshly  *(init:  the · imu ·  Baby ·  each · ######)*

**Top keys:**

- Here's part of that discussion:⏎⏎Q: In⟪ CSP⟫ magazine earlier
-  song that IS tied to the series and is about⟪ Rock⟫ Lee (
- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
-  there.⏎Among them, four are wearing the same⟪ combat⟫ant suits
- .⏎⏎The $2,000 incentive for participating in⟪ Co⟫op the
-  that nothing should be done for the poor on a⟪ political⟫/structural
-  the article. I definitely do think solar energy and⟪ tiny⟫ houses go
-  a compelling show⏎⏎Let me quickly tell you why⟪ Indian⟫ Idol is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , Tru Def made his debut at⟦ SX⟧  →  u Def made his debut at⟪ SX⟫SW  (0.99, h9)
-  whose range continues to decline.⏎⏎Raf⟦ael⟧  →   continues to decline.⏎⏎Raf⟪ael⟫ Fur  (0.97, h9)
-  But it's clear from the conversation with⟦ Nic⟧  →  's clear from the conversation with⟪ Nic⟫odem  (0.95, h9)
-  considered in the 18th century by⟦ John⟧  →   the 18th century by⟪ John⟫ Mich  (0.97, h9)
-  significant. But when you start talking about⟦ Los⟧  →   But when you start talking about⟪ Los⟫ Angeles  (0.88, h9)
- . The bottom fell out of social games⟦,⟧  →  , racing games, mobile,⟪ social⟫,  (0.26, h8)

#### L14 kv4 c108 (head h9) — work 0.016, rate 0.475 | cos(k, init)=0.55, cos(q, init)=0.75, cos(k, q)=+0.71

**Lens reads (trained; init in parentheses):**

- `key S`:  ');\n · '),\n · ."""\n · });\n · });\n\n · """\r\n\r\n · :\n\n\n · ).\n\n\n  *(init: ---------------------------------------------------------------------- · _coll · Environmental · Identification · (gl)*
- `key S_z`: });\n ·  ');\n · .Boolean · nement · .Modified · '),\n · ()],\n · ');\n  *(init: .allowed · .authorization · .Modified · Advertisement · _recovery)*
- `key R`: ffects ·  <!-- ·  ↑ ·  ✓ · odon · ython · or · .partition  *(init: \n · FullScreen · fter · Extras · ifiable)*
- `key R_z`:  <!-- · ffects ·  ✓ ·  ↑ · ][ · ollow · ]( ·  participates  *(init: \n · incr ·  blur · Extras · \n\n)*
- `query S`:  mainly ·  mainland ·  \u200b\u200b ·  widely ·  beforehand ·  chiefly ·  always ·  undoubtedly  *(init:  „ ·  № ·  Hook ·  Mark ·  «)*
- `query S_z`: .common · veal ·  '';\n ·  QWidget · ochrome ·  Claim · .News ·  eines  *(init:  № ·  Mark · -online ·  WHEN · _original)*
- `query R`:  Latest ·  preview ·  Powerful ·  payable · PU ·  slightest ·  Railway · ágina  *(init:  Latest · thro · PREC ·  indispensable ·  passer)*
- `query R_z`:  Latest ·  preview ·  Powerful ·  payable ·  risen ·  Railway · urable · PU  *(init:  Latest ·  preview ·  indispensable · PREC ·  risen)*

**Top keys:**

-  becuase of global FSNamesystem lock⏎⏎⏎⏎⟪   ⟫ • Type
-  2013) - News -⏎Switch Lights⏎⏎⟪The⟫ lights are
- % profit in case of right prediction⏎Free demo⟪ account⟫⏎with
- WIRE) -- 12/26/201⟪2⟫ -- Mart
-  on⏎this wiki⏎Add New Page⏎⏎Ad⟪ blocker⟫ interference detected
-  site⏎⏎Please enter a legal issue and/or a⟪ location⟫⏎⏎Find
- Number of Pages : 979 Pages⏎Status :⟪ Available⟫ For Download
- ? Would soy balance me out?⏎no reactions⏎⏎⟪comments⟫ (7

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- /⏎⏎Other suggestions?⏎⏎share¦improve⟦ this⟧  →   suggestions?⏎⏎share¦improve⟪ this⟫ question  (1.00, h9)
-  a production server.)⏎⏎share¦improve⟦ this⟧  →   server.)⏎⏎share¦improve⟪ this⟫ answer  (0.64, h9)
-  soy balance me out?⏎no reactions⏎⏎⟦comments⟧  →   me out?⏎no reactions⏎⏎⟪comments⟫ (  (0.94, h8)
-  find more options.⏎⏎share¦improve⟦ this⟧  →   loss.⏎⏎share¦improve⟪ this⟫ question  (0.50, h8)
-  — solarblade @ 6:12⟦ am⟧  →  blade @ 6:12⟪ am⟫⏎⏎⏎  (0.94, h9)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  , TX -- (SBW⟪IRE⟫)  (0.98, h9)

#### L14 kv4 c3 (head h9) — work 0.016, rate 0.483 | cos(k, init)=0.30, cos(q, init)=0.65, cos(k, q)=+0.56

**Lens reads (trained; init in parentheses):**

- `key S`: (my · \tmy · Her · Our · she · -my · My · His  *(init: “Our · Her · ；\n · 112 · (hw)*
- `key S_z`: _sum · (my · .some · ume ·  ihre · \tmy · =my · _ONE  *(init: _hw · “Our · ”\n · (hw · iamo)*
- `key R`: /her · /all · SEL ·  particular · .Our ·  respective · anness · /new  *(init:  own ·  Another · other · /her · -other)*
- `key R_z`: /her · /all · .Our · NaN · .We · SEL · =true ·  damned  *(init:  own · /her ·  Another · (other · Another)*
- `query S`:  somehow ·  freaking ·  totally ·  kinda ·  huge ·  purely ·  basically ·  wholly  *(init:  somehow ·  kinda ·  basically ·  purely ·  mainly)*
- `query S_z`: their ·  their ·  our · (us · Their ·  Their ·  Our · “Our  *(init:  please ·  noe · (us · please ·  noi)*
- `query R`:  other ·  their ·  his ·  ..."\n ·  entire ·  our ·  bodily · /her  *(init:  our ·  their ·  the ·  another ·  Our)*
- `query R_z`:  other ·  their ·  his ·  entire · /her ·  bodily ·  our ·  ..."\n  *(init:  our ·  their ·  Our ·  the ·  another)*

**Top keys:**

-  not, in the middle of people wanting to start⟪ a⟫ war.
-  using technology as a replacement for instruments that reside in⟪ an⟫ aging and
-  make clear that a woman had anointed Jesus with⟪ some⟫ extremely expensive
-   • What is the business need? Who uses⟪ this⟫ data and
-  more research to figure out how the different pieces of⟪ my⟫ tiny house
-  of non-functional proteins etc.. Distortion of⟪ this⟫ balance is
-  skin, or peeling soaked wet textile items off⟪ said⟫ skin.⏎⏎
-  be able to control the creation of new units of⟪ a⟫ particular cryptocurrency

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  in the middle of people wanting to start⟦ a⟧  →   middle of people wanting to start⟪ a⟫ war  (0.83, h9)
-  out, the less impact each element of⟦ the⟧  →   the less impact each element of⟪ the⟫ business  (0.70, h9)
-  years suddenly informs you that he is causing⟦ you⟧  →   informs you that he is causing⟪ you⟫ to  (0.47, h9)
-  or peeling soaked wet textile items off⟦ said⟧  →  eling soaked wet textile items off⟪ said⟫ skin  (0.44, h9)
-  but such intemperate opinion took the⟦ she⟧  →   intemperate opinion took the⟪ she⟫en  (0.86, h9)
-  hard top veneer, it goes into⟦ a⟧  →   veneer, it goes into⟪ a⟫ land  (0.68, h9)

#### L14 kv4 c100 (head h9) — work 0.014, rate 0.515 | cos(k, init)=0.29, cos(q, init)=0.47, cos(k, q)=+0.60

**Lens reads (trained; init in parentheses):**

- `key S`:  template ·  net · (net · (file ·  dynamic ·  environmental ·  Parameter ·  Dynamic  *(init:  spin ·  shell ·  mic · Shell ·  Shell)*
- `key S_z`: (net ·  NET · _net ·  net · rett · /rest · _particle ·  template  *(init: Shell ·  Shell ·  mic ·  spin · (shell)*
- `key R`:  themselves · izes · atively ·  itself · ât · ally · lus · ance  *(init: uable · u · cil · ulary · tern)*
- `key R_z`: izes ·  themselves · atively · ally · sembles · ance · lus · -fashion  *(init: uable · ulary · u · using · cil)*
- `query S`:  operatives ·  fabrication ·  textile ·  retail ·  vehement ·  potency ·  primitives ·  microbes  *(init:  potency ·  primitives ·  paints ·  patrols ·  narcotics)*
- `query S_z`: /core ·  pcm ·  latex · \tnet ·  CORE ·  MODE ·  lith ·  Psi  *(init:  powers ·  brass ·  pipes ·  forts ·  corps)*
- `query R`:  outs ·  per ·  moi · ath ·  ann ·  entirely · ses · iegel  *(init: iki · aque ·  sous ·  ::= · imo)*
- `query R_z`:  outs ·  per ·  moi ·  ann ·  entirely · ath · iegel · ses  *(init: iki · aque ·  sous ·  under · imo)*

**Top keys:**

-  not a good GM. Together they are a disaster⟪ waiting⟫ to implode
-  to replace Youtube's dashboard and search engine with one⟪ modeled⟫ on a
-  They view categorized groups as homogenous and privilege category⟪-confirm⟫ing information
-  looks clearly different.⏎⏎He must be from the Leader⟪ class⟫. The
-  like a thick creamy soup to celebrate Winter⏎⏎Soup⟪ time⟫.⏎In
- . One of Guillermo’s competitors currently only operating⟪ out⟫ of Norway
-  it above the music, but his body heaved⟪ ever⟫ so slightly
-  on their feelings. Both live at a residential center⟪ run⟫ by a

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  for large families." Family dining has changed⟦ dram⟧  →   families." Family dining has changed⟪ dram⟫ati  (0.94, h9)
-  TV, we can make our application data⟦-m⟧  →   we can make our application data⟪-m⟫ine  (0.98, h9)
-  (monoamine oxidase)⏎Dementia⟦ par⟧  →  amine oxidase)⏎Dementia⟪ par⟫aly  (0.54, h9)
-  to pierce from the toop surface⟦ all⟧  →  ce from the toop surface⟪ all⟫ the  (0.85, h9)
- 1 Furthermore, we focused on examining the⟦ vari⟧  →  , we focused on examining the⟪ vari⟫-  (0.78, h9)
-  three brightly colored petals. What sets orch⟦ids⟧  →   features and cultural needs that set⟪ them⟫ apart  (0.44, h9)

### L14 kv5

#### L14 kv5 c80 (head h11) — work 0.059, rate 0.425 | cos(k, init)=0.33, cos(q, init)=0.82, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  Adri ·  ak ·  Gl ·  subdiv ·  suk ·  evac ·  succ ·  Arn  *(init:  Al · Al ·  Ad · En ·  En)*
- `key S_z`:  Adri · .Br ·  refl · ogl · /gl · (resp ·  resp · /exp  *(init:  א · א ·  ا ·  Ad ·  Ange)*
- `key R`: ulators ·  Dou · per · ri · ONA · PIC · pp · Evt  *(init: ponential · istrator · /dis ·  sorts · /ex)*
- `key R_z`: PIC ·  Dou · ulators · ONA · Evt ·  dou · ulated · ence  *(init: /ex · ponential ·  Abe · planation · uator)*
- `query S`:  freaking ·  badass ·  abound ·  looming ·  somehow ·  rampant ·  supposedly ·  allegedly  *(init:  freaking ·  looming ·  purely ·  abound ·  petty)*
- `query S_z`:  Pune ·  Silicone ·  Ciudad ·  Ebony ·  dehydration ·  silicone ·  Rhino ·  Unicorn  *(init:  sui ·  pouvoir ·  socio · dbus ·  spinal)*
- `query R`: ++++++++ · structors ·  chick · ponent · OutOf ·  scatter · рг ·  non  *(init: ++++++++ · ponent · structors ·  optical · ajaran)*
- `query R_z`: ++++++++ · structors · ponent ·  non ·  chick ·  conc · OutOf ·  ann  *(init: ++++++++ · ****\n · ponent ·  optical ·  industrial)*

**Top keys:**

-  "Tru Society" and their clothing line "⟪Auf⟫stand".
- .g. blocksMap, datanodeMap,⟪ leases⟫, needed
-  of visitors in return for attracting your attention vaguely (⟪ok⟫, if
-  Vitamins⏎    The Group for those Using,⟪ Ab⟫using and
- .⏎⏎⏎    Lily flowers may be bowl, trumpet,⟪ recur⟫ved or
-  year’s Master of Man, hence the similar title⟪.sm⟫oke⏎⏎
- # is primeau, colton orr,⟪ ex⟫elby
-  the show with hazaar enthu introductions.⟪ Disco⟫ lights flashed

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  oblige snowflakes inside your home⟦.⟧  →   however less kept up with.⟪ Rec⟫ollect  (0.26, h11)
-  if you are pregnant or breast-feeding⟦,⟧  →   see how you get on with⟪ par⟫acet  (0.25, h11)
- -governmental agencies.⏎⏎And if they aren⟦'t⟧  →   the league will transform them into⟪ quasi⟫-government  (0.64, h11)
-  such volume through blockchain technology.⏎⏎To see⟦,⟧  →  wood.⏎⏎⏎2. What is⟪ Pre⟫search  (0.33, h11)
-  birthday. She still talks about the gym⟦ and⟧  →   of my personal favs),⟪ tr⟫ampoline  (0.31, h11)
- 've known each other for 11 years⟦.⟧  →   achieve great heights beyond imagination.⟪ Tr⟫u  (0.32, h11)

#### L14 kv5 c37 (head h10) — work 0.031, rate 0.388 | cos(k, init)=0.57, cos(q, init)=0.92, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`: Thr · ، · ++. · amu · “. · şi ·  adr · .Ap  *(init: qp · ि ·  xc ·  xn · mn)*
- `key S_z`: ]¦[ · amu · şi · asti · __. · ``, ·  >>= ·  Stam  *(init:  xn ·  xc ·  xu · ि · frm)*
- `key R`: 1 · 5 · 25 · 3 · 8 · 7 · 6 · 9  *(init: 1 · 3 · 2 · 4 · 5)*
- `key R_z`: 25 · 50 · 1 · 8 · 5 · 7 · 18 · 9  *(init: 1 · 3 · 4 · 2 · 5)*
- `query S`:  vs ·  Jr ·  ie ·  stagn ·  glor ·  Capt ·  lol ·  devs  *(init: \tv ·  vs ·  St · .v ·  inv)*
- `query S_z`:  Jan ·  Ft ·  zh ·  vol ·  vs ·  nov ·  Gov ·  ev  *(init:  Ft ·  Jan ·  Gov ·  vol ·  adj)*
- `query R`: ½ · .X · .x · ¼ · . · .xx · ., · ./  *(init: ½ · .x · ¼ · .X · .)*
- `query R_z`: ½ · .x · .X · ¼ · ., · . · .xx · ./  *(init: ½ · .x · . · ¼ · .X)*

**Top keys:**

- ceptions of unknown cause" is a better term.⟪ ⟫1.⏎
-  and it helps that they've known each other for⟪ ⟫11 years
- empniak and van ryn. Thats⟪ ⟫10 pieces
- .⏎⏎Females lay 100–300 eggs,⟪ ⟫4–
-  and insurance. However, labor times would decrease to⟪ ⟫20 %
- ian people, one person at a time, through⟪ ⟫1)
-  on common values, deep friendship and mutual respect.⏎⏎⏎⟪ ⟫ • United
-  Issue⏎⏎⏎Page 29 of 75⏎⏎2⟪ ⟫8 •

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of up to 114 mm (⟦4⟧  →   a wingspan of up to⟪ ⟫114  (0.99, h10)
-  will be the longest in Colombia at ⟦3⟧  →   regional hub for operations. On⟪ ⟫14  (0.34, h10)
-  ranges from 1.1 to ⟦1⟧  →   from 1.1 to⟪ ⟫1  (0.29, h10)
-  • Fix Version/s: 0.⟦14⟧  →   2. HADOOP⟪-⟫126  (0.77, h10)
- dard IMAP library.⏎⏎  ⟦1⟧  →   any other client too.⏎⏎ ⟪ ⟫1  (0.44, h10)
-  four nits to pick:⏎⏎  ⟦1⟧  →   nits to pick:⏎⏎ ⟪ ⟫1  (0.42, h10)

#### L14 kv5 c79 (head h10) — work 0.022, rate 0.449 | cos(k, init)=0.53, cos(q, init)=0.75, cos(k, q)=+0.34

**Lens reads (trained; init in parentheses):**

- `key S`:  🙂\n\n ·  Czech · ("""\n ·  {\n\n\n ·  :]\n ·  Kah · .\n\n\n\n\n\n\n\n\n\n ·  "";\n\n  *(init:  }},\n ·  {}\n\n · "]]\n · "]))\n · )")\n\n)*
- `key S_z`: ("""\n ·  "":\n ·  {\n\n\n ·  :]\n ·  "";\n\n · ========\n ·  Kah ·  [("  *(init: .*;\n\n ·  »\n\n ·  }},\n · ¦\n ·  }}\n\n)*
- `key R`:     · at · NESS · éré · ule ·  nutshell · `` · äng  *(init: This · The · Within · at · gree)*
- `key R_z`:     · at · getConfig · ule ·  ************************ ·  Merr · äng · éré  *(init: This · The · When · If · With)*
- `query S`:  crunchy ·  Downtown ·  glamorous ·  crappy ·  stainless ·  crowdfunding ·  Dubai ·  revital  *(init:  Coll · _cr · _coll ·  Cro · _crypto)*
- `query S_z`:  Freder ·  Marcel ·  Mehr ·  Deutsche ·  Croatia ·  Rodrig · NSString ·  Erot  *(init:  Mehr ·  Freder ·  zd ·  Rodr ·  zw)*
- `query R`: ...] ·  Term · ...]\n\n ·  sens · ...\n\n\n ·  ...)\n ·  [...] · "...  *(init:  graves ·  River ·  glob ·  inline ·  nurs)*
- `query R_z`:  sens ·  Term ·  valid ·  cont · -force ·  protocol ·  term ·  concat  *(init:  verse ·  concat ·  graves ·  nurs ·  selectable)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •
-  evolving into informed, innovative, and insightful decision-making⟪.⏎⏎⟫For those
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  to ever learn about it, it would be chaos⟪.⏎⟫      However
- August 3, 2013) - News⟪ -⏎⟫Switch Lights

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  than a couple of days at a time⟦.⏎⏎⟧  →   couple of days at a time⟪.⏎⏎⟫On  (0.69, h10)
-  at⏎⏎About Martell Brothers Studios⏎⟦Mart⟧  →   Project to Make Better Youtube Layout⟪⏎⏎⏎⟫Austin  (0.56, h10)
-  you need, at what frequency.⏎⏎share⟦¦⟧  →  14⏎⏎1 Answer 1⟪⏎⏎⟫You  (0.12, h10)
-  term.”⏎⏎He touted a career in the⟦ Res⟧  →  000 to take military training course⟪⏎⏎⟫With  (0.64, h10)
-  as manufacturing. This option was undesirable to⟦ Guill⟧  →  Guillermo Furniture Store Essay⟪⏎⏎⟫Gu  (0.36, h10)
-   • Melissa ♥ Dog Lover ♥ Martin⟦⏎⟧  →   by Diana Gabaldon Online⟪⏎⏎⏎⏎⟫Title  (0.16, h10)

#### L14 kv5 c58 (head h11) — work 0.019, rate 0.469 | cos(k, init)=0.51, cos(q, init)=0.63, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`: Ak ·  Ak ·  Joseph · Joseph · Joe ·  EB · _E ·  ak  *(init: Ba · .BigInteger ·  Av ·  Ba · _PY)*
- `key S_z`: Joseph ·  Joseph · Bean · Ak ·  Beck ·  EB ·  CAM ·  Ak  *(init: .BigInteger ·  Baum ·  Astro · YELLOW ·  FAA)*
- `key R`: ’s · ita · /K · ´s · ES · /L · &# · /J  *(init: beth · ovo · town ·  Erect · etes)*
- `key R_z`: /K · AMES ·  desde · JS · -K · ita · /J · ')->  *(init: beth · ')-> · ovo · aviours ·  Erect)*
- `query S`:  freaking ·  abound ·  rampant ·  squarely ·  eclectic ·  ironically ·  supposedly ·  burgeoning  *(init:  freaking ·  hopefully ·  supposedly ·  understandably ·  unfortunately)*
- `query S_z`:  Foster ·  settling ·  radiant ·  respectful ·  responsibly ·  refine ·  affili ·  secretive  *(init: connecting ·  interviewing ·  interviewed ·  giveaways ·  disrespectful)*
- `query R`: abe · 【 ·  Eli ·  Hughes ·  Chef · _align · nell ·  sak  *(init: abe · 【 · ———— ·  both · ather)*
- `query R_z`: abe ·  Eli ·  Chef ·  Hughes · nell ·  events · _align · 【  *(init: 【 · abe · ———— · imu ·  both)*

**Top keys:**

- ⏎⏎Last quarter I pointed out the biggest difference between⟪ EA⟫ and Activ
- 3—March 2007⏎⏎⏎Escherich⟪ia⟫ coli Cluster
-  got their wish.⏎⏎No one is going to mourn⟪ Donald⟫ Sterling's
-  thats great, otherwise it looks comical - and⟪ II⟫4 is
-  Luna Moth, Megan McCarty141.jpg⏎⟪Act⟫ias l
- .⏎⏎"Youtube just changed their layout again," said⟪ Carey⟫. "
-  continue the series on game writing on Wednesday, yet⟪ Chuck⟫ Wendig
-  why we fall for it⏎⏎Reading through Aldous⟪ H⟫uxley

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .6 billion in debt and investors thanked⟦ ⟧  →   the software giant very quickly.⏎⏎⟪Activ⟫ision  (0.38, h11)
-  and costs while significantly increasing the amount of⟦ production⟧  →  . This option was undesirable to⟪ Guill⟫ermo  (0.12, h11)
-  a fan-girl point of view, Kas⟦ie⟧  →  -girl point of view, Kas⟪ie⟫ West  (0.26, h11)
- .⏎⏎⏎One of the film’s flaws is⟦ actually⟧  →   often musical abilities), she caught⟪ Arch⟫amb  (0.19, h11)
-  Fixed⏎    • Affects Version/s⟦:⟧  →   image for project: 'H⟪adoop⟫ Common  (0.41, h11)
-  your server, I will recommend using P⟦EAR⟧  →  .⏎⏎You can use PHP_⟪Im⟫ap  (0.28, h11)

### L14 kv6

#### L14 kv6 c73 (head h12) — work 0.045, rate 0.366 | cos(k, init)=0.45, cos(q, init)=0.84, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`: ]\r\n\r\n · ')\r\n\r\n · '\r\n\r\n · ”。 · ')\n\n\n\n · ")\r\n\r\n · })\r\n\r\n · ()))\n\n  *(init: /\n\n\n · Description ·  illustration · (result · letion)*
- `key S_z`: 。 · "]: · $ · $. · *: · "}\n\n · \\[ · '\r\n\r\n  *(init: -demo · riterion · demo · letion · reaction)*
- `key R`: Â · EMU · â · oretical · ACP · –– · edral · ``  *(init: 1 · 19 · 28 · ally · 200)*
- `key R_z`: EMU · ACP · Â · –– · iii · ially · edral · *******  *(init: 19 · 28 · 11 · 200 · 12)*
- `query S`:  freaking ·  supposedly ·  squarely ·  openly ·  blatantly ·  Ironically ·  oddly ·  clums  *(init:  Emm ·  Đ ·  Cro ·  Ez ·  Doesn)*
- `query S_z`:  Didn · º ·  Osw · .Mock · .How ·  Doesn · ittest · imid  *(init:  Cros ·  Emm ·  Osw · Dep ·  Clim)*
- `query R`: nt · tor · emia · amp · ogram · orta · oll · 1  *(init: amp · 1 · 2 · an · 3)*
- `query R_z`: nt · tor · ogram · 220 · emia · Spoiler · orta · rogen  *(init: amp · nt · 1 · an · 2)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- acock, Esq. on April 29,⟪ ⟫2014
-  Individual Perception," in The Business Professor, updated September⟪ ⟫29,
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- LAN IP Address" –  Matt Jun⟦ ⟧  →   Address" –  Matt Jun⟪ ⟫4  (0.77, h12)
- . –  chrisaycock Jan⟦ ⟧  →    chrisaycock Jan⟪ ⟫15  (0.90, h12)
-  part of a single genus comprising only about⟦ ⟧  →   a single genus comprising only about⟪ ⟫100  (0.92, h12)
-  Peacock, Esq. on April⟦ ⟧  →  , Esq. on April⟪ ⟫29  (0.86, h12)
- iana⏎    2019-04⟦-⟧  →      2019-04⟪-⟫16  (0.83, h12)
- ash let loose a belch (at⟦ ⟧  →   loose a belch (at⟪ ⟫3  (0.67, h12)

#### L14 kv6 c120 (head h13) — work 0.032, rate 0.447 | cos(k, init)=0.54, cos(q, init)=0.75, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`: (character ·  Structure ·  publication ·  outcome ·  participant ·  listener ·  transaction ·  Outcome  *(init: \tmessage ·  message · measurement · (character ·  measurement)*
- `key S_z`: .Region · .solution · _TEAM · [item · gorithm · .Track ·  Expense · .Article  *(init: (topic · measurement · (course · message · ,time)*
- `key R`: less · -specific · -level · swith · -related · able · lessness · -only  *(init: .googleapis · osate · matic · sto · less)*
- `key R_z`: less · -wise · -level · swith · -specific · lessness · -of · -related  *(init: .googleapis · osate · -oriented · -based · matic)*
- `query S`:  freaking ·  hopefully ·  somehow ·  abound ·  supposedly ·  basically ·  purely ·  amidst  *(init:  freaking ·  looming ·  basically ·  unfortunately ·  purely)*
- `query S_z`: そして ·  conseguir ·  at · .multiply ·  akan ·  through ·  incom ·  Added  *(init:  civilian ·  semua ·  homemade ·  freaking ·  sebuah)*
- `query R`:  the ·  another ·  an ·  regional ·  discrete ·  a ·  both · lying  *(init:  technological ·  physical ·  discrete ·  regional ·  multim)*
- `query R_z`:  the ·  another ·  an ·  a ·  regional · lying ·  discrete ·  these  *(init:  technological ·  physical ·  discrete ·  regional ·  multim)*

**Top keys:**

-  difference between these two concepts. In this analogy,⟪ activity⟫ is what
-  two into the smoldering cauldron of⟪ leaf⟫ mediocr
- esis of the etymology of śamatha and⟪ shine⟫y:⏎⏎
-  this feature may be one of the best uses of⟪ game⟫ mechanics online
-  right to free speech at work (unless it's⟪ Section⟫ 7
-  one trained to confront crime and lawless behavior?⟪ Definition⟫ of police
-  amantadine, anti-viral drugs⏎⟪Plate⟫lets deficient
-  Problem of Crimes Against Tourists⏎⏎This guide addresses⟪ tourist⟫ crime,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  probably best to see how you get on⟦ with⟧  →   you take a further dose of⟪ pain⟫killer  (0.27, h13)
-  "If you don't look at things⟦ from⟧  →   saying "You must be from⟪ God⟫ because  (0.56, h13)
-  my pc. (I actually haven't⟦ used⟧  →  , you can use something like⟪ goto⟫ my  (0.76, h13)
-  by some really bad luck, you did⟦ get⟧  →   that the risk of someone getting⟪ food⟫ poisoning  (0.48, h13)
- –without an authoritative, trained presence to⟦ confront⟧  →   one trained to confront crime and⟪ law⟫less  (0.52, h13)
-  is not enough.⏎⏎⏎Is e-learning caught⟦ in⟧  →   concepts. In this analogy,⟪ activity⟫ is  (0.23, h13)

#### L14 kv6 c41 (head h13) — work 0.022, rate 0.441 | cos(k, init)=0.65, cos(q, init)=0.78, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`:  registration ·  mission ·  journey · target ·  Target ·  launched ·  Role ·  Stock  *(init:  Field ·  field · Field ·  Keller · Market)*
- `key S_z`:  License · [state · .course · .search · target · search ·  Score ·  registration  *(init:  Markets · armacy · Market ·  Engines · TEAM)*
- `key R`: (ed · /display · fully · lessly · /use · uate · /remove · [d  *(init: uate · /display ·  them · /remove · ivate)*
- `key R_z`: (ed · /display · /use · uate · /remove · [d · fully · iert  *(init: uate · /display · /remove · ulate · /print)*
- `query S`:  basically ·  officially ·  folks ·  understandably ·  allegedly ·  wholly ·  mainly ·  supposedly  *(init: People ·  people ·  guys ·  People ·  YOU)*
- `query S_z`: idea ·  Company · .bean · People · ACHINE ·  OSI · .video ·  company  *(init: idea · People ·  estoy · Were ·  você)*
- `query R`:  suck ·  audition ·  put ·  actually ·  portrayed ·  sniff ·  deline ·  implant  *(init:  put ·  reap ·  audition ·  re ·  actually)*
- `query R_z`:  suck ·  actually ·  put ·  portrayed ·  deline ·  audition ·  inhab ·  read  *(init:  put ·  actually ·  reap ·  harvest ·  read)*

**Top keys:**

-  little leprachaunish, Kuldip⟪ launched⟫ into J
-  story and got to talk to John, who enthusiastically⟪ launched⟫ into a
-  there, so there is no problem even if I⟪ head⟫butt her
-  problem with other apps like this is the developers will⟪ model⟫ the look
-  the information provided here will no doubt benefit those readers⟪ dealing⟫ with the
-  a somewhat more active LinkedIn user and have in turn⟪ racked⟫ up quite
-  down time to search for certain stores where you can⟪ track⟫ down the
-  sustainable life. Many people who want to go tiny⟪ dream⟫ of living

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  any popular books you refuse to read?⏎⟦I⟧  →   Are there any popular books you⟪ refuse⟫ to  (0.30, h13)
- File() and closeFile() still needs⟦ to⟧  →  Block() does not need to⟪ hold⟫ the  (0.72, h13)
-  it significantly simpler for you to consider what⟦ to⟧  →   yet you just would need to⟪ purchase⟫ to  (0.10, h13)
- 500). Nowhere does the National Safety⟦ Council⟧  →   from salmonella.” The FDA⟪ states⟫ that  (0.49, h13)
-  New Jersey or New York, the mo⟦ths⟧  →   one generation per year. These⟪ reach⟫ adulthood  (0.40, h13)
- belly of LinkedIn. The easiest way⟦ to⟧  →   that may people are trying to⟪ game⟫ the  (0.65, h13)

#### L14 kv6 c72 (head h13) — work 0.021, rate 0.416 | cos(k, init)=0.52, cos(q, init)=0.81, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`: \tmessage ·  connection ·  Structure ·  Record ·  Connection · (file · Structure · record  *(init:  agent ·  Agent ·  animation ·  vehicle · Agent)*
- `key S_z`: .file · cycle · ,label · Line · \tmessage · _record · domain · record  *(init:  agent · Agent · (agent ·  Agent ·  Member)*
- `key R`: 's · (s · ’s · `s · less · mate · mates · sto  *(init: 's · ’s · (s · (es ·  population)*
- `key R_z`: (s · 's · less · `s · mate · ’s · sto · mates  *(init: 's · ’s · (s · /service ·  population)*
- `query S`:  freaking ·  scary ·  grocery ·  questionable ·  crappy ·  entire ·  looming ·  murky  *(init:  freaking ·  scary ·  crappy ·  HUGE ·  goofy)*
- `query S_z`: ,the · (the · \tthe · /the · icago · (The · -The · legal  *(init: (the · \tthe ·  toxic ·  youngest ·  mating)*
- `query R`:  kingdom ·  system ·  body ·  universe ·  organism ·  sistem ·  framework ·  slightest  *(init:  organism ·  universe ·  system ·  site ·  regime)*
- `query R_z`:  kingdom ·  system ·  body ·  universe ·  organism ·  framework ·  sistem ·  corpus  *(init:  organism ·  universe ·  system ·  site ·  regime)*

**Top keys:**

-  dashboard and search engine with one modeled on a television⟪ guide⟫ timeline.
-  government entity, but the NFL isn't, the⟪ team⟫ isn't
-  looked like smoke from around the room flowed toward the⟪ column⟫ to be
- 8, American President Truman extended recognition to the new⟪ state⟫, the
-  These problems, which are beyond the scope of this⟪ guide⟫, include
-  PFGE were more epidemiologically meaningful than the original⟪ cluster⟫ remains unclear
-  Isoflavones and Vitamins⏎    The⟪ Group⟫ for those
-  the long stamens characteristic of a lily⟪ flower⟫. Instead

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- anium. However, the inner surface of⟦ the⟧  →  anium. However, the inner⟪ surface⟫ of  (0.10, h13)
-  that if I was wiring my⟦ tiny⟧  →   initially assumed my tiny⟪ house⟫ would  (0.19, h13)
-  Harry S. Truman extended recognition to the⟦ new⟧  →   Truman extended recognition to the new⟪ state⟫,  (0.86, h13)
-  its invisible interior, the presence of a⟦ black⟧  →  ⏎⏎Black Hole⏎⏎A black⟪ hole⟫ is  (0.43, h13)
- -mindedness and overprotectiveness. Around⟦ the⟧  →   of the choir and the residential⟪ home⟫ to  (0.26, h13)
-  for a stadium nor favorable tax treatment for⟦ the⟧  →   the NFL isn't, the⟪ team⟫ isn  (0.42, h13)

### L14 kv7

#### L14 kv7 c34 (head h15) — work 0.084, rate 0.399 | cos(k, init)=0.57, cos(q, init)=0.95, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  😉\n\n · ~\n\n · .")\r\n · .*\n\n · —\n\n · ._\n\n · \u200b\n\n ·  ;)\n\n  *(init: ?>\n\n · ."""\n\n · ."\r\n · ."""\n · **\n\n)*
- `key S_z`: .")\r\n · —\n\n · .*\n\n · .")]\n ·  >\n\n · ._\n\n · .*;\n\n · .*\n  *(init:  ?>\n\n · •\n\n · ++)\n · ♪\n\n · >";\n\n)*
- `key R`: \xa0 · \xa0\n · Â · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \u200b\n\n ·     · `` · \xa0\xa0  *(init:     · The · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · What · \xa0\xa0\xa0\xa0\xa0\xa0\xa0)*
- `key R_z`: Originally ·     · Â · drop · The · \u200b\n\n · \xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0  *(init:     · What · The · If · How)*
- `query S`:  stuff ·  abound ·  nowadays ·  somehow ·  itself ·  priceless ·  hopefully ·  merely  *(init:  stuff ·  priceless ·  nasty ·  itself ·  somehow)*
- `query S_z`: 造 ·  mover · _mem ·  Mouth · 户 · _print ·  serves · .copy  *(init:  mover · 造 ·  cares ·  movers ·  sund)*
- `query R`: \n · \n\n · \r\n · \n\n\n · \n\n\n\n · "\n · \n    \n · '\n  *(init: \n · \n\n · \r\n · \n\n\n · \n\n\n\n)*
- `query R_z`: \n · \n\n · \r\n · \n\n\n · \n\n\n\n · "\n · '\n · \n    \n  *(init: \n · \n\n · \n\n\n\n · \r\n · \n\n\n)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •
- 's do it!' and then it happened". ⟪⏎⏎⟫Two guys
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
-  Free Speech, and Other Things People Don't Get⟪⏎⏎⟫By William
- ⏎⏎Powerd by University at Albany, SUNY⟪⏎⟫Site Menu

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  15 '13 at 12:⟦42⟧  →   the 2-minute tour ×⟪⏎⏎⟫In  (0.29, h15)
-  of Living in a Solar-Powered Tiny⟦ House⟧  →  't let this article discourage you⟪!⏎⏎⟫So  (0.34, h15)
- 8” when fully extended.⏎⏎IKEA⟦ fun⟧  →  Simple Adjustable Standing Desk⟪⏎⏎⟫The  (0.24, h15)
-  be that person they look up to".⟦ ⟧  →   and then it happened". ⟪⏎⏎⟫Two  (0.66, h15)
-  sport or strenuous activity in addition to⟦ work⟧  →   Nutrients⏎⏎Calculate Your BMI⟪⏎⏎⟫DI  (0.12, h15)
- Seishun Sonomono (Less⟦ Vocal⟧  →   Here We Go! Rock Lee⟪⏎⟫   (0.14, h15)

#### L14 kv7 c120 (head h14) — work 0.033, rate 0.428 | cos(k, init)=0.54, cos(q, init)=0.81, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`: Phoenix · .Virtual · Poly · Football ·  Polymer ·  Plastic · Analy · Facebook  *(init:  elf · Florida ·  Oracle ·  Elves ·  blackjack)*
- `key S_z`: .Virtual · Poly · POL · _FIRE · Atomic · Phoenix · CUSTOM · ACCOUNT  *(init:  firefox ·  ELF ·  blackjack ·  Elves ·  flatten)*
- `key R`:  ® · ’s · ´s · -L · /L · /M · /N · /G  *(init:  mismo · pedia · rames · /OR ·  mur)*
- `key R_z`:  ® · -L · ´s · -Al · /L · /N · /M · /G  *(init:  mur · _ENCODING · _OK ·  mismo · _RO)*
- `query S`:  freaking ·  wholly ·  downright ·  mainly ·  questionable ·  totally ·  hopefully ·  basically  *(init:  freaking ·  questionable ·  supposedly ·  hopefully ·  allegedly)*
- `query S_z`:  qualifying · -alone ·  bonded ·  of ·  builtin ·  original ·  promo ·  Totally  *(init:  hairstyle ·  nominate ·  misconception ·  controversy · pause)*
- `query R`: raft · opyright · (Config · %" · _align · mont ·  these · ét  *(init: 中国 · ———— · puts · .facebook ·  the)*
- `query R_z`: (Config · raft ·  these ·  Python · opyright ·  Lawrence · (torch · _align  *(init: puts · 中国 · imu ·  Python · gis)*

**Top keys:**

-  song that IS tied to the series and is about⟪ Rock⟫ Lee (
-  get very bad for the software giant very quickly.⏎⏎⟪Activ⟫ision,
- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
- .)⏎⏎This is mostly a smartass way of saying⟪ Kid⟫ Taylor got
-  launch of their Indiegogo project for "⟪Mart⟫ell TV
-  earn cryptocurrencies, firewood.⏎⏎⏎2. What is⟪ Pre⟫search?⏎⏎
-  Luna Moth, Megan McCarty141.jpg⏎⟪Act⟫ias l
-  the replicas. The media itself is in bed with⟪ Leaf⟫ organization,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Bobby Kotick ponied up huge money⟦ to⟧  →   the software giant very quickly.⏎⏎⟪Activ⟫ision  (0.13, h14)
-  and costs while significantly increasing the amount of⟦ production⟧  →   being acquired by a larger company⟪.G⟫u  (0.20, h14)
-  introduce changes to global searches online.⏎⏎The⟦ creation⟧  →  wood.⏎⏎⏎2. What is⟪ Pre⟫search  (0.42, h14)
-  he was, was a display of not⟦ knowing⟧  →   he was giving the boots to⟪ Leaf⟫ brass  (0.19, h14)
-  for 11 years. There's no⟦ telling⟧  →   the past two weeks alone,⟪ Tr⟫u  (0.17, h14)
-  no doubt that may people are trying to⟦ game⟧  →   way to appreciate the value of⟪ End⟫orse  (0.39, h14)

#### L14 kv7 c90 (head h15) — work 0.029, rate 0.433 | cos(k, init)=0.37, cos(q, init)=0.90, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  role ·  today ·  Role ·  task ·  tasks ·  setup ·  topic · -job  *(init: Robin ·  Robin · RON · 88 · 438)*
- `key S_z`: anness · -setup · .task · _score · -topic · -job · _title · -role  *(init: Robin ·  Robin · RON · mony · ponsive)*
- `key R`: .\n\n · .\n · angled · ″ · © · &# · thon · ¿  *(init: ness · NESS · ly · itous · elmet)*
- `key R_z`: .\n\n · .\n · esy · ми · ¿ · esty · angled · Untitled  *(init: itous ·  because ·  due · ness · NESS)*
- `query S`: /) · ...) ·  :) · …) ·  (?) ·  ;) · +) · ,,,  *(init: …) · /) · ...) ·  …. ·  :))*
- `query S_z`: ¦. · ...) · /) · >). · 】, · -) · __) · __).  *(init: ¦. · ...) · 】, · ,. · __))*
- `query R`: \xa0\n · \u200b\n\n · \xa0 · \xa0\xa0 · \xa0\xa0\xa0 · \ufeff\n\n · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0\xa0\xa0  *(init: \xa0\n · \xa0\xa0 · \xa0 · \xa0\xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0)*
- `query R_z`: \xa0\n · \u200b\n\n · \ufeff\n\n · -\n\n ·  :)\n\n · -\n · \xa0\xa0\xa0 · \xa0\xa0  *(init: \xa0\n · \xa0\xa0 · \u200b\n\n · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0\xa0)*

**Top keys:**

- . But, it doesn’t have to be this⟪ way⟫! With
-  that’s all you need⏎To make it all⟪ right⟫.⏎⏎Sh
-  and yet another wake up call to do something about⟪ it⟫.⏎⏎We
- 't recognize what He's doing in the here and⟪ now⟫." Essentially
- ing himself for greatness and he isn't stopping anytime⟪ soon⟫. "
-  process will likely take decades – but it must begin⟪ immediately⟫.⏎Infrastructure
-  features and cultural needs that set them apart from each⟪ other⟫ and from
-  winter means not letting mismatched socks get in the⟪ way⟫.⏎⏎W

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  "Canadian soil" once and for all⟦?⟧  →  Canadian soil" once and for⟪ all⟫?  (0.58, h15)
-  He's doing in the here and now⟦."⟧  →  's doing in the here and⟪ now⟫."  (0.60, h15)
-  largest collection of heat mortality figures to date⟦.⟧  →   up call to do something about⟪ it⟫.⏎⏎  (0.46, h15)
-  left field (when Ramirez leaves next year⟦)⟧  →  ung Hu would be better right⟪ now⟫.⏎⏎  (0.41, h15)
-  its the default behavior for IMAP account⟦)⟧  →   default behavior for IMAP account⟪)⟫ Once  (0.75, h15)
-  contains proper references for that claim against Gandhi⟦.⟧  →   standards. And past is irrelevant⟪ anyway⟫ to  (0.31, h15)

#### L14 kv7 c25 (head h14) — work 0.026, rate 0.508 | cos(k, init)=0.34, cos(q, init)=0.63, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  O · -U ·  Ung ·  U · :E ·  Hod ·  V ·  Bij  *(init:  H · H ·  G · >G · >H)*
- `key S_z`: UPI ·  FU · FU · [U ·  Ung · _BGR ·  Bij ·  IList  *(init: >G ·  G ·  H · G · :H)*
- `key R`: igg · oley · ippo · ODB · éré ·  whole · ixel · /Sub  *(init: IVE · itter · ive · OME · -wave)*
- `key R_z`: /Sub · oley · ODB · igg · ippo · ilia · GI · éré  *(init: -wave · IVE · .O ·  wave · itter)*
- `query S`:  abound ·  supposedly ·  somehow ·  petty ·  freaking ·  rampant ·  purely ·  blatant  *(init:  petty ·  freaking ·  aka ·  amongst ·  Mama)*
- `query S_z`:  Chung ·  Leakage ·  Tran ·  Burlington ·  cervical ·  Shall ·  fringe ·  NodeList  *(init:  Papa ·  ozone ·  Ashton ·  vero ·  VIA)*
- `query R`: ajaran ·  Indeed ·  gossip · ijo · "-- · ực · orderBy · DoubleClick  *(init: "crypto · phet · -----\n ·  slightest · ayah)*
- `query R_z`: "-- ·  gossip · ajaran · ijo ·  Indeed · ific ·  intra · IntArray  *(init: "crypto · phet ·  slightest · -----\n ·  diz)*

**Top keys:**

-  not going to get any better anytime soon.⏎⏎V⟪esa⟫ is a
-  Hypothyroidism⏎Drug intoxications⏎F⟪olic⟫ acid/B
-  LinkedIn.⏎⏎The best way to appreciate the value of⟪ End⟫orsements
- ival and Chest Lift surgery. In most females,⟪ G⟫ynecom
- !"⏎I call after her before returning my attention to⟪ H⟫aze.⏎⏎
-  It can have can have long term consequences.⏎⏎An⟪oxic⟫ brain injury
- estrogen. Your body then kick starts production of⟪ F⟫SH (
- I change my clothes, and I head towards F⟪ure⟫ai Park

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ella” by a long shot.⏎⏎2⟦.⟧  →   Lee⏎  2.⟪ O⟫ton  (0.36, h14)
-  delivery has left the bowler's hand⟦.⟧  →   leprachaunish,⟪ K⟫uld  (0.45, h14)
-  released at the start of the menstrual cycle⟦;⟧  →  imulating hormone) followed by⟪ LH⟫ (  (0.19, h14)
-  term consequences.⏎⏎Anoxic brain injury⏎⏎⟦An⟧  →   have long term consequences.⏎⏎An⟪oxic⟫ brain  (0.70, h14)
-  14:7 reads: " ...⟦ and⟧  →   upcoming burial; in response,⟪ His⟫ disciple  (0.32, h14)
-  beginner exercises for in research to get massive⟦ with⟧  →   surgery. In most females,⟪ G⟫yn  (0.14, h14)

