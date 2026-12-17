# Stage 4 Unit Cards: allenai/olmicro-810m-base — `tga_skewjoint_b0_s4k`

Frozen pre-norm SiLU DGA (NoPE), 64 held-out DCLM docs. Each featured unit shows its S-lens & R-lens weight reads (trained vs. ICA init, with cosines in the residual metric), its top key firings `⟪ ⟫`, and its top attention events `⟦query⟧ → ⟪key⟫`.

## Per-layer population summary (student forward pass)

| layer | firing rate (z > b) | key PR | work PR |
|---|---:|---:|---:|
| L4 | 0.494 | 17.1 | 24.6 |
| L9 | 0.493 | 17.2 | 22.5 |
| L14 | 0.492 | 18.2 | 25.2 |

## Featured units (top by work share per KV head)

### L4 kv0

#### L4 kv0 c127 (head h1) — work 0.027, rate 0.389 | cos(k, init)=0.04, cos(q, init)=-0.06, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  the · The ·  The · …the ·  a · the ·  an ·  THE  *(init: bel · -bel · implementation · Bel ·  invasion)*
- `key S_z`:  a · , · ][/ ·  an · . ·         · > · _',  *(init: bel · bear · -bel ·  Logged · rippling)*
- `key R`: fits · )._ · -) ·  foreseeable · oretical · LBL · есь · indsight  *(init: 动 · int · uhn · ouncer · ante)*
- `key R_z`: fits · \tinfo ·  fancy · fcn · indsight ·  time ·  wonderful ·  amazing  *(init: 动 · int · -int ·  Dialog ·  breathing)*
- `query S`:  mouth ·  largely ·  brain ·  solely ·  strangely ·  mainly ·  actively ·  primarily  *(init:  ltd · EI ·  Linda ·  ا · ,length)*
- `query S_z`:  mouth ·  mouths ·  dangerously ·  light ·  brain ·  actively ·  communicate ·  mountains  *(init:  ltd ·  ا · EI · ับ ·  Anita)*
- `query R`: ake · adb · centers · data ·  Slut · igroup ·  their · center  *(init: aiser · uhn · iris · !? · Intro)*
- `query R_z`: centers ·  Chern · igroup · 870 ·  Slut · (rc ·  silicone ·  TRADE  *(init: Intro ·  vic · !? · aiser · Suite)*

**Top keys:**

- . "You don't understand do you? And⟪ the⟫ world isn
-  up huge money to assist with the liberation, and⟪ the⟫ company raised
-  the contents of the data structure that it protects.⟪ The⟫ global FS
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  do some construction.⏎⏎Attaching top to bottom⏎⏎⟪The⟫ tricky bit
-  creamy soup to celebrate Winter⏎⏎Soup time.⏎In⟪ the⟫ cold months
-  in Atlanta and only two in St. Louis.⟪ The⟫ different counties
-  and go over and talk and what not, in⟪ the⟫ middle of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  against suspects, wishing to avoid problems or⟦ a⟧  →  , wishing to avoid problems or⟪ a⟫ return  (0.78, h1)
-  serves a purpose", we can conclude ⏎⟦     ⟧  →   purpose", we can conclude ⏎⟪     ⟫ that  (0.47, h1)
-  keep her head down. At least there⟦ was⟧  →   head down. At least there⟪ was⟫ no  (0.67, h1)
- owicz notes. "I think there⟦ is⟧  →   notes. "I think there⟪ is⟫ a  (0.47, h1)
-  namenode performance. There are quite⟦ a⟧  →  ode performance. There are quite⟪ a⟫ few  (0.53, h1)
-  valuables you had in your trunk.⟦ You⟧  →   other vehicle leaves the scene.⟪ You⟫ call  (0.14, h1)

#### L4 kv0 c30 (head h0) — work 0.017, rate 0.478 | cos(k, init)=0.39, cos(q, init)=0.44, cos(k, q)=+0.46

**Lens reads (trained; init in parentheses):**

- `key S`:  clients ·  client ·  Client ·  UserModel ·  createUser ·  Applicants ·  applicants ·  employment  *(init:  academic ·  Workplace ·  application ·  suit ·  assessing)*
- `key S_z`: applicant ·  Applicants ·  Trainer ·  UserModel ·  createUser · SearchTree · Clients ·  clients  *(init:  caval ·  suit ·  application ·  UC · application)*
- `key R`:  patterns · .par ·  par ·  \\"" · /"+ · kill ·  Patterns · .\n\n\n  *(init: ry ·  shoots · issa ·  defend ·  general)*
- `key R_z`: .This ·  patterns · /"+ · -related ·  \\"" ·  par · .")\n · ."\n\n\n  *(init:  defend · ry · -grade ·  representative ·  shoots)*
- `query S`:  Premiership ·  employment ·  alumni ·  rehabilitation · portfolio ·  Trout ·  Tournament · indle  *(init:  Illinois · .listView ·  plaintiffs ·  Cosmetic · .WebDriver)*
- `query S_z`:  Premiership · applicant · .bio · indle ·  Trout · boot · Boot · pole  *(init: ypress ·  Cosmetic ·  plaintiffs ·  Illinois · .synthetic)*
- `query R`:  literally ·  really ·  shoots ·  truly ·  actually · -associated · -specific · man  *(init: burg · \\_ · (es · pedia · etics)*
- `query R_z`:  literally ·  truly · -associated ·  shoots ·  really ·  $( · -specific ·  Arkansas  *(init: \\_ ·  fries · opathic ·  Mun · _of)*

**Top keys:**

-  insight into how he would be able to save his⟪ furniture⟫ business.⏎⏎
- fy everyone if you're going to be a family⟪ restaurant⟫. It
-  company is worth. You may want to sell your⟪ business⟫ or offer
-  support a good source of local, wild-caught⟪ fish⟫. While
-  to allow Youtube and users to create customized television-style⟪ channels⟫ of their
- , so you can make an informed decision about your⟪ build⟫.⏎⏎9
-  is interested in how cells control the functional state of⟪ proteins⟫ and 
- , San Francisco or Seattle, try building [a⟪ store⟫] and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  include⏎⏎Factors Contributing to Crimes Against⟦ Tour⟧  →   several problems related to crimes against⟪ tourists⟫ that  (0.26, h1)
- ripsy before endoscopic removal. Most⟦ stones⟧  →  ary Stones⏎⏎Salivary⟪ stones⟫ are  (0.17, h1)
-  as indicating that, with geographically dispersed⟦ isol⟧  →   to determine “whether such isol⟪ates⟫ are  (0.26, h1)
- 8Haag and Sons, our local⟦ seafood⟧  →   to go for information on sustainable⟪ seafood⟫ in  (0.25, h1)
- , they were able to build 30⟦ in⟧  →  ikTrip first started building stores⟪ in⟫ St  (0.20, h1)
-  you will have a complete clone of your⟦ email⟧  →   have a complete clone of your⟪ email⟫ account  (0.26, h1)

#### L4 kv0 c42 (head h1) — work 0.016, rate 0.507 | cos(k, init)=0.03, cos(q, init)=0.13, cos(k, q)=-0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  charismatic ·  phenomenon ·  presence ·  understandably ·  tonight ·  simplicity ·  anywhere ·  inventions  *(init: Counts · _CHILD ·  stabbing ·  stabbed ·  Walking)*
- `key S_z`:  presence · UNITY · seat ·  dangerously ·  discontent ·  outpost ·  staging · near  *(init: Counts · _CHILD · /boot · -height ·  stabbed)*
- `key R`: atrice · iens · naz · ROSS · ilos ·  \n ·  Body · ilon  *(init: way · ways · avana · WAY · erna)*
- `key R_z`:  evapor · naz · (css · (body · .psi ·  perch ·  mqtt ·  Presents  *(init:  Recorder · avana ·  carrying · carry · way)*
- `query S`: \tb · ()){\n · (result · LB · )'],\n ·  LB · uron · аб  *(init: ))\r\n\r\n · .Cmd · ()))\n\n · _Copy · """\r\n\r\n)*
- `query S_z`: ()){\n · uron · blk · ole · orda · .webdriver · ){\n · ubern  *(init: .Cmd · _Copy · .mac · ICC · _tab)*
- `query R`: coln · udu · .': · ubber · "is · stract · cock · omi  *(init: width · uten · sla · gies · laus)*
- `query R_z`: coln · stract ·  McLaren · /source · .': · Successful · .Mapper · "is  *(init: width · ে ·  cramped ·  McCl · SHORT)*

**Top keys:**

- I'm not sure what you mean by 'PHP⟪ Email⟫ Migration',
- . HADOOP-1269⏎⏎DFS Scal⟪ability⟫: nam
- Schizophrenia”⏎⏎Excerpted from Nutrition and⟪ Mental⟫ Illness
-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
-  not skip on my promise to continue the series on⟪ game⟫ writing on
-  to be empowered to achieve their potential through education,⟪ environmental⟫ restoration,
- ⏎⏎Why Indian Idol 4 is such a compelling⟪ show⟫⏎⏎Let
-  console hack⏎⏎⏎⏎  • IKEA LACK TV⟪ unit⟫. ($

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  materials to sort it out. In the⟦ event⟧  →   sort it out. In the⟪ event⟫ that  (0.87, h1)
- Austin, TX -- (SBWIRE⟦)⟧  →   TX -- (SBWIRE⟪)⟫ --  (0.28, h1)
-  reach a height of 35-5⟦/⟧  →   height of 35-5⟪/⟫8  (0.97, h1)
-  — solarblade @ 6:12⟦ am⟧  →  blade @ 6:12⟪ am⟫⏎⏎⏎  (0.90, h1)
-  should slide off like water off a duck⟦'s⟧  →   slide off like water off a⟪ duck⟫'s  (0.80, h1)
- Status : Available For Download⏎Last checked⟦ :⟧  →   Available For Download⏎Last checked⟪ :⟫   (0.58, h1)

#### L4 kv0 c121 (head h1) — work 0.015, rate 0.434 | cos(k, init)=0.69, cos(q, init)=0.60, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`:  JAN · UMAN · >P · Jan · /U · >@ · /K · /W  *(init: -progress ·  JAN ·  agenda · Wa · FF)*
- `key S_z`:  JAN ·  EXEMPLARY · >@ · #{ · UMAN · ......... · </ · "\\  *(init: '\\ · Ahead ·  JAN · -progress ·  agenda)*
- `key R`: \']", · plode · plural · nan ·  respective · ?\n\n\n\n · dio · ascript  *(init: nek ·  Slee · etten · iddleware · tera)*
- `key R_z`: nan · plural ·  SO · plode · /profile · optic ·  differs ·  alleges  *(init: 上传 ·  Suk · Singapore · .¦ ·  Slee)*
- `query S`:  allegedly ·  brutally ·  recently ·  soon ·  anymore ·  abrupt ·  suddenly ·  kinda  *(init:  yesterday ·  Thursday ·  today ·  weekend ·  makeover)*
- `query S_z`:  abrupt ·  sidelines · requently · keit · yet · -il ·  brutally ·  allegedly  *(init:  yesterday ·  Thursday ·  makeover ·  weekend · aturday)*
- `query R`: il · ustomed · -pattern ·  soit ·  pattern · MASTER ·  patterns · -match  *(init:  ceremony · hands · ynthesis ·  hands · leur)*
- `query R_z`:  а · il · ustomed · <link · .OP · -pattern ·  Metadata · MASTER  *(init:  ceremony ·  trif · hands · .PL ·  Ceremony)*

**Top keys:**

-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
- Saturday, November 8, 2014⏎⏎⟪S⟫isterhood
-  Duct ¦ Endoscopic Salivary Surgery ¦⟪ Sal⟫ivary
-  Albany, SUNY⏎Site Menu ▼⏎⏎⟪Cr⟫imes Against
-  Stages of Enlightenment⏎Paramis · Meditation⏎⏎⟪B⟫uddh
-  lights are on⏎⏎What's Happening⏎⏎The⟪ Biggest⟫ Stories Of
- 7803⏎    5020 Bergen⏎⏎pro⟪te⟫ome 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  for black holes of stellar mass or greater⟦.⏎⟧  →   2011⏎⏎Black Hole⟪⏎⏎⟫A  (0.34, h0)
- 5020 Bergen⏎⏎proteome ⟦d⟧  →   Bergen⏎⏎proteome ⟪d⟫ynamics  (0.47, h1)
-  would continue to prioritize cybersecurity and data privacy⟦.⏎⏎⟧  →  rief of Year 2018⟪⏎⏎⟫As  (0.17, h1)
-  do it!' and then it happened".⟦ ⟧  →  !' and then it happened".⟪ ⟫⏎⏎  (0.58, h1)
-  justice. This is what the police represent⟦.⏎⏎⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.31, h0)
-  really useful).⏎⏎I come to talk about⟦ the⟧  →  Earn money⟪ …⟫ How  (0.24, h1)

### L4 kv1

#### L4 kv1 c81 (head h3) — work 0.022, rate 0.416 | cos(k, init)=0.49, cos(q, init)=0.55, cos(k, q)=+0.19

**Lens reads (trained; init in parentheses):**

- `key S`: .\n\n\n\n\n ·  🙂\n\n · "\n\n\n · ......\n\n · )\n\n\n ·  []\n\n\n ·  ).\n\n · }\n\n\n  *(init: })\n\n\n · )\n\n\n\n\n · )\n\n\n\n · >\n\n\n · }\n\n\n\n)*
- `key S_z`: .\n\n\n\n\n ·  []\n\n\n · ".\n\n · ",\n\n · ......\n\n · ():\n · \n\n\n · :\n\n\n  *(init: (\n\n ·  (\n\n · vron · :\n\n\n · ,.\n\n)*
- `key R`: weis · atomy ·  también · atre · notated · olest · tran · adays  *(init: weis · ]</ · :</ ·  (%) · alta)*
- `key R_z`: weis ·  Del ·  también · olest · covery · YSQL · etheless · atomy  *(init: weis · akhstan ·  (%) · :</ · comed)*
- `query S`:  ...\r\n · ::\n\n · \t\r\n\t\r\n · ~\n · =""/>\n ·  ...)\n · ）\n · \t\n\t\n  *(init: Ec ·  Science · Science ·  REQ · ****\n)*
- `query S_z`: ::\n\n ·  ...\r\n · =""/>\n ·  ***\n · ）\n ·  ...)\n · \t\r\n\t\r\n · (...)\n  *(init: Ec ·  REQ ·  JsonResponse ·  Science · Science)*
- `query R`: : ·  ** · arg · :- · \xa0\xa0\xa0\xa0 · :. ·  Feed ·  Bio  *(init: rede · wik ·  Millennium · Ps · LN)*
- `query R_z`: : · :- · arg · The · Bio ·  Bio · .: ·  **  *(init:  Ultra · rede · Ps · wik · -material)*

**Top keys:**

- iae. eLIFE. 43 pages.⏎⟪Ac⟫ademic literature
- ⏎⏎Factors Contributing to Crimes Against Tourists⏎⏎⏎⟪Tour⟫ism is
-  of rational discourse is exploited in modern dictatorships:⏎⏎⏎⟪And⟫ from here
- ie⏎⏎We are finally doing something evil-like.⏎⏎⏎⟪It⟫ is morning
-  tired man when he is down!" i roar⏎⟪A⟫ few black
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  sun sets behind a smokestack in Kansas City.⏎⏎⟪The⟫ sun sets
-  Tiny House⏎⏎Photo courtesy of Chris Tack⏎⏎⟪1⟫) You

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the epitimy of HELL!!!!!⟦ ⏎⟧  →   ⏎      Shore movies. ⏎⟪    ⟫ We  (0.97, h3)
- . You report the theft to the police⟦.⏎⏎⟧  →  . You notify the police.⏎⏎⟪Your⟫ children  (0.50, h3)
-  off in the direction of the news tower⟦.⏎⟧  →   is down!" i roar⏎⟪A⟫ few  (0.53, h3)
-  her son and the young woman from developing⟦.⏎⏎⏎⟧  →   are easy enough to live with⟪.⏎⏎⏎⟫Much  (0.44, h2)
-  719 852 1023?⏎⏎⏎⏎⟦⏎⏎⏎⟧  →   kgs. Of rice?⏎⏎⏎⏎⟪⏎⏎⏎⟫548  (0.69, h2)
-  I took clomid :) good luck x⟦⏎⏎⟧  →   I make Sense) lol⏎⏎⟪   ⟫ And  (0.26, h3)

#### L4 kv1 c109 (head h3) — work 0.016, rate 0.432 | cos(k, init)=0.17, cos(q, init)=0.27, cos(k, q)=-0.01

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe ·  glean ·  inevitably · InThe · maybe · Maybe ·  ostensibly ·  the  *(init: part ·  transport ·  transported ·  temporal ·  Way)*
- `key S_z`:  be · 이 · feas ·  glean · subclass · ('; ·  wich · licable  *(init: part ·  transported ·  WHERE ·  rupture ·  temporal)*
- `key R`: lessly ·  certain · alyze · éd · ifie · arily · LEY · etry  *(init: [W · ically ·  W ·  anyone · unks)*
- `key R_z`: LEY · éd ·  certain · lessly ·  fits ·  hypnot · /gl · /use  *(init: [W ·  W ·  fundamentally ·  itertools ·  Mort)*
- `query S`: cannot · :I ·  NG ·  repeatedly ·  Self · (Block ·  recently ·  WE  *(init:  transportation ·  transport ·  withdrawn ·  Forward ·  PW)*
- `query S_z`:  who ·  to · cannot · _TO ·  They · _All · (Block · _CC  *(init:  transportation ·  PW · (Property ·  Forward ·  Raw)*
- `query R`: 's ·  was · -rich · , ·  is ·  and ·  eventually ·  best  *(init:  of · icularly · ful ·  and ·  instead)*
- `query R_z`: 's ·  is ·  was · -rich · , ·  had ·  rain ·  provides  *(init:  of ·  is · icularly · sum ·  and)*

**Top keys:**

-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  evaluate responses. The guide addresses tourist crimes committed in⟪ the⟫ United States
- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
-  influence of a Uranus transit. When Uranus⟪ strikes⟫ you know
-  to determine whether isolates are sufficiently closely related that⟪ the⟫ probability of
-  head and brain injuries. Brain injury can occur when⟪ the⟫ head has
-  student for their academic and athletic achievements. Additionally,⟪ the⟫ res-

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Rock Lee⏎⏎I’ve reviewed themes for⟦ N⟧  →  ⟪K⟫ur  (0.55, h3)
-  major players such as Speedway, Hess,⟦ Sun⟧  →  ⟪What⟫ Are  (0.76, h3)
-  of the contents of the data structure that⟦ it⟧  →   whereas the methods that that it⟪ invokes⟫ (  (0.81, h3)
-  different activities like translation of new proteins,⟦ ch⟧  →  ⟪•⟫ E  (0.56, h3)
- ants.com/what-is-backcasting-and⟦-d⟧  →  ⟪Take⟫ the  (0.67, h3)
-  heads to make conversation. This helps you⟦ to⟧  →   others. This helps you to⟪ take⟫ suggestions  (0.86, h3)

#### L4 kv1 c56 (head h2) — work 0.016, rate 0.476 | cos(k, init)=0.32, cos(q, init)=0.48, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`: ANTE · inear · warz · verter · _THREADS · .norm · ！” · DIC  *(init: ！” · 475 ·  "-", · VRT · 水)*
- `key S_z`: ANTE · .norm · _THREADS · inear · verter · warz · wizard · 円  *(init: VRT · 水 ·  "-", · wizard · rstrip)*
- `key R`:  M · sk · ered · ering · STS · SK ·  each · M  *(init: ).\\ · ).</ · )</ · esz · trak)*
- `key R_z`:  M · sk · ered · ressing · SK · STS · ).\n\n · ering  *(init: ).\\ · )</ · tr · =out · ).</)*
- `query S`:  soul ·  PvP ·  Europe ·  doll ·  Raid ·  souls ·  daddy ·  guts  *(init:  servant ·  skirt ·  meticulously ·  vacant ·  hut)*
- `query S_z`:  Raid · tin · Guild ·  Jarvis ·  vice ·  eles ·  PvP ·  PROVIDED  *(init:  carriage ·  vacant · too ·  skirt ·  hastily)*
- `query R`:  on · , ·  from ·  everywhere ·  you ·  all ·  and · 's  *(init: 's ·  agent ·  Bren · ropp · prop)*
- `query R_z`:  on · , ·  from ·  all ·  everywhere ·  in · -h ·  of  *(init:  Bren ·  got ·  takeover · 's ·  agent)*

**Top keys:**

-  that it protects. The global FSNamesystem lock⟪ is⟫ still needed
-  under the Uranus transit. Therefore a Jupiter transit⟪ can⟫ bring you
-  night, BUT A COMMAND. YES, A COMMAND⟪!⟫ An evil
-  of Duty is a perennial beast, and Skylanders⟪ is⟫ now a
- , we can make our application data-mine Youtube⟪ to⟫ create a
-  the front of the cranium.The frontal lobe⟪ is⟫ considered a
-  (monoamine oxidase)⏎Dementia paraly⟪tica⟫: This
-  is currently occupied by 36-year old Casey Blake⟪,⟫ whose range

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Serine excess⏎Prolactin⟦ excess⟧  →  Histapenia – copper excess⟪⏎⟫Hist  (0.49, h3)
-  put a fat washer on top of each⟦ bolt⟧  →   dropped in each of the bolts⟪.⟫ I  (0.42, h3)
-  Clomid; Soya Isoflav⟦ones⟧  →   Soya Isoflavones⟪ are⟫ derived  (0.23, h2)
-  a position change to left field (when⟦ Ramirez⟧  →  36-year old Jamey Carroll⟪ has⟫ been  (0.06, h2)
-  the Uranus transit. Therefore a Jupiter⟦ transit⟧  →   happy? Choose a Jupiter transit⟪.⟫ Carry  (0.57, h3)
-  present period of modern technical development, a⟦ dictatorship⟧  →  . It was the first dictatorship⟪ in⟫ the  (0.45, h3)

#### L4 kv1 c91 (head h2) — work 0.014, rate 0.445 | cos(k, init)=0.43, cos(q, init)=0.46, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`: ....\n\n · ......\n\n · }))\n\n ·  ”\n\n · >Title · "\r\n\r\n\r\n · '],\n\n ·  ....\n\n  *(init:  weird ·  quest ·  queer · -testing ·  deeper)*
- `key S_z`: >Title · ....\n\n · ...]\n\n · raquo · ......\n\n · __), · cid · '],\n\n  *(init:  queer ·  quest ·  eds · spo · -testing)*
- `key R`: \n\n ·  Again · '}\n\n · '\n\n\n · strap · iter · ?\n\n\n\n · '\n\n  *(init: olla · ARY · ?\n\n\n · ?\n\n\n\n · ¦$)*
- `key R_z`: \n\n · '}\n\n · ()\n\n · }')\n\n · /'\n\n · '\n\n ·  Again · //\n\n  *(init:  along ·  murderer ·  drafted · ARY · ¦$)*
- `query S`:  soon ·  allegedly ·  thereby ·  Soon ·  fate ·  NOW · probably ·  nexus  *(init:  Man ·  probably ·  saints ·  man ·  revealed)*
- `query S_z`: pute · この · directive ·  \xa0 ·  sidelines ·  fate ·  Winner · ende  *(init:  saints ·  fate ·  Man ·  Authors ·  probably)*
- `query R`: \n\n ·  […]\n\n ·  …\n\n ·  Non · …\n\n · Wiki ·  sui ·  #\n\n  *(init: -su · -area · areas ·  Areas · orca)*
- `query R_z`: \n\n ·  Non ·  non · '])\n\n ·  …\n\n · ................................................................ ·  […]\n\n · ak  *(init: -su · -area · areas · Areas ·  pragmatic)*

**Top keys:**

-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
-  HADOOP-1269⏎⏎DFS Scalability⟪:⟫ namen
- ⏎only $10⏎Minimum option price⏎⏎How⟪ does⟫ binary options
-     5020 Bergen⏎⏎proteome ⟪d⟫ynamics and
- ⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald Sterling⟪,⟫ Free Speech
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
- 7, 2020,⏎⏎Next Article: Ethics⟪ in⟫ Communication⏎⏎
- , hence the similar title.smoke⏎⏎Predator⟪ of⟫ Flame⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  $10⏎Minimum option price⏎⏎How⟦ does⟧  →  ⏎Minimum option price⏎⏎How⟪ does⟫ binary  (0.29, h2)
- Last checked : 21 Minutes ago!⏎⏎⟦The⟧  →  on Online⏎⏎⏎⏎Title : The⟪ Fi⟫ery  (0.45, h3)
-  for the materials that you need.⏎⏎House⟦ Ren⟧  →  Home Ren⟪ovation⟫ Ideas  (0.93, h3)
-  period only 2-3 years;⏎⏎⟦G⟧  →  G⟪yn⟫o  (0.72, h3)
-  Results showed that, on average, ⟦37⟧  →  New Research Links 37⟪%⟫ of  (0.57, h3)
-  useful).⏎⏎I come to talk about the⟦ passive⟧  →  Earn⟪ money⟫ …  (0.33, h2)

### L4 kv2

#### L4 kv2 c75 (head h4) — work 0.024, rate 0.522 | cos(k, init)=0.23, cos(q, init)=0.23, cos(k, q)=+0.49

**Lens reads (trained; init in parentheses):**

- `key S`:  kinds ·  understandably ·  primarily ·  ostensibly ·  largely ·  simply ·  scientific ·  charismatic  *(init:  COLL · .uni · (bc · 973 · ADC)*
- `key S_z`: /account ·  grip ·  kinds · inspect ·  bunch · _near ·  atop ·  SMALL  *(init:  COLL · .uni · [:,: · 046 ·  moder)*
- `key R`: atrice · zech ·  \n \n ·  \n · iddleware ·  manoe · iare · \n \n  *(init: atables · egov · ivol · iler ·  Drupal)*
- `key R_z`: zech · _POINTER ·  insn ·  \n \n · atrice ·  fiberglass ·  φ · _filepath  *(init:  Drupal ·  flaming · jom ·  DAM · ivol)*
- `query S`: */\n\n · ?). · "]). · """\n\n · !). · ”). · ")\r\n · """\r\n\r\n  *(init:  palabras · ?', · .getText · "https · ño)*
- `query S_z`: ?). · /'. · /", · '), · :? · )?\n\n · ")\r\n · ”).  *(init: ionale · (Resource ·  palabras · arendra · ?',)*
- `query R`: uve · istrator · obble · adol · oise · ront · unicode · gether  *(init: olta · .catch ·  characteristic · ologi · etta)*
- `query R_z`: obble · unicode · istrator · (API ·  Neg · islation · LineEdit ·  Sind  *(init:  characteristic · _rt ·  constit · .at · Tex)*

**Top keys:**

-  of ⏎      time. The mentioning of the command⟪ sends⟫ shivers
-  exhausted and you donor have the means to have it⟪ fixed⟫ or renovated
- ⏎⏎I'm not sure what you mean by '⟪PHP⟫ Email Migration
-  to advise you when best to take si and what⟪ dosage⟫?⏎⏎I
-  to thrive due to the abundant supply of cheap timber⟪ paired⟫ with relatively
-  is preposterous. First of all, his⟪ attitude⟫ towards women
-  14 May 1948, American President Truman⟪ extended⟫ recognition to
-  nice knowing you guys" i cough before ending the⟪ call⟫. "

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . Roofing materials are extravagant not neglect⟦ing⟧  →   it out. In the event⟪ that⟫ the  (0.41, h5)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  , TX -- (SBW⟪IRE⟫)  (0.90, h4)
- Thanks in advanced!!⏎⏎share¦improve⟦ this⟧  →   in advanced!!⏎⏎share¦im⟪prove⟫ this  (0.79, h4)
-  choice should slide off like water off a⟦ duck⟧  →   slide off like water off a⟪ duck⟫'s  (0.61, h4)
- , “it expects what never was and⟦ never⟧  →  it expects what never was and⟪ never⟫ will  (0.38, h5)
-  balance me out?⏎no reactions⏎⏎comments⟦ (⟧  →   out?⏎no reactions⏎⏎comments⟪ (⟫7  (0.77, h5)

#### L4 kv2 c62 (head h4) — work 0.018, rate 0.453 | cos(k, init)=0.65, cos(q, init)=0.82, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`:  comment · \tname · 378 ·  ORDER ·  blog · _iter · 29 ·  hiatus  *(init: -icon · -centric · \tevent · -size ·  Kindle)*
- `key S_z`: ,line · _INLINE · =email · _iter ·  _\n\n · Toggle ·  ORDER ·  /><  *(init: -icon · >Name · .peer · 结 · .rmtree)*
- `key R`: atures ·  *\n ·  # · activ · ذ ·  ?\n ·  medio · Generic  *(init: atures · olist · ug ·  mug ·  *\n)*
- `key R_z`: atures ·  *\n · :N ·  Fellow · 46 ·  * ·  medio · Thread  *(init: atures · olist ·  :)\n ·  *\n ·  mug)*
- `query S`:           \n · *\r\n · ***\n ·               \n · \n \n ·            \n ·  <\n ·        \n  *(init:  afs ·  *\n\n ·  Sand ·  HashSet ·  ()\n)*
- `query S_z`: *\r\n ·           \n · *\n ·  *\n ·  <\n · ::\n · ***\n · >,\n  *(init:  afs ·  HashSet ·  ()\n ·  Sand ·  *\n\n)*
- `query R`: +\n\n ·  ?\n ·  +\n\n ·  ?\n\n · ?\n\n\n\n · ???\n\n · iner · ups  *(init: \xa0\n ·  Earlier · \xa0\xa0 ·  \xa0 · \xa0)*
- `query R_z`:  ?\n ·  +\n\n ·  ?\n\n · ???\n\n · +\n\n · =\n\n · ups · iner  *(init:  \xa0 ·  Earlier · 89 · Earlier · \xa0\xa0)*

**Top keys:**

-  Online⏎⏎⏎⏎Title : The Fiery Cross⏎Author⟪ :⏎⟫Rating :⏎
-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
-  of global FSNamesystem lock⏎⏎⏎⏎    • Type⟪:⟫ Bug⏎
- 520. doi:10.3201/eid⟪130⟫3.
-  of November 1st 2015.⏎⏎All⟪ posts⟫ will be
-  Shiritsu Ebisu Chuugaku — solarblade⟪ @⟫ 6
- 1⏎⏎Part-Timing at Evil Organization⏎Author⟪ /⟫ Cherub
-  Action, activity and the chance to play⏎⏎566⟪946⟫3776

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . –  Shelagh Jan 15⟦ '⟧  →   what frequency.⏎⏎share¦im⟪prove⟫ this  (0.30, h4)
-  your sysadmins about a VPN connection.⏎⏎⟦share⟧  →   in advanced!!⏎⏎share¦im⟪prove⟫ this  (0.39, h4)
-  out?⏎no reactions⏎⏎comments (7⟦)⏎⏎⟧  →  no reactions⏎⏎comments (7⟪)⏎⏎⟫   (0.68, h4)
- isu Chuugaku — solarblade @⟦ ⟧  →  ugaku — solarblade @⟪ ⟫6  (0.48, h4)
- 2013) - News -⏎Switch Lights⟦⏎⏎⟧  →  3) - News -⏎Switch⟪ Lights⟫⏎⏎  (0.81, h4)
- ⏎⏎⏎⏎    • Type: Bug⏎   ⟦ •⟧  →  ystem lock⏎⏎⏎⏎    • Type⟪:⟫ Bug  (0.47, h5)

#### L4 kv2 c46 (head h5) — work 0.018, rate 0.516 | cos(k, init)=0.60, cos(q, init)=0.61, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  ".$ · *X · "description · .X · (` · ….. · _FIX · '%(  *(init: .X ·  .$ · """\r\n · .writeln · """\n)*
- `key S_z`:  ".$ · *X · ![ · ={{ · =$( · (` · '%( · !(  *(init: 邮箱 · ổ ·  .$ ·  $\\ · .X)*
- `key R`: tee · ram · rant · NES · /$ · arna ·  respectively · dad  *(init: ups · dia ·  instagram · ruz · di)*
- `key R_z`: ram · 007 · rant · tee · .rm · _UNDER ·  Infer · /$  *(init:  instagram · ups · .jdbc · \ufeff\n\n · di)*
- `query S`: （ ·  （ ·  ” ·  【 ·  bla · >[ ·  [ · 【  *(init:  ! ·  !\n\n · kn ·  neighbours ·  collaborate)*
- `query S_z`:  [ · [ · >[ ·  ” · （ · ![ ·  ![ ·  '[  *(init:  ! · kn · Runnable ·  klein ·  neighbours)*
- `query R`: \xa0 · \xa0\xa0 · arms · ZZ ·  \xa0 \xa0 ·  Effect ·  Reason · finally  *(init: \xa0 · arton · s ·  wink · ?\n\n)*
- `query R_z`: ZZ ·  ZZ ·  turkey ·  Jeans ·  Reason ·  markdown ·  recession ·  zar  *(init: arton · The ·  The · Ha · Kon)*

**Top keys:**

- schizophrenia" is an inadequate and misleading diagnosis⟪."⟫Disper
-  spontaneously within a period only 2-3 years⟪;⏎⏎⟫Gyn
-  They have been dubbed “the natural Clomid,”⟪⏎⟫    As
-  a particular US legal rationale, such as calling foreign⟪.⟫ will be
-  hinting at the joys of a Christmas to come⟪?⏎⏎⏎⟫Of course
-  the Sisterhood of the World Bloggers Award by⟪ ⏎⟫Thanks for
-  attention that can be sustained effortlessly for hours on end⟪.[⟫1]
- , tulips, onions and the true lilies⟪.⏎⏎⏎⟫    Lily

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Florida. See map.⏎⏎Life cycle[⟦edit⟧  →   Luna moth)⏎Jump to:⟪ navigation⟫,  (0.83, h4)
-  US legal rationale, such as calling foreign⟦.⟧  →  , after the Dutch government gave⟪.A⟫ brief  (0.26, h5)
-  is to be sold up being for weeks⟦.⏎⏎⟧  →   your body needs even while searching⟪.⏎⏎⟫G  (0.27, h5)
-  machinery also reassures that⟦ ⟧  →   study proteins and protein complexes,⟪ ⟫and  (0.22, h5)
-  far more lax with their standards. What⟦â⟧  →   to endorse others. Thereâ⟪€™⟫s  (0.59, h5)
-  and the companies direct costs would decrease significantly⟦.⏎⏎⟧  →   companies direct costs would decrease significantly⟪.⏎⏎⟫Overall  (0.37, h5)

#### L4 kv2 c58 (head h5) — work 0.018, rate 0.492 | cos(k, init)=0.33, cos(q, init)=0.80, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`:  })\n\n\n · __)\n\n\n · ...">\n · ()")\n · …\n\n\n ·  ----------------------------------------------------------------------\n · )'],\n ·  ^=  *(init: )))), · ','=', · ')), · ög · ":{\n)*
- `key S_z`:  ^= · ANTE · .parametrize · _BLOCKS · ерж · ()")\n · ITHUB · _THREADS  *(init: tbody · gota · ')), · The ·  =======)*
- `key R`: ressing · dig ·  herself · >All · hof · ections · änge · -facing  *(init: _REAL · ightly · urret · ográf · strap)*
- `key R_z`: ressing · dig · hof · .)\n\n · -facing · >All ·  eff · ections  *(init: _REAL · urret · ightly ·  countryside ·  cunt)*
- `query S`:  freaking ·  anymore ·  abound ·  hope ·  Europe ·  hopefully ·  young ·  wisely  *(init:  winter · 主 ·  intended ·  sincerely ·  main)*
- `query S_z`:  daring ·  Ain ·  brav ·  other ·  freaking ·  Honestly ·  TW ·  Unc  *(init: 主 ·  主 ·  main ·  afin ·  sincerely)*
- `query R`: -rich ·  saying · ely ·  com ·  terms · ended ·  says ·  about  *(init: -rich · -based ·  survival ·  and ·  something)*
- `query R_z`: -rich ·  com ·  tells ·  says ·  places ·  saying ·  it ·  about  *(init: -rich · -based ·  survival · Something · What)*

**Top keys:**

-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  level — men who could think and act independently.⟪ The⟫ totalitarian system
-  in Atlanta and only two in St. Louis.⟪ The⟫ different counties
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  and go over and talk and what not, in⟪ the⟫ middle of
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are
-  now a $1.5 billion dollar franchise.⟪ The⟫ company just

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  thanks to modern methods of communication, it⟦ is⟧  →   such men; thanks to modern⟪ methods⟫ of  (0.16, h4)
-  ratio is to be 1 : ⟦2⟧  →   water is 2 : ⟪1⟫.  (0.56, h5)
-  if a doctor examines you (apart⟦ from⟧  →   doctor examines you (apart⟪ from⟫ some  (0.68, h5)
-  them to be gone for good... Do⟦ you⟧  →   wanted to protect? Do you⟪ want⟫ them  (0.07, h5)
-  the drill bit quickly, so I had⟦ to⟧  →   clogged the drill bit quickly⟪,⟫ so  (0.29, h4)
- Status : Available For Download⏎Last checked⟦ :⟧  →   Available For Download⏎Last checked⟪ :⟫   (0.47, h4)

### L4 kv3

#### L4 kv3 c127 (head h7) — work 0.023, rate 0.422 | cos(k, init)=-0.02, cos(q, init)=-0.01, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  the ·  The · The · the · …the · -the ·  THE ·  a  *(init:  burger ·  obese · ativos · .restaurant ·  Restaurant)*
- `key S_z`: . · , · .parametrize · ANTE · caf · -INF · _consum · __',  *(init: ativos ·  mismo ·  burger ·  Menschen ·  Burger)*
- `key R`: oretical · ])** · ither · indsight · )” ·  rest · ).</ · fts  *(init:  Behavioral ·  meal ·  menu ·  behavioral ·  Olympia)*
- `key R_z`: ])** ·  passing · criptive · .) · ither ·  Howard · indsight · .)\n\n  *(init:  meal ·  menu ·  Behavioral ·  steak ·  restaurants)*
- `query S`:  weird ·  understandably ·  thankfully ·  oddly ·  freaking ·  ironically ·  technically ·  kinda  *(init:  callee ·  functionalities ·  juego · Reg · -performance)*
- `query S_z`:  legitimately ·  admittedly ·  thankfully ·  technically ·  fallback ·  dentro ·  respawn · -ish  *(init:  callee ·  juego · ounters · Booking · forcer)*
- `query R`:  organizations · ano · .\r\n ·  organisations · .“ · urv · iban · ."  *(init: spa ·  Mature ·  infr ·  Intr ·  functionalities)*
- `query R_z`: .“ ·  organizations · .And · ." · .\r\n · ."),\n · .\n ·  organisations  *(init:  infr ·  Intr ·  Mature ·  pudding ·  ce)*

