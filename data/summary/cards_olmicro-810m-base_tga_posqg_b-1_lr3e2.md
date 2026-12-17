# Stage 4 Unit Cards: allenai/olmicro-810m-base — `tga_posqg_b-1_lr3e2`

Frozen pre-norm SiLU DGA (NoPE), 64 held-out DCLM docs. Each featured unit shows its S-lens & R-lens weight reads (trained vs. ICA init, with cosines in the residual metric), its top key firings `⟪ ⟫`, and its top attention events `⟦query⟧ → ⟪key⟫`.

## Per-layer population summary (student forward pass)

| layer | firing rate (z > b) | key PR | work PR |
|---|---:|---:|---:|
| L4 | 0.847 | 33.2 | 25.8 |
| L9 | 0.847 | 33.4 | 25.1 |
| L14 | 0.842 | 35.8 | 23.0 |

## Featured units (top by work share per KV head)

### L4 kv0

#### L4 kv0 c28 (head h0) — work 0.016, rate 0.845 | cos(k, init)=0.46, cos(q, init)=0.83, cos(k, q)=+0.37

**Lens reads (trained; init in parentheses):**

- `key S`:  JAN ·  Trilogy ·  disparate ·  Thesis ·  thesis · ILT · uably · éal  *(init:  Jetzt ·  Saves ·  € · _UPDATE · ']>)*
- `key S_z`:  JAN · éal · ILT · éo · epend · >Title · Dating ·  Trilogy  *(init:  Jetzt ·  Wanted · ']> ·  Saves ·  alles)*
- `key R`: \r\n · : · nan · pitch · ronym · /L ·  —\n\n ·  substr  *(init: \n · \r\n · : · \n\n · </)*
- `key R_z`:  nan ·  Apr · \r\n ·  Personal · pitch · nan · : · \r\n\r\n  *(init: : · \r\n · \n ·  ship ·  Dock)*
- `query S`:  today ·  soon ·  Soon ·  Society ·  Today ·  recently ·  bliss · Soon  *(init:  world ·  beautiful ·  homeland ·  fauna ·  kinds)*
- `query S_z`:  Society · ENTS · ociety · _SELF · }\r\n · _patch · /? ·  ?>  *(init: \xading ·  newly ·  freely ·  fauna ·  ripe)*
- `query R`: ETA · <![ · suit · \xa0\n · Â · PEAR ·  â · ức  *(init: (OP ·  ---\n ·  Interviews · ransition · /meta)*
- `query R_z`: （ ·  lur · PEAR ·  \u200b ·  Dys · Pes · (OP ·  halo  *(init: （ ·  ---\n · <!-- · (OP · ---\n\n)*

**Top keys:**

-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
- -21, 2015 Portland, OR⏎⏎⟪Center⟫ for Problem
-  as:"Communication and Individual Perception," in The Business⟪ Professor⟫, updated
-  2014⏎⏎Sisterhood of the World⟪ Blog⟫gers Award
- 3⏎    5020 Bergen⏎⏎prote⟪ome⟫ d
-  lights are on⏎⏎What's Happening⏎⏎The⟪ Biggest⟫ Stories Of
-  Page⏎Add New Page Talk0⏎⏎⏎Transpersonal⟪ Psychology⟫: Integral

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  justice. This is what the police represent⟦.⏎⏎⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.31, h0)
- . ⏎⏎My group is interested in⟦ how⟧  →   and control of proteostasis⟪⏎⏎⟫Each  (0.44, h1)
-  otherwise it looks comical - and II⟦4⟧  →  8⏎⏎Why Indian Idol ⟪4⟫ is  (0.72, h1)
-  would continue to prioritize cybersecurity and data privacy⟦.⏎⏎⟧  →  rief of Year 2018⟪⏎⏎⟫As  (0.16, h1)
-  for black holes of stellar mass or greater⟦.⏎⟧  →   2011⏎⏎Black Hole⟪⏎⏎⟫A  (0.38, h0)
- Add New Page Talk0⏎⏎⏎Transpersonal⟦ Psychology⟧  →   Page Talk0⏎⏎⏎Transpersonal⟪ Psychology⟫:  (0.61, h0)

#### L4 kv0 c50 (head h1) — work 0.016, rate 0.912 | cos(k, init)=0.59, cos(q, init)=0.68, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`: nThe ·  The · The · >The · :The · .The ·  the · \tThe  *(init:  The · The ·  the · .The · \tThe)*
- `key S_z`: tbody ·  The · The · nThe · }', ·  the · する · aste  *(init:  the ·  The · The · the ·  THE)*
- `key R`:  said ·  whole ·  humble ·  where · ild ·  he ·  really ·  pretty  *(init: ideos ·  moreover · oretical · ("__ · ェ)*
- `key R_z`:  said ·  pretty ·  humble ·  where · ]()\n ·  whole ·  genuinely ·  Dawn  *(init: ("__ ·  MY · /");\n · ideos · /")\n)*
- `query S`:  mansion ·  hometown ·  shrine ·  rituals ·  majestic ·  headquarters ·  cities ·  invading  *(init:  migrant ·  shards ·  protr ·  draining ·  spacious)*
- `query S_z`:  puberty ·  mansion ·  Shard ·  hometown ·  invading ·  rituals ·  indoor ·  majestic  *(init:  magna ·  shards ·  migrant ·  protr ·  backlight)*
- `query R`:  and · less · -of · -ass ·  overs · -g · /sp · ,  *(init:  and ·  by ·  from ·  for · ,)*
- `query R_z`: -g · -ass · -in · -making · -of · /sp ·  overs · /j  *(init:  and ·  for ·  by ·  to ·  from)*

**Top keys:**

-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  we could face if emissions continue to grow unchecked.⏎⏎⟪The⟫ effects of
- hi ("concentration") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan term

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Brave New World, titled A Brave New⟦ World⟧  →  ⟪Tag⟫ Archives  (0.45, h0)
-  to me?⏎⏎⏎⏎⏎⏎A and B are two⟦ taps⟧  →  ?⏎⏎⏎⏎⏎⏎A and B are two⟪ taps⟫ which  (0.96, h1)
-  change in your job, such as your⟦ business⟧  →  ⟪Have⟫ you  (0.41, h0)
-  flowers consist of three petals and three sep⟦als⟧  →   of three petals and three sep⟪als⟫.  (0.89, h1)
- Nirvāna · Three Jew⟦els⟧  →  vāna · Three Jew⟪els⟫⏎⏎  (0.99, h1)
-  socially impactful disorders - Alzheimer’s disease and⟦ Parkinson⟧  →  ⟪•⟫ E  (0.25, h0)

#### L4 kv0 c108 (head h1) — work 0.015, rate 0.840 | cos(k, init)=0.48, cos(q, init)=0.63, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`:  agricultural ·  woodland ·  agriculture ·  crystals ·  fermented ·  elemental ·  millennia ·  cultivation  *(init:  parfait ·  dri ·  HDF ·  garg ·  Perf)*
- `key S_z`:  fermented ·  woodland ·  botanical ·  Madagascar ·  Alpine ·  Celtic ·  amplified ·  serr  *(init:  parfait ·  garg ·  tqdm ·  _: ·  trab)*
- `key R`: ists · rchive · —an · —a · grass · ist ·  Advanced · idd  *(init:  REALLY · ́ · -esque ·  break · -ish)*
- `key R_z`: —an · —a · ists · rchive ·  Advanced · —one · enerative ·  tar  *(init:  REALLY · -esque · -ish ·  Adv · Andy)*
- `query S`:  RNA ·  agricultural ·  agriculture ·  forests ·  magical · forest · .group · Natural  *(init:  forests ·  floors ·  metabolism ·  agriculture ·  rivers)*
- `query S_z`: .group · trees · AGMA · ,% ·  RNA · forest · Natural · park  *(init:  metabolism ·  grinding ·  floors ·  subtree ·  dungeons)*
- `query R`: worker ·  and · workers · lider ·  centuries ·  worker ·  And · ville  *(init:  (/ · /sl ·  while · icz · /tab)*
- `query R_z`: worker · workers · eneration ·  Elim ·  caused ·  enabled ·  woodland · Addon  *(init:  while · /sl ·  (/ ·  worker · -workers)*

**Top keys:**

-  flowers.⏎⏎    Family and Genus⏎⏎    Orch⟪ids⟫ may be
-  and Cocktails⏎⏎Information on the use of egg⟪ whites⟫ in cocktail
-  similarity than is reliably provided by single-enzyme PF⟪GE⟫ is necessary
- ," comprises a suite, type or style of Buddhist⟪ meditation⟫ or concentration
-  beans. They have been dubbed “the natural Cl⟪omid⟫,”⏎
-  allure of the ocean and its ecology. As fish⟪ farming⟫ continues to
-  a hundred ways to go crazy and be diagnosed as⟪ schizophren⟫ic.
- astia breast growth⏎⏎Physiologic gyn⟪ecom⟫astia

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  like Clomid; Soya Isofl⟦av⟧  →    • Soya Isofl⟪av⟫ones  (0.40, h1)
-  Solar-Powered Tiny House⏎⏎Solar-P⟦owered⟧  →   dream of living in a solar⟪-powered⟫ tiny  (0.15, h1)
- 30% busy. Profiling the nam⟦en⟧  →   node cluster and measuring namen⟪ode⟫ performance  (0.37, h1)
- ) (2022). The Nuclear P⟦ore⟧  →  rl1 is required for nuclear⟪ pore⟫ complex  (0.81, h1)
-  unpredictable?⏎⏎Often times a transit of Uran⟦us⟧  →  Often times a transit of Uran⟪us⟫ will  (0.51, h1)
- 2. What is Presearch?⏎⏎Pre⟦search⟧  →   use the search engine of Pre⟪search⟫.⏎⏎  (0.77, h1)

#### L4 kv0 c84 (head h0) — work 0.014, rate 0.829 | cos(k, init)=0.70, cos(q, init)=0.78, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`:  webpage · blings · _svg ·  rant ·  Links ·  GDPR ·  angst ·  Accordingly  *(init: ?>\n\n · _svg ·  Worm · ;"></ · })\n\n\n)*
- `key S_z`: blings · _svg ·  webpage ·  Links ·  ^^ · ++++++++++++++++ · .svg ·  Yug  *(init: ;"></ · puties · ~= · _svg · blings)*
- `key R`: :// ·  badge · \n\n\n\n\n\n\n · urls ·  ;)\n\n ·  badges ·  inspiration ·  URLs  *(init:  Teen ·  badges · RID ·  inspiration · tes)*
- `key R_z`:  ;)\n\n ·  URLs · :// · urls ·  badge ·  inspiration ·  badges · \n\n\n\n\n\n\n  *(init:  Teen ·  badges ·  URLs ·  inspiration · RID)*
- `query S`:  🙂\n\n ·  comment ·  😉\n\n · \r\n\r\n\r\n ·  However ·  comments ·  \n \n ·  listed  *(init:  comments ·  comment ·  article · :</ ·  jeg)*
- `query S_z`: \r\n\r\n\r\n ·  \xa0 · \n\n\n\n\n\n\n\n\n · #\n ·  \n \n ·  🙂\n\n ·  }\n ·  #\r\n  *(init: :</ ·  comments ·  Comments ·  BELOW ·  comment)*
- `query R`:  Serial · serial · hal ·  futuro · bian · ubar · panic · uned  *(init: ettel · )' · tran ·  synopsis ·  Vita)*
- `query R_z`:  Editorial ·  Serial · Keywords ·  Apr ·  Vita ·  NN · bian · ubar  *(init:  Vita · )' · _bold ·  Contributor · ettel)*

**Top keys:**

-  the awesome Home Power magazine. You'll see Ben⟪'s⟫ responses 
-  acknowledgement to the Princeton Bio Brain Center for permission to⟪ reprint⟫.⏎Following
-  Aoitenshi⏎⏎« Prev Chapter ¦ Main⟪ Page⟫⏎⏎Chapter
-  at the top of this page. I've repost⟪ed⟫ it below
- this wiki⏎Add New Page⏎Add New Page⟪ Talk⟫0⏎⏎⏎
-  has a challenge out to which I actually want to⟪ post⟫ a response
-  University at Albany, SUNY⏎Site Menu �⟪�⟫⏎⏎Cr
- 2015.⏎⏎All posts will be moved to my⟪ tumblr⟫ page:⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  data you need, at what frequency.⏎⏎⟦share⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.11, h0)
- 43 pages.⏎Academic literature review⏎⟦ ⟧  →  ⏎⏎Academic article⏎ ⟪ •⟫ Show  (0.21, h0)
-  simply allow RDC connections locally.⏎⏎share⟦¦⟧  →  .⏎⏎Thanks in advanced!!⏎⏎share⟪¦⟫im  (0.38, h1)
- , you'll find more options.⏎⏎share⟦¦⟧  →   without any data loss.⏎⏎share⟪¦⟫im  (0.57, h1)
-  thank you, Indian Idol!⏎⏎⏎megan⟦ said⟧  →   mean thank you, Indian Idol⟪!⏎⏎⏎⟫m  (0.17, h0)
-  this page. I've reposted it⟦ below⟧  →  . I've reposted it⟪ below⟫.⏎⏎  (0.76, h1)

### L4 kv1

#### L4 kv1 c30 (head h3) — work 0.025, rate 0.856 | cos(k, init)=0.46, cos(q, init)=0.46, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe ·  precious ·  the ·  The ·  ensuing ·  \u200b\u200b ·  ideally · nThe  *(init: tbody · nThe ·  The ·  quint · The)*
- `key S_z`:  the ·  ensuing ·  The ·  it ·  \u200b\u200b · 、、 · \tthe · Neither  *(init:  The ·  the · tbody · The · nThe)*
- `key R`:  ourselves ·  general ·  preliminary ·  herself ·  newIndex · )L ·  himself ·  trivial  *(init:  now ·  newIndex ·  what ·  there ·  recent)*
- `key R_z`:  newIndex · uplicate ·  trivial ·  preliminary · .')\n · )L ·  ourselves ·  general  *(init:  what ·  newIndex ·  now ·  humble ·  there)*
- `query S`:  upstream · -character ·  core ·  Sim · artic ·  compensate · Reporter ·  trib  *(init:  regional ·  narrow ·  Region ·  Regional · Regional)*
- `query S_z`: Reporter · -character · (download · artic ·  Levy · -core · azzi ·  upstream  *(init:  regional · /general ·  narrow ·  privately ·  SMALL)*
- `query R`:  $( ·  ¦ · -S · : · ... · \n\n · /C ·  dies  *(init:  and ·  either · , · -sub ·  this)*
- `query R_z`: -S ·  $( · /C ·  ¦ · -D · -sub · /s · :  *(init:  and · , ·  this ·  it · -sub)*

**Top keys:**

-  take to address the problem and to evaluate responses.⟪ The⟫ guide addresses
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  events, such as heat waves and droughts.⟪ The⟫ new investigation
- , meaning bringing their food to the table quickly.⟪ The⟫ little things
-  one of the most prominent in exploiting human weaknesses.⟪ The⟫ modus
-  the poisonous smoke toward the door of the bedroom.⟪ The⟫ handle was

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 3⏎    5020 Bergen⏎⏎⟦pro⟧  →  ⟪•⟫ E  (0.77, h3)
- Brazil edition only)⏎  4.⟦ Stard⟧  →  ⟪K⟫ur  (0.72, h3)
-  Professor, updated September 29, ⟦201⟧  →  ⟪Communication⟫ and  (0.39, h3)
-  get massive with cellulite are the previous⟦.⟧  →   belly fat to the key.⟪ As⟫ a  (0.22, h3)
-  the mirror. From Equation 3.⟦ Smith⟧  →  ⟪Gain⟫ up  (0.62, h3)
- ?⏎⏎⏎Angel Abcede, Senior Editor/T⟦ob⟧  →  ⟪What⟫ Are  (0.77, h3)

#### L4 kv1 c127 (head h3) — work 0.024, rate 0.846 | cos(k, init)=0.03, cos(q, init)=-0.08, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  authors ·  comment ·  article ·  commentators ·  However ·  testimony ·  Thus ·  cite  *(init: ento ·  showcase ·  Perez · .namespace ·  mais)*
- `key S_z`:  authors ·  comment · Publication ·  article · >Note ·  Brief · /questions · Copyright  *(init: .namespace ·  mais · ento · Filed · .driver)*
- `key R`: \n\n · : · :\n\n · -summary ·  where · :\\ · \n · ,  *(init:  some · chein · iana ·  onto · aysia)*
- `key R_z`: \n\n · : ·  QU ·  work · :\\ · oses ·  help ·  quarters  *(init:  SOME ·  some ·  aw ·  rel ·  occasionally)*
- `query S`: Terms ·  gab · usual · closed ·  occupies ·  subscribe ·  lawyers ·  Terms  *(init:  Ş ·  Plex ·  Hern · DIC · retain)*
- `query S_z`: Terms · closed · _errno · orizontal ·  subscribe · usual · _bridge ·  **************************************************************************  *(init:  Disqus ·  Hern · ("../../ · ¢ · і)*
- `query R`:  below ·  Below ·  above · -power · Below · lement ·  and · comed  *(init: /-- · ể · ir · rias · _busy)*
- `query R_z`:  below ·  Below ·  above · Below ·  olan · -power ·  precipitation · comed  *(init: .Select · _busy ·  Melbourne ·  skilled ·  Mic)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  your link it does not sound applicable at all.⟪ The⟫ market cares
- hi ("concentration") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan term
-  the surface, it sounds complex and cumbersome, but⟪ the⟫ end product
-  know, it's not exactly an insane argument.⟪ In⟫ fact,
-  John Michell and Pierre-Simon Laplace.⟪ The⟫ first modern

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  was made, but it failed miserably⟦.⟧  →   not exactly an insane argument.⟪ In⟫ fact  (0.21, h3)
-  the original cluster remains unclear, nor do⟦ we⟧  →   cluster remains unclear, nor do⟪ we⟫ know  (0.63, h3)
-  the use of anti-inflammatory painkillers⟦.⟧  →   side-effects and cautions.⟪ For⟫ example  (0.29, h3)
- 43 pages.⏎Academic literature review⏎⟦ ⟧  →  ⏎⏎Academic article⏎ ⟪ •⟫ Show  (0.95, h3)
- 's not provable using this specific reference⟦.⏎⏎⟧  →   always be through private charity.⏎⏎⟪However⟫,  (0.30, h3)
-  authority for managing the nation’s marine fisheries⟦.”⟧  →   invasive species and spread disease.”⟪ While⟫ the  (0.74, h3)

#### L4 kv1 c33 (head h3) — work 0.018, rate 0.864 | cos(k, init)=0.34, cos(q, init)=0.27, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`: roit · uate · nge · ril · rell · uating · shr · war  *(init: pery · modation · urrect · imitive · ipheral)*
- `key S_z`: roit · ate · ers · uate · uation · uating · urs · ing  *(init: pery · ated · eous · ates · ate)*
- `key R`:  and · stant · verted · , · : · sem ·  tells · ini  *(init: xic · theless · oard · omm · hest)*
- `key R_z`:  and · , · stant ·  tells · sem · :. ·  when · -esque  *(init: -destruct ·  bord ·  MOS · _COM ·  texas)*
- `query S`: \tthe ·  Bright ·  twenty ·  Turn ·  CAN ·  Hard ·  BT ·  inter  *(init:  Gran ·  GR · Gran · Burn · Four)*
- `query S_z`:  Turn · \tthe ·  CAN ·  BT · \twith ·  ram ·  br ·  Bright  *(init: rom ·  Rec · -gr · (con · Recogn)*
- `query R`: o ·  best ·  least ·  closest · , · ers · ters · ...\n  *(init: er · ance · age · o · avel)*
- `query R_z`:  best · o ·  closest ·  least · , · -g · ters ·  sub  *(init: er · ance · ative · avel · als)*

**Top keys:**

-  ‘civilian’ contractors. The Palanqu⟪ero⟫ air base
-  series on game writing on Wednesday, yet Chuck Wend⟪ig⟫ has a
- ! An evil ⏎      command from the epitim⟪y⟫ of H
- , toys, etc.," says Darren Trist⟪ano⟫, executive
-  change my clothes, and I head towards Fure⟪ai⟫ Park.⏎⏎
-  almost as if Taylor Hall is to John Tava⟪res⟫ as M
-  hard to resist⏎⏎Gabrielle Marion-Riv⟪ard⟫ and Alexandre
- ⏎  • Visitor Address⏎    Thormø⟪hl⟫ens gate

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- orl of three sepals and a⟦ wh⟧  →   orchid flowers contain a wh⟪or⟫l  (0.66, h3)
-  a new issue is called a “pre⟦under⟧  →   on mutual ground.⏎⏎Preunder⟪standing⟫ –  (0.90, h3)
-  to be a backup for injury-prone⟦ Fur⟧  →   decline.⏎⏎Rafael Fur⟪cal⟫ is  (0.93, h3)
- ian and building another major airport in Cap⟦ Hait⟧  →  au Prince to Cap Hait⟪ian⟫ and  (0.94, h3)
-  drinks, as well as desserts," Tr⟦ist⟧  →  .," says Darren Trist⟪ano⟫,  (0.91, h3)
- eriously, anything you read about T⟦ava⟧  →   Hall is to John Tava⟪res⟫ as  (0.88, h3)

#### L4 kv1 c41 (head h2) — work 0.017, rate 0.835 | cos(k, init)=0.33, cos(q, init)=0.67, cos(k, q)=+0.51

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  today · hope · Yet ·  Man ·  Today ·  tonight · Man  *(init:  Embed ·  Additional · iphertext · Additional · threads)*
- `key S_z`:  \xa0 · Wiki · UNK · @mail · page ·  Authors · }@ ·  Man  *(init:  Embed · threads · iphertext ·  Additional ·  Edited)*
- `key R`:  fut · async · strap · :\n\n\n · assy · ptime · atitude ·  Collabor  *(init:  reality ·  ¦\n\n ·  Editorial ·  Reality · a)*
- `key R_z`: async · :\n\n\n\n\n\n ·  Collabor · (async ·  fut · .ptr · atitude ·  UTC  *(init:  reality ·  ¦\n\n ·  Editorial ·  thi ·  On)*
- `query S`:  soon ·  yesterday ·  spotlight ·  today ·  Soon ·  tonight ·  finally ·  hopefully  *(init:  yesterday ·  soon ·  today ·  Yesterday ·  spotlight)*
- `query S_z`: .only ·  spotlight · yaml ·  \xa0 ·  NEWS ·  soon ·  Soon · Only  *(init:  yesterday · .News ·  NEWS ·  Yesterday ·  finally)*
- `query R`: \n\n ·  ¦ ·  dét · ¦$ · snap · ¦\n\n ·  —\n\n · :  *(init:  Post · : · Post · tri · \n)*
- `query R_z`: \n\n ·  ¦ · $\n\n · FR · GR · ¦\n\n ·  ¦\n\n ·  dét  *(init:  molded · : ·  After ·  Post · ¦\n)*

**Top keys:**

-  OR⏎⏎Center for Problem-Oriented Policing⟪⏎⏎⟫Powerd
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
-  For LinkedIn's Endorsements⏎⏎David Berkowitz⟪ is⟫ vice president
- ⏎⏎Sisterhood of the World Bloggers Award⟪⏎⏎⟫I was
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
-  <<⏎⏎Shiritsu Ebisu Chuugaku⟪ –⟫ Go!
- The lights are on⏎⏎What's Happening⏎⏎⟪The⟫ Biggest Stories
- 211 Oct / Nov 2009⏎⏎Pin It⟪⏎⏎⟫FRFI

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.99, h2)
- -forecasting/⏎⏎Other suggestions?⏎⏎share⟦¦⟧  →  ing/⏎⏎Other suggestions?⏎⏎share⟪¦⟫im  (0.67, h2)
-  and 27 kgs. Of rice⟦?⏎⏎⏎⏎⟧  →  27 kgs. Of rice⟪?⏎⏎⏎⏎⟫⏎⏎⏎  (0.76, h2)
- _afe945920c_b (1⟦)⏎⏎⟧  →  945920c_b (1⟪)⏎⏎⟫I  (0.90, h2)
- , I mean thank you, Indian Idol⟦!⏎⏎⏎⟧  →   mean thank you, Indian Idol⟪!⏎⏎⏎⟫m  (0.57, h2)
- , such as calling foreign. will be⟦ updated⟧  →   as calling foreign. will be⟪ updated⟫ as  (0.25, h2)

### L4 kv2

#### L4 kv2 c70 (head h4) — work 0.027, rate 0.868 | cos(k, init)=0.66, cos(q, init)=0.84, cos(k, q)=+0.44

**Lens reads (trained; init in parentheses):**

- `key S`: .\n\n\n\n · \n  \n · .\r\n\r\n · }\r\n\r\n · .\n\n\n\n\n · .”\n\n\n\n · \n\n\n\n · )\n\n\n\n  *(init: )\n\n\n\n · \n\n\n\n · .\n\n\n\n · ')\n\n\n\n · "};\n\n)*
- `key S_z`: `;\n · \n  \n · 。\n · .\r\n\r\n · .\n\n\n\n · ?;\n\n · `\n\n ·  ();\n  *(init:  '';\n\n · `;\n\n · .\n\n\n\n · `\n\n · >;\n)*
- `key R`:  \xa0 \xa0 · -law · kar · \u200b\n\n ·  Conclusion · \ufeff\n · umbs · \xa0  *(init:  Sofa ·  Naturally · lean ·  \xa0 \xa0 · oop)*
- `key R_z`: -law · kar ·  Chow ·  Conclusion · Conclusion · umbs ·  \\\n\n · .sn  *(init:  Naturally ·  yok · Remark ·  \xa0 \xa0 ·  independently)*
- `query S`: \t   \n · __))\n · \t\t\n\t\t\n ·                 \r\n · [\n · \n                \n ·           \n ·           \r\n  *(init: \t   \n ·           \r\n · \n                \n · \t\t\t\t\t\t\t\n · \t\t\t\n)*
- `query S_z`: __))\n · ();\n · (),\r\n · ,\r\n · ++){\n ·                 \r\n · (\r\n · \n                \n  *(init:                 \r\n · \t\t\t\t\r\n · \t\t\t\t\t\t\t\n · \t\t\n ·           \r\n)*
- `query R`: meld · alle ·  Implementation · ONY ·  Your ·  Implement ·  Yours ·  nickel  *(init: alle ·  yourselves ·  Your ·  myself ·  :\n\n)*
- `query R_z`:  nickel · .setY · 91 ·  Guitar ·  Implementation ·  ":: ·  insider ·  Uncle  *(init: 91 · alle ·  nickel · •\n\n ·  Moving)*

**Top keys:**

-  save him from the barbaric deviation of his philosophy⟪.⏎⏎⏎⟫anilk
- , tulips, onions and the true lilies⟪.⏎⏎⏎⟫    Lily
-  email address has changed to⏎⏎Thanks lovelies⟪!⏎⏎⏎⟫Saturday,
-  to talk about how to earn cryptocurrencies, firewood⟪.⏎⏎⏎⟫2.
-  burrp, I mean thank you, Indian Idol⟪!⏎⏎⏎⟫megan
- ization of rational discourse is exploited in modern dictatorships⟪:⏎⏎⏎⟫And from
-  But they are mourning his loss of "free speech⟪."⏎⏎⏎⟫Yeah,
-  tea and 27 kgs. Of rice?⏎⏎⏎⏎⟪⏎⏎⏎⟫548 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  from the barbaric deviation of his philosophy⟦.⏎⏎⏎⟧  →   barbaric deviation of his philosophy⟪.⏎⏎⏎⟫an  (0.97, h4)
- ips, onions and the true lilies⟦.⏎⏎⏎⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.76, h4)
-  27 kgs. Of rice?⏎⏎⏎⏎⟦⏎⏎⏎⟧  →   kgs. Of rice?⏎⏎⏎⏎⟪⏎⏎⏎⟫548  (0.68, h4)
-  about how to earn cryptocurrencies, firewood⟦.⏎⏎⏎⟧  →   to earn cryptocurrencies, firewood⟪.⏎⏎⏎⟫2  (0.96, h4)
-  has changed to⏎⏎Thanks lovelies⟦!⏎⏎⏎⟧  →   to⏎⏎Thanks lovelies⟪!⏎⏎⏎⟫Saturday  (0.98, h4)
- , which are easy enough to live with⟦.⏎⏎⏎⟧  →   are easy enough to live with⟪.⏎⏎⏎⟫Much  (0.84, h4)

#### L4 kv2 c57 (head h4) — work 0.016, rate 0.844 | cos(k, init)=0.62, cos(q, init)=0.73, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`: /w ·  \xa0 · 566 · Toggle · 585 · \t\t   · 478 · 278  *(init: .type · .named · Sign ·  iteration · -centric)*
- `key S_z`: Toggle ·  />< · %%%% · /w · \t\t   ·  \xa0 · 585 · 966  *(init: .type · .named · .nlm · .peer · 结)*
- `key R`: vection ·  Guest ·  Assigned ·  guest · Assign · formats ·  Digest · redo  *(init: activated · activ · \n · :L ·  ")*
- `key R_z`: vection ·  Digest ·  Guest ·  GLOBAL · Assign ·  dual ·  guest ·  selectively  *(init: activated · :L ·  " · activ · Hero)*
- `query S`:  \t\n ·  beige · \tel ·  iç ·  dirt ·  bgcolor · chool ·  dul  *(init:  🙂\n\n ·  !\n\n · !!!!\n\n ·  😉\n\n ·  !\n)*
- `query S_z`:  \t\n · Pages ·  ==\n · \tel ·  ()\n ·  پ · ::\n · /plain  *(init: *\n ·  #\n · #####\n · ---</ · <\n)*
- `query R`: iner · ?\n\n\n\n · ???\n\n ·  ?\n · =\n\n ·  ...\n · +\n\n · +\n  *(init: asan · yu ·  dryer · \xa0\n · amm)*
- `query R_z`: =\n\n · =\n · boxed · iner · 58 · /print ·  ?\n ·  texas  *(init:  dryer ·  patio ·  HS ·  Hanna ·  FAQ)*

**Top keys:**

- 979 Pages⏎Status : Available For Download⏎Last⟪ checked⟫ : 
-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
- 3, 2013) - News -⏎Switch⟪ Lights⟫⏎⏎The
-  Closed⏎    • Priority: Major⏎    •⟪ Resolution⟫: Fixed
-  Would soy balance me out?⏎no reactions⏎⏎comments⟪ (⟫7)⏎⏎
- geny.onishchenko@uib.no⏎⟪ ⟫ • Phone
- Cite This Article⏎⏎⏎Highlight and copy the desired⟪ format⟫.⏎⏎E
-  things business owners need to know about valuation⏎⏎Read⟪ time⟫: 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ing/⏎⏎Other suggestions?⏎⏎share¦im⟦prove⟧  →  Other suggestions?⏎⏎share¦im⟪prove⟫ this  (0.96, h4)
- .⏎⏎Thanks in advanced!!⏎⏎share¦im⟦prove⟧  →   in advanced!!⏎⏎share¦im⟪prove⟫ this  (0.96, h4)
- ?⏎no reactions⏎⏎comments (7)⏎⏎⟦ ⟧  →  no reactions⏎⏎comments (7⟪)⏎⏎⟫   (0.36, h4)
-  ago!⏎⏎The Fiery Cross Reviews⏎⏎⟦ ⟧  →   : Available For Download⏎Last⟪ checked⟫ :  (0.70, h4)
-  without any data loss.⏎⏎share¦im⟦prove⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (0.92, h4)
- 2013) - News -⏎Switch Lights⟦⏎⏎⟧  →  3) - News -⏎Switch⟪ Lights⟫⏎⏎  (0.85, h4)

#### L4 kv2 c17 (head h5) — work 0.015, rate 0.853 | cos(k, init)=0.41, cos(q, init)=0.60, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`: ');\n\n · \t\n\t\n · .Com ·  drums ·  Likewise · ]]\n\n · }\r\n · .COM  *(init: But ·  But · However ·  However ·  cows)*
- `key S_z`:  Likewise · `, · .COM · ”). · >"). · ’. ·  },\n · ].\n\n  *(init:  But ·  but · But · but · However)*
- `key R`:  but ·  But ·  however ·  BUT · but · —but · zac · -but  *(init: vig · ially · assign ·  however · ibble)*
- `key R_z`:  But ·  but ·  However ·  however · —but ·  BUT · but · zac  *(init: assign ·  line ·  however ·  increasingly ·  heavily)*
- `query S`: !). ·  ensure · “. ·  overarching ·  ensured ·  ensuring ·  protection · …  *(init:  overarching · —including · always · —even · almost)*
- `query S_z`: “. · … · !). ·  be · 。 ·  ensure ·  being · '.  *(init: —including · —even · almost · —or · -ever)*
- `query R`: :\n\n · ：\n\n · —\n\n · \xa0 · ga · –\n\n · Bre ·  –\n\n  *(init: :\n\n ·  general · ugin ·  therefore ·  indefinite)*
- `query R_z`: ：\n\n · γ · Bre · :\n\n · —\n\n · ga ·  –\n\n ·  fundamentally  *(init:  indefinite ·  general · _ix ·  definit ·  obvious)*

**Top keys:**

-  clean, straightforward profile without a ton of text,⟪ but⟫ with the
-  in a solar-powered tiny house is a bad idea⟪;⟫ I'm
-  that a wood screw could go into and stay put⟪.⏎⏎⟫So instead
-  function as a means of exchange (often discovery).⟪ But⟫ it differs
- ⏎⏎I’ve reviewed themes for NARUTO,⟪ but⟫ I have
-  mousse and meringues were also victims.⟪ But⟫, it
-  part of a diverse system (like aquaculture⟪),⟫ it is
-  Seahawks.⏎⏎We said that the argument was made,⟪ but⟫ it failed

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  wood screw could go into and stay put⟦.⏎⏎⟧  →   could go into and stay put⟪.⏎⏎⟫So  (0.57, h5)
-  It can have can have long term consequences⟦.⏎⏎⟧  →   have can have long term consequences⟪.⏎⏎⟫An  (0.36, h5)
-  the raw egg back to the cocktail world⟦.⏎⏎⟧  →   simply to make a better cocktail⟪.⏎⏎⟫C  (0.40, h5)
-  the company jockeys for stability⟦.⏎⏎⟧  →   jockeys for stability⟪.⏎⏎⟫Being  (0.85, h5)
-  idea; I'm all for solar power⟦.⟧  →   tiny house is a bad idea⟪;⟫ I  (0.39, h5)
-  contributing to the narrative about your information ecosystem⟦.⏎⏎⟧  →   innovative, and insightful decision-making⟪.⏎⏎⟫For  (0.18, h5)

#### L4 kv2 c29 (head h4) — work 0.013, rate 0.861 | cos(k, init)=0.69, cos(q, init)=0.80, cos(k, q)=+0.54

**Lens reads (trained; init in parentheses):**

- `key S`:  advertising ·  tweets · Keywords ·  targeting ·  marketing ·  catchy ·  Google ·  targeted  *(init: Google ·  Google ·  advertising · Ads ·  advertisers)*
- `key S_z`: Keywords · =query · .SOCK · .tracks · ecast · _outputs ·  Advertising · -court  *(init: Google ·  Google · Ads ·  advertising · bounce)*
- `key R`:  searcher ·  coverage · andan · orda · .search ·  analyzer ·  analyst · لا  *(init: enal · bsites · ampp · orda ·  coverage)*
- `key R_z`: andan · <link · .search ·  coverage · Michael ·  anchor ·  launch ·  searcher  *(init: James ·  coverage ·  advertisers · <link ·  SEO)*
- `query S`:  Streaming · ?url ·  streaming · Streaming ·  ecommerce ·  streamed · _URL ·  broadband  *(init: _URL ·  ecommerce ·  broadband ·  query ·  online)*
- `query S_z`: ?url · .tracks · _URL · '^$', · .feed ·  Streaming · _predictions · Streaming  *(init: _URL · itizer · _predictions ·  ecommerce · ?url)*
- `query R`:  broadband ·  Internet · Internet ·  websites ·  Websites · vro ·  website · Buzz  *(init: Internet ·  Internet · isure ·  filt ·  Web)*
- `query R_z`:  broadband ·  websites ·  Internet ·  Websites · Internet ·  billboard · Buzz ·  website  *(init: Internet ·  Internet ·  broadband · isure ·  volley)*

**Top keys:**

-  find. Youtube is a search engine, and video⟪ SEO⟫ techniques aren
- To see, no matter how hard they try,⟪ Google⟫ is inde
-  marketing agency 360i, where he develops social⟪ media⟫ and mobile
-  now has 65K views and 200+⟪ comments⟫. Tr
-  ears a lot (especially the end of the chor⟪uses⟫). 
-  NL in errors committed and first in unearned runs⟪ allowed⟫. An
-  earlier, Google identified a vulnerability in a Google+⟪ API⟫. As
-  trying to capture? If you look to trade market⟪ cycles⟫ then you

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Google controls more than 77% of⟦ searches⟧  →   by the main search engines.⟪ Google⟫ controls  (0.24, h4)
- . The videos can be too hard to⟦ find⟧  →   a search engine, and video⟪ SEO⟫ techniques  (0.28, h4)
-  from the same point source is high enough⟦ to⟧  →   from the same point source is⟪ high⟫ enough  (0.40, h4)
- David Berkowitz is vice president of emerging⟦ media⟧  →  owitz is vice president of emerging⟪ media⟫ for  (0.54, h4)
-  65K views and 200+⟦ comments⟧  →   that now has 65K⟪ views⟫ and  (0.28, h5)
-  errors committed and first in unearned runs⟦ allowed⟧  →   and first in unearned runs⟪ allowed⟫.  (0.21, h5)

### L4 kv3

#### L4 kv3 c25 (head h7) — work 0.026, rate 0.841 | cos(k, init)=0.46, cos(q, init)=0.83, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`: .…\n\n · .]\n\n · .\r\n\r\n · }\r\n\r\n · \n\n\n\n\n\n\n\n\n · ')\r\n\r\n · "\r\n\r\n · \r\n    \r\n  *(init: ircraft · """\r\n · lld · _df · '''\r\n)*
- `key S_z`: .…\n\n · .]\n\n · .\r\n\r\n · "\r\n\r\n · \x0c ·  _\n\n · ’\n\n · ')\r\n\r\n  *(init: UBLISH · arton · /tags · (Frame · Register)*
- `key R`: \n\n ·  wedding · wed · : ·  Contributor · :L · :\n\n\n · \n\n\n\n\n\n\n  *(init: atos ·  Citation · ENDER · peat ·  Length)*
- `key R_z`: \n\n ·  wedding ·  College · :N · \n    \n    \n · \n\n\n\n\n\n\n ·  Contributor · cerpt  *(init: DESCRIPTION · adapt · enuity ·  Roc ·  KNOW)*
- `query S`:  votre ·  noble ·  antics ·  hypocrisy ·  therefore ·  Soon ·  soon · ungalow  *(init:  therefore ·  hereby ·  Therefore ·  -----------------------------------------------------------------------------\n · éal)*
- `query S_z`:  votre · ungalow ·  diesem ·  для ·  Emer ·  euch · ,\\\n · optgroup  *(init:  hereby ·  THESE ·  ============================================================== · \xading · éal)*
- `query R`:  Business · -box ·  Discussion · MS · os ·  Brief · nofollow · urv  *(init: UCT ·  Brief · era · tri · nofollow)*
- `query R_z`:  ► · MS ·  Business ·  accession ·  presenter ·  Discuss · nofollow ·  Discussion  *(init: /search · nofollow ·  NSS ·  discusses ·  Essay)*

