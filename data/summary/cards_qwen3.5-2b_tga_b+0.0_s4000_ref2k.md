# Stage 4 Unit Cards: Qwen/Qwen3.5-2B — `tga_b+0.0_s4000_ref2k`

Frozen pre-norm SiLU DGA (NoPE), 64 held-out DCLM docs. Each featured unit shows its S-lens & R-lens weight reads (trained vs. ICA init, with cosines in the residual metric), its top key firings `⟪ ⟫`, and its top attention events `⟦query⟧ → ⟪key⟫`.

## Per-layer population summary (student forward pass)

| layer | firing rate (z > b) | key PR | work PR |
|---|---:|---:|---:|
| L3 | 0.524 | 31.5 | 33.1 |
| L7 | 0.505 | 31.4 | 35.7 |
| L11 | 0.514 | 37.3 | 38.1 |
| L15 | 0.521 | 35.4 | 37.3 |
| L19 | 0.501 | 36.1 | 33.1 |
| L23 | 0.507 | 31.8 | 34.5 |

## Featured units (top by work share per KV head)

### L3 kv0

#### L3 kv0 c124 (head h0) — work 0.028, rate 0.549 | cos(k, init)=0.08, cos(q, init)=0.22, cos(k, q)=+0.45

**Lens reads (trained; init in parentheses):**