**Top keys:**

- id flower has a solid column in the center of⟪ the⟫ flower that
-  now a $1.5 billion dollar franchise.⟪ The⟫ company just
- able, shi, and in the case of⟪ the⟫ Sanskrit
-  and go over and talk and what not, in⟪ the⟫ middle of
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  the contents of the data structure that it protects.⟪ The⟫ global FS
-  in Atlanta and only two in St. Louis.⟪ The⟫ different counties

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  drama. The interesting parts were few and⟦ far⟧  →   The interesting parts were few and⟪ far⟫ between  (0.65, h7)
- , [new sites are] few and⟦ far⟧  →  new sites are] few and⟪ far⟫ between  (0.46, h7)
-  meant for vintage-era hockey. What-the⟦-⟧  →   for vintage-era hockey. What⟪-the⟫-  (0.54, h7)
-  wont have to worry about life and it⟦'s⟧  →   wont have to worry about life⟪ and⟫ it  (0.57, h7)
-  Sanskrit, the first two syllables⟦,⟧  →  krit, the first two syll⟪ables⟫,  (0.10, h7)
-  used this service, so I can't⟦ really⟧  →   used this service, so I⟪ can⟫'t  (0.22, h7)

#### L4 kv3 c44 (head h7) — work 0.017, rate 0.528 | cos(k, init)=0.55, cos(q, init)=0.30, cos(k, q)=+0.45

**Lens reads (trained; init in parentheses):**

- `key S`: _THREADS ·  ^= · Ans ·  Widgets · _estimators · -----------\n · .sz · __)\n\n\n  *(init: ))\n\n\n · ."\n\n\n · __)\n\n\n · ,…\n\n · )))\n\n\n)*
- `key S_z`: _THREADS ·  Widgets ·  ^= · -----------\n · _REPLY · _estimators · bcrypt · ITHUB  *(init:  Poe ·  presidents · .fun · Movies · __':\n)*
- `key R`:  and · -covered · -only · –and · ker · eller · ellers · elen  *(init:  bidding ·  placement · imid ·  stati ·  directories)*
- `key R_z`: -covered · -only ·  and · STDOUT · .apache · –and ·  when · elen  *(init:  bidding ·  placement · Coin ·  directories ·  king)*
- `query S`:  ppl ·  freaking ·  famously ·  Pepsi ·  Rene ·  liken ·  crow ·  roommate  *(init:  Obama ·  Romney · Obama ·  presidents ·  Elon)*
- `query S_z`:  eliminar ·  karena ·  GLint · READ ·  Rene ·  Mattis ·  Pepsi · _CURSOR  *(init:  Romney ·  Obama ·  Mattis · Obama · wayne)*
- `query R`:  honor · ajan ·  roy · -covered · h · Ã ·  '% · ulin  *(init:  his ·  His · His · igham · his)*
- `query R_z`:  '% ·  honor · ajan ·  roy ·  Bowen ·  fel ·  vas · -covered  *(init:  peaked ·  commanding ·  surgical ·  Investors ·  Surg)*

**Top keys:**

-  read?⏎I'll never read the Lord of the⟪ Rings⟫ books,
-  level — men who could think and act independently.⟪ The⟫ totalitarian system
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  earlier, Google identified a vulnerability in a Google+⟪ API⟫. As
-  started building stores in St. Louis and Atlanta.⟪ The⟫ markets were
-  when a guy like Felipe Lopez went for less money⟪.⟫ Even using
-  is a sure check for this kind of material.⟪ The⟫ higher the
- ers. Aspirin Research trials suggest that aspir⟪in⟫, at

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  assistants even at the lowest level — men⟦ who⟧  →   qualified assistants even at the lowest⟪ level⟫ —  (0.32, h7)
- 't look at things from His perspective,⟦ you⟧  →  't look at things from His⟪ perspective⟫,  (0.08, h6)
-  when a guy like Felipe Lopez went for⟦ less⟧  →  letti's worst offseason decisions⟪,⟫ especially  (0.11, h7)
-  birch veneer is a cavity filled⟦ with⟧  →   birch veneer is a⟪ cavity⟫ filled  (0.65, h7)
- 's Net_IMAP library, which has⟦ some⟧  →  's Net_IMAP library,⟪ which⟫ has  (0.20, h7)
-  suggest that aspirin, at full dose⟦,⟧  →   and paracetamol does⟪ work⟫ in  (0.09, h7)

#### L4 kv3 c55 (head h7) — work 0.017, rate 0.463 | cos(k, init)=0.74, cos(q, init)=0.73, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`: inition · (f · ategor ·  `{ · {\n ·  Policy ·  {\r\n · igure  *(init:  ```\n · ."""\n\n · ',{\n · Edit · """\r\n\r\n)*
- `key S_z`: {% · inition · ={{ · {\n ·  {\r\n · ategor · igure ·  ({  *(init: .atom · ></ ·  ```\n · ``` · ={{)*
- `key R`:   \n · *: · fix ·  await · -list ·   \n\n · zbek ·  Proposal  *(init: sonian · dney ·  Zucker · =\n\n · opi)*
- `key R_z`: Prop · :N · *math ·  publications · Table · ¦null · References ·  exacerb  *(init: *math · =\n\n · Prop ·  Wan ·  pubs)*
- `query S`: ,\\\n ·  derp · ้ · 388 ·  theor ·  eine · ُ ·  đ  *(init:  stricter · achu · ُ ·  NEG · _RS)*
- `query S_z`: ้ · ,\\\n · __(\n · )(\n · ──────── ·  {{\n ·  \\\r\n ·  diesem  *(init: .ReadFile · ُ ·  NEG · achu ·  stos)*
- `query R`: Discussion ·  Discussion ·  sé · ]\n ·  prospect · marked ·  models · \xa0  *(init: nofollow · Discussion · ider · anter · ums)*
- `query R_z`: Discussion ·  Discussion · ]\n ·  sé ·  RS · marked ·  FS · WT  *(init: Discussion · nofollow ·  ACS ·  TS ·  GS)*

**Top keys:**

- ichia coli Cluster Evaluation⏎⏎Cite This Article⟪⏎⏎⏎⟫Highlight and
-  at Albany, SUNY⏎Site Menu ▼⟪⏎⏎⟫Crimes
-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
-  $1000⏎up to 92%⏎Minimum⟪ deposit⟫⏎only
- 1⏎⏎Part-Timing at Evil Organization⏎Author⟪ /⟫ Cherub
- geny.onishchenko@uib.no⏎⟪ ⟫ • Phone
-  Closed⏎    • Priority: Major⏎    •⟪ Resolution⟫: Fixed
-  Integral · Esoteric · Meditation⏎⏎Part of a⟪ series⟫ on⏎⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  if it was a production server.)⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.48, h7)
- -forecasting/⏎⏎Other suggestions?⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.67, h7)
- , you'll find more options.⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.49, h7)
-  described above in the Area arrangement. Br⟦ь⟧  →   in the Area arrangement. Br⟪ь⟫kers  (0.86, h6)
- ? Would soy balance me out?⏎no⟦ reactions⟧  →   soy balance me out?⏎no⟪ reactions⟫⏎⏎  (0.75, h7)
-  values, deep friendship and mutual respect.⏎⏎⏎⟦ ⟧  →   deep friendship and mutual respect.⏎⏎⏎⟪ ⟫ •  (0.75, h7)

#### L4 kv3 c78 (head h6) — work 0.015, rate 0.456 | cos(k, init)=0.66, cos(q, init)=0.79, cos(k, q)=+0.48

**Lens reads (trained; init in parentheses):**

- `key S`:  campus ·  buildings ·  city ·  District ·  City ·  Cities ·  campuses ·  district  *(init:  Cities ·  neighborhoods · City ·  City · city)*
- `key S_z`:  District · city ·  campus ·  City ·  district ·  Cities ·  city ·  campuses  *(init: city ·  Cities · City ·  City ·  neighborhoods)*
- `key R`:  residents · Located ·  location ·  Located ·  Residents ·  amenities · Residents ·  inhabited  *(init:  residents ·  Located ·  site ·  hosting ·  frequ)*
- `key R_z`:  residents ·  amenities ·  Residents · Located ·  locations · Residents ·  location ·  located  *(init:  residents ·  site ·  buildings ·  Located ·  amenities)*
- `query S`:  Downtown ·  Campus ·  hallway ·  campus ·  district ·  downtown ·  situated ·  courtyard  *(init:  Downtown ·  Tower ·  homeless ·  Decorating ·  renovations)*
- `query S_z`:  Campus · -campus · icum ·  Downtown ·  district ·  provinc ·  STREET ·  staircase  *(init:  Downtown ·  Tower ·  Blvd ·  Decorating ·  rooftop)*
- `query R`:  residents ·  tenants ·  traffic ·  tenant ·  campus ·  Residents ·  residential ·  Traffic  *(init:  residents ·  renovated · ERM ·  tenants ·  tres)*
- `query R_z`:  residents ·  tenants ·  residential ·  traffic ·  Residents ·  tenant ·  campus ·  Parking  *(init:  residents ·  renovated ·  tenants ·  renovations ·  tiles)*

**Top keys:**

-  Maybe if she could find another way to the first⟪ floor⟫. Where
-  L 2 0 1 4 Each⟪ location⟫ features a
-  Thormøhlens gate 53 A/B⟪⏎⟫    
-  my clothes, and I head towards Fureai⟪ Park⟫.⏎⏎Confirm
-  police.⏎⏎You see a suspicious character walking across private⟪ property⟫, looking
- . But there are plans to extend it to other⟪ cities⟫ and towns
- 're tough. With permitting and approvals, [new⟪ sites⟫ are]
-  in a Montreal choir room at Muse, an arts⟪ center⟫ for the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  way.⏎There was a window just above⟦ a⟧  →   place of clean air. The⟪ house⟫ was  (0.16, h7)
-  no one is around, I walk through⟦ the⟧  →   I head towards Fureai⟪ Park⟫.⏎⏎  (0.42, h7)
-  police.⏎⏎You hear loud partying next⟦ door⟧  →  You hear loud partying next⟪ door⟫ that  (0.19, h7)
- . Both live at a residential center run⟦ by⟧  →  . Both live at a residential⟪ center⟫ run  (0.42, h7)
- ⏎    Thormøhlens gate⟦ ⟧  →   Thormøhlens gate⟪ ⟫53  (0.43, h7)
-  than 2,000 soldiers, its⟦ runway⟧  →   Command the use of seven military⟪ bases⟫ –  (0.18, h7)

### L4 kv4

#### L4 kv4 c119 (head h8) — work 0.022, rate 0.572 | cos(k, init)=0.12, cos(q, init)=0.31, cos(k, q)=+0.19

**Lens reads (trained; init in parentheses):**

- `key S`:  Weinstein ·  avocado ·  dearly · _userdata ·  paperback ·  knowledgeable ·  understandably ·  wonderfully  *(init: !\n\n\n\n · ouv · ()},\n ·  😉\n\n · ков)*
- `key S_z`: _userdata ·  Weinstein · .hardware · acomment ·  avocado · _CAPACITY ·  iç · userinfo  *(init: choices ·  urg · Bug · enthal · ro)*
- `key R`: olicited · ampus · antium · ► · _ns · /common · OperationException · (COM  *(init: oth · Stopping · azel · me · uts)*
- `key R_z`: olicited · (COM · _ns ·  Hud · ► · antium · /common ·  Restoration  *(init:  hur · Stopping · Related ·  frankly ·  Louise)*
- `query S`:  kinda ·  supposedly ·  vaguely ·  weird ·  sizable ·  astonishing ·  enormous ·  portraying  *(init:  über ·  flurry ·  emerge ·  neuro ·  angst)*
- `query S_z`:  kinda ·  garner ·  portraying ·  vaguely ·  verge ·  undertaking ·  worthwhile ·  sizable  *(init:  über ·  embar ·  ohne ·  Unc ·  indulge)*
- `query R`:  and ·  which · ously ·  sure ·  ( ·  delic · -like ·  ``  *(init: iki · ôle · uis · ice · lessly)*
- `query R_z`:  and ·  delic ·  ( ·  as ·  ass ·  sure · ously ·  which  *(init:  as · iki ·  rides · Client ·  when)*

**Top keys:**

-  other close ally in the region, under the pretext⟪ of⟫ humanitarian operations
-  forecasting? http://www.spiderfinancial.com/support⟪/documentation⟫/num
- yny, well it has been there since the advent⟪ of⟫ Man and
-  ⏎8. What book character do you most identify⟪ with⟫?⏎The
-  business valuator to get an objective and realistic understanding⟪ of⟫ your company
-  is showing signs of worry as the Dow Jones industrial⟪ average⟫ plunged more
- -feeding, there are some restrictions on the use⟪ of⟫ anti-inflammatory
-  the loud-speaker, eighty million people were deprived⟪ of⟫ independent thought

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  ally in the region, under the pretext⟦ of⟧  →   the region, under the pretext⟪ of⟫ humanitarian  (0.95, h8)
-  well it has been there since the advent⟦ of⟧  →   has been there since the advent⟪ of⟫ Man  (0.99, h8)
-  in the admin welcome message at the top⟦ of⟧  →   admin welcome message at the top⟪ of⟫ this  (0.99, h8)
-  the new type of the uncritical recipient⟦ of⟧  →   type of the uncritical recipient⟪ of⟫ orders  (0.98, h8)
- , there are some restrictions on the use⟦ of⟧  →   are some restrictions on the use⟪ of⟫ anti  (0.98, h8)
-  veneer, it goes into a land⟦ of⟧  →  , it goes into a land⟪ of⟫ mush  (1.00, h8)

#### L4 kv4 c37 (head h8) — work 0.016, rate 0.424 | cos(k, init)=0.54, cos(q, init)=0.65, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`:  Hollande ·  understandably · Obviously ·  LSU ·  Moss ·  everybody ·  comfy ·  TMZ  *(init:  socialism · III ·  colonization ·  socialist ·  Legion)*
- `key S_z`:  Hollande ·  LSU ·  Moss ·  MDMA · olie ·  TMZ ·  Buffett ·  Legion  *(init:  Legion ·  socialism · III ·  socialist ·  confess)*
- `key R`: \xa0\xa0\xa0 · CK ·  :-) · ienne · s · 们 ·  bytearray · they  *(init: ️ · \xa0 · eroon · \xa0\n · уж)*
- `key R_z`:  :-) · CK ·  Redis ·  bytearray ·  If · -Jul · JD ·  However  *(init: eroon ·  clue ·  Rush ·  :-) ·  Unity)*
- `query S`: peech · Ec ·  Marsh · Law · Imm · Conf ·  Imm ·  conf  *(init: ."\n\n\n\n · '\n\n\n\n · Communic · ".\n\n\n\n · Special)*
- `query S_z`: peech · Law · Ec · -grand · Conf · \t\t\t\t\n ·  conf · Imm  *(init: Communic · Special · isc · Speech · comm)*
- `query R`: etti · aging · y ·  assertFalse · site · slow · ard ·  yourselves  *(init: rd · y · ties · vos · elect)*
- `query R_z`:  assertFalse · etti · Eastern · -n ·  assertTrue ·  eastern · Mo · slug  *(init: Eastern ·  RF · elect ·  SSP · rd)*

**Top keys:**

-  TV works. It's what we're used to⟪."⏎⏎⟫The Mart
-  I don't ovulate till after day 20⟪.⏎⏎⟫Any advice
-  by wearing warmer, comfy clothes and getting outdoors more⟪.⏎⏎⟫Here are
-  shape, and has tons of space inside the desktop⟪.⏎⏎⟫IKEA
-  the peace, safety, and order of the community⟪.⏎⏎⟫The American
-  you scared? Why won’t you leave? ⟪」⏎⏎⟫Her voice
-  casinos, restaurants, supermarkets, theatres and hospital⟪.⏎⏎⟫All of
-  can be sustained effortlessly for hours on end.[1⟪]⟫ Samatha

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  two for young men with unisex names⟦.)⏎⏎⟧  →   young men with unisex names⟪.)⏎⏎⟫This  (0.97, h8)
- , but the other one looks clearly different⟦.⏎⏎⟧  →   the other one looks clearly different⟪.⏎⏎⟫He  (0.98, h8)
-  their lives and as their activity level varies⟦.⏎⏎⟧  →   and as their activity level varies⟪.⏎⏎⟫A  (0.90, h8)
-  and has tons of space inside the desktop⟦.⏎⏎⟧  →   tons of space inside the desktop⟪.⏎⏎⟫IKE  (0.98, h8)
-  fat inverted and flatten the chestbreast⟦.⏎⏎⟧  →   and flatten the chestbreast⟪.⏎⏎⟫You  (0.88, h8)
-  the company jockeys for stability⟦.⏎⏎⟧  →   jockeys for stability⟪.⏎⏎⟫Being  (0.99, h8)

#### L4 kv4 c106 (head h8) — work 0.016, rate 0.535 | cos(k, init)=0.15, cos(q, init)=0.09, cos(k, q)=+0.44

**Lens reads (trained; init in parentheses):**

- `key S`:  Having · Having ·  meanwhile · }". ·  incontro · """. · >". · 了  *(init: Ch ·  Sc ·  f ·  Ch · \tC)*
- `key S_z`:  incontro · conde ·  sider ·  ade · """. · inery ·  DEALINGS · >"+  *(init: Ch ·  B ·  P ·  s ·  C)*
- `key R`:  them ·  what ·  when ·  how ·  where ·  it ·  precisely · .\n\n  *(init: iter · erg · em · est · cem)*
- `key R_z`:  them ·  when ·  it ·  what ·  how ·  where ·  precisely ·  there  *(init: iter · erg · tr ·  dumb · cur)*
- `query S`:  kinda ·  arte ·  rant ·  ir ·  oft · \tlast · .r · respect  *(init:  vinc · xdb ·  hairst ·  superst ·  snork)*
- `query S_z`:  arte · \tpos · 至 · .r · \tlast · respect · 而 · eof  *(init:  vinc · xdb ·  superst · mploy ·  hairst)*
- `query R`:  itself ·  merely · iven · que ·  solely · ridge ·  lif · ister  *(init: .”\n · !” · .” · ,” · .”\n\n\n\n)*
- `query R_z`:  merely ·  solely · -wise ·  itself ·  ther ·  Noble · iven ·  lif  *(init: .”\n · .”\n\n\n\n · 385 · it · !”)*

**Top keys:**

-  Carroll has been at shortstop, a position he⟪ has⟫ no business
-  grow, so too can local hostility toward tourists,⟪ thereby⟫
-  mechanize the lower leadership. As a result of⟪ this⟫ there has
-  and civilian fields. These frameworks of mutual cooperation were⟪ subsequently⟫ codified
-  mix from time to time, especially if I decide⟪ to⟫ call one
- -enzyme PFGE is necessary to improve specificity,⟪ thereby⟫ avoiding fruit
-  audience’s heads to make conversation. This helps you⟪ to⟫ communicate on
-  However his days were over and needed to leave,⟪ so⟫ for him

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  been at shortstop, a position he⟦ has⟧  →   shortstop, a position he⟪ has⟫ no  (0.95, h8)
- , so for him to be bitter which⟦ he⟧  →   for him to be bitter which⟪ he⟫ showed  (0.97, h8)
-  the lower leadership. As a result of⟦ this⟧  →   leadership. As a result of⟪ this⟫ there  (0.97, h8)
-  joint planning and consultative bodies, which⟦ in⟧  →   and consultative bodies, which⟪ in⟫ turn  (0.98, h8)
-  - and II4 is no exception to⟦ this⟧  →   II4 is no exception to⟪ this⟫ rule  (0.94, h8)
-       devoted to it, and we know⟦,⟧  →   to it, and we know⟪,⟫ yes  (0.93, h8)

#### L4 kv4 c28 (head h9) — work 0.015, rate 0.469 | cos(k, init)=0.26, cos(q, init)=0.45, cos(k, q)=+0.34

**Lens reads (trained; init in parentheses):**

- `key S`:  Bark · Dialog ·  Gö ·  Gong · Ster · ibli ·  Cob · .AI  *(init: Rec ·  Pr · Pr · \tC ·  Sc)*
- `key S_z`: ead · -----------\n ·  Bark · ooks ·  Gö · aptcha · ITHUB · .Arg  *(init: Rec ·  Pr ·  Let ·  Sc ·  P)*
- `key R`: ed · , · -like · -Level · -S · stitute · oid · -level  *(init: est · iter · eder · em · tr)*
- `key R_z`: , · ed · -like · -ag · -S · -Level · -T · hib  *(init: eder · tr · ining ·  dumb · col)*
- `query S`:  ubiquitous ·  queer ·  freaking ·  bureaucrats ·  barbar ·  Europe ·  neatly ·  eclectic  *(init:  chaos ·  supposedly ·  freaking ·  vastly ·  eer)*
- `query S_z`:  queer ·  pixmap · -vous ·  barbar ·  hei ·  ubiquitous ·  ghetto ·  SCSI  *(init:  anyways ·  supposedly ·  eer ·  chaos ·  freaking)*
- `query R`:  and · , · -and ·  for · -based ·  to · -h ·  with  *(init:  entirely ·  terms ·  when · ...\n\n · omic)*
- `query R_z`:  and · , · -and ·  for · -h ·  to · -based ·  with  *(init:  entirely ·  what ·  when ·  it ·  terms)*

**Top keys:**

-  usually reflects the fair market value of the business.⏎⏎⟪E⟫arnings-based
-  me all teary eyed and reminiscent, I bur⟪rp⟫, I
-  forces to operate from bases in the two countries.⏎⏎⟪V⟫enezuel
-  them did) with bumping the share value.⏎⏎⟪V⟫ivendi
- ⏎Vajrayāna · Early schools⏎⏎⟪P⟫ali S
-  solar masses at the center of our Milky Way.⏎⏎⟪St⟫ellar black
-  The patient gradually progresses toward dementia and paralysis.⏎⏎P⟪ell⟫agra:
-  of sacred offering at temples adorned with erotic sculptures.⏎⟪R⟫itual

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  defensively from Orlando Hudson, who won a⟦ Gold⟧  →  ⟪What⟫'s  (0.59, h9)
- , and some develop underground stems called st⟦ol⟧  →  ⟪The⟫ Difference  (0.47, h9)
-  with satisfaction.⏎⏎This reminded me of K⟦.⟧  →  .⏎⏎This reminded me of K⟪.⟫ K  (0.85, h8)
-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.83, h9)
-  American disillusionment with Egyptian President Gamal⟦ Abdel⟧  →  ⟪Ele⟫ven  (0.38, h9)
- , the inner surface of the skull contains⟦ rib⟧  →  ⟪Brain⟫ Injury  (0.46, h9)

### L4 kv5

#### L4 kv5 c127 (head h10) — work 0.024, rate 0.449 | cos(k, init)=0.03, cos(q, init)=0.13, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`: "}),\n ·  })\n\n\n · ','=', · )'],\n · ')])\n · />.\n\n · "}\n\n · }")\n\n  *(init:  allowances ·  allowance · 体 ·  dinero · BW)*
- `key S_z`: .parametrize · .\n\n · .\n · . · ','=', · />.\n\n · .dart · "}),\n  *(init:  dinero ·  allowances · excerpt ·  allowance · 体)*
- `key R`:  ourselves ·  pity · esses ·  we ·  benefit · oretical ·  fortunate · ections  *(init:  yourselves ·  yourself · itled ·  originals ·  Film)*
- `key R_z`:  we ·  pity ·  olduğ ·  benefited · ressing ·  Jenny ·  Ri ·  eff  *(init:  Film ·  bona ·  cinematic ·  pinch · Film)*
- `query S`:  lust ·  vastly ·  freaking ·  bleak ·  murky ·  highly ·  drastically ·  hopefully  *(init: MAP ·  Map · Map ·  Adding · \tevent)*
- `query S_z`:  lust ·  blurry ·  intestinal ·  freeing ·  murky ·  staunch ·  freaking ·  abound  *(init:  PURPOSE · Map ·  Map · ） ·  occup)*
- `query R`: fully ·  saying ·  and ·  business ·  it ·  all ·  entirely ·  only  *(init: fully ·  som · `t ·  t ·  differently)*
- `query R_z`:  the ·  it ·  all ·  that ·  entirely ·  only ·  saying ·  business  *(init:  som ·  t · `t ·  differently ·  realism)*

**Top keys:**

-  take to address the problem and to evaluate responses.⟪ The⟫ guide addresses
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  risk from the calamitous effects of climate change.⟪ The⟫ new study
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  what else is happening within your astrological chart.⟪ The⟫ emotional response
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
- , it is unlikely you would die from it.⟪ The⟫ general consensus
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- s during fierce climate conditions, for example⟦,⟧  →   fierce climate conditions, for example⟪,⟫ an  (0.58, h10)
-  year) or even first base.⏎⏎That⟦ being⟧  →   or even first base.⏎⏎That⟪ being⟫ said  (0.56, h10)
-  is not expressing your potential or in case⟦ you⟧  →   expressing your potential or in case⟪ you⟫ are  (0.64, h10)
-  more formal and concrete content. In addition⟦ to⟧  →   and concrete content. In addition⟪ to⟫ previous  (0.38, h10)
-  battle uses a particular US legal rationale,⟦ such⟧  →   a particular US legal rationale,⟪ such⟫ as  (0.58, h10)
-  comment on the security aspect of it,⟦ but⟧  →   the security aspect of it,⟪ but⟫ since  (0.65, h10)

#### L4 kv5 c125 (head h10) — work 0.020, rate 0.523 | cos(k, init)=0.36, cos(q, init)=0.38, cos(k, q)=+0.44

**Lens reads (trained; init in parentheses):**

- `key S`:  kinds ·  presence ·  primarily ·  ostensibly · often ·  slowly ·  anywhere ·  supposedly  *(init:  begun ·  mandated ·  fears ·  ostensibly ·  began)*
- `key S_z`: plain ·  presence ·  waits ·  slowly ·  promptly ·  supposed · \tto ·  waited  *(init:  begun · .setLevel ·  mandated ·  fears ·  listened)*
- `key R`: atrice · ateg · /Sh · zech ·  versus · nock ·  aka ·  vs  *(init: ancybox · /items · ("~/ · igar · lie)*
- `key R_z`: /Sh · atrice ·  aka · _icons · (ErrorMessage · ateg ·  Operand ·  multic  *(init:  liter ·  Comb · =i · Comb · Encoder)*
- `query S`: """\n\n · """\n\n\n · "}\n\n · """\r\n\r\n · ')\r\n · IFO · """\n · "\n\n\n  *(init: itional · õ · MAS · _urls · missible)*
- `query S_z`: IFO · ?\n\n · ?\n · """\n · ')\r\n · """\n\n · ):\r\n · /")\n  *(init: itional · missible · _urls · rangle · õ)*
- `query R`: /OR · rysler · enga · /Base · abinet · رو · cir · /Math  *(init:  veh ·  rout · stype · impse ·  Pace)*
- `query R_z`: rysler · ENSOR · islation · /Base ·  cannabinoids ·  Ş ·  linker · abinet  *(init:  veh · ---\n\n · verbose · impse · .timezone)*

**Top keys:**

- 1269⏎⏎DFS Scalability: namenode⟪ throughput⟫ impacted be
-  Moth, Megan McCarty141.jpg⏎Act⟪ias⟫ luna
- 'm not sure what you mean by 'PHP Email⟪ Migration⟫', as
-  desired format.⏎⏎EID Johnson JR. Escher⟪ich⟫ia coli
-  Mexico was the ideal location for Guillermo’s Furniture⟪ Store⟫ to thrive
-  that’s where the story ended. Systems became data⟪ dumping⟫ grounds,
-  ×⏎⏎In technical analysis, we may use con⟪fluence⟫ of direction
-  5020 Bergen⏎⏎proteome d⟪ynamics⟫ and control

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the supports that structure its base. When⟦ all⟧  →   that structure its base. When⟪ all⟫ the  (0.76, h10)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  , TX -- (SBW⟪IRE⟫)  (0.85, h10)
-  another , without any data loss.⏎⏎share⟦¦⟧  →   without any data loss.⏎⏎share⟪¦⟫im  (0.46, h10)
-  adore you have already been wishing for or⟦ perhaps⟧  →   have already been wishing for or⟪ perhaps⟫ an  (0.85, h10)
- iyaku no Cinderella” by a⟦ long⟧  →   no Cinderella” by a⟪ long⟫ shot  (0.64, h10)
-  The size and number, as well as⟦,⟧  →   and number, as well as⟪,⟫ symptoms  (0.85, h10)

#### L4 kv5 c12 (head h11) — work 0.014, rate 0.407 | cos(k, init)=0.56, cos(q, init)=0.64, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`:  🙂\n\n · :- · ---</ · ！ ·  #\n · ({\r\n · /***************************************************************************\n · ！\n\n  *(init:  Renew ·  Revised ·  Resolution · _INCREF · \tkfree)*
- `key S_z`: ---</ ·  #\n · ({\r\n · :- ·  ![ · います · (\\' ·  comentario  *(init: maxcdn · _INCREF ·  diesem ·  DOI · {%)*
- `key R`: aims · OTA · za · onds · ISS ·  Posting · NES · ORA  *(init: aos · ait · than · anka · onis)*
- `key R_z`: aims · OTA ·  artikel ·  Posting · JUST · _position · .Center · blog  *(init:  Github · aos · ait · Quality · Kill)*
- `query S`:  NEWS · و ·  cemetery ·  ♥ · ="../../ · _PIN ·  esta ·  temporarily  *(init:  links ·  numbering · 90 · 80 · ********)*
- `query S_z`: _PIN · ...</ ·  mensaje · malink · ANDOM · و · _banner · ="../../  *(init: ски · Comments ·  numbering · ******** · -net)*
- `query R`:  posted ·  posts ·  Vote ·  Posting ·  posters ·  posting ·  Posted · -post  *(init:  Vote ·  Votes ·  vote · toc ·  voting)*
- `query R_z`:  posters ·  posted ·  Posting ·  posting ·  posts ·  Poster · Poster ·  Vote  *(init:  Vote ·  Votes · Download ·  voting ·  vote)*

**Top keys:**

- geny.onishchenko@uib.no⏎⟪ ⟫ • Phone
-  updated September 29, 2019, last⟪ accessed⟫ July 
- ⏎⏎⏎  • Nichole (DirrtyH⟪)⏎⟫    
- adoop Common⏎  2. HADOOP⟪-⟫1269
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- enshi⏎⏎« Prev Chapter ¦ Main Page⏎⏎⟪Chapter⟫ 5
-  Layout⏎⏎⏎Austin, TX -- (SBWIRE⟪)⟫ -- 
-  Johnson JR. Escherichia coli Cluster Evaluation⟪.⟫ Emerg

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- -forecasting/⏎⏎Other suggestions?⏎⏎share⟦¦⟧  →   the 2-minute tour ×⟪⏎⏎⟫In  (0.59, h11)
-  simply allow RDC connections locally.⏎⏎share⟦¦⟧  →   question⏎⏎9 Answers 9⟪⏎⏎⟫up  (0.31, h11)
-  Lover ♥ Martin⏎    2019⟦-⟧  →  -10 15:11⟪⏎⏎⟫     (0.35, h11)
- , you'll find more options.⏎⏎share⟦¦⟧  →   question⏎⏎2 Answers 2⟪⏎⏎⟫I  (0.39, h11)
-  you, Indian Idol!⏎⏎⏎megan said⟦...⏎⏎⟧  →   Indian Idol!⏎⏎⏎megan said⟪...⏎⏎⟫i  (0.79, h10)
-  balance me out?⏎no reactions⏎⏎comments⟦ (⟧  →   out?⏎no reactions⏎⏎comments⟪ (⟫7  (0.63, h11)

#### L4 kv5 c112 (head h11) — work 0.014, rate 0.443 | cos(k, init)=0.55, cos(q, init)=0.61, cos(k, q)=+0.58

**Lens reads (trained; init in parentheses):**

- `key S`:  liquids ·  beverage ·  liquid ·  milk ·  sugar ·  yogurt ·  Drinks · Oil  *(init:  fuel ·  expensive ·  alcohol ·  gasoline ·  glucose)*
- `key S_z`:  Wasser ·  agua ·  beverage ·  liquids ·  milk ·  soda · drink · Salt  *(init:  alcohol ·  glucose ·  beverage ·  gasoline ·  fuel)*
- `key R`: liqu ·  drinks ·  sor ·  liqu ·  hydration ·  recipes · hydr · argin  *(init:  consumption ·  consumed ·  ingredient ·  filler ·  calor)*
- `key R_z`:  drinks ·  bottles ·  beverages ·  cooked ·  recipes · liqu ·  hydration ·  skincare  *(init:  ingredient ·  carb ·  consumption ·  filler ·  calor)*
- `query S`:  drink ·  drinking ·  bottles ·  Drinks ·  Foods ·  beverage ·  liquids ·  drank  *(init:  calorie · \tprice ·  Foods · 商品 ·  Sodium)*
- `query S_z`:  Drinks ·  Foods ·  drink ·  agua · Drink ·  beverage · ommen ·  Drink  *(init:  calorie · 商品 · Ingredient ·  商品 · _quantity)*
- `query R`:  culinary ·  food ·  drink ·  beverage ·  chemistry ·  chemical · Drink · Ingredient  *(init: Consum · Ingredient ·  Consum ·  meals ·  Epic)*
- `query R_z`:  culinary ·  food · Drink ·  beverage ·  drink ·  chemical ·  chemistry ·  Ingredient  *(init:  Epic · Ingredient ·  calor ·  meals · Consum)*

**Top keys:**

-  caffeinated of course.⏎⏎nothing like a thick creamy⟪ soup⟫ to celebrate
-  to gain 20%?⏎⏎⏎⏎⏎⏎⏎One litre of⟪ water⟫ was mixed
- , the Caesar salad, hollandaise, mayonna⟪ise⟫, m
-  blast. After the gym time, we had ice⟪ cream⟫ cone cupcakes
-  opportunity to increase spend for those kids by making lemon⟪ade⟫ and specialty
-  environmental restoration, sustainable agriculture, reliable infrastructure, consistent⟪ food⟫ sources,
- . Raises fish on pelleted feed made with unsustainable⟪ ingredients⟫, such
-  between major players such as Speedway, Hess, Sun⟪oco⟫ and Sus

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  spend for those kids by making lemonade⟦ and⟧  →   for those kids by making lemon⟪ade⟫ and  (0.72, h11)
- 255, the cost of 17 k⟦gs⟧  →   15 kgs. of⟪ sugar⟫ is  (0.95, h11)
-  some people develop side-effects such as stomach⟦ problems⟧  →   people develop side-effects such as⟪ stomach⟫ problems  (0.72, h11)
- dissolvedinwater and the solution⟦ tit⟧  →  olvedinwater and the solution⟪ tit⟫rated  (0.65, h11)
-  months, I can call a steaming⟦ bowl⟧  →  .⏎⏎nothing like a thick creamy⟪ soup⟫ to  (0.33, h11)
- 4. Raises fish on pelleted feed⟦ made⟧  →  . Raises fish on pelleted⟪ feed⟫ made  (0.45, h11)

### L4 kv6

#### L4 kv6 c90 (head h13) — work 0.043, rate 0.406 | cos(k, init)=0.13, cos(q, init)=0.52, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe ·  the · InThe ·  The ·  THE · \tThe · /the · _the  *(init: ']],\n · …the · ensch ·  the · ())))\n)*
- `key S_z`: \tthe ·  a ·  the ·  an ·   · InThe · _about · \tan  *(init:  the · the · -the ·  THE · …the)*
- `key R`:  slightest ·  future · eto ·  way ·  continu ·  ears · issance ·  latest  *(init: érieur · ис · edly · еб · es)*
- `key R_z`:  ears ·  "=" · ))) ·  "__ ·  financially · egrated · 리 ·  fullest  *(init: érieur · lod · ypical · еб ·  evening)*
- `query S`:  hum ·  hopefully ·  mentality ·  deflect ·  innocent ·  bureaucrats ·  helping ·  supposedly  *(init:  cutting · 30 ·  Cob ·  pig ·  pot)*
- `query S_z`:  hinter ·  deflect ·  hum ·  reput ·  urb ·  mentality · hopefully ·  accountable  *(init:  Bec ·  overtime ·  second · ippo ·  cutting)*
- `query R`: </ · \n · -rich · \n\n · ti · vest ·  killer ·  #  *(init: \n · -neck · -office · ال · aff)*
- `query R_z`: </ · ----- · -rich · \n · ...... ·  rich · ..... ·  media  *(init: -neck · -office · _sorted ·  emp ·  chiefs)*

**Top keys:**

-  and open data, which brought value and purpose to⟪ the⟫ data—
-  evaluate responses. The guide addresses tourist crimes committed in⟪ the⟫ United States
-  would be easy to promise a solution to that in⟪ the⟫ context of
-  power and water infrastructure projects I propose smaller projects on⟪ the⟫ village and
-  to ensure an increase in value or economic efficiency for⟪ the⟫ company.
-  Hitler, to explore the role modern communication plays in⟪ the⟫ spread of
-  was ringing right inside my head. Being greeted in⟪ the⟫ morning by
-  Entrepreneurs. Trevoy's inspiration comes from⟪ the⟫ importance of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  care, but no warranty, express or⟦ implied⟧  →  ⟪Learn⟫ About  (0.74, h13)
- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.89, h13)
- 1000⏎up to 92%⏎⟦Minimum⟧  →  ⟪Gain⟫ up  (0.65, h13)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  ⟪Crow⟫dfunding  (0.77, h13)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.85, h13)
- . The new study, while rough around⟦ the⟧  →  ⟪New⟫ Research  (0.35, h12)

#### L4 kv6 c82 (head h12) — work 0.022, rate 0.451 | cos(k, init)=0.70, cos(q, init)=0.76, cos(k, q)=+0.74

**Lens reads (trained; init in parentheses):**

- `key S`: .\r\n\r\n ·  ).\n\n · .\\ · \t\t\n\t\n · 。\n\n · Lots · ).\\ · \t\n\t\n  *(init: .< ·  Williams · ."). · .\r\n\r\n · .If)*
- `key S_z`: .\r\n\r\n · .\r\n · .\\ · 。</ · !. · .< · .</ · 。\n\n  *(init: .< · .</ · .\\ ·  [. · ).</)*
- `key R`: reat ·  Away · icity · erte · >Your · -Ta · ^. ·  Enough  *(init: ity · icity · istan · ament ·  However)*
- `key R_z`:  Even ·  Here ·  Talk · ^. · reat ·  Because · >The · .subplots  *(init:  However ·  Even ·  The · However · icity)*
- `query S`:  grabs ·  hopefully ·  fortunate ·  perhaps ·  unfortunate ·  chunk ·  clan ·  condo  *(init: .). · ."). · +. · #. ·  [.)*
- `query S_z`: 。</ · \\. · .\\ ·  beaucoup · (. · .groups ·  condo · .).  *(init:  [. · /*. · +. ·  ~/. ·  [].)*
- `query R`: reat · au · ayo ·  even · although ·  Even · lot · yet  *(init: icity ·  event · oola · ity · reat)*
- `query R_z`: reat · although ·  Even ·  even · ^. ·  although · ち · lot  *(init: (close ·  event · icity ·  Even ·  However)*

**Top keys:**

-  value for tax or succession planning or an estate freeze⟪.⏎⏎⟫Determining
-  beliefs and values the greater disruptive the Uranus transit⟪.⏎⏎⟫Some common
- water to reduce the impact they have on the environment⟪.⏎⏎⟫Before I
- . My experience tells me that this is a mistake⟪.⏎⟫My prescription
-  hell, or wet and cool fungi growing intermission⟪.⏎⏎⟫Once a
-  I thought the following claim sounds bit out of character⟪.⏎⏎⟫The Gandhi
-  rant that was surreptitiously recorded on tape⟪.⏎⏎⟫The only
-  I want to talk about some trends we're seeing⟪.⏎⏎⟫On Risk

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  does not necessarily assure you the correct prediction⟦.⏎⏎⟧  →   necessarily assure you the correct prediction⟪.⏎⏎⟫Understanding  (0.26, h12)
-  leaves next year) or even first base⟦.⏎⏎⟧  →  , whose range continues to decline⟪.⏎⏎⟫R  (0.23, h12)
-  wood screw could go into and stay put⟦.⏎⏎⟧  →   could go into and stay put⟪.⏎⏎⟫So  (0.23, h12)
-  first before trying an anti-inflammatory painkiller⟦.⏎⟧  →   coffee - a caffeine withdrawal headache⟪.⏎⟫You  (0.30, h12)
-  stones and relief of the obstructed duct⟦.⏎⏎⟧  →   will vary from individual to individual⟪.⏎⏎⟫The  (0.32, h12)
-  appliances are designed to run on AC too⟦.⏎⏎⟧  →   designed to run on AC too⟪.⏎⏎⟫I  (0.27, h12)

#### L4 kv6 c95 (head h12) — work 0.019, rate 0.592 | cos(k, init)=0.12, cos(q, init)=0.16, cos(k, q)=+0.60

**Lens reads (trained; init in parentheses):**

- `key S`: 15 ·  few · 23 ·  Lot ·  Usually · tributes · -vous · ّ  *(init: Fact ·  fact ·  Fact · fact ·  facts)*
- `key S_z`: ged · -vous · cono ·  to · ths · ns · <tr · .printf  *(init: fact · Fact · Indeed ·  Fact ·  fact)*
- `key R`: ritt · ippo · lä · pod · \tO ·  cri ·  [… ·  Boundary  *(init: ris · oster · acular ·  contrario · than)*
- `key R_z`: pod · \tO ·  cri · _cre · _creation · ritt · %@ ·  erosion  *(init: acular · poses · ris · oster · DIC)*
- `query S`:  kinda ·  basically ·  largely ·  mainly ·  notion ·  kinds ·  stuff ·  yeah  *(init:  Fact · Fact ·  problem ·  Consequently · fact)*
- `query S_z`:  moreover ·  btw ·  kinda ·  basically ·  huh ·  constitutes ·  notion ·  cornerstone  *(init:  Fact · fact · Fact · Indeed ·  FACT)*
- `query R`: ;</ · mast · try ·  fibre · itat · \x80\x99 ·  Analog ·  neighbourhood  *(init: olver · omi · olve ·  Osw · OI)*
- `query R_z`:  Analog · ]( · ;</ ·  fibre ·  Ottawa · try ·  Thin ·  Aster  *(init: olver · olve · omi · OI · FileSize)*

**Top keys:**

-  the Sanskrit is Shamatha. In the case⟪ of⟫ the Tibetan
-  as medical or dietary advice nor to take the place⟪ of⟫ advice from
-  together at Fraser's Ridge. Jamie gets called into⟪ the⟫ army by
-  result of this there has arisen the new type of⟪ the⟫ uncritical
- , local businesses, and host governments and communities.⟪1⟫ It is
-  few large-scale infrastructure improvements that should be undertaken such⟪ as⟫ a building
-  is often the dominant structure and controls verbal functions such⟪ as⟫ speaking,
-  to read?⏎I'll never read the Lord of⟪ the⟫ Rings books

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- s during fierce climate conditions, for example⟦,⟧  →   fierce climate conditions, for example⟪,⟫ an  (0.68, h12)
-  happy? Choose a Jupiter transit. Carry⟦ out⟧  →   Choose a Jupiter transit. Carry⟪ out⟫ the  (0.62, h12)
-  a height of 35-5/⟦8⟧  →   of 35-5/⟪8⟫”  (0.66, h12)
- krit is Shamatha. In the case⟦ of⟧  →   Shamatha. In the case⟪ of⟫ the  (0.72, h12)
-  foreign policy, if there is one at⟦ all⟧  →  , if there is one at⟪ all⟫,  (0.67, h12)
-  labor times would decrease to 20 %⟦ of⟧  →   would decrease to 20 %⟪ of⟫ current  (0.70, h12)

#### L4 kv6 c9 (head h13) — work 0.018, rate 0.454 | cos(k, init)=0.50, cos(q, init)=0.54, cos(k, q)=+0.34

**Lens reads (trained; init in parentheses):**

- `key S`:  illustrated ·  Via ·  cuz ·  namely · .-- ·  Much ·  ; ·  mainly  *(init: .... ·  lol ·  figured ·  Too ·  ....)*
- `key S_z`: .-- ·  ; · ”; · ’) · .— ·  Via · ”) ·  –  *(init: .... ·  .... ·  …. · because ·  because)*
- `key R`: tright · ça · phan · ledged · ctors · cter · lett ·  Pawn  *(init: ry · naire ·  imposs ·  Belly · eca)*
- `key R_z`:  it ·  Pawn ·  evidence ·  punto · ARNING · ledged · .hex ·  Names  *(init:  it ·  Belly · what · quiz ·  belly)*
- `query S`:  thinking ·  perhaps ·  looking · -th · -only · implicit ·  think ·  ultimately  *(init: –and · 205 · —but · ),\r\n · …and)*
- `query S_z`: "\', ·  but ·  pero · ）， · }', ·  which ·  and · ),  *(init: – ·  — · –and · … · .array)*
- `query R`:  they ·  it ·  thus ·  also ·  there ·  theirs ·  why ·  then  *(init: oso · STA · ible · gie · uja)*
- `query R_z`:  it ·  they ·  there ·  thus ·  arguably ·  also ·  gives ·  hence  *(init: STA · oso · TX · Checkout · /");\n)*

**Top keys:**

-  The truth is, it was a long time coming⟪ --⟫ his racism
-  been appointed one of the hotties of the show⟪ -⟫ the producers
-  whose political and legal systems are anchored in liberal traditions⟪;⟫ both began
-  I think it would be less secure of all options⟪ --⟫ I could
-  long-established relationship exists between increases in crime and tourism⟪;⟫ major economic
- . Unfortunately, Guillermo’s exclusively did not last⟪;⟫ a competitor
- Aufstand". These two guys have exceptional individual success⟪ which⟫ leads to
-  For many years, we were collecting and creating data⟪—and⟫ that’s

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  may God strike me down if I lie⟦ -⟧  →   strike me down if I lie⟪ -⟫ but  (0.28, h12)
-  no telling what these two will do next⟦ but⟧  →   what these two will do next⟪ but⟫ you  (0.46, h12)
-  Stadium Authority actually is a government entity,⟦ but⟧  →   actually is a government entity,⟪ but⟫ the  (0.27, h13)
-  All lilies are perennials,⟦ but⟧  →   recurved or funnel-shaped,⟪ but⟫ all  (0.22, h13)
-  are wearing the same combatant suits,⟦ but⟧  →   the same combatant suits,⟪ but⟫ the  (0.30, h13)
-  all options -- I could be wrong,⟦ but⟧  →   the security aspect of it,⟪ but⟫ since  (0.23, h13)

### L4 kv7

#### L4 kv7 c80 (head h15) — work 0.022, rate 0.470 | cos(k, init)=0.33, cos(q, init)=0.19, cos(k, q)=+0.63

**Lens reads (trained; init in parentheses):**

- `key S`:  largely ·  understandably ·  primarily ·  mainly ·  specifically ·  admittedly ·  seemingly ·  predominantly  *(init: iento · yb · (tf ·  isa · (py)*
- `key S_z`:  tutti · uD ·  toda ·  primarily ·  largely ·  lugar ·  understandably ·  admittedly  *(init: iento ·  mex ·  isa · yb ·  tanto)*
- `key R`: ensa · soever · iego · alth · cac · nement · mall · subject  *(init: adero · ayo · dale · iete · اد)*
- `key R_z`: ensa · \\E · Western · Won · iego · PUTE · _pat · _WINDOW  *(init: Sort · }), ·  }), ·  "), · sort)*
- `query S`: """\r\n · 946 · """\n · ='# · xfa · 738 · 642 · 987  *(init: ('+ ·  puedo · (has · "a ·  glVertex)*
- `query S_z`: ='# · """\n · """\r\n · 946 · xfa · =cv · _UNIX · 738  *(init:  glVertex ·  puedo · (has · ('+ · .projects)*
- `query R`: ensa · nor ·  Nagar · acie · iego · svp · anine · .symmetric  *(init:  Sob · Lets · éro · isto · Sense)*
- `query R_z`:  Nagar · .mongo · .spacing · ensa · .symmetric · .UserName · svp ·  dbs  *(init:  Sob · Lets · ."), · Sense · -esque)*

**Top keys:**

- ivary Stones⏎⏎Salivary stones are present⟪ in⟫ about 
-  can escape. The theory of general relativity predicts⟪ that⟫ a sufficiently
-  14 May 1948, American President Truman⟪ extended⟫ recognition to
- ’ve Heard⏎⏎You hear someone prying⟪ at⟫ your front
-  announce the launch of their Indiegogo project⟪ for⟫ "Mart
- 3 timeframes to roughly gauge bias of market now⟪.⟫ Similarly,
-  to ever learn about it, it would be chaos⟪.⏎⟫      However
-  remotely to another Server running Windows Server 2003⟪ on⟫ my network

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  should slide off like water off a duck⟦'s⟧  →   should slide off like water off⟪ a⟫ duck  (0.65, h14)
- , “it expects what never was and⟦ never⟧  →   Thomas Jefferson:⏎⏎“If a nation⟪ expects⟫ to  (0.20, h14)
-  materials to sort it out. In the⟦ event⟧  →   sort it out. In the⟪ event⟫ that  (0.48, h14)
- l of three sepals and a wh⟦or⟧  →  id flowers contain a whor⟪l⟫ of  (0.55, h15)
- Status : Available For Download⏎Last checked⟦ :⟧  →   Available For Download⏎Last checked⟪ :⟫   (0.68, h14)
-  how much did he spend on machines and⟦ material⟧  →   did he spend on machines and⟪ material⟫ (  (0.71, h15)

#### L4 kv7 c70 (head h14) — work 0.021, rate 0.415 | cos(k, init)=0.50, cos(q, init)=0.59, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`: }\r\n\r\n · )"\n\n · 」\n\n · ”.\n\n · !"\n\n · .''\n\n · ??\n\n · …”\n\n  *(init:  */\n\n · */\n\n · ."""\n\n · .’”\n\n · …”\n\n)*
- `key S_z`: ”.\n\n · 」\n\n · !"\n\n · …”\n\n · )"\n\n ·  */\n\n · !”\n\n · ..."\n\n  *(init:  */\n\n · /',\n · 」\n\n · …"\n\n · ..."\n\n)*
- `key R`:  hereby · *: · $: · aac · apro · :\n\n · incess · ETCH  *(init: ():\n\n ·  :\n\n · ":\n\n · :\n\n · ：\n\n)*
- `key R_z`:  hereby · avery · $: · :not · .cr · incess · 224 · *:  *(init: ():\n\n ·  :\n\n · ----------\n\n · ":\n\n · ():\n)*
- `query S`:  🙂\n\n ·  😉\n\n · \t\r\n\t\r\n · \t\n\t\n · \r\n\r\n\r\n · \t\t\n\t\t\n · @\n\n · \n\t\t\n  *(init: */\n\n · */\n · })\n\n\n · }\r\n\r\n · }\n\n\n\n)*
- `query S_z`: 。\n\n ·  🙂\n\n · 。\n · \ufeff\n · “. · .*;\n\n ·  """. ·  //\n\n  *(init: """. · */\n\n · */\n · ///\n\n · ======)*
- `query R`: \xa0 ·  However ·  however ·  Your ·  This · \xa0\xa0 · ue · ueil  *(init: ueil ·  Though · oose ·  Kn ·  Stud)*
- `query R_z`:  However ·  This ·  Sy ·  It ·  Quote ·  however · ________________________________ ·  That  *(init:  Although ·  Kn ·  Though ·  Stud · ueil)*

**Top keys:**

-  all our appliances are designed to run on AC too⟪.⏎⏎⟫I realized
- 6_afe945920c_b (1)⏎⏎⟪I⟫ will find
-  starting with ...⏎⏎Does This Mean Free Speech is Dead⟪?⏎⏎⟫Yes,
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
- -tech manufacturing approach could sell similar products at lower prices⟪.⏎⏎⟫In addition
- . Peak⏎⏎The Problem of Crimes Against Tourists⟪⏎⏎⟫This guide
-  the similar title.smoke⏎⏎Predator of Flame⟪⏎⏎⟫Laura a
- iyaku no Cinderella” by a long shot⟪.⏎⏎⟫2.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 47,183 to $218,202⟦.⟧  →   able to save his furniture business⟪.⏎⏎⟫Gu  (0.22, h14)
-  to police because we want safety and justice⟦.⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.55, h14)
-  (especially the end of the choruses⟦).⟧  →  ella” by a long shot⟪.⏎⏎⟫2  (0.31, h14)
-  well and not create false expectations through it⟦.⟧  →   strong and receptive to your content⟪.⏎⏎⟫As  (0.22, h14)
-  practical arrangements in both military and civilian fields⟦.⟧  →  -Israel Peace Treaty (1979⟪).⏎⏎⟫     (0.13, h14)
-  person from Napanee has, huh⟦?)⏎⏎⟧  →   06, 2008⟪⏎⏎⟫Kid  (0.28, h14)

#### L4 kv7 c12 (head h15) — work 0.019, rate 0.484 | cos(k, init)=0.44, cos(q, init)=0.59, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`: >'). · >"). · ."). · ）。 ·  ""). ·  velocities · )"). · >).  *(init:  tc · comments · )<< · .Standard · Addr)*
- `key S_z`: >'). · >"). · ）。 · ']]. · ). · '). · "). · )').  *(init: comments ·  ...) ·  :-) · .simple · ...</)*
- `key R`: .\n\n · .\n\n\n · 。\n\n · pga · ,.\n\n ·  Overall · /.\n\n · reas  *(init:  she · she · .\n\n ·  Guys · ouver)*
- `key R_z`: 。\n\n · .\n\n · ,.\n\n · .\n\n\n · /.\n\n · .\r\n\r\n · Output ·  Overall  *(init: .\n\n ·  Person · _people ·  Looking ·  looks)*
- `query S`: %. · %). · __. ·  {}. · ”). · >). · .). · ().  *(init:  {}: · (). ·  :) · '] · :.)*
- `query S_z`: %. · __. · %). · . · 。 · ). · ." · ’.  *(init: '] ·  {}: · !: ·  :-) · ().)*
- `query R`: \xa0 · \xa0\n ·  therefore ·  [...]\n\n ·  however · :\n\n ·  ..\n\n ·  `"  *(init: \n · ,...\n · ...\n · \xa0\n ·  =\n)*
- `query R_z`:  However ·  Therefore ·  ..\n\n ·  therefore · ..\n\n ·  `" · ,.\n\n ·  [...]\n\n  *(init: \n ·  --\n · -\n · ,...\n ·  =\n)*

