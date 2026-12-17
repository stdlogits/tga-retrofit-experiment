# Stage 4 Unit Cards: allenai/olmicro-810m-base — `tga_native_b0_s4k`

Frozen pre-norm SiLU DGA (NoPE), 64 held-out DCLM docs. Each featured unit shows its S-lens & R-lens weight reads (trained vs. ICA init, with cosines in the residual metric), its top key firings `⟪ ⟫`, and its top attention events `⟦query⟧ → ⟪key⟫`.

## Per-layer population summary (student forward pass)

| layer | firing rate (z > b) | key PR | work PR |
|---|---:|---:|---:|
| L4 | 0.497 | 18.2 | 26.3 |
| L9 | 0.492 | 18.2 | 23.3 |
| L14 | 0.493 | 18.9 | 26.1 |

## Featured units (top by work share per KV head)

### L4 kv0

#### L4 kv0 c111 (head h1) — work 0.022, rate 0.385 | cos(k, init)=-76045656.00, cos(q, init)=0.00, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  the · …the · The ·  The · the · \tthe ·  a ·  THE  *(init: ! · " · # · $ · %)*
- `key S_z`:  there ·  a ·  of · there ·  an · of ·  it ·  and  *(init: ! · " · # · $ · %)*
- `key R`: )._ ·  foreseeable · infos · -) · unik · ustin · irling · bit  *(init: -work ·  triple · .compare ·  environmental · place)*
- `key R_z`: fits ·  undis · fib · bit ·  intensive · \tinfo ·  time · )_  *(init: -work ·  out · .compare ·  environmental · paid)*
- `query S`:  charismatic ·  believable ·  upbringing ·  understandably ·  bleak ·  sparkle ·  seemingly ·  tweaking  *(init: ! · " · # · $ · %)*
- `query S_z`:  upbringing ·  believable ·  simplement ·  charismatic ·  ember ·  handc ·  academia ·  tweaking  *(init:  quo ·  skeptic ·  moral ·  obsessive · noxious)*
- `query R`: roke · scape · iveness · data · vary · utex · _ctl · prite  *(init: ! · " · # · $ · %)*
- `query R_z`: _ctl ·  varied · data · ⠀ · roke · urlencode · vary ·  Slut  *(init:  affairs · ylv · RESOURCE · dba ·  cosa)*

**Top keys:**

- . "You don't understand do you? And⟪ the⟫ world isn
-  now a $1.5 billion dollar franchise.⟪ The⟫ company just
-  do some construction.⏎⏎Attaching top to bottom⏎⏎⟪The⟫ tricky bit
-  the contents of the data structure that it protects.⟪ The⟫ global FS
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  in Atlanta and only two in St. Louis.⟪ The⟫ different counties
-  creamy soup to celebrate Winter⏎⏎Soup time.⏎In⟪ the⟫ cold months
-  and go over and talk and what not, in⟪ the⟫ middle of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  rooftop is so exhausted and you donor have⟦ the⟧  →   so exhausted and you donor have⟪ the⟫ means  (0.69, h1)
- -transition plans.⏎⏎Even if you’re giving⟦ the⟧  →  .⏎⏎Even if you’re giving⟪ the⟫ company  (0.43, h1)
- LET serves a purpose", we can conclude⟦ ⏎⟧  →   you of it. We ⏎⟪     ⟫ will  (0.06, h1)
-  did the other four. There was just⟦ a⟧  →   other four. There was just⟪ a⟫ lot  (0.23, h1)
-  tampered with and money is missing.⟦ You⟧  →   other vehicle leaves the scene.⟪ You⟫ call  (0.12, h1)
-  against suspects, wishing to avoid problems or⟦ a⟧  →  , wishing to avoid problems or⟪ a⟫ return  (0.54, h1)

#### L4 kv0 c104 (head h1) — work 0.021, rate 0.507 | cos(k, init)=-0.30, cos(q, init)=-0.03, cos(k, q)=+0.53

**Lens reads (trained; init in parentheses):**

- `key S`:  anywhere ·  understandably ·  charismatic ·  supposedly · something ·  kinds ·  experimentation ·  admittedly  *(init: van · .banner · Vue · “One · Bon)*
- `key S_z`: _near · near ·  onto · /account ·  celebr · avigation ·  experimentation · status  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: atrice · soever · vary ·  volta · iddleware · iens · reen · SCO  *(init: ers ·  sized ·  holdings · ursor · anke)*
- `key R_z`: vary · _nm ·  evapor · naz · atrice · -proxy · }-{ ·  μ  *(init:  holdings ·  belongings · -handed ·  sized · ursor)*
- `query S`: """\n\n\n · ?\n\n\n\n\n\n · ");\n\n\n · """\n\n · ');\n\n\n · """\n · """\r\n\r\n · """\r\n  *(init: ))\n\n · "])\n\n · "}\n\n · ');\n\n · '])\n\n)*
- `query S_z`: """\n · """\n\n\n · """\n\n · .Modified · ?\n\n\n\n\n\n · """\r\n · crc · """\r\n\r\n  *(init: >.\n\n · !.\n\n · \n\n · . · ))\n\n)*
- `query R`: ymb · ată · amp · extern · gain · 信 · u · rats  *(init: ublic · jah · odor · ид · ention)*
- `query R_z`: extern · ymb · ată · packet · 信 · outside · amp · /Data  *(init:  spacious · ublic · ention ·  IDs ·  reserves)*

**Top keys:**

- I'm not sure what you mean by 'PHP⟪ Email⟫ Migration',
- ⏎⏎I do know how to connect remotely to another⟪ Server⟫ running Windows
-  compilers, aside from QB. It allowed ⏎     ⟪ variables⟫ to equal
- ensor & Kenneth J. Peak⏎⏎The Problem of⟪ Crimes⟫ Against Tour
-  for 3 timeframes to roughly gauge bias of⟪ market⟫ now.
-  labor costs. Guillermo has been producing high quality⟪ products⟫, mainly
- ostasis⏎⏎Each cell must keep millions of⟪ protein⟫ molecules properly
-  theory of general relativity predicts that a sufficiently compact⟪ mass⟫ will deform

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to sort it out. In the event⟦ that⟧  →   sort it out. In the⟪ event⟫ that  (0.38, h0)
-  want that to happen to anyone? I⟦ sure⟧  →   to happen to anyone? I⟪ sure⟫ don  (0.67, h1)
-  choice should slide off like water off a⟦ duck⟧  →  ⟪Wednesday⟫,  (0.35, h0)
- , “it expects what never was and⟦ never⟧  →  , “it expects what never⟪ was⟫ and  (0.40, h1)
-  all options -- I could be wrong,⟦ but⟧  →   all options -- I could be⟪ wrong⟫,  (0.73, h1)
- Status : Available For Download⏎Last checked⟦ :⟧  →   : Available For Download⏎Last⟪ checked⟫ :  (0.65, h1)

#### L4 kv0 c42 (head h1) — work 0.016, rate 0.499 | cos(k, init)=0.57, cos(q, init)=0.58, cos(k, q)=+0.52

**Lens reads (trained; init in parentheses):**

- `key S`:  suicidal · Kill ·  dishwasher ·  fishermen ·  pige ·  Kill ·  smoker ·  murders  *(init:  happiness ·  drunken ·  poverty ·  sweaty ·  smoker)*
- `key S_z`:  suicidal ·  dishwasher ·  pige ·  prostit · phetamine · (sess · _bill ·  smoker  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: .”\n · ”. · .” · ”\n · ."\r\n · and · Their · "]\r\n  *(init:  abroad · Their · ometers · WHO · -machine)*
- `key R_z`: .”\n · -paying · .” · and · .")\r\n · [h · ."\r\n · /");\n  *(init:  abroad · WHO · /u · -machine · /em)*
- `query S`: (song ·  prostitute ·  fishermen · productName ·  slave ·  Slave ·  Whale · (ticket  *(init: -wage ·  debilitating ·  malt ·  poverty ·  smokers)*
- `query S_z`: (song · productName · protein ·  caliente ·  Slave ·  projectile · (ticket ·  pitcher  *(init: -wage ·  sweating ·  debilitating ·  malt · .weather)*
- `query R`: worth ·  entertained · -at · throp · -worthy · ”\n ·  form · form  *(init: -at · /sw · -sup ·  abroad ·  (%)*
- `query R_z`:  entertained · worth · -at · -worthy · -making ·  form ·  entert · form  *(init: -at · /g ·  gladly · /sw ·  (%)*

**Top keys:**

-  they typically carry large sums of money and other valu⟪ables⟫. Second
-  via balance of different activities like translation of new⟪ proteins⟫, ch
-  check their bank and credit card records for possible fraudulent⟪ transactions⟫ as a
-  about mentally and physically challenged adults and their desire for⟪ love⟫ to a
-  disease.” While the fear of eating wild-caught⟪ fish⟫ from a
-  provide a high level of service, meaning bringing their⟪ food⟫ to the
-  kg. He sold 225 kg. of rice⟪ at⟫ Rs.
- .⏎⏎You find that your neighbor’s daughter has been⟪ raped⟫ when she

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  followed by LH (Luteinizing⟦ hormone⟧  →  imulating hormone) followed by⟪ LH⟫ (  (0.52, h1)
-  The right controls visual-spatial functions such⟦ as⟧  →   The right controls visual-spatial⟪ functions⟫ such  (0.26, h1)
-  tourism venues have a “similar season to⟦ tourism⟧  →   have a “similar season to⟪ tourism⟫,”  (0.21, h1)
- ? Everyone you cared or have ever wanted⟦ to⟧  →   you really want everyone you loved⟪?⟫ Everyone  (0.44, h1)
-  high level of service, meaning bringing their⟦ food⟧  →   of service, meaning bringing their⟪ food⟫ to  (0.68, h1)
-  Brave New World, titled A Brave New⟦ World⟧  →  ) work, A Brave New⟪ World⟫,  (0.54, h1)

#### L4 kv0 c64 (head h1) — work 0.016, rate 0.489 | cos(k, init)=0.56, cos(q, init)=0.58, cos(k, q)=+0.34

**Lens reads (trained; init in parentheses):**

- `key S`: amazon · ombies · ustain · ausal ·  terrorist ·  {}", · yah · $',  *(init:  surveillance ·  pillar ·  mentor ·  patents ·  specialized)*
- `key S_z`: ausal · resco · amazon · reas · ancer · ovenant · yah ·  {}",  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: /body ·  etc · \r\n\r\n\r\n · aal · /ph · alem · ike · /fire  *(init: iod ·  (+ · ® · /C · ize)*
- `key R_z`: /fire · /body · /J · /j · /weather · /z · -like · alem  *(init:  (+ · /C · iod ·  (- · ®)*
- `query S`:  cities ·  surgery ·  surgeries ·  vegetables ·  sexuality ·  forests ·  music ·  sensors  *(init:  powerful ·  weeks ·  shimmer ·  colourful ·  powers)*
- `query S_z`:  surgery ·  surgeries ·  sexuality ·  unborn ·  Cities ·  vegetables · occus · Muslim  *(init:  powerful ·  onto ·  powers ·  freely ·  weeks)*
- `query R`: ovenant ·  migrations ·  concludes · enko · abouts ·  migrate · ark · ure  *(init:  his ·  &, · semi · &, · ops)*
- `query R_z`:  concludes ·  migrate ·  migrations · .Add ·  Exodus · NaN · ovenant ·  expulsion  *(init: &, ·  &, · semi ·  , · __,)*

**Top keys:**

- ⏎⏎proteome dynamics and control of⟪ prote⟫ostasis
-  excess⏎Prolactin excess⏎Dial⟪ysis⟫ therapy⏎
-  for marketers spanning the media & entertainment, retail,⟪ travel⟫, and
-  achieve their potential through education, environmental restoration, sustainable⟪ agriculture⟫, reliable
-  Problem of Crimes Against Tourists⏎⏎This guide addresses⟪ tourist⟫ crime,
-  3—March 2007⏎⏎⏎Escher⟪ich⟫ia coli
-  enriched classes like “Media and Communications” or “⟪Environmental⟫ Studies.”⏎⏎
- - al and social consequences. CHAPTER 20 EM⟪OTION⟫ 529

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  like “Media and Communications” or “⟦Environmental⟧  →  Media and Communications” or “⟪Environmental⟫ Studies  (0.87, h1)
- 128 products including fruit, pork, and⟦ steel⟧  →   including fruit, pork, and⟪ steel⟫ pipes  (0.80, h1)
- —March 2007⏎⏎⏎Escher⟦ich⟧  →   2007⏎⏎⏎Escher⟪ich⟫ia  (0.89, h1)
-  earlier, Google identified a vulnerability in a⟦ Google⟧  →   Google identified a vulnerability in a⟪ Google⟫+  (0.43, h1)
-  black holes exist in the centers of most⟦ galaxies⟧  →   this radiation for black holes of⟪ stellar⟫ mass  (0.26, h0)
-  Unknown⏎Dopamine excess⏎Ser⟦ine⟧  →  Dopamine excess⏎Ser⟪ine⟫ excess  (0.75, h1)

### L4 kv1

#### L4 kv1 c58 (head h3) — work 0.026, rate 0.471 | cos(k, init)=0.50, cos(q, init)=0.79, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`: ANTE · rig · wizard · _RSA · arov · NES · warz · _ABI  *(init: ==========\n · tbody · cid · Integer · eya)*
- `key S_z`: ANTE · wizard · _RSA · rig · romo · ulares · mont · licant  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: side · hist ·  M · sk · verted · sy · M · MON  *(init:  literally · face ·  faces · ogram ·  advent)*
- `key R_z`: hist · sk ·  M · side ·  auditing ·  conv · ounding · "])\n\n  *(init:  literally ·  re ·  just ·  ty ·  Jo)*
- `query S`:  Europe ·  tropical ·  scalar ·  corresponds ·  TW ·  bureaucrats · -thirds ·  Software  *(init:  car ·  Car · \ttext ·  human ·  Cloud)*
- `query S_z`: calar ·  Buffered · BLOCK ·  Breast · -thirds ·  DIRECT · CARD · Scalar  *(init:  car ·  Ice · \ttext · \tint ·  Car)*
- `query R`:  and ·  of ·  to · , ·  on ·  about ·  with · ...\n\n  *(init: , ·  and · -rich · 's ·  of)*
- `query R_z`:  to ·  of · , ·  and ·  on ·  about ·  with ·  for  *(init: , · -rich ·  and · 's ·  of)*

**Top keys:**

-  implement the above proposal, both addStoredBlock()⟪ and⟫ getAdditional
-  shiné [shi-ne] (shi-gnas⟪)⟫ and the
-  compression camouflage and other binding to Nice Breast Rival⟪ and⟫ Chest Lift
- 't take you long: Skylanders: Swap Force⟪ and⟫ Call of
- struments such as forceps, basket snares⟪,⟫ balloon dil
- 't public agencies, that makes them ...⏎⏎Private Actors⟪,⟫ Who Can
-  time period of 2017. Mega-breaches⟪ and⟫ hacking concern
-  imposing 25 percent tariffs on $34 billion worth⟪ of⟫ US goods

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎Noble Eightfold Path⏎The⟦ Five⟧  →  ⟪Psych⟫ology  (0.81, h3)
- ants.com/what-is-backcasting-and⟦-d⟧  →  ⟪Take⟫ the  (0.68, h3)
- , I will recommend using PEAR's⟦ Net⟧  →  ⟪Take⟫ the  (0.71, h3)
-  Professor, updated September 29, ⟦201⟧  →  ⟪Communication⟫ and  (0.67, h2)
-  2007;13(3):⟦520⟧  →  ⟪⏎⏎⟫Volume  (0.51, h2)
-  fertility.⏎⏎    Soya Isoflav⟦ones⟧  →   Soya Isoflavones⟪ and⟫ Vit  (0.46, h3)

#### L4 kv1 c104 (head h3) — work 0.023, rate 0.402 | cos(k, init)=0.37, cos(q, init)=0.37, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`: .\n\n\n\n\n · .\n\n\n · "\n\n\n ·  🙂\n\n · .;\n · .''\n\n · .\r\n\r\n · ,.\n\n  *(init: It ·  It · This · In ·  In)*
- `key S_z`: .;\n · .\n\n\n\n\n · 。</ · ".\n · %.\n\n · ,.\n\n · ".\n\n · .\r\n\r\n  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`:  Student ·  también ·  também ·  Yourself · eward · INGER ·  also · weis  *(init: form · forms · abin · acam · itra)*
- `key R_z`:  también ·  Student · eward ·  também · etheless · mk · weis · Student  *(init: form · forms · acam ·  Cbd ·  Lub)*
- `query S`:  wealth ·  neighbor ·  homeowners ·  warehouses ·  orphan ·  warehouse ·  owner ·  neighborhood  *(init: :I · .Find ·  bu · )(( · :D)*
- `query S_z`:  envis ·  shareholder ·  warehouses ·  neighborhood ·  homeowners ·  competitiveness ·  neighbor ·  wealth  *(init: .Find · )(( · /media · ?key · /change)*
- `query R`:  These · , ·  This · These · This · : · .black · :.  *(init: ج ·  either ·  altern ·  “ ·  feas)*
- `query R_z`: Although ·  This ·  These · .black · This · These · , · The  *(init: ج ·  altern ·  either ·  vastly ·  feas)*

**Top keys:**

-  him from the barbaric deviation of his philosophy.⏎⏎⏎⟪an⟫ilkur
-  central means by which totalitarian regimes control their populace.⏎⏎⟪To⟫ do this
- , so don't let this article discourage you!⏎⏎⟪So⟫ You Think
-  posture, and exercise may help to prevent headaches.⏎⟪It⟫ usually occurs
- -induced climate change is killing humans around the world.⏎⏎⟪More⟫ than one
-  of stones, will vary from individual to individual.⏎⏎⟪The⟫ blockage
-  no one can change unless specific conditions are met.⏎⏎⟪Bl⟫ah,
- -is-backcasting-and-difference-forecasting/⏎⏎⟪Other⟫ suggestions?⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  is a healthy way for your writing process⟦.⏎⏎⟧  →   to communicate on mutual ground.⏎⏎⟪Pre⟫under  (0.19, h3)
-  city who you have to get approvals from⟦.⏎⏎⟧  →   and Boston are not growing.⏎⏎⟪Q⟫:  (0.49, h3)
-  The patient gradually progresses toward dementia and paralysis⟦.⏎⏎⟧  →   deprivation⏎Heavy metal toxicity⏎⏎⟪Less⟫ Well  (0.47, h3)
-  to cover the development of the mobile application⟦.⏎⏎⟧  →   to distribute their video content.⏎⏎⟪"People⟫ don  (0.44, h3)
-  ever so slightly and settled down with satisfaction⟦.⏎⏎⟧  →  . Everyone perked up.⏎⏎⟪After⟫ a  (0.20, h3)
- . You report the theft to the police⟦.⏎⏎⟧  →  . You notify the police.⏎⏎⟪Your⟫ children  (0.57, h3)

#### L4 kv1 c64 (head h3) — work 0.019, rate 0.507 | cos(k, init)=0.36, cos(q, init)=0.28, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  largely ·  mainly ·  thankfully ·  understandably ·  simply ·  primarily ·  specifically ·  onstage  *(init: .EXTRA · غ · ¦wx · tesy · OUGH)*
- `key S_z`: —from · —to · —but · —in · —one · —for ·  ― ·  shortly  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: gne · уч · &nbsp · Staff · -tabs ·  Staff ·  ADS · riad  *(init: god · anno · enia ·  ITS · ripe)*
- `key R_z`: /ad · Staff ·  ADS ·  junit · gmail ·  Staff · usra · &nbsp  *(init:  concerning · 其 ·  jus ·  Maduro · }$/)*
- `query S`: …. ·  bold ·  yesterday ·  mainly ·  …. ·  rather ·  Such ·  soon  *(init: lag · +": · .\\ · ày · ">\\)*
- `query S_z`: …. ·  …. · … · ... · ,, ·  ..... ·  .... · …..  *(init: .\\ · ."\\ · lag · ;/ · ithe)*
- `query R`:  "... ·  " ·  favour · akk · été ·  its · \n\n ·  "**  *(init:  preced ·  "... · icable · utra · PWM)*
- `query R_z`:  " · 好 ·  "... ·  Wel ·  somewhat ·  "& · été ·  strictly  *(init:  preced · PWM · +"</ ·  as ·  empowering)*

**Top keys:**

-  AM⏎⏎Winter in Mumbai is something to celebrate.⟪ To⟫ savour
-  is in the midst of a data renaissance.⟪ For⟫ many years
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  which nothing, not even light, can escape.⟪ The⟫ theory of
-  were under the influence of a Uranus transit.⟪ When⟫ Uranus
-  timeframes to roughly gauge bias of market now.⟪ Similarly⟫, if
-  and score board that showcase local high school teams.⟪ Each⟫ month,
-  days if you are an avid fan of cocktails.⟪ In⟫ many classic

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  • Show author(s) (2022⟦).⟧  →  (s) (2022).⟪ An⟫ amph  (0.97, h3)
- . 2007;13(3⟦):⟧  →  7;13(3):⟪520⟫.⏎  (0.85, h3)
-  independence on 14 May 1948⟦,⟧  →  14 May 1948,⟪ American⟫ President  (0.97, h3)
- ary Surgery ¦ Salivary Gland⟦⏎⟧  →  oscopic Salivary Surgery ¦⟪ Sal⟫iv  (0.41, h3)
-  Of The Week (August 3,⟦ ⟧  →   (August 3, ⟪201⟫3  (0.89, h3)
-  Rock Lee/Otona wa Wakatte⟦ ⟧  →  ami Monogatari⏎⏎⟪Would⟫ love  (0.73, h3)

#### L4 kv1 c70 (head h3) — work 0.019, rate 0.381 | cos(k, init)=0.32, cos(q, init)=0.09, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe ·  unfortunately ·  the ·  apparently ·  Basically · However ·  evidently · nThe  *(init: )))\n\n\n · ".\n\n\n\n · ))\n\n\n · ")\n\n\n · )\r\n\r\n\r\n)*
- `key S_z`: fully · From · ense · fed · ast · \u200b\u200b · izzare · eping  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`:  slightest ·  she ·  latest · ...] ·  sorry ·  future · egra · —is  *(init:  Fir · gia · ABEL ·  fir · nas)*
- `key R_z`:  sorry · —is ·  does ·  Z · QL ·  Brent ·  frustrating ·  Doom  *(init:  Fir · (errno ·  fir ·  nth ·  fue)*
- `query S`:  yn ·  VF ·  inter ·  intra ·  regional · \tpost ·  intr ·  migrant  *(init: ков · .digest · /MPL · ("================ · ","",")*
- `query S_z`:  yn ·  VT · \tpt · \tbr · \tpost ·  VF ·  OF · _val  *(init: .digest · ков · .Console · serialized · /MPL)*
- `query R`:  and · , ·  for ·  this ·  either · -sub ·  to · -related  *(init: ataka · atak · ———————————————— · andan · ————————)*
- `query R_z`:  and · , ·  for · -sub ·  this ·  to ·  either · -related  *(init: 文字 ·  bigotry · -------------- · }} · .f)*

**Top keys:**

-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  take to address the problem and to evaluate responses.⟪ The⟫ guide addresses
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  to blockage of the salivary duct.⟪ The⟫ blockage
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  straightforward profile without a ton of text, but with⟪ the⟫ endorsements,
-  optimistic view of how much their business is worth.⏎⏎⟪Here⟫ are five
-  dropped" messages in the namenode log.⟪ The⟫ namen

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ogenesis in S. cerevisiae.⟦ e⟧  →  ⟪•⟫ E  (0.58, h3)
- Brazil edition only)⏎  4.⟦ Stard⟧  →  ⟪K⟫ur  (0.71, h3)
-  by a lack of Vitamin B3 (⟦ni⟧  →  ⟪Thursday⟫,  (0.51, h3)
-  and E3 early warning aircraft, and⟦ C⟧  →   ‘civilian’ contractors.⟪ The⟫ Pal  (0.33, h3)
-  major players such as Speedway, Hess,⟦ Sun⟧  →  ⟪What⟫ Are  (0.75, h3)
- , I will recommend using PEAR's⟦ Net⟧  →  ⟪Take⟫ the  (0.71, h3)

### L4 kv2

#### L4 kv2 c25 (head h4) — work 0.030, rate 0.418 | cos(k, init)=0.33, cos(q, init)=0.41, cos(k, q)=+0.45

**Lens reads (trained; init in parentheses):**

- `key S`: }\r\n\r\n · \n  \n · };\n\n ·  ();\n · `;\n · `;\n\n ·  }\n\n ·  }\r\n\r\n  *(init:  '';\n\n ·  "";\n\n · .\n\n\n\n · }\n\n\n\n · ".\n\n\n\n)*
- `key S_z`: `;\n · ，\n · }`;\n ·  ();\n · `;\n\n ·  };\n · \n  \n ·  }\n\n  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: \xa0 · \xa0\xa0 · kar · \xa0\xa0\xa0\xa0\xa0\xa0\xa0 ·  \xa0 \xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \u200b\n\n · \xa0\xa0\xa0  *(init: uml · oop · .nasa · aktion · hift)*
- `key R_z`: kar ·  Naturally ·  \\\n\n · ]\n\n · .*\n\n · ].\n\n · .art · .legend  *(init: oop ·  Windows ·  Detected · uml · .nasa)*
- `query S`: \n                \n · \t   \n · __))\n · [\n ·           \r\n ·    \r\n · \n            \n · \t\t\t\n  *(init:  Industrial ·  industrial ·  Carousel · .Ret ·  boiler)*
- `query S_z`: \n                \n · ();\n · (),\r\n · ++){\n · [\n · \t   \n ·     \r\n ·     \n  *(init:  /></ ·  Carousel · .Ret · ************************************************************************ ·  boiler)*
- `query R`:  yourselves ·  Your · alle ·  yourself ·  Outputs · .ud ·  myself · Your  *(init: }-> · .ud ·  Result · returns ·  taxpayers)*
- `query R_z`: 91 · .ud ·  Outputs ·  输出 ·  nickel · LEAN ·  Your · alle  *(init:  taxpayers · returns ·  theano · }-> ·  Result)*

**Top keys:**

-  facts about sustainable fisheries and farmed seafood, etc⟪.⏎⏎⟫haag
-  save him from the barbaric deviation of his philosophy⟪.⏎⏎⏎⟫anilk
- ceptions that cause schizophrenia is shown in the table below⟪.⏎⏎⟫Causes
-  to disagree,' settling their differences as friends and allies⟪.⏎⏎⟫    At
-  health, however, can cause serious complexes in males⟪.⏎⏎⟫deca
-  a result, our perceptions are clouded by expectations⟪.⏎⏎⟫The customary
-  to talk about how to earn cryptocurrencies, firewood⟪.⏎⏎⏎⟫2.
-  to be that person they look up to". ⟪⏎⏎⟫Tru

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  center of the flower that holds the pollen⟦.⏎⏎⏎⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.43, h4)
-  from the barbaric deviation of his philosophy⟦.⏎⏎⏎⟧  →   barbaric deviation of his philosophy⟪.⏎⏎⏎⟫an  (0.96, h4)
-  about how to earn cryptocurrencies, firewood⟦.⏎⏎⏎⟧  →   to earn cryptocurrencies, firewood⟪.⏎⏎⏎⟫2  (0.95, h4)
-  and the companies direct costs would decrease significantly⟦.⏎⏎⟧  →   companies direct costs would decrease significantly⟪.⏎⏎⟫Overall  (0.33, h5)
- , if each packet weighs 1kg⟦?⏎⏎⏎⏎⏎⏎⟧  →  27 kgs. Of rice⟪?⏎⏎⏎⏎⟫⏎⏎⏎  (0.18, h4)
- , which are easy enough to live with⟦.⏎⏎⏎⟧  →   are easy enough to live with⟪.⏎⏎⏎⟫Much  (0.86, h4)

#### L4 kv2 c11 (head h5) — work 0.026, rate 0.518 | cos(k, init)=-0.06, cos(q, init)=-0.16, cos(k, q)=+0.46

**Lens reads (trained; init in parentheses):**

- `key S`:  primarily ·  guys ·  kinds ·  decisions ·  predictable · identify ·  understandably ·  ostensibly  *(init: /is · /( · kept ·  BEEN · /)*
- `key S_z`: /account ·  placing · \tname ·  specials ·  presence ·  Presence · identify · inspect  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: zech · iap · atrice · iddleware · ilos · iare · .ua · modo  *(init: ither · lan · fit · between · ось)*
- `key R_z`: zech ·  insn · iap ·  fiberglass ·  Throws · .the ·  € · iare  *(init:  ??? ·  plenty ·  Squ · ret ·  played)*
- `query S`: */\n\n · —\n\n · ),\n\n · /", · """\n\n · "},\n · )},\n · '),\n\n  *(init: П ·  П ·  Luft · Mult ·  NGOs)*
- `query S_z`: /", · IMITER · "},\n · %B · )},\n · —\n\n · %;\n · ?\n  *(init: П · ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~ · ポ · _idxs · ~~~~~~~~~~~~~~~~)*
- `query R`: ront · inar · ATE · ök · pets · .Execute · atura · /Product  *(init:  squid ·  secrets ·  Sind · ducted · arms)*
- `query R_z`: /Product · pets · (API · ök · .execute ·  Doctrine ·  Armen · .Execute  *(init:  squid ·  assistance ·  assistants ·  sufficiently ·  Sind)*

**Top keys:**

-  of ⏎      time. The mentioning of the command⟪ sends⟫ shivers
- ) from one imap server to another , without any⟪ data⟫ loss.⏎⏎
- In technical analysis, we may use confluence of⟪ direction⟫ for 
- " is an inadequate and misleading diagnosis."Disper⟪ceptions⟫ of unknown
- : Gupta et al. raise important issues regarding molecular⟪ profiling⟫ as an
-  is preposterous. First of all, his⟪ attitude⟫ towards women
- This guide addresses tourist crime, beginning by describing the⟪ problem⟫ and reviewing
- ostasis⏎⏎Each cell must keep millions of⟪ protein⟫ molecules properly

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  materials to sort it out. In the⟦ event⟧  →   sort it out. In the⟪ event⟫ that  (0.77, h5)
-  choice should slide off like water off a⟦ duck⟧  →   slide off like water off a⟪ duck⟫'s  (0.65, h4)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  , TX -- (SBW⟪IRE⟫)  (0.81, h4)
- , “it expects what never was and⟦ never⟧  →   “it expects what never was⟪ and⟫ never  (0.40, h5)
-  any data loss.⏎⏎share¦improve⟦ this⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (0.67, h4)
-  within a few weeks, rarely persists for⟦ many⟧  →  generally resolves spontaneously within a⟪ few⟫ weeks  (0.62, h5)

#### L4 kv2 c82 (head h5) — work 0.018, rate 0.493 | cos(k, init)=0.39, cos(q, init)=0.26, cos(k, q)=+0.44

**Lens reads (trained; init in parentheses):**

- `key S`:  })\n\n\n · ()")\n ·  ----------------------------------------------------------------------\n · ...">\n · …\n\n\n · "}\n\n · __)\n\n\n ·  ^=  *(init:  today ·  recently ·  soon ·  basically ·  lately)*
- `key S_z`:  ^= · ()")\n · loo · ANTE · ерж · ITHUB · _pll · .parametrize  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`:  herself · ressing · ся ·  Pitt · dig · >All ·  myself ·  ourselves  *(init:  you · , ·  where ·  someone ·  from)*
- `key R_z`: ressing ·  Pitt · dig · ся · pillar · -facing · hof · >All  *(init: , ·  where ·  you ·  when ·  that)*
- `query S`:  freaking ·  weird ·  abound ·  Honestly ·  hopefully ·  oasis ·  soon ·  hope  *(init:  gets ·  paved ·  weird ·  freaking ·  camping)*
- `query S_z`:  freaking ·  Honestly ·  PLEASE ·  freak ·  oasis ·  brav ·  annoy ·  abound  *(init:  paved ·  gets ·  why ·  pops ·  Seriously)*
- `query R`:  it ·  com · ely · cribed ·  saying ·  telling ·  labor ·  people  *(init:  already ·  ago · lick ·  crem · berger)*
- `query R_z`:  com ·  it · cribed ·  a ·  telling ·  tell ·  tells ·  skip  *(init:  crem ·  ago ·  already · 506 ·  Conveyor)*

**Top keys:**

-  level — men who could think and act independently.⟪ The⟫ totalitarian system
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  in Atlanta and only two in St. Louis.⟪ The⟫ different counties
-  and go over and talk and what not, in⟪ the⟫ middle of
-  now a $1.5 billion dollar franchise.⟪ The⟫ company just
- , it is unlikely you would die from it.⟪ The⟫ general consensus
-  your link it does not sound applicable at all.⟪ The⟫ market cares

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  possible to mechanize the lower leadership.⟦ As⟧  →   one man. . . .⟪ Earlier⟫ dict  (0.11, h5)
-  bitter which he showed he was, was⟦ a⟧  →   him to be bitter which he⟪ showed⟫ he  (0.26, h4)
-  them to be gone for good... Do⟦ you⟧  →   to protect? Do you want⟪ them⟫ to  (0.06, h5)
- ., 67Kgs., 42⟦ K⟧  →   is recorded as 54 K⟪gs⟫.,  (0.12, h5)
- ers for headache for more than a couple⟦ of⟧  →   headache for more than a couple⟪ of⟫ days  (0.25, h5)
-  not expressing your potential or in case you⟦ are⟧  →  its. If your life is⟪ not⟫ expressing  (0.27, h5)

