# Stage 4 Unit Cards: Qwen/Qwen3.5-2B — `tga_canon_joint_s2k`

Frozen pre-norm SiLU DGA (NoPE), 64 held-out DCLM docs. Each featured unit shows its S-lens & R-lens weight reads (trained vs. ICA init, with cosines in the residual metric), its top key firings `⟪ ⟫`, and its top attention events `⟦query⟧ → ⟪key⟫`.

## Per-layer population summary (student forward pass)

| layer | firing rate (z > b) | key PR | work PR |
|---|---:|---:|---:|
| L3 | 0.515 | 29.9 | 45.7 |
| L7 | 0.491 | 29.9 | 46.2 |
| L11 | 0.497 | 34.5 | 51.2 |
| L15 | 0.500 | 31.8 | 50.3 |
| L19 | 0.492 | 31.2 | 51.1 |
| L23 | 0.501 | 29.4 | 45.9 |

## Featured units (top by work share per KV head)

### L3 kv0

#### L3 kv0 c204 (head h3) — work 0.023, rate 0.572 | cos(k, init)=0.29, cos(q, init)=0.22, cos(k, q)=+0.54

**Lens reads (trained; init in parentheses):**

- `key S`: …the · 版下载 · ('<? · :The ·  Www · ?... · “When · (WebDriver  *(init:  unmist · Sadly ·  thankfully ·  disastr ·  fortunately)*
- `key S_z`: ('<? · (END · 版下载 · (resultado · (TABLE · ("<? · (WebDriver · ,'%  *(init:  Unfortunately ·  lovely · Sadly ·  Sadly ·  thankfully)*
- `key R`: 气和 · cono · ately · Four · fully · :left ·  over · .segment  *(init:  here · ).</ · udian · ith · /))*
- `key R_z`: .segment · _over · (exc · Four · (work · .over · :left ·  Over  *(init:  here ·  lbs · 适配器 ·  pts · dff)*
- `query S`: .gov ·  “[ · caption · allahu · DOCTYPE · ?url · amaha ·  Qaeda  *(init: 版下载 ·  incarcer · 出奇 ·  disastr · 郸)*
- `query S_z`: amacare · ?url · :Get · DOCTYPE · caption ·  “[ ·  cialis ·  NAMES  *(init: 游戏下载 · :! · 幾次 · 層的 · 行业的发展)*
- `query R`:  that ·  rather · 论坛上 · fully ·  without ·  quite · feld ·  fours  *(init: :... · :. · .). ·  !) · ?),)*
- `query R_z`: (Source ·  ケ · 论坛上 ·  seven ·  nine ·  tamaño ·  five ·  eight  *(init: :. ·  Coin · 将此 · :... ·  intrigued)*

**Top keys:**

-  gradually progresses toward dementia and paralysis.⏎⏎Pell⟪agra⟫: A
-  the motivation of the girls is immense.”⏎⏎L⟪ior⟫a M
-  later. Basically, it's a measure of how⟪ easy⟫ your landing
- ova explosion.⏎⏎More than two dozen stellar black⟪ holes⟫ have been
-  first base.⏎⏎That being said, James L⟪oney⟫ is
-  and elsewhere at that time. American anthropologist Ruth⟪ Benedict⟫ helped develop
-  your sysadmins about a VPN connection.⏎⏎share⟪¦⟫improve
-  approvals from.⏎⏎Q: So where do you⟪ see⟫ growth happening

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a nutritionist, either by phone or⟦ in⟧  →   with a nutritionist, either⟪ by⟫ phone  (0.75, h3)
- http://www.jhpr.ir/article⟦_⟧  →   eprint = {http://⟪www⟫.j  (0.42, h3)
-  how easy your landing page is to navigate⟦,⟧  →  , it's a measure of⟪ how⟫ easy  (0.16, h3)
-  did do something stupid. I thought it⟦ was⟧  →   did do something stupid. I⟪ thought⟫ it  (0.82, h3)
- That smoke column. What was that?⟦ It⟧  →   smoke column. What was that⟪?⟫ It  (0.27, h3)
- , it was never just a little squeeze⟦.⟧  →   hugged you, it was never⟪ just⟫ a  (0.44, h3)

#### L3 kv0 c121 (head h3) — work 0.022, rate 0.638 | cos(k, init)=0.24, cos(q, init)=0.21, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`: :The · amaha ·  Www · maxcdn ·  viagra · 'name · ="\'+ ·  ohio  *(init: 先是 · 在某 · 某 ·  initially · 豆)*
- `key S_z`: 'name ·  absl · ="\'+ · Ljava ·  Praia ·  chicago ·  levitra · mojom  *(init: 先是 · 两年前 ·  strcpy · 在某 ·  aveva)*
- `key R`:  nemlig ·  quite · ‘s · 气和 · xes ·  garner · 不在于 ·  previously  *(init: 可不是 ·  conglomer · QT · 樊 · ByEmail)*
- `key R_z`: Compet · 不在于 ·  rated · 資料庫 ·  carrot · Xem · 裝置 · 探测器  *(init: .new ·  conglomer · 可不是 · QT ·  gnome)*
- `query S`: hostname · beth ·  Thrones · .exports · [" · 本站 · osomes ·  Thief  *(init: 上次 · 先是 ·  initially ·  recently · 年初)*
- `query S_z`: hostname ·  Thief ·  wrestler · infeld ·  dated ·  inaugural · edition ·  Joomla  *(init: 上次 · 年前 · 年在 · 三年前 · 年初)*
- `query R`:  nemlig · —which · —who ·  called · —— ·  — · 而不 · —  *(init: enzie · 下同 · 同上 · 司 · izen)*
- `query R_z`:  nemlig ·  called ·  — · 入市 · 而不 ·  Compass · —which ·  llamada  *(init: 葉 · enzie ·  C · 司 · -cluster)*

**Top keys:**

-  Harry Potter, but I wouldn't agree. I⟪ know⟫ I'm
-  had their own zoning and ordinances. In St.⟪ Louis⟫, you
- 's worst offseason decisions, especially when a guy like⟪ Felipe⟫ Lopez went
-  lethargy, deteriorated hygiene emotional instability,⟪ depression⟫, and
-  hand fractured. My brother Krish and his friends were⟪ playing⟫ a version
-  is a visible star. A handful of stellar black⟪ holes⟫ have also
- otripsy before endoscopic removal. Most stones⟪ can⟫ be successfully
-  are ridiculously easy to make. But, I am⟪ not⟫ against using

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  scoundrel. Well her opinion,⟦ but⟧  →  rel. Well her opinion,⟪ but⟫ such  (0.40, h3)
-  I wouldn't agree. I know I⟦'m⟧  →   I wouldn't agree. I⟪ know⟫ I  (0.64, h3)
-  tourism,”5 for several reasons. First⟦,⟧  →   to tourism,”5 for several⟪ reasons⟫.  (0.88, h3)
- itt's natural position is third base,⟦ which⟧  →   DeWitt's natural position⟪ is⟫ third  (0.69, h3)
-  isn't, the team isn't,⟦ and⟧  →   entity, but the NFL isn⟪'t⟫,  (0.18, h0)
-  holes have also been discovered in neighboring galaxies⟦.⟧  →   holes have also been discovered in⟪ neighboring⟫ galaxies  (0.23, h0)

#### L3 kv0 c241 (head h3) — work 0.017, rate 0.447 | cos(k, init)=0.04, cos(q, init)=-0.02, cos(k, q)=-0.75

**Lens reads (trained; init in parentheses):**

- `key S`:   ·  ( · ( · 0 · 6 · 3 · 5 · （  *(init: /entity · ,number · :host · 壞 · mot)*
- `key S_z`:  leg · _Content ·  ( · – ·  – · — · об ·  hand  *(init: /entity · .database · :host · >', · /database)*
- `key R`: ？ · teste · 自然 · ?\\ · ‑ · avel · \\'\\ ·  \\"  *(init:  themselves · rollo · 催眠 · Hosting ·  dorm)*
- `key R_z`: ・ · ernote · 友人 · 派遣 · teste · 十方 · \t\r\n · 私募  *(init:  dorm ·  Din ·  Morr · 催眠 · Hosting)*
- `query S`: amaha · :The ·  POLITICO · ’T ·  Www ·  “[ · ?... ·  viagra  *(init: 说话的 · 求 · normalized ·  normalized · 乏)*
- `query S_z`: amacare · :The ·  viagra ·  levitra · “One · 'name · “All · “In  *(init: 说话的 · normalized ·  normalized · 旁边的 ·  Hasta)*
- `query R`: atively · fully ·  over ·  that · 气和 · ‘s · xp · 论坛上  *(init: uelle · 分析问题 · 了一般 · ?) · 不解)*
- `query R_z`:  over · Compet · 论坛上 · xp · Xem · ('</ ·  ケ · 霾  *(init:  problème ·  Tradition ·  cons ·  problema · uelle)*

**Top keys:**

- It seems simple enough. Should Scotland be an independent⟪ country⟫? Yes
-  which reached 5 cm, from the Ediac⟪aran⟫ Khat
-  as more than 60,000⟪ dead⟫ or missing
- 're completely stripped of everything that had made them a⟪ living⟫ creature.
- : Make spectrometers using a patented coded-ap⟪erture⟫ technology for
- The Local Catch: Haag and Sons⏎⏎Making a⟪ living⟫ off of
- 00 to take military training course⏎⏎With the⟪ enthusiastic⟫ support of
-  star Empty star Empty star⏎1.2 out⟪ of⟫ 5

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . The explanation I came with is that⟦ I⟧  →   explain:⏎⏎One of my⟪ protagonist⟫ closest  (0.12, h0)
-  missed.⏎⏎“This really makes me,⟦ and⟧  →   missed.⏎⏎“This really makes⟪ me⟫,  (0.10, h0)
-  Martell Brothers Studios⏎Martell Brothers⟦ Studios⟧  →  ell TV", a free mobile⟪ application⟫ to  (0.13, h0)
-  the game. Moving forward, the Dodgers⟦ are⟧  →  . Moving forward, the Dodgers⟪ are⟫ going  (0.06, h0)
-  expecting to remote into another office server on⟦ your⟧  →  003 on my network⟪.⟫ But  (0.06, h2)
- , depression, and delusions of grand⟦eur⟧  →   Medical Causes of “Schizophren⟪ia⟫”  (0.08, h2)

#### L3 kv0 c157 (head h3) — work 0.016, rate 0.589 | cos(k, init)=0.18, cos(q, init)=0.21, cos(k, q)=+0.49

**Lens reads (trained; init in parentheses):**

- `key S`: amaha · 'https · :The ·  Raqqa · "https · /AFP · 'name ·  viagra  *(init: NASDAQ · poster · omorphic · moid ·  Gundam)*
- `key S_z`: 'https · 'name · (TABLE · 聖經 · 鴨 · amacare · .sha ·  ----------------------------------------------------------------------------  *(init: 显得更加 · moid · NASDAQ ·  '_', ·  Gundam)*
- `key R`: fully ·  thats ·  flo ·  upon ·  over · 气和 · ‘s · ths  *(init: _r · 也可以使用 ·  consequential · _a · 对未来)*
- `key R_z`:  Derek · _equ · Ком · Compet · (exc ·  thats ·  Over · Over  *(init: _r · _a · 也可以使用 · _R · 对冲)*
- `query S`: DOCTYPE · 应当按照 · 火烧 · .proto · atha · .exports · anity · .vue  *(init:  pornstar · heimer ·   ·  Thrones · 功)*
- `query S_z`: DOCTYPE · 单位和个人 · lymp · /tcp ·  Computers · 卡路 · .vue · ocode  *(init:  Thrones ·  pornstar · 九州 · heimer · FUNCTION)*
- `query R`:  to ·  of ·  altogether ·  from ·  that · xes ·  at ·  whenever  *(init:  or ·  billing ·  which ·  future · 使用后)*
- `query R_z`: _to · People · 的教师 · 等产品 ·  is ·  at · ologists ·  THAT  *(init:  billing ·  Billing · 如何使用 · 的未来 ·  mushroom)*

**Top keys:**

-  good distinction: running vs. competing.⏎⏎He⟪ath⟫: It
- oma de Gramenet.⏎⏎Santa Coloma de⟪ Gram⟫enet⏎⏎
-  up there forever. Activity is not enough.⏎⏎⏎⟪Is⟫ e-learning
-  or even first base.⏎⏎That being said,⟪ James⟫ Loney
-  sysadmins about a VPN connection.⏎⏎share¦⟪im⟫prove this
-  put it right in front of the users."⏎⏎⟪Mart⟫ell Brothers
-  your sister in high school, btw.⏎⏎D⟪egg⟫jr said
-  and female soldiers.”⏎⏎Rabbi Eli Sad⟪an⟫

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  all caffeinated of course.⏎⏎nothing⟦ like⟧  →   caffeinated of course.⏎⏎⟪nothing⟫ like  (0.80, h3)
-  grace.⏎⏎When he hugged you,⟦ it⟧  →   holding hands during grace.⏎⏎⟪When⟫ he  (0.84, h3)
-  glare and sway of simply being an activity⟦?⟧  →   Activity is not enough.⏎⏎⏎⟪Is⟫ e  (0.51, h3)
-  if you have to do it in PHP⟦,⟧  →   if you have to do it⟪ in⟫ PHP  (0.20, h0)
-  understood Gandhi such.⏎As for misog⟦yny⟧  →   Gandhi such.⏎As for⟪ misog⟫yny  (0.63, h0)
-  agency. Wait ...⏎⏎Are Sports Le⟦agues⟧  →   agency. Wait ...⏎⏎Are⟪ Sports⟫ Le  (0.65, h0)

### L3 kv1

#### L3 kv1 c86 (head h6) — work 0.030, rate 0.622 | cos(k, init)=0.44, cos(q, init)=0.21, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`: amaha · :The · /AFP · 'https ·  Www ·  Raqqa ·  viagra · ?...  *(init: .gov · asm · ，《 · .plist · 《)*
- `key S_z`: 'name ·  washington · :The ·  Raqqa · ="\'+ ·  chicago · 聖經 · 'https  *(init: asm ·  《 ·  hath · ，《 · .plist)*
- `key R`: 气和 · ‘s ·  thats ·  over · fully ·  flo · atively · xp  *(init: ing ·  owing ·  and · elf ·  of)*
- `key R_z`: Compet · Ком · Over ·  Over ·  thats · Four · (work · .segment  *(init:  owing ·  and · .packet · ceph · elf)*
- `query S`:  pornstar · 过头 ·  Thrones ·  " · .gov ·   · s · ::{  *(init: ozo · ignon · armor · 社会化 · 事业)*
- `query S_z`:  Thrones · 文帝 · 过头 · VICES · infeld · ichick · ::{ · 法西斯  *(init: ozo · isplay · MENU · Validity · 著名)*
- `query R`:  that ·  versus · ornos ·  \n\n ·  nemlig · bos · 而未 ·  zil  *(init: ozo · HAL · 非常不错 · 肠 ·  incarn)*
- `query R_z`: hpp ·  Connect · _compress · 可以将 · _connect · ornos ·  Mesa · Connect  *(init: _CF · HAL · _il · 非常不错 · _actor)*

**Top keys:**

-  the motivation of the girls is immense.”⏎⏎L⟪ior⟫a M
-  first base.⏎⏎That being said, James L⟪oney⟫ is
-  your sister in high school, btw.⏎⏎D⟪egg⟫jr said
-  harmful changes is determined. gyno nipples fat inverted⟪ Ag⟫gravated
-  gas tank on your car leaked, would you shr⟪ug⟫ your shoulders
- , and Other Words - Nigel Volokh Nap⟪pe⟫ Number:
-  lower-bound threshold. Jill Stein and Evan McMull⟪in⟫ raised less
-  the plot and eventual murder of Caesar. Hyt⟪ner⟫’s decision

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  isn't, the team isn't,⟦ and⟧  →   Authority actually is a government entity⟪,⟫ but  (0.36, h6)
-  leaked, would you shrug your shoulders⟦ and⟧  →   car leaked, would you shr⟪ug⟫ your  (0.56, h6)
-  what is keeps you there on the wire⟦,⟧  →   In this analogy, activity is⟪ what⟫ is  (0.36, h6)
- . Instead of asking themselves "what happened⟦",⟧  →   all but successful. Instead of⟪ asking⟫ themselves  (0.55, h6)
-  be more athletically-inclined⟦ than⟧  →  's ageing hippies must be⟪ more⟫ ath  (0.21, h6)
-  interior voice within then your people, job⟦,⟧  →   interior voice within then your people⟪,⟫ job  (0.38, h6)

#### L3 kv1 c75 (head h6) — work 0.011, rate 0.423 | cos(k, init)=0.38, cos(q, init)=-0.02, cos(k, q)=-0.71

**Lens reads (trained; init in parentheses):**

- `key S`:   ·  ( · ( · （ · 6 · 0 · ** · 8  *(init: 何方 · uly · cul · 将这 · 供)*
- `key S_z`: 以便 · \tinfo · 我等 · 便宜 · 奴婢 · して · 我心里 · _idx  *(init: 何方 · 終了 · ْد · 各处 · 事由)*
- `key R`: ?\\ · ？ · \\'\\ · 命 · \\" · \\"\\ · ‑ · 老夫  *(init: 命 · \n\n · ...\\ · \n\n\n\n\n\n\n\n\n · ...")*
- `key R_z`: 心想事成 · _CMD · 吉祥 · 老夫 · \tdir · 命 · 投手 · \t\r\n  *(init: ........... · \t\t\t\t\t\t\t   · 命 · _Field · 朕)*
- `query S`: amaha ·  “[ · ’T ·  POLITICO · "https · 'https ·  Www · :The  *(init: 子了 · 結束後 · 落下 · imeline · 续)*
- `query S_z`: amaha · amacare · :The · “In ·  Www ·  viagra · 'https ·  POLITICO  *(init: 結束後 · 燈 · 子了 · 视频的 · 旅途中)*
- `query R`: ‘s ·  over · atively ·  perhaps · 论坛上 · 气和 ·  that ·  quite  *(init: ..." · acles · isations · /UI · …")*
- `query R_z`:  over · 论坛上 · Four · Compet · Xem · ;padding ·  Moore · =all  *(init:  PLL · /UI · 令你 · isations ·  tit)*

**Top keys:**

-  of November 1st 2015⟪.⟫⏎⏎All
-  were once normal mobians who had been subjected to⟪ the⟫ roboticization
-  location for Guillermo’s Furniture Store to thrive due to⟪ the⟫ abundant supply
-  Windows Server 2003 on my network⟪.⟫ But what
-  one imap server to another , without any data loss⟪.⟫⏎⏎share
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
- FI 211 Oct / Nov 2⟪0⟫09
- 3 timeframes to roughly gauge bias of market now⟪.⟫ Similarly,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- a Minka, the head of the⟦ religious⟧  →   Ari Gross is The Times of⟪ Israel⟫'s  (0.41, h6)
-  range continues to decline.⏎⏎Raf⟦ael⟧  →  What's wrong with the⟪ Dodgers⟫?  (0.23, h6)
- 7-101}, year =⟦ {⟧  →  101}, year =⟪ {⟫2  (0.42, h7)
-  one of Guillermo’s distributors. One of⟦ Guillermo⟧  →   Store Concepts Paper Sonora,⟪ Mexico⟫ was  (0.09, h6)
- , where minuscule rations of⟦ rice⟧  →  Despite disaster,⟪ Myanmar⟫ holds  (0.43, h6)
- Both your outbound firewall/router and the firewall⟦/router⟧  →   remotely to another Server running Windows⟪ Server⟫   (0.08, h6)

#### L3 kv1 c13 (head h7) — work 0.010, rate 0.374 | cos(k, init)=0.55, cos(q, init)=0.51, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`: \n\n · —and ·  \n\n · \n\n\n · 将此 · \n\n\n\n\n\n\n\n\n\n · 将这 ·    \n\n  *(init: 肿 ·  pornstar · umba · 方舟 ·  )*
- `key S_z`: (beta · 还想 · 到您 ·      \n\n · "]\'). · 将此 · या · <¦im_start¦>  *(init: ()" · TITLE · 方舟 · egar · 肿)*
- `key R`:  ________ ·  ____ · ``` ·     · ____ ·  _____ · wand · bens  *(init: ____ ·  ____ · ________ ·  ___ · <think>)*
- `key R_z`: \tz ·  Heid ·  ________ ·  KOR · \to · _auto · 医疗器械 · 院的  *(init: ____ ·  ____ · ________ · ____________ ·  ________)*
- `query S`: ilmington · iturismo · ventus ·  “[ ·  pornstar · #" · hawks ·  wordpress  *(init:  pornstar · Lorem · aray · registry · 中央八项规定)*
- `query S_z`: iturismo ·  Catania · ilmington · ouston · "People · "They · Tonight · registry  *(init: 中央八项规定 · _REGISTRY · Lorem ·  sabar · Rooms)*
- `query R`: lings · 's · uito · 缠 · 的这些 · 气和 · 的任何 · 粱  *(init:  overturn · azen · heng · ded · overn)*
- `query R_z`: (product · 缠 · 元钱 ·  Sitting · .with ·  engages · 粱 ·  engaged  *(init:  overturn · Rect · _t · _x · _k)*

**Top keys:**

-  November 1st 2015.⟪⏎⏎⟫All posts
- 2,000 to take military training course⟪⏎⏎⟫With the
- iscate ichnogenus Nenoxites.⟪⏎⏎⟫A similar
-  science by showing us the inner workings of our brains⟪⏎⏎⟫The incredible
- 11 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  terms of tax breaks, and here's why:⟪⏎⏎⟫Tax dollars
-  choices" about my story. Let me explain:⟪⏎⏎⟫One of
-  too little past data does not give accurate prediction.⟪⏎⏎⟫(1

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  interpretation of such ichnofabrics.⟦⏎⏎⟧  →  ogenus Nenoxites.⟪⏎⏎⟫A  (0.34, h7)
-  you need, at what frequency.⏎⏎⟦share⟧  →   the 2-minute tour ×⟪⏎⏎⟫In  (0.25, h6)
-  (even though it was definitely planned!).⟦⏎⏎⟧  →   he has been fighting for.⟪⏎⏎⟫Following  (0.24, h7)
-  to explore the brain in three dimensions.⟦⏎⏎⟧  →   just how our brains work.⟪⏎⏎⟫Util  (0.29, h7)
-  citizen and accept this money. ⟦⏎⏎⟧  →   evenly throughout communities.⟪⏎⏎⟫This  (0.27, h7)
-  who are anxious to attend to everything.⟦⏎⏎⟧  →   of both freedom and productivity.⟪⏎⏎⟫What  (0.27, h7)

#### L3 kv1 c229 (head h6) — work 0.009, rate 0.499 | cos(k, init)=0.42, cos(q, init)=0.46, cos(k, q)=+0.19

**Lens reads (trained; init in parentheses):**

- `key S`: (mon · 旗舰 · 大臣 · 天台 · 山顶 · 心心 · 倒霉 · 海盗  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n · \t\t\r\n\t\t\r\n ·         \n        \n        \n · \t\r\n\t\r\n)*
- `key S_z`: 死ぬ · (mon · 海豚 · 驚人 · .ylim · 武当 · 火車 · 采矿  *(init: \t\t\r\n\t\t\r\n · _minute · \t\t\r\n · 不过他 ·  Sk)*
- `key R`:  nearing · ",- · 的最 · .nt · 一个重要 · 的上 · 涯 · auch  *(init: unist · 照样 · leigh · Authenticated · iceps)*
- `key R_z`: .nt ·  nearing · 变压器 · (nt · (PyObject · .appspot · ",- · 電視  *(init: .springframework · Authenticated · 照样 · 城南 · 西门子)*
- `query S`: “ · 游 · sson · 枝 · 斯卡 · 柄 · 美洲 ·    *(init: 居高 · 巡 · 主 · quiv · 团队)*
- `query S_z`: 叼 · 美洲 · 柄 · 近战 · 狠 ·  nasc · ffin · 臼  *(init: 团队 · 存活 · 收尾 ·  staples · 居高)*
- `query R`: fication · 蒂斯 · ocket · -ish · 接近 · loff · -ups · jes  *(init: [,] · alte · 之死 · mons · AsString)*
- `query R_z`: 接近 ·  dansk · -over · 门店 · 近乎 · 蒂斯 · 用手指 · Talk  *(init: AsString · 之死 ·  Jum ·  Rio ·  linkage)*

**Top keys:**

- 2011⏎⏎Black Hole⏎⏎A black⟪ hole⟫ is a
- tails⏎⏎Information on the use of egg whites in⟪ cocktail⟫ recipes⏎⏎
-  brought together three scholars to discuss the state of campaign⟪ finance⟫ on presidential
- . It's the dirty little secret of the junior⟪ tennis⟫ world,
- ⏎⏎One feature that I really wanted in a standing⟪ desk⟫ is some
- 6⏎⏎Twenty-Nine Medical Causes of “Sch⟪izophren⟫ia”
-  compelling show⏎⏎Let me quickly tell you why Indian⟪ Idol⟫ is becoming
- facebook group.⏎⏎The history of franchised board⟪games⟫ is not

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  has this to say:⏎⏎"Junior⟦ tennis⟧  →  's involvement with highly competitive junior⟪ tennis⟫.  (0.34, h7)
- One feature that I really wanted in a⟦ standing⟧  →  Simple Adjustable Standing⟪ Desk⟫⏎⏎  (0.78, h5)
-  to make a better cocktail.⏎⏎C⟦ock⟧  →   you are an avid fan of⟪ cocktails⟫.  (0.25, h7)
-  starting rotation and bullpen have struggled, the⟦ Dodgers⟧  →   find the real problems affecting the⟪ Dodgers⟫.  (0.30, h7)
-  escape were first considered in the 1⟦8⟧  →  . Quantum mechanics predicts that black⟪ holes⟫ emit  (0.16, h6)
-  that brought to life some the Harry Potter⟦ films⟧  →   brought to life some the Harry⟪ Potter⟫ films  (0.48, h6)

### L7 kv0

#### L7 kv0 c5 (head h1) — work 0.012, rate 0.399 | cos(k, init)=0.23, cos(q, init)=0.48, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n · \t\t\n\t\n ·  relent · ywords · 并不代表本网 ·         \r\n\r\n · RecognitionException  *(init:   · \n ·  " · “ · \n\n)*
- `key S_z`: 并不代表本网 · _pll · 从今年 · RecognitionException · .QRect · 點我 · (QtGui · 事實上  *(init: `) · 「 ·  ".", · "] · fusion)*
- `key R`: 和风 · odore · 以下是 · loon · ernity · 又叫 · .au · 理的  *(init: 家事 · 照 · ()` · 班会 · adesh)*
- `key R_z`: ramids · 和风 ·  kj · loon ·  Plugin · ernity · 理的 · 炎  *(init: ()` · _Pl · _W ·  Singular ·  Hans)*
- `query S`:   ·  pornstar · 慰 ·  " · 同居 · theless · “ ·  creampie  *(init:  pornstar ·  " ·   · “ · opathy)*
- `query S_z`: 之巅 · 月以来 · 医疗保健 · 乐趣 · UBLE · 暗影 · 多彩的 · 新生活  *(init: opathy · xiety ·  playable ·  pornstar · [")*
- `query R`: ken · viron · 什么意思 · allet ·  Recom · 管理委员会 · finger · kort  *(init: 月以来 · 月至今 · 听着 · 辙 · \xa0)*
- `query R_z`:  Curse · \tdef ·  Recom · 管理委员会 · viron · \tbar · ken · finger  *(init: 月以来 · 听着 · 的各个 · 月至今 · 友好的)*

**Top keys:**

-  and elsewhere at that time. American anthropologist Ruth⟪ Benedict⟫ helped develop
-  pulsed-field gel electrophoresis (PF⟪GE⟫) analysis
-  is inherently unpredictable?⏎⏎Often times a transit of⟪ Uran⟫us will
-  (MPS III), also known as Sanfil⟪ippo⟫ syndrome,
- ular gland duct with the rest being in the par⟪ot⟫id duct
-  and explain each disorder.)⏎⏎The term "sch⟪izophren⟫ia"
-  bilaterian bioturbation model for their ich⟪nof⟫abrics
- . And twice a week they would show the Flint⟪stones⟫, a

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  most common type of mucopolysac⟦char⟧  →   of mucopolysacchar⟪id⟫osis  (0.18, h2)
-  with the Civil Rights Act of 1⟦9⟧  →   males I see.⏎⏎Title⟪ IX⟫ happened  (0.83, h1)
-  each disorder.)⏎⏎The term "sch⟦izophren⟧  →  .)⏎⏎The term "sch⟪izophren⟫ia  (0.77, h2)
-  chart can often mean in the event the⟦ Uran⟧  →   often mean in the event the⟪ Uran⟫us  (0.23, h0)
-  in MLB in UZR and UZR⟦/⟧  →   dead last in MLB in U⟪ZR⟫ and  (0.60, h1)
-  part of the contemporary art scene on the⟦ Island⟧  →   Finds a Space⏎⏎In Puerto⟪ Rico⟫,  (0.37, h1)

#### L7 kv0 c37 (head h2) — work 0.010, rate 0.536 | cos(k, init)=0.10, cos(q, init)=0.11, cos(k, q)=-0.02

**Lens reads (trained; init in parentheses):**

- `key S`:   · . ·  " · “ · \n ·  “ · " · s  *(init:   · \n ·  " · lest · sert)*
- `key S_z`: 't ·  them · 've · =" · not · more ·  anyway · ("  *(init: 酥脆 · .*) · ") ·  anyway · `))*
- `key R`:  them · 的那种 · 哉 · -headed ·  anymore · ystal ·  literal ·  selves  *(init: 这个问题的 · 这张 · ocket · 另一方 ·  Nationwide)*
- `key R_z`:  me ·  selves · 瓢 · 总而言之 · 哉 · -headed ·  org ·  bad  *(init: 这张 · _App ·  this · _targets · _op)*
- `query S`:  pornstar ·   · \n · “ · izable ·  " · ventus ·  creampie  *(init:  pornstar · enticator ·  creampie ·  AMOLED ·  scrimmage)*
- `query S_z`: izable · 饭碗 · inema ·  unfolding · 懂了 · 深知 ·  transforms ·  unfold  *(init:  melee · _CTX · omorphic ·  grep · 手续费)*
- `query R`:  itself · ام · okol · lett ·  themselves ·  relationships · 来得 · adh  *(init:  where · .force · ocz · ès ·  upon)*
- `query R_z`: '$ · textfield · 来得 · _attrs · ام · _audio · $t · okol  *(init: _pic · .force ·  Jörg · _values · َنْ)*

**Top keys:**

-  him. There is some fighting but I think there⟪ is⟫ more to
-  haven't used this service, so I can't⟪ really⟫ comment on
-  over and over and over again, only hinting⟪ at⟫ the joys
-  there's so much to say, and I feel⟪ I⟫ could never
-  me the questions seem much more fundamental, and much⟪ more⟫ numerous,
-  a man who is struggling to convince himself most of⟪ all⟫.⏎⏎
-  is in genuine structure, and the better for you⟪ to⟫ save as
-  to rub too closely on the blighted arenas beyond⟪ their⟫ schools.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  questions seem much more fundamental, and much⟦ more⟧  →   much more fundamental, and much⟪ more⟫ numerous  (0.41, h2)
-  used this service, so I can't⟦ really⟧  →   service, so I can't⟪ really⟫ comment  (0.46, h0)
-  is simple to identify, but more complex⟦ to⟧  →   to identify, but more complex⟪ to⟫ address  (0.49, h2)
-  There is some fighting but I think there⟦ is⟧  →   some fighting but I think there⟪ is⟫ more  (0.61, h0)
-  the United Nations a few times, but⟦ not⟧  →   Nations a few times, but⟪ not⟫ yet  (0.76, h0)
-  provide other information about the dataset, that⟦ is⟧  →   information about the dataset, that⟪ is⟫ displayed  (0.50, h0)

#### L7 kv0 c40 (head h0) — work 0.010, rate 0.509 | cos(k, init)=0.26, cos(q, init)=0.38, cos(k, q)=-0.02

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n · …the ·  relent · (resultado · 版下载  *(init: \t\t\n\t\n ·         \r\n\r\n · \r\n\t\t\r\n · \t\t\t\t\r\n ·                     \r\n)*
- `key S_z`:  có ·  este · \tthe · ‘s ·  ’ ·  και ·  é ·  diesem  *(init:  plantation ·  PROPERTY ·  Pl ·  property · (card)*
- `key R`: 这儿 · aji · tep · ocate · oted · eben · 做好 · tracts  *(init:  Due · 双方在 · dee · GitHub · aran)*
- `key R_z`: 做好 · 这儿 · (and · 與 · ocate · .Package · 做 · aji  *(init:  Due · GitHub ·  Too ·  HER · Due)*
- `query S`:  pornstar · ventus · theless · bilt · enticator · .gov ·  AMOLED ·  backpage  *(init:   ·  " ·  pornstar · “ · \n)*
- `query S_z`: theless ·  symlink · lassian · 五味 · paced · 遗址 · uccess ·  backpage  *(init:  "${ ·  " · "+ ·  "; · “)*
- `query R`:  that ·  then ·  for · 情况进行 · 铲 ·  regarding · yas · 乓  *(init: atur · A · otation · 同时进行 · zas)*
- `query R_z`:  that ·  for · 乓 · 铲 · yas · 情况进行 · _orders ·  regarding  *(init: A · atur · 要靠 · __ · otation)*

**Top keys:**

-  really good distinction: running vs. competing.⏎⏎⟪He⟫ath:
-  replicate the wiring of the brain.⏎⏎PIC BY⟪ TY⟫LER AR
-  become members of professional associations.}, keywords = {⟪N⟫ursing
-  Centice?⏎⏎David Brady⏎David Brady⏎⟪Br⟫ady:
-  this case, data provider is not shown. The⟪ data⟫ provider,
-  legitimacy to the exclusion of women.”⏎⏎On the⟪ other⟫ side of
-  to date. It was highest to integrate. The⟪ r⟫affle can
- .⏎⏎Santa Coloma de Gramenet⏎⏎Santa⟪ Col⟫oma de

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  speech in a social club. And there⟦ is⟧  →   a social club. And there⟪ is⟫ no  (0.43, h0)
- ⏎⏎Mike: Right, that’s a⟦ really⟧  →  : Right, that’s a⟪ really⟫ good  (0.45, h0)
-  = {2476-3⟦9⟧  →  2476-3⟪9⟫1  (0.54, h0)
-  Look for a prolonged Saturn transit. Despite⟦ having⟧  →   a prolonged Saturn transit. Despite⟪ having⟫ the  (0.47, h0)
-  15 '13 at ⟦1⟧  →  5 '13 at ⟪1⟫2  (0.47, h0)
- . And, conversely, it's⟦ a⟧  →  , conversely, it's⟪ a⟫ prime  (0.66, h0)

#### L7 kv0 c63 (head h0) — work 0.009, rate 0.556 | cos(k, init)=0.33, cos(q, init)=0.23, cos(k, q)=+0.48

**Lens reads (trained; init in parentheses):**

- `key S`: :The · …the · ('<? · (resultado · 版下载 · (WebDriver · ,'% · 向记者  *(init: …the ·  atten · ,'% · :NO · 國人)*
- `key S_z`: :The · ('> · =\'"+ ·  avait · 還可以 · 'name · ,'% · 讓孩子  *(init:  PARIS ·  THEORY · 國人 ·  paris · Scientists)*
- `key R`:  flo · "]: · \n                \n · cono · ']: · 癌的 ·  appr · 目不  *(init:  versa ·  youre ·  wasted · 瓷 · 器具)*
- `key R_z`: (pkt · (scene · .black ·  flo · (goal · Reviewer · ']: ·  plaatsen  *(init:  youre ·  Phaser · Manufact · manufact ·  wasted)*
- `query S`:  pornstar · .gov · .exports · opathy · .edu · anity · ctl · ithub  *(init: ingly ·  pornstar · blink · .edu · 繽紛)*
- `query S_z`: +": ·  /= · 有下列 ·  wlan · infeld · ikipedia · informatics · atology  *(init: -relative · 广泛用于 · league · cached ·  Plymouth)*
- `query R`:  isnt · pais · 根据其 · 如其 · _rev · audi · 其对 ·  doesnt  *(init:  proportion · 比例 ·  proportions ·  Percent ·  percentage)*
- `query R_z`:  isnt ·  doesnt · _rev · pais · 你就可以 · 根据其 ·  Ass · 就变成了  *(init:  filthy ·  coefficient ·  Percent · _coeff ·  proportion)*

**Top keys:**

- 42⏎never heard of the term "back⟪ casting⟫"...and
-  section⏎⏎But Secretly We Thirst (H⟪esse⟫) opens
-  different way of doing politics?⏎⏎⏎What does No⟪ mean⟫? The
- ⏎⏎Alternately if you have to do it in⟪ PHP⟫, maybe
-  determined. gyno nipples fat inverted Aggravated⟪:⟫ Legs and
- ⏎⏎⏎R. Porrofatto said...⏎⏎Spin⟪ of⟫ the Cr
-  hear a lot of Chicken Little talk about the economic⟪ turmoil⟫ that would
- ⏎⏎share¦improve this answer⏎⏎Both your⟪ outbound⟫ firewall/router

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , then follow the below steps.⏎⏎⟦You⟧  →   follow the below steps.⏎⏎⟪You⟫ can  (0.43, h0)
-  this answer⏎Backtesting and BackC⟦asting⟧  →  ⏎Backtesting and BackC⟪asting⟫ are  (0.58, h0)
-  allow the correct port for remote access.⟦ By⟧  →   correct port for remote access.⟪ By⟫ default  (0.67, h0)
-  the inside of IKEA furniture is. As⟦ soon⟧  →   of IKEA furniture is. As⟪ soon⟫ as  (0.52, h2)
- IFE. 43 pages.⏎⟦Ac⟧  →  ⏎⏎Academic article⏎ ⟪ •⟫ Show  (0.15, h1)
-  with cellulite are the previous. They⟦ aren⟧  →   get massive with cellulite are⟪ the⟫ previous  (0.19, h1)

### L7 kv1

#### L7 kv1 c225 (head h5) — work 0.014, rate 0.423 | cos(k, init)=0.04, cos(q, init)=0.01, cos(k, q)=-0.73

**Lens reads (trained; init in parentheses):**

- `key S`:   ·  ( · \n · ( · \n\n · - · ** ·  **  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n · \t\t\n\t\n ·         \r\n\r\n · \t\r\n\t\r\n)*
- `key S_z`: 以及 · – · 的 · 而是 · ** ·  ** · 既 · 心里  *(init: =<? · \t\t\t\t\n · \t\n\t\t\n · \t\t\t\t\t\t\t   · \t\t\n\t\n)*
- `key R`: ‑ · ？ · 事 ·   · 丈 · \\'\\ ·  \\" · ?\\  *(init: 、“ · 下同 ·  “[ ·  ): · 原文)*
- `key R_z`:   · 事 · ymoon · 迎春 · ･ · ！ · 成就 · 自然也  *(init: 原文 · “) ·  ,( ·  Manus · bare)*
- `query S`: :The · ?... ·  “… ·  “[ · …the · :... ·  ‘’ · …and  *(init: !* · \t\t\t\t\r\n · UL · \tpp · ].')*
- `query S_z`:  “… ·  ‘’ · 'name · :The · ="\'+ · ,'% · ('> · …and  *(init: !* · UL · !\\ · ¦¦¦¦ · □)*
- `query R`: ---</ · \n      \n ·  over · \n                \n · -over · over · ”… · ….  *(init:  pann ·  mik · overe · 胞 · 费等)*
- `query R_z`:  over · …. · ― · \n      \n · -over · \n                \n · ---</ ·  donn  *(init:  mik · 桃子 ·  pann ·  Mik ·  measles)*

**Top keys:**

-  a compelling show⏎⏎Let me quickly tell you why⟪ Indian⟫ Idol is
- EID Johnson JR. Escherichia coli⟪ Cluster⟫ Evaluation.
-  and you donor have the means to have it fixed⟪ or⟫ renovated,
- ⏎⏎Posted by⏎⏎Nicholas Hytner’s⟪ first⟫ Shakespearean
-  of campaign finance is again dominating the political conversation.⟪ The⟫ Social Science
-  or No? Except that is not simple at all⟪.⟫⏎⏎With
-  IDF updates its gender policies⏎⏎Female politicians fume⟪,⟫ rabbis
- 4th Birthday!⏎⏎On April 1st⟪,⟫ little Miss

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  down to why eggs, and egg whites⟦ in⟧  →   on the use of egg whites⟪ in⟫ cocktail  (0.24, h5)
-  the questions seem much more fundamental, and⟦ much⟧  →  ⏎⏎For me the questions seem⟪ much⟫ more  (0.80, h5)
-  more attention to where the money goes and⟦ what⟧  →  , researchers paying more attention to⟪ where⟫ the  (0.85, h5)
-  allowed the reporters to keep their notes—and⟦ their⟧  →   and allowed the reporters to keep⟪ their⟫ notes  (0.75, h5)
- A black hole is a region of space⟦ from⟧  →   hole is a region of space⟪ from⟫ which  (0.83, h7)
- We love the seasonal change, we love⟦ the⟧  →   as such.⏎We love⟪ the⟫ seasonal  (0.63, h5)

#### L7 kv1 c151 (head h6) — work 0.009, rate 0.392 | cos(k, init)=0.39, cos(q, init)=0.50, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`: ** · ## · ### · 以下 · 附 · 表面上 ·  ** · )**  *(init:         \r\n\r\n · \t\t\n\t\n · \r\n\t\t\r\n · \t\t\t\t\r\n ·                     \r\n)*
- `key S_z`: 正确的 ·  uploaded · 以下 · 这样的 · 这张 · ``` · 表面上 · 简短  *(init: \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n · \r\n\r\n\r\n\r\n · <think> · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n\n\n\n\n\n)*
- `key R`: adro · éro · 每位 · ↓↓ · ____ · rss · dict · wil  *(init: )?$ · ‑ · 接 · 途 · 班)*
- `key R_z`: adro · 每位 · \t · éro · _sqrt · \t    · wil · 爱美  *(init: 学子 · 日後 ·  agricult ·  Bumi · 必须)*
- `query S`: ventus ·  pornstar · entanyl · opause · .exports · #" · .gov ·  Burnett  *(init: 肚 · 肚皮 · celain ·  exhaustion ·  starvation)*
- `query S_z`:  prophecy ·  Jazeera ·  towel · entanyl · 催收 ·  Below · Below ·  Brandon  *(init: 肚皮 · ### ·  starvation · cery · 上任)*
- `query R`: ↓↓ · _No · 每位 · assar · 的这一 ·  might · 的这个 · 的每一  *(init: ancel ·  CHAPTER · >>>>>>> · herr · achel)*
- `query R_z`: _No · 每位 · 的这一 · ↓↓ ·  might · 的这个 · 的每一 · 筋膜  *(init:  CHAPTER ·  per · 学子 · ,', · >>>>>>>)*

**Top keys:**

- 2⏎⏎Gracen's 4th Birthday!⟪⏎⏎⟫On April
-  Feb 4th, 2021⟪⏎⏎⟫0:
-  the similar title.smoke⏎⏎Predator of Flame⟪⏎⏎⟫Laura a
- 1972)⏎⏎Dear Tvisha,⟪⏎⏎⟫My first
-  Types of People You Meet On The Monon.*⟪⏎⏎⟫1.
-  Paradox of Professionalism in Inner-City Schools⟪⏎⏎⟫Darling
- -Nine Medical Causes of “Schizophrenia”⟪⏎⏎⟫Excerpt
- Originally posted in May of 2015⟪⏎⏎⟫From the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .⏎⏎Divination of Temporal Power⟦⏎⏎⟧  →  The State that Justifies⟪⏎⏎⏎⏎⟫State  (0.67, h6)
-  best to take si and what dosage?⟦⏎⏎⟧  →   and best time to take?⟪⏎⏎⟫Is  (0.68, h5)
-  brings the brain to life like never before⟦⏎⏎⟧  →   the brain like never before.⟪⏎⏎⏎⟫At  (0.33, h6)
- iam Alster/Flash90)⟦⏎⏎⟧  →  Israel Defense Forces/Flickr)⟪⏎⏎⟫Female  (0.24, h6)
- .041085.⟦⏎⟧  →  3):520.⟪⏎⟫AMA  (0.38, h5)
-  a different way of doing politics?⏎⏎⏎⟦What⟧  →   what’s the question?⟪⏎⏎⟫It  (0.19, h4)

#### L7 kv1 c127 (head h6) — work 0.009, rate 0.586 | cos(k, init)=0.19, cos(q, init)=0.22, cos(k, q)=-0.26

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · ywords · \t\t\t\t\r\n · ('<? · (resultado ·  relent · …the · 并不代表本网  *(init:  Pulitzer · 善待 · pard · 熟食 ·  Phaser)*
- `key S_z`: 并不代表本网 · (visitor · (resultado · “When · 的樣子 · =\'"+ · ('<? · ,'%  *(init:  molest · 在了地上 · 联社 · 放过 ·  Colbert)*
- `key R`: \n                \n · \n                        \n · \n            \n · ).</ · \n   \n · \n        \n · hors · \n      \n  *(init:  molest · 料的 · 为单位 ·  barbar · 过头)*
- `key R_z`: \n                \n · \n            \n · \n        \n ·  documentos · ).( ·  APC · (proc · 的车  *(init:  molest · 给了我们 · ,r · (label ·  begon)*
- `query S`:  pornstar ·   · ventus ·  " · {" ·  `" · .edu · “  *(init:  pornstar · 感十足 · 慰 · theless · eous)*
- `query S_z`: 好的 · ftime · 想到了 · 出任 · 年初 · 也可以使用 · 去打 · 好了  *(init: -relative · 特色美食 ·  _) · 感十足 ·  "{\\")*
- `query R`: 鞘 · ū · 与投资 · 泥 · 才 ·  Mannheim · inq · █  *(init: 的一组 ·  everytime · 年获得 · reek ·  Nazi)*
- `query R_z`: ū · 鞘 · 才 ·  Berliner · 之类的 · █ · 与投资 ·  Mannheim  *(init:  Nazi · 的一组 ·  ruining ·  everytime ·  lstm)*

**Top keys:**

-  expand our ability to connect with Canadians, to find⟪ new⟫ recruits and
-  humans have dark, barbaric instincts which lie not⟪ far⟫ beneath the
-  growth and development of personal or social identity as it⟪ relates⟫ to the
-  during the period 199120⟪1⟫8,
-  bid amount. The higher your bid, the higher⟪ your⟫ ad rank
-  affects patients in their 40s or ⟪5⟫0s
-  smack my opponent with an open hand, right in⟪ front⟫ of me
- ⏎I've loved reading for as long as I⟪ can⟫ remember.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  I would say for as long as I⟦ could⟧  →   reading for as long as I⟪ can⟫ remember  (0.62, h6)
-  patients in their 40s or⟦ ⟧  →   their 40s or⟪ ⟫5  (0.74, h7)
-  past ads, other similar ads, and⟦ other⟧  →   based on your past ads,⟪ other⟫ similar  (0.85, h5)
-  from the ground and burned, and ⟦less⟧  →   leaking out of our houses means⟪ less⟫ fossil  (0.70, h5)
-  binary systems, by studying their interaction with⟦ their⟧  →   in binary systems, by studying⟪ their⟫ interaction  (0.64, h5)
-  approximately parallel walls (except in those forms⟦ with⟧  →  rows with approximately parallel walls (⟪except⟫ in  (0.33, h5)

#### L7 kv1 c86 (head h5) — work 0.009, rate 0.464 | cos(k, init)=0.28, cos(q, init)=0.25, cos(k, q)=+0.58

**Lens reads (trained; init in parentheses):**

- `key S`: …the · 版下载 · 向记者 · ('<? · 有了很大的 · :The ·  relent · (WebDriver  *(init: stown · ctest · 火烧 · TITLE · ASM)*
- `key S_z`: (END · 了幾 · 这个事情 · 有了很大的 · (Program · 有很多的 · 讓我們 · …the  *(init: Crypto ·  MISSING · crypto · STONE · TITLE)*
- `key R`: 的人来说 · 有下列情形之一的 · 有下列 · 以下几点 · 波士 · 慢性疾病 · thora · "]:  *(init: ths · elay ·  vign · 了两个 · 了近)*
- `key R_z`: 的人来说 · 波士 · 学习英语 · thora · 有下列情形之一的 · (tb · arious ·  gj  *(init:  Pem · 了两个 · 是我的 ·  vign · Probably)*
- `query S`: .gov · bash · .edu · ://" · ZX · ithub · ifndef · ://  *(init: 怪 · 火烧 · avanaugh · BUG · STALL)*
- `query S_z`: .io · 有下列 · )V · -Based · ًّا · ARIABLE · }s · 最能  *(init: .blogspot · 集团董事长 · BUG ·  MISSING · thermal)*
- `query R`: hia · 从天 · kiye · ois · aar · cg · unnan ·  أَي  *(init: lings · nton · wards · 噩梦 · 朗)*
- `query R_z`:  أَي · 从天 · unnan · thora ·  trent · 了近 · cg ·  nearly  *(init: Stephen · .utilities · Aside · 噩梦 ·  Occasionally)*

**Top keys:**

-  ideological state.⏎⏎Divination of Temporal Power⟪⏎⏎⟫During this
-  of our Milky Way.⏎⏎Stellar black holes⟪⏎⏎⟫In theory
- 9 said...⏎⏎⏎I still don't get this⟪.⟫ Fitz made
-  section by section⏎⏎But Secretly We Thirst⟪ (⟫Hesse
-  • Soya Isoflavones and Vitamins⟪⏎⟫    The
- ⏎⏎Iberian Settlement of Puig Castellar⟪⏎⏎⟫Iber
-  way of doing politics?⏎⏎⏎What does No mean⟪?⟫ The referendum
- omedical applications.⏎⏎In the News⏎⏎How a⟪ large⟫ protein complex

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , the state acquired certain religious overtones⟦ or⟧  →   state acquired certain religious overtones⟪ or⟫ missions  (0.33, h5)
-  a straight choice of Yes or No.⟦ A⟧  →   choice of Yes or No.⟪ A⟫ third  (0.28, h5)
-  complex assembles in a cell.⏎⏎⟦M⟧  →  .⏎⏎In the News⏎⏎⟪How⟫ a  (0.23, h5)
-  Gandhi , is vile and absolute nonsense.⟦ None⟧  →  The allegation on Gandhi , is⟪ vile⟫ and  (0.28, h5)
- berian Settlement of Puig Castellar⟦⏎⏎⟧  →   Settlement of Puig Castellar⟪⏎⏎⟫I  (0.77, h5)
-  the work with a light-weight, almost⟦ care⟧  →   with a light-weight, almost⟪ care⟫free  (0.40, h5)

### L11 kv0

#### L11 kv0 c32 (head h1) — work 0.025, rate 0.462 | cos(k, init)=0.21, cos(q, init)=0.38, cos(k, q)=-0.03

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n ·                     \r\n · \t\t\n\t\n ·         \n        \n        \n ·         \r\n        \r\n  *(init:   · \n · \n\n · ist · 3)*
- `key S_z`: 有了很大的 ·  και · \t\t\t\t\r\n · \t\t\t\t\t\r\n · 这些年来 · \t\t\t\r\n · \r\n\t\t\r\n · \x13  *(init: 神秘的 ·  Yet ·  Secret ·  exhausted ·  Elf)*
- `key R`: ）、 ·  ): · "): · ） ·  ） · …), · …) · ):  *(init: 因为这个 · 出世 · 是什么样的 · 用最 · 尾)*
- `key R_z`: ） · ”) ·  Roll ·  ） · ）、 · ’) · (datas ·  ):  *(init:  .......... · 唯美 ·  ........ · ............ ·  institu)*
- `query S`:  pornstar · opathy · ventus · 感十足 · .exports · hood · awning ·  Blowjob  *(init:  pornstar ·   · 感十足 · ventus · itarian)*
- `query S_z`: Policy ·  onload · .groupby · .workflow · leetcode · Wake · 用語 · policy  *(init: 感十足 · isable · verity · izable · esity)*
- `query R`: egy ·  tah · -based · 式和 · 把所有 · agher · 对了 · 自适应  *(init: й · لز · egy · ____ · ____________)*
- `query R_z`:  tah ·  plunder ·  parliamentary · -based ·  zum · 对了 · agher · 把所有  *(init: ____________ · ____ · й · QUESTION · _C)*

**Top keys:**

-  Eventually I just gave up.⏎⏎Playing games!⟪⏎⏎⟫Finally party
-  possible performance?⏎⏎What is Google Ad Rank?⟪⏎⏎⟫Every ad
-  with your sysadmins about a VPN connection.⏎⏎⟪share⟫¦im
-  readers dealing with the problem abroad.⏎⏎Related Problems⟪⏎⏎⟫There are
- ⏎⏎Iberian Settlement of Puig Castellar⟪⏎⏎⟫Puig
-  marked the holes with a pen.⏎⏎Black hole⟪⏎⏎⟫When it
-  more risk than regular day-to-day living.⏎⏎⟪Now⟫ that those
-  distinction: running vs. competing.⏎⏎Heath⟪:⟫ It seems

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 22). An amphipathic⟦ hel⟧  →  ⟪•⟫ E  (0.91, h1)
-  of the recipe, providing unmatched texture and⟦ mouth⟧  →  ⟪Written⟫ by  (0.95, h1)
-  few attics will stop runaway⟦ climate⟧  →  ⟪Some⟫ provincial  (0.88, h1)
-  these was Functionalism. Bronislaw⟦ Mal⟧  →  ⟪Research⟫ paper  (0.95, h1)
-  school credits. According to a Saskatchewan government⟦ press⟧  →  ⟪Canadian⟫ high  (0.92, h1)
- , bid/ask vs. trades,⟦ order⟧  →  ⟪Take⟫ the  (0.93, h1)

#### L11 kv0 c251 (head h3) — work 0.008, rate 0.538 | cos(k, init)=-0.01, cos(q, init)=0.34, cos(k, q)=-0.07

**Lens reads (trained; init in parentheses):**

- `key S`: , · . · 。 · \n\n · ， ·  the ·   ·  that  *(init: 旺旺 ·  Incl ·  getKey ·  dues ·  face)*
- `key S_z`: .It · । · .This ·  \xa0 · ’ve · \tit · ۔ ·  are  *(init: 在面对 ·  METHODS · 旺旺 · 面對 ·  enzyme)*
- `key R`: tracts · 耸 · tracted · fully · upon ·  retrospect · 的人都 · ochen  *(init: \n · stant ·  \n · ness ·  quanto)*
- `key R_z`: tracts · 的人都 · tracted · 耸 · 影响力的 · upon · 還是要 · tk  *(init: \n · stant · 回想起 · (argv ·  quanto)*
- `query S`:  pornstar · ventus · ablish · theless ·  creampie ·  backpage · opathy ·  handjob  *(init:  pornstar · ventus ·  creampie ·  backpage · ablish)*
- `query S_z`: -hearted ·  hopeful ·  Enlightenment · keeping ·  backstage · utenberg · 咖啡馆 ·  hurting  *(init:  backpage ·  pornstar ·  salope ·  creampie ·  Blowjob)*
- `query R`:  fir · ch · 砰砰 · 据此 ·  tradition · isp ·  deep · ătă  *(init: rape · ary ·  who · -most ·  but)*
- `query R_z`: ch ·  fir · 砰砰 · から · kB · \tchild · .setParent · $f  *(init:  but · ary · rape · 不断推进 · _CONSTANT)*

**Top keys:**

- , but not yet an animal rights conference. This⟪ is⟫ not said
- eringues were also victims. But, it doesn⟪’t⟫ have to
-  don't know how to handle it. I don⟪'t⟫ think the
-  someone was torturing him slowly - which might just⟪ have⟫ been the
-  well as most of those being built. It⟪'s⟫ time to
-  it has absolutely no control over its body. It⟪'s⟫ speculated that
-  call the ball out and move on. If it⟪'s⟫ Jennifer's
-  need for a more educated America.⏎⏎We couldn⟪'t⟫ agree more

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  values should be planned for nurses. It⟦ is⟧  →   be planned for nurses. It⟪ is⟫ also  (0.29, h3)
-  regard to the First Amendment.⏎⏎We⟦'ll⟧  →   the First Amendment.⏎⏎We⟪'ll⟫ see  (0.51, h3)
-  you to be for someone else.⏎⏎⟦To⟧  →   suddenly disappear on you. To⟪ have⟫ more  (0.85, h1)
- . I thought it was stupid. You⟦ can⟧  →   thought it was stupid. You⟪ can⟫'t  (0.48, h3)
-  to convince himself most of all.⏎⏎⟦There⟧  →  002)⏎⏎There⟪ are⟫ some  (0.43, h1)
-  yet an animal rights conference. This is⟦ not⟧  →   yet an animal rights conference.⟪ This⟫ is  (0.19, h3)

#### L11 kv0 c219 (head h3) — work 0.008, rate 0.452 | cos(k, init)=0.62, cos(q, init)=0.67, cos(k, q)=+0.49

**Lens reads (trained; init in parentheses):**

- `key S`: 空虚 · 域 · ocket ·  abyss · 方舟 · 入口 · 角落 · 何处  *(init: 點選 ·  Dort · 淋漓 ·  noon · 洞天)*
- `key S_z`:  inaccessible · ="/ · 腹腔 · Overflow · 何处 ·  inbox · 空缺 · ospace  *(init: 點選 ·  noon · clear · DONE ·  Dort)*
- `key R`:  where · 那里 · 等处 · 附近 ·  où ·  inaccessible · where ·  vicinity  *(init: 等处 · 等地 · 附近 ·  où ·  where)*
- `key R_z`: 等处 · (where · 附近 ·  où ·  donde ·  where ·  tempat ·  accessible  *(init: 等处 · 等地 · clo ·  où · 附近)*
- `query S`: ocket ·   · .edu ·  pornstar · pread ·  cavern · ablish · 户  *(init: 洞天 · 洞 · 兜 · 角落 ·  Dort)*
- `query S_z`:  pocket ·  cavern · 深处的 ·  shelves · 空間 · 等处 ·  inbox · 裡的  *(init: 洞天 · mok · 角落 · 洞 ·  DOJ)*
- `query R`: 这些地方 · 等处 · 隙 · 面的 · 深处 ·  sanctuary ·  area · 内的  *(init: 这些地方 · 等地 · 等处 ·  sunny · 附近)*
- `query R_z`: 等处 ·  sanctuary · 深处 ·  area · 这些地方 · 面的 ·  absorbing · 隙  *(init: 等地 · 这些地方 ·  sunny ·  Jewish ·  areas)*

**Top keys:**

-  in hindsight, fortunate to have a view from the⟪ pit⟫ (possibly
- But with roads blocked and bridges submerged, reaching isolated⟪ areas⟫ in the
- ellar⏎⏎Puig Castellar is located at a⟪ peak⟫ of the
- Black Hole⏎⏎A black hole is a region of⟪ space⟫ from which
- : “1. Removes unsustainable quantities of water from⟪ rivers⟫ or ground
-  or establish a VPN tunnel into the USA location's⟪ subnet⟫ & simply
-  building [a store] and see how available those⟪ areas⟫ are and
-  choice is yours.⏎⏎Lining up on opposite⟪ ends⟫ of the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Removes unsustainable quantities of water from rivers or⟦ ground⟧  →   Removes unsustainable quantities of water from⟪ rivers⟫ or  (0.69, h2)
- We’re Not Gonna Brexit”. The⟦ pit⟧  →   to have a view from the⟪ pit⟫ (  (0.66, h3)
-  of me:⏎That there s some⟦ corner⟧  →  :⏎That there s some⟪ corner⟫ of  (0.83, h3)
-  already. Burning carpets blocked the way to⟦ the⟧  →   underneath the poisonous smoke toward the⟪ door⟫ of  (0.24, h3)
-  he worked on the cabin they had by⟦ the⟧  →   on the cabin they had by⟪ the⟫ lake  (0.74, h3)
-  government, which has already deployed planes to⟦ Eastern⟧  →   which has already deployed planes to⟪ Eastern⟫ Europe  (0.71, h3)

#### L11 kv0 c102 (head h3) — work 0.008, rate 0.446 | cos(k, init)=0.54, cos(q, init)=0.71, cos(k, q)=+0.00

**Lens reads (trained; init in parentheses):**

- `key S`: pedia · .gov · 氏 ·  pornstar · 疾 · 毅 · leaflet · FOX  *(init:  Hutch ·  Bukkit · 理所 · maxcdn · 昭和)*
- `key S_z`: Jimmy · -js · FOX · 錄影 ·  GMC · Jack · 缴 ·  Jimmy  *(init:  Bogotá · 日本政府 · 洛阳 ·  Hutch · 宝鸡)*
- `key R`: 或者其他 · 或其他 · aug · 乃至 · -inspired · -owned · reau · 或者有  *(init: 或其他 · -inspired · 或其它 · -themed · 和中国)*
- `key R_z`: \tvertex · 存在问题 · Jack · 甚至于 · ïc ·  LIB · ision ·  numRows  *(init: -inspired · -themed · 和中国 · 注册商标 ·  relevance)*
- `query S`:   ·  " ·  `" · “ · 天安门 ·  pornstar · :// · leep  *(init:  pornstar · .gov ·   ·  localhost · ithub)*
- `query S_z`: 防洪 ·  leap ·  lymph · message · alfa ·  fertil ·  messages ·  Juda  *(init: Jobs · IBM · omedical · 公务员 · 公安局)*
- `query R`: ebra · rase ·  Fairfax · orde · /Y · itera · brick · lev  *(init: rush ·  CORPORATION ·  corporation ·  fracas · corpor)*
- `query R_z`: ebra ·  Dj · /J ·  Fairfax · /Y · rase · Vertex · .IsChecked  *(init:  corporation ·  CORPORATION ·  fraternity · _hs ·  fracas)*

**Top keys:**

-  Pound through a currency union with the rest of the⟪ UK⟫ (r
- Posted by⏎⏎Nicholas Hytner’s first⟪ Shakespeare⟫an 
-  host governments and communities.1 It is the United⟪ States⟫’ second
- )⏎⏎Female lawmakers railed against updates to the⟪ Israel⟫ Defense Forces
- ⏎⏎Briefly, the problem is: for my⟪ Sprint⟫ bill on
- ⏎⏎A: No one would argue anyplace in⟪ Texas⟫ is popular
-  you trying to capture? If you look to trade⟪ market⟫ cycles then
-  the enthusiastic support of the Saskatchewan government, the Canadian⟪ military⟫ is partnering

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Ad Rank?⏎⏎Every ad on Google⟦'s⟧  →  ⏎⏎Ad Rank Illustration⏎⏎⟪Google⟫ Ads  (0.32, h3)
-  the PHP part as migrating emails from one⟦ I⟧  →  All subfolders) from one⟪ imap⟫ server  (0.74, h3)
- 57.2 million visitors to the⟦ nation⟧  →  .1 It is the United⟪ States⟫’  (0.27, h3)
-  the military.⏎⏎Representatives from Israel⟦’s⟧  →   railed against updates to the⟪ Israel⟫ Defense  (0.21, h3)
-  obvious to the average Joe uploading videos to⟦ the⟧  →   a website that serves to replace⟪ Youtube⟫'s  (0.29, h3)
- , the leading science authority for managing the⟦ nation⟧  →   information on sustainable seafood in the⟪ US⟫,  (0.53, h3)

### L11 kv1

#### L11 kv1 c253 (head h5) — work 0.016, rate 0.520 | cos(k, init)=0.02, cos(q, init)=0.09, cos(k, q)=-0.17

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · …the · \t\t\t\t\r\n ·  ’ · “When · (resultado · ('<? · …and  *(init: 并不代表本网 · 其他媒体 · 自然而 · 让更多的人 · 让广大)*
- `key S_z`: “How · .This · ‘s · ’av ·  ’ ·  anden ·  aveva · ….  *(init:  Detective ·  detective ·  congr ·  handheld · 宣读)*
- `key R`: ”… · \n   \n · …). ·  “[ ·  ‘ · engt · \n            \n · …),  *(init: ”; · ought · isht · 謳 · acom)*
- `key R_z`: ”… ·  ‘ · (feed · 在国外 · (bl ·  lovely ·  “[ ·  skype  *(init: ُول · osat · 謳 ·  limb · .kr)*
- `query S`:   ·  pornstar ·  " · “ · \n ·  `" · ventus ·  “  *(init:   · \n · “ ·  " ·  “)*
- `query S_z`: *", · 散发出 · uddle ·  conceptual · ها · ções · _", · ffects  *(init:  (“ ·  (" · ([ ·  ($ ·  ({)*
- `query R`: é · ván ·  negatively ·  nonetheless · éri · éria · 相反 · adar  *(init: 孚 · 汀 · ajo · _- · _________)*
- `query R_z`: é ·  negatively · 青藏 · \tin · 西藏自治区 · ván · 了解一下 · _vertical  *(init: _________ · _- · 孚 · 狮子 · 让世界)*

**Top keys:**

-  pretty deep topic, and I'll go into it⟪ a⟫ bit later
- , but I wouldn't bet on it if it⟪ was⟫ a production
- -day living.⏎⏎Now that those details are out⟪ of⟫ the way
- . I think I mentioned this before, but it⟪'s⟫ like one
-  tutu's all wet), I think she spent⟪ just⟫ as much
-  isolated areas in the hard hit delta has been made⟪ all⟫ but impossible
- Q: So it's not about a where there⟪'s⟫ demand;
-  Everyone usually just says Harry Potter, but I wouldn⟪'t⟫ agree.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  runners in my day--which is,⟦ or⟧  →   my day--which is,⟪ or⟫ was  (0.76, h5)
-  come to love? The only teeny⟦,⟧  →   to love? The only teen⟪y⟫,  (0.37, h4)
-  recognized more clearly by the people, if⟦ not⟧  →   clearly by the people, if⟪ not⟫ by  (0.72, h5)
-  critics of German-imposed austerity might beg⟦ to⟧  →   German-imposed austerity might beg⟪ to⟫ differ  (0.56, h7)
-  faster towards your meal with not one,⟦ but⟧  →   towards your meal with not one⟪,⟫ but  (0.47, h5)
-  drama. The interesting parts were few and⟦ far⟧  →   The interesting parts were few and⟪ far⟫ between  (0.76, h7)

#### L11 kv1 c191 (head h4) — work 0.009, rate 0.432 | cos(k, init)=0.54, cos(q, init)=0.74, cos(k, q)=-0.01

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n · \t\t\n\t\n ·         \r\n\r\n · 版下载 · \t\r\n\t\r\n · RecognitionException ·  relent  *(init: -envelope · 七八 · 五六 · 呈 · 剖)*
- `key S_z`: 阅览室 · .ajax ·  Saudis ·  Alten · 可是他 ·  کے · .TextView · \twp  *(init: 北美 · 五六 · 七八 · 統一 ·  ``()*
- `key R`: 又名 · 又称 · fication · 又叫 · ®, · 和普通 · 顾名思义 · 和三  *(init: -style · atul · 夜空 · anner · eeper)*
- `key R_z`: 又称 · 又名 · -loader · 又叫 ·  Reload · landscape · ()!= · fication  *(init: 睡 · 夜空 · -style ·  suitcase ·  ®)*
- `query S`:   ·  " ·  pornstar · ventus · .edu · “ ·  `" · opathy  *(init:  mainstream ·  religious ·  disrupt · 家电 ·  kid)*
- `query S_z`:  religious ·  religions ·  dogs ·  Devices ·  someone ·  semiconductor ·  widespread ·  pathogens  *(init:  religious ·  disrupt ·  mainstream · 宗教 ·  pathological)*
- `query R`: known · 保证 · 伝 · ipto · ebra · 季后 ·  nema · bra  *(init: ipto · rupt · Streamer · ()< · 季后)*
- `query R_z`: 伝 · known ·  dd ·  zog · /sn · 保证 ·  prick · OLEAN  *(init: Streamer · frm · 起草 · ipto · 了解)*

**Top keys:**

- , but it's like one big, ongoing Out⟪lander⟫ movie or
-  and explain each disorder.)⏎⏎The term "sch⟪izophren⟫ia"
-  under the influence of a Uranus transit. When⟪ Uran⟫us strikes
-  Soldier" (a setting of the poem by Rupert⟪ Brooke⟫).⏎⏎
-  (MPS III), also known as Sanfil⟪ippo⟫ syndrome,
-  these was Functionalism. Bronislaw Malin⟪owski⟫ was a
- 5% of the males I see.⏎⏎Title⟪ IX⟫ happened between
-  do not intend to argue against the existence of Ed⟪iac⟫aran trip

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Soya Isoflavones are derived⟦ from⟧  →  S⟪oya⟫ Iso  (0.53, h4)
-  the higher your ad rank.⏎ ⟦ •⟧  →   of that sorting system is Ad⟪ Rank⟫.  (0.32, h7)
- ecomastia is a benign hyperplasia⟦ of⟧  →   inverted⏎⏎types of gynecom⟪astia⟫ breast  (0.73, h7)
-  remote access. By default this is port⟦ ⟧  →   agree don't forward all R⟪DP⟫ traffic  (0.58, h4)
-  for making enzymes involved in the breakdown of⟦ large⟧  →  muc⟪opol⟫ys  (0.14, h7)
-  with the Civil Rights Act of 1⟦9⟧  →   males I see.⏎⏎Title⟪ IX⟫ happened  (0.62, h4)

#### L11 kv1 c155 (head h6) — work 0.009, rate 0.589 | cos(k, init)=0.19, cos(q, init)=0.47, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · …the · (resultado · 版下载 ·  relent · \t\t\t\t\r\n · 让广大 · ('<?  *(init: 向记者 · ('<? · ,'% · 让广大 · (resultado)*
- `key S_z`: …the · “When · (resultado · ,'% · ('<? · 有了很大的 · 當初 · =\'"+  *(init: 在一次 ·  Suppose · =” · 在马 · 用來)*
- `key R`: ).</ ·  appr · \n                \n · \n      \n · ../../../ · 港币 · .Comparator · …).  *(init:  allegedly · &type · 了出来 · 中人 · itt)*
- `key R_z`: ../../../ ·  formulário ·  appr · .qu · 港币 · Craig · couldn · (""),  *(init:  Exam ·  GF ·  examines ·  allegedly ·  aliqu)*
- `query S`:  pornstar ·  " ·  `" · “ ·   · {" · ^) · .exports  *(init:  pornstar ·  `" · “ · .edu ·  ")*
- `query S_z`:  psycopg ·  mieux ·  sponsored · 較為 ·  styled · LECTION · -Length · 以下简称  *(init: emap · 特色美食 · eous · )=" ·  ",",)*
- `query R`: agar · oes · ites ·  overe ·  nonetheless · igg · witch · uml  *(init:  nonetheless ·  prominently ·  nevertheless ·  aliqu · oes)*
- `query R_z`:  usb · dx · 脱口 ·  Forty · 就不要 · agar ·  Www ·  tion  *(init: SN ·  aliqu ·  prominently · 訴訟 · =my)*

**Top keys:**

- and your point being? Just glimpsing over your⟪ link⟫ it does
-  in PHP, maybe because you have hundreds of email⟪ accounts⟫ and going
-  as well as enabling us to make our research more⟪ appealing⟫ to a
- . And junior tennis players who are barely a head⟪ taller⟫ than the
- 't get this. Fitz made accommodations with the other⟪ reporters⟫ in the
-  our ability to connect with Canadians, to find new⟪ recruits⟫ and make
-  is a shame because the motivation of the girls is⟪ immense⟫.”⏎⏎
- . By default this is port 338⟪9⟫ although you

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  -- I could be wrong, but I⟦ wouldn⟧  →   all options -- I could be⟪ wrong⟫,  (0.33, h5)
- 3 at 12:42⟦⏎⟧  →   at 12:4⟪2⟫⏎  (0.21, h5)
-  • Your landing page experience. This is⟦ also⟧  →   relevance is a deep enough topic⟪ it⟫'s  (0.18, h7)
- http://www.jhpr.ir/article⟦_⟧  →  www.jhpr.ir/article⟪_⟫9  (0.23, h6)
-  their own zoning and ordinances. In St⟦.⟧  →   started building stores in St.⟪ Louis⟫ and  (0.28, h4)
-  recognized more clearly by the people, if⟦ not⟧  →   clearly by the people, if⟪ not⟫ by  (0.72, h5)

#### L11 kv1 c111 (head h5) — work 0.009, rate 0.476 | cos(k, init)=0.25, cos(q, init)=0.52, cos(k, q)=-0.11

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n · \t\r\n\t\r\n ·         \r\n\r\n · \t\t\n\t\n ·         \n        \n        \n ·                     \r\n ·         \r\n        \r\n  *(init: \n\n · , · \n\n\n\n · \n\n\n\n\n\n ·  \n\n)*
- `key S_z`: ・・・ ·  και · \t\t\t\t\n · \tmy · \tthat ·  são · ・・ ·  și  *(init: 了什么 · \n\n\n\n\n\n\n\n\n\n · 关于 · cription · ifications)*
- `key R`: ooo · 括 ·  ): ·  ） · ）、 · ame · ） ·  ¦-  *(init:  \n\n · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n · etin · 维亚 · formatted)*
- `key R_z`: ooo ·  ） · ） · 括 ·  ): · ’) · 多数人 ·  ¦-  *(init:  completes · 如何 · subsection ·  Recruitment · 历史)*
- `query S`:  pornstar · ventus · enticator ·  creampie ·  backpage ·   · 慰 · .exports  *(init:   ·  " ·  pornstar · “ · \n)*
- `query S_z`: .subplots · ierge · ocado · antaged · _categorical · 舒適 · 全日制 ·  Vanderbilt  *(init: .${ ·  "${ ·  acronym · /${ · _${)*
- `query R`: enheim · 年的时候 · atro · LER · !* · gba · xec · xac  *(init: ё ·  me ·  prolifer · elus · 议事)*
- `query R_z`: xec ·  autonomy · 感到了 · 年的时候 ·  mpi · LER · enheim · .fb  *(init: 感到了 · 任免 · FN · 议事 ·  gig)*

**Top keys:**

-  compact objects as a possible astrophysical reality.⟪⏎⟫Despite its
-  Soya Isoflavones and Vitamins⏎⟪   ⟫ The Group
- ⏎⏎Iberian Settlement of Puig Castellar⟪⏎⏎⟫Puig
-  established players in the Northeast who are developing.⏎⏎⟪A⟫: Yes
- ⏎⏎Ice cream cone cupcakes were a huge hit!⟪⏎⏎⟫Hadley
-  marked the holes with a pen.⏎⏎Black hole⟪⏎⏎⟫When it
-  ideological state.⏎⏎Divination of Temporal Power⟪⏎⏎⟫During this
-  '13 at 12:42⟪⏎⟫never heard

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , at what frequency.⏎⏎share¦⟦im⟧  →  , at what frequency.⏎⏎⟪share⟫¦  (0.17, h7)
-  generally involve one of several scenarios:⏎⏎⟦ ⟧  →   one of several scenarios:⏎⏎⟪ ⟫ •  (0.43, h6)
- alization⏎⏎Academic article⏎  •⟦ Show⟧  →  ⟪•⟫ E  (0.27, h5)
-  you have to get approvals from.⏎⏎⟦Q⟧  →   Northeast who are developing.⏎⏎⟪A⟫:  (0.19, h5)
-  was a production server.)⏎⏎share¦⟦im⟧  →  ⏎⏎up vote 2 down⟪ vote⟫ accepted  (0.31, h7)
-  are a sudden surprise to find out you⟦ are⟧  →  ⟪Have⟫ you  (0.67, h4)

### L15 kv0

#### L15 kv0 c157 (head h3) — work 0.013, rate 0.504 | cos(k, init)=0.56, cos(q, init)=0.36, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n ·         \r\n        \r\n ·                     \r\n ·  relent · …the  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n ·                     \r\n)*
- `key S_z`: \t\t\t\t\r\n · \t\t\t\t\t\r\n · \t\t\t\r\n ·  sophistic · \t\t\t\t   ·     \t  · \x13 ·  \xad  *(init: \tref · \tstyle · \tgroup · \tmenu · \tbr)*
- `key R`: ”; · \n\n    \n · ” · 底色 · ech · oug · <<< · ”)  *(init: 、“ · ude · urn ·  ours · 、「)*
- `key R_z`: ”; · (updated · ” · df · .df · ”) · 底色 ·  amin  *(init: 而坐 · 、「 · ude ·  FORCE ·  combust)*
- `query S`:  pornstar · ventus · enticator ·  creampie · opathy · 感十足 · .exports · ablish  *(init:  pornstar · enticator · ventus ·  " ·  creampie)*
- `query S_z`: avicon ·  pinMode ·  getattr ·  Asociación ·  favicon · 專屬 · ivirus · sprintf  *(init:  Farage ·  attribution ·  salope · aravel · enticator)*
- `query R`: jaz · etically · aca · \xa0\xa0\xa0 · 之苦 · .depend · -** ·  bystand  *(init: arella ·  Longer · -looking · inage · avier)*
- `query R_z`: etically · jaz · (set · (work · .point · GM · .depend · 頂級  *(init:  Longer · 老字号 · -looking · -oriented · arella)*

**Top keys:**

-  second factor is simple to identify, but more complex⟪ to⟫ address.
-  was one Colletti's worst offseason decisions,⟪ especially⟫ when a
-  the sheen away from her work. Surprising⟪ how⟫ a learned
-  run together. I think I mentioned this before,⟪ but⟫ it's
- , better appreciate what we are working with, as⟪ well⟫ as enabling
-  kids by making lemonade and specialty drinks, as⟪ well⟫ as desserts
-  questioning the press about leaking to the press - and⟪ especially⟫ Pinc
-     I've been taking 2-6 just⟪ because⟫ that's

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Specific Example of a Private Hospital}, journal⟦ =⟧  →  ⟪@⟫article  (0.82, h0)
- o-Cabrera, the first of⟦ ⟧  →  ⟪New⟫ Research  (0.69, h2)
- .⏎⏎Zionist Union MK Mer⟦av⟧  →  ⟪Female⟫ politicians  (0.76, h0)
-  ECE⏎  • Prasant Pot⟦ul⟧  →  ⟪pat⟫ented  (0.83, h0)
-  affects the brain and spinal cord (central⟦ nervous⟧  →  ⟪m⟫uc  (0.60, h0)
- 2004)⏎⏎by Ronald⟦ W⟧  →  ⟪2⟫0  (0.66, h0)

#### L15 kv0 c151 (head h1) — work 0.010, rate 0.585 | cos(k, init)=-0.05, cos(q, init)=0.21, cos(k, q)=-0.11

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · …the · \t\t\t\t\r\n ·  relent · (resultado ·         \r\n\r\n · 版下载 · ('<?  *(init:   ·  " ·  pornstar · “ · \n)*
- `key S_z`: …the · 也是很 · 相对来说 · 他们还 · (resultado · .Validation · ‘s · “When  *(init:  flair · 过热 ·  "+ ·  -> · "+)*
- `key R`: ”… ·  appr · \n                \n · \n   \n · \n      \n · 港币 · \n                        \n · 拭目以待  *(init: ibir · 贯通 · ibaldi · ubu · iek)*
- `key R_z`:  appr · (work · (messages · \n                \n · //*[ · 研討 · @return · \n   \n  *(init: 贯通 · ibir · 交通枢纽 · ibaldi ·  borough)*
- `query S`:   ·  " · \n · “ · . · s · " ·  “  *(init:  pornstar ·   ·  " · “ · ventus)*
- `query S_z`:  or · ${ · 属于 ·  frequently · : · 屬於 ·  ${ · _batches  *(init:  deployment ·  cumshot ·  fragrance · iscopal ·  =",)*
- `query R`: vena · :... · ____ ·  Suddenly · lace · )[' · _RESOLUTION ·  derail  *(init: raft · abri · ahun ·  where · 得心应手)*
- `query R_z`: _RESOLUTION · :... · vena · 優良 ·  derail · 在该 ·  contraction · lace  *(init: 绚烂 · 得心应手 · raft · ahun · 污染防治)*

**Top keys:**

-  should most likely have a very good idea how much⟪ data⟫ you need
-  and going with the above mentioned method is not practical⟪,⟫ then follow
-  by some really bad luck, you did get salmon⟪ella⟫, it
-  answer⏎⏎Both your outbound firewall/router and the firewall⟪/router⟫ on the
-  city who you have to get approvals from.⏎⏎⟪Q⟫: So
-  Task Force with Chinook helicopters supported 99⟪0⟫ US soldiers
-  with little recourse but to ask "are you sure⟪?",⟫ only to
- , but such intemperate opinion took the she⟪en⟫ away from

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  change. The new study, while rough⟦ around⟧  →   The new study, while rough⟪ around⟫ the  (0.75, h1)
-  a different city who you have to get⟦ approvals⟧  →   and it's a different city⟪ who⟫ you  (0.58, h0)
-  minority in this situation! Don't hate⟦ me⟧  →  . I know I'm the⟪ minority⟫ in  (0.42, h1)
-  but to ask "are you sure?",⟦ only⟧  →   to ask "are you sure⟪?",⟫ only  (0.28, h1)
- , but I wouldn't bet on it⟦ if⟧  →   wrong, but I wouldn't⟪ bet⟫ on  (0.15, h1)
-  daddy loved and still loves chocolates just like⟦ you⟧  →  .⏎⏎So you see daddy⟪ loved⟫ and  (0.54, h2)

#### L15 kv0 c206 (head h0) — work 0.009, rate 0.414 | cos(k, init)=0.49, cos(q, init)=0.73, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`: \tpp ·  Dus ·  raf · \r\n\t\t\r\n · Gli · ・・・・ ·  tel ·         \r\n\r\n  *(init:         \r\n\r\n · \r\n\t\t\r\n · \t\t\t\t\r\n · \t\t\n\t\n · \t\r\n\t\r\n)*
- `key S_z`:  Dus ·  Vip ·  raf ·  Pré · _DOT · XM · 濡 · モ  *(init:  Res ·  fou · Nom ·  favour ·  sulla)*
- `key R`: ™ · ® · 这个名字 · ®, · 顾名思义 · anst · antil ·  vs  *(init: 睦 · 然大 · Registr · ̀ · bean)*
- `key R_z`: ™ · 这个名字 · .confirm ·  shopper ·  Ill · ® · LOUD · 三日  *(init: Registr ·  louder · bean ·  negativity ·  lign)*
- `query S`:   ·  " · “ · . · \n ·  pornstar ·  `" · "  *(init:         \r\n\r\n · \r\n\t\t\r\n · ・・・・ · 何不 ·  imb)*
- `query S_z`: 名为 · 稱為 · ~/ ·  infamous · igid ·  titled · 可谓 · 霧  *(init: "Our · 何不 · 而这些 · .% · 让您的)*
- `query R`: 命名为 · 谓之 · -- · 叫做 · -% · 名为 · ambi ·    *(init: 我们这个 ·   · ADER · bert ·  F)*
- `query R_z`: 命名为 · 这个故事 ·  Household · -% · -- ·  nama · 我们这个 · 千瓦时  *(init: 我们这个 · CLK · ADER ·  heartbreaking · bert)*

**Top keys:**

- - taurants have a reading program and a Meat⟪head⟫ of the
- 8” when fully extended.⏎⏎IKEA fun⟪times⟫⏎⏎I
- -known, and almost unknown⏎Dementia paraly⟪tica⟫⏎Por
-  complex assembles in a cell.⏎⏎MOL⟪2⟫22
-  believe I know what people want."⏎⏎Warrior⟪ Works⟫, a
-  MPS IIID.⏎⏎Mutations in the G⟪NS⟫, H
-  the attraction for you in starting new companies like Cent⟪ice⟫?⏎⏎
-  by going to Church and then heading to the Blue⟪ Moose⟫ for brunch

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  box for Centipede is maho⟦os⟧  →   Centipede is maho⟪os⟫ive  (0.95, h1)
- civilian’ contractors. The Palan⟦qu⟧  →  ’ contractors. The Palan⟪qu⟫ero  (0.92, h1)
-  the cofounder of a product called Y⟦ipp⟧  →  ounder of a product called Y⟪ipp⟫ie  (0.75, h1)
-  El Naufragio de las Palabras⟦ [⟧  →   Antonio Otero's El Nau⟪frag⟫io  (0.47, h1)
-  or adapt, said Ana Vicedo⟦-C⟧  →   or adapt, said Ana V⟪iced⟫o  (0.44, h1)
- .⏎⏎Mutations in the GNS⟦,⟧  →  ⏎⏎Mutations in the G⟪NS⟫,  (0.58, h0)

#### L15 kv0 c187 (head h2) — work 0.008, rate 0.443 | cos(k, init)=0.41, cos(q, init)=0.35, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n · \t\r\n\t\r\n ·         \r\n\r\n · \t\t\n\t\n · \tpp ·         \r\n        \r\n · \tfp  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n · \t\r\n\t\r\n ·         \r\n\r\n · \t\t\n\t\n)*
- `key S_z`: 我们还要 · 我还要 · \ttp · \tdialog · \tprogress · (':', · \tmeta · _CY  *(init: 工作及 · _rsp · 我也要 · &a · 宸)*
- `key R`: 等各项 ·  routine · 扣 ·  Routine · 偏 · alm · bru · 同行  *(init: 够 · brero · 和第 · 貼 · 扣)*
- `key R_z`: 等各项 ·  routine ·  Routine · 多吃 · tid ·  Ches · bru ·  blocker  *(init: brero ·  electronically · 够 ·  Mariners ·  Electronic)*
- `query S`:   ·  " · “ · . · \n · s · " ·  pornstar  *(init: \t\t\t\t\r\n · \r\n\t\t\r\n · \t\r\n\t\r\n ·         \r\n\r\n · \tfp)*
- `query S_z`: 權 · ń ·  :: · .jp · 研究室 · 庆 · 的海 · Rub  *(init: 平台上 · 又如何 · 怎樣 ·  gg · 怎样)*
- `query R`: agged · ек · ainer · 转自 ·  unrelated · 科目 · ==" · mma  *(init: 助 · angen · 纳 · 第八章 · 納)*
- `query R_z`: agged · 科目 · 转自 · 之位 · ==" · ainer · 财神 · midt  *(init: August · 获得了 ·  agosto · 復活 ·  August)*

**Top keys:**

- prove this question⏎⏎9 Answers 9⏎⏎up⟪ vote⟫ 2
-  = {http://www.jhpr.ir/article⟪_⟫
-  need, at what frequency.⏎⏎share¦im⟪prove⟫ this answer
-  Cluster Evaluation⏎⏎Cite This Article⏎⏎⏎Highlight and⟪ copy⟫ the desired
-  Oct / Nov 2009⏎⏎Pin⟪ It⟫⏎⏎FR
-  you'll find more options.⏎⏎share¦im⟪prove⟫ this answer
- d by University at Albany, SUNY⏎Site⟪ Menu⟫ ▼⏎⏎
- velies!⏎⏎⏎Saturday, November 8,⟪ ⟫20

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , at what frequency.⏎⏎share¦⟦im⟧  →   suggestions?⏎⏎share¦im⟪prove⟫ this  (0.56, h2)
-  was a production server.)⏎⏎share¦⟦im⟧  →   advanced!!⏎⏎share¦im⟪prove⟫ this  (0.50, h2)
- _92591.html},⟦ e⟧  →  -3918},⟪ doi⟫ =  (0.23, h2)
-  you, Indian Idol!⏎⏎⏎megan⟦ said⟧  →  , November 02,⟪ ⟫2  (0.50, h1)
- 'll find more options.⏎⏎share¦⟦im⟧  →   loss.⏎⏎share¦im⟪prove⟫ this  (0.53, h2)
-  out?⏎no reactions⏎⏎comments (⟦7⟧  →   out?⏎no reactions⏎⏎⟪comments⟫ (  (0.64, h2)

### L15 kv1

#### L15 kv1 c75 (head h7) — work 0.035, rate 0.487 | cos(k, init)=0.34, cos(q, init)=0.38, cos(k, q)=-0.06

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n ·         \r\n        \r\n ·                     \r\n ·         \n        \n        \n · \t\t\n\t\n  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n        \r\n ·         \r\n\r\n ·  relent)*
- `key S_z`: \t\t\t\t   · \tpart · \tthe · \t\t\t\r\n · \tnet · \tthat · \t\t\t\t\r\n · \t\t\t\t   *(init: ţa · _Un · _don · 多万元 ·  Darren)*
- `key R`: urna · ”? · iso · }\\" · 代 · 利斯 · -pocket · 牡丹  *(init:  dah · 过夜 · atak ·  articul ·  xá)*
- `key R_z`: 牡丹 ·  rockets · 發言人 · ”— · )", · }", · >"; ·  mica  *(init:  rockets · 数据处理 · 爷 ·  Register ·  "@)*
- `query S`:  pornstar · ventus ·  Blowjob · 爆棚 · 慰 · 火烧 · 感十足 · enticator  *(init:  pornstar · 火烧 · ayan · 禁 · 塔尔)*
- `query S_z`:  cumshot · zheimer · 大楼 · 打掉 · 福田 · 月刊 · 菜园 ·  bonito  *(init: 东山 · 轩 · 靳 · 纶 · 小山)*
- `query R`:  crowds · īt · _cast ·  somebody · ── · .point · hes ·  Abed  *(init: ей · lak · ecess · ек · ’t)*
- `query R_z`: .point ·  Abed ·       · īt ·  somebody ·  ABD · ＿＿ ·  Bohr  *(init: ей · ecess · lak · Point ·  Coke)*

**Top keys:**

-  and put it right in front of the users."⟪⏎⏎⟫Martell
-  very companies, who were responsible for his troubles.⟪⏎⏎⟫The Foreign
-  can be drawn about the Culture of those individuals.⟪⏎⏎⟫This school
- 's right it's definitely along this lines.⏎⏎⟪   ⟫ I've
-  a responsible global citizen and accept this money.⟪ ⟫⏎⏎Of
-  all folders from Source account to Target account.⏎⟪ ⟫ 5
- ⏎APA Johnson, J. R. (2⟪0⟫07
-  to counteract the established bureaucratic and ideological state.⟪⏎⏎⟫Divination

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 000 to take military training course⟦⏎⏎⟧  →  ⟪Canadian⟫ high  (0.93, h7)
-  Gaojiashania by Zhur⟦av⟧  →  ⟪Recently⟫,  (0.95, h5)
-  find the real problems affecting the Dodgers.⟦⏎⏎⟧  →  ⟪What⟫'s  (0.85, h7)
-  • Visitor Address⏎    Thormø⟦hl⟧  →  ⟪•⟫ E  (0.89, h5)
-  Action, activity and the chance to play⟦⏎⏎⟧  →  ⟪Say⟫ it  (0.88, h7)
-  past data does not give accurate prediction.⟦⏎⏎⟧  →  ⟪Take⟫ the  (0.83, h7)

#### L15 kv1 c48 (head h4) — work 0.014, rate 0.529 | cos(k, init)=0.46, cos(q, init)=0.70, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`:  relent · \r\n\t\t\r\n · .setVertical · iParam ·  sophistic ·         \r\n\r\n · 點我 · ewiz  *(init: \r\n\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n · \t\t\t\t\r\n · 版下载)*
- `key S_z`:  reck · aschen · .FILES ·  gays · (today ·  Ria · iParam ·  portug  *(init: ocache · 心中有 · 工业革命 · 黃金 · .GetEnumerator)*
- `key R`: uder · 也一样 · -wide · 看点 · istes · 也是如此 · 上与 · ypass  *(init: anska · parallel · 以后再 · 周刊 · 荒芜)*
- `key R_z`: 也一样 · 看点 · uder · -wide · 注意事項 · OULD · 上与 · .Mapping  *(init: 证券交易所 · 荒芜 · parallel · 以后再 · 遭遇)*
- `query S`:  pornstar · ventus ·  `" · 慰 · enticator · .exports · 综合征 · opathy  *(init:  pornstar ·  " ·   ·  `" · “)*
- `query S_z`:  multin · 吓了一跳 · 衛生 ·  oppressed ·  lingua ·  Bento · 社会治安 ·  resistant  *(init:  localhost · 远离 · 球蛋白 · .exports · 去吧)*
- `query R`: 国外 ·  overseas · 国外的 ·  abroad ·  foreign · 娘家 ·  offshore · 外界  *(init:  elsewhere ·  across ·  northern · 国外的 ·  mainland)*
- `query R_z`:  overseas · 国外 · 国外的 · 海外 ·  foreign ·  abroad ·  northern ·  offshore  *(init:  northern ·  southern ·  overseas · 国外的 ·  north)*

**Top keys:**

-  and white television was introduced for the first time in⟪ India⟫. All
-  that Gandhi's legacy is responsible for misogynism in⟪ India⟫ is pre
-  plans to extend it to other cities and towns in⟪ Saskatchewan⟫.⏎⏎
- propriation and privatisation of monastic properties in⟪ Spain⟫ from 
-  and maintaining a healthy weight, yet in the U⟪.S⟫. prevention
-  by human-induced climate change is killing humans around the⟪ world⟫.⏎⏎
-  for nuclear pore complex biogenesis in S. cere⟪vis⟫iae.
-  in documenting part of the contemporary art scene on the⟪ Island⟫. My

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  stellar black holes have also been discovered in⟦ neighboring⟧  →   been tentatively identified in the⟪ Milky⟫ Way  (0.40, h4)
- , a close ally of the Conservative government⟦ in⟧  →   end of the last century,⟪ Canada⟫,  (0.28, h4)
-  the coeval upper Aim Formation of the⟦ southern⟧  →  t Formation of the northern Siber⟪ian⟫ Platform  (0.40, h4)
-  addresses tourist crimes committed in the United States⟦,⟧  →   tourist crimes committed in the United⟪ States⟫,  (0.70, h4)
-  for information on sustainable seafood in the US⟦,⟧  →   information on sustainable seafood in the⟪ US⟫,  (0.89, h4)
-  It is common throughout the world but inf⟦requent⟧  →  . It is common throughout the⟪ world⟫ but  (0.83, h4)

#### L15 kv1 c52 (head h4) — work 0.009, rate 0.592 | cos(k, init)=0.22, cos(q, init)=0.49, cos(k, q)=-0.07

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · …the · (resultado · \t\t\t\t\r\n · ('<? · 版下载 · 让广大 ·  relent  *(init: 据介绍 · Sie · 一如既往地 · 毋庸置疑 · RecognitionException)*
- `key S_z`: (resultado · ‘s · …the · 也是很 · .Validation · ,'% · 相对来说 · 他们还  *(init:  Joyce ·  Reis · msgid ·  QE · 请登录)*
- `key R`: ”… ·  appr · 拭目以待 · zuki · ledo · 港币 · atively · \n      \n  *(init: )": · 言道 · 霞 · feit · me)*
- `key R_z`: (work · (messages · (kwargs · ()}, ·  προ · Craig · //*[ · 办公桌  *(init: though ·  MA · ":{" · )": · 霞)*
- `query S`:   · \n ·  " · “ · . · 1 · s · {"  *(init:   · . · ventus · eyer · 西斯)*
- `query S_z`: )、 · "," · istr · 者和 · 和 · .', · \\",\\" · 」、「  *(init: ++; · .vs · <- ·  ); ·  ~/.)*
- `query R`: 与之 ·  others · :start ·  thereafter · /details · yer ·  ensuite · medi  *(init:  others ·  Others · 其次是 · others · 另一)*
- `query R_z`: 与之 · :start · _UNITS ·  ensuite ·  Rai ·  Became · =(' ·  thereafter  *(init:  others ·  Others · others · 其次是 · Others)*

**Top keys:**

- ⏎⏎share¦improve this answer⏎Backtesting⟪ and⟫ BackC
-  not practical, then follow the below steps.⏎⏎⟪You⟫ can use
-  city who you have to get approvals from.⏎⏎⟪Q⟫: So
-  determined. gyno nipples fat inverted Aggravated⟪:⟫ Legs and
- .⏎⏎share¦improve this answer⏎⏎Both⟪ your⟫ outbound firewall
-  all make unintentional mistakes. And junior tennis players⟪ who⟫ are barely
-  tend to form discrete burrows with approximately parallel walls⟪ (⟫except in
-  will to be restored does exist. This could be⟪ through⟫ the use

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  actions taken by a character did not follow⟦ from⟧  →  , readers, felt that the⟪ actions⟫ taken  (0.48, h4)
-  incorporate price intelligence from 1 month ago⟦.⟧  →   you trying to achieve. Do⟪ you⟫ look  (0.19, h4)
- We said that the argument was made,⟦ but⟧  →   the Seattle Seahawks.⏎⏎We⟪ said⟫ that  (0.41, h4)
-  guard—and sometimes careless—while on vacation⟦.⟧  →   money and other valuables.⟪ Second⟫,  (0.81, h4)
-  this answer⏎⏎Both your outbound firewall/router⟦ and⟧  →  prove this answer⏎⏎Both your⟪ outbound⟫ firewall  (0.46, h7)
-  city who you have to get approvals from⟦.⟧  →   and ordinances. In St.⟪ Louis⟫,  (0.32, h4)

#### L15 kv1 c93 (head h7) — work 0.009, rate 0.414 | cos(k, init)=0.58, cos(q, init)=0.70, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`:  incarcer ·  deton · 科学化 ·  actively ·  posse ·  finalized ·  sustain · 并组织  *(init: \t\t\n\t\n ·  incarcer · \r\n\t\t\r\n · 其他媒体 · 的朋友可以)*
- `key S_z`:  deton ·  finalized ·  fascin ·  posse ·  actively ·  sustain ·  motivate · 科学化  *(init: 都是可以 · 中老年人 · .setAuto · 裙子 · leanup)*
- `key R`: /disable · ively · 和利用 · 性地 · 和调整 · /remove · /re · 并组织  *(init: /disable · ively · pret · 和完善 · /use)*
- `key R_z`: /disable · /reset · ively · 和调整 · /remove · 和利用 · /re · /create  *(init: /disable · /use · /remove · roduce ·  distracted)*
- `query S`:   ·  " · “ · \n · fully · . · - ·  `"  *(init: itori · onto · to · ality · fully)*
- `query S_z`: ,to · 时间来 · 有人会 · 它可以 · 也是可以 · 都是可以 · 有所 · 既可以  *(init: ,to · (to · to · 勇于 · 又可)*
- `query R`:  being · anc · izza ·  up · asil · avo ·  ups · azing  *(init: asty · asting · 我来说 · anc · &R)*
- `query R_z`:  being ·  quick · anc · izza · (',' ·  up · 却又 · being  *(init: asty · asting · 理解 · 我们就 · 我来说)*

**Top keys:**

- , Tyler and the USC team have been able to⟪ construct⟫ and track
-  substitute materials for the things that you need to take⟪ out⟫. Be
-  Retrieval Representative telling me that Sprint could not legally⟪ retrieve⟫ data on
- ster/Flash90)⏎⏎“By er⟪asing⟫ the statement
-  of our houses means less fossil fuels need to be⟪ extracted⟫ from the
-  used through the working channels.⏎⏎Small stones are⟪ removed⟫ directly,
-  is freely available information, although the challenge was to⟪ compile⟫ it in
-  says. "Overall, the willingness of restaurants to⟪ bring⟫ kids in

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the USC team have been able to construct⟦ and⟧  →   USC team have been able to⟪ construct⟫ and  (0.80, h4)
-  personality or psychology of individuals can be studied⟦ and⟧  →   or psychology of individuals can be⟪ studied⟫ and  (0.75, h4)
-  emotional response within your chart you must weigh⟦ and⟧  →   response within your chart you must⟪ weigh⟫ and  (0.87, h4)
- , it is becoming increasingly important to find⟦ and⟧  →   it is becoming increasingly important to⟪ find⟫ and  (0.65, h4)
-  (1) (they are), but⟦ to⟧  →   epidemiology is not really to⟪ determine⟫ “  (0.90, h7)
-  it's a different city who you have⟦ to⟧  →  't endure what you have to⟪ go⟫ through  (0.57, h7)

### L19 kv0

#### L19 kv0 c114 (head h3) — work 0.016, rate 0.407 | cos(k, init)=0.60, cos(q, init)=0.77, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`: _FEED · 連載 · .fig ·  Rowe · walking ·  Markus ·  CHAPTER · ('^  *(init: 调查报告 · 传 · istar ·  Barros · LOSS)*
- `key S_z`: 轉換 ·  CHAPTER · _FEED · (profile · .MESSAGE · (split ·  descub · [layer  *(init: 訪問 ·  UPDATE · 交接 · 调查报告 · 传出)*
- `key R`: edly · 和处理 · uas · 和支持 · TOT · egn · /rem · quent  *(init: ductory · edly · itto · ebe · TUR)*
- `key R_z`: Jwt · TOT · uas · edly · egn · ね · SIG · quent  *(init: -wing · ductory · 空气中的 · ebe · ulsive)*
- `query S`:   ·  pornstar ·  " · “ ·  `" · ventus · .edu · \n  *(init:  pornstar ·   ·  " · ventus · “)*
- `query S_z`: omba · clare · 著的 · rave · 波器 · 布的 · 分布式 · 配的  *(init: 建制 ·  Awake ·  handjob ·  Blowjob · .mix)*
- `query R`: ад · 屆 · 新篇章 · 运会 · 枝花 · 堂的 · iland · agement  *(init:  circum · .att · umbu · inkin · .cut)*
- `query R_z`: .Bar · 套房 ·  Rowe · ад · 屆 · (day · 新篇章 ·  stringent  *(init:  circum · .att · umbu · .cut · annual)*

**Top keys:**

-  on it if it was a production server.)⏎⏎⟪share⟫¦im
-  app. Martell TV looks like a real TV⟪ guide⟫, with
-  opposite sides. Width variations along the body of a⟪ trace⟫-making individual
-  formatting cover letter ymca. Big ten a⟪ formatting⟫ cover letter
-  on Google, you'll find more options.⏎⏎⟪share⟫¦im
- ipede of his opponent looking to remove all the⟪ segments⟫ of it
- 912018, as the scientists⟪ wrote⟫ in the
- op surface all the way through the holes in the⟪ frame⟫.⏎⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- attings cover letter ymca of⟦ formatting⟧  →   the managerial information about your formatting⟪ cover⟫ letter  (0.15, h3)
- . 43 pages.⏎Ac⟦ademic⟧  →   Compartmentalization⏎⏎Academic⟪ article⟫⏎  (0.83, h3)
-  the project. To change the data provider⟦,⟧  →   To change the principal investigator,⟪ contact⟫ us  (0.38, h3)
- .⏎⏎Sacrifices - section⟦ by⟧  →  esse. Details of the individual⟪ sections⟫ are  (0.20, h3)
-  server.)⏎⏎share¦improve this⟦ answer⟧  →  ⏎⏎Thanks in advanced!!⏎⏎⟪share⟫¦  (0.38, h3)
- ellar⏎⏎Iberian Settlement of Pu⟦ig⟧  →   la Murtra and Puig⟪ Cast⟫ellar  (0.44, h3)

#### L19 kv0 c129 (head h1) — work 0.014, rate 0.388 | cos(k, init)=0.56, cos(q, init)=0.56, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`: 党风 · 尧 · iod · 胰 · 婆 · 大理石 · 渊 · 黄牛  *(init: 冶 · 国税 · 喜乐 · 婴 · 杉)*
- `key S_z`: 党风 · _dicts · 胰 ·  kube · 水利工程 · 冶金 · _taxonomy · .lu  *(init: .Ph · 州的 · 宮 · 时代的 · ohan)*
- `key R`: ette · 化的 · izing · frog · ized · jal · aven · 以下是  *(init: uck · xis · 好在 · alled · EDA)*
- `key R_z`: 化的 · frog · ette ·  giant · hed · 证书的 · jal · /client  *(init:  damaging · Perl · 职能部门 · xe · uck)*
- `query S`:   ·  " · “ ·  pornstar · . · \n ·  `" · ventus  *(init: ventus ·  pornstar · .edu ·  " ·  `")*
- `query S_z`: PACE · :. · omba · zg · roller · )[' ·  '); · );\\  *(init: 大叫 ·  Gone · 则认为 · VILLE · ousand)*
- `query R`: ей · ＾ · umos · **- · dol · iche · etr · LEE  *(init: ucz ·  Instit · andre · 淆 · 瑜)*
- `query R_z`: ＾ · ей · 獅 · .basic · .median · .fileName ·  lei · .no  *(init: ucz ·  Instit · 淆 ·  piano ·  institute)*

**Top keys:**

-  PFGE is necessary to improve specificity, thereby avoiding⟪ fruit⟫less investigative
-  Data Retrieval Representative telling me that Sprint could not⟪ legally⟫ retrieve data
-  black hole. Around a black hole there is a⟪ math⟫ematically
-  roboticization process. Now 100%⟪ mechanical⟫, they
-  Alster/Flash90)⏎⏎“By⟪ er⟫asing the
-  with memberships in associations, and those who participated in⟪ scientific⟫ meetings/se
-  theory. Malinowski suggested that individuals have certain⟪ physiological⟫ needs and
- rometers using a patented coded-aperture technology for⟪ scientific⟫ research,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  all come to love? The only teen⟦y⟧  →   to love? The only teen⟪y⟫,  (0.46, h1)
- Ymca formatting cover letter and more⟦ b⟧  →   we and personal life. B⟪ brut⟫us  (0.64, h1)
- 't pick just one. Anything by Kas⟦ie⟧  →   point of view, Kasie⟪ West⟫ because  (0.92, h1)
-  can get the resolution of a 1⟦0⟧  →   take a 10 meg⟪apixel⟫ photo  (0.41, h1)
-  pointless supplies that you donor actually requires yet⟦ you⟧  →   cash for pointless supplies that you⟪ donor⟫ actually  (0.51, h1)
-  method is not practical, then follow the⟦ below⟧  →   limited, here is the sample⟪ workflow⟫ for  (0.56, h1)

#### L19 kv0 c210 (head h1) — work 0.013, rate 0.486 | cos(k, init)=0.41, cos(q, init)=0.49, cos(k, q)=-0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  Tmin · 版下载 · (resultado · 函授 ·  PBB · .IsChecked ·  beis · 紳  *(init: 郸 · 女排 · \x19 · 漩 ·  CASA)*
- `key S_z`: 函授 · 豬肉 · 一帶 · 主機 · 好几次 · _ctxt ·  inve · 證實  *(init: 女排 · 三口 · 頸 · 考取 ·  stella)*
- `key R`: \\[ · \\xf · \\x · \\xc · resto ·  "** · 也罢 · \\xd  *(init: 这段 · 戒 · /software · 舍 · ingles)*
- `key R_z`: \\[ · 正月初 · \\x · \\xc · \\xd · resto · \\xf · 代办  *(init: 这段 · 戒 · 的最后 · Kamis · ной)*
- `query S`:   ·  " · \n · “ · . ·  “ · " ·  `"  *(init:   ·  " · \n · “ · .)*
- `query S_z`: erson · ource ·  neon · heim · ger · arter · 最新的 ·  since  *(init: 氨酸 · ertificate · 传说中的 ·  Homemade · ventus)*
- `query R`:   · … · اد · \r\n · …. · \n · ivo · 了其  *(init: … · 等内容 · ― · ( · ＾)*
- `query R_z`: asions · 了其 ·  Psychiatry ·  pemimpin · … · ivo · .btnAdd · 瑶  *(init: 等内容 · 简直是 · ― · (mm · )},)*

**Top keys:**

- ” or “Environmental Studies.”⏎⏎Colonel Ross⟪ Erm⟫el,
-  your blog?⏎⏎Carlos Antonio Otero (CA⟪O⟫)- The
-  whose range continues to decline.⏎⏎Rafael⟪ Fur⟫cal is
-  Bertran Nicolau, on the old house of⟪ Ça⟫ Murtra
-  and elsewhere at that time. American anthropologist Ruth⟪ Benedict⟫ helped develop
-  -- Recent acquisitions between major players such as Speedway,⟪ Hess⟫, Sun
-  Formation and Gaojiashania from the upper⟪ Aim⟫ Formation is
-  the two countries.⏎⏎Venezuelan President⟪ Chavez⟫ is clear

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a position he has no business playing.⟦ Signing⟧  →  36-year old Jamey⟪ Carroll⟫ has  (0.47, h3)
-  practices and story and got to talk to⟦ John⟧  →   Oak Island, NC. John⟪ Haag⟫ has  (0.56, h1)
-  McMullin raised less than that,⟦ and⟧  →   the lower-bound threshold. Jill⟪ Stein⟫ and  (0.25, h1)
-  southern Siberian Platform as the ichn⟦ogen⟧  →  iscate ichnogenus⟪ Nen⟫ox  (0.71, h1)
-  gender “as much as possible.”⏎⏎⟦Z⟧  →  ifying existing rules.⏎⏎Z⟪ion⟫ist  (0.37, h1)
-  of view, Kasie West because I⟦ LOVE⟧  →   fan-girl point of view,⟪ Kas⟫ie  (0.67, h3)

#### L19 kv0 c125 (head h0) — work 0.012, rate 0.452 | cos(k, init)=0.63, cos(q, init)=0.54, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  Omni · 而易 ·  unfavor ·  improb · ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~ ·  Reliable ·  overclock ·  prelim  *(init:  relent · \r\n\t\t\r\n · 不可缺少 · \t\t\t\t\r\n ·  Afin)*
- `key S_z`: 而易 ·  Reliable ·  unfavor · 而同 ·  Unlike · _favorite · _prom ·  Mere  *(init: .Requires · 而易 ·  unfavor ·  incor · :NO)*
- `key R`: -looking · enthe · uously · werpen · ness · -turned · looking · edb  *(init: -looking · ness · .www · itarian · antuan)*
- `key R_z`: SORT · enthe · looking · werpen · 剧目 · -duration · atement ·  lago  *(init: -looking · .Random · .www · 可是在 · antuan)*
- `query S`:  pornstar ·   ·  " · ventus · “ ·  `" · .edu · opathy  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n ·                     \r\n)*
- `query S_z`: rement · orem ·  thereof ·  propri · uding · 然是 ·  decrement · aisen  *(init: 促進 ·  “. ·  dentro · 都是因为 ·  “…)*
- `query R`: 促进会 · iche · (conf · ominated · utch · kö ·  Moreira · perator  *(init: kev · 项规定 ·  ‘ · (Abstract · ..)*
- `query R_z`: (conf · (custom · .ab ·  sus · 促进会 · _conf ·  Moreira ·  cum  *(init: (Abstract · .ALL · 杂物 ·  Saigon · ..)*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
-  TYLER ARD/CATERS NEWS: The⟪ Pref⟫rontal
-  sharp conflict. Fitzgerald's accomodation with the⟪ Wa⟫Po bends
- .63], we ran a story on rising⟪ multiples⟫. Along
-  fifteenth century. It is situated in the ⟪Si⟫erra de
-  of direction for 3 timeframes to roughly gauge⟪ bias⟫ of market
-  is the attraction for you in starting new companies like⟪ Cent⟫ice?
-  important of these was Functionalism. Bronislaw⟪ Mal⟫inowski

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  cardio sessions per pint of gyno nipples⟦ fat⟧  →   weight is gyno nipples fat⟪ inverted⟫ shaking  (0.50, h0)
-  replicate the wiring of the brain.⏎⏎⟦PIC⟧  →   in three dimensions.⏎⏎PIC⟪ BY⟫ TY  (0.91, h0)
-  allow RDC connections locally.⏎⏎share⟦¦⟧  →   production server.)⏎⏎share¦⟪im⟫prove  (0.30, h0)
-  Signing him to be a backup for injury⟦-pr⟧  →   one of the better defensive short⟪stops⟫ in  (0.34, h0)
- 'll find more options.⏎⏎share¦⟦im⟧  →   loss.⏎⏎share¦im⟪prove⟫ this  (0.83, h0)
-  therapy⏎Serotonin imbalance⏎Leuc⟦ine⟧  →  opamine excess⏎Serine⟪ excess⟫⏎  (0.31, h0)

### L19 kv1

#### L19 kv1 c110 (head h7) — work 0.011, rate 0.474 | cos(k, init)=0.34, cos(q, init)=0.40, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar · ,', · ,", · \\"", · ventus ·  terrains · 特色美食 · ;',  *(init:  examinations ·  southwestern · asks · iski ·  computations)*
- `key S_z`:  '*', ·  §§ ·  '.', ·  ',', ·  terrains · >>() · \\"", · ,',  *(init:  workplaces ·  computations ·  worksheets ·  artworks · iski)*
- `key R`: izr · atically · entially · arily · rics · 的身 · 往来 · hdr  *(init: ир · 而就 · ["+ · 珊 · ously)*
- `key R_z`:  Iber · urdy · @return · hdr · caler · 的身 · atically · izr  *(init: ир · 半功 · Hot ·  unavailable · _VERIFY)*
- `query S`:  pornstar · ventus · .edu ·   ·  " · theless · “ ·  `"  *(init:  pornstar · ventus ·  hereby · .gov ·  `")*
- `query S_z`: uisine · ovement · 点了点头 ·  aforementioned · zione · ayette · BOSE ·  amongst  *(init:  whatsoever ·  thereof · .flatten ·  SHALL · 人民法院)*
- `query R`: egy · isz · ictions ·  amongst · 咔 ·  ― · 't · 堪称  *(init: 存在一定的 ·  as · kens · _that · iri)*
- `query R_z`: 't · ictions · -you ·  huge · 堪称 · 多有 · 咔 · exam  *(init:  as · 存在一定的 · EmailAddress · _that · 视作)*

**Top keys:**

-  Bertran Nicolau, on the old house of⟪ Ça⟫ Murtra
- , culturally derived needs and he saw these as being⟪ economics⟫, social
-  30 years and his sons have been working⟪ haag⟫andsons
-  CMU legal, may specify whether a project-specific⟪ terms⟫ of use
-  your blog?⏎⏎Carlos Antonio Otero (CA⟪O⟫)- The
-  are extravagant not neglecting to make reference to the⟪ supports⟫ that structure
-  on presidential elections, how fundraising is affected by new⟪ technologies⟫, and
-  joke haha⏎6. What book would you recommend⟪ everyone⟫ read?

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  buy in a month?⏎Sometimes none⟦,⟧  →   buy in a month?⏎⟪Sometimes⟫ none  (0.87, h7)
- inces We are not of the computers of⟦ our⟧  →   letter ymca of our⟪ judgments⟫.  (0.87, h7)
-  Paper FIN 571 Guillermo Furniture⟦ Store⟧  →   Essay⏎⏎Guillermo Furniture Store⟪ Concepts⟫ Paper  (0.82, h7)
- Understanding your destiny is vital to forecasting what⟦ is⟧  →   can we predict what exactly is⟪ inherently⟫ unpredictable  (0.43, h7)
-  which it used to be. You can⟦ get⟧  →   some down time to search for⟪ certain⟫ stores  (0.16, h7)
-  nurses, those usually working the day shift⟦,⟧  →   group, including male nurses,⟪ those⟫ usually  (0.69, h7)

#### L19 kv1 c157 (head h5) — work 0.008, rate 0.468 | cos(k, init)=0.55, cos(q, init)=0.67, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`: 濡 · 抵挡 ·  bypass ·  elic ·  reconcile ·  vape · hid ·  rely  *(init: 妥 · 享受 · 享 · 雯 · 继承)*
- `key S_z`:  elic ·  coincide · 患上 · 可以采用 · 承擔 · 并获得 · .solve ·  avoids  *(init: 妥 · 停靠 · 继承 · 登上 · を取得)*
- `key R`: /disable · 和调整 · 和利用 · 和维护 · 和处理 · 和提升 · 和理解 · /remove  *(init: 和利用 · /remove · 和完善 · /disable · 和处理)*
- `key R_z`: 和调整 · 和利用 · 并保持 · 和维护 · /create · /update · 并使用 · uate  *(init: /create · /remove · 其实在 · /get · 自己想)*
- `query S`:   ·  pornstar ·  " · 慰 · “ · .edu · ventus · s  *(init: pled ·   · led ·  " · orgetown)*
- `query S_z`:  Morrison · 走访 · 我愿 · adne ·  lament ·  Meg · empl · 不难  *(init: akedown · 理政 · Leod ·  Tecn · 维权)*
- `query R`: им · 为己 ·  reim · uffer ·  bypass · 享用 · ears · oint  *(init: icked ·  fetch · owi · ghi · 吸取)*
- `query R_z`: им ·  bypass · aking · IGNED · iving · 享用 · IVING ·  Att  *(init:  fetch · icked · 吸取 ·  retrieval · owi)*

**Top keys:**

-  be passing by when the bad call takes place and⟪ issue⟫ an over
- .⏎⏎Studies such as this are very tough to⟪ pull⟫ off,
- ," he adds. "What we're trying to⟪ capture⟫ is the
-  undergraduate education and other comprehensive studies. In order to⟪ achieved⟫ a desired
-  all the segments of it from the board. They⟪ achieve⟫ this by
-  IP address, which isn't very secure, or⟪ establish⟫ a VPN
-  Temporal Power⏎⏎During this century, the state⟪ acquired⟫ certain religious
- , small wiggles from side to side to⟪ maintain⟫ balance and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  art. They have obtained what other virtual⟦ entrepreneurs⟧  →   of contemporary art. They have⟪ obtained⟫ what  (0.52, h5)
- , it is the polar opposite of the⟦ position⟧  →   a lot different from the position⟪ adopted⟫ by  (0.62, h5)
-  Imap to another Imap server can⟦ be⟧  →   few MAP migration tools that can⟪ accomplish⟫ what  (0.47, h5)
-   • What type of data are you⟦ trying⟧  →   What dynamics are you trying to⟪ capture⟫?  (0.37, h6)
-  only considered as valuable as their ability to⟦ pre⟧  →   in a mechanical form and pre⟪form⟫ similar  (0.84, h5)
-  at going up the rooftop yourself, attempt⟦ to⟧  →   take out. Be cautious in⟪ picking⟫ inadequate  (0.07, h7)

#### L19 kv1 c76 (head h4) — work 0.008, rate 0.564 | cos(k, init)=0.67, cos(q, init)=0.36, cos(k, q)=-0.02

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · (resultado · \t\t\t\t\r\n · 版下载 ·  relent · …the · ('<? · RecognitionException  *(init: \r\n\t\t\r\n ·  relent · \t\t\t\t\r\n · 版下载 · …the)*
- `key S_z`: 那時 · (resultado · 讓她 · =\'"+ · 而且还有 · 當初 · ,'% · 相对来说  *(init: _REFERER · 顾名思义 · 请与我们联系 · RecognitionException · 和控制)*
- `key R`: \n                \n · \n                        \n · \n      \n · \n            \n · مار · .Comparator · \n   \n · \n                    \n  *(init: udian · —who · \n                        \n · 的还有 · arring)*
- `key R_z`: (Login · (customer ·  ケ ·  ((' · ickl · \n                \n · .rate · (upload  *(init: 的还有 ·  immunity · Massage ·  répondre · Barcode)*
- `query S`:   ·  pornstar ·  " · “ · s · . · ventus ·  `"  *(init:  "\' ·  tended ·  filmy ·  ([[ ·  `")*
- `query S_z`:  alongside · .delegate · —who · 那可是 ·  proprietary ·  harmful · _roles ·  hoping  *(init:  tended ·  ([[ ·  filmy ·  adequate ·  (*.)*
- `query R`: ... · :... ·  accordingly ·  nearby · —which · 麻省 · 1 ·  afterward  *(init: …), ·  anymore · » · 在了地上 · …」)*
- `query R_z`: :... · —which ·  accordingly ·  também · scss · _chg ·  also · .CopyTo  *(init: » ·  anymore · 就不会 · 」。 · …),)*

**Top keys:**

-  all mails to new server automatically(as its the default⟪ behavior⟫ for IM
-  could mean a position change to left field (when⟪ Ramirez⟫ leaves next
-  Norway was interested in distribution in North America. In⟪ addition⟫
-  and I'll go into it a bit later.⟪ Basically⟫, it
-  little recourse but to ask "are you sure?",⟪ only⟫ to have
-  various brain abnormalities, however we haven’t begun to⟪ investigate⟫ that yet
-  What dynamics are you trying to capture? If you⟪ look⟫ to trade
-  nurses receive undergraduate education and other comprehensive studies. In⟪ order⟫ to achieved

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  from Source account to Target account.⏎⟦ ⟧  →  AP too.⏎  ⟪4⟫.  (0.73, h5)
- -making individual do not correlate with changes in⟦ width⟧  →   on opposite sides. Width variations⟪ along⟫ the  (0.22, h4)
-  scientific knowledge, participate in scientific meetings/se⟦min⟧  →  , participate in scientific meetings/se⟪min⟫ars  (0.17, h4)
-  out, small wiggles from side⟦ to⟧  →  , small wiggles from⟪ side⟫ to  (0.98, h5)
-  wing. He'd show me, step⟦ by⟧  →  . He'd show me,⟪ step⟫ by  (0.99, h5)
-  but that he will keep the Pound come⟦ what⟧  →   he will keep the Pound come⟪ what⟫ may  (0.71, h5)

#### L19 kv1 c255 (head h4) — work 0.008, rate 0.405 | cos(k, init)=0.03, cos(q, init)=0.24, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  ;-) · #plt · 文章了 · 产品和服务 ·  Clintons ·  Sarkozy ·  :-) ·  Seul  *(init: \t\t\t\t\r\n ·         \n        \n        \n ·         \r\n\r\n · \r\n\t\t\r\n ·                     \r\n)*
- `key S_z`: 难道是 · 的背后 · 臉上 · 毕业了 · 怀孕了 ·  chaque · 创造条件 · 的考生  *(init: (screen ·  Yves ·  σ ·  द ·  Mario)*
- `key R`: anism · 以下简称 · omics · ames · rogen ·  \\\\ · <think> · 以及各种  *(init: ...) · ...). · ...] ·  ...) ·  ...)*
- `key R_z`: anism · 臉上 · 洁面 · oystick ·  appoint · ,request · christ ·  repr  *(init: ...) · ...] · ...). ·  ...) ·  compositions)*
- `query S`:   ·  " · \n ·  pornstar · “ · . · s ·  `"  *(init:   ·  " · \n · “ ·  pornstar)*
- `query S_z`: 正在 · 同时也 · 般的 · 特别是 ·       · stand ·     · 背后  *(init: 洁净 · rightness · 接近 · 压抑 · ocene)*
- `query R`: \xa0 · ή · andal · 尔夫 · 着一 · \n · ič · í  *(init: ќ · 柏 ·  l · kish ·  kra)*
- `query R_z`: 着一 · ή · 在全 · 著 · 尔夫 ·  also · 了一件 · andal  *(init: ќ · 已是 ·  kra · 几个人 · 得很好)*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
-  okay : Action, activity and the chance to play⟪⏎⏎⟫56
- 11 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
- 012) discovered dense bioturbation fabrics⟪,⟫ the preserved
-  science by showing us the inner workings of our brains⟪⏎⏎⟫The incredible
- ly turning cyclone relief efforts into a propaganda campaign⟪.⟫ In some
-  providing evidence to Patrick Fitzgerald by out lawyering him⟪.⟫ (I

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 20c_b (1)⏎⏎⟦I⟧  →   activity and the chance to play⟪⏎⏎⟫5  (0.44, h4)
-  advice? Would soy balance me out?⟦⏎⟧  →  Soya Isoflavones⟪⏎⏎⟫Dos  (0.26, h4)
- 0 to take military training course⏎⏎With⟦ the⟧  →  0 to take military training course⟪⏎⏎⟫With  (0.59, h4)
- is rejoice as IDF updates its gender policies⟦⏎⏎⟧  →   as IDF updates its gender policies⟪⏎⏎⟫Female  (0.35, h4)
-  Furniture Store Concepts Paper FIN 57⟦1⟧  →  Guillermo Furniture Store Essay⟪⏎⏎⟫Gu  (0.62, h4)
- ⏎⏎What it does: Make spectrom⟦eters⟧  →  ented technology for spectrometers⟪⏎⏎⟫Founded  (0.25, h4)

### L23 kv0

#### L23 kv0 c209 (head h2) — work 0.012, rate 0.592 | cos(k, init)=0.19, cos(q, init)=0.02, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n ·  relent · …the · (resultado · \t\r\n\t\r\n · ywords  *(init: ymmetric · oxid · oxetine · ramer · metric)*
- `key S_z`: 有了很大的 · \t\t\t\t\r\n · 让广大 · \r\n\t\t\r\n · ywords ·  hones · 让更多的人 ·  tremendously  *(init: ymmetric · oxid · 那名 · 阿富汗 ·  symmetric)*
- `key R`: ).</ · ”; · ”… ·  ('$ ·  ((' · ---</ · ."</ · "]}  *(init: 罪魁 · 著有 · @gmail · 比自己 · +"_)*
- `key R_z`: ”; ·  ((' · ."</ · "]} ·  ('$ · (customer · ).</ · (Account  *(init: 钢管 · 岗位上 · /tty · 比自己 · +"_)*
- `query S`:   ·  pornstar · theless ·  " · \n · “ · .edu · opathy  *(init: 农民工 · ramer ·  unsubscribe · gable · czyk)*
- `query S_z`:  phrases · calls · Those · fraction · Battle ·  Courses · Whether · -making  *(init: 农民工 ·  swarm ·  loudly · 危害 · 骑兵)*
- `query R`: Lastly ·  womens · endency · ']][' · ]& · ikan · 专项行动 · 外的  *(init:  puro · ido · äch · 女郎 · ice)*
- `query R_z`: Lastly · 年度的 · Maximum · maximum · 专项行动 · ']][' ·  pioneer ·  meddling  *(init:  puro · ido ·  causing · Outline · 集體)*

**Top keys:**

-  casting"...and your point being? Just glimpsing⟪ over⟫ your link
-  tough to do, and no harmful changes is determined⟪.⟫ gyno
-  method is not practical, then follow the below steps⟪.⟫⏎⏎You
-  out of Norway was interested in distribution in North America⟪.⟫ In addition
-  city who you have to get approvals from.⏎⏎⟪Q⟫: So
-  however we haven’t begun to investigate that yet.⟪⏎⏎⟫“These tools
-  robian's free will to be restored does exist⟪.⟫ This could
- perate opinion took the sheen away from her work⟪.⟫ Surprising

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  that covers different market cycles.⏎ ⟦ •⟧  →   different market cycles.⏎ ⟪ •⟫ What  (0.98, h2)
- . I loved it. ⏎8⟦.⟧  →   loved it. ⏎8⟪.⟫ What  (0.83, h2)
-  have to get approvals from.⏎⏎Q⟦:⟧  →   get approvals from.⏎⏎Q⟪:⟫ So  (0.92, h2)
-  to be sold up being for weeks.⟦⏎⏎⟧  →   sold up being for weeks.⟪⏎⏎⟫A  (0.89, h2)
-  running vs. competing.⏎⏎Heath⟦:⟧  →  . competing.⏎⏎Heath⟪:⟫ It  (0.71, h2)
-  the companies direct costs would decrease significantly.⟦⏎⏎⟧  →   direct costs would decrease significantly.⟪⏎⏎⟫Overall  (0.94, h2)

#### L23 kv0 c123 (head h2) — work 0.012, rate 0.584 | cos(k, init)=0.23, cos(q, init)=0.14, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · 其他媒体 ·  relent · …the · (resultado ·  understandably  *(init: 彤 · 修法 · 参阅 · Bei ·  Bei)*
- `key S_z`: taking ·  helped ·  understandably ·  anderen ·  anden · 这些年来 · 了一般 · 前些  *(init: Bei · 的一位 · 出現在 · 调整为 ·  conforms)*
- `key R`: ).</ · ictured · apore · ).. · <strong · …). · \n                    \n · iguez  *(init: 和要求 · ovement · izations · ukai · epage)*
- `key R_z`: ).</ · >To · ).. · PKG · 并不容易 · )]. · >(). · }).  *(init: 规范的 · 達 ·  Shan · epage ·  late)*
- `query S`:   ·  " · “ · s · . · \n · ability ·  pornstar  *(init: 舖 · September ·  examinations ·  repris ·  Rapha)*
- `query S_z`:  though ·  although · though · much · since · and ·  much ·  since  *(init: 各項 · appeared · 印象中 · (figsize · 指导意见)*
- `query R`: ... · … · ``` ·  ... · ** · ...* ·  \n\n · ......  *(init: 大地 · τή ·  Uncomment · 一朝 · 繕)*
- `query R_z`: ... · \']"). · 就真的 · .. · 并不容易 · ...... · .KEY · ```  *(init: 大地 · 规范 · τή · 繕 · Expense)*

**Top keys:**

-  provide that their disagreement is identical to be of qualifying⟪ will⟫ review the
-  bring you blessings of the items is best for you⟪ although⟫ not necessarily
-  of multiple eggs but they won't be so mature⟪ where⟫ as later
-  mass you have the more calories your body needs even⟪ while⟫ searching.
- You can use PHP_Imap library too but⟪ if⟫ you have
- , having their software hacked or be given viruses,⟪ being⟫ 'kn
- , quite the opposite. It looked like smoke from⟪ around⟫ the room
- , step by step, how he did it,⟪ let⟫ me feel

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , those with memberships in associations, and⟦ those⟧  →   with memberships in associations, and⟪ those⟫ who  (0.87, h2)
-  starting in the same time frame, they⟦ were⟧  →   the same time frame, they⟪ were⟫ able  (0.99, h2)
-  The industry itself provides victims, as tourists⟦ are⟧  →   itself provides victims, as tourists⟪ are⟫ more  (0.93, h2)
-  as probably the most ideal choice where you⟦ can⟧  →   the most ideal choice where you⟪ can⟫ get  (0.98, h2)
-  their software hacked or be given viruses,⟦ being⟧  →   hacked or be given viruses,⟪ being⟫ '  (0.97, h2)
-  as a team of longer boats that go⟦ out⟧  →   team of longer boats that go⟪ out⟫ for  (0.98, h2)

#### L23 kv0 c74 (head h2) — work 0.009, rate 0.455 | cos(k, init)=0.45, cos(q, init)=0.51, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`:  r · _r ·  N ·  L ·  u ·  h · _o · 刘  *(init:  Rene ·  f · >f ·  B ·  F)*
- `key S_z`: \tr · /N · _r · /C · _l · .O · /S · /B  *(init: =F · =C · =M · =w · <f)*
- `key R`: ARY · ary · elsen · eter · ality · 童鞋 · 鼻孔 · ination  *(init: gie · INA ·        \n\n · chel · chner)*
- `key R_z`: ARY · ary · ination · 鼻孔 · .D · 童鞋 · sports · elsen  *(init: ,F · 展出 · _pow · .F · BA)*
- `query S`:   · “ ·  " · \n · . ·  “ · s · .edu  *(init:  Beno · paging · 圈内 · 费时 ·  Fiona)*
- `query S_z`:  rendering ·  Covenant · ulence · 与其 · ٍ · 运行时 ·  transformative · 后者  *(init: 奠定基础 · 决定性 ·  willing · 奠定了基础 ·  falling)*
- `query R`: 绿城 ·  other · 简直是 · oriously · verts ·  others · 售罄 · 走红  *(init:  f ·  F ·  C · leman · 蟑)*
- `query R_z`: 简直是 · 绿城 · 的情景 · 简直就是 · 走红 · 售罄 · URED · 的问题  *(init:  f · 的一件 ·  F · 是啊 · 酷炫)*

**Top keys:**

-  Singh, who instantly appeared embarrassed at the welcome.⟪ D⟫ressed in
-  considered to be the very lowest of the low.⟪ T⟫reated as
-  letting mismatched socks get in the way.⏎⏎⟪W⟫earing socks
-  children with the maximum-quality we and personal life.⟪ B⟫ brutus
-  about your sister in high school, btw.⏎⏎⟪D⟫eggjr
-  to operate from bases in the two countries.⏎⏎⟪V⟫enezuel
-  by section⏎⏎But Secretly We Thirst (⟪H⟫esse)
-  – in the field of neuro-science.⏎⏎⟪K⟫aleidos

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the maximum-quality we and personal life.⟦ B⟧  →  -quality we and personal life.⟪ B⟫ brut  (1.00, h2)
-  -- with two more planes organized by the⟦ U⟧  →   two more planes organized by the⟪ U⟫.N  (0.92, h2)
-  not have happened had the Durn Fool⟦ G⟧  →   happened had the Durn Fool⟪ G⟫ub  (0.94, h2)
-  maintaining a healthy weight, yet in the⟦ U⟧  →   healthy weight, yet in the⟪ U⟫.S  (0.93, h2)
-  network you should just be able to use⟦ R⟧  →   should just be able to use⟪ R⟫DP  (0.65, h2)
-  disease⏎Chronic Candida infection⏎⟦H⟧  →  Chronic Candida infection⏎⟪H⟫unting  (1.00, h2)

#### L23 kv0 c97 (head h2) — work 0.009, rate 0.423 | cos(k, init)=0.54, cos(q, init)=0.34, cos(k, q)=+0.66

**Lens reads (trained; init in parentheses):**

- `key S`: 王子 · \r\n\t\t\r\n ·  Nus ·  Vander ·  Pard ·         \r\n\r\n ·  Oss · Walker  *(init: iewicz · 克兰 · 麟 · icz · 寺院)*
- `key S_z`:  Vander · iddel ·  Nord · 王子 · (span ·  Zell ·  Dados · 才好  *(init: iewicz ·  costo · 起飞 · 克兰 · 寺院)*
- `key R`:  Jr · 等人的 · 等人 ·  Productions · enberg · chner ·  aka · ’S  *(init:  Jr · agger ·  jr · 璀 · agon)*
- `key R_z`: 教授 · 等人的 ·  Jr ·  Productions · 等人 · URRENT ·  Christian · ’in  *(init:  jr ·  Jr ·  Sr ·  SJ · agger)*
- `query S`:  pornstar · 刺猬 ·  Fernandes ·  Thrones · “ · 诸侯 · antz · halter  *(init: orro · orz · horn ·  Pony ·  pornstar)*
- `query S_z`:  Fernandes ·  Pron ·  functools · 快捷键 · ortes · 烷 ·  polys · 温室  *(init:  functools ·  Pony · orro · स्त · icz)*
- `query R`: ’s · 次的 · ’S · zag · loser · indsight · aved · &a  *(init: ’s · 's ·  Jr ·  myself · eries)*
- `query R_z`: ’s · loser · zag ·  orgy · mitter ·  overl · URRENT · _CM  *(init: ’s · comed ·  qui ·  Jr · 书信)*

**Top keys:**

- ⏎⏎As the production began with Mark Anthony (David⟪ Morris⟫sey)
-  Neurological Annual Meeting in Washing D.C, Tyler⟪ Ard⟫ and the
-  in the 1980’s. Hamilton⟪ Moses⟫ analyzed the
-  schools," for example, Warren (cited in⟪ Thompson⟫, Warren
- ” or “Environmental Studies.”⏎⏎Colonel Ross⟪ Erm⟫el,
-  venture funding⏎⏎A Q & A with founders David⟪ Brady⟫, Fitz
-  at John Jay College of Criminal Justice, and Mike⟪ Miller⟫ is program
- 's fielding issues, but few realize that Andre⟪ Eth⟫ier's

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- cited in Thompson, Warren, &⟦ Carter⟧  →   in Thompson, Warren, &⟪ Carter⟫,  (0.98, h2)
-  the production began with Mark Anthony (David⟦ Morris⟧  →   began with Mark Anthony (David⟪ Morris⟫sey  (1.00, h2)
-  Centice?⏎⏎David Brady⏎David⟦ Brady⟧  →  ?⏎⏎David Brady⏎David⟪ Brady⟫⏎  (0.72, h2)
- 004)⏎⏎by Ronald W⟦.⟧  →  4)⏎⏎by Ronald W⟪.⟫ Gl  (0.99, h2)
- improve this answer⏎⏎As vpeters⟦son⟧  →   this answer⏎⏎As vpeters⟪son⟫ mentioned  (0.97, h2)
- 016. (Miriam Al⟦ster⟧  →  6. (Miriam Al⟪ster⟫/  (0.98, h2)

### L23 kv1

#### L23 kv1 c39 (head h7) — work 0.012, rate 0.350 | cos(k, init)=0.53, cos(q, init)=0.32, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar ·  trot ·  creampie ·  MILF ·  salope ·  bbw · 搓 ·  gangbang  *(init:  trots ·  MVP ·  tint ·  RV ·  trot)*
- `key S_z`:  trot · 晋级 · 搓 · 篝火 · 絞 ·  bbw · 公投 ·  MILF  *(init:  trots ·  tame ·  MVP ·  tint ·  Tamp)*
- `key R`: Few · quel · iless · 要达到 · eltas · <think> · kein · ölf  *(init: 度的 · 氨酸 · heds · 然大 · 度高)*
- `key R_z`: addWidget ·  fulfil · quel ·  amalg · 要达到 · .characters · YGON · 相同  *(init: ITIVE · .Qual ·  honoring · .Required · =T)*
- `query S`:  pornstar ·  " ·   · ventus · . · theless · .edu · \n  *(init: \t\t\t\t\r\n ·         \r\n\r\n · ・・・・ · 其它的 · \t\r\n\t\r\n)*
- `query S_z`: -month ·  Months · -wise · 种类的 ·  unless ·  Unless ·  suicide ·  Morris  *(init: 工作者的 · 各個 ·  decreases ·  worden ·  Josef)*
- `query R`: 日是 · 其中有 · portion · )))), · ál · 其中 ·  upro · ivat  *(init:  Pa · raven · ])), ·  tranqu · 的呢)*
- `query R_z`: 日是 ·  conclusive ·  voy · ат ·  irrelevant · 표 · jni ·  cnt  *(init:  Pa ·  tranqu · raven · ])), ·  paginator)*

**Top keys:**

-  as pulsed-field gel electrophoresis (⟪PF⟫GE)
-  performance was given by the 180-strong⟪ Rip⟫on Ch
- Shop. He or she, with the agreement of⟪ CM⟫U legal
-  the “fair and respectful treatment of women in the⟪ IDF⟫ and the
-  thinking:⏎⏎What does Yes mean? For the⟪ SNP⟫, it
-  students will do. In fact, the well-known⟪ STAR⟫ study of
-  $2,000 incentive for participating in⟪ Coop⟫ the program
-  started singing Eye of the Tiger, Roar and⟪ Tw⟫isted Sister

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and resolving power of conventional methods such as⟦ pul⟧  →   power of conventional methods such as⟪ pul⟫sed  (1.00, h6)
-  Private property and private initiative are in fact⟦ guar⟧  →   and private initiative are in fact⟪ guar⟫ant  (1.00, h6)
-  The discovery of neutron stars sparked interest in⟦ grav⟧  →   of neutron stars sparked interest in⟪ grav⟫itation  (0.97, h6)
- 014.⏎⏎The recording is⟦ Rip⟧  →  4.⏎⏎The recording is⟪ Rip⟫on  (0.75, h6)
-  trying to analyze? Tick, compressed,⟦ bid⟧  →   analyze? Tick, compressed,⟪ bid⟫/  (0.98, h6)
-  least expensive however less kept up with.⟦ Rec⟧  →   however less kept up with.⟪ Rec⟫ollect  (0.98, h6)

#### L23 kv1 c41 (head h6) — work 0.010, rate 0.562 | cos(k, init)=0.19, cos(q, init)=0.17, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`: esome · …the ·         \r\n\r\n ·  things ·                     \r\n ·  were ·  das · “These  *(init:   · ability · tractive · 吸睛 · \n)*
- `key S_z`:  chose · esome · 很多东西 · 有些事 ·  reached · —even ·  seine · “These  *(init: living · 接过 · ivering · 吸睛 ·  Confidential)*
- `key R`:  either ·  the ·  a · soles · 've · /or · 了一跳 · …)  *(init: 这不仅 · 不仅 · 不仅能 · 届时 · ynt)*
- `key R_z`:  a ·  diss ·  either · …) ·  the ·  further · -query · soles  *(init: 这不仅 · 不仅是 · 不仅在 · 不仅 ·  Fak)*
- `query S`:   · \n · . ·  " · “ · s · .); · 盛的  *(init:   · ^) · \n · ruk · ritic)*
- `query S_z`: 给的 · .), · 知道 · 新的 ·   \n · ()), ·  though · .):  *(init: ritic · 追回 · ###### ·  injector · ivering)*
- `query R`:  ' ·  {@ ·  ` · coli ·  $ ·  either ·  " ·  $\\  *(init: 的就是 · 效 · imens · :\\\\ · itionally)*
- `query R_z`:  nice ·  new · 难的 ·  ' · coli ·  ` ·  $ · 他有  *(init: 証明 ·  seasonal ·  convoy · 效 · _sink)*

**Top keys:**

-  of Yes or No. A third question – something⟪ like⟫ ‘do
- ifying with and catering to their family needs. This⟪ means⟫ keeping their
-  synch all emails.⏎  3.⟪ Once⟫ synch
-  kids I used to love chocolate candies with my favorite⟪ being⟫ Cadbury
-  appear earlier in life and progress more rapidly. People⟪ with⟫ MPS III
-  the two items back to my office, to do⟪ some⟫ construction.
-  creates jobs, and the kind that could be defined⟪ as⟫ '
-  approvals from.⏎⏎Q: So where do you⟪ see⟫ growth happening

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  want rid. This is Rome so instead⟦ of⟧  →  . This is Rome so instead⟪ of⟫ a  (0.97, h6)
-  and catering to their family needs. This⟦ means⟧  →   to their family needs. This⟪ means⟫ keeping  (0.99, h6)
-  Salgar air base will be capable of⟦ receiving⟧  →   air base will be capable of⟪ receiving⟫ more  (0.97, h6)
- , and the kind that could be defined⟦ as⟧  →   the kind that could be defined⟪ as⟫   (0.96, h6)
-  national currency.⏎⏎Alex Salmond argues⟦ that⟧  →  .⏎⏎Alex Salmond argues⟪ that⟫ a  (0.93, h6)
-  without my knowledge. I was also told⟦ that⟧  →   knowledge. I was also told⟪ that⟫ the  (0.59, h6)

#### L23 kv1 c48 (head h6) — work 0.009, rate 0.467 | cos(k, init)=0.33, cos(q, init)=0.52, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`: . ·   · \n · 1 ·  " · \n\n · : · "  *(init: IoT · 迁徙 · gut · . · osomal)*
- `key S_z`: . · here · ). · ender · ()). · "). · )" · .")  *(init: gut · Gesture · osomal · IoT ·  gesture)*
- `key R`: \n\n ·  This · €. ·  Also · itare · vertis ·  Their · 々  *(init: enuous · 然 · ishly · ibly · 也罢)*
- `key R_z`:  popped ·  Wed ·  This · [child · \n\n · _degree ·  There ·  Giov  *(init: '][ ·  Under ·  But · enuous · ][)*
- `query S`:   · \n ·  " · . · atics ·  pornstar · aray · s  *(init: IoT · 白头 ·  pornstar · ulum ·  )*
- `query S_z`: erer ·  Addresses · 管理器 · ocks · 云服务器 · Counts · anker · ahlung  *(init: IoT · 武将 · gut · igrants · ultan)*
- `query R`: \n\n · laut · 辈 ·  — · kada · kut ·  – · 括号  *(init: \n\n ·   \n ·   \n\n · 谈起 · setter)*
- `query R_z`: laut · \tobject · kut · USED ·  FAR · \n\n · 括号 · 寄语  *(init: 谈起 · \n\n · efd · 賽季 · heiros)*

**Top keys:**

-  showing the ‘inner beauty’ of the human mind⟪.⟫⏎⏎Yet
-  yet another wake up call to do something about it⟪.⟫⏎⏎We
-  not worth it, simply to make a better cocktail⟪.⟫⏎⏎C
-  immersive theatre and the rallies that have dominated modern politics⟪.⟫⏎⏎I
-  their children are robbing others of their hard work⟪.⟫⏎⏎We
-  low, your ads might not be served at all⟪.⟫⏎⏎So
-  actually remain in school and finish a high school degree⟪.⟫ Certainly "
-  that you simply can't find in any other place⟪.⟫⏎⏎Following

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  overall human liberation and racial and social justice⟦.⟧  →   liberation and racial and social justice⟪.⟫⏎⏎  (0.29, h6)
-  way out of low-paying part-time jobs⟦.⟧  →   of low-paying part-time jobs⟪.⟫ While  (0.79, h6)
-  Pound has any responsibility to pay its share⟦.⟧  →   any responsibility to pay its share⟪.⟫⏎⏎  (0.64, h6)
- , or other electronic or machinery related weaknesses⟦.⟧  →   other electronic or machinery related weaknesses⟪.⟫⏎⏎  (0.69, h6)
-  in school and finish a high school degree⟦.⟧  →   and finish a high school degree⟪.⟫ Certainly  (0.63, h6)
-  is struggling to convince himself most of all⟦.⟧  →   to convince himself most of all⟪.⟫⏎⏎  (0.40, h6)

#### L23 kv1 c253 (head h4) — work 0.009, rate 0.471 | cos(k, init)=-0.02, cos(q, init)=-0.14, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  ================================================= · &apos · TODO · ，《 · ✨ ·  😀 ·  Ã ·  ':  *(init: ters · isters · IAL · ial · IOS)*
- `key S_z`: &apos ·  ================================================= · analys · 怎麽 · _colour · _FINAL · 的依据 ·  ------------------------------------------------  *(init: mates · ters · lems · proof · mys)*
- `key R`: ٰ · itie · 注意的是 · ization · inition · ン · 往来 · stel  *(init: others · overs · iders · resent · 麵)*
- `key R_z`: ン · itie · -linux · /@ · fram · 化合物的 · 往来 · stel  *(init:  problem · 麵 ·  rst ·  stim · 部分是)*
- `query S`:  pornstar ·   ·  " · ventus · .edu · \n · ^) · s  *(init: \r\n\t\t\r\n ·         \r\n\r\n ·                     \r\n · \t\t\t\t\r\n ·         \n        \n        \n)*
- `query S_z`: 其他的 · 自己 ·  basically · 自己的 ·  feud · 或者其他 · 其他地方 · 意思  *(init: IMITER · 具有重要意义 · 顺利地 · 通过电话 · 通信技术)*
- `query R`: \\ · unday · 您可能 ·  ". · . ·  sophistic · oger · +"]  *(init:  → · ：** ·  ** · __: · ，《)*
- `query R_z`:  ". ·  Initiative · ". · 应该 · 构架 · \\ · 眺望 · ('>  *(init:  → · ：** · __: ·  ⇒ · utte)*

**Top keys:**

-  looking like someone was torturing him slowly - which⟪ might⟫ just have
- , give me scraps of wood to play with.⟪ Though⟫ he wasn
-  this fate, the Caesar salad, hollandaise,⟪ may⟫onnaise
-  these will impart the most common transformation and you will⟪ utilise⟫ the brighter
-  type of toxin designed to induce bloodlust and insanity⟪ amongst⟫ men.
- 'm saying 'Yes' to the constitution."⏎⏎⟪Though⟫ international aid
-  high school letter is branded "GAA", as⟪ though⟫ it didn
-  Perceptual Fluency in Geometry Achievement). It⟪ might⟫ be similar

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  impart the most common transformation and you will⟦ utilise⟧  →   most common transformation and you will⟪ utilise⟫ the  (0.98, h6)
-  someone was torturing him slowly - which⟦ might⟧  →   torturing him slowly - which⟪ might⟫ just  (0.99, h6)
-  to be utilized and that would make it⟦ significantly⟧  →   utilized and that would make it⟪ significantly⟫ simpler  (0.99, h6)
-  me scraps of wood to play with.⟦ Though⟧  →   of wood to play with.⟪ Though⟫ he  (0.98, h6)
-  the monsoon or Winter and I drink⟦ several⟧  →  soon or Winter and I drink⟪ several⟫ cups  (0.99, h6)
-  to dissipate or fill the room,⟦ quite⟧  →  ate or fill the room,⟪ quite⟫ the  (0.96, h6)

