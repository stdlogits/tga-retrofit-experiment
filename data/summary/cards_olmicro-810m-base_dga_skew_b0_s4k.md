# Stage 4 Unit Cards: allenai/olmicro-810m-base — `dga_skew_b0_s4k`

Frozen pre-norm SiLU DGA (NoPE), 64 held-out DCLM docs. Each featured unit shows its S-lens & R-lens weight reads (trained vs. ICA init, with cosines in the residual metric), its top key firings `⟪ ⟫`, and its top attention events `⟦query⟧ → ⟪key⟫`.

## Per-layer population summary (student forward pass)

| layer | firing rate (z > b) | key PR | work PR |
|---|---:|---:|---:|
| L4 | 0.496 | 16.0 | 24.8 |
| L9 | 0.486 | 16.4 | 18.9 |
| L14 | 0.483 | 17.4 | 25.6 |

## Featured units (top by work share per KV head)

### L4 kv0

#### L4 kv0 c48 (head h1) — work 0.059, rate 0.615 | cos(k, init)=0.20, cos(q, init)=0.46, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`:  inventions ·  glance ·  predictable ·  craftsmanship ·  fashionable ·  personality ·  similarities ·  obsession  *(init: \n                    \n · Dating · ()})\n · ,…\n\n ·  ''\n\n)*
- `key S_z`:  inventions ·  bgcolor ·  embodiment ·  Gloss ·  Localization · lng · shoot ·  glance  *(init: Dating · )</ · dest · \n                    \n ·  pts)*
- `key R`: :\n\n · :\n · : · :" · :The ·  (\n\n ·  the ·  vs  *(init: ?\n · ?: · ?</ · ? · ?\r\n)*
- `key R_z`: : · :\n · :\n\n ·  the · :The · :" · :. ·  (  *(init: ?\n · ? · ?: · ？ · ?q)*
- `query S`:  soon ·  night ·  street ·  instantly ·  perhaps ·  somehow ·  blood ·  months  *(init:  world ·  understandably ·  somehow ·  disparate ·  recently)*
- `query S_z`:  minute ·  time ·  night ·  blood ·  lightly ·  making ·  made ·  day  *(init:  queer ·  somehow ·  backstory ·  spotlight ·  brainstorm)*
- `query R`:  generation ·  generations · uko · /version · prep · ,long · aire · Visibility  *(init: il ·  (“ ·  “ · ’s ·  soit)*
- `query R_z`:  generation ·  generations · /version ·  Mata ·  performer · -produced · ,long ·  tactile  *(init: il · favicon · IL ·  Meer ·  soit)*

**Top keys:**

-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
-  to talk about some trends we're seeing.⏎⏎On⟪ Risk⟫⏎⏎Last
-  worth?⏎⏎Five things business owners need to know about⟪ valuation⟫⏎⏎Read
-  211 October / November 2009⏎⏎Exp⟪elled⟫ from its
- . He's obnoxious and trying to build a⟪ team⟫ that is
-  take si and what dosage?⏎⏎I have really long⟪ cycles⟫ at the
- ensor & Kenneth J. Peak⏎⏎The Problem of⟪ Crimes⟫ Against Tour
- : Gupta et al. raise important issues regarding molecular⟪ profiling⟫ as an

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to read our full website disclaimer.⏎⏎Calculate⟦ your⟧  →   Nutrients⏎⏎Calculate Your BMI⟪⏎⏎⟫DI  (0.64, h1)
- The people who cry, “Defund⟦ the⟧  →   people who cry, “Def⟪und⟫ the  (0.43, h1)
-  have many reasons for wanting to know what⟦ your⟧  →  19.⏎⏎What’s your business⟪ worth⟫?⏎⏎  (0.38, h1)
-  reposted it below.⏎⏎  • So⟦ya⟧  →  20.⏎⏎Any advice? Would⟪ soy⟫ balance  (0.66, h1)
- ⏎Add New Page Talk0⏎⏎⏎Trans⟦personal⟧  →   New Page Talk0⏎⏎⏎Trans⟪personal⟫ Psychology  (0.99, h1)
-  a mixture of 60 litres, the⟦ ratio⟧  →  Aptitude - All⟪igation⟫ Or  (0.74, h1)

#### L4 kv0 c80 (head h0) — work 0.037, rate 0.385 | cos(k, init)=0.58, cos(q, init)=0.87, cos(k, q)=+0.40

**Lens reads (trained; init in parentheses):**

- `key S`: nThe ·  The · The · \tthe ·  This · >The · This ·  the  *(init: ")} · ")},\n · )'],\n ·  The ·  )),\n)*
- `key S_z`: tbody · }', · ue · text · nThe ·  An · .When · c  *(init:  the ·  The · The · the · tbody)*
- `key R`:  saying ·  said ·  humble ·  he ·  says ·  whole ·  really · usted  *(init: intage · ("__ · ogram · olved · ellt)*
- `key R_z`:  says ·  literally ·  saying ·  where ·  said ·  humble ·  really ·  also  *(init: ("__ · /");\n ·  CMP · intage ·  hey)*
- `query S`:  soon ·  recently ·  helping ·  eager ·  shy ·  pioneer ·  desperately ·  presumably  *(init:  operate ·  crops ·  migrant ·  blob ·  parasite)*
- `query S_z`:  migrant ·  eager ·  helping · ing ·  recently ·  soon ·  guts ·  shy  *(init:  migrant · ing ·  ingress ·  parasite ·  crops)*
- `query R`: \xa0 · -center · ended ·  center ·  $( · , ·  something ·  home  *(init:  $( ·  and · -paying · -edge ·  from)*
- `query R_z`: -center · , ·  $( ·  something ·  essentially ·  center · ended ·  killed  *(init:  $( · -paying · -center ·  ball ·  and)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  we could face if emissions continue to grow unchecked.⏎⏎⟪The⟫ effects of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.71, h0)
-  change in your job, such as your⟦ business⟧  →  ⟪Have⟫ you  (0.53, h0)
-  Brave New World, titled A Brave New⟦ World⟧  →  ⟪Tag⟫ Archives  (0.55, h0)
-  militarization / FRFI 211 Oct⟦ /⟧  →  ⟪Col⟫omb  (0.61, h1)
-  automnnunity Clm Immunol Immun⟦opath⟧  →  ⟪Gain⟫ up  (0.55, h0)
- 19, 2013⏎⏎Filed under⟦:⟧  →  ⟪K⟫ur  (0.53, h1)

#### L4 kv0 c3 (head h1) — work 0.015, rate 0.448 | cos(k, init)=0.60, cos(q, init)=0.65, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`:  Links ·  hiatus ·  btw ·  hereby · .svg ·  blog ·  Researchers ·  Yug  *(init:  Links ·  webpage ·  archives · "/>\n\n ·  posts)*
- `key S_z`:  Links · ---</ · .svg ·  ^^ ·  rss · boxed · _thumb ·  ado  *(init:  Links ·  posts · .svg · blings · .sun)*
- `key R`: asta · eo · :\n\n\n · eldon · que · AST · :\n\n\n\n · ola  *(init: associ · :// · ORG ·  past · :\n\n\n\n)*
- `key R_z`:  Proposition · AST · asta · que · :\n\n\n\n · eldon · ques · trans  *(init: associ · ORG ·  Best · Truth ·  directly)*
- `query S`: [M ·  <! ·  Artikel ·  isl · و · （ · (\r\n · (  *(init:  blog ·  Artikel ·  article ·  URLs ·  artikel)*
- `query S_z`: [M ·  Artikel ·  <! · ( · _Mod ·  isl · [ · (src  *(init:  Artikel ·  blog ·  artikel · -( · -article)*
- `query R`: /template · lando · ees · aq · archy · aser ·  Pending ·  medio  *(init: /article · dad · /template · -comments ·  article)*
- `query R_z`: /template ·  Pending · aq ·  Protect ·  medio ·  affiliate ·  SAFE · -layout  *(init: -comments · /template · /article ·  RSS · .Page)*

**Top keys:**

- ⏎⏎⏎  • Nichole (DirrtyH⟪)⏎⟫    
-  Closed⏎    • Priority: Major⏎    •⟪ Resolution⟫: Fixed
- . Rather than hide it away, I'm including⟪ rebut⟫tals
- ing/⏎⏎Other suggestions?⏎⏎share¦improve this⟪ question⟫⏎Care
- .⏎⏎Thanks in advanced!!⏎⏎share¦improve this⟪ question⟫⏎⏎9
-  without any data loss.⏎⏎share¦improve this⟪ question⟫⏎⏎2
-  deep friendship and mutual respect.⏎⏎⏎  • United States⟪⏎⏎⏎⟫    Eleven
-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you need, at what frequency.⏎⏎share⟦¦⟧  →  ing/⏎⏎Other suggestions?⏎⏎share⟪¦⟫im  (0.50, h1)
-  simply allow RDC connections locally.⏎⏎share⟦¦⟧  →  .⏎⏎Thanks in advanced!!⏎⏎share⟪¦⟫im  (0.39, h1)
- , you'll find more options.⏎⏎share⟦¦⟧  →   without any data loss.⏎⏎share⟪¦⟫im  (0.57, h1)
-  values, deep friendship and mutual respect.⏎⏎⏎⟦ ⟧  →   deep friendship and mutual respect.⏎⏎⏎⟪ ⟫ •  (0.78, h1)
-  • Melissa ♥ Dog Lover ♥ Martin⏎⟦   ⟧  →  !⏎⏎The Fiery Cross Reviews⟪⏎⏎⟫   (0.12, h0)
- .⏎⏎More information can be found at⏎⏎⟦About⟧  →   information can be found at⏎⏎⟪About⟫ Mart  (0.31, h1)

#### L4 kv0 c5 (head h1) — work 0.014, rate 0.497 | cos(k, init)=0.55, cos(q, init)=0.69, cos(k, q)=+0.63

**Lens reads (trained; init in parentheses):**

- `key S`:  empire ·  overthrow ·  Empire ·  Emperor ·  emperor ·  glac ·  Gladiator ·  populist  *(init:  politician ·  QB ·  quarterback ·  elected ·  populist)*
- `key S_z`:  glac ·  impe ·  Trident ·  Gladiator ·  Electoral · ricanes ·  overthrow ·  polít  *(init:  politician ·  elected ·  populist ·  QB ·  overthrow)*
- `key R`: opp · illian · inston · IVEN · -desc ·  BOTH ·  foll · POWER  *(init:  ballots ·  Voters ·  fas ·  voters ·  voter)*
- `key R_z`: illian ·  Governor · (ob · oncé · opp ·  governors · .azure ·  dynasty  *(init:  voters ·  voter ·  Voters ·  fas ·  ballots)*
- `query S`:  supreme ·  triumph ·  overthrow ·  empire ·  president ·  victorious ·  Hitler ·  majestic  *(init: Republican ·  Republicans ·  politician ·  president ·  Republican)*
- `query S_z`:  Trident ·  triumph ·  overthrow ·  supreme ·  victorious ·  elected ·  florida ·  Hitler  *(init:  elected · Republican ·  Republicans · -president · -President)*
- `query R`: gov ·  heir · axis ·  Cabinet ·  axis ·  throne · power ·  rematch  *(init: Vote ·  voter ·  Voting ·  chancellor ·  electoral)*
- `query R_z`:  heir · axis ·  Cabinet ·  emperor · gov ·  axis ·  throne ·  rematch  *(init:  voter ·  electoral ·  swing ·  Ticket ·  Voter)*

**Top keys:**

-  the two countries. Those who backed Trump to be⟪ president⟫, will
- at this rate he's going to become the Peyton⟪ Manning⟫ of the
-  all its predecessors in history. It was the first⟪ dictatorship⟫ in the
-  Black Sea to join in the NATO build-up against⟪ Russia⟫, announced
-  methods to predict(say daily data-whether S⟪&P⟫ is going
- massive black holes exist in the centers of most⟪ galaxies⟫. In
-  existing embargo.⏎⏎    Since the latter part of the⟪ Johnson⟫ administration in
-  only the Astros have a worse record in the National⟪ League⟫. People

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to join in the NATO build-up against⟦ Russia⟧  →   in the NATO build-up against⟪ Russia⟫,  (0.87, h1)
-  countries. Those who backed Trump to be⟦ president⟧  →   Those who backed Trump to be⟪ president⟫,  (0.28, h1)
-  present period of modern technical development, a⟦ dictatorship⟧  →   history. It was the first⟪ dictatorship⟫ in  (0.24, h1)
- ment with Egyptian President Gamal Abdel N⟦asser⟧  →   Egyptian President Gamal Abdel N⟪asser⟫'s  (0.93, h1)
-  starts production of FSH (Fol⟦lic⟧  →   of FSH (Fol⟪lic⟫le  (0.55, h1)
-  has already supported three coups d'⟦etat⟧  →   US has already supported three cou⟪ps⟫ d  (0.73, h1)

### L4 kv1

#### L4 kv1 c85 (head h2) — work 0.058, rate 0.454 | cos(k, init)=0.29, cos(q, init)=0.47, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`:  Characters ·  Objects ·  Character ·  Background ·  File ·  specification ·  Software ·  argues  *(init: }") · }') · ）。 · >). · .workspace)*
- `key S_z`: .tif · ,is · Integer ·  Characters ·  Character · trees · .mysql · ",\n\n  *(init: }') · ）。 · }") ·  {}. · .workspace)*
- `key R`: \xa0 · \ufeff\n\n · \xa0\n ·  also · \xa0\xa0 · -story · ]\n\n · dess  *(init: :\n\n · \ufeff\n\n · atat · ember ·  Eventually)*
- `key R_z`: \ufeff\n\n · ]\n\n ·  also · "])\n\n · -story · \xa0 ·  ell · )))\n\n  *(init: \ufeff\n\n ·  Eventually · "])\n\n · :\n\n · ::\n\n)*
- `query S`:  soon ·  today ·  mankind ·  lust ·  interesting ·  perhaps ·  villain ·  essence  *(init:  today ·  scenario ·  anymore ·  mainly ·  again)*
- `query S_z`:  soon ·  lust ·  villain ·  yes ·  today ·  here ·  neighbor · connecting  *(init: .ReadFile ·  again ·  today · -server · ToEnd)*
- `query R`: , · .\n\n · . · \n\n · :\n\n · ..\n\n · ,\n\n · >\n\n  *(init: .\n\n · . · .\n · :\n\n · .\n\n\n\n)*
- `query R_z`: , · . · .\n\n · ..\n\n · >\n\n · .]\n\n · ,\n\n · \n\n  *(init: . · .\n\n · .\n · .\\ · .\n\n\n\n)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- true to his Jain philosophy of inwardly directed violence⟪).⏎⏎⟫Unfortunately,
-  to dissemination of highly similar but nonidentical clones⟪.⏎⏎⟫Gupt
- ”⏎⏎Excerpted from Nutrition and Mental Illness⟪⏎⏎⟫by the
-  2020,⏎⏎Next Article: Ethics in Communication⟪⏎⏎⟫Back to
-  Volume 1⏎⏎Part-Timing at Evil Organization⟪⏎⟫Author /
-  For LinkedIn's Endorsements⏎⏎David Berkowitz⟪ is⟫ vice president
-  800 plus 600 ‘civilian’ contractors⟪.⟫ The Pal

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , I mean thank you, Indian Idol⟦!⏎⏎⏎⟧  →   mean thank you, Indian Idol⟪!⏎⏎⏎⟫m  (0.58, h2)
-  will lay more eggs in a favorable climate⟦.⏎⏎⏎⟧  →   more eggs in a favorable climate⟪.⏎⏎⏎⟫Each  (0.60, h2)
-  ("concentration") meditation practices.[2⟦]⏎⏎⏎⟧  →  centration") meditation practices.[2⟪]⏎⏎⏎⟫The  (0.55, h2)
-  rational discourse is exploited in modern dictatorships⟦:⏎⏎⏎⟧  →   is exploited in modern dictatorships⟪:⏎⏎⏎⟫And  (0.75, h2)
- , deep friendship and mutual respect.⏎⏎⏎ ⟦ •⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.77, h2)
- , which are easy enough to live with⟦.⏎⏎⏎⟧  →   are easy enough to live with⟪.⏎⏎⏎⟫Much  (0.78, h2)

#### L4 kv1 c25 (head h3) — work 0.058, rate 0.428 | cos(k, init)=0.39, cos(q, init)=0.74, cos(k, q)=-0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  mainly ·  considerably ·  fundamentally · \tthe ·  largely ·  purposely ·  arguably ·  fulfill  *(init:  The · nThe ·  the · The · tbody)*
- `key S_z`:  \u200b\u200b ·  considerably ·  purposely ·  fulfill · Rather ·  sincerely · During · However  *(init:  the ·  The · The · the ·  a)*
- `key R`: gne ·  â · izzare · lijk · alyze · upy ·  так · ANA  *(init: oretical · icia ·  newIndex ·  past ·  what)*
- `key R_z`:  â · gne ·  medium ·  Northwest ·  rearr ·  Cbd · izzare · upy  *(init: oretical ·  newIndex ·  what ·  theoretical · icia)*
- `query S`:  yesterday · .Today · -General ·  human ·  city · \tpart ·  guild ·  major  *(init:  regional ·  small ·  narrow ·  Small ·  SMALL)*
- `query S_z`: .author · -General · \tdev · -user · \tpart · -tool · .Today · :index  *(init:  small ·  span ·  plac ·  panc ·  bon)*
- `query R`:  and · 's · , ·  history ·  to · -sub · \n · life  *(init:  this ·  and ·  either · -sub · -level)*
- `query R_z`:  and ·  to · , · -sub ·  history · 's ·  Ber · -g  *(init:  this ·  and · -sub · /b ·  either)*

**Top keys:**

-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  take to address the problem and to evaluate responses.⟪ The⟫ guide addresses
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  which nothing, not even light, can escape.⟪ The⟫ theory of
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  manufacturing approach could sell similar products at lower prices.⏎⏎⟪In⟫ addition,
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  gland duct with the rest being in the⟦ par⟧  →  ⟪Select⟫ Page  (0.73, h3)
- ographically romanized to shamatha) "⟦cal⟧  →  ⟪Psych⟫ology  (0.65, h3)
- , I will recommend using PEAR's⟦ Net⟧  →  ⟪Take⟫ the  (0.78, h3)
-  by a lack of Vitamin B3 (⟦ni⟧  →  ⟪Thursday⟫,  (0.52, h3)
- ⏎⏎Powerd by University at Albany,⟦ SUN⟧  →  ⟪201⟫5  (0.80, h3)
- ?⏎⏎⏎Angel Abcede, Senior Editor/T⟦ob⟧  →  ⟪What⟫ Are  (0.80, h3)

#### L4 kv1 c76 (head h3) — work 0.013, rate 0.477 | cos(k, init)=0.47, cos(q, init)=0.69, cos(k, q)=+0.45

**Lens reads (trained; init in parentheses):**

- `key S`:  Systems ·  Laboratories · alian · ifornia ·  Websites ·  Cities ·  california · Texas  *(init: organizations ·  Activities · etwork ·  Investigation ·  Language)*
- `key S_z`: ifornia · alian ·  Laboratories ·  ア · stial ·  california · /@ · .cam  *(init: etwork · organizations · 系统 ·  Language ·  florida)*
- `key R`:  decision ·  Its · Its ·  Decision · decision · brero · {}. · lez  *(init:  Arts · TON · LAND ·  advancement · usa)*
- `key R_z`:  decision ·  decisions ·  Decision · decision · cly ·  Its ·  blind · ánd  *(init:  Arts ·  advancement ·  escape · LAND · TON)*
- `query S`:  Systems · Texas ·  Texas ·  MS ·  Industrial ·  US · [System ·  Classical  *(init:  urban ·  agricultural ·  Dynamics ·  Industrial · Univers)*
- `query S_z`: ifornia ·  MS ·  States · Texas · [System ·  Systems ·  Texas · CMS  *(init: Univers ·  Domestic ·  NORMAL ·  UNIVERS · Languages)*
- `query R`: ând · uyo · lob ·  represented · enburg ·  Hemisphere · wide · icas  *(init: ian ·  \u200b\u200b · ians · ization · istar)*
- `query R_z`:  represented ·  Hemisphere · ând · uyo · ánchez ·  д ·  ERP ·  capable  *(init: ian · ians · isation · Latin · ics)*

**Top keys:**

- was that, because regular homes (in the USA⟪ at⟫ least)
- New Horizons’ arrived in Peru, the US⟪’s⟫ only other
-  governments and communities.1 It is the United States⟪’⟫ second largest
-  out of low-paying part-time jobs. While Saskatchewan⟪’s⟫ right-wing
-  eleven weeks later. In the southern United States,⟪ there⟫ can be
-  secure, or establish a VPN tunnel into the USA⟪ location⟫'s subnet
-  major trade partner to both the U. S.⟪ and⟫ to China
-  IKEA TV console hack⏎⏎⏎⏎  • IKEA⟪ L⟫ACK TV

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the end of the last century, Canada⟦,⟧  →   Now Prime Minister Harper describes Canada⟪ as⟫ a  (0.26, h3)
-  Year Anniversary release as one of Dallas⟦'⟧  →   release as one of Dallas⟪'⟫ Successful  (0.31, h3)
-  communities.1 It is the United States⟦’⟧  →  1 It is the United States⟪’⟫ second  (0.35, h3)
-  homes (in the USA at least)⟦ are⟧  →  was that, because regular homes⟪ (⟫in  (0.20, h3)
-  China, mainly because the U. S⟦.⟧  →  . The U. S.⟪ delegation⟫ to  (0.21, h3)
- izons’ arrived in Peru, the US⟦’s⟧  →  ,500 soldiers. The US⟪ Fourth⟫ Naval  (0.18, h3)

#### L4 kv1 c124 (head h3) — work 0.012, rate 0.559 | cos(k, init)=0.01, cos(q, init)=0.14, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`: اف · ست · دي · ير ·  naz · _(' · __(" · ('/:  *(init: usc · .present · :@" · dana · .bad)*
- `key S_z`: اف · ست · ENSIONS · ير · },{" · avis ·  writeTo · $headers  *(init:  las · 市 ·  meget · usc ·  delt)*
- `key R`: anno · annis · anness · rong ·  foll · endas · NDAR ·  WHATSOEVER  *(init: odb · ic · ab · om ·  rend)*
- `key R_z`: _funcs · rong · (if · anness · ),' · .EMAIL · annis ·  clearance  *(init:  Ab ·  theoret · om ·  planes · odb)*
- `query S`:  -*-\n · """\r\n\r\n ·  :\r\n · """\r\n · """\n · "\r\n\r\n\r\n · '''\r\n · """\n\n  *(init:  Fah · _fe · ])** ·  Seah · 795)*
- `query S_z`:  -*-\n · Importer ·  utf ·  :\r\n · ':\r\n · """\n · ):\r\n · :\r\n  *(init:  Seah ·  Fah · .fast · 795 · Sweet)*
- `query R`:  />' ·   \n\n\n · '</ · AYOUT ·  '] · *: · ざ · anh  *(init: FUL · gerald · ILD · ält · IELD)*
- `query R_z`:  />' · >* ·                                                                  · AYOUT ·  Kö ·   \n\n\n ·                                                                       ·  ']  *(init: FUL · gerald · IGNED · OLVE · ält)*

**Top keys:**

-  in terror at the house next door. You call⟪ the⟫ police.⏎⏎
- 1⏎Format Type : Mass Market Paperback⏎Number⟪ of⟫ Pages :
- orl of three sepals and a whor⟪l⟫ of three
- Buddhism and psychoanalysis⏎Budd⟪h⟫ism and
- . If the ratio is to be 1 :⟪ ⟫2,
- .⏎⏎After centereing the frame, I marked⟪ the⟫ holes with
-  was warm, but not hot, so she opened⟪ the⟫ door and
-  3. Once synch is complete, create⟪ a⟫ new account

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  safety and justice. This is what the⟦ police⟧  →   police.⏎⏎We turn to police⟪ because⟫ we  (0.32, h3)
-  2. Being broke is no joke⟦ haha⟧  →   how I did that. haha⟪ So⟫ I  (0.98, h3)
-  disappointing.⏎⏎  • Melissa ♥ Dog Lover⟦ ♥⟧  →   disappointing.⏎⏎  • Melissa ♥⟪ Dog⟫ Lover  (0.70, h3)
-  so mature where as later would be more⟦ mature⟧  →   they won't be so mature⟪ where⟫ as  (0.94, h3)
- , or from slender roots that sprout⟦ leaves⟧  →   false bulbs that grow leaves,⟪ or⟫ from  (0.62, h3)
-  it can be thrust into these bony⟦ structures⟧  →   ribbing and bony structures⟪.⟫ If  (0.77, h3)

### L4 kv2

#### L4 kv2 c114 (head h4) — work 0.062, rate 0.687 | cos(k, init)=0.26, cos(q, init)=0.48, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  inventions · -person ·  BIG · .Results ·  pots ·  engineer ·  weil ·  villages  *(init: /[ ·  Balt ·  uint ·  Sem · occup)*
- `key S_z`: babel ·  sociales · .Results ·  Yug · Ing · gren ·  multic ·  utilis  *(init: /[ · pleted · theses · --[ · \text)*
- `key R`:  the ·  this · anker · amon ·  on · ard · , · -on  *(init: ITER · iter ·  eta · Alchemy · ức)*
- `key R_z`:  the ·  this ·  on · , · ard · amon ·  these ·  in  *(init: ITER · ]\r\n · Gem ·  vestib · mu)*
- `query S`:  suddenly ·  strangely ·  scared ·  temporarily ·  oddly ·  anymore ·  freaking ·  sorrow  *(init:  injustice ·  Soon · Soon ·  soon ·  precious)*
- `query S_z`:  suddenly ·  temporarily ·  strangely ·  lust ·  anymore ·  thing ·  lingering ·  diary  *(init: \xading · uably ·  viele · session ·  glance)*
- `query R`:  photo ·  person ·  labor · bon · :// · ifying · :/// · anth  *(init:  colour · \n ·  mould · archive · äll)*
- `query R_z`:  photo ·  person · -p ·  Basically · -com ·  making · _photo · (components  *(init: paring ·  mould · _norm · äll ·  și)*

**Top keys:**

-  include⏎⏎Factors Contributing to Crimes Against Tourists⟪⏎⏎⏎⟫Tourism
-  eyes, but what comes into my view is a⟪ woman⟫ crying tears
- 2009⏎⏎Expelled from its Manta military⟪ base⟫ in Ecuador
-  of “Schizophrenia”⏎⏎Excerpted from⟪ Nutrition⟫ and Mental
- loog on the social behavior of squirrel monkeys with⟪ frontal⟫ lesions is
- ’s Public and Catholic school boards to provide basic military⟪ training⟫ to high
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
- ogo project for "Martell TV", a free⟪ mobile⟫ application to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- The people who cry, “Defund⟦ the⟧  →  Why “Defund the Police⟪”⟫ is  (0.30, h4)
-  al and social consequences. CHAPTER 20⟦ EM⟧  →   options brokers make money⏎⏎Instant⟪ payments⟫⏎⏎  (0.80, h4)
- , onions and the true lilies.⏎⏎⏎⟦   ⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.81, h4)
- 21 Minutes ago!⏎⏎The Fiery Cross⟦ Reviews⟧  →   Cross by Diana Gabaldon⟪ Online⟫⏎⏎⏎⏎  (0.50, h4)
- . of rice is Rs. 572⟦.⟧  →  Aptitude - All⟪igation⟫ Or  (0.89, h4)
-  really is necessary to understand what else is⟦ happening⟧  →   the influence of a Uranus⟪ transit⟫.  (0.14, h4)

#### L4 kv2 c40 (head h5) — work 0.028, rate 0.370 | cos(k, init)=0.33, cos(q, init)=0.70, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · The ·  The ·  This · >The · This · nThe · \tThe  *(init: ")} · )'],\n · tbody · ！」 · ")},\n)*
- `key S_z`:  This · This ·  a · It ·  A ·  It ·  this ·  an  *(init: tbody ·  the · The ·  The · ']],)*
- `key R`: oretical ·  whole ·  slightest · ’re ·  same ·  latest ·  general ·  […]\n\n  *(init: _REAL · OID · urret · [:] · _truth)*
- `key R_z`:  whole · verted ·  seemingly ·  pretty ·  program ·  Bunny ·  medically · setEnabled  *(init: _REAL ·  Crystal · _truth ·  Far · [:])*
- `query S`:  cleanly ·  eager ·  upfront ·  today ·  pioneer ·  openly ·  blunt ·  temporarily  *(init:  spacious ·  mature ·  moist ·  majestic ·  Europe)*
- `query S_z`:  cleanly ·  eager ·  neatly ·  patiently ·  upfront ·  temporarily ·  blunt ·  outright  *(init:  moist ·  spacious ·  butto ·  larg ·  stout)*
- `query R`: ely · -colored ·  terms ·  school ·  term ·  survival · Gal · -based  *(init: -based ·  and · -rich · ely · -edge)*
- `query R_z`: ely · -colored ·  terms · -rich · Gal · -term ·  survival · -based  *(init: -based · -rich · -only ·  and · ely)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ians can solve their problems, and the⟦ people⟧  →  ⟪Ay⟫iti  (0.62, h5)
- IRE) -- 12/26/⟦201⟧  →   -- 12/26/⟪201⟫2  (0.41, h5)
-  Most stones (75%) are found in⟦ the⟧  →   (75%) are found in⟪ the⟫ sub  (0.34, h5)
-  go for information on sustainable seafood in the⟦ US⟧  →  ⟪Tag⟫ Archives  (0.20, h5)
-  moths will lay more eggs in a⟦ favorable⟧  →  ⟪Act⟫ias  (0.07, h5)
-  features a schedule and score board that showcase⟦ local⟧  →  ⟪Restaurant⟫ Development  (0.51, h5)

#### L4 kv2 c88 (head h4) — work 0.024, rate 0.446 | cos(k, init)=0.83, cos(q, init)=0.89, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`: `;\n · `;\n\n · \n  \n ·  ();\n · .`);\n · }`;\n ·  '';\n\n ·  "";\n\n  *(init: )\n\n\n\n · "};\n\n · .\n\n\n\n · \n\n\n\n · };\n\n)*
- `key S_z`: `;\n · `;\n\n · }`;\n · .`);\n · \n  \n ·  ();\n · ，\n ·     \n  *(init: \n  \n · `\r\n · .`);\n · }`;\n · >;\n)*
- `key R`: nas · \u200b\n\n ·  Screw · \xa0 · *\n\n · aren · kar · tee  *(init:  Sofa ·  Thumbnails · ruz · Remark ·  \xa0 \xa0)*
- `key R_z`: .*\n\n · *\n\n · -bin · !\n\n · .art · ].\n\n ·  Screw · .\n\n  *(init: Remark ·  Naturally · ]\n\n ·  yok ·  Remark)*
- `query S`: \t   \n · __))\n ·           \r\n · (\r\n · ++){\n · \n                \n · \t\t\t\n · ():\r\n  *(init: \t   \n · \n                \n ·           \r\n · \t\t\n\t\t\n · \t\t\t\n)*
- `query S_z`: (),\r\n · ++){\n · __))\n · \t   \n ·           \r\n · ():\r\n · (\r\n · \n                \n  *(init:                 \r\n · \t\t\t\t\r\n ·           \r\n · \t\t\t\t\t\t\t\n · \n                \n)*
- `query R`:  yourselves ·  Your · Your · .ud · >Your ·  YOUR · alle ·  Outputs  *(init: alle ·  Your ·  yourselves · LEAN ·  Outputs)*
- `query R_z`:  Your · .ud · Your ·  YOUR · 91 · alle · /example ·  Outputs  *(init: 91 · alle ·  nickel · LEAN · .pan)*

**Top keys:**

-  health, however, can cause serious complexes in males⟪.⏎⏎⟫deca
-  facts about sustainable fisheries and farmed seafood, etc⟪.⏎⏎⟫haag
-  to disagree,' settling their differences as friends and allies⟪.⏎⏎⟫    At
- ceptions that cause schizophrenia is shown in the table below⟪.⏎⏎⟫Causes
-  to talk about how to earn cryptocurrencies, firewood⟪.⏎⏎⏎⟫2.
-  to be that person they look up to". ⟪⏎⏎⟫Tru
-  of tea and 27 kgs. Of rice⟪?⏎⏎⏎⏎⟫⏎⏎⏎548
-  They have been dubbed “the natural Clomid,”⟪⏎⟫    As

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ips, onions and the true lilies⟦.⏎⏎⏎⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.80, h4)
-  been dubbed “the natural Clomid,”⟦⏎⟧  →   “the natural Clomid,”⟪⏎⟫     (0.94, h5)
-  S. needs China more than vice versa⟦.⏎⏎⟧  →   needs China more than vice versa⟪.⏎⏎⟫Timeline  (0.77, h5)
-  and the companies direct costs would decrease significantly⟦.⏎⏎⟧  →   companies direct costs would decrease significantly⟪.⏎⏎⟫Overall  (0.34, h5)
-  27 kgs. Of rice?⏎⏎⏎⏎⟦⏎⏎⏎⟧  →   kgs. Of rice?⏎⏎⏎⏎⟪⏎⏎⏎⟫548  (0.58, h5)
- , which are easy enough to live with⟦.⏎⏎⏎⟧  →   are easy enough to live with⟪.⏎⏎⏎⟫Much  (0.86, h4)

#### L4 kv2 c89 (head h4) — work 0.017, rate 0.455 | cos(k, init)=0.53, cos(q, init)=0.79, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`:  comment ·  Kindle ·  Links ·  blog · _INLINE · _COLOR · \tname · 278  *(init:  comment ·  Kindle · .type ·  iteration · -centric)*
- `key S_z`: _INLINE · typedef · =email · .border · Toggle ·  typedef ·  commentaire ·  Comments  *(init: .type ·  comment · .nlm ·  Comments ·  Kindle)*
- `key R`: UGE ·  Comment · атель ·  FORCE · zte ·  FORM · uated · lio  *(init: fully · \n ·  " ·  "@ · activ)*
- `key R_z`: атель ·  Fellow ·  Comment ·  citations · atures ·  * · fluid · .Direction  *(init:  *\n · activated ·  " · *\n ·  *\n\n)*
- `query S`: .''\n\n ·  présent · _forum · о ·        \n ·  afs · /fwlink ·  Sand  *(init:  🙂\n\n · .''\n\n ·  !\n\n · ongs ·  😉\n\n)*
- `query S_z`:  présent · _forum · о ·  afs · .bn · ---</ · /fwlink · :*  *(init: ongs · ---</ ·  🙂\n\n · *</ · ideos)*
- `query R`: redd ·  ?\n · ?\n · ?\n\n\n\n ·  ?\n\n · ?: · ?\n\n · ???\n\n  *(init: asan · ads · upp · jas · @\n\n)*
- `query R_z`:  ?\n · ?\n · redd ·  ?\n\n · ?\n\n\n\n ·  Spray · станов ·  Under  *(init:  patio ·  dryer · ads ·  FAQ · @\n\n)*

**Top keys:**

-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
-  13(3), 520.⏎⏎To the⟪ Editor⟫: Gupta
-  FSNamesystem lock⏎⏎⏎⏎    • Type: Bug⟪⏎⟫    •
-  of November 1st 2015.⏎⏎All⟪ posts⟫ will be
-  Fiery Cross Reviews⏎⏎  • Tatiana⏎⟪   ⟫ 201
-  Shiritsu Ebisu Chuugaku — solarblade⟪ @⟫ 6
- geny.onishchenko@uib.no⏎⟪ ⟫ • Phone
- 1⏎⏎Part-Timing at Evil Organization⏎Author⟪ /⟫ Cherub

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  15 '13 at 12:⟦42⟧  →   '13 at 12:⟪42⟫⏎  (0.50, h5)
-  4 '09 at 19:⟦10⟧  →   in advanced!!⏎⏎share¦im⟪prove⟫ this  (0.15, h4)
-  balance me out?⏎no reactions⏎⏎comments⟦ (⟧  →   out?⏎no reactions⏎⏎comments⟪ (⟫7  (0.60, h4)
-  to know about valuation⏎⏎Read time:⟦ ⟧  →   to know about valuation⏎⏎Read⟪ time⟫:  (0.43, h4)
- isu Chuugaku — solarblade @⟦ ⟧  →  ugaku — solarblade @⟪ ⟫6  (0.54, h4)
-  you, Indian Idol!⏎⏎⏎megan said⟦...⏎⏎⟧  →   Indian Idol!⏎⏎⏎megan said⟪...⏎⏎⟫i  (0.37, h5)

### L4 kv3

#### L4 kv3 c69 (head h6) — work 0.048, rate 0.660 | cos(k, init)=0.31, cos(q, init)=0.29, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  inventions ·  BIG ·  obsession ·  seminar · 008 ·  newbie ·  weil ·  argues  *(init: >\n\n\n\n ·  json · Json ·  Given ·  Objects)*
- `key S_z`: 008 · Encrypt ·  inventions ·  Essays · Elect · predictions ·  weil ·  文  *(init:  Given · Json · rong · Given ·  Chang)*
- `key R`:  each ·  the · , · :\n · :\n\n · : ·  from · anker  *(init: -hole ·  memory · -store · , ·  Yelp)*
- `key R_z`: , ·  the ·  each ·  from ·  on ·  this ·  by · :  *(init:  restaurants ·  Yelp · -store ·  undercover · -hole)*
- `query S`:  kinda ·  freaking ·  almost ·  globe ·  downtown ·  SMALL ·  HAND · <br  *(init:  plausible ·  desperate ·  instinct ·  street ·  shit)*
- `query S_z`: <br ·  wich ·  kinda ·  HAND · &# ·  consulta ·  Calif ·  alors  *(init: Getting ·  plausible ·  estar ·  alley ·  ___)*
- `query R`: opic ·  sponsored ·  Afterwards · arten · news · irie · ende ·  News  *(init: .\n · \\\n · ynet ·  Lear ·  colored)*
- `query R_z`:  sponsored ·  Accom ·  accomplish ·  ")\n\n ·  News · opic ·  But ·  accompl  *(init: .\n ·  Ion · .*;\n · \\\n ·  Lear)*

**Top keys:**

-  include⏎⏎Factors Contributing to Crimes Against Tourists⟪⏎⏎⏎⟫Tourism
-  take si and what dosage?⏎⏎I have really long⟪ cycles⟫ at the
- , so evil, ⏎      that if the new⟪bies⟫ were to
- . The house was on fire!⏎Recalling her⟪ training⟫ from school
-  211 October / November 2009⏎⏎Exp⟪elled⟫ from its
-  – Go! Go! Here We Go! Rock⟪ Lee⟫/Oton
-  firmly believe that “Ayiti kapab”, Hait⟪ians⟫ can solve
-  impact they have on the environment.⏎⏎Before I started⟪ building⟫, I

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  I know. Everyone is living together at⟦ Fraser⟧  →   like one big, ongoing Out⟪lander⟫ movie  (0.85, h7)
-  tied to the series and is about Rock⟦ Lee⟧  →   song that IS tied to the⟪ series⟫ and  (0.24, h7)
-  Groovies⏎⏎⏎⏎In my last blog post⟦ I⟧  →   Groovies⏎⏎⏎⏎In my last⟪ blog⟫ post  (0.56, h7)
-  and 27 kgs. Of rice⟦?⏎⏎⏎⏎⟧  →  27 kgs. Of rice⟪?⏎⏎⏎⏎⟫⏎⏎⏎  (0.52, h6)
-  OMG WTF WAS UP WITH ALL THE CON⟦TEST⟧  →   2008⏎⏎Why Indian⟪ Idol⟫   (0.29, h6)
-  ("concentration") meditation practices.[2⟦]⏎⏎⏎⟧  →  centration") meditation practices.[2⟪]⏎⏎⏎⟫The  (0.30, h6)

#### L4 kv3 c61 (head h7) — work 0.033, rate 0.434 | cos(k, init)=0.59, cos(q, init)=0.82, cos(k, q)=+0.40

**Lens reads (trained; init in parentheses):**

- `key S`: nThe ·  This · This · >The · \tthe · :The ·  The · The  *(init: )'],\n ·  )),\n · ")} · tbody · "}),\n)*
- `key S_z`: tbody · }', · NEWS · "]}\n · 」\n\n · This ·  -->\n · ===========\n  *(init:  the · tbody ·  The · The · .EXIT)*
- `key R`: lessly ·  really ·  he ·  saying ·  truly ·  humble ·  FULL ·  said  *(init: ogram ·  herself · \ufeff\n ·  explorer ·  simplest)*
- `key R_z`:  truly · :\\ ·  really ·  where · :")\n · lessly ·  FULL ·  full  *(init: ogram ·  explorer · \ufeff\n ·  simplest ·  most)*
- `query S`:  soon ·  helping ·  greatly ·  mysterious ·  recently ·  spacious ·  cozy ·  Soon  *(init:  growing ·  sprawling ·  bloody ·  towering ·  rugged)*
- `query S_z`:  soon ·  greatly ·  yourself ·  helping ·  you ·  cozy ·  are ·  secluded  *(init:  sprawling ·  bloody ·  shed ·  shedding ·  growing)*
- `query R`:  someone · made ·  made ·  when ·  something ·  truly · -based ·  somewhere  *(init: -based ·  effectively · aba ·  truly ·  something)*
- `query R_z`: made ·  made ·  someone ·  garden ·  when · -t ·  truly ·  something  *(init: -based ·  truly ·  effectively ·  understandably ·  something)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  behind a smokestack in Kansas City.⏎⟦Photo⟧  →  ⟪New⟫ Research  (0.56, h7)
- 4 is such a compelling show⏎⏎Let⟦ me⟧  →  ⟪Sunday⟫,  (0.58, h7)
-  billion worth of US goods, including.⟦ Forex⟧  →  ⟪﻿⟫Us  (0.63, h7)
-  unpredictability; so, just how can⟦ we⟧  →  ⟪Have⟫ you  (0.58, h7)
-  does binary options brokers make money⏎⏎Instant⟦ payments⟧  →  ⟪Gain⟫ up  (0.62, h6)
- Powerd by University at Albany, SUN⟦Y⟧  →  ⟪201⟫5  (0.58, h6)

#### L4 kv3 c81 (head h7) — work 0.022, rate 0.405 | cos(k, init)=0.69, cos(q, init)=0.77, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`: \n\n\n\n\n\n\n\n\n · /tags · :\n\n\n ·  publication · """\r\n · NOT · Search ·  🙂\n\n  *(init: """\r\n\r\n · ":{\n · '''\r\n · )\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n\n)*
- `key S_z`: /tags · UBLISH · {% · !</ · :\n\n\n · \n\n\n\n\n\n\n\n\n · _fmt ·  DOI  *(init: ={ · ={{ · {% · -archive · /tags)*
- `key R`:  Disqus · oru · *: · sla ·  ↓ · :N ·  Proposed ·  Contributor  *(init:  Disqus ·  Editorial · amble ·  ↑ ·  ↓)*
- `key R_z`: :N · *math ·  propagate ·  Disqus ·  LIST ·  promote ·  Article ·  Publication  *(init:  Editorial ·  URLs · Prop · ]\n\n ·  Disqus)*
- `query S`: ,\\\n · \\s ·  HERE · ematics · ,...\n\n · Vous · _circle · )(\n  *(init:  🙂\n\n ·  HERE ·  Therefore ·  repost ·  Artikel)*
- `query S_z`: _circle · \\s · ,\\\n · keletal · )(\n · raise · *\\ · Showing  *(init:  HERE ·  Artikel · MainThread · _^ ·  naar)*
- `query R`: \xa0 · Discussion ·  Discussion · \xa0\n ·  -->\n\n · \xa0\xa0 · ]** ·  \xa0 \xa0  *(init:  futuro ·  synopsis · -summary ·  myself · @)*
- `query R_z`: Discussion ·  -->\n\n ·  Discussion · Click · ]\n\n ·  ► · Further · ...]\n\n  *(init:  futuro ·  Discuss · Discussion ·  discusses · @)*

**Top keys:**

-  at Albany, SUNY⏎Site Menu ▼⟪⏎⏎⟫Crimes
-  Integral · Esoteric · Meditation⏎⏎Part of a⟪ series⟫ on⏎⏎⏎
-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
-  Abcede, Senior Editor/Tobacco, CSP⟪⏎⏎⟫Jim Fisher
-  13(3), 520.⏎⏎To the⟪ Editor⟫: Gupta
- ⏎⏎By Peter J. Wampler, PhD⟪⏎⟫In Cre
- geny.onishchenko@uib.no⏎⟪ ⟫ • Phone
-  Youtube Layout⏎⏎⏎Austin, TX -- (SBW⟪IRE⟫) --

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  if it was a production server.)⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.58, h7)
- -forecasting/⏎⏎Other suggestions?⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.77, h7)
-  of Topics⏎⏎Dharma wheel 1⟦⏎⏎⟧  →  ,201pages on⏎this⟪ wiki⟫⏎  (0.21, h7)
- , you'll find more options.⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.66, h7)
- Austin, TX -- (SBWIRE⟦)⟧  →  , TX -- (SBW⟪IRE⟫)  (0.83, h7)
- , such as calling foreign. will be⟦ updated⟧  →   as calling foreign. will be⟪ updated⟫ as  (0.50, h7)

#### L4 kv3 c12 (head h7) — work 0.018, rate 0.481 | cos(k, init)=0.39, cos(q, init)=0.63, cos(k, q)=+0.54

**Lens reads (trained; init in parentheses):**

- `key S`: .]\n\n ·  unavoid · 리 · _BO · _/ · rtype · ?). · 态  *(init: status · TZ · _formats · -style · ,L)*
- `key S_z`: gtest · ้อ · rtype · opleft · 态 · _BO · erator · 리  *(init: status · _formats · Nota · cases · _REMOVE)*
- `key R`:  —\n\n ·  reflections · lew · mine · ?\n\n\n\n · nia · LEASE · cea  *(init: ☆ · unge · ilan · vale ·  format)*
- `key R_z`:  reflections · --------------------------------------------------------------------------\n · nit · herence · LEASE · rq · _bs · lew  *(init: aternion · _ssl · algo ·  {_ · .Err)*
- `query S`: .”\n\n\n\n · ?\n\n\n ·  ])\n\n · .]\n\n · .''\n\n · ...]\n\n · ….\n\n · !).\n\n  *(init: \u200b\n\n · “\n\n · .''\n\n ·  assertions · ###)*
- `query S_z`: .”\n\n\n\n · ...]\n\n ·  -------------------------------------------------------------------------\n · ….\n\n · .\n\n\n\n · ?\n\n\n · ....\n\n · !).\n\n  *(init:  ######## · ### · “\n\n · \u200b\n\n ·  _\n\n)*
- `query R`: APS · ritte · zie · aps ·  ourselves · arb · vig · orget  *(init: neh · -summary · RSS · APS · rio)*
- `query R_z`: .paginator · APS · ritte · aps ·  dissip ·  Fang · _trip ·  librarian  *(init:  Emer ·  Chair ·  Minimal · neh · RSS)*

**Top keys:**

-  you why Indian Idol is becoming such a compelling show⟪.⟫ Yes,
-  this is a mistake.⏎My prescription for helping Haiti⟪ is⟫ to help
-  everyone, I will have two blog posts this week⟪!⟫ Because I
- The Biggest Stories Of The Week (August 3⟪,⟫ 201
- 8⏎⏎As 2018 draws to a close⟪,⟫ cybersecurity breaches
-  on my network. But what i would like to⟪ know⟫ is........
-  address the problem and to evaluate responses. The guide⟪ addresses⟫ tourist crimes
-  business worth?⏎⏎Five things business owners need to know⟪ about⟫ valuation⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  would continue to prioritize cybersecurity and data privacy⟦.⏎⏎⟧  →  rief of Year 2018⟪⏎⏎⟫As  (0.28, h7)
-  profitability, future outlook and asset mix.⏎⏎⟦3⟧  →   owners need to know about valuation⟪⏎⏎⟫Read  (0.22, h7)
- ationally at all. It is truly the⟦ most⟧  →   all. It is truly the⟪ most⟫ ridiculous  (0.12, h7)
-  experience tells me that this is a mistake⟦.⏎⟧  →  ab⏎⏎My Prescription for Haiti⟪⏎⏎⟫By  (0.28, h7)
-  be very silly. However, in order⟦ to⟧  →   short (ish) blog post⟪.⟫ Also  (0.12, h7)
-  of the mess were in, and yet⟦ another⟧  →   mess were in, and yet⟪ another⟫ wake  (0.35, h7)

### L4 kv4

#### L4 kv4 c51 (head h8) — work 0.043, rate 0.511 | cos(k, init)=-0.00, cos(q, init)=0.51, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  onstage ·  looming ·  ironically ·  understandably ·  astounding ·  shitty ·  arguably ·  overarching  *(init:  myriad ·  Yep ·  yielded ·  yacht ·  yields)*
- `key S_z`:  onstage ·  whopping ·  looming ·  astounding ·  lofty ·  ironically ·  nackt ·  notwithstanding  *(init:  Yep ·  myriad ·  yp ·  yielded · Yep)*
- `key R`: inki · \xa0\n ·  \xa0 · gether · \u200b · kok · \xa0 · :L  *(init: gest · awei ·  fest · \xa0 ·  still)*
- `key R_z`: inki · 任 · \u200b ·  \xa0 · kok ·  Gus · :L ·  xo  *(init: awei ·  fest ·  West · gest · redict)*
- `query S`:  supposedly ·  weird ·  hopefully ·  astonishing ·  intention ·  arguably ·  solely ·  basically  *(init:  kinds ·  arguably ·  largely ·  shy ·  yarn)*
- `query S_z`:  supposedly ·  solely ·  astonishing ·  itself ·  continual ·  intention ·  basically ·  kinda  *(init:  wary ·  yarn ·  typ ·  shy ·  kinds)*
- `query R`:  mort ·  af ·  which ·  when ·  and ·  on · ously ·  literally  *(init:  \u200b\u200b · \xa0 · lock · -long · ères)*
- `query R_z`:  af ·  mort ·  a ·  when ·  on ·  literally ·  as ·  which  *(init: -long · lock · lab · ères ·  long)*

**Top keys:**

-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
- ain and Chang kick-started the show with h⟪azaar⟫ enthu
-  heights beyond imagination. Tru Def and Trevoy⟪ Pointer⟫ have put
- 1269⏎⏎DFS Scalability: namenode⟪ throughput⟫ impacted be
-  • Drill⏎⏎Total Cost: $140⏎⏎C⟪ubby⟫ inspiration⏎⏎
-  governments, is in the midst of a data re⟪naissance⟫. For
- ⏎Noble Eightfold Path⏎The Five Pre⟪cepts⟫⏎N
-  once more. Rooftops are extravagant to sup⟪plant⟫. Roof

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  S. needs China more than vice versa⟦.⏎⏎⟧  →   needs China more than vice versa⟪.⏎⏎⟫Timeline  (1.00, h8)
-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.89, h9)
-  reading program and a Meathead of the⟦ Game⟧  →  ⟪Restaurant⟫ Development  (0.64, h9)
-  FSH (Follicle-st⟦im⟧  →  ⟪S⟫oya  (0.60, h9)
-  it's like one big, ongoing Out⟦lander⟧  →   like one big, ongoing Out⟪lander⟫ movie  (1.00, h8)
- 530 PART IV HIGHER FUNCTIONS A⟦ study⟧  →  ⟪Gain⟫ up  (0.74, h9)

#### L4 kv4 c46 (head h9) — work 0.023, rate 0.446 | cos(k, init)=0.32, cos(q, init)=0.50, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`: .But · But · .So ·  TW · So ·  sm · .W ·  Sur  *(init: .There · Int · .Here · .As · In)*
- `key S_z`:  Let ·  Nor · \tst · But ·  TW · .With · Sur · .But  *(init: In · .There · As · .Inter · .As)*
- `key R`: fish · bur · est · iter · isty · urt · acks · emarks  *(init: IOS · -Ch ·  downside · -L · ver)*
- `key R_z`: bur · fish · -R · est · acks ·  ump · erged · tr  *(init: -Ch · -L · -H ·  downside · -C)*
- `query S`:  understandably ·  folks ·  aspects ·  basically ·  sheer ·  overarching ·  largely ·  aspect  *(init:  However · !). ·  folks ·  :) ·  noting)*
- `query S_z`:  folks ·  sheer ·  aspects ·  aspect ·  basically ·  somewhat ·  understandably ·  seeming  *(init:  However · !? · ís ·  eBook · ）。)*
- `query R`:  we ·  here ·  also · …\n\n ·  isn ·  there ·  specifically ·  certainly  *(init:  —\n\n · \xa0\xa0\xa0 ·  Research ·  isn ·  Scientific)*
- `query R_z`:  we ·  isn ·  it ·  there ·  also ·  here ·  literally ·  what  *(init:  isn · _NOTE ·  doesn ·  —\n\n ·  Consider)*

