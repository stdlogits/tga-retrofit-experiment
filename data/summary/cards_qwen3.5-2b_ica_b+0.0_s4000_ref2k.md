# Stage 4 Unit Cards: Qwen/Qwen3.5-2B — `ica_b+0.0_s4000_ref2k`

Frozen pre-norm SiLU DGA (NoPE), 64 held-out DCLM docs. Each featured unit shows its S-lens & R-lens weight reads (trained vs. ICA init, with cosines in the residual metric), its top key firings `⟪ ⟫`, and its top attention events `⟦query⟧ → ⟪key⟫`.

## Per-layer population summary (student forward pass)

| layer | firing rate (z > b) | key PR | work PR |
|---|---:|---:|---:|
| L3 | 0.535 | 27.0 | 48.6 |
| L7 | 0.495 | 28.2 | 46.7 |
| L11 | 0.496 | 33.5 | 49.2 |
| L15 | 0.507 | 30.6 | 43.2 |
| L19 | 0.493 | 27.7 | 56.8 |
| L23 | 0.504 | 27.3 | 56.2 |

## Featured units (top by work share per KV head)

### L3 kv0

#### L3 kv0 c141 (head h3) — work 0.035, rate 0.581 | cos(k, init)=0.16, cos(q, init)=0.30, cos(k, q)=+0.61

**Lens reads (trained; init in parentheses):**

