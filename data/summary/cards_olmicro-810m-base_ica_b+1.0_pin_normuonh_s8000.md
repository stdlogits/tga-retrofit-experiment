# Stage 4 Unit Cards: allenai/olmicro-810m-base — `ica_b+1.0_pin_normuonh_s8000`

Frozen pre-norm SiLU DGA (NoPE), 64 held-out DCLM docs. Each featured unit shows its S-lens & R-lens weight reads (trained vs. ICA init, with cosines in the residual metric), its top key firings `⟪ ⟫`, and its top attention events `⟦query⟧ → ⟪key⟫`.

## Per-layer population summary (student forward pass)

| layer | firing rate (z > b) | key PR | work PR |
|---|---:|---:|---:|
| L4 | 0.146 | 33.0 | 22.9 |
| L9 | 0.145 | 34.3 | 19.4 |
| L14 | 0.153 | 32.7 | 23.2 |

## Featured units (top by work share per KV head)

### L4 kv0

#### L4 kv0 c44 (head h1) — work 0.018, rate 0.147 | cos(k, init)=0.46, cos(q, init)=0.86, cos(k, q)=-0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  nutshell ·  mindset ·  mentality ·  channels ·  nowadays ·  wrinkles · ocrisy ·  ambiguous  *(init:  preserving ·  humility ·  pushing ·  clears ·  Removing)*
- `key S_z`: mland ·  nutshell · etchup · -angle · igans ·  wrinkles · uding · minated  *(init:  preserving ·  clears ·  removed ·  Removing ·  humility)*
- `key R`:  Being ·  Young ·  "( · :. · ": · OTO ·  being ·  "\n\n  *(init: \xa0 · \xa0\n · \xa0\xa0 ·  That · izu)*
- `key R_z`:  being ·  Being · :. ·  "( ·  Young ·  "\n\n · Being · being  *(init:  That ·  From ·  Phys ·  Guitar ·  This)*
- `query S`:  defensively ·  openly ·  upfront ·  consistently ·  ultimately · 移到 ·  primarily ·  inherently  *(init:  defensively · estination ·  quotas ·  notoriously ·  hierarchy)*
- `query S_z`: 移到 ·  defensively · [parent ·  openly ·  awaiting ·  indirectly · (resource ·  upfront  *(init: estination · _dest ·  defensively · _quality · 移到)*
- `query R`:  nowhere ·  sinks ·  their ·  comfort ·  pools ·  overs ·  multiple · tem  *(init:  nowhere ·  reass ·  sinks ·  sheds ·  retreat)*
- `query R_z`:  sinks ·  nowhere ·  pools ·  overs ·  comfort ·  reass ·  sheds ·  multiple  *(init:  reass ·  sheds ·  nowhere ·  sinks ·  escaping)*

**Top keys:**

- true to his Jain philosophy of inwardly directed violence⟪).⏎⏎⟫Unfortunately,
-  the look on Pandora, which is a music app⟪.⟫ Martell
-  - the producers constantly cut to her on the sidelines⟪.⟫ More gro
-  around and waiting, not being active in any way⟪.⟫ While telling
-  or restaurant owner that the risk of illness is small⟪,⟫ can be
-  fall, I'm feeling good about a gun analogy⟪.⟫ ⏎⏎
-  “it expects what never was and never will be⟪.⏎⏎⟫From here
-  you are pregnant (especially if birth control was applied⟪).⟫ Another common

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  from the outside, but setup a VPN⟦ and⟧  →   if you were on the network⟪.⏎⏎⟫A  (0.21, h1)
- ⏎⏎Never go through cash for pointless supplies⟦ that⟧  →   just to take care of business⟪.⟫ Going  (0.27, h1)
-  menu has defnitely gotten more sophisticated⟦ for⟧  →  , playing a more centralized role⟪.⟫ "  (0.41, h1)
-  reason the egg was removed from many cocktails⟦ was⟧  →   simply to make a better cocktail⟪.⏎⏎⟫C  (0.16, h1)
- S LET. He continually stated other commands⟦ that⟧  →  , "LET serves a purpose⟪",⟫ we  (0.24, h1)
-  I initially assumed my tiny house⟦ would⟧  →   your energy to use regular appliances⟪⏎⏎⟫Like  (0.13, h1)

#### L4 kv0 c38 (head h1) — work 0.017, rate 0.140 | cos(k, init)=0.40, cos(q, init)=0.58, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`: oriasis · ryptography ·  Settlement ·  woodworking ·  Catholics ·  Penguin ·  ValidationError · SendMessage  *(init:  Perf · graphql · GF ·  Giov ·  GF)*
- `key S_z`: oriasis · .ads ·  HPV ·  Appalachian ·  Settlement ·  Scaffold · ryptography · ONGODB  *(init:  Perf ·  Giov · graphql · Gratis ·  philanth)*
- `key R`: -like ·  instead ·  ridden · ist ·  and · heimer · -based · ,  *(init: ensity ·  again · ê ·  still · YP)*
- `key R_z`: -like ·  ridden · -cl ·  instead · , · -based · ist ·  and  *(init:  contractor · Really · -ish ·  again · ensity)*
- `query S`:  protects ·  protect ·  onstage ·  towering ·  protecting ·  spinal ·  postpon ·  unborn  *(init:  forests ·  technology ·  network ·  genome ·  countryside)*
- `query S_z`: .ravel ·  Ceiling ·  onstage ·  Postal ·  portable ·  spinal ·  unborn ·  protects  *(init:  genome ·  forests ·  diet ·  network ·  farm)*
- `query R`:  while · sonian · phinx ·  against ·  Against · -using · -covered ·  AGAIN  *(init: estre · almost ·  (- · ry ·  overlay)*
- `query R_z`: .While ·  while · -using · -enabled · -controlled ·  helps ·  MART · -covered  *(init:  strip · -making ·  overlay ·  worker · almost)*

**Top keys:**

- ainment⏎Buddhahood · Bodhis⟪att⟫va⏎
- , retail, travel, and CPG industries.⏎⏎⟪LinkedIn⟫'s End
-  only 2-3 years;⏎⏎Gynecom⟪ast⟫ia is
-  pleased to announce the launch of their Indieg⟪ogo⟫ project for
-  a center for emotional and personality traits.⏎⏎The cere⟪bell⟫um controls
- : Insecta⏎Order: Lepid⟪opt⟫era⏎
-  and is constant rather than throbbing. Also,⟪ migraine⟫ attacks usually
-  define and explain each disorder.)⏎⏎The term "sch⟪izophren⟫ia"

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a lime-green, Nearctic Saturniid⟦ moth⟧  →  -green, Nearctic Saturniid⟪ moth⟫ in  (0.57, h1)
-  is just use the search engine of Pre⟦search⟧  →   use the search engine of Pre⟪search⟫.⏎⏎  (0.97, h1)
-  2018, when he ordered tariffs⟦ on⟧  →  23 announced plans for retaliatory⟪ tariffs⟫ on  (0.37, h1)
-  chart can often mean in the event the⟦ Uran⟧  →   values the greater disruptive the Uran⟪us⟫ transit  (0.12, h1)
-  tiny dream of living in a solar-powered⟦ tiny⟧  →  Part of the appeal of tiny⟪ houses⟫ is  (0.28, h1)
-  recorded on tape.⏎⏎The only way that⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.57, h1)

#### L4 kv0 c104 (head h1) — work 0.014, rate 0.151 | cos(k, init)=0.22, cos(q, init)=0.54, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  disparate ·  glance ·  almost ·  understandably ·  weeks ·  wanting · Yet ·  arguably  *(init: ...">\n · EFF · >} · ==========\n ·  Tables)*
- `key S_z`: \xading ·  fulfill ·  almost · ees ·  freshly · almost ·  months ·  disparate  *(init: extend ·  Jetzt · EFF ·  Equal · >>\n)*
- `key R`:  —\n\n · bio · UTO · wiki · "... · ULT · ookie · "s  *(init: \n · : · </ · \n\n · \r\n)*
- `key R_z`: Gary · Toronto · ....\n\n · wiki ·  SR · ...\n ·  ink · bio  *(init: : ·  Nano · \n · \n\n ·  Dock)*
- `query S`:  statues ·  statue ·  cen ·  viele ·  brutally ·  blunt ·  almost · keit  *(init:  beautiful ·  helpless ·  emotions ·  world ·  colourful)*
- `query S_z`:  statues · keit ·  viele · iscrim ·  statue · .contact ·  cen · voke  *(init:  healed ·  helpless ·  fulfill ·  afar ·  orgasm)*
- `query R`: alk ·  mbox ·  traditionally ·  hands ·  Colt · attended · -original · attendance  *(init:  (“ · ’s · -less · imeter ·  SEE)*
- `query R_z`: alk ·  Colt ·  attained ·  mbox ·  traditionally ·  CHECK · 、 · _direct  *(init: -less ·  SEE · imeter ·  (“ · (guid)*

**Top keys:**

-  Huxley on propaganda and why we fall for⟪ it⟫⏎⏎Reading
- 8⏎⏎Why Indian Idol 4 is such a⟪ compelling⟫ show⏎⏎
-  – Go! Go! Here We Go! Rock⟪ Lee⟫/Oton
-  stress, posture, and exercise may help to prevent⟪ headaches⟫.⏎It
- ⏎Site Menu ▼⏎⏎Crimes Against Tour⟪ists⟫⏎⏎Guide
- Is there a website to advise you when best to⟪ take⟫ si and
-  like to know is..........can i connect to⟪ another⟫ Server through
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  justice. This is what the police represent⟦.⏎⏎⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.38, h0)
-  tax or succession planning or an estate freeze⟦.⏎⏎⟧  →   owners need to know about valuation⟪⏎⏎⟫Read  (0.40, h0)
-  for black holes of stellar mass or greater⟦.⏎⟧  →   2011⏎⏎Black Hole⟪⏎⏎⟫A  (0.41, h0)
-  schedule and score board that showcase local high⟦ school⟧  →   score board that showcase local high⟪ school⟫ teams  (0.88, h1)
-  alarming new research published in Nature Climate Change⟦.⟧  →  -Related Deaths to Climate Change⟪⏎⏎⟫The  (0.42, h1)
-  people, every weight is gyno⟦ nipples⟧  →  Gyno⟪ nipples⟫ fat  (0.57, h1)

#### L4 kv0 c92 (head h1) — work 0.014, rate 0.165 | cos(k, init)=0.23, cos(q, init)=0.49, cos(k, q)=+0.81

**Lens reads (trained; init in parentheses):**

- `key S`:  violent ·  dangerous ·  brutality ·  thugs ·  violence ·  terrorism ·  criminals ·  terrorists  *(init:  murder ·  murders ·  killed ·  killing ·  murdered)*
- `key S_z`:  violent ·  brutality ·  Theft ·  Violence ·  violence ·  terrorism · rupt ·  brawl  *(init:  murder ·  murdered ·  murders ·  killed ·  homicides)*
- `key R`:  deadly ·  Rated · burg ·  retaliation ·  dangerous ·  lethal ·  punishable ·  victims  *(init:  cuts ·  deaths · death ·  kills · cut)*
- `key R_z`:  deadly ·  victims ·  dangerous ·  retaliation ·  escalate ·  lethal ·  victim ·  innocent  *(init:  kills ·  killed ·  killing ·  deaths ·  cuts)*
- `query S`:  violent ·  dangerous ·  violence ·  brutality ·  lethal ·  danger ·  terrorism ·  criminals  *(init:  killed ·  homicide ·  kill ·  murdering ·  deaths)*
- `query S_z`:  violent ·  violence ·  dangerous ·  lethal ·  brutality ·  terrorism ·  brawl ·  Violence  *(init:  homicide ·  killed ·  murder ·  death · -death)*
- `query R`:  retaliation ·  deadly ·  lethal ·  damaging · jaw ·  escalate ·  dangerous ·  threatening  *(init:  mutil ·  inflicted ·  obl ·  lethal ·  inflict)*
- `query R_z`:  deadly ·  retaliation ·  lethal ·  escalate ·  dangerous ·  assaulting ·  endanger ·  threatening  *(init:  inflicted ·  mutil ·  obl ·  crem ·  lethal)*

**Top keys:**

-  You call the police.⏎⏎You hear a series of⟪ gun⟫shots.
-  and tourism; major economic crimes (e.g.,⟪ robbery⟫, burglary
- . Brain injury can occur when the head has been⟪ struck⟫ usually by
-  is changing, becoming increasingly invisible, menacing and the⟪ attack⟫ surface broad
-  from getting the axe from the league for a racist⟪ rant⟫ that was
- .⏎⏎The Gandhi I knew would have said that sexually⟪ assaulted⟫ females should
-  impact each element of the business has. Sports,⟪ shooters⟫, racing
-  eggs are a common risk, however, death from⟪ choking⟫ on food

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ; major economic crimes (e.g.,⟦ robbery⟧  →   economic crimes (e.g.,⟪ robbery⟫,  (0.79, h1)
-  element of the business has. Sports,⟦ shooters⟧  →  . Given that both have military⟪ shooters⟫ coming  (0.57, h1)
-  hell. I mean he did do something⟦ stupid⟧  →   I mean he did do something⟪ stupid⟫.  (0.87, h1)
-  occurs when the brain is bruised by⟦ striking⟧  →   occur when the head has been⟪ struck⟫ usually  (0.21, h1)
-  the nature of the threat from cyber-c⟦rim⟧  →   of the threat from cyber-c⟪rim⟫inals  (0.45, h1)
-  a common risk, however, death from⟦ choking⟧  →   risk, however, death from⟪ choking⟫ on  (0.82, h1)

### L4 kv1

#### L4 kv1 c127 (head h3) — work 0.042, rate 0.016 | cos(k, init)=0.02, cos(q, init)=0.01, cos(k, q)=+0.45

**Lens reads (trained; init in parentheses):**

- `key S`:  Rare · \tint ·  daily · _friend · _instr ·  Irvine ·  decir ·  Mortgage  *(init:  parl ·  trad · ِ ·  STORY · hook)*
- `key S_z`: ult ·  decir · inue · icated · aily ·  referencia · \tint ·  Rare  *(init:  parl ·  trad · _PTR · \\_ · hook)*
- `key R`: , · \n ·  to · o ·  top · \n\n ·  for · -cr  *(init:  Extension · )=" · TECTED · ën · ena)*
- `key R_z`:  to · , ·  top ·  for · \n ·  at · o · -cr  *(init:  Extension · )=" · )=( · uct ·  Jar)*
- `query S`:  illustrations ·  Europe ·  indicates ·  internally ·  genomic ·  indicated ·  components ·  eliminates  *(init: Children ·  Children ·  children ·  licensors · HL)*
- `query S_z`:  illustrations ·  eliminates ·  internally · calar · ating ·  Europe ·  genomic ·  indicates  *(init:  licensors · 请选择 · .links · otland ·  Contacts)*
- `query R`:  and · , ·  to · ... ·  it ·  of · 's · -rich  *(init: —they · ong · urance · ’ · they)*
- `query R_z`:  to · , ·  and ·  it · ... ·  of · -rich ·  for  *(init: —they ·  Pierce · ong · —for · Inverse)*

**Top keys:**

-  Uranus transit. Therefore a Jupiter transit can bring⟪ you⟫ blessings of
-  me all teary eyed and reminiscent, I bur⟪rp⟫, I
- ? And the world isn't blind... Think of⟪ is⟫ as sweet
-  a fat washer on top of each bolt, since⟪ I⟫
-  is probably best to see how you get on with⟪ par⟫acetam
-  dinner several times a week. I make my own⟪ most⟫ of the
-  administration sees the trade war as part of an overall⟪ policy⟫, a
- ’s flaws is actually how good-hearted everyone is.⟪ Claire⟫’s biggest

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎Noble Eightfold Path⏎The⟦ Five⟧  →  ⟪Psych⟫ology  (0.73, h3)
- , I will recommend using PEAR's⟦ Net⟧  →  ⟪Take⟫ the  (0.68, h3)
- ⏎Format Type : Mass Market Paperback⏎⟦Number⟧  →  ⟪Read⟫ The  (0.83, h3)
-  spaced every eight to ten weeks beginning in⟦ March⟧  →  ⟪Act⟫ias  (0.54, h3)
-  histidine imbalance⏎Interferon,⟦ am⟧  →  ⟪Thursday⟫,  (0.63, h3)
-  a result of this there has arisen the⟦ new⟧  →  ⟪Tag⟫ Archives  (0.57, h3)

#### L4 kv1 c102 (head h3) — work 0.026, rate 0.137 | cos(k, init)=0.23, cos(q, init)=0.82, cos(k, q)=-0.10

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · >The · :The · \tThe ·  These ·  This ·  the ·  The  *(init: tbody · nThe ·  The ·  quint ·  jong)*
- `key S_z`: :// ·  These · ================================================================ ·  "== ·  "** ·  What · These · —from  *(init:  The ·  the · tbody · The ·  quint)*
- `key R`:  slightest · emarks ·  suf · ARSE · ...)\n · \']", ·  distance · oretical  *(init:  now ·  what ·  newIndex ·  recent ·  there)*
- `key R_z`: emarks · ).__ ·  VERY · \n        \n        \n · _MEMORY ·  very ·  types ·  distance  *(init:  what ·  newIndex ·  now · endid ·  humble)*
- `query S`:  daily ·  regional ·  highly ·  biz ·  weird ·  rural ·  Dubai ·  high  *(init:  regional ·  narrow ·  widely ·  clan ·  mainly)*
- `query S_z`:  of ·  daily · -br · \xading ·  regional ·  OF ·  Ir ·  biz  *(init:  narrow · /general ·  regional ·  SMALL ·  privately)*
- `query R`: -sub ·  sub · -column · anth ·  this · -phase ·  (> · -core  *(init:  and ·  either · -sub · , ·  it)*
- `query R_z`: -sub · -g ·  sub · -ch · <br ·  this · -column · &#  *(init:  and · , · -sub ·  it ·  this)*

**Top keys:**

-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  which nothing, not even light, can escape.⟪ The⟫ theory of
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  protein molecules properly functional and avoid accumulating damaged proteins.⟪ This⟫ condition,
-  to blockage of the salivary duct.⟪ The⟫ blockage

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- inal fluid. The brain works by sending⟦ neuro⟧  →   anatomy of a brain injury⏎⏎⟪The⟫ brain  (0.24, h3)
-  species and several hybrids. This family includes⟦ hy⟧  →  100 species and several hybrids.⟪ This⟫ family  (0.21, h3)
- s following American disillusionment with Egyptian President⟦ Gam⟧  →  ⟪Ele⟫ven  (0.44, h3)
-  major players such as Speedway, Hess,⟦ Sun⟧  →  ⟪What⟫ Are  (0.75, h3)
-  is a cavity filled with with glue and⟦ saw⟧  →  ⟪Simple⟫ Adjustable  (0.54, h3)
- ⏎Format Type : Mass Market Paperback⏎⟦Number⟧  →  ⟪Read⟫ The  (0.83, h3)

#### L4 kv1 c78 (head h3) — work 0.021, rate 0.144 | cos(k, init)=0.47, cos(q, init)=0.72, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`: .\n\n\n\n\n · !\n\n\n · )\n\n\n · '));\n\n · ']\n\n\n · "\n\n\n · .''\n\n · );\n\n\n\n  *(init: '\n\n\n\n · )\n\n\n\n · \n\n\n\n · }\n\n\n\n · ()\n\n\n\n)*
- `key S_z`: .\n\n\n\n\n · '));\n\n · !\n\n\n · \u200b\n\n · )\n\n\n ·  []\n\n\n · <>();\n · .;\n  *(init: ()\n\n\n\n · '\n\n\n\n · ()\n\n\n · \n\n\n\n · \r\n\r\n\r\n)*
- `key R`: weis · alyze · atre · bsites · olest · atomy · utsche · semble  *(init: atomy · weis · alog ·  Own · etheless)*
- `key R_z`: weis · olest · xiety · 949 · atomy · etheless ·  complic · utsche  *(init: weis · etheless · awei · xiety · crease)*
- `query S`: =""/>\n · ?\n\n\n\n · "/>\n · .\n\n\n\n ·  ;)\n\n · ::\n\n ·  []\n\n · ♪\n\n  *(init:  skeptical ·  stressing ·  analyzing ·  disclosing ·  assessing)*
- `query S_z`: =""/>\n · ::\n\n · "/>\n ·  <\n · ?\n\n\n\n ·  []\n\n ·  .\n · .\n\n\n\n  *(init: xz ·  disclosing ·  stretched · IZED · xing)*
- `query R`: : · och · ? · еб · S ·  These ·  Bio · :)  *(init: burg · tar · ieties · ue · afari)*
- `query R_z`: The ·  Bio ·  These · : · [S · :) · This · Bio  *(init: The · Moh · afari · /s · In)*

**Top keys:**

- ⏎⏎Factors Contributing to Crimes Against Tourists⏎⏎⏎⟪Tour⟫ism is
-  etymology of śamatha and shiney:⏎⏎⟪The⟫ Tibetan term
-  the flowers to identify lilies and orchids.⏎⏎⏎⟪   ⟫ Lilies
-  about sustainable fisheries and farmed seafood, etc.⏎⏎⟪ha⟫agand
- iae. eLIFE. 43 pages.⏎⟪Ac⟫ademic literature
-  auditory phantasm; it is the worst.⏎⏎⟪「⟫ W-
- The cerebellum controls our coordination and balance.⏎⏎⟪The⟫ brain stem
-  a day. Not all caffeinated of course.⏎⏎⟪nothing⟫ like a

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , latching the armor parts in place⟦.⏎⏎⟧  →   taken its form on Earth.⏎⏎⟪I⟫ finish  (0.31, h3)
-  cerebellum controls our coordination and balance⟦.⏎⏎⟧  →   the right and the left.⏎⏎⟪The⟫ left  (0.36, h3)
- . You report the theft to the police⟦.⏎⏎⟧  →  . You notify the police.⏎⏎⟪Your⟫ children  (0.38, h3)
- 's right it's definitely along this lines⟦.⏎⏎⟧  →   haven't up till now)⏎⏎⟪   ⟫ And  (0.50, h3)
- 2. Being broke is no joke haha⟦⏎⟧  →   read I've been reading.⏎⟪4⟫.  (0.40, h3)
-  center of the flower that holds the pollen⟦.⏎⏎⏎⟧  →   and the true lilies.⏎⏎⏎⟪   ⟫ Lily  (0.57, h3)

#### L4 kv1 c75 (head h3) — work 0.020, rate 0.160 | cos(k, init)=0.30, cos(q, init)=0.49, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  envisioned ·  widen ·  spotlight ·  systematically ·  meticulously ·  sparkle ·  captivating ·  creativity  *(init:  sparkle ·  insight ·  accomplish ·  pointless ·  outreach)*
- `key S_z`:  widen ·  mesmer ·  freshly ·  unleash ·  spotlight ·  openly ·  magically ·  systematically  *(init:  groundwork ·  outreach ·  accomplish ·  initiate ·  climax)*
- `key R`: \xa0\n · \xa0 · .uk · uche ·  Richards · /s · .exe · inee  *(init: ended ·  !" · \xa0 · ola ·  already)*
- `key R_z`: /s · -chan · /t · .uk · /ad · -table · /r · -ad  *(init: ended ·  spikes ·  !" · -ended · -bound)*
- `query S`:  therefore ·  today ·  dream ·  nevertheless ·  Nevertheless ·  beginning ·  thus · Nevertheless  *(init:  entrepreneur ·  CEO ·  competitor ·  heir · -author)*
- `query S_z`:  therefore ·  Nevertheless ·  such ·  nevertheless · Nevertheless ·  dream ·  today ·  home  *(init: -author · Like · iterator · creator ·  heir)*
- `query R`: \xa0 · fully · \n\n · ake · \xa0\n · ately · \xa0\xa0 ·  white  *(init: aac ·  the ·  each · atology · ATO)*
- `query R_z`: ake · \n\n ·  MET · fully ·  this · .k · ately ·  white  *(init:  the · aac · the ·  each · atology)*

**Top keys:**

-  Guillermo has been producing high quality products, mainly⟪ chairs⟫ and tables
-  suppose the claim that Gandhi's legacy is responsible for⟪ misogyn⟫ism in
- feel. Some of the best know cocktails that use⟪ eggs⟫ are flips
-  Problem of Crimes Against Tourists⏎⏎This guide addresses⟪ tourist⟫ crime,
- ") meditation practices.[2]⏎⏎⏎The Tibetan term for⟪ sam⟫atha is
- organised its military infrastructure in South America so that⟪ Colombia⟫ becomes the
-  War? But Trump is also playing with fire.⟪ Beijing⟫ is unlikely
-  stress, posture, and exercise may help to prevent⟪ headaches⟫.⏎It

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  independence on 14 May 1948⟦,⟧  →  14 May 1948,⟪ American⟫ President  (0.99, h3)
-  of market now. Similarly, if we⟦ use⟧  →   technical analysis, we may use⟪ con⟫fluence  (0.87, h3)
-  with it was a list of top markets⟦ for⟧  →  What Are the Hot Markets for⟪ Convenience⟫ Store  (0.72, h3)
-  of dollars extra so that their children can⟦ take⟧  →   $2,000 to take⟪ military⟫ training  (0.88, h3)
-  that, on average, 37%⟦ of⟧  →   Research Links 37% of⟪ Heat⟫-  (0.73, h3)
-  of such vac- cines have how⟦ does⟧  →  Minimum option price⏎⏎How does⟪ binary⟫ options  (0.79, h3)

### L4 kv2

#### L4 kv2 c70 (head h4) — work 0.028, rate 0.147 | cos(k, init)=0.57, cos(q, init)=0.88, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`: .\r\n\r\n · 。\n · }\r\n\r\n · ])\r\n\r\n · ));\n\n · };\n\n · ];\n\n · '\r\n\r\n  *(init: )\n\n\n\n · !')\n\n · \n\n\n\n · "};\n\n · ')\n\n\n\n)*
- `key S_z`: ，\n ·     \n · ();\n ·     \r\n ·  ();\n · .\r\n · */\n · 。\n  *(init: `\n\n · `;\n\n ·  '';\n\n · \n  \n · .`);\n)*
- `key R`: lean ·  Solution · \xa0\xa0\xa0 · eut · sla · Young · reas · uteur  *(init:  Naturally · arf ·  Sofa · lean · Web)*
- `key R_z`: When ·  When ·  Naturally · umper · -être ·  hierarchical · Therefore · .Package  *(init:  Naturally ·  yok · .parents · Remark · Web)*
- `query S`: \t   \n · \n                \n · \t\t\t\n · \n            \n · \r\n            \r\n ·           \r\n · \n\t\t\t\n · [\n  *(init: \t   \n · \n                \n ·           \r\n · \t\t\t\t\t\t\t\n · \t\t\t\n)*
- `query S_z`: (),\r\n · [\n ·                 \n · \t   \n · \n                \n · \t\t\t\n · {\n · \t\t\t\t\r\n  *(init:                 \r\n · \t\t\t\t\r\n · \t\t\t\t\t\t\t\n · \n                \n ·           \r\n)*
- `query R`:  yourselves ·  yourself ·  Your · Your ·  YOUR · alle ·  Yourself ·  myself  *(init: alle ·  yourselves ·  Your ·  :\n\n ·  myself)*
- `query R_z`: 91 ·  Your ·  nickel ·  smashing ·  YOUR · Your · alle · .ud  *(init: 91 · alle ·  nickel · •\n\n ·  Moving)*

**Top keys:**

-  health, however, can cause serious complexes in males⟪.⏎⏎⟫deca
-  They have been dubbed “the natural Clomid,”⟪⏎⟫    As
-  facts about sustainable fisheries and farmed seafood, etc⟪.⏎⏎⟫haag
-  current times and the companies direct costs would decrease significantly⟪.⏎⏎⟫Overall,
- ceptions that cause schizophrenia is shown in the table below⟪.⏎⏎⟫Causes
-  to dissemination of highly similar but nonidentical clones⟪.⏎⏎⟫Gupt
-  to disagree,' settling their differences as friends and allies⟪.⏎⏎⟫    At
-  save him from the barbaric deviation of his philosophy⟪.⏎⏎⏎⟫anilk

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  been dubbed “the natural Clomid,”⟦⏎⟧  →   “the natural Clomid,”⟪⏎⟫     (0.83, h5)
-  is to be sold up being for weeks⟦.⏎⏎⟧  →   be sold up being for weeks⟪.⏎⏎⟫A  (0.24, h5)
-  and the companies direct costs would decrease significantly⟦.⏎⏎⟧  →   sell similar products at lower prices⟪.⏎⏎⟫In  (0.35, h5)
-  the company jockeys for stability⟦.⏎⏎⟧  →   jockeys for stability⟪.⏎⏎⟫Being  (0.74, h5)
-  center of the flower that holds the pollen⟦.⏎⏎⏎⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.49, h4)
-  from the barbaric deviation of his philosophy⟦.⏎⏎⏎⟧  →   barbaric deviation of his philosophy⟪.⏎⏎⏎⟫an  (0.96, h4)

#### L4 kv2 c42 (head h4) — work 0.017, rate 0.150 | cos(k, init)=0.46, cos(q, init)=0.69, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  disparate ·  hopefully · Yet ·  probably ·  understandably · pull ·  looming · maybe  *(init: LOSS · /[ ·  LO ·  whole · whole)*
- `key S_z`:  disparate · \xading · pull · _about · (er ·  WIDTH · ously ·  figured  *(init: /[ · LOSS · Whole ·  “[ ·  then)*
- `key R`: "... ·  Signed · abbage · IMS · adora · isu · Infinity ·  Online  *(init: again · edException · riad · iter · reu)*
- `key R_z`:  thé · Toronto · MU ·  Online ·  analyze · _UPDATED · ....\n\n · mnt  *(init:  Coaching · again · coach ·  "\r\n · TextEdit)*
- `query S`:  humble ·  crumbling ·  understandably ·  looming ·  impatient · .but · 些 ·  hum  *(init:  impatient ·  glance ·  yesterday ·  understandably ·  intending)*
- `query S_z`: 些 ·  .' ·  pada ·  humble · .but ·  impatient · ulously ·  crumbling  *(init:  impatient · utorial · \xading ·  textbook ·  glance)*
- `query R`: ideo · Student ·  Students · alle ·  He · He · ottle ·  neighbourhood  *(init: Student ·  Students ·  student · student ·  students)*
- `query R_z`: Student ·  Students · (xpath · ideo · / ·  bone ·  students · alle  *(init: Student ·  Students · Teachers ·  students · Teacher)*

**Top keys:**

-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
- Twenty-Nine Medical Causes of “Schizophrenia⟪”⏎⏎⟫Excerpt
- 2012⏎⏎Gracen's 4th Birthday⟪!⏎⏎⟫On April
- ” is the Most Ridiculous Thing I’ve⟪ ⟫Heard
-  Hall on wheels...⏎⏎It's almost as if Taylor⟪ Hall⟫ is to
- elle’ tale of first love is hard to resist⟪⏎⏎⟫Gabri
- Gandhi, the patron saint of misogynists⟪⏎⏎⟫This article
- ⏎⏎As 2018 draws to a close,⟪ cybersecurity⟫ breaches continued

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 2 0 1 4 Each⟦ location⟧  →  Restaurant Development &⟪ Design⟫⏎⏎  (0.37, h4)
-  justice. This is what the police represent⟦.⏎⏎⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.57, h4)
-     5020 Bergen⏎⏎prote⟦ome⟧  →  5020 Bergen⏎⏎prote⟪ome⟫   (0.80, h4)
-  a Lawyer⏎⏎More Options⏎⏎Donald Sterling⟦,⟧  →  ⏎⏎More Options⏎⏎Donald Sterling⟪,⟫ Free  (0.61, h5)
-  or wet and cool fungi growing intermission⟦.⏎⏎⟧  →  Celebrate the chill⟪⏎⏎⟫8  (0.29, h4)
-  al. raise important issues regarding molecular profiling⟦ as⟧  →  Escherichia coli Cluster⟪ Evaluation⟫⏎⏎  (0.27, h4)

#### L4 kv2 c99 (head h4) — work 0.016, rate 0.159 | cos(k, init)=0.15, cos(q, init)=0.45, cos(k, q)=+0.56

**Lens reads (trained; init in parentheses):**

- `key S`: Este ·  🙂\n\n ·  gripping · \r\n\r\n\r\n ·  advice · …\n\n\n · \r\n\r\n\r\n\r\n ·  :\n\n\n\n  *(init: (B · yx · <b · /B · <N)*
- `key S_z`: Este ·  italic · 展 · utsche · Save · äge ·  BELOW · Acknowled  *(init: <b · yx · bras · <B · enberg)*
- `key R`: chu · Ä ·  Study ·  Copyright ·  Attach · :\n\n\n · eft · strap  *(init: endo · xit · /sources · enburg · ativ)*
- `key R_z`: chu ·  Figures · Ä ·  Sections ·  Study ·  español ·  Section · :)\n  *(init: 530 · endo · better · imizer · VENT)*
- `query S`: 考 ·  debunk ·  glare ·  posters ·  Poster ·  poster ·  recommendations ·  dilemma  *(init: :bold ·  quoi · ш · _fig · -corner)*
- `query S_z`: 考 ·  glare ·  Poster ·  posters ·  Posts ·  poster · veau ·  McDon  *(init: :bold · -corner ·  Contributors ·  quoi · Inflater)*
- `query R`:  she · utes · ute ·  She · She · rij · trl · footer  *(init:  charged · ayo ·  Summary ·  Lead ·  constructive)*
- `query R_z`: footer · utes · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n ·  draft ·  topp ·  shielding · .addRow ·  enlight  *(init:  charged ·  Lead ·  heading ·  constructive ·  clarified)*

**Top keys:**

- . It turns out that this solar tiny house article⟪ is⟫ probably one
-  some sectors.⏎⏎The review by Maier et al⟪ provides⟫ a window
-  reprint.⏎Following Dr. Pfeiffer’s text⟪ are⟫ sections added
- 520.⏎⏎To the Editor: Gupta et al.⟪ raise⟫ important issues
-  although the information provided here will no doubt benefit those⟪ readers⟫ dealing with
- ’ Groovies⏎⏎⏎⏎In my last blog post I⟪ argued⟫ that after
-  and Grocery Council limits its liability. Click here to⟪ read⟫ our full
- ⏎⏎I’ve reviewed themes for NARUTO,⟪ but⟫ I have

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  It turns out that this solar tiny house⟦ article⟧  →  Note from Ethan⟪:⟫ Everybody  (0.54, h4)
-  behavior of squirrel monkeys with frontal lesions is⟦ relevant⟧  →   of squirrel monkeys with frontal lesions⟪ is⟫ relevant  (0.40, h5)
-  and Individual Perception," in The Business Professor⟦,⟧  →   Individual Perception⏎⏎Cite this⟪ article⟫ as  (0.49, h4)
- ovies⏎⏎⏎⏎In my last blog post I⟦ argued⟧  →  In my last blog post I⟪ argued⟫ that  (0.22, h4)
-  this page. I've reposted it⟦ below⟧  →   the admin welcome message at the⟪ top⟫ of  (0.37, h5)
-  you, Indian Idol!⏎⏎⏎megan said⟦...⏎⏎⟧  →   Indian Idol!⏎⏎⏎megan said⟪...⏎⏎⟫i  (0.32, h5)

#### L4 kv2 c83 (head h4) — work 0.015, rate 0.219 | cos(k, init)=0.17, cos(q, init)=0.55, cos(k, q)=+0.71

**Lens reads (trained; init in parentheses):**

- `key S`: Monitoring ·  monitoring ·  emergency ·  Monitoring ·  catastrophic ·  crash ·  Emergency · Emergency  *(init:  Hospitals ·  hospitals ·  ambulance · ulance · edics)*
- `key S_z`:  crash ·  Emergency ·  emergency · Emergency ·  monitoring · Monitoring · itored ·  fatal  *(init: ulance ·  ambulance · edics ·  Hospitals ·  hospitals)*
- `key R`: ouro · ounty ·  Surge ·  GPS · our ·  kilometres ·  Physicians · ilty  *(init: alle ·  from ·  ambulance ·  treatment ·  diagnostic)*
- `key R_z`:  GPS ·  Surge ·  physicians · ouro ·  kilometres ·  abnormal ·  gps · ilty  *(init:  ambulance · alle ·  diagnostic ·  from ·  treatment)*
- `query S`:  devastation · Monitoring ·  emergency ·  crash ·  Disaster ·  Emergency · Emergency ·  monitoring  *(init:  Accident ·  emergency ·  Emergency ·  homicide · Emergency)*
- `query S_z`:  crash ·  devastation ·  Accident ·  crashes ·  Disaster ·  emergency · edics ·  Emergency  *(init:  Accident ·  homicide ·  casualties ·  accident ·  Crime)*
- `query R`:  Statistics ·  soil ·  grounded ·  negligence ·  logging ·  statistics ·  statistic · -reported  *(init:  gunshot ·  wounds ·  healed · reported ·  detox)*
- `query R_z`:  Statistics ·  soil ·  grounded ·  negligence ·  logging ·  mobility · -reported ·  GPS  *(init:  detox ·  insured ·  gunshot ·  investigates ·  homicide)*

**Top keys:**

-  drowning (1 in 1,000), storm⟪-related⟫ (1
-  the infection is severe, hospitalization may be necessary⟪ for⟫ intra-
-  mass or greater.⏎Objects whose gravity field is too⟪ strong⟫ for light
- ⏎⏎Brain Injury Lawyers⏎⏎Car accidents are a leading⟪ cause⟫ of head
-  vacation. Finally, tourists are often less likely to⟪ report⟫ crimes or
- ’ve been rear-ended. The other vehicle leaves the⟪ scene⟫. You
-  43 countries around the world to estimate the mortality⟪ burdens⟫ associated with
-  base will support P3 surveillance and E3 early⟪ warning⟫ aircraft,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 1 in 1,000), storm⟦-related⟧  →   1,000), storm⟪-related⟫ (  (0.48, h4)
-  is severe, hospitalization may be necessary⟦ for⟧  →   the infection is severe, hospital⟪ization⟫ may  (0.37, h4)
- . The firefighters had to be on their⟦ way⟧  →   firefighters had to be on their⟪ way⟫.  (0.57, h4)
- .⏎Objects whose gravity field is too strong⟦ for⟧  →  Objects whose gravity field is too⟪ strong⟫ for  (0.33, h4)
-  MLB in UZR and UZR/⟦150⟧  →   UZR and UZR/⟪150⟫,  (0.80, h5)
-  blood flow to the brain. An an⟦oxic⟧  →   to the brain. An an⟪oxic⟫ brain  (0.21, h4)

### L4 kv3

#### L4 kv3 c36 (head h7) — work 0.022, rate 0.145 | cos(k, init)=0.25, cos(q, init)=0.62, cos(k, q)=+0.52

**Lens reads (trained; init in parentheses):**

- `key S`:  ----------------------------------------------------------------------\n · :! · /***************************************************************************\n · _banner · {}". · ......\n\n · .No · ****\n  *(init: =logging · """\n\n · '''\n\n · subs · bane)*
- `key S_z`:  artículo · bdd · _banner · ([])\n · FFFFFF · adge · gtest · ="">  *(init: =logging · Asked · subs · answered · grad)*
- `key R`:  copyrights ·  copyright · undry ·  myself ·  MLA ·  reprint ·  COPYRIGHT ·  Copyright  *(init: inker ·  itself ·  Wishlist ·  myself ·  herself)*
- `key R_z`:  MLA ·  copyright ·  copyrights · copyright ·  constructive ·  Uncomment ·  reprint ·  Dare  *(init: inker ·  Wishlist ·  wishlist ·  contrib ·  itself)*
- `query S`:  !\n\n ·  😉\n\n ·  […]\n\n ·  İ ·  🙂\n\n · !!!\n · ,...\n\n · ?>\n\n  *(init:  Comments ·  rant · Also ·  Thoughts ·  ^^)*
- `query S_z`:  İ · CDATA · Showing ·  Artikel · _border · xDA · !!!\n ·  <!  *(init: Forgot · ropped ·  Comments · !\\ · 态)*
- `query R`:  myself ·  my · my ·  futuro ·  clickable ·  reader · claimer ·  copyright  *(init:  futuro ·  myself ·  filesize · my · I)*
- `query R_z`:  copyright ·  my ·  clickable ·  Saga ·  Readers ·  Blogger · marked ·  futuro  *(init:  futuro · I ·  filesize · /thread ·  PDT)*

**Top keys:**

-  Integral · Esoteric · Meditation⏎⏎Part of a⟪ series⟫ on⏎⏎⏎
-  Grocery Council limits its liability. Click here to read⟪ our⟫ full website
-  Bar⏎Prev 1 4 5 ⟪6⟫ 18
-  2019, last accessed July 7,⟪ ⟫2020
-  November 1st 2015.⏎⏎All posts⟪ will⟫ be moved
-  at Albany, SUNY⏎Site Menu ▼⟪⏎⏎⟫Crimes
-  there. Rather than hide it away, I'm⟪ including⟫ rebutt
-  on the QB Inquirer, we will be telling⟪ you⟫ of it

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  at what frequency.⏎⏎share¦improve⟦ this⟧  →  share¦improve this question⟪⏎⟫Care  (0.19, h7)
-  two parts. In a later post we⟦ will⟧  →  . In a later post we⟪ will⟫ analyze  (0.37, h7)
- , such as calling foreign. will be⟦ updated⟧  →   as calling foreign. will be⟪ updated⟫ as  (0.51, h7)
-  have a control over your server, I⟦ will⟧  →   control over your server, I⟪ will⟫ recommend  (0.24, h7)
-  this page. I've reposted it⟦ below⟧  →  . I've reposted it⟪ below⟫.⏎⏎  (0.36, h7)
-  service, so I can't really comment⟦ on⟧  →  , so I can't really⟪ comment⟫ on  (0.29, h7)

#### L4 kv3 c72 (head h7) — work 0.016, rate 0.173 | cos(k, init)=0.21, cos(q, init)=0.53, cos(k, q)=+0.39

**Lens reads (trained; init in parentheses):**

- `key S`:  article ·  Concepts ·  Insights ·  overview ·  authors · Researchers · ,…\n\n ·  researchers  *(init:  served · firstname ·  lim ·  gases · Range)*
- `key S_z`:  article · doc ·  Brief ·  Economist · -info · Recent · ----------\n\n · ZH  *(init: firstname ·  ascent ·  served ·  impart · dbname)*
- `key R`:  summar ·  summaries ·  scientific · -summary ·  Scientific ·  Topics · lio ·  scientifically  *(init: ftime · enco · stadt ·  discuss ·  chat)*
- `key R_z`:  discusses ·  summaries ·  explaining ·  summar ·  discussing ·  interdisciplinary ·  briefly ·  collo  *(init:  discuss ·  discussing ·  Discuss · Talk ·  chat)*
- `query S`: 'We · “Our ·  Aging ·  eds ·  Web ·  CLR · (""" ·  als  *(init:  Our ·  industry · -ranging ·  Discuss ·  Collaboration)*
- `query S_z`:  als · .extension · lage · /end · iomanip · aways ·  CLR ·  Aging  *(init:  Our ·  Discuss ·  Subscribe ·  share · -ranging)*
- `query R`:  Brief · Brief · éri ·  briefing · ichel · -summary · ich ·  discusses  *(init:  Professor ·  past ·  briefing ·  Discuss ·  Past)*
- `query R_z`:  Brief ·  discusses ·  briefing · Brief ·  research ·  briefly ·  brief ·  Highlights  *(init:  Professor ·  briefing ·  past ·  questions · jmp)*

**Top keys:**

- ”⏎⏎Excerpted from Nutrition and Mental Illness⟪⏎⏎⟫by the
-  below courtesy of Ben Root from the awesome Home Power⟪ magazine⟫. You
-  that can be sustained effortlessly for hours on end.[⟪1⟫] Sam
-  click, seems too facile to be useful. Mash⟪able⟫ last week
-  Abcede, Senior Editor/Tobacco, CSP⟪⏎⏎⟫Jim Fisher
- 2018, after the Dutch government gave.A brief⟪ guide⟫ to how
-  Their person- al and social consequences. CHAPTER ⟪20⟫ EMOTION
- ⏎⏎By Peter J. Wampler, PhD⟪⏎⟫In Cre

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , after the Dutch government gave.A brief⟦ guide⟧  →   the Dutch government gave.A brief⟪ guide⟫ to  (0.70, h7)
- 200 Metabolism: Reactions⟦,⟧  →  OL200 Metabolism⟪:⟫ Re  (0.41, h7)
-  central Florida. See map.⏎⏎Life cycle⟦[⟧  →  Actias luna⏎⏎From⟪ Wikipedia⟫,  (0.25, h7)
-  social consequences. CHAPTER 20 EMOTION⟦ ⟧  →  - al and social consequences.⟪ CHAPTER⟫   (0.37, h7)
-  be sustained effortlessly for hours on end.[⟦1⟧  →  Psychology Wiki⟪⏎⏎⏎⟫34  (0.24, h7)
- CSP—April '14, p⟦.⟧  →   discussion:⏎⏎Q: In CSP⟪ magazine⟫ earlier  (0.31, h7)

#### L4 kv3 c59 (head h6) — work 0.014, rate 0.136 | cos(k, init)=0.06, cos(q, init)=0.27, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  helicopter · PET · Hist · College · BMW · -strokes ·  bicycle · .Google  *(init:  Mort ·  Kron · 957 · 964 ·  \xa0 \xa0)*
- `key S_z`: PET · _radio · marine · .Google · icopter · -strokes · BMW ·  bicycle  *(init: alesce ·  Kron · olume · _basename · JNI)*
- `key R`: -like ·  and · , ·  based · like · -based · -shaped · ask  *(init: emouth · IFO · borg ·  dues ·  schedule)*
- `key R_z`: -like ·  and ·  based · -r · , · like · -shaped · -based  *(init: emouth · Vy · Locations · borg ·  dues)*
- `query S`:  mainstream ·  YEARS · ESS ·  serious ·  newest ·  endemic ·  nightly ·  Princess  *(init:  special ·  clan · Special ·  Official · Official)*
- `query S_z`:  YEARS · ESS ·  mainstream · esses ·  endemic · /text ·  plagued · /general  *(init: Special ·  special ·  Special ·  sommes · special)*
- `query R`:  Extremely ·  vraiment · adam ·  /\\ ·  extreme · roma ·  little · ocked  *(init: enta · yk ·  tag ·  center · dra)*
- `query R_z`:  Extremely ·  extreme ·  /\\ ·  vraiment ·  extremely · Enc ·  Phot · -floating  *(init:  tag · .exc ·  center · Center ·  ath)*

**Top keys:**

-  shown in the table below.⏎⏎Causes of Sch⟪izophren⟫ia –
- ) is a lime-green, Nearctic Saturniid⟪ moth⟫ in the
- iding," comprises a suite, type or style of⟪ Buddhist⟫ meditation or
- So You Think You Want A Solar-Powered Tiny⟪ House⟫⏎⏎Part
-  Imap server can be done so easily with ANY⟪ imap⟫ client software
-  he's about.⏎⏎I'm a somewhat more active⟪ LinkedIn⟫ user and
-  is inherently unpredictable?⏎⏎Often times a transit of Uran⟪us⟫ will take
-  the enthusiastic support of the Saskatchewan government, the Canadian⟪ military⟫ is partnering

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  is living together at Fraser's Ridge.⟦ Jamie⟧  →   like one big, ongoing Out⟪lander⟫ movie  (0.91, h7)
- ated hygiene emotional instability, depression, and⟦ del⟧  →  ine Medical Causes of “Sch⟪izophren⟫ia  (0.19, h7)
- 9⏎⏎DFS Scalability: namen⟦ode⟧  →   image for project: 'H⟪adoop⟫ Common  (0.48, h6)
- , 1758)⏎⏎The Luna Mo⟦th⟧  →  ⏎Order: Lepid⟪opt⟫era  (0.43, h6)
- So You Think You Want A Solar-P⟦owered⟧  →   do think solar energy and tiny⟪ houses⟫ go  (0.37, h6)
- Black Hole⏎⏎A black hole is a⟦ region⟧  →  ⏎⏎Black Hole⏎⏎A black⟪ hole⟫ is  (0.61, h7)

#### L4 kv3 c78 (head h7) — work 0.014, rate 0.180 | cos(k, init)=0.25, cos(q, init)=0.31, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`:  businesses ·  business ·  operate ·  Business ·  entrepreneurs ·  industry ·  Businesses · Business  *(init: cake ·  Crafts ·  música ·  Boutique ·  poets)*
- `key S_z`:  business ·  Business ·  businesses ·  operate · Business · Industry · shore ·  industry  *(init: cake ·  Crafts ·  Boutique ·  música · advisor)*
- `key R`: : · :\n\n · , ·  client · :\n ·  Client · :" ·  actually  *(init:  artist · artist ·  and · rom ·  artists)*
- `key R_z`: : ·  wherever · , · :" ·  analyzing · ::\n\n ·  cases ·  investigating  *(init:  artist · artist ·  artists · Artist · 创建)*
- `query S`:  manuscripts ·  clients · agram ·  sacred ·  illustrating ·  Authentic ·  clientele ·  transforming  *(init:  genre ·  pioneered ·  niche ·  artistic ·  inspiration)*
- `query S_z`: agram · /send ·  Illustrator ·  associative ·  manuscripts ·  Authentic ·  attracts ·  clients  *(init:  AUTHORS ·  diseñ · _icons ·  gettext ·  coined)*
- `query R`:  customers ·  ourselves ·  clients ·  Customers ·  customer · .TryParse ·  partnering ·  client  *(init:  project · -project ·  projects · bian ·  building)*
- `query R_z`:  customers ·  Customers ·  partnering ·  clients ·  customer · Customers · CLIENT · ]._  *(init:  project · -project ·  achieve ·  projects ·  building)*

**Top keys:**

-  will no doubt benefit those readers dealing with the problem⟪ abroad⟫.⏎⏎Related
- ’s Furniture Store to regain their place in the furniture⟪ Industry⟫ changes would
-  being kid tolerant and kid friendly." Indeed, restaurant⟪ operators⟫ fnd
- .⏎⏎What’s your business worth?⏎⏎Five things business⟪ owners⟫ need to
-  Don't Get⏎⏎By William Peacock, Es⟪q⟫. on
-  the stakeholders engaged and the environment in which it will⟪ operate⟫ and a
-  possible to bring the raw egg back to the cocktail⟪ world⟫.⏎⏎The
-  for your writing process.⏎⏎The objective of a business⟪ communicator⟫ is to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of a business communicator is to help the⟦ audience⟧  →  .⏎⏎The objective of a business⟪ communicator⟫ is  (0.28, h7)
- -breaches and hacking concern persisted across all⟦ industries⟧  →   elude traditional defenses. Enterprises⟪ globally⟫ continue  (0.39, h7)
- ⏎Martell Brothers Studios, LLC is⟦ an⟧  →   -- Martell Brothers Studios,⟪ LLC⟫ is  (0.17, h6)
-  company is worth. You may want to⟦ sell⟧  →   worth. You may want to⟪ sell⟫ your  (0.14, h7)
- ’s position as a leader in the furniture⟦ market⟧  →   regain their place in the furniture⟪ Industry⟫ changes  (0.07, h7)
-  New York. For the vast majority of⟦ chains⟧  →  . For the vast majority of⟪ chains⟫ that  (0.10, h7)

### L4 kv4

#### L4 kv4 c7 (head h9) — work 0.018, rate 0.009 | cos(k, init)=0.26, cos(q, init)=0.32, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`: .Results ·  -----------------------------------------------------------------------------\n · FSIZE · ToggleButton ·  Ling · (Server · opoulos · Stmt  *(init:  Many ·  blind · Many ·  fifteen ·  Few)*
- `key S_z`: babel · .Timeout · srv · 串 · .Results ·  soph · enberg · dic  *(init:  Many · \tbe ·  ken ·  slid · 必)*
- `key R`: amon · .\n\n ·  each ·  when · . · , ·  the ·  from  *(init: gli · bild ·  organis ·  Î · \x80\x99)*
- `key R_z`:  when · .\n\n · . ·  that · amon ·  whether ·  each ·  from  *(init: )))\n · "All ·  Î · "T · "D)*
- `query S`:  ubiquitous ·  principally ·  presumably ·  soon ·  abound ·  thereafter ·  largely ·  intensely  *(init:  Barnett ·  spacious · FixedSize ·  POINT ·  nfl)*
- `query S_z`:  thereafter ·  ubiquitous ·  abound ·  scant ·  principally ·  shortly ·  neatly ·  fundament  *(init: FixedSize · adx ·  Barnett ·  nfl · Ã)*
- `query R`:  and ·  with ·  which · :\n\n · -based · . ·  for ·  by  *(init:  analyst ·  accountant ·  nowrap ·  measurement ·  averaging)*
- `query R_z`:  and ·  with ·  which · . ·  for ·  as · -based ·  to  *(init:  accountant ·  analyst ·  calculator · weigh ·  quadratic)*

**Top keys:**

-  on the screen.⏎⏎‘Combatant No. ⟪596⟫03,
-  Reference source index counter each time, the view that⟪ she⟫ is accustomed
- , I believe I know what people want."⏎⏎War⟪rior⟫ Works,
-  of many dominoes begins to fall.⏎⏎F⟪amilies⟫ are quickly
- Conscientiously targeting that belly fat to the key⟪.⟫ As a
- ayana Sutras⏎Vinaya · Ab⟪hid⟫hamma
- its to pick:⏎⏎  1. For the⟪ love⟫ of pe
-  Jun 4 '09 at 19:10⟪⏎⏎⟫If your

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Peters and Ploog on the social⟦ behavior⟧  →  ⟪Gain⟫ up  (0.68, h9)
-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.77, h9)
-  eat.' " -- 2 Thess⟦alon⟧  →  ⟪Thursday⟫,  (0.56, h9)
-  started looking around at furniture, keeping an⟦ open⟧  →  ⟪Simple⟫ Adjustable  (0.58, h9)
-  defensively from Orlando Hudson, who won a⟦ Gold⟧  →  ⟪What⟫'s  (0.58, h9)
-  as visual memory, copying, drawing and⟦ rhythm⟧  →  ⟪Brain⟫ Injury  (0.47, h9)

#### L4 kv4 c30 (head h8) — work 0.016, rate 0.127 | cos(k, init)=0.27, cos(q, init)=0.68, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`: fieldset ·  Symposium ·  Hollande · accordion ·  understandably ·  superstar ·  extraordinarily ·  unconstitutional  *(init:  community ·  Advance ·  complex ·  communities ·  advance)*
- `key S_z`: fieldset ·  Hollande · accordion · .hostname · @endsection · _CODEC ·  matrimon ·  accordion  *(init:  Legion ·  confess ·  Advance ·  community · ADV)*
- `key R`: s · these · ️ · ienne ·     · ève · plaint ·  These  *(init:  Meanwhile ·  \u200b\u200b · etti · ired · \ufeff\n\n)*
- `key R_z`: these · ève ·  These · plaint · 8 ·     · These ·         \n  *(init:  Meanwhile · etti · \ufeff\n\n ·  happy ·  Rush)*
- `query S`:  neuro ·  Neuro ·  UN ·  universal · working · universal · Universal · progress  *(init:  wilderness · 49 ·  forest ·  Marsh ·  decentral)*
- `query S_z`:  neuro ·  Neuro · un · UN ·  UN · working · .sym · Universal  *(init:  wilderness ·  Marsh · 49 · Drug ·  marsh)*
- `query R`: on · y · lo · etti · arded · ta · ob · oon  *(init: etti · y · nut · oo · tie)*
- `query R_z`: lo ·  poly · on · -n ·  :- · (de · -" · ("--  *(init: etti ·  assertFalse · Eastern · Ass · _calls)*

**Top keys:**

-  (it was 19 degrees...don't judge⟪!).⏎⏎⟫Tea
- 2), (3) or (4) above⟪⏎⏎⟫The daily
-  the site, I believe I know what people want⟪."⏎⏎⟫Warrior
-  Kasie West because I LOVE all of her books⟪ :)⏎⟫5.
-  one for school" i ask⏎"Good luck⟪!"⏎⟫I call
-  the gym and all the things she got to do⟪!⏎⏎⟫Somebody
-  has NO PLACE in our ⏎      nation's schools⟪!"⟫ He then
-  a green electric train system powered by roof top solar⟪).⟫ However,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  two for young men with unisex names⟦.)⏎⏎⟧  →   young men with unisex names⟪.)⏎⏎⟫This  (0.87, h8)
- , I believe I know what people want⟦."⏎⏎⟧  →   believe I know what people want⟪."⏎⏎⟫War  (0.81, h8)
-  was 19 degrees...don't judge⟦!).⏎⏎⟧  →  19 degrees...don't judge⟪!).⏎⏎⟫Te  (0.99, h8)
-  so don't let this article discourage you⟦!⏎⏎⟧  →  't let this article discourage you⟪!⏎⏎⟫So  (0.99, h8)
-  of the violations that occurred in the body⟦.⟧  →   violations that occurred in the body⟪.⟫ Therefore  (0.99, h8)
-  (3) or (4) above⟦⏎⏎⟧  →  ) or (4) above⟪⏎⏎⟫The  (0.99, h8)