**Top keys:**

-  13(3), 520.⏎⏎To the⟪ Editor⟫: Gupta
-  at Albany, SUNY⏎Site Menu ▼⟪⏎⏎⟫Crimes
-  a legal issue and/or a location⏎⏎Find a⟪ Lawyer⟫⏎⏎More
-  $1000⏎up to 92%⏎Minimum⟪ deposit⟫⏎only
-  2020,⏎⏎Next Article: Ethics in Communication⟪⏎⏎⟫Back to
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- 3, 2013) - News -⏎Switch⟪ Lights⟫⏎⏎The
- !⏎⏎⏎Saturday, November 8, 2014⟪⏎⏎⟫Sister

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎Buddhism and psychotherapy⟦⏎⏎⟧  →  Psychology⟪ Wiki⟫⏎⏎⏎  (0.91, h7)
- -forecasting/⏎⏎Other suggestions?⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.71, h7)
-  through direct negotiations with its Arab neighbors.⏎⏎⟦   ⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.33, h7)
-  that Server.⏎⏎Thanks in advanced!!⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.66, h7)
-  another , without any data loss.⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.73, h7)
- ⏎⏎⏎Escherichia coli Cluster Evaluation⟦⏎⏎⟧  →   13, Number 3⟪—⟫March  (0.75, h7)

