# Stage 4 Unit Cards: allenai/olmicro-810m-base — `dga_skewjoint_b0_s4k`

Frozen pre-norm SiLU DGA (NoPE), 64 held-out DCLM docs. Each featured unit shows its S-lens & R-lens weight reads (trained vs. ICA init, with cosines in the residual metric), its top key firings `⟪ ⟫`, and its top attention events `⟦query⟧ → ⟪key⟫`.

## Per-layer population summary (student forward pass)

| layer | firing rate (z > b) | key PR | work PR |
|---|---:|---:|---:|
| L4 | 0.494 | 16.2 | 25.3 |
| L9 | 0.488 | 16.4 | 20.5 |
| L14 | 0.484 | 17.5 | 26.3 |

## Featured units (top by work share per KV head)

### L4 kv0

#### L4 kv0 c12 (head h1) — work 0.071, rate 0.612 | cos(k, init)=0.22, cos(q, init)=0.08, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  inventions ·  immigrants ·  sorrow ·  illnesses ·  illness ·  glance ·  emotions ·  skills  *(init:  workaround ·  frustrated ·  facilitates ·  frustrating ·  manipulated)*
- `key S_z`:  inventions · shoot ·  immigrants · 专 · lng ·  eds ·  gadget ·  gloss  *(init: exterity ·  workaround ·  frustrated ·  interoper ·  manipulated)*
- `key R`: :\n\n · :\n · : · :" ·  and · ville · :The · anker  *(init:  terms ·  even ·  user · 利 ·  frustrated)*
- `key R_z`: : · :\n · :\n\n ·  the · :" ·  and ·  from ·  (  *(init:  frustrated ·  terms ·  even · 利 · ,\\\n)*
- `query S`:  hopefully ·  perhaps ·  existed ·  soon ·  cleanly ·  intentions ·  maybe ·  beautiful  *(init:  exploiting ·  workaround ·  manipulating ·  manipulate ·  facilitates)*
- `query S_z`:  cleanly ·  first ·  light ·  intentions ·  perhaps ·  full ·  existed ·  only  *(init:  exploiting ·  manipulate ·  accesses ·  wielding ·  manipulating)*
- `query R`:  somewhere · lessness ·  against · -touch ·  then ·  between · -bre · less  *(init:  freely ·  facil ·  accessibility ·  easily ·  libre)*
- `query R_z`:  somewhere ·  unl ·  before · lessness ·  parameter ·  because ·  to ·  during  *(init:  freely ·  facil ·  accessibility ·  easily · Accessibility)*

**Top keys:**

-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
- . He's obnoxious and trying to build a⟪ team⟫ that is
-  to talk about some trends we're seeing.⏎⏎On⟪ Risk⟫⏎⏎Last
-  211 October / November 2009⏎⏎Exp⟪elled⟫ from its
-  take si and what dosage?⏎⏎I have really long⟪ cycles⟫ at the
- . HADOOP-1269⏎⏎DFS Scal⟪ability⟫: nam
-  to deal with the poor should always be through private⟪ charity⟫.⏎⏎However
-  free 531 530 PART IV HIGHER⟪ FUNCTIONS⟫ A study

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . Yes, it is the train wreck⟦ that⟧  →   Yes, it is the train⟪ wreck⟫ that  (0.85, h1)
-  The Group for those Using, Abusing⟦ and⟧  →   Group for those Using, Ab⟪using⟫ and  (0.59, h1)
- The people who cry, “Defund⟦ the⟧  →   people who cry, “Def⟪und⟫ the  (0.48, h1)
-  many cocktails was due to some bad publicity⟦.⟧  →   cocktails was due to some bad⟪ publicity⟫.  (0.78, h1)
-  to get the girls to take a nap⟦ so⟧  →   get the girls to take a⟪ nap⟫ so  (0.76, h1)
-  overly optimistic view of how much their business⟦ is⟧  →   business owners need to know about⟪ valuation⟫⏎⏎  (0.39, h1)

#### L4 kv0 c111 (head h1) — work 0.025, rate 0.390 | cos(k, init)=0.21, cos(q, init)=0.78, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe ·  The · nThe · The ·  the · \tThe ·  This · >The  *(init: chedulers · ！」 · _streams · _rr · ")})*
- `key S_z`:  \u200b\u200b ·  dripping ·  This · nThe ·  It · It ·  There ·  under  *(init: _streams · chedulers · tbody · . · AMERA)*
- `key R`:  same ·  whole ·  past · oretical ·  Former ·  vast ·  latter ·  slightest  *(init: []. · weis · /XML · [:] ·  Parallel)*
- `key R_z`:  seemingly ·  whole ·  trio ·  ")\n ·  Mill ·  past · 里 ·  said  *(init:  startTime · [:] ·  timer · usses · [].)*
- `query S`:  mesmer ·  PvP ·  rubble ·  guts ·  supposedly ·  lust ·  vastly ·  heal  *(init:  merciless ·  cleaning ·  lust ·  relentless ·  draining)*
- `query S_z`:  magna ·  shards ·  lust ·  PvP ·  mesmer ·  heal ·  rubble ·  guts  *(init:  merciless ·  lust ·  relentlessly ·  tractor ·  brushing)*
- `query R`:  and ·  on · , ·  for · -based · -center · :\n\n ·  killed  *(init:  almost ·  effectively · iph ·  by ·  and)*
- `query R_z`:  and · , ·  on ·  for · -based · -center · /t ·  killed  *(init:  almost ·  effectively ·  assassin · iph ·  by)*

**Top keys:**

-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  militarization / FRFI 211 Oct⟦ /⟧  →  ⟪Col⟫omb  (0.63, h1)
-  change in your job, such as your⟦ business⟧  →  ⟪Have⟫ you  (0.52, h0)
-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.67, h0)
-  Brave New World, titled A Brave New⟦ World⟧  →  ⟪Tag⟫ Archives  (0.51, h0)
- , I return home, passing by⟦ the⟧  →   return home, passing by⟪ the⟫ crowds  (0.47, h1)
-  The new investigation, led by researchers from⟦ the⟧  →  ⟪New⟫ Research  (0.23, h1)

#### L4 kv0 c120 (head h1) — work 0.020, rate 0.465 | cos(k, init)=0.40, cos(q, init)=0.35, cos(k, q)=+0.62

**Lens reads (trained; init in parentheses):**

- `key S`:  Recently ·  manuscript · Recently ·  seminar ·  Committee · boxed ·  Extension · _RESULTS  *(init:  webpage · .txt ·  diagram ·  diagrams ·  instructions)*
- `key S_z`: boxed · _RESULTS · gtest · Reviews · GREE · .aspx ·  BELOW ·  =========================================================================  *(init: .txt ·  webpage · \t\t\t  ·  consulta ·  StringIO)*
- `key R`: chas ·  Post · post ·  copyright ·  URL · Pages · nika · ru  *(init: uant · gett · Digest ·  posted · =post)*
- `key R_z`:  URL ·  titled · chas ·  copyright ·  page ·  Proposition · ¦-- ·  Page  *(init: Digest ·  advice ·  URLs ·  Teach ·  posted)*
- `query S`: '\n\n\n · ...\n\n\n · .''\n\n · \r\n\r\n\r\n · )\n\n\n\n\n · !!\n\n · )))\n\n\n · ())\n\n\n  *(init:  webpage · (part · Follow ·  Part · explain)*
- `query S_z`: ’\n\n · boxed · '\n\n · '\n\n\n · \r\n\r\n\r\n · ...\n\n · .''\n\n · !\n\n  *(init:  webpage · exact · Follow · ReadOnly · Print)*
- `query R`: Pages ·  Pages ·  ourselves ·  pages · -pages · pages · pagesize · nam  *(init: chains ·  Against · terra · ixo ·  Orchard)*
- `query R_z`: Pages ·  Pages ·  pages · -pages · pages · >N · pagesize ·  Page  *(init: chains ·  purified ·  Orchard ·  bully ·  chained)*

**Top keys:**

-  has a challenge out to which I actually want to⟪ post⟫ a response
- 'll see Ben's responses called out in each⟪ section⟫ of the
-  at the top of this page. I've repost⟪ed⟫ it below
-  consultant Jim Fisher of IMST Corp., Houston,⟪ to⟫ see where
-  on the QB Inquirer, we will be telling⟪ you⟫ of it
-  to address the problem and to evaluate responses. The⟪ guide⟫ addresses tourist
- .⏎⏎The Daily Intake Calculators provided on this⟪ website⟫ have been
-  Pfeiffer’s text are sections added by the⟪ editor⟫ to define

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  this page. I've reposted it⟦ below⟧  →  . I've reposted it⟪ below⟫.⏎⏎  (0.76, h1)
-  bit about their practices and story and got⟦ to⟧  →   their practices and story and got⟪ to⟫ talk  (0.35, h1)
-  Fisher of IMST Corp., Houston,⟦ to⟧  →   IMST Corp., Houston,⟪ to⟫ see  (0.50, h1)
- Other suggestions?⏎⏎share¦improve this⟦ question⟧  →  ?⏎⏎share¦improve this⟪ question⟫⏎  (0.67, h1)
- at the University of Bern, in a⟦ statement⟧  →   University of Bern, in a⟪ statement⟫.  (0.27, h0)
-  answer⏎I upvoted this answer⟦,⟧  →   this answer⏎I upv⟪oted⟫ this  (0.50, h1)

#### L4 kv0 c99 (head h0) — work 0.020, rate 0.482 | cos(k, init)=0.32, cos(q, init)=0.40, cos(k, q)=+0.47

**Lens reads (trained; init in parentheses):**

- `key S`: ！” ·  Isn · Isn · APTER ·  sagen ·  ”\n\n · "\r\n\r\n\r\n ·  Probably  *(init:  advice · unos ·  questioned ·  advise ·  opinion)*
- `key S_z`:  sagen · ！” · """. · APTER · 円 · URNS · .append ·  }\r\n  *(init: unos ·  opin ·  questioned ·  question · Advice)*
- `key R`:  really · fully ·  that ·  FULL ·  saying ·  safest ·  where ·  actually  *(init:  about · -answer · /question ·  answered ·  answers)*
- `key R_z`:  that ·  half ·  really ·  FULL ·  where · SUM ·  afraid · -loop  *(init:  about · -answer · /question ·  answered ·  regarding)*
- `query S`:  helping ·  lately ·  arguably ·  desperately ·  suggested ·  anymore ·  suggesting ·  basically  *(init:  intrigued ·  documento ·  looks ·  briefed ·  seeks)*
- `query S_z`:  helping ·  alors ·  here ·  anymore ·  cleanly ·  neatly ·  suggesting ·  desperately  *(init:  documento · ollection ·  looks ·  somew ·  pens)*
- `query R`: -center · \xa0 ·  here ·  center ·  what ·  organized ·  best ·  when  *(init: iche · tees · ayo ·  Americ ·  page)*
- `query R_z`: -center ·  what ·  center ·  when ·  asking ·  best ·  here ·  basically  *(init:  Lore · iche ·  Americ · .-- ·  page)*

**Top keys:**

- similar season to tourism,”5 for several reasons.⟪ First⟫, tourists
-  molecular profiling as an epidemiologic tool (1).⟪ First⟫, since
-  the mechanisms that govern proteostasis.⏎⏎⟪We⟫ are conducting
- hi ("concentration") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan term
-  the gland area is reddish and swollen.⏎⏎Di⟪agnosis⟫ of the
-  been sold and the money given to the poor.⟪ Indeed⟫, the
-  knowing your time and space in pro sports. He⟪'s⟫ a journey
-  themselves," Jednorowicz notes. "I⟪ think⟫ there is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  causing widespread damages to enterprises. The truth⟦ is⟧  →   damages to enterprises. The truth⟪ is⟫ that  (0.88, h1)
-  Jednorowicz notes. "I⟦ think⟧  →  owicz notes. "I⟪ think⟫ there  (0.49, h1)
-  him. There is some fighting but I⟦ think⟧  →   There is some fighting but I⟪ think⟫ there  (0.65, h1)
-  sell similar products at lower prices.⏎⏎In⟦ addition⟧  →   products at lower prices.⏎⏎In⟪ addition⟫,  (0.51, h1)
-  materials to sort it out. In the⟦ event⟧  →   sort it out. In the⟪ event⟫ that  (0.89, h1)
-  overhyping him.⏎⏎(Seriously⟦,⟧  →  ing him.⏎⏎(Seriously⟪,⟫ anything  (0.58, h1)

### L4 kv1

#### L4 kv1 c46 (head h3) — work 0.092, rate 0.430 | cos(k, init)=0.29, cos(q, init)=0.15, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  enact ·  However ·  hopefully ·  fortunately · However · Setting ·  considerably ·  Earlier  *(init: ：\n\n · "\r\n\r\n\r\n · .”\n\n\n\n · !.\n\n · "\n\n\n)*
- `key S_z`:  enact ·  enactment ·  hentai · tbody · >Note ·  Chapter ·  Thankfully ·  However  *(init: .*;\n · ：\n\n ·  DOCUMENT · _ACCEPT · .*;\n\n)*
- `key R`:  also ·  так ·  trop · dio · dek · bild ·  Also ·  ALSO  *(init: prung · pons · /xhtml · asar · ikki)*
- `key R_z`:  also ·  Also ·  trop · Also · ended · -story ·  ty · Adventure  *(init:  IX · Assistant ·  Makeup · ")\r\n · -type)*
- `query S`:  village ·  mankind ·  technology ·  yesterday ·  indicated ·  today ·  indicates ·  business  *(init: 一个 · “A ·  validated ·  invariably ·  validating)*
- `query S_z`:  head ·  thereof ·  village ·  day · -tool · \tpart ·  way ·  TW  *(init: 一个 · dba · abler ·  validated ·  turnaround)*
- `query R`: , ·  to ·  and · \n\n ·  this · ... · . ·  it  *(init: asi · ged · 687 · (Cl · bai)*
- `query R_z`:  to · , ·  and ·  this · . ·  a ·  it ·  all  *(init: 691 · .Int · 687 ·  Chin · (Cl)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  manufacturing approach could sell similar products at lower prices.⏎⏎⟪In⟫ addition,
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  spirit unfolds in a Montreal choir room at⟦ Muse⟧  →  ⟪Review⟫:  (0.72, h3)
-  Professor, updated September 29, ⟦201⟧  →  ⟪Communication⟫ and  (0.69, h2)
- ⏎Noble Eightfold Path⏎The⟦ Five⟧  →  ⟪Psych⟫ology  (0.78, h3)
- ⏎Format Type : Mass Market Paperback⏎⟦Number⟧  →  ⟪Read⟫ The  (0.77, h3)
- ⏎⏎Powerd by University at Albany,⟦ SUN⟧  →  ⟪201⟫5  (0.79, h3)
-  major players such as Speedway, Hess,⟦ Sun⟧  →  ⟪What⟫ Are  (0.76, h3)

#### L4 kv1 c37 (head h2) — work 0.020, rate 0.480 | cos(k, init)=0.41, cos(q, init)=0.36, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`: Eight · .When · (r · Well · _;\n ·  nov · .W ·  tin  *(init: Unity · Unlock ·  Suc · еч · _se)*
- `key S_z`: _;\n · ">< · ¦.\n · ;">< · .When ·  =\n · ,</ · .Char  *(init: _se · Unlock · .Sync · kube · Unity)*
- `key R`: face · ool · -tr · its ·  really · stant · antly · anted  *(init: stands · igan · mere · ice ·  retal)*
- `key R_z`: -tr · face · antly ·  aspir · anted ·  really · ool · -home  *(init: stands · igan · mere · _relation · etheless)*
- `query S`:  simple ·  Simple · Simple ·  soul ·  IS ·  easy · simple ·  low  *(init: ु ·  Vis ·  SJ ·  Lok ·  hang)*
- `query S_z`:  IS ·  simple · Simple ·  Simple · ;s ·  votre · ’t ·  bo  *(init: ु · チ ·  SJ ·  Vis ·  Lok)*
- `query R`: ened · -center · -, · , · stant ·  fucking · -most · -core  *(init: agem · ziel · aments · shot · prite)*
- `query R_z`: -, · -center · -most · , · ened ·  Most ·  Jordan ·  L  *(init: agem ·  Param · Idx · aments ·  Mn)*

**Top keys:**

-  the Tibetan, the first syllable, shi⟪,⟫ and in
- ishly and achieve great heights beyond imagination. Tru⟪ Def⟫ and Trev
-  12/26/2012 -- Martell⟪ Brothers⟫ Studios,
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
- , refuse and hockey excrement.⏎⏎Leafl⟪and⟫ is a
-  Lee edition only)⏎  5. Shin•⟪Se⟫ishun
- ments is to browse people's profiles. Consider Todd⟪'s⟫ LinkedIn profile
-  I know. Everyone is living together at Fraser's⟪ Ridge⟫. Jamie

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Less Vocal)⏎  10. Shin⟦•⟧  →    5. Shin•⟪Se⟫ish  (0.92, h3)
- s blood flow to the brain. An⟦ an⟧  →   have long term consequences.⏎⏎An⟪oxic⟫ brain  (0.81, h3)
- 's a difference between being kid tolerant and⟦ kid⟧  →  's a difference between being kid⟪ tolerant⟫ and  (0.98, h3)
-  passion as to push their brand "Tr⟦u⟧  →   heights beyond imagination. Tru⟪ Def⟫ and  (0.80, h3)
-  of the English Language⏎⏎Who really is⟦ in⟧  →  ’ve heard.⏎⏎Who is in⟪ favor⟫ of  (0.93, h3)
- therapy⏎⏎Four Noble Truths⏎N⟦oble⟧  →   and psychotherapy⏎⏎Four Noble⟪ Truth⟫s  (0.74, h3)

#### L4 kv1 c127 (head h3) — work 0.016, rate 0.508 | cos(k, init)=-0.15, cos(q, init)=-0.02, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  largely ·  primarily ·  nearing ·  mainly ·  ostensibly ·  understandably ·  admittedly ·  meticulously  *(init:  Alps ·  Candy ·  Rosa ·  Viv ·  frantic)*
- `key S_z`: —from ·  nearing ·  beneath ·  onto ·  formerly ·  menjadi ·  aka ·  rightfully  *(init:  Alps ·  Candy ·  Midi ·  Rosa · この)*
- `key R`: gne · f · gnore · VL · ận · [ · Staff · уч  *(init: STONE · aves · quares · :\\ · ivist)*
- `key R_z`: f · [ · ( · .f · / · gmail · k · F  *(init: "])\n\n · :\\ ·  fashion · quares ·  wis)*
- `query S`:  ie · dba ·  deemed ·  classify ·  mainly ·  innovate ·  rethink ·  firmly  *(init: .stride · owan · argin · imulation ·  operand)*
- `query S_z`: dba ·  ie ·  unto · jad ·  deemed ·  firmly ·  classify ·  namely  *(init: icides · uctose · ombs · .stride · 构)*
- `query R`:  favour ·  itself ·  favor · akk ·  Wel ·  <$ · /support ·  support  *(init: requency · llib · ville · asser · ool)*
- `query R_z`:  favour ·  Wel ·  favor ·  Bur · 好 ·  BB ·  several ·  itself  *(init: 31 · 29 · 32 · .retrieve · 42)*

**Top keys:**

-  is in the midst of a data renaissance.⟪ For⟫ many years
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  AM⏎⏎Winter in Mumbai is something to celebrate.⟪ To⟫ savour
-  days if you are an avid fan of cocktails.⟪ In⟫ many classic
-  data loss.⏎⏎share¦improve this question⏎⏎⟪2⟫ Answers 
-  the Luna Moths produce differing numbers of generations.⟪ In⟫ Canada and
-  flowers to identify lilies and orchids.⏎⏎⏎   ⟪ L⟫ilies and
-  and score board that showcase local high school teams.⟪ Each⟫ month,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Find a Lawyer⏎⏎More Options⏎⏎Donald⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.85, h2)
-  act marked the beginning of a relationship based⟦ on⟧  →   beginning of a relationship based on⟪ common⟫ values  (0.94, h3)
- initive treatment of the stones is directed⟦ at⟧  →  .⏎⏎Treatment is initially directed to⟪ hal⟫ting  (0.69, h3)
-  • Show author(s) (2022⟦).⟧  →  (s) (2022).⟪ An⟫ amph  (0.97, h3)
- ’s Furniture Store to thrive due to the⟦ abundant⟧  →   Store to thrive due to the⟪ abundant⟫ supply  (0.79, h3)
-  syllables, shama, refer to⟦ "⟧  →  ized to shamatha) "⟪cal⟫m  (0.56, h3)

#### L4 kv1 c95 (head h3) — work 0.013, rate 0.469 | cos(k, init)=0.32, cos(q, init)=0.22, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  Programme ·  Outreach ·  Contract ·  Intervention · (train · (er ·  contract · Ship  *(init: spi · proc ·  pav · pv · poly)*
- `key S_z`: Translation ·  Intervention · Ship · (Process · Storyboard · quisition ·  TRAIN · ogen  *(init: spi · proc · ippo · bsp · ip)*
- `key R`: opr · uite · unt · Proc · M · SCO · imitive ·  Garrett  *(init: -office ·  banker · ¦R ·  anytime · orer)*
- `key R_z`:  Garrett · M · imitive ·  ś ·  elegant ·  Greg ·  for ·  pathways  *(init: -office ·  banker ·  anytime ·  director · ¦R)*
- `query S`:  probation ·  weddings ·  kidney ·  genesis ·  irrigation ·  ignition ·  hunters ·  river  *(init: ,p ·  pav · \tp ·  pb · pb)*
- `query S_z`:  probation ·  ignition ·  Friendship ·  kidney ·  rout ·  Birth ·  irrigation ·  hunters  *(init: ,p ·  pb ·  bip · \tp ·  pav)*
- `query R`:  of ·  and · -like · /non · -based · -related · ants · (s  *(init: ionate · site · 送 · aille ·  sogar)*
- `query R_z`:  of ·  and · -like · -based · -related · , · / · /non  *(init: 送 · /p ·  Elijah ·  sogar · ionate)*

**Top keys:**

-  Crimes Against Tourists⏎⏎This guide addresses tourist crime⟪,⟫ beginning by
-  You call the police.⏎⏎You find a grow-op⟪ in⟫ your rental
- ⏎    5020 Bergen⏎⏎proteome⟪ ⟫dynamics
-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
-  broader family of samādhi ("concentration⟪")⟫ meditation practices
-  what is for all intents and purposes a military recruitment⟪ campaign⟫ as part
-  Soshiki Volume 1⏎⏎Part-Timing⟪ at⟫ Evil Organization
-  on my promise to continue the series on game writing⟪ on⟫ Wednesday,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  it would be sending 200 Canadian military⟦ trainers⟧  →  ,000 to take military training⟪ course⟫⏎⏎  (0.87, h3)
- ) (2022). The Nuclear P⟦ore⟧  →  1 is required for nuclear pore⟪ complex⟫ bi  (0.75, h3)
-  tissue.⏎⏎Skull fracture⏎⏎A skull⟦ fracture⟧  →   brain tissue.⏎⏎Skull fracture⟪⏎⏎⟫A  (0.87, h3)
-  "I'm a 60% disabled⟦ vet⟧  →   don't search Youtube for veteran⟪ info⟫,"  (0.42, h3)
-  any way. While telling people to find⟦ work⟧  →   that people should find work and⟪ not⟫ moo  (0.59, h3)
- Among them, four are wearing the same⟦ combat⟧  →   I change into the combatant⟪ suit⟫ in  (0.38, h3)

### L4 kv2

#### L4 kv2 c46 (head h4) — work 0.043, rate 0.672 | cos(k, init)=0.17, cos(q, init)=0.18, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  inventions ·  rituals ·  pillars ·  embodiment · -person ·  engineer ·  engineers ·  skills  *(init: .X ·  .$ · """\r\n · .writeln · """\n)*
- `key S_z`:  embodiment · Ing ·  pillars · babel · ина ·  SIGNAL ·  rituals ·  engineer  *(init: 邮箱 · ổ ·  .$ ·  $\\ · .X)*
- `key R`: anker · amon · lund · -on · ard ·  vs ·  on ·  versus  *(init: ups · dia ·  instagram · ruz · di)*
- `key R_z`: anker · lund · -on ·  on ·  the · amon · the · -the  *(init:  instagram · ups · .jdbc · \ufeff\n\n · di)*
- `query S`:  suddenly ·  oss ·  psychotic ·  seasonal ·  strangely · 音 ·  guys ·  downright  *(init: \r\n\r\n\r\n · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n ·     \n\n\n · );\n\n\n · ();\n\n\n)*
- `query S_z`:  oss · 音 ·  psychotic ·  suddenly · 登 · getMessage ·  adress ·  durch  *(init: \r\n\r\n\r\n ·     \r\n · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n ·    \r\n · \t   \n)*
- `query R`:  [\n\n · IFY ·  person ·  father ·  People ·  record ·  Secretary ·  Basically  *(init: IFA · wealth · elite · lim · ony)*
- `query R_z`:  [\n\n ·  sn ·  Basically ·  RID ·  Lennon ·  Governor ·  Sn ·  h  *(init:  Query · IFA · Xi ·  wealth ·  queried)*

**Top keys:**

-  include⏎⏎Factors Contributing to Crimes Against Tourists⟪⏎⏎⏎⟫Tourism
- schizophrenia" is an inadequate and misleading diagnosis⟪."⟫Disper
-  where Huxley discusses the role and use of⟪ propaganda⟫. Specifically
-  $1000⏎up to 92%⏎Minimum⟪ deposit⟫⏎only
- 2009⏎⏎Expelled from its Manta military⟪ base⟫ in Ecuador
-  pleased to announce the launch of their Indieg⟪ogo⟫ project for
-  allure of the ocean and its ecology. As fish⟪ farming⟫ continues to
- : Gupta et al. raise important issues regarding molecular⟪ profiling⟫ as an

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Florida. See map.⏎⏎Life cycle[⟦edit⟧  →   Luna moth)⏎Jump to:⟪ navigation⟫,  (0.84, h4)
- , onions and the true lilies.⏎⏎⏎⟦   ⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.79, h4)
- ⏎⏎How does binary options brokers make money⟦⏎⏎⟧  →  ⏎only $10⏎Minimum⟪ option⟫ price  (0.37, h4)
-  can be sustained effortlessly for hours on end⟦.[⟧  →  ,201pages on⏎this⟪ wiki⟫⏎  (0.75, h4)
- 21 Minutes ago!⏎⏎The Fiery Cross⟦ Reviews⟧  →   Cross by Diana Gabaldon⟪ Online⟫⏎⏎⏎⏎  (0.46, h4)
- Factors Contributing to Crimes Against Tourists⟦⏎⏎⏎⟧  →  uting to Crimes Against Tourists⟪⏎⏎⏎⟫Tour  (0.56, h5)

#### L4 kv2 c58 (head h5) — work 0.033, rate 0.397 | cos(k, init)=0.10, cos(q, init)=0.73, cos(k, q)=+0.44

**Lens reads (trained; init in parentheses):**

- `key S`: nThe · \tthe ·  This · This ·  The · The · Our ·  Our  *(init: )))), · ','=', · ')), · ög · ":{\n)*
- `key S_z`: This ·  This ·  our · nThe ·  a · Our · .This ·  Our  *(init: tbody · gota · ')), · The ·  =======)*
- `key R`:  really ·  saying ·  FULL ·  PR ·  next ·  humble ·  term ·  reader  *(init: _REAL · ightly · urret · ográf · strap)*
- `key R_z`:  pretty ·  really ·  FULL ·  full ·  saying ·  Z ·  where ·  PR  *(init: _REAL · urret · ightly ·  countryside ·  cunt)*
- `query S`:  pioneer ·  today ·  soon ·  keen ·  sincerely ·  presumably · Soon ·  recently  *(init:  winter · 主 ·  intended ·  sincerely ·  main)*
- `query S_z`:  sincerely ·  keen ·  pioneer ·  soak ·  prone ·  today ·  cine ·  eager  *(init: 主 ·  主 ·  main ·  afin ·  sincerely)*
- `query R`: ely ·  survival · urt · -colored · :// · made · arily · aut  *(init: -rich · -based ·  survival ·  and ·  something)*
- `query R_z`: ely ·  survival ·  made · made · ss ·  makes · urt · -colored  *(init: -rich · -based ·  survival · Something · What)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
- hi ("concentration") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan term
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ians can solve their problems, and the⟦ people⟧  →  ⟪Ay⟫iti  (0.61, h5)
-  clear that a woman had anointed Jesus⟦ with⟧  →  ⟪Thursday⟫,  (0.54, h4)
-  format.⏎⏎EID Johnson JR. Es⟦cher⟧  →  ⟪⏎⏎⟫Volume  (0.38, h4)
- 4 is such a compelling show⏎⏎Let⟦ me⟧  →  ⟪Sunday⟫,  (0.53, h5)
-  together at Fraser's Ridge. Jamie gets⟦ called⟧  →  ⟪Read⟫ The  (0.44, h4)
-  features a schedule and score board that showcase⟦ local⟧  →  ⟪Restaurant⟫ Development  (0.42, h5)

#### L4 kv2 c66 (head h4) — work 0.021, rate 0.442 | cos(k, init)=0.70, cos(q, init)=0.82, cos(k, q)=+0.39

**Lens reads (trained; init in parentheses):**

- `key S`:  '';\n\n · `;\n · `;\n\n ·  "";\n\n · \n  \n ·  ();\n · };\n\n · "};\n\n  *(init: !\n\n\n\n · \r\n\r\n\r\n\r\n ·  \n\n\n ·   \r\n · .\n\n\n\n\n\n\n\n\n\n)*
- `key S_z`: `;\n · }`;\n · `;\n\n · .`);\n ·  '';\n\n ·  };\n ·  ();\n ·  "";\n\n  *(init:   \r\n ·   \n · !\r\n · `\r\n ·      \r\n)*
- `key R`: nas · \xa0 ·  \\\n\n ·  \xa0 \xa0 · ruz · \u200b\n\n · des · aren  *(init: ]: ·  Item · -bin ·  independently ·  swo)*
- `key R_z`: nas · .*\n\n ·  \\\n\n · The · des · ].\n\n ·  turkey · .art  *(init: ]: ·  independently ·  Remark · Items ·  Equipment)*
- `query S`: __))\n ·           \r\n · \t   \n · */\n\n · ++){\n ·     \r\n · );\r\n · \t\t\t\n  *(init: __))\n · ()))\n · ());\n ·           \r\n · \t\t\t\t\t\r\n)*
- `query S_z`: ();\n · __))\n ·           \r\n ·     \r\n · (),\r\n · (),\n · );\r\n · ++){\n  *(init: \t\t\t\t\t\r\n · \t\t\t\t\r\n ·                 \r\n ·             \r\n ·           \r\n)*
- `query R`:  yourselves ·  Your ·  yourself · Your ·  myself · .ud ·  yours · alle  *(init: alle · altar · chema ·  alan ·  nickel)*
- `query R_z`:  Your · .ud · Your ·  YOUR · .isArray · alle · updating · elite  *(init:  nickel · alle ·  alan · 91 ·  clergy)*

**Top keys:**

-  health, however, can cause serious complexes in males⟪.⏎⏎⟫deca
-  facts about sustainable fisheries and farmed seafood, etc⟪.⏎⏎⟫haag
-  to talk about how to earn cryptocurrencies, firewood⟪.⏎⏎⏎⟫2.
-  to be that person they look up to". ⟪⏎⏎⟫Tru
-  to disagree,' settling their differences as friends and allies⟪.⏎⏎⟫    At
-  of tea and 27 kgs. Of rice⟪?⏎⏎⏎⏎⟫⏎⏎⏎548
-  stages of their lives and as their activity level varies⟪.⏎⏎⟫A very
-  a result, our perceptions are clouded by expectations⟪.⏎⏎⟫The customary

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ips, onions and the true lilies⟦.⏎⏎⏎⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.81, h4)
-  about how to earn cryptocurrencies, firewood⟦.⏎⏎⏎⟧  →   to earn cryptocurrencies, firewood⟪.⏎⏎⏎⟫2  (0.95, h4)
-  the percentage of sugar in the solution?⏎⏎⏎⏎⟦⏎⏎⏎⟧  →  age is still there) ?⟪⏎⏎⏎⏎⏎⏎⏎⟫A  (0.25, h5)
-  been dubbed “the natural Clomid,”⟦⏎⟧  →   “the natural Clomid,”⟪⏎⟫     (0.94, h5)
- , I mean thank you, Indian Idol⟦!⏎⏎⏎⟧  →   mean thank you, Indian Idol⟪!⏎⏎⏎⟫m  (0.94, h4)
-  and the companies direct costs would decrease significantly⟦.⏎⏎⟧  →   companies direct costs would decrease significantly⟪.⏎⏎⟫Overall  (0.30, h5)

#### L4 kv2 c27 (head h5) — work 0.014, rate 0.440 | cos(k, init)=0.54, cos(q, init)=0.54, cos(k, q)=+0.47

**Lens reads (trained; init in parentheses):**

- `key S`:  blue · Oak ·  lean · Blue ·  Blue · hyp · purple ·  obese  *(init:  sketch · Sketch ·  platform ·  preprocess ·  orange)*
- `key S_z`: ledger · maxcdn · Oak ·  blue · Blue · purple ·  Cedar ·  ska  *(init: /software · /sl ·  sketch ·  leopard ·  boot)*
- `key R`:  (/ · colo · AUSE · ificado · /L · /o · /weather · vault  *(init: afari · ES · CEED ·  wee · loo)*
- `key R_z`: -esque ·  Typography · colo ·  (/ · -/ · /G · -resistant · /weather  *(init: afari · CEED · ES · /// · /py)*
- `query S`:  corn · Han ·  Rick ·  Han · Rick · Corn ·  Corn ·  Egg  *(init: _CY · Jane ·  Jane · (nc · (od)*
- `query S_z`:  corn ·  Kotlin ·  HLS · Corn · php ·  php · Han ·  Han  *(init: _CY · _NC · +\\ · (py · .frames)*
- `query R`:  [+ ·  shoots · irc · js · lineno · -up · /blue ·  offense  *(init: back · {}. · -ra · irc ·  hers)*
- `query R_z`:  shoots ·  [+ · js · -up · lineno · -dominated · acists ·  (+  *(init: back · -ra ·  {:. · {}. ·  GetUser)*

**Top keys:**

- make sure you select IMAP as protocol and NOT⟪ POP⟫]⏎ 
-  methods to predict(say daily data-whether S⟪&P⟫ is going
- . They ⏎      hope that one day, the⟪ QB⟫.EXE
-  only the Astros have a worse record in the National⟪ League⟫. People
- -stimulating hormone) followed by LH (L⟪ute⟫inizing
-  article discourage you!⏎⏎So You Think You Want A⟪ Solar⟫-Powered
-  man that laces up those skates with that⟪ Leaf⟫ Logo enc
-  genus Lilium, which is part of the L⟪ili⟫aceae

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ulating hormone) followed by LH (L⟦ute⟧  →   of FSH (Fol⟪lic⟫le  (0.24, h5)
-  (Less Vocal)⏎  9.⟦ Stard⟧  →   Vocal)⏎  8.⟪ Hob⟫o  (0.11, h5)
-  lithium battery, to power LED lighting,⟦ therm⟧  →  ency lithium battery, to power⟪ LED⟫ lighting  (0.52, h5)
-  self is going to be disrupted under the⟦ Uran⟧  →   a Uranus transit for your⟪ Venus⟫ an  (0.18, h5)
- tails like the Pisco Sour and Wh⟦isky⟧  →  Cocktails like the P⟪isco⟫ Sour  (0.37, h5)
-  have motives... Angels, Demons,⟦ Hy⟧  →   have motives... Angels, Dem⟪ons⟫,  (0.54, h5)

### L4 kv3

#### L4 kv3 c100 (head h7) — work 0.069, rate 0.608 | cos(k, init)=0.25, cos(q, init)=0.35, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  inventions ·  obsession ·  hypocrisy ·  argues ·  seminar · shoot ·  newbie ·  investigate  *(init: }\r\n\r\n · "\r\n\r\n\r\n ·  [],\r\n · gtest · __()\n\n)*
- `key S_z`: shoot ·  hypocrisy ·  inventions · .Results · ocrisy ·  obsession ·  argues ·  seminar  *(init: ROUP · gtest ·  [],\r\n · }\r\n\r\n · FIX)*
- `key R`: :\n\n · : · :\n · , ·  and ·  each · :" ·  the  *(init: ynet · itives ·  Photos · (?: · ATS)*
- `key R_z`: , · : · :\n · :\n\n ·  and ·  the ·  each ·  from  *(init:  yang ·  Photos ·  silver · itives · !\\)*
- `query S`:  supposedly ·  understandably ·  crappy ·  THIS ·  realistically ·  sincerity ·  basically ·  arguably  *(init: uates ·  ]\n\n\n ·  ).\n ·  ".\n · \n\n\n\n\n\n)*
- `query S_z`:  yours ·  supposedly ·  STILL ·  yourself ·  Meanwhile ·  votre ·  sincerity ·  antics  *(init: uates ·  /></ · 则 · pheres · uate)*
- `query R`:  here ·  business ·  posed ·  commissions · olla ·  commission · posed ·  represented  *(init: ault ·  Jun · ysz ·  individual ·  ourselves)*
- `query R_z`:  business ·  here ·  ask ·  posed · posed ·  commission ·  freedom ·  commissions  *(init:  Jun · -com ·  composed ·  Jian · ,y)*

**Top keys:**

-  – Go! Go! Here We Go! Rock⟪ Lee⟫/Oton
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  211 October / November 2009⏎⏎Exp⟪elled⟫ from its
-  series on game writing on Wednesday, yet Chuck Wend⟪ig⟫ has a
-  take si and what dosage?⏎⏎I have really long⟪ cycles⟫ at the
- . He's obnoxious and trying to build a⟪ team⟫ that is
-  will no doubt benefit those readers dealing with the problem⟪ abroad⟫.⏎⏎Related

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to mourn Donald Sterling's departure from the⟦ NBA⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.64, h7)
-  about taking over the counter items to boost⟦ fertility⟧  →   over the counter items to boost⟪ fertility⟫.⏎⏎  (0.39, h7)
- . of rice is Rs. 572⟦.⟧  →  Aptitude - All⟪igation⟫ Or  (0.68, h7)
-  IS tied to the series and is about⟦ Rock⟧  →  ! Here We Go! Rock⟪ Lee⟫/O  (0.30, h7)
-  does binary options brokers make money⏎⏎Instant⟦ payments⟧  →   options brokers make money⏎⏎Instant⟪ payments⟫⏎⏎  (0.75, h7)
- , however, can cause serious complexes in⟦ males⟧  →  ⏎⏎types of gynecom⟪ast⟫ia  (0.43, h7)

#### L4 kv3 c123 (head h7) — work 0.026, rate 0.368 | cos(k, init)=0.35, cos(q, init)=0.87, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`:  The · The · >The · nThe ·  the · \tthe · \tThe ·  THE  *(init: )'],\n ·  )),\n · ))),\n · ()))) · ())))\n)*
- `key S_z`: tbody ·  an ·  a ·  An ·  A · In · There ·  In  *(init: tbody · .getPage · =logging · @test · _solver)*
- `key R`:  saying ·  really ·  humble · oretical · lessly ·  he ·  pretty ·  term  *(init:  themselves · ели · ji · acas · inde)*
- `key R_z`:  pretty ·  really ·  saying ·  humble ·  fairly ·  says ·  truly · lessly  *(init: ji · ели ·  themselves · _prom · verbosity)*
- `query S`:  ubiquitous ·  towering ·  flagship ·  mysterious ·  spacious ·  soon ·  helping ·  greatly  *(init:  soon ·  helping ·  spacious ·  growing ·  cozy)*
- `query S_z`:  bloody ·  worldly ·  flagship ·  greatly ·  omnip ·  cozy ·  ubiquitous · hover  *(init:  bursting ·  Gorgeous · ’s ·  cozy ·  uplifting)*
- `query R`:  effectively ·  something · -based ·  literally ·  somewhere ·  truly ·  when ·  with  *(init:  something · -based ·  truly ·  stories · -rich)*
- `query R_z`:  literally ·  effectively · -based ·  something ·  truly ·  made ·  somewhere ·  when  *(init:  something · -based ·  truly ·  genuinely · -rich)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Powerd by University at Albany, SUN⟦Y⟧  →  ⟪201⟫5  (0.59, h6)
-  behind a smokestack in Kansas City.⏎⟦Photo⟧  →  ⟪New⟫ Research  (0.55, h7)
-  does binary options brokers make money⏎⏎Instant⟦ payments⟧  →  ⟪Gain⟫ up  (0.66, h6)
-  unpredictability; so, just how can⟦ we⟧  →  ⟪Have⟫ you  (0.61, h7)
-  billion worth of US goods, including.⟦ Forex⟧  →  ⟪﻿⟫Us  (0.50, h7)
- 4 is such a compelling show⏎⏎Let⟦ me⟧  →  ⟪Sunday⟫,  (0.55, h7)

#### L4 kv3 c20 (head h7) — work 0.021, rate 0.455 | cos(k, init)=0.57, cos(q, init)=0.59, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`:  Contents · _RESULTS ·  Strategies ·  🙂\n\n · REEN · .chdir ·  Insights · .]\n\n  *(init: .argv · ní · .chdir · _EOF · φ)*
- `key S_z`: _RESULTS · REFERENCE · REEN ·  Contents · ADDING · ือ · .chdir ·  BELOW  *(init: .argv · .chdir · ní ·  artículo · ",[)*
- `key R`: -summary ·  Publication ·  Case · tempt · she ·  Dissertation ·  zie ·  spoiler  *(init: SELF ·  URL · duc ·  her ·  abbrev)*
- `key R_z`:  Publication · -summary ·  insider ·  zie ·  Spy · tempt ·  conspir ·  publication  *(init:  URL ·  URLs · SELF · -url ·  below)*
- `query S`: PageIndex · _fig ·  eclectic · Acknowled ·  Finally · .\n\n\n\n\n\n\n\n\n\n · obook ·  Supplements  *(init: ("""\n ·  ?>\n · inecraft · communications · ?>\n\n)*
- `query S_z`: PageIndex · elves · Acknowled · -------------------------------------------------------------------------------- · _fig · Continue · obook · aways  *(init: ("""\n · communications · inecraft · (unittest ·  ?>\n)*
- `query R`: zung · panels · unct · azines ·  solution ·  revealing · onto ·  Solution  *(init: iminal · \\- · 409 · ictim · )._)*
- `query R_z`: panels ·  revealing ·  Apple · unct ·  solution · azines ·  panels ·  firmly  *(init: iminal · 409 · \\- ·  Which ·  Kate)*

**Top keys:**

-  These problems, which are beyond the scope of this⟪ guide⟫, include
-  click, seems too facile to be useful. Mash⟪able⟫ last week
-  Pfeiffer’s text are sections added by the⟪ editor⟫ to define
- 's responses called out in each section of the⟪ article⟫. I
-  -- Martell Brothers Studios, LLC is pleased to⟪ announce⟫ the launch
-  13(3), 520.⏎⏎To the⟪ Editor⟫: Gupta
-  on the QB Inquirer, we will be telling⟪ you⟫ of it
- ?⏎⏎Five things business owners need to know about valuation⟪⏎⏎⟫Read time

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 15 '13 at 12:42⟦⏎⟧  →  .⏎⏎share¦improve this⟪ answer⟫⏎  (0.38, h6)
-  Fisher of IMST Corp., Houston,⟦ to⟧  →   IMST Corp., Houston,⟪ to⟫ see  (0.45, h7)
-  profitability, future outlook and asset mix.⏎⏎⟦3⟧  →   is worth.⏎⏎Here are five⟪ things⟫ you  (0.21, h7)
- , after the Dutch government gave.A brief⟦ guide⟧  →   the Dutch government gave.A brief⟪ guide⟫ to  (0.78, h7)
-  a VPN connection.⏎⏎share¦improve⟦ this⟧  →  .)⏎⏎share¦improve this⟪ answer⟫⏎⏎  (0.14, h6)
-  found at⏎⏎About Martell Brothers Studios⟦⏎⟧  →   information can be found at⏎⏎⟪About⟫ Mart  (0.41, h7)

#### L4 kv3 c31 (head h7) — work 0.014, rate 0.502 | cos(k, init)=0.58, cos(q, init)=0.62, cos(k, q)=+0.51

**Lens reads (trained; init in parentheses):**

- `key S`: (employee ·  fishermen ·  attacking ·  slaughtered ·  homosexual · attacks ·  attacked ·  sailors  *(init:  scrimmage · _teams ·  bowling ·  ski · _moves)*
- `key S_z`: _exports · .getText · _calls ·  adultery · _CALL · isky · .fake · .tokenize  *(init:  scrimmage ·  bowling ·  SPORT ·  football ·  rugby)*
- `key R`: Their · their ·  parade ·  Simulator · .train · imore · (side ·  themselves  *(init:  clubs ·  training · phalt ·  forfe ·  gol)*
- `key R_z`:  parade ·  repertoire · .train · (side ·  TESTING ·  \\( ·  singles ·  (.  *(init:  clubs ·  coach ·  gol ·  AFL ·  coaches)*
- `query S`:  pige ·  cock ·  ejac ·  Abel · (tp ·  lance ·  Cock ·  cocks  *(init:  captains ·  crews ·  Running · truck ·  Cowboys)*
- `query S_z`:  ejac ·  pige · .commands ·  lance ·  MMA ·  Abel ·  cock ·  cocks  *(init:  captains ·  Running · _play · truck ·  crews)*
- `query R`: lesi · hythm ·  tune ·  notice · {' · kö ·  ['# · irection  *(init: sequences · yclic ·  crews ·  captain ·  opponents)*
- `query R_z`:  Wagner ·  tune · lesi ·  notice ·  cock · hythm ·  noticed · employees  *(init: sequences ·  captain ·  opponents ·  crews · yclic)*

**Top keys:**

-  or the time be brought women to the Clippers'⟪ players⟫' showers
-  Vigorous activity, e.g. significant amounts of⟪ sport⟫ or stren
-  elaborate detail in the kama sutras and prostitution⟪ was⟫ a form
-  blamed the team's poor start on everything from the⟪ pitching⟫ staff to
-  the dominant structure and controls verbal functions such as speaking⟪,⟫ writing,
-  is related to me?⏎⏎⏎⏎⏎⏎A and B are two⟪ taps⟫ which can
-  the less impact each element of the business has.⟪ Sports⟫, shooters
-  night during a feature on the Canadian under-18⟪ hockey⟫ team that

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ama sutras and prostitution was a form⟦ of⟧  →   kama sutras and prostitution⟪ was⟫ a  (0.37, h7)
- izing hormone) Which are both necessary to⟦ release⟧  →  ) followed by LH (L⟪ute⟫in  (0.17, h7)
-  errors committed and first in unearned runs⟦ allowed⟧  →   and first in unearned runs⟪ allowed⟫.  (0.27, h6)
-  taps which can fill a tank individually in⟦ ⟧  →  ?⏎⏎⏎⏎⏎⏎A and B are two⟪ taps⟫ which  (0.74, h7)
-  of being wrong, since hockey is played⟦ on⟧  →  ant of being wrong, since⟪ hockey⟫ is  (0.32, h6)
- ; it's about who plays hard and⟦ applies⟧  →  The award is not about who⟪ played⟫ the  (0.20, h6)

### L4 kv4

#### L4 kv4 c119 (head h8) — work 0.032, rate 0.542 | cos(k, init)=-0.07, cos(q, init)=0.38, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  astounding ·  commonplace ·  ironically ·  understandably ·  ostensibly ·  extraordinarily ·  Ironically ·  onstage  *(init: !\n\n\n\n · ouv · ()},\n ·  😉\n\n · ков)*
- `key S_z`: pathname ·  astounding ·  commonplace ·  notwithstanding · utschen ·  libertine ·  acquainted · ının  *(init: choices ·  urg · Bug · enthal · ro)*
- `key R`: inki · overe · \u200b · \xa0 · quin ·  harbour ·  \xa0 ·     *(init: oth · Stopping · azel · me · uts)*
- `key R_z`:  xo · 任 · ► ·  Gus · inki · \u200b · quin ·     *(init:  hur · Stopping · Related ·  frankly ·  Louise)*
- `query S`:  astonishing ·  kinda ·  supposedly ·  basically ·  stupid ·  intention ·  obtains ·  arguably  *(init:  über ·  flurry ·  emerge ·  neuro ·  angst)*
- `query S_z`:  astonishing ·  continual ·  kinda · just ·  obtains ·  supposedly ·  basically ·  itself  *(init:  über ·  embar ·  ohne ·  Unc ·  indulge)*
- `query R`:  mort · ely · ously · istically · -long · isse ·  and ·  basically  *(init: iki · ôle · uis · ice · lessly)*
- `query R_z`:  mort · ely · ously ·  a · istically ·  literally ·  af ·  basically  *(init:  as · iki ·  rides · Client ·  when)*

**Top keys:**

- While it's true that both the starting rotation and⟪ bullpen⟫ have struggled
-  heights beyond imagination. Tru Def and Trevoy⟪ Pointer⟫ have put
- ain and Chang kick-started the show with h⟪azaar⟫ enthu
- 3⏎⏎Gandhi, the patron saint of⟪ misogyn⟫ists⏎⏎
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
-  come to talk about the passive generation of income through⟪ cryptocurrencies⟫, and
- 1269⏎⏎DFS Scalability: namenode⟪ throughput⟫ impacted be
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  it's like one big, ongoing Out⟦lander⟧  →   like one big, ongoing Out⟪lander⟫ movie  (1.00, h8)
- . There's a difference between being kid⟦ tolerant⟧  →  's a difference between being kid⟪ tolerant⟫ and  (1.00, h8)
-  Haitian or the Artibon⟦ite⟧  →   or the Artibon⟪ite⟫   (1.00, h8)
-  the counter items to boost fertility.⏎⏎   ⟦ So⟧  →  S⟪oya⟫ Iso  (0.80, h8)
- ism and psychotherapy⏎⏎Four Noble Truth⟦s⟧  →   psychotherapy⏎⏎Four Noble Truth⟪s⟫⏎  (0.91, h8)
-  belly, which can make a feminine contour⟦.⟧  →   which can make a feminine contour⟪.⟫ Code  (0.97, h8)

#### L4 kv4 c28 (head h9) — work 0.024, rate 0.440 | cos(k, init)=0.55, cos(q, init)=0.66, cos(k, q)=+0.32

**Lens reads (trained; init in parentheses):**

- `key S`:  WT · -prop ·  eds ·  TW · (opt ·  blunt · Extern ·  Prof  *(init: Rec ·  Pr · Pr · \tC ·  Sc)*
- `key S_z`:  WT · Const · Extern · (opt · .Ret ·  Imp · Sem · .req  *(init: Rec ·  Pr ·  Let ·  Sc ·  P)*
- `key R`: ember · bild · board · boards · eter · stant · -board ·  board  *(init: est · iter · eder · em · tr)*
- `key R_z`: /m · stant · -type · -of · -d ·  Indian · bild ·  mid  *(init: eder · tr · ining ·  dumb · col)*
- `query S`:  continual ·  PvP ·  chron ·  cleanly ·  murky ·  street ·  looming ·  ritual  *(init:  chaos ·  supposedly ·  freaking ·  vastly ·  eer)*
- `query S_z`:  continual ·  PvP ·  cleanly · ´s ·  stray ·  chron ·  ingress ·  staunch  *(init:  anyways ·  supposedly ·  eer ·  chaos ·  freaking)*
- `query R`:  and ·  term · -h ·  terms · ti ·  agent · ony ·  from  *(init:  entirely ·  terms ·  when · ...\n\n · omic)*
- `query R_z`:  and · -h · What · -and ·  tomb ·  from ·  term · Remember  *(init:  entirely ·  what ·  when ·  it ·  terms)*

**Top keys:**

-  Albany, SUNY⏎Site Menu ▼⏎⏎⟪Cr⟫imes Against
-  trash, rubbish, refuse and hockey excrement.⏎⏎⟪Le⟫afl
- els⏎⏎Key Concepts⏎Three marks of existence⏎⟪Sk⟫andha
-  LLC is pleased to announce the launch of their ⟪Ind⟫iegogo
- FI 211 Oct / Nov 2009⏎⏎⟪Pin⟫ It⏎⏎
- . We ⏎      will be telling you of the⟪ LET⟫ command.
- -Nine Medical Causes of “Schizophrenia”⏎⏎⟪Ex⟫cerpted
-  no one can change unless specific conditions are met.⏎⏎⟪Bl⟫ah,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.85, h9)
-  resolving power of conventional methods such as pul⟦sed⟧  →  ⟪⏎⏎⟫Volume  (0.51, h9)
-  FSH (Follicle-st⟦im⟧  →  ⟪S⟫oya  (0.54, h9)
-  al and social consequences. CHAPTER 20⟦ EM⟧  →  ⟪Gain⟫ up  (0.66, h9)
- , the inner surface of the skull contains⟦ rib⟧  →  ⟪Brain⟫ Injury  (0.56, h9)
- ently false claim that Canadians owe their “⟦lib⟧  →  ⟪Canadian⟫ high  (0.59, h9)

#### L4 kv4 c106 (head h9) — work 0.018, rate 0.503 | cos(k, init)=0.07, cos(q, init)=0.28, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  maybe ·  always ·  hopefully ·  greatly ·  really ·  almost ·  everyone · maybe  *(init: Ch ·  Sc ·  f ·  Ch · \tC)*
- `key S_z`:  always ·  bring ·  brings ·  greatly ·  ^^ ·  anyways ·  gladly ·  here  *(init: Ch ·  B ·  P ·  s ·  C)*
- `key R`:  —\n\n · OTS · eo ·  said · ETA · .So · ijkl · redo  *(init: iter · erg · em · est · cem)*
- `key R_z`: .So ·  jedoch ·  happens · .But ·  said ·  says · think ·  thinks  *(init: iter · erg · tr ·  dumb · cur)*
- `query S`:  quite ·  hopefully ·  seemed ·  probably ·  thankfully ·  perhaps ·  nowadays ·  bliss  *(init:  freaking ·  eer ·  supposedly ·  oddly ·  drastically)*
- `query S_z`:  quite ·  Quite ·  so ·  however ·  seemed ·  thankfully ·  frankly ·  elsewhere  *(init:  eer ·  freaking ·  seemingly · -ish ·  anyways)*
- `query R`: :\n\n ·  perhaps ·  they ·  here ·  along · :\n ·  their · .\n\n  *(init:  afterward ·  —\n\n ·  sat ·  Thom · \xa0\n)*
- `query R_z`: :\n\n ·  perhaps ·  along ·  quite ·  the ·  rather ·  all ·  it  *(init:  Thom ·  sat · ....\n\n · .....\n\n ·  afterward)*

**Top keys:**

-  can we predict what exactly is inherently unpredictable?⏎⏎Often⟪ times⟫ a transit
- ivers down their spines. They ⏎      hope⟪ that⟫ one day
-  good source of local, wild-caught fish.⟪ While⟫ fish farming
-  your opinion and that of others. This helps you⟪ to⟫ take suggestions
-  year, the Kansas weather just isn't dependable.⟪ So⟫ since she
-  in infrastructure came an influx of people. This lead⟪ to⟫ increase labor
-  such as stress, posture, and exercise may help⟪ to⟫ prevent headaches
-  to sing. But its way more than that too⟪.⏎⏎⟫Take last

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and that of others. This helps you⟦ to⟧  →   of others. This helps you⟪ to⟫ take  (0.99, h8)
-  predict what exactly is inherently unpredictable?⏎⏎Often⟦ times⟧  →   exactly is inherently unpredictable?⏎⏎Often⟪ times⟫ a  (0.99, h8)
-  later would be more mature. I hope⟦ that⟧  →   be more mature. I hope⟪ that⟫'s  (1.00, h8)
-  no Cinderella” by a long shot⟦.⏎⏎⟧  →  ella” by a long shot⟪.⏎⏎⟫2  (0.98, h8)
-  not going to get any better anytime soon⟦.⏎⏎⟧  →   to get any better anytime soon⟪.⏎⏎⟫V  (0.56, h8)
-  programs and government intervention. My experience tells⟦ me⟧  →   government intervention. My experience tells⟪ me⟫ that  (0.99, h8)

#### L4 kv4 c87 (head h8) — work 0.016, rate 0.465 | cos(k, init)=0.61, cos(q, init)=0.42, cos(k, q)=+0.58

**Lens reads (trained; init in parentheses):**

- `key S`:  Z ·  z · \tB · \tb · \tP · \td · \tm · (w  *(init:  Sim ·  pro ·  po ·  st · (st)*
- `key S_z`:  Z ·  z · \td ·  Add · Z · \tP ·  m ·  CH  *(init:  pro ·  Sim ·  sim · _st ·  st)*
- `key R`: oh · em · ich · odi · il · ap · op · atro  *(init: erial · od · venues · asil · odi)*
- `key R_z`: em · it · oh ·  facilit · ifies · ining · op · -score  *(init: erial ·  forefront ·  Allocate · -score · op)*
- `query S`: "}\n\n · }")\n\n ·  })\n\n\n · "},\n · )"},\n · """\r\n\r\n · ")))\n · "]]\n  *(init: )])\n\n · "}\n\n · })\r\n\r\n · ()))\n\n ·  })\n\n\n)*
- `query S_z`: "}\n\n · }")\n\n · "},\n · ]," · "]\n · ز · " ·  <![  *(init: ?\n\n · ında · \n\n · .\n\n · ,’’)*
- `query R`: udu ·  same · aways · same · anine · asil · ICH · anas  *(init:  vign · SETS · otron · ilon · preload)*
- `query R_z`:  same · same · aways · asil · xFC · udu · ------------------------------------------------------------------------------------------------ · DH  *(init: nu ·  vign · psi · SETS ·  Pur)*

**Top keys:**

-       could conclude, that maybe he just didn't⟪ EN⟫JOY
- .⏎⏎      If we implement the above proposal, both⟪ add⟫StoredBlock
- ¦improve this answer⏎Backtesting and Back⟪C⟫asting are
- oted this answer, but agree don't forward all⟪ R⟫DP traffic
- rgmp.. OMG WTF WAS UP WITH ALL THE⟪ CON⟫TESTANTS
- 200mg, it's meant to be a natural⟪ cl⟫omid but
-  TV unit - the LACK.⏎⏎I measured my⟪ el⟫bo height
-  follow the below steps.⏎⏎You can use PHP_⟪Im⟫ap library

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  welcome message at the top of this page⟦.⟧  →   at the top of this page⟪.⟫ I  (0.99, h8)
-  get massive with cellulite are the previous⟦.⟧  →   with cellulite are the previous⟪.⟫ They  (0.96, h8)
- "...and your point being? Just glimps⟦ing⟧  →   your point being? Just glimps⟪ing⟫ over  (0.87, h8)
-  0 1 4 Each location⟦ features⟧  →   1 4 Each location⟪ features⟫ a  (1.00, h8)
-  ⏎      command from the epitimy⟦ of⟧  →   command from the epitimy⟪ of⟫ H  (0.96, h8)
- -5/8” when fully extended⟦.⏎⏎⟧  →  /8” when fully extended⟪.⏎⏎⟫IKE  (0.96, h8)

### L4 kv5

#### L4 kv5 c127 (head h10) — work 0.033, rate 0.343 | cos(k, init)=0.03, cos(q, init)=0.05, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`:  The · The · \tthe · >The ·  THE · \tThe ·  the · nThe  *(init:  allowances ·  allowance · 体 ·  dinero · BW)*
- `key S_z`: tbody ·  a ·  an ·  A ·  This · In · It ·  An  *(init:  dinero ·  allowances · excerpt ·  allowance · 体)*
- `key R`: oretical · ARAM ·  saying · opr ·  slightest ·  term ·  contrary ·  humble  *(init:  yourselves ·  yourself · itled ·  originals ·  Film)*
- `key R_z`:  saying ·  humble · ))) ·  pretty ·  ""\r\n · "])\r\n ·  literally · ])\r\n  *(init:  Film ·  bona ·  cinematic ·  pinch · Film)*
- `query S`:  recently ·  blind ·  endlessly ·  vastly ·  temporarily ·  desperately ·  blindly ·  brilliant  *(init: MAP ·  Map · Map ·  Adding · \tevent)*
- `query S_z`:  blind ·  temporarily ·  lust ·  blindly ·  Dubai ·  shed ·  endlessly ·  desperately  *(init:  PURPOSE · Map ·  Map · ） ·  occup)*
- `query R`:  which ·  and ·  effectively ·  home ·  underwater ·  while ·  the ·  commissions  *(init: fully ·  som · `t ·  t ·  differently)*
- `query R_z`:  which ·  the ·  effectively ·  and ·  home ·  while ·  underwater ·  that  *(init:  som ·  t · `t ·  differently ·  realism)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.67, h11)
-  does binary options brokers make money⏎⏎Instant⟦ payments⟧  →  ⟪Gain⟫ up  (0.71, h11)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.54, h11)
-  wiki⏎Add New Page⏎⏎Ad blocker⟦ interference⟧  →  ⟪Arm⟫chair  (0.73, h10)
- ynamics and control of proteostasis⏎⏎⟦Each⟧  →  ⟪•⟫ E  (0.53, h10)
-  police because we want safety and justice.⟦ This⟧  →  ⟪Why⟫ “  (0.28, h10)