#### L4 kv4 c98 (head h8) — work 0.014, rate 0.186 | cos(k, init)=0.15, cos(q, init)=0.42, cos(k, q)=+0.68

**Lens reads (trained; init in parentheses):**

- `key S`: _algorithm ·  statistics ·  regulation · Classes ·  Categories ·  Statistics · _teams ·  Regional  *(init:  movements ·  moves · points ·  wins ·  Wins)*
- `key S_z`: .term · _region · Routes · _algorithm · _version · \tfiles · Classes · sessions  *(init:  movements · points ·  Wins · places ·  wins)*
- `key R`: (s ·  of · less · men · work ·  which · -of · iere  *(init: cope · cape · heets · boro · ')*
- `key R_z`:  of · (s · work · less ·  which · -of · /device ·  that  *(init: cope · urile · cape · ' · heets)*
- `query S`:  sections ·  COMPUT ·  Groups · CONDITION ·  Field · _algorithm · _STATE · FUNCTION  *(init:  moves ·  measurements ·  missions ·  mandates ·  modifications)*
- `query S_z`:  COMPUT · FUNCTION · _STATE · CONDITION ·  Games · -field ·  field ·  groupId  *(init:  moves · acements ·  movements ·  Moves · moves)*
- `query R`: ings · rant · ament · race · als · z · /devices · /device  *(init: uits · hips · etting · ets · heets)*
- `query R_z`: z · ings · ament · rant · race · /device · /devices · als  *(init: hips · uits · heets · etting · iding)*

**Top keys:**

-  free 531 530 PART IV HIGHER⟪ FUNCTIONS⟫ A study
- . YES, A COMMAND! An evil ⏎     ⟪ command⟫ from the
-  thing, it's not provable using this specific⟪ reference⟫.⏎⏎3
- armers may face lower sales in their biggest foreign⟪ market⟫.The Trump
-  showcase local high school teams. Each month, the⟪ units⟫ also recognize
-  strategy. Todd has a pretty fairly clean, straightforward⟪ profile⟫ without a
-  extra so that their children can take instruction in enriched⟪ classes⟫ like “
-  Choose a Jupiter transit. Carry out the astrological⟪ indicators⟫ from the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 531 530 PART IV HIGHER⟦ FUNCTIONS⟧  →  530 PART IV HIGHER⟪ FUNCTIONS⟫ A  (1.00, h8)
-  may face lower sales in their biggest foreign⟦ market⟧  →   lower sales in their biggest foreign⟪ market⟫.The  (0.99, h8)
- , A COMMAND! An evil ⏎     ⟦ command⟧  →   COMMAND! An evil ⏎     ⟪ command⟫ from  (0.46, h8)
-  generated practical arrangements in both military and civilian⟦ fields⟧  →   arrangements in both military and civilian⟪ fields⟫.  (0.99, h8)
-  Jupiter transit. Carry out the astrological⟦ indicators⟧  →  . Carry out the astrological⟪ indicators⟫ from  (0.97, h8)
- 2 0 1 4 Each⟦ location⟧  →  0 1 4 Each⟪ location⟫ features  (1.00, h8)

#### L4 kv4 c71 (head h9) — work 0.014, rate 0.138 | cos(k, init)=0.38, cos(q, init)=0.70, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`: .\'"\n\n · .But ·  ..\n\n ·  :)\n\n · '\r\n\r\n ·  "\n\n · ").\n\n · .And  *(init: .There · There · Emb · .Here · Entre)*
- `key S_z`: .To ·  Let ·  mr · .Al ·  "\n\n · ))"\n ·  rr · .Str  *(init: .There · There ·  There · Entre · nEnter)*
- `key R`: est · ge · ance · umbs · emarks · etta · XS ·  analytical  *(init:  downside · con · -Ch · ides ·  summ)*
- `key R_z`: umbs · est · ge · ance ·  thresholds · ances ·  intuitive · emarks  *(init: -Ch ·  downside · con ·  PY ·  imperfect)*
- `query S`:  goofy ·  rud ·  goodies ·  oddly ·  desperately ·  insists ·  dozens ·  sleek  *(init:  folks ·  essentials ·  understandably ·  insights ·  dudes)*
- `query S_z`:  rud ·  goodies ·  goofy ·  snag ·  insists ·  desperately ·  sandy ·  guise  *(init: ís ·  guise · dis ·  essentials ·  digs)*
- `query R`: \xa0 ·  further · .\n\n ·  there ·  Terms ·  —\n\n ·  terms · Terms  *(init:  —\n\n ·  isn ·  we ·  aside · \xa0)*
- `query R_z`: ..\n\n ·  there ·  further · .\n\n ·  Terms · Terms ·  terms ·  nothing  *(init:  isn ·  we ·  —\n\n ·  doesn ·  Register)*

**Top keys:**

-  try to swim to the top? For shame.⏎⏎⟪For⟫ lack of
-  Diseases, 13(3), 520.⏎⏎⟪To⟫ the Editor
-  headaches more easily than others when stressed or anxious.⟪ So⟫, if
-  league will transform them into quasi-governmental agencies.⏎⏎⟪And⟫ if they
- , stempniak and van ryn.⟪ Th⟫ats 
- ⏎⏎Chapter 5: My First Sortie⏎⏎⟪We⟫ are finally
-  manufacturing approach could sell similar products at lower prices.⏎⏎⟪In⟫ addition,
-  also barbarically misogynistic by present day standards.⟪ And⟫ past is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  transform them into quasi-governmental agencies.⏎⏎⟦And⟧  →   into quasi-governmental agencies.⏎⏎⟪And⟫ if  (0.74, h8)
-  to those who should be booted.⟦ When⟧  →   who should be booted.⟪ When⟫ Tucker  (0.99, h8)
-  out of low-paying part-time jobs.⟦ While⟧  →   low-paying part-time jobs.⟪ While⟫ Saskatchewan  (0.93, h8)
-  as a fallout of the data breach.⟦ Also⟧  →   fallout of the data breach.⟪ Also⟫,  (0.97, h8)
-  13(3), 520.⏎⏎⟦To⟧  →  (3), 520.⏎⏎⟪To⟫ the  (0.99, h8)
- , not being active in any way.⟦ While⟧  →   being active in any way.⟪ While⟫ telling  (0.99, h8)

### L4 kv5

#### L4 kv5 c100 (head h11) — work 0.024, rate 0.190 | cos(k, init)=0.20, cos(q, init)=0.23, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  artworks ·  tissues ·  settlement ·  ecosystems ·  contracts ·  rituals · Contracts ·  NETWORK  *(init:  swimming ·  circus ·  Championships ·  marathon ·  swim)*
- `key S_z`:  tissues ·  tissue · .disk ·  MACHINE ·  artworks · .subscription · Contracts ·  VOL  *(init:  circus ·  Championships ·  marathon ·  swimming ·  rally)*
- `key R`:  and ·  of · -m · , · -form · /m · -adjust · -dr  *(init: ascending ·  Olympic ·  athletes · lim ·  athlete)*
- `key R_z`:  of · -m ·  and · ,and · -form · , · /m · -adjust  *(init:  Olympic ·  athletes · ascending ·  athlete · lim)*
- `query S`:  immature ·  sizable ·  operated ·  hefty ·  cramped ·  overturned ·  invoked ·  shallow  *(init:  excitement ·  sweaty ·  esports ·  vids ·  Sport)*
- `query S_z`:  seinen ·  immature ·  dentro ·  overturned ·  ► ·  cramped ·  thumbnail · Unnamed  *(init: -finals ·  bestellen ·  vídeo ·  esports ·  Sport)*
- `query R`:  Institution ·  channels ·  Channels · utilus · schemas ·  Arbit · ür ·  Institutions  *(init:  athlete ·  athletes ·  Olympic ·  Ath ·  Amateur)*
- `query R_z`:  Institution ·  Arbit ·  channels · な ·  Channels · schemas ·  Listener · utilus  *(init:  athlete ·  athletes ·  Olympic ·  organizers ·  Ath)*

**Top keys:**

-  10 pieces of trash on a 23 man⟪ roster⟫. Sorry
- . When Uranus strikes you know it! In⟪ astrology⟫ Uranus
- 1st cycle but from what I've read your⟪ body⟫ might react
-  for 3 timeframes to roughly gauge bias of⟪ market⟫ now.
- ch off others or the government. However, the⟪ church⟫ of that
- : “1. Removes unsustainable quantities of water from⟪ rivers⟫ or ground
- , SUNY⏎Site Menu ▼⏎⏎Cr⟪imes⟫ Against Tour
-  creating data—and that’s where the story ended.⟪ Systems⟫ became data

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  source is high enough to warrant epidemiologic⟦ investigation⟧  →   issues regarding molecular profiling as an⟪ epidemi⟫ologic  (0.28, h11)
- The customary forms and configurations (of communication⟦)⟧  →   customary forms and configurations (of⟪ communication⟫)  (0.57, h11)
-  dependent upon your own astrological chart which⟦ reveals⟧  →   dependent upon your own astrological⟪ chart⟫ which  (0.34, h11)
-  who are data custodians, stew⟦ards⟧  →   brought value and purpose to the⟪ data⟫—  (0.48, h11)
-  was 33 and I don't ov⟦ulate⟧  →  33 and I don't ov⟪ulate⟫ till  (0.73, h11)
- 2 0 1 4 Each⟦ location⟧  →  0 1 4 Each⟪ location⟫ features  (0.49, h10)

#### L4 kv5 c110 (head h11) — work 0.018, rate 0.160 | cos(k, init)=0.28, cos(q, init)=0.69, cos(k, q)=+0.48

**Lens reads (trained; init in parentheses):**

- `key S`: .).\n\n · ").\n\n ·  [...]\n\n · .]\n\n ·  ...\n\n · !).\n\n ·  ).\n\n · !)\n\n  *(init: лен · １０ · （笑 ·  コ ·  gep)*
- `key S_z`:  [...]\n\n · PageIndex · /.\n · `,\n · YLE ·  ...\n\n ·  +\n\n · MainThread  *(init:  gep · creativecommons · @hotmail · threads · （笑)*
- `key R`: dad ·  borrow · HN ·  Komment ·  Dissertation · witter ·  Comments · dates  *(init: tes ·  <\n ·  anywhere · zens · richt)*
- `key R_z`:  Comments ·  borrow · witter ·  lic · entious · RIPT · dates ·  Dissertation  *(init:  hot ·  anywhere ·  <\n ·  Publisher ·  any)*
- `query S`: -----------\n\n ·  ...\n\n · !'\n · ...\n\n\n · ongs · ,...\n\n · onde · /***************************************************************************\n  *(init: .net ·  permalink · _banner ·  esta ·  internet)*
- `query S_z`: ond · ongs ·  permalink ·  POSSIBILITY · onde · -----------\n\n · ítulo · OND  *(init:  permalink · .net · _POST · malink · _dot)*
- `query R`:  Page ·  editorial · proof ·  Article · collapsed ·  Citation ·  PAGE ·  sitio  *(init:  Disqus ·  Blogger ·  Posting · oter ·  posts)*
- `query R_z`:  Page · collapsed ·  Article ·  editorial ·  PAGE ·  página · proof · .page  *(init:  Disqus ·  spam ·  posts ·  Editorial ·  mast)*

**Top keys:**

- ing/⏎⏎Other suggestions?⏎⏎share¦improve this⟪ question⟫⏎Care
- ⏎⏎⏎  • Nichole (DirrtyH⟪)⏎⟫    
-  without any data loss.⏎⏎share¦improve this⟪ question⟫⏎⏎2
-  there. Rather than hide it away, I'm⟪ including⟫ rebutt
- .⏎⏎Thanks in advanced!!⏎⏎share¦improve this⟪ question⟫⏎⏎9
- The Biggest Stories Of The Week (August 3⟪,⟫ 201
-  seems too facile to be useful. Mashable last⟪ week⟫ ran an
- .⏎⏎The Daily Intake Calculators provided on this⟪ website⟫ have been

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  need, at what frequency.⏎⏎share¦⟦im⟧  →  13 at 12:14⟪⏎⏎⟫1  (0.11, h11)
- ¦improve this answer⏎I up⟦v⟧  →  improve this question⏎⏎9⟪ Answers⟫   (0.20, h11)
-  more options.⏎⏎share¦improve this⟦ answer⟧  →  .⏎⏎share¦improve this⟪ answer⟫⏎⏎  (0.29, h10)
-  Lover ♥ Martin⏎    2019⟦-⟧  →  -10 15:11⟪⏎⏎⟫     (0.29, h11)
-  you, Indian Idol!⏎⏎⏎megan said⟦...⏎⏎⟧  →   Indian Idol!⏎⏎⏎megan said⟪...⏎⏎⟫i  (0.81, h10)
-  the admin welcome message at the top of⟦ this⟧  →  no reactions⏎⏎comments (7⟪)⏎⏎⟫   (0.19, h11)

#### L4 kv5 c16 (head h11) — work 0.014, rate 0.165 | cos(k, init)=0.17, cos(q, init)=0.54, cos(k, q)=+0.57

**Lens reads (trained; init in parentheses):**

- `key S`:  poverty ·  illness ·  pain ·  scared ·  severe ·  infertility ·  suffering ·  hysteria  *(init:  illnesses ·  illness ·  symptoms ·  migraine ·  diabetic)*
- `key S_z`:  poverty · esity · abetes ·  infertility ·  pain ·  hysteria ·  Ebola ·  Obesity  *(init:  symptoms ·  illnesses ·  migraine ·  epilepsy ·  diabetic)*
- `key R`:  medically ·  diagnosed ·  Doctors ·  doctors ·  physiological ·  symptoms · Doctors · onium  *(init:  symptoms ·  onset ·  medications ·  Symptoms ·  diagnoses)*
- `key R_z`:  medically ·  symptoms ·  doctors · onium ·  diagnosed ·  Doctors · Doctors ·  relief  *(init:  symptoms ·  diagnosed ·  medical ·  prescribing ·  clinical)*
- `query S`:  healthcare ·  medical ·  severe ·  severity ·  symptoms ·  diagnosed ·  diagnosis ·  pain  *(init:  medical · Medical ·  Diagnosis · patients ·  diagnosis)*
- `query S_z`:  healthcare ·  meds ·  Healthcare ·  diagnosed ·  swelling ·  symptoms ·  abortion ·  severe  *(init:  medical ·  Symptoms ·  Pediatric ·  medically · Medical)*
- `query R`:  medically ·  medical · Doctors ·  doctors ·  nurses ·  physicians ·  health ·  severity  *(init:  symptom ·  clinical ·  clinics ·  medically · clin)*
- `query R_z`:  medical ·  medically ·  nurses · Doctors ·  doctors ·  physicians · medical ·  health  *(init:  medically ·  medical ·  clinicians ·  clinics ·  clinical)*

**Top keys:**

- .⏎⏎You find that your neighbor’s daughter has been⟪ raped⟫ when she
- ⏎⏎Car accidents are a leading cause of head and⟪ brain⟫ injuries.
-  an engaging young couple, who happen to have intellectual⟪ disabilities⟫.⏎⏎Gab
- .⏎⏎The Gandhi I knew would have said that sexually⟪ assaulted⟫ females should
-  stated that “eating raw eggs could lead to serious⟪ illness⟫ from salmon
- -known, and almost unknown⏎Dementia paraly⟪tica⟫⏎Por
-  some of the most socially impactful disorders - Alzheimer’s⟪ disease⟫ and Parkinson
- , but what comes into my view is a woman⟪ crying⟫ tears of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  most socially impactful disorders - Alzheimer’s disease⟦ and⟧  →   socially impactful disorders - Alzheimer’s⟪ disease⟫ and  (0.33, h11)
-  paralysis.⏎⏎Pellagra: A disease⟦ caused⟧  →   dementia and paralysis.⏎⏎Pell⟪agra⟫:  (0.49, h11)
-  A charismatic young woman with Williams syndrome,⟦ which⟧  →   A charismatic young woman with Williams⟪ syndrome⟫,  (0.71, h11)
-  find that your neighbor’s daughter has been⟦ raped⟧  →   your neighbor’s daughter has been⟪ raped⟫ when  (0.83, h11)
- eating raw eggs could lead to serious illness⟦ from⟧  →   the risk of someone getting food⟪ poisoning⟫,  (0.39, h11)
-  I knew would have said that sexually assaulted⟦ females⟧  →   would have said that sexually assaulted⟪ females⟫ should  (0.71, h11)

#### L4 kv5 c97 (head h10) — work 0.013, rate 0.158 | cos(k, init)=0.31, cos(q, init)=0.49, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`: .\r\n\r\n · ')\r\n\r\n · '\r\n\r\n · ');\n\n · ”。 · ")\r\n\r\n · @\n\n · ):\r\n\r\n  *(init:  insects ·  guesses ·  brewing ·  monthly ·  packed)*
- `key S_z`: 。 · );\r\n · --------\n\n · ):\r\n · \r\n\r\n · .\r\n\r\n · ;\n\n · ！  *(init:  insects ·  brewing ·  brushes ·  guesses ·  imported)*
- `key R`: oooooooo · iche ·  finally · eva · oooo · sla · OTO · ETA  *(init: \xa0 · .\n\n · \xa0\n · :\n\n · \ufeff\n\n)*
- `key R_z`: iche ·  eventually · oooooooo ·  finally ·  Also · _flush · oooo · Also  *(init: .\n\n · \xa0 · \ufeff\n\n · :\n\n · ::\n\n)*
- `query S`:  jet ·  booze ·  ripple ·  Saudi ·  cliff · preg ·  oss ·  biz  *(init:  😉\n\n · \n      \n ·  :)\n\n · .).\n\n ·  ;)\n\n)*
- `query S_z`:  são · preg ·  vape ·  slik ·  ripple ·  booze ·  bott ·  zaw  *(init:  ;) · \n      \n · :]. · ::\n\n ·  :-))*
- `query R`: :\n\n ·  naturally · ::\n\n ·  typically ·  said ·  toen ·  theoretically ·  basically  *(init: :\n\n · ():\n\n ·  unge · ":\n\n · sla)*
- `query R_z`:  naturally · ::\n\n ·  said ·  typically ·  theoretically ·  spotify ·  toen · According  *(init: ():\n\n · descr ·  Artikel ·  Problem · _pad)*

**Top keys:**

-  casinos, restaurants, supermarkets, theatres and hospital⟪.⏎⏎⟫All of
- true to his Jain philosophy of inwardly directed violence⟪).⏎⏎⟫Unfortunately,
-  to dissemination of highly similar but nonidentical clones⟪.⏎⏎⟫Gupt
-  a complete clone of your email account on both servers⟪.⏎⏎⟫Alternately
-  insight. The patient gradually progresses toward dementia and paralysis⟪.⏎⏎⟫Pell
-  into my view is a woman crying tears of blood⟪.⏎⏎⟫「 Why
-  habit, we drink something warm and herbal before bed⟪).⏎⟫In the
-  can be sustained effortlessly for hours on end.[1⟪]⟫ Samatha

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a VPN connection.⏎⏎share¦improve⟦ this⟧  →  09 at 19:10⟪⏎⏎⟫If  (0.28, h11)
-  at what frequency.⏎⏎share¦improve⟦ this⟧  →  13 at 12:14⟪⏎⏎⟫1  (0.54, h11)
-  right it's definitely along this lines.⏎⏎⟦   ⟧  →  's definitely along this lines.⏎⏎⟪   ⟫ I  (0.29, h10)
-  more options.⏎⏎share¦improve this⟦ answer⟧  →   question⏎⏎2 Answers 2⟪⏎⏎⟫I  (0.42, h11)
-  every eight to ten weeks beginning in March⟦.⏎⏎⟧  →   to ten weeks beginning in March⟪.⏎⏎⟫F  (0.53, h10)
-  was characterized by deep friendship and mutual respect⟦.⟧  →   by deep friendship and mutual respect⟪.⟫ Both  (0.57, h10)