**Top keys:**

-  all concerning the "justice vs. charity" argument⟪.⏎⏎⟫2)
-  40 server handler threads. serverThreads1.html⟪ is⟫ with 
-  are both necessary to release Healthy Eggs during ovulation⟪.⏎⟫    F
- 12018, as the scientists wrote in the study⟪.⏎⏎⟫Equipped
-  to disagree,' settling their differences as friends and allies⟪.⏎⏎⟫    At
-  to discuss their response to this threat to their security⟪.⏎⏎⟫Military changes
-  you select IMAP as protocol and NOT POP]⏎⟪ ⟫ 2
-  that no one can change unless specific conditions are met⟪.⏎⏎⟫Blah

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  contents of the data structure that it protects⟦.⟧  →   the data structure that it protects⟪.⟫ The  (0.55, h15)
-  He's doing in the here and now⟦."⟧  →  justice vs. charity" argument⟪.⏎⏎⟫2  (0.22, h15)
-  search Youtube for veteran info," said Carey⟦.⟧  →  's what we're used to⟪."⏎⏎⟫The  (0.39, h15)
- , a position he has no business playing⟦.⟧  →  , whose range continues to decline⟪.⏎⏎⟫R  (0.41, h15)
-  link it does not sound applicable at all⟦.⟧  →  cock Jan 15 '13⟪ at⟫   (0.23, h15)
-  the University of Bern, in a statement⟦.⟧  →   about climate change or adapt,⟪ said⟫ Ana  (0.52, h15)

#### L4 kv7 c90 (head h15) — work 0.017, rate 0.532 | cos(k, init)=0.19, cos(q, init)=0.25, cos(k, q)=+0.58

**Lens reads (trained; init in parentheses):**

- `key S`:  })\n\n\n · ','=', ·  ^= · "}\n\n · Ans · _REDIRECT · -----------\n · ANTE  *(init: }\n\n\n\n ·  })\n\n\n · })\n\n\n · }\r\n\r\n · }\n\n\n)*
- `key S_z`:  ^= · ANTE · _REDIRECT · -----------\n · ерж · _BLOCKS · _THREADS · .UPDATE  *(init: !\n\n\n\n · \r\n\r\n\r\n ·  :\n\n\n\n · ()\n\n\n\n · }\r\n\r\n)*
- `key R`:  when ·  here ·  we ·  it ·  that ·  somewhere · ressing · ,  *(init: **\n\n ·  yourselves · :** · ** ·  \xa0 \xa0 \xa0 \xa0)*
- `key R_z`:  when ·  it ·  we ·  here · ressing ·  somewhere ·  that ·  to  *(init: **\n\n · :** · ** · ]\n\n · **\n)*
- `query S`:  things ·  biggest ·  Getting ·  getting ·  helping ·  harming ·  doing ·  nice  *(init: .\n\n\n\n ·  :\n\n\n\n ·  ;)\n\n · \r\n\r\n\r\n ·  🙂\n\n)*
- `query S_z`: Doing · asking ·  it ·  hacer ·  PEOPLE ·  Getting ·  schon ·  Doing  *(init: .\n\n\n\n ·  :\n\n\n\n · \r\n\t\r\n ·     \n    \n · \n\t\n)*
- `query R`:  here ·  when ·  somewhere ·  actually ·  When ·  anything ·  anywhere · h  *(init: :** · **: · ** · *: · :)*
- `query R_z`:  When ·  when ·  somewhere ·  of · h · -facing ·  fair · When  *(init: :** · **: · ** · : · ]:)*

**Top keys:**

-  could mean a position change to left field (when⟪ Ramirez⟫ leaves next
-  level — men who could think and act independently.⟪ The⟫ totalitarian system
-  closeFile() still needs to acquire the global FS⟪Names⟫ystem lock
-  few times for each hole.⏎⏎After the six holes⟪ were⟫ drilled,
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  … everyone had their own zoning and ordinances. In⟪ St⟫. Louis
-  you want them to be gone for good... Do⟪ you⟫ want
-  classes like “Media and Communications” or “Environmental⟪ Studies⟫.”⏎⏎Colon

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to call one a mid morning, or⟦ mid⟧  →   decide to call one a mid⟪ morning⟫,  (0.89, h15)
-  them to be gone for good... Do⟦ you⟧  →   concerns me? Do you really⟪ want⟫ everyone  (0.22, h15)
-  thanked them (well, most of⟦ them⟧  →  them (well, most of⟪ them⟫ did  (0.37, h15)
-  like “Media and Communications” or “⟦Environmental⟧  →   enriched classes like “Media and⟪ Communications⟫”  (0.47, h15)
-  just have been the case. And may⟦ God⟧  →   been the case. And may⟪ God⟫ strike  (0.83, h15)
-  a few times for each hole.⏎⏎After⟦ the⟧  →  .⏎⏎Black hole⏎⏎When it⟪ became⟫ time  (0.15, h15)

### L9 kv0

#### L9 kv0 c36 (head h0) — work 0.105, rate 0.415 | cos(k, init)=0.40, cos(q, init)=0.87, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · "}\n\n ·  ----------------------------------------------------------------------\n · ANTE · '))\n\n\n ·  -*-\n · '))\n\n · ierrez  *(init: ==========\n · """\r\n\r\n ·  -*-\n · IFO · ()]\n\n)*
- `key S_z`: ierrez · ENE · 033 · tbody · ('=' · ître · ucch ·  -*-\n  *(init: ます · tbody · ==========\n · MQ · ー)*
- `key R`: ses ·  damn · od · iali · chrift ·  damned · conc · #:  *(init:  sides · ugin · ATER ·  slightest ·  Adj)*
- `key R_z`:  damn · conc · endance · cnt · chrift · _dependency ·  OPTION ·  OPTIONAL  *(init:  Adj · ini ·  Maj · Apache ·  BOX)*
- `query S`:  abound ·  largely ·  freaking ·  vastly ·  hopefully ·  arguably ·  somehow ·  understandably  *(init:  abound ·  hopefully ·  squarely ·  vastly ·  largely)*
- `query S_z`:  footh ·  flurry ·  frivol ·  swirling ·  sheer ·  shimmer ·  eclectic ·  eer  *(init:  indiscrim ·  frivol ·  unmist ·  voyeur ·  clums)*
- `query R`:  only ·  a ·  either ·  over ·  the · fully ·  just ·  ***  *(init:  a ·  *** ·  when ·  either · оя)*
- `query R_z`:  only ·  *** ·  a ·  the ·  just ·  either ·  over ·  fully  *(init:  *** ·  a ·  at ·  when ·  using)*

**Top keys:**

-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  continue everyday".⏎⏎These two individuals have come together for⟪ the⟫ sole purpose
-  also tends to involve the countries most at risk from⟪ the⟫ calamitous
- ? Look for a prolonged Saturn transit. Despite having⟪ the⟫ interpretation from
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are
-  because you have hundreds of email accounts and going with⟪ the⟫ above mentioned
-  consistency across different data structures.⏎⏎      If we implement⟪ the⟫ above proposal

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.96, h0)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  ⟪Crow⟫dfunding  (0.96, h0)
-  Emerg Infect Dis. 2007⟦;⟧  →  ⟪⏎⏎⟫Volume  (0.83, h1)
- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.90, h0)
- ⏎Add New Page⏎⏎Ad blocker interference⟦ detected⟧  →  ⟪Arm⟫chair  (0.90, h0)
-  quote from Thomas Jefferson:⏎⏎“If a nation⟦ expects⟧  →  ⟪Tag⟫ Archives  (0.71, h0)

#### L9 kv0 c15 (head h0) — work 0.016, rate 0.423 | cos(k, init)=0.36, cos(q, init)=0.49, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  Coch · Cho · ş · Kim ·  Zah ·  Bey ·  Rey ·  Nile  *(init:  Nath · .’”\n\n · }")\n ·  Handler · .");\n\n)*
- `key S_z`: ş ·  Rey · Cho · Ny ·  Ney · Ja · oka ·  Coch  *(init:  Nath ·  Pedro ·  Handler ·  Handlers ·  Ethan)*
- `key R`:  ..., ·  ® · ’s · ®, · ´s · ‘s · ritel ·  intric  *(init: —we · _Z · hoe ·  our · avar)*
- `key R_z`:  ® ·  ..., ·  goed · ®, · ´s · ritel · .EVT ·  intric  *(init: _Z ·  Ji · —we · _bp · ูล)*
- `query S`:  today ·  mainly ·  freaking ·  officially ·  vibrant ·  easily ·  Mostly ·  mostly  *(init:  Sherlock ·  mountain · Mountain ·  shrink ·  bunny)*
- `query S_z`: today ·  herd ·  vibrant ·  OF · reserve · _of ·  ling ·  seulement  *(init: ircon ·  Sherlock · ameleon · rink · Mountain)*
- `query R`: ett ·  Z ·  E ·  Aqu ·  H · aret · util · uito  *(init: osten ·  Z ·  ipsum · -editor · ycz)*
- `query R_z`:  Aqu ·  Johnson ·  fibonacci ·  François ·  Z · ett ·  E · aret  *(init:  Cathy · osten ·  Z ·  Abdullah ·  ipsum)*

**Top keys:**

-  on the species. For example, Phalaen⟪opsis⟫, or
-  -- 12/26/2012 -- Mart⟪ell⟫ Brothers Studios
-  between major players such as Speedway, Hess, Sun⟪oco⟫ and Sus
- ambault has said about her second feature, Gabri⟪elle⟫ changed the
-  August 18, 2013, with Disney⟪ Infinity⟫ and the
-  this adjustable A-Frame leg set, called GAL⟪ANT⟫.⏎⏎The
- , Hussain brought on the first contestant - Kul⟪deep⟫ Singh,
-  Hall on wheels...⏎⏎It's almost as if Taylor⟪ Hall⟫ is to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  at the center of the flower, while⟦ C⟧  →   For example, Phalaen⟪opsis⟫,  (0.64, h1)
-  on the DL, 36-year old⟦ Jame⟧  →   to decline.⏎⏎Rafael⟪ Fur⟫cal  (0.15, h1)
-  and passion as to push their brand "⟦Tr⟧  →   heights beyond imagination. Tru⟪ Def⟫ and  (0.49, h0)
-  on Gandhi by the young poet, Ms⟦ Me⟧  →   by the young poet, Ms⟪ Me⟫ena  (0.17, h1)
-  features and applications among them, being Bitcoin⟦ and⟧  →   and applications among them, being⟪ Bitcoin⟫ and  (0.76, h1)
-  adjustable A-Frame leg set, called⟦ GAL⟧  →  -Frame leg set, called⟪ GAL⟫ANT  (0.36, h1)

#### L9 kv0 c72 (head h0) — work 0.016, rate 0.537 | cos(k, init)=0.56, cos(q, init)=0.20, cos(k, q)=+0.50

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · ']))\n\n · ');\n\n · '])\n\n · !!!!\n\n · """\n\n\n · ])\r\n\r\n ·  ))\n\n  *(init: })\n\n\n · ')}\n · )]\n\n · ()))\n\n ·  })\n\n\n)*
- `key S_z`: .SK · .MSG · 用户名 · """\n · .drawRect · ++){\n · umno · <iostream  *(init: .My · ummy · UMMY · !!!!\n\n · alleries)*
- `key R`: erten · aches · [Z ·  comment · rier ·  [, ·  aside · är  *(init:  my ·  about ·  About ·  comment ·  actu)*
- `key R_z`: aches ·  comment · erten ·  Thor · [Z · #elif ·  ve ·  placing  *(init:  д ·  about · Seat ·  my ·  About)*
- `query S`:  freaking ·  infant ·  windshield ·  tubing ·  smelling ·  flashed ·  smiling ·  instantly  *(init:  tv ·  girls · Girls · Hp ·  Tv)*
- `query S_z`:  windshield ·  copyrights ·  flashed ·  planes ·  pornstar · \tfont · \tparser ·  stained  *(init: Hp · Girls ·  tv · _DISK · .Drawing)*
- `query R`:  inf ·  followed · osta ·  registering · eln ·  registers ·  registration ·  familiar  *(init: ifo · otto ·  convo · alta ·  impe)*
- `query R_z`:  inf ·  registering ·  followed · eln ·  penalties · osta ·  viol ·  committing  *(init:  convo · :s ·  impe · ifo ·  Einsatz)*

**Top keys:**

-  it may take a while to synch all emails⟪.⏎⟫  
-  your model and data used to run back tests over⟪.⟫ Those are
-  from fleshy roots that clasp onto trees⟪.⟫ These types
- An injury that disrupts blood flow to the brain⟪.⟫ An an
- The cost of 16 packets of salt, each⟪ weighing⟫ 900
-  Needs Example Energy Needs⏎You are very active Higher⟪ You⟫ are inactive
-  it has been there since the advent of Man and⟪ India⟫ is no
-  UP WITH ALL THE CONTESTANTS DRESSED LIKE⟪ i⟫ donno

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the transits point to sadness? Look⟦ for⟧  →   from the transits point to⟪ sadness⟫?  (0.47, h1)
-  What type of data are you trying to⟦ analyze⟧  →   dynamics are you trying to capture⟪?⟫ If  (0.35, h1)
- 225 kg. of rice at Rs.⟦ ⟧  →   of price at Rs. ⟪25⟫ per  (0.20, h1)
-  VPN tunnel into the USA location's subnet⟦ &⟧  →   server's internal IP address,⟪ which⟫ isn  (0.19, h1)
- , create a new account for the target⟦ server⟧  →  , and name it Source.⟪ [⟫make  (0.26, h1)
- . Lilies grow from fleshy⟦ bulbs⟧  →   are classified as epiphytes⟪ and⟫ their  (0.11, h1)

#### L9 kv0 c108 (head h1) — work 0.015, rate 0.478 | cos(k, init)=0.52, cos(q, init)=0.23, cos(k, q)=+0.49

**Lens reads (trained; init in parentheses):**

- `key S`:  insight ·  Editorial ·  insights · \n\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n ·  Insight ·  web ·  Insights  *(init: """\r\n\r\n · ("% · ANTE ·  -*-\n · ('%)*
- `key S_z`: 読 · _tool · unsch ·  Woj · discussion · ód ·  Editorial · \x0c  *(init: =[' · =[" · ('/ · ][- · ^{)*
- `key R`: \n\n · undry · ¦\n\n ·  -\n\n ·  CW · ettel ·  patiently ·  sparing  *(init: zen · ocking · odash ·  sai · unnel)*
- `key R_z`:  CW · )\n\n\n\n\n\n ·  methodologies · )\n\n\n\n\n · uely ·  sparing · )\n\n\n\n · '])\n\n  *(init: zen ·  CSS · .clientX · ocking · retval)*
- `query S`: ###\n\n · '))\n\n\n · """\r\n\r\n · ))\r\n\r\n · })\n\n\n · ']))\n\n · ())\n\n\n · ?>\n\n  *(init: ("% · """\n · ('% ·  `% · ,'%)*
- `query S_z`: ###\n\n ·  :\n\n\n\n · ### · ------- · !\n\n\n · 読 · !)\n\n · ##  *(init: =https · [str · <html · gether ·  TTC)*
- `query R`: ekyll · ’: ·  yourselves ·  puzz ·  unto · imin ·  myself ·  correctness  *(init: onica ·  (\\ · -e ·  suf ·  Himself)*
- `query R_z`:  puzz · )— · )-( · \n        \n        \n ·  unto · '})\n · imin · ekyll  *(init: -s · (\\ · -e · -\\ ·  (\\)*

**Top keys:**

-  skip on my promise to continue the series on game⟪ writing⟫ on Wednesday
-  future, though. Let's talk about the recent⟪ past⟫.⏎⏎So
- Vinaya · Abhidhamma⏎⏎Comparative⟪ Studies⟫⏎Culture
-  and we wanted to leverage technology to increase transparency,⟪ efficiency⟫, and
-  and for biomedical applications.⏎⏎In the News⟪⏎⏎⟫How a
-  at Albany, SUNY⏎Site Menu ▼⟪⏎⏎⟫Crimes
-  article as:"Communication and Individual Perception," in The⟪ Business⟫ Professor,
-  Most Ridiculous Thing I’ve Heard⟪⏎⏎⟫You hear

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .com/support/documentation/numxl/tips⟦-and⟧  →  /documentation/numxl/tips⟪-and⟫-tr  (0.31, h1)
-  It is truly the most ridiculous thing I⟦’ve⟧  →  ulous Thing I’ve He⟪ard⟫⏎⏎  (0.24, h0)
-  Regulations and Compartmentalization⏎⏎Ac⟦ademic⟧  →  omedical applications.⏎⏎In the News⟪⏎⏎⟫How  (0.67, h1)
-  simply allow RDC connections locally.⏎⏎share⟦¦⟧  →  ⟪Take⟫ the  (0.08, h0)
-  took clomid :) good luck x⏎⏎⟦ ⟧  →  ⏎⏎comments (7)⏎⏎ ⟪ •⟫ Hi  (0.12, h0)
-  out of the way, we can get⟦ down⟧  →  ⟪Written⟫ by  (0.39, h0)