#### L4 kv5 c8 (head h10) — work 0.031, rate 0.612 | cos(k, init)=0.22, cos(q, init)=0.53, cos(k, q)=+0.19

**Lens reads (trained; init in parentheses):**

- `key S`: .transactions · Stmt ·  Committees · ("""\n · (){\n\n ·  Essays ·  vm · vocab  *(init:  crater · Tasks ·  contracts ·  spell ·  spells)*
- `key S_z`: Stmt · .Dialog · (){\n\n · WindowSize · (){\n · .transactions · ',{\n · AllWindows  *(init:  crater ·  Titles ·  looph ·  breaches ·  spells)*
- `key R`:  from ·  by ·  instead · :\n\n ·  on ·  the ·  each ·  that  *(init: aux ·  Xunit · linger · less ·  accept)*
- `key R_z`:  from ·  by ·  that ·  instead ·  on ·  when ·  the ·  each  *(init:  accept · asury ·  Xunit ·  Depth ·  cereal)*
- `query S`:  freaking ·  scary ·  crappy ·  hopefully ·  bloody ·  bleak ·  glorious ·  weird  *(init:  intestinal ·  slow ·  Slow ·  parsing ·  synaptic)*
- `query S_z`:  freaking ·  bloody ·  staunch ·  fortunate ·  busy ·  kept ·  bringing ·  hugely  *(init:  intestinal ·  synaptic ·  Slow · .credit ·  slow)*
- `query R`: .it ·  livelihood ·  record ·  smooth ·  humanity ·  financially ·  business ·  survival  *(init:  innoc ·  {}: ·  ears ·  entity ·  Rookie)*
- `query R_z`:  livelihood ·  smooth ·  financially · .it ·  humanity ·  purely ·  fundamentally ·  practically  *(init:  innoc ·  {}: ·  ears ·  Rookie ·  Bolt)*

**Top keys:**

- ‘You will be briefed on the functions of your⟪ suit⟫, as
-  guy when he finished. Often you sense that the⟪ judges⟫ commit to
- and is a mess, Ron Wilson is a horrible⟪ coach⟫. The
-  Questions: ⏎⏎1. What is your favorite⟪ book⟫ to movie
-  threat to their security.⏎⏎Military changes⏎⏎The new⟪ agreement⟫ increases the
-  of Uranus is definitely an unexpected change in your⟪ job⟫, such
-  suggested the feasibility of an Binary trading brokers in usa⟪ vaccine⟫, but
-  saw over 500 million customers of the Marriot⟪ hotels⟫ exposed.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  with the world involves multiple battles. Each⟦ battle⟧  →   world involves multiple battles. Each⟪ battle⟫ uses  (0.79, h10)
-  start my day with a cuppa.⟦ Green⟧  →  . Long.⏎I am a⟪ tea⟫ lover  (0.49, h11)
-  build 30 in Atlanta and only two⟦ in⟧  →   you can easily develop 30⟪ stores⟫ somewhere  (0.64, h11)
-  me?⏎⏎⏎⏎⏎⏎A and B are two taps⟦ which⟧  →  ?⏎⏎⏎⏎⏎⏎A and B are two⟪ taps⟫ which  (0.95, h11)
- 'm a 60% disabled vet myself⟦.⟧  →  'm a 60% disabled⟪ vet⟫ myself  (0.24, h10)
-  a massive lay off and you are given⟦ another⟧  →   definitely an unexpected change in your⟪ job⟫,  (0.32, h11)

#### L4 kv5 c101 (head h11) — work 0.019, rate 0.605 | cos(k, init)=0.68, cos(q, init)=0.62, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`:  suggestions ·  inventions ·  glance ·  evolving ·  evolve ·  proposals ·  patches ·  argues  *(init:  believed ·  worldwide ·  researchers ·  suddenly ·  priceless)*
- `key S_z`: shoot · urer · andles ·  swallow ·  adventurer ·  translated ·  dbname · lections  *(init:  conceivable ·  believed ·  portray ·  suddenly ·  weakening)*
- `key R`:  from ·  and · -based · , ·  for · : · -by ·  based  *(init: ück ·  yourself ·  herself · ically ·  being)*
- `key R_z`:  from · -based ·  and · , ·  for ·  that ·  based ·  in  *(init: ück ·  being ·  ]\n\n ·  responsible ·  Astr)*
- `query S`:  fake ·  secretly ·  temporarily ·  psychologically ·  oddly ·  audio ·  Arctic ·  intestinal  *(init:  alerts ·  clues ·  hostage ·  celebrities ·  stunt)*
- `query S_z`:  secretly ·  Cheney ·  fake · IRTH ·  MISSING ·  pimp ·  temporarily ·  hostage  *(init:  alerts ·  hostage ·  stunt ·  clues ·  purported)*
- `query R`:  score ·  person ·  crews ·  user · imens ·  participants ·  users ·  scores  *(init:  physical ·  picture ·  score ·  physically · tor)*
- `query R_z`:  person ·  score ·  crews · =pos · -person ·  nickel ·  users ·  scores  *(init:  physical ·  picture ·  score · ophys ·  physically)*

**Top keys:**

- Buddhism and psychotherapy⏎⏎Four Noble⟪ Truth⟫s⏎
-  police represent.⏎⏎The people who cry, “Def⟪und⟫ the police
-  patient gradually progresses toward dementia and paralysis.⏎⏎Pell⟪agra⟫: A
-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  considered in the 18th century by John Mich⟪ell⟫ and Pierre
-  series on game writing on Wednesday, yet Chuck Wend⟪ig⟫ has a
-  sets orchids apart from lilies is their lab⟪ell⟫um,
-  governments, is in the midst of a data re⟪naissance⟫. For

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  18th century by John Michell⟦ and⟧  →  18th century by John Mich⟪ell⟫ and  (0.72, h11)
- .⏎⏎Pellagra: A disease caused⟦ by⟧  →   dementia and paralysis.⏎⏎Pell⟪agra⟫:  (0.83, h11)
- therapy⏎⏎Four Noble Truths⏎N⟦oble⟧  →   psychotherapy⏎⏎Four Noble Truth⟪s⟫⏎  (0.38, h11)
-  Each battle uses a particular US legal rationale⟦,⟧  →   battle uses a particular US legal⟪ rationale⟫,  (0.77, h11)
-  is their labellum, or lip⟦,⟧  →   from lilies is their lab⟪ell⟫um  (0.71, h11)
-  professional site⏎⏎Please enter a legal issue⟦ and⟧  →   site⏎⏎Please enter a legal⟪ issue⟫ and  (0.91, h11)

#### L4 kv5 c93 (head h10) — work 0.015, rate 0.484 | cos(k, init)=0.17, cos(q, init)=0.30, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`:  woman ·  Helping ·  attractive ·  Fight ·  protects · battle ·  eds ·  helping  *(init: '):\r\n · ']}\n · ())\r\n\r\n · })\n\n\n · '}\n)*
- `key S_z`: battle ·  Fight · Photo · .Full ·  bon ·  HOUSE ·  PIPE ·  Thick  *(init: ():\r\n · ():\n · 978 · >:: · (){\n)*
- `key R`: \\\n · son · arm · \xa0\n ·  \\\n · ippi · ¦\n ·  \\\r\n  *(init: : · colon · :]\n\n · .le · uno)*
- `key R_z`: \\\n · /s · ¦\n · /h · son · arm ·  with ·  Updated  *(init: : · colon · :]\n\n · .le · :green)*
- `query S`:  Tibet ·  patriotism ·  thankfully ·  frivol ·  looming ·  Populate ·  understandably ·  ironically  *(init:  Vegan · 权限 ·  Goal ·  noble ·  Device)*
- `query S_z`:  frivol ·  Tibet ·  ethnicity ·  Populate ·  cortisol ·  welt ·  patriotism ·  Tinder  *(init: 权限 · Visitor ·  Goal ·  honorable ·  Vegan)*
- `query R`: ue ·  Organization · Organization · ere · aut ·  Sant ·  IM ·  Organizations  *(init: : · :n · UST · ARS ·  analyzed)*
- `query R_z`:  IM · Organization ·  Sant ·  Organization ·  bu ·  på · ropic ·  Organizations  *(init: :n · : ·  analyzed · :m ·  Requirements)*

**Top keys:**

-  LLC is pleased to announce the launch of their ⟪Ind⟫iegogo
-  Paper FIN 571 Guillermo Furniture Store Concepts Paper⟪ Son⟫ora,
- Y⏎Site Menu ▼⏎⏎Crimes Against⟪ Tour⟫ists⏎⏎
- Find a Lawyer⏎⏎More Options⏎⏎Donald Sterling,⟪ Free⟫ Speech,
- FI 211 October / November 2009⏎⏎⟪Exp⟫elled from
- 2006⏎⏎Twenty-Nine Medical Causes of “⟪Sch⟫izophrenia
- ⏎⏎Shiritsu Ebisu Chuugaku –⟪ Go⟫! Go
- orneys for Car Accidents⏎⏎Brain Injury Lawyers⏎⏎⟪Car⟫ accidents are

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  hence the similar title.smoke⏎⏎Pred⟦ator⟧  →  Pred⟪ator⟫ of  (0.44, h10)
-  it below.⏎⏎  • Soya Iso⟦fl⟧  →  Soya Iso⟪fl⟫av  (0.18, h10)
- ⏎⏎Find a Lawyer⏎⏎More Options⏎⏎⟦Donald⟧  →   a Lawyer⏎⏎More Options⏎⏎⟪Donald⟫ Sterling  (0.58, h10)
-  similar but nonidentical clones.⏎⏎G⟦upt⟧  →   nonidentical clones.⏎⏎G⟪upt⟫a  (0.29, h10)
- ⏎    5020 Bergen⏎⏎pro⟦te⟧  →   5020 Bergen⏎⏎pro⟪te⟫ome  (0.55, h10)
- only $10⏎Minimum option price⏎⏎⟦How⟧  →  ⟪Gain⟫ up  (0.42, h10)

### L4 kv6

#### L4 kv6 c76 (head h12) — work 0.073, rate 0.555 | cos(k, init)=0.42, cos(q, init)=0.30, cos(k, q)=+0.41

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  loosely ·  ironically ·  mainly ·  sparkle ·  originates ·  probably ·  principally  *(init:  universal · would · Yu ·  ups · universal)*
- `key S_z`:  btw ·  loosely ·  dope · -haired ·  unc ·  nutshell · 传 ·              \n  *(init:  would · would · uat · .util · uu)*
- `key R`:   \n ·  ¦\n · lä ·  \n · erot ·    \n · ember ·  "(  *(init: prung · prite · ensa · ify · ped)*
- `key R_z`:   \n · .*( ·  ¦\n ·    \n · ¦\n · )))\n · pod ·         \n  *(init: prung ·  minimize · ped · ping ·  considering)*
- `query S`:  sparkle ·  kinda ·  principally ·  basically ·  inside ·  hype ·  essence ·  mainly  *(init:  upfront ·  UW ·  wil ·  ups · _u)*
- `query S_z`:  inside ·  sparkle ·  kinda ·  principally ·  peculiar ·  waged ·  widen ·  hoped  *(init: vw ·  UW ·  uw ·  wil ·  ups)*
- `query R`: \n\n · \n ·  bearing · -box · Figure · -type ·  - · ...\n\n  *(init: s · ties · ped · prung · ping)*
- `query R_z`: \n\n · \n · Figure ·  bearing · -type ·  - · -box · /s  *(init: ped · ping · ties · prung ·  yo)*

**Top keys:**

-  Peak⏎⏎The Problem of Crimes Against Tourists⏎⏎⟪This⟫ guide addresses
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
-  apply to you and calculate:⏎⏎*You must have⟪ javascript⟫ enabled on
- 211 Oct / Nov 2009⏎⏎Pin It⟪⏎⏎⟫FRFI
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
-  Pfeiffer, Ph.D., M.D.⏎⟪Our⟫ grateful acknowledgement
-  the point when your rooftop is so exhausted and you⟪ donor⟫ have the
-  Paper FIN 571 Guillermo Furniture Store Concepts Paper⟪ Son⟫ora,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.90, h13)
- 0⏎up to 92%⏎Minimum⟦ deposit⟧  →  ⟪Gain⟫ up  (0.76, h13)
- Salivary Stones⏎⏎Salivary⟦ stones⟧  →  ⟪Select⟫ Page  (0.74, h13)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.86, h13)
- hism and psychotherapy⏎⏎Four Noble⟦ Truth⟧  →  ⟪Psych⟫ology  (0.59, h13)
-  care, but no warranty, express or⟦ implied⟧  →  ⟪Learn⟫ About  (0.69, h13)

#### L4 kv6 c90 (head h13) — work 0.044, rate 0.465 | cos(k, init)=0.26, cos(q, init)=0.52, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · -The · _the · -the · ,the · \tThe ·  THE · THE  *(init: ']],\n · …the · ensch ·  the · ())))\n)*
- `key S_z`:  which ·  Which · they · thed ·  by · 者 ·  void ·  whereby  *(init:  the · the · -the ·  THE · …the)*
- `key R`: erior ·  overwhelming · ural · lessly ·  affirmative · ttp ·  TAS · etat  *(init: érieur · ис · edly · еб · es)*
- `key R_z`: erior ·  AMS · ypical ·  affirmative · Law ·  DARK ·  TN ·  th  *(init: érieur · lod · ypical · еб ·  evening)*
- `query S`:  brother ·  backing ·  portray ·  casualty ·  basis ·  supporting ·  sympathy ·  policy  *(init:  cutting · 30 ·  Cob ·  pig ·  pot)*
- `query S_z`:  casualty ·  backing · absolute ·  sympathy ·  basis ·  portray ·  supporting ·  brother  *(init:  Bec ·  overtime ·  second · ippo ·  cutting)*
- `query R`: lient ·  studies · en ·  equivalent ·  modern · dart ·  basis ·  to  *(init: \n · -neck · -office · ال · aff)*
- `query R_z`: lient ·  studies ·  to ·  equivalent · flush ·  arises · dart · en  *(init: -neck · -office · _sorted ·  emp ·  chiefs)*

**Top keys:**

-  December, we saw over 500 million customers of⟪ the⟫ Marriot
-  See map.⏎⏎Life cycle[edit]⏎⏎Based on⟪ the⟫ climate in
-  and open data, which brought value and purpose to⟪ the⟫ data—
-  and then it happened". ⏎⏎Two guys from⟪ the⟫ Dallas area
-  binaryoptions brokers org Peters and Ploog on⟪ the⟫ social behavior
-  have not come across a song that IS tied to⟪ the⟫ series and
-  are present in about 1.3% of⟪ the⟫ population though
-  BMI⏎⏎DI Calculator Disclaimer⏎⏎The values provided by⟪ the⟫ Daily Int

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  shi, and in the case of⟦ the⟧  →  atha. In the case of⟪ the⟫ Tibetan  (0.49, h12)
-  empty initially, how much time will both⟦ the⟧  →  , how much time will both⟪ the⟫ taps  (0.57, h12)
-  a Jupiter transit can bring you blessings of⟦ the⟧  →   transit can bring you blessings of⟪ the⟫ items  (0.12, h12)
-  physiology to the gland. Direct treatment of⟦ the⟧  →  .⏎⏎Definitive treatment of⟪ the⟫ stones  (0.20, h12)
-  keeping us awake at night, bubbles to⟦ the⟧  →  ⟪The⟫ City  (0.44, h12)
- ia is a benign hyperplasia of⟦ the⟧  →   a benign hyperplasia of⟪ the⟫ breasts  (0.37, h12)

#### L4 kv6 c100 (head h12) — work 0.037, rate 0.526 | cos(k, init)=0.82, cos(q, init)=0.73, cos(k, q)=+0.75

**Lens reads (trained; init in parentheses):**

- `key S`: _quality ·  Destroy · Environment ·  beautiful · 37 ·  catchy · 591 · 'L  *(init: educated · Neal ·  Realt ·  fairly · -pattern)*
- `key S_z`: _quality · 'L · ancy · _plugin · bound · /upload · arrison · ég  *(init: Neal ·  Realt · respons · educated ·  Nikol)*
- `key R`: aravel · rosse ·  '&' · agos · atel · agh ·  incapac · bounce  *(init: wyn · RICT · amel · rive · icorn)*
- `key R_z`: rosse · aravel ·  incapac · 072 ·  '&' · ень · dq · -blocking  *(init: Sq · .controller ·  terminate · iatrics · RICT)*
- `query S`:  hopefully ·  largely ·  understandably ·  supposedly ·  vastly ·  kinda ·  arguably ·  widely  *(init:  fulfill ·  hopefully ·  mainly ·  readily ·  notion)*
- `query S_z`:  hopefully ·  vaguely ·  accomplish ·  supposedly ·  largely ·  purposely ·  ironically ·  glance  *(init:  fairly ·  purposely ·  readily ·  rather ·  fulfill)*
- `query R`: &amp ·  neighbourhood ·  attend ·  mr · &C ·  &\n · UTO · deg  *(init: ikon · atel · iki ·  aff · zw)*
- `query R_z`:  attend ·  ag ·  mr ·  Reads · \\\n ·  neighbourhood ·  fibre · &amp  *(init:  aff ·  ag · .Term · iki · AG)*

**Top keys:**

-  thrive due to the abundant supply of cheap timber paired⟪ with⟫ relatively cheap
-  Migration', as I don't see how PHP fits⟪ into⟫ the equation
-  were to ever learn about it, it would be⟪ chaos⟫.⏎     
-   • Phone+47 55 58 ⟪44⟫ 23
-  20.⏎⏎Any advice? Would soy balance me⟪ out⟫?⏎no
-  to take military training course⏎⏎With the enthusiastic support⟪ of⟫ the Saskatchewan
-  we include fevers, environmental pains, and drug⟪ reactions⟫, there
-  in terms of ‘potential’, like promising the arrival⟪ of⟫ Christmas and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  slide off like water off a duck's⟦ back⟧  →   like water off a duck's⟪ back⟫.)⏎⏎  (0.63, h12)
-  ally in the region, under the pretext⟦ of⟧  →   the region, under the pretext⟪ of⟫ humanitarian  (0.69, h12)
- . They try to touch everything they possibly⟦ can⟧  →   try to touch everything they possibly⟪ can⟫,  (0.79, h12)
-  of ‘potential’, like promising the arrival⟦ of⟧  →  potential’, like promising the arrival⟪ of⟫ Christmas  (0.68, h12)
- head of the Game award that's given⟦ to⟧  →   the Game award that's given⟪ to⟫ individual  (0.73, h12)
-  unexpecting newbies to trample⟦ over⟧  →  ing newbies to trample⟪ over⟫.⏎  (0.60, h12)

#### L4 kv6 c115 (head h12) — work 0.025, rate 0.492 | cos(k, init)=0.46, cos(q, init)=0.56, cos(k, q)=+0.55

**Lens reads (trained; init in parentheses):**

- `key S`:  uh ·  md · okay ·  However ·  Previously ·  \xad ·  Although · Though  *(init:  resides ·  abound · -The ·  Spain ·  namely)*
- `key S_z`: .EX ·  )\n ·  )\r\n · 】 ·  ¦¦ ·  osp ·  若 ·  BX  *(init: -The ·  namely ·  resides ·  pense ·  theres)*
- `key R`: also ·  currently ·  presently · ами · _perm · perm ·  current · currently  *(init:  to ·  coming · coming · añ · ipt)*
- `key R_z`: _perm · also ·  currently · ами ·  torch ·  YOU · chool · perm  *(init:  to ·  coming ·  that ·  high ·  hearing)*
- `query S`: ")} ·  })\n\n\n · ))))\n\n · ()")\n · })\r\n\r\n · )))\n\n · "}\n\n · ']))\n\n  *(init:  Rodriguez · _SA · ónica · hea · ANTE)*
- `query S_z`: ANTE · ()")\n ·  ^= · .parametrize · )?$ · ")} · 在线 · ):-  *(init: ónica · nonce ·  Rodriguez · -The · Separated)*
- `query R`:  furthermore ·  Aires ·  nonetheless · ',)\n · mium · inha ·  corresponding ·  nevertheless  *(init: ed ·  into · ald ·  again ·  they)*
- `query R_z`:  furthermore ·  nonetheless · ',)\n ·  Aires ·  corresponding ·  hamburger · isors · inha  *(init:  literally ·  again ·  fairly ·  into · ald)*

**Top keys:**

-  been dubbed “the natural Clomid,”⏎   ⟪ As⟫ they work
- ), (3) or (4) above⏎⏎⟪The⟫ daily int
- UUUUU HE ROCKS DA SOCKS!!!⏎⏎⟪But⟫ i watched
-  etymology of śamatha and shiney:⏎⏎⟪The⟫ Tibetan term
- .⏎⏎Q: So where do you see growth happening⟪?⏎⏎⏎⟫Q:
-  they may behave as invasive species and spread disease.”⟪ While⟫ the fear
- ist'. Besides what does it matter to you?"⏎⟪The⟫ man chuckled
-  Otona wa Wakatte Kurenai⏎⏎⟪As⟫ it’s

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of the data structure that it protects.⟦ The⟧  →   one of these data structures.⟪ The⟫ individual  (0.31, h12)
- inizing hormone) Which are both necessary⟦ to⟧  →   hormone) Which are both necessary⟪ to⟫ release  (0.67, h12)
-  but separate and live independently after that.⟦ These⟧  →   particular plant they are on.⟪ These⟫ cater  (0.41, h12)
-  bruised by striking the cranium.⟦ The⟧  →   by striking the cranium.⟪ The⟫ injury  (0.14, h12)
-  a height of 35-5/⟦8⟧  →   of 35-5/⟪8⟫”  (0.74, h12)
-  $1.5 billion dollar franchise.⟦ The⟧  →   Force and Call of Duty.⟪ The⟫ two  (0.24, h12)

### L4 kv7

#### L4 kv7 c12 (head h15) — work 0.035, rate 0.530 | cos(k, init)=0.18, cos(q, init)=0.37, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  seemed ·  mainly ·  originates ·  basically ·  existed ·  noted ·  Basically ·  preferably  *(init:  tc · comments · )<< · .Standard · Addr)*
- `key S_z`:  migrate ·  btw ·  thanking ·  disappears ·  originates ·  thank ·  seemed ·  stepped  *(init: comments ·  ...) ·  :-) · .simple · ...</)*
- `key R`: tres ·  said · bios ·  general · ään ·  recent ·  TAS · lemen  *(init:  she · she · .\n\n ·  Guys · ouver)*
- `key R_z`: tres ·  said ·  devoted ·  Cartesian ·  Tropical · Increasing ·  TAS ·  Stewart  *(init: .\n\n ·  Person · _people ·  Looking ·  looks)*
- `query S`:  THIS ·  SMALL ·  kind ·  WHAT ·  tonight ·  helping ·  astonishing ·  startling  *(init:  {}: · (). ·  :) · '] · :.)*
- `query S_z`:  it ·  ein ·  It ·  SMALL ·  FROM ·  не ·  WHAT ·  From  *(init: '] ·  {}: · !: ·  :-) · ().)*
- `query R`: \xa0 · \xa0\n · ...\n\n · :\n\n · ::\n\n ·  [...]\n\n · : · ....\n\n  *(init: \n · ,...\n · ...\n · \xa0\n ·  =\n)*
- `query R_z`: ::\n\n · ...\n\n · ....\n\n ·  this · \xa0 ·  This · : ·  says  *(init: \n ·  --\n · -\n · ,...\n ·  =\n)*

**Top keys:**

-  Peak⏎⏎The Problem of Crimes Against Tourists⏎⏎⟪This⟫ guide addresses
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  new questions for your nominees.⏎So here goes!⏎⏎⟪The⟫ Book Travel

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 13(3), 520.⏎⏎To⟦ the⟧  →  ⟪⏎⏎⟫Volume  (0.57, h15)
- . Truman extended recognition to the new state⟦.⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.65, h15)
-  Component/s: None⏎    • Labels⟦:⏎⏎⏎⟧  →  Uploaded⟪ image⟫ for  (0.41, h15)
- Last checked : 21 Minutes ago!⏎⏎⟦The⟧  →   by Diana Gabaldon Online⟪⏎⏎⏎⏎⟫Title  (0.52, h15)
-   • Show author(s) (202⟦2⟧  →   author(s) (2022⟪).⟫ An  (0.71, h15)
-  your holiday. Trump's trade war began⟦ in⟧  →  ⟪﻿⟫Us  (0.28, h15)

#### L4 kv7 c90 (head h14) — work 0.030, rate 0.474 | cos(k, init)=0.35, cos(q, init)=0.44, cos(k, q)=+0.55

**Lens reads (trained; init in parentheses):**

- `key S`:  VOL · @\n\n ·  ”\n\n · .…\n\n · NEWS · 」\n\n · ！” · Emb  *(init: }\n\n\n\n ·  })\n\n\n · })\n\n\n · }\r\n\r\n · }\n\n\n)*
- `key S_z`: @\n\n · ！” · .…\n\n ·  ”\n\n · ！」 · 」\n\n · ：\n\n · ":\n\n  *(init: !\n\n\n\n · \r\n\r\n\r\n ·  :\n\n\n\n · ()\n\n\n\n · }\r\n\r\n)*
- `key R`: ]\n ·  \xa0 \xa0 \xa0 \xa0 · ”\n · -colored · ]\n\n ·  Tus · journal · quette  *(init: **\n\n ·  yourselves · :** · ** ·  \xa0 \xa0 \xa0 \xa0)*
- `key R_z`:  that · ]\n\n · ]\n ·  Tus · journal ·  of ·  tells ·  buried  *(init: **\n\n · :** · ** · ]\n\n · **\n)*
- `query S`:  Much ·  hopefully ·  soul ·  patch ·  nation ·  strangely ·  News ·  mankind  *(init:  🙂\n\n ·  😉\n\n · ").\n\n ·  :)\n\n ·  ;)\n\n)*
- `query S_z`:  Much ·  soak ·  Being ·  votre ·  eds ·  News · ´s · TING  *(init:  🙂\n\n · \ufeff\n\n · …"\n\n ·  []\r\n\r\n · \t\n\t\n)*
- `query R`: \n\n ·  truly ·  Prop ·  really ·  also ·  millennia · : · ue  *(init: :** · sst · :\n\n ·  Longer · :</)*
- `query R_z`:  truly · \n\n ·  Prop ·  says ·  From ·  millennia ·  What ·  really  *(init: :** ·  Hem · sst ·  requirements ·  Requirements)*

**Top keys:**

-  talk about some trends we're seeing.⏎⏎On Risk⟪⏎⏎⟫Last quarter
-  is not going to get any better anytime soon.⏎⏎⟪V⟫esa is
- FI 211 October / November 2009⏎⏎⟪Exp⟫elled from
-  site, I believe I know what people want."⏎⏎⟪War⟫rior Works
-  dissemination of highly similar but nonidentical clones.⏎⏎⟪G⟫upta
- . Glensor & Kenneth J. Peak⏎⏎The⟪ Problem⟫ of Crimes
-  solar masses at the center of our Milky Way.⏎⏎⟪St⟫ellar black
-  similar title.smoke⏎⏎Predator of Flame⏎⏎⟪Laura⟫ awoke

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  fisheries and farmed seafood, etc.⏎⏎⟦ha⟧  →   farmed seafood, etc.⏎⏎⟪ha⟫ag  (0.59, h15)
- ⏎Add New Page Talk0⏎⏎⏎Trans⟦personal⟧  →  ⟪Psych⟫ology  (0.33, h14)
-  I believe I know what people want."⏎⏎⟦War⟧  →  ⟪Crow⟫dfunding  (0.14, h15)
-  of highly similar but nonidentical clones⟦.⏎⏎⟧  →  ⟪⏎⏎⟫Volume  (0.38, h14)
-  the similar title.smoke⏎⏎Predator⟦ of⟧  →  ⟪Pred⟫ator  (0.25, h14)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.61, h14)

#### L4 kv7 c68 (head h15) — work 0.018, rate 0.487 | cos(k, init)=0.51, cos(q, init)=0.50, cos(k, q)=+0.66

**Lens reads (trained; init in parentheses):**

- `key S`: amos ·  recommendations ·  :)\n\n · uggestions ·  recommend ·  discussion · notated ·  Collection  *(init:  BELOW ·  HERE ·  Please · nek ·  discussion)*
- `key S_z`: amos · notated · gtest · .hover ·  BELOW · .).\n\n · alto · ’\n\n  *(init:  BELOW ·  HERE ·  Please ·  noqa ·  below)*
- `key R`: étique ·  🙂\n\n · _lens ·  :\n\n\n\n · erve · aru · !\n\n\n · }px  *(init: oru · &R · rale · aN ·  our)*
- `key R_z`: erve ·  🙂\n\n · étique · }px ·  :)\n\n · Utf ·  CHUNK ·  FOOT  *(init: .tool ·  our · aN ·  N · &R)*
- `query S`: .]\n\n · .''\n\n · .’”\n\n · ibli · ").\n\n · )}. · .).\n\n · !).\n\n  *(init:  ⇒ ·  Please · =j ·  viewing ·  🙂\n\n)*
- `query S_z`: ibli ·  Browse · 読 · }. · )}. · Newsletter · .util · äge  *(init:  ⇒ · NOTE ·  lä · >>>>>>> · /tree)*
- `query R`:  ourselves · amos ·  thus ·  🙂\n\n · œur · anon · /print ·  our  *(init:  reminder · ...\n\n\n ·  accordingly · igon · \n\n\n\n\n)*
- `query R_z`:  reminder · amos · .ml · .Zoom · /print ·  🙂\n\n · œur ·  Coach  *(init:  reminder ·  guide · \n\n\n\n\n ·  remind · (Get)*

**Top keys:**

-  consultant Jim Fisher of IMST Corp., Houston,⟪ to⟫ see where
-  hide it away, I'm including rebuttals⟪ to⟫ each one
-  address the problem and to evaluate responses. The guide⟪ addresses⟫ tourist crimes
-  and not to deceive anyone, I want us to⟪ explain⟫ first that
-  all the nitty gritty, I want to talk⟪ about⟫ some trends
- iffer’s text are sections added by the editor to⟪ define⟫ and explain
-  for a file.⏎⏎      I am attaching two files⟪ that⟫ were generated
- , titled A Brave New World Revisited I came⟪ across⟫ a section

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  about their practices and story and got to⟦ talk⟧  →   practices and story and got to⟪ talk⟫ to  (0.21, h14)
-  problem. Finally, it provides a number⟦ of⟧  →   identifies a series of questions to⟪ help⟫ you  (0.24, h15)
-  Fisher of IMST Corp., Houston,⟦ to⟧  →   IMST Corp., Houston,⟪ to⟫ see  (0.55, h15)
- verbate across the colony.⏎⏎For jogging⟦ my⟧  →   across the colony.⏎⏎For jogging⟪ my⟫ childhood  (0.79, h15)
- improve this answer⏎I upv⟦oted⟧  →   this answer⏎I upv⟪oted⟫ this  (0.49, h15)
-  top of this page. I've repost⟦ed⟧  →   this page. I've repost⟪ed⟫ it  (0.27, h15)

#### L4 kv7 c70 (head h14) — work 0.018, rate 0.437 | cos(k, init)=0.58, cos(q, init)=0.69, cos(k, q)=+0.34

**Lens reads (trained; init in parentheses):**

- `key S`:  '). ·  therefore ·  ""). · !". · ]]\n\n · :]. · :") · .").  *(init:  */\n\n · */\n\n · ."""\n\n · .’”\n\n · …”\n\n)*
- `key S_z`:  '). · :]. ·  ""). · .</ · ”. · >.</ · ).</ · !”  *(init:  */\n\n · /',\n · 」\n\n · …"\n\n · ..."\n\n)*
- `key R`: /.\n\n · ». · 。\n\n · .\n\n · atrice · ：\n\n · olu · %.\n\n  *(init: ():\n\n ·  :\n\n · ":\n\n · :\n\n · ：\n\n)*
- `key R_z`: 。\n\n · /.\n\n · .\n\n · %.\n\n ·  firstly · 。 · $. · ：\n\n  *(init: ():\n\n ·  :\n\n · ----------\n\n · ":\n\n · ():\n)*
- `query S`: ')). · ]))) · ")). · ))] · ])). ·  """. · ))? · */\n\n  *(init: */\n\n · */\n · })\n\n\n · }\r\n\r\n · }\n\n\n\n)*
- `query S_z`: ()]. · """. ·  ]. ·  """. · ”. · ))] · )". · "]\').  *(init: """. · */\n\n · */\n · ///\n\n · ======)*
- `query R`:  :\n\n · \xa0 · :\n\n · ueil · \xa0\xa0 · UCT · –\n\n · xit  *(init: ueil ·  Though · oose ·  Kn ·  Stud)*
- `query R_z`:  However · .cbo ·  Finally ·  "." · {\n\n ·  :\n\n ·  compulsory ·  Kn  *(init:  Although ·  Kn ·  Though ·  Stud · ueil)*

**Top keys:**

-  all our appliances are designed to run on AC too⟪.⏎⏎⟫I realized
-  the central means by which totalitarian regimes control their populace⟪.⏎⏎⟫To do
- -tech manufacturing approach could sell similar products at lower prices⟪.⏎⏎⟫In addition
-  I thought the following claim sounds bit out of character⟪.⏎⏎⟫The Gandhi
-  location's subnet & simply allow RDC connections locally⟪.⏎⏎⟫share¦
-  not worth it, simply to make a better cocktail⟪.⏎⏎⟫Cock
-  a result, our perceptions are clouded by expectations⟪.⏎⏎⟫The customary
- onal-dendric connections can be disturbed or broken⟪.⏎⏎⟫The brain

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to increase labor rates as well as costs⟦.⟧  →   sell similar products at lower prices⟪.⏎⏎⟫In  (0.58, h14)
-  well and not create false expectations through it⟦.⟧  →   strong and receptive to your content⟪.⏎⏎⟫As  (0.19, h14)
-  to stop dribbles during stormy climate⟦.⟧  →   for the materials that you need⟪.⏎⏎⟫House  (0.32, h14)
-  practical arrangements in both military and civilian fields⟦.⟧  →  -Israel Peace Treaty (1979⟪).⏎⏎⟫     (0.13, h14)
- , or seems to come from your neck⟦.⟧  →   exercise may help to prevent headaches⟪.⏎⟫It  (0.79, h14)
- , a position he has no business playing⟦.⟧  →  , whose range continues to decline⟪.⏎⏎⟫R  (0.47, h14)

### L9 kv0

#### L9 kv0 c36 (head h0) — work 0.210, rate 0.437 | cos(k, init)=0.32, cos(q, init)=0.86, cos(k, q)=-0.00

**Lens reads (trained; init in parentheses):**

- `key S`:  mainly ·  colourful ·  firstly ·  radically ·  hopefully ·  MUCH ·  Helping · \tthe  *(init: ==========\n · """\r\n\r\n ·  -*-\n · IFO · ()]\n\n)*
- `key S_z`:  euch · avax ·  adalah ·  __________________ · 稍 ·  Micha ·  Brigham · \x19  *(init: ます · tbody · ==========\n · MQ · ー)*
- `key R`:  following · por ·  resulting · atr · oph · mite ·  gaz · oretical  *(init:  sides · ugin · ATER ·  slightest ·  Adj)*
- `key R_z`: \teval · (eval · ême · amphetamine ·  gaz · ini ·  Mé ·  remot  *(init:  Adj · ini ·  Maj · Apache ·  BOX)*
- `query S`:  hopefully ·  abound ·  largely ·  squarely ·  arguably ·  freaking ·  vastly ·  supposedly  *(init:  abound ·  hopefully ·  squarely ·  vastly ·  largely)*
- `query S_z`:  squarely ·  abound ·  sheer ·  whim ·  supposedly ·  somehow ·  hopefully ·  Ironically  *(init:  indiscrim ·  frivol ·  unmist ·  voyeur ·  clums)*
- `query R`:  [ ·  over ·  only ·  when ·  the · fully ·  a ·  fully  *(init:  a ·  *** ·  when ·  either · оя)*
- `query R_z`:  over ·  only ·  [ ·  the ·  fully ·  a ·  *** ·  up  *(init:  *** ·  a ·  at ·  when ·  using)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  Carey Martell, CEO of the company. "⟪The⟫ biggest problem
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ;13(3):520. doi⟦:⟧  →  ⟪⏎⏎⟫Volume  (0.81, h1)
- ogenesis in S. cerevisiae.⟦ e⟧  →  ⟪•⟫ E  (0.76, h1)
-  2. HADOOP-126⟦9⟧  →  ⟪Uploaded⟫ image  (0.81, h1)
- , and insightful decision-making.⏎⏎For those⟦ of⟧  →  ⟪The⟫ City  (0.85, h1)
-  Action, activity and the chance to play⟦⏎⏎⟧  →  ⟪Say⟫ it  (0.93, h1)
-  Their person- al and social consequences.⟦ CHAPTER⟧  →  ⟪Gain⟫ up  (0.85, h1)

#### L9 kv0 c117 (head h0) — work 0.029, rate 0.491 | cos(k, init)=0.47, cos(q, init)=0.39, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`: }))\n\n · })\n\n · }\n\n\n\n · ']))\n\n ·  😉\n\n · ')\n\n\n\n ·  :)\n\n · })\n\n\n  *(init: })\n\n\n · */\n\n · })\n\n · })\r\n\r\n · /\n\n\n\n)*
- `key S_z`:  })\n\n · ']))\n\n · ')\n\n\n\n · '})\n\n · }`\n · })\n\n · }))\n\n · })\n\n\n  *(init: ...)\n\n · …)\n\n · }}\n\n · }\n\n\n\n ·  -->\n\n)*
- `key R`: :\n\n · :** ·  firstly · creenshot ·  Pocket ·  pocket ·  simply · :\n  *(init:  insensitive · king ·  :\n\n · benh · :[)*
- `key R_z`: :\n\n ·  simply ·  Pocket ·  also · : · creenshot ·  acknowled · :Get  *(init: _checkpoint ·  insensitive · >\n\n · :* · king)*
- `query S`:  freaking ·  hopefully ·  understandably ·  abound ·  caveat ·  arguably ·  damning ·  somehow  *(init:  freaking ·  arguably ·  overshadow ·  explores ·  understandably)*
- `query S_z`:  caveat ·  damning ·  freaking ·  thwart ·  nutshell ·  renegot ·  synopsis ·  speculate  *(init:  \n ·  onload ·  ignores ·  explores ·               \n)*
- `query R`: :\n\n ·  courtesy ·  also ·  because ·  Example ·  When ·  segue ·  here  *(init:  https · king · olid ·  boyfriend ·  http)*
- `query R_z`:  When ·  courtesy ·  If · :\n\n ·  also ·  Also ·  because ·  though  *(init: If ·  https ·  ================================================================= · Whether ·  If)*

**Top keys:**

- .⏎⏎nothing like a thick creamy soup to celebrate Winter⟪⏎⏎⟫Soup time
-  to do some construction.⏎⏎Attaching top to bottom⟪⏎⏎⟫The tricky
- How a large protein complex assembles in a cell⟪.⏎⏎⟫MOL
-  yet. Eventually I just gave up.⏎⏎Playing games⟪!⏎⏎⟫Finally party
-  response to this threat to their security.⏎⏎Military changes⟪⏎⏎⟫The new
-  center of our Milky Way.⏎⏎Stellar black holes⟪⏎⏎⟫In theory
- ities of Living in a Solar-Powered Tiny House⟪⏎⏎⟫I'm
-  to guide these efforts?⏎⏎Conduct a Data Inventory⟪⏎⏎⟫Keep in

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . 43 pages.⏎Academic literature⟦ review⟧  →  alization⏎⏎Academic article⟪⏎⟫   (0.59, h1)
- UUU HE ROCKS DA SOCKS⟦!!!⏎⏎⟧  →  , Indian Idol!⏎⏎⏎megan⟪ said⟫...⏎⏎  (0.51, h1)
-  aren't public agencies, that makes them⟦ ...⏎⏎⟧  →   Leagues or Teams Public Entities⟪?⏎⏎⟫You  (0.44, h1)
-  and swelling of brain tissue.⏎⏎Skull⟦ fracture⟧  →   consequences.⏎⏎Anoxic brain injury⟪⏎⏎⟫An  (0.40, h1)
-  worst A-side after becoming major for sure⟦.⏎⏎⟧  →  ” by a long shot.⏎⏎⟪2⟫.  (0.39, h1)
-  much time getting drinks as she did playing⟦!⏎⏎⟧  →   cone cupcakes were a huge hit⟪!⏎⏎⟫Had  (0.22, h1)

#### L9 kv0 c92 (head h1) — work 0.029, rate 0.443 | cos(k, init)=0.64, cos(q, init)=0.59, cos(k, q)=+0.53

**Lens reads (trained; init in parentheses):**

- `key S`: \n\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n\n · .”\n\n\n\n · \n\n\n\n\n\n\n\n\n\n\n\n  *(init: ?\\ · ‑ · }\\ · [e ·  ahead)*
- `key S_z`: =""> · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n · -------------</ · <![ · }}{{ · \n\n\n\n\n\n\n\n\n\n\n\n · iday  *(init: ?\\ · *\\ · \\"\\ · {\\ · ramework)*
- `key R`: **\n\n ·  —\n\n · ?\n\n\n\n ·  ¦\n\n ·  :\n\n · ：\n\n · »\n\n ·  -\n\n  *(init: ...\n\n\n · &quot ·  reverse ·  ¦\n\n · \n \n)*
- `key R_z`:  ¦\n\n · **\n\n ·  {\n\n · :]\n\n · ()\n\n\n\n ·  :\n\n ·  *\n\n · ：\n\n  *(init:  ¦\n\n · ...\n\n\n · Yesterday · ...\n\n\n\n\n\n · \n \n)*
- `query S`: \n\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n\n\n\n ·  ]\n\n\n · '))\n\n\n · '])\n\n\n · \n\n\n\n\n\n\n\n\n\n\n · ())\n\n\n · }\n\n\n\n  *(init: 니다 ·  lately · `t ·  today ·  now)*
- `query S_z`: \n\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n ·  ]\n\n\n  *(init: 니다 · \xading · され · \xadi · hw)*
- `query R`: »\n\n · ekyll · imit · íg ·  » · ##\n\n ·  #\n\n · ：\n\n  *(init: OLA · <![ · losure · « · imony)*
- `query R_z`: íg · »\n\n · '])\n\n · ekyll ·  » · '>\n\n · ##\n\n · (cls  *(init: Yesterday · 061 · 「 · « ·  »)*

**Top keys:**

- Site Menu ▼⏎⏎Crimes Against Tourists⟪⏎⏎⟫Guide No
-  are on⏎⏎What's Happening⏎⏎The Biggest⟪ Stories⟫ Of The
- uxley on propaganda and why we fall for it⟪⏎⏎⟫Reading through
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- 5020 Bergen⏎⏎proteome dynamics⟪ and⟫ control of
- ⏎⏎Sisterhood of the World Bloggers Award⟪⏎⏎⟫I was
-  Aku no Soshiki Volume 1⏎⏎⟪Part⟫-Timing
- FRFI 211 October / November 2009⟪⏎⏎⟫Expelled

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  from the barbaric deviation of his philosophy⟦.⏎⏎⏎⟧  →  Thursday⟪,⟫ January  (0.76, h1)
-  and in the case of the Sanskrit⟦,⟧  →   the first syllable, sh⟪i⟫,  (0.46, h1)
-  refused to rent apartments to black people,⟦ or⟧  →   secret for years, like the⟪ time⟫ he  (0.35, h1)
-  about who played the best; it's⟦ about⟧  →   "The award is not about⟪ who⟫ played  (0.33, h1)
-  sums of money and other valuables.⟦ Second⟧  →   of money and other valuables⟪.⟫ Second  (0.30, h1)
-  appear in April and May, and the⟦ second⟧  →   The first of these appear in⟪ April⟫ and  (0.48, h1)

#### L9 kv0 c60 (head h1) — work 0.019, rate 0.499 | cos(k, init)=0.25, cos(q, init)=0.43, cos(k, q)=+0.45

**Lens reads (trained; init in parentheses):**

- `key S`:  primarily ·  physically · ["@ · (AT ·  typical · (NULL · (the ·  (?,  *(init: rig · _fe · ",- · ño · ",\')*
- `key S_z`: ["@ · (AT ·  ['', · (NULL · ('* · <const ·  '_', · <char  *(init: strand · ,$ · begin · _pos · _fp)*
- `key R`: ".. · {' · ".\n · sic · ". · ,...\n ·  so · .''  *(init:  ]\n ·  )\n ·  ]]\n · )\n ·  ]\r\n)*
- `key R_z`: ".. · ". · ".\n · sic ·  ".\n · _PROTO · ).. · ".\n\n  *(init:  ]]\n ·  )\n ·  ]\n ·  =~ · )]\n)*
- `query S`: ('% · ('* · ='# · ("* · (T · ('= · ('- · ("%  *(init: ',\r\n · ",\r\n · ',\n · =( · ",()*
- `query S_z`: ='# · ('* · ("* · ('% · ('¦ · ('- · ('= · ,'%  *(init: ?( · ,\r\n · ',\r\n · ",\r\n · =(\n)*
- `query R`: lbrace · ina ·  ".\n · ".\n · "). · ".\n\n · ).</ · )..  *(init: uder ·  _\n · )\r\n ·  )\r\n · y)*
- `query R_z`: "). · ".\n\n ·  ".\n · lbrace · ina · ".\n ·  }). · ").\n  *(init: )\r\n ·  )\r\n · )^ ·  _\n · )\r\n\r\n)*

**Top keys:**

-  enforcement and crime prevention and detection and authorized to maintain⟪ the⟫ peace,
-  games. "The award is not about who played⟪ the⟫ best;
-  cryptocurrency is a digital currency, designed to function as⟪ a⟫ means of
-  about the present, and especially an obsessive concern with⟪ the⟫ future.
-  use of all technical means for the domination of its⟪ own⟫ country.
-  occasional walking, e.g. drivers, assembly line⟪ workers⟫⏎ 
-  closely related that the probability of their deriving immediately from⟪ the⟫ same point
-  by NOAA Fisheries, the leading science authority for managing⟪ the⟫ nation’s

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- rient Reference Values for Australia and New Zealand⟦.⏎⏎⟧  →   recommended daily intake.⏎⏎Step ⟪1⟫:  (0.48, h1)
-  have long term consequences.⏎⏎Anoxic brain⟦ injury⟧  →  :⏎⏎Contusion or Concussion⟪⏎⏎⟫A  (0.49, h1)
-  27 kgs. Of rice?⏎⏎⏎⏎⟦⏎⏎⏎⟧  →   kgs. Of rice?⏎⏎⏎⏎⟪⏎⏎⏎⟫548  (0.17, h1)
- 's not provable using this specific reference⟦.⏎⏎⟧  →   vs. charity" argument.⏎⏎⟪2⟫)  (0.56, h1)
-  center of the flower that holds the pollen⟦.⏎⏎⏎⟧  →  .⏎⏎    Family and Genus⟪⏎⏎⟫     (0.38, h1)
-  about how to earn cryptocurrencies, firewood⟦.⏎⏎⏎⟧  →   first that they are cryptocurrencies.⏎⏎⟪1⟫.  (0.39, h1)

### L9 kv1

#### L9 kv1 c71 (head h3) — work 0.057, rate 0.406 | cos(k, init)=0.02, cos(q, init)=0.69, cos(k, q)=-0.04

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · …the · (the · —the · _the ·  THE · THE · ,the  *(init: ()))\n\n · """\r\n\r\n · })\n\n\n · ']))\n\n · """\n\n\n)*
- `key S_z`:  teh ·  Whats · ’a · —a ·  nella ·  tha · .the ·  xv  *(init: /gen · fce · ierz · _tc · Scoped)*
- `key R`:  slightest ·  following · oretical · \xa0 · irs ·  latest · apk ·  ensuing  *(init:  damn · [:] · >// · OOD · \r\n\t\t\r\n)*
- `key R_z`: etypes · knife · chemes · yang · .BadRequest · Avg · cales ·  ')'  *(init: [:] ·  Jan ·  damn · ioxid ·  BMP)*
- `query S`:  arguably ·  downright ·  hopefully ·  largely ·  abound ·  supposedly ·  questionable ·  looming  *(init:  squarely ·  flurry ·  slated ·  eclectic ·  startling)*
- `query S_z`:  downright ·  arguably ·  touted ·  \u200b\u200b ·  supposedly ·  hearty ·  proverb ·  gladly  *(init:  Staten ·  Peek ·  insurg ·  Drupal ·  scrim)*
- `query R`:  ' ·  features · Filled ·  [ ·  w ·  ` ·  research ·  favorite  *(init: osemite ·  w ·  fellow ·  rst · оя)*
- `query R_z`:  ' ·  w · Filled ·  features ·  ` · )` ·  [ ·  Fors  *(init: osemite ·  w · ]))\r\n ·  rst ·  /><)*

**Top keys:**

-  I did more and more research to figure out how⟪ the⟫ different pieces
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  Carey Martell, CEO of the company. "⟪The⟫ biggest problem
-  and open data, which brought value and purpose to⟪ the⟫ data—
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  Business Management⏎⏎One’s perspective determines how they view⟪ the⟫ world.
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ;13(3):520. doi⟦:⟧  →  ⟪⏎⏎⟫Volume  (0.86, h3)
-  For Download⏎Last checked : 21⟦ Minutes⟧  →  ⟪Read⟫ The  (0.94, h3)
-  starting reference point for forecasting? http://⟦www⟧  →  ⟪Take⟫ the  (0.85, h3)
-  Landry in "Gabrielle."⏎⟦(⟧  →  ⟪Review⟫:  (0.89, h3)
- 19, 2013⏎⏎Filed under⟦:⟧  →  ⟪K⟫ur  (0.90, h3)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.91, h3)

#### L9 kv1 c106 (head h2) — work 0.036, rate 0.607 | cos(k, init)=0.23, cos(q, init)=0.45, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  videog ·  yelling ·  stupidity ·  atroc ·  caveat ·  yeah ·  yelled ·  HUGE  *(init:  stuff ·  weird ·  mischief ·  artworks · 事)*
- `key S_z`: ität · 038 ·  videog ·  vídeo · _funcs ·  vm ·  Witt · Addon  *(init: 事 ·  arte ·  mischief ·  gente ·  servic)*
- `key R`: ...\n\n\n · Reviewer · kap ·  the · chet · ute · ’ · (self  *(init: (es · (s · /people · iles ·  Dover)*
- `key R_z`:  Frau ·  the · kap · cha · Reviewer ·  there · enant · (self  *(init:  Dover · (es · /people · /location · /news)*
- `query S`:  abound ·  sightings ·  vastly ·  touted ·  freaking ·  desperately ·  burgeoning ·  understandably  *(init:  kinds ·  biz ·  stuff ·  artists ·  genre)*
- `query S_z`:  penchant ·  sightings ·  resides ·  touted ·  suede ·  ephem ·  horrend ·  denim  *(init:  biz ·  genre ·  artists ·  Creature ·  Artist)*
- `query R`:  band · г ·  Conduct · iente · `` ·  Spot ·  conduct ·  on  *(init:  like · esh · /player · mos · /functions)*
- `query R_z`: г ·  band ·  Conduct ·  These · /con ·  Not · empor ·  for  *(init:  like · esh · pais · /player ·  sens)*

**Top keys:**

- . Finally, it provides a number of measures your⟪ agency⟫ can take
-  modus operandi was to establish relationships with the⟪ target⟫ and then
- , some sudden pain was brought to Viktor... This⟪ man⟫ accusing him
-  50s.⏎Increased behavioral deterioration occurs and the⟪ person⟫ may be
-  an engaging young couple, who happen to have intellectual⟪ disabilities⟫.⏎⏎Gab
-  Probably you were under the influence of a Uranus⟪ transit⟫. When
-  looks clearly different.⏎⏎He must be from the Leader⟪ class⟫. The
- , but it's like one big, ongoing Out⟪lander⟫ movie or

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  than a couple of days at a time⟦.⏎⏎⟧  →   couple of days at a time⟪.⏎⏎⟫On  (0.86, h2)
-  the letters of the word ‘BLOAT⟦ING⟧  →   of the word ‘BLOAT⟪ING⟫’  (0.69, h2)
-  with?⏎The shy, book nerd character⟦ haha⟧  →  The shy, book nerd character⟪ haha⟫.  (0.41, h2)
-  work out your individual recommended daily intake.⏎⏎⟦Step⟧  →  ⟪Learn⟫ About  (0.69, h2)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.90, h2)
-  (cf.⏎⏎(1992) How⟦ does⟧  →  ⏎Minimum option price⏎⏎How⟪ does⟫ binary  (0.47, h2)

#### L9 kv1 c126 (head h3) — work 0.018, rate 0.565 | cos(k, init)=0.80, cos(q, init)=0.75, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  onstage · outfile · -esque · Cols ·  videog ·  cuz ·  indx ·  dames  *(init: loo · _BLE · １０ · cbc · ８)*
- `key S_z`: Cols · _indx · VertexUvs · _FMT · _funcs · ７ · Lbl · outfile  *(init: .sess · Cols · _FMT · VertexUvs ·  breat)*
- `key R`:  either ·  all · , · -first ·  that ·  enough ·  Brother · etermin  *(init: ycled ·  cabin · ше · -footer ·  polled)*
- `key R_z`: , ·  all ·  cabin ·  electrom ·  that ·  a ·  propre ·  Brother  *(init: ycled · BODY ·  Adam ·  cabin ·  cap)*
- `query S`:  largely ·  folks ·  hopefully ·  abound ·  angst ·  arguably ·  vastly ·  understandably  *(init:  abound ·  vastly ·  aspects ·  largely ·  hopefully)*
- `query S_z`:  geared ·  obsess ·  angst ·  instinct ·  clums ·  whim ·  folks ·  feas  *(init:  ventures ·  venture ·  ventured ·  fundament ·  liaison)*
- `query R`: \xa0 ·  with · :\n\n ·  here ·  against ·  therefore ·  “ ·  eventually  *(init:  to ·  worth · \xa0 ·  comprised ·  time)*
- `query R_z`:  with ·  as ·  repeatedly ·  therefore ·  thus ·  specifically · :\n\n ·  here  *(init:  to ·  worth ·  comprised ·  made ·  of)*

**Top keys:**

-  the family segment are those that appeal to parents fr⟪st⟫ by id
-  agree more, and rest assured, as your friends⟪'/⟫family's
-  profiles.⏎⏎I agree with Todd that many people are⟪ endorsing⟫ others in
-  and directly or indirectly supporting 204 million jobs,⟪2⟫ producing more
- ING JAVA Page 1068 1038 Java⟪TM⟫ 2
- and insightful) work, A Brave New World,⟪ titled⟫ A Brave
-  BA’s operations for two weeks when their website and⟪ Apps⟫ suffered the
- The Gandhi I knew would have said that sexually assaulted⟪ females⟫ should commit

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  producing more than $100 billion in revenues⟦,⟧  →   supporting 204 million jobs,⟪2⟫ producing  (0.80, h3)
-  friends'/family's/clients' legal⟦ expert⟧  →   rest assured, as your friends⟪'/⟫family  (0.86, h3)
- 1/eid1303.041085⟦.⏎⟧  →  520. doi:10.⟪320⟫1  (0.64, h3)
-  a newly created block. The second method⟦ in⟧  →  Block(). The first method in⟪ invoked⟫ when  (0.93, h3)
-  than that of their assets alone.⏎⏎A⟦ val⟧  →   of a company. A val⟪uator⟫ may  (0.87, h3)
-  USA location's subnet & simply allow R⟦DC⟧  →   & forward port 3389⟪ requests⟫ the  (0.69, h3)

#### L9 kv1 c124 (head h2) — work 0.015, rate 0.403 | cos(k, init)=0.68, cos(q, init)=0.79, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  therefore ·  researcher ·  whatsoever ·  researchers ·  helpful ·  mainly ·  beforehand ·  nowadays  *(init: /\n\n\n · )\n\n\n\n\n · /\n\n\n\n · ################################################################################\n · */\n\n)*
- `key S_z`: hardware · -background · .picture · utterstock · behavior · ,… ·                                                                    ·  residency  *(init: \xa0\n · -\n · idency · ...</ · ]()*
- `key R`: ALAR · their · lus · —\n\n ·  Gerr · they · § · \xa0\xa0\xa0  *(init: nero · —\n\n · lus · andy · LER)*
- `key R_z`: ALAR ·  Phillies ·  DIM · —\n\n ·  strat ·  Garr ·  Gerr · lus  *(init: nero · —\n\n · andy · lus · The)*
- `query S`:  furniture · \n \n ·  Furniture ·  boundary ·  watershed ·  furnishings · Participants · Behaviour  *(init:  Resources ·  resources ·  resource ·  residency ·  Kendrick)*
- `query S_z`:  furniture ·  watershed ·                             \n · .attach ·  Furniture · ................................................................ ·  boundary · \n \n  *(init:  Kendrick ·  residency ·  Habitat · (hdr ·  HDR)*
- `query R`:  impress · 11 · hud · aggio ·  impressed · [url ·  Upon · Only  *(init: 11 ·  impress ·  Ashton · 8 · Ps)*
- `query R_z`:  impress · 11 ·  impressed ·  As ·  If · Only · (H · aggio  *(init: 11 · 8 ·  impress ·  Ashton · When)*

**Top keys:**

- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
-  stay balanced up there forever. Activity is not enough⟪.⏎⏎⏎⟫Is e
-  that attitude of yours. And that wont be fun⟪."⏎⟫I grit
-  These associations increase the effective impact of your message overall⟪.⏎⟫Perspectives
-  form of sacred offering at temples adorned with erotic sculptures⟪.⏎⟫Rit
-  means not letting mismatched socks get in the way⟪.⏎⏎⟫Wearing
-  spontaneously within a period only 2-3 years⟪;⏎⏎⟫Gyn
-  just how can we predict what exactly is inherently unpredictable⟪?⏎⏎⟫Often times

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  from the barbaric deviation of his philosophy⟦.⏎⏎⏎⟧  →   barbaric deviation of his philosophy⟪.⏎⏎⏎⟫an  (0.73, h2)
-  her son and the young woman from developing⟦.⏎⏎⏎⟧  →   are easy enough to live with⟪.⏎⏎⏎⟫Much  (0.41, h2)
-  up there forever. Activity is not enough⟦.⏎⏎⏎⟧  →   the action/activity conundrum⟪.⏎⏎⏎⟫1  (0.36, h2)
-  the Truman administration's partiality towards Israel⟦.⏎⏎⟧  →   their differences as friends and allies⟪.⏎⏎⟫     (0.34, h2)
-  masses at the center of our Milky Way⟦.⏎⏎⟧  →   the center of our Milky Way⟪.⏎⏎⟫St  (0.69, h2)
-  modest arrangements for the materials that you need⟦.⏎⏎⟧  →   for the materials that you need⟪.⏎⏎⟫House  (0.85, h2)

### L9 kv2

#### L9 kv2 c85 (head h4) — work 0.243, rate 0.489 | cos(k, init)=-0.13, cos(q, init)=0.51, cos(k, q)=-0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  largely ·  mainly ·  hefty ·  arguably ·  downright ·  looming ·  predominantly  *(init: …the · nThe · (the · “The · InThe)*
- `key S_z`:  horrend ·  predomin ·  warmly ·  widen ·  vicinity ·  sevent ·  consciously ·  seventy  *(init: …the · InThe · erties · the · nThe)*
- `key R`:  &# · &quot · &# · &nbsp ·  `` · `` · etch · 4  *(init:  itself ·  that · ERIC · ickest · riot)*
- `key R_z`:  &# · 4 · &# ·  `` · etch · `` · /ex · &quot  *(init:  that ·  Giul ·  canopy · ERIC · ickest)*
- `query S`:  arguably ·  abound ·  largely ·  squarely ·  downright ·  questionable ·  vastly ·  Ironically  *(init: (the · \tthe · nThe · …the · -The)*
- `query S_z`:  \u200b\u200b ·  arguably ·  abound ·  oportun ·  squarely ·  Ironically ·  worldly · uably  *(init: \tthe · (the · _the · nThe ·  THE)*
- `query R`:  that · , · acco · enable ·  directly ·  research ·  hand ·  ba  *(init:  aforementioned · oretical · \xa0 · arded ·  latter)*
- `query R_z`:  that · , ·  directly · enable ·  ba ·  at · acco ·  hand  *(init:  aforementioned · oretical · arded ·  most · ippines)*

**Top keys:**

- 14 May 1948, American President Truman extended⟪ recognition⟫ to the
-  TV console hack⏎⏎⏎⏎  • IKEA LACK⟪ TV⟫ unit.
- -productive cough. Attention to lifestyle factors such as⟪ stress⟫, posture
- LinkedIn's Endorsements feature, a way to⟪ recommend⟫ connections'
-  South America so that Colombia becomes the regional hub for⟪ operations⟫. On
- . Finally, it provides a number of measures your⟪ agency⟫ can take
- In technical analysis, we may use confluence of⟪ direction⟫ for 
-  to you some day.⏎Oh, but I,⟪ babe⟫, I

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Lee⏎⏎I’ve reviewed themes for N⟦AR⟧  →  ⟪K⟫ur  (0.95, h4)
-  least expensive however less kept up with.⟦ Rec⟧  →  ⟪Home⟫ Ren  (0.92, h4)
- artmentalization⏎⏎Academic article⏎⟦ ⟧  →  ⟪•⟫ E  (0.88, h4)
- ulating hormone) followed by LH (L⟦ute⟧  →  ⟪S⟫oya  (0.91, h4)
-  After US president Donald Trump moved to launch⟦ long⟧  →  ⟪﻿⟫Us  (0.94, h4)
- inwater and the solution titrated with⟦ thor⟧  →  ⟪Gain⟫ up  (0.94, h4)

#### L9 kv2 c98 (head h4) — work 0.133, rate 0.491 | cos(k, init)=0.14, cos(q, init)=0.44, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  weird ·  Mystic ·  sparkle ·  glitter ·  Knicks ·  Russians ·  wanna · -esque  *(init:  vastly ·  largely ·  swirling · -good ·  abound)*
- `key S_z`:  Mystic · ternal · Void · _NEXT · zzle · .Void · enth · Knife  *(init: ing · rief · uing · urry · ric)*
- `key R`: ’s ·  of ·  to ·  thing · -z · 's ·  through · [A  *(init: ogl ·  (& · orz · asin ·  (<)*
- `key R_z`:  of ·  to · [A · -A · =False · -z · ’s · -m  *(init:  '(' · xec · ogl · Authors · ль)*
- `query S`:  freaking ·  oddly ·  weird ·  kinda ·  hugely ·  strangely ·  vastly ·  very  *(init:  black ·  snow ·  grav ·  Black ·  Hard)*
- `query S_z`:  lust ·  or ·  freaking ·  of ·  whats ·  mega ·  fucking ·  shimmer  *(init:  grav · cl ·  fur ·  snow ·  wet)*
- `query R`: ́ ·  happy ·  â ·  suppl ·  overt · lander ·  Vere · uku  *(init: ling · iven · mer ·  merchant · strap)*
- `query R_z`:  happy ·  suppl · ‐ ·  Definitely ·  overt · ́ ·  Vere ·  Hmm  *(init:  merchant · ling · -pass · mer ·  Merchant)*

**Top keys:**

- ode throughput impacted becuase of global FSNames⟪ystem⟫ lock⏎⏎⏎⏎
- !%# is primeau, colton or⟪r⟫, ex
- Ice cream cone cupcakes were a huge hit!⏎⏎Had⟪ley⟫ had a
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
-  the desktop clear. The INSEKT bureau +⟪WORK⟫ from B
-  I know. Everyone is living together at Fraser's⟪ Ridge⟫. Jamie
- 3?⏎⏎⏎⏎⏎⏎⏎How is my father’s wife’s⟪ grandfather⟫’s only
-  allergy⏎Wheat-gluten sensitivity⏎Histap⟪enia⟫ – copper

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- og on the social behavior of squirrel monkeys⟦ with⟧  →  ⟪Gain⟫ up  (0.90, h4)
-  accomplish what you are describing. I'm⟦ the⟧  →  ⟪Take⟫ the  (0.88, h4)
-  but remember a powerful is known than not⟦ at⟧  →  ⟪G⟫yn  (0.87, h4)
-  the army by the Governor and Roger is⟦ with⟧  →  ⟪Read⟫ The  (0.67, h4)
-  shouldn't take you long: Skylanders⟦:⟧  →  ⟪The⟫ Biggest  (0.78, h4)
-  Intake Calculators.⏎⏎The Australian Food⟦ and⟧  →  ⟪Learn⟫ About  (0.82, h4)

#### L9 kv2 c72 (head h5) — work 0.053, rate 0.477 | cos(k, init)=0.58, cos(q, init)=0.76, cos(k, q)=-0.01

**Lens reads (trained; init in parentheses):**

- `key S`: "),\r\n · )'),\n · ),\r\n · ])\r\n\r\n ·  ),\r\n ·  ]),\n · }) · ))),\n  *(init: ])\r\n\r\n · "}\n\n · ()))\n\n · })\n\n\n · )]\n\n)*
- `key S_z`: ) · $ · . · \r\n · escription · '])) · \n\n · \n  *(init: \r\n · . · "}),\n · \r\n\r\n · 。)*
- `key R`:  ani · eri · idi ·  Depos · anch · quin · achu · AINS  *(init: aos · ari · instanc ·  C ·  Monsters)*
- `key R_z`:  ani ·  Cubs ·  Daly · ¬ · tf · LINK ·  Savings · lig  *(init: instanc ·  Monsters · _serv · ari · CCR)*
- `query S`:  somehow ·  hopefully ·  basically ·  sadly ·  supposedly ·  oddly ·  vastly ·  strangely  *(init:  somehow ·  hopefully ·  abound ·  strangely ·  oddly)*
- `query S_z`:  somehow ·  Ironically ·  Somehow ·  basically ·  anyway ·  supposedly ·  sadly ·  awhile  *(init:  Somehow ·  somehow ·  fortunately ·  strangely ·  awhile)*
- `query R`: \xa0 ·  for ·  pl · ’s ·  when ·  against ·  but · ict  *(init: \xa0 ·  figures · , ·  at ·  basically)*
- `query R_z`: \xa0 ·  pl ·  for ·  but ·  to ·  when ·  because · ’s  *(init:  figures ·  at · , ·  basically ·  of)*

**Top keys:**

- especially if birth control was applied). Another common manifestation⟪ of⟫ a transit
-  to improve specificity, thereby avoiding fruitless investigative efforts⟪ (⟫1).
- . Along with it was a list of top markets⟪ for⟫ growth that
-  for ten minutes, I arrive at Departure Ward⟪ ⟫6.⏎⏎
-  tells me that this is a mistake.⏎My prescription⟪ for⟫ helping Haiti
-  as schizophrenic. A comprehensive list of possible causes⟪ for⟫ disper
-  the News⏎⏎How a large protein complex assembles⟪ in⟫ a cell
-  is part of a build-up of US military power⟪ in⟫ the region

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  like many local governments, is in the⟦ midst⟧  →  ⟪The⟫ City  (0.92, h5)
- Physiologic gynecomastia⟦ occurs⟧  →  ⟪G⟫yn  (0.87, h5)
- 530 PART IV HIGHER FUNCTIONS A⟦ study⟧  →  ⟪Gain⟫ up  (0.87, h5)
- 1. The Test is 1hr⟦ duration⟧  →  ⟪A⟫pt  (0.85, h5)
- ary Stones⏎⏎Salivary stones are⟦ present⟧  →  ⟪Select⟫ Page  (0.89, h5)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.96, h5)