### L4 kv6

#### L4 kv6 c27 (head h12) — work 0.079, rate 0.141 | cos(k, init)=0.19, cos(q, init)=0.31, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`:  mentality ·  hype ·  meaningless ·  intellectual ·  lust ·  hopefully ·  stupid ·  sparkle  *(init: 26 · but ·  but · 25 · 24)*
- `key S_z`:  lust ·  hype ·  mount ·  guts ·  dope ·  sentimental ·  widen · spirit  *(init:  but · but ·  But · _but · But)*
- `key R`: pod ·  \n · crit · rice ·   \n · (an · lä · ș  *(init: ped · aries · icum · te · oley)*
- `key R_z`: pod · (an · .\n · . ·  AG · crit · mag · -zero  *(init: ped · aries · thead ·  WAIT ·  Dum)*
- `query S`:  largely ·  kinda ·  hopefully ·  thus ·  arguably ·  mainly ·  perhaps ·  basically  *(init: 29 ·  virtue ·  But ·  hopefully · _but)*
- `query S_z`:  kinda ·  largely ·  thus ·  aren ·  almost ·  VERY ·  hopefully ·  nicely  *(init:  but · but · _but ·  But ·  virtue)*
- `query R`: vest ·  neighbourhood ·  comm · ê · ay · he · yn ·  fibre  *(init: te · tes · thead ·  guys · htub)*
- `query R_z`:  comm · ê ·  Comm ·  neighbourhood · 物 · -too · vest ·  cos  *(init: te · thead ·  rendez ·  tack ·  guys)*

**Top keys:**

-  apply to you and calculate:⏎⏎*You must have⟪ javascript⟫ enabled on
-  well as today’s operation.’⏎⏎Walking while checking the⟪ map⟫ for ten
-  or pacification in this context is that normally our⟪ mind⟫ is like
-  we know, that it isn't any almighty⟪ spirit⟫ ⏎     
-  end of each instar, a small amount of⟪ silk⟫ is placed
-  a person who directs, guide and teaches the necessary⟪ habits⟫ for winning
-  victim of overfitting if you search for minor⟪ variables⟫ like this
-  context (e.g., localized vs. multist⟪ate⟫ clusters).

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.88, h13)
- Minimum deposit⏎only $10⏎Minimum⟦ option⟧  →  ⟪Gain⟫ up  (0.82, h13)
- Salivary Stones⏎⏎Salivary⟦ stones⟧  →  ⟪Select⟫ Page  (0.73, h13)
-  care, but no warranty, express or⟦ implied⟧  →  ⟪Learn⟫ About  (0.66, h13)
- una female sjh.JPG⏎Scientific⟦ classification⟧  →  ⟪Act⟫ias  (0.66, h13)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.80, h13)

#### L4 kv6 c45 (head h13) — work 0.048, rate 0.138 | cos(k, init)=0.21, cos(q, init)=0.47, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  This · This ·  It · Our ·  Our · It ·  The ·  the  *(init: ...">\n ·  the · ,),\n · __))\n ·  ""))\n)*
- `key S_z`: }', · Skip ·  Be · "s · "\', · `s ·  s ·  and  *(init:  the ·  The · the · The ·  THE)*
- `key R`: oooooooo · OTO · apro ·  future · finite · ansi · agine · \ufeff\n  *(init:  faces · ses ·  beginning · _faces ·  spelling)*
- `key R_z`:  dai · plist ·  an · FileInfo · PERT · finite ·  knee ·  ano  *(init:  beginning ·  faces · __, · _faces ·  spelling)*
- `query S`:  humanity ·  objectively ·  wisely ·  hope ·  hum ·  supposedly ·  progressing ·  efficiently  *(init: perhaps ·  anywhere ·  nowhere ·  wholly ·  pertaining)*
- `query S_z`:  responded ·  humanity ·  objectively ·  hum ·  wisely ·  efficiently ·  pressured ·  devoid  *(init:  semi · \tthe · perhaps · 外 ·  most)*
- `query R`: ... · -rich ·  rich · ..."\n\n ·  complex · lessly · cedes ·  #  *(init: \n ·  latest · ... ·  we ·  office)*
- `query R_z`: ... ·  rich · -rich · .... · ...... · --- ·  complex · --  *(init:  we · \n · ... · ...... ·  latest)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  S. Truman extended recognition to the new state.⟪ This⟫ act marked
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  benign hyperplasia of the breasts in men.⟪ This⟫ is not
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  concerned, especially if it comes easy and fast.⏎⏎⟪This⟫ is not
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.88, h13)
-  meals. The size and number, as⟦ well⟧  →  ⟪Select⟫ Page  (0.72, h13)
- 1000⏎up to 92%⏎⟦Minimum⟧  →  ⟪Gain⟫ up  (0.74, h13)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.80, h13)
-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.78, h13)
- , TX -- (SBWIRE)⟦ --⟧  →  ⟪Crow⟫dfunding  (0.71, h13)

#### L4 kv6 c25 (head h13) — work 0.025, rate 0.147 | cos(k, init)=0.48, cos(q, init)=0.81, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`: /'. · !. · >". · ”。 · ."). · .). ·  (). · .]  *(init: .). · ”。 · ++. ·  //. ·  }.)*
- `key S_z`: !. · (). · 。 · $. ·  (). · . ·  . · ”.  *(init:  }. · .). ·  //. · 。 ·  {}.)*
- `key R`: \xa0\xa0\xa0 · rei · ót · REA · erte · que · \xa0\xa0 ·  Enough  *(init: icine ·  Rather ·  Even · azine ·  Naturally)*
- `key R_z`:  It · que · 还 · ót ·  Because ·  Naturally · omer ·  Even  *(init:  Even ·  It ·  Rather ·  Naturally · icine)*
- `query S`:  Now · ();\n\n\n ·  Therefore ·  therefore ·  anymore · 28 · \r\n\r\n\r\n · Therefore  *(init:  recently ·  anymore · ");\n\n ·  seemed ·  therefore)*
- `query S_z`:  Now · \tstr · Now · _To ·  instead ·  smoother ·  Trinity ·  Therefore  *(init: infinity ·  ones ·  since · —which · .prototype)*
- `query R`: UCT ·  Paper ·  —\n\n · otta · .har · HIR ·  concess · kus  *(init: reas ·  Paper · Paper ·  “… ·  —\n\n)*
- `query R_z`:  Paper · Paper · UCT ·  agrees · Checkout ·  okay ·  wish ·  Okay  *(init: Paper ·  Paper ·  paper · _paper · Checkout)*

**Top keys:**

-  etc.. Distortion of this balance is detrimental⟪.⟫ For example
-  we have, this is the only one truly enjoyable⟪.⟫ It is
-  retailer whose nation’s headquarters were located from Guillermo⟪.⟫ With the
-  a benign hyperplasia of the breasts in men⟪.⟫ This is
-  value for tax or succession planning or an estate freeze⟪.⏎⏎⟫Determining
-  different.Understanding a situation comes to us first⟪.⟫ After that
-  the look on Pandora, which is a music app⟪.⟫ Martell
-  regarding molecular profiling as an epidemiologic tool (1⟪).⟫ First,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  well and not create false expectations through it⟦.⟧  →   it while working towards your goal⟪.⟫ Your  (0.10, h12)
-  - which might just have been the case⟦.⟧  →   instantly appeared embarrassed at the welcome⟪.⟫ D  (0.18, h12)
-  there can be as many as three generations⟦.⟧  →   approximately nine to eleven weeks later⟪.⟫ In  (0.23, h12)
-  know that he WORSHIPS it⟦.⟧  →  ICTED TO ⏎      IT⟪.⟫ YES  (0.14, h12)
-  the transits to your Moon and Venus⟦.⟧  →  its to your Moon and Venus⟪.⟫ Exactly  (0.21, h12)
-  contents of the data structure that it protects⟦.⟧  →   the data structure that it protects⟪.⟫ The  (0.28, h12)

#### L4 kv6 c61 (head h12) — work 0.022, rate 0.117 | cos(k, init)=0.21, cos(q, init)=0.05, cos(k, q)=+0.55

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe ·  the ·  THE · nThe ·  The · _the · -the · the  *(init:  securing ·  located ·  technology ·  raw ·  secured)*
- `key S_z`:  it · it · ’s · they · 's ·  they ·  them ·  its  *(init:  securing ·  secured ·  located · secure ·  accessed)*
- `key R`:  way ·  latest ·  slightest ·  general ·  fullest ·  preliminary ·  newest ·  final  *(init: eing · ek · urally · ypes · ele)*
- `key R_z`:  most ·  fullest ·  way ·  highest ·  ground ·  heart · egrated ·  latest  *(init: ek · eing ·  hold ·  wire ·  quint)*
- `query S`:  mainly · \tthe ·  nice ·  nevertheless ·  meticulous ·  sparkle ·  very ·  comfortable  *(init: ethe · Te · .The · .te ·  Te)*
- `query S_z`: \tthe · ,the ·  some ·  pertinent ·  nevertheless ·  mainly ·  much ·  the  *(init: the · ethe ·  the · The · chte)*
- `query R`:  real · zung · vous · zzo · empo ·  saturated ·  switched ·  full  *(init: eding · eded · ede · eing · cht)*
- `query R_z`:  real · ptron · zung · vous ·  ongoing ·  upgrading ·  switched ·  saturated  *(init: eding · eded · ede · cht · ECH)*

**Top keys:**

-  binaryoptions brokers org Peters and Ploog on⟪ the⟫ social behavior
- SN's Sportscentre last night during a feature on⟪ the⟫ Canadian under
-  have not come across a song that IS tied to⟪ the⟫ series and
-  See map.⏎⏎Life cycle[edit]⏎⏎Based on⟪ the⟫ climate in
-  December, we saw over 500 million customers of⟪ the⟫ Marriot
-  and then it happened". ⏎⏎Two guys from⟪ the⟫ Dallas area
-  end.[1] Samatha is a subset of⟪ the⟫ broader family
- Afterwards, I return home, passing by⟪ the⟫ crowds of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  shi, and in the case of⟦ the⟧  →  atha. In the case of⟪ the⟫ Tibetan  (0.33, h12)
- ; the posterior zone is referred to as⟦ the⟧  →   ante- rior zone is⟪ the⟫ som  (0.38, h12)
-  I enjoyed the book, but I enjoyed⟦ the⟧  →  If I Stay. I enjoyed⟪ the⟫ book  (0.39, h12)
-  physiology to the gland. Direct treatment of⟦ the⟧  →  .⏎⏎Definitive treatment of⟪ the⟫ stones  (0.17, h12)
-  characters, and there's just enough in⟦ the⟧  →   didn't need to be in⟪ the⟫ book  (0.24, h12)
-  for a stadium nor favorable tax treatment for⟦ the⟧  →  -so-recent) lawsuit against⟪ the⟫ Seattle  (0.09, h12)

### L4 kv7