**Top keys:**

- , stempniak and van ryn.⟪ Th⟫ats 
-  dissemination of highly similar but nonidentical clones.⏎⏎⟪G⟫upta
-  him from the barbaric deviation of his philosophy.⏎⏎⏎⟪an⟫ilkur
-  no one can change unless specific conditions are met.⏎⏎⟪Bl⟫ah,
-  of clean air. The house was on fire!⏎⟪Rec⟫alling her
-  phantasm; it is the worst.⏎⏎「⟪ W⟫-what
- -Nine Medical Causes of “Schizophrenia”⏎⏎⟪Ex⟫cerpted
-  so that I could keep the desktop clear. The⟪ IN⟫SEKT

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎by Renee Miller Google⏎   ⟦ Look⟧  →  ⟪The⟫ Difference  (0.72, h9)
- us is the planet of unpredictability;⟦ so⟧  →  ⟪Have⟫ you  (0.56, h9)
-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.89, h9)
-  or seems to come from your neck.⟦ So⟧  →  ⟪This⟫   (0.44, h9)
- ths will lay more eggs in a favorable⟦ climate⟧  →  ⟪Act⟫ias  (0.55, h9)
-  money⏎⏎Instant payments⏎⏎High density environments⟦ Their⟧  →  Instant payments⏎⏎High density environments⟪ Their⟫ person  (0.39, h9)

#### L4 kv4 c90 (head h8) — work 0.014, rate 0.563 | cos(k, init)=0.17, cos(q, init)=0.42, cos(k, q)=+0.40

**Lens reads (trained; init in parentheses):**

- `key S`: uxe · romatic · authorization · ificación · ий ·  iç · phanumeric · pository  *(init: ivent · ри · izar · yers · yl)*
- `key S_z`: uxe · phanumeric · romatic · ificación · ий · pository · razier ·  palabras  *(init: yl · ly · ivent · ibri · orca)*
- `key R`: antium · \u200e ·  Laden · xcb · ología · serrat ·  Hä · /common  *(init: xic · akis · ogl · otto · oth)*
- `key R_z`: (Dialog · ının · xcb ·  Laden · -cigarettes ·  blouse · antium · (COM  *(init: xic · \tdes ·  cocos · -pres ·  elast)*
- `query S`:  sizable ·  supposedly · okay ·  meaningless ·  distinctive ·  pointless ·  plentiful ·  noteworthy  *(init:  pioneer ·  bizarre ·  controversial ·  hypocrisy ·  gigantic)*
- `query S_z`:  sizable ·  reminiscent ·  assorted ·  noteworthy ·  solidarity ·  incompatible ·  constitute ·  alleviate  *(init:  pixmap ·  fruity ·  exagger ·  vehement ·  thyroid)*
- `query R`: ously · lei · ategorized ·  among · 素 · dorf ·  aff · izing  *(init: ize · -like ·  after · ized ·  with)*
- `query R_z`: ategorized · ously ·  aff ·  among · 素 · /con · lei ·  sebuah  *(init:  after · ize ·  with · -like · ized)*

**Top keys:**

-  can the letters of the word ‘BLOATING⟪’⟫ be arranged
-  are two kinds of propaganda — rational propaganda in favor⟪ of⟫ action that
- . Signing him to be a backup for injury-pr⟪one⟫ Furcal
-  that Gandhi was anti Dalit and a scound⟪rel⟫. Well
-  long-promised punitive measures against $60 billion worth⟪ of⟫ Chinese goods
-  species and several hybrids. This family includes hyacin⟪ths⟫, tul
- . Sophie (Mélissa Désorme⟪aux⟫-Pou
-  the police.⏎⏎Your bank account has been tampered⟪ with⟫ and money

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  actually wood - inside the birch vene⟦er⟧  →   - inside the birch vene⟪er⟫ is  (0.98, h8)
-  was anti Dalit and a scound⟦rel⟧  →   Dalit and a scound⟪rel⟫.  (0.99, h8)
-  another position as the company jocke⟦ys⟧  →   as the company jocke⟪ys⟫ for  (0.99, h8)
-  this mean Sidney Crosby is Avril Lav⟦igne⟧  →   Sidney Crosby is Avril Lav⟪igne⟫?  (1.00, h8)
- ised punitive measures against $60 billion worth⟦ of⟧  →   measures against $60 billion worth⟪ of⟫ Chinese  (0.98, h8)
-  him to be a backup for injury-pr⟦one⟧  →   be a backup for injury-pr⟪one⟫ Fur  (0.96, h8)

#### L4 kv4 c124 (head h8) — work 0.013, rate 0.537 | cos(k, init)=0.17, cos(q, init)=0.31, cos(k, q)=+0.50

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably · 我们 ·  therefore ·  nowadays · >). ·  unfortunately ·  sadly ·  now  *(init:  主 ·  コ ·  П · \tpos ·  PCS)*
- `key S_z`: >). · :]. · 》， · )， ·  now ·  aujourd ·  estamos · ，  *(init:  主 · 其 ·  П ·  под ·  Pos)*
- `key R`:  Blonde · ingo · UY ·  specifically ·  repetitions · oha · lius · UTION  *(init: imum ·  autocomplete ·  majority · nav · IMUM)*
- `key R_z`:  Blonde ·  specifically ·  repetitions ·  professors · UY ·  unfortunately ·  Professor · .seek  *(init:  autocomplete ·  Thunder ·  lighter · FirstChild · imum)*
- `query S`:  worldly ·  presently ·  foyer ·  today ·  intricate ·  ard ·  curtains ·  nowadays  *(init:  poses ·  pose ·  presents ·  imposed · \tpos)*
- `query S_z`:  worldly ·  airing ·  now ·  ard ·  accordingly · .material ·  curtains ·  presently  *(init:  poses · \tpos ·  pose ·  pos · .pl)*
- `query R`:  \u200b\u200b · soever · lla · Quantity · atat · rene · quantity ·  kn  *(init: isters · Tweet · imum · quo · 辑)*
- `query R_z`: Quantity ·  kn ·  diverse · _BIT · lla · Euro ·  predominant · quantity  *(init:  virtually ·  drop · CHAR ·  wonder · venir)*

**Top keys:**

-  and reviewing the factors that contribute to it. It⟪ then⟫ identifies a
-  profiling as an epidemiologic tool (1). First⟪,⟫ since all
-  the data—turning it into information. Today⟪,⟫ data-driven
-  large programs and government intervention. My experience tells me⟪ that⟫ this is
-  monitoring & incident response. As enterprises move forward,⟪ they⟫ would continue
-  was characterized by deep friendship and mutual respect. Both⟪ countries⟫ are vibrant
- . You should start with the following points:⏎⏎ ⟪ •⟫ Make sure
-  yet, this could give her precious time. So⟪ she⟫ went there

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- —turning it into information. Today⟦,⟧  →  ing it into information. Today⟪,⟫ data  (0.95, h8)
-  record the needed health-related metrics. Sadly⟦,⟧  →   needed health-related metrics. Sadly⟪,⟫ this  (0.97, h8)
-  machinery in more abstract vector spaces we need⟦ to⟧  →   more abstract vector spaces we need⟪ to⟫ generalize  (1.00, h8)
- elle have a connection.⏎⏎The difficulty comes⟦ when⟧  →   a connection.⏎⏎The difficulty comes⟪ when⟫ they  (0.97, h8)
-  and government intervention. My experience tells me⟦ that⟧  →   intervention. My experience tells me⟪ that⟫ this  (0.95, h8)
-  the factors that contribute to it. It⟦ then⟧  →   that contribute to it. It⟪ then⟫ identifies  (0.94, h8)

### L4 kv5

#### L4 kv5 c23 (head h11) — work 0.040, rate 0.630 | cos(k, init)=0.46, cos(q, init)=0.18, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  suggestions ·  villages ·  inventions ·  patches ·  hypocrisy ·  patch · shoot ·  glance  *(init:  CHAPTER ·  ERR · }_ ·  }\n\n\n · ).\n\n\n\n)*
- `key S_z`: venes · scopy · shoot · .transactions ·  adventurer ·  patches · urer · (Block  *(init: }_ ·  CHAPTER · @@@@ · ocard · _PKG)*
- `key R`:  from ·  and · , ·  on · -based ·  for ·  the ·  by  *(init:  against ·  you · fully ·  everything ·  through)*
- `key R_z`:  from ·  and · , · -based ·  on ·  for ·  when ·  in  *(init:  against ·  through ·  you ·  when ·  it)*
- `query S`:  traditionally ·  abound ·  officially ·  systematically ·  soon ·  lingering ·  supposedly ·  oddly  *(init:  affiliate ·  affiliates ·  Affiliate · affiliate ·  Barnett)*
- `query S_z`:  abound ·  beware ·  traditionally ·  artery ·  systematically ·  aussi ·  famously ·  easily  *(init:  affiliate ·  Affiliate ·  SNMP ·  beaucoup · affiliate)*
- `query R`:  fame · hone · lander ·  score ·  renaming ·  Russians · ...] · .plist  *(init:  shorthand · terms ·  terminology ·  terms · arie)*
- `query R_z`:  fame ·  renaming ·  popularity ·  Russians ·  eBay ·  items ·  ranking ·  itemName  *(init:  shorthand ·  terminology ·  rivals ·  referring ·  terms)*

**Top keys:**

- Buddhism and psychotherapy⏎⏎Four Noble⟪ Truth⟫s⏎
- . He's obnoxious and trying to build a⟪ team⟫ that is
-  this fall, I'm feeling good about a gun⟪ analogy⟫. 
- 4⏎⏎Sisterhood of the World Bloggers⟪ Award⟫⏎⏎I
-  patient gradually progresses toward dementia and paralysis.⏎⏎Pell⟪agra⟫: A
-  rather complicated introduction, Hussain brought on the first⟪ contestant⟫ - Kul
-  Main Page⏎⏎Chapter 5: My First Sort⟪ie⟫⏎⏎We
-  pet peeves is the misuse of Scripture to make⟪ points⟫ that it

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .⏎⏎Pellagra: A disease caused⟦ by⟧  →   dementia and paralysis.⏎⏎Pell⟪agra⟫:  (0.87, h11)
-  I'm feeling good about a gun analogy⟦.⟧  →  'm feeling good about a gun⟪ analogy⟫.  (0.59, h11)
-  once and for all? Everyone does it⟦,⟧  →   on the Hockey Canada beat stop⟪ using⟫ that  (0.42, h11)
-  Each battle uses a particular US legal rationale⟦,⟧  →   battle uses a particular US legal⟪ rationale⟫,  (0.75, h11)
-  nomination! ⏎⏎Here are the rules⟦:⏎⟧  →  hood of the World Bloggers⟪ Award⟫⏎⏎  (0.63, h11)
- therapy⏎⏎Four Noble Truths⏎N⟦oble⟧  →   psychotherapy⏎⏎Four Noble Truth⟪s⟫⏎  (0.42, h11)

#### L4 kv5 c37 (head h10) — work 0.030, rate 0.386 | cos(k, init)=0.38, cos(q, init)=0.82, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`:  The · \tthe · The · >The · nThe ·  THE · :The · \tThe  *(init: ")} · )'],\n · ")},\n · )))), · ']},\n)*
- `key S_z`: tbody ·  In · In · nThe ·  A · 传 ·  a ·  This  *(init:  The ·  the · The · tbody · >The)*
- `key R`: oretical · ”\n · opr · gra · ARAM · ippi ·  saying ·  Motion  *(init: intage · oretical · ideos · prt · eature)*
- `key R_z`:  saying ·  Motion ·  says · .J · Flight ·  literally · .S ·  SST  *(init: intage · oretical · prt · [:] ·  Bert)*
- `query S`:  blindly ·  vastly ·  blind ·  wisely ·  lust ·  temporarily ·  endlessly ·  soothing  *(init:  temporarily ·  iris ·  smoothly ·  Dubai ·  CCTV)*
- `query S_z`:  blindly ·  blind ·  lust ·  livelihood ·  shed ·  migrant ·  temporarily ·  wisely  *(init:  temporarily ·  smoothly ·  shed ·  clearing ·  CCTV)*
- `query R`:  which ·  and ·  while ·  home ·  courses ·  millions ·  ( · ,  *(init:  home ·  it ·  naturally ·  effectively ·  either)*
- `query R_z`:  which ·  and ·  while ·  the ·  courses ·  that ·  ( · ,  *(init:  it ·  home ·  a ·  that ·  an)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.71, h11)
-  wiki⏎Add New Page⏎⏎Ad blocker⟦ interference⟧  →  ⟪Arm⟫chair  (0.74, h10)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.55, h11)
-  does binary options brokers make money⏎⏎Instant⟦ payments⟧  →  ⟪Gain⟫ up  (0.63, h11)
- ynamics and control of proteostasis⏎⏎⟦Each⟧  →  ⟪•⟫ E  (0.49, h10)
-  police because we want safety and justice.⟦ This⟧  →  ⟪Why⟫ “  (0.25, h10)

#### L4 kv5 c46 (head h10) — work 0.018, rate 0.471 | cos(k, init)=0.32, cos(q, init)=0.53, cos(k, q)=+0.52

**Lens reads (trained; init in parentheses):**