#### L9 kv2 c41 (head h4) — work 0.029, rate 0.477 | cos(k, init)=0.27, cos(q, init)=0.26, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  abound ·  largely ·  ahead ·  squarely ·  soon ·  mainly ·  aside ·  elsewhere  *(init:  infamous ·  startling ·  blockbuster ·  notoriously ·  notorious)*
- `key S_z`:  alike ·  alone ·  aside ·  away ·  apart ·  along ·  ahead · outes  *(init:  indefinitely ·  pending ·  Famous · solete ·  notorious)*
- `key R`: wards · /from · arding · soever · WARDS · uí ·  Channel ·  either  *(init:  its ·  hers · orca · 供 · \x1f)*
- `key R_z`: inning · wards · uí · /from · utherland · arding · SEC · CHAIN  *(init: \x1f · scr ·  scratch · 供 ·  scratched)*
- `query S`:  pave ·  carve ·  agree ·  shine ·  thrive ·  scared ·  keen ·  whore  *(init:  startling ·  miracle ·  Comes ·  mystery ·  controversial)*
- `query S_z`:  pave ·  carve ·  eve ·  saddle ·  agreed ·  healer ·  agree ·  carving  *(init:  Mystery ·  Sale ·  miracle ·  defe ·  Begins)*
- `query R`:  by ·  of ·  against ·  with ·  across ·  into ·  on ·  along  *(init:  where ·  just ·  that · net · enny)*
- `query R_z`:  by ·  of ·  with ·  across ·  against ·  on ·  along ·  and  *(init:  just ·  where ·  intentional ·  combining ·  that)*