#### L4 kv3 c15 (head h7) — work 0.015, rate 0.828 | cos(k, init)=0.48, cos(q, init)=0.67, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`:  global ·  protagonists ·  founding ·  decade ·  indie ·  Trilogy ·  startups ·  feminism  *(init:  cave ·  homers ·  GraphQL ·  Snapchat ·  Simpsons)*
- `key S_z`: movie · WebSocket · wolf ·  Fame ·  Trilogy · -arrow · ileaks · pleted  *(init:  homers ·  cave ·  GraphQL · Elf · InstanceId)*
- `key R`:  himself ·  "[ ·  his ·  "( ·  "... ·  past ·  "# ·  "<  *(init: -like · -ish · CES ·  upgraded · .Builder)*
- `key R_z`:  "[ ·  "< ·  Park · ,the · -esque · "The · pective ·  alleg  *(init:  upgraded · -like · -ish ·  pretty ·  DAYS)*
- `query S`: .Remote ·  mission ·  Career · _game ·  Mission ·  gameplay ·  Architect ·  GAME  *(init:  LOVE ·  videos ·  teamwork ·  gameplay ·  Game)*
- `query S_z`: .Remote · _game ·  PROFITS ·  Mission ·  "\r\n · (Session · /Data ·  GAME  *(init:  LOVE ·  Game ·  teamwork ·  PLAY ·  game)*
- `query R`: osti · District ·  ([[ ·  Jungle ·  Miles · Hu ·  jungle · awah  *(init: tin · -using · .Response ·  survival ·  field)*
- `query R_z`: Hu ·  Jungle · District · osti ·  Miles ·  ([[ ·  jungle · -making  *(init: -using · .Response · -field ·  Loft ·  Miles)*

**Top keys:**

-  series on game writing on Wednesday, yet Chuck Wend⟪ig⟫ has a
-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  fall for it⏎⏎Reading through Aldous Hux⟪ley⟫‘s follow
- ision's next new IP, Bungie's⟪ Destiny⟫, is
-  – Go! Go! Here We Go! Rock⟪ Lee⟫/Oton
-  and then in forums.⏎⏎I suppose the claim that⟪ Gandhi⟫'s legacy
-  is your favorite book to movie adaptation?⏎If I⟪ Stay⟫. I
-  retail, travel, and CPG industries.⏎⏎LinkedIn⟪'s⟫ Endorse

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Find a Lawyer⏎⏎More Options⏎⏎Donald⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.91, h6)
-  is living together at Fraser's Ridge.⟦ Jamie⟧  →   like one big, ongoing Out⟪lander⟫ movie  (0.90, h7)
-  (and insightful) work, A Brave⟦ New⟧  →  ⏎⏎Aldous Hux⟪ley⟫ on  (0.32, h7)
- The people who cry, “Defund⟦ the⟧  →  Why “Defund the Police⟪”⟫ is  (0.57, h7)
-  threads, the total elapsed time taken by⟦ FS⟧  →  '⏎  1. H⟪adoop⟫ Common  (0.26, h7)
-  a companion piece to last year’s Master⟦ of⟧  →   on Wednesday, yet Chuck Wend⟪ig⟫ has  (0.31, h6)

#### L4 kv3 c18 (head h7) — work 0.015, rate 0.867 | cos(k, init)=0.73, cos(q, init)=0.78, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`:  article ·  Books ·  authors ·  report ·  researchers ·  articles · Researchers ·  Book  *(init: =read ·  Publication · .ncbi ·  Ü · References)*
- `key S_z`:  article · .ncbi · .warn ·  NYT · Article · brief · REFERENCE ·  Books  *(init: .ncbi ·  Publication · References · —— · ural)*
- `key R`:  publication ·  pages ·  Publication ·  published ·  covers ·  cover ·  article ·  readers  *(init:  cover ·  publication ·  pages ·  covers ·  articles)*
- `key R_z`:  publication ·  published ·  Publication ·  pages ·  appendix ·  subsection ·  publishes ·  articles  *(init:  pages ·  publication ·  articles ·  covers ·  cover)*
- `query S`:  readers · 析 ·  supplements ·  recently ·  findings ·  damning ·  researchers ·  lately  *(init:  analysis · Analysis ·  Analysis ·  analyzed · 析)*
- `query S_z`: 析 · uide · _PATCH · -guide · ffer ·  rhet ·  supplements · .entries  *(init: 析 ·  rhet · uide · Analysis ·  analysis)*
- `query R`:  desi ·  Chapter ·  reader · apter ·  research ·  appendix ·  article ·  below  *(init:  researcher ·  research ·  Study ·  study ·  thesis)*
- `query R_z`:  desi ·  Chapter ·  appendix ·  Appendix ·  blog ·  subsection ·  journal ·  research  *(init:  researcher ·  research ·  study ·  empirical ·  journal)*

**Top keys:**

-  seems too facile to be useful. Mashable last⟪ week⟫ ran an
-  have to buy and read Rita Banerji's⟪ book⟫ "Sex
-  below courtesy of Ben Root from the awesome Home Power⟪ magazine⟫. You
-  some sectors.⏎⏎The review by Maier et al⟪ provides⟫ a window
- , Regulations and Compartmentalization⏎⏎Academic⟪ article⟫⏎ 
-  according to alarming new research published in Nature Climate Change⟪.⟫ Its a
-  of "free speech."⏎⏎⏎Yeah, seriously. Dead⟪spin⟫ compiled a
-  nonidentical clones.⏎⏎Gupta et al⟪.⟫ interpret their

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  useful. Mashable last week ran an⟦ op⟧  →   useful. Mashable last week⟪ ran⟫ an  (0.45, h7)
- 19912018, as the scientists wrote⟦ in⟧  →  18, as the scientists wrote⟪ in⟫ the  (0.27, h7)
- The review by Maier et al provides⟦ a⟧  →   review by Maier et al⟪ provides⟫ a  (0.55, h7)
- SP—April '14, p.⟦63⟧  →  —April '14, p⟪.⟫63  (0.29, h7)
-  and Power". But when I read the⟦ introduction⟧  →   read Rita Banerji's⟪ book⟫ "  (0.45, h7)
-  • Show author(s) (2022⟦).⟧  →  alization⏎⏎Academic article⟪⏎⟫   (0.18, h7)

#### L4 kv3 c17 (head h6) — work 0.015, rate 0.835 | cos(k, init)=0.48, cos(q, init)=0.74, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`:  ).\n\n ·  '')\n\n ·  .\n\n\n\n ·  Responsibilities · ”。 ·  describes · ".\n\n\n\n · !");\n\n  *(init:  printing ·  collisions ·  sieve ·  bricks ·  complains)*
- `key S_z`:  ).\n\n · ”。 ·  '')\n\n · ++\n\n · ）。 · 。 ·  .\n\n\n\n ·  >\n\n  *(init:  sieve ·  printing · isman · encryption ·  complains)*
- `key R`: ::\n\n · urer · --\n\n ·  hereby · ptic · -upper · :\n\n · -au  *(init: hir · .\n\n ·  hur · vard · eroon)*
- `key R_z`: ::\n\n · --\n\n · urer · ptic · -upper · _individual · 080 · udging  *(init:  hur · .\n\n ·  However · vard ·  :)\n\n)*
- `query S`: .But ·  therefore · \\Field · .Here · .So · .If ·  problem ·  har  *(init:  frustration · .But · .).\n\n ·  frustrated · loon)*
- `query S_z`: .But · .Here ·  StringIO · .If · .shtml · \\Field · .Of · .So  *(init: loon · .shtml · 関 · ullet · .But)*
- `query R`:  wondering ·  somebody · ony ·  here ·  asked ·  somewhere · aba ·  because  *(init: ego · alars ·  affirmative · aba ·  wondering)*
- `query R_z`:  wondering ·  asked ·  somebody · ony ·  asking ·  Artikel ·  shown ·  ask  *(init:  wondering ·  whenever ·  affirmative · alars ·  admittedly)*

**Top keys:**

-  800 plus 600 ‘civilian’ contractors⟪.⟫ The Pal
- 57.2 million visitors to the nation each year⟪.⟫4 Growth
-  few MAP migration tools that can accomplish what you are⟪ describing⟫. I
- assumed my tiny house would use solar energy⟪.⟫ I knew
-  Server running Windows Server 2003 on my network⟪.⟫ But what
-  are both necessary to release Healthy Eggs during ovulation⟪.⏎⟫    F
-  John 3:3⏎⏎Two problems with this⟪ passage⟫. One
-  or a way out of low-paying part-time jobs⟪.⟫ While Saskatchewan

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . What I hadn't realized was⟦ that⟧  →   house would use solar energy⟪.⟫ I  (0.30, h6)
- ologically meaningful than the original cluster remains unclear⟦,⟧  →   fruitless investigative efforts (1⟪).⟫ However  (0.10, h6)
- .⏎⏎      If we implement the above proposal⟦,⟧  →   maintain consistency across different data structures⟪.⏎⏎⟫       (0.10, h6)
-  quickly.⏎⏎Activision, on the other⟦ hand⟧  →   feeling good about a gun analogy⟪.⟫   (0.09, h6)
-  like the nature of the song a lot⟦ and⟧  →   a funky song this one is⟪!⟫   (0.12, h6)
-  contaminated body of water is a valid one⟦,⟧  →   from a contaminated body of water⟪ is⟫ a  (0.15, h6)

### L4 kv4

#### L4 kv4 c127 (head h8) — work 0.027, rate 0.860 | cos(k, init)=-0.02, cos(q, init)=-0.02, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably ·  commonplace ·  ironically ·  relentlessly ·  supposedly ·  badass ·  Ironically ·  bullshit  *(init: Com · (X · bew · Cow ·  Mach)*
- `key S_z`: pathname ·  commonplace · .hardware ·  offseason ·  seulement · existent ·  halfway ·  relentlessly  *(init: bew ·  Mach · es · Cow ·  fences)*
- `key R`:  \xa0 · ► · \xa0 ·  rest ·  Rest ·  » · quin ·     *(init: edo · ially · enza · esian · dcc)*
- `key R_z`: ► ·  \xa0 ·  xo ·  rest ·  Rest ·   ·  chica · Rest  *(init:  Partial ·  part ·  pent · enza · ially)*
- `query S`:  brilliance ·  believable ·  inventions ·  repeatedly ·  clarity ·  yelling ·  sorrow ·  marvelous  *(init:  Roberto · 329 · (dx · *dx ·  Ken)*
- `query S_z`:  fullName · .DisplayName ·  repeatedly · ToggleButton ·  believable · -person ·  brilliance ·  clarity  *(init:  Roberto ·  Kens ·  Exodus · cura ·  wes)*
- `query R`:  and ·  this · -on ·  these ·  (' · -based ·  upon · n  *(init: inters ·  Partial · ivre · Owned · edo)*
- `query R_z`:  this · -on ·  and ·  (' ·  these · -based ·  upon · n  *(init:  Partial ·  partly · /tutorial ·  complete · Owned)*

**Top keys:**

-  governments, is in the midst of a data re⟪naissance⟫. For
-  heights beyond imagination. Tru Def and Trevoy⟪ Pointer⟫ have put
- While it's true that both the starting rotation and⟪ bullpen⟫ have struggled
- ment For LinkedIn's Endorsements⏎⏎David Berk⟪owitz⟫ is vice
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
-  they typically carry large sums of money and other valu⟪ables⟫. Second
-  pure bliss and ignorance. And there's always a⟪ loophole⟫ out of
-  unnecessary drama. The interesting parts were few and far⟪ between⟫, but

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Resolution: Fixed⏎    • Affects⟦ Version⟧  →   Fixed⏎    • Affects⟪ Version⟫/s  (1.00, h8)
- . The interesting parts were few and far⟦ between⟧  →   interesting parts were few and far⟪ between⟫,  (1.00, h8)
-  and ignorance. And there's always a⟦ loophole⟧  →  . And there's always a⟪ loophole⟫ out  (1.00, h8)
-  disabled vet myself. It's never occurred⟦ to⟧  →   myself. It's never occurred⟪ to⟫ me  (1.00, h8)
-  of the group’s worst singers at the⟦ forefront⟧  →   group’s worst singers at the⟪ forefront⟫,  (1.00, h8)
-  for greatness and he isn't stopping anytime⟦ soon⟧  →   and he isn't stopping anytime⟪ soon⟫.  (0.99, h8)

#### L4 kv4 c41 (head h8) — work 0.016, rate 0.866 | cos(k, init)=0.56, cos(q, init)=0.74, cos(k, q)=+0.68

**Lens reads (trained; init in parentheses):**

- `key S`:  Theo ·  theoretical ·  theoretically ·  technological ·  technology ·  theories ·  theoret ·  theory  *(init: _the · /the · /The · :The · -the)*
- `key S_z`:  Theo ·  theoretical ·  thé ·  theoretically · -the · _the ·  theoret · etically  *(init:  the · the · The ·  The · _the)*
- `key R`: ttp · ological · ologically · из · ESIS · /her · ical · ORY  *(init: ttp · ldr · oretical · oner ·  original)*
- `key R_z`: ological · ttp · ANDARD ·  ProgressBar · ographed · anical · orical ·  hud  *(init: }") ·  overall · oretical ·  original ·  utmost)*
- `query S`: _the ·  teh ·  theoretical ·  theory · /the ·  theoretically · \tthe · -the  *(init: /the · _the ·  Theo · -the · …the)*
- `query S_z`: the ·  the · -the · _the ·  teh · et · /the · ат  *(init:  the · the · -the · /the ·  The)*
- `query R`: ological · ually · ologically · oretical · ting · ical · anical · ttp  *(init: ttp · ological · ting ·  overall · ical)*
- `query R_z`: ological · ologically · anical · orical ·  }]\n · ical · ually ·  }]  *(init: ological · orical · ting · ical · ologically)*

**Top keys:**

-  Noble Truths⏎Noble Eightfold Path⏎⟪The⟫ Five Pre
-  Business Management⏎⏎One’s perspective determines how they view⟪ the⟫ world.
- cerpted from Nutrition and Mental Illness⏎⏎by⟪ the⟫ late Carl
-  strong can they elect and support a national government of⟪ the⟫ people,
-  December, we saw over 500 million customers of⟪ the⟫ Marriot
-  in 2009. As an active user of⟪ the⟫ site,
-  the Area arrangement. Brьkers order to use⟪ the⟫ same machinery
-  at the end of school-based athletic games. "⟪The⟫ award is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Authority actually is a government entity, but⟦ the⟧  →   is a government entity, but⟪ the⟫ NFL  (0.97, h8)
-  from your mistakes."⏎"nice tips but⟦ the⟧  →   mistakes."⏎"nice tips but⟪ the⟫ world  (0.98, h8)
-  given as to the accuracy or completeness of⟦ the⟧  →   to the accuracy or completeness of⟪ the⟫ information  (0.92, h8)
-  to touch everything they possibly can, but⟦ the⟧  →   everything they possibly can, but⟪ the⟫ further  (0.98, h8)
-  Between April and May 2006,⟦ the⟧  →   and May 2006,⟪ the⟫ US  (0.97, h8)
- In a mixture of 60 litres,⟦ the⟧  →   mixture of 60 litres,⟪ the⟫ ratio  (0.97, h8)

#### L4 kv4 c47 (head h8) — work 0.014, rate 0.870 | cos(k, init)=0.54, cos(q, init)=0.67, cos(k, q)=+0.46

**Lens reads (trained; init in parentheses):**

- `key S`:  Yugoslavia ·  Brazilian ·  Renaissance ·  Heavenly ·  Korean ·  January ·  Croatian ·  Malaysian  *(init:  Orlando ·  Manhattan ·  Panda ·  Philips ·  Slovakia)*
- `key S_z`:  Yugoslavia ·  Portuguese ·  AngularFire ·  Jehovah ·  Finnish ·  Croatian ·  Brazilian ·  Malaysian  *(init:  Manhattan ·  Orlando ·  Panda ·  Finnish ·  Philips)*
- `key R`:  ( ·  (> · /py · -related ·  (+ · -style · /J ·  (.  *(init: apore ·  actually ·  Santana · ville · -like)*
- `key R_z`:  ( · /py · -related · -style ·  (. ·  (+ ·  (> · /J  *(init:  actually ·  allow ·  effectively · -like ·  Santana)*
- `query S`:  JAN · \tG · \tK · \tM ·  AS · AV · _K · >K  *(init:  Norway ·  Oman · Fran ·  Nordic · Min)*
- `query S_z`: \tG ·  JAN · oh ·  AS · \tK · INE · ON · \tM  *(init:  Milano · mans · ylon ·  Portug · Min)*
- `query R`: 's · ’s · ´s · /M · -D · /G · borne · -Al  *(init: stad · shire · /Y · yre · -Y)*
- `query R_z`: -M · /G · -D · /M · -G · ´s · -B · 's  *(init: -Y ·  lets · -P · -European · -educated)*

**Top keys:**

-  intents and purposes a military recruitment campaign as part of⟪ Saskatchewan⟫’s school
-  from the Nutrient Reference Values for Australia and New⟪ Zealand⟫.⏎⏎Step
- 'etat in Latin America since 2000:⟪ Venezuela⟫ in 
-  one of several genera that are part of the vast⟪ Orch⟫idace
-  was beginning to develop its diplomatic and political relations with⟪ Israel⟫, it
- -green, Nearctic Saturniid moth in the family⟪ Saturn⟫iida
- -promised punitive measures against $60 billion worth of⟪ Chinese⟫ goods,
-  ("concentration") meditation practices.[2]⏎⏎⏎The⟪ Tibetan⟫ term for

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  cautioning about the console transition. Activ⟦ision⟧  →   biggest difference between EA and Activ⟪ision⟫.  (0.36, h8)
-  it rolls out every time it covers a⟦ Hockey⟧  →   out every time it covers a⟪ Hockey⟫ Canada  (0.42, h8)
-  delegation to the discussions, slated for.Ch⟦ina⟧  →   the discussions, slated for.Ch⟪ina⟫ immediately  (0.70, h8)
-  the Nutrient Reference Values for Australia and⟦ New⟧  →  rient Reference Values for Australia and⟪ New⟫ Zealand  (0.99, h8)
-  personal and financial data with British Airways (⟦BA⟧  →   personal and financial data with British⟪ Airways⟫ (  (0.88, h8)
- megan said...⏎⏎i haven't seen⟦ indian⟧  →  Let me quickly tell you why⟪ Indian⟫ Idol  (0.31, h8)

#### L4 kv4 c86 (head h8) — work 0.012, rate 0.817 | cos(k, init)=0.40, cos(q, init)=0.56, cos(k, q)=+0.58

**Lens reads (trained; init in parentheses):**

- `key S`:  lately ·  rant ·  looming ·  yesterday ·  today ·  sadly ·  inspiring ·  recently  *(init: ngoing ·  published · -progress · Minutes ·  dood)*
- `key S_z`:  viele ·  lately ·  NOW ·  looming ·  Recently · stories · ="../../ · Recently  *(init: ngoing ·  under ·  proceedings ·  dood ·  rounding)*
- `key R`: Pages ·  Partner ·  Collabor ·  Lac ·  fut · :\n\n\n\n\n\n · Partner ·  mug  *(init: ling · double ·  too ·  again · apest)*
- `key R_z`: Pages ·  Partner ·  Collabor · :\n\n\n\n\n\n · Partner ·  mug · _SYS ·  Lac  *(init:  too ·  again · ling · double · Double)*
- `query S`:  THIS ·  these · ’ve · 些 ·  today ·  lately ·  Today ·  Yet  *(init:  manuscript ·  pioneer ·  pioneers ·  manuscripts ·  magnificent)*
- `query S_z`: s · 些 · ing ·  these ·  it · ’t ·  the ·  a  *(init:  manuscript ·  pages ·  pioneers ·  craftsmanship · noise)*
- `query R`: apest · lig · IRMWARE · iling · —we · uti · reo · atk  *(init:  Prairie ·  systems ·  together · ru · feeds)*
- `query R_z`: lig · apest ·  Ukrainian · IRMWARE · —we · і ·  monstrous ·  не  *(init:  Athens ·  systems ·  Prairie ·  together ·  compilation)*

**Top keys:**

- -21, 2015 Portland, OR⏎⏎⟪Center⟫ for Problem
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
-  2008⏎⏎Why Indian Idol 4 is⟪ such⟫ a compelling
-  lights are on⏎⏎What's Happening⏎⏎The⟪ Biggest⟫ Stories Of
-  to each one of my points below courtesy of Ben⟪ Root⟫ from the
- 2012⏎⏎Gracen's 4th Birthday⟪!⏎⏎⟫On April
- 2014⏎⏎Sisterhood of the World Blog⟪gers⟫ Award⏎⏎
- More Options⏎⏎Donald Sterling, Free Speech, and⟪ Other⟫ Things People

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- dynamics and control of proteostasis⟦⏎⏎⟧  →   and control of proteostasis⟪⏎⏎⟫Each  (1.00, h8)
-  $10⏎Minimum option price⏎⏎How⟦ does⟧  →  ⏎Minimum option price⏎⏎How⟪ does⟫ binary  (1.00, h8)
-  and/or a location⏎⏎Find a Lawyer⟦⏎⏎⟧  →   a location⏎⏎Find a Lawyer⟪⏎⏎⟫More  (0.98, h8)
- th (Actias luna) is⟦ a⟧  →  Actias luna) is⟪ a⟫ lime  (0.98, h8)
-  values, deep friendship and mutual respect.⏎⏎⏎⟦ ⟧  →   deep friendship and mutual respect.⏎⏎⏎⟪ ⟫ •  (1.00, h8)
-  the Most Ridiculous Thing I’ve⟦ ⟧  →   Ridiculous Thing I’ve⟪ ⟫He  (1.00, h8)

### L4 kv5

#### L4 kv5 c80 (head h11) — work 0.016, rate 0.852 | cos(k, init)=0.42, cos(q, init)=0.76, cos(k, q)=+0.40

**Lens reads (trained; init in parentheses):**

- `key S`:  -----------------------------------------------------------------------------\n ·  Thesis · .…\n\n · ################################################################################\n · riting · ######################################## · ######################################################################## · 』  *(init: 'We · Destination · "Just · subj · \t   )*
- `key S_z`: }@ ·  EXEMPLARY · >@ · ROUP · riting · ######################################################################## · .abstract · _EXPORT  *(init: subj ·  ................ · \t    · "... ·  ..........)*
- `key R`: ITA ·  Client · nan · otto · EMU ·  Whale · "... ·  ¦  *(init: </ · mile · \n\n · \n · $\n\n)*
- `key R_z`:  Apr · nan · _client ·  Client · ">\n\n ·  Whale ·  ¦\n\n ·  Tai  *(init: $\n\n · \n\n · </ · $\n · "¦)*
- `query S`:  ruthless ·  currently ·  endlessly ·  globe ·  vastly ·  desperately ·  arguably ·  homeland  *(init:  endlessly ·  world ·  desperately ·  enact · Anyway)*
- `query S_z`:  ?> ·  ruthless · -transitional ·  Mature ·  hrs ·  globe · uably ·  ANN  *(init:  somew ·  endlessly ·  hrs ·  enact · Anyway)*
- `query R`:  Neck · /action · meld · MER · ți ·  experi · thesized ·  arbit  *(init: /action · OOT ·  sys ·  organized ·  color)*
- `query R_z`: thesized · MER · /action ·  Ice · (init · Para · Brazil · SEP  *(init:  sys ·  Pe · Cow ·  unlimited ·  ket)*

**Top keys:**

-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
- ⏎⏎Twenty-Nine Medical Causes of “Schizophren⟪ia⟫”⏎⏎Ex
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
- , OR⏎⏎Center for Problem-Oriented Pol⟪icing⟫⏎⏎Power
-  Page⏎Add New Page Talk0⏎⏎⏎Transpersonal⟪ Psychology⟫: Integral
- ⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald Sterling⟪,⟫ Free Speech
-  as:"Communication and Individual Perception," in The Business⟪ Professor⟫, updated

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  below.⏎⏎  • Soya Isofl⟦av⟧  →  Soya Isofl⟪av⟫ones  (0.35, h10)
-  hence the similar title.smoke⏎⏎Pred⟦ator⟧  →  Pred⟪ator⟫ of  (0.42, h10)
- only $10⏎Minimum option price⏎⏎⟦How⟧  →  ⟪Gain⟫ up  (0.47, h10)
- .⏎⏎The people who cry, “Def⟦und⟧  →  Why “Def⟪und⟫ the  (0.30, h10)
-  the proteostasis failure. ⏎⏎⟦My⟧  →   and control of proteostasis⟪⏎⏎⟫Each  (0.60, h11)
- egan said...⏎⏎i haven't seen indian⟦ idol⟧  →  ...⏎⏎i haven't seen indian⟪ idol⟫,  (0.32, h10)

#### L4 kv5 c15 (head h11) — work 0.014, rate 0.851 | cos(k, init)=0.73, cos(q, init)=0.77, cos(k, q)=+0.40

**Lens reads (trained; init in parentheses):**

- `key S`:  disasters ·  dangerous ·  dangers ·  threats ·  catastrophe ·  vulnerabilities ·  disaster ·  vulnerability  *(init:  bomb ·  vulnerabilities ·  Bomb ·  disasters ·  bombs)*
- `key S_z`:  vulnerabilities ·  disasters ·  shocks · Danger ·  deadlock ·  bomb ·  vulnerability ·  catastrophe  *(init:  bomb ·  vulnerabilities ·  Bomb ·  bombs · bomb)*
- `key R`:  inflicted ·  Prevention ·  severity ·  perpetrated · kill ·  prevention ·  deton ·  caused  *(init:  deton · fatal ·  deadliest ·  lethal ·  devastating)*
- `key R_z`:  Prevention ·  inflicted ·  prevention ·  perpetrated ·  caused ·  deton ·  severity ·  threaten  *(init:  deton ·  Prevention · fatal ·  explosives ·  terrorism)*
- `query S`:  dangerous ·  terrorism ·  victim ·  fears ·  vulnerability ·  deadly ·  threat ·  harmless  *(init:  dangerous ·  threat ·  lethal ·  terrorists ·  violent)*
- `query S_z`:  Terrorism ·  victim ·  harmless ·  terrorism ·  terror ·  deadliest ·  vulnerability · attack  *(init:  terror ·  victims ·  threat ·  deadliest ·  victim)*
- `query R`: Severity ·  hazards ·  Severity ·  severity ·  victims · severity ·  hazard ·  vulnerability  *(init:  victims ·  fatalities ·  Deaths ·  Victims ·  victim)*
- `query R_z`: Severity ·  hazards ·  Severity ·  victims · severity ·  terrorism ·  severity ·  vulnerability  *(init:  victims ·  fatalities ·  Victims ·  Deaths ·  victim)*

**Top keys:**

-  it can be thrust into these bony structures causing⟪ injury⟫.⏎⏎Types
-  is changing, becoming increasingly invisible, menacing and the⟪ attack⟫ surface broad
-  the place of clean air. The house was on⟪ fire⟫!⏎Rec
-  to help them get back on their feet from the⟪ earthquake⟫ and chol
- , where they may behave as invasive species and spread⟪ disease⟫.” While
-  will always state that the risk of someone getting food⟪ poisoning⟫, or
-  to increased opportunities for, and incidences of,⟪ crime⟫. Indeed
- .⏎⏎Treatment is initially directed to halting any acute⟪ infection⟫ by the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  getting food poisoning, or salmonella,⟦ is⟧  →   risk of someone getting food poisoning⟪,⟫ or  (0.25, h11)
-  of Ventus, some sudden pain was⟦ brought⟧  →   of Ventus, some sudden⟪ pain⟫ was  (0.93, h11)
-  (e.g., robbery, burglary)⟦ in⟧  →   economic crimes (e.g.,⟪ robbery⟫,  (0.25, h11)
-  it out of nowhere self-destructs during⟦ fierce⟧  →   of nowhere self-destructs during⟪ fierce⟫ climate  (0.69, h10)
-  and sialograms. If the infection⟦ is⟧  →   directed to halting any acute⟪ infection⟫ by  (0.38, h11)
-  is bruised by striking the cranium⟦.⟧  →  Types of head injuries:⏎⏎Cont⟪usion⟫ or  (0.17, h11)

#### L4 kv5 c112 (head h10) — work 0.013, rate 0.839 | cos(k, init)=0.17, cos(q, init)=0.30, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`: .The · */\n\n · ">\n\n · />.\n\n · ！」 · ']\n\n · ！” ·  The  *(init: But ·  But · “But · .But · edata)*
- `key S_z`: .dart · />.\n\n · /")\n · tbody · Ђ ·  😉 · Uploader · */\n\n  *(init: But ·  But · edata · “But ·  And)*
- `key R`:  therefore · ?” · ”? · ?\r\n ·  consequently ·  Cubs ·  then · APS  *(init: ias · Point · ror · ivant · lash)*
- `key R_z`:  therefore ·  Cubs ·  consequently ·  Ethan · ((- · _dtype ·  Lily · _ix  *(init: -md · em · uart · Point · lash)*
- `query S`:  basically ·  hopefully · ’ve ·  however ·  However ·  actually ·  soon · however  *(init:  However · ?). ·  But · However · But)*
- `query S_z`: ) ·  and · ] · …) ·  has ·  is · \xa0 ·  are  *(init:  but · -. ·  But ·  However · +.)*
- `query R`:  things ·  what ·  how ·  economical ·  nothing ·  roughly ·  individual · afa  *(init: undry ·  contradictory ·  (** ·  further · .catch)*
- `query R_z`:  roughly ·  what ·  things ·  give ·  economical ·  economic ·  it ·  journalistic  *(init:  contradictory ·  acidic ·  further · urther · 也)*

**Top keys:**

-  take to address the problem and to evaluate responses.⟪ The⟫ guide addresses
-  dropped" messages in the namenode log.⟪ The⟫ namen
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  we could face if emissions continue to grow unchecked.⏎⏎⟪The⟫ effects of
-  your link it does not sound applicable at all.⟪ The⟫ market cares
- atory tariffs on $3 billion of US imports.⟪ The⟫ list covers
-  extend it to other cities and towns in Saskatchewan.⏎⏎⟪The⟫ introduction of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  U. S. and to China.⟦ But⟧  →   S. and to China.⟪ But⟫ it  (0.81, h10)
-  comment on the security aspect of it,⟦ but⟧  →   the security aspect of it,⟪ but⟫ since  (0.69, h10)
- 's no area that isn't significant.⟦ But⟧  →   area that isn't significant.⟪ But⟫ when  (0.65, h10)
-  Also it would be very silly. However⟦,⟧  →   would be very silly. However⟪,⟫ in  (0.55, h10)
-  quick, and fun to listen to.⟦ ⟧  →   and fun to listen to.⟪ ⟫ I  (0.57, h10)
- interpret it as accessing the afterlife.⟦ But⟧  →   as accessing the afterlife.⟪ But⟫ it  (0.35, h10)

#### L4 kv5 c45 (head h11) — work 0.012, rate 0.852 | cos(k, init)=0.71, cos(q, init)=0.81, cos(k, q)=+0.47

**Lens reads (trained; init in parentheses):**

- `key S`:  music ·  Radio ·  radio · Radio ·  Music ·  TV ·  audio · Music  *(init:  radio · Radio ·  Radio ·  television ·  music)*
- `key S_z`:  Radio · Radio · -radio ·  radio · radio ·  music · /audio · _music  *(init: -radio · Radio ·  radio ·  Radio · radio)*
- `key R`: /audio ·  louder ·  audio ·  podcasts · /video ·  frequencies · /music ·  Tonight  *(init: /audio ·  broadcasts ·  Emit · /music ·  autoplay)*
- `key R_z`:  audio · /audio ·  podcasts ·  bitrate ·  broadcasters ·  streaming ·  recordings ·  rhyth  *(init: /audio ·  autoplay ·  broadcasts ·  audio ·  podcasts)*
- `query S`:  genres ·  enjoy ·  enjoying ·  TV ·  Radio · -radio ·  enjoyable ·  craving  *(init:  programmes ·  nightlife ·  Broadcast · alaria ·  journalism)*
- `query S_z`: .OUT · .voice · _Play · -radio ·  saison ·  Broadcast ·  Alamofire · _previous  *(init:  Broadcast · -radio · roadcast · itunes ·  broadcasters)*
- `query R`:  audio · vod ·  recordings ·  Audio · Audio · audio · 音 ·  music  *(init:  audio · vod ·  sound ·  Audio ·  broadcasting)*
- `query R_z`:  audio · Audio ·  Audio · _audio · vod ·  recordings · 音 ·  music  *(init:  audio · vod ·  broadcasting ·  phon ·  sound)*

**Top keys:**

-  this vid). You couldn't hear it above the⟪ music⟫, but
-  will model the look on Pandora, which is a⟪ music⟫ app.
-  by a visual delusion, combined with an⟪ auditory⟫ phant
-     And the story continues. ♥Listening to these⟪ audio⟫ books back
- . You call the police.⏎⏎You hear loud party⟪ing⟫ next door
- .⏎⏎(Now, to totally torture the hockey/pop⟪ music⟫ analogy,
-  alchohol, or Pauly ⏎      Shore⟪ movies⟫. ⏎
- ⏎⏎Tru Def has been on rampage with his⟪ music⟫ career.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  door that keeps you up into the wee⟦ hours⟧  →   keeps you up into the wee⟪ hours⟫ of  (0.75, h11)
-  power lines and large-scale alternating current power⟦ production⟧  →   sanitation. Rather than construct large⟪ power⟫ and  (0.28, h11)
-  The mobile app can also display videos on⟦ HD⟧  →   Youtube and users to create customized⟪ television⟫-style  (0.31, h11)
-  drinks, such as a lot of coffee⟦ -⟧  →  , such as a lot of⟪ coffee⟫ -  (0.32, h11)
-  technical devices like the radio and the loud⟦-spe⟧  →  . Through technical devices like the⟪ radio⟫ and  (0.32, h11)
-  vid). You couldn't hear it above⟦ the⟧  →   this vid). You couldn't⟪ hear⟫ it  (0.25, h11)

### L4 kv6

#### L4 kv6 c127 (head h12) — work 0.037, rate 0.839 | cos(k, init)=-0.00, cos(q, init)=0.03, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  extremely ·  presumably ·  assorted ·  plausible ·  depressing ·  endlessly ·  highly  *(init:  HV ·  graphs · -event ·  Graph ·  ver)*
- `key S_z`:  assorted ·  extremely ·  depressing ·  plausible ·  whereby ·  lust ·  extraordinarily ·  instant  *(init:  HV · -event · graph ·  ver ·  hv)*
- `key R`: imately · ALLY ·  â · )L · ty · ayment · -box · fully  *(init: aments · ity · entes · ample · aul)*
- `key R_z`: -and · imately ·  emergency · )L ·  Vic · \x03 · FP ·  assim  *(init: aments ·  oud · arming · busters · aul)*
- `query S`:  very · ’m ·  THIS ·  these ·  this · ’re ·  therefore ·  basically  *(init:  HV ·  Vera · -event · VV ·  ver)*
- `query S_z`:  of ·  to ·  a ·  are ·  this ·  they ·  it ·  an  *(init:  HV · -event ·  ver ·  hv · gv)*
- `query R`: etro ·  eye · ones ·  things ·  ours ·  […]\n\n · self · iner  *(init: entes · ists ·  Replies · aul · rant)*
- `query R_z`:  un ·  eye ·  an · )(\n · etro ·  putting · terr ·  easy  *(init:  absent · +offset ·  receptions · R · ists)*

**Top keys:**

-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
-  sewer. This is not going to get any better⟪ anytime⟫ soon.⏎⏎
-  addresses tourist crime, beginning by describing the problem and⟪ reviewing⟫ the factors
-  5020 Bergen⏎⏎proteome d⟪ynamics⟫ and control
-  was to establish relationships with the target and then eventually⟪ execute⟫ the malware
-  chills and non-productive cough. Attention to⟪ lifestyle⟫ factors such
- atha) "calm abiding," comprises a⟪ suite⟫, type

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- UTO, but I have not come across⟦ a⟧  →   but I have not come across⟪ a⟫ song  (0.30, h12)
-  culminates in an attention that can⟦ be⟧  →  ates in an attention that can⟪ be⟫ sustained  (0.54, h12)
-  police because we want safety and justice.⟦ This⟧  →  ⟪Why⟫ “  (0.44, h12)
-  is unlikely to capitulate in negotiations at⟦ this⟧  →  ⟪﻿⟫Us  (0.45, h12)
- , Abusing and thinking about taking over⟦ the⟧  →  using and thinking about taking over⟪ the⟫ counter  (0.39, h12)
- ⏎⏎⏎The body weight of seven students of⟦ a⟧  →   body weight of seven students of⟪ a⟫ class  (0.45, h12)

#### L4 kv6 c78 (head h12) — work 0.033, rate 0.851 | cos(k, init)=0.15, cos(q, init)=0.17, cos(k, q)=+0.32

**Lens reads (trained; init in parentheses):**

- `key S`:  hype ·  nutshell ·  presumably ·  pioneer ·  whereby ·  principally ·  ironically ·  oddly  *(init: Stack ·  sword ·  blades ·  cock ·  Blade)*
- `key S_z`:  nutshell ·  whereby ·  ness · \x19 ·  dope · idden ·  hype ·  nude  *(init:  Ghost · Stack ·  Blade ·  blades · .Stack)*
- `key R`: lä ·  (...) ·  […]\n\n · foot · crit · emaker · pod ·  ..."\n  *(init: er · fish · leg · eren · smith)*
- `key R_z`: Australian · Advisor ·  (...) · Law ·  Armstrong · pod · FP · lä  *(init: fish · leg ·  AZ · er · scroll)*
- `query S`:  innovate ·  voxel ·  brilliance ·  villages ·  obsession ·  cornerstone ·  inventions ·  blockbuster  *(init:  cock ·  crashed ·  bombed ·  Ghost ·  Cock)*
- `query S_z`:  voxel ·  busty ·  fullName · -rise ·  cornerstone ·  innovate · nickname ·  submissive  *(init:  cock ·  bombed ·  Cock ·  rocked ·  dive)*
- `query R`:  and ·  (< ·  ( ·  (' · -based · ( ·  (` · -style  *(init: iness · smith · ers · hawk · erman)*
- `query R_z`:  and ·  ( ·  (' ·  (< · ( · -based · -themed · -adjust  *(init: 180 · thro · .nn · iness ·  Valley)*

**Top keys:**

-  apply to you and calculate:⏎⏎*You must have⟪ javascript⟫ enabled on
-  Main Page⏎⏎Chapter 5: My First Sort⟪ie⟫⏎⏎We
-  include⏎⏎Factors Contributing to Crimes Against Tourists⟪⏎⏎⏎⟫Tourism
-  context (e.g., localized vs. multist⟪ate⟫ clusters).
- . Below represent some I'm aware of:⏎⏎1⟪)⟫ "The
-  Cyrus is to Hilary Duff.⏎⏎The Calgary⟪ Kingston⟫ hockey phen
-  to shamatha) "calm abiding,"⟪ comprises⟫ a suite
-  a disaster waiting to implode. Put those two into⟪ the⟫ smolder

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Noble Truths⏎Noble Eightfold⟦ Path⟧  →  s⏎Noble Eightfold⟪ Path⟫⏎  (0.68, h12)
-  Brave New World, titled A Brave New⟦ World⟧  →  ) work, A Brave New⟪ World⟫,  (0.72, h12)
-  does binary options brokers make money⏎⏎Instant⟦ payments⟧  →   options brokers make money⏎⏎Instant⟪ payments⟫⏎⏎  (0.53, h12)
-  approach could sell similar products at lower prices⟦.⏎⏎⟧  →  ⟪Gu⟫ill  (0.54, h13)
-  about taking over the counter items to boost⟦ fertility⟧  →   over the counter items to boost⟪ fertility⟫.⏎⏎  (0.48, h12)
- ⏎⏎I’ve reviewed themes for NAR⟦UTO⟧  →  ’ve reviewed themes for NAR⟪UTO⟫,  (0.52, h12)

#### L4 kv6 c53 (head h12) — work 0.027, rate 0.817 | cos(k, init)=0.28, cos(q, init)=0.65, cos(k, q)=+0.55

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably ·  specifically ·  too ·  mainly ·  VERY ·  dope ·  very ·  pastors  *(init: (""), · romo · Reports · ']], · :"))*
- `key S_z`: ndo ·  pastors · aji ·  KD ·  too · ก · 到 ·  \\`  *(init:  Commerce · Reports · php · ]',\n · (""),)*
- `key R`: APO · LS · ¦[ · agh · rossover · AGO · emas · oppins  *(init: x · Node · gba · esda ·  Beit)*
- `key R_z`: ¦[ ·  '> · agh · LS · APO · BLOCK · ọc ·  deactivate  *(init: Node · .Threading · x · esda ·  Luxembourg)*
- `query S`:  largely ·  ironically ·  hopefully ·  vaguely ·  weird ·  basically ·  supposedly ·  presumably  *(init:  widely ·  mainly ·  pioneering ·  pioneer ·  immigrants)*
- `query S_z`:  vaguely ·  cornerstone ·  ironically ·  dope ·  purposely ·  desperately ·  guts ·  spotlight  *(init:  widely · igrants ·  immigrants ·  pastors ·  richest)*
- `query R`:  neighbourhood · lä · &amp · &C ·  neighborhood ·  fibre ·  &# · pod  *(init: ereo ·  \n ·  organised ·  pel · yen)*
- `query R_z`:  neighbourhood ·  glide ·  ### · pod · lä ·  };\n ·  &# · \t\n  *(init:  pel ·         \n ·                   \n · ereo ·                  \n)*

**Top keys:**

-  Migration', as I don't see how PHP fits⟪ into⟫ the equation
-  thrive due to the abundant supply of cheap timber paired⟪ with⟫ relatively cheap
- , local businesses, and host governments and communities.⟪1⟫ It is
-  of unknown cause" is a better term. ⟪1⟫.⏎If
- idae, subfamily Saturniinae.[⟪1⟫] It
- 've done so already. Wouldn't you agree on⟪ that⟫? But
-  ⏎⏎1. What is your favorite book to⟪ movie⟫ adaptation?⏎
- ?⏎⏎⏎⏎⏎⏎⏎548 567 624 719 ⟪852⟫ 102

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 1. What is your favorite book to⟦ movie⟧  →   What is your favorite book to⟪ movie⟫ adaptation  (0.80, h12)
-  A L L 2 0 ⟦1⟧  →   L 2 0 ⟪1⟫   (0.85, h12)
-  in elaborate detail in the kama sut⟦ras⟧  →   detail in the kama sut⟪ras⟫ and  (0.73, h12)
-   Listening to this though fits Rock so⟦ well⟧  →   to this though fits Rock so⟪ well⟫ because  (0.68, h12)
- e.g., localized vs. multist⟦ate⟧  →  ., localized vs. multist⟪ate⟫ clusters  (0.66, h12)
-  to the abundant supply of cheap timber paired⟦ with⟧  →   abundant supply of cheap timber paired⟪ with⟫ relatively  (0.82, h12)

#### L4 kv6 c45 (head h13) — work 0.025, rate 0.868 | cos(k, init)=0.56, cos(q, init)=0.73, cos(k, q)=+0.39

**Lens reads (trained; init in parentheses):**

- `key S`: .There · .”\n\n\n\n · .\r\n\r\n · }". · .This · .” · ”。 · .]\n\n  *(init: .\r\n\r\n · 。 · /.\n\n · .< · =""/>\n)*
- `key S_z`: .” · ." · ”. · .There · }". · ”。 · .</ · .\r\n\r\n  *(init: .< · 。 · .</ ·  . ·  }.)*
- `key R`:  hereby ·  however ·  thereby ·  therefore ·  thus ·  Thus ·  namely ·  However  *(init: icity ·  Thus ·  However ·  Earlier ·  Even)*
- `key R_z`:  thereby ·  however ·  hereby ·  therefore ·  However ·  Thus ·  thus ·  Spiel  *(init:  However ·  Thus ·  Even · However ·  But)*
- `query S`:  Therefore ·  thankfully · Therefore ·  However ·  🙂\n\n ·  nevertheless ·  …. ·  Basically  *(init:  understandably ·  thankfully ·  anymore ·  really ·  recently)*
- `query S_z`:  …. ·  {}'. ·  Therefore ·  {}". ·  \r\n · ",\n\n · %'\n ·  (?)  *(init:  anymore ·  thankfully ·  também ·  really ·  meanwhile)*
- `query R`: \xa0 · :\n\n ·  also ·  here ·  Also ·  :\n\n · –\n\n · \xa0\xa0  *(init:  Paper · reas ·  —\n\n · :\n\n · Paper)*
- `query R_z`:  Also ·  also ·  agrees ·  SAY ·  Bass ·  ook ·  How ·  Say  *(init:  Paper · Paper ·  paper ·  Also ·  agrees)*

**Top keys:**

-  there, careful not to close the door behind her⟪.⏎⟫Think.
-  beliefs and values the greater disruptive the Uranus transit⟪.⏎⏎⟫Some common
- iyaku no Cinderella” by a long shot⟪.⏎⏎⟫2.
-  no doubt benefit those readers dealing with the problem abroad⟪.⏎⏎⟫Related Problems
-  I go back and scan the rest of their profiles⟪.⏎⏎⟫I agree
- 12018, as the scientists wrote in the study⟪.⏎⏎⟫Equipped
-  with a mere 30% humidity qualifies as such⟪.⏎⟫We love
-  will likely take decades – but it must begin immediately⟪.⏎⟫Infrastructure in

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  put it right in front of the users⟦."⏎⏎⟧  →   believe I know what people want⟪."⏎⏎⟫War  (0.42, h13)
-  is very important, especially for large families⟦."⟧  →   important, especially for large families⟪."⟫ Family  (0.27, h13)
-  is causing you to be for someone else⟦.⏎⏎⟧  →   you to be for someone else⟪.⏎⏎⟫To  (0.46, h13)
-  their lives and as their activity level varies⟦.⏎⏎⟧  →   and as their activity level varies⟪.⏎⏎⟫A  (0.26, h13)
-  and the companies direct costs would decrease significantly⟦.⏎⏎⟧  →   able to save his furniture business⟪.⏎⏎⟫Gu  (0.38, h13)
-  is solely made to serve his domestic agenda⟦.⟧  →  , after the Dutch government gave⟪.A⟫ brief  (0.15, h13)

### L4 kv7

#### L4 kv7 c107 (head h14) — work 0.026, rate 0.873 | cos(k, init)=0.42, cos(q, init)=0.78, cos(k, q)=+0.39

**Lens reads (trained; init in parentheses):**

- `key S`: ”.\n\n · !”\n\n · .''\n\n · "?\n\n · .’”\n\n · tbody · ’.\n\n · ?”\n\n  *(init: ]'). · ')]\n · ").\n · )).\n · '))\n)*
- `key S_z`: tbody · ”.\n\n · ?”\n\n · "?\n\n · ’.\n\n · ".\n\n · !”\n\n · `.\n\n  *(init: tbody · ]'). · '). ·  ==== · ’.)*
- `key R`:  Prel ·  prelim · -generic · strap · ASSES ·  preliminary · .! · uzzle  *(init: installer · #. ·  fierc ·  selves ·  dawn)*
- `key R_z`:  Prel · -generic · ASSES · .! ·  Pharmacy · .webkit ·  prelim ·  impedance  *(init: installer ·  dawn ·  fierc ·  virtually ·  Dist)*
- `query S`: \n   \n · "?>\n · \n\t\n ·  unser · ш · Foot · \t\r\n\t\r\n ·  Recent  *(init:  lately ·  Short ·  Earlier ·  arguably ·  recently)*
- `query S_z`: "?>\n · \u3000\u3000 · \n\t\n · -\n\n ·   \n  \n · \n   \n · \n \n · ）  *(init:  \xad · ──────── · left · &nbsp ·  Earlier)*
- `query R`: tractor · ny · thus ·  Us ·  App · +: ·  —\n\n · NES  *(init: \xa0 · thus · \n\n · : ·  thus)*
- `query R_z`:  App · tractor ·  Us ·  What · ny ·  WordPress ·  SSH ·  Highlights  *(init: \n\n · thus · : ·  quarters ·  further)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
- hi ("concentration") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan term
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 's do it!' and then it happened⟦".⟧  →  ⟪"This⟫ all  (0.69, h14)
-  and order of the community.⏎⏎The American⟦ Heritage⟧  →  ⟪Why⟫ “  (0.55, h14)
-  at 12:14⏎⏎1 Answer⟦ ⟧  →  ⟪Take⟫ the  (0.34, h14)
-  of highly similar but nonidentical clones⟦.⏎⏎⟧  →  ⟪⏎⏎⟫Volume  (0.37, h14)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.73, h14)
- artmentalization⏎⏎Academic article⏎⟦ ⟧  →  ⟪•⟫ E  (0.31, h14)

#### L4 kv7 c117 (head h14) — work 0.018, rate 0.841 | cos(k, init)=0.58, cos(q, init)=0.83, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`: anity · PEED · !). ·  amigo · attachments · uckland · IGENCE ·                                                 *(init: cite · DataType ·  attacked ·  emotions ·  exclaimed)*
- `key S_z`: anity · PEED · attachments · Functions · :]. · .). · erts · iesen  *(init: cite · !</ · .</ · DataType · .fromString)*
- `key R`: .\n\n · ".\n\n · %.\n\n · ”.\n\n · ].\n\n · >.\n\n ·  Keyboard · inel  *(init: lator · :\n\n · .\n\n ·  About · inem)*
- `key R_z`: %.\n\n ·  Keyboard · .\n\n · ].\n\n · 。\n\n · ".\n\n · >.\n\n · _band  *(init: .\n\n · :\n\n ·  About · "),\n\n · lator)*
- `query S`: .". · !". · .'. · “. ·  """. · ']. ·  {}'. · ”.  *(init: “. · %). · .". · ]'). ·  {}'.)*
- `query S_z`: ". · ”. · .'. · ']. · !". · .". ·  {}'. ·  """.  *(init: ”. · “. · %). · `). · %.)*
- `query R`: \xa0 · :\n\n ·  :\n\n · \xa0\xa0\xa0 · \xa0\xa0 · \ufeff\n\n ·  However ·  "."  *(init: :\n\n · \xa0 ·  :\n\n · \xa0\xa0 · \xa0\xa0\xa0)*
- `query R_z`:  However ·  "." · :\n\n · \ufeff\n\n ·  ""\n\n ·  Neither ·  :\n\n · .cbo  *(init: :\n\n ·  However · ：\n\n ·  "." · \ufeff\n\n)*

**Top keys:**

-  not worth it, simply to make a better cocktail⟪.⏎⏎⟫Cock
-  conversation. This helps you to communicate on mutual ground⟪.⏎⏎⟫Preunder
-  symptoms of stones, will vary from individual to individual⟪.⏎⏎⟫The block
-  hell, or wet and cool fungi growing intermission⟪.⏎⏎⟫Once a
-  TV works. It's what we're used to⟪."⏎⏎⟫The Mart
-  this radiation for black holes of stellar mass or greater⟪.⏎⟫Objects whose
-  I thought the following claim sounds bit out of character⟪.⏎⏎⟫The Gandhi
-  tell in a second or two what he's about⟪.⏎⏎⟫I'm

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to increase labor rates as well as costs⟦.⟧  →   sell similar products at lower prices⟪.⏎⏎⟫In  (0.52, h14)
-  could lead to serious illness from salmonella⟦.”⟧  →   simply to make a better cocktail⟪.⏎⏎⟫C  (0.43, h14)
-  well and not create false expectations through it⟦.⟧  →   strong and receptive to your content⟪.⏎⏎⟫As  (0.17, h14)
-  lithotripsy before endoscopic removal⟦.⟧  →   are used through the working channels⟪.⏎⏎⟫Small  (0.16, h14)
-  further withdrawal headache develops, and so on⟦.⟧  →   coffee - a caffeine withdrawal headache⟪.⏎⟫You  (0.40, h14)
-  practical arrangements in both military and civilian fields⟦.⟧  →  -Israel Peace Treaty (1979⟪).⏎⏎⟫     (0.16, h14)

#### L4 kv7 c36 (head h15) — work 0.015, rate 0.857 | cos(k, init)=0.63, cos(q, init)=0.75, cos(k, q)=+0.49

**Lens reads (trained; init in parentheses):**

- `key S`:  NEWS ·  THIS · banner · \x19 · FIXME ·  shemale · www · thank  *(init: -url · ictured · Watch · (Photo · {:)*
- `key S_z`:  permalink · banner · :// · FIXME · -arrow · NDAR · /embed ·  NEWS  *(init: ictured · -url · _-_ · {: · (This)*
- `key R`: async · och · GENCY · INS · away · ub ·  Publisher · ATT  *(init: quette ·  Getty · .ly · ub · opic)*
- `key R_z`: 403 · async · .Be · _MAPPING ·  ni · <( · GENCY ·  merciless  *(init: quette ·  Getty · 403 ·  orange · 253)*
- `query S`:  THIS · FIX ·  antics · eeee · obble · :center · 09 ·  NEWS  *(init:  !\n · !\r\n · ~\n · :)\n · ,...\n)*
- `query S_z`: FIX · :center · .org · :)\n · _OBJ · ILI · obble · IGHLIGHT  *(init:  +\n ·  '\n ·  --\n ·  !\n · )(\n)*
- `query R`: \n\n ·  \xa0 \xa0 ·  >>\n\n ·  ép ·  \xa0 ·  :\n\n ·  #: ·  <![  *(init:  #: · N · .svg ·  ¦ · \tN)*
- `query R_z`:  \xa0 \xa0 · \n\n ·  ép ·  >>\n\n · .N ·  >\n\n · .: ·  #:  *(init:  >\n\n · .N · N ·  Logo · .PNG)*

**Top keys:**

- August 3, 2013) - News⟪ -⏎⟫Switch Lights
-  Shiritsu Ebisu Chuugaku — solarblade⟪ @⟫ 6
-  Aoitenshi⏎⏎« Prev Chapter ¦ Main⟪ Page⟫⏎⏎Chapter
- 5669463776_afe945920c_b⟪ (⟫1)⏎⏎
-  E S I G N • F A L L⟪ ⟫2 
-  wiki⏎Add New Page⏎Add New Page Talk⟪0⟫⏎⏎⏎Trans
- ⏎⏎⏎Escherichia coli Cluster Evaluation⏎⏎C⟪ite⟫ This Article
-  Master of Man, hence the similar title.smoke⟪⏎⏎⟫Predator

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  data you need, at what frequency.⏎⏎⟦share⟧  →  Other suggestions?⏎⏎share¦im⟪prove⟫ this  (0.65, h15)
-  simply allow RDC connections locally.⏎⏎share⟦¦⟧  →   in advanced!!⏎⏎share¦im⟪prove⟫ this  (0.19, h15)
-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.97, h15)
- , you'll find more options.⏎⏎share⟦¦⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (0.40, h15)
-  thank you, Indian Idol!⏎⏎⏎megan⟦ said⟧  →  , Indian Idol!⏎⏎⏎megan⟪ said⟫...⏎⏎  (0.42, h15)
- , such as calling foreign. will be⟦ updated⟧  →   as calling foreign. will be⟪ updated⟫ as  (0.52, h15)

#### L4 kv7 c94 (head h15) — work 0.015, rate 0.876 | cos(k, init)=0.73, cos(q, init)=0.84, cos(k, q)=+0.51

**Lens reads (trained; init in parentheses):**

- `key S`: ."\n\n\n\n · }\n\n\n\n · ]\n\n\n\n · })\n\n · );\n\n\n\n ·  ).\n\n · )\n\n\n\n\n · ).\n\n\n\n  *(init: ]\n\n\n\n · ')\n\n\n\n · })\n\n\n · "\n\n\n\n · .\n\n\n\n\n)*
- `key S_z`: ///\n\n · ."\n\n\n\n · ...)\n\n ·  })\n\n · );\n\n\n\n · ");\n\n ·  */\n\n · });\n\n  *(init: ;\n\n\n\n\n · .\n\n\n\n\n · !!!!\n\n ·  \n            \n · ()\n\n\n\n)*
- `key R`: :** · **\n\n · **\n · ** · **: · :</ ·  \xa0 \xa0 \xa0 \xa0 · :*  *(init: :</ · :** · **: · **\n\n · udas)*
- `key R_z`: :** · **\n · **\n\n · ** · öst · :* · **: · .–  *(init: :** · **\n\n · :</ ·  Aug · **:)*
- `query S`:  ;)\n\n ·  :)\n\n ·  ).\n\n ·  ..\n\n ·  😉\n\n ·  🙂\n\n · %).\n\n · ,.\n\n  *(init: .\n\n\n\n ·  ).\n\n ·  :)\n\n ·  ;)\n\n ·  🙂\n\n)*
- `query S_z`: %).\n\n · %.\n\n · ,.\n\n ·  ).\n\n · 。\n\n · ?\n\n\n\n ·  ..\n\n ·  .\n\n  *(init: .\n\n\n\n · %.\n\n ·  ..\n\n · ,.\n\n · ?\n\n\n\n)*
- `query R`: :** · **: · *: · :</ · : · $: · ]: · ]**  *(init: :** · **: · : · *: · !:)*
- `query R_z`: :** · **: · :</ · *: · $: · : · ]: · :*  *(init: :** · **: · : · *: · !:)*

**Top keys:**

-  center of our Milky Way.⏎⏎Stellar black holes⟪⏎⏎⟫In theory
- don't judge!).⏎⏎Tea, and more tea⟪.⏎⟫All.
-  response to this threat to their security.⏎⏎Military changes⟪⏎⏎⟫The new
-  yet. Eventually I just gave up.⏎⏎Playing games⟪!⏎⏎⟫Finally party
-  tons of space inside the desktop.⏎⏎IKEA hunting⟪⏎⏎⟫I went
-  gradually progresses toward dementia and paralysis.⏎⏎Pellagra⟪:⟫ A disease
-  and from other flowers.⏎⏎    Family and Genus⟪⏎⏎⟫    Orch
-  for the materials that you need.⏎⏎House Renovation⟪⏎⏎⟫Never go

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  day. Not all caffeinated of course⟦.⏎⏎⟧  →  Tea, and more tea⟪.⏎⟫All  (0.67, h15)
-  and all the things she got to do⟦!⏎⏎⟧  →  tin ready for the big party⟪!⏎⏎⟫We  (0.49, h15)
-  center of the flower that holds the pollen⟦.⏎⏎⏎⟧  →   three petals and three sepals⟪.⟫ Lily  (0.45, h15)
-  infection⏎Huntington's chorea⟦⏎⏎⟧  →   metal toxicity⏎⏎Less Well-known⟪⏎⟫Psych  (0.77, h15)
-  agencies, that makes them ...⏎⏎Private Actors⟦,⟧  →   Leagues or Teams Public Entities⟪?⏎⏎⟫You  (0.29, h15)
-  their attention strong and receptive to your content⟦.⏎⏎⟧  →   mutual ground.⏎⏎Preunderstanding⟪ –⟫ A  (0.32, h15)

### L9 kv0

#### L9 kv0 c122 (head h0) — work 0.034, rate 0.887 | cos(k, init)=0.38, cos(q, init)=0.37, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`: …the · \tthe · /the · _the · (the · THE ·  teh ·  THE  *(init:  orgy · Skeleton ·  circus ·  skeleton ·  notoriously)*
- `key S_z`: /the · _the ·  teh · …the · \tthe ·  nella · :The ·  thé  *(init: .calendar · Skeleton ·  Jahr ·  brace ·  histoire)*
- `key R`:  following ·  same ·  preceding ·  surrounding · oph ·  entirety ·  latter ·  aforementioned  *(init: adol · nton · opoly · -like ·  comprised)*
- `key R_z`: (ro ·  surrounding ·  preceding ·  following ·  originating · oph ·  same · (ob  *(init:  worthy · -like · opoly ·  documenting ·  hell)*
- `query S`:  thrive ·  sheer ·  largely ·  vastly ·  arguably ·  burgeoning ·  staunch ·  solely  *(init:  scary ·  huge ·  weird ·  bizarre ·  vastly)*
- `query S_z`:  spont ·  aute ·  fame ·  payable ·  thrive ·  virt ·  thicker ·  striving  *(init:  simplest ·  superb ·  sebuah ·  simpler ·  kinds)*
- `query R`: \n · \n\n · , · ...\n · /ex · \r\n ·  form ·  equivalent  *(init:  a ·  yet · 一个 ·  sebuah ·  version)*
- `query R_z`: \n · /ex · \n\n · / · \r\n · , · /c · -c  *(init: 一个 ·  yet ·  sebuah ·  analog ·  uma)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
-  provided here will no doubt benefit those readers dealing with⟪ the⟫ problem abroad
-  I feel it's important to take a look at⟪ the⟫ realities of
-  save his career. Almost any player that comes to⟪ the⟫ Bluehole
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  and open data, which brought value and purpose to⟪ the⟫ data—
-  legal expert, you'll hear plenty of questions about⟪ the⟫ First Amendment

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  starts production of FSH (Fol⟦lic⟧  →  ⟪S⟫oya  (0.63, h0)
- , OR⏎⏎Center for Problem-Orient⟦ed⟧  →  ⟪201⟫5  (0.84, h0)
-  community.⏎⏎The American Heritage Dictionary of the⟦ English⟧  →  ⟪Why⟫ “  (0.79, h0)
- ome dynamics and control of prote⟦ost⟧  →  ⟪•⟫ E  (0.47, h0)
-  At times the two countries have 'ag⟦reed⟧  →  ⟪Ele⟫ven  (0.75, h0)
-  growth⏎⏎Physiologic gynecom⟦ast⟧  →  ⟪G⟫yn  (0.79, h0)

#### L9 kv0 c92 (head h1) — work 0.034, rate 0.880 | cos(k, init)=0.51, cos(q, init)=0.74, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`:  longitudinal · Platform ·  WebSocket ·  Accordingly ·  __________________________________ ·  underway ·  INTERNATIONAL · PLATFORM  *(init:  meticulously ·  proliferation ·  longitudinal ·  unanimous ·  tirelessly)*
- `key S_z`:  __________________________________ ·                                                              ·  ================================================= · **************************************** · .Extension ·  WebSocket · ---------------------------------------------------------------------- ·  longitudinal  *(init:  kinase ·  tqdm ·  whisk ·  seismic ·  longitudinal)*
- `key R`:  therefore ·  furthermore ·  thereby ·  fortunately ·  also ·  consequently ·  thus ·  capped  *(init: monic · \xa0 · hap ·  hence ·  :\n\n\n\n)*
- `key R_z`:  furthermore ·  therefore ·  thereby ·  capped ·  fortunately ·  also ·  although · sequently  *(init:  Therefore ·  hence · monic ·  Hence ·  :\n\n\n\n)*
- `query S`:  onslaught ·  abound ·  understandably ·  underway ·  hopefully ·  anyway ·  problematic ·  headquarters  *(init:  understandably ·  underway ·  abound ·  problematic ·  arguably)*
- `query S_z`:  underway ·  resulted ·  anatomy ·  anyway ·  onslaught · -example ·  endeavors ·  benchmarks  *(init:  underway ·  trio ·  problematic ·  meticulously ·  intrigued)*
- `query R`: . · :\n · .\n · .[ · ; · :\n\n · .\\ · :.  *(init: . · :\n\n ·  ** · :\n · \xa0)*
- `query R_z`: . · .[ · .\\ · .\n · ; · 。 · :\n · .<  *(init: . · .The ·  ** · :\n\n · :\n)*

**Top keys:**

-  to improve specificity, thereby avoiding fruitless investigative efforts⟪ (⟫1).
-  change into the combatant suit in the locker room⟪.⏎⟫When I
-  games, more sophisticated menus, toys, etc.⟪,"⟫ says Darren
-  years, probably took four years before it got discovered⟪.⟫ Earlier,
-  deal with the poor should always be through private charity⟪.⏎⏎⟫However,
- HL in terms of being a little overexposed⟪."⟫ That's
-  at the wrong time, targeted as an easy mark⟪.⏎⟫  •
-  the central means by which totalitarian regimes control their populace⟪.⏎⏎⟫To do

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  how they choose a restaurant for family dining⟦ occasions⟧  →   menus, toys, etc.⟪,"⟫ says  (0.18, h1)
- , I can’t help but enjoy it⟦ nonetheless⟧  →  ella” by a long shot⟪.⏎⏎⟫2  (0.48, h1)
-  you up into the wee hours of the⟦ night⟧  →   looking in windows and checking doors⟪.⟫ You  (0.12, h1)
- , since hockey is played on ice.⏎⟦ ⟧  →   hockey is played on ice.⏎⟪ ⟫   (0.67, h1)
-  "justice vs. charity" argument.⏎⏎⟦2⟧  →  , John 12:8⟪⏎⏎⟫These  (0.55, h1)
-  epidemiologically meaningful than the original cluster remains⟦ unclear⟧  →   avoiding fruitless investigative efforts (⟪1⟫).  (0.16, h1)

#### L9 kv0 c64 (head h0) — work 0.030, rate 0.836 | cos(k, init)=0.23, cos(q, init)=0.17, cos(k, q)=-0.27

**Lens reads (trained; init in parentheses):**

- `key S`:  🙂\n\n ·  😉\n\n ·  :)\n\n · .).\n\n · !).\n\n · ;}\n\n ·  ....\n\n · }))\n\n  *(init: /or ·  thus ·  yet ·  nevertheless ·  somehow)*
- `key S_z`: .</ · !? ·  }, · !).\n\n · ()? · .And ·  >>\n\n ·  ;\n  *(init:  NAND · /per ·  AND ·  and ·  inout)*
- `key R`: alus ·  refer · ¦- · ¦[ · reau ·  gauche · associ · allback  *(init: /or · amp · ROID ·  consequently ·  hence)*
- `key R_z`: 是 ·  refer · alus ·  subscribe · ]])\n\n · は ·  是 · ])\n\n  *(init: /or · amp ·  consequently ·  hence · ROID)*
- `query S`:  thrive ·  sheer ·  vastly ·  abound ·  intensely ·  rampant ·  vibrant ·  shimmer  *(init:  rivers ·  liquidity ·  fermented ·  setText ·  hectares)*
- `query S_z`:  aute ·  Citadel ·  Vale ·  vase ·  spont ·  visas ·  tapered ·  thrive  *(init: 税 ·  threading ·  sant · Highest · erging)*
- `query R`: , · \n · \n\n · /co ·  familiar · \r\n · -type · lessly  *(init:  and ·  AND ·  versus · emand ·  or)*
- `query R_z`: , · \n · /co · \n\n · / · \r\n · -type ·  sequ  *(init:  and ·  AND · 和 ·  or ·  versus)*

**Top keys:**

-  starting with ...⏎⏎Does This Mean Free Speech is Dead⟪?⏎⏎⟫Yes,
-  for the materials that you need.⏎⏎House Renovation⟪⏎⏎⟫Never go
-  I mean thank you, Indian Idol!⏎⏎⏎megan⟪ said⟫...⏎⏎i
- ities of Living in a Solar-Powered Tiny House⟪⏎⏎⟫I'm
- : So where do you see growth happening?⏎⏎⏎Q⟪:⟫ You sound
-  in males.⏎⏎deca cycle results boldenone⟪⏎⏎⟫An End
-  Master of Man, hence the similar title.smoke⟪⏎⏎⟫Predator
- ic deviation of his philosophy.⏎⏎⏎anilkurup⟪ said⟫...⏎⏎The

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  community.⏎⏎The American Heritage Dictionary of the⟦ English⟧  →  ⟪Why⟫ “  (0.79, h0)
-  of microscopic fibers suspended in cerebrosp⟦inal⟧  →  ⟪Brain⟫ Injury  (0.64, h0)
- als. Lily flowers typically have six st⟦am⟧  →  ⟪The⟫ Difference  (0.71, h0)
-  century by John Michell and Pierre-S⟦imon⟧  →  ⟪Saturday⟫,  (0.71, h0)
-  by researchers from the London School of Hy⟦giene⟧  →  ⟪New⟫ Research  (0.56, h0)
-  growth⏎⏎Physiologic gynecom⟦ast⟧  →  ⟪G⟫yn  (0.79, h0)