- `key S`: ">\n\n · */\n\n · .")\n\n ·  …\n\n ·  })\n\n\n · /")\n · }")\n\n · ,...\n\n  *(init: -opening ·  twists ·  twisting ·  drops ·  serr)*
- `key S_z`: /")\n · />.\n\n · ">\n\n · .”\n\n · ."\n\n · /\n\n · ,...\n\n · >\n\n\n\n  *(init: -opening · ping ·  drops ·  twisting ·  serr)*
- `key R`:  therefore · APS · rez · !!!!\n\n · –\n\n · emin ·  chick · !”\n\n  *(init:  Eventually · :\n\n ·  said ·  its ·  itself)*
- `key R_z`:  therefore · !!!!\n\n · –\n\n ·  chick · APS · emin · rez · tester  *(init:  Eventually ·  Indeed · Eventually ·  said ·  eventually)*
- `query S`:  hopefully ·  thankfully ·  recently ·  unfortunately ·  luckily ·  dangerous ·  lately ·  sadly  *(init:  😉\n\n · \n      \n ·  ;)\n\n · .).\n\n ·  ).\n\n)*
- `query S_z`:  hopefully ·  thankfully ·  luckily ·  unfortunately ·  domaine ·  recently ·  sadly ·  Luckily  *(init: :]. · \n      \n ·  ;) ·  😉\n\n · !))*
- `query R`:  basically · :\n\n · ():\n\n ·  exactly ·  essentially ·  actually ·  kap · ":\n\n  *(init: afil · rip · "]( · .dtd · odos)*
- `query R_z`:  basically ·  essentially ·  kap ·  precisely ·  practically ·  roughly ·  artificially · ():\n\n  *(init: 706 · .dtd · "]( · Argument ·  lorsque)*

**Top keys:**

-  according to alarming new research published in Nature Climate Change⟪.⟫ Its a
-  problems, which are beyond the scope of this guide⟪,⟫ include⏎⏎
-  800 plus 600 ‘civilian’ contractors⟪.⟫ The Pal
-  releases of of the fall are right around the corner⟪.⟫ Things kick
-  from which nothing, not even light, can escape⟪.⟫ The theory
-  or a way out of low-paying part-time jobs⟪.⟫ While Saskatchewan
-  favorite videos, then share those videos with their friends⟪.⏎⏎⟫"It's
-  regarding molecular profiling as an epidemiologic tool (1⟪).⟫ First,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Also it would be very silly. However⟦,⟧  →   would be very silly. However⟪,⟫ in  (0.61, h10)
- , they certainly won't mourn him.⟦ But⟧  →   certainly won't mourn him.⟪ But⟫ they  (0.68, h10)
- 's no area that isn't significant.⟦ But⟧  →   area that isn't significant.⟪ But⟫ when  (0.64, h10)
-  comment on the security aspect of it,⟦ but⟧  →   the security aspect of it,⟪ but⟫ since  (0.71, h10)
-  house would come together, I found out⟦ that⟧  →   come together, I found out⟪ that⟫ solar  (0.42, h10)
-  and meringues were also victims.⟦ But⟧  →  eringues were also victims.⟪ But⟫,  (0.60, h10)

#### L4 kv5 c2 (head h11) — work 0.014, rate 0.415 | cos(k, init)=0.64, cos(q, init)=0.76, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`:  🙂\n\n · \n\n\n\n\n\n\n\n\n · ({\r\n · ')\r\n\r\n ·  :)\n\n ·  !\n\n ·  Blog · baru  *(init: creativecommons · "?>\n · \n\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n ·  🙂\n\n)*
- `key S_z`: ({\r\n · .</ · aways · 。</ · baru ·  #\n · #\n\n ·  ![  *(init: creativecommons · "?>\n · https ·  Posted ·  #\n)*
- `key R`:  Posting ·  Publisher ·  Publication · rait · IST ·  Proposed · onian ·  Bulld  *(init: IST ·  Publisher ·  Editorial ·  editorial · gra)*
- `key R_z`:  Publication ·  Bulld ·  proudly · IST ·  Posting · rait · here ·  concise  *(init:  Editorial ·  Publisher · IST ·  Journal ·  editorial)*
- `query S`: _banner ·  esta · >This · 870 · .chdir ·  permalink · -template ·  naar  *(init:  permalink · .net ·  esta ·  JE ·  Artikel)*
- `query S_z`:  permalink · _banner ·  naar ·  esta · .chdir · -template · vron · .net  *(init:  permalink · .net ·  Artikel ·  esta · _POST)*
- `query R`:  unread ·  posted ·  Article ·  Posting ·  Kimber ·  Editorial ·  unanswered ·  artikel  *(init:  editorial ·  Editorial ·  Disqus ·  article ·  Article)*
- `query R_z`:  Kimber ·  unread ·  posted ·  Article ·  Posting · _posts ·  Editorial ·  artikel  *(init:  Editorial ·  editorial ·  article ·  artikel ·  Disqus)*

**Top keys:**

- .⏎⏎Thanks in advanced!!⏎⏎share¦improve this⟪ question⟫⏎⏎9
-  Abcede, Senior Editor/Tobacco, CSP⟪⏎⏎⟫Jim Fisher
-  easy and fast.⏎⏎This is not another of those⟪ posts⟫ that you
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- Kurenai January 19, 2013⟪⏎⏎⟫Filed under
-  without any data loss.⏎⏎share¦improve this⟪ question⟫⏎⏎2
- ing/⏎⏎Other suggestions?⏎⏎share¦improve this⟪ question⟫⏎Care
- adoop Common⏎  2. HADOOP⟪-⟫1269

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- prove this answer⏎I upvoted⟦ this⟧  →  share¦improve this answer⟪⏎⏎⟫You  (0.33, h11)
-  data you need, at what frequency.⏎⏎⟦share⟧  →  13 at 12:14⟪⏎⏎⟫1  (0.35, h11)
- , you'll find more options.⏎⏎share⟦¦⟧  →  share¦improve this question⟪⏎⏎⟫2  (0.30, h11)
-  you, Indian Idol!⏎⏎⏎megan said⟦...⏎⏎⟧  →   Indian Idol!⏎⏎⏎megan said⟪...⏎⏎⟫i  (0.82, h10)
-  Martin⏎    2019-04⟦-⟧  →  -10 15:11⟪⏎⏎⟫     (0.34, h11)
-  his philosophy.⏎⏎⏎anilkurup said⟦...⏎⏎⟧  →  .⏎⏎⏎anilkurup said⟪...⏎⏎⟫The  (0.77, h10)

### L4 kv6

#### L4 kv6 c38 (head h13) — work 0.061, rate 0.560 | cos(k, init)=0.26, cos(q, init)=0.24, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  Hopefully ·  firstly · `s ·  Different ·  disparate · different ·  assorted  *(init: ffc ·  muc · tc · .acc · mins)*
- `key S_z`: `s ·  respective · \t   \n ·  Hopefully · hopefully ·  Beit · _about · 時  *(init: mins · .acc · hoc ·  Lia · tc)*
- `key R`: \ufeff\n · -box · itori ·  boxes · apro · erot · nger ·  box  *(init: attern · read · environment · primary · uri)*
- `key R_z`: =[\n ·  boxes · -box · \ufeff\n ·  box · itori · CU · -être  *(init:  tunnel ·  tunnels · environment ·  buy ·  Urs)*
- `query S`:  probably ·  mainly ·  really ·  understandably ·  mostly ·  considerably ·  widely ·  already  *(init:  Bush · equipment · Bush ·  hygiene ·  livelihood)*
- `query S_z`:  considerably ·  already ·  probably ·  really · really ·  mainly ·  dearly ·  wonder  *(init:  Bush · Bush ·  hygiene ·  livelihood ·  bush)*
- `query R`: !\n\n · :\n\n · ead ·  missing · ...\n\n · xon · ?\n\n · (\n\n  *(init: -related ·  — · iot · andin · i)*
- `query R_z`: !\n\n ·  missing ·  II · -->\n\n ·  stub · (\n\n ·  Interactive · :\n\n  *(init:  — · -related ·  -- · iot ·  Burn)*

**Top keys:**

-  Tourists⏎⏎This guide addresses tourist crime, beginning⟪ by⟫ describing the
-  thrive due to the abundant supply of cheap timber paired⟪ with⟫ relatively cheap
- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
-  Abcede, Senior Editor/Tobacco, CSP⟪⏎⏎⟫Jim Fisher
-  such as stress, posture, and exercise may help⟪ to⟫ prevent headaches
-  you. Precisely what is different is dependent⟪ upon⟫ your own
- 1⏎⏎Part-Timing at Evil Organization⏎Author⟪ /⟫ Cherub
-  and open data, which brought value and purpose to⟪ the⟫ data—

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.91, h13)
-  meals. The size and number, as⟦ well⟧  →  ⟪Select⟫ Page  (0.74, h13)
- 0⏎up to 92%⏎Minimum⟦ deposit⟧  →  ⟪Gain⟫ up  (0.77, h13)
-  care, but no warranty, express or⟦ implied⟧  →  ⟪Learn⟫ About  (0.71, h13)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.86, h13)
-  profiling as an epidemiologic tool (1⟦).⟧  →  ⟪⏎⏎⟫Volume  (0.50, h13)

#### L4 kv6 c41 (head h12) — work 0.054, rate 0.555 | cos(k, init)=0.15, cos(q, init)=0.42, cos(k, q)=+0.69

**Lens reads (trained; init in parentheses):**

- `key S`:  vivid ·  too ·  mentality ·  lust ·  dope ·  nice ·  ritual ·  dispute  *(init:  ecological ·  nov ·  ec ·  approx ·  ecology)*
- `key S_z`: <tr ·  toi ·  pré ·  lettre ·  goto · dto · _squared · _cl  *(init:  ecological · ..... ·  approx ·  nov · 解)*
- `key R`: riet · rossover · izzie · )L · -limit · rosso ·  recess ·  Termin  *(init: rodu · icles · ended · h · ying)*
- `key R_z`: riet ·  recess · -o · izzie ·  escap · .logout ·  ag · -limit  *(init: rodu ·  Jasper ·  refute · roducing · Scroll)*
- `query S`:  largely ·  kinda ·  weird ·  widely ·  understandably ·  greatly ·  oddly ·  supposedly  *(init:  drastically ·  escalate ·  ecological ·  ecology ·  colonization)*
- `query S_z`:  greatly ·  kinda ·  vaguely ·  nicely ·  dearly ·  too ·  widely ·  anymore  *(init:  drastically ·  escalate ·  colonization ·  ecological · :index)*
- `query R`:  neighbourhood · pong · dden · &amp · :\n ·  inv ·  fibre · :\n\n  *(init:   \n · rodu · ivist · entre ·   \n\n)*
- `query R_z`: -it ·  neighbourhood · km · ,\\\n ·  inv · =[\n ·  glide ·  Lola  *(init:   \n · rodu ·   \n\n · ivist ·  hunter)*

**Top keys:**

-  thrive due to the abundant supply of cheap timber paired⟪ with⟫ relatively cheap
- 've done so already. Wouldn't you agree on⟪ that⟫? But
-  fire but filled with a column of smoke that seemed⟪ to⟫ come in
-  other close ally in the region, under the pretext⟪ of⟫ humanitarian operations
- Increased behavioral deterioration occurs and the person may be believed⟪ to⟫ have a
-  misogynists⏎⏎This article, written curiously in⟪ a⟫ cynical street
- An audience comes prepared with expectations and has a list⟪ of⟫ things they
- ast and rosehill. Not to mention players here⟪ before⟫ Burke arrived

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  filled with a column of smoke that seemed⟦ to⟧  →   a column of smoke that seemed⟪ to⟫ come  (0.76, h12)
-  ally in the region, under the pretext⟦ of⟧  →   the region, under the pretext⟪ of⟫ humanitarian  (0.65, h12)
- head of the Game award that's given⟦ to⟧  →   the Game award that's given⟪ to⟫ individual  (0.70, h12)
- .⏎⏎Your children’s bicycles are stolen out⟦ of⟧  →   children’s bicycles are stolen out⟪ of⟫ your  (0.78, h12)
- . Are there any popular books you refuse⟦ to⟧  →   there any popular books you refuse⟪ to⟫ read  (0.62, h12)
-  GM. Together they are a disaster waiting⟦ to⟧  →   Together they are a disaster waiting⟪ to⟫ implode  (0.73, h12)

#### L4 kv6 c97 (head h13) — work 0.040, rate 0.426 | cos(k, init)=-0.10, cos(q, init)=0.38, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · _the · InThe · (the · \tThe ·  hopefully ·  radically ·  the  *(init: .""" · ))),\n · ")} · "}),\n · ='.)*
- `key S_z`: -ce ·  btw · avs ·  by · \tthe · 주 · \text · -ish  *(init:  the · the ·  THE · -the ·  The)*
- `key R`: "... · ember ·  slightest · ynthesis · OA · etat · cratch · áo  *(init: ses · bars · anine ·  opposite ·  beginning)*
- `key R_z`:  tan · )))\n ·  OA · \t    · ))) ·  "( ·  "__ ·  LCS  *(init:  beginning ·  cattle · bars · ses ·  opposite)*
- `query S`:  cycling ·  responding ·  responded ·  highly ·  querying ·  lobbying ·  hum ·  publicly  *(init: perhaps ·  semi · maybe ·  ca · 同)*
- `query S_z`:  cycling ·  elected ·  responded ·  lobbying ·  responding ·  pulse ·  shortly ·  querying  *(init: 载 ·  semi ·  котор · 、、 · 同)*
- `query R`: </ · ...</ · &amp ·  prospects · su · ...] · ----- · -g  *(init: \n · aff · ended ·  office ·  latest)*
- `query R_z`: </ · ...</ · -g · ----- ·  prospects · &amp · pending · su  *(init: \n ·  vi ·  still · ended · ْ)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
-  sun sets behind a smokestack in Kansas City.⏎⏎⟪The⟫ sun sets
-  and then it happened". ⏎⏎Two guys from⟪ the⟫ Dallas area

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 1000⏎up to 92%⏎⟦Minimum⟧  →  ⟪Gain⟫ up  (0.65, h13)
- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.91, h13)
-  keeping us awake at night, bubbles to⟦ the⟧  →  ⟪The⟫ City  (0.48, h12)
- IRE) -- 12/26/⟦201⟧  →  ⟪Crow⟫dfunding  (0.71, h13)
-  medical care for any specific health issues.⏎⏎⟦The⟧  →   BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values  (0.52, h12)
- una female sjh.JPG⏎Scientific⟦ classification⟧  →  ⟪Act⟫ias  (0.69, h13)

#### L4 kv6 c121 (head h12) — work 0.033, rate 0.476 | cos(k, init)=-0.45, cos(q, init)=0.67, cos(k, q)=+0.46

**Lens reads (trained; init in parentheses):**

- `key S`:  programming · 函数 ·  educators · ® ·  brit · obot · .MIN · .CONFIG  *(init:  })\n\n\n · "}\n\n · })\n\n\n · '))\n\n\n · ."\n\n\n)*
- `key S_z`: .MIN · licer · )))) · [tag · ouston · aben · ])); ·  ROT  *(init: ANTE · "}\n\n ·  })\n\n\n · }"\n\n · __)\n\n)*
- `key R`: nation · common · § · atom · LET · »\n\n · ¶ · nas  *(init: rier ·  passed · ände · –\n\n · ressing)*
- `key R_z`: nation ·  Niet · common · § · international ·  bem · chool · atom  *(init:  passed · rier · ressing · aming ·  ve)*
- `query S`: ")} · ))))\n\n · "}\n\n · "]\n\n · ']))\n\n · ']}\n · ()]\n\n · )]\n\n  *(init:  })\n\n\n · "}\n\n · })\n\n\n · ']))\n\n · ANTE)*
- `query S_z`: ")} · ()]\n\n · ！」 · )"> · __()\n · ))))\n\n · "]\n\n · "}\n\n  *(init: ANTE · ูล · ?\n\n · ()]\n\n ·  })\n\n\n)*
- `query R`:  furthermore ·  additionally ·  nonetheless ·  Aires · following · boa ·  nevertheless · ajas  *(init:  Aires · ajar ·  pri · ihn · inha)*
- `query R_z`:  Wit ·  dinosaurs ·  furthermore ·  nonetheless ·  additionally ·  pri · boa · following  *(init:  pri · ajar · _timer · uppies · ihn)*

**Top keys:**

- 567 624 719 852 1023⟪?⏎⏎⏎⏎⟫⏎⏎⏎How
- )⏎Jump to: navigation, search⏎Luna⟪ Mo⟫th⏎
-  is in USA. I need to connect to a⟪ Server⟫ there in
-  United States⏎⏎⏎    Eleven minutes after the proclamation of⟪ Israel⟫'s independence
-  an open mind to what could be used as a⟪ desktop⟫. A
-  of the vast Orchidaceae family. L⟪ilies⟫ are part
- The Five Precepts⏎Nirvāna⟪ ·⟫ Three Jew
-  it used to be. You can get an exquisite⟪ rooftop⟫ out of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-   I actually found myself enjoying every minute⟦ of⟧  →   actually found myself enjoying every minute⟪ of⟫ this  (0.59, h12)
-  Trade War? But Trump is also playing⟦ with⟧  →  ? But Trump is also playing⟪ with⟫ fire  (0.71, h12)
-  should he sell the remaining rice in order⟦ to⟧  →   sell the remaining rice in order⟪ to⟫ gain  (0.56, h12)
- inizing hormone) Which are both necessary⟦ to⟧  →   hormone) Which are both necessary⟪ to⟫ release  (0.71, h12)
-  are anchored in liberal traditions; both began⟦ as⟧  →   in liberal traditions; both began⟪ as⟫ pioneer  (0.67, h12)
-  loud partying next door that keeps you⟦ up⟧  →  ing next door that keeps you⟪ up⟫ into  (0.72, h12)

### L4 kv7

#### L4 kv7 c40 (head h14) — work 0.044, rate 0.470 | cos(k, init)=0.32, cos(q, init)=0.60, cos(k, q)=+0.52

**Lens reads (trained; init in parentheses):**

- `key S`:  Uh ·  Emb · Emb ·  Disconnect ·  Well · :The ·  widen ·  votre  *(init: .""" · Serialized · ','=', ·  {}", · ----------------------------------------------------------------------)*
- `key S_z`:  Emb ·  ¦\n · Emb · .When · Turning ·  Disconnect ·  Um ·  Uh  *(init:  The ·  the · The · the · tbody)*
- `key R`:  \xa0 \xa0 \xa0 \xa0 · \xa0 ·  saying · \ufeff ·  darkest · ú ·  ty ·  Tus  *(init:  Far ·  storia · burgh ·  \ufeff ·  drawer)*
- `key R_z`:  literally ·  Tus ·  that · CU ·  tells ·  where ·  says · Ub  *(init:  Far ·  drawer ·  storia ·  interim · ushed)*
- `query S`:  hopefully ·  patch · ´s ·  innocent ·  luckily ·  easily ·  soak ·  greatly  *(init:  extensive ·  October ·  currently ·  faint ·  clash)*
- `query S_z`: ´s ·  alors ·  soak ·  patch ·  soaking ·  hopefully ·  easily ·  brav  *(init:  Chall ·  faint ·  thank ·  котор ·  according)*
- `query R`:  terms · prising ·  really · -colored ·  from ·  truly · tern · \n  *(init:  thus · thus · \xa0 ·  this ·  [...]\n\n)*
- `query R_z`: prising ·  terms ·  really · -rich ·  truly ·  quarters ·  from ·  lover  *(init:  this ·  thus ·  not · thus ·  pleas)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
- hi ("concentration") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan term
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and order of the community.⏎⏎The American⟦ Heritage⟧  →  ⟪Why⟫ “  (0.44, h14)
- 13(3), 520.⏎⏎To⟦ the⟧  →  ⟪⏎⏎⟫Volume  (0.57, h15)
- ? Would soy balance me out?⏎no⟦ reactions⟧  →  ⟪S⟫oya  (0.61, h14)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.64, h14)
-  of egg whites in cocktail recipes⏎⏎Raw⟦ eggs⟧  →  ⟪Written⟫ by  (0.53, h14)
-  for Guillermo’s Furniture Store to thrive⟦ due⟧  →  ⟪Gu⟫ill  (0.57, h14)

#### L4 kv7 c70 (head h15) — work 0.035, rate 0.480 | cos(k, init)=0.45, cos(q, init)=0.64, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  illustrates ·  therefore ·  aggressively ·  establishes ·  characterize ·  demonstrates ·  reinforces ·  recognizes  *(init:  "),\n · !',\n ·  '). · ."),\n · 。\n)*
- `key S_z`:  congratulate ·  reinforces ·  themselves ·  demonstrates ·  aggressively ·  acknowledged ·  misconception ·  recognizes  *(init: .</ · cite · ).</ · 。</ · iten)*
- `key R`: oto ·  Cartesian · sci · OTO · vé · ич · ENAME · \xa0\xa0\xa0  *(init: .\n\n · apro · :\n\n · ourt ·  About)*
- `key R_z`:  Cartesian ·  THE ·  The · elen · . ·  "". · oto · sci  *(init: .\n\n · [url · apro · (\n\n ·  Also)*
- `query S`:  THIS ·  unlikely ·  SECURITY ·  discovers ·  questionable ·  dangerous ·  hostility ·  ability  *(init:  Ironically ·  understandably ·  overarching ·  unnecessarily ·  itself)*
- `query S_z`:  SECURITY ·  unlikely ·  THESE ·  THIS ·  hostility ·  FAILURE · transparent ·  WHAT  *(init: .annotations ·  itself · _DEFINE ·  Ironically · .\'")*
- `query R`: \xa0 · :\n\n · ...\n\n · :. · :" · \xa0\n ·  […]\n\n · …\n\n  *(init: :\n\n · \xa0 · ():\n\n ·  :\n\n ·  “)*
- `query R_z`: :" · :. · :\n\n · ...\n\n · :The ·  What · \xa0 · …\n\n  *(init: :\n\n · ：\n\n · ():\n\n ·  :\n\n · —\n\n)*

**Top keys:**

-  means not letting mismatched socks get in the way⟪.⏎⏎⟫Wearing
- true to his Jain philosophy of inwardly directed violence⟪).⏎⏎⟫Unfortunately,
-  the etymology of śamatha and shiney⟪:⏎⏎⟫The Tibetan
-  post, but that the information can be really useful⟪).⏎⏎⟫I come
-  facts about sustainable fisheries and farmed seafood, etc⟪.⏎⏎⟫haag
-  deal with the poor should always be through private charity⟪.⏎⏎⟫However,
-  much financial news, but what does it all mean⟪?⏎⏎⟫It's
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ier's defensive skills have been rapidly declining⟦.⟧  →  , whose range continues to decline⟪.⏎⏎⟫R  (0.32, h15)
-  independence on 14 May 1948⟦,⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.68, h15)
-  is in favor of taking down the police⟦?⟧  →  less behavior? Definition of police⟪:⏎⏎⟫A  (0.33, h15)
- , or seems to come from your neck⟦.⟧  →   exercise may help to prevent headaches⟪.⏎⟫It  (0.64, h14)
-  do, and no harmful changes is determined⟦.⟧  →  ia will find on its own⟪.⏎⏎⟫In  (0.16, h14)
-  created block. The second method in invoked⟦ when⟧  →   presence of a newly created block⟪.⟫ The  (0.68, h15)

#### L4 kv7 c110 (head h15) — work 0.019, rate 0.430 | cos(k, init)=0.50, cos(q, init)=0.77, cos(k, q)=+0.50

**Lens reads (trained; init in parentheses):**

- `key S`: /***************************************************************************\n · .]\n\n · ######\n ·  -----------------------------------------------------------------------------\n · ################################################################################\n · ###############################################################################\n · Editor · creativecommons  *(init: 作者 ·  krist · efd · @pytest · sounds)*
- `key S_z`: /***************************************************************************\n · >,\n · .]\n\n · ###############################################################################\n · PageIndex · ######\n · ]>\n ·  <\n  *(init: 作者 · efd · ederland ·  krist · getAttribute)*
- `key R`: atus · я · atos · relude · ând · ettel · OTE · _pointer  *(init:  ^\n ·  ++\n · uber · relude · aser)*
- `key R_z`: _pointer · atus ·  * · ocese ·  Ludwig ·  udp ·  *= ·  \t  *(init:  ++\n ·  *\n · ++\n ·  ^\n · ++)\n)*
- `query S`: )})\n · },\n · ()},\n · :)\n · }.\n · ")},\n ·  :)\n · ,...\n  *(init:  :)\n\n ·  😉\n\n ·  ;)\n\n ·  :)\n ·  🙂\n\n)*
- `query S_z`: },\n · }.\n · ()},\n · ,...\n · :)\n · ()),\n · )})\n ·  .\n  *(init:  :)\n · #\n ·  ***\n · ()"\n · :)\n)*
- `query R`: \xa0\xa0\xa0\xa0 ·  #: · \xa0\xa0\xa0 · .: ·  \xa0 \xa0 · oru ·  >>\n\n ·  \t  *(init:  #: · \xa0\xa0\xa0\xa0 · *: ·  · · .:)*
- `query R_z`:  #: · .: · \xa0\xa0\xa0\xa0 ·  \t ·  GS · luent · Dim ·  §  *(init:  #: · .: · figure · *: · /feed)*

**Top keys:**

-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
-  FSNamesystem lock⏎⏎⏎⏎    • Type: Bug⟪⏎⟫    •
- ichia coli Cluster Evaluation⏎⏎Cite This Article⟪⏎⏎⏎⟫Highlight and
- Filed under: Shiritsu Ebisu Chuugaku⟪ —⟫ solarblade
- :"Communication and Individual Perception," in The Business Professor⟪,⟫ updated September
-  Fiery Cross Reviews⏎⏎  • Tatiana⏎⟪   ⟫ 201
- geny.onishchenko@uib.no⏎⟪ ⟫ • Phone
-  a legal professional? Visit our professional site⏎⏎Please⟪ enter⟫ a legal

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you need, at what frequency.⏎⏎share⟦¦⟧  →  Other suggestions?⏎⏎share¦im⟪prove⟫ this  (0.32, h15)
-  sysadmins about a VPN connection.⏎⏎share⟦¦⟧  →   production server.)⏎⏎share¦im⟪prove⟫ this  (0.14, h15)
- , you'll find more options.⏎⏎share⟦¦⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (0.30, h15)
-  • Melissa ♥ Dog Lover ♥ Martin⏎⟦   ⟧  →  -10 15:11⟪⏎⏎⟫     (0.75, h15)
- ? Would soy balance me out?⏎no⟦ reactions⟧  →   soy balance me out?⏎no⟪ reactions⟫⏎⏎  (0.77, h15)
-  thank you, Indian Idol!⏎⏎⏎megan⟦ said⟧  →  , Indian Idol!⏎⏎⏎megan⟪ said⟫...⏎⏎  (0.44, h15)

#### L4 kv7 c26 (head h15) — work 0.015, rate 0.410 | cos(k, init)=0.69, cos(q, init)=0.62, cos(k, q)=+0.46

**Lens reads (trained; init in parentheses):**

- `key S`: ='# · >Title · \\"\\ · ="# ·  naar · ibbon · uD · Nota  *(init:  naar · /mod · oj · xdb · essage)*
- `key S_z`: >Title · ='# · >{ · ="# ·  naar ·  più · ibbon · Nota  *(init:  naar · /mod · >{ · ="../../ · (phase)*
- `key R`: atoire · "... · orate · losure ·  reim · entai · igroup · iddleware  *(init: ing · ola · eldorf ·  accompany ·  follow)*
- `key R_z`: Nr ·  coord ·  reim · .tests · roring · atoire ·  COURT · _refs  *(init:  Jae ·  disappeared · ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~ ·  accompany · Pitch)*
- `query S`:  ((' · onder · __(' · maries ·  (“ ·  (' ·  Guil · Working  *(init:  Seminar ·  SUMMARY ·  October ·  Thursday ·  THIS)*
- `query S_z`: maries · onder ·  ((' · _below ·  Guil · inking · >Title ·  ihnen  *(init:  SUMMARY · *\\ ·  Seminar · SKU · éal)*
- `query R`: ...)\n\n · ..."\n\n · ...', · ...) · stro · "\n\n · ...' · nez  *(init: ’: · đ ·  ¦ · nofollow · ‘)*
- `query R_z`: ...', · ...)\n\n · ..."\n\n · .ValidationError · Summer · ...) · Cold ·  pupil  *(init: ’: · _INFINITY · excerpt ·  ¦ ·  ¦\n\n)*

**Top keys:**

- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- ?⏎⏎Five things business owners need to know about valuation⟪⏎⏎⟫Read time
-  OR⏎⏎Center for Problem-Oriented Policing⟪⏎⏎⟫Powerd
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  Free Speech, and Other Things People Don't Get⟪⏎⏎⟫By William
- ⏎⏎Sisterhood of the World Bloggers Award⟪⏎⏎⟫I was
- 2012⏎⏎Gracen's 4th Birthday⟪!⏎⏎⟫On April
- Why Indian Idol 4 is such a compelling show⟪⏎⏎⟫Let me

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- : Charlie Riedel (AP)⏎⏎⟦New⟧  →  New Research⟪ Links⟫   (0.25, h15)
-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.96, h15)
- omedical applications.⏎⏎In the News⏎⏎How⟦ a⟧  →  .⏎⏎In the News⏎⏎How⟪ a⟫ large  (0.57, h15)
- /or a location⏎⏎Find a Lawyer⏎⏎⟦More⟧  →  Skip to main content⟪⏎⏎⟫Are  (0.26, h15)
-  checked : 21 Minutes ago!⏎⏎The⟦ Fi⟧  →  Read The Fiery Cross⟪ by⟫ Diana  (0.50, h15)
-  a newly created block. The second method⟦ in⟧  →   presence of a newly created block⟪.⟫ The  (0.65, h15)

### L9 kv0

#### L9 kv0 c36 (head h0) — work 0.238, rate 0.447 | cos(k, init)=0.30, cos(q, init)=0.69, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  Helping ·  sparkle ·  colourful ·  hoped ·  HUGE ·  Quickly ·  moi ·  shimmer  *(init: tbody · ==========\n · *******\n · ()))\n\n · })\r\n\r\n)*
- `key S_z`:  OMIT ·  Brigham · avax ·  __________________ · 稍 · ("""\n ·  ================================================= · .;\n  *(init:  the · tbody · the · -the · The)*
- `key R`: oretical ·  outset ·  following · mite · apo · oph · inos · çon  *(init: ses ·  above ·  aforementioned ·  latter · oretical)*
- `key R_z`: ERVICE · _estimators · (eval ·  outset · ême ·  Slim ·  flush ·  tea  *(init:  above ·  aforementioned · ses · oretical · claimer)*
- `query S`:  hopefully ·  abound ·  largely ·  squarely ·  freaking ·  vastly ·  arguably ·  somehow  *(init:  eclectic ·  shimmer ·  vastly ·  swirling ·  flurry)*
- `query S_z`:  squarely ·  abound ·  sheer ·  freaking ·  somehow ·  whim ·  hopefully ·  shimmer  *(init:  frivol ·  puff ·  gleich ·  splice ·  langue)*
- `query R`:  when ·  only ·  over ·  *** ·  [ ·  provided ·  “ ·  fully  *(init:  a ·  % ·  co · unden · ija)*
- `query R_z`:  *** ·  only ·  when · .\n\n ·  provided ·  over ·  the ·  fully  *(init:  a ·  % · ierung ·  automatically ·  co)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ;13(3):520. doi⟦:⟧  →  ⟪⏎⏎⟫Volume  (0.82, h1)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.97, h0)
-  retail, travel, and CPG industries⟦.⏎⏎⟧  →  ⟪Not⟫ So  (0.82, h1)
- 2. HADOOP-1269⟦⏎⏎⟧  →  ⟪Uploaded⟫ image  (0.75, h1)
- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.91, h0)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.79, h1)

#### L9 kv0 c56 (head h1) — work 0.020, rate 0.415 | cos(k, init)=0.28, cos(q, init)=0.68, cos(k, q)=+0.46

**Lens reads (trained; init in parentheses):**

- `key S`: ód ·  '..', · \xa0\xa0 · onda · igm ·  \xa0 · \\_ ·  \u200b\u200b  *(init: qp · vae · Slice · kv · kr)*
- `key S_z`: iday · etu · ód · onda · igm · inand · ='\\ · EMENT  *(init: ZR · chine · /big ·  Raf · kv)*
- `key R`:  —\n\n ·  ¦\n\n · lew ·  -\n\n ·  :\n\n · ?\n\n\n\n ·  Solic · **\n\n  *(init: OLA · esor ·  big · ola ·  Promotion)*
- `key R_z`:  ¦\n\n ·  —\n\n ·  {\n\n ·  :\n\n · lew · olutely · ¦\n\n ·  -\n\n  *(init: OLA ·  big ·  Mexican · (mail · Update)*
- `query S`:  unfortunately ·  currently · \n\n\n\n\n\n\n\n\n ·  increasingly · \n\n\n\n\n\n\n\n\n\n\n ·  mainly ·  Successfully · \n\n\n\n\n\n\n  *(init:  lately ·  anymore · iasco ·  today ·  moi)*
- `query S_z`: ossier · ingly · <tr · [,] · ucceeded · \n\n\n\n\n\n\n\n\n · ous · общ  *(init: iasco · ız ·  mois · been · \xading)*
- `query R`: »\n\n · MOVED ·  manoe · imony · ē · -background ·  Form ·   \n\n  *(init: Dear ·  Mane ·  Ten · losure · ales)*
- `query R_z`: >') ·   \n\n ·  β ·  {\n\n ·  Tenant · ~\n\n · MOVED ·    \n\n  *(init:  β · Dear · Submitted ·  Mane ·  tire)*

**Top keys:**

- The Biggest Stories Of The Week (August 3⟪,⟫ 201
-  Aku no Soshiki Volume 1⏎⏎⟪Part⟫-Timing
-  ¦ Endoscopic Salivary Surgery ¦ Saliv⟪ary⟫ Gland
- FRFI 211 October / November 2009⟪⏎⏎⟫Expelled
- Hadoop Common'⏎  1. Hadoop⟪ Common⟫⏎ 
- 8⏎⏎As 2018 draws to a close⟪,⟫ cybersecurity breaches
-  at Albany, SUNY⏎Site Menu ▼⟪⏎⏎⟫Crimes
-  E V E L O P M E N T⟪ +⟫ D E

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a newly created block. The second method⟦ in⟧  →  (). The first method in invoked⟪ when⟫ a  (0.44, h1)
-  to rent apartments to black people, or⟦ the⟧  →   secret for years, like the⟪ time⟫ he  (0.69, h1)
-  about who played the best; it's⟦ about⟧  →   "The award is not about⟪ who⟫ played  (0.27, h1)
-  New Jersey or New York, the mo⟦ths⟧  →   to 7 days and will⟪ produce⟫ only  (0.08, h1)
- Less Vocal)⏎  9. Stard⟦ust⟧  →    8. Hobo⟪ Brazil⟫ (  (0.19, h1)
-  Orchidaceae family. Lilies⟦ are⟧  →   several genera that are part of⟪ the⟫ vast  (0.25, h1)

#### L9 kv0 c80 (head h1) — work 0.017, rate 0.457 | cos(k, init)=0.40, cos(q, init)=0.81, cos(k, q)=+0.63

**Lens reads (trained; init in parentheses):**

- `key S`:  blog ·  Blog ·  blogs ·  HERE ·  consultant ·  Archives ·  overview ·  editor  *(init:  Notes ·  essay · -notes · 文 ·  posts)*
- `key S_z`: udos ·  Archives ·  FAQ · Blog ·  Bibli ·  Info ·  Blog ·  blog  *(init: /thread ·  commentaire ·  Notes ·  COMMENT · 글)*
- `key R`:  yourselves · pak ·  listing ·  yourself ·  :\n\n · :\n\n · :\n\n\n · APS  *(init:  above ·  below ·  yourselves · igest · /disc)*
- `key R_z`: pak ·  yourselves ·  listing ·  FULL ·  scripts ·  strap ·  Full · .keep  *(init:  below ·  above · /disc ·  discussion ·  summaries)*
- `query S`: }))\n\n · })\n\n · )))\n\n ·  ])\n\n ·  :)\n\n · ))))\n\n · }}\n\n ·  Opinion  *(init:  commentary ·  posted ·  author ·  post ·  article)*
- `query S_z`: udos · }))\n\n ·  Opinion ·  ])\n\n · !)\n\n · }}} · MARY ·  Editors  *(init: outu ·  posted · … ·  Authors ·  Commentary)*
- `query R`:  yourselves ·  printable ·  yourself ·  www ·  website ·  herein · ewith ·  blog  *(init:  herein ·  blog ·  https · ewith ·  reader)*
- `query R_z`:  printable ·  www ·  blog ·  summarized ·  please ·  website · scroll ·  scroll  *(init:  summarized ·  explained ·  https ·  blog ·  herein)*

**Top keys:**

-  its liability. Click here to read our full website⟪ disclaimer⟫.⏎⏎Calculate
-  of the mobile application.⏎⏎More information can be found⟪ at⟫⏎⏎About
- :⏎⏎Please follow me there!⏎⏎Also, my email⟪ address⟫ has changed
-  that in the context of a short (ish)⟪ blog⟫ post.
- feiffer’s text are sections added by the editor⟪ to⟫ define and
- Cite This Article⏎⏎⏎Highlight and copy the desired⟪ format⟫.⏎⏎E
-  has a challenge out to which I actually want to⟪ post⟫ a response
- age and best time to take?⏎⏎Is there a⟪ website⟫ to advise

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  their primary platform. More information about the⟦ company⟧  →  .⏎⏎More information can be found⟪ at⟫⏎⏎  (0.23, h1)
-  of this page. I've reposted⟦ it⟧  →   message at the top of this⟪ page⟫.  (0.22, h1)
-  Regulations and Compartmentalization⏎⏎Ac⟦ademic⟧  →  omedical applications.⏎⏎In the News⟪⏎⏎⟫How  (0.58, h1)
-  e.g. farmers, labourers,⟦ high⟧  →   e.g. drivers, assembly⟪ line⟫ workers  (0.13, h1)
-  to confirm this point I have to buy⟦ and⟧  →   confirm this point I have to⟪ buy⟫ and  (0.25, h1)
-  what you are describing. I'm the⟦ cof⟧  →   are describing. I'm the⟪ cof⟫ounder  (0.86, h1)

#### L9 kv0 c99 (head h1) — work 0.014, rate 0.410 | cos(k, init)=0.66, cos(q, init)=0.73, cos(k, q)=+0.39

**Lens reads (trained; init in parentheses):**

- `key S`: }))\n\n · _\n\n ·  -->\n\n · }}\n · '))\n\n · ;}\n\n · }}\n\n · "])\n\n  *(init: })\n\n\n · )]\n\n · }\n\n\n · })\n\n · '))\n\n)*
- `key S_z`: ;} · >");\n · '});\n · ...)\n\n · _outline ·  );\n\n · }}\n · .`);\n  *(init: ...)\n\n · \xa0\n · }}\n · }}\n\n · ]]\n)*
- `key R`: \xa0\xa0\xa0 · \xa0\xa0\xa0\xa0 ·    · \xa0\xa0 ·  *\n\n ·  ¦ · amble ·  \xa0  *(init: ¦$ · ¦\n\n · gs · %\n\n · ]:=)*
- `key R_z`:  *\n\n ·      ·  []\n\n ·    ·  Bd · ]\n\n · malink · *\n\n  *(init: ¦\n\n · ¦$ · %\n\n · :* · gs)*
- `query S`: })\r\n · \ufeff\n ·  ...\r\n ·  -->\n\n · )))\n\n · ~\n\n · )))))\n · })\n\n  *(init:  :)\n\n · ~\n\n · })\n\n ·  ;)\n\n · ))))\n\n)*
- `query S_z`: [:]\n ·  ...\r\n · \ufeff\n · %'\n ·  ^\n · "\'\n ·  []\n\n · ¦.\n  *(init:  []\n\n ·  ...\r\n ·  []\r\n\r\n ·  »\n\n · ==\n)*
- `query R`: \n\n · \n · ???\n\n · ?[ ·  ¦ · [S · ?: ·  \xa0 \xa0 \xa0 \xa0  *(init: \n\n · \n\n\n · \n · ?: · ???\n\n)*
- `query R_z`: ???\n\n · ?[ · [S ·  ¦ · \n\n · ?: ·  ()\n · [  *(init: \n\n · \n\n\n · \u200b\n\n · ???\n\n · %\n\n)*

**Top keys:**

-  in males.⏎⏎deca cycle results boldenone⟪⏎⏎⟫An End
-  January 19, 2013⏎⏎Filed under⟪:⟫ Shiritsu
- The sun sets behind a smokestack in Kansas City⟪.⏎⏎⟫The sun
- ⏎Male Luna Moth, Megan McCarty141⟪.jpg⟫⏎Act
-  this Issue⏎⏎⏎Page 29 of 75⏎⏎⟪2⟫ 8
-  July 7, 2020,⏎⏎Next Article⟪:⟫ Ethics in
-  at Albany, SUNY⏎Site Menu ▼⟪⏎⏎⟫Crimes
- 3776_afe945920c_b (1⟪)⏎⏎⟫I will

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you need, at what frequency.⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.35, h1)
-  Answers 9⏎⏎up vote 2⟦ down⟧  →   in advanced!!⏎⏎share¦im⟪prove⟫ this  (0.40, h1)
- , you'll find more options.⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.50, h1)
- UUU HE ROCKS DA SOCKS⟦!!!⏎⏎⟧  →  , Indian Idol!⏎⏎⏎megan⟪ said⟫...⏎⏎  (0.50, h1)
-  I took clomid :) good luck x⟦⏎⏎⟧  →   balance me out?⏎no reactions⟪⏎⏎⟫comments  (0.35, h1)
-  from the barbaric deviation of his philosophy⟦.⏎⏎⏎⟧  →  Thursday⟪,⟫ January  (0.74, h1)

### L9 kv1

#### L9 kv1 c72 (head h3) — work 0.059, rate 0.418 | cos(k, init)=0.18, cos(q, init)=0.62, cos(k, q)=-0.03

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · …the · (the · —the ·  THE · _the · ,the · THE  *(init: ()))\n\n · })\r\n\r\n · IFO ·  -*-\n · ')}\n)*
- `key S_z`: avs · —a · ’a ·  tha ·  adalah · \tthe ·  teh · .the  *(init: -the · -The ·  the · /The · .The)*
- `key R`:  following ·  slightest · oretical ·  latest · \xa0 · atr ·  newest · irs  *(init: ses ·  aforementioned ·  corresponding ·  above ·  latter)*
- `key R_z`: chemes ·  BLOCK · yang · knife · cales · &E · Avg · minecraft  *(init:  aforementioned · [:] ·  above ·  sprawling · ses)*
- `query S`:  largely ·  arguably ·  abound ·  downright ·  hopefully ·  vastly ·  lately ·  supposedly  *(init:  hefty ·  eclectic ·  topp ·  sleek ·  slated)*
- `query S_z`:  \u200b\u200b · /xhtml ·  prevail ·  arguably ·  wohl ·  envis ·  gladly ·  intact  *(init:  footh ·  Hearth ·  WON ·  ’ ·  Stellar)*
- `query R`:  [ ·  favorite ·  ' ·  features · osemite · provided ·  w · Filled  *(init:  [, · оя ·  [ ·  fi ·  OFF)*
- `query R_z`:  [ · provided ·  w ·  favorite · provide · osemite ·  ' ·  ''  *(init: оя ·  [ ·  OFF ·  Fors ·  [,)*

**Top keys:**

-  I did more and more research to figure out how⟪ the⟫ different pieces
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  have not come across a song that IS tied to⟪ the⟫ series and
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  Carey Martell, CEO of the company. "⟪The⟫ biggest problem
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  For Download⏎Last checked : 21⟦ Minutes⟧  →  ⟪Read⟫ The  (0.96, h3)
- —March 2007⏎⏎⏎Escher⟦ich⟧  →  ⟪⏎⏎⟫Volume  (0.98, h3)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.93, h2)
-  immigrants. At times the two countries have⟦ '⟧  →  ⟪Ele⟫ven  (0.82, h3)
-  weeks when their website and Apps suffered the⟦ “⟧  →  ⟪Cy⟫ber  (0.82, h3)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.91, h3)

#### L9 kv1 c74 (head h3) — work 0.032, rate 0.598 | cos(k, init)=0.23, cos(q, init)=0.44, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  videog ·  onstage ·  nostalg ·  grinned ·  cuz ·  Yup ·  innoc · -esque  *(init:  WT · _SYN · _TP ·  Zhao ·  ode)*
- `key S_z`: VertexUvs · _indx ·  bfd · Cols · _funcs · ität · _FMT · Lbl  *(init: _SYN ·  WT ·  Zhao ·  ode · YE)*
- `key R`:  all ·  that · , ·  the ·  until · etermin ·  and · ’  *(init: aster · ishi · ilst ·  (“ · /--)*
- `key R_z`:  all · , ·  that ·  Frau ·  the ·  a ·  propre ·  until  *(init: aster · “At · ilst ·  cabin · ид)*
- `query S`:  largely ·  hopefully ·  freaking ·  probably ·  arguably ·  mostly ·  burgeoning ·  somewhat  *(init:  glitch ·  vibe ·  empathy ·  weird ·  angst)*
- `query S_z`:  geared ·  angst ·  bliss ·  solidarity ·  freaking ·  probably ·  clums ·  grounding  *(init:  batch ·  glitch ·  auth ·  sigh ·  creo)*
- `query R`:  above ·  eventually ·  as ·  here ·  with ·  against ·  also ·  followed  *(init: Abr ·  based · \xa0 ·  whatever · .\n\n)*
- `query R_z`:  as ·  eventually ·  with ·  above ·  also ·  here ·  against ·  at  *(init: .\n\n · Abr ·  based ·  ensuring ·  wins)*

**Top keys:**

- ING JAVA Page 1068 1038 Java⟪TM⟫ 2
-  how that is even possible, but being a Mom⟪my⟫ does that
-  tolerant and kid friendly." Indeed, restaurant operators f⟪nd⟫ing success
-  to determine the value of a company. A val⟪uator⟫ may use
- .⏎⏎share¦improve this answer⏎⏎Both your⟪ outbound⟫ firewall/router
- The Gandhi I knew would have said that sexually assaulted⟪ females⟫ should commit
-  agree more, and rest assured, as your friends⟪'/⟫family's
-  profiles.⏎⏎I agree with Todd that many people are⟪ endorsing⟫ others in

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 1/eid1303.041085⟦.⏎⟧  →  520. doi:10.⟪320⟫1  (0.71, h3)
-  producing more than $100 billion in revenues⟦,⟧  →   supporting 204 million jobs,⟪2⟫ producing  (0.86, h3)
-  than that of their assets alone.⏎⏎A⟦ val⟧  →   of a company. A val⟪uator⟫ may  (0.87, h3)
-  and rest assured, as your friends'/⟦family⟧  →   rest assured, as your friends⟪'/⟫family  (0.85, h3)
-  migrating emails from one Imap to another⟦ I⟧  →   as migrating emails from one I⟪map⟫ to  (1.00, h3)
-  a newly created block. The second method⟦ in⟧  →  Block(). The first method in⟪ invoked⟫ when  (0.95, h3)

#### L9 kv1 c112 (head h2) — work 0.018, rate 0.661 | cos(k, init)=0.18, cos(q, init)=0.26, cos(k, q)=+0.00

**Lens reads (trained; init in parentheses):**

- `key S`:  Wow ·  stupidity · !!!! · Wow ·  videog ·  Yug ·  omnip ·  stupid  *(init:  basically ·  Basically ·  HUGE ·  hopefully · maybe)*
- `key S_z`:  Yug ·  postpon · 558 ·  videog ·  utilis · unwrap ·  Pony · Won  *(init:  aussi ·  HALF · elseif ·  lvl ·  masih)*
- `key R`: Reviewer · ...\n\n\n ·  the · (self · chet · 见 · ute · hare  *(init:  branches · branches ·  all · lica · ect)*
- `key R_z`:  the · raj ·  Frau · (self · cha · 见 · chet · UTES  *(init:  branches ·  implications · .fd ·  ramifications · branches)*
- `query S`:  abound ·  vastly ·  touted ·  resides ·  purposely ·  sizable ·  understandably ·  sightings  *(init:  basically ·  heavily ·  backend ·  bipolar ·  mostly)*
- `query S_z`:  resides ·  touted ·  outings ·  stint ·  usher ·  paints ·  suede ·  bestowed  *(init:  Basement ·  Backend ·  backend ·  delt ·  bipolar)*
- `query R`:  (“ ·  and ·  “ · pais ·  Contributor ·  These ·  Sixth ·  Pais  *(init: oops ·  extrad · oop ·  Expansion ·  Expect)*
- `query R_z`:  and · pais ·  (“ ·  These ·  or · /con ·  “ ·  Sixth  *(init: oops · .expand ·  Expanded ·  extrad ·  Expect)*

**Top keys:**

-  Probably you were under the influence of a Uranus⟪ transit⟫. When
-  the screen.⏎⏎‘Combatant No. 596⟪03⟫, please
-  those who make it and those to whom it is⟪ addressed⟫, and
- . Finally, it provides a number of measures your⟪ agency⟫ can take
-  an engaging young couple, who happen to have intellectual⟪ disabilities⟫.⏎⏎Gab
-  for more than a couple of days at a time⟪.⏎⏎⟫On average
-  chance to play⏎⏎5669463776_afe⟪945⟫920c
-  "The poor you will always have with you ...⟪ "⟫ -- Matthew

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  list of possible side-effects and cautions⟦.⟧  →   couple of days at a time⟪.⏎⏎⟫On  (0.49, h2)
- chohol, or Pauly ⏎     ⟦ Shore⟧  →  , or Pauly ⏎     ⟪ Shore⟫ movies  (0.90, h2)
- Find a Lawyer⏎⏎More Options⏎⏎Donald⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.98, h2)
- 's no logic at all. "Canadian⟦ soil⟧  →   stop using that phrase "Canadian⟪ soil⟫"  (0.94, h2)
- .⏎Academic literature review⏎  •⟦ Show⟧  →  Academic article⏎  •⟪ Show⟫ author  (0.70, h2)
-  is truly the most ridiculous thing I’ve⟦ heard⟧  →  ulous Thing I’ve He⟪ard⟫⏎⏎  (0.68, h2)

#### L9 kv1 c30 (head h2) — work 0.017, rate 0.408 | cos(k, init)=0.66, cos(q, init)=0.69, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  researchers ·  therefore ·  researcher ·  Researchers ·  whatsoever ·  basically ·  beforehand ·  participants  *(init:  influenced ·  influences ·  influence ·  association · .resolution)*
- `key S_z`: ,… ·  .......... · Behaviour ·  ................ · behavior ·                             \n · ,... · Dependencies  *(init: .resolution · affected · .picture · quarters ·  parentheses)*
- `key R`: ALAR · lus · nero · alus · § · https ·  basically · ansa  *(init: their · nero · êm ·  themselves · ).\n\n)*
- `key R_z`: ALAR ·  Phillies · .kwargs ·  basically · alus ·  Walnut ·  Salvador ·  Basically  *(init:  Gos · listen · nero · But · .\n\n)*
- `query S`:  Rach ·  SharePoint · **************************************************************** ·  recogn ·  Patricia ·  psychiatric ·  Restaurant · ................................................................  *(init: \n \n ·  aggregation ·  upholstery ·  Structure ·  attribution)*
- `query S_z`:  Rach · **************************************************************** · .attach ·                             \n ·  recogn ·  SharePoint ·  Pastor · ................................................................  *(init:  ................................ ·  Attr · ---------------- · ParameterValue ·  suffix)*
- `query R`:  impress · hud · yny · aco · ина · 有效 · gis ·  Vall  *(init: 11 · \xa0 ·  When · \n\n ·  impress)*
- `query R_z`:  impress ·  Vall · 有效 ·  Parish · hud · And ·  And · Only  *(init: 11 ·  When · When ·  impress ·  If)*

**Top keys:**

- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
-  stay balanced up there forever. Activity is not enough⟪.⏎⏎⏎⟫Is e
-  spontaneously within a period only 2-3 years⟪;⏎⏎⟫Gyn
-  (edit: I failed you, I’m sorry⟪)⏎⟫Short note
-  that attitude of yours. And that wont be fun⟪."⏎⟫I grit
-  the central means by which totalitarian regimes control their populace⟪.⏎⏎⟫To do
-  Sortie⏎⏎We are finally doing something evil-like⟪.⏎⏎⏎⟫It is
-  insight. The patient gradually progresses toward dementia and paralysis⟪.⏎⏎⟫Pell

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  her son and the young woman from developing⟦.⏎⏎⏎⟧  →   and the young woman from developing⟪.⏎⏎⏎⟫One  (0.44, h2)
-  the Truman administration's partiality towards Israel⟦.⏎⏎⟧  →   administration's partiality towards Israel⟪.⏎⏎⟫     (0.37, h2)
-  up there forever. Activity is not enough⟦.⏎⏎⏎⟧  →   the action/activity conundrum⟪.⏎⏎⏎⟫1  (0.42, h2)
-  center of the flower that holds the pollen⟦.⏎⏎⏎⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.43, h2)
-  masses at the center of our Milky Way⟦.⏎⏎⟧  →   the center of our Milky Way⟪.⏎⏎⟫St  (0.77, h2)
-  from the barbaric deviation of his philosophy⟦.⏎⏎⏎⟧  →   barbaric deviation of his philosophy⟪.⏎⏎⏎⟫an  (0.72, h2)

### L9 kv2

#### L9 kv2 c76 (head h4) — work 0.229, rate 0.473 | cos(k, init)=0.34, cos(q, init)=0.35, cos(k, q)=-0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  largely ·  mainly ·  arguably ·  supposedly ·  hefty ·  preferably ·  desperately  *(init:  databases ·  researching ·  childbirth ·  lowercase ·  Millions)*
- `key S_z`:  preferably ·  predomin ·  warmly ·  hod ·  presumably ·  hopefully ·  dope ·  ident  *(init:  PROCUREMENT · _lowercase · mongodb ·  lowercase · .ReadFile)*
- `key R`: &quot ·  &# · &# · ''\n · \x80\x99 · \x92 · `` · rod  *(init: eos · .opend ·  chim · koa · Ale)*
- `key R_z`: 4 · Inspectable ·  &# · &quot · &# · arkin · \x92 ·  DS  *(init: Ale · eos · /x · .opend ·  *_)*
- `query S`:  arguably ·  abound ·  largely ·  understandably ·  ostensibly ·  downright ·  mainly ·  questionable  *(init:  freaking ·  priceless ·  mainstream ·  purely ·  scary)*
- `query S_z`:  arguably ·  abound ·  admittedly ·  ostensibly ·  Ironically ·  dearly ·  decidedly ·  \u200b\u200b  *(init: original ·  priceless ·  amongst ·  notorious · temporary)*
- `query R`:  that ·  at ·  research ·  benef ·  ba · enable · , ·  favorite  *(init:  real ·  crime ·  Real ·  offender ·  things)*
- `query R_z`:  that ·  at ·  ba ·  benef · enable · , ·  freshly ·  directly  *(init:  real ·  offender ·  IND ·  Real ·  Hills)*

**Top keys:**

-  TV console hack⏎⏎⏎⏎  • IKEA LACK⟪ TV⟫ unit.
-  vintage-era hockey. What-the-#@!%⟪#⟫ is prime
- 14 May 1948, American President Truman extended⟪ recognition⟫ to the
-  each section of the article. I definitely do think⟪ solar⟫ energy and
-  6 18 Next⏎"yep news⟪ tower⟫. but
- : Haag and Sons⏎⏎Making a living off⟪ of⟫ fishing seems
- LinkedIn's Endorsements feature, a way to⟪ recommend⟫ connections'
- -productive cough. Attention to lifestyle factors such as⟪ stress⟫, posture

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Lee⏎⏎I’ve reviewed themes for N⟦AR⟧  →  ⟪K⟫ur  (0.95, h4)
- artmentalization⏎⏎Academic article⏎⟦ ⟧  →  ⟪•⟫ E  (0.86, h4)
- Switch Lights⏎⏎The lights are on⏎⏎⟦What⟧  →  ⟪The⟫ Biggest  (0.97, h4)
- stack in Kansas City.⏎Photo: Charlie⟦ R⟧  →  ⟪New⟫ Research  (0.98, h4)
-  wheel 1⏎⏎Samatha (P⟦ā⟧  →  ⟪Psych⟫ology  (0.78, h4)
-  (2004)⏎⏎by Ronald W.⟦ Gl⟧  →  ⟪201⟫5  (0.98, h4)

#### L9 kv2 c102 (head h5) — work 0.128, rate 0.490 | cos(k, init)=0.31, cos(q, init)=0.64, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  Bam ·  Fake ·  sparkle ·  Goth ·  Mystic ·  jewish ·  shitty ·  Haley  *(init:  portrays ·  beautifully ·  freaking ·  abound ·  portraying)*
- `key S_z`:  THROW · bah · 653 ·  Mystic · _Static · rray · 934 · Throws  *(init:  Bolivia ·  behaves ·  behaving ·  Vogue ·  vida)*
- `key R`: ’s ·  of ·  or · -free · /ex · /m · /v · hood  *(init: 话 · etti · ).__ · loff · ând)*
- `key R_z`:  of · /m · -A · /v · -free · /ex · elli · -m  *(init: 话 · cação ·  Bru · etti · loff)*
- `query S`:  freaking ·  hugely ·  merely ·  almost ·  purely ·  very ·  fucking ·  truly  *(init:  pretty ·  portraying ·  very ·  physical ·  visual)*
- `query S_z`:  freaking ·  teh ·  of ·  fucking · 稍 · \tthe ·  almost ·  sheer  *(init: visual ·  portraying ·  Produ ·  buoy · (media)*
- `query R`: \xa0 ·  happy ·  flex ·  [ ·  completely ·  ba ·  totally ·  formal  *(init: \xa0 · ota · \xa0\n ·  comps ·  At)*
- `query R_z`:  flex ·  completely · =o ·  totally ·  happy ·  literally ·  Completely ·  purely  *(init:  At ·  __ ·  und ·  Und · \xa0)*

**Top keys:**

-  office furniture section, I found this adjustable A-⟪Frame⟫ leg set
- !%# is primeau, colton or⟪r⟫, ex
-  I know. Everyone is living together at Fraser's⟪ Ridge⟫. Jamie
- Ice cream cone cupcakes were a huge hit!⏎⏎Had⟪ley⟫ had a
-  have a reading program and a Meathead of the⟪ Game⟫ award that
-  Can TSN once and for all retire the Making⟪ Boys⟫ Into Men
- ode throughput impacted becuase of global FSNames⟪ystem⟫ lock⏎⏎⏎⏎
- enia – copper excess⏎Histadelia Pyrol⟪uria⟫⏎Wilson

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  clear that a woman had anointed Jesus⟦ with⟧  →  ⟪Thursday⟫,  (0.84, h4)
- og on the social behavior of squirrel monkeys⟦ with⟧  →  ⟪Gain⟫ up  (0.90, h4)
-  but remember a powerful is known than not⟦ at⟧  →  ⟪G⟫yn  (0.88, h4)
-  Intake Calculators.⏎⏎The Australian Food⟦ and⟧  →  ⟪Learn⟫ About  (0.83, h4)
-  shouldn't take you long: Skylanders⟦:⟧  →  ⟪The⟫ Biggest  (0.75, h4)
-  to analyze? Tick, compressed, bid⟦/⟧  →  ⟪Take⟫ the  (0.57, h4)

#### L9 kv2 c18 (head h4) — work 0.092, rate 0.472 | cos(k, init)=0.49, cos(q, init)=0.58, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  tonight ·  nowadays ·  throughout ·  onwards ·  soon ·  lately ·  squarely ·  largely  *(init:  throughout ·  gripping ·  along ·  rewarding ·  inspiring)*
- `key S_z`:  vein ·  veins ·  alone ·  onwards · iscing ·  inside ·  upwards · gement  *(init: ighting · ielding · -growing ·  gripping · igrate)*
- `key R`: wards ·  either · eto · WARDS · inning · Wh ·  the · thed  *(init: gether ·  the ·  either · /from · /at)*
- `key R_z`: inning ·  either · wards · WARDS · Wh ·  the · SCI · eto  *(init:  the · gether · Slow · .tool ·  multiple)*
- `query S`:  tonight ·  openly ·  listening ·  window ·  tubing ·  listened ·  listens ·  listen  *(init:  contribution ·  responding ·  contributions ·  attachment ·  supplementation)*
- `query S_z`:  veins ·  travelled ·  lounge ·  soaking ·  tonight ·  solitude ·  window ·  listens  *(init:  attachment ·  contribution ·  contraction ·  contributions ·  bindings)*
- `query R`:  of ·  onto ·  into ·  on ·  by ·  against ·  over ·  from  *(init:  from ·  on ·  against ·  of ·  into)*
- `query R_z`:  of ·  on ·  by ·  into ·  to ·  onto ·  against ·  over  *(init:  from ·  on ·  of ·  against ·  towards)*

**Top keys:**

- pees)?⏎⏎⏎⏎⏎⏎A shopkeeper purchased 415 kg⟪.⟫ of price
-  you should interpret the message you are about to send⟪ out⟫ well and
-  passing by the crowds of students soliciting new members⟪ into⟫ their clubs
-  Catch: Haag and Sons⏎⏎Making a living⟪ off⟫ of fishing
- )⏎⏎Jim Fisher⏎⏎HOUSTON -- Recent acquisitions⟪ between⟫ major players
- ya Claire, I am by no means well trained⟪ up⟫ on this
-  I have not come across a song that IS tied⟪ to⟫ the series
-  My proposal is to have a lock for each one⟪ of⟫ these data

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  review by Maier et al provides a⟦ window⟧  →  ⟪Gain⟫ up  (0.87, h4)
-  and control of proteostasis⏎⏎Each⟦ cell⟧  →  ⟪•⟫ E  (0.92, h4)
-  have not come across a song that IS⟦ tied⟧  →  ⟪K⟫ur  (0.85, h4)
-  become unemployed.Farmers may face lower⟦ sales⟧  →  ⟪﻿⟫Us  (0.85, h4)
- inae.[1] It has a⟦ wings⟧  →  ⟪Act⟫ias  (0.94, h4)
- 11⏎⏎    So far, the weakest⟦ book⟧  →  ⟪Read⟫ The  (0.86, h4)

#### L9 kv2 c72 (head h4) — work 0.030, rate 0.485 | cos(k, init)=0.17, cos(q, init)=0.50, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  currently ·  this ·  instead ·  today · .bootstrapcdn ·  these ·  what ·  checkout  *(init: NO · Ot ·  NO · INO ·  ot)*
- `key S_z`: _connections · ) · 首页 · >] ·  checkout · ] · ++) ·  \xa0 \xa0 \xa0 \xa0  *(init:  cort · ox ·  ot ·  pont · Bits)*
- `key R`:  Staples · WARDS ·    \n · 。「 · \tan · _por · ewing · ewidth  *(init:  nonetheless · oke ·  wife ·  instead ·  const)*
- `key R_z`:  Staples · 。「 · \tan ·  Indexed ·  Backpack ·  Polymer ·  Hawks · WARDS  *(init:  nonetheless ·  wife · oke · 410 ·  nevertheless)*
- `query S`: """\r\n\r\n · """\n\n · ?\n\n\n\n\n\n · SendMessage · */\n\n · """\n ·  */\n\n · )]\n\n  *(init: unn · Nut · Sin ·  Sud ·  Sin)*
- `query S_z`: INATION · Introduction · ############################################################ · ------------------------------------------------ · letion · .readLine · pciones · SendMessage  *(init: Nut · ns ·  Sud ·  nut ·  Mond)*
- `query R`: UTES · ' · aal ·  Redistributions · inode · in · "", ·  Tig  *(init: in · emer · emat · r ·  clearer)*
- `query R_z`: ' · UTES · in · aal ·  spinner ·  Tig ·  Redistributions · "",  *(init: in · r · emat · emer ·  Owl)*

**Top keys:**

-  see Ben's responses called out in each section⟪ of⟫ the article
-  through M&A and new-builds--will occur⟪ in⟫ the coming
-  to the new state. This act marked the beginning⟪ of⟫ a relationship
- /150, two of the more advanced metrics used⟪ for⟫ analyzing field
-  On 14 August, it concluded a secret deal⟪ with⟫ Colombian President
-  summer is winding down, and the first big releases⟪ of⟫ of the
-  escape were first considered in the 18th century⟪ by⟫ John Mich
-  Concepts Paper Sonora, Mexico was the ideal location⟪ for⟫ Guillermo

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . Have you ever been to brunch at⟦ the⟧  →   Church and then heading to the⟪ Blue⟫ Moose  (0.44, h4)
- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.62, h4)
-  the army by the Governor and Roger is⟦ with⟧  →  ⟪Read⟫ The  (0.65, h4)
-  otherwise hot and humid hell, or wet⟦ and⟧  →   anomaly in our otherwise hot and⟪ humid⟫ hell  (0.52, h4)
-  clear that a woman had anointed Jesus⟦ with⟧  →  ⟪Thursday⟫,  (0.84, h4)
-  researchers from the London School of Hygiene⟦ &⟧  →  ⟪New⟫ Research  (0.62, h4)

### L9 kv3

#### L9 kv3 c35 (head h7) — work 0.093, rate 0.451 | cos(k, init)=0.39, cos(q, init)=0.74, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`: :The · …the · \tthe ·  teh ·  mastur ·  theoret ·  Switzerland ·  Jah  *(init: ()))\n\n · )]\n\n · })\r\n\r\n · ]))\r\n · '))\n\n)*
- `key S_z`:  mastur ·  Jah · ~~~~~~~~~~~~~~~~ ·  WHATSOEVER ·  ''\r\n ·  Zah ·  Satoshi ·  Garten  *(init: :The · .The · -the · The · the)*
- `key R`:  following · oretical ·  aforementioned · oria · ortal · atri ·  likes · snippet  *(init: ses ·  aforementioned ·  following · oretical ·  latter)*
- `key R_z`:  Kent · ortal · snippet ·  depicted ·  CAP · ¦( ·  Cooper ·  concluding  *(init:  aforementioned · ses · oretical ·  following ·  easiest)*
- `query S`:  freaking ·  hopefully ·  squarely ·  arguably ·  largely ·  hugely ·  understandably ·  abound  *(init:  eclectic ·  Zika ·  glamorous ·  vastly ·  flagship)*
- `query S_z`:  \u200b\u200b ·  freaking ·  squarely ·  Ironically ·  eer ·  hopefully ·  thwart ·  hugely  *(init:  langue ·  splice ·  Zika ·  helicopt ·  draped)*
- `query R`:  live ·  using · obar ·  a · _live ·  open · /w ·  utilizing  *(init:  co ·  either ·  '${ ·  automatically ·  over)*
- `query R_z`:  using · /w · _live ·  a ·  live · _str ·  Zh · IV  *(init:  automatically ·  using · Over ·  either ·  Over)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  Carey Martell, CEO of the company. "⟪The⟫ biggest problem
-  or determine whether a buyer’s offer is reasonable.⏎⏎⟪The⟫ process can
-  save his career. Almost any player that comes to⟪ the⟫ Bluehole

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to a Server there in order to create⟦/change⟧  →  ⟪Take⟫ the  (0.96, h7)
- .⏎⏎3) "No one can see⟦ the⟧  →  ⟪Thursday⟫,  (0.73, h7)
- ด are a sudden surprise to find out⟦ you⟧  →  ⟪Have⟫ you  (0.91, h7)
- 2. HADOOP-1269⟦⏎⏎⟧  →  ⟪Uploaded⟫ image  (0.92, h7)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.89, h7)
-  a security flaw in Facebook’s “View⟦ As⟧  →  ⟪Cy⟫ber  (0.81, h7)

#### L9 kv3 c56 (head h7) — work 0.017, rate 0.456 | cos(k, init)=0.35, cos(q, init)=0.70, cos(k, q)=+0.50

**Lens reads (trained; init in parentheses):**

- `key S`:  HERE · \n\n\n\n\n\n\n\n\n ·  blogs ·  Blog ·  blog ·  journalism ·  reader · HERE  *(init: """\r\n\r\n · /\n\n\n · "}\n\n · ')\r\n\r\n · )]\n\n)*
- `key S_z`: .nz · _border · .Android · HERE · #endif · Reader · umblr · inbox  *(init: ?v · ## · :- ·  ]. · ingroup)*
- `key R`:  Online · urf ·  warmly ·  browser · Online ·  ONLINE · online ·  online  *(init: tes ·  Patreon · esson · imit · rade)*
- `key R_z`:  Online ·  warmly · immune ·  Emerson · \tnet ·  browser ·  perso · IMITER  *(init:  Patreon · tes ·  passionately ·  reproduction ·  gladly)*
- `query S`: _border · READING ·  reading · _style ·  navbar ·  internet · 279 ·  webpage  *(init:  post ·  Blog ·  article ·  blog ·  lately)*
- `query S_z`: _border · _style · ADING · uish ·  navbar · READING · -widget ·  BORDER  *(init: _POST ·  subscribe ·  artikel · .getElementById ·  post)*
- `query R`: -Requested ·  net ·  visitor ·  reader · -net ·  reception ·  Forums · änder  *(init:  coment ·  blog · forums ·  bookmark · oli)*
- `query R_z`: -Requested ·  net ·  visitor · -net ·  slee ·  Forums ·  reception · .cur  *(init:  coment ·  blog · forums · oli ·  Blog)*