**Top keys:**

-  00⏎⏎The cost of 15 kgs⟪.⟫ of sugar
- 」⏎⏎Her voice sounded as if it was ringing right⟪ inside⟫ my head
-  Catch: Haag and Sons⏎⏎Making a living⟪ off⟫ of fishing
-  own skin, or peeling soaked wet textile items⟪ off⟫ said skin
- ya Claire, I am by no means well trained⟪ up⟫ on this
-  The top four skills that Todd's connections endorsed him⟪ for⟫ are blogging
-  may grow from fleshy roots that clasp⟪ onto⟫ trees.
-  some expert’s assistance to have it look decent once⟪ more⟫. Roo

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  intemperate opinion took the sheen⟦ away⟧  →  perate opinion took the sheen⟪ away⟫ from  (0.48, h4)
-  front of him.⏎I join the line⟦ right⟧  →   bit of a bad mood right⟪ now⟫.⏎⏎  (0.43, h4)
-  find if a doctor examines you (ap⟦art⟧  →  's examination will be normal apart⟪ from⟫ the  (0.70, h4)
-  non-rational propaganda that is not conson⟦ant⟧  →   of action that is consonant⟪ with⟫ the  (0.76, h4)
-  proposed if the harm is not that large⟦ enough⟧  →   the harm is not that large⟪ enough⟫ to  (0.27, h4)
-  structures outside the neocortex or send⟦ projections⟧  →  . These areas that receive projections⟪ from⟫ structures  (0.68, h4)

### L9 kv3

#### L9 kv3 c26 (head h7) — work 0.046, rate 0.426 | cos(k, init)=0.46, cos(q, init)=0.81, cos(k, q)=-0.01

**Lens reads (trained; init in parentheses):**

- `key S`: The · \tThe · :The · >The ·  The · —the · .The · nThe  *(init: ()))\n\n · """\r\n\r\n · １０ · :'+ ·  -*-\n)*
- `key S_z`: tbody ·  -------------------------------------------------------------------------\n · ************************************************************************ · .opendaylight ·  Jah · \'")\n · .EXIT · $")\n  *(init: .EXIT · -the · :The · tbody · _solver)*
- `key R`:  following · oretical ·  aforementioned · kit ·  resulting ·  slightest ·  contrary ·  same  *(init: ses ·  following ·  same ·  foregoing ·  aforementioned)*
- `key R_z`:  modulo · kit ·  contrary · ket · snippet ·  following · ortic · /container  *(init: ses ·  aforementioned ·  foregoing ·  sk ·  following)*
- `query S`:  hugely ·  abound ·  mainland ·  glamorous ·  hopefully ·  eclectic ·  vastly ·  wildly  *(init:  eclectic ·  hopefully ·  squarely ·  largely ·  purposely)*
- `query S_z`:  mainland ·  nå ·  langue ·  thwart ·  worldly ·  hugely ·  indiscrim ·  \u200b\u200b  *(init:  langue ·  eclectic ·  hearty ·  helicopt ·  spraw)*
- `query R`:  using · mina · asha ·  live ·  a · unte · lland ·  living  *(init:  live ·  Over ·  over ·  using · _live)*
- `query R_z`:  using ·  VER ·  automatically · DV · _live ·  a ·  Zh · lland  *(init:  Florida ·  Over ·  *** ·  live ·  using)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  and open data, which brought value and purpose to⟪ the⟫ data—
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to a Server there in order to create⟦/change⟧  →  ⟪Take⟫ the  (0.95, h7)
-  shouldn't take you long: Skylanders⟦:⟧  →  ⟪The⟫ Biggest  (0.74, h7)
-  exploited a security flaw in Facebook’s “⟦View⟧  →  ⟪Cy⟫ber  (0.78, h7)
- ary money in that it uses cryptography to⟦ secure⟧  →  ⟪Earn⟫ money  (0.62, h7)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.87, h7)
- ด are a sudden surprise to find out⟦ you⟧  →  ⟪Have⟫ you  (0.91, h7)

#### L9 kv3 c49 (head h7) — work 0.037, rate 0.580 | cos(k, init)=0.25, cos(q, init)=0.10, cos(k, q)=-0.00

**Lens reads (trained; init in parentheses):**

- `key S`:  ignor ·  HUGE ·  believable ·  wearable ·  nostalg ·  atroc ·  swirling ·  obsession  *(init:  Saudi ·  embryo ·  orphan · Saudi ·  founder)*
- `key S_z`:  ignor ·  Turnbull ·  stup ·  videog ·  foll ·  [{ ·  nostalg ·  Hubb  *(init: ":{" ·  embryo · Saudi ·  tofu ·  Saudi)*
- `key R`:  such · ...\n\n\n ·  and ·  themselves ·  or ·  each ·  that ·  which  *(init: LOC · guns · ankind ·  Ult · zin)*
- `key R_z`:  such ·  that ·  each ·  the ·  without ·  and · 见 · izzer  *(init: LOC · guns ·  Ult · ankind ·  modeled)*
- `query S`:  hopefully ·  vastly ·  understandably ·  abound ·  largely ·  thankfully ·  basically ·  supposedly  *(init:  freaking ·  hopefully ·  whim ·  supposedly ·  arguably)*
- `query S_z`:  purposely ·  admittedly ·  ironically ·  already ·  abound ·  thankfully ·  vastly ·  supposedly  *(init:  wohl ·  psyche ·  pantry ·  reportedly ·  whim)*
- `query R`: LET ·  blush · arp ·  Montreal · .cum · aver · ément · RET  *(init:  home · HOME ·  Baby ·  Services ·  hast)*
- `query R_z`: LET ·  Montreal ·  blush · arp ·  Seoul · RET · .cum · (offset  *(init:  Baby ·  Services · HOME ·  hast · AVE)*

**Top keys:**

-  is, it was a long time coming -- his⟪ racism⟫ was an
-  of Crimes Against Tourists⏎⏎This guide addresses tourist⟪ crime⟫, beginning
-  each section of the article. I definitely do think⟪ solar⟫ energy and
- ⏎⏎One feature that I really wanted in a standing⟪ desk⟫ is some
-  a tendency to be more prone to develop tension-type⟪ headaches⟫ more easily
-  is the train wreck that happens when everyone starts to⟪ sing⟫. But
- fy everyone if you're going to be a family⟪ restaurant⟫. It
-  an engaging young couple, who happen to have intellectual⟪ disabilities⟫.⏎⏎Gab

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  article. I definitely do think solar energy⟦ and⟧  →   turns out that this solar tiny⟪ house⟫ article  (0.73, h7)
-  the middle of people wanting to start a⟦ war⟧  →   of people wanting to start a⟪ war⟫.  (0.69, h7)
-  a companion piece to last year’s Master⟦ of⟧  →   to continue the series on game⟪ writing⟫ on  (0.33, h7)
-  section where Huxley discusses the role⟦ and⟧  →  ldous Huxley on⟪ propaganda⟫ and  (0.55, h7)
- hood of the World Bloggers Award⏎⏎⟦I⟧  →  hood of the World Bloggers⟪ Award⟫⏎⏎  (0.71, h7)
- th Birthday!⏎⏎On April 1st⟦,⟧  →  Gracen's 4th⟪ Birthday⟫!⏎⏎  (0.85, h7)

#### L9 kv3 c40 (head h6) — work 0.029, rate 0.505 | cos(k, init)=0.59, cos(q, init)=0.53, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`:  ----------------------------------------------------------------------\n · UserDefaults · _estimators · ungeons ·  KeyboardInterrupt · """\n\n\n · ()))\n\n · …\n\n\n  *(init: enny ·  exec · ASSWORD · neighbors · _DELAY)*
- `key S_z`: Delayed · .drawRect · Scoped · isky · _fetch · .Integer ·  Widgets · $headers  *(init: neighbors · ummer · _rooms · edelta ·  exec)*
- `key R`: tier ·  anecd · enti ·  you · —if ·  from · —you ·  ben  *(init:  my · ogi ·  myself ·  again · allback)*
- `key R_z`:  anecd · tier ·  ben · enti · —if ·  assumptions · =o ·  Bolton  *(init: ogi ·  arranging · isi ·  you ·  my)*
- `query S`:  freaking ·  supposedly ·  weird ·  plentiful ·  huge ·  hopefully ·  stuff ·  vastly  *(init: _DELAY ·  sex ·  swapping · billing · _servers)*
- `query S_z`:  freaking ·  smelling ·  screaming ·  dripping ·  underwear ·  sweaty ·  wreak ·  selfish  *(init: billing · _PID · feeding · elivery ·  swapping)*
- `query R`:  food ·  ‘ ·  frank ·  either ·  inf · arker ·  eventually ·  big  *(init: *= ·  Hospitality · ailer · apis · 我的)*
- `query R_z`:  food ·  frank ·  Benson ·  ‘ · Large ·  inf · large · arker  *(init:  hospitality · *= ·  Hospitality ·  Kling · adr)*

**Top keys:**

-  link it does not sound applicable at all. The⟪ market⟫ cares very
- .⏎⏎Alternately if you have to do it in⟪ PHP⟫, maybe
-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
-  be sold up being for weeks.⏎⏎A couple of⟪ beginner⟫ exercises for
- 2, then the quantity of water to be further⟪ added⟫ is:⏎⏎⏎⏎⏎⏎
- , and that could mean a position change to left⟪ field⟫ (when
-  her narrow-mindedness and overprotectiveness. Around⟪ the⟫ edges
-  HE ROCKS DA SOCKS!!!⏎⏎But i watched⟪ elimination⟫ episode of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  books you refuse to read?⏎I'll⟦ never⟧  →   any popular books you refuse to⟪ read⟫?⏎  (0.43, h7)
-  the ratio is to be 1 :⟦ ⟧  →   water is 2 : ⟪1⟫.  (0.16, h7)
-  the more calories your body needs even while⟦ searching⟧  →  ⟪G⟫yn  (0.24, h7)
-  shouldn't take you long: Skylanders⟦:⟧  →  ⟪The⟫ Biggest  (0.74, h7)
- .⏎⏎3) "No one can see⟦ the⟧  →  ⟪Thursday⟫,  (0.75, h7)
- . When Tucker scored last night he was⟦ giving⟧  →  ⟪Arm⟫chair  (0.56, h7)

