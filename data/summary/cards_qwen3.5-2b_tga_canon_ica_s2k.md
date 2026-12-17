# Stage 4 Unit Cards: Qwen/Qwen3.5-2B — `tga_canon_ica_s2k`

Frozen pre-norm SiLU DGA (NoPE), 64 held-out DCLM docs. Each featured unit shows its S-lens & R-lens weight reads (trained vs. ICA init, with cosines in the residual metric), its top key firings `⟪ ⟫`, and its top attention events `⟦query⟧ → ⟪key⟫`.

## Per-layer population summary (student forward pass)

| layer | firing rate (z > b) | key PR | work PR |
|---|---:|---:|---:|
| L3 | 0.515 | 28.5 | 45.9 |
| L7 | 0.493 | 28.9 | 44.9 |
| L11 | 0.497 | 33.6 | 49.5 |
| L15 | 0.498 | 30.8 | 50.5 |
| L19 | 0.492 | 29.6 | 51.4 |
| L23 | 0.505 | 27.9 | 45.4 |

## Featured units (top by work share per KV head)

### L3 kv0

#### L3 kv0 c141 (head h3) — work 0.034, rate 0.597 | cos(k, init)=0.16, cos(q, init)=0.28, cos(k, q)=+0.54

**Lens reads (trained; init in parentheses):**