#### L4 kv2 c117 (head h4) — work 0.017, rate 0.434 | cos(k, init)=0.28, cos(q, init)=0.28, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`: -other · atch · Thread · _HAS ·  NOW ·  🙂\n\n · _about · Grad  *(init:  today ·  guys ·  thankfully ·  tonight ·  hopefully)*
- `key S_z`: یر ·  MASK · raquo · pleted · _HAS · atch · _issues · ’:  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: ?\n\n\n · ?\n\n\n\n · ale ·  cis · \r\n\r\n\r\n · bet ·  —\n\n ·  multitude  *(init: \xa0\n ·  \n ·   \n · -box · \xa0)*
- `key R_z`:  cis ·  tx ·  Coaching · さ ·  associ · bet · ale · ~\n\n  *(init:   \n ·  \n · -box · .Department ·   \n\n)*
- `query S`:  Soon ·  wisely · Soon ·  soon ·  looming ·  jaws ·  chic ·  flurry  *(init:  mentioned ·  fauna ·  \t\n ·  sincerely ·  mainly)*
- `query S_z`: conde · raise · lad · éal · lobals · langs · ection · _vis  *(init:  ∈ ·  \t\n · て · \t \n · 项)*
- `query R`: alle ·  Regular · bi · ideo · }¦ · he ·  regular ·  ¦  *(init: archive ·  [\n\n · [H · bon · +\n\n)*
- `query R_z`: alle · bi ·  Regular · (xpath · }¦ ·  "¦ · BI · Buy  *(init: [H · archive ·  [\n\n · The · [ID)*

**Top keys:**

-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
- ” is the Most Ridiculous Thing I’ve⟪ ⟫Heard
-  OR⏎⏎Center for Problem-Oriented Policing⟪⏎⏎⟫Powerd
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- 2012⏎⏎Gracen's 4th Birthday⟪!⏎⏎⟫On April
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
-  Free Speech, and Other Things People Don't Get⟪⏎⏎⟫By William
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  thank you, Indian Idol!⏎⏎⏎megan⟦ said⟧  →  , Indian Idol!⏎⏎⏎megan⟪ said⟫...⏎⏎  (0.35, h4)
- 719 852 1023?⏎⏎⏎⏎⏎⏎⏎⟦How⟧  →  Apt⟪itude⟫ -  (0.35, h4)
- ' skills with a simple click, seems⟦ too⟧  →   For LinkedIn's Endorsements⟪⏎⏎⟫David  (0.49, h4)
-  do it!' and then it happened".⟦ ⟧  →  !' and then it happened".⟪ ⟫⏎⏎  (0.90, h5)
-  would continue to prioritize cybersecurity and data privacy⟦.⏎⏎⟧  →  rief of Year 2018⟪⏎⏎⟫As  (0.51, h4)
-  the Most Ridiculous Thing I’ve⟦ ⟧  →   Ridiculous Thing I’ve⟪ ⟫He  (0.92, h5)

### L4 kv3

#### L4 kv3 c117 (head h7) — work 0.025, rate 0.412 | cos(k, init)=0.67, cos(q, init)=0.59, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`: '''\r\n · \n\n\n\n\n\n\n\n\n · ({\r\n · """\r\n · (){\n\n · """\r\n\r\n ·   \n  \n · \n\n\n\n\n\n\n  *(init:  LJ · okay · (s ·  tonight ·  Global)*
- `key S_z`: ({\r\n · '''\r\n ·  {\r\n ·  {\n · (){\n\n · ',\r\n ·  {\n\n · </  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`:  Proposed · tran · sla · isha ·  ↓ · *: ·   \n ·  così  *(init:   \n ·   \n\n · ajs · ?\n\n\n\n · illard)*
- `key R_z`: :N ·  concise ·  Proposed · ¦null · *N · <table ·  Publication ·  ↓  *(init:   \n ·   \n\n ·  College · ajs ·  litres)*
- `query S`:               \n ·  THIS · lox · 06 · 08 · 03 ·  This · 07  *(init:  thereafter ·  miscellaneous ·  Therefore ·  fauna ·  tonight)*
- `query S_z`: Showing ·               \n · \\s · lox · (QWidget · raise · )(\n · _drop  *(init:  hereby ·  thereafter ·  $($ ·  [{ ·  miscellaneous)*
- `query R`:  Discussion · Discussion · ? · ...] · ...]\n\n · HS · ?] · ...  *(init:  centers ·  yourselves · ify · OLA · he)*
- `query R_z`: Discussion ·  Discussion ·  FS · fname ·  GS ·  -->\n\n ·  discusses ·  MOS  *(init:  ;) ·  centers ·  :) · _literal · [J)*

**Top keys:**

-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
-  13(3), 520.⏎⏎To the⟪ Editor⟫: Gupta
-  at Albany, SUNY⏎Site Menu ▼⟪⏎⏎⟫Crimes
-  Integral · Esoteric · Meditation⏎⏎Part of a⟪ series⟫ on⏎⏎⏎
-  Youtube Layout⏎⏎⏎Austin, TX -- (SBW⟪IRE⟫) --
-  a legal issue and/or a location⏎⏎Find a⟪ Lawyer⟫⏎⏎More
-  $1000⏎up to 92%⏎Minimum⟪ deposit⟫⏎only
-  without any data loss.⏎⏎share¦improve this⟪ question⟫⏎⏎2

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  if it was a production server.)⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.46, h7)
- -forecasting/⏎⏎Other suggestions?⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.75, h7)
- , you'll find more options.⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.54, h7)
- .⏎⏎More information can be found at⏎⏎⟦About⟧  →  , TX -- (SBW⟪IRE⟫)  (0.47, h7)
-  lock⏎⏎⏎⏎    • Type: Bug⏎⟦   ⟧  →  Uploaded⟪ image⟫ for  (0.47, h7)
-  values, deep friendship and mutual respect.⏎⏎⏎⟦ ⟧  →   deep friendship and mutual respect.⏎⏎⏎⟪ ⟫ •  (0.79, h7)

#### L4 kv3 c125 (head h7) — work 0.018, rate 0.450 | cos(k, init)=0.03, cos(q, init)=0.47, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  the ·  The · the · The · …the · -the · ANTE ·  THE  *(init:  today ·  recently ·  officially ·  soon ·  basically)*
- `key S_z`: .parametrize · ANTE · caf · totalCount · _pll · __', · , · pps  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`:  rest · ither · irling ·  original · -) · )” · ])** · ).</  *(init: , · \xa0 ·  someone ·  from ·  you)*
- `key R_z`: ither · .), · .) ·  devil ·  forth ·  Pitt · ICIAL ·  bach  *(init: , ·  from ·  someone ·  you ·  that)*
- `query S`:  understandably ·  thankfully ·  weird ·  ironically ·  admittedly ·  strangely · maybe ·  oddly  *(init:  freaking ·  officially ·  paved ·  basically ·  blatantly)*
- `query S_z`:  dentro ·  admittedly ·  legitimately ·  horrend ·  thankfully ·  ironically ·  dangerously ·  fallback  *(init:  paved ·  Seriously ·  freaking ·  sangat · .toLowerCase)*
- `query R`: .“ ·  organisations · avo · .\\" · ano · ev · .” · bit  *(init:  industries · lick · odor ·  crem ·  once)*
- `query R_z`: .“ · .And · ." · spd · ."),\n ·  ó · .\\" · >.\n  *(init:  crem ·  industries · _chr ·  stark · _sm)*

**Top keys:**

- id flower has a solid column in the center of⟪ the⟫ flower that
-  and go over and talk and what not, in⟪ the⟫ middle of
-  now a $1.5 billion dollar franchise.⟪ The⟫ company just
- able, shi, and in the case of⟪ the⟫ Sanskrit
-  child does not come home at night. You call⟪ the⟫ police.⏎⏎
-  toop surface all the way through the holes in⟪ the⟫ frame.⏎⏎⏎
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
- . What was that? It just stood there in⟪ the⟫ middle of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  drama. The interesting parts were few and⟦ far⟧  →   The interesting parts were few and⟪ far⟫ between  (0.60, h7)
-  meant for vintage-era hockey. What-the⟦-⟧  →   vintage-era hockey. What-the⟪-⟫#@  (0.51, h7)
- , [new sites are] few and⟦ far⟧  →  new sites are] few and⟪ far⟫ between  (0.34, h7)
- , giving the film its authenticity, also⟦ its⟧  →   the film its authenticity, also⟪ its⟫ imper  (0.33, h7)
-  used this service, so I can't⟦ really⟧  →   service, so I can't⟪ really⟫ comment  (0.20, h7)
-  out, small wiggles from side⟦ to⟧  →  , arms out, small w⟪igg⟫les  (0.45, h7)

#### L4 kv3 c76 (head h7) — work 0.016, rate 0.520 | cos(k, init)=-0.07, cos(q, init)=-0.07, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably ·  anywhere ·  kinds ·  currently ·  guys ·  obviously ·  thankfully ·  admittedly  *(init: ень ·  helium · ermint · adius · ))),)*
- `key S_z`: self ·  lugar · Called · -now · title · Still · still ·  peu  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: atrice · apolis · istra ·  ₹ ·  volta ·  Coun ·  \n ·  ≠  *(init:  ditch · GER · dest · half ·  hopeful)*
- `key R_z`:  ₹ ·  ≠ · atrice ·  € ·  Québec ·  Refer · naz ·  chees  *(init:  ditch ·  hopeful ·  Removed · GER · half)*
- `query S`: %B · ypo · !).\n\n · ']\r\n\r\n · "))\n\n ·  })\n\n\n · )"\n\n · __()\n\n  *(init: \ufeff\n\n · """\r\n\r\n · ！\n\n · ♪\n\n · …\n\n\n)*
- `query S_z`: %B · ypo · `( · rze · že · orget · .splitext · ``  *(init: \ufeff\n\n ·  ;- · IDADE · .absolute · ♪\n\n)*
- `query R`: ront · oute · rente · oose · uetype · /Math · utable ·  vaccinated  *(init: entities · eness ·  myself · rede · arl)*
- `query R_z`: ront · xdd · (static · .freeze ·  vaccinated · xee ·  Osborne · .UserName  *(init:  would · entities · eness ·  Stir · arl)*

**Top keys:**

-  Store Concepts Paper FIN 571 Guillermo Furniture Store⟪ Concepts⟫ Paper Son
-  often <<⏎⏎Shiritsu Ebisu Chuug⟪aku⟫ – Go
-  is Hall on wheels...⏎⏎It's almost as if⟪ Taylor⟫ Hall is
- Is there a website to advise you when best to⟪ take⟫ si and
-  responsible for misogynism in India is preposterous⟪.⟫ First of
-  knowing you guys" i cough before ending the call⟪.⟫ "i
-  announce the launch of their Indiegogo project⟪ for⟫ "Mart
-       hope that one day, the QB.EXE⟪ help⟫ file will

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  should slide off like water off a duck⟦'s⟧  →   slide off like water off a⟪ duck⟫'s  (0.46, h6)
-  out, small wiggles from side⟦ to⟧  →   arms out, small wigg⟪les⟫ from  (0.19, h6)
-  to sort it out. In the event⟦ that⟧  →   sort it out. In the⟪ event⟫ that  (0.39, h7)
- , “it expects what never was and⟦ never⟧  →   Jefferson, “it expects what⟪ never⟫ was  (0.31, h6)
-  drama. The interesting parts were few and⟦ far⟧  →   The interesting parts were few and⟪ far⟫ between  (0.60, h7)
-  I could be wrong, but I wouldn⟦'t⟧  →   secure of all options -- I⟪ could⟫ be  (0.13, h6)

#### L4 kv3 c118 (head h6) — work 0.014, rate 0.465 | cos(k, init)=0.39, cos(q, init)=0.37, cos(k, q)=+0.44

**Lens reads (trained; init in parentheses):**

- `key S`:  buildings ·  city ·  town ·  City ·  downtown ·  campus · -city ·  building  *(init:  nightclub ·  inflatable ·  Jeep ·  Sunderland ·  Pizza)*
- `key S_z`: .maps ·  Maze ·  Gotham ·  City ·  town · city ·  city ·  buildings  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: -area ·  Visitors ·  map ·  Located · area · areth ·  arcade · its  *(init:  its · side ·  Its · theme ·  visuals)*
- `key R_z`: -area ·  civic ·  Visitors ·  plaza ·  arcade ·  residents ·  map · -city  *(init: 全 ·  visuals ·  imagery · theme ·  its)*
- `query S`:  Downtown ·  parking ·  situated ·  facade ·  residents ·  shoreline ·  downtown · maze  *(init:  soundtrack ·  scen ·  sanctuary ·  gala ·  keypad)*
- `query S_z`: maze ·  Downtown ·  centro ·  parking ·  Tower ·  shoreline · Located ·  situated  *(init:  soundtrack ·  scen ·  keypad · .visible ·  surreal)*
- `query R`:  residents ·  town · inden ·  site ·  city ·  tower · physics ·  tenants  *(init:  Magick ·  poco · onne · lettes · addons)*
- `query R_z`:  residents ·  tenants · inden ·  city ·  town ·  residential ·  Autodesk ·  tower  *(init:  addons ·  Ary ·  Magick ·  addon ·  Cro)*

**Top keys:**

-  my clothes, and I head towards Fureai⟪ Park⟫.⏎⏎Confirm
-  Maybe if she could find another way to the first⟪ floor⟫. Where
-  in a Montreal choir room at Muse, an arts⟪ center⟫ for the
-  L 2 0 1 4 Each⟪ location⟫ features a
-  police.⏎⏎You see a suspicious character walking across private⟪ property⟫, looking
-  Android devices, but the application also integrates with a⟪ website⟫ that serves
- , San Francisco or Seattle, try building [a⟪ store⟫] and
-  the Saskatchewan government, the Canadian military is partnering with⟪ Regina⟫’s Public

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  way.⏎There was a window just above⟦ a⟧  →  There was a window just above⟪ a⟫ garage  (0.37, h7)
- .⏎⏎You see a suspicious character walking across⟦ private⟧  →   see a suspicious character walking across⟪ private⟫ property  (0.61, h7)
-  is around, I walk through the hidden⟦ passage⟧  →   around, I walk through the⟪ hidden⟫ passage  (0.25, h7)
-  it failed miserably. Seattle's Public⟦ Stadium⟧  →  -recent) lawsuit against the⟪ Seattle⟫ Seahawks  (0.33, h7)
-  our local seafood supplier, is located in⟦ Oak⟧  →   seafood supplier, is located in⟪ Oak⟫ Island  (0.32, h7)
-  security flaw in Facebook’s “View As⟦”⟧  →   attackers exploited a security flaw in⟪ Facebook⟫’s  (0.76, h7)

### L4 kv4

#### L4 kv4 c82 (head h8) — work 0.016, rate 0.582 | cos(k, init)=0.40, cos(q, init)=0.40, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`:  Weinstein ·  dearly ·  knowledgeable ·  nowadays ·  understandably ·  considerable · ücken · istica  *(init:  understandably ·  HUGE ·  angst ·  arguably · -esque)*
- `key S_z`:  Weinstein ·  instanceof · istica · .hardware ·  incontro · ücken · ное · indhoven  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: olicited ·  matter ·  xo · öst · eparator · 辑 · alfa · overe  *(init: \xa0 · \xa0\xa0\xa0 · \xa0\xa0 ·  \xa0 · \ufeff)*
- `key R_z`: olicited ·  xo ·  tear ·  matter · öst · _creation · eparator · logout  *(init: \xa0 ·  When · \xa0\xa0\xa0 · that · When)*
- `query S`:  kinda ·  continual ·  sizable ·  believable ·  nowadays ·  supposedly ·  beforehand ·  astounding  *(init:  basically ·  somehow ·  questionable ·  constantly ·  supposedly)*
- `query S_z`:  beforehand ·  afterwards ·  continual ·  sizable ·  instantiate ·  noteworthy ·  believable ·  kinda  *(init:  somehow ·  questionable ·  automatically ·  devoid ·  basically)*
- `query R`: \xa0 ·  together ·  afterward ·  ( ·  very ·  much ·  (> ·  amongst  *(init: \xa0 · ling ·  [...]\n\n · Upon ·  when)*
- `query R_z`:  very ·  much ·  as ·  together ·  ( ·  amongst ·  that · \xa0  *(init: Upon · When ·  when ·  literally · ling)*

**Top keys:**

-  is no aberration.⏎The Biblical story of creation⟪ itself⟫ assigns secondary
-  hard top veneer, it goes into a land⟪ of⟫ mush.
-  and whose value is greater than that of their assets⟪ alone⟫.⏎⏎A
- fitting if you search for minor variables like this⟪.⟫ – 
- . Signing him to be a backup for injury-pr⟪one⟫ Furcal
-  saying "You must be from God because Your teachings⟪ are⟫ first-rate
-  the music, but his body heaved ever so⟪ slightly⟫ and settled
-  were deprived of independent thought. It was thereby possible⟪ to⟫ subject them

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  modern methods of communication, it is possible⟦ to⟧  →   of communication, it is possible⟪ to⟫ mechan  (0.55, h8)
-  veneer, it goes into a land⟦ of⟧  →  , it goes into a land⟪ of⟫ mush  (0.99, h8)
-  Activision has coming to retail this year⟦.⟧  →   has coming to retail this year⟪.⟫ It  (0.94, h8)
-  activities if you have a tension-type headache⟦.⟧  →   you have a tension-type headache⟪.⟫ But  (0.95, h8)
-  in general experienced a higher proportion of deaths⟦;⟧  →   experienced a higher proportion of deaths⟪;⟫ notable  (0.98, h8)
-  if you search for minor variables like this⟦.⟧  →   search for minor variables like this⟪.⟫ –  (0.98, h8)

#### L4 kv4 c11 (head h8) — work 0.016, rate 0.406 | cos(k, init)=0.14, cos(q, init)=0.07, cos(k, q)=+0.37

**Lens reads (trained; init in parentheses):**

- `key S`: …) · 'll ·  \\"" ·  ""). · /") · ...) ·  ;) ·  ""  *(init: 'H · Set · 'o · point ·  Custom)*
- `key S_z`: …) ·  \\"" ·  ""). · ...) · /'. · ". ·  !" · '.  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: 们 · IRC · CK ·  \xa0 \xa0 · etc · PEC · @$ · \xa0\xa0\xa0  *(init: ...\n\n\n · ...\n · ...\n\n · rid · ...,)*
- `key R_z`:  TCP ·  :-) ·  FTP ·  ком · TCP ·  Would · @$ · *$  *(init:  tert · ...\n\n\n · rid · (... · Strange)*
- `query S`:  Group · \t\t\t\t\n ·  document ·  group ·  Flag ·  实 · rag · >().  *(init:  inventive ·  continual ·  weighting ·  constructed ·  afterwards)*
- `query S_z`: >(). ·  * · *\n · '. ·  ... · \t\t\t\t\n ·  ........ · '  *(init:  inventive ·  weighting ·  continual ·  informatie ·  afterwards)*
- `query R`: ateau ·  yourselves · oo · tie · mont · dio · Eval · y  *(init:  (> ·  again ·  together · © ·  ([)*
- `query R_z`: Eval · ateau · oo · Joint · _episode · 도 · Poly · tie  *(init: .The ·  (> · 39 ·  again ·  ([)*

**Top keys:**

-  I don't ovulate till after day 20⟪.⏎⏎⟫Any advice
-  habit, we drink something warm and herbal before bed⟪).⏎⟫In the
-  find a way⏎To get to you some day⟪.⏎⟫Oh,
-  you want. But you will not always have Me⟪."⟫ Nothing at
-  'let's do it!' and then it happened⟪".⟫ ⏎⏎
- true to his Jain philosophy of inwardly directed violence⟪).⏎⏎⟫Unfortunately,
-  of the flowers to identify lilies and orchids⟪.⏎⏎⏎⟫    L
-  TV works. It's what we're used to⟪."⏎⏎⟫The Mart

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  their 40s or 50s⟦.⏎⟧  →  40s or 50s⟪.⏎⟫Increased  (0.94, h8)
-  means by which totalitarian regimes control their populace⟦.⏎⏎⟧  →   which totalitarian regimes control their populace⟪.⏎⏎⟫To  (0.97, h8)
-  optimistic and pessimistic at the same time⟦.⏎⏎⟧  →   pessimistic at the same time⟪.⏎⏎⟫A  (0.96, h8)
-  their lives and as their activity level varies⟦.⏎⏎⟧  →   and as their activity level varies⟪.⏎⏎⟫A  (0.90, h8)
-  accepted that challenge and I will continue everyday⟦".⏎⏎⟧  →   challenge and I will continue everyday⟪".⏎⏎⟫These  (0.83, h8)
-  two for young men with unisex names⟦.)⏎⏎⟧  →   young men with unisex names⟪.)⏎⏎⟫This  (0.97, h8)

#### L4 kv4 c64 (head h8) — work 0.015, rate 0.432 | cos(k, init)=0.36, cos(q, init)=-0.14, cos(k, q)=-0.54

**Lens reads (trained; init in parentheses):**

- `key S`: \tb · \tB ·  sm · \tp ·  sp · Ch ·  Sc ·  br  *(init: :C · -O · (m · .T · \tT)*
- `key S_z`: \tb · _ch ·  med ·  Sc ·  sc · Ch ·  sp ·  Med  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: board · eter · bs · em · iter · alyze · uzzi · est  *(init: est · os · tr · iter · pl)*
- `key R_z`: em · ders · ifies · ded · bs · board · red ·  Perm  *(init: ., · os · tr · pl · cur)*
- `query S`: itulo · /***************************************************************************\n · )!= · atre · theorem · TableView · Wilson · aussian  *(init: "}\n\n ·  })\n\n\n · \')")\n · )'],\n · ())))\n)*
- `query S_z`: itulo · atre · /***************************************************************************\n · )!= · >:: · STITUTE ·  >:: · theorem  *(init: . · \n\n · ?\n\n · .\n\n · .\n)*
- `query R`: auge ·  alot · jo · ogy · jak ·  Upon · (Menu · ORIZONTAL  *(init: rir · anas · AO · -Assad · ddl)*
- `query R_z`:  alot · (Menu · auge ·  crawler · ORIZONTAL · ISTRIBUT ·  Upon ·  %(  *(init: rir ·  Lil · -Assad · AO · xAF)*

**Top keys:**

-  no one can change unless specific conditions are met.⏎⏎⟪Bl⟫ah,
-       could conclude, that maybe he just didn't⟪ EN⟫JOY
-  Albany, SUNY⏎Site Menu ▼⏎⏎⟪Cr⟫imes Against
-  yeah.⏎Now can’t you hear me call?⏎⏎⟪Sh⟫ake some
-  Oct / Nov 2009⏎⏎Pin It⏎⏎⟪FR⟫FI 
-  unselfishly and achieve great heights beyond imagination.⟪ Tr⟫u Def
- ser have fueled speculation about where growth--both through⟪ M⟫&A and
-  is not going to get any better anytime soon.⏎⏎⟪V⟫esa is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ):520. doi:10.320⟦1⟧  →  . doi:10.320⟪1⟫/e  (1.00, h8)
- isu Chuugaku — solarblade @⟦ ⟧  →  ugaku — solarblade @⟪ ⟫6  (0.97, h8)
- ⏎Order: Lepidoptera⟦⏎⟧  →  : Lepidoptera⟪⏎⟫Family  (0.66, h8)
-  balance me out?⏎no reactions⏎⏎comments⟦ (⟧  →   out?⏎no reactions⏎⏎comments⟪ (⟫7  (1.00, h8)
- Austin, TX -- (SBWIRE⟦)⟧  →   TX -- (SBWIRE⟪)⟫ --  (0.99, h8)
-  has, huh?)⏎⏎While we're here⟦,⟧  →   huh?)⏎⏎While we're here⟪,⟫ four  (0.96, h8)

#### L4 kv4 c120 (head h9) — work 0.015, rate 0.503 | cos(k, init)=0.44, cos(q, init)=0.23, cos(k, q)=+0.50

**Lens reads (trained; init in parentheses):**

- `key S`:  counter · /var ·  Moreover ·  ca ·  optarg ·  invol · sofar · .Arg  *(init:  sm · \tp · (m ·  AN · \tt)*
- `key S_z`:  optarg · /var · .second ·  counter · .Arg · /vnd · ron ·  ade  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: .\n\n ·  what ·  there ·  it ·  them ·  when ·  their ·  how  *(init: chas · ars · arm · per · est)*
- `key R_z`:  it ·  there ·  what · .\n\n ·  them ·  when ·  how · .\n  *(init: per · chas · ar · ce · ars)*
- `query S`:  bliss ·  presumably ·  quite ·  perhaps ·  hopefully ·  nicely ·  shores ·  instinct  *(init:  slick ·  touted ·  debacle ·  noting ·  deemed)*
- `query S_z`:  nicely ·  instinct ·  quite ·  although ·  shores ·  lest ·  geared ·  akin  *(init:  they ·  went ·  besides ·  bit ·  go)*
- `query R`:  what ·  either ·  it ·  when ·  the ·  some ·  there ·  on  *(init:  they ·  just ·  we ·  virtually ·  much)*
- `query R_z`:  the ·  it ·  what ·  when ·  either ·  some ·  there ·  on  *(init:  roughly ·  just ·  the ·  virtually ·  quite)*

**Top keys:**

-  I don't know them, but many others are⟪ far⟫ more lax
- amol does work in a lot of people.⟪ So⟫, it
-  defnitely gotten more sophisticated for kids, and⟪ certainly⟫ restaurants are
-  idiot and go over and talk and what not,⟪ in⟫ the middle
-  and past results. Different earnings-based approaches are used⟪ depending⟫ on whether
-  . . . Earlier dictators needed highly qualified assistants⟪ even⟫ at the
-  and problems remembering or concentrating. It can have can⟪ have⟫ long term
-  left field (when Ramirez leaves next year) or⟪ even⟫ first base

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  joint planning and consultative bodies, which⟦ in⟧  →   and consultative bodies, which⟪ in⟫ turn  (0.97, h8)
-  results. Different earnings-based approaches are used⟦ depending⟧  →   one or more of the methods⟪ depending⟫ on  (0.71, h8)
-  Even using Chin-lung Hu would be⟦ better⟧  →   Chin-lung Hu would be⟪ better⟫ right  (0.95, h8)
-  go over and talk and what not,⟦ in⟧  →   and talk and what not,⟪ in⟫ the  (0.83, h8)
-  . Earlier dictators needed highly qualified assistants⟦ even⟧  →   dictators needed highly qualified assistants⟪ even⟫ at  (0.98, h8)
-  won't be so mature where as later⟦ would⟧  →   be so mature where as later⟪ would⟫ be  (0.79, h8)

### L4 kv5

#### L4 kv5 c104 (head h10) — work 0.018, rate 0.522 | cos(k, init)=0.57, cos(q, init)=0.01, cos(k, q)=-0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  anywhere ·  presence ·  kinds ·  primarily ·  slowly ·  objectively ·  ostensibly ·  seemingly  *(init:  glance ·  envisioned ·  conceivable ·  tremendous ·  sizable)*
- `key S_z`:  presence ·  slowly · plain ·  steadily · incoming ·  anywhere · -fed · .obtain  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: atrice ·  aka ·  multic ·  versus · nock · nek ·  vs · doll  *(init: uro ·  dec · 'e · ube ·  removeFrom)*
- `key R_z`:  aka ·  multic · 'être · doll · (ErrorMessage · /Sh ·  syndrome ·  dec  *(init:  dec ·  being ·  removeFrom · uro ·  Sticky)*
- `query S`: }"\n\n · }")\n\n · ()))\n\n · '})\n\n · )))\n\n · !");\n\n · ');\n\n · ,...\n\n  *(init: \')")\n · "]= · ")), ·  ")) · 946)*
- `query S_z`: avras · }"\n\n ·  palabras · .pyplot · ?}", · =options · /"+ · IMITER  *(init: "]= · . · 946 · {}". · ")),)*
- `query R`: lotte · (bind · ’es · oute · reshold · ))-> ·  Acts · ”的  *(init: dbl · uyo · pek · ски · -La)*
- `query R_z`: (bind · lotte · ISTRIBUT · IDES · .NODE · ))-> ·  draining ·  Acts  *(init: ски · dbl · Haunted ·  linker ·  ]),\n)*

**Top keys:**

-  Moth, Megan McCarty141.jpg⏎Act⟪ias⟫ luna
-  desired format.⏎⏎EID Johnson JR. Escher⟪ich⟫ia coli
-  that’s where the story ended. Systems became data⟪ dumping⟫ grounds,
- 1269⏎⏎DFS Scalability: namenode⟪ throughput⟫ impacted be
- 'm not sure what you mean by 'PHP Email⟪ Migration⟫', as
-  5020 Bergen⏎⏎proteome d⟪ynamics⟫ and control
-  often <<⏎⏎Shiritsu Ebisu Chuug⟪aku⟫ – Go
-  Huxley on propaganda and why we fall for⟪ it⟫⏎⏎Reading

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the supports that structure its base. When⟦ all⟧  →   that structure its base. When⟪ all⟫ the  (0.77, h10)
- iyaku no Cinderella” by a⟦ long⟧  →   no Cinderella” by a⟪ long⟫ shot  (0.65, h10)
-  draft choice should slide off like water off⟦ a⟧  →   should slide off like water off⟪ a⟫ duck  (0.76, h10)
- ⏎⏎12,202pages on⏎this⟦ wiki⟧  →  ,202pages on⏎this⟪ wiki⟫⏎  (0.97, h10)
-  cryptography to secure and verify transactions, as⟦ well⟧  →   secure and verify transactions, as⟪ well⟫ as  (0.88, h10)
- mandibular gland duct with the rest⟦ being⟧  →  ular gland duct with the rest⟪ being⟫ in  (0.66, h10)

#### L4 kv5 c34 (head h10) — work 0.018, rate 0.475 | cos(k, init)=0.38, cos(q, init)=0.03, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`: ！” · "}),\n · />.\n\n · ！」 · ','=', · 。” · .The ·  })\n\n\n  *(init: \tthe ·  This ·  The ·  THIS ·  Here)*
- `key S_z`: .dart · .contrib · />.\n\n ·  sø · еч · ','=', · ！” · Ä  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`:  lighting · ((- · reo ·  pity · oretical · icient ·  we ·  Cubs  *(init: oretical · esthetic ·  latter ·  she ·  slightest)*
- `key R_z`:  lighting · ((- ·  we ·  pity ·  Ri ·  Ju ·  bell ·  olduğ  *(init: esthetic ·  unfortunate · -too · oretical · println)*
- `query S`:  murky ·  bleak ·  weird ·  hugely ·  kinda ·  brilliant ·  lust ·  freaking  *(init:  ahead ·  greet ·  nevertheless ·  endured ·  warmly)*
- `query S_z`:  murky ·  lust ·  hugely ·  depending ·  queer ·  teamed ·  sprung ·  smelling  *(init:  ahead ·  jusqu ·  draped ·  sow ·  magna)*
- `query R`:  paper ·  business ·  too ·  only · .med ·  breathing ·  medical ·  purely  *(init:  my · aka · WARE ·  may ·  her)*
- `query R_z`:  paper · .med ·  too ·  only ·  business ·  purely ·  breathing ·  PIX  *(init:  my · aka ·  may · WARE · immer)*

**Top keys:**

-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  take to address the problem and to evaluate responses.⟪ The⟫ guide addresses
-  risk from the calamitous effects of climate change.⟪ The⟫ new study
-  Leaf Logo encrusted across his sternum.⟪ The⟫ microscopic media
-  and costs while significantly increasing the amount of production.⟪ The⟫ initial costs
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  comment on the security aspect of it,⟦ but⟧  →   the security aspect of it,⟪ but⟫ since  (0.61, h10)
- s during fierce climate conditions, for example⟦,⟧  →   fierce climate conditions, for example⟪,⟫ an  (0.60, h10)
-  movie or something. I don't know⟦ if⟧  →   something. I don't know⟪ if⟫ what  (0.41, h10)
-  is not expressing your potential or in case⟦ you⟧  →   expressing your potential or in case⟪ you⟫ are  (0.63, h10)
-  does work in a lot of people.⟦ So⟧  →   in a lot of people.⟪ So⟫,  (0.27, h10)
-  see, no matter how hard they try⟦,⟧  →   no matter how hard they try⟪,⟫ Google  (0.65, h10)

#### L4 kv5 c7 (head h11) — work 0.015, rate 0.440 | cos(k, init)=0.55, cos(q, init)=0.53, cos(k, q)=+0.54

**Lens reads (trained; init in parentheses):**

- `key S`:  liquids ·  tea ·  wine ·  drank ·  liquid ·  agua ·  milk ·  beverage  *(init:  tea ·  Tea ·  meal ·  meals ·  Meal)*
- `key S_z`:  agua · ectar ·  tea · iquid ·  milk ·  Wasser ·  wine ·  beverage  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: liqu ·  recipes ·  hydration · water ·  water ·  additives · assa ·  baths  *(init:  preparation ·  Preparation ·  ingredients ·  abroad ·  preparations)*
- `key R_z`:  recipes ·  hydration ·  potions ·  water ·  baths ·  additives · liqu ·  skincare  *(init:  ingredients ·  Preparation ·  formulations ·  recipes ·  preparation)*
- `query S`:  drinking ·  drink ·  ingredients ·  herbal ·  flavour ·  drank ·  Drink ·  beverage  *(init:  herbal ·  coffee ·  beverage ·  carbohydrate · __(')*
- `query S_z`: Drink · Ingredient ·  Drink ·  drink ·  beverage ·  drinking ·  refill ·  Wasser  *(init: elaide ·  herbal ·  durante ·  citrus · iser)*
- `query R`:  food ·  culinary ·  drink ·  hydration ·  tasting ·  pantry ·  Food ·  edible  *(init:  deposit ·  deposits · yum ·  meals · meal)*
- `query R_z`:  culinary ·  food ·  pantry ·  drink ·  hydration · _recipe ·  foods ·  meals  *(init:  meals ·  deposits ·  deposit · -food · _recipe)*

**Top keys:**

-  caffeinated of course.⏎⏎nothing like a thick creamy⟪ soup⟫ to celebrate
-  to gain 20%?⏎⏎⏎⏎⏎⏎⏎One litre of⟪ water⟫ was mixed
-  swelling of the gland. This occurs most commonly after⟪ meals⟫. The
-  of Vitamin B3 (niacin) in the⟪ diet⟫ or poor
-  spend for those kids by making lemonade and specialty⟪ drinks⟫, as
-  a woman had anointed Jesus with some extremely expensive⟪ perfume⟫ as a
- body please tell me where my baby went?⏎⏎Ice⟪ cream⟫ cone cupcakes
-  desire has taken its form on Earth.⏎⏎I finish⟪ breakfast⟫, wear

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . Green or black without milk or sugar⟦ in⟧  →  pa. Green or black without⟪ milk⟫ or  (0.40, h11)
-  lots of caffeine-rich drinks, such as⟦ a⟧  →   to drinking lots of caffeine-rich⟪ drinks⟫,  (0.58, h11)
- olvedinwater and the solution titrated⟦ with⟧  →  olvedinwater and the solution⟪ tit⟫rated  (0.60, h11)
-  litre of water was mixed to 3⟦ litres⟧  →  %?⏎⏎⏎⏎⏎⏎⏎One litre of⟪ water⟫ was  (0.63, h11)
-  those kids by making lemonade and specialty⟦ drinks⟧  →   for those kids by making lemon⟪ade⟫ and  (0.41, h11)
-  the gym time, we had ice cream⟦ cone⟧  →   gym time, we had ice⟪ cream⟫ cone  (0.65, h11)

#### L4 kv5 c105 (head h11) — work 0.015, rate 0.488 | cos(k, init)=0.56, cos(q, init)=0.50, cos(k, q)=+0.45

**Lens reads (trained; init in parentheses):**

- `key S`:  institutional ·  facilities ·  Facilities ·  hospitals ·  buildings ·  facility ·  Buildings ·  hospital  *(init:  walls ·  departments · toolbar ·  industrial ·  facilities)*
- `key S_z`:  Facilities ·  institutional ·  landfill ·  basement ·  congreg · /lab ·  nests · eteria  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: _contents ·  Located · pace ·  basement · bury ·  suction · rooms · room  *(init:  penetrated · Located · ware ·  Located · Founded)*
- `key R_z`:  basement ·  overflow ·  suction ·  Located ·  Basement ·  located ·  hierarchy · bury  *(init: Located ·  penetrated · Founded ·  hierarchy ·  Located)*
- `query S`:  buildings ·  building ·  Buildings ·  Campus · _structure ·  administrators ·  Facilities ·  staffing  *(init:  industrial ·  Infrastructure ·  walls ·  structural ·  infrastructure)*
- `query S_z`: _structure ·  Buildings ·  buildings ·  Campus · _building ·  Facilities ·  building · BUILD  *(init: -components · 省 · prene · Actions ·  Structural)*
- `query R`:  vacancy ·  vacancies ·  buildings · jun ·  tenant · upal · tenant ·  sewer  *(init:  workspace ·  oil ·  Workspace · oil ·  workplace)*
- `query R_z`:  vacancies ·  vacancy ·  sewer ·  buildings ·  supern · jun · _ROOM ·  drainage  *(init:  workspace ·  oil ·  Carb ·  Workplace · .geometry)*

**Top keys:**

-  duct with the rest being in the parotid⟪ duct⟫ (25
- ian’ contractors. The Palanquero air⟪ base⟫ will support
- , San Francisco or Seattle, try building [a⟪ store⟫] and
-  Mexico was the ideal location for Guillermo’s Furniture⟪ Store⟫ to thrive
- ard), equally sensitive and socially conscious, running a⟪ school⟫ for impoverished
-  have a poor man's porridge fit for the⟪ sewer⟫. This
- 't, and no, neither public funds for a⟪ stadium⟫ nor favorable
- 1⏎⏎Black Hole⏎⏎A black hole is a⟪ region⟫ of space

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . The Puerto Salgar air base will⟦ be⟧  →   The Palanquero air⟪ base⟫ will  (0.33, h11)
-  Cap Haitian and building another major airport⟦ in⟧  →   Haitian and building another major⟪ airport⟫ in  (0.69, h11)
-  However, there is a leakage at the⟦ bottom⟧  →   two taps which can fill a⟪ tank⟫ individually  (0.43, h11)
-  and let herself fall down on the garage⟦’s⟧  →   was a window just above a⟪ garage⟫ the  (0.65, h11)
-  feelings. Both live at a residential center⟦ run⟧  →  . Both live at a residential⟪ center⟫ run  (0.59, h11)
- . Seattle's Public Stadium Authority actually is⟦ a⟧  →  ably. Seattle's Public Stadium⟪ Authority⟫ actually  (0.89, h11)

### L4 kv6

#### L4 kv6 c11 (head h12) — work 0.032, rate 0.502 | cos(k, init)=0.20, cos(q, init)=0.52, cos(k, q)=+0.63

**Lens reads (trained; init in parentheses):**

- `key S`:  Great · Grant · gew ·  Grant ·  Chase · Great ·  contributions ·  Reign  *(init:  orthodox ·  understandably ·  the ·  vegetation ·  footprint)*
- `key S_z`: gew ·  Chase ·  Great · -----------\n · bye · Great · Fixture · iew  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: : · dates · amel · erb · d · oil · relude · \n\n  *(init: terms ·  Terms ·  Away · arten · oola)*
- `key R_z`: : · dates · d · erb · !\n\n\n\n · amel · oil · relude  *(init: )){ ·  Adj ·  disagreement ·  Terms ·  LA)*
- `query S`:  soon ·  hope ·  hoped ·  largely ·  kinda ·  hopefully · Soon ·  helping  *(init:  hopefully ·  mainly ·  weird ·  largely ·  vaguely)*
- `query S_z`:  hoped ·  soon ·  hope ·  glance ·  waged ·  vaguely ·  shortly ·  gathers  *(init:  vaguely ·  hopefully ·  gonna ·  mainly ·  fucking)*
- `query R`: -box · he ·  colour · box · color · ola · \n\n · -color  *(init:  neighbourhood · &amp · ós · pong ·  neighbour)*
- `query R_z`: -box · COLOR · -commit · CRC · \\\n ·  Analog ·  Attend · Colour  *(init:  neighbourhood · -collar · ós · AG · &amp)*

**Top keys:**

-  Chuugaku — solarblade @ 6:⟪12⟫ am⏎⏎⏎
-   • Phone+47 55 58 ⟪44⟫ 23
-  William Peacock, Esq. on April ⟪29⟫, 
-  -- (SBWIRE) -- 12/⟪26⟫/201
- elle’ tale of first love is hard to resist⟪⏎⏎⟫Gabri
-  Perception," in The Business Professor, updated September ⟪29⟫, 
-  Moth⏎Male Luna Moth, Megan McC⟪arty⟫141.jpg
- ⏎⏎⏎Highlight and copy the desired format.⏎⏎EID⟪ Johnson⟫ JR.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  15 '13 at 12:⟦14⟧  →   '13 at 12:⟪14⟫⏎⏎  (0.58, h12)
-  Immunopathol 70,177-⟦189⟧  →  ol 70,177-⟪189⟫   (0.69, h12)
-  slide off like water off a duck's⟦ back⟧  →   like water off a duck's⟪ back⟫.)⏎⏎  (0.54, h12)
-  4 '09 at 19:⟦10⟧  →   '09 at 19:⟪10⟫⏎⏎  (0.54, h12)
-  Trade War? But Trump is also playing⟦ with⟧  →  ? But Trump is also playing⟪ with⟫ fire  (0.73, h12)
-  a height of 35-5/⟦8⟧  →   of 35-5/⟪8⟫”  (0.76, h12)

#### L4 kv6 c105 (head h13) — work 0.027, rate 0.459 | cos(k, init)=0.43, cos(q, init)=0.39, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`: .\r\n\r\n · .If · !. · /'. · ."). ·  (). · .). · 。  *(init: .', ·  departments ·  department · -panel ·  programme)*
- `key S_z`: !. · $. · 。 · .\r\n · /'. · . · .< · .).  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`:  Neither · ест · erte · istan · ette ·  Enough ·  Try ·  Because  *(init: ест · arent · ia · ist ·  thread)*
- `key R_z`:  Try ·  Because ·  It · ест ·  If ·  Neither ·  Even ·  Since  *(init: ест ·  thread · arent ·  Pussy ·  support)*
- `query S`:  understandably ·  anymore ·  thankfully ·  really ·  wondering ·  therefore ·  differently ·  furthermore  *(init: (admin ·      \n\n · '\n\n\n\n ·  ''\n\n ·  hotel)*
- `query S_z`: Therefore ·  accordingly ·  furthermore ·  depending ·  rewind ·  afterward ·  resend ·  persuade  *(init: (admin · (Enum ·      \n\n · =find ·  fsm)*
- `query R`: redi ·  Paper ·  here · Paper ·  gentleman · utto · chia ·  Here  *(init: _working · oodle ·  working · istant · &&)*
- `query R_z`: Paper ·  Paper ·  unfortunately ·  gentleman · .Ok · Solution · Bu · _paper  *(init: _working ·  working ·  Salem ·  wor ·  Als)*

**Top keys:**

-  I thought the following claim sounds bit out of character⟪.⏎⏎⟫The Gandhi
-  value for tax or succession planning or an estate freeze⟪.⏎⏎⟫Determining
-  to sing. But its way more than that too⟪.⏎⏎⟫Take last
-  beliefs and values the greater disruptive the Uranus transit⟪.⏎⏎⟫Some common
- ) blog post. Also it would be very silly⟪.⟫ However,
-  feisty, quick, and fun to listen to⟪.⟫  I
-  These associations increase the effective impact of your message overall⟪.⏎⟫Perspectives
-  symptoms of stones, will vary from individual to individual⟪.⏎⏎⟫The block

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  sadness? Look for a prolonged Saturn transit⟦.⟧  →   happy? Choose a Jupiter transit⟪.⟫ Carry  (0.66, h12)
-  well and not create false expectations through it⟦.⟧  →   perspective while working around their views⟪.⟫ This  (0.10, h12)
-  a sure check for this kind of material⟦.⟧  →   check for this kind of material⟪.⟫ The  (0.14, h12)
-  small to mid-size enterprises are still vulnerable⟦.⟧  →   continue to elude traditional defenses⟪.⟫ Enterprises  (0.20, h12)
-  from underground tubers and rhizomes⟦.⟧  →   roots that clasp onto trees⟪.⟫ These  (0.25, h12)
-  costs while significantly increasing the amount of production⟦.⟧  →   who were responsible for his troubles⟪.⏎⏎⟫The  (0.15, h13)

#### L4 kv6 c89 (head h12) — work 0.024, rate 0.456 | cos(k, init)=0.56, cos(q, init)=0.34, cos(k, q)=+0.50

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe ·  supposedly ·  presumably · _the ·  ordinarily · InThe ·  perhaps ·  nevertheless  *(init: -The · \tthe · (the · \tThe · /the)*
- `key S_z`:  were ·  wherein ·  didnt · ’re · ’t ·  are · 're ·  theres  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: fty ·  coming · chn ·  way · earch · ild · verter · erot  *(init: etro · roke ·  ...)\n ·  suf · ís)*
- `key R_z`: fty ·  coming · earch · hest · egrated · verter ·  what ·  th  *(init:  su · Ent · etro · roke · ís)*
- `query S`:  perhaps ·  nevertheless ·  lone ·  continual ·  Though ·  notion ·  extremely ·  merely  *(init:  almost ·  mostly ·  too ·  nearby ·  outright)*
- `query S_z`:  wherein ·  lone ·  Though ·  nevertheless ·  nonetheless ·  furthermore ·  continual ·  likewise  *(init:  too ·  near ·  though ·  whose ·  nearby)*
- `query R`:  really ·  bear ·  best · stry ·  thing ·  too · est ·  over  *(init:  neighbor ·  target ·  favor ·  neighbors · ering)*
- `query R_z`:  bear ·  best ·  really ·  too · stry ·  thing ·  over · est  *(init:  neighbor ·  neighbors ·  J ·  target ·  favored)*

**Top keys:**

-  Sanskrit is Shamatha. In the case of⟪ the⟫ Tibetan,
- -confidence and below-average depression. To specify which of⟪ the⟫ sixteen values
-  are present in about 1.3% of⟪ the⟫ population though
-  genetic similarity could be precisely defined, the relationship between⟪ the⟫ degree of
-  Is the data accessible and usable within and outside of⟪ the⟫ organization?⏎
-  not bump into anything.⏎I am disappointed due to⟪ the⟫ fact that
- , a doctor's examination will be normal apart from⟪ the⟫ muscles around
-  have not come across a song that IS tied to⟪ the⟫ series and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  shi, and in the case of⟦ the⟧  →  atha. In the case of⟪ the⟫ Tibetan  (0.51, h12)
-  outside of the organization?⏎  • Is⟦ the⟧  →   of investment?⏎  • Is⟪ the⟫ data  (0.42, h12)
-  has a solid column in the center of⟦ the⟧  →  ed platform at the center of⟪ the⟫ flower  (0.35, h12)
-  physiology to the gland. Direct treatment of⟦ the⟧  →  .⏎⏎Definitive treatment of⟪ the⟫ stones  (0.25, h12)
- You don't understand do you? And⟦ the⟧  →   mistakes."⏎"nice tips but⟪ the⟫ world  (0.30, h12)
-  our skull or cranium. However,⟦ the⟧  →   consciousness and alertness.⏎⏎Fortunately⟪ the⟫ brain  (0.24, h12)

#### L4 kv6 c24 (head h12) — work 0.016, rate 0.608 | cos(k, init)=0.00, cos(q, init)=0.07, cos(k, q)=+0.77

**Lens reads (trained; init in parentheses):**

- `key S`:  mainly ·  primarily ·  very ·  understandably ·  already ·  ironically ·  currently ·  obviously  *(init:  hearts ·  texts · ikk ·  text ·  ry)*
- `key S_z`:  to ·  of ·  simplement · 2 ·  and · _related · ’y · that  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: ldb · &C · ritt · opp · INV · icorn · ippo · izador  *(init: imon · ONG · way · wig · erna)*
- `key R_z`: abcd · \tO · .Source · \tread · gx · \tan ·  Thumb · izador  *(init:         \n    \n · ONG · imon · Cor · uffling)*
- `query S`:  understandably ·  weird ·  supposedly ·  basically ·  freaking ·  already ·  blatantly ·  vaguely  *(init:  Rita ·  texts ·  hearts · Text ·  text)*
- `query S_z`:  already ·  vaguely ·  thing ·  btw ·  huh ·  bunch ·  too ·  understandably  *(init:  Rita · Text ·  Riyadh ·  hearts ·  texts)*
- `query R`: iswa · &amp · ;</ · _su ·  mr · &C ·  unm · ateg  *(init:  PIL ·         \n    \n · ebin · .backends · onen)*
- `query R_z`: _su · \tan · `]( · _SIDE · _an · INV ·  mr ·  aun  *(init:  PIL ·         \n    \n ·  VERBOSE · .backends ·  BACKGROUND)*

**Top keys:**

- ? http://www.spiderfinancial.com/support/documentation⟪/⟫numxl
- Increased behavioral deterioration occurs and the person may be believed⟪ to⟫ have a
-  keeping an open mind to what could be used as⟪ a⟫ desktop.
-  into anything.⏎I am disappointed due to the fact⟪ that⟫ my worldly
- , she let herself fall out of the bed instead⟪ of⟫ standing up
-  Migration', as I don't see how PHP fits⟪ into⟫ the equation
-  head has been struck usually by striking an object such⟪ as⟫ a windshield
- yny, well it has been there since the advent⟪ of⟫ Man and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you’ve ever been poor, you know⟦ that⟧  →   ever been poor, you know⟪ that⟫ IKE  (0.68, h12)
-  in the admin welcome message at the top⟦ of⟧  →   admin welcome message at the top⟪ of⟫ this  (0.78, h12)
- krit is Shamatha. In the case⟦ of⟧  →   Shamatha. In the case⟪ of⟫ the  (0.66, h12)
- ... I don't know how I did⟦ that⟧  →   don't know how I did⟪ that⟫.  (0.66, h12)
-  deterioration occurs and the person may be believed⟦ to⟧  →   and the person may be believed⟪ to⟫ have  (0.79, h12)
-  srgmp.. OMG WTF WAS UP⟦ WITH⟧  →  mp.. OMG WTF WAS UP⟪ WITH⟫ ALL  (0.75, h12)

### L4 kv7

#### L4 kv7 c28 (head h14) — work 0.022, rate 0.419 | cos(k, init)=0.42, cos(q, init)=0.40, cos(k, q)=+0.49

**Lens reads (trained; init in parentheses):**

- `key S`: ."\n\n\n\n · ").\n\n ·  ).\n\n · .”\n\n\n\n · .)\n\n\n\n · ]\n\n\n\n · "])\n\n · )\n\n\n\n\n  *(init: ]).\n · %).\n\n · .\n\n\n\n · ).\n\n\n\n · .”\n\n\n\n)*
- `key S_z`: 。\n\n · ."\n\n\n\n · %).\n\n · ").\n\n · ];\n\n\n · "));\n\n · ...)\n\n · ///\n\n  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: :** · **: · ]** · *: · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · **\n\n · oooooooo · \xa0\xa0\xa0\xa0  *(init: quat · \xa0\xa0\xa0\xa0 · \xa0 · atives · tempt)*
- `key R_z`: :** · **\n\n · **: · .– · **\n · ]** ·  untreated · *:  *(init: **, · quat · tempt · \xa0\xa0\xa0\xa0 ·  _,)*
- `query S`:  🙂\n\n ·  :)\n\n ·  ;)\n\n ·  😉\n\n · 。\n · ").\n\n · }))\n\n · '));\n\n  *(init: 。\n · !). · ]).\n · ,...\n · .()*
- `query S_z`: 。\n · 。\n\n · %.\n\n · "/>\n · %).\n\n ·  🙂\n\n ·  ;)\n\n · ));\n\n  *(init: 。\n · ." · %. · .</ · .”)*
- `query R`: :** · :* · *: · : · **: · :\n\n · :\n · \xa0  *(init:  however · \xa0 ·  moreover · :** · :",)*
- `query R_z`: :** · :* · **: · >: · *: · ]: · : ·  Mot  *(init: :", ·  however · :** ·  moreover ·  Moses)*

**Top keys:**

-  yet. Eventually I just gave up.⏎⏎Playing games⟪!⏎⏎⟫Finally party
-  tons of space inside the desktop.⏎⏎IKEA hunting⟪⏎⏎⟫I went
-  response to this threat to their security.⏎⏎Military changes⟪⏎⏎⟫The new
-  center of our Milky Way.⏎⏎Stellar black holes⟪⏎⏎⟫In theory
- don't judge!).⏎⏎Tea, and more tea⟪.⏎⟫All.
-  and from other flowers.⏎⏎    Family and Genus⟪⏎⏎⟫    Orch
-  much financial news, but what does it all mean⟪?⏎⏎⟫It's
-  starting with ...⏎⏎Does This Mean Free Speech is Dead⟪?⏎⏎⟫Yes,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  day. Not all caffeinated of course⟦.⏎⏎⟧  →  Tea, and more tea⟪.⏎⟫All  (0.54, h15)
-  center of the flower that holds the pollen⟦.⏎⏎⏎⟧  →   three petals and three sepals⟪.⟫ Lily  (0.52, h15)
-  and all the things she got to do⟦!⏎⏎⟧  →  tin ready for the big party⟪!⏎⏎⟫We  (0.37, h15)
- , heart rate, consciousness and alertness⟦.⏎⏎⟧  →  um controls our coordination and balance⟪.⏎⏎⟫The  (0.21, h15)
- -lung Hu would be better right now⟦.⏎⏎⟧  →  .⏎⏎Rafael Furcal⟪ is⟫ one  (0.23, h15)
-  who you have to get approvals from.⏎⏎⟦Q⟧  →   Boston are not growing.⏎⏎Q⟪:⟫ Well  (0.21, h15)

#### L4 kv7 c40 (head h15) — work 0.019, rate 0.425 | cos(k, init)=0.44, cos(q, init)=0.46, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`: .’”\n\n · ")]\n · .''\n\n · )]\n · '),\n · 55 · .\'"\n\n · !”\n\n  *(init: ]})\n · ,))\n · .''\n\n · ??\n\n · ")]\n\n)*
- `key S_z`: '),\n · ")]\n · ',\n · ).\\ · .’”\n\n · :')\n · )]\n · ",\n  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: \xa0\xa0\xa0 · gun · ]* · Sam · del · amm · \xa0\xa0\xa0\xa0 ·  Yours  *(init:  ** ·  * · licher ·  consisted · .wrap)*
- `key R_z`: del · Sam · El · 522 ·  * · ]* · interpreted · gun  *(init:  * · \t\t ·                          · licher ·  **)*
- `query S`: 10 ·  ferv · 01 · 18 · 09 · 03 · 08 · 19  *(init: ~\n\n · !")\n\n · ]'\n ·  ).\n\n ·  ”\n\n)*
- `query S_z`:   · 10 ·  CHAPTER · )[ ·  ferv · ning · 場 · [  *(init: \n\n · !\n\n · ~\n\n · /\n\n · \n)*
- `query R`: \xa0 · \xa0\xa0 · \xa0\xa0\xa0 · \xa0\xa0\xa0\xa0 · \xa0\n · :. · \xa0\xa0\xa0\xa0\xa0\xa0\xa0 ·  [...]\n\n  *(init: \xa0\xa0\xa0 · oot · \xa0\xa0\xa0\xa0 · iced ·  Contents)*
- `query R_z`: \xa0\xa0 · \xa0\xa0\xa0 · \xa0 · \xa0\xa0\xa0\xa0 · 20 · .. · :. · %  *(init:  Nickel · #, · #. · Press · ?.)*

**Top keys:**

-  Issue⏎⏎⏎Page 29 of 75⏎⏎2⟪ ⟫8 •
- iana⏎    2019-04-16⟪ ⟫23:
-  Chuugaku — solarblade @ 6:⟪12⟫ am⏎⏎⏎
-  Action, activity and the chance to play⏎⏎566⟪946⟫3776
-  Infect Dis. 2007;13(3⟪):⟫520.⏎
-  From Equation 3. Smith, R. ⟪1⟫ Furthermore,
- @uib.no⏎  • Phone+47 ⟪55⟫ 58
- ⏎⏎Thanks lovelies!⏎⏎⏎Saturday, November ⟪8⟫, 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- agh Jan 15 '13 at ⟦12⟧  →   '13 at 12:⟪14⟫⏎⏎  (0.41, h15)
-  Lover ♥ Martin⏎    2019⟦-⟧  →  2019-04-16⟪ ⟫23  (0.16, h15)
-  Address" –  Matt Jun 4⟦ '⟧  →   –  Matt Jun 4⟪ '⟫09  (0.65, h15)
-  Infectious Diseases. 2007;⟦13⟧  →  2007;13(3⟪):⟫520  (0.37, h15)
-  from 1.1 to 1⟦.⟧  →  opes ranges from 1.⟪1⟫ to  (0.51, h15)
- ⏎  • Phone+47 55⟦ ⟧  →   • Phone+47 55⟪ ⟫58  (0.58, h15)

#### L4 kv7 c27 (head h15) — work 0.017, rate 0.481 | cos(k, init)=0.70, cos(q, init)=0.65, cos(k, q)=+0.40

**Lens reads (trained; init in parentheses):**

- `key S`: Functions ·  ValidationError ·  palabras · >'). · >"). · iento · _AUTH · .tagName  *(init: .assertIsNot · >'). · >"). · ])). · .',)*
- `key S_z`: Functions · iento ·                                                                                             ·  palabras · _called · >'). · _AUTH · >").  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: .\n\n · ).\n\n · 。\n\n · %.\n\n · .).\n\n · /.\n\n · .\r\n\r\n · '.\n\n  *(init: .\n\n · 。\n\n · .\n\n\n\n · .).\n\n · /.\n\n)*
- `key R_z`: .\n\n · 。\n\n · %.\n\n · ).\n\n · .).\n\n · /.\n\n · .\r\n\r\n · .\n  *(init: .\n\n · 。\n\n · /.\n\n · .\n\n\n\n · .).\n\n)*
- `query S`:  dashboard ·                                                                · .authService ·  cleanliness ·  correspondence ·  researcher · _portal ·  accountability  *(init: .authService · .assertTrue ·  {}, · >'). · >").)*
- `query S_z`: .authService · _observer ·                                                                · .normalized · _certificate · incerely · _histogram · _PRESS  *(init: .assertTrue · .authService · .normalized ·  {}, · .assertFalse)*
- `query R`: \xa0 · .\n\n · :\n\n · ,.\n\n · /.\n\n · ..\n\n · ...\n\n · ,...\n\n  *(init: .\n\n · 。\n\n ·  thus · /.\n\n · .).\n\n)*
- `query R_z`: /.\n\n · 。\n\n · ..\n\n · ,.\n\n · .\n\n · .).\n\n · .");\n\n ·  .\n\n  *(init: 。\n\n · .\n\n · /.\n\n · .).\n\n ·  opting)*

**Top keys:**

-  are both necessary to release Healthy Eggs during ovulation⟪.⏎⟫    F
-  recognize what He's doing in the here and now⟪."⟫ Essentially,
-  values usually reflects the fair market value of the business⟪.⏎⏎⟫Earnings
- 12018, as the scientists wrote in the study⟪.⏎⏎⟫Equipped
-  forefront, I can’t help but enjoy it nonetheless⟪.⟫  Not
-  not worth it, simply to make a better cocktail⟪.⏎⏎⟫Cock
-  that no one can change unless specific conditions are met⟪.⏎⏎⟫Blah
-  I go back and scan the rest of their profiles⟪.⏎⏎⟫I agree

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ed earnings or cash flow and past results⟦.⟧  →   fair market value of the business⟪.⏎⏎⟫E  (0.28, h14)
-  contents of the data structure that it protects⟦.⟧  →   the data structure that it protects⟪.⟫ The  (0.67, h15)
-  search Youtube for veteran info," said Carey⟦.⟧  →  's what we're used to⟪."⏎⏎⟫The  (0.40, h15)
-  more of a special occasion thing," he⟦ adds⟧  →   a special occasion thing," he⟪ adds⟫.  (0.42, h14)
- , a position he has no business playing⟦.⟧  →  , whose range continues to decline⟪.⏎⏎⟫R  (0.36, h14)
-  climate change-related heat impacts from natural trends⟦.⟧  →   the scientists wrote in the study⟪.⏎⏎⟫Equ  (0.26, h14)

#### L4 kv7 c12 (head h14) — work 0.015, rate 0.456 | cos(k, init)=0.52, cos(q, init)=0.53, cos(k, q)=+0.59

**Lens reads (trained; init in parentheses):**

- `key S`:  -----------------------------------------------------------------------------\n · ************************************************ · Explore ·  -------------------------------------------------------------------------\n · Welcome · /***************************************************************************\n ·  ----------------------------------------------------------------------\n · uggestions  *(init:  🙂\n\n · \n\n\n\n\n\n\n\n\n · .\r\n\r\n · ").\n\n · }\n\n\n\n)*
- `key S_z`: untos · /favicon ·  -----------------------------------------------------------------------------\n · #endif · Diese · import ·  ############################################################################ · gtest  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: :\n\n · :\r\n\r\n ·  :\n\n · (\n\n · ):\n\n · :\n\n\n ·  :)\n\n · fit  *(init: tram · étique · :\n\n\n · \n\n · ):\n\n)*
- `key R_z`: :\r\n\r\n · ):\n\n ·  :)\n\n · (\n\n · ..\n\n · :\n\n ·  ;)\n\n ·  our  *(init: étique ·  Non · tram · KF · \n\n)*
- `query S`:  lately ·  recently ·  NEWS ·  Giz ·  Global ·  Recently ·  GLOBAL ·  global  *(init:  lately ·  understandably ·  thankfully ·  presently ·  elsewhere)*
- `query S_z`:  aqui ·  CALLBACK ·  Posted · \ufeff\n\n ·  Giz · YSIS ·  NEWS · -hidden  *(init: .chdir ·  lately · ──────── ·  presently ·  otherwise)*
- `query R`: :\n\n · (\n\n ·  :\n\n · \n\n · #\n\n · ():\n\n · …\n\n · #:  *(init: :\n\n · \n\n · :\n\n\n · ：\n\n ·  :\n\n)*
- `query R_z`: (\n\n · #\n\n · ():\n\n ·  :\n\n · \n\n · …\n\n · :\n\n · >\n\n  *(init: ：\n\n · \n\n · \n\n\n\n · :\n\n · :\n\n\n)*

**Top keys:**

-  its liability. Click here to read our full website⟪ disclaimer⟫.⏎⏎Calculate
-  Stages of Enlightenment⏎Paramis · Meditation⏎⏎⟪B⟫uddh
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
- tals to each one of my points below courtesy⟪ of⟫ Ben Root
-  take to address the problem and to evaluate responses.⟪ The⟫ guide addresses
- The Biggest Stories Of The Week (August 3⟪,⟫ 201
- 2012⏎⏎Gracen's 4th Birthday⟪!⏎⏎⟫On April
- 9, last accessed July 7, 202⟪0⟫,⏎⏎Next

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  It is truly the most ridiculous thing I⟦’ve⟧  →  ulous Thing I’ve He⟪ard⟫⏎⏎  (0.33, h15)
-  of it. We ⏎      will be⟦ telling⟧  →   will be telling you of it⟪.⟫ We  (0.27, h15)
- . Click here to read our full website⟦ disclaimer⟧  →   here to read our full website⟪ disclaimer⟫.⏎⏎  (0.45, h15)
-  primary platform. More information about the company⟦ can⟧  →   application.⏎⏎More information can be⟪ found⟫ at  (0.21, h15)
-  terminology more thoroughly. We have come to⟦ talk⟧  →   will analyze this terminology more thoroughly⟪.⟫ We  (0.17, h15)
- ants.com/what-is-backcasting-and⟦-d⟧  →  /what-is-backcasting-and⟪-d⟫ifference  (0.16, h15)

### L9 kv0

#### L9 kv0 c107 (head h0) — work 0.077, rate 0.415 | cos(k, init)=0.33, cos(q, init)=0.06, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · .)\n\n\n\n · "}\n\n · '))\n\n\n · '))\n\n · ?\n\n\n\n\n\n · ))\n\n ·  -*-\n  *(init:  ;)\n\n ·  Belize ·  Skyrim · ♪\n\n ·  booze)*
- `key S_z`: ENE · ître · IALIZED · 033 · formatted · ('=' · ucch ·  -*-\n  *(init:  xnxx ·  Belize ·  Skyrim ·  Tig ·  Witness)*
- `key R`: ses ·  damned ·  damn · iali · %M ·  rest · bd · od  *(init: Gem · avad · ler · ad ·  radi)*
- `key R_z`:  damned ·  damn · %M · >() · cnt · iali · Bell · bd  *(init: Gem · avad · ler ·  cabin · ad)*
- `query S`:  abound ·  freaking ·  vastly ·  arguably ·  hopefully ·  somehow ·  largely ·  sheer  *(init:  freaking ·  literally ·  artists ·  illegally ·  spiritual)*
- `query S_z`:  footh ·  sincer ·  frivol ·  flurry ·  sheer ·  shred ·  spraw ·  eclectic  *(init:  artists ·  spiritual ·  illegally ·  freaking ·  literally)*
- `query R`:  a ·  fully ·  only ·  over ·  co ·  up ·  the · fully  *(init: .gc · omid ·  mans ·  interven · ument)*
- `query R_z`:  fully ·  a ·  co ·  only ·  the ·  up ·  tutto ·  Fully  *(init: .gc ·  Watkins ·  Wisconsin ·  canvas · omid)*

**Top keys:**

-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
-  about his health issues. While he's been on⟪ the⟫ DL,
-  and open data, which brought value and purpose to⟪ the⟫ data—
- , A COMMAND! An evil ⏎      command from⟪ the⟫ epitim
-  incorporate in your research effort. You should start with⟪ the⟫ following points
-  continue everyday".⏎⏎These two individuals have come together for⟪ the⟫ sole purpose
-  also tends to involve the countries most at risk from⟪ the⟫ calamitous
-  are still vulnerable. There remains the difficulty in delivering⟪ the⟫ same level

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  cerevisiae. eLIFE.⟦ ⟧  →  ⟪•⟫ E  (0.82, h0)
-  Emerg Infect Dis. 2007⟦;⟧  →  ⟪⏎⏎⟫Volume  (0.86, h1)
- ) - News -⏎Switch Lights⏎⏎The⟦ lights⟧  →  ⟪The⟫ Biggest  (0.96, h0)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  ⟪Crow⟫dfunding  (0.91, h1)
-  retail, travel, and CPG industries⟦.⏎⏎⟧  →  ⟪Not⟫ So  (0.81, h1)
-  from Thomas Jefferson:⏎⏎“If a nation expects⟦ to⟧  →  ⟪Tag⟫ Archives  (0.76, h0)

#### L9 kv0 c91 (head h0) — work 0.036, rate 0.423 | cos(k, init)=0.36, cos(q, init)=0.38, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  ------------------------------------------------------------ ·                                            · ---------------------------------------------------------------------- ·                                                              ·                                               ·                                                      ·                                                                    · ________________________________  *(init: 。\n ·  {\n · ):\r\n · ")\r\n ·  {\r\n)*
- `key S_z`: .banner ·                                               · ________________________________ ·                               ·                                             ·                                     · _timestamp ·                                            *(init:  {\n ·  {\r\n ·  `- · =- · \t\t\t )*
- `key R`: ).\n\n · .\n\n · /.\n\n · ). · 。\n\n · ,.\n\n · .).\n\n · ).</  *(init: \xa0\xa0\xa0 ·  whereas · \xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0 ·  Its)*
- `key R_z`: 。\n\n · .\n\n · ).\n\n · /.\n\n · ). · ,.\n\n · 。 · ].\n\n  *(init:  whereas ·  scrimmage ·  (). · which ·  Julie)*
- `query S`:  abound ·  understandably ·  overshadow ·  onslaught ·  squarely ·  elsewhere ·  hopefully ·  glorious  *(init:  mesmer ·  incess ·  runes ·  honour ·  cling)*
- `query S_z`:  overshadow ·  plateau ·  brilliance ·  unthinkable ·  renegot ·  silhouette ·  midfield ·  fruition  *(init: quat ·  runes · .slug ·  untranslated · .metric)*
- `query R`: . · .\n\n ·  that ·  when ·  provided · that ·  which · .\n  *(init:  ___ · /basic · quo · ; · ___)*
- `query R_z`: . · .\n\n ·  that · ._ · that · .\n ·  provided ·  when  *(init:  ___ · /basic · ; ·  ____ · ___)*

**Top keys:**

-  games, more sophisticated menus, toys, etc.⟪,"⟫ says Darren
-  to improve specificity, thereby avoiding fruitless investigative efforts⟪ (⟫1).
- 1 or 2. Being broke is no joke⟪ haha⟫⏎6
- HL in terms of being a little overexposed⟪."⟫ That's
-  at the wrong time, targeted as an easy mark⟪.⏎⟫  •
-  relationship between her son and the young woman from developing⟪.⏎⏎⏎⟫One of
- 100mg clomid (if I make Sense)⟪ lol⟫⏎⏎   
-  and do it from an "LAN IP Address"⟪ –⟫  Matt

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the road. You report it to the⟦ police⟧  →   get in touch with the police⟪.⏎⏎⟫You  (0.16, h1)
-  to how they choose a restaurant for family⟦ dining⟧  →   menus, toys, etc.⟪,"⟫ says  (0.25, h1)
-  I know I'm the minority in this⟦ situation⟧  →  . Being broke is no joke⟪ haha⟫⏎  (0.22, h1)
-  results. Different earnings-based approaches are used⟦ depending⟧  →   the type of business and transaction⟪.⟫ Each  (0.33, h1)
- . farmers, labourers, high-performance⟦ athletes⟧  →  . seated office work, reading⟪⏎⟫   (0.19, h1)
-  or slipping (1 in 6,⟦500⟧  →   of dying from accidental drowning (⟪1⟫ in  (0.35, h1)

#### L9 kv0 c70 (head h1) — work 0.024, rate 0.446 | cos(k, init)=0.51, cos(q, init)=0.32, cos(k, q)=+0.49

**Lens reads (trained; init in parentheses):**

- `key S`:  \u200b\u200b ·  '..', ·  currently · &nbsp ·  increasingly ·  largely ·  mainly ·  fundamentally  *(init: ,F · ór · ño · iska · 560)*
- `key S_z`:  '..', · ="../../../ · &nbsp ·  cref ·  '_', · ,\\ ·  ¦_¦ · onda  *(init: ,F · [image · [e · (\\ · íg)*
- `key R`: lew · &quot · &nbsp ·  [...]\n\n · idth ·  nowrap ·  &# · inue  *(init:  revers · itle · lass ·  Bever · /Set)*
- `key R_z`: .& · lew · <strong · \u200c · ş · ynomial · xyz · expr  *(init:  revers · itle · Inspectable · iversity · /Set)*
- `query S`: ='# · ('% · ---------------------------------------------------------------- · ,'% · ("% · =cv · :- · =?,  *(init: gew · ูล · -", · umat · apo)*
- `query S_z`: ='# · ---------------------------------------------------------------- · ,'% · currentIndex · =?, · ('% · =cv · ("[%  *(init: -Version · gew · ło · bfd · rido)*
- `query R`: <![ · lesi · eo · teil · rodu · lew · .edu · LEASE  *(init:  Trevor · throat · ¦ · 统 · Eu)*
- `query R_z`: ({ · <![ · '). · ('[ ·  Tanks · lesi · _send · SEND  *(init:  Trevor · Eu ·  ε ·  terrific · throat)*

**Top keys:**

- 2011⏎⏎Black Hole⏎⏎A black hole is⟪ a⟫ region of
-  institution with a 2 week history of chills⟪ and⟫ non-product
-  1. Hadoop Common⏎  2⟪.⟫ HADO
-  Emerg Infect Dis. 2007;13⟪(⟫3):
-  midst of a data renaissance. For many years⟪,⟫ we were
-  Brothers Studios, LLC is pleased to announce the launch⟪ of⟫ their 
-  will be ammended so the evils that ⏎⟪     ⟫ lurk
-  from 1991 to 2018 are attributable⟪ to⟫ human-ca

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a newly created block. The second method⟦ in⟧  →  (). The first method in invoked⟪ when⟫ a  (0.56, h1)
-  three generations. These are spaced every eight⟦ to⟧  →  . These are spaced every eight⟪ to⟫ ten  (0.26, h1)
-  10. Shin•Seishun⟦ Son⟧  →  a wa Wakatte Kuren⟪ai⟫ (  (0.12, h1)
- orl of three sepals and a⟦ wh⟧  →  id flowers contain a whor⟪l⟫ of  (0.24, h1)
-  eLIFE. 43 pages.⏎⟦Ac⟧  →  artmentalization⏎⏎Academic⟪ article⟫⏎  (0.44, h1)
-  played the best; it's about who⟦ plays⟧  →   is not about who played the⟪ best⟫;  (0.49, h1)

#### L9 kv0 c42 (head h1) — work 0.021, rate 0.544 | cos(k, init)=0.51, cos(q, init)=0.47, cos(k, q)=+0.51

**Lens reads (trained; init in parentheses):**

- `key S`: ']))\n\n · !!!!\n\n · ()))\n\n · '})\n\n · })\n\n\n · })\n\n · }"\n\n · '])\n\n  *(init: UserDefaults · _estimators · Certificates ·  Rosen · tensorflow)*
- `key S_z`: .Engine ·  Slug · _EXPR · StartupScript · Charts · _regex · ITHUB · .MULT  *(init: UserDefaults · _BROWSER ·  Rosen · Certificates · _flags)*
- `key R`:  when ·  first · First ·  First · -first · #elif ·  riff · enn  *(init:  "\', · \\\\" · theon ·  #" · rete)*
- `key R_z`:  when ·  Capcom · #elif ·  Amnesty · First · -headed · pic ·  Crimson  *(init:  "\', · \\\\" · theon ·  #" · /");\n)*
- `query S`:  freaking ·  nerd ·  HUGE ·  quests ·  sparkle ·  Kills ·  hype ·  dudes  *(init: .\'"\n\n · _estimators · Charts · Certificates · ']\n\n)*
- `query S_z`:  Kills ·  suing ·  steals ·  sued ·  kills ·  Pee ·  tinder ·  quests  *(init: Charts · _estimators · .algorithm · Certificates · Enviar)*
- `query R`:  first ·  vill ·  also ·  using ·  off ·  pro ·  here ·  Mar  *(init:  "\' ·  " ·  *" ·  "* ·  “)*
- `query R_z`:  vill ·  first ·  Mar ·  also ·  Ass ·  First ·  off ·  using  *(init:  "\' ·  " ·  "* · (off ·  *")*

**Top keys:**

-  the astrological indicators from the transits point to⟪ sadness⟫? Look
- , I marked the holes with a pen.⏎⏎Black⟪ hole⟫⏎⏎When
- Conscientiously targeting that belly fat to the key⟪.⟫ As a
-  "guru" or the dreaded "ninja⟪."⟫ In such
- .⏎⏎nothing like a thick creamy soup to celebrate Winter⟪⏎⏎⟫Soup time
-  Needs Example Energy Needs⏎You are very active Higher⟪ You⟫ are inactive
-  Source account to Target account.⏎  5.⟪ Thunder⟫bird will
-  if they aren't public agencies, that makes them⟪ ...⏎⏎⟫Private Actors

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the transits point to sadness? Look⟦ for⟧  →   it look happy? Choose a⟪ Jupiter⟫ transit  (0.32, h1)
-  require more food energy than a sedent⟦ary⟧  →   level varies.⏎⏎A very active⟪ teenager⟫,  (0.61, h1)
-  quickly involved, not to stop Gabrielle⟦ and⟧  →   involved, not to stop Gabri⟪elle⟫ and  (0.42, h1)
-  their profile with words like "expert"⟦ and⟧  →   peppers their profile with words like⟪ "⟫expert  (0.28, h1)
-  What type of data are you trying to⟦ analyze⟧  →   dynamics are you trying to capture⟪?⟫ If  (0.40, h1)
- Namesystem lock. startFile() and⟦ close⟧  →  Namesystem lock. startFile⟪()⟫ and  (0.64, h1)

### L9 kv1

#### L9 kv1 c92 (head h3) — work 0.035, rate 0.358 | cos(k, init)=0.39, cos(q, init)=0.29, cos(k, q)=-0.01

**Lens reads (trained; init in parentheses):**

- `key S`: —the · —a · /the · ,the · THE · \tthe · …the · —an  *(init:  the · The ·  The · the · nThe)*
- `key S_z`: —a · —an ·  nella · 'A ·  pra ·  cach · "a · cter  *(init:  the · the ·  The · The ·  a)*
- `key R`:  same ·  following · oretical · ses ·  slightest ·  latest · irt · same  *(init: apro · oretical · oret ·  same · atk)*
- `key R_z`:  ':: ·  Moh ·  '/', · aterial ·  Armen ·  quant · /AP ·  '/'  *(init:  JDK · apro · THR · altar · _AP)*
- `query S`:  arguably ·  ostensibly ·  supposedly ·  largely ·  reportedly ·  downright ·  hopefully ·  presumably  *(init:  itself ·  mainly ·  largely ·  admittedly ·  hopefully)*
- `query S_z`:  reportedly ·  ostensibly ·  sophistic ·  presumably ·  arguably ·  makeshift ·  envis ·  allegedly  *(init:  unten ·  themselves ·  yourself ·  itself ·  være)*
- `query R`:  w ·  favorite ·  ' · provided ·  favourite ·  Obs ·  ` ·  conduct  *(init:  weekdays · \r\n\r\n\r\n ·  G ·   \n\n\n · fred)*
- `query R_z`:  w · provide · provided · ]))\r\n ·  Obs ·  ' · Provide ·  ''  *(init: \r\n\r\n\r\n · \r\n\r\n ·   \n\n\n ·  G · fred)*

**Top keys:**

-  and open data, which brought value and purpose to⟪ the⟫ data—
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  not bump into anything.⏎I am disappointed due to⟪ the⟫ fact that
-  may behave as invasive species and spread disease.” While⟪ the⟫ fear of
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  Business Management⏎⏎One’s perspective determines how they view⟪ the⟫ world.
-  I did more and more research to figure out how⟪ the⟫ different pieces

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- —March 2007⏎⏎⏎Escher⟦ich⟧  →  ⟪⏎⏎⟫Volume  (0.98, h3)
-  as starting reference point for forecasting? http⟦://⟧  →  ⟪Take⟫ the  (0.85, h3)
-  TX -- (SBWIRE) --⟦ ⟧  →  ⟪Crow⟫dfunding  (0.93, h3)
-  For Download⏎Last checked : 21⟦ Minutes⟧  →  ⟪Read⟫ The  (0.95, h3)
-  luna⏎(Linnaeus,⟦ ⟧  →  ⟪Act⟫ias  (0.92, h3)
-  course⏎⏎With the enthusiastic support of the⟦ Saskatchewan⟧  →  ⟪Canadian⟫ high  (0.88, h3)

#### L9 kv1 c95 (head h3) — work 0.028, rate 0.544 | cos(k, init)=0.68, cos(q, init)=0.56, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`: loo · ()))\n\n · éné · .generated · """\r\n\r\n · cbc · Certificates · _BLE  *(init: """\r\n\r\n · """\n\n\n · __)\n\n\n · ()))\n\n · '))\n\n\n)*
- `key S_z`: loo · _runner · tplib · .generated · ANTE · _THREADS · cbc · éné  *(init: __)\n\n\n · /***************************************************************************\n · """\n\n\n · Scoped · """\r\n\r\n)*
- `key R`:  when · ambi ·  Capcom ·  Crimson ·  damn ·  Golden ·  assumption · prech  *(init: itter · Gem · %d · \r\n    \r\n · ocale)*
- `key R_z`:  Capcom ·  when ·  tied · =o ·  assumptions ·  Nvidia ·  $$$ ·  Crimson  *(init: Gem · itter ·  freaking · \r\n    \r\n · %d)*
- `query S`:  freaking ·  arguably ·  hopefully ·  largely ·  weird ·  sparkle ·  mostly ·  strangely  *(init:  scientist ·  Flag ·  blew ·  storyline ·  lived)*
- `query S_z`:  soaking ·  blew ·  blowing ·  freaking ·  soak ·  lust ·  paints ·  exploding  *(init: .INPUT ·  xnxx ·  locker ·  Flag ·  sqrt)*
- `query R`:  home ·  ours ·  above ·  here · -home ·  this ·  our ·  work  *(init:  ordering ·  orders · IOD ·  second ·  juga)*
- `query R_z`:  this ·  home ·  implied · -home ·  above ·  better ·  here ·  our  *(init:  ordering ·  orders ·  Casc ·  juga ·  second)*

**Top keys:**

-  option is if you have a VPN set up to⟪ the⟫ remote office
- . Therefore a Jupiter transit can bring you blessings of⟪ the⟫ items is
-  for vets, and put it right in front of⟪ the⟫ users."⏎⏎
-  because you have hundreds of email accounts and going with⟪ the⟫ above mentioned
-  it became time to drill, just how vacuous⟪ the⟫ surface the
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  her narrow-mindedness and overprotectiveness. Around⟪ the⟫ edges

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  happy? Choose a Jupiter transit. Carry⟦ out⟧  →   Choose a Jupiter transit. Carry⟪ out⟫ the  (0.49, h3)
-  the ratio is to be 1 :⟦ ⟧  →   water is 2 : ⟪1⟫.  (0.60, h3)
- ,000) or slipping (1 in⟦ ⟧  →   (1 in 3,⟪000⟫)  (0.51, h3)
-  the NFL isn't, the team isn⟦'t⟧  →   isn't, the team isn⟪'t⟫,  (0.34, h3)
-  2. Can TSN once and⟦ for⟧  →   "Canadian soil" once and⟪ for⟫ all  (0.58, h3)
-  still needs to acquire the global FSNames⟦ystem⟧  →   hold the global FSNamesystem⟪ lock⟫.  (0.44, h3)

#### L9 kv1 c107 (head h3) — work 0.019, rate 0.448 | cos(k, init)=-0.02, cos(q, init)=0.05, cos(k, q)=-0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  currently ·  very ·  hopefully ·  largely ·  openly ·  fundamentally ·  highly ·  specifically  *(init: "}\n\n · ()))\n\n · ')}\n · ))\r\n\r\n · '))\n\n\n)*
- `key S_z`: 】【 · &gt · &nbsp · &lt · </ · \u200b\u200b · &quot ·  \u200b\u200b  *(init: eros · burg · . · .Router · #)*
- `key R`:  &# ·   \n · &# ·  `{ · UTOR ·  [...]\n\n ·  nowrap · ?\n\n\n\n  *(init: thal · ")," · raj · bery · "],")*
- `key R_z`: UTOR ·  `{ ·  `/ ·   \n ·  &# · &# ·  verg ·  [...]\n\n  *(init: ")," · thal · raj · eling · "],")*
- `query S`: ()))\n\n · ])\n\n · ]\r\n\r\n · ']))\n\n · """\r\n\r\n · '})\n\n · '))\n\n · ')\r\n\r\n  *(init: """\r\n\r\n · """\n\n · ')\r\n\r\n · ()))\n\n · """\n)*
- `query S_z`: ()))\n\n · .Engine · ."< · ");\n\n\n · Functions · ');\n\n\n · '})\n\n · .\r\n\r\n  *(init: """\n ·  -*-\n · '''\n · """\n\n · '''\r\n)*
- `query R`: oen · ylum · ughs · ю · cul · []. · Ul · azines  *(init: etz · -* · reat · asley ·  \\()*
- `query R_z`: oen · Ul · ylum · ю · irsch · cul · []. · ズ  *(init: -* · etz ·  \\( · asley · reat)*

**Top keys:**

-  institution with a 2 week history of chills⟪ and⟫ non-product
-  For LinkedIn's Endorsements⏎⏎David Berkowitz⟪ is⟫ vice president
- /26/2012 -- Martell Brothers Studios⟪,⟫ LLC is
- ⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald Sterling⟪,⟫ Free Speech
-  India is preposterous. First of all,⟪ his⟫ attitude towards
-  knowing you guys" i cough before ending the call⟪.⟫ "i
-  Guillermo Furniture Store Concepts Paper Sonora, Mexico⟪ was⟫ the ideal
-  hear someone prying at your front door. They⟪ are⟫ trying to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the people, by the people, and⟦ for⟧  →   of the people, by the⟪ people⟫,  (0.64, h3)
-  Jefferson, “it expects what never was⟦ and⟧  →   Jefferson, “it expects what⟪ never⟫ was  (0.39, h3)
-  – December 22nd over and over⟦ and⟧  →   December 22nd over and⟪ over⟫ and  (0.92, h3)
-  Answers 9⏎⏎up vote 2⟦ down⟧  →  9 Answers 9⏎⏎up⟪ vote⟫   (0.68, h3)
- 9, last accessed July 7,⟦ ⟧  →   last accessed July 7,⟪ ⟫202  (0.35, h3)
- 2013) - News -⏎Switch Lights⟦⏎⏎⟧  →  3) - News -⏎Switch⟪ Lights⟫⏎⏎  (0.54, h3)

#### L9 kv1 c113 (head h2) — work 0.017, rate 0.420 | cos(k, init)=0.41, cos(q, init)=0.49, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`:  Judy ·  Tyr · Ty ·  Maui ·  Ty ·  Zo ·  TY ·  Von  *(init: elah ·  Ferr · itar · antal · ير)*
- `key S_z`:  Maui · Ty ·  Jaune ·  Ty ·  Yan · _TYP ·  TY ·  Judy  *(init: antal ·  Ferr · itar · aten · ipl)*
- `key R`: ’s · ’S · 's · 'S · ‘s · /Sh · /New · /M  *(init: ippo · ankind · -Mobile · dash · ILLE)*
- `key R_z`: /Sh · ’S · /M · 'S · ’s · /K ·  pioneered · 's  *(init: ankind · -Mobile · ippo ·  Sr · ILLE)*
- `query S`:  Judy ·  Maui ·  Bolivia ·  Tibetan ·  dizzy ·  tall ·  vodka ·  Ty  *(init:  Rafael ·  Ary ·  Melania ·  FHA ·  Batman)*
- `query S_z`: ipeg ·  Maui ·  Judy ·  Tah ·  Bolivia ·  Ty ·  Hudson ·  Wichita  *(init:  Rafael ·  Ary ·  Melania ·  ttk ·  FHA)*
- `query R`: eron ·  joking · ORA · ircle · ophobia ·  Companion · acin · yth  *(init: ington · ://' · ired · his ·  /^)*
- `query R_z`:  Maar · eron · _List · ircle ·  capitalized ·  joking · ف · 356  *(init:  /^ · ington · ://' · ías ·  Rams)*

**Top keys:**

-  we saw over 500 million customers of the Mar⟪riot⟫ hotels exposed
- : Saturniidae⏎Genus: Act⟪ias⟫⏎Species
-  of their Indiegogo project for "Mart⟪ell⟫ TV",
-  Rock Lee⏎⏎I’ve reviewed themes for NAR⟪UTO⟫, but
- ? Probably you were under the influence of a Uran⟪us⟫ transit.
-  center of the hockey universe. Its more pressure than⟪ Montreal⟫ because of
- ⏎A few black feathers landed on top of Vent⟪us⟫, some
-  and then in forums.⏎⏎I suppose the claim that⟪ Gandhi⟫'s legacy

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the species. For example, Phala⟦en⟧  →  . For example, Phala⟪en⟫opsis  (0.73, h2)
-  at⏎⏎About Martell Brothers Studios⏎⟦Mart⟧  →   video, has partnered with Mart⟪ell⟫ Brothers  (0.16, h3)
-  eat.' " -- 2 Thess⟦alon⟧  →   " -- 2 Thess⟪alon⟫ians  (0.99, h2)
-  manner.⏎    Just like Clomid;⟦ So⟧  →   manner.⏎    Just like Cl⟪omid⟫;  (0.44, h3)
- 1758)⏎⏎The Luna Moth (⟦Act⟧  →  e⏎Genus: Act⟪ias⟫⏎  (0.37, h3)
- ). Another common manifestation of a transit of⟦ Uran⟧  →   a Uranus transit. When⟪ Uran⟫us  (0.19, h2)

### L9 kv2

#### L9 kv2 c68 (head h4) — work 0.186, rate 0.491 | cos(k, init)=0.38, cos(q, init)=0.17, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  glamour ·  brilliance ·  myth ·  murky ·  sparkle ·  bastard ·  glitter ·  medieval  *(init:  speculate ·  Interestingly ·  innovate ·  highlighting ·  thankfully)*
- `key S_z`: .Singleton ·  Hentai ·  glamour ·  Mystic ·  CORPOR ·  LOGGER · logfile ·  Falk  *(init:  speculate ·  moreover ·  Interestingly ·  lacks ·  argue)*
- `key R`:  and ·  of ·  against · ’s ·  that · -free · 's · -com  *(init:  Figure · mont · .tv · dent · \xa0)*
- `key R_z`:  of ·  that ·  and · -free ·  against · -com · /int · /ex  *(init:  Figure ·  ate · Figure · ternal · .tv)*
- `query S`:  freaking ·  largely ·  hugely ·  looming ·  abound ·  wholly ·  purely ·  heavily  *(init:  largely ·  freaking ·  supposedly ·  understandably ·  hopefully)*
- `query S_z`:  freak ·  pillar ·  leaf ·  worldly ·  Meat ·  meteor ·  Infantry ·  meat  *(init:  decidedly ·  supposedly ·  largely ·  freaking ·  dangerously)*
- `query R`: , ·  that ·  ba · fair ·  and ·  research · fulness · Continue  *(init:  ― · nton ·  closed · closed · ius)*
- `query R_z`: , ·  that ·  ba ·  Larry · -pass ·  and ·  suppl · -ad  *(init:  ― ·  closed · closed · nton ·  molecular)*

**Top keys:**

-  your audience’s interest in mind, practice “other⟪-oriented⟫” speech
-  vintage-era hockey. What-the-#@!%⟪#⟫ is prime
- Ice cream cone cupcakes were a huge hit!⏎⏎Had⟪ley⟫ had a
-  its liability. Click here to read our full website⟪ disclaimer⟫.⏎⏎Calculate
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
- LIFE. 43 pages.⏎Academic literature⟪ review⟫⏎ 
- ’s not even a main character as more as side⟪ main⟫). 
-  unknown and doubtless varies in relation to pretest⟪ probability⟫, depending

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎Instant payments⏎⏎High density environments Their⟦ person⟧  →  ⟪Gain⟫ up  (0.96, h4)
- 1 overall draft choice should slide off like⟦ water⟧  →  ⟪Wednesday⟫,  (0.96, h4)
-  At times the two countries have 'ag⟦reed⟧  →  ⟪Ele⟫ven  (0.85, h4)
- inal fluid. The brain works by sending⟦ neuro⟧  →  ⟪Brain⟫ Injury  (0.87, h4)
- , with higher education experiencing it’s own⟦ ground⟧  →  ⟪Say⟫ it  (0.91, h4)
-  article as:"Communication and Individual Perception,"⟦ in⟧  →  ⟪Communication⟫ and  (0.93, h4)

#### L9 kv2 c59 (head h5) — work 0.084, rate 0.481 | cos(k, init)=0.32, cos(q, init)=0.66, cos(k, q)=-0.00

**Lens reads (trained; init in parentheses):**

- `key S`: ])\r\n\r\n · ]\r\n · ))\r\n · ]\r\n\r\n · )\r\n\r\n · "}\n\n · ]))\r\n · )))\r\n  *(init: ])\r\n\r\n · )]\n\n · "}\n · ()))\n\n · ']\n\n)*
- `key S_z`: . · , · ) · $ · \r\n · \n · ] · }  *(init: "\',\n · "}\n · });\n\n · ']\n\n · `;\n)*
- `key R`: eri · achu ·  ani · inged · /she · 円 · apo · idi  *(init: dfd · ench · /Open · ser · elder)*
- `key R_z`: achu · inged ·  Cubs ·  ani · tf · eri ·  Café ·  Daly  *(init: dfd · DataBase · /D · embedding · /C)*
- `query S`:  hopefully ·  somehow ·  abound ·  Ironically ·  arguably ·  supposedly ·  vastly ·  ironically  *(init:  sparkle ·  freaking ·  somehow ·  basically ·  Ironically)*
- `query S_z`:  Ironically ·  suede ·  silhouette · iasco · -existent ·  embarked ·  specular ·  sideways  *(init:  Skinny ·  holog ·  contradictions ·  Unblock ·  Afterwards)*
- `query R`: \xa0 · , ·  ( ·  and ·  for ·  at ·  but ·  to  *(init: \xa0 · , ·  called ·  they ·  Obt)*
- `query R_z`: , ·  ( · \xa0 ·  for ·  and ·  but ·  at ·  to  *(init: , ·  called · \xa0 ·  they ·  Obt)*

**Top keys:**

-  to improve specificity, thereby avoiding fruitless investigative efforts⟪ (⟫1).
-  operation.’⏎⏎Walking while checking the map for ten minutes⟪,⟫ I arrive
-  queens once copulated with dead horses at religious ceremonies⟪,⟫ where the
- especially if birth control was applied). Another common manifestation⟪ of⟫ a transit
-  participate in talks planned for September.This is the start⟪ of⟫ the US
- ,2 producing more than $100 billion in revenues⟪,⟫3 and
-  ways to go crazy and be diagnosed as schizophrenic⟪.⟫ A comprehensive
- , on the other hand, is a sniper rifle⟪.⟫ The company

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  owners need to know about valuation⏎⏎Read⟦ time⟧  →  ⟪⏎⏎⟫Support  (0.86, h5)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.95, h5)
- 3):520. doi:10.⟦320⟧  →  ⟪⏎⏎⟫Volume  (0.89, h5)
- Physiologic gynecomastia⟦ occurs⟧  →  ⟪G⟫yn  (0.87, h5)
-  question⏎⏎9 Answers 9⏎⏎up⟦ vote⟧  →  ⟪Take⟫ the  (0.81, h5)
- hr duration.⏎Start Test⏎⏎   Time⟦ Left⟧  →  ⟪A⟫pt  (0.82, h5)

#### L9 kv2 c1 (head h4) — work 0.053, rate 0.498 | cos(k, init)=0.15, cos(q, init)=0.10, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  largely ·  amidst ·  amid ·  vastly · ’ve ·  along ·  mostly · -ish  *(init: _ant · /python · =tmp · ,tmp · _INF)*
- `key S_z`: ated · asad · atted · itates · aits · iful · ful · inded  *(init: /cpp · _INF · -------------- · =tmp · _ant)*
- `key R`: theless · soever · /from · semblies ·  fellow ·  circum · unto · ään  *(init:  pe ·  appe · pez · .flags · PATH)*
- `key R_z`: theless ·  circum ·  multim · tu ·  putting · ensively · 注 ·  doing  *(init:  appe ·  pe · .flags ·  polluted · newline)*
- `query S`:  vastly ·  wildly ·  radically ·  oddly ·  abound ·  largely ·  strangely ·  blatantly  *(init:  alot ·  kinda ·  ppl ·  greatly ·  scary)*
- `query S_z`:  disb ·  shards ·  tends ·  ard ·  adap · 稍 ·  shades ·  atl  *(init:  alot ·  ridic ·  giants ·  splitted ·  trouve)*
- `query R`:  onto ·  on · , ·  to ·  and · unte ·  that ·  of  *(init:  idol · Es · ods · my · essim)*
- `query R_z`:  to ·  on · , ·  and ·  onto ·  of · -equ · .  *(init:  idol · Es · .by · essim · /etc)*

**Top keys:**

-  vintage-era hockey. What-the-#@!%⟪#⟫ is prime
- pees)?⏎⏎⏎⏎⏎⏎A shopkeeper purchased 415 kg⟪.⟫ of price
-  rooftop is so exhausted and you donor have the means⟪ to⟫ have it
-  modifications, elimination of non-functional proteins etc⟪..⟫ Dist
-       had originally been used by other compilers, aside⟪ from⟫ QB.
-  to do anything here, and I couldn't very⟪ well⟫ plan something
- -source spread is unknown and doubtless varies in relation⟪ to⟫ pretest
-  message tailored to the listener or readers’ needs such⟪ that⟫ an association

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  underdeveloped infrastructures, which also⟦ tends⟧  →   metrics. Sadly, this tends⟪ to⟫ happen  (0.89, h4)
- . It is truly the most ridiculous thing⟦ I⟧  →   Most Ridiculous Thing I⟪’ve⟫   (0.91, h4)
-  82 Kgs., 67K⟦gs⟧  →   recorded as 54 Kgs⟪.,⟫   (0.31, h4)
- ators are approximate only and should not be⟦ relied⟧  →  ⟪Learn⟫ About  (0.89, h4)
-  other than tension-type headaches is suspected.⟦ Compared⟧  →  's examination will be normal apart⟪ from⟫ the  (0.52, h4)
-  US president Donald Trump moved to launch long⟦-prom⟧  →  ⟪﻿⟫Us  (0.94, h4)

#### L9 kv2 c88 (head h4) — work 0.050, rate 0.507 | cos(k, init)=0.39, cos(q, init)=0.01, cos(k, q)=+0.37

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · ']))\n\n · "}\n\n · })\n\n\n · """\r\n\r\n · """\n\n\n · '))\n\n\n · __)\n\n\n  *(init: ()))\n\n · """\n\n\n · ."""\n · """\r\n\r\n · """\n\n)*
- `key S_z`: =plt · formatted ·  -*-\n · """\n · USE · Scoped · eros · loo  *(init: ."""\n · 649 · downloads · .Cond · .Cmd)*
- `key R`: -my · ogne · aches · -ar · xEF ·  #@ · avid · ante  *(init: ivel · hof · prise ·  Half ·  beh)*
- `key R_z`: \tcnt · ogne · -my · -ar · aches · =o · STDOUT · xEF  *(init: ivel · hof ·  Half ·  beh · 案)*
- `query S`:  arguably ·  largely ·  primarily ·  mainly ·  overwhelmingly ·  squarely ·  notoriously ·  extraordinarily  *(init:  members ·  years · -ranging ·  noting ·  might)*
- `query S_z`:  quelque · -editor ·  whistlebl ·  Gibraltar · -builder ·  wohl ·  WARNING ·  Goldberg  *(init: bing ·  instances ·  members · ging · ining)*
- `query R`:  at ·  that ·  another ·  only ·  prob ·  accommodations · оя ·  when  *(init: sap · Term ·  Franken · ENCE ·  Term)*
- `query R_z`:  at ·  that ·  accommodations · big ·  prob ·  adap ·  another ·  led  *(init: sap · Term ·  Franken · Frequency · EMBER)*

**Top keys:**

-  php statdard IMAP library.⏎⏎  ⟪1⟫. Write
-  using Youtube as their primary platform. More information about⟪ the⟫ company can
-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  what is going to happen with astrology transits.⟪ If⟫ your life
- , if each packet weighs 1kg?⏎⏎⏎⏎⏎⏎In⟪ how⟫ many different
-  on the use of anti-inflammatory painkillers.⟪ As⟫pirin
- guru" or the dreaded "ninja."⟪ In⟫ such cases
-  occupations end not long before it begins to rain.⟪ In⟫ case there

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 1. If the ratio is to be⟦ ⟧  →   of milk and water is ⟪2⟫ :  (0.33, h4)
-  a recent (and a second not-so⟦-re⟧  →  ⟪Skip⟫ to  (0.72, h4)
-  cared or have ever wanted to protect?⟦ Do⟧  →   Why it concerns me? Do⟪ you⟫ really  (0.74, h4)
- : Insecta⏎Order: L⟦ep⟧  →  ⟪Act⟫ias  (0.94, h4)
-  2018⏎⏎As 2018⟦ draws⟧  →  ⟪Cy⟫ber  (0.95, h4)
- ⏎⏎⏎Austin, TX -- (SBW⟦IRE⟧  →  ⟪Crow⟫dfunding  (0.95, h4)

### L9 kv3

#### L9 kv3 c95 (head h6) — work 0.024, rate 0.448 | cos(k, init)=0.58, cos(q, init)=0.63, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · """\r\n\r\n · "}\n\n · '))\n\n\n · ']))\n\n ·  })\n\n\n · '))\n\n · .)\n\n\n\n  *(init: """\r\n\r\n · ==========\n · )]\n\n · ()))\n\n · })\r\n\r\n)*
- `key S_z`: iciones · ANTE ·  -*-\n · USE · ierrez · formatted · .Integer · verages  *(init: ==========\n · tbody · /***************************************************************************\n · Scoped · *******\n)*
- `key R`: ses · oph ·  easiest ·  following · êm · ory · oret ·  ])  *(init:  following · —you · —is ·  easiest ·  hardest)*
- `key R_z`:  masking · CID ·  ]) · ivet · êm ·  Capcom ·  $$$ ·  technical  *(init:  following · —you ·  freaking ·  @" · Gem)*
- `query S`:  freaking ·  largely ·  abound ·  understandably ·  vastly ·  hopefully ·  arguably ·  decidedly  *(init:  freaking ·  largely ·  primarily ·  mostly ·  incredibly)*
- `query S_z`:  ego ·  miser ·  freaking ·  geared ·  wardrobe ·  clums ·  misogyn ·  creed  *(init:  freaking ·  incredibly ·  those ·  mucho ·  primarily)*
- `query R`:  automatically ·  only ·  basically ·  inf ·  officially ·  familiar ·  either ·  just  *(init:  inf ·  fellow · otics · obar ·  mov)*
- `query R_z`:  automatically ·  basically ·  inf ·  only ·  just · eprom ·  officially ·  a  *(init: ")),\n ·  DOMAIN · Iso ·  wasting ·  inf)*

**Top keys:**

-  your link it does not sound applicable at all.⟪ The⟫ market cares
-  using Youtube as their primary platform. More information about⟪ the⟫ company can
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
- -day living.⏎⏎Now that those details are out of⟪ the⟫ way,
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
- ?⏎⏎⏎Q: You sound optimistic and pessimistic at⟪ the⟫ same time
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  less secure of all options -- I could⟦ be⟧  →   of all options -- I could⟪ be⟫ wrong  (0.44, h6)
- . The new study, while rough around⟦ the⟧  →   new study, while rough around⟪ the⟫ edges  (0.32, h6)
-  should slide off like water off a duck⟦'s⟧  →  ⟪Wednesday⟫,  (0.74, h7)
-  headaches, vomiting, dizziness and problems⟦ remembering⟧  →  ⟪Brain⟫ Injury  (0.68, h7)
-  convulsions, irritability, difficulty⟦ in⟧  →  ⟪Thursday⟫,  (0.79, h7)
- ⏎⏎5669463776_afe945⟦920⟧  →  ⟪Say⟫ it  (0.84, h7)

#### L9 kv3 c68 (head h7) — work 0.022, rate 0.500 | cos(k, init)=0.41, cos(q, init)=0.48, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`: .checkBox · _estimators · _DELAY · Merge · bcrypt · _HEADERS · _receiver · SendMessage  *(init:  destroying ·  destroys ·  overpower · \tthe ·  harming)*
- `key S_z`: .checkBox · Merge · Nombre · _keys · _buffers · .Keys · ierrez · erialized  *(init:  localize ·  overpower · \tthe ·  skewed ·  piercing)*
- `key R`:  instead · .protobuf ·  (?) ·  ($( ·  ante · (TM ·  other ·  later  *(init:  following ·  likes ·  resulting · oretical ·  ($()*
- `key R_z`: .protobuf ·  (?) · Skipping · 配 · .Other · unused ·  ante · =o  *(init:  resulting ·  (+ ·  following ·  likes ·  confines)*
- `query S`:  wield ·  swirling ·  suede ·  powerhouse ·  squarely ·  thwart ·  shimmer ·  priceless  *(init:  heavily ·  abound ·  vastly ·  squarely ·  wildly)*
- `query S_z`:  splice ·  suede · exterity ·  fountain ·  shipment ·  infused ·  instrumental ·  enclave  *(init:  piercing ·  frivol ·  indiscrim ·  \u200b\u200b ·  predomin)*
- `query R`: ..."\n · \xa0 · \xa0\n ·  ..."\n · ...\n ·  Over · ..."\n\n ·  wearing  *(init:  over · quences ·  recognised · lycer · free)*
- `query R_z`:  ply · --\n · ..."\n ·  belts ·  Blind ·  wearing · ...")\n · \xa0\n  *(init:  over · quences ·  recognised · lycer · free)*

**Top keys:**

-  for vets, and put it right in front of⟪ the⟫ users."⏎⏎
-  is a sure check for this kind of material.⟪ The⟫ higher the
- 2, then the quantity of water to be further⟪ added⟫ is:⏎⏎⏎⏎⏎⏎
-  scales, and some develop underground stems called stol⟪ons⟫. All
-  public funds for a stadium nor favorable tax treatment for⟪ the⟫ league will
-  time training sessions remember muscle is metabolically active so⟪ the⟫ more sensitive
-  for his upcoming album that now has 65K⟪ views⟫ and 
-  look happy? Choose a Jupiter transit. Carry out⟪ the⟫ astrological

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  deficient in MAO (monoamine oxid⟦ase⟧  →  ⏎Platelets deficient in MA⟪O⟫ (  (0.68, h7)
-  and needed to leave, so for him⟦ to⟧  →   night he was giving the boots⟪ to⟫ Leaf  (0.62, h7)
-  them (well, most of them⟦ did⟧  →  6 billion in debt and investors⟪ thanked⟫   (0.70, h7)
-  provide enough direct current (DC), stored⟦ in⟧  →   direct current (DC), stored⟪ in⟫ a  (0.46, h7)
-  kind of material. The higher the check⟦ is⟧  →   of material. The higher the⟪ check⟫ is  (0.43, h7)
-  marked the holes with a pen.⏎⏎Black⟦ hole⟧  →   holes with a pen.⏎⏎Black⟪ hole⟫⏎⏎  (0.50, h7)

#### L9 kv3 c107 (head h6) — work 0.018, rate 0.535 | cos(k, init)=0.01, cos(q, init)=0.19, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  staunch ·  largely ·  supposedly ·  issuance ·  ostensibly ·  atroc ·  dwind ·  goofy  *(init: １０ · 수 · _HEADERS · """\n\n\n · ANTE)*
- `key S_z`:  entr ·  aujourd ·  camar ·  eius · contained ·  burner ·  plight ·  issuance  *(init: .touches · =plt · _rules · .stdin · chedulers)*
- `key R`: ...\n\n\n · &quot · ,...\n · ..."\n · idget ·  [...]\n\n ·  staples · ewidth  *(init: adro · rier · olate · arma · iers)*
- `key R_z`: Oh ·  torso · istor · ...",\n · &quot · ..."\n · idget ·  staples  *(init: rier · adro ·  Pavel · Seat ·  Foster)*
- `query S`: """\r\n\r\n · ')\r\n\r\n · ()))\n\n · """\n\n\n · """\n\n · })\n\n\n · '))\n\n\n · __)\n\n\n  *(init: ANTE · ()))\n\n · """\r\n\r\n · """\n\n\n · _HEADERS)*
- `query S_z`: """\n\n\n · __)\n\n\n · """\n · "\n\n\n · """\n\n · """\r\n\r\n ·  """\n · ')\n\n\n  *(init: -Requested · _headers · _PREF · _HEADERS · ANTE)*
- `query R`: emo · umar · mite · grow · phans ·  ::= · ettle · mium  *(init: ettle ·  intel ·  me ·  damn · us)*
- `query R_z`: emo · umar · .Rotate · HttpClient · grow · moid ·  Monk · mite  *(init:  intel ·  damn ·  concentrating ·  intelligence ·  Intelligence)*

**Top keys:**

-  a schedule and score board that showcase local high school⟪ teams⟫. Each
- :7 reads: " ... and you can help⟪ them⟫ any time
-  a free mobile application to allow Youtube and users to⟪ create⟫ customized television
-  is not really to determine “whether such isolates⟪ are⟫ truly related
- . Go! Go! Here We Go! Rock⟪ Lee⟫⏎ 
-  Look at the center of the flowers to identify l⟪ilies⟫ and orch
-  ¦ Salivary Gland⏎Salivary⟪ Stones⟫⏎⏎Sal
- . of sugar is Rs. 255, the⟪ cost⟫ of 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  again" as "born from above."⟦ Two⟧  →  ⏎⏎Two problems with this passage⟪.⟫ One  (0.26, h6)
-  balance me out?⏎no reactions⏎⏎comments⟦ (⟧  →   out?⏎no reactions⏎⏎comments⟪ (⟫7  (0.37, h6)
-  overall draft choice should slide off like water⟦ off⟧  →   draft choice should slide off like⟪ water⟫ off  (0.48, h6)
- iyaku no Cinderella” by a⟦ long⟧  →   no Cinderella” by a⟪ long⟫ shot  (0.57, h6)
-  Do these people have a rational bone in⟦ their⟧  →   Do these people have a rational⟪ bone⟫ in  (0.52, h6)
-  in the title role was a risk that⟦ paid⟧  →   title role was a risk that⟪ paid⟫ off  (0.66, h6)

#### L9 kv3 c19 (head h7) — work 0.015, rate 0.477 | cos(k, init)=0.36, cos(q, init)=0.39, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  campus ·  Portland ·  plaza · Portland ·  monastery · Center ·  city · Church  *(init:  sessions ·  Teams ·  booth ·  staffer ·  Session)*
- `key S_z`:  Junction · Center · -center · CENTER ·  centers ·  Petersburg · anghai ·  Valley  *(init: GroupBox ·  submenu ·  ROOM · Session ·  Trailer)*
- `key R`:  vicinity ·  locations · where ·  where ·  location ·  area ·  inaccessible ·  frequ  *(init: ded ·  manager · /wait · again · -manager)*
- `key R_z`:  locations ·  vicinity ·  location · (where ·  inaccessible · where ·  area ·  where  *(init: /wait · ded ·  segment ·  manager ·  Segment)*
- `query S`:  Occupy ·  Mormons ·  Mormon ·  permanently ·  Manhattan ·  merely ·  largely ·  ideally  *(init:  Kia ·  Albuquerque ·  Roma ·  Connie · azio)*
- `query S_z`: boa ·  Occupy · (Page ·  Bloomberg · icago ·  Mormon · [word ·  wrongdoing  *(init:  Kia · azio ·  Albuquerque · icago ·  qui)*
- `query R`:  locations ·  location · locations ·  Locations ·  Location · location · Location ·  places  *(init:  locations ·  stage ·  subdivisions ·  enclosure ·  subdiv)*
- `query R_z`:  locations ·  Locations ·  location · locations · _locations · Locations · location · Location  *(init:  subdiv · _vertical ·  Cliff ·  subdivisions · _bottom)*

**Top keys:**

-  my clothes, and I head towards Fureai⟪ Park⟫.⏎⏎Confirm
-  I know. Everyone is living together at Fraser's⟪ Ridge⟫. Jamie
-  in USA. I need to connect to a Server⟪ there⟫ in order
-  act on their feelings. Both live at a residential⟪ center⟫ run by
- ic helix in Brl1 is required for⟪ nuclear⟫ pore complex
-  infrastructure in South America so that Colombia becomes the regional⟪ hub⟫ for operations
-  water and assist an NGO working in⟪ rural⟫ Haiti.
- ⏎⏎I lugged the two items back to my⟪ office⟫, to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  minutes, I arrive at Departure Ward⟦ ⟧  →   head towards Departure Ward ⟪6⟫.’  (0.87, h7)
-  Opener at the wonderful venue Gas Monkey⟦ Live⟧  →   Season Opener at the wonderful⟪ venue⟫ Gas  (0.26, h6)
-  or the Artibonite ⟦Val⟧  →   or the Artibon⟪ite⟫   (0.59, h7)
-  is the somatosensory cortex;⟦ the⟧  →   research. The ante- r⟪ior⟫ zone  (0.39, h7)
-  of Guillermo’s competitors currently only operating⟦ out⟧  →  ermo’s competitors currently only operating⟪ out⟫ of  (0.19, h7)
-  conscious, running a school for impoverished kids⟦ in⟧  →   the human spirit unfolds in a⟪ Montreal⟫ choir  (0.70, h6)

### L9 kv4

#### L9 kv4 c49 (head h8) — work 0.045, rate 0.279 | cos(k, init)=0.30, cos(q, init)=0.70, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`: __), · ")), · ."), · )))), · ])), · )， · ))), · )),  *(init: )'],\n · ==========\n · """\r\n\r\n ·  -*-\n · ูล)*
- `key S_z`: __), · ， · , · ), · ")), · ."), · )", · )),  *(init: ==========\n · /***************************************************************************\n · ertas · \']", · ",-)*
- `key R`: /or ·  let ·  although ·  therefore ·  hence ·  thereby · rift ·  especially  *(init: ses · /"+ · +": · claimer · []")*
- `key R_z`:  let ·  although · /or ·  therefore ·  perhaps ·  possibly ·  hence ·  suffice  *(init: /"+ · +": · ses · 739 · []")*
- `query S`:  vastly ·  abound ·  largely ·  looming ·  mostly ·  Mostly ·  hopefully ·  moot  *(init: ้อ · Scoped · xcb · -Smith · .flush)*
- `query S_z`:  faut ·  sotto ·  perv ·  whims ·  moot · 稍 ·  Widow ·  wis  *(init: xcb · ôt · ognito · fone · .flush)*
- `query R`:  on ·  actually ·  directly ·  a ·  another ·  pro ·  at ·  professional  *(init: Cap · acci ·  mar ·  pro ·  Cap)*
- `query R_z`:  on ·  actually ·  directly ·  a ·  purely ·  an ·  at ·  entirely  *(init: Cap ·  mar ·  Caps · CAP ·  pro)*

**Top keys:**

-  the time he refused to rent apartments to black people⟪,⟫ or the
-  meditation or concentration practices designed to enhance sustained voluntary attention⟪,⟫ and cul
- . Peak⏎⏎The Problem of Crimes Against Tourists⟪⏎⏎⟫This guide
-  has taken its form on Earth.⏎⏎I finish breakfast⟪,⟫ wear my
-  always state that the risk of someone getting food poisoning⟪,⟫ or salmon
-  shape, and has tons of space inside the desktop⟪.⏎⏎⟫IKEA
-  response to this threat to their security.⏎⏎Military changes⟪⏎⏎⟫The new
- , American President Truman extended recognition to the new state⟪,⟫ the beginning

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎  • Visitor Address⏎    Th⟦orm⟧  →  ⟪•⟫ E  (0.88, h9)
- 5 Portland, OR⏎⏎Center for Problem⟦-O⟧  →  ⟪201⟫5  (0.88, h9)
-  Professor, updated September 29, ⟦201⟧  →  ⟪Communication⟫ and  (0.93, h9)
-  study binaryoptions brokers org Peters and P⟦lo⟧  →  ⟪Gain⟫ up  (0.84, h9)
-  on game writing on Wednesday, yet Chuck⟦ Wend⟧  →  ⟪Pred⟫ator  (0.88, h9)
-  in Kansas City.⏎Photo: Charlie R⟦ied⟧  →  ⟪New⟫ Research  (0.84, h9)

#### L9 kv4 c70 (head h8) — work 0.034, rate 0.526 | cos(k, init)=0.54, cos(q, init)=0.36, cos(k, q)=+0.45

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · bcrypt · ANTE · __)\n\n\n · Ascending · ']))\n\n · .generated · })\n\n\n  *(init: ']))\n\n · "}\n\n ·  })\n\n\n · ')\n\n\n\n · ))\r\n\r\n)*
- `key S_z`: _BLOCKS · .Integer · bcrypt · ANTE · aken · .generated · _COUNTER · Ascending  *(init: =======\n · ="">\n · ===============\n · __":\n · =""/>\n)*
- `key R`: -my · auce ·  when ·  if · 等 ·  #@ ·  Cam ·  equivalent  *(init:  when · ardu ·  that · acci ·  Lim)*
- `key R_z`:  Pf · -my ·  Cam ·  Unused ·  when · 等 ·  if ·  clot  *(init:  when ·  that ·  Zhou ·  placing · ardu)*
- `query S`:  freaking ·  literally ·  sparkle ·  priceless ·  stuff ·  bliss ·  owning ·  possibly  *(init:  freaking ·  understandably ·  officially ·  blatantly ·  exclusively)*
- `query S_z`:  lays ·  earning ·  captures ·  laying ·  gaining ·  gains ·  capture ·  gain  *(init:  proves ·  proving ·  prove ·  explaining ·  suing)*
- `query R`:  finally ·  another ·  something ·  whatever · adr ·  internal ·  … ·  a  *(init: aso · affe ·  already · endi ·  anyway)*
- `query R_z`:  whatever ·  finally · adr · ……\n\n ·  something · Finally ·  internal ·  Mg  *(init: affe ·  anyway · afi ·  already · .LOG)*

**Top keys:**

-  27 packets, if each packet weighs 1⟪kg⟫?⏎⏎⏎⏎⏎⏎In
-  overall forecast? Can it look happy? Choose a⟪ Jupiter⟫ transit.
-  scales, and some develop underground stems called stol⟪ons⟫. All
-  dropped in each of the bolts. I put a⟪ fat⟫ washer on
-  choking on food is rated at 1 in ⟪500⟫0 odds
- ine Youtube to create a Veterans channel that pulls in⟪ hundreds⟫ of videos
-  control over your server, I will recommend using P⟪EAR⟫'s Net
-  impart the most common transformation and you will utilise the⟪ brighter⟫ muscle groups

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ,000) or slipping (1 in⟦ ⟧  →   (1 in 1,⟪000⟫),  (0.35, h8)
- 1. If the ratio is to be⟦ ⟧  →   of milk and water is ⟪2⟫ :  (0.73, h8)
-  the transits point to sadness? Look⟦ for⟧  →   from the transits point to⟪ sadness⟫?  (0.48, h8)
- 400 % from $47,183 to⟦ $⟧  →   soar and increase more than ⟪400⟫ %  (0.72, h9)
-  already. In fact... Your existence is⟦ a⟧  →  . And there's always a⟪ loophole⟫ out  (0.61, h9)
-  "If you don't look at things⟦ from⟧  →   saying "You must be from⟪ God⟫ because  (0.35, h9)

#### L9 kv4 c46 (head h8) — work 0.025, rate 0.473 | cos(k, init)=0.56, cos(q, init)=0.68, cos(k, q)=+0.41

**Lens reads (trained; init in parentheses):**

- `key S`:  mainly ·  largely ·  knot ·  flurry ·  kinds ·  glance ·  widely ·  keen  *(init: о · ो · ο · O · \xa0\xa0)*
- `key S_z`:  knot · nad · ód · ể · cf · (^ · ="../../ ·  vener  *(init: о · nd · \xa0\xa0 · ly · 00)*
- `key R`: \n \n · &quot · \n ·  nowrap · alach ·  rew · stract · ewidth  *(init: %C · &quot · ...] · \n \n · duck)*
- `key R_z`: \n \n ·  rew · stract · &quot ·  − · alach · -array · moil  *(init: ăr · ...] · %C ·  handguns · ř)*
- `query S`: """\r\n\r\n · ())\r\n\r\n · ')\r\n\r\n · })\r\n\r\n · ))\r\n\r\n · })\n\n\n · ]\r\n\r\n · '))\n\n\n  *(init: })\r\n\r\n · '))\n\n · )]\n\n · ))\r\n\r\n · ')\r\n\r\n)*
- `query S_z`: ()},\n · ())\r\n\r\n · ：\n\n ·  '-')\n · ()\r\n\r\n\r\n · +\n · ()})\n · !")\r\n  *(init: ----\n\n · :');\n ·  '-')\n · }]\n · )],\n)*
- `query R`: etimes · ustin · ITTER ·  ::= · integral ·  că · LEASE · __':\r\n  *(init: alin · UFF · amar · IRO · :System)*
- `query R_z`: etimes · integral ·  Norm · -ren ·                           ·  că · .abspath · >¦  *(init:  Integral ·  besie · _STRUCTURE · _integral ·  dos)*

**Top keys:**

- Test Instructions :⏎⏎1. The Test is 1⟪hr⟫ duration.⏎
- age and best time to take?⏎⏎Is there a⟪ website⟫ to advise
-  a 2 week history of chills and non⟪-product⟫ive cough
- ⏎⏎The sun sets behind a smokestack in Kansas⟪ City⟫.⏎⏎The
-  J. Wampler, PhD⏎In Cre⟪ole⟫ kapab
-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
- 8⏎⏎Why Indian Idol 4 is such a⟪ compelling⟫ show⏎⏎
- 2011⏎⏎Black Hole⏎⏎A black hole is⟪ a⟫ region of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  It is truly the most ridiculous thing I⟦’ve⟧  →  ulous Thing I’ve He⟪ard⟫⏎⏎  (0.66, h9)
- gs.of sugar, 21 kgs⟦.⟧  →   of 18 kgs.of⟪ sugar⟫,  (0.31, h8)
- , and in the case of the Sans⟦krit⟧  →   in the case of the Sans⟪krit⟫,  (0.12, h8)
-  the presence of a newly created block.⟦ The⟧  →   and getAdditionalBlock(). The⟪ first⟫ method  (0.70, h8)
-  these appear in April and May, and⟦ the⟧  →   two generations each year. The⟪ first⟫ of  (0.76, h8)
-  social games, and EA took the axe⟦ to⟧  →  . The bottom fell out of⟪ social⟫ games  (0.47, h8)

#### L9 kv4 c19 (head h8) — work 0.021, rate 0.367 | cos(k, init)=0.36, cos(q, init)=0.68, cos(k, q)=+0.00

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe ·  it ·  It ·  the · It ·  This ·  this ·  Its  *(init: \n\n\n\n\n\n\n · `;\n\n · /\n\n\n · */\n\n · */\n)*
- `key S_z`: 其 · EqualTo · Its ·  it ·  its ·  Its · .theme · It  *(init: -\n · .Msg · `;\n\n · Rejected · MOD)*
- `key R`:  latter ·  same · \n ·  respective · chy ·  usual · oron · amespace  *(init: ogl · OTH · ion · :D · ione)*
- `key R_z`:  latter · amespace ·  same ·  usual · oron · chy ·  exact · .remote  *(init: OTH · :D · ogl · airo · /format)*
- `query S`:  Sevent ·  Coast ·  heck ·  freaking ·  Ironically ·  Geek ·  fict ·  Katy  *(init:  JUST ·  OMG ·  OWN ·  LOVE ·  freaking)*
- `query S_z`:  Sevent ·  Tek ·  Grape · Tek ·  Colbert ·  Gdk ·  GRAT ·  Coast  *(init:  OWN ·  JUST ·  OMG ·  Ground · 》)*
- `query R`: aron ·  P ·  Co ·  Ret · iks · avel ·  Prop ·  Der  *(init: rah · imax · DMI ·  sincerely · kdir)*
- `query R_z`: aron ·  Co ·  Ret ·  Der ·  P ·  Prop · iks ·  puck  *(init:  sincerely · rah · imax · DMI · kdir)*

**Top keys:**

-  may behave as invasive species and spread disease.” While⟪ the⟫ fear of
-  most ideal choice where you can get modest arrangements for⟪ the⟫ materials that
-  area is reddish and swollen.⏎⏎Diagnosis of⟪ the⟫ condition is
-  up call to do something about it.⏎⏎We expect⟪ the⟫ proportion of
-  video sharing," said Carey Martell, CEO of⟪ the⟫ company.
-  Business Management⏎⏎One’s perspective determines how they view⟪ the⟫ world.
-  soon as your life is not an authentic expression of⟪ the⟫ beliefs and
-  not bump into anything.⏎I am disappointed due to⟪ the⟫ fact that

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ," in The Business Professor, updated September⟦ ⟧  →  ⟪Communication⟫ and  (0.95, h8)
- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.87, h8)
- -Timing at Evil Organization⏎Author /⟦ Cher⟧  →  ⟪Chapter⟫   (0.89, h8)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.94, h8)
- ographically romanized to shamatha) "⟦cal⟧  →  ⟪Psych⟫ology  (0.85, h8)
- March 2007⏎⏎⏎Escherich⟦ia⟧  →  ⟪⏎⏎⟫Volume  (0.86, h8)

### L9 kv5

#### L9 kv5 c49 (head h10) — work 0.055, rate 0.297 | cos(k, init)=0.36, cos(q, init)=0.69, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`: The ·  the ·  The · “The · .The · the · \tThe · -the  *(init: ！” · ==========\n · ？” · ############################################################ · :'+)*
- `key S_z`: tbody · chts · .EXIT · ertas · IALIZED · iciones · AMERA · .opendaylight  *(init: ************************************************************************ · ertas · tbody · .EXIT · ==========\n)*
- `key R`:  following · oret ·  same · ses ·  slightest · oretical ·  foregoing ·  aforementioned  *(init:  following · anine ·  slightest · —he · 里)*
- `key R_z`: oret · ses ·  foregoing ·  same ·  following ·  outset ·  slightest ·  easiest  *(init:  following ·  slightest · 里 · anine · kip)*
- `query S`:  hopefully ·  abound ·  squarely ·  freaking ·  understandably ·  storefront ·  wildly ·  overwhelmingly  *(init: hive ·  nå · ูล ·  Boeh · rale)*
- `query S_z`:  livest ·  xnxx ·  Zika ·  Barcl · ไ ·  hjem ·  nå ·  haya  *(init: hive · ifndef ·  nå · emony · koa)*
- `query R`:  a ·  that ·  King ·  Str ·  atop ·  pic ·  Vis · asa  *(init:  live · nea ·  mar ·  ti · Live)*
- `query R_z`:  Str ·  a ·  King ·  that ·  atop ·  Vis ·  str ·  an  *(init:  ti ·  mar ·  live · Live · nea)*

**Top keys:**

-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  and open data, which brought value and purpose to⟪ the⟫ data—
-       Shore movies. ⏎     We can't say⟪ the⟫ same for
-  may behave as invasive species and spread disease.” While⟪ the⟫ fear of
-  using Youtube as their primary platform. More information about⟪ the⟫ company can
-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat
-  to ensure an increase in value or economic efficiency for⟪ the⟫ company.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  luna⏎(Linnaeus,⟦ ⟧  →  ⟪Act⟫ias  (0.84, h10)
-  they are born again ... " -- John⟦ ⟧  →  ⟪Thursday⟫,  (0.88, h10)
-  for nuclear pore complex biogenesis in S⟦.⟧  →  ⟪•⟫ E  (0.83, h10)
-  runway will be the longest in Colombia at⟦ ⟧  →  ⟪Col⟫omb  (0.90, h10)
- ⏎Add New Page⏎⏎Ad blocker interference⟦ detected⟧  →  ⟪Arm⟫chair  (0.94, h10)
-  evil-like.⏎⏎⏎It is morning.⏎I⟦ open⟧  →  ⟪Chapter⟫   (0.93, h10)

#### L9 kv5 c95 (head h10) — work 0.023, rate 0.440 | cos(k, init)=0.13, cos(q, init)=0.13, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`: -the ·  the · ierrez · the · .The · The · 수 · -The  *(init: ==========\n · })\r\n\r\n · )]\r\n · """\r\n\r\n · */\n\n)*
- `key S_z`: ierrez · 수 · tbody · iciones · nze ·                         · ufe · 595  *(init: ==========\n · /***************************************************************************\n · =======\n · ===========\n · ="">\n)*
- `key R`: ses ·  same · ocratic ·  entirety ·  following · ir ·  rest ·  aforementioned  *(init: –– ·  following · —is · —you ·  ;)\n\n)*
- `key R_z`: ocratic · rgan ·  outlines · jud · -END ·  absence · asa · ses  *(init: –– · —you · —is ·  ;)\n\n ·  MOST)*
- `query S`:  supposedly ·  abound ·  arguably ·  freaking ·  understandably ·  hopefully ·  admittedly ·  ostensibly  *(init:  freaking ·  folks ·  incredibly ·  existed ·  specifically)*
- `query S_z`:  deselect ·  marketed ·  discredit ·  supposedly ·  sidelined ·  tweaking ·  leveled ·  touted  *(init:  examples ·  example ·  existed ·  someone ·  folks)*
- `query R`:  theirs · oin ·  ours · arp · .isdigit · aller ·  yours ·  champions  *(init:  wasn ·  weren · pd · ada · sd)*
- `query R_z`: .isdigit · oin · arp ·  champions ·  theirs · aller ·  slap · gle  *(init: _sd · pd · sd ·  Southampton ·  wasn)*

**Top keys:**

-  Moon and Venus transits does not necessarily assure you⟪ the⟫ correct prediction
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
- , it is unlikely you would die from it.⟪ The⟫ general consensus
-  desserts," Tristano says. "Overall,⟪ the⟫ willingness of
- . "You don't understand do you? And⟪ the⟫ world isn
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-       devoted to it, and we know⟦,⟧  →   devoted to it, and we⟪ know⟫,  (0.11, h11)
-  up to 114 mm (4⟦.⟧  →  ⟪Act⟫ias  (0.96, h10)
- Rating :⏎ISBN : 978044022⟦166⟧  →  ⟪Read⟫ The  (0.91, h10)
-  5 6 18 Next⏎⟦"⟧  →  ⟪Hell⟫'s  (0.80, h10)
-  consequences. CHAPTER 20 EMOTION ⟦529⟧  →  ⟪Gain⟫ up  (0.93, h10)
-  mechanics online, and it remedies one of⟦ the⟧  →  , and it remedies one of⟪ the⟫ major  (0.49, h11)

#### L9 kv5 c126 (head h10) — work 0.023, rate 0.423 | cos(k, init)=0.41, cos(q, init)=0.47, cos(k, q)=-0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  an ·  a · 你 ·  I ·  What · \xa0 · In ·  \n \n  *(init:  unfortunately ·  recently ·  probably ·  mostly ·  hopefully)*
- `key S_z`: \xa0 ·  * ·  an ·  a · * ·  ** ·         \n · }*  *(init:  the · asionally ·  Helpful · lightly ·  find)*
- `key R`: self · ë · sect · rant · ’re ·  mate · 're · soever  *(init: adan ·  kidding · adir · asons ·  disin)*
- `key R_z`:  deze · 月 · -motion · -S · self · -W · Hook ·  mate  *(init:  Frost ·  frost ·  disin · adir · assic)*
- `query S`:  largely ·  blatantly ·  blatant ·  supposedly ·  rampant ·  sheer ·  vastly ·  abound  *(init:  vastly ·  constantly ·  greatly ·  blatantly ·  radically)*
- `query S_z`:  insign ·  stif ·  predomin ·  lighten ·  blatant ·  seams ·  sheer ·  eer  *(init:  clich ·  frivol ·  intermitt ·  clutter ·  throat)*
- `query R`: infeld ·  house ·  " ·  composite ·  home · sto ·  overseas · so  *(init: áo ·  acad · ả · conte ·  themselves)*
- `query R_z`: [" ·  nulla ·  composite ·  [" · zm ·  UP ·  grain ·  ness  *(init:  acad ·  sich · áo · AUT ·  downs)*

**Top keys:**

- , and incidences of, crime. Indeed,⟪ a⟫ long-established
-  a lot of coffee - a caffeine withdrawal headache.⏎⟪You⟫ think this
-  it doesn’t have to be this way! With⟪ a⟫ little knowledge
-  valuation⏎⏎Read time: 3 minutes⏎⏎⏎As⟪ a⟫ business owner
-  Pfeiffer, Ph.D., M.D.⏎⟪Our⟫ grateful acknowledgement
-  consider the background: All the references make clear that⟪ a⟫ woman had
- -oriented” speech and thereby, enhance communication skills.⏎⏎⟪An⟫ audience comes
-  Ridiculous Thing I’ve Heard⏎⏎⟪You⟫ hear someone

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and B are two taps which can fill⟦ a⟧  →  ⟪A⟫pt  (0.89, h10)
-  Available For Download⏎Last checked : ⟦21⟧  →  ⟪Read⟫ The  (0.91, h10)
-  emotional instability, depression, and delusions⟦ of⟧  →  ⟪Thursday⟫,  (0.83, h10)
-  maintain the peace, safety, and order⟦ of⟧  →  ⟪Why⟫ “  (0.86, h10)
-  runway will be the longest in Colombia at⟦ ⟧  →  ⟪Col⟫omb  (0.90, h10)
-  options brokers make money⏎⏎Instant payments⏎⏎⟦High⟧  →  ⟪Gain⟫ up  (0.82, h10)

#### L9 kv5 c107 (head h10) — work 0.021, rate 0.547 | cos(k, init)=0.50, cos(q, init)=0.46, cos(k, q)=+0.34

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · """\n\n\n · _estimators · 用户名 · １０ · SendMessage · Certificates · _THREADS  *(init: """\n\n\n · """\r\n\r\n · ()))\n\n · 수 · _HEADERS)*
- `key S_z`: .SK · 用户名 · tplib · .Keys · .Engine · scribed · _THREADS · _intersection  *(init: 수 · .stdin · _multip · .Fixed ·  YY)*
- `key R`: (tm ·  when ·  Jord · ens · enti ·  pr · eprom ·  Ford  *(init: rier · reshold · .isActive · antas ·  XB)*
- `key R_z`:  Ford · (tm ·  when ·  Jord · =o · eprom · ens ·  Capcom  *(init: reshold ·  XB · rier · .isActive ·  that)*
- `query S`:  freaking ·  sparkle ·  people ·  twisting ·  meat ·  existed ·  talking ·  automobile  *(init: .Inf · .COL · １０ · ANTE · ()))\n\n)*
- `query S_z`:  expiration · _people ·  luggage · (signature ·  pornstar ·  separators ·  airplanes ·  representatives  *(init: .COL · .rectangle · .Inf · -Requested · .Engine)*
- `query R`:  inf ·  feedback · \xa0\xa0\xa0 · azon ·  inside · oton · ai ·  kra  *(init: ;( · division · ]</ · ai ·  Kemp)*
- `query R_z`:  '.. ·  inf ·  FEMA ·  feedback · ii · _fw ·  tersebut · \xa0\xa0\xa0  *(init:  Kemp · ;( · division ·  ACPI · ai)*

**Top keys:**

- AP library.⏎⏎  1. Write a for⟪ loop⟫
-  check for this kind of material. The higher the⟪ check⟫ is,
-  or cash flow and past results. Different earnings-based⟪ approaches⟫ are used
-  this.⏎⏎The other option is if you have a⟪ VPN⟫ set up
- , it goes into a land of mush. This⟪ mush⟫ clogged
-  Dalit and a scoundrel. Well her⟪ opinion⟫, but
-  trade war with the world involves multiple battles. Each⟪ battle⟫ uses a
-  our application data-mine Youtube to create a Veterans⟪ channel⟫ that pulls

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  says Harry Potter, but I wouldn't⟦ agree⟧  →  ie West. Everyone usually just⟪ says⟫ Harry  (0.55, h10)
-  its methods. “Hitler’s dictatorship⟦,”⟧  →   with remarkable acuteness,⟪ he⟫ described  (0.32, h10)
-  build 30 in Atlanta and only two⟦ in⟧  →   stores in St. Louis and⟪ Atlanta⟫.  (0.35, h10)
-  the ratio is to be 1 :⟦ ⟧  →   water is 2 : ⟪1⟫.  (0.56, h11)
-  a recent (and a second not-so⟦-re⟧  →   before, including in a recent⟪ (⟫and  (0.75, h10)
-  for Mozilla Thunderbird and you can follow⟦ same⟧  →   limited, here is the sample⟪ workflow⟫ for  (0.53, h11)

### L9 kv6

#### L9 kv6 c10 (head h12) — work 0.137, rate 0.493 | cos(k, init)=0.30, cos(q, init)=0.43, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`: .).\n\n · ").\n\n · """. · ”。 · ）。 · ']). · !.\n\n · "]).  *(init:  Lee ·  😀 · ël · Lee ·  😉\n\n)*
- `key S_z`: licant · NOWLED · rides · monds · """. · wand · Scoped · iled  *(init:  😀 · .: · ‑ · :** ·  😉)*
- `key R`: helm · ce ·  again · isi ·  off · aches ·  out · arm  *(init: claimer · sim ·  compliance · #$ ·  nond)*
- `key R_z`: ce · ically · helm ·  BER · isi · aches ·  out · -Free  *(init: sim ·  compliance · .dispatch ·  nond ·  compl)*
- `query S`:  abound ·  arguably ·  largely ·  supposedly ·  ostensibly ·  basically ·  vastly ·  hopefully  *(init:  largely ·  hopefully ·  squarely ·  abound ·  supposedly)*
- `query S_z`:  whereby · -esque ·  thereby ·  ostensibly ·  aforementioned ·  envis ·  disclosing ·  handheld  *(init:  squarely ·  pleasantly ·  presumably ·  largely ·  ostensibly)*
- `query R`: : · :\n\n · :\n · :< ·  only ·  “[ ·  “ ·  indeed  *(init: […] · *[ ·  [… · \n\n ·  [...])*
- `query R_z`: : · :< · :\n · :\n\n ·  indeed ·  only · :</ ·  “[  *(init: *[ · .[ · […] ·  [… · \\\\)*

**Top keys:**

- -related heat impacts from natural trends. Results showed that⟪,⟫ on average
-  through the hidden passage towards the train platform, and⟪ I⟫ ride a
-  healthier, and are ridiculously easy to make. But⟪,⟫ I am
-  as a fallout of the data breach. Also,⟪ earlier⟫, Google
-  meals. The size and number, as well as⟪,⟫ symptoms of
-  where the US is negotiating for a military base.⟪ Meanwhile⟫, the
-  frame, and dropped in each of the bolts.⟪ I⟫ put a
-       an evil tone. He continued to say that⟪,⟫ " I

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Calculators or this website. Without limitation⟦,⟧  →  ⟪Learn⟫ About  (0.92, h12)
- ;13(3):520. doi⟦:⟧  →  ⟪⏎⏎⟫Volume  (0.93, h12)
- . The theory of general relativity predicts⟦ that⟧  →  ⟪Saturday⟫,  (0.90, h12)
-  zone is the somatosensory cortex⟦;⟧  →  ⟪Gain⟫ up  (0.85, h12)
-  morning but the side affects can be horrible⟦ where⟧  →  ⟪S⟫oya  (0.88, h12)
-  well after the new consoles arrive. Ah⟦,⟧  →  ⟪The⟫ Biggest  (0.91, h12)

#### L9 kv6 c95 (head h13) — work 0.096, rate 0.517 | cos(k, init)=0.32, cos(q, init)=0.62, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`: STIT · １０ · _HEADERS · _variance · _estimators · FORMAT · _TRANSACTION · HOOK  *(init:  whopping ·  moreover ·  differed ·  hoped ·  obtains)*
- `key S_z`: UME · _DIRS · _HEADERS · _variance · .Engine · _HISTORY · _JOIN · .GetKey  *(init:  Similarly ·  moreover ·  differed ·  Describe ·  whopping)*
- `key R`: chine · -bin · \\\\. · ui · .logout ·  Figure ·  Fig · andin  *(init: though ·  though · -first ·  Western ·  sto)*
- `key R_z`: ui · .logout ·  =", ·  Delta · -bin ·  ===> · \\\\. · .conv  *(init: though ·  Western ·  though · ORMAT · -first)*
- `query S`:  vastly ·  extremely ·  glorious ·  freaking ·  largely ·  eclectic ·  greatly ·  intensely  *(init:  freaking ·  abound ·  largely ·  primarily ·  vastly)*
- `query S_z`:  aest ·  gleich ·  sincer ·  extremely ·  Extremely ·  incest ·  nga ·  airst  *(init:  notoriously ·  freaking ·  tantal · .bootstrapcdn ·  quelque)*
- `query R`:  over ·  personal ·  actually ·  home ·  Over · Over ·  ..."\n ·  Vis  *(init:  directly ·  only ·  someone ·  international ·  dec)*
- `query R_z`:  bullshit ·  over ·  actually ·  needs · Over ·  Vis ·  Levine ·  personal  *(init:  directly ·  only ·  international ·  someone ·  dec)*

**Top keys:**

-  16 packets of salt, each weighing 900⟪ grams⟫ is Rs
- 't recognize what He's doing in the here and⟪ now⟫." Essentially
-  check is, the thicker it is in genuine structure⟪,⟫ and the
-  transit can bring you blessings of the items is best⟪ for⟫ you
- krit, the first two syllables, shama⟪,⟫ refer to
- 000) or slipping (1 in 6,⟪500⟫). Now
- , and some develop underground stems called stolons⟪.⟫ All l
-  animals. –  Shelagh Jan 15 '⟪13⟫ at 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ,000) or slipping (1 in⟦ ⟧  →   (1 in 3,⟪000⟫)  (0.28, h13)
-  community.⏎⏎The American Heritage Dictionary of the⟦ English⟧  →  ⟪Why⟫ “  (0.98, h13)
-  speech at work (unless it's Section⟦ ⟧  →  ⟪Skip⟫ to  (0.88, h13)
- 's foreign policy, if there is one⟦ at⟧  →  ⟪﻿⟫Us  (0.85, h13)
- , “it expects what never was and⟦ never⟧  →  it expects what never was and⟪ never⟫ will  (0.75, h13)
-  the ratio is to be 1 :⟦ ⟧  →   water is 2 : ⟪1⟫.  (0.64, h12)

#### L9 kv6 c49 (head h13) — work 0.024, rate 0.563 | cos(k, init)=0.39, cos(q, init)=0.22, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  trajectories ·  Placement ·  Instruction ·  Implementation ·  Allocation ·  informed ·  placement ·  coordination  *(init:  freaking ·  basically ·  kinda ·  thankfully ·  understandably)*
- `key S_z`: amespace ·  Placement · ancement · _instr ·  Managed · _processed ·  Acad · Sequential  *(init:  thankfully ·  specifically ·  theor ·  freaking ·  kinda)*
- `key R`: bl · pected · engo · )¦ · iline · \\: ·  her · chr  *(init: \xa0 · \xa0\n · \xa0\xa0 · &nbsp · ‑)*
- `key R_z`: chr · bl ·  Yao ·  glance · :param · Logout · pected ·  Ass  *(init: \xa0 ·  snapchat · &nbsp ·  restart ·  Torah)*
- `query S`:  anymore ·  understandably ·  supposedly ·  oddly ·  hopefully ·  anywhere ·  rampant ·  abound  *(init:  officially ·  freaking ·  objectively ·  understandably ·  later)*
- `query S_z`:  anymore ·  anywhere ·  exist ·  existed ·  simplistic ·  specifically ·  experimenting ·  fragile  *(init:  obsessed ·  objectively ·  officially ·  later · curities)*
- `query R`:  in ·  invent ·  because · FEATURE ·  due ·  depending ·  although ·  recognizing  *(init: icut · phinx · terra ·  ― · ază)*
- `query R_z`:  in · FEATURE ·  although ·  depending ·  regardless ·  because ·  due · il  *(init: icut · locking · /card ·  kappa · /widget)*

**Top keys:**

-  know how I did that. haha So I would⟪ say⟫ for as
- its to pick:⏎⏎  1. For the⟪ love⟫ of pe
-  achieve our goals. It is to be kept in⟪ mind⟫ that the
-  snow or a tempest, maybe. In case⟪ you⟫ are 
-  epitimy of HELL!!!!! ⏎      And⟪ so⟫ it is
-  to participate in talks planned for September.This is the⟪ start⟫ of the
-  inhibit your authentic self is going to be disrupted under⟪ the⟫ Uranus
-  are we gathering data just to gather data? Is⟪ there⟫ a sustainable

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- -1269⏎⏎DFS Scalability:⟦ nam⟧  →  ⟪Uploaded⟫ image  (0.99, h13)
-  6 18 Next⏎"y⟦ep⟧  →  ⟪Hell⟫'s  (0.96, h13)
- HER FUNCTIONS A study binaryoptions brokers org⟦ Peters⟧  →  ⟪Gain⟫ up  (0.85, h13)
-  this question⏎⏎9 Answers 9⏎⏎⟦up⟧  →  ⟪Take⟫ the  (0.92, h13)
-  materials to sort it out. In the⟦ event⟧  →   sort it out. In the⟪ event⟫ that  (0.42, h13)
-  cult ⏎      devoted to it, and⟦ we⟧  →  iler than LET. For we⟪ know⟫ that  (0.23, h13)

#### L9 kv6 c70 (head h13) — work 0.019, rate 0.484 | cos(k, init)=-0.11, cos(q, init)=0.23, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`:  squarely ·  arguably ·  hopefully ·  largely ·  recently ·  unfortunately ·  duly ·  gladly  *(init: )\n\n\n\n\n\n\n\n · ).\n\n\n\n · \n     \n · \n      \n · \ufeff\n\n)*
- `key S_z`:  telah ·  ainsi ·  sido · 하여 ·  langu ·  olarak ·  bagi ·  squarely  *(init: .toLowerCase · 、、 ·  vår · ountries ·  CURLOPT)*
- `key R`: ...\n\n\n ·  &# ·  `` ·  ``` · `` · WXYZ · }` · ```  *(init:  youre · argar ·  Herr · Gem · "On)*
- `key R_z`: WXYZ ·  `` ·  honour · ...\n\n\n · &eacute ·  ``` ·  &# · HEMA  *(init:  Herr · Gem · "On · argar · Conclusion)*
- `query S`: ')\r\n\r\n · """\r\n\r\n · }")\n\n · ))\r\n\r\n · )]\n\n · }"\n\n · ])\r\n\r\n · """\n\n  *(init: """\n · """\r\n\r\n · ()))\n\n · """\n\n · ')\r\n\r\n)*
- `query S_z`: }"\n\n · };\n\n · }")\n\n · ']\r\n\r\n · >';\n\n · !).\n\n · }')\n\n · """\n  *(init: """\n · '''\n · stdio · namespace · '''\r\n)*
- `query R`:  sist · pid · lesi · olid · enum ·  Ladies · oice · pace  *(init: andas · jo · atten · iard · .gc)*
- `query R_z`: pid ·  MX · lesi · _agent · 918 ·  sist · Agents · lijah  *(init: andas ·  sdf · jo · iard · or)*

**Top keys:**

-  the big party!⏎⏎We started the day off by⟪ going⟫ to Church
- ists⏎⏎This guide addresses tourist crime, beginning by⟪ describing⟫ the problem
-  Studios, LLC is pleased to announce the launch of⟪ their⟫ Ind
-  an evil tone. He continued to say that,⟪ "⟫ I feel
-  for Guillermo’s Furniture Store to thrive due to⟪ the⟫ abundant supply
- iedel (AP)⏎⏎New research is quantifying⟪ the⟫ rate at
- ดือนปีเกิด are⟪ a⟫ sudden surprise
-  feature that I really wanted in a standing desk is⟪ some⟫ cubbie

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ED TO ⏎      IT. YES!⟦ ADD⟧  →  , but he WAS ADDICT⟪ED⟫ TO  (0.31, h13)
-  Reserve Co-op Program will receive $2⟦,⟧  →   schoolers paid $2,⟪000⟫ to  (0.56, h13)
-  people, by the people, and for⟦ the⟧  →   of the people, by the⟪ people⟫,  (0.77, h12)
-  in MLB in UZR and UZR⟦/⟧  →  ⟪What⟫'s  (0.86, h13)
-  Answers 9⏎⏎up vote 2⟦ down⟧  →  9 Answers 9⏎⏎up⟪ vote⟫   (0.83, h12)
-  in cocktail recipes⏎⏎Raw eggs are all⟦ the⟧  →  ⟪Written⟫ by  (0.95, h13)

### L9 kv7

#### L9 kv7 c70 (head h14) — work 0.026, rate 0.466 | cos(k, init)=0.78, cos(q, init)=0.82, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`: ór · Indian ·  Brewers · ín · Torrent · _HEADERS · Binary · Race  *(init:  rivers ·  Iceland ·  Infant ·  Rivers ·  vampire)*
- `key S_z`: UME · _Free ·  Stations · ergy · .datas · Indian · ário · _FIRE  *(init:  Iceland · Spanish ·  Vikings · celand ·  Icelandic)*
- `key R`: /body · igit · zt · /Card · hood · stands · -related ·  Millions  *(init: /St · -related ·  famously · /L · stands)*
- `key R_z`:  Griff · igit · /body · .surface · issues · zt · Card · /Card  *(init: /St · /L · -related ·  towers · ®)*
- `query S`:  underground ·  contiguous ·  shack ·  huge ·  freaking ·  hype ·  illegally ·  desperately  *(init:  cleanly ·  huge ·  cooking ·  underground ·  enormous)*
- `query S_z`:  contiguous ·  embar ·  hjem ·  underground ·  hotels · -Benz ·  Heaven ·  Farm  *(init:  erupt ·  underground ·  erotic ·  crimson ·  Calif)*
- `query R`: /body · adt · alink · elan · otta · otti · asp · ETO  *(init: Queen · ana ·  queen · anne · aire)*
- `query R_z`:  ET · .connections · Having ·  louis · Fran ·  BV · ADV · adt  *(init: Queen · AB ·  queen · Het ·  tile)*

**Top keys:**

- : Insecta⏎Order: Lepid⟪opt⟫era⏎
-  Kenneth J. Peak⏎⏎The Problem of Crimes Against⟪ Tour⟫ists⏎⏎
- , the leading science authority for managing the nation’s⟪ marine⟫ fisheries.”
- ostasis⏎⏎Each cell must keep millions of⟪ protein⟫ molecules properly
-  he's actually one of the lowest-rated defensive right⟪ field⟫ers in
-  define and explain each disorder.)⏎⏎The term "sch⟪izophren⟫ia"
-  Guillermo has been producing high quality products, mainly⟪ chairs⟫ and tables
- —March 2007⏎⏎⏎Escherichia⟪ coli⟫ Cluster Evaluation

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- unts each man that laces up those⟦ sk⟧  →   turns into a real ugly-looking⟪ hockey⟫ player  (0.51, h14)
- : Insecta⏎Order: L⟦ep⟧  →  secta⏎Order: L⟪ep⟫id  (0.73, h14)
-  to boost fertility.⏎⏎    Soya Iso⟦fl⟧  →  Soya Isofl⟪av⟫ones  (0.47, h14)
-  include⏎⏎Factors Contributing to Crimes Against⟦ Tour⟧  →   Tourists⏎⏎This guide addresses⟪ tourist⟫ crime  (0.47, h14)
-  researchers from the London School of Hygiene⟦ &⟧  →   from the London School of Hy⟪giene⟫ &  (0.83, h14)
-  personal and financial data with British Airways (⟦BA⟧  →   personal and financial data with British⟪ Airways⟫ (  (0.47, h14)

#### L9 kv7 c49 (head h15) — work 0.025, rate 0.543 | cos(k, init)=0.62, cos(q, init)=0.06, cos(k, q)=+0.44

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · _estimators · .generated · ']))\n\n · __)\n\n\n · Certificates · """\n\n\n · ))):\n  *(init:  freaking ·  lately ·  thankfully ·  somehow ·  sadly)*
- `key S_z`: .generated · USE · .drawRect · losures · ierrez · .UTC · .Integer ·  ^=  *(init:  flawed ·  caveat ·  wondering ·  oversees ·  through)*
- `key R`:  when · =o · auce ·  rather ·  Capcom ·  instead · (tm ·  Jeff  *(init:  when ·  that · when ·  at ·  prick)*
- `key R_z`:  when ·  Capcom · =o ·  Jeff · -pro ·  flag ·  Sk · auce  *(init:  when ·  that · when · When ·  prick)*
- `query S`:  freaking ·  startling ·  vastly ·  abound ·  cleanly ·  wildly ·  arguably ·  pioneered  *(init:  freaking ·  literally ·  someone ·  people ·  scientist)*
- `query S_z`:  Newport ·  iTunes ·  parked ·  pioneered ·  teasing ·  spanking ·  Shepard ·  NPCs  *(init:  someone ·  Seriously ·  believed ·  prevents ·  preventing)*
- `query R`:  actually ·  inf ·  co ·  on ·  eventually · eprom · adr ·  impress  *(init: od ·  Jub · ofs · odom ·  beat)*
- `query R_z`:  co ·  actually ·  inf · 真 · adr · dess ·  on · eprom  *(init: od ·  Jub · _im · sd · ANDOM)*

**Top keys:**

- Imap library too but if you have a control⟪ over⟫ your server
- 2, then the quantity of water to be further⟪ added⟫ is:⏎⏎⏎⏎⏎⏎
-  narrow-mindedness and overprotectiveness. Around the⟪ edges⟫
- us transit. Therefore a Jupiter transit can bring you⟪ blessings⟫ of the
-  Guillermo’s distributors. One of Guillermo’s⟪ competitors⟫ currently only
- . ⏎9. Are there any popular books you⟪ refuse⟫ to read
-  to connect on LinkedIn because I don't know them⟪,⟫ but many
-  it's hard to find. Youtube is a search⟪ engine⟫, and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  would you recommend everyone read?⏎I can⟦'t⟧  →   you recommend everyone read?⏎I⟪ can⟫'t  (0.23, h14)
-  less secure of all options -- I could⟦ be⟧  →   haven't used this service,⟪ so⟫ I  (0.22, h14)
-  totalitarian system in the period of modern technical⟦ development⟧  →   who could think and act independently⟪.⟫ The  (0.60, h15)
-  cerevisiae. eLIFE.⟦ ⟧  →  ⟪•⟫ E  (0.87, h14)
-  to view people's endorsements before I go⟦ back⟧  →   that I now tend to scroll⟪ down⟫ to  (0.56, h15)
-  the ratio is to be 1 :⟦ ⟧  →   water is 2 : ⟪1⟫.  (0.21, h14)

#### L9 kv7 c80 (head h15) — work 0.017, rate 0.444 | cos(k, init)=0.12, cos(q, init)=0.12, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`:  duly ·  \u200b\u200b ·  THIS ·  plaster ·  Phill ·  aujourd ·  Chall ·  electr  *(init:  page ·  Ed ·  publish · page ·  street)*
- `key S_z`: ,\\ · ‚ ·  Phill · _¦ ·  electr ·  aujourd ·  \u200b\u200b ·  plag  *(init: )(( · page · 段 · _xlim ·  Blur)*
- `key R`: \n \n · <br ·  &# · &quot · `\n ·  cis ·  \n · /ns  *(init: urf · illon · rapped · ibal · raction)*
- `key R_z`: <br · \n \n ·  bgcolor ·  cis · Determin ·  torso ·  ★ ·  barr  *(init:  Nap · _conf · rapped · Jud · eid)*
- `query S`: """\r\n\r\n · })\n\n\n ·  })\n\n\n · ')\r\n\r\n · ])\r\n\r\n · ))\r\n\r\n · .")\n\n · "\r\n\r\n\r\n  *(init: teacher · duk · room · Professor ·  upstairs)*
- `query S_z`: .")\n\n · ()\r\n\r\n · …\n\n\n · "\r\n\r\n\r\n ·  })\n\n\n · '\n\n\n\n · ()\n\n\n · """\r\n\r\n  *(init: room · incip · duk · uale · ?<)*
- `query R`: mite · gas · ou · работ · inode · -background · mites · inha  *(init: rá · 参 ·  Brent · URAL ·  locality)*
- `query R_z`: mite · ou · gas · работ · -background · inode · .GetText · mites  *(init: rá ·  Brent · 参 · =sub · URAL)*

**Top keys:**

- .⏎⏎EID Johnson JR. Escherichia⟪ coli⟫ Cluster Evaluation
-  institution with a 2 week history of chills⟪ and⟫ non-product
-  ¦ Salivary Gland⏎Salivary⟪ Stones⟫⏎⏎Sal
-  research is quantifying the rate at which intense summer⟪ heat⟫ brought on
-  to advise you when best to take si and what⟪ dosage⟫?⏎⏎I
-  Whites and Cocktails⏎⏎Information on the use of⟪ egg⟫ whites in
- ostasis⏎⏎Each cell must keep millions of⟪ protein⟫ molecules properly
- , SUNY⏎Site Menu ▼⏎⏎Cr⟪imes⟫ Against Tour

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ¦improve this question⏎⏎9 Answers⟦ ⟧  →  ⟪Take⟫ the  (0.23, h14)
-  of seven military bases – three naval,⟦ and⟧  →   use of seven military bases –⟪ three⟫ naval  (0.29, h14)
-  2013) - News -⏎Switch⟦ Lights⟧  →  3) - News -⏎Switch⟪ Lights⟫⏎⏎  (0.67, h14)
- , that maybe he just didn't EN⟦JO⟧  →   maybe he just didn't EN⟪JO⟫Y  (0.92, h14)
- The introduction of what is for all intents⟦ and⟧  →   introduction of what is for all⟪ intents⟫ and  (0.64, h14)
-  a place for both concepts, but a⟦ place⟧  →  I think there is a place⟪ for⟫ both  (0.20, h15)

#### L9 kv7 c95 (head h14) — work 0.017, rate 0.477 | cos(k, init)=-0.20, cos(q, init)=0.13, cos(k, q)=-0.03

**Lens reads (trained; init in parentheses):**

- `key S`: erti · ierrez · _he · ersed · ени ·  "= · _equ · /e  *(init: ==========\n · ！” · STIT · ############################################################ · ertas)*
- `key S_z`: ied · abled · ose · use · aken · _points · aus · iled  *(init: ertas · ************************************************************************ · änder · ==========\n · ETCH)*
- `key R`: ce · cid ·  other ·  richer · BER · ething ·  rede · zer  *(init:  and · ism ·  albeit · \r\n\r\n ·  board)*
- `key R_z`: ce · BER · cid · _other · _HW · ec · =admin · _MT  *(init:  and · ism ·  albeit · iteit · ist)*
- `query S`:  freaking ·  understandably ·  abound ·  supposedly ·  arguably ·  largely ·  somehow ·  admittedly  *(init:  freaking ·  understandably ·  abound ·  somehow ·  mostly)*
- `query S_z`:  admittedly ·  decidedly ·  disrespectful ·  sinister ·  these ·  specifically ·  undeniable · -existent  *(init:  of ·  \u200b\u200b ·  thwart · 's · ’s)*
- `query R`: epad · il · <![ · /ip · temp · ment · 邮箱 ·  ha  *(init: obar · DG ·  mov ·  live · promotion)*
- `query R_z`: epad · /ip · il ·  SAFE ·  IDF · xies · SAME · temp  *(init: DG · }))\n ·  mov ·  Lee ·  DOMAIN)*

**Top keys:**

-  will upload all mails to new server automatically(as its⟪ the⟫ default behavior
-  men; thanks to modern methods of communication, it⟪ is⟫ possible to
- , but I wouldn't bet on it if it⟪ was⟫ a production
-  You have to sat- isfy everyone if you⟪'re⟫ going to
-  there value to creating and maintaining it? What is⟪ the⟫ organization’s
-  is in genuine structure, and the better for you⟪ to⟫ save as
-  because I don't know them, but many others⟪ are⟫ far more
-  life is not expressing your potential or in case you⟪ are⟫ ignoring the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  might just have been the case. And⟦ may⟧  →  uring him slowly - which might⟪ just⟫ have  (0.11, h14)
-  to it, and we know, yes⟦ we⟧  →  ORSHIPS it. We⟪ know⟫ he  (0.28, h14)
-  goto my pc. (I actually haven⟦'t⟧  →   pc. (I actually haven⟪'t⟫ used  (0.28, h15)
-  Roofing materials are extravagant not neglecting⟦ to⟧  →  ing materials are extravagant not neglect⟪ing⟫ to  (0.31, h14)
- -to-day living.⏎⏎Now that those details⟦ are⟧  →  -day living.⏎⏎Now that those⟪ details⟫ are  (0.18, h14)
- 's been retweeting as some sort⟦ of⟧  →   retweeting as some sort⟪ of⟫ online  (0.42, h14)

### L14 kv0

#### L14 kv0 c23 (head h0) — work 0.044, rate 0.448 | cos(k, init)=0.77, cos(q, init)=0.76, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  captivating ·  portraying ·  utilizes ·  dissatisfaction ·  showcases ·  innovations ·  disruptions ·  narratives  *(init:  narratives ·  civilizations ·  disruptions ·  innovations ·  Dynamics)*
- `key S_z`:  dissatisfaction · ruptions · -transitional ·  investigates · overrides ·  invalidated ·  eliminates ·  validations  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: ized · ities · heets · hift · ize · ession · s · lav  *(init: heets · hift · ize · lav · heet)*
- `key R_z`: ized · heets · ession · ities · izing · ize · volent · s  *(init: heets · hift · ession · ize · istics)*
- `query S`:  freaking ·  somehow ·  purely ·  whatsoever ·  totally ·  abound ·  aka ·  basically  *(init:  freaking ·  earthly ·  purely ·  somehow ·  mundane)*
- `query S_z`: rylic ·  uom ·  vera ·  parte ·  datasource ·  PIO · .targets · VICE  *(init:  vera ·  lawful ·  polyline ·  pouvoir · syscall)*
- `query R`: ouce ·  Aware ·  Daniels ·  nightly · érique ·  aged · #ifdef ·  optionally  *(init:  Constitution ·  surroundings ·  constitution ·  dynamics · ajaran)*
- `query R_z`: ouce ·  Daniels ·  nightly ·  aged · abel ·  Aware ·  optionally · #ifdef  *(init:  Constitution ·  surroundings ·  constitution ·  dynamics ·  workings)*

**Top keys:**

-  Some of the best know cocktails that use eggs are⟪ flips⟫, s
-  that the methods the consume CPU the most are add⟪Stored⟫Block()
- ant No. 59603, please head towards⟪ Depart⟫ure Ward
-  CSP⏎⏎Jim Fisher (CSP Daily News /⟪ Convenience⟫ Stores)⏎⏎
-  of ⏎      time. The mentioning of the command⟪ sends⟫ shivers
-  example, rather than provide power lines and large-scale⟪ alternating⟫ current power
-  Our thoughts are principally an obsessive concern with past,⟪ conceptual⟫ization about
- . If yes, I guess the quality of his⟪ moderated⟫ views only

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  changes is determined. gyno nipples⟦ fat⟧  →  Gyno nipples fat⟪ inverted⟫⏎⏎  (0.88, h0)
-  If we implement the above proposal, both⟦ add⟧  →   consume CPU the most are add⟪Stored⟫Block  (0.43, h0)
-  make a better cocktail.⏎⏎Cocktails⟦ like⟧  →   know cocktails that use eggs are⟪ flips⟫,  (0.72, h0)
- amatha and shiney:⏎⏎The Tibetan⟦ term⟧  →   Tibetan term for samatha is⟪ shine⟫y  (0.47, h0)
- :⏎⏎⏎And from here Huxley discusses⟦ how⟧  →   here Huxley discusses how⟪ intentional⟫ and  (0.73, h0)
- Understanding your destiny is vital to forecasting what⟦ is⟧  →   we predict what exactly is inherently⟪ unpredictable⟫?⏎⏎  (0.43, h0)

#### L14 kv0 c76 (head h1) — work 0.024, rate 0.426 | cos(k, init)=0.46, cos(q, init)=0.51, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`:  Bos ·  Exhib · Ross ·  Albany ·  Mack ·  Omaha ·  --------------------------------------------------------------------------\n ·  Dexter  *(init:  bogus · Remarks · 875 ·  Mighty · Como)*
- `key S_z`:  Bos ·  Dans · YELLOW ·  Exhib · Ross ·  Polo ·  Albany ·  Osaka  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: /L · -L · /G · /K · -G · /Z · oman ·  [=  *(init: bury · /non · neath · cly ·  vs)*
- `key R_z`: -L · -G · /L · /G · /K · /Z · -Al · oman  *(init: bury · ität ·  Edward · Signed · ogene)*
- `query S`:  Ironically ·  squarely ·  freaking ·  arguably ·  downright ·  wholly ·  speculative ·  eclectic  *(init: ()))\n\n · '];\n\n · )")\n\n · "];\n\n · ")\r\n\r\n)*
- `query S_z`:  Newtown ·  Raymond ·  Quart ·  Singleton ·  Marl ·  Emanuel ·  Patrick ·  Walton  *(init:  Protected · dition · Signed ·  Applying ·  Signed)*
- `query R`:  Hutch · ady ·  Arb ·  BASIS ·  Colum · ades · adies ·  Lawrence  *(init:  the ·  these ·  each ·  those ·  some)*
- `query R_z`:  Hutch ·  Arb ·  Lawrence ·  BASIS ·  Eli ·  Ros · ady ·  Colum  *(init:  each ·  some ·  the ·  those ·  sum)*

**Top keys:**

- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al
-  HIGHER FUNCTIONS A study binaryoptions brokers org⟪ Peters⟫ and P
-  propaganda and why we fall for it⏎⏎Reading through⟪ Ald⟫ous H
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
-  it's about who plays hard and applies themselves,"⟪ Jed⟫norow
-  Hall on wheels...⏎⏎It's almost as if Taylor⟪ Hall⟫ is to
- , is the reason. A charismatic young woman with⟪ Williams⟫ syndrome,
- orsement For LinkedIn's Endorsements⏎⏎David⟪ Berk⟫owitz is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  is to browse people's profiles. Consider⟦ Todd⟧  →   as much by Business Editor Todd⟪ Wass⟫erman  (0.77, h1)
-  labor rates as well as costs. This⟦ lead⟧  →   Mexico was the ideal location for⟪ Guill⟫ermo  (0.24, h1)
-  put on an outstanding performance. The same⟦ weekend⟧  →   the past two weeks alone,⟪ Tr⟫u  (0.22, h1)
-  don't search Youtube for veteran info,"⟦ said⟧  →   but for video sharing," said⟪ Carey⟫ Mart  (0.63, h0)
- 't pick just one. Anything by Kas⟦ie⟧  →   point of view, Kasie⟪ West⟫ because  (0.77, h1)
-  and Gabrielle have a connection.⏎⏎The⟦ difficulty⟧  →   made with them.⏎⏎Casting⟪ Marion⟫-R  (0.18, h1)

#### L14 kv0 c9 (head h0) — work 0.023, rate 0.439 | cos(k, init)=0.68, cos(q, init)=0.76, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`: )\n\n\n\n\n\n · """\n\n\n · """\r\n\r\n · ']}\n · ."""\n · """\n · ()))\n\n · "}\n  *(init:  advancements ·  improvements ·  assessments ·  ------------------------------------------------------------ · )\n\n\n\n\n\n)*
- `key S_z`: verages · ersions · formatted · .dependencies · ories · PLICIT · inas · Favorites  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`:  ;)\n\n · –– ·  Whether · ity · .basicConfig · ely · ités ·  (...  *(init: heets · izes · hift · mente · igned)*
- `key R_z`: –– ·  Whether · .basicConfig ·  ;)\n\n · Minimal · ******** · ités ·  {}.  *(init: heets · izes · cale · igned · iveness)*
- `query S`:  freaking ·  abound ·  vastly ·  squarely ·  rampant ·  looming ·  supposedly ·  basically  *(init:  abound ·  freaking ·  vastly ·  looming ·  rampant)*
- `query S_z`:  quelle ·  markup ·  uncomment ·  uncover ·  vested ·  Burke ·  divider ·  Drupal  *(init:  wardrobe ·  Malone ·  luggage ·  biome ·  filesize)*
- `query R`:  ...\n ·  ..."\n · ,...\n ·  Ã · \\xa ·  DETAILS ·  ...\n\n · ......\n\n  *(init: uit ·  sparing ·  Shortly ·  suck ·  filings)*
- `query R_z`:  DETAILS ·  ...\n ·  Ã ·  ..."\n · ......\n\n ·  details · abilit · Ã  *(init: uit ·  suck ·  sparing ·  Shortly ·  filings)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
-  to dissemination of highly similar but nonidentical clones⟪.⏎⏎⟫Gupt
-  how he would be able to save his furniture business⟪.⏎⏎⟫Guill
-  evolving into informed, innovative, and insightful decision-making⟪.⏎⏎⟫For those
-  has changed dramati- cally over the past⟪ ⟫50 years
-  and it helps that they've known each other for⟪ ⟫11 years
-  Master of Man, hence the similar title.smoke⟪⏎⏎⟫Predator

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the pretext of humanitarian operations. In October⟦ ⟧  →  . Between April and May ⟪200⟫6  (0.43, h0)
-  the ratio is to be 1 :⟦ ⟧  →   is to be 1 :⟪ ⟫2  (0.11, h0)
- ash let loose a belch (at⟦ ⟧  →   loose a belch (at⟪ ⟫3  (0.48, h0)
- 3,000) or slipping (1⟦ in⟧  →   from accidental drowning (1 in⟪ ⟫1  (0.20, h0)
-  Melissa ♥ Dog Lover ♥ Martin⏎   ⟦ ⟧  →   • Tatiana⏎    ⟪201⟫9  (0.52, h0)
-  Esq. on April 29,⟦ ⟧  →  , Esq. on April⟪ ⟫29  (0.20, h0)

#### L14 kv0 c55 (head h0) — work 0.022, rate 0.465 | cos(k, init)=0.30, cos(q, init)=0.41, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  possesses ·  involve ·  involves ·  engages ·  employed ·  intervene ·  involved ·  observed  *(init:  implies ·  advocated ·  imply ·  Hence ·  utilise)*
- `key S_z`: Replacing · .eng ·  replaced ·  replaces ·  recalls ·  recalled · =require ·  ASSERT  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`:  either ·  both · ably · either · (ed · /display · /remove ·  them  *(init: eworld · iate · ems · get · getter)*
- `key R_z`:  either · (ed · ably · either · /display · /remove · /release · /upload  *(init: eworld · ems · get ·  disciple · /model)*
- `query S`:  invariably ·  allegedly ·  thereby ·  itself ·  rightfully ·  ideology ·  understandably ·  thereafter  *(init: Sequence ·  Philosophy · organisms · (itr ·  Ary)*
- `query S_z`:  ELEMENT · ACHINE · ,model · IGENCE · erview ·  MouseEvent ·  Ecuador ·  Elis  *(init: rists ·  Algorithms ·  Philosophy · alist ·  ary)*
- `query R`:  categor ·  actually ·  situated ·  located ·  stationed ·  summar ·  not ·  sniff  *(init:  incarn ·  guys ·  Worship · dea ·  philosoph)*
- `query R_z`:  actually ·  not ·  situated ·  obey ·  summar ·  categor ·  раз ·  located  *(init:  incarn ·  guys ·  philosoph ·  cultiv ·  theor)*

**Top keys:**

-  when he finished. Often you sense that the judges⟪ commit⟫ to their
-  startFile() and closeFile() still needs to⟪ acquire⟫ the global
- 520.⏎⏎To the Editor: Gupta et al.⟪ raise⟫ important issues
-  particular plant they are on. These caterpillars⟪ tend⟫ to be
-  the information provided here will no doubt benefit those readers⟪ dealing⟫ with the
- nding success with the family segment are those that⟪ appeal⟫ to parents
-  Whisky Sour are not the only culinary creation to⟪ suffer⟫ this fate
-  are easily confused, but lilies and orchids⟪ belong⟫ to different

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  greater emphasis on defense, the Dodgers appear⟦ to⟧  →   emphasis on defense, the Dodgers⟪ appear⟫ to  (0.70, h0)
- . startFile() and closeFile()⟦ still⟧  →  Block() does not need to⟪ hold⟫ the  (0.15, h0)
-  victims. But, it doesn’t have⟦ to⟧  →   not the only culinary creation to⟪ suffer⟫ this  (0.64, h0)
-  creation itself assigns secondary status to woman and⟦ she⟧  →  The Biblical story of creation itself⟪ assigns⟫ secondary  (0.51, h0)
-  K. K. Shah in our neighborhood⟦ who⟧  →   settled down with satisfaction.⏎⏎This⟪ reminded⟫ me  (0.19, h0)
-  There are substitute materials for the things that⟦ you⟧  →   from the manner in which it⟪ used⟫ to  (0.31, h0)

### L14 kv1

#### L14 kv1 c49 (head h3) — work 0.030, rate 0.537 | cos(k, init)=0.48, cos(q, init)=0.31, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  ## · """\n\n · :', · """\r\n\r\n · '))\n\n\n · :'+ · '''\n\n · ')\n\n\n  *(init: _ · _\n\n · ． · .') ·  ])*
- `key S_z`: #include · @\\ ·  ## · *** · =plt · #import · ('# · #\\  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: /from · /of · -) · THING · ât · /OR · äd · št  *(init:  ... · ️ ·  ..."\n\n · /OR ·  ...\n\n)*
- `key R_z`: ât · -) · rgan · THING · ?= · //' · said · äd  *(init:  ... ·  \n\n ·  ..."\n\n · ■ · █)*
- `query S`:  freaking ·  kinda ·  basically ·  abound ·  weird ·  mainly ·  supposedly ·  downright  *(init:  considerable ·  enormous ·  thereof ·  counseling ·  (~)*
- `query S_z`:  mij ·  WHAT ·  tão ·  mucho · .what ·  wich ·  emoc ·  Weiner  *(init:  tanto ·  Neither · Neither ·  seventeen ·  meu)*
- `query R`:  … · â · \xad · Ã · ‐ ·  â · Â · ¦  *(init:  ______ · \x80\x99 ·  © · ₂ ·  [_)*
- `query R_z`:  … · â · Ã · \xad · ¦ ·  ... · Â · ‐  *(init:  ______ · ₂ ·  © · \x80\x99 ·  \\`)*

**Top keys:**

-  hunters are far more likely to endorse others. There⟪â⟫€™s
-  and go over and talk and what not, in⟪ the⟫ middle of
-  its base. When all the other things are on⟪ the⟫ unthinkable side
-  is meant for vintage-era hockey. What-the-⟪#@⟫!%
- ., localized vs. multistate clusters). Even⟪ <⟫100%
- , burglary) in some highly popular tourism venues have⟪ a⟫ “similar
- . Therefore a Jupiter transit can bring you blessings of⟪ the⟫ items is
-  was ringing right inside my head. Being greeted in⟪ the⟫ morning by

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  people are trying to game the system.⟦ That⟧  →   likely to endorse others. There⟪â⟫€™  (0.95, h3)
-  (Less Vocal)⏎  10.⟦ Shin⟧  →  )⏎  5. Shin⟪•⟫Se  (0.98, h3)
-  is to be sold up being for weeks⟦.⏎⏎⟧  →   before beginning any other program,⟪ the⟫ last  (0.26, h2)
-  modest arrangements for the materials that you need⟦.⏎⏎⟧  →   up Your Roofs?⏎⏎At⟪ the⟫ point  (0.36, h2)
- itya-samutpada ·⟦ Karma⟧  →  ⏎Nirvāna⟪ ·⟫ Three  (0.58, h3)
-  for parents. Sixty-seven percent of⟦ consum⟧  →   visit. You have to sat⟪-⟫ is  (0.33, h3)

#### L14 kv1 c34 (head h3) — work 0.029, rate 0.472 | cos(k, init)=0.55, cos(q, init)=0.32, cos(k, q)=+0.46

**Lens reads (trained; init in parentheses):**

- `key S`:  :) ·  ..\n\n ·  USA ·  [...]\n\n ·  „ ·  [...] ·  :-) ·  https  *(init:  ## · """\n\n · µ · !\\ ·  µ)*
- `key S_z`:  MacOS ·  '/'\n ·  \\\\ ·  [...]\n\n · します ·  '{} · ます ·  ```\n  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: ️ · :</ · »\n\n · » ·  » · 、「 ·  »\n\n · '</  *(init: ️ · < · \x80\x99 · ' · '-)*
- `key R_z`: :</ · »\n\n · 、「 · ']( · QU · "]( · -generic · OK  *(init: < · '- · :* · /* · _-)*
- `query S`:  understandably ·  angst ·  freaking ·  speculated ·  somehow ·  unfortunately ·  admittedly ·  speculate  *(init:  hugely ·  largely ·  frankly ·  folks ·  HUGE)*
- `query S_z`:  "\\" ·  documentation ·  summarizes · 问题 ·  characterization ·  docs ·  estudio ·  summarize  *(init:  tão ·  \xad ·  um ·  і · ¦)*
- `query R`:  » · » ·  — ·  ## · † ·  "" · ■ ·  ―  *(init:  ___ · ##### ·  ................................ · ¹ · [^)*
- `query R_z`:  — · » ·  » ·  ## · † ·  */ · ■ · #####  *(init: ##### · [^ ·  ___ · ¹ · ³)*

**Top keys:**

- im⏎Translated by: Aoitenshi⏎⏎⟪«⟫ Prev Chapter
- 20:21⏎⏎    And the story continues.⟪ ♥⟫Listening to
- atari⏎⏎Would love a comment every so often⟪ <<⟫⏎⏎Sh
-  worth of US goods, including. Forex statistics.⟪ US⟫-China trade
-  use this day as starting reference point for forecasting?⟪ http⟫://www
-  set up a VPN back to your network in the⟪ USA⟫. This
- 2⏎⏎I'm not sure what you mean by⟪ '⟫PHP Email
-  been sightings as far south as central Florida. See⟪ map⟫.⏎⏎Life

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a monorail heading to the headquarters⟦.⏎⏎⟧  →  : Aoitenshi⏎⏎⟪«⟫ Prev  (0.59, h3)
- ise versa. Here's what I know⟦.⟧  →      And the story continues.⟪ ♥⟫Listening  (0.65, h3)
- ing newbies to trample over.⏎⟦    ⟧  →  bies to trample over.⏎⟪    ⟫ Zack  (0.56, h3)
-  mutual respect.⏎⏎⏎  • United States⏎⏎⏎⟦   ⟧  →   respect.⏎⏎⏎  • United States⟪⏎⏎⏎⟫     (0.38, h3)
-  of God unless they are born again ...⟦ "⟧  →   always have with you ... "⟪ --⟫ Matthew  (0.59, h3)
-  and BackCasting are entirely different animals⟦.⟧  →  share¦improve this answer⟪⏎⟫Back  (0.34, h3)

#### L14 kv1 c37 (head h3) — work 0.026, rate 0.480 | cos(k, init)=0.47, cos(q, init)=0.47, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`:  colorful ·  offenses ·  traveling ·  flavorful ·  automobiles · -colored · Parms ·  colourful  *(init:  smartphones ·  cybersecurity ·  smartphone ·  Singapore · ®)*
- `key S_z`: Parms · _joint ·  offenses · _ENCODE · -colored · .friends · vect · -defense  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: ...\n\n\n · estate · .\n\n\n · ...\n\n · -- ·  namely · — · ,...\n\n  *(init:  \u200b\u200b · ️ · в ·  based · ¿)*
- `key R_z`: — · estate · .\n\n · —with ·  namely · ,.\n\n · .\n\n\n ·  Correspond  *(init:  \u200b\u200b · –– · в · ¿ · ―)*
- `query S`:  abound ·  decidedly ·  squarely ·  understandably ·  downright ·  invariably ·  chiefly ·  wholly  *(init:  temperament ·  mainland ·  officially ·  makeover ·  technicians)*
- `query S_z`:  temperament ·  assemblies ·  tissues ·  mañana ·  merchandise ·  afterward ·  apologized ·  automobiles  *(init: _intro ·  temperament ·  Interior ·  commission ·  Continent)*
- `query R`: .\n\n\n · ...\n\n\n · ).\n\n\n · !\n\n\n · .\n\n\n\n · -- · .\n\n\n\n\n\n · .\n\n\n\n\n  *(init: ,…\n\n · …. · ….\n\n · … ·  …\n\n)*
- `query R_z`: .\n\n\n · ).\n\n\n · !\n\n\n · .\n\n\n\n · ...\n\n\n · .\n\n\n\n\n · -- · .\n\n\n\n\n\n  *(init: ,…\n\n · ….\n\n · …. · … · …..)*

**Top keys:**

-  First Sortie⏎⏎We are finally doing something evil⟪-like⟫.⏎⏎⏎It
-  starts to sing. But its way more than that⟪ too⟫.⏎⏎Take
-  will no doubt benefit those readers dealing with the problem⟪ abroad⟫.⏎⏎Related
-  boundaries to be achieved through direct negotiations with its Arab⟪ neighbors⟫.⏎⏎   
-  possible to bring the raw egg back to the cocktail⟪ world⟫.⏎⏎The
-  features and cultural needs that set them apart from each⟪ other⟫ and from
-  grandfather’s only child’s sons is related to me⟪?⏎⏎⏎⏎⏎⏎⟫A and
- 9, last accessed July 7, 202⟪0⟫,⏎⏎Next

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  treating the symptoms, leaving the gaping wound⟦ untouched⟧  →   joys of a Christmas to come⟪?⏎⏎⏎⟫Of  (0.79, h3)
-  will both the taps take to fill the⟦ tank⟧  →  ’s sons is related to me⟪?⏎⏎⏎⏎⏎⏎⟫A  (0.58, h3)
- . This mush clogged the drill bit⟦ quickly⟧  →   through the holes in the frame⟪.⏎⏎⏎⟫I  (0.40, h3)
- ons. All lilies are perenn⟦ials⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.51, h3)
-  league will transform them into quasi-governmental⟦ agencies⟧  →   his loss of "free speech⟪."⏎⏎⏎⟫Yeah  (0.68, h3)
-  class, eat lunch, and attend class⟦ again⟧  →   are finally doing something evil-like⟪.⏎⏎⏎⟫It  (0.67, h3)

#### L14 kv1 c101 (head h3) — work 0.026, rate 0.464 | cos(k, init)=0.06, cos(q, init)=0.11, cos(k, q)=-0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  the · у · __()\n ·                         · ()))\n\n · ]",\n · ")},\n · ])\r\n\r\n  *(init:  understandably ·  decidedly ·  looming ·  freaking ·  hopefully)*
- `key S_z`: ides · aling · uses · __()\n · ied ·                         · iciones · uese  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: ses ·  \\( ·  same ·  eventual ·  actual ·  afore · /from ·  aforementioned  *(init:  most ·  general ·  northern · &nbsp · moz)*
- `key R_z`: ses · :",\n ·  \\( ·  bottom · ("\n · :"\n ·  larger · .':  *(init:  most ·  northern · &nbsp ·  general ·  Elephant)*
- `query S`:  freaking ·  arguably ·  hopefully ·  downright ·  supposedly ·  badass ·  largely ·  understandably  *(init:  largely ·  mostly ·  mainly ·  recently ·  desperately)*
- `query S_z`:  deaths ·  Daytona ·  Winners ·  CLICK ·  listening ·  Rick ·  Kills ·  career  *(init:  Schmidt ·  you ·  Friday ·  Saturday ·  CEO)*
- `query R`: \xa0 · .”\n\n · \xa0\n · .\'"\n\n · .”\n · .’\n\n · \xa0\xa0\xa0\xa0 · avern  *(init:  --\n · –\n\n ·  —\n\n ·  🙂\n\n ·  —)*
- `query R_z`: .)\n\n · .\'"\n\n · .)\n · .”\n\n · avern · .’\n\n · ;' · .”\n  *(init:  --\n · –\n\n ·  —\n\n ·  — ·  --\n\n)*

**Top keys:**

-  is missing. You suspect stolen identity. You call⟪ the⟫ police.⏎⏎
-  in Atlanta and only two in St. Louis.⟪ The⟫ different counties
-  Moon and Venus transits does not necessarily assure you⟪ the⟫ correct prediction
- , it is unlikely you would die from it.⟪ The⟫ general consensus
-  back out a few times for each hole.⏎⏎After⟪ the⟫ six holes
-  train system powered by roof top solar). However,⟪ the⟫ majority of
-  different value; the highest of these values usually reflects⟪ the⟫ fair market
-  within and outside of the organization?⏎  • Is⟪ the⟫ process for

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 15 '13 at 12:14⟦⏎⏎⟧  →  Careful! You may become⟪ the⟫ victim  (0.57, h2)
-  is greater than that of their assets alone⟦.⏎⏎⟧  →  .⏎⏎Even if you’re giving⟪ the⟫ company  (0.12, h2)
- File() still needs to acquire the global⟦ FS⟧  →   two files that were generated by⟪ the⟫ profiler  (0.07, h2)
-  a black hole of more than 4⟦ ⟧  →   to escape were first considered in⟪ the⟫   (0.30, h2)
-  can easily develop 30 stores somewhere else⟦.⏎⏎⟧  →   people a day are moving to⟪ the⟫ state  (0.31, h2)
- , as the scientists wrote in the study⟦.⏎⏎⟧  →  , was an effort to determine⟪ the⟫ impact  (0.12, h2)