#### L9 kv3 c114 (head h7) — work 0.025, rate 0.417 | cos(k, init)=0.12, cos(q, init)=0.08, cos(k, q)=-0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  It · It · We ·  We ·  we ·  it · They ·  they  *(init: ANTE · STIT · '))\n\n\n · """\n\n\n · _fe)*
- `key S_z`: icularly · \t\t\t\t    · They · \tIt · There · It · 都 · \tit  *(init: ][- · .dist · _pas · Resume · .languages)*
- `key R`:  reason · ’t · ’ve ·  kind ·  seri · aps · ’ll ·  obvious  *(init: ipi · ces · ater · Latest · elfth)*
- `key R_z`:  reason · ’t ·  clear ·  seri · 't ·  obvious · :size · 'h  *(init: ipi · Latest · elfth · aligned · '}))*
- `query S`:  largely ·  freaking ·  hopefully ·  somehow ·  arguably ·  downright ·  supposedly ·  squarely  *(init:  mainly ·  VERY ·  largely ·  somewhat ·  mostly)*
- `query S_z`:  \u200b\u200b ·  largely ·  freaking ·  squarely ·  somehow ·  supposedly ·  reportedly ·  downright  *(init:  SHOULD ·  VERY ·  dear ·  lack · 些)*
- `query R`:  cut ·  contact ·  Mission ·  Cut ·  over ·  outdoors ·  CUT ·  composite  *(init: cola · td · study ·  bout · itur)*
- `query R_z`:  cut ·  CUT ·  Mission ·  Cut ·  contact ·  conducting ·  composite ·  only  *(init: _abort · study · 68 · Agent ·  avant)*

**Top keys:**

-  by the people, and for the people. It⟪ is⟫ crucial that
-  develop 30 stores somewhere else.⏎⏎Q: So⟪ it⟫'s not
-  discovery, because it's how TV works. It⟪'s⟫ what we
- , or salmonella, is too high and it⟪ is⟫ not worth
-  its holdings and a huge number of employees.⏎⏎It⟪'s⟫ recovering from
-  admire the "beautiful black bodies."⏎⏎Yeah, they⟪ certainly⟫ won't
-  find the real problems affecting the Dodgers.⏎⏎While it⟪'s⟫ true that
-  a diverse system (like aquaculture), it⟪ is⟫ more often

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ments feature, a way to recommend connections⟦'⟧  →  ⟪Not⟫ So  (0.80, h7)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.87, h7)
-  To specify which of the sixteen values has⟦ actually⟧  →  ⟪Gain⟫ up  (0.72, h7)
-  to a Server there in order to create⟦/change⟧  →  ⟪Take⟫ the  (0.95, h7)
-  want to transfer Full amount of data(⟦All⟧  →  ⟪Take⟫ the  (0.82, h7)
-  Management⏎⏎One’s perspective determines how they⟦ view⟧  →  ⟪Communication⟫ and  (0.73, h7)

### L9 kv4

#### L9 kv4 c62 (head h8) — work 0.080, rate 0.371 | cos(k, init)=0.11, cos(q, init)=0.36, cos(k, q)=-0.03

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe ·  The · …the ·  the · The · >The ·  THE · nThe  *(init:  missile ·  muslim ·  Manson · (m ·  monsters)*
- `key S_z`:  nuestro · nThe ·  the · .the ·  The · >The · .tests ·  THE  *(init:  missile · atoms · .MAIN ·  tamaño ·  missiles)*
- `key R`:  following ·  same · oretical ·  latter ·  very ·  slightest ·  aforementioned ·  simplest  *(init:  Clay · yk · …”\n\n ·  #\r\n · IOS)*
- `key R_z`:  very ·  same ·  following ·  relatively ·  latter ·  usual ·  somewhat ·  так  *(init:  Clay · (Z · (cv · afa · reiben)*
- `query S`:  looming ·  sheer ·  vastly ·  squarely ·  abound ·  whim ·  freaking ·  moot  *(init:  amazing ·  ASM ·  smash ·  startling ·  Amazing)*
- `query S_z`:  faut ·  stif ·  moot ·  Himal ·  Evel ·  sheer ·  footh ·  inkl  *(init:  ASM ·  missile ·  BAM ·  Manson ·  Amazing)*
- `query R`: , ·  kap ·  Cap ·  and ·  entirely · Cap ·  Ba · cap  *(init:  <-- ·  ..."\n · ..."\n · otta · IOS)*
- `query R_z`: , ·  kap ·  Cap · Cap ·  entirely ·  and ·  Ba · cap  *(init: California ·  Hal ·  <-- ·  California ·  Ba)*

**Top keys:**

-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  and open data, which brought value and purpose to⟪ the⟫ data—
-  have not come across a song that IS tied to⟪ the⟫ series and
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  works. It's what we're used to."⏎⏎⟪The⟫ Martell
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  may behave as invasive species and spread disease.” While⟪ the⟫ fear of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.95, h9)
-  al and social consequences. CHAPTER 20⟦ EM⟧  →  ⟪Gain⟫ up  (0.90, h9)
- ⏎  • Visitor Address⏎    Th⟦orm⟧  →  ⟪•⟫ E  (0.87, h9)
- ," in The Business Professor, updated September⟦ ⟧  →  ⟪Communication⟫ and  (0.96, h9)
- -Timing at Evil Organization⏎Author /⟦ Cher⟧  →  ⟪Chapter⟫   (0.93, h9)
- To the Editor: Gupta et al.⟦ raise⟧  →  ⟪⏎⏎⟫Volume  (0.82, h9)

#### L9 kv4 c112 (head h8) — work 0.056, rate 0.410 | cos(k, init)=0.14, cos(q, init)=0.30, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  })),\n · ?, · __), ·  ?, ·  🙂 · “, · ,\\\n ·  ),\n\n  *(init: .restart · /")\n · \']"). · _gradients · addTo)*
- `key S_z`: ,:, ·  '-', · ?", ·  ?', · __), · -', · ?, · )",  *(init: .addTo · .Focus · addTo · _chg · (progress)*
- `key R`:  especially · ¹ · éré · upert ·  although ·  `[ · /or ·  preferably  *(init: zte · ード · /conf · ffects · edBy)*
- `key R_z`:  especially ·  Mari ·  although · ¹ · éré · [: · .rect ·  importantly  *(init:  dramatically ·  affecting · ード ·  upper · /conf)*
- `query S`:  largely ·  abound ·  vastly ·  squarely ·  strangely ·  supposedly ·  mostly ·  arguably  *(init:  drastically ·  manifestations ·  dramatically ·  sparked ·  distraction)*
- `query S_z`:  plunged ·  hostage ·  dwind ·  vowed ·  squarely ·  sotto ·  damning ·  angst  *(init:  Seasons ·  magnitude ·  timeStamp ·  manifestations ·  temperatures)*
- `query R`:  at · ERM ·  ATT ·  Att · iem ·  favor · onga ·  hosting  *(init:  changes ·  changed ·  change · changes ·  changing)*
- `query R_z`:  ATT ·  at ·  Att · ERM · _att · .att ·  actively ·  fundamentally  *(init:  changes ·  increases ·  changed ·  deterior · changing)*

**Top keys:**

- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
- , they would continue to prioritize cybersecurity and data privacy⟪.⏎⏎⟫Looking back
- Information on the use of egg whites in cocktail recipes⟪⏎⏎⟫Raw eggs
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
- . Peak⏎⏎The Problem of Crimes Against Tourists⟪⏎⏎⟫This guide
-  solar power isn't as simple as you might think⟪.⏎⏎⟫Because I
-  favorite videos, then share those videos with their friends⟪.⏎⏎⟫"It's
- How a large protein complex assembles in a cell⟪.⏎⏎⟫MOL

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Professor, updated September 29, ⟦201⟧  →  ⟪Communication⟫ and  (0.95, h9)
- cherichia coli Cluster Evaluation⏎⏎C⟦ite⟧  →  ⟪⏎⏎⟫Volume  (0.76, h9)
- 5669463776_afe945920⟦c⟧  →  ⟪Say⟫ it  (0.89, h8)
- q. on April 29, ⟦201⟧  →  ⟪Skip⟫ to  (0.77, h9)
-  FRFI 211 Oct / Nov ⟦200⟧  →  ⟪Col⟫omb  (0.84, h9)
- Kurenai January 19, ⟦201⟧  →  ⟪K⟫ur  (0.67, h9)

#### L9 kv4 c115 (head h8) — work 0.035, rate 0.450 | cos(k, init)=0.41, cos(q, init)=0.75, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`:  kinds ·  mainly ·  largely ·  hopefully ·  thing ·  tant ·  today ·  wholly  *(init: ...\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n · """\r\n\r\n · /\n\n\n\n · \n\n\n\n\n\n\n\n)*
- `key S_z`: nad · {\\ · bon · jn · &lt · ód · 지 ·  tant  *(init: _SELF · ;;;; · \n\n\n\n\n\n\n\n\n · //\n ·  zi)*
- `key R`: &quot · \n \n · ...\n\n\n ·  reversal · idget ·  ¦\n\n · &# · soever  *(init: LEASE ·  tonight · ikh · ulle · its)*
- `key R_z`: &quot · \n \n ·  ¦\n\n · eg ·  reversal ·  Array ·  ¦\n ·                       \n  *(init: LEASE · olutely ·  {\n\n ·  tonight ·  Guests)*
- `query S`: """\r\n\r\n · })\r\n\r\n · ...\n\n\n\n\n\n · })\n\n\n · ()},\n · ())\r\n\r\n ·  })\n\n\n · )'],\n  *(init: ',)\n · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n · ;;;; ·  zi ·  unforgettable)*
- `query S_z`: ('+ · ()},\n · ...\n\n\n\n\n\n · ("+ · """\r\n\r\n · ้อ · +","+ · ='#  *(init: ;;;; · gota · .writerow ·  simil ·  zi)*
- `query R`:  bun ·  Born · Born · LEASE · emotion ·  Norm ·  ¦\n ·  ::=  *(init: ou · fer · oure ·  Resident ·  Operation)*
- `query R_z`:  bun ·  Norm · Born ·  Born ·  ¦\n · emotion · LEASE ·  Linda  *(init: ou · fer ·  Linda · -ren ·  nouvelle)*

**Top keys:**

- ⏎⏎The sun sets behind a smokestack in Kansas⟪ City⟫.⏎⏎The
- 0 Bergen⏎⏎proteome dynamics and⟪ control⟫ of prote
-  Go! Here We Go! Rock Lee/Oton⟪a⟫ wa Wak
-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
-  institution with a 2 week history of chills⟪ and⟫ non-product
-  for Problem-Oriented Policing⏎⏎Powerd⟪ by⟫ University at
- )⏎⏎I will find a way⏎To get to⟪ you⟫ some day
- , we were collecting and creating data—and that’s⟪ where⟫ the story

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 't know how I did that. haha⟦ So⟧  →   how I did that. haha⟪ So⟫ I  (0.10, h8)
-  100mg as less didn't work⟦ so⟧  →   I had my dd on cl⟪omid⟫   (0.22, h8)
-  Call of Duty is a perennial beast,⟦ and⟧  →   America and Europe. Call of⟪ Duty⟫ is  (0.36, h8)
-  didn't ENJOY it, but⟦ he⟧  →   he just didn't ENJO⟪Y⟫ it  (0.27, h8)
-  and in the case of the Sanskrit⟦,⟧  →  , the first syllable,⟪ sh⟫i  (0.27, h8)
-  are we gathering data just to gather data⟦?⟧  →   of the organization?⏎  •⟪ Is⟫ the  (0.11, h8)