#### L9 kv0 c20 (head h1) — work 0.028, rate 0.867 | cos(k, init)=0.34, cos(q, init)=0.35, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  teh · …the · \tthe ·  maybe ·  THE ·  wanna · ’ve · been  *(init: LEAR · ９ · ('? · _HEADERS · UNC)*
- `key S_z`:  teh · _the ·  youre ·  theano ·  wanna · \tthe ·  THE · …the  *(init: LEAR ·  Gilles · (Expected ·  ((' · ((')*
- `key R`: apo ·  very · hone · ит · pto ·  following ·  way ·  box  *(init: л · presence · .Configure ·  presence · /find)*
- `key R_z`: apo · ит ·  very · pto · _ap · hone · assic ·  upper  *(init: л · .Configure · presence · Configuration · -android)*
- `query S`:  angst ·  folks ·  (?) ·  paperback ·  freaking ·  Spotlight ·  Meyer ·  squarely  *(init: )). · !). · ]'). · ]). · %).)*
- `query S_z`: ^. · 】, · !). · }}} · "]\'). · ]] · )” · `]  *(init:  []. · !). · *. · %). · .).)*
- `query R`:  also · [source ·  is ·  are · dana ·  »\n\n ·  I ·  Oct  *(init:  says ·  seems ·  appears ·  note ·  I)*
- `query R_z`:  Oct ·  is ·  are · [source ·  Feb ·  also · pling ·  PROC  *(init:  seems ·  says ·  appears ·  suggests ·  noted)*

**Top keys:**

-  to mid-size enterprises are still vulnerable. There remains⟪ the⟫ difficulty in
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  up call to do something about it.⏎⏎We expect⟪ the⟫ proportion of
-  was born and brought up. Even then I thought⟪ the⟫ following claim
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-       Shore movies. ⏎     We can't say⟪ the⟫ same for
-  the world. The speaker or writer needs to make⟪ the⟫ message tailored
-  for biochemical and genetic work. The evolutionary conservation of⟪ the⟫ proteost

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  retail, travel, and CPG industries⟦.⏎⏎⟧  →  ⟪Not⟫ So  (0.85, h1)
- ⏎⏎⏎Escherichia coli Cluster Evaluation⟦⏎⏎⟧  →  ⟪⏎⏎⟫Volume  (0.72, h1)
-  cerevisiae. eLIFE.⟦ ⟧  →  ⟪•⟫ E  (0.79, h0)
-  Action, activity and the chance to play⟦⏎⏎⟧  →  ⟪Say⟫ it  (0.90, h1)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.96, h0)
-  accessed July 7, 2020⟦,⏎⏎⟧  →  ⟪Communication⟫ and  (0.70, h1)

### L9 kv1

#### L9 kv1 c22 (head h3) — work 0.028, rate 0.875 | cos(k, init)=0.19, cos(q, init)=0.36, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  dames ·  luxe ·  homers ·  gigantic ·  murky ·  crappy ·  Milano ·  jihadist  *(init:  nonexistent ·  oneself ·  none · -existent ·  whatsoever)*
- `key S_z`: cname ·  dames ·  Tits · _indx ·  Milano · _ctxt · nett · ptype  *(init:  nada ·  none · none · OrDefault · exact)*
- `key R`:  so · irc ·  aforementioned · oph · /etc · -ing · oret ·  above  *(init: yssey · continent · @mail · akes · crest)*
- `key R_z`: irc ·  so ·  Capcom ·  Flor ·  Poz · /b ·  BEN ·  pas  *(init: continent · . · @mail · yssey · crest)*
- `query S`:  sheer ·  freaking ·  downright ·  largely ·  arguably ·  staunch ·  fierce ·  solely  *(init:  abide ·  prayer ·  scared ·  rumor ·  screwed)*
- `query S_z`:  paid ·  paying ·  quanto ·  cyn ·  sheer ·  Paid ·  virt ·  slain  *(init: .bid · .on ·  ordin ·  onMouse ·  raison)*
- `query R`:  traffic ·  eyes ·  series · ...</ · ...' ·  off · ..."\n ·  eye  *(init:  anywhere ·  thereof ·  across ·  anyway ·  alive)*
- `query R_z`: / · ...' ·  eyes ·  series ·  traffic ·  fur ·  underway ·  spin  *(init:  anywhere ·  across ·  anyway · None ·  of)*

**Top keys:**

-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  during ovulation.⏎    FSH is released at⟪ the⟫ start of
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  to ensure an increase in value or economic efficiency for⟪ the⟫ company.
- niacin) in the diet or poor absorption of⟪ the⟫ vitamin.
-  also tends to involve the countries most at risk from⟪ the⟫ calamitous
- , or from slender roots that sprout leaves from⟪ the⟫ tips.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  migrating emails from one Imap to another⟦ I⟧  →   as migrating emails from one I⟪map⟫ to  (1.00, h3)
-  should slide off like water off a duck⟦'s⟧  →  ⟪Wednesday⟫,  (0.54, h3)
- 8⏎⏎As 2018 draws to⟦ a⟧  →  ⟪Cy⟫ber  (0.86, h3)
- I was recently nominated for the Sisterhood⟦ of⟧  →  4⏎⏎Sisterhood of⟪ the⟫ World  (0.69, h3)
-  OR⏎⏎Center for Problem-Oriented⟦ Pol⟧  →  ⟪201⟫5  (0.82, h3)
-  a national government of the people, by⟦ the⟧  →   support a national government of the⟪ people⟫,  (0.94, h3)

#### L9 kv1 c96 (head h2) — work 0.019, rate 0.866 | cos(k, init)=0.55, cos(q, init)=0.77, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`: -ish ·  notwithstanding ·  researchers ·  researcher ·  disagrees ·  heartbreaking ·  nevertheless ·  earthquake  *(init:  undergraduate ·  influenced ·  incorporation ·  sophistication ·  usefulness)*
- `key S_z`:  earthquake ·  earthquakes · /questions · -comments · -\n ·  Interested ·  heartbeat ·  __________________________________  *(init:  dissatisfaction ·  dependence · employment ·  incorporation ·  undergraduate)*
- `key R`: —\n\n · \xa0\xa0\xa0 · alus · #: ·  basically · /.\n\n · \xa0\xa0\xa0\xa0\xa0\xa0\xa0 · ORY  *(init: nero · their · ency · They · listen)*
- `key R_z`: —\n\n · /.\n\n · alus ·  basically · ORY · ###\n\n ·  Hunger · ---\n\n  *(init: nero · listen ·  Garr · https ·  Hawkins)*
- `query S`:  -->\n\n ·  Kendrick · Concrete ·  Concrete · \n \n ·  Configuration ·  Cohen · Construction  *(init: \n \n ·  watershed ·  upholstery ·  aggregation ·  Structure)*
- `query S_z`:  -->\n\n · \n\n ·  Cohen · \n\n\n · Concrete ·                                                                           · \n \n · Occup  *(init:  watershed · .forEach · .structure ·  ................................ ·  Phrase)*
- `query R`:  impress ·  And · \xa0 · [url · gis ·  Load · zend ·  The  *(init: 11 ·  impress · \xa0 · and ·  And)*
- `query R_z`:  impress ·  And ·  If ·  Load · zend ·  With · [url ·  mostly  *(init: 11 ·  impress ·  And · And · and)*

**Top keys:**

-  stay balanced up there forever. Activity is not enough⟪.⏎⏎⏎⟫Is e
-  insight. The patient gradually progresses toward dementia and paralysis⟪.⏎⏎⟫Pell
-  form of sacred offering at temples adorned with erotic sculptures⟪.⏎⟫Rit
-  Sortie⏎⏎We are finally doing something evil-like⟪.⏎⏎⏎⟫It is
-  how he would be able to save his furniture business⟪.⏎⏎⟫Guill
-  for more than a couple of days at a time⟪.⏎⏎⟫On average
-  no doubt benefit those readers dealing with the problem abroad⟪.⏎⏎⟫Related Problems
-  that attitude of yours. And that wont be fun⟪."⏎⟫I grit

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  her son and the young woman from developing⟦.⏎⏎⏎⟧  →   are easy enough to live with⟪.⏎⏎⏎⟫Much  (0.45, h2)
-  up there forever. Activity is not enough⟦.⏎⏎⏎⟧  →   the action/activity conundrum⟪.⏎⏎⏎⟫1  (0.33, h2)
-  than a couple of days at a time⟦.⏎⏎⟧  →   couple of days at a time⟪.⏎⏎⟫On  (0.79, h2)
-  about how to earn cryptocurrencies, firewood⟦.⏎⏎⏎⟧  →   to earn cryptocurrencies, firewood⟪.⏎⏎⏎⟫2  (0.84, h2)
-  masses at the center of our Milky Way⟦.⏎⏎⟧  →   the center of our Milky Way⟪.⏎⏎⟫St  (0.65, h2)
-  center of the flower that holds the pollen⟦.⏎⏎⏎⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.42, h2)

#### L9 kv1 c71 (head h2) — work 0.018, rate 0.862 | cos(k, init)=0.45, cos(q, init)=0.62, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`:  thus ·  OTA ·  However ·  adaptation · &nbsp ·  article ·  Stephan ·  therefore  *(init: .GL · ám · datasets ·  subtype ·  WebSocket)*
- `key S_z`: istes · _border · ologi · (http · }[ · ILER ·  Mohamed · ossier  *(init: utm ·  subtype · (slug · .GL · éd)*
- `key R`: APS · itemap ·  nowrap ·  ↓ ·  permalink ·  misc · <![ ·  ·  *(init: chie · .Comparator ·  Share ·  share ·  SHARE)*
- `key R_z`:  ↓ ·  bibli · APS · EX ·  pts ·  misc · AP · itemap  *(init: .Comparator ·  OVER · Originally ·  parsley · .published)*
- `query S`:  stagn ·  oasis ·  superficial ·  immigrant ·  experi ·  migrant ·  Ironically ·  nostalg  *(init:  post ·  Post ·  Blog ·  Dust ·  blog)*
- `query S_z`:  stagn · ossier · igrant ·  submenu · ASF ·  testimon · optgroup ·  Anast  *(init:  vowel ·  Bulletin ·  oat · Moder ·  vide)*
- `query R`: ...\n · ...\n\n\n · CEE ·  forte · iola ·  ...\n · ionic ·  ...\n\n  *(init: ][/ ·  bookmark ·  misc · icont ·  forum)*
- `query R_z`: /sl ·  QList · CEE · ccc · ...\n · -domain · (i ·  domain  *(init:  fence · .Float ·  misc ·  spinner ·  forum)*

**Top keys:**

- Filed under: Shiritsu Ebisu Chuugaku⟪ —⟫ solarblade
- cherichia coli Cluster Evaluation⏎⏎Cite This⟪ Article⟫⏎⏎⏎Highlight
-  2014⏎⏎⏎Issue link:⏎⏎Contents of this⟪ Issue⟫⏎⏎⏎Page
-  legal issue and/or a location⏎⏎Find a Lawyer⟪⏎⏎⟫More Options
- Translated by: Aoitenshi⏎⏎« Prev⟪ Chapter⟫ ¦ Main
-  Abcede, Senior Editor/Tobacco, CSP⟪⏎⏎⟫Jim Fisher
-  US global militarization / FRFI 211 Oct⟪ /⟫ Nov 
- :"Communication and Individual Perception," in The Business Professor⟪,⟫ updated September

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you need, at what frequency.⏎⏎share⟦¦⟧  →  Other suggestions?⏎⏎share¦im⟪prove⟫ this  (0.52, h3)
-  thank you, Indian Idol!⏎⏎⏎megan⟦ said⟧  →  Sunday⟪,⟫ November  (0.55, h3)
-  advanced!!⏎⏎share¦improve this question⟦⏎⏎⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.68, h3)
-  from the barbaric deviation of his philosophy⟦.⏎⏎⏎⟧  →  Thursday⟪,⟫ January  (0.91, h3)
-  person from Napanee has, huh⟦?)⏎⏎⟧  →  Wednesday⟪,⟫ August  (0.95, h3)
- , you'll find more options.⏎⏎share⟦¦⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (0.38, h3)

#### L9 kv1 c3 (head h3) — work 0.015, rate 0.859 | cos(k, init)=0.44, cos(q, init)=0.55, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`: -esque ·  onstage ·  cuz ·  thereafter ·  whereby ·  meanwhile ·  succeeds ·  thereby  *(init:  Thur ·  Steph ·  Tue · .inst ·  situ)*
- `key S_z`: istingu ·  nrows ·  succeeds · Whilst ·  fim · ialias ·  breat ·  Lisp  *(init: .inst ·  Thur ·  durante ·  situ · _inst)*
- `key R`: /from ·  cap ·  either ·  Fifth ·  distant · wards · 达 · ints  *(init: here · gether · ater · accur · oco)*
- `key R_z`:  cap · 90 ·  distant · enable · /from · 达 · precated ·  sacr  *(init: here · gether · accur · exc · ater)*
- `query S`:  caveat ·  incompetence ·  believable ·  malfunction ·  nostalg ·  abound ·  personality ·  miser  *(init:  usefulness ·  incompetence ·  disagrees ·  propagated ·  functionalities)*
- `query S_z`: .DisplayName ·  incompetence ·  nostalg ·  malfunction · ToDevice ·  pension ·  culpa ·  Seminar  *(init: CellValue · stellung ·  pdata ·  Informationen ·  succeeded)*
- `query R`:  among ·  in ·  across ·  here ·  during ·  when ·  throughout ·  and  *(init:  in ·  throughout ·  across ·  on ·  from)*
- `query R_z`:  in ·  across ·  among ·  during ·  throughout ·  as ·  without ·  with  *(init:  in ·  throughout ·  across ·  on ·  within)*

**Top keys:**

- res, balloon dilators and laser fibers are used⟪ through⟫ the working
- , or develop over time as tissues swell and bleed⟪ within⟫ the head
-  on the study and a climate change and health scientist⟪at⟫ the University
-  sutras and prostitution was a form of sacred offering⟪ at⟫ temples adorned
-  to three instars, but separate and live independently⟪ after⟫ that.
-  call the police.⏎⏎You discover a burned out vehicle⟪ beside⟫ the road
-  be compatible with point-source spread when genetic drift exists⟪ within⟫ the reservoir
-  victims, as tourists are more prone to taking risks⟪ while⟫ on vacation

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 2 producing more than $100 billion in⟦ revenues⟧  →   supporting 204 million jobs,⟪2⟫ producing  (0.68, h3)
-  in the day, you could hardly do⟦ it⟧  →   You can't do that stuff⟪ back⟫ in  (0.48, h3)
-  speech). There is no right to free⟦ speech⟧  →   is no right to free speech⟪ at⟫ work  (0.41, h3)
-  during this season and work can be effortlessly⟦ done⟧  →   climate. Paints dry quickly⟪ during⟫ this  (0.19, h3)
-  the working channels.⏎⏎Small stones are removed⟦ directly⟧  →  ators and laser fibers are used⟪ through⟫ the  (0.37, h3)
-  New York, the moths produce two⟦ generations⟧  →   and will produce only one generation⟪ per⟫ year  (0.59, h3)

### L9 kv2

#### L9 kv2 c118 (head h4) — work 0.076, rate 0.819 | cos(k, init)=0.21, cos(q, init)=0.39, cos(k, q)=-0.20

**Lens reads (trained; init in parentheses):**

- `key S`:  sparkle ·  glamour ·  weird ·  glitter ·  nasty ·  glamorous ·  ugly ·  starvation  *(init:  overclock ·  incompetence ·  deterioration ·  degradation ·  devastation)*
- `key S_z`: snap · racial ·  glitter ·  starvation ·  strapon ·  Lookup · silver ·  unreal  *(init:  overturn ·  overclock · classified ·  incompet ·  retention)*
- `key R`:  of ·  and ·  or · /ex · ’s ·  that · -z · /int  *(init: ibilit · osp · both · ibles · itu)*
- `key R_z`:  of ·  and · /ex ·  that · -c · -m ·  or · /v  *(init: ibilit · osp · Grant · both ·  must)*
- `query S`:  freaking ·  our ·  very ·  an · ’ve · \tthe ·  a ·  their  *(init:  Increasing · Increasing ·  enormous ·  increasing ·  underlying)*
- `query S_z`:  of ·  to ·  for ·  an ·  a ·  with ·  and ·  OF  *(init: normal ·  controlling ·  reducing ·  diminishing ·  containing)*
- `query R`:  things ·  something ·  ours · verts ·  reasonable · abet ·  our ·  the  *(init: ferences · ibilit ·  personal · ieties · -stock)*
- `query R_z`:  reasonable · ']],\n · ooo · verts ·  things · "]],\n ·  ______ ·  something  *(init: ibilit · ferences · -stock ·  personal · abilit)*

**Top keys:**

-  similarity may be compatible with point-source spread when genetic⟪ drift⟫ exists within
-  office furniture section, I found this adjustable A-⟪Frame⟫ leg set
-  published a letter to the editor about the "thought⟪ police⟫." And
- (2) combine 3 months forecasting and back⟪casting⟫(reverse data
-  business.⏎⏎Guillermo needed to establish a competitive⟪ advantage⟫, this
-  I know. Everyone is living together at Fraser's⟪ Ridge⟫. Jamie
- . 59603, please head towards Departure⟪ Ward⟫ 6
- ).  Many people will require different amounts of food⟪ energy⟫ at various

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 20 20:21⏎⏎    And⟦ the⟧  →  ⟪Read⟫ The  (0.61, h4)
- )wasdissolvedinwater and⟦ the⟧  →  ⟪Gain⟫ up  (0.82, h5)
-  Haitians can solve their problems, and⟦ the⟧  →  ⟪Ay⟫iti  (0.77, h4)
-  of ⏎      time. The mentioning of⟦ the⟧  →  ⟪It⟫'s  (0.74, h4)
- . When all the other things are on⟦ the⟧  →  ⟪Home⟫ Ren  (0.84, h4)
- 13(3), 520.⏎⏎To⟦ the⟧  →  ⟪⏎⏎⟫Volume  (0.85, h4)

#### L9 kv2 c119 (head h4) — work 0.070, rate 0.832 | cos(k, init)=0.27, cos(q, init)=0.28, cos(k, q)=-0.37

**Lens reads (trained; init in parentheses):**

- `key S`: ])) · ]\r\n · ))) · }) · ))\r\n · ]) · '])) · >\r\n  *(init:  researched ·  experimented ·  researchers ·  researching ·  experimentation)*
- `key S_z`: . · ) · ] · \\) · } · }$ · ]$ · $  *(init:  experimented ·  disappeared ·  collaborated ·  residences ·  executed)*
- `key R`: antal · rière · for ·  theirs · 、“ · aight · .nasa ·  bev  *(init:  sang · ser ·  .\n\n ·  Gio · .what)*
- `key R_z`:  Cubs · for · conf · rière ·  "\'", ·  Miguel · 、“ · aight  *(init:  .\n\n · .what · .sat · "))\n\n ·  sang)*
- `query S`:  murky ·  innovate ·  glamorous ·  voyeur ·  intermitt ·  cornerstone ·  mundane ·  evenings  *(init:  redevelopment ·  competitiveness ·  countryside · pageTitle ·  ecosystems)*
- `query S_z`:  Newport ·  Québec · outfile ·  Colony ·  outfile ·  Newcastle ·  polyline ·  NAFTA  *(init:  countryCode · _capabilities ·  defaultValue · _cleanup · ParameterValue)*
- `query R`:  and · , · [ · . · ' · ( · -based · -g  *(init: quets · qua · quence · \n\n · stime)*
- `query R_z`:  and · , · . · [ · /s · ( · / · '  *(init: quence · . · quets · NEW · qua)*

**Top keys:**

-  to improve specificity, thereby avoiding fruitless investigative efforts⟪ (⟫1).
-  to take control of about 90 million user accounts⟪.⟫  Facebook
-  operation.’⏎⏎Walking while checking the map for ten minutes⟪,⟫ I arrive
-  need to convert your energy to use regular appliances⟪⏎⏎⟫Like I
-  Definitely their worst A-side after becoming major for sure⟪.⏎⏎⟫3.
-  needs to get out of Toronto to save his career⟪.⟫ Almost any
-  games, more sophisticated menus, toys, etc.⟪,"⟫ says Darren
-  TV remote.⏎⏎"Youtube just changed their layout again⟪,"⟫ said Carey

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- élissa Désormeaux-P⟦ou⟧  →  ⟪Review⟫:  (0.91, h5)
-  why Indian Idol is becoming such a compelling⟦ show⟧  →  4 is such a compelling show⟪⏎⏎⟫Let  (0.70, h4)
- 2 week history of chills and non⟦-product⟧  →  ⟪This⟫   (0.98, h4)
-  "favorite" misintepreted⟦ Scripture⟧  →  ⟪Thursday⟫,  (0.93, h4)
-  Portland, OR⏎⏎Center for Problem-O⟦rient⟧  →  ⟪201⟫5  (0.96, h5)
- 1 overall draft choice should slide off like⟦ water⟧  →  ⟪Wednesday⟫,  (0.95, h4)

#### L9 kv2 c65 (head h4) — work 0.064, rate 0.835 | cos(k, init)=0.31, cos(q, init)=0.42, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`: -esque ·  murky ·  weird ·  sheer ·  utterly ·  nicer ·  ensued ·  bizarre  *(init: ’ll ·  Heal · ambient · 'll · dens)*
- `key S_z`:  Evel · _instr ·  disap ·  indx · illusion ·  Dungeon · outfile ·  Dirk  *(init:  inve · -wage · undle · dens ·  Heal)*
- `key R`: fully ·  to · able · ’s ·  of ·  that · /ex · ,  *(init: GLOBALS · bilt ·  clue · chrift · rou)*
- `key R_z`:  to · fully · able ·  that ·  of · , · -up ·  at  *(init: GLOBALS ·  clue · bilt ·  Axe ·  denial)*
- `query S`:  pillars ·  omnip ·  voxel ·  pillar ·  hub ·  scar ·  Cod ·  stub  *(init:  abound ·  freaking ·  largely ·  badass ·  waving)*
- `query S_z`: Stub ·  Cod ·  stub ·  rol · Cod · -reg · stub ·  Stub  *(init:  expres ·  Andreas · illow ·  Pearce ·  booths)*
- `query R`:  and ·  that · , ·  vs ·  or · -based ·  of · /  *(init: On · -on · yne ·  our ·  On)*
- `query R_z`:  and ·  or · / ·  that · , ·  vs ·  of · -based  *(init: On · -on ·  SB · IV ·  On)*

**Top keys:**

- Ice cream cone cupcakes were a huge hit!⏎⏎Had⟪ley⟫ had a
-  server you are trying to connect to) needs to⟪ allow⟫ the correct
- , everything about their profiles is suspect, including their⟪ End⟫orsements
- 43 pages.⏎Academic literature review⏎  •⟪ Show⟫ author(s
- ⏎⏎Without a police presence–without an authoritative,⟪ trained⟫ presence to
- () and getAdditionalBlock() does not need to⟪ hold⟫ the global
-  you have a control over your server, I will⟪ recommend⟫ using P
- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎Find a Lawyer⏎⏎More Options⏎⏎⟦Donald⟧  →  ⟪Skip⟫ to  (0.97, h4)
-  al and social consequences. CHAPTER 20⟦ EM⟧  →  ⟪Gain⟫ up  (0.99, h4)
- yno removal surgery korea out.⏎⏎⟦Con⟧  →  ⟪G⟫yn  (0.90, h4)
-  Lee⏎⏎I’ve reviewed themes for N⟦AR⟧  →  ⟪K⟫ur  (0.96, h4)
- ⏎Species: A. luna⏎⟦Bin⟧  →  ⟪Act⟫ias  (0.94, h4)
- , 2015 Portland, OR⏎⏎⟦Center⟧  →  ⟪201⟫5  (0.96, h4)

#### L9 kv2 c120 (head h5) — work 0.047, rate 0.802 | cos(k, init)=0.35, cos(q, init)=0.23, cos(k, q)=+0.41

**Lens reads (trained; init in parentheses):**

- `key S`: ]\r\n · ))\r\n · );\r\n · ])\r\n · ])\n · )\r\n · ]\r\n\r\n · ])\r\n\r\n  *(init: ORIES · IBILITY ·                                                           ·                                                             ·  VARIABLE)*
- `key S_z`: . · ) · \r\n · $ · ;\r\n · ] · \\) · );\r\n  *(init: IBILITY ·  INTERRUPTION · LING · ORIES · ATTER)*
- `key R`: rière ·  theirs ·  possibly · /or · uti · /she · thes ·  sorts  *(init: thon · oro · .nasa ·  alike · eler)*
- `key R_z`: rière ·  possibly ·  Cubs · uti · DataBase ·  Daly · aight · thes  *(init:  disap · .nasa · business · aset ·  também)*
- `query S`:  they ·  also ·  you ·  very ·  it ·  we ·  They ·  only  *(init: 66 · ;. · …. · ,. ·  🙂)*
- `query S_z`:  they ·  them · ) ·  it ·  are ·  a ·  is ·  he  *(init: ,. · ½ · -. · …. ·  BLOCK)*
- `query R`:  kind ·  basically ·  probably ·  simply · \xa0 ·  KIND ·  the ·  more  *(init:  also ·  Also ·  vice ·  likewise ·  similarly)*
- `query R_z`:  kind ·  KIND ·  kinds ·  simply ·  more ·  sort · nt ·  great  *(init:  Also ·  also ·  vice ·  similarly ·  likewise)*

**Top keys:**

-  to improve specificity, thereby avoiding fruitless investigative efforts⟪ (⟫1).
-  need to convert your energy to use regular appliances⟪⏎⏎⟫Like I
-  needs to get out of Toronto to save his career⟪.⟫ Almost any
-  to take control of about 90 million user accounts⟪.⟫  Facebook
- especially if birth control was applied). Another common manifestation⟪ of⟫ a transit
-  and misleading diagnosis."Disperceptions of unknown cause⟪"⟫ is a
-  operation.’⏎⏎Walking while checking the map for ten minutes⟪,⟫ I arrive
-  careful not to close the door behind her.⏎Think⟪.⟫ Somebody must

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  55 58 44 23⟦⏎⟧  →  ⟪•⟫ E  (0.75, h4)
-  of chills and non-productive cough⟦.⟧  →  ⟪This⟫   (0.84, h5)
-   (Redirected from Luna moth⟦)⏎⟧  →  ⟪Act⟫ias  (0.96, h4)
-  Action, activity and the chance to play⟦⏎⏎⟧  →  ⟪Say⟫ it  (0.89, h4)
- 6:12 am⏎⏎⏎Track Listing⏎⏎⟦ ⟧  →  ⟪K⟫ur  (0.93, h4)
- idents⏎⏎Brain Injury Lawyers⏎⏎Car accidents⟦ are⟧  →  ⟪Brain⟫ Injury  (0.88, h4)

### L9 kv3

#### L9 kv3 c89 (head h7) — work 0.029, rate 0.908 | cos(k, init)=0.33, cos(q, init)=0.34, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`: :The · The · .The · …the ·  mastur ·  The · *******\n · .checkBox  *(init:  blah ·  cocci · blah ·  chicken ·  hubby)*
- `key S_z`:  Ruiz · .drawRect · _cookies · .SK · .Keys · ầu · Delayed ·  ^=  *(init:  cocci ·  blah · .php · blah ·  chicken)*
- `key R`:  following · oretical ·  aforementioned ·  above ·  quickest · oret ·  next ·  Blake  *(init: ¦ ·  everybody · oster · pe ·  unf)*
- `key R_z`:  following ·  aforementioned ·  CAP ·  Blake ·  quickest · =o · (GL ·  #@  *(init: neighbors · .neighbors ·  says ·  everybody ·  saying)*
- `query S`:  fierce ·  supposedly ·  rampant ·  largely ·  arguably ·  huge ·  heavily ·  fearless  *(init:  politicians ·  doctors ·  unemployed ·  preaching ·  moms)*
- `query S_z`:  troop ·  bedroom ·  fierce ·  tame · _friend ·  cuff ·  mage ·  tavern  *(init:  unemployed ·  answering ·  Presidential ·  Presidency ·  Uncle)*
- `query R`:  co · acco ·  a · onne ·  that ·  comple ·  whatever ·  familiar  *(init:  phrases ·  slogans ·  slogan ·  reassuring ·  ga)*
- `query R_z`:  comple ·  co ·  tight ·  a ·  discipline · ／ · onn ·  str  *(init:  phrases ·  garbage ·  ga ·  phrase ·  slogans)*

**Top keys:**

-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  her narrow-mindedness and overprotectiveness. Around⟪ the⟫ edges
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are
-  be sending 200 Canadian military trainers to Ukraine.⏎⏎⟪The⟫ $2
-  or determine whether a buyer’s offer is reasonable.⏎⏎⟪The⟫ process can
-  your link it does not sound applicable at all.⟪ The⟫ market cares

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . If the ratio is to be ⟦1⟧  →   milk and water is 2⟪ :⟫   (0.43, h7)
- us operandi was to establish relationships with⟦ the⟧  →  ⟪Cy⟫ber  (0.77, h7)
-  you this rule: 'The one who⟦ is⟧  →  ⟪Thursday⟫,  (0.77, h7)
- . The new study, while rough around⟦ the⟧  →   new study, while rough around⟪ the⟫ edges  (0.37, h6)
-  anyplace in Texas is popular--1⟦,⟧  →  ⟪What⟫ Are  (0.61, h7)
- ด are a sudden surprise to find out⟦ you⟧  →  ⟪Have⟫ you  (0.93, h7)

#### L9 kv3 c112 (head h7) — work 0.017, rate 0.860 | cos(k, init)=0.30, cos(q, init)=0.50, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe ·  Recently · nThe ·  The · The · /the · -The · >The  *(init: (optimizer ·  server · Ag ·  Server · ificacion)*
- `key S_z`: -The · :The · /the · nThe ·  The · >The · The · \tThe  *(init: .vars · mods · .answers · edi · /bootstrap)*
- `key R`:  foregoing · oretical ·  latest ·  following · \xa0 · ore ·  hosts ·  preceding  *(init: \xa0\xa0 · \xa0 ·  Gaw · \xa0\xa0\xa0 ·  \xa0)*
- `key R_z`:  foregoing ·  OA ·  skeptic ·  TN · 376 ·  contrary · ore ·  EDIT  *(init:  Gaw ·  passionately · Toggle ·  learner ·  remote)*
- `query S`:  eclectic ·  thrive ·  gladly ·  thriving ·  overwhelmingly ·  addictive ·  Downtown ·  glamorous  *(init:  instead ·  buzz ·  mostly ·  popularity ·  curious)*
- `query S_z`: optgroup ·  Wick ·  Fla ·  vape · vanized ·  addictive · .getElementsByTagName · _hover  *(init: avirus ·  attracted ·  Ronaldo · ocurrency ·  permalink)*
- `query R`: mina ·  living · nev ·  live · idor · asant · unte ·  **  *(init:  www ·  coment · oli ·  bounce ·  unwanted)*
- `query R_z`: Hi · mina · nev ·  Hi · asant · unicode ·  val ·  living  *(init:  unwanted · _accept ·  www · oli ·  bounce)*

**Top keys:**

-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  sun sets behind a smokestack in Kansas City.⏎⏎⟪The⟫ sun sets
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  have not come across a song that IS tied to⟪ the⟫ series and
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  thank you, Indian Idol!⏎⏎⏎megan⟦ said⟧  →   02, 2008⟪⏎⏎⟫Why  (0.30, h7)
- LAN IP Address" –  Matt Jun⟦ ⟧  →  ⟪Take⟫ the  (0.46, h7)
-  of his philosophy.⏎⏎⏎anilkurup⟦ said⟧  →   philosophy.⏎⏎⏎anilkurup⟪ said⟫...⏎⏎  (0.36, h7)
- ies!⏎⏎⏎Saturday, November 8,⟦ ⟧  →  ⟪This⟫ blog  (0.62, h7)
-  you need, at what frequency.⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.14, h6)
- ⏎only $10⏎Minimum option price⟦⏎⏎⟧  →  ⏎only $10⏎Minimum⟪ option⟫ price  (0.33, h7)

#### L9 kv3 c10 (head h7) — work 0.017, rate 0.847 | cos(k, init)=0.57, cos(q, init)=0.68, cos(k, q)=+0.37

**Lens reads (trained; init in parentheses):**