- `key S`:  Blowjob ·  pornstar · 返回顶部 · amaha · NASDAQ · 有下列情形之一的 ·  handjob ·  shemale  *(init:  meaningless · 和实践 · Agen ·  succeeds · 不成)*
- `key S_z`: ATABASE ·  ADVISED ·  Shemale · .scala ·  shemale · ATAR ·  Blowjob ·  cumshot  *(init:  meaningless · /action ·  succeeds · 来回 ·  Finally)*
- `key R`: —or · 的道 · 撬 ·  avail · 掰 · 一个重要 · —not · 因为其  *(init: Agen · oth · 榕 · 集中 · 另一半)*
- `key R_z`: 的道 · 的手 · 撬 · 的头 · 協會 ·  avail · 的手臂 · _d  *(init: 榕 · Agen ·  Brazilian ·  NVIDIA · 集中)*
- `query S`:  pornstar ·  Blowjob · 另行通知 ·  dicks · 协会会长 · xAA · 本报讯 ·  salope  *(init: 重于 · acto · 谓 · 也是一种 ·  deci)*
- `query S_z`: .setScene · TexImage ·  xnxx · 賭 · 預估 · 圖片來源 ·  dicks · 另行通知  *(init:  deci · (pl · 即为 · 重于 · 也是一种)*
- `query R`: ings · 人意 · -h · aghan · /f · -up · , · ort  *(init: 突然出现 · " · 所称 · "" · 一个好的)*
- `query R_z`: -h · 人意 · glise ·  allotted · aghan · +x · (x · 的那  *(init:  REAL · 突然出现 · Lf · _documents ·  LOW)*

**Top keys:**

- act the established bureaucratic and ideological state.⏎⏎Div⟪ination⟫ of Temp
-  and thinking about taking over the counter items to boost⟪ fertility⟫.⏎⏎
- . When Uranus strikes you know it! In⟪ astrology⟫ Uranus
-  have any sense for what a reasonable goal for a⟪ candidate⟫ in a
-  would be to find ways to move low-level school⟪ employees⟫ through rigorous
- 't get this. Fitz made accommodations with the other⟪ reporters⟫ in the
- 4⏎⏎Sisterhood of the World Bloggers⟪ Award⟫⏎⏎I
-  decades of debate and proselytizing about e⟪-learning⟫ we are

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of the males I see.⏎⏎Title⟦ IX⟧  →   males I see.⏎⏎Title⟪ IX⟫ happened  (0.67, h0)
-  facial features, a large head (macro⟦ceph⟧  →  , a large head (macro⟪ceph⟫aly  (0.93, h0)
-  cocktail. The main protein (ovalbum⟦in⟧  →  . The main protein (oval⟪bum⟫in  (0.62, h0)
-  having abrogated the defendants Sixth Amendment⟦ rights⟧  →   abrogated the defendants Sixth⟪ Amendment⟫ rights  (0.31, h0)
-  serious complexes in males.⏎⏎deca⟦ cycle⟧  →   in males.⏎⏎deca⟪ cycle⟫ results  (0.31, h0)
-  higher education experiencing it’s own groundhog⟦ day⟧  →   education experiencing it’s own ground⟪hog⟫ day  (0.77, h0)

#### L3 kv0 c237 (head h2) — work 0.027, rate 0.479 | cos(k, init)=0.14, cos(q, init)=0.20, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`: 感十足 · 吸睛 · itus · istro · {" · IANA · cco · "".  *(init:  lenght · 建平 · 筆 ·  impro · 威)*
- `key S_z`: istro · "". · aston · inker · uji · ander · ELA · anders  *(init: 建平 ·  lenght ·  LENGTH ·  phases · irii)*
- `key R`: 您可能 · 璋 · .hom · 撬 · ": ·  Rout · inh · 和刘  *(init: eau · 布伦 · 尽了 · 尽 ·  impro)*
- `key R_z`: .hom · ecc · 您可能 · 和刘 · 撬 · 璋 · 市人民政府 · ,path  *(init: eau ·  vino ·  improvement · (QWidget · (['/)*
- `query S`:   · \n · 1 · 2 · \n\n · 0 · 5 · 4  *(init: \n ·   · \n\n · . · rama)*
- `query S_z`:  が · \ta ·  có ·  FOR ·  на ·  OF · ５ ·  ON  *(init: awning · 得住 · inston · ving · akat)*
- `query R`: 、“ · /of · ’ll · ”: · &T · sic · ？” · tok  *(init: stro · ↓↓ ·  evidence ·  implies · 不好看)*
- `query R_z`: schools · tok · &T · var · 、“ · Xi · &S · ″  *(init:  We ·  Research · Research · We · 我们与)*

**Top keys:**

-  terms of tax breaks, and here's why:⟪⏎⏎⟫Tax dollars
- 2,000 to take military training course⟪⏎⏎⟫With the
- Why Indian Idol 4 is such a compelling show⟪⏎⏎⟫Let me
-  that you simply can't find in any other place⟪.⟫⏎⏎Following
- 11 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  can track down the fitting materials to sort it out⟪.⟫ In the
-  he is causing you to be for someone else.⟪⏎⏎⟫To comprehend
-  deeper to find the real problems affecting the Dodgers.⟪⏎⏎⟫While it

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- opolysaccharidosis type III⟦ (⟧  →  accharidosis type III⟪⏎⏎⟫M  (0.88, h2)
-  weaving, grain milling and metal working.⟦ ⟧  →  tra and Puig Castellar⟪⏎⏎⏎⟫The  (0.29, h2)
-  questioning the press about leaking to the press⟦ -⟧  →   the First Amendment into sharp conflict⟪.⟫ Fitzgerald  (0.13, h2)
- nogenus Nenoxites.⏎⏎⟦A⟧  →  ogenus Nenoxites.⟪⏎⏎⟫A  (0.52, h2)
-  who were responsible for his troubles.⏎⏎⟦The⟧  →  Guillermo Furniture Store⟪ Essay⟫⏎⏎  (0.21, h2)
-  be sold up being for weeks.⏎⏎⟦A⟧  →  ca cycle results boldenone⟪⏎⏎⟫An  (0.17, h2)

#### L3 kv0 c47 (head h3) — work 0.026, rate 0.437 | cos(k, init)=0.01, cos(q, init)=-0.07, cos(k, q)=-0.76

**Lens reads (trained; init in parentheses):**

- `key S`:   ·  ( · 6 · ( · 3 · 0 · 5 · 7  *(init: 火烧 · ekan · akat · inka · oop)*
- `key S_z`: _Content · 同行 · 平民 · _Valid · 我方 · 逐一 ·  leg · об  *(init:  quantity · mentioned · ekan ·  Screening · Status)*
- `key R`: ？ · ‑ · ?\\ · 自然 · ！ · teste · \\" · 命  *(init: 均匀 · IVED · lots · 上加 ·  contamin)*
- `key R_z`: ・ · \t\r\n · 吉祥 · ernote · _CMD · 私募 ·         \r\n        \r\n · _LANGUAGE  *(init: 均匀 · IVED · _environment · _quality ·  contamin)*
- `query S`: amaha · :The ·  Www ·  “[ · ?... ·  POLITICO · ’T · 有下列情形之一的  *(init: aji · 暂无 · 幸 · Lastly · oral)*
- `query S_z`: "One · “One · “In · 'We · ?... · “All · :The ·  Www  *(init: 暂无 · 很强的 · 之乐 ·  ✔ ·  Rally)*
- `query R`:  over · 气和 · fully ·  that · 论坛上 · ‘s · atively · xp  *(init: 良多 ·  Dart ·  extern · <¦im_end¦> · 发自)*
- `query R_z`: .segment · _over · Over ·  over · 气和 ·  Over ·  everytime · :left  *(init:  Dart · 良多 · Functions · 每张 ·  Sign)*

**Top keys:**

-  than many others⏎⏎Severely Obese Male⟪⏎⏎⏎⟫The USA
- It seems simple enough. Should Scotland be an independent⟪ country⟫? Yes
- ⏎⏎Why Indian Idol 4 is such a compelling⟪ show⟫⏎⏎Let
-  Windows Server 2003 on my network⟪.⟫ But what
-  Feb 4th, 2021⟪⏎⏎⟫0:
- ⏎⏎Referendum likely to solidify junta's power⟪,⟫ as more
- Originally posted in May of 2015⟪⏎⏎⟫From the
- In Puerto Rico, the art blogs have become vital⟪ spaces⟫ of discussion

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Martell Brothers Studios⏎Martell Brothers⟦ Studios⟧  →  ell TV", a free mobile⟪ application⟫ to  (0.10, h0)
- . The explanation I came with is that⟦ I⟧  →   "right choices" about my⟪ story⟫.  (0.10, h0)
-  paint to stop dribbles during stormy⟦ climate⟧  →   How to Pep up Your Ro⟪ofs⟫?  (0.10, h1)
-  you write an undergraduate with our premium college⟦ need⟧  →  Formatting cover⟪ letter⟫ y  (0.13, h2)
-  only time I have broken any bones in⟦ my⟧  →  2)⏎⏎Dear Tvisha⟪,⟫⏎⏎  (0.06, h2)
-  eventual murder of Caesar. Hytner⟦’s⟧  →  an production at the Bridge⟪ Theatre⟫,  (0.10, h0)

#### L3 kv0 c221 (head h2) — work 0.023, rate 0.470 | cos(k, init)=0.05, cos(q, init)=0.07, cos(k, q)=-0.07

**Lens reads (trained; init in parentheses):**

- `key S`: 感十足 · 吸睛 · cco · ithub · ander · itus · 番外 · IANA  *(init:  ourselves · 族 · 我们必须 ·  Fuss · LES)*
- `key S_z`: istro · "". · ander · venture · UX · slides · 之感 · 幽默  *(init:  ourselves · 我们必须 · 全社会 · ゼル · aware)*
- `key R`: 您可能 · 璋 · 而出 · 市人民政府 · inh · 撬 · hto · }:  *(init:  our · Our ·  ourselves ·  Our · iamo)*
- `key R_z`: 您可能 · 市人民政府 · 璋 · 和刘 · ecc ·  vik · (am ·  Lith  *(init: Our ·  our ·  Our ·  under ·  Under)*
- `query S`:  salope ·  Blowjob ·  pornstar · NASDAQ ·  gangbang · 立即下载 ·  creampie · buquerque  *(init:  Institutes ·  ourselves · .edu · angers · piring)*
- `query S_z`:  salope ·  gangbang · 低調 · 圖片來源 · 立即下载 · 寐以求 · 綜合報導 ·  strapon  *(init:  rejoice ·  Institutes · Sortable · 鲜美 · TCP)*
- `query R`: , · -in · /m · /f · -h · /h · —not · -up  *(init: 他们可以 · worth ·  worth ·  themselves · 当他们)*
- `query R_z`: -in · /m · -h · /f · /h · َه · (S · (R  *(init: 专家表示 ·  worth · 村村 · 他们可以 · 千万不能)*

**Top keys:**

- Why Indian Idol 4 is such a compelling show⟪⏎⏎⟫Let me
-  terms of tax breaks, and here's why:⟪⏎⏎⟫Tax dollars
-  that you simply can't find in any other place⟪.⟫⏎⏎Following
- 2,000 to take military training course⟪⏎⏎⟫With the
-  can track down the fitting materials to sort it out⟪.⟫ In the
-  deeper to find the real problems affecting the Dodgers.⟪⏎⏎⟫While it
- 11 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  Paradox of Professionalism in Inner-City Schools⟪⏎⏎⟫Darling

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- -destructs during fierce climate conditions, for⟦ example⟧  →   during fierce climate conditions, for⟪ example⟫,  (0.66, h2)
- 30 years if losing but remember a⟦ powerful⟧  →   Rival and Chest Lift surgery⟪.⟫ In  (0.12, h2)
- R. Porrofatto said...⏎⏎⟦Spin⟧  →  R. Porrofatto said⟪...⟫⏎⏎  (0.24, h2)
-  spinal cord (central nervous system).⏎⏎⟦People⟧  →   cord (central nervous system).⟪⏎⏎⟫People  (0.36, h2)
-  and passionate fisheries. Fish Watch is the⟦ place⟧  →  Tag Archives⟪:⟫ local  (0.10, h2)
-  necessarily assure you the correct prediction.⏎⏎⟦Understanding⟧  →  its to your Moon and Venus⟪.⟫ Exactly  (0.06, h2)

### L3 kv1

#### L3 kv1 c196 (head h7) — work 0.024, rate 0.491 | cos(k, init)=0.21, cos(q, init)=-0.01, cos(k, q)=+0.38

**Lens reads (trained; init in parentheses):**

- `key S`:   ·  " · \n · . · " · ** · s · {"  *(init:  pornstar · ubuntu · 感十足 · iewicz · Ubuntu)*
- `key S_z`:  "** · /" · )^ ·  "# · "— · (" · ("-- · isations  *(init: NotFoundException · NotFound · ubuntu · Ubuntu ·  handjob)*
- `key R`: 或多个 · ?" · 是一些 · /from ·  crt · ____ · ,:] · ्रा  *(init: 这可能是 · 可能是因为 · 该产品 · 隔绝 ·  anth)*
- `key R_z`: ,tmp ·  Fot · 의 · ्रा · ,:] · =my ·  Kont ·  crt  *(init: 样品 · 这可能是 · 等相关 · 可采用 · 隔绝)*
- `query S`:   · \n · 1 · 2 · 0 · \n\n · 3 · 4  *(init:  diarr ·  filib ·  enraged · indsay ·  Employ)*
- `query S_z`: \tIt · \x06 ·  на · \ta · \tthe ·  On ·  You · .It  *(init:  Ebola ·  conquist ·  enraged · 梅毒 ·  Employ)*
- `query R`: sic · 、“ · sat · tok · tero · /of · sus · sil  *(init: rata · ocene · ancer · atted · pery)*
- `query R_z`: schools · tok · "/ · sat · sus · sil · sung · 人为  *(init: 世纪的 · ocene · 儿歌 · 冷漠 · rata)*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
- ⏎⏎Saturday, November 12, 2⟪0⟫05
-  science by showing us the inner workings of our brains⟪⏎⏎⟫The incredible
- iberation Veganism September 3, 2⟪0⟫10
-  okay : Action, activity and the chance to play⟪⏎⏎⟫56
-  terms of tax breaks, and here's why:⟪⏎⏎⟫Tax dollars
-  too little past data does not give accurate prediction.⟪⏎⏎⟫(1
- 11 Oct / Nov 2009⟪⏎⏎⟫Pin It

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  relationship between the degree of genetic similarity and⟦ the⟧  →   precisely defined, the relationship between⟪ the⟫ degree  (0.21, h7)
-  to determine the professional values of nurses and⟦ the⟧  →   {Professional Values in Nursing and⟪ the⟫ Factors  (0.30, h7)
- s.⏎Increased behavioral deterioration occurs and⟦ the⟧  →  ⏎Increased behavioral deterioration occurs and⟪ the⟫ person  (0.55, h7)
-  costs would decrease significantly.⏎⏎Overall,⟦ the⟧  →   decrease significantly.⏎⏎Overall,⟪ the⟫ company  (0.21, h7)
-  in anthropological study. He thought that⟦ the⟧  →  ological study. He thought that⟪ the⟫ various  (0.19, h7)
-  to 1.3 millimeters.⟦ The⟧  →  , rod-like optical device.⟪ The⟫ outside  (0.28, h7)

#### L3 kv1 c187 (head h6) — work 0.021, rate 0.621 | cos(k, init)=0.08, cos(q, init)=0.09, cos(k, q)=-0.07

**Lens reads (trained; init in parentheses):**

- `key S`: amaha · :The · .gov · ’T ·  POLITICO ·  ohio · [url · 'https  *(init: /common · 久的 · engo ·  Horton · 好事)*
- `key S_z`: amaha ·  ohio · DECLARE ·  Raqqa · .sha · Ljava · erokee · 'https  *(init: /common · 久的 · 定期 · izarre · COMM)*
- `key R`: ‘s ·  thats · atively · fully ·  flo ·  that ·  over · xp  *(init: ич · 和最 · engo · latt · 性地)*
- `key R_z`: Compet ·  thats · Xem · Ком · .credit ·  flo · (scene ·  Compet  *(init: ич · engo · 和最 · latt · 类型的)*
- `query S`:   · \n · 1 · 2 · 0 · , · 。 · .  *(init: trie · eus ·  seldom · precated ·  alas)*
- `query S_z`: \tthat ·  That · \tIt · \tThe ·  From ·  que ·  ، ·  When  *(init: precated ·  (-- · ,% · ticks ·  alas)*
- `query R`: 、“ · +) · 。) · /: · 人为 · ？） · -) · /)  *(init:  own ·  see ·  \n    \n ·  Own · call)*
- `query R_z`: /: · 人为 · 陆 · llu ·  ) · /) · sung ·  ،  *(init: call ·  see ·  Birth · 同龄 · 盼)*

**Top keys:**

-  the motivation of the girls is immense.”⏎⏎L⟪ior⟫a M
-  harmful changes is determined. gyno nipples fat inverted⟪ Ag⟫gravated
-  your sister in high school, btw.⏎⏎D⟪egg⟫jr said
-  went for less money. Even using Chin-lung⟪ Hu⟫ would be
- ” or “Environmental Studies.”⏎⏎Colonel Ross⟪ Erm⟫el,
-  TYLER ARD/CATERS NEWS: The⟪ Pref⟫rontal
-  press about leaking to the press - and especially P⟪inc⟫us -
- , and Other Words - Nigel Volokh Nap⟪pe⟫ Number:

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . The main protein (ovalbumin⟦),⟧  →   great cocktail. The main protein⟪ (⟫oval  (0.92, h6)
-  of the religious women’s movement Emuna⟦,⟧  →  Liora Minka,⟪ the⟫ head  (0.26, h6)
-  the 38th Canadian Brigade Group⟦,⟧  →  Colonel Ross Ermel,⟪ a⟫ commander  (0.23, h6)
- ⏎⏎“This really makes me, and others⟦,⟧  →  .⏎⏎“This really makes me⟪,⟫ and  (0.46, h6)
-  been tentatively identified in the Milky Way⟦,⟧  →  More than two dozen stellar black⟪ holes⟫ have  (0.24, h6)
-  not, what’s your favorite book now⟦?)⟧  →   you have a favorite childhood book⟪ (⟫if  (0.57, h6)

#### L3 kv1 c99 (head h6) — work 0.018, rate 0.506 | cos(k, init)=0.15, cos(q, init)=0.16, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`: 瘙 ·  Redmi · WhatsApp · wak · 上火 ·  Busty · 十二指 ·  Dus  *(init:  unavoid · Unnamed · 如此之 · xBA · 这间)*
- `key S_z`:  Dus ·  TreeSet ·  mamma · 上火 · WhatsApp ·  Rasulullah · andro · 十二指  *(init: Unnamed · 这间 · VIRTUAL · Untitled · Smarty)*
- `key R`: 花式 ·  of · fication ·  ( ·  and ·  to ·  with · lessly  *(init: ”… · …」 · ”? · ”, · ference)*
- `key R_z`:  Ash · fication ·  Mass · xiv ·  survey ·  Prayer · 花式 ·  popcorn  *(init: raisal ·  Formula · 盛大 ·  repose · 无功)*
- `query S`: 党组成员 · 协会会长 ·  Kinderg ·  creampie · 越來 · xAA · 不要错过 ·  Blowjob  *(init: 一款 ·  Modern · 但它 ·  Hybrid ·  iconic)*
- `query S_z`: 寐以求 · 貫徹 · 不要错过 · 低調 · 研究所所长 · رداری · 圖片來源 · 党组成员  *(init: 但它 ·  Hybrid · 病学 · 一款 ·  Modern)*
- `query R`: , · -up · -h · /h · /m · -in ·  guise · /f  *(init: 般 · 地位 ·  Ideal · 叙事 · 但不要)*
- `query R_z`: -h · -in · /m · /h · \\x ·  guise · -up · ort  *(init:  Ideal · 的大型 · 教你如何 · 般 ·  Monster)*

**Top keys:**

- .⏎⏎I know those of you living in North⟪ India⟫ will laugh
-  women⏎⏎Judah Ari Gross is The Times of⟪ Israel⟫'s military
-  i do this?⏎⏎I am sitting in South⟪ Africa⟫. Our
-  products at lower prices.⏎⏎In addition, Son⟪ora⟫ began to
-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  point I have to buy and read Rita Baner⟪ji⟫'s book
-  with an Irish jig.⏎⏎Instantly Anu⟪ Malik⟫ narrowed his
- 1, 2008⏎⏎YANG⟪ON⟫, Myanmar

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , which seeks public approval of a new⟦ constitution⟧  →  Despite disaster,⟪ Myanmar⟫ holds  (0.49, h6)
- ifying existing rules.⏎⏎Zionist⟦ Union⟧  →   military.⏎⏎Representatives from⟪ Israel⟫’s  (0.19, h6)
-  Soldier (one of Rupert Brooke s Five⟦ War⟧  →  The Soldier (one of Rupert⟪ Brooke⟫ s  (0.55, h6)
-  outdoors more.⏎⏎Here are my Mumbai⟦ Winter⟧  →   more.⏎⏎Here are my⟪ Mumbai⟫ Winter  (0.78, h6)
-  the development of the Liberation⟦ Vegan⟧  →   development of the Liber⟪ation⟫ Vegan  (0.28, h6)
- 1 Minutes ago!⏎⏎The Fiery⟦ Cross⟧  →   Fiery Cross by Diana Gab⟪ald⟫on  (0.39, h6)

#### L3 kv1 c12 (head h6) — work 0.016, rate 0.600 | cos(k, init)=0.18, cos(q, init)=0.12, cos(k, q)=+0.19

**Lens reads (trained; init in parentheses):**

- `key S`: amaha · 'https · :The ·  Www · "https · /AFP · ?... ·  "}\\  *(init: power · Power ·  power ·  Power · powers)*
- `key S_z`: 'https · (END ·  Www · 'http · "https · 'name · 本帖 · (WebDriver  *(init: Power · power ·  Power ·  power ·  POWER)*
- `key R`: fully · 气和 ·  over · ‘s ·  thats ·  flo · atively · ths  *(init: fully · ites · sehen · er · ight)*
- `key R_z`: Compet ·  agosto · (scene · (work · 气和 · .segment · _over · Ком  *(init: sehen · ites · fully · exp · Next)*
- `query S`:  Tillerson ·  Blowjob ·  Qaeda ·  POLITICO ·  Shemale · NASDAQ · 统战部 ·  defenseman  *(init:  Plum ·  Khan · anium ·  Vulcan · etchup)*
- `query S_z`:  Tillerson ·  Shemale · 醫護 ·  Bbw ·  Manafort · 國務 ·  TForm ·  xnxx  *(init:  Plum ·  quantum ·  Quantum ·  Khan · etchup)*
- `query R`: , · /re · -h · /f · —not · ort · -f · /h  *(init: pray · eland · \n  \n · 什么地方 ·  Qaeda)*
- `query R_z`: -h · /f ·  Curry ·  succession · ort · /re · -f · _re  *(init: pray · 什么地方 · 的物质 ·  Plug · carbon)*

**Top keys:**

-  and female soldiers.”⏎⏎Rabbi Eli Sad⟪an⟫
-  or even first base.⏎⏎That being said,⟪ James⟫ Loney
- , and Other Words - Nigel Volokh Nap⟪pe⟫ Number:
-  your sister in high school, btw.⏎⏎D⟪egg⟫jr said
- ” or “Environmental Studies.”⏎⏎Colonel Ross⟪ Erm⟫el,
-  research to get massive with cellulite are the previous⟪.⟫ They aren
-  the plot and eventual murder of Caesar. Hyt⟪ner⟫’s decision
-  TYLER ARD/CATERS NEWS: The⟪ Pref⟫rontal

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  visible star. A handful of stellar black⟦ holes⟧  →   been tentatively identified in the⟪ Milky⟫ Way  (0.17, h6)
-  Other Words - Nigel Volokh Nap⟦pe⟧  →   - Nigel Volokh Nap⟪pe⟫ Number  (0.46, h6)
-  less money. Even using Chin-lung⟦ Hu⟧  →  . Even using Chin-lung⟪ Hu⟫ would  (0.27, h6)
-  The new study, while rough around the⟦ edges⟧  →   The new study, while rough⟪ around⟫ the  (0.62, h6)
-  process whereby the surgeon can look into and⟦ work⟧  →   process whereby the surgeon can look⟪ into⟫ and  (0.60, h5)
-  that’s the lower-bound threshold. Jill⟦ Stein⟧  →   the lower-bound threshold. Jill⟪ Stein⟫ and  (0.48, h6)

### L7 kv0

#### L7 kv0 c228 (head h1) — work 0.033, rate 0.473 | cos(k, init)=0.19, cos(q, init)=0.03, cos(k, q)=+0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar · sert · opathy · {" ·  `" · “ · .exports · wick  *(init:  perfection ·  NZ ·  unlock ·  understandable ·  apologise)*
- `key S_z`:  milf · ynos · sylvania ·  Psychiatry · zene · roulette · lden ·  sickness  *(init:  perfection ·  decryption ·  unlock · ursively ·  inaccessible)*
- `key R`:  zeroes · 这一问题 ·  hvor ·  versus · zeug ·  Singular ·  xpos ·  compat  *(init: aders ·  similarly · 看不懂 ·  \n ·  astronomical)*
- `key R_z`:  hvor · _x ·  xpos ·  zeroes ·  Singular · Tim ·  ancho · {x  *(init:  astronomical · aders · 看不懂 · 也容易 · 少不了)*
- `query S`:  Blowjob ·  pornstar ·  Busty ·  gangbang ·  Qaeda ·  creampie · forgettable ·  salope  *(init:  pornstar · ventus · “ · eyer · theless)*
- `query S_z`: 個人資料 · 舒緩 · 散發 · 錄影 · 翻攝 ·  Bbw · 中醫 · ＊＊＊＊＊＊＊＊  *(init: 登录 · 际 ·  Palais · 方案 · 一拳)*
- `query R`: —not · -up ·  guise · rottle · istle ·  anew · 的是 · —the  *(init: itur · Plan · eh · cretion ·  rif)*
- `query R_z`: —not · rottle · 的大 · 的手 ·  gie · -in · /m · -up  *(init:  rif ·  Cornwall ·  sciences · Professor · Plan)*

**Top keys:**

-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  (MPS III), also known as Sanfil⟪ippo⟫ syndrome,
- 2,000 to take military training course⟪⏎⏎⟫With the
-  2006⏎⏎Twenty-Nine Medical⟪ Causes⟫ of “
-  these was Functionalism. Bronislaw Malin⟪owski⟫ was a
-  (e.g., localized vs. multistate⟪ clusters⟫). Even
-  ¦ Salivary Gland⏎Salivary⟪ Stones⟫⏎⏎Sal
- . When Uranus strikes you know it! In⟪ astrology⟫ Uranus

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Lawyer⏎⏎More Options⏎⏎Donald Sterling,⟦ Free⟧  →  ⟪Skip⟫ to  (0.48, h1)
-  big accomplishments -- building planes, running mar⟦ath⟧  →   -- building planes, running mar⟪ath⟫ons  (0.47, h2)
- , 2014⏎⏎S⟦ister⟧  →  ⟪This⟫ blog  (0.49, h1)
-  are many mechanisms we can use, from⟦ spinning⟧  →  ⟪pat⟫ented  (0.29, h3)
-  Cluster Evaluation⏎⏎Cite This Article⏎⏎⏎⟦Highlight⟧  →  ⟪⏎⏎⟫Volume  (0.60, h3)
- ⏎Site Menu ▼⏎⏎Crimes Against⟦ Tour⟧  →  ⟪2⟫0  (0.53, h1)

#### L7 kv0 c61 (head h1) — work 0.028, rate 0.476 | cos(k, init)=0.20, cos(q, init)=0.08, cos(k, q)=-0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar · opathy · .exports · {" · ynos · sert ·  `" · 慰  *(init: .prototype · -linux · visited · 朱元璋 · permalink)*
- `key S_z`: ynos ·  milf ·  Psychiatry · fitness ·  folklore · sylvania · 血症 · zene  *(init: ()* · visited · Listing ·  Terminal · 果汁)*
- `key R`:  zeroes ·  hvor · 这一问题 · zeug · 具体来说 · kala ·  Singular · zem  *(init: \n · 再做 · 再 · 尽 ·  Different)*
- `key R_z`:  hvor · {x · (X ·  zeroes ·  xpos · Tim · _x ·  Singular  *(init: 的王 · 再做 · 再 · ':'' ·  frem)*
- `query S`:   · \n · . ·     ·    · 1 ·  ** · \t  *(init:  " ·   · " · heimer ·  `")*
- `query S_z`:  will ·  would ·  They ·  they ·  some ·  its ·  are ·  these  *(init: icky · /~ · 蹭 · 一脸 · 腥)*
- `query R`: /of · /from · rog · iene · ogle · tc · ？” · 都是一些  *(init: 廳 · " · chn · 颈 · itle)*
- `query R_z`: 都是一些 · 設 · /from · iene · ,:] · 激動 · -/ · _;  *(init: 頸 · 廳 · _prep · 颈 · vestig)*

**Top keys:**

-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
- 2,000 to take military training course⟪⏎⏎⟫With the
-  2006⏎⏎Twenty-Nine Medical⟪ Causes⟫ of “
-  (MPS III), also known as Sanfil⟪ippo⟫ syndrome,
- . When Uranus strikes you know it! In⟪ astrology⟫ Uranus
- The Paradox of Professionalism in Inner-City⟪ Schools⟫⏎⏎Dar
-  (e.g., localized vs. multistate⟪ clusters⟫). Even
-  I approached the adaptation of the old Atari Centip⟪ede⟫ Game from

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  on April 29, 2⟦0⟧  →   Options⏎⏎Donald Sterling, Free⟪ Speech⟫,  (0.36, h2)
- proteome dynamics and control⟦ of⟧  →  ⟪•⟫ E  (0.40, h1)
-  so, here's my attempt.⏎⏎⟦I⟧  →  ⟪Wednesday⟫,  (0.39, h1)
- ⏎⏎⏎⏎In my last blog post I argued⟦ that⟧  →  ⟪Say⟫ it  (0.38, h1)
-  becoming such a compelling show. Yes,⟦ it⟧  →  008⏎⏎Why Indian⟪ Idol⟫   (0.34, h1)
- , since all living organisms are related,⟦ the⟧  →  . raise important issues regarding molecular⟪ profiling⟫ as  (0.30, h1)

#### L7 kv0 c116 (head h1) — work 0.021, rate 0.484 | cos(k, init)=0.33, cos(q, init)=0.13, cos(k, q)=+0.17

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar · opathy · wick · 陀 · .exports · ynos · ayan · rama  *(init: 白水 ·  Robbins · 滾 · NST · 愣住了)*
- `key S_z`:  milf ·  Psychiatry · Quran · urus · ynos ·  fasting · ariate · 巴士  *(init: 愣住了 · 白水 · 水冷 ·  Robbins ·  Canucks)*
- `key R`:  zeroes · führ · 这一问题 · unan · zeug ·  hvor · 胀 ·  ancho  *(init: mara · 和普通 · NOT ·  reconsider · 是经)*
- `key R_z`:  zeroes ·  hvor ·  xpos ·  ancho · Tim · 班会 · 胀 · xiv  *(init: NOT · 和普通 ·  reconsider · mara · \\f)*
- `query S`: ,False · 版下载 · 的事情了 · 德罗 · NumberFormatException · ByEmail ·  SNC · 有了很大的  *(init: 慰 ·  pornstar · opathy ·  `" ·  creampie)*
- `query S_z`: 廳 · 德罗 · _CP · 石頭 · ,False · 浜 · _BC · 環節  *(init: 返还 · -olds ·  baseman ·  antidepress · appropriate)*
- `query R`:  and ·  based · itten · angan · omatic · iac · 死活 ·  versus  *(init: viron · 由其 · -gnu ·  accommod · ken)*
- `query R_z`: 平房 · Ø ·  и ·  Adem · 第十九 · (full · そして ·  psychosis  *(init: viron · -gnu · --------- · calar · 榜首)*

**Top keys:**

-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
-  (MPS III), also known as Sanfil⟪ippo⟫ syndrome,
-  (e.g., localized vs. multistate⟪ clusters⟫). Even
-  2006⏎⏎Twenty-Nine Medical⟪ Causes⟫ of “
- 2,000 to take military training course⟪⏎⏎⟫With the
- . When Uranus strikes you know it! In⟪ astrology⟫ Uranus
- mg, it's meant to be a natural cl⟪omid⟫ but not
-  then in forums.⏎⏎I suppose the claim that⟪ Gandhi⟫'s legacy

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎No one is going to mourn Donald⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.37, h1)
- ⏎⏎  • Soya Isoflav⟦ones⟧  →   meant to be a natural cl⟪omid⟫ but  (0.29, h1)
-  said...⏎⏎i haven't seen indian⟦ idol⟧  →  008⏎⏎Why Indian⟪ Idol⟫   (0.25, h1)
-  it's like one big, ongoing Out⟦lander⟧  →   like one big, ongoing Out⟪lander⟫ movie  (0.69, h2)
-  having a national currency.⏎⏎Alex Sal⟦mond⟧  →   the second debate between Alex Sal⟪mond⟫ and  (0.72, h2)
-  common type of mucopolysacchar⟦id⟧  →  Mucopolysacchar⟪id⟫osis  (0.14, h2)

#### L7 kv0 c230 (head h0) — work 0.018, rate 0.600 | cos(k, init)=0.12, cos(q, init)=0.10, cos(k, q)=-0.05

**Lens reads (trained; init in parentheses):**

- `key S`: …the · 版下载 · (resultado · ('<? · :The · (WebDriver · ,'% · 向记者  *(init:         \r\n\r\n · .Validation ·         \n    \n · \tfp · 지노)*
- `key S_z`: (resultado · 有了很大的 · (choices · =\'"+ · 給她 · RecognitionException · …the · (visitor  *(init:  gentlemen · Specifier ·  independently ·  responsibly ·  indefinitely)*
- `key R`: "]: · ']: · 气和 ·  over · :</ · ('</ · zep · 癌的  *(init: 岐 · urgy · aylor ·  garde · \\_)*
- `key R_z`: "]: · ']: · Over · (records ·  plaatsen ·  Rae · (customer ·  pregnant  *(init: 的一家 ·  unver ·  Xi · urgy · _embed)*
- `query S`: \n · . · 1 ·   · , · 0 · \n\n · 2  *(init:  sophistic · 但是也 · 美好的未来 · 谢绝 · …*)*
- `query S_z`:  they ·  They ·  has ·  chose ·  we ·  some ·  it ·  have  *(init: 谢绝 · 还请 · 供應商 ·  notwithstanding · 美好的未来)*
- `query R`: ooo · tc · sic · giv ·  ??? · >:</ · 之为 · -même  *(init: 歉意 ·  coff · 久远 ·  disclaimer · 可依)*
- `query R_z`: ooo · tc ·  Bajo · uid · TO · tempts · giv ·  vivo  *(init:  disclaimer · 歉意 ·  sunscreen ·  ErrorHandler ·  fingertips)*

**Top keys:**

-  casting"...and your point being? Just glimpsing⟪ over⟫ your link
-  weeks.⏎⏎A couple of beginner exercises for in⟪ research⟫ to get
-  library, which has some features missing in php stat⟪d⟫ard IM
-  into the USA location's subnet & simply allow R⟪DC⟫ connections locally
-  programs into teaching positions. But the barriers facing older⟪ students⟫ of color
-  a typical MRI-scan like structure and study the⟪ replicate⟫ the wiring
- ⏎⏎⏎I still don't get this. Fitz made⟪ accommodations⟫ with the
-  praised the revisions, saying the “army found⟪ the⟫ appropriate path

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  but to ask "are you sure?",⟦ only⟧  →   ask "are you sure?",⟪ only⟫ to  (0.81, h0)
-  Ad relevance is a deep enough topic it⟦'s⟧  →   is a deep enough topic it⟪'s⟫ worth  (0.39, h0)
-  supportive of students or their communities, but⟦ it⟧  →   students or their communities, but⟪ it⟫ seems  (0.69, h0)
- ? Just glimpsing over your link it⟦ does⟧  →   glimpsing over your link it⟪ does⟫  (0.52, h0)
-  recognized more clearly by the people, if⟦ not⟧  →   clearly by the people, if⟪ not⟫ by  (0.61, h0)
-  what we are working with, as well⟦ as⟧  →   are working with, as well⟪ as⟫ enabling  (0.41, h0)

### L7 kv1

#### L7 kv1 c72 (head h5) — work 0.025, rate 0.612 | cos(k, init)=0.19, cos(q, init)=0.06, cos(k, q)=+0.28

**Lens reads (trained; init in parentheses):**

- `key S`: :The · …the · maxcdn · (WebDriver · 向记者 · 版下载 · :Number · 的樣子  *(init:  pornstar · achelor · ventus ·  Blowjob ·  salope)*
- `key S_z`: 有很多的 · ‘s · 'We · 'name · .opendaylight · …the · ,'% · 提高工作效率  *(init:  getattr · 无人 · celand · achelor · 取消)*
- `key R`:  flo · fully · 气和 ·  over · ché · cono · xp ·  [{'  *(init: emente ·  pann · elh · ysz · zag)*
- `key R_z`:  flo · Over · .You ·  Aspen · 而与 ·  gj · (scene · (th  *(init:  folos ·  usuario ·  Angels ·  pann · icipants)*
- `query S`: 的樣子 ·  bureaucr · RecognitionException · ewiz · 經濟部 ·  neighb ·  relent ·  nackt  *(init:  upro ·  clap · )n · chalk · (buff)*
- `query S_z`:  tablesp · 讓大家 ·  Www · 違規 · 專區 · .QRect ·  enjo · 幼兒園  *(init:  clap · )n · BUFF · 循环经济 · chalk)*
- `query R`:  guise · 的那天 · uty · pected · ulas · -only · -looking · -up  *(init: ancel · unami · nud · elain · apat)*
- `query R_z`: 的大 · 的那天 ·  guise · 的手 ·  Amid · InSeconds · 的工作中 · uty  *(init: ancel · .deb · assistance ·  reminiscent ·  erstellen)*

**Top keys:**

-  library, which has some features missing in php stat⟪d⟫ard IM
- ⏎⏎share¦improve this answer⏎⏎Both your⟪ outbound⟫ firewall/router
- ⏎⏎⏎I still don't get this. Fitz made⟪ accommodations⟫ with the
-  MPS IIID.⏎⏎Mutations in the G⟪NS⟫, H
-  determined. gyno nipples fat inverted Aggravated⟪:⟫ Legs and
-  "back casting"...and your point being? Just⟪ glimps⟫ing over
-  laser fibers are used through the working channels.⏎⏎⟪Small⟫ stones are
-  sides. Width variations along the body of a trace⟪-making⟫ individual do

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Mutations in the GNS, H⟦GS⟧  →  ⏎⏎Mutations in the G⟪NS⟫,  (0.34, h5)
- ⏎⏎Both your outbound firewall/router and the⟦ firewall⟧  →   this answer⏎⏎Both your outbound⟪ firewall⟫/router  (0.59, h5)
- improve this answer⏎Backtesting and⟦ Back⟧  →  prove this answer⏎Backtesting⟪ and⟫ Back  (0.37, h5)
-  = {Nursing,private hospital,⟦Professional⟧  →  Nursing,private hospital,⟪Professional⟫ Values  (0.40, h5)
-  a lack of Vitamin B3 (ni⟦acin⟧  →   by a lack of Vitamin B⟪3⟫ (  (0.36, h5)
- ap library too but if you have a⟦ control⟧  →   steps.⏎⏎You can use⟪ PHP⟫_  (0.26, h5)

#### L7 kv1 c223 (head h5) — work 0.019, rate 0.405 | cos(k, init)=0.06, cos(q, init)=0.13, cos(k, q)=-0.67

**Lens reads (trained; init in parentheses):**

- `key S`:   ·  ( · ( · \n · \n\n · - ·  ** · **  *(init:  tine ·                 \n\n · 楊 · ５ · ’y)*
- `key S_z`: 一概 · 我等 · 同行 · 而是 · 以及 · 我们就 · 转而 · 心里  *(init:  '', · 楊 · liy ·  :\\ ·  suits)*
- `key R`: ‑ · ？ ·  \n · ?\\ · rika · ？） · imiters ·  \\"  *(init: ighed · ypo · ahead ·  nonetheless · ”:)*
- `key R_z`:  \n · ymoon · ？ · npos · ？） · \n\n\n\n\n\n\n\n\n ·  DriverManager · 迎春  *(init: MEM · 也可 · ighed · 也可能 · 為)*
- `query S`:  “[ · amaha · :http · ’T · :The · 'RE · ?... · 'https  *(init:   · 尝 ·  " · 去吧 · wick)*
- `query S_z`: 'https · :http · 'http · "https · :"+ · 'RE ·  “[ · 會讓  *(init: 生地 · quette · 敷衍 · 一去 · 、『)*
- `query R`: over ·  over · -over · 气和 · \n                \n · 满是 · Over ·  then  *(init: ois · iry ·  analysis · profile · 盅)*
- `query R_z`: Over ·  Over · (work · over · _over · 满是 ·  Carolyn ·  over  *(init: 也喜欢 · .profile · -analysis · profile ·  CONTACT)*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
- ization / FRFI 211 Oct /⟪ Nov⟫ 2
-  2006⏎⏎The Paradox of⟪ Professional⟫ism in
- 0 AM⏎⏎Winter in Mumbai is something to celebrate⟪.⟫ To sav
-  ×⏎⏎I want to transfer Full amount of data⟪(⟫All sub
-  Harry Potter movies to life is now bringing magic to⟪ neurological⟫ science by
-  of campaign finance is again dominating the political conversation.⟪ The⟫ Social Science
-  it simply, robians were once normal mobians⟪ who⟫ had been

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  said...⏎⏎i haven't seen indian⟦ idol⟧  →  008⏎⏎Why Indian⟪ Idol⟫   (0.42, h7)
-  without vertical structures.⏎⏎Whereas Rog⟦ov⟧  →  Recently, Rog⟪ov⟫ et  (0.83, h7)
-  types of mucopolysaccharid⟦osis⟧  →  ucopolysaccharid⟪osis⟫ type  (0.32, h7)
- , every weight is gyno nipples fat⟦ inverted⟧  →  Gyno nipples fat⟪ inverted⟫⏎⏎  (0.79, h7)
-  similar title.smoke⏎⏎Predator of⟦ Flame⟧  →  Predator of⟪ Flame⟫⏎⏎  (0.80, h7)
- Utilizing the same technology that brought to⟦ life⟧  →   to bring Harry Potter movies to⟪ life⟫ is  (0.68, h7)

#### L7 kv1 c242 (head h5) — work 0.019, rate 0.612 | cos(k, init)=0.07, cos(q, init)=0.13, cos(k, q)=+0.19

**Lens reads (trained; init in parentheses):**

- `key S`: :The · …the · maxcdn · (WebDriver · 向记者 · 版下载 · :Number · 的樣子  *(init: 制作方法 · 'post · xBA · 技术有限公司 · 技术等)*
- `key S_z`: ‘s · 有很多的 · 'We · .opendaylight · 'name · :Number · …the ·  neighb  *(init: 制作方法 · 技术有限公司 · 技术等 · ReturnValue · Basically)*
- `key R`:  flo · fully · ché ·  over · xp · cono · ‘s · -over  *(init:  yours · ixin · 想的 · uated · 燕)*
- `key R_z`: Over ·  flo · .You ·  gj · (th ·  Aspen · (scene · ]</  *(init: 想的 · 燕 · 你说 ·  ze · 半夜)*
- `query S`: :The · 。 ·  。 · । · , · ,the ·  । · .What  *(init:   · \n · {" · . ·  ")*
- `query S_z`: .It · 了一些 ·  There · ,the · .There · । · .The · -il  *(init: )': · ([^ · ă · 办法 · oyo)*
- `query R`: sic · 人为 · rog · tc · ogle · reas · %</ · rica  *(init: 也不例外 · éri · itra · 没关系 · -collar)*
- `query R_z`: 人为 · tc ·  speculate · TO · says · sic · 給她 · px  *(init: -collar · =A · =. · = · 则会)*

**Top keys:**

- ⏎⏎share¦improve this answer⏎⏎Both your⟪ outbound⟫ firewall/router
-  library, which has some features missing in php stat⟪d⟫ard IM
- ⏎⏎⏎I still don't get this. Fitz made⟪ accommodations⟫ with the
-  harmful changes is determined. gyno nipples fat inverted⟪ Ag⟫gravated
-  "back casting"...and your point being? Just⟪ glimps⟫ing over
-  MPS IIID.⏎⏎Mutations in the G⟪NS⟫, H
-  laser fibers are used through the working channels.⏎⏎⟪Small⟫ stones are
-  going to need to find a way to work around⟪ Eth⟫ier's

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Yes, but not in metro Boston and⟦ not⟧  →  ⏎⏎A: Yes, but⟪ not⟫ in  (0.75, h5)
-  keywords = {Nursing,private hospital⟦,⟧  →   {Nursing,private hospital⟪,⟫Professional  (0.55, h5)
-  the time, because they taste better,⟦ are⟧  →   the time, because they taste⟪ better⟫,  (0.39, h5)
-  there since the advent of Man and India⟦ is⟧  →  yny, well it has been⟪ there⟫ since  (0.38, h5)
- ysmal performance we accept from houses,⟦ the⟧  →  , but this draws attention to⟪ the⟫ ab  (0.75, h5)
-  PEAR's Net_IMAP library,⟦ which⟧  →   PHP_Imap library too⟪ but⟫ if  (0.24, h5)

#### L7 kv1 c38 (head h7) — work 0.015, rate 0.587 | cos(k, init)=0.25, cos(q, init)=0.17, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`: rama · lew · RAW · "". · 终身 · urus · umba · ;',  *(init:   ·  " · “ · . ·  “)*
- `key S_z`:  Leone · 蒙特 ·  Perr · taire · 戒烟 ·  QUEUE · 摇摇头 · RAW  *(init: redo ·  “ ·  " · heimer · 二世)*
- `key R`:  chances · oretical · 1 ·  aside · 取而代之 · inders · emente · 炙  *(init: 's · ® · lect · -style · 式的)*
- `key R_z`: 系统的 · It · FIRST · 科学家们 · 不少的 ·  ald · inders · 些  *(init: 's · truck · -style · ® · _more)*
- `query S`:  Huckabee ·  bureaucr ·  gangbang ·  mastur · buquerque ·  salope ·  Blowjob ·  Qaeda  *(init:   · \n ·  " · “ · .)*
- `query S_z`:  Huckabee · 持之以 · 寐以求 · 引人入 ·  mastur · 給大家 · 越來越多 · .btnAdd  *(init: ish · pile · ed · arda · 废物)*
- `query R`: , · -based · ort · -up · -ish · —not · -in · —the  *(init:  lawmaker · 版的 ·  comer · 如因 · 以实现)*
- `query R_z`: , · -A · (S · -M · (R · ort · -in · -h  *(init:  lawmaker ·  Cha · 以实现 ·  peasant · V)*

**Top keys:**

-  location⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫, Free
- 8⏎⏎YANGON, Myanmar -- Myanmar's⟪ military⟫ rulers held
- -known, less-known, and almost unknown⏎D⟪ementia⟫ paraly
- 2,000 to take military training course⟪⏎⏎⟫With the
- , it concluded a secret deal with Colombian President Uri⟪be⟫, allowing
-  ideological state.⏎⏎Divination of Temporal Power⟪⏎⏎⟫During this
-  reddish and swollen.⏎⏎Diagnosis of the⟪ condition⟫ is made
-  MPS IIID.⏎⏎Mutations in the G⟪NS⟫, H

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , which I'll go into in a⟦ moment⟧  →   I'll go into in a⟪ moment⟫.  (0.61, h7)
- -3 years;⏎⏎Gynecom⟦astia⟧  →   inverted⏎⏎types of gynecom⟪astia⟫ breast  (0.48, h7)
- Find a Lawyer⏎⏎More Options⏎⏎Donald⟦ Sterling⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.84, h7)
-  has been made all but impossible. The⟦ military⟧  →  ON, Myanmar -- Myanmar's⟪ military⟫ rulers  (0.71, h7)
- 0 Bergen⏎⏎proteome d⟦ynamics⟧  →  ⟪•⟫ E  (0.49, h6)
-  each disorder.)⏎⏎The term "sch⟦izophren⟧  →  ine Medical Causes of “Sch⟪izophren⟫ia  (0.44, h6)

### L11 kv0

#### L11 kv0 c150 (head h0) — work 0.034, rate 0.476 | cos(k, init)=0.12, cos(q, init)=0.14, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar · “ · ventus · sert · 慰 ·  " · 本命 ·  `"  *(init: 西周 · 淵 ·  puzzles · idane · spiracy)*
- `key S_z`: indrome · heimer · 移民 · igner · 冷战 · 本命 · 星光 · 腹肌  *(init:  puzzles ·  Julian ·  puzzle · 建筑和 · 西周)*
- `key R`: 具体来说 · ‑ · ED · ama · \n\n · ____ ·  ____ · 实在  *(init: 的发生 · etting · ubah · 两座 · uzu)*
- `key R_z`: ED ·  concentrate · 具体来说 ·  Similar ·  concentrating · 哪位 · ama · 实在  *(init: 的发生 · 两座 · 数据中心 · 涧 · _tm)*
- `query S`:  pornstar ·  Blowjob ·  creampie ·  handjob ·  backpage ·  gangbang ·  salope ·  Busty  *(init:  pornstar ·   ·  " · “ ·  `")*
- `query S_z`: 錄影 ·  condol · 舒緩 ·  inaug · sterdam · 永續 · 法輪 ·  insp  *(init: stown · apple · 热血 · ENCY ·  pornstar)*
- `query R`: -only · reau · istu · rottle · mein ·  opr ·  guise ·  anew  *(init: jal · -related · -themed · 站起来 · 类产品)*
- `query R_z`: rottle · istu · Veter · —not ·  outset ·  graves ·  opr · /int  *(init: -themed · jal · -related · -product · fish)*

**Top keys:**

-  than many others⏎⏎Severely Obese Male⟪⏎⏎⏎⟫The USA
-  I've read your body might react slightly better taking⟪ them⟫ in the
- ⏎Site Menu ▼⏎⏎Crimes Against Tourists⟪⏎⏎⟫Guide No
-  great, otherwise it looks comical - and II⟪4⟫ is no
- ,000 dead or missing after cyclone⟪⏎⏎⟫The Associated
-  Seven Types of People You Meet On The Monon⟪.*⟫⏎⏎1
- 2,000 to take military training course⟪⏎⏎⟫With the
- . 5. Fails tohaagand⟪sons⟫2 prevent

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎More Options⏎⏎Donald Sterling, Free⟦ Speech⟧  →  ⟪Skip⟫ to  (0.40, h0)
- 'd either need to open up port ⟦3⟧  →  ⟪Take⟫ the  (0.96, h1)
- 006⏎⏎The Paradox of⟦ Professional⟧  →  ⟪Monday⟫,  (0.60, h0)
- , 2014⏎⏎S⟦ister⟧  →  ⟪This⟫ blog  (0.50, h0)
-  talked a lot about Grampy's⟦ military⟧  →   lot about Grampy's⟪ military⟫ honors  (0.49, h0)
-  to predict(say daily data-whether⟦ S⟧  →  ⟪Take⟫ the  (0.96, h1)

#### L11 kv0 c255 (head h1) — work 0.027, rate 0.471 | cos(k, init)=0.00, cos(q, init)=0.04, cos(k, q)=-0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar ·   · “ ·  " · sert · 慰 · ventus ·  `"  *(init: ! · " · # · $ · %)*
- `key S_z`: CCI · igner · 慰 · 寂寞 · acea · imator · _Store · 改装  *(init: ards · ades · ats · atches · urs)*
- `key R`: 具体来说 · ED · ‑ · ____ · ama · 也不例外 ·  ____ · umer  *(init: ! · " · # · $ · %)*
- `key R_z`: ED ·  Similar · ____ · 具体来说 · ama · istrar · getConfig ·  rail  *(init: p · ________ ·  ______ · 骁 ·  lp)*
- `query S`:   · . · \n · 1 ·  " · \n\n ·  just ·  thing  *(init:  sophistic ·         \r\n\r\n ·                     \r\n · (resultado · 繼續閱讀)*
- `query S_z`: —they ·  wouldn ·  would · —it · doesn · would ·  people ·  everyone  *(init: 並以 · Helpers · _submit · Finish ·  municipalities)*
- `query R`: 或多个 · -même ·  particular · -know · chy ·  much · ![ · tera  *(init: ub · 稿 · 為人 · 为人 · kt)*
- `query R_z`: =\'" · ().__ · compress ·  somewhat · -know ·  much · -même ·  worried  *(init: 南极 · Workflow · kt · 写 ·  WANT)*

**Top keys:**

-  than many others⏎⏎Severely Obese Male⟪⏎⏎⏎⟫The USA
- ,000 dead or missing after cyclone⟪⏎⏎⟫The Associated
-  Seven Types of People You Meet On The Monon⟪.*⟫⏎⏎1
- . 5. Fails tohaagand⟪sons⟫2 prevent
- ⏎Site Menu ▼⏎⏎Crimes Against Tourists⟪⏎⏎⟫Guide No
- 2,000 to take military training course⟪⏎⏎⟫With the
-  males.⏎⏎deca cycle results boldenone⟪⏎⏎⟫An End
-  I've read your body might react slightly better taking⟪ them⟫ in the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  "right choices" about my story.⟦ Let⟧  →  ⟪Recently⟫,  (0.75, h1)
-  4 is such a compelling show⏎⏎⟦Let⟧  →  ⟪Sunday⟫,  (0.97, h1)
-  servants, not receivers of public benefits.⟦⏎⏎⟧  →  ⟪The⟫ State  (0.69, h1)
-  tax breaks, and here's why:⟦⏎⏎⟧  →  ⟪Some⟫ provincial  (0.86, h1)
-  ichnogenus Nenoxites.⟦⏎⏎⟧  →  ⟪Recently⟫,  (0.48, h1)
-  at the center of our Milky Way.⟦⏎⏎⟧  →  ⟪Saturday⟫,  (0.47, h1)

#### L11 kv0 c216 (head h1) — work 0.024, rate 0.721 | cos(k, init)=0.11, cos(q, init)=0.14, cos(k, q)=-0.17

**Lens reads (trained; init in parentheses):**

- `key S`: 的樣子 · …the ·  relent · (resultado · \r\n\t\t\r\n · 的過程中 · (Photo · ,'%  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n · , · \tfp · ('<?)*
- `key S_z`: 這家 · 的同時 · 這個時候 · 那時 · .getBy · ,obj · 這幾 · 這時候  *(init:  Tre · -H · Tre ·  TB ·  Th)*
- `key R`:  dog ·  graves · ists · apo · 难免 · reau · \n                \n · awn  *(init:  、 ·  rog · 特别是对 · 、 · 特别是)*
- `key R_z`:  boat · 对着 ·  dog · 的资料 · 邊的 · \n            \n ·  अभ ·  Oriental  *(init: 都能够 ·  rog · َعَ · 兵役 ·  、)*
- `query S`:   · \n · \n\n · , · . · 1 · 2 · :  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · (resultado · \t\t\n\t\n)*
- `query S_z`: 與 · の ·  、 · 为 · 并 ·  ， · ０ · ／  *(init: Ou ·  writeTo · उ ·  Ou · 紊)*
- `query R`: /of · rog · /from · gether · iams · tc · rew · sic  *(init: ductory · aga · 合作 · 事实证明 · -headed)*
- `query R_z`: /of · rog · /) · YE · /') · tc · -) · /")  *(init: ductory · 合作 · 大力 · istische · 黑人)*

**Top keys:**

-  have any sense for what a reasonable goal for a⟪ candidate⟫ in a
- , San Francisco or Seattle, try building [a⟪ store⟫] and
-  other similar ads, and other ads targeting the same⟪ keyword⟫.⏎
-  and blamelessly trumpets the truths of how unsustainable⟪ meat⟫ production and
-  I've read your body might react slightly better taking⟪ them⟫ in the
- copy. Endoscopy is a process whereby the⟪ surgeon⟫ can look
-  fielders in the game. Moving forward, the⟪ Dodgers⟫ are going
- 's lucky day, a roving umpire or⟪ tournament⟫ director might

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ator) SATB chorus Orchestra (or⟦ ⟧  →  ⟪Patrick⟫ Lee  (0.91, h1)
- ⏎⏎Employees: 20 full-time⟦,⟧  →  ⟪pat⟫ented  (0.89, h1)
- .⏎Photo: Charlie Riedel⟦ (⟧  →  ⟪New⟫ Research  (0.87, h1)
- ary stones are present in about 1⟦.⟧  →  ⟪Select⟫ Page  (0.96, h1)
- )⏎⏎by Ronald W. Glensor⟦ &⟧  →  ⟪2⟫0  (0.75, h1)
- ⏎1.2 out of 5⟦,⟧  →  ⟪S⟫print  (0.83, h1)

#### L11 kv0 c172 (head h1) — work 0.022, rate 0.715 | cos(k, init)=0.24, cos(q, init)=0.06, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n ·  relent · 的樣子 · (resultado · 的過程中 ·  sophistic · RecognitionException · 向记者  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n ·  sophistic)*
- `key S_z`: (sv ·  sophistic ·  derni · _intf · _pll · 這家 · 的同時 ·  Saudis  *(init: _POINT ·  Turkish · _TOTAL · FieldType · MessageType)*
- `key R`: 特尔 · 难免 · istu ·  graves · ists · awn · reau · 说他  *(init: 别 · zza · isted · 题 · ska)*
- `key R_z`: 特尔 ·  boat · 对着 · (ur · (edges · (ai ·  graves ·  अभ  *(init:  OMAP · INTERFACE · ska · 题 · 的转变)*
- `query S`:  pornstar · ventus ·  Blowjob ·  creampie ·  hereby · 慰 ·  celeb · ingly  *(init: itarian · ayer · tractor · yar · actic)*
- `query S_z`: 法輪 ·  Vorb ·  Toil · 最適合 ·  workings · 下定 · 腳步 ·  sustain  *(init: ATTERN · tai ·  amar ·  Tari · aylor)*
- `query R`: ー ·  them · -in · —not · —or · -up · 的重要 ·  sow  *(init: esseract · izations · icians · gether · usalem)*
- `query R_z`: -in · 的重要 · —not · ー · -n · /h · /m ·  sow  *(init: esseract · usalem · icians · jectories · erequisite)*

**Top keys:**

-  other similar ads, and other ads targeting the same⟪ keyword⟫.⏎
-  you want to transfer more powers from Westminster to the⟪ Scottish⟫ parliament,
-  fielders in the game. Moving forward, the⟪ Dodgers⟫ are going
-  have any sense for what a reasonable goal for a⟪ candidate⟫ in a
-  a compelling show⏎⏎Let me quickly tell you why⟪ Indian⟫ Idol is
-  often or would you fix the leak? Your⟪ house⟫ should
-  and blamelessly trumpets the truths of how unsustainable⟪ meat⟫ production and
-  We asked why can’t we do that in the⟪ hardware⟫ itself?

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  protagonist closest friend is a traitor secretly⟦ working⟧  →  ⟪Recently⟫,  (0.88, h1)
-  cell must keep millions of protein molecules⟦ properly⟧  →  ⟪•⟫ E  (0.87, h1)
- , with higher education experiencing it’s own⟦ ground⟧  →  ⟪Say⟫ it  (0.81, h1)
- . Fortunately there are still a few fisheries⟦ out⟧  →  ⟪Tag⟫ Archives  (0.84, h1)
- 13⏎⏎Gandhi, the⟦ patron⟧  →  ⟪Thursday⟫,  (0.92, h1)
-  does that to you. Time seems to⟦ go⟧  →  ⟪Wednesday⟫,  (0.77, h1)

### L11 kv1

#### L11 kv1 c180 (head h4) — work 0.024, rate 0.496 | cos(k, init)=0.06, cos(q, init)=-0.03, cos(k, q)=-0.12

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar · ventus · sert · 本命 · enticator · “ ·  `" ·  creampie  *(init:  tolerated ·  blamed · .smart · wis · 上瘾)*
- `key S_z`: 冷漠 · 旭日 · izzling · mlink · 孤寂 · ollipop · 醉酒 · 浴室  *(init:  discouraged ·  tolerated ·  warned ·  blamed · 上瘾)*
- `key R`: ‑ ·  Dorm ·  \n\n · ____ ·  ____ · 具体来说 · \n\n · 什么的  *(init: opedia · wis ·  titular · 伤人 · ='${)*
- `key R_z`:  Dorm ·  opioid · ____ ·  ____ ·  \n\n · さ · 九重 · ERA  *(init: opedia ·  tee ·  SEQ ·  teen · .smart)*
- `query S`:   · \n · , · \n\n · . · 1 · : · 2  *(init: 女郎 · 雌性 · 柔美 ·  females · 女童)*
- `query S_z`:  these · —at ·  These · such ·  such · —with · —or · —as  *(init: 女主角 · 雌性 ·  females · 小姐 · 佳人)*
- `query R`: ść · rog · ferences · ::< · 不然 · ooo · );" · ivs  *(init: andas · 在先 · 花色 ·  incumbent · 相随)*
- `query R_z`: ść · ferences · .GetType · 辆车 ·  stringent · :", · 手术治疗 · 为官  *(init: andas · 民谣 ·  iar ·  Arbe · _POLL)*

**Top keys:**

-  than many others⏎⏎Severely Obese Male⟪⏎⏎⏎⟫The USA
-  I've read your body might react slightly better taking⟪ them⟫ in the
-  males.⏎⏎deca cycle results boldenone⟪⏎⏎⟫An End
- 60,000 people dead or missing⟪.⟫ The U
- -Nine Medical Causes of “Schizophrenia”⟪⏎⏎⟫Excerpt
-  sample is to:⏎⏎The effect of multiple filters⟪⏎⏎⏎⏎⟫« Back
- , to expand the liberation aspect of veganism past⟪ animals⟫ alone?
-  not sure what you mean by 'PHP Email Migration⟪',⟫ as I

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  are a sudden surprise to find out you⟦ are⟧  →  ⟪Have⟫ you  (0.47, h4)
- 014⏎⏎Sisterhood of⟦ the⟧  →  ⟪This⟫ blog  (0.50, h5)
- proteome dynamics and control⟦ of⟧  →  teome dynamics and⟪ control⟫ of  (0.39, h4)
-  in your keyword choices.⏎  •⟦ Your⟧  →  ⟪Why⟫ Your  (0.29, h4)
-  up costs.⏎⏎The first is that⟦ the⟧  →  ⟪USA⟫ spends  (0.25, h4)
-  going to mourn Donald Sterling's departure from⟦ the⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.50, h4)

#### L11 kv1 c77 (head h4) — work 0.024, rate 0.496 | cos(k, init)=0.15, cos(q, init)=0.11, cos(k, q)=+0.19

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar · ventus · enticator · sert · 本命 · “ ·   ·  creampie  *(init:  creampie ·  salope ·  pornstar · rightness ·  impunity)*
- `key S_z`: 冷漠 · izzling · 旭日 · ollipop · mlink · 点滴 · 腹肌 · 今朝  *(init:  impunity · 产业升级 · 追求卓越 ·  granularity · 应运而生)*
- `key R`: ‑ ·  \n\n · ____ ·  Dorm ·  ____ · \u200b · 具体来说 · \n\n  *(init: uros · ️ · ern · 常态 · 人性的)*
- `key R_z`:  Dorm · ____ · 九重 · さ ·  ____ ·  \n\n · ERA ·  opioid  *(init: 人性的 · uros ·  Yates ·  Veneto ·  Partition)*
- `query S`: .synthetic · 万人民币 · ewiz ·  lingam ·  Shiite · 樋 · NumberFormatException · 繼續閱讀  *(init:  pornstar ·  creampie · enticator · ventus · 慰)*
- `query S_z`: 慕尼 ·  optarg · 違規 ·  Shiite · 麥克 · 窯 · 真剣 · 合適  *(init:  hasattr ·  strftime ·  StatelessWidget ·  backpage · sprintf)*
- `query R`:  and ·  versus · -only ·  (" · -based ·  nonetheless ·  vs · idad  *(init:  nonetheless · <think> · chon · compat · _()*
- `query R_z`:  and ·  và ·  и ·  versus · idad · .page · /int · ().  *(init: <think> ·  compat · chon · compat · _BIN)*

**Top keys:**

-  than many others⏎⏎Severely Obese Male⟪⏎⏎⏎⟫The USA
-  I've read your body might react slightly better taking⟪ them⟫ in the
- 60,000 people dead or missing⟪.⟫ The U
-  males.⏎⏎deca cycle results boldenone⟪⏎⏎⟫An End
- , to expand the liberation aspect of veganism past⟪ animals⟫ alone?
-  the train wreck that happens when everyone starts to sing⟪.⟫ But its
-  roboticization process. Now 100%⟪ mechanical⟫, they
-  is a person responsible for providing a dataset to Data⟪Shop⟫. He

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  hence the similar title.smoke⏎⏎Pred⟦ator⟧  →  Predator⟪ of⟫ Flame  (0.28, h4)
- ⏎⏎More Options⏎⏎Donald Sterling, Free⟦ Speech⟧  →   Options⏎⏎Donald Sterling, Free⟪ Speech⟫,  (0.81, h4)
-  2014⏎⏎Sister⟦hood⟧  →  ⟪This⟫ blog  (0.42, h5)
-  farmed seafood, etc.⏎⏎ha⟦ag⟧  →  The Local Catch: Haag and⟪ Sons⟫⏎⏎  (0.63, h4)
- 0 Bergen⏎⏎proteome d⟦ynamics⟧  →  ⏎⏎proteome d⟪ynamics⟫ and  (0.68, h4)
-  explain:⏎⏎One of my protagonist closest⟦ friend⟧  →  ⟪Recently⟫,  (0.54, h5)

#### L11 kv1 c117 (head h5) — work 0.022, rate 0.695 | cos(k, init)=0.23, cos(q, init)=0.07, cos(k, q)=+0.41

**Lens reads (trained; init in parentheses):**

- `key S`:  nackt ·  Blowjob · DOCTYPE · NASDAQ · amaha · /AFP · escort · zilla  *(init:         \r\n\r\n · \t\t\t\t\r\n · \r\n\t\t\r\n · …the · \t\r\n\t\r\n)*
- `key S_z`: _rsa · onica ·  ((_ · DOCTYPE · escort ·  nackt · _RSA · 螂  *(init:  ‘’ ·  scraped ·  horses ·  tum ·  broken)*
- `key R`: ALA · lage · oro ·  graves · arang · utory ·  inher · uced  *(init: 9 · 行 · ère · 行文 · IEL)*
- `key R_z`:  boat · (ai · (bs · ,the · (ur · /accounts · Σ · ALA  *(init: 9 ·  Ouv · IEL · 7 · (node)*
- `query S`:  pornstar ·  Blowjob ·  creampie ·  handjob ·  gangbang ·  backpage ·  salope · ventus  *(init: “ ·  pornstar ·  " ·   · ington)*
- `query S_z`: 法輪 · 錄影 · Inflater · 统战部 · 越來 · 備受 · .cleaned · 醫護  *(init: !-- · acon · 腹 · istro · aceous)*
- `query R`: mente · —not · -looking · /m · rottle · -only · isle · 了整个  *(init:  ordinal · oref · 可实现 · etermin · 勤奋)*
- `query R_z`: —not · rottle · /m · Veter · /f · 我们就要 · 中就 · mente  *(init: 可实现 ·  corte · oref · 可以实现 · Cpp)*

**Top keys:**

- , to expand the liberation aspect of veganism past⟪ animals⟫ alone?
-  I've read your body might react slightly better taking⟪ them⟫ in the
-  is going to mourn Donald Sterling's departure from the⟪ NBA⟫. The
-  other similar ads, and other ads targeting the same⟪ keyword⟫.⏎
-  is a person responsible for providing a dataset to Data⟪Shop⟫. He
-  (MPS III), also known as Sanfil⟪ippo⟫ syndrome,
-  this answer, but agree don't forward all R⟪DP⟫ traffic from
- , but it's like one big, ongoing Out⟪lander⟫ movie or

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  hurricane fencing, returning home without having to⟦ rub⟧  →  ⟪Monday⟫,  (0.57, h4)
-  everyone, as it could be argued that⟦ renovation⟧  →  ⟪Some⟫ provincial  (0.75, h5)
-  your ad rank.⏎  • Your⟦ expected⟧  →  ⟪Why⟫ Your  (0.52, h5)
- ostasis⏎⏎Each cell must keep⟦ millions⟧  →  ⟪•⟫ E  (0.40, h5)
-  • Make sure you understand the difference between⟦ sampling⟧  →  ⟪Take⟫ the  (0.36, h5)
-  was a toddler, he has shown a⟦ disposition⟧  →  ⟪You⟫ are  (0.55, h5)

#### L11 kv1 c148 (head h5) — work 0.013, rate 0.693 | cos(k, init)=0.07, cos(q, init)=0.07, cos(k, q)=-0.23

**Lens reads (trained; init in parentheses):**

- `key S`:  Blowjob · NASDAQ · amaha · DOCTYPE · zilla · /AFP ·  Busty · ’T  *(init: 发生了什么 · 及时处理 · 喵喵 ·  flavor ·  pertin)*
- `key S_z`:  ((_ · Inflater · _rsa · DOCTYPE ·  Joko ·  chevy · ’T · escort  *(init: 发生了什么 ·  cookies ·  practices · 喵喵 · /events)*
- `key R`: lage · ALA ·  graves · 界的 · iers · utory · InSeconds · ,the  *(init: 占 · ROL · meen · 爐 · idelity)*
- `key R_z`:  boat · (ur · ,the · (ai ·  circ ·  supprimer ·  acheter · _red  *(init:  ART · 爐 · 炉 · 战略合作 · 不要吃)*
- `query S`: \n · . · \n\n ·   · , · 。 · : · 1  *(init:   ·  " ·  pornstar · \n · “)*
- `query S_z`: )。 · ）。 ·  。 · 。 ·  ). · ． · । · )).  *(init: +") · 制度建设 · ^) · itionally · )"))*
- `query R`: ooo ·  ： · ?= · ： · a · 其在 · rico · pm  *(init: 十章 · 等方法 · +") ·  Webs · 分析及)*
- `query R_z`:  ： ·  juven ·  ] ·  ) · ooo · ： · rico · ?=  *(init: 等方法 · 十章 ·  Andres ·  Bollywood · _NORMAL)*

**Top keys:**

-  and blamelessly trumpets the truths of how unsustainable⟪ meat⟫ production and
-  and thinking about taking over the counter items to boost⟪ fertility⟫.⏎⏎
-  is going to mourn Donald Sterling's departure from the⟪ NBA⟫. The
- , but it's like one big, ongoing Out⟪lander⟫ movie or
-  this answer, but agree don't forward all R⟪DP⟫ traffic from
-  ago, I was lucky to meet a very talented⟪ animator⟫, called
-  is a person responsible for providing a dataset to Data⟪Shop⟫. He
- 's lucky day, a roving umpire or⟪ tournament⟫ director might

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Furniture Store Concepts Paper Sonora, Mexico⟦ was⟧  →  ⟪Gu⟫illermo  (0.56, h5)
- :⏎⏎One of my protagonist closest friend⟦ is⟧  →  ⟪Recently⟫,  (0.52, h5)
-  and other monastic buildings were built.⟦⏎⏎⟧  →  ⟪S⟫ant  (0.55, h5)
-  suggested that individuals have certain physiological needs and⟦ that⟧  →  ⟪Research⟫ paper  (0.24, h5)
- SAN JOSE, CALIFORNIA⟦ --⟧  →  ⟪S⟫print  (0.37, h4)
-  8, 2014⟦⏎⏎⟧  →  ⟪This⟫ blog  (0.54, h5)

### L15 kv0

#### L15 kv0 c134 (head h0) — work 0.041, rate 0.526 | cos(k, init)=0.11, cos(q, init)=0.10, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar · ventus ·  creampie · loomberg ·  Gundam ·  Blowjob · 感十足 ·  handjob  *(init: :The · , ·  〈 · \r\n\t\t\r\n · \ttp)*
- `key S_z`: 漩涡 · 磁性 ·  Guerra · ovsky · 奶酪 · 射出 · agnetic ·  Cipher  *(init: dde ·  gaya ·  SCH ·  cname · ρυ)*
- `key R`: 不得已 · 末期 · eter · odable · 具体来说 ·  Absolute · 实在 · IfNeeded  *(init: 龄 · olar · icken ·  vez · .archive)*
- `key R_z`: odable · 不得已 · 末期 · 絕對 · ZN ·  Absolute · 虽然 · 并不是  *(init: .archive · 在一次 · 贝壳 · 香菜 · 雾)*
- `query S`: 蟑 ·  bbw ·  lingam · 胱 ·  gangbang · 信義 · arendra ·  Perp  *(init:  pornstar · angelog · ventus · permalink · intosh)*
- `query S_z`:  numRows · 蟑 ·  VND · 信義 · .functional · 頑 · 主辦 · PerPixel  *(init: 许诺 ·  dissatisfaction · olicited · 答复 · intosh)*
- `query R`:  tersebut · /int · itude ·  versus ·  and ·  olarak · mente · aily  *(init: adro · enan · hets · INET · 聚居)*
- `query R_z`:  tersebut · /int · itude ·  olarak · 其实在 · .Conn · Ign · 在  *(init: 聚居 · Portrait · adro · 该校 · πος)*

**Top keys:**

-  I've read your body might react slightly better taking⟪ them⟫ in the
- . When Uranus strikes you know it! In⟪ astrology⟫ Uranus
-  doesn't quite fit with the PHP part as migrating⟪ emails⟫ from one
- , but it's like one big, ongoing Out⟪lander⟫ movie or
-  not intend to argue against the existence of Ediac⟪aran⟫ triplob
-  is a person responsible for providing a dataset to Data⟪Shop⟫. He
- , San Francisco or Seattle, try building [a⟪ store⟫] and
- , to expand the liberation aspect of veganism past⟪ animals⟫ alone?

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  to⏎⏎Thanks lovelies!⏎⏎⏎⟦Saturday⟧  →  ⟪This⟫ blog  (0.70, h1)
-  it's like one big, ongoing Out⟦lander⟧  →   like one big, ongoing Out⟪lander⟫ movie  (0.63, h1)
-  to mourn Donald Sterling's departure from the⟦ NBA⟧  →   Donald Sterling's departure from the⟪ NBA⟫.  (0.73, h1)
-  approached the adaptation of the old Atari Cent⟦ip⟧  →  Cent⟪ip⟫ede  (0.42, h1)
-  about taking over the counter items to boost⟦ fertility⟧  →   over the counter items to boost⟪ fertility⟫.  (0.75, h1)
- 2-3 years;⏎⏎Gyn⟦ecom⟧  →   inverted⏎⏎types of gynecom⟪astia⟫ breast  (0.57, h1)

#### L15 kv0 c255 (head h0) — work 0.038, rate 0.520 | cos(k, init)=0.04, cos(q, init)=0.03, cos(k, q)=-0.22

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar · ventus · loomberg ·  creampie ·  Gundam ·  Blowjob · 感十足 · sert  *(init:  pornstar · command · ventus · anity · .edu)*
- `key S_z`: 奶酪 · ovsky · 磁性 · 漩涡 · 丝瓜 · agnetic · 射出 · roulette  *(init: Leaders ·  molding ·  TOUCH · command ·  sprintf)*
- `key R`: 不得已 · 末期 · eter · odable · 具体来说 · gings · IfNeeded · 实在  *(init: ISM · oodle · iffs · eur · rh)*
- `key R_z`: odable · 不得已 · 末期 · gings · 絕對 · \tss · ZN · 百般  *(init: ISM · Strategy · Individual · ######################################## · oodle)*
- `query S`: \n ·   · . · 1 · \n\n · 0 · , · 2  *(init:   · \n · . ·  " · “)*
- `query S_z`: 他們 · 來 ·  one ·  Possibly ·  such ·  will ·  these ·  possibly  *(init: {$ · .); · "; · ."); ·  \n  \n)*
- `query R`: -même · sel · 々 · ooo · amina · 've · ’ve · iling  *(init: 打量 · 技 · 在这样的 · upon · phase)*
- `query R_z`: [contains · -même · sel · 々 · 've · LE · ’ve · 're  *(init: phase · bank · 年第一季度 · Phase · _Index)*

**Top keys:**

-  I've read your body might react slightly better taking⟪ them⟫ in the
- . When Uranus strikes you know it! In⟪ astrology⟫ Uranus
-  doesn't quite fit with the PHP part as migrating⟪ emails⟫ from one
-  not intend to argue against the existence of Ediac⟪aran⟫ triplob
- , but it's like one big, ongoing Out⟪lander⟫ movie or
- , San Francisco or Seattle, try building [a⟪ store⟫] and
- , to expand the liberation aspect of veganism past⟪ animals⟫ alone?
-  This research was conducted to determine the professional values of⟪ nurses⟫ and the

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a Lawyer⏎⏎More Options⏎⏎Donald Sterling⟦,⟧  →   Lawyer⏎⏎More Options⏎⏎Donald⟪ Sterling⟫,  (0.63, h1)
- !⏎⏎⏎Saturday, November 8,⟦ ⟧  →  ⟪This⟫ blog  (0.47, h1)
-  Melissa ♥ Dog Lover ♥ Martin⏎   ⟦ ⟧  →   Fiery Cross by Diana Gab⟪ald⟫on  (0.78, h1)
-  Serpil}, title = {Professional Values⟦ in⟧  →  ⟪@⟫article  (0.60, h2)
-  readers trust me and my story?⏎⏎⟦ ⟧  →  ⟪Recently⟫,  (0.70, h0)
- agandsons8Haag and Sons⟦,⟧  →  ⟪Tag⟫ Archives  (0.34, h0)

#### L15 kv0 c103 (head h0) — work 0.020, rate 0.604 | cos(k, init)=0.07, cos(q, init)=0.02, cos(k, q)=+0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar · 武帝 ·  snapchat ·  creampie · 大麻 ·  Capcom · 牌照 ·  Disneyland  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n ·                     \r\n · \t\t\n\t\n)*
- `key S_z`:  Shaun ·  Yann · .Logger · 湘潭 ·  Jessie ·  Logger · Premium · _logger  *(init: .Format ·  .$ · \tReturns ·  tabla · /functions)*
- `key R`: ção · fie · 一 · 没有其他 · ções · usten · fce · 眼中的  *(init:  Aga · ukul · icals · 到此 ·  per)*
- `key R_z`: fce · fie · ção · 一 · 没有其他 · fb · 灾难 · far  *(init:  Aga · .alert ·  Warp · 政部 · ukul)*
- `query S`:  pornstar ·  salope · ventus ·  Blowjob ·  creampie ·  backpage ·  handjob ·  gangbang  *(init: 老少 ·  Embal · 少不了 · \r\n\t\t\r\n ·  sonor)*
- `query S_z`: 愈來愈 · 漢堡 ·  Monterey · doğan · Inflater ·  Cupertino ·  protagon · 緊緊  *(init: onav ·  Embal ·  embal · 少不了 · newsletter)*
- `query R`: , · 's · —not · —or · /m · -up · ort · -m  *(init:  Arts · 不住 · coding · .codec · 共用)*
- `query R_z`: /m · —not · -c · -m · —or · , · -n · -up  *(init: .codec · coding ·  Arts · 不住 · .kind)*

**Top keys:**

-  I've read your body might react slightly better taking⟪ them⟫ in the
-  bill on September 18th, 2⟪0⟫12
- , but it's like one big, ongoing Out⟪lander⟫ movie or
- posterous. First of all, his attitude towards⟪ women⟫ aren't
-  service, so I can't really comment on the⟪ security⟫ aspect of
- . When Uranus strikes you know it! In⟪ astrology⟫ Uranus
- , San Francisco or Seattle, try building [a⟪ store⟫] and
- ", "it makes no sense" or "the⟪ story⟫ lost its

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  in 70,000⟦ newborn⟧  →  ⟪m⟫uc  (0.61, h0)
-  Durmuş, Serpil}, title =⟦ {⟧  →  ⟪@⟫article  (0.67, h3)
-  hole is a region of space from which⟦ nothing⟧  →  ⟪Saturday⟫,  (0.74, h0)
- . The monestary belonged to the⟦ Catholic⟧  →  ⟪S⟫ant  (0.68, h0)
- Research paper example essay prompt: From Un⟦iline⟧  →  ⟪Research⟫ paper  (0.77, h0)
-  a Lawyer⏎⏎More Options⏎⏎Donald Sterling⟦,⟧  →  ⟪Skip⟫ to  (0.43, h3)

#### L15 kv0 c254 (head h3) — work 0.019, rate 0.601 | cos(k, init)=0.06, cos(q, init)=0.03, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar ·  creampie ·  snapchat · 武帝 · ottenham ·  Capcom ·  gangbang · NASDAQ  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n · \t\r\n\t\r\n ·         \r\n\r\n · \t\t\n\t\n)*
- `key S_z`:  Yann ·  Shaun · .Logger · Premium · 湘潭 ·  Jessie ·  Logger · _logger  *(init: \tbegin · \tfloat · _xx · .Month ·  Xiao)*
- `key R`: ção · fie · führ · usten · 眼中的 · chie · ções · 有这样的  *(init: ér · 压器 · edom ·  strang ·  (!()*
- `key R_z`: fie ·  use · fce · ção · fb · führ · 工作人员的 · 客运  *(init: 散射 ·  (!( ·  strang ·  repent ·  scattering)*
- `query S`:  pornstar ·  Blowjob ·  backpage ·  salope ·  creampie · loomberg ·  gangbang ·  handjob  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \n        \n        \n · \t\t\n\t\n · \t\r\n\t\r\n)*
- `query S_z`: Inflater · 漢堡 · ehme ·  Magnes · doğan · 狂犬 · 安息 · 引人入  *(init: 他现在 · 于是他 ·  ه · ///< · 我当时)*
- `query R`: , · —not · —or · ort · -c · /m · 's · -m  *(init: HEMA · ROAD · 撮 · 将这 ·  dov)*
- `query R_z`: —not · -c · /m · —or · -m · -t · ort · _j  *(init: ROAD · HEMA ·  pprint · 撮 ·  dov)*

**Top keys:**

-  I've read your body might react slightly better taking⟪ them⟫ in the
-  bill on September 18th, 2⟪0⟫12
- , but it's like one big, ongoing Out⟪lander⟫ movie or
- . When Uranus strikes you know it! In⟪ astrology⟫ Uranus
-  doesn't quite fit with the PHP part as migrating⟪ emails⟫ from one
-  service, so I can't really comment on the⟪ security⟫ aspect of
- posterous. First of all, his attitude towards⟪ women⟫ aren't
- ", "it makes no sense" or "the⟪ story⟫ lost its

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  researchers from the London School of Hygiene⟦ &⟧  →  ⟪New⟫ Research  (0.84, h0)
- . Here’s the data from 2⟦0⟧  →  ⟪With⟫ the  (0.71, h0)
- ⏎⏎After King Ferdinand II⟦ of⟧  →  ⟪S⟫ant  (0.66, h0)
- ⏎⏎Find a Lawyer⏎⏎More Options⏎⏎⟦Donald⟧  →  ⟪Skip⟫ to  (0.59, h3)
-  a heavyweight star whose remnant core exceeds⟦ the⟧  →  ⟪Saturday⟫,  (0.76, h0)
-  Tuğba and Çelik Durmuş⟦,⟧  →  ⟪@⟫article  (0.74, h0)

### L15 kv1

#### L15 kv1 c98 (head h7) — work 0.025, rate 0.752 | cos(k, init)=0.04, cos(q, init)=0.20, cos(k, q)=+0.33

**Lens reads (trained; init in parentheses):**

- `key S`:  Ranh · rarian · 诛仙 · GRADE · buquerque ·  pornstar · ibaldi · ansomware  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n · \t\t\n\t\n)*
- `key S_z`: GRADE · rarian ·  reimburse · .GetType · ião · maak ·  unzip · uffman  *(init:  Hence ·  dalle ·  eller ·  estas ·  alle)*
- `key R`: , · / · —the · —not · —or · inkle · —as · yla  *(init: anan · issons · 颐 · 大林 · eryl)*
- `key R_z`: —not · —the · —or · —as · yla · —at · inkle · /  *(init:  quartz · 大林 · 石英 · eryl ·  Sin)*
- `query S`: 布里 · xBA · 王大 ·  Gere · “A · 浏 · 唾 · 呂  *(init:  Aussie · 下级 · 翟 ·  Reggie ·  Valerie)*
- `query S_z`: xda · .aw · xEA · INGLE · [Double · 布里 · (dm · xFB  *(init: 下级 · Chance · 货车 ·  Lime · 翟)*
- `query R`: -m · /m · -c · /d · 的同时 · -t · MOTE · -to  *(init: 之门 · 信息等 · 之光 · 国情 · aro)*
- `query R_z`: -m · /m · -c · -j · /d · -t · -d · clude  *(init: .*( · -driven · ':[ · 之源 · 之光)*

**Top keys:**

- , like the time he refused to rent apartments to⟪ black⟫ people,
- Heath: It seems hard to imagine a competitive⟪ Democrat⟫ in 
-  and blamelessly trumpets the truths of how unsustainable⟪ meat⟫ production and
-  extremely rare exceptions, they're also stripped of their⟪ voluntary⟫ mobility,
- ⏎⏎At the same time, the teaching population in⟪ urban⟫ public schools
-  We asked why can’t we do that in the⟪ hardware⟫ itself?
- ella.” The FDA states that all eggs should be⟪ cooked⟫ for at
-  you would have loved that particular kind :-).⏎⏎⟪Broken⟫ Bones⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 15 Portland, OR⏎⏎Center for⟦ Problem⟧  →  ⟪2⟫0  (0.92, h7)
-  Gupta et al. raise important issues regarding⟦ molecular⟧  →  ⟪⏎⏎⟫Volume  (0.78, h7)
-  dead or missing after cyclone⏎⏎The⟦ Associated⟧  →  ⟪Despite⟫ disaster  (0.90, h7)
-  of public policy at John Jay College of⟦ Criminal⟧  →  ⟪With⟫ the  (0.81, h7)
- muş, Serpil}, title = {⟦Professional⟧  →  ⟪@⟫article  (0.87, h7)
- 69463776⟦_a⟧  →  ⟪Say⟫ it  (0.83, h7)

#### L15 kv1 c47 (head h7) — work 0.025, rate 0.754 | cos(k, init)=0.04, cos(q, init)=0.12, cos(k, q)=-0.06

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar ·  Ranh · maak · buquerque · GRADE · rash · aguay · forgettable  *(init:  Bray · 亿万 · áh · 海面 · .fm)*
- `key S_z`: GRADE · maak · rarian · oftware · ujan · marshal ·  unzip · uffman  *(init: áh · 亿万 · _tv · _EXEC · _hd)*
- `key R`: , · / · —not · —a · —at · —the · —in · aven  *(init: 六百 · 而出 · 】, ·  Princ · ikip)*
- `key R_z`: —not · , · (a · —at · —a · /a · —the · /  *(init: 耶稣 · 同样的 ·  Jesus ·  emacs · 六百)*
- `query S`:   · \n · . · 1 · \n\n ·  \n · 2 ·     *(init: edu · gv · 9 · 明明是 · ismus)*
- `query S_z`: 自已 · ные ·  \t ·  its ·  that · 他們 ·  those ·  will  *(init:  edu · 明明是 · gv · 分析法 · φα)*
- `query R`: /of · /from · 는 · sic · yen · variants · >& · ])),  *(init: inspace · olist · hton ·  Gordon · nbsp)*
- `query R_z`:  \t · /of · >& · 의 · ])), ·  \t\t · variants · 는  *(init:  Gordon · inspace · mb · .GetKey ·  Slam)*

**Top keys:**

-  and blamelessly trumpets the truths of how unsustainable⟪ meat⟫ production and
-  and exciting adore you have already been wishing for or⟪ perhaps⟫ an unw
- , like the time he refused to rent apartments to⟪ black⟫ people,
-  are many times stronger than they were when they were⟪ organic⟫ as part
- Heath: It seems hard to imagine a competitive⟪ Democrat⟫ in 
- ella.” The FDA states that all eggs should be⟪ cooked⟫ for at
- ⏎⏎At the same time, the teaching population in⟪ urban⟫ public schools
-  is a benign hyperplasia of the breasts in⟪ men⟫. This

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  2015 Portland, OR⟦⏎⏎⟧  →  ⟪2⟫0  (0.89, h7)
-  ichnogenus Nenoxites.⟦⏎⏎⟧  →  ⟪Recently⟫,  (0.92, h7)
-  Example of a Private Hospital}, journal =⟦ {⟧  →  ⟪@⟫article  (0.64, h7)
-  tax breaks, and here's why:⟦⏎⏎⟧  →  ⟪Some⟫ provincial  (0.91, h7)
-  find the real problems affecting the Dodgers.⟦⏎⏎⟧  →  ⟪What⟫'s  (0.89, h7)
- ⏎⏎⏎⏎In my last blog post I argued⟦ that⟧  →  ⟪Say⟫ it  (0.72, h7)

#### L15 kv1 c204 (head h5) — work 0.023, rate 0.763 | cos(k, init)=0.09, cos(q, init)=0.03, cos(k, q)=-0.04

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar · 火烧 ·  handjob ·  Blowjob · aravel · ventus · rightness ·  jsonify  *(init:         \r\n\r\n · trx ·  [… ·  Hermann · 國內外)*
- `key S_z`: GRADE · marshal · ujan · uffman ·  unzip · _dashboard · IGATION · maak  *(init: (folder ·  Hermann · /usr ·  Werner · (sqrt)*
- `key R`: , · —the · —not · inkle · —if · —or · ahn · —in  *(init: 各族人民 · /AFP · ^. · 碎 · entry)*
- `key R_z`: —not · , · —the · —or · inkle · —if · -a · —a  *(init: 各族人民 ·  fracture · 各级政府 · ^. · 電子郵件)*
- `query S`: kamp · IRA ·  khay · ARIA · Callable · GRP · DRV · AGMA  *(init: chw · 族长 · furt · 长治 ·  Brux)*
- `query S_z`:  IRA ·  Maggie · California · .FLAG · FLAG ·  République · AGMA · NAV  *(init: furt · 族长 · chw · 皇甫 · 浦江)*
- `query R`: 方面的 · oscopic ·  and · eres ·  of · ritable · ills · stanbul  *(init: 惑 · 脚下 · 有一份 · 拔 · 鬆)*
- `query R_z`: oscopic · 方面的 · 组成部分 · stanbul · eres · 和部分 · /H · /system  *(init: 有一份 · 脚下 · 惑 · mentation · [Int)*

**Top keys:**

-  and blamelessly trumpets the truths of how unsustainable⟪ meat⟫ production and
- ?⏎I can't pick just one. Anything⟪ by⟫ Kasie
-  the Uranus transit.⏎⏎Some common manifestations of⟪ ดู⟫ดวง วัน
- .05 ERA.⏎⏎How did the Dodgers⟪ defense⟫ get so
- : Well, in 2016,⟪ Trump⟫ spent around
-  and thinking about taking over the counter items to boost⟪ fertility⟫.⏎⏎
-  are many times stronger than they were when they were⟪ organic⟫ as part
- ⏎⏎At the same time, the teaching population in⟪ urban⟫ public schools

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ucopolysaccharidosis type⟦ III⟧  →  ⟪m⟫uc  (0.82, h5)
- 44 23⏎  •⟦ Visitor⟧  →  ⟪•⟫ E  (0.96, h5)
-  just one week after Cyclone Narg⟦is⟧  →  ⟪Despite⟫ disaster  (0.82, h7)
- ⏎⏎⏎I've been meaning to write this⟦ post⟧  →  ⟪Wednesday⟫,  (0.90, h5)
- .)⏎⏎The term "schizophrenia⟦"⟧  →  ⟪Thursday⟫,  (0.76, h7)
-  Ahead of the second debate between Alex Sal⟦mond⟧  →  ⟪Scott⟫ish  (0.86, h7)

#### L15 kv1 c123 (head h4) — work 0.022, rate 0.588 | cos(k, init)=0.04, cos(q, init)=0.04, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`: ELE · illion · GIN · ISTA · eka · .te · 提拉 · ，《  *(init: 其他媒体 ·  relent · ewiz · ywords · 的過程中)*
- `key S_z`: ELE · ucas ·  Gin · tika · .te · пря · 管子 · 压机  *(init:  partis ·  enthusiasts · 尔基 · .Expect ·  horse)*
- `key R`: 其他 · 技术 ·  nemlig · 社会 ·  and · 个人 · ayaan · 技术手段  *(init:  versus ·  vs · 而非 ·  rather · 而言)*
- `key R_z`: 技术 · 其他 · 社会 · 个人 ·  और · 生活 · 服务 ·  và  *(init: /desktop ·  versus ·  olarak · 来看 · /local)*
- `query S`:  pornstar ·  Blowjob · ventus ·  salope ·  backpage ·  gangbang ·  creampie ·  handjob  *(init:   · “ ·  " · \n · ablish)*
- `query S_z`: Inflater · buquerque · 越來越多 ·  Magnes · doğan ·  Nationwide ·  rampage · 緊緊  *(init: ها · -make · pike · 其实是 · avors)*
- `query R`: , · —not · —or · ort · —but · -c · -in · -m  *(init: regular · 原地 ·  regular ·  voluntary · 好在)*
- `query R_z`: —not · -c · —or · —but · -m · , · -A · —a  *(init: regular · 原地 ·  voluntary ·  regular · Regular)*

**Top keys:**

-  and culturally derived needs of its individual constituents. A⟪.⟫ R.
-  utilise the brighter muscle groups while losing gyno removal⟪ surgery⟫ korea
-  unknown cause" is a better term. 1⟪.⟫⏎If
- mca of formatting cover letter ymca res⟪.⟫ Irvington
- ?⏎⏎Oh yeah…⏎⏎Calder is great⟪ Caesar⟫, inspired
-  ideological state.⏎⏎Divination of Temporal Power⟪⏎⏎⟫During this
-  to this threat to their security.⏎⏎Military changes⟪⏎⏎⟫The new
-  below.⏎⏎  • Soya Isoflav⟪ones⟫ and Vit

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎Find a Lawyer⏎⏎More Options⏎⏎⟦Donald⟧  →  ⟪Skip⟫ to  (0.93, h4)
- muş, Serpil}, title = {⟦Professional⟧  →  ⟪@⟫article  (0.88, h4)
- 2006⏎⏎Twenty-Nine⟦ Medical⟧  →  ⟪Thursday⟫,  (0.88, h4)
- March 2007⏎⏎⏎Es⟦cher⟧  →  ⟪⏎⏎⟫Volume  (0.70, h4)
- ⏎⏎Predator of Flame⏎⏎Laura a⟦woke⟧  →  ⟪Pred⟫ator  (0.69, h4)
-  SUNY⏎Site Menu ▼⏎⏎Cr⟦imes⟧  →  ⟪2⟫0  (0.69, h4)

### L19 kv0

#### L19 kv0 c252 (head h1) — work 0.033, rate 0.487 | cos(k, init)=0.05, cos(q, init)=-0.03, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar · ventus · 本命 · sert ·  creampie ·  Gundam ·  handjob · ablish  *(init: ropy · shell · . ·   · 理事会)*
- `key S_z`: lew · aign · ULE · 双层 · BILE · urus · .utils · icone  *(init: 堕落 ·  banking · spring · 理事会 ·  linkage)*
- `key R`: ič · ação · idade · ing · ité · ัน · anje · و  *(init: o · dar · c · dan · enda)*
- `key R_z`: 单曲 · ação · ัน · idade · و · 广告 · _conf · ič  *(init:  astonishing · cool · 公司治理 · dar ·  Moz)*
- `query S`: ehme · 引人入 · ignano ·  gangbang ·  Ranh ·  backpage · IDEO ·  salope  *(init:   · \n · . · “ ·  ")*
- `query S_z`: 引人入 · ehme · INGLE · 新光 · .TryParse · 大聲 · ================================================ · RequiredMixin  *(init: ode · çon · ış · eki · former)*
- `query R`: , · /m · —not · /f · -to · —or · -c · -in  *(init: ltr · 在内 · 技 · ugi · я)*
- `query R_z`: /f · —not · /m · /s · -c · , · —even · -to  *(init: ltr ·  Assign · ugi · 在内 ·  PTS)*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
-  okay : Action, activity and the chance to play⟪⏎⏎⟫56
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
- 11 Oct / Nov 2009⟪⏎⏎⟫Pin It
- ⏎⏎Briefly, the problem is: for my⟪ Sprint⟫ bill on
-  is the attraction for you in starting new companies like⟪ Cent⟫ice?
- yspyt Formation of the northern Siberian Platform⟪.⟫ The age
-  science by showing us the inner workings of our brains⟪⏎⏎⟫The incredible

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎Liberation Veganism understands and⟦ blame⟧  →   liberation aspect of veganism past⟪ animals⟫ alone  (0.50, h1)
-  insight. But here’s what a recent⟦ stay⟧  →   perspective of a non-Sc⟪ot⟫ who  (0.32, h1)
-  to be more energetic we get to meet⟦ Julius⟧  →  Julius⟪ Caesar⟫,  (0.62, h1)
- 2 0 1 4 Each⟦ location⟧  →  Restaurant⟪ Development⟫ &  (0.29, h2)
-  and control of proteostasis⏎⏎Each⟦ cell⟧  →   and control of proteostasis⟪⏎⏎⟫Each  (0.26, h2)
-  and makes a living with the profession.⟦ Objective⟧  →   Serpil}, title = {⟪Professional⟫ Values  (0.30, h1)

#### L19 kv0 c253 (head h1) — work 0.027, rate 0.488 | cos(k, init)=0.00, cos(q, init)=0.03, cos(k, q)=-0.31

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar · ventus · 本命 · sert ·  Gundam ·  creampie ·  handjob · ablish  *(init:  borg · borg · cls · aka · ALA)*
- `key S_z`: DEV · icone · Dry · ULE · grade · 终身 · lew · idle  *(init: )(( ·  aka · >:: ·  borg · =~)*
- `key R`: ação · idade · ič · ité · ing · anje · ัน · ación  *(init: urt · 好不 ·  prim ·  traduc · 的稳定)*
- `key R_z`: ação · idade · 单曲 · 定会 · ัน · ación · و · 脸上  *(init: 的稳定 ·  traduc ·  '-', ·  Esta · 言语)*
- `query S`:   · . · \n ·    ·  to ·  that ·  a · )  *(init:   ·  " · \n · “ · .)*
- `query S_z`:  its ·  that ·  their · 他們 · \tand ·  these ·  are · —with  *(init: ="${ · roys · ahan · itest · akat)*
- `query R`: /from · /of ·  the · rog · 的问道 · ces · ifice · /to  *(init: 武林 ·  tài · 腕 · ρισ · rah)*
- `query R_z`: /from · /of · .; · /to · yel · 其在 · rog · variants  *(init: 武林 ·  tài · 腕 · chement · rah)*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
-  okay : Action, activity and the chance to play⟪⏎⏎⟫56
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
- ⏎⏎Briefly, the problem is: for my⟪ Sprint⟫ bill on
- 11 Oct / Nov 2009⟪⏎⏎⟫Pin It
- yspyt Formation of the northern Siberian Platform⟪.⟫ The age
-  topic of campaign finance is again dominating the political conversation⟪.⟫ The Social
-  mind that I approached the adaptation of the old Atari⟪ Cent⟫ipede

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  failure. ⏎⏎My group is interested⟦ in⟧  →   dynamics and control of⟪ prote⟫ost  (0.29, h1)
-  programming installed during the transformation.⏎⏎In⟦ the⟧  →  ⏎⏎To put it simply,⟪ rob⟫ians  (0.15, h1)
- I want to inform you of my dissatisfaction⟦ with⟧  →  S⟪print⟫ Next  (0.40, h1)
-  ad network available to just about everyone,⟦ and⟧  →  ⏎⏎Ad Rank Illustration⏎⏎⟪Google⟫ Ads  (0.20, h1)
- eters an order of magnitude more sensitive so⟦ that⟧  →   patented coded-aperture technology for⟪ scientific⟫ research  (0.26, h1)
-  that those details are out of the way⟦,⟧  →  ⏎⏎Information on the use of⟪ egg⟫ whites  (0.11, h1)

#### L19 kv0 c254 (head h3) — work 0.025, rate 0.491 | cos(k, init)=-0.07, cos(q, init)=-0.02, cos(k, q)=+0.15

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar · ventus ·  creampie · 本命 · sert ·  Gundam · ablish ·  handjob  *(init:  Rh ·  Aaron · 向荣 ·  Hol · 柒)*
- `key S_z`: lew · 双层 · .utils · CTL · Encoder · aign · icone · angelo  *(init: ин · 讨 · 向荣 · 第八 ·  Aaron)*
- `key R`: ič · ação · ité · idade · ัน · ing · ively · و  *(init: incip ·  \\/ · ين · alm · arte)*
- `key R_z`: 单曲 · ัน · و · \tload · ič · ação · 广告 · idade  *(init: incip · 母语 · 赫尔 · 通知我们 ·  vesc)*
- `query S`: 樋 · ].' · 闆 · 專區 · 電梯 · ':'' · 專欄 · ,False  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n ·                     \r\n)*
- `query S_z`: []} · 樋 · ████ · .PrimaryKey · ettino · 天秤 · EXIST · DetailView  *(init: 派出所民警 · 吉林省 · Danny · 钮 · 財政)*
- `query R`:  and · ört · ills ·  whereby ·  alone · SHIP · /system · -based  *(init: iona · [][] · heden · {x · 治)*
- `query R_z`: SHIP · /system ·  and ·  и ·  è · 般的 ·  adalah · /object  *(init: {x ·  Please ·  Constant · iona · (fh)*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
-  okay : Action, activity and the chance to play⟪⏎⏎⟫56
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
- 11 Oct / Nov 2009⟪⏎⏎⟫Pin It
- yspyt Formation of the northern Siberian Platform⟪.⟫ The age
-  is the attraction for you in starting new companies like⟪ Cent⟫ice?
- ⏎⏎Briefly, the problem is: for my⟪ Sprint⟫ bill on
-  topic of campaign finance is again dominating the political conversation⟪.⟫ The Social

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  makes a living with the profession. Objective⟦:⟧  →   Serpil}, title = {⟪Professional⟫ Values  (0.37, h2)
- ⏎⏎⏎⏎In my last blog post I argued⟦ that⟧  →   loud it’ll be okay :⟪ Action⟫,  (0.25, h2)
-  and control of proteostasis⏎⏎Each⟦ cell⟧  →   and control of proteostasis⟪⏎⏎⟫Each  (0.24, h3)
-  to just about everyone, and as such⟦,⟧  →   New Google Ads Have a Low⟪ Ad⟫ Rank  (0.16, h2)
- ⏎⏎  • Soya Isoflav⟦ones⟧  →   Isoflavones⏎⏎Dos⟪age⟫ and  (0.31, h3)
-  disorder.)⏎⏎The term "schizophren⟦ia⟧  →   of “Schizophrenia”⟪⏎⏎⟫Ex  (0.15, h3)

#### L19 kv0 c203 (head h3) — work 0.019, rate 0.451 | cos(k, init)=-0.01, cos(q, init)=0.11, cos(k, q)=-0.26

**Lens reads (trained; init in parentheses):**

- `key S`: 布局 · 痕 · folios · %^ ·  mixin · ^) · 露水 · 床位  *(init:  collusion ·  mutually · 互通 ·  conversations ·  diplom)*
- `key S_z`: (pad · .press ·  moveTo · 床位 · .setTitle · 分手 · 轉換 · 入场  *(init:  mutually ·  collusion · 在一起 · 在一起的 · 互通)*
- `key R`: 和处理 · edly ·  \n · /rem · ão · ibil · OrCreate · /search  *(init: between ·  between · 在一起的 · ality · 在一起)*
- `key R_z`: /search · 和处理 · ね · Jwt · SIG · lp · 瘀 · Two  *(init: between ·  between ·  mellem ·  Between · Between)*
- `query S`:  pornstar ·  backpage ·  Blowjob ·  gangbang ·  salope ·  Ranh ·  creampie ·  handjob  *(init: reds ·  pairwise · ability ·  playable ·  pointer)*
- `query S_z`: .TryParse · INGLE ·  insp · #create ·  Exped ·  THROW ·  Tham · .linalg  *(init: Pairs ·  detects ·  detect ·  parses ·  grains)*
- `query R`: , · —not · / · -d · —or · -to · /m · /d  *(init:  teamwork · 之交 · 相遇 ·  matchups · 比值)*
- `query R_z`: —not · , · -d · /m · -c · /d · -s · /f  *(init:  collaboration · 比值 · 相遇 ·  teamwork · Ratio)*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
-  okay : Action, activity and the chance to play⟪⏎⏎⟫56
- 11 Oct / Nov 2009⟪⏎⏎⟫Pin It
- yspyt Formation of the northern Siberian Platform⟪.⟫ The age
-  Windows Server 2003 on my network⟪.⟫ But what
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
-  topic of campaign finance is again dominating the political conversation⟪.⟫ The Social
-  science by showing us the inner workings of our brains⟪⏎⏎⟫The incredible

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a Mommy does that to you.⟦ Time⟧  →   Mommy does that to you⟪.⟫ Time  (0.24, h3)
-  • Hiya Claire, I am by⟦ no⟧  →  Soya Isoflavones⟪⏎⏎⟫Dos  (0.22, h3)
-  software, but not so great at making⟦ user⟧  →   That's more natural for video⟪ discovery⟫,  (0.21, h3)
-  a foreign country. Then there’s the⟦ little⟧  →   counters that it’s a funny⟪ sort⟫ of  (0.14, h3)
-  usain bolt⏎⏎Yet you write an⟦ undergraduate⟧  →   underlying theme to buy expository⟪ formatting⟫ cover  (0.16, h3)
-  fate or destiny. As soon as your⟦ life⟧  →   your own astrological chart which⟪ reveals⟫ your  (0.19, h3)

### L19 kv1

#### L19 kv1 c253 (head h4) — work 0.033, rate 0.371 | cos(k, init)=-0.06, cos(q, init)=-0.16, cos(k, q)=-0.42

**Lens reads (trained; init in parentheses):**

- `key S`:   · \n ·  " ·  ** · . ·    · \n\n · **  *(init: 札 · 克拉 · Instr ·  bart · mh)*
- `key S_z`: --) ·  _) ·  "); · 它们的 · 他们的 ·  *, · 它们 · --;  *(init: Instr · 札 · 克拉 · وب · .sys)*
- `key R`: !” · ?” · ？” · FromFile · 时起 · 以下内容 · ?”, · 闻言  *(init: oll · allo · olarity · oller · elves)*
- `key R_z`: !” · ?” · ?”, · FromFile · 时起 · ？” ·  ” · fes  *(init:  clav · olarity · _Color ·  camb · oll)*
- `query S`:  pornstar ·  gangbang ·  Blowjob ·  backpage · ilmington ·  salope ·  Ranh ·  handjob  *(init:   · \n · . ·  " · \n\n)*
- `query S_z`: 新光 · INGLE · .TryParse · 開箱 · 引人入 · nacht · DataProvider · ilmington  *(init: 不过 · ") · \\") · ", · "),)*
- `query R`: , · / · /m · —not · -to · /s · -ish · -based  *(init:  \n · pek · 非常 · ů · ushman)*
- `query R_z`: /m · /s · —not · /f · -c · /c · / · -to  *(init: 最 ·  \n · 非常 · _JO · pek)*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
-  okay : Action, activity and the chance to play⟪⏎⏎⟫56
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
- yspyt Formation of the northern Siberian Platform⟪.⟫ The age
- ians who had been subjected to the roboticization process⟪.⟫ Now 
- 11 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  science by showing us the inner workings of our brains⟪⏎⏎⟫The incredible
-  topic of campaign finance is again dominating the political conversation⟪.⟫ The Social

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  for Problem-Oriented Policing⏎⏎⟦Power⟧  →  2015 POP Conference⟪⏎⟫Oct  (0.30, h6)
- ⏎  • Visitor Address⏎    Th⟦orm⟧  →  ishchenko@uib.no⟪⏎⟫   (0.52, h4)
- ya Claire, I am by no means⟦ well⟧  →  Soya Isoflavones⟪⏎⏎⟫Dos  (0.15, h6)
-  software allows scientists to explore the brain like⟦ never⟧  →  ⟪In⟫credible  (0.34, h6)
-  and ideological state.⏎⏎Divination of⟦ Temp⟧  →  ⟪The⟫ State  (0.22, h6)
-  ensure that your ads are always going to⟦ operate⟧  →  ⟪Why⟫ Your  (0.21, h6)

#### L19 kv1 c255 (head h6) — work 0.028, rate 0.371 | cos(k, init)=0.05, cos(q, init)=-0.02, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`:   · \n ·  " ·  ** · . ·    · ** · \n\n  *(init: \t\t\t\t\r\n ·         \n        \n        \n ·         \r\n\r\n · \r\n\t\t\r\n ·                     \r\n)*
- `key S_z`:  *, ·  _) ·  "); ·  %) ·  )( ·  ** ·  }); · 他们的  *(init:  द · (screen ·  leit ·  cht · \tsave)*
- `key R`: !” · ?” · ？” · 时起 · ?”, ·  ” · 闻言 ·  \n  *(init: ...) · ...). · ...] ·  ...) ·  ...)*
- `key R_z`: !” · ?” · ?”, · ？” ·  ” · 时起 · FromFile · ,count  *(init: ...) · ...] ·  ...) · ...). ·  compositions)*
- `query S`:   · \n · . · \n\n · 1 · 2 · 0 ·     *(init: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\t\n\t\n ·  sophistic)*
- `query S_z`:  that ·  to ·  its · —with ·  has ·  some ·  That ·  will  *(init:  Rodr ·  Melissa · 大吉 · .sax · Forgery)*
- `query R`: /of · /from · rog · wards · 回事 · ooo · /her ·  the  *(init: idin ·  salah ·  (?) · 中的一 · 阵)*
- `query R_z`: /of · /from · rog · wards · sid · 'll · sir · ooo  *(init: idin · 存的 · Profit ·  ether ·  →)*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
-  okay : Action, activity and the chance to play⟪⏎⏎⟫56
- yspyt Formation of the northern Siberian Platform⟪.⟫ The age
- ians who had been subjected to the roboticization process⟪.⟫ Now 
- 11 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  science by showing us the inner workings of our brains⟪⏎⏎⟫The incredible
-  topic of campaign finance is again dominating the political conversation⟪.⟫ The Social

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Fisher of IMST Corp., Houston,⟦ to⟧  →  ⟪What⟫ Are  (0.47, h6)
- 0 1 4 Each location features⟦ a⟧  →  1 4 Each location features⟪ a⟫ schedule  (0.40, h6)
- , November 12, 2⟦0⟧  →   12, 2⟪0⟫0  (0.43, h5)
-  is the world's largest ad network available⟦ to⟧  →  ⟪Why⟫ Your  (0.32, h6)
-  8, 2014⟦⏎⏎⟧  →  ⟪This⟫ blog  (0.24, h5)
-  black hole is a region of space from⟦ which⟧  →   August 6, 2⟪0⟫1  (0.32, h6)

#### L19 kv1 c104 (head h6) — work 0.017, rate 0.376 | cos(k, init)=0.14, cos(q, init)=0.02, cos(k, q)=-0.04

**Lens reads (trained; init in parentheses):**

- `key S`:   · \n ·  " · . ·  ** ·    ·  “ · "  *(init: rior · 穿刺 · igenous · ventus · ricular)*
- `key S_z`: )=( ·  )( ·  *, ·  *) · ^) · 它们的 ·  "); · 它们  *(init: rior · 荣获 · 肌肤 ·  indigenous · during)*
- `key R`: !” · ？” · ?” · 闻言 · ")== ·  \n · ()? · ?”,  *(init: eger · uva · ugins · lies · andise)*
- `key R_z`: !” · ？” · 闻言 · ！” · ?” · ?”, · fileName · /")  *(init: ugins ·  ie · andise · 动脉 · uva)*
- `query S`: \r\n\t\t\r\n · kho · zez · (dateTime · _SYN ·         \r\n\r\n · tav · \tfp  *(init:  pornstar · ventus ·  creampie · ablish · sword)*
- `query S_z`: kho · tav · \tfull · _DIV ·  mét ·  synchronized ·  Ox · √  *(init:  apoptosis · byss · 殉 · 抗争 ·  tokenize)*
- `query R`: 的同时 · anging · 万人民币 · 蹋 · 磨 · /Delete · activ · UNA  *(init:  during · during ·  within · 贯穿于 ·  through)*
- `query R_z`: 蹋 · UNA · 磨 · 的同时 · .Enums ·  framing ·  Continuing · anging  *(init: during ·  during · 贯穿 ·  durante ·  During)*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
- yspyt Formation of the northern Siberian Platform⟪.⟫ The age
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
-  okay : Action, activity and the chance to play⟪⏎⏎⟫56
- ians who had been subjected to the roboticization process⟪.⟫ Now 
-  science by showing us the inner workings of our brains⟪⏎⏎⟫The incredible
-  providing evidence to Patrick Fitzgerald by out lawyering him⟪.⟫ (I
- 11 Oct / Nov 2009⟪⏎⏎⟫Pin It

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Portland, OR⏎⏎Center for Problem-O⟦rient⟧  →  2015 POP Conference⟪⏎⟫Oct  (0.42, h6)
-  the Astros have a worse record in the⟦ National⟧  →  ⟪What⟫'s  (0.35, h6)
-  and ideological state.⏎⏎Divination of⟦ Temp⟧  →  ⟪The⟫ State  (0.22, h6)
-  a schedule and score board that showcase local⟦ high⟧  →  Restaurant Development & Design⟪⏎⏎⟫F  (0.29, h6)
-  Illness⏎⏎by the late Carl C⟦.⟧  →  , 2006⟪⏎⏎⟫Twenty  (0.24, h6)
- 000 to take military training course⟦⏎⏎⟧  →  0 to take military training course⟪⏎⏎⟫With  (0.52, h7)

#### L19 kv1 c69 (head h5) — work 0.015, rate 0.404 | cos(k, init)=0.11, cos(q, init)=0.03, cos(k, q)=-0.23

**Lens reads (trained; init in parentheses):**

- `key S`: \n ·   · \n\n · . · 5 · 2 · 1 · 8  *(init: “ ·   ·  " ·  pornstar · ()*
- `key S_z`: ización · cation · ION · 张力 · ibration · ions · )f · [K  *(init:  `( ·  "( · (-- · $( · %()*
- `key R`: eral · 一品 · 一书 · 多月的 · gaard · mun · eenth · efe  *(init: otropic · lessly · atters · imbabwe · urd)*
- `key R_z`: 戰 · 中央空调 · 一品 · 多月的 · jh · efe ·  ph · eral  *(init: imbabwe · otropic · Fuck ·  beige · .params)*
- `query S`:  gangbang ·  Blowjob ·  backpage · ignano · ilmington · 引人入 ·  bdsm ·  pornstar  *(init: getID ·  repet · 菲菲 · (click · imei)*
- `query S_z`: 新光 · .TryParse · 引人入 · ignano · .djangoproject ·  Nationwide ·  numRows · RequiredMixin  *(init:  CPS ·  Cure · (click · olves ·  solves)*
- `query R`: , · /m · / · -based · /s · -to · —not · /f  *(init: 堪 · 文中的 ·  insn · 埋在 · 酷的)*
- `query R_z`: /m · /s · /f · —not · , · -s · -c · -to  *(init:  "</ · 酷的 · 堪 · Interrupt ·  insn)*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
-  okay : Action, activity and the chance to play⟪⏎⏎⟫56
- yspyt Formation of the northern Siberian Platform⟪.⟫ The age
- ians who had been subjected to the roboticization process⟪.⟫ Now 
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
- 11 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  topic of campaign finance is again dominating the political conversation⟪.⟫ The Social
-  favorite videos, then share those videos with their friends⟪.⟫⏎⏎"It

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  people have been severely affected.⏎⏎A⟦ye⟧  →   been severely affected.⏎⏎A⟪ye⟫ A  (0.64, h5)
- ID.⏎⏎Mutations in the G⟦NS⟧  →  ⏎⏎Mutations in the G⟪NS⟫,  (0.22, h5)
- 09⏎⏎Expelled from its M⟦anta⟧  →  ⏎⏎Expelled from its M⟪anta⟫ military  (0.76, h5)
-  IDF updates its gender policies⏎⏎Female politicians⟦ f⟧  →  Female politicians f⟪ume⟫,  (0.96, h5)
- chorr 33).⏎⏎Y⟦m⟧  →  Formatting cover letter ym⟪ca⟫⏎⏎  (0.43, h5)
-  are given another position as the company j⟦ock⟧  →   another position as the company j⟪ock⟫e  (0.69, h5)

### L23 kv0

#### L23 kv0 c91 (head h2) — work 0.013, rate 0.489 | cos(k, init)=0.08, cos(q, init)=0.10, cos(k, q)=+0.61

**Lens reads (trained; init in parentheses):**

- `key S`:  Si ·  La · \t\t\n\t\n ·  At · \t\t\t\t\r\n · \r\n\t\t\r\n ·  For ·  Be  *(init: eton · #### · sequ ·        \n\n ·  Peg)*
- `key S_z`:  Vous ·  Cette · \tnot ·  Mais · 但那 · \tmy · .The ·  Essa  *(init: sequ · illegal ·  illegal · #### ·  Reception)*
- `key R`: /** · </think> · comings · ington · chers · accueil · oretical · %",  *(init: ### · 您可能 ·     · #### · ##)*
- `key R_z`: 回程 · /** ·  Stories · 转弯 ·  Carm ·  precaution · ński · (th  *(init: ### ·     ·  office · --- · For)*
- `query S`: \t\r\n\t\r\n · \t\t\n\t\n · \r\n\t\t\r\n ·  the · \t\t\t\t\r\n · \tcnt · , · \tpp  *(init:   · \n ·  " · . · “)*
- `query S_z`:  Mais · Mais ·  Este ·  が ·  Must ·  Pour ·  Your · не  *(init: otted · RED · IGIN · 失败 · Floor)*
- `query R`: iget · 与前 · #### · igi · ер · 又称 · +: · =======  *(init: 等等 ·  ##### ·  etc · #### · ##)*
- `query R_z`:  wildfire · 与前 · iget · zh · igi · deg ·  Jef · complete  *(init: ugia · --- ·  ##### ·  whe · ***)*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
- mca of formatting cover letter ymca res⟪.⟫ Irvington
-  different approach to interpretation of such ichnofabrics⟪.⟫⏎⏎Most
- ⏎⏎Sacrifices - section by section⏎⏎⟪But⟫ Secretly
- olkoff limit following a supernova explosion.⏎⏎⟪More⟫ than two
-  okay : Action, activity and the chance to play⟪⏎⏎⟫56
-  save him from the barbaric deviation of his philosophy⟪.⟫⏎⏎⏎an
-  happen to get home upgrades in the process.⏎⏎⟪And⟫ how

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  human liberation and racial and social justice.⟦⏎⏎⟧  →   and racial and social justice.⟪⏎⏎⟫L  (0.97, h2)
-  save as they are the solid ones.⟦⏎⏎⟧  →   they are the solid ones.⟪⏎⏎⟫Rep  (0.94, h2)
-  backwards with regard to the First Amendment.⟦⏎⏎⟧  →   regard to the First Amendment.⟪⏎⏎⟫We  (0.94, h2)
-  risk than regular day-to-day living.⟦⏎⏎⟧  →   regular day-to-day living.⟪⏎⏎⟫Now  (0.91, h2)
-  values of religious male and female soldiers.”⟦⏎⏎⟧  →   religious male and female soldiers.”⟪⏎⏎⟫R  (0.87, h2)
-  from the barbaric deviation of his philosophy⟦.⟧  →   barbaric deviation of his philosophy⟪.⟫⏎⏎⏎  (0.93, h2)

#### L23 kv0 c111 (head h2) — work 0.012, rate 0.599 | cos(k, init)=0.12, cos(q, init)=0.16, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·  relent · …the ·         \r\n\r\n · (resultado · \t\r\n\t\r\n · 让广大  *(init:  Emerson ·  Beverly · exerc ·  Levine ·  Lyme)*
- `key S_z`:  voulu · \t\t\t\t\r\n · 有了很大的 ·  fortunately ·  tremendously · \t\t\t\t\t\r\n · 有好的 · 也很大  *(init: levelname · 真的好 · 使自己 · rollable · exerc)*
- `key R`: ).</ · ”… · 。. · <strong · ).( · ://% · =""></ · ---</  *(init: <strong · aisin ·  Hills · صف · lew)*
- `key R_z`: >To · PKG · ).( · ).</ · 植物园 · ”… · ”; · 填寫  *(init: .You ·  Hills ·  moto ·  Glyph · 尾气)*
- `query S`: . ·   ·  stuff · ingly ·  though · s ·  " · though  *(init: ingly · ly · theless · lessly · backs)*
- `query S_z`:  Though · though ·  behalf ·  involved ·  meant · something ·  quite · 罢了  *(init: pray · trying · mouth · tries ·  cries)*
- `query R`: --- · avel · ##### · -> · ... ·  either · 色 · ==="  *(init: 虹桥 · ölf · 等一系列 · !-- ·  ensuing)*
- `query R_z`: --- · avel · 色 · -> · 能让你 · 日出生 · 寡 · #####  *(init: 详情 ·  phys ·  Glyph · .step ·  noon)*

**Top keys:**

-  casting"...and your point being? Just glimpsing⟪ over⟫ your link
-  interdisciplinary scientific. Blending style requirements can be sent⟪ from⟫ us in
-  your email account on both servers.⏎⏎Alternately⟪ if⟫ you have
-  of the items is best for you although not necessarily⟪ what⟫ you would
-  no control over its body. It's speculated that⟪ due⟫ to this
-  little recourse but to ask "are you sure?",⟪ only⟫ to have
-  common transformation and you will utilise the brighter muscle groups⟪ while⟫ losing g
-  have to get approvals from.⏎⏎Q: So⟪ where⟫ do you

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  incredible clarity⏎⏎“This rendering technology allows us⟦ to⟧  →  ⏎⏎“This rendering technology allows us⟪ to⟫ see  (0.98, h2)
-  starting in the same time frame, they⟦ were⟧  →   the same time frame, they⟪ were⟫ able  (0.98, h2)
- 9. Wearing, the math industry⟦ is⟧  →   Wearing, the math industry⟪ is⟫ unclear  (1.00, h2)
-  shift, those who chose the profession,⟦ those⟧  →   those who chose the profession,⟪ those⟫ with  (0.87, h2)
-  to like and eat the most then used⟦ to⟧  →   and eat the most then used⟪ to⟫ be  (0.97, h2)
-  at going up the rooftop yourself, attempt⟦ to⟧  →   up the rooftop yourself, attempt⟪ to⟫ investigate  (0.99, h2)

#### L23 kv0 c254 (head h1) — work 0.010, rate 0.455 | cos(k, init)=-0.03, cos(q, init)=0.17, cos(k, q)=+0.00

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar ·   · 本命 ·  " · fulness · opathy · 香味 · usterity  *(init:   ·  pornstar ·  Raider · hood · weed)*
- `key S_z`:  Landing · INESS · -Control · fulness · Layout · urement · Reality · 社会化  *(init: -ready ·  doomed · 最能 · 毒症 · 繽紛)*
- `key R`: \t   \n · ____ · 具体来说 · alize · **( · 昇 · edly · 钧  *(init: 榔 · & · toc · &s · 什么都不)*
- `key R_z`: \t   \n · 之声 ·  fragrance ·  sna · 昇 ·  Like ·  examine · 生物工程  *(init: &s · 教 · & ·  controls · Defense)*
- `query S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n ·                     \r\n · \t\t\n\t\n ·         \r\n        \r\n · \tcont  *(init: 其他的 · 很多的 · 何为 · omba · 基本的)*
- `query S_z`:  των · Generating · \tfull · \tgen · 開了 · \tcont · \tac · \tpost  *(init: 知道的 ·  peoples · 相当的 · 很多的 ·  occurrences)*
- `query R`:  continuation · venge ·  distraction · 幕 · /Delete ·  chronological · 山城 ·  demonstration  *(init: 开玩笑 · 和理解 · 彬 · 毅 · 具)*
- `query R_z`:  continuation ·  activation ·  demonstration ·  distraction ·  commem ·  validation · venge ·  assertion  *(init: 开玩笑 ·  venir · 是不可能 · 毅 · 不公平)*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
-  okay : Action, activity and the chance to play⟪⏎⏎⟫56
-  Windows Server 2003 on my network⟪.⟫ But what
- yspyt Formation of the northern Siberian Platform⟪.⟫ The age
-  providing evidence to Patrick Fitzgerald by out lawyering him⟪.⟫ (I
- ians who had been subjected to the roboticization process⟪.⟫ Now 
-  topic of campaign finance is again dominating the political conversation⟪.⟫ The Social

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ov et al. regarding the Khat⟦ys⟧  →  aran Khatyspyt⟪ Formation⟫ of  (0.21, h1)
-  the military code, known as the “⟦Joint⟧  →   substantive changes are made to Joint⟪ Service⟫ Order  (0.76, h1)
-  to be aware what to expect from the⟦ astro⟧  →   and values the greater disruptive the⟪ Uran⟫us  (0.08, h1)
-  they were when they were organic as part⟦ of⟧  →  .⏎⏎In the ranks of⟪ Robot⟫ropolis  (0.73, h1)
- . I say that the development of the⟦ ⟧  →   beneficial even, to expand the⟪ liberation⟫ aspect  (0.10, h1)
-  could regain Guillermo’s position as a leader⟦ in⟧  →   regain their place in the furniture⟪ Industry⟫ changes  (0.36, h1)

#### L23 kv0 c136 (head h2) — work 0.008, rate 0.593 | cos(k, init)=0.26, cos(q, init)=0.36, cos(k, q)=+0.66

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n · …the ·         \r\n\r\n ·  relent · (resultado · ywords · \t\r\n\t\r\n  *(init: 瑚 ·  Torrent ·  Tern · РИ ·  wik)*
- `key S_z`: \t\t\t\t\r\n · \r\n\t\t\r\n · \tprogress · 有了很大的 · \t\t\t\t\t\r\n · .Validation · \tnames · \tlines  *(init: 端倪 ·  ripe ·  Torrent · -src · 倾斜)*
- `key R`:  listado · =""></ · \\xb · 报告显示 · ---</ · ”; · ”… · \n                \n  *(init:  sill · lings · 仪 · /not · labs)*
- `key R_z`: (Account · )set · ”; · .Pay · \\xb · $response · (customer ·  pkt  *(init: Authority ·  chars · HQ · 蔬菜水果 ·  sill)*
- `query S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n ·                     \r\n ·  relent ·         \r\n        \r\n · \t\t\n\t\n  *(init: ifndef · emetery · endif · anity · const)*
- `query S_z`: .Validation · \t\t\t\t\t\r\n · \r\n\t\t\r\n · \twin ·         \r\n        \r\n · \tcont · \t\t\t\t\r\n ·  hones  *(init: 龄 · ivol · emetery · endif ·  endif)*
- `query R`: ito · ”… · ":"\' · amine · urna · .• · .zip · -&  *(init:  debacle · 对上述 · 有好 · icolo · ']==')*
- `query R_z`: ":"\' ·  descub · ito · Iss · $response · checking · 经济社会发展的 · '][$  *(init:  debacle · 纺 ·  RK · icolo · 有好)*

**Top keys:**

-  as IMAP too.⏎  4.⟪ Target⟫ account will
-  … everyone had their own zoning and ordinances. In⟪ St⟫. Louis
-  casting"...and your point being? Just glimpsing⟪ over⟫ your link
-  the values of religious male and female soldiers.”⏎⏎⟪R⟫abbi
-  nipples fat inverted Aggravated: Legs and thighs⟪ g⟫
- h Nappe Number: KF 250⟪ V⟫
-  not, what’s your favorite book now?)⏎⟪Can⟫'t really
- Huntington's chorea⏎⏎Almost Unknown⏎⟪D⟫opamine

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- . I loved it. ⏎8⟦.⟧  →   loved it. ⏎8⟪.⟫ What  (0.85, h2)
-  you have to get approvals from.⏎⏎⟦Q⟧  →   to get approvals from.⏎⏎⟪Q⟫:  (0.88, h2)
-  the most then used to be the Cad⟦bury⟧  →   then used to be the Cad⟪bury⟫’s  (0.88, h2)
- ca. Big ten a formatting cover letter⟦ y⟧  →   Big ten a formatting cover letter⟪ y⟫m  (0.89, h2)
-  that covers different market cycles.⏎ ⟦ •⟧  →   different market cycles.⏎ ⟪ •⟫ What  (0.99, h2)
-  a different approach to interpretation of such ich⟦nof⟧  →   approach to interpretation of such ich⟪nof⟫ab  (0.94, h2)

### L23 kv1

#### L23 kv1 c250 (head h4) — work 0.019, rate 0.523 | cos(k, init)=0.17, cos(q, init)=0.11, cos(k, q)=-0.24

**Lens reads (trained; init in parentheses):**

- `key S`: TODO ·  [` · ，《 · &apos ·  TODO · ✨ ·  ': ·  "---  *(init: 咱 · 拙 · 叁 · 玖 · ('__)*
- `key S_z`: TODO ·  TODO · ámetros · ()` · ísticas · &apos · igure · .cpp  *(init: ’s · 咱 · 's · 're · 'm)*
- `key R`: ization · isation · {" · ités · izations · 牟 · ities · 俺  *(init:  been · eam · lags · nite · yk)*
- `key R_z`: ization · ン · dbe · fram · nj · eec · {" · ités  *(init: ircles ·  taller ·  been ·  nut · eam)*
- `query S`:  pornstar ·  salope · ventus · loomberg · okane · UGH ·  creampie ·  Horizonte  *(init:  pornstar · anth · .gov · 淹 · s)*
- `query S_z`: .TryParse · 打发 ·  SUBSTITUTE ·  Gutenberg · buquerque · imeType · DataProvider · ingleton  *(init: 一看 · 蓬 · 颈 · 淹 ·  magna)*
- `query R`: , · / · \n \n · <br · : · \\n · —or · —and  *(init: 's · ’s · \\' · \x92 · ´)*
- `query R_z`: \n \n · , · / · <br · \\n · \n\t\n · -d · /m  *(init: ´ · 's · ’s · ’ · \x92)*

**Top keys:**

-  St. Louis. The different counties and incorporated areas⟪ …⟫ everyone had
- 2,000 to take military training course⟪⏎⏎⟫With the
-  military honors, his heroism, his big accomplishments⟪ --⟫ building planes
-  (RDC) on your USA location's firewall⟪ &⟫ forward port
-  a tempest, maybe. In case you are⟪ ⟫licensed builder
-  The truth is, it was a long time coming⟪ --⟫ his racism
- ilkurup said...⏎⏎The allegation on Gandhi⟪ ,⟫ is vile
-  is to:⏎⏎The effect of multiple filters⏎⏎⏎⏎⟪«⟫ Back to

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  software hacked or be given viruses, being⟦ '⟧  →   or be given viruses, being⟪ '⟫kn  (0.98, h6)
- ous treatment. After the acute phase has⟦ significantly⟧  →  . After the acute phase has⟪ significantly⟫ quiet  (0.98, h6)
-  a responsible global citizen and accept this⟦ money⟧  →  't a contractor, this still⟪ ⟫benef  (0.11, h4)
- DC) on your USA location's firewall⟦ &⟧  →   on your USA location's firewall⟪ &⟫ forward  (0.98, h6)
- based] QuikTrip first started building⟦ stores⟧  →   what you have to go through⟪ [⟫in  (0.23, h4)
-  the Second Punic War. Relics⟦ ⟧  →   Punic War. Relics⟪ ⟫have  (0.95, h6)

#### L23 kv1 c255 (head h7) — work 0.014, rate 0.455 | cos(k, init)=0.00, cos(q, init)=-0.03, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar · sert · 芪 ·  `" · 慰 ·  creampie · ventus · 桃李  *(init: ! · " · # · $ · %)*
- `key S_z`: 巍巍 · sert · 领航 · 铛 · 芪 · 闲聊 · 絞 · iglio  *(init: TODO ·  TODO ·  Moderna ·  forefront ·  SQLITE)*
- `key R`: ____ · ))- ·  ___ · 什么的 · cess ·  Goddess · 哪些方面 · moid  *(init: ! · " · # · $ · %)*
- `key R_z`: ))- ·  acquaintance · )-- · ____ · \tstart · .progressBar · moid · .......  *(init: 袭击 ·  Bowling ·  childhood ·  ל · rev)*
- `query S`: \r\n\t\t\r\n · \x19 · \t\t\t\t\r\n · \tcnt · \t\t\n\t\n · \tpp · \t\r\n\t\r\n · \x06  *(init:   ·  " ·  pornstar · “ · \n)*
- `query S_z`: 並 · }& · \tnot ·  dont ·  và · \tcnt · \tcfg · 个月后  *(init: 何为 ·  doom · 过头 · 去吧 · pled)*
- `query R`:  the ·  those ·  some ·  this ·  a ·  there ·  from ·  both  *(init: \t\t\n\t\n · ٰ · _ · heets · (sh)*
- `query R_z`:  the ·  there ·  this ·  some ·  providing ·  those ·  from · 人力  *(init: (p · (y ·  hope · (c · (sh)*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
- ⏎⏎Briefly, the problem is: for my⟪ Sprint⟫ bill on
-  mind that I approached the adaptation of the old Atari⟪ Cent⟫ipede
-  6 (1972)⏎⏎Dear⟪ Tv⟫isha,
-  amount of data(All subfolders) from one⟪ imap⟫ server to
- , the most important of these was Functionalism.⟪ Bron⟫islaw
- . Everyone is living together at Fraser's Ridge.⟪ Jamie⟫ gets called
-  is the attraction for you in starting new companies like⟪ Cent⟫ice?

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  is living together at Fraser's Ridge.⟦ Jamie⟧  →   together at Fraser's Ridge.⟪ Jamie⟫ gets  (0.98, h6)
-  something compelling with the core technology that built⟦ Cent⟧  →   with the core technology that built⟪ Cent⟫ice  (0.63, h6)
-  sure you would have loved that particular kind⟦ :-⟧  →   would have loved that particular kind⟪ :-⟫).  (1.00, h6)
-  box, small footprint⏎⏎The box for⟦ Cent⟧  →   small footprint⏎⏎The box for⟪ Cent⟫ip  (0.75, h6)
-  rights has met since Reconstruction.⏎⏎Anyway⟦,⟧  →   the woods)⏎2.⟪ Barbie⟫⏎  (0.13, h7)
-  at all so don't exercise too much⟦ gyn⟧  →   so don't exercise too much⟪ gyn⟫ecom  (0.67, h6)

#### L23 kv1 c254 (head h7) — work 0.013, rate 0.450 | cos(k, init)=0.03, cos(q, init)=0.06, cos(k, q)=+0.00

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar · sert ·  `" · 芪 · ventus · 慰 ·  creampie ·  AMOLED  *(init: vel · ORM · λ · AYER · Kg)*
- `key S_z`: 絞 · 巍巍 · sert · 过头 · 铛 · 冷哼 · permalink · tsy  *(init: PRIMARY · AYER · ALTER · 加密 · 特性)*
- `key R`: ____ · ))- ·  ___ ·  Goddess · cess · 哪些方面 · 什么的 · 也罢  *(init: ️ ·  Lastly · 고 ·  sizeof ·  conti)*
- `key R_z`: ))- · )-- · .progressBar ·  lexer · ş · ....... ·  ae ·  Goddess  *(init: })) ·  conti · Remaining ·  Released ·  sizeof)*
- `query S`:  pornstar · ventus · okane · loomberg ·  creampie ·  salope ·  Raider · .exports  *(init:  pornstar · 本命 · hood · 同居 ·  creampie)*
- `query S_z`: 金石 ·  SUBSTITUTE · 打发 · 詐欺 · minster ·  Throne ·  tokenize · ingleton  *(init: 受理 · 实绩 · 前途 · 情结 · 公害)*
- `query R`: , · \n \n · / · —or · : · \\n · <br · —and  *(init: omin · rink ·  indeed · 戴维斯 · oges)*
- `query R_z`: , · \n \n · \n\t\n · \\n · <br · —or · / · :  *(init: igrant · oges · 人道 · wang · rink)*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
- ⏎⏎Briefly, the problem is: for my⟪ Sprint⟫ bill on
-  6 (1972)⏎⏎Dear⟪ Tv⟫isha,
-  mind that I approached the adaptation of the old Atari⟪ Cent⟫ipede
- 2/26/2012 --⟪ Mart⟫ell Brothers
-  Seven Types of People You Meet On The Monon⟪.*⟫⏎⏎1
- opolysaccharidosis type III (M⟪PS⟫ III),
-  you? Probably you were under the influence of a⟪ Uran⟫us transit

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  I say that the development of the ⟦L⟧  →   of being single-issue⏎⏎L⟪iber⟫ation  (0.36, h5)
-  for the materials that you need.⏎⏎⟦House⟧  →  Home Ren⟪ovation⟫ Ideas  (0.24, h7)
-  to forecasting what is going to happen with⟦ astrology⟧  →  .⏎⏎Some common manifestations of⟪ ดู⟫ดวง  (0.11, h7)
- avones and Vitamins⏎    The⟦ Group⟧  →  .⏎⏎  • Soya⟪ Iso⟫fl  (0.13, h7)
-  of mental illnesses may become prevalent in the⟦ refugee⟧  →   illnesses may become prevalent in the⟪ refugee⟫ population  (0.19, h7)
-  about shooting them to bits.⏎⏎Let⟦ Battle⟧  →   the adaptation of the old Atari⟪ Cent⟫ip  (0.15, h7)

#### L23 kv1 c252 (head h7) — work 0.012, rate 0.441 | cos(k, init)=0.03, cos(q, init)=-0.01, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar ·  salope ·  creampie ·  bdsm · ilmington ·  gangbang · 蔡英文 · ventus  *(init:  Creed · 蒲 ·  Belize · 口号 · 稚)*
- `key S_z`:  bbw ·  GridLayout · ",- · 士官 ·  ADVISED ·  Aviv · 健保 · 瘦身  *(init:  urine ·  Creed · 年少 · 口号 ·  humility)*
- `key R`:  namely · embe · و · ف · 年的时间 · ur · 同一个 · uchy  *(init: CLUDING · ionate · ion · )))), · assed)*
- `key R_z`: QtCore · addWidget · 篝火 ·  PICK ·  OMAP ·  Bah · .getAll · YGON  *(init: Edited ·  U ·  stars ·  process · 宏)*
- `query S`: \r\n\t\t\r\n ·         \r\n\r\n · \t\t\t\t\r\n · \t\r\n\t\r\n ·                     \r\n · \t\t\n\t\n ·         \r\n        \r\n · ・・・・  *(init:   ·  " ·  pornstar · “ · .)*
- `query S_z`: \tpost ·         \r\n\r\n ·           \r\n · \tcnt ·         \r\n        \r\n · \t\r\n\t\r\n · \t\n\t\t\n · \tfull  *(init: .${ · paced ·  "${ · forward · horn)*
- `query R`:  Lô ·  chronological · ัน ·  baz · り · él · anda · stit  *(init: berto · 可不 · 的要 · 目前国内 · _press)*
- `query R_z`:  acos ·  chronological ·  baz ·  Lô · り · inished ·  propagation ·  calibration  *(init: _queues · 目前国内 · uncated · DataType · 专心)*

**Top keys:**

- . Everyone is living together at Fraser's Ridge.⟪ Jamie⟫ gets called
- -store development and site-assessment consultant Jim Fisher of⟪ IM⟫ST Corp
-  thinking:⏎⏎What does Yes mean? For the⟪ SNP⟫, it
-  students will do. In fact, the well-known⟪ STAR⟫ study of
-  performance was given by the 180-strong⟪ Rip⟫on Ch
- Shop. He or she, with the agreement of⟪ CM⟫U legal
- ⏎⏎Briefly, the problem is: for my⟪ Sprint⟫ bill on
-  to reach an accomodation with the poor little⟪ Wa⟫Po in

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- Tulsa, Okla.-based⟦]⟧  →   major players such as Speedway,⟪ Hess⟫,  (0.14, h7)
-  English heaven.⏎⏎Sacrifices⟦ -⟧  →  1MB⏎⏎click here⏎⏎⟪Patrick⟫ Lee  (0.18, h7)
-  don't search Youtube for veteran info,"⟦ said⟧  →   but for video sharing," said⟪ Carey⟫ Mart  (0.19, h7)
-  keywords = {Nursing,private hospital⟦,⟧  →   43% had a⟪ graduate⟫ degree  (0.14, h7)
- ES], Javier Martinez's Autogiro⟦ [⟧  →   Javier Martinez's Autogiro⟪ [⟫ES  (0.38, h6)
-  him to be a backup for injury-pr⟦one⟧  →  , 36-year old⟪ Jame⟫y  (0.21, h7)