#### L4 kv7 c26 (head h14) — work 0.029, rate 0.148 | cos(k, init)=0.45, cos(q, init)=0.76, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`: ”.\n\n · .\r\n\r\n · !”\n\n · !"\n\n · 。” · `.\n\n · :") · ".\n\n  *(init:  attacked ·  equation · cite ·  emotions · DataType)*
- `key S_z`: $$ · ?” · !” · ". · .” · ”. · ." · .\n\n  *(init: cite · .</ · !</ · .fromString · DataType)*
- `key R`: reas · SITE · lt · redo · KeyType · shore · OTO · REW  *(init: .\n\n · :\n\n ·  About · ;\n\n · lator)*
- `key R_z`: SITE · KeyType · 85 · lt · shore · "]],\n ·  disappointed · ///\n\n  *(init: .\n\n ·  About · (\n\n · ,\n\n · ----------\n\n)*
- `query S`: !!!!! · \t\t\n\t\t\n · %! ·  """. · %'\n ·  ();\n · !!!! · !!!\n  *(init: “. · %). · .". · ”. ·  {}'.)*
- `query S_z`: !!!!! · %! ·  """. · %'\n ·  ";\n · .. ·  ';\n ·  ();\n  *(init: ”. · “. · %). · `). · ’.)*
- `query R`: \xa0 · \xa0\xa0 · xit ·  However · ueil · UCT ·  commissions · \xa0\xa0\xa0  *(init: \xa0 · :\n\n · \xa0\xa0 ·  :\n\n · \xa0\xa0\xa0)*
- `query R_z`:  However ·  It ·  commissions · However ·  The · although · .it · ueil  *(init:  However · :\n\n ·  "." · ：\n\n ·  The)*

**Top keys:**

-  not worth it, simply to make a better cocktail⟪.⏎⏎⟫Cock
-  and told them to admire the "beautiful black bodies⟪."⏎⏎⟫Yeah,
-  the central means by which totalitarian regimes control their populace⟪.⏎⏎⟫To do
-  or readers’ needs such that an association is established⟪.⏎⏎⟫The style
-  so you can make an informed decision about your build⟪.⏎⏎⟫9 
-  deal with the poor should always be through private charity⟪.⏎⏎⟫However,
-  health, however, can cause serious complexes in males⟪.⏎⏎⟫deca
-  TV works. It's what we're used to⟪."⏎⏎⟫The Mart

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  costs while significantly increasing the amount of production⟦.⟧  →   able to save his furniture business⟪.⏎⏎⟫Gu  (0.21, h14)
-  do, and no harmful changes is determined⟦.⟧  →  ia will find on its own⟪.⏎⏎⟫In  (0.15, h14)
-  the manner in which it used to be⟦.⟧  →   for the materials that you need⟪.⏎⏎⟫House  (0.39, h14)
-  what to expect from the astrological influence⟦.⟧  →   greater disruptive the Uranus transit⟪.⏎⏎⟫Some  (0.29, h14)
-  browsing of users by the main search engines⟦.⟧  →   change unless specific conditions are met⟪.⏎⏎⟫Bl  (0.18, h14)
-  well and not create false expectations through it⟦.⟧  →   strong and receptive to your content⟪.⏎⏎⟫As  (0.16, h14)

#### L4 kv7 c95 (head h14) — work 0.020, rate 0.134 | cos(k, init)=0.27, cos(q, init)=0.72, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`: :The · .The ·  THE · >The · THE ·  This · This ·  The  *(init: ]'). · ").\n · )).\n · ')]\n · ')])\n)*
- `key S_z`: :// ·  Mo ·  Under · ::\n\n ·  Previously · .To · .Other · Other  *(init: tbody · ]'). · '). ·  ==== · resse)*
- `key R`: oretical ·  humble · bb ·  Prel ·  conscient ·  hereby · clas ·  preliminary  *(init: installer · #. · oms ·  fierc · bird)*
- `key R_z`:  conscient · !)\n\n ·  mot ·  humble · !)\n ·  careless ·  emerg ·  Prel  *(init: installer · oms · vision ·  fierc ·  distances)*
- `query S`: 本 ·  TL ·  NC ·  Oman ·  cc ·  VG ·  Posted ·  EP  *(init:  Earlier ·  lately ·  Short ·  \xad ·  arguably)*
- `query S_z`: left ·  TL ·  Posted · ──────── · บ · \\r · 本 ·  ausp  *(init: ──────── ·  \xad · left ·  Earlier ·  Posted)*
- `query R`: thus · oku · terms · vey · formed · /+ · .files ·  nature  *(init: \xa0 · thus ·  thus · : · \n\n)*
- `query R_z`: formed ·  a · .files · terms · thus · /+ · OT ·  this  *(init: thus · : ·  thus · \n\n ·  many)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  new questions for your nominees.⏎So here goes!⏎⏎⟪The⟫ Book Travel
- hi ("concentration") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan term
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  13(3), 520.⏎⏎⟦To⟧  →  ⟪⏎⏎⟫Volume  (0.46, h15)
-  were forced into overhyping him.⏎⏎⟦(S⟧  →   into overhyping him.⏎⏎⟪(S⟫er  (0.65, h15)
- ? Would soy balance me out?⏎no⟦ reactions⟧  →  ⟪S⟫oya  (0.61, h14)
- The Daily Intake Calculators provided on⟦ this⟧  →  ⟪Learn⟫ About  (0.35, h15)
- le Leaf Hell⏎⏎12,202pages⟦ on⟧  →  ⟪Arm⟫chair  (0.56, h15)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.63, h14)

#### L4 kv7 c62 (head h15) — work 0.018, rate 0.158 | cos(k, init)=0.33, cos(q, init)=0.52, cos(k, q)=+0.64

**Lens reads (trained; init in parentheses):**

- `key S`: /***************************************************************************\n · ....\n\n · "}\n\n · .]\n\n · 。。 · .’\n\n · /favicon · '\n\n\n  *(init: ández · fdb · .getHost · uft · avras)*
- `key S_z`: /favicon · /***************************************************************************\n · oggler · PageIndex · itere · mdir · aleb · 。。  *(init: fdb · darwin · .getHost ·  krist · artifact)*
- `key R`: etten · oga · fusc ·  Sug ·   \n\n\n · semble · ogi · LBL  *(init:  ^\n · tte · rias · atile · iej)*
- `key R_z`:  Kot · fusc · .ml · 68 · 676 ·  Rosen ·  Han ·  adb  *(init:  *\n · ++\n · \n\t\t\t\t\n ·  *)\n ·  ^\n)*
- `query S`: (or · 。( · (This · itere · 。\n · ."\r\n · !'\n · .And  *(init:  :)\n ·  😉\n\n · ....\n ·  ;)\n\n ·  :)\n\n)*
- `query S_z`: .</ · itere · (optional ·  š · Contrib · (This · ymes · (or  *(init:  :)\n · #\n · ...\n ·  ***\n ·  #\n)*
- `query R`: sett ·  Else · /gen ·  Earlier ·  ]) · ?)\n · PLL · itic  *(init:  #: · oS · *: · HS ·  Posting)*
- `query R_z`:  ]) · /gen ·  imagined ·  Pfizer · Bed · Subscribe · Arena ·  Else  *(init: .: · figure · stitutions · luent · /feed)*

**Top keys:**

- ⏎⏎⏎  • Nichole (DirrtyH⟪)⏎⟫    
- The Biggest Stories Of The Week (August 3⟪,⟫ 201
-  called out in each section of the article.⟪ I⟫ definitely do
- 14.0⏎    • Component/s: None⟪⏎⟫    •
-  you get both. Lucky you. (edit:⟪ I⟫ failed you
-  Cherubim⏎Translated by: Aoitens⟪hi⟫⏎⏎«
- : Shiritsu Ebisu Chuugaku — solar⟪blade⟫ @ 
-  the OHL for the next two seasons.⏎⏎(⟪Now⟫, to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  variables like this. –  chris⟦ay⟧  →   variables like this. – ⟪ ch⟫ris  (0.39, h14)
-  exhausting and a little disappointing.⏎⏎  •⟦ Melissa⟧  →  ⏎⏎  • Tatiana⏎⟪   ⟫   (0.15, h15)
- itsu Ebisu Chuugaku — solar⟦blade⟧  →  isu Chuugaku — solar⟪blade⟫ @  (0.50, h15)
-  an "LAN IP Address" – ⟦ Matt⟧  →   the 2-minute tour ×⟪⏎⏎⟫I  (0.08, h14)
-  mother, Claire (Marie Gign⟦ac⟧  →   Claire (Marie Gign⟪ac⟫),  (0.11, h15)
-  you, Indian Idol!⏎⏎⏎megan said⟦...⏎⏎⟧  →   Indian Idol!⏎⏎⏎megan said⟪...⏎⏎⟫i  (0.55, h14)

#### L4 kv7 c72 (head h15) — work 0.016, rate 0.187 | cos(k, init)=0.56, cos(q, init)=0.79, cos(k, q)=+0.77

**Lens reads (trained; init in parentheses):**

- `key S`: ：“ · "If · “We · “I · "Our · “If · “Our · "Just  *(init: “We · "Our · "We · “Our · "These)*
- `key S_z`: ：“ · “When · "label · “For · "Just · +=" · “If · "After  *(init: “We · "Our · “Our · "We · ：“)*
- `key R`: ..."\n · "\n ·  ..."\n · ”\n ·  [' ·  … ·  [. ·  […]  *(init: ..."\n ·  ..."\n · ."\\ · …”\n\n · "\n)*
- `key R_z`: .. · ..."\n · "\n ·  [' · ."\n ·  [ ·  [. ·  ..  *(init: ..."\n · ."\\ ·  [. ·  … · …”\n\n)*
- `query S`: ：“ · "If · “There · “She · “If · "Our · “We · “This  *(init: ：“ · “Our · "Our · “We · “I)*
- `query S_z`: ：“ · “There · "Just · "There · “She · "Now · “When · “They  *(init: ：“ · “There · “That · “We · "Now)*
- `query R`: ?"\n · "\n · ..."\n · ”\n · ."\n · ;"\n ·  ..."\n · .”\n  *(init: ."\n · ..."\n · "\n · ?"\n · .”\n)*
- `query R_z`: ?"\n · "\n · ."\n · ..."\n · ;"\n · ”\n · }"\n · .”\n  *(init: ."\n · ..."\n · "\n · ?"\n · .”\n)*

**Top keys:**

-  and analyzed its methods. “Hitler’s dictatorship⟪,”⟫ he said
-  pore complex biogenesis in S. cerevisiae⟪.⟫ eL
-  were with you, we gave you this rule:⟪ '⟫The one
-  it was stated that “eating raw eggs could lead⟪ to⟫ serious illness
-  is not really to determine “whether such isolates⟪ are⟫ truly related
-  Removes unsustainable quantities of water from rivers or ground sources⟪.⟫ 2
- 6 Schattner, A (1994)⟪ L⟫ymphok
-  expressed concern that "at this rate he's going⟪ to⟫ become the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Hitler’s dictatorship,” he said,⟦ “⟧  →  . “Hitler’s dictatorship⟪,”⟫ he  (0.18, h15)
-  immediately accused the US of starting “the⟦ largest⟧  →   the US of starting “the⟪ largest⟫ trade  (0.60, h15)
-  you, we gave you this rule:⟦ '⟧  →   we gave you this rule:⟪ '⟫The  (0.40, h15)
-  • Show author(s) (2022⟦).⟧  →   in S. cerevisiae⟪.⟫ e  (0.64, h15)
-  from rivers or ground sources. 2⟦.⟧  →   water from rivers or ground sources⟪.⟫   (0.45, h15)
-  board has already expressed concern that "at⟦ this⟧  →   already expressed concern that "at⟪ this⟫ rate  (0.53, h15)

### L9 kv0

#### L9 kv0 c112 (head h0) — work 0.129, rate 0.004 | cos(k, init)=0.19, cos(q, init)=0.06, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`: STIT · 556 · 558 · 557 · .UTC · SendMessage · ín · 555  *(init: abella · _syn · ９ · 346 · ANTE)*
- `key S_z`: 556 · 558 · 557 · STIT · .async · _pen · .UTC · _pagination  *(init: anno · _wait · _SCAN · _SET ·  paris)*
- `key R`:  the ·  each ·  any ·  against ·  this · rant ·  none · zet  *(init: ugin · abal · pard · ere ·  sub)*
- `key R_z`:  the ·  this ·  each ·  none ·  against · zet ·  these ·  any  *(init:  pige ·  sub · abal · ugin · APIView)*
- `query S`:  freaking ·  abound ·  largely ·  vastly ·  squarely ·  arguably ·  hopefully ·  somehow  *(init:  calm ·  hug ·  scared ·  BIG ·  town)*
- `query S_z`:  sheer ·  footh ·  shimmer ·  squarely ·  staunch ·  frivol ·  abound ·  sincer  *(init:  airs ·  calm ·  belly ·  ima ·  expres)*
- `query R`:  the ·  a ·  up ·  only ·  when ·  just ·  *** ·  over  *(init:  grandma ·  grandmother ·  regional · éri ·  breakup)*
- `query R_z`:  the ·  a ·  up ·  *** ·  just ·  only ·  at ·  when  *(init:  grandma ·  strike ·  strikes ·  weather ·  struck)*

**Top keys:**

-  socially conscious, running a school for impoverished kids in⟪ India⟫.⏎⏎Martin
-  far more lax with their standards. Whatâ€™⟪'⟫ great is
-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  a day. Not all caffeinated of course.⏎⏎⟪nothing⟫ like a
- ier's problems, and that could mean a position⟪ change⟫ to left
-  for more than a couple of days at a time⟪.⏎⏎⟫On average
-  struggle to find jobs and some may even become unemployed⟪.F⟫armers
-  to pick:⏎⏎  1. For the love⟪ of⟫ peat

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  cerevisiae. eLIFE.⟦ ⟧  →  ⟪•⟫ E  (0.78, h0)
-  Emerg Infect Dis. 2007⟦;⟧  →  ⟪⏎⏎⟫Volume  (0.81, h1)
- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.89, h0)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  ⟪Crow⟫dfunding  (0.94, h1)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.94, h0)
- ⏎Add New Page⏎⏎Ad blocker interference⟦ detected⟧  →  ⟪Arm⟫chair  (0.85, h0)

#### L9 kv0 c92 (head h1) — work 0.053, rate 0.121 | cos(k, init)=0.33, cos(q, init)=0.66, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`: .There · .What ·  says · .That ·  etc ·  Many · !!! ·  Showing  *(init:  meticulously ·  seemingly ·  understandably ·  burgeoning ·  overarching)*
- `key S_z`: .png · .What · .There · ???? · .shtml · します · .That ·  Showing  *(init:  kinetic ·  seismic ·  overturned ·  longitudinal ·  tqdm)*
- `key R`: WARDS · uzu · aps ·  Dawson · apo · jo · .scal · éri  *(init:  Independ · hap ·  —\n\n ·  :\n\n\n\n · —\n\n)*
- `key R_z`:  Dawson · 'class · _scal · WARDS · con · aps · .scal ·  adhere  *(init:  Therefore ·  Independ ·  :\n\n\n\n · —\n\n ·  Thus)*
- `query S`:  understandably ·  hopefully ·  admittedly ·  thankfully ·  arguably ·  largely ·  supposedly ·  ironically  *(init:  understandably ·  underway ·  overwhelmingly ·  onslaught ·  problematic)*
- `query S_z`:  admittedly ·  understandably ·  thankfully ·  decidedly ·  frankly ·  supposedly ·  ironically ·  arguably  *(init:  underway ·  meticulously ·  doorstep ·  exceptionally ·  unequiv)*
- `query R`: :\n\n · . · ):\n\n · .\n\n · .\\ · :\r\n\r\n · ：\n\n · .[  *(init: . · :\n\n · :\n ·  ** · .\n\n)*
- `query R_z`: . · :\n\n · .\n\n · ):\n\n · .\\ · .[ · ：\n\n · .)\n\n  *(init: . · :\n\n · .The · .\\ · .\n\n)*

**Top keys:**

-  need to convert your energy to use regular appliances⟪⏎⏎⟫Like I
-  form of sacred offering at temples adorned with erotic sculptures⟪.⏎⟫Rit
-  means not letting mismatched socks get in the way⟪.⏎⏎⟫Wearing
-  favorite videos, then share those videos with their friends⟪.⏎⏎⟫"It's
-  raw eggs could lead to serious illness from salmonella⟪.”⟫ The FDA
-  spontaneously within a period only 2-3 years⟪;⏎⏎⟫Gyn
-  hinting at the joys of a Christmas to come⟪?⏎⏎⏎⟫Of course
-  the central means by which totalitarian regimes control their populace⟪.⏎⏎⟫To do

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  minimize your tax liability before a sale.⏎⏎⟦2⟧  →  iffering expectations can cause conflict⟪⏎⏎⟫It  (0.97, h1)
-  "justice vs. charity" argument.⏎⏎⟦2⟧  →  , John 12:8⟪⏎⏎⟫These  (0.50, h1)
-  how to earn cryptocurrencies, firewood.⏎⏎⏎⟦2⟧  →   is a cryptocurrency? And blockchain⟪?⏎⏎⟫The  (0.72, h1)
-  A similar headache is also common if you⟦ don⟧  →   exercise may help to prevent headaches⟪.⏎⟫It  (0.17, h1)
- Private Actors, Who Can Do Whatever They⟦ Want⟧  →   This Mean Free Speech is Dead⟪?⏎⏎⟫Yes  (0.39, h1)
- , I can’t help but enjoy it⟦ nonetheless⟧  →  ella” by a long shot⟪.⏎⏎⟫2  (0.35, h1)

#### L9 kv0 c39 (head h0) — work 0.038, rate 0.114 | cos(k, init)=0.17, cos(q, init)=0.39, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · THE ·  crimson · —the · (the ·  sevent ·  Third · -The  *(init: STATE · CHAR ·  succinct · CENTER · NASDAQ)*
- `key S_z`: _DEFAULT ·  Seventh · 稍 · .EX · _OTHER ·  Quart ·  dah ·  Quick  *(init: CENTER · NASDAQ · EXPORT · NYSE · .manual)*
- `key R`: oretical ·  prevailing ·  outset · inos · prung · ammo · thin ·  Nationwide  *(init: ’S · MARK · ients · ’s · alan)*
- `key R_z`:  prevailing ·  slic · inos ·  outset ·  Rabbit · Slim · prung ·  Compact  *(init: MARK · _Set ·  Alias ·  not · ’S)*
- `query S`:  hopefully ·  squarely ·  wildly ·  largely ·  vastly ·  abound ·  thankfully ·  desperately  *(init:  freaking ·  goofy ·  gorgeous ·  beautiful ·  understandably)*
- `query S_z`:  squarely ·  sheer · -esque ·  wildly ·  quaint ·  lingering ·  eclectic ·  sizable  *(init:  \u200b\u200b ·  gorgeous ·  smash ·  goofy ·  ridiculous)*
- `query R`:  switches ·  a ·  sat · aret ·  entirely · ivet ·  either · \n\n  *(init:  pic ·  Franz · ico ·  systems ·  shy)*
- `query R_z`:  a ·  sat ·  switches ·  entirely · ivet · aret ·  completely ·  Russian  *(init:  Franz ·  Cav · Normalize ·  firearms ·  Gaussian)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  to ensure an increase in value or economic efficiency for⟪ the⟫ company.
-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
-  and open data, which brought value and purpose to⟪ the⟫ data—
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
- ', as I don't see how PHP fits into⟪ the⟫ equation.⏎⏎
-  leader, a person who directs, guide and teaches⟪ the⟫ necessary habits

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 3):520. doi:10.⟦320⟧  →  ⟪⏎⏎⟫Volume  (0.77, h1)
- ogenesis in S. cerevisiae.⟦ e⟧  →  ⟪•⟫ E  (0.83, h1)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  ⟪Crow⟫dfunding  (0.92, h0)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.93, h0)
- 0⏎up to 92%⏎Minimum⟦ deposit⟧  →  ⟪Gain⟫ up  (0.84, h0)
-  the community.⏎⏎The American Heritage Dictionary of⟦ the⟧  →  ⟪Why⟫ “  (0.62, h0)

#### L9 kv0 c99 (head h1) — work 0.017, rate 0.156 | cos(k, init)=0.11, cos(q, init)=0.42, cos(k, q)=+0.65

**Lens reads (trained; init in parentheses):**

- `key S`: ?\n\n\n\n\n\n · "}\n\n ·  />\n\n · ***\n\n · \n\n\n\n\n\n\n · )\n\n\n\n\n · }\n\n\n\n · })\n\n  *(init: ...">\n · ?\n\n\n\n · ]\n\n\n\n · )\n\n\n\n · ...\n\n\n\n\n\n)*
- `key S_z`: ORTH · esta · hdl · YLE · ETA · ibli ·  UPDATED · ITIONAL  *(init: }}{{ · >>\n · \xa0\n · ailability · Saga)*
- `key R`: ：\n\n · ():\n\n · ):\n\n ·  :\n\n · :\n\n · ]:\n\n ·  ):\n\n · :\n\n\n  *(init: OUNCE · -footer · ţ ·  PURE ·  Pure)*
- `key R_z`: ):\n\n · ：\n\n · ():\n\n · ]:\n\n ·  :\n\n ·  ):\n\n · ']:\n · ()):\n  *(init: OUNCE ·  PURE · -footer · ainty ·  پ)*
- `query S`: ###\n\n · \n\n\n\n\n\n\n\n\n · }))\n\n · ETA · ?!\n\n · ))))\n\n · )))\n\n ·  wishlist  *(init:  !\n ·  ...\r\n · \n\n\n\n\n\n\n\n\n · ~\n\n · :)\n)*
- `query S_z`: ETA ·  wishlist · iej · ISED · ICY · PageIndex · IDER · \n\n\n\n\n\n\n\n\n  *(init:  ...\r\n ·  » · [:]\n ·  ""\n · /pm)*
- `query R`: ：\n\n · ():\n\n · :\n\n ·  :\n\n · ):\n\n · ']):\n · ：\n · :\r\n\r\n  *(init:  permalink · <![ · \n\n\n ·  ()\n ·  <![)*
- `query R_z`: ：\n\n · ():\n\n ·  :\n\n · ：\n · ']):\n · ):\n\n ·  -\n\n · :\n\n  *(init: [src ·  ()\n ·  · ·  ✔ · \n\n\n)*

**Top keys:**

-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
- Thanks lovelies!⏎⏎⏎Saturday, November 8⟪,⟫ 201
- cherichia coli Cluster Evaluation⏎⏎Cite This⟪ Article⟫⏎⏎⏎Highlight
-  Flamin’ Groovies⏎⏎⏎⏎In my last blog⟪ post⟫ I argued
-  future, though. Let's talk about the recent⟪ past⟫.⏎⏎So
-  Answers 9⏎⏎up vote 2 down vote⟪ accepted⟫⏎⏎Your
- FRFI 211 October / November 2009⟪⏎⏎⟫Expelled
- Hadoop Common'⏎  1. Hadoop⟪ Common⟫⏎ 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  find more options.⏎⏎share¦improve⟦ this⟧  →  .⏎⏎share¦improve this⟪ question⟫⏎⏎  (0.42, h1)
-  at what frequency.⏎⏎share¦improve⟦ this⟧  →   the 2-minute tour ×⟪⏎⏎⟫In  (0.20, h1)
-  a production server.)⏎⏎share¦improve⟦ this⟧  →  !!⏎⏎share¦improve this⟪ question⟫⏎⏎  (0.28, h1)
-  each element of the business has. Sports⟦,⟧  →   of the business has. Sports⟪,⟫ shooters  (0.41, h1)
-  of Presearch.⏎⏎But first, and⟦ not⟧  →   really useful).⏎⏎I come to⟪ talk⟫ about  (0.11, h1)
- apanee has, huh?)⏎⏎While we⟦'re⟧  →   totally torture the hockey/pop music⟪ analogy⟫,  (0.14, h1)

### L9 kv1

#### L9 kv1 c84 (head h3) — work 0.052, rate 0.009 | cos(k, init)=0.19, cos(q, init)=0.13, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`: 556 · 558 · STIT · ５ · 557 ·  Gand · ín · 177  *(init:  City ·  CEO · 01 ·  Element ·  Being)*
- `key S_z`: 556 · 558 ·  bfd · 708 · ül · 989 · 569 · 557  *(init:  City · AIT · .AI ·  allocator ·  ITEM)*
- `key R`:  the ·  such ·  this ·  any ·  enough · otch ·  another ·  their  *(init:  senses · ikt ·  chief · aru ·  Badge)*
- `key R_z`:  the ·  this ·  Frau ·  such ·  any ·  enough · -the ·  a  *(init:  Badge ·  senses · ikt · slick · Alpha)*
- `query S`:  arguably ·  largely ·  ostensibly ·  supposedly ·  presumably ·  undoubtedly ·  vastly ·  understandably  *(init:  hopefully ·  roadmap ·  Anyway ·  inevitably ·  Idea)*
- `query S_z`:  ostensibly ·  presumably ·  arguably ·  undoubtedly ·  supposedly · /xhtml ·  fundament ·  reportedly  *(init: keit ·  Anyway ·  Idea ·  sorte ·  roadmap)*
- `query R`:  to ·  [ · ichten ·  ..."\n ·  above · follow · provided ·  conduct  *(init:  » ·  <![ · epar · enu ·  »\n\n)*
- `query R_z`:  to · provided ·  Ada ·  Oct ·  » · ichten · follow ·  provided  *(init:  » · Figure · enu · HttpClient · .There)*

**Top keys:**

-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  tolerant and kid friendly." Indeed, restaurant operators f⟪nd⟫ing success
-  struggle to find jobs and some may even become unemployed⟪.F⟫armers
-  a better lifetime chance of dying from accidental drowning (⟪1⟫ in 
-  for more than a couple of days at a time⟪.⏎⏎⟫On average
-  relationship between her son and the young woman from developing⟪.⏎⏎⏎⟫One of
-  recent human-induced warming, during the period 199⟪120⟫18,
- 13(3):520. doi:10.⟪320⟫1/e

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  For Download⏎Last checked : 21⟦ Minutes⟧  →  ⟪Read⟫ The  (0.93, h3)
-  luna⏎(Linnaeus,⟦ ⟧  →  ⟪Act⟫ias  (0.93, h3)
- 3):520. doi:10.⟦320⟧  →  ⟪⏎⏎⟫Volume  (0.92, h3)
- . 6 Schattner, A⟦ (⟧  →  ⟪Gain⟫ up  (0.83, h3)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.89, h2)
-  TX -- (SBWIRE) --⟦ ⟧  →  ⟪Crow⟫dfunding  (0.92, h3)

#### L9 kv1 c25 (head h2) — work 0.015, rate 0.191 | cos(k, init)=0.35, cos(q, init)=0.65, cos(k, q)=+0.37

**Lens reads (trained; init in parentheses):**

- `key S`:  Phot · Digital ·  Electricity ·  tamil ·  Cyber ·  cyber ·  americ ·  German  *(init:  agricultural ·  technological ·  biochemical ·  agriculture ·  Agriculture)*
- `key S_z`: Digital · digital · uropean · Virginia ·  Jamie ·  German ·  dna ·  Virginia  *(init:  agricultural · omedical ·  Agriculture ·  biochemical · medical)*
- `key R`: /j · -based ·  and · /pol · /m · /business · /person · /g  *(init: -related · ipa ·  prowess · -any · _modes)*
- `key R_z`: /j · /m · -based · /v · /t · /py · /c · /person  *(init:  prowess · 413 · iculture · -related · _modes)*
- `query S`:  music ·  political ·  science ·  DNA ·  Music ·  journalists ·  scientific · DNA  *(init:  political ·  agricultural · political ·  teaching ·  agriculture)*
- `query S_z`:  music · javascript ·  writing ·  biology · DNA ·  DNA · Music ·  maths  *(init:  biology · javascript ·  teaching ·  chem · political)*
- `query R`: /software · strip · /language · /crypto · istik · ematic ·  Prof · ombat  *(init:  sector ·  specialty ·  specialties · sector · iculture)*
- `query R_z`: Kansas · .SE · ematic · strip · /crypto · /software · /language · Prof  *(init:  sector · iculture · sector ·  SERVICES · Sector)*

**Top keys:**

- . Sorry. Total trash, rubbish, refuse and⟪ hockey⟫ excrement
- ’ve ever been poor, you know that IKEA⟪ wood⟫ is not
- ostasis⏎⏎Each cell must keep millions of⟪ protein⟫ molecules properly
- isco Sour and Whisky Sour are not the only⟪ culinary⟫ creation to
- ⏎⏎1) You'll need to convert your⟪ energy⟫ to use
- kJ).  Many people will require different amounts of⟪ food⟫ energy at
-  to find. Youtube is a search engine, and⟪ video⟫ SEO techniques
- ⏎⏎Tru Def has been on rampage with his⟪ music⟫ career.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  careers generally tank in the center of the⟦ hockey⟧  →   that is meant for vintage-era⟪ hockey⟫.  (0.52, h2)
- ust. It’s not something that a⟦ wood⟧  →  , you know that IKEA⟪ wood⟫ is  (0.67, h2)
- ) You'll need to convert your⟦ energy⟧  →  'll need to convert your⟪ energy⟫ to  (0.73, h2)
-  countries are vibrant democracies whose political and⟦ legal⟧  →   vibrant democracies whose political and⟪ legal⟫ systems  (0.90, h2)
- .⏎⏎(Now, to totally torture the⟦ hockey⟧  →  Now, to totally torture the⟪ hockey⟫/pop  (0.49, h2)
-  range of techniques including bio⟦chemistry⟧  →   techniques including bio⟪chemistry⟫,  (0.90, h2)

#### L9 kv1 c127 (head h2) — work 0.015, rate 0.169 | cos(k, init)=0.38, cos(q, init)=0.56, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`:  artworks ·  corporations ·  corporation · AuthService ·  specifications ·  trajectories · organisms ·  telecommunications  *(init:  amount ·  type ·  amounts ·  colour ·  Type)*
- `key S_z`: AuthService · -version · _funcs ·  artworks · DataService · Cols ·  configs ·  beverages  *(init:  Type · /type · -type ·  Amount · _bit)*
- `key R`: (s · (es · /method ·  of · course · -of · -design · [s  *(init: course · robe · paths · /location ·  thereof)*
- `key R_z`: (s · (es · /method ·  of · course · maker · stress · makers  *(init: course · /location · robe · hy · paths)*
- `query S`:  device ·  devices ·  Device ·  method · Devices ·  programmes ·  approaches ·  procedure  *(init:  technique ·  technology ·  technologies ·  techniques ·  methods)*
- `query S_z`:  device · Devices ·  DEVICE ·  Device ·  method ·  devices ·  vessels ·  approaches  *(init:  methods · 方式 ·  method ·  Ways · Versions)*
- `query R`:  like · /method · /platform · lain · ifter · lan ·  Like · iece  *(init:  of · -of ·  describing ·  descriptions ·  described)*
- `query R_z`:  like · /method · /platform · 此 ·  Like · lan · ifter · lain  *(init:  of · -of ·  describing ·  described ·  that)*

**Top keys:**

-  the namenode log. The namenode⟪ machine⟫ has 
-  in touch with the police.⏎⏎You see a suspicious⟪ character⟫ walking across
-  to struggle to plug in a few important ⟪items⟫ like my
-  first double A-side, I was curious how this⟪ track⟫ would do
-  for the US air force and army. South American⟪ states⟫ immediately called
-  and shareholder revolt. There are still gaps and attack⟪ vectors⟫ continue to
-  easy and fast.⏎⏎This is not another of those⟪ posts⟫ that you
-  is reddish and swollen.⏎⏎Diagnosis of the⟪ condition⟫ is made

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  want to remote into.⏎⏎An even less⟦ secure⟧  →   the network.⏎⏎A less secure⟪ option⟫ would  (0.80, h3)
-  already been wishing for or perhaps an unw⟦elcome⟧  →   your Venus is really a welcome⟪ experience⟫ that  (0.77, h3)
-  Harry S. Truman extended recognition to the⟦ new⟧  →   Truman extended recognition to the new⟪ state⟫,  (0.86, h3)
-  visual delusion, combined with an⟦ auditory⟧  →   the morning by a visual del⟪usion⟫,  (0.84, h3)
-  you why Indian Idol is becoming such a⟦ compelling⟧  →   4 is such a compelling⟪ show⟫⏎⏎  (0.85, h3)
-  the league will transform them into quasi-government⟦al⟧  →   NBA were a quasi-governmental⟪ agency⟫.  (0.19, h3)

#### L9 kv1 c6 (head h2) — work 0.014, rate 0.171 | cos(k, init)=0.34, cos(q, init)=0.56, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  Jaguar ·  ruby ·  SIP ·  Wak ·  UAV · Ruby ·  jac ·  Quran  *(init:  Ou ·  Buccane ·  ISIL · .Plugin · _OID)*
- `key S_z`:  Wak ·  panda ·  Boris ·  Jaguar ·  WAV ·  Aur ·  HPV ·  SOS  *(init:  Bei ·  ISIL ·  Coff ·  Asus ·  MQ)*
- `key R`: ’ · ' ·  himself · /N · ’s ·  themselves · -induced · (es  *(init: ’S · ’s · atts · enc ·  Half)*
- `key R_z`: -bot · lider · =N ·  Hassan · ’ · ' · -induced · (N  *(init: ’s · ’S · _face ·  sple · enc)*
- `query S`:  shark ·  owl · \tw ·  bald ·  worried ·  wow ·  mir ·  shr  *(init: .He · He ·  He · """\r\n\r\n ·  Him)*
- `query S_z`: .hash · ush ·  owl ·  shook ·  bald · \tw ·  worried ·  mir  *(init: RSA · AAD ·  mö ·  RSA · mans)*
- `query R`: ETA · egov · ington · IMA · pecial ·  Specialists · Ns · ERS  *(init: lyn ·  himself · ingleton ·  anzeigen · ETA)*
- `query R_z`: Ns ·    \t · pecial · ificado ·  onFocus ·  Specialists · IMA · IFIC  *(init: его · ingleton · 。「 · ージ · lyn)*

**Top keys:**

- owered Tiny House⏎⏎Part of the appeal of tiny⟪ houses⟫ is the
-  where Huxley discusses the role and use of⟪ propaganda⟫. Specifically
-  a hundred ways to go crazy and be diagnosed as⟪ schizophren⟫ic.
-  visitors to the nation each year.4 Growth in⟪ tourism⟫, however
-  night. You call the police.⏎⏎We turn to⟪ police⟫ because we
-  and then in forums.⏎⏎I suppose the claim that⟪ Gandhi⟫'s legacy
-  meditation practices.[2]⏎⏎⏎The Tibetan term for sam⟪atha⟫ is shine
- ⏎⏎As 2018 draws to a close,⟪ cybersecurity⟫ breaches continued

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  mass will deform spacetime to form a⟦ black⟧  →  ⏎⏎Black Hole⏎⏎A black⟪ hole⟫ is  (0.55, h3)
- The official theory says that a cryptocurrency is⟦ a⟧  →  .⏎⏎1. What is a⟪ cryptocurrency⟫?  (0.39, h2)
-  lawless behavior? Definition of police:⏎⏎⟦A⟧  →   lawless behavior? Definition of⟪ police⟫:⏎⏎  (0.46, h2)
- ⏎Minimum option price⏎⏎How does binary⟦ options⟧  →   option price⏎⏎How does binary⟪ options⟫ brokers  (0.95, h2)
-  chart can often mean in the event the⟦ Uran⟧  →   were under the influence of a⟪ Uran⟫us  (0.21, h2)
-  below steps.⏎⏎You can use PHP_⟦Im⟧  →  All subfolders) from one⟪ imap⟫ server  (0.36, h2)

### L9 kv2

#### L9 kv2 c120 (head h4) — work 0.327, rate 0.082 | cos(k, init)=0.32, cos(q, init)=0.46, cos(k, q)=-0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  a ·  an ·  they ·  also ·  their ·  his ·  has ·  have  *(init: ilon · ambient ·  elast · illon · loo)*
- `key S_z`:  - ·  with · 了 · () · with ·  – · ” ·  =  *(init:  inve · undle · ilon ·  elast · illon)*
- `key R`:  kind ·  things · tas · ech · compat ·  the · unction ·  slight  *(init: chrift ·  fiance · enal · ech · GLOBALS)*
- `key R_z`:  things · xA ·  comply · ]', · xec ·  slight · compat · epend  *(init:  Axe · _med · chrift ·  fiance · ech)*
- `query S`:  largely ·  abound ·  vastly ·  arguably ·  blatantly ·  squarely ·  radically ·  wildly  *(init:  booth ·  speculate ·  facade ·  abound ·  speculated)*
- `query S_z`:  abound ·  largely ·  squarely ·  omnip ·  frivol ·  openly ·  wholly ·  blatantly  *(init:  slide · .slide · _box ·  cocci ·  shave)*
- `query R`:  that ·  at ·  and · , · ony ·  research · acco ·  flex  *(init: On · ieved ·  directly ·  on ·  On)*
- `query R_z`:  that ·  at ·  and · , · ony ·  flex · -based ·  Ba  *(init: On ·  directly · ieved ·  SB ·  straight)*

**Top keys:**

-  meals. The size and number, as well as⟪,⟫ symptoms of
-  far more lax with their standards. Whatâ€™⟪'⟫ great is
-  close the door behind her.⏎Think. Somebody must⟪’ve⟫ seen the
-  important issues regarding molecular profiling as an epidemiologic tool⟪ (⟫1).
- pees)?⏎⏎⏎⏎⏎⏎A shopkeeper purchased 415 kg⟪.⟫ of price
-  6.’⏎‘You will be briefed on⟪ the⟫ functions of
-  We Go! Rock Lee⏎⏎I’ve reviewed themes⟪ for⟫ NAR
-  queens once copulated with dead horses at religious ceremonies⟪,⟫ where the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-   • Visitor Address⏎    Thorm⟦ø⟧  →  ⟪•⟫ E  (0.98, h4)
-  free 531 530 PART IV H⟦IG⟧  →  ⟪Gain⟫ up  (0.95, h4)
-  about climate change or adapt, said Ana⟦ V⟧  →  ⟪New⟫ Research  (0.93, h4)
-  (2004)⏎⏎by Ronald W.⟦ Gl⟧  →  ⟪201⟫5  (0.98, h4)
-  Lee⏎⏎I’ve reviewed themes for N⟦AR⟧  →  ⟪K⟫ur  (0.94, h4)
- : zhi-gnas). According to⟦ Jam⟧  →  ⟪Psych⟫ology  (0.90, h4)

#### L9 kv2 c118 (head h4) — work 0.084, rate 0.119 | cos(k, init)=0.18, cos(q, init)=0.16, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`: -esque ·  murky ·  onslaught ·  hopefully ·  innovate ·  astounding ·  thankfully ·  mundane  *(init:  regarding ·  aforementioned ·  involving ·  resembling ·  furthermore)*
- `key S_z`: -esque ·  folly ·  disap ·  mogul ·  foes ·  vehement · thouse ·  murky  *(init:  comprising ·  involving ·  Moreover ·  containing ·  omitted)*
- `key R`:  and ·  the ·  to ·  across ·  against · kop · -wise ·  from  *(init: 达 · 無料 ·  susp · rete · reserved)*
- `key R_z`:  to · -wise ·  experts · kop ·  wohl · 97 ·  from ·  the  *(init: 达 · Coach ·  \\" · Reserved · privation)*
- `query S`:  abound ·  chron ·  geared ·  murky ·  burgeoning ·  eer ·  resides ·  usher  *(init:  information ·  indication ·  things ·  Information ·  indicated)*
- `query S_z`:  daar ·  roam ·  zeit ·  shores ·  suede ·  usher ·  razor ·  resides  *(init:  indication ·  indicator ·  indicated ·  informations ·  information)*
- `query R`: , ·  upon · fully ·  on ·  happily · Upon ·  ba ·  and  *(init:  their ·  whether ·  that · aka ·  the)*
- `query R_z`: , ·  upon · Upon ·  ba · fully ·  on ·  just ·  happily  *(init:  whether ·  that · whether ·  the · that)*

**Top keys:**

-  vintage-era hockey. What-the-#@!%⟪#⟫ is prime
- ode throughput impacted becuase of global FSNames⟪ystem⟫ lock⏎⏎⏎⏎
- You must be from God because Your teachings are first⟪-rate⟫"; Jesus
- , for next week's Ivan Hlinka tour⟪ney⟫. (
- pees)?⏎⏎⏎⏎⏎⏎A shopkeeper purchased 415 kg⟪.⟫ of price
-  cut to her on the sidelines. More groan⟪worthy⟫ amusement.
-  as PFGE with additional restriction enzymes) will predict⟪ably⟫ detect additional
- ables you had in your trunk. You get in⟪ touch⟫ with the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- inwater and the solution titrated with⟦ thor⟧  →  ⟪Gain⟫ up  (0.94, h4)
-  recorded in elaborate detail in the kama⟦ sut⟧  →  ⟪Thursday⟫,  (0.92, h4)
-  should slide off like water off a duck⟦'s⟧  →  ⟪Wednesday⟫,  (0.88, h4)
-  to was something from the other book or⟦ v⟧  →  ⟪Read⟫ The  (0.93, h4)
- itian (as appropriate) before changing your⟦ diet⟧  →  ⟪Learn⟫ About  (0.87, h4)
- ⏎Nirvāna · Three⟦ Jew⟧  →  ⟪Psych⟫ology  (0.93, h4)

#### L9 kv2 c55 (head h5) — work 0.038, rate 0.180 | cos(k, init)=0.25, cos(q, init)=0.36, cos(k, q)=-0.01

**Lens reads (trained; init in parentheses):**

- `key S`: izacion · .COL · Visualization · -notification · _Remove · _velocity · notification · Protection  *(init: .master ·  rampant ·  damaging ·  sprawling ·  attainment)*
- `key S_z`: _volume · _compress ·  Hooks · izacion · IMPLEMENT · rror · .priority · .Memory  *(init: .master ·  Charter ·  warped ·  attainment ·  CHANNEL)*
- `key R`: /re · /ex · isse · /ext · /dis · ’ ·  and ·  himself  *(init: ibilit ·  properties · space · iness · 度)*
- `key R_z`: /ext · /re · -c · isse · /ex · -d · /con · /dis  *(init: ibilit ·  properties · properties · iness · Property)*
- `query S`:  thus ·  greatly ·  somewhat ·  ego ·  Self ·  thereby ·  itself ·  wasn  *(init:  greater ·  freaking ·  enormous ·  sheer ·  heightened)*
- `query S_z`:  Self ·  envis ·  thus ·  ego ·  self ·  artic ·  wil · Self  *(init:  greater ·  increased ·  higher · higher ·  diminishing)*
- `query R`: \xa0 ·  com ·  defeat · \xa0\n ·  and ·  put ·  de ·  \xa0  *(init:  assets ·  energy ·  security ·  temperature ·  density)*
- `query R_z`: \xa0 ·  com ·  defeat · -com ·  and ·  put ·  putting ·  augmentation  *(init:  sights ·  assets ·  density ·  defenses ·  proportions)*

**Top keys:**

-  of us who are data custodians, stew⟪ards⟫, and
- ode performance. There are quite a few "Calls⟪ dropped⟫" messages
-  Along with it was a list of top markets for⟪ growth⟫ that you
-  from one imap server to another , without any data⟪ loss⟫.⏎⏎share
-  OHL in terms of being a little overex⟪posed⟫." That
-  an engaging young couple, who happen to have intellectual⟪ disabilities⟫.⏎⏎Gab
-  will always state that the risk of someone getting food⟪ poisoning⟫, or
-  20 minutes respectively. However, there is a⟪ leakage⟫ at the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  that by so doing regional tensions would be⟦ significantly⟧  →  ⟪Ele⟫ven  (0.70, h5)
- 1 Furthermore, we focused on examining the⟦ vari⟧  →  ⟪Gain⟫ up  (0.83, h5)
-  biggest sin is her narrow-mindedness and⟦ over⟧  →  ⟪Review⟫:  (0.61, h5)
- inae.[1] It has a⟦ wings⟧  →  ⟪Act⟫ias  (0.85, h5)
- 1 overall draft choice should slide off like⟦ water⟧  →  ⟪Wednesday⟫,  (0.81, h5)
-  industry (after health care), and directly⟦ or⟧  →  ⟪201⟫5  (0.66, h5)

#### L9 kv2 c1 (head h5) — work 0.023, rate 0.157 | cos(k, init)=0.20, cos(q, init)=0.37, cos(k, q)=-0.05

**Lens reads (trained; init in parentheses):**

- `key S`: )\n\n\n\n · })\n\n\n · ");\n\n\n · ));\n\n\n · )\n\n\n\n\n\n · ')\n\n\n\n · ".\n\n\n\n · /\n\n\n\n  *(init:  the · ')),\n ·  The · )),\r\n · The)*
- `key S_z`: ({\r\n · .TEST · ");\n\n\n · ));\n\n\n · .volume · ',{\n ·  );\n\n\n ·  "))\n  *(init:  the · the ·  The · of ·  arbe)*
- `key R`: [] · apo · iesel · idi ·  Transform · [System · /L · .C  *(init: son · irq · same · CMP ·  same)*
- `key R_z`: [] · apo · iesel · [r · ([] · -A · asil · aphore  *(init: Nd · ,it · —it · son · irq)*
- `query S`:  freaking ·  scary ·  arguably ·  tiny ·  sparkle ·  burgeoning ·  questionable ·  basically  *(init:  invading ·  atop ·  impacting ·  optimizing ·  depleted)*
- `query S_z`:  freaking ·  offending ·  silky ·  acidic ·  sparkling ·  Skinny ·  fragile ·  tiny  *(init:  invading ·  depleted · pleted ·  occupying ·  redefine)*
- `query R`:  cell ·  society · vars ·  laws · \xa0 · ertype ·  device ·  cells  *(init:  their ·  his ·  His ·  the · \tthe)*
- `query R_z`: vars · ertype ·  cell ·  device ·  derives · sd ·  Fif ·  FA  *(init:  the · \tthe · paths · 资源 ·  His)*

**Top keys:**

-  person they look up to". ⏎⏎Tru⟪ Def⟫ has been
- MOL222 Experimental Molecular Biology II⏎⏎M⟪OL⟫200 
-  position as a leader in the furniture market. The⟪ third⟫ potential solution
-  a funky song this one is!  Hobo⟪ Brazil⟫ kind of
-  second not-so-recent) lawsuit against the Seattle⟪ Seahawks⟫.⏎⏎We
-  serves a purpose", we can conclude ⏎      that⟪ N⟫ekro
- , Google+ parent company decided to shut down Google⟪+⟫ entirely.⏎⏎
-  guide and teaches the necessary habits for winning. Brian⟪ Burke⟫ is not

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , mayonnaise, mousse and⟦ m⟧  →  , mayonnaise, m⟪ousse⟫ and  (0.51, h5)
-  me :)⏎7. Did you have a⟦ favorite⟧  →  ⟪This⟫ blog  (0.19, h5)
-  for a stadium nor favorable tax treatment for⟦ the⟧  →  ⟪Skip⟫ to  (0.09, h5)
-  Just the past two weeks alone, Tr⟦u⟧  →   to". ⏎⏎Tru⟪ Def⟫ has  (0.28, h5)
-  and B are two taps which can fill⟦ a⟧  →  ⟪A⟫pt  (0.64, h5)
-  Also, earlier, Google identified a vulnerability⟦ in⟧  →  ⟪Cy⟫ber  (0.16, h5)

### L9 kv3

#### L9 kv3 c83 (head h7) — work 0.029, rate 0.164 | cos(k, init)=0.38, cos(q, init)=0.54, cos(k, q)=-0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  yacht ·  vaccination ·  prostitutes ·  sculptures ·  Colony ·  Quran ·  deportation ·  Motorcycle  *(init:  Transportation ·  telecommunications · )'],\n · """,\n · Transport)*
- `key S_z`:  cigars ·  yacht ·  magician · Mage ·  Motorcycle ·  deportation ·  Shard ·  necklace  *(init: /dom ·  Transportation ·  paginate · -water · ()->)*
- `key R`: -related · -like ·  themselves ·  himself · /fire ·  and · -form · (es  *(init: -related · related ·  related · elry · mers)*
- `key R_z`: -related · /fire · bomb · -making · -like · -form · -dependent · books  *(init: -related · related ·  related · Industry · Ass)*
- `query S`:  hopefully ·  downright ·  rather ·  understandably ·  freaking ·  unsettling ·  quite ·  primarily  *(init:  vastly ·  largely ·  freaking ·  primarily ·  officially)*
- `query S_z`: .parentNode ·  pleasantly ·  Homepage ·  plutôt · 주 ·  Friday ·  weekday ·  Sunday  *(init:  vastly ·  home ·  được ·  civilian · .bootstrapcdn)*
- `query R`:  sext · Â · ADS ·  Â · arte ·  ur ·  â · urchased  *(init:  services · essions ·  physical ·  physically ·  Services)*
- `query R_z`:  sext · ADS · Â ·  Â ·  ur ·  converters ·  quake · Wifi  *(init: Hey · essions ·  services ·  Services ·  SERVICES)*

**Top keys:**

-  Haag and Sons⏎⏎Making a living off of⟪ fishing⟫ seems to
-  a tendency to be more prone to develop tension-type⟪ headaches⟫ more easily
- land⏎Salivary Stones⏎⏎Salivary⟪ stones⟫ are present
-  Guillermo has been producing high quality products, mainly⟪ chairs⟫ and tables
-  to build a team that is meant for vintage-era⟪ hockey⟫. What
-  push their brand "Tru Society" and their⟪ clothing⟫ line "
- ⏎⏎One feature that I really wanted in a standing⟪ desk⟫ is some
-  is to Hilary Duff.⏎⏎The Calgary Kingston⟪ hockey⟫ phenom

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  NC. John Haag has been in⟦ the⟧  →  ⏎⏎Making a living off of⟪ fishing⟫ seems  (0.33, h7)
- , I will recommend using PEAR's⟦ Net⟧  →  All subfolders) from one⟪ imap⟫ server  (0.24, h7)
-  did your loved for reading begin?⏎I⟦'ve⟧  →  . When did your loved for⟪ reading⟫ begin  (0.79, h7)
-  tendency to be more prone to develop tension⟦-type⟧  →   and exercise may help to prevent⟪ headaches⟫.⏎  (0.67, h6)
-  the next teenage wunderkind whom the⟦ Canadian⟧  →   Duff.⏎⏎The Calgary Kingston⟪ hockey⟫ phen  (0.72, h7)
- The people who cry, “Defund⟦ the⟧  →  Why “Defund the⟪ Police⟫”  (0.72, h7)

#### L9 kv3 c92 (head h7) — work 0.020, rate 0.163 | cos(k, init)=0.34, cos(q, init)=0.79, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`: "}\n\n · }\r\n\r\n ·  :)\n\n · \t\n\t\n · }\n\n\n\n · }\n\n\n · !\n\n\n · '\r\n\r\n  *(init: STIT · ullo ·  -*-\n · ambre · ,...\n\n)*
- `key S_z`: ypo ·  artikel · Explore · udos ·  artículo ·  Wiki · notated ·  ""\n\n  *(init: ++++++++++++++++ · lichen · Spe · enne · lab)*
- `key R`:  blog ·  repost ·  moot ·  spoilers · cest ·  Patreon ·  why ·  explanatory  *(init:  here ·  HERE · here · ymph ·  briefly)*
- `key R_z`:  blog ·  moot ·  Patreon ·  préc ·  clarified · _padding ·  Editors ·  elucid  *(init:  here ·  HERE ·  briefly ·  ici · ymph)*
- `query S`: !\n\n\n · )\n\n\n\n\n · })\r\n\r\n · })\n\n\n · }\n\n\n · \n\n\n\n\n\n\n\n · )\n\n\n\n\n\n · ]])\n\n  *(init: )))\r\n · ))\r\n\r\n · ###\n\n · })\r\n\r\n ·  posts)*
- `query S_z`: iej · Contrib ·  artikel · ellt ·  sesame · Content · arih · ----------\n  *(init:  artikel · Welcome ·  COMMENT · OUNCE ·  Contents)*
- `query R`:  explanatory ·  coment ·  Writers · kre · rim ·  blog · Authors ·  Publications  *(init:  Writers ·  blog ·  Blog ·  bookmark · Anal)*
- `query R_z`:  Writers ·  Publications · dae ·  Essays ·  explanatory ·  că · Authors · sitemap  *(init:  Writers ·  blog ·  Blog · Anal · Writes)*

**Top keys:**

-  investment dollars were flowing.⏎⏎Here's part of that⟪ discussion⟫:⏎⏎Q
- feiffer’s text are sections added by the editor⟪ to⟫ define and
-  So you get both. Lucky you. (edit⟪:⟫ I failed
-  through all the nitty gritty, I want to⟪ talk⟫ about some
- 's responses called out in each section of the⟪ article⟫. I
-  These problems, which are beyond the scope of this⟪ guide⟫, include
- FRFI 211 October / November 2009⟪⏎⏎⟫Expelled
- ⏎⏎« Prev Chapter ¦ Main Page⏎⏎Chapter ⟪5⟫: My

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the investment dollars were flowing.⏎⏎Here's⟦ part⟧  →   dollars were flowing.⏎⏎Here's⟪ part⟫ of  (0.32, h6)
- ¦improve this answer⏎I up⟦v⟧  →  prove this answer⏎I up⟪v⟫oted  (0.22, h7)
-  at what frequency.⏎⏎share¦improve⟦ this⟧  →   12:14⏎⏎1⟪ Answer⟫   (0.19, h6)
-  build solar-powered tiny houses, I feel⟦ it⟧  →  , I'm including rebutt⟪als⟫ to  (0.07, h7)
-  the context of a short (ish)⟦ blog⟧  →   Groovies⏎⏎⏎⏎In my last⟪ blog⟫ post  (0.27, h7)
- iffer’s text are sections added by the⟦ editor⟧  →   text are sections added by the⟪ editor⟫ to  (0.36, h6)

#### L9 kv3 c79 (head h7) — work 0.019, rate 0.173 | cos(k, init)=-0.03, cos(q, init)=0.16, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · ']))\n\n · """\r\n\r\n · ."""\n · """\n\n\n · })\n\n\n · ."\n\n\n · __)\n\n\n  *(init:  portions ·  portion ·  briefly ·  somewhat ·  primarily)*
- `key S_z`: ories · ierrez · gings · =plt · umno · Scoped · losures · .Router  *(init:  portions ·  portion ·  strip ·  partially ·  minutes)*
- `key R`: isci · =o · riot · -san · :param ·  ben · STDOUT · epend  *(init:  (> · neys · (the · ipp · spi)*
- `key R_z`: =o ·  Capcom · isci · :param · STDOUT ·  flag · epend ·  ben  *(init: (the · neys · spi · aktiv · defines)*
- `query S`:  presumably ·  startling ·  squarely ·  sparkle ·  fists ·  pristine ·  rampant ·  touted  *(init:  Activ · 465 ·  fec ·  execution ·  suas)*
- `query S_z`:  vested ·  fists ·  splice ·  presup ·  anchored ·  stark ·  pristine ·  propre  *(init:  Activ ·  suas ·  Autor · icits · ização)*
- `query R`: \xa0 · elin ·  finalized · \xa0\n · iveness · eli ·  open ·  vere  *(init:  proportion ·  portions · ored ·  blocks · oso)*
- `query R_z`: elin · \xa0 ·  leverage ·  finalized · /ad ·  Liz ·  Liu ·  -------------------------------------------------------------------------\n  *(init:  proportion ·  portions · ₀ · Blocks · ).')*

**Top keys:**

- EAR's Net_IMAP library, which has some⟪ features⟫ missing in
- 28. What will be the cost of 27⟪ packets⟫, if
-  heard of the term "back casting"...and your⟪ point⟫ being?
-  have a VPN set up to the remote office,⟪ (⟫
-  narrow-mindedness and overprotectiveness. Around the⟪ edges⟫
-  Jupiter transit can bring you blessings of the items is⟪ best⟫ for you
- pour. Ensure that all artwork occupations end not long⟪ before⟫ it begins
-  list of possible side-effects and cautions. For⟪ example⟫, if

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  shouldn't take you long: Skylanders⟦:⟧  →  ⟪The⟫ Biggest  (0.68, h7)
-  to a Server there in order to create⟦/change⟧  →  ⟪Take⟫ the  (0.97, h7)
- ด are a sudden surprise to find out⟦ you⟧  →  ⟪Have⟫ you  (0.89, h7)
-  door. They are trying to break into⟦ your⟧  →  ⟪Why⟫ “  (0.79, h7)
-  exploited a security flaw in Facebook’s “⟦View⟧  →  ⟪Cy⟫ber  (0.84, h7)
-  convulsions, irritability, difficulty⟦ in⟧  →  ⟪Thursday⟫,  (0.81, h7)

#### L9 kv3 c42 (head h7) — work 0.016, rate 0.087 | cos(k, init)=0.10, cos(q, init)=0.25, cos(k, q)=-0.04

**Lens reads (trained; init in parentheses):**

- `key S`: \tThe · The · .The ·  The ·  the · >The · :The · -The  *(init:  lately ·  January ·  recently ·  hinted ·  month)*
- `key S_z`: tbody · \tThe · CA · An · /The · .The · ithe · *A  *(init: January ·  January ·  autumn · November · July)*
- `key R`: ses ·  slightest · oretical ·  aforementioned ·  same · od · oret ·  foregoing  *(init:  pick ·  release · pick ·  picking · ibus)*
- `key R_z`: chr · ption · ITERAL ·  VERBOSE · \tcnt · vocab ·  freaking · ('/')  *(init: !I · 041 · !\n\n · IENTATION ·  scalp)*
- `query S`:  eclectic ·  worldly ·  wildly ·  hugely ·  extraordinarily ·  Zika ·  overwhelmingly ·  glamorous  *(init:  festive ·  Pregnancy ·  midnight ·  unforgettable ·  Christmas)*
- `query S_z`:  worldly ·  langue ·  Zika ·  eclectic ·  addictive ·  Gorgeous ·  draped ·  Staples  *(init:  Pregnancy ·  commemor ·  midnight ·  Kristen · .strftime)*
- `query R`: accom ·  using · ourt ·  reactions · mina · ERM ·  reductions ·  movements  *(init:  weekday ·  birthdays ·  Thursday ·  birthday ·  Wednesday)*
- `query R_z`:  automatically · accom ·  using ·  lower · _live ·  reductions · IV ·  outrage  *(init:  weekday ·  holiday ·  birthdays ·  Friday ·  Monday)*

**Top keys:**

-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  to ensure an increase in value or economic efficiency for⟪ the⟫ company.
-  way that I think it should be shifted. At⟪ the⟫ end of
-  most ideal choice where you can get modest arrangements for⟪ the⟫ materials that
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  during ovulation.⏎    FSH is released at⟪ the⟫ start of
-  have not come across a song that IS tied to⟪ the⟫ series and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to a Server there in order to create⟦/change⟧  →  ⟪Take⟫ the  (0.97, h7)
-  exploited a security flaw in Facebook’s “⟦View⟧  →  ⟪Cy⟫ber  (0.84, h7)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.90, h7)
- I can't pick just one. Anything⟦ by⟧  →  ⟪This⟫ blog  (0.62, h7)
-  convulsions, irritability, difficulty⟦ in⟧  →  ⟪Thursday⟫,  (0.81, h7)
-  Israel's right to exist within secure and⟦ recognized⟧  →  ⟪Ele⟫ven  (0.48, h7)

### L9 kv4

#### L9 kv4 c67 (head h8) — work 0.080, rate 0.009 | cos(k, init)=0.06, cos(q, init)=0.43, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`: :'+ · 594 · IpAddress · 593 · _instr · Additionally · _BLE · \ttp  *(init: WebSocket ·  Whitney ·  WebSocket ·  websocket ·  WebView)*
- `key S_z`: _literals · IpAddress ·  ################################################ ·  ################################ · Additionally · 595 · untos · Perfil  *(init:  Whitney · WebSocket ·  Westbrook ·  WebSocket · websocket)*
- `key R`: , · \n\t\t\n · \n · \r\n\t\t\r\n · \r\n\t\r\n · \r\n · eus · \n\t\n  *(init:  he ·  Ã ·  â · verse · tek)*
- `key R_z`: , · \n\t\t\n · \r\n\t\t\r\n · \r\n\t\r\n · Gets · : · \n\t\n ·  immune  *(init:  #" · ercise · ATS · .hs ·  ATS)*
- `query S`:  vastly ·  freaking ·  sheer ·  largely ·  frankly ·  squarely ·  looming ·  downright  *(init:  freaking ·  weird ·  heck ·  exiting ·  very)*
- `query S_z`:  sheer ·  thwart ·  spanking ·  vastly ·  wohl ·  faut ·  caveat ·  Shack  *(init:  USE ·  Lockheed ·  Sevent ·  wie ·  WON)*
- `query R`:  directly ·  Ba ·  pro ·  flex ·  effectively ·  actually ·  ..."\n ·  entirely  *(init:  their ·  theirs ·  another ·  V ·  verm)*
- `query R_z`:  directly ·  Ba ·  *** ·  flex · Cap ·  effectively ·  entirely ·  pro  *(init:  V ·  %% ·  verm ·  Happy ·  Sh)*

**Top keys:**

-  primates and rabbits have suggested the feasibility of an⟪ Binary⟫ trading brokers
-  cautious in picking inadequate ones as it will just tw⟪of⟫old the
-  videos can be too hard to find. But with⟪ Mart⟫ell TV
-  as well as manufacturing. This option was undesirable to⟪ Guill⟫ermo;
-  your authentic self is going to be disrupted under the⟪ Uran⟫us transit
-  to do, and no harmful changes is determined.⟪ g⟫yno
-  said Jefferson, “it expects what never was and⟪ never⟫ will be
-  especially for large families." Family dining has changed dram⟪ati⟫- c

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Professor, updated September 29, ⟦201⟧  →  ⟪Communication⟫ and  (0.92, h9)
- -Timing at Evil Organization⏎Author /⟦ Cher⟧  →  ⟪Chapter⟫   (0.92, h9)
-  free 531 530 PART IV H⟦IG⟧  →  ⟪Gain⟫ up  (0.86, h9)
- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.92, h9)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.92, h8)
- To the Editor: Gupta et al.⟦ raise⟧  →  ⟪⏎⏎⟫Volume  (0.83, h8)

#### L9 kv4 c1 (head h9) — work 0.035, rate 0.165 | cos(k, init)=-0.01, cos(q, init)=0.18, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`:  sparkle ·  murky ·  shimmer ·  vampire ·  glamorous ·  vampires ·  Ironically ·  Busty  *(init:  inspiring ·  inspires ·  celebrating ·  inspiration ·  resilience)*
- `key S_z`:  Westbrook ·  Southampton ·  stainless ·  bottleneck ·  sparkle ·  Mystic ·  Sidney ·  psychotic  *(init:  diferencia ·  relacion ·  cancelling ·  diplomacy · Disclosure)*
- `key R`:  and ·  or · abilidad · orsk · boro · mast · ph · .sym  *(init: OPTIONS · -ignore ·  Leopard · jos · aland)*
- `key R_z`: abilidad · .sym ·  artículo · \tor · orsk · framework ·  Prescott ·  Mayer  *(init: OPTIONS ·  Leopard ·  Mari ·  bapt · -ignore)*
- `query S`:  our ·  understandably ·  Our · >About ·  also ·  support ·  totally ·  supporting  *(init:  Spotlight ·  Podcast ·  startling ·  hugely ·  folks)*
- `query S_z`:  was ·  our ·  their · >About ·  of ·  Supporting ·  were · ’s  *(init:  Spotlight ·  discre ·  Listings ·  helicopt · [/)*
- `query R`: iox · onga · gzip ·  munch ·  virtually ·  hes ·  host · hy  *(init:  dwar · warm ·  D · MBER ·  Per)*
- `query R_z`: iox ·  munch · onga · gzip ·  virtually · hy ·  NO · keyword  *(init:  dwar · warm ·  D · D · Ann)*

**Top keys:**

-  center of the hockey universe. Its more pressure than⟪ Montreal⟫ because of
-  you to do it. They're tough. With⟪ permitting⟫ and approvals
-  want."⏎⏎Warrior Works, a project to provide⟪ veterans⟫ with news
-  suicide by some grotesque means (true to his⟪ Jain⟫ philosophy of
-  at Departure Ward 6.⏎⏎There are already⟪ five⟫ people in
-  primarily in budding ye⟪ast⟫ and 
- . And there's always a loophole out of the⟪ contract⟫ if you
-  to help them get back on their feet from the⟪ earthquake⟫ and chol

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  forced into overhyping him.⏎⏎(S⟦er⟧  →  ⟪Wednesday⟫,  (0.87, h9)
-  November 8, 2014⏎⏎⟦S⟧  →  ⟪This⟫ blog  (0.77, h9)
-  Rock Lee/Otona wa Wakatte⟦ ⟧  →  ⟪K⟫ur  (0.88, h9)
-  better lifetime chance of dying from accidental drowning⟦ (⟧  →   lifetime chance of dying from accidental⟪ drowning⟫ (  (0.45, h9)
-  Cap Haitian or the Artib⟦on⟧  →  ⟪Ay⟫iti  (0.63, h9)
-  I believe I know what people want."⏎⏎⟦War⟧  →  ⟪Crow⟫dfunding  (0.62, h9)

#### L9 kv4 c18 (head h8) — work 0.033, rate 0.104 | cos(k, init)=0.21, cos(q, init)=0.60, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  The · The · .The ·  the · :The · …the · the · >The  *(init: >). ·                                                    · ”。 · /'. ·  characteristics)*
- `key S_z`:                                                                    ·                                                                   ·                                                              ·                                                               ·  __________________________________ ·  menggunakan ·                                                    · .EqualTo  *(init: char ·  ................................ · >'. · CHAR ·  "".)*
- `key R`:  slightest ·  same · oretical · apo · oret · atr · vos ·  Bronx  *(init: oyer · ateurs · ninger · .ibm · utra)*
- `key R_z`: vos · apo ·  same ·  Bronx ·  slightest · ;j · occasion · odos  *(init: oyer ·  This ·  If · • ·  brittle)*
- `query S`:  vastly ·  largely ·  freaking ·  hugely ·  heavily ·  wholly ·  sheer ·  hopefully  *(init:  vastly ·  radically ·  abound ·  overwhelmingly ·  murky)*
- `query S_z`:  impass ·  vastly ·  sheer ·  spraw ·  whatsoever ·  Spacer ·  wholly ·  whims  *(init:  egreg ·  grac ·  intertw ·  clandest ·  repreh)*
- `query R`:  res ·  pro ·  providing ·  conserv ·  provided ·  concerns ·  provision ·  Abr  *(init: .\n\n · .\n · 。\n\n · ).\n\n · .)*
- `query R_z`:  res ·  providing ·  pro ·  provided ·  conserv ·  concerns · -pro ·  Abr  *(init: .\n\n · 。\n\n · . · .\n · ).\n\n)*

**Top keys:**

-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  to ensure an increase in value or economic efficiency for⟪ the⟫ company.
-  have not come across a song that IS tied to⟪ the⟫ series and
-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat
-  or determine whether a buyer’s offer is reasonable.⏎⏎⟪The⟫ process can
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  save his career. Almost any player that comes to⟪ the⟫ Bluehole

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Men trope that it rolls out every time⟦ it⟧  →  ⟪Wednesday⟫,  (0.45, h8)
-  of your suit, as well as today⟦’s⟧  →  ⟪Chapter⟫   (0.29, h8)
- ⏎  • Visitor Address⏎    Th⟦orm⟧  →  ⟪•⟫ E  (0.90, h9)
- , when he ordered tariffs on.A trade⟦ war⟧  →  ⟪﻿⟫Us  (0.32, h8)
- -inflammatory painkiller.⏎Always read the leaf⟦let⟧  →  ⟪This⟫   (0.36, h8)
- lock is well known.⏎It is better⟦ to⟧  →  ⟪Thursday⟫,  (0.37, h8)

#### L9 kv4 c98 (head h8) — work 0.021, rate 0.161 | cos(k, init)=-0.15, cos(q, init)=0.80, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  THIS ·  hopefully ·  thus ·  Soon ·  radically · however · been ·  mainly  *(init: sm ·  deep · Deep · 内 ·  dirt)*
- `key S_z`:  Chall · &nbsp ·  Realt ·  oi ·  hod · ursor ·  memb ·  azi  *(init: Deep · right · 内 ·  мат · sm)*
- `key R`: &# · &quot ·  &# · &nbsp · \n \n ·  reverse ·  nowrap · idget  *(init:  bun · otron · ți · ROUT · kest)*
- `key R_z`: &# · Inspectable ·  reverse · &nbsp · <br ·  reversal ·  &# · UTOR  *(init:  bun · ți · ROUT · mad ·  Att)*
- `query S`: })\n\n\n · ?>\n\n · ()},\n · )'],\n · })\r\n\r\n · "}\n · ',)\n ·  })\n\n\n  *(init: epend · \x0c\n ·  \t\n ·  <>\n ·  duly)*
- `query S_z`: ',)\n · ()},\n · zac · erce · ้อ ·  Fasc · }}{{ · ="{  *(init: epend ·  Fasc · \x0c\n ·  simil · 等)*
- `query R`:  bun ·  Les · kea · LEASE ·  Spotlight ·  ATT · работ ·  ¦=  *(init:  Linda · ERM · atif ·  Init · érique)*
- `query R_z`:  Les ·  Linda ·  bun ·  ATT ·  Spotlight ·  Rent ·  Rogue · LEASE  *(init:  Linda · ERM · Benef ·  Init · Act)*

**Top keys:**

-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
-  center of the flowers to identify lilies and orch⟪ids⟫.⏎⏎⏎   
- . Glensor & Kenneth J. Peak⏎⏎The⟪ Problem⟫ of Crimes
-  Lee/Otona wa Wakatte Kuren⟪ai⟫ January 
-  / FRFI 211 Oct / Nov 200⟪9⟫⏎⏎Pin
-  institution with a 2 week history of chills⟪ and⟫ non-product
- . HADOOP-1269⏎⏎DFS Scal⟪ability⟫: nam
-  Truman extended recognition to the new state, the beginning⟪ of⟫ a relationship

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  N T + D E S I G⟦ N⟧  →  Restaurant Development &⟪ Design⟫⏎⏎  (0.35, h9)
-  people, every weight is gyno⟦ nipples⟧  →  Gyno nipples fat⟪ inverted⟫⏎⏎  (0.26, h9)
- ed it below.⏎⏎  • Soya⟦ Iso⟧  →  Soya Isoflav⟪ones⟫⏎⏎  (0.54, h9)
-  (2007). Escherichia⟦ coli⟧  →  . Escherichia coli⟪ Cluster⟫ Evaluation  (0.18, h9)
-  commonly after meals. The size and number⟦,⟧  →   after meals. The size and⟪ number⟫,  (0.53, h8)
-  single genus comprising only about 100 species⟦ and⟧  →   is part of a single genus⟪ comprising⟫ only  (0.34, h8)

### L9 kv5

#### L9 kv5 c106 (head h10) — work 0.082, rate 0.030 | cos(k, init)=0.29, cos(q, init)=0.31, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`: STIT · ."""\n · éc · 556 · ้อ · "}\n\n · .UTC · ín  *(init: )]\n\n · """\r\n\r\n ·  -*-\n · ])\n\n · ]\r\n\r\n)*
- `key S_z`:  func · func · ้อ · ATAB · gren · .async · .func · .Split  *(init: uman · =` · ân · ussen ·  در)*
- `key R`:  the · chet · riot · cha · out ·  this · uish · -the  *(init: sembles ·  the · .func ·  remembering ·  gob)*
- `key R_z`:  the ·  this · riot ·  Royals · -the · out · antas ·  regardless  *(init:  the · sembles · .func ·  gob · React)*
- `query S`:  freaking ·  abound ·  hopefully ·  vastly ·  supposedly ·  whim ·  understandably ·  squarely  *(init:  pervasive ·  commonplace ·  intensely ·  intimately ·  ubiquitous)*
- `query S_z`:  whim ·  spraw ·  hoops ·  opin ·  Ironically ·  clums ·  freaking ·  bumper  *(init: UNCT · appendChild ·  gland ·  Scrolls ·  servants)*
- `query R`:  at ·  Over ·  over ·  a ·  both ·  either ·  using ·  King  *(init:  human ·  mankind ·  humans ·  humanity · Humans)*
- `query R_z`:  at ·  Over ·  automatically ·  a ·  Florida ·  using ·  over ·  the  *(init:  mankind · Humans ·  humans ·  Humans ·  humanity)*

**Top keys:**

-  far more lax with their standards. Whatâ€™⟪'⟫ great is
-  php statdard IMAP library.⏎⏎  ⟪1⟫. Write
-  what frequency.⏎⏎share¦improve this answer⏎⟪Back⟫testing and
-  and put it right in front of the users."⏎⏎⟪Mart⟫ell Brothers
-  struggle to find jobs and some may even become unemployed⟪.F⟫armers
-  for more than a couple of days at a time⟪.⏎⏎⟫On average
-  targeting that belly fat to the key. As a⟪ positive⟫ note on
-  primates and rabbits have suggested the feasibility of an⟪ Binary⟫ trading brokers

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  luna⏎(Linnaeus,⟦ ⟧  →  ⟪Act⟫ias  (0.93, h10)
-  person- al and social consequences. CHAPTER⟦ ⟧  →  ⟪Gain⟫ up  (0.96, h10)
- ⏎  • Show author(s) (⟦202⟧  →  ⟪•⟫ E  (0.85, h10)
- . Sophie (Mélissa Dés⟦orm⟧  →  ⟪Review⟫:  (0.90, h10)
-  " -- 2 Thessalonians⟦ ⟧  →  ⟪Thursday⟫,  (0.93, h10)
- The Fiery Cross Reviews⏎⏎  •⟦ Tat⟧  →  ⟪Read⟫ The  (0.90, h10)

#### L9 kv5 c60 (head h10) — work 0.035, rate 0.144 | cos(k, init)=0.60, cos(q, init)=0.59, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  abound ·  HUGE ·  yesterday ·  MANY ·  owns ·  lately ·  month ·  week  *(init:  vastly ·  officially ·  mostly ·  largely ·  understandably)*
- `key S_z`:  usher ·  domaine ·  week ·  moi ·  owns ·  abound ·  Stephan ·  vein  *(init:  ever ·  over ·  amongst ·  almost ·  addict)*
- `key R`: ph ·  nous · anche · erb · terior · /server · ’s · plet  *(init: kul · ök · ق · inte · uve)*
- `key R_z`:  nous · plet ·  theory ·  skeptic · numeric ·  clamp · CLA · )**  *(init: ق ·  surprisingly ·  Yun · kul · daemon)*
- `query S`:  largely ·  radically ·  openly ·  abound ·  wildly ·  supposedly ·  elsewhere ·  mainstream  *(init:  largely ·  abound ·  heavily ·  understandably ·  radically)*
- `query S_z`:  openly ·  midfield ·  reperc ·  propio ·  radically ·  plaster ·  politically ·  haircut  *(init:  clich ·  kinds ·  frivol ·  hectic ·  casually)*
- `query R`: AU · ène ·  house ·  Ting ·  Aires · _allow ·  elsewhere ·  Lock  *(init: vil ·  bent · oron · ?\n\n\n\n · LOTS)*
- `query R_z`: AU ·  Ting · Karen · _allow ·  Aires ·  vel ·  Lock · Solo  *(init: vil ·  bent · .)\n\n\n\n ·  Agenda · oron)*

**Top keys:**

-  is nice, but some of the melodies between the⟪ girls⟫ hurt my
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
- ⏎⏎Chapter 5: My First Sortie⏎⏎⟪We⟫ are finally
- hi ("concentration") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan term
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  with bumping the share value.⏎⏎V⟦iv⟧  →  ⟪The⟫ Biggest  (0.76, h10)
-  options brokers make money⏎⏎Instant payments⏎⏎⟦High⟧  →  ⟪Gain⟫ up  (0.75, h10)
- killers for headache for more than a⟦ couple⟧  →  ⟪This⟫   (0.73, h10)
-  8, 2014⏎⏎S⟦ister⟧  →  ⟪This⟫ blog  (0.55, h10)
-  as a building a rail line from Port⟦ ⟧  →  ⟪Ay⟫iti  (0.65, h10)
-  • Visitor Address⏎    Thormø⟦hl⟧  →  ⟪•⟫ E  (0.86, h10)

#### L9 kv5 c110 (head h10) — work 0.028, rate 0.085 | cos(k, init)=0.06, cos(q, init)=0.30, cos(k, q)=-0.02

**Lens reads (trained; init in parentheses):**

- `key S`:  The · The ·  the · \tThe · \tthe · :The · -The · the  *(init: /\n\n\n · ']\n\n · )'],\n · ")},\n · ).\n\n\n)*
- `key S_z`:  The ·  nella ·  isa · The · :The · -The ·  zum · \tThe  *(init: ustum · ('; · gate ·  Zak · ulg)*
- `key R`:  following · oretical ·  latter ·  foregoing ·  slightest · erot · kit · following  *(init:  representation · ensch ·  Representation · arium ·  Represent)*
- `key R_z`:  BEN · kit ·  following · ppy ·  skeptic · &M · AttributeName ·  temporada  *(init:  Mexicans ·  representation ·  Representation ·  Represent · ensch)*
- `query S`:  tourist ·  freaking ·  badass ·  downtown ·  glamorous ·  heavily ·  abound ·  mainland  *(init:  badass ·  things ·  freaking · 活 ·  spirituality)*
- `query S_z`:  нуж ·  Zika · .bootstrapcdn ·  \u200b\u200b ·  oportun · \u200b\u200b ·  slang ·  euch  *(init:  ikke · 活 ·  toujours ·  MAGIC · vidia)*
- `query R`: Favorite ·  favorite ·  Spot ·  spot ·  a · asha ·  overseas ·  freshly  *(init:  ___ ·  Intern · .fore ·  ― · aws)*
- `query R_z`: Favorite ·  freshly ·  a ·  Str ·  automatically ·  the ·  Spot · astic  *(init:  ___ · .fore ·  Intern · aws ·  ―)*

**Top keys:**

-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  have not come across a song that IS tied to⟪ the⟫ series and
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  and open data, which brought value and purpose to⟪ the⟫ data—
-  or determine whether a buyer’s offer is reasonable.⏎⏎⟪The⟫ process can
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  I did more and more research to figure out how⟪ the⟫ different pieces

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  changed dramati- cally over the⟦ past⟧  →  ⟪Restaurant⟫ Development  (0.78, h10)
- ia is a benign hyperplasia of⟦ the⟧  →   a benign hyperplasia of⟪ the⟫ breasts  (0.52, h11)
-  luna⏎(Linnaeus,⟦ ⟧  →  ⟪Act⟫ias  (0.93, h10)
-  rampage with his music career. Just the⟦ past⟧  →  ⟪"This⟫ all  (0.76, h10)
-  convinced that Jesus would be returning in the⟦ next⟧  →  ⟪Thursday⟫,  (0.83, h10)
-  new-builds--will occur in the⟦ coming⟧  →  ⟪What⟫ Are  (0.89, h10)

#### L9 kv5 c116 (head h10) — work 0.017, rate 0.177 | cos(k, init)=0.42, cos(q, init)=0.61, cos(k, q)=-0.02

**Lens reads (trained; init in parentheses):**

- `key S`:  VPN · Coal ·  coal ·  TV · Police ·  television ·  Tattoo ·  tattoo  *(init:  entertainment ·  Transportation ·  Sport ·  squ ·  traffic)*
- `key S_z`:  VPN ·  coal ·  tattoo ·  Tattoo · facebook · Coal ·  Tinder ·  kidney  *(init: eping ·  SPORT · traffic ·  cricket · .children)*
- `key R`: -related · (es · /pol ·  and · (s · /sn · men · craft  *(init: bed ·  amount · related ·  competit ·  pursuits)*
- `key R_z`: /pol ·  AND · -related · fight · /sn · -dependent · (es · craft  *(init:  disreg ·  enthusiasts ·  pipe · ="+ ·  pipes)*
- `query S`:  supposedly ·  mainstream ·  disastrous ·  lifelong ·  traditionally ·  journey ·  beautifully ·  horrific  *(init:  traditionally ·  traditional ·  mainstream ·  notoriously ·  homeland)*
- `query S_z`:  supposedly ·  freedom · -loving ·  lifelong · -fiction ·  disastrous ·  loving · -million  *(init:  outgoing ·  traditional ·  traditionally ·  civilian ·  Companion)*
- `query R`:  radio · .back ·  […] ·  cannabis · radio · […] · ero · erge  *(init: ero ·  […] ·  healthcare ·  filmm ·  servic)*
- `query R_z`: .back ·  radio ·  cannabis ·  […] · typing · radio ·  Cannabis ·  marijuana  *(init: ero ·  filmm ·  […] ·  servic ·  healthcare)*

**Top keys:**

- ⏎⏎One feature that I really wanted in a standing⟪ desk⟫ is some
-  anything you read about Tavares not being the⟪ NHL⟫'s No
-  a tendency to be more prone to develop tension-type⟪ headaches⟫ more easily
-  each section of the article. I definitely do think⟪ solar⟫ energy and
-  high school students.⏎⏎Students who complete the new Canadian⟪ Army⟫ Primary Reserve
-  to build a team that is meant for vintage-era⟪ hockey⟫. What
-  doesn't quite fit with the PHP part as migrating⟪ emails⟫ from one
-  to break into your house. Immediately you call the⟪ police⟫.⏎⏎You

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  have unusual symptoms, or something other than⟦ tension⟧  →   more prone to develop tension-type⟪ headaches⟫ more  (0.33, h10)
- centre last night during a feature on the⟦ Canadian⟧  →   Duff.⏎⏎The Calgary Kingston⟪ hockey⟫ phen  (0.47, h10)
-  news, information about every type of species⟦ of⟧  →   wild-caught fish. While⟪ fish⟫ farming  (0.18, h10)
- , I will recommend using PEAR's⟦ Net⟧  →  You can use PHP_Im⟪ap⟫ library  (0.20, h10)
-  first that they are cryptocurrencies.⏎⏎1.⟦ What⟧  →   to explain first that they are⟪ cryptocurrencies⟫.⏎⏎  (0.44, h10)
-  has NO PLACE in our ⏎      nation⟦'s⟧  →   hope that one day, the⟪ QB⟫.EX  (0.44, h10)

### L9 kv6

#### L9 kv6 c95 (head h13) — work 0.284, rate 0.018 | cos(k, init)=0.01, cos(q, init)=0.11, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`: STIT · ени · ANTE ·  Retorna · _HEADERS · Attrib · _instr · 594  *(init:  continually ·  constantly ·  primarily ·  understandably ·  thankfully)*
- `key S_z`:  Freund · TEGER · Attrib ·  dfs · Scoped · _Int · ени ·  Milit  *(init:  periodically ·  continually ·  likewise ·  unacceptable ·  occasionally)*
- `key R`:  off · -off · bid · cha ·  #@ · avel ·  she ·  bases  *(init: %.\n\n · ".\n\n · ,.\n\n · .\n\n · ".")*
- `key R_z`:  off · -off · chr · bid · cha ·  #@ ·  uit · onne  *(init: %.\n\n · ".\n\n · .\n\n · ").\n\n · ,.\n\n)*
- `query S`:  freaking ·  understandably ·  supposedly ·  hopefully ·  abound ·  ostensibly ·  arguably ·  largely  *(init:  onslaught ·  isActive ·  consc ·  startTime ·  supreme)*
- `query S_z`:  ostensibly ·  presumably ·  supposedly ·  preferably ·  Ironically ·  frivol ·  strangely ·  thereof  *(init:  isActive ·  consc ·  Dominion · .epoch ·  aute)*
- `query R`:  only ·  band · \xa0 ·  dec ·  acc ·  research ·  dav ·  fully  *(init: uous · ita · Pen · "." · fu)*
- `query R_z`:  only ·  acc ·  band ·  dav ·  dec ·  Travis ·  fully ·  catast  *(init: Pen · (an · uous · fu ·  AW)*

**Top keys:**

-  of seven students of a class is recorded as ⟪54⟫ Kgs
-  because you have hundreds of email accounts and going with⟪ the⟫ above mentioned
- 13 at 12:42⏎never heard of⟪ the⟫ term "
-  using Youtube as their primary platform. More information about⟪ the⟫ company can
-  aberration.⏎The Biblical story of creation itself assigns⟪ secondary⟫ status to
-  primates and rabbits have suggested the feasibility of an⟪ Binary⟫ trading brokers
- Both your outbound firewall/router and the firewall/router on⟪ the⟫ other end
-  be disrupted under the Uranus transit. Therefore a⟪ Jupiter⟫ transit can

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  hour, totally wearing them out. Think⟦ rope⟧  →  ⟪Wednesday⟫,  (0.97, h13)
-  Without limitation, no warranty is given as⟦ to⟧  →  ⟪Learn⟫ About  (0.96, h13)
- ." Trump's foreign policy, if there⟦ is⟧  →  ⟪﻿⟫Us  (0.93, h13)
-  planes to Eastern Europe and ships to the⟦ Black⟧  →  ⟪Canadian⟫ high  (0.95, h13)
-  of this year was Faking Normal by⟦ Courtney⟧  →  ⟪This⟫ blog  (0.97, h13)
-  community.⏎⏎The American Heritage Dictionary of the⟦ English⟧  →  ⟪Why⟫ “  (0.98, h13)

#### L9 kv6 c106 (head h13) — work 0.091, rate 0.078 | cos(k, init)=0.29, cos(q, init)=0.01, cos(k, q)=-0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  yeah ·  hopefully ·  moreover ·  mainly ·  thankfully ·  largely ·  fortunately ·  mostly  *(init:  shimmer ·  rethink ·  newly ·  popping ·  shortly)*
- `key S_z`: -too ·  yeah ·  moreover ·  reside ·  Shortly ·  successors ·  lacks ·  cleanly  *(init:  sixteen ·  Shortly ·  whistle ·  popping ·  slipping)*
- `key R`: &quot · &nbsp · .locals · zw · ' · , · /control · ’s  *(init: ularity · irc ·  ]; ·  Cly ·  various)*
- `key R_z`: &nbsp · .locals · /ml · /mL · &quot · Seen · Inspectable · ordial  *(init:  various ·  ]; · ]; · ularity · breaker)*
- `query S`:  largely ·  rampant ·  blatantly ·  truly ·  ultimately ·  vastly ·  heavily ·  wholly  *(init:  sparkle ·  popularity ·  shimmer ·  popup ·  surfing)*
- `query S_z`:  ley ·  Ballard ·  paving ·  intertw ·  palate ·  truly ·  morb ·  VERY  *(init:  vibrator ·  dropout · Popup ·  hover ·  twenties)*
- `query R`: , ·  cruz ·  something ·  also ·  conveniently ·  just · LL · Real  *(init:  because ·  while ·  and ·  whereas ·  due)*
- `query R_z`: , ·  completely ·  just ·  cruz ·  SCR · /st · LL · Pro  *(init:  or ·  because ·  while ·  and ·  due)*

**Top keys:**

- ⏎only $10⏎Minimum option price⏎⏎How⟪ does⟫ binary options
- armed livestock. 5. Fails toha⟪ag⟫andsons
- ⏎Site Menu ▼⏎⏎Crimes Against Tour⟪ists⟫⏎⏎Guide
-  13(3), 520.⏎⏎To the⟪ Editor⟫: Gupta
-  of the US-China trade war Us china trade war⟪ start⟫.⏎⏎Us
-  global militarization / FRFI 211 Oct /⟪ Nov⟫ 200
-  cause you to become worn out and exhausted. View⟪ at⟫ the web
- ⏎  3. Hobo Brazil (Brazil⟪ edition⟫ only)⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , Trevoy made the front cover of⟦ Platinum⟧  →  ⟪"This⟫ all  (0.86, h13)
-  Second World War, Hitler’s Minister for⟦ Arm⟧  →  ⟪Tag⟫ Archives  (0.92, h13)
-  in the 18th century by John⟦ Mich⟧  →  ⟪Saturday⟫,  (0.96, h13)
-  for forecasting? http://www.spider⟦financial⟧  →  ⟪Take⟫ the  (0.87, h13)
- ⏎⏎Pali Suttas · Mah⟦ay⟧  →  ⟪Psych⟫ology  (0.96, h13)
- oke⏎⏎Predator of Flame⏎⏎Laura⟦ a⟧  →  ⟪Pred⟫ator  (0.90, h13)

#### L9 kv6 c65 (head h12) — work 0.028, rate 0.161 | cos(k, init)=0.22, cos(q, init)=0.41, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`:  ours · ’m ·  HUGE · ’ve · ’re ·  huh ·  yeah ·  kinds  *(init: whether · ； · 01 · 09 · 03)*
- `key S_z`:  ours · 'RE · .notNull ·  huh ·  Such ·  latter · .which ·  WHICH  *(init: ； · ● · ／ · 03 · ½)*
- `key R`:  aup · iera · .Unicode ·  firstly · ante ·  hence ·  clue · ients  *(init: aps · lector · çu · posit · EU)*
- `key R_z`:  aup · iera ·  getting · .Unicode ·  Fuller · ante ·  rec ·  Russell  *(init: aps · çu ·  naw ·  MacOS · .sig)*
- `query S`: ’ve ·  HUGE · ’re · ’m · ‘s ·  purely ·  goodies ·  MANY  *(init:  largely ·  abound ·  squarely ·  frankly ·  headquarters)*
- `query S_z`: ’re · ’ve · ’s · ‘s · 're · ’m · 'RE · 의  *(init:  ancora ·  wohl ·  tomorrow ·  simplement ·  fullest)*
- `query R`: \n\n · \n · :\n\n · ...\n\n · -\n\n · ,\n\n ·  really · ?<  *(init: , ·  ( · \n ·  ([ ·  [)*
- `query R_z`: \n\n · \n · -\n\n · ,\n\n · ?< · !\n\n · ...\n\n · :\n\n  *(init: , ·  ( · \n ·  completely ·  ([)*

**Top keys:**

- : In CSP magazine earlier this year [CSP⟪—⟫April '
-  agree more, and rest assured, as your friends⟪'/⟫family's
-  or writing, you need to welcome the recipient’s⟪ (⟫audience
- ynamics and control of proteostasis⏎⏎Each cell⟪ ⟫must keep
-  alarming new research published in Nature Climate Change. Its⟪ a⟫ sobering
-  judge!).⏎⏎Tea, and more tea.⏎All⟪.⟫ Day.
- -viral drugs⏎Platelets deficient in MAO⟪ (⟫monoamine
-  a particular US legal rationale, such as calling foreign⟪.⟫ will be

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 's been on the DL, 36⟦-year⟧  →   currently occupied by 36-year⟪ old⟫ Casey  (0.96, h12)
-  as your friends'/family's/clients⟦'⟧  →   as your friends'/family's⟪/⟫clients  (0.59, h12)
-  the Most Ridiculous Thing I’ve⟦ ⟧  →   Ridiculous Thing I’ve⟪ ⟫He  (0.86, h12)
-  the flower, while Cypripedium⟦,⟧  →  , Phalaenopsis,⟪ or⟫ moth  (0.97, h12)
- ely what is different is dependent upon your⟦ own⟧  →   is different is dependent upon your⟪ own⟫ astro  (0.68, h12)
-  South Africa. Our Head office is in⟦ USA⟧  →  I am sitting in South Africa⟪.⟫ Our  (0.70, h12)

#### L9 kv6 c127 (head h12) — work 0.018, rate 0.177 | cos(k, init)=0.31, cos(q, init)=0.42, cos(k, q)=+0.45

**Lens reads (trained; init in parentheses):**

- `key S`:  today ·  however ·  moreover ·  therefore ·  researcher ·  researchers ·  anywhere ·  anyway  *(init: .\n\n\n\n\n\n\n\n\n\n\n\n · ?>\n\n · OLUM · レ · ALLE)*
- `key S_z`:  sued ·  Channels ·  wells ·  anyway ·  forehead ·  bottles ·  lamps ·  moreover  *(init: LAB · LEASE · レ · ENSE · aru)*
- `key R`: rix ·  considers ·  implication · aira ·  consideration ·  Buck · wick · atta  *(init: atted · lama · iece · atura · alytics)*
- `key R_z`:  considers ·  implication ·  consideration ·  Buck · aira ·  buck · wick · rix  *(init: lama · atura · alytics · mites · atted)*
- `query S`:  anyway ·  router ·  alot ·  drums ·  shadows ·  boss ·  proto ·  sword  *(init:  设置 ·  GetValue ·  请求 · _simulation · 名称)*
- `query S_z`:  router ·  Bros ·  anyway ·  proto · outers ·  drums ·  routers ·  absl  *(init:  GetValue · 名称 ·  文件 · .processor · 搜索)*
- `query R`: . ·  unless · ; ·  because · .\n\n ·  which ·  except ·  although  *(init:  and ·  by ·  as ·  to · .)*
- `query R_z`: . · ; ·  unless · .\n\n ·  because ·  although · .\n ·  except  *(init:  and · . ·  regardless ·  by ·  to)*

**Top keys:**

-  message tailored to the listener or readers’ needs such⟪ that⟫ an association
-  concentration about what he wanted to say about this guy⟪ when⟫ he finished
-  most identify with?⏎The shy, book nerd character⟪ haha⟫. The
-   Definitely their worst A-side after becoming major for⟪ sure⟫.⏎⏎3
-  rebuttals to each one of my points below⟪ courtesy⟫ of Ben
-  Hudson, who won a Gold Glove last year⟪ yet⟫ was not
-  by incredibly quickly and painstakingly slow all that same⟪ time⟫. I
-  broken into smaller pieces by laser lithotripsy⟪ before⟫ endoscopic

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the message you are about to send out⟦ well⟧  →   listener or readers’ needs such⟪ that⟫ an  (0.29, h12)
-  quickly and painstakingly slow all that same⟦ time⟧  →   painstakingly slow all that same⟪ time⟫.  (0.55, h12)
-  Chin-lung Hu would be better right⟦ now⟧  →  ung Hu would be better right⟪ now⟫.⏎⏎  (0.38, h12)
-  police,” are not thinking rationally at⟦ all⟧  →   are not thinking rationally at⟪ all⟫.  (0.55, h12)
-  you get on with paracetamol⟦ first⟧  →   on with paracetamol⟪ first⟫ before  (0.30, h12)
-  of like the nature of the song a⟦ lot⟧  →   girls hurt my ears a lot⟪ (⟫especially  (0.11, h12)

### L9 kv7

#### L9 kv7 c67 (head h14) — work 0.028, rate 0.183 | cos(k, init)=0.51, cos(q, init)=0.73, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`: Massage · Polygon · Draft ·  Tamil · Steel · Contracts ·  Telefon ·  Viking  *(init:  fought ·  cycling · rotation ·  variation ·  campaigned)*
- `key S_z`: Massage · _loan · _pipe · massage · Turkey ·  Massage ·  Stroke · .Pool  *(init: rotation · signal ·  forks ·  fought ·  mounted)*
- `key R`: -related · /L · -like ·  and · /St · /sn · /C ·  himself  *(init: urface · craft · mtree · ograms · aine)*
- `key R_z`: -related · /L · /St · -like · ERS · -compatible ·  ans · /sn  *(init: mtree · urface ·  enthusiasts · -using ·  ener)*
- `query S`:  underground ·  traditionally ·  mainstream ·  Downtown ·  Ironically ·  intensely ·  desperately ·  hype  *(init:  rampant ·  cleanly ·  desperately ·  intensely ·  solidarity)*
- `query S_z`: .bootstrapcdn ·  temples ·  attic ·  underground ·  ú · ُ ·  ost ·  Staples  *(init:  hect · \x92 · \\Field ·  midfield ·  hous)*
- `query R`: ANA · ana · Arena · ERS · afd · ET · /body · ETO  *(init:  fr · BA · ETO · phys · avage)*
- `query R_z`: ANA · Arena · ana · 68 · afd · ET · ERS ·  Hait  *(init:  fr · AF ·  fd · BA ·  AF)*

**Top keys:**

-  a tendency to be more prone to develop tension-type⟪ headaches⟫ more easily
-  define and explain each disorder.)⏎⏎The term "sch⟪izophren⟫ia"
- land⏎Salivary Stones⏎⏎Salivary⟪ stones⟫ are present
-  Guillermo has been producing high quality products, mainly⟪ chairs⟫ and tables
-  amount of data(All subfolders) from one⟪ imap⟫ server to
-  this answer, but agree don't forward all R⟪DP⟫ traffic from
- ⏎⏎One feature that I really wanted in a standing⟪ desk⟫ is some
- So You Think You Want A Solar-Powered Tiny⟪ House⟫⏎⏎Part

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to be more prone to develop tension-type⟦ headaches⟧  →   more prone to develop tension-type⟪ headaches⟫ more  (0.62, h14)
-  to boost fertility.⏎⏎    Soya Iso⟦fl⟧  →  Soya Isofl⟪av⟫ones  (0.34, h14)
- , Phalaenopsis, or moth⟦ orch⟧  →  alaenopsis, or moth⟪ orch⟫ids  (0.20, h14)
-  below steps.⏎⏎You can use PHP_⟦Im⟧  →   be done so easily with ANY⟪ imap⟫ client  (0.26, h14)
-  access. By default this is port ⟦338⟧  →   agree don't forward all R⟪DP⟫ traffic  (0.25, h14)
- sa, Okla.-based] Qu⟦ik⟧  →   acquisitions between major players such as⟪ Speedway⟫,  (0.23, h14)

#### L9 kv7 c18 (head h15) — work 0.020, rate 0.168 | cos(k, init)=0.21, cos(q, init)=0.10, cos(k, q)=-0.02

**Lens reads (trained; init in parentheses):**

- `key S`:  shimmer ·  brilliantly ·  swirling ·  obsession ·  magically ·  believable ·  sparkle ·  visionary  *(init:  Mostly ·  thankfully ·  largely ·  mostly ·  brilliant)*
- `key S_z`:  magically ·  healer ·  shimmer ·  settlers ·  exile ·  outpost ·  filmm ·  shard  *(init:  pendant ·  thwart ·  wreak ·  nostalg ·  handy)*
- `key R`:  themselves · ,...\n\n · ...\n\n ·  and ·  (** · \n\n\n\n · ...\n\n\n · ,...  *(init:  tha · dea ·  finally ·  against · 余)*
- `key R_z`: -con · /con · \n\n\n\n · ,...\n\n · . · ...\n\n ·  (** ·  paz  *(init:  tha ·  zf ·  Christopher ·  van · _contrib)*
- `query S`:  abound ·  radically ·  Ironically ·  solely ·  attest ·  largely ·  ironically ·  onwards  *(init:  largely ·  radically ·  openly ·  wildly ·  primarily)*
- `query S_z`:  slik ·  celebr ·  envis ·  attest · etag ·  onwards ·  gratuit ·  sogar  *(init:  trio ·  mirrored ·  adorned ·  reside ·  woven)*
- `query R`: loi ·  "[ ·  " · iol ·  survived · ajas · 使 · Pooling  *(init: eder · eca · ship · iage ·  supporting)*
- `query R_z`:  glow · 333 ·  "[ ·  survived · Pooling · loi · iol · lation  *(init: ([\n ·  supporting · eder · ers · eca)*

**Top keys:**

-  an engaging young couple, who happen to have intellectual⟪ disabilities⟫.⏎⏎Gab
-  to help them get back on their feet from the⟪ earthquake⟫ and chol
-  convincing a bar or restaurant owner that the risk of⟪ illness⟫ is small
-  the place of clean air. The house was on⟪ fire⟫!⏎Rec
-  the pitching staff to Frank and Jamie McCourt's⟪ divorce⟫. But
-  Primary Reserve Co-op Program will receive $2,⟪000⟫ and two
-  from one imap server to another , without any data⟪ loss⟫.⏎⏎share
-  throughput impacted becuase of global FSNamesystem⟪ lock⟫⏎⏎⏎⏎   

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- IRE) -- 12/26/⟦201⟧  →  ⟪Crow⟫dfunding  (0.76, h14)
- ies!⏎⏎⏎Saturday, November 8,⟦ ⟧  →  ⟪This⟫ blog  (0.82, h14)
-  (Redirected from Luna moth)⏎⟦Jump⟧  →  ⟪Act⟫ias  (0.84, h14)
-  Business Professor, updated September 29,⟦ ⟧  →  ⟪Communication⟫ and  (0.86, h14)
- cherichia coli Cluster Evaluation⏎⏎C⟦ite⟧  →  ⟪⏎⏎⟫Volume  (0.85, h15)
-  try to act on their feelings. Both⟦ live⟧  →  , who happen to have intellectual⟪ disabilities⟫.⏎⏎  (0.54, h14)

#### L9 kv7 c27 (head h14) — work 0.019, rate 0.151 | cos(k, init)=0.35, cos(q, init)=0.75, cos(k, q)=+0.45

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\r\n\r\n ·  !\n\n · '\r\n\r\n · )\n\n\n\n\n · })\r\n\r\n · }\r\n\r\n · }\n\n\n\n · ')\r\n\r\n  *(init: ')\r\n\r\n · )]\n\n · ...\n\n\n\n\n\n · ]])\n\n · -----------\n\n)*
- `key S_z`: \r\n\r\n\r\n · #### ·  ### · CDATA · ### ·  """\r\n\r\n · udos · ORIGINAL  *(init: ulg ·  »\n\n ·  🙂\n\n ·  []\n\n ·  ```\n)*
- `key R`:  yourselves ·  herein · here · IMIT · imit ·  hashtags ·  myself ·  commenter  *(init:  \xa0 · \xa0\xa0 · \xa0\xa0\xa0 · imit · \xa0)*
- `key R_z`:  herein ·  Patreon ·  hashtags · here · TERS ·  blog ·  JUST ·  constructive  *(init:  \xa0 · imit ·  Guest · waves ·  citation)*
- `query S`:  :)\n\n · ()\r\n\r\n\r\n · !\n\n\n · Contrib · \u200b\n\n · \n\n\n\n\n\n\n\n · \r\n\r\n\r\n · !!!\n\n  *(init:  comment ·  commented ·  blog ·  btw ·  THIS)*
- `query S_z`: Contrib ·  []\n\n · аст · Fan · Hom · ingroup ·  []\n · \u200b\n\n  *(init:  comment ·  commented ·  btw ·  Blog ·  Comment)*
- `query R`:  blog ·  Blog ·  coment ·  Article ·  commenter ·  article ·  herein ·  reviewed  *(init:  blog ·  coment ·  article ·  Blog · -blog)*
- `query R_z`:  blog ·  Blog ·  Article ·  ARTICLE ·  coment ·  reviewed ·  Reviewed · -blog  *(init:  blog ·  article ·  coment ·  ARTICLE ·  Blog)*

**Top keys:**

- this wiki⏎Add New Page⏎Add New Page⟪ Talk⟫0⏎⏎⏎
- cherichia coli Cluster Evaluation⏎⏎Cite This⟪ Article⟫⏎⏎⏎Highlight
- ing/⏎⏎Other suggestions?⏎⏎share¦improve this⟪ question⟫⏎Care
-  loss.⏎⏎share¦improve this question⏎⏎2⟪ Answers⟫ 2
-  whole it's exhausting and a little disappointing.⏎⏎ ⟪ •⟫ Melissa ♥
- !⏎⏎⏎Saturday, November 8, 2014⟪⏎⏎⟫Sister
-  called out in each section of the article.⟪ I⟫ definitely do
-  advanced!!⏎⏎share¦improve this question⏎⏎9⟪ Answers⟫ 9

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  '13 at 12:14⏎⏎⟦1⟧  →  Other suggestions?⏎⏎share¦im⟪prove⟫ this  (0.30, h14)
- !!⏎⏎share¦improve this question⏎⏎⟦9⟧  →   in advanced!!⏎⏎share¦im⟪prove⟫ this  (0.32, h14)
-  thank you, Indian Idol!⏎⏎⏎megan⟦ said⟧  →   November 02, 200⟪8⟫⏎⏎  (0.26, h14)
-  took clomid :) good luck x⏎⏎⟦ ⟧  →   out?⏎no reactions⏎⏎comments⟪ (⟫7  (0.27, h14)
- , you'll find more options.⏎⏎share⟦¦⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (0.28, h14)
-  of his philosophy.⏎⏎⏎anilkurup⟦ said⟧  →   philosophy.⏎⏎⏎anilkurup⟪ said⟫...⏎⏎  (0.35, h14)

#### L9 kv7 c87 (head h15) — work 0.017, rate 0.168 | cos(k, init)=0.43, cos(q, init)=0.18, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · ']))\n\n · })\n\n\n · """\r\n\r\n ·  })\n\n\n · ."\n\n\n · ))\r\n\r\n · "}\n\n  *(init: )'],\n · ")]\n\n · ))\n\n · '])\n\n · )])\n\n)*
- `key S_z`: Scoped · ories · .drawRect · ierrez · .Encoding · =plt · umes · .Integer  *(init: ICAST · Jonathan · .sol · ury · usr)*
- `key R`: riot · avid · =o · STDOUT · asc · rier · -san · :param  *(init: fov · [url ·  nearby · ighb · elong)*
- `key R_z`: =o ·  Capcom · STDOUT ·  flag ·  vill · riot · :param · >::  *(init: [url · fov ·  nearby ·  intrigued ·  measuring)*
- `query S`:  freaking ·  arguably ·  abound ·  radically ·  vastly ·  mostly ·  startling ·  thrive  *(init:  rivers ·  indigenous ·  clans ·  ancestors ·  village)*
- `query S_z`:  unmistak ·  fundament ·  manifested ·  presumably ·  attest ·  arguably ·  inhab ·  abound  *(init:  ape ·  reloc ·  poles ·  ancestors ·  neighbours)*
- `query R`:  inf ·  co ·  followed · ...\n · corp ·  further · ying · Corp  *(init: irl ·  inhabitants ·  home ·  tract ·  clockwise)*
- `query R_z`:  inf ·  co ·  br ·  stripped ·  preced ·  approximate ·  followed · corp  *(init:  tract ·  timber ·  inhabitants · PNG ·  inland)*

**Top keys:**

- Imap library too but if you have a control⟪ over⟫ your server
-  have a VPN set up to the remote office,⟪ (⟫
- 13 at 12:42⏎never heard of⟪ the⟫ term "
-  litres, the ratio of milk and water is ⟪2⟫ : 
-  disrupted under the Uranus transit. Therefore a Jupiter⟪ transit⟫ can bring
-  flaws is actually how good-hearted everyone is. Claire⟪’s⟫ biggest sin
- pour. Ensure that all artwork occupations end not long⟪ before⟫ it begins
- "People don't search Youtube for veteran info," said⟪ Carey⟫. "

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Business Professor, updated September 29,⟦ ⟧  →  ⟪Communication⟫ and  (0.86, h14)
-  cerevisiae. eLIFE.⟦ ⟧  →  ⟪•⟫ E  (0.77, h14)
- 0⏎up to 92%⏎Minimum⟦ deposit⟧  →  ⟪Gain⟫ up  (0.77, h15)
- ies!⏎⏎⏎Saturday, November 8,⟦ ⟧  →  ⟪This⟫ blog  (0.82, h14)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  ⟪Crow⟫dfunding  (0.79, h14)
-  (Redirected from Luna moth)⏎⟦Jump⟧  →  ⟪Act⟫ias  (0.84, h14)

### L14 kv0

#### L14 kv0 c100 (head h1) — work 0.028, rate 0.127 | cos(k, init)=0.22, cos(q, init)=0.64, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`:  -. · “, · “. ·  ,, · ,,, · !!. · +, · !,  *(init: ）。 · ”。 · ?"\n\n\n\n · **\n\n · .”\n\n\n\n)*
- `key S_z`:  -. ·  ， · +, · !, ·  "." · "/> · ,, ·  "*.  *(init: 。“ · ._\n\n · ）。 · ”。 · 691)*
- `key R`: `` · <!-- · \\\n · \x08 · © ·  &# · \text · 1  *(init: ment · aign · ocker ·  Specifically ·  Federal)*
- `key R_z`: <!-- ·  Whereas · \\\n · +offset · /msg · /locale ·  как · ©  *(init: \x08 ·  Federal ·  Specifically · ocker · ment)*
- `query S`:  freaking ·  abound ·  vastly ·  downright ·  wholly ·  understandably ·  rampant ·  blatantly  *(init:  freaking ·  vastly ·  badass ·  abound ·  blatantly)*
- `query S_z`:  outpost ·  innovate ·  impecc ·  blindly ·  onward ·  debilitating ·  stagnant ·  frivol  *(init:  collider ·  onward ·  applaud ·  outr ·  repreh)*
- `query R`:  Robinson ·  Franc ·  productivity · 304 · oftware ·  Williamson ·  conv ·  sanct  *(init:  Rec ·  bip ·  Robinson · forc ·  Sym)*
- `query R_z`:  Robinson ·  Franc ·  productivity · oftware ·  conv ·  Williamson · 304 · ronic  *(init:  Rec ·  Robinson · ...\n\n · ...\n · Rec)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
-  and we both had a vision to change the world⟪.⟫ Then we
- ceptions of unknown cause" is a better term.⟪ ⟫1.⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  In fact, the argument has been made⟦ before⟧  →  . on April 29,⟪ ⟫201  (0.09, h1)
-   • Show author(s) (202⟦2⟧  →   and control of proteostasis⟪⏎⏎⟫Each  (0.07, h1)
- issa Désormeaux-Pou⟦lin⟧  →   a progressive social worker named Laurent⟪ (⟫B  (0.07, h1)
-  sun sets behind a smokestack in Kansas⟦ City⟧  →   a smokestack in Kansas City⟪.⏎⏎⟫The  (0.39, h1)
-  and applies themselves," Jednorowicz⟦ notes⟧  →  ⏎⏎FALL 2014⟪⏎⏎⏎⟫Issue  (0.12, h1)
-  cultural needs that set them apart from each⟦ other⟧  →   Between Orchids & Lilies⟪⏎⏎⟫by  (0.31, h1)

#### L14 kv0 c7 (head h0) — work 0.025, rate 0.167 | cos(k, init)=0.26, cos(q, init)=0.65, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  diagnostics ·  methodologies ·  communications ·  narratives ·  Dynamics ·  characteristics ·  Characteristics ·  dynamics  *(init: 234 ·  figuring ·  justification · 134 ·  measurements)*
- `key S_z`: _criteria ·  Publications · Compatibility ·  diagnostics · .dependencies ·  recreational ·  Dynamics ·  biological  *(init:  figuring · DateFormat ·  battleground · 234 ·  strftime)*
- `key R`: ities · /language · cape · hip · folk · mens · ized · cale  *(init: ting · .googleapis · nist · InProgress · teenth)*
- `key R_z`: /language · cale · folk · cape · HIP · ities · mens · /interfaces  *(init: nist · .googleapis · ting · InProgress ·  Barcl)*
- `query S`:  burgeoning ·  rampant ·  horrific ·  looming ·  freaking ·  bizarre ·  murky ·  portraying  *(init:  petite ·  freaking ·  gigantic ·  badass ·  rampant)*
- `query S_z`:  Hayden ·  eiusmod ·  assaulted ·  portraying ·  demonic ·  Psycho ·  humanoid ·  homosexual  *(init:  gypsum ·  acne ·  vera ·  lille ·  Nike)*
- `query R`: ouce ·  surroundings ·  Daniels ·  dynamics ·  Continental ·  morning ·  continental ·  lifetime  *(init: vara · oure ·  Robinson ·  graphic · graphic)*
- `query R_z`: ouce ·  surroundings ·  Daniels ·  dynamics ·  Continental ·  continental ·  lifetime ·  morning  *(init: vara · oure ·  Robinson ·  breakout ·  graphic)*

**Top keys:**

-  CSP⏎⏎Jim Fisher (CSP Daily News /⟪ Convenience⟫ Stores)⏎⏎
-  secret deal with Colombian President Uribe, allowing US⟪ Southern⟫ Command the
-  there.⏎Among them, four are wearing the same⟪ combat⟫ant suits
-  balloon dilators and laser fibers are used through the⟪ working⟫ channels.⏎⏎
-  into complexes, get modified and eliminated. By observing⟪ dynamics⟫ of proteins
-  HIGHER FUNCTIONS A study binaryoptions brokers org⟪ Peters⟫ and P
-  when she pulls Martin out of the choir and the⟪ residential⟫ home to
-  organisms are related, the goal of genomic profiling in⟪ public⟫ health epidemi

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  your people, job, or places in⟦ your⟧  →   in case you are ignoring the⟪ interior⟫ voice  (0.18, h0)
- orail heading to the headquarters.⏎⏎At⟦ the⟧  →   monorail heading to the⟪ headquarters⟫.⏎⏎  (0.76, h0)
- , or establish a VPN tunnel into the⟦ USA⟧  →  RDC) on your USA⟪ location⟫'s  (0.37, h0)
-  javascript enabled on your internet browser to use⟦ the⟧  →  ⏎⏎The values provided by the⟪ Daily⟫ Int  (0.27, h0)
- , and no, neither public funds for⟦ a⟧  →   brought women to the Clippers'⟪ players⟫'  (0.31, h0)
-  realized that if I was wiring⟦ my⟧  →   realized was that, because⟪ regular⟫ homes  (0.32, h0)

#### L14 kv0 c20 (head h0) — work 0.025, rate 0.162 | cos(k, init)=0.54, cos(q, init)=0.80, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  unnecessarily ·  knowledgeable ·  meticulous ·  longstanding ·  wonderfully ·  sophisticated ·  disappointing ·  magnificent  *(init:  unconventional · British ·  reasonable ·  British · reasonable)*
- `key S_z`:  dedicated ·  knowledgeable ·  unnecessary · unexpected ·  Dedicated · _PENDING ·  cautious ·  unsuccessful  *(init:  sensible · reasonable · rious ·  unconventional · ankan)*
- `key R`: -looking · ness · mente · -minded · ized · LY · ly · /non  *(init: ness · -looking ·  enough · NESS · LY)*
- `key R_z`: -looking · ness · -minded · mente · ized · -but · LY · ly  *(init: -looking · ness · /un · NESS · LY)*
- `query S`:  largely ·  abound ·  somehow ·  hopefully ·  basically ·  looming ·  being ·  becomes  *(init:  …. ·  becomes ·  BE ·  becoming ·  ae)*
- `query S_z`:  are ·  be ·  becomes ·  comes ·  coming ·  is ·  been ·  that  *(init:  avec ·  BE ·  achie ·  beh ·  prov)*
- `query R`:  commercially ·  successful ·  prominent ·  soluble ·  profitable ·  Successful ·  clinically · atically  *(init:  socially ·  clinically ·  qualitative ·  normal ·  qual)*
- `query R_z`:  commercially ·  prominent ·  soluble ·  successful ·  clinically ·  different ·  profitable ·  Successful  *(init:  socially ·  clinically ·  normal ·  dimensional ·  very)*

**Top keys:**

-  you. Time seems to go by incredibly quickly and⟪ painstaking⟫ly slow
- ating costs as well as manufacturing. This option was⟪ undesirable⟫ to Guill
-  is present).⏎Tests are not needed unless you have⟪ unusual⟫ symptoms,
-  the people, and for the people. It is⟪ crucial⟫ that changes
-  dollars extra so that their children can take instruction in⟪ enriched⟫ classes like
-  You'll need to convert your energy to use⟪ regular⟫ appliances⏎⏎
- , the breaches of 2018 remained at a⟪ consistent⟫ pace compared
-  connections' skills with a simple click, seems too⟪ facile⟫ to be

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Let me quickly tell you why Indian Idol⟦ is⟧  →   Idol 4 is such a⟪ compelling⟫ show  (0.96, h0)
-  materials to be utilized and that would make⟦ it⟧  →   to make it appear to be⟪ unique⟫ from  (0.40, h0)
- Understanding your destiny is vital to forecasting what⟦ is⟧  →   we predict what exactly is inherently⟪ unpredictable⟫?⏎⏎  (0.49, h0)
-  you want to remote into.⏎⏎An even⟦ less⟧  →   on the network.⏎⏎A less⟪ secure⟫ option  (0.85, h0)
- â€™' great is that it's⟦ pretty⟧  →  , seems too facile to be⟪ useful⟫.  (0.38, h0)
-  making the code behind software, but not⟦ so⟧  →   hate it. Google is really⟪ amazing⟫ at  (0.36, h0)

#### L14 kv0 c30 (head h0) — work 0.020, rate 0.153 | cos(k, init)=0.23, cos(q, init)=0.43, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`: Vintage ·  Incorpor ·  disruptions · YNAM · _deriv ·  deficiencies ·  Vintage ·  Mobil  *(init: 89 · 890 · 90 · 880 · 130)*
- `key S_z`: _ident ·  Analog · _deriv · brids · Vintage ·  Incorpor · Disp · .dismiss  *(init: 890 · 89 ·  \n  \n · otten · LD)*
- `key R`:  &# · \x08 · â · &# · \\u · û ·  ``( ·  â  *(init: s · adder · igure ·  itself · eller)*
- `key R_z`: \x08 · û · ё · \\u ·  ([[ ·  ``( ·  &# · â  *(init: adder · want · igure · 6 ·  Congress)*
- `query S`:  freaking ·  abound ·  largely ·  squarely ·  supposedly ·  vastly ·  arguably ·  purely  *(init:  looming ·  vastly ·  freaking ·  rampant ·  murky)*
- `query S_z`:  của ·  Phill ·  \u200b\u200b ·  haystack ·  propio ·  paperback ·  visceral ·  iç  *(init:  overflow ·  outbreak ·  kunne ·  inexp ·  ledger)*
- `query R`:  &# · ...\n\n\n ·  `` ·  ...\n\n ·  â · &# · ...\n ·  […]\n\n  *(init:  ...\n · ,...\n ·  ..."\n ·  affected ·  ...\n\n)*
- `query R_z`:  &# · ...\n\n\n ·  `` ·  ...\n\n · &# ·  â · ...\n ·  […]\n\n  *(init:  ...\n · ,...\n ·  affected ·  ..."\n ·  entr)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  Saturniinae.[1] It has a⟪ wings⟫pan of
-  something about climate change or adapt, said Ana V⟪iced⟫o-C
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- ization / FRFI 211 Oct / Nov ⟪200⟫9⏎⏎
- I change my clothes, and I head towards F⟪ure⟫ai Park
- , 2015 Portland, OR⏎⏎Center for⟪ Problem⟫-Orient
-  from a heavyweight star whose remnant core exceeds the⟪ Opp⟫enheimer

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Chest Lift surgery. In most females,⟦ G⟧  →  G⟪yn⟫o  (0.59, h0)
- OL222 Experimental Molecular Biology II⏎⏎⟦M⟧  →  sembles in a cell.⏎⏎M⟪OL⟫222  (0.94, h1)
-  the pretext of humanitarian operations. In October⟦ ⟧  →  . Between April and May ⟪200⟫6  (0.33, h0)
-  recent human-induced warming, during the period⟦ ⟧  →   all heat-related deaths from ⟪199⟫1  (0.68, h0)
-  a couple of attacks which made headlines in⟦ ⟧  →   De-brief of Year ⟪201⟫8  (0.36, h0)
-  Cluster Evaluation. Emerging Infectious Diseases.⟦ ⟧  →   Emerg Infect Dis. ⟪200⟫7  (0.45, h0)

### L14 kv1

#### L14 kv1 c106 (head h3) — work 0.053, rate 0.140 | cos(k, init)=0.36, cos(q, init)=0.78, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`: “. ·  ..\n\n · ~\n\n ·  ## ·  …. ·  .. · ..\n\n · “,  *(init: !!)\n ·  ..\n\n · !! · !!\n\n · !!\n)*
- `key S_z`: \xa0\xa0\xa0 ·  \xa0 ·  · · \xa0\xa0 ·  ..\n\n ·  --> ·  :: · -->  *(init: !!. · !!)\n · .;\n · !] ·  /\n\n)*
- `key R`: /= ·  (...) · "... · /from ·  \xa0 \xa0 \xa0 \xa0 ·  ...) ·  ...)\n ·  (...  *(init: Furthermore · ...\r\n · atte · There · Also)*
- `key R_z`: FormField ·  (...) · -', · ')+ · :') · /') ·  […]\n\n ·  “[  *(init: There · “There · “If · Furthermore · “So)*
- `query S`:  abound ·  freaking ·  unfortunately ·  hopefully ·  squarely ·  HUGE ·  angst ·  scary  *(init:  HUGE ·  abound ·  angst ·  freaking ·  understandably)*
- `query S_z`:  addict ·  experi ·  alors ·  bgcolor ·  neighbor · itag ·  healer ·  juste  *(init:  seulement ·  neighbour ·  bgcolor ·  neighbor ·  addict)*
- `query R`: ...\n\n\n ·  ...\n\n · ...\n · ...\n\n · Ã ·  ...\n · ......\n\n ·  â  *(init:  ... · ... ·  … · … · ....)*
- `query R_z`: ...\n\n\n ·  ...\n\n · ...\n\n · ...\n ·  ...\n · Ã ·  â · ....\n\n  *(init:  ... · … ·  .... ·  … · ....)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  together, so don't let this article discourage you⟪!⏎⏎⟫So You
-  Most Ridiculous Thing I’ve Heard⟪⏎⏎⟫You hear
- August 3, 2013) - News⟪ -⏎⟫Switch Lights
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
- ichia coli Cluster Evaluation⏎⏎Cite This Article⟪⏎⏎⏎⟫Highlight and
- aku — solarblade @ 6:12 am⟪⏎⏎⏎⟫Track Listing

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and was characterized by deep friendship and mutual⟦ respect⟧  →   respect.⏎⏎⏎  • United States⟪⏎⏎⏎⟫     (0.49, h3)
-  plant families and have distinct features and cultural⟦ needs⟧  →   identify lilies and orchids⟪.⏎⏎⏎⟫     (0.56, h3)
-  of Living in a Solar-Powered Tiny⟦ House⟧  →  't let this article discourage you⟪!⏎⏎⟫So  (0.48, h3)
- aku no Cinderella” by a long⟦ shot⟧  →   @ 6:12 am⟪⏎⏎⏎⟫Track  (0.56, h3)
-  to provide basic military training to high school⟦ students⟧  →  000 to take military training course⟪⏎⏎⟫With  (0.86, h3)
-  22nd over and over and over⟦ again⟧  →   – Flamin’ Groovies⟪⏎⏎⏎⏎⟫In  (0.57, h3)

#### L14 kv1 c73 (head h2) — work 0.043, rate 0.115 | cos(k, init)=0.65, cos(q, init)=0.96, cos(k, q)=-0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  the · -the · the · The ·  The · >The · \tThe · THE  *(init: -the · >The · .The ·  the · The)*
- `key S_z`: THE · -the · >The · \tThe · _the · ethe ·  THE · the  *(init: -the · >The ·  the · .The · the)*
- `key R`:  same ·  aforementioned ·  entirety ·  latter · ses ·  following ·  easiest ·  simplest  *(init:  same ·  following ·  entirety ·  easiest ·  slightest)*
- `key R_z`:  following ·  easiest ·  simplest ·  same ·  general ·  smallest · tas ·  aforementioned  *(init:  following ·  easiest ·  entirety ·  same ·  slightest)*
- `query S`: ""\n · _\n · “\n\n · */\n · =\n\n · .”\n\n\n\n · =\n · ？\n  *(init: _\n · “\n\n · */\n · ==\n · =\n\n)*
- `query S_z`: ]- · “ · =\n · ""\n · ``\n · "- · -\n · ==\n  *(init: “ · ]- · =\n · 工 · ==\n)*
- `query R`: The · At · Be · Is · St · As · If · Im  *(init: The · Be · St · Is · At)*
- `query R_z`: At · Im · As · If · For · St · Is · In  *(init: Bo · Im · St · Con · At)*