**Top keys:**

- share¦improve this answer⏎I upv⟪oted⟫ this answer
- . The Test is 1hr duration.⏎Start⟪ Test⟫⏎⏎  
-  a legal issue and/or a location⏎⏎Find a⟪ Lawyer⟫⏎⏎More
-  street language, comes up every now and then in⟪ forums⟫.⏎⏎I
-  at Albany, SUNY⏎Site Menu ▼⟪⏎⏎⟫Crimes
-  : 21 Minutes ago!⏎⏎The Fiery Cross⟪ Reviews⟫⏎⏎ 
- cherichia coli Cluster Evaluation⏎⏎Cite This⟪ Article⟫⏎⏎⏎Highlight
- : Ethics in Communication⏎⏎Back to: Business Management⟪⏎⏎⟫One’s

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , at what frequency.⏎⏎share¦im⟦prove⟧  →  Other suggestions?⏎⏎share¦im⟪prove⟫ this  (0.36, h6)
-  I took clomid :) good luck x⟦⏎⏎⟧  →  no reactions⏎⏎comments (7⟪)⏎⏎⟫   (0.25, h6)
-  if it was a production server.)⏎⏎share⟦¦⟧  →   this question⏎⏎9 Answers ⟪9⟫⏎⏎  (0.18, h6)
- *You must have javascript enabled on your⟦ internet⟧  →   must have javascript enabled on your⟪ internet⟫ browser  (0.83, h7)
- , you'll find more options.⏎⏎share⟦¦⟧  →  improve this question⏎⏎2⟪ Answers⟫   (0.21, h6)
-  thank you, Indian Idol!⏎⏎⏎megan⟦ said⟧  →  , Indian Idol!⏎⏎⏎megan⟪ said⟫...⏎⏎  (0.19, h6)

#### L9 kv3 c96 (head h7) — work 0.016, rate 0.428 | cos(k, init)=0.31, cos(q, init)=0.31, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`:  basically ·  probably ·  obviously ·  Probably · Probably ·  hopefully ·  almost ·  actually  *(init:  sightings ·  lucky ·  luck ·  tourist ·  Winners)*
- `key S_z`: Even ·  Even · .How · even ·  even · But ·  But ·  EVEN  *(init:  Winners ·  Miss ·  luck ·  Luck ·  lucky)*
- `key R`: IMIT ·  ** · rox · imit · za · dent · ild · ph  *(init:  transported · al · imag ·  reunited ·  matching)*
- `key R_z`: IMIT · rox · imit · za · ど · ropsych · ITAL · ñas  *(init:  matching ·  transported ·  reunited ·  shortfall · imag)*
- `query S`:  hopefully ·  perhaps ·  sheer ·  probably · perhaps ·  downright ·  startling ·  glamour  *(init:  moon ·  palm ·  Sahara ·  pix ·  doll)*
- `query S_z`:  glamour ·  sheer ·  dare ·  perhaps ·  patter ·  \u200b\u200b ·  evenings ·  anyway  *(init:  palm ·  Sahara · pix ·  Tess ·  scent)*
- `query R`:  alta ·  randomly ·  accident ·  low · ard ·  dry · dde ·  lower  *(init: irl ·  natural ·  eyed ·  coincidence ·  transporting)*
- `query R_z`:  alta ·  low · dde ·  lower ·  dry ·  accident ·  randomly · Aus  *(init:  Ballard ·  geometric ·  eyed ·  hoax ·  goose)*

**Top keys:**

-  central means by which totalitarian regimes control their populace.⏎⏎⟪To⟫ do this
-  posture, and exercise may help to prevent headaches.⏎⟪It⟫ usually occurs
-  manufacturing approach could sell similar products at lower prices.⏎⏎⟪In⟫ addition,
- 2008⏎⏎Kid Taylor is Hall on wheels...⏎⏎⟪It⟫'s almost
-  another wake up call to do something about it.⏎⏎⟪We⟫ expect the
- Sisterhood of the World Bloggers Award⏎⏎⟪I⟫ was recently
- 6_afe945920c_b (1)⏎⏎⟪I⟫ will find
-  power isn't as simple as you might think.⏎⏎⟪Because⟫ I know

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  are a sudden surprise to find out you⟦ are⟧  →  ⟪Have⟫ you  (0.79, h7)
- Finally party time arrived! And let me⟦ just⟧  →   party time arrived! And let⟪ me⟫ just  (0.29, h7)
-  left hemisphere is often the dominant structure and⟦ controls⟧  →  ⟪Brain⟫ Injury  (0.71, h7)
-  a security flaw in Facebook’s “View⟦ As⟧  →  ⟪Cy⟫ber  (0.81, h7)
- ments feature, a way to recommend connections⟦'⟧  →  ⟪Not⟫ So  (0.81, h7)
- ability: namenode throughput impacted be⟦cu⟧  →   namenode throughput impacted be⟪cu⟫ase  (0.82, h7)