- `key S`: 'https · amaha · /AFP ·  Www · :The · "https · ?... · >"+  *(init: aeda · ErrorMsg · 的还有 · 方面也 · ().")*
- `key S_z`: ('<? · (END · (WebDriver · (TABLE · 版下载 · ("<? · “One · >"+  *(init: ErrorMsg · 延續 · 尾声 · 实实在在的 · 让更多人)*
- `key R`: fully · ately · 气和 · cono · ths ·  over · :left ·  garner  *(init: .): · 进行中 · ."< ·  appr · .':)*
- `key R_z`: .segment ·  Derek · (scene · _over · (exc ·  Over · Compet · Ком  *(init:  housed · (ap · Chem ·  petr · 进行中)*
- `query S`: hawks ·  “[ · .gov ·  Wars · allahu · amaha · 言道 · .exports  *(init:  accordingly · 有以下 · 结果显示 ·  alternatively · 具体情况)*
- `query S_z`: hawks · allahu ·  “[ ·  Corinthians ·  consequat ·  chevy · 言道 · RESH  *(init: Interestingly · 有以下 · 責任 · 结果显示 ·  Successfully)*
- `query R`: fully · xes ·  that ·  fours ·  everytime ·  quite ·  flo · 的边缘  *(init: (fil · erno · :... ·  staggering · وح)*
- `query R_z`:  Forty · .What · .close ·  eighty ·  seventy · 的内 · 不在于 ·  fourteen  *(init: (fil · _pal ·  philosopher · 数据库中 · 愣)*

**Top keys:**

-  first base.⏎⏎That being said, James L⟪oney⟫ is
- ; maybe that’s the lower-bound threshold. Jill⟪ Stein⟫ and Evan
-  or “Environmental Studies.”⏎⏎Colonel Ross Erm⟪el⟫, a
-  and female soldiers.”⏎⏎Rabbi Eli Sad⟪an⟫
- , and Other Words - Nigel Volokh Nap⟪pe⟫ Number:
-  your sister in high school, btw.⏎⏎D⟪egg⟫jr said
-  his community. Each family was given just over a⟪ pound⟫ a
-  beginner exercises for in research to get massive with cellul⟪ite⟫ are the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- nant core exceeds the Oppenheimer-V⟦olk⟧  →   remnant core exceeds the Opp⟪en⟫heimer  (0.44, h0)
-  measure of how easy your landing page is⟦ to⟧  →   it's a measure of how⟪ easy⟫ your  (0.62, h3)
-  less money. Even using Chin-lung⟦ Hu⟧  →  . Even using Chin-lung⟪ Hu⟫ would  (0.50, h0)
-  lack of Vitamin B3 (niacin⟦)⟧  →   and paralysis.⏎⏎Pell⟪agra⟫:  (0.47, h0)
-  a nutritionist, either by phone or⟦ in⟧  →   with a nutritionist, either⟪ by⟫ phone  (0.46, h3)
-  have a favorite childhood book (if not⟦,⟧  →   you have a favorite childhood book⟪ (⟫if  (0.26, h0)

#### L3 kv0 c103 (head h0) — work 0.021, rate 0.534 | cos(k, init)=0.24, cos(q, init)=0.26, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`: rost · 甘露 · onium ·  pornstar ·  Masjid ·  Fiorentina ·  ({ · ugin  *(init: 消炎 · otonin ·  diets · ethyl ·  Dietary)*
- `key S_z`:  Fiorentina ·  Masjid · .Comparator · 腾讯视频 ·  Rohingya ·  QLabel · WXYZ · _snapshot  *(init: 消炎 ·  diets ·  Drug · otonin ·  Dietary)*
- `key R`:  with ·  consisting ·  from ·  and · ically ·  primarily ·  mainly ·  throughout  *(init: vit ·  nemlig · vet · 任何一种 · 草本)*
- `key R_z`:  mors · 主要由 ·  consisting ·  Sundays · CursorPosition · /select · 穿着一 ·  anthology  *(init:  vitamin ·  Vitamin ·  Drug ·  emerged · 草本)*
- `query S`:   · \n · “ · asted · bows · holders · stream ·  pornstar  *(init:  Scotch · eed · idge · 危害 · 曰)*
- `query S_z`: holders · asted · stream · bows · shield · 最强的 · itarian · antasy  *(init:  Scotch · 口感 ·  crunchy ·  Addiction ·  SUBSTITUTE)*
- `query R`:   \n\n · notes · STREAM ·  \n\n · itur · 其道 · CAC · aru  *(init: -based · 型和 · 之称的 · otropic · 型的)*
- `query R_z`:  Dragon · \tgroup · STREAM · _CAR · _DR ·  fools · _backup · 全部都  *(init:  द ·  combating ·  purity · 之称的 ·  Pharmac)*

**Top keys:**

- . When Uranus strikes you know it! In⟪ astrology⟫ Uranus
- act the established bureaucratic and ideological state.⏎⏎Div⟪ination⟫ of Temp
-  a sample is to:⏎⏎The effect of multiple⟪ filters⟫⏎⏎⏎⏎«
- I'm not sure what you mean by 'PHP⟪ Email⟫ Migration',
-  is a mathematically defined surface called an event⟪ horizon⟫ that marks
- 4⏎⏎Sisterhood of the World Bloggers⟪ Award⟫⏎⏎I
-  accepted⏎⏎Your best option would be set up a⟪ VPN⟫ back to
-  can cause serious complexes in males.⏎⏎deca⟪ cycle⟫ results bold

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 't very secure, or establish a VPN⟦ tunnel⟧  →   very secure, or establish a⟪ VPN⟫ tunnel  (0.54, h0)
-  you select IMAP as protocol and NOT⟦ POP⟧  →   [make sure you select IM⟪AP⟫ as  (0.49, h1)
- Black Hole⏎⏎A black hole is a⟦ region⟧  →  ⏎⏎Black Hole⏎⏎A black⟪ hole⟫ is  (0.50, h0)
-  3. Employs hormones, antibiotics⟦ and⟧  →  3. Employs hormones,⟪ antibiotics⟫ and  (0.58, h0)
-  who are barely a head taller than the⟦ net⟧  →   unintentional mistakes. And junior⟪ tennis⟫ players  (0.27, h1)
-  of the males I see.⏎⏎Title⟦ IX⟧  →   males I see.⏎⏎Title⟪ IX⟫ happened  (0.66, h0)

#### L3 kv0 c237 (head h2) — work 0.020, rate 0.476 | cos(k, init)=0.33, cos(q, init)=0.56, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`: \n · \n\n · ayan · cco · omba · anka · ASI · 2  *(init:  lenght · 建平 · 筆 ·  impro · 威)*
- `key S_z`: bem · Gs · 长度的 · "". · chart ·  Apoth · ativo · 好的  *(init: 建平 ·  lenght ·  LENGTH ·  phases · irii)*
- `key R`: 撬 · 您可能 · 所有的人 · <think> · aries · 璋 · 和张 · A  *(init: eau · 布伦 · 尽了 · 尽 ·  impro)*
- `key R_z`: 撬 · 和张 · 和刘 · .hom · _pal ·  Corinthians · 所有的人 · Bel  *(init: eau ·  vino ·  improvement · (QWidget · (['/)*
- `query S`:   · \n · . · s · ability · tons · ence · rama  *(init: \n ·   · \n\n · . · rama)*
- `query S_z`: andise · ability · ence · ourse · bilt · tons · so ·  Raider  *(init: awning · 得住 · inston · ving · akat)*
- `query R`:  likely ·  then · 马可 ·  also ·  probably · itch ·  nay · unts  *(init: stro · ↓↓ ·  evidence ·  implies · 不好看)*
- `query R_z`: 马可 · 强调了 ·  reassuring ·  weekly · \tif · 马路 ·  Bari · Ben  *(init:  We ·  Research · Research · We · 我们与)*

**Top keys:**

-  ideological state.⏎⏎Divination of Temporal Power⟪⏎⏎⟫During this
- 11 Oct / Nov 2009⟪⏎⏎⟫Pin It
- ⏎⏎Sisterhood of the World Bloggers Award⟪⏎⏎⟫I was
- 2,000 to take military training course⟪⏎⏎⟫With the
- 07⏎⏎⏎Escherichia coli Cluster Evaluation⟪⏎⏎⟫Cite
- Why Indian Idol 4 is such a compelling show⟪⏎⏎⟫Let me
-  Paradox of Professionalism in Inner-City Schools⟪⏎⏎⟫Darling
-  process of doing something, typically to achieve an aim⟪⏎⏎⟫1.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  there are different plans to look over too⟦.⟧  →   need.⏎⏎House Renovation⟪⏎⏎⟫Never  (0.33, h2)
-  sustainable fisheries and farmed seafood, etc⟦.⟧  →   Local Catch: Haag and Sons⟪⏎⏎⟫Making  (0.35, h2)
-  as a possible astrophysical reality.⟦⏎⟧  →  011⏎⏎Black Hole⟪⏎⏎⟫A  (0.37, h2)
-  so slightly and settled down with satisfaction.⟦⏎⏎⟧  →  4 is such a compelling show⟪⏎⏎⟫Let  (0.39, h2)
-  learned woman like her understood Gandhi such.⟦⏎⟧  →  ⏎⏎⏎anilkurup said⟪...⟫⏎⏎  (0.26, h2)
-  flowed toward the column to be absorbed.⟦⏎⟧  →  Predator of Flame⟪⏎⏎⟫Good  (0.32, h2)

#### L3 kv0 c47 (head h3) — work 0.020, rate 0.430 | cos(k, init)=0.01, cos(q, init)=0.02, cos(k, q)=-0.75

**Lens reads (trained; init in parentheses):**

- `key S`:   ·  ( · （ · 6 · ( · 5 · 3 · 0  *(init: 火烧 · ekan · akat · inka · oop)*
- `key S_z`: _Content · して · 走到 · 我方 · *( ·  etc ·  ( · _logic  *(init:  quantity · mentioned · ekan ·  Screening · Status)*
- `key R`: ‑ · ？ · ?\\ · 自然 · ！ · \\" · teste · ！？  *(init: 均匀 · IVED · lots · 上加 ·  contamin)*
- `key R_z`: \t\r\n ·         \r\n        \r\n · 私募 · teste · 命 · \t\r\n\t\r\n · 随行 · 鬼王  *(init: 均匀 · IVED · _environment · _quality ·  contamin)*
- `query S`:  “[ · "https ·  "}\\ · "x · ’T · &apos · 'https · ?...  *(init: aji · 暂无 · 幸 · Lastly · oral)*
- `query S_z`: "https ·  “[ ·  "}\\ · "x · "One · :> ·  :" · “In  *(init: 暂无 · 很强的 · 之乐 ·  ✔ ·  Rally)*
- `query R`:  over · 气和 ·  upon · fully ·  everytime · rong ·  nonetheless · 颇  *(init: 良多 ·  Dart ·  extern · <¦im_end¦> · 发自)*
- `query R_z`:  over · _over ·  everytime · .segment · Over · :left · Four · (exc  *(init:  Dart · 良多 · Functions · 每张 ·  Sign)*

**Top keys:**

- It seems simple enough. Should Scotland be an independent⟪ country⟫? Yes
- ⏎⏎Why Indian Idol 4 is such a compelling⟪ show⟫⏎⏎Let
-  2006⏎⏎Twenty-Nine Medical⟪ Causes⟫ of “
- In Puerto Rico, the art blogs have become vital⟪ spaces⟫ of discussion
-  data(All subfolders) from one imap server⟪ to⟫ another ,
-  Store Concepts Paper Sonora, Mexico was the ideal⟪ location⟫ for Guillermo
- 2015⏎⏎From the time our older⟪ son⟫ was a
-  skip on my promise to continue the series on game⟪ writing⟫ on Wednesday

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the desk, lined it up with the⟦ frame⟧  →  Simple Adjustable Standing⟪ Desk⟫⏎⏎  (0.27, h0)
-  Words - Nigel Volokh Nappe⟦ Number⟧  →  Formatting cover⟪ letter⟫ y  (0.35, h2)
-  of the users."⏎⏎Martell Brothers⟦ Studios⟧  →  ell TV", a free mobile⟪ application⟫ to  (0.14, h0)
-  into adolescence or early adulthood.⏎⏎M⟦PS⟧  →   types of mucopolysac⟪char⟫id  (0.17, h0)
-  associations.}, keywords = {Nurs⟦ing⟧  →   title = {Professional Values in⟪ Nursing⟫ and  (0.06, h3)
- share¦improve this answer⏎⏎Both⟦ your⟧  →   know how to connect remotely to⟪ another⟫ Server  (0.05, h0)

### L3 kv1

#### L3 kv1 c161 (head h6) — work 0.019, rate 0.480 | cos(k, init)=0.40, cos(q, init)=0.66, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`: . · iswa · ure · 「 · aravel · anity · 士 · ativity  *(init: 方向和 · uls · 【 · 方向的 · ushing)*
- `key S_z`: ++. · _ASSERT · 人大代表 · 意志力 ·  /* · 力道 ·  coupling ·  estimation  *(init: 手机的 · _sensitive · 方向和 · 方向的 · uls)*
- `key R`: \n\n ·  basically ·  essentially · fully · ș · emente · _. ·  perhaps  *(init: aura · abic · aux · ].' · ages)*
- `key R_z`: 美中 ·  assh ·  SCALE ·  Things · .build ·  Wade ·  Project · 自信的  *(init: aura · 时间和精力 ·  HUGE · abic ·  Are)*
- `query S`:   · “ · s · 宣告 · \n · 所谓 · ( · ablish  *(init: endl · (). · ourses · _) ·  ().)*
- `query S_z`: 宣告 · 粗暴 · imulator · ablish · camp · ourses · 功 · 十足的  *(init: endl · VALUE ·  (). ·  VALUE · 俭)*
- `query R`: 某天 · loi · , ·  oneself ·  toward · mez · ən ·  behalf  *(init: arse · 大事 · 注意的是 · ня · alse)*
- `query R_z`: (core · loi · 回歸 · 与客户 ·  idiot · 某天 · Oi · ِ  *(init: ня · 大事 · multi ·  fasta · arse)*

**Top keys:**

-  that someone has tried to bring it to the tabletop⟪.⟫ Who knew
-  that you simply can't find in any other place⟪.⟫⏎⏎Following
-  barbaric instincts which lie not far beneath the surface⟪.⟫ As this
-  immersive theatre and the rallies that have dominated modern politics⟪.⟫⏎⏎I
-  than 95% of the males I see⟪.⟫⏎⏎Title
-  fold, assemble into complexes, get modified and eliminated⟪.⟫ By observing
-  health, however, can cause serious complexes in males⟪.⟫⏎⏎de
-  flexibility in the knowledge that tomorrow may be entirely different⟪.⟫ One such

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  is to maintain the society as a system⟦.⟧  →   explained by the functions it performed⟪.⟫ The  (0.18, h7)
-  artistic, block or steel for your material⟦.⟧  →   consider what to do straightaway⟪.⟫ Up  (0.11, h7)
-  against the $75 charge was valid⟦.⟧  →  5 chargers were unjustified⟪.⟫ Representative  (0.20, h7)
-  way out of low-paying part-time jobs⟦.⟧  →  liberty” to the military⟪.⟫⏎⏎  (0.18, h7)
-  as well as most of those being built⟦.⟧  →  s money back into local economies⟪.⟫ So  (0.12, h7)
-  lithotripsy before endoscopic removal⟦.⟧  →   thin, rod-like optical device⟪.⟫ The  (0.12, h7)

#### L3 kv1 c189 (head h6) — work 0.019, rate 0.625 | cos(k, init)=0.24, cos(q, init)=0.21, cos(k, q)=-0.23

**Lens reads (trained; init in parentheses):**

- `key S`: amaha · .plist · ’T · /AFP · NASDAQ · DOCTYPE ·  POLITICO · :The  *(init: 本法 · ève · opedia · ael · 有下列情形之一的)*
- `key S_z`: 'name · =sum · Ljava ·  chicago · amacare · amaha · Chess · maxcdn  *(init: 本法 · 营业执照 · ève · 中国政府 · opedia)*
- `key R`:  that ·  thats · ‘s · 's · atively ·  flo · Compet · 气和  *(init: —or · —even ·  fro · isha · 任何东西)*
- `key R_z`: Compet ·  thats ·  flo · (scene ·  THAT · Ком · .What ·  plaatsen  *(init:  Carolyn ·  fro ·  any · isha · 先进的技术)*
- `query S`:   · \n · - · . ·  " · " · 1 · s  *(init: 本法 · .gov ·  commonly · adians ·  laws)*
- `query S_z`: " ·   · s · - ·  " · ` · . · ability  *(init: adians · 本法 · ienda · 规定了 · 政部)*
- `query R`:  \n\n · ... · $ · . · \x0c · vs ·  nes ·  vs  *(init: ports · 一词 · ienda ·  laws ·  especial)*
- `query R_z`:  nes · $ · _hdl ·  Certific ·  Connect ·  zil · _FEED ·  lateral  *(init: 经济 · ienda ·  Glen ·  Stall ·  What)*

**Top keys:**

-  are the previous. They aren't tough to do⟪,⟫ and no
-  gas tank on your car leaked, would you shr⟪ug⟫ your shoulders
-  Lopez went for less money. Even using Chin-l⟪ung⟫ Hu would
- . Your neighborhood's ageing hippies must be more⟪ ath⟫letically
-  the motivation of the girls is immense.”⏎⏎L⟪ior⟫a M
-  most of the time, because they taste better,⟪ are⟫ healthier,
-  you get to the other side. You can’t⟪ stay⟫ balanced up
-  hopefully will be the last time. I got my⟪ right⟫ hand fractured

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  what is keeps you there on the wire⟦,⟧  →   In this analogy, activity is⟪ what⟫ is  (0.25, h6)
- . Instead of asking themselves "what happened⟦",⟧  →   all but successful. Instead of⟪ asking⟫ themselves  (0.56, h6)
-  leaked, would you shrug your shoulders⟦ and⟧  →   car leaked, would you shr⟪ug⟫ your  (0.73, h6)
-  previous. They aren't tough to do⟦,⟧  →   previous. They aren't tough⟪ to⟫ do  (0.30, h6)
-  dangers of this “democratic socialism”⟦ are⟧  →   political life. Certainly the dangers⟪ of⟫ this  (0.80, h6)
-  be more athletically-inclined⟦ than⟧  →  's ageing hippies must be⟪ more⟫ ath  (0.22, h6)

#### L3 kv1 c107 (head h5) — work 0.016, rate 0.592 | cos(k, init)=0.17, cos(q, init)=0.35, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar ·  Ramadhan · auta ·  handjob · IDL ·  scrimmage · umba · ,',  *(init: ashi · icin · 渣 · ISC · locker)*
- `key S_z`:  pornstar ·  Lumia ·  Hornets ·  chipset ·  MotoGP ·  shemale · /nginx ·  hany  *(init: icin · ashi ·  NOTICE ·  Navidad · 沙子)*
- `key R`: ically · 花式 ·  and ·  yet · -type · -related · /high ·  mainly  *(init: ilmington · iano · ande · otto · ыв)*
- `key R_z`: _h · _x ·  sortie · -out ·  bunny · -worthy · /high · _r  *(init: 公认的 ·  immature ·  holiday · ilmington ·  quotation)*
- `query S`:   · “ ·  " · 功 · s · 「 · \n · /  *(init: ESO · ACL · esen · shit · 克雷)*
- `query S_z`: 战斗 · 功 · erture · ת · 贵 · 「 ·  " · “  *(init: ACL · _ENTRIES · entrada · 衡阳 · ESO)*
- `query R`: 的直接 ·  analysis · 时期的 · 掷 · 最主要的 · arding · /Main · ard  *(init: 道的 · 新生的 · auc · 道上 · 治理)*
- `query R_z`:  analysis · 的直接 ·  intervention · 时期的 · 最主要的 · widget · 掷 ·  Junior  *(init: 新生的 · 道的 · 凝胶 · 也没 ·  COMPLETE)*

**Top keys:**

-  with their friends.⏎⏎"It's kind of like⟪ Pandora⟫, but
-  is, it was a long time coming -- his⟪ racism⟫ was an
-  could keep the desktop clear. The INSEKT⟪ bureau⟫ +WORK
-  Formation is in the restriction of the latter to horizontal⟪ bedding⟫ planes only
- .3% of the population though most stones are⟪ asympt⟫omatic.
-  limited accuracy and resolving power of conventional methods such as⟪ pul⟫sed-field
-  you to do it. They're tough. With⟪ permitting⟫ and approvals
-  can accomplish what you are describing. I'm the⟪ cof⟫ounder of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  with MPS III usually live into adolescence or⟦ early⟧  →   with MPS III usually live into⟪ adolescence⟫ or  (0.90, h5)
-  and he saw these as being economics,⟦ social⟧  →   and he saw these as being⟪ economics⟫,  (0.60, h5)
- We all know about Manny Ramirez's field⟦ing⟧  →   last year yet was not offered⟪ arbitration⟫.  (0.20, h5)
-  latter to horizontal bedding planes only, without⟦ vertical⟧  →   the restriction of the latter to⟪ horizontal⟫ bedding  (0.60, h5)
-  answer to these challenges of cultural distance and⟦ academic⟧  →   simple answer to these challenges of⟪ cultural⟫ distance  (0.68, h5)
-  balance the transits to your Moon and⟦ Venus⟧  →   balance the transits to your⟪ Moon⟫ and  (0.42, h5)

#### L3 kv1 c89 (head h6) — work 0.014, rate 0.477 | cos(k, init)=0.32, cos(q, init)=0.62, cos(k, q)=+0.21

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar · 黄埔 · 卡路里 · 特级 · 拟 · 统一 · 字号 ·  handjob  *(init: 红尘 · enticator ·  pornstar · earable · 中国大陆)*
- `key S_z`: 剪纸 · 诸葛亮 · 卡路里 · 单车 · Vectorizer · 圣母 · 八戒 · 黄埔  *(init:  adipiscing · 红尘 ·  Capcom · 我的世界 · Scaler)*
- `key R`:  aka · 簡稱 · /ms · ung · 即到 · plier · 除 · amor  *(init: IOS · 员的 · urator · hq · hap)*
- `key R_z`: /ms · 灭 · 簡稱 ·  aka · /Card · educt · actal · _regex  *(init: IOS · urator · 飞天 ·  volumes ·  gum)*
- `query S`:   · “ · 示范 · reator · 甸 · bilt · otal · 箭  *(init: “ · sson · pson · 限量 · 演示)*
- `query S_z`: reator · iscopal · 示范 ·  Carm · inned · icester · Level · 跟随  *(init: 集成 ·  Servers · 限量 ·  Premium · 新款)*
- `query R`: Config · Vers · jes · PLIER · 或多 · bah · 提要 ·  compact  *(init: fication · connected · 你很 · Pad · ,…)*
- `query R_z`: Config · Vers · PLIER ·  nearing ·  compact ·  MEL · Mir · Kar  *(init: Config ·  Connected · connected ·  Connect · 你很)*

**Top keys:**

-  Torres-Spelliscy is the Leroy High⟪baugh⟫ Sr.
-  women⏎⏎Judah Ari Gross is The Times of⟪ Israel⟫'s military
-  there have been some better tie-ins: X-W⟪ing⟫, Spart
- , but it's like one big, ongoing Out⟪lander⟫ movie or
-  reach an accomodation with the poor little Wa⟪Po⟫ in order
- ? Why not a veganism, not unlike liberation⟪ theology⟫, that
-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
- . The Dodgers rank dead last in MLB in U⟪ZR⟫ and U

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . I introduced a Chekhov's⟦ gun⟧  →   introduced a Chekhov's⟪ gun⟫ just  (0.49, h6)
-  it Source. [make sure you select⟦ IM⟧  →   the sample workflow for Mozilla Thunder⟪bird⟫ and  (0.29, h6)
-  They have been dubbed “the natural Cl⟦omid⟧  →   been dubbed “the natural Cl⟪omid⟫,”  (0.63, h6)
-  it's like one big, ongoing Out⟦lander⟧  →   like one big, ongoing Out⟪lander⟫ movie  (0.65, h6)
-  Do you look to develop a high frequency⟦ trading⟧  →   look to develop a high frequency⟪ trading⟫ model  (0.85, h6)
-  Soldier (one of Rupert Brooke s Five⟦ War⟧  →  The Soldier (one of Rupert⟪ Brooke⟫ s  (0.60, h6)

### L7 kv0

#### L7 kv0 c116 (head h1) — work 0.043, rate 0.465 | cos(k, init)=0.39, cos(q, init)=0.64, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar · 返回顶部 · amah · ZEN · 陀 · acha · odore · ynos  *(init: 白水 ·  Robbins · 滾 · NST · 愣住了)*
- `key S_z`: odore · 返回顶部 · :... ·  République ·  '\\'' · 推拿 ·  Svenska · 碳化  *(init: 愣住了 · 白水 · 水冷 ·  Robbins ·  Canucks)*
- `key R`: _x · epend ·  paralle ·  coul ·  ahead · ettes · -style · /sub  *(init: mara · 和普通 · NOT ·  reconsider · 是经)*
- `key R_z`: _x ·  rainbow · _r · _q ·  Jana · 碾压 ·  impugn · 黄沙  *(init: NOT · 和普通 ·  reconsider · mara · \\f)*
- `query S`:   ·  " ·  pornstar · “ · 慰 ·  `" · theless ·  “  *(init: 慰 ·  pornstar · opathy ·  `" ·  creampie)*
- `query S_z`: theless · 慰 · 所谓的 ·  "** · ٰ · 同居 · wargs · 待  *(init: 返还 · -olds ·  baseman ·  antidepress · appropriate)*
- `query R`: chim ·  ____ ·  ______ · ________ ·  Production ·  production · ____ ·  ________  *(init: viron · 由其 · -gnu ·  accommod · ken)*
- `query R_z`:  Production · \tbar · ________ ·  ______ ·  production · Production · VIII · chim  *(init: viron · -gnu · --------- · calar · 榜首)*

**Top keys:**

-  (MPS III), also known as Sanfil⟪ippo⟫ syndrome,
-  different. ⏎⏎We hear a lot of Chicken⟪ Little⟫ talk about
- . The Dodgers rank dead last in MLB in U⟪ZR⟫ and U
-  and insanity amongst men. I introduced a Chekh⟪ov⟫'s gun
-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  board. They achieve this by grabbing one of the⟪ dice⟫ from the
-  Ad rank is calculated using:⏎⏎  • Your⟪ bid⟫ amount.
- 5% of the males I see.⏎⏎Title⟪ IX⟫ happened between

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  MLB in UZR and UZR/⟦1⟧  →   dead last in MLB in U⟪ZR⟫ and  (0.54, h2)
-  with the Civil Rights Act of 1⟦9⟧  →   males I see.⏎⏎Title⟪ IX⟫ happened  (0.81, h1)
-  sample⏎⏎The general process for creating a⟦ sample⟧  →  ⟪Sample⟫ Selector  (0.59, h1)
-  is living together at Fraser's Ridge.⟦ Jamie⟧  →   like one big, ongoing Out⟪lander⟫ movie  (0.48, h1)
-  disease caused by a lack of Vitamin B⟦3⟧  →   and paralysis.⏎⏎Pell⟪agra⟫:  (0.83, h1)
-  speech at work (unless it's Section⟦ ⟧  →  ⟪Skip⟫ to  (0.28, h1)

#### L7 kv0 c61 (head h1) — work 0.014, rate 0.476 | cos(k, init)=0.31, cos(q, init)=0.46, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`: bash ·  pornstar · 慰 · wick · "\\ · .git · osomes · orgetown  *(init: .prototype · -linux · visited · 朱元璋 · permalink)*
- `key S_z`: "]] · )))) · 守法 ·  statute · ================================================================================ · ])** · "". · 脖子  *(init: ()* · visited · Listing ·  Terminal · 果汁)*
- `key R`: 派出所民警 · atti · haar · 来进行 · ulary · itsu · 这一问题 · 早睡  *(init: \n · 再做 · 再 · 尽 ·  Different)*
- `key R_z`: 来进行 · 派出所民警 · 你有什么 ·  revel ·  HARD ·  helm · Regular · hren  *(init: 的王 · 再做 · 再 · ':'' ·  frem)*
- `query S`:   · \n ·  " · “ · . · " · {" · s  *(init:  " ·   · " · heimer ·  `")*
- `query S_z`: istics · {}) · {" ·  "$ · " ·  (" · "+ ·  "  *(init: icky · /~ · 蹭 · 一脸 · 腥)*
- `query R`: omorphic · anal ·  sanit ·  themselves · lad · athi · kov · anyl  *(init: 廳 · " · chn · 颈 · itle)*
- `query R_z`:  Maz ·  sanit · 就是想 · kov · omorphic ·  villagers · I · .about  *(init: 頸 · 廳 · _prep · 颈 · vestig)*

**Top keys:**

- Gandhi, the patron saint of misogynists⟪⏎⏎⟫This article
- -Nine Medical Causes of “Schizophrenia”⟪⏎⏎⟫Excerpt
- 2,000 to take military training course⟪⏎⏎⟫With the
-  Paradox of Professionalism in Inner-City Schools⟪⏎⏎⟫Darling
-  science by showing us the inner workings of our brains⟪⏎⏎⟫The incredible
- ⏎Site Menu ▼⏎⏎Crimes Against Tourists⟪⏎⏎⟫Guide No
-  ideological state.⏎⏎Divination of Temporal Power⟪⏎⏎⟫During this
-  Types of People You Meet On The Monon.*⟪⏎⏎⟫1.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  then in forums.⏎⏎I suppose the⟦ claim⟧  →   the patron saint of misogynists⟪⏎⏎⟫This  (0.72, h1)
-  ads might not be served at all.⟦⏎⏎⟧  →   Ads Have a Low Ad Rank⟪⏎⏎⟫James  (0.62, h1)
-  against the Seattle Seahawks.⏎⏎We said⟦ that⟧  →   Leagues or Teams Public Entities⟪?⟫⏎⏎  (0.73, h1)
-  said...⏎⏎Spin of the Crank⟦ would⟧  →   You Meet On The Monon⟪.*⟫⏎⏎  (0.25, h1)
-  fisheries and farmed seafood, etc.⟦⏎⏎⟧  →   local seafood⏎⏎The Local Catch⟪:⟫ Haag  (0.14, h1)
-  our success often seems quite limited.⏎⏎⟦In⟧  →  ism in Inner-City Schools⟪⏎⏎⟫Dar  (0.32, h1)

#### L7 kv0 c93 (head h2) — work 0.012, rate 0.529 | cos(k, init)=0.04, cos(q, init)=0.33, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:   · \n · 1 ·     ·  ** · \t ·  " ·          *(init:         \n        \n        \n · \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n)*
- `key S_z`: 了解 · 才能 ·  will · \t ·     ·         · 不管 · 做  *(init: .moves ·  been ·  are · 任何保证 ·                                                                                            )*
- `key R`:  ___ ·  Lorem · Lorem ·  \\" ·  \\\\ ·   · 也不例外 ·  {@  *(init: -suite · quem · 沐浴 · 实话 · 责任和)*
- `key R_z`: .DESC · 〜 ·  Lorem · 伯 · 么 ·  ___ · Lorem · PUR  *(init: 都在 ·  undergone ·  undergoing · -cycle · 沐浴)*
- `query S`: \r\n\t\t\r\n · \t\t\t\t\r\n · \t\r\n\t\r\n · \t\t\n\t\n ·         \n        \n        \n ·         \r\n\r\n ·                     \r\n ·         \r\n        \r\n  *(init: \r\n\t\t\r\n · \t\r\n\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · ,)*
- `query S_z`: \tcnt · \tobj · \t\t\t\t\r\n · \tfp · \tcl · \tloc · \t\r\n\t\r\n · \r\n\t\t\r\n  *(init:  i · ett ·  in ·  e · ،)*
- `query R`: arith · ‑ · 化发展 · setDefault · ialect · 发展与 · Opts · /Edit  *(init: auty · 客 · yor · CRET ·  getApp)*
- `query R_z`: Opts · 化发展 · 初学者 · 啦 · 遵 · Wal · -initialized ·  elegant  *(init: auty ·  Galerie · 客 · 树 ·  getApp)*

**Top keys:**

- ⏎⏎Gracen's 4th Birthday!⏎⏎⟪On⟫ April 
- . But what i would like to know is..........⟪can⟫ i connect
-  timber paired with relatively cheap labor costs. Guillermo has⟪ been⟫ producing high
- inklers of MS EXP PSY Residences We⟪ are⟫ nearly of
- 000 to take military training course⏎⏎With⟪ the⟫ enthusiastic support
-  had been subjected to the roboticization process. Now⟪ ⟫10
- 5th – September 14th, I⟪ was⟫ charged $
- on.*⏎⏎1. Captain Trips (there⟪'s⟫ at least

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  (all of their organs remain intact in⟦ a⟧  →   internal structure (all of their⟪ organs⟫ remain  (0.18, h1)
-  like an anomaly in our otherwise hot and⟦ humid⟧  →  00 AM⏎⏎Winter in⟪ Mumbai⟫ is  (0.60, h1)
- improve this question⏎⏎9 Answers ⟦9⟧  →  prove this question⏎⏎9 Answers⟪ ⟫9  (0.43, h2)
-  with the rest being in the parot⟦id⟧  →  %) are found in the sub⟪mand⟫ib  (0.13, h1)
- , he ultimately poisons the hero with⟦ a⟧  →   a battle, he ultimately po⟪isons⟫ the  (0.59, h1)
-  A. R. Radcliff-B⟦rown⟧  →   Cultural Evolution To Functionalism Several⟪ anthrop⟫ological  (0.17, h1)

#### L7 kv0 c161 (head h0) — work 0.012, rate 0.527 | cos(k, init)=0.22, cos(q, init)=0.15, cos(k, q)=+0.19

**Lens reads (trained; init in parentheses):**

- `key S`: 的樣子 · ewiz · 版下载 · (WebDriver · 让广大 · .opendaylight · (resultado · maxcdn  *(init: \r\n\t\t\r\n · :The · …the · \t\t\t\t\r\n ·         \r\n\r\n)*
- `key S_z`: 的樣子 ·  REUTERS · (parameter · 參選 · ,'% · =\'"+ · 議會 · (WebDriver  *(init: ‚ · :The · .Where · }& · Ž)*
- `key R`:  afterward · rome · -wise ·  evidently · perhaps · annya · ../../../ · abilia  *(init: :</ · 美中 · ernals · emo ·  oo)*
- `key R_z`: 油和 ·  evidently · Thai ·  helpt · 在上面 · .</ ·  Yoshi ·  Kont  *(init:  oo · Delete · ernals · FromString ·  Delete)*
- `query S`:  pornstar · theless ·   · ablish · “ ·  " · 感十足 ·  `"  *(init:  relent · ・・・・ ·  […] · …the · \r\n\t\t\r\n)*
- `query S_z`: theless ·  Raider · 感十足 · ^) · neath · 精美的 ·  Cloth · weed  *(init: xaa · 然后再 · 睹 · [...] · 那可)*
- `query R`:  necessary · levant ·  essential · -covered · 在此期间 ·  actually · ю · umped  *(init: 和高 · 负 · 擦 · osten · elta)*
- `query R_z`:  advertis ·  as · -covered ·  essential ·  necessary · 在此期间 ·  while ·  Assist  *(init: 和高 ·  remorse · 负 · Reviewer · 高)*

**Top keys:**

-  moving within soft to soupy sediment as they extracted⟪ nutrients⟫.⏎⏎
-  groups that are doing damage to mixed-gender service⟪,⟫ and that
-  memberships in associations, and those who participated in scientific⟪ meetings⟫/semin
-  extra so that their children can take instruction in enriched⟪ classes⟫ like “
-  14 and the date of the data block⟪,⟫ September 
-  Zaw Min, 27, said not enough⟪ aid⟫ was reaching
- akes inside your home. Pick all-climate type⟪ paint⟫ to stop
-  - but deep beneath the tranquil surface burns longing for⟪ blood⟫, barbar

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  dribbles during stormy climate. Paint⟦s⟧  →   during stormy climate. Paint⟪s⟫ dry  (0.42, h0)
-  their scientific knowledge, participate in scientific meetings⟦/se⟧  →   participated in scientific meetings/semin⟪ars⟫,  (0.60, h2)
-  molds moving within soft to soupy sediment⟦ as⟧  →   within soft to soupy sediment⟪ as⟫ they  (0.57, h0)
-  funds for a stadium nor favorable tax treatment⟦ for⟧  →   a stadium nor favorable tax treatment⟪ for⟫ the  (0.43, h0)
-  landing page is to navigate, what information⟦ it⟧  →   is to navigate, what information⟪ it⟫ presents  (0.58, h0)
- ire or tournament director might be passing by⟦ when⟧  →   tournament director might be passing by⟪ when⟫ the  (0.36, h0)

### L7 kv1

#### L7 kv1 c223 (head h7) — work 0.036, rate 0.468 | cos(k, init)=0.29, cos(q, init)=0.11, cos(k, q)=-0.07

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n ·                     \r\n ·  relent ·         \n        \n        \n ·         \r\n        \r\n  *(init:  tine ·                 \n\n · 楊 · ５ · ’y)*
- `key S_z`: 了你的 ·  culturally · .............. · ........... · ,… · ,... · ]* · \']."  *(init:  '', · 楊 · liy ·  :\\ ·  suits)*
- `key R`:  banh · /bus · 既 · 也像 · /ts · /fixtures · 注册会员 · /top  *(init: ighed · ypo · ahead ·  nonetheless · ”:)*
- `key R_z`: /ts · 李晓 · 注册会员 ·  banh · (utils · /fixtures · xAB · 张艺  *(init: MEM · 也可 · ighed · 也可能 · 為)*
- `query S`:   · \n ·  " · “ · sert ·  pornstar · . · (  *(init: 其二 · 生地 · 葵 · 翠 · iring)*
- `query S_z`:  " · sert ·   · 待 · 「 · bilt · “ · 禁  *(init: 成绩 · 珍品 · 平整 · 其二 · 抽屉)*
- `query R`: ( · ____ · 厮 ·  ___ · ! ·  ____ ·  _____ · _____  *(init: _____ · ois · ounce · tribute · 万起)*
- `query R_z`: ( · ____ · ! ·  ___ · (n ·  _____ · 厮 ·  ____  *(init: 人会 · 也存在 · 就会 · 她会 · 会以)*

**Top keys:**

-  the pitching staff to Frank and Jamie McCourt's⟪ divorce⟫. But
-  sample is to:⏎⏎The effect of multiple filters⟪⏎⏎⏎⏎⟫« Back
-  the institutions of the liberal state though political, not⟪ revolutionary⟫, means
-  on presidential elections, how fundraising is affected by new⟪ technologies⟫, and
-  Traitor poisons the hero, but nothing is⟪ explicit⟫, a
- 2,000 to take military training course⟪⏎⏎⟫With the
-  ×⏎⏎In technical analysis, we may use con⟪fluence⟫ of direction
- . They have obtained what other virtual entrepreneurs anxiously⟪ desire⟫: to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  amphipathic helix in B⟦rl⟧  →  ⟪•⟫ E  (0.73, h4)
- age and best time to take?⏎⏎⟦Is⟧  →  ⟪S⟫oya  (0.60, h7)
- 12:14⏎⏎1 Answer⟦ ⟧  →  ⟪Take⟫ the  (0.49, h7)
-  tool (1). First, since all⟦ living⟧  →  ⟪⏎⏎⟫Volume  (0.70, h4)
-  or “Environmental Studies.”⏎⏎Colonel⟦ Ross⟧  →  ⟪Canadian⟫ high  (0.76, h4)
- ursing,private hospital,Professional Values},⟦ url⟧  →  ⟪@⟫article  (0.51, h7)

#### L7 kv1 c66 (head h4) — work 0.017, rate 0.500 | cos(k, init)=0.27, cos(q, init)=0.20, cos(k, q)=-0.12

**Lens reads (trained; init in parentheses):**

- `key S`:   · “ ·  " · 1 ·  `" ·  pornstar · ${ · {"  *(init: ayan ·  playable · ookie · sword · 欺凌)*
- `key S_z`: CCI · ogle ·  Lowell · ¦[ · ${ · 白糖 · &amp · armo  *(init: 欺凌 · 惩戒 ·  Pony · Ideal · gang)*
- `key R`: 1 · 5 · ____ · ** · _____ · ed · preter · ^{  *(init:  nay ·  anytime · 一盘 ·  measures · antly)*
- `key R_z`: 1 ·  Gang · 5 · ^{ ·  Christopher ·  domin · _dp · _e  *(init:  anytime ·  measures ·  nay ·  Ary ·  yell)*
- `query S`:   ·  pornstar · ventus · “ · \n ·  " · ablish · bows  *(init:  pornstar ·  Ryzen ·  creampie · bacher · 痣)*
- `query S_z`: roulette · sprintf · ventus · set · 宽敞 · FUNCTION · lib · 深知  *(init: 平息 · Booking ·  drains · ISA · 多空)*
- `query R`:  havoc · 很舒服 · zion · aries · imately · 用最 ·  paramount · ListOf  *(init: ourses · etas ·  {}\\ · 花式 · 变的)*
- `query R_z`:  paramount · 很舒服 · 感到很 · 用最 · ListOf · 很开心 · 的每一 · 为进一步  *(init: Ка · ourses ·  psychology · Jake ·  Jake)*

**Top keys:**

- armed livestock. 5. Fails toha⟪ag⟫andsons
-  tax breaks, and here's why:⏎⏎Tax⟪ dollars⟫ invested in
- The incredible technology, once used to bring the fantastic⟪ beasts⟫ of Harry
-  amount of data(All subfolders) from one⟪ imap⟫ server to
- 2015⏎⏎From the time our older⟪ son⟫ was a
- ⏎⏎Few substantive changes are made to Joint Service Order⟪,⟫ but softened
-  Heat-Related Deaths to Climate Change⏎⏎The sun⟪ sets⟫ behind a
-  delivery has left the bowler's hand. In⟪ cricket⟫ this is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  or “Environmental Studies.”⏎⏎Colonel⟦ Ross⟧  →  ⟪Canadian⟫ high  (0.76, h4)
- 't find in any other place.⏎⏎⟦Following⟧  →  ⟪Pu⟫erto  (0.47, h4)
-  important of these was Functionalism. Bron⟦is⟧  →  ⟪Research⟫ paper  (0.78, h4)
-  the proteostasis failure. ⏎⏎⟦My⟧  →  ⟪•⟫ E  (0.45, h4)
-  the end of school-based athletic games.⟦ "⟧  →  ⟪Restaurant⟫ Development  (0.51, h4)
- 20c_b (1)⏎⏎⟦I⟧  →  ⟪Say⟫ it  (0.54, h4)

#### L7 kv1 c78 (head h7) — work 0.017, rate 0.363 | cos(k, init)=0.37, cos(q, init)=0.47, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`: 一概 ·         \n        \n        \n · ( ·         \n        \n ·  ( · 左脚 · 反而 ·         \n    \n  *(init:         \r\n\r\n · \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n        \r\n · \t\t\n\t\n)*
- `key S_z`: 之类 · 我只想 · 反而 · 只看 · "]} · 该怎么 · 而是一个 · 转而  *(init: 的一位 · 的一名 · ”— · 偶爾 ·  είναι)*
- `key R`: \n ·  \n ·  ________ ·  \\"" · \r\n · 傻了 ·  ______ · <¦im_end¦>  *(init: ‑ ·  "-", · ”), ·  fron · ’))*
- `key R_z`: ､ · \n \n ·  ________ ·  \n \n · \r\n ·  ______ · \n · :¦¦  *(init: 有一種 · (outfile · Activate · ','- · 在市)*
- `query S`:   · \n · - · ( ·  " · \n\n · “ · "  *(init:   · \n ·  " · “ ·  pornstar)*
- `query S_z`:  anyway ·   · ") · 即将 · " · 唯独 · - · `)  *(init:  sensation · nya · 感觉 ·  " · icorn)*
- `query R`: <¦im_end¦> · \\" ·  \\" · \r\n · \\"" · \n · ____ · :¦¦  *(init: ____ · uno ·  ____ · 安息 · icens)*
- `query R_z`: <¦im_end¦> · \t\t    · \t\t      ·  î · :¦¦ · \t\t     · \\" · \\""  *(init: ____ · uno ·  regress ·  ____ · icens)*

**Top keys:**

-  Free Speech, and Other Things People Don't Get⟪⏎⏎⟫By William
- 2,000 to take military training course⟪⏎⏎⟫With the
- 2006⏎⏎The Paradox of Professional⟪ism⟫ in Inner
- 12⏎⏎Gracen's 4th Birthday⟪!⟫⏎⏎On
-  okay : Action, activity and the chance to play⟪⏎⏎⟫56
- All subfolders) from one imap server to another⟪ ,⟫ without any
-  Durmuş, Serpil}, title = {Professional⟪ Values⟫ in Nursing
-  2006⏎⏎Twenty-Nine Medical⟪ Causes⟫ of “

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , hence the similar title.smoke⏎⏎⟦Pred⟧  →  Pred⟪ator⟫ of  (0.48, h7)
-  N T D E V E L O⟦ P⟧  →  Restaurant⟪ Development⟫ &  (0.80, h7)
-  the materials that you need.⏎⏎House⟦ Ren⟧  →  Home⟪ Ren⟫ovation  (0.80, h7)
-  to be more energetic we get to meet⟦ Julius⟧  →  Jul⟪ius⟫ Caesar  (0.75, h7)
-  the inner workings of our brains⏎⏎The⟦ incredible⟧  →  In⟪credible⟫ technology  (0.87, h7)
-  many people, every weight is gyno⟦ nipples⟧  →  Gyno⟪ nipples⟫ fat  (0.94, h7)

#### L7 kv1 c38 (head h6) — work 0.017, rate 0.423 | cos(k, init)=0.32, cos(q, init)=0.56, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar ·  handjob ·  Gundam ·  Blowjob · ynos ·  creampie ·  Kapoor ·  Skyrim  *(init:   ·  " · “ · . ·  “)*
- `key S_z`:  Berlusconi · gradable ·  Bollywood ·  hentai · 洗碗 ·  Kapoor · ahrenheit · Endian  *(init: redo ·  “ ·  " · heimer · 二世)*
- `key R`: -style · IOS · /AP · /R · hana · 大战 · _x · omatis  *(init: 's · ® · lect · -style · 式的)*
- `key R_z`: /AP · 的规则 · -style · /R · ()"> · 大战 · /St ·  rile  *(init: 's · truck · -style · ® · _more)*
- `query S`:   · \n ·  " ·  `" · “ ·  pornstar ·  ( ·  `  *(init:   ·  " · \n · “ ·  `")*
- `query S_z`: -ish ·  " ·  `" ·  "** · 古巴 ·  (` · 各种 ·  `(  *(init: 回覆 · 作成 · 废物 ·  \\` ·  Scrolls)*
- `query R`: 实践中 · -ish · 大成 · ilig · reau · 中级 · /simple · OMATIC  *(init: 版的 · 如因 · -style · yat · -ish)*
- `query R_z`: 实践中 · /l · 中级 · "( ·  NoSuch ·  Mystic · /simple ·  l  *(init: 的办法 ·  Borough · -style ·  inventive · /Main)*

**Top keys:**

- . And twice a week they would show the Flint⟪stones⟫, a
-  the only culinary creation to suffer this fate, the⟪ Caesar⟫ salad,
- , but it's like one big, ongoing Out⟪lander⟫ movie or
-  example, some of the most socially impactful disorders -⟪ Alzheimer⟫’s disease
- USTON -- Recent acquisitions between major players such as⟪ Speedway⟫, Hess
-  that I approached the adaptation of the old Atari Cent⟪ip⟫ede Game
- 5% of the males I see.⏎⏎Title⟪ IX⟫ happened between
-  in allowing use to find causes for neurological diseases like⟪ Alzheimer⟫’s,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  like the Pisco Sour and Whisky⟦ Sour⟧  →  ocktails like the Pisco⟪ Sour⟫ and  (0.83, h5)
-  socially impactful disorders - Alzheimer’s disease and⟦ Parkinson⟧  →   the most socially impactful disorders -⟪ Alzheimer⟫’s  (0.88, h4)
-  also other open source alternatives, like im⟦aps⟧  →   open source alternatives, like im⟪aps⟫ync  (0.69, h4)
-  for a candidate in a primary or a⟦ general⟧  →   goal for a candidate in a⟪ primary⟫ or  (0.83, h4)
-  between Alex Salmond and Alistair⟦ Darling⟧  →   the second debate between Alex Sal⟪mond⟫ and  (0.72, h4)
-  out lawyering him. (I thought⟦ Fitz⟧  →   Post avoided providing evidence to Patrick⟪ Fitzgerald⟫ by  (0.70, h5)

### L11 kv0

#### L11 kv0 c30 (head h1) — work 0.043, rate 0.482 | cos(k, init)=0.38, cos(q, init)=0.08, cos(k, q)=-0.03

**Lens reads (trained; init in parentheses):**

- `key S`:   · “ ·  pornstar ·  " · sert ·  `" · 「 ·  “  *(init: 阳 · 丘 · quam · yclic · amic)*
- `key S_z`: _scroll · uffled · _${ · urt · utters · 退出 · anoi · heimer  *(init: nico · 阳 · 蜜桃 · ピ · yam)*
- `key R`: ‑ · ____ ·  ____ ·  \\( ·  _____ ·  ___ ·  ** · \\(  *(init: 或与 · rels · ‑ · 扬的 · ding)*
- `key R_z`: ____ ·  \\( · ‑ ·  ____ · \\( · さ ·  _____ · 插花  *(init: -P · 扬的 · .p · 八卦 · /P)*
- `query S`: 火烧 ·   · \n ·  pornstar · “ ·  " · :// · .  *(init: VIC · iac · iap · yip · 琦)*
- `query S_z`: 火烧 · active · )=" · :// · -looking · apple · ocations · aray  *(init:  Pik · VIC · iap · yip · pic)*
- `query R`: uds · 勇气和 ·  too · drs ·      \n\n ·  Moderator · े ·  kaz  *(init: ictured · uations · 一动 · uating · ropolitan)*
- `query R_z`: 勇气和 · uds · 实在是太 · drs · ADDING ·  Moderator ·  too · !"  *(init: uations · uating · 一动 · ropolitan · uator)*

**Top keys:**

-  Date: 18.01.2⟪0⟫18
- . When Uranus strikes you know it! In⟪ astrology⟫ Uranus
- iberation Veganism September 3, 2⟪0⟫10
-  the pitching staff to Frank and Jamie McCourt's⟪ divorce⟫. But
- _b (1)⏎⏎I will find a way⟪⏎⟫To get
-  on presidential elections, how fundraising is affected by new⟪ technologies⟫, and
-  than many others⏎⏎Severely Obese Male⟪⏎⏎⏎⟫The USA
-  males.⏎⏎deca cycle results boldenone⟪⏎⏎⟫An End

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Medical Sciences}, issn = {2⟦4⟧  →  ⟪@⟫article  (0.94, h1)
-  any emanations from either amendment.⏎⏎⏎⟦top⟧  →  ⟪Wa⟫Po  (0.74, h1)
- , I will recommend using PEAR's⟦ Net⟧  →  ⟪Take⟫ the  (0.87, h1)
- 979 Pages⏎Status : Available⟦ For⟧  →  ⟪Read⟫ The  (0.92, h1)
-  drill bit quickly, so I had to⟦ back⟧  →  ⟪Simple⟫ Adjustable  (0.79, h1)
- ed Policing⏎⏎Powerd by University⟦ at⟧  →  ⟪2⟫0  (0.93, h1)

#### L11 kv0 c42 (head h1) — work 0.039, rate 0.473 | cos(k, init)=0.39, cos(q, init)=0.36, cos(k, q)=-0.08

**Lens reads (trained; init in parentheses):**

- `key S`:   · \n ·  ( · \n\n ·  " · “ · . · （  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n · ('<?)*
- `key S_z`: ivet · oras · 推 · <think> · _system · 推行 · assistant · Intro  *(init: _cm · (cm · _CM · Um ·  UF)*
- `key R`:  specifier · führ ·  ____ ·  rail · 区 · さ ·  plas · ‑  *(init: 区 · 门上 · 满怀 · 貌 · 地上)*
- `key R_z`: führ ·  specifier · 区 · ucas ·  plas · lée · itoris · \tX  *(init: 门上 · 結婚 · 织物 · /tcp ·  מ)*
- `query S`:  pornstar · ventus · sert · ablish ·  creampie · 感十足 · .exports ·  salope  *(init: 物语 ·  pornstar · uzu · avery · orum)*
- `query S_z`: 筋骨 ·  pornstar · ventus · 粉底 · 乳头 · 首映 · 感十足 · ustom  *(init: 全书 · 工作 · 外汇 ·  TOUR · 虎)*
- `query R`: egy ·  paradox · ________ · \\xe · _depend · 其 ·  based · ibat  *(init: rch · 'd · meric · patibility · port)*
- `query R_z`: ________ · _depend ·  paradox · \\xe · 其 · 叶 · ournaments ·  delle  *(init: patibility · 'd · intera · EVENT · meric)*

**Top keys:**

-  Date: 18.01.2⟪0⟫18
- iberation Veganism September 3, 2⟪0⟫10
-  Parsons • Updated Feb 4th, 2⟪0⟫21
- q. on April 29, 2⟪0⟫14
- !⏎⏎⏎Saturday, November 8, 2⟪0⟫14
-  Tourists⏎⏎Guide No.26 (2⟪0⟫04
-  female soldier's face before an exercise in 2⟪0⟫11
- Darling-Hammond and Youngs (2⟪0⟫02

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- on, amantadine, anti⟦-v⟧  →  ⟪Thursday⟫,  (0.91, h1)
- ), a slightly enlarged liver (mild⟦ hepat⟧  →  ⟪m⟫uc  (0.82, h1)
-  proteins, chaperone-mediated folding,⟦ post⟧  →  ⟪•⟫ E  (0.92, h1)
- Shake some Action – Flamin’⟦ Gro⟧  →  ⟪Say⟫ it  (0.91, h1)
-  few attics will stop runaway⟦ climate⟧  →  ⟪Some⟫ provincial  (0.88, h1)
-  issues impact democracy. Ciara Torres-S⟦pell⟧  →  ⟪With⟫ the  (0.95, h1)

#### L11 kv0 c98 (head h1) — work 0.028, rate 0.512 | cos(k, init)=0.28, cos(q, init)=0.16, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  POLITICO · ?... · amaha · :The ·  ohio · 'https · REFERENCES · (WebDriver  *(init: \r\n\t\t\r\n ·  neighb · 版下载 · ].' ·  nfl)*
- `key S_z`: ?... · >'+ · ="\'+ · 產品的 · REFERENCES · Probability · 'https ·  ohio  *(init: 給你 · 讲解了 ·  :\\ ·  dici ·  Sinh)*
- `key R`: ellers ·  nemlig · (one · stable · ités ·  versus · wik · 层的  *(init: \n\n · rather · enthe ·  \n\n ·  actually)*
- `key R_z`: 结核病 · 当了 ·  frantic ·  TRACK · (load ·  begon · (one · (the  *(init: \n\n · 维多利亚 ·  actually · Vic · actually)*
- `query S`:  pornstar ·   ·  `" · opathy · 感十足 · \n · ventus · .  *(init: hh · rh · NSS · éch · rb)*
- `query S_z`: opathy · asures · 感十足 · ^) · fulness · STITUTE ·  "{ · INGTON  *(init:  Nx · Hz · unsch · hh · HZ)*
- `query R`: TM · 不時 · 大会堂 · 过神 · LS · _n · alha ·  interr  *(init: (es · rd · rb · how · ám)*
- `query R_z`: 大会堂 · TM ·  yummy · _n · 不時 · LS · W · _e  *(init: rd · rb · hh · (es · "h)*

**Top keys:**

-  marked the holes with a pen.⏎⏎Black hole⟪⏎⏎⟫When it
- . Goldschmidt (1996):⟪ ⟫51
-  below.⏎⏎  • Soya Isoflav⟪ones⟫ and Vit
-  great, otherwise it looks comical - and II⟪4⟫ is no
- rics.⏎⏎Most bioturbating soft-bodied⟪ animals⟫ tend to
-  ago, I was lucky to meet a very talented⟪ animator⟫, called
-  hold power wisely. Whishaw signs in this⟪ production⟫, his
- . The researchers sourced data from 732⟪ locations⟫ in 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . Barnouw (1963⟦):⟧  →   (1996):⟪ ⟫5  (0.62, h2)
- ¦improve this answer⏎⏎As vp⟦eters⟧  →  ⟪Take⟫ the  (0.66, h2)
- -related metrics. Sadly, this tends to⟦ happen⟧  →   record the needed health-related metrics⟪.⟫ Sadly  (0.53, h3)
- ⏎⏎Posted by⏎⏎Nicholas Hyt⟦ner⟧  →  ⟪Jul⟫ius  (0.87, h1)
-  professional values, but this finding was statistically⟦ insignificant⟧  →  , but this finding was statistically⟪ insignificant⟫ (  (0.49, h3)
-  whose remnant core exceeds the Oppen⟦heimer⟧  →  ⟪Saturday⟫,  (0.84, h1)

#### L11 kv0 c10 (head h3) — work 0.018, rate 0.472 | cos(k, init)=0.14, cos(q, init)=0.31, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`:   · \n · \n\n · - · ( ·  ( · 2 · 1  *(init:         \r\n\r\n · \r\n\t\t\r\n · \t\r\n\t\r\n · \t\t\t\t\r\n ·         \r\n        \r\n)*
- `key S_z`: \t   ·     · 的一部分 · \t    · 并 · \t  · 都将 · \t\n  *(init: iu ·  vamp · \tstatic · FW ·  Eu)*
- `key R`:   ·  \\" · \\" · avel · 意思 · ﬁ ·  „ · 说说  *(init: ursor ·  Ramsey · bella · apar · 日文)*
- `key R_z`: ﬁ · 和 ·   · ￣ · 〖 ·  „ · ramework · ................................................................  *(init: ursor · 日文 · 台股 ·  Ramsey · ROKE)*
- `query S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n · \t\t\n\t\n ·         \r\n        \r\n ·         \n        \n        \n ·                     \r\n  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n · \t\t\n\t\n)*
- `query S_z`: \t\t\t\t\r\n · (resultado · \tfp · \tprev · \tref · \t\t\t\r\n · \r\n\t\t\r\n · \tcnt  *(init: \tvertex · \tvalid · \t\t        · 欢迎您的 · \t\t\r\n)*
- `query R`: 不完 · 脱 ·   · 生 · 言 · 多得 · 未有 · ear  *(init: 活 · 时分 · 叫醒 · 老少 · 时被)*
- `query R_z`:  maxLength · 不完 · 生 · 脱 · iid · 伴侣 · 写得 · 未有  *(init: 叫醒 · 时被 · 时分 · Surname · 下有)*

**Top keys:**

-  and avoid accumulating damaged proteins. This condition, known⟪ as⟫ proteost
-  Online⏎⏎⏎⏎Title : The Fiery Cross⏎Author⟪ :⟫⏎Rating
- 009⏎⏎Pin It⏎⏎FRFI ⟪2⟫11
-  to earn the trust of my readers. My analysis⟪ is⟫ that they
-  G N • F A L L 2 ⟪0⟫ 1
- . R. (2007). Es⟪cher⟫ichia
- 12, which covers the billing period of August⟪ ⟫15
-  my tumblr page:⏎⏎Please follow me there!⟪⏎⏎⟫Also,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  schedule and score board that showcase local high⟦ school⟧  →   score board that showcase local high⟪ school⟫ teams  (0.81, h3)
- Find a Lawyer⏎⏎More Options⏎⏎Donald⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.95, h3)
-  similarity relationships is challenging because of the limited⟦ accuracy⟧  →   is challenging because of the limited⟪ accuracy⟫ and  (0.68, h3)
-  a lot about Grampy's military⟦ honors⟧  →   about Grampy's military⟪ honors⟫,  (0.88, h3)
-  a unicellular organism, it is a⟦ well⟧  →  ematical modeling. Although budding⟪ yeast⟫ is  (0.21, h3)
-  were under the influence of a Uranus⟦ transit⟧  →   the influence of a Uranus⟪ transit⟫.  (0.84, h3)

### L11 kv1

#### L11 kv1 c117 (head h5) — work 0.037, rate 0.473 | cos(k, init)=0.42, cos(q, init)=0.24, cos(k, q)=-0.16

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar · ventus ·  creampie ·  Blowjob · 本命 · 明知 ·  Gundam ·  backpage  *(init:         \r\n\r\n · \t\t\t\t\r\n · \r\n\t\t\r\n · …the · \t\r\n\t\r\n)*
- `key S_z`: ✅ ·  Snapdragon · 眼眶 · Instagram ·  Netanyahu · 益生菌 · 倒地 ·  filmmaker  *(init:  ‘’ ·  scraped ·  horses ·  tum ·  broken)*
- `key R`: 具体来说 · 造物 · pute · ‑ · ____ · *** · 辰 · 实在  *(init: 9 · 行 · ère · 行文 · IEL)*
- `key R_z`:  Kara · 造物 · 这样一个 · *** ·  nutris · enticate · ED · 辰  *(init: 9 ·  Ouv · IEL · 7 · (node)*
- `query S`:  pornstar · ventus · 桃李 · sert ·  creampie · ablish · enticator · avanaugh  *(init: “ ·  pornstar ·  " ·   · ington)*
- `query S_z`:  pornstar · 桃李 · otyping · earable ·  Gundam · ottenham · -sizing · icipants  *(init: !-- · acon · 腹 · istro · aceous)*
- `query R`: 换新 · Common · 就送 · FIT ·  anthrop · stal · zion ·  underst  *(init:  ordinal · oref · 可实现 · etermin · 勤奋)*
- `query R_z`: 换新 · Common · 就送 · FIT · .Clear · _Load · 了好几 · pciones  *(init: 可实现 ·  corte · oref · 可以实现 · Cpp)*

**Top keys:**

-  I've read your body might react slightly better taking⟪ them⟫ in the
- iberation Veganism September 3, 2⟪0⟫10
-  Date: 18.01.2⟪0⟫18
- q. on April 29, 2⟪0⟫14
-  Parsons • Updated Feb 4th, 2⟪0⟫21
-  increases in crime and tourism; major economic crimes (⟪e⟫.g.,
-  hold on power while brazenly turning cyclone⟪ relief⟫ efforts into
-  than many others⏎⏎Severely Obese Male⟪⏎⏎⏎⟫The USA

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Convenience Stores)⏎⏎Jim Fisher⏎⏎HO⟦UST⟧  →  ⟪What⟫ Are  (0.68, h5)
-  are a sudden surprise to find out you⟦ are⟧  →  ⟪Have⟫ you  (0.57, h4)
-  means (true to his Jain philosophy of⟦ inward⟧  →  ⟪Thursday⟫,  (0.60, h5)
- .⏎⏎The first is that the price⟦ of⟧  →  ⟪USA⟫ spends  (0.47, h5)
-  and off guard—and sometimes careless—while⟦ on⟧  →  ⟪2⟫0  (0.55, h5)
- ostasis⏎⏎Each cell must keep⟦ millions⟧  →  ⟪•⟫ E  (0.48, h5)

#### L11 kv1 c199 (head h4) — work 0.027, rate 0.459 | cos(k, init)=0.34, cos(q, init)=0.68, cos(k, q)=-0.00

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar ·  Blowjob ·  creampie ·  salope ·  gangbang ·  handjob ·  backpage · 同居  *(init:  Saudis · 原因就是 · 台大 · ～～ · (XML)*
- `key S_z`:  Huckabee · oriasis · 翻攝 ·  hentai · 全明星 ·  Bbw ·  XHTML ·  xnxx  *(init: 请登录 · 儲存 · 升级到 · _xml · 台大)*
- `key R`: chaft · NotAllowed · 什么的 · /example · 这样的话 · entication ·  (" · /sub  *(init: 距 · anner · 作为一个 · 又称 · ál)*
- `key R_z`: /x · /C · NotAllowed · /Q · entication · 天价 ·  Syariah · /X  *(init: _store · (distance · xde · 又称 ·  unacceptable)*
- `query S`:   ·  " · \n ·  pornstar · . · ventus · hood · "  *(init:   ·  pornstar ·  " · “ ·  `")*
- `query S_z`:  usually ·  feels ·  feel ·  feeling ·  grounds ·  sensation · .setup ·  ></  *(init:  spells · 美国的 · 小时候 · abetes · 业务)*
- `query R`: ** · 保证 · known · 这样的一个 · bra ·  dece ·  prick ·  Platz  *(init: {' · 典禮 · ** · pv · opies)*
- `query R_z`: 这样的一个 ·  gigantic · 保证 ·  Platz · 起草 ·  jumper ·  prick · .sn  *(init: 典禮 · 合同的 ·  pv ·  nv · 保证)*

**Top keys:**

- 6⏎⏎Twenty-Nine Medical Causes of “Sch⟪izophren⟫ia”
-  this answer, but agree don't forward all R⟪DP⟫ traffic from
- , but it's like one big, ongoing Out⟪lander⟫ movie or
-  (MPS III), also known as Sanfil⟪ippo⟫ syndrome,
- A 35-minute, single movement, ch⟪oral⟫ work originally
-  of which reached 5 cm, from the Ed⟪iac⟫aran K
- ⏎⏎At the same time, the teaching population in⟪ urban⟫ public schools
-  is going to mourn Donald Sterling's departure from the⟪ NBA⟫. The

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . By default this is port 3⟦3⟧  →   agree don't forward all R⟪DP⟫ traffic  (0.63, h4)
-  for making enzymes involved in the breakdown of⟦ large⟧  →  muc⟪opol⟫ys  (0.17, h7)
- 1 It is the United States’ second⟦ largest⟧  →   Crimes Against Tourists⏎⏎⏎Tour⟪ism⟫ is  (0.85, h4)
- ecomastia is a benign hyperplasia⟦ of⟧  →   inverted⏎⏎types of gynecom⟪astia⟫ breast  (0.69, h7)
-  with the Civil Rights Act of 1⟦9⟧  →   males I see.⏎⏎Title⟪ IX⟫ happened  (0.68, h4)
-  Soya Isoflavones are derived⟦ from⟧  →  S⟪oya⟫ Iso  (0.32, h7)

#### L11 kv1 c73 (head h6) — work 0.016, rate 0.450 | cos(k, init)=0.18, cos(q, init)=0.50, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`: 版下载 · 向记者 · (WebDriver · 繼續閱讀 · ewiz · ('<? · …the · (resultado  *(init: ventus · 潭 · quil ·  quadri · Quran)*
- `key S_z`: (resultado · ,'% · ('<? · 版下载 · (WebDriver · ("(% ·  neighb · <<"\\  *(init: massage · ْق · 去寻找 · 走走 · Paste)*
- `key R`: 呼吸道感染 ·  PRESID · ../../../ · werking ·  convin · .mx ·  SharedModule · /comments  *(init:  Hoe · 足足 · zh · efs · ity)*
- `key R_z`: 呼吸道感染 ·  PRESID · ../../../ · /comments · 结核病 · 盘的 ·  SharedModule · (details  *(init:  Hoe · zh · 足足 ·  Defin · “It)*
- `query S`:   ·  pornstar ·  " · “ · \n ·  `" · ventus · sert  *(init:   · \n ·  " · . ·  pornstar)*
- `query S_z`: ^) ·  pornstar · wargs · bilt · 感十足 · ventus · --) ·  `"  *(init: ocrisy · 懿 · 疏 · ]") · 分享到)*
- `query R`: 给我一个 ·  notwithstanding ·  isn · óm ·  Jud · 年全国 ·  consent · ema  *(init: ↓↓ · 分析及 ·  anecd ·  AMA ·  analysis)*
- `query R_z`:  Jud ·  isn · .my · +'_ · ={' · _perf ·  bargaining · 年全国  *(init: 视频中 · 分析及 ·  TECH ·  note · 科技创新)*

**Top keys:**

-  owe their “liberty” to the military.⟪⏎⏎⟫Since the
-  deeper to find the real problems affecting the Dodgers.⟪⏎⏎⟫While it
-  a way that was interpretable,” said Moses.⟪⏎⏎⟫The researchers
-  what I call the action/activity conundrum.⟪⏎⏎⏎⟫1.
-  and put it right in front of the users."⟪⏎⏎⟫Martell
-  too little past data does not give accurate prediction.⟪⏎⏎⟫(1
-  dissemination of highly similar but nonidentical clones.⟪⏎⏎⟫Gupt
-  enabling scientist to explore the brain in three dimensions.⟪⏎⏎⟫PIC BY

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  this answer⏎I upvoted this⟦ answer⟧  →   allow RDC connections locally.⟪⏎⏎⟫share  (0.23, h4)
-  at the center of our Milky Way.⟦⏎⏎⟧  →   center of our Milky Way.⟪⏎⏎⟫St  (0.30, h6)
-  frequency.⏎⏎share¦improve this⟦ answer⟧  →   start with the following points:⟪⏎⏎⟫   (0.29, h4)
-  arrangements for the materials that you need.⟦⏎⏎⟧  →   the materials that you need.⟪⏎⏎⟫House  (0.45, h6)
-  that was interpretable,” said Moses.⟦⏎⏎⟧  →   interpretable,” said Moses.⟪⏎⏎⟫The  (0.41, h6)
-  you have to get approvals from.⏎⏎⟦Q⟧  →   you're coming from?⏎⏎⟪A⟫:  (0.16, h5)

#### L11 kv1 c247 (head h5) — work 0.013, rate 0.412 | cos(k, init)=0.31, cos(q, init)=0.63, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`:   · \n · \n\n · . ·  " · - · ( · “  *(init:         \r\n\r\n · \r\n\t\t\r\n · \x1f · 和部分 · ，)*
- `key S_z`:  Yet ·   \n\n · ## · \n\n\n\n\n\n\n\n · \n  \n · anks · \n\n\n · \n\t\n  *(init: "]} · \\"] · Finally · \t\t\t\t\t\t\t\t · "No)*
- `key R`: 什么意思 ·  ___ · amente ·  alist ·  ____ · (_) ·  _____ · vem  *(init:  ___ ·  _____ · \n\n\n\n\n\n\n ·  ____ · \n\n\n\n\n\n\n\n\n\n\n)*
- `key R_z`: 产品经理 · (_) · (nr ·  alist · (style · 詞 · normal · horn  *(init:  Ankara ·  ___ ·  _____ ·  ____ ·  ________)*
- `query S`:   ·  pornstar · “ ·  " · sert · 慰 · .edu ·  `"  *(init:   ·  " ·  pornstar · “ · sert)*
- `query S_z`: 去吧 · 慰 · 供养 · 福音 · -aware · weed · _${ · .edu  *(init: 去吧 · 育儿 · 血症 · .edu · edly)*
- `query R`: jian · ^{- · 吃亏 · iset · (- · edu · ilet · missive  *(init: []" · ishly · 第十二章 · uche · 圆满结束)*
- `query R_z`: 吃亏 · ^{- · (- · iset · 冰冷 · 'A · *(- ·  welcome  *(init: 第十二章 ·  sev ·  rej · 副校长 · 圆满结束)*

**Top keys:**

- ⏎Site Menu ▼⏎⏎Crimes Against Tourists⟪⏎⏎⟫Guide No
-  Paradox of Professionalism in Inner-City Schools⟪⏎⏎⟫Darling
- Gandhi, the patron saint of misogynists⟪⏎⏎⟫This article
- , hence the similar title.smoke⏎⏎Predator⟪ of⟫ Flame⏎⏎
-  Types of People You Meet On The Monon.*⟪⏎⏎⟫1.
- 2,000 to take military training course⟪⏎⏎⟫With the
- 007⏎⏎⏎Escherichia coli Cluster⟪ Evaluation⟫⏎⏎C
-  okay : Action, activity and the chance to play⟪⏎⏎⟫56

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  crank. I'll be back tomorrow.⟦⏎⏎⟧  →  Monday, July 18⟪⏎⏎⟫The  (0.56, h7)
-  but our success often seems quite limited.⟦⏎⏎⟧  →  ism in Inner-City Schools⟪⏎⏎⟫Dar  (0.36, h7)
-  at the center of our Milky Way.⟦⏎⏎⟧  →  011⏎⏎Black Hole⟪⏎⏎⟫A  (0.37, h7)
- ors of both freedom and productivity.⏎⏎⟦What⟧  →  The State that Justifies⟪⏎⏎⏎⏎⟫State  (0.59, h7)
-  in mind that I approached the adaptation of⟦ the⟧  →  Centipede⟪ –⟫ Review  (0.36, h4)
-  of any emanations from either amendment.⟦⏎⏎⏎⟧  →   Stand for Cowardice!!⟪⏎⏎⟫Saturday  (0.27, h7)

### L15 kv0

#### L15 kv0 c134 (head h0) — work 0.060, rate 0.438 | cos(k, init)=0.22, cos(q, init)=0.30, cos(k, q)=+0.00

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar ·  creampie ·  Blowjob ·  handjob · ventus · avanaugh · 火烧 · loomberg  *(init: :The · , ·  〈 · \r\n\t\t\r\n · \ttp)*
- `key S_z`: lename · Laughs · 控股有限公司 · 派出所民警 · 主任医师 ·  POLITICO ·  INCIDENT ·  PIXEL  *(init: dde ·  gaya ·  SCH ·  cname · ρυ)*
- `key R`: etas · orry · 压 · 舞曲 · 壓 · ekar ·  phe · führ  *(init: 龄 · olar · icken ·  vez · .archive)*
- `key R_z`:  Angels ·  phe ·  evapor · (pa · orry · 压 · 壓 · 书面  *(init: .archive · 在一次 · 贝壳 · 香菜 · 雾)*
- `query S`:  pornstar · ventus ·  " ·  `" · “ ·   · enticator · ablish  *(init:  pornstar · angelog · ventus · permalink · intosh)*
- `query S_z`:  pornstar · .scss ·  Gundam · ottenham · outube ·  scrimmage ·  playable ·  AMOLED  *(init: 许诺 ·  dissatisfaction · olicited · 答复 · intosh)*
- `query R`: 繞 · ALK · etically · hing · ork · utral · ιν · .Feature  *(init: adro · enan · hets · INET · 聚居)*
- `query R_z`: 繞 · ALK · .Feature · 绕 · stinian ·  subsets ·  dbo · _feature  *(init: 聚居 · Portrait · adro · 该校 · πος)*

**Top keys:**

-  Parsons • Updated Feb 4th, 2⟪0⟫21
-  bill on September 18th, 2⟪0⟫12
- iberation Veganism September 3, 2⟪0⟫10
-  service, so I can't really comment on the⟪ security⟫ aspect of
-  Date: 18.01.2⟪0⟫18
-  doesn't quite fit with the PHP part as migrating⟪ emails⟫ from one
-  I've read your body might react slightly better taking⟪ them⟫ in the
-  been atrocious. The Dodgers rank dead last in⟪ MLB⟫ in U

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .⏎⏎Zionist Union MK Mer⟦av⟧  →  ⟪Female⟫ politicians  (0.78, h0)
-  a heavyweight star whose remnant core exceeds⟦ the⟧  →  ⟪Saturday⟫,  (0.73, h0)
- ⏎    Thormøhlens gate⟦ ⟧  →  ⟪•⟫ E  (0.82, h0)
-  = {Hospital Practices and Research}, volume⟦ =⟧  →  ⟪@⟫article  (0.95, h0)
-  slipping (1 in 6,5⟦0⟧  →  ⟪Written⟫ by  (0.69, h0)
-  longest in Colombia at 3,5⟦0⟧  →  ⟪Col⟫omb  (0.62, h0)

#### L15 kv0 c140 (head h0) — work 0.027, rate 0.433 | cos(k, init)=0.43, cos(q, init)=0.73, cos(k, q)=-0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar ·  Blowjob ·  handjob ·  creampie ·  salope ·  gangbang ·  backpage ·  Busty  *(init: avicon · 魔兽世界 ·  Breitbart ·  Manafort · 匿名用户)*
- `key S_z`: 紅葉 · 离岸 ·  Huckabee ·  hentai ·  xnxx · 自殺 ·  Shiite · 中央纪委  *(init: avicon ·  UNICODE · 刮痧 · 魔幻 · 手机号码)*
- `key R`: chaft · 定点 · ersive · 什么的 · -style ·  millet · leigh · uers  *(init: 症 · .conf · 个点 · 症的 · \n\t\t\t\t\n)*
- `key R_z`:  millet · ersive · 定点 · /C · -style · 衫 · /count · /AP  *(init: .conf · 个点 · 症 · 正方形 · 为了给)*
- `query S`:   ·  " · . · \n · “ · s · " · ://  *(init:   ·  " · “ · . ·  pornstar)*
- `query S_z`: :// · 实践 · umba · fully ·  " · eyer ·  \n  \n · //  *(init:  famed · :// · .cmd · .deb · CMD)*
- `query R`: va · 开玩笑 · antar · 传的 · 双子 · 知道他 · 知道的 · :&  *(init: va · 传的 · ^ · :& · 狀)*
- `query R_z`: 开玩笑 · va ·  fibonacci · AS · 知道的 · 喜马拉雅 · 传的 · 知道他  *(init: va · 传的 · 这个故事 · 宜家 ·  fibonacci)*

**Top keys:**

- , but it's like one big, ongoing Out⟪lander⟫ movie or
-  pulsed-field gel electrophoresis (PF⟪GE⟫) analysis
-  accepted⏎⏎Your best option would be set up a⟪ VPN⟫ back to
-  of different activities like translation of new proteins, ch⟪aper⟫one-mediated
-  is pleased to announce the launch of their Ind⟪ieg⟫ogo project
- ular gland duct with the rest being in the par⟪ot⟫id duct
-  (2012) discovered dense biot⟪urbation⟫ fabrics,
- 6⏎⏎Twenty-Nine Medical Causes of “Sch⟪izophren⟫ia”

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , small footprint⏎⏎The box for Cent⟦ip⟧  →  Cent⟪ip⟫ede  (0.38, h1)
- .⏎⏎  • Soya Isofl⟦av⟧  →  Soya Isofl⟪av⟫ones  (0.39, h1)
-  than is reliably provided by single-enzyme⟦ PF⟧  →   electrophoresis (PF⟪GE⟫)  (0.49, h1)
-  Melissa ♥ Dog Lover ♥ Martin⏎   ⟦ ⟧  →   Fiery Cross by Diana Gab⟪ald⟫on  (0.89, h1)
-  to announce the launch of their Ind⟦ieg⟧  →   the launch of their Ind⟪ieg⟫ogo  (0.76, h1)
-  of large sugar molecules called glycosamin⟦og⟧  →   sugar molecules called glycosamin⟪og⟫ly  (0.43, h1)

#### L15 kv0 c153 (head h0) — work 0.018, rate 0.494 | cos(k, init)=0.17, cos(q, init)=0.17, cos(k, q)=-0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar ·  Blowjob ·  creampie ·  handjob ·  gangbang · ventus ·  Gundam ·  backpage  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n · ('<? · (resultado ·  relent)*
- `key S_z`: .plist ·  hentai ·  glaciers ·  QUEUE ·  psycopg ·  Psychiatry · 發票 · amaha  *(init: (pkt · _PATCH · 腑 ·  Riding ·  Schild)*
- `key R`: IfNeeded · 里没有 · dump · unte · ie · ia · ие · oon  *(init: avel · rito · visible · nection · ces)*
- `key R_z`: dump ·  Vater · IfNeeded · 你还可以 · 继续在 · 惩处 ·  shedding ·  г  *(init: Visibility · visibility · visible ·  weekday · nection)*
- `query S`: “ ·   ·  pornstar ·  " · .gov · ventus · .exports · .edu  *(init: 桃 ·  `" · “ ·  [` · 天安门)*
- `query S_z`: )=" · .exports · .gov · blink · roulette · bilt · lopen · 感十足  *(init: 桃 · 米粉 · 猕猴桃 · ":[" · 谷物)*
- `query R`: urier · 道口 · 鸾 · 油水 · uh · 導入 · – · 发展改革委  *(init: áng · igna · 发布时间 ·  annivers · 为非)*
- `query R_z`: 導入 · 道口 · _DX ·  Made · urier · 油水 ·  Simpl · 发展改革委  *(init: 副驾驶 · 和其他 ·  annivers ·  apost ·  muk)*

**Top keys:**

-  and thinking about taking over the counter items to boost⟪ fertility⟫.⏎⏎
-  not intend to argue against the existence of Ediac⟪aran⟫ triplob
- AP account) Once done you will have a complete⟪ clone⟫ of your
- , or soccer, you may be wondering how rampant⟪ cheating⟫ is possible
- ⏎According to this piece the Washington Post avoided providing⟪ evidence⟫ to Patrick
-  service, so I can't really comment on the⟪ security⟫ aspect of
- 1⏎⏎You should never start out asking how much⟪ data⟫ you should
-  North India will laugh at our idea of what feels⟪ cold⟫, but

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  about taking over the counter items to boost⟦ fertility⟧  →   over the counter items to boost⟪ fertility⟫.  (0.80, h1)
-  ⏎⏎We hear a lot of Chicken⟦ Little⟧  →  We hear a lot of Chicken⟪ Little⟫ talk  (0.95, h1)
-  all come to love? The only teen⟦y⟧  →   to love? The only teen⟪y⟫,  (0.71, h0)
-  a thick creamy soup to celebrate Winter⏎⏎⟦Soup⟧  →   a thick creamy soup to celebrate⟪ Winter⟫⏎⏎  (0.17, h0)
-  lost the habit, he'd still hold⟦ my⟧  →   He liked us all to hold⟪ hands⟫ during  (0.61, h1)
-  S. cerevisiae. eL⟦IFE⟧  →  ⟪•⟫ E  (0.37, h0)

#### L15 kv0 c21 (head h2) — work 0.011, rate 0.517 | cos(k, init)=0.37, cos(q, init)=0.26, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:   · \n · \n\n ·  and · 4 · - · 2 · 3  *(init: \x06 ·  whilst ·  d · ront ·  so)*
- `key S_z`: 出其 ·  speci ·  και · _fold ·         \n    \n · \t\t\t\r\n ·  и · \tse  *(init: ront ·  ward · Gal ·  dra ·  dab)*
- `key R`:   · ..\\ ·  - · 个头 · 二是 · 和讯 · 刺激 · 」「  *(init: yme · rive · 担 · ight · 子里)*
- `key R_z`: 烹饪 ·  yg · 和讯 · 上架 ·  frm ·  oe ·  lyr · HOOK  *(init: DECLARE ·  XY · 伟人 · rive · 疏忽)*
- `query S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n · \t\t\n\t\n ·                     \r\n ·         \n        \n        \n ·         \r\n        \r\n  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n ·  sophistic ·         \r\n\r\n · \t\r\n\t\r\n)*
- `query S_z`: \t\t\t\t\r\n · \r\n\t\t\r\n · \tfp ·                     \r\n · \t\r\n\t\r\n · \t\n\t\t\n · \t\t\t\r\n ·         \r\n\r\n  *(init: 訂房 · Agen · EMPLATE · 俄羅斯 · .FIELD)*
- `query R`: 成功 · mediate ·  cita · 群 · issons · 成功率 ·  \u200b\u200b · 诚  *(init:  Formula · peg · 自大 · rier ·  .$)*
- `query R_z`: 成功 · 成功率 ·  cita · 巧妙 · 提问 ·  Dent · 原子 ·  Atom  *(init:  Formula · 自大 ·  calidad ·  Hag ·  .$)*

**Top keys:**

- )⏎    2019-0⟪4⟫-1
-  R. (2007). Escher⟪ich⟫ia coli
-  A U R A N T D E V E⟪ L⟫ O P
-  of large sugar molecules called glycosaminogly⟪c⟫ans (
-  the coeval upper Aim Formation of the southern Siber⟪ian⟫ Platform as
-  Empty star⏎1.2 out of 5⟪,⟫ based on
-  not shown. The data provider, along with the⟪ principal⟫ investigator,
- http://www.jhpr.ir/article_9⟪2⟫59

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and score board that showcase local high school⟦ teams⟧  →   board that showcase local high school⟪ teams⟫.  (0.42, h2)
-  to was something from the other book or⟦ vise⟧  →   something from the other book or⟪ vise⟫ versa  (0.85, h1)
-  results are relevant for a wider research⟦ community⟧  →   our results are relevant⟪ for⟫ a  (0.33, h2)
-  evaluated a sample of 97 nurses⟦ working⟧  →   A Specific Example of a Private⟪ Hospital⟫},  (0.26, h2)
-  issues regarding molecular profiling as an epidemiologic⟦ tool⟧  →  ⟪⏎⏎⟫Volume  (0.13, h2)
-  centers of a type of information that you⟦ simply⟧  →   a type of information that you⟪ simply⟫ can  (0.34, h2)

### L15 kv1

#### L15 kv1 c251 (head h5) — work 0.117, rate 0.449 | cos(k, init)=-0.00, cos(q, init)=0.32, cos(k, q)=-0.03

**Lens reads (trained; init in parentheses):**

- `key S`: :... · RIC · ,< · ([\\ · ULE · ?< · {' · aires  *(init:  creampie ·  bootstrap ·  gangbang ·  Trafford ·  MODIFY)*
- `key S_z`:  DAM · (filePath · .............. · ,< ·  cámara · ILA · RIC · :¦¦  *(init: 战舰 ·  Oliveira · umidity · 广度 ·  Darwin)*
- `key R`: 心地 · 刻 · 什么的 · udas · さ · 阻 · atab ·  الد  *(init: ).\\ · ..\\ · [list · vas ·  [\\)*
- `key R_z`: 丹麦 · 心地 · 大专 · LE · DMA · .dep ·  الد ·  dah  *(init: ).\\ · 大约 · [list · _cover ·  bezier)*
- `query S`:  pornstar ·   ·  " · ventus ·  `" · “ · .edu · 感十足  *(init:   ·  " ·  pornstar · \n · “)*
- `query S_z`: 感十足 ·  pornstar · ^) · %D · ventus · blink · .scss · FLAGS  *(init: _${ ·  skillet · 作成 ·  "," · ruk)*
- `query R`: .um · OMIC · uron · 性以及 · itu · \xa0\xa0\xa0 · idd · 所受  *(init: ‑ · ____ · ippy ·  \\" · 标准的)*
- `query R_z`: .um · OMIC · 所受 · 会和 · _que ·  hoor ·  circum ·  moon  *(init: ____ ·  french · ________ · 标准的 · 但由于)*

**Top keys:**

-  currency union with the rest of the UK (r⟪UK⟫).⏎⏎
-  Seven Types of People You Meet On The Monon⟪.*⟫⏎⏎1
-  our property and attending the managerial information about your formatting⟪ cover⟫ letter y
-  we don’t have the luxury of being single-issue⟪⏎⏎⟫Liber
- ? Would soy balance me out?⏎no reactions⟪⏎⏎⟫comments (
- 2,000 to take military training course⟪⏎⏎⟫With the
-  than many others⏎⏎Severely Obese Male⟪⏎⏎⏎⟫The USA
- 1 4 Each location features a schedule and score⟪ board⟫ that showcase

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Gaojiashania by Zhur⟦av⟧  →  ⟪Recently⟫,  (0.95, h5)
-  Durmuş, Serpil}, title =⟦ {⟧  →  ⟪@⟫article  (0.94, h5)
- ), and directly or indirectly supporting 2⟦0⟧  →  ⟪2⟫0  (0.90, h5)
-  [ES] and Karla Marie Ost⟦ol⟧  →  ⟪Pu⟫erto  (0.90, h5)
-  and Twisted Sister’s We’re Not⟦ G⟧  →  ⟪Jul⟫ius  (0.92, h5)
- 44 23⏎  •⟦ Visitor⟧  →  ⟪•⟫ E  (0.93, h5)

#### L15 kv1 c208 (head h4) — work 0.039, rate 0.543 | cos(k, init)=0.09, cos(q, init)=0.28, cos(k, q)=-0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar · “ · sert ·  `" ·   · ventus · .${ · lest  *(init:  Jared · Agen · _letters · 鳖 · 科學)*
- `key S_z`: iones · atest · .${ · _${ · lite · kite · OOM · $(  *(init: .robot · _registered · _letters · IDENT · 科學)*
- `key R`:  ___ · ____ · ‑ ·  ____ · 前者 · ggi · 察 ·  ______  *(init: 就差 ·  $($ · nts · NT · 纯属)*
- `key R_z`: ____ ·  ___ ·  ____ · 察 ·  ______ · -purpose · URLConnection · ‑  *(init: NT · 学术交流 ·  Mandarin · 纯属 · 就差)*
- `query S`:  pornstar ·  " ·   · “ · ventus ·  `" · awning · .gov  *(init:  pornstar · ventus · 爆棚 · enticator · opathy)*
- `query S_z`: TITLE · awning · INGTON · fulness · emap · %E · 反弹 ·  Thrones  *(init: 原位 · 上位 · -transparent ·  caveat · aryana)*
- `query R`: ysi ·  clam · ил · -worthy · [` · Lik ·  hob · 兰卡  *(init:  courtesy · 情有 · 未然 · ocrat · 好事)*
- `query R_z`: ysi ·  clam · _ITEMS ·  files · .arc · ил · [` · -worthy  *(init: user · User · Calibri · (va ·  courtesy)*

**Top keys:**

-  a website to advise you when best to take si⟪ and⟫ what dosage
-  Seven Types of People You Meet On The Monon⟪.*⟫⏎⏎1
-  Let me explain:⏎⏎One of my protagonist closest⟪ friend⟫ is a
-  the desktop clear. The INSEKT bureau +⟪WORK⟫ from B
-  favorite book to movie adaptation?⏎If I Stay⟪.⟫ I enjoyed
-  will find a way⏎To get to you some⟪ day⟫.⏎
- iberation Veganism September 3, 2⟪0⟫10
-  is..........can i connect to another Server through the⟪ internet⟫? If

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎I've talked a lot about Gr⟦amp⟧  →  ⟪Wednesday⟫,  (0.81, h5)
-  governments and communities.1 It is the⟦ United⟧  →  ⟪2⟫0  (0.83, h4)
-  it Source. [make sure you select⟦ IM⟧  →  ⟪Take⟫ the  (0.73, h4)
-  Values}, url = {http://www⟦.j⟧  →  ⟪@⟫article  (0.78, h4)
-  520.⏎⏎To the⟦ Editor⟧  →  ⟪⏎⏎⟫Volume  (0.70, h4)
- 2011. (Ori Sh⟦if⟧  →  ⟪Female⟫ politicians  (0.86, h4)

#### L15 kv1 c192 (head h6) — work 0.012, rate 0.458 | cos(k, init)=0.23, cos(q, init)=0.58, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n ·         \r\n\r\n · \t\t\n\t\n · \t\t\t\t\r\n · 外型 · \t\r\n\t\r\n ·         \r\n        \r\n · (Server  *(init:  pornstar ·  `" · 好吃的 · 护法 · 招待)*
- `key S_z`: (Server · _Block · \tcont · (Seq · \r\n\t\t\r\n · \tcurr · \t\t\t\t\r\n · 外型  *(init: 一圈 · 离不开 ·  bytes · 黄的 · 先把)*
- `key R`: ebra · /St · aissez ·  thereof · 为了更好的 · feit · 怎么看 ·  façade  *(init:  $" ·  Mills ·  Harden · axter · 大为)*
- `key R_z`: ebra · 为了更好的 · aissez ·  Fortress · 守法 ·  ignited · /S · _extract  *(init:  Mills ·  Harden · 大为 ·  paying ·  exchanging)*
- `query S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\t\n\t\n · \t\r\n\t\r\n ·                     \r\n ·         \r\n        \r\n ·         \n        \n        \n  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n ·                     \r\n)*
- `query S_z`: \t\t\t\t\r\n · \r\n\t\t\r\n · \t\t\t\r\n · \tfp · \twin · \tpc ·         \r\n\r\n · \t\n\t\t\n  *(init: (core ·  Essa ·  Ark ·  Ge · (choice)*
- `query R`: umen · 欠 · 完 · 文 · 流 · nee · 如果可以 · 」「  *(init: 」「 · 也可以是 · 」、「 · istle · 不言)*
- `query R_z`: 如果可以 · 完 · umen · 信仰 · 淹 · 文集 · 欠 · ustria  *(init: 也可以是 ·  framework · 」「 · 或者是 · 也可以选择)*

**Top keys:**

-  was developing in Britain; the theory of Culture and⟪ Personality⟫ was being
- Mutations in the GNS, HGSN⟪AT⟫, N
-  Canadian Army.”⏎⏎Currently the “Reserve Co⟪-op⟫ Program”
-  to mean the ability to run its own domestic and⟪ foreign⟫ policy while
- .2% were surgery, obstetrics, and⟪ cardiovascular⟫ surgery nurses
-  Otero's El Naufragio de las Pal⟪abras⟫ [ES
-  the lyrics changed to “We’re Not Gonna⟪ Brexit⟫”. The
-  by researchers from the London School of Hygiene &⟪ Tropical⟫ Medicine and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- -stimulating hormone) followed by LH⟦ (⟧  →  imulating hormone) followed by⟪ LH⟫ (  (0.85, h5)
- ⏎⏎Some common manifestations of ดูดวง วัน⟦เดือน⟧  →   common manifestations of ดูดวง วัน⟪เดือน⟫ปี  (0.96, h4)
- /CATERS NEWS: The Prefront⟦al⟧  →  ERS NEWS: The Prefront⟪al⟫ Cortex  (0.46, h5)
-  – three naval, and two each for⟦ the⟧  →   of seven military bases – three⟪ naval⟫,  (0.85, h4)
- actal [ES] are forums for discussion⟦,⟧  →  actal [ES] are forums⟪ for⟫ discussion  (0.56, h6)
-  researchers from the London School of Hygiene⟦ &⟧  →   from the London School of Hy⟪giene⟫ &  (0.92, h4)

#### L15 kv1 c191 (head h4) — work 0.010, rate 0.591 | cos(k, init)=0.10, cos(q, init)=0.45, cos(k, q)=-0.08

**Lens reads (trained; init in parentheses):**

- `key S`: …the · 版下载 · (resultado · :The · ('<? · \r\n\t\t\r\n · 向记者 · ,'%  *(init: graph · Graph · 厄 · zd · illa)*
- `key S_z`: (resultado · ,'% · =\'"+ · …the · ('<? · .Modified · .Validation ·  plu  *(init: graph · Graph ·  karena · Feat · 概率)*
- `key R`:  gladly · -over · ?, · 拭目以待 · (work · uito ·  lợi · atively  *(init: ress · 政 · oubted ·  sands · 瑞)*
- `key R_z`: (work · (""), · (messages · ->{$ ·  προ ·  lợi · .segment ·  pending  *(init:  Erg · 瑞 ·  sands · ress · >Please)*
- `query S`:   · \n ·  " · “ · . · 1 · s · \n\n  *(init:   · / · hle · adh · iswa)*
- `query S_z`:   · “ ·  ": · {$ ·  " · .); ·  "; · /  *(init: ود · qh · <head · 硬碟 ·  -=)*
- `query R`: 芒 · 随后的 · 仅此 ·  expans · 与之 ·  thereafter ·  elsewhere · avo  *(init: urm · yam ·  sadly · armo ·  populated)*
- `query R_z`: 随后的 · 芒 · _Static · 与之 ·  expans · _UNITS ·  Became ·  ensuite  *(init: 权威的 ·  populated ·  pathological · Tracking · 活跃的)*

**Top keys:**

- ⏎⏎share¦improve this answer⏎Backtesting⟪ and⟫ BackC
- ⏎⏎share¦improve this answer⏎⏎Both your⟪ outbound⟫ firewall/router
-  to do it in PHP, maybe because you have⟪ hundreds⟫ of email
-  sides. Width variations along the body of a trace⟪-making⟫ individual do
-  determined. gyno nipples fat inverted Aggravated⟪:⟫ Legs and
-  Seahawks.⏎⏎We said that the argument was made⟪,⟫ but it
-  programs into teaching positions. But the barriers facing older⟪ students⟫ of color
-  see why an explanation would "feel forced". Your⟪,⟫ presumably beta

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  actions taken by a character did not follow⟦ from⟧  →  , readers, felt that the⟪ actions⟫ taken  (0.65, h4)
-  the vague shape of a human fading in⟦ and⟧  →   vague shape of a human fading⟪ in⟫ and  (0.90, h4)
-  post party, and everyone knew the start⟦ and⟧  →   party, and everyone knew the⟪ start⟫ and  (0.96, h4)
-  this answer⏎⏎Both your outbound firewall/router⟦ and⟧  →  prove this answer⏎⏎Both your⟪ outbound⟫ firewall  (0.62, h7)
- .⏎⏎The gnome player is bouncing back⟦ and⟧  →  ⏎⏎The gnome player is bouncing⟪ back⟫ and  (0.84, h4)
-  different types of MPS III have similar signs⟦ and⟧  →   types of MPS III have similar⟪ signs⟫ and  (0.99, h4)

### L19 kv0

#### L19 kv0 c138 (head h1) — work 0.023, rate 0.507 | cos(k, init)=0.27, cos(q, init)=0.48, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  lingam ·  strapon ·  levitra ·  handjob ·  Levitra · 王大 ·  Blowjob · ewiz  *(init: 沃 ·  Gio · ASF · àng · 窦)*
- `key S_z`: 'name · [element ·  bombers ·  Learned · 县委书记 · +self ·  rune ·  QGraphics  *(init: 讀 · /browse · 的是什么 · raph · àng)*
- `key R`: ütz · ewa · м · 对白 · 或未 · ieren · zione · —all  *(init: ->{$ · 命的 · .': · ”? · vp)*
- `key R_z`: ütz · (show · 当成 · :white · 大而 ·  Ibrahim · =head · 对于这个  *(init: .getNode · (posts · vp ·  Nordic · .':)*
- `query S`:   ·  " · “ ·  `" · \n · . · s · {"  *(init:   ·  " · “ · . · \n)*
- `query S_z`:  `" ·  "; ·  ": ·  "^ · )=" · "f · "+ · 特点是  *(init: -known · ington · lden · lest · .launch)*
- `query R`: ollywood · izabeth · 新农 · .tc · 则将 · 料的 · kirche · 等地  *(init: ague · 使用该 ·  legend · (blank · 一气)*
- `query R_z`: .tc · +'. ·  cinema · ｃ ·  lethal · 新农 · 则将 · 灵芝  *(init: 是美国 · 为我 · ague · 大约是 · ...')*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
-  okay : Action, activity and the chance to play⟪⏎⏎⟫56
- 11 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
- yspyt Formation of the northern Siberian Platform⟪.⟫ The age
-  science by showing us the inner workings of our brains⟪⏎⏎⟫The incredible
-  November 1st 2015.⟪⏎⏎⟫All posts
- ⏎⏎Never go through cash for pointless supplies that you⟪ donor⟫ actually requires

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 2⏎never heard of the term "⟦back⟧  →  ⏎Backtesting and BackC⟪asting⟫ are  (0.46, h3)
- cherichia coli Cluster Evaluation⏎⏎C⟦ite⟧  →  ⟪⏎⏎⟫Volume  (0.50, h2)
-  - is simply ridiculous.⏎⏎*Ex⟦cul⟧  →   prevented discovery of exculpat⟪ory⟫ material  (0.37, h1)
-  you up a little bit, the kind⟦ of⟧  →   during grace.⏎⏎When he⟪ hugged⟫ you  (0.37, h1)
- istic by present day standards. And past⟦ is⟧  →  . The past society was also⟪ barbar⟫ically  (0.25, h1)
-  and stockholm syndrome would probably be among the⟦ most⟧  →   host of mental illnesses may become⟪ prevalent⟫ in  (0.31, h1)

#### L19 kv0 c172 (head h3) — work 0.021, rate 0.503 | cos(k, init)=0.17, cos(q, init)=0.19, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar · ventus · sert ·  backpage ·  salope ·  creampie ·  Blowjob · 过头  *(init: 尾 ·  Back ·  back · 顶 ·  Old)*
- `key S_z`: Estado ·  Derived · .Context · 上下文 ·  GetValue · FFECT · Called · 共通  *(init:  Back ·  Head ·  Old ·  back · _head)*
- `key R`: arily ·  acar · ing · lessly · ively · و · ič · atee  *(init: arring · ache · 面的 · दी · iero)*
- `key R_z`: INY · 国会 · 按揭 ·  acar ·  fantas ·  Cathy · apsed ·  Sow  *(init: arring · Themes ·  Pharmac · _phy · 到一个)*
- `query S`:   ·  pornstar ·  " · “ · \n · . · opathy · ventus  *(init:  pornstar · ventus · theless · 慰 · loomberg)*
- `query S_z`: ^) · opathy · stered ·  Freedom · ablish ·  scrimmage · ainers · 条例  *(init: 信托 ·  FileReader · 滑稽 · 穿行 ·  krb)*
- `query R`: \xa0 · edd · estern · 透了 · gard · onian · bies · ague  *(init:  \\` · gles · rowse · fried · 寂寞)*
- `query R_z`: .Cross ·  of · 透了 · _ZONE · 真是太 · atio · \tsign ·  cmp  *(init:  boxes · 寂寞 ·  ######## · -prom ·  **********)*

**Top keys:**

- 8-10 4 year olds (plus⟪ Had⟫) for
-  reasonable goal for a candidate in a primary or a⟪ general⟫ election is
-  you would have loved that particular kind :-).⏎⏎⟪Broken⟫ Bones⏎⏎
- ate fabric was previously described from the coeval upper⟪ Aim⟫ Formation of
-  the higher your ad rank.⏎  • Your⟪ expected⟫ click-through
- khov's gun just before to showcase the moment⟪ Tra⟫itor po
-  the Dodgers are 2nd in the NL in⟪ errors⟫ committed and
-  is the attraction for you in starting new companies like⟪ Cent⟫ice?

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  in the NL in errors committed and first⟦ in⟧  →  2nd in the NL in⟪ errors⟫ committed  (0.58, h2)
-  we had ice cream cone cupcakes (thank⟦ you⟧  →   4 year olds (plus⟪ Had⟫)  (0.60, h2)
- t Formation and Gaojiashania⟦ from⟧  →   described from the coeval upper⟪ Aim⟫ Formation  (0.61, h2)
-  more about him.⏎⏎I remember the⟦ way⟧  →  I've talked a lot about⟪ Gr⟫amp  (0.60, h2)
-  school-based athletic games. "The award⟦ is⟧  →   of the Game award that's⟪ given⟫ to  (0.78, h2)
-  waterproofed, and some may have additional⟦ abilities⟧  →   their bodies controlled entirely by programming⟪ installed⟫ during  (0.64, h3)

#### L19 kv0 c89 (head h3) — work 0.018, rate 0.454 | cos(k, init)=0.51, cos(q, init)=0.93, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`: %^ · .press · openh · 床位 ·  Wallace ·  moveTo · 送 ·  Rowe  *(init:  bar ·  Bar · (vol · Bar · 鍵)*
- `key S_z`:  moveTo · 轉換 · .press · 訪問 · 床位 · DISPLAY · .piece · (split  *(init: (zone · Cut · 鍵 ·  Trace ·  recursos)*
- `key R`: edly · 和处理 · /rem · ductory · 电站 · /disc · ible · nga  *(init: edly · 江湖 · eit · mate · 或多个)*
- `key R_z`: 电站 · Jwt · ductory · 夺得 · -wing · ね · 要想 · 汇率  *(init: 江湖 · .authService · .device · 公德 ·  Yale)*
- `query S`:   ·  pornstar ·  " · “ ·  `" · ventus · \n · .  *(init:  pornstar ·   ·  " · ventus · “)*
- `query S_z`: ^) · )=" · 去吧 ·  `" · ¦" · .exports ·  "), ·  celeb  *(init: 访 · 护法 · FLAGS · 聘 · 帳)*
- `query R`: 睫 · agement · 堂的 · 屆 · 堂 · burn · 枝花 · 运会  *(init: .att ·  circum · 枝花 · 屆 · inkin)*
- `query R_z`: 睫 · 屆 · 堂的 · burn · agement · 套房 · 运会 · .att  *(init: .att ·  circum · 枝花 · .Bar · 远比)*

**Top keys:**

-  app. Martell TV looks like a real TV⟪ guide⟫, with
-  opposite sides. Width variations along the body of a⟪ trace⟫-making individual
- -16 and only the Astros have a worse⟪ record⟫ in the
-  on it if it was a production server.)⏎⏎⟪share⟫¦im
-  is Ripon Choral Society singing two passages from⟪ Section⟫ 4
- there are numerous political groups that are doing damage to⟪ mixed⟫-gender
-  log data by pressing the auto-set button.⏎⟪Area⟫/Subject
-  hospital.⏎⏎All of this is part of a⟪ build⟫-up of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- attings cover letter ymca of⟦ formatting⟧  →   the managerial information about your formatting⟪ cover⟫ letter  (0.21, h3)
-  the project. To change the data provider⟦,⟧  →   To change the project name,⟪ contact⟫ us  (0.36, h3)
- . 43 pages.⏎Ac⟦ademic⟧  →   Compartmentalization⏎⏎Academic⟪ article⟫⏎  (0.87, h3)
-  server.)⏎⏎share¦improve this⟦ answer⟧  →  ⏎⏎Thanks in advanced!!⏎⏎⟪share⟫¦  (0.36, h3)
- .⏎⏎Sacrifices - section⟦ by⟧  →  esse. Details of the individual⟪ sections⟫ are  (0.23, h3)
- 21 Minutes ago!⏎⏎The Fi⟦ery⟧  →  Read The Fiery⟪ Cross⟫ by  (0.62, h3)

#### L19 kv0 c151 (head h0) — work 0.016, rate 0.503 | cos(k, init)=0.22, cos(q, init)=0.69, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  إِلَّا · 不准 · 不倒 · /disable ·  Compatible ·  Reliable · 不及 · 准  *(init:  mal · 指 · 兼 · 同 · 显)*
- `key S_z`:  Nearly ·  Reliable ·  Unlike ·  Respect ·  إِلَّا ·  Improved · avoid · _reverse  *(init: 的先 ·  super · 差 ·  ex ·  mal)*
- `key R`: ness · -looking · itarian · enthe · -than · ously · EMENT · 一点的  *(init: dur · ]*) · ][: · ar · ir)*
- `key R_z`: looking · enthe · ighbour · werpen · itarian · getContent · EMENT · 一点的  *(init: dur · ][: ·  yard · ]*) ·  Bro)*
- `query S`:   ·  pornstar ·  " · “ · ventus ·  `" · .edu · .  *(init:  pornstar ·  " · ventus · “ ·  `")*
- `query S_z`: 去吧 · )=" ·  "; · 什么叫 · .exports · nya · ^) · .);  *(init: rement · rious · 哈哈哈哈 · ivial ·  LIABILITY)*
- `query R`: iche · 促进会 · (conf · ".. · .ab · .cons · iland · iphery  *(init: ample · 和被 · 为非 · oh · enzhen)*
- `query R_z`: (conf · .ab · iche ·  sus · .cons · 促进会 · \tconf · 高粱  *(init:  Ben · _conf ·  Van · (conf · Ben)*

**Top keys:**

-  also proposed that there were other basic, culturally derived⟪ needs⟫ and he
-  specific case credit my account $15 for the⟪ not⟫ary fees
-  the higher your ad rank.⏎  • Your⟪ expected⟫ click-through
-  possibly be settled until the negotiations that would follow a⟪ Yes⟫ vote.
-  and the centipede of his opponent looking to⟪ remove⟫ all the
-  battle, he ultimately poisons the hero with a⟪ unique⟫ type of
- . has a technology bias. We have a technology⟪ preference⟫. We
- nant core exceeds the Oppenheimer-Volkoff⟪ limit⟫ following a

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , at what frequency.⏎⏎share¦⟦im⟧  →   suggestions?⏎⏎share¦im⟪prove⟫ this  (0.69, h0)
- 'll find more options.⏎⏎share¦⟦im⟧  →   loss.⏎⏎share¦im⟪prove⟫ this  (0.84, h0)
-  was a production server.)⏎⏎share¦⟦im⟧  →   advanced!!⏎⏎share¦im⟪prove⟫ this  (0.65, h0)
- ⏎Serine excess⏎Prolact⟦in⟧  →  Almost Unknown⏎Dopamine⟪ excess⟫⏎  (0.46, h0)
-  math industry is unclear that they will not⟦ have⟧  →   affected that they will not have⟪ enough⟫ data  (0.64, h0)
-  cardio sessions per pint of gyno nipples⟦ fat⟧  →   weight is gyno nipples fat⟪ inverted⟫ shaking  (0.47, h0)

### L19 kv1

#### L19 kv1 c104 (head h6) — work 0.027, rate 0.427 | cos(k, init)=0.22, cos(q, init)=0.45, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:   · \n ·  " · . · " · “ ·  “ · \n\n  *(init: rior · 穿刺 · igenous · ventus · ricular)*
- `key S_z`:  }; ·  "/", ·  fueled · ++; · !] ·  _) ·  :) ·  expect  *(init: rior · 荣获 · 肌肤 ·  indigenous · during)*
- `key R`: 殆 · 行之 · 蚤 · 时起 · ible · din · inken · \t\r\n\t\r\n  *(init: eger · uva · ugins · lies · andise)*
- `key R_z`: 蚤 · 时起 · 殆 · 行之 · _metadata ·  bpp · ,count · _internal  *(init: ugins ·  ie · andise · 动脉 · uva)*
- `query S`:  pornstar · ventus ·  creampie ·  " ·  salope · 感十足 · theless · “  *(init:  pornstar · ventus ·  creampie · ablish · sword)*
- `query S_z`: 感十足 ·  pornstar · paced ·  backpage ·  creampie · 热血 · awning · wargs  *(init:  apoptosis · byss · 殉 · 抗争 ·  tokenize)*
- `query R`: Int · 的东西 · int ·  int · .getInt · 也好 · 朴 · -int  *(init:  during · during ·  within · 贯穿于 ·  through)*
- `query R_z`: Int · .getInt · -int ·  int · int ·  Int · 的东西 · _Int  *(init: during ·  during · 贯穿 ·  durante ·  During)*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
-  okay : Action, activity and the chance to play⟪⏎⏎⟫56
- yspyt Formation of the northern Siberian Platform⟪.⟫ The age
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
- 11 Oct / Nov 2009⟪⏎⏎⟫Pin It
- ians who had been subjected to the roboticization process⟪.⟫ Now 
-  science by showing us the inner workings of our brains⟪⏎⏎⟫The incredible
-  topic of campaign finance is again dominating the political conversation⟪.⟫ The Social

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Portland, OR⏎⏎Center for Problem-O⟦rient⟧  →  2015 POP Conference⟪⏎⟫Oct  (0.41, h6)
-  Gracen turned 4! I have⟦ no⟧  →  , 2012⟪⏎⏎⟫Gr  (0.28, h6)
- ness⏎⏎by the late Carl C.⟦ Pfe⟧  →  , 2006⟪⏎⏎⟫Twenty  (0.25, h6)
-  black hole is a region of space from⟦ which⟧  →   August 6, 2⟪0⟫1  (0.33, h6)
-  and ideological state.⏎⏎Divination of⟦ Temp⟧  →  ⟪The⟫ State  (0.29, h6)
- central nervous system).⏎⏎People with MPS⟦ III⟧  →  accharidosis type III⟪⏎⏎⟫M  (0.32, h6)

#### L19 kv1 c173 (head h6) — work 0.019, rate 0.617 | cos(k, init)=0.28, cos(q, init)=0.49, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n ·  sophistic · 版下载 · \t\t\t\t\r\n ·         \r\n\r\n · 繼續閱讀 · ,'% · 遴  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n ·         \n        \n        \n · \t\r\n\t\r\n)*
- `key S_z`: 也很大 · 而且也 · \t\t\t\t\r\n · \tcont · \r\n\t\t\r\n · \t\t\t\t\t\r\n · 這兩 · \tmenu  *(init:  canv · (bitmap ·  oan · 和政策 ·  PAL)*
- `key R`: “ · ( · ools · arching · 、 · nesota · - · \\u  *(init:  kyn · indust · 和黄 · 和需求 · inters)*
- `key R_z`: ools ·  eiusmod · 和多 · frac · nesota ·  Bbw · .Email · ergi  *(init:  kyn ·  Nantes · 包裹 · 套餐 · 企业与)*
- `query S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n ·         \n        \n        \n · \t\t\n\t\n ·         \r\n        \r\n ·                     \r\n  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n · \t\t\n\t\n)*
- `query S_z`: \t\t\t\t\r\n · \t\r\n\t\r\n ·                     \r\n · \r\n\t\t\r\n ·         \r\n\r\n · \tcolumn · \x13 · \twin  *(init:  Sah ·  mf ·  ait ·  Dij · \tfont)*
- `query R`: 一对 ·  -*- ·  ")[ · 投射 · 有下列 · 直接或间接 · 的一对 · ICATION  *(init:  Certific · 夯 · airy · 菅 · 公司注册)*
- `query R_z`: 一对 ·  -*- · 延伸閱讀 ·  ")[ · ICATION ·  liens · 的一对 ·  PF  *(init: 针织 ·  Certific · 夯 ·  capacit · ','=',')*

**Top keys:**

-     2019-04-⟪2⟫0 
- 0), storm-related (1 in 3,⟪0⟫00
-  at⏎⏎About Martell Brothers Studios⏎Martell⟪ Brothers⟫ Studios,
-  who has access to the project. To change the⟪ data⟫ provider,
-  two missing fingers, between his forefinger and his⟪ pink⟫y.
-  his community. Each family was given just over a⟪ pound⟫ a
-  is detrimental. For example, some of the most⟪ socially⟫ impactful disorders
- CE, and Prasant Potuluri, E⟪CE⟫ PhD’

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 11⏎⏎    So far, the⟦ weakest⟧  →  1⏎⏎    So far,⟪ the⟫ weakest  (0.18, h6)
- teome dynamics and control of⟦ prote⟧  →  20 Bergen⏎⏎prote⟪ome⟫   (0.67, h6)
-  and makes a living with the profession.⟦ Objective⟧  →  9}, abstract = {Background⟪:⟫ A  (0.17, h6)
- 2 0 1 4 Each⟦ location⟧  →  Restaurant Development & Design⟪⏎⏎⟫F  (0.22, h6)
-  Second, definitive assessment of genetic similarity relationships⟦ is⟧  →   definitive assessment of genetic similarity relationships⟪ is⟫ challenging  (0.20, h6)
-  almost carefree atmosphere, but this is⟦ quickly⟧  →   the work with a light-weight⟪,⟫ almost  (0.08, h6)

#### L19 kv1 c204 (head h5) — work 0.017, rate 0.501 | cos(k, init)=0.40, cos(q, init)=0.58, cos(k, q)=-0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar · ventus ·  creampie ·  handjob ·  salope · 吸睛 · loomberg · awning  *(init: cope · 哄 · 张 ·  slick · ael)*
- `key S_z`: CANCEL · irection · INGTON · PING · ificacion · PIP · 愣了一下 · IRTUAL  *(init: 李 · 刘 · 哄 · 张 ·  slick)*
- `key R`: orry · м · idade · ivity · ity · ement · isation · aries  *(init: 一族 · quier · agg · elui · 一进)*
- `key R_z`: orry · idade ·  wrest · м · 多糖 · \tcheck · 天一 · ivity  *(init: 一族 · 一进 · agg · 姚 · economic)*
- `query S`:  pornstar ·  " · ventus · opathy ·  Gundam ·  `" ·  creampie ·  playable  *(init:  pornstar ·   ·  " · ventus ·  `")*
- `query S_z`:  sensation ·  Gundam ·  homeland ·  pornstar ·  temptation ·  baseman · ocytes ·  Corinthians  *(init:  cuffs · 水性 ·  StringIO · 酸性 ·  Gundam)*
- `query R`:  hic · 重的 · 定的 · eton · (which · 饥 ·  ― · oment  *(init: 定的 · chner · wak · wat · ysi)*
- `query R_z`:  hic · (which · 重的 · 哪怕是 · (and · 热能 · 'b ·  scn  *(init: 定的 · chner · _kv · wak ·  muz)*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
-  amount of data(All subfolders) from one⟪ imap⟫ server to
- 2009⏎⏎Expelled from its M⟪anta⟫ military base
-  currency union with the rest of the UK (r⟪UK⟫).⏎⏎
- , but it's like one big, ongoing Out⟪lander⟫ movie or
-  could not ask. In short, the agreement w⟪alled⟫ off questions
-  Hypothyroidism⏎Drug intoxications⏎F⟪olic⟫ acid/B
-  okay : Action, activity and the chance to play⟪⏎⏎⟫56

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎⏎topsecretk9 said...⏎⏎⏎⟦I⟧  →  ory authors note: Since I⟪AN⟫AL  (0.70, h5)
-  Thanks for that lovely bit about your sister⟦ in⟧  →  ' high school athletic competition in⟪ Indiana⟫ was  (0.75, h5)
-  control over your server, I will recommend⟦ using⟧  →   open source alternatives, like im⟪aps⟫ync  (0.09, h5)
-  gaping wound untouched. A strategic initiative for⟦ e⟧  →   proselytizing about e⟪-learning⟫ we  (0.87, h6)
- .⏎⏎In the ranks of Robotropolis⟦,⟧  →  ⏎⏎To put it simply,⟪ rob⟫ians  (0.56, h5)
-  this in mind that I approached the adaptation⟦ of⟧  →  Cent⟪ip⟫ede  (0.29, h5)

#### L19 kv1 c129 (head h7) — work 0.015, rate 0.478 | cos(k, init)=0.24, cos(q, init)=0.69, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar ·  Blowjob · ventus · ,', ·  doctrines · ,", ·  gangbang · 特色美食  *(init: hips · aths · iefs · SES · ensors)*
- `key S_z`:  §§ ·  terrains ·  ',', ·  IsValid ·  workplaces ·  '*', ·  legislators ·  CPUs  *(init: chemes · -fields ·  Changes · songs · iefs)*
- `key R`: atically · heets · entially · 往来 · AMPLE · 的答案 · lotte · ities  *(init: lots · hips · heets · elves · SES)*
- `key R_z`: caler · 的答案 · urdy · atically ·  Iber · 往来 · jord · hot  *(init: afety · chemes · cores · SES · hips)*
- `query S`:  pornstar · ventus · .edu ·  " · theless · “ · opathy · .gov  *(init:  " ·   ·  pornstar · “ · .)*
- `query S_z`: ventus · theless · )=" ·  pornstar · .edu · zzle · awning · BOSE  *(init:  intrusive · egative · gpio · ertificate · installer)*
- `query R`: 't · egy · thus · 'Re · 技术有限公司 ·  Leng · ictions · aphore  *(init:  cookies · 亿欧元 · 家伙 ·  berichten ·  proceedings)*
- `query R_z`: 't ·  huge · 'Re · 堪称 · then · Fans · 蔬菜和 ·  Shots  *(init:  cookies ·  rays ·  genes · 措施 ·  words)*

**Top keys:**

-  on presidential elections, how fundraising is affected by new⟪ technologies⟫, and
-  CMU legal, may specify whether a project-specific⟪ terms⟫ of use
- , culturally derived needs and he saw these as being⟪ economics⟫, social
- Tourism is an interactive relationship among tourists, local⟪ businesses⟫, and
-  are extravagant not neglecting to make reference to the⟪ supports⟫ that structure
-  gone up, along with the cost of drugs,⟪ procedures⟫ and devices
-  The junta says it wants to hand out all donated⟪ supplies⟫ on its
-  team have been able to construct and track the neuron⟪ pathways⟫ of the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- inces We are not of the computers of⟦ our⟧  →   letter ymca of our⟪ judgments⟫.  (0.87, h7)
-  & Kenneth J. Peak⏎⏎The Problem⟦ of⟧  →  ⏎Site Menu ▼⏎⏎Cr⟪imes⟫ Against  (0.85, h7)
- . Most datasets in DataShop use the⟦ same⟧  →   may specify whether a project-specific⟪ terms⟫ of  (0.59, h7)
-  You can get an exquisite rooftop out of⟦ reasonable⟧  →  Never go through cash for pointless⟪ supplies⟫ that  (0.19, h7)
-  = {Nursing,private hospital,⟦Professional⟧  →  pil}, title = {Professional⟪ Values⟫ in  (0.27, h7)
-  Paper FIN 571 Guillermo Furniture⟦ Store⟧  →   Essay⏎⏎Guillermo Furniture Store⟪ Concepts⟫ Paper  (0.78, h7)

### L23 kv0

#### L23 kv0 c136 (head h2) — work 0.015, rate 0.580 | cos(k, init)=0.23, cos(q, init)=0.21, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n · …the ·  relent · (resultado ·         \r\n\r\n · ywords · 让广大  *(init: 瑚 ·  Torrent ·  Tern · РИ ·  wik)*
- `key S_z`:  voulu · 讓她 · …the · \t\t\t\t\r\n · 有了很大的 · 有好的 · 他们还 ·  tremendously  *(init: 端倪 ·  ripe ·  Torrent · -src · 倾斜)*
- `key R`: ).</ · =""></ · "]} · ”… ·  ((' · ”; · 】, ·  ('$  *(init:  sill · lings · 仪 · /not · labs)*
- `key R_z`: "]} ·  INFORMATION · ”; · ).</ · PKG ·  Applicants · (Account ·  ('$  *(init: Authority ·  chars · HQ · 蔬菜水果 ·  sill)*
- `query S`:   · \n ·  " · “ · s ·  pornstar · . · hood  *(init: ifndef · emetery · endif · anity · const)*
- `query S_z`: well · self · though · alking ·  though · less · erness · who  *(init: 龄 · ivol · emetery · endif ·  endif)*
- `query R`:  womens · 日消息 · },{" · ** · olta · ... · rist ·  \r\n  *(init:  debacle · 对上述 · 有好 · icolo · ']==')*
- `query R_z`:  womens ·  pioneer · theorem · },{" · .es · 专项行动 · 的首选 · __["  *(init:  debacle · 纺 ·  RK · icolo · 有好)*

**Top keys:**

-  casting"...and your point being? Just glimpsing⟪ over⟫ your link
-  room flowed toward the column to be absorbed.⏎⟪There⟫ was something
-  what is going to happen with astrology transits.⟪ If⟫ your life
-  needs to allow the correct port for remote access.⟪ By⟫ default this
- You can use PHP_Imap library too but⟪ if⟫ you have
-  have to get approvals from.⏎⏎Q: So⟪ where⟫ do you
-  laser lithotripsy before endoscopic removal.⟪ Most⟫ stones can
-  interpretation of such ichnofabrics.⏎⏎Most⟪ bi⟫oturb

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  that covers different market cycles.⏎ ⟦ •⟧  →   different market cycles.⏎ ⟪ •⟫ What  (0.99, h2)
-  I loved it. ⏎8.⟦ What⟧  →   it. ⏎8.⟪ What⟫ book  (0.95, h2)
-  have to get approvals from.⏎⏎Q⟦:⟧  →   get approvals from.⏎⏎Q⟪:⟫ So  (0.97, h2)
-  recurrent upper respiratory and ear infections. People⟦ with⟧  →   respiratory and ear infections. People⟪ with⟫ MPS  (0.91, h2)
- ca. Big ten a formatting cover letter⟦ y⟧  →   Big ten a formatting cover letter⟪ y⟫m  (0.76, h2)
-  running vs. competing.⏎⏎Heath⟦:⟧  →  . competing.⏎⏎Heath⟪:⟫ It  (0.89, h2)

#### L23 kv0 c16 (head h2) — work 0.014, rate 0.455 | cos(k, init)=0.39, cos(q, init)=0.60, cos(k, q)=+0.63

**Lens reads (trained; init in parentheses):**

- `key S`:   · \n · { · . · l · ets · c · ef  *(init: \n · oret · de · anh · imes)*
- `key S_z`: rez · _nat · tl · ef · eds · cnt · aky · ng  *(init: real · imes · oret · de · per)*
- `key R`: ́ · leven · ® · ️ ·  Filho · chner · 矯正 · ackages  *(init: @hotmail · ® · 天和 · iente · utri)*
- `key R_z`: ackages · 矯正 ·  Filho ·  Andersen · leven ·  Alley ·  optimism · ́  *(init: @hotmail · 一斤 · 是自己的 · 天和 ·  seasoning)*
- `query S`: \tpp · \r\n\t\t\r\n ·  relent · \t\t\t\t\r\n ·  plu · \tcnt · \tcont · \x06  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n · \tpp)*
- `query S_z`: /rc ·  fim · (ft · \tret ·  του · _snd ·  plu · (pred  *(init: _fonts · Regs · dez · taa · fim)*
- `query R`: 等人的 · lasting · 而行 · onen · 大夫 · 等人 ·  Filho · haps  *(init: kopf · 在目 · \n \n ·  sure · sure)*
- `query R_z`: 等人的 ·  Filho · lasting · 而行 · onen · 大夫 · 等人 · 才发现  *(init: kopf · sure · Neill ·  seg ·  sure)*

**Top keys:**

-  right.⏎⏎Shake some Action – Flamin⟪’⟫ Groovies
- ⏎⏎⏎Research paper example essay prompt: From Uniline⟪al⟫ Cultural Evolution
-  gynecomastia breast growth⏎⏎Physiologic gyn⟪ecom⟫astia occurs
- , it was a dampener.⏎⏎As sque⟪am⟫ish as
-  Post avoided providing evidence to Patrick Fitzgerald by out lawy⟪ering⟫ him.
-  different activities like translation of new proteins, chaper⟪one⟫-mediated folding
-  noble gnome with his magical wand or the majestic cent⟪ip⟫ede being
-  a pathan suit that looked a little lepr⟪acha⟫unish

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  in good faith when he has kow⟦t⟧  →   faith when he has kow⟪t⟫owed  (0.99, h2)
- 037 words⏎⏎⏎From Uniline⟦al⟧  →  7 words⏎⏎⏎From Uniline⟪al⟫ Cultural  (0.90, h2)
-  opened presents. Best part? I didn⟦'t⟧  →  . Best part? I didn⟪'t⟫ have  (0.99, h2)
-  most common type of mucopolysac⟦char⟧  →   type of mucopolysac⟪char⟫id  (0.74, h2)
- ⏎⏎We agree with Rogov et al⟦.⟧  →   agree with Rogov et al⟪.⟫ regarding  (0.96, h2)
-  Post-traumatic stress disorder, obsessive compuls⟦ive⟧  →  umatic stress disorder, obsessive compuls⟪ive⟫ disorder  (0.94, h2)

#### L23 kv0 c17 (head h2) — work 0.012, rate 0.338 | cos(k, init)=0.35, cos(q, init)=0.04, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`: . · ^) · \n · ure · \n\n ·  Simpsons · (). · 曲  *(init: 泗 · . · 沐 ·  pornstar · itta)*
- `key S_z`: ιά · )'). · Receiver · insi · ^. · >(). · ;. · ^)  *(init:  Session · =. · =". ·  [. ·  filtering)*
- `key R`:  \n\n · ://" ·  strugg · äl · \t\n\t\n · ### · ==" · ←  *(init: \n · \n\n · ,:,: · ilies · ently)*
- `key R_z`: 沧桑 ·  Kä ·  Note · 愧疚 · 芯 · 不停的 ·  corrig · _plus  *(init:  However ·  In ·  This ·  The · India)*
- `query S`:   · \n ·  " · “ · 本命 · 劲 ·  `" · {$  *(init:   · \n ·  " · . ·  pornstar)*
- `query S_z`: 敞 · 许 · 进度 ·  "+ · 器和 ·  "), · 外力 ·  INTO  *(init: 游离 · ious · yar · 源性 · _modules)*
- `query R`: 之又 · ‥ ·  این · 化的 · /of · ty ·  such · ș  *(init:  etc · \':" · ș ·  and · 特有)*
- `query R_z`:  این · \thandle · 化的 · 之又 · 也从 ·  Beyond · ty · ș  *(init: 加速 · ș · wins ·  and ·  It)*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
- yspyt Formation of the northern Siberian Platform⟪.⟫ The age
-  okay : Action, activity and the chance to play⟪⏎⏎⟫56
-  providing evidence to Patrick Fitzgerald by out lawyering him⟪.⟫ (I
- ians who had been subjected to the roboticization process⟪.⟫ Now 
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
-  by new technologies, and how these issues impact democracy⟪.⟫ Ciara
- 11 Oct / Nov 2009⟪⏎⏎⟫Pin It

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  wishing to avoid problems or a return trip⟦.⟧  →   avoid problems or a return trip⟪.⟫6  (0.94, h2)
-  Pound has any responsibility to pay its share⟦.⟧  →   any responsibility to pay its share⟪.⟫⏎⏎  (0.92, h2)
-  back out a few times for each hole⟦.⟧  →   a few times for each hole⟪.⟫⏎⏎  (0.89, h2)
-  happen to get home upgrades in the process⟦.⟧  →   get home upgrades in the process⟪.⟫⏎⏎  (0.79, h2)
-  I listened to my mom and behaved well⟦.⟧  →   to my mom and behaved well⟪.⟫ That  (0.92, h2)
-  easily develop 30 stores somewhere else⟦.⟧  →   30 stores somewhere else⟪.⟫⏎⏎  (0.96, h2)

#### L23 kv0 c195 (head h2) — work 0.010, rate 0.630 | cos(k, init)=0.40, cos(q, init)=0.31, cos(k, q)=+0.46

**Lens reads (trained; init in parentheses):**

- `key S`: \t\t\t\t\r\n · \r\n\t\t\r\n · \t\r\n\t\r\n ·         \r\n\r\n ·  sophistic ·                     \r\n · \t\t\n\t\n ·         \n        \n        \n  *(init: \t\t\t\t\r\n ·         \r\n        \r\n · \t\r\n\t\r\n · \r\n\t\t\r\n ·                     \r\n)*
- `key S_z`: \t\t\t\t\r\n · \tsign · ,request · .Imp · \t\t\t\t\t\r\n · \tdiff · GetSize · \thead  *(init: \tfirst · 的详细 · 主要还是 ·  cette · 工作时)*
- `key R`: ( · « · yor · , · 不前 · agl ·  « · 们  *(init:  torno · pret · 记者了解到 · alny · aminer)*
- `key R_z`: 的手指 · 我向 · .Activity ·  « · remium · « · 囊括 · agl  *(init:  mâ ·  pkt · 甄嬛 ·  torno · 昙)*
- `query S`: \r\n\t\t\r\n · \t\t\t\t\r\n · \t\t\n\t\n ·         \r\n\r\n · ywords ·         \n        \n        \n · _indx · #plt  *(init: , ·  […] · \t\t\t\t\r\n · 也是很 · ,...)*
- `query S_z`: .Username · 但是也 · _parms · .firstname · aeda · 根本就 · 的经营理念 ·  incluidos  *(init: 也很重要 · 的有关 · 有影响 · 也比较 ·  também)*
- `query R`: modo · وا · 学院院长 · 特朗 · ipas · fty · apia · loff  *(init: » ·  torno · igue · 前述 · odz)*
- `query R_z`: modo ·  spokesperson · 和多 · وا ·  ging ·  プ · apia ·  Borough  *(init:  torno · 致力 · Illuminate ·  Mise · 也有可能)*

**Top keys:**

-  Xperimental [ES] and Karla Marie Ost⟪ol⟫aza's
- ⏎⏎Kuldip continued, his pacing and pitching⟪ care⟫ening around
-  housed in Museu Torre Balldovina in Santa Col⟪oma⟫ de Gram
-  of other women and children at a monastery in K⟪ung⟫yangon
-  been to brunch at the Blue Moose? It's⟪ amaz⟫eballs
-  employees, moreover, should not be society’s most⟪ cared⟫-for and
-  the First Amendment into sharp conflict. Fitzgerald's accom⟪od⟫ation with
-  change or adapt, said Ana Vicedo-C⟪abr⟫era,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Amendment into sharp conflict. Fitzgerald's accom⟦od⟧  →   sharp conflict. Fitzgerald's accom⟪od⟫ation  (0.94, h2)
-  more than 60,00⟦0⟧  →   60,00⟪0⟫ people  (0.92, h2)
-  fighter planes and 6,50⟦0⟧  →   and 6,50⟪0⟫ soldiers  (0.84, h2)
-  our houses means less fossil fuels need to⟦ be⟧  →   means less fossil fuels need to⟪ be⟫ extracted  (0.95, h2)
- .⏎⏎The $2,00⟦0⟧  →  The $2,00⟪0⟫ incentive  (0.97, h2)
- 1 in 20,00⟦0⟧  →   20,00⟪0⟫ eggs  (0.96, h2)

### L23 kv1

#### L23 kv1 c125 (head h7) — work 0.012, rate 0.413 | cos(k, init)=0.39, cos(q, init)=0.74, cos(k, q)=+0.14

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar · sert · 腐 · 渡 · 陀 · 训 · 玄 · lak  *(init:  Wh ·  ent ·  Sn ·  Sil ·  Ent)*
- `key S_z`: 竺 · 劝 · 枯 ·  viv · GV · 诵 · lak · 坦  *(init:  Th ·  ent ·  cont · Ag ·  Il)*
- `key R`: inally ·  namely · ')== · amental · itian · oy · mein · ))-  *(init: ًّا · u · 人被 · 塞尔 · ifice)*
- `key R_z`: [K · .Engine · )>= · [W ·  Waffen · 积极的 · Series · Five  *(init: 塞尔 · ًّا · 人被 ·  Delta · Bre)*
- `query S`:  pornstar · ventus · opathy · ablish ·  Blowjob ·  Raider ·  handjob · bilt  *(init:  pornstar · ventus · opathy · theless ·  creampie)*
- `query S_z`:  pornstar ·  handjob · oxetine · opathy ·  baseman · paced · 基百科 · awning  *(init: relude · imonial · monton ·  pornstar · opathic)*
- `query R`: erman ·  Hutch ·  nim · legates · ".. · ……。 · ISI · 仔细看  *(init: 为非 ·  nutshell · inds · loyd · 气馁)*
- `query R_z`:  dismantle · erman · 花瓣 · mc ·  Hutch · ISI ·  nim · 仔细看  *(init: (visitor · 气馁 · 为非 ·  prefect · ERSIST)*

**Top keys:**

-  my attempt.⏎⏎I've talked a lot about⟪ Gr⟫ampy
-  is the attraction for you in starting new companies like⟪ Cent⟫ice?
-  soldier from the co-ed Caracal Battalion applies⟪ cam⟫oflage
-  mind that I approached the adaptation of the old Atari⟪ Cent⟫ipede
-  new technologies, and how these issues impact democracy.⟪ Ci⟫ara Torres
-  depth of which reached 5 cm, from the⟪ Ed⟫iacaran
-  and the band started singing Eye of the Tiger,⟪ Ro⟫ar and
-  important of these was Functionalism. Bronislaw⟪ Mal⟫inowski

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  (one of my personal favs),⟦ tr⟧  →   of my personal favs),⟪ tr⟫ampoline  (1.00, h6)
- 'll see what the court thinks about his⟦ cont⟧  →   what the court thinks about his⟪ cont⟫ort  (0.98, h6)
- rofatto said...⏎⏎Spin of the⟦ Cr⟧  →   said...⏎⏎Spin of the⟪ Cr⟫ank  (0.98, h6)
-  The discovery of neutron stars sparked interest in⟦ grav⟧  →   of neutron stars sparked interest in⟪ grav⟫itation  (0.97, h6)
- 't a secret at all. In this⟦ gl⟧  →   secret at all. In this⟪ gl⟫adi  (0.99, h6)
-  tend to be symmetrical), and the⟦ bur⟧  →   be symmetrical), and the⟪ bur⟫row  (0.68, h6)

#### L23 kv1 c106 (head h6) — work 0.010, rate 0.481 | cos(k, init)=0.20, cos(q, init)=0.21, cos(k, q)=+0.53

**Lens reads (trained; init in parentheses):**

- `key S`: 😉 · ✨ · 壹 ·  ◎ ·  Swinger · 、『 · IDEO · ®,  *(init: umu ·  Greene · 瑚 ·  Juliana · INTEGER)*
- `key S_z`: 怎麽 · -'+ · 什麽 · 偏僻 · ",- · ','# · 、『 · IPHER  *(init: 长期坚持 · 身躯 · umu · ,,, · INTEGER)*
- `key R`: heds · cules · gau · icipant · 了 · leit · rides · 一  *(init: ously ·  environ · licit · ANTA · 如此)*
- `key R_z`: cules · 展现出 · heds · gau · rides · 与 · leit · ghest  *(init:  environ · ANTA · 爱情 · 每名 · +"_)*
- `query S`: 兮 · owitz · icone ·  Sinatra · ablish · alker · .${ ·  Huckabee  *(init:  ================================================= · ✨ · TODO · 😉 · iminal)*
- `query S_z`: .optimize · 零零 ·  \\/ ·  %% ·  fiberglass · 叮咚 · ezer ·  Fayette  *(init:  ================================================= · 依舊 ·  Principe · IRMWARE ·  Martínez)*
- `query R`: cule · laus · berger · ville · - · ewing · 风头 · kamp  *(init: о · >>>>>>>> · inition · acu · 就象)*
- `query R_z`: -shared · cule · berger · ville · laus · 风头 · tte · ewing  *(init: ο · о · IZES ·  Aix · 祠堂)*

**Top keys:**

-  minor errors, the underlying theme to buy expository⟪ formatting⟫ cover letter
-  base. When all the other things are on the⟪ unthinkable⟫ side,
-  has changed to⏎⏎Thanks lovelies!⏎⏎⏎⟪Saturday⟫, November
-  exhausting and a little disappointing.⏎⏎  • Melissa⟪ ♥⟫ Dog Lover
-  the Uranus transit.⏎⏎Some common manifestations of⟪ ดู⟫ดวง วัน
-  30 years and his sons have been working⟪ haag⟫andsons
-  by University at Albany, SUNY⏎Site Menu⟪ ▼⟫⏎⏎Cr
-  is to:⏎⏎The effect of multiple filters⏎⏎⏎⏎⟪«⟫ Back to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  When all the other things are on the⟦ unthinkable⟧  →   the other things are on the⟪ unthinkable⟫ side  (0.97, h6)
-  the producers constantly cut to her on the⟦ sidelines⟧  →   constantly cut to her on the⟪ sidelines⟫.  (1.00, h6)
-  for three times per week targeting the major⟦ ingredient⟧  →   times per week targeting the major⟪ ingredient⟫ groups  (0.97, h6)
-  main tab titled Dataset Info followed by the⟦ Overview⟧  →   titled Dataset Info followed by the⟪ Overview⟫ link  (0.90, h6)
- 2019.19},⟦ abstract⟧  →  19.19},⟪ abstract⟫ =  (0.94, h6)
-  most part, junior tennis operates on the⟦ honour⟧  →  , junior tennis operates on the⟪ honour⟫ system  (0.99, h6)

#### L23 kv1 c57 (head h6) — work 0.010, rate 0.493 | cos(k, init)=0.29, cos(q, init)=0.49, cos(k, q)=+0.56

**Lens reads (trained; init in parentheses):**

- `key S`: anat · vore · ace · atars · enever · omma · cca · acea  *(init: 7 · uli · eis · ulo · esis)*
- `key S_z`: vore · 有興趣 · cca · angani · imei · uffers · iscrim · anam  *(init: е · ische · се · ulo · eis)*
- `key R`: \xa0 · \u200b ·  \n · ़ · ™ · ieh · 再到 · ́  *(init: ® · -winning · -like · -inspired · 一方的)*
- `key R_z`: iParam ·  pymongo · .subplots · ieh · 轻薄 · /tcp · 四个人 · \u200b  *(init: -inspired ·  stumbling ·  és ·  Genève · -like)*
- `query S`: \r\n\t\t\r\n · (tweet · 版下载 · \t\t\t\t\r\n · ObjectName · \tcolumn · 外型 · iParam  *(init:  sophistic · _indx · \r\n\t\t\r\n · \t\t\t\t\r\n · (rng)*
- `query S_z`: .Interval · .symbol ·  econom · DXVECTOR · ,model · aschen · (symbol · 是為了  *(init: _rename ·  Madr · mdb ·  Surya · cca)*
- `query R`: icz ·  ** · ом · atik · \n\t\t\t\t\n · 综合征 · 持 ·  thereof  *(init: ™ · ® · /Sh · opoulos ·  Yours)*
- `query R_z`: ом · information · 持 · icz · 两眼 · 综合征 · 有致 · FileVersion  *(init: ® · ™ · -K · /Sh · Sweden)*

**Top keys:**

-  monastery of Sant Jeroni de la Mur⟪tra⟫ was
- }, eprint = {http://www.jh⟪pr⟫.ir/article
-  Conboca [ES], Carmen Olmo Terr⟪asa⟫'s Don
-  a slightly enlarged liver (mild hepatomeg⟪aly⟫), and
-  you'll find more options.⏎⏎share¦im⟪prove⟫ this answer
-  (monoamine oxidase)⏎Dementia par⟪aly⟫tica:
- . Radcliff-Brown differed from Malin⟪owski⟫ quite markedly
-  the incline, but is it a sharp incl⟪ine⟫ or has

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 016. (Miriam Al⟦ster⟧  →  6. (Miriam Al⟪ster⟫/  (0.96, h6)
- amine oxidase)⏎Dementia par⟦aly⟧  →  ase)⏎Dementia par⟪aly⟫tica  (0.73, h6)
- cliff-Brown differed from Malin⟦owski⟧  →  -Brown differed from Malin⟪owski⟫ quite  (0.89, h6)
-  cells and under conditions of proteost⟦asis⟧  →   under conditions of proteost⟪asis⟫   (0.77, h6)
-  firewall & forward port 338⟦9⟧  →   forward port 338⟪9⟫ requests  (0.85, h6)
- ldovina in Santa Coloma de Gram⟦enet⟧  →   in Santa Coloma de Gram⟪enet⟫.  (0.98, h6)

#### L23 kv1 c58 (head h4) — work 0.010, rate 0.484 | cos(k, init)=0.32, cos(q, init)=0.54, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  \n\n ·   ·  * ·  A ·  θ · θ · &S ·  ó  *(init:  `" · 戎 · 公牛 ·  ś ·  ")*
- `key S_z`:  І · ('// · &S · ば · \tO ·  מ · 你可 · _ca  *(init: ("." · 科学化 · "]," · 能耗 ·  \\"")*
- `key R`: /= · ¦- · +) · rog · -) · << · ++, · 1  *(init: 十一五 · ?” · =” · [[ · awah)*
- `key R_z`: /= · ++++ · += · ¦- · +) · -= · -) · 修正  *(init: 十一五 · ?” · (filePath · =” · ,\'")*
- `query S`:  pornstar · ventus ·   · “ · opathy ·  `" ·  " · ablish  *(init:  pornstar ·   · “ · ventus · opathy)*
- `query S_z`: otyping · opathy · ventus · ::{ · rapper · lessly · quires · avery  *(init:  opendir · passwd · bilt · ilate · apanese)*
- `query R`: 《 · ，《 ·  (** · “ · 【 ·  `' ·  `" · ，“  *(init:  ` ·  (** ·  ** · “ · 《)*
- `query R_z`: ))*( ·  `' · “In ·  `" · ，“ ·  ---------------- · “ · 【  *(init:  ` · (' ·  `` ·  '' · 。“)*

**Top keys:**

- ., localized vs. multistate clusters). Even⟪ <⟫10
-  WaPo in order to allow them to protect the⟪ '⟫anonymous'
-  with your service. I have been a customer since⟪ [⟫date].
-  new Imap account, and name it Source.⟪ [⟫make sure
- .⏎⏎Lining up on opposite ends of the⟪ ‘⟫screen’
-  track the neuron pathways of the brain, showing the⟪ ‘⟫inner beauty
-  - into government coffers. All this makes that⟪ '⟫tax break
-  after Colombia's military incursion into Ecuador, with⟪ ‘⟫responsibility

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  software hacked or be given viruses, being⟦ '⟧  →   or be given viruses, being⟪ '⟫kn  (0.98, h6)
-  and finish a high school degree. Certainly⟦ "⟧  →   a high school degree. Certainly⟪ "⟫found  (0.89, h6)
- una, praised the revisions, saying the⟦ “⟧  →   praised the revisions, saying the⟪ “⟫arm  (0.67, h6)
-  the person may be believed to have a⟦ "⟧  →   may be believed to have a⟪ "⟫psych  (0.99, h6)
-  government coffers. All this makes that⟦ '⟧  →  ers. All this makes that⟪ '⟫tax  (0.93, h6)
-  often left with little recourse but to ask⟦ "⟧  →   with little recourse but to ask⟪ "⟫are  (0.98, h6)