**Top keys:**

-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  would be easy to promise a solution to that in⟪ the⟫ context of
-  American President Truman extended recognition to the new state,⟪ the⟫ beginning of
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  mass if sufficiently compressed would become a black hole.⟪ The⟫ Sun would
-  on examining the vari- ables described above in⟪ the⟫ Area arrangement
-  was ringing right inside my head. Being greeted in⟪ the⟫ morning by
-  and go over and talk and what not, in⟪ the⟫ middle of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a second or two what he's about⟦.⏎⏎⟧  →   this feature may be one of⟪ the⟫ best  (0.23, h2)
-  classes like “Media and Communications” or⟦ “⟧  →   take military training course⏎⏎With⟪ the⟫ enthusiastic  (0.30, h2)
-  wake up call to do something about it⟦.⏎⏎⟧  →  Related Deaths to Climate Change⏎⏎⟪The⟫ sun  (0.31, h2)
-  experience tells me that this is a mistake⟦.⏎⟧  →   can solve their problems, and⟪ the⟫ people  (0.92, h2)
-  objects as a possible astrophysical reality⟦.⏎⟧  →   to escape were first considered in⟪ the⟫   (0.26, h2)
-  us to explain first that they are cryptocurrencies⟦.⏎⏎⟧  →   have we seen those things on⟪ the⟫ Internet  (0.30, h2)