### L9 kv1

#### L9 kv1 c71 (head h3) — work 0.042, rate 0.335 | cos(k, init)=0.44, cos(q, init)=0.74, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`: The ·  The ·  the · .The · "The · >The · -The · /The  *(init: ()))\n\n · """\r\n\r\n · })\n\n\n · ']))\n\n · """\n\n\n)*
- `key S_z`: tbody · _SOCKET · 033 ·                         · }}" · IALIZED · alis · IFO  *(init: /gen · fce · ierz · _tc · Scoped)*
- `key R`: ses ·  following ·  same ·  rest · oretical · oret · od ·  slightest  *(init:  damn · [:] · >// · OOD · \r\n\t\t\r\n)*
- `key R_z`: /")\n ·  worst · ovah ·  rest · ses · conc · .Kind · od  *(init: [:] ·  Jan ·  damn · ioxid ·  BMP)*
- `query S`:  arguably ·  ostensibly ·  supposedly ·  largely ·  abound ·  downright ·  vastly ·  freaking  *(init:  squarely ·  flurry ·  slated ·  eclectic ·  startling)*
- `query S_z`:  ostensibly ·  arguably ·  slated ·  presumably ·  albeit ·  reportedly ·  prevalent ·  makeshift  *(init:  Staten ·  Peek ·  insurg ·  Drupal ·  scrim)*
- `query R`:  favorite ·  conduct ·  w ·  features ·  [ ·  behaviors ·  worth · Filled  *(init: osemite ·  w ·  fellow ·  rst · оя)*
- `query R_z`:  w ·  conduct · provide · provided ·  favorite ·  conducts ·  providing ·  to  *(init: osemite ·  w · ]))\r\n ·  rst ·  /><)*

**Top keys:**

-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  power and water infrastructure projects I propose smaller projects on⟪ the⟫ village and
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  and open data, which brought value and purpose to⟪ the⟫ data—
-  of simply being an activity? Whether that be in⟪ the⟫ guise of
-  may behave as invasive species and spread disease.” While⟪ the⟫ fear of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  For Download⏎Last checked : 21⟦ Minutes⟧  →  ⟪Read⟫ The  (0.95, h3)
-  starting reference point for forecasting? http://⟦www⟧  →  ⟪Take⟫ the  (0.93, h3)
- —March 2007⏎⏎⏎Escher⟦ich⟧  →  ⟪⏎⏎⟫Volume  (0.99, h3)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.88, h2)
- ⏎Actias luna⏎(Lin⟦na⟧  →  ⟪Act⟫ias  (0.86, h3)
-  TX -- (SBWIRE) --⟦ ⟧  →  ⟪Crow⟫dfunding  (0.93, h3)

#### L9 kv1 c124 (head h2) — work 0.021, rate 0.405 | cos(k, init)=0.67, cos(q, init)=0.76, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`:  authoritarian ·  therefore · Behaviour · behavior ·  researcher ·  involvement ·  helpful ·  behaviour  *(init: /\n\n\n · )\n\n\n\n\n · /\n\n\n\n · ################################################################################\n · */\n\n)*
- `key S_z`: behavior ·  ................ · ;</ · Behaviour · Dependencies ·  .......... · Behavior · aires  *(init: \xa0\n · -\n · idency · ...</ · ]()*
- `key R`: lus · ALAR · —\n\n · alus · their · among · uai ·  strat  *(init: nero · —\n\n · lus · andy · LER)*
- `key R_z`:  strat ·  Kü · among · —\n\n · ALAR ·  Alonso · lus · alus  *(init: nero · —\n\n · andy · lus · The)*
- `query S`:  furniture ·  Habitat ·  Hawai ·  upholstery ·  attachment ·  binder ·  Participant ·  advocacy  *(init:  Resources ·  resources ·  resource ·  residency ·  Kendrick)*
- `query S_z`:                                                                  · Attribute ·  Attachment ·  Habitat ·  furniture ·  Kendrick ·  Attach ·  particip  *(init:  Kendrick ·  residency ·  Habitat · (hdr ·  HDR)*
- `query R`:  impress · aggio · 11 ·  Upon ·  When ·  And ·  On ·  If  *(init: 11 ·  impress ·  Ashton · 8 · Ps)*
- `query R_z`:  impress · 11 ·  If · (N ·  When · aggio ·  And ·  As  *(init: 11 · 8 ·  impress ·  Ashton · When)*

**Top keys:**

-  stay balanced up there forever. Activity is not enough⟪.⏎⏎⏎⟫Is e
-  Sortie⏎⏎We are finally doing something evil-like⟪.⏎⏎⏎⟫It is
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
- , but I enjoyed the movie that much more.⟪ ⏎⟫2.
-  spontaneously within a period only 2-3 years⟪;⏎⏎⟫Gyn
-  the central means by which totalitarian regimes control their populace⟪.⏎⏎⟫To do
-  insight. The patient gradually progresses toward dementia and paralysis⟪.⏎⏎⟫Pell
-  form of sacred offering at temples adorned with erotic sculptures⟪.⏎⟫Rit

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  up there forever. Activity is not enough⟦.⏎⏎⏎⟧  →   the action/activity conundrum⟪.⏎⏎⏎⟫1  (0.27, h2)
-  her son and the young woman from developing⟦.⏎⏎⏎⟧  →   are easy enough to live with⟪.⏎⏎⏎⟫Much  (0.56, h2)
-  been dubbed “the natural Clomid,”⟦⏎⟧  →   “the natural Clomid,”⟪⏎⟫     (0.61, h2)
-  the Truman administration's partiality towards Israel⟦.⏎⏎⟧  →   administration's partiality towards Israel⟪.⏎⏎⟫     (0.36, h2)
-  from the barbaric deviation of his philosophy⟦.⏎⏎⏎⟧  →   barbaric deviation of his philosophy⟪.⏎⏎⏎⟫an  (0.66, h2)
-  modest arrangements for the materials that you need⟦.⏎⏎⟧  →   for the materials that you need⟪.⏎⏎⟫House  (0.88, h2)

#### L9 kv1 c126 (head h3) — work 0.017, rate 0.512 | cos(k, init)=0.79, cos(q, init)=0.55, cos(k, q)=+0.32

**Lens reads (trained; init in parentheses):**

- `key S`:  dames ·  pylab · Cols ·  french ·  fld ·  luxe · cbc · lbrace  *(init: loo · _BLE · １０ · cbc · ８)*
- `key S_z`: (klass · Cols ·  fld · _ly ·  pylab · loo · cbc · (fname  *(init: .sess · Cols · _FMT · VertexUvs ·  breat)*
- `key R`: ierz · ycled · arm · ()-> ·  of · -first · -to ·  Adam  *(init: ycled ·  cabin · ше · -footer ·  polled)*
- `key R_z`: ierz ·  Adam · ycled ·  Poz · )-> · /c ·  emission ·  of  *(init: ycled · BODY ·  Adam ·  cabin ·  cap)*
- `query S`:  freaking ·  lingering ·  arguably ·  downright ·  weird ·  hopefully ·  mostly ·  probably  *(init:  abound ·  vastly ·  aspects ·  largely ·  hopefully)*
- `query S_z`:  dips ·  dipping ·  scant ·  lingering ·  collecting ·  spending ·  soaking ·  fleeting  *(init:  ventures ·  venture ·  ventured ·  fundament ·  liaison)*
- `query R`:  work ·  research · .eth ·  eventual ·  eventually ·  regular ·  piece ·  filling  *(init:  to ·  worth · \xa0 ·  comprised ·  time)*
- `query R_z`: .eth · => ·  desc ·  work ·  coherence ·  eventual ·  regular ·  Stafford  *(init:  to ·  worth ·  comprised ·  made ·  of)*

**Top keys:**

-  week, the Conservative government, which has already deployed⟪ planes⟫ to Eastern
-  BA’s operations for two weeks when their website and⟪ Apps⟫ suffered the
-  responsibility for her sibling and a long-distance relationship with⟪ boyfriend⟫ Raphael (
-  fevers and chills may be present. P⟪us⟫ can be
-  A one-meter-square solar panel could provide enough direct⟪ current⟫ (DC
-  a welcome experience that brings in a new and exciting⟪ adore⟫ you have
-  in Colombia at 3,500 metres. Three⟪ airplanes⟫ will be
-  declining. As good as Ethier is with his⟪ bat⟫, he

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to analyze? Tick, compressed, bid⟦/⟧  →   analyze? Tick, compressed,⟪ bid⟫/  (0.84, h3)
- -up against Russia, announced it would be⟦ sending⟧  →   government, which has already deployed⟪ planes⟫ to  (0.48, h3)
- licle-stimulating hormone) followed⟦ by⟧  →   then kick starts production of F⟪SH⟫ (  (0.63, h3)
-  three sepals and a whorl⟦ of⟧  →   contain a whorl of⟪ three⟫ sep  (0.37, h3)
-  the movements that take you forward, step⟦ by⟧  →   movements that take you forward,⟪ step⟫ by  (0.34, h3)
-  controls survival functions, such as breathing,⟦ heart⟧  →   functions, such as breathing,⟪ heart⟫ rate  (0.78, h2)

#### L9 kv1 c120 (head h2) — work 0.015, rate 0.469 | cos(k, init)=0.52, cos(q, init)=0.56, cos(k, q)=+0.52

**Lens reads (trained; init in parentheses):**

- `key S`:  blogs · ayan ·  welcome · -être · ="../../ · -leaning ·  bleak ·  blog  *(init: (data · 218 · 39 · 282 · 406)*
- `key S_z`: >>>>>>> · ayan · UNE · omed · .nz · -être · ropped · uish  *(init: bruar · 218 · nesday · portal · .md)*
- `key R`:  !\n\n · iven · pace · ucs ·  »\n\n · ibli · !\n\n · anken  *(init: )\n\n · ).\n\n · vrier · -footer · igest)*
- `key R_z`: iven ·  !\n\n · !')\n\n · Additional ·  chronic · -footer · .*\n\n · !)\n\n  *(init: )\n\n ·  TRAN · vrier · .epoch ·  Supplement)*
- `query S`:  vibe ·  raging ·  fauna ·  mood ·  vastly ·  dizzy ·  amazing ·  mega  *(init:  Post ·  newsletter ·  post · \n\n\n\n\n\n\n\n ·  Report)*
- `query S_z`: beh · badge ·  diving ·  ../../ · -even ·  Bis · .ast ·  meg  *(init: Newsletter ·  newsletter · newsletter · /report · teborg)*
- `query R`: lists ·  nerd · ...\n · `` · onne · forum · wagon · ont  *(init:  submissions ·  listing ·  blog ·  Assignment ·  Editors)*
- `query R_z`:  nerd · lists · forum · @\n ·  Carl ·  Conference · LIST · forums  *(init:  submissions ·  blog · )}\n ·  listing ·  Blog)*

**Top keys:**

- cherichia coli Cluster Evaluation⏎⏎Cite This⟪ Article⟫⏎⏎⏎Highlight
- ,⏎⏎Next Article: Ethics in Communication⏎⏎Back to⟪:⟫ Business Management
- 's responses called out in each section of the⟪ article⟫. I
- 5.⏎⏎All posts will be moved to my tumblr⟪ page⟫:⏎⏎Please
- Contents of this Issue⏎⏎⏎Page 29 of ⟪75⟫⏎⏎2
- ⏎⏎FRFI 211 October / November 200⟪9⟫⏎⏎Exp
-  news everyone, I will have two blog posts this⟪ week⟫! Because
-  at Albany, SUNY⏎Site Menu ▼⟪⏎⏎⟫Crimes

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  at what frequency.⏎⏎share¦improve⟦ this⟧  →  ?⏎⏎share¦improve this⟪ question⟫⏎  (0.45, h3)
-  a VPN connection.⏎⏎share¦improve⟦ this⟧  →  .)⏎⏎share¦improve this⟪ answer⟫⏎⏎  (0.25, h3)
-  find more options.⏎⏎share¦improve⟦ this⟧  →  .⏎⏎share¦improve this⟪ question⟫⏎⏎  (0.52, h3)
-  for biomedical applications.⏎⏎In the⟦ News⟧  →  biomedical applications.⏎⏎In the⟪ News⟫⏎⏎  (0.70, h2)
-  the region. Between April and May ⟦200⟧  →  211 Oct / Nov 200⟪9⟫⏎⏎  (0.62, h3)
-  It is truly the most ridiculous thing I⟦’ve⟧  →   the Most Ridiculous Thing⟪ I⟫’ve  (0.31, h2)

### L9 kv2

#### L9 kv2 c98 (head h5) — work 0.098, rate 0.490 | cos(k, init)=0.22, cos(q, init)=0.37, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`: ATAL · Pal · Net · _lex · agal · cimal · jal · Polygon  *(init:  vastly ·  largely ·  swirling · -good ·  abound)*
- `key S_z`: cimal · ATAL · _lex · .Thread · Pal · ental · agal · inear  *(init: ing · rief · uing · urry · ric)*
- `key R`: -A ·  (. ·  (@ ·  #@ · - · TY ·  and ·  (!  *(init: ogl ·  (& · orz · asin ·  (<)*
- `key R_z`: -A · - ·  (! ·  (. · TY ·  #@ · -esque · oci  *(init:  '(' · xec · ogl · Authors · ль)*
- `query S`:  freaking ·  sheer ·  hugely ·  vastly ·  oddly ·  purely ·  truly ·  very  *(init:  chron ·  lack ·  oddly ·  greatly ·  vastly)*
- `query S_z`:  inter ·  mid ·  upper ·  Self ·  emot ·  real ·  full ·  pure  *(init:  chron ·  ear ·  lack ·  rain ·  airl)*
- `query R`: , · \xa0 ·  Fully ·  fully ·  flex ·  ba · =o ·  prag  *(init: adan · land · eland · liner · indow)*
- `query R_z`: =o ·  Fully · , ·  fully ·  flex · -o ·  Oxford ·  prag  *(init: adan · Fully ·  Fully · liner · eland)*

**Top keys:**

- improve this answer⏎Backtesting and BackC⟪asting⟫ are entirely
-  with paracetamol first before trying an anti⟪-inflammatory⟫ painkiller
-  office furniture section, I found this adjustable A-⟪Frame⟫ leg set
- , I will recommend using PEAR's Net_IM⟪AP⟫ library,
- -scale alternating current power production facilities let us encourage direct⟪ current⟫-based home
- enia – copper excess⏎Histadelia Pyrol⟪uria⟫⏎Wilson
- , US soldiers of the Task Force ‘New Hor⟪izons⟫’ arrived
-  the train platform, and I ride a monor⟪ail⟫ heading to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .⏎      However, today on the QB⟦ In⟧  →  ⟪It⟫'s  (0.90, h4)
-  some features missing in php statdard⟦ IM⟧  →   using PEAR's Net_IM⟪AP⟫ library  (0.41, h4)
-  Disclaimer⏎⏎The values provided by the Daily⟦ Int⟧  →  ⟪Learn⟫ About  (0.96, h4)
-  a new issue is called a “pre⟦under⟧  →   on mutual ground.⏎⏎Preunder⟪standing⟫ –  (0.93, h4)
-  compression camouflage and other binding to Nice Breast⟦ R⟧  →  ⟪G⟫yn  (0.95, h4)
- www.spiderfinancial.com/support/documentation/⟦num⟧  →  ⟪Take⟫ the  (0.91, h4)

#### L9 kv2 c85 (head h4) — work 0.070, rate 0.541 | cos(k, init)=0.30, cos(q, init)=0.41, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  ninth ·  bogus ·  medieval ·  glitter ·  intricate ·  smugg ·  racially ·  fanc  *(init: …the · nThe · (the · “The · InThe)*
- `key S_z`: custom ·  ninth ·  racially · _consts · smtp ·  enchant ·  Luft · spirit  *(init: …the · InThe · erties · the · nThe)*
- `key R`: , · 's · -cr · volent · -m · -looking · -to ·  mass  *(init:  itself ·  that · ERIC · ickest · riot)*
- `key R_z`: -cr · volent · , · -re · -m ·  Io · -looking · 的  *(init:  that ·  Giul ·  canopy · ERIC · ickest)*
- `query S`:  largely ·  arguably ·  squarely ·  abound ·  ostensibly ·  eclectic ·  primarily ·  notoriously  *(init: (the · \tthe · nThe · …the · -The)*
- `query S_z`:  uphol ·  worldly ·  quaint ·  pertaining · /xhtml ·  prevailing ·  paradigm ·  Kuwait  *(init: \tthe · (the · _the · nThe ·  THE)*
- `query R`:  that ·  research · Research ·  Research · ony · acco ·  at ·  what  *(init:  aforementioned · oretical · \xa0 · arded ·  latter)*
- `query R_z`:  that · Research · -oriented · ony ·  at ·  yer ·  what ·  hvordan  *(init:  aforementioned · oretical · arded ·  most · ippines)*

**Top keys:**

-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
- . S. delegation to the discussions, slated for⟪.Ch⟫ina immediately
-  in a way that it can connect to the current⟪ source⟫ Imap
-  inverted and flatten the chestbreast.⏎⏎You should⟪ g⟫yno
-  your Moon and Venus. Exactly what is the overall⟪ forecast⟫? Can
- , I marked the holes with a pen.⏎⏎Black⟪ hole⟫⏎⏎When
-  videos to the site. The videos can be too⟪ hard⟫ to find
- ⏎⏎For children⏎⏎Energy Variance⏎⏎The percent⟪ Daily⟫ Intake

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎  • Postal Address⏎    Post⟦b⟧  →  ⟪•⟫ E  (0.96, h4)
-  challenged. Remi (Vincent-G⟦u⟧  →  ⟪Review⟫:  (0.83, h4)
-  planes to Eastern Europe and ships to the⟦ Black⟧  →  ⟪Canadian⟫ high  (0.89, h4)
-  (2004)⏎⏎by Ronald W.⟦ Gl⟧  →  ⟪201⟫5  (0.98, h4)
- 3):520. doi:10.⟦320⟧  →  ⟪⏎⏎⟫Volume  (0.94, h4)
-  in memory as well as category-confirming⟦ cov⟧  →  ⟪Gain⟫ up  (0.90, h4)

#### L9 kv2 c41 (head h4) — work 0.070, rate 0.468 | cos(k, init)=0.27, cos(q, init)=0.36, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`:  mainly · ôn ·  pave ·  circa ·  novels ·  finest · _nl · én  *(init:  infamous ·  startling ·  blockbuster ·  notoriously ·  notorious)*
- `key S_z`: ение · Pane · ól · imei · én · ège · olute · alon  *(init:  indefinitely ·  pending ·  Famous · solete ·  notorious)*
- `key R`: soever · WARDS · round · onde · .sat ·  anybody · 其中 · uzu  *(init:  its ·  hers · orca · 供 · \x1f)*
- `key R_z`: .sat ·  providing · _sat · round ·  若 ·  knockout ·  Deb · (Be  *(init: \x1f · scr ·  scratch · 供 ·  scratched)*
- `query S`:  pave ·  noble ·  murky ·  abound ·  carve ·  muddy ·  novice ·  Mona  *(init:  startling ·  miracle ·  Comes ·  mystery ·  controversial)*
- `query S_z`:  carve ·  rouge ·  pave ·  noble ·  olive ·  leve ·  Oliver ·  ole  *(init:  Mystery ·  Sale ·  miracle ·  defe ·  Begins)*
- `query R`:  that · , ·  rendering ·  and ·  with ·  by · Du · .\n\n  *(init:  where ·  just ·  that · net · enny)*
- `query R_z`: , ·  that · . · Du ·  by ·  and · Ops · .\n\n  *(init:  just ·  where ·  intentional ·  combining ·  that)*

**Top keys:**

- 28 per kg. At what approximately price per kg⟪.⟫ should he
-  modifications, elimination of non-functional proteins etc⟪..⟫ Dist
- ," in The Business Professor, updated September 29⟪,⟫ 201
-  unless specific conditions are met.⏎⏎Blah, blah⟪,⟫ blah …
-  near as pithy as Todd's, even⟪ though⟫ he's
-  it’s own groundhog day – December 22⟪nd⟫ over and
-  supplant. Roofing materials are extravagant not neglect⟪ing⟫ to make
-  wa Wakatte Kurenai January 19⟪,⟫ 201

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . Roofing materials are extravagant not neglect⟦ing⟧  →  ing materials are extravagant not neglect⟪ing⟫ to  (0.77, h4)
-  playing with fire. Beijing is unlikely to⟦ capit⟧  →  ⟪﻿⟫Us  (0.93, h4)
-  animals. –  Shelagh Jan ⟦15⟧  →  risaycock Jan 15⟪ '⟫13  (0.85, h4)
- 7;13(3):520.⟦ doi⟧  →  ⟪⏎⏎⟫Volume  (0.87, h4)
- élissa Désormeaux-P⟦ou⟧  →  ⟪Review⟫:  (0.82, h4)
-  Mozilla Thunderbird, Apple Mail client and⟦ so⟧  →  ⟪Take⟫ the  (0.78, h4)

#### L9 kv2 c72 (head h4) — work 0.060, rate 0.493 | cos(k, init)=0.10, cos(q, init)=0.64, cos(k, q)=+0.19

**Lens reads (trained; init in parentheses):**

- `key S`: "}\n\n · ']))\n\n · ]))\r\n · ()))\n\n · ])\r\n\r\n · )'],\n · }")\n\n · ')])\n  *(init: ])\r\n\r\n · "}\n\n · ()))\n\n · })\n\n\n · )]\n\n)*
- `key S_z`:  -*-\n · "]= · }}" · """)\n · "]] · ')] · "}\n\n · ")]  *(init: \r\n · . · "}),\n · \r\n\r\n · 。)*
- `key R`:  already ·  seri ·  breadcrumb · oden · ante · oen ·  anecd ·  nei  *(init: aos · ari · instanc ·  C ·  Monsters)*
- `key R_z`:  nei · =obj · _HW ·  breadcrumb · testCase · oen ·  Weber ·  technological  *(init: instanc ·  Monsters · _serv · ari · CCR)*
- `query S`:  arguably ·  vastly ·  squarely ·  blatantly ·  literally ·  hugely ·  largely ·  Ironically  *(init:  somehow ·  arguably ·  hopefully ·  oddly ·  looming)*
- `query S_z`:  whistlebl ·  whistleblower ·  whatsoever ·  skulls ·  literally ·  Spacer ·  pallet ·  silhouette  *(init:  somehow ·  arguably ·  visibly ·  lone ·  blindly)*
- `query R`:  directly · \xa0 ·  and ·  at · , ·  ** ·  passage ·  passages  *(init:  onto · , · \xa0 ·  yours ·  provided)*
- `query R_z`:  directly ·  passage · -pass ·  and ·  passages ·  at ·  passed · ,  *(init: , ·  provided ·  onto · Ru ·  at)*

**Top keys:**

-  using Youtube as their primary platform. More information about⟪ the⟫ company can
-  and going with the above mentioned method is not practical⟪,⟫ then follow
- ons. All lilies are perennials,⟪ but⟫ most of
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  is going to be disrupted under the Uranus transit⟪.⟫ Therefore a
-  artwork occupations end not long before it begins to rain⟪.⟫ In case
-  Loney is a pretty good defensive first baseman,⟪ and⟫ Matt Kemp
- K views and 200+ comments. Tru⟪ is⟫ constantly align

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  November 8, 2014⏎⏎⟦S⟧  →  ⟪This⟫ blog  (0.95, h4)
-  there has to be an analysis of the⟦ root⟧  →  ⟪Say⟫ it  (0.87, h4)
-  Lee⏎⏎I’ve reviewed themes for N⟦AR⟧  →  ⟪K⟫ur  (0.94, h4)
-  and Mental Illness⏎⏎by the late⟦ Carl⟧  →  ⟪Thursday⟫,  (0.96, h4)
-  free speech in a social club. And⟦ there⟧  →   Section 7 speech). There⟪ is⟫ no  (0.89, h4)
-  power of conventional methods such as pulsed⟦-field⟧  →  ⟪⏎⏎⟫Volume  (0.92, h4)

### L9 kv3

#### L9 kv3 c26 (head h7) — work 0.025, rate 0.423 | cos(k, init)=0.44, cos(q, init)=0.83, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · })\r\n\r\n · "]))\n · ')}\n · """\r\n\r\n ·  })\n\n\n · \')")\n ·  ----------------------------------------------------------------------\n  *(init: ()))\n\n · """\r\n\r\n · １０ · :'+ ·  -*-\n)*
- `key S_z`: ierrez · tbody · ANTE ·  -*-\n · USE · ени · 033 · ('='  *(init: .EXIT · -the · :The · tbody · _solver)*
- `key R`:  following ·  rest ·  easiest · ses · oret ·  quickest · asa ·  fortunate  *(init: ses ·  following ·  same ·  foregoing ·  aforementioned)*
- `key R_z`: %H · :o · asa · .• · CID ·  irony ·  masking ·  oi  *(init: ses ·  aforementioned ·  foregoing ·  sk ·  following)*
- `query S`:  largely ·  hopefully ·  vastly ·  freaking ·  understandably ·  abound ·  arguably ·  Ironically  *(init:  eclectic ·  hopefully ·  squarely ·  largely ·  purposely)*
- `query S_z`:  \u200b\u200b ·  miser ·  Shepard · -Benz ·  Staples ·  øns ·  shallow · ْ  *(init:  langue ·  eclectic ·  hearty ·  helicopt ·  spraw)*
- `query R`:  using · aso ·  fully ·  automatically ·  utilizing ·  finalized ·  open · elin  *(init:  live ·  Over ·  over ·  using · _live)*
- `query R_z`:  using ·  automatically · Fully ·  str · (str ·  utilizing · Using ·  fully  *(init:  Florida ·  Over ·  *** ·  live ·  using)*

**Top keys:**

-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  using Youtube as their primary platform. More information about⟪ the⟫ company can
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  analyses and responses. These problems, which are beyond⟪ the⟫ scope of
-  decided to shut down Google+ entirely.⏎⏎Overall,⟪ the⟫ breaches of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  convulsions, irritability, difficulty⟦ in⟧  →  ⟪Thursday⟫,  (0.80, h7)
-  door. They are trying to break into⟦ your⟧  →  ⟪Why⟫ “  (0.82, h7)
- ⏎⏎5669463776_afe945⟦920⟧  →  ⟪Say⟫ it  (0.82, h7)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.92, h7)
- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.80, h7)
-  left hemisphere is often the dominant structure and⟦ controls⟧  →  ⟪Brain⟫ Injury  (0.79, h7)

#### L9 kv3 c21 (head h7) — work 0.018, rate 0.510 | cos(k, init)=0.29, cos(q, init)=0.16, cos(k, q)=+0.32

**Lens reads (trained; init in parentheses):**

- `key S`:  darken ·  altering ·  improving ·  destroying ·  splitting ·  implying ·  slashed ·  slows  *(init: 889 · 919 · 746 · utzer · 885)*
- `key S_z`:  darken · ARSER · _counters · changer · _EXPR ·  Hentai · _DELAY ·  nipples  *(init: 746 · 889 · 194 · 919 · ieur)*
- `key R`:  etc · ,...\n · 等 · cks ·  (?) ·  ($( ·  later ·  ante  *(init: ”? ·  resp · ック · "? · papers)*
- `key R_z`: 等 ·  (?) ·  Sands ·  ante · .protobuf · eprom ·  (? ·  ag  *(init: Documentation · _sf ·  resp · \t    · .assertNot)*
- `query S`:  sparse ·  enclave ·  sleek ·  flurry ·  suede ·  speculate ·  wield ·  rampant  *(init:  slim ·  inability ·  sorrow ·  necessity ·  difficult)*
- `query S_z`:  nipples ·  shipment · charset ·  enclave ·  racked ·  tunnels ·  sparse ·  slew  *(init:  ikke ·  kunne ·  necessity ·  singles ·  sich)*
- `query R`: ..."\n · ..."\n\n ·  ..."\n · ,...\n · ...",\n · ...)\n · ...\n · .”\n  *(init:  hit · PRESS ·  hits ·  ” · ング)*
- `query R_z`: ..."\n\n · ..."\n · --\n · worked · ...",\n ·  Pres ·  Guill · ....\n  *(init:  hits ·  hit ·  hitting ·  AJ ·  gid)*

**Top keys:**

-  socially conscious, running a school for impoverished kids in⟪ India⟫.⏎⏎Martin
-  ingredients, such as GMO soybeans and the waste⟪ products⟫ of factory
-  in memory as well as category-confirming covari⟪ation⟫ in judgment
- ibonite Valley (perhaps a green⟪ electric⟫ train system
- ama sutras and prostitution was a form of sacred⟪ offering⟫ at temples
- idine imbalance⏎Interferon, amantad⟪ine⟫, anti
- , values, ethics, beliefs, and plans to⟪ cope⟫ with challenges
-  many people with a migraine attack feel sick or vom⟪it⟫. In

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  them (well, most of them⟦ did⟧  →   (well, most of them⟪ did⟫)  (0.25, h6)
-  of modern technical development can dispense with⟦ such⟧  →   at the lowest level — men⟪ who⟫ could  (0.22, h7)
-  as visual memory, copying, drawing and⟦ rhythm⟧  →   memory, copying, drawing and⟪ rhythm⟫.⏎⏎  (0.63, h7)
-  went on about it. But no,⟦ he⟧  →   he knew he should have just⟪ waved⟫ and  (0.23, h7)
-  casinos, restaurants, supermarkets, theatres⟦ and⟧  →  . It will have its own⟪ casinos⟫,  (0.30, h7)
- Serotonin imbalance⏎Leucine,⟦ hist⟧  →  Serotonin imbalance⏎Leuc⟪ine⟫,  (0.51, h7)

#### L9 kv3 c24 (head h7) — work 0.016, rate 0.457 | cos(k, init)=0.63, cos(q, init)=0.76, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`:  climates · Canada ·  rural · Scotland · Climate ·  agricult ·  regions ·  provinces  *(init:  rural · -country ·  Belgium ·  regions ·  countries)*
- `key S_z`: Canada · Scotland · -country · reland · .country · Latitude · .Locale ·  provinces  *(init: -country ·  Belgium ·  Belarus · landers · tréal)*
- `key R`: Friendly ·  locale ·  country ·  geography · /world ·  nation ·  ge ·  where  *(init:  borders ·  continents ·  cities · istan ·  suburbs)*
- `key R_z`: Friendly ·  locale ·  geography ·  ge ·  lends ·  patriotism ·  bent · city  *(init:  cities ·  continents ·  countryside ·  borders ·  geographic)*
- `query S`:  ethnic ·  Ethnic ·  racial ·  creams ·  hate ·  haze ·  climates ·  hates  *(init:  dispute ·  Sü ·  elemental ·  nationalism ·  wasted)*
- `query S_z`:  Ethnic · ethnic ·  ethnic ·  FEATURE · cly · atown ·  racial · olygon  *(init:  Sü · ToLeft · 北 ·  extrem ·  nationalism)*
- `query R`:  geographic ·  geographical ·  southern ·  geography ·  cities ·  continent ·  northern ·  city  *(init:  counties ·  cities ·  geographic ·  regions ·  southern)*
- `query R_z`:  geographic ·  geographical ·  southern ·  geography ·  cities ·  continent ·  northern ·  Caucasian  *(init:  counties ·  cities ·  southern ·  Counties ·  regions)*

**Top keys:**

-  can i do this?⏎⏎I am sitting in South⟪ Africa⟫. Our
-  similar products at lower prices.⏎⏎In addition, Son⟪ora⟫ began to
-  comfy clothes and getting outdoors more.⏎⏎Here are my⟪ Mumbai⟫ Winter favourites
-  plans to extend it to other cities and towns in⟪ Saskatchewan⟫.⏎⏎The
-  interpret their experience as indicating that, with geographically⟪ dispersed⟫ isolates
- ?⏎⏎A: No one would argue anyplace in⟪ Texas⟫ is popular
-  in North America.⏎⏎⏎This moth is found in North⟪ America⟫ from east
-  that Gandhi's legacy is responsible for misogynism in⟪ India⟫ is pre

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  irritant of being wrong, since hockey⟦ is⟧  →   stop using that phrase "Canadian⟪ soil⟫"  (0.42, h7)
-  out of Norway was interested in distribution in⟦ North⟧  →   Store Concepts Paper Sonora,⟪ Mexico⟫ was  (0.25, h7)
-  not in metro Boston and not in metro⟦ New⟧  →   Yes, but not in metro⟪ Boston⟫ and  (0.52, h7)
-  to extend it to other cities and towns⟦ in⟧  →  With the enthusiastic support of the⟪ Saskatchewan⟫ government  (0.57, h7)
-  northern Mexico and from Saskatchewan eastward through⟦ central⟧  →   States to northern Mexico and from⟪ Saskatchewan⟫ east  (0.26, h7)
- .⏎⏎I know those of you living in⟦ North⟧  →  :00 AM⏎⏎Winter in⟪ Mumbai⟫ is  (0.66, h7)

#### L9 kv3 c114 (head h7) — work 0.016, rate 0.438 | cos(k, init)=0.13, cos(q, init)=-0.01, cos(k, q)=-0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  even ·  actually · So ·  very ·  certainly ·  Just ·  Even ·  almost  *(init: ANTE · STIT · '))\n\n\n · """\n\n\n · _fe)*
- `key S_z`: Even · pecially ·  Even · \xa0 · ably · even ·  even · ibly  *(init: ][- · .dist · _pas · Resume · .languages)*
- `key R`: bsites · rox · phan ·  surprising · IMIT · UNCTION ·  talk ·  Boxes  *(init: ipi · ces · ater · Latest · elfth)*
- `key R_z`: bsites · UNCTION · 分钟 ·  interesting · phan ·  surprising · rox ·  Sphinx  *(init: ipi · Latest · elfth · aligned · '}))*
- `query S`:  eclectic ·  largely ·  glamorous ·  freaking ·  hugely ·  reportedly ·  overwhelmingly ·  hopefully  *(init:  mainly ·  VERY ·  largely ·  somewhat ·  mostly)*
- `query S_z`:  gracious ·  eclectic ·  egreg ·  lighten ·  glamorous ·  kommen · OrCreate ·  legalize  *(init:  SHOULD ·  VERY ·  dear ·  lack · 些)*
- `query R`:  overseas · ows ·  scores · _scale ·  off · -fetch ·  Um ·  higher  *(init: cola · td · study ·  bout · itur)*
- `query R_z`:  Um ·  higher · -offset · -fetch · ows · _scale ·  qualities ·  offsets  *(init: _abort · study · 68 · Agent ·  avant)*

**Top keys:**

-  central means by which totalitarian regimes control their populace.⏎⏎⟪To⟫ do this
-  try to swim to the top? For shame.⏎⏎⟪For⟫ lack of
-  manufacturing approach could sell similar products at lower prices.⏎⏎⟪In⟫ addition,
-  into informed, innovative, and insightful decision-making.⏎⏎⟪For⟫ those of
- ches which would reverbate across the colony.⏎⏎⟪For⟫ jogging my
-  wider research community and for biomedical applications.⏎⏎⟪In⟫ the News
-  any (I haven't up till now)⏎⏎   ⟪ And⟫ about doses
- ake some Action – Flamin’ Groovies⏎⏎⏎⏎⟪In⟫ my last

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  left hemisphere is often the dominant structure and⟦ controls⟧  →  ⟪Brain⟫ Injury  (0.79, h7)
- ments feature, a way to recommend connections⟦'⟧  →  ⟪Not⟫ So  (0.80, h7)
-  to a Server there in order to create⟦/change⟧  →  ⟪Take⟫ the  (0.96, h7)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.92, h7)
- Site Menu ▼⏎⏎Crimes Against⟦ Tour⟧  →  ⟪201⟫5  (0.70, h7)
- ด are a sudden surprise to find out⟦ you⟧  →  ⟪Have⟫ you  (0.91, h7)

### L9 kv4

#### L9 kv4 c62 (head h8) — work 0.064, rate 0.346 | cos(k, init)=0.06, cos(q, init)=0.35, cos(k, q)=+0.00

**Lens reads (trained; init in parentheses):**

- `key S`:  the ·  The · The · nThe · …the · -the ·  THE · the  *(init:  missile ·  muslim ·  Manson · (m ·  monsters)*
- `key S_z`: iciones · ällt ·  a ·  that · 其 · ichte ·  they ·  an  *(init:  missile · atoms · .MAIN ·  tamaño ·  missiles)*
- `key R`:  kind ·  same ·  following ·  latter · ses ·  very ·  sort ·  reason  *(init:  Clay · yk · …”\n\n ·  #\r\n · IOS)*
- `key R_z`:  kind ·  very ·  reason ·  sort · 're ·  KIND ·  same ·  latter  *(init:  Clay · (Z · (cv · afa · reiben)*
- `query S`:  vastly ·  looming ·  sheer ·  freaking ·  largely ·  squarely ·  hugely ·  moot  *(init:  amazing ·  ASM ·  smash ·  startling ·  Amazing)*
- `query S_z`:  hiatus ·  Skyrim ·  stif ·  moot ·  thwart ·  clums ·  Shack ·  inkl  *(init:  ASM ·  missile ·  BAM ·  Manson ·  Amazing)*
- `query R`:  pro ·  Pro · ERM · REN ·  PRO · DMI ·  directly ·  specifically  *(init:  <-- ·  ..."\n · ..."\n · otta · IOS)*
- `query R_z`:  PRO ·  Pro ·  pro · REN · ERM ·  directly · Cap ·  Prop  *(init: California ·  Hal ·  <-- ·  California ·  Ba)*

**Top keys:**

-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  metro Boston and not in metro New York. For⟪ the⟫ vast majority
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  and open data, which brought value and purpose to⟪ the⟫ data—
-  may behave as invasive species and spread disease.” While⟪ the⟫ fear of
-  video sharing," said Carey Martell, CEO of⟪ the⟫ company.
-  to ensure an increase in value or economic efficiency for⟪ the⟫ company.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ," in The Business Professor, updated September⟦ ⟧  →  ⟪Communication⟫ and  (0.95, h9)
-  free 531 530 PART IV H⟦IG⟧  →  ⟪Gain⟫ up  (0.91, h9)
- ⏎  • Visitor Address⏎    Th⟦orm⟧  →  ⟪•⟫ E  (0.88, h9)
- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.92, h9)
-  at Evil Organization⏎Author / Cherub⟦im⟧  →  ⟪Chapter⟫   (0.89, h8)
-  (SBWIRE) -- 12⟦/⟧  →  ⟪Crow⟫dfunding  (0.83, h9)

#### L9 kv4 c41 (head h8) — work 0.027, rate 0.515 | cos(k, init)=0.52, cos(q, init)=0.25, cos(k, q)=+0.50

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n ·  })\n\n\n · ']))\n\n · __)\n\n\n · "}\n\n · }")\n\n · '))\n\n\n · })\n\n\n  *(init: .db · ())\r\n\r\n · \n  \n · \r\n\t\t\r\n · ?>\n\n)*
- `key S_z`: ierrez · ANTE · /licenses · .generated · .stdin ·  ^= · formatted · _entropy  *(init: .db · /dev · _rom ·  Dod · =""\n)*
- `key R`:  just ·  when · =o ·  simply ·  Golden · acci · claimer ·  ve  *(init: lam · ANEL · niest · onna ·  firm)*
- `key R_z`: =o ·  just ·  when ·  simply ·  assumptions · acci ·  flag ·  camper  *(init:  Jackie ·  freaking ·  hospitality · ANEL ·  trips)*
- `query S`:  literally ·  freaking ·  cleanly ·  ostensibly ·  blatantly ·  pleasures ·  itself ·  instrumental  *(init:  beef ·  yeah ·  women ·  husband ·  prove)*
- `query S_z`:  spectra ·  filesize ·  perpetrators ·  instrumental ·  intellect ·  musicians · palette ·  revenues  *(init:  beef ·  prove ·  discs ·  husband · four)*
- `query R`:  basically ·  finally ·  eventually ·  essentially ·  also ·  against · aso ·  on  *(init:  man · inks · ench · oman ·  invol)*
- `query R_z`:  basically ·  also ·  essentially ·  eventually · Later ·  before ·  during ·  finally  *(init: omite ·  man ·  QLD · inks · ême)*

**Top keys:**

-  method is not practical, then follow the below steps⟪.⏎⏎⟫You can
-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
- . Therefore a Jupiter transit can bring you blessings of⟪ the⟫ items is
-  option is if you have a VPN set up to⟪ the⟫ remote office
-  to a villain. She creates the central conflict in⟪ the⟫ film when
- oscopic removal. Most stones can be successfully treated by⟪ the⟫ endoscopic
- . What will be the cost of 27 packets⟪,⟫ if each
-  can be effortlessly done without any snow and downpour⟪.⟫ Ensure that

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  email accounts and going with the above mentioned⟦ method⟧  →   if you have to do it⟪ in⟫ PHP  (0.17, h8)
-  or more of the methods depending on available⟦ information⟧  →   more of the methods depending on⟪ available⟫ information  (0.54, h8)
-  your link it does not sound applicable at⟦ all⟧  →   link it does not sound applicable⟪ at⟫ all  (0.30, h8)
-  : 2, then the quantity of⟦ water⟧  →  1 : 2, then⟪ the⟫ quantity  (0.18, h8)
- , but most of these are herbaceous⟦,⟧  →  ilies are perennials,⟪ but⟫ most  (0.25, h8)
- ?)⏎Can't really pick a favorite childhood⟦ book⟧  →  't really pick a favorite childhood⟪ book⟫...  (0.60, h8)

#### L9 kv4 c46 (head h8) — work 0.026, rate 0.479 | cos(k, init)=0.27, cos(q, init)=0.26, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`:  largely ·  hefty ·  widely ·  oddly ·  mainly ·  hopefully ·  badly ·  staunch  *(init:  methodologies ·  motifs ·  metrics ·  franchises ·  gestures)*
- `key S_z`: nad · coat ·  hod · (^ · 城 ·  kd ·  fifty · &nbsp  *(init: gfx · inet · rices · GIT · igan)*
- `key R`: &quot · \n \n · idget · itle ·  reversal · ,...\n ·  reverse · ...\n\n\n  *(init: TT · TD · vik · TS ·  (`)*
- `key R_z`: &quot ·  reversal · idget · \n \n · itle ·  rew ·  exhaust ·  piercing  *(init: TT · TD ·  IB · TS · /book)*
- `query S`: """\r\n\r\n · ]\r\n\r\n · })\n\n\n · """\n\n · /\n\n\n · '\r\n\r\n · >\n\n\n · })\r\n\r\n  *(init: Gr · 43 ·  Gr ·  Fr · fr)*
- `query S_z`: (', · ('{ · ,'% · {' · ",- · orget · :? · ("+  *(init: 43 ·  Frid · .FR ·  Gr · inez)*
- `query R`:  bun · LEASE · APS · работ · arness · igor · Born · aston  *(init: orges ·  points ·  bodies ·  Points ·  cresc)*
- `query R_z`:  bun · LEASE ·  Pear · _pointer ·  स · APS ·  Platt ·  Tenant  *(init:  nods ·  Points ·  cresc · orges ·  checkpoints)*

**Top keys:**

- -productive cough. Attention to lifestyle factors such as⟪ stress⟫, posture
- ⏎⏎The sun sets behind a smokestack in Kansas⟪ City⟫.⏎⏎The
-  placenta (generally resolves spontaneously within a few⟪ weeks⟫, rarely
-  here. It was nice knowing you guys" i⟪ cough⟫ before ending
- by Renee Miller Google⏎    Look at the⟪ center⟫ of the
-  a way⏎To get to you some day.⏎⟪Oh⟫, but
-   • IKEA LACK TV unit. ($⟪50⟫)⏎⏎⏎ 
-  360i, where he develops social media and⟪ mobile⟫ programs for

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , a further withdrawal headache develops, and⟦ so⟧  →   further withdrawal headache develops, and⟪ so⟫ on  (0.38, h8)
- ary Stones⏎⏎Salivary stones are⟦ present⟧  →  ⟪Select⟫ Page  (0.83, h8)
- ecomastia is a benign hyperpl⟦asia⟧  →  ⟪G⟫yn  (0.60, h8)
- The introduction of what is for all intents⟦ and⟧  →   introduction of what is for all⟪ intents⟫ and  (0.99, h8)
-  BMI⏎⏎DI Calculator Disclaimer⏎⏎The values⟦ provided⟧  →  ⟪Learn⟫ About  (0.79, h8)
-  it's sorrow. The choices are all⟦ yours⟧  →   sorrow. The choices are all⟪ yours⟫.  (0.53, h8)

#### L9 kv4 c32 (head h8) — work 0.019, rate 0.344 | cos(k, init)=0.38, cos(q, init)=0.42, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`: ، · &, · », · !), · __), · ®, · !, · ?),  *(init: 39 · rt · vol · rob · 34)*
- `key S_z`: , · &, · ., · $, · », · ، · `, · ;,  *(init: branch · rob ·  valor · 39 ·  rout)*
- `key R`: /or ·  etc ·  then · nat · arty ·  although · eri ·    \n  *(init: beb · ak · ebra · anse ·  Fields)*
- `key R_z`: }")\n · nat ·  perhaps · [: · /or ·  although ·  QtWidgets · }',\n  *(init: Bool ·  Conse · ak · beb · ebra)*
- `query S`:  abound ·  frankly ·  largely ·  nicer ·  Aside ·  obsess ·  schon ·  originates  *(init: Ur ·  Ur · (uint ·  uint ·  vm)*
- `query S_z`:  schon ·  ainda ·  OID ·  somew ·  NOTE · -news · -int · ’es  *(init: Ur ·  Ur · (uint ·  nou ·  uint)*
- `query R`:  an ·  a ·  on ·  to ·  the ·  purely · </ ·  `  *(init:  ( ·  forty ·  she · uche · 7)*
- `query R_z`:  an ·  a ·  on ·  to ·  purely ·  the · _provider · </  *(init:  ( ·  forty · 7 · 39 · 47)*

**Top keys:**

-  I just want to make sure you have the facts⟪,⟫ so you
-  talk about the recent past.⏎⏎So much financial news⟪,⟫ but what
-  the time he refused to rent apartments to black people⟪,⟫ or the
-  has taken its form on Earth.⏎⏎I finish breakfast⟪,⟫ wear my
-  heavy, with descriptions about the positions I've held⟪,⟫ and it
-  always state that the risk of someone getting food poisoning⟪,⟫ or salmon
- , the beginning of a relationship based on common values⟪,⟫ deep friendship
-  was on fire!⏎Recalling her training from school⟪,⟫ she let

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  need to know about valuation⏎⏎Read time⟦:⟧  →   know about valuation⏎⏎Read time⟪:⟫   (0.48, h9)
- 5 6 18 Next⏎"⟦y⟧  →  ⟪Hell⟫'s  (0.92, h9)
-  on game writing on Wednesday, yet Chuck⟦ Wend⟧  →  ⟪Pred⟫ator  (0.86, h9)
-  January 19, 2013⏎⏎⟦Filed⟧  →  ⟪K⟫ur  (0.89, h8)
- 5669463776_afe945920⟦c⟧  →  ⟪Say⟫ it  (0.94, h9)
-  in Kansas City.⏎Photo: Charlie R⟦ied⟧  →  ⟪New⟫ Research  (0.80, h9)

### L9 kv5

#### L9 kv5 c18 (head h10) — work 0.079, rate 0.404 | cos(k, init)=0.45, cos(q, init)=0.85, cos(k, q)=-0.02

**Lens reads (trained; init in parentheses):**

- `key S`: ени · ()))\n\n · \')")\n · 수 · tbody · ()")\n · ierrez · "}\n\n  *(init: """\r\n\r\n · })\r\n\r\n · ()))\n\n · )]\n\n · })\n\n\n)*
- `key S_z`: tbody · ени · ufe · 수 · ierrez · eros · iled ·                          *(init: tbody · .The · :The · -the · ertas)*
- `key R`: ses ·  same · ocratic · oret ·  following · cid · same ·  rest  *(init: oret · pte ·  aforementioned ·  foregoing · oretical)*
- `key R_z`: ses · cid · ocratic ·  Koch · Apache ·  masking · zer ·  Mech  *(init:  aforementioned · oret ·  resulting · pte ·  safest)*
- `query S`:  hopefully ·  understandably ·  freaking ·  abound ·  arguably ·  largely ·  supposedly ·  squarely  *(init:  freaking ·  abound ·  oasis ·  squarely ·  hopefully)*
- `query S_z`:  clums ·  stif ·  purposely ·  whim ·  hoops ·  staples ·  spraw ·  frivol  *(init:  oasis ·  \u200b\u200b ·  opin ·  Zika ·  efter)*
- `query R`:  over ·  King ·  a ·  using ·  Str · fully ·  overseas ·  research  *(init:  the ·  a ·  freshly ·  living ·  spot)*
- `query R_z`:  Str ·  Florida ·  King ·  effectively ·  a ·  using ·  conducting ·  over  *(init:  the ·  freshly ·  a ·  Str ·  Vis)*

**Top keys:**

-  using Youtube as their primary platform. More information about⟪ the⟫ company can
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat
-       Shore movies. ⏎     We can't say⟪ the⟫ same for
-  desserts," Tristano says. "Overall,⟪ the⟫ willingness of
- ? Look for a prolonged Saturn transit. Despite having⟪ the⟫ interpretation from

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  runway will be the longest in Colombia at⟦ ⟧  →  ⟪Col⟫omb  (0.90, h10)
- From a fan-girl point of view,⟦ Kas⟧  →  ⟪This⟫ blog  (0.88, h10)
-  luna⏎(Linnaeus,⟦ ⟧  →  ⟪Act⟫ias  (0.90, h10)
-  worker named Laurent (Benoît G⟦ou⟧  →  ⟪Review⟫:  (0.91, h10)
-  a mathematical curiosity, it was during the⟦ ⟧  →  ⟪Saturday⟫,  (0.90, h10)
-  Mass Market Paperback⏎Number of Pages :⟦ ⟧  →  ⟪Read⟫ The  (0.88, h10)

#### L9 kv5 c13 (head h10) — work 0.023, rate 0.535 | cos(k, init)=0.48, cos(q, init)=0.36, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`: .checkBox · _regex · ()))\n\n · _THREADS · _estimators · .Keys · _intersection · ANTE  *(init: ASSWORD · UserDefaults · １０ ·  })\n\n\n · exec)*
- `key S_z`: .SK · .Keys · scribed · .Engine · _intersection · tplib · _THREADS ·  Ruiz  *(init: ASSWORD · Funny · $headers ·  santa · igslist)*
- `key R`: (tm ·  when · auce · =o ·  Ford · enti ·  clot ·  #@  *(init:  my · adro · -my ·  Samar ·  spit)*
- `key R_z`: (tm ·  Ford · =o · _TC ·  Capcom ·  when ·  clot · _dead  *(init:  spit ·  Samar · adro · -my · .return)*
- `query S`:  freaking ·  sparkle ·  resides ·  pleasures ·  kinda ·  shimmer ·  laughing ·  arrogance  *(init:  Phone · Phone ·  PHONE · _phone ·  phone)*
- `query S_z`:  blowing ·  pornstar ·  injuring ·  exhausting ·  splitting ·  entertained ·  repaired ·  laughing  *(init: _phone ·  Phone · phoneNumber · elivery ·  Phones)*
- `query R`:  feedback · oton · Brains ·  big ·  co ·  eventually ·  Feedback ·  fellow  *(init: .quick ·  him · inder · 我的 · =re)*
- `query R_z`: Brains ·  feedback · ii ·  co ·  big · oton ·  '.. · refs  *(init: .quick · >$ · paramref · >K · red)*

**Top keys:**

-  overall forecast? Can it look happy? Choose a⟪ Jupiter⟫ transit.
-  in each of the bolts. I put a fat⟪ washer⟫ on top
- AP library.⏎⏎  1. Write a for⟪ loop⟫
-  If the ratio is to be 1 : ⟪2⟫, then
-  check for this kind of material. The higher the⟪ check⟫ is,
-  scales, and some develop underground stems called stol⟪ons⟫. All
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  option is if you have a VPN set up to⟪ the⟫ remote office

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the ratio is to be 1 :⟦ ⟧  →   water is 2 : ⟪1⟫.  (0.36, h11)
-  them (well, most of them⟦ did⟧  →  6 billion in debt and investors⟪ thanked⟫   (0.49, h11)
-  a recent (and a second not-so⟦-re⟧  →   before, including in a recent⟪ (⟫and  (0.53, h11)
- 'm the minority in this situation! Don⟦'t⟧  →  . I know I'm the⟪ minority⟫ in  (0.24, h10)
-  build 30 in Atlanta and only two⟦ in⟧  →   stores in St. Louis and⟪ Atlanta⟫.  (0.33, h10)
-  out a few times for each hole.⏎⏎⟦After⟧  →   out a few times for each⟪ hole⟫.⏎⏎  (0.24, h10)

#### L9 kv5 c53 (head h10) — work 0.015, rate 0.461 | cos(k, init)=0.53, cos(q, init)=0.56, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`:  decidedly ·  fundamentally ·  largely ·  hopefully ·  ostensibly ·  increasingly ·  understandably ·  ubiquitous  *(init: ())\r\n\r\n · --\n\n · ----\n\n · ;}\n\n · '>\n\n)*
- `key S_z`: ><![ · その ·  tant · ‚ · \xading · >\\ ·  plag ·  decidedly  *(init: metic · \\_ · 处 · ‚ · 正)*
- `key R`: vant · \n \n · ...\n\n\n ·  ................................ ·  ** · :\n\n\n · <!-- ·  Contr  *(init: mare ·  sim · gression · :model · terra)*
- `key R_z`:  Contr · ONDON · <!-- ·  ................................ · \u200c · .Layer · \n \n ·  categorized  *(init:  sim ·                · Sid · gression · mare)*
- `query S`: ')\r\n\r\n · '))\n\n\n · ))\r\n\r\n · })\n\n\n · '))\n\n · """\r\n\r\n · ']))\n\n · })\r\n\r\n  *(init:  ..\n\n ·  duly ·  ]),\n ·  usted · ろ)*
- `query S_z`: >')\n · >")\n · …\n\n\n · ]))\n\n · !")\n\n · .")\n\n · />.\n\n · '))\n\n\n  *(init: uary · ろ · ход ·  "-> ·  Moj)*
- `query R`: isme · olid · gas ·  orient · hou ·  satur · spath · itur  *(init: spath · eous · xac · elong · ène)*
- `query R_z`: .dist · hou ·  orient · gas · isme ·  satur · olid ·  Nh  *(init: spath · .norm · disc · .atomic ·  Archae)*

**Top keys:**

-  India is preposterous. First of all,⟪ his⟫ attitude towards
-  must keep millions of protein molecules properly functional and⟪ avoid⟫ accumulating damaged
- , SUNY⏎Site Menu ▼⏎⏎Cr⟪imes⟫ Against Tour
-  dream of living in a solar-powered tiny house,⟪ using⟫ a compost
-  truth is, it was a long time coming --⟪ his⟫ racism was
-  by human-induced climate change is killing humans around the⟪ world⟫.⏎⏎More
-  a free mobile application to allow Youtube and users to⟪ create⟫ customized television
-  institution with a 2 week history of chills⟪ and⟫ non-product

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ¦improve this question⏎⏎9 Answers⟦ ⟧  →  improve this question⏎⏎9⟪ Answers⟫   (0.33, h10)
- ¦improve this question⏎⏎2 Answers⟦ ⟧  →  ⟪Take⟫ the  (0.42, h10)
-  At times the two countries have 'ag⟦reed⟧  →  ⟪Ele⟫ven  (0.83, h10)
-  of seven military bases – three naval,⟦ and⟧  →   US Southern Command the use of⟪ seven⟫ military  (0.32, h10)
-  is the start of the US-China trade⟦ war⟧  →   war Us china trade war start⟪.⏎⏎⟫Us  (0.49, h11)
-  ignorant and free,” said Jefferson, “⟦it⟧  →  “If a nation expects to be⟪ ignorant⟫ and  (0.19, h10)

#### L9 kv5 c17 (head h10) — work 0.014, rate 0.460 | cos(k, init)=0.74, cos(q, init)=0.82, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  town ·  hospitals ·  campus ·  hospital ·  downtown ·  mansion ·  city ·  storefront  *(init:  malls ·  facility ·  mansion ·  Park ·  park)*
- `key S_z`: arehouse ·  houses · -local ·  Houses ·  salle ·  Junction · House ·  ponds  *(init:  malls ·  Hill · Dock · houses ·  Hall)*
- `key R`:  location ·  locations ·  Located ·  located ·  sites ·  site ·  vicinity · located  *(init:  located ·  location ·  site ·  Located ·  locations)*
- `key R_z`:  locations ·  location ·  located ·  sites ·  Located · Located ·  situated ·  Locations  *(init:  located ·  location ·  Located · Located ·  site)*
- `query S`:  graffiti ·  whatever ·  folks ·  patrons ·  staff ·  mural ·  bustling ·  largely  *(init:  mural · (room ·  brick ·  burgers ·  furnishings)*
- `query S_z`:  unus ·  mural ·  graffiti ·  valign ·  fir · (Page · 到 ·  patrons  *(init:  mural ·  Patio ·  Located · (room ·  condos)*
- `query R`:  upstairs ·  downtown ·  downstairs ·  nearby ·  campus ·  onsite ·  town ·  headquarters  *(init:  upstairs ·  downtown ·  mansion ·  downstairs ·  campus)*
- `query R_z`:  upstairs ·  downtown ·  downstairs ·  campus ·  onsite ·  nearby ·  headquarters ·  courtyard  *(init:  upstairs ·  downtown ·  mansion ·  downstairs ·  campus)*

**Top keys:**

- ?⏎⏎I am sitting in South Africa. Our Head⟪ office⟫ is in
-  and I ride a monorail heading to the⟪ headquarters⟫.⏎⏎At
- ian’ contractors. The Palanquero air⟪ base⟫ will support
-  I know. Everyone is living together at Fraser's⟪ Ridge⟫. Jamie
-  act on their feelings. Both live at a residential⟪ center⟫ run by
- ag and Sons, our local seafood supplier, is⟪ located⟫ in Oak
-  more than 4 million solar masses at the⟪ center⟫ of our
- ard⏎⏎You hear someone prying at your front⟪ door⟫. They

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to act on their feelings. Both live⟦ at⟧  →   a Montreal choir room at Muse⟪,⟫ an  (0.57, h10)
-  map for ten minutes, I arrive at⟦ Depart⟧  →  , please head towards Departure⟪ Ward⟫   (0.64, h11)
-  line from Port au Prince to⟦ Cap⟧  →   line from Port au ⟪Prince⟫ to  (0.41, h11)
-  Opener at the wonderful venue Gas Monkey⟦ Live⟧  →   Season Opener at the wonderful⟪ venue⟫ Gas  (0.47, h11)
-  the somatosensory cortex; the⟦ posterior⟧  →  . The ante- rior⟪ zone⟫ is  (0.72, h11)
-  However, there is a leakage at the⟦ bottom⟧  →   there is a leakage at the⟪ bottom⟫ which  (0.70, h11)

### L9 kv6

#### L9 kv6 c39 (head h12) — work 0.113, rate 0.531 | cos(k, init)=0.19, cos(q, init)=0.42, cos(k, q)=+0.34

**Lens reads (trained; init in parentheses):**

- `key S`: _estimators · _HEADERS · FORMAT · SendMessage · _regex · ANTE · ','=', · ierrez  *(init:  regulations · texture ·  ethics · criptions · .validators)*
- `key S_z`: /licenses · ierrez · _HEADERS · (ValueError · EndPoint · Favorites · tensorflow · REFERENCES  *(init: entials · lessons · Commands · traits · roids)*
- `key R`: elier ·  Weber ·  Uni ·  when ·  just ·  Crimson ·  other · iji  *(init:  such ·  ordin ·  Apt ·  place ·  lain)*
- `key R_z`:  Weber · elier ·  Uni · iji ·  just · _ic ·  Crimson · .Argument  *(init:  ordin ·  such ·  Apt · .place ·  place)*
- `query S`:  arguably ·  largely ·  abound ·  vastly ·  thankfully ·  squarely ·  hopefully ·  understandably  *(init:  devs ·  rituals ·  textures ·  influences ·  mechanics)*
- `query S_z`:  notwithstanding ·  counterparts ·  hurdles ·  counterpart ·  ramifications ·  reminiscent ·  stronghold ·  hurdle  *(init:  mechanics ·  duties ·  regulations ·  regimes ·  roles)*
- `query R`:  [ ·  the · : ·  an · , ·  a ·  something ·  not  *(init:  of ·  abound ·  and · : ·  on)*
- `query R_z`:  the · : ·  [ ·  an ·  a · , ·  not ·  something  *(init:  of ·  abound ·  and · : ·  for)*

**Top keys:**

-  check is, the thicker it is in genuine structure⟪,⟫ and the
- ennials, but most of these are herbaceous⟪,⟫
-  that aspirin, at full dose, is probably⟪ the⟫ most effective
-  Net_IMAP library, which has some features missing⟪ in⟫ php stat
- ekro praises to each night, BUT A COMMAND⟪.⟫ YES,
- . Therefore a Jupiter transit can bring you blessings of⟪ the⟫ items is
-  removal surgery korea out.⏎⏎Conscientiously targeting⟪ that⟫ belly fat
-  ability to connect with Canadians, to find new recruits⟪ and⟫ make sure

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  wiki⏎Add New Page⏎⏎Ad blocker⟦ interference⟧  →  ⟪Arm⟫chair  (0.97, h12)
- ." Trump's foreign policy, if there⟦ is⟧  →  ⟪﻿⟫Us  (0.91, h13)
-  pathan suit that looked a little le⟦pr⟧  →  ⟪Sunday⟫,  (0.97, h13)
-  hour, totally wearing them out. Think⟦ rope⟧  →  ⟪Wednesday⟫,  (0.95, h13)
-  FSH (Follicle-st⟦im⟧  →  ⟪S⟫oya  (0.90, h13)
-  Without limitation, no warranty is given as⟦ to⟧  →  ⟪Learn⟫ About  (0.94, h13)

#### L9 kv6 c57 (head h13) — work 0.065, rate 0.406 | cos(k, init)=0.35, cos(q, init)=0.32, cos(k, q)=-0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  :]\n · '}),\n · ']], · %"),\n · ']]. · ']},\n · ")). · )].  *(init: \n    \n    \n · \n\n    \n · }\n\n\n · \n    \n\n ·     \n\n\n)*
- `key S_z`: ']], ·  :]\n · ']]. · stro · ])), · "]); · :]. · ;)  *(init: \n    \n    \n ·     \n    \n ·     \n\n\n · \n\n    \n · \n        \n)*
- `key R`: etheless · rea · reas ·  ↓ ·  furthermore · atomy · mont ·  moreover  *(init: :** · MES ·  ** · Club ·  Altern)*
- `key R_z`: etheless ·                                                                             ·  furthermore ·  ↓ ·  К ·                                                                               ·  moreover · _Con  *(init: :** · MES · Club ·  Contributor ·  :=)*
- `query S`:  largely ·  supposedly ·  mostly ·  abound ·  mainly ·  wholly ·  predominantly ·  purposely  *(init:  confinement ·  drainage ·  coherence ·  deeper ·  draining)*
- `query S_z`:  sic ·  atroc ·  shameful ·  Hawai ·  habitual ·  momentarily ·  intimately ·  substantially  *(init:  confinement ·  coherence ·  drainage ·  converse ·  Chase)*
- `query R`: \n\n · -and · /st ·  « · iore ·  credit ·  bach ·  Obs  *(init: Where · where · ilden · agne · bbe)*
- `query R_z`: /st · -and ·  bach ·  And · иль ·  Hogan · \n\n ·  Carlo  *(init: Where · where · agne ·  Firstly ·  reminis)*

**Top keys:**

-  of rational discourse is exploited in modern dictatorships:⏎⏎⏎⟪And⟫ from here
-  that we can do automatically ⏎      without it.⏎⟪     ⟫ When asked
-  posture, and exercise may help to prevent headaches.⏎⟪It⟫ usually occurs
-  my worldly desire has taken its form on Earth.⏎⏎⟪I⟫ finish breakfast
-  slide off like water off a duck's back.)⏎⏎⟪This⟫ is mostly
-  DFSClient request a new block for a file.⏎⏎⟪     ⟫ I am
- ing at the joys of a Christmas to come?⏎⏎⏎⟪Of⟫ course it
-  My experience tells me that this is a mistake.⏎⟪My⟫ prescription for

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  retail, travel, and CPG industries⟦.⏎⏎⟧  →  ⟪Not⟫ So  (0.91, h12)
-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  ⟪Ele⟫ven  (0.87, h12)
- , and exercise may help to prevent headaches⟦.⏎⟧  →  ⟪This⟫   (0.89, h12)
-  person from Napanee has, huh⟦?)⏎⏎⟧  →  ⟪Wednesday⟫,  (0.68, h12)
-  Action, activity and the chance to play⟦⏎⏎⟧  →  ⟪Say⟫ it  (0.99, h12)
- , which are easy enough to live with⟦.⏎⏎⏎⟧  →  ⟪Review⟫:  (0.36, h12)

#### L9 kv6 c96 (head h13) — work 0.043, rate 0.528 | cos(k, init)=0.45, cos(q, init)=0.52, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · UTDOWN ·  Voor · ...">\n · KEN · …\n\n\n · ."\n\n\n · ...\n\n\n\n\n\n  *(init:  scouting ·  capitalism ·  sacrifice ·  insurgency ·  insurance)*
- `key S_z`: Scoped · KEN · UTDOWN · IRD · .Engine · StartupScript · _splits · _QU  *(init:  scouting ·  settlement ·  insurance ·  dependency · science)*
- `key R`: uto ·  minded · amel · able ·  logged · olest ·  Logout · assen  *(init: wear · mek · hift · \xa0 · flix)*
- `key R_z`: uto · .logout ·  VLC ·  Logout · Logout ·  assumptions ·  =", ·  Billboard  *(init: mek · wear · flix · 913 · WS)*
- `query S`:  freaking ·  vastly ·  abound ·  somehow ·  strangely ·  looming ·  solely ·  oddly  *(init:  astounding ·  startling ·  ostensibly ·  somewhat ·  stagnant)*
- `query S_z`:  existed ·  fragile ·  anymore ·  exist · -existent ·  alles ·  solely ·  fortunate  *(init:  ascend ·  insensitive ·  consolation · /icon ·  consulate)*
- `query R`:  in ·  when ·  only ·  before ·  together ·  trained ·  fingers ·  just  *(init:  only ·  when · abb ·  favor ·  directly)*
- `query R_z`:  in ·  before ·  when ·  together ·  only · aversable ·  for ·  simplement  *(init:  only ·  when · abb ·  favor ·  directly)*

**Top keys:**

-  the amount of data that covers different market cycles.⏎⟪ ⟫ • What
- ) is clearly the star. It’s just as⟪ clear⟫ that he
- Q: So where do you see growth happening?⏎⏎⏎⟪Q⟫: You
- its to pick:⏎⏎  1. For the⟪ love⟫ of pe
-  you want them to be gone for good... Do⟪ you⟫ want
-  epitimy of HELL!!!!! ⏎      And⟪ so⟫ it is
-  targeting that belly fat to the key. As a⟪ positive⟫ note on
- izomes. These are classified as terrestrial. L⟪ilies⟫ grow from

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  from Source account to Target account.⏎ ⟦ ⟧  →   and NOT POP]⏎  ⟪2⟫.  (0.42, h12)
-  that he WORSHIPS it.⟦ We⟧  →  iler than LET. For we⟪ know⟫ that  (0.41, h13)
-  sadness? Look for a prolonged Saturn transit⟦.⟧  →  ? Choose a Jupiter transit.⟪ Carry⟫ out  (0.23, h13)
-  is the somatosensory cortex;⟦ the⟧  →   research. The ante- r⟪ior⟫ zone  (0.57, h12)
-  far more lax with their standards. What⟦â⟧  →   to endorse others. Thereâ⟪€™⟫s  (0.93, h12)
-  them to be gone for good... Do⟦ you⟧  →   concerns me? Do you really⟪ want⟫ everyone  (0.39, h13)

