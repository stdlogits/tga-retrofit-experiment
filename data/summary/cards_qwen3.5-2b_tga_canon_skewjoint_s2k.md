# Stage 4 Unit Cards: Qwen/Qwen3.5-2B — `tga_canon_skewjoint_s2k`

Frozen pre-norm SiLU DGA (NoPE), 64 held-out DCLM docs. Each featured unit shows its S-lens & R-lens weight reads (trained vs. ICA init, with cosines in the residual metric), its top key firings `⟪ ⟫`, and its top attention events `⟦query⟧ → ⟪key⟫`.

## Per-layer population summary (student forward pass)

| layer | firing rate (z > b) | key PR | work PR |
|---|---:|---:|---:|
| L3 | 0.517 | 30.9 | 46.6 |
| L7 | 0.494 | 31.2 | 45.8 |
| L11 | 0.495 | 34.6 | 51.4 |
| L15 | 0.500 | 32.1 | 51.9 |
| L19 | 0.495 | 32.3 | 50.4 |
| L23 | 0.504 | 31.0 | 45.9 |

## Featured units (top by work share per KV head)

### L3 kv0

#### L3 kv0 c148 (head h3) — work 0.020, rate 0.432 | cos(k, init)=0.17, cos(q, init)=-0.14, cos(k, q)=-0.73

**Lens reads (trained; init in parentheses):**

