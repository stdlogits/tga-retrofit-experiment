# Stage 4 Unit Cards: allenai/olmicro-810m-base — `dga_native_b0_s4k`

Frozen pre-norm SiLU DGA (NoPE), 64 held-out DCLM docs. Each featured unit shows its S-lens & R-lens weight reads (trained vs. ICA init, with cosines in the residual metric), its top key firings `⟪ ⟫`, and its top attention events `⟦query⟧ → ⟪key⟫`.

## Per-layer population summary (student forward pass)

| layer | firing rate (z > b) | key PR | work PR |
|---|---:|---:|---:|
| L4 | 0.496 | 17.4 | 26.6 |
| L9 | 0.485 | 17.7 | 21.2 |
| L14 | 0.483 | 18.4 | 27.4 |

## Featured units (top by work share per KV head)

### L4 kv0

#### L4 kv0 c64 (head h1) — work 0.064, rate 0.602 | cos(k, init)=0.31, cos(q, init)=0.59, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  inventions ·  fashionable ·  obsession ·  similarities ·  hypocrisy ·  craftsmanship ·  popularity ·  Developing  *(init:  surveillance ·  pillar ·  mentor ·  patents ·  specialized)*
- `key S_z`:  inventions ·  fashionable ·  subdued ·  produit · scopy · ocrisy ·  Localization · transparent  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: : · :\n · :\n\n ·  and · entre ·  ( · :" · ,  *(init: iod ·  (+ · ® · /C · ize)*
- `key R_z`: : · :\n · , · :\n\n ·  and ·  ( · :. · entre  *(init:  (+ · /C · iod ·  (- · ®)*
- `query S`:  short ·  soon ·  months ·  night ·  full ·  month ·  later ·  dark  *(init:  powerful ·  weeks ·  shimmer ·  colourful ·  powers)*
- `query S_z`:  short ·  full ·  months ·  own ·  days ·  way ·  dark ·  night  *(init:  powerful ·  onto ·  powers ·  freely ·  weeks)*
- `query R`: .ht ·  during ·  against · duit · -mode ·  someone · -production ·  participants  *(init:  his ·  &, · semi · &, · ops)*
- `query R_z`:  during · .ht ·  against · -mode · .After · -production · duit ·  that  *(init: &, ·  &, · semi ·  , · __,)*

**Top keys:**

-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
-  211 October / November 2009⏎⏎Exp⟪elled⟫ from its
-  to talk about some trends we're seeing.⏎⏎On⟪ Risk⟫⏎⏎Last
-  worth?⏎⏎Five things business owners need to know about⟪ valuation⟫⏎⏎Read
- . HADOOP-1269⏎⏎DFS Scal⟪ability⟫: nam
-  take si and what dosage?⏎⏎I have really long⟪ cycles⟫ at the
-  a compelling show. Yes, it is the train⟪ wreck⟫ that happens
- 6⏎⏎Twenty-Nine Medical Causes of “Sch⟪izophren⟫ia”⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a mixture of 60 litres, the⟦ ratio⟧  →  Aptitude - All⟪igation⟫ Or  (0.73, h1)
- ' Indiegogo project is asking for⟦ $⟧  →   launch of their Indieg⟪ogo⟫ project  (0.38, h1)
- therapy⏎⏎Four Noble Truths⏎N⟦oble⟧  →   and psychotherapy⏎⏎Four Noble⟪ Truth⟫s  (0.48, h1)
- , the first of many dominoes⟦ begins⟧  →  , the first of many dom⟪ino⟫es  (0.70, h1)
- ) - News -⏎Switch Lights⏎⏎The⟦ lights⟧  →  3) - News -⏎Switch⟪ Lights⟫⏎⏎  (0.94, h1)
-  Soya Isoflavones are derived⟦ from⟧  →  Soya Isofl⟪av⟫ones  (0.27, h1)

#### L4 kv0 c58 (head h0) — work 0.029, rate 0.444 | cos(k, init)=0.56, cos(q, init)=0.82, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`: nThe ·  The ·  This · \tthe ·  the · The ·  THE · THE  *(init: tbody · ==========\n · ！” · $")\n · /***************************************************************************\n)*
- `key S_z`:  Chapter · nThe · tbody ·  \u200b\u200b ·  This · _CHARS ·  In · 即  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`:  said ·  saying ·  newer ·  he · "\r\n ·  next · ARC · SA  *(init: pard · eft · lessly · ulary ·  ears)*
- `key R_z`:  said ·  says ·  saying ·  where ·  WHERE · ]\r\n ·  next ·  newer  *(init: pard · eft · /cop · lessly · ulary)*
- `query S`:  soon ·  recently ·  Soon ·  hopefully · Soon ·  pioneer ·  patch ·  presumably  *(init:  recently ·  today ·  car ·  soon ·  mysterious)*
- `query S_z`: ing ·  soon ·  recently ·  Soon ·  migrant ·  fuss · Soon ·  patch  *(init:  recently ·  you ·  car ·  alors ·  are)*
- `query R`:  something · \xa0 · thus · ended ·  thus ·  entirely · -box ·  finally  *(init: \xa0\n ·  something ·  from · \xa0 ·  saying)*
- `query R_z`:  something ·  entirely · ended ·  asking ·  increment · -making ·  essentially ·  gallery  *(init:  something ·  from · -making ·  saying · -specific)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.68, h0)
-  change in your job, such as your⟦ business⟧  →  ⟪Have⟫ you  (0.53, h0)
-  war start.⏎⏎Us china trade war start⟦Did⟧  →  ⟪﻿⟫Us  (0.64, h0)
-  automnnunity Clm Immunol Immun⟦opath⟧  →  ⟪Gain⟫ up  (0.53, h0)
-  militarization / FRFI 211 Oct⟦ /⟧  →  ⟪Col⟫omb  (0.57, h1)
- 19, 2013⏎⏎Filed under⟦:⟧  →  ⟪K⟫ur  (0.52, h1)

#### L4 kv0 c111 (head h1) — work 0.027, rate 0.377 | cos(k, init)=173737472.00, cos(q, init)=0.00, cos(k, q)=-0.12

**Lens reads (trained; init in parentheses):**

- `key S`: The ·  the ·  The · the ·  THE ·  a · There ·  an  *(init: ! · " · # · $ · %)*
- `key S_z`: , ·     ·  a · . · \xa0 · Those ·   ·  an  *(init: ! · " · # · $ · %)*
- `key R`:  thing · есь ·  luck · fits ·  foreseeable · indsight · -) ·  simplest  *(init: -work ·  triple · .compare ·  environmental · place)*
- `key R_z`:  luck · fits ·  pity ·  obvious · indsight ·  nothing ·  happiest ·  thing  *(init: -work ·  out · .compare ·  environmental · paid)*
- `query S`:  gorgeous ·  downtown ·  largely ·  envisioned ·  hopefully ·  colourful ·  charismatic ·  mainly  *(init: ! · " · # · $ · %)*
- `query S_z`:  doorstep ·  glamour ·  sizable ·  envisioned ·  courageous ·  gorgeous ·  cleanly ·  financially  *(init:  quo ·  skeptic ·  moral ·  obsessive · noxious)*
- `query R`:  centered ·  arbit ·  and ·  responsible · ely ·  tw ·  responsibly ·  versus  *(init: ! · " · # · $ · %)*
- `query R_z`:  centered ·  responsible ·  arbit ·  to ·  tw ·  responsibly · .The ·  and  *(init:  affairs · ylv · RESOURCE · dba ·  cosa)*

**Top keys:**

-  now a $1.5 billion dollar franchise.⟪ The⟫ company just
-  advent of Man and India is no aberration.⏎⟪The⟫ Biblical story
- . "You don't understand do you? And⟪ the⟫ world isn
-  the contents of the data structure that it protects.⟪ The⟫ global FS
-  do some construction.⏎⏎Attaching top to bottom⏎⏎⟪The⟫ tricky bit
-  to the average Joe uploading videos to the site.⟪ The⟫ videos can
-  in Atlanta and only two in St. Louis.⟪ The⟫ different counties
- , it is unlikely you would die from it.⟪ The⟫ general consensus

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- owicz notes. "I think there⟦ is⟧  →   notes. "I think there⟪ is⟫ a  (0.49, h1)
-  against suspects, wishing to avoid problems or⟦ a⟧  →  , wishing to avoid problems or⟪ a⟫ return  (0.71, h1)
-  namenode performance. There are quite⟦ a⟧  →  ode performance. There are quite⟪ a⟫ few  (0.38, h1)
-  keep her head down. At least there⟦ was⟧  →   head down. At least there⟪ was⟫ no  (0.24, h1)
- !⏎⏎⏎Saturday, November 8, ⟦201⟧  →   of November 1st ⟪201⟫5  (0.30, h1)
-  great at making user interfaces. I've⟦ been⟧  →   making user interfaces. I've⟪ been⟫ using  (0.30, h1)

#### L4 kv0 c42 (head h0) — work 0.022, rate 0.479 | cos(k, init)=0.56, cos(q, init)=0.71, cos(k, q)=+0.62

**Lens reads (trained; init in parentheses):**

- `key S`:  cows ·  infants ·  toilet ·  mulheres ·  drunken ·  prostitutes ·  sexually ·  murdering  *(init:  happiness ·  drunken ·  poverty ·  sweaty ·  smoker)*
- `key S_z`:  mulheres · ombies · weather · _battery ·  pige ·  toilet ·  humili ·  drunken  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: Their · atem · men · ishops ·  tend ·  (/ · enko · ocity  *(init:  abroad · Their · ometers · WHO · -machine)*
- `key R_z`:  tend · -v · ocity ·  (* ·  AND · atem · lav ·  ($(  *(init:  abroad · WHO · /u · -machine · /em)*
- `query S`:  automobile ·  infants ·  smokers ·  automobiles ·  Muslims · _bill ·  agricultural ·  roadway  *(init:  poverty ·  astronauts ·  happiness · -wage ·  sailors)*
- `query S_z`: _bill ·  smokers ·  Egyptians ·  deserted ·  sociale · -wage · .weather · Eat  *(init: -wage ·  astronauts ·  poverty · _uploaded ·  sailors)*
- `query R`: ”\n ·  \\( · men · aland ·  races ·  and ·  AND · engers  *(init: ild · innen · oppable · -related ·  \\()*
- `query R_z`:  AND ·  \\( ·  races · .record ·  amd · aland ·  and ·  andre  *(init: -related · ild ·  parks ·  \\( · -ins)*

**Top keys:**

-  they typically carry large sums of money and other valu⟪ables⟫. Second
-  horses at religious ceremonies, where the art of love⟪-making⟫ was declared
-  some extremely expensive perfume as a symbol of his upcoming⟪ burial⟫; in
-  has been producing high quality products, mainly chairs and⟪ tables⟫, which
-  The right controls visual-spatial functions such as visual⟪ memory⟫, copying
- -speaker, eighty million people were deprived of independent⟪ thought⟫. It
-  via balance of different activities like translation of new⟪ proteins⟫, ch
-  thoughts are principally an obsessive concern with past, conceptual⟪ization⟫ about the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , since they typically carry large sums of⟦ money⟧  →  �⏎⏎Crimes Against Tour⟪ists⟫⏎⏎  (0.08, h0)
- ) followed by LH (Lutein⟦izing⟧  →  imulating hormone) followed by⟪ LH⟫ (  (0.22, h0)
- .g. farmers, labourers, high⟦-performance⟧  →  . Heavy activity e.g.⟪ farmers⟫,  (0.25, h0)
-  land where queens once copulated with dead⟦ horses⟧  →   queens once copulated with dead⟪ horses⟫ at  (0.94, h1)
- ulsions, irritability, difficulty in⟦ concentrating⟧  →  , irritability, difficulty in⟪ concentrating⟫,  (0.85, h1)
-  principally an obsessive concern with past, conceptual⟦ization⟧  →   obsessive concern with past, conceptual⟪ization⟫ about  (0.46, h1)

### L4 kv1

#### L4 kv1 c58 (head h3) — work 0.105, rate 0.453 | cos(k, init)=0.71, cos(q, init)=0.79, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`:  However · However · Soon ·  enact ·  Well ·  considerably ·  Soon ·  hopefully  *(init: ==========\n · tbody · cid · Integer · eya)*
- `key S_z`: Rather ·  enact · .How ·  Being · >Note ·  How ·  However · However  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`:  also · \xa0 · face ·  ty ·  Also · \ufeff\n\n · \xa0\n · usted  *(init:  literally · face ·  faces · ogram ·  advent)*
- `key R_z`:  also ·  ty · face ·  Also ·  literally · , · \ufeff\n\n ·  pretty  *(init:  literally ·  re ·  just ·  ty ·  Jo)*
- `query S`:  technology ·  WE ·  soon ·  thus ·  very ·  indicates ·  kinds ·  weight  *(init:  car ·  Car · \ttext ·  human ·  Cloud)*
- `query S_z`:  way ·  of ·  type ·  weight ·  we ·  much ·  time ·  TW  *(init:  car ·  Ice · \ttext · \tint ·  Car)*
- `query R`: , ·  to ·  and · ... · \n\n · ...\n\n · \n ·  on  *(init: , ·  and · -rich · 's ·  of)*
- `query R_z`: , ·  to ·  and ·  a · ... ·  on ·  it · -rich  *(init: , · -rich ·  and · 's ·  of)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  manufacturing approach could sell similar products at lower prices.⏎⏎⟪In⟫ addition,
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of
- hi ("concentration") meditation practices.[2]⏎⏎⏎⟪The⟫ Tibetan term
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , I will recommend using PEAR's⟦ Net⟧  →  ⟪Take⟫ the  (0.76, h3)
- ⏎Noble Eightfold Path⏎The⟦ Five⟧  →  ⟪Psych⟫ology  (0.83, h3)
- ogenesis in S. cerevisiae.⟦ e⟧  →  ⟪•⟫ E  (0.62, h3)
-  spirit unfolds in a Montreal choir room at⟦ Muse⟧  →  ⟪Review⟫:  (0.71, h3)
- (). The first method in invoked when a⟦ dat⟧  →  ⟪Uploaded⟫ image  (0.69, h3)
- ⏎Format Type : Mass Market Paperback⏎⟦Number⟧  →  ⟪Read⟫ The  (0.78, h3)

#### L4 kv1 c64 (head h2) — work 0.013, rate 0.528 | cos(k, init)=0.51, cos(q, init)=0.43, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  nearing ·  understandably ·  largely ·  mainly ·  primarily ·  simply ·  admittedly ·  noting  *(init: .EXTRA · غ · ¦wx · tesy · OUGH)*
- `key S_z`: —from ·  awaiting ·  nearing ·  uso ·  menjadi ·  beneath ·  cualquier ·  noting  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: gne · f · &nbsp · gmail · ...\n\n\n · INCT · rir ·  '+'  *(init: god · anno · enia ·  ITS · ripe)*
- `key R_z`: f · .f · gmail · .a · < · .deb · [ ·  '+'  *(init:  concerning · 其 ·  jus ·  Maduro · }$/)*
- `query S`: })\r\n\r\n ·  })\n\n\n · })\n\n\n · ')\r\n\r\n · "\r\n\r\n\r\n · ])\r\n\r\n · "}\n\n · ...\n\n\n\n\n\n  *(init: STIT ·  -*-\n · orget · ้อ · ==========\n)*
- `query S_z`: })\r\n\r\n ·  })\n\n\n · ...\n\n\n\n\n\n · })\n\n\n · "\r\n\r\n\r\n · ]\n\n · )\n\n · ";\n\n\n  *(init: STIT · orget ·  -*-\n · -authored · missive)*
- `query R`: acea · xico · ovid · otron · ?key · +xml · _exc ·  flavours  *(init: sizeof · ,</ · acie · '</ · lays)*
- `query R_z`: acea ·  itertools · _exc ·  gusto · (pe ·  dx ·  stalls ·  Barton  *(init: sizeof · ,</ · treeview · RETURN · \\Php)*

**Top keys:**

- ery Cross Reviews⏎⏎  • Tatiana⏎   ⟪ ⟫2019
-  data loss.⏎⏎share¦improve this question⏎⏎⟪2⟫ Answers 
-  and score board that showcase local high school teams.⟪ Each⟫ month,
-  back to your network in the USA. This will⟪ allow⟫ you to
-  gardeners for their elegant, showy flowers.⟪ Both⟫ are ang
- Oh, but I, babe, I’m so⟪ afraid⟫ I’ll
-  AM⏎⏎Winter in Mumbai is something to celebrate.⟪ To⟫ savour
-  as a means of exchange (often discovery). But⟪ it⟫ differs from

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Find a Lawyer⏎⏎More Options⏎⏎Donald⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.77, h2)
-  materials to sort it out. In the⟦ event⟧  →   sort it out. In the⟪ event⟫ that  (0.74, h2)
-  to take military training course⏎⏎With the⟦ enthusiastic⟧  →   military training course⏎⏎With the⟪ enthusiastic⟫ support  (0.77, h3)
-  both are still absorbing and integrating new immigrants⟦.⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.81, h2)
-  I have spent many hours after my travels⟦ to⟧  →   have visited Haiti four times to⟪ research⟫ clean  (0.85, h3)
-  market now. Similarly, if we use⟦ time⟧  →  -minute tour ×⏎⏎In technical⟪ analysis⟫,  (0.33, h2)

#### L4 kv1 c82 (head h3) — work 0.012, rate 0.575 | cos(k, init)=0.55, cos(q, init)=0.15, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`: اف · /frontend · authorization · 用户名 · tensorflow · ôme · gba · oris  *(init: "}\n\n · ูล ·  })\n\n\n · )'],\n · １０)*
- `key S_z`: ANTE · اف · .MODE · ToMany · /icons · oris · },{" · _WM  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: egov · ilon ·  foll · ITIES ·  WHATSOEVER · xca · _TS ·  observable  *(init: urations ·  Acts · acb · acies · alfa)*
- `key R_z`:  Heller · textures · rad ·  Weber ·  Platt ·  gör · uco · (\'"  *(init: urations · acb · STDOUT ·  Acts · (\'")*
- `query S`:  -*-\n · """\r\n\r\n · """\n · /", · >",\n · ()]\n\n · ูล · '''\r\n  *(init: "}\n\n ·  })\n\n\n · …\n\n\n · ()))\n\n · __)\n\n\n)*
- `query S_z`:  -*-\n · _preferences · IMITER · /", · ':\r\n · """\n · >",\n · ):\r\n  *(init: loo · ?\n\n · "}\n\n · \n\n · .\n)*
- `query R`:  />' · IFO · elon · AYOUT ·   \n\n\n · deps · Behind ·  ']  *(init: ajas · sta · rema · uppies · upa)*
- `query R_z`: >* · _FONT ·  />' ·  Von ·  bog · stacle · AYOUT · }>  *(init: ajas · uppies ·  vd · uppy · sta)*

**Top keys:**

- Buddhism and psychoanalysis⏎Budd⟪h⟫ism and
-  completeness of the information provided by the Daily Intake⟪ Calcul⟫ators.⏎⏎
-  ♥ Dog Lover ♥ Martin⏎    2019⟪-⟫04-
-  surgery. In most females, Gynecomast⟪ia⟫ will find
-  best to see how you get on with paracet⟪am⟫ol first
- .⏎⏎After centereing the frame, I marked⟪ the⟫ holes with
-  tea is Rs. 1615 and the cost⟪ of⟫ 22
-  so I can't really comment on the security aspect⟪ of⟫ it,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  confront lawlessness–we are doomed.⟦ It⟧  →   rationally at all. It⟪ is⟫ truly  (0.58, h3)
-  just waved and went on about it.⟦ But⟧  →   hardly do it now. But⟪,⟫ when  (0.57, h3)
- hism and psychotherapy⏎⏎Four Noble⟦ Truth⟧  →   and psychotherapy⏎⏎Four Noble⟪ Truth⟫s  (0.71, h3)
-  Egypt-Israel Peace Treaty (1979).⏎⏎⟦   ⟧  →   partiality towards Israel.⏎⏎   ⟪ Relations⟫ between  (0.29, h3)
-  of dollars extra so that their children can⟦ take⟧  →   $2,000 to take⟪ military⟫ training  (0.88, h3)
-  2. Being broke is no joke⟦ haha⟧  →   how I did that. haha⟪ So⟫ I  (0.97, h3)

#### L4 kv1 c6 (head h3) — work 0.011, rate 0.422 | cos(k, init)=0.20, cos(q, init)=0.42, cos(k, q)=+0.48

**Lens reads (trained; init in parentheses):**

- `key S`: }))\n\n · ")]\n\n · ']))\n\n · ...]\n\n · ....\n\n · ']\r\n\r\n · '}\n\n · /#  *(init: \r\n\t\r\n ·   \n    \n · \n\n\n\n\n\n\n\n\n · :'\n · \n\t\n)*
- `key S_z`: ': · eps · ...]\n\n · ’: · raquo · ")]\n\n · ."\\ · /extensions  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`:  Uncategorized · -invalid · iad · icens ·  Slee · atrice ·  funct · ('../../  *(init: tram · ECT · quette ·  color ·  Homepage)*
- `key R_z`: //\n\n · (Board · '}\n\n · '\n\n · .ds ·  wart · ']\n\n · .Panel  *(init: ECT ·  Homepage · tram ·  framing ·  framed)*
- `query S`:  humble · heure ·  reluctant ·  therefore ·  ?> ·  nevertheless · letcher · directive  *(init: \n\n\n\n\n\n\n\n\n ·  ]\n\n\n · }\n\n\n\n · ----\n\n · )\n\n\n\n\n\n)*
- `query S_z`: heure · letcher · eps ·  [...] · APPLE · _inside · bef ·  ?>  *(init: \n\n\n\n\n\n\n\n\n · ===========\n · \n\n\n\n\n\n\n\n\n\n\n · ….\n\n · ("""\n)*
- `query R`: ys · ,json · ysi · idy · lew · alcon · nea · IRC  *(init: GRAM · zą · achat · ooky · linky)*
- `query R_z`: ,json · idy ·  urllib ·  brace · _board ·  Ethernet · osomal · ys  *(init: ZR ·  rectangular · GRAM · ooky ·  Most)*

**Top keys:**

-  HADOOP-1269⏎⏎DFS Scalability⟪:⟫ namen
- . (2007). Escherichia coli⟪ Cluster⟫ Evaluation.
-  Cocktails⏎⏎Information on the use of egg whites⟪ in⟫ cocktail recipes
- ⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald Sterling⟪,⟫ Free Speech
- ⏎only $10⏎Minimum option price⏎⏎How⟪ does⟫ binary options
-  that this is a mistake.⏎My prescription for helping⟪ Haiti⟫ is to
-  Endoscopic Salivary Surgery ¦ Salivary⟪ G⟫land⏎
-  OR⏎⏎Center for Problem-Oriented Policing⟪⏎⏎⟫Powerd

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  $10⏎Minimum option price⏎⏎How⟦ does⟧  →  10⏎Minimum option price⏎⏎⟪How⟫ does  (0.34, h2)
- The people who cry, “Defund⟦ the⟧  →  Why “Defund the⟪ Police⟫”  (0.52, h2)
- Last checked : 21 Minutes ago!⏎⏎⟦The⟧  →  on Online⏎⏎⏎⏎Title : The⟪ Fi⟫ery  (0.41, h3)
-  for the materials that you need.⏎⏎House⟦ Ren⟧  →  Home Ren⟪ovation⟫ Ideas  (0.95, h3)
-  period only 2-3 years;⏎⏎⟦G⟧  →  G⟪yn⟫o  (0.75, h3)
-  useful).⏎⏎I come to talk about the⟦ passive⟧  →  Earn⟪ money⟫ …  (0.37, h2)

### L4 kv2

#### L4 kv2 c117 (head h4) — work 0.062, rate 0.648 | cos(k, init)=0.35, cos(q, init)=0.37, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`:  inventions ·  BIG ·  GANG ·  villages ·  rituals · -person ·  ritual ·  skills  *(init:  today ·  guys ·  thankfully ·  tonight ·  hopefully)*
- `key S_z`:  GANG ·  SIGNAL ·  BIG ·  inventions ·  Gang ·  herbal ·  gods ·  Yug  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`:  the · amon · anker ·  on ·  this · ard ·  and ·  each  *(init: \xa0\n ·  \n ·   \n · -box · \xa0)*
- `key R_z`:  the ·  on ·  this · amon · , · ard · anker · -on  *(init:   \n ·  \n · -box · .Department ·   \n\n)*
- `query S`:  sorrow ·  suddenly ·  scared ·  freaking ·  anymore ·  oss ·  chaos ·  guys  *(init:  mentioned ·  fauna ·  \t\n ·  sincerely ·  mainly)*
- `query S_z`:  sorrow ·  oss ·  suddenly ·  freaking ·  reluctantly ·  anymore ·  sinister ·  desperation  *(init:  ∈ ·  \t\n · て · \t \n · 项)*
- `query R`:  param ·  nouveau · ustomer ·  Regular ·  regular ·  pure ·  members ·  sales  *(init: archive ·  [\n\n · [H · bon · +\n\n)*
- `query R_z`:  param ·  making ·  nouveau ·  pure ·  buyer · iquer ·  sales · ustomer  *(init: [H · archive ·  [\n\n · The · [ID)*

**Top keys:**

- 2009⏎⏎Expelled from its Manta military⟪ base⟫ in Ecuador
- . Peak⏎⏎The Problem of Crimes Against Tourists⟪⏎⏎⟫This guide
-  eyes, but what comes into my view is a⟪ woman⟫ crying tears
-  where Huxley discusses the role and use of⟪ propaganda⟫. Specifically
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
- 12/26/2012 -- Martell Brothers⟪ Studios⟫, LLC
- Gandhi, the patron saint of misogynists⟪⏎⏎⟫This article
-  who complete the new Canadian Army Primary Reserve Co-op⟪ Program⟫ will receive

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . of rice is Rs. 572⟦.⟧  →  Aptitude - All⟪igation⟫ Or  (0.90, h4)
- , onions and the true lilies.⏎⏎⏎⟦   ⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.76, h4)
- The people who cry, “Defund⟦ the⟧  →  Why “Defund the Police⟪”⟫ is  (0.29, h4)
-  under the influence of a Uranus transit⟦.⟧  →   influence of a Uranus transit⟪.⟫ When  (0.55, h4)
-  not come across a song that IS tied⟦ to⟧  →   I have not come across a⟪ song⟫ that  (0.23, h4)
-  activities if you have a tension-type headache⟦.⟧  →   coffee - a caffeine withdrawal headache⟪.⏎⟫You  (0.38, h4)

#### L4 kv2 c58 (head h5) — work 0.031, rate 0.382 | cos(k, init)=0.51, cos(q, init)=0.65, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · nThe ·  This · The ·  The · This · \tThe ·  the  *(init: ==========\n · tbody · ！” · $")\n · )'],\n)*
- `key S_z`:  This · This ·  a ·  an ·  this · \tthe ·  A · nThe  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`:  whole ·  latest · oretical ·  latter ·  newer ·  reader · verted ·  slightest  *(init:  “[ ·  “… · éra · ):: · /cop)*
- `key R_z`:  whole · verted ·  saying ·  pretty ·  nose ·  newer ·  gym ·  happily  *(init: /cop · ):: ·  ark ·  Ark · éra)*
- `query S`:  June ·  sheer ·  weeks ·  recently ·  soon ·  pioneer ·  Soon ·  infant  *(init:  soon ·  recently ·  basically ·  weird ·  innocent)*
- `query S_z`:  sheer ·  June ·  sincerely ·  weeks ·  cine ·  soaking ·  forehead ·  temporarily  *(init:  you ·  alors · 的 ·  neatly ·  soon)*
- `query R`: ely · stant ·  term ·  terms ·  and ·  sites · term ·  survival  *(init:  saying · \xa0\n · made ·  precisely ·  stories)*
- `query R_z`: ely · stant · -rich · 347 · WP · 12 ·  sites ·  terms  *(init:  that · made ·  made ·  makes ·  precisely)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ians can solve their problems, and the⟦ people⟧  →  ⟪Ay⟫iti  (0.60, h5)
-  Lawyer⏎⏎More Options⏎⏎Donald Sterling,⟦ Free⟧  →  ⟪Skip⟫ to  (0.53, h4)
-  clear that a woman had anointed Jesus⟦ with⟧  →  ⟪Thursday⟫,  (0.53, h4)
-  Page⏎Add New Page Talk0⏎⏎⏎⟦Trans⟧  →  ⟪Psych⟫ology  (0.50, h5)
- IRE) -- 12/26/⟦201⟧  →   -- 12/26/⟪201⟫2  (0.41, h5)
-  format.⏎⏎EID Johnson JR. Es⟦cher⟧  →  ⟪⏎⏎⟫Volume  (0.39, h4)

#### L4 kv2 c88 (head h5) — work 0.019, rate 0.467 | cos(k, init)=0.45, cos(q, init)=0.40, cos(k, q)=+0.65

**Lens reads (trained; init in parentheses):**

- `key S`: .]\n\n · }))\n\n · \n\n\n\n\n\n\n\n\n · !)\n\n · )\n\n\n\n\n · .''\n\n · }\n\n\n\n · )}\n\n  *(init:  pictures ·  sleeps ·  stares ·  photos · Images)*
- `key S_z`: ’\n\n · !)\n\n · .]\n\n ·  +\n\n · .)\n\n · Newsletter · __)\n\n · IGATION  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: ucs · reamble · ndl · ока · :\n\n · }: · /sources ·  Dissertation  *(init: ing ·  spoiler ·  spoilers ·  quoi ·  You)*
- `key R_z`: :) · reamble · enever · ucs ·  Digest · ока · ndl · layer  *(init:  You ·  Have ·  typed · } ·  quoi)*
- `query S`: .]\n\n ·  :)\n\n · }))\n\n · ~\n\n · !)\n\n ·  !\n\n ·  ])\n\n · .''\n\n  *(init:  Breakfast ·  breakfast ·  pictures ·  Morning · ornings)*
- `query S_z`: !)\n\n ·  +\n\n · .]\n\n · ~\n\n ·  :)\n\n ·  :\n\n ·  >>\n\n · ’\n\n  *(init:  Breakfast ·  breakfast · HERE · orning · ictures)*
- `query R`: ose · -summary · -neck · amar · alach ·  Closing ·  Summary ·  Am  *(init:  treatments · strap · antry · Treatment · claimer)*
- `query R_z`: ose ·  Du · -summary ·  Am ·  Thank ·  Categories ·  Summary · -neck  *(init: -show · Treatment ·  treatments ·  Taxi · }\n\n)*

**Top keys:**

- 'll see Ben's responses called out in each⟪ section⟫ of the
-  to address the problem and to evaluate responses. The⟪ guide⟫ addresses tourist
-  top of this page. I've reposted it⟪ below⟫.⏎⏎ 
-  reprint.⏎Following Dr. Pfeiffer’s text⟪ are⟫ sections added
-  the coming months.⏎⏎CSP Daily News spent some⟪ time⟫ with c
-  I failed you, I’m sorry)⏎Short note⟪:⟫ I consider
-  Binary options 100 free 531 530 PART⟪ IV⟫ HIG
-  Nutrients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⟪⏎⏎⟫The values

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  this page. I've reposted it⟦ below⟧  →   the admin welcome message at the⟪ top⟫ of  (0.30, h5)
-  turns out that this solar tiny house article⟦ is⟧  →  Note from Ethan⟪:⟫ Everybody  (0.71, h4)
-  of the way, we can get down⟦ to⟧  →   out of the way, we⟪ can⟫ get  (0.33, h4)
-  Fisher of IMST Corp., Houston,⟦ to⟧  →   IMST Corp., Houston,⟪ to⟫ see  (0.39, h4)
-  about their practices and story and got to⟦ talk⟧  →   practices and story and got to⟪ talk⟫ to  (0.46, h4)
-  100 free 531 530 PART⟦ IV⟧  →   free 531 530 PART⟪ IV⟫ H  (0.78, h5)

#### L4 kv2 c25 (head h4) — work 0.018, rate 0.444 | cos(k, init)=0.45, cos(q, init)=0.47, cos(k, q)=+0.39

**Lens reads (trained; init in parentheses):**

- `key S`:  "";\n\n ·  ";\n\n · `;\n\n ·  '';\n\n · "};\n\n · `;\n · }`;\n · .`);\n  *(init:  '';\n\n ·  "";\n\n · .\n\n\n\n · }\n\n\n\n · ".\n\n\n\n)*
- `key S_z`: }`;\n · `;\n · `;\n\n ·  ";\n\n ·  };\n · .`);\n ·  "";\n\n ·  '';\n\n  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: \xa0 ·  \xa0 \xa0 ·  \\\n\n · *\n\n · oop · umd · nas · \xa0\n  *(init: uml · oop · .nasa · aktion · hift)*
- `key R_z`: *\n\n · .*\n\n ·  \\\n\n · umd · oop · unter · !\n\n · -bin  *(init: oop ·  Windows ·  Detected · uml · .nasa)*
- `query S`: \t\t\t\n · __))\n · \n                \n ·           \r\n · \t\t\t\t\r\n · \t   \n · ++){\n ·                 \r\n  *(init:  Industrial ·  industrial ·  Carousel · .Ret ·  boiler)*
- `query S_z`: \t\t\t\n · \t\t\t\t\r\n · (),\r\n · ++){\n ·                 \r\n ·             \r\n · \n                \n · \t\t\n  *(init:  /></ ·  Carousel · .Ret · ************************************************************************ ·  boiler)*
- `query R`:  yourselves · .ud ·  myself ·  Your ·  Outputs ·  yourself · altar · Your  *(init: }-> · .ud ·  Result · returns ·  taxpayers)*
- `query R_z`: .ud · /example ·  Your · 91 ·  Outputs ·  YOUR ·  nickel ·  yourselves  *(init:  taxpayers · returns ·  theano · }-> ·  Result)*

**Top keys:**

-  facts about sustainable fisheries and farmed seafood, etc⟪.⏎⏎⟫haag
- -year old Casey Blake, whose range continues to decline⟪.⏎⏎⟫Raf
-  to talk about how to earn cryptocurrencies, firewood⟪.⏎⏎⏎⟫2.
-  to any more risk than regular day-to-day living⟪.⏎⏎⟫Now that
-  a result, our perceptions are clouded by expectations⟪.⏎⏎⟫The customary
-  - and II4 is no exception to this rule⟪.⏎⏎⟫Kuld
-  to be that person they look up to". ⟪⏎⏎⟫Tru
-  save him from the barbaric deviation of his philosophy⟪.⏎⏎⏎⟫anilk

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ips, onions and the true lilies⟦.⏎⏎⏎⟧  →   onions and the true lilies⟪.⏎⏎⏎⟫     (0.78, h4)
-  about how to earn cryptocurrencies, firewood⟦.⏎⏎⏎⟧  →   to earn cryptocurrencies, firewood⟪.⏎⏎⏎⟫2  (0.96, h4)
-  and the companies direct costs would decrease significantly⟦.⏎⏎⟧  →   companies direct costs would decrease significantly⟪.⏎⏎⟫Overall  (0.39, h5)
-  from the barbaric deviation of his philosophy⟦.⏎⏎⏎⟧  →   barbaric deviation of his philosophy⟪.⏎⏎⏎⟫an  (0.96, h4)
-  the percentage of sugar in the solution?⏎⏎⏎⏎⟦⏎⏎⏎⟧  →   material (in rupees)?⟪⏎⏎⏎⏎⏎⏎⟫A  (0.25, h5)
- , which are easy enough to live with⟦.⏎⏎⏎⟧  →   are easy enough to live with⟪.⏎⏎⏎⟫Much  (0.86, h4)

### L4 kv3

#### L4 kv3 c125 (head h7) — work 0.078, rate 0.636 | cos(k, init)=0.40, cos(q, init)=0.36, cos(k, q)=-0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  inventions ·  invented ·  hypocrisy ·  obsession ·  similarities ·  gadget ·  argues ·  investigates  *(init:  today ·  recently ·  officially ·  soon ·  basically)*
- `key S_z`:  inventions · shoot ·  Emacs · .Tags ·  adress · scopy · .Results ·  hypocrisy  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: :\n\n · , · :\n · : ·  and ·  from ·  the ·  each  *(init: , · \xa0 ·  someone ·  from ·  you)*
- `key R_z`: , · : ·  and ·  from · :\n\n ·  on ·  the ·  in  *(init: , ·  from ·  someone ·  you ·  that)*
- `query S`:  sizable ·  largely ·  greatly ·  supposedly ·  basically ·  heavily ·  festivities ·  usually  *(init:  freaking ·  officially ·  paved ·  basically ·  blatantly)*
- `query S_z`:  sizable ·  festivities ·  greatly ·  purely ·  supposedly ·  stagnant ·  itself ·  cleanliness  *(init:  paved ·  Seriously ·  freaking ·  sangat · .toLowerCase)*
- `query R`:  terms ·  here · RGB ·  poll ·  asking ·  honor · ...( ·  taste  *(init:  industries · lick · odor ·  crem ·  once)*
- `query R_z`: RGB ·  asking ·  RGB ·  terms · _upgrade · ...( ·  odor · FLOW  *(init:  crem ·  industries · _chr ·  stark · _sm)*

**Top keys:**

-  take si and what dosage?⏎⏎I have really long⟪ cycles⟫ at the
-  211 October / November 2009⏎⏎Exp⟪elled⟫ from its
-  the greater disruptive the Uranus transit.⏎⏎Some common⟪ manifestations⟫ of 
-  this fall, I'm feeling good about a gun⟪ analogy⟫. 
-  include⏎⏎Factors Contributing to Crimes Against Tourists⟪⏎⏎⏎⟫Tourism
- , can cause serious complexes in males.⏎⏎deca⟪ cycle⟫ results bold
-  well-known master of propaganda during his time, Adolf⟪ Hitler⟫, to
-  rather complicated introduction, Hussain brought on the first⟪ contestant⟫ - Kul

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ellagra: A disease caused by a⟦ lack⟧  →   dementia and paralysis.⏎⏎Pell⟪agra⟫:  (0.82, h7)
-  Thomas Jefferson:⏎⏎“If a nation expects to⟦ be⟧  →   Thomas Jefferson:⏎⏎“If a nation⟪ expects⟫ to  (0.89, h7)
-  Everyone is living together at Fraser's Ridge⟦.⟧  →   like one big, ongoing Out⟪lander⟫ movie  (0.73, h6)
-  sons is related to me?⏎⏎⏎⏎⏎⏎A and⟦ B⟧  →  Aptitude - All⟪igation⟫ Or  (0.72, h7)
- , however, can cause serious complexes in⟦ males⟧  →  ⏎⏎types of gynecom⟪ast⟫ia  (0.38, h7)
-  about taking over the counter items to boost⟦ fertility⟧  →   over the counter items to boost⟪ fertility⟫.⏎⏎  (0.45, h7)

#### L4 kv3 c82 (head h7) — work 0.025, rate 0.365 | cos(k, init)=0.61, cos(q, init)=0.78, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe ·  The ·  the · The · nThe · >The ·  THE · THE  *(init: ==========\n · tbody · ！” · "\n\n\n · $")\n)*
- `key S_z`: tbody ·  a ·  an ·  A · nThe · Proceed ·  This · There  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: oretical ·  term ·  humble · usted ·  distance ·  saying ·  latest · ARAM  *(init: lessly · \n\n · pard · ite · éra)*
- `key R_z`:  humble ·  term ·  saying · apy ·  distance ·  literally ·  pretty ·  movement  *(init: \n\n · lessly · _almost · pard ·  most)*
- `query S`:  ubiquitous ·  slim ·  astonishing ·  strangely ·  spacious ·  guts ·  helping ·  soon  *(init:  recently ·  greatly ·  soon ·  freaking ·  innocent)*
- `query S_z`: ´s ·  slim ·  alors ·  guts ·  companions ·  protr ·  portray ·  oasis  *(init:  yourself ·  greatly ·  you ·  are ·  freaking)*
- `query R`: -based ·  literally ·  truly ·  effectively · , ·  essentially ·  films ·  made  *(init:  from ·  best ·  someone ·  made · -based)*
- `query R_z`:  literally ·  truly · -based · , ·  made ·  effectively ·  essentially · -t  *(init:  made ·  from ·  best · -based ·  make)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
- rients⏎⏎Calculate Your BMI⏎⏎DI Calculator Disclaimer⏎⏎⟪The⟫ values provided
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  expert programmers from the beginning of ⏎      time.⟪ The⟫ mentioning of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  behind a smokestack in Kansas City.⏎⟦Photo⟧  →  ⟪New⟫ Research  (0.63, h7)
- Powerd by University at Albany, SUN⟦Y⟧  →  ⟪201⟫5  (0.61, h6)
-  does binary options brokers make money⏎⏎Instant⟦ payments⟧  →  ⟪Gain⟫ up  (0.62, h6)
-  Tristano, executive vice president at⟦ Techn⟧  →  ⟪Restaurant⟫ Development  (0.46, h6)
-  billion worth of US goods, including.⟦ Forex⟧  →  ⟪﻿⟫Us  (0.52, h7)
- age and best time to take?⏎⏎Is⟦ there⟧  →  ⟪S⟫oya  (0.42, h7)

#### L4 kv3 c1 (head h7) — work 0.022, rate 0.478 | cos(k, init)=0.40, cos(q, init)=0.39, cos(k, q)=+0.60

**Lens reads (trained; init in parentheses):**

- `key S`: /print ·  suggestion ·  announcement ·  workaround ·  appointment ·  consultation ·  proposal ·  :)\n\n  *(init:  THIS ·  This · This · >This · 此)*
- `key S_z`: ือ · ADDING · /print ·  ========================================================================= · EDITOR ·  Posted · endum · ?'\n\n  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: :\n\n · colon · : ·  colon · še ·  Convenience · >: · UEST  *(init: :* · }: · :** · apro ·  concluding)*
- `key R_z`: colon · 285 ·  colon ·  Martha ·  Sawyer ·  Christie · :]\n\n ·  SSH  *(init: }_ · :* · :) · :** · }:)*
- `query S`: .''\n\n ·  listed · .).\n\n ·  Posted ·  prompts · MENTS · DITION · ,.\n\n  *(init: theless ·  perv · :bold · ‘s ·  inadvert)*
- `query S_z`:  Posted · MENTS ·  UPDATED · DITION · EDITOR ·  SUMMARY · 下载 · .''\n\n  *(init: :bold · theless ·  perv · *\\ ·  inadvert)*
- `query R`: onto · ony · ¦-- ·  answer ·  answers · imos · FileSize ·  bullets  *(init:  my ·  myself · imus · ats · —I)*
- `query R_z`:  piles · ¦-- ·  bullets ·  Fuller ·  indication ·  PROF · FileSize · ony  *(init: .pl · (blank · QUIT · (my ·  Iv)*

**Top keys:**

-  mentioned method is not practical, then follow the below⟪ steps⟫.⏎⏎You
-  -- Martell Brothers Studios, LLC is pleased to⟪ announce⟫ the launch
- up vote 2 down vote accepted⏎⏎Your best⟪ option⟫ would be
-  all those 1860 seconds.⏎⏎      My proposal⟪ is⟫ to implement
-  consultant Jim Fisher of IMST Corp., Houston,⟪ to⟫ see where
-  at the top of this page. I've repost⟪ed⟫ it below
-  Hygiene & Tropical Medicine and the University of Bern⟪,⟫ was an
- Thanks for the nomination! ⏎⏎Here are the⟪ rules⟫:⏎2

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  bit about their practices and story and got⟦ to⟧  →   about their practices and story and⟪ got⟫ to  (0.29, h7)
-  Fisher of IMST Corp., Houston,⟦ to⟧  →   IMST Corp., Houston,⟪ to⟫ see  (0.43, h7)
-  this page. I've reposted it⟦ below⟧  →  . I've reposted it⟪ below⟫.⏎⏎  (0.33, h7)
-  of climate change. The new study,⟦ while⟧  →  el (AP)⏎⏎New research⟪ is⟫ quant  (0.10, h7)
-  file.⏎⏎      I am attaching two files⟦ that⟧  →   a file.⏎⏎      I am⟪ attaching⟫ two  (0.37, h7)
-  being? Just glimpsing over your link⟦ it⟧  →   Just glimpsing over your link⟪ it⟫ does  (0.54, h7)

#### L4 kv3 c107 (head h7) — work 0.021, rate 0.493 | cos(k, init)=0.60, cos(q, init)=0.63, cos(k, q)=+0.63

**Lens reads (trained; init in parentheses):**

- `key S`:  mankind ·  civilizations · ankind ·  diseases ·  civilization ·  religions ·  masculinity · .Country  *(init:  molecules ·  molecule ·  signals ·  intrinsic ·  signalling)*
- `key S_z`: .Country · ankind · Enemies · ulence ·  civilizations ·  masculinity · .country · avra  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`:  \\( · ”\n ·  ``( ·  subclasses · /values ·  (` · enko · mdb  *(init:  cairo ·  formula · Bearer ·  functions ·  function)*
- `key R_z`:  \\( ·  ``( · /values ·  parade ·  sapi ·  multiplied · wow ·  rings  *(init:  cairo · Bearer ·  functions ·  formula ·  regulates)*
- `query S`: King · avra ·  king · Enemies · ankind ·  rage ·  serpent · atsby  *(init:  matters ·  colours ·  essence ·  meanings ·  hate)*
- `query S_z`: .loss · Enemies · atsby · avra ·  slugg ·  mane · King · _addr  *(init:  matters ·  beats · levelname ·  meanings · _logged)*
- `query R`: undi · atern · elay · ;"></ · Acts ·  APIs ·  (' · bah  *(init: eterminate · Returns ·  endings · oppable ·  me)*
- `query R_z`:  APIs · ;"></ · Acts ·  (' · atern ·  (__ · .shape · /em  *(init: Returns · eterminate ·  endings ·  me · Turning)*

**Top keys:**

-  art of love-making was declared the revelation of the⟪ gods⟫ and recorded
- ostasis⏎⏎Each cell must keep millions of⟪ protein⟫ molecules properly
-  drugs⏎Platelets deficient in MAO (mono⟪amine⟫ oxidase
-  frontal lobe is considered a center for emotional and⟪ personality⟫ traits.⏎⏎
-  thought. Our thoughts are principally an obsessive concern with⟪ past⟫, conceptual
-  will model the look on Pandora, which is a⟪ music⟫ app.
-  impact each element of the business has. Sports,⟪ shooters⟫, racing
-  about mentally and physically challenged adults and their desire for⟪ love⟫ to a

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  followed by LH (Luteinizing⟦ hormone⟧  →   of FSH (Fol⟪lic⟫le  (0.18, h6)
- ama sutras and prostitution was a form⟦ of⟧  →   kama sutras and prostitution⟪ was⟫ a  (0.22, h6)
-  obsessive concern with past, conceptualization about⟦ the⟧  →   are principally an obsessive concern with⟪ past⟫,  (0.13, h6)
- ational modifications, elimination of non⟦-functional⟧  →   properly functional and avoid accumulating damaged⟪ proteins⟫.  (0.19, h6)
-  loved? Everyone you cared or have ever⟦ wanted⟧  →   Everyone you cared or have ever⟪ wanted⟫ to  (0.17, h7)
-  The right controls visual-spatial functions such⟦ as⟧  →   as speaking, writing, reading⟪ and⟫ calculating  (0.11, h6)

### L4 kv4

#### L4 kv4 c82 (head h8) — work 0.037, rate 0.527 | cos(k, init)=0.33, cos(q, init)=0.61, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  understandably ·  arguably ·  looming ·  vastly ·  ironically ·  astounding ·  blatantly ·  desperately  *(init:  understandably ·  HUGE ·  angst ·  arguably · -esque)*
- `key S_z`:  whopping ·  insanely ·  looming ·  catchy ·  commonplace ·  dearly ·  astounding ·  ironically  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: \xa0\n ·  \xa0 · \xa0 · dre · \u200b · inki · gether · pte  *(init: \xa0 · \xa0\xa0\xa0 · \xa0\xa0 ·  \xa0 · \ufeff)*
- `key R_z`: 任 ·  \xa0 ·  xo · inki · \u200b ·  mug · ► · ANTITY  *(init: \xa0 ·  When · \xa0\xa0\xa0 · that · When)*
- `query S`:  kinda ·  arguably ·  hopefully ·  astonishing ·  basically ·  weird ·  supposedly ·  plentiful  *(init:  basically ·  somehow ·  questionable ·  constantly ·  supposedly)*
- `query S_z`:  kinda ·  arguably ·  beforehand ·  astonishing ·  kind ·  basically ·  plentiful · uably  *(init:  somehow ·  questionable ·  automatically ·  devoid ·  basically)*
- `query R`:  mort ·  af · ast · fully · med · aring ·  ende ·  bare  *(init: \xa0 · ling ·  [...]\n\n · Upon ·  when)*
- `query R_z`:  af ·  mort · cribed ·  ende · med · ast ·  a ·  Butt  *(init: Upon · When ·  when ·  literally · ling)*

**Top keys:**

- ain and Chang kick-started the show with h⟪azaar⟫ enthu
-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
-  governments, is in the midst of a data re⟪naissance⟫. For
- 1269⏎⏎DFS Scalability: namenode⟪ throughput⟫ impacted be
-  Guillermo’s Furniture Store to thrive due to the⟪ abundant⟫ supply of
-  connections' skills with a simple click, seems too⟪ facile⟫ to be
- u Def and Trevoy Pointer have put together an⟪ unstoppable⟫ combination of
-  and trying to build a team that is meant for⟪ vintage⟫-era hockey

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . The interesting parts were few and far⟦ between⟧  →   interesting parts were few and far⟪ between⟫,  (1.00, h8)
-  belly, which can make a feminine contour⟦.⟧  →   which can make a feminine contour⟪.⟫ Code  (0.97, h8)
-  point. Below represent some I'm aware⟦ of⟧  →   Below represent some I'm aware⟪ of⟫:⏎⏎  (0.99, h8)
-  of the group’s worst singers at the⟦ forefront⟧  →   group’s worst singers at the⟪ forefront⟫,  (1.00, h8)
-  S. needs China more than vice versa⟦.⏎⏎⟧  →   needs China more than vice versa⟪.⏎⏎⟫Timeline  (0.99, h8)
-  and got to talk to John, who⟦ enthusiastically⟧  →   to talk to John, who⟪ enthusiastically⟫ launched  (1.00, h8)

#### L4 kv4 c125 (head h9) — work 0.025, rate 0.433 | cos(k, init)=0.57, cos(q, init)=0.61, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  TW ·  sm · (th · \tcol ·  Bam · .Ch ·  vm ·  Grow  *(init:  -----------------------------------------------------------------------------\n · ==========\n ·  Cf · _integral · eya)*
- `key S_z`: Const ·  TW · (th ·  Imp · .Ch · \tst · \tcol · Third  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: eter · ember · board · ge · urt · -S · boards · pl  *(init: ite · — · -head · , ·  neck)*
- `key R_z`: ge · -S ·  ump · -T · , · -d · -m ·  Yeah  *(init: — · -head · , ·  neck ·  [()*
- `query S`:  murky ·  muddy ·  bleak ·  queer ·  rugged ·  guts ·  continual ·  regional  *(init:  car ·  Cloud ·  bitcoin ·  literally ·  glass)*
- `query S_z`:  murky ·  queer ·  cine ·  muddy ·  rugged ·  continual ·  guts ·  staunch  *(init:  car ·  bitcoin ·  Cloud ·  bridges ·  neatly)*
- `query R`:  and · -based · ...\n\n · , · -h ·  gal ·  where · -and  *(init: pert · Ã · identally · thus ·  saying)*
- `query R_z`: -h · -based · , ·  and · -and ·  that · ...\n\n ·  gal  *(init: identally ·  Adam · Ã · pert ·  saying)*

**Top keys:**

-  Albany, SUNY⏎Site Menu ▼⏎⏎⟪Cr⟫imes Against
- , stempniak and van ryn.⟪ Th⟫ats 
- -Nine Medical Causes of “Schizophrenia”⏎⏎⟪Ex⟫cerpted
-  them did) with bumping the share value.⏎⏎⟪V⟫ivendi
-  dissemination of highly similar but nonidentical clones.⏎⏎⟪G⟫upta
-  of clean air. The house was on fire!⏎⟪Rec⟫alling her
-  forces to operate from bases in the two countries.⏎⏎⟪V⟫enezuel
- , however, can cause serious complexes in males.⏎⏎⟪de⟫ca cycle

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , the inner surface of the skull contains⟦ rib⟧  →  ⟪Brain⟫ Injury  (0.60, h9)
-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.84, h9)
-  anti-inflammatory painkiller.⏎Always read the⟦ leaf⟧  →  ⟪This⟫   (0.63, h9)
-  mayonnaise, mousse and m⟦ering⟧  →  ⟪Written⟫ by  (0.53, h9)
- ently false claim that Canadians owe their “⟦lib⟧  →  ⟪Canadian⟫ high  (0.62, h9)
-  Second World War, Hitler’s Minister for⟦ Arm⟧  →  ⟪Tag⟫ Archives  (0.55, h9)

#### L4 kv4 c64 (head h8) — work 0.017, rate 0.472 | cos(k, init)=0.53, cos(q, init)=0.47, cos(k, q)=+0.59

**Lens reads (trained; init in parentheses):**

- `key S`:  PL · \td · (B · -pl ·  Pl · ,n · \tT · (z  *(init: :C · -O · (m · .T · \tT)*
- `key S_z`:  OR · -pl · \td ·  PL · ,n · (pl ·  z ·  Z  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: il · oh · ich · amen · em · r · or · per  *(init: est · os · tr · iter · pl)*
- `key R_z`: amen · it · r · em · -offs ·  verr · plants · per  *(init: ., · os · tr · pl · cur)*
- `query S`: )"},\n · "},\n · ))),\n · )'],\n ·  })\n\n\n · _LD · ')),\n · )','  *(init: "}\n\n ·  })\n\n\n · \')")\n · )'],\n · ())))\n)*
- `query S_z`: ?\n\n · >¦ · "},\n · )"},\n · )',' · ))),\n · ')),\n · ()],\n  *(init: . · \n\n · ?\n\n · .\n\n · .\n)*
- `query R`: iedad ·  same · cab · past · aways · Mahon ·  author · same  *(init: rir · anas · AO · -Assad · ddl)*
- `query R_z`:  author ·  same · iedad · Pwd · author ·  sélection ·  Delaware · Ans  *(init: rir ·  Lil · -Assad · AO · xAF)*

**Top keys:**

-  accidents because of its location near the front of the⟪ cr⟫anium.The
-  TV unit - the LACK.⏎⏎I measured my⟪ el⟫bo height
-  we aim to understand the mechanisms that govern ⟪pro⟫teost
- ¦improve this answer⏎Backtesting and Back⟪C⟫asting are
-       could conclude, that maybe he just didn't⟪ EN⟫JOY
- opathol 70,177-189 7⟪ Pl⟫carella
- 200mg, it's meant to be a natural⟪ cl⟫omid but
- oted this answer, but agree don't forward all⟪ R⟫DP traffic

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  0 1 4 Each location⟦ features⟧  →   1 4 Each location⟪ features⟫ a  (1.00, h8)
-  strenuous activity in addition to work described⟦ in⟧  →   activity in addition to work described⟪ in⟫ (  (0.99, h8)
-  of IKEA furniture is. As soon⟦ as⟧  →  A furniture is. As soon⟪ as⟫ the  (0.99, h8)
-  job, or places in your lifetime that⟦ inhibit⟧  →   or places in your lifetime that⟪ inhibit⟫ your  (0.99, h8)
- krit is Shamatha. In the case⟦ of⟧  →   Shamatha. In the case⟪ of⟫ the  (1.00, h8)
- "...and your point being? Just glimps⟦ing⟧  →   your point being? Just glimps⟪ing⟫ over  (0.90, h8)

#### L4 kv4 c70 (head h8) — work 0.013, rate 0.486 | cos(k, init)=0.41, cos(q, init)=0.30, cos(k, q)=+0.51

**Lens reads (trained; init in parentheses):**

- `key S`:  Fetish ·  Puppy · Triangle ·  feminist · Composite · Dani ·  multimedia ·  feminism  *(init:  pioneers ·  monumental ·  pioneered ·  miscellaneous ·  ubiquitous)*
- `key S_z`: igator ·  Fetish · Composite ·  Puppy · .intersection · submission ·  Georgian ·  Polynomial  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: /C · /St · /Add · Id ·  pane · /S ·  spanning ·  (/  *(init:  (> · /V · /S · /St · /ph)*
- `key R_z`: 1 · /C · Id ·  spanning ·  pane · （ ·  Canon · /St  *(init: /S · /K · /G · /V · /St)*
- `query S`: (V ·  gaining · (T ·  inception · Regional ·  badass ·  international ·  Video  *(init:  pioneer ·  principally ·  pioneers ·  largely ·  kinds)*
- `query S_z`: -generic · going · amaged · icated · rawing · ging · utation ·  Mixer  *(init:  pioneer ·  pioneers ·  principally · egrated · /entity)*
- `query R`: al · ary · oli · enti · y · edge · ita · iation  *(init: , · ® · rupt ·  with ·  (>)*
- `query R_z`: al · ，在 · ， · ary · , · enti · 支 · -edge  *(init: , ·  with ·  Gal · ® ·  ()*

**Top keys:**

- ism and psychoanalysis⏎Buddhism and⟪ psycho⟫therapy⏎⏎
-  school students.⏎⏎Students who complete the new Canadian Army⟪ Primary⟫ Reserve Co
-  for marketers spanning the media & entertainment, retail,⟪ travel⟫, and
- Order: Lepidoptera⏎Family:⟪ Saturn⟫iida
-  Endoscopic Salivary Surgery ¦ Salivary⟪ G⟫land⏎
-  Pyroluria⏎Wilson's disease⏎Chronic⟪ Candid⟫a infection
-  This family includes hyacinths, tulips,⟪ onions⟫ and the
-  Tru performed his best set yet at the Raw⟪ Artist⟫ Dallas Season

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  instruction in enriched classes like “Media and⟦ Communications⟧  →   enriched classes like “Media and⟪ Communications⟫”  (1.00, h8)
- 's actually one of the lowest-rated defensive⟦ right⟧  →   one of the lowest-rated defensive⟪ right⟫ field  (0.97, h8)
-  social consequences. CHAPTER 20 EMOTION⟦ ⟧  →  . CHAPTER 20 EMOTION⟪ ⟫529  (1.00, h8)
-  spanning the media & entertainment, retail,⟦ travel⟧  →   media & entertainment, retail,⟪ travel⟫,  (0.98, h8)
-  Skylanders: Swap Force and Call of⟦ Duty⟧  →  : Swap Force and Call of⟪ Duty⟫.  (0.99, h8)
-  ‘responsibility’ for the Caribbean,⟦ Central⟧  →  ibility’ for the Caribbean,⟪ Central⟫ and  (0.99, h8)

### L4 kv5

#### L4 kv5 c58 (head h11) — work 0.034, rate 0.408 | cos(k, init)=0.65, cos(q, init)=0.74, cos(k, q)=+0.40

**Lens reads (trained; init in parentheses):**

- `key S`: >The · nThe · tbody · The ·  The · :The · .The · "]}\n  *(init: ！” · ==========\n · tbody · /***************************************************************************\n · $")\n)*
- `key S_z`: tbody · 」\n\n · "]}\n · _cv · ROLL · Addresses · ="">\n · }">\n  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: lessly ·  saying ·  said ·  he ·  really · United ·  reader ·  humble  *(init: []. · [,] · eft ·  “… · ()"\n)*
- `key R_z`: , ·  says ·  saying · lessly ·  said · ,y ·  where ·  really  *(init: IntArray · []. · –– · ):: ·  Anglo)*
- `query S`:  soon ·  shy ·  sleek ·  quirky ·  mesmer ·  restless ·  ubiquitous ·  ambitious  *(init:  recently ·  soon ·  human ·  mysterious ·  simple)*
- `query S_z`:  jeu ·  oasis ·  addicted ·  mesmer ·  shy ·  sleek ·  soaking ·  lust  *(init:  alors ·  recently ·  soon ·  eles ·  votre)*
- `query R`:  customer · ely ·  customers · ::\n ·  employee ·  home ·  killed ·  employees  *(init: \xa0 ·  entirely ·  someone ·  from · \xa0\n)*
- `query R_z`:  customer ·  customers · ::\n ·  employee ·  employees ·  killed · ely ·  a  *(init:  make ·  entirely ·  made ·  someone ·  from)*

**Top keys:**

-  extremely well-suited for biochemical and genetic work.⟪ The⟫ evolutionary conservation
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  it remedies one of the major flaws of LinkedIn.⏎⏎⟪The⟫ best way
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  delusions of grandeur with lack of insight.⟪ The⟫ patient gradually
- ? What are the implications of making this decision?⏎⏎⟪The⟫ Realities
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  we could face if emissions continue to grow unchecked.⏎⏎⟪The⟫ effects of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  does binary options brokers make money⏎⏎Instant⟦ payments⟧  →  ⟪Gain⟫ up  (0.61, h11)
-  1st 2015.⏎⏎All⟦ posts⟧  →  ⟪This⟫ blog  (0.65, h11)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.52, h11)
-  wiki⏎Add New Page⏎⏎Ad blocker⟦ interference⟧  →  ⟪Arm⟫chair  (0.67, h10)
-  JR. Escherichia coli Cluster⟦ Evaluation⟧  →  ⟪⏎⏎⟫Volume  (0.45, h11)
- , we saw medium to large scale disruption⟦ to⟧  →  ⟪Cy⟫ber  (0.34, h11)

#### L4 kv5 c11 (head h11) — work 0.017, rate 0.627 | cos(k, init)=0.04, cos(q, init)=0.03, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`: orient ·  Orient ·  orient ·  presence ·  begun · /py · -note · ар  *(init:  WHEN ·  infring ·  Inspired ·  merging ·  rang)*
- `key S_z`: ρ ·  "-// · NDAR · .Native · merican ·  Orient · /py · _exec  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: atrice · nen · preload ·  volta · ernote · atan ·  Holdings · orks  *(init: ozy ·  than ·  then · reich · td)*
- `key R_z`:  rev · preload · .Qual · nen · ernote ·  Holdings ·  Heller · IRCLE  *(init:  than · ozy ·  then · _met · pired)*
- `query S`: ма · FN · ">\\ · .""" · erc · %B · iska · "&  *(init: "}},\n · (',' · ),\n\n · .She · ("")*
- `query S_z`: ма · <' · ">\\ · "& · tica · _Inter · _malloc · FN  *(init: (',' · ("" · markdown · ottie · ","",")*
- `query R`: dad ·  recip · atrice ·  dint · s ·  Than · Than ·  expo  *(init: eos · rx · inux · ilogy ·  rx)*
- `query R_z`: dad ·  recip ·  extend ·  expo ·  Than ·  Excell · \tright · \tdisplay  *(init:  rx · eos · _rx ·  undes · rx)*

**Top keys:**

- , not even light, can escape. The theory⟪ of⟫ general rel
-  this, but there are also other open source alternatives⟪,⟫ like im
- . Lilies are part of the genus Lilium⟪,⟫ which is
- , but not hot, so she opened the door⟪ and⟫ got out
-  from fiduciary money in that it uses cryptography⟪ to⟫ secure and
-  plan permits you, look for some expert’s assistance⟪ to⟫ have it
-  classification⏎Kingdom: Animalia⏎Phylum⟪:⟫ Arthrop
-  location near the front of the cranium.The frontal⟪ l⟫obe is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  for setting up a number of joint planning⟦ and⟧  →   setting up a number of joint⟪ planning⟫ and  (0.74, h11)
-  of the information provided by the Daily Int⟦ake⟧  →   be relied upon as medical or⟪ dietary⟫ advice  (0.23, h11)
-  word ‘BLOATING’ be arranged⟦?⏎⏎⏎⏎⟧  →  BLOATING’ be arranged⟪?⏎⏎⏎⏎⟫⏎⏎⏎  (0.30, h11)
-  The firefighters had to be on their way⟦.⟧  →   firefighters had to be on their⟪ way⟫.  (0.33, h11)
-  is with him. There is some fighting⟦ but⟧  →   with him. There is some⟪ fighting⟫ but  (0.90, h11)
-  neighborhood who would announce the end of dinner⟦ in⟧  →   who would announce the end of⟪ dinner⟫ in  (0.93, h11)

#### L4 kv5 c65 (head h11) — work 0.016, rate 0.496 | cos(k, init)=0.75, cos(q, init)=0.80, cos(k, q)=+0.54

**Lens reads (trained; init in parentheses):**

- `key S`:  proposal ·  Committee · Proposal ·  suggestion ·  Proposal ·  Committees ·  proposing ·  proposals  *(init:  methodology ·  implementation ·  methodologies ·  implementations ·  reforms)*
- `key S_z`: PLUGIN ·  ========================================================================= ·  Committee ·  Extensions · .patch · Proposal ·  METHODS · proposal  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: urgeon · urv · :\n\n ·  overhe · oux · erte · erve · lients  *(init:  implemented ·  Steps ·  Step ·  implementation · rica)*
- `key R_z`: urgeon · lients ·  overhe · erve ·  titled · :]\n\n ·  Bre · oux  *(init:  implemented ·  Steps ·  moot ·  implementation ·  Step)*
- `query S`: EK · .''\n\n ·  proposal ·  oversight · '\n\n\n · .’\n\n · .’”\n\n · ...\n\n\n  *(init:  devised ·  proposal ·  Proposal ·  explanation ·  ...\n\n\n\n)*
- `query S_z`: EK ·  diseñ · .’\n\n · .''\n\n ·  RESERVED · \n\n\n · ’\n\n · ！！  *(init:  NotImplementedError · :bold ·  GPLv · osals · .experimental)*
- `query R`: ¦-- · zy ·  grandfather · FileSize · Ц · Ny · ány ·  Yog  *(init:  implementation ·  Implementation · anke · implementation ·  Cost)*
- `query R_z`:  nit · ¦-- ·  Basel · -budget · FileSize · Ny ·  Yog ·  Nicola  *(init:  implementation ·  Cost ·  Implementation · ► · _cost)*

**Top keys:**

-  these data structures already have their own lock. My⟪ proposal⟫ is to
-  threat to their security.⏎⏎Military changes⏎⏎The new⟪ agreement⟫ increases the
- Thanks for the nomination! ⏎⏎Here are the⟪ rules⟫:⏎2
-  this experience is. Determination of optimal genetic similarity⟪ parameters⟫ for ge
-  writing on Wednesday, yet Chuck Wendig has a⟪ challenge⟫ out to
-  to announce the launch of their Indiegogo⟪ project⟫ for "
-  Rather than construct large power and water infrastructure projects I⟪ propose⟫ smaller projects
-  Pfeiffer’s text are sections added by the⟪ editor⟫ to define

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  already have their own lock. My proposal⟦ is⟧  →   seconds.⏎⏎      My proposal is⟪ to⟫ implement  (0.36, h11)
-  of climate change. The new study,⟦ while⟧  →   research published in Nature Climate Change⟪.⟫ Its  (0.14, h11)
-  your data. ⏎⏎We started this⟦ process⟧  →  ?⏎⏎Conduct a Data Inventory⟪⏎⏎⟫Keep  (0.46, h11)
-  to cover the development of the mobile application⟦.⏎⏎⟧  →   the development of the mobile application⟪.⏎⏎⟫More  (0.16, h11)
-  fruitless investigative efforts (1). However⟦,⟧  →  . interpret their experience as indicating⟪ that⟫,  (0.22, h11)
-  provided on this website have been prepared with⟦ care⟧  →   Calculators provided on this website⟪ have⟫ been  (0.27, h11)

#### L4 kv5 c76 (head h11) — work 0.015, rate 0.475 | cos(k, init)=0.31, cos(q, init)=0.26, cos(k, q)=+0.62

**Lens reads (trained; init in parentheses):**

- `key S`:  sun ·  sexually ·  infants ·  ppl ·  drunken ·  pedestrians · 男 ·  zombies  *(init:  physical · scientific ·  scientific ·  technological ·  human)*
- `key S_z`: 天 · .numberOf ·  slugg · 男 ·  qq · _pred ·  hommes · .weather  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: enko · ”\n · -vector · eter ·  parks · ians ·  Parkway · atem  *(init:  subjects · )” · ldb ·  subject ·  ‘)*
- `key R_z`: enko ·  parks · -vector ·  careg ·  Parkway · .translate · /v ·  XOR  *(init:  subjects ·  objects · /graph ·  laboratory ·  subject)*
- `query S`: (employee · .pin ·  Enemies ·  capita · Feed ·  cows · Enemies · (customer  *(init:  groceries ·  professor ·  textbook ·  studying ·  Earth)*
- `query S_z`: .pin ·  capita · Feed ·  Enemies · .getText · .activity ·  sociale · Enemies  *(init: bles · izons ·  groceries ·  Articles ·  gown)*
- `query R`: eter ·  mund ·  adore · asher · ”\n · Kin · Dispatch · form  *(init:  scientifically ·  Marino ·  STEM ·  scient ·  acad)*
- `query R_z`:  adore · Kin · eter ·  mund ·  Edge ·  WebView ·  EDGE · form  *(init:  STEM ·  scientifically ·  Marino ·  acad · Physics)*

**Top keys:**

-  and controls verbal functions such as speaking, writing,⟪ reading⟫ and calculating
-  include convulsions, irritability, difficulty in⟪ concentrating⟫, deterioration
-  Our thoughts are principally an obsessive concern with past,⟪ conceptual⟫ization about
-  provide a high level of service, meaning bringing their⟪ food⟫ to the
- uous activity, e.g. seated office work,⟪ reading⟫⏎ 
-  via balance of different activities like translation of new⟪ proteins⟫, ch
-  What book character do you most identify with?⏎The⟪ shy⟫, book
-  about mentally and physically challenged adults and their desire for⟪ love⟫ to a

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you loved? Everyone you cared or have⟦ ever⟧  →   everyone you loved? Everyone you⟪ cared⟫ or  (0.41, h11)
-  The right controls visual-spatial functions such⟦ as⟧  →  . The right controls visual-s⟪patial⟫ functions  (0.36, h11)
-  an obsessive concern with past, conceptualization⟦ about⟧  →   an obsessive concern with past,⟪ conceptual⟫ization  (0.20, h11)
-  judgment, headaches, insomnia, fatigue,⟦ leth⟧  →   headaches, insomnia, fatigue,⟪ leth⟫arg  (0.21, h11)
-  claim that Canadians owe their “liberty⟦”⟧  →   that Canadians owe their “lib⟪erty⟫”  (0.85, h11)
-  people to be the greatest person they can⟦ be⟧  →   inspire people to be the greatest⟪ person⟫ they  (0.61, h11)

### L4 kv6

#### L4 kv6 c89 (head h12) — work 0.059, rate 0.469 | cos(k, init)=0.56, cos(q, init)=0.19, cos(k, q)=+0.37

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · -The · InThe · _the · -the · \tThe ·  the ·  THE  *(init: -The · \tthe · (the · \tThe · /the)*
- `key S_z`: \tthe ·  een · _about · .xhtml ·  ¦¦\n ·  ive · -ce · pagesize  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: ember ·  slightest ·  Belmont · (OS · ynthesis ·  continu · ele · subclass  *(init: etro · roke ·  ...)\n ·  suf · ís)*
- `key R_z`:  Belmont ·  th ·  affirmative · )))\n · (person · _ed · (an ·  Shore  *(init:  su · Ent · etro · roke · ís)*
- `query S`:  kinda ·  relate ·  basically ·  notion ·  hype ·  recently ·  inherently ·  relates  *(init:  almost ·  mostly ·  too ·  nearby ·  outright)*
- `query S_z`:  relate ·  relates ·  thats · \tthe ·  thereafter ·  actively ·  ive ·  inherently  *(init:  too ·  near ·  though ·  whose ·  nearby)*
- `query R`:  stress · \n\n · -rich ·  best ·  worth · \n\n\n\n ·  merits · \n  *(init:  neighbor ·  target ·  favor ·  neighbors · ering)*
- `query R_z`:  stress · -rich · \n\n · . · \n\n\n\n ·  merits ·  best ·  con  *(init:  neighbor ·  neighbors ·  J ·  target ·  favored)*

**Top keys:**

-  See map.⏎⏎Life cycle[edit]⏎⏎Based on⟪ the⟫ climate in
-  provided here will no doubt benefit those readers dealing with⟪ the⟫ problem abroad
- ', as I don't see how PHP fits into⟪ the⟫ equation.⏎⏎
-  have not come across a song that IS tied to⟪ the⟫ series and
-  older person.⏎⏎Compare yourself to the following variations on⟪ the⟫ average adult
- 11⏎⏎    So far, the weakest book in⟪ the⟫ series.
- -confidence and below-average depression. To specify which of⟪ the⟫ sixteen values
-  and open data, which brought value and purpose to⟪ the⟫ data—

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  care, but no warranty, express or⟦ implied⟧  →  ⟪Learn⟫ About  (0.73, h13)
- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.91, h13)
-  keeping us awake at night, bubbles to⟦ the⟧  →  ⟪The⟫ City  (0.43, h12)
-  shi, and in the case of⟦ the⟧  →  atha. In the case of⟪ the⟫ Tibetan  (0.48, h12)
-  the community.⏎⏎The American Heritage Dictionary of⟦ the⟧  →  ⟪Why⟫ “  (0.37, h12)
-  a Jupiter transit can bring you blessings of⟦ the⟧  →   transit can bring you blessings of⟪ the⟫ items  (0.15, h12)

#### L4 kv6 c82 (head h13) — work 0.037, rate 0.483 | cos(k, init)=0.18, cos(q, init)=0.25, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`:  cunning ·  stares ·  warmly ·  Short ·  beautiful ·  sustaining ·  harmony ·  communicating  *(init:  kinda ·  helping ·  arguably ·  thankfully ·  supposedly)*
- `key S_z`:  ................ · .Dynamic ·  deleg ·  Curtain ·  commencement · minent ·  Cler · Fully  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: he · meld · elize ·  \\\r\n · wit · NES · uai · uke  *(init: \xa0 · \xa0\n · `` ·  Â · ...\n\n)*
- `key R_z`: meld · wit · elize · Africa · he · éal · precated ·  ipt  *(init:  Northwest ·  Â · `` · &# · \x92)*
- `query S`:  substantive ·  gradually ·  entity ·  mature ·  fierce ·  looming ·  chron ·  bold  *(init:  fulfil ·  fauna ·  radically ·  thereafter ·  forthcoming)*
- `query S_z`:  arrog ·  substantive ·  regained ·  mature ·  weitere ·  frost ·  Thank ·  treaty  *(init: obble ·  lugar ·  celebr ·  voyeur ·  fulfil)*
- `query R`: }¦ ·  continues · View · Review · C · icity · ...\n\n\n\n ·  continuation  *(init:  (“ · nero ·  Report · Review ·  ((_)*
- `query R_z`:  continues · }¦ ·  xf · Review · C · View ·  Commerce · ...\n\n\n\n  *(init:  (“ · (ws · _ue · nero ·  disagrees)*

**Top keys:**

-  no Soshiki Volume 1⏎⏎Part-T⟪iming⟫ at Evil
-  Paper FIN 571 Guillermo Furniture Store Concepts Paper⟪ Son⟫ora,
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- -21, 2015 Portland, OR⏎⏎⟪Center⟫ for Problem
-  impacted becuase of global FSNamesystem lock⟪⏎⏎⏎⏎⟫    •
- Find a Lawyer⏎⏎More Options⏎⏎Donald Sterling,⟪ Free⟫ Speech,
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ,' settling their differences as friends and allies⟦.⏎⏎⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.66, h13)
- cuase of global FSNamesystem lock⟦⏎⏎⏎⏎⟧  →   of global FSNamesystem lock⟪⏎⏎⏎⏎⟫     (0.76, h12)
- 0⏎up to 92%⏎Minimum⟦ deposit⟧  →  ⟪Gain⟫ up  (0.78, h13)
- -China trade war Us china trade war start⟦.⏎⏎⟧  →   war Us china trade war start⟪.⏎⏎⟫Us  (0.48, h13)
-  and 27 kgs. Of rice⟦?⏎⏎⏎⏎⟧  →  27 kgs. Of rice⟪?⏎⏎⏎⏎⟫⏎⏎⏎  (0.81, h12)
-  hyperplasia of the breasts in men⟦.⟧  →  ynecomastia breast growth⟪⏎⏎⟫Phys  (0.50, h13)

#### L4 kv6 c11 (head h12) — work 0.034, rate 0.525 | cos(k, init)=0.42, cos(q, init)=0.61, cos(k, q)=+0.73

**Lens reads (trained; init in parentheses):**

- `key S`: Environment ·  environmental ·  patterns ·  influences ·  environment ·  cupboard ·  ecosystems ·  divorce  *(init:  orthodox ·  understandably ·  the ·  vegetation ·  footprint)*
- `key S_z`: _plugin · ancy · Environment · Sprites · _quality ·  divorce ·  motiv · ace  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: rossover · acies · -blocking · rosse · éré · gend · ilog · uhl  *(init: terms ·  Terms ·  Away · arten · oola)*
- `key R_z`: -blocking · acies · rossover ·  terr · ête · }[ · 072 · endir  *(init: )){ ·  Adj ·  disagreement ·  Terms ·  LA)*
- `query S`:  largely ·  hopefully ·  vastly ·  arguably ·  supposedly ·  understandably ·  presumably ·  troubling  *(init:  hopefully ·  mainly ·  weird ·  largely ·  vaguely)*
- `query S_z`:  largely ·  vastly ·  supposedly ·  arguably ·  hopefully ·  frightening ·  troubling ·  terribly  *(init:  vaguely ·  hopefully ·  gonna ·  mainly ·  fucking)*
- `query R`:  mr ·  sav ·  neighbourhood ·  &\n · &amp · ernaut · acf · ateg  *(init:  neighbourhood · &amp · ós · pong ·  neighbour)*
- `query R_z`:  mr ·  sav · .spatial · \t\n · acf · -read ·  ag ·  licked  *(init:  neighbourhood · -collar · ós · AG · &amp)*

**Top keys:**

-  Migration', as I don't see how PHP fits⟪ into⟫ the equation
-  tourism, however, has also led to increased opportunities⟪ for⟫, and
-  and drug reactions, there must be a hundred ways⟪ to⟫ go crazy
- ermo’s Furniture Store to thrive due to the abundant⟪ supply⟫ of cheap
-  there for unexpecting newbies to trample⟪ over⟫.⏎    
- ⏎⏎These words of Jesus are often used to suggest⟪ that⟫ nothing should
-  old feelings, assumptions, and expectations that are applied⟪ to⟫ deal with
-  castle. He's obnoxious and trying to build⟪ a⟫ team that

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  ally in the region, under the pretext⟦ of⟧  →   the region, under the pretext⟪ of⟫ humanitarian  (0.59, h12)
-  deterioration occurs and the person may be believed⟦ to⟧  →   and the person may be believed⟪ to⟫ have  (0.76, h12)
- head of the Game award that's given⟦ to⟧  →   the Game award that's given⟪ to⟫ individual  (0.70, h12)
-  and EA took the axe to a number⟦ of⟧  →   took the axe to a number⟪ of⟫ its  (0.66, h12)
-  trying to build a team that is meant⟦ for⟧  →   build a team that is meant⟪ for⟫ vintage  (0.74, h12)
-  series that I've really felt a need⟦ for⟧  →   I've really felt a need⟪ for⟫ better  (0.72, h12)

#### L4 kv6 c73 (head h13) — work 0.029, rate 0.519 | cos(k, init)=0.16, cos(q, init)=0.50, cos(k, q)=+0.41

**Lens reads (trained; init in parentheses):**

- `key S`:  So · .So · So · …it ·  haha ·  tho · 니다 · .It  *(init: ,and ·  However · ,but · however ·  examples)*
- `key S_z`: 니다 · …it · ”. · .Now · +a · .” · {}". · .It  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`:  unnamed ·  quiet · ledged · aph · apro ·  contribution · ADA ·  quieter  *(init:  therefore · .\n\n ·  overall ·  nevertheless · ).\n\n)*
- `key R_z`:  quiet ·  it ·  contribution ·  pimp ·  unnamed ·  allo ·  practicing · .Question  *(init:  therefore · .\n\n ·  overall ·  nevertheless · ).\n\n)*
- `query S`:  probably ·  very ·  maybe ·  Probably ·  little ·  hopefully ·  Maybe ·  basically  *(init:  elsewhere ·  meanwhile · Similar ·  importance ·  accordingly)*
- `query S_z`:  because ·  little ·  Probably ·  probably ·  much ·  very ·  Very · ecause  *(init:  meanwhile · Similar ·  elsewhere ·  likewise ·  accordingly)*
- `query R`:  everything ·  why ·  it ·  also ·  everybody ·  everyone ·  how ·  nothing  *(init:  " ·  alternatively ·  "... ·  also ·  “)*
- `query R_z`:  it ·  everything ·  why ·  everyone ·  decir ·  how ·  everybody ·  the  *(init:  " ·  alternatively ·  caution ·  calling ·  "...)*

**Top keys:**

-  to which I actually want to post a response.⟪ So⟫ you get
-  the auditory hallucination. There is nothing there,⟪ so⟫ there is
-  they are more likely to be relaxed and off guard⟪—and⟫ sometimes careless
-  astrology Uranus is the planet of unpredictability;⟪ so⟫, just
-  The truth is, it was a long time coming⟪ --⟫ his racism
-  engaged enough to want to read the next one,⟪ so⟫ it didn
- , we tend to learn from our mistakes, and⟪ hence⟫, we
-  night he was giving the boots to Leaf brass.⟪ However⟫ his days

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to want to read the next one,⟦ so⟧  →   to read the next one,⟪ so⟫ it  (0.33, h13)
-  is solely made to serve his domestic agenda⟦.⟧  →  , after the Dutch government gave⟪.A⟫ brief  (0.15, h13)
-  search Youtube for veteran info," said Carey⟦.⟧  →   believe I know what people want⟪."⏎⏎⟫War  (0.67, h13)
-  couldn't hear it above the music,⟦ but⟧  →   hear it above the music,⟪ but⟫ his  (0.30, h13)
-  days were over and needed to leave,⟦ so⟧  →   over and needed to leave,⟪ so⟫ for  (0.15, h13)
-  information and the type of business and transaction⟦.⟧  →   accurately reflects your company’s worth⟪.⏎⏎⟫The  (0.28, h13)

### L4 kv7

#### L4 kv7 c125 (head h15) — work 0.058, rate 0.490 | cos(k, init)=0.74, cos(q, init)=0.71, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`:  originates ·  disappears ·  sensed ·  illustrates ·  protects ·  pioneer ·  reside ·  simplest  *(init: ==========\n · tbody · ！” ·  -----------------------------------------------------------------------------\n · 。”)*
- `key S_z`: ===========\n ·  disappears ·  migrate ·  Accordingly · .This ·  Generates ·  consists ·  confirms  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`:  said · tres · \xa0 · auss · strap ·  People · \ufeff ·  TAS  *(init: ktor · most · :/// ·  pocket ·  arcade)*
- `key R_z`: . ·  said ·  devoted ·  says ·  People ·  Young ·  latex ·  people  *(init:  Ark ·  pocket ·  arcade · most · ktor)*
- `query S`:  THIS ·  Helping ·  today ·  helping ·  MANY · ´s ·  harming ·  THESE  *(init:  doesnt ·  Many ·  basically ·  today ·  people)*
- `query S_z`:  THESE · ´s · connecting ·  Helping ·  you ·  THIS ·  it ·  Possible  *(init:  doesnt ·  you ·  different ·  Many ·  people)*
- `query R`: \xa0 · \xa0\n · ...\n\n · :\n\n · \xa0\xa0 · …\n\n ·  here ·  eyes  *(init: \xa0 · \xa0\n ·  what ·  here ·  What)*
- `query R_z`: \xa0 · ...\n\n · …\n\n ·  What ·  what · \xa0\n · ::\n\n ·  eyes  *(init:  What ·  what · \xa0 · \xa0\n · What)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  means not letting mismatched socks get in the way⟪.⏎⏎⟫Wearing
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
- ! Go! Here We Go! Rock Lee⏎⏎⟪I⟫’ve reviewed
-  of the flowers to identify lilies and orchids⟪.⏎⏎⏎⟫    L
-  the etymology of śamatha and shiney⟪:⏎⏎⟫The Tibetan

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 13(3), 520.⏎⏎To⟦ the⟧  →  ⟪⏎⏎⟫Volume  (0.57, h15)
- . Differing expectations can cause conflict⟦⏎⏎⟧  →  ⟪⏎⏎⟫Support  (0.47, h15)
- , I mean thank you, Indian Idol⟦!⏎⏎⏎⟧  →   mean thank you, Indian Idol⟪!⏎⏎⏎⟫m  (0.41, h15)
-  for Guillermo’s Furniture Store to thrive⟦ due⟧  →  ⟪Gu⟫ill  (0.61, h14)
-  to find the real problems affecting the Dodgers⟦.⏎⏎⟧  →  ⟪What⟫'s  (0.41, h14)
-  independence on 14 May 1948⟦,⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.72, h15)

#### L4 kv7 c12 (head h15) — work 0.025, rate 0.470 | cos(k, init)=0.75, cos(q, init)=0.73, cos(k, q)=+0.70

**Lens reads (trained; init in parentheses):**

- `key S`:  -----------------------------------------------------------------------------\n · Recently · epend ·  Entrepreneur · .chdir · creativecommons ·  neuroscience ·  Recently  *(init:  🙂\n\n · \n\n\n\n\n\n\n\n\n · .\r\n\r\n · ").\n\n · }\n\n\n\n)*
- `key S_z`: ysics · ’\n\n · :params · ...]\n\n · subtitle · ctica · 無料 · .chdir  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: _lens · :\n\n\n · tram · étique ·  🙂\n\n · undry ·  successive · isnan  *(init: tram · étique · :\n\n\n · \n\n · ):\n\n)*
- `key R_z`: (scores ·  🙂\n\n · ricing ·  successful · tram ·  😉\n\n ·  :)\n\n · _lens  *(init: étique ·  Non · tram · KF · \n\n)*
- `query S`: ###############################################################################\n · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n ·  -----------------------------------------------------------------------------\n · .…\n\n · ################################################################################\n · .]\n\n · \r\n\r\n\r\n\r\n · */\n\n  *(init: \n\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n · .''\n\n · '}\n\n · '\n\n\n)*
- `query S_z`: .…\n\n · ’\n\n · ###############################################################################\n · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n · ;"></ ·  -----------------------------------------------------------------------------\n · \r\n\r\n\r\n\r\n ·  ############################################################################  *(init: \n\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n · ….\n\n · ’.\n\n · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n)*
- `query R`: tram ·  herein ·  »\n\n ·  🙂\n\n ·  various · »\n\n · OUR ·  ourselves  *(init: \n\n ·  Non · ):\n\n · paged ·  :\n\n)*
- `query R_z`: }\n\n\n · tram ·  various · )\n\n\n\n\n\n ·  🙂\n\n · ()\n\n\n\n ·  Non ·  »\n\n  *(init:  Non · ):\n\n · \n\n · ):\r\n\r\n · tering)*

**Top keys:**

-  OR⏎⏎Center for Problem-Oriented Policing⟪⏎⏎⟫Powerd
- The Biggest Stories Of The Week (August 3⟪,⟫ 201
-  on my promise to continue the series on game writing⟪ on⟫ Wednesday,
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- FRFI 211 October / November 2009⟪⏎⏎⟫Expelled
-  you why Indian Idol is becoming such a compelling show⟪.⟫ Yes,
-  a cynical street language, comes up every now and⟪ then⟫ in forums
-  -- Martell Brothers Studios, LLC is pleased to⟪ announce⟫ the launch

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .g. bedridden⏎  2⟦.⟧  →  :⏎⏎  1. None⟪,⟫ e  (0.33, h15)
-  the most are addStoredBlock() and⟦ get⟧  →   the most are addStoredBlock⟪()⟫ and  (0.62, h15)
-  It is truly the most ridiculous thing I⟦’ve⟧  →  ulous Thing I’ve He⟪ard⟫⏎⏎  (0.38, h15)
-  include fevers, environmental pains, and⟦ drug⟧  →   we include fevers, environmental⟪ pains⟫,  (0.31, h15)
-  entirely.⏎⏎Overall, the breaches of ⟦201⟧  →   which made headlines in 201⟪8⟫.  (0.46, h15)
-  of the Sanskrit, the first two⟦ syll⟧  →   Tibetan, the first syllable⟪,⟫ sh  (0.34, h15)

#### L4 kv7 c40 (head h15) — work 0.017, rate 0.430 | cos(k, init)=0.60, cos(q, init)=0.60, cos(k, q)=+0.47

**Lens reads (trained; init in parentheses):**

- `key S`: .]\n\n · }]\n ·  "")\n\n · ;}\n · ]:\n\n\n · ######\n · )})\n · ...\n\n\n\n\n\n  *(init: ]})\n · ,))\n · .''\n\n · ??\n\n · ")]\n\n)*
- `key S_z`: ;}\n · ]:\n · ):\n · }]\n · []){\n · ']):\n · ):\r\n · "):\r\n  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`: OL ·  * · Contents · contents · ]* ·  \t · apolis ·  *\n  *(init:  ** ·  * · licher ·  consisted · .wrap)*
- `key R_z`: _pointer ·  * ·  *= ·  *\n ·  -*-\n ·  \t · El · ]*  *(init:  * · \t\t ·                          · licher ·  **)*
- `query S`: ").\n · )).\n · ~\n · :)\n · !!\n ·  :]\n · ]]\n · }.\n  *(init: ~\n\n · !")\n\n · ]'\n ·  ).\n\n ·  ”\n\n)*
- `query S_z`: ").\n ·  :]\n · )).\n · !!\n · ~\n · ).\\ · :)\n · ]]\n  *(init: \n\n · !\n\n · ~\n\n · /\n\n · \n)*
- `query R`: \xa0\xa0 · \xa0\xa0\xa0 · \xa0\xa0\xa0\xa0 · \xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\n ·  permalink · \xa0\xa0\xa0\xa0\xa0\xa0\xa0  *(init: \xa0\xa0\xa0 · oot · \xa0\xa0\xa0\xa0 · iced ·  Contents)*
- `query R_z`: \xa0\xa0\xa0\xa0 · \xa0\xa0\xa0 · \xa0\xa0 ·  \t ·  \xa0 ·  permalink · Bron · aminer  *(init:  Nickel · #, · #. · Press · ?.)*

**Top keys:**

-  and copy the desired format.⏎⏎EID Johnson JR⟪.⟫ Escher
-  Fiery Cross Reviews⏎⏎  • Tatiana⏎⟪   ⟫ 201
-  @ 6:12 am⏎⏎⏎Track Listing⏎⏎⟪ ⟫ 1
-   1. Hadoop Common⏎  ⟪2⟫. H
- 3776_afe945920c_b (1⟪)⏎⏎⟫I will
-  of squirrel monkeys with frontal lesions is relevant here.⏎⏎⟪5⟫ will be
-  Issue⏎⏎⏎Page 29 of 75⏎⏎2⟪ ⟫8 •
- ists⏎⏎Guide No.26 (2004)⏎⏎⟪by⟫ Ronald W

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  ♥ Dog Lover ♥ Martin⏎    ⟦201⟧  →  2019-04-10⟪ ⟫15  (0.30, h15)
-  entirely different animals. –  Shelagh⟦ Jan⟧  →   chrisaycock Jan ⟪15⟫ '  (0.16, h15)
-  IP Address" –  Matt Jun ⟦4⟧  →  " –  Matt Jun ⟪4⟫ '  (0.25, h15)
- , you'll find more options.⏎⏎share⟦¦⟧  →   data loss.⏎⏎share¦im⟪prove⟫ this  (0.25, h15)
-  Cluster Evaluation. Emerging Infectious Diseases.⟦ ⟧  →   Infect Dis. 2007⟪;⟫13  (0.62, h15)
-  cerevisiae. eLIFE.⟦ ⟧  →   S. cerevisiae.⟪ e⟫L  (0.32, h15)

#### L4 kv7 c4 (head h15) — work 0.016, rate 0.515 | cos(k, init)=0.32, cos(q, init)=0.36, cos(k, q)=+0.76

**Lens reads (trained; init in parentheses):**

- `key S`:  attacked ·  inserting ·  attacking ·  possessed ·  attacks ·  yelled · .players ·  whites  *(init: \')")\n · ')])\n · ."]\n · ))):\n · .rm)*
- `key S_z`:  attacked ·  whites · .Country ·  nails ·  scored · .players · _hit ·  Patty  *(init:  shrink · execution ·  Instant · Seed · -wave)*
- `key R`:  [$ · anger ·  \u200b\u200b · enger ·  famously ·  agr ·  ); ·  or  *(init: \n ·  $\n · "\n · ''\n · '\n)*
- `key R_z`:  [$ · [j ·  agr ·  on ·  glob · enger ·  imp ·  kicker  *(init: \n        \n ·  $\n · ++\n · '\n · "\n)*
- `query S`:  attacked ·  attacker ·  emit ·  emits ·  attackers · .Country ·  Patty · .players  *(init: ."]\n · ))):\n ·  ]),\n · )).\n · ]):\n)*
- `query S_z`: .Country ·  emit ·  bcrypt ·  attacked ·  ک · .players ·  discharge ·  attacker  *(init: ."]\n · ]):\n · ').\n · ));\n · ))):\n)*
- `query R`: anger · ilia · ert · oppable · ."</ · line · ág · ertz  *(init: ****\n ·  \\\\\n · $\n · oose · ''\n)*
- `query R_z`: .INPUT · .");\n · ert · ."\n ·  Monaco · ordinates ·  เ · anger  *(init:  \\\\\n · ****\n · ']\n ·                    · $\n)*

**Top keys:**

-  four skills that Todd's connections endorsed him for are⟪ blogging⟫, social
- , Kuldip launched into Jee Karda⟪ from⟫ Singh is
-  a datanode confirms the presence of a newly⟪ created⟫ block.
- ollicle-stimulating hormone) followed by⟪ LH⟫ (L
-  had complained that it could have been sold and the⟪ money⟫ given to
- . The female who is so clueless that the⟪ guy⟫ is into
-  lobes, and two hemispheres: the⟪ right⟫ and the
-  the Tibetan, the first syllable, shi⟪,⟫ and in

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- le-stimulating hormone) followed by⟦ LH⟧  →   kick starts production of FSH⟪ (⟫F  (0.44, h15)
-  female who is so clueless that the⟦ guy⟧  →   is so clueless that the⟪ guy⟫ is  (0.38, h15)
-  he knew he should have just waved and⟦ went⟧  →   knew he should have just waved⟪ and⟫ went  (0.69, h15)
-  invoked when a DFSClient request a new⟦ block⟧  →   the presence of a newly created⟪ block⟫.  (0.22, h15)
-  of three sepals and a whor⟦l⟧  →   flowers contain a whorl⟪ of⟫ three  (0.17, h15)
-  could provide enough direct current (DC),⟦ stored⟧  →   enough direct current (DC),⟪ stored⟫ in  (0.21, h15)

### L9 kv0

#### L9 kv0 c107 (head h0) — work 0.148, rate 0.508 | cos(k, init)=0.18, cos(q, init)=0.16, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  Evangel ·  swirling ·  ignor ·  Gibson ·  zeigt ·  volcan ·  dinosaurs ·  eyewitness  *(init:  ;)\n\n ·  Belize ·  Skyrim · ♪\n\n ·  booze)*
- `key S_z`: 邮箱 ·  Evangel · _PARSER · _REGISTER ·  retour · .keywords · GENER ·  zeigt  *(init:  xnxx ·  Belize ·  Skyrim ·  Tig ·  Witness)*
- `key R`: ère ·  affili · ph ·  `[ · .cls · اب ·  Abstract · advert  *(init: Gem · avad · ler · ad ·  radi)*
- `key R_z`:  affili · \teval · .cls · ère · iphone ·  plasma · advert · Ç  *(init: Gem · avad · ler ·  cabin · ad)*
- `query S`:  hopefully ·  freaking ·  understandably ·  squarely ·  abound ·  arguably ·  largely ·  somehow  *(init:  freaking ·  literally ·  artists ·  illegally ·  spiritual)*
- `query S_z`:  flurry ·  squarely ·  shimmer ·  Ironically ·  oasis ·  somehow ·  freaking ·  frivol  *(init:  artists ·  spiritual ·  illegally ·  freaking ·  literally)*
- `query R`:  [ ·  *** ·  Over ·  when ·  over · Over ·  moving ·  opportunities  *(init: .gc · omid ·  mans ·  interven · ument)*
- `query R_z`:  *** ·  Over ·  [ ·  when ·  over · Over ·  moving · ierung  *(init: .gc ·  Watkins ·  Wisconsin ·  canvas · omid)*

**Top keys:**

-  need to convert your energy to use regular appliances⟪⏎⏎⟫Like I
-  from school!⏎⏎Gettin ready for the big party⟪!⏎⏎⟫We started
-  a better lifetime chance of dying from accidental drowning (⟪1⟫ in 
-  we dont do something about climate change or adapt,⟪ said⟫ Ana V
-  issues regarding molecular profiling as an epidemiologic tool (⟪1⟫). First
- ic deviation of his philosophy.⏎⏎⏎anilkurup⟪ said⟫...⏎⏎The
- Step 1:  Find your daily activity level⟪:⏎⏎⟫  
- ” is the Most Ridiculous Thing I’ve⟪ ⟫Heard

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  dynamics and control of proteost⟦asis⟧  →  ⟪•⟫ E  (0.78, h1)
- ⏎Status : Available For Download⏎Last⟦ checked⟧  →  ⟪Read⟫ The  (0.88, h0)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.97, h0)
- 0⏎up to 92%⏎Minimum⟦ deposit⟧  →  ⟪Gain⟫ up  (0.86, h0)
- ;13(3):520. doi⟦:⟧  →  ⟪⏎⏎⟫Volume  (0.82, h1)
-  Think You Want A Solar-Powered Tiny⟦ House⟧  →  ⟪Note⟫ from  (0.70, h1)

#### L9 kv0 c49 (head h0) — work 0.074, rate 0.420 | cos(k, init)=0.26, cos(q, init)=0.52, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  MUCH ·  hopefully ·  radically ·  very ·  mainly ·  hefty ·  THIS ·  arguably  *(init: ==========\n · """\r\n\r\n · ！” · :'+ · )'],\n)*
- `key S_z`: 稍 ·  MUCH ·  보 ·  tha ·  VERY ·  sheer ·  Very ·  Much  *(init: tbody · ==========\n · Serialized · ertas · :'+)*
- `key R`:  following ·  youthful · oretical ·  latest · RX · apo ·  Tooth · pery  *(init: its · ppelin · änge ·  lists ·  Crimson)*
- `key R_z`:  youthful · RX ·  ledger · HK · lot ·  ')' ·  OH ·  Tooth  *(init: ppelin ·  lists · its ·  Crimson ·  :-))*
- `query S`:  abound ·  vastly ·  downright ·  sheer ·  purely ·  largely ·  hopefully ·  rampant  *(init: '\r\n\r\n ·  )\r\n\r\n · .)\n\n\n\n · ]\n\n\n\n · onden)*
- `query S_z`:  sheer ·  abound ·  outright ·  purely ·  downright ·  eclectic ·  staunch ·  decidedly  *(init:  storia ·  Boeh ·                   \n · .hist · .FLOAT)*
- `query R`:  a · fully · .\n\n ·  live ·  …\n\n · tu ·  ...\n\n ·  et  *(init:  dec · asa ·  curs · 服 · conditionally)*
- `query R_z`:  a · fully · .\n\n ·  …\n\n ·  the ·  live · tu · .  *(init:  dec ·  a · _finished ·  FIELD ·  frontend)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  I did more and more research to figure out how⟪ the⟫ different pieces
- One’s perspective determines how they view the world.⟪ The⟫ speaker or
-  Carey Martell, CEO of the company. "⟪The⟫ biggest problem
- ⏎⏎by Renee Miller Google⏎    Look at⟪ the⟫ center of
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
- 2,000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  retail, travel, and CPG industries⟦.⏎⏎⟧  →  ⟪Not⟫ So  (0.78, h1)
- ;13(3):520. doi⟦:⟧  →  ⟪⏎⏎⟫Volume  (0.82, h1)
- 19, 2013⏎⏎Filed under⟦:⟧  →  ⟪K⟫ur  (0.71, h1)
- , and insightful decision-making.⏎⏎For those⟦ of⟧  →  ⟪The⟫ City  (0.82, h1)
-  Their person- al and social consequences.⟦ CHAPTER⟧  →  ⟪Gain⟫ up  (0.83, h1)
-  accessed July 7, 2020⟦,⏎⏎⟧  →  ⟪Communication⟫ and  (0.72, h1)

#### L9 kv0 c70 (head h1) — work 0.028, rate 0.432 | cos(k, init)=0.51, cos(q, init)=0.38, cos(k, q)=+0.52

**Lens reads (trained; init in parentheses):**

- `key S`:  inevitably ·  inevitable ·  toda · ód ·  '..', · \xa0\xa0 ·  \u200b\u200b ·  systematically  *(init: ,F · ór · ño · iska · 560)*
- `key S_z`: ément · ód · ../../ ·  cref · ently · ='# · [image · _/  *(init: ,F · [image · [e · (\\ · íg)*
- `key R`:  —\n\n ·  ¦\n\n ·  Uncategorized · olson · olian · soever · »\n\n ·  ,\n\n  *(init:  revers · itle · lass ·  Bever · /Set)*
- `key R_z`: expr · olian ·  ¦\n\n · >\n\n\n\n ·  ,\n\n ·    \n\n ·  *\n\n ·  Escorts  *(init:  revers · itle · Inspectable · iversity · /Set)*
- `query S`:  currently · ---------------------------------------------------------------- ·  increasingly ·  unfortunately · \n\n\n\n\n\n\n\n\n ·  successfully · \n\n\n\n\n\n\n\n\n\n\n · :-  *(init: gew · ูล · -", · umat · apo)*
- `query S_z`: .getElementById · ucceeded · ently · ---------------------------------------------------------------- · ossier · ('[ · ır · 已  *(init: -Version · gew · ło · bfd · rido)*
- `query R`:  manoe · <![ · MOVED · eterminate · ekyll · ổ · rodu ·  că  *(init:  Trevor · throat · ¦ · 统 · Eu)*
- `query R_z`:  β · MOVED ·  manoe ·  {\n\n · ekyll · eterminate ·  ctypes · <![  *(init:  Trevor · Eu ·  ε ·  terrific · throat)*

**Top keys:**

-  1. Hadoop Common⏎  2⟪.⟫ HADO
-  at Albany, SUNY⏎Site Menu ▼⟪⏎⏎⟫Crimes
- Kingdom: Animalia⏎Phylum: Ar⟪throp⟫oda⏎
-  to know about valuation⏎⏎Read time: 3⟪ minutes⟫⏎⏎⏎As
- Contents of this Issue⏎⏎⏎Page 29 of ⟪75⟫⏎⏎2
-  Dis. 2007;13(3):⟪520⟫.⏎AMA
-  Mass Market Paperback⏎Number of Pages : 979⟪ Pages⟫⏎Status
- ⏎⏎Black Hole⏎⏎A black hole is a region⟪ of⟫ space from

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a newly created block. The second method⟦ in⟧  →  (). The first method in invoked⟪ when⟫ a  (0.46, h1)
-  to early July. In the northeastern United⟦ States⟧  →  . In Canada and northern regions⟪,⟫ they  (0.21, h1)
-  refused to rent apartments to black people,⟦ or⟧  →   secret for years, like the⟪ time⟫ he  (0.37, h1)
- 4. Moderate activity, walking or standing⟦ work⟧  →   Light activity, occasional walking,⟪ e⟫.g  (0.34, h1)
-  I enjoyed the movie that much more.⟦ ⏎⟧  →   to movie adaptation?⏎If I⟪ Stay⟫.  (0.34, h1)
-  its holdings and a huge number of employees⟦.⏎⏎⟧  →   a gun analogy. ⏎⏎⟪EA⟫ is  (0.29, h1)

#### L9 kv0 c90 (head h0) — work 0.022, rate 0.475 | cos(k, init)=0.31, cos(q, init)=0.55, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  A ·  a ·  an ·  An ·  The ·  the · —a · nThe  *(init: \tthe ·  basically ·  mainly ·  largely ·  freaking)*
- `key S_z`: (ix ·  A · "+\n ·  / · ::* · .– ·  a · ',(  *(init: \tthe · (the ·  fairly ·  teh ·  the)*
- `key R`: zen · vor · oretical · ertext · 're ·  foll ·  very · ensa  *(init: ses · atr · oretical ·  above ·  latter)*
- `key R_z`: zen ·  fim · ce · _intersect · snippet ·  descon · vor · bal  *(init: ses · atr · ologically ·  above ·  relevant)*
- `query S`:  abound ·  vastly ·  hopefully ·  largely ·  squarely ·  somehow ·  whim ·  understandably  *(init:  hopefully ·  abound ·  somehow ·  supposedly ·  oddly)*
- `query S_z`:  whim ·  abound ·  squarely ·  feas ·  onward ·  plight ·  vastly ·  underway  *(init:  somehow ·  supposedly ·  touted ·  ironically ·  decidedly)*
- `query R`:  specifically ·  Scientific ·  particularly ·  simply ·  *** ·  especially ·  essentially ·  when  *(init:  the · .\n\n ·  favor ·  just ·  “)*
- `query R_z`:  specifically ·  Scientific ·  *** ·  particularly ·  simply ·  especially ·  We ·  essentially  *(init:  the · .\n\n ·  favor ·  just ·  completely)*

**Top keys:**

-  mooch off others or the government. However,⟪ the⟫ church of
-  dark smoke spreading in the place of clean air.⟪ The⟫ house was
- ist'. Besides what does it matter to you?"⏎⟪The⟫ man chuckled
-  on the other hand, is a sniper rifle.⟪ The⟫ company takes
-  I feel it's important to take a look at⟪ the⟫ realities of
-  down the fitting materials to sort it out. In⟪ the⟫ event that
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  Ph.D., M.D.⏎Our grateful acknowledgement to⟪ the⟫ Princeton Bio

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  is in the midst of a data re⟦naissance⟧  →  ⟪The⟫ City  (0.80, h0)
-  At times the two countries have 'ag⟦reed⟧  →  ⟪Ele⟫ven  (0.78, h0)
-  Oct / Nov 2009⏎⏎Pin⟦ It⟧  →  ⟪Col⟫omb  (0.93, h0)
- can" or "can do". I⟦ firmly⟧  →  ⟪Ay⟫iti  (0.77, h0)
- ator of Flame⏎⏎Laura awoke to⟦ heat⟧  →  ⟪Pred⟫ator  (0.79, h0)
- ⏎Add New Page⏎⏎Ad blocker interference⟦ detected⟧  →  ⟪Arm⟫chair  (0.86, h0)

### L9 kv1

#### L9 kv1 c92 (head h3) — work 0.053, rate 0.403 | cos(k, init)=0.28, cos(q, init)=0.26, cos(k, q)=-0.07

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · …the · _the · (the · /the · —the ·  THE · THE  *(init:  the · The ·  The · the · nThe)*
- `key S_z`: _the · \tthe · InThe · …the · /the · .the ·  THE · —the  *(init:  the · the ·  The · The ·  a)*
- `key R`:  slightest · oretical ·  following · irs ·  same · alf · alth ·  latest  *(init: apro · oretical · oret ·  same · atk)*
- `key R_z`: chemes ·  slightest ·  ')' · RX · yang · .k · Avg · URING  *(init:  JDK · apro · THR · altar · _AP)*
- `query S`:  arguably ·  abound ·  hopefully ·  vastly ·  supposedly ·  largely ·  downright ·  blatantly  *(init:  itself ·  mainly ·  largely ·  admittedly ·  hopefully)*
- `query S_z`:  arguably ·  supposedly ·  presumably ·  abound ·  gladly ·  downright ·  Ironically ·  vastly  *(init:  unten ·  themselves ·  yourself ·  itself ·  være)*
- `query R`:  [ ·  w · provided ·  provided ·  [[ ·  favorite ·  W · provide  *(init:  weekdays · \r\n\r\n\r\n ·  G ·   \n\n\n · fred)*
- `query R_z`:  w ·  [ · provided · provide ·  provided ·  providing · Provide ·  [[  *(init: \r\n\r\n\r\n · \r\n\r\n ·   \n\n\n ·  G · fred)*

**Top keys:**

-  I did more and more research to figure out how⟪ the⟫ different pieces
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  Carey Martell, CEO of the company. "⟪The⟫ biggest problem
-  space so that I could keep the desktop clear.⟪ The⟫ INSE
-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  Business Management⏎⏎One’s perspective determines how they view⟪ the⟫ world.
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- —March 2007⏎⏎⏎Escher⟦ich⟧  →  ⟪⏎⏎⟫Volume  (0.98, h3)
-  For Download⏎Last checked : 21⟦ Minutes⟧  →  ⟪Read⟫ The  (0.97, h3)
- ⏎Actias luna⏎(Lin⟦na⟧  →  ⟪Act⟫ias  (0.85, h3)
-  attackers exploited a security flaw in Facebook’s⟦ “⟧  →  ⟪Cy⟫ber  (0.82, h3)
-  TX -- (SBWIRE) --⟦ ⟧  →  ⟪Crow⟫dfunding  (0.94, h3)
- 1269⏎⏎DFS Scalability: nam⟦en⟧  →  ⟪Uploaded⟫ image  (0.88, h3)

#### L9 kv1 c95 (head h3) — work 0.043, rate 0.565 | cos(k, init)=0.26, cos(q, init)=0.32, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  onstage ·  videog · -esque ·  cuz ·  vener ·  nostalg ·  whereby ·  innoc  *(init: """\r\n\r\n · """\n\n\n · __)\n\n\n · ()))\n\n · '))\n\n\n)*
- `key S_z`: VertexUvs · _funcs · ität · _indx · ków · _FMT · Cols · _ary  *(init: __)\n\n\n · /***************************************************************************\n · """\n\n\n · Scoped · """\r\n\r\n)*
- `key R`:  all · riz · etermin · ’ ·  until ·  themselves ·  against · ,  *(init: itter · Gem · %d · \r\n    \r\n · ocale)*
- `key R_z`:  all · riz ·  propre ·  the · , ·  when ·  until ·  Johannes  *(init: Gem · itter ·  freaking · \r\n    \r\n · %d)*
- `query S`:  hopefully ·  freaking ·  largely ·  arguably ·  somewhat ·  burgeoning ·  understandably ·  hype  *(init:  scientist ·  Flag ·  blew ·  storyline ·  lived)*
- `query S_z`:  geared ·  somewhat ·  waged ·  soaking ·  paving ·  arguably ·  freaking ·  clums  *(init: .INPUT ·  xnxx ·  locker ·  Flag ·  sqrt)*
- `query R`:  home ·  ba ·  eventually ·  ‘ ·  desc ·  making ·  work ·  to  *(init:  ordering ·  orders · IOD ·  second ·  juga)*
- `query R_z`:  ba ·  desc ·  to ·  repeatedly ·  making ·  eventually ·  fully ·  Fully  *(init:  ordering ·  orders ·  Casc ·  juga ·  second)*

**Top keys:**

-  agree more, and rest assured, as your friends⟪'/⟫family's
-  the family segment are those that appeal to parents fr⟪st⟫ by id
- ING JAVA Page 1068 1038 Java⟪TM⟫ 2
-  how that is even possible, but being a Mom⟪my⟫ does that
- The Gandhi I knew would have said that sexually assaulted⟪ females⟫ should commit
- , local businesses, and host governments and communities.⟪1⟫ It is
-  profiles.⏎⏎I agree with Todd that many people are⟪ endorsing⟫ others in
-  Change. Its a sobering reminder of the mess⟪ were⟫ in,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and rest assured, as your friends'/⟦family⟧  →   rest assured, as your friends⟪'/⟫family  (0.89, h3)
- , 13(3), 520⟦.⏎⏎⟧  →  520. doi:10.⟪320⟫1  (0.49, h3)
-  City.⏎Photo: Charlie Riedel⟦ (⟧  →  ⟪New⟫ Research  (0.82, h3)
-  OR⏎⏎Center for Problem-Oriented⟦ Pol⟧  →  ⟪201⟫5  (0.87, h3)
-  effectiveness under Hitler (emphasis mine):⏎⏎At⟦ his⟧  →  ⟪Tag⟫ Archives  (0.82, h3)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.88, h3)

#### L9 kv1 c70 (head h2) — work 0.019, rate 0.490 | cos(k, init)=0.49, cos(q, init)=0.47, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  abound ·  reportedly ·  stupidity ·  swirling ·  hopefully ·  omnip ·  helping ·  irresponsible  *(init:  }\r\n ·  he ·  {\r\n · }\r\n ·  }\n)*
- `key S_z`:  damit ·  présent · .desc · unwrap · .HORIZONTAL ·  Beirut · rowning ·  rods  *(init:  contiene ·  are ·  {\r\n · PERTIES ·  grupo)*
- `key R`: alus · ير ·  aj · /hooks · raj · ös · Reviewer · uche  *(init: --[ · uth · pu · --\n\n · oola)*
- `key R_z`:  aj · raj · alus · /hooks ·  besides · iks · ير ·  join  *(init: --\n\n · --[ · bj · oola · uth)*
- `query S`:  abound ·  squarely ·  looming ·  outpost ·  touted ·  rampant ·  oddly ·  murky  *(init:  owns ·  angst ·  geared ·  owner ·  booth)*
- `query S_z`:  outpost ·  abound ·  oasis ·  touted ·  obsess ·  voyeur ·  outings ·  squarely  *(init:  nudity · pagesize ·  owns ·  filesize ·  songwriter)*
- `query R`: /st ·  and · `` · вер ·  Only ·  `` ·  precisely · ossa  *(init: \xa0 · obar · \xa0\xa0\xa0 ·  note ·  being)*
- `query R_z`: /st · /con ·  Only ·  and · /h · /s · вер · /p  *(init:  being · obar · 019 · ategory · .cat)*

**Top keys:**

-  need to convert your energy to use regular appliances⟪⏎⏎⟫Like I
-  means not letting mismatched socks get in the way⟪.⏎⏎⟫Wearing
- . Peak⏎⏎The Problem of Crimes Against Tourists⟪⏎⏎⟫This guide
-  Page⏎⏎Chapter 5: My First Sortie⟪⏎⏎⟫We are
- Twenty-Nine Medical Causes of “Schizophrenia⟪”⏎⏎⟫Excerpt
- How a large protein complex assembles in a cell⟪.⏎⏎⟫MOL
-  "favorite" misintepreted Scripture passages⟪⏎⏎⟫One of
-  This is not going to get any better anytime soon⟪.⏎⏎⟫Vesa

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  biomedical applications.⏎⏎In the News⟦⏎⏎⟧  →   and for biomedical applications⟪.⏎⏎⟫In  (0.28, h2)
-  than a couple of days at a time⟦.⏎⏎⟧  →   couple of days at a time⟪.⏎⏎⟫On  (0.83, h2)
-  position as a leader in the furniture market⟦.⟧  →   able to save his furniture business⟪.⏎⏎⟫Gu  (0.28, h2)
-  reduce the impact they have on the environment⟦.⏎⏎⟧  →   impact they have on the environment⟪.⏎⏎⟫Before  (0.48, h2)
- Photo: Charlie Riedel (AP⟦)⏎⏎⟧  →  -Related Deaths to Climate Change⟪⏎⏎⟫The  (0.68, h2)
- ya Isoflavones and Vitamins⟦⏎⟧  →  ? Would soy balance me out⟪?⏎⟫no  (0.29, h2)

#### L9 kv1 c110 (head h2) — work 0.013, rate 0.445 | cos(k, init)=0.33, cos(q, init)=0.40, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`:  rugby ·  Roch ·  shr ·  Gra ·  surgical ·  graf ·  research ·  spear  *(init:  campuses ·  masc ·  museums ·  municipalities ·  Rutgers)*
- `key S_z`:  graf ·  Gra ·  gra ·  rugby ·  méd ·  Roch ·  scr ·  Scr  *(init:  mattresses ·  masc ·  Madagascar ·  Rutgers ·  Manit)*
- `key R`: (es · folk · (s · pee · mens · lint · man ·  object  *(init: lds · ettes ·  hosting · /Card · sters)*
- `key R_z`: (es · -making · Ranked · folk ·  object · maker · Woman · object  *(init: lds · ettes · /Card · folk · sters)*
- `query S`: scr ·  research ·  hair ·  shr · \tr ·  re ·  racing ·  song  *(init:  mansion ·  clans ·  masc ·  museum ·  museums)*
- `query S_z`: scr ·  shr ·  ref ·  racing · sher · ,r · ,res ·  massage  *(init:  masc ·  compan ·  mansion ·  mammals ·  clans)*
- `query R`: ematic · inja · writing ·  retard · houses · ips · izzes · estre  *(init:  owner ·  franchise ·  owners · akers ·  specializing)*
- `query R_z`: ematic ·  CARE ·  retard ·  SER · Keyword · =f · Fi · inja  *(init:  franchise ·  owner ·  owners ·  franchises · portal)*

**Top keys:**

- fy everyone if you're going to be a family⟪ restaurant⟫. It
- , San Francisco or Seattle, try building [a⟪ store⟫] and
-  a tendency to be more prone to develop tension-type⟪ headaches⟫ more easily
- ⏎⏎One feature that I really wanted in a standing⟪ desk⟫ is some
- owered Tiny House⏎⏎Part of the appeal of tiny⟪ houses⟫ is the
-  rage these days if you are an avid fan of⟪ cocktails⟫. In
-  company is worth. You may want to sell your⟪ business⟫ or offer
-  family of samādhi ("concentration")⟪ meditation⟫ practices.[

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a tension-type headache is usually less severe⟦,⟧  →   presses on them. A similar⟪ headache⟫ is  (0.42, h2)
-  methods are commonly used. Valuations can⟦ also⟧  →   methods are commonly used. Val⟪uations⟫ can  (0.42, h2)
- , Gabrielle changed the nature of the⟦ film⟧  →   was researching her idea for the⟪ film⟫.⏎⏎  (0.35, h2)
-  in diameter. In practice, a stellar⟦ black⟧  →  onomers have identified numerous stellar⟪ black⟫ hole  (0.25, h2)
-  simply to make a better cocktail.⏎⏎C⟦ock⟧  →   you are an avid fan of⟪ cocktails⟫.  (0.38, h3)
-  to the site. The videos can be⟦ too⟧  →   obvious to the average Joe uploading⟪ videos⟫ to  (0.41, h2)

### L9 kv2

#### L9 kv2 c68 (head h4) — work 0.445, rate 0.468 | cos(k, init)=0.54, cos(q, init)=0.17, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  murky ·  luckily ·  mainly ·  strangely ·  yeah ·  weird ·  rightly  *(init:  speculate ·  Interestingly ·  innovate ·  highlighting ·  thankfully)*
- `key S_z`: _own ·  nutshell · gement ·  venir ·  haired ·  whopping ·  widen ·  Mystic  *(init:  speculate ·  moreover ·  Interestingly ·  lacks ·  argue)*
- `key R`: /ex · ioni ·  `[ ·  QtGui · Reviewed ·  Figure · `` · -cl  *(init:  Figure · mont · .tv · dent · \xa0)*
- `key R_z`: /ex ·  QtGui · ioni ·  ax ·  Figure · Figure · -cl · CV  *(init:  Figure ·  ate · Figure · ternal · .tv)*
- `query S`:  largely ·  freaking ·  strangely ·  vastly ·  arguably ·  abound ·  squarely ·  oddly  *(init:  largely ·  freaking ·  supposedly ·  understandably ·  hopefully)*
- `query S_z`:  geared ·  strangely ·  sheer ·  squarely ·  shimmer ·  freaking ·  worldly ·  wholly  *(init:  decidedly ·  supposedly ·  largely ·  freaking ·  dangerously)*
- `query R`: , ·  that ·  ba ·  at ·  and ·  flex ·  Ba ·  research  *(init:  ― · nton ·  closed · closed · ius)*
- `query R_z`: , ·  ba ·  at ·  that ·  and ·  Ba ·  flex ·  attn  *(init:  ― ·  closed · closed · nton ·  molecular)*

**Top keys:**

-  vintage-era hockey. What-the-#@!%⟪#⟫ is prime
- ode throughput impacted becuase of global FSNames⟪ystem⟫ lock⏎⏎⏎⏎
- ⏎⏎Crimes Against Tourists⏎⏎Guide No.⟪26⟫ (200
- Ice cream cone cupcakes were a huge hit!⏎⏎Had⟪ley⟫ had a
-  6 18 Next⏎"yep news⟪ tower⟫. but
-  the screen.⏎⏎‘Combatant No. 596⟪03⟫, please
-  phase in US global militarization / FRFI ⟪211⟫ Oct /
-  I know. Everyone is living together at Fraser's⟪ Ridge⟫. Jamie

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- artmentalization⏎⏎Academic article⏎⟦ ⟧  →  ⟪•⟫ E  (0.87, h4)
-  compression camouflage and other binding to Nice Breast⟦ R⟧  →  ⟪G⟫yn  (0.95, h4)
-  derived from the Nutrient Reference Values for⟦ Australia⟧  →  ⟪Learn⟫ About  (0.86, h4)
-  to implode. Put those two into the⟦ sm⟧  →  ⟪Arm⟫chair  (0.93, h4)
- 13(3), 520.⏎⏎To⟦ the⟧  →  ⟪⏎⏎⟫Volume  (0.87, h4)
-  as:"Communication and Individual Perception," in⟦ The⟧  →  ⟪Communication⟫ and  (0.88, h4)

#### L9 kv2 c107 (head h4) — work 0.014, rate 0.517 | cos(k, init)=0.17, cos(q, init)=0.33, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`: Ba · La ·  Brazilian · ARA ·  Erie ·  African · Atomic · Azure  *(init: ()))\n\n · ño · )'],\n · "}\n\n · ])\r\n\r\n)*
- `key S_z`: .Azure · ğer · Atomic · ABA · ARA · ACLE · vale · OLA  *(init: ño · ูล · eno · ols · ")])*
- `key R`: din · kul · ULE · post · erro · sure ·  pong ·  post  *(init: ′ ·  batter · inja · ens · ″)*
- `key R_z`: -MM · SENSOR · .cvtColor · Translatef · ,start · LD · TERN ·  Torres  *(init:  batter ·  abdom · ′ · inja · ('\\\\)*
- `query S`: La · ela ·  La · AE · LA · Bo · ABA · Á  *(init:  z ·  Z ·  M ·  E · ()))\n\n)*
- `query S_z`: ABA · ola · ela · La · ala · efa · ila · ina  *(init:  The ·  M ·  z ·  Z ·  E)*
- `query R`: rita · eeee · loor · _true · ej · erde · stra · bern  *(init: apon · thon · ople · uds · ldb)*
- `query R_z`: _TRUE · _true · eeee · _Show · _SE · _AND · eee ·  breat  *(init: _loop ·  VH · apon · ople ·  SPL)*

**Top keys:**

-  IKEA TV console hack⏎⏎⏎⏎  • IKEA⟪ L⟫ACK TV
-  Mahāyāna⏎Vajrayā⟪na⟫ · Early
-  in many people, every weight is gyno⟪ nipples⟫ fat inverted
-  their Indiegogo project for "Martell⟪ TV⟫", a
-  phase in US global militarization / FRFI ⟪211⟫ Oct /
- 've reposted it below.⏎⏎  • Soya⟪ Iso⟫flav
- , 2014⏎⏎Sisterhood of the⟪ World⟫ Bloggers
-  Cyrus is to Hilary Duff.⏎⏎The Calgary⟪ Kingston⟫ hockey phen

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- s to Reconsider Building a Solar⟦-P⟧  →   Think You Want A Solar-P⟪owered⟫ Tiny  (0.42, h4)
-  Lover ♥ Martin⏎    2019⟦-⟧  →  ⏎    2019-⟪04⟫-  (0.58, h4)
-  surgery. In most females, Gyn⟦ecom⟧  →  ⏎⏎types of gynecom⟪ast⟫ia  (0.21, h4)
- , which causes some developmental limitations and enhances⟦ others⟧  →  , which causes some developmental limitations⟪ and⟫ enhances  (0.73, h4)
- . (2007). Escherich⟦ia⟧  →  7⏎⏎⏎Escherichia⟪ coli⟫ Cluster  (0.39, h4)
- āyāna⏎Vajray⟦ā⟧  →  da · Mahāyā⟪na⟫⏎  (0.52, h4)

#### L9 kv2 c73 (head h5) — work 0.013, rate 0.481 | cos(k, init)=0.66, cos(q, init)=0.74, cos(k, q)=-0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  hopefully ·  downright ·  largely ·  solely ·  innovate ·  kinda ·  wisely ·  merely  *(init:  hopefully ·  largely ·  downright ·  oddly ·  thankfully)*
- `key S_z`:  vicinity ·  dearly ·  wisely ·  oneself ·  aboard · -esque ·  whereabouts · -minus  *(init:  largely · -esque ·  dearly ·  aside · -ish)*
- `key R`: fully · semblies · spar · ently · ably · IQUE · heets · yet  *(init: вет · &nbsp ·  Más ·  timp · &quot)*
- `key R_z`: fully · spar · semblies · ently · iversal · 104 · ponent · 长  *(init: вет · 051 ·  timp ·  putting ·  Más)*
- `query S`: """\r\n\r\n · ')\r\n\r\n · '))\n\n\n · ()))\n\n · """\n\n · '))\n\n · """\n\n\n · )]\n\n  *(init: """\r\n\r\n · '))\n\n\n · ')\r\n\r\n · ()))\n\n · """\n\n\n)*
- `query S_z`: IMITER ·  -*-\n · tbody · ."""\n · """\r\n\r\n · """\n · """\n\n\n · "]=  *(init:  ),\r\n · >',\n ·  -*-\n · ']},\n · ")},\n)*
- `query R`: ilib · uce · ORM · orm ·  madre · û · inator · ól  *(init:  Cond · ól · utherland · URNS · IRON)*
- `query R_z`:  Bbw · ilib · ì · orraine ·  Buccaneers · -login · Skeleton · ū  *(init:  Cond · URNS ·  precisa · utherland ·  Blowjob)*

**Top keys:**

-  authenticity, also its imperfections, which are easy⟪ enough⟫ to live
-  but to define the degree of similarity—or, more⟪ specifically⟫, to
- , we were collecting and creating data—and that’s⟪ where⟫ the story
-  or an Accredited Practising Dietitian (as⟪ appropriate⟫) before
-  the brain undergoes a sudden acceleration/deceleration⟪ movement⟫ (as
-  of space from which nothing can escape was not fully⟪ appreciated⟫ for another
- atha (Sanskrit; also orthographically roman⟪ized⟫ to sham
-  trying to build a team that is meant for vintage⟪-era⟫ hockey.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  It is truly the most ridiculous thing I⟦’ve⟧  →  ulous Thing I’ve He⟪ard⟫⏎⏎  (0.43, h4)
-  incorporate in your research effort. You should⟦ start⟧  →  1⏎⏎You should never start⟪ out⟫ asking  (0.98, h4)
-  tell you why Indian Idol is becoming such⟦ a⟧  →   Idol 4 is such a⟪ compelling⟫ show  (0.91, h4)
-  where the story ended. Systems became data⟦ dumping⟧  →  ⟪The⟫ City  (0.80, h5)
-  beginning of ⏎      time. The mentioning⟦ of⟧  →  ⟪It⟫'s  (0.84, h5)
- ish) blog post. Also it would⟦ be⟧  →  ?⏎⏎⏎Of course it would be⟪ easy⟫ to  (0.94, h4)

#### L9 kv2 c19 (head h4) — work 0.013, rate 0.493 | cos(k, init)=0.23, cos(q, init)=0.25, cos(k, q)=+0.32

**Lens reads (trained; init in parentheses):**

- `key S`:  cybersecurity ·  neuroscience ·  Psychology ·  Neuroscience ·  toolkit ·  Investigations ·  campaigning ·  UNIVERSITY  *(init: 455 · 845 · sw · 55 · Ay)*
- `key S_z`:  Brunswick · ABCDEFGHIJKLMNOPQRSTUVWXYZ ·  KERNEL · VERBOSE ·                                                                                ·  Psychology ·  UNIVERSITY ·  RTS  *(init: 845 · abras · xaf · _sw · ARGS)*
- `key R`: арт ·  sotto · iano · ductor · apolis · neh · ussian · rossover  *(init: ahoo ·  ones · klass · jad · struction)*
- `key R_z`:  sotto · ductor ·  Aqua · ocomplete ·  Blogger · iano ·  commenter · informatics  *(init: klass · ahoo · struction ·  salt ·  prefer)*
- `query S`:  cybersecurity · ustainability ·  Sustainability ·  sustainability ·  Brunswick ·  Neuroscience ·  UNIVERSITY ·                                                                                 *(init: 845 · afs · 545 · ******** · Ars)*
- `query S_z`:  Brunswick ·                                                                                ·  Nicholson ·                                                                               ·                                                                                 · ustainability ·  cybersecurity ·  UNIVERSITY  *(init: ******** · 845 · adors · abras · xaf)*
- `query R`: ™ · etwork ·  Terms ·  forums · alsa · ¿ ·  survey ·  forum  *(init: iste · anson · auss · ior · agh)*
- `query R_z`: ¿ · ™ ·  forums · (NS ·  Terms ·  Round ·  forum · etwork  *(init: anson · 01 · 02 · direct ·  Modification)*

**Top keys:**

- 4⏎⏎Sisterhood of the World Bloggers⟪ Award⟫⏎⏎I
- 12/26/2012 -- Martell Brothers⟪ Studios⟫, LLC
- ⏎Add New Page Talk0⏎⏎⏎Transpersonal Psychology⟪:⟫ Integral ·
- , Trevoy made the front cover of Platinum Urban⟪ Magazine⟫'s 
- .D.⏎Our grateful acknowledgement to the Princeton Bio Brain⟪ Center⟫ for permission
-  below courtesy of Ben Root from the awesome Home Power⟪ magazine⟫. You
- 's Happening⏎⏎The Biggest Stories Of The Week⟪ (⟫August 
-  and order of the community.⏎⏎The American Heritage Dictionary⟪ of⟫ the English

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  sun sets behind a smokestack in Kansas⟦ City⟧  →   a smokestack in Kansas City⟪.⏎⏎⟫The  (0.95, h4)
- About Martell Brothers Studios⏎Martell⟦ Brothers⟧  →   at⏎⏎About Martell Brothers⟪ Studios⟫⏎  (0.31, h4)
-  for the Sisterhood of the World Blog⟦gers⟧  →  hood of the World Bloggers⟪ Award⟫⏎⏎  (0.90, h4)
-  the materials that you need.⏎⏎House Ren⟦ovation⟧  →  Home Renovation⟪ Ideas⟫ –  (0.78, h4)
-  September.This is the start of the US⟦-China⟧  →   the start of the US-China⟪ trade⟫ war  (0.33, h4)
-  Happening⏎⏎The Biggest Stories Of The⟦ Week⟧  →  The Biggest Stories Of The Week⟪ (⟫August  (0.84, h4)

### L9 kv3

#### L9 kv3 c68 (head h7) — work 0.063, rate 0.521 | cos(k, init)=0.23, cos(q, init)=0.43, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`:  swirling ·  believable ·  stupidity ·  tonight ·  centerpiece ·  gatherings ·  Disconnect ·  overclock  *(init:  destroying ·  destroys ·  overpower · \tthe ·  harming)*
- `key S_z`:  swirling ·  interracial ·  ofstream ·  erotica ·  orgy ·  Blowjob ·  garment ·  Iranians  *(init:  localize ·  overpower · \tthe ·  skewed ·  piercing)*
- `key R`:  and ·  or · anna ·  Figure · kap ·  such · riz · erb  *(init:  following ·  likes ·  resulting · oretical ·  ($()*
- `key R_z`:  and ·  Figure · anna ·  before ·  ant · kap · Figure ·  Prescott  *(init:  resulting ·  (+ ·  following ·  likes ·  confines)*
- `query S`:  hopefully ·  largely ·  squarely ·  abound ·  freaking ·  arguably ·  supposedly ·  heavily  *(init:  heavily ·  abound ·  vastly ·  squarely ·  wildly)*
- `query S_z`:  thwart ·  squarely ·  instrumental ·  Ironically ·  hopefully ·  eclectic ·  handshake ·  abound  *(init:  piercing ·  frivol ·  indiscrim ·  \u200b\u200b ·  predomin)*
- `query R`:  also · \xa0 ·  Over ·  only ·  ALSO · ..."\n ·  *** · \xa0\n  *(init:  over · quences ·  recognised · lycer · free)*
- `query R_z`:  also ·  *** ·  ALSO ·  Over ·  only ·  Str · _str ·  flex  *(init:  over · quences ·  recognised · lycer · free)*

**Top keys:**

-  a Lawyer⏎⏎More Options⏎⏎Donald Sterling, Free⟪ Speech⟫, and
-  is nice, but some of the melodies between the⟪ girls⟫ hurt my
-   • Soya Isoflavones and Vit⟪amins⟫⏎   
-  convincing a bar or restaurant owner that the risk of⟪ illness⟫ is small
-  that nothing should be done for the poor on a⟪ political⟫/structural
- , in the middle of people wanting to start a⟪ war⟫. Then
-  unknown and doubtless varies in relation to pretest⟪ probability⟫, depending
-  Probably you were under the influence of a Uranus⟪ transit⟫. When

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  I'm aware of:⏎⏎1) "⟦The⟧  →  ⟪Thursday⟫,  (0.90, h7)
- , November 8, 2014⟦⏎⏎⟧  →  ⟪This⟫ blog  (0.87, h7)
-  beginning of ⏎      time. The mentioning⟦ of⟧  →  ⟪It⟫'s  (0.91, h7)
-  shouldn't take you long: Skylanders⟦:⟧  →  ⟪The⟫ Biggest  (0.55, h7)
- uldip launched into Jee Karda⟦ from⟧  →  ⟪Sunday⟫,  (0.75, h7)
- 2. HADOOP-1269⟦⏎⏎⟧  →  ⟪Uploaded⟫ image  (0.92, h7)

#### L9 kv3 c95 (head h6) — work 0.048, rate 0.423 | cos(k, init)=0.62, cos(q, init)=0.63, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`: …the · nThe · :The · .The ·  The · The · THE · >The  *(init: """\r\n\r\n · ==========\n · )]\n\n · ()))\n\n · })\r\n\r\n)*
- `key S_z`:  ''\r\n · ("""\n ·  sulla ·  atas · =''\n ·  "")\n · :The · nThe  *(init: ==========\n · tbody · /***************************************************************************\n · Scoped · *******\n)*
- `key R`:  following · oria ·  slightest ·  brightest ·  hardest · oretical ·  simplest · ession  *(init:  following · —you · —is ·  easiest ·  hardest)*
- `key R_z`: ession ·  hardest ·  Biz ·  following · ortal ·  brightest ·  easiest · oria  *(init:  following · —you ·  freaking ·  @" · Gem)*
- `query S`:  freaking ·  abound ·  hopefully ·  whim ·  squarely ·  largely ·  supposedly ·  understandably  *(init:  freaking ·  largely ·  primarily ·  mostly ·  incredibly)*
- `query S_z`:  whim ·  clums ·  freaking ·  abound ·  \u200b\u200b ·  miser ·  squarely ·  geared  *(init:  freaking ·  incredibly ·  those ·  mucho ·  primarily)*
- `query R`:  when ·  using ·  only ·  favor ·  automatically ·  a ·  fav ·  that  *(init:  inf ·  fellow · otics · obar ·  mov)*
- `query R_z`:  when ·  using ·  automatically ·  only ·  for ·  if ·  a ·  trying  *(init: ")),\n ·  DOMAIN · Iso ·  wasting ·  inf)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  I did more and more research to figure out how⟪ the⟫ different pieces
- --1,200 people a day are moving to⟪ the⟫ state,
-  save his career. Almost any player that comes to⟪ the⟫ Bluehole
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  See map.⏎⏎Life cycle[edit]⏎⏎Based on⟪ the⟫ climate in
-  Carey Martell, CEO of the company. "⟪The⟫ biggest problem

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to a Server there in order to create⟦/change⟧  →  ⟪Take⟫ the  (0.96, h7)
-  a security flaw in Facebook’s “View⟦ As⟧  →  ⟪Cy⟫ber  (0.83, h7)
- ulsions, irritability, difficulty in⟦ concentrating⟧  →  ⟪Thursday⟫,  (0.71, h7)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.91, h7)
-  front door. They are trying to break⟦ into⟧  →  ⟪Why⟫ “  (0.83, h7)
- .⏎⏎3) "No one can see⟦ the⟧  →  ⟪Thursday⟫,  (0.74, h7)

#### L9 kv3 c42 (head h7) — work 0.018, rate 0.447 | cos(k, init)=0.49, cos(q, init)=0.53, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`:  Queen · Latin · oglobin · _white · _mysql · \tThe ·  singing · Queen  *(init: idas · Pel · Miami · ол · 平)*
- `key S_z`: oglobin · _mysql · Latin · _white ·  Latin · _ring · atin · =['  *(init: anton · 平 · Pel ·  adel · ropolis)*
- `key R`: esson ·  etc · ency · Certificates · orum · osten ·  emitted · system  *(init: foreign ·  system ·  systems ·  evacuated · oreal)*
- `key R_z`: Certificates · Bonus · utschen ·  emitted ·  Compact ·  compact ·  (; · ा  *(init: foreign · _home ·  system ·  systems ·  má)*
- `query S`:  *_ ·  -, ·  Queen · (_, ·  (?, ·  churches ·  church · *_  *(init: Decre · \tnew · \tv · _dimension · .B)*
- `query S_z`: (_, · *_ ·  *_ ·  (?, ·  -, · (AF ·  domic · .gstatic  *(init: .replace ·  bitcoins · Decre · INDOW · (Convert)*
- `query R`: orsi ·  boob · langs ·  '-- ·  convertible · lover · utf ·  certificates  *(init:  transport ·  cost · lands ·  headquarters · avi)*
- `query R_z`:  boob · orsi · langs ·  '-- ·  convertible · dtype · utf · _ssl  *(init:  reduced ·  transport · transport · lands ·  transports)*

**Top keys:**

- , rather than provide power lines and large-scale alternating⟪ current⟫ power production
- ism⏎Drug intoxications⏎Folic acid/B⟪12⟫ deficiency⏎
- ' showers and told them to admire the "beautiful⟪ black⟫ bodies."⏎⏎
-  (in the USA at least) are wired for⟪ AC⟫, all
-  to 3 litres of sugar solutions containing 4⟪%⟫ of sugar
-  containing millions of microscopic fibers suspended in cerebrosp⟪inal⟫ fluid.
-  the art of love-making was declared the revelation of⟪ the⟫ gods and
-  sepals. Lily flowers typically have six stam⟪ens⟫ within each

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  rather than provide power lines and large-scale⟦ alternating⟧  →   provide power lines and large-scale⟪ alternating⟫ current  (0.69, h7)
- imulating hormone) followed by LH (⟦L⟧  →  Follicle-stim⟪ulating⟫ hormone  (0.24, h7)
- , all our appliances are designed to run⟦ on⟧  →   at least) are wired for⟪ AC⟫,  (0.40, h7)
- : A disease caused by a lack of⟦ Vitamin⟧  →  ⏎Drug intoxications⏎F⟪olic⟫ acid  (0.37, h7)
-  example, if you are pregnant or breast⟦-⟧  →  , if you are pregnant or⟪ breast⟫-  (0.80, h7)
-  players' showers and told them to admire⟦ the⟧  →   he refused to rent apartments to⟪ black⟫ people  (0.34, h7)

#### L9 kv3 c124 (head h7) — work 0.016, rate 0.501 | cos(k, init)=0.65, cos(q, init)=0.59, cos(k, q)=+0.41

**Lens reads (trained; init in parentheses):**

- `key S`:  creatures ·  enemies ·  mankind ·  sucess ·  conquer ·  diseases ·  burdens ·  crimes  *(init:  nuisance ·  dangerous ·  burdens ·  disruptive ·  diseases)*
- `key S_z`: rowable · Enemies · collapsed ·  creatures ·  enemies ·  prey ·  destin · .getChildren  *(init:  decisions ·  nuisance · trusted ·  aggress ·  ordeal)*
- `key R`:  economically · ita · /people · bil · -related · aland · -def ·  living  *(init:  either ·  against ·  themselves ·  whatever ·  or)*
- `key R_z`:  economically · Recognizer · -seeking · -threatening · ita ·  exploitation · Those · crime  *(init:  either ·  exploit ·  against · —or ·  whatever)*
- `query S`:  getMax ·  pois · -acre · Destination ·  powerful · Discover ·  determines · terrain  *(init:  consequences · ------------- ·  squid · WITHOUT · Scoped)*
- `query S_z`:  pois · /Create ·  getMax · _growth · FLICT · _allocate · Translatef · -acre  *(init: .available · WITHOUT · Allows ·  squid · -------------)*
- `query R`: ihad ·  entertained ·  prey · ivos ·  pleasing ·  conflicts · social ·  Starr  *(init: oner ·  lee · res ·  relations · ícia)*
- `query R_z`:  entertained ·  conflicts ·  pleasing · ihad · ivos ·  cater ·  prey ·  criminals  *(init:  lee · oner · res ·  resultList · License)*

**Top keys:**

-  is in favor of having no one trained to confront⟪ crime⟫ and law
- Each cell must keep millions of protein molecules properly⟪ functional⟫ and avoid
-  when genetic drift exists within the reservoir, leading to⟪ dissemination⟫ of highly
-  rational propaganda in favor of action that is consonant⟪ with⟫ the enlightened
-  strong Israel is a sine qua non for attaining⟪ peace⟫ in the
-  easy mark.⏎  • The location is conducive to⟪ crime⟫, due
-  about mentally and physically challenged adults and their desire for⟪ love⟫ to a
-  patently false claim that Canadians owe their “lib⟪erty⟫” to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  be by pushing myself to be that person⟦ they⟧  →   inspire people to be the greatest⟪ person⟫ they  (0.25, h7)
-  Everyone you cared or have ever wanted to⟦ protect⟧  →   want everyone you loved? Everyone⟪ you⟫ cared  (0.16, h6)
-  an obsessive concern with past, conceptualization⟦ about⟧  →   are principally an obsessive concern with⟪ past⟫,  (0.63, h7)
- lational modifications, elimination of⟦ non⟧  →   keep millions of protein molecules properly⟪ functional⟫ and  (0.57, h7)
-  of genetic similarity and the probability of point⟦-source⟧  →   the probability of their deriving immediately⟪ from⟫ the  (0.31, h7)
-  is not consonant with anybody’s enlightened⟦ self⟧  →   consonant with the enlightened self⟪-interest⟫ of  (0.61, h7)

### L9 kv4

#### L9 kv4 c68 (head h9) — work 0.061, rate 0.471 | cos(k, init)=0.72, cos(q, init)=0.72, cos(k, q)=-0.00

**Lens reads (trained; init in parentheses):**

- `key S`:  swirling ·  Busty ·  glamorous ·  cornerstone ·  sparkle ·  cynical ·  vintage ·  murky  *(init:  hefty ·  swirling ·  murky ·  sparkle ·  shimmer)*
- `key S_z`:  creampie ·  Cumberland ·  nackt ·  Rosenstein · _processors ·  Suffolk ·  Busty · ottenham  *(init:  handbook ·  ctor · ungalow ·  Busty ·  swirling)*
- `key R`:  or · /m ·  and · /s · /r · /j · /sp · /pr  *(init: egin · rix ·  Proj · iscard ·  Project)*
- `key R_z`: /s · /m · /r · /j · /pr · /c · /b · /sp  *(init: egin ·  Proj ·  equ · iscard · projects)*
- `query S`:  abound ·  squarely ·  shy ·  hugely ·  freaking ·  largely ·  glorious ·  hopefully  *(init:  abound ·  largely ·  understandably ·  questionable ·  arguably)*
- `query S_z`:  shy ·  shallow ·  squarely ·  crunchy ·  hearty ·  glorious ·  abound ·  of  *(init:  decidedly ·  questionable ·  exclusively ·  abound ·  famously)*
- `query R`:  happily ·  contact ·  fill ·  acquaint ·  host · .ask ·  honor · \xa0  *(init:  host · iku ·  munch · idor ·  bias)*
- `query R_z`:  happily · _str ·  acquaint ·  fill ·  Fully ·  fully · .ask ·  contact  *(init:  munch ·  host · iku ·  bias · idor)*

**Top keys:**

-  is, it was a long time coming -- his⟪ racism⟫ was an
-  outside institution with a 2 week history of ch⟪ills⟫ and non
-  suicide by some grotesque means (true to his⟪ Jain⟫ philosophy of
-  is the train wreck that happens when everyone starts to⟪ sing⟫. But
- LinkedIn's Endorsements feature, a way to⟪ recommend⟫ connections'
- : Gupta et al. raise important issues regarding molecular⟪ profiling⟫ as an
-  on your internet browser to use the DI calculator.⏎⏎⟪kJ⟫ per day
- , OR⏎⏎Center for Problem-Oriented Pol⟪icing⟫⏎⏎Power

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Cap Haitian or the Artib⟦on⟧  →  ⟪Ay⟫iti  (0.79, h9)
- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.96, h9)
-  companion piece to last year’s Master of⟦ Man⟧  →  ⟪Pred⟫ator  (0.76, h9)
-  Page⏎Add New Page Talk0⏎⏎⏎⟦Trans⟧  →  ⟪Psych⟫ology  (0.71, h9)
-     : 00⏎⏎The cost⟦ of⟧  →  ⟪A⟫pt  (0.86, h9)
-  you this rule: 'The one who⟦ is⟧  →  ⟪Thursday⟫,  (0.65, h9)

#### L9 kv4 c19 (head h8) — work 0.059, rate 0.425 | cos(k, init)=0.25, cos(q, init)=0.54, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`: …the ·  The ·  THE · \tthe · The ·  the · >The · -The  *(init: \n\n\n\n\n\n\n · `;\n\n · /\n\n\n · */\n\n · */\n)*
- `key S_z`: ~~~~~~~~~~~~~~~~ ·  {{{ · ~~~~~~~~ · .fp ·  Schro ·  THE · …the ·  The  *(init: -\n · .Msg · `;\n\n · Rejected · MOD)*
- `key R`:  following ·  same ·  likes ·  latest · oretical ·  newest · ilver ·  slightest  *(init: ogl · OTH · ion · :D · ione)*
- `key R_z`: ilver ·  likes ·  same ·  beginning ·  following ·  Academy ·  так ·  smallest  *(init: OTH · :D · ogl · airo · /format)*
- `query S`:  freaking ·  angst ·  mostly ·  sheer ·  Mostly ·  rant ·  weird ·  downright  *(init:  JUST ·  OMG ·  OWN ·  LOVE ·  freaking)*
- `query S_z`:  Skyrim · inherits ·  rant ·  rift ·  angst ·  sheer ·  Sevent ·  rim  *(init:  OWN ·  JUST ·  OMG ·  Ground · 》)*
- `query R`:  a ·  Prop ·  loads ·   · -lo ·  Init · DMI · nock  *(init: rah · imax · DMI ·  sincerely · kdir)*
- `query R_z`:  Prop ·  a · -lo ·  Linda ·  loads ·  entirely ·  jan ·  PRO  *(init:  sincerely · rah · imax · DMI · kdir)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  I did more and more research to figure out how⟪ the⟫ different pieces
-  M&A and new-builds--will occur in⟪ the⟫ coming months
-  is..........can i connect to another Server through⟪ the⟫ internet?
-  Entrepreneurs. Trevoy's inspiration comes from⟪ the⟫ importance of
-  one is going to mourn Donald Sterling's departure from⟪ the⟫ NBA.
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  January 19, 2013⏎⏎⟦Filed⟧  →  ⟪K⟫ur  (0.89, h8)
- ," in The Business Professor, updated September⟦ ⟧  →  ⟪Communication⟫ and  (0.95, h8)
-  2013) - News -⏎Switch⟦ Lights⟧  →  ⟪The⟫ Biggest  (0.95, h8)
-  at Evil Organization⏎Author / Cherub⟦im⟧  →  ⟪Chapter⟫   (0.86, h8)
-  for Problem-Oriented Policing⏎⏎⟦Power⟧  →  ⟪201⟫5  (0.82, h8)
- 5669463776_afe945920⟦c⟧  →  ⟪Say⟫ it  (0.92, h8)

#### L9 kv4 c49 (head h8) — work 0.040, rate 0.348 | cos(k, init)=0.24, cos(q, init)=0.55, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`: __), · )， · “, · /, · ))? · ”， · ."), · :],  *(init: )'],\n · ==========\n · """\r\n\r\n ·  -*-\n · ูล)*
- `key S_z`: /", · __), · ."), · ”， · ")), · /, · ]", · ",  *(init: ==========\n · /***************************************************************************\n · ertas · \']", · ",-)*
- `key R`:  hence · ¹ ·  especially ·  consequently ·  therefore · éré · /or ·  possibly  *(init: ses · /"+ · +": · claimer · []")*
- `key R_z`:  hence ·  especially · ¹ ·  therefore ·  consequently ·  although ·  essentially ·  possibly  *(init: /"+ · +": · ses · 739 · []")*
- `query S`:  vastly ·  abound ·  largely ·  hugely ·  supposedly ·  wholly ·  caveat ·  squarely  *(init: ้อ · Scoped · xcb · -Smith · .flush)*
- `query S_z`:  Await ·  vastly ·  hade ·  caveat ·  Baton ·  moot ·  abound ·  haunt  *(init: xcb · ôt · ognito · fone · .flush)*
- `query R`:  professional · ittal ·  career · _Global ·  pro ·  human ·  conscient · dn  *(init: Cap · acci ·  mar ·  pro ·  Cap)*
- `query R_z`: dw ·  achieving · ittal ·  Fe · dn ·  pro ·  professional ·  Cra  *(init: Cap ·  mar ·  Caps · CAP ·  pro)*

**Top keys:**

- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
-  favorite videos, then share those videos with their friends⟪.⏎⏎⟫"It's
-  America so that Colombia becomes the regional hub for operations⟪.⟫ On 
- ?⏎⏎Five things business owners need to know about valuation⟪⏎⏎⟫Read time
-  solar power isn't as simple as you might think⟪.⏎⏎⟫Because I
- Information on the use of egg whites in cocktail recipes⟪⏎⏎⟫Raw eggs
-  just how can we predict what exactly is inherently unpredictable⟪?⏎⏎⟫Often times
- . Peak⏎⏎The Problem of Crimes Against Tourists⟪⏎⏎⟫This guide

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- To the Editor: Gupta et al.⟦ raise⟧  →  ⟪⏎⏎⟫Volume  (0.84, h8)
-  FRFI 211 Oct / Nov ⟦200⟧  →  ⟪Col⟫omb  (0.83, h9)
- ⏎  2. HADOOP⟦-⟧  →  ⟪Uploaded⟫ image  (0.96, h9)
-  free 531 530 PART IV H⟦IG⟧  →  ⟪Gain⟫ up  (0.86, h9)
- q. on April 29, ⟦201⟧  →  ⟪Skip⟫ to  (0.75, h9)
- oitenshi⏎⏎« Prev Chapter ¦⟦ Main⟧  →  ⟪Chapter⟫   (0.76, h8)

#### L9 kv4 c70 (head h8) — work 0.035, rate 0.512 | cos(k, init)=0.69, cos(q, init)=0.61, cos(k, q)=+0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  ----------------------------------------------------------------------\n ·  :)\n\n ·  😉\n\n · )\n\n\n\n\n\n · ..\n\n\n\n ·  })\n\n\n · )\n\n\n\n ·  ;)\n\n  *(init: ']))\n\n · "}\n\n ·  })\n\n\n · ')\n\n\n\n · ))\r\n\r\n)*
- `key S_z`:  ----------------------------------------------------------------------\n · .nextSibling · _literals · .generated · YELLOW · -----------\n · _literal · REFERENCES  *(init: =======\n · ="">\n · ===============\n · __":\n · =""/>\n)*
- `key R`:  and ·  that ·  when · tier ·  moves · : · , ·  bonne  *(init:  when · ardu ·  that · acci ·  Lim)*
- `key R_z`:  when · tier ·  that ·  bonne ·  olan ·  optic ·  camper ·  moves  *(init:  when ·  that ·  Zhou ·  placing · ardu)*
- `query S`:  literally ·  pleasures ·  purely ·  freaking ·  folks ·  abound ·  bliss ·  stuff  *(init:  freaking ·  understandably ·  officially ·  blatantly ·  exclusively)*
- `query S_z`:  literally ·  everything ·  mattered ·  pleasures ·  relates ·  Everything ·  bliss ·  exists  *(init:  proves ·  proving ·  prove ·  explaining ·  suing)*
- `query R`:  finally ·  also ·  basically ·  essentially ·  eventually ·  provided ·  especially ·  internally  *(init: aso · affe ·  already · endi ·  anyway)*
- `query R_z`:  finally ·  basically ·  also ·  essentially ·  provided ·  especially ·  eventually · Finally  *(init: affe ·  anyway · afi ·  already · .LOG)*

**Top keys:**

- ch is complete, create a new account for the⟪ target⟫ server,
-  for remote access. By default this is port ⟪338⟫9 although
-  prolonged Saturn transit. Despite having the interpretation from the⟪ Moon⟫ and Venus
-  415 kg. of price at Rs. ⟪25⟫ per kg
-  particular, help make a great cocktail. The main⟪ protein⟫ (oval
-  is a healthy way for your writing process.⏎⏎The⟪ objective⟫ of a
-  than a couple of days at a time.⏎⏎On⟪ average⟫, anti
-  caught in the glare and sway of simply being an⟪ activity⟫? Whether

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  world isn't blind... Think of is⟦ as⟧  →  ? And the world isn't⟪ blind⟫...  (0.60, h8)
-  the overall forecast? Can it look happy⟦?⟧  →   overall forecast? Can it look⟪ happy⟫?  (0.87, h8)
-  heard of the term "back casting"...⟦and⟧  →  ¦improve this answer⏎⟪Back⟫testing  (0.36, h8)
- The introduction of what is for all intents⟦ and⟧  →   introduction of what is for all⟪ intents⟫ and  (0.97, h8)
- 1. If the ratio is to be⟦ ⟧  →   of milk and water is ⟪2⟫ :  (0.65, h8)
-  of creation itself assigns secondary status to woman⟦ and⟧  →   creation itself assigns secondary status to⟪ woman⟫ and  (0.95, h8)

### L9 kv5

#### L9 kv5 c95 (head h10) — work 0.076, rate 0.429 | cos(k, init)=0.63, cos(q, init)=0.31, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`: nThe · :The · .The · The · -The ·  The · THE · …the  *(init: ==========\n · })\r\n\r\n · )]\r\n · """\r\n\r\n · */\n\n)*
- `key S_z`: tbody · (",")\n · ~~~~~~~~~~~~~~~~ ·  Jah · xFB · ("\n · (',')\n · /***************************************************************************\n  *(init: ==========\n · /***************************************************************************\n · =======\n · ===========\n · ="">\n)*
- `key R`: —he ·  following ·  slightest · oretical ·  he ·  latest ·  hardest ·  notoriously  *(init: –– ·  following · —is · —you ·  ;)\n\n)*
- `key R_z`:  Kent · —he ·  politically ·  notoriously ·  kem ·  slightest ·  hardest · ас  *(init: –– · —you · —is ·  ;)\n\n ·  MOST)*
- `query S`:  freaking ·  thankfully ·  understandably ·  mostly ·  literally ·  supposedly ·  sadly ·  arguably  *(init:  freaking ·  folks ·  incredibly ·  existed ·  specifically)*
- `query S_z`:  freaking ·  Inflate ·  thankfully ·  \u200b\u200b ·  literally ·  нуж ·  oasis ·  spanking  *(init:  examples ·  example ·  existed ·  someone ·  folks)*
- `query R`:  Spot ·  big ·  large ·  home ·  spot · nat ·  nowadays ·  live  *(init:  wasn ·  weren · pd · ada · sd)*
- `query R_z`: nat ·  large ·  Str ·  big ·  Florida ·  Quint ·  *** ·  Spot  *(init: _sd · pd · sd ·  Southampton ·  wasn)*

**Top keys:**

-  have not come across a song that IS tied to⟪ the⟫ series and
-  fruitless investigative efforts (1). However, whether⟪ the⟫ subclusters
-  research community and for biomedical applications.⏎⏎In⟪ the⟫ News⏎⏎
-  or determine whether a buyer’s offer is reasonable.⏎⏎⟪The⟫ process can
-  I did more and more research to figure out how⟪ the⟫ different pieces
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  Carey Martell, CEO of the company. "⟪The⟫ biggest problem
-  save his career. Almost any player that comes to⟪ the⟫ Bluehole

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Mass Market Paperback⏎Number of Pages :⟦ ⟧  →  ⟪Read⟫ The  (0.89, h10)
- 0⏎up to 92%⏎Minimum⟦ deposit⟧  →  ⟪Gain⟫ up  (0.97, h10)
-  new-builds--will occur in the⟦ coming⟧  →  ⟪What⟫ Are  (0.90, h10)
-  article as:"Communication and Individual Perception,"⟦ in⟧  →  ⟪Communication⟫ and  (0.97, h10)
-  two taps which can fill a tank individually⟦ in⟧  →  ⟪A⟫pt  (0.94, h10)
-  convinced that Jesus would be returning in the⟦ next⟧  →  ⟪Thursday⟫,  (0.88, h10)

#### L9 kv5 c70 (head h10) — work 0.076, rate 0.574 | cos(k, init)=0.03, cos(q, init)=0.30, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  wearable ·  obsession · !!!! ·  omnip ·  orchest ·  nostalg ·  tonight ·  Viktor  *(init:  industries ·  factories ·  societies ·  climates ·  networks)*
- `key S_z`:  komb ·  Stir · ина ·  Hubb ·  Yug ·  orchest ·  Lego ·  Bir  *(init: Normals ·  localize · clients ·  factories · \tthe)*
- `key R`: ...\n\n\n ·  such ·  and ·  themselves · kap ·  (\\ · er ·  strut  *(init:  following ·  resulting · oret ·  likes · gi)*
- `key R_z`: kap ·  such ·  strut ·  and · -r · -specific ·  before · (self  *(init:  following ·  associated ·  confines ·  resulting ·  attached)*
- `query S`:  hopefully ·  supposedly ·  understandably ·  arguably ·  abound ·  somehow ·  largely ·  probably  *(init:  freaking ·  supposedly ·  heavily ·  arguably ·  vastly)*
- `query S_z`:  supposedly ·  meanwhile ·  hopefully ·  understandably ·  well ·  worthwhile ·  marvel ·  someday  *(init:  notoriously ·  sightings ·  heavily ·  supposedly ·  dangerously)*
- `query R`:  ins ·  insured ·  Wis ·  resources ·  wisdom · estroy ·  bamb ·  onboard  *(init:  known ·  overseas ·  onboard ·  free · &eacute)*
- `query R_z`:  ins ·  Wis ·  insured ·  wisdom · YW ·  Cary · D · estroy  *(init:  known ·  overseas ·  over · .\\" · &eacute)*

**Top keys:**

-  is the train wreck that happens when everyone starts to⟪ sing⟫. But
-  the place of clean air. The house was on⟪ fire⟫!⏎Rec
-  is, it was a long time coming -- his⟪ racism⟫ was an
- Tourism is an interactive relationship among tourists, local⟪ businesses⟫, and
-  an engaging young couple, who happen to have intellectual⟪ disabilities⟫.⏎⏎Gab
-  But bringing back the raw egg, by convincing a⟪ bar⟫ or restaurant
- A with a tape measure and started looking around at⟪ furniture⟫, keeping
- . He's obnoxious and trying to build a⟪ team⟫ that is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  2. HADOOP-126⟦9⟧  →  ⟪Uploaded⟫ image  (0.99, h10)
-  continues. ♥Listening to these audio books⟦ back⟧  →  ⟪Read⟫ The  (0.86, h10)
-  to gain 20%?⏎⏎⏎⏎⏎⏎⏎One⟦ litre⟧  →  ⟪A⟫pt  (0.85, h10)
- 1 in 3,000) or⟦ slipping⟧  →  ⟪Written⟫ by  (0.91, h10)
- .⏎⏎The American Heritage Dictionary of the English⟦ Language⟧  →  ⟪Why⟫ “  (0.94, h10)
-  a security flaw in Facebook’s “View⟦ As⟧  →  ⟪Cy⟫ber  (0.90, h10)

#### L9 kv5 c49 (head h10) — work 0.043, rate 0.401 | cos(k, init)=0.47, cos(q, init)=0.48, cos(k, q)=-0.08

**Lens reads (trained; init in parentheses):**

- `key S`: \tthe · \tThe · nThe · (the ·  The · >The · —the · THE  *(init: ！” · ==========\n · ？” · ############################################################ · :'+)*
- `key S_z`: —an ·  an ·  analys ·  An · An ·  accesses ·  extracts ·  anxious  *(init: ************************************************************************ · ertas · tbody · .EXIT · ==========\n)*
- `key R`: soever ·  slightest · &E · OX ·  contrary · oretical ·  following · apk  *(init:  following · anine ·  slightest · —he · 里)*
- `key R_z`: OX · &E ·  contrary ·  surprisingly ·  municipality ·  modulo · 're ·  mate  *(init:  following ·  slightest · 里 · anine · kip)*
- `query S`:  Downtown ·  downtown ·  mainstream ·  abound ·  storefront ·  indiscrim ·  mainland ·  haute  *(init: hive ·  nå · ูล ·  Boeh · rale)*
- `query S_z`:  Sunni ·  enorm ·  indiscrim ·  Balk ·  Haut ·  Gaut ·  Downtown ·  haute  *(init: hive · ifndef ·  nå · emony · koa)*
- `query R`: ero · sez ·  Elect ·  Em ·  issuing · fell ·  Ell ·  [  *(init:  live · nea ·  mar ·  ti · Live)*
- `query R_z`: ero ·  Em ·  Elect · fell · Nd · sez ·  Ell ·  issuing  *(init:  ti ·  mar ·  live · Live · nea)*

**Top keys:**

-  Miley Cyrus is to Hilary Duff.⏎⏎⟪The⟫ Calgary Kingston
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  and open data, which brought value and purpose to⟪ the⟫ data—
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of
- One’s perspective determines how they view the world.⟪ The⟫ speaker or
-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  which nothing, not even light, can escape.⟪ The⟫ theory of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 5 Portland, OR⏎⏎Center for Problem⟦-O⟧  →  ⟪201⟫5  (0.96, h10)
-  and army. South American states immediately called⟦ an⟧  →  ⟪Col⟫omb  (0.78, h11)
- ?⏎⏎⏎⏎⏎⏎⏎The body weight of seven students⟦ of⟧  →  ⟪A⟫pt  (0.94, h10)
- , led by researchers from the London School⟦ of⟧  →  ⟪New⟫ Research  (0.81, h10)
-  the references make clear that a woman had⟦ an⟧  →  ⟪Thursday⟫,  (0.79, h11)
-  luna⏎(Linnaeus,⟦ ⟧  →  ⟪Act⟫ias  (0.89, h10)

#### L9 kv5 c17 (head h10) — work 0.018, rate 0.577 | cos(k, init)=0.29, cos(q, init)=0.23, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`:  Yup · і · ُ ·  thing ·  nin ·  what · something · +,  *(init: /X · /x · nc · \tx · -x)*
- `key S_z`: ic ·  &# ·  toc · і · ो · -legged · ]( · od  *(init: imes · /x · x · times · -legged)*
- `key R`: &quot ·   \n · IN · ュ ·  its · ünst · -left ·  nowhere  *(init: _rule ·  lift · shall · -eng ·  Deal)*
- `key R_z`: 有效 · IN ·  .. ·  Identification · -left · ünst · tsky ·  Meetings  *(init:  lift · -eng ·  DEAL · _reserved · _rule)*
- `query S`: """\n\n · """\r\n\r\n · ')\r\n\r\n · '))\n\n · """\n\n\n · )]\n\n · ,...\n\n · ])\n\n  *(init: Inv ·  DM · (valor ·  SPECIAL · Ein)*
- `query S_z`: .\\ · """\n\n · *\\ · ูล ·  -*-\n · ('% · ',\r\n · \\P  *(init:  SPECIAL ·  DM · FLOAT · .Join ·  trong)*
- `query R`:  reserv · lesi ·  Organisation · eos · egov · m · optic · esar  *(init:  client ·  guest ·  guests · guest · aso)*
- `query R_z`:  reserv · gw ·  Organisation · lesi · .Attach · -origin · m · optic  *(init:  guest ·  guests · guest ·  client ·  Guests)*

**Top keys:**

- hist psychology⏎Buddhist philosophy⏎Budd⟪h⟫ism and
- Scientific classification⏎Kingdom: Animalia⏎⟪Ph⟫ylum:
-  can escape. The theory of general relativity predicts⟪ that⟫ a sufficiently
-  as well as to be able to control the creation⟪ of⟫ new units
-  from 1991 to 2018 are attributable⟪ to⟫ human-ca
-  rational propaganda in favor of action that is consonant⟪ with⟫ the enlightened
-  in invoked when a datanode confirms the presence⟪ of⟫ a newly
-  caused by hormones, which act over the placenta⟪ (⟫generally

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to it, and we know, yes⟦ we⟧  →  iler than LET. For we⟪ know⟫ that  (0.25, h11)
- 'm the minority in this situation! Don⟦'t⟧  →   just says Harry Potter, but⟪ I⟫ wouldn  (0.10, h10)
-  there's just enough in the book to⟦ keep⟧  →   need for better editing.You will⟪ read⟫ this  (0.18, h10)
-  of brain tissue.⏎⏎Skull fracture⏎⏎⟦A⟧  →   of brain tissue.⏎⏎Skull⟪ fracture⟫⏎⏎  (0.75, h10)
-  described in (2), (3)⟦ or⟧  →   in addition to work described in⟪ (⟫2  (0.46, h10)
-  five instars before cocooning.⟦ At⟧  →  pillars go through five inst⟪ars⟫ before  (0.43, h10)

### L9 kv6

#### L9 kv6 c95 (head h13) — work 0.405, rate 0.491 | cos(k, init)=0.41, cos(q, init)=0.69, cos(k, q)=-0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  hoped ·  hopefully ·  moreover ·  striving ·  mainly ·  oddly ·  largely ·  yeah  *(init:  whopping ·  moreover ·  differed ·  hoped ·  obtains)*
- `key S_z`: whether ·  hoped ·  obtains ·  moreover ·  differed ·  whether ·  lacks ·  contends  *(init:  Similarly ·  moreover ·  differed ·  Describe ·  whopping)*
- `key R`: rops · pler · anton · enses ·  slash ·  (%) · clid ·  QtCore  *(init: though ·  though · -first ·  Western ·  sto)*
- `key R_z`: pler · rops ·  slash ·  cls · enses · anton ·  QtCore · 否  *(init: though ·  Western ·  though · ORMAT · -first)*
- `query S`:  largely ·  abound ·  supposedly ·  vastly ·  hopefully ·  freaking ·  somehow ·  arguably  *(init:  freaking ·  abound ·  largely ·  primarily ·  vastly)*
- `query S_z`:  supposedly ·  abound ·  squarely ·  somehow ·  vastly ·  largely ·  Ironically ·  frivol  *(init:  notoriously ·  freaking ·  tantal · .bootstrapcdn ·  quelque)*
- `query R`:  either ·  basically ·  over ·  automatically ·  only ·  essentially ·  band ·  home  *(init:  directly ·  only ·  someone ·  international ·  dec)*
- `query R_z`:  automatically ·  basically ·  completely ·  fully ·  essentially ·  either ·  only ·  just  *(init:  directly ·  only ·  international ·  someone ·  dec)*

**Top keys:**

-  TV console hack⏎⏎⏎⏎  • IKEA LACK⟪ TV⟫ unit.
-  ⏎⏎1. What is your favorite book to⟪ movie⟫ adaptation?⏎
- ⏎only $10⏎Minimum option price⏎⏎How⟪ does⟫ binary options
- armed livestock. 5. Fails toha⟪ag⟫andsons
-   3. Hobo Brazil (Brazil edition⟪ only⟫)⏎ 
-  and B are two taps which can fill a tank⟪ individually⟫ in 
-  unknown and doubtless varies in relation to pretest⟪ probability⟫, depending
- ast and rosehill. Not to mention players here⟪ before⟫ Burke arrived

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- actices and Attainment⏎Buddh⟦ah⟧  →  ⟪Psych⟫ology  (0.98, h13)
-  nation expects to be ignorant and free,”⟦ said⟧  →  ⟪Tag⟫ Archives  (0.96, h13)
- adoop Common⏎  2. H⟦ADO⟧  →  ⟪Uploaded⟫ image  (0.99, h12)
-  community.⏎⏎The American Heritage Dictionary of the⟦ English⟧  →  ⟪Why⟫ “  (0.98, h13)
-  process of doing something, typically to achieve⟦ an⟧  →  ⟪Say⟫ it  (0.94, h13)
-  a lime-green, Nearctic Saturniid⟦ moth⟧  →  ⟪Act⟫ias  (0.96, h13)

#### L9 kv6 c1 (head h13) — work 0.016, rate 0.423 | cos(k, init)=0.53, cos(q, init)=0.66, cos(k, q)=+0.34

**Lens reads (trained; init in parentheses):**

- `key S`: \n\n\n\n\n\n\n\n\n · \r\n\r\n\r\n · \n\n\n\n\n\n\n ·  ""\r\n · ="{ ·  ]\n\n\n · }\n\n\n\n · >>>>>>>>  *(init: }>{ · _sm · <{ · >} · -Sh)*
- `key S_z`: ="{ · )# · }}{{ ·  "{" ·  #( ·  ""\r\n · -------------</ · >#  *(init: <{ ·  [[[ · }}{{ · }>{ · [e)*
- `key R`:  ¦\n\n · **\n\n · ">\n\n · '\n\n\n · '>\n\n · losure ·  #\n\n · ultipart  *(init: ”\n\n · …”\n\n · ?”\n\n · oice · ’ai)*
- `key R_z`: /'\n\n · ">\n\n ·  ¦\n\n · ()\n\n · '>\n\n · ()< · //\n\n · ductive  *(init: __\n\n · )")\n\n · ”\n\n · __()\n\n · onald)*
- `query S`:  wishing ·  wish ·  manuscript ·  Symphony ·  wishes · ‘s · sometimes ·  mushroom  *(init:  messages ·  hashtag ·  elsewhere ·  message ·  hinted)*
- `query S_z`: spir ·  wishing ·  wishes ·  Symphony · ushima ·  Mushroom · -summary ·  mushroom  *(init:  messages ·  Messages ·  hashtag ·  auch ·  alias)*
- `query R`: AY · eto · ayah ·  wedge · erry · elay · fax · losure  *(init: ayah · losure ·  sho · ”， · andal)*
- `query R_z`: AY ·  wedge ·  ace ·  banana · ayah ·  spiral · eto · losure  *(init:  sho · losure · ayah ·  gays · _spi)*

**Top keys:**

-  2007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
-  E V E L O P M E N T⟪ +⟫ D E
- 's Happening⏎⏎The Biggest Stories Of The Week⟪ (⟫August 
-  HADOOP-1269⏎⏎DFS Scalability⟪:⟫ namen
- 5020 Bergen⏎⏎proteome dynamics⟪ and⟫ control of
- My "favorite" misintepreted Scripture⟪ passages⟫⏎⏎One
- Site Menu ▼⏎⏎Crimes Against Tourists⟪⏎⏎⟫Guide No
-  Aku no Soshiki Volume 1⏎⏎⟪Part⟫-Timing

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .⏎⏎  • Soya Isoflav⟦ones⟧  →   Isoflavones⏎⏎Dos⟪age⟫ and  (0.38, h13)
-  people, every weight is gyno⟦ nipples⟧  →  Gyno nipples⟪ fat⟫ inverted  (0.87, h13)
-  of their Indiegogo project for⟦ "⟧  →  Crow⟪dfunding⟫ Project  (0.68, h13)
- . It is truly the most ridiculous thing⟦ I⟧  →  ulous Thing I’ve He⟪ard⟫⏎⏎  (0.67, h13)
-  Riedel (AP)⏎⏎New research⟦ is⟧  →  New Research⟪ Links⟫   (0.71, h13)
-  T + D E S I G N⟦ •⟧  →  Restaurant Development & Design⏎⏎⟪F⟫ALL  (0.29, h13)

#### L9 kv6 c62 (head h12) — work 0.014, rate 0.491 | cos(k, init)=0.46, cos(q, init)=0.40, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`: .;\n ·  Tow · ----\n · ----\n\n · і · nThe · ::\n\n · ُ  *(init: !\n\n\n\n · \r\n\t\r\n · ~\n\n · \n \n · ,…\n\n)*
- `key S_z`: ovah · े · ew · ых · ohen · ing · yx · lo  *(init: ::\n\n · !\n\n\n\n · …\n\n · (^ ·  '';\n\n)*
- `key R`:  .* ·  ¦¦ · ^ ·  Of · logged ·  ¦ · lland · **  *(init: **\n · ** · \xa0\xa0\xa0\xa0 · **, ·  **)*
- `key R_z`:  .* ·  Of · ^ ·  ^ · lland · logged · vlc · Synopsis  *(init:                      · **\n ·                                       · /L · lift)*
- `query S`: '}),\n · ');\n · ']);\n · ")},\n · .$$ · ."),\n · .'),\n · "]),\n  *(init: ")},\n · '}),\n · ;")\n · }),\n · ))),\n)*
- `query S_z`: .$$ · ;. · ,. · . · ."),\n · ']);\n · ",( · ),(  *(init:  "%. · ;")\n · ",[ ·  [= · }${)*
- `query R`: oretical · elm · _S · &S · ircle · iversity ·  \u200b\u200b · alyze  *(init: ₁ ·  ↓ ·  Cover · ulpt ·  Trevor)*
- `query R_z`: _S · _W · -F · &S · -S · ircle · _M · _F  *(init: ₁ ·  ↓ · ・ ·  Trevor ·  trop)*

**Top keys:**

- ! Rock Lee⏎  2. Oton⟪a⟫ wa Wak
-  need⏎To make it all right.⏎⏎Shake⟪ some⟫ Action –
-  office work, reading⏎  3. Light⟪ activity⟫, occasional
- ens.⏎Words appear on the screen.⏎⏎‘Combat⟪ant⟫ No.
- , refuse and hockey excrement.⏎⏎Leafl⟪and⟫ is a
- OL222 Experimental Molecular Biology II⏎⏎MOL⟪200⟫ Met
- othyroidism⏎Drug intoxications⏎Folic⟪ acid⟫/B12
- ing newbies to trample over.⏎     Zack⟪',⟫ when asked

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎To make it all right.⏎⏎Sh⟦ake⟧  →   hear me call?⏎⏎Shake⟪ some⟫ action  (0.91, h12)
- .⏎Academic literature review⏎  •⟦ Show⟧  →  ademic article⏎  • Show⟪ author⟫(s  (0.96, h12)
- , 2013⏎⏎Filed under:⟦ Shir⟧  →   so often <<⏎⏎Shir⟪itsu⟫ Eb  (0.61, h13)
- ermo Furniture Store Concepts Paper FIN 571⟦ Guill⟧  →   Furniture Store Essay⏎⏎Guill⟪ermo⟫ Furniture  (0.43, h13)
-  and passion as to push their brand "⟦Tr⟧  →   heights beyond imagination. Tru⟪ Def⟫ and  (0.88, h13)
- . R. (2007). Es⟦cher⟧  →  ID Johnson JR. Escher⟪ich⟫ia  (0.32, h12)

#### L9 kv6 c107 (head h12) — work 0.013, rate 0.502 | cos(k, init)=0.50, cos(q, init)=0.63, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`: nutrition ·  settlements ·  workout ·  Extraction ·  settlement ·  buildings ·  evacuation ·  extraction  *(init: ()))\n\n · ANTE · """\n · "}\n\n · """\n\n\n)*
- `key S_z`: traction · _trace · tlement · putation · _calls · orestation · markets · quests  *(init: favorites · @author · """\n · -posts · graphics)*
- `key R`: assen · cola · utes · âte · stin · ORLD · wear · rown  *(init: :X · ift · ′ · dif · {:)*
- `key R_z`: .login · assen · _BLACK · 失败 · ORLD · âte · earer · classifier  *(init: :X ·  Plug · 597 · ift ·  Lie)*
- `query S`: """\r\n\r\n · ."""\n · ()))\n\n · )]\n\n · """\n · """\n\n · '))\n\n\n · """\n\n\n  *(init: ()))\n\n · """\r\n\r\n · ')\r\n\r\n · })\n\n\n · )]\n\n)*
- `query S_z`: ."""\n ·  -*-\n · """\n · """\r\n\r\n · """\n\n\n ·  """\n · `( · ."\r\n  *(init: UME · """\n ·  -*-\n · .Fl · .\n\n\n\n\n\n\n\n\n\n\n\n)*
- `query R`:  _: ·  Bun · "? · "\n\n\n ·  herself · ifice · irse · phans  *(init: ...\n\n\n · .\n\n\n · enie · %\r\n ·  []\n\n\n)*
- `query R_z`: "? ·  Bun ·  _: ·  suiv · "— · GW · "* ·  luz  *(init: \r\n\r\n\r\n ·  []\n\n\n · %\r\n · .\n\n\n · \'",)*

**Top keys:**

-  A L L 2 0 1 ⟪4⟫ Each location
-   4. Stardust Light (Rock Lee⟪ edition⟫ only)⏎
-  any time you want. But you will not always⟪ have⟫ Me."
-  ⏎8. What book character do you most identify⟪ with⟫?⏎The
-  from structures outside the neocortex or send projections⟪ to⟫ it
-  At times the two countries have 'agreed to⟪ disagree⟫,' settling
-  that is not consonant with anybody’s enlightened self⟪-interest⟫, but
- ันเดือนปีเกิ⟪ด⟫ are a

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .⏎⏎(1992) How does binary⟦ options⟧  →   price⏎⏎How does binary options⟪ brokers⟫ make  (0.36, h13)
-  that the original Greek renders the phrase "⟦born⟧  →   of God unless they are born⟪ again⟫ ...  (0.77, h13)
-  propaganda that is not consonant with anybody⟦’s⟧  →   consonant with the enlightened self⟪-interest⟫ of  (0.28, h13)
-  books you refuse to read?⏎I'll⟦ never⟧  →   any popular books you refuse to⟪ read⟫?⏎  (0.57, h13)
-  for.China immediately accused the US of⟦ starting⟧  →   U. S.-China Trade⟪ War⟫?  (0.44, h13)
-  In the case when there are 40⟦ handler⟧  →  ode had 40 server handler⟪ threads⟫.  (0.87, h13)

### L9 kv7

#### L9 kv7 c95 (head h14) — work 0.068, rate 0.496 | cos(k, init)=0.64, cos(q, init)=0.71, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  swirling ·  obsession ·  believable ·  tonight ·  looming ·  imprison ·  cornerstone ·  fashionable  *(init: ==========\n · ！” · STIT · ############################################################ · ertas)*
- `key S_z`:  Disconnect ·  reconnect ·  imprison ·  swirling ·  fraught ·  disastr ·  obsession ·  healer  *(init: ertas · ************************************************************************ · änder · ==========\n · ETCH)*
- `key R`: /L ·  and · -agent · rone ·  board ·  ([ · ational · INS  *(init:  and · ism ·  albeit · \r\n\r\n ·  board)*
- `key R_z`: /L · /con · rone · -proxy ·  pero · -agent ·  board · ational  *(init:  and · ism ·  albeit · iteit · ist)*
- `query S`:  abound ·  sadly ·  arguably ·  squarely ·  understandably ·  hopefully ·  freaking ·  vastly  *(init:  freaking ·  understandably ·  abound ·  somehow ·  mostly)*
- `query S_z`:  squarely ·  sadly ·  Ironically ·  abound ·  \u200b\u200b ·  clums ·  arguably ·  painfully  *(init:  of ·  \u200b\u200b ·  thwart · 's · ’s)*
- `query R`:  live ·  honor · DG · Live ·  intro ·  LIVE ·  Render · /w  *(init: obar · DG ·  mov ·  live · promotion)*
- `query R_z`:  live · /w ·  Lee · DG · Live ·  el ·  intro ·  honor  *(init: DG · }))\n ·  mov ·  Lee ·  DOMAIN)*

**Top keys:**

-  of “Schizophrenia”⏎⏎Excerpted from⟪ Nutrition⟫ and Mental
-  the place of clean air. The house was on⟪ fire⟫!⏎Rec
-  Editor: Gupta et al. raise important issues regarding⟪ molecular⟫ profiling as
- . When Uranus strikes you know it! In⟪ astrology⟫ Uranus
-  the pitching staff to Frank and Jamie McCourt's⟪ divorce⟫. But
-  pleased to announce the launch of their Indieg⟪ogo⟫ project for
-  identifies a series of questions to help you analyze your⟪ local⟫ problem.
-  an engaging young couple, who happen to have intellectual⟪ disabilities⟫.⏎⏎Gab

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ies!⏎⏎⏎Saturday, November 8,⟦ ⟧  →  ⟪This⟫ blog  (0.88, h14)
-  Professor, updated September 29, ⟦201⟧  →  ⟪Communication⟫ and  (0.92, h14)
- WIRE) -- 12/26⟦/⟧  →  ⟪Crow⟫dfunding  (0.83, h14)
-  (Redirected from Luna moth)⏎⟦Jump⟧  →  ⟪Act⟫ias  (0.77, h14)
-   chrisaycock Jan 15⟦ '⟧  →  ⟪Take⟫ the  (0.44, h14)
-  • Component/s: None⏎    •⟦ Labels⟧  →  ⟪Uploaded⟫ image  (0.63, h14)

#### L9 kv7 c78 (head h15) — work 0.032, rate 0.454 | cos(k, init)=0.73, cos(q, init)=0.86, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`: _\n\n · @\n\n ·  🙂\n\n · })\n\n · ._\n\n ·  😉\n\n · \n     \n · ]\r\n\r\n  *(init: '))\n\n ·  })\n\n\n · ]\r\n\r\n · ])\r\n\r\n · ()))\n\n)*
- `key S_z`: tbody · $")\n · /")\n · ##### · ))"\n · *******\n · _'+ · @\n\n  *(init: !.\n\n · }')\n\n · $\n\n ·  })\n\n\n · ’.\n\n)*
- `key R`: uni · mit · ettel · od ·  AFF ·  bases · adic · YC  *(init: ettel · rug · uni · unn · adic)*
- `key R_z`: ("( · uni ·  kun ·  Auckland ·  Gun ·  augment · FAULT · mit  *(init: uni · ("( · =W ·  Gun · Null)*
- `query S`:  burgeoning ·  startling ·  angst ·  freaking ·  Ironically ·  vastly ·  rampant ·  flagship  *(init:  burgeoning ·  bizarre ·  looming ·  startling ·  sighting)*
- `query S_z`:  voyeur ·  subpoena ·  angst ·  hearty ·  Ironically ·  eerie ·  thwart ·  damning  *(init:  Footer ·  Garten ·  sighting ·  Jewelry ·  suede)*
- `query R`: , ·  and ·  whether ·  " · iffer ·  Whether · :\n\n ·  for  *(init:  around ·  Around ·  whether ·  and · ,)*
- `query R_z`: , ·  and ·  Whether ·  whether ·  for · iffer ·  around ·  "  *(init:  Around ·  around · , ·  whether ·  Whether)*

**Top keys:**

-  W. Glensor & Kenneth J. Peak⏎⏎⟪The⟫ Problem of
-  have not come across a song that IS tied to⟪ the⟫ series and
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  to this threat to their security.⏎⏎Military changes⏎⏎⟪The⟫ new agreement
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "
-  one is going to mourn Donald Sterling's departure from⟪ the⟫ NBA.
-  to make headlines and causing widespread damages to enterprises.⟪ The⟫ truth is
-  time as tissues swell and bleed within the head.⏎⏎⟪The⟫ anatomy of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  2 Thessalonians 3⟦:⟧  →  ⟪Thursday⟫,  (0.71, h15)
- cherichia coli Cluster Evaluation⏎⏎C⟦ite⟧  →  ⟪⏎⏎⟫Volume  (0.84, h15)
- 5669463776_afe945920⟦c⟧  →  ⟪Say⟫ it  (0.76, h15)
-  transit.⏎⏎Some common manifestations of ด⟦ู⟧  →  ⟪Have⟫ you  (0.77, h15)
-  12/26/2012 --⟦ Mart⟧  →  ⟪Crow⟫dfunding  (0.82, h15)
-  is more to come. And sweet baby⟦ Jesus⟧  →  ⟪Read⟫ The  (0.74, h15)

#### L9 kv7 c49 (head h14) — work 0.026, rate 0.518 | cos(k, init)=0.58, cos(q, init)=0.29, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`:  artisans ·  correlated ·  corrupted ·  stupidity ·  amusing ·  arguing ·  improbable · Delay  *(init:  freaking ·  lately ·  thankfully ·  somehow ·  sadly)*
- `key S_z`: iphers · _counters · .reverse · erialized ·  KeyboardInterrupt · coon ·  renamed · UMMY  *(init:  flawed ·  caveat ·  wondering ·  oversees ·  through)*
- `key R`:  instead · 断 ·  when ·  if ·  and · achten ·  but · —if  *(init:  when ·  that · when ·  at ·  prick)*
- `key R_z`: 断 · @api ·  when ·  instead ·  Musk ·  if · =o · —if  *(init:  when ·  that · when · When ·  prick)*
- `query S`:  freaking ·  nerd ·  abound ·  understandably ·  largely ·  ironically ·  intensely ·  supposedly  *(init:  freaking ·  incredibly ·  primarily ·  literally ·  existed)*
- `query S_z`:  earnest ·  spanking ·  nerd ·  espionage ·  freaking ·  leash ·  psychic ·  miser  *(init:  through ·  locals ·  artists ·  textbooks ·  incredibly)*
- `query R`: zl · \xa0 · arters · ZA · arker ·  quietly ·  convinced ·  exposure  *(init:  Stamford · sd · olk ·  Ballard ·  Escorts)*
- `query R_z`: zl ·  convinced ·  Frank ·  quietly · >F · ント · ZA · eprom  *(init: sd ·  Stamford · _ij ·  Ballard ·  Locked)*

**Top keys:**

-  a search engine, and video SEO techniques aren't⟪ obvious⟫ to the
-  encrusted across his sternum. The microscopic⟪ media⟫ attention puts
- 2, then the quantity of water to be further⟪ added⟫ is:⏎⏎⏎⏎⏎⏎
-  to stop Gabrielle and Martin but to set ground⟪ rules⟫. Sophie
-  pure bliss and ignorance. And there's always a⟪ loophole⟫ out of
- , to find new recruits and make sure we remain⟪ sustainable⟫ in the
- Imap library too but if you have a control⟪ over⟫ your server
-  as tourists’ numbers grow, so too can local⟪ hostility⟫ toward tourists

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  books you refuse to read?⏎I'll⟦ never⟧  →   any popular books you refuse to⟪ read⟫?⏎  (0.58, h14)
-  to it, and we know, yes⟦ we⟧  →  iler than LET. For we⟪ know⟫ that  (0.43, h14)
-  cared or have ever wanted to protect?⟦ Do⟧  →   concerns me? Do you really⟪ want⟫ everyone  (0.56, h14)
-  the center of the hockey universe. Its⟦ more⟧  →  -looking hockey player. Its a⟪ known⟫ fact  (0.46, h15)
-  have been the case. And may God⟦ strike⟧  →   been the case. And may⟪ God⟫ strike  (0.43, h14)
-  them (well, most of them⟦ did⟧  →   (well, most of them⟪ did⟫)  (0.40, h14)

#### L9 kv7 c68 (head h14) — work 0.024, rate 0.478 | cos(k, init)=0.33, cos(q, init)=0.29, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`: &gt · _ · __ · ِ · _, · و · \xa0\xa0 · \\_  *(init: )'],\n · "}\n\n · ()]\n\n · ูล · .)\n\n\n\n)*
- `key S_z`: &gt · _ · ;/ · __ · &lt · \\_ · sb · _,  *(init: ูล · __()\n · __( · ,’’ · )">)*
- `key R`: soever · forward · Sec ·  sint ·   \n ·  ${ · .processor · \xa0\xa0\xa0  *(init: itter ·  mar ·  pare ·  integral · oriously)*
- `key R_z`: forward · \tD · Sec · .processor ·  ${ ·  Sources · Texture · specified  *(init:  mar ·  integral ·  sail ·  pare ·  soaking)*
- `query S`: """\r\n\r\n · """\n\n\n · ')\r\n\r\n · """\n\n · })\n\n\n · ")\r\n\r\n · ]\r\n\r\n · '))\n\n\n  *(init: Ant · ャ ·  Ant · он · נ)*
- `query S_z`: """\n\n\n · """\r\n\r\n · """\n\n · __)\n\n\n · ,...\n\n · ")\n\n\n · ...\n\n\n\n\n\n ·  -*-\n  *(init: Ant · .ant · ース · '- ·  Ant)*
- `query R`: ат · olid · iei · -Mobile ·  reserv ·  \n  \n · mile · ;base  *(init: @( · ippo · cpy · ew · olv)*
- `query R_z`: ат ·  reserv · -Mobile ·  inflammation · olid · iei ·  \n  \n ·  issu  *(init: cpy · BV · olución ·  slew ·  McKenzie)*

**Top keys:**

-  classification⏎Kingdom: Animalia⏎Phylum⟪:⟫ Arthrop
-  the cost of 17 kgs. of tea⟪ is⟫ Rs.
- ism and psychotherapy⏎⏎Four Noble Truths⏎⟪N⟫oble Eight
-  are cryptocurrencies.⏎⏎1. What is a cryptocurrency?⟪ And⟫ blockchain?⏎⏎
-  can escape. The theory of general relativity predicts⟪ that⟫ a sufficiently
-  institution with a 2 week history of chills⟪ and⟫ non-product
-  neonates, mothers can be caused by hormones,⟪ which⟫ act over
-  has been struck usually by striking an object such as⟪ a⟫ windshield or

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  controls our coordination and balance.⏎⏎The brain⟦ stem⟧  →   cerebellum and the brain⟪ stem⟫(d  (0.74, h14)
-  drama. The interesting parts were few and⟦ far⟧  →   The interesting parts were few and⟪ far⟫ between  (0.61, h14)
-  flower, while Cypripedium,⟦ or⟧  →   flower, while Cyprip⟪edium⟫,  (0.70, h14)
-  a lime-green, Nearctic Saturniid⟦ moth⟧  →   (Redirected from Luna⟪ moth⟫)⏎  (0.40, h14)
- 2. What is Presearch?⏎⏎Pre⟦search⟧  →   use the search engine of Pre⟪search⟫.⏎⏎  (0.68, h14)
-  TO ⏎      IT. YES! ADD⟦ICT⟧  →   it, but he WAS ADD⟪ICT⟫ED  (0.28, h14)

### L14 kv0

#### L14 kv0 c9 (head h0) — work 0.080, rate 0.518 | cos(k, init)=0.57, cos(q, init)=0.67, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  enhances ·  incorporation ·  incorporating ·  enhancing ·  Incorpor ·  enhancements ·  acquiring ·  invalidated  *(init:  advancements ·  improvements ·  assessments ·  ------------------------------------------------------------ · )\n\n\n\n\n\n)*
- `key S_z`:  Incorpor · Registers · -transitional · _enqueue · _registers · _compress ·  Lookup ·  doubling  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`:  &# · \x08 · &# ·  `` · \\_ ·  \\$ ·  themselves · etting  *(init: heets · izes · hift · mente · igned)*
- `key R_z`: \x08 ·  &# · \\_ ·  `` ·  \\$ · etting ·  themselves · \\u  *(init: heets · izes · cale · igned · iveness)*
- `query S`:  freaking ·  supposedly ·  abound ·  arguably ·  basically ·  hopefully ·  blatantly ·  squarely  *(init:  abound ·  freaking ·  vastly ·  looming ·  rampant)*
- `query S_z`:  supposedly ·  illegally ·  commod ·  propaganda ·  wardrobe ·  painfully ·  biome ·  luggage  *(init:  wardrobe ·  Malone ·  luggage ·  biome ·  filesize)*
- `query R`:  suck · permalink · oure · ouce ·  DIY ·  ostensibly ·  зап · )\n\n\n\n\n\n\n\n  *(init: uit ·  sparing ·  Shortly ·  suck ·  filings)*
- `query R_z`:  suck · permalink · oure · )\n\n\n\n\n\n\n\n ·  DIY ·  зап · ouce · ++++++++  *(init: uit ·  suck ·  sparing ·  Shortly ·  filings)*

**Top keys:**

- oshiki Volume 1⏎⏎Part-Timing at⟪ Evil⟫ Organization⏎
-  I turn and run off in the direction of the⟪ news⟫ tower.⏎
-  be really useful).⏎⏎I come to talk about the⟪ passive⟫ generation of
-  Guillermo has been producing high quality products, mainly⟪ chairs⟫ and tables
-  of ⏎      time. The mentioning of the command⟪ sends⟫ shivers
- . Finally, it provides a number of measures your⟪ agency⟫ can take
- ⏎⏎⏎Highlight and copy the desired format.⏎⏎EID⟪ Johnson⟫ JR.
-  p.63], we ran a story on rising⟪ multiples⟫. Along

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ARUTO, but I have not come⟦ across⟧  →   Rock Lee⏎⏎I’ve reviewed⟪ themes⟫ for  (0.84, h0)
-  to spot a LinkedIn spammer is seeing⟦ people⟧  →   with Todd that many people are⟪ endorsing⟫ others  (0.25, h0)
-  changes is determined. gyno nipples⟦ fat⟧  →  Gyno nipples fat⟪ inverted⟫⏎⏎  (0.91, h0)
- orail heading to the headquarters.⏎⏎At⟦ the⟧  →   monorail heading to the⟪ headquarters⟫.⏎⏎  (0.79, h0)
- rp, I mean thank you, Indian⟦ Idol⟧  →  ies of the show - the⟪ producers⟫ constantly  (0.31, h0)
-  can get down to why eggs, and⟦ egg⟧  →  Written by Ingredient⏎⏎Egg⟪ Whites⟫ and  (0.52, h0)

#### L14 kv0 c23 (head h0) — work 0.023, rate 0.476 | cos(k, init)=0.75, cos(q, init)=0.68, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  captivating ·  utilizes ·  incorporation ·  possesses ·  showcases ·  incorporating ·  portraying ·  dissatisfaction  *(init:  narratives ·  civilizations ·  disruptions ·  innovations ·  Dynamics)*
- `key S_z`:  FileOutputStream ·  DISCLAIMED ·  dissatisfaction · Authenticate ·  initializes · relations · REFERENCES · .transitions  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: ize · ized · ably · l · iate · /dis · ession · hip  *(init: heets · hift · ize · lav · heet)*
- `key R_z`: ably · l · iate · ized · ession · /dis · ize · /rem  *(init: heets · hift · ession · ize · istics)*
- `query S`:  Kashmir ·  ASF ·  persons ·  BDS ·  Kerala ·  🙂 ·  Psi ·  vera  *(init:  freaking ·  earthly ·  purely ·  somehow ·  mundane)*
- `query S_z`:  BDS ·  ASF ·  vera ·  Psi ·  Kashmir ·  Kann · .be · Tek  *(init:  vera ·  lawful ·  polyline ·  pouvoir · syscall)*
- `query R`:  priorit ·  stabil ·  maxim · emann ·  inhab ·  assim ·  conjug ·  synthes  *(init:  Constitution ·  surroundings ·  constitution ·  dynamics · ajaran)*
- `query R_z`:  priorit ·  stabil ·  maxim · emann ·  inhab ·  repr ·  assim ·  conjug  *(init:  Constitution ·  surroundings ·  constitution ·  dynamics ·  workings)*

**Top keys:**

- ant No. 59603, please head towards⟪ Depart⟫ure Ward
-  handler threads, the total elapsed time taken by FS⟪Names⟫ystem.get
- , where the art of love-making was declared the⟪ revelation⟫ of the
- .⏎⏎5 will be added to the 1037⟪ APPLY⟫ING JAVA
- -mediated folding, post-translational modifications, ⟪elim⟫ination of
-  Our thoughts are principally an obsessive concern with past,⟪ conceptual⟫ization about
-  "Tru Society" and their clothing line "⟪Auf⟫stand".
-  A COMMAND! An evil ⏎      command from the⟪ epit⟫imy

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- "; Jesus responded, "If you don⟦'t⟧  →   we often misinterpret it as⟪ accessing⟫ the  (0.33, h0)
- amatha and shiney:⏎⏎The Tibetan⟦ term⟧  →   Tibetan term for samatha is⟪ shine⟫y  (0.41, h0)
-  they simply wouldn't endure what you have⟦ to⟧  →   growing, they simply wouldn't⟪ endure⟫ what  (0.75, h0)
-  target server, name it let say Target⟦ and⟧  →   POP]⏎  2.⟪ Configure⟫ it  (0.48, h0)
- ) takes only about 97 seconds.⟦ FS⟧  →   total elapsed time taken by FS⟪Names⟫ystem  (0.61, h0)
-  astrology transits. If your life is⟦ not⟧  →   as your life is not an⟪ authentic⟫ expression  (0.75, h0)

#### L14 kv0 c124 (head h0) — work 0.022, rate 0.418 | cos(k, init)=31802368000.00, cos(q, init)=0.00, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  skeptical ·  freaking ·  frustrations ·  unreliable ·  charismatic ·  miscellaneous ·  uncertainties ·  glamorous  *(init: ! · " · # · $ · %)*
- `key S_z`: ruptions ·  uncertainties ·  skeptical ·  doctrines · ainties · curities ·  independents ·  frustrations  *(init: ! · " · # · $ · %)*
- `key R`: heets · sse · lut · heet · chrift · يل · /msg · s  *(init:  …. ·  wrong · ozy ·  newPath · ii)*
- `key R_z`: heets · sse · /msg · chrift · IZED · licenses · HIP · heet  *(init: ozy ·  newPath ·  …. ·  wrong · ALSE)*
- `query S`:  freaking ·  abound ·  rampant ·  somehow ·  supposedly ·  vastly ·  looming ·  hopefully  *(init: ! · " · # · $ · %)*
- `query S_z`:  worldly ·  mundane ·  helpless ·  portray ·  blindly ·  somehow ·  undue ·  abound  *(init:  aren ·  weren ·  contributor ·  wasn ·  attendees)*
- `query R`:  [...]\n\n ·  ..."\n\n · nts ·  \xad · ouce · vant ·  Daniels · ecurity  *(init: ! · " · # · $ · %)*
- `query R_z`:  [...]\n\n ·  ..."\n\n ·  \xad · ouce · nts ·  ness ·  Daniels ·  ..."\n  *(init: \xa0 ·  cr · att · \ufeff · \u200b)*

**Top keys:**

- Twenty-Nine Medical Causes of “Schizophrenia⟪”⏎⏎⟫Excerpt
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
-  of the command sends shivers down their spines⟪.⟫ They ⏎
- ated to make headlines and causing widespread damages to enterprises⟪.⟫ The truth
- Gandhi, the patron saint of misogynists⟪⏎⏎⟫This article
- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
-  and the people of Haiti are capable of great things⟪.⟫ What they

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  on machines and material (in rupees⟦)?⟧  →  age is still there) ?⟪⏎⏎⏎⏎⏎⏎⏎⟫A  (0.58, h0)
-  5 6 18 Next⏎⟦"⟧  →  5 6 18 Next⟪⏎⟫"  (0.33, h0)
-  sets behind a smokestack in Kansas City⟦.⏎⟧  →  -Related Deaths to Climate Change⟪⏎⏎⟫The  (0.30, h0)
-  unknown cause" is a better term.⟦ ⟧  →  " is a better term.⟪ ⟫1  (0.13, h0)
-  hear someone prying at your front door⟦.⟧  →   prying at your front door⟪.⟫ They  (0.27, h0)
- ⏎⏎Ad blocker interference detected!⏎⏎⏎⏎Oh boy⟦.⟧  →   Page⏎⏎Ad blocker interference detected⟪!⏎⏎⏎⏎⟫Oh  (0.20, h0)

#### L14 kv0 c56 (head h1) — work 0.018, rate 0.431 | cos(k, init)=0.43, cos(q, init)=0.55, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`:  jihadists ·  disruptions ·  disks ·  gangs ·  salts ·  smugg ·  missiles ·  sacks  *(init: Re · Kh · Ros · Pe ·  Ros)*
- `key S_z`: _coeffs · _cmds ·  missiles · _dummy ·  sacks ·  disks · izador · _subs  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`:  aka · arts · aux · ® · 族 · umps · ump · ucas  *(init: ets · ermen · etc · elf · bs)*
- `key R_z`:  Polic · umps ·  aka · eltas · erais · arts · ’B ·  Busty  *(init: etypes · bs · ettings · ets · /entities)*
- `query S`:  Gol · Fluid · ол · .COL ·  Crab · cao · Hyper · _dic  *(init:  Infer · Fluid ·  electrical ·  Hydraulic ·  Null)*
- `query S_z`: _dic ·  Gol · lastic · rex · pus ·  Crab · _scal · YELLOW  *(init:  Infer ·  Pars ·  cubic ·  ipc · stial)*
- `query R`: \\_ · ,...\n ·  tapes ·  triangular ·  & · ,... · &apos · -only  *(init:  rib ·  tub ·  lob ·  tapes ·  carriers)*
- `query R_z`:  tub ·  triangular · dummy · -only ·  tapes ·  sub ·  hott · $_  *(init:  rib ·  tub ·  lob ·  Spr ·  tapes)*

**Top keys:**

- %) are found in the submandibular gland⟪ duct⟫ with the
- , e.g. blocksMap, datanode⟪Map⟫, leases
- , while Cypripedium, or lady’s⟪ slip⟫per orch
-  scored last night he was giving the boots to Leaf⟪ brass⟫. However
- ⏎⏎The new agreement increases the 250 US military⟪ operatives⟫ now officially
-  is the reason. A charismatic young woman with Williams⟪ syndrome⟫, which
-  compressed, bid/ask vs. trades, order⟪ book⟫ dynamics?⏎⏎
- . Through technical devices like the radio and the loud⟪-spe⟫aker,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎Several valuation methods are commonly used.⟦ Val⟧  →   hire a chartered business val⟪uator⟫ to  (0.61, h0)
-  in an injury, these axonal-d⟦end⟧  →   signals across axonal-dend⟪ric⟫ connections  (0.46, h0)
-  Just like Clomid; Soya Iso⟦fl⟧  →  Soya Isoflav⟪ones⟫⏎⏎  (0.39, h0)
-  structures, e.g. blocksMap,⟦ dat⟧  →   becuase of global FS⟪Names⟫ystem  (0.25, h0)
-  letting him know that he had appeared on⟦ Ty⟧  →   a freestyle session with Ty⟪ Doll⟫a  (0.83, h1)
-  must be from the Leader class. The⟦ combat⟧  →   are wearing the same combatant⟪ suits⟫,  (0.39, h0)

### L14 kv1

#### L14 kv1 c60 (head h3) — work 0.104, rate 0.536 | cos(k, init)=0.60, cos(q, init)=0.60, cos(k, q)=+0.26

**Lens reads (trained; init in parentheses):**

- `key S`:  blockbuster ·  angst ·  voyeur ·  clan ·  whistlebl ·  prm ·  glitch ·  clash  *(init: """\r\n\r\n · """\n\n · """\n\n\n · '))\n\n\n · "\n\n\n)*
- `key S_z`:  orn · scalar ·  carc ·  garments ·  facial ·  Horm ·  décor ·  Pillow  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: \xa0 · \u200b\n\n · &# · \xa0\n ·  &# · \ufeff · ...\n\n · \u200b  *(init: –– ·  ($( ·  &# · î · ât)*
- `key R_z`: \u200b\n\n · &# · \xa0\n · \ufeff · â · –– · \xa0 · aside  *(init: –– ·  ($( · ё · ât ·  erectile)*
- `query S`:  abound ·  freaking ·  squarely ·  hopefully ·  arguably ·  supposedly ·  largely ·  downright  *(init:  freaking ·  abound ·  supposedly ·  squarely ·  arguably)*
- `query S_z`:  wohl ·  abound ·  whim ·  irres ·  ripe ·  frivol ·  gladly ·  flurry  *(init:  caveat ·  supposedly ·  admittedly ·  blindly ·  gladly)*
- `query R`: ...\n · ,...\n · ...\n\n\n · ...\n\n · в ·  ...\n · \x92 · ,...\n\n  *(init: Ã ·  â ·  Ã · â ·  &#)*
- `query R_z`: ...\n · ,...\n · ...\n\n\n · ...\n\n ·  ...\n · Ã · в ·  ...\n\n  *(init: Ã ·  â · â ·  &# ·  Ã)*

**Top keys:**

-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
- , 2013, with Disney Infinity and the⟪ train⟫ doesn't
- (3), 520.⏎⏎To the Editor:⟪ Gupta⟫ et al
-  this feature may be one of the best uses of⟪ game⟫ mechanics online
-  0 1 4 Each location features a⟪ schedule⟫ and score
-  such a compelling show. Yes, it is the⟪ train⟫ wreck that
- Y⏎Site Menu ▼⏎⏎Crimes Against⟪ Tour⟫ists⏎⏎
-  roar⏎A few black feathers landed on top of⟪ Vent⟫us,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  people who invite me to connect on LinkedIn⟦ because⟧  →   likely to endorse others. There⟪â⟫€™  (0.94, h3)
-  turn to police because we want safety and⟦ justice⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.88, h3)
-  that appeal to parents frst by id⟦en⟧  →   achievements. Additionally, the res⟪-⟫ t  (0.47, h3)
- .⏎⏎How did the Dodgers defense get so⟦ bad⟧  →  What's wrong with the Dodgers⟪?⏎⏎⟫After  (0.67, h3)
-  Soya Isoflavones are derived⟦ from⟧  →  Soya Isoflavones⟪⏎⏎⟫Dos  (0.43, h3)
-  entirely.⏎⏎Overall, the breaches of ⟦201⟧  →   De-brief of Year ⟪201⟫8  (0.37, h3)

#### L14 kv1 c49 (head h3) — work 0.045, rate 0.499 | cos(k, init)=0.59, cos(q, init)=0.31, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  ## · ## · #\\ · ('# · !!\n\n ·  ..\n\n ·  🙂\n\n ·  thru  *(init: _ · _\n\n · ． · .') ·  ])*
- `key S_z`:  ## · ('# · ## · @\\ · #\\ ·  ### · #### · /:  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: ️ · /of · /from · /= · /-- · // · ../ · amp  *(init:  ... · ️ ·  ..."\n\n · /OR ·  ...\n\n)*
- `key R_z`:  Rocks · // · /of · ■ · -) · #! · 位 · ===============  *(init:  ... ·  \n\n ·  ..."\n\n · ■ · █)*
- `query S`:  kinda ·  ppl ·  HUGE ·  stuff ·  alot ·  freaking ·  totally ·  scary  *(init:  considerable ·  enormous ·  thereof ·  counseling ·  (~)*
- `query S_z`:  ppl · .what ·  ajax ·  lol ·  etc ·  juste ·  btw ·  wich  *(init:  tanto ·  Neither · Neither ·  seventeen ·  meu)*
- `query R`:  .. ·  … ·  . ·  % ·  ! ·  ... ·  .... · ……  *(init:  ______ · \x80\x99 ·  © · ₂ ·  [_)*
- `query R_z`:  .. ·  % ·  ! ·  . ·  … ·  .... · …… ·  .....  *(init:  ______ · ₂ ·  © · \x80\x99 ·  \\`)*

**Top keys:**

-  is meant for vintage-era hockey. What-the-⟪#@⟫!%
- atari⏎⏎Would love a comment every so often⟪ <<⟫⏎⏎Sh
-  hinting at the joys of a Christmas to come⟪?⏎⏎⏎⟫Of course
- ., localized vs. multistate clusters). Even⟪ <⟫100%
- im⏎Translated by: Aoitenshi⏎⏎⟪«⟫ Prev Chapter
-  an impromptu Pepsi commercial for their #OutOf⟪The⟫Blue Campaign
-  of this Issue⏎⏎⏎Page 29 of 75⟪⏎⏎⟫2 
-  hunters are far more likely to endorse others. There⟪â⟫€™s

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  their profile with words like "expert"⟦ and⟧  →   likely to endorse others. There⟪â⟫€™  (0.84, h3)
-  and BackCasting are entirely different animals⟦.⟧  →  share¦improve this answer⟪⏎⟫Back  (0.31, h3)
-  binary options brokers make money⏎⏎Instant payments⟦⏎⏎⟧  →   seconds⏎⏎How it works?⏎⏎⏎⟪the⟫ price  (0.57, h2)
- lander movie or something. I don't⟦ know⟧  →  -10 15:11⟪⏎⏎⟫     (0.21, h3)
-  minutes after the proclamation of Israel's independence⟦ on⟧  →  , deep friendship and mutual respect⟪.⏎⏎⏎⟫   (0.64, h3)
-  modest arrangements for the materials that you need⟦.⏎⏎⟧  →   up Your Roofs?⏎⏎At⟪ the⟫ point  (0.29, h2)

#### L14 kv1 c69 (head h2) — work 0.036, rate 0.464 | cos(k, init)=0.34, cos(q, init)=0.54, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  burgeoning ·  rhythms ·  swirling ·  ventured ·  solitude ·  siblings ·  rhythm ·  shadow  *(init: Interaction · TextInput · Reservation ·  Interaction · Altern)*
- `key S_z`:  descent ·  rhythms ·  rhythm · sink ·  solitude ·  Rivers ·  chambers ·  companions  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`:  and · 's · on · ’s · ley ·  from · ingly ·  with  *(init: om · -equ ·  teammate · ernaut · ley)*
- `key R_z`:  from · on ·  and ·  with · ley ·  along · aside · ingly  *(init:  unfavor · -equ · om · let · >\\)*
- `query S`:  overwhelmingly ·  largely ·  primarily ·  increasingly ·  understandably ·  arguably ·  ultimately ·  ostensibly  *(init:  sustainability ·  italiana ·  semiconductor ·  unanimously ·  foliage)*
- `query S_z`:  resulting ·  Americas ·  currencies ·  Broadcasting ·  disproportionately ·  Indonesian ·  PARTICULAR ·  qualifying  *(init:  italiana · .BooleanField ·  refunded ·  sensation ·  Broadcasting)*
- `query R`:  ** ·  General ·  the ·  unc · \xa0\n ·  general ·  brief ·  M  *(init: \xa0 · \xa0\xa0 · \xa0\n · \n\n · /qt)*
- `query R_z`:  the ·  ** ·  General ·  unc ·  brief ·  M ·  tre ·  general  *(init: \xa0 · \xa0\xa0 · \xa0\n · \n\n ·  “)*

**Top keys:**

-  to each one of my points below courtesy of Ben⟪ Root⟫ from the
- , Senior Editor/Tobacco, CSP⏎⏎Jim⟪ Fisher⟫ (C
-  op-ed saying as much by Business Editor Todd Wass⟪erman⟫. Yet
-  Hall on wheels...⏎⏎It's almost as if Taylor⟪ Hall⟫ is to
- -21, 2015 Portland, OR⏎⏎⟪Center⟫ for Problem
-  of a jelly-like substance containing millions of microscopic fibers⟪ suspended⟫ in cere
- .D.⏎Our grateful acknowledgement to the Princeton Bio Brain⟪ Center⟫ for permission
- istic attitude isn't surprising considering the society he was⟪ born⟫ and brought

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of police:⏎⏎A body of government employees⟦ trained⟧  →  :⏎⏎A body of government employees⟪ trained⟫ in  (0.29, h2)
-  alchohol, or Pauly ⏎⟦     ⟧  →   help file will be amm⟪ended⟫ so  (0.13, h2)
-  shortstop, a position he has no⟦ business⟧  →   have made teams place a greater⟪ emphasis⟫ on  (0.12, h2)
-  even light, can escape. The theory⟦ of⟧  →   light, can escape. The⟪ theory⟫ of  (0.37, h2)
-  G.P. or an Accredited Pract⟦ising⟧  →   dietary advice nor to take the⟪ place⟫ of  (0.47, h2)
-  addition to previous commitments, memorandums⟦ of⟧  →   1950s following American⟪ disillusion⟫ment  (0.08, h2)

#### L14 kv1 c34 (head h3) — work 0.034, rate 0.489 | cos(k, init)=0.52, cos(q, init)=0.27, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`:  cybersecurity ·  policymakers · !-- ·  macOS ·  methodologies · _DELTA ·  methodology ·  方法  *(init:  ## · """\n\n · µ · !\\ ·  µ)*
- `key S_z`: ulos · _configs · _DELTA · chedulers · ไม · [][] · !-- · \\">\\  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`:  \u200b\u200b · cape · ️ · :</ ·  firstly · lob ·  laden · IS  *(init: ️ · < · \x80\x99 · ' · '-)*
- `key R_z`: cape ·  firstly ·  \u200b\u200b · :</ · stellung · IS · lob · once  *(init: < · '- · :* · /* · _-)*
- `query S`:  abound ·  ostensibly ·  prowess ·  burgeoning ·  commonplace ·  squarely ·  outset ·  centerpiece  *(init:  hugely ·  largely ·  frankly ·  folks ·  HUGE)*
- `query S_z`:  predecessors ·  outset ·  respondents ·  centerpiece ·  repercussions ·  shortcomings ·  apparatus ·  imperialism  *(init:  tão ·  \xad ·  um ·  і · ¦)*
- `query R`:  — ·  – ·  -- ·  ― ·  - ·  − · — · —a  *(init:  ___ · ##### ·  ................................ · ¹ · [^)*
- `query R_z`:  – ·  — ·  -- ·  ― ·  - ·  − · — · ,  *(init: ##### · [^ ·  ___ · ¹ · ³)*

**Top keys:**

- . More importantly, understand that managing a data portfolio⟪–⟫muchlike
-  The truth is, it was a long time coming⟪ --⟫ his racism
- oco and Susser have fueled speculation about where growth⟪--⟫both through
-  in their body? ⏎⏎Without a police presence⟪–⟫without an
-  the social behavior of squirrel monkeys with frontal lesions is⟪ relevant⟫ here.⏎⏎
- .⏎⏎Earnings-based methods⏎⏎These approaches are commonly⟪ used⟫ for established
-  by an exegesis of the etymology of⟪ ś⟫amatha
-  allowing US Southern Command the use of seven military bases⟪ –⟫ three naval

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and Attainment⏎Buddhah⟦ood⟧  →  ⏎Nirvāna⟪ ·⟫ Three  (0.75, h3)
-  police presence–without an authoritative, trained⟦ presence⟧  →   ⏎⏎Without a police presence⟪–⟫without  (0.94, h3)
-  that may people are trying to game the⟦ system⟧  →   likely to endorse others. There⟪â⟫€™  (0.87, h3)
-  make it and those to whom it is⟦ addressed⟧  →  There are two kinds of propaganda⟪ —⟫ rational  (0.86, h3)
-  binary options brokers make money⏎⏎Instant payments⟦⏎⏎⟧  →   brokers make money⏎⏎Instant payments⟪⏎⏎⟫High  (0.69, h3)
-  methods can yield different numbers⏎⏎Three main⟦ methods⟧  →  ’s value is a complex process⟪—⟫part  (0.49, h3)

### L14 kv2

#### L14 kv2 c60 (head h5) — work 0.046, rate 0.464 | cos(k, init)=0.79, cos(q, init)=0.66, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`:  mild ·  deep ·  maximum ·  major ·  extremely ·  basic ·  minimum ·  minimal  *(init:  extremely ·  tremendous ·  incredibly ·  biggest ·  maximum)*
- `key S_z`: _HIGH · .Simple ·  partial · Partial · final ·  minimum · Great · _least  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`:  enough · mente · ness · most · LY · (er · -hearted · ly  *(init:  enough · mente · LY · ely · ily)*
- `key R_z`: mente ·  enough · (er · -hearted · Enough · most · ness · ened  *(init:  enough · ely · ily · LY · ELY)*
- `query S`:  abound ·  freaking ·  kinda ·  somehow ·  HUGE ·  hopefully ·  looming ·  basically  *(init:  ppl ·  Being ·  somewhere ·  something · Being)*
- `query S_z`:  masih ·  presume ·  Enough ·  Depends ·  uncomment ·  alguna ·  implying ·  filesize  *(init: .SetText ·  Covers · .ensure · Screens ·  нет)*
- `query R`:  practically ·  nearly ·  more ·  totally ·  very ·  importantly ·  probably ·  similarly  *(init:  very ·  relatively ·  much ·  more ·  entirely)*
- `query R_z`:  practically ·  nearly ·  more ·  totally ·  similarly ·  equally ·  importantly ·  very  *(init:  very ·  relatively ·  much ·  more ·  entirely)*

**Top keys:**

- -established relationship exists between increases in crime and tourism;⟪ major⟫ economic crimes
-  not an authentic expression of the beliefs and values the⟪ greater⟫ disruptive the
-  try to touch everything they possibly can, but the⟪ further⟫ they spread
-  me to search Youtube for info, because it's⟪ hard⟫ to find
-  it as accessing the afterlife. But it's⟪ clear⟫ from the
-  more lax with their standards. Whatâ€™'⟪ great⟫ is that
-  jobs. While Saskatchewan’s right-wing government, a⟪ close⟫ ally of
-  females should commit suicide by some grotesque means (⟪true⟫ to his

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  machine you want to remote into.⏎⏎An⟦ even⟧  →   were on the network.⏎⏎A⟪ less⟫ secure  (0.78, h5)
- ish) blog post. Also it would⟦ be⟧  →  ?⏎⏎⏎Of course it would be⟪ easy⟫ to  (0.91, h5)
-  making the code behind software, but not⟦ so⟧  →   hate it. Google is really⟪ amazing⟫ at  (0.80, h5)
- ⏎You are very active Higher You are⟦ inactive⟧  →   Needs⏎You are very active⟪ Higher⟫ You  (0.64, h5)
-  or concentrating. It can have can have⟦ long⟧  →  . It can have can have⟪ long⟫ term  (0.95, h4)
- Marie Gignac), is as⟦ close⟧  →   Gignac), is as⟪ close⟫ as  (0.84, h4)

#### L14 kv2 c37 (head h5) — work 0.043, rate 0.497 | cos(k, init)=0.72, cos(q, init)=0.79, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  doctr ·  catchy ·  vintage ·  pervasive ·  exotic ·  afflict ·  fluffy ·  hardcoded  *(init: """\n\n\n · '''\r\n · '))\n\n\n · """\r\n\r\n · "\n\n\n)*
- `key S_z`:  extern ·  doctr ·  Milf ·  simp ·  loft ·  vintage ·  domest ·  exempt  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`:  &# ·  `` ·  \\$ · \x08 · &# ·  ’ ·  â ·  erectile  *(init:  â ·  &# ·  Â ·  \\$ ·  ``)*
- `key R_z`:  &# ·  ’ ·  `` ·  erectile ·  ($( ·  \\$ ·  â · \x08  *(init:  â ·  &# ·  \\$ ·  Â ·  ``)*
- `query S`:  freaking ·  rampant ·  downright ·  squarely ·  mainstream ·  largely ·  blatant ·  outright  *(init:  freaking ·  squarely ·  supposedly ·  looming ·  downright)*
- `query S_z`:  petty ·  murky ·  ripe ·  blindly ·  flawless ·  lofty ·  makeshift ·  fullest  *(init:  booming ·  pedals ·  loophole ·  freaking ·  Inflate)*
- `query R`:  […]\n\n · raft · ...\n · ++++++++ ·  ...\n · \\xa · erc ·  Whats  *(init:  ...\n ·  […]\n\n ·  Amazing ·  ...\n\n · Ã)*
- `query R_z`:  […]\n\n · ...\n · raft · ++++++++ ·  ...\n · erc · \\xa ·  Fair  *(init:  Amazing ·  […]\n\n ·  Little ·  ...\n ·  Rare)*

**Top keys:**

-  the article. I definitely do think solar energy and⟪ tiny⟫ houses go
-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
-  year’s Master of Man, hence the similar title⟪.sm⟫oke⏎⏎
-  as pulsed-field gel electrophoresis (⟪PF⟫GE)
- 's what I know. Everyone is living together at⟪ Fraser⟫'s Ridge
-  "Tru Society" and their clothing line "⟪Auf⟫stand".

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎9 Answers 9⏎⏎up vote⟦ ⟧  →   Answers 9⏎⏎up vote⟪ ⟫2  (0.99, h4)
-  research to figure out how the different pieces⟦ of⟧  →  ⏎⏎Part of the appeal of⟪ tiny⟫ houses  (0.43, h5)
-  the weekly visit. You have to sat⟦-⟧  →   visit. You have to sat⟪-⟫ is  (0.93, h4)
-  can get down to why eggs, and⟦ egg⟧  →  Information on the use of egg⟪ whites⟫ in  (0.59, h5)
- igne? Short answer: No, Av⟦ril⟧  →   mean Sidney Crosby is Avril⟪ Lav⟫igne  (0.71, h5)
- ⏎  2. HADOOP⟦-⟧  →   2. HADOOP⟪-⟫126  (0.98, h4)

#### L14 kv2 c24 (head h5) — work 0.026, rate 0.515 | cos(k, init)=0.30, cos(q, init)=0.28, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  Tag ·  tag ·  bag ·  app ·  ov ·  tagging ·  tags ·  Tattoo  *(init:  workflow ·  connectivity ·  connectors ·  protects ·  implants)*
- `key S_z`: tag · Tags ·  Tes · 网 · .band ·  Tattoo ·  tes ·  Tag  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: uality ·  Former · ain ·  formerly · relude ·  latest · ut ·  former  *(init: id · heets · aroo · along · ability)*
- `key R_z`: ut · uality · atro · ain · andi ·  Former ·  duly · AIN  *(init: aroo · along · id · -out · 比)*
- `query S`: """\r\n\r\n · """\n\n · """\n · ."""\n · г · """\n\n\n · ')\r\n\r\n · ()))\n\n  *(init:  largely ·  wildly ·  overarching ·  understandably ·  fleeting)*
- `query S_z`: г · vin · .SP · iw · ENG · olumn · IB · adi  *(init:  BACK · /simple · 】【 · \u200c ·  intimacy)*
- `query R`: ORB · Ã · ATCH · [in · izu · odie · ansa · chin  *(init:  straightforward ·  most ·  obvious · Ã ·  tempting)*
- `query R_z`:  ARISING · INV · [in ·  USING · 'A · ASURE · visit ·  obl  *(init:  most ·  obvious ·  determined ·  straightforward ·  tempting)*

**Top keys:**

- 34 days previous was 33 and I don't⟪ ov⟫ulate till
- ’s interest in mind, practice “other-oriented”⟪ speech⟫ and thereby
-  where Huxley discusses the role and use of⟪ propaganda⟫. Specifically
-  August, it concluded a secret deal with Colombian President⟪ Uri⟫be,
-  amount of data(All subfolders) from one⟪ imap⟫ server to
-  Guillermo has been producing high quality products, mainly⟪ chairs⟫ and tables
-  their Indiegogo project for "Martell⟪ TV⟫", a
- A hunting⏎⏎I went to IKEA with a⟪ tape⟫ measure and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Plains in the United States to northern Mexico⟦ and⟧  →   Plains in the United States to⟪ northern⟫ Mexico  (0.31, h5)
-  FIN 571 Guillermo Furniture Store Concepts⟦ Paper⟧  →  illermo Furniture Store Concepts Paper⟪ FIN⟫   (0.69, h5)
- ishun Sonomono (Subculture⟦ edition⟧  →   Hobo Brazil (Brazil edition⟪ only⟫)⏎  (0.68, h5)
- ⏎⏎⏎⏎  • IKEA LACK TV⟦ unit⟧  →  ⏎⏎⏎⏎  • IKEA L⟪ACK⟫ TV  (0.33, h5)
- Brain Injury Lawyers⏎⏎Car accidents are a⟦ leading⟧  →   Lawyers⏎⏎Car accidents are a⟪ leading⟫ cause  (0.96, h4)
- ostasis⏎⏎Each cell must keep⟦ millions⟧  →  ⏎⏎Each cell must keep⟪ millions⟫ of  (0.83, h5)

#### L14 kv2 c10 (head h5) — work 0.017, rate 0.412 | cos(k, init)=0.33, cos(q, init)=0.24, cos(k, q)=+0.51

**Lens reads (trained; init in parentheses):**

- `key S`:  largely ·  squarely ·  mainly ·  abound ·  rampant ·  freaking ·  heavily ·  vastly  *(init:  abound ·  infamous ·  blazing ·  countless ·  brutally)*
- `key S_z`:  squarely ·  blindly ·  heavily ·  fullest ·  outright ·  mainstream · _MAJOR ·  scant  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`:  &# · `` · &# ·  nowrap · IALOG ·  rumours · <!-- · ина  *(init:  entire ·  whole · following ·  following ·  various)*
- `key R_z`: `` ·  &# · ина · IALOG · 当 ·  unm · Though ·  although  *(init:  entire ·  whole · following ·  following ·  various)*
- `query S`:  largely ·  squarely ·  downright ·  rampant ·  abound ·  mostly ·  sheer ·  mainly  *(init:  mostly ·  freaking ·  vastly ·  rampant ·  Mostly)*
- `query S_z`:  sheer ·  lightly ·  lofty ·  hefty ·  heavily ·  unmistak ·  flurry ·  murky  *(init:  internals ·  mostly · mostly ·  massively ·  intensely)*
- `query R`:  &# · &nbsp · &# · ?\n\n\n\n · <br · &quot · ...\n\n\n · \u200c  *(init: uka ·  shame ·  first · ubi ·  while)*
- `query R_z`:  &# · &# · &nbsp · ?\n\n\n\n · <br · umo · &quot · meter  *(init:  shame ·  first ·  while · uka · лож)*

**Top keys:**

- Twenty-Nine Medical Causes of “Schizophrenia⟪”⏎⏎⟫Excerpt
- ated to make headlines and causing widespread damages to enterprises⟪.⟫ The truth
- bie space so that I could keep the desktop clear⟪.⟫ The IN
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  and we both had a vision to change the world⟪.⟫ Then we
- , is in the midst of a data renaissance⟪.⟫ For many
-  America so that Colombia becomes the regional hub for operations⟪.⟫ On 
-  a good source of local, wild-caught fish⟪.⟫ While fish

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- iculous Thing I’ve Heard⟦⏎⏎⟧  →   Thing I’ve Heard⟪⏎⏎⟫You  (0.51, h4)
-  or wet and cool fungi growing intermission⟦.⏎⏎⟧  →  Celebrate the chill⟪⏎⏎⟫8  (0.14, h4)
-  Action, activity and the chance to play⟦⏎⏎⟧  →   activity and the chance to play⟪⏎⏎⟫566  (0.68, h5)
- ine Medical Causes of “Schizophrenia⟦”⏎⏎⟧  →   Causes of “Schizophrenia⟪”⏎⏎⟫Ex  (0.43, h4)
-  and/or a location⏎⏎Find a Lawyer⟦⏎⏎⟧  →   a location⏎⏎Find a Lawyer⟪⏎⏎⟫More  (0.49, h5)
- ku no Soshiki Volume 1⟦⏎⏎⟧  →   Soshiki Volume 1⟪⏎⏎⟫Part  (0.49, h5)

### L14 kv3

#### L14 kv3 c9 (head h7) — work 0.083, rate 0.500 | cos(k, init)=0.80, cos(q, init)=0.79, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  adaptive ·  Adaptive ·  Turbo ·  turbo ·  raster ·  fort ·  ros ·  Bomb  *(init: """\r\n\r\n · """\n\n · """\n\n\n · ()))\n\n · """\n)*
- `key S_z`:  simp ·  #[ · aptive ·  Adaptive ·  adaptive · templ · .Pool · #[  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`:  &# · \x08 ·  \\$ ·  `` ·  ($( · â ·  ``( · &#  *(init: â ·  â · ё · igure · ––)*
- `key R_z`:  ($( · \x08 ·  \\$ ·  erectile ·  &# · ât · â · ё  *(init: â · ё · –– ·  â · û)*
- `query S`:  freaking ·  abound ·  supposedly ·  squarely ·  vastly ·  downright ·  looming ·  rampant  *(init:  freaking ·  squarely ·  supposedly ·  abound ·  petty)*
- `query S_z`:  petty ·  prefetch ·  visceral ·  frivol ·  flurry ·  Baton ·  blindly ·  attic  *(init:  pedals ·  loophole ·  aider ·  Drupal ·  taboo)*
- `query R`:  â ·  ...\n · ...\n · ,...\n ·  […]\n\n ·  &# ·  Ã ·  ...\n\n  *(init: Ã ·  ...\n ·  […]\n\n ·  Ã · ...\n)*
- `query R_z`:  ...\n ·  â · ...\n ·  Ã · ,...\n · \\xa ·  ...\n\n ·  […]\n\n  *(init:  ...\n ·  […]\n\n · Ã ·  Amazing · \\xa)*

**Top keys:**

-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
- . Finally, it provides a number of measures your⟪ agency⟫ can take
-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
- SBWIRE) -- 12/26/⟪201⟫2 --
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  in The Business Professor, updated September 29,⟪ ⟫2019
- ery Cross Reviews⏎⏎  • Tatiana⏎   ⟪ ⟫2019

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the willingness of restaurants to bring kids in⟦ has⟧  →   families." Family dining has changed⟪ dram⟫ati  (0.68, h7)
- LAN IP Address" –  Matt Jun⟦ ⟧  →   Address" –  Matt Jun⟪ ⟫4  (0.47, h7)
- . –  chrisaycock Jan⟦ ⟧  →    chrisaycock Jan⟪ ⟫15  (0.81, h7)
-  the word ‘BLOATING’ be⟦ arranged⟧  →   ‘BLOATING’ be⟪ arranged⟫?⏎⏎⏎⏎  (0.83, h6)
- 6 billion in debt and investors thanked ⟦them⟧  →   (August 3, ⟪201⟫3  (0.18, h7)
-  invite me to connect on LinkedIn because I⟦ don⟧  →   likely to endorse others. There⟪â⟫€™  (0.36, h7)

#### L14 kv3 c56 (head h7) — work 0.052, rate 0.417 | cos(k, init)=0.65, cos(q, init)=0.57, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  psychedelic ·  Blockchain ·  Tesla ·  blockchain ·  cartel ·  Motorcycle · Tesla ·  Panasonic  *(init: Tesla ·  Jaime ·  Tesla ·  NRL ·  ALS)*
- `key S_z`: Lexer · SQLite · .BigInteger ·  CUDA · .Azure ·  SQLite · Tesla ·  ACPI  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: smouth · ´s · ston · roys ·  vars · OTHER · roe ·  """.  *(init: /OR · уж · inder · estar · pel)*
- `key R_z`: smouth ·  sendData · mentions · roys · atica ·  """. ·  Harr · MD  *(init: ycopg ·  rects · pel · gist · cheduler)*
- `query S`:  freaking ·  badass ·  petty ·  gigantic ·  aka ·  speculative ·  supreme ·  lesbian  *(init:  freaking ·  rampant ·  mainstream ·  badass ·  superficial)*
- `query S_z`: そして ·  Reggie · .singleton ·  inflater · .cloudflare ·  vanilla ·  Shia ·  Vanilla  *(init: ensored ·  primaries ·  clinics ·  hotline ·  vibration)*
- `query R`: theless ·  Collins · ITA ·  Robinson · (-- ·  both ·  Kelly · mage  *(init: nan · (Config ·  Ch · obo · indo)*
- `query R_z`: theless ·  Collins · (-- ·  Robinson ·  both ·  Kelly · ITA ·  these  *(init: nan ·  Ch · (Config · obo · indo)*

**Top keys:**

-  of Ventus, some sudden pain was brought to⟪ Viktor⟫... This
- itiously recorded on tape.⏎⏎The only way that⟪ Sterling⟫'s speech
- . They ⏎      hope that one day, the⟪ QB⟫.EXE
- ?⏎I can't pick just one. Anything by⟪ Kas⟫ie West
- . Everyone is living together at Fraser's Ridge.⟪ Jamie⟫ gets called
-  "Tru Society" and their clothing line "⟪Auf⟫stand".
-  to confirm this point I have to buy and read⟪ Rita⟫ Baner
- (Linnaeus, 1758)⏎⏎The⟪ Luna⟫ Moth

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  worst offseason decisions, especially when a guy⟦ like⟧  →   36-year old Jamey⟪ Carroll⟫ has  (0.29, h7)
-  residential home to stop the relationship between her⟦ son⟧  →   a long-distance relationship with boyfriend⟪ Raphael⟫ (  (0.39, h7)
-  set up the desk, lined it up⟦ with⟧  →  uous the surface the inside of⟪ IKE⟫A  (0.16, h7)
-  put on an outstanding performance. The same⟦ weekend⟧  →   own. ⏎⏎Recently,⟪ Trev⟫oy  (0.32, h7)
-  made, but it failed miserably.⟦ Seattle⟧  →  cent) lawsuit against the Seattle⟪ Seahawks⟫.⏎⏎  (0.71, h7)
- -and-tricks/backward-forecast http⟦://⟧  →   forecasting? http://www.sp⟪ider⟫financial  (0.75, h7)

#### L14 kv3 c43 (head h7) — work 0.041, rate 0.468 | cos(k, init)=-3518326784.00, cos(q, init)=0.00, cos(k, q)=-0.11

**Lens reads (trained; init in parentheses):**

- `key S`: ")} · ')])\n · ]))\r\n · ени · "])) · ])), · ")},\n · ]\r\n  *(init: ! · " · # · $ · %)*
- `key S_z`: uese · ени · umes · USE ·                         · NOWLED · ень · (ValueError  *(init: ! · " · # · $ · %)*
- `key R`:  other · ses ·  latter ·  these · fy · /how · /if ·  eventual  *(init: rels · /OR · reh · aine · rain)*
- `key R_z`: fy · !!)\n · /if ·  interesting · aille · ses · /how ·  other  *(init: rels · aine · reh · vey · FS)*
- `query S`:  freaking ·  abound ·  squarely ·  arguably ·  looming ·  rampant ·  supposedly ·  downright  *(init: ! · " · # · $ · %)*
- `query S_z`:  petty ·  freaking ·  caucus ·  squarely ·  supposedly ·  propio ·  makeshift ·  murky  *(init:  aren ·  weren ·  contributor ·  wasn ·  attendees)*
- `query R`:  —\n\n ·  cbd ·  gover · і · (er · bies ·  Edited · \u200c  *(init: ! · " · # · $ · %)*
- `query R_z`:  —\n\n ·  gover ·  cbd · і · (er · bies ·  Edited · »  *(init: \xa0 ·  cr · att · \ufeff · \u200b)*

**Top keys:**

-  thereby avoiding fruitless investigative efforts (1). However⟪,⟫ whether the
-  and Atlanta. The markets were underserved then.⟪ But⟫ starting in
-  be wrong, but I wouldn't bet on it⟪ if⟫ it was
-  league will transform them into quasi-governmental agencies.⏎⏎⟪And⟫ if they
-  book contains proper references for that claim against Gandhi.⟪ If⟫ yes,
-  put a fat washer on top of each bolt,⟪ since⟫ I
-  often misinterpret it as accessing the afterlife.⟪ But⟫ it's
-  as salaries, utilities, taxes and insurance. However⟪,⟫ labor times

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ism." Trump's foreign policy, if⟦ there⟧  →   Trump's foreign policy, if⟪ there⟫ is  (0.68, h6)
-  they simply wouldn't endure what you have⟦ to⟧  →   growing, they simply wouldn't⟪ endure⟫ what  (0.55, h7)
-  that phrase "Canadian soil" once and⟦ for⟧  →   "Canadian soil" once and⟪ for⟫ all  (0.26, h6)
-  which nothing can escape was not fully appreciated⟦ for⟧  →   can escape was not fully appreciated⟪ for⟫ another  (0.36, h6)
-  United States, there can be as many⟦ as⟧  →  , they can live up to⟪ ⟫7  (0.05, h7)
-  not about who played the best; it⟦'s⟧  →   about who played the best;⟪ it⟫'s  (0.31, h6)

#### L14 kv3 c108 (head h7) — work 0.020, rate 0.510 | cos(k, init)=0.51, cos(q, init)=0.37, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`:  changes ·  success ·  situation ·  experience ·  increase ·  existing ·  usual ·  difference  *(init:  actual ·  matters ·  overall ·  successful ·  concerns)*
- `key S_z`:  changes ·  values ·  success ·  differences · needs ·  increases ·  Uses · \tvalues  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: nels · /generated · ake · nings · iveness · fully · ives · /output  *(init: nel · iveness · ake · \\_ · nings)*
- `key R_z`: /generated · nels · iveness · ake · ives · nings · /output · fully  *(init: nel · iveness ·  \\` · \\_ ·  Embedded)*
- `query S`: г · .B · ."""\n · .H · """\r\n\r\n · ,F · """\n · 120  *(init: """\n\n\n · """\r\n\r\n · ')\r\n\r\n · ()))\n\n · """\n\n)*
- `query S_z`: OUNT · г · USE · ories · res · 241 · ym · .B  *(init: _reading · _neighbors · _BREAK · oglob ·  ----------------)*
- `query R`: Ã ·  â ·  Â · â · aseline · rev ·  Einsatz ·  Luft  *(init:  Mon · andle · or ·  conv · orian)*
- `query R_z`: .linalg · aseline · Lane · icter · picable ·  gi · 842 ·  turret  *(init:  Mon ·  conv · imeline · andle ·  Ap)*

**Top keys:**

-  the reader or listener. These associations increase the effective⟪ impact⟫ of your
- . In many classic cocktails, eggs were an important⟪ part⟫ of the
-  "Aufstand". These two guys have exceptional individual⟪ success⟫ which leads
-  Colombian President Uribe, allowing US Southern Command the⟪ use⟫ of seven
- 000 to take military training course⏎⏎With the enthusiastic⟪ support⟫ of the
-  the total elapsed time taken by FSNamesystem.get⟪Additional⟫Block()
- My group is interested in how cells control the functional⟪ state⟫ of proteins
-  (1). First, since all living organisms are⟪ related⟫, the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  works?⏎⏎⏎the price movement direction⏎⏎⏎up⟦ to⟧  →  Gain up to ⟪92⟫%⏎  (0.87, h7)
- 255, the cost of 17 k⟦gs⟧  →   15 kgs. of⟪ sugar⟫ is  (0.84, h7)
- ening⏎⏎The Biggest Stories Of The Week⟦ (⟧  →   Biggest Stories Of The Week (⟪August⟫   (0.86, h7)
-  subfolders) from one imap server to⟦ another⟧  →  All subfolders) from one⟪ imap⟫ server  (0.77, h7)
-  caffeine for a while and were used to⟦ drinking⟧  →   common if you don't have⟪ caffeine⟫ for  (0.79, h7)
- )⏎Jump to: navigation, search⏎⟦L⟧  →    (Redirected from⟪ Luna⟫ moth  (0.66, h7)

### L14 kv4

#### L14 kv4 c50 (head h9) — work 0.042, rate 0.538 | cos(k, init)=0.49, cos(q, init)=0.53, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`:  heavy ·  hefty ·  herd ·  hype ·  heel · heavy ·  raw ·  rampant  *(init:  Critical · Critical ·  critical ·  technical ·  chemical)*
- `key S_z`: (raw ·  heuristic ·  heavy ·  heav ·  herd ·  allergy · heavy · (light  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`:  &# ·  â ·  `` ·  \\$ · \x08 · â ·  ($( · &#  *(init: imony · EXT ·  (...) · programming · >)*
- `key R_z`:  ($( ·  &# · â ·  â ·  \\$ ·  ``( · \x08 · \\u  *(init: EXT · docs · > · imony · Figure)*
- `query S`:  freaking ·  weird ·  purely ·  supposedly ·  eclectic ·  looming ·  abound ·  mainly  *(init:  freaking ·  weird ·  mainly ·  hefty ·  scary)*
- `query S_z`:  our ·  freaking ·  beige ·  airy ·  petty ·  alleged ·  vom ·  earthly  *(init:  dirty ·  brav ·  freaking · dirty · heavy)*
- `query R`:  ..."\n · ++++++++ ·  ..."\n\n ·  hundred · ...\n\n\n · GLOBALS · ,...\n · ntity  *(init:  dar ·  ones · itals · Generated · 1)*
- `query R_z`:  ..."\n · ++++++++ ·  hundred ·  ..."\n\n · /her · GLOBALS · oph · ,...\n  *(init:  dar · Generated · /all ·  ones · Markup)*

**Top keys:**

-  done.⏎⏎⏎If we equate teaching and learning in⟪ HE⟫ to a
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
-  keep your audience’s interest in mind, practice “⟪other⟫-oriented”
-  I turn and run off in the direction of the⟪ news⟫ tower.⏎
-  res- taurants have a reading program and a⟪ Meat⟫head of
-  the article. I definitely do think solar energy and⟪ tiny⟫ houses go
- , November 8, 2014⏎⏎S⟪ister⟫hood of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  helps that they've known each other for⟦ ⟧  →   they've known each other for⟪ ⟫11  (0.95, h9)
-  trained up on this because this is my⟦ ⟧  →   on this because this is my⟪ ⟫1  (0.93, h9)
-  appeal to parents frst by iden⟦-⟧  →   parents frst by iden⟪-⟫ t  (0.94, h9)
- ⏎  2. HADOOP⟦-⟧  →   2. HADOOP⟪-⟫126  (1.00, h9)
-  sell the remaining rice in order to gain⟦ ⟧  →   remaining rice in order to gain⟪ ⟫20  (0.94, h9)
-  share predicts higher levels of product innova⟦-⟧  →   higher levels of product innova⟪-⟫ t  (0.96, h9)

#### L14 kv4 c87 (head h9) — work 0.020, rate 0.444 | cos(k, init)=0.63, cos(q, init)=0.53, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`:  Colombian ·  plastic ·  Electro ·  Plastic ·  Thermal ·  volcanic ·  Plasma ·  thermal  *(init: Georgia ·  Alger · Vol ·  Alban · Al)*
- `key S_z`:  Plastic ·  plastic ·  Thermal ·  Colombian ·  Visual ·  volcanic · Visual ·  colonial  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: ities · ization · izations · ants ·  counterpart · mens · ist · son  *(init: ly · -only · Only · ity · ims)*
- `key R_z`: ities · ization · izations ·  counterpart · mens · ants · iteit · EMP  *(init: Only · -only · ims · ly · Anywhere)*
- `query S`: """\r\n\r\n · """\n\n\n · """\n · .COL · ."""\n · """\n\n · ()))\n\n · """\r\n  *(init: """\n\n\n · """\r\n\r\n · })\n\n\n · "\n\n\n\n · .)\n\n\n\n)*
- `query S_z`: Micro · .COL · Poly · ATIONAL · PLICATION · National · .Binary · ICAL  *(init: Micro · ("""\n · National · sexual · Western)*
- `query R`: - ·  pair ·  counterpart ·  host · ^- ·  Host ·  offending · -F  *(init:   · /all · oret · ids · anth)*
- `query R_z`:  counterpart ·  pair · - ·  offending · -F ·  representa ·  Host · -g  *(init: /all · /new ·   · ids · (all)*

**Top keys:**

-  was recently nominated for the Sisterhood of the World⟪ Blog⟫gers Award
-  Both live at a residential center run by a progressive⟪ social⟫ worker named
-  the Liliaceae family. The orchid⟪ plant⟫ family is
-  there.⏎Among them, four are wearing the same⟪ combat⟫ant suits
- actions, Regulations and Compartmentalization⏎⏎Ac⟪ademic⟫ article⏎
-  the enthusiastic support of the Saskatchewan government, the Canadian⟪ military⟫ is partnering
-  social consequences. CHAPTER 20 EMOTION 529⟪ Binary⟫ options 
-  four times to research clean water and assist an ⟪NG⟫O 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 6,500 soldiers. The US Fourth⟦ Naval⟧  →  500 soldiers. The US Fourth⟪ Naval⟫ Fleet  (0.93, h9)
- 't public agencies, that makes them ...⏎⏎⟦Private⟧  →  Are Sports Leagues or Teams⟪ Public⟫ Entities  (0.26, h8)
-  of militarism. Until recently, the⟦ Canadian⟧  →   the Saskatchewan government, the Canadian⟪ military⟫ is  (0.22, h8)
- centre last night during a feature on the⟦ Canadian⟧  →   night during a feature on the⟪ Canadian⟫ under  (0.28, h8)
- LIFE. 43 pages.⏎Ac⟦ademic⟧  →  . 43 pages.⏎Ac⟪ademic⟫ literature  (0.31, h8)
-  Saturn transit. Despite having the interpretation from⟦ the⟧  →   your astrological chart. The⟪ emotional⟫ response  (0.24, h8)

#### L14 kv4 c27 (head h9) — work 0.017, rate 0.502 | cos(k, init)=0.39, cos(q, init)=0.36, cos(k, q)=+0.49

**Lens reads (trained; init in parentheses):**

- `key S`:  Ironically · ´s · ْ ·  arguably ·  onwards ·  thereof ·  understandably ·  literally  *(init:  holder ·  person ·  Buttons · \xad · kers)*
- `key S_z`: pcion · uations · 니다 · 钟 · occo · tings ·  olarak · ック  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: ️ ·  the ·  both ·  its · ———————— ·  some · ~~ · ————————————————  *(init: ‑ · · · ai ·  😀 · ~,)*
- `key R_z`: ———————— · ———————————————— · ️ ·  some · ~~ ·  the · ０ ·  both  *(init: ‑ · → · ² ·  😀 ·  😉\n\n)*
- `query S`: """\r\n\r\n · """\n\n · ')\r\n\r\n · '))\n\n\n · ()))\n\n · /\n\n\n · ))\r\n\r\n · )]\n\n  *(init: """\r\n\r\n · \tT · =b · ín · >B)*
- `query S_z`: """\n\n · __)\n\n · :',\n · """\r\n\r\n · oins · '))\n\n\n · def · /\n\n\n  *(init: >R · =b · *b · >G · >B)*
- `query R`: * ·  · ·  its · ０ · _ · ² · *D · ️  *(init: ² · < · ³ ·  × · *D)*
- `query R_z`:  its · * · ² · _ · *D · ０ · ROUT ·  ≤  *(init: ² · < · ³ · ₂ · <?)*

**Top keys:**

-  Renee Miller Google⏎    Look at the center⟪ of⟫ the flowers
-  for two or three months (if we stretch it⟪),⟫ we get
-  4 '09 at 19:10⏎⏎⟪If⟫ your office
-  salivary flow gives rise to swelling and pain⟪ of⟫ the gland
-  2⏎⏎I'm not sure what you mean⟪ by⟫ 'PHP
- . It is a data assessment and management strategy that⟪ encompasses⟫ life cycles
-  real problems affecting the Dodgers.⏎⏎While it's true⟪ that⟫ both the
- , such as your business quickly scans the blogosphere⟪ of⟫ business or

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Jun 4 '09 at 19⟦:⟧  →  4 '09 at 19⟪:⟫10  (0.98, h9)
-  that now has 65K views and⟦ ⟧  →   has 65K views and⟪ ⟫200  (0.96, h9)
-  part of a single genus comprising only about⟦ ⟧  →   a single genus comprising only about⟪ ⟫100  (0.99, h9)
- 2019-04-20 20⟦:⟧  →  -04-20 20⟪:⟫21  (0.40, h9)
-  global FSNamesystem lock for all those⟦ ⟧  →  Namesystem lock for all those⟪ ⟫186  (0.93, h9)
- , you'll find more options.⏎⏎share⟦¦⟧  →  'll find more options.⏎⏎share⟪¦⟫im  (0.90, h9)

#### L14 kv4 c9 (head h9) — work 0.016, rate 0.494 | cos(k, init)=0.39, cos(q, init)=0.49, cos(k, q)=+0.62

**Lens reads (trained; init in parentheses):**

- `key S`: \tThe · The · ──────── · ',)\n · ,))\n ·  The · :The · ._\n\n  *(init: '''\r\n · """\r\n\r\n · """\n\n · """\n\n\n · '''\n\n)*
- `key S_z`: ──────── · ,))\n · ="">\n · ',)\n · lapping · \tThe ·  ">\n · ,.\n\n  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: Frameworks · &quot · ¦ · utschen ·  Purs · ulin ·  *,\n ·  miscellaneous  *(init: \\_ ·  \\$ ·  ...\r\n · ild ·  Â)*
- `key R_z`: _Info · _Back · }", · "][" · _Ex · "}, ·  CASCADE · Frameworks  *(init: \\_ ·  \\$ ·  consid · ':{' · oll)*
- `query S`: -H · Di · -Th · -F · :The · Cr · -St · -Z  *(init:  hugely ·  largely ·  wholly ·  wildly ·  wreak)*
- `query S_z`: -Z · :The · CA · -H · -the · -F · ţi · Di  *(init:  Ps ·  Barack · kbd ·  by ·  vom)*
- `query R`: ...\n\n\n · ‐ · &nbsp ·  &# · &quot ·  ...\r\n ·  ____ · ilm  *(init: ...\n\n\n · ..."\n · ...</ ·  ...\r\n ·  ...)\n)*
- `query R_z`: specified · phet · __":\n · ulfill · ilm · "}\n\n · "}\n · "};\n  *(init: ...\n\n\n ·  ...)\n · ..."\n · ...</ ·  ..."\n)*

**Top keys:**

-  Five Precepts⏎Nirvāna ·⟪ Three⟫ Jewels
-  Hadoop Common⏎  2. HADO⟪OP⟫-126
-  to his popular (and insightful) work, A⟪ Brave⟫ New World
- ). An amphipathic helix in B⟪rl⟫1 is
- , 2015 Portland, OR⏎⏎Center for⟪ Problem⟫-Orient
-  2013) - News -⏎Switch Lights⏎⏎⟪The⟫ lights are
- iidae⏎Genus: Actias⏎⟪Species⟫: A
-  by the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , Hitler’s Minister for Armaments,⟦ Albert⟧  →  ’s Minister for Armaments,⟪ Albert⟫ Spe  (0.95, h9)
-  with satisfaction.⏎⏎This reminded me of K⟦.⟧  →  .⏎⏎This reminded me of K⟪.⟫ K  (0.96, h9)
-  An amphipathic helix in⟦ B⟧  →  ipathic helix in⟪ B⟫rl  (0.99, h9)
-  rules. Sophie (Mélissa D⟦és⟧  →   Sophie (Mélissa D⟪és⟫orm  (0.96, h9)
-  ways can the letters of the word ‘⟦B⟧  →   the letters of the word ‘⟪B⟫LOAT  (1.00, h9)
-  over your server, I will recommend using⟦ P⟧  →   server, I will recommend using⟪ P⟫EAR  (0.88, h9)

### L14 kv5

#### L14 kv5 c37 (head h11) — work 0.069, rate 0.503 | cos(k, init)=0.74, cos(q, init)=0.78, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`:  pervasive ·  swarm ·  beige ·  stif ·  shimmer ·  bolster ·  evoke ·  raster  *(init:  ak · (resultado · Ak · """\n\n\n · dbl)*
- `key S_z`:  fort ·  exempt ·  furn ·  vest ·  raster ·  peach ·  rebate ·  beige  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`:  &# ·  `` · &# ·  ``( ·  \\$ ·  erectile · -- · ``  *(init:  &# ·  â ·  `` ·  Â ·  \\$)*
- `key R_z`:  &# ·  erectile ·  ``( ·  `` ·  \\$ · -- ·  ($( · ё  *(init:  &# · ё ·  `` ·  â ·  \\$)*
- `query S`:  freaking ·  abound ·  supposedly ·  vastly ·  looming ·  downright ·  petty ·  mainly  *(init:  freaking ·  supposedly ·  abound ·  basically ·  squarely)*
- `query S_z`:  petty ·  beige ·  bezier ·  Indy ·  makeshift ·  pew ·  freaking ·  supposedly  *(init:  pedals ·  illegally ·  Footer ·  petty ·  pov)*
- `query R`: ,...\n · ...\n ·  ...\n ·  suck · ++++++++ · &# ·  ...\n\n · \\xa  *(init:  ...\n ·  \u200b\u200b · Ã · ...\n ·  ...\n\n)*
- `query R_z`: ,...\n · ...\n ·  suck ·  ...\n · ++++++++ ·  ...\n\n · &# · \\xa  *(init:  ...\n ·  \u200b\u200b · uit · \\xa · В)*

**Top keys:**

-  belch (at 3:12 in this⟪ vid⟫). You
-  530 PART IV HIGHER FUNCTIONS A study⟪ binary⟫options brokers
- . Finally, it provides a number of measures your⟪ agency⟫ can take
- At the headquarters, I change into the combatant⟪ suit⟫ in the
- SBWIRE) -- 12/26/⟪201⟫2 --
- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
-  "Tru Society" and their clothing line "⟪Auf⟫stand".
-  done.⏎⏎⏎If we equate teaching and learning in⟪ HE⟫ to a

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Stories Of The Week (August 3⟦,⟧  →   (August 3, ⟪201⟫3  (0.68, h11)
- yno nipples fat inverted for three times⟦ per⟧  →  4-5 cardio sessions per⟪ pint⟫ of  (0.79, h11)
- . Youtube is a search engine, and⟦ video⟧  →   That's more natural for video⟪ discovery⟫,  (0.33, h11)
-  struggle to plug in a few important⟦ ⟧  →   convert your energy to use regular⟪ appliances⟫⏎⏎  (0.89, h11)
-  couple of attacks which made headlines in ⟦201⟧  →   De-brief of Year ⟪201⟫8  (0.61, h11)
-  Guillermo’s distributors. One of Guill⟦ermo⟧  →   with one of Guillermo’s⟪ distributors⟫.  (0.60, h11)

#### L14 kv5 c77 (head h11) — work 0.047, rate 0.468 | cos(k, init)=0.72, cos(q, init)=0.47, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  Gl ·  suk ·  ak ·  gri · dbl · Gl ·  Adri ·  Cf  *(init:  Gl ·  Gr · Sn ·  Ac ·  Su)*
- `key S_z`: ogl · dbl · ков ·  Gl ·  suk · /gl ·  gri · Gl  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: 'l · ders · ulating · ply · ulated · atively · /down · ced  *(init: pute · act ·  Fauc · ricular · ri)*
- `key R_z`: ulating · 'l · Pow · ulated · atively · .wik ·  incons · Evt  *(init: ricular · vars · ursive · pute · bot)*
- `query S`:  abound ·  freaking ·  invariably ·  blatant ·  blatantly ·  kinda ·  vastly ·  looming  *(init:  invariably ·  burgeoning ·  abound ·  bespoke ·  admittedly)*
- `query S_z`:  acknow ·  visceral ·  beige ·  vig ·  vested ·  invokes ·  ineff ·  ignor  *(init:  abril ·  Nuevo · ibri ·  Bris ·  prive)*
- `query R`:  suck ·  tend · enci · ilated ·  prol ·  priorit · erc ·  Buddy  *(init: illon · _sql ·  …. ·  stellar · cept)*
- `query R_z`:  suck ·  tend · enci · erc · ilated · omm ·  prol ·  priorit  *(init: _sql · illon ·  stellar · 算 · cept)*

**Top keys:**

-  axe from the league for a racist rant that was⟪ surre⟫ptit
-  there a website to advise you when best to take⟪ si⟫ and what
-  find work is a good thing, it's not⟪ prov⟫able using
- ADOOP-1269⏎⏎DFS Scalability:⟪ nam⟫enode
-  achieve great heights beyond imagination. Tru Def and⟪ Trev⟫oy Pointer
-  is greater than that of their assets alone.⏎⏎A⟪ val⟫uator determines
-  year’s Master of Man, hence the similar title⟪.sm⟫oke⏎⏎
- ⏎⏎Winter in Mumbai is something to celebrate. To⟪ sav⟫our and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  if you are pregnant or breast-feeding⟦,⟧  →   such as stomach problems, and⟪ par⟫acet  (0.31, h11)
-  more sophisticated for kids, and certainly restaurants⟦ are⟧  →   appeal to parents frst by⟪ id⟫en  (0.26, h11)
-  and work can be effortlessly done without any⟦ snow⟧  →   large enough to oblige snow⟪fl⟫akes  (0.71, h11)
-  eyed and reminiscent, I burrp,⟦ I⟧  →  ary eyed and reminiscent, I⟪ bur⟫rp  (0.47, h11)
- , and non-rational propaganda that is⟦ not⟧  →   in favor of action that is⟪ conson⟫ant  (0.61, h11)
- 't find this much. Medicinally you⟦ should⟧  →   chestbreast.⏎⏎You should⟪ g⟫yn  (0.50, h11)

#### L14 kv5 c83 (head h10) — work 0.026, rate 0.470 | cos(k, init)=0.45, cos(q, init)=0.61, cos(k, q)=+0.46

**Lens reads (trained; init in parentheses):**

- `key S`:  business ·  Business ·  technology ·  history ·  History ·  company ·  material ·  Technology  *(init: MG ·  MG · H · T · B)*
- `key S_z`:  BUSINESS ·  Business ·  business · business ·  HISTORY ·  History · ISTORY · Business  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: keeping ·  without · eer · hips · &# ·  &# · IZ · ele  *(init:  and ·  since ·  along ·  while ·  alongside)*
- `key R_z`:  without · keeping · hips · eer ·  as · without ·  with · ingham  *(init:  and ·  since ·  along ·  as ·  regardless)*
- `query S`:  questionable ·  hefty ·  hopefully ·  squarely ·  HUGE ·  burgeoning ·  understandably ·  largely  *(init:  abound ·  blatantly ·  vehement ·  supposedly ·  burgeoning)*
- `query S_z`:  musician ·  screenplay ·  audience · -bodied ·  SOURCE ·  browsers ·  handbook ·  viewer  *(init:  veins ·  rebate ·  subplot ·  branches ·  garments)*
- `query R`:  and ·  since ·  while ·  with ·  but ·  because ·  whereas ·  without  *(init:  and ·  while ·  as ·  since ·  with)*
- `query R_z`:  and ·  since ·  while ·  with ·  because ·  but ·  when ·  without  *(init:  and ·  while ·  as ·  since ·  with)*

**Top keys:**

-  present in about 1.3% of the⟪ population⟫ though most
- ⏎⏎    So far, the weakest book in the⟪ series⟫. This
-  that are part of the vast Orchidaceae⟪ family⟫. L
- 6.’⏎‘You will be briefed on the⟪ functions⟫ of your
-  examining the vari- ables described above in the⟪ Area⟫ arrangement.
-  article as:"Communication and Individual Perception," in The⟪ Business⟫ Professor,
-  another Server running Windows Server 2003 on my⟪ network⟫. But
-  The norm for farming fish is very harmful to the⟪ environment⟫ in several

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  So far, the weakest book in the⟦ series⟧  →  , the weakest book in the⟪ series⟫.  (0.57, h10)
-  about 1.3% of the⟦ population⟧  →  1.3% of the⟪ population⟫ though  (0.73, h10)
-  ground sources. 2. Returns contaminated⟦ water⟧  →  . 2. Returns contaminated⟪ water⟫ to  (0.44, h10)
-  enjoyed the book, but I enjoyed the⟦ movie⟧  →   book, but I enjoyed the⟪ movie⟫ that  (0.50, h10)
- testing and BackCasting are entirely different⟦ animals⟧  →   BackCasting are entirely different⟪ animals⟫.  (0.31, h10)
- , the moths produce two generations each⟦ year⟧  →   moths produce two generations each⟪ year⟫.  (0.16, h10)

#### L14 kv5 c30 (head h10) — work 0.023, rate 0.422 | cos(k, init)=0.38, cos(q, init)=0.56, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`:  Gn · jn ·  hn ·  \n    \n · didn ·  Ji · \t\t\n\t\n ·  mM  *(init:  (). · />.\n · >). ·  ""). · ]].)*
- `key S_z`:  Gn · jn ·  mM · .hd ·  \n    \n ·  '''\n\n · ---------\n\n · ---------\n  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: \text · `` · 1 · rob · ### · rud · .\n\n\n · aim  *(init: agini ·  meanwhile · /apps · Each · ###)*
- `key R_z`: ### · 一个 · getConfig · ![ · rud ·  Fargo · \tin ·  QTimer  *(init: <!-- · ![ · З · ### ·  While)*
- `query S`:  Đ ·  Jr ·  Jan ·  Gr ·  Mét ·  Fl ·  Feb ·  Gl  *(init:  collagen ·  VF ·  Croatia ·  collage ·  vr)*
- `query S_z`:  Đ ·  Ft · hcp ·  Jan ·  Jr ·  Mét ·  Fl ·  Gov  *(init:  collagen ·  Img ·  Croatia ·  descr ·  VF)*
- `query R`: ½ · ¼ · .x · ¾ ·  anybody · .X ·  ANY · ire  *(init: lake ·  eds ·  Soon ·  Fact ·  graves)*
- `query R_z`: ½ · ¼ · .x ·  ANY · regexp · ¾ · ., ·  anybody  *(init: lake ·  ate ·  implic ·  Verse ·  Soon)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  on common values, deep friendship and mutual respect.⏎⏎⏎⟪ ⟫ • United
- August 3, 2013) - News⟪ -⏎⟫Switch Lights
- ichia coli Cluster Evaluation⏎⏎Cite This Article⟪⏎⏎⏎⟫Highlight and
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  of this Issue⏎⏎⏎Page 29 of 75⟪⏎⏎⟫2 
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
-  and insurance. However, labor times would decrease to⟪ ⟫20 %

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  will be the longest in Colombia at ⟦3⟧  →   regional hub for operations. On⟪ ⟫14  (0.32, h10)
-  • Fix Version/s: 0.⟦14⟧  →   2. HADOOP⟪-⟫126  (0.85, h10)
-  doesn't help that the Dodgers are ⟦2⟧  →   atop the NL West) rank⟪ ⟫1  (0.47, h10)
- dard IMAP library.⏎⏎  ⟦1⟧  →   any other client too.⏎⏎ ⟪ ⟫1  (0.44, h10)
-  as manufacturing. This option was undesirable to⟦ Guill⟧  →  Guillermo Furniture Store Essay⟪⏎⏎⟫Gu  (0.36, h10)
-  global temperature has only increased by about ⟦1⟧  →  abrera, the first of⟪ ⟫30  (0.60, h10)

### L14 kv6

#### L14 kv6 c9 (head h13) — work 0.052, rate 0.515 | cos(k, init)=0.51, cos(q, init)=0.45, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  staunch ·  boast ·  uphold ·  rampant ·  pave ·  soak ·  rant ·  encompass  *(init:  Structure · \ttask · (task · target ·  Workout)*
- `key S_z`:  bake ·  soak ·  mismatch ·  enact ·  preset ·  timestep ·  bead ·  enacted  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`:  &# ·  `` ·  \\$ · &# · \\_ · \x08 · `` · \\-  *(init: able · less · mate · -of · -specific)*
- `key R_z`:  &# ·  `` ·  \\$ · \\_ · ё · \\- ·  \\` ·  erectile  *(init: -of · mate · mates · -wise · ่า)*
- `query S`:  freaking ·  basically ·  supposedly ·  mostly ·  arguably ·  abound ·  hopefully ·  mainly  *(init:  freaking ·  downright ·  looming ·  abound ·  decidedly)*
- `query S_z`:  worldly ·  pedals ·  freaking ·  earthly ·  pedal ·  illegally ·  tribe ·  tribal  *(init:  circa ·  IMDb ·  personals ·  propio ·  compar)*
- `query R`: SEE · king ·  зап ·  Amazing ·  suck · mates ·  DIY · /cmd  *(init:  determin ·  cons · cription ·  stable ·  spatial)*
- `query R_z`: SEE ·  зап · king ·  Amazing ·  suck · mates ·  DIY · sel  *(init:  determin ·  \u200b\u200b ·  cons · cription · oss)*

**Top keys:**

- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
-  ¦ Main Page⏎⏎Chapter 5: My First⟪ Sort⟫ie⏎⏎
- ADOOP-1269⏎⏎DFS Scalability:⟪ nam⟫enode
-  I turn and run off in the direction of the⟪ news⟫ tower.⏎
-  Luna Moth, Megan McCarty141.jpg⏎⟪Act⟫ias l
-  deposit⏎only $10⏎Minimum option price⏎⏎⟪How⟫ does binary
-  PhD⏎In Creole kapab means "⟪can⟫" or
- , November 8, 2014⏎⏎S⟪ister⟫hood of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  reposted it below.⏎⏎  • So⟦ya⟧  →  .⏎⏎Any advice? Would soy⟪ balance⟫ me  (0.69, h13)
- atha and shiney:⏎⏎The Tibetan term⟦ is⟧  →  ymology of śamatha and⟪ shine⟫y  (0.60, h13)
- . should he sell the remaining rice in⟦ order⟧  →   he sell the remaining rice in⟪ order⟫ to  (0.71, h13)
- ! Go! Here We Go! Rock⟦ Lee⟧  →   Wakatte Kurenai⟪ January⟫   (0.59, h13)
- 12018, as the scientists wrote in⟦ the⟧  →   University of Bern, in a⟪ statement⟫.  (0.55, h13)
-  and go to school.⏎⏎I attend my⟦ first⟧  →  Chapter 5: My First⟪ Sort⟫ie  (0.63, h13)

#### L14 kv6 c13 (head h13) — work 0.034, rate 0.439 | cos(k, init)=0.62, cos(q, init)=0.35, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  ticket ·  registration ·  Structure ·  mission ·  Task ·  inventory ·  Ticket ·  Letter  *(init:  connector ·  instrumentation ·  colony ·  nutrition ·  transaction)*
- `key S_z`: _TEAM · .Region ·  License ·  Trade · [test · gorithm · [state · [file  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: less · able · (ed · lessly · uate · fully · mate · [d  *(init: less · -related · -wise · swith · -based)*
- `key R_z`: (ed · less · uate · able · iert · ducted · [d · mate  *(init: less · -related · -wise · swith · -based)*
- `query S`:  Monsanto ·  Ironically ·  allegedly ·  everybody ·  supposedly ·  illegally ·  terrorist ·  basically  *(init:  supposedly ·  freaking ·  somehow ·  blatantly ·  openly)*
- `query S_z`:  Monsanto ·  lesbians ·  OSI ·  Nike ·  Kiev ·  juga ·  Yugoslavia ·  Forrest  *(init:  suis ·  own ·  gates ·  stormed ·  ourselves)*
- `query R`:  implant ·  suck ·  зап ·  put ·  exc ·  descendants ·  oscill ·  spread  *(init:  …. ·  the · abe ·  regional · GRAPH)*
- `query R_z`:  suck ·  implant ·  put ·  зап ·  exc ·  descendants ·  spread ·  oscill  *(init: GRAPH ·  the · abe ·  …. ·  regional)*

**Top keys:**

- March 2007⏎⏎⏎Escherichia coli⟪ Cluster⟫ Evaluation⏎⏎
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
-  heights beyond imagination. Tru Def and Trevoy⟪ Pointer⟫ have put
-  down time to search for certain stores where you can⟪ track⟫ down the
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
-  there, so there is no problem even if I⟪ head⟫butt her
-  little leprachaunish, Kuldip⟪ launched⟫ into J
-  Burke arrived such as blake, mayers,⟪ finger⟫, st

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  pointless supplies that you donor actually requires yet⟦ you⟧  →   cash for pointless supplies that you⟪ donor⟫ actually  (0.45, h13)
- 500). Nowhere does the National Safety⟦ Council⟧  →   from salmonella.” The FDA⟪ states⟫ that  (0.46, h13)
-  while checking the map for ten minutes,⟦ I⟧  →   change my clothes, and I⟪ head⟫ towards  (0.20, h13)
-  and directs the singers. Martin (Alex⟦andre⟧  →   Marion-Rivard and Alexandre⟪ Land⟫ry  (0.95, h13)
-  program, the last thing you take is⟦ to⟧  →   Medicinally you should try to⟪ daytime⟫ in  (0.28, h13)
-  But, when he saw someone he knew⟦ he⟧  →   Jesus, if Roger didn't⟪ go⟫ through  (0.63, h13)

#### L14 kv6 c41 (head h13) — work 0.033, rate 0.458 | cos(k, init)=0.26, cos(q, init)=0.15, cos(k, q)=+0.34

**Lens reads (trained; init in parentheses):**

- `key S`:  cornerstone ·  publication ·  onstage ·  centerpiece ·  notification ·  trajectory ·  workflow ·  instrumentation  *(init:  message · \tmessage ·  connection · connection · message)*
- `key S_z`: .resource · notification ·  publication · allocation ·  Allocation · [edge · inventory ·  allocation  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: -wide · wide · -wise · wise · less · -specific · 's · ’s  *(init: tte · keeping · aub · -taking · yum)*
- `key R_z`: -wise · -wide · wide · wise · -app · less · swith · -specific  *(init: keeping · tte · yum · aub · -taking)*
- `query S`:  freaking ·  looming ·  impactful ·  onslaught ·  overarching ·  abound ·  damning ·  incoming  *(init:  freaking ·  flagship ·  abound ·  somehow ·  miscellaneous)*
- `query S_z`:  incoming · incoming ·  compar ·  inflict ·  spreading ·  incur ·  flowing ·  Incoming  *(init:  kommer ·  seeker ·  Neal ·  linkage ·  Stephan)*
- `query R`:  behalf ·  whatever ·  ath ·  space ·  statutory · arching ·  accordance ·  undisclosed  *(init:  Theme ·  Culture · rate ·  [...]\n\n ·  Rate)*
- `query R_z`:  behalf ·  whatever ·  ath ·  undisclosed ·  space ·  accordance · arching ·  permanent  *(init:  Theme ·  Culture · rate ·  [...]\n\n ·  Rate)*

**Top keys:**

-  a 2 week history of chills and non⟪-product⟫ive cough
-  point-source spread is unknown and doubtless varies in⟪ relation⟫ to pre
-  make conversation. This helps you to communicate on mutual⟪ ground⟫.⏎⏎Pre
-  to agriculture we find as the main source of our⟪ country⟫’s food
-  should be done for the poor on a political/⟪structural⟫ level and
-  for weeks.⏎⏎A couple of beginner exercises for in⟪ research⟫ to get
-  difference between these two concepts. In this analogy,⟪ activity⟫ is what
-  through education, environmental restoration, sustainable agriculture, reliable⟪ infrastructure⟫, consistent

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to take care of business. Going all⟦ in⟧  →   care of business. Going all⟪ in⟫ and  (0.63, h13)
-  out, small wiggles from side⟦ to⟧  →  , small wiggles from⟪ side⟫ to  (0.74, h13)
-  I hope that's right it's definitely⟦ along⟧  →   clomid (if I make⟪ Sense⟫)  (0.50, h13)
- , at what frequency.⏎⏎share¦im⟦prove⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.59, h13)
-  about a VPN connection.⏎⏎share¦im⟦prove⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.34, h13)
- scientiously targeting that belly fat to the⟦ key⟧  →   times per week targeting the major⟪ ingredient⟫ groups  (0.38, h13)

#### L14 kv6 c82 (head h12) — work 0.026, rate 0.384 | cos(k, init)=0.42, cos(q, init)=0.63, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`:  hefty ·  (?) ·  decidedly ·  proposal ·  exhibition ·  phenomenon ·  exploitation ·  solidarity  *(init: +. · \\. ·  an ·  An · An)*
- `key S_z`: /demo ·  "%. · ’) ·  (?) · levard · emption · +) · 제  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: \text · ¹ · ** · 1 ·  thereof · {{ · intree · \r\n\r\n\r\n  *(init:  finally · ortal · rror ·  viz · oden)*
- `key R_z`: 一个 · \r\n\r\n\r\n · 1 · 以下 · ¹ · 200 · porte · 期  *(init: ortal ·  viz · rror · atorial · iversary)*
- `query S`: ’ll ·  emerges · ’ve ·  Seems · 'll ·  stems · ’d ·  squarely  *(init:  freaking ·  vibes ·  vibe ·  weird ·  Boom)*
- `query S_z`: imps · /? · 'll · ’ll · ems · umbs · .em · 稍  *(init: /int ·  Didn ·  reminded · CTRL · umbs)*
- `query R`: nt · an · ots · ** · ready · ort · emb · 830  *(init: amp · nt · urb · ustin · emic)*
- `query R_z`: nt · ^n · (d · 830 · ffer · able · -an · ort  *(init: nt · amp · adc · ustin · eter)*

**Top keys:**

-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
- ome dynamics and control of proteostasis⟪⏎⏎⟫Each cell
- August 3, 2013) - News⟪ -⏎⟫Switch Lights
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
- 2007⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- 19-21, 2015 Portland, OR⟪⏎⏎⟫Center for
-  on common values, deep friendship and mutual respect.⏎⏎⏎⟪ ⟫ • United

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  that now has 65K views and⟦ ⟧  →   his upcoming album that now has⟪ ⟫65  (0.49, h12)
-  This month in December, we saw over⟦ ⟧  →   in December, we saw over⟪ ⟫500  (0.60, h12)
-  invokes (chooseTarget) takes only about⟦ ⟧  →  chooseTarget) takes only about⟪ ⟫97  (0.46, h12)
-  the Dow Jones industrial average plunged more than⟦ ⟧  →   Jones industrial average plunged more than⟪ ⟫572  (0.66, h12)
-  against Russia, announced it would be sending⟦ ⟧  →  , announced it would be sending⟪ ⟫200  (0.62, h12)
-  death from choking on food is rated at⟦ ⟧  →   choking on food is rated at⟪ ⟫1  (0.65, h12)

### L14 kv7

#### L14 kv7 c9 (head h15) — work 0.063, rate 0.502 | cos(k, init)=0.73, cos(q, init)=0.73, cos(k, q)=+0.19

**Lens reads (trained; init in parentheses):**

- `key S`:  hefty ·  staunch ·  looming ·  blockbuster ·  hype ·  openly ·  rampant ·  Highlight  *(init: """\r\n\r\n · ,F · """\n\n · :E · ')\r\n\r\n)*
- `key S_z`:  Paste · Paste ·  Highlight ·  Leak ·  Beef ·  Heal ·  exempt ·  Heater  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`:  &# · &# ·  `` · \x08 · `` · \xa0 · \u200b\n\n ·  ``(  *(init:  â · ё ·  \\$ ·  &# · \x08)*
- `key R_z`:  &# · ё · &# · \x08 ·  `` · \u200b\n\n · `` ·  ``(  *(init: ё ·  \\$ · \x08 ·  &# ·  â)*
- `query S`:  freaking ·  mostly ·  abound ·  stuff ·  basically ·  nowadays ·  Mostly ·  somehow  *(init:  basically ·  stuff ·  nowadays ·  mostly ·  supposedly)*
- `query S_z`:  versa ·  alors ·  clipboard ·  anyway ·  afterwards ·  everywhere ·  smear ·  worldly  *(init:  würde ·  usefulness ·  versa ·  afterward ·  afterwards)*
- `query R`: \n\n · \n · "\n\n · -\n\n · ”\n\n · ()\n\n · ;\n\n · -\n  *(init:  actually ·  maybe ·  probably · ...\n ·  guys)*
- `query R_z`: \n\n · "\n\n · \n · -\n\n · ”\n\n · ()\n\n · -\n · ;\n\n  *(init:  actually ·  maybe ·  probably · ...\n ·  guys)*

**Top keys:**

-  one looks clearly different.⏎⏎He must be from the⟪ Leader⟫ class.
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  as:"Communication and Individual Perception," in The Business⟪ Professor⟫, updated
-  examining the vari- ables described above in the⟪ Area⟫ arrangement.
- by Ronald W. Glensor & Kenneth J.⟪ Peak⟫⏎⏎The
- cherichia coli Cluster Evaluation⏎⏎Cite This⟪ Article⟫⏎⏎⏎Highlight
- 2014⏎⏎⏎Issue link:⏎⏎Contents of this Issue⟪⏎⏎⏎⟫Page 
- Actias luna) is a lime-green,⟪ Near⟫ctic Saturn

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- /⏎⏎Other suggestions?⏎⏎share¦improve⟦ this⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.36, h15)
-  I took clomid :) good luck x⟦⏎⏎⟧  →  ?⏎no reactions⏎⏎comments (⟪7⟫)⏎⏎  (0.48, h14)
- improve this question⏎⏎9 Answers ⟦9⟧  →   the 2-minute tour ×⟪⏎⏎⟫I  (0.87, h15)
-  large families." Family dining has changed dram⟦ati⟧  →   achievements. Additionally, the res⟪-⟫ t  (0.28, h15)
-  I mean thank you, Indian Idol!⏎⏎⏎⟦m⟧  →   02, 2008⟪⏎⏎⟫Why  (0.69, h15)
-  more options.⏎⏎share¦improve this⟦ answer⟧  →   the 2-minute tour ×⟪⏎⏎⟫I  (0.73, h15)

#### L14 kv7 c37 (head h15) — work 0.047, rate 0.478 | cos(k, init)=0.62, cos(q, init)=0.50, cos(k, q)=+0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  this ·  everything · \u200b\u200b ·  company · …the · ‘s ·  project ·  currently  *(init: >). · ]]) · ） · \']." · })\r\n\r\n)*
- `key S_z`: %\n · heel · ``\n ·  ])\n · "})\n · %) · %'\n · else  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: \xa0 · \xa0\n · \xa0\xa0 · \xa0\xa0\xa0 · isters · \ufeff · \xa0\xa0\xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0  *(init:  Nuevo · readcrumb · \xa0\xa0\xa0 ·  newest · .hardware)*
- `key R_z`: isters · \xa0\n · \xa0 · \xa0\xa0\xa0 · .\n\n · \xa0\xa0 ·  SIDE ·  challenge  *(init:  Nuevo · .hardware · .sparse · EMBER · until)*
- `query S`:  thankfully ·  HUGE ·  freaking ·  anymore ·  stuff ·  angst ·  everything ·  awesome  *(init:  thereafter ·  abound ·  anymore ·  thankfully ·  greatly)*
- `query S_z`: thouse ·  NOTHING ·  tostring · .INSTANCE · .parent · quelle ·  meantime ·  updater  *(init:  meantime ·  amour ·  therein ·  recount ·  thereafter)*
- `query R`: \xa0\n · .\n\n · \xa0 · !\n\n · :\n\n · …\n\n ·  .\n\n · ..\n\n  *(init: \n · \n\n · \n\n\n · ,\n · ;\n)*
- `query R_z`: .\n\n · !\n\n · :\n\n · -\n\n · ,\n\n · ..\n\n · ?\n\n · \xa0\n  *(init: \n · \n\n · \n\n\n · ,\n · \n\n\n\n)*

**Top keys:**

-  they are cryptocurrencies.⏎⏎1. What is a cryptocurrency⟪?⟫ And blockchain
-  just how can we predict what exactly is inherently unpredictable⟪?⏎⏎⟫Often times
- 's do it!' and then it happened". ⟪⏎⏎⟫Two guys
-  moved to my tumblr page:⏎⏎Please follow me there⟪!⏎⏎⟫Also,
- ⏎⏎The lights are on⏎⏎What's Happening⟪⏎⏎⟫The Biggest
-  Martell Brothers Studios, LLC is pleased to announce⟪ the⟫ launch of
- Information on the use of egg whites in cocktail recipes⟪⏎⏎⟫Raw eggs
-  together, so don't let this article discourage you⟪!⏎⏎⟫So You

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  this day as starting reference point for forecasting⟦?⟧  →   as starting reference point for forecasting⟪?⟫ http  (0.60, h15)
-  its the default behavior for IMAP account⟦)⟧  →   default behavior for IMAP account⟪)⟫ Once  (0.59, h15)
-  not letting mismatched socks get in the⟦ way⟧  →  Celebrate the chill⟪⏎⏎⟫8  (0.37, h15)
-  about your information ecosystem.⏎⏎Ask the Following⟦ Questions⟧  →   innovative, and insightful decision-making⟪.⏎⏎⟫For  (0.56, h15)
-  on your internet browser to use the DI⟦ calculator⟧  →   Nutrients⏎⏎Calculate Your BMI⟪⏎⏎⟫DI  (0.11, h15)
-  had a blast running around trying to keep⟦ up⟧  →   6, 2012⟪⏎⏎⟫Gr  (0.36, h15)

#### L14 kv7 c28 (head h14) — work 0.047, rate 0.476 | cos(k, init)=0.23, cos(q, init)=0.18, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`:  Mobil ·  Wol ·  Fog ·  WV ·  tung ·  Wald ·  Gum ·  Umb  *(init: _velocity · University · ("---------------- ·  university · 880)*
- `key S_z`:  IList ·  Mobil ·  Huang ·  Umb · [Z ·  Fog ·  Wol ·  Gon  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: gnore · herits · -str ·  whatever · ian ·  \\( · -class · iga  *(init:  herself · ulnerable ·  versus ·  anywhere · ist)*
- `key R_z`:  \\( · gnore · -str ·  whatever · cluding · ian · /Sub · iga  *(init: ulnerable ·  anywhere · /locale · onest ·  wherever)*
- `query S`:  freaking ·  supposedly ·  rampant ·  abound ·  vastly ·  petty ·  miscellaneous ·  blatant  *(init:  sixteen ·  wider ·  shifting ·  shorter ·  ridge)*
- `query S_z`:  civilian ·  beige ·  tribal ·  bureaucratic ·  vulgar ·  pathetic ·  indiscrim ·  sensual  *(init: _single · nine · semi ·  sixteen ·  per)*
- `query R`:  phot ·  suck ·  Jew · alar ·  tape ·  auto ·  multi ·  oral  *(init:  f ·  r · onymous · iver ·  M)*
- `query R_z`:  tape ·  suck · alar ·  phot ·  Jew ·  auto ·  sub · ode  *(init: .analytics ·  f ·  r · fully · ests)*

**Top keys:**

-  primates and rabbits have suggested the feasibility of an⟪ Binary⟫ trading brokers
-  you? Probably you were under the influence of a⟪ Uran⟫us transit
-  may inherit a tendency to be more prone to develop⟪ tension⟫-type headaches
-  of propaganda:⏎⏎There are two kinds of propaganda —⟪ rational⟫ propaganda in
- , everything about their profiles is suspect, including their⟪ End⟫orsements
-  Go! Here We Go! Rock Lee (Less⟪ Vocal⟫)⏎ 
-  different counties and incorporated areas … everyone had their own⟪ zoning⟫ and ordinances
- 's in pre-school, we decided to have a⟪ gymn⟫astics party

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  go a mile and it's a different⟦ city⟧  →   areas … everyone had their own⟪ zoning⟫ and  (0.58, h14)
-  Hockey Canada beat stop using that phrase "⟦Canadian⟧  →   during a feature on the Canadian⟪ under⟫-  (0.66, h14)
-  has to be an idiot and go over⟦ and⟧  →   to be an idiot and go⟪ over⟫ and  (0.60, h14)
-  athletes⏎  6. Vigorous⟦ activity⟧  →    5. Heavy activity⟪ e⟫.g  (0.41, h14)
-  those to whom it is addressed, and⟦ non⟧  →   are two kinds of propaganda —⟪ rational⟫ propaganda  (0.83, h14)
- xl/tips-and-tricks/backward⟦-⟧  →  xl/tips-and-tricks⟪/back⟫ward  (0.27, h14)

#### L14 kv7 c53 (head h15) — work 0.033, rate 0.395 | cos(k, init)=0.52, cos(q, init)=0.73, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`:  😉\n\n · Magn ·  🙂\n\n · \u200b\n\n · † ·  Nag · .\n\n\n\n\n\n\n\n · ~\n\n  *(init:  Turbo ·  TL ·  Nano ·  Diesel ·  San)*
- `key S_z`: † · \u200b\n\n · .\n\n\n\n\n\n\n\n ·  Negro · Magn · .mag · ?"\n\n\n\n · .*\n  *(init: -bottom · elsey ·  gentle ·  plenty ·  Plenty)*
- `key R`: ville · ``` · ót ·     ·  \n ·  Nacht · /OR ·  dés  *(init: ®, · ® · ™ · © ·  meanwhile)*
- `key R_z`: those · Those ·  dés ·  Those ·     · ót ·  Afterwards ·  cherish  *(init: ®, · © · ® · AT ·  WHETHER)*
- `query S`:  buoy ·  merely ·  thereof ·  livelihood ·  casual ·  socio ·  sketch ·  sow  *(init:  Nepal ·  impass ·  livelihood ·  sketch ·  dusk)*
- `query S_z`:  suc · 造 · 户 ·  selv ·  sow · 民 · ocio · 所  *(init: heart ·  Nepal ·  shutil · .img · Untitled)*
- `query R`: \n · \n\n · \n\n\n · \r\n · \n\n\n\n · \n    \n · \r\n\r\n · \n\n\n\n\n\n  *(init: \n · \n\n · \n\n\n · \r\n · \n\n\n\n)*
- `query R_z`: \n · \n\n · \r\n · \n\n\n · \n\n\n\n · \n\n\n\n\n\n · \n    \n · \r\n\r\n  *(init: \n\n · \n · \n\n\n · \n\n\n\n · \r\n)*

**Top keys:**

- , last accessed July 7, 2020⟪,⏎⏎⟫Next Article
- ichia coli Cluster Evaluation⏎⏎Cite This Article⟪⏎⏎⏎⟫Highlight and
-  okay : Action, activity and the chance to play⟪⏎⏎⟫566946
-  based on common values, deep friendship and mutual respect⟪.⏎⏎⏎⟫  •
-  FRFI 211 Oct / Nov 2009⟪⏎⏎⟫Pin It
- , posture, and exercise may help to prevent headaches⟪.⏎⟫It usually
- . Peak⏎⏎The Problem of Crimes Against Tourists⟪⏎⏎⟫This guide
-  burrp, I mean thank you, Indian Idol⟪!⏎⏎⏎⟫megan

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to avoid problems or a return trip.⟦6⟧  →  ensor & Kenneth J. Peak⟪⏎⏎⟫The  (0.14, h15)
-  of Living in a Solar-Powered Tiny⟦ House⟧  →  't let this article discourage you⟪!⏎⏎⟫So  (0.34, h15)
-  be that person they look up to".⟦ ⟧  →   and then it happened". ⟪⏎⏎⟫Two  (0.65, h15)
-  and a little disappointing.⏎⏎  • Melissa⟦ ♥⟧  →  -10 15:11⟪⏎⏎⟫     (0.34, h15)
- 3. Valuation methods can yield different⟦ numbers⟧  →   owners need to know about valuation⟪⏎⏎⟫Read  (0.25, h15)
- cede, Senior Editor/Tobacco,⟦ CSP⟧  →   Hot Markets for Convenience Store Growth⟪?⏎⏎⏎⟫Angel  (0.99, h15)