#### L9 kv4 c83 (head h9) — work 0.026, rate 0.577 | cos(k, init)=0.19, cos(q, init)=0.27, cos(k, q)=-0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  Fetish ·  bluff ·  fetish ·  swirling ·  punk ·  Busty ·  seminar ·  smugg  *(init:  Nest ·  Nixon ·  nex ·  PERF ·  Nico)*
- `key S_z`:  psycopg · ponge · hread · ixmap · reiben · _processors ·  Fetish ·  fprintf  *(init:  Nest ·  Nunes ·  Nico ·  nex ·  NRF)*
- `key R`:  or ·  and · race · /pr · es · 1 · able · riz  *(init: struct · ibles · ence · dev · akest)*
- `key R_z`: /pr · race ·  Pf · Pr ·  relay · /r · able · es  *(init:  dock · .Parser ·  PP · struct · ência)*
- `query S`:  abound ·  largely ·  shy ·  hopefully ·  arguably ·  freaking ·  startling ·  mostly  *(init:  Pres ·  freaking ·  NSF · (prom ·  don)*
- `query S_z`:  soaking ·  shy ·  paycheck ·  prosper ·  abound ·  pioneered ·  healer ·  priceless  *(init: (prom ·  NSF · -prom ·  Pres · prom)*
- `query R`: \xa0 ·  open ·  str ·  recently ·  contact ·  realized ·  only ·  when  *(init:  Strawberry · inst ·  entr ·  gri · redit)*
- `query R_z`:  str ·  literally · \xa0 ·  realized ·  during ·  Wis ·  downs ·  only  *(init:  Strawberry ·  entr · inst ·  Wein ·  gri)*

**Top keys:**

-  similarity may be compatible with point-source spread when genetic⟪ drift⟫ exists within
- elimination of non-functional proteins etc.. Dist⟪ortion⟫ of this
-  suicide by some grotesque means (true to his⟪ Jain⟫ philosophy of
- , OR⏎⏎Center for Problem-Oriented Pol⟪icing⟫⏎⏎Power
-  can lead to disputes, derail negotiations or affect post⟪-transition⟫ plans.⏎⏎
-  But its way more than that too.⏎⏎Take last⟪ Saturday⟫ for instance
-  day⏎⏎For adults⏎⏎For children⏎⏎Energy Vari⟪ance⟫⏎⏎The
-  convincing a bar or restaurant owner that the risk of⟪ illness⟫ is small

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  any popular books you refuse to read?⏎⟦I⟧  →   Are there any popular books you⟪ refuse⟫ to  (0.65, h9)
-  progresses toward dementia and paralysis.⏎⏎Pell⟦agra⟧  →   dementia and paralysis.⏎⏎Pell⟪agra⟫:  (0.86, h9)
- For children⏎⏎Energy Variance⏎⏎The⟦ percent⟧  →  ⏎⏎For children⏎⏎Energy Vari⟪ance⟫⏎⏎  (0.45, h9)
-  want to go again this Sunday (it⟦'s⟧  →   me want to go again this⟪ Sunday⟫ (  (0.73, h9)
-  that Server.⏎⏎Thanks in advanced!!⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.82, h9)
-  But they are mourning his loss of "⟦free⟧  →   Options⏎⏎Donald Sterling, Free⟪ Speech⟫,  (0.78, h9)

### L9 kv5

#### L9 kv5 c18 (head h10) — work 0.153, rate 0.454 | cos(k, init)=0.14, cos(q, init)=0.85, cos(k, q)=-0.06

**Lens reads (trained; init in parentheses):**

- `key S`: :The · nThe · THE · -The · …the · >The · \tthe · —the  *(init: """\r\n\r\n · })\r\n\r\n · ()))\n\n · )]\n\n · })\n\n\n)*
- `key S_z`:  iar ·  Zah ·  Rah · ~~~~~~~~~~~~~~~~ ·  nella ·  ''\r\n · Laugh · EMY  *(init: tbody · .The · :The · -the · ertas)*
- `key R`:  following ·  outset ·  slightest · /container · Kit · kit · urge · —he  *(init: oret · pte ·  aforementioned ·  foregoing · oretical)*
- `key R_z`: Kit ·  outset · /container · (Float · ational · (et · kit ·  Kent  *(init:  aforementioned · oret ·  resulting · pte ·  safest)*
- `query S`:  hopefully ·  freaking ·  abound ·  supposedly ·  arguably ·  understandably ·  lately ·  somehow  *(init:  freaking ·  abound ·  oasis ·  squarely ·  hopefully)*
- `query S_z`:  whim ·  supposedly ·  \u200b\u200b ·  abound ·  Ironically ·  freaking ·  hopefully ·  oasis  *(init:  oasis ·  \u200b\u200b ·  opin ·  Zika ·  efter)*
- `query R`:  Str ·  at ·  overseas ·  using ·  w · asha ·  over ·  research  *(init:  the ·  a ·  freshly ·  living ·  spot)*
- `query R_z`:  Str ·  at ·  w ·  using ·  *** ·  overseas · /w ·  Vis  *(init:  the ·  freshly ·  a ·  Str ·  Vis)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.99, h10)
-  2. HADOOP-126⟦9⟧  →  ⟪Uploaded⟫ image  (0.99, h10)
-  read?⏎I'll never read the Lord⟦ of⟧  →  ⟪This⟫ blog  (0.89, h10)
-  Mass Market Paperback⏎Number of Pages :⟦ ⟧  →  ⟪Read⟫ The  (0.90, h10)
- 2015 Portland, OR⏎⏎Center for⟦ Problem⟧  →  ⟪201⟫5  (0.96, h10)
-  a security flaw in Facebook’s “View⟦ As⟧  →  ⟪Cy⟫ber  (0.93, h10)

#### L9 kv5 c70 (head h10) — work 0.018, rate 0.517 | cos(k, init)=0.12, cos(q, init)=0.12, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  Should ·  Even ·  almost ·  Although ·  installation · maybe ·  ahead ·  wasn  *(init:  transformations · variants · lication · =', ·  "=)*
- `key S_z`:  Even · Even · 118 · even · \tIf · Although · OFFSET ·  Although  *(init: lected · =form ·  init · Rightarrow · lection)*
- `key R`: side · rant ·  CHAPTER · IMIT · _side · sect · teil · OLON  *(init: eko · urm ·  neither · Neither · Both)*
- `key R_z`:  初始化 ·  CHAPTER ·  Initialize ·  initialize ·  dbname · utan · rant ·  SIDE  *(init: Neither ·  "; ·  neither · Both ·  Meth)*
- `query S`:  vastly ·  largely ·  greatly ·  arguably ·  heavily ·  sheer ·  mainstream ·  overwhelmingly  *(init:  burgeoning ·  abound ·  supposedly ·  glorious ·  looming)*
- `query S_z`:  vastly ·  sheer ·  predomin ·  greatly ·  bild ·  standpoint ·  lugar ·  doorway  *(init:  flourish ·  sinister ·  balk ·  burgeoning ·  broader)*
- `query R`:  arbitrarily ·  MIN ·  autour · etting · osa ·  overnight · osas · hol  *(init: ulet · did · .inline ·  cooper ·  Math)*
- `query R_z`:  arbitrarily ·  MIN ·  autour · etting · dde · (Order · osa · hol  *(init: did · .inline ·  Canada ·  did · does)*

**Top keys:**

-  the flowers to identify lilies and orchids.⏎⏎⏎⟪   ⟫ Lilies
-  manufacturing approach could sell similar products at lower prices.⏎⏎⟪In⟫ addition,
- -04-10 15:11⏎⏎   ⟪ So⟫ far,
- ake some Action – Flamin’ Groovies⏎⏎⏎⏎⟪In⟫ my last
- edirected from Luna moth)⏎Jump to: navigation⟪,⟫ search⏎
- 1:  Find your daily activity level:⏎⏎ ⟪ ⟫1.
- ⏎Add New Page⏎⏎Ad blocker interference detected!⏎⏎⏎⏎⟪Oh⟫ boy.
-  learn about it, it would be chaos.⏎     ⟪ However⟫, today

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎The sun sets behind a smokestack⟦ in⟧  →  ⟪New⟫ Research  (0.93, h10)
-  two taps which can fill a tank individually⟦ in⟧  →  ⟪A⟫pt  (0.92, h10)
-  curiosity, it was during the 196⟦0⟧  →  ⟪Saturday⟫,  (0.90, h10)
-  are anchored in liberal traditions; both began⟦ as⟧  →  ⟪Ele⟫ven  (0.88, h10)
- is which generally affects patients in their ⟦40⟧  →  ⟪Thursday⟫,  (0.82, h10)
-  that keeps you up into the wee hours⟦ of⟧  →  ⟪Why⟫ “  (0.93, h10)

#### L9 kv5 c4 (head h10) — work 0.016, rate 0.590 | cos(k, init)=0.25, cos(q, init)=0.37, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  Yup ·  Instead ·  Nin ·  omnip · і · (ad · -( ·  largely  *(init:  δ · ucas · .CONNECT · _acc · 539)*
- `key S_z`: ic · -( · ий · gly · і ·  Tic · ª · NDAR  *(init: >= · remium · _dep ·  Xi · _WS)*
- `key R`: TS ·   \n ·  \n ·  → · mtree ·  => ·  ..., · ص  *(init:  substituted · 38 · \xa0\xa0\xa0\xa0 ·  waved · 64)*
- `key R_z`: TS ·  → ·  <=> ·  => ·  />< ·  .. · mtree · ص  *(init: 38 ·  waved ·  substituted · 64 · 37)*
- `query S`: """\r\n\r\n · """\n\n · """\n\n\n · ')\r\n\r\n · """\n · '))\n\n · ."""\n · ."""\n\n  *(init: """\r\n\r\n · ')\r\n\r\n · })\r\n\r\n · '],\n\n · })\n\n\n)*
- `query S_z`: ',\r\n · """\r\n\r\n · """\n\n · """\n\n\n · """\n · '},\n · =[\n · "),\n  *(init: (),\n\n · mysql · ificacion · nan · vell)*
- `query R`: egov · ttp · hit · etting · pag · put · ev · ord  *(init: elu · April · >? ·  April · orida)*
- `query R_z`: pag · hit · etting · egov · ev · ttp ·  Platt · put  *(init: April ·  f · elu · >? ·  April)*

**Top keys:**

- 2. Very sedentary, with little or⟪ no⟫ strenuous
-  of 17 kgs. of tea is Rs⟪.⟫ 161
-  can escape. The theory of general relativity predicts⟪ that⟫ a sufficiently
-  prying at your front door. They are trying⟪ to⟫ break into
- ia⏎Phylum: Arthropoda⏎Class⟪:⟫ Insect
-  signals across axonal-dendric connections known as⟪ syn⟫apses.
-  a cryptocurrency is a digital currency, designed to function⟪ as⟫ a means
-  for AC, all our appliances are designed to run⟪ on⟫ AC too

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to it, and we know, yes⟦ we⟧  →  iler than LET. For we⟪ know⟫ that  (0.37, h11)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.99, h10)
- 'm the minority in this situation! Don⟦'t⟧  →  . I know I'm the⟪ minority⟫ in  (0.27, h10)
-  • Status: Closed⏎    • Priority⟦:⟧  →   Status: Closed⏎    •⟪ Priority⟫:  (0.95, h11)
-  to the spinal cord and controls survival functions⟦,⟧  →  ⟪Brain⟫ Injury  (0.41, h10)
-  average adult energy requirements:⏎⏎Example Energy Needs⟦ Example⟧  →  ) above⏎⏎The daily int⟪akes⟫ are  (0.13, h10)

#### L9 kv5 c72 (head h10) — work 0.015, rate 0.616 | cos(k, init)=0.13, cos(q, init)=0.41, cos(k, q)=-0.02

**Lens reads (trained; init in parentheses):**

- `key S`: !!!! ·  PLC ·  Yug · !!!!! · 558 ·  Viktor ·  Lego ·  revel  *(init:  effortless ·  impactful ·  undeniable ·  understandably ·  looming)*
- `key S_z`: .Println ·  Yug · 558 · !!!!! · ego · .unwrap ·  PEM · 038  *(init:  effortless ·  predictable ·  effortlessly ·  eliminating ·  undeniable)*
- `key R`: fter ·  where · partment · ager · owie ·  among ·  being · 见  *(init: chk · mmc · cue · pie · MOOTH)*
- `key R_z`: fter ·  how ·  the · ager · partment · owie ·  this ·  where  *(init: mmc · chk · cue · MOOTH ·  Validator)*
- `query S`:  abound ·  anymore ·  supposedly ·  freaking ·  kinda ·  HUGE ·  basically ·  truly  *(init:  ironically ·  glorious ·  ultimately ·  arguably ·  largely)*
- `query S_z`:  anymore ·  touted ·  supposedly ·  abound ·  admittedly ·  HUGE ·  purposely ·  echoed  *(init:  specializing ·  praising ·  finalize ·  blessing ·  prioritize)*
- `query R`: oin · alt · kip · ikel · gers ·  ours · let · arp  *(init: irit · asma · иг ·  nuit · gis)*
- `query R_z`: oin · .isdigit · alt · kip · gers ·  slap · _OK · "^  *(init: irit ·  nuit · иг · gis · asma)*

**Top keys:**

-  the place of clean air. The house was on⟪ fire⟫!⏎Rec
-  the Hockey Canada beat stop using that phrase "Canadian⟪ soil⟫" once
-  these days if you are an avid fan of cocktails⟪.⟫ In many
-  Ward 6.⏎⏎There are already five people in⟪ there⟫.⏎Among
-  at Muse, an arts center for the mentally challenged⟪.⟫ Remi
- . But they are mourning his loss of "free⟪ speech⟫."⏎⏎⏎Yeah
-  Todd's LinkedIn profile, which has several dozen endorsements⟪.⟫ The top
-  500 million customers of the Marriot hotels exposed⟪.⟫ As details

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  in (2), (3) or⟦ (⟧  →  , housekeeping, salesperson⟪⏎⟫   (0.17, h11)
-  quickly.⏎⏎Activision, on the other⟦ hand⟧  →   ⏎⏎EA is a shotgun⟪.⟫ They  (0.53, h11)
- istic culture, and myriad potential victims.⏎⟦ ⟧  →   generally involve one of several scenarios⟪:⏎⏎⟫   (0.29, h11)
-  a leader in the furniture market. The⟦ third⟧  →  .Guillermo’s second⟪ option⟫ came  (0.45, h11)
-  people, every weight is gyno⟦ nipples⟧  →  Gyno nipples fat inverted⟪⏎⏎⟫types  (0.72, h11)
- "People don't search Youtube for veteran info⟦,"⟧  →  ell, CEO of the company⟪.⟫ "  (0.40, h11)

### L9 kv6

#### L9 kv6 c9 (head h13) — work 0.292, rate 0.513 | cos(k, init)=-0.03, cos(q, init)=0.35, cos(k, q)=-0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  largely ·  mainly ·  oddly ·  mostly ·  strangely ·  recently ·  arguably  *(init: ้อ · ['__ · """\n\n\n · allo · ilit)*
- `key S_z`:  hoped · whether ·  moreover ·  suddenly ·  closely ·  sooner ·  luckily ·  notably  *(init: "The ·  الت · “The · hdl · ogra)*
- `key R`:  \n · ondon · -date · ansom · anton ·  ink · egov ·  indef  *(init: -required · mentioned · ickest · aviest ·  Elo)*
- `key R_z`:  \n · ondon ·  ink · -date · _EXISTS · ansom ·  incompatible ·  ups  *(init: -required · mentioned · ickest ·  Elo · aviest)*
- `query S`:  largely ·  abound ·  mostly ·  squarely ·  supposedly ·  vastly ·  ostensibly ·  arguably  *(init:  instructed ·  intim ·  intimacy · (the ·  detergent)*
- `query S_z`:  ostensibly ·  squarely ·  abound ·  Ironically ·  decidedly ·  supposedly ·  atroc ·  eclectic  *(init:  distr · Installed ·  intim ·  distancing · (strip)*
- `query R`:  only ·  dec ·  research ·  living ·  and ·  resident ·  either ·  dav  *(init: urer · ariat · izi ·  whatever ·  following)*
- `query R_z`:  only ·  dec ·  dav ·  and ·  automatically · CV ·  Burgess ·  at  *(init: urer · izi · aptic · D · ariat)*

**Top keys:**

-  00⏎⏎The cost of 15 kgs⟪.⟫ of sugar
-  TV console hack⏎⏎⏎⏎  • IKEA LACK⟪ TV⟫ unit.
-  ⏎⏎1. What is your favorite book to⟪ movie⟫ adaptation?⏎
-  what I've read your body might react slightly better⟪ taking⟫ them in
- ast and rosehill. Not to mention players here⟪ before⟫ Burke arrived
-  3 timeframes to roughly gauge bias of market⟪ now⟫. Similarly
-  that a sufficiently compact mass will deform spacetime to⟪ form⟫ a black
- , Kuldip launched into Jee Karda⟪ from⟫ Singh is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Johnson, J. R. (200⟦7⟧  →  ⟪⏎⏎⟫Volume  (0.90, h12)
-  express or implied, is given in connection⟦ with⟧  →  ⟪Learn⟫ About  (0.96, h13)
-  Ebisu Chuugaku — solarblade⟦ @⟧  →  ⟪K⟫ur  (0.94, h12)
- ing/⏎⏎Other suggestions?⏎⏎share¦im⟦prove⟧  →  ⟪Take⟫ the  (0.96, h12)
- adoop Common⏎  2. H⟦ADO⟧  →  ⟪Uploaded⟫ image  (0.99, h12)
- , updated September 29, 201⟦9⟧  →  ⟪Communication⟫ and  (0.92, h13)

#### L9 kv6 c95 (head h12) — work 0.074, rate 0.459 | cos(k, init)=0.21, cos(q, init)=0.26, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`:  thus ·  nevertheless ·  thereby ·  however ·  moreover ·  therefore ·  Thus · however  *(init: ém · rowse · adal · rne · -db)*
- `key S_z`:  hoc ·  however ·  Thus ·  moreover · etheless ·  although ·  thereby ·  though  *(init: -db · ophile · peaker · neas · rowse)*
- `key R`: rix ·  brace · ți ·  Erg ·  Interview · IBC · öt · Interview  *(init:  gad ·  they · uggle ·  Stall · lon)*
- `key R_z`: IBC ·  brace · illac · Interview · ți · 901 · anio ·  Interview  *(init:  gad · (bit · ternal ·  Stall ·  SIX)*
- `query S`:  understandably ·  supposedly ·  hopefully ·  somewhat ·  largely ·  abound ·  vastly ·  greatly  *(init:  useful ·  somewhat ·  migrant ·  peque ·  dou)*
- `query S_z`:  supposedly ·  admittedly ·  somewhat ·  unnecessarily ·  thereby ·  fortunately ·  decidedly ·  exceedingly  *(init:  demonstr ·  peque ·  dou ·  useful ·  migrant)*
- `query R`: :\n\n · :\n\n\n · :\n\n\n\n · :\r\n\r\n ·  thus · :< · ):\n\n · ():\n\n  *(init: Categories · Subset · aths ·  INCLUDING · gee)*
- `query R_z`: :\n\n · :\n\n\n\n ·  thus · :\n\n\n · :\r\n\r\n · :< · ::\n\n · ):\n\n  *(init: Categories ·  subsets · Subset · Which · gee)*

**Top keys:**

- Information on the use of egg whites in cocktail recipes⟪⏎⏎⟫Raw eggs
- uxley on propaganda and why we fall for it⟪⏎⏎⟫Reading through
- . Peak⏎⏎The Problem of Crimes Against Tourists⟪⏎⏎⟫This guide
-  important issues regarding molecular profiling as an epidemiologic tool⟪ (⟫1).
-  "The poor you will always have with you ...⟪ "⟫ -- Matthew
-  relationship between her son and the young woman from developing⟪.⏎⏎⏎⟫One of
-  human-induced climate change is killing humans around the world⟪.⏎⏎⟫More than
- , his attitude towards women aren't wellknown and⟪ second⟫, none

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , Slovakia, for next week's Ivan⟦ H⟧  →  ⟪Wednesday⟫,  (0.93, h13)
-  (75%) are found in the sub⟦mand⟧  →  ⟪Select⟫ Page  (0.98, h13)
- In how many different ways can the letters⟦ of⟧  →  ⟪A⟫pt  (0.89, h13)
- secta⏎Order: Lepid⟦opt⟧  →  ⟪Act⟫ias  (0.94, h13)
-  Jewels⏎⏎Key Concepts⏎Three marks⟦ of⟧  →  ⟪Psych⟫ology  (0.94, h13)
-  OR⏎⏎Center for Problem-Oriented⟦ Pol⟧  →  ⟪201⟫5  (0.96, h13)

#### L9 kv6 c96 (head h13) — work 0.045, rate 0.514 | cos(k, init)=0.45, cos(q, init)=0.46, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  striving ·  want ·  wants ·  owning · -buy ·  growth ·  wanting ·  hoped  *(init:  scouting ·  capitalism ·  sacrifice ·  insurgency ·  insurance)*
- `key S_z`: -buy · ngthen · -save · pute ·  Fix · _growth · fault · cue  *(init:  scouting ·  settlement ·  insurance ·  dependency · science)*
- `key R`: amel · ' · ense ·  vs · assen · enses · ?\n · stin  *(init: wear · mek · hift · \xa0 · flix)*
- `key R_z`: ivel · uncan ·  El · rophy · iosk ·  multiplier · /off · .basic  *(init: mek · wear · flix · 913 · WS)*
- `query S`:  hopefully ·  merely ·  solely ·  somehow ·  largely ·  freaking ·  supposedly ·  truly  *(init:  astounding ·  startling ·  ostensibly ·  somewhat ·  stagnant)*
- `query S_z`:  merely ·  speculate ·  healer ·  solely ·  somehow ·  itself ·  supposedly ·  only  *(init:  ascend ·  insensitive ·  consolation · /icon ·  consulate)*
- `query R`:  actually ·  blind ·  off ·  merely ·  just ·  pregnant · ...\n ·  simply  *(init:  only ·  when · abb ·  favor ·  directly)*
- `query R_z`:  blind ·  actually ·  merely ·  just ·  simply ·  off ·  Blind ·  pregnant  *(init:  only ·  when · abb ·  favor ·  directly)*

**Top keys:**

-  At times the two countries have 'agreed to⟪ disagree⟫,' settling
- )⏎  8. Hobo Brazil (Less⟪ Vocal⟫)⏎ 
-  10 bloggers.⏎5. Set 10 new⟪ questions⟫ for your
- . Wait ...⏎⏎Are Sports Leagues or Teams Public⟪ Entities⟫?⏎⏎You
-  pages.⏎Academic literature review⏎  • Show⟪ author⟫(s)
-  Energy Needs⏎You are very active Higher You are⟪ inactive⟫ Lower
-  to specify your model and data used to run back⟪ tests⟫ over.
-  about your build.⏎⏎9 Reasons to Re⟪consider⟫ Building 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎Histapenia – copper excess⏎⟦Hist⟧  →  -gluten sensitivity⏎Histap⟪enia⟫ –  (0.87, h13)
-  And let me just tell you it was⟦ well⟧  →  ⟪Wednesday⟫,  (0.94, h13)
-  books you refuse to read?⏎I'll⟦ never⟧  →   any popular books you refuse to⟪ read⟫?⏎  (0.52, h13)
-  Jesus a compliment by saying "You must⟦ be⟧  →  ⟪Thursday⟫,  (0.70, h13)
-  adult energy requirements:⏎⏎Example Energy Needs Example⟦ Energy⟧  →   adult energy requirements:⏎⏎Example Energy⟪ Needs⟫ Example  (0.61, h12)
-  transits point to sadness? Look for⟦ a⟧  →   it look happy? Choose a⟪ Jupiter⟫ transit  (0.52, h13)

#### L9 kv6 c10 (head h12) — work 0.022, rate 0.512 | cos(k, init)=0.26, cos(q, init)=0.26, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`:  obtains ·  newer ·  namely ·  thats ·  wells · their ·  differs ·  Adds  *(init: whose ·  hugely ·  tiny ·  astounding ·  intensely)*
- `key S_z`:  新 ·  compares · _yes · Adds ·  ihre ·  若 · -called · trieve  *(init: whose · Its · their ·  Its · Their)*
- `key R`:  aup ·  McB ·  arm · otropic ·  another · arm · ien · night  *(init: bject · iative · Filed · yet · ..\n\n)*
- `key R_z`:  aup ·  McB ·  arm ·  sack · otropic ·  Turkey · Another ·  another  *(init: ..\n\n · essional · bject ·  constellation · iative)*
- `query S`:  arguably ·  largely ·  vastly ·  folks ·  abound ·  hopefully ·  wildly ·  supposedly  *(init: \tthe · …the ·  THIS · their ·  Its)*
- `query S_z`:  thwart ·  sheer ·  were ·  soak ·  pew ·  wohl ·  prevail ·  cleanly  *(init: \tthe · …the ·  its · their ·  Their)*
- `query R`:  something ·  basically ·  completely · fully ·  an ·  fully ·  actually ·  entirely  *(init:  particular ·  latter ·  situation ·  admittedly ·  idea)*
- `query R_z`:  something ·  completely ·  basically ·  fully ·  an ·  entirely ·  just ·  not  *(init:  particular ·  admittedly ·  latter ·  exact ·  situation)*

**Top keys:**

-  tend to wander around before finally settling on eating the⟪ particular⟫ plant they
-  website and Apps suffered the “sophisticated⟪”⟫ attack.
-  Needs Example Energy Needs⏎You are very active Higher⟪ You⟫ are inactive
- amens within each flower. Some species have three⟪,⟫ but this
-  Los Angeles, San Francisco or Seattle, try building⟪ [⟫a store
-  (1 in 1,000), storm-related⟪ (⟫1 in
-  skin, or peeling soaked wet textile items off⟪ said⟫ skin.⏎⏎
-  causes headaches, vomiting, dizziness and problems remembering⟪ or⟫ concentrating.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of three sepals and a whor⟦l⟧  →   flowers contain a whorl⟪ of⟫ three  (0.91, h12)
- ization about the present, and especially an⟦ obsessive⟧  →   Our thoughts are principally an obsessive⟪ concern⟫ with  (0.85, h12)
- , including in a recent (and a⟦ second⟧  →   before, including in a recent⟪ (⟫and  (0.59, h12)
-  Needs⏎You are very active Higher You⟦ are⟧  →   Example Energy Needs⏎You are⟪ very⟫ active  (0.81, h12)
-  already been wishing for or perhaps an unw⟦elcome⟧  →   your Venus is really a welcome⟪ experience⟫ that  (0.82, h12)
-  Furthermore, we focused on examining the vari⟦-⟧  →  High density environments Their person-⟪ al⟫ and  (0.84, h12)

### L9 kv7

#### L9 kv7 c87 (head h14) — work 0.065, rate 0.509 | cos(k, init)=0.27, cos(q, init)=0.45, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  obsession ·  swirling ·  imprison ·  vampires ·  vampire ·  believable ·  erotic ·  cornerstone  *(init:  NFL ·  Europe · NFL ·  NBA ·  Germany)*
- `key S_z`:  Venezuel ·  volcan ·  vampires ·  vampire ·  Bulgaria ·  Romanian ·  Vampire ·  Blowjob  *(init: NFL ·  NFL · ifdef · Germany ·  Hague)*
- `key R`:  and · /L ·  (\n\n · -based · ist ·  analogue · /sn · -aff  *(init: 's ·  itself ·  where ·  national · acks)*
- `key R_z`:  and · -based · /L ·  analogue · -oriented · -aff · -focused · staff  *(init: 's ·  multid ·  national ·  prem ·  Prem)*
- `query S`:  squarely ·  rampant ·  abound ·  arguably ·  freaking ·  burgeoning ·  sadly ·  vastly  *(init:  arguably ·  harsh ·  squarely ·  heavily ·  desperately)*
- `query S_z`:  iç ·  squarely ·  meddling ·  swirling ·  thwart ·  greed ·  respectfully ·  sincer  *(init:  percussion ·  arguably ·  uphold ·  rulings ·  assigned)*
- `query R`: king · ne ·  sai · GD · asa ·  queen ·  material ·  stride  *(init:  national ·  ward ·  global ·  House ·  nationally)*
- `query R_z`: GD · +offset · ne · EL · king ·  stride · aja ·  sai  *(init:  national ·  ward ·  nationally ·  federal ·  global)*

**Top keys:**

- . When Uranus strikes you know it! In⟪ astrology⟫ Uranus
-  of “Schizophrenia”⏎⏎Excerpted from⟪ Nutrition⟫ and Mental
-  pleased to announce the launch of their Indieg⟪ogo⟫ project for
-  primarily in budding ye⟪ast⟫ and 
-  each section of the article. I definitely do think⟪ solar⟫ energy and
-  is, it was a long time coming -- his⟪ racism⟫ was an
-  not come across a song that IS tied to the⟪ series⟫ and is
-  the place of clean air. The house was on⟪ fire⟫!⏎Rec

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  below courtesy of Ben Root from the awesome⟦ Home⟧  →  ⟪Note⟫ from  (0.56, h15)
-  users."⏎⏎Martell Brothers Studios' Ind⟦ieg⟧  →   launch of their Indieg⟪ogo⟫ project  (0.72, h14)
-  and its moment, and then it pulls⟦ the⟧  →   other hand, is a sniper⟪ rifle⟫.  (0.35, h14)
-  is living together at Fraser's Ridge.⟦ Jamie⟧  →   together at Fraser's Ridge.⟪ Jamie⟫ gets  (0.57, h14)
- Schizophrenia”⏎⏎Excerpted from⟦ Nutrition⟧  →  ⟪Thursday⟫,  (0.66, h15)
-  of not knowing your time and space in⟦ pro⟧  →  ⟪Arm⟫chair  (0.35, h15)

#### L9 kv7 c50 (head h15) — work 0.030, rate 0.547 | cos(k, init)=0.37, cos(q, init)=0.36, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  postpon ·  wizards ·  prostit · STIT · _estimators ·  Psychiat · Delay ·  humiliating  *(init: umno ·  examinations · )):\r\n ·  Symptoms ·  exam)*
- `key S_z`: wargs · .keywords · .VERSION · .attrib ·  prostit · .Dialog ·  postpon · _estimators  *(init: 技 · pekt · _MR ·  exam ·  Exam)*
- `key R`:  and ·  yet ·  or ·  but ·  that ·  against ·  when ·  themselves  *(init: asc ·  pe · nez ·  developing ·  exile)*
- `key R_z`:  and ·  when ·  that ·  yet · aic · ocus ·  kun ·  but  *(init: asc · (output ·  Cast ·  strat ·  pe)*
- `query S`:  freaking ·  sparkle ·  startling ·  abound ·  literally ·  speculated ·  largely ·  folks  *(init:  meat ·  heavily ·  specifically ·  directly ·  theoretically)*
- `query S_z`:  unmistak ·  teamed ·  earned ·  splice ·  ego ·  sparkle ·  selfie ·  strapped  *(init:  expos ·  meat ·  uncert ·  Reve ·  nude)*
- `query R`: \xa0 ·  co ·  actually · \xa0\n ·  bread ·  h ·  if · onne  *(init:  actual ·  Actual · _actual · Actual · /sys)*
- `query R_z`:  co · vanized ·  bread ·  if ·  actually · -wise ·  Paz ·  h  *(init:  actual · _actual ·  Actual · /sys · Actual)*

**Top keys:**

- , we often misinterpret it as accessing the after⟪life⟫. But
-  against suspects, wishing to avoid problems or a return⟪ trip⟫.6
-  person spends 65 per cent of his capital on⟪ machines⟫ and 
-  his health issues. While he's been on the⟪ DL⟫, 
-  socially conscious, running a school for impoverished kids in⟪ India⟫.⏎⏎Martin
-  was not only efficient but was also effective in reducing⟪ errors⟫ and costs
- . Each comes with a different cost and level of⟪ assurance⟫ that the
- rusted across his sternum. The microscopic media⟪ attention⟫ puts on

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Professor, updated September 29, ⟦201⟧  →  ⟪Communication⟫ and  (0.92, h14)
-  (Redirected from Luna moth)⏎⟦Jump⟧  →  ⟪Act⟫ias  (0.80, h14)
- The introduction of what is for all intents⟦ and⟧  →   introduction of what is for all⟪ intents⟫ and  (0.84, h14)
- IRE) -- 12/26/⟦201⟧  →  ⟪Crow⟫dfunding  (0.78, h14)
-  wiki⏎Add New Page⏎⏎Ad blocker⟦ interference⟧  →  ⟪Arm⟫chair  (0.66, h14)
- ies!⏎⏎⏎Saturday, November 8,⟦ ⟧  →  ⟪This⟫ blog  (0.88, h14)

#### L9 kv7 c75 (head h15) — work 0.024, rate 0.423 | cos(k, init)=0.39, cos(q, init)=0.68, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  mainly ·  largely · \tthe ·  hefty ·  albeit ·  major ·  sadly  *(init:  the ·  The · The · the ·  )),\n)*
- `key S_z`:  \u200b\u200b · ’s ·  Yet · ’re ·  major · 's · beit · ’  *(init:  the · the ·  The · The · \tThe)*
- `key R`:  following ·  contrary ·  &# · thin ·  hypnot · oy ·  searched · annel  *(init: ”— ·  perfectly · encent ·  richest ·  following)*
- `key R_z`:  contrary ·  hypnot · '}}\n · thin · lid · annel · ('/') · (et  *(init:  perfectly · chr · encent ·  richest ·  following)*
- `query S`:  abound ·  squarely ·  downright ·  vastly ·  supposedly ·  blatantly ·  largely ·  hopefully  *(init:  abound ·  cleanly ·  blatantly ·  vastly ·  squarely)*
- `query S_z`:  squarely ·  abound ·  thwart ·  horrend ·  intertw ·  cleanly ·  downright ·  convinc  *(init:  corrobor ·  cleanly ·  intertw ·  abound ·  marvelous)*
- `query R`:  over ·  overt ·  impl ·  « ·  entirely ·  almost · ERM ·  too  *(init:  over · , ·  followed ·  almost ·  [)*
- `query R_z`:  over ·  almost ·  impl ·  entirely ·  overt ·  « · -over · ERM  *(init: , ·  over ·  waved ·  almost ·  wag)*

**Top keys:**

-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  have not come across a song that IS tied to⟪ the⟫ series and
-  causing widespread damages to enterprises. The truth is that⟪ the⟫ nature of
-  sun sets behind a smokestack in Kansas City.⏎⏎⟪The⟫ sun sets
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ies!⏎⏎⏎Saturday, November 8,⟦ ⟧  →  ⟪This⟫ blog  (0.88, h14)
-  Professor, updated September 29, ⟦201⟧  →  ⟪Communication⟫ and  (0.92, h14)
-  • Component/s: None⏎    •⟦ Labels⟧  →  ⟪Uploaded⟫ image  (0.70, h14)
-  cerevisiae. eLIFE.⟦ ⟧  →  ⟪•⟫ E  (0.74, h14)
- IRE) -- 12/26/⟦201⟧  →  ⟪Crow⟫dfunding  (0.78, h14)
-  cause" is a better term. ⟦1⟧  →  ⟪Thursday⟫,  (0.54, h14)

#### L9 kv7 c125 (head h14) — work 0.018, rate 0.467 | cos(k, init)=0.58, cos(q, init)=0.69, cos(k, q)=+0.48

**Lens reads (trained; init in parentheses):**

- `key S`:  mankind ·  rivers ·  societal ·  urban ·  religions ·  nation ·  nations ·  Britain  *(init:  Auschwitz ·  murdering ·  pelic · .BigInteger ·  gastric)*
- `key S_z`:  sociale · ankind · _countries ·  rivers · oples · tryside ·  nations ·  hommes  *(init:  Auschwitz ·  ACPI · (machine · (TEXT · (binary)*
- `key R`: /social · /people ·  living · -related · ankind · /world ·  alike ·  love  *(init: -related ·  için · Difficulty · ankind · related)*
- `key R_z`: /people · crime · /social · -related ·  living · /world · xae ·  love  *(init: -related ·  için · Difficulty ·  Patri · Angle)*
- `query S`:  cities ·  mankind ·  agricult · Cities ·  oceans ·  buildings ·  citizens ·  lakes  *(init:  mother ·  chemicals ·  ail · mother ·  Manual)*
- `query S_z`: .getBytes · Dans · Cities ·  agricult · .Drawing · .free · 西 · ()*  *(init:  ail · .getBytes · mother · .Deep ·  fopen)*
- `query R`: social ·  social · /social ·  societal · elan ·  ageing · Social · ukes  *(init: astr ·  sexually · ич · ours · ash)*
- `query R_z`: /social · social ·  societal · elan · aising ·  cha ·  hors ·  autre  *(init: astr ·  sexually · Passwords · ич · ash)*

**Top keys:**

-  relaxed and off guard—and sometimes careless—while on⟪ vacation⟫. Finally
-  it has been there since the advent of Man and⟪ India⟫ is no
- dynamics and control of proteostasis⏎⏎Each⟪ cell⟫ must
-  is in favor of having no one trained to confront⟪ crime⟫ and law
-  black hole is only likely to result from a heavyweight⟪ star⟫ whose rem
-  Eisenhower administration's pursuit of Arab support for a Middle⟪ East⟫ security pact
-  the Canadian Armed Forces was popularly presented as “⟪peace⟫keepers.”
-  used to suggest that nothing should be done for the⟪ poor⟫ on a

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  been there since the advent of Man and⟦ India⟧  →   since the advent of Man and⟪ India⟫ is  (0.70, h14)
-  false claim that Canadians owe their “lib⟦erty⟧  →   that Canadians owe their “lib⟪erty⟫”  (0.86, h14)
-  said Carey. "I'm a ⟦60⟧  →   Works, a project to provide⟪ veterans⟫ with  (0.50, h14)
-  include⏎⏎Factors Contributing to Crimes Against⟦ Tour⟧  →   Tourists⏎⏎This guide addresses⟪ tourist⟫ crime  (0.53, h14)
-  supported three coups d'etat in⟦ Latin⟧  →   coups d'etat in⟪ Latin⟫ America  (0.53, h14)
-  or standing work e.g. waiter,⟦ house⟧  →   or standing work e.g.⟪ waiter⟫,  (0.30, h14)

### L14 kv0

#### L14 kv0 c66 (head h0) — work 0.068, rate 0.546 | cos(k, init)=0.46, cos(q, init)=0.65, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`:  catchy ·  officially ·  founding ·  afflict ·  foreigners ·  indoors ·  Danger ·  exotic  *(init:  badass ·  charismatic ·  artifact ·  afflict ·  adamant)*
- `key S_z`: Inside ·  Inside ·  Danger ·  indoors ·  inside · Danger ·  practicing ·  afflict  *(init:  deputy ·  Deputy · operand ·  tracer ·  casualty)*
- `key R`:  &# · &# ·  `` · \x08 · \\_ · &nbsp ·  \\$ ·  ``(  *(init: vers · centre · athlon · <!-- · ?\n\n\n\n)*
- `key R_z`:  &# · \x08 · \\_ ·  `` ·  erectile · &# ·  \\$ ·  ``(  *(init: vers · centre · <!-- · athlon · ?\n\n\n\n)*
- `query S`:  freaking ·  largely ·  arguably ·  vastly ·  abound ·  squarely ·  supposedly ·  looming  *(init:  freaking ·  badass ·  rampant ·  downright ·  squarely)*
- `query S_z`:  worldly ·  blindly ·  purely ·  magically ·  supposedly ·  officially ·  ubiquitous ·  ironically  *(init: owntown ·  Trio ·  Downtown ·  patented ·  dormant)*
- `query R`:  entr ·  \u200b ·  […]\n\n · utex ·  \xad ·  cbd · ouce · ¶  *(init:  Intervention · bor · walker ·  » · tal)*
- `query R_z`:  entr ·  […]\n\n · ouce ·  \xad · utex ·  \u200b ·  cbd · ¶  *(init: walker ·  Intervention · atinum · tal · bor)*

**Top keys:**

- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
-  of ⏎      time. The mentioning of the command⟪ sends⟫ shivers
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  I turn and run off in the direction of the⟪ news⟫ tower.⏎
-  Luna Moth, Megan McCarty141.jpg⏎⟪Act⟫ias l
- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
- ishly and achieve great heights beyond imagination. Tru⟪ Def⟫ and Trev
- Y⏎Site Menu ▼⏎⏎Crimes Against⟪ Tour⟫ists⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  reposted it below.⏎⏎  • So⟦ya⟧  →  Soya Isoflav⟪ones⟫⏎⏎  (0.35, h0)
-  police represent.⏎⏎The people who cry,⟦ “⟧  →  Why “⟪Def⟫und  (0.51, h0)
-  such vac- cines have how does⟦ binary⟧  →  IGHER FUNCTIONS A study binary⟪options⟫ brokers  (0.29, h0)
- ARUTO, but I have not come⟦ across⟧  →   Rock Lee⏎⏎I’ve reviewed⟪ themes⟫ for  (0.81, h0)
-  Just the past two weeks alone, Tr⟦u⟧  →   heights beyond imagination. Tru⟪ Def⟫ and  (0.42, h0)
-  and office furniture section, I found this⟦ adjustable⟧  →  Simple Adjustable⟪ Standing⟫ Desk  (0.49, h0)

#### L14 kv0 c115 (head h0) — work 0.044, rate 0.494 | cos(k, init)=0.88, cos(q, init)=0.63, cos(k, q)=-0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  utilizes ·  showcases ·  captivating ·  innovations ·  eliminates ·  meticulous ·  portraying ·  narratives  *(init:  complexities ·  eliminates ·  utilizes ·  uncertainties ·  invalidated)*
- `key S_z`:  dissatisfaction · overrides · ruptions ·  uncertainties ·  eliminates ·  investigates · qualities ·  validates  *(init:  uncertainties · overrides ·  eliminates · .Unsupported · ruptions)*
- `key R`: heets · hift · ities · s · ize · ized · ession · heet  *(init: heets · s · heet · chaft · hift)*
- `key R_z`: heets · chaft · IZE · ession · hift · heet · s · ized  *(init: heets · ROKE · heet · ail · chaft)*
- `query S`:  somehow ·  abound ·  freaking ·  purely ·  rampant ·  whatsoever ·  vastly ·  Somehow  *(init:  freaking ·  rampant ·  abound ·  looming ·  purely)*
- `query S_z`:  corres ·  secara ·  scaler ·  visceral ·  pouvoir ·  quelle ·  vero ·  Flesh  *(init:  purposely ·  internally ·  irresponsible ·  disrespectful ·  blindly)*
- `query R`:  priorit ·  nightly · auce · ivic ·  covert ·  ..."\n\n ·  literally ·  Impl  *(init:  [...]\n\n · ito · vant ·  arose · =end)*
- `query R_z`:  priorit · ivic · auce ·  nightly ·  ..."\n\n ·  TBD ·  Santos ·  ..."\n  *(init: vant ·  [...]\n\n · ito · .Many ·  arose)*

**Top keys:**

-  Our thoughts are principally an obsessive concern with past,⟪ conceptual⟫ization about
-  from compression camouflage and other binding to Nice Breast R⟪ival⟫ and Chest
-  recipe. But bringing back the raw egg, by⟪ convincing⟫ a bar
-  handler threads, the total elapsed time taken by FS⟪Names⟫ystem.get
-  grotesque means (true to his Jain philosophy of⟪ inward⟫ly directed
-  a different value in mind than potential buyers, family⟪ successors⟫, financial
-  -- Recent acquisitions between major players such as Speedway,⟪ Hess⟫, Sun
-  HIGHER FUNCTIONS A study binaryoptions brokers org⟪ Peters⟫ and P

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  past, conceptualization about the present,⟦ and⟧  →   an obsessive concern with past,⟪ conceptual⟫ization  (0.63, h0)
-  they simply wouldn't endure what you have⟦ to⟧  →   growing, they simply wouldn't⟪ endure⟫ what  (0.85, h0)
-  astrology transits. If your life is⟦ not⟧  →   as your life is not an⟪ authentic⟫ expression  (0.80, h0)
-  look to trade market cycles then you want⟦ to⟧  →   asking how much data you should⟪ incorporate⟫ in  (0.71, h0)
-  if you’re giving the company to a⟦ family⟧  →   mind than potential buyers, family⟪ successors⟫,  (0.81, h0)
- File() still needs to acquire the global⟦ FS⟧  →   need to hold the global FS⟪Names⟫ystem  (0.18, h0)

#### L14 kv0 c12 (head h1) — work 0.033, rate 0.457 | cos(k, init)=0.41, cos(q, init)=0.65, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`: )\n\n\n\n\n\n · )\n\n\n\n · ]\n\n\n\n · )}\n\n ·  Evalu · `.\n\n · .\n\n\n\n\n\n\n\n · )\n\n\n\n\n  *(init: """\n\n · )\n\n\n\n\n\n · """\r\n\r\n · Orange · orange)*
- `key S_z`: `.\n\n · )\n\n\n\n\n\n · )}\n\n · };\n\n · })( · }"\n\n · ."""\n · submitted  *(init: orange ·  """\n\n · Orange ·  Orange · @interface)*
- `key R`: â · \x08 · û · ё ·  ``( · –– · \x1d · \u200b\n\n  *(init: â · ital · idan · ation · ally)*
- `key R_z`: â · û · ё · ()', · –– ·  contrary ·  '\r\n ·  scrape  *(init: â · ital · û · ation · idan)*
- `query S`:  freaking ·  abound ·  vastly ·  supposedly ·  downright ·  rampant ·  outright ·  hugely  *(init:  freaking ·  vastly ·  frankly ·  rampant ·  abound)*
- `query S_z`:  makeshift ·  VIA ·  eventual ·  clic ·  twitch ·  pew ·  applaud ·  via  *(init:  selfish ·  improperly ·  catapult ·  propio ·  freaking)*
- `query R`: )\n\n\n\n\n\n\n\n ·  getattr ·  convers · wick ·  suck ·  inf · htag ·  Grim  *(init:  Sarah ·  Unix · arie ·  AR · ер)*
- `query R_z`: )\n\n\n\n\n\n\n\n ·  inf ·  getattr ·  convers · wick ·  suck · -ons · ')}}  *(init:  Sarah ·  AR ·  Unix · ер ·  AD)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  and it helps that they've known each other for⟪ ⟫11 years
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- ery Cross Reviews⏎⏎  • Tatiana⏎   ⟪ ⟫2019
- empniak and van ryn. Thats⟪ ⟫10 pieces
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Immunopathol 70,177-⟦189⟧  →  . CHAPTER 20 EMOTION⟪ ⟫529  (0.18, h1)
-  12:14⏎⏎1 Answer ⟦1⟧  →    chrisaycock Jan⟪ ⟫15  (0.26, h0)
-  sets behind a smokestack in Kansas City⟦.⏎⟧  →  -Related Deaths to Climate Change⟪⏎⏎⟫The  (0.30, h0)
-  US Fourth Naval Fleet, disbanded in⟦ ⟧  →  . Between April and May ⟪200⟫6  (0.20, h0)
-  Peacock, Esq. on April⟦ ⟧  →  , Esq. on April⟪ ⟫29  (0.43, h0)
-  • Melissa ♥ Dog Lover ♥ Martin⏎⟦   ⟧  →  DirrtyH)⏎   ⟪ ⟫201  (0.15, h0)

#### L14 kv0 c71 (head h0) — work 0.021, rate 0.477 | cos(k, init)=0.33, cos(q, init)=0.26, cos(k, q)=-0.00

**Lens reads (trained; init in parentheses):**

- `key S`:  car ·  t ·  m ·  Car ·  c ·  j ·  Cell · m  *(init:  Ma · Ma · Ta ·  Ta · fa)*
- `key S_z`: ar · j · o · e · C ·  Z ·  j · ach  *(init: oma ·  fa ·  Ma ·  Ta · urma)*
- `key R`: bed · ITER · oretical · uti · er · roads ·  Territory · atro  *(init: cury · house · maid · ed · al)*
- `key R_z`: ITER · bed · oretical · uti · OTO · atro · roads ·  Territory  *(init: cury · house · maid · ifold ·  Priv)*
- `query S`: """\r\n\r\n ·  -*-\n · """\n\n\n · """\n · ')\r\n\r\n · """\n\n · ()))\n\n · ."""\n  *(init: ()))\n\n · ')\r\n\r\n · """\r\n\r\n · ))\r\n\r\n · """\n)*
- `query S_z`:  -*-\n · .sl · iest · OUNT · FD · LOGY · ד · (T  *(init: /question · 062 · Types · /logging · /math)*
- `query R`:  Fourth · pon ·  bras ·  tas · itized · bei · zu · boy  *(init: ewood · ross ·  totals · AAAAAAAA · nero)*
- `query R_z`: orders · itized ·  Masks · _profiles · pon ·  tas ·  Ball · _titles  *(init:  fox · ross ·  Fox · nero · Fox)*

**Top keys:**

-  is common throughout the world but infrequent in the⟪ U⟫.S.
- ynecomastia breast growth⏎⏎Physiologic⟪ g⟫ynecom
-  by tricking your body into thinking its low on⟪ o⟫estrogen
-  29 of 75⏎⏎2 8 •⟪ R⟫ E S
-  and we both had a vision to change the world⟪.⟫ Then we
-  expert, you'll hear plenty of questions about the⟪ First⟫ Amendment over
-  Rock Lee (Less Vocal)⏎  7.⟪ O⟫tona
- orneys for Car Accidents⏎⏎Brain Injury Lawyers⏎⏎⟪Car⟫ accidents are

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- •Seishun Sonomono (⟦Less⟧  →   Go! Rock Lee (Less⟪ Vocal⟫)⏎  (0.66, h0)
-  a smokestack in Kansas City.⏎⏎The⟦ sun⟧  →   to Climate Change⏎⏎The sun⟪ sets⟫ behind  (0.94, h0)
-  being for weeks.⏎⏎A couple of beginner⟦ exercises⟧  →  o nipples fat inverted to do⟪ ⟫4  (0.07, h1)
-  escape of farmed fish into nearby water⟦ways⟧  →   from rivers or ground sources.⟪ ⟫2  (0.13, h1)
-  should commit suicide by some grotesque means⟦ (⟧  →   suicide by some grotesque means⟪ (⟫true  (0.22, h1)
-  ready made instant soup mix from time to⟦ time⟧  →   to the strict minimum to function⟪...⟫a  (0.12, h1)

### L14 kv1

#### L14 kv1 c120 (head h3) — work 0.105, rate 0.527 | cos(k, init)=0.34, cos(q, init)=0.47, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`:  blockbuster ·  whistlebl ·  voyeur ·  Saddam · scalar ·  colourful ·  sweater ·  survivor  *(init: (resultado · IOException · """\n · ("/ ·  Emil)*
- `key S_z`: scalar ·  scalar · Skeleton ·  Skeleton ·  garments ·  Sensors ·  violin ·  Scalar  *(init: (endpoint ·  ansible · Elim ·  Elim ·  Emil)*
- `key R`: \xa0 · &# ·  &# · \u200b\n\n · \xa0\n · \ufeff · â · \u200b  *(init:  *" · ische · cir ·  ¦\\ · Det)*
- `key R_z`: \u200b\n\n · &# · â · \ufeff · \xa0 · –– ·  &# · \xa0\n  *(init:  *" ·  ¦\\ · cir · Det ·  :\n\n\n\n)*
- `query S`:  freaking ·  abound ·  downright ·  arguably ·  hopefully ·  supposedly ·  squarely ·  understandably  *(init:  freaking ·  decidedly ·  allegedly ·  abound ·  squarely)*
- `query S_z`:  wohl ·  whim ·  irres ·  caucus ·  bliss ·  beige ·  así ·  glitch  *(init:  fict ·  colormap · -serif ·  righteousness ·  solidarity)*
- `query R`: â · \u200b · Â · `` ·  â · в ·  \xad · \x92  *(init:  \\( · :</ ·  [\\ ·  [* ·  (\\)*
- `query R_z`: â · Â ·  â · `` · \u200b · в · Ã ·  \xad  *(init:  [\\ · :</ ·  \\( ·  [* ·  (\\)*

**Top keys:**

- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al
- , 2013, with Disney Infinity and the⟪ train⟫ doesn't
-  and rosehill. Not to mention players here before⟪ Burke⟫ arrived such
-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
-  reactions⏎⏎comments (7)⏎⏎  • Hiya⟪ Claire⟫, I
-  to each one of my points below courtesy of Ben⟪ Root⟫ from the
-  this feature may be one of the best uses of⟪ game⟫ mechanics online
- -21, 2015 Portland, OR⏎⏎⟪Center⟫ for Problem

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the number of contacts they have in their⟦ profile⟧  →   likely to endorse others. There⟪â⟫€™  (0.92, h3)
-  each man that laces up those sk⟦ates⟧  →  ArmchairGM Wiki⟪⏎⏎⟫Article  (0.49, h3)
-  options available to children, in addition to⟦ design⟧  →   achievements. Additionally, the res⟪-⟫ t  (0.25, h3)
- ee has, huh?)⏎⏎While we're⟦ here⟧  →  Kid Taylor is Hall on wheels⟪...⏎⏎⟫It  (0.58, h3)
-  middle of people wanting to start a war⟦.⟧  →      And the story continues.⟪ ♥⟫Listening  (0.85, h3)
-  turn to police because we want safety and⟦ justice⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.87, h3)

#### L14 kv1 c48 (head h3) — work 0.044, rate 0.532 | cos(k, init)=0.58, cos(q, init)=0.43, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  ...\n\n · ３ ·  🙂\n\n ·  ## · ５ · １０ · ！ · ８  *(init:  ## ·  🙂\n\n · ８ ·  şi ·  🙂)*
- `key S_z`:  ...\n\n · ３ · ８ ·  ## · .SetToolTip · .Func · =plt · ５  *(init:  ## ·  🙂 ·  şi · ・・・ · ®,)*
- `key R`: ️ ·  \u200b\u200b ·  plenty ·  enough · cape ·  a · aturday · '  *(init:  \u200b\u200b · /= · /OR · alloc · cape)*
- `key R_z`:  \u200b\u200b · ️ ·  plenty · cape · summary · 待 · 160 · .Place  *(init:  \u200b\u200b · alloc · ök · scar · **)*
- `query S`:  stuff ·  everybody ·  ppl ·  organisers ·  mainly ·  fuss ·  abound ·  solidarity  *(init:  freaking ·  abound ·  supposedly ·  basically ·  hopefully)*
- `query S_z`:  mij ·  polyline ·  organizer ·  npc ·  onload ·  vivo ·  everybody ·  appart  *(init:  admittedly ·  angst ·  lately ·  caveat ·  frankly)*
- `query R`:  … ·  .. ·  ... · … ·  : ·  --> · ¦ ·  —  *(init: … · ...\n\n ·  [...]\n\n · …\n\n ·  […]\n\n)*
- `query R_z`:  … ·  .. ·  --> ·  : ·  , ·  ; · … · ..  *(init: … ·  [...]\n\n · ...\n\n · …\n\n ·  […]\n\n)*

**Top keys:**

-  grandfather’s only child’s sons is related to me⟪?⏎⏎⏎⏎⏎⏎⟫A and
-  that were generated by the profiler. serverThreads40⟪.html⟫ captures the
- 20:21⏎⏎    And the story continues.⟪ ♥⟫Listening to
-  conditions are met.⏎⏎Blah, blah, blah⟪ …⟫ They are
- dhi ("concentration") meditation practices.[2⟪]⏎⏎⏎⟫The Tibetan
- 141.jpg⏎Actias luna female sjh⟪.JPG⟫⏎Scient
-  Shiritsu Ebisu Chuugaku — solarblade⟪ @⟫ 6
-  my view is a woman crying tears of blood.⏎⏎⟪「⟫ Why aren

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- uttas · Mahayana Sut⟦ras⟧  →  ⏎Nirvāna⟪ ·⟫ Three  (0.64, h3)
-  make it and those to whom it is⟦ addressed⟧  →  There are two kinds of propaganda⟪ —⟫ rational  (0.87, h3)
-  (leakage is still there)⟦ ?⟧  →  ’s sons is related to me⟪?⏎⏎⏎⏎⏎⏎⟫A  (0.43, h3)
-  took clomid :) good luck x⏎⏎⟦ ⟧  →   reactions⏎⏎comments (7)⏎⏎⟪ ⟫ •  (0.78, h3)
- ons. All lilies are perenn⟦ials⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.64, h3)
- Private Actors, Who Can Do Whatever They⟦ Want⟧  →   his loss of "free speech⟪."⏎⏎⏎⟫Yeah  (0.49, h3)

#### L14 kv1 c0 (head h3) — work 0.039, rate 0.525 | cos(k, init)=0.34, cos(q, init)=0.28, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`: ‘s ·  $\\ · —a ·  ₹ ·  thru · ™ ·  ## · “,  *(init: "The · “The · 161 · [' · /**)*
- `key S_z`:  $\\ ·  ∈ ·  ₹ ·  ※ · $\\ ·  ## ·  (** ·  (#  *(init: “The · "The · ::* · 该 · “)*
- `key R`: ât ·  (...) · /from · '- · -) · agg ·  (... · .’”\n\n  *(init: odore ·  given ·  specifics ·  rest · uger)*
- `key R_z`: ât · '- ·  most · -) ·  supposedly · agg · ()? · .\'"\n\n  *(init:  given · uger ·  specifics · atro · :</)*
- `query S`:  freaking ·  basically ·  abound ·  supposedly ·  kinda ·  squarely ·  frankly ·  blatantly  *(init:  native ·  Null ·  enumerated ·  hardcoded ·  Scoped)*
- `query S_z`:  literally ·  fucking ·  wich ·  wohl ·  MUCH ·  filthy ·  freaking ·  palate  *(init:  Scoped ·  Qualified ·  Detect ·  native · _verified)*
- `query R`:  ..."\n ·  ..."\n\n · …” · Ã · ...\n\n\n · …”\n\n · â ·  …  *(init: ...</ · ."</ ·  \\' · ...\n\n\n · ?</)*
- `query R_z`:  ..."\n ·  ..."\n\n · …” · …”\n\n · Ã · â ·  … · ....  *(init: (< ·  \\' · ."</ · ...</ · ?</)*

**Top keys:**

-  hunters are far more likely to endorse others. There⟪â⟫€™s
-  and go over and talk and what not, in⟪ the⟫ middle of
-  was ringing right inside my head. Being greeted in⟪ the⟫ morning by
- ., localized vs. multistate clusters). Even⟪ <⟫100%
- By Peter J. Wampler, PhD⏎⟪In⟫ Creole
-  it would be easy to promise a solution to that⟪ in⟫ the context
-  is no right that protects an NBA owner from getting⟪ the⟫ axe from
-  is meant for vintage-era hockey. What-the-⟪#@⟫!%

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  is to be sold up being for weeks⟦.⏎⏎⟧  →   find on its own.⏎⏎In⟪ the⟫ obese  (0.22, h2)
-  materials that you need.⏎⏎House Renovation⟦⏎⏎⟧  →   to sort it out. In⟪ the⟫ event  (0.30, h2)
-  is causing you to be for someone else⟦.⏎⏎⟧  →   you? Probably you were under⟪ the⟫ influence  (0.31, h2)
-  was surreptitiously recorded on tape⟦.⏎⏎⟧  →   protects an NBA owner from getting⟪ the⟫ axe  (0.23, h2)
-  you, Indian Idol!⏎⏎⏎megan said⟦...⏎⏎⟧  →   announce the end of dinner in⟪ the⟫ Shah  (0.23, h2)
-  you need⏎To make it all right⟦.⏎⏎⟧  →   okay : Action, activity and⟪ the⟫ chance  (0.99, h2)

#### L14 kv1 c25 (head h3) — work 0.027, rate 0.479 | cos(k, init)=0.45, cos(q, init)=0.56, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  rhythm ·  rhythms ·  shadow · shadow ·  descent ·  shadows ·  darkness ·  flowed  *(init: 880 · 839 · _sum ·  Used · USE)*
- `key S_z`:  rhythm ·  descent · ADOW ·  rhythms ·  rushes · shadow · solid ·  altern  *(init:  called ·  used ·  Used · called ·  bids)*
- `key R`:  to ·  with ·  from ·  for ·  as ·  in ·  towards ·  together  *(init:  to · 到 · 于 ·  into · ала)*
- `key R_z`:  to ·  with ·  for ·  from ·  as ·  in ·  together ·  through  *(init:  to · 到 · 于 ·  into · ала)*
- `query S`: """\r\n\r\n · ()))\n\n · ')\r\n\r\n · """\n · """\n\n · '))\n\n\n · ."""\n · """\n\n\n  *(init: """\r\n\r\n · """\n\n\n · ()))\n\n · """\n\n · """\n)*
- `query S_z`: """\n · ."""\n ·  -*-\n · ()))\n\n · __()\n · """\r\n · ffset · >Title  *(init: umat · URA · 797 · 754 · BD)*
- `query R`: )¦ ·  ("/ ·               · ewood · ?>< ·  (` · ți · ând  *(init:  \\( · </ · !</ · !\n\n\n · \r\n\r\n\r\n)*
- `query R_z`: )¦ ·               ·  ("/ · \n                    \n ·  paso ·  "{ · \n                \n · clazz  *(init: !</ ·  \\( · !\n\n\n · ,</ · \r\n\r\n\r\n)*

**Top keys:**

- 1st 2015.⏎⏎All posts will be⟪ moved⟫ to my
- ? Definition of police:⏎⏎A body of government employees⟪ trained⟫ in methods
-  (4) above⏎⏎The daily intakes are⟪ derived⟫ from the
-  theory says that a cryptocurrency is a digital currency,⟪ designed⟫ to function
- , type or style of Buddhist meditation or concentration practices⟪ designed⟫ to enhance
-  not a good GM. Together they are a disaster⟪ waiting⟫ to implode
- ved or funnel-shaped, but all lily flowers⟪ consist⟫ of three
-  heat waves and droughts. The new investigation,⟪ led⟫ by researchers

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the community.⏎⏎The American Heritage Dictionary of⟦ the⟧  →  :⏎⏎A body of government employees⟪ trained⟫ in  (0.29, h2)
- , it’s helpful to hire a char⟦tered⟧  →   to employees. You could be⟪ interested⟫ in  (0.21, h2)
-  the last century, Canada, under Liberal⟦ and⟧  →   Canadian Armed Forces was popularly⟪ presented⟫ as  (0.17, h2)
-  G.P. or an Accredited Pract⟦ising⟧  →   dietary advice nor to take the⟪ place⟫ of  (0.63, h2)
-  Lights⏎⏎The lights are on⏎⏎What⟦'s⟧  →  Switch Lights⏎⏎The lights are⟪ on⟫⏎⏎  (0.59, h2)
-  a pretty good defensive first baseman, and⟦ Matt⟧  →   third base, which is currently⟪ occupied⟫ by  (0.17, h2)

### L14 kv2

#### L14 kv2 c103 (head h5) — work 0.037, rate 0.486 | cos(k, init)=0.56, cos(q, init)=0.46, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`:  mild ·  minimum ·  deep ·  basic ·  minimal ·  extreme ·  pure ·  high  *(init:  outstanding · Different · _FAR ·  difficult ·  additional)*
- `key S_z`: _HIGH ·  minimum ·  partial · Partial · .Simple · final ·  Lowest · minimum  *(init:  Similar ·  highest · _different ·  Highest · Different)*
- `key R`:  enough · most · ness · mente · -hearted · Enough · (er · ebin  *(init: ly · mente · LY · ness · ities)*
- `key R_z`: most · Enough · -hearted ·  enough · mente · ness · (er · ebin  *(init: mente · ly · LY · ness · ities)*
- `query S`:  HUGE ·  kinda ·  freaking ·  basically ·  whatsoever ·  tremendous ·  abound ·  hopefully  *(init: !!\n\n ·  :\r\n ·  :\n · )\r\n\r\n · ..\n)*
- `query S_z`:  Enough ·  masih ·  filesize · Enough ·  pathetic ·  unbelievable ·  alguna ·  multitude  *(init: ===========\n · Lie · mode · _MACHINE · mask)*
- `query R`:  probably ·  fortunately ·  Fine ·  nearly ·  importantly ·  perhaps · GLOBALS ·  Shortly  *(init:  beside ·  shortly ·  Shortly ·  sometime ·  DIFF)*
- `query R_z`:  probably ·  fortunately ·  perhaps ·  importantly ·  nearly ·  Shortly ·  unfortunately · GLOBALS  *(init:  shortly ·  beside ·  Shortly ·  sometime ·  obviously)*

**Top keys:**

-  Haze.⏎⏎How's Haze doing?⏎"⟪Easy⟫ choice really
- -established relationship exists between increases in crime and tourism;⟪ major⟫ economic crimes
-  because that's the days I took clomid :)⟪ good⟫ luck x
-  mind this is not a linear or quick process.⟪ More⟫ importantly,
- us will take something different to you. Precis⟪ely⟫ what is
-  all countries can record the needed health-related metrics.⟪ Sadly⟫, this
-  what He's doing in the here and now."⟪ Essentially⟫, He
-  continued. While larger enterprises are possibly more secure,⟪ small⟫ to mid

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  or concentrating. It can have can have⟦ long⟧  →  . It can have can have⟪ long⟫ term  (0.94, h4)
-  a short (ish) blog post.⟦ Also⟧  →  ?⏎⏎⏎Of course it would be⟪ easy⟫ to  (0.54, h5)
- -ended. The other vehicle leaves the scene⟦.⟧  →   to break into your house.⟪ Immediately⟫ you  (0.87, h5)
-  machine you want to remote into.⏎⏎An⟦ even⟧  →   were on the network.⏎⏎A⟪ less⟫ secure  (0.80, h5)
-  in debt and investors thanked them (⟦well⟧  →   and investors thanked them (⟪well⟫,  (0.80, h4)
- ril has outgrown her whiny phase⟦.⟧  →   is Avril Lavigne?⟪ Short⟫ answer  (0.34, h5)

#### L14 kv2 c79 (head h5) — work 0.025, rate 0.506 | cos(k, init)=0.30, cos(q, init)=0.17, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`:  tagging ·  ship ·  tag ·  Ship ·  Tag ·  bag ·  tags ·  tattoo  *(init:  wagon ·  rope ·  tether ·  Tess ·  vines)*
- `key S_z`: Ship · 网 ·  Ship ·  tagging · tag · ehicle ·  Tattoo · (Tag  *(init: _lineno · vlan ·  wagon ·  rope ·  tether)*
- `key R`: uality ·  Former · ross · ain · ched · relude ·  Excellence · omething  *(init: itness · arian · ian · ar · inson)*
- `key R_z`: ain ·  Former · uality · ched · ross ·  Totally · omething · AIN  *(init: itness · arian · yny · rabbit · (src)*
- `query S`: """\r\n\r\n · г · ."""\n · """\n\n · ャ · IB · """\n · """\n\n\n  *(init: он · """\r\n\r\n · ')\r\n\r\n · """\n\n\n · ])\r\n\r\n)*
- `query S_z`: г · IB · iw · olumn · OUNT · .SP · 493 · ャ  *(init: (const · (response ·  const · usch · он)*
- `query R`: izu · ."\' · prov · odie · asp ·  â · PILE · Ã  *(init: yar · yll · indsight · oman · lle)*
- `query R_z`:  USING · ."\' · prov · -using ·  obl · PILE · PLETED · iri  *(init: yar ·  synchron · graphs · PEND · ely)*

**Top keys:**

-  for your nominees.⏎So here goes!⏎⏎The Book⟪ Travel⟫ers Questions
-  Guillermo has been producing high quality products, mainly⟪ chairs⟫ and tables
- 34 days previous was 33 and I don't⟪ ov⟫ulate till
- ’s interest in mind, practice “other-oriented”⟪ speech⟫ and thereby
-  amount of data(All subfolders) from one⟪ imap⟫ server to
-  their Indiegogo project for "Martell⟪ TV⟫", a
-  that laces up those skates with that Leaf⟪ Logo⟫ encr
- A hunting⏎⏎I went to IKEA with a⟪ tape⟫ measure and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  FIN 571 Guillermo Furniture Store Concepts⟦ Paper⟧  →  illermo Furniture Store Concepts Paper⟪ FIN⟫   (0.74, h5)
- Brain Injury Lawyers⏎⏎Car accidents are a⟦ leading⟧  →   Lawyers⏎⏎Car accidents are a⟪ leading⟫ cause  (0.95, h4)
-  Lawyer⏎⏎More Options⏎⏎Donald Sterling,⟦ Free⟧  →  More Options⏎⏎Donald Sterling,⟪ Free⟫ Speech  (0.99, h4)
- ’s story of first love for an engaging⟦ young⟧  →   of first love for an engaging⟪ young⟫ couple  (0.75, h4)
- ostasis⏎⏎Each cell must keep⟦ millions⟧  →  ⏎⏎Each cell must keep⟪ millions⟫ of  (0.85, h5)
- [2] making it one of the⟦ largest⟧  →  ] making it one of the⟪ largest⟫ mo  (0.51, h4)

#### L14 kv2 c45 (head h5) — work 0.024, rate 0.456 | cos(k, init)=0.37, cos(q, init)=0.50, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`: (resultado · Hyper ·  Hyper ·  ak ·  Adaptive · (sigma ·  Explicit · ########################################################################  *(init:  SD ·  Maximum ·  Special ·  superintendent · Maximum)*
- `key S_z`: GetCurrent · ######################################################################## · (resultado · Hyper · setDefault · _PREF · .aggregate ·  Hyper  *(init: =default · (default ·  superintendent ·  Gross ·  Default)*
- `key R`:  &# ·  ``( ·  `` ·  ...)\n ·  \\$ ·  ..., · \x03 · rib  *(init: over ·  jamais · orm · umo · walls)*
- `key R_z`: (targets · ).\\ · -/ · _'+ · ()},\n · ,\\\n ·  {}\\ · ầ  *(init: umo · pas · ewolf · UD ·  Newman)*
- `query S`:  mainstream ·  flawless ·  freaking ·  officially ·  mainland ·  mainly ·  eclectic ·  badass  *(init:  literal ·  perpetual ·  eternal ·  profoundly ·  basically)*
- `query S_z`:  unconditional ·  humanoid ·  homophobic ·  epilepsy ·  Coronavirus ·  volcanic ·  SQLite ·  coronavirus  *(init: Literal ·  Oliv ·  Literal ·  legitimate ·  Lutheran)*
- `query R`:  Fair ·  ..."\n\n · Closed ·  fair ·  Intermediate ·  quasi ·  Instant ·  Strict  *(init:  maximal ·  getMax ·  much ·  maxim ·  More)*
- `query R_z`:  Fair ·  fair ·  Intermediate · Closed ·  Instant ·  ..."\n\n ·  quasi · Fair  *(init:  maximal ·  much ·  getMax ·  maxim · /max)*

**Top keys:**

-  "Tru Society" and their clothing line "⟪Auf⟫stand".
- ant No. 59603, please head towards⟪ Depart⟫ure Ward
-  cause serious complexes in males.⏎⏎deca cycle results⟪ bold⟫enone
- , anti-viral drugs⏎Platelets deficient in⟪ MA⟫O (
-  the article. I definitely do think solar energy and⟪ tiny⟫ houses go
-  res- taurants have a reading program and a⟪ Meat⟫head of
-  impracticality and expense of better performing technologies.⟪ Sequential⟫ use of
-  weeks when their website and Apps suffered the “s⟪oph⟫isticated

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Mélissa Désormeaux⟦-P⟧  →  issa Désormeaux⟪-P⟫ou  (0.71, h4)
-  from the pitching staff to Frank and Jamie⟦ McC⟧  →   pitching staff to Frank and Jamie⟪ McC⟫ourt  (0.95, h4)
- -viral drugs⏎Platelets deficient in⟦ MA⟧  →   drugs⏎Platelets deficient in⟪ MA⟫O  (0.78, h4)
-  exploited a security flaw in Facebook’s “⟦View⟧  →   security flaw in Facebook’s “⟪View⟫ As  (0.80, h4)
-  heavily armed soldiers from the Task Force with⟦ Chin⟧  →   soldiers from the Task Force with⟪ Chin⟫ook  (0.80, h4)
- , Hitler’s Minister for Armaments,⟦ Albert⟧  →  ’s Minister for Armaments,⟪ Albert⟫ Spe  (0.54, h4)

#### L14 kv2 c22 (head h5) — work 0.023, rate 0.545 | cos(k, init)=0.31, cos(q, init)=0.36, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`:  rampant ·  pervasive ·  sheer ·  largely ·  staunch ·  blatant ·  overly ·  vastly  *(init:  partially ·  partial ·  Basic · Simple · Partial)*
- `key S_z`:  exempt ·  haste ·  preempt ·  scant ·  fallback ·  simpl ·  pervasive ·  rampant  *(init: Partial ·  partial ·  partially · partial ·  SIMPLE)*
- `key R`:  &# ·  â ·  `` · &# ·  ’ · -- ·  \\$ · (ph  *(init: vented · atility · uliar · uja ·  enough)*
- `key R_z`:  &# ·  â ·  ’ · -- ·  `` · (ph ·  ($( · edd  *(init: atility · vented · uliar · uja · eing)*
- `query S`:  freaking ·  rampant ·  largely ·  downright ·  vastly ·  oddly ·  abound ·  squarely  *(init:  greatly ·  HUGE ·  huge ·  mainly ·  mostly)*
- `query S_z`:  petty ·  dirty ·  murky ·  oddly ·  ripe ·  cleanly ·  blanket · dirty  *(init: /general ·  shoulder ·  reli ·  PRICE ·  ears)*
- `query R`: &# · ...\n ·  &# ·  […]\n\n ·  Awesome · (er · ...\n\n\n · masters  *(init:  best · -low · ylv · Highest ·  Least)*
- `query R_z`: &# ·  Awesome · (er ·  suck · ...\n · masters · \\xa ·  […]\n\n  *(init:  best · -low · ylv · strong · Highest)*

**Top keys:**

- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
-  lifestyle factors such as stress, posture, and exercise⟪ may⟫ help to
- My "favorite" misintepreted Scripture⟪ passages⟫⏎⏎One
-  Hall on wheels...⏎⏎It's almost as if Taylor⟪ Hall⟫ is to
- As 2018 draws to a close, cybersecurity⟪ breaches⟫ continued unab
-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  such as stress, posture, and exercise⟦ may⟧  →   stress, posture, and exercise⟪ may⟫ help  (0.80, h4)
-  being? Just glimpsing over your link⟦ it⟧  →   Just glimpsing over your link⟪ it⟫ does  (0.65, h5)
- , although the information provided here will no⟦ doubt⟧  →   the information provided here will no⟪ doubt⟫ benefit  (0.55, h4)
-  them in the morning but the side affects⟦ can⟧  →   the morning but the side affects⟪ can⟫ be  (0.81, h5)
-  environmental pains, and drug reactions, there⟦ must⟧  →  , and drug reactions, there⟪ must⟫ be  (0.78, h5)
- uldron of leaf mediocrity and⟦ you⟧  →   of leaf mediocrity and⟪ you⟫ have  (0.77, h4)

### L14 kv3

#### L14 kv3 c34 (head h7) — work 0.106, rate 0.494 | cos(k, init)=0.20, cos(q, init)=0.52, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`:  Turbo ·  Adaptive ·  Surf ·  turbo ·  adaptive ·  Leak ·  Bomb ·  Orb  *(init: Taylor ·  Taylor · 473 ·  Tart ·  Tah)*
- `key S_z`: .Pool ·  Programm ·  Adaptive · (lst · Dé ·  adaptive ·  domest ·  Bomb  *(init:  Taylor · Taylor ·  Tah ·  Tart ·  Tate)*
- `key R`:  &# · \x08 · &# ·  \\$ · ?\n\n\n\n · \\_ ·  `` · \\-  *(init: apon · lock · ь · ahren · orage)*
- `key R_z`: \x08 ·  &# ·  \\$ · \\_ ·  ($( ·  erectile · \\- · ?\n\n\n\n  *(init: lock · apon · ahren · LOCK · ).\n\n\n\n)*
- `query S`:  freaking ·  abound ·  supposedly ·  squarely ·  arguably ·  looming ·  vastly ·  downright  *(init:  abound ·  freaking ·  hopefully ·  looming ·  hugely)*
- `query S_z`:  freaking ·  supposedly ·  petty ·  blindly ·  selfish ·  squarely ·  taboo ·  wohl  *(init:  oppression ·  bondage ·  clickable ·  Occupy ·  Pearce)*
- `query R`:  […]\n\n · ntity · ITA ·  ostensibly ·  grocery · yne · owe ·  gover  *(init:  taxes · artin · Globals · theorem ·  Taxes)*
- `query R_z`:  […]\n\n · ITA · ntity · .…\n\n · yne · xEF ·  gover ·  grocery  *(init:  taxes · artin · Globals ·  Taxes · tax)*

**Top keys:**

- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
-  social consequences. CHAPTER 20 EMOTION 529⟪ Binary⟫ options 
- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
- Y⏎Site Menu ▼⏎⏎Crimes Against⟪ Tour⟫ists⏎⏎
-  Luna Moth, Megan McCarty141.jpg⏎⟪Act⟫ias l
-  They ⏎      hope that one day, the QB⟪.EX⟫E help
-  I turn and run off in the direction of the⟪ news⟫ tower.⏎
- 7803⏎    5020 Bergen⏎⏎pro⟪te⟫ome 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  earlier in the cycle the more chance of⟦ multiple⟧  →   33 and I don't⟪ ov⟫ulate  (0.31, h6)
- ing/⏎⏎Other suggestions?⏎⏎share¦im⟦prove⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.25, h7)
- 9-04-20 20:⟦21⟧  →   Cross by Diana Gabaldon⟪ Online⟫⏎⏎⏎⏎  (0.19, h7)
- . To have more clarity it really is⟦ necessary⟧  →  .⏎⏎Some common manifestations of ⟪ด⟫ู  (0.23, h7)
-  Jefferson:⏎⏎“If a nation expects to be⟦ ignorant⟧  →  “If a nation expects to be⟪ ignorant⟫ and  (0.90, h6)
-  and sway of simply being an activity?⟦ Whether⟧  →   equate teaching and learning in⟪ HE⟫ to  (0.24, h6)

#### L14 kv3 c73 (head h7) — work 0.033, rate 0.441 | cos(k, init)=0.47, cos(q, init)=0.58, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`: Titan · Apollo ·  Apollo ·  Kaepernick ·  Tesla ·  titanium · Tesla ·  psychedelic  *(init: 342 ·  botanical ·  Phot · Gal ·  Bot)*
- `key S_z`:  ACPI · Apollo · SQLite · .BigInteger ·  Apollo ·  CUDA · .portal ·  tensorflow  *(init:  Phot · .portal ·  Filip ·  Filipino ·  Flask)*
- `key R`: summary · ian · urrent · mentions · relevant · DBG ·  sendData ·  """.  *(init: colo · otron · ulong · inois · ISTR)*
- `key R_z`: DBG · summary · mentions · _ADD · uffman · ANEL · urrent · otta  *(init: colo · otron · underline · aint · IRC)*
- `query S`:  dude ·  freaking ·  gigantic ·  dudes ·  😀 ·  superheroes ·  burger ·  petty  *(init:  stupid · startup ·  badass ·  skepticism ·  stupidity)*
- `query S_z`: .singleton · stackoverflow · .cloudflare ·  😀 ·  esa · QUERY · PRESSION · _ESCAPE  *(init: startup · .STATUS ·  asses · .sigmoid · iosa)*
- `query R`: uit · еч ·  Collins · .arc · gov · (-- · ла ·  these  *(init: gov · 354 · rames · .gov · GetMethod)*
- `query R_z`: еч · uit ·  Collins · ла · .arc · (-- ·  Johnson ·  these  *(init: gov · 354 · .gov · GetMethod ·  peaks)*

**Top keys:**

-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This
- ⏎⏎Last quarter I pointed out the biggest difference between⟪ EA⟫ and Activ
- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
- ... the command that ⏎      was taken out of⟪ Pandora⟫'s Box
-  for her sibling and a long-distance relationship with boyfriend⟪ Raphael⟫ (S
-  like this is the developers will model the look on⟪ Pandora⟫, which
-  migrate are limited, here is the sample workflow for⟪ Mozilla⟫ Thunderbird
- . Everyone is living together at Fraser's Ridge.⟪ Jamie⟫ gets called

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  however less kept up with. Recollect⟦ that⟧  →   or steel for your material.⟪ Steel⟫ is  (0.41, h7)
- . I put a fat washer on top⟦ of⟧  →   to drill the holes for the⟪ bolts⟫ by  (0.13, h7)
-  interpretation from the Moon and Venus transits⟦ does⟧  →   strikes you know it! In⟪ astrology⟫ Uran  (0.11, h7)
- ness and overprotectiveness. Around the⟦ edges⟧  →   by a progressive social worker named⟪ Laurent⟫ (  (0.12, h7)
-  Thunderbird and you can follow same process⟦ on⟧  →   well, for examle,⟪ microsoft⟫ outlook  (0.14, h7)
-  made, but it failed miserably.⟦ Seattle⟧  →  cent) lawsuit against the Seattle⟪ Seahawks⟫.⏎⏎  (0.56, h7)

#### L14 kv3 c53 (head h7) — work 0.023, rate 0.411 | cos(k, init)=0.63, cos(q, init)=0.73, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`:  Jensen ·  Wyoming ·  Workflow ·  Modeling ·  Vault ·  Jelly ·  Jewel ·  LSU  *(init: "\n\n\n · ")\n\n\n · ')\n\n\n · '))\n\n\n · ");\n\n\n)*
- `key S_z`:  Jensen ·  Wyatt ·  Euler ·  Modeling ·  Booking ·  Lands ·  WAL ·  Walton  *(init:  Graham ·  Kra · Mr ·  Rub ·  David)*
- `key R`: &# · -J · -K ·  \\$ · /K · `` · \x92 · -L  *(init: enda · iten ·  Bones · ermann · kur)*
- `key R_z`: -K · -J · /K · -L · -Z · /J · -G ·  baker  *(init:  Bones · enda · bob · mont · iten)*
- `query S`:  Otto ·  Sterling ·  Casa ·  Baxter ·  Shanghai ·  Mojo ·  Theo ·  Rupert  *(init:  Jonathan · Jonathan ·  Stuart · Scott ·  Toby)*
- `query S_z`:  Casa ·  Otto · asonic ·  Theo · Stamped ·  Santo ·  Sterling ·  Comet  *(init: Jonathan ·  Theo ·  Jonathan ·  Stuart ·  Nathan)*
- `query R`: führ · ery ·  Chef ·  Lawrence · Builder ·  Mr ·  Lic · wert  *(init:  Mr ·  Professor ·  physicists · führ ·  ®)*
- `query R_z`:  Chef ·  Lawrence · Builder · ery ·  Lucas · variants · führ ·  Nick  *(init:  Professor ·  Gregory ·  Mr ·  Farrell · führ)*

**Top keys:**

- expecting newbies to trample over.⏎    ⟪ Zack⟫', when
-  it's about who plays hard and applies themselves,"⟪ Jed⟫norow
-  similar title.smoke⏎⏎Predator of Flame⏎⏎⟪Laura⟫ awoke
-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al
-  to confirm this point I have to buy and read⟪ Rita⟫ Baner
-  Jamie gets called into the army by the Governor and⟪ Roger⟫ is with

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  is to browse people's profiles. Consider⟦ Todd⟧  →   as much by Business Editor Todd⟪ Wass⟫erman  (0.78, h7)
-  and directs the singers. Martin (Alex⟦andre⟧  →   Marion-Rivard and Alexandre⟪ Land⟫ry  (0.39, h7)
-  more sophisticated menus, toys, etc.⟦,"⟧  →   plays hard and applies themselves,"⟪ Jed⟫nor  (0.85, h6)
- I can't pick just one. Anything⟦ by⟧  →   fan-girl point of view,⟪ Kas⟫ie  (0.66, h7)
-  last year yet was not offered arbitration.⟦ De⟧  →   staff to Frank and Jamie McC⟪ourt⟫'s  (0.34, h7)
- ⏎     enjoyed LET when he was five⟦.⟧  →   to trample over.⏎    ⟪ Zack⟫',  (0.79, h6)

#### L14 kv3 c109 (head h7) — work 0.021, rate 0.520 | cos(k, init)=-0.12, cos(q, init)=0.31, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  situation ·  experience ·  experiences ·  existing ·  present ·  changes ·  increase ·  success  *(init: 986 · 961 · 936 · ени · 361)*
- `key S_z`: needs ·  experiences · periences ·  experience ·  Uses ·  present ·  changes · continue  *(init: 986 · 971 · 361 · 961 · venir)*
- `key R`: ake · /generated · nels · nings · lay ·  &# · utterstock · iveness  *(init: UGE · zik · zion · arget · arning)*
- `key R_z`: /generated · ake · nels · iveness · lay · utterstock · nings · ives  *(init:  Tf · UGE ·  IU · zik ·  balance)*
- `query S`: .B · г · .H · .L · ,F · """\r\n\r\n · ."""\n · (T  *(init: ()))\n\n · """\r\n\r\n · """\n · ап · ])\r\n\r\n)*
- `query S_z`: г · OUNT · ories · .B · UB · rid · vin · res  *(init: ________________ · roperty · .addTab · _delta · tection)*
- `query R`: Ã ·  â · ...\n\n\n · â · aseline ·  ...\n · ounded ·  Â  *(init: gel ·  ev · nze · egral · lichkeit)*
- `query R_z`: aseline · ounded · .With ·  proven · 842 · PEED · setUp · .adv  *(init: egral · nze · ToolTip ·  ev ·  prevent)*

**Top keys:**

-  Aku no Soshiki Volume 1⏎⏎⟪Part⟫-Timing
-  problem abroad.⏎⏎Related Problems⏎⏎There are several problems⟪ related⟫ to crimes
- Salivary Stones⏎⏎Salivary stones are⟪ present⟫ in about
-  the total elapsed time taken by FSNamesystem.get⟪Additional⟫Block()
-  affect the reader or listener. These associations increase the⟪ effective⟫ impact of
-  Reserve, which the Canadian military describes “as a⟪ part⟫-time,
-  (1). First, since all living organisms are⟪ related⟫, the
-  "Aufstand". These two guys have exceptional individual⟪ success⟫ which leads

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Their person- al and social consequences.⟦ CHAPTER⟧  →  - al and social consequences.⟪ CHAPTER⟫   (0.83, h7)
-  data(All subfolders) from one⟦ imap⟧  →  All subfolders) from one⟪ imap⟫ server  (0.94, h6)
- Five things business owners need to know about⟦ valuation⟧  →   business owners need to know about⟪ valuation⟫⏎⏎  (0.93, h6)
-  do know how to connect remotely to another⟦ Server⟧  →   how to connect remotely to another⟪ Server⟫ running  (0.78, h6)
- ed Policing⏎⏎Powerd by University⟦ at⟧  →  -21, 2015⟪ Portland⟫,  (0.32, h7)
- 255, the cost of 17 k⟦gs⟧  →   15 kgs. of⟪ sugar⟫ is  (0.83, h7)

### L14 kv4

#### L14 kv4 c14 (head h9) — work 0.033, rate 0.536 | cos(k, init)=0.28, cos(q, init)=0.44, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`:  heavy ·  heel ·  shear · (the · \tthe · (us · (my ·  herd  *(init: ')\r\n\r\n · '\r\n\r\n · '})\n\n · ]\r\n\r\n · ")\r\n\r\n)*
- `key S_z`: (us · (my · (light ·  shear · _my ·  thy · (a · (raw  *(init: _take · (clean · $ · bye · (scope)*
- `key R`:  &# ·  ($( ·  \\$ · \x08 · \\- · \\_ · â · ``\n  *(init:  – · thin ·  ($( ·  - ·  />')*
- `key R_z`:  ($( ·  \\$ · uman ·  (\\ · \\- ·  (% · â ·  ################################  *(init:  – ·  ($( · .ndim ·  - · thin)*
- `query S`:  freaking ·  purely ·  wholly ·  sheer ·  vastly ·  mainly ·  downright ·  abound  *(init:  kinda ·  MANY ·  freaking ·  staunch ·  Being)*
- `query S_z`: \tthe ·  sole ·  mere ·  alleged ·  beige ·  airy ·  sheer ·  raw  *(init: (the · \tthe ·  Were ·  gone ·  going)*
- `query R`:  hundred ·  respective · ersh ·  ..."\n ·  Aware · ntity · erc · (er  *(init: ito ·  \\' · uder ·  parts · اد)*
- `query R_z`:  respective ·  hundred · ersh ·  ..."\n ·  Aware · ntity · erc · consts  *(init: ito · XXX ·  parts · uder · اد)*

**Top keys:**

- .⏎Words appear on the screen.⏎⏎‘Combatant⟪ No⟫. 
-  done.⏎⏎⏎If we equate teaching and learning in⟪ HE⟫ to a
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  title.smoke⏎⏎Predator of Flame⏎⏎Laura⟪ a⟫woke to
-  keep your audience’s interest in mind, practice “⟪other⟫-oriented”
-  ▼⏎⏎Crimes Against Tourists⏎⏎Guide⟪ No⟫.26
-  all else fails, you can use something like goto⟪ my⟫ pc.
- This is the start of the US-China trade war⟪ Us⟫ china trade

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  we know, that it isn't any⟦ al⟧  →  , that it isn't any⟪ al⟫mighty  (0.95, h9)
-  As” button to take control of about⟦ ⟧  →   button to take control of about⟪ ⟫90  (0.99, h9)
-  these were all I had to keep my⟦ to⟧  →   all I had to keep my⟪ to⟫ots  (0.95, h9)
-   1. For the love of⟦ pe⟧  →  1. For the love of⟪ pe⟫at  (0.99, h9)
-  the weekly visit. You have to sat⟦-⟧  →   visit. You have to sat⟪-⟫ is  (0.99, h9)
-  but such intemperate opinion took the⟦ she⟧  →   intemperate opinion took the⟪ she⟫en  (0.91, h9)

#### L14 kv4 c4 (head h9) — work 0.021, rate 0.467 | cos(k, init)=0.85, cos(q, init)=0.65, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`: Her · Our ·  Her ·  our ·  Our · His · Their · their  *(init: Her ·  Her · His · she · \tmy)*
- `key S_z`: Her · his · Their · His ·  Her · “Our · their ·  His  *(init: Her · their ·  Her · Their · his)*
- `key R`: /her · xious · -way · thing · KA · /she · quals ·  dreaded  *(init: xious · quals · thing · ighbor · /her)*
- `key R_z`: xious · /her · -way · KA · quals · owing ·  dreaded ·  We  *(init: quals · xious · /us · .We · rror)*
- `query S`:  somehow ·  abound ·  purely ·  rampant ·  sadly ·  supposedly ·  huge ·  largely  *(init:  abound ·  freaking ·  purely ·  huge ·  kinda)*
- `query S_z`:  ours ·  theirs ·  somehow ·  behave ·  behaved ·  therein ·  nowhere ·  behaves  *(init: their · same ·  shear · “Our ·  OUR)*
- `query R`:  these ·  These ·  we ·  each ·  our ·  finally ·  We ·  Our  *(init: /she · ToOne ·  annual · /her ·  Wich)*
- `query R_z`:  these ·  These ·  we ·  each ·  We ·  our ·  finally ·  precisely  *(init: /she · ToOne ·  annual ·  yearly ·  Wich)*

**Top keys:**

-  in the knowledge that tomorrow may be entirely different.⟪ One⟫ such root
-  Pfeiffer, Ph.D., M.D.⏎⟪Our⟫ grateful acknowledgement
-  is Kinng with an Irish jig.⏎⏎Instantly⟪ An⟫u Malik
-  about the passive generation of income through cryptocurrencies, and⟪ all⟫ you have
-  Haiti have focused on large programs and government intervention.⟪ My⟫ experience tells
-  processes contributed to questionable data. But over time,⟪ our⟫ strategic objectives
-  him from the barbaric deviation of his philosophy.⏎⏎⏎⟪an⟫ilkur
-  lurk inside will be erased. There lies,⟪ one⟫ command,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  sidelines. More groanworthy amusement.⟦ ⟧  →   an Irish jig.⏎⏎Instantly⟪ An⟫u  (0.56, h9)
-  to maintain consistency across different data structures.⏎⏎⟦     ⟧  →   already have their own lock.⟪ My⟫ proposal  (0.61, h9)
-  an obsessive concern with the future. This⟦ means⟧  →   in this context is that normally⟪ our⟫ mind  (0.42, h9)
-  unknown cause" is a better term.⟦ ⟧  →  " is a better term.⟪ ⟫1  (0.86, h9)
-       were given these response. "he⟦he⟧  →   given these response. "he⟪he⟫h  (0.84, h9)
-  Australian Food and Grocery Council limits its liability⟦.⟧  →   this website. Without limitation,⟪ no⟫ warranty  (0.25, h9)

#### L14 kv4 c51 (head h9) — work 0.021, rate 0.495 | cos(k, init)=0.25, cos(q, init)=0.02, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`:  colonial ·  criminal ·  psychiatric ·  psychedelic ·  fluorescent ·  residential ·  volcanic ·  automation  *(init: ,d ·  insert · \tc ·  muc ·  degree)*
- `key S_z`:  colonial ·  Colonial ·  residential ·  Colombian ·  volcanic ·  fluorescent ·  Residential ·  Cloud  *(init: uc · 038 ·  degree ·  uc ·  insert)*
- `key R`: ly · ization · ity · isation · ities ·  itself · izing · ist  *(init: him · room ·  them ·  him · -level)*
- `key R_z`: isation · ization · ity · ly · izing · ities ·  attain · some  *(init: /ca · room · masters ·  pretty ·  centre)*
- `query S`: """\r\n\r\n · Gr · Sub · ."""\n · """\n · Cr · (C · .G  *(init:  very ·  abound ·  awhile ·  greatly ·  able)*
- `query S_z`: Sub · .SP · AC · INAL · PLICATION · .COL · .G · >${  *(init:  able ·  insert ·  attempt ·  urge ·  add)*
- `query R`: - · _ ·  host · -ass · chin · inn · ^- · host  *(init:  tern ·  ones ·  mult · 其中 ·  little)*
- `query R_z`: -ass · _ · - ·  host · -Ass · Unhandled · ilians · Bas  *(init:  tern ·  little · 其中 ·  ones · resses)*

**Top keys:**

-  social consequences. CHAPTER 20 EMOTION 529⟪ Binary⟫ options 
- actions, Regulations and Compartmentalization⏎⏎Ac⟪ademic⟫ article⏎
-  for an engaging young couple, who happen to have⟪ intellectual⟫ disabilities.⏎⏎
- yno nipples fat inverted fat always monitor to measure⟪ medical⟫ health before
-  that nothing should be done for the poor on a⟪ political⟫/structural
- ⏎⏎I'm not sure what you mean by '⟪PHP⟫ Email Migration
-  Let's talk about the recent past.⏎⏎So much⟪ financial⟫ news,
-  government, the Canadian military is partnering with Regina’s⟪ Public⟫ and Catholic

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a cell.⏎⏎MOL222 Experimental⟦ Molecular⟧  →  .⏎⏎MOL222 Experimental⟪ Molecular⟫ Biology  (0.71, h8)
- a wa Wakatte Kurenai (⟦Less⟧  →   Go! Rock Lee (Less⟪ Vocal⟫)⏎  (0.48, h8)
-  there's demand; it's about the⟦ red⟧  →   demand; it's about the⟪ red⟫ tape  (0.55, h8)
- al agencies.⏎⏎And if they aren't⟦ public⟧  →   the NBA were a quasi-government⟪al⟫ agency  (0.14, h8)
- ized to shamatha) "calm⟦ ab⟧  →   shamatha) "calm⟪ ab⟫iding  (0.97, h9)
-  of its location near the front of the⟦ cr⟧  →   location near the front of the⟪ cr⟫anium  (0.97, h9)

#### L14 kv4 c61 (head h8) — work 0.018, rate 0.439 | cos(k, init)=0.46, cos(q, init)=0.43, cos(k, q)=+0.34

**Lens reads (trained; init in parentheses):**

- `key S`:  frontline ·  blockbuster ·  grocery ·  herbal ·  automotive ·  colourful ·  Mama ·  planetary  *(init: ()))\n\n · """\r\n\r\n · ."""\n · ！」 · ！\n\n)*
- `key S_z`:  herbal ·  automotive ·  planetary ·  Graphic ·  solar ·  cmdline · ®, · /*.  *(init: ！」 · ━━ · }". · {}". · ).*)*
- `key R`: /or · /OR ·  Though · amp ·  &# · edException · wards ·  countless  *(init:  The ·  They ·  This ·  These · 【)*
- `key R_z`: /or · /OR ·  Though ·  Because ·  secondo · Indeed · —\n\n · wards  *(init:  They · 【 ·  The ·  For ·  This)*
- `query S`:  blatantly ·  blatant ·  badass ·  abound ·  burgeoning ·  cleanly ·  vastly ·  murky  *(init:  voksne ·  adapters · _adapter ·  REUTERS ·  squid)*
- `query S_z`:  plastics ·  capitalism ·  selfish ·  petrol ·  cleanliness ·  hamstring ·  cleanly ·  gardening  *(init: _sleep ·  adapters · ningen ·  voksne ·  dishwasher)*
- `query R`:  under · .\n\n ·  over ·  outside ·  undercover ·  ata ·  [& · ath  *(init: .\n\n · .\n · ._\n\n · >.\n\n · ).\n\n)*
- `query R_z`:  under · .\n\n ·  outside ·  over ·  ata · ath ·  undercover ·  [&  *(init: .\n\n · .\n · ._\n\n · .\n\n\n\n\n\n · >.\n\n)*

**Top keys:**

-  of the command sends shivers down their spines⟪.⟫ They ⏎
-  The truth is, it was a long time coming⟪ --⟫ his racism
-  everyone, I will have two blog posts this week⟪!⟫ Because I
-  just treating the symptoms, leaving the gaping wound untouched⟪.⟫ A strategic
- oco and Susser have fueled speculation about where growth⟪--⟫both through
- atari⏎⏎Would love a comment every so often⟪ <<⟫⏎⏎Sh
-  on vacation, and less likely to observe safety precautions⟪.⟫ Furthermore,
-  individual children at the end of school-based athletic games⟪.⟫ "The

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  venues have a “similar season to tourism⟦,”⟧  →   a “similar season to tourism⟪,”⟫5  (0.79, h9)
-  and more tea.⏎All. Day.⟦ Long⟧  →   savour and enjoy with abandon⟪.⟫ Because  (0.09, h9)
- . This mush clogged the drill bit⟦ quickly⟧  →  ce from the toop surface⟪ all⟫ the  (0.19, h9)
-  escape of farmed fish into nearby water⟦ways⟧  →   contaminated water to local water bodies⟪.⟫   (0.21, h9)
-  "Or I'll kill you off right⟦ here⟧  →   Wouldn't you agree on that⟪?⟫ But  (0.08, h9)
-  war. Then it just gets horrible from⟦ there⟧  →      And the story continues.⟪ ♥⟫Listening  (0.09, h9)

### L14 kv5

#### L14 kv5 c7 (head h11) — work 0.042, rate 0.517 | cos(k, init)=0.28, cos(q, init)=0.58, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`:  abound ·  pervasive ·  blatantly ·  rampant ·  looming ·  hefty ·  startling ·  openly  *(init:  ak · dbl ·  suk ·  Gl ·  Suk)*
- `key S_z`:  afflict · incoming ·  exempt ·  pervasive ·  infancy ·  facial ·  originates ·  frontline  *(init: ogl ·  suk · _upd · incl ·  subdiv)*
- `key R`:  &# · &# ·  `` · &nbsp · ...\n\n\n · `` ·  ``( ·  \\$  *(init: zon · PIC · soever · ders · ulating)*
- `key R_z`:  &# · &# ·  `` ·  ``( ·  \\$ · `` · \\_ · &nbsp  *(init: zon · Pow · loading · PIC · ulating)*
- `query S`:  abound ·  freaking ·  downright ·  squarely ·  vastly ·  arguably ·  looming ·  eclectic  *(init:  freaking ·  abound ·  supposedly ·  looming ·  squarely)*
- `query S_z`:  wohl ·  petty ·  abound ·  blindly ·  bliss ·  outpost ·  của ·  fuss  *(init:  wohl ·  supposedly ·  petty ·  abound ·  purposely)*
- `query R`: \u200b ·  […]\n\n ·  \u200b ·  \xad · 【 · \u200c · і ·  &#  *(init: ++++++++ ·  overt ·  suck · raft ·  unknow)*
- `query R_z`:  […]\n\n · \u200b ·  \xad · 【 ·  \u200b · і · \u200c ·  &#  *(init:  unknow · ++++++++ ·  overt · \xa0 ·  suck)*

**Top keys:**

-  social consequences. CHAPTER 20 EMOTION 529⟪ Binary⟫ options 
- Y⏎Site Menu ▼⏎⏎Crimes Against⟪ Tour⟫ists⏎⏎
- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
- , like the time he refused to rent apartments to⟪ black⟫ people,
- ) -- 12/26/2012 --⟪ Mart⟫ell Brothers
- 's independence on 14 May 1948,⟪ American⟫ President Truman
-  the article. I definitely do think solar energy and⟪ tiny⟫ houses go

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  dining has changed dramati- cally⟦ over⟧  →   visit. You have to sat⟪-⟫ is  (0.43, h11)
-  data. ⏎⏎We started this process⟦ in⟧  →  The City of⟪ To⟫pe  (0.47, h11)
-  852 1023?⏎⏎⏎⏎⏎⏎⏎How⟦ is⟧  →  A⟪pt⟫itude  (0.49, h11)
-  transit.⏎⏎Some common manifestations of ด⟦ู⟧  →  Some common manifestations of ด⟪ู⟫ด  (0.47, h11)
- only $10⏎Minimum option price⏎⏎⟦How⟧  →  ⟪Gain⟫ up  (0.28, h11)
-  Stories Of The Week (August 3⟦,⟧  →   (August 3, ⟪201⟫3  (0.55, h11)

#### L14 kv5 c10 (head h11) — work 0.040, rate 0.400 | cos(k, init)=0.73, cos(q, init)=0.56, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  suk ·  ak ·  Adri ·  Gl ·  succ ·  Suk ·  vr ·  gl  *(init:  pro ·  pr ·  tr · \tcurr ·  Pr)*
- `key S_z`:  suk ·  succ · .Br ·  Succ ·  cep ·  opc ·  gl · ogl  *(init:  pro · \tgr ·  supp ·  gri ·  qp)*
- `key R`: imax · avs · ves · ulations · ulators · ulation ·  Blanc · aco  *(init: PIC · idents · istan · äng · irable)*
- `key R_z`:  Blanc · ulations · imax · SIM · avs · otic ·  Gio · PIC  *(init: idents · PIC · ensored · ximity · Mais)*
- `query S`:  amidst ·  kinda ·  freaking ·  rampant ·  glorious ·  supreme ·  looming ·  paternal  *(init:  amongst ·  vibe ·  emulate ·  aka ·  lil)*
- `query S_z`:  nir ·  paternal ·  vera ·  vero ·  Lime ·  sui ·  fascist ·  shutil  *(init:  nv ·  Linden ·  nen ·  numa ·  hn)*
- `query R`: ajaran ·  non ·  chick · omm ·  physical · (-- ·  hybrid ·  anti  *(init: ực ·  quasi ·  rumors · trinsic · ờ)*
- `query R_z`: ajaran ·  non · omm · (-- ·  anti ·  physical ·  hybrid ·  plurality  *(init: ực ·  rumors ·  quasi ·  rumours · trinsic)*

**Top keys:**

-  as strong so for instance I had my dd on⟪ cl⟫omid 
-  Glove last year yet was not offered arbitration.⟪ De⟫Witt
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
-  Avril Lavigne? Short answer: No,⟪ Av⟫ril has
-  is about 30% busy. Profiling the⟪ nam⟫enode
-  the show with hazaar enthu introductions.⟪ Disco⟫ lights flashed
- , while Cypripedium, or lady’s⟪ slip⟫per orch
-  enough.⏎⏎⏎Is e-learning caught in the glare and⟪ sway⟫ of simply

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  rain. In case there is a shot⟦ at⟧  →   is not that large enough to⟪ ob⟫lige  (0.28, h11)
-  if you are pregnant or breast-feeding⟦,⟧  →   see how you get on with⟪ par⟫acet  (0.30, h11)
-  beans. They have been dubbed “the⟦ natural⟧  →  's meant to be a natural⟪ cl⟫omid  (0.48, h11)
- -governmental agencies.⏎⏎And if they aren⟦'t⟧  →   the league will transform them into⟪ quasi⟫-government  (0.58, h11)
-  build 30 in Atlanta and only two⟦ in⟧  →  Trip first started building stores in⟪ St⟫.  (0.52, h11)
-  Saturn transit. Despite having the interpretation from⟦ the⟧  →   the astrological indicators from the⟪ trans⟫its  (0.14, h11)

#### L14 kv5 c53 (head h11) — work 0.034, rate 0.474 | cos(k, init)=0.81, cos(q, init)=0.61, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  incl ·  Gl · Gl · incl ·  suk ·  inf · dbl ·  Adri  *(init:  ak · dbl ·  suk ·  Gl ·  Suk)*
- `key S_z`: _upd · ogl ·  refl · incl ·  excl ·  incl ·  Gl · /gl  *(init: ogl ·  suk · _upd ·  subdiv · incl)*
- `key R`: atively · ply · orthand · wards · ément · antly · 'l · ended  *(init: PIC · zon · soever · antly · ders)*
- `key R_z`: antly · atively · .wik · Pow · ended · ply · ursively ·  certains  *(init: zon · Pow · loading · ply · ulating)*
- `query S`:  abound ·  freaking ·  arguably ·  squarely ·  blatantly ·  supposedly ·  invariably ·  allegedly  *(init:  freaking ·  abound ·  supposedly ·  looming ·  mainly)*
- `query S_z`:  vested ·  caucus ·  advoc ·  ineff ·  loophole ·  wohl ·  predomin ·  pave  *(init:  petty ·  abound ·  supposedly ·  purposely ·  outing)*
- `query R`:  suck · oure · в ·  нап · amen ·  с ·  раз · ог  *(init:  suck · ++++++++ ·  overt ·  unknow · raft)*
- `query R_z`:  suck · oure · amen ·  нап · в ·  с · )\n\n\n\n\n\n\n\n ·  раз  *(init:  suck · \xa0 · ++++++++ ·  […]\n\n ·  unknow)*

**Top keys:**

-  year’s Master of Man, hence the similar title⟪.sm⟫oke⏎⏎
-  grandfather’s only child’s sons is related to me⟪?⏎⏎⏎⏎⏎⏎⟫A and
- im⏎Translated by: Aoitenshi⏎⏎⟪«⟫ Prev Chapter
-  the Uranus transit.⏎⏎Some common manifestations of ⟪ด⟫ูด
-  Shiritsu Ebisu Chuugaku — solarblade⟪ @⟫ 6
-  variables like this. –  chrisaycock⟪ Jan⟫ 15
- ⏎⏎12,202pages on⏎this wiki⏎⟪Add⟫ New Page
-  military recruitment campaign as part of Saskatchewan’s school curriculum⟪ exempl⟫ifies the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  in has improved. They have done a⟦ better⟧  →   visit. You have to sat⟪-⟫ is  (0.24, h11)
-  about a VPN connection.⏎⏎share¦im⟦prove⟧  →   in advanced!!⏎⏎share¦im⟪prove⟫ this  (0.15, h11)
- , at what frequency.⏎⏎share¦im⟦prove⟧  →  Other suggestions?⏎⏎share¦im⟪prove⟫ this  (0.25, h11)
- 'll find more options.⏎⏎share¦im⟦prove⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (0.29, h11)
- ?)⏎Can't really pick a favorite childhood⟦ book⟧  →  . Being broke is no joke⟪ haha⟫⏎  (0.64, h11)
-  thank you, Indian Idol!⏎⏎⏎megan⟦ said⟧  →  , Indian Idol!⏎⏎⏎megan⟪ said⟫...⏎⏎  (0.84, h11)

#### L14 kv5 c12 (head h11) — work 0.033, rate 0.501 | cos(k, init)=0.20, cos(q, init)=0.31, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`:  fort ·  Turbo ·  Bam ·  soup ·  swamp ·  turbo · Trump · snap  *(init: \')")\n · '))\n\n · Application · '))\n · )])\n\n)*
- `key S_z`:  fort ·  wcs · preset ·  simp · (buff · snap ·  deport · Snap  *(init: -output · ound · conduct · #print · meet)*
- `key R`: –– ·  instead · ât · ё ·  &# · â · -- ·  ($(  *(init:  in ·  versus ·  on ·  but ·  across)*
- `key R_z`: –– ·  instead · ё · ât ·  that ·  Instead · ane ·  without  *(init:  in ·  as ·  versus ·  on ·  across)*
- `query S`:  freaking ·  supposedly ·  weird ·  hopefully ·  kinda ·  hugely ·  basically ·  vastly  *(init:  genuinely ·  seek ·  seeks ·  albeit ·  truly)*
- `query S_z`:  physic ·  whoever ·  versa ·  ugly ·  luggage ·  Indy ·  uncomment ·  freaking  *(init:  seek ·  reste ·  seeks · 'être ·  merits)*
- `query R`: Ã ·  ...\n · ......\n\n · ...\n ·  ”\n\n ·  suck ·  ...\n\n · ++++++++  *(init:  meaningful ·  progress ·  conclus ·  successful ·  profitable)*
- `query R_z`: Ã ·  suck ·  ”\n\n · ......\n\n · ++++++++ ·  ...\n ·  feedback ·  wor  *(init:  meaningful ·  progress ·  profitable · -success ·  successful)*

**Top keys:**

-  is not a good GM. Together they are a⟪ disaster⟫ waiting to
-  pure bliss and ignorance. And there's always a⟪ loophole⟫ out of
-  cause is what I call the action/activity conund⟪rum⟫.⏎⏎⏎1
-  for all those 1860 seconds.⏎⏎      My⟪ proposal⟫ is to
-  challenge out to which I actually want to post a⟪ response⟫. So
-  belch (at 3:12 in this⟪ vid⟫). You
-  infrastructure in South America so that Colombia becomes the regional⟪ hub⟫ for operations
- From a fan-girl point of view, Kasie⟪ West⟫ because I

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  already. In fact... Your existence is⟦ a⟧  →  . And there's always a⟪ loophole⟫ out  (0.86, h11)
- ermo needed to establish a competitive advantage,⟦ this⟧  →  ermo needed to establish a competitive⟪ advantage⟫,  (0.58, h11)
-  vulnerability in a Google+ API. As⟦ a⟧  →   for possible fraudulent transactions as a⟪ fallout⟫ of  (0.73, h11)
- , and put it right in front of⟦ the⟧  →   pulls in hundreds of videos for⟪ vets⟫,  (0.37, h11)
-  unlikely you would die from it. The⟦ general⟧  →   the salmonella bacteria. The⟪ odds⟫ of  (0.34, h11)
- 't pick just one. Anything by Kas⟦ie⟧  →   point of view, Kasie⟪ West⟫ because  (0.79, h11)

### L14 kv6

#### L14 kv6 c2 (head h13) — work 0.046, rate 0.469 | cos(k, init)=0.81, cos(q, init)=0.52, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  cornerstone ·  trajectory ·  publication ·  notification ·  inventory ·  lineage · particle ·  registration  *(init:  Structure ·  particle ·  ticket ·  structure ·  Letter)*
- `key S_z`: .resource · particle ·  waypoint · .Region · _trial ·  inventory ·  publication · [event  *(init:  waypoint · .Track ·  Route · [test · (entry)*
- `key R`: able · less · -wise · (s · [s · lessly · swith · Reviewed  *(init: less · -wise · able · (s · swith)*
- `key R_z`: -wise · able · less · [s · Figure · /function · (s · sto  *(init: less · -wise · mates · swith · courses)*
- `query S`:  freaking ·  abound ·  onslaught ·  vastly ·  blatantly ·  looming ·  downright ·  blatant  *(init:  freaking ·  abound ·  looming ·  rampant ·  supposedly)*
- `query S_z`:  paving ·  collider ·  trickle ·  pave ·  pedals ·  propre ·  blackmail ·  smear  *(init:  domaine ·  own ·  venture ·  owning ·  worldly)*
- `query R`:  suck · ügen ·  Sexy · conti ·  accordingly ·  trad ·  consist · ery  *(init: raft ·  overt ·  physical ·  signature ·  cons)*
- `query R_z`:  suck ·  trad · ügen ·  Sexy ·  accordingly · conti ·  consist · ery  *(init: raft · ″ ·  physical ·  overt ·  ..."\n\n)*

**Top keys:**

- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
- ⏎⏎Never go through cash for pointless supplies that you⟪ donor⟫ actually requires
- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
-  duct (25%). These stones give rise to a⟪ progression⟫ of symptoms
-  heights beyond imagination. Tru Def and Trevoy⟪ Pointer⟫ have put
-  a 2 week history of chills and non⟪-product⟫ive cough
-  illness is small, can be a daunting task.⟪ Management⟫ will always
-  0 1 4 Each location features a⟪ schedule⟫ and score

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Up-to-date as you will be,⟦ you⟧  →   cash for pointless supplies that you⟪ donor⟫ actually  (0.63, h13)
- , at what frequency.⏎⏎share¦im⟦prove⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.50, h13)
-  about a VPN connection.⏎⏎share¦im⟦prove⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.30, h13)
- 'll find more options.⏎⏎share¦im⟦prove⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.45, h13)
-  soy balance me out?⏎no reactions⏎⏎⟦comments⟧  →   me out?⏎no reactions⏎⏎⟪comments⟫ (  (0.60, h13)
- irected from Luna moth)⏎Jump to:⟦ navigation⟧  →   Luna moth)⏎Jump to:⟪ navigation⟫,  (0.90, h13)

#### L14 kv6 c13 (head h13) — work 0.037, rate 0.541 | cos(k, init)=0.30, cos(q, init)=0.45, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`:  staunch ·  boast ·  encompass ·  possess ·  boasts ·  uphold ·  soak ·  openly  *(init: Council ·  conservation ·  council ·  connection ·  celebration)*
- `key S_z`:  soak ·  encompass ·  bake ·  boast ·  bead ·  possess ·  bind ·  beck  *(init: Council ·  attended ·  Countdown ·  Concert ·  council)*
- `key R`:  &# ·  `` ·  \\$ · \\_ · \\- ·  \\` · \\u · &apos  *(init: actively · istically · ously · ingly · ably)*
- `key R_z`:  &# ·  `` ·  \\$ · \\_ · \\- ·  \\` · \\u ·  ’  *(init: actively · istically ·  Shel · ously · bfd)*
- `query S`:  freaking ·  largely ·  mostly ·  looming ·  basically ·  vastly ·  supposedly ·  hopefully  *(init:  looming ·  largely ·  abound ·  freaking ·  eer)*
- `query S_z`:  worldly ·  pedal ·  media ·  eventual ·  literal ·  tripod ·  pedals ·  earthly  *(init:  workload ·  leveled · .are ·  was ·  lived)*
- `query R`:  \u200b\u200b · crud · SEE · cents ·  bu · omers ·  crunch ·  ostensibly  *(init: &# ·  dynamically · ych ·  &# ·  continuously)*
- `query R_z`: crud · SEE ·  \u200b\u200b · omers · cents ·  bu ·  crunch · /cmd  *(init: &# ·  dynamically · ych ·  &# ·  continuously)*

**Top keys:**

-  Menu ▼⏎⏎Crimes Against Tourists⏎⏎⟪Guide⟫ No.
-  PhD⏎In Creole kapab means "⟪can⟫" or
-  to rent apartments to black people, or the time⟪ be⟫ brought women
-  Luna Moth, Megan McCarty141.jpg⏎⟪Act⟫ias l
- ADOOP-1269⏎⏎DFS Scalability:⟪ nam⟫enode
-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
-  8-10 4 year olds (plus⟪ Had⟫) for
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  think about having no trained professionals to “⟦maint⟧  →   having no trained professionals to “⟪maint⟫ain  (0.65, h12)
-  year) or even first base.⏎⏎That⟦ being⟧  →   or even first base.⏎⏎That⟪ being⟫ said  (0.78, h12)
- ieving that a strong Israel is a sine⟦ qua⟧  →   a strong Israel is a sine⟪ qua⟫ non  (0.91, h12)
-  "can do". I firmly believe that⟦ “⟧  →  ole kapab means "⟪can⟫"  (0.41, h12)
-  proteins and protein complexes in normal cells and⟦ under⟧  →   protein complexes in normal cells and⟪ under⟫   (0.68, h12)
-  making me all teary eyed and reminiscent⟦,⟧  →   have been the case. And⟪ may⟫ God  (0.58, h12)

#### L14 kv6 c28 (head h12) — work 0.037, rate 0.421 | cos(k, init)=0.42, cos(q, init)=0.61, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`:  area · “. ·  section ·  Stephan ·  group ·  Area ·  property ·  parameter  *(init: ”。 · ]\r\n\r\n ·  ##### · ")] · .""")*
- `key S_z`:  Area · \\: · “, · “. ·  ) ·  section ·  )* ·  Factor  *(init: >. · "]. · >". · \t    · >,)*
- `key R`:  &# · <!-- · `` · <![ ·  `` · \x08 · Â · \ufeff  *(init: an · рг · \ufeff · ction · oci)*
- `key R_z`: <!-- ·  &# · <![ · /games · Â · von ·  retr · ``  *(init: \ufeff · рг ·  You · /msg · an)*
- `query S`:  freaking ·  mainly ·  oddly ·  stuff ·  supposedly ·  Often ·  Ironically ·  angst  *(init:  vastly ·  freaking ·  openly ·  staunch ·  squarely)*
- `query S_z`: 稍 ·  digs ·  how ·  pov ·  Sevent ·  digging · .How ·  Often  *(init:  Disconnect ·  Respond ·  Doesn ·  Typ ·  jusqu)*
- `query R`:  might ·  may ·  can ·  would ·  could ·  will ·  are · might  *(init: ca · c · oth · an · ogram)*
- `query R_z`:  might ·  may ·  can ·  would ·  are ·  could · might ·  were  *(init: ca · c · oth · nt · an)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
-  of the command sends shivers down their spines⟪.⟫ They ⏎
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- ceptions of unknown cause" is a better term.⟪ ⟫1.⏎
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Haag has been in the business for⟦ ⟧  →   has been in the business for⟪ ⟫30  (0.85, h12)
-  person- al and social consequences. CHAPTER⟦ ⟧  →   al and social consequences. CHAPTER⟪ ⟫20  (0.97, h12)
- ⏎⏎9 Answers 9⏎⏎up vote⟦ ⟧  →   Answers 9⏎⏎up vote⟪ ⟫2  (0.95, h12)
- . –  chrisaycock Jan⟦ ⟧  →    chrisaycock Jan⟪ ⟫15  (0.92, h12)
- iana⏎    2019-04⟦-⟧  →      2019-04⟪-⟫16  (0.85, h12)
- ash let loose a belch (at⟦ ⟧  →   loose a belch (at⟪ ⟫3  (0.65, h12)

#### L14 kv6 c38 (head h13) — work 0.023, rate 0.443 | cos(k, init)=0.56, cos(q, init)=0.51, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`:  connection ·  organizer · (country ·  Connection ·  connector · (entry ·  starvation ·  ticket  *(init:  Property ·  measurement ·  Record ·  computation · Measurement)*
- `key S_z`: (country · ournament · (destination · (entry · (phase · .phone · [position ·  functor  *(init: .error ·  Observation · .Region · (record ·  Property)*
- `key R`: -related · mate · less · mates · -specific · men · swith · -only  *(init: mers · less · -based · ual · ful)*
- `key R_z`: mate · mates · -related · less ·  Forgot · men · ual · ividad  *(init: mers · ividad · -Based · -based · -driven)*
- `query S`:  freaking ·  hopefully ·  getting ·  nearing ·  maybe · maybe ·  confusing ·  Mostly  *(init:  Croatian ·  🙂 · ### ·  hashMap ·  Blockchain)*
- `query S_z`: going ·  losing ·  getting ·  unin ·  Putting ·  FOR ·  Losing ·  winning  *(init:  Latest ·  hashMap ·  Hibernate ·  nxt ·  pandas)*
- `query R`:  distant ·  individual · strate ·  labor ·  the ·  conventional · put ·  immigration  *(init:  technological · science · proto ·  technologies ·  informational)*
- `query R_z`:  distant ·  individual · strate ·  the ·  immigration ·  conventional ·  safety ·  labor  *(init:  technological · science · proto · .land ·  war)*

**Top keys:**

-  Vigorous activity, e.g. significant amounts of⟪ sport⟫ or stren
-  difference between these two concepts. In this analogy,⟪ activity⟫ is what
- -type headache. But note: you should not take⟪ pain⟫killers
-  feels like a colic. Most often, sudden⟪ meal⟫-time swelling
-  Eventually I just gave up.⏎⏎Playing games!⏎⏎Finally⟪ party⟫ time arrived
-  that you want? I wasn't really one for⟪ school⟫" i
- If we include fevers, environmental pains, and⟪ drug⟫ reactions,
-  need is to be empowered to achieve their potential through⟪ education⟫, environmental

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  So, it is probably best to see⟦ how⟧  →   you take a further dose of⟪ pain⟫killer  (0.32, h13)
-  in any way. While telling people to⟦ find⟧  →   to say that people should find⟪ work⟫ and  (0.74, h13)
- 's never occurred to me to search Youtube⟦ for⟧  →  "People don't search Youtube for⟪ veteran⟫ info  (0.56, h13)
-  concern with the future. This means that⟦ usually⟧  →   The agitation is the agitation of⟪ thought⟫.  (0.52, h13)
-  the more calories your body needs even while⟦ searching⟧  →   calories your body needs even while⟪ searching⟫.⏎⏎  (0.36, h13)
- -performance athletes⏎  6. Vig⟦orous⟧  →  ⏎  3. Light⟪ activity⟫,  (0.26, h13)

### L14 kv7

#### L14 kv7 c118 (head h14) — work 0.075, rate 0.493 | cos(k, init)=0.28, cos(q, init)=0.51, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  paving ·  uphold ·  looming ·  Mama ·  pave ·  Leak ·  fostering ·  hype  *(init: :E · Curr · _r · _Y · —I)*
- `key S_z`:  Lookup ·  Yield ·  Nacht ·  mating ·  Leak ·  paving ·  Recover ·  Harness  *(init: Curr · —I · [P · [Y ·  і)*
- `key R`:  &# · &# · \x08 ·  `` ·  \\$ · `` ·  ``( ·  \\`  *(init:  heroine · aeda · avel · igg · -Mail)*
- `key R_z`:  &# · ё · \x08 ·  \\$ · &# ·  `` ·  erectile ·  \\`  *(init: aeda ·  objet ·  genetically ·  chromosome · AK)*
- `query S`:  freaking ·  abound ·  supposedly ·  mainly ·  hopefully ·  looming ·  squarely ·  basically  *(init:  basically ·  freaking ·  purposely ·  aforementioned ·  supposedly)*
- `query S_z`:  freaking ·  supposedly ·  upsetting ·  Spacer ·  petty ·  selfish ·  magically ·  taboo  *(init:  vibration · pll ·  vibrator ·  Rebecca ·  Caucus)*
- `query R`: ++++++++ · \\xa · GLOBALS ·  Amazing ·  happily · )\n\n\n\n\n\n\n\n · idor ·  gover  *(init: cents · pher · ****\n ·  Election · ogr)*
- `query R_z`: ++++++++ · \\xa · GLOBALS ·  Amazing · )\n\n\n\n\n\n\n\n · ium ·  happily · abella  *(init: cents · pher · ****\n ·  Election · heimer)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  examining the vari- ables described above in the⟪ Area⟫ arrangement.
-  one looks clearly different.⏎⏎He must be from the⟪ Leader⟫ class.
- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al
-  res- taurants have a reading program and a⟪ Meat⟫head of
-  last accessed July 7, 2020,⏎⏎⟪Next⟫ Article:
- -21, 2015 Portland, OR⏎⏎⟪Center⟫ for Problem
- Actias luna) is a lime-green,⟪ Near⟫ctic Saturn

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  I took clomid :) good luck x⟦⏎⏎⟧  →  ?⏎no reactions⏎⏎comments (⟪7⟫)⏎⏎  (0.46, h14)
-  12:14⏎⏎1 Answer ⟦1⟧  →   the 2-minute tour ×⟪⏎⏎⟫In  (0.77, h15)
-  with menu options available to children, in⟦ addition⟧  →   parents frst by iden⟪-⟫ t  (0.38, h15)
- " –  Matt Jun 4 '⟦09⟧  →   the 2-minute tour ×⟪⏎⏎⟫I  (0.31, h15)
-  I mean thank you, Indian Idol!⏎⏎⏎⟦m⟧  →   02, 2008⟪⏎⏎⟫Why  (0.67, h15)
-  and directs the singers. Martin (Alex⟦andre⟧  →   Marion-Rivard and Alexandre⟪ Land⟫ry  (0.75, h14)

#### L14 kv7 c13 (head h15) — work 0.050, rate 0.439 | cos(k, init)=0.39, cos(q, init)=0.59, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`: ‘s · ’re · ’ve ·  haha ·  dad ·  Mama ·  many ·  folks  *(init: ')\n\n\n\n · '\n\n\n\n · ]\n\n\n\n · )\n\n\n\n ·  genetics)*
- `key S_z`: :)\n · ️ · 们 ·  \\\r\n · :]\n · \\n · \n\n · _^  *(init: ^. · "]. · -layout ·  #=> · {}.)*
- `key R`: \ufeff · https · \xa0 · \xa0\n · \xa0\xa0 ·  géné · asts · eph  *(init:  \n · flat ·     ·    \n ·   )*
- `key R_z`: https · Originally · \ufeff · eva · asts · eka ·  géné ·  azi  *(init:    \n ·  \n ·  \n\n · ROY ·  This)*
- `query S`:  freaking ·  somehow ·  abound ·  understandably ·  folks ·  frankly ·  thereafter ·  anymore  *(init:  somehow ·  thereafter ·  hopefully ·  therefore ·  obviously)*
- `query S_z`:  neighbour ·  neighbor ·  Parenthood ·  itself ·  anyhow ·  meantime ·  thereafter ·  toaster  *(init: .slide ·  bien ·  behaves ·  however ·  FIXME)*
- `query R`: \n · \n\n · \n\n\n · \n\n\n\n · \xa0\n ·  \n · ,\n\n · -\n  *(init: \n · \n\n\n · \n\n ·  \n · \r\n)*
- `query R_z`: \n\n · \n · \n\n\n\n · \n\n\n · ,\n\n · -\n · -\n\n · ,\n  *(init: \n\n\n · \n ·  \n · \r\n ·   \n)*

**Top keys:**

-  together, so don't let this article discourage you⟪!⏎⏎⟫So You
-  (edit: I failed you, I’m sorry⟪)⏎⟫Short note
- August 3, 2013) - News⟪ -⏎⟫Switch Lights
-  email address has changed to⏎⏎Thanks lovelies⟪!⏎⏎⏎⟫Saturday,
-  Abcede, Senior Editor/Tobacco, CSP⟪⏎⏎⟫Jim Fisher
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
- 's do it!' and then it happened". ⟪⏎⏎⟫Two guys
- Gandhi, the patron saint of misogynists⟪⏎⏎⟫This article

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  marked the holes with a pen.⏎⏎Black⟦ hole⟧  →   ($50)⏎⏎⏎  • Drill⟪⏎⏎⟫Total  (0.18, h15)
- ือนปีเกิด⟦ are⟧  →   predict what exactly is inherently unpredictable⟪?⏎⏎⟫Often  (0.42, h15)
-  not letting mismatched socks get in the⟦ way⟧  →  Celebrate the chill⟪⏎⏎⟫8  (0.46, h15)
-  condition in which things are happening or being⟦ done⟧  →   the action/activity conundrum⟪.⏎⏎⏎⟫1  (0.21, h15)
-  Think You Want A Solar-Powered Tiny⟦ House⟧  →  't let this article discourage you⟪!⏎⏎⟫So  (0.88, h15)
-  back at a couple of attacks which made⟦ headlines⟧  →  rief of Year 2018⟪⏎⏎⟫As  (0.46, h15)

#### L14 kv7 c36 (head h15) — work 0.038, rate 0.484 | cos(k, init)=0.65, cos(q, init)=0.62, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`:  Linear ·  Intermediate · Linear ·  Inter ·  Deferred ·  Differential ·  depleted ·  Adaptive  *(init:  IList · Six · [D ·  Diaz · [Z)*
- `key S_z`:  Linear · Linear ·  Readonly · .Redirect ·  Sequential ·  Intermediate ·  Restricted ·  Unter  *(init:  Diaz ·  IList · [Z ·  Dial ·  Moz)*
- `key R`: -type · -L · / · /L · -index · /S · /F · edis  *(init: herits · gnore · cluding · igg · teen)*
- `key R_z`: -L · /F · -index · _L · _T ·  intermediate ·  criteria · /L  *(init: herits · gnore · cluding · sciously · igg)*
- `query S`: """\r\n\r\n · """\n · '''\r\n · ()))\n\n · """\n\n · """\r\n · Su · ')\r\n\r\n  *(init: """\r\n\r\n · """\n · """\n\n · """\n\n\n · """\r\n)*
- `query S_z`:  登 · Su · LOSS · ida · 240 · 540 · dia · /**\n  *(init: FA · ugu ·  FA · "G · adan)*
- `query R`: </ · ?</ · ]</ · )</ · '</ · &quot · "</ · &amp  *(init: :</ · ?</ · ]</ · .</ · </)*
- `query R_z`: </ · )</ · ?</ · "</ · %</ · ]</ · "></ ·  }}</  *(init: :</ · ?</ · .</ · 。</ · }</)*

**Top keys:**

-  primates and rabbits have suggested the feasibility of an⟪ Binary⟫ trading brokers
-  LinkedIn.⏎⏎The best way to appreciate the value of⟪ End⟫orsements
-  that the methods the consume CPU the most are add⟪Stored⟫Block()
-  copy the desired format.⏎⏎EID Johnson JR.⟪ Es⟫cherich
-  They ⏎      hope that one day, the QB⟪.EX⟫E help
-  thats great, otherwise it looks comical - and⟪ II⟫4 is
-  Paper Sonora, Mexico was the ideal location for⟪ Guill⟫ermo’s
- ⏎⏎DI Calculator Disclaimer⏎⏎The values provided by the⟪ Daily⟫ Intake

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 's another good sign? When someone peppers⟦ their⟧  →   had a longer career. My⟪ End⟫orse  (0.46, h14)
-  chance of multiple eggs but they won't⟦ be⟧  →   the cycle the more chance of⟪ multiple⟫ eggs  (0.72, h14)
-  trying to connect to) needs to allow⟦ the⟧  →   but agree don't forward all⟪ R⟫DP  (0.16, h14)
-  authentic self is going to be disrupted under⟦ the⟧  →   under the influence of a Uran⟪us⟫ transit  (0.13, h14)
- atha and shiney:⏎⏎The Tibetan term⟦ is⟧  →   shiney (wylie:⟪ z⟫hi  (0.23, h14)
- ¦improve this answer⏎Backtesting⟦ and⟧  →   model and data used to run⟪ back⟫ tests  (0.23, h14)

#### L14 kv7 c8 (head h15) — work 0.034, rate 0.426 | cos(k, init)=0.52, cos(q, init)=0.83, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`: snow · ~\n\n ·  snow · /general ·  neuro · \u200b\n\n · general ·  generalize  *(init: 495 · """\n\n\n · __)\n\n\n · 49 · ')\r\n\r\n)*
- `key S_z`: .*\n · .*\n\n · \t\t\t\t\t\t\t · ..."\n · *)\n ·  ''\n · '})\n · ."\r\n  *(init: [cur · _cur ·  recom · 49 · ########################################################################)*
- `key R`:     · \xa0 · mq · \xa0\xa0\xa0 · ilos · drop · :\\/\\/ · ``  *(init: :\\/\\/ ·     · theless · dle · ets)*
- `key R_z`: mq ·     · drop · ilos ·  Brotherhood ·  raft · :\\/\\/ ·  duke  *(init: :\\/\\/ · ôte · estre · Then · [first)*
- `query S`:  livelihood · ´s ·  \xad ·  aff ·  dye ·  squir ·  nutrit ·  biz  *(init:  stuff ·  기 ·  motel ·  biz · 用)*
- `query S_z`: 造 · 户 · .copy · _mem · .setBackground · 目 ·  shutil ·  aff  *(init: _mem ·  BIND · .setBackground ·  기 · BIND)*
- `query R`: \n · \n\n · \r\n · \n\n\n · \n\n\n\n · "\n · \n    \n · '\n  *(init: \n · \n\n · \r\n · \n\n\n · "\n)*
- `query R_z`: \n · \n\n · \r\n · \n\n\n · \n\n\n\n · "\n · '\n · \n    \n  *(init: \n · \n\n · \r\n · \n\n\n · "\n)*

**Top keys:**

-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- ichia coli Cluster Evaluation⏎⏎Cite This Article⟪⏎⏎⏎⟫Highlight and
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
-  Free Speech, and Other Things People Don't Get⟪⏎⏎⟫By William
- uxley on propaganda and why we fall for it⟪⏎⏎⟫Reading through

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  be that person they look up to".⟦ ⟧  →   and then it happened". ⟪⏎⏎⟫Two  (0.66, h15)
-  and a little disappointing.⏎⏎  • Melissa⟦ ♥⟧  →  -10 15:11⟪⏎⏎⟫     (0.41, h15)
-  major for sure.⏎⏎3. Hobo⟦ Brazil⟧  →   @ 6:12 am⟪⏎⏎⏎⟫Track  (0.23, h15)
-  of Living in a Solar-Powered Tiny⟦ House⟧  →  't let this article discourage you⟪!⏎⏎⟫So  (0.42, h15)
-  15 '13 at 12:⟦42⟧  →   the 2-minute tour ×⟪⏎⏎⟫In  (0.23, h15)
- ⏎⏎Factors Contributing to Crimes Against Tour⟦ists⟧  →   readers dealing with the problem abroad⟪.⏎⏎⟫Related  (0.16, h15)