### L14 kv2

#### L14 kv2 c67 (head h5) — work 0.033, rate 0.489 | cos(k, init)=0.78, cos(q, init)=0.64, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`: Advanced ·  Advanced · Premium ·  minimum · Perfect · Final · Extreme · High  *(init:  deep ·  Good ·  Great · Good ·  Best)*
- `key S_z`: .Simple · Secondary · .extra · DEFAULT · _HIGH ·  DEFAULT · _MIDDLE · .fast  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: most · ness · mente · -hearted · (er · Enough · ened · ities  *(init: ness · mente · -hearted · most · (er)*
- `key R_z`: most · ness · -hearted · Enough · mente · ened · ening · (er  *(init: ness · (er · -hearted · Enough · most)*
- `query S`:  freaking ·  purely ·  basically ·  supposedly ·  HUGE ·  very ·  huge ·  downright  *(init:  HUGE ·  basically ·  tremendous ·  enormous ·  mostly)*
- `query S_z`:  unlimited ·  presumed ·  assuming ·  assumes ·  sebagai ·  Unlimited ·  independents · .equals  *(init: VERY ·  Typical · WARNING ·  existence ·  ZERO)*
- `query R`:  Fine ·  Small · ordinary ·  Modern ·  Big ·  Rich ·  Standard ·  Fresh  *(init:  Small ·  Large ·  Big ·  Fine · fine)*
- `query R_z`:  Small ·  Rich ·  Fine ·  Standard ·  Big ·  Popular ·  Petty ·  Modern  *(init:  Small ·  Large ·  Big ·  Fine · fine)*

**Top keys:**

-  Haze.⏎⏎How's Haze doing?⏎"⟪Easy⟫ choice really
-  Energy Needs Example Energy Needs⏎You are very active⟪ Higher⟫ You are
-  of low-paying part-time jobs. While Saskatchewan’s⟪ right⟫-wing government
- edit: I failed you, I’m sorry)⏎⟪Short⟫ note:
-  him. But they are mourning his loss of "⟪free⟫ speech."⏎⏎⏎
-  it is unlikely you would die from it. The⟪ general⟫ consensus should
- ! Go! Here We Go! Rock Lee (⟪Less⟫ Vocal)⏎
-  They'll harp on players that are usually the⟪ good⟫ ones and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Shin•Seishun Sonomono⟦ (⟧  →   Wakatte Kurenai (⟪Less⟫ Vocal  (0.33, h5)
-  machine you want to remote into.⏎⏎An⟦ even⟧  →   were on the network.⏎⏎A⟪ less⟫ secure  (0.73, h5)
- ⏎You are very active Higher You are⟦ inactive⟧  →   Needs⏎You are very active⟪ Higher⟫ You  (0.57, h5)
-  celebrate Winter⏎⏎Soup time.⏎In the⟦ cold⟧  →  ⏎⏎Soup time.⏎In the⟪ cold⟫ months  (0.74, h4)
-  Furcal is one of the better defensive⟦ short⟧  →   is one of the better defensive⟪ short⟫stops  (0.94, h4)
-  or concentrating. It can have can have⟦ long⟧  →  . It can have can have⟪ long⟫ term  (0.93, h4)

#### L14 kv2 c60 (head h5) — work 0.018, rate 0.523 | cos(k, init)=0.70, cos(q, init)=0.72, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  roughly ·  extremely ·  tremendous ·  plenty ·  ample ·  plainly ·  considerable ·  mainly  *(init:  extremely ·  tremendous ·  incredibly ·  biggest ·  maximum)*
- `key S_z`: .Simple · _HIGH · _simple · Partial · /latest · below ·  partial ·  partially  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`:  enough · ely · theless · mente · ily · fully · ;y · LY  *(init:  enough · mente · LY · ely · ily)*
- `key R_z`: theless ·  enough · ely · entimes · mente · ;y · emente · imately  *(init:  enough · ely · ily · LY · ELY)*
- `query S`:  abound ·  onslaught ·  blatantly ·  freaking ·  angst ·  staunch ·  dictates ·  clums  *(init:  ppl ·  Being ·  somewhere ·  something · Being)*
- `query S_z`:  timeStamp · _opacity ·  deductions ·  proofs · .BooleanField ·  Flesh ·  covers · .SetText  *(init: .SetText ·  Covers · .ensure · Screens ·  нет)*
- `query R`:  practically ·  almost ·  virtually ·  basically ·  very ·  literally ·  mostly ·  much  *(init:  very ·  relatively ·  much ·  more ·  entirely)*
- `query R_z`:  practically ·  almost ·  virtually ·  very ·  basically ·  literally ·  mostly ·  largely  *(init:  very ·  relatively ·  much ·  more ·  entirely)*

**Top keys:**

-  is too high and it is not worth it,⟪ simply⟫ to make
-  are sufficiently closely related that the probability of their deriving⟪ immediately⟫ from the
-  of a reciprocal endorsement, and that job hunters are⟪ far⟫ more likely
-  the United States, although the information provided here will⟪ no⟫ doubt benefit
-  data used to run back tests over. Those are⟪ entirely⟫ different animals
- atari⏎⏎Would love a comment every so often⟪ <<⟫⏎⏎Sh
-  to get out of Toronto to save his career.⟪ Almost⟫ any player
- 0, was reactivated in 2008,⟪ shortly⟫ after Colombia

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  are unable to assimilate the vitamin.⟦ Symptoms⟧  →   in the U.S. It⟪ primarily⟫ strikes  (0.24, h5)
- , you did get salmonella, it⟦ is⟧  →   salmonella from an egg are⟪ extremely⟫ remote  (0.30, h5)
-  for family dining occasions. A comfortable atmosphere⟦ is⟧  →   say that atmosphere and comfort are⟪ incredibly⟫ relevant  (0.49, h5)
-  free speech in a social club. And⟦ there⟧  →  ?⏎⏎Yes, though it has⟪ always⟫ been  (0.51, h5)
- Never go through cash for pointless supplies that⟦ you⟧  →   need.⏎⏎House Renovation⏎⏎⟪Never⟫ go  (0.37, h5)
-  group’s worst singers at the forefront,⟦ I⟧  →   enjoying every minute of this and⟪ definitely⟫ is  (0.37, h5)

#### L14 kv2 c74 (head h5) — work 0.016, rate 0.434 | cos(k, init)=0.45, cos(q, init)=0.46, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`: Hong · mah · Mah ·  Nordic · MAX · Mex · Golden · -max  *(init:  Primitive · Primitive ·  Prim ·  Minimal · 179)*
- `key S_z`: ymax · MAX · mah · Hong · mono · Mono · amax · _gold  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: ™ ·  Productions ·  aka · ® · enstein · ‘s · eight · ths  *(init: ever · emann · born ·  instantiate · ️)*
- `key R_z`:  Productions · eight · enstein · /Sh · eye · ™ · alone · th  *(init:  instantiate · born ·  contexts ·  Ancient ·  ancient)*
- `query S`:  sheer ·  openly ·  downright ·  tiny ·  wholly ·  oddly ·  flurry ·  big  *(init:  ep · Ein ·  Ost ·  org · tau)*
- `query S_z`:  inner ·  Inner ·  middle ·  outer ·  Outer ·  Middle · Inner ·  full  *(init: typeof ·  typeof ·  Ost ·  east · /org)*
- `query R`:  Aware · ‐ · ('../../ · ...\n\n\n · zent · igo ·  Howe ·  itself  *(init: minster · ules ·  minors · raw ·  nested)*
- `query R_z`:  Aware · -century ·  Wise ·  Howe ·  tersebut · ('../../ ·  itself · -plus  *(init: minster · ules ·  nested ·  minors · nested)*

**Top keys:**

- 26 (2004)⏎⏎by Ronald W. Gl⟪ensor⟫ & Kenneth
-  to do is just use the search engine of Pre⟪search⟫.⏎⏎But
-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  everything from the pitching staff to Frank and Jamie McC⟪ourt⟫'s divorce
-  Prescription for Haiti⏎⏎By Peter J. W⟪ampler⟫, PhD
- . What-the-#@!%# is prime⟪au⟫, col
-  the cofounder of a product called Yippie⟪Move⟫ that can
-  Moth⏎Male Luna Moth, Megan McC⟪arty⟫141.jpg

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  strike me down if I lie - but⟦ K⟧  →  Cut to a shot of K⟪ail⟫ash  (0.66, h5)
-  direct impact on all sectors, and from⟦ Pre⟧  →   use the search engine of Pre⟪search⟫.⏎⏎  (0.42, h5)
-  on ice.⏎  2. Can⟦ T⟧  →  a tourney. (Front⟪en⟫acs  (0.19, h5)
-  was and never will be.⏎⏎From here⟦ H⟧  →  ⏎⏎Reading through Aldous H⟪ux⟫ley  (0.26, h5)
-  it right in front of the users."⏎⏎⟦Mart⟧  →  , has partnered with Martell⟪ Brothers⟫ Studios  (0.17, h5)
-  specialty drinks, as well as desserts,"⟦ Tr⟧  →   hard and applies themselves," Jed⟪nor⟫ow  (0.30, h5)

#### L14 kv2 c37 (head h4) — work 0.014, rate 0.541 | cos(k, init)=0.32, cos(q, init)=0.63, cos(k, q)=+0.59

**Lens reads (trained; init in parentheses):**

- `key S`: ()))\n\n · """\r\n\r\n · """\n · """\n\n · ]\r\n\r\n · ."""\n · 수 · )]\n\n  *(init: """\n\n\n · '''\r\n · '))\n\n\n · """\r\n\r\n · "\n\n\n)*
- `key S_z`: USE · ENE · 수 · ories · NOWLED · licant · _sets · inas  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: ain ·  #@ ·  instead ·  rather · esson ·  Instead · ais · +":  *(init:  â ·  &# ·  Â ·  \\$ ·  ``)*
- `key R_z`:  ben · ain · +": · ais ·  #@ · esson · opus · uet  *(init:  â ·  &# ·  \\$ ·  Â ·  ``)*
- `query S`:  freaking ·  abound ·  angst ·  supposedly ·  stuff ·  arguably ·  looming ·  folks  *(init:  freaking ·  downright ·  looming ·  understandably ·  blatantly)*
- `query S_z`:  Ents ·  deps ·  cps ·  desks ·  vests ·  Abrams ·  enthus ·  protesters  *(init:  wrongful ·  injust ·  Inflate ·  notoriously ·  synonymous)*
- `query R`:  entirely · iev ·  incredibly ·  completely ·  anyway ·  practically ·  quite ·  certainly  *(init:  incredibly ·  precisely ·  visually ·  practically · FULL)*
- `query R_z`:  entirely · iev ·  completely · omm · ivo ·  incredibly ·  anyway ·  totally  *(init:  incredibly ·  precisely ·  practically ·  visually ·  virtually)*

**Top keys:**

-  make my own most of the time, because they⟪ taste⟫ better,
-  a restaurant for family dining occasions. A comfortable atmosphere⟪ is⟫ very important
-  the average Joe uploading videos to the site. The⟪ videos⟫ can be
-  work in a lot of people. So, it⟪ is⟫ probably best
-  an annoying bit of faux-gravitas that has⟪ the⟫ added irrit
-  overhead expenses such as salaries, utilities, taxes and⟪ insurance⟫. However
- Can't really pick a favorite childhood book... I⟪ would⟫ one of
-  partially successful claim by Madden's original creator, things⟪ could⟫ get very

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  table quickly. The little things can go⟦ a⟧  →  . The little things can go⟪ a⟫ long  (0.83, h4)
-  Jan 15 '13 at 12⟦:⟧  →  15 '13 at 12⟪:⟫42  (0.40, h4)
- ) or slipping (1 in 6⟦,⟧  →   slipping (1 in 6⟪,⟫500  (0.42, h4)
- H)⏎    2019-04⟦-⟧  →      2019-04⟪-⟫10  (0.35, h4)
-  punctuated, loud belches which would⟦ re⟧  →  , loud belches which would⟪ re⟫verb  (0.87, h4)
-  around Ethier's problems, and that⟦ could⟧  →  ier's problems, and that⟪ could⟫ mean  (0.62, h4)

### L14 kv3

#### L14 kv3 c27 (head h7) — work 0.038, rate 0.414 | cos(k, init)=0.75, cos(q, init)=0.78, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  psychedelic · GraphQL ·  cortical ·  jihadists ·  jihadist ·  Blockchain ·  Juventus ·  psychiatric  *(init:  blockbuster ·  psychedelic ·  billboard ·  blatantly ·  Busty)*
- `key S_z`: Lexer ·  torpedo ·  cryptography ·  cyclist ·  turbine ·  tokenizer · ERNEL · .Azure  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`:  ----------------------------------------------------------------------\n · -era · burg · estring ·  ---------------------------------------------------------------------------- · aco · berg · ston  *(init: entric ·  ----------------------------------------------------------------------\n ·  `` · .Err · estring)*
- `key R_z`:  ----------------------------------------------------------------------\n · rete ·  PROCUREMENT · burg · gist · mentions · -Free · berg  *(init: entric ·  tenemos · adol · .Unknown ·  {%)*
- `query S`:  aka ·  freaking ·  badass ·  petty ·  supreme ·  ascii ·  Ebola ·  demonic  *(init:  freaking ·  abound ·  questionable ·  pervasive ·  unfortunate)*
- `query S_z`: asonic ·  vf ·  ascii ·  vera ·  Burma ·  PSA ·  japanese ·  Floyd  *(init:  demonic ·  sabotage ·  secara ·  Paypal ·  civilian)*
- `query R`: (-- ·  Fisher · Rated ·  Ramos ·  ------------------------------------------------ ·  physic ·  ”\n\n ·  determin  *(init:  nutshell · &nbsp ·  {@ · ##### · Rated)*
- `query R_z`: (-- ·  Fisher ·  Ramos ·  physic ·  determin · ":{\n · theless · Rated  *(init:  nutshell · &nbsp ·  {@ · ##### · Rated)*

**Top keys:**

-  • Drill⏎⏎Total Cost: $140⏎⏎C⟪ubby⟫ inspiration⏎⏎
-  the equation.⏎⏎That said, there are a few⟪ MAP⟫ migration tools
- ance⏎⏎The percent Daily Intake values used in⟪ DIG⟫ are based
-  "Tru Society" and their clothing line "⟪Auf⟫stand".
-  the show with hazaar enthu introductions.⟪ Disco⟫ lights flashed
- . For example, Phalaenopsis, or⟪ moth⟫ orchids
- , I believe I know what people want."⏎⏎War⟪rior⟫ Works,
-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 4 is no exception to this rule.⏎⏎⟦K⟧  →  prachaunish, K⟪uld⟫ip  (0.72, h7)
- )⏎  7. Otona⟦ wa⟧  →  2. Otona wa⟪ Wak⟫atte  (0.61, h7)
-  the USA location's subnet & simply allow⟦ R⟧  →   port 3389 (R⟪DC⟫)  (0.94, h7)
- . The same weekend, he was contacted⟦ by⟧  →  oy made the front cover of⟪ Platinum⟫ Urban  (0.30, h7)
-  offering at temples adorned with erotic sculptures.⏎⟦R⟧  →   I have to buy and read⟪ Rita⟫ Ban  (0.67, h7)
- ⏎⏎  • I'm currently taking it⟦ on⟧  →   you take it on can be⟪ cd⟫   (0.75, h7)

#### L14 kv3 c93 (head h6) — work 0.023, rate 0.500 | cos(k, init)=0.21, cos(q, init)=-0.02, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`:  Psychological ·  psychological ·  ---------------------------------------------------------------------------- ·  atmospheric ·  polynomial ·  linguistic ·  architectural ·  orthogonal  *(init:  Colomb · Jackson · Apollo · Titan · Bootstrap)*
- `key S_z`: .validators · .dependencies · .ASCII · .userid · #================================================================ · ).__ ·  Mathematic ·  PROCUREMENT  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: ankind · ious · ANY · \n\n\n\n\n\n · /stat · relevant · AAF ·  Relevant  *(init: /sl · roll · inem · strument · ematic)*
- `key R_z`: ious · ANY · ISTIC · ankind · relevant · AAF · /stat · .writer  *(init: /sl · inem · roll · ematic · ature)*
- `query S`:  purely ·  enormously ·  understandably ·  unnatural ·  mostly ·  weird ·  hugely ·  unnecessarily  *(init:  puls ·  Mel ·  Dul ·  docking ·  myocard)*
- `query S_z`: /source ·  nerves · .extern · 操作 ·  biological · .sources ·  unnatural ·  paginator  *(init:  Mel ·  AES ·  kes ·  AIS ·  DHCP)*
- `query R`:  purely ·  ir · 物 ·  irre ·  kin ·  secular ·  pure · antly  *(init: ‑ · от · ervo · ORTH · park)*
- `query R_z`:  purely · antly ·  ir ·  secular ·  kin · Conclusion ·  imper · 物  *(init: от · Edited · ORTH · -END · leetcode)*

**Top keys:**

-  Tourists⏎⏎⏎Tourism is an interactive relationship among⟪ tourists⟫, local
-  from the same point source is high enough to warrant⟪ epidemi⟫ologic investigation
-  to experience. This list includes experiences, values,⟪ ethics⟫, beliefs
- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
-  how intentional and continual distraction and the minimization of⟪ rational⟫ discourse is
-  is vital to forecasting what is going to happen with⟪ astrology⟫ transits
- , the scientists ran simulated scenarios to tease out the⟪ anthrop⟫ogenic climate
-  presence–without an authoritative, trained presence to confront⟪ law⟫lessness–

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  same level of security across, given the⟦ situation⟧  →   to elude traditional defenses.⟪ Enterprises⟫ globally  (0.27, h7)
-  and should not be relied upon as medical⟦ or⟧  →   should not be relied upon as⟪ medical⟫ or  (0.82, h6)
-  be done for the poor on a political⟦/⟧  →   done for the poor on a⟪ political⟫/  (0.82, h6)
- ) immediate medical, financial, logistical,⟦ and⟧  →   1) immediate medical,⟪ financial⟫,  (0.25, h6)
- We turn to police because we want safety⟦ and⟧  →   turn to police because we want⟪ safety⟫ and  (0.63, h6)
- . This list includes experiences, values,⟦ ethics⟧  →   list includes experiences, values,⟪ ethics⟫,  (0.79, h6)

#### L14 kv3 c47 (head h7) — work 0.022, rate 0.468 | cos(k, init)=0.45, cos(q, init)=0.35, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`: .BigInteger ·  Cuban ·  Birmingham ·  Blackjack ·  Alibaba ·  Alban ·  Vega ·  Benghazi  *(init:  Cobb ·  Pi ·  Bootstrap · Titan · Ven)*
- `key S_z`: .BigInteger ·  Blackjack ·  Cuban · agal · ibaba · ABEL ·  Vega ·  Franklin  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: -La ·  ® · -Le · ian · ette · ansk · /oct · dash  *(init: ian · -type · thinkable · anel · raph)*
- `key R_z`: -La · -Le · gard ·  ® · ian · -May · _Pro · dash  *(init: -type · ian · raph ·   \n  \n · iod)*
- `query S`:  freaking ·  squarely ·  Ironically ·  supposedly ·  downright ·  whopping ·  petty ·  abound  *(init:  🙂 ·  mindful ·  functional ·  Coastal ·  herbal)*
- `query S_z`:  Royale · Each ·  Each ·  Skull ·  Queries ·  Volkswagen · Quotes ·  Singleton  *(init:  Scotia ·  Tao ·  Litecoin ·  Balanced ·  balance)*
- `query R`:  the ·  Fresh · abe ·  Ben ·  Aqu ·  Lic ·  Hyp ·  Image  *(init: shops ·  nutshell ·  ® · mage ·  soluble)*
- `query R_z`:  the ·  Ben ·  Barbara ·  Fresh ·  Bootstrap ·  Johnson ·  Lawrence ·  Consult  *(init: shops ·  nutshell ·  soluble · .mozilla · ferred)*

**Top keys:**

- ... the command that ⏎      was taken out of⟪ Pandora⟫'s Box
-  the free encyclopedia⏎  (Redirected from⟪ Luna⟫ moth)⏎
-  did) with bumping the share value.⏎⏎V⟪iv⟫endi isn
-  propaganda and why we fall for it⏎⏎Reading through⟪ Ald⟫ous H
-  The patient gradually progresses toward dementia and paralysis.⏎⏎P⟪ell⟫agra:
-  Kuldip launched into Jee Karda from⟪ Singh⟫ is Kin
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
-  to the editor about the "thought police." And⟪ Pope⟫hat's

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  editor about the "thought police." And⟦ Pope⟧  →   the "thought police." And⟪ Pope⟫hat  (0.95, h6)
-  what never was and never will be.⏎⏎⟦From⟧  →   be ignorant and free,” said⟪ Jefferson⟫,  (0.39, h6)
-  long shot.⏎⏎2. Otona⟦ wa⟧  →  2. Otona wa⟪ Wak⟫atte  (0.63, h7)
-  Michell and Pierre-Simon Laplace⟦.⟧  →   18th century by John⟪ Mich⟫ell  (0.50, h6)
-  a response, Alphabet, Google+ parent⟦ company⟧  →   As a response, Alphabet,⟪ Google⟫+  (0.32, h6)
-  them.⏎⏎Casting Marion-Rivard⟦ in⟧  →   said about her second feature,⟪ Gabri⟫elle  (0.31, h6)