#### L9 kv6 c9 (head h12) — work 0.031, rate 0.415 | cos(k, init)=0.48, cos(q, init)=0.71, cos(k, q)=+0.37

**Lens reads (trained; init in parentheses):**

- `key S`: “The · "The · -The · (The · …the · >The · THE · —the  *(init: ้อ · ['__ · """\n\n\n · allo · ilit)*
- `key S_z`: “My · “The · “Our · "The · "My · "Our · (The · Its  *(init: "The ·  الت · “The · hdl · ogra)*
- `key R`: so ·  oracle ·  sentir ·  atmosphere · -call · aviest · 所 · most  *(init: -required · mentioned · ickest · aviest ·  Elo)*
- `key R_z`: -call ·  oracle ·  sentir ·  -------------------------------------------------------------------------\n · 414 · so · toc ·  objective  *(init: -required · mentioned · ickest ·  Elo · aviest)*
- `query S`: \tthe · …the · THE ·  THE · “The · —the · \tThe · (the  *(init: \tthe · …the · (the · .The · >The)*
- `query S_z`:  the · \tthe ·  THE · the · ,the · -the · “The · \tThe  *(init:  the · \tthe · the · …the ·  THE)*
- `query R`:  aforementioned ·  latter ·  situation ·  most ·  thing · oretical ·  element ·  following  *(init:  aforementioned ·  above · mentioned ·  following ·  most)*
- `query R_z`:  aforementioned ·  latter ·  most ·  element ·  situation ·  thing ·  phenomenon · oretical  *(init:  aforementioned ·  above ·  most · mentioned ·  mentioned)*

**Top keys:**

-  did more and more research to figure out how the⟪ different⟫ pieces of
- . An improvement in defense would surely help lower the⟪ team⟫'s 
- , a person who directs, guide and teaches the⟪ necessary⟫ habits for
-  pull off, as not all countries can record the⟪ needed⟫ health-related
-  on arms supplies was reversed with the lifting of the⟪ existing⟫ embargo.⏎⏎
-  got home from brunch, I tried to get the⟪ girls⟫ to take
-  generally involve one of several scenarios:⏎⏎  • The⟪ tourist⟫ is an
-  following claim sounds bit out of character.⏎⏎The Gandhi⟪ I⟫ knew would

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  corn diet or are unable to assimilate⟦ the⟧  →   diet or poor absorption of the⟪ vitamin⟫.  (0.62, h12)
-  speaking, writing, reading and calculating.⟦ The⟧  →   right and the left.⏎⏎The⟪ left⟫ hemisphere  (0.63, h12)
-  targeted as an easy mark.⏎  •⟦ The⟧  →   several scenarios:⏎⏎  • The⟪ tourist⟫ is  (0.92, h12)
- ae family. Lilies are part of⟦ the⟧  →   genera that are part of the⟪ vast⟫ Orch  (0.77, h12)
-  vulnerable. There remains the difficulty in delivering⟦ the⟧  →  ⟪Cy⟫ber  (0.20, h12)
-  is the somatosensory cortex;⟦ the⟧  →   research. The ante- r⟪ior⟫ zone  (0.57, h12)

### L9 kv7

#### L9 kv7 c50 (head h15) — work 0.022, rate 0.542 | cos(k, init)=0.45, cos(q, init)=0.26, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`: """\n\n\n · ()))\n\n · SendMessage · umno · １０ · """\n · ');\n\n\n · })\n\n\n  *(init: umno ·  examinations · )):\r\n ·  Symptoms ·  exam)*
- `key S_z`: umno · été · ANTE · Nombre · verages · .generated · ufen · .SK  *(init: 技 · pekt · _MR ·  exam ·  Exam)*
- `key R`: uci · [Z · developers · ruta ·  CreateTable ·  when · uchs ·  but  *(init: asc ·  pe · nez ·  developing ·  exile)*
- `key R_z`: uci ·  Zi ·  Gabri · Ass · developers · ruta · tif ·  Reed  *(init: asc · (output ·  Cast ·  strat ·  pe)*
- `query S`:  burgeoning ·  freaking ·  centerpiece ·  startling ·  pioneered ·  vandalism ·  outright ·  vastly  *(init:  meat ·  heavily ·  specifically ·  directly ·  theoretically)*
- `query S_z`:  Neighbor · LastError ·  centerpiece ·  Shepard · Neighbor ·  tooltip ·  vandalism · combat  *(init:  expos ·  meat ·  uncert ·  Reve ·  nude)*
- `query R`: rett ·  also ·  finally ·  actually ·  off · , · rier ·  inf  *(init:  actual ·  Actual · _actual · Actual · /sys)*
- `query R_z`: rett ·  Also ·  also · rier ·  Additionally ·  Finally · Finally · razier  *(init:  actual · _actual ·  Actual · /sys · Actual)*

**Top keys:**

-  too.⏎  4. Target account will be⟪ empty⟫ obviously,
- , we often misinterpret it as accessing the after⟪life⟫. But
- uator determines the company’s value by reviewing forecasted⟪ earnings⟫ or cash
-  it's hard to find. Youtube is a search⟪ engine⟫, and
-  biggest sin is her narrow-mindedness and overprotect⟪iveness⟫. Around
- . . . . Earlier dictators needed highly qualified⟪ assistants⟫ even at
-  remote access. By default this is port 338⟪9⟫ although you
-  pretty much an identical manner.⏎    Just like Cl⟪omid⟫; So

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . Anything by Kasie West. Everyone⟦ usually⟧  →   by Kasie West. Everyone⟪ usually⟫ just  (0.50, h14)
-  system in the period of modern technical development⟦ can⟧  →   assistants even at the lowest level⟪ —⟫ men  (0.19, h15)
- , not to stop Gabrielle and Martin⟦ but⟧  →   are quickly involved, not to⟪ stop⟫ Gabri  (0.83, h15)
-  Jew wouldn't have focused on that,⟦ was⟧  →   it as accessing the afterlife⟪.⟫ But  (0.36, h15)
-  swelling into false bulbs that grow leaves,⟦ or⟧  →  tes and their roots grow either⟪ horizontally⟫,  (0.72, h15)
-  component is a visible star. A handful⟦ of⟧  →   which the other component is a⟪ visible⟫ star  (0.29, h15)

#### L9 kv7 c127 (head h14) — work 0.020, rate 0.507 | cos(k, init)=0.49, cos(q, init)=0.44, cos(k, q)=+0.40

**Lens reads (trained; init in parentheses):**

- `key S`: _estimators · _DELAY · ungeons · _HEADERS · _THREADS · _TRANSACTION · ASSWORD · .UTC  *(init: UserDefaults · $headers · UTDOWN · Delay · ASSWORD)*
- `key S_z`: (ValueError · _estimators · _THREADS · -download · _DELAY · _HEADERS · DELETE · _SKIP  *(init: _compare · $headers · .GetEnumerator · reesome · (reverse)*
- `key R`:  instead ·  Greater · auce ·  halfway · Greater · Another ·  again ·  another  *(init: upo · if · elier · ift · enti)*
- `key R_z`: Another ·  instead · Greater ·  Greater ·  halfway · .protobuf · auce ·  olduğ  *(init: if · enti · elier · astr · upo)*
- `query S`:  freaking ·  blindly ·  supposedly ·  fragile ·  shimmer ·  somehow ·  intensely ·  fierce  *(init: Signals ·  weakening ·  weaker ·  weak ·  whisper)*
- `query S_z`:  cavern ·  cannons ·  weakening ·  leased ·  aggress ·  explosives ·  Conveyor ·  cannon  *(init: Signals · errmsg ·  pcm · yny · sink)*
- `query R`:  esk · Incomplete · onne ·  ‘ · \xa0\n · \xa0 · ete ·  wi  *(init: elier · onne · arker ·  entertain ·  blues)*
- `query R_z`:  esk · Incomplete ·  Ernst ·  wi ·  Failure · autoload ·  augmented · 失败  *(init:  advertise · elier ·  blues ·  pooling ·  wieder)*

**Top keys:**

-  If the ratio is to be 1 : ⟪2⟫, then
-  scales, and some develop underground stems called stol⟪ons⟫. All
-  socially conscious, running a school for impoverished kids in⟪ India⟫.⏎⏎Martin
- (2) combine 3 months forecasting and back⟪casting⟫(reverse data
-  and "guru" or the dreaded "n⟪inja⟫." In
-  call the police.⏎⏎You find that your neighbor’s⟪ daughter⟫ has been
-  successfully treated by the endoscopic technique. Sometimes overly⟪ large⟫ or
-  similarity may be compatible with point-source spread when genetic⟪ drift⟫ exists within

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . If the ratio is to be ⟦1⟧  →   milk and water is 2⟪ :⟫   (0.23, h14)
-  US forces to operate from bases in the⟦ two⟧  →   has requested that Uruguay and Par⟪aguay⟫ allow  (0.71, h14)
- ision's next new IP, Bung⟦ie⟧  →   next new IP, Bung⟪ie⟫'s  (0.51, h14)
-  drugs⏎Platelets deficient in MAO⟦ (⟧  →  ⏎Platelets deficient in MA⟪O⟫ (  (0.66, h14)
- /what-is-backcasting-and-difference⟦-⟧  →  ants.com/what-is-back⟪casting⟫-and  (0.38, h14)
-  flower, while Cypripedium,⟦ or⟧  →   flower, while Cyprip⟪edium⟫,  (0.73, h14)

#### L9 kv7 c36 (head h14) — work 0.019, rate 0.471 | cos(k, init)=0.65, cos(q, init)=0.77, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`: nutrition · Massage · frequency · Monitoring · ög · Angular · Activation · Localization  *(init:  skeptical ·  skepticism ·  cycling ·  weekend ·  mosques)*
- `key S_z`: nutrition · Massage · ählen · Binding · Serialize · Apis · _exceptions · elter  *(init:  mosques · izziness ·  massage ·  cycling ·  knot)*
- `key R`:  ® · rome · zek · craft · zk · aine · orean ·  sensation  *(init:  spr · rome ·  emerged ·  arise ·  ®)*
- `key R_z`:  ® · zk · rome · .dk · craft · orean · aine · 23  *(init:  spr ·  emerged · Orig ·  emerge ·  fizz)*
- `query S`:  mainstream ·  intensely ·  Downtown ·  hype ·  traditionally ·  predominantly ·  overwhelmingly ·  streets  *(init:  intensely ·  officially ·  rampant ·  mainstream ·  artificially)*
- `query S_z`:  Hoch · 院 ·  UA ·  graveyard · ラ ·  supers ·  temples · peech  *(init:  discre ·  relev ·  Gast · ietf ·  spas)*
- `query R`: /body ·  chim · otti · conde · ET · ETO · baby · phase  *(init: 'E · otti ·  Band ·  '! ·  chim)*
- `query R_z`: /body ·  louis ·  Petit · afd · Arena ·  ET · ET ·  chim  *(init: 'E ·  Band ·  MIN · .Fore ·  R)*

**Top keys:**

-  define and explain each disorder.)⏎⏎The term "sch⟪izophren⟫ia"
- iding," comprises a suite, type or style of⟪ Buddhist⟫ meditation or
-  a tendency to be more prone to develop tension-type⟪ headaches⟫ more easily
- , 2020,⏎⏎Next Article: Ethics in⟪ Communication⟫⏎⏎Back
-  flowers.⏎⏎    Family and Genus⏎⏎    Orch⟪ids⟫ may be
- : Insecta⏎Order: Lepid⟪opt⟫era⏎
-  CSP⏎⏎Jim Fisher (CSP Daily News /⟪ Convenience⟫ Stores)⏎⏎
-  $10⏎Minimum option price⏎⏎How does binary⟪ options⟫ brokers make

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to boost fertility.⏎⏎    Soya Iso⟦fl⟧  →    • Soya Isofl⟪av⟫ones  (0.42, h14)
-     • Fix Version/s: 0⟦.⟧  →   image for project: 'H⟪adoop⟫ Common  (0.52, h14)
-  below steps.⏎⏎You can use PHP_⟦Im⟧  →   be done so easily with ANY⟪ imap⟫ client  (0.32, h14)
- ). Another common manifestation of a transit of⟦ Uran⟧  →   a Uranus transit. When⟪ Uran⟫us  (0.22, h14)
- hism by Region⏎⏎Schools of⟦ Buddhism⟧  →   by Region⏎⏎Schools of⟪ Buddhism⟫⏎  (0.48, h14)
- unts each man that laces up those⟦ sk⟧  →   turns into a real ugly-looking⟪ hockey⟫ player  (0.58, h14)

#### L9 kv7 c89 (head h14) — work 0.016, rate 0.454 | cos(k, init)=0.75, cos(q, init)=0.76, cos(k, q)=+0.44

**Lens reads (trained; init in parentheses):**

- `key S`:  Borders ·  downtown ·  waterfront ·  Spatial ·  spatial ·  Seattle ·  Greenwich ·  Streets  *(init:  downtown ·  Greenwich ·  basement ·  Arkansas ·  upstairs)*
- `key S_z`:  Borders ·  Greenwich ·  Raum · elles ·  salle · _boundary · ipzig · 北京  *(init:  Greenwich ·  Arkansas ·  getenv · 北 ·  Sheridan)*
- `key R`:  location ·  locations ·  east ·  vicinity ·  south ·  west ·  inhabited ·  locale  *(init:  area ·  location ·  vicinity ·  locations · -area)*
- `key R_z`:  location ·  locations ·  east ·  vicinity ·  locale ·  south · (location ·  vistas  *(init:  area ·  location ·  vicinity ·  locations · _area)*
- `query S`:  illegally ·  Tucson ·  venues ·  oasis ·  urban ·  Airbnb · atorial ·  migrant  *(init:  Lauderdale ·  Township · 391 ·  pathname ·  Greenwich)*
- `query S_z`: atorial · ucson ·  Platz · /views ·  sitio · exas · /apple ·  Tucson  *(init:  Lauderdale ·  Township ·  Nicholson · exas ·  pathname)*
- `query R`:  locations ·  location ·  access ·  Locations ·  streets · locations ·  Location ·  neighborhoods  *(init:  vicinity ·  location ·  nearby ·  locations · locations)*
- `query R_z`:  locations ·  location ·  Locations ·  access ·  LOCATION ·  neighborhoods · locations · Locations  *(init:  vicinity ·  locations ·  location ·  nearby ·  Locations)*

**Top keys:**

-  no one is around, I walk through the hidden⟪ passage⟫ towards the
- . But there are plans to extend it to other⟪ cities⟫ and towns
- ian or the Artibonite Val⟪ley⟫ (perhaps
- ic helix in Brl1 is required for⟪ nuclear⟫ pore complex
- %) are found in the submandibular gland⟪ duct⟫ with the
- ian’ contractors. The Palanquero air⟪ base⟫ will support
-  headaches.⏎It usually occurs on both sides of your⟪ head⟫, and
-  everywhere already. Burning carpets blocked the way to the⟪ stairs⟫, so

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  In St. Louis, you go a⟦ mile⟧  →  . Louis, you go a⟪ mile⟫ and  (0.52, h14)
- ian or the Artibonite⟦ ⟧  →   or the Artibon⟪ite⟫   (0.79, h14)
-  epiphytes and their roots grow either⟦ horizontally⟧  →  tes and their roots grow either⟪ horizontally⟫,  (0.46, h14)
-  is the somatosensory cortex;⟦ the⟧  →   research. The ante- r⟪ior⟫ zone  (0.80, h15)
-  map for ten minutes, I arrive at⟦ Depart⟧  →  59603, please head towards⟪ Depart⟫ure  (0.31, h14)
-  the northeastern United States around New Jersey or⟦ New⟧  →   the northeastern United States around New⟪ Jersey⟫ or  (0.56, h15)

### L14 kv0

#### L14 kv0 c115 (head h0) — work 0.041, rate 0.482 | cos(k, init)=0.81, cos(q, init)=0.62, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  utilizes ·  captivating ·  invalidated ·  disruptions ·  showcases ·  innovations ·  dissatisfaction ·  narratives  *(init:  complexities ·  eliminates ·  utilizes ·  uncertainties ·  invalidated)*
- `key S_z`: ruptions ·  dissatisfaction · overrides ·  invalidated · .Unsupported · ERSIST · relations ·  validates  *(init:  uncertainties · overrides ·  eliminates · .Unsupported · ruptions)*
- `key R`: heets · hift · ize · ized · ession · heet · chaft · ities  *(init: heets · s · heet · chaft · hift)*
- `key R_z`: heets · ession · ized · chaft · ize · heet · hift · IZE  *(init: heets · ROKE · heet · ail · chaft)*
- `query S`:  freaking ·  abound ·  purely ·  rampant ·  somehow ·  vastly ·  basically ·  hugely  *(init:  freaking ·  rampant ·  abound ·  looming ·  purely)*
- `query S_z`: rylic ·  vera ·  pouvoir ·  VIA ·  secara ·  aura ·  Burma ·  Unary  *(init:  purposely ·  internally ·  irresponsible ·  disrespectful ·  blindly)*
- `query R`:  ..."\n\n ·  priorit · ...</ ·  ...)\n ·  occult ·  ------------------------------------------------ ·  determin · ..."\n\n  *(init:  [...]\n\n · ito · vant ·  arose · =end)*
- `query R_z`:  ..."\n\n ·  priorit · ...</ ·  ..."\n ·  ...)\n · ..."\n\n · ivic ·  conc  *(init: vant ·  [...]\n\n · ito · .Many ·  arose)*

**Top keys:**

-  from compression camouflage and other binding to Nice Breast R⟪ival⟫ and Chest
-  Our thoughts are principally an obsessive concern with past,⟪ conceptual⟫ization about
-  smoke. Not really a form, more like a⟪ recurring⟫ pattern in
- , where the art of love-making was declared the⟪ revelation⟫ of the
-  a different value in mind than potential buyers, family⟪ successors⟫, financial
-  into the smoldering cauldron of leaf⟪ medi⟫ocrity
- . The INSEKT bureau +WORK from B⟪uis⟫jes En
-  that the methods the consume CPU the most are add⟪Stored⟫Block()

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  past, conceptualization about the present,⟦ and⟧  →   an obsessive concern with past,⟪ conceptual⟫ization  (0.53, h0)
-  if you’re giving the company to a⟦ family⟧  →   mind than potential buyers, family⟪ successors⟫,  (0.85, h0)
-  (monoamine oxidase)⏎Dementia⟦ par⟧  →   almost unknown⏎Dementia par⟪aly⟫tica  (0.61, h0)
-  astrology transits. If your life is⟦ not⟧  →   as your life is not an⟪ authentic⟫ expression  (0.78, h0)
-  propaganda that is not consonant with anybody⟦’s⟧  →   that is consonant with the⟪ enlightened⟫ self  (0.91, h0)
- .⏎⏎I chose a TV unit - the⟦ L⟧  →  ⏎⏎⏎⏎  • IKEA L⟪ACK⟫ TV  (0.82, h0)

#### L14 kv0 c49 (head h1) — work 0.026, rate 0.445 | cos(k, init)=0.51, cos(q, init)=0.41, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`: """\n\n\n · '))\n\n\n · '])\n\n\n · """\n · ]\n\n\n · )))\n\n\n · "\n\n\n · Ak  *(init:  Sultan ·  Istanbul ·  Suitable ·  invalidated ·  Pompeo)*
- `key S_z`:  """\n · .$$ · """\n · '])\n\n\n · ."""\n ·  """\r\n · )))\n\n\n · '))\n\n\n  *(init:  outputPath ·  Minist ·  opposes ·  validates ·  nominated)*
- `key R`: mont · \x03 · â · -level ·  IOS · wood · beer ·  ``(  *(init: idad · ität ·  minded · -minded · idade)*
- `key R_z`:  IOS · mont · ')-> · \x03 · -level ·  REQ · jer ·  XCT  *(init: ität · idad · /met ·  comprar ·  helpless)*
- `query S`:  freaking ·  basically ·  somehow ·  Mostly ·  mostly ·  weird ·  supposedly ·  HUGE  *(init:  darling ·  glamorous ·  flawless ·  beautifully ·  corrupt)*
- `query S_z`:  Wooden · mallow ·  PSI ·  Reggie · BX · そして · Literal · keley  *(init:  ciphertext · .correct ·  corrupt ·  Christine ·  Jonathan)*
- `query R`:  Davies ·  Math ·  both ·  neither · arend · ###### · usz · ady  *(init:  Vincent ·  imitation ·  Kirst ·  Wilkinson ·  Tobias)*
- `query R_z`:  Davies ·  both ·  Math ·  neither · "}},\n · ###### · ferences · usz  *(init:  Vincent ·  Vall ·  Wilkinson ·  Tobias ·  imitation)*

**Top keys:**

-  continue the series on game writing on Wednesday, yet⟪ Chuck⟫ Wendig
-  it from an "LAN IP Address" – ⟪ Matt⟫ Jun 
- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
-  quarter I pointed out the biggest difference between EA and⟪ Activ⟫ision.
-  8-10 4 year olds (plus⟪ Had⟫) for
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
-  BackCasting are entirely different animals. – ⟪ Shel⟫agh Jan
-  Its a disaster 6 games in. Only if⟪ Brian⟫ Burke with

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  mean a position change to left field (⟦when⟧  →   rapidly declining. As good as⟪ Eth⟫ier  (0.30, h0)
-  Kotick ponied up huge money to⟦ assist⟧  →   the biggest difference between EA and⟪ Activ⟫ision  (0.25, h0)
-  don't search Youtube for veteran info,"⟦ said⟧  →   but for video sharing," said⟪ Carey⟫ Mart  (0.61, h0)
-  the film’s flaws is actually how good⟦-hearted⟧  →   by a progressive social worker named⟪ Laurent⟫ (  (0.42, h0)
-  WAS ADDICTED TO ⏎      IT⟦.⟧  →   to trample over.⏎    ⟪ Zack⟫',  (0.62, h1)
- , but with the endorsements, I can⟦ tell⟧  →   browse people's profiles. Consider⟪ Todd⟫'s  (0.68, h1)

#### L14 kv0 c63 (head h0) — work 0.024, rate 0.410 | cos(k, init)=0.44, cos(q, init)=0.70, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`:  approvals ·  frustrations ·  motivations ·  doctrines ·  strengths ·  protections ·  disruptions ·  validations  *(init:  distances ·  pressures ·  commitments ·  advances ·  Michaels)*
- `key S_z`: TRIES ·  approvals · clarations · OLS ·  doctrines · WARDS · directories · ittings  *(init:  distances ·  primes · ช ·  Manus ·  pressures)*
- `key R`: heets · ’ · ervice · peed · cape · pace · heet · mith  *(init: /values · elves · ’ · ' · pec)*
- `key R_z`: heets · ervice · cape · mith · peed · /interfaces · ’ · heet  *(init: /values · /actions · /features · /items · /groups)*
- `query S`:  miscellaneous ·  abound ·  mundane ·  eclectic ·  dormant ·  worldly ·  pioneer ·  questionable  *(init:  mundane ·  eclectic ·  pioneering ·  inherent ·  intrinsic)*
- `query S_z`:  motivational ·  inspirational ·  Dietary · .foundation ·  multiplic ·  medicinal · .managed ·  educating  *(init:  unary ·  intrinsic ·  multiplic ·  uniqueness ·  Unary)*
- `query R`: nts ·  genes ·  assets ·  variables ·  lesions · -images ·  plates ·  shots  *(init:  parameters ·  variables ·  shots ·  inputs ·  cues)*
- `query R_z`:  assets ·  genes · nts ·  variables ·  plates ·  lesions ·  documents ·  markers  *(init:  parameters ·  shots ·  variables ·  cues ·  inputs)*

**Top keys:**

- , whatever you can do to not fall off.⟪ Actions⟫ are the
- , allowing US Southern Command the use of seven military⟪ bases⟫ – three
- ensor & Kenneth J. Peak⏎⏎The Problem of⟪ Crimes⟫ Against Tour
-  muscles around the head when a headache is present).⏎⟪Tests⟫ are not
-  Furthermore, we focused on examining the vari- ab⟪les⟫ described above
- ekro USES LET. He continually stated other⟪ commands⟫ that were
- . You may want to sell your business or offer⟪ shares⟫ to employees
- enode performance. There are quite a few "⟪Calls⟫ dropped"

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  for you to save as they are the⟦ solid⟧  →  Never go through cash for pointless⟪ supplies⟫ that  (0.18, h0)
-  the information provided by the Daily Intake⟦ Calcul⟧  →   by the Daily Intake Calcul⟪ators⟫ are  (0.40, h0)
-  boost fertility.⏎⏎    Soya Isofl⟦av⟧  →  Soya Isoflav⟪ones⟫⏎⏎  (0.84, h0)
- , reading and calculating. The right controls⟦ visual⟧  →   the dominant structure and controls verbal⟪ functions⟫ such  (0.86, h0)
-  Despite having the interpretation from the Moon and⟦ Venus⟧  →  . Carry out the astrological⟪ indicators⟫ from  (0.56, h0)
- beats, etc. Many of these⟦ data⟧  →  ystem has a few important data⟪ structures⟫,  (0.82, h0)

#### L14 kv0 c47 (head h0) — work 0.019, rate 0.486 | cos(k, init)=0.77, cos(q, init)=0.75, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  openly ·  onstage ·  actively ·  owns ·  indoors ·  evolves ·  evolving ·  willingly  *(init:  tonight · Tonight ·  Tonight ·  onstage · _final)*
- `key S_z`:  Applies ·  Opens ·  applies ·  indoors ·  evolves · (enabled ·  Enables ·  surrounds  *(init:  Tonight · Tonight ·  tonight ·  ofstream ·  downloading)*
- `key R`:  either ·  both · either ·  their ·  the ·  some · itionally · gether  *(init:  both ·  either · gether ·  their · iqué)*
- `key R_z`:  either · either ·  both ·  EITHER ·  their · itionally · gether ·  Either  *(init: iqué ·  either ·  both ·  their · itionally)*
- `query S`:  fundament ·  debacle ·  bondage ·  prowess ·  empowerment ·  onslaught ·  solidarity ·  squarely  *(init:  empowerment ·  piracy ·  chants ·  ecstasy ·  mantra)*
- `query S_z`:  Lair · xoops ·  Matthews ·  Mansion ·  Buckley ·  booklet · ImageData ·  lesion  *(init:  watermark ·  EVE ·  orbs ·  Raqqa ·  ecstasy)*
- `query R`:  located ·  under ·  over ·  Located ·  inhab ·  nestled ·  consisting ·  stationed  *(init:  indoors ·  over ·  domestically ·  aka ·  itself)*
- `query R_z`:  under ·  located ·  over ·  obey ·  Located ·  inhab ·  consisting ·  undergoing  *(init:  over ·  aka ·  indoors ·  domestically ·  reportedly)*

**Top keys:**

- 」⏎⏎Her voice sounded as if it was ringing right⟪ inside⟫ my head
-  and to evaluate responses. The guide addresses tourist crimes⟪ committed⟫ in the
-  striking an object such as a windshield or the brain⟪ undergo⟫es a
-  The blockage gives rise to back-up of saliva⟪ behind⟫ the stone
-  to thrive due to the abundant supply of cheap timber⟪ paired⟫ with relatively
-  disorders - Alzheimer’s disease and Parkinson’s disease -⟪ stem⟫ from the
-  particular plant they are on. These caterpillars⟪ tend⟫ to be
-  terrestrial. Lilies grow from fleshy bulbs⟪ comprised⟫ of overlapping

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  DL, 36-year old Jamey⟦ Carroll⟧  →   emphasis on defense, the Dodgers⟪ appear⟫ to  (0.20, h0)
-  all-climate type paint to stop drib⟦bles⟧  →   to oblige snowflakes⟪ inside⟫ your  (0.63, h0)
-  tissue.⏎⏎Skull fracture⏎⏎A skull⟦ fracture⟧  →  ⏎⏎A contusion or concussion⟪ occurs⟫ when  (0.34, h0)
-  of overlapping scales, and some develop underground⟦ stems⟧  →   grow from fleshy bulbs⟪ comprised⟫ of  (0.49, h0)
-  of a newly created block. The second⟦ method⟧  →  Block(). The first method in⟪ invoked⟫ when  (0.88, h0)
-  creation itself assigns secondary status to woman and⟦ she⟧  →  The Biblical story of creation itself⟪ assigns⟫ secondary  (0.51, h0)

### L14 kv1

#### L14 kv1 c116 (head h3) — work 0.033, rate 0.499 | cos(k, init)=0.51, cos(q, init)=0.49, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`: ３ ·  ## · ９ · ５ · ８ · ２ · １ · :\\\\  *(init: """\r\n\r\n · ")\r\n\r\n · "\n\n\n · ')\r\n\r\n · }\n\n\n)*
- `key S_z`: ３ · ２ · :\\\\ ·  ## · ８ · ６ · ９ · ５  *(init:  :: ·  <- ·  //\n\n · #\n\n · ###\n\n)*
- `key R`: ️ · /= · /- · lator · ¦ · es · /OR · ENAME  *(init:  - ·  lieu · )\n ·  Locale · tm)*
- `key R_z`: lator ·  ? · ominated · ENAME · prime ·  (?, · quia · cape  *(init:  - ·  indexed · $\n · )\n ·  Locale)*
- `query S`:  ppl ·  stuff ·  alot ·  everybody ·  HUGE ·  yeah ·  addict ·  daddy  *(init:  Electro ·  Intro ·  Outlet ·  EURO ·  OpenGL)*
- `query S_z`:  tamil ·  pcs · .person ·  html · \thtml ·  tostring ·  查询 ·  outfile  *(init:  STEP · ROOT ·  Electro ·  Outlet · VOICE)*
- `query R`: ¦ ·  <> · .. ·  --> ·  . ·  [] · â · Ã  *(init:  - ·  :: ·  -\n ·  : ·  {{)*
- `query R_z`:  <> ·  --> · .. ·  . ·  [] · ¦ ·  .. · ??  *(init:  - ·  :: ·  : ·  -\n ·  {{)*

**Top keys:**

- 141.jpg⏎Actias luna female sjh⟪.JPG⟫⏎Scient
-  grandfather’s only child’s sons is related to me⟪?⏎⏎⏎⏎⏎⏎⟫A and
-  that were generated by the profiler. serverThreads40⟪.html⟫ captures the
- : In CSP magazine earlier this year [CSP⟪—⟫April '
-  far more lax with their standards. Whatâ€™⟪'⟫ great is
- 's exhausting and a little disappointing.⏎⏎  • Melissa⟪ ♥⟫ Dog Lover
-  net income would soar and increase more than 400⟪ %⟫ from $
-  just because that's the days I took clomid⟪ :)⟫ good luck

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  packets, if each packet weighs 1⟦kg⟧  →  age is still there) ?⟪⏎⏎⏎⏎⏎⏎⏎⟫A  (0.24, h3)
- .⏎⏎  • Melissa ♥ Dog Lover ♥⟦ Martin⟧  →   little disappointing.⏎⏎  • Melissa⟪ ♥⟫ Dog  (0.88, h3)
- avāda · Mahāyā⟦na⟧  →  ⏎Nirvāna⟪ ·⟫ Three  (0.63, h3)
-  (Less Vocal)⏎  10.⟦ Shin⟧  →  )⏎  5. Shin⟪•⟫Se  (0.98, h3)
- pakaccountants.com/what-is-back⟦casting⟧  →  -tricks/backward-forecast⟪ http⟫://  (0.78, h3)
-  is part of the underbelly of⟦ LinkedIn⟧  →   likely to endorse others. There⟪â⟫€™  (0.95, h3)

#### L14 kv1 c71 (head h2) — work 0.026, rate 0.496 | cos(k, init)=0.50, cos(q, init)=0.71, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`: １ · =\\ · -\\ · ₁ · ‑ · ِ · \\/ · Е  *(init: :The · —the · \tthe · -The · \tThe)*
- `key S_z`: \\/ · =\\ · -\\ · １ · >\\ · :\\\\ · ２ · ё  *(init: \tthe · :The · -The · \tThe · —the)*
- `key R`: \xa0 · \xa0\xa0 ·  \xa0 · ses · \x1f · \xa0\xa0\xa0 ·  ,- · ,**  *(init:  ** · \\_ ·  same · \x08 · ]**)*
- `key R_z`: \x1f · \x1e · \t · ,** ·  \xa0 · \xadt · \x08 · :**  *(init: \x08 ·  ** · Bounds · \\_ · \\-)*
- `query S`: ,— · 】【 · ~/ · –– · ； · 报 · == · −  *(init: 】 · writers · !!!\n · ”— · ；)*
- `query S_z`: ]- · \\/ · ； · Nich · )-( · >[ · ~/ · ==  *(init: 】 · ermen · writers · ammen · *_)*
- `query R`: \xa0 · \\_ · Â · \xa0\xa0 · &nbsp · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · “ · \xad  *(init: Both · \xa0\n · \xa0\xa0 · Ex · Sup)*
- `query R_z`: Thus · For · By · Th · Ex · At · \\_ · If  *(init: Here · Both · Im · Ex · Bo)*

**Top keys:**

-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  would be easy to promise a solution to that in⟪ the⟫ context of
-  was ringing right inside my head. Being greeted in⟪ the⟫ morning by
- , 13(3), 520.⏎⏎To⟪ the⟫ Editor:
- , the view that she is accustomed to seeing in⟪ the⟫ mirror.
-  the beginning of ⏎      time. The mentioning of⟪ the⟫ command sends
-  can be really useful).⏎⏎I come to talk about⟪ the⟫ passive generation

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- SHIPS it. We know he has⟦ a⟧  →   down their spines. They⟪ ⏎⟫       (0.23, h3)
-  biomedical applications.⏎⏎In the News⟦⏎⏎⟧  →   biomedical applications.⏎⏎In⟪ the⟫ News  (0.57, h2)
-  more lax with their standards. Whatâ⟦€™⟧  →   to endorse others. Thereâ⟪€™⟫s  (0.40, h3)
-  prompt medical care for any specific health issues⟦.⏎⏎⟧  →   BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values  (0.57, h2)
- , 13(3), 520⟦.⏎⏎⟧  →   This Article⏎⏎⏎Highlight and copy⟪ the⟫ desired  (0.99, h2)
-  approach could sell similar products at lower prices⟦.⏎⏎⟧  →   Paper Sonora, Mexico was⟪ the⟫ ideal  (0.87, h2)

#### L14 kv1 c48 (head h3) — work 0.026, rate 0.501 | cos(k, init)=0.41, cos(q, init)=0.45, cos(k, q)=+0.32

**Lens reads (trained; init in parentheses):**

- `key S`: #### · \t\t    · '\r\n\r\n ·  />\n\n ·  ..\n\n ·  ...\n\n ·  ## ·  ###  *(init:  ## ·  🙂\n\n · ８ ·  şi ·  🙂)*
- `key S_z`: #### · \t\t    ·  ### ·  ...\n\n ·  />\n\n ·  .\n\n ·                   ·  ^  *(init:  ## ·  🙂 ·  şi · ・・・ · ®,)*
- `key R`:  \u200b\u200b · ached · ------\n · ......\n\n ·  ..\n\n · uras ·  .\n\n ·  ...\n\n  *(init:  \u200b\u200b · /= · /OR · alloc · cape)*
- `key R_z`: ached · ------\n ·  \u200b\u200b · eger · Moreover · /.\n\n ·  '\n\n ·  ..\n\n  *(init:  \u200b\u200b · alloc · ök · scar · **)*
- `query S`:  hopefully ·  supposedly ·  mainly ·  understandably ·  abound ·  largely ·  basically ·  mostly  *(init:  freaking ·  abound ·  supposedly ·  basically ·  hopefully)*
- `query S_z`:  seulement ·  link ·  relating ·  linking ·  clicking ·  respons ·  attachments ·  mapa  *(init:  admittedly ·  angst ·  lately ·  caveat ·  frankly)*
- `query R`: ...\n\n\n ·  […]\n\n ·  ...\n\n ·  ...\n · \n\n\n ·  …\n\n · ...\n\n ·  [...]\n\n  *(init: … · ...\n\n ·  [...]\n\n · …\n\n ·  […]\n\n)*
- `query R_z`:  […]\n\n ·  ...\n\n · ...\n\n\n ·  ...\n ·  …\n\n · \n\n\n ·  [...]\n\n · ...\n\n  *(init: … ·  [...]\n\n · ...\n\n · …\n\n ·  […]\n\n)*

**Top keys:**

-  together, so don't let this article discourage you⟪!⏎⏎⟫So You
- ) and the Egypt-Israel Peace Treaty (1979⟪).⏎⏎⟫    During
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- oitenshi⏎⏎« Prev Chapter ¦ Main Page⟪⏎⏎⟫Chapter 
-  sense to incorporate price intelligence from 1 month ago⟪.⏎⟫  •
-  Canadians owe their “liberty” to the military⟪.⏎⏎⟫Since the
-  in 2018, after the Dutch government gave⟪.A⟫ brief guide

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  1948, American President Harry S⟦.⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.68, h3)
-  they work in pretty much an identical manner⟦.⏎⟧  →   reactions⏎⏎comments (7)⏎⏎⟪ ⟫ •  (0.47, h3)
- amens characteristic of a lily flower⟦.⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.48, h3)
-  library, which has some features missing in⟦ php⟧  →  , then follow the below steps⟪.⏎⏎⟫You  (0.16, h2)
- 04-16 23:17⏎⏎⏎⟦ ⟧  →  The Fiery Cross Reviews⏎⏎⟪ ⟫ •  (0.49, h3)
- , a doctor's examination will be normal⟦ apart⟧  →   exercise may help to prevent headaches⟪.⏎⟫It  (0.79, h3)

#### L14 kv1 c85 (head h2) — work 0.025, rate 0.431 | cos(k, init)=0.47, cos(q, init)=0.74, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  haha ·  gotta ·  aka ·  ppl ·  kinda ·  oft ·  deem ·  amidst  *(init: /p · "P · "S · (p · -P)*
- `key S_z`: +self · Xd · ¦m · /U · "M · +s · Cc · :g  *(init:  #: · .pred · -can ·  pseud · Cc)*
- `key R`: \xa0 ·  be · -be ·  solve ·  reach · \u200b\n\n · ':\n\n · ij  *(init:  be · eter ·  _) · ula · ORB)*
- `key R_z`:  be ·  solve ·  reach · ':\n\n · -be ·  accommodate · ij · =\n\n  *(init:  be · eter · _) ·  _) · )}\n\n)*
- `query S`:  cock ·  arch ·  ast ·  harsh ·  fore ·  wrest ·  hind ·  hence  *(init:  cock ·  arch · -grand ·  pig ·  ham)*
- `query S_z`: /con ·  hus ·  arch · -grand ·  Hyp ·  ast ·  jou ·  lors  *(init: -grand ·  arch ·  chem ·  wh ·  sag)*
- `query R`: am · op · ol · ur · or · an · ro · en  *(init: um · ol · ud · im · lo)*
- `query R_z`: am · ur · um · up · ol · ro · op · en  *(init: um · ow · ol · ish · im)*

**Top keys:**

- ,183 to $218,202. This possibility⟪ could⟫ regain Guill
- , wild-caught fish. While fish farming can⟪ absolutely⟫ be sustainable
-  central means by which totalitarian regimes control their populace.⏎⏎⟪To⟫ do this
-  a decentralization of such volume through blockchain technology.⏎⏎⟪To⟫ see,
-  of your company.⏎⏎1. Differing expectations⟪ can⟫ cause conflict
-  restaurant owner that the risk of illness is small,⟪ can⟫ be a
-  AM⏎⏎Winter in Mumbai is something to celebrate.⟪ To⟫ savour
-  and clean water. I have visited Haiti four times⟪ to⟫ research clean

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and never will be.⏎⏎From here H⟦ux⟧  →   his time, Adolf Hitler,⟪ to⟫ explore  (0.36, h2)
- -effects such as stomach problems, and par⟦acet⟧  →   posture, and exercise may help⟪ to⟫ prevent  (0.45, h2)
-  of Guillermo’s distributors. One of⟦ Guill⟧  →   for Guillermo’s Furniture Store⟪ to⟫ regain  (0.10, h2)
-  separate and live independently after that. These⟦ cater⟧  →   about five days to a week⟪ to⟫ complete  (0.19, h2)
-  salmonella bacteria. The odds of getting⟦ salmon⟧  →   risk of illness is small,⟪ can⟫ be  (0.19, h2)
-  now." Essentially, He was telling Nic⟦odem⟧  →   words of Jesus are often used⟪ to⟫ suggest  (0.18, h2)

### L14 kv2

#### L14 kv2 c103 (head h5) — work 0.028, rate 0.513 | cos(k, init)=0.52, cos(q, init)=0.44, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  minimum ·  maximum ·  partial ·  Minimum · minimum · Advanced ·  Modern ·  minimal  *(init:  outstanding · Different · _FAR ·  difficult ·  additional)*
- `key S_z`: _HIGH · .Simple · .extra ·  minimum · Partial · \tclear ·  partial · final  *(init:  Similar ·  highest · _different ·  Highest · Different)*
- `key R`: mente · most ·  enough · ebin · ly · ely · ness · LY  *(init: ly · mente · LY · ness · ities)*
- `key R_z`: mente · most · ebin · Enough ·  enough · -hearted · ely · -minded  *(init: mente · ly · LY · ness · ities)*
- `query S`:  basically ·  kinda ·  Being ·  freaking ·  stuff ·  whatsoever ·  HUGE ·  somehow  *(init: !!\n\n ·  :\r\n ·  :\n · )\r\n\r\n · ..\n)*
- `query S_z`: MOVED ·  Begins ·  classname ·  parce ·  Enough ·  removes ·  tablename ·  masih  *(init: ===========\n · Lie · mode · _MACHINE · mask)*
- `query R`:  practically ·  directly ·  initially ·  literally ·  basically ·  obviously ·  prior ·  probably  *(init:  beside ·  shortly ·  Shortly ·  sometime ·  DIFF)*
- `query R_z`:  directly ·  practically ·  obviously ·  initially ·  probably ·  literally ·  prior ·  basically  *(init:  shortly ·  beside ·  Shortly ·  sometime ·  obviously)*

**Top keys:**

-  what He's doing in the here and now."⟪ Essentially⟫, He
-  is too high and it is not worth it,⟪ simply⟫ to make
-  that I have more learning to do but on a⟪ basic⟫ level,
- us will take something different to you. Precis⟪ely⟫ what is
-  book dynamics?⏎⏎When you answer those question you should⟪ most⟫ likely have
-  mind this is not a linear or quick process.⟪ More⟫ importantly,
-  try to touch everything they possibly can, but the⟪ further⟫ they spread
- , and video SEO techniques aren't obvious to the⟪ average⟫ Joe uploading

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  feelings of responsibility for her sibling and a⟦ long⟧  →   responsibility for her sibling and a⟪ long⟫-distance  (0.95, h4)
- ences of, crime. Indeed, a⟦ long⟧  →  , crime. Indeed, a⟪ long⟫-established  (0.93, h4)
-  or concentrating. It can have can have⟦ long⟧  →  . It can have can have⟪ long⟫ term  (0.92, h4)
-  unlikely you would die from it. The⟦ general⟧  →   would die from it. The⟪ general⟫ consensus  (0.77, h4)
-  obsessive concern with the future. This means⟦ that⟧  →  ification in this context is that⟪ normally⟫ our  (0.45, h5)
-  accessing the afterlife. But it's⟦ clear⟧  →   afterlife. But it's⟪ clear⟫ from  (0.55, h4)

#### L14 kv2 c95 (head h5) — work 0.017, rate 0.497 | cos(k, init)=0.46, cos(q, init)=0.47, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`:  mild ·  maximum ·  Mild ·  partial · High ·  deep ·  minimum ·  maximal  *(init:  tremendous ·  vehement ·  mild ·  massive ·  hardcoded)*
- `key S_z`: .partial · .Simple · .fast · Partial · Secondary ·  partial · secondary ·  Secondary  *(init:  maximal · -simple ·  decent · minimal · _simple)*
- `key R`: (er · gest · ening · fur · most · fy · NESS · houette  *(init: ebin · bies · UNS · mo · fax)*
- `key R_z`: ening · fur · (er · fy · gest · ened · Again · houette  *(init: mo · urlencode · bies · fax ·  skip)*
- `query S`:  freaking ·  looming ·  rampant ·  perpetual ·  glorious ·  downright ·  petty ·  murky  *(init:  rampant ·  freaking ·  abound ·  largely ·  squarely)*
- `query S_z`:  permanent ·  unlimited ·  Permanent · permanent ·  infinite ·  imperial ·  perpetual ·  permanently  *(init:  rampant ·  mediocre ·  blatant ·  simplistic ·  tremendous)*
- `query R`:  elder ·  Best ·  Fine ·  ultra · finalize ·  Tall ·  Ultra ·  Fuller  *(init:  unknow · consts ·  suck ·  peak ·  practically)*
- `query R_z`:  elder ·  Tall ·  Fuller · finalize ·  Best ·  Lastly ·  Later ·  ultra  *(init:  unknow · consts ·  peak ·  →\n\n ·  suck)*

**Top keys:**

-  the article. I definitely do think solar energy and⟪ tiny⟫ houses go
- ! Go! Here We Go! Rock Lee (⟪Less⟫ Vocal)⏎
-  the only one truly enjoyable. It is also the⟪ shortest⟫ of all
- 2) and the impracticality and expense of⟪ better⟫ performing technologies
-  school students.⏎⏎Students who complete the new Canadian Army⟪ Primary⟫ Reserve Co
-  current times and the companies direct costs would decrease significantly⟪.⏎⏎⟫Overall,
- edit: I failed you, I’m sorry)⏎⟪Short⟫ note:
-  him. But they are mourning his loss of "⟪free⟫ speech."⏎⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- )⏎  9. Stardust Light⟦ (⟧  →   Wakatte Kurenai (⟪Less⟫ Vocal  (0.39, h5)
-  machine you want to remote into.⏎⏎An⟦ even⟧  →   were on the network.⏎⏎A⟪ less⟫ secure  (0.78, h5)
-  be so mature where as later would be⟦ more⟧  →   but they won't be so⟪ mature⟫ where  (0.71, h5)
-  discourage you!⏎⏎So You Think You Want⟦ A⟧  →   definitely do think solar energy and⟪ tiny⟫ houses  (0.50, h5)
- You are very active Higher You are inactive⟦ Lower⟧  →   very active Higher You are inactive⟪ Lower⟫  (0.29, h5)
-  Sidney Crosby is Avril Lavigne?⟦ Short⟧  →   is Avril Lavigne?⟪ Short⟫ answer  (0.56, h4)

#### L14 kv2 c100 (head h5) — work 0.015, rate 0.426 | cos(k, init)=0.43, cos(q, init)=0.42, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  fascist ·  psychedelic ·  bigot ·  stadium ·  Swagger ·  Turbo ·  buffalo ·  jihadist  *(init: \ttotal ·  Lowell ·  mild ·  Mild ·  Old)*
- `key S_z`:  Sharia · Stripe ·  fascist ·  Buffalo ·  buffalo · Serializer ·  Polymer ·  polygon  *(init: .single ·  Lowell · \ttotal · /local ·  contiene)*
- `key R`: ankind ·  ® · -related · ´s · cir · walker · JS · \u200b\n\n  *(init:  ® · things · _atts · ankind ·  minded)*
- `key R_z`:  ® · -related · JS · ankind · ´s · ovo · bear · OTHER  *(init: things ·  ® · _atts · ahoma ·  please)*
- `query S`:  freaking ·  rampant ·  downright ·  mainstream ·  largely ·  wholly ·  hopefully ·  squarely  *(init:  MANY ·  sadly ·  HUGE ·  stuff ·  unfortunately)*
- `query S_z`:  founded ·  compromised ·  reopen ·  Qualified ·  standalone ·  genuine · andoned ·  Homemade  *(init: !!!!!!!! ·  WRONG ·  done ·  changer ·  ftp)*
- `query R`:  […]\n\n ·  …. · иг · ather ·  the · _align · rek · Г  *(init:  Huge · omers · ———— · ently ·  Best)*
- `query R_z`:  the · ather · иг ·  …. · rek ·  Aster · ran · Som  *(init:  Huge · omers ·  batches ·  Old · ently)*

**Top keys:**

- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
-  song that IS tied to the series and is about⟪ Rock⟫ Lee (
-  primates and rabbits have suggested the feasibility of an⟪ Binary⟫ trading brokers
-  had originally been used by other compilers, aside from⟪ QB⟫. It
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
-  thats great, otherwise it looks comical - and⟪ II⟫4 is
-  the replicas. The media itself is in bed with⟪ Leaf⟫ organization,
- ⏎⏎Last quarter I pointed out the biggest difference between⟪ EA⟫ and Activ

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  bodies."⏎⏎Yeah, they certainly won't⟦ mourn⟧  →   one is going to mourn Donald⟪ Sterling⟫'s  (0.44, h5)
-  of Duty is a perennial beast, and⟦ Sky⟧  →   is a perennial beast, and⟪ Sky⟫landers  (0.40, h4)
- . It's never occurred to me to⟦ search⟧  →   content.⏎⏎"People don't search⟪ Youtube⟫ for  (0.34, h5)
- ,177-189 7 Plcare⟦lla⟧  →  10⏎Minimum option price⏎⏎⟪How⟫ does  (0.30, h5)
-  this decision?⏎⏎The Realities of Living⟦ in⟧  →   definitely do think solar energy and⟪ tiny⟫ houses  (0.35, h5)
-  I know. Everyone is living together at⟦ Fraser⟧  →  . Everyone is living together at⟪ Fraser⟫'s  (0.82, h4)

#### L14 kv2 c5 (head h5) — work 0.014, rate 0.500 | cos(k, init)=0.40, cos(q, init)=0.53, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`: })\n\n\n · ')\n\n\n · "\n\n\n · ");\n\n\n · ')\n\n\n\n · ")\n\n\n · )\n\n\n · '))\n\n\n  *(init: La · Pr · Le ·  Franklin · """\n\n\n)*
- `key S_z`: PORT · _runner · ');\n\n\n · ");\n\n\n · _DISTANCE · _SECURE · ')\n\n\n · .COL  *(init: リ · Lisa · Restricted ·  Franklin ·  Lisa)*
- `key R`: /high · -looking · /non ·  (> ·  and ·  but ·  yet ·  vs  *(init: ening · -than · (er · ened · /fast)*
- `key R_z`: -looking · /non ·  (> · /high ·  but ·  and · -than · /fast  *(init: (er · ening · ened · -than · /fast)*
- `query S`:  mostly ·  supposedly ·  abound ·  downright ·  hopefully ·  owns ·  somehow ·  looming  *(init:  somehow ·  abound ·  overly ·  supposedly ·  looming)*
- `query S_z`:  是否 ·  stays ·  assumes ·  stayed ·  sempre ·  assuming ·  avoids ·  fits  *(init: .pack ·  lasted · .ensure ·  beating ·  kept)*
- `query R`:  successful ·  powerful ·  strong ·  large ·  efficient ·  costly ·  rigorous ·  meaningful  *(init: larg ·  richer ·  larger ·  very ·  more)*
- `query R_z`:  meaningful ·  successful ·  respectable ·  rigorous ·  large ·  strong ·  efficient ·  powerful  *(init:  very ·  more · larg ·  larger ·  richer)*

**Top keys:**

-  the Summer, I really keep my intake to the⟪ strict⟫ minimum to
-  quite a number of endorsements. My profile is very⟪ text⟫ heavy,
- , mainly chairs and tables, which would sell at⟪ premium⟫ prices.
-  John, who enthusiastically launched into a conversation about the⟪ harsh⟫ winter and
-  only flourished, but were also given a more⟪ formal⟫ and concrete
- . I just want to check whether the book contains⟪ proper⟫ references for
-  then be; eating raw eggs does not expose a⟪ normal⟫ healthy person
- 2) and the impracticality and expense of⟪ better⟫ performing technologies

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  number of endorsements. My profile is very⟦ text⟧  →   endorsements. My profile is very⟪ text⟫ heavy  (0.94, h4)
-  you want to remote into.⏎⏎An even⟦ less⟧  →   to remote into.⏎⏎An even⟪ less⟫ secure  (0.38, h5)
- , I really keep my intake to the⟦ strict⟧  →   really keep my intake to the⟪ strict⟫ minimum  (0.84, h4)
- . On the surface, it sounds complex⟦ and⟧  →   On the surface, it sounds⟪ complex⟫ and  (0.88, h4)
- , but were also given a more formal⟦ and⟧  →   but were also given a more⟪ formal⟫ and  (0.31, h4)
-  just would need to purchase to make it⟦ appear⟧  →  ’s assistance to have it look⟪ decent⟫ once  (0.74, h5)

### L14 kv3

#### L14 kv3 c34 (head h7) — work 0.036, rate 0.488 | cos(k, init)=0.41, cos(q, init)=0.45, cos(k, q)=+0.37

**Lens reads (trained; init in parentheses):**

- `key S`: Tau ·  psycopg · Ak · Titan · Georgia ·  pylab · /grpc · .BigInteger  *(init: Taylor ·  Taylor · 473 ·  Tart ·  Tah)*
- `key S_z`:  psycopg · romium · .Binary · /grpc · =wx ·  pylab · (klass · .validators  *(init:  Taylor · Taylor ·  Tah ·  Tart ·  Tate)*
- `key R`:  ® · rib · -like · -type · ian ·  sendData · IOS · sticks  *(init: apon · lock · ь · ahren · orage)*
- `key R_z`:  sendData ·  ® · mentions · -like · IOS · sticks · seealso · rib  *(init: lock · apon · ahren · LOCK · ).\n\n\n\n)*
- `query S`:  freaking ·  pouvoir ·  funky ·  illegal ·  melee ·  Ebola ·  supreme ·  flare  *(init:  abound ·  freaking ·  hopefully ·  looming ·  hugely)*
- `query S_z`: keley ·  apache ·  Berkeley · Nike ·  pacman ·  Purple ·  telecom ·  purple  *(init:  oppression ·  bondage ·  clickable ·  Occupy ·  Pearce)*
- `query R`:  ..."\n · (-- · ajaran ·  anti ·  pol ·  mult · abilit ·  multi  *(init:  taxes · artin · Globals · theorem ·  Taxes)*
- `query R_z`: (-- ·  ..."\n · ajaran ·  anti · abilit · ":{\n · ()"\n ·  plurality  *(init:  taxes · artin · Globals ·  Taxes · tax)*

**Top keys:**

- , anti-viral drugs⏎Platelets deficient in⟪ MA⟫O (
- 8, heavily armed soldiers from the Task Force with⟪ Chin⟫ook helicopters
-  as pulsed-field gel electrophoresis (⟪PF⟫GE)
-  large stones are first broken into smaller pieces by laser⟪ lith⟫otri
-  and "guru" or the dreaded "n⟪inja⟫." In
-  on public health. 4. Raises fish on⟪ pel⟫leted feed
-  weeks alone, Tru Def made his debut at⟪ SX⟫SW with
-  well, for examle, microsoft outlook, Mozilla⟪ Thunder⟫bird,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  forceps, basket snares,⟦ balloon⟧  →  , basket snares,⟪ balloon⟫ dil  (0.63, h6)
- Interferon, amantadine⟦,⟧  →  rolactin excess⏎D⟪ial⟫ysis  (0.09, h6)
- able, shi, and in the⟦ case⟧  →  shi-gnas) and the⟪ Sans⟫krit  (0.34, h7)
-  released at the start of the menstrual cycle⟦;⟧  →  imulating hormone) followed by⟪ LH⟫ (  (0.76, h7)
-  3. Employs hormones, antibiotics⟦ and⟧  →  3. Employs hormones,⟪ antibiotics⟫ and  (0.54, h6)
- . Sequential use of multiple methods (such⟦ as⟧  →   gel electrophoresis (⟪PF⟫GE  (0.45, h6)

#### L14 kv3 c53 (head h7) — work 0.032, rate 0.434 | cos(k, init)=0.64, cos(q, init)=0.77, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`:  Zak ·  Wol ·  Zack ·  Jensen ·  Sofia · Ak ·  Wolfe ·  Zhou  *(init: "\n\n\n · ")\n\n\n · ')\n\n\n · '))\n\n\n · ");\n\n\n)*
- `key S_z`:  Zhou ·  Zak ·  zak ·  Zuk ·  Kaplan ·  Kra ·  Jensen ·  Berkshire  *(init:  Graham ·  Kra · Mr ·  Rub ·  David)*
- `key R`: \\_ · odon · —who ·  [= ·  \\$ · ´s · ár · -même  *(init: enda · iten ·  Bones · ermann · kur)*
- `key R_z`:  [= · bob · —who · ár · -Man ·  baker · odon · ':{'  *(init:  Bones · enda · bob · mont · iten)*
- `query S`:  squarely ·  Ironically ·  freaking ·  looming ·  badass ·  arguably ·  petty ·  abound  *(init:  Jonathan · Jonathan ·  Stuart · Scott ·  Toby)*
- `query S_z`:  Casa ·  Kane ·  Walt ·  Rupert ·  Otto ·  Coach ·  Papa ·  Peach  *(init: Jonathan ·  Theo ·  Jonathan ·  Stuart ·  Nathan)*
- `query R`:  Chef · ery ·  Lic ·  dad · chef ·  ® ·  Obama · mage  *(init:  Mr ·  Professor ·  physicists · führ ·  ®)*
- `query R_z`:  Chef · ery ·  Lic ·  Lawrence · chef ·  Obama ·  Davies ·  Silva  *(init:  Professor ·  Gregory ·  Mr ·  Farrell · führ)*

**Top keys:**

- expecting newbies to trample over.⏎    ⟪ Zack⟫', when
-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This
- , Senior Editor/Tobacco, CSP⏎⏎Jim⟪ Fisher⟫ (C
- orsement For LinkedIn's Endorsements⏎⏎David⟪ Berk⟫owitz is
-  it's about who plays hard and applies themselves,"⟪ Jed⟫norow
-  similar title.smoke⏎⏎Predator of Flame⏎⏎⟪Laura⟫ awoke
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  is to browse people's profiles. Consider⟦ Todd⟧  →   as much by Business Editor Todd⟪ Wass⟫erman  (0.63, h7)
-  more sophisticated menus, toys, etc.⟦,"⟧  →   plays hard and applies themselves,"⟪ Jed⟫nor  (0.77, h6)
- "People don't search Youtube for veteran info⟦,"⟧  →   changed their layout again," said⟪ Carey⟫.  (0.36, h6)
- 't pick just one. Anything by Kas⟦ie⟧  →   point of view, Kasie⟪ West⟫ because  (0.91, h7)
-  And last week, the Conservative government,⟦ which⟧  →  peacekeepers.” Now Prime Minister⟪ Harper⟫ describes  (0.77, h7)
-  chase their own. ⏎⏎Recently,⟦ Trev⟧  →  . Tru Def and Trev⟪oy⟫ Pointer  (0.78, h7)

#### L14 kv3 c89 (head h6) — work 0.018, rate 0.522 | cos(k, init)=0.58, cos(q, init)=0.61, cos(k, q)=+0.59

**Lens reads (trained; init in parentheses):**

- `key S`:  digestive ·  environmental ·  cybersecurity ·  diagnostic ·  socioeconomic ·  digital ·  Environmental · Environmental  *(init:  institutions ·  Government · Government ·  Governments ·  governments)*
- `key S_z`:  digestive · Digital ·  biological · Financial · digital · Spatial · igital · financial  *(init: Government ·  Governments ·  toll ·  Government · -government)*
- `key R`: ability · ual · abilidad ·  practices ·  stuff · /social ·  component ·  Practices  *(init: related · -related · /social · /body · particularly)*
- `key R_z`:  component ·  practices · ability · abilidad · ual ·  котор ·  perceived · /social  *(init: particularly · /social ·  broadly · /music · related)*
- `query S`:  financially ·  cleanly ·  worldly ·  digitally ·  visibly ·  peripheral ·  largely ·  heavily  *(init:  grocery ·  financially · -health ·  financial ·  health)*
- `query S_z`: _normalize · .distance ·  digestive · ickest ·  financial ·  digestion ·  multipart ·  sexually  *(init:  mortality ·  financial · -health ·  health · insurance)*
- `query R`:  physical ·  taxation ·  microbi ·  aesthetics ·  Guth · physical ·  mechanical ·  PHYS  *(init:  taxation · .gov ·  GI · GI · insurance)*
- `query R_z`:  taxation ·  microbi ·  Guth ·  aesthetics ·  physical ·  DPI ·  mechanical ·  tax  *(init: uib ·  PHYS ·  SUS · 相关 ·  GI)*

**Top keys:**

-  al. raise important issues regarding molecular profiling as an⟪ epidemi⟫ologic tool
-  through education, environmental restoration, sustainable agriculture, reliable⟪ infrastructure⟫, consistent
-  chills and non-productive cough. Attention to⟪ lifestyle⟫ factors such
-  As enterprises move forward, they would continue to prioritize⟪ cybersecurity⟫ and data
-  bodies, which in turn generated practical arrangements in both⟪ military⟫ and civilian
- UR to discuss their response to this threat to their⟪ security⟫.⏎⏎Military
-  of Crimes Against Tourists⏎⏎This guide addresses tourist⟪ crime⟫, beginning
-  into complexes, get modified and eliminated. By observing⟪ dynamics⟫ of proteins

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  which in turn generated practical arrangements in both⟦ military⟧  →   turn generated practical arrangements in both⟪ military⟫ and  (0.72, h6)
-  healthy citizens, business development, freedom of⟦ movement⟧  →  , business development, freedom of⟪ movement⟫,  (0.76, h6)
-  they would continue to prioritize cybersecurity and data⟦ privacy⟧  →   continue to prioritize cybersecurity and data⟪ privacy⟫.⏎⏎  (0.45, h6)
- High density environments Their person- al and⟦ social⟧  →   environments Their person- al and⟪ social⟫ consequences  (0.70, h6)
-  fatigue, lethargy, deteriorated⟦ hygiene⟧  →   lethargy, deteriorated⟪ hygiene⟫ emotional  (0.88, h6)
-  so I can't really comment on the⟦ security⟧  →   can't really comment on the⟪ security⟫ aspect  (0.82, h6)

#### L14 kv3 c115 (head h7) — work 0.016, rate 0.471 | cos(k, init)=0.77, cos(q, init)=0.79, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`:  nurt ·  safeguard ·  preempt ·  sculpt ·  showcased ·  evoke ·  sharpen ·  triggers  *(init:  promise · execute · Push · Hold · Share)*
- `key S_z`:  nurt ·  recruits ·  merges ·  resurrect ·  recruit ·  recruited ·  postpon ·  recalls  *(init:  taught ·  Expand ·  promise ·  Laugh · Depart)*
- `key R`: /re · /remove · /release · /rec · ability · /rem ·  either · ingly  *(init: /remove ·  either · /dis · /re · /use)*
- `key R_z`: /re · /remove · /rec · /release · /rem · /upload · ability · /play  *(init: /remove ·  either · /re · /update · /use)*
- `query S`:  therefore ·  thereby ·  willingly ·  everybody ·  purposely ·  unanimously ·  inevitably ·  nevertheless  *(init: ]')\n · '))\n\n\n · avi · ')] · ени)*
- `query S_z`:  volunt · .bean ·  viet ·  Wheeler · 所 ·  menc ·  saya ·  été  *(init: EDITOR · _ele · bole ·  ValueError · ODULE)*
- `query R`:  reap ·  incub ·  раз ·  dereg ·  assim ·  priorit ·  rer ·  reb  *(init:  reap ·  reint ·  extrapol ·  priorit ·  re)*
- `query R_z`:  reap ·  раз ·  assim ·  rer ·  priorit ·  incub ·  actually ·  reb  *(init:  reap ·  actually ·  priorit ·  extrapol ·  reint)*

**Top keys:**

-  previous American policy on arms supplies was reversed with the⟪ lifting⟫ of the
- ell Brothers Studios, LLC is pleased to announce the⟪ launch⟫ of their
- , to explore the role modern communication plays in the⟪ spread⟫ of propaganda
-  story and got to talk to John, who enthusiastically⟪ launched⟫ into a
-  little leprachaunish, Kuldip⟪ launched⟫ into J
-  a somewhat more active LinkedIn user and have in turn⟪ racked⟫ up quite
-  collective success. Their mission is to inspire others to⟪ chase⟫ their dreams
- omid; Soya Isoflavones work by⟪ trick⟫ing your

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ; thanks to modern methods of communication,⟦ it⟧  →  aker, eighty million people were⟪ deprived⟫ of  (0.29, h7)
-  they simply wouldn't endure what you have⟦ to⟧  →   growing, they simply wouldn't⟪ endure⟫ what  (0.63, h7)
-  as probably the most ideal choice where you⟦ can⟧  →   for certain stores where you can⟪ track⟫ down  (0.60, h7)
-  any popular books you refuse to read?⏎⟦I⟧  →   Are there any popular books you⟪ refuse⟫ to  (0.45, h7)
-  or vise versa. Here's what⟦ I⟧  →   don't know if what I⟪ listened⟫ to  (0.64, h7)
-  this could give her precious time. So⟦ she⟧  →   instead of standing up, to⟪ crawl⟫ underneath  (0.51, h7)

### L14 kv4

#### L14 kv4 c112 (head h8) — work 0.020, rate 0.442 | cos(k, init)=0.61, cos(q, init)=0.59, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`:  Elastic ·  Thermal ·  Ceramic ·  Adaptive · Ak ·  adaptive ·  Electro ·  Poly  *(init: )))))\n ·  Cocoa ·  Cognitive ·  SCSI · Diamond)*
- `key S_z`:  Poly · Poly ·  Elastic · (poly ·  Thermal · Social ·  Plastic · Micro  *(init:  Cocoa ·  Rotary ·  KERNEL ·  SCSI · ocoa)*
- `key R`: -only · -level · _only · ware · Only · ische · mont · craft  *(init:  Topics · iosity · agra · -mediated · snap)*
- `key R_z`: -only · -level · _only · ividad · ische · Only · -as · idade  *(init:  Topics · iosity · agra ·  nihil · snap)*
- `query S`:  freaking ·  hopefully ·  badass ·  somehow ·  abound ·  HUGE ·  thankfully ·  burgeoning  *(init:  imminent ·  activism ·  eclectic ·  emerging ·  transformative)*
- `query S_z`:  Panasonic ·  Shaman ·  redux · learner ·  Qual ·  firefox · Qual ·  sudoku  *(init:  congratulations ·  consultation ·  demolition ·  Conrad ·  celebrations)*
- `query R`:  these · 算 · bett · enheim ·  the ·  earnest ·  fresh ·  non  *(init: ———————— · ———————————————— · upon ·  the · ————)*
- `query R_z`:  these · 算 ·  non ·  the · enheim ·  vanilla ·  conditional ·  earnest  *(init: upon · ———————— · ———————————————— ·  Opport · ===)*

**Top keys:**

- , I burrp, I mean thank you,⟪ Indian⟫ Idol!⏎⏎⏎
- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
- consider Building a Solar-Powered Tiny House⏎⏎⟪Solar⟫-Powered
-  social consequences. CHAPTER 20 EMOTION 529⟪ Binary⟫ options 
-  LinkedIn.⏎⏎The best way to appreciate the value of⟪ End⟫orsements
-  there.⏎Among them, four are wearing the same⟪ combat⟫ant suits
-  song that IS tied to the series and is about⟪ Rock⟫ Lee (
-  direct current-based home systems that can be powered by⟪ solar⟫ or wind

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  considered in the 18th century by⟦ John⟧  →   the 18th century by⟪ John⟫ Mich  (0.97, h9)
- , whose range continues to decline.⏎⏎R⟦af⟧  →   range continues to decline.⏎⏎R⟪af⟫ael  (0.98, h9)
- , will surely face a harder life.⟦ Blue⟧  →   surely face a harder life.⟪ Blue⟫-collar  (0.82, h9)
-  Kasie West. Everyone usually just says⟦ Harry⟧  →   West. Everyone usually just says⟪ Harry⟫ Potter  (0.94, h9)
-  and loss of trust of its data.⟦ Crypt⟧  →   of trust of its data.⟪ Crypt⟫ocurrency  (0.87, h9)
-  through bleeding and swelling of brain tissue.⏎⏎⟦Sk⟧  →   and swelling of brain tissue.⏎⏎⟪Sk⟫ull  (0.98, h9)

#### L14 kv4 c4 (head h9) — work 0.018, rate 0.475 | cos(k, init)=0.65, cos(q, init)=0.55, cos(k, q)=+0.46

**Lens reads (trained; init in parentheses):**

- `key S`: Her · Our ·  Her ·  Our · Their · His ·  our · “Our  *(init: Her ·  Her · His · she · \tmy)*
- `key S_z`: Her · ewe · “Our ·  Her · his · Their · Our · His  *(init: Her · their ·  Her · Their · his)*
- `key R`: KA · xious ·  entire · -way · owing · ffect · ologies · except  *(init: xious · quals · thing · ighbor · /her)*
- `key R_z`: KA · xious · owing · omaly · -way · except · _mo ·  entire  *(init: quals · xious · /us · .We · rror)*
- `query S`:  abound ·  somehow ·  nowadays ·  badass ·  rampant ·  burgeoning ·  goodies ·  HUGE  *(init:  abound ·  freaking ·  purely ·  huge ·  kinda)*
- `query S_z`:  sands · fabs ·  heritage · myfile ·  ours · “Our ·  nowhere ·  shear  *(init: their · same ·  shear · “Our ·  OUR)*
- `query R`:  we ·  there ·  We ·  There · iland · ¶ ·  they · elsea  *(init: /she · ToOne ·  annual · /her ·  Wich)*
- `query R_z`:  we ·  there ·  We ·  There ·  they ·  precisely ·  Refer · iland  *(init: /she · ToOne ·  annual ·  yearly ·  Wich)*

**Top keys:**

-  in the knowledge that tomorrow may be entirely different.⟪ One⟫ such root
-  processes contributed to questionable data. But over time,⟪ our⟫ strategic objectives
-  take to address the problem and to evaluate responses.⟪ The⟫ guide addresses
-  in cocktail recipes⏎⏎Raw eggs are all the rage⟪ these⟫ days if
-  is Kinng with an Irish jig.⏎⏎Instantly⟪ An⟫u Malik
-  has been in the business for 30 years and⟪ his⟫ sons have
-  through communication with one of Guillermo’s distributors.⟪ One⟫ of Guill
-  enjoyable. It is also the shortest of all.⟪ One⟫ that could

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  poorer countries with underdeveloped infrastructures⟦,⟧  →   with underdeveloped infrastructures⟪,⟫ which  (0.61, h9)
-  escape of farmed fish into nearby water⟦ways⟧  →   contaminated water to local water bodies⟪.⟫   (0.21, h9)
-  unknown cause" is a better term.⟦ ⟧  →  " is a better term.⟪ ⟫1  (0.84, h9)
-  cally over the past 50 years⟦,⟧  →   over the past 50 years⟪,⟫ with  (0.66, h9)
-  Australian Food and Grocery Council limits its liability⟦.⟧  →   been prepared with care, but⟪ no⟫ warranty  (0.26, h9)
-  has a cult ⏎      devoted to it⟦,⟧  →   cult ⏎      devoted to it⟪,⟫ and  (0.28, h9)

#### L14 kv4 c9 (head h9) — work 0.016, rate 0.439 | cos(k, init)=0.58, cos(q, init)=0.63, cos(k, q)=+0.72

**Lens reads (trained; init in parentheses):**

- `key S`: \terror · Information ·  identification · Identification ·  Identification ·  Information ·  Declaration ·  information  *(init: EQUAL ·  Computer ·  Gl · Gl · \tSELECT)*
- `key S_z`:  Declaration · Identification · .Boolean · nement · collapse · Compare · ход · UBLISH  *(init: GetMethod ·  XMLHttpRequest ·  HANDLE ·  triangular · FixedSize)*
- `key R`:  ✓ · .partition ·  <!-- ·  × · ndef · ffects · ★ ·  ·  *(init: \n · hift · plet ·  Contrib · rå)*
- `key R_z`:  ✓ ·  <!-- · ][ · ')[' · .partition · ndef · brid ·  ×  *(init: ReadOnly · \n ·  stub ·  Contrib ·  blurred)*
- `query S`:  mainly ·  \u200b\u200b ·  nowadays ·  elsewhere ·  beforehand ·  mainland ·  worldwide ·  unavoidable  *(init:  Henri ·  movable ·  Ham · \ton ·  Turner)*
- `query S_z`: _original ·  Claim · .watch · ной · ovement ·  Remark ·  ： · .common  *(init: .unlock · _auto ·  XMLHttpRequest ·  Turner · \ton)*
- `query R`:  Latest ·  Más · brid ·  [... ·  déf ·  preview ·  lifting · ampling  *(init: sofar · conti · chang ·  "[% · leck)*
- `query R_z`: ampling · brid ·  Latest ·  lifting ·  preview · .optional ·  resultados · formerly  *(init: conti · sofar ·  "[% · chang · leck)*

**Top keys:**

-  a legal issue and/or a location⏎⏎Find a⟪ Lawyer⟫⏎⏎More
- Number of Pages : 979 Pages⏎Status :⟪ Available⟫ For Download
- % profit in case of right prediction⏎Free demo⟪ account⟫⏎with
-  2013) - News -⏎Switch Lights⏎⏎⟪The⟫ lights are
- ⏎⏎12,202pages on⏎this wiki⏎⟪Add⟫ New Page
- WIRE) -- 12/26/201⟪2⟫ -- Mart
- Namesystem lock⏎⏎⏎⏎    • Type: Bug⏎⟪   ⟫ • Status
- , updated September 29, 2019,⟪ last⟫ accessed July

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  soy balance me out?⏎no reactions⏎⏎⟦comments⟧  →   me out?⏎no reactions⏎⏎⟪comments⟫ (  (0.96, h8)
-  a production server.)⏎⏎share¦improve⟦ this⟧  →   server.)⏎⏎share¦improve⟪ this⟫ answer  (0.63, h9)
- /⏎⏎Other suggestions?⏎⏎share¦improve⟦ this⟧  →   suggestions?⏎⏎share¦improve⟪ this⟫ question  (0.99, h9)
-  find more options.⏎⏎share¦improve⟦ this⟧  →   options.⏎⏎share¦improve⟪ this⟫ answer  (0.74, h9)
- 3) - News -⏎Switch Lights⏎⏎⟦The⟧  →   - News -⏎Switch Lights⏎⏎⟪The⟫ lights  (0.91, h8)
- ) -- 12/26/201⟦2⟧  →   12/26/201⟪2⟫ --  (0.90, h9)

#### L14 kv4 c117 (head h9) — work 0.014, rate 0.521 | cos(k, init)=0.52, cos(q, init)=0.49, cos(k, q)=+0.51

**Lens reads (trained; init in parentheses):**

- `key S`: \ta · (a · she · She · \tmy · Her ·  She · _my  *(init: Her · \tmy · His ·  Her · she)*
- `key S_z`: (a · _sum · =a · \ta · *a · =my · _any · uces  *(init: their · Their · Her · \tmy ·  Her)*
- `key R`:  itself · uman · erator · hood ·  (: ·  (; · ghest · IALIZED  *(init: quals · thing · /her · archy · editary)*
- `key R_z`: uman · IALIZED · (). ·  (: · cores · ystery · ogy ·  (;  *(init: quals · .We · editary · —we · thing)*
- `query S`:  sheer · (the ·  very · \tthe ·  mere ·  purely ·  wholly ·  sole  *(init:  freaking ·  kinda ·  weird ·  huge ·  very)*
- `query S_z`: /the · (the · \tthe · their · THE ·  THE · .the · _the  *(init:  all · .what ·  we ·  our ·  very)*
- `query R`: (er · /all · azeera · /${ · (${ · ‑ ·  respective ·  Aware  *(init: GLOBALS ·  optionally ·  Our · Nos · eration)*
- `query R_z`: /all · azeera ·  respective · (er · /no · /${ · ighbor · (${  *(init: GLOBALS ·  optionally ·  Our · Nos · eration)*

**Top keys:**

-  that disrupts blood flow to the brain. An⟪ an⟫oxic brain
-  opinion, but such intemperate opinion took the⟪ she⟫en away
-  you won't recognize what He's doing in the⟪ here⟫ and now
- /4” bolts, to pierce from the⟪ to⟫op surface
-  loads and these were all I had to keep my⟪ to⟫otsie
-  end of the choruses).  Definitely their worst⟪ A⟫-side after
-  read about Tavares not being the NHL's⟪ No⟫. 
-     Soya Isoflavones are derived from⟪ so⟫ya beans

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- s blood flow to the brain. An⟦ an⟧  →   flow to the brain. An⟪ an⟫oxic  (0.94, h9)
-  the choruses).  Definitely their worst⟦ A⟧  →  uses).  Definitely their worst⟪ A⟫-side  (0.81, h9)
-  when their website and Apps suffered the “⟦s⟧  →   website and Apps suffered the “⟪s⟫oph  (0.98, h9)
- .⏎⏎  1. Make a new⟦ I⟧  →   1. Make a new⟪ I⟫map  (0.57, h9)
-  we know, that it isn't any⟦ al⟧  →  , that it isn't any⟪ al⟫mighty  (0.96, h9)
-  these were all I had to keep my⟦ to⟧  →   all I had to keep my⟪ to⟫ots  (0.94, h9)

### L14 kv5

#### L14 kv5 c10 (head h11) — work 0.053, rate 0.429 | cos(k, init)=0.77, cos(q, init)=0.60, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  suk ·  ak ·  Gl ·  Suk · dbl ·  Adri ·  vr ·  subdiv  *(init:  pro ·  pr ·  tr · \tcurr ·  Pr)*
- `key S_z`:  suk · .Br · ogl · dbl ·  Gl ·  gl ·  refl · succ  *(init:  pro · \tgr ·  supp ·  gri ·  qp)*
- `key R`: plr · aption · ulators · ulations · dex · ench · acs ·  Petit  *(init: PIC · idents · istan · äng · irable)*
- `key R_z`:  Dou ·  Petit · ulations · ulators ·  Frankie ·  dou · getConfig · PIC  *(init: idents · PIC · ensored · ximity · Mais)*
- `query S`:  abound ·  freaking ·  glorious ·  kinda ·  looming ·  hugely ·  quirky ·  aka  *(init:  amongst ·  vibe ·  emulate ·  aka ·  lil)*
- `query S_z`:  vero ·  quem ·  esa ·  vive ·  exce ·  acqu ·  vera ·  celery  *(init:  nv ·  Linden ·  nen ·  numa ·  hn)*
- `query R`:  diz · ++++++++ ·  scatter ·  quasi ·  Extr ·  priorit ·  conc · (--  *(init: ực ·  quasi ·  rumors · trinsic · ờ)*
- `query R_z`:  conc · ++++++++ ·  quasi · (-- ·  Extr ·  priorit ·  scatter ·  diz  *(init: ực ·  rumors ·  quasi ·  rumours · trinsic)*

**Top keys:**

-  but not as strong so for instance I had my⟪ dd⟫ on cl
-  the show with hazaar enthu introductions.⟪ Disco⟫ lights flashed
-  drinking fountain in there too (that's why her⟪ tut⟫u's
- ADOOP-1269⏎⏎DFS Scalability:⟪ nam⟫enode
- , while Cypripedium, or lady’s⟪ slip⟫per orch
-  enough.⏎⏎⏎Is e-learning caught in the glare and⟪ sway⟫ of simply
- them (well, most of them did) with⟪ bump⟫ing the
- # is primeau, colton orr,⟪ ex⟫elby

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  begins to rain. In case there is⟦ a⟧  →   an excess of snow or a⟪ tem⟫pest  (0.49, h11)
-  side-effects and cautions. For example⟦,⟧  →   painkillers, rather than⟪ par⟫acet  (0.22, h11)
-  end of dinner in the Shah household with⟦ a⟧  →   Kailash let loose a⟪ bel⟫ch  (0.46, h11)
-  birthday. She still talks about the gym⟦ and⟧  →   of my personal favs),⟪ tr⟫ampoline  (0.35, h11)
-  make a better cocktail.⏎⏎Cocktails⟦ like⟧  →   are flips, sours and⟪ eg⟫gn  (0.32, h11)
-  if it was a production server.)⏎⏎share⟦¦⟧  →  Thanks in advanced!!⏎⏎share¦⟪im⟫prove  (0.94, h11)

#### L14 kv5 c108 (head h10) — work 0.022, rate 0.419 | cos(k, init)=0.45, cos(q, init)=0.51, cos(k, q)=+0.39

**Lens reads (trained; init in parentheses):**

- `key S`:  🙂\n\n ·  Sebast ·  dece ·  😉\n\n ·  subdivisions ·  Recover ·  subdivision ·  Succ  *(init:  real ·  Real · (change ·  infrastructure · Interesting)*
- `key S_z`:  dece ·  segundos · .getDeclared ·  Sebast ·  Deserialize · _SCR ·  Adoles ·  decimals  *(init: (className · (signal · .Real · (global · .real)*
- `key R`:  meaning · 请 · Inc · Please · meaning · Tre · 話 ·  please  *(init: This · Outside · Only · .gov · Sun)*
- `key R_z`:  meaning · Inc · 请 · Tre · meaning · Please · amics · Those  *(init: This · Outside · Only · Tri · ORT)*
- `query S`:  Dubai ·  stainless ·  protects ·  Reload ·  Disconnect ·  ICU ·  collaps ·  crunchy  *(init:  mainland ·  Dubai ·  immigr ·  Scientology ·  Hong)*
- `query S_z`:  Reload · Reload ·  GRAT ·  Dop ·  Erot ·  Rodr ·  Correction · orro  *(init: .enums ·  Freder · .header · \tborder · _DEFAULT)*
- `query R`: isse · ...\\ · az ·  [...] ·  ident ·  Term ·  Deck ·  pens  *(init: mons ·  tip · seys · iph ·  multiplic)*
- `query R_z`:  ident · isse ·  valid ·  Deck · sam ·  citations · az ·  Assuming  *(init: seys · mons ·  tip · fr · iph)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
- oks 7803⏎    5020 Bergen⟪⏎⏎⟫prote
- 's do it!' and then it happened". ⟪⏎⏎⟫Two guys
- August 3, 2013) - News⟪ -⏎⟫Switch Lights
- , they would continue to prioritize cybersecurity and data privacy⟪.⏎⏎⟫Looking back

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  US soldiers of the Task Force ‘New⟦ Hor⟧  →   Oct / Nov 2009⟪⏎⏎⟫Pin  (0.45, h10)
-  than a couple of days at a time⟦.⏎⏎⟧  →   couple of days at a time⟪.⏎⏎⟫On  (0.71, h10)
-  future outlook and asset mix.⏎⏎3.⟦ Val⟧  →  ⟪⏎⏎⟫Support  (0.21, h10)
- ? Is there a sustainable maintenance schedule?⏎⟦ ⟧  →   innovative, and insightful decision-making⟪.⏎⏎⟫For  (0.16, h10)
- ⏎⏎Energy Variance⏎⏎The percent Daily⟦ Int⟧  →  Learn About Energy⟪⏎⏎⟫Learn  (0.17, h10)
- 5/8” when fully extended.⏎⏎⟦IKE⟧  →  Simple Adjustable Standing Desk⟪⏎⏎⟫The  (0.17, h10)

#### L14 kv5 c95 (head h10) — work 0.019, rate 0.451 | cos(k, init)=0.47, cos(q, init)=0.51, cos(k, q)=+0.47

**Lens reads (trained; init in parentheses):**

- `key S`:  diverse ·  exceedingly ·  decidedly ·  establishing ·  exclusive ·  exhibiting ·  distinctly ·  unified  *(init: س ·  dex ·  Dex ·  MX ·  ces)*
- `key S_z`: aded · extends ·  der · uding ·  exclusive · rising · ipher · ading  *(init: .cms · esz ·  Dex ·  dex · dex)*
- `key R`:  aforementioned ·  same ·  respective ·  latter ·  particular ·  latest ·  following ·  confines  *(init:  amount ·  aforementioned ·  same ·  earliest · enso)*
- `key R_z`:  aforementioned ·  confines ·  following ·  particular ·  latest ·  respective ·  unfortunate ·  largest  *(init:  amount ·  earliest ·  infamous ·  aforementioned ·  oldest)*
- `query S`:  downright ·  decidedly ·  understandably ·  startling ·  flagship ·  abound ·  eclectic ·  miscellaneous  *(init:  increasingly ·  accustomed · —the ·  examine ·  delicate)*
- `query S_z`: .obtain ·  devast ·  accustomed ·  exig ·  devote ·  unmistak ·  obten ·  undes  *(init:  examine ·  departure ·  accustomed ·  Expedition · —the)*
- `query R`: &nbsp · ixmap ·  confines · ienda ·  kinds ·  ensuing ·  modelling · éri  *(init: agas · ground · .appspot ·  earliest ·  safest)*
- `query R_z`: ixmap ·  kinds ·  confines · ienda ·  (-- · /her ·  ensuing ·  unmistak  *(init: agas · ground · 么 · .That ·  extent)*

**Top keys:**

- , Kansas, like many local governments, is in⟪ the⟫ midst of
-  seeing.⏎⏎On Risk⏎⏎Last quarter I pointed out⟪ the⟫ biggest difference
- , and host governments and communities.1 It is⟪ the⟫ United States
-  6.’⏎‘You will be briefed on⟪ the⟫ functions of
-  American President Truman extended recognition to the new state,⟪ the⟫ beginning of
-  close as we get to a villain. She creates⟪ the⟫ central conflict
-  our neighborhood who would announce the end of dinner in⟪ the⟫ Shah household
- , shocked or stunned you? Probably you were under⟪ the⟫ influence of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  with remarkable acuteness, he described⟦ the⟧  →   acuteness, he described⟪ the⟫ Nazi  (0.40, h10)
-  other close ally in the region, under⟦ the⟧  →   ally in the region, under⟪ the⟫ pretext  (0.42, h10)
-  bit of faux-gravitas that has⟦ the⟧  →   faux-gravitas that has⟪ the⟫ added  (0.39, h10)
- , like many local governments, is in⟦ the⟧  →   many local governments, is in⟪ the⟫ midst  (0.81, h10)
-  job, such as your business quickly scans⟦ the⟧  →   such as your business quickly scans⟪ the⟫ blog  (0.78, h10)
- . ⏎⏎Recently, Trevoy made⟦ the⟧  →  ⏎⏎Recently, Trevoy made⟪ the⟫ front  (0.57, h10)

#### L14 kv5 c12 (head h10) — work 0.018, rate 0.494 | cos(k, init)=0.30, cos(q, init)=0.46, cos(k, q)=+0.47

**Lens reads (trained; init in parentheses):**

- `key S`:  Battery ·  Action · Action ·  State ·  battery · Test · Battery · Account  *(init: \')")\n · '))\n\n · Application · '))\n · )])\n\n)*
- `key S_z`: Action · =target · Indexes · Test · License · quette ·  Action · Beans  *(init: -output · ound · conduct · #print · meet)*
- `key R`:  without ·  as ·  with ·  against ·  at ·  according ·  upon ·  between  *(init:  in ·  versus ·  on ·  but ·  across)*
- `key R_z`:  as ·  without ·  with ·  at ·  according ·  against ·  between ·  by  *(init:  in ·  as ·  versus ·  on ·  across)*
- `query S`:  abound ·  frankly ·  squarely ·  decidedly ·  hopefully ·  largely ·  vastly ·  badass  *(init:  counterpart ·  understandably ·  impactful ·  progressing ·  meticulous)*
- `query S_z`:  linkage ·  berth ·  exercised ·  refuse ·  liberty ·  entries ·  cares ·  assignment  *(init:  counterparts ·  departure ·  consultation ·  outcome ·  considerations)*
- `query R`:  since ·  with ·  while ·  without ·  as ·  via ·  when ·  in  *(init:  in ·  on · . ·  via ·  as)*
- `query R_z`:  with ·  since ·  as ·  without ·  when ·  in ·  while ·  via  *(init:  in ·  on ·  as ·  albeit · .)*

**Top keys:**

-  I wouldn't agree. I know I'm the⟪ minority⟫ in this
- Each cell must keep millions of protein molecules properly⟪ functional⟫ and avoid
- -looking hockey player. Its a known fact careers generally⟪ tank⟫ in the
-  as is being able to provide a high level of⟪ service⟫, meaning
- ful! You may become the victim of overfit⟪ting⟫ if you
-  to ease conflict, plan your estate and optimize tax⟪ treatment⟫.⏎⏎Because
-   5. Thunderbird will handle all the⟪ copy⟫ process and
-  whites in cocktail recipes⏎⏎Raw eggs are all the⟪ rage⟫ these days

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  can't do that stuff back in the⟦ day⟧  →   do that stuff back in the⟪ day⟫,  (0.34, h10)
-  Avril has outgrown her whiny⟦ phase⟧  →   has outgrown her whiny⟪ phase⟫.  (0.42, h10)
- ably detect additional differences, thereby improving resolving⟦ power⟧  →   additional differences, thereby improving resolving⟪ power⟫ (  (0.26, h10)
-  choruses).  Definitely their worst A⟦-side⟧  →  ).  Definitely their worst A⟪-side⟫ after  (0.12, h10)
- . These are spaced every eight to ten⟦ weeks⟧  →   are spaced every eight to ten⟪ weeks⟫ beginning  (0.22, h10)
-  massages over the gland seem to help the⟦ process⟧  →   the gland seem to help the⟪ process⟫.  (0.40, h10)

### L14 kv6

#### L14 kv6 c14 (head h12) — work 0.034, rate 0.361 | cos(k, init)=0.57, cos(q, init)=0.66, cos(k, q)=+0.37

**Lens reads (trained; init in parentheses):**

- `key S`: didn ·  didn · Thr ·  fluct ·  bliss ·  illumin ·  Reset ·  resulted  *(init:  mesmer ·  shimmer ·  imprint ·  messy ·  mesh)*
- `key S_z`: descr · .Rel · isol · öt · \xa0\n · .lt · didn · 제  *(init:  imprint · txn ·  mesmer ·  IMF ·  itm)*
- `key R`: ** · 一个 · \text · \x08 · \ufeff · 1 ·   \n  \n · {{  *(init: its · 6 · thy · 7 · 4)*
- `key R_z`: 一个 · ## · #### · ### · ACP · << · \x08 · 202  *(init: 6 · 7 · 4 · its · 9)*
- `query S`:  bliss ·  resides ·  protr ·  Doesn ·  Yep ·  vibe ·  emerges ·  squarely  *(init:  weird ·  stuff ·  freaking ·  crappy ·  wasn)*
- `query S_z`: .em ·  Doesn ·  Didn · Align · Emer ·  Ev ·  Emm · lod  *(init:  ith · 必 ·  Clears ·  clears ·  wasn)*
- `query R`: nt · amp · an · 2 · 1 · amb · ase · 3  *(init: amp · an · \xa0 · ub · nt)*
- `query R_z`: nt · amp · an · amb · ase · c · tri · 2  *(init: amp · nt · an · ub · az)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
-  just how can we predict what exactly is inherently unpredictable⟪?⏎⏎⟫Often times

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ash let loose a belch (at⟦ ⟧  →   loose a belch (at⟪ ⟫3  (0.62, h12)
-  It doesn't help that the Dodgers are⟦ ⟧  →   atop the NL West) rank⟪ ⟫1  (0.36, h12)
-  that now has 65K views and⟦ ⟧  →   has 65K views and⟪ ⟫200  (0.51, h12)
-  invokes (chooseTarget) takes only about⟦ ⟧  →  chooseTarget) takes only about⟪ ⟫97  (0.41, h12)
-  This month in December, we saw over⟦ ⟧  →   in December, we saw over⟪ ⟫500  (0.54, h12)
-  death from choking on food is rated at⟦ ⟧  →   choking on food is rated at⟪ ⟫1  (0.53, h12)

#### L14 kv6 c38 (head h13) — work 0.027, rate 0.458 | cos(k, init)=0.60, cos(q, init)=0.59, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`:  Structure · (character ·  Unit · (item · (event · \timage · (employee · (account  *(init:  Property ·  measurement ·  Record ·  computation · Measurement)*
- `key S_z`: (account · Deposit · (dataset · domain · .Region · (fixture · (Unit · .operation  *(init: .error ·  Observation · .Region · (record ·  Property)*
- `key R`: less · -specific · swith · sto · mate · -of · -related · ual  *(init: mers · less · -based · ual · ful)*
- `key R_z`: less · -specific · sto · -of · -wise · swith · ual · mate  *(init: mers · ividad · -Based · -based · -driven)*
- `query S`:  freaking ·  mostly ·  purely ·  supposedly ·  mainstream ·  Mostly ·  mainly ·  basically  *(init:  Croatian ·  🙂 · ### ·  hashMap ·  Blockchain)*
- `query S_z`:  pentru · andatory ·  routine ·  confusing ·  ([[ ·  inline ·  via ·  Routine  *(init:  Latest ·  hashMap ·  Hibernate ·  nxt ·  pandas)*
- `query R`:  physic · science ·  physical ·  water ·  dress · lying ·  finance · Individual  *(init:  technological · science · proto ·  technologies ·  informational)*
- `query R_z`:  physic ·  verbal · lying ·  dress · science ·  finance ·  water ·  environmental  *(init:  technological · science · proto · .land ·  war)*

**Top keys:**

-  difference between these two concepts. In this analogy,⟪ activity⟫ is what
-  Vigorous activity, e.g. significant amounts of⟪ sport⟫ or stren
-  be a family restaurant. It's not just about⟪ menu⟫, or
- A screen starts up before my eyes, and my⟪ field⟫ of vision
-  examining the vari- ables described above in the⟪ Area⟫ arrangement.
-  an interactive relationship among tourists, local businesses, and⟪ host⟫ governments and
-  this feature may be one of the best uses of⟪ game⟫ mechanics online
-  Daily News spent some time with c-store development and⟪ site⟫-assessment

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  So, it is probably best to see⟦ how⟧  →   note: you should not take⟪ pain⟫kill  (0.25, h13)
-  there forever. Activity is not enough.⏎⏎⏎⟦Is⟧  →   concepts. In this analogy,⟪ activity⟫ is  (0.37, h13)
-  sophisticated for kids, and certainly restaurants are⟦ recognizing⟧  →   of consum- ers say that⟪ atmosphere⟫ and  (0.17, h13)
- 's never occurred to me to search Youtube⟦ for⟧  →  "People don't search Youtube for⟪ veteran⟫ info  (0.55, h13)
-  surgery korea out.⏎⏎Conscientiously⟦ targeting⟧  →   times per week targeting the major⟪ ingredient⟫ groups  (0.34, h13)
- -performance athletes⏎  6. Vig⟦orous⟧  →  ⏎  3. Light⟪ activity⟫,  (0.26, h13)

#### L14 kv6 c2 (head h12) — work 0.021, rate 0.428 | cos(k, init)=0.40, cos(q, init)=0.10, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`: triangle · Simulation · Scheme · simulation · Frame · strand · Document · 字段  *(init:  Structure ·  particle ·  ticket ·  structure ·  Letter)*
- `key S_z`: strand · Svc · triangle · ()", · ridor · lication · acen · licant  *(init:  waypoint · .Track ·  Route · [test · (entry)*
- `key R`: amento · aturdays · ledged · edList · __/ ·  Depending · уж ·  Figure  *(init: less · -wise · able · (s · swith)*
- `key R_z`: amento · .matches · Depending · уж ·  Depending ·  LoginForm · .UR ·  contra  *(init: less · -wise · mates · swith · courses)*
- `query S`:  Ironically ·  assail ·  Adolf ·  outright ·  angst ·  nostalg ·  ironically ·  clums  *(init: """\r\n\r\n · ()))\n\n · ')\r\n\r\n · ');\n\n · '))\n\n)*
- `query S_z`: evt ·  Vict · IPH ·  Đ · Vict · .Pointer · iros · arcer  *(init: .Ph · FA · .Header · Letter · Country)*
- `query R`:  could ·  would · could ·  may ·  will ·  might ·  should · would  *(init:  plank · ifle · ?= · ionale ·  continu)*
- `query R_z`:  could ·  would · could ·  might ·  may ·  will ·  should · would  *(init: ifle ·  plank ·  fill ·  continu · some)*

**Top keys:**

- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
-  But they are mourning his loss of "free speech⟪."⏎⏎⏎⟫Yeah,
-  relationship between her son and the young woman from developing⟪.⏎⏎⏎⟫One of
- 1 4 5 6 18 Next⟪⏎⟫"y
-  Kasie West because I LOVE all of her books⟪ :)⏎⟫5.
- ization of rational discourse is exploited in modern dictatorships⟪:⏎⏎⏎⟫And from
-  transits does not necessarily assure you the correct prediction⟪.⏎⏎⟫Understanding your
- dhi ("concentration") meditation practices.[2⟪]⏎⏎⏎⟫The Tibetan

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎9 Answers 9⏎⏎up vote⟦ ⟧  →   Answers 9⏎⏎up vote⟪ ⟫2  (0.96, h12)
-  with 60 fighter planes and 6⟦,⟧  →   longest in Colombia at 3⟪,⟫500  (0.13, h13)
-  the Dow Jones industrial average plunged more than⟦ ⟧  →   Jones industrial average plunged more than⟪ ⟫572  (0.62, h13)
-  part of a single genus comprising only about⟦ ⟧  →   a single genus comprising only about⟪ ⟫100  (0.70, h13)
-  Jan 15 '13 at 12⟦:⟧  →    chrisaycock Jan⟪ ⟫15  (0.54, h12)
-  It has a wingspan of up to⟦ ⟧  →   a wingspan of up to⟪ ⟫114  (0.91, h12)

#### L14 kv6 c61 (head h13) — work 0.019, rate 0.477 | cos(k, init)=0.43, cos(q, init)=0.42, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  benchmark ·  Serve · Draft ·  promise ·  Benchmark ·  settlement ·  pursuit ·  Spear  *(init: Waiting ·  segment ·  Transfer ·  Steps ·  transfer)*
- `key S_z`:  Benchmark ·  benchmark · Benchmark ·  Releases · benchmark · Register · Draft · License  *(init: Waiting ·  Seam · Spacing ·  Waiting · spacing)*
- `key R`:  itself · (ed · [s · ability · able ·  themselves · iest · /use  *(init: /upload ·  opp · leys · (ph · ters)*
- `key R_z`: (ed · [s · ability ·  itself · iest · able · /use · ################################################################################\n  *(init: /upload ·  opp · leys · /Delete · /rec)*
- `query S`:  basically ·  worldly ·  somehow ·  everybody ·  people ·  allegedly ·  Mama ·  magazine  *(init:  pictures ·  tape ·  story ·  material ·  picture)*
- `query S_z`:  mole · .video ·  Milk ·  dei ·  Ciudad · (audio · .movie · quelle  *(init: ICTURE · idea ·  tape ·  VIDEO ·  ITEM)*
- `query R`:  suck ·  correspond · arend · ses · ń ·  beat ·  зап ·  Minister  *(init: plevel ·  rer ·  reap ·  put · /people)*
- `query R_z`:  suck ·  correspond · ses ·  beat · arend ·  это ·  зап ·  actually  *(init:  rer · plevel ·  put · /people ·  reap)*

**Top keys:**

- ivard in the title role was a risk that⟪ paid⟫ off,
-  one looks clearly different.⏎⏎He must be from the⟪ Leader⟫ class.
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
-  for your nominees.⏎So here goes!⏎⏎The Book⟪ Travel⟫ers Questions
- We said that the argument was made, but it⟪ failed⟫ miserably
-  He ⏎      stated the following response, "LET⟪ serves⟫ a purpose
-  its low on oestrogen. Your body then⟪ kick⟫ starts production
- That smoke column. What was that? It just⟪ stood⟫ there in

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  wa Wakatte Kurenai⏎⏎As⟦ it⟧  →  ).  Listening to this though⟪ fits⟫ Rock  (0.46, h13)
-  me to search Youtube for info, because⟦ it⟧  →   vet myself. It's never⟪ occurred⟫ to  (0.25, h13)
- um controls our coordination and balance.⏎⏎The⟦ brain⟧  →   cerebellum and the brain⟪ stem⟫(d  (0.87, h13)
-  "beautiful black bodies."⏎⏎Yeah, they⟦ certainly⟧  →   out, they said. They⟪ got⟫ their  (0.30, h13)
-  New Jersey or New York, the mo⟦ths⟧  →   and northern regions, they can⟪ live⟫ up  (0.36, h13)
-  response, "LET serves a purpose",⟦ we⟧  →   in it. He ⏎     ⟪ stated⟫ the  (0.32, h13)

### L14 kv7

#### L14 kv7 c8 (head h15) — work 0.075, rate 0.409 | cos(k, init)=0.42, cos(q, init)=0.82, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`:  😉\n\n · ~\n\n ·  ;)\n\n ·  🙂\n\n · \u200b\n\n · .*\n\n · •\n\n · —\n\n  *(init: 495 · """\n\n\n · __)\n\n\n · 49 · ')\r\n\r\n)*
- `key S_z`: •\n\n · .*\n\n · —\n\n · .")\r\n · .")]\n · enderror ·  {\n\n\n · ~\n\n  *(init: [cur · _cur ·  recom · 49 · ########################################################################)*
- `key R`: \xa0 ·     · `` · \xa0\n · Â ·  &# · \xa0\xa0 · drop  *(init: :\\/\\/ ·     · theless · dle · ets)*
- `key R_z`:     · drop · Originally · This · The · Those · Â · ``  *(init: :\\/\\/ · ôte · estre · Then · [first)*
- `query S`:  stuff ·  abound ·  merely ·  nowadays ·  usual ·  thereof ·  miscellaneous ·  itself  *(init:  stuff ·  기 ·  motel ·  biz · 用)*
- `query S_z`: 造 · _mem ·  suc · .copy · 户 ·  mover ·  shutil ·  cares  *(init: _mem ·  BIND · .setBackground ·  기 · BIND)*
- `query R`: \n · \n\n · \r\n · \n\n\n · \n\n\n\n · "\n · \n    \n · '\n  *(init: \n · \n\n · \r\n · \n\n\n · "\n)*
- `query R_z`: \n · \n\n · \r\n · \n\n\n · \n\n\n\n · \n    \n · "\n · \n            \n  *(init: \n · \n\n · \r\n · \n\n\n · "\n)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
- ichia coli Cluster Evaluation⏎⏎Cite This Article⟪⏎⏎⏎⟫Highlight and
- ⏎⏎Powerd by University at Albany, SUNY⟪⏎⟫Site Menu
-  together, so don't let this article discourage you⟪!⏎⏎⟫So You
- 202pages on⏎this wiki⏎Add New Page⟪⏎⏎⟫Ad blocker

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  15 '13 at 12:⟦42⟧  →   the 2-minute tour ×⟪⏎⏎⟫In  (0.26, h15)
-  of Living in a Solar-Powered Tiny⟦ House⟧  →   A Solar-Powered Tiny House⟪⏎⏎⟫Part  (0.32, h15)
-  and a little disappointing.⏎⏎  • Melissa⟦ ♥⟧  →  -10 15:11⟪⏎⏎⟫     (0.24, h15)
-  be that person they look up to".⟦ ⟧  →   and then it happened". ⟪⏎⏎⟫Two  (0.62, h15)
- 8” when fully extended.⏎⏎IKEA⟦ fun⟧  →  Simple Adjustable Standing Desk⟪⏎⏎⟫The  (0.22, h15)
- ⏎⏎Factors Contributing to Crimes Against Tour⟦ists⟧  →  ensor & Kenneth J. Peak⟪⏎⏎⟫The  (0.14, h15)

#### L14 kv7 c36 (head h14) — work 0.036, rate 0.412 | cos(k, init)=0.50, cos(q, init)=0.23, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`:  Cf · _VOLT ·  Tb · _AST ·  Đ ·  Tou ·  À · Curr  *(init:  IList · Six · [D ·  Diaz · [Z)*
- `key S_z`: _VOLT · _CSR · _SUS ·  IList · _Obj · .getZ ·  Ging · _AST  *(init:  Diaz ·  IList · [Z ·  Dial ·  Moz)*
- `key R`: classic · -Class · orse · -Mail · /F · /T · link · /V  *(init: herits · gnore · cluding · igg · teen)*
- `key R_z`:  "= · -Class · classic · /F · -Mail · =?, · link · adding  *(init: herits · gnore · cluding · sciously · igg)*
- `query S`:  freaking ·  purely ·  allegedly ·  supposedly ·  basically ·  mainly ·  notoriously ·  aforementioned  *(init:  freaking ·  rampant ·  abound ·  questionable ·  murky)*
- `query S_z`:  Burlington ·  VIA · .plist ·  Peach ·  Shia ·  Laos ·  semaphore ·  cervical  *(init:  hesitant ·  haze ·  eyed ·  sooner ·  uber)*
- `query R`: ajaran · phet ·  Ultra ·  quasi ·  ultra ·  triple · (-- · orses  *(init: strict ·  zoom · quin ·  Dez · qui)*
- `query R_z`: ajaran · phet ·  quasi ·  Ultra · (-- · orses · inded ·  ultra  *(init: quin · strict ·  zoom ·  Dez · qui)*

**Top keys:**

-  try, Google is indestructible, but the⟪ Pre⟫search team
- ya beans. They have been dubbed “the natural⟪ Cl⟫omid,”
-  one looks clearly different.⏎⏎He must be from the⟪ Leader⟫ class.
-  example, rather than provide power lines and large-scale⟪ alternating⟫ current power
- , anti-viral drugs⏎Platelets deficient in⟪ MA⟫O (
-  LinkedIn.⏎⏎The best way to appreciate the value of⟪ End⟫orsements
-  the long term.”⏎⏎He touted a career in the⟪ Res⟫erves as
- Actias luna) is a lime-green,⟪ Near⟫ctic Saturn

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  at 12:42⏎never heard⟦ of⟧  →   this answer⏎Backtesting and⟪ Back⟫C  (0.24, h14)
- ella” by a long shot.⏎⏎2⟦.⟧  →   Lee⏎  2.⟪ O⟫ton  (0.34, h14)
-  Hockey Canada beat stop using that phrase "⟦Canadian⟧  →   during a feature on the Canadian⟪ under⟫-  (0.62, h14)
-  know that he had appeared on Ty Doll⟦a⟧  →  estyle session with Ty Dolla⟪ $⟫ign  (0.80, h14)
-  be so mature where as later would be⟦ more⟧  →   the cycle the more chance of⟪ multiple⟫ eggs  (0.83, h14)
-  term consequences.⏎⏎Anoxic brain injury⏎⏎⟦An⟧  →   have long term consequences.⏎⏎An⟪oxic⟫ brain  (0.71, h14)

#### L14 kv7 c109 (head h15) — work 0.025, rate 0.451 | cos(k, init)=0.38, cos(q, init)=0.54, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  connection ·  connect ·  task ·  category ·  topic ·  connected · \ttask ·  topics  *(init: simple ·  Additional ·  Block ·  block ·  Sample)*
- `key S_z`: .class · .task · _category ·  개 · .connected ·  collected ·  connected · center  *(init: simple · local ·  Block · learning · /simple)*
- `key R`: &# · \xa0\xa0 · pid · These · are · ** · angled ·  These  *(init: ments · mente · [s · ment · ptions)*
- `key R_z`: These ·  These · pid · afia ·  across · ach · .\n\n · esy  *(init: ments · ment · ptions · OLDER · MENT)*
- `query S`: …) ·  (?) ·  …. · /) ·  […] · ….. ·  :) · ….  *(init:  HUGE ·  badass ·  freaking ·  roundup · maybe)*
- `query S_z`: ¦. · ','. · ,. · __). · 】, · .actor · (_) · ++,  *(init: 】, · +, · ,,, ·  ;) · +))*
- `query R`: \xa0\n · \xa0\xa0 · \xa0\xa0\xa0 · \xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \u200b\n\n · \xa0\xa0\xa0\xa0 · \ufeff\n\n  *(init: \xa0\n · \xa0\xa0 · \xa0 · \xa0\xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0)*
- `query R_z`: \xa0\xa0\xa0 · \xa0\xa0 · \ufeff\n\n · -\n\n · \xa0\n · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \u200b\n\n · \xa0\xa0\xa0\xa0  *(init: \xa0\xa0 · \xa0\n · \xa0\xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0\xa0\xa0)*

**Top keys:**

-  risk of illness is small, can be a daunting⟪ task⟫. Management
-  that solar power isn't as simple as you might⟪ think⟫.⏎⏎Because
-  features and cultural needs that set them apart from each⟪ other⟫ and from
- . And past is irrelevant anyway to define our present⟪ character⟫. I
-  and yet another wake up call to do something about⟪ it⟫.⏎⏎We
- . The truth is, it was a long time⟪ coming⟫ -- his
- 920c_b (1)⏎⏎I will find a⟪ way⟫⏎To
-  of you living in North India will laugh at our⟪ idea⟫ of what

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- amens characteristic of a lily flower⟦.⟧  →   that set them apart from each⟪ other⟫ and  (0.56, h15)
- ary eyed and reminiscent, I burrp⟦,⟧  →   which might just have been the⟪ case⟫.  (0.51, h15)
-  left field (when Ramirez leaves next year⟦)⟧  →  ung Hu would be better right⟪ now⟫.⏎⏎  (0.43, h15)
-  at 1 in 5000 odds⟦.⟧  →   doesn’t have to be this⟪ way⟫!  (0.39, h15)
-  largest collection of heat mortality figures to date⟦.⟧  →   up call to do something about⟪ it⟫.⏎⏎  (0.43, h15)
-  "Canadian soil" once and for all⟦?⟧  →  Canadian soil" once and for⟪ all⟫?  (0.49, h15)

#### L14 kv7 c13 (head h15) — work 0.023, rate 0.424 | cos(k, init)=0.47, cos(q, init)=0.75, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`: …) · ’m · ‘s · !) ·  […] ·  ;) · ’) · ..  *(init: ')\n\n\n\n · '\n\n\n\n · ]\n\n\n\n · )\n\n\n\n ·  genetics)*
- `key S_z`: ’: · configs · ’. · \t    · +] · ！！ · ! ·  };  *(init: ^. · "]. · -layout ·  #=> · {}.)*
- `key R`: .\n\n\n ·  Those · ylv ·  géné · /-- ·  ``( ·  ** · 、“  *(init:  \n · flat ·     ·    \n ·   )*
- `key R_z`:  Those · ylv · .\n\n\n ·  Anders ·  ################################################ · .\n\n\n\n\n\n · 、“ ·  géné  *(init:    \n ·  \n ·  \n\n · ROY ·  This)*
- `query S`:  nevertheless ·  somehow ·  consequently ·  thereafter ·  therefore ·  nowadays ·  squarely ·  abound  *(init:  somehow ·  thereafter ·  hopefully ·  therefore ·  obviously)*
- `query S_z`: /messages ·  Similarly ·  fellows ·  ................................ ·  appropriation · _already ·  accordingly ·  exercised  *(init: .slide ·  bien ·  behaves ·  however ·  FIXME)*
- `query R`:  \n\n\n · \n\n\n ·  \n · ...\n\n\n · .\n\n\n ·   \n ·   \n\n\n ·   \n\n  *(init: \n · \n\n\n · \n\n ·  \n · \r\n)*
- `query R_z`:  \n\n\n · \n\n\n ·  \n ·   \n\n · .\n\n\n ·   \n\n\n ·   \n ·  \n\n  *(init: \n\n\n · \n ·  \n · \r\n ·   \n)*

**Top keys:**

-  on common values, deep friendship and mutual respect.⏎⏎⏎⟪ ⟫ • United
-  of the command sends shivers down their spines⟪.⟫ They ⏎
- bie space so that I could keep the desktop clear⟪.⟫ The IN
-  sounded as if it was ringing right inside my head⟪.⟫ Being greeted
-  welcome. This is why we do what we do⟪!⟫ Then,
-  knowing you guys" i cough before ending the call⟪.⟫ "i
-  world. Then we said 'let's do it⟪!'⟫ and then
-  responses called out in each section of the article⟪.⟫ I definitely

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  (leakage is still there)⟦ ?⟧  →  akage is still there)⟪ ?⟫⏎⏎⏎⏎⏎⏎⏎  (0.66, h15)
-  from the epitimy of HELL⟦!!!!!⟧  →   Nekro USES LET⟪.⟫ He  (0.07, h15)
-  holes for the bolts by flipping the frame⟦ over⟧  →   IKEA TV console hack⏎⏎⏎⏎⟪ ⟫ •  (0.18, h15)
-  if it was ringing right inside my head⟦.⟧  →  ? Why won’t you leave⟪?⟫   (0.36, h15)
- 1948, American President Harry S.⟦ Truman⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.27, h15)
-  this day as starting reference point for forecasting⟦?⟧  →   as starting reference point for forecasting⟪?⟫ http  (0.57, h15)