- `key S`:   ·  ( · ( · 6 · 3 · 5 · 0 · 8  *(init:   · \n\n · \n · - · _)*
- `key S_z`: して · об ·  ( · 同行 · 走到 · *( ·  * · _Content  *(init: _extract · 喘息 · 未知 · _ · \\)*
- `key R`: ？ · ‑ · ?\\ · 自然 · teste ·  \\" · \\" · ！  *(init:  rece · ientes · ocs · 百倍 · 其身)*
- `key R_z`: ・ · ernote · 私募 · \t\r\n · 十方 · 鬼王 · 四川 · _parm  *(init:  rece · \tRE · _Reg · \tk ·  Mit)*
- `query S`: amaha ·  POLITICO · :The ·  “[ · ’T ·  Www · 有下列情形之一的 ·  ohio  *(init: 等特殊 · ulich · 性等 · _pat · """.)*
- `query S_z`: amacare · 'We ·  viagra · :The · ="\'+ ·  ohio ·  Www ·  levitra  *(init: _pat · 等特殊 · """. · \t\t   ·  Media)*
- `query R`:  over · atively · fully ·  that · 论坛上 · 气和 · ‘s · xp  *(init: ugin · scri · ия · outube · ".")*
- `query R_z`:  over · 论坛上 · Compet · xp · xE · Xem ·  ケ ·  Aspen  *(init: \t\t        · \t\t     · \t\t   ·  ATT · \t\t\t  )*

**Top keys:**

- It seems simple enough. Should Scotland be an independent⟪ country⟫? Yes
-  than many others⏎⏎Severely Obese Male⟪⏎⏎⏎⟫The USA
-  data(All subfolders) from one imap server⟪ to⟫ another ,
- ⏎⏎Referendum likely to solidify junta's power⟪,⟫ as more
-  Windows Server 2003 on my network⟪.⟫ But what
- ⏎⏎Why Indian Idol 4 is such a compelling⟪ show⟫⏎⏎Let
- ⏎⏎Twenty-Nine Medical Causes of “Schizophren⟪ia⟫”⏎⏎
-  be an occupation of the past, of quaint island⟪ towns⟫ disconnected from

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , depression, and delusions of grand⟦eur⟧  →   Medical Causes of “Schizophren⟪ia⟫”  (0.12, h2)
-  Martell Brothers Studios⏎Martell Brothers⟦ Studios⟧  →  ell TV", a free mobile⟪ application⟫ to  (0.19, h0)
- . The explanation I came with is that⟦ I⟧  →   did not have enough faith in⟪ me⟫ to  (0.10, h0)
-  Words - Nigel Volokh Nappe⟦ Number⟧  →  Formatting cover⟪ letter⟫ y  (0.18, h2)
-  paint to stop dribbles during stormy⟦ climate⟧  →  ⏎⏎At the point when your⟪ rooftop⟫ is  (0.09, h1)
-  first base.⏎⏎That being said,⟦ James⟧  →   straight losses to Milwaukee, the⟪ Dodgers⟫ are  (0.08, h1)

#### L3 kv0 c12 (head h3) — work 0.019, rate 0.617 | cos(k, init)=0.14, cos(q, init)=0.06, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`: amaha · :The · …the · ?... ·  Www ·  POLITICO · maxcdn ·  Raqqa  *(init:  submissions ·  pallet ·  portion ·  pate · osl)*
- `key S_z`: ?... ·  Www · :The · 网络技术有限公司 ·  Raqqa · maxcdn ·  ---------------------------------------------------------------------------- ·  washington  *(init:  submissions ·  Submission · .visual ·  skate · 为客户提供)*
- `key R`: ‘s · ché · xp · four ·  fours ·  over · 气和 ·  previously  *(init:  Reinh · unny · 以上是 · 子里 ·  compliance)*
- `key R_z`: ‘s · Compet · Four ·  carrot ·  Moore ·  Eddie ·  Carolyn · 于今年  *(init:  compliance ·  Compliance ·  documenting ·  praising · unny)*
- `query S`: .gov ·  famous ·  Wars · apyrus · 本站 · 过头 ·  Thrones · ablish  *(init: 规定 · enen · 规定的 · 比例 · 取了)*
- `query S_z`: apyrus ·  famous · ecoin · Who · :Get ·  famed ·  legendary ·  marriage  *(init: 规定 · 坐标系 · 取了 · enen · 折算)*
- `query R`:  nemlig · -sized ·  things ·  rather ·  who · -shaped ·  famous ·  whether  *(init: itre · -has ·  proportion · 是否能够 · ither)*
- `query R_z`:  famous · _FR ·  coff · .questions · -shaped · _notification ·  things ·  nemlig  *(init: -has · 是否能够 ·  collaborating · 自拍 · 统计分析)*

**Top keys:**

-  doesn’t trust him to hold power wisely. Wh⟪ish⟫aw signs
-  = {http://www.jhpr.ir/article⟪_⟫
-  can call a steaming bowl of soup and butter⟪ed⟫ toasted bread
- monoamine oxidase)⏎Dementia paraly⟪tica⟫: This
-  motivation of the girls is immense.”⏎⏎Lior⟪a⟫ Minka
- en away from her work. Surprising how a⟪ learned⟫ woman like
- ; maybe that’s the lower-bound threshold. Jill⟪ Stein⟫ and Evan
-  a broader audience.⏎⏎“We’re interested in seeing⟪ if⟫ these advanced

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- http://www.jhpr.ir/article⟦_⟧  →  www.jhpr.ir/article⟪_⟫  (0.40, h3)
-  how easy your landing page is to navigate⟦,⟧  →  , it's a measure of⟪ how⟫ easy  (0.18, h3)
- . Then there’s the little matter of⟦ the⟧  →  . Then there’s the little⟪ matter⟫ of  (0.43, h3)
-  did do something stupid. I thought it⟦ was⟧  →   did do something stupid. I⟪ thought⟫ it  (0.81, h3)
-  has no business playing. Signing him to⟦ be⟧  →   he has no business playing.⟪ Signing⟫ him  (0.48, h3)
-  she gets Brutus (Ben Whish⟦aw⟧  →   gets Brutus (Ben Wh⟪ish⟫aw  (0.51, h0)

#### L3 kv0 c243 (head h3) — work 0.016, rate 0.579 | cos(k, init)=0.11, cos(q, init)=0.18, cos(k, q)=+0.50

**Lens reads (trained; init in parentheses):**

- `key S`: :The ·  Www · …the · ('<? · :NO · 版下载 · /AFP · “When  *(init:  additionally · 下列 ·  myfile · 侵犯您的 · 未取得)*
- `key S_z`: ('<? · ('> · (END · 讀書 · “One · (TABLE · .ALIGN · ampie  *(init: Amazing ·  Completed ·  additionally · .EMPTY · 下列)*
- `key R`: 气和 · ‘s ·  garner ·  thats ·  everytime · atively ·  gladly · 之处在于  *(init: halter · __, · boden · 瘸 · elik)*
- `key R_z`: (work · .segment ·  agosto · (Cell · (scene · (reply · (Current · _over  *(init:  Circuit ·  Predictor ·  clf ·  Usa · 历史记录)*
- `query S`: :// · .gov · .exports · estring ·  ::= · webkit · pedia · FLAGS  *(init: 丝 · irim · 具体 · 实际的 · 胜利的)*
- `query S_z`: estring · movie · webkit · -caption · ((_ · (([ · Except · :Get  *(init: 丝 · (of · Connections · 胜利的 · Fil)*
- `query R`:  that ·  just ·  of ·  without · 际 ·  in ·  perhaps ·  you  *(init:  or · (es · 或用 · 你现在 · 辉煌的)*
- `query R_z`: 的体验 ·  without ·  just · 碳纤维 · JPEG ·  is ·  sais ·  you  *(init:  koris ·  puedo · 辉煌的 · _X · 的用户)*

**Top keys:**

- . I loved it. ⏎8. What⟪ book⟫ character do
-  sysadmins about a VPN connection.⏎⏎share¦⟪im⟫prove this
- oma de Gramenet.⏎⏎Santa Coloma de⟪ Gram⟫enet⏎⏎
-  good distinction: running vs. competing.⏎⏎He⟪ath⟫: It
-  and female soldiers.”⏎⏎Rabbi Eli Sad⟪an⟫
-  be sold up being for weeks.⏎⏎A couple⟪ of⟫ beginner exercises
-  doesn’t trust him to hold power wisely. Wh⟪ish⟫aw signs
-  brain.⏎⏎PIC BY TYLER ARD/C⟪AT⟫ERS NEWS

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎“This really makes me, and others⟦,⟧  →  ⏎⏎“This really makes me,⟪ and⟫ others  (0.46, h3)
- .⏎As for misogyny, well⟦ it⟧  →  ⏎As for misogyny,⟪ well⟫ it  (0.43, h3)
- ⏎  • Your ad relevance. Ad⟦ relevance⟧  →    • Your ad relevance.⟪ Ad⟫ relevance  (0.52, h0)
- ⏎Dialysis therapy⏎Serotonin⟦ imbalance⟧  →  actin excess⏎Dial⟪ysis⟫ therapy  (0.26, h0)
- That smoke column. What was that?⟦ It⟧  →   smoke column. What was that⟪?⟫ It  (0.43, h3)
- .⏎⏎When he hugged you, it⟦ was⟧  →   holding hands during grace.⏎⏎⟪When⟫ he  (0.57, h3)

#### L3 kv0 c2 (head h0) — work 0.015, rate 0.544 | cos(k, init)=0.33, cos(q, init)=0.15, cos(k, q)=+0.62

**Lens reads (trained; init in parentheses):**

- `key S`: ('<? · 版下载 · ("<? · :NO · (END · (WebDriver · 'https · /AFP  *(init: 门下 · ún ·  Perspectives · Infinity · 該如何)*
- `key S_z`: ('<? · ("<? · (END · (WebDriver · (TABLE · 版下载 · .opendaylight · 辦事  *(init: 门下 · Alternative · Experts · 該如何 · Methods)*
- `key R`: cono · ths · 空隙 · fully · 将它们 · ately · 气和 · 溫和  *(init: eras ·  housing · 有以下 · 之间的距离 ·  discontent)*
- `key R_z`: (exc · .segment · (work · 空隙 · _over ·  Sabine · 的热 · Exc  *(init:  housing ·  discontent · _active ·  lament ·  prostitutes)*
- `query S`: amaha · allahu ·  POLITICO ·  enim · "use · "https ·  Www ·  “[  *(init: 最合适 · 把这些 ·  membership · 统一的 ·  memberships)*
- `query S_z`: ="\'+ ·  POLITICO · :Get ·  Www · allahu · "use · :The · 'https  *(init: 最合适 ·  membership · membership ·  memberships · 市场上)*
- `query R`: 论坛上 ·  fours ·  that · 洼 · feld · zep · xes ·  without  *(init:  aside · 大厦 ·  whenever · 下列 ·  seasons)*
- `query R_z`: 论坛上 ·  Rated ·  Hutch · _connect · 不在于 · 洼 ·  Forty · .What  *(init:  Trans · _cost ·  Lao · ='% ·  seasons)*

**Top keys:**

- 42⏎never heard of the term "back⟪ casting⟫"...and
- :⏎⏎What should have I done to have the⟪ readers⟫ trust me
- ly We Thirst (Hesse) opens the⟪ work⟫ with a
-  do!⏎⏎Somebody please tell me where my⟪ baby⟫ went?
-  professional associations.}, keywords = {Nursing⟪,private⟫ hospital,
-  hold power wisely. Whishaw signs in this⟪ production⟫, his
- act the established bureaucratic and ideological state.⏎⏎Div⟪ination⟫ of Temp
-  Description⏎Project A collection of datasets with a principal⟪ investigator⟫ and a

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .⏎⏎More than two dozen stellar black⟦ holes⟧  →  ⏎⏎More than two dozen stellar⟪ black⟫ holes  (0.30, h0)
-  has no business playing. Signing him to⟦ be⟧  →   he has no business playing.⟪ Signing⟫ him  (0.48, h3)
-  transfer more powers from Westminster to the Scottish⟦ parliament⟧  →   more powers from Westminster to the⟪ Scottish⟫ parliament  (0.39, h0)
-  a nutritionist, either by phone or⟦ in⟧  →   with a nutritionist, either⟪ by⟫ phone  (0.25, h0)
-  shrug your shoulders and fill it more⟦ often⟧  →   car leaked, would you shr⟪ug⟫ your  (0.35, h0)
-  in research to get massive with cellulite⟦ are⟧  →  .⏎⏎A couple of beginner⟪ exercises⟫ for  (0.35, h0)

### L3 kv1

#### L3 kv1 c136 (head h6) — work 0.025, rate 0.625 | cos(k, init)=0.37, cos(q, init)=0.29, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`: amaha · :The · /AFP ·  washington · 'https · maxcdn · ?... ·  Raqqa  *(init:  raped ·  CORPOR · 另外一种 ·  vaccin · Forgot)*
- `key S_z`:  washington · (WebDriver · ="\'+ · 网络技术有限公司 · (TABLE · 聖經 · 'name ·  chicago  *(init:  raped · Forgot ·  vaccin ·  marry ·  doctor)*
- `key R`:  thats · 气和 · ‘s · Compet ·  flo · fully · atively ·  over  *(init: angel · 一定的 · 的道 ·  MPS · 背上)*
- `key R_z`: Compet ·  thats · Ком · (work · (scene ·  Compet · Four ·  flo  *(init:  MPS · ,'' · 的道 · 的程序 · (Program)*
- `query S`: 过头 ·  pornstar ·   ·  Thrones · \n · .gov · s ·  "  *(init: ethe · lest ·  matter · 一个国家 · 本法)*
- `query S_z`:  Thrones · 过头 · 文帝 · ivirus · ichick ·  Beatles · infeld · .imread  *(init: ethe · 一个国家 ·  Tatto ·  hath ·  matter)*
- `query R`: 而未 ·  \n\n · ornos · bos ·  that · ones ·  versus · 如何将  *(init: 很多 · \n\n · enko · 直接向 ·   \n\n)*
- `query R_z`: ornos · 可以将 · hpp · _fsm · 而未 ·  Connect ·  llamada ·  Mesa  *(init:  Many ·  Representation · 很多 · Many · Representation)*

**Top keys:**

-  the motivation of the girls is immense.”⏎⏎L⟪ior⟫a M
-  first base.⏎⏎That being said, James L⟪oney⟫ is
- , and Other Words - Nigel Volokh Nap⟪pe⟫ Number:
-  lower-bound threshold. Jill Stein and Evan McMull⟪in⟫ raised less
-  gas tank on your car leaked, would you shr⟪ug⟫ your shoulders
-  harmful changes is determined. gyno nipples fat inverted⟪ Ag⟫gravated
-  in the Milky Way, all of them part of⟪ binary⟫ systems in
-  your sister in high school, btw.⏎⏎D⟪egg⟫jr said

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  isn't, the team isn't,⟦ and⟧  →   Authority actually is a government entity⟪,⟫ but  (0.28, h6)
-  what is keeps you there on the wire⟦,⟧  →   In this analogy, activity is⟪ what⟫ is  (0.28, h6)
-  be more athletically-inclined⟦ than⟧  →  's ageing hippies must be⟪ more⟫ ath  (0.29, h6)
-  leaked, would you shrug your shoulders⟦ and⟧  →   car leaked, would you shr⟪ug⟫ your  (0.67, h6)
- . Instead of asking themselves "what happened⟦",⟧  →   all but successful. Instead of⟪ asking⟫ themselves  (0.48, h6)
-  a visible star. A handful of stellar⟦ black⟧  →  , all of them part of⟪ binary⟫ systems  (0.17, h6)

#### L3 kv1 c154 (head h7) — work 0.013, rate 0.523 | cos(k, init)=0.08, cos(q, init)=0.20, cos(k, q)=-0.18

**Lens reads (trained; init in parentheses):**

- `key S`:   · \n · . ·  " · “ · 1 · 2 · "  *(init: Whilst ·  whom ·  Whilst · 两者 · wh)*
- `key S_z`: .“ · )^ · 't ·  "^ · """ ·  About ·  about · _modules  *(init: Whilst ·  Shopify · 企业与 ·  Whilst · 两者)*
- `key R`:  kinds · ,** · tered · ponder · thin ·  then · hom · then  *(init:  Whilst · abouts · Whilst · ish · 抑)*
- `key R_z`: 錢 · thin ·  Counter ·  Fou · tok · [counter · (samples ·  experimenting  *(init:  Whilst · Whilst ·  competitors · _metric · 抗日战争)*
- `query S`:   ·  " · s · \n ·  ( · “ · . · 藏  *(init: wh ·  whom · WH · oho · WER)*
- `query S_z`: 独自 · 小花 · 常在 · 自己 · 留在 · ished · 多在 ·  Diag  *(init: WH · wh · how · Who · HOW)*
- `query R`: . · 其他地区 · ‑ ·  (*. ·  ( ·  vs · , ·  versus  *(init: how ·  whom · wh · soever · upon)*
- `query R_z`: . · 发展的 · 其他地区 · 走向 · iParam ·  vs · (D · /tests  *(init: how · (where · wh · 竞争对手 ·  Teeth)*

**Top keys:**

-  thereby avoiding fruitless investigative efforts (1). However⟪,⟫ whether the
-  and I don't know how to handle it.⟪ I⟫ don't
-  willingly given up their sense of independence and initiative.⟪ The⟫ bureaucrac
- ian's free will to be restored does exist.⟪ This⟫ could be
- laved’ by their leader and want rid.⟪ This⟫ is Rome
-  the order they appear, from left to right.⟪ This⟫ means that
-  even at pastoral or “artisanal” scales.⟪ It⟫ acknowledges
-  the largest collection of heat mortality figures to date.⟪ The⟫ researchers sourced

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  at £3.50 less so⟦)⟧  →   even an option to buy merchandise⟪ (⟫the  (0.82, h6)
- leted feed made with unsustainable ingredients, such⟦ as⟧  →   made with unsustainable ingredients, such⟪ as⟫ GMO  (0.70, h7)
-  it as IMAP too.⏎ ⟦ ⟧  →   emails.⏎  3⟪.⟫ Once  (0.36, h5)
-  prone to experiencing extreme weather events, such⟦ as⟧  →   experiencing extreme weather events, such⟪ as⟫ heat  (0.69, h7)
- 's disease⏎Chronic Candida infection⟦⏎⟧  →  ⏎Dementia paralytica⟪⏎⟫Por  (0.13, h7)
-  belly-button (umbilical hernia⟦)⟧  →  aly), a slightly enlarged liver⟪ (⟫m  (0.48, h6)

#### L3 kv1 c220 (head h6) — work 0.012, rate 0.420 | cos(k, init)=0.41, cos(q, init)=-0.09, cos(k, q)=-0.76

**Lens reads (trained; init in parentheses):**

- `key S`:   ·  ( · ( · 6 · 0 · （ · ** · 7  *(init: ble · 立场 ·   · ### · 隔绝)*
- `key S_z`: \t\t\t\t  · 以便 · _Content · 我心里 · \ttask · 我等 · \tinfo · して  *(init: ble · 高度重视 · 立场 · 阅历 · 同时也是)*
- `key R`: ?\\ · ？ · 命 · \\'\\ · \\" · 投手 · 大好 · 老夫  *(init: \t · 安心 · adays · て · 階)*
- `key R_z`: 心想事成 · \t\r\n · _CMD · 十方 · 投手 · 大好 · 吉祥 · 老夫  *(init:         \n · 安稳 · 階 · \t\t\t\t\t   · rsp)*
- `query S`: amaha · ’T ·  “[ · 'https ·  POLITICO ·  Www · "https · 路交叉口  *(init: 另行通知 · 等着你 · 尊重 · 置身于 · 看待)*
- `query S_z`: 'https ·  Www · amaha ·  viagra · “In · amacare ·  ohio · ="\'+  *(init: 的看法 · 等着你 · 党工委 · 隐藏在 · 置身于)*
- `query R`: ‘s · atively ·  perhaps ·  quite · 气和 ·  Perhaps · 论坛上 ·  over  *(init: ¦" ·  _¦ · ::- · \\r ·  cens)*
- `query R_z`:  over · Xem · 论坛上 · Four ·  Perhaps · xp · Compet ·  Moore  *(init: \tdebug ·  _¦ · 探望 · <<"\\ · Dict)*

**Top keys:**

-  of November 1st 2015⟪.⟫⏎⏎All
-  were once normal mobians who had been subjected to⟪ the⟫ roboticization
-  Windows Server 2003 on my network⟪.⟫ But what
- 2,000 to take military training course⟪⏎⏎⟫With the
- FI 211 Oct / Nov 2⟪0⟫09
- yspyt Formation of the northern Siberian Platform⟪.⟫ The age
- 3 timeframes to roughly gauge bias of market now⟪.⟫ Similarly,
-  location for Guillermo’s Furniture Store to thrive due to⟪ the⟫ abundant supply

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  range continues to decline.⏎⏎Raf⟦ael⟧  →  What's wrong with the⟪ Dodgers⟫?  (0.25, h6)
- a Minka, the head of the⟦ religious⟧  →   Ari Gross is The Times of⟪ Israel⟫'s  (0.43, h6)
- ⏎⏎Mucopolysaccharid⟦osis⟧  →  ucopolysaccharid⟪osis⟫ type  (0.63, h7)
- 7-101}, year =⟦ {⟧  →  101}, year =⟪ {⟫2  (0.42, h7)
-  star Empty star⏎1.2 out⟦ of⟧  →   star⏎1.2 out⟪ of⟫   (0.87, h7)
-  spends a lot of money on health care⟦,⟧  →  USA spends more on health care⟪,⟫ yet  (0.61, h7)

#### L3 kv1 c217 (head h7) — work 0.008, rate 0.421 | cos(k, init)=0.38, cos(q, init)=0.46, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`: ACH · acao · . · acht · :". · osal · ados ·  [].  *(init:         \n        \n        \n · \r\n\t\t\r\n ·         \n    \n ·         \r\n\r\n · …the)*
- `key S_z`: acao · ACH ·  []. · wav · !!. · ados · áo · OAD  *(init: 而这 ·  Achilles · 所以她 ·  Venezuel ·                                                                           )*
- `key R`:  They · 称之为 · very ·  :-) ·  Their ·  ;-) · 建成 · =?  *(init: а · ..\\ ·  promen · 但是她 · !).)*
- `key R_z`:  nicknamed · ][" ·  They · σ · wav · src · ][' · 光源  *(init: а ·  loser · :result ·  Nick ·  coro)*
- `query S`:   · \n · 1 · . · 2 · “ · ouch · -  *(init: ECH · chau ·  Geh · esh · uling)*
- `query S_z`: anch · uch · OUNCE · achel · ong ·  some · .target ·  ones  *(init: chau ·  Geh · ECH ·  SHE · uling)*
- `query R`: 地进行 · 发扬 · ...\\ · べき · 暴风 · 不落 · 人士 · anch  *(init: uality · 浦路 · hod · rish · ping)*
- `query R_z`: 暴风 · 不落 · 发扬 · 电子设备 · バル · 地进行 · 实践 ·  Reservation  *(init: OURCE ·  The · ¯ · а · ividade)*

**Top keys:**

-  immersive theatre and the rallies that have dominated modern politics⟪.⟫⏎⏎I
-  favorite videos, then share those videos with their friends⟪.⟫⏎⏎"It
-  their 40s or 50s⟪.⟫⏎Increased
-  a cavity filled with with glue and sawdust⟪.⟫ It’s
-  that someone has tried to bring it to the tabletop⟪.⟫ Who knew
- , although they don’t have the most efficient one⟪.⟫ Additionally,
-  or peeling soaked wet textile items off said skin⟪.⟫⏎⏎I
-  your body into thinking its low on oestrogen⟪.⟫ Your body

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  effortlessly done without any snow and downpour⟦.⟧  →   exquisite rooftop out of reasonable materials⟪.⟫ There  (0.10, h7)
-  Casey Blake, whose range continues to decline⟦.⟧  →   metrics used for analyzing fielding⟪.⟫ Conversely  (0.13, h7)
-  against the $75 charge was valid⟦.⟧  →  5 chargers were unjustified⟪.⟫ Representative  (0.18, h7)
-  back out a few times for each hole⟦.⟧  →   bolts by flipping the frame over⟪.⟫⏎⏎  (0.12, h7)
-  that culture in a stable and constant state⟦.⟧  →   explained by the functions it performed⟪.⟫ The  (0.18, h7)
-  wishing to avoid problems or a return trip⟦.⟧  →   sometimes careless—while on vacation⟪.⟫ Finally  (0.16, h7)

### L7 kv0

#### L7 kv0 c157 (head h0) — work 0.015, rate 0.513 | cos(k, init)=0.24, cos(q, init)=0.38, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n · …the · (resultado · ('<? · 版下载 · =<? ·  relent  *(init: 勺 ·  trivia ·  roundup ·  Cerc ·  NCAA)*
- `key S_z`: 而這 · “When · 并且还 · 也是很 · (resultado · 給她 ·  donner ·  deze  *(init:  NCAA ·  trivia · (char · 釣 ·  Xunit)*
- `key R`: \n                \n · "]: · \n      \n · \n            \n · \n   \n · \n  \n · (records · \n                    \n  *(init: acci ·  deadlines · accia · 容量的 · 以内)*
- `key R_z`: (records · (pkt · "]: · (author · \n                \n · 在网上 · \n   \n · (audio  *(init:  Accent ·  deadlines · ologists · dead · accia)*
- `query S`:  pornstar ·  creampie · ventus ·  Blowjob ·  handjob · orgetown ·  backpage · .gov  *(init: .edu · :// · “ ·  pornstar · .gov)*
- `query S_z`:  Pornhub · zbollah · orgetown ·  backpage · 单位和个人 · 三个代表 ·  pornstar · anford  *(init: :// · .edu · ctest · .gov · caption)*
- `query R`:  that ·  should ·  Forty ·  each · yas ·  ought ·  and ·  shouldn  *(init: eiros · 难题 ·  Puzz · 乱的 · acci)*
- `query R_z`:  Forty ·  that ·  should ·  Salud · 就应该 ·  Fifty · 乓 · 锰  *(init: eiros ·  Puzz · 难题 · 请你 · 请将)*

**Top keys:**

-  frequency.⏎⏎share¦improve this answer⏎⟪Back⟫testing and
- , as the scientists wrote in the study.⏎⏎⟪Equ⟫ipped with
-  the values of religious male and female soldiers.”⏎⏎⟪R⟫abbi
-  because you have hundreds of email accounts and going with⟪ the⟫ above mentioned
-  to actually compete.⏎⏎Mike: Right, that⟪’s⟫ a really
-  and ordinances. In St. Louis, you go⟪ a⟫ mile and
- n't be any different. ⏎⏎We hear⟪ a⟫ lot of
- Ice cream cone cupcakes were a huge hit!⏎⏎⟪Had⟫ley had

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Professional Values in Nursing and the Factors Which⟦ A⟧  →  ⟪@⟫article  (0.56, h1)
-  sample⏎⏎The general process for creating a⟦ sample⟧  →  ⟪Sample⟫ Selector  (0.64, h1)
- 19-21, 2⟦0⟧  →  ⟪2⟫0  (0.61, h1)
- ⏎⏎Mike: Right, that’s a⟦ really⟧  →  : Right, that’s a⟪ really⟫ good  (0.50, h0)
-  he who taught me to enjoy marm⟦al⟧  →  ⟪Wednesday⟫,  (0.42, h3)
- Any system that huge has to have some⟦ manner⟧  →  ⟪Why⟫ Your  (0.47, h1)

#### L7 kv0 c197 (head h1) — work 0.014, rate 0.526 | cos(k, init)=0.12, cos(q, init)=0.26, cos(k, q)=-0.12

**Lens reads (trained; init in parentheses):**

- `key S`:   · \n · “ · . ·  " ·  “ · 1 · :  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n ·                     \r\n ·  relent ·         \r\n\r\n)*
- `key S_z`: ’t ·  of ·  them ·  one ·  kind · -of ·  kinds · 't  *(init:  represented ·  ferry ·  few ·  If ·  Fore)*
- `key R`:  ‘ · erb · 得我 · inni · ”… ·  inh · -hearted ·  “  *(init: bearer · 悅 · peq · 檀 · 而复)*
- `key R_z`:  ‘ · 得我 ·  me ·  Pd · \tGet ·  “ · 討論 · Pg  *(init: 游乐 · peq · bearer · 悅 · developers)*
- `query S`:   · \n ·  " · “ · s · " ·  pornstar ·  `"  *(init: \n ·   · \n\n · “ · sert)*
- `query S_z`: 更高的 · aced · 更易 · 或有 · oth · 异的 · 者和 · ${  *(init: 以及与 · 以及 · 更是 · igner · 符号)*
- `query R`: .\\" · cul · -san · 染 · 一进 ·  medic · 出入 · 功能区  *(init: esson · 垒 · 平安 · esser · 瓦尔)*
- `query R_z`: .\\" ·  estas · -", · 男子 · -san ·  medic · _", · -',  *(init: 平安 · esson · 选民 ·  cryptocurrency · 瓦尔)*

**Top keys:**

-  hands during grace, and even when the rest of⟪ the⟫ family had
-  actually compete.⏎⏎Mike: Right, that’s⟪ a⟫ really good
-  is not shown. The data provider, along with⟪ the⟫ principal investigator
- invasive measurement of blood alcohol concentration. There were⟪ a⟫ number of
-  that go out for 2-6 days at⟪ a⟫ time as
-  foreign country. Then there’s the little matter of⟪ the⟫ national debt
-  can make our application data-mine Youtube to create⟪ a⟫ Veterans channel
- , loud belches which would reverbate across⟪ the⟫ colony.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  is a place for both concepts, but⟦ a⟧  →   place for both concepts, but⟪ a⟫ place  (0.77, h0)
-  just to be completely honest. At the⟦ same⟧  →   be completely honest. At the⟪ same⟫ time  (0.66, h0)
-  turn me off completely. There were just⟦ a⟧  →   off completely. There were just⟪ a⟫ lot  (0.58, h0)
- .⏎⏎Mike: Right, that’s⟦ a⟧  →  Mike: Right, that’s⟪ a⟫ really  (0.39, h0)
- . And, conversely, it's⟦ a⟧  →  , conversely, it's⟪ a⟫ prime  (0.58, h0)
-  measurement of blood alcohol concentration. There were⟦ a⟧  →   blood alcohol concentration. There were⟪ a⟫ number  (0.41, h0)

#### L7 kv0 c135 (head h0) — work 0.011, rate 0.583 | cos(k, init)=0.44, cos(q, init)=0.61, cos(k, q)=-0.01

**Lens reads (trained; init in parentheses):**

- `key S`: …the · \r\n\t\t\r\n · 版下载 · (resultado · ('<? · 让广大 ·  neighb · (WebDriver  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n · …the ·  relent ·         \r\n\r\n)*
- `key S_z`:  neighb · (Packet · =\'"+ · ,'% · (resultado · …the · ampie · 网络技术有限公司  *(init: .Our ·  की · (strcmp · 请与我们联系 · .There)*
- `key R`:  over · over ·  "</ · ‘s · ('</ · -over · 压机 · ("</  *(init: 亦然 · ;- · 局的 · anism · 機)*
- `key R_z`: ("</ ·  over ·  Over · ('</ · (th · Over ·  "</ · eight  *(init: ;- ·  Journalism · -------------------------------- · 局的 · con)*
- `query S`:   ·  " · “ · \n ·  pornstar ·  `" · s · ventus  *(init:  pornstar ·   · “ ·  " ·  `")*
- `query S_z`: once · ized · ably ·  former · anced ·  again · paced ·  baseman  *(init:  pornstar · .exports · ventus ·  Gundam · enticator)*
- `query R`: 就真的 ·  needed · 日后 ·  being ·  as ·  necessary ·  when ·  itself  *(init: egy · e ·  when ·  and ·  that)*
- `query R_z`: 就真的 · 日后 ·  as · 山上 · =' ·  needed · 原廠 · 的标志  *(init: _f ·  and · (' ·  isn ·  when)*

**Top keys:**

-  Rican art blogs begin to proliferate?⏎⏎CA⟪O⟫- The
- admins about a VPN connection.⏎⏎share¦im⟪prove⟫ this answer
-  determined. gyno nipples fat inverted Aggravated⟪:⟫ Legs and
-  too but if you have a control over your server⟪,⟫ I will
- back casting"...and your point being? Just glimps⟪ing⟫ over your
-  city who you have to get approvals from.⏎⏎⟪Q⟫: So
-  study the replicate the wiring of the brain.⏎⏎⟪PIC⟫ BY TY
-  explanation would "feel forced". Your, presumably beta⟪,⟫ readers,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 'll go into it a bit later.⟦ Basically⟧  →   into it a bit later.⟪ Basically⟫,  (0.73, h0)
-  a VPN connection.⏎⏎share¦im⟦prove⟧  →   connection.⏎⏎share¦im⟪prove⟫ this  (0.26, h0)
-  width of the resulting trace, as the⟦ latter⟧  →   do not correlate with changes in⟪ width⟫ of  (0.27, h1)
- ? Just glimpsing over your link it⟦ does⟧  →   glimpsing over your link it⟪ does⟫  (0.52, h0)
- ’t begun to investigate that yet.⏎⏎⟦“These⟧  →   to investigate that yet.⏎⏎⟪“These⟫ tools  (0.43, h0)
-  to do, and no harmful changes is⟦ determined⟧  →  , and no harmful changes is⟪ determined⟫.  (0.69, h0)

#### L7 kv0 c234 (head h2) — work 0.008, rate 0.445 | cos(k, init)=0.58, cos(q, init)=0.59, cos(k, q)=+0.39

**Lens reads (trained; init in parentheses):**

- `key S`: 这些地方 ·         \r\n\r\n · 的空間 · \r\n\t\t\r\n · 等地 ·         \r\n        \r\n · 深处 ·                     \r\n  *(init:  airspace · 地处 ·  adjacent · 交界处 · 毗邻)*
- `key S_z`:  tempat · 这些地方 · 等地的 · 空間 · 这个地方 · 等地 ·  confines · 等处  *(init:  tempat ·  airspace · 地处 · 交界处 ·  adjacent)*
- `key R`: 这些地方 ·  location ·  locations · 深处 ·  tempat ·  where ·  où ·  Dort  *(init: 那里 ·  Dort · 这些地方 · 附近 ·  vicinity)*
- `key R_z`:  tempat ·  location ·  locations · 这些地方 · 等地 ·  où · (location · 深处  *(init: (where ·  donde · 那里 · 附近 ·  où)*
- `query S`:  cavern · 空虚 · 藏 · 所在地 ·  place · ocations · 陷 · 址  *(init:  place · place ·  placement · 这些地方 ·  Place)*
- `query S_z`:  tempat · 空間 ·  places · _location ·  lugar ·  spaces ·  place · 之地  *(init: .place ·  placement ·  place ·  PLACE · 場所)*
- `query R`:  where ·  locations ·  place ·  location ·  donde · where ·  Where · 这些地方  *(init: 地方 · 这些地方 ·  waar ·  where · 哪儿)*
- `query R_z`:  donde ·  place ·  where ·  locations ·  Where · 在哪里 ·  location ·  places  *(init:  waar · 的境界 ·  donde · _hard · 靠近)*

**Top keys:**

- Metabolism: Reactions, Regulations and Comp⟪artment⟫alization⏎⏎
- Black Hole⏎⏎A black hole is a region of⟪ space⟫ from which
-  crawl underneath the poisonous smoke toward the door of the⟪ bedroom⟫. The
-  in hindsight, fortunate to have a view from the⟪ pit⟫ (possibly
- , allowing US Southern Command the use of seven military⟪ bases⟫ – three
- . But there are plans to extend it to other⟪ cities⟫ and towns
- hatyspyt Formation of the northern Siberian⟪ Platform⟫. The
-  building [a store] and see how available those⟪ areas⟫ are and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  foreign relief workers have been barred entry into⟦ the⟧  →   workers have been barred entry into⟪ the⟫ isolated  (0.65, h2)
- , our local seafood supplier, is located⟦ in⟧  →   local seafood supplier, is located⟪ in⟫ Oak  (0.59, h2)
-  fifteenth century. It is situated in⟦ the⟧  →   century. It is situated in⟪ the⟫   (0.79, h2)
-  allow US forces to operate from bases in⟦ the⟧  →   forces to operate from bases in⟪ the⟫ two  (0.25, h2)
- .⏎She crawled ahead, passing a⟦ room⟧  →  She crawled ahead, passing a⟪ room⟫ with  (0.81, h2)
-  supermassive black holes exist in the⟦ centers⟧  →  ive black holes exist in the⟪ centers⟫ of  (0.73, h2)

### L7 kv1

#### L7 kv1 c205 (head h5) — work 0.014, rate 0.582 | cos(k, init)=0.29, cos(q, init)=0.28, cos(k, q)=+0.48

**Lens reads (trained; init in parentheses):**

- `key S`: …the · \r\n\t\t\r\n · (resultado · 版下载 · ('<? · 让广大 · 向记者 ·  relent  *(init: 感十足 · 晴 · ventus ·  pornstar · 风云)*
- `key S_z`: =\'"+ ·  neighb · ,'% · “When · …the · (resultado · .opendaylight · ‘s  *(init: 发表评论 · 感十足 · 风云 · 挑眉 · 存在问题)*
- `key R`: \n      \n · \n                \n · 气和 · \n            \n · 目不 · ../../../ · ).</ · öll  *(init: ly · zion · 而过 ·  Wrong · zes)*
- `key R_z`: \n      \n · \n                \n · 帮助企业 ·  garner · \n   \n · ('</ · ][/ · \n            \n  *(init:  Firstly ·  zeigt ·  Wrong · zion ·  Trying)*
- `query S`: .gov ·  pornstar · FLAGS · amaha ·  Blowjob ·  handjob · ifndef · bash  *(init:  pornstar ·  Blowjob ·  creampie · ffield ·  handjob)*
- `query S_z`:  gastronom ·  RELATED · WATCH · 主要表现在 ·  POLITICO · icca · 就是最好的 ·  CONCAT  *(init: 造成伤害 ·  BeautifulSoup · 准备好的 ·  Blowjob · 一品)*
- `query R`:  nonetheless · tha ·  lain · RELATED · )… ·  over · .www · ….  *(init: ...] · :. · !. · ь · ASF)*
- `query R_z`: …. ·  over ·  lain · )… · .yellow · .some · .www · RELATED  *(init: _predict · .f ·  Act · 很强 · 等一下)*

**Top keys:**

-  is where this condition gets its name. The G⟪NS⟫, H
- AP library, which has some features missing in php⟪ stat⟫dard
-  and female soldiers.”⏎⏎Rabbi Eli Sad⟪an⟫
-  into the USA location's subnet & simply allow R⟪DC⟫ connections locally
-  going to need to find a way to work around⟪ Eth⟫ier's
-  a trace-making individual do not correlate with changes in⟪ width⟫ of the
-  laser lithotripsy before endoscopic removal.⟪ Most⟫ stones can
- , compressed, bid/ask vs. trades,⟪ order⟫ book dynamics

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the time, because they taste better,⟦ are⟧  →   of the time, because they⟪ taste⟫ better  (0.36, h5)
- ysmal performance we accept from houses,⟦ the⟧  →  , but this draws attention to⟪ the⟫ ab  (0.79, h5)
-  do not correlate with changes in width of⟦ the⟧  →   Width variations along the body of⟪ a⟫ trace  (0.22, h5)
-  They aren't tough to do, and⟦ no⟧  →   are the previous. They aren⟪'t⟫ tough  (0.37, h5)
- 0 newborns. MPS IIIA and⟦ MPS⟧  →   progress more rapidly. People with⟪ MPS⟫ III  (0.32, h5)
- http://www.jhpr.ir/article⟦_⟧  →  www.jhpr.ir/article⟪_⟫9  (0.29, h5)

#### L7 kv1 c142 (head h5) — work 0.014, rate 0.404 | cos(k, init)=0.07, cos(q, init)=0.06, cos(k, q)=-0.73

**Lens reads (trained; init in parentheses):**

- `key S`:         \n        \n        \n ·  ( ·         \r\n        \r\n ·         \n    \n · 一概 ·   ·         \r\n\r\n · (  *(init: \r\n\t\t\r\n · #plt ·         \r\n\r\n · \t\t\n\t\n · 的過程中)*
- `key S_z`: 我等 · 一概 · 心里 · 就被 · 我们就 · 出于 · \t   · 以便  *(init: 周内 · kur ·  appell · 绝不 · istri)*
- `key R`: ？ · \\'\\ · ?\\ · 理 · 事 · ？） · 今 · 丈  *(init: alem · irit · 市新 · rale · 進去)*
- `key R_z`: ･ · 今 · 事 · \t\r\n ·  DriverManager · \\'\\ · rij · 也  *(init: alem · ’int · _advanced · (INT · 進去)*
- `query S`:  “[ · :The · amaha · ’T · ?... · :http · 'https · :...  *(init:  bureaucr ·  infuri ·  unmist ·  Horr · 當初)*
- `query S_z`: :`~ · 可以讓 · 'https · ="\'+ · ?... ·  “… · :The · 'name  *(init:  commentators ·  investigator · Investigators ·  investigators ·  distressed)*
- `query R`: 气和 · over ·  over · -over ·  thats · \n                \n · %E · ―  *(init: .googleapis · 套 ·  compreh · ’: · ceptive)*
- `query R_z`:  over ·  thats · ― · over · -over · Over · 气和 · \n                \n  *(init:  compreh · 叙利亚 · ------------------------------------------------------------------------------------------------ · 兴致 ·  did)*

**Top keys:**

-  2006⏎⏎The Paradox of⟪ Professional⟫ism in
- ization / FRFI 211 Oct /⟪ Nov⟫ 2
-  Harry Potter movies to life is now bringing magic to⟪ neurological⟫ science by
- 2,000 to take military training course⟪⏎⏎⟫With the
-  ×⏎⏎I want to transfer Full amount of data⟪(⟫All sub
- ⏎⏎I do know how to connect remotely to another⟪ Server⟫ running Windows
- ⏎⏎Why Indian Idol 4 is such a compelling⟪ show⟫⏎⏎Let
-  essay prompt: From Unilineal Cultural Evolution To⟪ Functional⟫ism -

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the materials that you need.⏎⏎House⟦ Ren⟧  →  Home⟪ Ren⟫ovation  (0.64, h6)
-  people, every weight is gyno nipples⟦ fat⟧  →  Gyno nipples⟪ fat⟫ inverted  (0.83, h7)
-  breakdown of large sugar molecules called glycos⟦amin⟧  →  ⟪m⟫uc  (0.15, h5)
-  the professional values of nurses and the factors⟦ affecting⟧  →   Nursing and the Factors Which A⟪ffect⟫ Them  (0.92, h7)
-  its residents are less healthy than those of⟦ many⟧  →   yet Americans are less healthy than⟪ many⟫ others  (0.55, h7)
- Of course it will take more than ⟦fix⟧  →   budgets have made big announcements regarding⟪ renovation⟫ tax  (0.19, h5)

#### L7 kv1 c48 (head h6) — work 0.008, rate 0.410 | cos(k, init)=0.43, cos(q, init)=0.53, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`: !* ·         \r\n\r\n · ’é · !”. · ()))) · \n\n\n\n\n\n · !". · 等工作  *(init: rach · chen · !’ · dq · 十七)*
- `key S_z`: ()))) · 下面是 · .! · 下面就 · !* · 还在 · こんな · ！」  *(init:  }} · !’ · chen · rach · َك)*
- `key R`: _outline · 圈 ·  INTE · walt · __; · 留下的 · 存档 · 因  *(init: “ · !’ · 性地 · 订 · )'),)*
- `key R_z`:  INTE · _outline · 存档 · 粉 · 圈 ·  Adel · ,,, · 脑力  *(init: َب · not · 回应 · 订 ·  flipping)*
- `query S`: 陷 · #" · “ · opathy · 爆棚 ·  " · 纲 · 知乎  *(init: RECT · EEK · 琦 · DAQ · reak)*
- `query S_z`: _bases · 辛亥 · 微信 · Eq · 啊啊 · +/ ·  Georgia · opard  *(init: 回應 · Eq · 却被 · ================================================================================ · RECT)*
- `query R`: frog · 您可能 · 呐 · 间隙 · 顺手 · 此处 · <¦im_end¦> · 率高  *(init: 间隙 · @ ·  Copyright · ylation · Copyright)*
- `query R_z`: 致力于 · equiv · frog ·  Recht · 间隙 · 热心 ·  bites ·  ,"  *(init: 间隙 ·  Copyright · Copyright · @ ·  @)*

**Top keys:**

-  / Nov 2009⏎⏎Pin It⟪⏎⏎⟫FRFI
- . So you get both. Lucky you. (⟪edit⟫: I
-  , without any data loss.⏎⏎share¦im⟪prove⟫ this question
-  Get⏎⏎By William Peacock, Esq.⟪ on⟫ April 
- Originally posted in May of 2015⟪⏎⏎⟫From the
-  Number 3—March 2007⟪⏎⏎⏎⟫Escher
-  Feb 4th, 2021⟪⏎⏎⟫0:
-  Issue⏎⏎⏎Page 29 of 75⟪⏎⏎⟫2 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  frequency.⏎⏎share¦improve this⟦ answer⟧  →  ⏎⏎share¦improve this⟪ question⟫⏎  (0.41, h4)
- ⏎⏎Thanks in advanced!!⏎⏎share¦⟦im⟧  →  ⏎⏎Thanks in advanced!!⏎⏎⟪share⟫¦  (0.43, h4)
-  options.⏎⏎share¦improve this⟦ answer⟧  →  ⏎⏎share¦improve this⟪ question⟫⏎⏎  (0.43, h4)
-  any emanations from either amendment.⏎⏎⏎⟦top⟧  →  , 2005⟪⏎⟫According  (0.36, h4)
- .ir/article_92591⟦.html⟧  →  www.jhpr.ir/article⟪_⟫9  (0.14, h4)
-  me out?⏎no reactions⏎⏎comments⟦ (⟧  →  ?⏎no reactions⏎⏎comments⟪ (⟫7  (0.62, h4)

#### L7 kv1 c206 (head h5) — work 0.008, rate 0.425 | cos(k, init)=0.33, cos(q, init)=0.44, cos(k, q)=+0.27

**Lens reads (trained; init in parentheses):**

- `key S`: \n\n    \n · 万元左右 · 万欧元 ·  Brux ·  ------------------------------------------------------------------------------------------------ · …and · ######################################################## · 亿欧元  *(init:  ing · ioni ·  Ing · 第十二章 · ipo)*
- `key S_z`: 万元左右 · />. · 另外一种 · \n\n    \n · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n · "]\'). · 综上 · 該如何  *(init: 哪位 · 第十二章 · 也不可能 ·  Besides · 有一次)*
- `key R`: :] · 次第 · itu · 有以下 · 年春节 · 一式 · 傻了 ·  [{"  *(init: ])** · (request · 副院长 ·  requested ·  request)*
- `key R_z`: :] · 年春节 ·  ELE ·  ecosystems · 多万元 · \tcont ·  [{" · 年下半年  *(init: (request · 请求 ·  request · _request · _End)*
- `query S`: ://" · avanaugh · :// · 西斯 · bash · .gov · atology · .exports  *(init: smouth · 寂寞 · #" · ++) · iah)*
- `query S_z`:  ================================================================= ·  ###### · />. ·  ##### · ])** · _] ·  عَلَى · etheless  *(init: istani · 会越来越 · ++) · 十章 · 喜欢你)*
- `query R`: ### ·  practic · ** · #### · ## ·  ### · 慢性疾病 · 相较  *(init: ## · 正文 ·  Uncategorized · 】, · amon)*
- `query R_z`:  practic · ### · #### · ## · 慢性疾病 ·  ### ·  Vara ·  Raspberry  *(init:  Uncategorized · 正文 ·  scon ·  practic · ##)*

**Top keys:**

-  ideological state.⏎⏎Divination of Temporal Power⟪⏎⏎⟫During this
- ⏎⏎Iberian Settlement of Puig Castellar⟪⏎⏎⟫Iber
-  of our Milky Way.⏎⏎Stellar black holes⟪⏎⏎⟫In theory
- .⏎⏎Sacrifices - section by section⟪⏎⏎⟫But Secret
-  Paradox of Professionalism in Inner-City Schools⟪⏎⏎⟫Darling
-  for biomedical applications.⏎⏎In the News⟪⏎⏎⟫How a
-  possible performance?⏎⏎What is Google Ad Rank?⟪⏎⏎⟫Every ad
- 12:14⏎⏎1 Answer 1⟪⏎⏎⟫You should

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- berian Settlement of Puig Castellar⟦⏎⏎⟧  →   Settlement of Puig Castellar⟪⏎⏎⟫I  (0.74, h5)
-  I've reposted it below.⏎⏎⟦ ⟧  →  omid :) good luck x⏎⏎⟪ ⟫ •  (0.40, h5)
-  frequency.⏎⏎share¦improve this⟦ answer⟧  →  4⏎⏎1 Answer 1⟪⏎⏎⟫You  (0.47, h5)
-  locally.⏎⏎share¦improve this⟦ answer⟧  →  share¦improve this answer⟪⏎⏎⟫You  (0.46, h5)
-  to be sold up being for weeks.⟦⏎⏎⟧  →   sold up being for weeks.⟪⏎⏎⟫A  (0.18, h5)
-  any of these people, of course.⟦⏎⏎⏎⟧  →   I'll be back tomorrow.⟪⏎⏎⟫Oh  (0.28, h5)

### L11 kv0

#### L11 kv0 c78 (head h1) — work 0.020, rate 0.477 | cos(k, init)=0.20, cos(q, init)=0.36, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n ·         \r\n\r\n · \t\t\t\t\r\n · \t\r\n\t\r\n · , · \x13 · \x06 ·         \n        \n        \n  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\t\n\t\n · \t\r\n\t\r\n)*
- `key S_z`:  на ·  có ·  và ·  και · \tfor · \t\t\t  ·  для · \tto  *(init: 結束 · 通知我们 · 認可 ·                                                                             ·  ро)*
- `key R`:  forts · ruta · 的人都 · unes ·  annivers · venta · 就是想 · 還是要  *(init: itta · ρί · ekar · oba · ambu)*
- `key R_z`: 的人都 · 還是要 · 就是想 · ruta ·  forts ·  bibli ·  Rewrite ·  rewrite  *(init: Driving · ρί · 县长 · -G · 公司法)*
- `query S`:  pornstar ·  `" · 感十足 · opathy ·  handjob · 火烧 · ventus · itarian  *(init: \n · ; · . · IES · ICY)*
- `query S_z`: 營養 ·  glacier · .Clock ·  FUNCTIONS · 自己的工作 ·  Puppet ·  Lyme · 焖  *(init: 主義 ·  gai · 性质的 · ICY ·  CATEGORY)*
- `query R`: antly · ographically ·  parenthesis · 所有这些 ·  that · !-- · 型和 ·  versus  *(init: estin · 领馆 · opard · loating · itud)*
- `query R_z`: .That ·  parenthesis ·  Apparently · Apparently · "That · !-- · "It · 型和  *(init: 领馆 ·  That · loating · lical · 一直很)*

**Top keys:**

- -recent) lawsuit against the Seattle Seahawks.⏎⏎⟪We⟫ said that
-  with a flippant "yup!"⏎⏎⟪We⟫ all make
- , but it seems like an important prerequisite.)⏎⏎⟪A⟫ simple answer
- 13 at 12:42⏎⟪never⟫ heard of
-  if they could have very long legs underneath.⏎⏎⟪I⟫ chose a
-  sacred offering at temples adorned with erotic sculptures.⏎⟪R⟫itualized
-  more risk than regular day-to-day living.⏎⏎⟪Now⟫ that those
-  may also experience hearing loss and vision problems.⏎⏎⟪M⟫PS III

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- modia, together with traces produced by⟦ slime⟧  →  ⟪Recently⟫,  (0.89, h1)
-  methods (such as PFGE with additional⟦ restriction⟧  →  ⟪⏎⏎⟫Volume  (0.94, h1)
- ilineal Cultural Evolution To Functionalism Several⟦ anthrop⟧  →  ⟪Research⟫ paper  (0.99, h1)
-  KB Sprint 3G Data @ $.⟦0⟧  →  ⟪S⟫print  (0.89, h1)
-  data provider, contact us.⏎Cur⟦riculum⟧  →  ⟪Sample⟫ Selector  (0.91, h1)
- 22). An amphipathic⟦ hel⟧  →  ⟪•⟫ E  (0.92, h1)

#### L11 kv0 c139 (head h1) — work 0.013, rate 0.492 | cos(k, init)=0.32, cos(q, init)=0.40, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n ·         \r\n        \r\n · \t\r\n\t\r\n · \t\t\n\t\n ·         \n        \n        \n ·  relent  *(init: ayer · PROTO · 杆菌 ·  pornstar · AYER)*
- `key S_z`: 那時 · \tlogging · 為準 · 在此之前 · 这些年来 · 和密码 · 的能力和 · _vlan  *(init:  spray ·  brute ·  prayers ·  Spray ·  prayer)*
- `key R`: Ital · Unload ·  integ · 以更 · 以上是 · “Our · ** · ).</  *(init:  nature · edic · 袭 · Nature · immel)*
- `key R_z`: Unload · Ital · 降价 · .ht · 國立 · Controllers · .Direct ·  Him  *(init:  ImmutableList · edic · 袭 · Nature ·  nature)*
- `query S`:  pornstar · ventus · sert · “ · 陷 ·   · 感十足 · 火烧  *(init: own · ilton · athan · . · onton)*
- `query S_z`:  asp · FTA · above · 奈何 · SCRIBE · epend · 知其 · ADDING  *(init: cron · ountain · ână · dition ·  continuation)*
- `query R`: ly ·  behalf ·  but · ites ·  that · ounds ·  rounds · iš  *(init: 大公 · 法式 · ocytes · SPORT · 经济的发展)*
- `query R_z`: but ·  but ·  equipo · -but ·  rounds ·  commit ·  iPod ·  frenzy  *(init: SPORT ·  pagan · _was · ocytes ·  economist)*

**Top keys:**

-  to “We’re Not Gonna Brexit”. The⟪ pit⟫ option
-  comprises reserve units from Saskatchewan, Manitoba, and Ontario⟪,⟫ told reporters
-  Martell Brothers Studios to distribute their video content.⟪⏎⏎⟫"People don
-  improve specificity, thereby avoiding fruitless investigative efforts (⟪1⟫). However
-  base in Ecuador from 18 September, the⟪ US⟫ has re
- 4-20 20:21⟪⏎⏎⟫    And
-  the Sixth and the First Amendment into sharp conflict.⟪ Fitzgerald⟫'s accom
-  technology for the solution of all problems,” explained Moses⟪.⟫⏎The

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 6_afe94592⟦0⟧  →  ⟪Say⟫ it  (0.74, h1)
- -04-10 1⟦5⟧  →  -16 23⟪:⟫1  (0.40, h1)
-  Cortex is brought to life in incredible clarity⟦⏎⏎⟧  →   to life like never before⏎⏎⟪Tyler⟫,  (0.92, h1)
- h Nappe Number: KF 2⟦5⟧  →  ⟪Formatting⟫ cover  (0.83, h1)
-  Martinez's Autogiro [ES],⟦ Te⟧  →  ⟪Pu⟫erto  (0.85, h1)
-  any emanations from either amendment.⏎⏎⏎⟦top⟧  →  ⟪Wa⟫Po  (0.81, h1)

#### L11 kv0 c119 (head h1) — work 0.011, rate 0.503 | cos(k, init)=0.30, cos(q, init)=0.28, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · …the · (resultado ·                     \r\n · 版下载 · \t\r\n\t\r\n  *(init: , · :... · :' · ..., · .:)*
- `key S_z`: \tlogging ·  και · 那時 · .Validation · (choices · \tplt · \tcont · \tos  *(init: lico · Since ·  Since · :' · *:)*
- `key R`:  vice ·  “[ · \n   \n ·  sides · 化物 · ”; · side · Side  *(init: 故名 · 直奔 · yll · 伊利 ·  mater)*
- `key R_z`: Administration ·  “[ · (edges · //*[ · (front ·  bestellen · 的加工 · 都由  *(init: 直奔 · 伊利 ·  flow · š · 故名)*
- `query S`:   · “ · \n ·  " ·  `" · . ·  pornstar ·  “  *(init:   · \n · . · s ·  ()*
- `query S_z`: !( · 片和 · "( · .( · 惟 · 面和 · $( · 化和  *(init: nk · ick · xed · ce · iek)*
- `query R`: ** ·  BOTH ·  both · ibat · * · enan ·  juni · ____  *(init: ness · 几分 · elow · ydd ·  alike)*
- `query R_z`: _________ ·  juni ·  brows · * · +'_ · + ·  subcontract ·  BOTH  *(init: 几分 · .lbl · 黨的 · ydd · 無比)*

**Top keys:**

- 2591.html}, eprint = {⟪http⟫://www
-  Plus bar, a chocolate bar filled with semi hard⟪ raspberry⟫ Jell
-  orderly sets of relationships whose function is to maintain the⟪ society⟫ as a
-  quickly, so I had to back out a few⟪ times⟫ for each
- , learnt of friends; and gentleness,⏎⏎⟪In⟫ hearts at
-  trusts too much. He trusts Caesar, he also⟪ trusts⟫ the conspir
-  end the software compresses it into a 1⟪ meg⟫abyte jpg
-  12:14⏎⏎1 Answer ⟪1⟫⏎⏎You

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , learnt of friends; and gentleness⟦,⟧  →   day;⏎⏎And laughter,⟪ learnt⟫ of  (0.80, h1)
-  Vicedo-Cabrera, the⟦ first⟧  →  ⟪New⟫ Research  (0.90, h1)
-  fingers, between his forefinger and his⟦ pink⟧  →   between his forefinger and his⟪ pink⟫y  (0.58, h3)
-  we can get the resolution of a ⟦1⟧  →  es it into a 1⟪ meg⟫abyte  (0.72, h1)
-  MLB in UZR and UZR/⟦1⟧  →  ⟪What⟫'s  (0.79, h1)
- on, amantadine, anti⟦-v⟧  →  ⟪Thursday⟫,  (0.83, h1)

#### L11 kv0 c201 (head h3) — work 0.010, rate 0.378 | cos(k, init)=0.53, cos(q, init)=0.59, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · 今次 · ywords · \t\t\n\t\n · .isChecked · .gwt  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \tfp · \t\r\n\t\r\n)*
- `key S_z`: 閲 · _Input · _CY ·  Ces ·  Christo ·  इ · َخ · \tseq  *(init:  Els ·  LX ·  XB · Ho · Exact)*
- `key R`: 这个名字 · 、“ · ieh · variants · 三宝 · 再造 · loth · 关键在于  *(init: ombe · berg · 中将 · loth · panse)*
- `key R_z`: 这个名字 · olkien · 等人 · ollections · ieh · /S · /F · Beauty  *(init: /B · berg · 不開 · 中将 · associ)*
- `query S`:  exile · éch ·   · esus · CCI · 功 · emetery · 感十足  *(init: xB · 兴业 · 狐狸 ·  Hib · 熙)*
- `query S_z`:  Kh · Fx · Kh ·  Chic ·  chili ·  LX · /X · Ex  *(init: xB · 兴业 · 狐狸 · Hide · xFB)*
- `query R`: 这个名字 · idian · 天马 · -Fi · Used · 其名 · J · 名字  *(init: 其名 · 定律 · 料的 · idas ·  komment)*
- `query R_z`: 这个名字 · J · _Name · -Fi · Justice · Used · /J · 名字  *(init:  xb · 其名 ·  komment · 定律 · 巨大)*

**Top keys:**

-  the meniscate ichnogenus Nenox⟪ites⟫.⏎⏎
-  I could keep the desktop clear. The INSE⟪KT⟫ bureau +
- , Hussain brought on the first contestant - Kul⟪deep⟫ Singh,
-  Castellar⏎⏎⏎The monastery of Sant Jer⟪oni⟫ de la
-  programs were broadcast by a broadcasting station called Doord⟪ar⟫shan,
- ulsa, Okla.-based] Quik⟪Trip⟫ first started
-  an interview with the artist, blogger and reporter Carlos⟪ Antonio⟫ Otero
-  don't wait too long," said Ma Thein⟪ H⟫twe

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ian Platform as the ichnogenus⟦ G⟧  →   ichnogenus Nenox⟪ites⟫.  (0.49, h2)
-  too long," said Ma Thein H⟦t⟧  →  ⏎⏎Aye Aye Mar⟪,⟫ a  (0.15, h2)
- NAT, NAGLU, and⟦ SG⟧  →  GSNAT, NAG⟪LU⟫,  (0.38, h2)
-  adjustable A-Frame leg set, called⟦ GAL⟧  →   desktop clear. The INSE⟪KT⟫ bureau  (0.25, h2)
-  las Palabras [ES], Pedro V⟦ele⟧  →   information. Blogs like Carlos Antonio⟪ O⟫tero  (0.47, h2)
-  free chocolate, usually Cadbury’s E⟦cl⟧  →  , usually Cadbury’s E⟪cl⟫airs  (0.78, h3)

### L11 kv1

#### L11 kv1 c165 (head h5) — work 0.013, rate 0.514 | cos(k, init)=0.16, cos(q, init)=0.22, cos(k, q)=-0.17

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · …the · \t\r\n\t\r\n · (resultado ·                     \r\n ·  relent  *(init:  looks · / ·  looking · nts ·  occasionally)*
- `key S_z`:  και ·  có · 也是很 · ’av · “How ·  с ·  не ·  ’  *(init:  looks · looks ·  looking · Even · Sometimes)*
- `key R`: ”… · \n   \n ·  “[ · engt · (feed · \n      \n · \n            \n · \n                \n  *(init: obil · 救命 · agar · itra · 由于其)*
- `key R_z`: (feed · ”… ·  “[ ·  bestellen · \n            \n · 。) · (bl · pga  *(init:  tsl · _AUTO ·  SSR · 技术中心 · 坝)*
- `query S`:  pornstar ·   · ventus ·  creampie · “ · ablish ·  `" ·  AMOLED  *(init:   · . · \n · 陀 · 贞)*
- `query S_z`: 香氛 ·  shemale ·  gangbang ·  backpage · izophren · filer ·  creampie ·  Pornhub  *(init: 深沉 · ensing · 推薦 · 巴巴 · -init)*
- `query R`:  nonetheless ·  otherwise · adar ·  and ·  nevertheless · ops ·  trial ·  anthrop  *(init:  masturb ·  same · ：“ · uca ·  Cru)*
- `query R_z`: .animation · _transaction · MED ·  and · 等问题 · ops ·  Tor ·  Moreover  *(init:  masturb ·  Cru · 電車 · 無人 · 有沒有)*

**Top keys:**

-  will upload all mails to new server automatically(as its⟪ the⟫ default behavior
-  has been made before, including in a recent (⟪and⟫ a second
-  pretty deep topic, and I'll go into it⟪ a⟫ bit later
-  tutu's all wet), I think she spent⟪ just⟫ as much
- -day living.⏎⏎Now that those details are out⟪ of⟫ the way
-  isolated areas in the hard hit delta has been made⟪ all⟫ but impossible
-  to actually compete.⏎⏎Mike: Right, that⟪’s⟫ a really
- . I think I mentioned this before, but it⟪'s⟫ like one

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  runners in my day--which is,⟦ or⟧  →   my day--which is,⟪ or⟫ was  (0.68, h5)
-  faster towards your meal with not one,⟦ but⟧  →   towards your meal with not one⟪,⟫ but  (0.64, h5)
-  come to love? The only teeny⟦,⟧  →   love? The only teeny⟪,⟫ tiny  (0.52, h4)
-  including in a recent (and a second⟦ not⟧  →   a recent (and a second⟪ not⟫-so  (0.28, h5)
-  meals. The size and number, as⟦ well⟧  →  . The size and number,⟪ as⟫ well  (0.45, h7)
-  recognized more clearly by the people, if⟦ not⟧  →   clearly by the people, if⟪ not⟫ by  (0.49, h5)

#### L11 kv1 c130 (head h7) — work 0.009, rate 0.427 | cos(k, init)=0.50, cos(q, init)=0.54, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\r\n\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\t\n\t\n · =<? · 版下载 · (resultado  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n · \t\r\n\t\r\n ·         \r\n\r\n · \t\t\n\t\n)*
- `key S_z`:  και · 也是很 · \tprogress · 她还 · .By · 而這 · \tdc · 也要注意  *(init: ♦ ·  ♦ · !* · ！！ · 本篇)*
- `key R`: 和内容 · 扣 · akor · 蒙 · 貫 ·  ")" · 潮 · 国之  *(init: edel ·  illustr · 永生 · 单单 ·  tutor)*
- `key R_z`:  Encrypt ·  한국어 · :x · 生产率 ·  editor · 链接 · 蒙 · 和内容  *(init:  tutor ·  tutors ·  Tutor ·  illustr · 装甲)*
- `query S`:   · \n ·  " · \n\n · . · ingly · ^) · “  *(init: \t\r\n\t\r\n ·         \r\n\r\n · \t\t\n\t\n ·         \r\n        \r\n · \r\n\t\t\r\n)*
- `query S_z`:  blog ·  Articles ·  article ·  Blog ·  artículo ·  Article ·  insight · 分析与  *(init:  webinar · 课题组 · 不折不扣 · 责编 ·  dilemma)*
- `query R`: }`). · edom ·  disclaimer · 专栏 · 一章 ·  Shutterstock · Disclaimer ·  article  *(init:  '/') · 无力 ·  prompt · 铲 · 不朽)*
- `query R_z`:  Shutterstock · _exports ·  Blog ·  article ·  blog · )t ·  topic ·  correlation  *(init:  '/') ·  prompt · 无力 · /O · 焦虑)*

**Top keys:**

-  Answers 9⏎⏎up vote 2 down vote⟪ accepted⟫⏎⏎Your
-  For Download⏎Last checked : 21 Minutes⟪ ago⟫!⏎⏎
- (3):520. doi:1⟪0⟫.3
-  moved to my tumblr page:⏎⏎Please follow me⟪ there⟫!⏎⏎
- Other suggestions?⏎⏎share¦improve this question⟪⏎⟫Careful
- ⏎⏎⏎Issue link:⏎⏎Contents of this Issue⏎⏎⏎⟪Page⟫ 2
-  the same game from other members on this facebook⟪ group⟫.⏎⏎
-  = {http://www.jhpr.ir/article⟪_⟫92

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  was a production server.)⏎⏎share¦⟦im⟧  →  ⏎⏎up vote 2 down⟪ vote⟫ accepted  (0.17, h7)
- ?⏎⏎share¦improve this question⟦⏎⟧  →  share¦improve this question⟪⏎⟫Care  (0.56, h7)
-  my story?⏎⏎  • 4⟦⏎⟧  →  ?⏎⏎  • 4⟪⏎⟫     (0.60, h7)
-  {http://www.jhpr.ir⟦/article⟧  →  .html}, eprint = {⟪http⟫://  (0.17, h5)
-  blog name.⏎⏎Li'l Innocent⟦ said⟧  →  ⏎⏎⏎R. Porrofatto⟪ said⟫...  (0.37, h5)
-  any data loss.⏎⏎share¦im⟦prove⟧  →   any data loss.⏎⏎share⟪¦⟫im  (0.63, h7)

#### L11 kv1 c117 (head h6) — work 0.008, rate 0.593 | cos(k, init)=0.28, cos(q, init)=0.25, cos(k, q)=-0.06

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · …the · (resultado · \t\t\t\t\r\n · 版下载 ·  relent · ('<? · 让广大  *(init:  pornstar · .gov · .edu · !(" ·  ")*
- `key S_z`: …the · 也是很 · ,'% · 有了很大的 · (visitor · (resultado · 相对来说 · =\'"+  *(init: onet · !(" ·  "\\" · __/ ·  Slayer)*
- `key R`:  appr · 港币 · 等一些 · \n      \n · ).</ · ‘s · .Comparator · -over  *(init:  after · added ·  added · ally ·  together)*
- `key R_z`: 港币 ·  Thirty · 研討 · 等一些 ·  Aspen · Fault · .That · rolled  *(init:  after ·  from · _h ·  CULT ·  After)*
- `query S`:   · \n ·  " · . · “ · {" · s · "  *(init:  this ·   · 9 ·  a · a)*
- `query S_z`: {( · '( ·  "( · {- · {n ·  often ·  ": · {  *(init:  THIS ·  these · (this ·  quite · this)*
- `query R`: :... ·  overe · urn · hores · agar · I · 年夜 · 除外  *(init: 一朝 · enu · riter · 把它们 · -all)*
- `query R_z`: 和我一起 ·  usb · _srv · :... ·  dining · I · 提出要 · 就不要  *(init: Open ·  Open · -all · 印象中 · _drive)*

**Top keys:**

- and your point being? Just glimpsing over your⟪ link⟫ it does
-  too but if you have a control over your server⟪,⟫ I will
- 't get this. Fitz made accommodations with the other⟪ reporters⟫ in the
-  probably be among the most common.⏎⏎Though extremely⟪ unlikely⟫, the
-  programs into teaching positions. But the barriers facing older⟪ students⟫ of color
-  to remote into another office server on your own network⟪,⟫ why would
- 0 newborns. MPS IIIA and MPS II⟪IB⟫ are much
-  (when Ramirez leaves next year) or even first⟪ base⟫.⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  -- I could be wrong, but I⟦ wouldn⟧  →   all options -- I could be⟪ wrong⟫,  (0.25, h5)
- 3 at 12:42⟦⏎⟧  →   at 12:4⟪2⟫⏎  (0.27, h5)
-  recognized more clearly by the people, if⟦ not⟧  →   clearly by the people, if⟪ not⟫ by  (0.49, h5)
-  catalyst such as a power stone, or⟦ in⟧  →   through the use of a catalyst⟪ such⟫ as  (0.51, h5)
- 30 in Atlanta and only two in⟦ St⟧  →   started building stores in St.⟪ Louis⟫ and  (0.26, h4)
- . Everyone usually just says Harry Potter,⟦ but⟧  →   can't pick just one.⟪ Anything⟫ by  (0.45, h5)

#### L11 kv1 c127 (head h4) — work 0.007, rate 0.490 | cos(k, init)=0.40, cos(q, init)=0.66, cos(k, q)=-0.14

**Lens reads (trained; init in parentheses):**

- `key S`: 侵犯您的 · 向记者 · \r\n\t\t\r\n · “When · ¦wx · ampie · *np · 礦  *(init: 日以上 · 山高 · Executive ·  Wyatt ·  Rocky)*
- `key S_z`: ymce · .runtime · _RPC · Executive · _tax · .EXIT · _THROW · (scan  *(init: Executive · 医疗 · 日以上 · 山高 ·  Wyatt)*
- `key R`: oubted · iers · ours · nek · 謳 · 偶遇 · orgia · forgettable  *(init: itan · 他真的 · variably · 享年 · trad)*
- `key R_z`: Enjoy · 偶遇 ·  cum · nek · 鈴 · iers · -re · oubted  *(init:  tacos · Reports · itan · 本能 · 他真的)*
- `query S`:  pornstar · ventus · ithub ·  creampie · anyon · 吸睛 · 爆棚 ·  Thrones  *(init:  pornstar ·   ·  " · ventus · ablish)*
- `query S_z`: 智能 · 股指 · 准备好 · 半导体 ·  ideologies · 毅然 · 脉搏 · 就是最好的  *(init:  pornstar · 红尘 · ventional · ottenham · 人间)*
- `query R`: uber ·  Entw · .sn · 谍 ·  Sik · usp ·  candidature · Pointer  *(init: aner · usp · quest · 签 · uber)*
- `query R_z`: .sn ·  Sik ·  Entw · 谍 · .Card · Pointer · 卷烟 · uber  *(init:  blackjack · usp · aner · bw ·  Blackjack)*

**Top keys:**

-  and thinking about taking over the counter items to boost⟪ fertility⟫.⏎⏎
- : Haag and Sons⏎⏎Making a living off of⟪ fishing⟫ seems to
-  singing two passages from Section 4 - "The⟪ Soldier⟫" (
-  the enthusiastic support of the Saskatchewan government, the Canadian⟪ military⟫ is partnering
- 6⏎⏎Twenty-Nine Medical Causes of “Sch⟪izophren⟫ia”
-  A collection of datasets with a principal investigator and a⟪ data⟫ provider (
-  are forums for discussion, interchange and exposition of contemporary⟪ art⟫. They
- Posted by⏎⏎Nicholas Hytner’s first⟪ Shakespeare⟫an 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  default this is port 338⟦9⟧  →   agree don't forward all R⟪DP⟫ traffic  (0.75, h4)
- .1 It is the United States’⟦ second⟧  →   Crimes Against Tourists⏎⏎⏎Tour⟪ism⟫ is  (0.82, h4)
-  from a team sport like baseball, hockey⟦,⟧  →   dirty little secret of the junior⟪ tennis⟫ world  (0.27, h5)
-  through a few years after high school where⟦ I⟧  →   begin?⏎I've loved⟪ reading⟫ for  (0.54, h5)
-  to the large-scale monoculture approach to⟦ agriculture⟧  →  ⏎⏎Making a living off of⟪ fishing⟫ seems  (0.23, h5)
- 00 plus 600 ‘⟦civil⟧  →   Southern Command the use of seven⟪ military⟫ bases  (0.53, h5)

### L15 kv0

#### L15 kv0 c24 (head h0) — work 0.021, rate 0.485 | cos(k, init)=0.31, cos(q, init)=0.38, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n ·                     \r\n · \t\t\n\t\n ·         \r\n        \r\n ·         \n        \n        \n  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n ·                     \r\n)*
- `key S_z`: \t\t\t\t\t\r\n · \t\t\t\t\r\n · \tdialog · \tchange ·     \t  · .Validation ·                     \r\n · \t\t\t\r\n  *(init: ♦ · 的一步 · 六百 · ~~ · ～～)*
- `key R`: \n                        \n ·  "]" · 底色 ·  ” · \n                    \n · \n                \n ·  “[ · ”;  *(init: ROL · ponce · rollo · LBL · 愛好)*
- `key R_z`:  ” · 底色 · “All · andoned · 战术 ·  "]" · \n                    \n ·  “[  *(init: _leader ·  Ruta · ROL · LBL · 愛好)*
- `query S`:  pornstar · ventus · bilt ·  " ·  creampie · enticator · theless ·  playable  *(init:   ·  " · “ · \n ·  pornstar)*
- `query S_z`: 种类繁多 · 高等学校 · 中国驻 · Vectorizer ·  figsize ·  Joomla · .beans ·  Joaqu  *(init: 变态 · @ · andbox · andise · 知乎)*
- `query R`: .partial · etically ·  dod · 各个环节 ·  FEATURE · [I ·  bior · ALK  *(init:  vide · 年假 · 无偿 · 阴霾 · 一如既往)*
- `query R_z`:  dod · .partial · etically · 碘 ·  FEATURE · [I · .Feature · ALK  *(init: 年假 · 阴霾 · 一如既往 ·  vide · .getStyle)*

**Top keys:**

- 3 at 12:14⏎⏎1⟪ Answer⟫ 1
-  = {http://www.jhpr.ir/article⟪_⟫
-  not invested heavily in chronic care management or for that⟪ matter⟫ in health
- 43 pages.⏎Academic literature review⏎⟪ ⟫
-  with your sysadmins about a VPN connection.⏎⏎⟪share⟫¦im
-  really good distinction: running vs. competing.⏎⏎⟪He⟫ath:
- ” are recognized more clearly by the people, if⟪ not⟫ by politicians
- . I think I mentioned this before, but it⟪'s⟫ like one

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a heavyweight star whose remnant core exceeds⟦ the⟧  →  ⟪Saturday⟫,  (0.73, h0)
- us Gaojiashania by Zh⟦ur⟧  →  ⟪Recently⟫,  (0.77, h0)
- ,private hospital,Professional Values}, url =⟦ {⟧  →  ⟪@⟫article  (0.63, h0)
-  or adapt, said Ana Vicedo⟦-C⟧  →  ⟪New⟫ Research  (0.71, h0)
- .⏎⏎Zionist Union MK Mer⟦av⟧  →  ⟪Female⟫ politicians  (0.74, h0)
- 7803⏎    5⟦0⟧  →  ⟪•⟫ E  (0.61, h2)

#### L15 kv0 c209 (head h1) — work 0.011, rate 0.408 | cos(k, init)=0.53, cos(q, init)=0.76, cos(k, q)=+0.13

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \tpp · 闆 · 版下载 · .gwt · ・・・・ · 蟑 · xBA  *(init: \tpc · \r\n\t\t\r\n · ・・・・ · Der · wj)*
- `key S_z`: _ctxt ·  Perfil · .hover ·  Nagy · 二十三 · 郴 · 更名 · _mux  *(init: Trim · elat · wj · Draw · .by)*
- `key R`: 关键在于 ·  prover · ISK · -style · 这个名字 · 和三 · omba · pery  *(init: ersen ·  untrue · (TM · 不负 · unst)*
- `key R_z`: 关键在于 ·  días · 海上 ·  prover · ISK · 这个名字 ·  Resolution · 成立于  *(init: 人民检察院 · 最高人民法院 · 美发 ·  Publish ·  untrue)*
- `query S`:   · “ ·  " ·  pornstar · ventus · 慰 · \n · s  *(init: owns · boat · owner ·  blade · 柄)*
- `query S_z`: 病人 ·  Clothes · 自己是 ·  deadly · 适用范围 · 病人的 ·  motions · computer  *(init: Owner · Lord · owner · 把一个 · Pd)*
- `query R`: byname ·  atleast · 公司名称 · ogle · 把我的 · (( · iecie · atlan  *(init: 协调 · 把我的 ·  obs · verbs · 通讯员)*
- `query R_z`: byname · (pt · (( · 经营者 · (ct ·  Jac ·  MAS · 公司名称  *(init: attacks · Jack · 爱尔兰 ·  recurse · 本刊)*

**Top keys:**

-  (MPS III), also known as Sanfil⟪ippo⟫ syndrome,
- , but it's like one big, ongoing Out⟪lander⟫ movie or
-  referendum came just one week after Cyclone Narg⟪is⟫ left more
- 5% of the males I see.⏎⏎Title⟪ IX⟫ happened between
- ulsa, Okla.-based] Quik⟪Trip⟫ first started
-  gradually progresses toward dementia and paralysis.⏎⏎Pell⟪agra⟫: A
-  and resolving power of conventional methods such as pulsed⟪-field⟫ gel elect
-  stones (75%) are found in the sub⟪mand⟫ibular

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- civilian’ contractors. The Palan⟦qu⟧  →  ’ contractors. The Palan⟪qu⟫ero  (0.93, h1)
-  box for Centipede is maho⟦os⟧  →   Centipede is maho⟪os⟫ive  (0.95, h1)
-  Types of People You Meet On The Mon⟦on⟧  →   People You Meet On The Mon⟪on⟫.*  (0.97, h1)
-  Melissa ♥ Dog Lover ♥ Martin⏎   ⟦ ⟧  →   Fiery Cross by Diana Gab⟪ald⟫on  (0.90, h1)
-  belonged to the Catholic order of the Hier⟦onym⟧  →   the Catholic order of the Hier⟪onym⟫ites  (0.73, h1)
-  broadcast by a broadcasting station called Doord⟦ar⟧  →   by a broadcasting station called Do⟪ord⟫ar  (0.64, h1)

#### L15 kv0 c200 (head h3) — work 0.009, rate 0.571 | cos(k, init)=0.29, cos(q, init)=0.35, cos(k, q)=-0.11

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · …the ·  relent · (resultado · 版下载 · \t\t\t\t\r\n · 让广大 · ('<?  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n · …the ·         \r\n\r\n · 让广大)*
- `key S_z`: =\'"+ · (resultado ·  neighb ·  Seul · .Validation · .opendaylight · ywords · //*[  *(init: ková · .panel ·  DESCR · ’e · .Panel)*
- `key R`: 港币 ·  appr · \n   \n · \n      \n · \n                \n · artz · \n            \n · 日内  *(init: licity ·  "\\"" · 不调 · 洗衣服 · super)*
- `key R_z`: 港币 ·  appr · 專頁 · (pd · (records ·  προ · (messages · ('</  *(init: (label ·  Appliances · (Label · licity · (progress)*
- `query S`:   ·  " · “ · \n · . ·  pornstar · s ·  `"  *(init: .exports · .edu · {" ·  `" · 西斯)*
- `query S_z`:  instead · oured · 附属 · ester · 那就 · olated · 呼呼 · 轻量  *(init: .css · .exports · -packages ·  ==" · commands)*
- `query R`: 云峰 · \\u · webkit · :^ ·  *. · avi · ^. · 验  *(init: 膚 · 油然而 · xor ·  meanwhile · efully)*
- `query R_z`: 云峰 ·  *. · :^ · webkit · \\u · ^. ·  wanna · ська  *(init: 膚 ·  PANEL ·  ingestion · ='$ · 油然而)*

**Top keys:**

-  too but if you have a control over your server⟪,⟫ I will
- ⏎Backtesting and BackCasting are entirely different⟪ animals⟫. –
- . And junior tennis players who are barely a head⟪ taller⟫ than the
-  us to make our research more appealing to a broader⟪ audience⟫.⏎⏎
-  that Andre Ethier's defensive skills have been rapidly⟪ declining⟫. As
-  revisions, saying the “army found the appropriate⟪ path⟫” that
-  I'm currently taking it on days 5-⟪9⟫ as recommended
-  rate on opposite sides. Width variations along the body⟪ of⟫ a trace

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  12:42⏎never⟦ heard⟧  →  Backtesting and BackCasting⟪ are⟫ entirely  (0.19, h1)
- 30 in Atlanta and only two in⟦ St⟧  →   started building stores in St.⟪ Louis⟫ and  (0.52, h1)
- irium and stockholm syndrome would probably be⟦ among⟧  →   neurosis, delirium⟪ and⟫ stockholm  (0.15, h1)
-  since it involves a third party application,⟦ I⟧  →   this service, so I can⟪'t⟫ really  (0.17, h3)
-  said that the argument was made, but⟦ it⟧  →   said that the argument was made⟪,⟫ but  (0.11, h3)
-  can follow same process on any other client⟦ too⟧  →   same process on any other client⟪ too⟫.  (0.14, h3)

#### L15 kv0 c230 (head h0) — work 0.008, rate 0.429 | cos(k, init)=0.56, cos(q, init)=0.74, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`: 吕梁 ·  SpaceX · 万岁 · 民主党 · .debian ·  Zuckerberg ·  Smithsonian · 拘役  *(init: AFP ·  Conway · /AFP · ESPN ·  Thomson)*
- `key S_z`: 吕梁 ·  Maven ·  Pratt · LineWidth · 菅 ·  StringBuilder ·  Marshall · 落户  *(init: AFP ·  EMC · iš ·  physicists · 克力)*
- `key R`:  tarafından ·  specializing · ’S · -strokes · itat · 旗下 · -run · ovsky  *(init:  Incorporated · atar · Dem · 強調 · ofs)*
- `key R_z`: rats ·  wrote ·  specializing · 笔下 ·  UK ·  tarafından · -run · 鎮  *(init: 強調 · Dem ·  Incorporated · 笔下 ·  recommends)*
- `query S`:   · \n · . ·  " ·  pornstar · “ · s · 1  *(init: \n ·   ·  pornstar · opathy ·  ")*
- `query S_z`: 软件 · _JS · Button · JS · logger ·  Button · 推荐 ·  opc  *(init: logger ·  psychologist ·  maison · 心理学家 · scribe)*
- `query R`: fet · ply · ゃ · 伯乐 · Google · 龄 ·  Google ·  Reuters  *(init: 龄 · uvi · Google · 心理学家 · 厂商)*
- `query R_z`: Google ·  Google ·  psychologists · ゃ ·  Mozilla ·  John ·  Reuters · 有关部门  *(init:  Microsoft · Google · 厂商 ·  psychologists ·  psychologist)*

**Top keys:**

-  "free speech."⏎⏎⏎Yeah, seriously. Dead⟪spin⟫ compiled a
-  of foreign aid before being distributed.⏎⏎Human rights⟪ organizations⟫ and diss
-  Darren Tristano, executive vice president at Techn⟪omic⟫. "
-  again dominating the political conversation. The Social Science Research⟪ Council⟫’s Media
- 500). Nowhere does the National Safety⟪ Council⟫’s data
-  review is based on a retail copy provided by ID⟪W⟫ Games for
-  the degree that we have in medical technology,” said⟪ Moses⟫.Many of
-  from the proteostasis failure. ⏎⏎My⟪ group⟫ is interested

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  class schools," for example, Warren (⟦c⟧  →  s (2002⟪)⟫ show  (0.16, h0)
-  the degree that we have in medical technology⟦,”⟧  →   procedures and devices.⏎⏎M⟪oses⟫ says  (0.25, h0)
- Ori Shifrin/Israel Defense Forces⟦/F⟧  →   Ari Gross is The Times of⟪ Israel⟫'s  (0.51, h0)
- nogenus Gaojiashania⟦ by⟧  →  Recently, Rogov et⟪ al⟫.  (0.20, h2)
-  School of Hygiene & Tropical Medicine and⟦ the⟧  →   School of Hygiene & Tropical⟪ Medicine⟫ and  (0.19, h2)
- 500). Nowhere does the⟦ National⟧  →  0). Nowhere does the⟪ National⟫ Safety  (0.29, h2)

### L15 kv1

#### L15 kv1 c240 (head h4) — work 0.014, rate 0.453 | cos(k, init)=0.56, cos(q, init)=0.59, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\r\n\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n ·         \r\n        \r\n ·         \n        \n        \n · \x13 · \x19  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n · \t\r\n\t\r\n ·         \r\n\r\n ·                     \r\n)*
- `key S_z`: \t\t\t\t  ·  \xad ·             \n            \n · \x13 ·     \n    \n    \n · \t\t\t  ·  ま ·  وأ  *(init:  ici · \\">" ·  dua ·  zi · 現在)*
- `key R`: 以上 · 以上的 · 以下 · 以下是 · 捻 ·  dah · 以下的 · olec  *(init: (?) · 化物 · 或以上 · conde · 暮)*
- `key R_z`: 以下 · 以上 · 以上的 · 以下是 ·  dah · 以下的 · 不公平 · 捻  *(init:  veh · repeat · 博士学位 · 暮 ·  rockets)*
- `query S`:   ·  pornstar ·  " ·  Gundam · bilt · ventus · 慰 · “  *(init:   ·  pornstar · “ · enticator ·  ")*
- `query S_z`: 公元 · Bundes · 康德 · iembre · 稽 · 标点 · 北纬 · 贴图  *(init: 本质 ·  intimacy · 实务 · 实践中 ·  stride)*
- `query R`: 2 · 1 · 3 ·   · 0 · 6 · 4 · 四五  *(init: eni · 1 · reen · 2 · 三五)*
- `query R_z`: 2 · 1 · 四五 · ２ · 3 ·  № · ½ · 三四  *(init: eni ·  enlist ·  scoop · 的大海 · 最根本)*

**Top keys:**

- urbated beds is estimated at ca. 5⟪5⟫5 Ma
- ⏎⏎I measured my elbo height at 4⟪5⟫”. Without
-  Cowardice!!⏎⏎Saturday, November 1⟪2⟫, 
- The Associated Press⏎Published Sunday, May 1⟪1⟫, 
- paniment)⏎⏎Recording, download - 2⟪.⟫31
- . Results showed that, on average, 3⟪7⟫% of
-  sea level, covering an area of 5,⟪0⟫00
-  let loose a belch (at 3:⟪1⟫2 in

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  and I became a Youtube Partner in ⟦2⟧  →   using Youtube since 20⟪0⟫6  (0.90, h7)
-  during puberty (about 50 to⟦ ⟧  →   males during puberty (about ⟪5⟫0  (0.78, h7)
-  USA location's firewall & forward port ⟦3⟧  →   to open up port 3⟪3⟫8  (0.99, h7)
-  tall, leaving me with a difference of⟦ ⟧  →  ACK TV unit was 1⟪0⟫”  (0.43, h4)
-  from 1835 to ⟦1⟧  →   properties in Spain from 1⟪8⟫3  (0.73, h7)
- opes ranges from 1.1 to⟦ ⟧  →   endoscopes ranges from ⟪1⟫.  (0.68, h7)

#### L15 kv1 c27 (head h7) — work 0.014, rate 0.516 | cos(k, init)=0.46, cos(q, init)=0.36, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · …the · (resultado · 版下载 ·                     \r\n · #plt  *(init:   · “ ·  " · \n · ")*
- `key S_z`: 那時 · 為此 · =\'"+ · 對他 · iParam · 這時 · 还处于 · 這時候  *(init: "); · __) · }") · __; ·  suppress)*
- `key R`: 一并 · 将就 · Lik · 厲害 · eper · ampi · <fieldset · 把孩子  *(init: 乎 · ** · - ·  energetic · 纳斯)*
- `key R_z`: 将就 · <fieldset · 一并 · instant ·  ү · 厲害 · Lik · 对孩子  *(init:  padx ·  energetic · 巴塞罗那 · .pm · 我去)*
- `query S`:  pornstar ·   · ventus ·  " ·  `" · opathy · aray · .edu  *(init:  pornstar ·   · ventus · 慰 · 盛的)*
- `query S_z`: 中亚 ·  Canton · aray ·  SCSI · _stub · \\a · Politics · 附带  *(init: otify · ši · 慰 · dismiss · issippi)*
- `query R`: 精益求精 · 极富 · ushi · 附 · (** · (~ · я · هِ  *(init: iep · agog · hing · en ·  Energ)*
- `query R_z`: 极富 · 精益求精 · 相关联 · 附 · ([ · 金黄色 ·  sunk ·  (_)  *(init: iep ·  Nigerian · _typ ·  Energ ·  reservation)*

**Top keys:**

-  his two missing fingers, between his forefinger and⟪ his⟫ pinky
-  us!" were written in chalk on the side of⟪ one⟫ home.
- . This mush clogged the drill bit quickly,⟪ so⟫ I had
-  of relationships maintaining itself through cybernetic feedback,⟪ while⟫ institutions are
-  to join in the NATO build-up against Russia,⟪ announced⟫ it would
-  soldiers, its runway will be the longest in Colombia⟪ at⟫ 3
-  on Google, you'll find more options.⏎⏎⟪share⟫¦im
-  with your sysadmins about a VPN connection.⏎⏎⟪share⟫¦im

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  underdeveloped infrastructures, which also⟦ tends⟧  →   metrics. Sadly, this tends⟪ to⟫ happen  (0.66, h7)
-  past data does not give accurate prediction.⟦⏎⏎⟧  →  ⟪Take⟫ the  (0.76, h7)
-  also has about 15 transport planes⟦,⟧  →   only a few dozen helicopters,⟪ most⟫ small  (0.54, h7)
- 1st 2015.⟦⏎⏎⟧  →  ⟪This⟫ blog  (0.90, h7)
-  already deployed planes to Eastern Europe and ships⟦ to⟧  →   which has already deployed planes to⟪ Eastern⟫ Europe  (0.70, h7)
-  Action, activity and the chance to play⟦⏎⏎⟧  →  ⟪Say⟫ it  (0.89, h7)

#### L15 kv1 c109 (head h6) — work 0.010, rate 0.490 | cos(k, init)=0.51, cos(q, init)=0.75, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`: …), · …the · ?... · …I · 等多家 ·  unmist · …but · …]  *(init: …), · 两年来 · utam · urun · ucu)*
- `key S_z`: …), ·  Certainly ·  Possibly · 兩位 · 諸多 · 還要 · 較大 · 較高  *(init: utam · gregar · urun · ucu · ourcem)*
- `key R`: (! · 和最 · enny ·  sekali · mals · ... ·  (! · 及以上  *(init: ovich · -choice ·  [, · place · -third)*
- `key R_z`: (! · But · enny ·  BUT · mc · 和最 ·  (! ·  But  *(init: -choice · -third · ovich ·  [, · place)*
- `query S`:  pornstar ·   ·  " · ventus · \n · 感十足 · s · “  *(init:  pornstar ·   · \n ·  " · iams)*
- `query S_z`: 不能说 · 句话 · 花开 · 不会对 · 之力 · 走出了 · 个城市 · 走了  *(init: 醒来 ·  pornstar ·  america · 去往 · ularity)*
- `query R`:  typically ·  neither ·  several ·  basically ·  either ·  most ·  essentially ·  only  *(init:  any ·  similarly ·  several ·  generally ·  certain)*
- `query R_z`:  basically ·  typically ·  several ·  essentially ·  continually ·  most ·  neither ·  only  *(init:  any ·  several ·  generally ·  similarly ·  increasingly)*

**Top keys:**

-  United States, although the information provided here will no⟪ doubt⟫ benefit those
- ⏎⏎  • Hiya Claire, I am by⟪ no⟫ means well
- ⏎⏎1. Captain Trips (there's at⟪ least⟫ three;
-  is Ad Rank.⏎⏎Ad Rank goes into a⟪ handful⟫ of different
-  cyclone relief efforts into a propaganda campaign. In⟪ some⟫ cases,
-  last 30 years, but Americans are not⟪ necessarily⟫ healthier than
-  from groups whose life experiences and cultures are similar in⟪ many⟫ ways to
-  in front of me. The sport beats up a⟪ lot⟫ of players

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  • Hiya Claire, I am by⟦ no⟧  →  ya Claire, I am by⟪ no⟫ means  (0.74, h7)
-  before, including in a recent (and⟦ a⟧  →   made before, including in a⟪ recent⟫ (  (0.72, h4)
-  faster towards your meal with not one,⟦ but⟧  →   faster towards your meal with not⟪ one⟫,  (0.79, h4)
-  buy in a month?⏎Sometimes none⟦,⟧  →   buy in a month?⏎⟪Sometimes⟫ none  (0.91, h7)
-  industry (after health care), and directly⟦ or⟧  →  after health care), and directly⟪ or⟫ indirectly  (0.71, h7)
-  the questions seem much more fundamental, and⟦ much⟧  →  For me the questions seem much⟪ more⟫ fundamental  (0.91, h7)

#### L15 kv1 c45 (head h5) — work 0.010, rate 0.498 | cos(k, init)=0.48, cos(q, init)=0.74, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n ·         \r\n\r\n ·                     \r\n · \t\t\t\t\r\n ·         \r\n        \r\n · \t\r\n\t\r\n · \t\t\n\t\n ·         \n        \n        \n  *(init: \r\n\t\t\r\n ·         \r\n\r\n · …the ·                     \r\n · \t\t\t\t\r\n)*
- `key S_z`:                     \r\n · 还可以在 · .Validation · \t\t\t\t\t\r\n ·         \r\n        \r\n · _Result · \twin · #for  *(init: ()+" ·  Deleg ·  \n            \n ·  degrad · 還能)*
- `key R`:  \n            \n · \n                        \n · aja · .• · 前述 ·   \n    \n · ause ·             \n\n  *(init:  \n            \n ·  $($ · unday ·  ('$ · 前述)*
- `key R_z`:             \n\n · .• ·                 \n\n ·  \n            \n · -finals ·  adhes · aja · 歡迎  *(init: 機器人 ·  adhes · .ec ·  subtotal · 看图)*
- `query S`:   · \n ·  " · . · “ ·  pornstar ·  `" · .edu  *(init: 感十足 · lest · .${ · olda ·  )*
- `query S_z`:  regenerated ·  regener ·  Practical ·  resolved ·  leftover · 留给 ·  relocated ·  regenerate  *(init:  Configur · agul ·  decomposition ·  regenerate ·  Carm)*
- `query R`: \x1f · änn · \xadt ·  impe ·      \n\n · \x1c · ALLENG · ء  *(init:  \n            \n · \n   \n · &eacute · ukka · ackle)*
- `query R_z`: \x1f · _ENGINE ·  Kale · .Keys · 第九章 ·  impe · 及時 · 滿意  *(init: 盡快 ·  HOM · 該如何 · 為你 · &eacute)*

**Top keys:**

-  money will find its way into local economies as well⟪,⟫ which generates
-  year) or even first base.⏎⏎That being⟪ said⟫, James
-  Some encouraging signs that people are beginning to realize this⟪,⟫ even on
-  US forces to operate from bases in the two countries⟪.⟫⏎⏎V
- .⏎⏎"People don't search Youtube for veteran info⟪,"⟫ said Carey
-  and recurrent upper respiratory and ear infections. People with⟪ MPS⟫ III may
-  our research more appealing to a broader audience.⏎⏎⟪“We⟫’re interested
-  sending 200 Canadian military trainers to Ukraine⟪.⟫⏎⏎The

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  mild dysostosis multiplex, which⟦ refers⟧  →   or mild dysostosis multip⟪lex⟫,  (0.30, h5)
-  political plane, seems evident; much,⟦ however⟧  →   even on the political plane,⟪ seems⟫ evident  (0.08, h4)
- ⏎⏎⏎I've been meaning to write this⟦ post⟧  →  ⟪Wednesday⟫,  (0.86, h5)
-  Mental Illness⏎⏎by the late Carl⟦ C⟧  →  ⟪Thursday⟫,  (0.85, h5)
-  In particular, there is strong evidence of⟦ a⟧  →   is growing consensus that supermass⟪ive⟫ black  (0.25, h5)
-  in Nursing and the Factors Which Affect⟦ Them⟧  →  ⟪@⟫article  (0.89, h5)

### L19 kv0

#### L19 kv0 c206 (head h3) — work 0.017, rate 0.401 | cos(k, init)=0.78, cos(q, init)=0.92, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  spanking · ('^ ·  Barcl ·  Markus · 隊長 · 連載 · _FEED · .titleLabel  *(init:  Rowe · openh · %^ · 床位 · walking)*
- `key S_z`: 轉換 · .piece · 考入 · ('^ · Reviewed ·  moveTo ·  titleLabel ·  CHAPTER  *(init: 床位 · .press · walking · 轉換 ·  Committee)*
- `key R`: edly · 和处理 · /rem · Jwt · uas · -taking · /re · TOT  *(init: edly · ** · /rem · 和处理 · ible)*
- `key R_z`: Jwt · TOT · edly · 电站 · uas · /search · SIG · stp  *(init: Jwt · weigh · stp · 电站 · 的两)*
- `query S`:   ·  pornstar ·  " · “ ·  `" · ventus · \n · .edu  *(init:   ·  pornstar ·  " · “ · \n)*
- `query S_z`: 布的 · 分布式 · omba · 养的 · 配的 · 動的 ·  Distributed · 装的  *(init:  pornstar · .exports · 去吧 · ventus · orative)*
- `query R`: 屆 · 届 · 堂的 · 堂 · ад · 算是 · 枝花 · agement  *(init: 新篇章 · 阑 · 睫 · iland · .att)*
- `query R_z`: 屆 · 堂的 · 届 · 'un · 年左右 ·  Mou ·  conference · .screen  *(init: 新篇章 · .Bar · 'un · 睫 · 阑)*

**Top keys:**

-  on it if it was a production server.)⏎⏎⟪share⟫¦im
- ipede of his opponent looking to remove all the⟪ segments⟫ of it
-  app. Martell TV looks like a real TV⟪ guide⟫, with
-  opposite sides. Width variations along the body of a⟪ trace⟫-making individual
-  formatting cover letter ymca. Big ten a⟪ formatting⟫ cover letter
- 2,000 to take military training course⟪⏎⏎⟫With the
-  on Google, you'll find more options.⏎⏎⟪share⟫¦im
-  sections are to be found below the Section 4⟪ extract⟫.⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .⏎⏎Sacrifices - section⟦ by⟧  →  esse. Details of the individual⟪ sections⟫ are  (0.21, h3)
-  the project. To change the data provider⟦,⟧  →   To change the principal investigator,⟪ contact⟫ us  (0.36, h3)
- ellar⏎⏎Iberian Settlement of Pu⟦ig⟧  →   la Murtra and Puig⟪ Cast⟫ellar  (0.54, h3)
- attings cover letter ymca of⟦ formatting⟧  →   the managerial information about your formatting⟪ cover⟫ letter  (0.19, h3)
- . 43 pages.⏎Ac⟦ademic⟧  →   Compartmentalization⏎⏎Academic⟪ article⟫⏎  (0.76, h3)
-  you need, at what frequency.⏎⏎⟦share⟧  →  ⏎⏎Other suggestions?⏎⏎share⟪¦⟫im  (0.42, h3)

#### L19 kv0 c138 (head h1) — work 0.014, rate 0.515 | cos(k, init)=0.06, cos(q, init)=0.09, cos(k, q)=-0.15

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n ·         \r\n        \r\n ·                     \r\n ·         \n        \n        \n · \t\t\n\t\n  *(init: . ·   · \n · esis · ertype)*
- `key S_z`: \t\t\t\r\n · \t\t\t\t\r\n · 而且也 · 他们还 ·         \r\n        \r\n · \t\t\t\t\t\r\n · 很显然 · ‘s  *(init: esis · 成份 · ITED · ited · theses)*
- `key R`: ”… · ″ · \n                        \n ·  …. · \n   \n · \n                    \n ·  \xa0 · thus  *(init: 地道 · asti ·  either · 姊妹 · eking)*
- `key R_z`: ”… ·  …. · ″ · 人可以 · >'); · …. · >To · .Con  *(init: 地道 · PAR · asti ·  Sleeve · 姊妹)*
- `query S`:   ·  " ·  pornstar · “ · \n · . · s ·  `"  *(init:   · \n · . · \n\n ·  ")*
- `query S_z`:  alongside · -selling ·  ''); · 生动的 ·  []) ·  ".", · 环球 · ears  *(init: .) · `). · ） · ]); · ）、)*
- `query R`: \xading · adi · f · 马可 · asel · — · opic · ‑  *(init: 中心等 · 调查显示 · -du · 李小 · .ico)*
- `query R_z`: 学生对 · _ITEMS · _prom · adi · 一直都在 · '])[ · 马可 · .Hidden  *(init: 李小 · 严重的 ·  AuthService · ptoms · RN)*

**Top keys:**

-  as well as desserts," Tristano says.⟪ "⟫Overall,
-  as salaries, utilities, taxes and insurance. However⟪,⟫ labor times
-  is going to be disrupted under the Uranus transit⟪.⟫ Therefore a
-  who you have to get approvals from.⏎⏎Q⟪:⟫ So where
-  automatically make one supportive of students or their communities,⟪ but⟫ it seems
- 's right it's definitely along this lines.⏎⏎⟪   ⟫ I've
-  responsibility to pay its share.⏎⏎Beyond this though⟪,⟫ Yes supporters
- ) or even first base.⏎⏎That being said⟪,⟫ James L

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  do that", "it makes no sense⟦"⟧  →   hero would never do that",⟪ "⟫it  (0.25, h1)
-  body of water is a valid one,⟦ it⟧  →   from a contaminated body of water⟪ is⟫ a  (0.26, h1)
-  and far between, but were just enough⟦ to⟧  →   between, but were just enough⟪ to⟫ keep  (0.33, h0)
-  options -- I could be wrong, but⟦ I⟧  →   a third party application, I⟪ think⟫ it  (0.29, h1)
- , the refectory, the kitchen⟦ and⟧  →   refectory, the kitchen⟪ and⟫ other  (0.15, h2)
-  Some people with MPS III have short stature⟦,⟧  →   with MPS III have short stature⟪,⟫ joint  (0.22, h3)

#### L19 kv0 c71 (head h1) — work 0.014, rate 0.431 | cos(k, init)=0.64, cos(q, init)=0.68, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · .TextInput · ].' · 版下载 ·  PBB ·         \r\n\r\n · ・・・・ · 繼續閱讀  *(init: CONF · -relative ·  Rel · 类推 · 延)*
- `key S_z`: \tnames · .TextInput · スピ · _BU · .Dependency · 掃描 · 的時間 · _PICK  *(init: 类推 · CONF ·  referral · Stopping ·  combin)*
- `key R`: én · 具体来说 · \\( · 万人民币 · <span ·  complic · atted · \\[  *(init: 具体来说 · 落的 · uent ·  OMAP · 即日起至)*
- `key R_z`:  complic · 普陀 · (require ·  ψ · <span ·  unsubscribe ·  Vé ·  ξ  *(init:  OMAP · 具体来说 · .from · 五一 ·  Caj)*
- `query S`:  " ·   ·  pornstar · “ · \n · . · {" · opathy  *(init: . ·  " ·   ·  pornstar · :)*
- `query S_z`: 交通大学 · 我的朋友 · aison ·  Garage · 推荐使用 ·  شركة ·  legend · 叫我  *(init:  Garage · 交通大学 · 月刊 · 講座 · 動力)*
- `query R`: 《 ·  《 · {" ·   · \xa0 ·  " · … · 〈  *(init: 綴 · 〈 · 《 · 心地 · aksi)*
- `query R_z`: {" ·  《 · 《 ·  " · [[ · 〈 · 品种 ·  {"  *(init: 綴 · aksi ·  SB · 餐飲 · anut)*

**Top keys:**

-  attributed to the meniscate ichnogenus⟪ Nen⟫oxites
-  -- Recent acquisitions between major players such as Speedway,⟪ Hess⟫, Sun
-  is the attraction for you in starting new companies like⟪ Cent⟫ice?
- 222 Experimental Molecular Biology II⏎⏎M⟪OL⟫20
-  found this adjustable A-Frame leg set, called⟪ GAL⟫ANT.
-  competitive junior tennis. Former world number 1,⟪ Lindsay⟫ Davenport
- O)- The idea came up after interviewing the artist⟪ Teresa⟫ López for
-  says Darren Tristano, executive vice president at⟪ Techn⟫omic.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . The INSEKT bureau +WORK⟦ from⟧  →   $140⏎⏎C⟪ubby⟫ inspiration  (0.74, h3)
-  southern Siberian Platform as the ichn⟦ogen⟧  →  iscate ichnogenus⟪ Nen⟫ox  (0.62, h1)
- Tulsa, Okla.-based⟦]⟧  →   major players such as Speedway,⟪ Hess⟫,  (0.11, h1)
-  an interview with the artist, blogger and⟦ reporter⟧  →  's Box Score [ES],⟪ Arn⟫aldo  (0.21, h1)
- I can't pick just one. Anything⟦ by⟧  →   fan-girl point of view,⟪ Kas⟫ie  (0.69, h3)
-  2020 will raise less⟦ than⟧  →   networks.⏎⏎Heath:⟪ Gary⟫ Johnson  (0.24, h1)

#### L19 kv0 c205 (head h1) — work 0.013, rate 0.428 | cos(k, init)=0.69, cos(q, init)=0.63, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`:  skillet · 水族 · 血管瘤 · 党风 · 民主党 · 匹克 · 黄牛 · 球蛋白  *(init: 冶 · 宫 · 公会 · 国税 · 千秋)*
- `key S_z`: 血管瘤 · uib · 党风 · 水冷 ·  banker · 文学院 · 核电 ·  librarian  *(init: 公会 · uke · 政治家 ·  philosopher · monary)*
- `key R`: jal · ette · ([- · oline · 和蔬菜 · elly · н · -shaped  *(init: lda · frog · smith · etro · anned)*
- `key R_z`: ([- · /A · jal · playlist · /client · _search · -shaped · 头条  *(init:  mache · 阵地 ·  damaging · frog · lda)*
- `query S`:   ·  " · “ · \n · . ·  pornstar ·  `" · ventus  *(init:   ·  " ·  pornstar · “ · .)*
- `query S_z`: zg ·  lemma ·  '] ·  '); ·  '. · QUARE · lemma · ircular  *(init: 控股 · ingham ·  draggable · ernational · 乳头)*
- `query R`: ＾ · ague · abay · ustria · ::- · iche · ό · abby  *(init: ustria · 腹 · 白血 · upon · agi)*
- `query R_z`: ＾ ·  bureau · 哈尔滨市 · .EN ·  tue · ustria · .un · jó  *(init:  finance · ustria · 腹 · 财务 · Finance)*

**Top keys:**

-  do something.⏎⏎Before a battle, he ultimately⟪ po⟫isons the
- ser have fueled speculation about where growth--both through⟪ M⟫&A and
- venous treatment. After the acute phase has significantly⟪ quiet⟫ed,
-  asked.⏎4. Nominate 10⟪ bloggers⟫.⏎
-  as pulsed-field gel electrophoresis (⟪PF⟫GE)
-  like ‘do you want to transfer more powers from⟪ Westminster⟫ to the
- ⏎⏎Never go through cash for pointless supplies that you⟪ donor⟫ actually requires
- . Democracy, of course, only works with a⟪ virt⟫uous people

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .⏎⏎The gnome player is bouncing back⟦ and⟧  →  .⏎⏎The gnome player is⟪ bouncing⟫ back  (0.59, h1)
-  all come to love? The only teen⟦y⟧  →   to love? The only teen⟪y⟫,  (0.42, h1)
-  Answers 9⏎⏎up vote 2⟦ down⟧  →  9 Answers 9⏎⏎up⟪ vote⟫   (0.86, h1)
-  in a recent (and a second not⟦-so⟧  →  , it's not exactly an⟪ insane⟫ argument  (0.72, h1)
- Ymca formatting cover letter and more⟦ b⟧  →   we and personal life. B⟪ brut⟫us  (0.58, h1)
-  can get the resolution of a 1⟦0⟧  →   take a 10 meg⟪apixel⟫ photo  (0.38, h1)

### L19 kv1

#### L19 kv1 c49 (head h5) — work 0.011, rate 0.590 | cos(k, init)=0.17, cos(q, init)=0.09, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n · (resultado · …the · 版下载 ·  relent · ('<? ·         \r\n\r\n  *(init: \r\n\t\t\r\n · =<? · 黎 · _usr · 也是十分)*
- `key S_z`: 让广大 · 有了很大的 · 當初 · //*[ · “When · 并不代表本网 · ywords · …the  *(init:  Tips · .Toggle · 的几率 · 黎 · リス)*
- `key R`: \n                \n · \n      \n · ”… · \n            \n · \n   \n · \n                        \n · \n                    \n · ledo  *(init: feder · .TryParse · ivals · doğan · /TR)*
- `key R_z`: (customer · (records · (audio · .You · (job · (ticket ·  προ ·  vibrating  *(init: 的影響 · 增收 · .should · feder · 清脆)*
- `query S`:   ·  " · “ · \n · . ·  pornstar ·  `" · {"  *(init:  Cosby ·  pornstar · 国税 ·  salope · roupon)*
- `query S_z`:  '-- · __(' · $', ·  ': ·  __(' · ela ·  {" ·  {'  *(init: _gpio · avorite · 油气 ·  gai ·  refill)*
- `query R`: isa · ague · avu · –– · :... · 雅安 · ottes · .  *(init:  hint · ________________________________________________________________ ·  avis · 关节炎 ·  sided)*
- `query R_z`: isa ·  Covent · -indent ·  − · 为什么会 · (dead · 雅安 · ––  *(init:  hint · ________________________________________________________________ · 关节炎 · _attr ·  avis)*

**Top keys:**

- . trades, order book dynamics?⏎⏎When you⟪ answer⟫ those question
- _Imap library too but if you have a⟪ control⟫ over your
-  sold up being for weeks.⏎⏎A couple of⟪ beginner⟫ exercises for
-  city who you have to get approvals from.⏎⏎⟪Q⟫: So
- ⏎⏎share¦improve this answer⏎⏎Both your⟪ outbound⟫ firewall/router
-  male and female soldiers.”⏎⏎Rabbi Eli⟪ Sad⟫an
-  back, and Other Words - Nigel Volokh⟪ Nap⟫pe Number
-  lithotripsy before endoscopic removal. Most⟪ stones⟫ can be

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  price intelligence from 1 month ago.⟦⏎⟧  →   are entirely different animals.⏎⟪ ⟫ •  (0.57, h5)
-  from Source account to Target account.⏎⟦ ⟧  →  AP too.⏎  ⟪4⟫.  (0.76, h5)
- istic culture, and myriad potential victims.⟦⏎⟧  →   as an easy mark.⏎⟪ ⟫ •  (0.61, h5)
-  person to any more risk than regular day⟦-to⟧  →   to any more risk than regular⟪ day⟫-to  (0.89, h5)
-  wing. He'd show me, step⟦ by⟧  →  . He'd show me,⟪ step⟫ by  (0.98, h5)
-  the movements that take you forward, step⟦ by⟧  →   movements that take you forward,⟪ step⟫ by  (0.96, h5)

#### L19 kv1 c205 (head h7) — work 0.011, rate 0.483 | cos(k, init)=0.64, cos(q, init)=0.60, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar · ,', · ,", · ventus · .*) · \\"", ·  terrains · ;',  *(init: \r\n\t\t\r\n ·         \r\n\r\n · ・・・・ · (resultado · 的事情了)*
- `key S_z`:  '.', ·  terrains · >>() ·  §§ ·  '*', ·  '.') · ,', · 這句話  *(init: 的景象 · ()," · '),' · ")," · ,'')*
- `key R`: 的身 · 末年 · 往来 · atically · entially · AMPLE · ue · urdy  *(init: ue · 髦 · asctime · 羞 ·  jen)*
- `key R_z`: caler · 的身 ·  Iber · urdy · 末年 · 往来 · hdr · 为  *(init: 顯得 · asctime · /grpc · ue · 母子)*
- `query S`:  pornstar · ventus · .edu ·  " ·   · theless · “ · .gov  *(init:  pornstar ·   · ventus · .edu · theless)*
- `query S_z`: 点了点头 · BOSE · uisine · ogenesis · ovement ·  Peripheral · urement · 手术治疗  *(init:  heroine · theless · 浓郁的 · 宽敞 · 损害赔偿)*
- `query R`: thus · ictions · 't · egy · isz · enspiel · ecd ·  ―  *(init: .edu · た · ustum · istische · 胀痛)*
- `query R_z`: thus · 't · ictions · then ·  mascara · (o · 鋼鐵 · 堪称  *(init: 胀痛 · 他们也 · istische · FOR · た)*

**Top keys:**

-  Bertran Nicolau, on the old house of⟪ Ça⟫ Murtra
- , culturally derived needs and he saw these as being⟪ economics⟫, social
-  30 years and his sons have been working⟪ haag⟫andsons
-  CMU legal, may specify whether a project-specific⟪ terms⟫ of use
-  your blog?⏎⏎Carlos Antonio Otero (CA⟪O⟫)- The
-  on presidential elections, how fundraising is affected by new⟪ technologies⟫, and
-  hole in the floor. Around a corner and –⟪ parts⟫ of the
- IFE. 43 pages.⏎Academic⟪ literature⟫ review⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Paper FIN 571 Guillermo Furniture⟦ Store⟧  →   Essay⏎⏎Guillermo Furniture Store⟪ Concepts⟫ Paper  (0.82, h7)
- inces We are not of the computers of⟦ our⟧  →   letter ymca of our⟪ judgments⟫.  (0.85, h7)
-  buy in a month?⏎Sometimes none⟦,⟧  →   buy in a month?⏎⟪Sometimes⟫ none  (0.88, h7)
-  practices and story and got to talk to⟦ John⟧  →   Oak Island, NC. John⟪ Haag⟫ has  (0.37, h7)
- ," for example, Warren (cited⟦ in⟧  →   Inner-City Schools⏎⏎Dar⟪ling⟫-H  (0.38, h7)
- . Somebody must’ve seen the fire yet⟦.⟧  →   behind her.⏎Think.⟪ Somebody⟫ must  (0.40, h7)

#### L19 kv1 c58 (head h6) — work 0.010, rate 0.436 | cos(k, init)=0.56, cos(q, init)=0.61, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`: Cascade · iasco · District · _suite ·  squadron ·  cascade · 大隊 ·  district  *(init: _phrase ·  vak · .Branch · 幌 · 秧)*
- `key S_z`: Cascade ·  squadron · Compound · _folder · ateau ·  famiglia · 菌株 · _suite  *(init:  CHUNK · 药房 ·  valley ·  jersey · _phrase)*
- `key R`: টি · let · 出身的 · /company · ipel · etto · (s · oriously  *(init: টি · 状 · 子里 · let · -wide)*
- `key R_z`: _name · let · টি ·  besar · /movie · 作家 · /group · 内向  *(init: let · টি · 評 · 子里 · 群)*
- `query S`:   ·  " · \n ·  pornstar · . ·  playable · “ · ability  *(init: 这样的一个 · 我们这个 · 这样一个 · 这么一个 · 一个重要)*
- `query S_z`:  sebuah · 所在的 · 一个简单的 · 一个新的 ·  misplaced · etical ·  participating ·  alphabetical  *(init: 一个重要 · 这样一个 ·  sebuah ·  mù · income)*
- `query R`: 一个国家 · 一座 · 门派 · 了一座 · 刊物 · 一块 · 支部 · 诗集  *(init: 家族 · 岗位 · 架空 · 家族的 · 口袋)*
- `query R_z`: 一座 · 一个国家 · 门派 · 一块 · 了一座 · 培训班 · 刊物 · ungalow  *(init: 岗位 · 家族 · 家族的 · 一座 · 节目)*

**Top keys:**

-  provides both an overview and context for the currently selected⟪ dataset⟫. It
- :11⏎⏎    So far, the weakest⟪ book⟫ in the
-  Prime Minister Harper describes Canada as a “warrior⟪ nation⟫” and
-  model the look on Pandora, which is a music⟪ app⟫. Mart
-  very long legs underneath.⏎⏎I chose a TV⟪ unit⟫ - the
-  reviewer for. You can see opinions of the same⟪ game⟫ from other
- ⏎⏎Why Indian Idol 4 is such a compelling⟪ show⟫⏎⏎Let
- 5%) are found in the submandibular⟪ gland⟫ duct with

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- oxites from the Khatyspy⟦t⟧  →  aran Khatyspyt⟪ Formation⟫ of  (0.63, h5)
-  finish this one as it did the other⟦ four⟧  →   book in the series. This⟪ book⟫ dragged  (0.32, h7)
-  how he would be able to save his⟦ furniture⟧  →   ideal location for Guillermo’s Furniture⟪ Store⟫ to  (0.30, h6)
-  it can connect to the current source I⟦map⟧  →   Imap to another Imap⟪ server⟫ can  (0.42, h6)
-  1837), the mon⟦est⟧  →   of Barcelona. The monest⟪ary⟫ belonged  (0.85, h6)
-  We knew we had a way to make⟦ spect⟧  →   it does: Make spectrom⟪eters⟫ using  (0.50, h7)

#### L19 kv1 c226 (head h5) — work 0.010, rate 0.474 | cos(k, init)=0.58, cos(q, init)=0.68, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`: 伯 · 柳 ·  John · 平 · 氏 · bus ·  bis ·    *(init: \r\n\t\t\r\n ·         \n        \n        \n · \t\r\n\t\r\n · \t\t\n\t\n · \t\t\t\t\r\n)*
- `key S_z`: north ·  công · ič · 金鱼 ·  Lynn ·  Morris ·  north · (([  *(init: .tolist ·  Bert ·  lem · ])- · 也具有)*
- `key R`: 等人 · 等人的 ·  Jr · 为首的 · 'S · ’S · owski · ureau  *(init: feder · ureau ·  Jr · ael · -J)*
- `key R_z`: 等人 · 等人的 · 为首的 · 以南 · -Ch ·  Senior · -designed · .authService  *(init: -J · 私人 · 找寻 · 不二 · 忠)*
- `query S`:  pornstar ·  " · bilt · “ ·   · heimer · opathy · ventus  *(init: bilt · bell · 疣 ·  Wars ·  pornstar)*
- `query S_z`: jamin ·  vintage ·  approximation ·  Rental · 文人 ·  dinner ·  Benjamin ·  rental  *(init:  elast · 疣 ·  Abel · robat · 墨尔本)*
- `query R`: bane · -API · 白居易 ·  fart · quests · 时任 · ()\\ · -national  *(init: bane · ype · 子和 · 政治家 ·  david)*
- `query R_z`: 白居易 ·  david · -API · 蒋介石 ·  bez ·  Jobs ·  Arcade ·  fart  *(init:  david · Carlos · 蒋介石 ·  Fisch · 政治家)*

**Top keys:**

-  in the 1980’s. Hamilton⟪ Moses⟫ analyzed the
- , is located in Oak Island, NC. John⟪ Haag⟫ has been
- ⏎⏎As the production began with Mark Anthony (David⟪ Morris⟫sey)
-  venture funding⏎⏎A Q & A with founders David⟪ Brady⟫, Fitz
-  and elsewhere at that time. American anthropologist Ruth⟪ Benedict⟫ helped develop
- , Senior Editor/Tobacco, CSP⏎⏎Jim⟪ Fisher⟫ (C
- .”⏎⏎Zionist Union parliament member Merav⟪ Michael⟫i attending
- ” or “Environmental Studies.”⏎⏎Colonel Ross⟪ Erm⟫el,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 041085.⏎⟦APA⟧  →  520.⏎AMA⟪ Johnson⟫ JR  (0.49, h6)
-  in three dimensions.⏎⏎PIC BY TY⟦LER⟧  →   in Washing D.C, Tyler⟪ Ard⟫ and  (0.97, h6)
- 't pick just one. Anything by Kas⟦ie⟧  →   point of view, Kasie⟪ West⟫ because  (0.93, h5)
-  it in a way that was interpretable⟦,”⟧  →  980’s. Hamilton⟪ Moses⟫ analyzed  (0.85, h6)
-  energetic we get to meet Julius Caesar (⟦David⟧  →   began with Mark Anthony (David⟪ Morris⟫sey  (0.74, h7)
-  funding⏎⏎A Q & A with founders⟦ David⟧  →   by:⏎⏎  • David⟪ Brady⟫,  (0.85, h6)

### L23 kv0

#### L23 kv0 c39 (head h2) — work 0.013, rate 0.588 | cos(k, init)=0.26, cos(q, init)=0.12, cos(k, q)=+0.40

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · …the · (resultado ·  relent · \t\r\n\t\r\n · ywords  *(init: 让广大 · .Documents ·  irres · 版下载 ·  indx)*
- `key S_z`: 有了很大的 · \t\t\t\t\r\n · \r\n\t\t\r\n · …the · 让广大 ·  tremendously · ywords · \t\t\t\t\t\r\n  *(init: 没有什么 ·  embodiments · 一致认为 · 大多數 · 的大好)*
- `key R`: ”; ·  ((' · ”… · =""></ · 】, · ://% · ).</ · \n                \n  *(init: DITION · 的原因是 · 任何东西 · 和第 · 做任何)*
- `key R_z`: ”; · (Account ·  ((' ·  INFORMATION · (edges · (job · (customer · (Session  *(init: 的原因是 ·  tumble · 任何东西 · 的一步 · 与新)*
- `query S`:  pornstar · opathy · theless · \n · hood ·   · ventus · .edu  *(init: achen · udu ·  Cumberland · ensible ·  ourselves)*
- `query S_z`: 并不能 · Though ·  Perhaps · Perhaps ·  measure · -making ·  Fortunately · making  *(init: achen · 在很大程度上 · 很大程度上 ·  recommends · 没有什么)*
- `query R`: ]& ·  enthus · 或未 · )& · ikan · 专项行动 · 年度的 · }&  *(init: 规定的其他 · 部就 · 因此而 · anaan ·  anybody)*
- `query R_z`: 年度的 · ]& · 专项行动 · recogn · 只是想 ·  BDS · (itr · 取款  *(init: .returnValue ·  anybody · 的局面 ·  anyone · 的原因是)*

**Top keys:**

-  casting"...and your point being? Just glimpsing⟪ over⟫ your link
-  tough to do, and no harmful changes is determined⟪.⟫ gyno
-  method is not practical, then follow the below steps⟪.⟫⏎⏎You
-  out of Norway was interested in distribution in North America⟪.⟫ In addition
-  we haven’t begun to investigate that yet.⏎⏎⟪“These⟫ tools could
- Ymca formatting cover letter and more billy⟪ f⟫uccillo
-  to interpretation of such ichnofabrics.⏎⏎⟪Most⟫ biot
-  robian's free will to be restored does exist⟪.⟫ This could

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  that covers different market cycles.⏎ ⟦ •⟧  →   different market cycles.⏎ ⟪ •⟫ What  (0.98, h2)
- . I loved it. ⏎8⟦.⟧  →   loved it. ⏎8⟪.⟫ What  (0.80, h2)
-  have to get approvals from.⏎⏎Q⟦:⟧  →   get approvals from.⏎⏎Q⟪:⟫ So  (0.92, h2)
-  running vs. competing.⏎⏎Heath⟦:⟧  →  . competing.⏎⏎Heath⟪:⟫ It  (0.81, h2)
-  to be sold up being for weeks.⟦⏎⏎⟧  →   sold up being for weeks.⟪⏎⏎⟫A  (0.83, h2)
-  haven’t begun to investigate that yet.⟦⏎⏎⟧  →   begun to investigate that yet.⟪⏎⏎⟫“These  (0.80, h2)

#### L23 kv0 c238 (head h2) — work 0.010, rate 0.423 | cos(k, init)=0.62, cos(q, init)=0.42, cos(k, q)=+0.62

**Lens reads (trained; init in parentheses):**

- `key S`:  John ·  scho ·  Wer · \r\n\t\t\r\n ·  lyc ·  scri ·  Gra ·  Brun  *(init:  Morgan ·  Knight ·  knight ·  Mayer ·  Babylon)*
- `key S_z`:  Gra ·  France ·  gra ·  PARIS ·  scho ·  vos ·  Nicht · 根本就是  *(init:  Merk ·  judgment ·  justified ·  Morgan ·  Knight)*
- `key R`:  Jr · 等人 · 等人的 · chner · 或其 · 和他的 · imson · 先生在  *(init: itating · lah · 此项 · spots · antly)*
- `key R_z`:  Christian · 教授 · 等人的 · 等人 ·  libc · iParam · xm · ’in  *(init:  tz · _pll · itating ·  Brigham · iParam)*
- `query S`: 奈何 · plevel · opsis · 袍 · 庶 · verse ·  Mercer · 陷  *(init:  Riley ·  rh · 芙 ·  nymph ·  Syr)*
- `query S_z`: 大概就是 · plevel · 陈晓 · .shell · 可能就是 ·  cortes · 歷程 ·  spectacles  *(init:  nymph ·  simpl ·  Merk ·  Syr ·  Riley)*
- `query R`: 个人或 · 从其 · angep ·  summed · uteur · forth · zens · zag  *(init:  tră · 之父 ·  Rett · _t · ütz)*
- `query R_z`: _no ·  summed ·  adjusted · Arial ·  From · _obj · -pin · 金錢  *(init: .get · ,j · _streams · _t ·  tribes)*

**Top keys:**

-  Neurological Annual Meeting in Washing D.C, Tyler⟪ Ard⟫ and the
-  of like Pandora, but for video sharing," said⟪ Carey⟫ Martell
- ⏎⏎comments (7)⏎⏎  • Hiya⟪ Claire⟫, I
-  it's about who plays hard and applies themselves,"⟪ Jed⟫norow
-  Ramirez's fielding issues, but few realize that⟪ Andre⟫ Ethier
-  several representatives over the phone, I was told by⟪ Fred⟫ (8
-  in the 1980’s. Hamilton⟪ Moses⟫ analyzed the
-  introduction, Hussain brought on the first contestant -⟪ Kul⟫deep Singh

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  are entirely different animals. –  Shel⟦agh⟧  →   different animals. –  Shel⟪agh⟫ Jan  (1.00, h2)
-  menus, toys, etc.," says⟦ Darren⟧  →   toys, etc.," says⟪ Darren⟫ Tr  (1.00, h2)
-  or “Environmental Studies.”⏎⏎Colonel⟦ Ross⟧  →  Environmental Studies.”⏎⏎Colonel⟪ Ross⟫ Erm  (0.99, h2)
-  energetic we get to meet Julius Caesar (⟦David⟧  →   get to meet Julius Caesar (⟪David⟫ Calder  (0.81, h2)
- Youtube just changed their layout again," said⟦ Carey⟧  →   changed their layout again," said⟪ Carey⟫.  (0.87, h2)
-  an "LAN IP Address" – ⟦ Matt⟧  →  LAN IP Address" – ⟪ Matt⟫ Jun  (1.00, h2)

#### L23 kv0 c70 (head h2) — work 0.010, rate 0.572 | cos(k, init)=0.23, cos(q, init)=0.08, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`: \t\t\t\t\r\n · …the · \r\n\t\t\r\n ·         \r\n\r\n ·  understandably ·                     \r\n ·  relent ·  thankfully  *(init:  Sally · 天元 · CTL ·  Dul · atura)*
- `key S_z`:  luckily · 他一直 ·  seemed ·  helped · 根据需要 · 了一般 ·  proche · (details  *(init: -town · 发展成为 · styl · -front ·  '/',)*
- `key R`: ).</ · .). · ached ·  McCart · ).( · 。. ·  {}). · 之为  *(init: gether · ーズ · agers ·  otherwise · ibrary)*
- `key R_z`: 都没 · ).( · PKG · >To · .). · _ERRORS · ).</ ·  )(  *(init: ibrary · .square · 访 · .copy · 今天)*
- `query S`:   · \n · “ ·  " · . · s · " ·  “  *(init: ly · ature · ately · tro · mary)*
- `query S_z`:  {}). · 虽然 ·  along ·  though · though · 与其 · 却 ·  while  *(init: -front · -pressure · 压力的 · -treated · Pressure)*
- `query R`: ‑ ·  them ·  ___ ·  *. · • · amina · ...). · ").  *(init:  behalf · 如下 · /to · sy · asel)*
- `query R_z`: "). ·  *. · '). ·  them · pac · \tError · • · 都能看到  *(init: sy · -striped · 这几 · /to · these)*

**Top keys:**

-  common transformation and you will utilise the brighter muscle groups⟪ while⟫ losing g
- , having their software hacked or be given viruses,⟪ being⟫ 'kn
-  efficient but was also effective in reducing errors and costs⟪ while⟫ significantly increasing
-  interdisciplinary scientific. Blending style requirements can be sent⟪ from⟫ us in
- ⏎  • The location is conducive to crime,⟪ due⟫ to its
- ⏎⏎Long lines formed in front of government centers,⟪ where⟫ minusc
- , whereas large stones are first broken into smaller pieces⟪ by⟫ laser lith
-  US’s only other close ally in the region,⟪ under⟫ the pretext

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  starting in the same time frame, they⟦ were⟧  →   the same time frame, they⟪ were⟫ able  (0.97, h2)
- while on vacation. Finally, tourists are⟦ often⟧  →   vacation. Finally, tourists are⟪ often⟫ less  (0.96, h2)
- . The flighty mood of the opening⟦ is⟧  →   flighty mood of the opening⟪ is⟫ gone  (0.99, h2)
- Increased behavioral deterioration occurs and the person may⟦ be⟧  →   deterioration occurs and the person may⟪ be⟫ believed  (0.98, h2)
-  their software hacked or be given viruses,⟦ being⟧  →   hacked or be given viruses,⟪ being⟫ '  (0.97, h2)
-  manufacturing process was not only efficient but was⟦ also⟧  →   was not only efficient but was⟪ also⟫ effective  (0.96, h2)

#### L23 kv0 c127 (head h2) — work 0.008, rate 0.427 | cos(k, init)=0.43, cos(q, init)=0.46, cos(k, q)=+0.55

**Lens reads (trained; init in parentheses):**

- `key S`: \x19 ·  Eck · 7 ·  PT · 8 · 九年级 · ½ · 。  *(init: ULE · 胤 · 角 · 舵 · 1)*
- `key S_z`:  Eck · ½ · 多年来 ·  Several · \x19 ·  ہیں · 不多 ·  €  *(init: ULE · 基石 · inales · -target · 树立)*
- `key R`: ″ · ️ · 0 · 或以上 · つ · 5 · teen · een  *(init: ️ · itude · egrity · bao · alfa)*
- `key R_z`: ″ · つ ·  trong · 曹 ·  async · -sided · -legged · .zero  *(init: 拿著 · bao · _dataframe · 效益 · async)*
- `query S`:   · \n · “ ·  " · . ·  “ · : · \n\n  *(init: uta · 芝 · aba · “ · utas)*
- `query S_z`: 伍 ·  Isles · UNDLE · 营造出 ·  Listed ·  listed · tus ·  rocky  *(init: uta · aba · utas · 背包 · UTA)*
- `query R`:  three ·  two · 叁 · 5 · -Pack · 这样的 ·  seperate · -legged  *(init: 5 · 9 · 7 · 6 · ones)*
- `query R_z`:  three ·  two · two · 叁 · -Pack · -legged ·  trois · 提供一个  *(init: One ·  One · ota · 5 ·  one)*

**Top keys:**

- the USA is 26th out of ⟪3⟫6 ranked
- .⏎⏎I measured my elbo height at ⟪4⟫5”.
-  and see what we have in this box of ⟪8⟫ bit themed
-  over the phone, I was told by Fred (⟪8⟫66
-  and I don't ovulate till after day ⟪2⟫0.
- ailash let loose a belch (at ⟪3⟫:1
-  power makes him vulnerable, not his age.⏎⏎⟪3⟫37
- 2010⏎⏎For Tvisha - ⟪2⟫nd Grade

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  let loose a belch (at ⟦3⟧  →   a belch (at ⟪3⟫:  (0.98, h2)
-  doesn't help that the Dodgers are ⟦2⟧  →   help that the Dodgers are ⟪2⟫nd  (0.92, h2)
-  20 degrees with a mere ⟦3⟧  →  0 degrees with a mere ⟪3⟫0  (0.92, h2)
-  Serralada de Marina Park, ⟦3⟧  →  ada de Marina Park, ⟪3⟫0  (0.97, h2)
-  income would soar and increase more than ⟦4⟧  →   soar and increase more than ⟪4⟫0  (0.95, h2)
-  requirements can be sent from us in ⟦4⟧  →   be sent from us in ⟪4⟫5  (0.92, h2)

### L23 kv1

#### L23 kv1 c19 (head h4) — work 0.013, rate 0.470 | cos(k, init)=0.81, cos(q, init)=0.37, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  ================================================= · TODO · &apos · ✨ ·  Ã · Ã ·  ': · 😉  *(init:  Ã · ，《 · ':'' · Ã ·  =================================================)*
- `key S_z`:  ================================================= · &apos · TODO · Ã ·  signalling ·  Readonly ·  :", ·  ':  *(init: '][' · Ã · 』『 · 、『 ·  <!--)*
- `key R`:  Taman · lotte · (@ · خ · ization · /@ · TODO · itie  *(init: TODO · ️ · aschen · 而在于 · ope)*
- `key R_z`: (@ ·  Taman · /@ · -linux ·  Ave · _split · ה · jum  *(init: TODO · /@ · (@ · _split · NET)*
- `query S`:  pornstar · ventus ·   · ^) · .edu · “ ·  `" ·  "  *(init:  pornstar · ventus · opathy · enticator ·  Gundam)*
- `query S_z`:  :] · --) · ^) · backs · 远了 · 坚强 ·  pornstar · resents  *(init:  pornstar · orative · enticator · 感十足 · endorf)*
- `query R`: \n · \n\n · " · ' ·  might ·  (** · 無比 · ”  *(init:   · " · inov · $ · -)*
- `query R_z`: \n · " ·  might · ' · \n\n · 無比 · 情節 · 水性  *(init: " · $ · DUCT · 相适应 · Ticks)*

**Top keys:**

-  St. Louis. The different counties and incorporated areas⟪ …⟫ everyone had
-  I think it would be less secure of all options⟪ --⟫ I could
-  looking like someone was torturing him slowly - which⟪ might⟫ just have
-  the NBA were a quasi-governmental agency. Wait⟪ ...⟫⏎⏎Are
-  military honors, his heroism, his big accomplishments⟪ --⟫ building planes
-  that there weren't serious women runners in my day⟪--⟫which is
-  Kasie West because I LOVE all of her books⟪ :)⟫⏎5
-  It is also the shortest of all. One that⟪ could⟫ feel like

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  it would be less secure of all options⟦ --⟧  →   be less secure of all options⟪ --⟫ I  (0.99, h6)
-  impart the most common transformation and you will⟦ utilise⟧  →   most common transformation and you will⟪ utilise⟫ the  (0.99, h6)
-  also the shortest of all. One that⟦ could⟧  →   shortest of all. One that⟪ could⟫ feel  (0.99, h6)
-  account and speed of your net, it⟦ may⟧  →   speed of your net, it⟪ may⟫ take  (0.99, h6)
- .-based] QuikTrip first started⟦ building⟧  →   Francisco or Seattle, try building⟪ [⟫a  (0.21, h4)
-  the LACK TV unit was 1⟦0⟧  →  bo height at 45⟪”.⟫ Without  (0.79, h4)

#### L23 kv1 c164 (head h6) — work 0.011, rate 0.451 | cos(k, init)=0.67, cos(q, init)=0.35, cos(k, q)=+0.74

**Lens reads (trained; init in parentheses):**

- `key S`: ✨ · .website ·  Swinger ·  😀 ·  ================================================= · 😉 · IDEO · aleigh  *(init:  😀 · .website · 😉 · ':'' · aleigh)*
- `key S_z`: .website · 怎麽 · 官方网站 ·  ================================================= · 可能會 ·  ############################################################################ ·  ################################ · avorites  *(init: 可能會 · .website · 可能会有 ·  :", · 連載)*
- `key R`: ン · ي · ehme · cules · cule · andel · quare · 不必要  *(init: andel · evo · 所称 · “ · alt)*
- `key R_z`: ン · cules · ehme · cule · ي · quare · 有多个 · 不必要  *(init: EVENT · evo · alt ·  Guinea · 所称)*
- `query S`: ISIS · earable · IDEO · 行政拘留 · ellular · adelphia · ablish · zbollah  *(init:  McKay · #%% ·  Hayward ·  Chiara · ':'')*
- `query S_z`:  ================================================= ·  ################################ · 行政拘留 · 刊物 ·  apparatus · _colour ·  ------------------------------------------------ · &apos  *(init: 連載 ·  😀 · IPHER · TEGER ·  McKay)*
- `query R`: quare · dj · ी · ived · laus · ization · ize · 多亩  *(init: \n\t\t\t\t\n · \n                        \n · \n                    \n · EVER · ehme)*
- `query R_z`: dj · quare · ी · 不讲 · ization · 就不会 · IZED · latest  *(init: hips · EVER · allery ·  Played · 会得到)*

**Top keys:**

- 0s or 50s.⏎Increased⟪ behavioral⟫ deterioration occurs
-  formatting cover letter ymca. Big ten a⟪ formatting⟫ cover letter
-  would be to just set up port forwarding on the⟪ USA⟫ router to
-  dataset to browse. If you don't see the⟪ overview⟫, click
- th out of 36 ranked nations):⏎⏎⟪December⟫ 2
-  theory. Malinowski suggested that individuals have certain⟪ physiological⟫ needs and
- 2005⏎According to this piece the⟪ Washington⟫ Post avoided
-  free mobile application to allow Youtube and users to create⟪ customized⟫ television-style

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  fault.⏎⏎The scene during which the⟦ protagonist⟧  →  ⏎⏎The scene during which the⟪ protagonist⟫ goes  (0.89, h6)
-  or 50s.⏎Increased⟦ behavioral⟧  →  50s.⏎Increased⟪ behavioral⟫ deterioration  (1.00, h6)
-  these plans come the suitable materials to be⟦ utilized⟧  →   come the suitable materials to be⟪ utilized⟫ and  (0.92, h6)
-  by EMP blasts, or other electronic or⟦ machinery⟧  →   blasts, or other electronic or⟪ machinery⟫ related  (0.99, h6)
- :⏎⏎Dataset Overview and Statistics⏎⏎The⟦ dataset⟧  →  Dataset Overview and Statistics⏎⏎The⟪ dataset⟫ overview  (0.70, h6)
- 89 (RDC) on your⟦ USA⟧  →   set up port forwarding on the⟪ USA⟫ router  (0.54, h6)

#### L23 kv1 c35 (head h6) — work 0.009, rate 0.500 | cos(k, init)=0.29, cos(q, init)=0.11, cos(k, q)=+0.65

**Lens reads (trained; init in parentheses):**

- `key S`:  B · 工 ·  b ·  F · 税 ·  f · ic · ч  *(init:  bac ·  canv · 王大 · 欠 ·  bam)*
- `key S_z`: 点小 · 胸 · 税 ·  Law · 果 · 人就 · .move · 中人  *(init:  canv ·  bam · 欠 ·  bac ·  hinge)*
- `key R`: gary · anned · otropic · -called · ylum · yla · iest · 下同  *(init: adians · 遐 · 十九 · 拉克 · standing)*
- `key R_z`: anned · gary · 風水 · ylum · 核电站 · cart · yla ·  Has  *(init: adians · 十九 ·  pays · 斗志 ·  stupid)*
- `query S`:   · \n · . · p · - · ( ·  " · /  *(init: psc · 昌 ·  bac · OSC ·  canv)*
- `query S_z`: box · 工作 · Move · 胸 · ع · 水 · 坐 · .move  *(init: -exc ·  unst ·  Hose ·  gyr ·  canv)*
- `query R`: ’t · -of · 's · 't · ings · ularity · ’s · opia  *(init: ake · alled · uous · us · es)*
- `query R_z`: ’t · -of · 't · opia · -and · case · ularity · shops  *(init:  Fired · ake · uous · OnError · ify)*

**Top keys:**

- ⏎⏎(2) combine 3 months forecasting and⟪ back⟫casting(reverse
-  second, none of his legacies meant anything in⟪ post⟫-independence
-  national currency.⏎⏎Alex Salmond argues that a⟪ post⟫-independence
- ivary duct. The blockage gives rise to⟪ back⟫-up of
-  correspondent.⏎⏎A male soldier from the co-ed⟪ Car⟫acal
-  on that Server.⏎⏎Thanks in advanced!!⏎⏎⟪share⟫¦im
-  article:⏎Negotiations between Fitzgerald and the⟪ Post⟫ resulted in
-  All the programs were broadcast by a broadcasting station called⟪ Do⟫ordar

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  with all her friends from school!⏎⏎⟦Get⟧  →   her friends from school!⏎⏎⟪Get⟫tin  (0.99, h6)
- .⏎⏎Alex Salmond argues that a⟦ post⟧  →  Alex Salmond argues that a⟪ post⟫-in  (0.97, h6)
-  most identify with?⏎The shy,⟦ book⟧  →   with?⏎The shy,⟪ book⟫ nerd  (0.99, h6)
-  even while searching.⏎⏎Gyno nipples⟦ fat⟧  →   every weight is gyno nipples⟪ fat⟫ inverted  (0.78, h6)
-  none of his legacies meant anything in⟦ post⟧  →   his legacies meant anything in⟪ post⟫-in  (0.99, h6)
- 't actually meet any of these people,⟦ of⟧  →   meet any of these people,⟪ of⟫ course  (0.94, h6)

#### L23 kv1 c157 (head h6) — work 0.009, rate 0.435 | cos(k, init)=0.31, cos(q, init)=0.42, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`: . · \n · ) · 0 · quad · 2 · ou · olog  *(init: &r ·  Molina ·  Huck · rq · 小胖)*
- `key S_z`: quad · qual · login ·  colon ·  qualifier · qing · fam · seq  *(init: rq · ī · Br ·  housed · &r)*
- `key R`:  circon · 服务等 · adays · 费等 · सा · ayaan · angan · 最是  *(init: \xa0 · <?> · ishly · 你放心 · 、“)*
- `key R_z`: =query · सा ·  worden ·  Seasons · (second ·  determined · ayaan ·  circon  *(init: }, ·  The · }. · <?> · 自得)*
- `query S`:   · \n · . · 清泉 · uku · .edu · ^) · \n\n  *(init: 疏 · gur · 宿 · 削 · 仓)*
- `query S_z`: igon · 죽 · `\\ · fam · ucket · 垮 · 清泉 · 学者  *(init: oliv · 下属 · OL · farm · CTX)*
- `query R`: vez · inaire · ? · ### · ENTIAL ·  niz · enties · ع  *(init: \n\n · #### · osz · ### · ocio)*
- `query R_z`: ENTIAL · TEXT · 寄语 · vez · 爱美 · inaire · .Source ·  niz  *(init: \n\n · ))). · ocio · osz · uvres)*

**Top keys:**

- iscate ichnogenus Nenoxites.⟪⏎⏎⟫A similar
-  okay : Action, activity and the chance to play⟪⏎⏎⟫56
-  by new technologies, and how these issues impact democracy⟪.⟫ Ciara
- 2,000 to take military training course⟪⏎⏎⟫With the
-  are primarily servants, not receivers of public benefits.⟪⏎⏎⟫Most of
-  immersive theatre and the rallies that have dominated modern politics⟪.⟫⏎⏎I
-  veganism past animals alone? I think so.⟪⏎⏎⟫In full
-  science by showing us the inner workings of our brains⟪⏎⏎⟫The incredible

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  but it seems like an important prerequisite.)⟦⏎⏎⟧  →   success often seems quite limited.⟪⏎⏎⟫In  (0.40, h6)
-  soupy sediment as they extracted nutrients.⟦⏎⏎⟧  →   sediment as they extracted nutrients.⟪⏎⏎⟫We  (0.48, h6)
-  to get home upgrades in the process.⟦⏎⏎⟧  →   home upgrades in the process.⟪⏎⏎⟫And  (0.41, h6)
-  backwards with regard to the First Amendment.⟦⏎⏎⟧  →   surrounding the incident being investigated.⟪⏎⏎⟫Mr  (0.34, h6)
-  human liberation and racial and social justice.⟦⏎⏎⟧  →   and racial and social justice.⟪⏎⏎⟫L  (0.45, h6)
-  and Communications” or “Environmental Studies.”⟦⏎⏎⟧  →  ” or “Environmental Studies.”⟪⏎⏎⟫Colon  (0.45, h6)