#### L14 kv3 c56 (head h7) — work 0.019, rate 0.495 | cos(k, init)=0.22, cos(q, init)=0.60, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`: Cr ·  CP · Pro ·  Pro ·  P ·  Sp · Sp · Ak  *(init: Tesla ·  Jaime ·  Tesla ·  NRL ·  ALS)*
- `key S_z`:  PE ·  CP ·  KS · _STR · _SS ·  WR · Cr · _DS  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: ’s · 's · ish · -Z · away · vid · AB · beer  *(init: /OR · уж · inder · estar · pel)*
- `key R_z`: -Z · vid · GS · AB · away · /K · asons · /AP  *(init: ycopg ·  rects · pel · gist · cheduler)*
- `query S`:  freaking ·  badass ·  rampant ·  downright ·  squarely ·  Ironically ·  petty ·  looming  *(init:  freaking ·  rampant ·  mainstream ·  badass ·  superficial)*
- `query S_z`:  Weston ·  Mansion ·  Factory ·  Fulton ·  Emanuel ·  POW ·  Witch ·  Powder  *(init: ensored ·  primaries ·  clinics ·  hotline ·  vibration)*
- `query R`:  Chef · chef · Chef · gis · aine · CHE ·  Bowie · _prefix  *(init: nan · (Config ·  Ch · obo · indo)*
- `query R_z`:  Chef · Chef · chef · _prefix ·  Bowie ·  CLI · CHE · gis  *(init: nan ·  Ch · (Config · obo · indo)*

**Top keys:**

-  had originally been used by other compilers, aside from⟪ QB⟫. It
-  similar title.smoke⏎⏎Predator of Flame⏎⏎⟪Laura⟫ awoke
- .⏎⏎I change my clothes, and I head towards⟪ F⟫ureai
-  Oct / Nov 2009⏎⏎Pin It⏎⏎⟪FR⟫FI 
-  legs underneath.⏎⏎I chose a TV unit - the⟪ L⟫ACK.⏎⏎
-  specify which of the sixteen values has actually occurred,⟪ S⟫. Yam
-  US-China trade war Us china trade war start.⏎⏎⟪Us⟫ china trade
- ⏎⏎Last quarter I pointed out the biggest difference between⟪ EA⟫ and Activ

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , " I feel it has NO PLACE⟦ in⟧  →   hope that one day, the⟪ QB⟫.EX  (0.33, h6)
-  to have fallen behind the curve. Blake⟦ De⟧  →   fallen behind the curve. Blake⟪ De⟫W  (0.75, h6)
-  accepted that challenge and I will continue everyday⟦".⏎⏎⟧  →   look up to". ⏎⏎⟪Tr⟫u  (0.25, h6)
-  work. Surprising how a learned woman⟦ like⟧  →   Gandhi by the young poet,⟪ Ms⟫ Me  (0.37, h6)
-  srgmp.. OMG WTF WAS UP⟦ WITH⟧  →   anyone's names. Apart from⟪ BH⟫AN  (0.07, h6)
-  And last week, the Conservative government,⟦ which⟧  →  peacekeepers.” Now Prime Minister⟪ Harper⟫ describes  (0.80, h7)

### L14 kv4

#### L14 kv4 c118 (head h9) — work 0.018, rate 0.548 | cos(k, init)=0.69, cos(q, init)=0.74, cos(k, q)=+0.50

**Lens reads (trained; init in parentheses):**

- `key S`: Her ·  Her · She · she · \tmy · \ta · His · My  *(init: Some · Her · some ·  Some · \ta)*
- `key S_z`: Her ·  Her · \tmy · =my · \ta · ewe · His · .She  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: ighbor · pes · esthetic · \x0c · uman · xious · rror ·  Wich  *(init: thing · ffects · ofs · ones · ands)*
- `key R_z`: ighbor · esthetic ·  Wich · pes · upa · editary · uman · .va  *(init: quals · thing · ands ·  were · )?$)*
- `query S`:  purely ·  very ·  sheer ·  wholly ·  freaking ·  vastly ·  huge ·  solely  *(init:  freaking ·  weird ·  HUGE ·  MANY ·  hefty)*
- `query S_z`: “Our · their ·  aller · Their · \tthe · /the · (the · “The  *(init:  heav · “Our · (the · okay · few)*
- `query R`: ighbor · /all · ersion · ntity · bers · /her · iating · -three  *(init: /all · ones · ses ·  Aware · /her)*
- `query R_z`: ighbor · /all · iating · ersion · /her · -three · bers · /no  *(init: /all · ones · ses ·  Aware · /her)*

**Top keys:**

-  that disrupts blood flow to the brain. An⟪ an⟫oxic brain
-  is Kinng with an Irish jig.⏎⏎Instantly⟪ An⟫u Malik
-  end of the choruses).  Definitely their worst⟪ A⟫-side after
-  opinion, but such intemperate opinion took the⟪ she⟫en away
-  that can be powered by solar or wind. A⟪ one⟫-meter-square
-  desk and office furniture section, I found this adjustable⟪ A⟫-Frame
-  make money⏎⏎Instant payments⏎⏎High density environments Their⟪ person⟫- al
- .⏎Words appear on the screen.⏎⏎‘Combatant⟪ No⟫. 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- s blood flow to the brain. An⟦ an⟧  →   flow to the brain. An⟪ an⟫oxic  (0.87, h9)
-  the choruses).  Definitely their worst⟦ A⟧  →  uses).  Definitely their worst⟪ A⟫-side  (0.79, h9)
-  office furniture section, I found this adjustable⟦ A⟧  →   section, I found this adjustable⟪ A⟫-  (0.81, h9)
-  we know, that it isn't any⟦ al⟧  →  , that it isn't any⟪ al⟫mighty  (0.96, h9)
- ng with an Irish jig.⏎⏎Instantly⟦ An⟧  →   an Irish jig.⏎⏎Instantly⟪ An⟫u  (0.85, h9)
-  but such intemperate opinion took the⟦ she⟧  →   intemperate opinion took the⟪ she⟫en  (0.80, h9)