#### L9 kv3 c86 (head h7) — work 0.016, rate 0.386 | cos(k, init)=0.73, cos(q, init)=0.83, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`:  towering ·  sculpture ·  blades ·  photographs ·  helmet ·  glass ·  tube ·  jackets  *(init:  shield ·  sculpture ·  jackets ·  chair ·  furniture)*
- `key S_z`:  Boxes · .rectangle · uckles · .Bitmap ·  Helmet ·  helmet ·  Pad ·  marble  *(init:  windshield ·  chairs ·  Rug ·  Boxes ·  bbox)*
- `key R`:  worn · -mounted ·  Mounted ·  layout ·  images ·  mounted · iture ·  interiors  *(init: -mounted ·  worn ·  erected · -paper ·  size)*
- `key R_z`: -mounted ·  worn ·  Mounted ·  mounted ·  inspection ·  absorb ·  layout · mounted  *(init: -mounted ·  worn ·  enclosing · -paper ·  layout)*
- `query S`:  visually ·  iconic · .layer ·  fetish ·  aesthetic ·  museum ·  photographs ·  architectural  *(init:  photographs · .layer ·  visually · (image ·  physical)*
- `query S_z`: .layer · addWidget · 像 · /photos · .addWidget ·  fetish ·  visually · (\\'  *(init: .layer · images · .box · (rect · <object)*
- `query R`:  physical ·  physically · physical ·  Physical ·  devices ·  towers ·  equipment ·  visually  *(init:  physical ·  Physical · physical ·  physically ·  towers)*
- `query R_z`:  physical ·  physically ·  devices ·  upright ·  naked ·  wooden ·  towers ·  equipment  *(init:  physical ·  Physical ·  physically · physical · Physical)*

**Top keys:**

-  alertness.⏎⏎Fortunately the brain is protected by our⟪ skull⟫ or cr
-  call. You notify the police.⏎⏎Your children’s⟪ bicycles⟫ are stolen
-  on the duct and stones by using a thin,⟪ rod⟫-like optical
-  possible desktops, if they could have very long⟪ legs⟫ underneath.⏎⏎
-  fountain in there too (that's why her tut⟪u⟫'s all
- ilies grow from fleshy bulbs comprised of overlapping⟪ scales⟫, and
-  up Your Roofs?⏎⏎At the point when your⟪ rooftop⟫ is so
-  They have about thirty 50-foot hook-and-line⟪ boats⟫ that go

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , it can be thrust into these b⟦ony⟧  →   contains ribbing and bony⟪ structures⟫.  (0.42, h7)
-  (that's why her tutu's⟦ all⟧  →   (that's why her tut⟪u⟫'s  (0.51, h7)
-  those skates with that Leaf Logo enc⟦r⟧  →  ates with that Leaf Logo enc⟪r⟫usted  (0.96, h7)
- ilies.⏎⏎⏎    Lily flowers may be bowl⟦,⟧  →  .⏎⏎⏎    Lily flowers may be⟪ bowl⟫,  (0.75, h7)
-  theft to the police.⏎⏎Your car window⟦ is⟧  →   to the police.⏎⏎Your car⟪ window⟫ is  (0.76, h7)
-  each instar, a small amount of⟦ silk⟧  →  ar, a small amount of⟪ silk⟫ is  (0.87, h7)

### L9 kv4

#### L9 kv4 c41 (head h8) — work 0.126, rate 0.419 | cos(k, init)=0.16, cos(q, init)=0.67, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`: …the · \tthe ·  The · The ·  THE · nThe ·  major ·  Ironically  *(init: """\r\n\r\n · ()))\n\n · """\n\n · }"\n\n · """\n\n\n)*
- `key S_z`:  Valent ·  Micha ·  Kaiser · EMY · .manager ·  Zah · _CTX ·  vår  *(init: _rwlock · .generated · _literal · Balancer · .getHost)*
- `key R`: oretical ·  most ·  following ·  slightest ·  same ·  likes ·  latest ·  highest  *(init: %d ·  #@ · IOS · ients · ى)*
- `key R_z`:  most ·  Academy ·  yo ·  fastest ·  highest ·  mere · chains · =y  *(init: %d ·  #@ · %H · IOS ·  IOS)*
- `query S`:  vastly ·  abound ·  looming ·  squarely ·  angst ·  sparkle ·  freaking ·  moot  *(init:  angst ·  freaking ·  vastly ·  impass ·  kinda)*
- `query S_z`:  moot ·  thwart ·  shimmer ·  stif ·  angst ·  vastly ·  wohl ·  pertaining  *(init:  impass ·  angst ·  lust ·  Sevent ·  incest)*
- `query R`:  humans ·  on ·  Ba ·  directly ·  entirely ·  human ·  Prop ·  a  *(init:  Vis ·  simply ·  Gabri ·  either ·  your)*
- `query R_z`:  Ba ·  directly ·  entirely ·  on ·  Prop ·  purely ·  a ·  Jan  *(init:  Vis ·  Gabri ·  completely ·  purely ·  simply)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  works. It's what we're used to."⏎⏎⟪The⟫ Martell
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  save his career. Almost any player that comes to⟪ the⟫ Bluehole
-  See map.⏎⏎Life cycle[edit]⏎⏎Based on⟪ the⟫ climate in

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Professor, updated September 29, ⟦201⟧  →  ⟪Communication⟫ and  (0.93, h9)
- , 2013) - News -⏎⟦Switch⟧  →  ⟪The⟫ Biggest  (0.96, h9)
- ⏎  • Visitor Address⏎    Th⟦orm⟧  →  ⟪•⟫ E  (0.87, h9)
-  January 19, 2013⏎⏎⟦Filed⟧  →  ⟪K⟫ur  (0.91, h8)
- 5669463776_afe945920⟦c⟧  →  ⟪Say⟫ it  (0.91, h8)
-  Portland, OR⏎⏎Center for Problem-O⟦rient⟧  →  ⟪201⟫5  (0.89, h9)

#### L9 kv4 c17 (head h9) — work 0.042, rate 0.461 | cos(k, init)=0.20, cos(q, init)=0.67, cos(k, q)=-0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  Fetish ·  glamorous ·  fetish ·  evangelical ·  fascist ·  deportation ·  brawl ·  republican  *(init:  compatibility ·  speculate ·  discriminatory ·  compatible ·  benefiting)*
- `key S_z`:  republican ·  Lafayette ·  Fetish ·  deportation ·  Cumberland ·  fetish ·  fascist ·  bribery  *(init:  compatibility · combat ·  compatible ·  segregation ·  cavity)*
- `key R`:  and · /re · /tr · /j · /ex · /pr ·  or · /sp  *(init: /ref ·  (__ · edo · ary · ypes)*
- `key R_z`: /tr · /pr · /j · /re · /s · /p · /m · /sp  *(init: Jennifer ·  (__ · ary · /reference · /ref)*
- `query S`:  hopefully ·  hugely ·  easily ·  somehow ·  freaking ·  largely ·  sadly ·  blindly  *(init:  successfully ·  major · major ·  fully · Fully)*
- `query S_z`:  of ·  bele ·  kunne ·  blindly ·  Daily ·  weekly ·  simply ·  easily  *(init: Fully ·  successfully ·  Successfully ·  Fully · major)*
- `query R`: unker ·  Benson ·  therap ·  inter ·  Honor · orne ·  " ·  cons  *(init: oret ·  research · \xa0 ·  DIY ·  therap)*
- `query R_z`:  Benson ·  Honor ·  knock ·  therap ·  inter ·  absolutely · unker ·  Thr  *(init: oret ·  research ·  DIY ·  therap ·  representa)*

**Top keys:**

-  like translation of new proteins, chaperone-mediated⟪ folding⟫, post
- From here Huxley discusses how intentional and continual⟪ distraction⟫ and the
-  ×⏎⏎In technical analysis, we may use con⟪fluence⟫ of direction
- . Trevoy's inspiration comes from the importance of⟪ branding⟫ and culture
- .⏎⏎Equipped with this data, the scientists ran⟪ simulated⟫ scenarios to
-  worth?⏎⏎Five things business owners need to know about⟪ valuation⟫⏎⏎Read
- : Gupta et al. raise important issues regarding molecular⟪ profiling⟫ as an
-  structures causing injury.⏎⏎Types of head injuries:⏎⏎Cont⟪usion⟫ or Conc

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , hence the similar title.smoke⏎⏎⟦Pred⟧  →  Pred⟪ator⟫ of  (0.82, h9)
-  members expect are called “conventions”.⟦ Con⟧  →   members expect are called “con⟪ventions⟫”.  (0.77, h9)
-  already. In fact... Your existence is⟦ a⟧  →  . And there's always a⟪ loophole⟫ out  (0.63, h9)
- uxley discusses how intentional and continual distraction⟦ and⟧  →  ley discusses how intentional and continual⟪ distraction⟫ and  (0.91, h8)
-  really wanted in a standing desk is some⟦ cub⟧  →   Cost: $140⏎⏎C⟪ubby⟫ inspiration  (0.95, h9)
-  represent.⏎⏎The people who cry, “⟦Def⟧  →  Why “Def⟪und⟫ the  (0.88, h9)

#### L9 kv4 c34 (head h8) — work 0.034, rate 0.452 | cos(k, init)=0.17, cos(q, init)=0.52, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`:  largely ·  chiefly ·  mainly ·  hopefully ·  thus · perhaps ·  radically ·  keen  *(init:  neutron ·  notification · (question · checkpoint · _checkpoint)*
- `key S_z`: ód · +\\ · nad · 034 · HX · unda · phot ·  fie  *(init:  neutron · (question ·  Notify · _checkpoint · ZX)*
- `key R`: \n \n · &quot · ...\n\n\n ·  reversal ·  &# · idget ·  Array ·  inex  *(init: ErrorException · one · agnet · akan · _fmt)*
- `key R_z`: \n \n · eg · &quot ·  Array ·  ¦\n\n · ayed ·  rew ·  reversal  *(init:  Ancient · .ONE · _fmt ·  rawData ·  nuclei)*
- `query S`: """\r\n\r\n · })\r\n\r\n · ())\r\n\r\n · })\n\n\n · '''\r\n · ')\r\n\r\n · '\r\n\r\n · ))\r\n\r\n  *(init:  llam ·  jwt ·  Coron · Kenn ·  Trump)*
- `query S_z`: """\r\n\r\n · '''\r\n · ('+ · ())\r\n\r\n · :") · ("+ · })\r\n\r\n · :])\n  *(init:  llam ·  ICMP ·  Gamb · Kenn ·  Rpc)*
- `query R`: Born ·  bun ·  ::= · LEASE ·  Born ·  ¦\n · ustin · etimes  *(init: ear ·  hostage · oure ·  surre ·  {...)*
- `query R_z`: Born ·  bun · -ren · etimes ·  Norm ·  ¦\n ·  Born · LEASE  *(init:  hostage · ear ·  cris · Fixture · .decoder)*

**Top keys:**

-  for Problem-Oriented Policing⏎⏎Powerd⟪ by⟫ University at
-  factors such as stress, posture, and exercise may⟪ help⟫ to prevent
-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
- ⏎⏎The sun sets behind a smokestack in Kansas⟪ City⟫.⏎⏎The
- 2011⏎⏎Black Hole⏎⏎A black hole is⟪ a⟫ region of
-  Moth⏎Male Luna Moth, Megan McC⟪arty⟫141.jpg
- )⏎⏎I will find a way⏎To get to⟪ you⟫ some day
-  often <<⏎⏎Shiritsu Ebisu Chuug⟪aku⟫ – Go

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  100mg as less didn't work⟦ so⟧  →   I had my dd on cl⟪omid⟫   (0.19, h8)
- 't know how I did that. haha⟦ So⟧  →   how I did that. haha⟪ So⟫ I  (0.07, h8)
-  and in the case of the Sanskrit⟦,⟧  →  , the first syllable,⟪ sh⟫i  (0.31, h8)
- , a further withdrawal headache develops, and⟦ so⟧  →   further withdrawal headache develops, and⟪ so⟫ on  (0.31, h8)
-  Call of Duty is a perennial beast,⟦ and⟧  →   in North America and Europe.⟪ Call⟫ of  (0.37, h8)
-  didn't ENJOY it, but⟦ he⟧  →  , pleaded that he⏎    ⟪ enjoyed⟫ LET  (0.29, h8)

#### L9 kv4 c5 (head h8) — work 0.026, rate 0.436 | cos(k, init)=0.41, cos(q, init)=0.27, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  🙂 ·  })),\n ·  '-', ·  :) ·  :-) · :, · __), ·  :,  *(init:  characteristics ·                            ·  ---------------------------------------------------------------- · ---------------------------- · _characters)*
- `key S_z`:  :, ·  '-', · :, · [:,:, ·                                                                                             ·  ?', · __), · ,:,  *(init: _highlight · .assertThat ·                                 \n · _characters ·  hyperlink)*
- `key R`:   \n  \n · © · éré · ← ·  Zuk · \xa0\xa0 · \u200b\n\n · ¹  *(init: Fly · amburger · _mon · amel · %n)*
- `key R_z`:  Zuk · éré · © · ité ·   \n  \n ·  clap · \u200b\n\n · NES  *(init: ]> · Fly · amburger · _mon ·  Cedar)*
- `query S`:  prank ·  squarely ·  angst ·  strangely ·  rampant ·  onslaught ·  abound ·  prick  *(init:  mesmer ·  glamour ·  voyeur ·  radically ·  heartfelt)*
- `query S_z`:  prank ·  Phill ·  prick ·  counterparts ·  hostel ·  nostalg ·  hostage ·  Companion  *(init:  grac ·  Roth ·  corres ·  rooft ·  juxtap)*
- `query R`: comments ·  simultaneously ·  Venue ·  actively ·  ATT ·  equally ·  Att ·  appropriately  *(init: \xa0 ·  >\n\n · .\n\n ·  featured ·  .)*
- `query R_z`:  simultaneously · comments ·  Venue ·  ATT ·  actively ·  appropriately ·  equally ·  Att  *(init: . · .\n\n ·  >\n\n · .\n ·  .)*

**Top keys:**

- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
- , they would continue to prioritize cybersecurity and data privacy⟪.⏎⏎⟫Looking back
-  favorite videos, then share those videos with their friends⟪.⏎⏎⟫"It's
- ash injury) without direct external trauma to the head⟪.⟫ Many brain
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
- iyaku no Cinderella” by a long shot⟪.⏎⏎⟫2.
-  symptoms of stones, will vary from individual to individual⟪.⏎⏎⟫The block
-  just how can we predict what exactly is inherently unpredictable⟪?⏎⏎⟫Often times

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Any advice? Would soy balance me out⟦?⏎⟧  →  ⟪S⟫oya  (0.67, h8)
-  trained in methods of law enforcement and crime⟦ prevention⟧  →  ⟪Why⟫ “  (0.60, h8)
- ,' settling their differences as friends and allies⟦.⏎⏎⟧  →  .⏎⏎⏎  • United States⏎⏎⏎⟪   ⟫ Eleven  (0.30, h8)
-  I definitely do think solar energy and tiny⟦ houses⟧  →  ⟪Note⟫ from  (0.78, h8)
-  Yes, it is the train wreck that⟦ happens⟧  →  ⟪Sunday⟫,  (0.78, h8)
-  LinkedIn's Endorsements⏎⏎David Berk⟦owitz⟧  →  ⟪Not⟫ So  (0.85, h8)

### L9 kv5

#### L9 kv5 c46 (head h10) — work 0.176, rate 0.442 | cos(k, init)=0.30, cos(q, init)=0.80, cos(k, q)=-0.03

**Lens reads (trained; init in parentheses):**

- `key S`: :The · nThe · The · THE · …the · .The · -The ·  The  *(init: ()))\n\n · .The · })\r\n\r\n · .\n\n\n\n\n\n\n\n\n\n\n\n · """\r\n\r\n)*
- `key S_z`:  Fuse · ===========\n ·  ''\r\n ·  iar ·  Rah ·  Nach · tbody · .MAIN  *(init: .The · -the · :The · The · -The)*
- `key R`:  following ·  slightest ·  outset · —he · ¦( · Kit · kit · ational  *(init:  aforementioned · oretical ·  slightest ·  following ·  same)*
- `key R_z`: Kit ·  outset ·  Kent · ¦( · (Float · —is ·  BEN · kit  *(init:  aforementioned · oretical · oret ·  following ·  same)*
- `query S`:  freaking ·  hopefully ·  arguably ·  abound ·  supposedly ·  understandably ·  squarely ·  somehow  *(init:  freaking ·  oasis ·  shimmer ·  eclectic ·  sightings)*
- `query S_z`:  freaking ·  abound ·  supposedly ·  arguably ·  hopefully ·  whim ·  \u200b\u200b ·  squarely  *(init:  нуж ·  langue ·  defiant ·  oasis ·  tantal)*
- `query R`:  at ·  over ·  using ·  a ·  research ·  unofficial ·  favorite ·  Florida  *(init:  co · ija ·  a ·  '${ ·  Spot)*
- `query R_z`:  Florida ·  at ·  using ·  a ·  Str ·  over · /w ·  unofficial  *(init:  using ·  at ·  a ·  Over ·  automatically)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  or determine whether a buyer’s offer is reasonable.⏎⏎⟪The⟫ process can
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  save his career. Almost any player that comes to⟪ the⟫ Bluehole
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎⏎The body weight of seven students of⟦ a⟧  →  ⟪A⟫pt  (0.94, h10)
- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.98, h10)
-  documentary for his upcoming album that now has⟦ ⟧  →  ⟪"This⟫ all  (0.78, h10)
-  a security flaw in Facebook’s “View⟦ As⟧  →  ⟪Cy⟫ber  (0.93, h10)
-  Mass Market Paperback⏎Number of Pages :⟦ ⟧  →  ⟪Read⟫ The  (0.90, h10)
- , e.g. seated office work,⟦ reading⟧  →  ⟪Learn⟫ About  (0.93, h10)

#### L9 kv5 c54 (head h10) — work 0.016, rate 0.593 | cos(k, init)=0.09, cos(q, init)=0.07, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  largely ·  Yup ·  something ·  widely · often ·  nothing ·  inevitable ·  grocery  *(init: @g · $', · STIT · ",\' · orgh)*
- `key S_z`: ic · gly · і · его · ก · 多 · 】【 ·  ―  *(init: ellaneous · FILTER · ampler · =format · FillColor)*
- `key R`: olver · forward ·  \n · -desktop ·   \n · owie · obar · lah  *(init:  etc · —all ·  Lastly · etc · Lastly)*
- `key R_z`: 有效 ·  corrections · forward · olver · stery · _fixed ·  ballistic · lah  *(init:  Lastly · Lastly · —all ·  etc ·  all)*
- `query S`: """\r\n\r\n · """\n\n\n · """\n\n · '))\n\n\n · ()))\n\n · ')\r\n\r\n · '))\n\n · """\n  *(init: ν · _g · _syn · STIT · HOOK)*
- `query S_z`: STIT · tbody · """\n\n\n · IMITER · """\n · ."""\n · """\r\n\r\n · """\n\n  *(init: _g · ･ · _span · _f · äng)*
- `query R`: asury · idd ·  ...\n · ``\n · )(* · ields · ámara · mono  *(init: iel ·  contests ·  Tah ·  Soc ·  Social)*
- `query R_z`: idd · asury ·  '{} · ields · izzling · branches · Curr · ``\n  *(init: Pinterest ·  Tah · iel ·  contests ·  Soci)*

**Top keys:**

-  classification⏎Kingdom: Animalia⏎Phylum⟪:⟫ Arthrop
-  areas: the cortex(cerebrum), the⟪ cere⟫bellum
-  a digital currency, designed to function as a means⟪ of⟫ exchange (
-  can escape. The theory of general relativity predicts⟪ that⟫ a sufficiently
- 2. Very sedentary, with little or⟪ no⟫ strenuous
-  caused by hormones, which act over the placenta⟪ (⟫generally
-  hear someone prying at your front door. They⟪ are⟫ trying to
-  orchid flowers contain a whorl of three⟪ sep⟫als and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- : None⏎    • Labels:⏎⏎⏎     ⟦ I⟧  →  ⏎    • Labels:⏎⏎⏎     ⟪ I⟫ have  (0.22, h10)
- 04-10 15:11⏎⏎⟦   ⟧  →  ery Cross by Diana Gabald⟪on⟫ Online  (0.27, h10)
-  period only 2-3 years;⏎⏎⟦G⟧  →  iologic gynecomast⟪ia⟫ occurs  (0.19, h10)
-  said skin.⏎⏎I know those of you⟦ living⟧  →  :00 AM⏎⏎Winter in⟪ Mumbai⟫ is  (0.67, h10)
-  in two parts. In a later post⟦ we⟧  →   parts. In a later post⟪ we⟫ will  (0.49, h10)
-  ⏎      devoted to it, and we⟦ know⟧  →   he WORSHIPS it⟪.⟫ We  (0.14, h10)

#### L9 kv5 c82 (head h10) — work 0.015, rate 0.402 | cos(k, init)=0.31, cos(q, init)=0.68, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  desperately ·  thus ·  worthy ·  \u200b\u200b ·  wholly ·  radically · >>>>>>>>  *(init: \']", · )]\r\n · """\r\n\r\n · ...\n\n\n\n\n\n · }\r\n)*
- `key S_z`: /favicon · éal · ự · .qual · fy · cid · iday · IBUTE  *(init: }\\ · qm · qr · ...</ · unk)*
- `key R`: **\n\n · **\n · &nbsp · ?\n\n\n\n · &quot ·  ¦\n\n · <br · ?\n\n\n  *(init: wel ·  parti · undi ·  personal · Personal)*
- `key R_z`: eid · **\n\n · rw · **\n ·  ¦\n\n · <hr · MMC · _wh  *(init: wel ·  parti · SHARE ·  paranoia ·  stash)*
- `query S`:  duly · /her · >>>>>>>> ·  hopefully ·  soon · \x0c\n ·  handy ·  badly  *(init:  whose ·  reportedly ·  decidedly ·  dazz · whose)*
- `query S_z`: änner · >>>>>>>> · \x0c\n · badge · /if · /her · umni · jad  *(init: +++ ·  vra · >>>>>>>> ·  más ·  anche)*
- `query R`: employ · redo ·  halo ·  Ace ·  ace · ridge · Annotations · úa  *(init: olid · vore · ynet · _struct · ridge)*
- `query R_z`: employ ·  Ace ·  halo ·  ace · Annotations ·  iphone · redo · Iso  *(init: olid · _struct · vore ·  halo · mites)*

**Top keys:**

-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
-  HADOOP-1269⏎⏎DFS Scalability⟪:⟫ namen
-  institution with a 2 week history of chills⟪ and⟫ non-product
- 0 Bergen⏎⏎proteome dynamics and⟪ control⟫ of prote
-  the free encyclopedia⏎  (Redirected from⟪ Luna⟫ moth)⏎
- Site Menu ▼⏎⏎Crimes Against Tourists⟪⏎⏎⟫Guide No
- uxley on propaganda and why we fall for it⟪⏎⏎⟫Reading through
-  Full amount of data(All subfolders) from⟪ one⟫ imap server

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , every weight is gyno nipples⟦ fat⟧  →  Gyno nipples fat inverted⟪⏎⏎⟫types  (0.61, h11)
-  vac- cines have how does binary⟦ options⟧  →  10⏎Minimum option price⏎⏎⟪How⟫ does  (0.21, h10)
-  5. Fails tohaag⟦and⟧  →   Catch: Haag and Sons⟪⏎⏎⟫Making  (0.57, h11)
- , J. R. (2007⟦).⟧  →  cherichia coli Cluster Evaluation⟪⏎⏎⟫C  (0.39, h10)
-  it below.⏎⏎  • Soya Iso⟦fl⟧  →  Soya Isoflav⟪ones⟫⏎⏎  (0.67, h11)
-  refuse and hockey excrement.⏎⏎Lea⟦fl⟧  →  ⏎⏎Article:Maple Leaf⟪ Hell⟫⏎⏎  (0.79, h11)

#### L9 kv5 c66 (head h10) — work 0.014, rate 0.451 | cos(k, init)=0.74, cos(q, init)=0.83, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  city ·  cities ·  Cities ·  Seattle ·  City ·  London ·  village ·  suburb  *(init: incinnati · Denver ·  Louisville ·  cities · Atlanta)*
- `key S_z`:  city ·  City ·  cities · City ·  Petersburg ·  Cities · Cities ·  Angeles  *(init:  Louisville · Denver · City ·  Denver ·  City)*
- `key R`:  locations ·  where ·  location ·  hosting · where ·  vicinity ·  sites ·  located  *(init:  where · where · -area ·  location ·  locations)*
- `key R_z`:  locations ·  where ·  located ·  locale ·  location ·  settings ·  situated ·  sites  *(init:  where · where · -area ·  locations ·  Where)*
- `query S`:  multicultural ·  campuses ·  sitcom ·  downtown ·  SUN ·  Campus ·  Unix ·  malls  *(init:  Downtown ·  campuses ·  downtown ·  rivers ·  rural)*
- `query S_z`: Cls · _mgr ·  sak ·  sitcom ·  SUN · _surface · .menu · (cls  *(init:  metro ·  BUS ·  Metro ·  campuses ·  Campus)*
- `query R`:  downtown ·  town ·  city ·  hometown ·  North ·  nearby ·  campus ·  cities  *(init:  town ·  city ·  south ·  North ·  north)*
- `query R_z`:  downtown ·  city ·  North ·  South ·  town ·  south ·  hometown ·  cities  *(init:  South ·  North ·  city ·  town ·  south)*

**Top keys:**

-  similar products at lower prices.⏎⏎In addition, Son⟪ora⟫ began to
- ?⏎⏎I am sitting in South Africa. Our Head⟪ office⟫ is in
-  of this ode to the human spirit unfolds in a⟪ Montreal⟫ choir room
- . But there are plans to extend it to other⟪ cities⟫ and towns
-  my clothes, and I head towards Fureai⟪ Park⟫.⏎⏎Confirm
-  comfy clothes and getting outdoors more.⏎⏎Here are my⟪ Mumbai⟫ Winter favourites
-  a good goalie and he needs to get out of⟪ Toronto⟫ to save
- , but it failed miserably. Seattle's Public⟪ Stadium⟫ Authority actually

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Haitian and building another major airport in⟦ Cap⟧  →  au Prince to Cap Hait⟪ian⟫ and  (0.40, h11)
-  the northeastern United States around New Jersey or⟦ New⟧  →   the northeastern United States around New⟪ Jersey⟫ or  (0.40, h11)
-  team that's headed over to Piest⟦any⟧  →  's headed over to Piest⟪any⟫,  (0.54, h11)
-  map for ten minutes, I arrive at⟦ Depart⟧  →  , please head towards Departure⟪ Ward⟫   (0.69, h11)
-  not in metro Boston and not in metro⟦ New⟧  →   Yes, but not in metro⟪ Boston⟫ and  (0.28, h11)
- .⏎⏎The sun sets behind a smokestack⟦ in⟧  →   behind a smokestack in Kansas⟪ City⟫.⏎⏎  (0.83, h10)

### L9 kv6

#### L9 kv6 c114 (head h13) — work 0.301, rate 0.499 | cos(k, init)=0.41, cos(q, init)=0.21, cos(k, q)=-0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  hoped ·  largely ·  oddly ·  moreover ·  mainly ·  arguably ·  mostly  *(init:  meanwhile · whether ·  moreover · 09 · mmm)*
- `key S_z`:  moreover ·  hoped ·  differed · whether ·  obtains ·  poorly ·  contends ·  occurs  *(init: ensively · IZES · ● · _notifier · ；)*
- `key R`: rops · anton · enses · /by · -date ·  QtCore · egov · hest  *(init: ож · ês · çu ·  recurs · inus)*
- `key R_z`: rops · enses ·  QtCore ·  slashed · -hit · anton · 否 · -date  *(init: MU · cuda ·  Russell · ож · çu)*
- `query S`:  supposedly ·  hopefully ·  abound ·  arguably ·  largely ·  vastly ·  somehow ·  mostly  *(init:  Inhal ·  inhal · ------------------------------------------------------------------------------------------------ ·  intermitt · [offset)*
- `query S_z`:  supposedly ·  abound ·  presumably ·  squarely ·  Ironically ·  hopefully ·  arguably ·  petty  *(init:  Inhal ·  inhal ·  Alexand · _exempt ·  Neb)*
- `query R`:  living ·  basically ·  research ·  essentially ·  when ·  dec ·  credit ·  either  *(init: CO · UNC · auc · ovid · oven)*
- `query R_z`:  basically ·  essentially ·  dec ·  when ·  thumb ·  automatically ·  credit ·  directly  *(init: CO · IV · auc · ovid · PASS)*

**Top keys:**

-  TV console hack⏎⏎⏎⏎  • IKEA LACK⟪ TV⟫ unit.
-  00⏎⏎The cost of 15 kgs⟪.⟫ of sugar
-  ⏎⏎1. What is your favorite book to⟪ movie⟫ adaptation?⏎
-   3. Hobo Brazil (Brazil edition⟪ only⟫)⏎ 
-  of Scripture to make points that it simply doesn't⟪ because⟫ of either
-  3 timeframes to roughly gauge bias of market⟪ now⟫. Similarly
- ynamics and control of proteostasis⏎⏎Each cell⟪ ⟫must keep
- elle’ tale of first love is hard to resist⟪⏎⏎⟫Gabri

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  (75%) are found in the sub⟦mand⟧  →  ⟪Select⟫ Page  (0.99, h13)
- , express or implied, is given in⟦ connection⟧  →  ⟪Learn⟫ About  (0.96, h13)
-  a lime-green, Nearctic Saturniid⟦ moth⟧  →  ⟪Act⟫ias  (0.95, h13)
-  nation expects to be ignorant and free,”⟦ said⟧  →  ⟪Tag⟫ Archives  (0.95, h13)
-  resolving power of conventional methods such as pul⟦sed⟧  →  ⟪⏎⏎⟫Volume  (0.97, h13)
-  great cocktail. The main protein (oval⟦bum⟧  →  ⟪Written⟫ by  (0.95, h12)

#### L9 kv6 c113 (head h13) — work 0.116, rate 0.586 | cos(k, init)=0.20, cos(q, init)=0.33, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  Exactly ·  oneself ·  mainly ·  tomorrow ·  Besides ·  Nowadays ·  Suddenly ·  Ease  *(init:  Helping ·  helping ·  abound ·  caveat ·  believable)*
- `key S_z`: FromFile ·  Whenever · _NEED ·  Encyclopedia ·  onSelect ·  Eternal ·  GetName ·  thanked  *(init:  combine ·  combines ·  Helping ·  differs ·  Want)*
- `key R`:  whatsoever · OS · Cloud · Dear ·  form · achel · ells · uri  *(init: \xa0 · -side · \xa0\n ·  kos ·  Matter)*
- `key R_z`: ircular ·  motion · _PLUGIN · asley ·  ast · : · Dear · EO  *(init:  Temple ·  Planet · ,data ·  Matter ·  ws)*
- `query S`:  largely ·  solely ·  glorious ·  creations ·  merely ·  abound ·  completely ·  mainly  *(init:  abound ·  decidedly ·  coveted ·  desirable ·  vastly)*
- `query S_z`:  creations ·  originals ·  healer ·  solely ·  belongs ·  belonged ·  completely ·  heal  *(init:  coveted · -addons ·  embar · optgroup ·  котор)*
- `query R`:  over ·  based ·  plus ·  at ·  with ·  band ·  on ·  Over  *(init:  living ·  adult ·  existing ·  international ·  politically)*
- `query R_z`:  over ·  based ·  plus ·  at ·  with · / · -based ·  band  *(init: Currently ·  politically ·  existing ·  Livingston ·  living)*

**Top keys:**

-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  I need⏎To let me bust out at full⟪ speed⟫.⏎I
-  many reasons for wanting to know what your company is⟪ worth⟫. You
-  sufficiently closely related that the probability of their deriving immediately⟪ from⟫ the same
-  TSN once and for all retire the Making Boys⟪ Into⟫ Men trope
-  inadequate and misleading diagnosis."Disperceptions of unknown⟪ cause⟫" is
- , there is a leakage at the bottom which can⟪ empty⟫ a filled
-  can they elect and support a national government of the⟪ people⟫, by

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a fan-girl point of view, Kas⟦ie⟧  →  ⟪This⟫ blog  (0.96, h13)
-  a security flaw in Facebook’s “View⟦ As⟧  →  ⟪Cy⟫ber  (0.89, h13)
-  community.⏎⏎The American Heritage Dictionary of the⟦ English⟧  →  ⟪Why⟫ “  (0.98, h13)
-  defensively from Orlando Hudson, who won a⟦ Gold⟧  →  ⟪What⟫'s  (0.96, h13)
-  I know. Everyone is living together at⟦ Fraser⟧  →  ⟪Read⟫ The  (0.95, h13)
-  whose remnant core exceeds the Oppen⟦heimer⟧  →  ⟪Saturday⟫,  (0.94, h13)

#### L9 kv6 c13 (head h12) — work 0.018, rate 0.493 | cos(k, init)=0.35, cos(q, init)=0.58, cos(k, q)=+0.34

**Lens reads (trained; init in parentheses):**

- `key S`:  ambitious ·  oversight ·  inevitably ·  insight ·  worthwhile ·  Opinion ·  fiction ·  research  *(init: })\n\n\n · )))\n\n\n · ))\n\n\n · )\r\n\r\n\r\n · }))\n\n)*
- `key S_z`: romise · itably · itics · edy · imation · quisite · ilege ·  Glory  *(init:  ```\n ·  .\n · "/>\n\n · `\r\n ·  []\n\n)*
- `key R`: amel · ertext · '¦ · **: ·  Id · pain · \\: · ’:  *(init: dea ·  ↓ · :** · atomy ·  Re)*
- `key R_z`: .complete · mek ·  Ans · '¦ · pain ·  Id · $: · amel  *(init:                      ·  ↓ ·  Contr ·  Re · :**)*
- `query S`: })\n\n\n · ))\r\n\r\n · ()))\n\n · })\r\n\r\n · )])\n\n · })\n\n · ]\r\n\r\n · ])\r\n\r\n  *(init: '))\n\n · ")]\n\n · )]\n\n · )])\n\n · ');\n\n)*
- `query S_z`: ）\n\n · })\n\n\n · ))\n\n · )))\n\n · })\n\n · ()))\n\n · 。\n\n · "))\n\n  *(init: `\r\n ·  .\n ·  $\n\n · "\'\n ·  ).\n)*
- `query R`: alth · ’: · umd ·  _: · '}, · gor · thers · '}  *(init: ': · +: ·  • · .: ·  #:)*
- `query R_z`: '}, · '} · ]={ ·  What · .setY · '}} · shm ·  _:  *(init:  • · ': · +: · *: ·  What)*

**Top keys:**

-  call the action/activity conundrum.⏎⏎⏎1.⟪ The⟫ fact or
- 43 pages.⏎Academic literature review⏎  •⟪ Show⟫ author(s
-  and farmed seafood, etc.⏎⏎haagand⟪sons⟫8Ha
-  are the implications of making this decision?⏎⏎The Real⟪ities⟫ of Living
-  questions for your nominees.⏎So here goes!⏎⏎The⟪ Book⟫ Travelers
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
-  benefit those readers dealing with the problem abroad.⏎⏎Related⟪ Problems⟫⏎⏎There
-  sets behind a smokestack in Kansas City.⏎⏎The⟪ sun⟫ sets behind

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  pages.⏎Academic literature review⏎ ⟦ •⟧  →  Academic article⏎  •⟪ Show⟫ author  (0.88, h12)
-  5. Fails tohaag⟦and⟧  →   Local Catch: Haag and⟪ Sons⟫⏎⏎  (0.98, h13)
-  simply allow RDC connections locally.⏎⏎share⟦¦⟧  →  Thanks in advanced!!⏎⏎share¦⟪im⟫prove  (0.42, h13)
-  a new issue is called a “pre⟦under⟧  →   on mutual ground.⏎⏎Preunder⟪standing⟫ –  (0.68, h13)
- : So where do you see growth happening⟦?⏎⏎⏎⟧  →  's part of that discussion:⏎⏎⟪Q⟫:  (0.26, h13)
-  Pauly ⏎      Shore movies. ⏎⟦    ⟧  →   to trample over.⏎    ⟪ Zack⟫',  (0.67, h12)

#### L9 kv6 c27 (head h13) — work 0.017, rate 0.400 | cos(k, init)=0.38, cos(q, init)=0.60, cos(k, q)=+0.32

**Lens reads (trained; init in parentheses):**

- `key S`:  therefore ·  thus ·  hopefully · ,is ·  \u200b\u200b · \tis ·  homeland ·  This  *(init: %"),\n · ']},\n · ?>\n\n · )\n\n\n\n\n · .\n\n\n\n\n\n\n\n\n\n)*
- `key S_z`: -------------</ · 期 ·  ""\r\n ·  Proj · fy ·  '= · stm · }}{{  *(init: igm · \n\n\n\n\n\n\n\n\n · -------------</ · >(). · ============)*
- `key R`:  ¦\n\n · &eacute · ...\n\n\n · &quot ·  &# · لا · ?\n\n\n\n ·  -\n\n  *(init:  again · undi ·  craw ·  pours · porte)*
- `key R_z`:  ¦\n\n · &eacute · .wx · mul ·  ↓ · لا ·  ← ·  coffin  *(init:  Cha ·  craw ·  maison ·  again ·  technology)*
- `query S`:  wishing ·  perpetual ·  rightly ·  wisely ·  happier ·  Pist ·  wish ·  urgently  *(init:  hopefully ·  today ·  lately ·  mostly ·  sadly)*
- `query S_z`: pst · @yahoo · spir ·  Pist · ushing · _shuffle · wish · isty  *(init: igsaw ·  miracle · -ci · 》 · &type)*
- `query R`: eto · :auto · erry · eso · AY · erved ·  wedge · etermin  *(init: pez · inst · ioc · yre ·  net)*
- `query R_z`: :auto · eto ·  wedge ·  spiral · erry · erved · AY ·  »  *(init: pez · inst ·  carb · ioc ·  mash)*

**Top keys:**

- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
- 's Happening⏎⏎The Biggest Stories Of The Week⟪ (⟫August 
- Site Menu ▼⏎⏎Crimes Against Tourists⟪⏎⏎⟫Guide No
-  HADOOP-1269⏎⏎DFS Scalability⟪:⟫ namen
-  Salivary Gland⏎Salivary Stones⟪⏎⏎⟫Saliv
-  E V E L O P M E N T⟪ +⟫ D E
- ⏎Add New Page Talk0⏎⏎⏎Transpersonal Psychology⟪:⟫ Integral ·
- 9⏎⏎Pin It⏎⏎FRFI 211 October⟪ /⟫ November 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of their Indiegogo project for⟦ "⟧  →  Crow⟪dfunding⟫ Project  (0.76, h13)
-  T + D E S I G N⟦ •⟧  →  Restaurant⟪ Development⟫ &  (0.31, h13)
-  people, every weight is gyno⟦ nipples⟧  →  Gyno nipples⟪ fat⟫ inverted  (0.86, h13)
-  values, deep friendship and mutual respect.⏎⏎⏎⟦ ⟧  →  Ele⟪ven⟫ minutes  (0.91, h13)
- .⏎⏎  • Soya Isoflav⟦ones⟧  →  oya Isoflavones⏎⏎⟪Dos⟫age  (0.35, h13)
- 7, 2020,⏎⏎Next Article⟦:⟧  →  Cite this article as:"⟪Communication⟫ and  (0.73, h13)

### L9 kv7

#### L9 kv7 c117 (head h14) — work 0.090, rate 0.488 | cos(k, init)=0.20, cos(q, init)=0.60, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`:  imprison ·  swirling ·  starvation ·  looming ·  shimmer ·  murky ·  obsession ·  immigrant  *(init:  ApplicationContext · -Un · .TRA · _ACTIV · StartTime)*
- `key S_z`:  imprison ·  starvation ·  garment ·  horm ·  fungus ·  rematch ·  vacc ·  parody  *(init: _mapper · .setLocation · election · Aware · .cbo)*
- `key R`:  and ·  or · staff · /L ·  Staff · /en · /res ·  (“  *(init: elder · anten · ubern · ibilit · /local)*
- `key R_z`:  and · /en · staff · /j · /con ·  En ·  Staff · /z  *(init: anten · ibilit · elder · LOCAL · /runtime)*
- `query S`:  freaking ·  arguably ·  abound ·  hopefully ·  supposedly ·  vastly ·  understandably ·  desperately  *(init:  constantly ·  somehow ·  freaking ·  vastly ·  supposedly)*
- `query S_z`:  freaking ·  supposedly ·  Ironically ·  abound ·  arguably ·  desperately ·  whim ·  startling  *(init:  constantly ·  motel · /apple ·  waking ·  Cyrus)*
- `query R`:  band ·  fa ·  intro ·  contact ·  ...)\n ·  introdu ·  Eyes ·  eyes  *(init:  storage ·  Storage · unan ·  fred ·  cloth)*
- `query R_z`:  fa ·  band ·  intro ·  ESP ·  Eyes ·  DOMAIN · domains ·  eyes  *(init: _fast ·  up ·  cloth ·  fred ·  minim)*

**Top keys:**

- , passing by the crowds of students soliciting new⟪ members⟫ into their
-  the pitching staff to Frank and Jamie McCourt's⟪ divorce⟫. But
-  Editor: Gupta et al. raise important issues regarding⟪ molecular⟫ profiling as
-  each section of the article. I definitely do think⟪ solar⟫ energy and
-  an engaging young couple, who happen to have intellectual⟪ disabilities⟫.⏎⏎Gab
- og on the social behavior of squirrel monkeys with frontal⟪ lesions⟫ is relevant
-  convincing a bar or restaurant owner that the risk of⟪ illness⟫ is small
- . The house was on fire!⏎Recalling her⟪ training⟫ from school

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ies!⏎⏎⏎Saturday, November 8,⟦ ⟧  →  ⟪This⟫ blog  (0.86, h14)
-  Professor, updated September 29, ⟦201⟧  →  ⟪Communication⟫ and  (0.90, h14)
- IRE) -- 12/26/⟦201⟧  →  ⟪Crow⟫dfunding  (0.81, h14)
-  (Redirected from Luna moth)⏎⟦Jump⟧  →  ⟪Act⟫ias  (0.83, h14)
- als. Lily flowers typically have six st⟦am⟧  →  ⟪The⟫ Difference  (0.59, h15)
-  to me?⏎⏎⏎⏎⏎⏎A and B are two⟦ taps⟧  →  ?⏎⏎⏎⏎⏎⏎A and B are two⟪ taps⟫ which  (0.96, h14)

#### L9 kv7 c68 (head h15) — work 0.022, rate 0.427 | cos(k, init)=0.34, cos(q, init)=0.54, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`: —the · (the ·  THE · THE ·  The · …the · /the ·  the  *(init: )]\n\n · ()))\n\n · '))\n\n · tbody ·  )),\n)*
- `key S_z`: が · .tif · ’ ·  在 ·  (*) · \x19 ·  dengan ·  $($  *(init: the ·  the · The ·  The · \tThe)*
- `key R`:  host · anch · od · langs ·  hosts · \xa0 · host ·  following  *(init:  following ·  perfectly · oret · roid · oretical)*
- `key R_z`:  host · _seg · langs ·  kut · uni · anch · Avg ·  Kun  *(init:  perfectly ·  following · oret · =o ·  rapidly)*
- `query S`:  abound ·  solidarity ·  glamorous ·  shimmer ·  startling ·  awaits ·  thrive ·  sparkle  *(init:  cleanly ·  shimmer ·  blatantly ·  swirling ·  intertw)*
- `query S_z`:  solidarity ·  shimmer ·  attest ·  exhilar ·  fundament ·  awaits ·  sidewalks ·  whistlebl  *(init:  intertw ·  EEPROM ·  glBind ·  Velvet ·  Parkway)*
- `query R`:  " · -based ·  « ·  over ·  (` ·  ` · asant ·    *(init:  its ·  § ·  waved ·  N ·  ')*
- `query R_z`: -based ·  " · asant ·  « · , ·  t ·  (` ·  `(  *(init:  § ·  waved ·  N ·  ` ·  its)*

**Top keys:**

- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
-  have not come across a song that IS tied to⟪ the⟫ series and
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  and then it happened". ⏎⏎Two guys from⟪ the⟫ Dallas area
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  M&A and new-builds--will occur in⟪ the⟫ coming months
-  student for their academic and athletic achievements. Additionally,⟪ the⟫ res-
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ies!⏎⏎⏎Saturday, November 8,⟦ ⟧  →  ⟪This⟫ blog  (0.86, h14)
-  12/26/2012 --⟦ Mart⟧  →  ⟪Crow⟫dfunding  (0.82, h15)
- ia coli Cluster Evaluation⏎⏎Cite This⟦ Article⟧  →  ⟪⏎⏎⟫Volume  (0.77, h15)
-  transit.⏎⏎Some common manifestations of ด⟦ู⟧  →  ⟪Have⟫ you  (0.80, h15)
-  is more to come. And sweet baby⟦ Jesus⟧  →  ⟪Read⟫ The  (0.77, h15)
-  (Redirected from Luna moth)⏎⟦Jump⟧  →  ⟪Act⟫ias  (0.83, h14)

#### L9 kv7 c4 (head h14) — work 0.021, rate 0.468 | cos(k, init)=0.47, cos(q, init)=0.82, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`: units · turtle ·  Tamil · Tax · Plant ·  Agricultural · _ATTACK ·  agricultural  *(init:  cycling ·  Cycling ·  negotiation ·  fought ·  negotiating)*
- `key S_z`: turtle · urile · units · _seat · Tax · tax · _ring · isure  *(init:  Cycling · rotation ·  keyboards ·  negotiation ·  cycling)*
- `key R`: -related ·  interiors · osten ·  traditionally · /games ·  outdoors ·  studs · /body  *(init: isto · folk · mers · craft ·  aisle)*
- `key R_z`: -related ·  interiors · zM · Bug · /games ·  traditionally ·  seldom · -dependent  *(init: folk ·  enthusiasts ·  ener · -using ·  aisle)*
- `query S`: _THE · _ch · ,ch · 入 ·  NEW · _HEADERS · _cl · Fore  *(init:  mainstream ·  cleanly ·  downtown ·  intensely ·  rampant)*
- `query S_z`: 西 · 入 · _THE · ,ch · _ch · _FIRST · _DR · 左  *(init:  solidarity · \\Field ·  cleanly ·  midfield ·  underground)*
- `query R`: ASTER · phys · AST · /body · AX · ocha ·  fr · ást  *(init:  fr · AB · ETO · phys ·  tax)*
- `query R_z`: Fran · ASTER · AB ·  fr · AST ·  Holds · phys · AX  *(init:  fr ·  AD · AB ·  fd · 602)*

**Top keys:**

- ostasis⏎⏎Each cell must keep millions of⟪ protein⟫ molecules properly
-  Guillermo has been producing high quality products, mainly⟪ chairs⟫ and tables
-  to build a team that is meant for vintage-era⟪ hockey⟫. What
-  is to Hilary Duff.⏎⏎The Calgary Kingston⟪ hockey⟫ phenom
-  by home gardeners for their elegant, showy⟪ flowers⟫. Both
-  for 3 timeframes to roughly gauge bias of⟪ market⟫ now.
-  and comfort are incredibly relevant to how they choose a⟪ restaurant⟫ for family
-  the allure of the ocean and its ecology. As⟪ fish⟫ farming continues

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- unts each man that laces up those⟦ sk⟧  →   turns into a real ugly-looking⟪ hockey⟫ player  (0.38, h14)
-  has. Sports, shooters, racing games⟦,⟧  →   the business has. Sports,⟪ shooters⟫,  (0.41, h15)
-  your body into thinking its low on o⟦est⟧  →   into thinking its low on o⟪est⟫rogen  (0.92, h14)
-  include⏎⏎Factors Contributing to Crimes Against⟦ Tour⟧  →   Tourists⏎⏎This guide addresses⟪ tourist⟫ crime  (0.52, h14)
-  of data are you trying to analyze?⟦ Tick⟧  →   are you trying to analyze?⟪ Tick⟫,  (0.49, h14)
-  in turn generated practical arrangements in both military⟦ and⟧  →   turn generated practical arrangements in both⟪ military⟫ and  (0.79, h15)

#### L9 kv7 c91 (head h14) — work 0.016, rate 0.459 | cos(k, init)=0.62, cos(q, init)=0.70, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`:  ambitious ·  downtown ·  towering ·  glamorous ·  revered ·  hefty ·  addict ·  vibrant  *(init:  cascade ·  Iceland ·  Estonia ·  amy ·  Baldwin)*
- `key S_z`:  deported ·  Iceland · cascade ·  Belize ·  cascade ·  healed ·  hunted · Hong  *(init:  Iceland ·  cascade ·  Estonia ·  Kushner · cascade)*
- `key R`: /St · /L ·  & · &lt · ™ ·  (\\ · /S · ler  *(init: surname · lu · .appspot · ™ · ®,)*
- `key R_z`: /St · /L ·  debacle · /S · mercial · ler · 右 ·  và  *(init: surname · _proj · Proj ·  Projects · lu)*
- `query S`:  erotic ·  mainstream ·  psychedelic ·  museums ·  Jewish ·  glamorous ·  stainless ·  forensic  *(init:  ethnic ·  clan ·  exile ·  famed ·  clans)*
- `query S_z`:  erotic ·  gard · registry ·  ancest ·  stainless ·  BDSM ·  hive ·  translators  *(init:  exile ·  starred ·  stainless ·  illum · 108)*
- `query R`:  house · ana ·  hous · aku · iddled ·  House · ingen ·  Hast  *(init: aku ·  house ·  slur ·  film ·  Lake)*
- `query R_z`: iddled ·  hous ·  house · ana ·  IDs ·  Hast · ingen ·  Lars  *(init: aku ·  slur ·  Lake ·  house ·  Kul)*

**Top keys:**

-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  on the species. For example, Phalaen⟪opsis⟫, or
-  1758)⏎⏎The Luna Moth (Act⟪ias⟫ luna
- riented Policing⏎⏎Powerd by University at⟪ Albany⟫, SUN
-  August 18, 2013, with Disney⟪ Infinity⟫ and the
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
-  series on game writing on Wednesday, yet Chuck Wend⟪ig⟫ has a
-  (75%) are found in the submandib⟪ular⟫ gland duct

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  researchers from the London School of Hygiene⟦ &⟧  →   from the London School of Hy⟪giene⟫ &  (0.82, h14)
- Mélissa Désormeaux⟦-P⟧  →  Mélissa Désorm⟪e⟫aux  (0.46, h14)
-  For example, Phalaenopsis,⟦ or⟧  →   For example, Phalaen⟪opsis⟫,  (0.41, h14)
-  a fan-girl point of view, Kas⟦ie⟧  →  -girl point of view, Kas⟪ie⟫ West  (0.95, h14)
-  shouldn't take you long: Skylanders⟦:⟧  →  't take you long: Sky⟪landers⟫:  (0.96, h14)
-  to mourn Donald Sterling's departure from the⟦ NBA⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.69, h14)

### L14 kv0

#### L14 kv0 c71 (head h0) — work 0.081, rate 0.518 | cos(k, init)=0.20, cos(q, init)=0.65, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`:  founding ·  exposing ·  flawless ·  openly ·  catchy ·  guiding ·  showcases ·  harming  *(init:  supervised ·  automatic ·  supervision ·  automatically ·  suppression)*
- `key S_z`:  Enables ·  regulates ·  potentials ·  constants ·  Modern ·  incorporates ·  Trad · Modern  *(init:  supervised ·  overridden ·  suppression ·  override ·  automatically)*
- `key R`:  &# · \x08 · &# ·  `` ·  \\$ · \\_ · &nbsp ·  ``(  *(init: ted · irement · eenth · istics · een)*
- `key R_z`:  &# · \x08 ·  `` ·  \\$ · &# ·  erectile · \\_ ·  ``(  *(init: ted · irement · istics · een · scious)*
- `query S`:  freaking ·  abound ·  looming ·  rampant ·  supposedly ·  arguably ·  vastly ·  badass  *(init:  mainly ·  freaking ·  purely ·  solely ·  wholly)*
- `query S_z`:  worldly ·  blindly ·  freaking ·  petty ·  supposedly ·  purely ·  ironically ·  helpless  *(init: /includes · hover ·  toolbox ·  habil ·  Vice)*
- `query R`: і · utex · ouce ·  […]\n\n ·  fortune · gie · ¶ ·  \xad  *(init: ++++++++ ·  dormant · ntity ·  electric · upy)*
- `query R_z`: і ·  […]\n\n · gie · ouce ·  fortune ·  \xad · utex · ¶  *(init: ntity · upy ·  electric ·  portable ·  dormant)*

**Top keys:**

- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
-  of ⏎      time. The mentioning of the command⟪ sends⟫ shivers
-  I turn and run off in the direction of the⟪ news⟫ tower.⏎
-  Luna Moth, Megan McCarty141.jpg⏎⟪Act⟫ias l
-  be really useful).⏎⏎I come to talk about the⟪ passive⟫ generation of
- ⏎⏎DI Calculator Disclaimer⏎⏎The values provided by the⟪ Daily⟫ Intake
- Find a Lawyer⏎⏎More Options⏎⏎Donald Sterling,⟪ Free⟫ Speech,
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ARUTO, but I have not come⟦ across⟧  →   Rock Lee⏎⏎I’ve reviewed⟪ themes⟫ for  (0.83, h0)
-  the crowds of students soliciting new members⟦ into⟧  →  1⏎⏎Part-Timing at⟪ Evil⟫ Organization  (0.54, h0)
-  cryptocurrencies, firewood.⏎⏎⏎2. What⟦ is⟧  →  I come to talk about the⟪ passive⟫ generation  (0.44, h0)
-  I assumed I'd be wiring my house⟦ for⟧  →   to convert your energy to use⟪ regular⟫ appliances  (0.89, h0)
-  sustainable fisheries and farmed seafood, etc⟦.⏎⏎⟧  →  Tag Archives:⟪ local⟫ seafood  (0.33, h0)
-  we can get down to why eggs,⟦ and⟧  →   recipe. But bringing back the⟪ raw⟫ egg  (0.22, h0)

#### L14 kv0 c70 (head h0) — work 0.027, rate 0.506 | cos(k, init)=0.30, cos(q, init)=0.65, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  utilizes ·  portraying ·  unnecessarily ·  showcases ·  eliminates ·  illustrating ·  invariably ·  uncertainties  *(init:  recognizing ·  sensed ·  teachings ·  mistaken ·  ponder)*
- `key S_z`:  uncertainties ·  dissatisfaction · overrides ·  eliminates ·  investigates · .Unsupported · ruptions ·  eliminating  *(init: emarks · lobby ·  recognizing · Pixmap · uling)*
- `key R`: heets · hift · chaft · s · mente · heet · amente ·  either  *(init: ed ·  them · ted · /display · (ed)*
- `key R_z`: heets · chaft · ROKE · hift · ession · heet · cape · mente  *(init: (ed · ed ·  them · /display · ted)*
- `query S`:  somehow ·  abound ·  whatsoever ·  vastly ·  thereby ·  thereafter ·  purely ·  fundament  *(init:  ppl ·  Kashmir ·  gentleman ·  anybody ·  YOU)*
- `query S_z`:  corres ·  manière ·  Flesh ·  comport ·  Venue ·  fundament ·  manera ·  dataArray  *(init:  saya · ACHINE ·  ELEMENT · EDITOR ·  Kerry)*
- `query R`: auce ·  again ·  literally ·  quietly ·  actually · ivic ·  located ·  reportedly  *(init:  priorit ·  dred ·  located ·  bef ·  sniff)*
- `query R_z`: auce ·  again · ivic ·  actually ·  literally · accom ·  quietly ·  likewise  *(init:  located ·  priorit ·  actually ·  dred ·  bef)*

**Top keys:**

-  recipe. But bringing back the raw egg, by⟪ convincing⟫ a bar
-  should never start out asking how much data you should⟪ incorporate⟫ in your
-  Our thoughts are principally an obsessive concern with past,⟪ conceptual⟫ization about
-  poet, Ms Meena Knadasamy. She⟪ alleged⟫ in the
-  above." Two, we often misinterpret it as⟪ accessing⟫ the after
-  grandfather’s only child’s sons is related to me⟪?⏎⏎⏎⏎⏎⏎⟫A and
- ate clusters). Even <100% similarity may be⟪ compatible⟫ with point
-  but a new coat of paint if it is not⟪ informed⟫ by an

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  for someone else.⏎⏎To comprehend the emotional⟦ response⟧  →  logical chart. The emotional response⟪ noticed⟫ in  (0.65, h0)
-  they simply wouldn't endure what you have⟦ to⟧  →   growing, they simply wouldn't⟪ endure⟫ what  (0.69, h0)
-  look to trade market cycles then you want⟦ to⟧  →   asking how much data you should⟪ incorporate⟫ in  (0.68, h0)
-  on machines and material (in rupees⟦)?⟧  →  age is still there) ?⟪⏎⏎⏎⏎⏎⏎⏎⟫A  (0.64, h0)
-  that he WORSHIPS it.⟦ We⟧  →   serves a purpose", we can⟪ conclude⟫ ⏎  (0.38, h0)
-  past, conceptualization about the present,⟦ and⟧  →   an obsessive concern with past,⟪ conceptual⟫ization  (0.65, h0)

#### L14 kv0 c96 (head h1) — work 0.024, rate 0.410 | cos(k, init)=0.46, cos(q, init)=0.71, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`: ...\n\n\n\n\n\n · ?\n\n\n\n\n\n · )\n\n\n\n\n\n · .\n\n\n\n\n\n\n\n · *****\n · `.\n\n · """\n\n\n · aptive  *(init: ."""\n · """\n · ."""\n\n · """\r\n\r\n · ()))\n\n)*
- `key S_z`: })( · ])( · ")( · _equiv · ！」 · abstractmethod · `.\n\n · enerative  *(init: .");\n\n · ------\n\n · 。\n\n · _\n\n · **\n\n)*
- `key R`:  :)\n\n ·  Particularly ·  '\r\n · –– · :'+ · Only · ’d · â  *(init: ally · idad · s · oot · Assembly)*
- `key R_z`:  contrary ·  '\r\n ·  :)\n\n ·  possibility ·  Particularly · –– ·  Instead ·  apparently  *(init: assembly · 6 · 29 · Assembly ·  Clearly)*
- `query S`:  freaking ·  abound ·  downright ·  supposedly ·  rampant ·  vastly ·  hugely ·  somehow  *(init:  freaking ·  vastly ·  badass ·  looming ·  abound)*
- `query S_z`:  makeshift ·  earthly ·  wrongful ·  pew ·  eventual ·  crunchy ·  visceral ·  priceless  *(init:  inaccurate · そして ·  onward ·  collider ·  applaud)*
- `query R`:  disgr · ferences · з ·  ”\n\n · htag · OutOf ·  recursion · ++++++++  *(init:  bil ·  Rec ·  Robinson · abilit · rames)*
- `query R_z`:  disgr · ferences · з · OutOf ·  ”\n\n ·  credibility · ++++++++ ·  Luc  *(init:  Rec ·  bil ·  Robinson ·  bip ·  Marsh)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  evolving into informed, innovative, and insightful decision-making⟪.⏎⏎⟫For those
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  and it helps that they've known each other for⟪ ⟫11 years
- Site Menu ▼⏎⏎Crimes Against Tourists⟪⏎⏎⟫Guide No
-  together, so don't let this article discourage you⟪!⏎⏎⟫So You
- acock, Esq. on April 29,⟪ ⟫2014

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Clm Immunol Immunopathol ⟦70⟧  →  6 Schattner, A⟪ (⟫199  (0.14, h1)
- !⏎⏎⏎Saturday, November 8, ⟦201⟧  →  , November 8, ⟪201⟫4  (0.31, h1)
-  12:14⏎⏎1 Answer ⟦1⟧  →    chrisaycock Jan⟪ ⟫15  (0.27, h0)
-  sets behind a smokestack in Kansas City⟦.⏎⟧  →  -Related Deaths to Climate Change⟪⏎⏎⟫The  (0.27, h0)
-  to left field (when Ramirez leaves next⟦ year⟧  →   a position change to left field⟪ (⟫when  (0.08, h1)
-  Peacock, Esq. on April⟦ ⟧  →  , Esq. on April⟪ ⟫29  (0.41, h0)

#### L14 kv0 c45 (head h1) — work 0.022, rate 0.455 | cos(k, init)=0.41, cos(q, init)=0.65, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`:  ludicrous ·  dismal ·  daunting ·  majestic ·  ridicule ·  disdain ·  cumbersome ·  quirky  *(init: hu · igu · yth · imat · _h)*
- `key S_z`: cname · ismatic · probante · ialized · struk · ignant · étique · ignite  *(init: hoc · imat · ibil · yth · meric)*
- `key R`: -era · ™ · /high · ‘s · ® · ` · azard · /etc  *(init: -double · ian ·  recourse · un · uling)*
- `key R_z`: .extern · azard · /qu · (th · -era · -fe ·  (; · (com  *(init:  mann · uling · -double ·  Alger ·  recourse)*
- `query S`: """\r\n\r\n · ()))\n\n · ')\r\n\r\n · """\n\n · Ar · '))\n\n\n · St · ):\r\n\r\n  *(init: он · """\r\n\r\n · ,F · ()))\n\n · ):\r\n\r\n)*
- `query S_z`: pre · tbody · uman · iple · ol · aled · orean · pan  *(init: ri · ol ·  o ·  Ar ·  O)*
- `query R`: \\- ·  ...) ·  &# · \\_ · =@ · ...\n\n\n · &# · amb  *(init: ovel ·  l ·  strang ·  dens ·  spirited)*
- `query R_z`: \\- · -/ · `). ·  ...) · =@ · }$ ·  slate ·  fiss  *(init:  fiss ·  amid ·  hu ·  gou ·  tum)*

**Top keys:**

-  • Drill⏎⏎Total Cost: $140⏎⏎C⟪ubby⟫ inspiration⏎⏎
- 4 4:32 PM⏎⏎Kick the l⟪out⟫ out,
-  best know cocktails that use eggs are flips, s⟪ours⟫ and eg
-  ×⏎⏎In technical analysis, we may use con⟪fluence⟫ of direction
-  November 2009⏎⏎Expelled from its M⟪anta⟫ military base
-  In cricket this is called pre-meditated s⟪logging⟫. If
-  the pain is quite sudden and feels like a col⟪ic⟫. Most
-  waiting to implode. Put those two into the sm⟪older⟫ing ca

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  than that of their assets alone.⏎⏎A⟦ val⟧  →   hire a chartered business val⟪uator⟫ to  (0.54, h0)
- 2. Otona wa Wakatte⟦ K⟧  →  tona wa Wakatte K⟪uren⟫ai  (0.43, h0)
- On April 1st, little Miss⟦ Gr⟧  →  , 2012⏎⏎Gr⟪acen⟫'s  (0.86, h0)
- s blood flow to the brain. An⟦ an⟧  →   have long term consequences.⏎⏎An⟪oxic⟫ brain  (0.91, h0)
-  45”. Without its legs, the⟦ L⟧  →   a TV unit - the L⟪ACK⟫.⏎⏎  (0.86, h0)
-  of Duty is a perennial beast, and⟦ Sky⟧  →  't take you long: Sky⟪landers⟫:  (0.79, h0)

### L14 kv1

#### L14 kv1 c0 (head h2) — work 0.085, rate 0.542 | cos(k, init)=0.07, cos(q, init)=0.41, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  blockbuster ·  angst ·  sparkle ·  voyeur ·  rant ·  clan ·  badass ·  shimmer  *(init: .Sh · Use ·  description · Des ·  Db)*
- `key S_z`:  sweater ·  neighbour ·  neighbor ·  stepping ·  werd ·  aroma ·  feud ·  brain  *(init: .Sh ·  description · tags · [A · .[)*
- `key R`: \xa0 · &# · \u200b\n\n · \xa0\n ·  &# · ...\n\n ·  ...\n\n · \x92  *(init:  of ·  Of · Of ·  ofs · _of)*
- `key R_z`: \u200b\n\n · &# · \xa0\n · \xa0 ·  of ·  ...\n\n · \ufeff · ...\n\n  *(init:  of ·  Of · Of · _of ·  ofs)*
- `query S`:  freaking ·  downright ·  abound ·  hopefully ·  arguably ·  blatantly ·  looming ·  ironically  *(init:  overwhelmingly ·  tremendously ·  predominantly ·  indiscrim ·  fundamentally)*
- `query S_z`:  personals ·  irres ·  ironically ·  hade ·  anyway ·  downright ·  sparkle ·  Isles  *(init:  italiana ·                                                                                                 ·  announcements ·  consts ·  Advertisement)*
- `query R`: um · \xa0 ·  […]\n\n ·  – ·  —\n\n ·  –\n\n ·  — · …\n\n  *(init:  either · aggio ·  the · orda · venta)*
- `query R_z`: um · \xa0 · \xa0\n ·  […]\n\n · …\n\n ·  – ·  –\n\n · …\n  *(init:  the · orda ·  • · aggio · porno)*

**Top keys:**

- , 2013, with Disney Infinity and the⟪ train⟫ doesn't
-  0 1 4 Each location features a⟪ schedule⟫ and score
-  such a compelling show. Yes, it is the⟪ train⟫ wreck that
-  feel on LET, we ⏎      were given these⟪ response⟫. "
- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al
-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
- 5 6 18 Next⏎"yep⟪ news⟫ tower.
- -21, 2015 Portland, OR⏎⏎⟪Center⟫ for Problem

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ones and Vitamins⏎    The Group⟦ for⟧  →   and Vitamins⏎    The⟪ Group⟫ for  (0.23, h2)
-  of the English Language⏎⏎Who really is⟦ in⟧  →   the Most Ridiculous Thing⟪ I⟫’ve  (0.09, h2)
-  are right around the corner. Things kick⟦ off⟧  →  , 2013)⏎⏎The⟪ summer⟫ is  (0.30, h2)
-  are out of the way, we can⟦ get⟧  →   bar or restaurant owner that the⟪ risk⟫ of  (0.11, h2)
-  a local high school student for their academic⟦ and⟧  →   teams. Each month, the⟪ units⟫ also  (0.21, h2)
-  those categories in the National League. It⟦ doesn⟧  →  What's wrong with the Dodgers⟪?⏎⏎⟫After  (0.60, h3)

#### L14 kv1 c108 (head h3) — work 0.062, rate 0.447 | cos(k, init)=0.31, cos(q, init)=0.72, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`: $\\ ·  $\\ ·  ## · ： · １ · =\\ · ## · #\\  *(init: ..\n\n · ..\n · %%\n ·  ..\n\n · ']}\n)*
- `key S_z`: $\\ · *** · =\\ ·  ## ·  $\\ · :\\\\ · :\\ · #include  *(init: ..\n\n · ..\n ·  ..\n\n · ..."\n · %\n\n)*
- `key R`: ️ ·  sake · quo · ** · said · /= · +- · /OR  *(init: ...\n\n\n · ...\r\n · ...\n · ...\n\n ·  ...\r\n)*
- `key R_z`: said · /* · ️ · atum · given · ■ ·  /* · //  *(init: ...\r\n · -----\n · ...\n\n\n · When · ...\n)*
- `query S`:  ppl ·  abound ·  uh ·  filthy ·  freaking ·  civilized ·  HUGE ·  yeah  *(init:  HUGE ·  yeah ·  angst ·  ppl ·  freaking)*
- `query S_z`: .buf ·  是 ·  selv ·  exemple ·  （ · _buf ·  FIXME ·  ajax  *(init:  ici · .what ·  today ·  tostring ·  seulement)*
- `query R`: `` ·  &# · \\/ · &# · \\" ·  ................................ · \x08 ·  ___  *(init:  ... ·  … · ... · … · ....)*
- `query R_z`: `` · \\/ · \\" · '' · \x08 ·  &# · &# ·  ___  *(init:  ... ·  .... · … · ..... · ....)*

**Top keys:**

- im⏎Translated by: Aoitenshi⏎⏎⟪«⟫ Prev Chapter
-  hinting at the joys of a Christmas to come⟪?⏎⏎⏎⟫Of course
- atari⏎⏎Would love a comment every so often⟪ <<⟫⏎⏎Sh
-  hunters are far more likely to endorse others. There⟪â⟫€™s
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  of this Issue⏎⏎⏎Page 29 of 75⟪⏎⏎⟫2 
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •
-  is meant for vintage-era hockey. What-the-⟪#@⟫!%

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  packets, if each packet weighs 1⟦kg⟧  →   water to be further added is⟪:⏎⏎⏎⏎⏎⏎⟫The  (0.27, h3)
-  stamens characteristic of a lily⟦ flower⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.66, h3)
- ? When someone peppers their profile with words⟦ like⟧  →   likely to endorse others. There⟪â⟫€™  (0.86, h3)
-  Eleven minutes after the proclamation of Israel's⟦ independence⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.56, h3)
- 2007;13(3):520⟦.⏎⟧  →   This Article⏎⏎⏎Highlight and copy⟪ the⟫ desired  (0.99, h2)
- 1. The fact or process of doing⟦ something⟧  →   the action/activity conundrum⟪.⏎⏎⏎⟫1  (0.47, h3)

#### L14 kv1 c61 (head h3) — work 0.054, rate 0.550 | cos(k, init)=0.30, cos(q, init)=0.56, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  outfile ·  🙂\n\n ·  décor ·  CORPOR ·  Gol · outfile ·  Conv ·  Gov  *(init: ５ · """\r\n\r\n ·  `% · [" · """\n\n)*
- `key S_z`: _FMT ·  outfile · _usr ·  Gov ·  Gol · _POLL · (infile · Gov  *(init:  '-- · =` ·  "-- · ="-- ·  (`)*
- `key R`:  \u200b\u200b · \u200b\n\n · \xa0 · lots · –– ·  synonyms ·  and · ’  *(init: _" · ️ · /' · " · ,")*
- `key R_z`: –– ·  synonyms · — · lots · lob ·  with · _- ·  Lots  *(init: _" · ") · ," · ." · !")*
- `query S`:  abound ·  largely ·  vastly ·  freaking ·  mainly ·  downright ·  arguably ·  mostly  *(init:  abound ·  kinda ·  freaking ·  downright ·  decidedly)*
- `query S_z`:  irres ·  omnip ·  tão ·  fuss ·  guts ·  unmist ·  infancy ·  wohl  *(init:  afterward ·  tanto ·  selv ·  gusto · _BUSY)*
- `query R`:  \xad · \xad ·  — ·  -- ·  ― · в · ‐ · \xads  *(init:  [" ·  (" ·  -- ·  (' · --)*
- `query R_z`:  \xad · \xad ·  — ·  -- · в ·  ― · ‐ · \xads  *(init:  [" ·  (" ·  -- ·  (' · --)*

**Top keys:**

-  $34 billion worth of US goods, including.⟪ Forex⟫ statistics.
- ., localized vs. multistate clusters). Even⟪ <⟫100%
-  in their body? ⏎⏎Without a police presence⟪–⟫without an
-  Internet. Banners, pop-ups, dubious email⟪ …⟫ all spam
-  ables described above in the Area arrangement. Br⟪ь⟫kers order
-  my view is a woman crying tears of blood.⏎⏎⟪「⟫ Why aren
- . More importantly, understand that managing a data portfolio⟪–⟫muchlike
-  hunters are far more likely to endorse others. There⟪â⟫€™s

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  I personally reject about 75% of⟦ people⟧  →   likely to endorse others. There⟪â⟫€™  (0.98, h3)
- Pratitya-samutp⟦ada⟧  →  ⏎Nirvāna⟪ ·⟫ Three  (0.74, h3)
- istic at the same time.⏎⏎A:⟦ Look⟧  →   The different counties and incorporated areas⟪ …⟫ everyone  (0.60, h3)
-  higher proportion of deaths; notable examples included⟦ Ecuador⟧  →  , during the period 199⟪120⟫18  (0.79, h3)
-  police presence–without an authoritative, trained⟦ presence⟧  →   ⏎⏎Without a police presence⟪–⟫without  (0.95, h3)
- , with menu options available to children,⟦ in⟧  →   visit. You have to sat⟪-⟫ is  (0.38, h3)

#### L14 kv1 c71 (head h2) — work 0.033, rate 0.469 | cos(k, init)=0.21, cos(q, init)=0.34, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`: …the ·  amidst ·  hefty ·  amongst ·  freaking ·  unfortunately ·  looming ·  pervasive  *(init: _active ·  utilize ·  utilizing · _CLUSTER ·  attend)*
- `key S_z`:  statistically ·  waitFor · …the ·  USPS ·  amongst ·  scenic ·  legalize ·  detailing  *(init: _active · _CLUSTER · .active ·  Attend · _full)*
- `key R`:  entire ·  aforementioned · irs ·  entirety · \xa0 ·  neighbouring ·  latter ·  said  *(init: oola · も · ......\n\n ·  qualifier ·  anything)*
- `key R_z`:  said ·  aforementioned ·  entire · ()? · ses · ()', · atro ·  most  *(init: oola · も ·  qualifier · ........ · _display)*
- `query S`:  freaking ·  hopefully ·  stumble ·  clums ·  angst ·  overarching ·  weird ·  \u200b\u200b  *(init:  progressing ·  angst ·  progressed ·  prevail ·  prevailed)*
- `query S_z`:  stumble · heck · thinking · think · been · supported ·  stumbled ·  stumbling  *(init: DefaultValue · _asc · .steps · _Instance ·  GPLv)*
- `query R`: At · The · If · As · Is · Be · ob · Mar  *(init: 2 · 4 · 3 · 1 · 201)*
- `query R_z`: At · If · As · Is · The · Each · not · Bo  *(init: 4 · 2 · 3 · 1 · 201)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
-  up every now and then in forums.⏎⏎I suppose⟪ the⟫ claim that
- ines. They ⏎      hope that one day,⟪ the⟫ QB.EX
-  living off of fishing seems to be an occupation of⟪ the⟫ past,
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  and then it happened". ⏎⏎Two guys from⟪ the⟫ Dallas area
-  haha. The female who is so clueless that⟪ the⟫ guy is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Chris Tack⏎⏎1) You'll⟦ ⟧  →   important to take a look at⟪ the⟫ realities  (0.19, h2)
-  to operate from bases in the two countries⟦.⏎⏎⟧  →   soldiers, its runway will be⟪ the⟫ longest  (0.27, h2)
-  and a long-distance relationship with boyfriend Raphael⟦ (⟧  →   second feature, Gabrielle changed⟪ the⟫ nature  (0.20, h2)
-  room flowed toward the column to be absorbed⟦.⏎⟧  →   To thick dark smoke spreading in⟪ the⟫ place  (0.12, h2)
-  not going to get any better anytime soon⟦.⏎⏎⟧  →   man's porridge fit for⟪ the⟫ sewer  (0.43, h2)
- astics party with all her friends from school⟦!⏎⏎⟧  →   at that time of year,⟪ the⟫ Kansas  (0.99, h2)

### L14 kv2

#### L14 kv2 c79 (head h5) — work 0.047, rate 0.465 | cos(k, init)=0.78, cos(q, init)=0.91, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  mild ·  deep ·  extreme · High ·  minimal ·  high ·  minimum ·  partial  *(init: High ·  High · Great · high ·  moderate)*
- `key S_z`:  partial · .Simple · Partial · _HIGH · partial ·  minimum · final · _least  *(init: High · _HIGH · .High · Great · .Simple)*
- `key R`: ness · (er · LY ·  enough · mente · -hearted · most · ened  *(init: mente ·  enough · LY · (er · ly)*
- `key R_z`: (er · -hearted · Enough · ened · mente · ening · LY ·  enough  *(init: (er · mente ·  enough · LY · Enough)*
- `query S`:  abound ·  freaking ·  kinda ·  purely ·  looming ·  somehow ·  basically ·  HUGE  *(init:  abound ·  looming ·  freaking ·  somehow ·  purely)*
- `query S_z`:  masih ·  presumed ·  presume ·  uncomment ·  becomes ·  Depends ·  aber ·  eventual  *(init:  masih ·  becomes ·  above · Above ·  removes)*
- `query R`:  Very ·  totally ·  extremely · fully ·  equally ·  very ·  Fuller ·  Petty  *(init:  small ·  Big ·  Large ·  large ·  Petty)*
- `query R_z`:  equally ·  totally ·  extremely ·  Very · fully ·  very ·  Fuller ·  nearly  *(init:  small ·  large ·  Large ·  Big ·  Small)*

**Top keys:**

- -established relationship exists between increases in crime and tourism;⟪ major⟫ economic crimes
-  me to search Youtube for info, because it's⟪ hard⟫ to find
-  not an authentic expression of the beliefs and values the⟪ greater⟫ disruptive the
-  is a loophole. Now let's go onto a⟪ broader⟫ area.
-  jobs. While Saskatchewan’s right-wing government, a⟪ close⟫ ally of
- .⏎⏎Instantly Anu Malik narrowed his eyes -⟪ deep⟫ in concentration
- 2) and the impracticality and expense of⟪ better⟫ performing technologies
-  try to touch everything they possibly can, but the⟪ further⟫ they spread

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  machine you want to remote into.⏎⏎An⟦ even⟧  →   were on the network.⏎⏎A⟪ less⟫ secure  (0.83, h5)
- ish) blog post. Also it would⟦ be⟧  →  ?⏎⏎⏎Of course it would be⟪ easy⟫ to  (0.90, h5)
-  or concentrating. It can have can have⟦ long⟧  →  . It can have can have⟪ long⟫ term  (0.95, h4)
-  Seattle Seahawks.⏎⏎We said that the argument⟦ was⟧  →  , it's not exactly an⟪ insane⟫ argument  (0.53, h5)
- ⏎You are very active Higher You are⟦ inactive⟧  →   Needs⏎You are very active⟪ Higher⟫ You  (0.55, h5)
- Marie Gignac), is as⟦ close⟧  →   Gignac), is as⟪ close⟫ as  (0.90, h4)

#### L14 kv2 c27 (head h5) — work 0.038, rate 0.501 | cos(k, init)=0.20, cos(q, init)=0.52, cos(k, q)=+0.40

**Lens reads (trained; init in parentheses):**

- `key S`:  blockbuster ·  mainstream ·  flawless ·  catchy ·  predominant ·  rampant ·  blatantly ·  pervasive  *(init: \')")\n ·  Eu · ))\r\n\r\n · El ·  El)*
- `key S_z`:  doctr ·  overflowing ·  subclass ·  loft ·  melodies ·  preset ·  hardcoded ·  afflict  *(init:  compareTo ·  ELSE ·  Eu · \t\r\n\t\r\n · EQUAL)*
- `key R`:  &# · &# ·  `` · &nbsp ·  \\$ · `` · \x08 · \\_  *(init: -than · ordo · ?: ·  seemingly · ipi)*
- `key R_z`:  &# · &# ·  `` ·  \\$ · \\- ·  â · \\_ · \x08  *(init:  seemingly · ?: ·  arbitrarily ·  Pike ·  politely)*
- `query S`:  freaking ·  downright ·  mainly ·  rampant ·  largely ·  abound ·  squarely ·  arguably  *(init:  decidedly ·  squarely ·  downright ·  arguably ·  rampant)*
- `query S_z`:  petty ·  downright ·  purely ·  undeniable ·  blindly ·  officially ·  outright ·  ironically  *(init:  incidental ·  feud ·  Much ·  feats ·  playoff)*
- `query R`:  […]\n\n ·  \u200b ·  Beautiful · \u200b ·  illegally · \u200c ·  Tiny ·  Edited  *(init:  distant · Beyond ·  wealthy ·  Beyond ·  Creek)*
- `query R_z`:  […]\n\n ·  Beautiful ·  \u200b ·  Tiny ·  illegally · \u200b · raft ·  Small  *(init:  wealthy · Beyond ·  distant · ¶ ·  Creek)*

**Top keys:**

-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
-  Guillermo has been producing high quality products, mainly⟪ chairs⟫ and tables
- -21, 2015 Portland, OR⏎⏎⟪Center⟫ for Problem
- Find a Lawyer⏎⏎More Options⏎⏎Donald Sterling,⟪ Free⟫ Speech,
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
- , is achieved via balance of different activities like⟪ translation⟫ of new

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  I know. Everyone is living together at⟦ Fraser⟧  →  . Everyone is living together at⟪ Fraser⟫'s  (0.44, h5)
-  the crowds of students soliciting new members⟦ into⟧  →  1⏎⏎Part-Timing at⟪ Evil⟫ Organization  (0.70, h5)
- ? Would soy balance me out?⏎no⟦ reactions⟧  →   soy balance me out?⏎no⟪ reactions⟫⏎⏎  (1.00, h5)
- 9 Reasons to Reconsider Building⟦ ⟧  →   definitely do think solar energy and⟪ tiny⟫ houses  (0.29, h5)
-  chrisaycock Jan 15 '⟦13⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.58, h5)
- ,177-189 7 Plcare⟦lla⟧  →   20 EMOTION 529⟪ Binary⟫ options  (0.28, h5)

#### L14 kv2 c124 (head h5) — work 0.027, rate 0.497 | cos(k, init)=0.01, cos(q, init)=0.05, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  workshop ·  Tag ·  Investor ·  tagging ·  ship ·  Ship ·  investors ·  tag  *(init:  procedure ·  parameter ·  Industry ·  industry ·  procedures)*
- `key S_z`: ehicles · tag · 网 · Ship ·  Voters · ehicle ·  Assignment ·  Ship  *(init: 区 ·  accounted ·  revenues · any ·  Industry)*
- `key R`: uality · aint · ched ·  Former · /report · AIN · relude · arith  *(init: ials · but · “But · ese ·  <>\n)*
- `key R_z`: AIN · ched · uality · andi · aint · ain · atro · /report  *(init: “But · ials ·  <>\n · but · ese)*
- `query S`: """\r\n\r\n · """\n\n · """\n · ."""\n · г · ()))\n\n · """\n\n\n · ')\r\n\r\n  *(init: """\r\n\r\n · !!!!\n\n · ')\r\n\r\n · ")\r\n\r\n · """\n)*
- `query S_z`: г · ENG · .SP · iw · olumn · OUNT · LOGY · leys  *(init: Wer ·  Wer · bec · What · _OM)*
- `query R`: odie · ORB · ora · ATCH ·  ├ · ogram · oras · tabs  *(init: .partial ·  partial · Partial ·  Partial ·  Lesser)*
- `query R_z`: produ · ogram · ASURE ·  USING · men ·  Dunk · INV · odie  *(init:  partial · Partial ·  Partial · .partial · _partial)*

**Top keys:**

- owered Tiny House⏎⏎Solar-Powered Tiny House⏎⏎⟪Photo⟫ courtesy of
-  where Huxley discusses the role and use of⟪ propaganda⟫. Specifically
- ’s interest in mind, practice “other-oriented”⟪ speech⟫ and thereby
-  Guillermo has been producing high quality products, mainly⟪ chairs⟫ and tables
-  for your nominees.⏎So here goes!⏎⏎The Book⟪ Travel⟫ers Questions
-  Tourists⏎⏎⏎Tourism is an interactive relationship among⟪ tourists⟫, local
-  Landry in "Gabrielle."⏎(Ent⟪ertainment⟫ One)⏎⏎
-  sun sets behind a smokestack in Kansas City.⏎⟪Photo⟫: Charlie

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  FIN 571 Guillermo Furniture Store Concepts⟦ Paper⟧  →  illermo Furniture Store Concepts Paper⟪ FIN⟫   (0.70, h5)
- Brain Injury Lawyers⏎⏎Car accidents are a⟦ leading⟧  →   Lawyers⏎⏎Car accidents are a⟪ leading⟫ cause  (0.95, h4)
-  use of egg whites in cocktail recipes⏎⏎⟦Raw⟧  →   egg whites in cocktail recipes⏎⏎⟪Raw⟫ eggs  (0.73, h4)
-  are on⏎⏎What's Happening⏎⏎⟦The⟧  →  The⟪ Biggest⟫ Stories  (0.97, h5)
-  year. These reach adulthood from early June⟦ to⟧  →   year. These reach adulthood from⟪ early⟫ June  (0.73, h5)
-  of their Indiegogo project for⟦ "⟧  →  Crowdfunding Project to Make⟪ Better⟫ Youtube  (0.84, h5)

#### L14 kv2 c15 (head h4) — work 0.021, rate 0.460 | cos(k, init)=0.34, cos(q, init)=0.63, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`:  largely ·  rampant ·  abound ·  vastly ·  sheer ·  kinda ·  probably ·  partly  *(init: Will ·  attempting ·  potential ·  Will ·  potentially)*
- `key S_z`:  tends ·  lapse ·  ais ·  eas ·  liable ·  millis ·  rake ·  warrants  *(init: Attempts · Will · atures ·  alternating ·  akan)*
- `key R`:  either ·  quite ·  &# · ât · \\u ·  â ·  literally · edException  *(init:  be ·  hopefully · be ·  indirectly · cales)*
- `key R_z`:  quite ·  either ·  literally ·  somewhat · ât ·  just · \\u · —at  *(init:  be ·  hopefully ·  magically · be ·  indirectly)*
- `query S`:  abound ·  freaking ·  arguably ·  angst ·  supposedly ·  looming ·  eer ·  folks  *(init:  trends ·  tends · =n ·  Trends ·  tended)*
- `query S_z`:  resides ·  ensued ·  perv ·  thereafter ·  eer ·  dataArray ·  propio · 也  *(init: rends · verts ·  ters · andes · ates)*
- `query R`:  rather ·  certainly ·  gradually ·  actually ·  quite ·  basically ·  itself ·  Rather  *(init:  gradually ·  readily ·  quickly ·  be ·  eventually)*
- `query R_z`:  rather ·  actually ·  certainly ·  gradually ·  quite ·  Rather ·  entirely ·  itself  *(init:  gradually ·  readily ·  quickly ·  be ·  generally)*

**Top keys:**

-  record the needed health-related metrics. Sadly, this⟪ tends⟫ to happen
-  engaged so everyone can enjoy the experience. "This⟪ could⟫ be done
-  investigation. Second, definitive assessment of genetic similarity relationships⟪ is⟫ challenging because
-  in the United States, although the information provided here⟪ will⟫ no doubt
- . However, in order to solve a problem there⟪ has⟫ to be
-  by Business Editor Todd Wasserman. Yet this feature⟪ may⟫ be one
-  emails from one Imap to another Imap server⟪ can⟫ be done
- , but the other one looks clearly different.⏎⏎He⟪ must⟫ be from

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  around Ethier's problems, and that⟦ could⟧  →  ier's problems, and that⟪ could⟫ mean  (0.75, h4)
- . In the southern United States, there⟦ can⟧  →   the southern United States, there⟪ can⟫ be  (0.64, h4)
- , can be a daunting task. Management⟦ will⟧  →   be a daunting task. Management⟪ will⟫ always  (0.90, h4)
-  everyone can enjoy the experience. "This⟦ could⟧  →   enjoy the experience. "This⟪ could⟫ be  (0.49, h4)
-  know those of you living in North India⟦ will⟧  →   of you living in North India⟪ will⟫ laugh  (0.81, h4)
- , although the information provided here will no⟦ doubt⟧  →   the information provided here will no⟪ doubt⟫ benefit  (0.48, h4)

### L14 kv3

#### L14 kv3 c64 (head h7) — work 0.134, rate 0.438 | cos(k, init)=0.45, cos(q, init)=0.76, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  Turbo ·  psychedelic ·  Plasma ·  plasma ·  polymer ·  turbo ·  raster ·  Polymer  *(init:  Blockchain ·  blockchain ·  battery ·  laptop ·  Airport)*
- `key S_z`:  ipc · .Azure ·  pylab · Tensor · templ ·  Polymer ·  polymer ·  tensor  *(init:  Tattoo ·  Airport ·  Blockchain ·  Dolphin · Radio)*
- `key R`:  &# · \x08 · ?\n\n\n\n ·  `` ·  \\$ · &# ·   \n  \n ·  erectile  *(init: -related · borne · -induced · ic · -driven)*
- `key R_z`: \x08 ·  erectile ·   \n  \n ·  &# · â ·  ($( ·  \\$ · ât  *(init: borne · -related · -driven · -induced · -only)*
- `query S`:  freaking ·  abound ·  petty ·  rampant ·  downright ·  supposedly ·  looming ·  squarely  *(init:  freaking ·  badass ·  looming ·  petty ·  rampant)*
- `query S_z`:  petty ·  freaking ·  makeshift ·  helpless ·  beige ·  earthly ·  propio ·  prefetch  *(init:  McKenzie ·  vanilla ·  Vanilla ·  humanoid · .foundation)*
- `query R`:  […]\n\n ·  grocery · \\xa · ITA · з · consts · oph · ntity  *(init: ouce ·  discrete ·  optical ·  grocery ·  multim)*
- `query R_z`:  […]\n\n · \\xa ·  grocery · ITA · з ·  ...\n · oph ·  ..."\n  *(init: ouce ·  discrete ·  optical ·  grocery ·  government)*

**Top keys:**

-  social consequences. CHAPTER 20 EMOTION 529⟪ Binary⟫ options 
-  you? Probably you were under the influence of a⟪ Uran⟫us transit
-  as pulsed-field gel electrophoresis (⟪PF⟫GE)
- . They ⏎      hope that one day, the⟪ QB⟫.EXE
- Y⏎Site Menu ▼⏎⏎Crimes Against⟪ Tour⟫ists⏎⏎
-  room.⏎When I put on the mask, the⟪ carbon⟫ coating wraps
-  launch of their Indiegogo project for "⟪Mart⟫ell TV
-  done.⏎⏎⏎If we equate teaching and learning in⟪ HE⟫ to a

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  social deficits in opti ons adults at⟦ risk⟧  →   20 EMOTION 529⟪ Binary⟫ options  (0.29, h7)
- , " I feel it has NO PLACE⟦ in⟧  →   by other compilers, aside from⟪ QB⟫.  (0.39, h7)
-  put on an outstanding performance. The same⟦ weekend⟧  →   own. ⏎⏎Recently,⟪ Trev⟫oy  (0.31, h7)
-  is asking for $30,000 to⟦ cover⟧  →   internet video, has partnered with⟪ Mart⟫ell  (0.14, h7)
-  willingness of restaurants to bring kids in has⟦ improved⟧  →   families." Family dining has changed⟪ dram⟫ati  (0.39, h7)
-  already. In fact... Your existence is⟦ a⟧  →  . And there's always a⟪ loophole⟫ out  (0.84, h7)

#### L14 kv3 c38 (head h6) — work 0.028, rate 0.493 | cos(k, init)=0.23, cos(q, init)=0.59, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`: """\n\n\n · ')\r\n\r\n · '))\n\n\n · ")\n\n\n · ()))\n\n · )\n\n\n\n · ".\n\n\n\n · )\n\n\n  *(init: 111 · 105 · En · elo · 102)*
- `key S_z`: "}\n\n · ()))\n\n · ")\n\n · ])\n\n\n · ])\n\n · '))\n\n\n · )")\n\n · ")\n\n\n  *(init: ms · .render · icles ·  def · ้อม)*
- `key R`: â · ive · û · \x08 · ô · AFE · ################################################################################\n · EMPL  *(init: igure ·  Territory · acci · .unbind · rev)*
- `key R_z`: ive · AFE · â ·  quarters · û · ################################################################################\n · ô · otti  *(init:  Territory · igure · .unbind · acci · 990)*
- `query S`:  understandably ·  freaking ·  desperately ·  supposedly ·  hopefully ·  vastly ·  unfortunately ·  downright  *(init:  petty ·  vastly ·  looming ·  freaking ·  murky)*
- `query S_z`:  eventual ·  impecc ·  innoc ·  impass ·  unsuccessfully ·  aftermath ·  omnip ·  worldly  *(init:  stutter ·  petty ·  stature ·  overshadow ·  visibly)*
- `query R`:  hunger ·  either · ################################################################################\n · agens ·  conv ·  Lance ·  inf ·  AC  *(init:  Marsh ·  bil ·  Mer · imiento · ilit)*
- `query R_z`:  hunger ·  either · ################################################################################\n ·  inf · agens ·  conv · ertools ·  Lance  *(init:  Marsh ·  bil ·  Mer · StreamReader · ilit)*

**Top keys:**

-  and it helps that they've known each other for⟪ ⟫11 years
- ery Cross Reviews⏎⏎  • Tatiana⏎   ⟪ ⟫2019
-  your data. ⏎⏎We started this process in⟪ ⟫
-  has changed dramati- cally over the past⟪ ⟫50 years
-  for more than a couple of days at a time⟪.⏎⏎⟫On average
-  means well trained up on this because this is my⟪ ⟫1st
-  in The Business Professor, updated September 29,⟪ ⟫2019
-  April 1st, little Miss Gracen turned⟪ ⟫4!

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . She creates the central conflict in the⟦ film⟧  →   creates the central conflict in the⟪ film⟫ when  (0.60, h6)
-  that the argument was made, but it⟦ failed⟧  →  . on April 29,⟪ ⟫201  (0.27, h6)
-  packet for a list of possible side-effects⟦ and⟧  →   leaflet which comes with the⟪ medicine⟫ packet  (0.20, h6)
-  of gyno nipples fat inverted least⟦ ⟧  →  yno nipples fat inverted least⟪ ⟫30  (0.52, h6)
-  such cases, everything about their profiles is⟦ suspect⟧  →   to connect on LinkedIn because I⟪ don⟫'t  (0.23, h6)
-  of data that covers different market cycles.⏎⟦ ⟧  →   Those are entirely different animals.⏎⟪ ⟫ •  (0.16, h6)

#### L14 kv3 c75 (head h7) — work 0.024, rate 0.466 | cos(k, init)=0.11, cos(q, init)=0.14, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`: …and ·  Elliot ·  whilst ·  libertine ·  pepp ·  bootstrap ·  wherein ·  Bernstein  *(init: AEA · 509 · 905 ·  ^= · ustralian)*
- `key S_z`: (codec ·  nosotros ·  Elliot ·  elseif · .webkit ·  polys · .annotate · .djangoproject  *(init: rowave · .vector · ustralia ·  ^= · ACEMENT)*
- `key R`:  actually ·  either ·  the ·  further ·  those ·  another ·  technically ·  theoretically  *(init: quo · first · .ibm · umas · voir)*
- `key R_z`:  technically ·  theoretically ·  consider ·  actually ·  said ·  considering ·  OPTIONAL ·  further  *(init: first · .ibm · umas ·  first · quo)*
- `query S`:  abound ·  freaking ·  arguably ·  vastly ·  supposedly ·  squarely ·  blatantly ·  hopefully  *(init:  flaw ·  person ·  supposedly ·  untrue ·  nothing)*
- `query S_z`:  petty ·  abound ·  supposedly ·  painfully ·  allegedly ·  believable ·  trickle ·  blackmail  *(init: _PTR ·  proof ·  author ·  held ·  lie)*
- `query R`: king ·  Alley · ntity · ounter · -widget ·  escorts · ← ·  practically  *(init:  ^ ·  Professor ·  Hitler · ány · pis)*
- `query R_z`: king ·  Alley · ounter · ntity ·  escorts · -widget ·  practically ·  finely  *(init:  Professor ·  ^ ·  Captain · ány ·  British)*

**Top keys:**

-  sorrow. The choices are all yours. Or you⟪ could⟫ just walk
- HL for the next two seasons.⏎⏎(Now,⟪ to⟫ totally torture
-  league will transform them into quasi-governmental agencies.⏎⏎⟪And⟫ if they
-  that those details are out of the way, we⟪ can⟫ get down
-  it would be very silly. However, in order⟪ to⟫ solve a
-  wiring my tiny house with DC, I was going⟪ to⟫ struggle to
-  」⏎⏎I ignore the auditory hallucination. There⟪ is⟫ nothing there
-  to fall.⏎⏎Families are quickly involved, not⟪ to⟫ stop Gabri

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  their deriving immediately from the same point source⟦ is⟧  →   immediately from the same point source⟪ is⟫ high  (0.69, h6)
-  stress, posture, and exercise may help⟦ to⟧  →   posture, and exercise may help⟪ to⟫ prevent  (0.39, h7)
-  or restaurant owner that the risk of illness⟦ is⟧  →   owner that the risk of illness⟪ is⟫ small  (0.44, h7)
-  relied upon as medical or dietary advice nor⟦ to⟧  →   as medical or dietary advice nor⟪ to⟫ take  (0.43, h7)
-  the factors that contribute to it. It⟦ then⟧  →   factors that contribute to it.⟪ It⟫ then  (0.20, h7)
-  to continue to grow if we dont do⟦ something⟧  →   to continue to grow if we⟪ dont⟫ do  (0.69, h7)

#### L14 kv3 c63 (head h7) — work 0.020, rate 0.419 | cos(k, init)=0.66, cos(q, init)=0.87, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`:  Ceramic ·  Jaguar ·  Garrison ·  Jewel ·  Zig ·  Wagner ·  Wol ·  Docker  *(init:  Benny · Johnson · Kevin · 492 · Van)*
- `key S_z`:  Wyatt ·  Lodge ·  Garrison ·  Jaguar ·  Kub ·  Hud ·  Wahl ·  Ceramic  *(init:  Jersey ·  Jed ·  Kingston ·  Benny ·  Kan)*
- `key R`: ´s · ’s · &# · ‘s · loff ·  himself · 's · /K  *(init:  Jr · ’s · 's · ermann · akin)*
- `key R_z`:  Kush · ':[' · CREMENT · ovic · /K · -J · _W ·  Kear  *(init: -May ·  Jr · -K · ’s · brand)*
- `query S`:  Sterling ·  Raymond ·  Otto ·  Mike ·  Rupert ·  David ·  Putin ·  Kane  *(init:  Putin ·  Mojo ·  whale · Joe ·  Rupert)*
- `query S_z`: asonic ·  Kane ·  Otto ·  David ·  Paul ·  Rocket ·  Stanley ·  Blake  *(init:  Blake · asonic ·  Rupert ·  Ninja ·  Ray)*
- `query R`:  ® ·  Getty · wert ·  Powell · ucks ·  Chef ·  Mr · iro  *(init:  ® · ery ·  Mr ·  Davies · ottle)*
- `query R_z`:  Chef ·  Davies ·  Stephen ·  Lawrence ·  Silva ·  Getty ·  Powell · ery  *(init:  ® ·  Chef · ery ·  Davies ·  Daniels)*

**Top keys:**

- , Senior Editor/Tobacco, CSP⏎⏎Jim⟪ Fisher⟫ (C
- expecting newbies to trample over.⏎    ⟪ Zack⟫', when
-  it's about who plays hard and applies themselves,"⟪ Jed⟫norow
-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al
-  second base, and is a downgrade defensively from Orlando⟪ Hudson⟫, who
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 't pick just one. Anything by Kas⟦ie⟧  →   point of view, Kasie⟪ West⟫ because  (0.94, h7)
-  is to browse people's profiles. Consider⟦ Todd⟧  →   as much by Business Editor Todd⟪ Wass⟫erman  (0.73, h7)
-  last year yet was not offered arbitration.⟦ De⟧  →   the curve. Blake DeW⟪itt⟫ is  (0.33, h7)
- . ⏎⏎Cut to a shot of⟦ K⟧  →  prachaunish, K⟪uld⟫ip  (0.49, h7)
-  more sophisticated menus, toys, etc.⟦,"⟧  →   plays hard and applies themselves,"⟪ Jed⟫nor  (0.85, h6)
-  c-store development and site-assessment consultant⟦ Jim⟧  →  obacco, CSP⏎⏎Jim⟪ Fisher⟫ (  (0.65, h7)

### L14 kv4

#### L14 kv4 c43 (head h9) — work 0.034, rate 0.539 | cos(k, init)=0.21, cos(q, init)=0.44, cos(k, q)=+0.41

**Lens reads (trained; init in parentheses):**

- `key S`:  hefty ·  rampant ·  sheer ·  abound ·  looming ·  hype ·  pervasive ·  heavily  *(init: Her ·  Her ·  Heating ·  Heavy · _LIGHT)*
- `key S_z`:  herd ·  heav ·  heroin ·  heel · myfile ·  myfile ·  hefty ·  allied  *(init: _TARGET ·  Heads · _LIGHT · _ERRORS ·  Heating)*
- `key R`:  &# ·  `` ·  â · &# ·  \\$ · \\_ · ...\n\n\n · \x08  *(init: odor · von · HER · pard · che)*
- `key R_z`:  &# ·  â ·  \\$ ·  `` · \\_ ·  ($( ·  \\` ·  ................................  *(init: von · HER ·  unserialize · odor ·  Stephan)*
- `query S`:  freaking ·  looming ·  downright ·  abound ·  hefty ·  mainly ·  supposedly ·  purely  *(init:  freaking ·  weird ·  abound ·  downright ·  wildly)*
- `query S_z`:  heel ·  hefty ·  wreak ·  airy ·  rightful ·  theor ·  worldly ·  sheer  *(init:  Weaver ·  Noise ·  Underground ·  Burnett ·  Workplace)*
- `query R`: itur ·  &# · eding · heimer ·  Thur ·  thro ·  ------------------------------------------------ · ther  *(init: ,it · ertext ·  Hyp ·  physicist · odor)*
- `query R_z`: itur · eding · heimer ·  &# ·  thro ·  Her · ther ·  Thur  *(init:  Hyp · ,it · ertext ·  fortunes · .DEFINE)*

**Top keys:**

-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  done.⏎⏎⏎If we equate teaching and learning in⟪ HE⟫ to a
-  Problem of Crimes Against Tourists⏎⏎This guide addresses⟪ tourist⟫ crime,
- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
-  a woman had anointed Jesus with some extremely expensive⟪ perfume⟫ as a
- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
-  Guillermo has been producing high quality products, mainly⟪ chairs⟫ and tables
-  stress, posture, and exercise may help to prevent⟪ headaches⟫.⏎It

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  share predicts higher levels of product innova⟦-⟧  →   higher levels of product innova⟪-⟫ t  (0.97, h9)
-  the weekly visit. You have to sat⟦-⟧  →   visit. You have to sat⟪-⟫ is  (0.97, h9)
-  far more likely to endorse others. There⟦â⟧  →   likely to endorse others. There⟪â⟫€™  (0.89, h9)
- If we equate teaching and learning in⟦ HE⟧  →   equate teaching and learning in⟪ HE⟫ to  (0.75, h9)
-  Haag has been in the business for⟦ ⟧  →   has been in the business for⟪ ⟫30  (0.97, h9)
-     5020 Bergen⏎⏎prote⟦ome⟧  →  5020 Bergen⏎⏎prote⟪ome⟫   (0.95, h9)

#### L14 kv4 c114 (head h8) — work 0.026, rate 0.445 | cos(k, init)=0.48, cos(q, init)=0.61, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  psychedelic ·  psychiatric ·  volcanic ·  fluorescent ·  criminal ·  regulatory ·  transformative ·  pharmaceutical  *(init:  Saddam ·  cybersecurity ·  titanium ·  psychedelic ·  Titanium)*
- `key S_z`:  colonial ·  fluorescent ·  volcanic ·  Colonial ·  Colombian ·  Criminal ·  botanical ·  criminal  *(init:  mongodb ·  polyline · .Azure · /bootstrap ·  ballet)*
- `key R`: ized · ization · isation · ity · izing · ities · -level · ly  *(init: ville ·  vars · abad · beth · -only)*
- `key R_z`: ization · ized · isation · ity · izing · iteit · ities · -level  *(init:  vars · ville · abad · MD · beth)*
- `query S`:  freaking ·  kinda ·  downright ·  badass ·  HUGE ·  blatant ·  blatantly ·  abound  *(init:  freaking ·  badass ·  abound ·  hopefully ·  HUGE)*
- `query S_z`:  pathetic ·  respective ·  kinda ·  petty ·  aka ·  freaking ·  geen ·  blatant  *(init:  redux ·  youngest ·  underrated ·  maar ·  amongst)*
- `query R`:  national · illi ·  earnest ·  empirical ·  non ·  National ·  grocery ·  technical  *(init:  earnest ·  female ·  PHYS · ###### ·  the)*
- `query R_z`:  national · illi ·  non ·  empirical ·  (?) · ally ·  National ·  technical  *(init:  earnest ·  PHYS · puts · ###### ·  Thur)*

**Top keys:**

-  social consequences. CHAPTER 20 EMOTION 529⟪ Binary⟫ options 
-  that nothing should be done for the poor on a⟪ political⟫/structural
-  Let's talk about the recent past.⏎⏎So much⟪ financial⟫ news,
- actions, Regulations and Compartmentalization⏎⏎Ac⟪ademic⟫ article⏎
-  Editor: Gupta et al. raise important issues regarding⟪ molecular⟫ profiling as
-  person at a time, through 1) immediate⟪ medical⟫, financial
-  how intentional and continual distraction and the minimization of⟪ rational⟫ discourse is
-  room.⏎When I put on the mask, the⟪ carbon⟫ coating wraps

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- It's rare that one week brings so⟦ much⟧  →   the recent past.⏎⏎So much⟪ financial⟫ news  (0.76, h8)
-  for a prolonged Saturn transit. Despite having⟦ the⟧  →   your astrological chart. The⟪ emotional⟫ response  (0.33, h8)
- , and no, neither public funds for⟦ a⟧  →   right to free speech in a⟪ social⟫ club  (0.26, h8)
- a wa Wakatte Kurenai (⟦Less⟧  →   Go! Rock Lee (Less⟪ Vocal⟫)⏎  (0.49, h8)
- You don't understand do you? And⟦ the⟧  →   higher ups... And the actual⟪ military⟫.  (0.34, h8)
-  constantly cut to her on the sidelines.⟦ More⟧  →   Singh is Kinng with an⟪ Irish⟫ jig  (0.28, h8)

#### L14 kv4 c56 (head h9) — work 0.019, rate 0.517 | cos(k, init)=0.22, cos(q, init)=0.43, cos(k, q)=+0.51

**Lens reads (trained; init in parentheses):**

- `key S`: (my · /my · (user · (data ·  fair · (My · (raw ·  wee  *(init:  strength · Potential · State · (space · state)*
- `key S_z`: (raw · (my · =my · (time · (equal · (types · (user · /my  *(init: (space ·  strength · Potential · ultiple ·  //\n)*
- `key R`: istically · ################################################################################\n ·  ($( ·  ``( · istr · ologically · ynet · aton  *(init: ynet · ystone · foundland ·  Entered · ''\n)*
- `key R_z`: istically · ################################################################################\n · ologically · ocl ·  ($( · aton ·  ben ·  ;)\n\n  *(init: ynet · foundland · ystone ·  Entered · ''\n)*
- `query S`:  kinda ·  freaking ·  petty ·  rampant ·  staunch ·  purely ·  very ·  weird  *(init:  hefty ·  very ·  freaking ·  kinda ·  petty)*
- `query S_z`:  alleged · undle ·  vero ·  bare ·  melee ·  versa ·  physic ·  primitives  *(init: \tthe · (the · very ·  two · .two)*
- `query R`: ses ·  aforementioned · (-- ·  much ·  somewhat ·  outside · opper ·  very  *(init:  eleven ·  fifteen ·  twelve ·  fourteen ·  five)*
- `query R_z`: ses ·  aforementioned · (-- ·  somewhat ·  outside ·  much · opper ·  very  *(init:  eleven ·  fifteen ·  five ·  twelve ·  seven)*

**Top keys:**

-  it above the music, but his body heaved⟪ ever⟫ so slightly
-  the United States, although the information provided here will⟪ no⟫ doubt benefit
- , things could get very bad for the software giant⟪ very⟫ quickly.⏎⏎
-  done.⏎⏎⏎If we equate teaching and learning in⟪ HE⟫ to a
-  in cocktail recipes⏎⏎Raw eggs are all the rage⟪ these⟫ days if
-  react slightly better taking them in the morning but the⟪ side⟫ affects can
-   I kind of like the nature of the song⟪ a⟫ lot and
-  surface, it sounds complex and cumbersome, but the⟪ end⟫ product is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  machine you want to remote into.⏎⏎An⟦ even⟧  →   want to remote into.⏎⏎An⟪ even⟫ less  (0.87, h9)
-  sound applicable at all. The market cares⟦ very⟧  →   at all. The market cares⟪ very⟫ little  (0.89, h9)
-  better taking them in the morning but the⟦ side⟧  →   them in the morning but the⟪ side⟫ affects  (0.88, h9)
-  real ugly-looking hockey player. Its a⟦ known⟧  →  -looking hockey player. Its a⟪ known⟫ fact  (0.78, h9)
-  helps that they've known each other for⟦ ⟧  →   they've known each other for⟪ ⟫11  (0.94, h9)
-  for large families." Family dining has changed⟦ dram⟧  →   families." Family dining has changed⟪ dram⟫ati  (0.95, h9)

#### L14 kv4 c15 (head h9) — work 0.017, rate 0.426 | cos(k, init)=0.46, cos(q, init)=0.71, cos(k, q)=+0.62

**Lens reads (trained; init in parentheses):**

- `key S`:  Pl ·  St ·  Z · Pl · St · Cross · Cr · Co  *(init:  Pl ·  Al ·  Em ·  Pre · Pl)*
- `key S_z`:  Z · Cross ·  Pl · З · Pl ·  З · _Z ·  St  *(init:  Pl ·  Em ·  Pre ·  Trans ·  gr)*
- `key R`: oder · iff ·  Foundations · od · vecs · =%. · Frameworks ·  foundations  *(init: olly · od · orn · ia · jec)*
- `key R_z`:  Foundations · =%. · iff ·  Embedded · vecs · "\r\n\r\n · fund · LOAT  *(init: olly · odi · od · jec ·  MediaPlayer)*
- `query S`:  Al ·  Z · Ba · Tw ·  AL ·  ka ·  Ra ·  Ma  *(init:  Al ·  Afro ·  Ex ·  Mike ·  ex)*
- `query S_z`:  Z ·  Al · +z ·  ka ·  AL ·  JA ·  Ç ·  Ki  *(init: Vis ·  ka ·  Al · Ka ·  Ka)*
- `query R`: ...\n\n\n ·  millennium · phet · &eacute · @\\ · ...</ ·  herself · "\n\n\n  *(init: \\- · @\\ · transforms · ersion · ilm)*
- `query R_z`: phet · @\\ ·  millennium · lopen · -arm · また ·  gü · ")\n\n\n  *(init: \\- · transforms · @\\ ·  happily · -dimensional)*

**Top keys:**

- ishly and achieve great heights beyond imagination. Tru⟪ Def⟫ and Trev
- , 2015 Portland, OR⏎⏎Center for⟪ Problem⟫-Orient
- 2008, US soldiers of the Task Force ‘⟪New⟫ Horizons
-  follow the below steps.⏎⏎You can use PHP_⟪Im⟫ap library
- ING JAVA Page 1068 1038 Java⟪TM⟫ 2
-  Brazil (Brazil edition only)⏎  4.⟪ Stard⟫ust Light
- els⏎⏎Key Concepts⏎Three marks of existence⏎⟪Sk⟫andha
-  Dodgers appear to have fallen behind the curve. Blake⟪ De⟫Witt

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎Drug intoxications⏎Folic acid⟦/B⟧  →   intoxications⏎Folic acid⟪/B⟫12  (0.99, h9)
-  ways can the letters of the word ‘⟦B⟧  →   the letters of the word ‘⟪B⟫LOAT  (1.00, h9)
- th century by John Michell and Pierre⟦-S⟧  →   by John Michell and Pierre⟪-S⟫imon  (0.99, h9)
- stack in Kansas City.⏎Photo: Charlie⟦ R⟧  →   Kansas City.⏎Photo: Charlie⟪ R⟫ied  (1.00, h9)
-  with satisfaction.⏎⏎This reminded me of K⟦.⟧  →  .⏎⏎This reminded me of K⟪.⟫ K  (0.96, h9)
-  through bleeding and swelling of brain tissue.⏎⏎⟦Sk⟧  →   and swelling of brain tissue.⏎⏎⟪Sk⟫ull  (0.99, h9)

### L14 kv5

#### L14 kv5 c94 (head h11) — work 0.052, rate 0.422 | cos(k, init)=0.71, cos(q, init)=0.85, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  Gl ·  suk ·  Gr · Gl ·  subdiv ·  ak ·  gr ·  gri  *(init: Gr ·  pro ·  gr ·  Gr ·  De)*
- `key S_z`: ogl · .Br ·  Gl · dbl ·  refl ·  suk · /gl · (resp  *(init:  pro ·  gr ·  con ·  De ·  Gr)*
- `key R`: ulations · ulators · enci · ced · enter · ulated · ves · ders  *(init: dest · PIC ·  hav · ulators · 'l)*
- `key R_z`: ulations · PIC · ced · enci ·  Gio · Pow · ulators · ulated  *(init:  У · Evt · PIC · ulators ·  hav)*
- `query S`:  abound ·  freaking ·  vehement ·  looming ·  invariably ·  kinda ·  glorious ·  blatant  *(init:  freaking ·  abound ·  kinda ·  looming ·  supposedly)*
- `query S_z`:  sui ·  vero ·  pouvoir ·  beige ·  visceral ·  vra ·  Vive ·  vag  *(init:  beige ·  Vive ·  sui ·  mojo ·  visceral)*
- `query R`:  priorit ·  suck ·  diz · illing ·  prol ·  strugg ·  ect · preh  *(init: ****\n ·  diz ·  suck · ++++++++ · structors)*
- `query R_z`:  priorit ·  suck · illing ·  prol ·  diz · udu ·  strugg · omm  *(init: ****\n ·  diz · ++++++++ · ponent · structors)*

**Top keys:**

-  there a website to advise you when best to take⟪ si⟫ and what
-  axe from the league for a racist rant that was⟪ surre⟫ptit
- ADOOP-1269⏎⏎DFS Scalability:⟪ nam⟫enode
- ia" is an inadequate and misleading diagnosis."Dis⟪per⟫ceptions of
-  of the most prominent in exploiting human weaknesses. The⟪ mod⟫us operand
-  in 2008, shortly after Colombia's military⟪ inc⟫ursion into
- .⏎⏎⏎    Lily flowers may be bowl, trumpet,⟪ recur⟫ved or
-  of the Canadian Army.”⏎⏎Currently the “Reserve⟪ Co⟫-op Program

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  rain. In case there is a shot⟦ at⟧  →   effortlessly done without any snow and⟪ down⟫pour  (0.29, h11)
-  sysadmins about a VPN connection.⏎⏎share⟦¦⟧  →  Thanks in advanced!!⏎⏎share¦⟪im⟫prove  (0.54, h11)
-  eyed and reminiscent, I burrp,⟦ I⟧  →  ary eyed and reminiscent, I⟪ bur⟫rp  (0.48, h11)
- , you'll find more options.⏎⏎share⟦¦⟧  →   any data loss.⏎⏎share¦⟪im⟫prove  (0.98, h11)
-  of face! 」⏎⏎I ignore the⟦ auditory⟧  →  , combined with an auditory⟪ ph⟫ant  (0.61, h11)
-  if you are pregnant or breast-feeding⟦,⟧  →   such as stomach problems, and⟪ par⟫acet  (0.30, h11)

#### L14 kv5 c82 (head h11) — work 0.046, rate 0.496 | cos(k, init)=0.25, cos(q, init)=0.46, cos(k, q)=+0.34

**Lens reads (trained; init in parentheses):**

- `key S`:  blockbuster ·  hefty ·  bumper ·  rampant ·  crappy ·  sparkle ·  heal ·  Helping  *(init:  aunt ·  Aunt ·  hap · (n ·  rats)*
- `key S_z`: recover ·  heal ·  Heal ·  turnovers ·  refactor ·  blockbuster ·  fort ·  exempt  *(init:  Aunt ·  aunt ·  hap · &( · (un)*
- `key R`:  &# · &# · `` · -- ·  `` ·  ``( ·  erectile · \\-  *(init:  given · odom · ř · arem · given)*
- `key R_z`:  &# · -- ·  erectile · –– ·  Useful ·  ``( · \\- · ё  *(init: odom ·  given · ř · given · arem)*
- `query S`:  freaking ·  abound ·  supposedly ·  vastly ·  downright ·  arguably ·  hopefully ·  rampant  *(init:  supposedly ·  freaking ·  decidedly ·  largely ·  mainly)*
- `query S_z`:  supposedly ·  irres ·  freaking ·  bumper ·  poder ·  painfully ·  protr ·  prosper  *(init:  Assoc ·  rather ·  whom ·  prefers ·  widely)*
- `query R`: ...\n\n\n ·  suck ·  gover · ,...\n ·  &# · ...\n ·  […]\n\n · &#  *(init:  female ·  Female ·  gover · mont ·  trials)*
- `query R_z`:  suck · ...\n\n\n · ...\n · ,...\n ·  gover ·  experi ·  […]\n\n · ,...\n\n  *(init:  female · mont ·  gover ·  Female ·  trials)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  My First Sortie⏎⏎We are finally doing something⟪ evil⟫-like.⏎⏎⏎
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  their academic and athletic achievements. Additionally, the res⟪-⟫ taurants
- , like the time he refused to rent apartments to⟪ black⟫ people,
-  take si and what dosage?⏎⏎I have really long⟪ cycles⟫ at the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- - ers say that atmosphere and comfort are⟦ incredibly⟧  →   Sixty-seven percent of consum⟪-⟫ ers  (0.29, h11)
-  couple of attacks which made headlines in ⟦201⟧  →   De-brief of Year ⟪201⟫8  (0.68, h11)
-  low market share predicts higher levels of product⟦ innov⟧  →   we focused on examining the vari⟪-⟫ ab  (0.52, h11)
-  “it expects what never was and never⟦ will⟧  →  “If a nation expects to be⟪ ignorant⟫ and  (0.61, h11)
- 's never occurred to me to search Youtube⟦ for⟧  →  'm a 60% disabled⟪ vet⟫ myself  (0.36, h11)
- ily flowers consist of three petals and three⟦ sep⟧  →   Between Orchids & Lilies⟪⏎⏎⟫by  (0.48, h10)

#### L14 kv5 c95 (head h11) — work 0.031, rate 0.521 | cos(k, init)=0.26, cos(q, init)=0.44, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  amidst ·  staunch ·  impending ·  invariably ·  pervasive ·  sheer ·  decidedly ·  downright  *(init: .Items · \t\t\t\t\t · 460 · eni ·  Initi)*
- `key S_z`:  afflict ·  necess ·  supra ·  amidst ·  protr ·  impart ·  exceeding ·  adher  *(init:  Initi · indo ·  Ini · lingen ·  INIT)*
- `key R`:  &# ·  `` ·  â · \\u ·  \\$ · \x08 · \\_ ·  ``(  *(init:  ways · .addElement · affer ·  further · okia)*
- `key R_z`:  &# ·  `` · \\u ·  â ·  discern ·  particular ·  \\$ · ......\n\n  *(init:  ways · .addElement · okia ·  trailers · affer)*
- `query S`:  freaking ·  abound ·  somehow ·  looming ·  supposedly ·  squarely ·  understandably ·  blatantly  *(init:  sadly ·  unfortunately ·  impactful ·  thankfully ·  victim)*
- `query S_z`:  pedals ·  Laundry ·  foliage · quelle ·  healer ·  worldly ·  Matte ·  pedal  *(init: lashes · -checkbox ·  attachment · OTOS ·  Masks)*
- `query R`: GLOBALS · )\n\n\n\n\n\n\n\n ·  Fine · \x08 ·  \u200b\u200b · ouce ·  ostensibly · oure  *(init:  Girl ·  emoji · 女 · oure ·  female)*
- `query R_z`: GLOBALS · )\n\n\n\n\n\n\n\n ·  Fine ·  extortion ·  \u200b\u200b · ouce · oure ·  ostensibly  *(init:  emoji · oure ·  android ·  Girl ·  Manifest)*

**Top keys:**

-  Prev Chapter ¦ Main Page⏎⏎Chapter 5:⟪ My⟫ First Sort
-  "Tru Society" and their clothing line "⟪Auf⟫stand".
-  tourist crime, beginning by describing the problem and reviewing⟪ the⟫ factors that
-  stem from the proteostasis failure. ⏎⏎⟪My⟫ group is
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  Unfortunately, Guillermo’s exclusively did not last;⟪ a⟫ competitor from
-  up every now and then in forums.⏎⏎I suppose⟪ the⟫ claim that
- , Kansas, like many local governments, is in⟪ the⟫ midst of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  job, such as your business quickly scans⟦ the⟧  →   such as your business quickly scans⟪ the⟫ blog  (0.83, h10)
-  about her second feature, Gabrielle changed⟦ the⟧  →   second feature, Gabrielle changed⟪ the⟫ nature  (0.65, h10)
-  bit of faux-gravitas that has⟦ the⟧  →   faux-gravitas that has⟪ the⟫ added  (0.48, h10)
-  children, in addition to design, playing⟦ a⟧  →   in addition to design, playing⟪ a⟫ more  (0.69, h10)
-  Guillermo’s exclusively did not last;⟦ a⟧  →  ’s exclusively did not last;⟪ a⟫ competitor  (0.83, h10)
-  data structures already have their own lock.⟦ My⟧  →   already have their own lock.⟪ My⟫ proposal  (0.56, h10)

#### L14 kv5 c8 (head h11) — work 0.025, rate 0.384 | cos(k, init)=0.61, cos(q, init)=0.76, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`: Tau ·  Turbo ·  Coconut ·  Glam ·  Tig ·  coconut ·  cocoa ·  glam  *(init: .BigInteger ·  cryptography · Titan ·  TensorFlow · Beth)*
- `key S_z`: Tau ·  pylab ·  PyQt ·  ACPI ·  ipc ·  Coconut · btc ·  cocoa  *(init: .BigInteger ·  cryptography · ryptography ·  Tatto ·  TensorFlow)*
- `key R`: ´s · -La ·  ® · roe · illion · -L · ’s · ')->  *(init: ian · OTHER · -related · ovo · .SE)*
- `key R_z`: ')-> · ´s · -La ·  ® · -L · -lite ·  Barney · roe  *(init: ian · .SE · FC · OTHER · ovo)*
- `query S`:  freaking ·  rampant ·  mostly ·  supposedly ·  badass ·  petty ·  hopefully ·  weird  *(init:  freaking ·  mainstream ·  supposedly ·  badass ·  supreme)*
- `query S_z`:  Portland ·  lightweight ·  semester ·  oppressed ·  spirituality ·  spirit ·  communion ·  lite  *(init: Regarding · .opensource ·  suppressing · posting · .cloudflare)*
- `query R`: abe · ITA ·  asian · landers ·  european · lander · ustralian ·  cannabis  *(init:  european ·  physical · raft · ustralian ·  :-\n)*
- `query R_z`: ITA · abe · landers ·  asian · ustralian ·  cannabis · .reddit · lander  *(init:  european ·  physical · raft ·  :-\n · ather)*

**Top keys:**

-  had originally been used by other compilers, aside from⟪ QB⟫. It
-  like this is the developers will model the look on⟪ Pandora⟫, which
- ⏎⏎Last quarter I pointed out the biggest difference between⟪ EA⟫ and Activ
- (Linnaeus, 1758)⏎⏎The⟪ Luna⟫ Moth
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
- Here's part of that discussion:⏎⏎Q: In⟪ CSP⟫ magazine earlier
-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  at making user interfaces. I've been⟦ using⟧  →   which is a music app.⟪ Mart⟫ell  (0.20, h11)
- .6 billion in debt and investors thanked⟦ ⟧  →   the biggest difference between EA and⟪ Activ⟫ision  (0.28, h11)
-  of Guillermo’s competitors currently only operating⟦ out⟧  →   nation’s headquarters were located from⟪ Guill⟫ermo  (0.21, h11)
- ac), is as close as we get⟦ to⟧  →   often musical abilities), she caught⟪ Arch⟫amb  (0.24, h11)
- I realized that if I was⟦ wiring⟧  →   at least) are wired for⟪ AC⟫,  (0.17, h11)
-  made, but it failed miserably.⟦ Seattle⟧  →  cent) lawsuit against the Seattle⟪ Seahawks⟫.⏎⏎  (0.39, h11)

### L14 kv6

#### L14 kv6 c64 (head h13) — work 0.053, rate 0.510 | cos(k, init)=0.28, cos(q, init)=0.49, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`:  rampant ·  rant ·  boast ·  staunch ·  goof ·  notion ·  pave ·  barrage  *(init:  trend ·  cater ·  trends ·  upt ·  sight)*
- `key S_z`:  cue ·  preset ·  timestep ·  enact ·  exempt ·  mismatch ·  bake ·  soak  *(init:  cater ·  upt ·  Trit ·  Sight ·  fit)*
- `key R`:  &# ·  `` · &# ·  \\$ · `` · \\_ ·  â · \x08  *(init: tog · t ·  vez ·  sedan · fully)*
- `key R_z`:  &# ·  `` · ё ·  \\$ ·  erectile · \\_ ·  â · ât  *(init: tog ·  sedan · ANGED · t ·  vez)*
- `query S`:  freaking ·  abound ·  basically ·  supposedly ·  vastly ·  largely ·  hopefully ·  squarely  *(init:  abound ·  basically ·  dictates ·  vastly ·  largely)*
- `query S_z`:  pedals ·  worldly ·  petty ·  caucus ·  eventual ·  tribal ·  illegally ·  divider  *(init:  makers · .are ·  Mistress ·  additions ·  areas)*
- `query R`:  suck ·  зап · ог · king · ...\n ·  ...\n · ++++++++ ·  Amazing  *(init:  behalf ·  pregnant ·  capable ·  able · aga)*
- `query R_z`:  suck ·  зап · ог · king ·  poss · ++++++++ ·  Amazing · ses  *(init:  behalf ·  capable ·  pregnant ·  able · aga)*

**Top keys:**

- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  to thrive due to the abundant supply of cheap timber⟪ paired⟫ with relatively
-  Luna Moth, Megan McCarty141.jpg⏎⟪Act⟫ias l
-  I turn and run off in the direction of the⟪ news⟫ tower.⏎
- ADOOP-1269⏎⏎DFS Scalability:⟪ nam⟫enode

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the willingness of restaurants to bring kids in⟦ has⟧  →   families." Family dining has changed⟪ dram⟫ati  (0.32, h13)
-  data structures already have their own lock.⟦ My⟧  →  1860 seconds.⏎⏎      My⟪ proposal⟫ is  (0.72, h13)
- ! Go! Here We Go! Rock⟦ Lee⟧  →   Wakatte Kurenai⟪ January⟫   (0.53, h13)
- "People don't search Youtube for veteran info⟦,"⟧  →   but for video sharing," said⟪ Carey⟫ Mart  (0.42, h13)
- 12018, as the scientists wrote in⟦ the⟧  →   University of Bern, in a⟪ statement⟫.  (0.63, h13)
-  The Week (August 3, ⟦201⟧  →   (August 3, ⟪201⟫3  (0.69, h12)

#### L14 kv6 c72 (head h13) — work 0.052, rate 0.437 | cos(k, init)=0.46, cos(q, init)=0.65, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`:  transaction ·  publication ·  Structure ·  ticket ·  cornerstone ·  trajectory · (character ·  participant  *(init: (character ·  message · \tmessage · structure · (file)*
- `key S_z`: .resource · (fixture ·  waypoint · _TEAM · (country · domain · .Region · particle  *(init: movie · (character · /message · message · (team)*
- `key R`: less · -wise · wise · mates · mate · swith · (s · able  *(init: -related · -based · sto · -oriented · osate)*
- `key R_z`: -wise · less · wise · mates · mate · swith · (s · sto  *(init: -based · -oriented · -related · -Based · sto)*
- `query S`:  freaking ·  looming ·  downright ·  abound ·  hopefully ·  supposedly ·  somehow ·  rampant  *(init:  freaking ·  looming ·  mainstream ·  basically ·  rampant)*
- `query S_z`:  unfit ·  upsetting ·  getpid ·  confuse ·  unthinkable ·  provoke ·  freaking · incoming  *(init:  civilian ·  homemade ·  own ·  popular ·  Pavilion)*
- `query R`: bage ·  whatever ·  every ·  humanity · 式 ·  foreign ·  cellul ·  daylight  *(init:  technological ·  physical ·  discrete ·  structural ·  multim)*
- `query R_z`: bage ·  whatever ·  ..."\n ·  the ·  daylight · 式 ·  humanity ·  every  *(init:  technological ·  physical ·  structural ·  discrete ·  multim)*

**Top keys:**

-  difference between these two concepts. In this analogy,⟪ activity⟫ is what
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
-  illness is small, can be a daunting task.⟪ Management⟫ will always
-  feels like a colic. Most often, sudden⟪ meal⟫-time swelling
-  two into the smoldering cauldron of⟪ leaf⟫ mediocr
- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
-  Eventually I just gave up.⏎⏎Playing games!⏎⏎Finally⟪ party⟫ time arrived
-  an interactive relationship among tourists, local businesses, and⟪ host⟫ governments and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  So, it is probably best to see⟦ how⟧  →   note: you should not take⟪ pain⟫kill  (0.27, h13)
-  about a VPN connection.⏎⏎share¦im⟦prove⟧  →   in advanced!!⏎⏎share¦im⟪prove⟫ this  (0.29, h13)
-  the more calories your body needs even while⟦ searching⟧  →   calories your body needs even while⟪ searching⟫.⏎⏎  (0.33, h13)
- 'll find more options.⏎⏎share¦im⟦prove⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.47, h13)
- , at what frequency.⏎⏎share¦im⟦prove⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.54, h13)
-  But with Martell TV, we can⟦ make⟧  →   of like Pandora, but for⟪ video⟫ sharing  (0.13, h13)

#### L14 kv6 c24 (head h12) — work 0.038, rate 0.350 | cos(k, init)=0.52, cos(q, init)=0.79, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`: “. ·  Stephan · …) ·  demo ·  Demo ·  founder ·  (?) · /demo  *(init: "\r\n\r\n\r\n · "\n\n\n · ."\r\n · ”。 · /\n\n\n)*
- `key S_z`: /demo · %. · “. · $result · 제 · \\: · Feat · *  *(init: 。 · ¦.\n · \ufeff\n ·  。 · -demo)*
- `key R`: 1 · \text · `` · 5 · ** · 200 ·  &# · 4  *(init: 10 · 1 · 3 · 200 · 11)*
- `key R_z`: 200 · 1 · 一个 · ACP · 5 · USD · 4 · ###  *(init: 10 · 3 · 200 · 1 · 11)*
- `query S`:  Seems ·  Doesn · ’ve ·  Yup ·  outf · ¯ ·  glitch ·  Yep  *(init:  Đ ·  Cro · .M ·  Р · .C)*
- `query S_z`: /? · ト · .em · +. · .How ·  Doesn ·  Didn ·  Ev  *(init: Dep ·  Ev ·  Đ ·  Emm · Opp)*
- `query R`: an · nt · ots · emia · uro · 2 · int · amp  *(init: amp · 2 · an · 1 · 3)*
- `query R_z`: nt · an · emia · thin · ots · tor · 00 · uf  *(init: amp · nt · 1 · 2 · an)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
- 's do it!' and then it happened". ⟪⏎⏎⟫Two guys
-  on common values, deep friendship and mutual respect.⏎⏎⏎⟪ ⟫ • United

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  that now has 65K views and⟦ ⟧  →   his upcoming album that now has⟪ ⟫65  (0.48, h12)
-  invokes (chooseTarget) takes only about⟦ ⟧  →  chooseTarget) takes only about⟪ ⟫97  (0.52, h12)
- ⏎⏎9 Answers 9⏎⏎up vote⟦ ⟧  →   Answers 9⏎⏎up vote⟪ ⟫2  (0.95, h12)
-  This month in December, we saw over⟦ ⟧  →   in December, we saw over⟪ ⟫500  (0.60, h12)
-  part of a single genus comprising only about⟦ ⟧  →   a single genus comprising only about⟪ ⟫100  (0.94, h12)
- ash let loose a belch (at⟦ ⟧  →   loose a belch (at⟪ ⟫3  (0.62, h12)

#### L14 kv6 c10 (head h12) — work 0.029, rate 0.494 | cos(k, init)=0.34, cos(q, init)=0.64, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`:  Was ·  was ·  does ·  is ·  Has ·  Be ·  may ·  did  *(init: Is · Are · "]= · Was ·  Is)*
- `key S_z`: は · が ·  WAS ·  does ·  Was ·  Does · —is · OULD  *(init: Is · Was · was · Are · _is)*
- `key R`: nt · htub · ́ · htag · /is · NT · ister · asts  *(init: nt ·  also ·  not ·  indeed ·  been)*
- `key R_z`: nt · \tbe · htub · /is · htag ·  technically · /w · NT  *(init: nt ·  also ·  not ·  been ·  become)*
- `query S`:  namely ·  staunch ·  freaking ·  thus ·  openly ·  whatsoever ·  resides ·  Mostly  *(init:  thus ·  angst ·  itself ·  stuff ·  whatsoever)*
- `query S_z`:  caves ·  Few ·  namely ·  eldest ·  cual ·  ALSO ·  resides ·  likewise  *(init: quelle ·  Others ·  cual ·  others · alars)*
- `query R`: \xa0 ·  reportedly · amp · /is ·  also ·  has ·  became ·  may  *(init:  may ·  might ·  will ·  would ·  could)*
- `query R_z`:  reportedly ·  also ·  became · /is ·  has · /w ·  may ·  can  *(init:  might ·  may ·  could ·  can ·  will)*

**Top keys:**

- .⏎⏎    Family and Genus⏎⏎    Orchids⟪ may⟫ be from
-  squirrel monkeys with frontal lesions is relevant here.⏎⏎5⟪ will⟫ be added
- The Daily Intake Calculators provided on this website⟪ have⟫ been prepared
-  It is also the shortest of all. One that⟪ could⟫ feel like
- /2012 -- Martell Brothers Studios, LLC⟪ is⟫ pleased to
-  Guillermo Furniture Store Concepts Paper Sonora, Mexico⟪ was⟫ the ideal
-  guys from the Dallas area cofounded a company that⟪ would⟫ exemplify
- _afe945920c_b (1)⏎⏎I⟪ will⟫ find a

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  television guide timeline. The mobile app can⟦ also⟧  →   timeline. The mobile app can⟪ also⟫ display  (0.36, h12)
-  torturing him slowly - which might just⟦ have⟧  →   him slowly - which might just⟪ have⟫ been  (0.62, h12)
-  GALANT.⏎⏎The GALANT A-leg⟦ can⟧  →  .⏎⏎The GALANT A-leg⟪ can⟫ reach  (0.50, h12)
-  of current times and the companies direct costs⟦ would⟧  →   times and the companies direct costs⟪ would⟫ decrease  (0.39, h12)
-  that he WORSHIPS it.⟦ We⟧  →   Shore movies. ⏎     We⟪ can⟫'t  (0.27, h12)
-  vast Orchidaceae family. L⟦ilies⟧  →   Genus⏎⏎    Orchids⟪ may⟫ be  (0.51, h12)

### L14 kv7

#### L14 kv7 c24 (head h15) — work 0.063, rate 0.499 | cos(k, init)=0.24, cos(q, init)=0.32, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  looming ·  hype ·  rampant ·  hefty ·  frontline ·  blockbuster ·  staunch ·  pervasive  *(init:  woman · round · onda · woman ·  america)*
- `key S_z`:  exempt ·  turnovers ·  exotic ·  Heal ·  Nacht ·  hotline · Paste ·  frontline  *(init:  america · round · woman ·  woman · Require)*
- `key R`:  &# · &# ·  `` · \x08 · `` · \u200b\n\n · \u200b ·  erectile  *(init: ught · .getParameter · idth · achat · ’s)*
- `key R_z`:  &# · .\n\n\n\n\n\n ·  erectile · &# · ё · \x08 ·  `` ·  ’  *(init: .getParameter · achat · ugh · ught ·  modèle)*
- `query S`:  abound ·  freaking ·  mainly ·  mostly ·  vastly ·  supposedly ·  somehow ·  nowadays  *(init:  freaking ·  abound ·  touted ·  supposedly ·  worldly)*
- `query S_z`:  alors ·  clipboard ·  của ·  worldly ·  propre ·  caucus ·  misma ·  hbox  *(init:  forth ·  holds ·  held ·  attaches ·  lays)*
- `query R`: \n · \n\n · \n\n\n · "\n\n · -\n · \r\n · ”\n\n · ()\n  *(init: \xa0 · \xa0\n · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0\xa0\xa0)*
- `query R_z`: \n · \n\n · \n\n\n · -\n · "\n\n · ”\n\n · ()\n · \r\n  *(init: \xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0\xa0\xa0 · \xa0\n)*

**Top keys:**

-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
-  as:"Communication and Individual Perception," in The Business⟪ Professor⟫, updated
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- (Redirected from Luna moth)⏎Jump to:⟪ navigation⟫, search
-  of this Issue⏎⏎⏎Page 29 of 75⟪⏎⏎⟫2 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  large families." Family dining has changed dram⟦ati⟧  →   achievements. Additionally, the res⟪-⟫ t  (0.31, h15)
- /⏎⏎Other suggestions?⏎⏎share¦improve⟦ this⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.32, h15)
- irected from Luna moth)⏎Jump to:⟦ navigation⟧  →   Luna moth)⏎Jump to:⟪ navigation⟫,  (0.85, h14)
-  I took clomid :) good luck x⟦⏎⏎⟧  →  ?⏎no reactions⏎⏎comments (⟪7⟫)⏎⏎  (0.43, h14)
- share¦improve this question⏎⏎9⟦ Answers⟧  →  improve this question⏎⏎9⟪ Answers⟫   (0.54, h14)
-  corner. Things kick off on Sunday August⟦ ⟧  →   (August 3, ⟪201⟫3  (0.38, h15)

#### L14 kv7 c95 (head h14) — work 0.058, rate 0.426 | cos(k, init)=0.63, cos(q, init)=0.88, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  W ·  P ·  T · :S · \tV ·  V ·  B · {T  *(init:  H ·  M · H · >H ·  W)*
- `key S_z`: .getP · [U · <B · "G · :P · .getZ · .getS · [G  *(init:  H ·  M ·  R ·  W ·  G)*
- `key R`: hill · -factor · igg · /V · teen · isan · iga · /F  *(init: igh · igg · itter · IVE · yr)*
- `key R_z`: hill · GV · -factor ·  "= · igg · iga ·  fois · teen  *(init: igh · igg · -wave · MIT · BL)*
- `query S`:  freaking ·  supposedly ·  basically ·  aforementioned ·  petty ·  allegedly ·  kinda ·  ironically  *(init:  freaking ·  petty ·  supposedly ·  abound ·  somehow)*
- `query S_z`:  visceral ·  jeder ·  pathetic ·  laughing ·  geen ·  vera ·  versa ·  supernatural  *(init:  McKenzie · Personally ·  essa ·  ozone ·  Said)*
- `query R`: (-- · "crypto · ajaran ·  multi ·  virtually · puts · :null ·  bip  *(init: ****\n · "crypto · puts ·  diz · GLOBALS)*
- `query R_z`: (-- · "crypto · ajaran ·  virtually ·  multi · :null · otta · sch  *(init: ****\n · "crypto · puts · adies ·  diz)*

**Top keys:**

-  little things can go a long way for parents.⟪ Six⟫ty-seven
-  expert, you'll hear plenty of questions about the⟪ First⟫ Amendment over
-  LinkedIn.⏎⏎The best way to appreciate the value of⟪ End⟫orsements
-  you? Probably you were under the influence of a⟪ Uran⟫us transit
-  did) with bumping the share value.⏎⏎V⟪iv⟫endi isn
- !"⏎I call after her before returning my attention to⟪ H⟫aze.⏎⏎
- . I'm the cofounder of a product called⟪ Y⟫ippie
-  try, Google is indestructible, but the⟪ Pre⟫search team

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- :42⏎never heard of the term⟦ "⟧  →  ¦improve this answer⏎⟪Back⟫testing  (0.27, h14)
-  in a social club. And there is⟦ no⟧  →   hear plenty of questions about the⟪ First⟫ Amendment  (0.77, h14)
-  in 3,000) or slipping⟦ (⟧  →  ,000), storm-related (⟪1⟫ in  (0.33, h14)
-  Hockey Canada beat stop using that phrase "⟦Canadian⟧  →   during a feature on the Canadian⟪ under⟫-  (0.68, h14)
- ? Choose a Jupiter transit. Carry out⟦ the⟧  →   balance the transits to your⟪ Moon⟫ and  (0.22, h14)
-  we are not equipped for this.⏎⏎It⟦’s⟧  →  we are doomed. It’s⟪ Ch⟫az  (0.45, h14)

#### L14 kv7 c30 (head h15) — work 0.047, rate 0.441 | cos(k, init)=0.64, cos(q, init)=0.88, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  ())\n ·  😉\n\n · \n   \n · \u200b\n\n · ._\n\n · .")\r\n ·  Deng ·  ;)\n\n  *(init: ."""\n\n · ."\r\n · ."""\n · """\r\n\r\n · """\n)*
- `key S_z`:  ())\n · .")\r\n ·  ()\n\n ·  **\n ·  $\n\n ·  ¦\n\n ·  >\n\n · **\n\n  *(init: .*\n\n · .”\n · .")]\n · :\r\n\r\n ·  ?>\n\n)*
- `key R`: \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0 · \xa0\xa0 ·     · \xa0\xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\n · \xa0\xa0\xa0\xa0  *(init:     · The · What · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 ·        )*
- `key R_z`: \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 ·     · \xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0 · \xa0\xa0\xa0 · mq · kö · This  *(init:     · The · What · If · After)*
- `query S`:  priceless ·  itself ·  fuss ·  miscellaneous ·  impatient ·  painful ·  stuff ·  abound  *(init:  stuff ·  itself ·  priceless ·  nasty ·  somehow)*
- `query S_z`:  sund · _print ·  inj ·  outpatient ·  мат · pictured ·  meantime ·  itself  *(init:  mover ·  Mouth ·  meantime · _mem ·  cares)*
- `query R`: \n · \n\n · \r\n · \n\n\n\n · \n\n\n · "\n · \xa0\n · ()\n  *(init: \n · \n\n · \n\n\n · \r\n · \n\n\n\n)*
- `query R_z`: \n · \n\n · \r\n · \n\n\n\n · "\n · ()\n · '\n · )\n  *(init: \n · \n\n · \n\n\n\n · \r\n · \n\n\n)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
-  evolving into informed, innovative, and insightful decision-making⟪.⏎⏎⟫For those
- 's do it!' and then it happened". ⟪⏎⏎⟫Two guys
- , they would continue to prioritize cybersecurity and data privacy⟪.⏎⏎⟫Looking back
-  Free Speech, and Other Things People Don't Get⟪⏎⏎⟫By William

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  15 '13 at 12:⟦42⟧  →   the 2-minute tour ×⟪⏎⏎⟫In  (0.21, h15)
-  of Living in a Solar-Powered Tiny⟦ House⟧  →   A Solar-Powered Tiny House⟪⏎⏎⟫Part  (0.33, h15)
-  be that person they look up to".⟦ ⟧  →   and then it happened". ⟪⏎⏎⟫Two  (0.60, h15)
-  energy requirements:⏎⏎Example Energy Needs Example Energy⟦ Needs⟧  →  Calculate your Daily Intake Needs⟪⏎⏎⟫Use  (0.10, h15)
-  This is asset management for your data.⟦ ⟧  →   innovative, and insightful decision-making⟪.⏎⏎⟫For  (0.19, h15)
-  4 '09 at 19:⟦10⟧  →   the 2-minute tour ×⟪⏎⏎⟫I  (0.53, h15)

#### L14 kv7 c127 (head h14) — work 0.027, rate 0.517 | cos(k, init)=0.06, cos(q, init)=0.19, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  interesting ·  company · interesting ·  officially ·  unfortunately ·  general ·  concept ·  centerpiece  *(init:  repository ·  almost ·  Russia ·  rather ·  obscure)*
- `key S_z`: beans · 产品 · -tools · projects · interesting · contacts · -release · -anchor  *(init:  repository ·  brace ·  mitt ·  enclosing ·  incarnation)*
- `key R`: lut · [[ · rastructure · 立 · ivities · nbsp ·  <![ · Two  *(init: phans · ces · cott · hole · rone)*
- `key R_z`: rastructure · Two · [[ · lut · 立 · ivities · cies · atrice  *(init: phans · ces · cott · hole · -hole)*
- `query S`: """\r\n\r\n · ()))\n\n · ')\r\n\r\n · """\n\n · """\n · ,F · ."""\n · .H  *(init: ()))\n\n · """\r\n\r\n · ')\r\n\r\n · ])\r\n\r\n · ))\r\n\r\n)*
- `query S_z`: olumn · .SP · OUNT · ols · _table · ד · ol · ,F  *(init: .Ad · ROUND · Pet · IST · _DS)*
- `query R`: Ã · ORB · ерж · u ·  Pence ·  Bodies ·  Kontakt · P  *(init: aside ·  rep ·  aside · – · jab)*
- `query R_z`: A · P · _A ·  Bodies · u · t ·  Pence · -messages  *(init: aside ·  besides ·  op ·  aside ·  with)*

**Top keys:**

-  We ⏎      will be telling you of the LET⟪ command⟫. That
- Each cell must keep millions of protein molecules properly⟪ functional⟫ and avoid
- 360i, where he develops social media and mobile⟪ programs⟫ for marketers
-  a local high school student for their academic and athletic⟪ achievements⟫. Additionally
- Salivary Stones⏎⏎Salivary stones are⟪ present⟫ in about
-  console hack⏎⏎⏎⏎  • IKEA LACK TV⟪ unit⟫. ($
- 8, American President Truman extended recognition to the new⟪ state⟫, the
- -field gel electrophoresis (PFGE)⟪ analysis⟫ (2

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  as speaking, writing, reading and calculating⟦.⟧  →   the center where most thinking takes⟪ place⟫.  (0.43, h15)
-  shaken or beaten, it unravels⟦.⟧  →   small, can be a daunting⟪ task⟫.  (0.17, h15)
-  most stones are asymptomatic. Most stones⟦ (⟧  →   population though most stones are asympt⟪omatic⟫.  (0.51, h15)
- , shama, refer to "peace⟦"⟧  →  ama, refer to "peace⟪"⟫ and  (0.31, h15)
-  species that grow in a range of habitats⟦.⟧  →   that set them apart from each⟪ other⟫ and  (0.63, h15)
-  isolates are truly related” (1⟦)⟧  →   such isolates are truly related⟪”⟫ (  (0.32, h15)