- `key S`: …the · :The · ('<? · ?... · :NO · 版下载 ·  Www · (WebDriver  *(init: aeda · ErrorMsg · 的还有 · 方面也 · ().")*
- `key S_z`: ('<? · (TABLE · (WebDriver · (END · “One · ('> · (Photo · ,'%  *(init: ErrorMsg · 延續 · 尾声 · 实实在在的 · 让更多人)*
- `key R`: 气和 · ‘s ·  over ·  garner · fully · cono · ths · Compet  *(init: .): · 进行中 · ."< ·  appr · .':)*
- `key R_z`: _over · .segment · Compet ·  Derek · (exc · Over · (work · Ком  *(init:  housed · (ap · Chem ·  petr · 进行中)*
- `query S`:  pornstar · amaha ·  “[ · .exports · DOCTYPE · allahu · FLAGS · .gov  *(init:  accordingly · 有以下 · 结果显示 ·  alternatively · 具体情况)*
- `query S_z`: amacare · DOCTYPE ·  “[ · :Get · 主要表现在 · ?url ·  الَّذِينَ ·  POLITICO  *(init: Interestingly · 有以下 · 責任 · 结果显示 ·  Successfully)*
- `query R`:  that ·  nemlig ·  rather ·  without · 而没有 · —which ·  nonetheless · xes  *(init: (fil · erno · :... ·  staggering · وح)*
- `query R_z`:  that ·  ケ ·  THAT ·  without ·  nemlig · .That · (Source · 而没有  *(init: (fil · _pal ·  philosopher · 数据库中 · 愣)*

**Top keys:**

-  to need to find a way to work around Eth⟪ier⟫'s problems
- ova explosion.⏎⏎More than two dozen stellar black⟪ holes⟫ have been
- admins about a VPN connection.⏎⏎share¦im⟪prove⟫ this answer
-  gradually progresses toward dementia and paralysis.⏎⏎Pell⟪agra⟫: A
-  be sold up being for weeks.⏎⏎A couple⟪ of⟫ beginner exercises
-  good distinction: running vs. competing.⏎⏎He⟪ath⟫: It
-  your sister in high school, btw.⏎⏎D⟪egg⟫jr said
-  hate me :)⏎7. Did you have a⟪ favorite⟫ childhood book

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  visible star. A handful of stellar black⟦ holes⟧  →  More than two dozen stellar black⟪ holes⟫ have  (0.15, h0)
-  the time, because they taste better,⟦ are⟧  →   the time, because they taste⟪ better⟫,  (0.17, h3)
- http://www.jhpr.ir/article⟦_⟧  →  www.jhpr.ir/article⟪_⟫  (0.28, h3)
-  previous. They aren't tough to do⟦,⟧  →   previous. They aren't tough⟪ to⟫ do  (0.55, h3)
-  I wouldn't agree. I know I⟦'m⟧  →   I wouldn't agree. I⟪ know⟫ I  (0.70, h3)
-  NFL isn't, the team isn't⟦,⟧  →   entity, but the NFL isn⟪'t⟫,  (0.19, h0)

#### L3 kv0 c47 (head h3) — work 0.019, rate 0.433 | cos(k, init)=0.01, cos(q, init)=-0.08, cos(k, q)=-0.73

**Lens reads (trained; init in parentheses):**

- `key S`:   ·  ( · 6 · ( · 3 · 5 · 0 · 7  *(init: 火烧 · ekan · akat · inka · oop)*
- `key S_z`: _Content · об · して · 同行 · 我方 ·  leg ·  * · *(  *(init:  quantity · mentioned · ekan ·  Screening · Status)*
- `key R`: ？ · ?\\ · ‑ · 自然 ·  \\" · teste ·         \r\n        \r\n · \\"  *(init: 均匀 · IVED · lots · 上加 ·  contamin)*
- `key R_z`: ・ · ernote · \t\r\n · 私募 · 鬼王 · 十方 ·         \r\n        \r\n · 四川  *(init: 均匀 · IVED · _environment · _quality ·  contamin)*
- `query S`: amaha ·  “[ ·  POLITICO · ’T · :The ·  Www · ?... · 有下列情形之一的  *(init: aji · 暂无 · 幸 · Lastly · oral)*
- `query S_z`: amacare · “In · :The ·  viagra · “All · “One · 'We ·  ohio  *(init: 暂无 · 很强的 · 之乐 ·  ✔ ·  Rally)*
- `query R`:  over ·  that · fully · 论坛上 · 气和 · xp · atively · ‘s  *(init: 良多 ·  Dart ·  extern · <¦im_end¦> · 发自)*
- `query R_z`:  over · 论坛上 · Compet · xp · Xem · xE · 霾 ·  ケ  *(init:  Dart · 良多 · Functions · 每张 ·  Sign)*

**Top keys:**

- It seems simple enough. Should Scotland be an independent⟪ country⟫? Yes
-  than many others⏎⏎Severely Obese Male⟪⏎⏎⏎⟫The USA
- ⏎⏎Referendum likely to solidify junta's power⟪,⟫ as more
-  data(All subfolders) from one imap server⟪ to⟫ another ,
-  Windows Server 2003 on my network⟪.⟫ But what
- ⏎⏎Twenty-Nine Medical Causes of “Schizophren⟪ia⟫”⏎⏎
- 008⏎⏎Why Indian Idol 4 is⟪ such⟫ a compelling
-  star Empty star Empty star⏎1.2 out⟪ of⟫ 5

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Words - Nigel Volokh Nappe⟦ Number⟧  →  Formatting cover⟪ letter⟫ y  (0.20, h2)
-  Martell Brothers Studios⏎Martell Brothers⟦ Studios⟧  →  ell TV", a free mobile⟪ application⟫ to  (0.15, h0)
- . The explanation I came with is that⟦ I⟧  →   did not have enough faith in⟪ me⟫ to  (0.10, h0)
-  eventual murder of Caesar. Hytner⟦’s⟧  →  an production at the Bridge⟪ Theatre⟫,  (0.14, h0)
- , depression, and delusions of grand⟦eur⟧  →  ine Medical Causes of “Sch⟪izophren⟫ia  (0.08, h2)
-  otherwise missed.⏎⏎“This really makes me⟦,⟧  →   missed.⏎⏎“This really makes⟪ me⟫,  (0.08, h0)

#### L3 kv0 c59 (head h3) — work 0.016, rate 0.627 | cos(k, init)=0.09, cos(q, init)=0.14, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`: amaha · .gov · NASDAQ · -packages · ’T · 有下列情形之一的 · DOCTYPE · bash  *(init: CIL · YG ·  MacDonald · 三层 ·  Three)*
- `key S_z`: 'use · amaha · .imread · /bash · :Get · allahu · pokemon · "use  *(init:  simplistic ·  HashSet · _addresses · CIL ·  Previous)*
- `key R`: fully · ths · ‘s ·  that ·  previously · ly · 's · Compet  *(init: straints ·  dri ·  runt · 直接或间接 ·  triple)*
- `key R_z`: Compet · Ком ·  Compet · 等产品 ·  flo · .credit ·  Moore · με  *(init:  triple ·  dri · straints ·  trio ·  Neh)*
- `query S`:  <- · ::{ · 过头 · igenous · ithub ·  Wars ·  Thrones · 本站  *(init:  stereotype ·  dread · opedia ·  primitives · 发明了)*
- `query S_z`: ARGV ·  FIRST ·  Command · #[ ·  <- · ++] ·  OLD · ívar  *(init:  dread · 战车 · 发明了 ·  vowels ·  stereotype)*
- `query R`: ++. · lagen · 没错 · 言之 · 这道 ·  wich ·  ]. ·  etc  *(init:  most · 如果不是 · 曙 · 但不是 · 谁来)*
- `query R_z`: .That ·  INC ·  brunette ·  Pet · 这道 ·  Hutch · 三包 · ++.  *(init:  Most · 但不是 · Most · 水泡 · 曙)*

**Top keys:**

-  we equate teaching and learning in HE to a⟪ balancing⟫ act,
-  from a heavyweight star whose remnant core exceeds the⟪ Opp⟫enheimer
-  hopefully will be the last time. I got my⟪ right⟫ hand fractured
- oglycans (GAGs). G⟪AG⟫s were
- ellagra: A disease caused by a lack of⟪ Vitamin⟫ B3
-  is determined. gyno nipples fat inverted Aggrav⟪ated⟫: Legs
-  tend to form discrete burrows with approximately parallel walls⟪ (⟫except in
-  doesn’t trust him to hold power wisely. Wh⟪ish⟫aw signs

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and learning in HE to a balancing act⟦,⟧  →   learning in HE to a balancing⟪ act⟫,  (0.25, h0)
-  was made, but it failed miserably⟦.⟧  →  We said that the argument was⟪ made⟫,  (0.12, h0)
-  which nonetheless tend to be symmetrical),⟦ and⟧  →   tend to form discrete burrows⟪ with⟫ approximately  (0.34, h0)
- , targeted as an easy mark.⏎⟦ ⟧  →  , targeted as an easy mark⟪.⟫⏎  (0.32, h0)
-  has joined one US-led war after another⟦,⟧  →   joined one US-led war after⟪ another⟫,  (0.43, h0)
-  they work in pretty much an identical manner⟦.⟧  →   they work in pretty much an⟪ identical⟫ manner  (0.14, h0)

#### L3 kv0 c127 (head h3) — work 0.013, rate 0.599 | cos(k, init)=0.09, cos(q, init)=0.26, cos(k, q)=+0.73

**Lens reads (trained; init in parentheses):**

- `key S`: 每一名 ·  continually ·  tinha · 지노 ·  disastr ·  relent · :pk · 还处于  *(init: iform ·  simultan ·  scl ·  ratio · 禹)*
- `key S_z`:  tinha · 还处于 · 지노 ·  continually · 每一名 · _pll · _clr · 呆在  *(init: 雕塑 ·  ratio ·  Ratio ·  asset · िव)*
- `key R`:  aforementioned ·  \n            \n · 何況 · …). · isos · —which · —. ·  […]  *(init: isos · xmlns · ivity ·  commerce ·  obsess)*
- `key R_z`: isos ·  helicopt · 相当大的 · :pk ·  ἀ · .country ·  \n            \n · spar  *(init: 雕塑 ·  reconsider · 黃金 ·  commerce · xmlns)*
- `query S`:  either · — ·  both ·   ·  usually ·  - · s ·  each  *(init: 比如说 · 跟人 ·  pretended · 譬如 ·  averaged)*
- `query S_z`:  emotionally ·  both ·  nouveau · _expand ·  mentally · 地在 ·  proses · 一旁  *(init:  forwards · asseur · 只不过 ·  diferencia · 雙)*
- `query R`: 下同 · —. ·  aforementioned · `. · *). · andler · +\'" · ander  *(init: 下同 · /favicon ·  whatever · /material ·  albeit)*
- `query R_z`: +\'" · 檢舉 · —. · .RESET ·  kn · *). · ocado · .splitext  *(init: ATEST ·  Richardson ·  Arial ·  Blue ·  Whatever)*

**Top keys:**

-  get to the other side. You can’t stay⟪ balanced⟫ up there
-  the people are the same, and when one convers⟪es⟫ with people
-  in concentrating, deterioration of memory, defective judgment,⟪ headaches⟫, insomnia
-  itself? The advantage is that we can get the⟪ resolution⟫ of a
-  the drill bit quickly, so I had to back⟪ out⟫ a few
-  The data provider, along with the principal investigator,⟪ determines⟫ who has
- ) in some highly popular tourism venues have a “⟪similar⟫ season to
-  just waved and went on about it. But no⟪,⟫

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and well, to be blunt, whatever⟦ you⟧  →   well, to be blunt,⟪ whatever⟫ you  (0.83, h3)
- . Always the people are the same,⟦ and⟧  →   talked about. Always the people⟪ are⟫ the  (0.30, h0)
-  and principal investigator fields; in this case⟦,⟧  →   principal investigator fields; in this⟪ case⟫,  (0.36, h3)
-  instability, depression, and delusions of⟦ grand⟧  →   instability, depression, and del⟪usions⟫ of  (0.28, h3)
-  keep you, but on the whole it⟦'s⟧  →   keep you, but on the⟪ whole⟫ it  (0.32, h3)
-  as though it didn't really count--⟦it⟧  →  AA", as though it didn⟪'t⟫ really  (0.26, h3)

### L3 kv1

#### L3 kv1 c189 (head h6) — work 0.015, rate 0.587 | cos(k, init)=0.31, cos(q, init)=0.30, cos(k, q)=+0.49

**Lens reads (trained; init in parentheses):**

- `key S`: amaha · :The · 'https ·  Www · /AFP · "https · ?... ·  Raqqa  *(init: 本法 · ève · opedia · ael · 有下列情形之一的)*
- `key S_z`: 'https · 'http · (END · (TABLE · >"+ · ("<? ·  Raqqa · ('<?  *(init: 本法 · 营业执照 · ève · 中国政府 · opedia)*
- `key R`: fully · ths · 气和 · cono ·  over ·  flo ·  thats · ately  *(init: —or · —even ·  fro · isha · 任何东西)*
- `key R_z`: _over · Over · (exc · Ком · .segment ·  Over · Four · (work  *(init:  Carolyn ·  fro ·  any · isha · 先进的技术)*
- `query S`: .gov ·  pornstar ·  Thrones ·  Blowjob · avanaugh · 过头 · ivirus · amaha  *(init: 本法 · .gov ·  commonly · adians ·  laws)*
- `query S_z`:  Thrones ·  INCIDENT ·  Blowjob · ivirus ·  nigeria ·  __(' ·  Blasio ·  Astros  *(init: adians · 本法 · ienda · 规定了 · 政部)*
- `query R`:  that · 洼 · 而没有 · 而知 ·  quarters ·  versus · That · that  *(init: ports · 一词 · ienda ·  laws ·  especial)*
- `query R_z`: 洼 · _connect · That · 而没有 · 论坛上 ·  That · (fil · 平方米的  *(init: 经济 · ienda ·  Glen ·  Stall ·  What)*

**Top keys:**

-  first base.⏎⏎That being said, James L⟪oney⟫ is
-  and female soldiers.”⏎⏎Rabbi Eli Sad⟪an⟫
-  TYLER ARD/CATERS NEWS: The⟪ Pref⟫rontal
-  sysadmins about a VPN connection.⏎⏎share¦⟪im⟫prove this
- ova explosion.⏎⏎More than two dozen stellar black⟪ holes⟫ have been
-  a different way of doing politics?⏎⏎⏎What does⟪ No⟫ mean?
- 42⏎never heard of the term "back⟪ casting⟫"...and
-  the plot and eventual murder of Caesar. Hyt⟪ner⟫’s decision

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  in baseball, but we all know about⟦ his⟧  →   to decline.⏎⏎Raf⟪ael⟫ Fur  (0.36, h6)
-  previous. They aren't tough to do⟦,⟧  →   previous. They aren't tough⟪ to⟫ do  (0.41, h6)
-  keywords = {Nursing,private hospital⟦,⟧  →   keywords = {Nursing⟪,private⟫ hospital  (0.68, h6)
-  Stadium Authority actually is a government entity,⟦ but⟧  →   Seattle's Public Stadium Authority actually⟪ is⟫ a  (0.25, h6)
-  been tentatively identified in the Milky Way⟦,⟧  →   than two dozen stellar black holes⟪ have⟫ been  (0.29, h6)
-  a straight choice of Yes or No.⟦ A⟧  →   referendum offers a straight choice of⟪ Yes⟫ or  (0.12, h6)

#### L3 kv1 c203 (head h6) — work 0.014, rate 0.636 | cos(k, init)=0.18, cos(q, init)=0.12, cos(k, q)=-0.05

**Lens reads (trained; init in parentheses):**

- `key S`: amaha · :The ·  POLITICO · .plist · ’T · .gov ·  viagra ·  الَّذِينَ  *(init: 粉刷 · 杉 · 微风 · 冰冰 · 焕)*
- `key S_z`: 'name ·  الَّذِينَ · Ljava · Chess ·  chicago · amacare · amaha · ="\'+  *(init: 粉刷 · 華人 · .forName · 五年级 · 开车)*
- `key R`:  that · ‘s ·  thats · 's ·  boasting · Compet ·  just · atively  *(init: over · esto · ia · incy · 对待)*
- `key R_z`: Compet ·  thats · Xem · Ком ·  Nhận · 等产品 ·  FN ·  munch  *(init: esto · over · connected · official · 變)*
- `query S`:   · \n · 1 · - · 2 · s · . · **  *(init: onet · oxel · 暖暖 ·  voxel · apyrus)*
- `query S_z`:  driven · hd ·  heterogeneous · D · cd · ? · ignon · `  *(init:  voxel · 暖暖 · oxel · onet · 做菜)*
- `query R`:  (*. · $ · 1 · multipart · べき · 日游 · ... · heim  *(init: 下车 · ports ·  perhaps · artz · 试试看)*
- `query R_z`: multipart · _fsm · $ · 1 · dsm · _password · 自然人 · €“  *(init: 秩序 ·  voxel · 下车 · 试试看 ·  kindergarten)*

**Top keys:**

-  your sister in high school, btw.⏎⏎D⟪egg⟫jr said
-  sides. Width variations along the body of a trace⟪-making⟫ individual do
-  gas tank on your car leaked, would you shr⟪ug⟫ your shoulders
-  the motivation of the girls is immense.”⏎⏎L⟪ior⟫a M
- ⏎⏎More than two dozen stellar black holes have been⟪ tent⟫atively identified
- ate teaching and learning in HE to a balancing act⟪,⟫ walking on
-  of beginner exercises for in research to get massive with⟪ cellul⟫ite are
- imaging data.⏎⏎“We’re still creating new⟪ sections⟫ of this

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you there on the wire, hands flat⟦,⟧  →   you there on the wire,⟪ hands⟫ flat  (0.28, h6)
-  leaked, would you shrug your shoulders⟦ and⟧  →   car leaked, would you shr⟪ug⟫ your  (0.65, h6)
-  a backup for injury-prone Furcal⟦ was⟧  →   he has no business playing.⟪ Signing⟫ him  (0.81, h6)
- , the argument has been made before,⟦ including⟧  →  , the argument has been made⟪ before⟫,  (0.65, h6)
-  would you want to go through the internet⟦?⟧  →   want to go through the internet⟪?⟫ If  (0.09, h6)
-  sums of money and other valuables.⟦ Second⟧  →   First, tourists are lucrative targets⟪,⟫ since  (0.25, h6)

#### L3 kv1 c8 (head h6) — work 0.011, rate 0.424 | cos(k, init)=0.02, cos(q, init)=-0.10, cos(k, q)=-0.76

**Lens reads (trained; init in parentheses):**

- `key S`:   ·  ( · ( · 0 · 6 · ** · 8 · （  *(init:   · led · heets ·  Beats · ede)*
- `key S_z`: 以便 · \tinfo · \t\t\t\t  · して ·  – · 我心里 · _Content · 我等  *(init:  Beats ·  Porte ·  Leafs · ede · heets)*
- `key R`: ?\\ · ？ · 命 · \\'\\ · \\" · 投手 · \\"\\ · ‑  *(init: et ·  able · antry · a · ede)*
- `key R_z`: 心想事成 · 投手 · 十方 · ernote · _CMD · \t\r\n · 吉祥 · 老夫  *(init:  able · et · 涵盖 · CCA · 寝室)*
- `query S`: amaha · ’T ·  “[ · 'https ·  Www ·  POLITICO · "https · :The  *(init: 的事情了 · 至今已有 · ':'' · 等材料 · =\'"+)*
- `query S_z`: “In · :The · amacare ·  viagra ·  Www · “One · amaha · 'https  *(init: .dart · 老龄 · 老少 · 的精彩 ·  oben)*
- `query R`: ‘s · atively · 气和 ·  perhaps ·  quite ·  over · 论坛上 ·  nonetheless  *(init: vie · 在手机 · \\" ·  stile · \\\\")*
- `query R_z`:  over · 论坛上 · Four · Xem · Compet · ;padding ·  Moore · xp  *(init: 在手机 ·  stile · 承受 · vie · 未經)*

**Top keys:**

-  of November 1st 2015⟪.⟫⏎⏎All
-  were once normal mobians who had been subjected to⟪ the⟫ roboticization
-  Windows Server 2003 on my network⟪.⟫ But what
-  location for Guillermo’s Furniture Store to thrive due to⟪ the⟫ abundant supply
-  one imap server to another , without any data loss⟪.⟫⏎⏎share
- 3 timeframes to roughly gauge bias of market now⟪.⟫ Similarly,
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
-  Hytner’s first Shakespearean production at⟪ the⟫ Bridge Theatre

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  range continues to decline.⏎⏎Raf⟦ael⟧  →  What's wrong with the⟪ Dodgers⟫?  (0.25, h6)
- a Minka, the head of the⟦ religious⟧  →   Ari Gross is The Times of⟪ Israel⟫'s  (0.36, h6)
-  and racial and social justice.⏎⏎L⟦iber⟧  →  -issue⏎⏎Liberation Vegan⟪ism⟫ September  (0.20, h5)
-  one of Guillermo’s distributors. One of⟦ Guillermo⟧  →   Store Concepts Paper Sonora,⟪ Mexico⟫ was  (0.08, h6)
- 't wait too long," said Ma The⟦in⟧  →  Despite disaster,⟪ Myanmar⟫ holds  (0.37, h6)
- 7-101}, year =⟦ {⟧  →  101}, year =⟪ {⟫2  (0.54, h7)

#### L3 kv1 c192 (head h6) — work 0.010, rate 0.463 | cos(k, init)=0.47, cos(q, init)=0.85, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  Chevy · 爱尔兰 · 澳 · 查理 · 摄氏 · 唐山 · 西安 · 澳洲  *(init:  Israel · Israel ·  excerpt ·  Brazil · 西安)*
- `key S_z`: 爱尔兰 · 英国 · 荷兰 · 英国的 · 英國 · 唐山 · 苏格兰 · 河北省  *(init:  Israel · Israel ·  Brazil ·  Chile ·  France)*
- `key R`: izations · /Main · /V · /A · /G · itos · ellen · 一寸  *(init:  \u200b\u200b · cir · kung · 边境 · tit)*
- `key R_z`: /G · /V · 通用的 · .UR · izations · /A · /Main ·  Dich  *(init: 边境 · 会更好 ·  delegation · cir · 国民)*
- `query S`: “ · ablish · unes · 披 · 围 · {$ · 北部 · 朗朗  *(init: “ · ablish · 条例 · igenous · ushman)*
- `query S_z`: 朗朗 · 火炉 · 金融服务 ·  Northern · 叮咚 · 自行车 · unes · 门关  *(init: 火炉 · 农历 · 三道 · 条例 · ablish)*
- `query R`:  district ·  District · 顶层 · 摄氏 ·  coron · . ·  Eller · 曙  *(init:  District · geois · 曙 ·  district ·  Rising)*
- `query R_z`:  District ·  district ·  Golden · 摄氏 ·  Legislative · 顶层 ·  Northern · ($_  *(init:  District ·  district ·  Criminal ·  Legislative ·  Democratic)*

**Top keys:**

- ee Karda from Singh is Kinng with an⟪ Irish⟫ jig.
-  question?⏎⏎It seems simple enough. Should⟪ Scotland⟫ be an
- el, a commander of the 38th⟪ Canadian⟫ Brigade Group
-  from the coeval upper Aim Formation of the southern⟪ Siber⟫ian Platform
- ⏎⏎A: No one would argue anyplace in⟪ Texas⟫ is popular
- 71 Guillermo Furniture Store Concepts Paper Sonora,⟪ Mexico⟫ was the
-  sitting in South Africa. Our Head office is in⟪ USA⟫. I
-  a day when girls' high school athletic competition in⟪ Indiana⟫ was organized

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  transfer more powers from Westminster to the Scottish⟦ parliament⟧  →   more powers from Westminster to the⟪ Scottish⟫ parliament  (0.73, h6)
- ism. Until recently, the Canadian Armed⟦ Forces⟧  →  ism. Until recently, the⟪ Canadian⟫ Armed  (0.30, h6)
-  lawmakers railed against updates to the Israel⟦ Defense⟧  →   railed against updates to the⟪ Israel⟫ Defense  (0.84, h6)
-  and dissident groups have bitterly accused the⟦ junta⟧  →  Despite disaster,⟪ Myanmar⟫ holds  (0.57, h6)
-  outdoors more.⏎⏎Here are my Mumbai⟦ Winter⟧  →   more.⏎⏎Here are my⟪ Mumbai⟫ Winter  (0.69, h6)
-  Fleet, disbanded in 19⟦5⟧  →  Colomb⟪ia⟫:  (0.20, h6)

### L7 kv0

#### L7 kv0 c221 (head h0) — work 0.015, rate 0.485 | cos(k, init)=0.33, cos(q, init)=0.08, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · …the ·  relent ·                     \r\n · (resultado · \t\r\n\t\r\n  *(init:         \n        \n        \n ·         \n    \n ·                 \n\n · …the · \r\n\t\t\r\n)*
- `key S_z`:  και · (resultado · 而這 · 而且还有 · …the · \r\n\t\t\r\n · 就有可能 · 有了很大的  *(init: cando ·  Mainz · _bootstrap ·  Postal ·  Marcel)*
- `key R`: \n                \n · "]: · "): · \n            \n · \n                        \n · \n                    \n · "]} · \n      \n  *(init:  lagi · 一轮 ·  ): · 特派 ·  licensors)*
- `key R_z`: \n                \n · \n\n\n\n\n · \n\n\n\n\n\n\n · "]} · "]: · (records · \n            \n · uars  *(init: 的太阳 · 一轮 ·  licensors · (span · 火车站)*
- `query S`:  pornstar · ventus · .gov · theless · opathy ·  creampie · .exports ·  handjob  *(init: 另一个 ·  slap · \n                        \n · -fashioned ·  nearby)*
- `query S_z`: okemon · theless · leetcode · arcer ·  pathlib ·  subprocess · 中国特色社会主义 ·  backpage  *(init: -fashioned · 另一种 · 另一个 ·  embarrassing · istinguish)*
- `query R`:  while · umped ·  lately · 就变得 ·  then · -based · eed ·  that  *(init: 嫁 ·  Goth · 或部分 · -fashioned · 涅)*
- `query R_z`: 就变得 ·  while · 乓 · 就很容易 · _changed ·  climbing · .P ·  lately  *(init:  Portuguese ·  plantation · 醫療 · 而我 · 嫁)*

**Top keys:**

-  to navigate, what information it presents, and whether⟪ or⟫ not it
-  on professional values should be planned for nurses. It⟪ is⟫ also recommended
- 't really comment on the security aspect of it,⟪ but⟫ since it
-  climate change. The new study, while rough around⟪ the⟫ edges,
-  to actually compete.⏎⏎Mike: Right, that⟪’s⟫ a really
-  has been made before, including in a recent (⟪and⟫ a second
-  practical, then follow the below steps.⏎⏎You⟪ can⟫ use PHP
-  be sold up being for weeks.⏎⏎A couple⟪ of⟫ beginner exercises

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , what information it presents, and whether⟦ or⟧  →   information it presents, and whether⟪ or⟫ not  (0.53, h0)
- ⏎⏎Mike: Right, that’s a⟦ really⟧  →  : Right, that’s a⟪ really⟫ good  (0.54, h0)
-  or their communities, but it seems like⟦ an⟧  →   communities, but it seems like⟪ an⟫ important  (0.56, h0)
-  I could be wrong, but I wouldn⟦'t⟧  →   be wrong, but I wouldn⟪'t⟫ bet  (0.35, h0)
-  plane, seems evident; much, however⟦,⟧  →   seems evident; much, however⟪,⟫ still  (0.68, h0)
-  heavily in chronic care management or for that⟦ matter⟧  →   chronic care management or for that⟪ matter⟫ in  (0.47, h0)

#### L7 kv0 c132 (head h1) — work 0.015, rate 0.534 | cos(k, init)=-0.01, cos(q, init)=0.31, cos(k, q)=-0.16

**Lens reads (trained; init in parentheses):**

- `key S`:   · . · \n · “ · : ·  " · 2 · 1  *(init:         \r\n\r\n · \t\t\t\t\r\n · \r\n\t\t\r\n ·         \r\n        \r\n · 毫不犹豫地)*
- `key S_z`: -of ·  one · ’t · 。 ·  of ·  them ·  only · It  *(init: 无论如何 · 不管怎样 · 的状况 · _cols ·  entail)*
- `key R`:  them · erb · 得名 · old · -hearted · 总而言之 · ibat · —if  *(init: eways · ding · 不简单 ·  absolute · alow)*
- `key R_z`: 总而言之 ·  me · ｍ · erb · 得名 · Ｅ ·  drive · 我叫  *(init: )}. · 不简单 · ANT · 大林 · 不光是)*
- `query S`:   · \n ·  pornstar ·  " · “ · 慰 · 盛的 · 禁  *(init:   ·  " · “ · \n ·  pornstar)*
- `query S_z`: 累累 · 都是一 · 高强 · 进退 · 想的 · 唯独 ·  festive · 是无法  *(init: yclic · permalink · ialized · 痞 · .exports)*
- `query R`: .\\" · estes · .» · oro ·  Ü · este · 圣地 · 晴空  *(init: rof · gary · 勇者 ·  subparagraph · 好工作)*
- `query R_z`:  Ü · .\\" ·  Futsal · .» · 晴空 · .googlecode · 圣地 ·  ça  *(init:  Maul · _fin · 勇者 · χ ·  SAN)*

**Top keys:**

-  foreign country. Then there’s the little matter of⟪ the⟫ national debt
-  him. There is some fighting but I think there⟪ is⟫ more to
-  Ethier is with his bat, he's actually⟪ one⟫ of the
-  like me all over the world, as well as⟪ the⟫ rights of
- ory material concerning Mr. Libbt? And how⟪ in⟫ the world
-  about it. And, conversely, it's⟪ a⟫ prime example
-  tutu's all wet), I think she spent⟪ just⟫ as much
- , sometimes ten. Normally though maybe 1 or⟪ ⟫2.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  speech in a social club. And there⟦ is⟧  →   a social club. And there⟪ is⟫ no  (0.46, h0)
-  is a place for both concepts, but⟦ a⟧  →   place for both concepts, but⟪ a⟫ place  (0.72, h0)
-  turn me off completely. There were just⟦ a⟧  →   off completely. There were just⟪ a⟫ lot  (0.49, h0)
-  second factor is simple to identify, but⟦ more⟧  →   is simple to identify, but⟪ more⟫ complex  (0.65, h0)
-  just to be completely honest. At the⟦ same⟧  →   be completely honest. At the⟪ same⟫ time  (0.67, h0)
- . And, conversely, it's⟦ a⟧  →  , conversely, it's⟪ a⟫ prime  (0.60, h0)

#### L7 kv0 c2 (head h0) — work 0.012, rate 0.611 | cos(k, init)=0.14, cos(q, init)=0.19, cos(k, q)=-0.14

**Lens reads (trained; init in parentheses):**

- `key S`: :The · …the · ,'% · ?... · maxcdn · 'name ·  raff ·  Www  *(init: . ·   · - · 1 ·      )*
- `key S_z`: 'name · :The · ('> · ="\'+ ·  />' · ]!=' · 办主任 · 有很多的  *(init: 不愧 · ited · ]¦ · ] · ]])*
- `key R`:  over ·  then · onte · -over · 或利用 ·  quite · 毛细血管 · 论坛上  *(init: iter · -dependent · trak · уг · 的另一)*
- `key R_z`:  garner · Over ·  over ·  Forty ·  yang · -over · 论坛上 · 颇有  *(init: -dependent · 的关键 ·  wondering · .com · 前要)*
- `query S`:   · \n ·  " · “ · . · \n\n · - · "  *(init:   · \n · . · ên · I)*
- `query S_z`: an · a · u · { · el · \\",\\" ·   · 0  *(init: ên · AILS ·  ); · I · asier)*
- `query R`:  \\" · \\" · ____ · 自个 · e · \\n · ifest · 验  *(init:  whom · 姓 ·  himself · 无影 ·  who)*
- `query R_z`:  \\" · 自个 ·  neces · _indx · \\" · \\n ·  ie · 不开的  *(init:  blogger ·  Leer ·  whom · Leer · ibold)*

**Top keys:**

- back casting"...and your point being? Just glimps⟪ing⟫ over your
-  is where this condition gets its name. The G⟪NS⟫, H
- admins about a VPN connection.⏎⏎share¦im⟪prove⟫ this answer
-  programs into teaching positions. But the barriers facing older⟪ students⟫ of color
-  library, which has some features missing in php stat⟪d⟫ard IM
- ⏎⏎⏎I still don't get this. Fitz made⟪ accommodations⟫ with the
- imaging data.⏎⏎“We’re still creating new⟪ sections⟫ of this
- , just how vacuous the surface the inside of⟪ IKEA⟫ furniture is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  width of the resulting trace, as the⟦ latter⟧  →   with changes in width of the⟪ resulting⟫ trace  (0.17, h1)
-  and individual foot-dragging--not⟦ to⟧  →   foot-dragging--not⟪ to⟫ mention  (0.31, h1)
-  and reminiscent, I burrp, I⟦ mean⟧  →   and reminiscent, I burrp⟪,⟫ I  (0.38, h1)
- There was something in the smoke. Not⟦ really⟧  →   be absorbed.⏎There was⟪ something⟫ in  (0.14, h1)
- away climate change, we'd need to⟦ do⟧  →   not to suggest that insulating⟪ a⟫ few  (0.71, h1)
-  Stephanie respond with a flippant "⟦y⟧  →   little recourse but to ask "⟪are⟫ you  (0.44, h1)

#### L7 kv0 c22 (head h0) — work 0.010, rate 0.421 | cos(k, init)=0.32, cos(q, init)=0.54, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n · \t\t\n\t\n ·         \n        \n        \n ·                     \r\n ·         \r\n        \r\n  *(init: \r\n\t\t\r\n · 和专业 ·                     \r\n · numberOf ·  Soo)*
- `key S_z`: ・・ · ・・・・ · 等工作 · 等活动 · 并不代表本网 · 而且也 · \t\t\t\t\r\n · _Parameter  *(init: aniel · _noise · 専門 · 穿着 ·  underwent)*
- `key R`: 敏 · 干的 · 等等 · orian · 怀 · orph · occup · .MM  *(init: andel ·  Cros ·  mote · atis · 感受一下)*
- `key R_z`: 敏 · 等等 · orian · .MM · .Authentication · professional · :title · .Alignment  *(init:  Cros ·  GOP ·  mote · /photos · 感受一下)*
- `query S`:   · \n ·  " · “ · . · 禁 · " · \n\n  *(init:   · \n · 知乎 · . · 禁)*
- `query S_z`: ()). · }}, ·  ]. · uche · ()]. ·  ""). · >). · ()),  *(init:  ""). · 然而 · _none ·  "). ·  ].)*
- `query R`:  accordingly · otra ·  recent · 置顶 · oten · ,,,, · uß · ofile  *(init:  *" · *" ·  AMA · ↓↓ ·  accordingly)*
- `query R_z`: ,,,, · Having · uß · 置顶 ·  consequently · 定期进行 ·  recent ·  hypnot  *(init: *" ·  AMA · :" · "There ·  *")*

**Top keys:**

-  works. It's what we're used to."⟪⏎⏎⟫The Mart
-  radiation for black holes of stellar mass or greater.⟪⏎⟫Objects whose
- , reproduction, shelter, and protection from enemies.⟪⏎⏎⟫He also
- -time, fully integrated component of the Canadian Army.”⟪⏎⏎⟫Currently the
-  and much more diverse, even in our Island.⟪⏎⏎⟫GV-
-  a way that was interpretable,” said Moses.⟪⏎⏎⟫The researchers
-  the team's 5.05 ERA.⟪⏎⏎⟫How did
-  Fitzgerald’s requests without revealing sources or violating confidentiality.⟪⏎⏎⟫Doesn

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  usually live into adolescence or early adulthood.⟦⏎⏎⟧  →   into adolescence or early adulthood.⟪⏎⏎⟫M  (0.30, h0)
-  the characterizations and spelling the age.⟦⏎⏎⟧  →  izations and spelling the age.⟪⏎⏎⟫Low  (0.76, h0)
- , can cause serious complexes in males.⟦⏎⏎⟧  →   cause serious complexes in males.⟪⏎⏎⟫de  (0.63, h0)
-  the companies direct costs would decrease significantly.⟦⏎⏎⟧  →   direct costs would decrease significantly.⟪⏎⏎⟫Overall  (0.57, h0)
-  at the center of our Milky Way.⟦⏎⏎⟧  →   of stellar mass or greater.⟪⏎⟫Objects  (0.32, h0)
-  the replicate the wiring of the brain.⟦⏎⏎⟧  →   the wiring of the brain.⟪⏎⏎⟫PIC  (0.44, h0)

### L7 kv1

#### L7 kv1 c223 (head h7) — work 0.021, rate 0.487 | cos(k, init)=0.37, cos(q, init)=0.14, cos(k, q)=-0.20

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n ·         \r\n        \r\n ·                     \r\n ·         \n        \n        \n ·  relent  *(init:  tine ·                 \n\n · 楊 · ５ · ’y)*
- `key S_z`: \tlogging ·  και · \t\t\t\t\r\n · ・・・・ · \r\n\t\t\r\n · ・・ · \t\t\t\t\t\r\n · 有了很大的  *(init:  '', · 楊 · liy ·  :\\ ·  suits)*
- `key R`:  Blasio · 。“ · odore · &apos · 公允 ·  anon · \n                        \n · ）、  *(init: ighed · ypo · ahead ·  nonetheless · ”:)*
- `key R_z`: (ids ·  Blasio · 。“ · (messages · (inputs · (ticket · (room · 公允  *(init: MEM · 也可 · ighed · 也可能 · 為)*
- `query S`:   ·  " · “ · \n ·  pornstar · 慰 · . · 禁  *(init: 其二 · 生地 · 葵 · 翠 · iring)*
- `query S_z`: 何地 · 学府 · precedented · .newaxis · 幸 · 即使是 · 无人 · 前所未  *(init: 成绩 · 珍品 · 平整 · 其二 · 抽屉)*
- `query R`:  ___ · ( · (n · ! ·  ____ ·  ! ·  _____ · ____  *(init: _____ · ois · ounce · tribute · 万起)*
- `query R_z`: (n ·  ! · ! · ( · 以人为本 · CRYPT ·  ___ · _delivery  *(init: 人会 · 也存在 · 就会 · 她会 · 会以)*

**Top keys:**

-  facing older students of color from impoverished backgrounds, frequently⟪ with⟫ their
-  its emphasis on psychology (personality) and to⟪ an⟫ aversion
-  the leak? Your house shouldn't be⟪ any⟫ different.
- ’re still creating new sections of this technology, but⟪ so⟫ far we
- , and all were viable just to run, not⟪ to⟫ actually compete
-  disparage the animal rights movement, but just to⟪ be⟫ completely honest
-  next year) or even first base.⏎⏎That⟪ being⟫ said,
-  is nothing but a new coat of paint if it⟪ is⟫ not informed

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Rogov et al. preferred a bil⟦ater⟧  →  ⟪Recently⟫,  (0.67, h4)
-  amphipathic helix in B⟦rl⟧  →  ⟪•⟫ E  (0.70, h4)
-  {10.1517⟦1⟧  →  ⟪@⟫article  (0.56, h7)
- ⏎Number of Pages : 97⟦9⟧  →  ⟪Read⟫ The  (0.52, h6)
-  tool (1). First, since all⟦ living⟧  →  ⟪⏎⏎⟫Volume  (0.63, h4)
-  Mar, a 36-year-old⟦ hom⟧  →  ⟪Despite⟫ disaster  (0.59, h4)

#### L7 kv1 c182 (head h5) — work 0.010, rate 0.424 | cos(k, init)=-0.08, cos(q, init)=0.01, cos(k, q)=-0.69

**Lens reads (trained; init in parentheses):**

- `key S`:   ·  ( · \n · ( · - · \n\n ·  \n ·   \n  *(init: ADM ·  Priv ·  Pays · REM ·  Ones)*
- `key S_z`: – · 以及 · 心里 · 而是 · 一概 · 引进 · 俺 · 新人  *(init:  Called ·  ONE ·  ADD ·  TOTAL · -One)*
- `key R`: ‑ ·  \\" · \\"\\ · \\'\\ · \\" · 事 · ?\\ · 丈  *(init: -State · -M ·  Regards · rave · -Col)*
- `key R_z`: ･ · \\"\\ ·  \\" · ymoon · 迎春 · 事 · ・ ·  \\  *(init: -M ·  Zen · -In · -State ·  ONE)*
- `query S`: :The ·  “[ · ?... ·  “… · :... · amaha · ’T ·  ‘’  *(init:  BOTH ·  FULL · aning ·  COMPLETE · fulness)*
- `query S_z`:  “… · ?... · :The · 'name · ="\'+ · 可以讓 · :`~ · REFERENCES  *(init: ONENT ·  COMPLETE ·  Missing ·  Utility ·  BOTH)*
- `query R`:  over · over · 气和 · -over · \n                \n · ”… · ― ·  then  *(init: -Day · -Time · uche · Five · 吃醋)*
- `query R_z`:  over · …. · ― · Xem · Over · -over ·  thats · over  *(init: Five ·  COMPLETE ·  Putting · _USERS ·  MY)*

**Top keys:**

-  and you donor have the means to have it fixed⟪ or⟫ renovated,
- . Should Scotland be an independent country? Yes or⟪ No⟫? Except
-  show⏎⏎Let me quickly tell you why Indian Idol⟪ is⟫ becoming such
-  ×⏎⏎I want to transfer Full amount of data⟪(⟫All sub
- 67 ratings and⏎198 reviews &⟪ complaints⟫.⏎⏎
-  of campaign finance is again dominating the political conversation.⟪ The⟫ Social Science
- PS III), also known as Sanfilippo syndrome⟪,⟫ is a
-  art blogs have become vital spaces of discussion, debate⟪,⟫ deliberation

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  because you have hundreds of email accounts and⟦ going⟧  →  ⟪Take⟫ the  (0.11, h5)
-  breakdown of large sugar molecules called glycos⟦amin⟧  →  ⏎⏎Mutations in the G⟪NS⟫,  (0.10, h5)
-  the revisions, saying the “army⟦ found⟧  →  ⟪Female⟫ politicians  (0.06, h5)
-  the questions seem much more fundamental, and⟦ much⟧  →  ⏎⏎For me the questions seem⟪ much⟫ more  (0.60, h5)
-  more attention to where the money goes and⟦ what⟧  →  , researchers paying more attention to⟪ where⟫ the  (0.85, h5)
-  to any more risk than regular day-to⟦-day⟧  →   the use of egg whites in⟪ cocktail⟫ recipes  (0.23, h4)

#### L7 kv1 c240 (head h5) — work 0.009, rate 0.570 | cos(k, init)=0.08, cos(q, init)=0.21, cos(k, q)=+0.56

**Lens reads (trained; init in parentheses):**

- `key S`: …the · (resultado · ('<? · 版下载 · 的樣子 · :The · \r\n\t\t\r\n · 向记者  *(init: 水的 ·  Keller ·  hyper ·  layer · 天元)*
- `key S_z`: =\'"+ · 但是他们 · (resultado · 一般都会 · ,'% · “When · 的樣子 · ('<?  *(init: 水的 ·  layer ·  Keller ·  primes ·  hyper)*
- `key R`: \n                \n · ately · \n      \n · 目不 · -over ·  over · "]} · "]:  *(init: amet ·  layer · ESIS ·  mineral · 多层)*
- `key R_z`: \n                \n · Over · "]} ·  Inspired · Exc · xbe · .ttf · \n      \n  *(init: amet ·  USP ·  mineral · ESIS ·  Auditor)*
- `query S`:  “[ ·  enim · quam · 'RE · bash · .gov · amaha · :>  *(init: 文件系统 ·  Cemetery · Located · 渗出 · /fonts)*
- `query S_z`: :... ·  enim · 'RE · ?... · "type ·  “[ · "When · REFERENCES  *(init: Located ·  Cemetery ·  ipsum · 磁盘 · 文件系统)*
- `query R`:  thats · over · 气和 ·  nonetheless · onte ·  garner ·  everytime ·  over  *(init: alled · 瑜 ·  mountains · 四层 · 和水)*
- `query R_z`:  thats ·  garner ·  over · .You ·  nogle · (go · over ·  everytime  *(init:  mountains · alled ·  primordial ·  Auditor · auh)*

**Top keys:**

-  library, which has some features missing in php stat⟪d⟫ard IM
-  and female soldiers.”⏎⏎Rabbi Eli Sad⟪an⟫
- DP regularly. If you're not on the network⟪ check⟫ with your
- 2591.html}, eprint = {⟪http⟫://www
-  car leaked, would you shrug your shoulders and⟪ fill⟫ it more
- ungyangon for her ration of rice.⏎⏎⟪Ko⟫ Zaw Min
-  a trace-making individual do not correlate with changes in⟪ width⟫ of the
- armed livestock. 5. Fails toha⟪ag⟫andsons

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  recommended that nurses receive undergraduate education and other⟦ comprehensive⟧  →   also recommended that nurses receive undergraduate⟪ education⟫ and  (0.27, h5)
-  not automatically make one supportive of students or⟦ their⟧  →   not automatically make one supportive of⟪ students⟫ or  (0.89, h5)
-  of the resulting trace, as the latter⟦ is⟧  →   in width of the resulting trace⟪,⟫ as  (0.33, h5)
-  and fill it more often or would⟦ you⟧  →   on your car leaked, would⟪ you⟫ shr  (0.52, h5)
-  navigate, what information it presents, and⟦ whether⟧  →   landing page is to navigate,⟪ what⟫ information  (0.23, h5)
-  They aren't tough to do, and⟦ no⟧  →   are the previous. They aren⟪'t⟫ tough  (0.23, h5)

#### L7 kv1 c79 (head h6) — work 0.009, rate 0.403 | cos(k, init)=0.34, cos(q, init)=0.53, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`: ## · ### ·  McCain · bast · ↓↓ · ##### · ntag · ####  *(init:   ·  " · " · . · s)*
- `key S_z`: (conn ·  following · _assoc · <<< · '}} · (prop · "}} · _BATCH  *(init: aign · :", · :" · ": · ity)*
- `key R`:  each · 区别 ·  bureaucr · elder · ъ · ropri · $: · oke  *(init: rador · 不应 · 理事 · úa · 不应该)*
- `key R_z`: subsection · SECTION · 区别 · ropri ·  EACH · $: · section · _Ch  *(init: 不应 · 应该 ·  CRT ·  Should · Should)*
- `query S`:  pornstar · s · ventus · ottenham ·   · enticator · ** · 本命  *(init:  Gér ·  Jae · “All ·  Huffington · 版下载)*
- `query S_z`:  apologize ·  Brenn · assar · evity · 见状 · 筋膜 ·  Burnett · 连心  *(init: “My ·  Craig ·  Ángel · =” · .asp)*
- `query R`: ed · assar · ↓↓ · y · DED ·  hypothesis · * · 每位  *(init:  indeed · 吸睛 · : · egy · onian)*
- `query R_z`: assar · ed · ↓↓ · DED · y ·  hypothesis · alyze · 如何才能  *(init: > · : · 吸睛 ·  pygame · =")*

**Top keys:**

-  ideological state.⏎⏎Divination of Temporal Power⟪⏎⏎⟫During this
-  Paradox of Professionalism in Inner-City Schools⟪⏎⏎⟫Darling
-  Types of People You Meet On The Monon.*⟪⏎⏎⟫1.
-  by the editor to define and explain each disorder.)⟪⏎⏎⟫The term
-  Feb 4th, 2021⟪⏎⏎⟫0:
-  Abcede, Senior Editor/Tobacco, CSP⟪⏎⏎⟫Jim Fisher
- Gandhi, the patron saint of misogynists⟪⏎⏎⟫This article
- ⏎Photo: Charlie Riedel (AP)⟪⏎⏎⟫New research

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- iam Alster/Flash90)⟦⏎⏎⟧  →  Israel Defense Forces/Flickr)⟪⏎⏎⟫Female  (0.24, h6)
-  brings the brain to life like never before⟦⏎⏎⟧  →   the brain like never before.⟪⏎⏎⏎⟫At  (0.31, h6)
- berian Settlement of Puig Castellar⟦⏎⏎⟧  →   Settlement of Puig Castellar⟪⏎⏎⟫I  (0.69, h5)
- act the established bureaucratic and ideological state.⟦⏎⏎⟧  →  eral” instead of socialist.⟪⏎⏎⟫A  (0.24, h5)
- .⏎⏎share¦improve this answer⟦⏎⏎⟧  →  share¦improve this answer⟪⏎⏎⟫You  (0.25, h6)
- illy fuccillo biography usain bolt⟦⏎⏎⟧  →   a report and a research paper⟪⏎⏎⟫S  (0.22, h6)

### L11 kv0

#### L11 kv0 c42 (head h1) — work 0.033, rate 0.466 | cos(k, init)=0.45, cos(q, init)=0.40, cos(k, q)=-0.03

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n ·         \r\n        \r\n · \t\t\n\t\n ·         \n        \n        \n ·                     \r\n  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n · ('<?)*
- `key S_z`:     \t  ·  και · \t\t\t\t\r\n · \tnet · \t\t\t\t\t\r\n · \r\n\t\t\r\n · \tdev · \t\t\t\r\n  *(init: _cm · (cm · _CM · Um ·  UF)*
- `key R`:  meantime ·  >", · "): · “These · “Our · ）， · gado · arlo  *(init: 区 · 门上 · 满怀 · 貌 · 地上)*
- `key R_z`: “No · 讀書 · ”) · (payment · 将她 ·  quas · “That ·  >",  *(init: 门上 · 結婚 · 织物 · /tcp ·  מ)*
- `query S`:  pornstar · 感十足 · .exports · ventus · opathy ·  Gundam · bows · 火烧  *(init: 物语 ·  pornstar · uzu · avery · orum)*
- `query S_z`:  FUNCTIONS · 中学校 · innovation · FIXME · 驱动程序 ·  thème · 政策性 ·  THEME  *(init: 全书 · 工作 · 外汇 ·  TOUR · 虎)*
- `query R`:  of · .hstack ·  goog · 'd · Virtual · -switch · oft ·  that  *(init: rch · 'd · meric · patibility · port)*
- `query R_z`: Virtual · "It ·  als · .hstack · ,it ·  goog ·  of · 的创新  *(init: patibility · 'd · intera · EVENT · meric)*

**Top keys:**

-  all options -- I could be wrong, but I⟪ wouldn⟫'t bet
- 00) or slipping (1 in 6⟪,⟫50
-  certainly something that we try to teach students. It⟪’s⟫ not enough
-  brain.⏎⏎PIC BY TYLER ARD/C⟪AT⟫ERS NEWS
- , but just to be completely honest. At the⟪ same⟫ time,
-  on professional values should be planned for nurses. It⟪ is⟫ also recommended
-  everyone had their own zoning and ordinances. In St⟪.⟫ Louis,
- !⏎⏎⏎Saturday, November 8, 2⟪0⟫14

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , bid/ask vs. trades,⟦ order⟧  →  ⟪Take⟫ the  (0.91, h1)
-  government, which has already deployed planes to⟦ Eastern⟧  →  ⟪Canadian⟫ high  (0.82, h1)
- Shake some Action – Flamin’⟦ Gro⟧  →  ⟪Say⟫ it  (0.93, h1)
-  McCrae - as well as Herman⟦ H⟧  →  ⟪Patrick⟫ Lee  (0.91, h1)
-  favorite genre to read?⏎Definitely⟦ young⟧  →  ⟪This⟫ blog  (0.94, h1)
- on, amantadine, anti⟦-v⟧  →  ⟪Thursday⟫,  (0.89, h1)

#### L11 kv0 c98 (head h1) — work 0.018, rate 0.522 | cos(k, init)=0.29, cos(q, init)=0.22, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · …the · \t\r\n\t\r\n ·  relent ·                     \r\n · (resultado  *(init: \r\n\t\t\r\n ·  neighb · 版下载 · ].' ·  nfl)*
- `key S_z`: .Validation · …the · 當初 · \t\t\t\t\t\r\n · \r\n\t\t\r\n ·  sophistic · 那時 · 而且还有  *(init: 給你 · 讲解了 ·  :\\ ·  dici ·  Sinh)*
- `key R`: \n   \n · \n      \n · ena · redd · ?): · 。“ · \n  \n · \n\n\n\n\n\n\n\n\n\n  *(init: \n\n · rather · enthe ·  \n\n ·  actually)*
- `key R_z`: \n   \n · redd · (edges · 貼心 · (records · (asset · 压抑 · 。“  *(init: \n\n · 维多利亚 ·  actually · Vic · actually)*
- `query S`:   · “ ·  " · \n · . · " ·  `" · s  *(init: hh · rh · NSS · éch · rb)*
- `query S_z`: Hub · $$ ·  $$ · ,,, · hub · ##### ·  bisa · qs  *(init:  Nx · Hz · unsch · hh · HZ)*
- `query R`: $ · 的那样 · 一斑 · avers ·  muk · ERS ·  naw · unting  *(init: (es · rd · rb · how · ám)*
- `query R_z`: $ ·  muk · 的那样 · _e ·  opposed · MES · 沂 ·  mg  *(init: rd · rb · hh · (es · "h)*

**Top keys:**

-  = {http://www.jhpr.ir/article⟪_⟫
- DC connections locally.⏎⏎share¦improve this⟪ answer⟫⏎I
-  need, at what frequency.⏎⏎share¦im⟪prove⟫ this answer
- 2016. (Miriam Alster⟪/⟫Flash9
-  to side to maintain balance and well, to be⟪ blunt⟫, whatever
-  second factor is simple to identify, but more complex⟪ to⟫ address.
- PIC BY TYLER ARD/CATERS NEWS⟪:⟫ The Pref
-  the frame, I marked the holes with a pen⟪.⟫⏎⏎Black

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- http://www.jhpr.ir/article⟦_⟧  →  www.jhpr.ir/article⟪_⟫9  (0.47, h3)
- 2) combine 3 months forecasting and⟦ back⟧  →  ⟪Take⟫ the  (0.93, h1)
- ⏎⏎Powerd by University at Albany,⟦ SUN⟧  →  ⟪2⟫0  (0.84, h1)
-  of the recipe, providing unmatched texture and⟦ mouth⟧  →  ⟪Written⟫ by  (0.95, h1)
-  toward clarifying existing rules.⏎⏎Z⟦ion⟧  →  ⟪Female⟫ politicians  (0.90, h1)
-  power of conventional methods such as pulsed⟦-field⟧  →  ⟪⏎⏎⟫Volume  (0.87, h1)

#### L11 kv0 c30 (head h1) — work 0.017, rate 0.499 | cos(k, init)=0.30, cos(q, init)=0.21, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\t\n\t\n · 其他媒体 · #plt · \t\t\t\t\t\r\n · 外型  *(init: 阳 · 丘 · quam · yclic · amic)*
- `key S_z`: (Form · 那時 · _FEED · 也相当 · 的能力和 · 极大地 · @section · \t\t\t\t    *(init: nico · 阳 · 蜜桃 · ピ · yam)*
- `key R`: oned · .): · gina · ame · zier ·  nonetheless · -ra · hard  *(init: 或与 · rels · ‑ · 扬的 · ding)*
- `key R_z`: oned · (PARAM · gina · -ra ·  disability · hard · 大学毕业 · 还是没有  *(init: -P · 扬的 · .p · 八卦 · /P)*
- `query S`:  pornstar · 火烧 · ctl · .gov ·   · reds · ventus · czyk  *(init: VIC · iac · iap · yip · 琦)*
- `query S_z`:  Comic · 可调 · 铃 ·  Cup ·  Bell ·  Sound ·  Mum ·  Pow  *(init:  Pik · VIC · iap · yip · pic)*
- `query R`: -based · 对那些 · zman · isz · ly · rer · tered · *</  *(init: ictured · uations · 一动 · uating · ropolitan)*
- `query R_z`:  theatre · -based ·  analyst ·  director · ación ·  Theatre · CAN · _CF  *(init: uations · uating · 一动 · ropolitan · uator)*

**Top keys:**

-  it a bit later. Basically, it's a⟪ measure⟫ of how
- ?⏎⏎David Brady⏎David Brady⏎Brady⟪:⟫ We knew
- attings cover letter ymca of formatting cover⟪ letter⟫ ym
- .⏎⏎PIC BY TYLER ARD/CAT⟪ERS⟫ NEWS:
- 5, 2016. (Mir⟪iam⟫ Alster
-  in the hard hit delta has been made all but⟪ impossible⟫. The
- admins about a VPN connection.⏎⏎share¦im⟪prove⟫ this answer
-  all artwork occupations end not long before it begins to⟪ rain⟫. In

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , I will recommend using PEAR's⟦ Net⟧  →  ⟪Take⟫ the  (0.85, h1)
-  the proteostasis failure. ⏎⏎⟦My⟧  →  ⟪•⟫ E  (0.81, h1)
-  data provider, contact us.⏎Cur⟦riculum⟧  →  ⟪Sample⟫ Selector  (0.86, h1)
-  a mathematically defined surface called an⟦ event⟧  →  ⟪Saturday⟫,  (0.95, h1)
-  have the luxury of being single-issue⏎⏎⟦L⟧  →  ⟪V⟫eg  (0.89, h1)
-  so)⏎⏎As the production began with⟦ Mark⟧  →  ⟪Jul⟫ius  (0.86, h1)

#### L11 kv0 c192 (head h2) — work 0.009, rate 0.421 | cos(k, init)=0.43, cos(q, init)=0.76, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\r\n\t\r\n · ６ · ５ · =<? · \t\t\t\t\r\n · \x19 ·  î  *(init: fdf · bridge · thed · dex · shake)*
- `key S_z`: ％ · -% · _sq · ５ ·  ना · 十几 · 有一半 ·  î  *(init: fdf · Bridge · .bridge · 大桥 · dex)*
- `key R`: 这个数字 · 左右的 · 以上的 · ocas · 出头 · ish · ragen · estring  *(init:  range · (range · range · 显著的 · rd)*
- `key R_z`: 左右的 · 这个数字 · 以上的 ·  cents · ocas · 赤 · 出头 · 适中  *(init: (range · 显著的 ·  range ·  whistleblower ·  Wissenschaft)*
- `query S`:   ·  pornstar · ventus · 1 ·  Raider ·  " · “ · opathy  *(init:  relent · \r\n\t\t\r\n · =<? ·  [… · 出奇)*
- `query S_z`: 占总 · 占了 ·  Livingston · 估值 · 不少于 ·  Summit · 定义为 · 占到  *(init: 不少于 · 也不过 · 总数的 · 维持在 · 比他)*
- `query R`: 9 · 8 · 5 · 6 · 7 · 3 · 0 · 約  *(init: 9 · 5 · 0 · 7 · 6)*
- `query R_z`: 9 · 8 · 6 · 5 · 7 · 大约有 · 約 ·  ~  *(init: 9 · 大约有 · 8 · 6 · 3)*

**Top keys:**

-  reach a height of 35-5/⟪8⟫” when
-  Market Paperback⏎Number of Pages : 97⟪9⟫ Pages⏎
-  ranges from 1.1 to 1.⟪3⟫ millimeters
-  combined is 1 in 70,0⟪0⟫0 newborn
- visiae. eLIFE. 43⟪ pages⟫.⏎
-  of a black hole of more than 4 ⟪million⟫ solar masses
-  state that only 1 in 20,⟪0⟫00
- ated beds is estimated at ca. 55⟪5⟫ Ma.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  from 1.1 to 1⟦.⟧  →  opes ranges from 1.⟪1⟫ to  (0.64, h2)
-  from accidental drowning (1 in 1⟦,⟧  →  1 in 20,⟪0⟫0  (0.40, h2)
-  level, covering an area of 5⟦,⟧  →   covering an area of 5⟪,⟫0  (0.33, h2)
-  tall, leaving me with a difference of⟦ ⟧  →   TV unit was 10⟪”⟫ tall  (0.36, h2)
- .N. estimates that at least 1⟦.⟧  →   than 60,0⟪0⟫0  (0.23, h2)
-  revenues,3 and drawing 57⟦.⟧  →   indirectly supporting 204⟪ million⟫ jobs  (0.48, h2)

### L11 kv1

#### L11 kv1 c117 (head h5) — work 0.016, rate 0.475 | cos(k, init)=0.34, cos(q, init)=0.27, cos(k, q)=-0.12

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n ·  relent ·                     \r\n · …the · (resultado  *(init:         \r\n\r\n · \t\t\t\t\r\n · \r\n\t\t\r\n · …the · \t\r\n\t\r\n)*
- `key S_z`: \t\t\t\t\r\n · \t\t\t\t\t\r\n · .Validation ·     \t  · 而且还有 ·  και · \tdev · \r\n\t\t\r\n  *(init:  ‘’ ·  scraped ·  horses ·  tum ·  broken)*
- `key R`:  "]" · \n   \n · \n \n · \n                \n ·  vice · ]¦ · 行文 · dep  *(init: 9 · 行 · ère · 行文 · IEL)*
- `key R_z`: (inp ·  "]" · \n        \n · “All · \n \n · (samples · dep · (feed  *(init: 9 ·  Ouv · IEL · 7 · (node)*
- `query S`:  pornstar ·  creampie · ventus ·  Gundam ·  Blowjob · avanaugh ·  handjob ·  backpage  *(init: “ ·  pornstar ·  " ·   · ington)*
- `query S_z`: vrolet · 尝不是 · 丰田 · حميل · ifton ·  legalize · 中国汽车 ·  adipiscing  *(init: !-- · acon · 腹 · istro · aceous)*
- `query R`:  and · atro · itched ·  nonetheless · 元以下 · 渍 · itches ·  anthrop  *(init:  ordinal · oref · 可实现 · etermin · 勤奋)*
- `query R_z`:  and · /f · 渍 · atro ·  και ·  TN · stamp ·  stakeholders  *(init: 可实现 ·  corte · oref · 可以实现 · Cpp)*

**Top keys:**

-  all options -- I could be wrong, but I⟪ wouldn⟫'t bet
- . I think I mentioned this before, but it⟪'s⟫ like one
-  very companies, who were responsible for his troubles.⟪⏎⏎⟫The Foreign
-  you're going to be a family restaurant. It⟪'s⟫ not just
-  politicians accept this condition as natural. Indeed, it⟪ is⟫ their primary
-  time, because they taste better, are healthier,⟪ and⟫ are ridiculously
-  English heaven.⏎⏎Sacrifices - section⟪ by⟫ section⏎⏎
- ’re still creating new sections of this technology, but⟪ so⟫ far we

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  hospitalization may be necessary for intra-⟦ven⟧  →  ⟪Select⟫ Page  (0.55, h5)
-  are a sudden surprise to find out you⟦ are⟧  →  ⟪Have⟫ you  (0.55, h4)
-  (true to his Jain philosophy of inward⟦ly⟧  →  ⟪Thursday⟫,  (0.54, h5)
- ⏎⏎Thanks lovelies!⏎⏎⏎Saturday⟦,⟧  →  ⟪This⟫ blog  (0.74, h5)
-  Convenience Stores)⏎⏎Jim Fisher⏎⏎HO⟦UST⟧  →  ⟪What⟫ Are  (0.72, h5)
-  critics of German-imposed austerity might beg⟦ to⟧  →  ⟪Scott⟫ish  (0.49, h5)

#### L11 kv1 c245 (head h5) — work 0.013, rate 0.521 | cos(k, init)=0.18, cos(q, init)=0.39, cos(k, q)=-0.05

**Lens reads (trained; init in parentheses):**

- `key S`:   · . · \n · \n\n · , · : · 1 · 2  *(init: \r\n\t\t\r\n ·                     \r\n · \t\t\t\t\r\n ·         \r\n\r\n ·         \n        \n        \n)*
- `key S_z`: 。 · with · \u3000 ·  a · \xa0\xa0 ·    ·  \t ·  with  *(init: 的状况 · 的义务 · 的部位 ·  । · ?q)*
- `key R`: USES · yla · 日下午 · arno · ）、 · ça · abu · fully  *(init:  ** · ilson · etheless · vera · vana)*
- `key R_z`: USES · yla · 日下午 · Gb · arno · 施工 · Ja ·  felt  *(init: ilson · 动用 · vana ·  Jenna · 贷款的)*
- `query S`:   · \n ·  " · “ ·  pornstar · . ·  “ ·  `"  *(init:   · \n · lest · . · 功德)*
- `query S_z`: 构建 · -{ · 默认 · 岭 · 空的 · 意图 · udit · 设置的  *(init: zug ·  gloss ·  oblivious · 引用 ·  引用)*
- `query R`: 什么的 · ekar · udan · 岭 · 运会 · phas · zug ·  whose  *(init: zug · prud · 阅读全文 · 琦 · oglio)*
- `query R_z`: 领军 ·  boss ·  IDS · 岭 · 因为她 ·  SS · udan · ekar  *(init: zug · 那么我们 · 阅读全文 · Gol · 了你的)*

**Top keys:**

- , executive vice president at Technomic. "Certainly⟪,⟫ price point
-  healthier, and are ridiculously easy to make. But⟪,⟫ I am
-  surface the inside of IKEA furniture is. As soon⟪ as⟫ the bit
-  mousse and meringues were also victims. But⟪,⟫ it doesn
-  in school and finish a high school degree. Certainly⟪ "⟫foundations
-  receive undergraduate education and other comprehensive studies. In order⟪ to⟫ achieved a
-  in retaining energy than supplying energy. If⟪ the⟫ gas tank
-  about. Always the people are the same, and⟪ when⟫ one convers

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 04) "found that 7⟦0⟧  →  04) "found that⟪ ⟫7  (0.34, h5)
-   • Hiya Claire, I am⟦ by⟧  →   Hiya Claire, I am⟪ by⟫ no  (0.49, h7)
-  well as costs. This lead to a⟦ decrease⟧  →   as costs. This lead to⟪ a⟫ decrease  (0.31, h7)
-  end of school-based athletic games. "⟦The⟧  →   school-based athletic games. "⟪The⟫ award  (0.40, h7)
-  imapsync. If you spend some⟦ time⟧  →   like imapsync. If⟪ you⟫ spend  (0.31, h5)
-  middle level. In this light, it⟦ can⟧  →  .05). Conclusion:⟪ The⟫ professional  (0.14, h5)

#### L11 kv1 c199 (head h4) — work 0.010, rate 0.412 | cos(k, init)=0.49, cos(q, init)=0.80, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\t\n\t\n ·  relent · \t\r\n\t\r\n · 版下载 · RecognitionException  *(init:  Saudis · 原因就是 · 台大 · ～～ · (XML)*
- `key S_z`: +'& ·  Saudis · \t\t\t\t\t\r\n · \r\n\t\t\r\n · .Validation · RecognitionException · _Find · 并不代表本网  *(init: 请登录 · 儲存 · 升级到 · _xml · 台大)*
- `key R`: 又名 · 又称 · ®, · 又叫 · 》 · 这是一种 · fication · bord  *(init: 距 · anner · 作为一个 · 又称 · ál)*
- `key R_z`: 又名 · 又称 · .gallery · landscape · rella · ()!= · (height ·  что  *(init: _store · (distance · xde · 又称 ·  unacceptable)*
- `query S`:   ·  " ·  pornstar · “ · ventus ·  `" · \n · hood  *(init:   ·  pornstar ·  " · “ ·  `")*
- `query S_z`:  religious ·  Devices · 居家 ·  ceremonial · 宗教 ·  dog · devices · 制造业  *(init:  spells · 美国的 · 小时候 · abetes · 业务)*
- `query R`: known · 保证 · hiba · ebra · 的保证 · 的叫 · 菅 · ENCY  *(init: {' · 典禮 · ** · pv · opies)*
- `query R_z`: known · 保证 · 的保证 · 菅 · called · 太子 · 的叫 · 伝  *(init: 典禮 · 合同的 ·  pv ·  nv · 保证)*

**Top keys:**

-  Soldier" (a setting of the poem by Rupert⟪ Brooke⟫).⏎⏎
-  under the influence of a Uranus transit. When⟪ Uran⟫us strikes
-  these was Functionalism. Bronislaw Malin⟪owski⟫ was a
-  of which reached 5 cm, from the Ed⟪iac⟫aran K
- 6⏎⏎Twenty-Nine Medical Causes of “Sch⟪izophren⟫ia”
- 5% of the males I see.⏎⏎Title⟪ IX⟫ happened between
-  (MPS III), also known as Sanfil⟪ippo⟫ syndrome,
- , but it's like one big, ongoing Out⟪lander⟫ movie or

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the higher your ad rank.⏎ ⟦ •⟧  →   of that sorting system is Ad⟪ Rank⟫.  (0.46, h7)
-  with the Civil Rights Act of 1⟦9⟧  →   males I see.⏎⏎Title⟪ IX⟫ happened  (0.51, h4)
- ecomastia is a benign hyperplasia⟦ of⟧  →   inverted⏎⏎types of gynecom⟪astia⟫ breast  (0.70, h7)
-  Soya Isoflavones are derived⟦ from⟧  →  S⟪oya⟫ Iso  (0.28, h7)
-  escape were first considered in the 1⟦8⟧  →  1⏎⏎Black Hole⏎⏎A⟪ black⟫ hole  (0.27, h4)
-  for making enzymes involved in the breakdown of⟦ large⟧  →  muc⟪opol⟫ys  (0.14, h7)

#### L11 kv1 c253 (head h5) — work 0.010, rate 0.551 | cos(k, init)=-0.02, cos(q, init)=0.17, cos(k, q)=-0.21

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · …the · (resultado · \t\t\t\t\r\n · ('<? · “When ·  relent ·  sophistic  *(init: 并不代表本网 · 其他媒体 · 自然而 · 让更多的人 · 让广大)*
- `key S_z`: ‘s · “How · 也是很 · 还处于 · 都有所 ·  anden · 还很 · ’av  *(init:  Detective · 宣读 ·  chiropr ·  handheld · _PHASE)*
- `key R`: ”… ·  ‘ ·  “[ · ikir · <strong · 关系到 · 成本低 · \n   \n  *(init: ”; · ought · isht · 謳 · acom)*
- `key R_z`: ”… · (bl ·  ‘ ·  freder ·  “[ ·  skype ·  paypal · -slide  *(init:  limb · osat · 謳 · .kr · ;a)*
- `query S`:   ·  " · “ ·  pornstar · \n · . ·  `" ·  “  *(init:   · \n · “ ·  " ·  “)*
- `query S_z`: 者和 · .*, · ções · *", · _", · ها · _( · ât  *(init:  ($ ·  (“ ·  (" ·  ([ · .*()*
- `query R`: 相反 · ‑ · éria ·  negatively · áo · óf · ozo · år  *(init: 孚 · 汀 · ajo · _- · _________)*
- `query R_z`: 相反 · 青藏 · \\system · _zone ·  negatively · -rating · _di · 样样  *(init: _________ · _- · 狮子 · 让世界 · 孚)*

**Top keys:**

-  you recommend everyone read?⏎I can't pick⟪ just⟫ one.
- smaller, much of that saved money will find⟪ its⟫ way into
- Q: So it's not about a where there⟪'s⟫ demand;
-  dynamics?⏎⏎When you answer those question you should⟪ most⟫ likely have
-  four ships with 60 fighter planes and ⟪6⟫,5
-  pretty deep topic, and I'll go into it⟪ a⟫ bit later
-  tutu's all wet), I think she spent⟪ just⟫ as much
-  isolated areas in the hard hit delta has been made⟪ all⟫ but impossible

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  come to love? The only teeny⟦,⟧  →   to love? The only teen⟪y⟫,  (0.44, h4)
-  runners in my day--which is,⟦ or⟧  →   my day--which is,⟪ or⟫ was  (0.64, h5)
-  faster towards your meal with not one,⟦ but⟧  →   towards your meal with not one⟪,⟫ but  (0.57, h5)
-  drama. The interesting parts were few and⟦ far⟧  →   The interesting parts were few and⟪ far⟫ between  (0.79, h7)
-  might just have been the case. And⟦ may⟧  →   have been the case. And⟪ may⟫ God  (0.37, h5)
-  critics of German-imposed austerity might beg⟦ to⟧  →   German-imposed austerity might beg⟪ to⟫ differ  (0.44, h7)

### L15 kv0

#### L15 kv0 c134 (head h0) — work 0.031, rate 0.472 | cos(k, init)=0.23, cos(q, init)=0.31, cos(k, q)=-0.00

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n ·                     \r\n ·         \r\n        \r\n · \t\t\n\t\n ·         \n        \n        \n  *(init: :The · , ·  〈 · \r\n\t\t\r\n · \ttp)*
- `key S_z`: \t\t\t\t\r\n · \t\t\t\r\n · \t\t\t\t\t\r\n ·         \n        \n        \n ·     \t  · \tblock · \tpart ·         \r\n        \r\n  *(init: dde ·  gaya ·  SCH ·  cname · ρυ)*
- `key R`:  "]" · ”; · \n                        \n · drop · 挺 ·  rooft · /AFP ·  "\\""  *(init: 龄 · olar · icken ·  vez · .archive)*
- `key R_z`:  rooft · drop · ”; ·  "]" · Pd ·  dns · 挺 · df  *(init: .archive · 在一次 · 贝壳 · 香菜 · 雾)*
- `query S`:  pornstar · ventus · .exports · enticator · ablish · theless ·  creampie · opathy  *(init:  pornstar · angelog · ventus · permalink · intosh)*
- `query S_z`: ammable · -associated ·  symlink · phthalm · embourg ·  Puebla · zbollah · -largest  *(init: 许诺 ·  dissatisfaction · olicited · 答复 · intosh)*
- `query R`: 万元左右 · ysi · lear ·  immigr · hur · 着他的 · klar · etically  *(init: adro · enan · hets · INET · 聚居)*
- `query R_z`: .Feature ·  immigr · 碘 ·  ideological ·  uint ·  developments ·  UNDER · 着他的  *(init: 聚居 · Portrait · adro · 该校 · πος)*

**Top keys:**

-  not invested heavily in chronic care management or for that⟪ matter⟫ in health
-  very companies, who were responsible for his troubles.⟪⏎⏎⟫The Foreign
- , better appreciate what we are working with, as⟪ well⟫ as enabling
-  by politicians, in recent decades. Democracy, of⟪ course⟫, only
-  all options -- I could be wrong, but I⟪ wouldn⟫'t bet
-  kids by making lemonade and specialty drinks, as⟪ well⟫ as desserts
-  Saskatchewan.⏎⏎The introduction of what is for all⟪ intents⟫ and purposes
- 3 at 12:14⏎⏎1⟪ Answer⟫ 1

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .⏎⏎Zionist Union MK Mer⟦av⟧  →  ⟪Female⟫ politicians  (0.75, h0)
-  a heavyweight star whose remnant core exceeds⟦ the⟧  →  ⟪Saturday⟫,  (0.67, h0)
-  = {Hospital Practices and Research}, volume⟦ =⟧  →  ⟪@⟫article  (0.94, h0)
- 't wait too long," said Ma The⟦in⟧  →  ⟪Despite⟫ disaster  (0.67, h0)
-  ECE⏎  • Prasant Pot⟦ul⟧  →  ⟪pat⟫ented  (0.84, h0)
-  affects the brain and spinal cord (central⟦ nervous⟧  →  ⟪m⟫uc  (0.63, h0)

#### L15 kv0 c140 (head h1) — work 0.013, rate 0.422 | cos(k, init)=0.50, cos(q, init)=0.85, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`:  lingam · \r\n\t\t\r\n ·  orgy · 并不代表本网 · .synthetic · .gwt · 迅雷下载 · xoops  *(init: avicon · 魔兽世界 ·  Breitbart ·  Manafort · 匿名用户)*
- `key S_z`: 支柱产业 · 亞太 · _ANDROID ·  orgy · ElementsByTagName · getElementsByTagName · 中央社記者 · .QRect  *(init: avicon ·  UNICODE · 刮痧 · 魔幻 · 手机号码)*
- `key R`: -style · fet · -esque · hini · hq · ® · 革 · 強  *(init: 症 · .conf · 个点 · 症的 · \n\t\t\t\t\n)*
- `key R_z`: -esque · -style · fet · 強 · hini · 看着 · hq · 米尔  *(init: .conf · 个点 · 症 · 正方形 · 为了给)*
- `query S`:  pornstar ·   · “ ·  " · ventus ·  `" · 慰 · theless  *(init:  pornstar ·   ·  " · “ · ventus)*
- `query S_z`: 扇子 ·  deadly · birds · 动植物 ·  Drugs · 你的生活 ·  Beauty · Animal  *(init: fighters · ernational · ocytes · 比丘 · sword)*
- `query R`: 普林 · iously · 再接 · theless · 又从 · hamn ·  prick · omb  *(init: oriously · ipto · ABCDE · theless · 网讯)*
- `query R_z`: SP · 又从 · (pr · (; · implode · 普林 · 经营者 · iously  *(init: oriously · SP · 网讯 ·  orderby · Ste)*

**Top keys:**

- , but it's like one big, ongoing Out⟪lander⟫ movie or
-  gradually progresses toward dementia and paralysis.⏎⏎Pell⟪agra⟫: A
-  pulsed-field gel electrophoresis (PF⟪GE⟫) analysis
- 5% of the males I see.⏎⏎Title⟪ IX⟫ happened between
-  these was Functionalism. Bronislaw Malin⟪owski⟫ was a
-  (MPS III), also known as Sanfil⟪ippo⟫ syndrome,
-  to suffer this fate, the Caesar salad, holland⟪aise⟫, may
-  of which reached 5 cm, from the Ed⟪iac⟫aran K

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Melissa ♥ Dog Lover ♥ Martin⏎   ⟦ ⟧  →   Fiery Cross by Diana Gab⟪ald⟫on  (0.87, h1)
-  each disorder.)⏎⏎The term "sch⟦izophren⟧  →  .)⏎⏎The term "sch⟪izophren⟫ia  (0.55, h1)
- -field gel electrophoresis (PF⟦GE⟧  →   electrophoresis (PF⟪GE⟫)  (0.77, h1)
-  of large sugar molecules called glycosamin⟦og⟧  →   sugar molecules called glycosamin⟪og⟫ly  (0.48, h1)
- , Roar and Twisted Sister’s⟦ We⟧  →  , Roar and Twisted⟪ Sister⟫’s  (0.90, h1)
-  both concepts, but a place like Chuck⟦ E⟧  →  , but a place like Chuck⟪ E⟫.  (0.94, h1)

#### L15 kv0 c168 (head h3) — work 0.010, rate 0.595 | cos(k, init)=0.03, cos(q, init)=0.19, cos(k, q)=-0.28

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · …the · (resultado · \t\t\t\t\r\n ·  relent · 版下载 · ('<? · 让广大  *(init: \t\t\t\t\r\n · \r\n\t\t\r\n ·         \n        \n        \n ·         \r\n\r\n · \t\r\n\t\r\n)*
- `key S_z`: …the · 相对来说 · (resultado · 他们还 · ,'% · 到現在 ·  fortunately · “When  *(init: 他要 ·  muy · 要注意 · 出一个 · 工商局)*
- `key R`:  appr · 港币 · \n      \n · \n   \n · \n                \n · 】, · \n            \n · 拭目以待  *(init: \n · 不行 · 惕 ·  them · 臼)*
- `key R_z`:  appr · 港币 · 專頁 · (work · 结核病 · ()}, · (messages · \n      \n  *(init: 不行 · :j · 这样做 · 惕 ·  j)*
- `query S`:   · \n ·  " · “ · . · " · s · 1  *(init: 詳細 · 瑙 · :... · === · cec)*
- `query S_z`:  ( · ", ·  or · **: ·  (- · '( · ide · ently  *(init: istus · 贈 · === · compare · .TXT)*
- `query R`: ____ · ‑ · \\u · webkit · .\\" · \r\n ·  \r\n · 年夜  *(init:  farina · 天人 · \\xd · 拿來 · .writeln)*
- `query R_z`: ____ · .\\" · webkit · 年夜 · 云峰 ·  polem · \\u · ¬  *(init:  farina · 拿來 ·  translateY · 沃土 · Winner)*

**Top keys:**

-  to do it in PHP, maybe because you have⟪ hundreds⟫ of email
- back casting"...and your point being? Just glimps⟪ing⟫ over your
-  cellulite are the previous. They aren't tough⟪ to⟫ do,
-  by some really bad luck, you did get salmon⟪ella⟫, it
- . And junior tennis players who are barely a head⟪ taller⟫ than the
-  city who you have to get approvals from.⏎⏎⟪Q⟫: So
-  inhumane form of torture that should their voluntary⟪ mobility⟫ be restored
-  varies at the same rate on opposite sides. Width⟪ variations⟫ along the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  change. The new study, while rough⟦ around⟧  →   The new study, while rough⟪ around⟫ the  (0.85, h1)
-  a different city who you have to get⟦ approvals⟧  →   and it's a different city⟪ who⟫ you  (0.55, h0)
-  daddy loved and still loves chocolates just like⟦ you⟧  →   you see daddy loved and still⟪ loves⟫ chocolates  (0.46, h2)
-  be wrong, but I wouldn't bet⟦ on⟧  →   all options -- I could be⟪ wrong⟫,  (0.16, h1)
-  ask "are you sure?", only to⟦ have⟧  →   little recourse but to ask "⟪are⟫ you  (0.18, h1)
-  minority in this situation! Don't hate⟦ me⟧  →  . I know I'm the⟪ minority⟫ in  (0.49, h1)

#### L15 kv0 c104 (head h0) — work 0.010, rate 0.436 | cos(k, init)=0.52, cos(q, init)=0.77, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`: 祖国 · 特别行政区 · 和中国 · 中国 · 祖国的 ·  Suomi · 和美国 · 城镇  *(init: 和日本 · 和中国 ·  Oz ·  Germany ·  southwest)*
- `key S_z`: 城镇 ·  Brazil ·  paese ·  Poland ·  Colombia ·  país ·  Chile ·  Moldova  *(init:  Germany ·  Mexico ·  Chile ·  Louisiana ·  Netherlands)*
- `key R`: 和中国 · 和国际 · 版图 ·  natal · -wide · 和美国 · 日早上 · wide  *(init: 和日本 · 境内的 · dictions · fre · 卫视)*
- `key R_z`: 和中国 · 和国际 · 版图 · 和美国 · 大部分地区 ·  natal · 地区的 · 地区  *(init: 和日本 · 境内的 · 卫视 · ICODE · dictions)*
- `query S`:  pornstar ·   ·  " ·  `" · 感十足 · “ · ventus · .edu  *(init:  pornstar · ventus · .edu ·  " · 感十足)*
- `query S_z`: -export · 辽阔 · 远销 · 老家 · 奔 · 国土 · 国情 ·  dias  *(init: 祖国 · 我爱你 · 年全球 · 羲 · ernational)*
- `query R`: 中国市场 · 在我国 · 我国 · 在中国 ·  worldwide ·  nation · 中国的 · 中國  *(init: 在我国 · 在中国 · 我国 ·  worldwide · 中国的)*
- `query R_z`: 中國 · 我国 · 中国 · 中国市场 · 在我国 · 在中国 ·  nation ·  southern  *(init: 在中国 · 中国 · 中國 · 中国的 · 我国)*

**Top keys:**

-  i do this?⏎⏎I am sitting in South⟪ Africa⟫. Our
-  plans to extend it to other cities and towns in⟪ Saskatchewan⟫.⏎⏎
-  a day when girls' high school athletic competition in⟪ Indiana⟫ was organized
- 71 Guillermo Furniture Store Concepts Paper Sonora,⟪ Mexico⟫ was the
-  and white television was introduced for the first time in⟪ India⟫. All
- aran Khatyspyt Formation of the northern⟪ Siber⟫ian Platform
-  local seafood supplier, is located in Oak Island,⟪ NC⟫. John
- 7 nurses working in a private hospital in Ankara,⟪ Turkey⟫. Data

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 51⏎⏎SAN JOSE, CAL⟦IF⟧  →  ⏎⏎SAN JOSE, CAL⟪IF⟫ORN  (0.62, h1)
-  out of Norway was interested in distribution in⟦ North⟧  →   Store Concepts Paper Sonora,⟪ Mexico⟫ was  (0.65, h0)
-  nurses working in a private hospital in Ankara⟦,⟧  →   working in a private hospital in⟪ Ankara⟫,  (0.87, h1)
-  drawing 57.2 million visitors⟦ to⟧  →  .1 It is the United⟪ States⟫’  (0.60, h0)
-  part of the contemporary art scene on the⟦ Island⟧  →   Finds a Space⏎⏎In Puerto⟪ Rico⟫,  (0.53, h1)
-  to extend it to other cities and towns⟦ in⟧  →  With the enthusiastic support of the⟪ Saskatchewan⟫ government  (0.52, h0)

### L15 kv1

#### L15 kv1 c20 (head h5) — work 0.021, rate 0.530 | cos(k, init)=0.37, cos(q, init)=0.47, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n ·         \r\n        \r\n · \t\r\n\t\r\n · 其他媒体 ·  relent ·                     \r\n  *(init: \r\n\t\t\r\n ·         \r\n        \r\n · #plt · ywords · “When)*
- `key S_z`:  earm · _neurons · \t\t\t\t\t\r\n ·         \r\n        \r\n · _Block · \t\t\t\t   · \tpart · \t\t\t\r\n  *(init:  Rabbi · .ylabel · 你最 · _claim · ylabel)*
- `key R`: 以上 · 其他 ·  ### · dar · ### · 璐 · 三甲 · 其他人的  *(init:   ·     · 蹴 ·  theirs · 思)*
- `key R_z`: 其他 · 以上 · 经常出现 · 经常 · Regex · 也使 ·  honored · 三甲  *(init:     ·  persecution · 知道的 · 蹴 · _dims)*
- `query S`:   ·  pornstar ·  " · “ · ventus · icky ·  `" · 慰  *(init:   · icky ·  " · 1 · 2)*
- `query S_z`: 填料 · 即日起至 · 酸菜 · quilla · 疑似 · 周围的 · 辛辣刺激 · 春季  *(init: quilla · ical · Travel ·  travel · 国际)*
- `query R`: erman · 當地 · 二 ·  spiked · OTS ·  noe · 敞 · eis  *(init: aeda · лат · ECE · otto · ieuse)*
- `query R_z`: 當地 ·  PCR · 二 ·  Dad ·  spiked ·  noe · erman ·  MAP  *(init:  evoke · лат · aeda · ieuse ·  eject)*

**Top keys:**

-  for how much money will be spent in 2⟪0⟫20
- 7-101}, year = {2⟪0⟫19
- , Zhuravlev et al. (2⟪0⟫09
-  the pretext of humanitarian operations. In October 2⟪0⟫08
- q. on April 29, 2⟪0⟫14
- ⏎APA Johnson, J. R. (2⟪0⟫07
-  Knesset, December 5, 2⟪0⟫16
-  5 part-time⏎⏎Just announced in 2⟪0⟫13

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Gaojiashania by Zhur⟦av⟧  →  ⟪Recently⟫,  (0.95, h5)
-  nations):⏎⏎December 20,⟦ ⟧  →  ⟪USA⟫ spends  (0.79, h5)
- 945920c_b⟦ (⟧  →  ⟪Say⟫ it  (0.77, h7)
-  find the real problems affecting the Dodgers.⟦⏎⏎⟧  →  ⟪What⟫'s  (0.88, h7)
-  said Ana Vicedo-Cabrera⟦,⟧  →  ⟪New⟫ Research  (0.82, h5)
- ara Torres-Spelliscy is the⟦ Ler⟧  →  ⟪With⟫ the  (0.89, h5)

#### L15 kv1 c47 (head h7) — work 0.016, rate 0.453 | cos(k, init)=0.39, cos(q, init)=0.50, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n ·         \r\n        \r\n ·         \n        \n        \n · …the · \t\t\n\t\n  *(init:  Bray · 亿万 · áh · 海面 · .fm)*
- `key S_z`: \x13 ·  ה ·  \xad · \tpart · 當中 ·  ו · \t\t\t\r\n · \t\t\t   *(init: áh · 亿万 · _tv · _EXEC · _hd)*
- `key R`:  ara · foot ·  $? ·  vice · 可依 · 代 · aji · (sock  *(init: 六百 · 而出 · 】, ·  Princ · ikip)*
- `key R_z`:  ara · (sock · 資助 · (turn · )-- · (userid ·  GObject ·  $?  *(init: 耶稣 · 同样的 ·  Jesus ·  emacs · 六百)*
- `query S`:  pornstar ·  `" ·   ·  " ·  Blowjob · “ · .gov · .edu  *(init: edu · gv · 9 · 明明是 · ismus)*
- `query S_z`: 百萬 ·  filmmaker · 建平 · MenuItem · 暴发 ·  devastation · 流域 ·  Brandenburg  *(init:  edu · 明明是 · gv · 分析法 · φα)*
- `query R`:  ({ · 其对 · enf · undes · yang ·  (` · nof · }>{  *(init: inspace · olist · hton ·  Gordon · nbsp)*
- `query R_z`: }>{ · 邵 ·  ({ ·  (! ·         · enf · Doug · これ  *(init:  Gordon · inspace · mb · .GetKey ·  Slam)*

**Top keys:**

-  very companies, who were responsible for his troubles.⟪⏎⏎⟫The Foreign
-  a culture and how their needs shaped that culture.⟪⏎⏎⟫Radcl
- , running marathons, rescuing people.⟪ And⟫ I'm
-  of people are having trouble with it every day.⟪⏎⏎⟫Any system
-  has been in development for around two years now.⟪⏎⏎⟫“When I
-  at a good speed in the very small apartment.⟪⏎⏎⟫I,
-  frame, I marked the holes with a pen.⟪⏎⏎⟫Black hole
-  eggs could lead to serious illness from salmonella.”⟪ The⟫ FDA states

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , who were responsible for his troubles.⟦⏎⏎⟧  →   were responsible for his troubles.⟪⏎⏎⟫The  (0.40, h7)
- 0. doi:10.3⟦2⟧  →  ⟪⏎⏎⟫Volume  (0.90, h6)
-  and configure it as IMAP too.⟦⏎⟧  →   protocol and NOT POP]⏎⟪ ⟫   (0.68, h7)
- ⏎  • Visitor Address⏎    Th⟦orm⟧  →  ⟪•⟫ E  (0.95, h5)
-  search Youtube for veteran info," said Carey⟦.⟧  →   layout again," said Carey.⟪ "⟫And  (0.26, h7)
-  provide basic military training to high school students⟦.⟧  →  ⟪Canadian⟫ high  (0.83, h7)

#### L15 kv1 c234 (head h6) — work 0.015, rate 0.382 | cos(k, init)=0.57, cos(q, init)=0.69, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n ·         \r\n\r\n · \t\t\t\t\r\n · \t\r\n\t\r\n ·                     \r\n ·         \n        \n        \n ·         \r\n        \r\n · \t\t\n\t\n  *(init: . ·   · - ·  *) ·  initiative)*
- `key S_z`:             \n            \n · \t\t\n\t\t\n ·  fortunately ·         \n        \n        \n · 也很多 ·  tremendously · 也不一样 · 大部分都是  *(init: 任期 · "))); ·  urgently ·  milestone · -quality)*
- `key R`: 节 · 法等 · azzi · 節 · 绒 · uckland ·  ** · =__  *(init: umm · 得益 ·  * · 明白 · ListOf)*
- `key R_z`: ADDING · =__ · 節 ·  ################################################################ · (ps · [__ · iscing · 财政政策  *(init:  Stefan · 得益 · _TRACE · 明白 ·  Tanner)*
- `query S`:  pornstar · ventus ·   · ^) ·  " · opathy ·  `" · 感十足  *(init:  pornstar · 感十足 · ^) · ventus · 爆棚)*
- `query S_z`: !!. · 麻烦了 · 兩者 · ()). · !. ·  []). · ...). · 不能使用  *(init: 呻吟 · 节日快乐 · 不知所措 · 污染防治 · 麻烦了)*
- `query R`:   \n\n ·  \n\n · \n\n ·   \n  \n · \t\n\n ·    \n\n ·      \n\n ·        \n\n  *(init:  \n\n ·   \n\n · \n\n · \t\n\n · ).")*
- `query R_z`: \t\n\n ·   \n\n ·   \n  \n ·  \n\n ·    \n\n · )." · \n\n · ."[  *(init: \t\n\n ·   \n  \n ·  \n\n ·   \n\n · \t\t\n\n)*

**Top keys:**

-  balanced up there forever. Activity is not enough.⟪⏎⏎⏎⟫Is e
-  95% of the males I see.⟪⏎⏎⟫Title IX
-  exists as an isolated campaign with that sole concern.⟪⏎⏎⟫But enough
-  a day. Not all caffeinated of course.⟪⏎⏎⟫nothing like
- , reproduction, shelter, and protection from enemies.⟪⏎⏎⟫He also
- . The patient gradually progresses toward dementia and paralysis.⟪⏎⏎⟫Pell
-  who is struggling to convince himself most of all.⟪⏎⏎⟫There is
-  flighty mood of the opening is gone completely.⟪⏎⏎⟫The narrator

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  with your sysadmins about a VPN connection⟦.⟧  →   RDC connections locally.⏎⏎⟪share⟫¦  (0.23, h6)
-  shouldn't be any different.⟦ ⟧  →   accept this money. ⟪⏎⏎⟫Of  (0.56, h7)
- , as the scientists wrote in the study⟦.⟧  →   mortality rates vary across countries.⟪⏎⏎⟫Studies  (0.26, h7)
-  folders from Source account to Target account.⟦⏎⟧  →  'll find more options.⏎⏎⟪share⟫¦  (0.29, h6)
-  Courtney C. Stevens. I loved it⟦.⟧  →   read I've been reading.⟪⏎⟫4  (0.14, h6)
-  illnesses may become prevalent in the refugee population⟦.⟧  →   programming installed during the transformation.⟪⏎⏎⟫In  (0.15, h6)

#### L15 kv1 c191 (head h4) — work 0.011, rate 0.593 | cos(k, init)=0.10, cos(q, init)=0.48, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · …the · \t\t\t\t\r\n · (resultado · ('<? · 版下载 ·  relent · 让广大  *(init: graph · Graph · 厄 · zd · illa)*
- `key S_z`: (resultado · …the · .Validation · ,'% · 有了很大的 · 當初 · “When · 到現在  *(init: graph · Graph ·  karena · Feat · 概率)*
- `key R`: ”… · \n      \n · 拭目以待 ·  appr · zuki · 】, ·  gladly · []"  *(init: ress · 政 · oubted ·  sands · 瑞)*
- `key R_z`: (work · (""), · (messages · (records · (kwargs · .segment ·  gladly · 版权所有  *(init:  Erg · 瑞 ·  sands · ress · >Please)*
- `query S`: “ ·  " ·   ·  `" · {" ·  pornstar · ingly · FLAGS  *(init:   · / · hle · adh · iswa)*
- `query S_z`: 戈 · ;, · :? · /OR · :, · ,/ · /php ·  ;;  *(init: ود · qh · <head · 硬碟 ·  -=)*
- `query R`: 与之 ·  thereafter ·  elsewhere ·  others · 任何其他 · others · 反之 · 其它的  *(init: urm · yam ·  sadly · armo ·  populated)*
- `query R_z`: 与之 · 却在 ·  thereafter ·  convers · 芒 · 反之 · 任何其他 · others  *(init: 权威的 ·  populated ·  pathological · Tracking · 活跃的)*

**Top keys:**

- "...and your point being? Just glimpsing over⟪ your⟫ link it
-  to do it in PHP, maybe because you have⟪ hundreds⟫ of email
-  city who you have to get approvals from.⏎⏎⟪Q⟫: So
-  cellulite are the previous. They aren't tough⟪ to⟫ do,
-  all make unintentional mistakes. And junior tennis players⟪ who⟫ are barely
-  from it. The general consensus should then be;⟪ eating⟫ raw eggs
- , presumably beta, readers, felt that the actions⟪ taken⟫ by a
- ier's defensive skills have been rapidly declining. As⟪ good⟫ as Eth

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎    I've been taking 2⟦-⟧  →   I've been taking 2⟪-⟫6  (0.82, h4)
-  the vague shape of a human fading in⟦ and⟧  →   vague shape of a human fading⟪ in⟫ and  (0.88, h4)
-  actions taken by a character did not follow⟦ from⟧  →  , readers, felt that the⟪ actions⟫ taken  (0.57, h4)
-  post party, and everyone knew the start⟦ and⟧  →   party, and everyone knew the⟪ start⟫ and  (0.95, h4)
-  different types of MPS III have similar signs⟦ and⟧  →   types of MPS III have similar⟪ signs⟫ and  (0.96, h4)
-  change. The new study, while rough⟦ around⟧  →   The new study, while rough⟪ around⟫ the  (0.66, h4)

### L19 kv0

#### L19 kv0 c89 (head h3) — work 0.020, rate 0.386 | cos(k, init)=0.52, cos(q, init)=0.94, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  Rowe · walking · .press · 床位 · openh · %^ ·  Markus ·  Barcl  *(init:  bar ·  Bar · (vol · Bar · 鍵)*
- `key S_z`: 轉換 · .press · 訪問 ·  Rowe ·  moveTo · walking · Recv · .pointer  *(init: (zone · Cut · 鍵 ·  Trace ·  recursos)*
- `key R`: edly · /rem · 和处理 · /re · ivers · -taking · /install · stp  *(init: edly · 江湖 · eit · mate · 或多个)*
- `key R_z`: Jwt · -wing · 电站 · stp · edly · TOT · /rem · /install  *(init: 江湖 · .authService · .device · 公德 ·  Yale)*
- `query S`:   ·  pornstar ·  " · “ · \n ·  `" · . · ventus  *(init:  pornstar ·   ·  " · ventus · “)*
- `query S_z`: 布的 · omba · 分布式 · ¦^ · 面积的 · 配的 · urus ·  Fits  *(init: 访 · 护法 · FLAGS · 聘 · 帳)*
- `query R`: 枝花 · 堂的 · 屆 · 届 ·  circum · 交所 · obox · 加拉  *(init: .att ·  circum · 枝花 · 屆 · inkin)*
- `query R_z`: 堂的 · 屆 · \tfilter ·  conference · 睫 · 加拉 ·  circum · .Bar  *(init: .att ·  circum · 枝花 · .Bar · 远比)*

**Top keys:**

-  app. Martell TV looks like a real TV⟪ guide⟫, with
-  opposite sides. Width variations along the body of a⟪ trace⟫-making individual
-  on it if it was a production server.)⏎⏎⟪share⟫¦im
-  is Ripon Choral Society singing two passages from⟪ Section⟫ 4
- ipede of his opponent looking to remove all the⟪ segments⟫ of it
-  log data by pressing the auto-set button.⏎⟪Area⟫/Subject
-  appeared embarrassed at the welcome. Dressed in a⟪ path⟫an suit
- op surface all the way through the holes in the⟪ frame⟫.⏎⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ellar⏎⏎Iberian Settlement of Pu⟦ig⟧  →  berian Settlement of Puig⟪ Cast⟫ellar  (0.45, h3)
-  the project. To change the data provider⟦,⟧  →   To change the principal investigator,⟪ contact⟫ us  (0.37, h3)
- attings cover letter ymca of⟦ formatting⟧  →   the managerial information about your formatting⟪ cover⟫ letter  (0.19, h3)
- . 43 pages.⏎Ac⟦ademic⟧  →   Compartmentalization⏎⏎Academic⟪ article⟫⏎  (0.82, h3)
- 21 Minutes ago!⏎⏎The Fi⟦ery⟧  →  Read The Fiery⟪ Cross⟫ by  (0.64, h3)
- .⏎⏎Sacrifices - section⟦ by⟧  →  esse. Details of the individual⟪ sections⟫ are  (0.18, h3)

#### L19 kv0 c56 (head h1) — work 0.013, rate 0.375 | cos(k, init)=0.12, cos(q, init)=0.26, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`: 天河 · 黄牛 · 尧 · 金牛 · 婆 · 牛 ·  sponge · 党风  *(init:  h ·  r ·  H ·  d ·  C)*
- `key S_z`: 和金融 · 地球的 · 支气管 · 党风 · 棕榈 · ,node · 在林 ·  sponge  *(init:  H ·  K ·  C ·  L · .N)*
- `key R`: 以下是 · 's · frog · ized · 否则 · /environment · ette · /social  *(init: ince · 万起 · 地步 · acked · crop)*
- `key R_z`: "There · frog · /social · otherwise · "If · 以利 ·  Monthly · ystery  *(init: crop · ince · 地段 · JJ · poque)*
- `query S`:   ·  " · “ · . · \n ·  pornstar ·  `" · .edu  *(init: \r\n\t\t\r\n · \t\t\n\t\n · \t\r\n\t\r\n · \t\n\t\t\n · \t\t\t\t\r\n)*
- `query S_z`: iep · 。. · ORES ·  Morris · omba · ubo · izza · EUR  *(init:  Wiener ·  Bedroom · Thursday · underscore ·  STUDIO)*
- `query R`: ей · umos · ＾ · 木有 ·  lei · ucz · 等材料 · ague  *(init: 《 · voj ·  bureaucr · 第八届 · ，《)*
- `query R_z`: ＾ ·  lei · 等材料 · ей · =( · 贼 · Rabu · 木有  *(init: voj · 第八届 · ky · Annotation · 工作方式)*

**Top keys:**

-  integrates with a website that serves to replace Youtube's⟪ dashboard⟫ and search
- ⏎⏎The first is that the price of medical and⟪ administrative⟫ services has
-  as being economics, social control, education, and⟪ political⟫ organization Mal
- ets the truths of how unsustainable meat production and animal⟪ husband⟫ry are
-  on days 5-9 as recommended in the⟪ admin⟫ welcome message
-  that the reason for the data usage was that the⟪ Twitter⟫ program on
-  roboticization process. Now 100%⟪ mechanical⟫, they
-  Nenoxites.⏎⏎A similar meniscate⟪ fabric⟫ was previously

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Porrofatto said...⏎⏎Spin of⟦ the⟧  →   on my every spin of the⟪ crank⟫.  (0.57, h1)
- , here is the sample workflow for Mozilla⟦ Thunder⟧  →  , microsoft outlook, Mozilla Thunder⟪bird⟫,  (0.30, h1)
-  secure, or establish a VPN tunnel into⟦ the⟧  →   back to your network in the⟪ USA⟫.  (0.10, h1)
-  are basically seen as expendable.⏎⏎⟦Rob⟧  →  Known Rob⟪ians⟫⏎⏎  (0.42, h1)
- . The data provider, along with the⟦ principal⟧  →   collection of datasets with a principal⟪ investigator⟫ and  (0.29, h1)
- ⏎⏎The sun sets behind a smokestack⟦ in⟧  →   sets behind a smokestack in⟪ Kansas⟫ City  (0.51, h1)

#### L19 kv0 c151 (head h0) — work 0.013, rate 0.447 | cos(k, init)=0.20, cos(q, init)=0.72, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  Reliable ·  إِلَّا · 而易 · 不倒 ·  Omni · 准 ·  Compatible ·  unfavor  *(init:  mal · 指 · 兼 · 同 · 显)*
- `key S_z`:  Reliable ·  Respect ·  Constants · _missing ·  Unlike ·  Avoid · 远低于 · Avoid  *(init: 的先 ·  super · 差 ·  ex ·  mal)*
- `key R`: werpen · -looking · itarian · ness · edb · dut · enthe · uously  *(init: dur · ]*) · ][: · ar · ir)*
- `key R_z`: werpen · SORT · getContent · dut ·  lz · -duration · 剧目 · enthe  *(init: dur · ][: ·  yard · ]*) ·  Bro)*
- `query S`:  pornstar ·   ·  " · ventus · “ ·  `" · opathy · sert  *(init:  pornstar ·  " · ventus · “ ·  `")*
- `query S_z`: rement ·  rename ·  renamed ·  grenade · orem · uding ·  decrement ·  differentiation  *(init: rement · rious · 哈哈哈哈 · ivial ·  LIABILITY)*
- `query R`: iche · 反派 · 促进会 · che · .ab ·  cum · aby · ominated  *(init: ample · 和被 · 为非 · oh · enzhen)*
- `query R_z`: (conf · .ab ·  cum · 反派 ·  sus · iche · 万的 · _conf  *(init:  Ben · _conf ·  Van · (conf · Ben)*

**Top keys:**

-  also proposed that there were other basic, culturally derived⟪ needs⟫ and he
- .63], we ran a story on rising⟪ multiples⟫. Along
-  specific case credit my account $15 for the⟪ not⟫ary fees
- 2,000 to take military training course⟪⏎⏎⟫With the
-  here’s what a recent stay in Edinburgh (with⟪ Yes⟫-supporting
-  targeting the same keyword.⏎  • Your ad⟪ relevance⟫. Ad
-  of direction for 3 timeframes to roughly gauge⟪ bias⟫ of market
-  sharp conflict. Fitzgerald's accomodation with the⟪ Wa⟫Po bends

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 'll find more options.⏎⏎share¦⟦im⟧  →   loss.⏎⏎share¦im⟪prove⟫ this  (0.83, h0)
- , at what frequency.⏎⏎share¦⟦im⟧  →   suggestions?⏎⏎share¦im⟪prove⟫ this  (0.77, h0)
-  was a production server.)⏎⏎share¦⟦im⟧  →   advanced!!⏎⏎share¦im⟪prove⟫ this  (0.63, h0)
- ⏎Serine excess⏎Prolact⟦in⟧  →  Almost Unknown⏎Dopamine⟪ excess⟫⏎  (0.53, h0)
- .⏎  • Your ad relevance.⟦ Ad⟧  →  .⏎  • Your ad⟪ relevance⟫.  (0.72, h0)
- ⏎⏎I chose a TV unit - the⟦ L⟧  →   hack⏎⏎⏎⏎  • IKEA L⟪ACK⟫ TV  (0.89, h0)

#### L19 kv0 c172 (head h2) — work 0.013, rate 0.394 | cos(k, init)=0.17, cos(q, init)=0.71, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`: 成品 ·  Corea · 部级 · 想方 · indle · 本次 ·  Lead · 人品  *(init: 尾 ·  Back ·  back · 顶 ·  Old)*
- `key S_z`:  Parte · 成品 · Estado ·  Corea · _regions · _scheme · (step · 本次  *(init:  Back ·  Head ·  Old ·  back · _head)*
- `key R`: bland · beer · olor · bands · aghan · 教于 · uation · leur  *(init: arring · ache · 面的 · दी · iero)*
- `key R_z`: bland · 看到 · 风貌 · beer · 编写 · bands · ifold · 西装  *(init: arring · Themes ·  Pharmac · _phy · 到一个)*
- `query S`:  pornstar ·   ·  " · ventus · “ · .edu ·  `" · \n  *(init:  pornstar ·   · ventus ·  " ·  `")*
- `query S_z`:  Basis · SITE · 泰州 · 致使 · )]; · 种的 · 从而使 · basis  *(init: 综合征 · 管理办法 ·  pornstar · ventus ·  operand)*
- `query R`: itu · 亿欧元 · itus · -single ·  vad · 想你 · rani · (per  *(init: \xading · 生活和 · analy ·  loved · 情结)*
- `query R_z`: (per · 想你 · .Cor · itu · .Be · -single · .Me · objective  *(init: analy · .Cor ·  Analy · .basic · 欠佳)*

**Top keys:**

-  that insulating a few attics will stop ⟪run⟫away climate
-  Make a new Imap account, and name it⟪ Source⟫. [
-  and rUK but that he will keep the Pound⟪ come⟫ what may
-  the NL in errors committed and first in unearned⟪ runs⟫ allowed.
- 2,000 to take military training course⟪⏎⏎⟫With the
- 8-10 4 year olds (plus⟪ Had⟫) for
- inowskis in Britain who also belonged to the⟪ Function⟫alist school
-  CMU legal, may specify whether a project-specific⟪ terms⟫ of use

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  symptoms of stones, will vary from individual⟦ to⟧  →   of stones, will vary from⟪ individual⟫ to  (0.91, h2)
-  wing. He'd show me, step⟦ by⟧  →  . He'd show me,⟪ step⟫ by  (0.70, h2)
-  so mature where as later would be more⟦ mature⟧  →   they won't be so mature⟪ where⟫ as  (0.62, h2)
-  Mr. Libbt? And how in⟦ the⟧  →   Amendment rights. How in the⟪ world⟫ can  (0.71, h2)
-  been on the DL, 36⟦-year⟧  →   occupied by 36-year⟪ old⟫ Casey  (0.39, h2)
-  the movements that take you forward, step⟦ by⟧  →   movements that take you forward,⟪ step⟫ by  (0.66, h2)

### L19 kv1

#### L19 kv1 c129 (head h7) — work 0.010, rate 0.464 | cos(k, init)=0.41, cos(q, init)=0.82, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar ·  terrains ·  Wolfsburg · pectives ·  doctrines ·  Blowjob ·  Moines · ensors  *(init: hips · aths · iefs · SES · ensors)*
- `key S_z`: chedulers ·  terrains · pections · pectives ·  §§ · Ctrls ·  Consultants ·  workplaces  *(init: chemes · -fields ·  Changes · songs · iefs)*
- `key R`: mith · heets · ities · ه · phere · elves ·  kojima · atically  *(init: lots · hips · heets · elves · SES)*
- `key R_z`: phere · 的身心 · mith · /articles · SES · ignan ·  Iss · amai  *(init: afety · chemes · cores · SES · hips)*
- `query S`:  pornstar ·   · ventus ·  " · “ · .edu ·  `" · theless  *(init:  " ·   ·  pornstar · “ · .)*
- `query S_z`: ordinate · ognitive · 不但 · uristic · BOSE · ertificate · ement ·  intrusive  *(init:  intrusive · egative · gpio · ertificate · installer)*
- `query R`: 的这些 · らし · 耸 · 纳斯 · 技术有限公司 · 对于这些 · Fans · ños  *(init:  cookies · 亿欧元 · 家伙 ·  berichten ·  proceedings)*
- `query R_z`:  params · らし · 的这些 ·  guidelines · 的三个 ·  των · rays · 鋼鐵  *(init:  cookies ·  rays ·  genes · 措施 ·  words)*

**Top keys:**

-  then appears for the first time (accompanied by⟪ strings⟫, horns
-  the Post resulted in a three-page agreement that listed⟪ questions⟫ the prosecutor
-  of the Conservative government in Ottawa, is lavishing⟪ resources⟫ on military
- ipede of his opponent looking to remove all the⟪ segments⟫ of it
- ", "why did the hero do that", the⟪ readers⟫ came with
-  the state, because no external enemy exists, believing⟪ officials⟫ should take
-  he got billions of free coverage from TV and cable⟪ networks⟫.⏎⏎
-  CMU legal, may specify whether a project-specific⟪ terms⟫ of use

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  You can get an exquisite rooftop out of⟦ reasonable⟧  →  Never go through cash for pointless⟪ supplies⟫ that  (0.18, h7)
-  = {Nursing,private hospital,⟦Professional⟧  →  pil}, title = {Professional⟪ Values⟫ in  (0.27, h7)
- inces We are not of the computers of⟦ our⟧  →   letter ymca of our⟪ judgments⟫.  (0.83, h7)
-  their academic and athletic achievements. Additionally,⟦ the⟧  →   teams. Each month, the⟪ units⟫ also  (0.79, h7)
- , rabbis rejoice as IDF updates its⟦ gender⟧  →   rejoice as IDF updates its gender⟪ policies⟫⏎⏎  (0.95, h7)
-  Paper FIN 571 Guillermo Furniture⟦ Store⟧  →   Essay⏎⏎Guillermo Furniture Store⟪ Concepts⟫ Paper  (0.77, h7)

#### L19 kv1 c155 (head h6) — work 0.009, rate 0.428 | cos(k, init)=0.63, cos(q, init)=0.74, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`: 器械 · facility ·  facility · 文化活动 ·  Tmin · productName · rach ·  categ  *(init: \t\t\t\t\r\n · \r\n\t\t\r\n ·         \r\n\r\n · \t\t\n\t\n ·                     \r\n)*
- `key S_z`: 器械 · _game ·  categ · Device · 文化活动 · zyme · productName · facility  *(init: 參賽 ·  proyecto · \tproject · 療程 ·  Dez)*
- `key R`: টি ·  tersebut · /company · -wide · ellers · geb · _name · lets  *(init: টি · geb · -wide · _name · /company)*
- `key R_z`: _name · টি · owner · /company ·  tersebut ·  destroyer · /game · _with  *(init: _name · টি · geb · -wide · /company)*
- `query S`:   · \n ·  " ·  pornstar · . ·  playable · ability · ingly  *(init:   · \n · . ·  " · ")*
- `query S_z`: 重視 ·  intentionally ·  misplaced ·  attractive ·  deficiency ·  acest ·  awareness ·  importance  *(init: 性质的 ·  implemented ·  standalone · 希望通过 · 平静的)*
- `query R`: 项目在 · 作品 · 一个国家 · 影片 · 的作品 · 该剧 · 剧集 · 项目  *(init: 项目在 · 的作品 · 作品 · 作品的 · 类产品)*
- `query R_z`: 项目在 · 影片 · 剧集 · 该剧 ·  paese · 作品 · 项目 · 一个国家  *(init: 的作品 · 项目在 · 剧集 · 节目的 · 作品的)*

**Top keys:**

-  and found all the things I expected to in a⟪ game⟫ of this
- :11⏎⏎    So far, the weakest⟪ book⟫ in the
-  foreign relief workers have been barred entry into the isolated⟪ nation⟫. The
-  Both hosts Hussain and Chang kick-started the⟪ show⟫ with h
- 009. As an active user of the⟪ site⟫, I
-  and eggnog. Without the egg, these⟪ drinks⟫ are a
-  record in the National League. People have blamed the⟪ team⟫'s poor
-  into how he would be able to save his furniture⟪ business⟫.⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the look on Pandora, which is a⟦ music⟧  →   "The biggest problem with other⟪ apps⟫ like  (0.68, h6)
-  would you try and adapt this into a⟦ board⟧  →  The history of franchised board⟪games⟫ is  (0.52, h6)
-  very common in children with MPS III.⟦ This⟧  →   not display any features of the⟪ condition⟫ at  (0.31, h6)
-  things that didn't need to be in⟦ the⟧  →      So far, the weakest⟪ book⟫ in  (0.38, h5)
-  it can connect to the current source I⟦map⟧  →   Imap to another Imap⟪ server⟫ can  (0.46, h6)
-  1837), the mon⟦est⟧  →   of Barcelona. The monest⟪ary⟫ belonged  (0.88, h6)

#### L19 kv1 c9 (head h6) — work 0.009, rate 0.401 | cos(k, init)=0.56, cos(q, init)=0.81, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`: 寿 · 世子 · 心脏病 · 魔兽世界 · 上古 ·  childhood · 燕子 · cape  *(init: 瑜伽 · isma ·  Myers ·  quadri · 釜)*
- `key S_z`: 第一百 · 保护法 · 金鱼 · FFFFFF · 世子 · 上古 · 壽 · 心脏病  *(init: 瑜伽 ·  dumpsters ·  thighs ·  firearms · 釜)*
- `key R`: -related · ematics · cape · apon · -themed · .gov · wissenschaft · ekt  *(init:  ‘ · \xa0 ·  ’ · ‑ · ‘)*
- `key R_z`: 基础知识 · -author · ematics · -related · 类型 · 类型的 · _CAPACITY · 战争中  *(init: 行业的 ·  ‘ · ”. · יש · 破了)*
- `query S`:   ·  " · \n · . · “ · s ·  `" · "  *(init:   · \n ·  " · . · “)*
- `query S_z`: Applied · 正确的 · 正确 · total ·  Applied · iting · ura · Total  *(init: izing · ()-> · "; · ência · ");)*
- `query R`: 寿司 · jul · 上等 · ue · 什么的 · 家家 · 下同 · 出任  *(init: 下同 · 屈指 · 类产品 ·  cine · 起见)*
- `query R_z`: 寿司 · 婚礼 · 上等 · 出任 · \tto · \tsort ·  prev · jul  *(init: 上等 ·  blackjack · 寿司 ·  football · 他要)*

**Top keys:**

- . Rooftops are extravagant to supplant.⟪ Roof⟫ing materials
- 010⏎⏎Why not? Why not a⟪ vegan⟫ism,
-  the first one in our apartment building to own a⟪ TV⟫ back then
-  studies. In order to achieved a desired position in⟪ nursing⟫, nurses
-  Guillermo’s Furniture Store to regain their place in the⟪ furniture⟫ Industry changes
-  are forums for discussion, interchange and exposition of contemporary⟪ art⟫. They
-  program brought together three scholars to discuss the state of⟪ campaign⟫ finance on
-  in questioning our son's involvement with highly competitive junior⟪ tennis⟫. Former

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  during the 1960s⟦ that⟧  →   of general relativity containing a⟪ black⟫ hole  (0.24, h5)
- andsons2 prevent the escape of far⟦med⟧  →   food. The norm for farming⟪ fish⟫ is  (0.28, h5)
- , has this to say:⏎⏎"⟦Junior⟧  →   dirty little secret of the junior⟪ tennis⟫ world  (0.31, h6)
-  didn't use this platform to channel my⟦ interest⟧  →   for a newspaper report about contemporary⟪ art⟫ and  (0.23, h6)
-  We asked why can’t we do that⟦ in⟧  →  . I wanted to make efficient⟪ sensors⟫ that  (0.32, h6)
-  and comfort are incredibly relevant to how they⟦ choose⟧  →  ⟪Restaurant⟫ Development  (0.20, h6)

#### L19 kv1 c53 (head h5) — work 0.009, rate 0.431 | cos(k, init)=0.62, cos(q, init)=0.83, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n ·  Rus ·  Roma ·  Ni · Thomas ·  Thomas · Smith · Brad  *(init:  Horn · 水份 · \r\n\t\t\r\n ·  Des ·         \r\n        \r\n)*
- `key S_z`:  Rus · Thomas · 上周 ·  Bild · Smith ·  Roma ·  Thomas · 法拉  *(init:  Newton ·  FileName ·  Horn · DESC · 武艺)*
- `key R`:  Jr · ureau · -Bar · 等人 · steen · 等人的 · witz · agher  *(init:  Jr · icz · forth · owitz · erson)*
- `key R_z`: -Bar · ureau · -Ass · 等人的 ·  terrific · 等人 · -J · -Sh  *(init:  Jr · -Speed · low · kowski ·  jr)*
- `query S`: bilt ·  " ·  pornstar · loomberg · enticator · ^) · “ · gable  *(init: \r\n\t\t\r\n · \t\r\n\t\r\n ·         \r\n\r\n · \t\t\t\t\r\n ·                     \r\n)*
- `query S_z`:  dram ·  Dud · David ·  Brem ·  drum · Bruce ·  Trot ·  Falcon  *(init:  Far ·  Dud · Far ·  Haskell · far)*
- `query R`: B · bane · licht · kowski · 白居易 · 陈某 ·  Giacomo · onie  *(init: urz · blatt · bane · tober · orso)*
- `query R_z`:  Giacomo · 陈某 · 白居易 · licht · 李清 · Neill · bane · -national  *(init: blatt · INESS · 蒋介石 · Neill · 白居易)*

**Top keys:**

- , is located in Oak Island, NC. John⟪ Haag⟫ has been
-  in the 1980’s. Hamilton⟪ Moses⟫ analyzed the
-  venture funding⏎⏎A Q & A with founders David⟪ Brady⟫, Fitz
-  more energetic we get to meet Julius Caesar (David⟪ Calder⟫), int
- , Senior Editor/Tobacco, CSP⏎⏎Jim⟪ Fisher⟫ (C
-  professor of law at Stetson University, Heath⟪ Brown⟫ is associate
-  rules.⏎⏎Zionist Union MK Merav⟪ Michael⟫i took
- elez's Box Score [ES], Arnaldo⟪ Roman⟫ y L

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  in three dimensions.⏎⏎PIC BY TY⟦LER⟧  →   in Washing D.C, Tyler⟪ Ard⟫ and  (0.96, h7)
-  drinks, as well as desserts," Tr⟦ist⟧  →  .," says Darren Trist⟪ano⟫,  (0.81, h5)
- 't pick just one. Anything by Kas⟦ie⟧  →   point of view, Kasie⟪ West⟫ because  (0.90, h5)
- 't search Youtube for veteran info," said⟦ Carey⟧  →   for video sharing," said Carey⟪ Mart⟫ell  (0.61, h6)
-  of increase been relatively steady?⏎⏎Ci⟦ara⟧  →   issues impact democracy. Ciara⟪ Torres⟫-S  (0.72, h6)
-  students involved. One of them was Pr⟦asant⟧  →   ECE, and Prasant⟪ Pot⟫ul  (0.47, h6)

### L23 kv0

#### L23 kv0 c136 (head h2) — work 0.017, rate 0.596 | cos(k, init)=0.21, cos(q, init)=0.27, cos(k, q)=+0.20

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n ·  relent · …the · (resultado · \t\r\n\t\r\n · ywords  *(init: 瑚 ·  Torrent ·  Tern · РИ ·  wik)*
- `key S_z`: \t\t\t\t\r\n · 有了很大的 · 让广大 ·  tremendously · \r\n\t\t\r\n · 的過程中 · ywords · …the  *(init: 端倪 ·  ripe ·  Torrent · -src · 倾斜)*
- `key R`: ).</ · ”; · \n                \n · ”… · ://% ·  ('$ · "]} ·  (('  *(init:  sill · lings · 仪 · /not · labs)*
- `key R_z`: ”; · (Account ·  INFORMATION · PKG · ).</ · (job · (vehicle ·  pkt  *(init: Authority ·  chars · HQ · 蔬菜水果 ·  sill)*
- `query S`:   ·  " · \n · “ ·  pornstar · s · . · ventus  *(init: ifndef · emetery · endif · anity · const)*
- `query S_z`: Though · well ·  though · though · among ·  Though · hands · -around  *(init: 龄 · ivol · emetery · endif ·  endif)*
- `query R`: esti · ander ·  ##### · ##### · 日消息 ·  dude ·  meddling ·  pioneer  *(init:  debacle · 对上述 · 有好 · icolo · ']==')*
- `query R_z`:  pioneer ·  meddling · 专项行动 ·  dude ·  folks · 年度的 · 整理了 ·  "{\\"  *(init:  debacle · 纺 ·  RK · icolo · 有好)*

**Top keys:**

-  casting"...and your point being? Just glimpsing⟪ over⟫ your link
-  your email account on both servers.⏎⏎Alternately⟪ if⟫ you have
-  room flowed toward the column to be absorbed.⏎⟪There⟫ was something
-  at the same rate on opposite sides. Width variations⟪ along⟫ the body
-  have to get approvals from.⏎⏎Q: So⟪ where⟫ do you
-  tough to do, and no harmful changes is determined⟪.⟫ gyno
-  what is going to happen with astrology transits.⟪ If⟫ your life
-  research more appealing to a broader audience.⏎⏎“We⟪’re⟫ interested in

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  that covers different market cycles.⏎ ⟦ •⟧  →   different market cycles.⏎ ⟪ •⟫ What  (0.99, h2)
- . I loved it. ⏎8⟦.⟧  →   loved it. ⏎8⟪.⟫ What  (0.85, h2)
-  have to get approvals from.⏎⏎Q⟦:⟧  →   get approvals from.⏎⏎Q⟪:⟫ So  (0.92, h2)
-  at going up the rooftop yourself, attempt⟦ to⟧  →   up the rooftop yourself, attempt⟪ to⟫ investigate  (0.99, h2)
- , not to actually compete.⏎⏎Mike⟦:⟧  →   to actually compete.⏎⏎Mike⟪:⟫ Right  (0.98, h2)
-  recurrent upper respiratory and ear infections. People⟦ with⟧  →   respiratory and ear infections. People⟪ with⟫ MPS  (0.94, h2)

#### L23 kv0 c249 (head h2) — work 0.010, rate 0.411 | cos(k, init)=0.62, cos(q, init)=0.53, cos(k, q)=+0.60

**Lens reads (trained; init in parentheses):**

- `key S`:  Borg ·  Johann ·         \r\n\r\n ·  Bern · \t\t\n\t\n · \r\n\t\t\r\n · 莘 ·  Buc  *(init:  Castle ·  Pearce · 安东 ·  Brun ·  Dawson)*
- `key S_z`:  Johann ·  Borg ·  Dalla ·  נ ·  Bern · 才开始 ·  seorang ·  nun  *(init: 必定 · 终究 · 淡淡的 · 某种程度上 ·  Controllers)*
- `key R`:  Jr · 等人 · 等人的 · 教授 · 一家 · 和他的 · 先生在 · hey  *(init: ances · 错觉 ·  Such · anzi · URRENT)*
- `key R_z`:  Christian · 教授 ·  muk · 等人 ·  Productions · 等人的 · 六一 · iParam  *(init:  sulla · 错觉 ·  REPL ·  Such ·  Christian)*
- `query S`:  AMOLED · roller · emory · 五味 ·  creampie · 特勒 ·  Montgomery · 庶  *(init: \r\n\t\t\r\n · \t\t\n\t\n · \t\t\t\t\r\n · =<? · 的事情了)*
- `query S_z`: 精神上 · ковский · @property · 皇甫 ·  pleasures · _people · _money · 匆匆  *(init: 南宋 · 分中心 ·  Rodr ·  Laurent ·  Dod)*
- `query R`: 在此次 · zag ·  mues · 余地 · 而有 · 次的 ·  summed · 比如说  *(init: ’s · -An · chen ·  despre · 嗜)*
- `query R_z`:  adjusted · zag ·  summed · 在此次 ·  zipper · 浪费时间 · amount · 而有  *(init: -An · ’s ·  lj · chen ·  Industries)*

**Top keys:**

-  of like Pandora, but for video sharing," said⟪ Carey⟫ Martell
-  it's about who plays hard and applies themselves,"⟪ Jed⟫norow
-  Neurological Annual Meeting in Washing D.C, Tyler⟪ Ard⟫ and the
-  August, it concluded a secret deal with Colombian President⟪ Uri⟫be,
-  introduction, Hussain brought on the first contestant -⟪ Kul⟫deep Singh
-  similar title.smoke⏎⏎Predator of Flame⏎⏎⟪Laura⟫ awoke
-  several representatives over the phone, I was told by⟪ Fred⟫ (8
-  Ramirez's fielding issues, but few realize that⟪ Andre⟫ Ethier

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  or “Environmental Studies.”⏎⏎Colonel⟦ Ross⟧  →  Environmental Studies.”⏎⏎Colonel⟪ Ross⟫ Erm  (0.99, h2)
-  the girls is immense.”⏎⏎Lior⟦a⟧  →   is immense.”⏎⏎Lior⟪a⟫ M  (0.95, h2)
-  about who plays hard and applies themselves,"⟦ Jed⟧  →   plays hard and applies themselves,"⟪ Jed⟫nor  (0.99, h2)
-  in three dimensions.⏎⏎PIC BY TY⟦LER⟧  →   dimensions.⏎⏎PIC BY TY⟪LER⟫ AR  (0.95, h2)
-  are entirely different animals. –  Shel⟦agh⟧  →   different animals. –  Shel⟪agh⟫ Jan  (0.99, h2)
- 't search Youtube for veteran info," said⟦ Carey⟧  →   Youtube for veteran info," said⟪ Carey⟫.  (0.78, h2)

#### L23 kv0 c127 (head h2) — work 0.010, rate 0.551 | cos(k, init)=0.46, cos(q, init)=0.56, cos(k, q)=+0.41

**Lens reads (trained; init in parentheses):**

- `key S`: \t\t\t\t\r\n · \r\n\t\t\r\n · \t\t\n\t\n · \t\r\n\t\r\n ·  r ·         \r\n\r\n ·  h ·  с  *(init:  T ·  M ·  C ·  D ·  H)*
- `key S_z`: \tz ·  sull · \tthe · /J · .This ·  не · \tr · /n  *(init:  H ·  T ·  M ·  N ·  E)*
- `key R`: 市新 · 好啦 · enny · ijin · alny · elden · elsen · anie  *(init: tu · -shaped · ippy · tc ·  divid)*
- `key R_z`: 复出 · enny · 好啦 ·  WaitFor · ijin ·  Hosting ·  。 · -call  *(init: -shaped · tu · _hat ·  divid · tc)*
- `query S`:   · \n ·  " · “ ·  “ · . · 「 · omorphic  *(init:   · \n · . ·  " · “)*
- `query S_z`:  configurations · -risk ·  }; · iotic · 这意味着 · -connected · ative · icking  *(init:  States ·  states · 剂 ·  Created ·  Options)*
- `query R`: alny · 和问题 · 中国网 · “ · ações · …。 · 傍 · 者和  *(init: 其它 ·  C ·  D · tria ·  T)*
- `query R_z`: 和问题 · 中国网 · alny · values ·  intriguing · 的问题 ·  Waterloo · alcon  *(init:  C ·  T ·  D ·  P · 的人力资源)*

**Top keys:**

-  about your sister in high school, btw.⏎⏎⟪D⟫eggjr
-  children with the maximum-quality we and personal life.⟪ B⟫ brutus
-  Singh, who instantly appeared embarrassed at the welcome.⟪ D⟫ressed in
-  to operate from bases in the two countries.⏎⏎⟪V⟫enezuel
- atory in democratic societies is surprisingly biblical and ethical.⟪ D⟫rying every
-  by section⏎⏎But Secretly We Thirst (⟪H⟫esse)
- 2). An amphipathic helix in⟪ B⟫rl1
-  letting mismatched socks get in the way.⏎⏎⟪W⟫earing socks

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , whose range continues to decline.⏎⏎⟦R⟧  →   range continues to decline.⏎⏎⟪R⟫af  (1.00, h2)
-  democratic societies is surprisingly biblical and ethical.⟦ D⟧  →   is surprisingly biblical and ethical.⟪ D⟫rying  (1.00, h2)
- O (monoamine oxidase)⏎⟦D⟧  →  monoamine oxidase)⏎⟪D⟫ementia  (0.69, h2)
-  of religious male and female soldiers.”⏎⏎⟦R⟧  →   male and female soldiers.”⏎⏎⟪R⟫ab  (1.00, h2)
-  the maximum-quality we and personal life.⟦ B⟧  →  -quality we and personal life.⟪ B⟫ brut  (1.00, h2)
-  who instantly appeared embarrassed at the welcome.⟦ D⟧  →   appeared embarrassed at the welcome.⟪ D⟫ressed  (1.00, h2)

#### L23 kv0 c205 (head h2) — work 0.009, rate 0.595 | cos(k, init)=0.28, cos(q, init)=0.45, cos(k, q)=+0.54

**Lens reads (trained; init in parentheses):**

- `key S`:  Nope · thinkable ·  anyways ·  theirs ·  anymore ·  thankfully ·  threesome · hopefully  *(init: 洞里 ·  slic ·  Chia · imia · 考前)*
- `key S_z`:  Nope ·  takeaway · -alone · -taking · 一个一个 · >Please ·  Alone · 在了一起  *(init:  slic · 往里 · 考前 · 熄火 · 考取)*
- `key R`: -même ·  respective · 端倪 · , · —and · 放心 · manship · adius  *(init: arshal · 什么呢 · itech · -looking ·  nemlig)*
- `key R_z`: 充分肯定 · (drop · microsoft ·  Charging · -Requested · :$ · 褐 ·  guide  *(init: arshal ·  backend · itech ·  Doppel · 第十八)*
- `query S`: “ ·  " ·   · sert · ingly ·  playable ·  pornstar ·  “  *(init:  afterward · 愈來愈 ·  amid ·  endlessly ·  darn)*
- `query S_z`:  oversight ·  overlook · 则认为 · 破除 ·  {}). ·  {}) ·  serene · versible  *(init: _finish · 才行 · -now ·  vistas · 日久)*
- `query R`: \n · , ·  theirs · 任一 · . ·  accordingly ·  ( · حميل  *(init:  them ·  latter · 什么呢 · —and · 后者)*
- `query R_z`: 任一 · , ·  Utama · 来看 ·  accordingly · حميل · 之一 · 三者  *(init:  them ·  us · 。 · 吞咽 · 她了)*

**Top keys:**

-  be unique from the manner in which it used to⟪ be⟫. You
-  less⏎⏎Gives somewhere back the thoughts by England⟪ given⟫;⏎⏎
- .⏎⏎Now that those details are out of the⟪ way⟫, we
-  smoke column. What was that? It just stood⟪ there⟫ in the
-  fish from a contaminated body of water is a valid⟪ one⟫, it
-  later would be more mature. I hope that's⟪ right⟫ it's
-  agree. I know I'm the minority in this⟪ situation⟫! Don
-  that were popular within Anthropology and elsewhere at that⟪ time⟫. American

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  for 2-6 days at a⟦ time⟧  →  2-6 days at a⟪ time⟫ as  (0.99, h2)
-  from the manner in which it used to⟦ be⟧  →   manner in which it used to⟪ be⟫.  (0.97, h2)
- , it doesn’t have to be this⟦ way⟧  →   doesn’t have to be this⟪ way⟫!  (1.00, h2)
-  down. At least there was no fire⟦ yet⟧  →   At least there was no fire⟪ yet⟫,  (0.99, h2)
-  popular within Anthropology and elsewhere at that⟦ time⟧  →   Anthropology and elsewhere at that⟪ time⟫.  (0.95, h2)
-  the largest collection of heat mortality figures to⟦ date⟧  →   collection of heat mortality figures to⟪ date⟫.  (0.98, h2)

### L23 kv1

#### L23 kv1 c0 (head h6) — work 0.012, rate 0.504 | cos(k, init)=0.34, cos(q, init)=0.59, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`: ). · +. ·  ). ·  Verona ·  Juliana · . · 创造条件 ·  Roi  *(init: 心性 ·  Siena · 仁爱 · 灸 ·  saline)*
- `key S_z`: 创造条件 · +. ·  //. · 的部位 ·  Verona ·  wins · _atoms ·  ).  *(init: 心性 ·  Speaker · keletal ·  saline ·  Asset)*
- `key R`: ?" · ?\\ · ()? · 多得 · \n\n · 席之地 · ?$ · añ  *(init: urf · 相反 · ilog ·  ;) · \n\n)*
- `key R_z`: 多得 · ][ · ;" · ?" · ?". ·  Gi ·  In · ?$  *(init: urf ·  However · (){ · ){ · :{)*
- `query S`:   · \n · . ·  " ·  pornstar · (). · orum · ventus  *(init:  pornstar ·  salope · enticator · ALI · flare)*
- `query S_z`: enerator · (). ·  }. · 认识到 · ()). · '). · uite ·  API  *(init: eltas · ALI · 丝毫 · 抗生素 ·  falla)*
- `query R`: \xa0 · ́ ·  - ·  — · \n\n · _outline · zew · \n  *(init: \n\n ·   \n · \n ·  """. ·  \n\n)*
- `query R_z`:  — · _outline ·  - · 谈起 ·  regain · oz · FW · ulong  *(init:  However ·  These · \n\n · '). · .carousel)*

**Top keys:**

-  within the brain, that we may have otherwise missed⟪.⟫⏎⏎“This
- perceptions of unknown cause" is a better term⟪.⟫ 1
-  the league will transform them into quasi-governmental agencies⟪.⟫⏎⏎And
-  global heat-related deaths could be blamed on global warming⟪.⟫ These
-  factors, which I'll go into in a moment⟪.⟫ As for
-  in a way that was interpretable,” said Moses⟪.⟫⏎⏎The
-  see decisions on interest rates taken in a foreign country⟪.⟫ Then there
-  they are needed, spread evenly throughout communities⟪.⟫⏎⏎This

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  careful not to close the door behind her⟦.⟧  →   to close the door behind her⟪.⟫⏎  (0.32, h6)
-  end not long before it begins to rain⟦.⟧  →   long before it begins to rain⟪.⟫ In  (0.26, h6)
-  ever so slightly and settled down with satisfaction⟦.⟧  →   slightly and settled down with satisfaction⟪.⟫⏎⏎  (0.35, h6)
-  is struggling to convince himself most of all⟦.⟧  →   to convince himself most of all⟪.⟫⏎⏎  (0.36, h6)
-  sadness? Look for a prolonged Saturn transit⟦.⟧  →   Look for a prolonged Saturn transit⟪.⟫ Despite  (0.73, h6)
-  is irrelevant anyway to define our present character⟦.⟧  →   anyway to define our present character⟪.⟫ I  (0.45, h6)

#### L23 kv1 c134 (head h6) — work 0.010, rate 0.418 | cos(k, init)=0.43, cos(q, init)=0.29, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`: \n ·   · . · ) · \n\n · ). · , ·  is  *(init:  SOS ·  cortisol ·  Compass ·  DPP ·  Nú)*
- `key S_z`: します · 的发现 · )). ·  quando · ). ·  cuando ·  sont · ].  *(init: 幫助 · 我知道 · 信任和 · 帮助他 ·  surrender)*
- `key R`: 并对 · rogen · ooo · ooke · */ · 】, · ilus · lords  *(init: ## · assistant ·  ourselves · 或部分 · ###)*
- `key R_z`: 并对 ·  having · 并进行 ·  growing · 工信部 · _VERBOSE · 并被 · )',  *(init: assistant · <p · (buf · =ax ·  saison)*
- `query S`:   · \n · . ·  " · s · \n\n · 1 · 2  *(init:   · \n ·  " · “ · .)*
- `query S_z`:  kata · 点是 · 向 · 问 · dependence · 不接受 · 猎 · 投向  *(init: 箭 · 白糖 · 销 · 疏 · 堕)*
- `query R`: ### · oriously · ## · onation · ̀ · ibility · **: · flate  *(init: <¦im_end¦> · ### · 发布于 · ## · <think>)*
- `query R_z`: ibility · declare · 这下 · ughty · ### · onation · ics · ugins  *(init: plib ·  perks · 发布于 · \tch ·  conviction)*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
-  okay : Action, activity and the chance to play⟪⏎⏎⟫56
- 11 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  science by showing us the inner workings of our brains⟪⏎⏎⟫The incredible
-  November 1st 2015.⟪⏎⏎⟫All posts
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
-  you when best to take si and what dosage?⟪⏎⏎⟫I have
- 1, 2015 Portland, OR⟪⏎⏎⟫Center for

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  best to take si and what dosage?⟦⏎⏎⟧  →   take si and what dosage?⟪⏎⏎⟫I  (0.47, h6)
- 920c_b (1)⟦⏎⏎⟧  →  0c_b (1)⟪⏎⏎⟫I  (0.66, h6)
- 000 to take military training course⟦⏎⏎⟧  →  0 to take military training course⟪⏎⏎⟫With  (0.99, h6)
-  Oct / Nov 2009⟦⏎⏎⟧  →   Nov 2009⟪⏎⏎⟫Pin  (0.97, h6)
-  find the real problems affecting the Dodgers.⟦⏎⏎⟧  →   real problems affecting the Dodgers.⟪⏎⏎⟫While  (0.83, h6)
-  officer for the Media & Democracy program.⟦⏎⏎⟧  →   the Media & Democracy program.⟪⏎⏎⟫Mike  (0.91, h6)

#### L23 kv1 c173 (head h6) — work 0.010, rate 0.422 | cos(k, init)=0.35, cos(q, init)=0.46, cos(k, q)=+0.62

**Lens reads (trained; init in parentheses):**

- `key S`: work · 工作 · collection ·  work ·  Number ·  number ·  collection ·  body  *(init: 件 · 进 · 科 · 场 · 人)*
- `key S_z`: Collection · Definition · Product · Group ·  trabajo ·  Collection ·  Number · /action  *(init: _time ·  Function · 点 ·  Time · Function)*
- `key R`: fully · less · lessly · lessness · ively ·  Qaeda · itive · ally  *(init: lessly ·  fois · fully · less · -fashioned)*
- `key R_z`: -of · Lost · 贩 · foto · 血壓 · keeping · tweet · itive  *(init:  Miranda · -threatening · appar ·  premier ·  fois)*
- `query S`:   · \n ·  " · . · ability · “ · 式 · \n\n  *(init: \n ·   · work · 点 · 0)*
- `query S_z`: point ·  Function ·  Value ·  Number · Function · value · type · 工作  *(init: point · Object · product · 工作 ·  product)*
- `query R`: fully · -of · edly · ings · less · sWith · ‑ · lessly  *(init: wards · fully · sWith · -of · lessly)*
- `query R_z`: fully · -of · keeping · lights · /function ·  of · ings · less  *(init: -of · plates · SKIP · -bodied · wards)*

**Top keys:**

-  we had a way to make spectrometers an⟪ order⟫ of magnitude
-  did the Dodgers defense get so bad? While new⟪ field⟫ing metrics
-  there is a mathematically defined surface called an⟪ event⟫ horizon that
- In technical analysis, we may use confluence of⟪ direction⟫ for 
-  difference between these two concepts. In this analogy,⟪ activity⟫ is what
-  lowest of the low. Treated as menial⟪ task⟫ slaves,
-  that the probability of their deriving immediately from the same⟪ point⟫ source is
-  chronic care management or for that matter in health care⟪ service⟫ innovation nearly

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a way to make spectrometers an⟦ order⟧  →   to make spectrometers an⟪ order⟫ of  (0.94, h6)
- , bid/ask vs. trades,⟦ order⟧  →  /ask vs. trades,⟪ order⟫ book  (0.97, h6)
-  our large ordering resume by making into our⟦ property⟧  →   ordering resume by making into our⟪ property⟫ and  (0.98, h6)
-  can’t stay balanced up there forever.⟦ Activity⟧  →   stay balanced up there forever.⟪ Activity⟫ is  (0.74, h6)
-  a gorgeous shape, and has tons of⟦ space⟧  →   shape, and has tons of⟪ space⟫ inside  (0.86, h6)
- . However, in many people, every⟦ weight⟧  →  , in many people, every⟪ weight⟫ is  (0.98, h6)

#### L23 kv1 c218 (head h6) — work 0.010, rate 0.484 | cos(k, init)=0.42, cos(q, init)=0.54, cos(k, q)=+0.42

**Lens reads (trained; init in parentheses):**

- `key S`:   · \n · . ·  " ·     ·  things · icky · theless  *(init:   · \n · hle ·  " · 2)*
- `key S_z`:  incredibly · 彼此的 · 他們的 · 回来的 · 地方的 · 很容易 · 都有自己的 · 到来的  *(init: hle · 对方的 · pose · athed · 场面)*
- `key R`:  latter ·  following · oretical ·  same · odore · gmail ·  aforementioned · following  *(init: oret ·  majority ·  latter · oretical ·  entire)*
- `key R_z`:  so ·  following · gmail ·  abdominal ·  present · following ·  simplest ·  second  *(init:  majority ·  dreaded · oret ·  likes · 冷热)*
- `query S`:   · \n · . ·  " · \n\n · ( · 2 · s  *(init:   · \n ·     ·  \n · .)*
- `query S_z`: 方的 · ated ·  applied ·  same · 来的 · enerate ·         · the  *(init: allenges ·  challenged · ание · -str ·  challenges)*
- `query R`:  same ·  latter · ses · oret · oretical · usual ·  usual · same  *(init: ses · oretical ·  same ·  latter · oret)*
- `query R_z`:  same ·  original · usual · ses · same · original ·  usual · Same  *(init:  same · ses ·  original · same · sel)*

**Top keys:**

- , it is unlikely you would die from it.⟪ The⟫ general consensus
-  was surreptitiously recorded on tape.⏎⏎⟪The⟫ only way
- ya Isoflavones and Vitamins⏎   ⟪ The⟫ Group for
-  any less right to use it than rUK?⟪ The⟫ No campaign
-  many others⏎⏎Severely Obese Male⏎⏎⏎⟪The⟫ USA spends
-  from other members on this facebook group.⏎⏎⟪The⟫ history of
- ' sources that we've all come to love?⟪ The⟫ only teen
-  the editor to define and explain each disorder.)⏎⏎⟪The⟫ term "

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  is unlikely you would die from it.⟦ The⟧  →   you would die from it.⟪ The⟫ general  (0.62, h6)
-  those who stand higher off the ground.⟦ The⟧  →   stand higher off the ground.⟪ The⟫ issue  (0.93, h6)
-  we do that in the hardware itself?⟦ The⟧  →   that in the hardware itself?⟪ The⟫ advantage  (0.94, h6)
-  right to use it than rUK?⟦ The⟧  →   use it than rUK?⟪ The⟫ No  (0.91, h6)
- ptitiously recorded on tape.⏎⏎⟦The⟧  →  iously recorded on tape.⏎⏎⟪The⟫ only  (0.89, h6)
-  average Joe uploading videos to the site.⟦ The⟧  →   uploading videos to the site.⟪ The⟫ videos  (0.90, h6)