- `key S`:  beautiful ·  sunlight ·  beauty ·  breathtaking · beautiful ·  brighter ·  newborn ·  sun  *(init:  beautiful ·  beauty ·  lovely ·  beautifully ·  Beauty)*
- `key S_z`: atoms ·  sunlight · 例如 · 255 · birth · Highest · (outputs ·  radi  *(init:  beauty · ouston ·  Beauty ·  divine · blue)*
- `key R`: isto · osten ·  gaz · orsi ·  poems · igans · ...( · ills  *(init:  transl · thon · 造 · (static · ori)*
- `key R_z`: isto ·  poems ·  gaz · orsi · igans ·  ta ·  poem ·  ref  *(init: 造 ·  poets ·  transl · .port ·  embroidered)*
- `query S`:  startling ·  spacious ·  breathtaking ·  snow ·  sky ·  stadium ·  astounding · -acre  *(init:  flood · .lineTo ·  floods · _longitude · cao)*
- `query S_z`: mploy · -acre ·  Fountain · atte ·  flood · lung · prung · _CONT  *(init:  flood · .lineTo ·  floods · atoms · ForeColor)*
- `query R`: Cause ·  weather ·  shots ·  rain · ARN · LOBAL ·  open · var  *(init: ysi · imag · arest ·  vegetation ·  God)*
- `query R_z`: unities · LOBAL · umar ·  variability · ARN · Cause ·  weather · _MULT  *(init:  circum ·  God · imag · God · ysi)*

**Top keys:**

-  showers and told them to admire the "beautiful black⟪ bodies⟫."⏎⏎Yeah
- -speaker, eighty million people were deprived of independent⟪ thought⟫. It
- . This means that usually our mind is not experiencing⟪ the⟫ present
-  anoxic brain injury is caused by a lack of⟪ oxygen⟫ to the
-  You wont have to worry about life and it's⟪ sorrow⟫. The
-  by saying "You must be from God because Your⟪ teachings⟫ are first
- . For example, Phalaenopsis, or⟪ moth⟫ orchids
- .⏎⏎You find that your neighbor’s daughter has been⟪ raped⟫ when she

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  understand that the original Greek renders the phrase⟦ "⟧  →   can see the kingdom of God⟪ unless⟫ they  (0.28, h7)
-  agitation of thought. Our thoughts are principally⟦ an⟧  →   The agitation is the agitation of⟪ thought⟫.  (0.49, h7)
- , “it expects what never was and⟦ never⟧  →  it expects what never was and⟪ never⟫ will  (0.56, h6)
-  told them to admire the "beautiful black⟦ bodies⟧  →   to admire the "beautiful black⟪ bodies⟫."⏎⏎  (0.60, h7)
-  their assets alone.⏎⏎A valuator determines⟦ the⟧  →   value of the business.⏎⏎E⟪arnings⟫-based  (0.78, h7)
-  instability, depression, and delusions of⟦ grand⟧  →   depression, and delusions of⟪ grand⟫eur  (0.92, h7)

#### L9 kv3 c53 (head h7) — work 0.015, rate 0.876 | cos(k, init)=0.76, cos(q, init)=0.77, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`:  chemical ·  grain ·  bacteria ·  chemicals ·  Polymer ·  proteins ·  enzymes ·  grains  *(init:  grains · mino ·  molecules ·  molecule · olecules)*
- `key S_z`:  Grain · abol · bestos ·  grain · lastic · asin · 636 · Tensor  *(init: olecules ·  grains ·  Grain ·  TableColumn ·  grain)*
- `key R`: /link · unan ·  core · core · /basic ·  sistem ·  cores · .fft  *(init: Their · oup · /link · liqu · owell)*
- `key R_z`: /link · .fft ·  sistem ·  core ·  fundament ·  cores ·  Plaint · /basic  *(init:  Spreadsheet · (element ·  leurs ·  grains · 'value)*
- `query S`:  heavily ·  expensive ·  chemicals ·  painfully ·  cleanly ·  primarily ·  guts ·  basically  *(init:  chemical ·  chemicals ·  Ancient ·  enzymes ·  enzyme)*
- `query S_z`: (Block · miner ·  Mush · Digest · dns ·  chemicals ·  intest ·  glut  *(init:  chemical ·  chemicals ·  enzyme ·  enzymes · ogene)*
- `query R`:  underlying ·  chemistry · phy ·  biochemical ·  chemical · ATOM ·  chemicals ·  compos  *(init:  chemical ·  chemistry ·  biochemical ·  specialised ·  proteins)*
- `query R_z`:  underlying ·  biochemical ·  chemical ·  chemicals ·  chemistry ·  minerals · ATOM · phy  *(init:  chemical ·  biochemical ·  chemistry ·  minerals ·  proteins)*

**Top keys:**

-  a great cocktail. The main protein (ovalbum⟪in⟫), in
-  brain works by sending neuro-chemical signals across ax⟪onal⟫-dend
-  of genomic similarity than is reliably provided by single-⟪enzyme⟫ PFGE
-  (2022). An amphipathic hel⟪ix⟫ in B
-  anti-viral drugs⏎Platelets deficient in MA⟪O⟫ (mono
- . Earlier, in September, attackers exploited a security⟪ flaw⟫ in Facebook
- A wood is not actually wood - inside the bir⟪ch⟫ veneer
-  Store to thrive due to the abundant supply of cheap⟪ timber⟫ paired with

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎Platelets deficient in MAO (⟦mono⟧  →  ⏎Platelets deficient in MA⟪O⟫ (  (0.45, h7)
- bumin), in eggs, is a⟦ tightly⟧  →  ), in eggs, is a⟪ tightly⟫ wound  (0.31, h6)
-  of FSH (Follicle⟦-st⟧  →   FSH (Follic⟪le⟫-st  (0.24, h7)
-  homes (in the USA at least)⟦ are⟧  →  'd be wiring my house for⟪ DC⟫.  (0.67, h7)
- 2022). An amphipathic⟦ hel⟧  →  ). An amphipathic⟪ hel⟫ix  (0.44, h6)
-  methods (such as PFGE with additional⟦ restriction⟧  →  such as PFGE with additional⟪ restriction⟫ enzymes  (0.66, h7)

### L9 kv4

#### L9 kv4 c116 (head h8) — work 0.041, rate 0.878 | cos(k, init)=0.33, cos(q, init)=0.44, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  })),\n · ]))) · )))\r\n · "))))\n · "}),\n · ")))\n · ')))\n · ))]\n  *(init:  reflection ·  characteristics ·  reflective ·  extremely ·  Charlotte)*
- `key S_z`: """,\n · })", ·  })),\n ·                                                                                             · ")), · "}),\n · /")\n · __',  *(init:  ................................ ·  […] ·                                                                  · .assertThat ·  Charlotte)*
- `key R`: oph · oso · orne · \xa0 · \xa0\xa0 ·  just · onym ·  when  *(init: oyer · ateurs · _mon · ninger · qué)*
- `key R_z`: oph · oso ·  Bones ·  Abe · orne ·  when ·  just ·  Bone  *(init: oyer · ]> ·  Cedar · ]% · _mon)*
- `query S`:  largely ·  abound ·  vastly ·  sheer ·  solely ·  arguably ·  intensely ·  burgeoning  *(init:  vastly ·  radically ·  abound ·  clums ·  overwhelmingly)*
- `query S_z`:  liberties ·  fundament ·  tapered ·  sheer ·  oneself ·  palate ·  payable ·  inhabited  *(init:  grac ·  juxtap ·  horr ·  egreg ·  intertw)*
- `query R`: , ·  either ·  at ·  both · \n ·  on ·  that ·  overseas  *(init: .\n\n · . · .\n ·  . ·  vi)*
- `query R_z`: , ·  either ·  at ·  both · \n ·  around ·  on ·  that  *(init: .\n\n · . · .\n ·  vi ·  .)*

**Top keys:**

-  using Youtube as their primary platform. More information about⟪ the⟫ company can
-  to a villain. She creates the central conflict in⟪ the⟫ film when
-  synch is complete, create a new account for⟪ the⟫ target server
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
- -breaches and hacking concern persisted across all industries,⟪ the⟫ overall trend
-  spot a LinkedIn spammer is seeing people who advertise⟪ the⟫ number of
-  port 3389 although you can change this.⏎⏎⟪The⟫ other option

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  hell, or wet and cool fungi growing⟦ inter⟧  →  ⟪Cele⟫brate  (0.88, h8)
- ocrity and you have a poor man⟦'s⟧  →  ⟪Arm⟫chair  (0.71, h8)
-  Injury Lawyers⏎⏎Car accidents are a leading⟦ cause⟧  →  ⟪Brain⟫ Injury  (0.79, h8)
-  that IS tied to the series and is⟦ about⟧  →  ⟪K⟫ur  (0.64, h8)
- ctions. Disco lights flashed. Everyone per⟦ked⟧  →  ⟪Sunday⟫,  (0.74, h8)
-  the US has reorganised its military⟦ infrastructure⟧  →  ⟪Col⟫omb  (0.66, h8)

#### L9 kv4 c62 (head h9) — work 0.038, rate 0.840 | cos(k, init)=0.17, cos(q, init)=0.51, cos(k, q)=+0.00

**Lens reads (trained; init in parentheses):**

- `key S`:  murky ·  Fetish ·  Busty ·  jihadist ·  crimson ·  jihadists ·  Mormons ·  Nordic  *(init: UNC · ...\n\n\n\n\n\n · Ek · ophil · ='+)*
- `key S_z`:  Suffolk ·  Cumberland ·  Deutsche · _processors ·  Morr ·  Clemson ·  Rosenstein ·  Rencontres  *(init:  HS ·  epub · ophil · EIF · Dropdown)*
- `key R`: /T ·  and ·  or · /L · -like · -specific · ized · /t  *(init: plain · agnet · OC · Assembler · Cover)*
- `key R_z`: /T · /t ·  and · /pr · -specific · -like · /L · ized  *(init: .Element · agnet · plain · Cover · Assembler)*
- `query S`:  freaking ·  pending ·  nearing ·  questionable ·  mainstream ·  famed · (the ·  Mostly  *(init:  dangerous ·  protecting ·  powerful ·  freaking ·  protection)*
- `query S_z`:  for ·  of · ating ·  about · ated ·  pending ·  from · _through  *(init: .profile ·  protecting ·  caching ·  hedge ·  Between)*
- `query R`: idata ·  yours ·  fiber ·  your ·  gover · lies ·  ours ·  something  *(init: artin ·  core · Init · uil · …))*
- `query R_z`: lies ·  arisen ·  grass · idata ·  Hart ·  discrete ·  fiber ·  strokeWidth  *(init: Init ·  Revel · .SC ·  core · artin)*

**Top keys:**

- ⏎Site Menu ▼⏎⏎Crimes Against Tour⟪ists⟫⏎⏎Guide
-  a breach involving stolen personal and financial data with British⟪ Airways⟫ (BA
-  suicide by some grotesque means (true to his⟪ Jain⟫ philosophy of
-  ¦ Salivary Gland⏎Salivary⟪ Stones⟫⏎⏎Sal
-  in animal models involving bbrokers primates and⟪ rabbits⟫ have suggested
-  on your internet browser to use the DI calculator.⏎⏎⟪kJ⟫ per day
-  transits point to sadness? Look for a prolonged⟪ Saturn⟫ transit.
- Wheat-gluten sensitivity⏎Histapenia –⟪ copper⟫ excess⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , hence the similar title.smoke⏎⏎⟦Pred⟧  →  Pred⟪ator⟫ of  (0.84, h9)
- 've reposted it below.⏎⏎  •⟦ So⟧  →  S⟪oya⟫ Iso  (0.58, h9)
- (s) (2022). The Nuclear⟦ P⟧  →  rl1 is required for nuclear⟪ pore⟫ complex  (0.85, h9)
-  discourage you!⏎⏎So You Think You Want⟦ A⟧  →   definitely do think solar energy and⟪ tiny⟫ houses  (0.27, h9)
-  what I know. Everyone is living together⟦ at⟧  →   like one big, ongoing Out⟪lander⟫ movie  (0.56, h9)
-  at the center of the flowers to identify⟦ l⟧  →   Difference Between Orchids & L⟪ilies⟫⏎⏎  (0.86, h9)

#### L9 kv4 c58 (head h8) — work 0.032, rate 0.885 | cos(k, init)=0.33, cos(q, init)=0.58, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`:  })),\n · )))), · ]))) · ']], · ))? · }))\n · ))), · ))),\n  *(init: ,F · ,D · aban · "], · ],\n)*
- `key S_z`:  })),\n · ']], · ())), · )))), · "]), · }], · ))), · )'),  *(init: oly · olls ·  (), · ,D · ,)*
- `key R`: oret ·  likewise · /or · \xa0\xa0 · \xa0\n · \xa0\xa0\xa0 ·  same · ayne  *(init: sis · ikal ·  May · ctor · ums)*
- `key R_z`:  although ·  perhaps · oret ·  likewise · ritz ·  while ·  By ·  money  *(init: sis · istical · Collect ·  May · (sig)*
- `query S`:  perv · odoxy ·  vastly ·  whim ·  omnip ·  Soph ·  (?) ·  Clar  *(init:  exacerbated ·  vastly ·  perv ·  grotes ·  radically)*
- `query S_z`: >{{ · Clar ·  lasc ·  ¡ · ─ · Asc · ">{{ ·  Cic  *(init:  intertw ·  immac ·  perv ·  bureaucr · _rgba)*
- `query R`:  Prop ·  • ·  ¦ ·  kap ·  · · Prop · REN ·  augment  *(init:  and ·  [ ·  research · , ·  nap)*
- `query R_z`:  Prop ·  ¦ ·  • · Prop ·  · · ktor · Projected ·  Contract  *(init:  and ·  nap ·  [ · , ·  point)*

**Top keys:**

-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  grow from fleshy bulbs comprised of overlapping scales⟪,⟫ and some
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are
- -breaches and hacking concern persisted across all industries,⟪ the⟫ overall trend
-  to ensure an increase in value or economic efficiency for⟪ the⟫ company.
-  I did more and more research to figure out how⟪ the⟫ different pieces

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- atte Kurenai January 19⟦,⟧  →  ⟪K⟫ur  (0.81, h8)
- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.95, h9)
-  Action, activity and the chance to play⟦⏎⏎⟧  →  ⟪Say⟫ it  (0.84, h8)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.93, h8)
-  (SBWIRE) -- 12⟦/⟧  →  ⟪Crow⟫dfunding  (0.82, h9)
- 0⏎up to 92%⏎Minimum⟦ deposit⟧  →  ⟪Gain⟫ up  (0.73, h8)

#### L9 kv4 c63 (head h8) — work 0.016, rate 0.862 | cos(k, init)=0.38, cos(q, init)=0.34, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  })),\n · ]))) · "}),\n · ")))\n · "))))\n · )))\r\n · ')))\n · ]])\n\n  *(init:  Yet · Yet ·  albeit · yet ·  yet)*
- `key S_z`: .BACK ·                                                                                             · .parametrize · .Modified · _Destroy · .setCellValue · _literals · """,\n  *(init:  aber · yet · _but · Yet · but)*
- `key R`: oph · onym ·  har ·  just ·  Bones · (ab ·  occasionally · ries  *(init: chers ·  hers · oth ·  Tough · looking)*
- `key R_z`: oph ·  har ·  Bones · (ab ·  Zi · onym ·  Monkey ·  bach  *(init: looking · oth · chers ·  Tough · ogh)*
- `query S`:  🙂 · 】, · ?] · …. ·  :) · 》 · ….. · ?)  *(init:  culprit ·  disadvantaged ·  innocence ·  criticised ·  vulnerable)*
- `query S_z`: 】, ·  🙂 · .] · ] · ")] · ?] · ？ · `]  *(init: unprocessable ·  disadvantaged ·  culprit · characters ·  veterin)*
- `query R`:  furthermore ·  fortunately ·  moreover ·  although ·  meanwhile ·  also ·  unfortunately ·  additionally  *(init:  then ·  therefore ·  furthermore ·  meanwhile ·  likewise)*
- `query R_z`:  although ·  furthermore ·  unfortunately ·  fortunately ·  preferably ·  moreover ·  alternatively ·  additionally  *(init:  therefore ·  then ·  furthermore ·  likewise ·  Furthermore)*

**Top keys:**

-  using Youtube as their primary platform. More information about⟪ the⟫ company can
-  synch is complete, create a new account for⟪ the⟫ target server
-  transaction. Each method may yield a different value;⟪ the⟫ highest of
-  to a villain. She creates the central conflict in⟪ the⟫ film when
- -breaches and hacking concern persisted across all industries,⟪ the⟫ overall trend
-  right fielders in the game. Moving forward,⟪ the⟫ Dodgers are
-  spot a LinkedIn spammer is seeing people who advertise⟪ the⟫ number of
-  Moon and Venus transits does not necessarily assure you⟪ the⟫ correct prediction

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  clueless that the guy is into her⟦.⟧  →  , book nerd character haha.⟪ The⟫ female  (0.22, h8)
-  a migraine attack feel sick or vomit⟦.⟧  →   constant rather than throbbing.⟪ Also⟫,  (0.43, h8)
-  made instant soup mix from time to time⟦,⟧  →   own most of the time,⟪ because⟫ they  (0.12, h8)
-  a learned woman like her understood Gandhi such⟦.⏎⟧  →  ⟪Thursday⟫,  (0.08, h8)
-  be that person they look up to".⟦ ⟧  →   own. ⏎⏎Recently,⟪ Trev⟫oy  (0.18, h8)
-  I can’t help but enjoy it nonetheless⟦.⟧  →  ovy and synthy. ⟪ I⟫ kind  (0.20, h8)

### L9 kv5

#### L9 kv5 c106 (head h10) — work 0.031, rate 0.932 | cos(k, init)=0.47, cos(q, init)=0.21, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · The ·  The ·  THE · …the · >The · -The · THE  *(init:  understandably ·  officially ·  vastly ·  largely ·  mostly)*
- `key S_z`:  THE · -The · :The · \tthe · The ·  The · _the · /the  *(init:  externally ·  personn ·  almost ·  amongst ·  toujours)*
- `key R`: oretical ·  following · ses ·  slightest ·  aforementioned · oret ·  midst · CLA  *(init: inte · uve · inic · soles · Contents)*
- `key R_z`: =len ·  midst ·  skeptic · oretical · CLA · \tcnt ·  aforementioned ·  delicate  *(init: inte · ortal · issenschaft · inic · -General)*
- `query S`:  understandably ·  vastly ·  wildly ·  abound ·  sheer ·  hopefully ·  heavily ·  desperately  *(init:  largely ·  greatly ·  understandably ·  heavily ·  vastly)*
- `query S_z`:  foll ·  fortn ·  Sevent ·  footh ·  rico ·  Beirut ·  Alley ·  clich  *(init:  clich ·  frivol ·  kinds ·  later ·  reperc)*
- `query R`: Pragma · CAF ·  Pr · Pr · mina · ihan · 科 ·  kap  *(init: oron · ?\n\n\n\n · YW ·  conven · awa)*
- `query R_z`: Pr · Pragma ·  Pr · prim · /w ·  pt ·  pr · appoint  *(init: oron · .Windows · YW · awa ·  conven)*

**Top keys:**

-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  are still vulnerable. There remains the difficulty in delivering⟪ the⟫ same level
-  Jain philosophy of inwardly directed violence).⏎⏎Unfortunately,⟪ the⟫ writer didn
- ” to make up for in leg height.⏎⏎In⟪ the⟫ desk and
-  legal expert, you'll hear plenty of questions about⟪ the⟫ First Amendment
-  nits to pick:⏎⏎  1. For⟪ the⟫ love of
-  I did more and more research to figure out how⟪ the⟫ different pieces

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.99, h10)
-  (SBWIRE) -- 12⟦/⟧  →  ⟪Crow⟫dfunding  (0.97, h10)
- 0⏎up to 92%⏎Minimum⟦ deposit⟧  →  ⟪Gain⟫ up  (0.98, h10)
- 23⏎  • Visitor Address⏎   ⟦ Th⟧  →  ⟪•⟫ E  (0.90, h10)
- ies!⏎⏎⏎Saturday, November 8,⟦ ⟧  →  ⟪This⟫ blog  (0.87, h10)
- LAN IP Address" –  Matt Jun⟦ ⟧  →  ⟪Take⟫ the  (0.90, h10)

#### L9 kv5 c6 (head h11) — work 0.021, rate 0.903 | cos(k, init)=0.34, cos(q, init)=0.48, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`: :The · /the · -The · …the · .The · —the · \tThe · The  *(init:  prowess ·  chubby ·  crimson ·  spectacle ·  brilliance)*
- `key S_z`: urity · pliers · :The · -The · arging · ifiers · /the · erialized  *(init: punk · setter ·  PURE ·  progressives ·  chubby)*
- `key R`:  latter ·  above · oret · ory · "— ·  aforementioned ·  entirety ·  corresponding  *(init: oux ·  familiar · vous ·  group · sem)*
- `key R_z`:  above · "— ·  latter · inction ·  smoothing ·  Both · OA ·  #@  *(init:  Trend ·  grouping ·  familiar ·  combining ·  combines)*
- `query S`:  largely ·  arguably ·  rampant ·  overwhelmingly ·  fierce ·  solely ·  blatantly ·  supposedly  *(init:  embraces ·  fabulous ·  charismatic ·  embraced ·  mainstream)*
- `query S_z`:  nike ·  cyn ·  subtotal ·  isNew ·  incur ·  veh ·  fierce ·  tavern  *(init:  amor ·  isNew ·  embraced ·  embraces ·  spirited)*
- `query R`:  off · \n ·  traffic ·  familiar ·  comple ·  targets ·  hands ·  target  *(init:  savoir · lov ·  based ·  compat ·  familiar)*
- `query R_z`:  off ·  comple ·  targets ·  traffic · \n ·  familiar ·  of ·  equivalent  *(init:  based ·  savoir · activation · lov ·  focal)*

**Top keys:**

-  and open data, which brought value and purpose to⟪ the⟫ data—
-  Gas Monkey Live and put on an outstanding performance.⟪ The⟫ same weekend
-  engine, and video SEO techniques aren't obvious to⟪ the⟫ average Joe
-  to ensure an increase in value or economic efficiency for⟪ the⟫ company.
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  be sending 200 Canadian military trainers to Ukraine.⏎⏎⟪The⟫ $2
-  around the world to estimate the mortality burdens associated with⟪ the⟫ additional heat
-  I feel it's important to take a look at⟪ the⟫ realities of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the peace, safety, and order of⟦ the⟧  →  ⟪Why⟫ “  (0.61, h10)
-  an anti-inflammatory painkiller.⏎Always read⟦ the⟧  →  ⟪This⟫   (0.47, h11)
-  definitely do think solar energy and tiny houses⟦ go⟧  →  ⟪Note⟫ from  (0.70, h11)
-  explain each disorder.)⏎⏎The term "sch⟦izophren⟧  →  ⟪Thursday⟫,  (0.85, h10)
-  Believing that a strong Israel is a⟦ sine⟧  →   that a strong Israel is a⟪ sine⟫ qua  (0.75, h11)
- ia is a benign hyperplasia of⟦ the⟧  →   a benign hyperplasia of⟪ the⟫ breasts  (0.37, h11)

#### L9 kv5 c94 (head h10) — work 0.017, rate 0.866 | cos(k, init)=0.56, cos(q, init)=0.77, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  enemies ·  mankind ·  enemy ·  humans ·  worldwide ·  Russia · Humans ·  clients  *(init: ño ·  И ·  Gol · Od · Ak)*
- `key S_z`:  enemies ·  enemy ·  Enemy ·  Russia · Enemy · ankind · Countries · Humans  *(init: uner ·  Osaka ·  Hyper · .fasta ·  Kur)*
- `key R`: ophil ·  worldwide · eter ·  invading · Kit ·  headquarters ·  Worldwide · -billion  *(init: ULE · Patterns · og · AZE · shall)*
- `key R_z`: _pred ·  Headquarters ·  {* · Kit ·  destino ·  worldwide · rv · pred  *(init:  relentlessly · Patterns · Purpose ·  meddling ·  Hub)*
- `query S`:  solely ·  blatantly ·  crippling ·  wildly ·  heavily ·  rampant ·  intensely ·  blatant  *(init:  intensely ·  crippling ·  solely ·  throne ·  thrive)*
- `query S_z`:  flee · \x80\x99 ·  hors ·  lanz ·  при ·  fins ·  crippling · chein  *(init:  throne ·  ransom ·  crippling ·  Throne ·  liver)*
- `query R`:  overseas ·  (\\ ·  abroad ·  off ·  government · CAN · итель · &eacute  *(init: CAN ·  Somebody · Favorite ·  abroad ·  disease)*
- `query R_z`:  (\\ ·  overseas · CAN ·  imper · KeyType ·  ON ·  off · &eacute  *(init: CAN · Zh · Favorite ·  abroad · Ab)*

**Top keys:**

-  church of that day was convinced that Jesus would be⟪ returning⟫ in the
-  you that he is causing you to be for someone⟪ else⟫.⏎⏎To
-  the world to be a better place. I believe⟪ God⟫ has sent
-  is in favor of having no one trained to confront⟪ crime⟫ and law
-  partner to both the U. S. and to⟪ China⟫. But
-  Black Sea to join in the NATO build-up against⟪ Russia⟫, announced
- . The female who is so clueless that the⟪ guy⟫ is into
- )⏎⏎I will find a way⏎To get to⟪ you⟫ some day

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , conceptualization about the present, and⟦ especially⟧  →   past, conceptualization about the⟪ present⟫,  (0.67, h10)
-  such an allegation.⏎His philosophy of man⟦-⟧  →   an allegation.⏎His philosophy of⟪ man⟫-  (0.71, h10)
- ) "No one can see the kingdom⟦ of⟧  →   "No one can see the⟪ kingdom⟫ of  (0.66, h11)
-  who is so clueless that the guy⟦ is⟧  →   is so clueless that the⟪ guy⟫ is  (0.45, h11)
-  forward, step by step until you get⟦ to⟧  →   a tightrope between two⟪ buildings⟫ in  (0.28, h10)
-  he knew he should have just waved and⟦ went⟧  →  . But, when he saw⟪ someone⟫ he  (0.33, h10)

#### L9 kv5 c120 (head h10) — work 0.015, rate 0.881 | cos(k, init)=0.74, cos(q, init)=0.82, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  sports ·  sport ·  Sport ·  employment ·  business ·  Sports ·  music ·  work  *(init:  entertainment ·  Transportation ·  leisure ·  healthcare ·  transportation)*
- `key S_z`:  SPORT ·  sport ·  sports ·  Sports ·  Sport ·  cricket ·  Musik · \\data  *(init:  leisure · ownt ·  entertainment ·  Rotary ·  Leisure)*
- `key R`:  sector ·  boils · /sn · bers ·  SEG ·  essentials ·  undertaken ·  nowadays  *(init: orne ·  pursuits · fol · pek ·  Inform)*
- `key R_z`:  boils ·  sector ·  undertaken ·  SEG ·  segregated · Pipe ·  enthusiasts ·  objectively  *(init:  habits · Ass ·  objectively · .SE · orne)*
- `query S`:  traditionally ·  supposedly ·  mainstream ·  notoriously ·  civilian ·  sometimes ·  basically ·  vastly  *(init:  traditionally ·  mainstream ·  traditional ·  primarily ·  overwhelmingly)*
- `query S_z`: ieval ·  Nights ·  civilian ·  Medieval · 『 ·  medieval ·  infix ·  Federal  *(init:  outgoing ·  traditionally ·  traditional ·  Companion ·  Medieval)*
- `query R`:  filmm ·  […] ·  radio · ero ·  Martial ·  music · erp ·  football  *(init: ero ·  healthcare ·  filmm ·  physical ·  music)*
- `query R_z`:  filmm ·  Martial · ero ·  radio ·  football ·  […] ·  aviation · erp  *(init: ero ·  filmm ·  healthcare ·  aviation ·  music)*

**Top keys:**

-  arrival of Christmas and never really delivering, with higher⟪ education⟫ experiencing it
- ol, probably ease the pain in more people with⟪ headaches⟫.⏎However
-  night during a feature on the Canadian under-18⟪ hockey⟫ team that
- ⏎⏎Jim Fisher (CSP Daily News / Convenience⟪ Stores⟫)⏎⏎Jim
- A body of government employees trained in methods of law⟪ enforcement⟫ and crime
-  Haag and Sons⏎⏎Making a living off of⟪ fishing⟫ seems to
- ," comprises a suite, type or style of Buddhist⟪ meditation⟫ or concentration
- Factors Contributing to Crimes Against Tourists⏎⏎⏎Tour⟪ism⟫ is an

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of not knowing your time and space in⟦ pro⟧  →   trash, rubbish, refuse and⟪ hockey⟫ ex  (0.36, h10)
-  never be finished. This is asset management⟦ for⟧  →   often overlooked. It is a⟪ data⟫ assessment  (0.28, h10)
-  It is the United States’ second largest⟦ service⟧  →   the United States’ second largest⟪ service⟫ industry  (0.48, h11)
- centre last night during a feature on the⟦ Canadian⟧  →   Duff.⏎⏎The Calgary Kingston⟪ hockey⟫ phen  (0.51, h10)
-  of government employees trained in methods of law⟦ enforcement⟧  →   employees trained in methods of law⟪ enforcement⟫ and  (0.79, h11)
- -class youth who would otherwise have no interest⟦ in⟧  →   the Saskatchewan government, the Canadian⟪ military⟫ is  (0.21, h10)

### L9 kv6

#### L9 kv6 c56 (head h12) — work 0.063, rate 0.891 | cos(k, init)=0.30, cos(q, init)=0.30, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`: ?). · !). · .). · ”. · ”; · ’. · ”). · “.  *(init: ël · lec · *l · whether · ín)*
- `key S_z`: ”; · ’. · ”. · ''. · ”， · ?). · ”? · '.  *(init: ； · ‐ · ‑ · \t        · \t )*
- `key R`:  finally ·  hence ·  fortunately ·  although ·  also · although ·  when ·  importantly  *(init: quel · #$ ·  Cod · (code · Card)*
- `key R_z`:  although · although ·  hence ·  when ·  importantly · .NORMAL · when ·  fortunately  *(init:  Cod · Card · (code ·  Gö · quel)*
- `query S`:  our ·  this ·  only ·  their ·  also ·  some ·  they ·  so  *(init:  elsewhere ·  strangely ·  understandably ·  largely ·  abound)*
- `query S_z`:  a ·  their ·  is ·  are ·  and ·  that ·  they · ”  *(init:  tomorrow ·  roommate ·  wohl ·  predecessor ·  ancora)*
- `query R`:  the ·  eventual ·  various ·  actual · ered ·  an · :< ·  something  *(init: , · \n · \n\n ·  ( ·  ([)*
- `query R_z`:  the ·  totally · ooo ·  an ·  actual ·  kind ·  technically · :<  *(init: , ·  ( · \n ·  ([ · \n\n)*

**Top keys:**

-  patients in their 40s or 50s⟪.⏎⟫Increased behavioral
-  lady’s slipper orchids, have a pouch⟪.⟫ Orchids
-  home systems that can be powered by solar or wind⟪.⟫ A one
-  meals. The size and number, as well as⟪,⟫ symptoms of
- , where the US is negotiating for a military base⟪.⟫ Meanwhile,
- SH is released at the start of the menstrual cycle⟪;⟫
-  this started and who were the possible culprits⟪.⟫ Similarly,
-  around the room flowed toward the column to be absorbed⟪.⏎⟫There was

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Action, activity and the chance to play⟦⏎⏎⟧  →  ⟪Say⟫ it  (0.99, h12)
-  of chills and non-productive cough⟦.⟧  →  ⟪This⟫   (0.96, h12)
-  from a qualified medical or health care professional⟦.⟧  →  ⟪Learn⟫ About  (0.88, h12)
-  Idol 4 is such a compelling show⟦⏎⏎⟧  →  ⟪Sunday⟫,  (0.94, h12)
- " misintepreted Scripture passages⟦⏎⏎⟧  →  ⟪Thursday⟫,  (0.87, h12)
-  relevant here.⏎⏎5 will be added to⟦ the⟧  →  ⟪Gain⟫ up  (0.90, h12)

#### L9 kv6 c14 (head h12) — work 0.061, rate 0.879 | cos(k, init)=0.25, cos(q, init)=0.27, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`: .). · ?). · !). · >). · ）。 · “. · ]). · .").  *(init:  continually ·  thankfully ·  primarily ·  hopefully ·  recently)*
- `key S_z`: .). · ?). · *. · ;. · ）。 · ."). · ’. ·  ).  *(init:  likewise ·  previously · 我们 ·  periodically ·  continually)*
- `key R`:  also ·  finally · iamo ·  fortunately ·  aside ·  furthermore ·  therefore ·  notwithstanding  *(init: %.\n\n · ".\n\n · ().\n · "." · mour)*
- `key R_z`:  also ·  aside ·  though ·  although ·  however · iamo ·  furthermore ·  importantly  *(init: ".\n\n · %.\n\n · ").\n\n · .\n\n ·  García)*
- `query S`:  mundane ·  nostalgia ·  glamorous ·  murky ·  ubiquitous ·  sparkle ·  innovate ·  shimmer  *(init:  sophistication ·  onslaught ·  freshness ·  craftsmanship ·  sustainability)*
- `query S_z`:  Scandinavian ·  Nordic ·  Newport ·  Municip ·  nostalgia ·  Colony ·  extradition ·  deceptive  *(init:  réponse ·  freshness ·  supremacy ·  erotica ·  candidacy)*
- `query R`: , · : · [ · \n\n ·  and · / · -specific · (  *(init: .\n\n · . · .\n · ).\n\n · .\n\n\n\n)*
- `query R_z`: , · / · [ · /d · /f · ( · : · -specific  *(init: .\n\n · . · .\n · 。\n\n · .\n\n\n\n)*

**Top keys:**

-  patients in their 40s or 50s⟪.⏎⟫Increased behavioral
-  of rational discourse is exploited in modern dictatorships:⏎⏎⏎⟪And⟫ from here
-  also barbarically misogynistic by present day standards.⟪ And⟫ past is
-  league will transform them into quasi-governmental agencies.⏎⏎⟪And⟫ if they
-  as well as desserts," Tristano says.⟪ "⟫Overall,
-  normal activities if you have a tension-type headache.⟪ But⟫ note:
-  This is why we do what we do! Then⟪,⟫ the realization
- . The videos can be too hard to find.⟪ But⟫ with Mart

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ?⏎⏎⏎Angel Abcede, Senior Editor/T⟦ob⟧  →  ⟪What⟫ Are  (0.99, h12)
-  more abstract vector spaces we need to generalize⟦ the⟧  →  ⟪Gain⟫ up  (0.90, h13)
-  sine qua non for attaining peace in⟦ the⟧  →  ⟪Ele⟫ven  (0.89, h13)
-  containing a black hole was found by Karl⟦ Schwar⟧  →  ⟪Saturday⟫,  (0.86, h12)
-  OR⏎⏎Center for Problem-Oriented⟦ Pol⟧  →  ⟪201⟫5  (0.93, h12)
-  adapt, said Ana Vicedo-C⟦abr⟧  →  ⟪New⟫ Research  (0.90, h12)

#### L9 kv6 c5 (head h13) — work 0.044, rate 0.850 | cos(k, init)=0.23, cos(q, init)=0.38, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`: .). · .).\n\n · .;\n · !). · }.\n ·  ).\n · ?). · .)\n  *(init:  Andr ·  Arn · —or · .Av ·  Rpc)*
- `key S_z`: ).[ · .). · .;\n · .[ ·  );\n · ).\\ ·  ); · }.\n  *(init:  Andr ·  Rpc · Rgb · "On · .res)*
- `key R`: endo · rei · ’s · uto · amel · iamo ·  Student ·  though  *(init: also ·  also · ctype · elib · they)*
- `key R_z`: endo · rei · uto ·  though ·  Student · cé ·  Wy · Pragma  *(init: also ·  also · [" · ctype · \tdist)*
- `query S`:  hypocrisy ·  arrogance ·  tubing ·  garment ·  expedition ·  workshop ·  respondents ·  cowboy  *(init: RV · _renderer · .Ar · .AR · ERC)*
- `query S_z`:  Crate ·  garment · GRP · _desc ·  republic · _doc · _DOC ·  expedition  *(init: RV · (uri ·  Rubin ·  RBI · ERC)*
- `query R`:  and ·  when ·  if ·  based ·  unless ·  with ·  although ·  except  *(init:  furthermore ·  also ·  additionally ·  ALSO · also)*
- `query R_z`:  and ·  if ·  unless ·  when ·  based ·  although ·  except ·  with  *(init:  also ·  furthermore ·  ALSO ·  additionally ·  despite)*

**Top keys:**

-  epitimy of HELL!!!!! ⏎      And⟪ so⟫ it is
-  call the action/activity conundrum.⏎⏎⏎1.⟪ The⟫ fact or
- UUUUU HE ROCKS DA SOCKS!!!⏎⏎⟪But⟫ i watched
-  even if I headbutt her on the forehead.⏎⟪Besides⟫, I
-  easily develop 30 stores somewhere else.⏎⏎Q:⟪ So⟫ it's
- HL for the next two seasons.⏎⏎(Now,⟪ to⟫ totally torture
-  list of possible side-effects and cautions. For⟪ example⟫, if
- . The videos can be too hard to find.⟪ But⟫ with Mart

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  pages.⏎Academic literature review⏎ ⟦ •⟧  →  Academic article⏎  •⟪ Show⟫ author  (0.86, h12)
-  for all those 1860 seconds.⏎⏎⟦     ⟧  →   block for a file.⏎⏎     ⟪ I⟫ am  (0.29, h12)
-  common values, deep friendship and mutual respect⟦.⏎⏎⏎⟧  →  Ele⟪ven⟫ minutes  (0.87, h13)
-  retail, travel, and CPG industries⟦.⏎⏎⟧  →  ⟪Not⟫ So  (0.93, h12)
- , and exercise may help to prevent headaches⟦.⏎⟧  →  ⟪This⟫   (0.95, h12)
-  her son and the young woman from developing⟦.⏎⏎⏎⟧  →   easy enough to live with.⏎⏎⏎⟪Much⟫ of  (0.36, h12)

#### L9 kv6 c103 (head h12) — work 0.040, rate 0.844 | cos(k, init)=0.40, cos(q, init)=0.53, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  everybody ·  elsewhere ·  stuff ·  yeah ·  somebody ·  anymore ·  lately ·  anew  *(init: .': · +": ·  hab · ('/: ·  Heidi)*
- `key S_z`: likelihood · fileName ·  lambda · _likelihood · dbName · .buttons · (bounds ·  dbName  *(init:  eius ·  meas · idl ·  hab ·  scrut)*
- `key R`:  etc · /from ·  Kensington ·  ($( · zet ·  even ·  ups ·  drops  *(init: eros ·  – · erot · geries ·  --\n)*
- `key R_z`:  (). · Zend ·  Kensington ·  etc · zet · /from · .YEAR ·  rails  *(init: /cli · geries ·  – · eros · BERS)*
- `query S`:  vines ·  hype ·  thrive ·  striving ·  fundament ·  vitality ·  sparkle ·  fierce  *(init:  GPUs ·  hobbies ·  booze ·  studs ·  chunks)*
- `query S_z`:  vines ·  treasury ·  waypoints ·  gunfire ·  melodies ·  treaty ·  spies ·  vale  *(init:  dataSize ·  heaters ·  hobbies ·  elems ·  shards)*
- `query R`:  and · , ·  or ·  & · / · : ·  versus ·  vs  *(init:  and ·  or ·  & ·  AND · 和)*
- `query R_z`:  and · , ·  or · / ·  & · : · /c ·  AND  *(init:  and ·  or ·  AND · 和 ·  和)*

**Top keys:**

-  a lack of oxygen to the brain usually through bleeding⟪ and⟫ swelling of
-  to increase spend for those kids by making lemonade⟪ and⟫ specialty drinks
-  suspicious character walking across private property, looking in windows⟪ and⟫ checking doors
-  and villages that do not have running water, power⟪ or⟫ sanitation.
-  agree more, and rest assured, as your friends⟪'/⟫family's
-  either horizontally, swelling into false bulbs that grow leaves⟪,⟫ or from
- , of quaint island towns disconnected from the bustle⟪ and⟫ fast-paced
- , and many people with a migraine attack feel sick⟪ or⟫ vomit

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the beginning of a relationship based on common⟦ values⟧  →   a relationship based on common values⟪,⟫ deep  (0.86, h12)
- le-stimulating hormone) followed by⟦ LH⟧  →   kick starts production of FSH⟪ (⟫F  (0.97, h12)
- . 3. Employs hormones,⟦ antibiotics⟧  →   3. Employs hormones⟪,⟫ antibiotics  (0.54, h12)
- , or from slender roots that sprout⟦ leaves⟧  →   into false bulbs that grow leaves⟪,⟫ or  (0.26, h12)
- logical indicators from the transits point to⟦ sadness⟧  →   forecast? Can it look happy⟪?⟫ Choose  (0.55, h12)
-  having no trained professionals to “maintain⟦ peace⟧  →   and authorized to maintain the peace⟪,⟫ safety  (0.26, h12)

### L9 kv7

#### L9 kv7 c99 (head h14) — work 0.036, rate 0.843 | cos(k, init)=0.38, cos(q, init)=0.73, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  imprison ·  terrifying ·  starvation ·  imprisoned ·  overthrow ·  crippling ·  murderous ·  murdering  *(init: GridLayout · iendo · editable · dfunding · invoices)*
- `key S_z`:  overthrow ·  imprisoned ·  deportation ·  starvation ·  bombing ·  raping ·  imprison ·  incarcer  *(init: Injector · _bid ·  webView · editable · invoices)*
- `key R`: /St · /X · achten · —a ·  (“ ·  versus · —an · ”—  *(init: ogl · Official · ICY · ential ·  diagrams)*
- `key R_z`: /St · achten · /X · SPA · —a ·  En · /sp · —an  *(init:  diagrams · Official · [ii · _xx · ogl)*
- `query S`:  intensely ·  startling ·  supposedly ·  enormous ·  terrifying ·  enormously ·  extraordinarily ·  vastly  *(init:  worldwide ·  terrifying ·  startling ·  jungle ·  intensely)*
- `query S_z`:  prized ·  peasant ·  jungle ·  intensely ·  terrified ·  heroin · mploy ·  piercing  *(init:  explosives ·  Jungle ·  spaceship ·  jungle ·  exploding)*
- `query R`: score · accounts ·  Everywhere · ">% · .New ·  whatever · ersistent · _factor  *(init: .New ·  Ches ·  famously · isky ·  Brock)*
- `query R_z`: score · Pas · ">% · _factor · accounts · _completion · .New ·  Everywhere  *(init: .New ·  Ches · avage · Over · Fantastic)*

**Top keys:**

-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  patient gradually progresses toward dementia and paralysis.⏎⏎Pell⟪agra⟫: A
-  popular (and insightful) work, A Brave New⟪ World⟫, titled
-  of different activities like translation of new proteins, ch⟪aper⟫one-mediated
-  similarity may be compatible with point-source spread when genetic⟪ drift⟫ exists within
-  and loss of trust of its data. Cryptocurrency⟪ mining⟫ malware was
-  containing a black hole was found by Karl Schwarzs⟪child⟫ in 
-  August 18, 2013, with Disney⟪ Infinity⟫ and the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  shouldn't take you long: Skylanders⟦:⟧  →  't take you long: Sky⟪landers⟫:  (0.96, h14)
- agra: A disease caused by a lack⟦ of⟧  →   dementia and paralysis.⏎⏎Pell⟪agra⟫:  (0.80, h14)
-  body then kick starts production of FSH⟦ (⟧  →   then kick starts production of F⟪SH⟫ (  (0.96, h14)
-  lilies is their labellum,⟦ or⟧  →   from lilies is their lab⟪ell⟫um  (0.59, h14)
-  and personality traits.⏎⏎The cerebellum⟦ controls⟧  →   and personality traits.⏎⏎The cere⟪bell⟫um  (0.63, h14)
-  going to mourn Donald Sterling's departure from⟦ the⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.71, h14)

#### L9 kv7 c51 (head h14) — work 0.021, rate 0.878 | cos(k, init)=0.67, cos(q, init)=0.84, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  garment ·  employment ·  textile ·  Employment ·  carbohydrate ·  gambling ·  migrant ·  grocery  *(init: rotation ·  cycling ·  fought · signal ·  fundamental)*
- `key S_z`:  garment ·  Massage · Keyboard ·  Employment ·  textile ·  Muscle ·  insect ·  Infant  *(init: rotation · signal · sing ·  forks ·  Organ)*
- `key R`: atri ·  sans · agra ·  hobby · zell · ohn · olson · ?\n\n\n\n  *(init: urface · mers ·  feud · ograms · aine)*
- `key R_z`:  hobby ·  sans ·  enthusiast · atri ·  enthusiasts · gL · ohn · agra  *(init: urface ·  hobby ·  enthusiasts ·  feud ·  ener)*
- `query S`:  newly ·  desperately ·  Downtown ·  sadly ·  merely ·  Mostly ·  mainly ·  hopefully  *(init:  rampant ·  intensely ·  desperately ·  cleanly ·  supposedly)*
- `query S_z`: forth · GY ·  hect · _SM ·  extern ·                  \n · hy · Themes  *(init:  hect · \x92 · \\Field ·  hous ·  midfield)*
- `query R`:  fr · phys · adata ·  Fr ·  stride · ABB · aux ·  Date  *(init:  fr · phys · ETO · BA · AX)*
- `query R_z`:  Fr ·  fr · 6 ·  fd ·  xx · 58 ·  menor · 578  *(init:  fd ·  fr · AF · avage · BA)*

**Top keys:**

- ostasis⏎⏎Each cell must keep millions of⟪ protein⟫ molecules properly
- tails⏎⏎Information on the use of egg whites in⟪ cocktail⟫ recipes⏎⏎
-  to build a team that is meant for vintage-era⟪ hockey⟫. What
-  for 3 timeframes to roughly gauge bias of⟪ market⟫ now.
- ⏎⏎Jim Fisher (CSP Daily News / Convenience⟪ Stores⟫)⏎⏎Jim
-  each section of the article. I definitely do think⟪ solar⟫ energy and
- , 2020,⏎⏎Next Article: Ethics in⟪ Communication⟫⏎⏎Back
-  Guillermo has been producing high quality products, mainly⟪ chairs⟫ and tables

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- unts each man that laces up those⟦ sk⟧  →   turns into a real ugly-looking⟪ hockey⟫ player  (0.47, h14)
- : Insecta⏎Order: L⟦ep⟧  →  secta⏎Order: L⟪ep⟫id  (0.47, h14)
-  your body into thinking its low on o⟦est⟧  →   into thinking its low on o⟪est⟫rogen  (0.90, h14)
- ulsa, Okla.-based]⟦ Qu⟧  →  . For the vast majority of⟪ chains⟫ that  (0.15, h14)
- hism by Region⏎⏎Schools of⟦ Buddhism⟧  →   by Region⏎⏎Schools of⟪ Buddhism⟫⏎  (0.50, h14)
-  Intake Calculators.⏎⏎The Australian Food⟦ and⟧  →  ake Calculators.⏎⏎The Australian⟪ Food⟫ and  (0.59, h15)

#### L9 kv7 c83 (head h14) — work 0.020, rate 0.859 | cos(k, init)=0.48, cos(q, init)=0.70, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  thankfully ·  lately ·  yesterday ·  Recently ·  understandably ·  today ·  sadly  *(init: """\r\n\r\n · )]\n\n · ')\r\n\r\n · ...\n\n\n\n\n\n · -----------\n\n)*
- `key S_z`:  Subscribe ·  Listen ·  Submit ·  submit ·  donation · WARNING · ="../../ · indent  *(init:  »\n\n ·  🙂\n\n · .....\n\n ·  []\n\n · »\n\n)*
- `key R`: IMIT · imit ·  Review · ** ·  ** · WP ·  <$ ·  Date  *(init:  \xa0 · \xa0\xa0 · \xa0\xa0\xa0 · waves · imit)*
- `key R_z`: IMIT · imit · (Settings · Western · WP · Editors ·  Edited ·  Guest  *(init: waves ·  Guest ·  \xa0 · imit · _EDGE)*
- `query S`:  understandably ·  whim ·  hopefully ·  thrive ·  arguably ·  abound ·  yeah ·  lately  *(init:  comment ·  btw ·  commented ·  blog ·  THIS)*
- `query S_z`:  Shack · rib · บ ·  Bair ·  shm ·  NEWS ·  conduc ·  Shib  *(init:  comment ·  btw ·  commented ·  here ·  Blog)*
- `query R`:  Net ·  Features ·  featured ·  că · Net ·  gallery ·  gün ·  blog  *(init:  blog ·  coment ·  article ·  Blog · -blog)*
- `query R_z`:  că ·  gün ·  Net ·  deltas · Net ·  blog ·  NET · NET  *(init:  blog ·  article ·  coment ·  Blog ·  ARTICLE)*

**Top keys:**

- !⏎⏎⏎Saturday, November 8, 2014⟪⏎⏎⟫Sister
- 3, 2013) - News -⏎Switch⟪ Lights⟫⏎⏎The
-  at Albany, SUNY⏎Site Menu ▼⟪⏎⏎⟫Crimes
-  29, 2014 4:32⟪ PM⟫⏎⏎Kick
- cherichia coli Cluster Evaluation⏎⏎Cite This⟪ Article⟫⏎⏎⏎Highlight
-  pleased to announce the launch of their Indieg⟪ogo⟫ project for
- ugaku — solarblade @ 6:12⟪ am⟫⏎⏎⏎Track
- 211 Oct / Nov 2009⏎⏎Pin It⟪⏎⏎⟫FRFI

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- -forecasting/⏎⏎Other suggestions?⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.82, h14)
-  took clomid :) good luck x⏎⏎⟦ ⟧  →   soy balance me out?⏎no⟪ reactions⟫⏎⏎  (0.28, h14)
-  thank you, Indian Idol!⏎⏎⏎megan⟦ said⟧  →   November 02, 200⟪8⟫⏎⏎  (0.27, h14)
-  it from an "LAN IP Address"⟦ –⟧  →   in advanced!!⏎⏎share¦im⟪prove⟫ this  (0.16, h14)
-  needed to maintain consistency across different data structures⟦.⏎⏎⟧  →  Uploaded⟪ image⟫ for  (0.52, h14)
-  another , without any data loss.⏎⏎share⟦¦⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.77, h14)

#### L9 kv7 c44 (head h15) — work 0.015, rate 0.850 | cos(k, init)=0.51, cos(q, init)=0.54, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  the ·  The · The · ]'\n · \tThe ·  THE · ]\r\n · the  *(init: The · )]\n\n ·  the · '))\n\n · .”\n\n\n\n)*
- `key S_z`: tbody · _'+ · ']* · }}" ·  ##### · licant · _"+ · #####  *(init:  the · the · The ·  The · \tThe)*
- `key R`: od ·  supposed ·  recently · agi ·  famously · aky ·  once · OD  *(init: oret ·  following · assy · cept · oretical)*
- `key R_z`: od ·  Angel ·  supposed · aky · agi ·  kart ·  dok · FG  *(init: oret ·  perfectly · assy ·  following · ARK)*
- `query S`:  rampant ·  blatantly ·  flurry ·  cleanly ·  arguably ·  glamorous ·  vibrant ·  blatant  *(init:  cleanly ·  blatantly ·  shimmer ·  swirling ·  squarely)*
- `query S_z`:  Citadel ·  virt ·  Stard ·  foll ·  Vanguard · snap ·  Vict ·  gratuit  *(init:  intertw ·  Velvet ·  blanc ·  bgcolor ·  candid)*
- `query R`: , · \n ·  sh ·  ' ·  por ·  traffic ·  overseas ·  at  *(init:  its ·  homes ·  N ·  § ·  `)*
- `query R_z`: , ·  por · /ex · \n ·  sh ·  (% ·  ' ·  custody  *(init:  N ·  ` ·  § ·  almost ·  its)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  aren't obvious to the average Joe uploading videos to⟪ the⟫ site.
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  decided to shut down Google+ entirely.⏎⏎Overall,⟪ the⟫ breaches of
- , A COMMAND! An evil ⏎      command from⟪ the⟫ epitim
- ) lawsuit against the Seattle Seahawks.⏎⏎We said that⟪ the⟫ argument was
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- SH (Follicle-stim⟦ulating⟧  →   starts production of FSH (⟪F⟫ol  (0.52, h15)
-  millions of microscopic fibers suspended in cerebro⟦sp⟧  →  ⟪Brain⟫ Injury  (0.35, h15)
-  with bumping the share value.⏎⏎V⟦iv⟧  →  ⟪The⟫ Biggest  (0.42, h15)
-  cerevisiae. eLIFE.⟦ ⟧  →  ⟪•⟫ E  (0.82, h14)
-  common manifestations of ดูดว⟦ง⟧  →  ⟪Have⟫ you  (0.81, h15)
-  (2004)⏎⏎by Ronald W.⟦ Gl⟧  →  ⟪201⟫5  (0.60, h15)

### L14 kv0

#### L14 kv0 c15 (head h0) — work 0.045, rate 0.832 | cos(k, init)=0.20, cos(q, init)=0.54, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  utilizes ·  illustrating ·  unnecessarily ·  portraying ·  showcases ·  invariably ·  eliminates ·  pioneering  *(init:  Determine ·  determine · etermine ·  initialize ·  determines)*
- `key S_z`:  incorporates ·  validates ·  uncertainties ·  initializes · overrides ·  invalidated ·  eliminates ·  eliminating  *(init:  recognize · istinguish ·  Determine ·  initialize · tell)*
- `key R`: heets ·  either · izing · hift ·  some · け ·  &# · /rest  *(init: able ·  them · /dis · them · ability)*
- `key R_z`: heets · け · izing · ROKE ·  either · heet · hift · chaft  *(init: -in · /dis · /show · /watch · (ed)*
- `query S`:  somehow ·  purposely ·  blatantly ·  abound ·  blindly ·  supposedly ·  ppl ·  basically  *(init:  YOU ·  therefore ·  Also ·  PLEASE ·  🙂)*
- `query S_z`:  Meyer ·  rien · .video ·  poder ·  trabalho ·  fileId ·  Officers ·  werd  *(init:  vous ·  TestUtils · .bean ·  saya · Vous)*
- `query R`:  located ·  also ·  not ·  actually ·  impart ·  surrounded ·  obey ·  at  *(init:  summar ·  togg ·  dred ·  homeschool ·  bef)*
- `query R_z`:  located ·  also ·  actually ·  not ·  surrounded ·  impart ·  obey ·  at  *(init:  summar ·  preview ·  bef ·  togg ·  dred)*

**Top keys:**

- , and I head towards Fureai Park.⏎⏎⟪Confirm⟫ing that
-  should never start out asking how much data you should⟪ incorporate⟫ in your
-  of ⏎      time. The mentioning of the command⟪ sends⟫ shivers
-  grandfather’s only child’s sons is related to me⟪?⏎⏎⏎⏎⏎⏎⟫A and
-  recipe. But bringing back the raw egg, by⟪ convincing⟫ a bar
-  challenging because of the limited accuracy and resolving power of⟪ conventional⟫ methods such
-  to thrive due to the abundant supply of cheap timber⟪ paired⟫ with relatively
-  plays hard and applies themselves," Jednorowicz⟪ notes⟫. "

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  look to trade market cycles then you want⟦ to⟧  →   asking how much data you should⟪ incorporate⟫ in  (0.61, h0)
-  they simply wouldn't endure what you have⟦ to⟧  →   growing, they simply wouldn't⟪ endure⟫ what  (0.73, h0)
-  of overlapping scales, and some develop underground⟦ stems⟧  →   grow from fleshy bulbs⟪ comprised⟫ of  (0.68, h0)
- 't have focused on that, was trying⟦ to⟧  →   we often misinterpret it as⟪ accessing⟫ the  (0.34, h0)
-  of a newly created block. The second⟦ method⟧  →  Block(). The first method in⟪ invoked⟫ when  (0.92, h0)
-  Uranus transit. Therefore a Jupiter transit⟦ can⟧  →   authentic self is going to be⟪ disrupted⟫ under  (0.47, h0)

#### L14 kv0 c14 (head h0) — work 0.036, rate 0.853 | cos(k, init)=0.54, cos(q, init)=0.83, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  frustrations ·  complexities ·  motivations ·  innovations ·  inconsistencies ·  nuances ·  understandably ·  uncertainties  *(init:  styles ·  conventions · IVES ·  grids ·  tests)*
- `key S_z`: ruptions ·  inconsistencies ·  uncertainties · ENCIES ·  validates ·  optimizations · qualities ·  doctrines  *(init: ventions · IVES · OTS · brids · (styles)*
- `key R`: heets · heet · cape · peed · hift · ities · avers · /interfaces  *(init: ’ · ' · heets · cape · cope)*
- `key R_z`: heets · cape · heet · /interfaces · /messages · peed · HIP · uite  *(init: ' · ’ · heets · ervices · cape)*
- `query S`:  rampant ·  freaking ·  miscellaneous ·  questionable ·  looming ·  mundane ·  pervasive ·  pending  *(init:  mundane ·  supernatural ·  miscellaneous ·  worldly ·  inspirational)*
- `query S_z`: Pending ·  promoting ·  pending · Regarding ·  motivational ·  promote ·  promotional ·  inspirational  *(init:  multiplic ·  posix ·  powdered · .foundation ·  Dietary)*
- `query R`:  materials ·  undisclosed · ouce · bens ·  measurements ·  assets ·  observations ·  dynamic  *(init: nts ·  assets ·  papers ·  relations ·  variables)*
- `query R_z`:  materials ·  undisclosed ·  observations ·  measurements · ouce · bens ·  assets ·  goodies  *(init: nts ·  assets ·  papers ·  variables ·  relations)*

**Top keys:**

- ensor & Kenneth J. Peak⏎⏎The Problem of⟪ Crimes⟫ Against Tour
-  HIGHER FUNCTIONS A study binaryoptions brokers org⟪ Peters⟫ and P
-  1.⏎If we include fevers, environmental⟪ pains⟫, and
-  Some of the best know cocktails that use eggs are⟪ flips⟫, s
-  not harmful to health, however, can cause serious⟪ complexes⟫ in males
-  increase the effective impact of your message overall.⏎Pers⟪pectives⟫ vary from
- , whatever you can do to not fall off.⟪ Actions⟫ are the
-  challenging because of the limited accuracy and resolving power of⟪ conventional⟫ methods such

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to take out. Be cautious in picking⟦ inadequate⟧  →   search for stores that sell modest⟪ materials⟫ would  (0.23, h0)
-  though he's had a longer career.⟦ My⟧  →   of text, but with the⟪ endorsements⟫,  (0.18, h0)
-  not being active in any way. While⟦ telling⟧  →   few years, so a few⟪ folks⟫ were  (0.64, h0)
- , reading and calculating. The right controls⟦ visual⟧  →   the dominant structure and controls verbal⟪ functions⟫ such  (0.85, h0)
-  if I was wiring my tiny house⟦ with⟧  →   realized was that, because⟪ regular⟫ homes  (0.44, h0)
-  with Martell TV, we can make⟦ our⟧  →   television-style channels of their favorite⟪ videos⟫,  (0.21, h0)

#### L14 kv0 c10 (head h1) — work 0.026, rate 0.853 | cos(k, init)=0.33, cos(q, init)=0.62, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  Fat ·  fat ·  anti ·  Mac · Fat · Anti ·  Anti ·  grass  *(init:  science ·  health ·  business ·  grass ·  law)*
- `key S_z`: Fat ·  Fat · Anti ·  }],\n ·  anti · ']. · ."),\n · '));\n\n  *(init:  science · .health ·  health · .fire ·  law)*
- `key R`: \u200b\n\n ·  fucking · ё · â · ét · chain · ortal · Docs  *(init: fully · .au · inals · fight · fare)*
- `key R_z`:  fucking · ё · \u200b\n\n · â · ét · Docs · ortal · ITER  *(init: .au · fight · keeping · balls · inals)*
- `query S`:  freaking ·  mainstream ·  crappy ·  questionable ·  looming ·  eclectic ·  mainly ·  rampant  *(init:  freaking ·  mainstream ·  badass ·  rampant ·  homeland)*
- `query S_z`: popular ·  of ·  Popular ·  popular ·  recognizable · uggling ·  exclusive ·  recurring  *(init: /category · -of ·  invaded · .prof ·  veteran)*
- `query R`:  multis ·  discrete ·  multim ·  contingency ·  Mer ·  sequential · mos ·  商  *(init:  health · health ·  metal ·  physical ·  crime)*
- `query R_z`:  discrete ·  multis ·  contingency ·  multim ·  Mer ·  sequential ·  商 ·  taxation  *(init:  health ·  metal · health ·  physical · burg)*

**Top keys:**

-  JR. Escherichia coli Cluster Evaluation.⟪ Emer⟫g Infect
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  Kenneth J. Peak⏎⏎The Problem of Crimes Against⟪ Tour⟫ists⏎⏎
-  song that IS tied to the series and is about⟪ Rock⟫ Lee (
- ) -- 12/26/2012 --⟪ Mart⟫ell Brothers
-  of teamwork and passion as to push their brand "⟪Tr⟫u Society
-  described the Nazi tyranny and analyzed its methods. “⟪Hit⟫ler’s
-  I turn and run off in the direction of the⟪ news⟫ tower.⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ARUTO, but I have not come⟦ across⟧  →   Rock Lee⏎⏎I’ve reviewed⟪ themes⟫ for  (0.59, h1)
-  would continue to prioritize cybersecurity and data privacy⟦.⏎⏎⟧  →  ⟪Cy⟫ber  (0.22, h1)
-  truly the most ridiculous thing I’ve heard⟦.⏎⏎⟧  →  Why “⟪Def⟫und  (0.30, h1)
- , but I wouldn't agree. I⟦ know⟧  →   West. Everyone usually just says⟪ Harry⟫ Potter  (0.54, h1)
-  hadn't realized was that, because⟦ regular⟧  →   convert your energy to use regular⟪ appliances⟫⏎⏎  (0.86, h1)
-  masses at the center of our Milky Way⟦.⏎⏎⟧  →  ⟪Saturday⟫,  (0.13, h1)

#### L14 kv0 c91 (head h0) — work 0.022, rate 0.842 | cos(k, init)=0.46, cos(q, init)=0.80, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`:  portraying ·  pioneering ·  pioneers ·  pioneer ·  facilitating ·  pervasive ·  looming ·  depicting  *(init:  figuring · datasets ·  battleground ·  Molly ·  Shutdown)*
- `key S_z`:  lodging ·  captivity ·  Pruitt ·  practicing ·  glUniform ·  validates ·  harassed · ilmington  *(init:  figuring · .until ·  battleground ·  RuntimeError · _Property)*
- `key R`: \\_ ·  Area · \text · chooser · \\- · \x08 ·  itself · rowave  *(init: ting · .googleapis · ted · nic · nist)*
- `key R_z`: \\_ ·  Area · chooser · hack ·  district ·  area · volent · oger  *(init: ting · nic · nist · .googleapis · .regex)*
- `query S`:  freaking ·  officially ·  downright ·  purely ·  looming ·  solely ·  decidedly ·  aka  *(init:  freaking ·  badass ·  looming ·  petty ·  rampant)*
- `query S_z`: sans ·  Das ·  sophomore · sqlite ·  solo ·  rosa ·  Aus ·  Eine  *(init:  gypsum ·  vera ·  petite ·  VIA ·  filetype)*
- `query R`: ouce ·  cbd · onde ·  \xad ·  nude · \\u ·  lur · і  *(init: ouce ·  \xad · verse · ″ · ′)*
- `query R_z`: ouce · onde ·  cbd ·  nude · anged ·  lur · \\u · вер  *(init: ouce ·  \xad · verse ·  cbd · ′)*

**Top keys:**

-  • Drill⏎⏎Total Cost: $140⏎⏎C⟪ubby⟫ inspiration⏎⏎
-  CSP⏎⏎Jim Fisher (CSP Daily News /⟪ Convenience⟫ Stores)⏎⏎
-  I turn and run off in the direction of the⟪ news⟫ tower.⏎
-  research to figure out how the different pieces of my⟪ tiny⟫ house would
- 's in pre-school, we decided to have a⟪ gymn⟫astics party
- 7803⏎    5020 Bergen⏎⏎pro⟪te⟫ome 
- ant No. 59603, please head towards⟪ Depart⟫ure Ward
-  we equate teaching and learning in HE to a⟪ balancing⟫ act,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  San Francisco or Seattle, try building [⟦a⟧  →  What Are the Hot Markets for⟪ Convenience⟫ Store  (0.56, h0)
-  flatten the chestbreast.⏎⏎You should⟦ g⟧  →  G⟪yn⟫o  (0.52, h0)
-  realities of building and living in a solar⟦-powered⟧  →   of living in a solar-powered⟪ tiny⟫ house  (0.20, h0)
-  one-sided headache, and many people with⟦ a⟧  →   that comes and goes), a⟪ tension⟫-type  (0.37, h0)
-  the map for ten minutes, I arrive⟦ at⟧  →  59603, please head towards⟪ Depart⟫ure  (0.75, h0)
-  Guillermo’s position as a leader in⟦ the⟧  →   to regain their place in the⟪ furniture⟫ Industry  (0.37, h0)

### L14 kv1

#### L14 kv1 c116 (head h3) — work 0.058, rate 0.843 | cos(k, init)=0.22, cos(q, init)=0.40, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  LSU ·  alot ·  colourful ·  HUGE ·  absl ·  cuz ·  Viktor ·  ppl  *(init: Yeah ·  Hwy ·  Yeah ·  Clin ·  Firstly)*
- `key S_z`:  absl ·  LSU ·  viet · _cfg · _FMT ·  recycl ·  Mohammad ·  gov  *(init:  Clin · Yeah ·  Hwy ·  Yeah ·  Vlad)*
- `key R`: \xa0 ·  "... ·  &# ·  ($( · &# · \u200b\n\n · –– · \ufeff  *(init: © · `t · 't · oen · &#)*
- `key R_z`: –– ·  ($( ·  "... · \u200b\n\n · \ufeff\n · ......\n\n · â · &#  *(init: © · &# · 't · `t · ´t)*
- `query S`:  largely ·  arguably ·  abound ·  frankly ·  vastly ·  supposedly ·  hopefully ·  basically  *(init:  kinda ·  alot ·  awhile ·  hopefully ·  freaking)*
- `query S_z`:  absolutely ·  potentially ·  technically ·  virtually ·  frankly ·  obviously ·  presumably ·  certainly  *(init:  alot ·  WE ·  abi ·  seper ·  testimon)*
- `query R`:  â ·  \xad · \x92 · ,...\n ·  &# · &nbsp ·  ___ · )\\\n  *(init: 's · \x92 · \'" · 'am · 't)*
- `query R_z`:  â · ,...\n ·  \xad · \x92 ·  Ã ·  `` · )\\\n ·  ___  *(init: 's · \x92 · \'" · 'am · 't)*

**Top keys:**

-  hunters are far more likely to endorse others. There⟪â⟫€™s
-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  in the morning by a visual delusion, combined⟪ ⟫with an
- ., localized vs. multistate clusters). Even⟪ <⟫100%
-  Problem of Crimes Against Tourists⏎⏎This guide addresses⟪ tourist⟫ crime,
-  capture is the weekly visit. You have to sat⟪-⟫ isfy
-  $34 billion worth of US goods, including.⟪ Forex⟫ statistics.
-  times to research clean water and assist an NG⟪O⟫ working

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  spot a LinkedIn spammer is seeing people⟦ who⟧  →   likely to endorse others. There⟪â⟫€™  (0.97, h3)
-  kids in has improved. They have done⟦ a⟧  →   achievements. Additionally, the res⟪-⟫ t  (0.16, h3)
-  we will be telling you of it.⟦ We⟧  →   down their spines. They⟪ ⏎⟫       (0.79, h3)
-  majority of chains that are growing, they⟦ simply⟧  →   anyplace in Texas is popular⟪--⟫1  (0.19, h3)
-  alone, with only our resourcefulness,⟦ and⟧  →   ⏎⏎Without a police presence⟪–⟫without  (0.48, h3)
-  mortality burdens associated with the additional heat exposure⟦ that⟧  →   to continue to grow if we⟪ dont⟫ do  (0.54, h3)

#### L14 kv1 c23 (head h3) — work 0.028, rate 0.842 | cos(k, init)=0.61, cos(q, init)=0.80, cos(k, q)=+0.32

**Lens reads (trained; init in parentheses):**

- `key S`: ９ · ??\n\n · ８ · _NM · １ · !!\n\n · \\< ·  '--  *(init: ５ · """\r\n\r\n · """\n\n · ')\r\n\r\n · $\\)*
- `key S_z`: ９ · ８ · _SCENE · _SPE · \\\\\\\\ · ??\n\n · .proj · \\<  *(init: =` · ８ ·  '-- · $\\ ·  şi)*
- `key R`: ️ · \x80\x99 · \x92 · aters · +' · quot · ITS · ’  *(init: ️ · amp · +_ · '- · enas)*
- `key R_z`: :' · aters · +' · ,' ·  это · '- ·  overwhelming ·  fastest  *(init: +_ · '- · _" · ') · ']()*
- `query S`:  colormap ·  outfile ·  VMware ·  afterwards ·  NYPD ·  thereof ·  endeavor ·  GFP  *(init:  abound ·  freaking ·  kinda ·  angst ·  vehement)*
- `query S_z`: _ENCODE · _coef · _memcpy · nodeValue · _CHUNK · _vect ·  outfile · _PARSER  *(init:  mmap ·  colormap ·  viz ·  selv · _iface)*
- `query R`:  (" ·  ( ·  – ·  (' ·  - ·  (# ·  (“ · —  *(init:  -- ·  — · — · -- · –)*
- `query R_z`:  ( ·  (" ·  (' ·  – ·  (# · ; · — ·  -  *(init:  -- ·  — · — · -- · –)*

**Top keys:**

- atari⏎⏎Would love a comment every so often⟪ <<⟫⏎⏎Sh
- : In CSP magazine earlier this year [CSP⟪—⟫April '
- 20:21⏎⏎    And the story continues.⟪ ♥⟫Listening to
-  then the quantity of water to be further added is⟪:⏎⏎⏎⏎⏎⏎⟫The cost
-  use this day as starting reference point for forecasting?⟪ http⟫://www
-  new Imap account, and name it Source.⟪ [⟫make sure
- im⏎Translated by: Aoitenshi⏎⏎⟪«⟫ Prev Chapter
-  I think it would be less secure of all options⟪ --⟫ I could

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  packets, if each packet weighs 1⟦kg⟧  →   water to be further added is⟪:⏎⏎⏎⏎⏎⏎⟫The  (0.39, h3)
-  the number of contacts they have in their⟦ profile⟧  →   likely to endorse others. There⟪â⟫€™  (0.94, h3)
-  start to see the difference between these two⟦ concepts⟧  →   joys of a Christmas to come⟪?⏎⏎⏎⟫Of  (0.45, h3)
- ...then use this day as starting reference⟦ point⟧  →   is a result that coincides⟪...⟫then  (0.40, h3)
- é [shi-ne] (shi-g⟦nas⟧  →  The Tibetan term is shiné⟪ [⟫shi  (0.58, h3)
-  frame, and dropped in each of the⟦ bolts⟧  →   through the holes in the frame⟪.⏎⏎⏎⟫I  (0.72, h3)

#### L14 kv1 c62 (head h3) — work 0.027, rate 0.844 | cos(k, init)=0.59, cos(q, init)=0.71, cos(k, q)=+0.44

**Lens reads (trained; init in parentheses):**

- `key S`:  extraordinarily ·  extraordinary ·  overarching ·  commonplace ·  colourful ·  decidedly ·  segment ·  spreadsheet  *(init:  environments ·  environment ·  circumstances ·  environmental · Environmental)*
- `key S_z`: EventListener ·  Webster · Segment ·  Southwest ·  Jazeera · calendar · UPDATED · Framebuffer  *(init:  environments ·  circumstances · .events ·  environment · _EVENTS)*
- `key R`: \u200b\n\n · \xa0 · /OR · ...\n\n · —to · ,...\n\n · ....\n\n · '.\n\n  *(init: .\n\n · ’.\n\n · *\n\n · .*\n\n · .’\n\n)*
- `key R_z`: —to · \u200b\n\n · —as · '.\n\n · —in · —with · —even · —it  *(init: .\n\n · ’.\n\n · .’\n\n · '.\n\n · .*\n\n)*
- `query S`:  squarely ·  decidedly ·  understandably ·  abound ·  largely ·  ostensibly ·  arguably ·  elsewhere  *(init:  squarely ·  abound ·  largely ·  decidedly ·  understandably)*
- `query S_z`:  lawmakers ·  pedigree ·  genomes ·  histories · izons ·  watershed ·  Skywalker ·  ancestry  *(init:  mañana ·  mysteries ·  watershed ·  afterward ·  signaled)*
- `query R`:  – ·  — ·  -- · — · —the · —a ·  - · —in  *(init:  – ·  — · —in · —a · —the)*
- `query R_z`:  – ·  -- · — · —the · —a ·  — · —in · —an  *(init:  – ·  — · —not · —in · —a)*

**Top keys:**

-  an attention that can be sustained effortlessly for hours on⟪ end⟫.[1
-  making it one of the largest moths in North⟪ America⟫.⏎⏎⏎This
-  work together unselfishly and achieve great heights beyond⟪ imagination⟫. Tr
-  of his legacies meant anything in post-independence⟪ India⟫. However
- ps d'etat in Latin America since 200⟪0⟫: Venezuela
- . The truth is, it was a long time⟪ coming⟫ -- his
-  radical departure from the Truman administration's partiality towards⟪ Israel⟫.⏎⏎   
-  big releases of of the fall are right around the⟪ corner⟫. Things

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to find a way to work around Eth⟦ier⟧  →   we all know about his health⟪ issues⟫.  (0.19, h3)
-  to maintaining Israel's qualitative edge over Arab⟦ armies⟧  →   have 'agreed to disagree⟪,'⟫ settling  (0.14, h3)
-  up the OHL for the next two⟦ seasons⟧  →   Doherty is also going⟪ --⟫ score  (0.67, h3)
-  -- his racism was an open secret for⟦ years⟧  →   it was a long time coming⟪ --⟫ his  (0.70, h3)
-  care, but no warranty, express or⟦ implied⟧  →   relied upon as medical or dietary⟪ advice⟫ nor  (0.22, h3)
-  the story ended. Systems became data dumping⟦ grounds⟧  →   we were collecting and creating data⟪—and⟫ that  (0.53, h3)

#### L14 kv1 c121 (head h3) — work 0.027, rate 0.849 | cos(k, init)=0.07, cos(q, init)=0.17, cos(k, q)=+0.37

**Lens reads (trained; init in parentheses):**

- `key S`:  vibe ·  mom ·  makeover ·  looming ·  featured ·  goofy ·  roundup ·  folks  *(init:  flame · 92 ·  pt ·  rage · jet)*
- `key S_z`:  lag ·  drama ·  ads · Laura ·  docs ·  profiles ·  infiltr ·  lors  *(init:  pronto ·  Wy ·  wy · clr · jet)*
- `key R`: \xa0 · \xa0\n ·  \u200b\u200b · \u200b\n\n · \ufeff ·  “[ ·  &# ·  "...  *(init: gether · indsight · ″ · ———————————————— ·  seperate)*
- `key R_z`: \xa0 · \xa0\n · \u200b\n\n ·  \u200b\u200b ·  “[ · –– · \ufeff · \u200b\u200b  *(init:  seperate · –and · ———————————————— ·  separate · indsight)*
- `query S`:  angst ·  folks ·  makeover ·  badass ·  damning ·  understandably ·  abound ·  weird  *(init:  supposedly ·  Ironically ·  ostensibly ·  onslaught ·  hopefully)*
- `query S_z`: signup · YPD ·  così · ysize · -Assad ·  makeover ·  backstory · .bmp  *(init:  intellig ·  numbering ·  jed ·  keyst ·  Lotus)*
- `query R`:  – ·  -- ·  — · — · —a · –– ·  - · —that  *(init: -about · ," · zug · ;" · -how)*
- `query R_z`:  – ·  -- · — · —a ·  — · –– ·  - · —an  *(init: -about · ," · -how · ;" · /material)*

**Top keys:**

-  lifestyle factors such as stress, posture, and exercise⟪ may⟫ help to
-  by Business Editor Todd Wasserman. Yet this feature⟪ may⟫ be one
-  in the United States, although the information provided here⟪ will⟫ no doubt
-  of your company.⏎⏎1. Differing expectations⟪ can⟫ cause conflict
-  restaurant owner that the risk of illness is small,⟪ can⟫ be a
-  believe that “Ayiti kapab”, Haitians⟪ can⟫ solve their
-  guys from the Dallas area cofounded a company that⟪ would⟫ exemplify
- , but the other one looks clearly different.⏎⏎He⟪ must⟫ be from

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  turn to police because we want safety and⟦ justice⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.89, h3)
- Private Actors, Who Can Do Whatever They⟦ Want⟧  →   his loss of "free speech⟪."⏎⏎⏎⟫Yeah  (0.52, h3)
- , I can’t help but enjoy it⟦ nonetheless⟧  →   @ 6:12 am⟪⏎⏎⏎⟫Track  (0.64, h3)
-  different city who you have to get approvals⟦ from⟧  →   The different counties and incorporated areas⟪ …⟫ everyone  (0.78, h3)
-  many others are far more lax with their⟦ standards⟧  →   likely to endorse others. There⟪â⟫€™  (0.85, h3)
-  which is a fraction of what we could⟦ face⟧  →   to continue to grow if we⟪ dont⟫ do  (0.48, h3)

### L14 kv2

#### L14 kv2 c77 (head h5) — work 0.053, rate 0.874 | cos(k, init)=0.59, cos(q, init)=0.84, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  mild · High ·  high ·  deep ·  High ·  broad · high ·  basic  *(init: High · high ·  High ·  high · Low)*
- `key S_z`:  partial · High ·  secondary · HIGH · Partial · high · .Simple · Middle  *(init: high · High · .High · .high ·  High)*
- `key R`: (er · ened · ness · Enough · ening ·  &# · umpt · bies  *(init: ening · (er · ened · -hearted · /high)*
- `key R_z`: (er · ened · ening · Enough · -hearted · ness · eners · -minded  *(init: (er · ening · /small · ened · -hearted)*
- `query S`:  freaking ·  basically ·  huge ·  downright ·  purely ·  questionable ·  supposedly ·  horrific  *(init:  freaking ·  downright ·  basically ·  abound ·  looming)*
- `query S_z`:  same ·  for · 其他 · parate ·  above ·  Same · same · /or  *(init: 稍 ·  whatever ·  above ·  Typical ·  masih)*
- `query R`:  small ·  discrete ·  massive ·  Small ·  Large ·  large ·  tiny ·  individual  *(init:  Small ·  Large ·  small ·  Big ·  Petty)*
- `query R_z`:  discrete ·  small ·  massive ·  Large ·  large ·  Small · ossal ·  individual  *(init:  Small ·  Large ·  small ·  Big ·  Petty)*

**Top keys:**

-  the article. I definitely do think solar energy and⟪ tiny⟫ houses go
-  him. But they are mourning his loss of "⟪free⟫ speech."⏎⏎⏎
-  and Catholic school boards to provide basic military training to⟪ high⟫ school students
-  and incidences of, crime. Indeed, a⟪ long⟫-established relationship
-  shell of the original recipe. But bringing back the⟪ raw⟫ egg,
-  location features a schedule and score board that showcase local⟪ high⟫ school teams
-  does binary options brokers make money⏎⏎Instant payments⏎⏎⟪High⟫ density environments
-  continued. While larger enterprises are possibly more secure,⟪ small⟫ to mid

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  realized that if I was wiring⟦ my⟧  →   I initially assumed my⟪ tiny⟫ house  (0.27, h5)
- 0, then how much did he spend⟦ on⟧  →   and 22 per cent on⟪ raw⟫ materials  (0.96, h5)
-  different data structures.⏎⏎      If we implement⟦ the⟧  →   My proposal is to implement a⟪ finer⟫ grain  (0.79, h5)
- iyaku no Cinderella” by a⟦ long⟧  →   no Cinderella” by a⟪ long⟫ shot  (0.97, h4)
-  back to the cocktail world.⏎⏎The reason⟦ the⟧  →   it is possible to bring the⟪ raw⟫ egg  (0.44, h5)
-  Furcal is one of the better defensive⟦ short⟧  →   is one of the better defensive⟪ short⟫stops  (0.98, h4)

#### L14 kv2 c94 (head h5) — work 0.031, rate 0.848 | cos(k, init)=0.35, cos(q, init)=0.51, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  extremely ·  tremendous ·  lofty ·  extreme ·  massive ·  major ·  largely ·  superficial  *(init:  accurately ·  swiftly ·  firmly ·  relentlessly ·  severely)*
- `key S_z`: Partial ·  partial · .Simple · _simple ·  Partial · -simple · final ·  Mild  *(init: IMPLIED ·  accurately ·  Surely ·  similarly ·  SIMPLE)*
- `key R`:  enough · LY · mente · ely · ebin · ly ·  Enough · Enough  *(init: mente · ly · ily · ely ·  enough)*
- `key R_z`:  enough · mente · LY · ebin · Enough ·  Enough · ened · ely  *(init: mente · ely · ily · WAYS · руг)*
- `query S`:  abound ·  blatantly ·  sparkle ·  vehement ·  onslaught ·  bliss ·  somehow ·  craftsmanship  *(init:  manpower ·  incompetence ·  onslaught ·  endeavors ·  empowerment)*
- `query S_z`:  blinds ·  appart ·  lastname · .Namespace ·  deepcopy ·  fullName ·  filesize ·  stopwords  *(init: .iteritems ·  INTERRUPTION ·  textbox ·  nosotros ·  NotImplementedError)*
- `query R`:  at ·  directly ·  from ·  in ·  besides ·  with ·  based ·  along  *(init:  literally ·  basically ·  practically ·  almost ·  greatly)*
- `query R_z`:  at ·  directly ·  from ·  in ·  with ·  for ·  besides ·  along  *(init:  literally ·  practically ·  basically ·  virtually ·  almost)*

**Top keys:**

- us will take something different to you. Precis⟪ely⟫ what is
-  is too high and it is not worth it,⟪ simply⟫ to make
- atari⏎⏎Would love a comment every so often⟪ <<⟫⏎⏎Sh
- edit: I failed you, I’m sorry)⏎⟪Short⟫ note:
-  one person at a time, through 1)⟪ immediate⟫ medical,
- . They are trying to break into your house.⟪ Immediately⟫ you call
-  what He's doing in the here and now."⟪ Essentially⟫, He
-  females should commit suicide by some grotesque means (⟪true⟫ to his

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  general consensus should then be; eating raw⟦ eggs⟧  →   it is not worth it,⟪ simply⟫ to  (0.33, h5)
-  out well and not create false expectations through⟦ it⟧  →   the effective impact of your message⟪ overall⟫.⏎  (0.25, h5)
-  give her precious time. So she went⟦ there⟧  →  ’s roof safely.⏎She crawled⟪ ahead⟫,  (0.65, h5)
-  these plans come the suitable materials to be⟦ utilized⟧  →   for choices that you can utilize⟪ just⟫ to  (0.46, h5)
- them (well, most of them did⟦)⟧  →   very bad for the software giant⟪ very⟫ quickly  (0.27, h5)
- aved ever so slightly and settled down with⟦ satisfaction⟧  →   the judges commit to their comments⟪ well⟫ before  (0.22, h5)

#### L14 kv2 c11 (head h4) — work 0.018, rate 0.862 | cos(k, init)=0.60, cos(q, init)=0.80, cos(k, q)=+0.49

**Lens reads (trained; init in parentheses):**

- `key S`: Ros ·  Ros ·  ros · Mos ·  Mos ·  OT ·  orchestr · /ros  *(init: Fin · riel · INF · 166 · 111)*
- `key S_z`: Ros · /ros ·  Ros · Kom · .FONT · *******\n ·  Charl · //*[@  *(init: Kin · _floor · riel · ella · 966)*
- `key R`: abel · \\u · oph ·  fucking · \x08 ·  herself ·  Covid · ana  *(init: ously · 13 · ipple · 6 · ankind)*
- `key R_z`: abel ·  fucking · \\u ·  Covid · oph · ipe ·  herself · omp  *(init: 13 · 6 · ipple · 7 · 17)*
- `query S`:  freaking ·  petty ·  eclectic ·  blatantly ·  whistlebl ·  looming ·  downright ·  perv  *(init:  petty ·  freaking ·  shimmer ·  precious ·  skyrocket)*
- `query S_z`:  baff ·  pob ·  cuck ·  topp ·  euth ·  abducted ·  whistlebl ·  Ober  *(init:  fluct ·  surpass ·  extrav ·  substant ·  immac)*
- `query R`: )\\\n · \xa0\xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0 ·  Firstly · adays · omp · ifes  *(init: ocker · -between ·  Firstly ·  &= · /from)*
- `query R_z`: )\\\n · それ ·  Firstly ·  fucking · ifes · adays · 과 · “And  *(init: ocker · -between ·  operational · ucks ·  geological)*

**Top keys:**

-  Kailash let loose a belch (at⟪ ⟫3:
-  and it helps that they've known each other for⟪ ⟫11 years
-  to work out your individual recommended daily intake.⏎⏎Step⟪ ⟫1:
-  Vicedo-Cabrera, the first of⟪ ⟫30 co
-  to ten weeks beginning in March.⏎⏎Females lay⟪ ⟫100–
- hi⏎⏎« Prev Chapter ¦ Main Page⏎⏎Chapter⟪ ⟫5:
-  your data. ⏎⏎We started this process in⟪ ⟫
-  militarization / FRFI 211 Oct / Nov⟪ ⟫2009

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎9 Answers 9⏎⏎up vote⟦ ⟧  →   Answers 9⏎⏎up vote⟪ ⟫2  (0.99, h4)
-  the 1037 APPLYING JAVA Page⟦ ⟧  →  1037 APPLYING JAVA Page⟪ ⟫106  (0.60, h4)
-  that now has 65K views and⟦ ⟧  →   has 65K views and⟪ ⟫200  (0.73, h4)
-  part of a single genus comprising only about⟦ ⟧  →   a single genus comprising only about⟪ ⟫100  (0.91, h4)
-  It has a wingspan of up to⟦ ⟧  →   a wingspan of up to⟪ ⟫114  (0.99, h4)
- . –  chrisaycock Jan⟦ ⟧  →    chrisaycock Jan⟪ ⟫15  (0.85, h4)

#### L14 kv2 c60 (head h5) — work 0.016, rate 0.865 | cos(k, init)=0.71, cos(q, init)=0.82, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  Mama ·  activism ·  Vegan ·  homeland ·  Organ ·  Viktor ·  civic ·  psychedelic  *(init:  brig · (resultado · 312 ·  Django ·  TensorFlow)*
- `key S_z`:  olan ·  Kontakt ·  Jaune ·  Garrison ·  ImmutableList ·  SJ ·  Rosenstein ·  Masc  *(init:  brig · .foundation ·  Predicate ·  bestellen ·  ansible)*
- `key R`: ovo · ita · oland · ankind · &# · mont ·  tert · \\_  *(init: ovo · ankind ·  necessity · allen · uffman)*
- `key R_z`: ovo · ita · oland ·  [= · ankind · JS ·  unpublished · mont  *(init: ovo · ankind ·  necessity · allen · cir)*
- `query S`:  freaking ·  squarely ·  abound ·  officially ·  downright ·  Ironically ·  supposedly ·  rampant  *(init:  aforementioned ·  amidst ·  badass ·  understandably ·  underrated)*
- `query S_z`: .toLowerCase · qualified ·  của ·  founded ·  compromised ·  Incorporated ·  underrated ·  visionary  *(init: そして · Discuss ·  discussing · .disconnect ·  interviewed)*
- `query R`:  the ·  a ·  an ·  Bad · abe ·  this · ady ·  each  *(init:  the · uit · ———— · ———————— · EA)*
- `query R_z`:  the ·  a ·  an ·  Bad ·  each ·  any ·  this ·  Good  *(init: uit · imu ·  the · ———— · upon)*

**Top keys:**

-  similar title.smoke⏎⏎Predator of Flame⏎⏎⟪Laura⟫ awoke
-  roar⏎A few black feathers landed on top of⟪ Vent⟫us,
-  song that IS tied to the series and is about⟪ Rock⟫ Lee (
- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
- . Everyone is living together at Fraser's Ridge.⟪ Jamie⟫ gets called
-  and rosehill. Not to mention players here before⟪ Burke⟫ arrived such
- ⏎⏎Last quarter I pointed out the biggest difference between⟪ EA⟫ and Activ
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .⏎⏎More information can be found at⏎⏎⟦About⟧  →   information can be found at⏎⏎⟪About⟫ Mart  (0.11, h4)
- .6 billion in debt and investors thanked⟦ ⟧  →   pointed out the biggest difference between⟪ EA⟫ and  (0.15, h5)
-  for the same amount of time. I⟦ called⟧  →   in Oak Island, NC.⟪ John⟫ Ha  (0.46, h5)
- . (Frontenacs defenceman⟦ Taylor⟧  →  Frontenacs defenceman⟪ Taylor⟫ D  (0.46, h4)
- 't even recognize anyone's names. Apart⟦ from⟧  →   brought on the first contestant -⟪ Kul⟫deep  (0.52, h5)
-  Communications” or “Environmental Studies.”⏎⏎Colon⟦el⟧  →   or “Environmental Studies.”⏎⏎Colon⟪el⟫ Ross  (0.81, h4)

### L14 kv3

#### L14 kv3 c66 (head h6) — work 0.041, rate 0.832 | cos(k, init)=0.39, cos(q, init)=0.72, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`: Ak ·  Ak ·  ak ·  CAM ·  Pre ·  Adaptive ·  adaptive ·  PD  *(init:  Fe ·  iron ·  Ja · Fe ·  Ke)*
- `key S_z`: _Set ·  CAM · Pot · Ak ·  Config ·  Ada ·  AppConfig · (Base  *(init:  Fe ·  Ja ·  Queen ·  Ke ·  iron)*
- `key R`: â · \\_ · &# ·  \\$ · \u200b\n\n ·  &# ·  ($( ·  \u200b  *(init: -Fi · imap · velle · air · aldi)*
- `key R_z`: â ·  \\$ · \\_ ·  ($( · û ·  ® · Docs · \x03  *(init: -Fi · imap · velle · air · taire)*
- `query S`:  freaking ·  pioneer ·  pretty ·  basically ·  frankly ·  supreme ·  squarely ·  supposedly  *(init:  freaking ·  Putin ·  squarely ·  hefty ·  looming)*
- `query S_z`:  sama · Pause ·  paginator ·  superintendent ·  Pause ·  presidente ·  pare ·  balancing  *(init:  Klaus ·  Shiv ·  Boiler ·  Jeremy ·  Quaternion)*
- `query R`:  Lun ·  Mo ·  Lan ·  Ar ·  Sir ·  Ben ·  Ed ·  Ron  *(init:  Ja ·  Ar ·  Mo ·  Ger ·  Ir)*
- `query R_z`:  Lan ·  Mo ·  Ed ·  Lun ·  Leo ·  Ben ·  Ar ·  Sir  *(init:  Ja ·  Mo ·  Ar ·  Hor ·  Ol)*

**Top keys:**

-  similar title.smoke⏎⏎Predator of Flame⏎⏎⟪Laura⟫ awoke
- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
-  had originally been used by other compilers, aside from⟪ QB⟫. It
- ) -- 12/26/2012 --⟪ Mart⟫ell Brothers
-  social consequences. CHAPTER 20 EMOTION 529⟪ Binary⟫ options 
- ⏎⏎Last quarter I pointed out the biggest difference between⟪ EA⟫ and Activ
- . Finally, it provides a number of measures your⟪ agency⟫ can take
- als to each one of my points below courtesy of⟪ Ben⟫ Root from

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  sole purpose of inspiring others and it helps⟦ that⟧  →   imagination. Tru Def and⟪ Trev⟫oy  (0.31, h6)
-  their way. Was waiting for them an⟦ option⟧  →  ⏎⏎Predator of Flame⏎⏎⟪Laura⟫ a  (0.60, h7)
- ivard in the title role was a⟦ risk⟧  →   often musical abilities), she caught⟪ Arch⟫amb  (0.26, h7)
-  could mean a position change to left field⟦ (⟧  →  , but few realize that Andre⟪ Eth⟫ier  (0.26, h7)
- .6 billion in debt and investors thanked⟦ ⟧  →   the software giant very quickly.⏎⏎⟪Activ⟫ision  (0.37, h6)
-  WAS ADDICTED TO ⏎      IT⟦.⟧  →   to trample over.⏎    ⟪ Zack⟫',  (0.71, h6)

#### L14 kv3 c14 (head h7) — work 0.034, rate 0.851 | cos(k, init)=0.52, cos(q, init)=0.69, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  psychedelic ·  cortical ·  jihadist ·  Rohingya ·  Maggie ·  FPGA ·  cocoa ·  Ranch  *(init: 940 ·  pursuit ·  Molly ·  Luna · )\n\n\n\n\n\n\n\n)*
- `key S_z`:  Ferdinand ·  cocoa ·  Cocoa ·  Papua ·  Rohingya ·  Rugby ·  Lola ·  Polo  *(init:  Osw ·  Rutgers ·  Ebook ·  diplomacy ·  qemu)*
- `key R`: ',[' · uito · ampus ·  &# ·  `` ·  remainder · ITA · whole  *(init: -sama · incerely · setCurrent ·  anytime ·  Otherwise)*
- `key R_z`: ',[' · uito · ITA ·  Eyes ·  Quebec ·  Scho · excerpt · ampus  *(init: incerely · -sama · setCurrent ·  Otherwise ·  anytime)*
- `query S`:  abound ·  largely ·  arguably ·  supposedly ·  solely ·  vastly ·  purely ·  ironically  *(init:  freaking ·  abound ·  arguably ·  somehow ·  looming)*
- `query S_z`:  plane ·  Sour ·  Laos ·  planes ·  personally ·  datasource · Pane ·  japan  *(init:  speculative · contained ·  rapport ·  QPixmap ·  onwards)*
- `query R`:  #{ ·  physical ·  local · msgs ·  General ·  non · ita ·  foreign  *(init:  the · і · ouce · ITA · 【)*
- `query R_z`: msgs ·  #{ ·  local ·  non ·  physical ·  General ·  foreign · ushman  *(init:  the · і · ouce · 【 ·  General)*

**Top keys:**

-  • Drill⏎⏎Total Cost: $140⏎⏎C⟪ubby⟫ inspiration⏎⏎
-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This
-  the free encyclopedia⏎  (Redirected from⟪ Luna⟫ moth)⏎
-  -- Recent acquisitions between major players such as Speedway,⟪ Hess⟫, Sun
- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
-  it's about who plays hard and applies themselves,"⟪ Jed⟫norow
-  to confirm this point I have to buy and read⟪ Rita⟫ Baner

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- OL222 Experimental Molecular Biology II⏎⏎⟦M⟧  →  sembles in a cell.⏎⏎M⟪OL⟫222  (0.79, h7)
-  offering at temples adorned with erotic sculptures.⏎⟦R⟧  →   I have to buy and read⟪ Rita⟫ Ban  (0.61, h7)
-  is to browse people's profiles. Consider⟦ Todd⟧  →   as much by Business Editor Todd⟪ Wass⟫erman  (0.75, h7)
-  highly similar but nonidentical clones.⏎⏎⟦G⟧  →  520.⏎⏎To the Editor:⟪ Gupta⟫ et  (0.89, h7)
- , Nearctic Saturniid moth in the⟦ family⟧  →  idoptera⏎Family:⟪ Saturn⟫i  (0.40, h7)
- 4 is no exception to this rule.⏎⏎⟦K⟧  →  prachaunish, K⟪uld⟫ip  (0.84, h7)

#### L14 kv3 c91 (head h7) — work 0.029, rate 0.841 | cos(k, init)=0.61, cos(q, init)=0.82, cos(k, q)=+0.66

**Lens reads (trained; init in parentheses):**

- `key S`:  badass ·  derp ·  amidst ·  blockbuster ·  bumper ·  angst ·  Mama ·  squarely  *(init: ‘s ·  freaking ·  amidst ·  eclectic ·  notoriously)*
- `key S_z`:  Mast ·  sabot ·  Rosa ·  maize ·  hw ·  Hugh ·  stew ·  dossier  *(init:  Rather · ‘s · rather ·  adopt ·  Hass)*
- `key R`:  &# · ?\n\n\n\n · &# · \x08 · \u200b ·  \u200b · \u200b\n\n · \text  *(init: ️ · vinc ·  &# · <strong · \x08)*
- `key R_z`:  &# · ?\n\n\n\n · \x08 · &# · \\- ·  \u200b · \u200b\n\n · \u200b  *(init: ️ ·  &# · vinc · \x08 · <strong)*
- `query S`:  arguably ·  largely ·  unfortunately ·  mainly ·  officially ·  understandably ·  freaking ·  admittedly  *(init:  freaking ·  badass ·  squarely ·  arguably ·  looming)*
- `query S_z`: \xading ·  \u200b\u200b · .bootstrapcdn ·  today · today · overall ·  officially ·  reportedly  *(init:  mojo ·  Forbes ·  propio ·  bumper ·  domaine)*
- `query R`:  \u200b · ?\n\n\n\n · \u200b · \u200c ·  Cbd · <![ ·  » · <br  *(init: \u200c ·  cbd · ?\n\n\n\n · \u200b · <br)*
- `query R_z`: ?\n\n\n\n ·  \u200b ·  Cbd · \u200c · <![ · ]] · \u200b ·  »  *(init: \u200c ·  cbd · \u200b · ?\n\n\n\n · <br)*

**Top keys:**

- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  de Aku no Soshiki Volume 1⟪⏎⏎⟫Part-T
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- 7803⏎    5020 Bergen⏎⏎pro⟪te⟫ome 
- Y⏎Site Menu ▼⏎⏎Crimes Against⟪ Tour⟫ists⏎⏎
-  launch of their Indiegogo project for "⟪Mart⟫ell TV

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- only $10⏎Minimum option price⏎⏎⟦How⟧  →   $10⏎Minimum option price⟪⏎⏎⟫How  (0.56, h6)
-  burrp, I mean thank you,⟦ Indian⟧  →   2008⏎⏎Why Indian⟪ Idol⟫   (0.58, h7)
-  masses at the center of our Milky Way⟦.⏎⏎⟧  →  1⏎⏎Black Hole⏎⏎A⟪ black⟫ hole  (0.16, h6)
- . 5. Fails toha⟦ag⟧  →  Tag Archives: local⟪ seafood⟫⏎⏎  (0.35, h7)
- , can cause serious complexes in males.⏎⏎⟦de⟧  →  Gyno nipples fat inverted⟪⏎⏎⟫types  (0.10, h7)
-  reposted it below.⏎⏎  • So⟦ya⟧  →  20.⏎⏎Any advice? Would⟪ soy⟫ balance  (0.23, h6)

#### L14 kv3 c76 (head h6) — work 0.023, rate 0.837 | cos(k, init)=0.61, cos(q, init)=0.73, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`:  preempt ·  broadcast ·  triggers ·  swarm ·  broadcasts ·  Swarm ·  purge ·  Rein  *(init:  broadcast · Transfer ·  Transfer ·  transfer ·  execute)*
- `key S_z`:  recharge ·  broadcasts ·  rebound ·  merges ·  robbed ·  triggers ·  swaps ·  Rein  *(init: Transfer ·  Transfer ·  broadcast ·  auction ·  transfer)*
- `key R`:  either · ing · /re · /upload · ingly · able · ted · /display  *(init: ting · ted · /remove · eting · lify)*
- `key R_z`: /re · /upload ·  either · ing · /display · /cop · (ed · /release  *(init: ting · /remove · /re · /download · eting)*
- `query S`:  vastly ·  largely ·  desperately ·  wildly ·  cleanly ·  garner ·  drastically ·  blindly  *(init:  bag ·  helped ·  bags · bags ·  helps)*
- `query S_z`:  helped · buckets ·  backed ·  halted · Backing ·  pushes ·  intermitt ·  tightly  *(init: bags ·  injection · bag ·  bag ·  bags)*
- `query R`:  rec ·  pur ·  wash ·  res ·  rearr ·  rev ·  disp ·  ref  *(init:  rearr ·  rec ·  lift · arr ·  scram)*
- `query R_z`:  rec ·  pur ·  res ·  rearr ·  wash ·  disp ·  rev ·  rep  *(init:  rearr ·  rec ·  unm ·  scram ·  lift)*

**Top keys:**

- ell Brothers Studios, LLC is pleased to announce the⟪ launch⟫ of their
- uff.⏎⏎The Calgary Kingston hockey phenom has been⟪ tapped⟫ as the
- . Therefore, as a result, our perceptions are⟪ cloud⟫ed by
- , to explore the role modern communication plays in the⟪ spread⟫ of propaganda
-  questionable data. But over time, our strategic objectives⟪ broad⟫ened,
-  previous American policy on arms supplies was reversed with the⟪ lifting⟫ of the
-  or something. I don't know if what I⟪ listened⟫ to was
-  of the World Bloggers Award⏎⏎I was recently⟪ nominated⟫ for the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  caterpillars tend to wander around before⟦ finally⟧  →   underside of leaves, and they⟪ incub⟫ate  (0.28, h6)
- ; thanks to modern methods of communication,⟦ it⟧  →   of modern technical development can disp⟪ense⟫ with  (0.19, h7)
-  case of circa 2009, we⟦ just⟧  →   to those who should be bo⟪oted⟫.  (0.29, h7)
- . I have accepted that challenge and I⟦ will⟧  →   mission is to inspire others to⟪ chase⟫ their  (0.18, h7)
-  they simply wouldn't endure what you have⟦ to⟧  →   growing, they simply wouldn't⟪ endure⟫ what  (0.69, h7)
-  wiring my tiny house with DC, I⟦ was⟧  →   that if I was⟪ wiring⟫ my  (0.31, h7)

### L14 kv4

#### L14 kv4 c80 (head h9) — work 0.019, rate 0.843 | cos(k, init)=0.32, cos(q, init)=0.54, cos(k, q)=+0.34

**Lens reads (trained; init in parentheses):**

- `key S`: Her · \tthe ·  shear ·  heel · (the · —a · Our · …the  *(init: ‚ · dna ·  coco · !! · \tand)*
- `key S_z`: Her · “She ·  shear · \tthe · “Our · “A · “The · "a  *(init: ‚ · \tand · dna · ’ · 로)*
- `key R`: thing · xious · except · quals · KA · -way · owing · ods  *(init: both ·  both ·  and · resp ·  respectively)*
- `key R_z`: thing · except · xious · quals · owing · KA · though · -way  *(init:  and · both · and · according ·  aka)*
- `query S`:  kinda ·  vehement ·  pave ·  nozzle ·  heg ·  staunch ·  alot ·  sheer  *(init:  nasty ·  nerd ·  nano ·  badass · -lite)*
- `query S_z`: pain ·  maid ·  nike ·  jan ·  vase ·  sche · toy ·  Honey  *(init: nano ·  targ ·  nano ·  nan · young)*
- `query R`:  and ·  or ·  plus · -e ·  worth · ucker · -plus ·  alone  *(init:  and · age · and · acia · olie)*
- `query R_z`:  and ·  or · -e ·  plus ·  alone · auen ·  on ·  worth  *(init:  and · age · and ·  compared ·  ($)*

**Top keys:**

-  in cocktail recipes⏎⏎Raw eggs are all the rage⟪ these⟫ days if
- I will find a way⏎To get to you⟪ some⟫ day.⏎
-  title.smoke⏎⏎Predator of Flame⏎⏎Laura⟪ a⟫woke to
-  blocker interference detected!⏎⏎⏎⏎Oh boy. Its a disaster⟪ ⟫6 games
- oco and Susser have fueled speculation about where growth⟪--⟫both through
-  has spelled such an allegation.⏎His philosophy of man⟪-⟫ woman relationship
-  $2,000 incentive for participating in Coop⟪ the⟫ program is
-  intake to the strict minimum to function...a cup⟪ a⟫ day,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  monsoon or Winter and I drink several⟦ cups⟧  →   minimum to function...a cup⟪ a⟫ day  (0.59, h9)
- Instant payments⏎⏎High density environments Their person⟦-⟧  →  ⏎⏎High density environments Their person⟪-⟫ al  (0.96, h9)
-  all you need⏎To make it all⟦ right⟧  →   way⏎To get to you⟪ some⟫ day  (0.72, h9)
-  the music, but his body heaved⟦ ever⟧  →  , but his body heaved⟪ ever⟫ so  (0.69, h9)
-  but such intemperate opinion took the⟦ she⟧  →   intemperate opinion took the⟪ she⟫en  (0.83, h9)
-  for geographically distributed epidemiologic surveillance (⟦e⟧  →  ographically distributed epidemiologic surveillance (⟪e⟫.g  (0.60, h9)

#### L14 kv4 c108 (head h9) — work 0.019, rate 0.877 | cos(k, init)=0.50, cos(q, init)=0.73, cos(k, q)=+0.69

**Lens reads (trained; init in parentheses):**

- `key S`:  mainly ·  mainstream ·  worldwide ·  decidedly ·  freaking ·  overall ·  homeland ·  blockbuster  *(init: ---------------------------------------------------------------------- · _coll · Environmental · Identification · (gl)*
- `key S_z`:  Subscribe · ":[" ·  MODIFY ·  Worldwide ·  --\n\n · ewish · .What · Advertisement  *(init: .allowed · .authorization · .Modified · Advertisement · _recovery)*
- `key R`:  <!-- ·  &# ·  [# · érique ·  surprising ·  durable ·  #: ·  consequential  *(init: \n · FullScreen · fter · Extras · ifiable)*
- `key R_z`:  <!-- ·  [# · érique ·  durable · \n\n\n · making ·  surprising ·  aggregate  *(init: \n · incr ·  blur · Extras · \n\n)*
- `query S`:  mainly ·  freaking ·  homeland ·  understandably ·  eclectic ·  downright ·  extraordinary ·  worldwide  *(init:  „ ·  № ·  Hook ·  Mark ·  «)*
- `query S_z`: ochrome · 와 · _original ·  Worldwide ·  Omni · ной · ../../ ·  Everyday  *(init:  № ·  Mark · -online ·  WHEN · _original)*
- `query R`: paused · ................................................................ ·  lifting ·  blur · thro ·  <!-- ·  Latest ·  Great  *(init:  Latest · thro · PREC ·  indispensable ·  passer)*
- `query R_z`: paused ·  lifting ·  durable · reatest ·  <!-- ·  Latest ·  Greatest · ................................................................  *(init:  Latest ·  preview ·  indispensable · PREC ·  risen)*

**Top keys:**

- 3, 2013) - News -⏎Switch⟪ Lights⟫⏎⏎The
- Contents of this Issue⏎⏎⏎Page 29 of ⟪75⟫⏎⏎2
-  becuase of global FSNamesystem lock⏎⏎⏎⏎⟪   ⟫ • Type
-  coli Cluster Evaluation⏎⏎Cite This Article⏎⏎⏎Highlight⟪ and⟫ copy the
-  : 21 Minutes ago!⏎⏎The Fiery Cross⟪ Reviews⟫⏎⏎ 
-  article as:"Communication and Individual Perception," in The⟪ Business⟫ Professor,
- WIRE) -- 12/26/201⟪2⟫ -- Mart
-  a legal issue and/or a location⏎⏎Find a⟪ Lawyer⟫⏎⏎More

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- /⏎⏎Other suggestions?⏎⏎share¦improve⟦ this⟧  →   suggestions?⏎⏎share¦improve⟪ this⟫ question  (0.92, h8)
-  a production server.)⏎⏎share¦improve⟦ this⟧  →   advanced!!⏎⏎share¦improve⟪ this⟫ question  (0.34, h8)
-  find more options.⏎⏎share¦improve⟦ this⟧  →   loss.⏎⏎share¦improve⟪ this⟫ question  (0.50, h8)
-  — solarblade @ 6:12⟦ am⟧  →  blade @ 6:12⟪ am⟫⏎⏎⏎  (0.96, h9)
-  soy balance me out?⏎no reactions⏎⏎⟦comments⟧  →   me out?⏎no reactions⏎⏎⟪comments⟫ (  (0.91, h8)
-  thank you, Indian Idol!⏎⏎⏎megan⟦ said⟧  →  , Indian Idol!⏎⏎⏎megan⟪ said⟫...⏎⏎  (0.92, h8)

#### L14 kv4 c3 (head h9) — work 0.019, rate 0.857 | cos(k, init)=0.47, cos(q, init)=0.69, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  our · Our ·  Our · “Our ·  some · Her ·  ours ·  OUR  *(init: “Our · Her · ；\n · 112 · (hw)*
- `key S_z`: “Our · "Our · Our ·  Our · (my ·  our · 我们 · Her  *(init: _hw · “Our · ”\n · (hw · iamo)*
- `key R`: /her · /all · /she ·  particular · eding · ther · —we · body  *(init:  own ·  Another · other · /her · -other)*
- `key R_z`: /her · /all · —we · body · /she · eding · .Our ·  particular  *(init:  own · /her ·  Another · (other · Another)*
- `query S`:  somehow ·  basically ·  mainly ·  supposedly ·  freaking ·  mostly ·  abound ·  hopefully  *(init:  somehow ·  kinda ·  basically ·  purely ·  mainly)*
- `query S_z`: ”, · ”. ·  where ·  somehow ·  Somehow ·  with · ’. ·  please  *(init:  please ·  noe · (us · please ·  noi)*
- `query R`:  the ·  a ·  their ·  our ·  its ·  some ·  an ·  these  *(init:  our ·  their ·  the ·  another ·  Our)*
- `query R_z`:  the ·  their ·  a ·  its ·  our ·  some ·  an ·  each  *(init:  our ·  their ·  Our ·  the ·  another)*

**Top keys:**

-  of these data structures already have their own lock.⟪ My⟫ proposal is
-  tailored to the listener or readers’ needs such that⟪ an⟫ association is
-  Pfeiffer, Ph.D., M.D.⏎⟪Our⟫ grateful acknowledgement
-  visited Haiti four times to research clean water and assist⟪ an⟫ NG
-  USA at least) are wired for AC, all⟪ our⟫ appliances are
-  difficult to identify and protect from potential threats. From⟪ some⟫ recent attacks
-  you can have many reasons for wanting to know what⟪ your⟫ company is
-  Daily Intake values used in DIG are based on⟪ an⟫ average adult

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  concern with the future. This means that⟦ usually⟧  →   is the agitation of thought.⟪ Our⟫ thoughts  (0.50, h9)
-  to maintain consistency across different data structures.⏎⏎⟦     ⟧  →   already have their own lock.⟪ My⟫ proposal  (0.45, h9)
-  AC too.⏎⏎I realized that if⟦ ⟧  →   are wired for AC, all⟪ our⟫ appliances  (0.13, h9)
-  Guillermo’s profits as his costs rose⟦ and⟧  →   in Guillermo’s profits as⟪ his⟫ costs  (0.51, h9)
-  not necessarily assure you the correct prediction.⏎⏎⟦Understanding⟧  →   or destiny. As soon as⟪ your⟫ life  (0.11, h9)
-  and outside of the organization?⏎  •⟦ Is⟧  →   the business need? Who uses⟪ this⟫ data  (0.16, h9)

#### L14 kv4 c114 (head h9) — work 0.019, rate 0.859 | cos(k, init)=0.44, cos(q, init)=0.77, cos(k, q)=+0.51

**Lens reads (trained; init in parentheses):**

- `key S`:  re ·  gr ·  K ·  k ·  l ·  Very ·  L ·  Low  *(init:  K ·  Th ·  T ·  h ·  L)*
- `key S_z`: +self ·  les · \tgr · .r ·  self · -To · _de ·  z  *(init:  K ·  G ·  Th ·  J · \tK)*
- `key R`: osphere · azen · ${ ·  sciences · achel · iff · \text · isk  *(init: its · ern · oad · inke · ims)*
- `key R_z`: achel · isk · MouseDown · _requires ·  Genre · ponder ·  complic · osphere  *(init: oad · ims · .o · ern · its)*
- `query S`:  sheer · \tthe ·  very ·  kinda · -my · /the ·  freaking ·  mere  *(init: My ·  Al ·  La ·  My · Mo)*
- `query S_z`: /the · \tthe · -my · the · my · \tmy · _the · -the  *(init:  ka · /the · Ka ·  Al ·  UM)*
- `query R`: &eacute · ...\n\n\n · )-- · ...</ · &apos ·  respective · amarin · }</  *(init: ilm · "};\n · whatever · %\r\n · atches)*
- `query R_z`: )-- · &eacute ·  respective · plitude · amarin · -/ · lopen · phet  *(init: "};\n · whatever · ilm ·  happily ·  respective)*

**Top keys:**

-  disaster waiting to implode. Put those two into the⟪ sm⟫oldering
-  so that I could keep the desktop clear. The⟪ IN⟫SEKT
-  after decades of debate and proselytizing about⟪ e⟫-learning we
-  make a better cocktail.⏎⏎Cocktails like the⟪ P⟫isco Sour
-  you search for minor variables like this. – ⟪ ch⟫risay
- 2014 4:32 PM⏎⏎Kick the⟪ l⟫out out
-  sudden acceleration/deceleration movement (as in a⟪ wh⟫iplash
- , shooters, racing games, mobile, social,⟪ mid⟫-core.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , hollandaise, mayonnaise,⟦ m⟧  →  aise, mayonnaise,⟪ m⟫ousse  (0.99, h9)
-  No, Avril has outgrown her⟦ wh⟧  →   Avril has outgrown her⟪ wh⟫iny  (0.98, h9)
-  term.”⏎⏎He touted a career in the⟦ Res⟧  →  He touted a career in the⟪ Res⟫erves  (0.72, h9)
- .⏎⏎I chose a TV unit - the⟦ L⟧  →   chose a TV unit - the⟪ L⟫ACK  (0.65, h9)
- Class: Insecta⏎Order:⟦ L⟧  →   Insecta⏎Order:⟪ L⟫ep  (0.98, h9)
-  with satisfaction.⏎⏎This reminded me of K⟦.⟧  →  .⏎⏎This reminded me of K⟪.⟫ K  (0.97, h9)

### L14 kv5

#### L14 kv5 c14 (head h11) — work 0.048, rate 0.857 | cos(k, init)=0.19, cos(q, init)=0.39, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  pervasive ·  evoke ·  prm ·  amidst ·  glam ·  sway ·  stif ·  pave  *(init:  linguistic ·  pioneering ·  Magnetic ·  Messaging ·  councillors)*
- `key S_z`:  vig ·  subdiv ·  prol ·  bam ·  fort ·  fost ·  prm · _upd  *(init:  Wiring ·  Dietary ·  linguistic ·  QPixmap ·  Sonia)*
- `key R`:  &# ·  `` · \x1f · `` · \x08 · \u200b\n\n ·  ``( · &#  *(init:  `_ ·  sensation · croll · uai · elon)*
- `key R_z`:  &# ·  `` · \x1f · .\n\n\n\n\n\n · ât ·  erectile · \x08 ·  ``(  *(init:  sensation ·  smack ·  `_ · uai · croll)*
- `query S`:  abound ·  rampant ·  largely ·  vastly ·  arguably ·  blatantly ·  pervasive ·  blatant  *(init:  largely ·  wholly ·  decidedly ·  overarching ·  sadly)*
- `query S_z`:  sui ·  bile ·  fundament ·  palate ·  curtain ·  tame ·  gio ·  overt  *(init:  Youth · overall · repid ·  youth ·  independently)*
- `query R`:  suck · ,...\n ·  pro ·  subject ·  compl ·  com ·  whole ·  \xad  *(init:  Cbd ·  nominated · ș · iminal · BJECT)*
- `query R_z`: ,...\n ·  suck ·  pro ·  subject ·  compl ·  tend ·  com ·  whole  *(init:  Cbd ·  nominated · ș · .Many · BJECT)*

**Top keys:**

-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  "Tru Society" and their clothing line "⟪Auf⟫stand".
-  US-China trade war Us china trade war start.⏎⏎⟪Us⟫ china trade
-  the article. I definitely do think solar energy and⟪ tiny⟫ houses go
-  their academic and athletic achievements. Additionally, the res⟪-⟫ taurants
-  copy the desired format.⏎⏎EID Johnson JR.⟪ Es⟫cherich
-  done.⏎⏎⏎If we equate teaching and learning in⟪ HE⟫ to a
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  comfort are incredibly relevant to how they choose⟦ a⟧  →   visit. You have to sat⟪-⟫ is  (0.23, h11)
- yno nipples fat inverted for three times⟦ per⟧  →  4-5 cardio sessions per⟪ pint⟫ of  (0.85, h11)
-  with underdeveloped infrastructures, which⟦ also⟧  →  -related metrics. Sadly, this⟪ tends⟫ to  (0.93, h11)
-  is Presearch?⏎⏎Presearch.org is⟦ a⟧  →  wood.⏎⏎⏎2. What is⟪ Pre⟫search  (0.21, h11)
-  in the long term.”⏎⏎He touted a⟦ career⟧  →  .”⏎⏎Currently the “Reserve⟪ Co⟫-op  (0.42, h11)
-  eating the particular plant they are on.⟦ These⟧  →   Jersey or New York, the⟪ mo⟫ths  (0.16, h11)

#### L14 kv5 c58 (head h11) — work 0.032, rate 0.863 | cos(k, init)=0.53, cos(q, init)=0.77, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  🙂\n\n ·  Pep ·  Pork ·  peach ·  helicopt ·  Pou ·  glam ·  postpon  *(init: Ba · .BigInteger ·  Av ·  Ba · _PY)*
- `key S_z`:  Pun ·  Pep ·  Pou ·  pemb ·  soph ·  Succ ·  postpon ·  suk  *(init: .BigInteger ·  Baum ·  Astro · YELLOW ·  FAA)*
- `key R`:  &# · \x1f · \u200b\n\n · ',[' ·  `` · \x03 · &# · ``  *(init: beth · ovo · town ·  Erect · etes)*
- `key R_z`: \x1f · ',[' · ()', · \x06 · \x03 · ')-> · â ·  ****  *(init: beth · ')-> · ovo · aviours ·  Erect)*
- `query S`:  freaking ·  Mostly ·  HUGE ·  Ironically ·  Somehow ·  looming ·  Basically ·  badass  *(init:  freaking ·  hopefully ·  supposedly ·  understandably ·  unfortunately)*
- `query S_z`: +. · !. · !, · +++ ·  Reggie · !!!\n · WARNING ·  />  *(init: connecting ·  interviewing ·  interviewed ·  giveaways ·  disrespectful)*
- `query R`:  the · ouce ·  any ·  it ·  this ·  our · gether ·  Team  *(init: abe · 【 · ———— ·  both · ather)*
- `query R_z`:  the ·  any ·  it · ouce ·  a ·  this ·  Operation ·  Visual  *(init: 【 · abe · ———— · imu ·  both)*

**Top keys:**

-  earn cryptocurrencies, firewood.⏎⏎⏎2. What is⟪ Pre⟫search?⏎⏎
-  had originally been used by other compilers, aside from⟪ QB⟫. It
-  "Tru Society" and their clothing line "⟪Auf⟫stand".
- ) -- 12/26/2012 --⟪ Mart⟫ell Brothers
-  continue the series on game writing on Wednesday, yet⟪ Chuck⟫ Wendig
-  roar⏎A few black feathers landed on top of⟪ Vent⟫us,
-  a place for both concepts, but a place like⟪ Chuck⟫ E.
- .)⏎⏎This is mostly a smartass way of saying⟪ Kid⟫ Taylor got

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Through blockchain technology, and with Artificial Intelligence⟦,⟧  →  wood.⏎⏎⏎2. What is⟪ Pre⟫search  (0.45, h11)
- .6 billion in debt and investors thanked⟦ ⟧  →   the biggest difference between EA and⟪ Activ⟫ision  (0.29, h11)
-  application.⏎⏎More information can be found at⟦⏎⏎⟧  →   announce the launch of their ⟪Ind⟫ieg  (0.16, h11)
-  Monkey Live and put on an outstanding performance⟦.⟧  →   the past two weeks alone,⟪ Tr⟫u  (0.17, h11)
-  list of possible side-effects and cautions⟦.⟧  →   see how you get on with⟪ par⟫acet  (0.24, h11)
- andsons4with him for over sixteen⟦.⟧  →   farmed seafood, etc.⏎⏎⟪ha⟫ag  (0.21, h11)

#### L14 kv5 c120 (head h11) — work 0.028, rate 0.845 | cos(k, init)=0.22, cos(q, init)=0.52, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`:  abound ·  kinda ·  amidst ·  deflect ·  opted ·  oft ·  adorn ·  esp  *(init:  att · Tac · At · _att · Att)*
- `key S_z`:  accr ·  incl ·  esp ·  adap ·  enrol ·  conj ·  upd ·  imb  *(init: _att · vac · Tac ·  att · (att)*
- `key R`:  both · wards · itionally · gether ·  those ·  &# ·  either ·  their  *(init: semblies · way · ynchronously · pects · gether)*
- `key R_z`: wards · gether · itionally ·  both ·  those · loading ·  BOTH · WARDS  *(init: ynchronously · semblies · way ·  Beau ·  {\n)*
- `query S`:  abound ·  angst ·  blatantly ·  solidarity ·  onslaught ·  clums ·  basically ·  squarely  *(init:  manuscripts ·  recruitment ·  Volunteers ·  gentleman ·  investigations)*
- `query S_z`:  Closure · ToggleButton · CallBack ·  Kemp ·  bgcolor · .Panel ·  Lawson ·  Lair  *(init:  membres ·  Sutton ·  Denn ·  Gunn ·  circumcision)*
- `query R`:  at ·  the ·  across ·  without ·  in ·  with ·  from ·  against  *(init: iming ·  Association ·  per ·  under · Association)*
- `query R_z`:  at ·  without ·  in ·  across ·  the ·  from ·  with ·  against  *(init:  Association ·  under ·  per · iming · Association)*

**Top keys:**

-  year’s Master of Man, hence the similar title⟪.sm⟫oke⏎⏎
-  head did not bump into anything.⏎I am disappointed⟪ due⟫ to the
-  of visitors in return for attracting your attention vaguely (⟪ok⟫, if
- 1 or 2. Being broke is no joke⟪ haha⟫⏎6
-  disorders - Alzheimer’s disease and Parkinson’s disease -⟪ stem⟫ from the
-  with the family segment are those that appeal to parents⟪ fr⟫st by
-  ⏎      had originally been used by other compilers,⟪ aside⟫ from QB
- -type headache, a doctor's examination will be normal⟪ apart⟫ from the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ?)⏎Can't really pick a favorite childhood⟦ book⟧  →  . Being broke is no joke⟪ haha⟫⏎  (0.61, h11)
-  are entirely different animals. –  Shel⟦agh⟧  →   –  chrisaycock⟪ Jan⟫   (0.97, h11)
-  a headache is present).⏎Tests are not⟦ needed⟧  →   doctor's examination will be normal⟪ apart⟫ from  (0.50, h11)
-  tifying with and catering to their family⟦ needs⟧  →   are those that appeal to parents⟪ fr⟫st  (0.52, h11)
-  development can dispense with such men;⟦ thanks⟧  →   dispense with such men;⟪ thanks⟫ to  (0.78, h11)
- . significant amounts of sport or strenuous⟦ activity⟧  →   activity, walking or standing work⟪ e⟫.g  (0.23, h11)

#### L14 kv5 c119 (head h10) — work 0.025, rate 0.851 | cos(k, init)=0.31, cos(q, init)=0.69, cos(k, q)=+0.45

**Lens reads (trained; init in parentheses):**

- `key S`:  field ·  area ·  areas ·  document ·  market ·  fields ·  Team ·  project  *(init: edar · ema ·  cp · emin ·  tc)*
- `key S_z`:  field ·  fields · _PROCESS ·  Hardware ·  documents ·  Fields · Target ·  Target  *(init: edar · ema · .wp · ea · ği)*
- `key R`:  while ·  as ·  and ·  since ·  with ·  hence ·  unless ·  without  *(init:  but ·  which ·  or ·  and ·  etc)*
- `key R_z`:  as ·  since ·  with ·  while ·  without ·  and ·  unless ·  hence  *(init:  but ·  which ·  and ·  or ·  though)*
- `query S`:  abound ·  vehement ·  petty ·  hypocrisy ·  angst ·  blatantly ·  debacle ·  badass  *(init:  petty ·  badass ·  kinda ·  ppl ·  vehement)*
- `query S_z`:  twenties ·  mocker ·  Beirut ·  berth ·  Embassy · iffies · mess ·  hypocrisy  *(init:  menuItem ·  elo ·  Micha ·  mj ·  nodeName)*
- `query R`:  and ·  since ·  as ·  because ·  whereas ·  while ·  which ·  with  *(init:  etc ·  whereas ·  which ·  namely ·  but)*
- `query R_z`:  and ·  since ·  as ·  because ·  which ·  with ·  whereas ·  but  *(init:  whereas ·  which ·  namely ·  but ·  albeit)*

**Top keys:**

-  off on Sunday August 18, 2013⟪,⟫ with Disney
-  a companion piece to last year’s Master of Man⟪,⟫ hence the
-  there has to be an analysis of the root causes⟪,⟫ otherwise we
-  and everything. That's more natural for video discovery⟪,⟫ because it
-  2 The Complete Reference source index counter each time⟪,⟫ the view
- 5.⏎⏎All posts will be moved to my tumblr⟪ page⟫:⏎⏎Please
- . They have been dubbed “the natural Clomid⟪,”⟫⏎   
- 's responses called out in each section of the⟪ article⟫. I

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- chooseTarget) takes only about 97⟦ seconds⟧  →  ) takes only about 97⟪ seconds⟫.  (0.40, h10)
-  Jesus would be returning in the next few⟦ years⟧  →   be returning in the next few⟪ years⟫,  (0.64, h10)
-  So far, the weakest book in the⟦ series⟧  →  , the weakest book in the⟪ series⟫.  (0.61, h10)
-  melodies between the girls hurt my ears a⟦ lot⟧  →   melodies between the girls hurt my⟪ ears⟫ a  (0.23, h10)
-  parent company decided to shut down Google+⟦ entirely⟧  →   decided to shut down Google+⟪ entirely⟫.⏎⏎  (0.28, h10)
-  closer again in the late 1950⟦s⟧  →   in the late 1950⟪s⟫ following  (0.32, h10)

### L14 kv6

#### L14 kv6 c63 (head h12) — work 0.038, rate 0.851 | cos(k, init)=0.29, cos(q, init)=0.60, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`:  being ·  Being ·  Was · being ·  having ·  be ·  Were ·  Has  *(init:  the · —the · the · -the · The)*
- `key S_z`: _was ·  是 · 为 ·  Has · 是 · が · .did · does  *(init:  the · the · -the · ,the · The)*
- `key R`:  &# ·  sheer ·  ensuing · ustin · htub ·  supposedly · ât · iland  *(init:  same ·  newest ·  opposite ·  latest ·  oldest)*
- `key R_z`:  sheer ·  supposedly ·  historically · olo · htub ·  presumably ·  @[ · ât  *(init:  newest ·  opposite ·  latest ·  smallest ·  same)*
- `query S`:  largely ·  vastly ·  abound ·  arguably ·  staunch ·  wholly ·  rampant ·  purely  *(init:  largely ·  frankly ·  arguably ·  staunch ·  burgeoning)*
- `query S_z`:  tame ·  palate ·  passe ·  despite ·  deemed ·  staunch ·  deem ·  suffice  *(init:  peaks ·  heel · -faced ·  brings ·  weer)*
- `query R`:  convention ·  conc ·  pret ·  end ·  entire ·  whole ·  res ·  natural  *(init:  ab ·  res ·  word ·  unw ·  labor)*
- `query R_z`:  end ·  convention ·  pret ·  conc ·  res ·  natural ·  setting ·  whole  *(init:  res ·  com ·  convention ·  passage ·  far)*

**Top keys:**

-  has been on rampage with his music career. Just⟪ the⟫ past two
- , the view that she is accustomed to seeing in⟪ the⟫ mirror.
-  to rent apartments to black people, or the time⟪ be⟫ brought women
-  Family dining has changed dramati- cally over⟪ the⟫ past 
-  take military training course⏎⏎With the enthusiastic support of⟪ the⟫ Saskatchewan government
-  to prioritize cybersecurity and data privacy.⏎⏎Looking back at⟪ a⟫ couple of
-  also tends to involve the countries most at risk from⟪ the⟫ calamitous
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  bit of faux-gravitas that has⟦ the⟧  →   faux-gravitas that has⟪ the⟫ added  (0.81, h12)
-  rationally at all. It is truly⟦ the⟧  →   at all. It is truly⟪ the⟫ most  (0.62, h12)
-  whirlwind of agitation. The agitation is⟦ the⟧  →   of agitation. The agitation is⟪ the⟫ agitation  (0.63, h12)
-  brokers org Peters and Ploog on⟦ the⟧  →   Peters and Ploog on⟪ the⟫ social  (0.84, h12)
-  over and talk and what not, in⟦ the⟧  →   talk and what not, in⟪ the⟫ middle  (0.84, h12)
-  The female who is so clueless that⟦ the⟧  →   who is so clueless that⟪ the⟫ guy  (0.68, h12)

#### L14 kv6 c11 (head h13) — work 0.036, rate 0.845 | cos(k, init)=0.36, cos(q, init)=0.52, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`:  packet ·  cornerstone ·  workflow ·  spotlight ·  onstage ·  barrage ·  spreadsheet ·  surfaced  *(init:  fitted ·  usage ·  utilized ·  cater ·  crafted)*
- `key S_z`: (weather · (fixture · _purchase · (surface · particle ·  projectile ·  predictor ·  waypoint  *(init:  fitted ·  cater ·  fittings ·  mattered ·  usage)*
- `key R`: fully ·  &# · mates ·  `` · lessly · &# · Figure · <![  *(init: @author · tog · fully · <![ ·  mieux)*
- `key R_z`: fully · mates · lessly · Figure · led ·  &# ·  Figure · istically  *(init: @author · tog · <![ ·  mieux ·  synonym)*
- `query S`:  abound ·  vastly ·  rampant ·  onslaught ·  largely ·  tourist ·  blatantly ·  vehement  *(init:  nowadays ·  dictates ·  basically ·  thereafter ·  abound)*
- `query S_z`:  valley ·  obedience ·  erotica · _artist ·  territory ·  textarea ·  arsenal · ProcessEvent  *(init:  mantle · .are ·  estar ·  arsenal ·  Mistress)*
- `query R`:  of ·  under ·  and ·  fraction ·  also ·  for ·  located ·  bearing  *(init:  capable ·  able ·  located ·  placed ·  also)*
- `query R_z`:  of ·  and ·  under ·  for ·  also ·  to ·  fraction ·  located  *(init:  capable ·  located ·  able ·  placed ·  designed)*

**Top keys:**

- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
-  one looks clearly different.⏎⏎He must be from the⟪ Leader⟫ class.
-  to thrive due to the abundant supply of cheap timber⟪ paired⟫ with relatively
-  Luna Moth, Megan McCarty141.jpg⏎⟪Act⟫ias l
-  this feature may be one of the best uses of⟪ game⟫ mechanics online
- anium could have seen this when he decided to play⟪ king⟫ of the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 500). Nowhere does the National Safety⟦ Council⟧  →   from salmonella.” The FDA⟪ states⟫ that  (0.47, h13)
- . Be cautious in picking inadequate ones as⟦ it⟧  →   cash for pointless supplies that you⟪ donor⟫ actually  (0.56, h13)
-  song this one is!  Hobo⟦ Brazil⟧  →  . Hobo Brazil (Brazil⟪ edition⟫ only  (0.13, h13)
-  issues, but few realize that Andre Eth⟦ier⟧  →   been atrocious. The Dodgers⟪ rank⟫ dead  (0.34, h13)
-  brain stem(diancephalon).⏎⏎The⟦ cortex⟧  →  .⏎⏎The brain has three main⟪ areas⟫:  (0.75, h13)
-  says. "Overall, the willingness of⟦ restaurants⟧  →   kid friendly." Indeed, restaurant⟪ operators⟫ f  (0.09, h13)

#### L14 kv6 c120 (head h13) — work 0.031, rate 0.857 | cos(k, init)=0.45, cos(q, init)=0.69, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  cornerstone ·  ticket ·  packet ·  participant ·  portrayal ·  asset ·  connection ·  weapon  *(init: \tmessage ·  message · measurement · (character ·  measurement)*
- `key S_z`: (prediction · .Region ·  Dimension · .Track ·  waypoint ·  Expense ·  Calculation · (fixture  *(init: (topic · measurement · (course · message · ,time)*
- `key R`: less · mates · able · mate · sto · lessness · -of · (s  *(init: .googleapis · osate · matic · sto · less)*
- `key R_z`: mates · less · mate · able · sto · -of · lessness · ability  *(init: .googleapis · osate · -oriented · -based · matic)*
- `query S`:  freaking ·  somehow ·  Somehow ·  aka ·  basically ·  supposedly ·  Mostly ·  Basically  *(init:  freaking ·  looming ·  basically ·  unfortunately ·  purely)*
- `query S_z`:  in ·  for · 】, · ，在 ·  • ·  from · Including · .  *(init:  civilian ·  semua ·  homemade ·  freaking ·  sebuah)*
- `query R`:  the ·  any ·  some ·  these ·  an ·  those ·  a ·  what  *(init:  technological ·  physical ·  discrete ·  regional ·  multim)*
- `query R_z`:  the ·  any ·  some ·  those ·  an ·  these ·  what ·  a  *(init:  technological ·  physical ·  discrete ·  regional ·  multim)*

**Top keys:**

- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
-  this feature may be one of the best uses of⟪ game⟫ mechanics online
-  examining the vari- ables described above in the⟪ Area⟫ arrangement.
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
-  time and space in pro sports. He's a⟪ journey⟫man from
-  feels like a colic. Most often, sudden⟪ meal⟫-time swelling
-  heights beyond imagination. Tru Def and Trevoy⟪ Pointer⟫ have put
- A screen starts up before my eyes, and my⟪ field⟫ of vision

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  is in favor of taking down the police⟦?⟧  →   crime and lawless behavior?⟪ Definition⟫ of  (0.63, h13)
-  probably best to see how you get on⟦ with⟧  →   note: you should not take⟪ pain⟫kill  (0.26, h13)
- atha. In the case of the Tibetan⟦,⟧  →  ymology of śamatha and⟪ shine⟫y  (0.61, h13)
-  way that I think it should be shifted⟦.⟧  →   from the importance of branding and⟪ culture⟫.  (0.36, h13)
- . Hobo Brazil (Brazil edition only⟦)⏎⟧  →   6:12 am⏎⏎⏎⟪Track⟫ Listing  (0.62, h13)
-  their 40s or 50s⟦.⏎⟧  →  ria Hypothyroidism⏎⟪Drug⟫ intoxic  (0.21, h13)

#### L14 kv6 c73 (head h12) — work 0.021, rate 0.881 | cos(k, init)=0.64, cos(q, init)=0.75, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`: Ti · Imm ·  illumin · Mo ·  moi ·  Ti ·  Mo ·  (?)  *(init: /\n\n\n · Description ·  illustration · (result · letion)*
- `key S_z`: Ti ·  demi · TM · enti ·  기 · Imm · lz · lio  *(init: -demo · riterion · demo · letion · reaction)*
- `key R`: 200 · ially · istic · ACP · ubi · ¼ · ely · ½  *(init: 1 · 19 · 28 · ally · 200)*
- `key R_z`: 200 · ACP · 28 · ially ·  Territory · istic · ologically · ANK  *(init: 19 · 28 · 11 · 200 · 12)*
- `query S`:  staunch ·  blatantly ·  freaking ·  angst ·  resides ·  squarely ·  protr ·  openly  *(init:  Emm ·  Đ ·  Cro ·  Ez ·  Doesn)*
- `query S_z`:  Didn ·  Guid ·  Cros ·  Osw ·  Surv ·  sw ·  Int ·  Imm  *(init:  Cros ·  Emm ·  Osw · Dep ·  Clim)*
- `query R`: nt · amp · ots · uf · ost · IRC · ef · w  *(init: amp · 1 · 2 · an · 3)*
- `query R_z`: nt · amp · ef · ^n · IRC · uf · utor · uest  *(init: amp · nt · 1 · an · 2)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  he got bought out. In our case of circa⟪ ⟫2009
-  means well trained up on this because this is my⟪ ⟫1st
- ants.com/what-is-backcasting-and-difference⟪-⟫forecasting
- 's do it!' and then it happened". ⟪⏎⏎⟫Two guys
- tona wa Wakatte Kurenai January⟪ ⟫19,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  invokes (chooseTarget) takes only about⟦ ⟧  →  chooseTarget) takes only about⟪ ⟫97  (0.43, h12)
-  part of a single genus comprising only about⟦ ⟧  →   a single genus comprising only about⟪ ⟫100  (0.94, h12)
-  the Dow Jones industrial average plunged more than⟦ ⟧  →   Jones industrial average plunged more than⟪ ⟫572  (0.76, h12)
-  that now has 65K views and⟦ ⟧  →   his upcoming album that now has⟪ ⟫65  (0.53, h12)
-  against Russia, announced it would be sending⟦ ⟧  →  , announced it would be sending⟪ ⟫200  (0.75, h12)
-  on food is rated at 1 in⟦ ⟧  →   choking on food is rated at⟪ ⟫1  (0.49, h12)

### L14 kv7

#### L14 kv7 c120 (head h14) — work 0.051, rate 0.854 | cos(k, init)=0.46, cos(q, init)=0.59, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`:  Mack ·  Tig ·  Busty ·  Psy ·  Mega ·  Pav ·  Bos ·  Palm  *(init:  elf · Florida ·  Oracle ·  Elves ·  blackjack)*
- `key S_z`:  Benz ·  Hak ·  TAM · FFFFFFFF ·  FIR ·  Hag ·  Hoch ·  Psy  *(init:  firefox ·  ELF ·  blackjack ·  Elves ·  flatten)*
- `key R`: /OR ·  whole ·  fois ·  ® · ecessarily · idge · foot ·  \u200b  *(init:  mismo · pedia · rames · /OR ·  mur)*
- `key R_z`: /OR ·  fois ·  ® · ecessarily ·  whole · icularly · foot · cluding  *(init:  mur · _ENCODING · _OK ·  mismo · _RO)*
- `query S`:  largely ·  rampant ·  arguably ·  blatantly ·  abound ·  supposedly ·  frankly ·  wholly  *(init:  freaking ·  questionable ·  supposedly ·  hopefully ·  allegedly)*
- `query S_z`:  beberapa ·  wage · -wage ·  mutually ·  fines ·  curtain ·  liberties ·  wasting  *(init:  hairstyle ·  nominate ·  misconception ·  controversy · pause)*
- `query R`:  foreign · ét ·  near ·  both ·  hearing ·  male ·  certain ·  straight  *(init: 中国 · ———— · puts · .facebook ·  the)*
- `query R_z`:  foreign ·  near ·  hearing ·  both ·  quel ·  plant ·  certain ·  drag  *(init: puts · 中国 · imu ·  Python · gis)*

**Top keys:**

-  primates and rabbits have suggested the feasibility of an⟪ Binary⟫ trading brokers
-  song that IS tied to the series and is about⟪ Rock⟫ Lee (
-  you? Probably you were under the influence of a⟪ Uran⟫us transit
-  done.⏎⏎⏎If we equate teaching and learning in⟪ HE⟫ to a
-  LinkedIn.⏎⏎The best way to appreciate the value of⟪ End⟫orsements
- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
- ⏎⏎Last quarter I pointed out the biggest difference between⟪ EA⟫ and Activ
- .)⏎⏎This is mostly a smartass way of saying⟪ Kid⟫ Taylor got

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- €™s no doubt that may people are⟦ trying⟧  →   way to appreciate the value of⟪ End⟫orse  (0.60, h14)
-  your authentic self is going to be disrupted⟦ under⟧  →   a Uranus transit. When⟪ Uran⟫us  (0.14, h14)
-  side main).  Listening to this though⟦ fits⟧  →   to the series and is about⟪ Rock⟫ Lee  (0.43, h14)
-  increasing the amount of production. The initial⟦ costs⟧  →   being acquired by a larger company⟪.G⟫u  (0.25, h14)
-  has a direct impact on all sectors,⟦ and⟧  →  wood.⏎⏎⏎2. What is⟪ Pre⟫search  (0.46, h14)
-  trading brokers in usa vaccine, but as⟦ yet⟧  →   have suggested the feasibility of an⟪ Binary⟫ trading  (0.46, h14)

#### L14 kv7 c24 (head h15) — work 0.035, rate 0.837 | cos(k, init)=0.41, cos(q, init)=0.61, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  belong ·  booth ·  belongs ·  unfortunately ·  actually · ’ve ·  thankfully ·  believes  *(init: RL · BS · SL · LIN · lin)*
- `key S_z`: rapped ·  belongs · tables · passes ·  represents ·  providers · angles · _except  *(init:  clauses · angles · les · els · lish)*
- `key R`: \xa0 · \xa0\n · ...\n\n · \ufeff · isters · sy · ...( · \xa0\xa0  *(init: L ·  afraid · ansk ·  an · igon)*
- `key R_z`: .NET · sy ·  trick · isters · Please · \ufeff ·  overwhelming · \xa0  *(init:  keeper ·  shown · L ·  afraid · .len)*
- `query S`:  frankly ·  somehow ·  purely ·  rightfully ·  solely ·  sheer ·  supposedly ·  somewhat  *(init:  deemed ·  frankly ·  solicit ·  detergent ·  garnered)*
- `query S_z`:  bile ·  iface ·  pais ·  convent ·  unfore ·  isNew ·  pne ·  lith  *(init: ("<? · (os ·  bart ·  "<? · “So)*
- `query R`: …” · \n\n · \n · \xad · \\_ · \n\n\n\n\n\n · ...) ·  […]\n\n  *(init: …” · ).\\ · ."\\ · ”). ·  ‘)*
- `query R_z`: …” · \\_ · \n\n · \n\n\n\n\n\n · \n · ...) · \xad ·  ‘  *(init: ).\\ · …” · ."\\ · ”). · ,\\)*

**Top keys:**

-  of this Issue⏎⏎⏎Page 29 of 75⟪⏎⏎⟫2 
- , then share those videos with their friends.⏎⏎"It⟪'s⟫ kind of
-  Page⏎⏎Ad blocker interference detected!⏎⏎⏎⏎Oh boy.⟪ Its⟫ a disaster
-  information on sustainable seafood in the US, they are⟪ “⟫maintained
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
- 8⏎⏎Kid Taylor is Hall on wheels...⏎⏎It⟪'s⟫ almost as
-  combined with an auditory phantasm; it⟪ is⟫ the worst
-  find the real problems affecting the Dodgers.⏎⏎While it⟪'s⟫ true that

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  curious how this track would do. ⟦ I⟧  →   first double A-side, I⟪ was⟫ curious  (0.18, h15)
-  Each location features a schedule and score board⟦ that⟧  →  ⏎⏎FALL 2014⟪⏎⏎⏎⟫Issue  (0.46, h15)
-  living.⏎⏎Now that those details are out⟦ of⟧  →   living.⏎⏎Now that those details⟪ are⟫ out  (0.11, h15)
-  and far between, but were just enough⟦ to⟧  →   the other four. There was⟪ just⟫ a  (0.12, h15)
-  "And people hate it. Google is⟦ really⟧  →   people hate it. Google is⟪ really⟫ amazing  (0.14, h15)
- ⏎⏎Salivary stones are present in⟦ about⟧  →  Select Page⟪⏎⏎⟫Sal  (0.60, h15)

#### L14 kv7 c100 (head h15) — work 0.035, rate 0.864 | cos(k, init)=0.60, cos(q, init)=0.91, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`: ‘s ·  ^^ · dna · \u200b\u200b · ´s ·  decidedly ·  gladly · :)\n  *(init: 60 · 600 · Du · Gu · Tur)*
- `key S_z`: :)\n ·  ^^ · dna · ✔ · resa · tsx · xEA · ^^  *(init: _you · Viet ·  Tou · jure · _CPU)*
- `key R`: \xa0 ·  be · kers · iling · ilers ·  eject · unes · adv  *(init: arde ·  be · ât ·  berlin · ying)*
- `key R_z`:  be ·  give · iling · kers ·  eject ·  offer ·  regenerate · unes  *(init:  be · arde ·  berlin · ât · atchet)*
- `query S`:  stuff ·  thankfully ·  everything ·  everyone ·  itself ·  something ·  everybody ·  yeah  *(init:  everyone ·  stuff ·  everything ·  everybody ·  something)*
- `query S_z`:  repaint ·  remedies ·  remembering ·  smells ·  remembers ·  brightness ·  maker ·  makers  *(init:  remembering ·  remembers ·  maker ·  makers ·  repaint)*
- `query R`: .\n\n · .\n · ).\n\n · ).\n ·  .\n\n · ".\n\n · ().\n · ".\n  *(init: .\n\n · .\n · ).\n\n ·  .\n\n · '.\n\n)*
- `query R_z`: .\n\n · .\n · ).\n\n · ).\n · ".\n\n · ,.\n\n · !.\n\n · '.\n\n  *(init: .\n\n · .\n · ).\n\n · ).\n · '.\n\n)*

**Top keys:**

-  blockchain technology, and with Artificial Intelligence, it tries⟪ to⟫ introduce changes
-  restaurant owner that the risk of illness is small,⟪ can⟫ be a
-  was the ideal location for Guillermo’s Furniture Store⟪ to⟫ thrive due
-  for "Martell TV", a free mobile application⟪ to⟫ allow Youtube
-  the needed health-related metrics. Sadly, this tends⟪ to⟫ happen in
-  a buyer’s offer is reasonable.⏎⏎The process can⟪ also⟫ help you
-  and Sons⏎⏎Making a living off of fishing seems⟪ to⟫ be an
-  how it works and I want to use my knowledge⟪ to⟫ shift culture

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  in a new and exciting adore you have⟦ already⟧  →   emotional response noticed in the chart⟪ can⟫ often  (0.17, h15)
-  to find a way to work around Eth⟦ier⟧  →   on defense, the Dodgers appear⟪ to⟫ have  (0.09, h15)
-  sports. He's a journeyman from⟦ here⟧  →   with his super thick cranium⟪ could⟫ have  (0.20, h15)
-  to manipulate their mobile device like a traditional⟦ TV⟧  →   HD TVs, allowing the user⟪ to⟫ manipulate  (0.14, h15)
-  milked from the duct and the gland⟦ area⟧  →   then fevers and chills⟪ may⟫ be  (0.25, h15)
-  a way out of low-paying part-time⟦ jobs⟧  →  -income, working-class youth who⟪ would⟫ otherwise  (0.21, h15)

#### L14 kv7 c34 (head h15) — work 0.032, rate 0.879 | cos(k, init)=0.66, cos(q, init)=0.90, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`: ® ·  anymore · ™ ·  many ·  also ·  folks ·  understandably ·  now  *(init: ?>\n\n · ."""\n\n · ."\r\n · ."""\n · **\n\n)*
- `key S_z`:  ¦\n\n · \xa0\n · .*\n · =\n · *</ · .*\n\n ·  já · ”\n  *(init:  ?>\n\n · •\n\n · ++)\n · ♪\n\n · >";\n\n)*
- `key R`: \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0 · \xa0\xa0\xa0 · \xa0\xa0\xa0\xa0 · \xa0\n · \xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0 · How  *(init:     · The · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · What · \xa0\xa0\xa0\xa0\xa0\xa0\xa0)*
- `key R_z`: \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0\xa0 · How · \xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0\xa0\xa0 · The ·     · Originally  *(init:     · What · The · If · How)*
- `query S`:  stuff ·  awhile ·  angst ·  weird ·  freaking ·  priceless ·  pictured ·  \xad  *(init:  stuff ·  priceless ·  nasty ·  itself ·  somehow)*
- `query S_z`: hp · ¾ · 》 · 造 · Movie · 户 · .jpg ·  Usage  *(init:  mover · 造 ·  cares ·  movers ·  sund)*
- `query R`: \n · \n\n · \n\n\n\n · \r\n · \n\n\n · \xa0\n · "\n\n · "\n  *(init: \n · \n\n · \r\n · \n\n\n · \n\n\n\n)*
- `query R_z`: \n\n · \n · \n\n\n\n · \r\n · )\n\n · '\n · "\n · \n\n\n  *(init: \n · \n\n · \n\n\n\n · \r\n · \n\n\n)*

**Top keys:**

-  together, so don't let this article discourage you⟪!⏎⏎⟫So You
- Information on the use of egg whites in cocktail recipes⟪⏎⏎⟫Raw eggs
-  Abcede, Senior Editor/Tobacco, CSP⟪⏎⏎⟫Jim Fisher
- August 3, 2013) - News⟪ -⏎⟫Switch Lights
-  (edit: I failed you, I’m sorry⟪)⏎⟫Short note
-  Free Speech, and Other Things People Don't Get⟪⏎⏎⟫By William
- ?⏎⏎Five things business owners need to know about valuation⟪⏎⏎⟫Read time
- ⏎⏎By Peter J. Wampler, PhD⟪⏎⟫In Cre

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  their dreams as they chase their own.⟦ ⟧  →   and then it happened". ⟪⏎⏎⟫Two  (0.91, h15)
-  This is asset management for your data.⟦ ⟧  →   innovative, and insightful decision-making⟪.⏎⏎⟫For  (0.21, h15)
-  of Living in a Solar-Powered Tiny⟦ House⟧  →  't let this article discourage you⟪!⏎⏎⟫So  (0.33, h15)
- 700 kilojoules (kJ).⟦ ⟧  →   to read our full website disclaimer⟪.⏎⏎⟫Calculate  (0.11, h15)
-  sidelines. More groanworthy amusement.⟦ ⟧  →  4 is such a compelling show⟪⏎⏎⟫Let  (0.31, h15)
- 8” when fully extended.⏎⏎IKEA⟦ fun⟧  →  Simple Adjustable Standing Desk⟪⏎⏎⟫The  (0.23, h15)