#### L14 kv4 c51 (head h8) — work 0.016, rate 0.436 | cos(k, init)=0.47, cos(q, init)=0.54, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`:  cognitive ·  Electro ·  electro ·  Colombian ·  raster ·  psychedelic ·  tik ·  ceramic  *(init:  Turbo ·  Coconut ·  psychedelic ·  titanium · Cro)*
- `key S_z`:  ruby ·  coloc ·  microsoft ·  cognitive ·  poly ·  tik ·  chromium ·  Poly  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`:  versus ·  vars · -related ·  vs · -type · ´s · ’s · -themed  *(init: ’s · ´s · 's · uhan · inary)*
- `key R_z`:  versus · -related ·  vars · -themed · Anywhere · -type · iosity ·  Discover  *(init: ´s · uhan · -det · inary ·  tert)*
- `query S`:  freaking ·  burgeoning ·  somehow ·  hopefully ·  kinda ·  badass ·  basically ·  ironically  *(init:  aka ·  freaking ·  mega ·  huge ·  HUGE)*
- `query S_z`:  facil ·  suing · (uid ·  auditing ·  discussing ·  paran ·  psychic ·  comedian  *(init:  PJ ·  qa ·  crack ·  quotid ·  laughing)*
- `query R`:  the ·  these · 算 ·  Techn · abe ·  a · ola · nell  *(init: aks ·  \\( · FTER · ###### · fully)*
- `query R_z`:  the ·  these · 算 ·  Techn ·  a · actly · ELY ·  Gravity  *(init: aks ·  arou · ###### · fully ·  Techn)*

**Top keys:**

- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
- Here's part of that discussion:⏎⏎Q: In⟪ CSP⟫ magazine earlier
-  poor you will always have with you ... " --⟪ Matthew⟫ 26
-  song that IS tied to the series and is about⟪ Rock⟫ Lee (
- ⏎⏎Last quarter I pointed out the biggest difference between⟪ EA⟫ and Activ
-  similar title.smoke⏎⏎Predator of Flame⏎⏎⟪Laura⟫ awoke
-  is Hall on wheels...⏎⏎It's almost as if⟪ Taylor⟫ Hall is
-  primates and rabbits have suggested the feasibility of an⟪ Binary⟫ trading brokers

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , Tru Def made his debut at⟦ SX⟧  →  u Def made his debut at⟪ SX⟫SW  (1.00, h9)
-  But it's clear from the conversation with⟦ Nic⟧  →  's clear from the conversation with⟪ Nic⟫odem  (0.95, h9)
-  low market share predicts higher levels of product⟦ innov⟧  →   share predicts higher levels of product⟪ innov⟫a  (0.92, h9)
- From a fan-girl point of view,⟦ Kas⟧  →   fan-girl point of view,⟪ Kas⟫ie  (1.00, h9)
-  even first base.⏎⏎That being said,⟦ James⟧  →   base.⏎⏎That being said,⟪ James⟫ L  (0.94, h9)
-  supported three coups d'etat in⟦ Latin⟧  →   coups d'etat in⟪ Latin⟫ America  (0.87, h9)

#### L14 kv4 c50 (head h9) — work 0.015, rate 0.539 | cos(k, init)=0.43, cos(q, init)=0.51, cos(k, q)=+0.68

**Lens reads (trained; init in parentheses):**

- `key S`: """\r\n\r\n · """\n\n\n · (data · '})\n\n · (time · """\n\n · "\n\n\n · (in  *(init:  Critical · Critical ·  critical ·  technical ·  chemical)*
- `key S_z`: }< · _runner · _RANGE · .Integer · _rules · *= · UME · import  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`:  same · ct ·  similar · places ·  anyway · ################################################################################\n · omm ·  elsewhere  *(init: imony · EXT ·  (...) · programming · >)*
- `key R_z`: ct · upo · .Future · Again ·  anyway ·  similar ·  Nvidia · .Other  *(init: EXT · docs · > · imony · Figure)*
- `query S`:  freaking ·  very ·  kinda ·  weird ·  staunch ·  basically ·  cleanly ·  tremendous  *(init:  freaking ·  weird ·  mainly ·  hefty ·  scary)*
- `query S_z`: (each ·  EACH · (one ·  Physical ·  physical · physical ·  exert ·  each  *(init:  dirty ·  brav ·  freaking · dirty · heavy)*
- `query R`: ......\n\n ·  accordingly ·  (... · org · ,... ·  eventual · ,...\n ·  pers  *(init:  dar ·  ones · itals · Generated · 1)*
- `query R_z`:  accordingly ·  eventual · ......\n\n ·  (... · org · ses · ying · yl  *(init:  dar · Generated · /all ·  ones · Markup)*

**Top keys:**

-  targeting that belly fat to the key. As a⟪ positive⟫ note on
-  the table quickly. The little things can go a⟪ long⟫ way for
- omid,”⏎    As they work in pretty much⟪ an⟫ identical manner
-  meet (alive or dead)?⏎From a fan-girl⟪ point⟫ of view
-  about life and it's sorrow. The choices are⟪ all⟫ yours.
- ." Trump's foreign policy, if there is one⟪ at⟫ all,
- aming bowl of soup and buttered toasted bread dinner⟪ several⟫ times a
- ilate the vitamin. Symptoms often begin with weakness,⟪ list⟫lessness,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  that phrase "Canadian soil" once and⟦ for⟧  →   "Canadian soil" once and⟪ for⟫ all  (0.57, h9)
-  invite me to connect on LinkedIn because I⟦ don⟧  →   to connect on LinkedIn because I⟪ don⟫'t  (0.78, h9)
-  quickly. The little things can go a⟦ long⟧  →   The little things can go a⟪ long⟫ way  (0.85, h9)
-  read the Lord of the Rings books,⟦ high⟧  →   Lord of the Rings books,⟪ high⟫ fantasy  (0.93, h9)
-  a ready made instant soup mix from time⟦ to⟧  →   made instant soup mix from time⟪ to⟫ time  (0.88, h9)
- 's foreign policy, if there is one⟦ at⟧  →   policy, if there is one⟪ at⟫ all  (0.66, h9)

#### L14 kv4 c14 (head h9) — work 0.013, rate 0.497 | cos(k, init)=0.45, cos(q, init)=0.43, cos(k, q)=+0.74

**Lens reads (trained; init in parentheses):**

- `key S`: _look ·  information · Information · (' ·  [' · .common · \terror · \taccount  *(init: .we · _System · .I · instrument · \'].")*
- `key S_z`: [href · _look · ','',' · .common · (' ·  lookahead · ={ · ('[  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`:  [ ·  [% ·  Your ·  [' ·  search ·  Latest · Your ·  yourself  *(init:  other · other ·  globals · .other ·  weitere)*
- `key R_z`:  [% ·  [ ·  [' ·  search ·  Latest ·  pursuit ·  Your ·  [{  *(init: .other ·  globals ·  hereby · Brief · .getBytes)*
- `query S`:  famous ·  worldly ·  mainly ·  information ·  earthly ·  \u200b\u200b ·  everything ·  unavoidable  *(init:  nervous ·  .... ·  Jenny · !!!! ·         \n        \n)*
- `query S_z`: .common · Claim · '=>' ·  Claim ·  compare · .hide ·  exclude · compare  *(init:  undef · ^. · theory · fight · drawer)*
- `query R`: Your ·  Your ·  [... ·  behalf ·  Latest ·  [' · riba ·  Recent  *(init:  our · i ·  my · our ·  globals)*
- `query R_z`: Your ·  Your ·  behalf ·  [' ·  Latest ·  Recent · riba · ilate  *(init:  our · i · views · _all ·  contribution)*

**Top keys:**

-  from Thomas Jefferson:⏎⏎“If a nation expects to be⟪ ignorant⟫ and free
-  2013) - News -⏎Switch Lights⏎⏎⟪The⟫ lights are
- Number of Pages : 979 Pages⏎Status :⟪ Available⟫ For Download
- edirected from Luna moth)⏎Jump to: navigation⟪,⟫ search⏎
- ? Would soy balance me out?⏎no reactions⏎⏎⟪comments⟫ (7
-  becuase of global FSNamesystem lock⏎⏎⏎⏎⟪   ⟫ • Type
-  a legal issue and/or a location⏎⏎Find a⟪ Lawyer⟫⏎⏎More
-  , without any data loss.⏎⏎share¦improve⟪ this⟫ question⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  soy balance me out?⏎no reactions⏎⏎⟦comments⟧  →   me out?⏎no reactions⏎⏎⟪comments⟫ (  (0.95, h8)
- /⏎⏎Other suggestions?⏎⏎share¦improve⟦ this⟧  →   suggestions?⏎⏎share¦improve⟪ this⟫ question  (1.00, h9)
- Thanks in advanced!!⏎⏎share¦improve⟦ this⟧  →   advanced!!⏎⏎share¦improve⟪ this⟫ question  (1.00, h9)
-  find more options.⏎⏎share¦improve⟦ this⟧  →   options.⏎⏎share¦improve⟪ this⟫ answer  (0.71, h9)
- 3) - News -⏎Switch Lights⏎⏎⟦The⟧  →   - News -⏎Switch Lights⏎⏎⟪The⟫ lights  (0.79, h8)
-  Jefferson:⏎⏎“If a nation expects to be⟦ ignorant⟧  →  “If a nation expects to be⟪ ignorant⟫ and  (0.97, h9)

### L14 kv5

#### L14 kv5 c47 (head h11) — work 0.044, rate 0.427 | cos(k, init)=0.72, cos(q, init)=0.47, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  suk ·  🙂\n\n ·  Adri ·  succ ·  evac ·  Succ ·  disg ·  Suk  *(init:  subdiv ·  moll ·  Adri ·  suk ·  ak)*
- `key S_z`:  disg ·  suk ·  refl · /gl ·  succ ·  Succ ·  resp · Asc  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: APE · PIC ·  Ir · CAS · actors · Bear · 」「 · Evt  *(init: akit · iver · suming · river · script)*
- `key R_z`: PIC · APE ·  Ir · Bear · ming · erta · CAS · これ  *(init: akit ·  $_ · abe ·  Blanc · 请)*
- `query S`:  freaking ·  looming ·  somehow ·  hopefully ·  supposedly ·  badass ·  basically ·  abound  *(init:  abound ·  totally ·  rampant ·  purely ·  wholly)*
- `query S_z`:  Nobody · Nobody ·  Palestinians ·  nobody · .singleton ·  Gujarat · pgsql ·  Whoever  *(init:  aider ·  lure · placer ·  punt ·  Phill)*
- `query R`:  …. · uit ·  both · .arc ·  slopes ·  —\n\n · ###### ·  indeed  *(init: oh ·  wow ·  spor ·  domest · structors)*
- `query R_z`:  …. · uit ·  both · .arc · Conclusion ·  slopes ·  indeed · ————  *(init:  wow · oh ·  spor · structors ·  pp)*

**Top keys:**

-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
-  earn cryptocurrencies, firewood.⏎⏎⏎2. What is⟪ Pre⟫search?⏎⏎
-  living in a solar-powered tiny house, using a⟪ compost⟫ing toilet
-  out for the same amount of time. I called⟪ Ha⟫ag and
- .⏎⏎      If we implement the above proposal, both⟪ add⟫StoredBlock
- o Brazil (Less Vocal)⏎  9.⟪ Stard⟫ust Light
-  year’s Master of Man, hence the similar title⟪.sm⟫oke⏎⏎
-  the head. Many brain injuries are the result of⟪ bru⟫ising,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  if you are pregnant or breast-feeding⟦,⟧  →   such as stomach problems, and⟪ par⟫acet  (0.26, h11)
-  oblige snowflakes inside your home⟦.⟧  →   they are the solid ones.⏎⏎⟪Rep⟫ainting  (0.24, h11)
-  such volume through blockchain technology.⏎⏎To see⟦,⟧  →  wood.⏎⏎⏎2. What is⟪ Pre⟫search  (0.28, h11)
-  pessimistic at the same time.⏎⏎A⟦:⟧  →  Q: You sound optimistic and⟪ pessim⟫istic  (0.49, h11)
-  for 11 years. There's no⟦ telling⟧  →   achieve great heights beyond imagination.⟪ Tr⟫u  (0.14, h11)
-  to be disrupted under the Uranus transit⟦.⟧  →   take something different to you.⟪ Prec⟫is  (0.26, h11)

#### L14 kv5 c52 (head h10) — work 0.036, rate 0.412 | cos(k, init)=-5771998208.00, cos(q, init)=0.00, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`: `.\n\n · ."\r\n · .")\n\n · .’”\n\n · .).\n\n · ."""\n\n · ."\n\n\n · !");\n\n  *(init: ! · " · # · $ · %)*
- `key S_z`: `.\n\n · .")\n\n · ?”\n\n · .’”\n\n · .).\n\n ·  »\n\n · .");\n\n · !");\n\n  *(init: ! · " · # · $ · %)*
- `key R`: Â · \u200b\n\n · â ·  (... · at · î · Only · Figure  *(init: /OR · aco · ic · dale · ucc)*
- `key R_z`: Again · Once · Only · This · ё · again · –– ·  med  *(init: ritic · /blue · dale · 108 · affles)*
- `query S`:  freaking ·  crunchy ·  abound ·  badass ·  arguably ·  crappy ·  activism ·  eclectic  *(init: ! · " · # · $ · %)*
- `query S_z`:  Mehr ·  Reload ·  Freder ·  deutsch ·  obtener · .Health ·  stør ·  configur  *(init:  aren ·  weren ·  contributor ·  wasn ·  attendees)*
- `query R`: --- ·  Signal ·  [... ·  modifier · !-- ·  nurs ·  [...] ·  ...\r\n  *(init: ! · " · # · $ · %)*
- `query R_z`: --- ·  modifier ·  selectable ·  Signal · !-- ·  insert ·  sig ·  [...  *(init: \xa0 ·  cr · att · \ufeff · \u200b)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
-  evolving into informed, innovative, and insightful decision-making⟪.⏎⏎⟫For those
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
-  how he would be able to save his furniture business⟪.⏎⏎⟫Guill
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  solution was discovered through communication with one of⟦ Guill⟧  →  Guillermo Furniture Store Essay⟪⏎⏎⟫Gu  (0.31, h10)
- th century by John Michell and Pierre⟦-S⟧  →   6, 2011⟪⏎⏎⟫Black  (0.48, h10)
-  it right in front of the users."⏎⏎⟦Mart⟧  →   Project to Make Better Youtube Layout⟪⏎⏎⏎⟫Austin  (0.53, h10)
-  underground stems called stolons. All⟦ l⟧  →   Between Orchids & Lilies⟪⏎⏎⟫by  (0.36, h10)
-  far more lax with their standards. What⟦â⟧  →   For LinkedIn's Endorsements⟪⏎⏎⟫David  (0.59, h10)
- ormeaux-Poulin) is⟦ Gabri⟧  →   first love is hard to resist⟪⏎⏎⟫Gab  (0.23, h10)

#### L14 kv5 c77 (head h11) — work 0.032, rate 0.469 | cos(k, init)=0.61, cos(q, init)=0.38, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  Cf ·  Suk ·  suk ·  gr · dbl ·  ak ·  sp ·  cf  *(init:  Gl ·  Gr · Sn ·  Ac ·  Su)*
- `key S_z`: succ ·  suk ·  suf ·  Cf · dbl ·  Suk · xce · stp  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: der · ag · ri · orer · aption · io · frm · bor  *(init: pute · act ·  Fauc · ricular · ri)*
- `key R_z`: der · ag · ulated · ri · aption · io · ro · .wik  *(init: ricular · vars · ursive · pute · bot)*
- `query S`:  abound ·  albeit ·  eer ·  beige ·  arguably ·  quirky ·  eclectic ·  aka  *(init:  invariably ·  burgeoning ·  abound ·  bespoke ·  admittedly)*
- `query S_z`:  aer ·  gio ·  nv ·  oe ·  Aus ·  dei ·  Ober ·  eb  *(init:  abril ·  Nuevo · ibri ·  Bris ·  prive)*
- `query R`:  priorit ·  quasi ·  lingu · phet ·  diz ·  strugg · preh · itr  *(init: illon · _sql ·  …. ·  stellar · cept)*
- `query R_z`:  priorit ·  quasi · phet ·  lingu ·  strugg ·  diz · preh · ump  *(init: _sql · illon ·  stellar · 算 · cept)*

**Top keys:**

-  of exchange (often discovery). But it differs from⟪ fid⟫uciary
-  there a website to advise you when best to take⟪ si⟫ and what
- selfishly and achieve great heights beyond imagination. Tr⟪u⟫ Def and
-  is greater than that of their assets alone.⏎⏎A⟪ val⟫uator determines
- ) Lymphokmes m automnnunity Cl⟪m⟫ Immunol
- 23:17⏎⏎⏎  • Nichole (Dir⟪r⟫tyH
-  for their academic and athletic achievements. Additionally, the⟪ res⟫- t
- ia" is an inadequate and misleading diagnosis."Dis⟪per⟫ceptions of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  term.”⏎⏎He touted a career in the⟦ Res⟧  →  .”⏎⏎Currently the “Reserve⟪ Co⟫-op  (0.32, h11)
- 2. Otona wa Wakatte⟦ K⟧  →  a wa Wakatte K⟪uren⟫ai  (0.64, h11)
-  than that of their assets alone.⏎⏎A⟦ val⟧  →   of their assets alone.⏎⏎A⟪ val⟫uator  (0.37, h11)
- shi-gnas) and the Sanskrit⟦ is⟧  →   Tibetan term for samatha is⟪ shine⟫y  (0.17, h11)
- 't any almighty spirit ⏎      who⟦ N⟧  →  't say the same for N⟪ek⟫ro  (0.43, h11)
-  the users."⏎⏎Martell Brothers Studios'⟦ Ind⟧  →   the launch of their Ind⟪ieg⟫ogo  (0.61, h11)

#### L14 kv5 c83 (head h10) — work 0.022, rate 0.455 | cos(k, init)=0.52, cos(q, init)=0.56, cos(k, q)=+0.51

**Lens reads (trained; init in parentheses):**

- `key S`:  harvest ·  Sweep ·  sculpture ·  Harvest ·  desert ·  deck ·  fragrance ·  pasture  *(init: MG ·  MG · H · T · B)*
- `key S_z`:  Senate ·  petition · weep · quette ·  deepcopy ·  parcels ·  desert · Senate  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`:  and ·  as ·  with ·  while ·  since ·  but ·  during ·  along  *(init:  and ·  since ·  along ·  while ·  alongside)*
- `key R_z`:  as ·  with ·  and ·  since ·  according ·  during ·  while ·  for  *(init:  and ·  since ·  along ·  as ·  regardless)*
- `query S`:  abound ·  frankly ·  burgeoning ·  geared ·  squarely ·  largely ·  hopefully ·  vastly  *(init:  abound ·  blatantly ·  vehement ·  supposedly ·  burgeoning)*
- `query S_z`:  linkage ·  microscopy ·  markup ·  beetle ·  berth · 余 ·  interpretation ·  semantics  *(init:  veins ·  rebate ·  subplot ·  branches ·  garments)*
- `query R`:  and ·  while ·  as ·  but ·  since ·  in ·  because ·  with  *(init:  and ·  while ·  as ·  since ·  with)*
- `query R_z`:  and ·  as ·  while ·  but ·  since ·  in ·  because ·  with  *(init:  and ·  while ·  as ·  since ·  with)*

**Top keys:**

-  The moths will lay more eggs in a favorable⟪ climate⟫.⏎⏎⏎Each
- romptu Pepsi commercial for their #OutOfTheBlue⟪ Campaign⟫ and he
-  whites in cocktail recipes⏎⏎Raw eggs are all the⟪ rage⟫ these days
- landers is now a $1.5 billion dollar⟪ franchise⟫. The
-  infrastructure in South America so that Colombia becomes the regional⟪ hub⟫ for operations
- , I too wanted to build a solar-powered tiny⟪ house⟫. But
-  raise important issues regarding molecular profiling as an epidemiologic⟪ tool⟫ (1
-  Management⏎⏎One’s perspective determines how they view the⟪ world⟫. The

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Jesus would be returning in the next few⟦ years⟧  →   be returning in the next few⟪ years⟫,  (0.66, h10)
- . These are spaced every eight to ten⟦ weeks⟧  →   are spaced every eight to ten⟪ weeks⟫ beginning  (0.18, h10)
-  I am obsessed with this⟦ genre⟧  →   obsessed with this⟪ genre⟫ right  (0.50, h10)
-  why Indian Idol is becoming such a compelling⟦ show⟧  →   Idol is becoming such a compelling⟪ show⟫.  (0.61, h10)
- 's Ridge. Jamie gets called into the⟦ army⟧  →  . Jamie gets called into the⟪ army⟫ by  (0.69, h10)
- aku no Cinderella” by a long⟦ shot⟧  →   Cinderella” by a long⟪ shot⟫.⏎⏎  (0.36, h10)

### L14 kv6

#### L14 kv6 c82 (head h12) — work 0.043, rate 0.336 | cos(k, init)=0.35, cos(q, init)=0.67, cos(k, q)=+0.32

**Lens reads (trained; init in parentheses):**

- `key S`: Do · _ · 제 · \\) · “. · $ · > · 。  *(init: +. · \\. ·  an ·  An · An)*
- `key S_z`: 제 · \\) · $ · $. · . · 。 · $: ·    *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: \text · 1 · nder · \ufeff · 以下 · edral · 200 · nt  *(init:  finally · ortal · rror ·  viz · oden)*
- `key R_z`: 200 · ACP · edral · nder · 1 · 以下 · atis · 一个  *(init: ortal ·  viz · rror · atorial · iversary)*
- `query S`:  squarely ·  freaking ·  resides ·  Seems ·  staunch ·  angst ·  blatantly ·  heck  *(init:  freaking ·  vibes ·  vibe ·  weird ·  Boom)*
- `query S_z`:  Didn ·  Doesn ·  Isn · umbs ·  Should ·  Seems ·  Must ·  Wouldn  *(init: /int ·  Didn ·  reminded · CTRL · umbs)*
- `query R`: nt · amp · 2 · 1 · c · 3 · 0 · 4  *(init: amp · nt · urb · ustin · emic)*
- `query R_z`: nt · amp · c · 2 · 1 · 3 · ffer · :-  *(init: nt · amp · adc · ustin · eter)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- 's do it!' and then it happened". ⟪⏎⏎⟫Two guys
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the Dow Jones industrial average plunged more than⟦ ⟧  →   Jones industrial average plunged more than⟪ ⟫572  (0.72, h12)
-  their profile headline. I personally reject about⟦ ⟧  →   headline. I personally reject about⟪ ⟫75  (0.86, h12)
- ash let loose a belch (at⟦ ⟧  →   loose a belch (at⟪ ⟫3  (0.69, h12)
- LAN IP Address" –  Matt Jun⟦ ⟧  →   Address" –  Matt Jun⟪ ⟫4  (0.79, h12)
-  that now has 65K views and⟦ ⟧  →   has 65K views and⟪ ⟫200  (0.51, h12)
-  This month in December, we saw over⟦ ⟧  →   in December, we saw over⟪ ⟫500  (0.57, h12)

#### L14 kv6 c3 (head h12) — work 0.019, rate 0.413 | cos(k, init)=0.15, cos(q, init)=0.19, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`: the · \tthe ·  the ·  a ·  THE · /the · -the · (the  *(init:  chef ·  chefs ·  chat ·  quotes ·  ideas)*
- `key S_z`: ,the ·  THE · the · 则 · -the ·  este · its · /the  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`:  aforementioned ·  respective ·  latter ·  entirety ·  same ·  following ·  ensuing ·  latest  *(init:  toughest ·  why · udu · avors · elves)*
- `key R_z`:  aforementioned ·  respective ·  following ·  newest ·  multitude ·  ensuing ·  latest ·  latter  *(init: avors ·  why ·  toughest · paces · ,\'")*
- `query S`:  freaking ·  arguably ·  staunch ·  abound ·  burgeoning ·  vastly ·  largely ·  looming  *(init:  Hen · Hen ·  strands · -row · 15)*
- `query S_z`:  renders ·  obtener ·  forge ·  adopt ·  health ·  passe ·  hips ·  expands  *(init: eten · Hay · :key · pig ·  Hen)*
- `query R`:  host ·  ab ·  total ·  new ·  word ·  labor ·  program ·  jun  *(init:  won ·  will · ather · qa ·  warmed)*
- `query R_z`:  ab ·  host ·  set ·  new ·  word ·  com ·  res ·  mess  *(init: qa ·  seeks ·  develops ·  gives ·  will)*

**Top keys:**

- , and host governments and communities.1 It is⟪ the⟫ United States
-  winding down, and the first big releases of of⟪ the⟫ fall are
- anta military base in Ecuador from 18 September,⟪ the⟫ US has
-  Entrepreneurs. Trevoy's inspiration comes from⟪ the⟫ importance of
-  Family dining has changed dramati- cally over⟪ the⟫ past 
-  American President Truman extended recognition to the new state,⟪ the⟫ beginning of
- , the view that she is accustomed to seeing in⟪ the⟫ mirror.
-  sun sets behind a smokestack in Kansas City.⏎⏎⟪The⟫ sun sets

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  job, such as your business quickly scans⟦ the⟧  →   such as your business quickly scans⟪ the⟫ blog  (0.83, h12)
-  has changed dramati- cally over⟦ the⟧  →   dramati- cally over⟪ the⟫ past  (0.77, h12)
-  were underserved then. But starting in⟦ the⟧  →  erved then. But starting in⟪ the⟫ same  (0.76, h12)
- , but what comes into my view is⟦ a⟧  →   what comes into my view is⟪ a⟫ woman  (0.90, h12)
-  host governments and communities.1 It is⟦ the⟧  →   and communities.1 It is⟪ the⟫ United  (0.78, h12)
-  dissipate or fill the room, quite⟦ the⟧  →   or fill the room, quite⟪ the⟫ opposite  (0.48, h12)

#### L14 kv6 c9 (head h13) — work 0.018, rate 0.526 | cos(k, init)=0.47, cos(q, init)=0.57, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`: LineEdit · """\r\n\r\n · """\n\n\n · ()))\n\n · #---------------------------------------------------------------------------- · .generated · "\n\n\n\n · ')\n\n\n\n  *(init:  Structure · \ttask · (task · target ·  Workout)*
- `key S_z`: _runner · LineEdit · .generated · LogLevel · ResourceManager · #---------------------------------------------------------------------------- · putation · _collision  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: able · fy · -minded · -specific · /un · ive ·  \\"" · -only  *(init: able · less · mate · -of · -specific)*
- `key R_z`: fy · ancial · -minded · Again · able · epend ·  \\"" ·  \\'  *(init: -of · mate · mates · -wise · ่า)*
- `query S`:  freaking ·  purely ·  supposedly ·  abound ·  basically ·  mostly ·  hugely ·  looming  *(init:  freaking ·  downright ·  looming ·  abound ·  decidedly)*
- `query S_z`:  incur ·  nic ·  labore ·  fierc ·  reli ·  avail ·  wrongful ·  invalid  *(init:  circa ·  IMDb ·  personals ·  propio ·  compar)*
- `query R`:  ..."\n · Ã ·  ...\n · ...\n ·  ...\n\n ·  ..."\n\n ·  â · ......\n\n  *(init:  determin ·  cons · cription ·  stable ·  spatial)*
- `query R_z`: Ã ·  ..."\n ·  ...\n · ......\n\n ·  Ã ·  non · ...\n ·  ...\n\n  *(init:  determin ·  \u200b\u200b ·  cons · cription · oss)*

**Top keys:**

-  their video content.⏎⏎"People don't search Youtube for⟪ veteran⟫ info,"
-  book nerd character haha. The female who is so⟪ clue⟫less that
-  time and space in pro sports. He's a⟪ journey⟫man from
- , and certainly restaurants are recognizing an opportunity to increase⟪ spend⟫ for those
- ,”5 for several reasons. First, tourists are⟪ lucrative⟫ targets,
-  quite a number of endorsements. My profile is very⟪ text⟫ heavy,
-  no matter how hard they try, Google is inde⟪struct⟫ible,
- ⏎⏎When it became time to drill, just how⟪ vac⟫uous the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  thing you take is to be sold up⟦ being⟧  →   thing you take is to be⟪ sold⟫ up  (0.57, h13)
- 's never occurred to me to search Youtube⟦ for⟧  →  "People don't search Youtube for⟪ veteran⟫ info  (0.51, h13)
-  you want to remote into.⏎⏎An even⟦ less⟧  →   on the network.⏎⏎A less⟪ secure⟫ option  (0.58, h13)
-  in a recent (and a second not⟦-so⟧  →   in a recent (and a⟪ second⟫ not  (0.86, h13)
-  as later would be more mature. I⟦ hope⟧  →   clomid (if I make⟪ Sense⟫)  (0.63, h13)
- 've held, and it's nowhere near⟦ as⟧  →   endorsements. My profile is very⟪ text⟫ heavy  (0.52, h13)

#### L14 kv6 c44 (head h13) — work 0.018, rate 0.454 | cos(k, init)=-46292381696.00, cos(q, init)=0.00, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`:  launched ·  portrayal ·  ventured ·  aimed ·  signaled ·  layered ·  mission ·  launching  *(init: 3 · ( · e ·  She · She)*
- `key S_z`:  landed ·  ruled ·  traded ·  fought ·  launched ·  dreamed ·  landing ·  marketed  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: (ed · uate · lessly · /use · fully ·  them · [d · /remove  *(init: ses · oretical · oden ·  great · ED)*
- `key R_z`: (ed · uate · /use · [d · lessly · /remove ·  them · fully  *(init: etry · ses · ED · oden · ero)*
- `query S`:  allegedly ·  supposedly ·  somehow ·  reportedly ·  recently ·  understandably ·  undoubtedly ·  officially  *(init: ! · " · # · $ · %)*
- `query S_z`: _ALREADY · 我们 · 你 ·  están · 是否 ·  estoy ·  THEY ·  they  *(init:  aren ·  weren ·  contributor ·  wasn ·  attendees)*
- `query R`:  put ·  decrypt ·  encode ·  encrypt ·  deline ·  lev ·  placed ·  assim  *(init: ! · " · # · $ · %)*
- `query R_z`:  put ·  decrypt ·  placed ·  encode ·  actually ·  encrypt ·  assim ·  deline  *(init: \xa0 ·  cr · att · \ufeff · \u200b)*

**Top keys:**

-  little leprachaunish, Kuldip⟪ launched⟫ into J
-  story and got to talk to John, who enthusiastically⟪ launched⟫ into a
-  flooding the network in search of visitors in return for⟪ attracting⟫ your attention
-  problem with other apps like this is the developers will⟪ model⟫ the look
-  down time to search for certain stores where you can⟪ track⟫ down the
-  ways to grow into a man that don't involve⟪ laying⟫ the body
-  there, so there is no problem even if I⟪ head⟫butt her
-  provide DC energy, so I assumed I'd be⟪ wiring⟫ my house

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- File() and closeFile() still needs⟦ to⟧  →  Block() does not need to⟪ hold⟫ the  (0.80, h13)
-  it significantly simpler for you to consider what⟦ to⟧  →   yet you just would need to⟪ purchase⟫ to  (0.12, h13)
-  tiny house with DC, I was going⟦ to⟧  →   so I assumed I'd be⟪ wiring⟫ my  (0.21, h13)
-  from the Moon and Venus transits does⟦ not⟧  →   response within your chart you must⟪ weigh⟫ and  (0.24, h13)
-  "beautiful black bodies."⏎⏎Yeah, they⟦ certainly⟧  →   out, they said. They⟪ got⟫ their  (0.34, h13)
- belly of LinkedIn. The easiest way⟦ to⟧  →   that may people are trying to⟪ game⟫ the  (0.71, h13)

### L14 kv7

#### L14 kv7 c53 (head h15) — work 0.077, rate 0.409 | cos(k, init)=0.37, cos(q, init)=0.75, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  😉\n\n ·  🙂\n\n · ~\n\n ·  ;)\n\n · —\n\n ·  :)\n\n · .*\n\n · .")\r\n  *(init:  Turbo ·  TL ·  Nano ·  Diesel ·  San)*
- `key S_z`: —\n\n · .")\r\n · .*\n\n ·  {\n\n\n · !")\r\n · .\r\n\r\n · .")]\n · •\n\n  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: \xa0 · `` · Â · î · \u200b\n\n · \ufeff ·     ·  &#  *(init: ®, · ® · ™ · © ·  meanwhile)*
- `key R_z`: drop · Those · î ·     · Originally · Â · sim · The  *(init: ®, · © · ® · AT ·  WHETHER)*
- `query S`:  stuff ·  abound ·  merely ·  usual ·  nowadays ·  thereof ·  fuss ·  somehow  *(init:  Nepal ·  impass ·  livelihood ·  sketch ·  dusk)*
- `query S_z`:  suc · _mem · 户 · 造 · .copy ·  mover ·  saver · 及  *(init: heart ·  Nepal ·  shutil · .img · Untitled)*
- `query R`: \n · \n\n · \n\n\n · \r\n · \n\n\n\n · \n    \n · "\n · \n  \n  *(init: \n · \n\n · \n\n\n · \r\n · \n\n\n\n)*
- `query R_z`: \n · \n\n · \r\n · \n\n\n · \n\n\n\n · \n    \n · \n            \n · \n  \n  *(init: \n\n · \n · \n\n\n · \n\n\n\n · \r\n)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
-  email address has changed to⏎⏎Thanks lovelies⟪!⏎⏎⏎⟫Saturday,
- ichia coli Cluster Evaluation⏎⏎Cite This Article⟪⏎⏎⏎⟫Highlight and
- ⏎⏎Powerd by University at Albany, SUNY⟪⏎⟫Site Menu
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of Living in a Solar-Powered Tiny⟦ House⟧  →   A Solar-Powered Tiny House⟪⏎⏎⟫Part  (0.31, h15)
-  be that person they look up to".⟦ ⟧  →   and then it happened". ⟪⏎⏎⟫Two  (0.68, h15)
-  and a little disappointing.⏎⏎  • Melissa⟦ ♥⟧  →  -10 15:11⟪⏎⏎⟫     (0.30, h15)
-  15 '13 at 12:⟦42⟧  →   the 2-minute tour ×⟪⏎⏎⟫In  (0.27, h15)
-  condition in which things are happening or being⟦ done⟧  →   – Flamin’ Groovies⟪⏎⏎⏎⏎⟫In  (0.21, h15)
-  to avoid problems or a return trip.⟦6⟧  →  ensor & Kenneth J. Peak⟪⏎⏎⟫The  (0.14, h15)

#### L14 kv7 c101 (head h15) — work 0.029, rate 0.446 | cos(k, init)=0.26, cos(q, init)=0.46, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`:  context ·  architecture ·  framework ·  activity · \tcontext ·  structure ·  characteristic ·  topic  *(init:  behaviour ·  phenomenon ·  organisation ·  procedures ·  manifestations)*
- `key S_z`: topic · _episode · .class · _assignment · \tcontext · activity · -action · _classes  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`:  <![ · egra ·  ([ ·  ment ·  &# · eting ·  amen · elay  *(init: /functions · ément · /method · [[ ·  hypotheses)*
- `key R_z`: .Has ·  amen ·  ment · egra ·  ([ · esy ·  when · eting  *(init: /functions · ément ·  gost ·  hypotheses ·  Conj)*
- `query S`:  (?) · …) · ...) ·  :) ·  (...) · /) ·  ;) · mmm  *(init: ’) · _* · __) · ,— · ”))*
- `query S_z`: __) · ...) · 】, ·  &) · ¦. · ();" · ,. · -)  *(init: __) · _* · ’) · _forms · ','.)*
- `query R`: \xa0\n · \u200b\n\n · \ufeff\n\n · -\n\n · -\n ·  .\n\n · \xa0\xa0\xa0 ·  etc  *(init:    · \x0c ·          ·        ·           )*
- `query R_z`: -\n\n · -\n · \ufeff\n\n ·  ;\n · \u200b\n\n ·  .\n\n ·  etc ·  namely  *(init:    · \x0c ·          ·            ·                 )*

**Top keys:**

- , but were also given a more formal and concrete⟪ content⟫. In
-  risk of illness is small, can be a daunting⟪ task⟫. Management
-  I am obsessed with this genre right⟪ now⟫. 
-  raise important issues regarding molecular profiling as an epidemiologic⟪ tool⟫ (1
- , in addition to design, playing a more centralized⟪ role⟫. "
- . And past is irrelevant anyway to define our present⟪ character⟫. I
- ical - and II4 is no exception to this⟪ rule⟫.⏎⏎K
-  the stakeholders engaged and the environment in which it will⟪ operate⟫ and a

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  He's doing in the here and now⟦."⟧  →  's doing in the here and⟪ now⟫."  (0.67, h15)
-  left field (when Ramirez leaves next year⟦)⟧  →  ung Hu would be better right⟪ now⟫.⏎⏎  (0.47, h15)
-  its the default behavior for IMAP account⟦)⟧  →   default behavior for IMAP account⟪)⟫ Once  (0.76, h15)
-  i don't even recognize anyone's names⟦.⟧  →   which might just have been the⟪ case⟫.  (0.30, h15)
-  contains proper references for that claim against Gandhi⟦.⟧  →   standards. And past is irrelevant⟪ anyway⟫ to  (0.29, h15)
-  I can’t help but enjoy it nonetheless⟦.⟧  →   Cinderella” by a long⟪ shot⟫.⏎⏎  (0.41, h15)

#### L14 kv7 c27 (head h14) — work 0.025, rate 0.411 | cos(k, init)=0.56, cos(q, init)=0.64, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`:  Fest ·  Mobil ·  Burst ·  Lum · Systems ·  Cran ·  Cf ·  Mé  *(init:  decidedly ·  freaking ·  eclectic ·  arguably ·  abound)*
- `key S_z`:  Fest · DIM · Fs ·  Soc ·  Dy ·  Mobil · hyth · :F  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: orda ·  et · -M · -L ·  L · \\_ · -T ·  P  *(init: &nbsp · otime · ...\n\n\n · orda · agini)*
- `key R_z`: -T · -L · -M · _L · -K · _M · _J ·  L  *(init: &nbsp ·  ...\n\n\n\n · _COOKIE · .lists · Tcp)*
- `query S`:  arguably ·  wholly ·  largely ·  quirky ·  abound ·  mainly ·  ironically ·  openly  *(init:  arguably ·  largely ·  sheer ·  dazzling ·  notoriously)*
- `query S_z`:  Pou ·  Aur ·  VIA ·  Baz ·  Yaz ·  Choi ·  Afr ·  wur  *(init:  bilingual ·  según ·  jag ·  junior · ogan)*
- `query R`: ...\n\n\n · umpt ·  prospect · vak · opyright · ucks · ...\n\n · ét  *(init: ...\n\n\n ·  W ·  &# ·  V ·  J)*
- `query R_z`:  Lawrence · umpt · vak · opyright · esse ·  prospect ·  irre · ulf  *(init:  V ·  W · —at ·  J ·  ultra)*

**Top keys:**

- selfishly and achieve great heights beyond imagination. Tr⟪u⟫ Def and
-  it's about who plays hard and applies themselves,"⟪ Jed⟫norow
-  -- 12/26/2012 -- Mart⟪ell⟫ Brothers Studios
- ⏎⏎Gabrielle Marion-Rivard and Alexandre⟪ Land⟫ry in
-  23⏎  • Visitor Address⏎    Th⟪orm⟫øhl
- I change my clothes, and I head towards F⟪ure⟫ai Park
- . The camera focussed on a swaying T⟪ull⟫ika Gang
- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  piano and directs the singers. Martin (⟦Alex⟧  →   Marion-Rivard and Alexandre⟪ Land⟫ry  (0.46, h14)
-  last year yet was not offered arbitration.⟦ De⟧  →   behind the curve. Blake De⟪W⟫itt  (0.48, h14)
-  as this are very tough to pull off⟦,⟧  →   change or adapt, said Ana⟪ V⟫iced  (0.40, h14)
-  a fan-girl point of view, Kas⟦ie⟧  →  -girl point of view, Kas⟪ie⟫ West  (0.79, h14)
- . ⏎⏎Cut to a shot of⟦ K⟧  →  prachaunish, K⟪uld⟫ip  (0.13, h14)
-  specialty drinks, as well as desserts,"⟦ Tr⟧  →   etc.," says Darren Tr⟪ist⟫ano  (0.30, h14)

#### L14 kv7 c61 (head h15) — work 0.023, rate 0.461 | cos(k, init)=0.19, cos(q, init)=0.35, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`: …the ·  Its ·  Her ·  This ·  Ta · >This ·  its ·  tha  *(init:  Connie ·  constraints ·  Conserv ·  constraint ·  confidence)*
- `key S_z`:  ITS ·  worksheets ·  BST · .GetText ·  Printable · ToDelete · 315 · 备  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: ât · \xa0 ·  :)\n\n · .calls ·  rst ·  challenge · atrix · ё  *(init:  Mosul ·  Aleppo ·  neighbours · uld ·  length)*
- `key R_z`:  challenge · .calls · ât · ():\n\n ·  :)\n\n ·  likely ·  rst · utenant  *(init:  Mosul · Cook · _Template ·  Aleppo ·  calculate)*
- `query S`:  itself ·  everybody ·  thankfully ·  everything ·  ourselves ·  stuff ·  basically ·  somehow  *(init:  stupid ·  ugly ·  badass ·  freaking ·  juicy)*
- `query S_z`:  remembers ·  remedies ·  brightness ·  remembering ·  remembered ·  brightest ·  birthdays ·  repaint  *(init:  Protestant · -inner ·  Hispanics ·  ingredient ·  buyers)*
- `query R`: .\n\n · .\n · ).\n\n · ".\n\n ·  .\n\n · ).\n · ,.\n\n · ].\n\n  *(init: .\n\n · .\n · .</ · ".\n · ).\n\n)*
- `query R_z`: .\n\n · ).\n\n · .\n · ".\n\n · ).\n · ].\n\n · ,.\n\n · '.\n\n  *(init: .\n\n · .\n · ).\n\n · .</ · `.\n)*

**Top keys:**

- , 13(3), 520.⏎⏎To⟪ the⟫ Editor:
-  was the ideal location for Guillermo’s Furniture Store⟪ to⟫ thrive due
-  inherently unpredictable?⏎⏎Often times a transit of Uranus⟪ will⟫ take something
-  during ovulation.⏎    FSH is released at⟪ the⟫ start of
-  a buyer’s offer is reasonable.⏎⏎The process can⟪ also⟫ help you
-  of generations. In Canada and northern regions, they⟪ can⟫ live up
-  blockchain technology, and with Artificial Intelligence, it tries⟪ to⟫ introduce changes
-  cycle results boldenone⏎⏎An Endocrinologist⟪ can⟫ only diagnose

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  in a new and exciting adore you have⟦ already⟧  →   emotional response noticed in the chart⟪ can⟫ often  (0.17, h15)
-  forces to operate from bases in the two⟦ countries⟧  →   The Puerto Salgar air base⟪ will⟫ be  (0.05, h15)
- ynecomastia will find on its⟦ own⟧  →   of Gynecomastia⟪ can⟫ do  (0.16, h15)
-  to left field (when Ramirez leaves next⟦ year⟧  →   to need to find a way⟪ to⟫ work  (0.08, h15)
-  of Norway was interested in distribution in North⟦ America⟧  →   using a high-tech manufacturing approach⟪ could⟫ sell  (0.06, h15)
-  milked from the duct and the gland⟦ area⟧  →   then fevers and chills⟪ may⟫ be  (0.26, h15)