#### L14 kv1 c19 (head h3) — work 0.032, rate 0.144 | cos(k, init)=0.19, cos(q, init)=0.60, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`: ‘s · ‑ ·  -- · ® · — · ™ · -- · \xa0\xa0  *(init: Mike ·  mike ·  Mike ·  quarry ·  Donna)*
- `key S_z`: ‑ ·  -- · %; · \xa0\xa0 · -- · — · ®, · %,  *(init:  donna · indr ·  quarry ·  dirig · coil)*
- `key R`: \xa0 · \xa0\xa0\xa0 · \xa0\n · \xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0 · etc · \u200b  *(init:  etc · etc ·  viz ·  which ·  although)*
- `key R_z`: \xa0 · –– · \xa0\xa0\xa0 · \xa0\n · +- · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · ‑ · —\n\n  *(init:  although ·  etc · etc ·  which ·  viz)*
- `query S`:  understandably ·  abound ·  folks ·  vastly ·  looming ·  largely ·  hugely ·  wildly  *(init:  distinctions ·  elsewhere ·  startling ·  chiefly · -thirds)*
- `query S_z`: Aside ·  yesterday ·  Aside ·  unmist ·  consc · Yesterday ·  interess ·  Bedrooms  *(init:  teaspoons · orses · -thirds · addresses ·  ounces)*
- `query R`: \xa0 ·  — ·  -- · — ·  – · -- · \xa0\xa0 · —the  *(init:  — · — · —in · —the ·  --)*
- `query R_z`: — ·  -- ·  — ·  – · -- · —in · —the · —you  *(init:  — · —in · — ·  -- · —and)*

**Top keys:**

- oco and Susser have fueled speculation about where growth⟪--⟫both through
-  in their body? ⏎⏎Without a police presence⟪–⟫without an
- . More importantly, understand that managing a data portfolio⟪–⟫muchlike
- Determining a company’s value is a complex process⟪—⟫part science
-  very long legs underneath.⏎⏎I chose a TV unit⟪ -⟫ the L
-  The truth is, it was a long time coming⟪ --⟫ his racism
-  or our government. This process will likely take decades⟪ –⟫ but it
-  Ventus, some sudden pain was brought to Viktor⟪...⟫ This man

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  police presence–without an authoritative, trained⟦ presence⟧  →   ⏎⏎Without a police presence⟪–⟫without  (0.94, h3)
-  night cap. Comes the monsoon or⟦ Winter⟧  →   to the strict minimum to function⟪...⟫a  (0.40, h3)
-  motives... Angels, Demons, Hy⟦brids⟧  →   sudden pain was brought to Viktor⟪...⟫ This  (0.21, h3)
-  a data portfolio–muchlike a stock⟦ portfolio⟧  →   understand that managing a data portfolio⟪–⟫much  (0.58, h3)
-  make it and those to whom it is⟦ addressed⟧  →  There are two kinds of propaganda⟪ —⟫ rational  (0.81, h3)
-  overexposed." That's the Canadian⟦ way⟧  →   Doherty is also going⟪ --⟫ score  (0.45, h3)

#### L14 kv1 c96 (head h2) — work 0.028, rate 0.114 | cos(k, init)=0.61, cos(q, init)=0.95, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  T ·  C ·  M ·  c · _c ·  u · T ·  s  *(init: >S · gL · ¦R · JD · §)*
- `key S_z`:  C ·  M · _c · _ms ·  T · _M ·  s ·  c  *(init: /vnd · JD · /node · (codec · (sid)*
- `key R`:  be ·  generalize ·  correlate ·  solve · ims · be ·  accomplish · BE  *(init:  be ·  help · :\\ · -date ·  solve)*
- `key R_z`:  be ·  generalize ·  solve ·  correlate · -be ·  accomplish · BE ·  accommodate  *(init:  be ·  help ·  solve · :\\ ·  accommodate)*
- `query S`: -grand ·  fore ·  cock · /h ·  Cor ·  Ecc ·  bur · Cor  *(init:  cock ·  Ecc · /h ·  tub ·  arch)*
- `query S_z`: -grand · /con ·  hus · chor ·  Cor ·  Nut · Cor · cor  *(init: /con ·  Nut ·  hus ·  hyp · -grand)*
- `query R`: am · op · ag · ol · ro · or · ur · ide  *(init: op · am · ur · ol · an)*
- `query R_z`: ag · ol · am · op · ur · ide · ro · up  *(init: ag · ur · ol · am · op)*

**Top keys:**

-  engaged so everyone can enjoy the experience. "This⟪ could⟫ be done
- ,183 to $218,202. This possibility⟪ could⟫ regain Guill
-  of your company.⏎⏎1. Differing expectations⟪ can⟫ cause conflict
-  restaurant owner that the risk of illness is small,⟪ can⟫ be a
-  better taking them in the morning but the side affects⟪ can⟫ be horrible
-  local, wild-caught fish. While fish farming⟪ can⟫ absolutely be
-  the needed health-related metrics. Sadly, this tends⟪ to⟫ happen in
-  lifestyle factors such as stress, posture, and exercise⟪ may⟫ help to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a lily flower. Instead, an⟦ orch⟧  →   at the center of the flowers⟪ to⟫ identify  (0.68, h2)
-  often than not comparable to the large-scale⟦ monoc⟧  →  ught fish. While fish farming⟪ can⟫ absolutely  (0.33, h2)
-  of Guillermo’s distributors. One of⟦ Guill⟧  →   insurance. However, labor times⟪ would⟫ decrease  (0.08, h2)
-  and never will be.⏎⏎From here H⟦ux⟧  →   his time, Adolf Hitler,⟪ to⟫ explore  (0.37, h2)
-  to see how you get on with par⟦acet⟧  →   stress, posture, and exercise⟪ may⟫ help  (0.32, h2)
-  some really bad luck, you did get⟦ salmon⟧  →   risk of illness is small,⟪ can⟫ be  (0.21, h2)

### L14 kv2

#### L14 kv2 c77 (head h5) — work 0.045, rate 0.156 | cos(k, init)=0.62, cos(q, init)=0.74, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  mild ·  Mild ·  deep ·  pure ·  Pure ·  extreme · High ·  Perfect  *(init: High · high ·  minimum · Low ·  Low)*
- `key S_z`: Partial ·  partial · Pure · deep · .Simple ·  deepcopy ·  Mild ·  Partial  *(init: .High · high · _HIGH · High · HIGH)*
- `key R`: ness · bies · ities · (er · ity · most · -hearted · -minded  *(init: ening · (er · ened · -hearted · eners)*
- `key R_z`: (er · ness · bies · ities · Enough · -hearted · ity · most  *(init: (er · ening · eners · -hearted · caps)*
- `query S`:  purely ·  downright ·  petty ·  freaking ·  hugely ·  looming ·  HUGE ·  lofty  *(init:  freaking ·  downright ·  basically ·  HUGE ·  looming)*
- `query S_z`:  mere ·  bare ·  continual ·  fullest ·  pure ·  purely ·  tiny ·  muy  *(init:  Typical · 稍 ·  typical ·  ONLY ·  unlimited)*
- `query R`:  convention · utch ·  Fuller ·  Farrell · permalink · GLOBALS · ++++++++ · (er  *(init:  Small ·  Big ·  Large ·  Middle ·  Tiny)*
- `query R_z`:  convention · utch ·  Fuller · central · heits · permalink · GLOBALS ·  ”\n\n  *(init:  Small ·  Big ·  Middle ·  Tiny ·  Large)*

**Top keys:**

-  might think.⏎⏎Because I know so many would-be⟪ tiny⟫ house owners
-  part of Saskatchewan’s school curriculum exemplifies the Canadian⟪ elite⟫’s embrace
-  the smoldering cauldron of leaf medi⟪ocr⟫ity and
-  shell of the original recipe. But bringing back the⟪ raw⟫ egg,
-  him. But they are mourning his loss of "⟪free⟫ speech."⏎⏎⏎
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
-  populace.⏎⏎To do this he uses a well-known⟪ master⟫ of propaganda
-  secret deal with Colombian President Uribe, allowing US⟪ Southern⟫ Command the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you!⏎⏎So You Think You Want A⟦ Solar⟧  →   It turns out that this solar⟪ tiny⟫ house  (0.76, h5)
-  back to the cocktail world.⏎⏎The reason⟦ the⟧  →   it is possible to bring the⟪ raw⟫ egg  (0.42, h5)
-  always have Me." Nothing at all concerning⟦ the⟧  →   nothing should be done for the⟪ poor⟫ on  (0.39, h5)
- Less Vocal)⏎  9. Stard⟦ust⟧  →    4. Stardust⟪ Light⟫ (  (0.86, h5)
-  if you’re giving the company to a⟦ family⟧  →   mind than potential buyers, family⟪ successors⟫,  (0.93, h5)
-  Saskatchewan’s school curriculum exemplifies the Canadian⟦ elite⟧  →   school curriculum exemplifies the Canadian⟪ elite⟫’s  (0.63, h4)

#### L14 kv2 c94 (head h5) — work 0.021, rate 0.133 | cos(k, init)=0.42, cos(q, init)=0.79, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  final ·  extremely ·  maximum ·  Final ·  major ·  comprehensive ·  completely ·  exceptionally  *(init:  swiftly ·  accurately ·  strongly ·  quickly ·  rapidly)*
- `key S_z`: final ·  Final ·  final · (final · Final ·  FINAL ·  definit ·  Highest  *(init: iously ·  accurately · fully ·  quickly ·  rapidly)*
- `key R`: mente · (er · ly ·  enough · -minded · LY · -hearted · ebin  *(init: ely ·  enough · ily · WAYS · ly)*
- `key R_z`: (er · mente · ly ·  enough · -minded · LY · Enough · -hearted  *(init: ely · WAYS · ily ·  enough · ELY)*
- `query S`:  aforementioned ·  encompasses ·  ensued ·  showcases ·  thereafter ·  ramifications ·  whatsoever ·  represents  *(init:  abound ·  ensued ·  onslaught ·  whatsoever ·  albeit)*
- `query S_z`:  нет ·  represents · .exists · /questions · .SetText ·  alguna · .iteritems · SetText  *(init:  masih · .iteritems · .exists ·  removes ·  нет)*
- `query R`:  very ·  completely ·  greatly ·  nearly ·  virtually ·  huge ·  relatively ·  totally  *(init:  greatly ·  very ·  relatively ·  largely ·  extremely)*
- `query R_z`:  very ·  completely ·  relatively ·  greatly ·  virtually ·  nearly ·  basically ·  huge  *(init:  very ·  relatively ·  greatly ·  largely ·  extremely)*

**Top keys:**

-  then be; eating raw eggs does not expose a⟪ normal⟫ healthy person
-  from Singh is Kinng with an Irish jig.⏎⏎⟪Instant⟫ly An
- us will take something different to you. Precis⟪ely⟫ what is
-  what He's doing in the here and now."⟪ Essentially⟫, He
-  and incidences of, crime. Indeed, a⟪ long⟫-established relationship
-  natural Clomid,”⏎    As they work in⟪ pretty⟫ much an
-  trash on a 23 man roster. Sorry.⟪ Total⟫ trash,
-  Sonora began to expand and grow due to a⟪ large⟫ retailer whose

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ences of, crime. Indeed, a⟦ long⟧  →  , crime. Indeed, a⟪ long⟫-established  (0.88, h4)
-  feelings of responsibility for her sibling and a⟦ long⟧  →   responsibility for her sibling and a⟪ long⟫-distance  (0.95, h4)
-  or concentrating. It can have can have⟦ long⟧  →  . It can have can have⟪ long⟫ term  (0.89, h4)
- . The truth is, it was a⟦ long⟧  →   truth is, it was a⟪ long⟫ time  (0.94, h4)
-  unlikely you would die from it. The⟦ general⟧  →   would die from it. The⟪ general⟫ consensus  (0.68, h4)
-  applications.⏎⏎In the News⏎⏎How a⟦ large⟧  →  In the News⏎⏎How a⟪ large⟫ protein  (0.87, h4)

#### L14 kv2 c11 (head h4) — work 0.019, rate 0.167 | cos(k, init)=0.31, cos(q, init)=0.66, cos(k, q)=+0.59

**Lens reads (trained; init in parentheses):**

- `key S`:  SV · conv · OV · Ros · Conv ·  jul · Cro · SV  *(init: Fin · INF · 171 · Kin · Mo)*
- `key S_z`: .conv ·  Yam · (rv · SAM · conv ·  seo · _sw ·  CAR  *(init: Kin · 966 · riel · _floor ·  ministers)*
- `key R`:  herself ·  himself · bern · rij · ains · abel · bin · ’d  *(init: ously · 13 · 6 · 16 · 17)*
- `key R_z`: bern · rij ·  fucking ·  ethereum · abel · ase · ain · bin  *(init: 13 · 16 · 17 · 6 · 7)*
- `query S`:  freaking ·  socio ·  kinda ·  fucking ·  shimmer ·  chiropr ·  cyber ·  decentral  *(init:  petty ·  freaking ·  shimmer ·  precious ·  overflowing)*
- `query S_z`: .collider ·  SAM ·  extrav ·  rico ·  crem ·  sarcast ·  sanct ·  gastro  *(init:  fluct ·  surpass ·  substant ·  absolut ·  immac)*
- `query R`: olum · oll · iss ·  TBD · be · ij · pper · clar  *(init: ocker ·  Firstly · -between ·  &= · arkan)*
- `query R_z`: olum · oll · iss ·  TBD · pper · gf ·  boils · clar  *(init: ocker · -between ·  operational ·  geological · 과)*

**Top keys:**

-  Wakatte Kurenai January 19,⟪ ⟫2013
-  the possible culprits. Similarly, in September⟪ ⟫2019
-  militarization / FRFI 211 Oct / Nov⟪ ⟫2009
-  to work out your individual recommended daily intake.⏎⏎Step⟪ ⟫1:
- By William Peacock, Esq. on April⟪ ⟫29,
- empniak and van ryn. Thats⟪ ⟫10 pieces
- ery Cross Reviews⏎⏎  • Tatiana⏎   ⟪ ⟫2019
-  your data. ⏎⏎We started this process in⟪ ⟫

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  against Russia, announced it would be sending⟦ ⟧  →  , announced it would be sending⟪ ⟫200  (0.90, h4)
-  This month in December, we saw over⟦ ⟧  →   in December, we saw over⟪ ⟫500  (0.87, h4)
-  the 1037 APPLYING JAVA Page⟦ ⟧  →  1037 APPLYING JAVA Page⟪ ⟫106  (0.70, h4)
-  that now has 65K views and⟦ ⟧  →   has 65K views and⟪ ⟫200  (0.67, h4)
-  Peacock, Esq. on April⟦ ⟧  →  , Esq. on April⟪ ⟫29  (0.89, h4)
- , four nits to pick:⏎⏎ ⟦ ⟧  →   nits to pick:⏎⏎ ⟪ ⟫1  (0.70, h4)

#### L14 kv2 c21 (head h4) — work 0.015, rate 0.164 | cos(k, init)=0.27, cos(q, init)=0.49, cos(k, q)=+0.63

**Lens reads (trained; init in parentheses):**

- `key S`:  big ·  rampant ·  squarely ·  badly ·  ripe ·  bigger ·  petty ·  powerful  *(init:  reasonable ·  good ·  Good ·  important · reasonable)*
- `key S_z`:  Tray ·  real ·  tray ·  Petty ·  Better ·  rash ·  Busy · Better  *(init:  reasonable · reasonable ·  présent · OULD · \telse)*
- `key R`:  and · (er ·  ([[ · /high ·  enough · —or · /dist · /new  *(init: ness · izable · mente · /not ·  enough)*
- `key R_z`: (er ·  and ·  ([[ · —or ·  enough · —and · /high · /dist  *(init: /not · izable · ness · て ·  guest)*
- `query S`:  lofty ·  greatly ·  HUGE ·  nearing ·  vastly ·  squarely ·  downright ·  constantly  *(init:  largely ·  lofty ·  exceedingly ·  tremendous ·  downright)*
- `query S_z`: SUCCESS ·  taller ·  SUCCESS ·  tallest ·  McInt ·  Quickly ·  treasurer ·  loudly  *(init: great · \tcommon ·  uncommon · perfect · -simple)*
- `query R`: s · une ·  matchmaking ·  inaccurate ·  early · orgen · unc ·  accurately  *(init:  achievable · sville ·  accurately ·  feasible ·  consistent)*
- `query R_z`: s · une ·  matchmaking ·  inaccurate · orgen ·  early ·  accurately · unc  *(init:  achievable ·  accurately · sville ·  feasible ·  consistent)*

**Top keys:**

- When it became time to drill, just how vac⟪uous⟫ the surface
-  held, and it's nowhere near as pith⟪y⟫ as Todd
- , mainly chairs and tables, which would sell at⟪ premium⟫ prices.
-  do for her birthday. Our house is way too⟪ small⟫ to do
-  the reader or listener. These associations increase the effective⟪ impact⟫ of your
-  getting food poisoning, or salmonella, is too⟪ high⟫ and it
-  of getting money is concerned, especially if it comes⟪ easy⟫ and fast
-  Huxley discusses how propaganda was exploited with frightening⟪ effectiveness⟫ under Hitler

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  clearly the star. It’s just as⟦ clear⟧  →   star. It’s just as⟪ clear⟫ that  (0.78, h4)
-  obsessing over him too much and too⟦ soon⟧  →   over him too much and too⟪ soon⟫,  (0.48, h4)
-  her birthday. Our house is way too⟦ small⟧  →  . Our house is way too⟪ small⟫ to  (0.75, h4)
-  and it's nowhere near as pith⟦y⟧  →  's nowhere near as pith⟪y⟫ as  (0.56, h4)
- 35” to make up for in leg⟦ height⟧  →   to make up for in leg⟪ height⟫.⏎⏎  (0.58, h4)
-  "Certainly, price point for kids is⟦ important⟧  →  , price point for kids is⟪ important⟫ as  (0.61, h4)

### L14 kv3

#### L14 kv3 c81 (head h6) — work 0.029, rate 0.157 | cos(k, init)=0.38, cos(q, init)=0.72, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`: Ak ·  Ak ·  ak · Cro ·  DP · Tam ·  SV ·  lamin  *(init: """\n\n\n · 111 · 121 · .”\n\n\n\n · ".\n\n\n\n)*
- `key S_z`: Tam ·  ROS ·  Alg ·  EL ·  Tam ·  Templ · Alg ·  RAD  *(init: antis · .”\n\n\n\n · (mon · }.${ · ensor)*
- `key R`: â ·  Nation · ô · iod · ian ·  remainder · 2 · ?\n\n\n\n  *(init: igure ·  Territory · acci · .unbind · Scalars)*
- `key R_z`:  Nation · iod · ô · VL ·  Slayer · profession · ery · obl  *(init:  Territory · igure · /cop · .unbind · Scalars)*
- `query S`:  looming ·  freaking ·  vastly ·  abound ·  outright ·  solely ·  downright ·  glorious  *(init:  freaking ·  vastly ·  looming ·  petty ·  abound)*
- `query S_z`:  mest ·  spas ·  ensl ·  oversees ·  panc ·  pel ·  egreg ·  aftermath  *(init:  stagnant ·  impecc ·  stutter ·  petty ·  impass)*
- `query R`:  fib ·  bil · ients ·  tess ·  Aur ·  Tur ·  ath ·  tur  *(init:  Mer ·  Marsh ·  practically ·  IPC · StreamReader)*
- `query R_z`:  fib ·  bil · ients ·  tess ·  Aur ·  Tur ·  Ol ·  ath  *(init:  Mer ·  Marsh · StreamReader ·  practically · MSC)*

**Top keys:**

-  and it helps that they've known each other for⟪ ⟫11 years
-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  your data. ⏎⏎We started this process in⟪ ⟫
- ery Cross Reviews⏎⏎  • Tatiana⏎   ⟪ ⟫2019
-  you? Probably you were under the influence of a⟪ Uran⟫us transit
- SBWIRE) -- 12/26/⟪201⟫2 --
-  means well trained up on this because this is my⟪ ⟫1st
- ian people, one person at a time, through⟪ ⟫1)

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . –  chrisaycock Jan⟦ ⟧  →    chrisaycock Jan⟪ ⟫15  (0.89, h7)
-  cally over the past 50 years⟦,⟧  →  , etc.," says Darren⟪ Tr⟫ist  (0.38, h6)
-  your individual fate or destiny. As soon⟦ as⟧  →   a Uranus transit. When⟪ Uran⟫us  (0.26, h6)
-  mergers or acquisitions. Being a part⟦ of⟧  →   consolidating with larger companies through⟪ merg⟫ers  (0.43, h6)
-  put on an outstanding performance. The same⟦ weekend⟧  →   own. ⏎⏎Recently,⟪ Trev⟫oy  (0.20, h6)
- LAN IP Address" –  Matt Jun⟦ ⟧  →   Address" –  Matt Jun⟪ ⟫4  (0.52, h7)

#### L14 kv3 c120 (head h6) — work 0.026, rate 0.130 | cos(k, init)=-0.02, cos(q, init)=-0.06, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`:  {}. ·  (). ·  warp · +, ·  Mama ·  bumper ·  ($) ·  diesel  *(init:  Sally ·  EC ·  openness ·  Johannes ·  banks)*
- `key S_z`:  '*. · /**/*. ·  {}. · +, ·  /. ·  {}; ·  "*. · ‚  *(init:  opens ·  openness ·  EOS ·  Johannes ·  Keynes)*
- `key R`:  &# · \x08 · \text · `` · © · <!-- · âm ·   \n  \n  *(init: ier ·  fortune · oded · egan · ode)*
- `key R_z`: arty · <!-- · © · été · erin · \text · Impl · auses  *(init: ier ·  fortune · Arrange ·  amused · egan)*
- `query S`:  supposedly ·  desperately ·  vastly ·  abound ·  hopefully ·  understandably ·  downright ·  sadly  *(init:  Pi · ">\\ · Pi · _RO · UI)*
- `query S_z`:  dearly ·  sincer ·  pathetic ·  stagnant ·  supposedly · 稍 ·  desperately ·  juxtap  *(init: (tags · (op · (audio · (plot · (pdf)*
- `query R`:  pip · (er · ço ·  marginalized · mus ·  UserManager · &# · iped  *(init:  ** · ses · EEEE ·  politically · ピ)*
- `query R_z`:  pip · \xa0 · &# · \x92 · iped · mus · (er ·  alone  *(init:  ** · EEEE ·  politically · ピ ·  Naturally)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
- Site Menu ▼⏎⏎Crimes Against Tourists⟪⏎⏎⟫Guide No
-  and we both had a vision to change the world⟪.⟫ Then we
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Esq. on April 29,⟦ ⟧  →  . on April 29,⟪ ⟫201  (0.40, h6)
-  Kurenai January 19,⟦ ⟧  →  urenai January 19,⟪ ⟫201  (0.58, h6)
- Salivary stones are present in about⟦ ⟧  →  ary stones are present in about⟪ ⟫1  (0.47, h6)
- -04-20 20:21⟦⏎⏎⟧  →  -20 20:21⟪⏎⏎⟫     (0.23, h6)
- 43 pages.⏎Academic literature review⏎⟦ ⟧  →  ization⏎⏎Academic article⏎⟪ ⟫ •  (0.18, h6)
-  after her before returning my attention to H⟦aze⟧  →  's Bells RP part II⟪⏎⏎⟫Jo  (0.16, h6)

#### L14 kv3 c33 (head h7) — work 0.023, rate 0.158 | cos(k, init)=0.29, cos(q, init)=0.62, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  Viktor ·  Clemson ·  WikiLeaks ·  Coach ·  Yoga ·  Mama ·  Panasonic ·  LSU  *(init:  Molly · 882 ·  Nag · 592 · 884)*
- `key S_z`:  Shannon ·  olan ·  WikiLeaks ·  OleDb ·  Sidney ·  Zac ·  Nike ·  Lynn  *(init:  Nur ·  Pend ·  Rutgers ·  Sage ·  Mormon)*
- `key R`: ita · neath · ankind ·  rumours · ische · ()', ·  kidding ·  entire  *(init:  otherwise ·  Otherwise ·  OTHERWISE ·  anytime · -sama)*
- `key R_z`: ita · _OK · ()', ·  karena · ovo ·  rumours · CoreApplication · neath  *(init:  Otherwise ·  otherwise ·  OTHERWISE ·  anytime ·  quelque)*
- `query S`:  freaking ·  basically ·  interviewing ·  Ironically ·  squarely ·  somehow ·  showroom ·  headquarters  *(init:  squarely ·  gigantic ·  ostensibly ·  profoundly ·  rampant)*
- `query S_z`:  interviewing ·  Interview ·  interviewed ·  Congressman ·  vibration ·  Collider ·  Coach ·  congregation  *(init:  seated ·  patents ·  fluorescent · contained ·  headquartered)*
- `query R`:  the ·  Mrs ·  somebody ·  Team ·  someone ·  everyone ·  Mr · ades  *(init:  the · ita · ITA ·  General · abe)*
- `query R_z`:  the ·  Sym ·  Mrs ·  everyone ·  Chef ·  Professor ·  Dr ·  Team  *(init:  the · ita ·  General · ITA ·  underlying)*

**Top keys:**

-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This
-  similar title.smoke⏎⏎Predator of Flame⏎⏎⟪Laura⟫ awoke
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
- orsements is to browse people's profiles. Consider⟪ Todd⟫'s LinkedIn
- . Everyone is living together at Fraser's Ridge.⟪ Jamie⟫ gets called
- .⏎⏎"Youtube just changed their layout again," said⟪ Carey⟫. "
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  it's nowhere near as pithy⟦ as⟧  →   browse people's profiles. Consider⟪ Todd⟫'s  (0.51, h6)
-  across the colony.⏎⏎For jogging my childhood⟦ memory⟧  →   Saturday for instance. Both hosts⟪ Huss⟫ain  (0.24, h7)
-  And last week, the Conservative government,⟦ which⟧  →  peacekeepers.” Now Prime Minister⟪ Harper⟫ describes  (0.57, h7)
-  be more mature. I hope that's⟦ right⟧  →  7)⏎⏎  • Hiya⟪ Claire⟫,  (0.79, h7)
-  house was on fire!⏎Recalling her⟦ training⟧  →  ⏎⏎Predator of Flame⏎⏎⟪Laura⟫ a  (0.57, h7)
- ?"⏎The man chuckled and then laughed,⟦ messing⟧  →   some sudden pain was brought to⟪ Viktor⟫...  (0.38, h7)

#### L14 kv3 c99 (head h6) — work 0.022, rate 0.168 | cos(k, init)=0.58, cos(q, init)=0.52, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  laptop ·  pizza · (grid ·  battery ·  movie ·  radio ·  blockchain ·  airport  *(init:  women ·  farm · Women ·  tree · (tree)*
- `key S_z`: -radio ·  radio ·  laptop · (schema ·  pizza ·  college · Radio · _radio  *(init:  radio ·  horse · -radio · Women · (grid)*
- `key R`: -specific · -only · ized · folk · -related · -based · woman · men  *(init: borne · -related · Anywhere · -grade · roll)*
- `key R_z`: folk · keeping · borne · -only · ized · iers · -specific · pile  *(init: borne · -grade · elling · -related · bird)*
- `query S`:  largely ·  film ·  guitar ·  guitars ·  paints ·  films ·  rocking ·  art  *(init:  freaking ·  blockbuster ·  scary ·  grocery ·  psychiatric)*
- `query S_z`:  films · (images ·  film ·  game ·  Game ·  Image ·  guitars ·  music  *(init:  trading ·  comic ·  telecom ·  spinal ·  fences)*
- `query R`: agal · cart · atura · toy · wine · erca ·  Galaxy · (pol  *(init:  recreational ·  physical ·  pol · ery · acad)*
- `query R_z`: agal · atura · cart · (pol · toy · wine ·  Galaxy ·  recreational  *(init:  recreational ·  physical ·  grid ·  pol ·  Tower)*

**Top keys:**

-  not skip on my promise to continue the series on⟪ game⟫ writing on
-  night. You call the police.⏎⏎We turn to⟪ police⟫ because we
-  between being kid tolerant and kid friendly." Indeed,⟪ restaurant⟫ operators f
-  to build a team that is meant for vintage-era⟪ hockey⟫. What
- ch off others or the government. However, the⟪ church⟫ of that
-  Problem of Crimes Against Tourists⏎⏎This guide addresses⟪ tourist⟫ crime,
- ⏎⏎I do know how to connect remotely to another⟪ Server⟫ running Windows
-  mutual respect. Both countries are vibrant democracies whose⟪ political⟫ and legal

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , such as your business quickly scans the⟦ blog⟧  →   as your business quickly scans the⟪ blog⟫osphere  (0.83, h6)
-  as the main source of our country’s⟦ food⟧  →   main source of our country’s⟪ food⟫.  (0.69, h6)
-  would otherwise have no interest in joining the⟦ military⟧  →   have no interest in joining the⟪ military⟫,  (0.56, h6)
-  others or the government. However, the⟦ church⟧  →   the government. However, the⟪ church⟫ of  (0.72, h6)
-  on my promise to continue the series on⟦ game⟧  →   promise to continue the series on⟪ game⟫ writing  (0.74, h6)
- . Both countries are vibrant democracies whose⟦ political⟧  →   countries are vibrant democracies whose⟪ political⟫ and  (0.87, h6)

### L14 kv4

#### L14 kv4 c11 (head h8) — work 0.017, rate 0.173 | cos(k, init)=0.55, cos(q, init)=0.69, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  ceramic ·  Turbo ·  Colombian ·  psychedelic ·  Tamil ·  Catholics ·  Ceramic ·  jelly  *(init:  Bristol ·  Chattanooga ·  Saddam ·  Spielberg ·  Tara)*
- `key S_z`:  Puerto ·  ceramic ·  jelly ·  Ceramic ·  Tamil ·  asthma ·  volcanic ·  Croatia  *(init:  Chattanooga ·  Mig ·  Cobra ·  Toshiba ·  Spielberg)*
- `key R`: -only · -related · /G · -based · /C · -type · /L · ’s  *(init:  vars · MD · abad · beth · иль)*
- `key R_z`: -only · /G · walker · -related · /J · -based · /C · ´s  *(init:  vars · MD · иль · beth · ')->)*
- `query S`:  largely ·  arguably ·  somehow ·  hopefully ·  looming ·  abound ·  sadly ·  ultimately  *(init:  freaking ·  hopefully ·  badass ·  HUGE ·  somehow)*
- `query S_z`:  viele ·  eventual ·  literal ·  redux ·  amongst ·  legitimately ·  literally ·  mayor  *(init:  redux ·  underrated ·  finalists ·  Shaun ·  gaan)*
- `query R`: abe ·  μ ·  tid · » · rw · ignon · OU ·  Ele  *(init:  the ·  another ·  these · ———————— · imu)*
- `query R_z`:  μ · rw · abe ·  tid · OU · 자 ·  meteor ·  Mari  *(init:  the · imu ·  Baby · ###### · upon)*

**Top keys:**

- only $10⏎Minimum option price⏎⏎How does⟪ binary⟫ options brokers
- . Everyone is living together at Fraser's Ridge.⟪ Jamie⟫ gets called
- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This
- (Linnaeus, 1758)⏎⏎The⟪ Luna⟫ Moth
-  song that IS tied to the series and is about⟪ Rock⟫ Lee (
-  had originally been used by other compilers, aside from⟪ QB⟫. It
- ⏎⏎Last quarter I pointed out the biggest difference between⟪ EA⟫ and Activ

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  hockey/pop music analogy, does this mean⟦ Sidney⟧  →   music analogy, does this mean⟪ Sidney⟫ Crosby  (0.85, h9)
- , Tru Def made his debut at⟦ SX⟧  →  u Def made his debut at⟪ SX⟫SW  (0.99, h9)
-  leech off Activision anymore, CEO⟦ Bobby⟧  →   off Activision anymore, CEO⟪ Bobby⟫ Kot  (0.98, h9)
-  editor about the "thought police." And⟦ Pope⟧  →   the "thought police." And⟪ Pope⟫hat  (0.93, h9)
-  the beliefs and values the greater disruptive the⟦ Uran⟧  →   were under the influence of a⟪ Uran⟫us  (0.30, h9)
-  containing a black hole was found by Karl⟦ Schwar⟧  →   black hole was found by Karl⟪ Schwar⟫zs  (0.81, h9)

#### L14 kv4 c91 (head h9) — work 0.016, rate 0.165 | cos(k, init)=0.33, cos(q, init)=0.55, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`:  our ·  Our · Our · Her ·  my ·  Her ·  some ·  her  *(init: “Our · Our · His · /her · “My)*
- `key S_z`: Her ·  Her ·  Our · “Our · Our · 我们 · Their ·  ours  *(init: _hw · “Our · /demo · Enum · herit)*
- `key R`: /her ·  particular · xious · /she · ergy · ther · athers · -même  *(init:  own · /her ·  behalf ·  Own · Her)*
- `key R_z`: /her ·  particular · xious · ther · /she · athers · ergy · -même  *(init: /her ·  own ·  behalf · :');\n · Her)*
- `query S`:  abound ·  largely ·  basically ·  mainly ·  arguably ·  somehow ·  rampant ·  kinda  *(init:  somehow ·  kinda ·  basically ·  freaking ·  HUGE)*
- `query S_z`:  weave ·  anyhow ·  meanwhile ·  weaving ·  shear ·  slew ·  ours ·  flesh  *(init:  noe ·  please ·  Please ·  Weed ·  ours)*
- `query R`:  the ·  our ·  their ·  each ·  a ·  these ·  this ·  one  *(init:  our ·  Our ·  his ·  their ·  the)*
- `query R_z`:  the ·  each ·  their ·  our ·  a ·  these ·  this ·  one  *(init:  our ·  Our ·  their ·  OUR ·  His)*

**Top keys:**

-  of these data structures already have their own lock.⟪ My⟫ proposal is
-  about the passive generation of income through cryptocurrencies, and⟪ all⟫ you have
-  difficult to identify and protect from potential threats. From⟪ some⟫ recent attacks
-  Haiti have focused on large programs and government intervention.⟪ My⟫ experience tells
- I will find a way⏎To get to you⟪ some⟫ day.⏎
-  or listener. These associations increase the effective impact of⟪ your⟫ message overall
-  company.Guillermo’s second option came from⟪ one⟫ of the
-  peace or pacification in this context is that normally⟪ our⟫ mind is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  obsessive concern with the future. This means⟦ that⟧  →   in this context is that normally⟪ our⟫ mind  (0.49, h9)
-  to pierce from the toop surface⟦ all⟧  →  ce from the toop surface⟪ all⟫ the  (0.91, h9)
-  the money given to the poor. Indeed⟦,⟧  →   upcoming burial; in response,⟪ His⟫ disciple  (0.45, h9)
-  to maintain consistency across different data structures.⏎⏎⟦     ⟧  →   already have their own lock.⟪ My⟫ proposal  (0.41, h9)
-  these values usually reflects the fair market value⟦ of⟧  →   assurance that the result accurately reflects⟪ your⟫ company  (0.19, h9)
-  WAS ADDICTED TO ⏎      IT⟦.⟧  →   when he was five. But⟪ our⟫ sources  (0.17, h9)

#### L14 kv4 c115 (head h9) — work 0.016, rate 0.150 | cos(k, init)=0.22, cos(q, init)=0.57, cos(k, q)=+0.82

**Lens reads (trained; init in parentheses):**

- `key S`:  belong ·  officially ·  arguably ·  yesterday ·  sadly ·  hopefully ·  lately ·  unfortunately  *(init:  ;\n\n\n · :" · )]\n\n · ...\n\n\n\n\n\n · "\r\n\r\n\r\n)*
- `key S_z`: >>>>>>>> ·  interes · /xhtml · signin ·  embark ·  \u200b\u200b ·  .' ·  Chall  *(init:  ;\n\n\n · :")\n · lude · zn · :")*
- `key R`:  \u200b · \ufeff · \u200b · <![ ·  » · ️ ·  #\n\n ·  ■  *(init:  respons ·  Respons ·  yourselves · respons ·  ·)*
- `key R_z`:  \u200b ·  ■ · \ufeff · <![ · :** ·  » ·  #\n\n · \u200b  *(init:  respons ·  volum · *( ·  n · respons)*
- `query S`:     \r\n    \r\n ·  lately ·  amidst ·  \u200b\u200b · ´s ·  nowadays · ‘s ·  officially  *(init:  !\n\n ·  ;\n\n ·  :\n\n ·  ?\n\n · )]\n\n)*
- `query S_z`:     \r\n    \r\n ·  /> · 》 · expect · >>>>>>>> ·  \n    \n ·   \n    \n · \n\n\n\n\n\n\n\n\n  *(init: GMT · hof · IRECT · _Id ·  SOS)*
- `query R`:  \u200b ·  » · \u200b · 【 · \ufeff · ¶ ·  cbd · <![  *(init:  · · xac ·  » ·  ├ · ăr)*
- `query R_z`: 【 ·  \u200b · \ufeff · \u200b ·  » · ¶ · 】 ·  cbd  *(init:  · · redirect · xac · 下 ·  Nos)*

**Top keys:**

-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
- ⏎⏎⏎Page 29 of 75⏎⏎2 ⟪8⟫ • R
-  and copy the desired format.⏎⏎EID Johnson JR⟪.⟫ Escher
-  July 7, 2020,⏎⏎Next Article⟪:⟫ Ethics in
-  Test is 1hr duration.⏎Start Test⏎⏎⟪  ⟫ Time Left
- ley on propaganda and why we fall for it⏎⏎⟪Reading⟫ through Ald
-  Download⏎Last checked : 21 Minutes ago!⏎⏎⟪The⟫ Fiery
-  US-China trade war Us china trade war start.⏎⏎⟪Us⟫ china trade

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- only $10⏎Minimum option price⏎⏎⟦How⟧  →  10⏎Minimum option price⏎⏎⟪How⟫ does  (0.74, h9)
- . needs China more than vice versa.⏎⏎⟦Timeline⟧  →   Us china trade war start.⏎⏎⟪Us⟫ china  (0.17, h9)
-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  ⟪Ele⟫ven  (0.39, h9)
- ⏎    5020 Bergen⏎⏎pro⟦te⟧  →   5020 Bergen⏎⏎pro⟪te⟫ome  (0.88, h9)
- th, Megan McCarty141.jpg⏎⟦Act⟧  →   Megan McCarty141.jpg⏎⟪Act⟫ias  (0.82, h9)
-  only 2-3 years;⏎⏎G⟦yn⟧  →  Gyn⟪o⟫ nipples  (0.18, h9)

#### L14 kv4 c24 (head h9) — work 0.015, rate 0.164 | cos(k, init)=0.28, cos(q, init)=0.51, cos(k, q)=+0.64

**Lens reads (trained; init in parentheses):**

- `key S`:  solely ·  brazil ·  consciously ·  blatantly ·  aiding ·  sometimes ·  theoret ·  awhile  *(init:  manually ·  manual ·  Madrid ·  centrally ·  CAT)*
- `key S_z`:  brazil ·  bidding ·  shepherd ·  Kerry ·  userInput ·  shalt ·  dataType · .userService  *(init:  manually ·  Madrid ·  manual · マ · <meta)*
- `key R`: lessly ·  him · ingly · /render · ily · lify ·  either · ся  *(init:  be · thinkable ·  make · accom ·  econom)*
- `key R_z`: lessly · /render · lify ·  him · ingly · ily · sit ·  either  *(init:  be ·  make ·  reinforce ·  strengthen ·  improve)*
- `query S`:  ideology ·  solely ·  largely ·  mainly ·  blatantly ·  psyche ·  consciously ·  CNS  *(init:  m ·  mandates ·  user ·  b ·  ni)*
- `query S_z`:  CNS ·  CIA ·  rover ·  learner ·  ua ·  Taiwan ·  brazil · /license  *(init:  ni · ;m · 并 ·  cou ·  pas)*
- `query R`:  \u200b\u200b · isters ·  maken ·  greatly · ister ·  redesign · oya · aid  *(init:  make · ename · aid ·  reason ·  actually)*
- `query R_z`:  \u200b\u200b ·  maken · isters ·  greatly ·  redesign · ister · oya · ily  *(init:  make ·  actually · ename · make ·  reason)*

**Top keys:**

-  is in bed with Leaf organization, so they just⟪ puppet⟫ what the
-  the United States, although the information provided here will⟪ no⟫ doubt benefit
-  there, so there is no problem even if I⟪ head⟫butt her
- 19:10⏎⏎If your office is expecting to⟪ remote⟫ into another
-  to modern methods of communication, it is possible to⟪ mechan⟫ize the
-  particular plant they are on. These caterpillars⟪ tend⟫ to be
-  countries with underdeveloped infrastructures, which also⟪ tends⟫ to involve
-  to make sure you have the facts, so you⟪ can⟫ make an

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  During the Reagan administration, relations not only⟦ flour⟧  →   Reagan administration, relations not only⟪ flour⟫ished  (0.87, h9)
-  my eyes, and my field of vision⟦ wid⟧  →  , and my field of vision⟪ wid⟫ens  (0.97, h9)
-  from 18 September, the US has⟦ re⟧  →  18 September, the US has⟪ re⟫organ  (0.93, h9)
-  sure you have the facts, so you⟦ can⟧  →   have the facts, so you⟪ can⟫ make  (0.76, h9)
- . But over time, our strategic objectives⟦ broad⟧  →   over time, our strategic objectives⟪ broad⟫ened  (0.87, h9)
-  net, it may take a while to⟦ syn⟧  →   it may take a while to⟪ syn⟫ch  (0.92, h9)

### L14 kv5

#### L14 kv5 c65 (head h10) — work 0.030, rate 0.120 | cos(k, init)=0.53, cos(q, init)=0.88, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`: ."""\n\n · """\r\n\r\n · """\n\n · """\n\n\n · ."\n\n\n · ."""\n · ."\r\n · "\n\n\n  *(init:  Sarah · Sarah ·  }},\n ·  \t\n ·  princess)*
- `key S_z`: .Filter · (gray ·  """\n\n · \n    \n\n · __(\n ·  [[" ·  "{\\" · ."""\n\n  *(init: \xa0\n ·  }},\n · .*;\n\n ·  Ginger ·  "";\n\n)*
- `key R`: This ·     · anking ·  Portions · Earlier ·    · TED · Inc  *(init: This · Within · gree · • · .loads)*
- `key R_z`: This · TED · Earlier ·  Portions · While · anking · Using · ###  *(init: This · Could · Within · Si · With)*
- `query S`:  Coll ·  Comb ·  Crab ·  Freder · _cr · Gr ·  CFG · -det  *(init: _cr ·  Coll · _coll ·  Cro · _crypto)*
- `query S_z`:  Freder ·  Mehr ·  CFG ·  Garc ·  CR · -det ·  McGr ·  Comb  *(init:  Freder ·  Mehr ·  zd ·  Coll ·  zw)*
- `query R`:  hid · him ·  foo ·  l · az ·  sens ·  pare ·  valid  *(init:  graves ·  ...\r\n ·  ...)\n ·  inline ·  River)*
- `query R_z`:  sens ·  hid ·  foo ·  cout ·  term ·  valid · *', ·  LH  *(init:  verse ·  concat ·  nurs ·  selectable ·  inline)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- , 2013) - News -⏎Switch Lights⟪⏎⏎⟫The lights
- ⏎⏎Please enter a legal issue and/or a location⟪⏎⏎⟫Find a
- Maple Leaf Hell⏎⏎12,202pages on⟪⏎⟫this wiki
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •
-  impacted becuase of global FSNamesystem lock⟪⏎⏎⏎⏎⟫    •
- 2014⏎⏎⏎Issue link:⏎⏎Contents of this Issue⟪⏎⏎⏎⟫Page 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  out?⏎no reactions⏎⏎comments (7⟦)⏎⏎⟧  →  Soya Isoflavones⟪⏎⏎⟫Dos  (0.28, h10)
-   • Melissa ♥ Dog Lover ♥ Martin⟦⏎⟧  →  -10 15:11⟪⏎⏎⟫     (0.19, h10)
- /⏎⏎Other suggestions?⏎⏎share¦improve⟦ this⟧  →   the 2-minute tour ×⟪⏎⏎⟫In  (0.52, h10)
- DC connections locally.⏎⏎share¦improve⟦ this⟧  →   the 2-minute tour ×⟪⏎⏎⟫I  (0.37, h10)
-  at⏎⏎About Martell Brothers Studios⏎⟦Mart⟧  →   Project to Make Better Youtube Layout⟪⏎⏎⏎⟫Austin  (0.59, h10)
-  as manufacturing. This option was undesirable to⟦ Guill⟧  →  Guillermo Furniture Store Essay⟪⏎⏎⟫Gu  (0.39, h10)

#### L14 kv5 c56 (head h10) — work 0.026, rate 0.126 | cos(k, init)=0.35, cos(q, init)=0.89, cos(k, q)=+0.19

**Lens reads (trained; init in parentheses):**

- `key S`: “. · ”. · ”。 · ]]. · .] · !). · .” · !)  *(init: ?' · .? · '? · )? · .'))*
- `key S_z`: .” · `: · !, · ’. · ]]. · ". · ! · ¦.  *(init: .? · '? · )? · ()? · ++.)*
- `key R`:  Also · \\\n · also ·  meanwhile · ** ·  unfortunately · <<< ·  alas  *(init:  Similarly ·  Conversely ·  That ·  The ·  There)*
- `key R_z`: \\\n ·  Also ·  snippet · EXT ·  although · ![ ·  unfortunately · Originally  *(init:  That ·  Similarly ·  Conversely ·  There ·  In)*
- `query S`:  brav ·  whistlebl ·  glor ·  Surf ·  myster ·  dazz ·  scar ·  Ez  *(init:  Od ·  Cyber · _stats ·  Img · (Photo)*
- `query S_z`:  Charl ·  cors ·  Cors ·  dipl ·  stør ·  descr · Cors ·  diag  *(init:  Img · <std ·  zd · (Photo · _stats)*
- `query R`:  graves · he · >Note · indsight ·  Pied · lake · ora · ader  *(init:  graves · ora · indsight ·  River ·  Graves)*
- `query R_z`:  Specifically ·  Pied ·  graves ·  convince · 而 ·  plus · >Note ·  getline  *(init: 而 ·  graves ·  convince ·  Since ·  Pied)*

**Top keys:**

-  flexibility in the knowledge that tomorrow may be entirely different⟪.⟫ One such
-  values and was characterized by deep friendship and mutual respect⟪.⟫ Both countries
-  and the people of Haiti are capable of great things⟪.⟫ What they
-  on vacation, and less likely to observe safety precautions⟪.⟫ Furthermore,
-  evils that ⏎      lurk inside will be erased⟪.⟫ There lies
-  the book contains proper references for that claim against Gandhi⟪.⟫ If yes
- bie space so that I could keep the desktop clear⟪.⟫ The IN
-  Huxley discusses the role and use of propaganda⟪.⟫ Specifically how

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  chart can often mean in the event the⟦ Uran⟧  →   predict what exactly is inherently unpredictable⟪?⏎⏎⟫Often  (0.23, h10)
-  being acquired by a larger company.Gu⟦ill⟧  →   able to save his furniture business⟪.⏎⏎⟫Gu  (0.33, h10)
-  disease.” While the fear of eating wild⟦-ca⟧  →   Catch: Haag and Sons⟪⏎⏎⟫Making  (0.44, h10)
-  need to find a way to work around⟦ Eth⟧  →  What's wrong with the Dodgers⟪?⏎⏎⟫After  (0.58, h10)
- s to Reconsider Building a Solar⟦-P⟧  →  't let this article discourage you⟪!⏎⏎⟫So  (0.42, h10)
-  direct negotiations with its Arab neighbors.⏎⏎   ⟦ Bel⟧  →   deep friendship and mutual respect.⏎⏎⏎⟪ ⟫ •  (0.21, h10)

#### L14 kv5 c119 (head h11) — work 0.023, rate 0.121 | cos(k, init)=0.16, cos(q, init)=0.61, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`:  ak ·  Gr · Gr ·  Ap ·  Gl · Ak ·  gr · Gl  *(init: _B · Web · Rew · _VE · <B)*
- `key S_z`: \tgr ·  gr ·  Gr ·  Gl ·  Ad ·  ab ·  gl · -pe  *(init: /web · _WEB ·  rewriting ·  WM · /we)*
- `key R`: 'l · ri ·  particular · der · Evt · ith · ves · DONE  *(init: bler ·  ú · pee ·  excl · ird)*
- `key R_z`: Evt · 'l · jm · ri · ves · bs · ith · eline  *(init:  ú · bler ·  excl · pee · Widgets)*
- `query S`:  quirky ·  burgeoning ·  invariably ·  abound ·  staunch ·  pervasive ·  visceral ·  vastly  *(init:  visceral ·  intentional ·  ceasefire ·  prefetch ·  supposedly)*
- `query S_z`:  succ · sans ·  ousted ·  visceral ·  beige ·  sui ·  sham ·  suo  *(init:  excit ·  exce ·  sept ·  Sept ·  scala)*
- `query R`:  quasi ·  lingu ·  Extr ·  retro · etto · etros ·  Ch · ennes  *(init:  determin · illing ·  ann ·  harvested ·  priorit)*
- `query R_z`:  quasi ·  lingu ·  Extr ·  retro · ennes · etto · etros ·  Ch  *(init:  determin · illing ·  ann ·  priorit ·  harvested)*

**Top keys:**

- # is primeau, colton orr,⟪ ex⟫elby
- , however, can cause serious complexes in males.⏎⏎⟪de⟫ca cycle
- ADOOP-1269⏎⏎DFS Scalability:⟪ nam⟫enode
-  copy the desired format.⏎⏎EID Johnson JR.⟪ Es⟫cherich
-  be chaos.⏎      However, today on the QB⟪ In⟫quirer,
- 4) Lymphokmes m automnnunity⟪ Cl⟫m Immun
-  there a website to advise you when best to take⟪ si⟫ and what
-  7803⏎    5020 Bergen⏎⏎⟪pro⟫teome

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Casting are entirely different animals. –⟦ ⟧  →   variables like this. – ⟪ ch⟫ris  (0.74, h11)
-  person they look up to". ⏎⏎⟦Tr⟧  →   great heights beyond imagination. Tr⟪u⟫ Def  (0.67, h11)
-  the Canadian Army.”⏎⏎Currently the “Res⟦erve⟧  →   the new Canadian Army Primary Reserve⟪ Co⟫-op  (0.80, h11)
- KT bureau +WORK from Buisjes⟦ En⟧  →   +WORK from Buisjes⟪ En⟫ Be  (0.84, h11)
- 't any almighty spirit ⏎      who⟦ N⟧  →   can conclude ⏎      that N⟪ek⟫ro  (0.45, h11)
-  practices and story and got to talk to⟦ John⟧  →   Oak Island, NC. John⟪ Ha⟫ag  (0.51, h11)

#### L14 kv5 c68 (head h10) — work 0.019, rate 0.199 | cos(k, init)=0.24, cos(q, init)=0.64, cos(k, q)=+0.51

**Lens reads (trained; init in parentheses):**

- `key S`:  process ·  architecture ·  space ·  Architecture ·  structure ·  project ·  PROCESS ·  business  *(init: edar · ea ·  tc · ema ·  cp)*
- `key S_z`: _PROCESS ·  PROCESS · PROCESS ·  Science ·  BUSINESS ·  containers ·  SOURCE ·  Senate  *(init: edar · ema · ea · ği ·  atau)*
- `key R`:  while ·  with ·  as ·  and ·  without ·  but ·  unless ·  when  *(init:  but ·  which ·  etc ·  though ·  and)*
- `key R_z`:  while ·  as ·  since ·  without ·  with ·  when ·  but ·  unless  *(init:  but ·  which ·  and ·  whereas ·  though)*
- `query S`:  petty ·  burgeoning ·  cumbersome ·  lofty ·  vastly ·  abound ·  touted ·  squarely  *(init:  petty ·  kinda ·  badass ·  vehement ·  abound)*
- `query S_z`:  paging ·  decking ·  linkage ·  servo ·  Beirut ·  viewport ·  railing ·  privile  *(init:  menuItem ·  elo ·  Micha ·  mj ·  Timber)*
- `query R`:  but ·  while ·  and ·  whereas ·  which ·  as ·  whose ·  etc  *(init:  etc ·  whereas ·  which ·  namely ·  but)*
- `query R_z`:  but ·  and ·  while ·  whereas ·  which ·  as ·  since ·  whose  *(init:  whereas ·  which ·  but ·  namely ·  albeit)*

**Top keys:**

-  getting food poisoning, or salmonella, is too⟪ high⟫ and it
-  The norm for farming fish is very harmful to the⟪ environment⟫ in several
-  dilators and laser fibers are used through the working⟪ channels⟫.⏎⏎Small
-  invokes (chooseTarget) takes only about 97⟪ seconds⟫. FS
- 000 transactions. It impacted BA’s operations for two⟪ weeks⟫ when their
- romptu Pepsi commercial for their #OutOfTheBlue⟪ Campaign⟫ and he
-  convinced that Jesus would be returning in the next few⟪ years⟫, so
- ⏎    As they work in pretty much an identical⟪ manner⟫.⏎   

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Jesus would be returning in the next few⟦ years⟧  →   be returning in the next few⟪ years⟫,  (0.61, h10)
-  of the population though most stones are asympt⟦omatic⟧  →   population though most stones are asympt⟪omatic⟫.  (0.53, h10)
-  poisoning, or salmonella, is too⟦ high⟧  →   or salmonella, is too⟪ high⟫ and  (0.30, h10)
-  melodies between the girls hurt my ears a⟦ lot⟧  →   melodies between the girls hurt my⟪ ears⟫ a  (0.25, h10)
-  obsessed with this genre right⟦ now⟧  →  essed with this genre right⟪ now⟫.  (0.24, h10)
-  related” (1) (they are⟦),⟧  →   (1) (they are⟪),⟫ but  (0.22, h10)

### L14 kv6

#### L14 kv6 c73 (head h12) — work 0.043, rate 0.119 | cos(k, init)=0.47, cos(q, init)=0.84, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`: ”。 · “. · ')\r\n\r\n · 。 · '\r\n\r\n · ）。 · ） · ]\r\n\r\n  *(init: -demo · \ufeff\n · 。 · demo · Demo)*
- `key S_z`: \\: · \\) · 제 · $: · ’. · }] · .+ · ”?  *(init: -demo · demo · Demo · 。 · "—)*
- `key R`: 1 · \text · ¹ · agini · 10 ·  alternatively · nder · edList  *(init: 1 · 200 · 3 · ally · 10)*
- `key R_z`: \text · ¦- · 1 · #### · agini · не · nder · **(  *(init: 200 · 1 · 3 · 19 · 11)*
- `query S`:  Seems ·  Doesn ·  resides ·  amidst ·  emerges ·  Reflect ·  adept ·  Intro  *(init:  Doesn ·  Emm ·  Didn ·  Đ ·  Ez)*
- `query S_z`:  Doesn ·  Respond ·  Sevent · .em · Align ·  Reflect · imps · Respond  *(init:  Emm ·  Cros · Dep ·  Didn ·  Osw)*
- `query R`: nt · 2 · 1 · amp · ess · 3 · umb · 'h  *(init: amp · 2 · 1 · an · 3)*
- `query R_z`: nt · 2 · amp · ess · 1 · c · umb · ist  *(init: amp · nt · 1 · an · 2)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- ceptions of unknown cause" is a better term.⟪ ⟫1.⏎
-  on common values, deep friendship and mutual respect.⏎⏎⏎⟪ ⟫ • United
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
-  of the command sends shivers down their spines⟪.⟫ They ⏎
- tona wa Wakatte Kurenai January⟪ ⟫19,
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  that now has 65K views and⟦ ⟧  →   his upcoming album that now has⟪ ⟫65  (0.48, h12)
- ash let loose a belch (at⟦ ⟧  →   loose a belch (at⟪ ⟫3  (0.77, h12)
-  person- al and social consequences. CHAPTER⟦ ⟧  →   al and social consequences. CHAPTER⟪ ⟫20  (0.95, h12)
-  It doesn't help that the Dodgers are⟦ ⟧  →   atop the NL West) rank⟪ ⟫1  (0.40, h12)
-  invokes (chooseTarget) takes only about⟦ ⟧  →  chooseTarget) takes only about⟪ ⟫97  (0.41, h12)
-  net income would soar and increase more than⟦ ⟧  →   would soar and increase more than⟪ ⟫400  (0.48, h12)

#### L14 kv6 c25 (head h13) — work 0.028, rate 0.172 | cos(k, init)=0.50, cos(q, init)=0.73, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`:  Structure ·  regulation ·  structure ·  simulation · Simulation · \tmessage ·  measurement · (character  *(init: measurement ·  measurement · (character ·  resource · (topic)*
- `key S_z`:  regulation · .Region · .Track ·  simulation ·  Culture ·  Route ·  MESSAGE ·  itemList  *(init: measurement · (topic · (course · movie · management)*
- `key R`: less · sto · -related · able · -based · swith · ability · -oriented  *(init: .googleapis · -based · osate · matic · -Based)*
- `key R_z`: sto · keeping · ability · less · mates · lessness · swith · -oriented  *(init: -based · -Based · -oriented · .googleapis · -driven)*
- `query S`:  freaking ·  rampant ·  purely ·  downright ·  decidedly ·  mainstream ·  hopefully ·  thankfully  *(init:  freaking ·  basically ·  looming ·  mainly ·  purely)*
- `query S_z`:  onward ·  instantly ·  onto ·  funky ·  onsite ·  own ·  fastest ·  handheld  *(init:  civilian ·  semua ·  own ·  sebuah ·  freaking)*
- `query R`:  生命周期 ·  technological ·  aviation ·  regulatory ·  structural ·  fire ·  operational ·  safety  *(init:  technological ·  physical ·  multim ·  discrete ·  multi)*
- `query R_z`:  生命周期 ·  technological ·  aviation ·  regulatory ·  fire ·  structural ·  operational ·  safety  *(init:  technological ·  multim ·  physical ·  discrete ·  multi)*

**Top keys:**

-  Problem of Crimes Against Tourists⏎⏎This guide addresses⟪ tourist⟫ crime,
-  this feature may be one of the best uses of⟪ game⟫ mechanics online
-  difference between these two concepts. In this analogy,⟪ activity⟫ is what
-  not skip on my promise to continue the series on⟪ game⟫ writing on
-  headquarters.⏎⏎At the headquarters, I change into the⟪ combat⟫ant suit
-  feels like a colic. Most often, sudden⟪ meal⟫-time swelling
-  Daily News spent some time with c-store development and⟪ site⟫-assessment
-  frontal lobe is considered a center for emotional and⟪ personality⟫ traits.⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  in there.⏎Among them, four are⟦ wearing⟧  →   headquarters, I change into the⟪ combat⟫ant  (0.47, h13)
- 's never occurred to me to search Youtube⟦ for⟧  →  "People don't search Youtube for⟪ veteran⟫ info  (0.51, h13)
- . The bottom fell out of social games⟦,⟧  →   the business has. Sports,⟪ shooters⟫,  (0.14, h13)
- –without an authoritative, trained presence to⟦ confront⟧  →   one trained to confront crime and⟪ law⟫less  (0.35, h13)
-  are some restrictions on the use of anti⟦-inflammatory⟧  →  .⏎⏎On average, anti-inflammatory⟪ pain⟫kill  (0.46, h13)
-  or sanitation. Rather than construct large power⟦ and⟧  →   do not have running water,⟪ power⟫ or  (0.21, h13)

#### L14 kv6 c18 (head h12) — work 0.025, rate 0.148 | cos(k, init)=0.31, cos(q, init)=0.78, cos(k, q)=+0.44

**Lens reads (trained; init in parentheses):**

- `key S`: Gr · ENG · ög · él · ür · éc · Rh · :B  *(init:  G ·  F ·  H · F ·  W)*
- `key S_z`: Bs · \\M · Ц · .Rec · -em · LV · -eng · DG  *(init: /G · "G ·  G · >G · _FW)*
- `key R`: its ·     · ens · iter · 0 · 1 · 4 · andid  *(init: ör · OR · link · -way · rou)*
- `key R_z`: iter · ens · its · OTS · IRC ·     · ues · une  *(init: link · rou · ör · OR · DS)*
- `query S`: Sk ·  Đ ·  Mik · -Th ·  GN ·  Mét ·  Mej ·  Zh  *(init: _SC ·  Đ · .Av · .Cl ·  Scor)*
- `query S_z`:  Mej ·  Cust ·  Accred ·  GN ·  Kro ·  Reco ·  Panc ·  Ç  *(init:  Accred ·  Pv · /fwlink ·  Capac ·  Erot)*
- `query R`: omer · ograph ·  Lance ·  Baron · amp · up · oph ·  Medal  *(init:  Lance · lando ·  Baron · .conf ·  Benson)*
- `query R_z`:  Lance · ograph · omer ·  Baron · up · amp ·  Hamp · oph  *(init:  Lance ·  Baron · lando ·  Benson · .conf)*

**Top keys:**

-  their profile with words like "expert" and "⟪g⟫uru"
-   • Drill⏎⏎Total Cost: $140⏎⏎⟪C⟫ubby inspiration
- 're here, four nits to pick:⏎⏎ ⟪ ⟫1.
-  when determining the value of your company.⏎⏎1.⟪ D⟫iffering
- tona wa Wakatte Kurenai⏎ ⟪ ⟫3.
-  dissemination of highly similar but nonidentical clones.⏎⏎⟪G⟫upta
-  no one can change unless specific conditions are met.⏎⏎⟪Bl⟫ah,
-  “Hitler’s dictatorship,” he said, “⟪d⟫iffered

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , e.g. bedridden⏎ ⟦ ⟧  →  .g. bedridden⏎ ⟪ ⟫2  (0.61, h12)
-  configure it as IMAP too.⏎ ⟦ ⟧  →   synch all emails.⏎ ⟪ ⟫3  (0.21, h12)
-  since hockey is played on ice.⏎ ⟦ ⟧  →  its to pick:⏎⏎  ⟪1⟫.  (0.38, h12)
-  to whom it is addressed, and non⟦-r⟧  →   it is addressed, and non⟪-r⟫ational  (0.87, h12)
-  or adapt, said Ana Vicedo⟦-C⟧  →  , said Ana Vicedo⟪-C⟫abr  (0.59, h12)
-  Returns contaminated water to local water bodies.⟦ ⟧  →   water to local water bodies.⟪ ⟫3  (0.48, h12)

#### L14 kv6 c118 (head h12) — work 0.023, rate 0.176 | cos(k, init)=0.23, cos(q, init)=0.60, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`:  Was ·  is ·  was ·  a · ’m ·  Is · was ·  are  *(init: Worker ·  leader ·  Warren ·  Xi ·  Worker)*
- `key S_z`:  Was ·  sommes ·  is · was · could · —is ·  could ·  was  *(init: Worker · .child · _brand ·  Tester ·  SEAL)*
- `key R`: nt ·  also ·  probably · not ·  reportedly ·  presumably ·  unfortunately ·  always  *(init:  likely ·  probably · likely ·  certainly ·  undoubtedly)*
- `key R_z`:  probably · nt ·  presumably ·  indeed ·  therefore ·  also ·  possibly ·  reportedly  *(init:  likely ·  probably ·  undoubtedly · 会 · likely)*
- `query S`:  stuff ·  angst ·  freaking ·  openly ·  staunch ·  rampant ·  blindly ·  mostly  *(init:  stuff ·  staunch ·  rampant ·  angst ·  awhile)*
- `query S_z`:  tunnels ·  caves ·  cuffs ·  hips ·  rollers ·  potions ·  mobs ·  pillows  *(init: alars ·  Ipsum ·  Saudis · iros ·  fabs)*
- `query R`:  may ·  might ·  will ·  must ·  cannot ·  can ·  could · may  *(init:  might ·  would ·  may ·  will ·  could)*
- `query R_z`:  might ·  may ·  will ·  must ·  cannot ·  can ·  could ·  are  *(init:  might ·  may ·  would ·  could ·  will)*

**Top keys:**

- , but the other one looks clearly different.⏎⏎He⟪ must⟫ be from
- The Daily Intake Calculators provided on this website⟪ have⟫ been prepared
-  modeled on a television guide timeline. The mobile app⟪ can⟫ also display
-  receptive to your content.⏎⏎As a writer, you⟪ should⟫ interpret the
-  of K. K. Shah in our neighborhood who⟪ would⟫ announce the
-  Colombia at 3,500 metres. Three airplanes⟪ will⟫ be able
-  & incident response. As enterprises move forward, they⟪ would⟫ continue to
-  sounds bit out of character.⏎⏎The Gandhi I knew⟪ would⟫ have said

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and some may even become unemployed.Farm⟦ers⟧  →   harder life. Blue-collar workers⟪ will⟫ struggle  (0.36, h12)
-  at 3,500 metres. Three⟦ airplanes⟧  →   Palanquero air base⟪ will⟫ support  (0.23, h12)
-  that he WORSHIPS it.⟦ We⟧  →   Shore movies. ⏎     We⟪ can⟫'t  (0.29, h12)
-  must’ve seen the fire yet. The⟦ firefighters⟧  →   behind her.⏎Think. Somebody⟪ must⟫’ve  (0.57, h12)
-  New Jersey or New York, the mo⟦ths⟧  →   up to 7 days and⟪ will⟫ produce  (0.45, h12)
-  press release, upon completion of the program⟦ students⟧  →   Army Primary Reserve Co-op Program⟪ will⟫ receive  (0.72, h12)

### L14 kv7

#### L14 kv7 c56 (head h15) — work 0.059, rate 0.117 | cos(k, init)=0.32, cos(q, init)=0.81, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  :) · —a · ’m · ‘s · %! · ]]. · ’re · “.  *(init: ）。 · )! · "]). · ?? · '));)*
- `key S_z`: configs · %! · `. · ، · ’. · '/> · ^. ·  }.  *(init: "]. · "". · ”). ·  ",", · >?)*
- `key R`: \ufeff · \xa0 ·  While · inz · eva · \xa0\n · UNT · ONS  *(init: ordion · onium ·  ** ·  That ·  A)*
- `key R_z`:  While ·  Those ·  stump · ONS ·  deduct · \ufeff ·  Please · UNT  *(init: ordion ·  That ·  Here · onium ·  **)*
- `query S`:  somehow ·  abound ·  thereafter ·  understandably ·  folks ·  thereby ·  nevertheless ·  elsewhere  *(init:  thereafter ·  nevertheless ·  consequently ·  anyhow ·  therefore)*
- `query S_z`:  anyhow ·  neighbour ·  thereafter ·  neighbor ·  meantime ·  thereof ·  therein ·  anyway  *(init: /messages ·  semantics ·  "]" · .descriptor ·  genotype)*
- `query R`: \n · \n\n · \n\n\n ·   \n · \n\n\n\n ·  \n ·   \n\n ·    \n  *(init:   \n ·  \n ·   \n\n ·  \n\n ·    \n)*
- `query R_z`: \n · \n\n · \n\n\n · \n\n\n\n ·   \n ·   \n\n ·  \n ·    \n  *(init:   \n ·  \n ·   \n\n ·  \n\n ·    \n)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  on common values, deep friendship and mutual respect.⏎⏎⏎⟪ ⟫ • United
-  of the command sends shivers down their spines⟪.⟫ They ⏎
-  email address has changed to⏎⏎Thanks lovelies⟪!⏎⏎⏎⟫Saturday,
-  hack⏎⏎⏎⏎  • IKEA LACK TV unit⟪.⟫ ($50
-  burrp, I mean thank you, Indian Idol⟪!⏎⏎⏎⟫megan
-  evolving into informed, innovative, and insightful decision-making⟪.⏎⏎⟫For those
- 's do it!' and then it happened". ⟪⏎⏎⟫Two guys

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- cede, Senior Editor/Tobacco,⟦ CSP⟧  →   Hot Markets for Convenience Store Growth⟪?⏎⏎⏎⟫Angel  (0.99, h15)
-  friendship and mutual respect.⏎⏎⏎  • United⟦ States⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.81, h15)
-  holes for the bolts by flipping the frame⟦ over⟧  →   IKEA TV console hack⏎⏎⏎⏎⟪ ⟫ •  (0.15, h15)
-  blue that surprised, shocked or stunned you⟦?⟧  →   surprised, shocked or stunned you⟪?⟫ Probably  (0.85, h15)
-  both had a vision to change the world⟦.⟧  →   a vision to change the world⟪.⟫ Then  (0.89, h15)
-  one command, so hideous, so⟦ evil⟧  →   shivers down their spines⟪.⟫ They  (0.36, h15)

#### L14 kv7 c17 (head h15) — work 0.057, rate 0.087 | cos(k, init)=0.58, cos(q, init)=0.93, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`: ."\r\n · _\n\n · ."""\n\n · .*\n\n · ：\n\n · ')\r\n\r\n · .]\n\n · :\r\n\r\n  *(init: ?>\n\n · **\n\n · ."""\n\n · ."\r\n · ♪\n\n)*
- `key S_z`: ():\r\n ·  !=\n · .*\n · ə · —\n\n · .*\n\n · ():\n · .enum  *(init: •\n\n ·  ?>\n\n · ♪\n\n · ++)\n ·  $\n\n)*
- `key R`:     · e · http · \xa0\xa0\xa0 · Â · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · â · ency  *(init:     · The · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · What · Another)*
- `key R_z`: ACP · Because ·  quat · atr ·  Slate ·  Velvet ·     ·  wan  *(init:     · The · What · If · How)*
- `query S`:  stuff ·  priceless ·  selfish ·  harming ·  paints ·  \xad ·  pictured ·  itself  *(init:  stuff ·  priceless ·  itself ·  nasty ·  abound)*
- `query S_z`: 造 ·  mover · hp · 》 · _print ·  \xad · pictured · 』  *(init:  mover ·  sund ·  cares ·  movers ·  mower)*
- `query R`: \n · \n\n · \r\n · \n\n\n · \n\n\n\n · "\n · "\n\n · '\n  *(init: \n · \n\n · \r\n · \n\n\n · \n\n\n\n)*
- `query R_z`: \n · \n\n · \r\n · \n\n\n\n · "\n · \n\n\n · '\n · ()\n  *(init: \n · \n\n · \n\n\n\n · \r\n · \n\n\n)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
- 202pages on⏎this wiki⏎Add New Page⟪⏎⏎⟫Ad blocker
- ichia coli Cluster Evaluation⏎⏎Cite This Article⟪⏎⏎⏎⟫Highlight and
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
- ⏎⏎Powerd by University at Albany, SUNY⟪⏎⟫Site Menu
-  Free Speech, and Other Things People Don't Get⟪⏎⏎⟫By William

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  be that person they look up to".⟦ ⟧  →   and then it happened". ⟪⏎⏎⟫Two  (0.72, h15)
-  of Living in a Solar-Powered Tiny⟦ House⟧  →   A Solar-Powered Tiny House⟪⏎⏎⟫Part  (0.34, h15)
- ⏎⏎Factors Contributing to Crimes Against Tour⟦ists⟧  →  ensor & Kenneth J. Peak⟪⏎⏎⟫The  (0.15, h15)
-  15 '13 at 12:⟦42⟧  →   the 2-minute tour ×⟪⏎⏎⟫In  (0.21, h15)
- essed with this genre right now.⟦ ⟧  →   1st 2015⟪.⏎⏎⟫All  (0.17, h15)
- 2. A variety of valuation approaches are⟦ available⟧  →  .⏎⏎What’s your business worth⟪?⏎⏎⟫Five  (0.28, h15)

#### L14 kv7 c51 (head h15) — work 0.028, rate 0.165 | cos(k, init)=0.46, cos(q, init)=0.90, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`:  recipe ·  connection ·  today ·  colors ·  center · (connection ·  anymore · \tcolor  *(init: RON · Robin · RO · 386 · Office)*
- `key S_z`: .choice · colors · .cleanup ·  recipe · anness ·  randomness ·  cleanup ·  colors  *(init: ORM · iness · orm · RON · RO)*
- `key R`: .\n\n · .\n ·  while ·  because ·  when ·  with · liness · ev  *(init: NESS · ness · elmet · liness · .…)*
- `key R_z`: .\n\n · .\n ·  because ·  while ·  when · !\n\n ·  These · These  *(init: .O · .\n\n ·  due · WW · elmet)*
- `query S`: /) · ...) · …) · "]) · +) · ))) · /") · ')))  *(init: /) · …) · ...) ·  …. ·  :))*
- `query S_z`: ...) · /) · ¦. · 】, · +) · __). · /") · -)  *(init: ¦. · ...) · /) · __) · +))*
- `query R`: \u200b\n\n · .\n\n · -\n\n ·  .\n\n · !\n\n · ?\n\n · *\n\n · .\n  *(init: \xa0\n · \xa0\xa0 · \xa0 · \xa0\xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0)*
- `query R_z`: \u200b\n\n · -\n\n · .\n\n · !\n\n ·  :)\n\n · ?\n\n · *\n\n · \ufeff\n\n  *(init: \xa0\n · \u200b\n\n · \xa0\xa0 · \ufeff\n\n · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0)*

**Top keys:**

- ical - and II4 is no exception to this⟪ rule⟫.⏎⏎K
- keiyaku no Cinderella” by a long⟪ shot⟫.⏎⏎2
- , such as its profitability, future outlook and asset⟪ mix⟫.⏎⏎3
-  and yet another wake up call to do something about⟪ it⟫.⏎⏎We
-  using that phrase "Canadian soil" once and for⟪ all⟫? Everyone
-  that’s all you need⏎To make it all⟪ right⟫.⏎⏎Sh
- ing himself for greatness and he isn't stopping anytime⟪ soon⟫. "
-  process will likely take decades – but it must begin⟪ immediately⟫.⏎Infrastructure

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  largest collection of heat mortality figures to date⟦.⟧  →   up call to do something about⟪ it⟫.⏎⏎  (0.45, h15)
-  left field (when Ramirez leaves next year⟦)⟧  →  ung Hu would be better right⟪ now⟫.⏎⏎  (0.29, h15)
-  "Canadian soil" once and for all⟦?⟧  →  Canadian soil" once and for⟪ all⟫?  (0.40, h15)
-  contains proper references for that claim against Gandhi⟦.⟧  →   standards. And past is irrelevant⟪ anyway⟫ to  (0.24, h15)
- 't slip these just for the photo-op⟦.⟧  →   mismatched socks get in the⟪ way⟫.⏎⏎  (0.60, h15)
-  He's doing in the here and now⟦."⟧  →  's doing in the here and⟪ now⟫."  (0.46, h15)

#### L14 kv7 c91 (head h15) — work 0.025, rate 0.159 | cos(k, init)=0.42, cos(q, init)=0.88, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`: ´s · ‘s ·  ^^ ·  this · ’ve ·  itself ·  basically · >this  *(init: 60 · 600 · E · :t · dk)*
- `key S_z`:  ^^ · >this ·  это ·  planes · -this · heel ·  ce ·  this  *(init: Viet · _CPU · _you · [ii · cust)*
- `key R`: \xa0 · ses · isters · ...\n\n · ......\n\n ·  kind · inz · ister  *(init:  be · ecs · Either · elson · arde)*
- `key R_z`:  challenge · isters · 。\n\n · !\n\n · ses ·  give ·  kind · ister  *(init:  be ·  berlin · elson · ilers · ecs)*
- `query S`:  stuff ·  everybody ·  something ·  basically ·  everyone ·  stupid ·  everything ·  yeah  *(init:  stuff ·  everyone ·  everything ·  everybody ·  something)*
- `query S_z`:  maker ·  makers ·  remembering ·  something · something ·  remembers ·  repaint ·  Something  *(init:  remembering ·  remembers ·  makers ·  maker ·  repaint)*
- `query R`: .\n\n · ).\n\n · .\n ·  .\n\n · ".\n\n · ,.\n\n · ..\n\n · ?\n\n  *(init: .\n\n · .\n · ).\n\n ·  .\n\n · '.\n\n)*
- `query R_z`: .\n\n · ).\n\n · .\n · ".\n\n · ,.\n\n · 。\n\n · '.\n\n ·  .\n\n  *(init: .\n\n · .\n · ).\n\n · ).\n · '.\n\n)*

**Top keys:**

-  was the ideal location for Guillermo’s Furniture Store⟪ to⟫ thrive due
-  restaurant owner that the risk of illness is small,⟪ can⟫ be a
-  outlook and asset mix.⏎⏎3. Valuation methods⟪ can⟫ yield different
-  blockchain technology, and with Artificial Intelligence, it tries⟪ to⟫ introduce changes
-  Christmas to come?⏎⏎⏎Of course it would be easy⟪ to⟫ promise a
- 3 on my network. But what i would like⟪ to⟫ know is
-  the appeal of tiny houses is the fact that they⟪ can⟫ enable you
-  outgrown her whiny phase. It's good⟪ to⟫ know at

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  in Guillermo’s profits as his costs⟦ rose⟧  →   for Guillermo’s Furniture Store⟪ to⟫ thrive  (0.20, h15)
-  milked from the duct and the gland⟦ area⟧  →   then fevers and chills⟪ may⟫ be  (0.30, h15)
-  comes with a different cost and level of⟦ assurance⟧  →   are commonly used. Valuations⟪ can⟫ also  (0.07, h15)
-  you have to go through [in those⟦ markets⟧  →   IMST Corp., Houston,⟪ to⟫ see  (0.26, h15)
-  that Leaf Logo encrusted across his⟦ stern⟧  →   with his super thick cranium⟪ could⟫ have  (0.15, h15)
-  experience that brings in a new and exciting⟦ adore⟧  →   your Venus an abrupt love affair⟪ can⟫ erupt  (0.15, h15)

