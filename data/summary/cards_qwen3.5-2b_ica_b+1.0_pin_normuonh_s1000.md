# Stage 4 Unit Cards: Qwen/Qwen3.5-2B — `ica_b+1.0_pin_normuonh_s1000`

Frozen pre-norm SiLU DGA (NoPE), 64 held-out DCLM docs. Each featured unit shows its S-lens & R-lens weight reads (trained vs. ICA init, with cosines in the residual metric), its top key firings `⟪ ⟫`, and its top attention events `⟦query⟧ → ⟪key⟫`.

## Per-layer population summary (student forward pass)

| layer | firing rate (z > b) | key PR | work PR |
|---|---:|---:|---:|
| L3 | 0.146 | 31.9 | 43.7 |
| L7 | 0.151 | 25.5 | 34.8 |
| L11 | 0.153 | 33.1 | 37.3 |
| L15 | 0.150 | 31.0 | 35.4 |
| L19 | 0.146 | 27.6 | 42.8 |
| L23 | 0.149 | 24.2 | 36.9 |

## Featured units (top by work share per KV head)

### L3 kv0

#### L3 kv0 c244 (head h3) — work 0.021, rate 0.140 | cos(k, init)=0.35, cos(q, init)=0.57, cos(k, q)=+0.25

**Lens reads (trained; init in parentheses):**

- `key S`:   · \n\n ·  info · 研究室 ·  \n\n ·  ( · \n · 性等  *(init:  kindly · 一并 ·  disclaimer ·  disclosures · 叁)*
- `key S_z`: 极好 · 也和 ·  info · 也可 ·  ^ · 题目的 ·  jest · 研究室  *(init:  disclosures ·  disclaimer ·  kindly · Parts · 一并)*
- `key R`: ？） · )? · );\\ · ))? ·  $? · .); · ?\\ · 半  *(init: 还是一 · 冒 ·  Valid · registr · Valid)*
- `key R_z`: _To · _NT · ￣ · ))? · 是不 · へ ·  CONTENT ·  Meer  *(init: Valid ·  Valid ·  Server ·  Instit · 总站)*
- `query S`: ulich · ---</ · 除此 · 的大力支持 · 也可以通过 · 更广 · 也要注意 · 繼續閱讀  *(init: 的大力支持 · 才可 · 缺一不可 ·         \r\n\r\n · 也可)*
- `query S_z`: 也可 · 提供更 · 也要注意 · 我也会 · 'autres · 的大力 · 查看更多信息 · ---</  *(init: 亦可 · 也可 · 也要注意 · 我也要 · 均需)*
- `query R`: 我愿 · cient · 只要能 · cule ·  "%" · _PHYS · ## · “At  *(init:  >", · 阅读全文 · “He · uche ·  );)*
- `query R_z`: .firstChild · 我愿 · 只要能 · "And · _PHYS · "At · ¦¦ · /read  *(init:  voyage · 认可 · 作好 ·  sā · 的生活方式)*

**Top keys:**

-  you a legal professional? Visit our professional site⏎⏎⟪Please⟫ enter a
- 014⏎⏎⏎Issue link:⏎⏎Contents of⟪ this⟫ Issue⏎⏎⏎
- 5 58 44 23⟪⏎⟫  •
-  Parsons by James Parsons • Updated Feb 4th⟪,⟫ 2
-  5, based on 67 ratings and⟪⏎⟫19
-  soy balance me out?⏎no reactions⏎⏎comments⟪ (⟫7)
- ⏎⏎All posts will be moved to my tumblr page⟪:⟫⏎⏎Please
-  without any data loss.⏎⏎share¦improve⟪ this⟫ question⏎⏎

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  dynamics and control of proteost⟦asis⟧  →  dynamics and control of prote⟪ost⟫asis  (0.43, h0)
-  is going to mourn Donald Sterling's departure⟦ from⟧  →  :32 PM⏎⏎Kick⟪ the⟫ l  (0.41, h3)
-  was recently nominated for the Sisterhood of⟦ the⟧  →   recently nominated for the Sisterhood⟪ of⟫ the  (0.47, h3)
-  in the series. This book dragged on⟦ and⟧  →   the series. This book dragged⟪ on⟫ and  (0.66, h0)
-  customer since [date].⏎⏎Briefly⟦,⟧  →   since [date].⏎⏎Brief⟪ly⟫,  (0.54, h3)
-  school, she let herself fall out of⟦ the⟧  →  , she let herself fall out⟪ of⟫ the  (0.29, h3)

#### L3 kv0 c12 (head h3) — work 0.020, rate 0.067 | cos(k, init)=0.16, cos(q, init)=0.18, cos(k, q)=-0.08

**Lens reads (trained; init in parentheses):**

- `key S`: maxcdn · …the · amaha ·  Raqqa ·  viagra · :Number ·  nackt ·  washington  *(init: 起见 · 包括但不限于 · iente · 厘 · 有下列)*
- `key S_z`:  Raqqa · 监会 ·  sikkert · pygame · 中共中央政治局 · fprintf · .TRA · amacare  *(init: _xlim · 有助於 · 以增加 · 组织开展 · 财年)*
- `key R`:  owing · \n                \n · -none · -that ·  over ·  th · iong ·  garner  *(init:  thereof · 充裕 · atik · 不明的 · 多样)*
- `key R_z`: -none ·  th ·  owing · 的责任 · 裝置 ·  flo ·  pregnant · 委員會  *(init:  diversity · 充裕 · 废弃物 ·  enjoyable ·  Diversity)*
- `query S`:   · \n · “ ·  " · fully · iswa · ummies · 1  *(init: 式 · s · 式设计 · .gov · opathy)*
- `query S_z`: 科尔 · ummies · iswa · fully ·  Spells · Hot · hot · entication  *(init: 最容易 · euillez ·  configparser · 最受欢迎的 · exceptions)*
- `query R`: 不一样 ·  rather ·  instead · 科尔 · akor · kers · 当时 ·  according  *(init: iki ·  just ·  even ·  ones ·  either)*
- `query R_z`: 不一样 · 科尔 · 主導 ·  PERF · kers · fia ·  Maine · akor  *(init:  punched · _get ·  pitch ·  configparser ·  requirements)*

**Top keys:**

-  is determined. gyno nipples fat inverted Aggrav⟪ated⟫: Legs
-  and finish a high school degree. Certainly "found⟪ations⟫" and
-  gas tank on your car leaked, would you shr⟪ug⟫ your shoulders
- ⏎⏎Heath: It seems hard to imagine a⟪ competitive⟫ Democrat in
-  through the use of a catalyst such as a power⟪ stone⟫, or
-  like her understood Gandhi such.⏎As for misog⟪yny⟫, well
- act the established bureaucratic and ideological state.⏎⏎Div⟪ination⟫ of Temp
- More than two dozen stellar black holes have been tent⟪atively⟫ identified in

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of a catalyst such as a power stone⟦,⟧  →   a catalyst such as a power⟪ stone⟫,  (0.58, h0)
-  act, walking on a tightrope⟦ between⟧  →   learning in HE to a balancing⟪ act⟫,  (0.48, h3)
-  downpour. Ensure that all artwork occupations⟦ end⟧  →  pour. Ensure that all artwork⟪ occupations⟫ end  (0.62, h0)
-  high school degree. Certainly "foundations⟦"⟧  →   school degree. Certainly "found⟪ations⟫"  (0.55, h0)
-  Right, that’s a really good distinction⟦:⟧  →  , that’s a really good⟪ distinction⟫:  (0.78, h0)
-  previous. They aren't tough to do⟦,⟧  →   previous. They aren't tough⟪ to⟫ do  (0.54, h3)

#### L3 kv0 c76 (head h3) — work 0.017, rate 0.144 | cos(k, init)=0.10, cos(q, init)=0.25, cos(k, q)=+0.18

**Lens reads (trained; init in parentheses):**

- `key S`: :The · 网络技术有限公司 · ?... · ,'% · …the ·  Www · ('<? ·  viagra  *(init: -du · 照样 · 一如 · -ton · 无事)*
- `key S_z`: (states · &eacute · ('> · >'+ ·  Roque · (photo · 'https ·  tranny  *(init: 照样 · ος · ів · \n\t\n · 无事)*
- `key R`: ).</ · ة · fully · atively · cono ·  thats · :</ · ly  *(init: krieg · anca · slaught ·  regardless · sburg)*
- `key R_z`: (work · 在今年 ·  Aspen · (exc · ("</ · (frames ·  Gian · (canvas  *(init: _att ·  Siv · krieg ·  regardless · 获胜)*
- `query S`: [" · .exports · .gov · 过头 · .deb · heimer ·  [` · 首映  *(init: hd · 相比之下 · jer ·  Matthews · \n)*
- `query S_z`: 首映 ·  [-- · .us · stash · .deb · 地看着 ·  Sinatra · ["  *(init:  Matthews · "\', · jer ·  meh · qp)*
- `query R`:  somebody ·  someone ·  nemlig ·  whoever ·  probably · 的那种 ·  anybody · andang  *(init: 们 · 得多 · íd · 们在 · 对此)*
- `query R_z`:  somebody ·  someone ·  nod · 柯 ·  naked ·  nemlig ·  whoever · UF  *(init: 司法机关 · _size · íd · 增多 · _SPEC)*

**Top keys:**

-  too but if you have a control over your server⟪,⟫ I will
-  the working channels.⏎⏎Small stones are removed directly⟪,⟫ whereas large
-  in the glare and sway of simply being an activity⟪?⟫
-  mush. This mush clogged the drill bit quickly⟪,⟫ so I
-  are the previous. They aren't tough to do⟪,⟫ and no
-  than that, and all were viable just to run⟪,⟫ not to
-  of how unsustainable meat production and animal husbandry are⟪,⟫ even at
- 8. What book character do you most identify with⟪?⟫⏎The

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  press about leaking to the press - and⟦ especially⟧  →   press about leaking to the press⟪ -⟫ and  (0.47, h3)
-  isn't, the team isn't,⟦ and⟧  →   entity, but the NFL isn⟪'t⟫,  (0.21, h0)
-  left field (when Ramirez leaves next year⟦)⟧  →   position change to left field (⟪when⟫ Ramirez  (0.63, h3)
-  stones are removed directly, whereas large stones⟦ are⟧  →  Small stones are removed directly,⟪ whereas⟫ large  (0.88, h3)
-  more sensitive mass you have the more calories⟦ your⟧  →   more sensitive mass you have the⟪ more⟫ calories  (0.81, h3)
-  only works with a virtuous people,⟦ and⟧  →   works with a virtuous people⟪,⟫ and  (0.34, h0)

#### L3 kv0 c58 (head h2) — work 0.015, rate 0.131 | cos(k, init)=0.43, cos(q, init)=0.63, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`: __; · __. · !"); · :". · ?". · ."); · ."; · ,",  *(init: 亦然 ·  disagreements · .Requires · odel ·  dece)*
- `key S_z`: __; · __. · !"); · ré · agem · akers · 胁 ·  ().  *(init: .Requires · 亦然 ·  fireEvent ·  concludes ·  disagreements)*
- `key R`:  \n\n · \n\n · also ·   \n\n ·  also · \t\n\n ·  Also ·         \n\n  *(init: \n\n ·   \n\n · \t\n\n ·  \n\n ·  infuri)*
- `key R_z`:         \n\n ·  domaine · fur · FIG · Also ·  Also ·    \n\n ·  Domain  *(init: \t\n\n ·  infuri ·  Additionally ·   \n\n · 交流合作)*
- `query S`: .); · 陷 · . ·  " · .${ · ventus · {" · sert  *(init: \n ·   · .edu · . · \n\n)*
- `query S_z`: .); · 感器 · lux · 侵犯了 · 陷 · ichael · .${ · 高高  *(init: lux · ventus · selling · 哈哈 · ());)*
- `query R`:  some ·  about ·  concerning ·  more ·  involving · 了一些 · 在这方面 ·  regarding  *(init: <¦im_end¦> · 在这方面 · 参与其中 · tev ·  bik)*
- `query R_z`:  some ·  more ·  concerning ·  about ·  involves · 了一些 ·  characterized ·  bas  *(init:  more ·  Nast · _sk · 在这方面 ·  bik)*

**Top keys:**

-  that you simply can't find in any other place⟪.⟫⏎⏎Following
-  they are needed, spread evenly throughout communities⟪.⟫⏎⏎This
-  to fill all the characterizations and spelling the age⟪.⟫⏎⏎Low
-  not worth it, simply to make a better cocktail⟪.⟫⏎⏎C
-  and makes him question everything he has been fighting for⟪.⟫⏎⏎Following
-  to make reference to the supports that structure its base⟪.⟫ When all
-  look deeper to find the real problems affecting the Dodgers⟪.⟫⏎⏎While
-  proposal, or some other phrase that identifies your work⟪.⟫ To change

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  effortlessly done without any snow and downpour⟦.⟧  →   expensive however less kept up with⟪.⟫ Rec  (0.13, h1)
-  that culture in a stable and constant state⟦.⟧  →   how their needs shaped that culture⟪.⟫⏎⏎  (0.11, h1)
-  is going to happen with astrology transits⟦.⟧  →   greater disruptive the Uranus transit⟪.⟫⏎⏎  (0.08, h1)
-  costs while significantly increasing the amount of production⟦.⟧  →   labor rates as well as costs⟪.⟫ This  (0.11, h1)
- , a position he has no business playing⟦.⟧  →   5.05 ERA⟪.⟫⏎⏎  (0.10, h1)
-  is to be sold up being for weeks⟦.⟧  →   Rival and Chest Lift surgery⟪.⟫ In  (0.17, h1)

### L3 kv1

#### L3 kv1 c77 (head h5) — work 0.016, rate 0.116 | cos(k, init)=0.32, cos(q, init)=0.69, cos(k, q)=+0.08

**Lens reads (trained; init in parentheses):**

- `key S`: php · ]){ · ares · 贞 · 目标 · 士 · ak · targets  *(init:  【 · ony · 方向和 · 手机的 · 交给了)*
- `key S_z`: ]){ · 与前 · être · icmp · ares · targets ·  Android · php  *(init: 手机的 · _TLS · 数据的 · _sensitive · 进行研究)*
- `key R`: 具体来说 · one · 招手 · 坤 ·  quantit ·  fortunately · 所使用的 · _ROOT  *(init: aura · abic · aux · umeric ·  HUGE)*
- `key R_z`: _ROOT · 具体来说 · .ch ·  quantit · 所使用的 · 目標 · 招手 ·  Responses  *(init: aura ·  Are ·  HUGE · abic · 时间和精力)*
- `query S`:  usually ·   ·  often · s ·  aforementioned · usually · 望着 ·  sometimes  *(init:  usually · s · \n ·   ·  themselves)*
- `query S_z`:  usually ·  aforementioned ·  often ·  currently · 望着 · usually · 只要有 ·  sounds  *(init: 吸引人的 · 现实的 ·  aforementioned ·  sorts · 意识的)*
- `query R`:  themselves ·  oneself ·  certain ·  himself ·  actually · 信息等 · acia · uchy  *(init:  themselves ·  that ·  something · 什么呢 ·  such)*
- `query R_z`:  oneself ·  certain · .This · uchy · 前卫 · 一走 · .As ·  actually  *(init: 就会有 · 什么呢 · (this ·  that · .Back)*

**Top keys:**

-  immersive theatre and the rallies that have dominated modern politics⟪.⟫⏎⏎I
-  favorite videos, then share those videos with their friends⟪.⟫⏎⏎"It
- yspyt Formation of the northern Siberian Platform⟪.⟫ The age
-  boards to provide basic military training to high school students⟪.⟫⏎⏎Students
-  America so that Colombia becomes the regional hub for operations⟪.⟫ On 
-  that someone has tried to bring it to the tabletop⟪.⟫ Who knew
-  supply of cheap timber paired with relatively cheap labor costs⟪.⟫ Guillermo has
- ians who had been subjected to the roboticization process⟪.⟫ Now 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  against the $75 charge was valid⟦.⟧  →   form authorizing the data retrieval⟪.⟫ I  (0.23, h7)
-  scientist to explore the brain in three dimensions⟦.⟧  →   depth just how our brains work⟪.⟫⏎⏎  (0.15, h7)
-  as well as most of those being built⟦.⟧  →  s money back into local economies⟪.⟫ So  (0.11, h7)
-  within Anthropology and elsewhere at that time⟦.⟧  →   on the development of this theory⟪.⟫ Mal  (0.19, h7)
- , as the scientists wrote in the study⟦.⟧  →   these mortality rates vary across countries⟪.⟫⏎⏎  (0.20, h7)
-  leaves next year) or even first base⟦.⟧  →   those categories in the National League⟪.⟫ It  (0.10, h7)

#### L3 kv1 c3 (head h7) — work 0.013, rate 0.094 | cos(k, init)=0.29, cos(q, init)=0.70, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`: \n ·   · \n\n ·  " · ** · :// · the · 9  *(init: \r\n\t\t\r\n ·         \r\n\r\n ·  sophistic · …the · 版下载)*
- `key S_z`: _the · :// · the · 市场的 · 学的 · oth · /) · handlers  *(init:  és ·  somme · #for ·  द ·  það)*
- `key R`: 或多个 · odore · oretical · 听得 · 璧 · cae · odor · 知之  *(init:  same · same · اری ·  latter · 个好)*
- `key R_z`: 璧 · obo · babel ·  "\\" · 听得 · 死者 · cae ·  ary  *(init: =tk ·  same ·  dns · (shared · Dur)*
- `query S`:   ·  " · \n · “ · " · s · \n\n · sert  *(init:   · “ ·  " · \n · sert)*
- `query S_z`: 战斗 ·  " · collection · " · 内外 · 盛的 · ottenham ·    *(init: php · 火烧 ·  pornstar · “ ·  ")*
- `query R`: i · h · I · m · n · ... · p · g  *(init: m · c · i · ' · I)*
- `query R_z`: I · m · 嫩 · n · g · p · h · wind  *(init: m · c · g · z · I)*

**Top keys:**

- ⏎⏎Saturday, November 12, 2⟪0⟫05
- iberation Veganism September 3, 2⟪0⟫10
- !⏎⏎⏎Saturday, November 8, 2⟪0⟫14
- Oct 19-21, 2⟪0⟫15
-  were once normal mobians who had been subjected to⟪ the⟫ roboticization
-  fairly conclusively that there is a clear relationship between⟪ the⟫ rigor of
-  Date: 18.01.2⟪0⟫18
-  Parsons • Updated Feb 4th, 2⟪0⟫21

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  the time I graduated from high school and⟦ the⟧  →  .⏎⏎Title IX happened between⟪ the⟫ time  (0.35, h7)
- , the Post had reached an agreement with⟦ the⟧  →   Post had reached an agreement with⟪ the⟫ special  (0.29, h7)
-  blast running around trying to keep up with⟦ the⟧  →   around trying to keep up with⟪ the⟫ big  (0.26, h7)
-  MPS IIID.⏎⏎Mutations in⟦ the⟧  →  ID.⏎⏎Mutations in⟪ the⟫ G  (0.30, h7)
-  speech. A newspaper published a letter to⟦ the⟧  →   A newspaper published a letter to⟪ the⟫ editor  (0.58, h7)
-  relationship between the degree of genetic similarity and⟦ the⟧  →   precisely defined, the relationship between⟪ the⟫ degree  (0.24, h7)

#### L3 kv1 c23 (head h7) — work 0.013, rate 0.099 | cos(k, init)=0.43, cos(q, init)=0.69, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n ·                     \r\n ·         \r\n\r\n ·     \n    \n    \n ·       \r\n · \t\t\n\n · \t\t\t\t\r\n · \t\t\t\t\n  *(init:         \r\n\r\n ·  \n\n · 为原则 · ='${ · lassen)*
- `key S_z`: '/> · \']"). ·                             \n · ＊＊ · =""> · ()"> · .Com · "]\').  *(init: 的场景 · 需要注意的是 · _iters · ='${ · 因涉嫌)*
- `key R`: \xa0\xa0 · \xa0\xa0\xa0 ·  \xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \xa0\xa0\xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · 以上 · \u3000  *(init: iance · 以下几个 · umba ·  refl · audi)*
- `key R_z`:                                                   · 緊張 · 三班 · \u3000\u3000 · \xa0\xa0\xa0 ·  horr · \tglobal ·                                                                          *(init: 丹田 · 魔法师 ·  refl · iance · >This)*
- `query S`: 冶 · _____ · aray · avanaugh ·  pornstar · azz · ryan · ayat  *(init: aray ·  pornstar · ayat · ventus ·  `$)*
- `query S_z`: 冶 · ryan ·  shemale · amate · "@ · itical ·  creampie · _____  *(init: aray · ayat ·  Rutgers · cpp ·  `$)*
- `query R`: ancy · arians · ite · ularity · ies · ulatory · ías · amy  *(init: ancy ·  below · opan · uff · verse)*
- `query R_z`: (c · (z · ancy · ulatory · [Z · Present · \tz · _z  *(init: ancy ·  Scroll · opan · [ · (c)*

**Top keys:**

-  you simply can't find in any other place.⟪⏎⏎⟫Following is
-  right. Even so, here's my attempt.⟪⏎⏎⟫I've
-  is program officer for the Media & Democracy program.⟪⏎⏎⟫Mike:
-  manufacturing approach could sell similar products at lower prices.⟪⏎⏎⟫In addition
-  deeper to find the real problems affecting the Dodgers.⟪⏎⏎⟫While it
- iscate ichnogenus Nenoxites.⟪⏎⏎⟫A similar
-  a phone booth or a coat closet a room?)⟪⏎⏎⟫Mr.
-  to be found below the Section 4 extract.⟪⏎⏎⟫The premiere

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  not necessarily assure you the correct prediction.⟦⏎⏎⟧  →  ockeys for stability.⟪⏎⏎⟫Being  (0.29, h7)
-  next year) or even first base.⟦⏎⏎⟧  →  5.05 ERA.⟪⏎⏎⟫How  (0.40, h7)
- act the established bureaucratic and ideological state.⟦⏎⏎⟧  →   all neglected aspects of society.⟪⏎⏎⟫In  (0.21, h7)
- , who were responsible for his troubles.⟦⏎⏎⟧  →   similar products at lower prices.⟪⏎⏎⟫In  (0.41, h7)
-  and Communications” or “Environmental Studies.”⟦⏎⏎⟧  →  erty” to the military.⟪⏎⏎⟫Since  (0.28, h7)
-  special way of holding hands during grace.⟦⏎⏎⟧  →   in what he was doing.⟪⏎⏎⟫He  (0.29, h7)

#### L3 kv1 c140 (head h6) — work 0.011, rate 0.122 | cos(k, init)=0.46, cos(q, init)=0.66, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`: 才可 · 另行通知 · 版权问题 · 有需要的 · Reminder · \tpp · 為準 · 指正  *(init: 版下载 · 如有疑问 · 让更多的人 · 侵犯您的 · 美好的未来)*
- `key S_z`: Reminder ·  bookmark ·  CDN · _sidebar · 存档 · 提供参考 · 诚邀 · 任何责任  *(init: 如有疑问 · 在本站 · 网站建设 · 和我一起 · 美好的未来)*
- `key R`: dera · 火力 · 客 · 但仍 ·  (^ · _supply · çois · 上路  *(init: velle · citation ·  implode · 为重 · 和县)*
- `key R_z`: _supply · dera ·  Provider ·  sermon · 供给 ·  polem · 客 ·  Supply  *(init:  Journal · citation · velle · 适龄 · 嫌疑)*
- `query S`: 商务服务 · 值得期待 · 让更多的人 · 也要注意 · 通知我 · 无能为力 · 让更多人 · 版下载  *(init: 侵犯您的 ·         \r\n\r\n · 未经许可 · \t\t\n\t\n · \tcurr)*
- `query S_z`: 无能为力 · 也要注意 · 的地址 · .ONE · 僅僅 · 让更多人 · 一定不要 · Donate  *(init: 已与 · 信息及 · 已超过 · 学习交流 ·  Bookmark)*
- `query R`: forth ·  "]" · frica · pressive · 局局长 ·  "\') · 向记者 · 的陈  *(init: 一事 · 的事 · aison · 复制或 ·  "]")*
- `query R_z`: \x19 · 局局长 ·  "]" · pressive · がる · (bit · 让更多人 · frica  *(init: Mag · 的事 ·  bookmarks ·  server ·  bookmark)*

**Top keys:**

-  979 Pages⏎Status : Available For⟪ Download⟫⏎Last
- 8 44 23⏎  •⟪ Visitor⟫ Address⏎
- ⏎⏎Thanks in advanced!!⏎⏎share¦improve⟪ this⟫ question⏎⏎
- /⏎⏎Other suggestions?⏎⏎share¦improve⟪ this⟫ question⏎
-  without any data loss.⏎⏎share¦improve⟪ this⟫ question⏎⏎
- .⏎⏎All posts will be moved to my tumblr⟪ page⟫:⏎⏎
- : A Specific Example of a Private Hospital}, journal⟪ =⟫ {Hospital
- cherichia coli Cluster Evaluation⏎⏎Cite This⟪ Article⟫⏎⏎⏎Highlight

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  what frequency.⏎⏎share¦improve⟦ this⟧  →  ⏎⏎share¦improve this⟪ question⟫⏎  (0.65, h5)
-  production server.)⏎⏎share¦improve⟦ this⟧  →  ⏎⏎share¦improve this⟪ question⟫⏎⏎  (0.69, h5)
-  find more options.⏎⏎share¦im⟦prove⟧  →  .⏎⏎share¦improve⟪ this⟫ question  (0.51, h5)
- ademic article⏎  • Show author(s⟦)⟧  →  ⏎  • Show author(s⟪)⟫ (  (0.30, h5)
-  Reconstruction.⏎⏎Anyway, sorry posting has⟦ been⟧  →  .⏎⏎Anyway, sorry posting⟪ has⟫ been  (0.48, h6)
- 79 Pages⏎Status : Available For⟦ Download⟧  →   Pages⏎Status : Available For⟪ Download⟫⏎  (0.91, h7)

### L7 kv0

#### L7 kv0 c169 (head h0) — work 0.012, rate 0.119 | cos(k, init)=0.25, cos(q, init)=0.21, cos(k, q)=+0.34

**Lens reads (trained; init in parentheses):**

- `key S`: …the · ('<? · ,'% · \r\n\t\t\r\n · (resultado ·  neighb · 版下载 · (WebDriver  *(init:  sophistic · \r\n\t\t\r\n ·         \n        \n        \n · …the ·         \r\n\r\n)*
- `key S_z`: (locations · (Web · =\'"+ · ,'% · xeb · /The · 讀書 · 讓大家  *(init: dimensions · Repositories ·  proyecto · .business ·  dealers)*
- `key R`: ('${ ·  rects · 的黄 ·  appr · tha · 目不 · ../../../ · igua  *(init:  suic ·  independents · 失败了 · _cast · 思想和)*
- `key R_z`: 的黄 ·  rects · (track · .Java · ('${ · 的红 · Exc ·  của  *(init:  xpos ·  independents · 还喜欢 · Sigma · 又道)*
- `query S`:  pornstar ·  creampie ·  Blowjob · .gov · 感十足 · .exports · .Ct · 慰  *(init: asia · 深渊 · unes · 去吧 · 底蕴)*
- `query S_z`: .Ct ·  pornstar · earable ·  pyplot · permalink ·  creampie · 延伸閱讀 · .scss  *(init: 事項 · 淵 · asia · 墊 · abouts)*
- `query R`: verse · lings ·  #% · xes ·  of ·  incarn · 在任何 ·  nood  *(init: 彪 · 客座 · 又道 · oll · 布雷)*
- `query R_z`:  nood ·  #% ·  incarn · verse · /catalog · 惊 · lings · 了你的  *(init: 的好地方 · Commission · 又道 · 布雷 ·  Brah)*

**Top keys:**

- We hear a lot of Chicken Little talk about the⟪ economic⟫ turmoil that
-  patient gradually progresses toward dementia and paralysis.⏎⏎P⟪ell⟫agra:
-  report provided saw. I hover back, and Other⟪ Words⟫ - Nigel
-  Ermel, a commander of the 38⟪th⟫ Canadian Brigade
- 's fielding issues, but few realize that Andre⟪ Eth⟫ier's
-  Emuna, praised the revisions, saying the “⟪arm⟫y found
- Li'l Innocent said...⏎⏎And whose rubber⟪ strawberry⟫ is THAT
-  press about leaking to the press - and especially P⟪inc⟫us -

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  together at Fraser's Ridge. Jamie gets⟦ called⟧  →  ⟪Read⟫ The  (0.49, h1)
- ⏎  • Show author(s) (⟦2⟧  →   • Show author(s) (⟪2⟫0  (0.59, h2)
-  other women and children at a monastery in⟦ K⟧  →   and children at a monastery in⟪ K⟫ung  (0.70, h0)
-  from houses, the ones standing as well⟦ as⟧  →  , the ones standing as well⟪ as⟫ most  (0.75, h0)
-  poem on Gandhi by the young poet,⟦ Ms⟧  →   Gandhi by the young poet,⟪ Ms⟫ Me  (0.76, h0)
-  a research paper⏎⏎Saratoga Spr⟦ink⟧  →  ⟪Formatting⟫ cover  (0.52, h3)

#### L7 kv0 c122 (head h2) — work 0.010, rate 0.186 | cos(k, init)=0.23, cos(q, init)=0.46, cos(k, q)=+0.34

**Lens reads (trained; init in parentheses):**

- `key S`:   ·  are ·         \n        \n        \n ·  be · \n\n ·  is · 出于 ·         \r\n        \r\n  *(init: \t\t\t\t\r\n ·         \n        \n        \n · \r\n\t\t\r\n ·         \r\n\r\n · 并不代表本网)*
- `key S_z`:  are ·  remains · 并进行 ·  far · 没办法 · 为此 · 出于 ·  will  *(init:  are · .moves · _PARAMETERS ·  There ·  Armen)*
- `key R`: 哥 · kest · ύν · 着她 · nt · ･ · 之又 · ellet  *(init: -suite · )」 ·  babes · amil ·  ret)*
- `key R_z`: 着她 · 哥 ·  choc ·  debates · 도 · 陸 · も · cdot  *(init: >$ · 都在 ·  babes · )」 · 男儿)*
- `query S`: \t\t\t\t\r\n ·         \r\n\r\n ·                     \r\n ·         \n        \n        \n · \r\n\t\t\r\n · \t\r\n\t\r\n ·         \r\n        \r\n ·  sophistic  *(init: \t\r\n\t\r\n · \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · ,)*
- `query S_z`: \ttask · Se · 也在 · 才可 ·  Sof ·  и ·  & · \ttx  *(init: ett ·  i ·  in · ， ·  an)*
- `query R`: 逸 · ob · 岩 · &a · 亦然 · 及服务 · )? · 瞎  *(init: auty · 客 · yor · 企 · CRET)*
- `query R_z`: 岩 · ob · 蓦然 · 及服务 · 五分钟 · ke · va · &a  *(init: auty ·  Galerie ·  Wanna · 客 ·  getApp)*

**Top keys:**

-  leave my grandpa without a tribute. But there⟪'s⟫ so much
- , or salmonella, is too high and it⟪ is⟫ not worth
-  a diverse system (like aquaculture), it⟪ is⟫ more often
- posed austerity might beg to differ). However, it⟪ is⟫ the polar
- , this is the only one truly enjoyable. It⟪ is⟫ also the
-  chose to provide other information about the dataset, that⟪ is⟫ displayed here
-  the real problems affecting the Dodgers.⏎⏎While it⟪'s⟫ true that
- , he has shown a disposition for sport. Though⟪ quite⟫ shy by

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  might beg to differ). However, it⟦ is⟧  →   to differ). However, it⟪ is⟫ the  (0.61, h0)
-  are moving to the state, so there⟦'s⟧  →   to the state, so there⟪'s⟫ no  (0.58, h0)
-  to grow at an unsettling pace, it⟦ is⟧  →   at an unsettling pace, it⟪ is⟫ becoming  (0.61, h0)
-  salmonella, is too high and it⟦ is⟧  →  , is too high and it⟪ is⟫ not  (0.48, h0)
-  haven’t fully completed your job. That⟦’s⟧  →   fully completed your job. That⟪’s⟫ certainly  (0.73, h0)
-  certainly won't mourn him. But they⟦ are⟧  →  't mourn him. But they⟪ are⟫ mourning  (0.58, h0)

#### L7 kv0 c213 (head h1) — work 0.010, rate 0.173 | cos(k, init)=0.33, cos(q, init)=0.68, cos(k, q)=+0.36

**Lens reads (trained; init in parentheses):**

- `key S`:  otherwise · 分析与 · ##### · ])** · 不虚 · 分析及 · analysis ·  Overview  *(init: 这个女人 ·  seldom · SelectedItem · 感兴趣的 · 出其)*
- `key S_z`: analysis · -analysis · Review · Detailed · 分析与 · 介绍的 · 详细介绍 · otherwise  *(init: 感兴趣的 ·  topics · (This · .tests ·  Topics)*
- `key R`:  exhaust ·  analyses · 号 · ahal · 以下步骤 ·  detail ·  analysis · 具体分析  *(init:  why · 二来 · onder · 不讲 · privileged)*
- `key R_z`:  analyses ·  exhaust ·  analysis · _analysis ·  RAM ·  RUNNING ·  № ·  analyze  *(init:  senza ·  explains ·  why · 如何让 · 二来)*
- `query S`: 本篇 · kho ·  Jame · +. · 本篇文章 ·  Bibli ·  donc · !.  *(init: 本篇 · 本章 ·  Chapters · 章节 · topic)*
- `query S_z`: 本篇 ·  donc · Segment ·  Morocco · 但我 ·  Segment · +. ·  España  *(init: 章节 ·  Topics ·  topics · (topic · 对我)*
- `query R`: 本篇 · Sections · _segment · ulli · 章节 ·  sections · rof ·  segment  *(init: 章节 · 本 ·  topics · 主旨 · 本章)*
- `query R_z`: _segment · Sections · 本篇 ·  digestion ·  sections · 章节 ·  segment · sections  *(init: 章节 · 本 · 主旨 ·  topics · content)*

**Top keys:**

-  to address the problem and to evaluate responses. The⟪ guide⟫ addresses tourist
-  find in any other place.⏎⏎Following is an⟪ interview⟫ with the
- .⏎Following Dr. Pfeiffer’s text are⟪ sections⟫ added by
-  months.⏎⏎CSP Daily News spent some time⟪ with⟫ c-store
-  a ton of different factors, which I'll go⟪ into⟫ in a
- 8 million in venture funding⏎⏎A Q & A⟪ with⟫ founders David
-  Who knew?⏎⏎In order to make a fair⟪ comparison⟫ I spent
- free speech."⏎⏎⏎Yeah, seriously. Deadspin⟪ compiled⟫ a list

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  of different factors, which I'll go⟦ into⟧  →   factors, which I'll go⟪ into⟫ in  (0.50, h0)
- ⏎⏎CSP Daily News spent some time⟦ with⟧  →  SP Daily News spent some time⟪ with⟫ c  (0.77, h2)
-  This interview – in an abbreviated version –⟦ was⟧  →   place.⏎⏎Following is an⟪ interview⟫ with  (0.35, h1)
-  reviewing the factors that contribute to it.⟦ It⟧  →   factors that contribute to it.⟪ It⟫ then  (0.38, h0)
- ."⏎⏎⏎Yeah, seriously. Deadspin⟦ compiled⟧  →  Yeah, seriously. Deadspin⟪ compiled⟫ a  (0.63, h2)
-  in venture funding⏎⏎A Q & A⟦ with⟧  →   funding⏎⏎A Q & A⟪ with⟫ founders  (0.56, h2)

#### L7 kv0 c106 (head h1) — work 0.010, rate 0.131 | cos(k, init)=0.33, cos(q, init)=0.61, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`: 版下载 · 学习交流 · 至今已 · 在目前 · 到这 · \t\r\n\t\r\n ·         \r\n\r\n · 本篇文章  *(init: 版下载 ·         \r\n\r\n · \r\n\t\t\r\n ·         \n        \n        \n · 一般都会)*
- `key S_z`: 学习交流 · 到这里 · 到此 ·  blog · 帮助您 · 相关信息 · 交流平台 · 到这  *(init: 已达 · 意见反馈 · LoginPage · 練習 ·  Наж)*
- `key R`: 和内容 · 或因 ·  blog ·  uploader · deleted ·  brows · 不衰 · 或删除  *(init: 内容和 · existent ·  content ·  contents ·  sections)*
- `key R_z`:  blog ·  uploader · deleted · 标题 ·  Delete · 和内容 ·  edit ·  RSS  *(init: 内容和 ·  content ·  Pages · existent ·  sections)*
- `query S`: (va · 每天有 · 和林 · …and ·  Approximately · [at ·  Rocha · 差不多  *(init: \n\n\n\n\n\n ·  Pers ·         \r\n\r\n · 閲 ·  nis)*
- `query S_z`:  répond · "This · 差不多的 · 和林 ·  Political ·  Maya · 还喜欢 ·  diciembre  *(init: 把我 · 对我 ·  insect ·  cookies ·  Ethan)*
- `query R`: orrent ·  entr · 登录后 · 版主 · torrent · Produ · 和内容 ·  '}  *(init: 和内容 ·  Content · 更新 · 内容 · 修)*
- `query R_z`: torrent · Produ ·  User ·  Marketing ·  Produ ·  entr ·  Users · 登录后  *(init:  Content ·  kita · 更新 · 陈旧 ·  Essay)*

**Top keys:**

-  979 Pages⏎Status : Available For⟪ Download⟫⏎Last
- 2-piano accompaniment)⏎⏎Recording,⟪ download⟫ - 
-  Oct / Nov 2009⏎⏎Pin⟪ It⟫⏎⏎FR
-  that Server.⏎⏎Thanks in advanced!!⏎⏎share⟪¦⟫improve
- -forecasting/⏎⏎Other suggestions?⏎⏎share⟪¦⟫improve
-  by James Parsons • Updated Feb 4th,⟪ ⟫20
-  to another , without any data loss.⏎⏎share⟪¦⟫improve
- , Esq. on April 29,⟪ ⟫20

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- alization⏎⏎Academic article⏎  •⟦ Show⟧  →  Academic article⏎  •⟪ Show⟫ author  (0.88, h2)
- ⏎⏎Other suggestions?⏎⏎share¦im⟦prove⟧  →  ⏎⏎Other suggestions?⏎⏎share⟪¦⟫im  (0.44, h1)
- ,private hospital,Professional Values}, url =⟦ {⟧  →  ,Professional Values}, url =⟪ {⟫http  (0.43, h2)
-  Nov 2009⏎⏎Pin⟦ It⟧  →  2009⏎⏎Pin⟪ It⟫⏎⏎  (0.99, h2)
-  2.31MB⏎⏎click⟦ here⟧  →  .31MB⏎⏎click⟪ here⟫⏎⏎  (0.85, h2)
-  Server.⏎⏎Thanks in advanced!!⏎⏎⟦share⟧  →  ⏎⏎Thanks in advanced!!⏎⏎⟪share⟫¦  (0.65, h2)

### L7 kv1

#### L7 kv1 c96 (head h6) — work 0.064, rate 0.001 | cos(k, init)=0.41, cos(q, init)=0.17, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`: :The · USS · 勒 · ：" · Ele · "s · usan · "name  *(init:  pornstar · ayan ·  playable · gaard · ookie)*
- `key S_z`: But · _DEFINE · sab · Ele · -but · "s · "]/ · (JSON  *(init: 欺凌 · gang · ackle · ucket · 救治)*
- `key R`: aston · aires · 这个问题 · abit · .eth · cript · _pag · 已形成  *(init:  anytime · ood ·  nay · 一盘 · 会选择)*
- `key R_z`: _pag · 實施 ·  fazer ·  Ella · 已形成 ·  xpos · ξ · xEA  *(init:  anytime ·  Ary ·  hafta · 会选择 · 茶水)*
- `query S`:   ·  pornstar ·  " · \n · “ · ablish · sert · "  *(init: \n ·   ·  pornstar ·  " · sert)*
- `query S_z`:  pornstar · wargs ·  " · enticator · ensible · ability · ablish · ventus  *(init: wargs · argv · gable · 无畏 ·  newbie)*
- `query R`: ‑ ·  ____ ·  ** ·  ___ ·  _____ · ____ · \xa0 · 这一问题  *(init:  whom ·  sworn · 配备了 · enci · 福星)*
- `query R_z`: I ·  _____ ·  ____ · ____ ·  ___ ·  facility · FORMAT · 这一问题  *(init: _IB · 福星 ·  protagonist · 日夜 ·  campes)*

**Top keys:**

-  of position at second base, and is a downgrade⟪ defensively⟫ from Orlando
- . How in the world can it be determined that⟪ the⟫ WaPo
- , it's meant to be a natural clomid⟪ but⟫ not as
- ? Your house shouldn't be any different⟪.⟫ ⏎⏎
-  in joining the military, but find it increasingly difficult⟪ to⟫ find a
- ed and for once in the year letting them take⟪ the⟫ dirt while
-  Layout⏎⏎⏎Austin, TX -- (SBWIRE⟪)⟫ -- 
-  and a scoundrel. Well her opinion,⟪ but⟫ such int

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  or “Environmental Studies.”⏎⏎Colonel⟦ Ross⟧  →  ⟪Canadian⟫ high  (0.78, h4)
-  article⏎  • Show author(s)⟦ (⟧  →  ⟪•⟫ E  (0.59, h6)
-  climate change or adapt, said Ana V⟦iced⟧  →  ⟪New⟫ Research  (0.55, h7)
- .⏎⏎3375_0⟦0⟧  →  ⟪Jul⟫ius  (0.53, h7)
- 12:14⏎⏎1 Answer⟦ ⟧  →  ⟪Take⟫ the  (0.51, h7)
- 9.19}, abstract = {⟦Background⟧  →  ⟪@⟫article  (0.52, h7)

#### L7 kv1 c78 (head h7) — work 0.012, rate 0.090 | cos(k, init)=0.41, cos(q, init)=0.54, cos(k, q)=+0.29

**Lens reads (trained; init in parentheses):**

- `key S`:         \r\n\r\n ·  ( · \n\n ·         \r\n        \r\n · （ ·         \n    \n ·         \n        \n        \n · <¦im_end¦>  *(init:         \r\n\r\n · \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n        \r\n · \t\r\n\t\r\n)*
- `key S_z`: \\"] · ']} ·  furious ·                                                        · 很可能 · "]} · ))] ·  }))  *(init: 偶爾 ·  είναι · 的一位 · ’’ · \tcurr)*
- `key R`: :¦¦ · 为了方便 · 代之 · ibil · 若要 · estring · 恐 · \\">"  *(init:  "-", · 母子 · ,:] · ','- · 父子)*
- `key R_z`: :¦¦ · 若要 · 为了方便 · \\">" · \tK · _> · estring · ):\\  *(init: (outfile · 有一種 · ,:] · ','- · ":"/)*
- `query S`:   · \n · “ ·  " · s · " · 慰 ·  pornstar  *(init:   · \n ·  " · “ ·  pornstar)*
- `query S_z`: s · 盛的 · 慰 · “ ·  " · ablish · " ·  #  *(init: nya ·  sensation · izable ·  " · s)*
- `query R`: <¦im_end¦> · 了我的 · erner · 若要 · isted · 然大 · iose · Perform  *(init: ____ ·  ____ · uno · 安息 · _____)*
- `query R_z`: 了我的 · 若要 ·  tome ·  î ·  fortified · Perform · 这件 · 少有  *(init: ____ ·  ____ · uno ·  regress · ________)*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
-  2006⏎⏎Twenty-Nine Medical⟪ Causes⟫ of “
- 12⏎⏎Gracen's 4th Birthday⟪!⟫⏎⏎On
-  okay : Action, activity and the chance to play⟪⏎⏎⟫56
-  Free Speech, and Other Things People Don't Get⟪⏎⏎⟫By William
- Gandhi, the patron saint of misogynists⟪⏎⏎⟫This article
-  Paradox of Professionalism in Inner-City Schools⟪⏎⏎⟫Darling
-  2007⏎⏎⏎Escherichia⟪ coli⟫ Cluster Evaluation

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- .⏎⏎Divination of Temporal Power⟦⏎⏎⟧  →  The State that Justifies⟪⏎⏎⏎⏎⟫State  (0.75, h6)
- , hence the similar title.smoke⏎⏎⟦Pred⟧  →  Predator of Flame⟪⏎⏎⟫Good  (0.35, h7)
-  mean thank you, Indian Idol!⏎⏎⏎⟦m⟧  →  , 2008⟪⏎⏎⟫Why  (0.24, h4)
- dynamics and control of proteostasis⟦⏎⏎⟧  →   and control of proteostasis⟪⏎⏎⟫Each  (0.73, h6)
- ⏎⏎nothing like a thick creamy soup to⟦ celebrate⟧  →  Cele⟪brate⟫ the  (0.58, h7)
- ed it below.⏎⏎  • So⟦ya⟧  →  S⟪oya⟫ Iso  (0.82, h7)

#### L7 kv1 c231 (head h5) — work 0.011, rate 0.178 | cos(k, init)=0.27, cos(q, init)=0.45, cos(k, q)=+0.31

**Lens reads (trained; init in parentheses):**

- `key S`:   · - · \n · \n\n · ( ·  ( · / · .  *(init:  herein ·  nations · -part · \x80 ·  PAN)*
- `key S_z`: 本文 ·  chapter ·  Summary ·  summary ·  Topics · /articles · 章节 · -article  *(init:  contends ·  nations ·  herein · 本期 ·  dynamics)*
- `key R`: 本帖 · emie · -article · bella · 笑笑 · ... ·  \n ·  topics  *(init: 不讲 · öff · ..." · \x80 · ...')*
- `key R_z`: -article · bella ·  topics · 本帖 ·  blog ·  topic · 细心的 · (verbose  *(init: _rwlock ·  dois · \x80 · 不讲 · ·)*
- `query S`:         \r\n\r\n · 让广大 · 到这 · \r\n\t\t\r\n ·         \r\n        \r\n · 的这些 · 至此 · 向记者  *(init: \n\n · . · \n · **. · .**)*
- `query S_z`: 至此 · 到这 · 也该 · 此番 · 如上 · 的这些 · 上述 ·  estos  *(init: 分析的 · )** ·  topics · analysis ·  Sections)*
- `query R`: untu · 分解 ·  budgets · 偿 ·  vak · kins · (Table ·  muk  *(init:  titled · 档 · 心酸 · itled · 出一份)*
- `query R_z`: 分解 · (Table ·  vak · untu ·  Table ·  PROFESSION · 正如 ·  Decom  *(init:  sexist ·  titled · 心酸 · sections ·  excerpts)*

**Top keys:**

-  want to post a response. So you get both⟪.⟫ Lucky you
-  take to address the problem and to evaluate responses.⟪ The⟫ guide addresses
- , the patron saint of misogynists⏎⏎This article⟪,⟫ written cur
- .⏎Following Dr. Pfeiffer’s text are⟪ sections⟫ added by
- 015.⏎⏎All posts will be moved⟪ to⟫ my tumblr
-  been meaning to write this post for quite some time⟪.⟫ I didn
-  impact democracy. Ciara Torres-Spelliscy⟪ is⟫ the Ler
- 08. This interview – in an abbreviated version⟪ –⟫ was originally

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  different factors, which I'll go into⟦ in⟧  →  , which I'll go into⟪ in⟫ a  (0.65, h7)
-  the problem and to evaluate responses. The⟦ guide⟧  →   Crimes Against Tourists⏎⏎This⟪ guide⟫ addresses  (0.64, h6)
- , sorry posting has been light, and⟦ it⟧  →  , sorry posting has been light⟪,⟫ and  (0.44, h4)
-  This interview – in an abbreviated version –⟦ was⟧  →   – in an abbreviated version –⟪ was⟫ originally  (0.67, h7)
-  let herself fall out of the bed instead⟦ of⟧  →   herself fall out of the bed⟪ instead⟫ of  (0.37, h5)
-  of the way, we can get down⟦ to⟧  →   way, we can get down⟪ to⟫ why  (0.65, h7)

#### L7 kv1 c122 (head h5) — work 0.009, rate 0.140 | cos(k, init)=0.26, cos(q, init)=0.44, cos(k, q)=-0.02

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · …the · ('<? · (resultado · 版下载 · 向记者 · (WebDriver ·  relent  *(init: \r\n\t\t\r\n · \t\t\n\t\n ·         \n        \n        \n · \t\t\t\t\r\n ·         \r\n\r\n)*
- `key S_z`: (Program · 本帖 · 讓大家 · &eacute · 二十世纪 · (Packet · (configuration · 讓他們  *(init: 所言 · ・・ · \t\t\n\t\t\n · \t\t\n\t\n · \tos)*
- `key R`: ).</ · ”… · [self · icca · 难怪 · udian · ― · -over  *(init: \n                        \n · &amp · \n            \n · &gt · \n                    \n)*
- `key R_z`: ("</ ·  pregnant · [self · 颇具 · .Many · [* · fight · /The  *(init: &gt · &amp · (itr ·  psz ·  Pager)*
- `query S`:   · \n ·  " · “ · . ·  “ · " · \n\n  *(init:  pornstar ·  `" · 吸睛 · 感十足 · ablish)*
- `query S_z`:  " · “ · paced · nya · . ·  “ · .); · {'  *(init: 吸睛 · 感十足 · 日消息 · RGBA · 爆棚)*
- `query R`:  wonder · 到这里 · ευ · 直到现在 · 在游戏中 · !. · .Here ·  Streets  *(init: .! · . · conom · !. · {}.)*
- `query R_z`: 直到现在 ·  wonder · .Here · 在游戏中 · 在生活中 ·  farmer · 到这里 ·  Streets  *(init: .! · . · conom · ക · {}.)*

**Top keys:**

-  remote access. By default this is port 3⟪3⟫89
-  other women and children at a monastery in Kung⟪yang⟫on for
- : You can go back historically when [Tul⟪sa⟫, Ok
-  above mentioned method is not practical, then follow the⟪ below⟫ steps.
- We hear a lot of Chicken Little talk about the⟪ economic⟫ turmoil that
-  and female soldiers.”⏎⏎Rabbi Eli Sad⟪an⟫
-  the six holes were drilled, I set up the⟪ desk⟫, lined
- .)⏎⏎A simple answer to these challenges of cultural⟪ distance⟫ and academic

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  for remote access. By default this is⟦ port⟧  →  ) needs to allow the correct⟪ port⟫ for  (0.55, h5)
- , then follow the below steps.⏎⏎⟦You⟧  →   not practical, then follow the⟪ below⟫ steps  (0.21, h5)
- , I set up the desk, lined⟦ it⟧  →   drilled, I set up the⟪ desk⟫,  (0.22, h5)
-  this answer⏎Backtesting and BackC⟦asting⟧  →  improve this answer⏎Back⟪testing⟫ and  (0.72, h5)
-  to these challenges of cultural distance and academic⟦ background⟧  →   answer to these challenges of cultural⟪ distance⟫ and  (0.41, h5)
-  QuikTrip first started building stores in⟦ St⟧  →   back historically when [Tul⟪sa⟫,  (0.37, h5)

### L11 kv0

#### L11 kv0 c29 (head h1) — work 0.073, rate 0.041 | cos(k, init)=0.29, cos(q, init)=0.31, cos(k, q)=-0.02

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n · (resultado · ('<? · =<? ·  relent ·         \r\n\r\n · …the  *(init: \r\n\t\t\r\n · …the ·  neighb · 給她 · ].')*
- `key S_z`: 講述 · \t\t\t\t\t\r\n · 給他 · 對他 · 給她 · .authService ·  मद · =<?  *(init: ']= · usche · 长度的 ·  scholarships · -validation)*
- `key R`: 、“ · sto · τά · 颊 ·  (" · anine ·  \'{" · 走过来  *(init: enthe · ellers · \n\n · idane ·  \n\n)*
- `key R_z`: 颊 ·  \'{" ·  rects · .pause · ("[ · τά · sto · emap  *(init: enthe · idane · 乙醇 · ethyl · ellers)*
- `query S`:  pornstar ·   ·  " · “ ·  Gundam · bows ·  `" · s  *(init: hh · éch · obb · rh · Kh)*
- `query S_z`:  Gundam · bows · CSS · zzle · 作成 · {$ · ANDING · ([^  *(init:  Nx · unsch ·  Balls · _house ·  ncols)*
- `query R`:  of · 着的 ·  for · adapt · -of · utton · 其对 · -free  *(init: (es · éph · erne · ighb · alez)*
- `query R_z`: 着的 ·  of ·  for · _ad · -guid · -of · adapt · 远比  *(init: 其 · え · erne · 期许 · "h)*

**Top keys:**

-  not as strong so for instance I had my dd⟪ on⟫ clomid
-  our ability to connect with Canadians, to find new⟪ recruits⟫ and make
-  programs into teaching positions. But the barriers facing older⟪ students⟫ of color
-  solar masses at the center of our Milky Way.⟪⏎⏎⟫Stellar
-  all else fails, you can use something like goto⟪ my⟫ pc.
- 5. Fails tohaagandsons2⟪ prevent⟫ the escape
-  as migrating emails from one Imap to another I⟪map⟫ server can
-  of the national debt – and whether a Scotland denied⟪ the⟫ use of

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  methods (such as PFGE with additional⟦ restriction⟧  →  ⟪⏎⏎⟫Volume  (0.91, h1)
-  toward clarifying existing rules.⏎⏎Z⟦ion⟧  →  ⟪Female⟫ politicians  (0.90, h1)
-  by a lack of Vitamin B3 (⟦ni⟧  →  ⟪Thursday⟫,  (0.89, h1)
- ilineal Cultural Evolution To Functionalism Several⟦ anthrop⟧  →  ⟪Research⟫ paper  (0.98, h1)
- modia, together with traces produced by⟦ slime⟧  →  ⟪Recently⟫,  (0.88, h1)
-  35-minute, single movement,⟦ ch⟧  →  ⟪Patrick⟫ Lee  (0.95, h1)

#### L11 kv0 c228 (head h1) — work 0.019, rate 0.135 | cos(k, init)=0.37, cos(q, init)=0.58, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`: , ·   · . · \n\n · : · ：** · \n · :**  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n ·         \n        \n        \n)*
- `key S_z`: ;"> · ?> · "], ·  """ · ая · ("¦ · "]: · }],  *(init: _CM · (cm ·  Carlo · _cm · Marco)*
- `key R`: 当其 · anu · 違 · cks · leine ·  discre · 既能 · &q  *(init: 貌 · olec · 区 · 地上 · 满怀)*
- `key R_z`:  **************** · 違 ·  taka ·  %) · anu · 当其 · 履行的 · 医务  *(init: 门上 · 一臉 · 結婚 · /tcp · 上街)*
- `query S`:  pornstar · 感十足 · opathy · outube · 火烧 · 物语 · .exports · orney  *(init: aray · icky · avery · ama · AML)*
- `query S_z`: outube ·  ragu · 感十足 · 莎 · 物语 · 乳头 · olda · allahu  *(init: 台上 · Pal · 支付宝 · aguay · ًّا)*
- `query R`:  devote · meric ·  muk · dna · ombies · gons · 厮 · 确认后  *(init: rch · phan · ombies · íz · 'd)*
- `query R_z`:  devote ·  muk · "It · ombies · innov · _n ·  priority · Ev  *(init: Buttons · ombies · 'd · 应为 · rch)*

**Top keys:**

- q. on April 29, 2⟪0⟫14
- ⏎⏎Saturday, November 12, 2⟪0⟫05
- !⏎⏎⏎Saturday, November 8, 2⟪0⟫14
- iberation Veganism September 3, 2⟪0⟫10
-  increases in crime and tourism; major economic crimes (⟪e⟫.g.,
-  Cluster Evaluation. Emerg Infect Dis. 2⟪0⟫07
-  Parsons • Updated Feb 4th, 2⟪0⟫21
- Darling-Hammond and Youngs (2⟪0⟫02

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 'd either need to open up port ⟦3⟧  →  ⟪Take⟫ the  (0.95, h1)
- : 2/51⏎⏎SAN⟦ JO⟧  →  ⟪S⟫print  (0.96, h1)
-  GMO soybeans and the waste products of⟦ factory⟧  →  ⟪Tag⟫ Archives  (0.87, h1)
-  let loose a belch (at ⟦3⟧  →  ⟪Sunday⟫,  (0.70, h1)
-  back historically when [Tulsa,⟦ Ok⟧  →  ⟪What⟫ Are  (0.84, h1)
-  Available For Download⏎Last checked : ⟦2⟧  →  ⟪Read⟫ The  (0.92, h1)

#### L11 kv0 c229 (head h2) — work 0.014, rate 0.141 | cos(k, init)=0.38, cos(q, init)=0.64, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`: \t\r\n\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \r\n\t\t\r\n · \t\t\n\t\n · \tcnt · \tpp ·         \n        \n        \n  *(init: \t\t\t\t\r\n · \t\r\n\t\r\n · \t\t\n\t\n · \r\n\t\t\r\n ·         \r\n\r\n)*
- `key S_z`: \t\r\n\t\r\n · \tcnt · \tmeta ·  có · \tcommon · \tcomment · \tview · \t\t\t\t\t\r\n  *(init:  ax · .cid · _chain · occ · .mixin)*
- `key R`: 、“ ·  univers · 、「 ·  “… · 普及 · 未经授权 ·  „ · osi  *(init:  emer · TAG · 夫 · 、“ ·  others)*
- `key R_z`:  univers · 、“ · 盡快 · 普及 ·  nga · 未经授权 · 、「 ·  “…  *(init: TAG · 三班 ·  blockIdx · 我也要 ·  emer)*
- `query S`: \t\t\t\t\r\n · \r\n\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n · \t\t\n\t\n ·                     \r\n ·         \r\n        \r\n · \tfp  *(init: \t\t\t\t\r\n · \t\r\n\t\r\n · \r\n\t\t\r\n ·         \r\n\r\n · \tfp)*
- `query S_z`:  ------------------------------------------------------------------------------------------------ ·  following · \n\n\n\n\n\n · 會上 ·  trong · \twp · 為準 · \tplt  *(init: ♦ · Von · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n · >< ·  ▼)*
- `query R`: ymous ·  -, · uard · 、“ · chool · 规模最大 · ▼ ·  "@  *(init: ymous · 少 · 和内容 · uard · \n\n)*
- `query R_z`:  "@ · ymous ·  "¦ ·  newsletter ·  -, · chool ·  vi · 规模最大  *(init: ymous · \n\n\n · 少 · 大公 · uard)*

**Top keys:**

-   • Nichole (DirrtyH)⟪⏎⟫    
-  great blog name.⏎⏎Li'l Innocent said⟪...⟫⏎⏎And
-  thank you, Indian Idol!⏎⏎⏎megan said⟪...⟫⏎⏎i
-  from either amendment.⏎⏎⏎topsecretk9 said⟪...⟫⏎⏎⏎I
-  a VPN connection.⏎⏎share¦improve this⟪ answer⟫⏎⏎Both
-  find more options.⏎⏎share¦improve this⟪ answer⟫⏎⏎As
-  of his philosophy.⏎⏎⏎anilkurup said⟪...⟫⏎⏎The
- , November 8, 2014⟪⏎⏎⟫Sister

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  RDC connections locally.⏎⏎share¦⟦im⟧  →  ⏎⏎share¦improve this⟪ answer⟫⏎⏎  (0.18, h2)
-  blog name.⏎⏎Li'l Innocent⟦ said⟧  →  R. Porrofatto said⟪...⟫⏎⏎  (0.53, h2)
- , Indian Idol!⏎⏎⏎megan said⟦...⟧  →   Idol!⏎⏎⏎megan said⟪...⟫⏎⏎  (0.78, h3)
- , at what frequency.⏎⏎share¦⟦im⟧  →   suggestions?⏎⏎share¦im⟪prove⟫ this  (0.57, h2)
- 'll find more options.⏎⏎share¦⟦im⟧  →   loss.⏎⏎share¦im⟪prove⟫ this  (0.74, h2)
-  either amendment.⏎⏎⏎topsecretk9⟦ said⟧  →  .⏎⏎⏎topsecretk9⟪ said⟫...  (0.82, h3)

#### L11 kv0 c247 (head h1) — work 0.013, rate 0.154 | cos(k, init)=0.34, cos(q, init)=0.56, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`: \t\t\n\t\n · \r\n\t\t\r\n ·  sophistic · \t\t\t\t\r\n ·  relent · 网友上传 · \t\r\n\t\r\n · 其他媒体  *(init:  OWNER ·  Peg · REP · rop · POOL)*
- `key S_z`: 出来后 · 每週 ·  Dominique ·  ************************************************************************** · 网友上传 · .drawString · 当地政府 ·  ydk  *(init:  OWNER ·  Reporter · .offer · profit · Rap)*
- `key R`:  besides · ernaut · orative · 'l · ]+)/ · emente · 会发生 · upply  *(init: they ·  they · heck · thinkable · eter)*
- `key R_z`: 'l · (text ·  As ·  besides · ernaut · /Z · 实用性 · 想了想  *(init:  reun ·  de · -items · 綠 ·  getItem)*
- `query S`: oop · AAP · APER · QP · ocop · ocal · locker · qp  *(init: quer · reek · pear · PEG · 珀)*
- `query S_z`: APER · QP · ocop · qp · aper · PER · AAP · ocal  *(init: PEG · 珀 · irq ·  pug · 摩羯)*
- `query R`: 니다 · usal · nell · ton · mez · oucher · ston ·  esteemed  *(init: 니다 · onomic · haps · ultur · idge)*
- `query R_z`: usal ·  esteemed · ton · nell ·  statements · this · 니다 · lament  *(init: (q · istani · onomic · /q · gle)*

**Top keys:**

-  coverage from TV and cable networks.⏎⏎Heath⟪:⟫ Gary Johnson
-  topic, and I'll go into it a bit⟪ later⟫. Basically
- , but it's like one big, ongoing Out⟪lander⟫ movie or
-  excited about some geriatric?⏎⏎Oh yeah…⟪⏎⏎⟫Calder
- et, December 5, 201⟪6⟫. (
-  CEO of Centice. ⏎⏎Potuluri⟪:⟫ My research
-  this answer, but agree don't forward all R⟪DP⟫ traffic from
-  in person, or participating in wellness activities can be⟪ expensive⟫, and

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  $8 million in venture funding⏎⏎A⟦ Q⟧  →  ⟪pat⟫ented  (0.83, h1)
- 019}, publisher = {B⟦aq⟧  →  ⟪@⟫article  (0.87, h1)
-  adapt, said Ana Vicedo-C⟦abr⟧  →  ⟪New⟫ Research  (0.88, h1)
-  gland duct with the rest being in the⟦ par⟧  →  ⟪Select⟫ Page  (0.84, h1)
- After King Ferdinand II of⟦ Ar⟧  →  ⟪S⟫ant  (0.86, h1)
-  correspondent.⏎⏎A male soldier from the⟦ co⟧  →  ⟪Female⟫ politicians  (0.86, h1)

### L11 kv1

#### L11 kv1 c58 (head h5) — work 0.040, rate 0.060 | cos(k, init)=0.41, cos(q, init)=0.49, cos(k, q)=-0.02

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · (resultado · …the · ('<? · ,'% · \t\t\t\t\r\n · :The · “When  *(init: (resultado · maxcdn · ('<? · 向记者 · (aux)*
- `key S_z`: ’av · “When · (aux · “What · (visitor · ,'% · (Response · (resultado  *(init: +y · cyan ·  RETURN · maxcdn · Mutation)*
- `key R`: 日早上 · ).</ · ohl · couldn · %E · ('{{ · sWith · XS  *(init: egers ·   \n · izabeth · ovel ·  \n)*
- `key R_z`: (arr · (bounds · (feed · (reply · couldn · (guid · XA · (audio  *(init: egers · _df · 本协议 · _tuple ·  fulfil)*
- `query S`:  pornstar · ventus ·  creampie · enticator ·  `" · awning ·  Gundam · opathy  *(init:  pornstar · iams · theless · bows · ithub)*
- `query S_z`:  pornstar · enticator ·  Gundam · 去吧 ·  backpage · 桃李 ·  creampie · vrolet  *(init: 信托 · ampton ·  prezi · igenous · typeof)*
- `query R`:  nonetheless · igger · 大圣 · 的那种 · zion · 處的 · 之外的 · witch  *(init:  lined ·  nonetheless · ARGER · ork ·  then)*
- `query R_z`: _st · 處的 · 大圣 ·  dan · _g · (st ·  prolifer · 就意味着  *(init: 就没 ·  lined · +f · ARGER · GROUND)*

**Top keys:**

- , maybe because you have hundreds of email accounts and⟪ going⟫ with the
-  to navigate, what information it presents, and whether⟪ or⟫ not it
-  for weeks.⏎⏎A couple of beginner exercises for⟪ in⟫ research to
-  casting"...and your point being? Just glimpsing⟪ over⟫ your link
-  cruel and inhumane form of torture that should⟪ their⟫ voluntary mobility
-  in retaining energy than supplying energy. If⟪ the⟫ gas tank
- , said not enough aid was reaching his community.⟪ Each⟫ family was
- ⏎⏎A: You can go back historically when [⟪T⟫ulsa

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  (true to his Jain philosophy of inward⟦ly⟧  →  ⟪Thursday⟫,  (0.59, h5)
-  NL in errors committed and first in un⟦earned⟧  →  ⟪What⟫'s  (0.56, h5)
-  leading science authority for managing the nation’s⟦ marine⟧  →  ⟪Tag⟫ Archives  (0.50, h5)
-  education.⏎⏎Employees: 20⟦ full⟧  →  ⟪pat⟫ented  (0.62, h5)
-  and off guard—and sometimes careless—while⟦ on⟧  →  ⟪2⟫0  (0.54, h5)
- ⏎⏎Thanks lovelies!⏎⏎⏎Saturday⟦,⟧  →  ⟪This⟫ blog  (0.69, h5)

#### L11 kv1 c244 (head h4) — work 0.019, rate 0.120 | cos(k, init)=0.35, cos(q, init)=0.62, cos(k, q)=+0.24

**Lens reads (trained; init in parentheses):**

- `key S`: \n\n · \n ·   · , · . · \n\n\n · \xa0 · -  *(init:  Wed · 頂 · 或小 · 故事情 · 说不出的)*
- `key S_z`:  Blog · 喳喳 ·  \xa0 ·  blog · Ass ·  Ser · 浏览 ·  links  *(init: 或小 · 頂 ·  Wed ·  stir · 喝咖啡)*
- `key R`: !* · 扣 ·  blog ·  CONTRIBUTORS · ninger · ackle ·  prover · 政协副主席  *(init: 成为中国 · obot · onz · 歧 · 成佛)*
- `key R_z`:  blog · !* ·  CONTRIBUTORS ·  posting ·  Blog ·  tutor ·  freelancer · Blog  *(init: 成为中国 ·  scheduler · 成佛 · (ft · 竭诚)*
- `query S`: \r\n\t\t\r\n · \t\r\n\t\r\n · \t\t\t\t\r\n ·  relent ·         \r\n\r\n ·         \r\n        \r\n · \tpp · \t\t\r\n\t\t\r\n  *(init: \t\r\n\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \r\n\t\t\r\n ·         \r\n        \r\n)*
- `query S_z`: _ART · _AGENT · 為例 · ':'' · 截至目前 · 辦公 · \tcurr · 在這個  *(init: 我也要 · 更佳 · 的回答 · 筆記 · !*)*
- `query R`: 疯狂 · ()): · 无序 · airs · 回覆 · agged · 的前沿 · 筆記  *(init:  pé · ctime ·  "?" · 时间 · 得起)*
- `query R_z`: 疯狂 · 的前沿 ·  atheists · 筆記 · 回覆 · 疯狂的 · 无序 · (va  *(init: 时间 · 投稿 · ctime · _distance ·  abril)*

**Top keys:**

- ice!!⏎⏎Saturday, November 12,⟪ ⟫20
- velies!⏎⏎⏎Saturday, November 8,⟪ ⟫20
-  / Nov 2009⏎⏎Pin It⟪⏎⏎⟫FRFI
- ⏎⏎Liberation Veganism September 3,⟪ ⟫20
- acock, Esq. on April 29⟪,⟫ 2
- ⏎⏎⏎Issue link:⏎⏎Contents of this Issue⏎⏎⏎⟪Page⟫ 2
-  Minutes ago!⏎⏎The Fiery Cross Reviews⏎⏎⟪ ⟫ • Tat
-  by James Parsons • Updated Feb 4th,⟪ ⟫20

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- ⏎⏎Other suggestions?⏎⏎share¦im⟦prove⟧  →  ⏎⏎Other suggestions?⏎⏎share⟪¦⟫im  (0.60, h7)
- Thanks in advanced!!⏎⏎share¦im⟦prove⟧  →  Thanks in advanced!!⏎⏎share⟪¦⟫im  (0.58, h7)
-  any data loss.⏎⏎share¦im⟦prove⟧  →   any data loss.⏎⏎share⟪¦⟫im  (0.63, h7)
-  readers trust me and my story?⏎⏎⟦ ⟧  →   me and my story?⏎⏎⟪ ⟫ •  (0.91, h7)
- ,private hospital,Professional Values}, url =⟦ {⟧  →  ,private hospital,Professional Values},⟪ url⟫ =  (0.11, h7)
- ?⏎no reactions⏎⏎comments (7⟦)⟧  →   out?⏎no reactions⏎⏎⟪comments⟫ (  (0.32, h7)

#### L11 kv1 c205 (head h7) — work 0.012, rate 0.175 | cos(k, init)=0.33, cos(q, init)=0.70, cos(k, q)=+0.40

**Lens reads (trained; init in parentheses):**

- `key S`:  herein · 文章了 · 的方法来 · 本篇文章 · –and · .Master · 本篇 · 除此  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n · \t\t\n\t\n · _GRP · 并不代表本网)*
- `key S_z`: 为准 ·  herein · .Master · runde · 本页 · 本篇 · 该如何 ·  Reader  *(init: enan ·  aqui · 本章 ·  here ·  reve)*
- `key R`: umo · 具有以下 ·  analyzing · 和分析 · 和建议 · 与分析 · 有以下 · compiler  *(init: ص · 具有以下 · oub · 以下 · bur)*
- `key R_z`:  analyzing · compiler · 教学 ·  teaches ·  analyze ·  companion ·  homeschool · 教学方法  *(init:  presented ·  Exposition · _BEGIN ·  exposition · ص)*
- `query S`: \t\r\n\t\r\n · 尽可能的 ·     \n    \n    \n · 也是十分 · 。。 · 本篇 · 本篇文章 · 闆  *(init: \t\r\n\t\r\n · \n\n\n\n\n\n · ulle ·  prelimin ·     \n    \n    \n)*
- `query S_z`:  Provide · 本篇 · 尽可能的 · 我也要 · 隊的 ·  provide ·  Write ·  weitere  *(init: 分析和 ·  Discussion ·  reviewed ·  categorized ·  Review)*
- `query R`: !I ·  ANAL · 堵 · 次第 ·  herein · 筆者 ·  !!!! · !!!!!  *(init:  herein ·  analysis ·  empir ·  analyze ·  ponder)*
- `query R_z`:  ANAL · _CERT ·  analyze ·  researching ·  MAT ·  HARD ·  lesson · 筆者  *(init:  analyze ·  analyzed ·  student ·  ANAL · 采访)*

**Top keys:**

-  take to address the problem and to evaluate responses.⟪ The⟫ guide addresses
- 8 million in venture funding⏎⏎A Q & A⟪ with⟫ founders David
-  his blog in 2008. This⟪ interview⟫ – in
- ⏎⏎FRFI 211 October / November⟪ ⟫20
-  has a challenge out to which I actually want to⟪ post⟫ a response
- 't Get⏎⏎By William Peacock, Esq⟪.⟫ on April
- ⏎Following Dr. Pfeiffer’s text are sections⟪ added⟫ by the
-  on my network. But what i would like to⟪ know⟫ is..........

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 8. This interview – in an abbreviated⟦ version⟧  →   place.⏎⏎Following is an⟪ interview⟫ with  (0.15, h4)
-  my every spin of the crank. I⟦'ll⟧  →  , sorry posting has been light⟪,⟫ and  (0.32, h5)
- lastic Eumetazoa,” we⟦ propose⟧  →  umetazoa,” we⟪ propose⟫ a  (0.48, h7)
-  to help you analyze your local problem.⟦ Finally⟧  →   Crimes Against Tourists⏎⏎This⟪ guide⟫ addresses  (0.14, h7)
- uri, ECE PhD’04⟦⏎⏎⟧  →   ECE PhD’04⟪⏎⏎⟫Dr  (0.47, h7)
-  have a vote or any special insight.⟦ But⟧  →   more numerous, than that.⟪ This⟫ is  (0.16, h7)

#### L11 kv1 c210 (head h4) — work 0.010, rate 0.151 | cos(k, init)=0.43, cos(q, init)=0.62, cos(k, q)=+0.02

**Lens reads (trained; init in parentheses):**

- `key S`: porno ·  Pett · rowave · 死神 ·  rint · 斑点 · ByEmail · 英语口语  *(init:         \n        \n        \n · _nn ·  portfolios ·  execut · programm)*
- `key S_z`: religious · porno ·  pesticide · 英语口语 · Venta · 斑点 · 一氧化碳 ·  Pett  *(init:  portfolios · programm ·  programming · 体育 ·  execut)*
- `key R`: -only · 策 · 通 ·  Subs · enti · ByID ·  doom · oppers  *(init: 为什么会 ·  aborted · 下同 ·  kara ·  revit)*
- `key R_z`: -only ·  Danger · ByID ·  Tribun · Picker · 策 ·  Subs · leetcode  *(init:  aborted ·  Tasmania · 呆在 ·  revit ·  Lou)*
- `query S`:  pornstar ·  " ·   · ventus · 何为 · 本命 · sert · 红尘  *(init:  pornstar ·   ·  " · ventus ·  `")*
- `query S_z`: ordial · 红尘 · 何为 · 本命 · 黄沙 · ducted · 实力 ·  opendir  *(init:  pornstar ·  opendir · ottenham · ventus · 涉嫌)*
- `query R`: 奈何 · 武道 · igital · 編 · virtual · vat · 什么意思 · GetMethod  *(init: 什么意思 · GBT · 花鸟 ·  unrelated · 权和)*
- `query R_z`: 武道 · GetMethod · virtual ·  Electricity · .vote · igital · DJ · 新能源  *(init: 花鸟 ·  sports · 競賽 · GBT ·  vat)*

**Top keys:**

-  and thinking about taking over the counter items to boost⟪ fertility⟫.⏎⏎
-  World Finds a Space⏎⏎In Puerto Rico, the⟪ art⟫ blogs have
- : Haag and Sons⏎⏎Making a living off of⟪ fishing⟫ seems to
- 6⏎⏎Twenty-Nine Medical Causes of “Sch⟪izophren⟫ia”
- , they generally lack the academic background necessary for effective⟪ teaching⟫. (
-  a Lawyer⏎⏎More Options⏎⏎Donald Sterling, Free⟪ Speech⟫, and
-  you do it is simple. If the number of⟪ email⟫ accounts that
-  North India will laugh at our idea of what feels⟪ cold⟫, but

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- - The first effort to document the local⟦ cultural⟧  →  ⏎⏎In Puerto Rico, the⟪ art⟫ blogs  (0.19, h5)
-  to the large-scale monoculture approach to⟦ agriculture⟧  →  ⏎⏎Making a living off of⟪ fishing⟫ seems  (0.24, h5)
- . Though quite shy by nature, when⟦ it⟧  →   he has shown a disposition for⟪ sport⟫.  (0.84, h4)
- 00 plus 600 ‘⟦civil⟧  →   Southern Command the use of seven⟪ military⟫ bases  (0.23, h5)
-  creation to suffer this fate, the Caesar⟦ salad⟧  →   the use of egg whites in⟪ cocktail⟫ recipes  (0.26, h5)
-  “Media and Communications” or “Environmental⟦ Studies⟧  →   the Canadian elite’s embrace of⟪ militar⟫ism  (0.26, h5)

### L15 kv0

#### L15 kv0 c134 (head h0) — work 0.048, rate 0.089 | cos(k, init)=0.25, cos(q, init)=0.33, cos(k, q)=+0.04

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n · …the · (resultado ·         \r\n\r\n ·  relent · ywords · ('<?  *(init: , · ，《 · :The · dde ·  〈)*
- `key S_z`: 讓他們 · 他们还 ·  hones · 这样的事情 · 的過程中 ·  neighb · (resultado · 'post  *(init: -cloud · _cloud ·  SCH ·  beams · ("")*
- `key R`: \n                \n · \n                        \n · \n      \n · \n                    \n · 见图 · ).</ · (details · \n            \n  *(init: 雾 · 贝壳 · olar · icken · 兑)*
- `key R_z`: (details · 见图 · (vals · \n                \n · (userId · illegal · Kids · (job  *(init: 贝壳 · 雾 ·  artisan ·  Annotation ·  Annotations)*
- `query S`:  pornstar · ventus · theless ·  creampie · enticator · ablish ·  " ·  Blowjob  *(init: aaS ·  pornstar · intosh · 特级 · ventus)*
- `query S_z`:  pornstar · stered ·  Gundam ·  backpage · oxetine ·  baseman · enticator ·  StringIO  *(init: 许诺 · intosh · ♡ ·  anthropology ·  domicile)*
- `query R`: 各个环节 · .story · olia ·  ideally ·  sponsored · 之巅 · thus · 情况下  *(init: enan · INET · versible · empor · quilla)*
- `query R_z`: 碘 ·  sponsored ·  Adventure · .story · 各个环节 · 喜马拉雅 · \tbl · 之巅  *(init:  citt · 聚居 · versible · enan · Portrait)*

**Top keys:**

-  also it will upload all mails to new server automatically⟪(as⟫ its the
- : Police formattings cover letter ymca⟪ of⟫ formatting cover
-  note on how to reduce that gyno nipples fat⟪ inverted⟫ fat always
-     I've been taking 2-6 just⟪ because⟫ that's
-  stone, or in EXCEPTIONALLY rare cases if an⟪ individual⟫ is able
-  your point being? Just glimpsing over your link⟪ it⟫ does
-  what’s your favorite book now?)⏎Can't⟪ really⟫ pick a
-  questioning the press about leaking to the press - and⟪ especially⟫ Pinc

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  = {Hospital Practices and Research}, volume⟦ =⟧  →  ⟪@⟫article  (0.92, h0)
-  the study and a climate change and health⟦ scientist⟧  →  ⟪New⟫ Research  (0.73, h0)
-  to commemorate the centenary of the outbreak⟦ of⟧  →  ⟪Patrick⟫ Lee  (0.71, h0)
- 18th century by John Michell⟦ and⟧  →  ⟪Saturday⟫,  (0.70, h0)
- 3 on his return from his first voyage⟦ to⟧  →  ⟪S⟫ant  (0.62, h0)
- Y⏎Site Menu ▼⏎⏎Crimes⟦ Against⟧  →  ⟪2⟫0  (0.89, h0)

#### L15 kv0 c4 (head h1) — work 0.023, rate 0.134 | cos(k, init)=0.39, cos(q, init)=0.76, cos(k, q)=+0.30

**Lens reads (trained; init in parentheses):**

- `key S`:  blog · \n\n\n\n\n\n · \tpp · \n\n\n\n · \n\n · \xa0 · blog · !*  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n · \t\t\n\t\n)*
- `key S_z`:  blog · Blog · blog ·  Blog ·  blogs ·  posts · /blog · Join  *(init:  Este · _gs · 億 · この · Este)*
- `key R`: opil · \n · onsor ·  voce ·  copyrighted · ctal · 不定期 · 有意  *(init:  \n\n\n · ponce ·  rote ·  Aad · .tom)*
- `key R_z`:  blog ·  formatting ·  copyrighted · onsor · LET ·  voce · 存档 · 有意  *(init:  Aad ·  endl · epage ·  rer ·  ud)*
- `query S`: \r\n\t\t\r\n · \t\t\t\t\r\n · \t\r\n\t\r\n ·         \r\n\r\n · \t\t\n\t\n · 让广大 ·         \r\n        \r\n · \tpp  *(init: \t\r\n\t\r\n ·         \r\n\r\n · \r\n\t\t\r\n · \t\t\t\t\r\n · \tpp)*
- `query S_z`: \teval · \tprogress · 我也要 ·  Provide ·  aujourd · 等众多 · ':'' · 每天有  *(init: 我也要 · \n\n\n\n\n\n\n\n\n\n\n\n · 討論 ·  ▼ · !*)*
- `query R`: 本站 · olas · {}". · oras · 是我 · 普法 · 在看 · istan  *(init: 本站 · 起 · 重重 ·  copyrighted · 爆笑)*
- `query R_z`: 留言 ·  blog · 本站 · 是我 · olas · 沙发 ·  newsletter ·  subscribe  *(init: 本站 ·  Revision ·  blog ·  renderer ·  markdown)*

**Top keys:**

- d by University at Albany, SUNY⏎Site⟪ Menu⟫ ▼⏎⏎
-  this Issue⏎⏎⏎Page 29 of 7⟪5⟫⏎⏎2
-  from the pit (possibly a new name for the⟪ blog⟫ if this
- ⏎⏎Liberation Veganism September 3,⟪ ⟫20
- ice!!⏎⏎Saturday, November 12,⟪ ⟫20
- velies!⏎⏎⏎Saturday, November 8,⟪ ⟫20
-  by James Parsons • Updated Feb 4th,⟪ ⟫20
- ⏎⏎FRFI 211 October / November⟪ ⟫20

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  you, Indian Idol!⏎⏎⏎megan⟦ said⟧  →  , November 02,⟪ ⟫2  (0.33, h1)
-  either amendment.⏎⏎⏎topsecretk9⟦ said⟧  →  , 2005⟪⏎⟫According  (0.22, h1)
-  {http://www.jhpr.ir⟦/article⟧  →  ://www.jhpr.ir⟪/article⟫_  (0.23, h1)
- , at what frequency.⏎⏎share¦⟦im⟧  →   suggestions?⏎⏎share¦im⟪prove⟫ this  (0.33, h2)
-  out?⏎no reactions⏎⏎comments (⟦7⟧  →   out?⏎no reactions⏎⏎⟪comments⟫ (  (0.50, h2)
-  course.⏎⏎⏎R. Porrofatto⟦ said⟧  →  Monday, July 18⟪⏎⏎⟫The  (0.21, h1)

#### L15 kv0 c229 (head h0) — work 0.014, rate 0.122 | cos(k, init)=0.34, cos(q, init)=0.39, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · ('<? · \t\t\n\t\n · (resultado · …the · 版下载  *(init: ञ ·  Sia · :The · \t\t\t\t\r\n · \r\n\t\t\r\n)*
- `key S_z`:  POINT ·  Eben · \tprogress · ######################################################################## ·  pouvait ·  cherche · ListGroup · \tusage  *(init: aal ·  =[ · .OPEN ·  IMO · .lang)*
- `key R`: ETA · ört ·  Dont · ITY · zyme · 十二指 · etched · 尚  *(init: eec · 恐 · erspective ·  preocup · suggest)*
- `key R_z`: ETA · ->{_ · zyme ·  Dont · etched ·  levy · 社会学 · ört  *(init:  preocup · suggest · eec · erspective · 暗示)*
- `query S`:   ·  pornstar · \n · “ · .edu ·  " ·  `" · bilt  *(init:  pornstar ·  salope ·  creampie ·  Blowjob · bilt)*
- `query S_z`: 礼 · 明知 · antan · auty ·  [(" · 好吃的 · 司 · 一盘  *(init: 小腿 · WebDriver · VICES · lickr · inness)*
- `query R`: apid · ablo · hing · 传真 · 原产地 · gt · 还原 ·  steward  *(init: ARIA · ambo · 天神 · arend ·  zog)*
- `query R_z`: burse ·  polygons · 传真 · apid · 还原 ·  Barbar ·  Arts ·  steward  *(init: ARIA · 天神 ·  redis · ustralia ·  wire)*

**Top keys:**

- 8” when fully extended.⏎⏎IKEA fun⟪times⟫⏎⏎I
-  One of Guillermo’s competitors currently only operating out of⟪ Norway⟫ was interested
-  would reverbate across the colony.⏎⏎For⟪ jogging⟫ my childhood
-  prevention has not historically been part of medical care.⟪ Consulting⟫ with a
-  little things can go a long way for parents.⟪ Six⟫ty-seven
-  (if I make Sense) lol⏎⏎    And⟪ days⟫ you take
-  are able to carry massive amounts of supplies.⏎⏎⟪Long⟫ lines formed
-  ideological state.⏎⏎Divination of Temporal Power⟪⏎⏎⟫During this

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-   Matt Jun 4 '09⟦ at⟧  →  ⟪Take⟫ the  (0.67, h0)
- . –  chrisaycock Jan⟦ ⟧  →  ⟪Take⟫ the  (0.63, h0)
- ⏎⏎Judah Ari Gross is The Times⟦ of⟧  →  ⟪Female⟫ politicians  (0.77, h0)
- ⏎    Thormøhlens gate⟦ ⟧  →  ⟪•⟫ E  (0.63, h0)
-  generally do not display any features of the⟦ condition⟧  →  ⟪m⟫uc  (0.76, h0)
- Y⏎Site Menu ▼⏎⏎Crimes⟦ Against⟧  →  ⟪2⟫0  (0.89, h0)

#### L15 kv0 c251 (head h0) — work 0.013, rate 0.133 | cos(k, init)=0.52, cos(q, init)=0.68, cos(k, q)=-0.08

**Lens reads (trained; init in parentheses):**

- `key S`: 訂房 · Portland · (WebDriver · levator ·  Avalanche · portfolio ·  lingam · 蠣  *(init: \r\n\t\t\r\n ·  sophistic · (WebDriver · 在工作上 · …the)*
- `key S_z`: levator · portfolio · 蠣 · Blockchain · restaurants · 地坪 · 武术 · Portfolio  *(init:  automotive · 農業 · 与投资 ·  الْأ · .choose)*
- `key R`: 和蔬菜 · 史上的 · ording · 史上 · ByID · uku · hop · nasium  *(init: \xa0 · hop · edia · erb · leh)*
- `key R_z`: 史上的 · onclick · 史上 ·  học · /music · ording · hop · annie  *(init: 领域 · 行业的 ·  SHOP ·  folklore ·  steady)*
- `query S`:   ·  " · 本命 · 意思 · 陷 · s · ullah ·  pornstar  *(init:   ·  pornstar ·  " · “ · ventus)*
- `query S_z`:  Pages · 意思 · Pages · 本命 · rames · /static · orary · 从事  *(init: 人类 · 热血 · ystone · 古巴 · fulness)*
- `query R`:  foremost · .music · 道路交通 · 武道 · ocar ·  firearms · 汉语 ·  cricket  *(init: 类产品 · 大丈夫 · ocar · .music ·  sports)*
- `query R_z`:  chess · .music ·  cricket ·  firearms ·  football ·  baseball ·  music ·  foremost  *(init:  football ·  baseball ·  cricket ·  sports · 攝影)*

**Top keys:**

-  World Finds a Space⏎⏎In Puerto Rico, the⟪ art⟫ blogs have
- . It's the dirty little secret of the junior⟪ tennis⟫ world,
- , Serpil}, title = {Professional Values in⟪ Nursing⟫ and the
-  blog if this layout continues). As cynical and exhausted⟪ theatre⟫ goer
- . When Uranus strikes you know it! In⟪ astrology⟫ Uranus
- A 35-minute, single movement, ch⟪oral⟫ work originally
-  and thinking about taking over the counter items to boost⟪ fertility⟫.⏎⏎
-  the gaping wound untouched. A strategic initiative for e⟪-learning⟫ is nothing

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  egg whites in particular, help make a⟦ great⟧  →   you are an avid fan of⟪ cocktails⟫.  (0.21, h0)
- O- The first effort to document the⟦ local⟧  →   for a newspaper report about contemporary⟪ art⟫ and  (0.09, h0)
-  someone has tried to bring it to the⟦ tabletop⟧  →   IDW Games for the Board⟪ Game⟫ Exposure  (0.34, h1)
-  generally lack the academic background necessary for effective⟦ teaching⟧  →   the academic background necessary for effective⟪ teaching⟫.  (0.41, h1)
- ation⏎⏎Google Ads is the world's⟦ largest⟧  →  Why Your New Google⟪ Ads⟫ Have  (0.33, h0)
-  questioning our son's involvement with highly competitive⟦ junior⟧  →   dirty little secret of the junior⟪ tennis⟫ world  (0.42, h0)

### L15 kv1

#### L15 kv1 c253 (head h7) — work 0.096, rate 0.116 | cos(k, init)=0.04, cos(q, init)=0.18, cos(k, q)=+0.01

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n · …the ·         \r\n\r\n · \t\r\n\t\r\n · ,'% · \t\t\n\t\n · #plt  *(init:  app ·  ads ·  bind ·  manip ·  blind)*
- `key S_z`:  pouvait · 根本就 · 讓他 · ']==' · \tbit · 為主 · …it ·  unbek  *(init:  manip ·  blind · Delay ·  leader ·  bind)*
- `key R`: 日中午 · -même · 蔬 · auss ·  sorta ·  sort · dana · onos  *(init: ownt · isma · umu · ･ ·  kot)*
- `key R_z`: 化合物的 · 化合物 · Ana · zeros · 部部长 ·  Gabriela · 尘土 · 调试  *(init:  kot ·  ici · Nu · 合作伙伴 · 这里)*
- `query S`:  pornstar ·   · ventus ·  " ·  `" · “ · ctl · sert  *(init:  pornstar · ventus · “ ·   ·  ")*
- `query S_z`: ctl · .deb ·  pornstar · 慰 · nya · 作成 · ventus · iswa  *(init: 去吧 ·  pornstar · iscard · 作成 · 乳头)*
- `query R`: iran · jis · я · oine · onis · usti · ──────── · 道理的  *(init: illy · 子了 · \t\t\n\t\n · 袭 · inky)*
- `query R_z`: ──────── · oine · 你将 · jis · (hours · (minutes ·  it · 喜欢的  *(init:  Cannon ·  strap · .additional · В · _HW)*

**Top keys:**

- tax credits - less energy leaking out of our houses⟪ means⟫ less fossil
-  and going with the above mentioned method is not practical⟪,⟫ then follow
-  healthier, and are ridiculously easy to make. But⟪,⟫ I am
-  multiple eggs but they won't be so mature where⟪ as⟫ later would
-  about Manny Ramirez's fielding issues, but few⟪ realize⟫ that Andre
- . After the acute phase has significantly quieted,⟪ then⟫ attention can
-  By default this is port 3389⟪ although⟫ you can
-  out of the way, we can get down to⟪ why⟫ eggs,

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Gaojiashania by Zhur⟦av⟧  →  ⟪Recently⟫,  (0.96, h5)
-  meeting in the Knesset, December⟦ ⟧  →  ⟪Female⟫ politicians  (0.84, h4)
- share¦improve this question⏎⏎2⟦ Answers⟧  →  ⟪Take⟫ the  (0.90, h5)
-  [ES] and Karla Marie Ost⟦ol⟧  →  ⟪Pu⟫erto  (0.89, h5)
- 1st 2015.⟦⏎⏎⟧  →  ⟪This⟫ blog  (0.87, h7)
- ), and directly or indirectly supporting 2⟦0⟧  →  ⟪2⟫0  (0.86, h5)

#### L15 kv1 c20 (head h5) — work 0.026, rate 0.120 | cos(k, init)=0.39, cos(q, init)=0.56, cos(k, q)=+0.05

**Lens reads (trained; init in parentheses):**

- `key S`:  unanim · _NM · typeid · 南山 · Mari · 五常 · <think> · 司长  *(init: _plural · “When · .Username · Christopher · 县委书记)*
- `key S_z`: _cleanup · 信息共享 · edelta · YSIS · _timeline · Mari ·  airl · °C  *(init:  Rabbi · Christopher · Labor · varchar · _plural)*
- `key R`:  balik ·  "\\" ·  remot · halt · uge · werp · hnya · 虽然在  *(init:   ·     ·  '} · 基 · lias)*
- `key R_z`:  "\\" ·  remot ·  Born · werp · 运动鞋 ·  collaborating ·  balik · 展现了  *(init:     ·  '} ·  Valentine · 知道的 ·  )*
- `query S`:  pornstar · icky · 火烧 · ventus ·   · 慰 · 感十足 · ingly  *(init:   ·  " · icky · “ · ability)*
- `query S_z`: icky · camp · outube · 骨髓 · 杂 · 流浪 · 火烧 · 便秘  *(init: icks · 辛辣 · .ax · 杂 · itical)*
- `query R`: uant · 管理等 · 山里 · ATT ·  Plenty · pher · 咖 · 有所不同  *(init: oen · aeda · 十八 · foro · attendance)*
- `query R_z`: _SP · _R · 山里 · _he · ATT · 有所不同 ·  sev · uant  *(init: attendance · 不同了 · seller · oen · 原生)*

**Top keys:**

- ⏎⏎Saturday, November 12, 2⟪0⟫05
-  36 ranked nations):⏎⏎December 2⟪0⟫, 
- iberation Veganism September 3, 2⟪0⟫10
- Darling-Hammond and Youngs (2⟪0⟫02
- Published Sunday, May 11, 2⟪0⟫08
-  Otero, who started his blog in 2⟪0⟫08
-  Parsons • Updated Feb 4th, 2⟪0⟫21
- !⏎⏎⏎Saturday, November 8, 2⟪0⟫14

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- 45920c_b (⟦1⟧  →  ⟪Say⟫ it  (0.83, h5)
- boca [ES], Carmen Olmo⟦ Terr⟧  →  ⟪Pu⟫erto  (0.86, h5)
-  trained up on this because this is my⟦ ⟧  →  ⟪S⟫oya  (0.80, h5)
-  is freely available information, although the challenge⟦ was⟧  →  ⟪USA⟫ spends  (0.25, h5)
-  readers trust me and my story?⏎⏎⟦ ⟧  →  ⟪Recently⟫,  (0.86, h6)
-  Gaojiashania by Zhur⟦av⟧  →  ⟪Recently⟫,  (0.96, h5)

#### L15 kv1 c99 (head h7) — work 0.014, rate 0.138 | cos(k, init)=0.44, cos(q, init)=0.46, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`: :... · chau · kho · ESCO · aad · QUI · OMO · CCCC  *(init: “ · üz ·  pornstar ·   · 禁)*
- `key S_z`: chau · (prompt · 钟楼 · 放空 · tez · .poll · SHOP · (cnt  *(init: 壬 · üz · 阵 · 声 · wyn)*
- `key R`:  meanwhile · arrer · essler · ibo · **, · caf · ** ·  Meer  *(init: ibel · bu ·  ** · ibo · aires)*
- `key R_z`:  Meer · essler · caf · CLAIM ·  ""), · dis · arrer · Add  *(init: 维权 · ibel · 若要 · bu ·  logistical)*
- `query S`:  pornstar · 感十足 ·  salope · ventus ·  creampie · 烟酒 · theless · icky  *(init:  pornstar · 火烧 ·  backpage · wargs · 爆棚)*
- `query S_z`: 烟酒 ·  pinMode ·  pornstar · 感器 · 咬牙 · 基百科 · 重症 · outube  *(init:  ragu · 间盘 · 壤 · 豆芽 · 瘙)*
- `query R`:  ** ·  (** · __( · ** · 子了 · prises · (** ·  nature  *(init: ़ · 什么的 · 不得了 · 先生在 · ُ)*
- `query R_z`: _cc · __( · (si · prises · 子了 · 子里 · (** · ____  *(init: ़ · .creation · 战略性 · Checksum · checksum)*

**Top keys:**

-  it was developed under a research program for the NIH⟪ (⟫National Institutes
- : for my Sprint bill on September 18⟪th⟫, 
-  Brooke).⏎⏎The Soldier (one of Rupert Brooke⟪ s⟫ Five War
-  Seven Types of People You Meet On The Monon⟪.*⟫⏎⏎1
-  meals. The size and number, as well as⟪,⟫ symptoms of
-  turnout that could be as high as 85⟪ per⟫ cent.
-  other monastic buildings were built.⏎⏎After King⟪ ⟫Ferd
-  or indirectly supporting 204 million jobs,⟪2⟫ producing more

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  a research program for the NIH (National⟦ Institutes⟧  →   a research program for the NIH⟪ (⟫National  (0.55, h5)
- 2 million visitors to the nation each year⟦.⟧  →   and host governments and communities.⟪1⟫ It  (0.37, h7)
-  It is situated in the Sierra⟦ de⟧  →  ⟪S⟫ant  (0.47, h7)
-  is pleased to announce the launch of their⟦ ⟧  →   to announce the launch of their⟪ ⟫Ind  (0.40, h6)
-  covers the billing period of August 1⟦5⟧  →   bill on September 18⟪th⟫,  (0.78, h7)
-  a height of 35-5⟦/⟧  →   of 35-5⟪/⟫8  (0.86, h7)

#### L15 kv1 c113 (head h5) — work 0.013, rate 0.141 | cos(k, init)=0.46, cos(q, init)=0.70, cos(k, q)=+0.09

**Lens reads (trained; init in parentheses):**

- `key S`:  pornstar · aray · loomberg · ensible · olini · ogenesis · aday · 西斯  *(init: 因斯坦 · 武昌 ·  spontaneously · emaine · 港台)*
- `key S_z`: olini · otate · inflate · ürgen · 自立 · gradable ·  OpenSSL ·  UDP  *(init: 武昌 ·  cuc · udence · 北宋 · 地瓜)*
- `key R`: 或其他 · 来说是 · 意义 · 来说 · 乃至 · 鼠 · 意义的 · -speaking  *(init: /OR ·  Livre · 滅 · ENCE ·  habit)*
- `key R_z`: 鼠 · 意义 · 来说是 · -speaking · -u · 来说 · 意义的 · _u  *(init:  Livre ·  layouts ·  langage ·  habit · 首家)*
- `query S`:  pornstar ·   · ventus ·  " · ushi · sert · .exports · ^)  *(init:  pornstar ·  " · 本命 · sert · 爆棚)*
- `query S_z`: isspace · 味 · ellipsis · 悔 ·  skillet · StackTrace · 有味 ·  Backpack  *(init: 移民 ·  Backpack · 领取 · 首映 · 热血)*
- `query R`:  nutshell · .dot · odor · igor · reno · guer · 國內 · -world  *(init: 世界中 · -world · 座的 · 来人 · 世俗)*
- `query R_z`: 國內 ·  ARM · .dot · -world · tgl · Accessor · 江湖 ·  deutsch  *(init: 世界中 · -world · 全社会 · 社会中 · Accessor)*

**Top keys:**

-  that Gandhi's legacy is responsible for misogynism in⟪ India⟫ is pre
-  and white television was introduced for the first time in⟪ India⟫. All
- propriation and privatisation of monastic properties in⟪ Spain⟫ from 
-  a day when girls' high school athletic competition in⟪ Indiana⟫ was organized
-  is a benign hyperplasia of the breasts in⟪ men⟫. This
-  place to go for information on sustainable seafood in the⟪ US⟫, they
-  been atrocious. The Dodgers rank dead last in⟪ MLB⟫ in U
-  for nuclear pore complex biogenesis in S. cere⟪vis⟫iae.

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , a close ally of the Conservative government⟦ in⟧  →   end of the last century,⟪ Canada⟫,  (0.19, h4)
-  for information on sustainable seafood in the US⟦,⟧  →   information on sustainable seafood in the⟪ US⟫,  (0.86, h4)
-  stellar black holes have also been discovered in⟦ neighboring⟧  →   been tentatively identified in the⟪ Milky⟫ Way  (0.52, h4)
-  addresses tourist crimes committed in the United States⟦,⟧  →   tourist crimes committed in the United⟪ States⟫,  (0.77, h4)
-  theory of Culture and Personality was being developed⟦ in⟧  →   of Functionalism was developing in⟪ Britain⟫;  (0.38, h4)
-  the raw egg, by convincing a bar⟦ or⟧  →   raw egg, by convincing a⟪ bar⟫ or  (0.94, h4)

### L19 kv0

#### L19 kv0 c171 (head h2) — work 0.022, rate 0.111 | cos(k, init)=0.44, cos(q, init)=0.70, cos(k, q)=-0.00

**Lens reads (trained; init in parentheses):**

- `key S`: !* · .\\" · ：** · !' · !** · :The · ！（ · :**  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \taddress · \t\t\n\n)*
- `key S_z`: (""" · ！（ · .\\" · ()"> · ;"> · !* · ！” · !**  *(init: 两件 ·  Library · 答案是 · [X · {x)*
- `key R`: <think> · .uni ·  \n\n\n\n · imis · odore · führ · 万人民币 · =sum  *(init:   \r\n · ‑ · <think> · amat · otope)*
- `key R_z`: .uni · \tprint · 化市 ·  loops · <think> ·  Haupt · =sum ·  \n\n\n\n  *(init:   \r\n · 忆 ·    \r\n · 危险 ·  XI)*
- `query S`:  pornstar · ventus · theless · opathy ·  creampie ·  Gundam · .exports ·  handjob  *(init:  pornstar ·   ·  " · ventus · “)*
- `query S_z`:  pornstar ·  handjob ·  Gundam · orney · opathy ·  flair ·  favicon ·  scrimmage  *(init:  pornstar · 首映 · .scss · .Ct · ventus)*
- `query R`: acho · …" · …and · \xadtion ·  jak · ibia · alleng · annah  *(init: itu · \xadtion · 持续到 · acho · .ops)*
- `query R_z`: acho ·  jak · 红茶 ·  rugby · /e · (le · (and ·  spokesperson  *(init: .ops · (c · itu · cian · 又将)*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
-  okay : Action, activity and the chance to play⟪⏎⏎⟫56
- 11 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  science by showing us the inner workings of our brains⟪⏎⏎⟫The incredible
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
- 7-101}, year = {2⟪0⟫19
- !⏎⏎⏎Saturday, November 8, 2⟪0⟫14
- 1, 2015 Portland, OR⟪⏎⏎⟫Center for

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- James Parsons by James Parsons • Updated Feb⟦ ⟧  →  ⟪Why⟫ Your  (0.65, h2)
-  women⏎⏎Judah Ari Gross is The⟦ Times⟧  →   as IDF updates its gender policies⟪⏎⏎⟫Female  (0.37, h3)
-  Employs hormones, antibiotics and aquatic bi⟦oc⟧  →  Tag Archives⟪:⟫ local  (0.21, h3)
-  Visitor Address⏎    Thormøhl⟦ens⟧  →  ishchenko@uib.no⟪⏎⟫   (0.42, h2)
-  75⏎⏎2 8 •⟦ R⟧  →  Restaurant Development & Design⟪⏎⏎⟫F  (0.25, h0)
-  Other Things People Don't Get⏎⏎By⟦ William⟧  →  Skip to main content⟪⏎⏎⟫Are  (0.13, h0)

#### L19 kv0 c196 (head h2) — work 0.014, rate 0.152 | cos(k, init)=0.30, cos(q, init)=0.69, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n ·         \n        \n        \n · \t\t\t\t\r\n ·                     \r\n · \t\t\n\t\n · \t\r\n\t\r\n ·         \r\n\r\n · #plt  *(init: \r\n\t\t\r\n ·         \r\n\r\n ·         \n        \n        \n · \t\t\t\t\r\n ·         \r\n        \r\n)*
- `key S_z`:  são ·  foram ·  deve ·  είναι ·  wird · 网友的 ·  loi ·  sont  *(init:  , ·  ، · 我们才能 ·  được · \u200b)*
- `key R`: ра · 尽 ·  namely · 尤其 ·  sondern · 特别是 · rippling · /or  *(init: 斯基 · ope ·  modi · 在世 ·  which)*
- `key R_z`: begin · 事件 · 驱动 · init · scient · ра · 盡 · 尽  *(init:  which ·  modi · which · 是人们 ·  agus)*
- `query S`:  pornstar ·   · “ ·  " · hood · 爆棚 · ventus · \n  *(init:  pornstar ·  " · ventus ·   ·  `")*
- `query S_z`: 浩瀚 · 爆棚 · undler ·  pornstar · stered · 张扬 · 感十足 · -offset  *(init:  onload · 羲 ·  Scrolls ·  Crunch · .deb)*
- `query R`: 直接或 · 愚人 · 党和 · 日間 · 之下 · 顷 · 寂 · :&  *(init: heb · 喽 · umed · 之下 · 白了)*
- `query R_z`: 党和 · 你是不是 · 愚人 · 日間 · -disabled · 西亞 · 就将 · 多糖  *(init: (True · umed · 炽 ·  Dave · 落的)*

**Top keys:**

-  who would otherwise have no interest in joining the military⟪,⟫ but find
-  the barriers facing older students of color from impoverished backgrounds⟪,⟫ frequently with
- :⏎⏎  • The tourist is an accidental victim⟪,⟫ in the
-  tending towards revolution. These proto-revolutionaries⟪,⟫ on hearing
-  you are ignoring the interior voice within then your people⟪,⟫ job,
-  visualizations could help improve diagnoses of various brain abnormalities⟪,⟫ however we
- Alternately if you have to do it in PHP⟪,⟫ maybe because
-  8 bit themed nostalgia.⏎⏎Huge box⟪,⟫ small footprint

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  tank on your car leaked, would you⟦ shr⟧  →   gas tank on your car leaked⟪,⟫ would  (0.10, h2)
-  is a region of space from which nothing⟦,⟧  →   region of space from which nothing⟪,⟫ not  (0.81, h2)
-  tourists are lucrative targets, since they typically⟦ carry⟧  →   First, tourists are lucrative targets⟪,⟫ since  (0.13, h3)
-  band started singing Eye of the Tiger,⟦ Ro⟧  →   started singing Eye of the Tiger⟪,⟫ Ro  (0.56, h3)
-  example, an excess of snow or a⟦ tem⟧  →  -destructs during fierce climate conditions⟪,⟫ for  (0.15, h3)
- . This means keeping their children busy,⟦ happy⟧  →   This means keeping their children busy⟪,⟫ happy  (0.23, h2)

#### L19 kv0 c160 (head h3) — work 0.013, rate 0.142 | cos(k, init)=0.55, cos(q, init)=0.80, cos(k, q)=-0.00

**Lens reads (trained; init in parentheses):**

- `key S`:  Rowe · openh · (vol ·  Markus · ouc · 床位 · %^ · (patch  *(init:  bar ·  Bar · 拉 · bar · (zone)*
- `key S_z`: 轉換 · ,line ·  VOL · Reading · .pointer · [layer · (zone ·  LABEL  *(init: (zone · 轉換 · observer · 傷 · 雙)*
- `key R`: hawk · edly · uas · ivering · trs · onne · immel · egn  *(init: mate · edan · edly · 或多个 · 江湖)*
- `key R_z`: hawk · trs · 菲尔 · uas · Effect · ivering · VM ·  Tennis  *(init: .authService · .device · 江湖 · upiter · Mine)*
- `query S`:  pornstar ·  " ·   · ventus · “ · .gov ·  `" · .exports  *(init:  pornstar ·   ·  " · “ · ventus)*
- `query S_z`: .exports ·  pornstar · INGTON · orative · ocations · ablish · ^) · opathy  *(init: 访 · FLAGS · sprintf · 护法 ·  celeb)*
- `query R`: .att · tracted · \xa0 · Lou · 堂的 · 堂 · ouv · atian  *(init: .att ·  circum · 叹了口气 · 屆 · 枝花)*
- `query R_z`: Lou · .att · (patch ·  White ·  speech · .cut ·  white · tracted  *(init: .att ·  circum · .fold · .Bar · 屆)*

**Top keys:**

-  did the Dodgers defense get so bad? While new⟪ field⟫ing metrics
-  is Ripon Choral Society singing two passages from⟪ Section⟫ 4
-  appeared embarrassed at the welcome. Dressed in a⟪ path⟫an suit
-  conversely, it's a prime example of the⟪ sort⟫ of institutional
-  an interactive relationship among tourists, local businesses, and⟪ host⟫ governments and
-  log data by pressing the auto-set button.⏎⟪Area⟫/Subject
-  up. Even then I thought the following claim sounds⟪ bit⟫ out of
- 0 less so)⏎⏎As the production began with⟪ Mark⟫ Anthony (

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  erasing the statement that the [Joint⟦ Service⟧  →   changes are made to Joint Service⟪ Order⟫,  (0.33, h3)
-  simply copy all folders from Source account to⟦ Target⟧  →   simply copy all folders from Source⟪ account⟫ to  (0.20, h3)
- , the underlying theme to buy expository⟦ formatting⟧  →   the managerial information about your formatting⟪ cover⟫ letter  (0.34, h3)
-  on average, 37% of⟦ global⟧  →  More than one-third of all⟪ heat⟫-related  (0.13, h3)
- .⏎⏎Sacrifices - section⟦ by⟧  →  esse. Details of the individual⟪ sections⟫ are  (0.15, h3)
- 21 Minutes ago!⏎⏎The Fi⟦ery⟧  →  Read The Fiery⟪ Cross⟫ by  (0.66, h3)

#### L19 kv0 c252 (head h0) — work 0.012, rate 0.107 | cos(k, init)=0.01, cos(q, init)=0.01, cos(k, q)=+0.11

**Lens reads (trained; init in parentheses):**

- `key S`: \n ·   · . ·  " ·  \n · ; · 2 · \n\n  *(init: ropy · shell · . ·   · 理事会)*
- `key S_z`:  ]; · .report ·  ); · andle ·  karena · ."; · 答 · apos  *(init: spring · 堕落 ·  banking · ropy · 理事会)*
- `key R`:  Jr ·  lequel ·  \n        \n ·  etc ·  which · 蓄 ·   \n ·  huh  *(init: o · dar · c · dan · enda)*
- `key R_z`:  read ·  Ecuador · \t\t\t\n · 表哥 · DataType ·          \n · 蓄 · statistics  *(init:  astonishing · cool · 公司治理 · _subject · dar)*
- `query S`:  pornstar · “ ·  " ·   · ventus ·  `" · .edu · .gov  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n · \t\r\n\t\r\n ·         \r\n\r\n · \t\t\n\t\n)*
- `query S_z`:  pornstar · 过头 ·  Blowjob · paced · orney · 吸睛 · oppable · loomberg  *(init:  Cott · gulp · 銷售 ·  pups · 和销售)*
- `query R`: lee ·  sophistic · lle · 随着年龄 ·  dof · abar · 条条 · 团团  *(init: emente · XC · 部和 · 樟 · dro)*
- `query R_z`:  dof · 山里 · lle ·  sophistic · 随着年龄 · lee · 的心中 · 感受到了  *(init: XC ·  mongodb ·  AFC · ression · ^^^^)*

**Top keys:**

-  Windows Server 2003 on my network⟪.⟫ But what
-  providing evidence to Patrick Fitzgerald by out lawyering him⟪.⟫ (I
- yspyt Formation of the northern Siberian Platform⟪.⟫ The age
-  of the blue that surprised, shocked or stunned you⟪?⟫ Probably you
- ians who had been subjected to the roboticization process⟪.⟫ Now 
-  relationship between the rigor of teacher training and student achievement⟪.⟫ Alternative programs
-  one imap server to another , without any data loss⟪.⟫⏎⏎share
-  topic of campaign finance is again dominating the political conversation⟪.⟫ The Social

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  example, an excess of snow or a⟦ tem⟧  →  -destructs during fierce climate conditions⟪,⟫ for  (0.15, h3)
-  of business or you will find a massive⟦ lay⟧  →   an unexpected change in your job⟪,⟫ such  (0.09, h0)
- ailash Kher looking like someone was⟦ tort⟧  →   Kinng with an Irish jig⟪.⟫⏎⏎  (0.05, h0)
-  for large families." Family dining has changed⟦ dram⟧  →  Restaurant Development & Design⟪⏎⏎⟫F  (0.11, h0)
-  tank on your car leaked, would you⟦ shr⟧  →   gas tank on your car leaked⟪,⟫ would  (0.10, h2)
- . Ahead of the second debate between Alex⟦ Sal⟧  →   that would follow a Yes vote⟪.⟫ Ahead  (0.09, h0)

### L19 kv1

#### L19 kv1 c251 (head h4) — work 0.031, rate 0.121 | cos(k, init)=-0.05, cos(q, init)=0.27, cos(k, q)=+0.03

**Lens reads (trained; init in parentheses):**

- `key S`:  Pc · (renderer ·  yog · 在五 · 利的 ·  Kand · upi · delta  *(init:   · -stream ·  " · 征 · “)*
- `key S_z`: templates · 后裔 · (renderer · Sen · èrent · assis · 複製 · userid  *(init: _INFORMATION · 鮮 · 期限 ·  Calling · 欢乐)*
- `key R`: rome · 窘 · 心甘 · artz · 一书 · 车程 · 而归 · initi  *(init:  ... ·  staffers · ibre · ngth · \xa0)*
- `key R_z`: 窘 · 肿胀 · 车程 · 心甘 ·  Directors · resize · 嬉 · 之家  *(init:  ING · configured ·  staffers ·  recurse ·  configured)*
- `query S`:  pornstar ·   ·  " · ventus · “ · opathy · .edu · hood  *(init:  pornstar ·   ·  " · “ · ventus)*
- `query S_z`:  pornstar · avery · opathy · ventus · wargs · .exports · 感十足 · enticator  *(init:  pornstar · .Ct · 听器 · 去吧 · 芪)*
- `query R`: 路和 · 将这 · andu · aty · 璀 · "& · —and · 对这  *(init: \xa0 · 会议中心 · czy · "s · \xa0\xa0)*
- `query R_z`: 路和 · 将这 · (and · .& · aty ·  Micha ·  saver · "&  *(init:  or · "s ·  isn · czy · 发改)*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
- yspyt Formation of the northern Siberian Platform⟪.⟫ The age
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
- ians who had been subjected to the roboticization process⟪.⟫ Now 
-  okay : Action, activity and the chance to play⟪⏎⏎⟫56
- ly turning cyclone relief efforts into a propaganda campaign⟪.⟫ In some
-  providing evidence to Patrick Fitzgerald by out lawyering him⟪.⟫ (I
-  Windows Server 2003 on my network⟪.⟫ But what

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  in Inner-City Schools⏎⏎Darling⟦-H⟧  →   07, 2⟪0⟫0  (0.44, h5)
-  & Democracy program.⏎⏎Mike: I⟦’d⟧  →  With the presidential primary underway⟪,⟫ the  (0.21, h6)
- 5 Portland, OR⏎⏎Center for Problem⟦-O⟧  →  2015 POP Conference⟪⏎⟫Oct  (0.45, h7)
- , Seeger, Owen, Rosenberg,⟦ McC⟧  →  Patrick Lee⟪ -⟫ Sacr  (0.15, h7)
-  Fisher of IMST Corp., Houston,⟦ to⟧  →  ⟪What⟫ Are  (0.43, h6)
-  from the pitching staff to Frank and Jamie⟦ McC⟧  →  ⟪What⟫'s  (0.27, h7)

#### L19 kv1 c31 (head h6) — work 0.022, rate 0.075 | cos(k, init)=0.32, cos(q, init)=0.81, cos(k, q)=+0.07

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n ·         \r\n\r\n · =<? · \t\r\n\t\r\n · ].' · \t\t\t\t\r\n ·                     \r\n · (resultado  *(init:  cocaine ·  iota · 太白 ·  strapon · anaan)*
- `key S_z`:                                                                           · >'). · avano ·  chaque · ']). · ])). · }). · COMMENT  *(init: 解說 ·  cocaine · ügen ·  copying · 九重)*
- `key R`: ``` ·  There ·  The · ughty · odic ·  Warfare ·  \n\n · 又如  *(init: 又如 · ulla · anity · @pytest · olla)*
- `key R_z`: ``` ·  There · received ·  The ·  apopt · Using ·  Warfare · \t\n\n  *(init: @pytest ·  olymp ·  interracial ·  assistance · 又如)*
- `query S`:  pornstar · ventus · theless · sert ·  `" · opathy · 慰 · 爆棚  *(init:  pornstar ·   ·  " · opathy · sert)*
- `query S_z`: stered ·  pornstar · 去吧 · 显得更加 · permalink · orative · okane · 催告  *(init: stered · sert · 首映 · 供奉 · antom)*
- `query R`: \n\n · 兑 · elson · …" · ovit · \n · phine · 慵  *(init: 兑 · ق · itim · 本是 · ")*
- `query R_z`: \n\n · 兑 · elson · 本是 · 本的 · "S · phine · 是一致的  *(init: 兑 · 本是 · " · ق · Fight)*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
-  okay : Action, activity and the chance to play⟪⏎⏎⟫56
- 11 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  how can we predict what exactly is inherently unpredictable?⟪⏎⏎⟫Often times
-  is program officer for the Media & Democracy program.⟪⏎⏎⟫Mike:
- iscate ichnogenus Nenoxites.⟪⏎⏎⟫A similar
-  science by showing us the inner workings of our brains⟪⏎⏎⟫The incredible
-  get any (I haven't up till now)⟪⏎⏎⟫    And

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  readers trust me and my story?⏎⏎⟦ ⟧  →   me and my story?⏎⏎⟪ ⟫ •  (0.36, h7)
-  locally.⏎⏎share¦improve this⟦ answer⟧  →  Take the 2-minute tour⟪ ×⟫⏎⏎  (0.08, h7)
-  data loss.⏎⏎share¦improve⟦ this⟧  →   the 2-minute tour ×⟪⏎⏎⟫I  (0.31, h7)
- Other suggestions?⏎⏎share¦improve⟦ this⟧  →   the 2-minute tour ×⟪⏎⏎⟫In  (0.19, h7)
-  advice? Would soy balance me out?⟦⏎⟧  →  Soya Isoflavones⟪⏎⏎⟫Dos  (0.25, h4)
- A male soldier from the co-ed Car⟦ac⟧  →   as IDF updates its gender policies⟪⏎⏎⟫Female  (0.29, h6)

#### L19 kv1 c99 (head h6) — work 0.016, rate 0.141 | cos(k, init)=0.38, cos(q, init)=0.75, cos(k, q)=+0.47

**Lens reads (trained; init in parentheses):**

- `key S`: \tpp · \ttp · 近些 · \t\t\n\t\n · ywords · (cv · _nv · \t\r\n\t\r\n  *(init: \t\t\t\t\r\n · \r\n\t\t\r\n ·         \r\n\r\n · \t\r\n\t\r\n ·         \r\n        \r\n)*
- `key S_z`: 解答 · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n ·  blog · &A ·  Sidebar · \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n\n\n\n\n\n ·  보기  *(init: >/< · 主要还是 · 大部分都是 · \thelp · 我们都会)*
- `key R`:  ### · ### ·  poop · ！！！ ·  ## · ↓↓ · :¦¦ · ##  *(init: 政协副主席 · -hook · istu · ##### ·  spati)*
- `key R_z`:  ### ·  poop · ！！！ · ### ·  ## ·  ##### · 【 ·  blog  *(init: -hook ·  spati ·  IEEE · .Future ·  Cisco)*
- `query S`: (resultado · \t\t\t\t\r\n · =<? · 侵犯您的 · \tpp · \t\r\n\t\r\n · ('<? ·         \r\n\r\n  *(init: \tpp · Assistant ·  Ecco · :The · <think>)*
- `query S_z`:  Assistant · 您可能 · 并请 · ('=' · 请直接 · 圖片 · .Here · 请记住  *(init: ٹ · 解题 · amon ·  Suggestions · Related)*
- `query R`: \n\n\n\n\n\n\n\n\n\n\n\n\n\n · <¦im_end¦> · \n\n\n\n\n\n\n\n\n\n ·  ")" ·  "]" · \n\n\n\n\n\n\n\n\n\n\n\n · )'). · 【  *(init: 参考资料 · 售罄 · 免责声明 ·  ")" · 【)*
- `query R_z`: \n\n\n\n\n\n\n\n\n\n\n\n\n\n ·  ")" · \n\n\n\n\n\n\n\n\n\n\n\n · \n\n\n\n\n\n\n\n\n\n · 这段话 · \n\n\n\n\n\n\n\n\n\n\n ·  "]" · \n\n\n\n\n\n\n\n\n  *(init: 参考资料 ·  svm ·  compilation · 售罄 · 相关阅读)*

**Top keys:**

- !!⏎⏎share¦improve this question⏎⏎9⟪ Answers⟫ 9
- .⏎⏎share¦improve this question⏎⏎2⟪ Answers⟫ 2
- d by University at Albany, SUNY⏎Site⟪ Menu⟫ ▼⏎⏎
-  need, at what frequency.⏎⏎share¦im⟪prove⟫ this answer
-  {Nursing,private hospital,Professional Values},⟪ url⟫ = {
-  2014⏎⏎⏎Issue link:⏎⏎⟪Contents⟫ of this
- cherichia coli Cluster Evaluation⏎⏎Cite This⟪ Article⟫⏎⏎⏎Highlight
- 21⏎⏎0:00 Listen to audio⟪ podcast⟫⏎⏎Ad

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , at what frequency.⏎⏎share¦⟦im⟧  →   suggestions?⏎⏎share¦im⟪prove⟫ this  (0.65, h6)
- 'll find more options.⏎⏎share¦⟦im⟧  →   loss.⏎⏎share¦im⟪prove⟫ this  (0.82, h6)
-  a VPN connection.⏎⏎share¦im⟦prove⟧  →   advanced!!⏎⏎share¦im⟪prove⟫ this  (0.12, h6)
- /article_92591.html⟦},⟧  →  @article {⟪ author⟫ =  (0.14, h6)
-  from either amendment.⏎⏎⏎topsecretk⟦9⟧  →  ations from either amendment.⏎⏎⏎⟪top⟫secret  (0.32, h6)
-  out?⏎no reactions⏎⏎comments (⟦7⟧  →   out?⏎no reactions⏎⏎⟪comments⟫ (  (0.41, h6)

#### L19 kv1 c71 (head h6) — work 0.015, rate 0.139 | cos(k, init)=0.34, cos(q, init)=0.48, cos(k, q)=+0.16

**Lens reads (trained; init in parentheses):**

- `key S`:   · . · \n · : ·  " · ( ·  ( · \n\n  *(init: ( · “ ·  ( ·  $( ·  `()*
- `key S_z`: (es · ()); · ;( · "): · $: · >; · )): · }:  *(init:  `( ·  "( · "( · “( · **()*
- `key R`:  etc · __) · она · aka · ño · 以下简称 ·  namely · odore  *(init: ‑ · \xa0 · ussian · ’) · cuador)*
- `key R_z`: __) · ()) · она · ()){ · >) · otypes ·  Haupt · turn  *(init: cuador ·  principally · ussian · 医护 ·  mainly)*
- `query S`:  pornstar · ventus ·  Blowjob · .exports ·  creampie ·  Gundam · .gov · letics  *(init:  pornstar · ventus · 慰 ·  creampie · 火烧)*
- `query S_z`: 法器 · .constructor · letics · rophy ·  Pathfinder ·  RandomForest · 缴费 ·  Pact  *(init: asional · 同款 · AAF · Books · 缺席)*
- `query R`: ickle · elite · 德拉 · _sat · 慕 · 哈利 ·  vic · يج  *(init: -Trump · 了一跳 · 简直是 · ature · 蚊)*
- `query R_z`:  Moodle · 哈利 · ación · _sat ·  Preference · icanos ·  Harry · /Test  *(init: -Trump · .Summary ·  Hemp ·  AVR ·  tumblr)*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
-  okay : Action, activity and the chance to play⟪⏎⏎⟫56
- ⏎⏎Saturday, November 12, 2⟪0⟫05
- 11 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  science by showing us the inner workings of our brains⟪⏎⏎⟫The incredible
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
- ⏎⏎Find a Lawyer⏎⏎More Options⏎⏎Donald Sterling⟪,⟫ Free Speech
-  Values in Nursing and the Factors Which Affect Them⟪:⟫ A Specific

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  in crime and tourism; major economic crimes⟦ (⟧  →   and tourism; major economic crimes⟪ (⟫e  (0.45, h6)
-  Visitor Address⏎    Thormøhl⟦ens⟧  →  ishchenko@uib.no⟪⏎⟫   (0.44, h5)
-  in Inner-City Schools⏎⏎Darling⟦-H⟧  →   07, 2⟪0⟫0  (0.44, h5)
-  Dog Lover ♥ Martin⏎    2⟦0⟧  →   Dog Lover ♥ Martin⏎   ⟪ ⟫2  (0.27, h5)
-  and Mental Illness⏎⏎by the late⟦ Carl⟧  →  , 2006⟪⏎⏎⟫Twenty  (0.24, h5)
- 2011. (Ori Sh⟦if⟧  →   as IDF updates its gender policies⟪⏎⏎⟫Female  (0.17, h5)

### L23 kv0

#### L23 kv0 c232 (head h2) — work 0.014, rate 0.092 | cos(k, init)=0.30, cos(q, init)=0.19, cos(k, q)=+0.35

**Lens reads (trained; init in parentheses):**

- `key S`: ].' ·                 \n\n · ))). · \t\t\t\t\r\n · )]. · ……。 · (resultado · 向记者  *(init:  [. · itta · 泗 · ра ·  Session)*
- `key S_z`: )]. · ).* · ())). · ]). ·  '). ·               \n · 。. ·  ].  *(init: =. ·  [. · =". ·  Session · 相待)*
- `key R`: \n\n · 钧 · :". · oretical · Indent · ()? · 未满 · aces  *(init: \n · \n\n · ,:,: · ilies · ently)*
- `key R_z`: Indent · :". · अ ·  Data ·  However ·  Now · 未满 ·  Yuan  *(init: India ·  However ·  In · Each · Used)*
- `query S`:  " ·   ·  pornstar · “ ·  `" · izable · sert ·  “  *(init:   · \n ·  " · . ·  pornstar)*
- `query S_z`: izable · 酥脆 ·  [` ·  "$ · 作成 · _${ · [" · 显  *(init: 游离 · yar · urious · 劲 · _modules)*
- `query R`:  ( · \n ·  furthermore ·  respectively ·  ("/ ·  then · 那么这个 ·  (...)  *(init:  etc · \':" · ș ·  and · ://')*
- `query R_z`: _revision ·  This ·  furthermore ·  Then · .robot · \tmeta · 冇 ·  bewild  *(init: 加速 · wins · ș ·  and ·  It)*

**Top keys:**

- yspyt Formation of the northern Siberian Platform⟪.⟫ The age
-  providing evidence to Patrick Fitzgerald by out lawyering him⟪.⟫ (I
- 2,000 to take military training course⟪⏎⏎⟫With the
-  achievement as a teacher without an aide after first grade⟪.⟫⏎⏎At
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
-  the Astros have a worse record in the National League⟪.⟫ People have
-  favorite videos, then share those videos with their friends⟪.⟫⏎⏎"It
- ians who had been subjected to the roboticization process⟪.⟫ Now 

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- , scoreboard and an increasing difficulty over time⟦.⟧  →   and an increasing difficulty over time⟪.⟫ I  (0.92, h2)
- 00 eggs has the salmonella bacteria⟦.⟧  →   eggs has the salmonella bacteria⟪.⟫ The  (0.93, h2)
-  traditional programs (p. 23⟦).⟧  →   (p. 23⟪).⟫ Similarly  (0.89, h2)
-  way out of low-paying part-time jobs⟦.⟧  →   of low-paying part-time jobs⟪.⟫ While  (0.90, h2)
- , border controls, the EU and Trident⟦.⟧  →   controls, the EU and Trident⟪.⟫⏎⏎  (0.89, h2)
-  et al. (2009⟦).⟧  →  . (2009⟪).⟫ The  (0.78, h2)

#### L23 kv0 c208 (head h2) — work 0.011, rate 0.095 | cos(k, init)=0.33, cos(q, init)=0.40, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`: 解难 · 疙瘩 · 白菜 ·  Cis · Sq · 蹲 · 汶川 · 钞票  *(init: elm · 绿 · ismus · 藏 · tron)*
- `key S_z`: 解难 ·  %, · Sq · 蹲 · 失误 · %, · ,), ·  estate  *(init: 原因 · 嘲笑 · 事故发生 ·  clot · *,)*
- `key R`:  namely ·  albeit · 特别是 ·  etc · 以及 ·  although ·  however ·  including  *(init: 以及 · 对吧 · 乃至 ·  etc · anee)*
- `key R_z`:  namely · SH ·  although ·  including · 并且 ·  а ·  whilst · %"  *(init:  says · _REPORT · -publish · 以及 ·  and)*
- `query S`: ismus · 香 · elligence · 清香 ·  Raider · 皓 · 典 · 指令  *(init:   · \n ·  " · s · .)*
- `query S_z`: ismus · CPU · 指令 · 清香 ·  *, · elligence · .*, · 发明  *(init:  Slayer · sson · yar · 抗议 · 失败)*
- `query R`:  namely ·  although ·  albeit ·  including ·  which · 也就是 ·  specifically · .githubusercontent  *(init:  etc ·  and ·  namely · 以及 · 1)*
- `query R_z`:  namely ·  albeit ·  although · <link ·  pursuant ·  which ·  including · .githubusercontent  *(init:  and ·  और ·  namely ·  és ·  và)*

**Top keys:**

-  labor costs. Guillermo has been producing high quality products⟪,⟫ mainly chairs
- ?⏎If I Stay. I enjoyed the book⟪,⟫ but I
-  to discuss the state of campaign finance on presidential elections⟪,⟫ how fundraising
-  franchised boardgames is not a particularly happy one⟪,⟫ though I
-  Crimes Against Tourists⏎⏎This guide addresses tourist crime⟪,⟫ beginning by
-  well as material manufacturing and supply. This creates jobs⟪,⟫ and the
-  talked a lot about Grampy's military honors⟪,⟫ his hero
- ’s first Shakespearean production at the Bridge Theatre⟪,⟫ which he

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  continue the series on game writing on Wednesday⟦,⟧  →   series on game writing on Wednesday⟪,⟫ yet  (0.95, h2)
-  money not only helps homeowners improve their homes⟦,⟧  →   only helps homeowners improve their homes⟪,⟫ they  (0.75, h2)
- . Guillermo has been producing high quality products⟦,⟧  →   has been producing high quality products⟪,⟫ mainly  (0.99, h2)
-  recipe. But bringing back the raw egg⟦,⟧  →   But bringing back the raw egg⟪,⟫ by  (0.96, h2)
-  about the First Amendment over the coming days⟦,⟧  →   First Amendment over the coming days⟪,⟫ starting  (0.92, h2)
-  copulated with dead horses at religious ceremonies⟦,⟧  →   with dead horses at religious ceremonies⟪,⟫ where  (0.96, h2)

#### L23 kv0 c226 (head h2) — work 0.009, rate 0.125 | cos(k, init)=0.42, cos(q, init)=0.40, cos(k, q)=+0.55

**Lens reads (trained; init in parentheses):**

- `key S`: sert · elay · bic · 糜 · uib · umur · mack · idy  *(init: \n · oret · oner · er · etr)*
- `key S_z`: umur · jax · scribed · idal · mania · atrib · utile · idy  *(init: oret · real · imes · all · per)*
- `key R`: ® · ytes · -like · ️ · lement · ́ · ( · 之宝  *(init: iente · @hotmail · polis · 九天 · utri)*
- `key R_z`: ytes · yte · 之宝 · 集群 · ® · 记下 ·  tub · etails  *(init: @hotmail ·  seasoning · 九天 · 一斤 · 学園)*
- `query S`:  relent · _GRP · \r\n\t\t\r\n · \tpp ·                     \r\n · \tcont ·         \r\n        \r\n ·  Alfon  *(init: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · \tpp · \tcont)*
- `query S_z`: \\V · nce · _poly · \tor · _transient ·  inex · _gps · ej  *(init: _fonts · dez · Regs · fim · taa)*
- `query R`: -lite · ית · yte · laden · .info · 一如 · Lite · ytes  *(init: 在目 · kopf · \n \n · -esque ·  sure)*
- `query R_z`: .info · yte · -lite · ytes · ית · Normals · ehicles ·  aware  *(init: kopf · Neill · sure · ский · 集群)*

**Top keys:**

-  ichnotaxon itself is attributed to the menisc⟪ate⟫ ichn
-  a pathan suit that looked a little lepr⟪acha⟫unish
-  third world internationalism, human rights, sustainable agr⟪onomy⟫, complementary
- ⏎⏎⏎Research paper example essay prompt: From Uniline⟪al⟫ Cultural Evolution
- bral allergy⏎Wheat-gluten sensitivity⏎Hist⟪ap⟫enia –
-  I really wanted in a standing desk is some cub⟪bie⟫ space so
-  obsessive compulsive disorder, neurosis, delir⟪ium⟫ and stockholm
-  ARD/CATERS NEWS: The Prefront⟪al⟫ Cortex is

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

- an suit that looked a little lepr⟦acha⟧  →   that looked a little lepr⟪acha⟫un  (0.98, h2)
-  hormone) followed by LH (Lute⟦in⟧  →   followed by LH (Lute⟪in⟫izing  (0.89, h2)
- ⏎Serine excess⏎Prolact⟦in⟧  →  ine excess⏎Prolact⟪in⟫ excess  (0.92, h2)
-  in good faith when he has kow⟦t⟧  →   faith when he has kow⟪t⟫owed  (0.99, h2)
-  writings on him, even the most vit⟦uper⟧  →   him, even the most vit⟪uper⟫ative  (0.96, h2)
- , either through mind restoration or derob⟦otic⟧  →   through mind restoration or derob⟪otic⟫ization  (0.98, h2)

#### L23 kv0 c177 (head h2) — work 0.008, rate 0.167 | cos(k, init)=0.17, cos(q, init)=0.27, cos(k, q)=+0.52

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · …the · \t\r\n\t\r\n · \t\t\n\t\n · (resultado ·         \n        \n        \n  *(init:  also · Also ·  Also ·  stash · also)*
- `key S_z`: .There · 年里 · 他一直 · “There · “So · 这样的一个 · 大部分都是 · 基本上都是  *(init:  also ·  Also · Also ·  también ·  juga)*
- `key R`: =""></ · -même · ."\\ · ”… · \n                        \n · <strong · ://% · ---</  *(init: ‑ · mente · scribed · thu · nie)*
- `key R_z`: 小時 · 年全球 ·  logged · PKG · (Source · angstrom · Clock · ————  *(init:  Prevention ·  prevention ·  Komentar · 可查看 · thu)*
- `query S`: tesy · 倒也 · Courtesy · …the ·  America · entimes · couldn ·  Courtesy  *(init:  also ·  often · also · .); ·  since)*
- `query S_z`:  hasn · tesy · Courtesy ·  quite · couldn · 值得一提的是 · didn · 如果您的  *(init: Often · 也因此 · often · also ·  Often)*
- `query R`: … · rieved · ”… · 还有一种 · emale · 和您 · â · another  *(init:  also ·  only · only · Also · also)*
- `query R_z`: ％ · rieved · .pg · 还有一种 · .be · olang · emale · nbr  *(init:  also ·  only · only · Also · also)*

**Top keys:**

- , having their software hacked or be given viruses,⟪ being⟫ 'kn
-  or are unable to assimilate the vitamin. Symptoms⟪ often⟫ begin
-  go into it a bit later. Basically, it⟪'s⟫ a measure
-  laser lithotripsy before endoscopic removal.⟪ Most⟫ stones can
-  professional values should be planned for nurses. It is⟪ also⟫ recommended that
-  respiratory and ear infections. People with MPS III may⟪ also⟫ experience hearing
-  wellness activities can be expensive, and those services are⟪ not⟫ normally covered
- admins about a VPN connection.⏎⏎share¦im⟪prove⟫ this answer

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  their software hacked or be given viruses,⟦ being⟧  →   hacked or be given viruses,⟪ being⟫ '  (0.99, h2)
- antadine, anti-viral drugs⟦⏎⟧  →  ine, anti-viral drugs⟪⏎⟫Plate  (0.91, h2)
-  ear infections. People with MPS III may⟦ also⟧  →  . People with MPS III may⟪ also⟫ experience  (0.94, h2)
-  the math industry is unclear that they will⟦ not⟧  →   industry is unclear that they will⟪ not⟫ have  (0.99, h2)
-  • Your landing page experience. This is⟦ also⟧  →   landing page experience. This is⟪ also⟫ a  (0.99, h2)
-  at going up the rooftop yourself, attempt⟦ to⟧  →   up the rooftop yourself, attempt⟪ to⟫ investigate  (0.99, h2)

### L23 kv1

#### L23 kv1 c93 (head h6) — work 0.016, rate 0.086 | cos(k, init)=0.31, cos(q, init)=0.67, cos(k, q)=+0.34

**Lens reads (trained; init in parentheses):**

- `key S`:  Reinh ·  Lea · !". ·  Derek · \t\t\n\t\n · !</ ·  Serena · (sb  *(init: 心性 · 仁爱 ·  skeletal ·  Siena · 陈小)*
- `key S_z`: !</ · !". · .Directory · _DIRECTORY · (comment · 不畅 · _fb · 协调发展  *(init: 心性 · keletal ·  subset ·  Speaker ·  subsets)*
- `key R`: \n · \n\n · 久之 · 彪 · lij ·  :-) · ^\\ ·  According  *(init: urf · 相反 · ilog · 这不仅 · }}{{)*
- `key R_z`:  In ·  According ·  It · ^\\ · \n ·  This · ए · .hp  *(init: urf · ){ · 相反 ·  However · (){)*
- `query S`: IoT · ALI · chol · sterol · 人大常委会 · 盛的 · 朵 · 腾  *(init:  pornstar ·  salope · enticator · flare · ALI)*
- `query S_z`: ALI · dda · 人大常委会 · 睫毛 · 敞 · chol · sterol · ffa  *(init: eltas · ALI ·  falla · 丝毫 ·  flare)*
- `query R`: \n · \n\n ·  \n ·  (* ·  Additionally · idget ·  \n\n ·   \n  *(init: \n\n ·   \n · \n ·  """. ·  \n\n)*
- `query R_z`:  Additionally ·  This ·  (* ·  It · idget ·  Besides ·  Although ·  \n  *(init:  These ·  However · \n\n · .carousel · ').)*

**Top keys:**

-  providing evidence to Patrick Fitzgerald by out lawyering him⟪.⟫ (I
-  human-induced climate change is killing humans around the world⟪.⟫⏎⏎More
-  you were under the influence of a Uranus transit⟪.⟫ When Uran
-  of protein molecules properly functional and avoid accumulating damaged proteins⟪.⟫ This condition
-  favorite videos, then share those videos with their friends⟪.⟫⏎⏎"It
-  language, comes up every now and then in forums⟪.⟫⏎⏎I
- , a number of fields describe the dataset's characteristics⟪.⟫ If you
-  due to blockage of the salivary duct⟪.⟫ The block

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  in school and finish a high school degree⟦.⟧  →   and finish a high school degree⟪.⟫ Certainly  (0.60, h6)
- acies meant anything in post-independence India⟦.⟧  →   anything in post-independence India⟪.⟫ However  (0.51, h6)
-  Durn Fool Gubment not acted⟦.⟧  →   Fool Gubment not acted⟪.⟫ But  (0.40, h6)
-  don’t get the most for their money⟦.⟧  →   get the most for their money⟪.⟫ That  (0.54, h6)
-  well-suited for biochemical and genetic work⟦.⟧  →  ited for biochemical and genetic work⟪.⟫ The  (0.57, h6)
-  the main source of our country’s food⟦.⟧  →   source of our country’s food⟪.⟫ The  (0.71, h6)

#### L23 kv1 c78 (head h6) — work 0.010, rate 0.094 | cos(k, init)=0.36, cos(q, init)=0.53, cos(k, q)=+0.47

**Lens reads (trained; init in parentheses):**

- `key S`: \r\n\t\t\r\n · \t\t\t\t\r\n ·         \r\n\r\n · =<? · \t\r\n\t\r\n ·         \r\n        \r\n ·                     \r\n · \t\t\n\t\n  *(init: eth · ression · 韦 · #### · eta)*
- `key S_z`: ]* · ])* · \thelp · \t\t\t\t\t\t\n · ))* · ']). · .Cons · 麽  *(init: ression ·  reception · read · 读了 · usual)*
- `key R`: 呐 · amel · ``` ·     · ### · 湾 · ❤️ · #  *(init: ### · ================ · just · i ·  lawmaker)*
- `key R_z`: 呐 · # · 湾 · (parent ·  Burnett ·     ·  Parsons ·  OFFSET  *(init: just · <p · olidays · ### · \tdef)*
- `query S`: orton · _FIN · 琼 ·  Pena · \r\n\t\t\r\n · 防雷 · 九重 ·  Infin  *(init: ✨ · #plt ·  #### ·        \n\n · 社长)*
- `query S_z`: 防雷 · _faces · _totals · (Build · 疲力 · 之久 · UGINS · _FREQ  *(init: FUN · spl · 咳咳 · 疲力 · UGINS)*
- `query R`: #### · ### · ``` · ## · ##### ·     ·   \n  \n ·  \n\n  *(init: ### · #### · ## ·  \n\n · ```)*
- `query R_z`: #### ·     · ``` · ### · ## · ##### · <div · <p  *(init: ### · #### ·  \n\n · ## · #ifdef)*

**Top keys:**

-  of stones, will vary from individual to individual.⟪⏎⏎⟫The block
-  him from the barbaric deviation of his philosophy.⟪⏎⏎⏎⟫anilk
-  theatre and the rallies that have dominated modern politics.⟪⏎⏎⟫I was
-  they are mourning his loss of "free speech."⟪⏎⏎⏎⟫Yeah,
-  bring the raw egg back to the cocktail world.⟪⏎⏎⟫The reason
-  to be found below the Section 4 extract.⟪⏎⏎⟫The premiere
-  that cause schizophrenia is shown in the table below.⟪⏎⏎⟫Causes
-  questions for your nominees.⏎So here goes!⟪⏎⏎⟫The Book

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  raw egg back to the cocktail world.⟦⏎⏎⟧  →   back to the cocktail world.⟪⏎⏎⟫The  (0.82, h6)
-  introduction, it was a dampener.⟦⏎⏎⟧  →   it was a dampener.⟪⏎⏎⟫As  (0.48, h6)
- owed in this manner to the press?⟦⏎⏎⟧  →   this manner to the press?⟪⏎⏎⟫An  (0.39, h6)
-  not necessarily assure you the correct prediction.⟦⏎⏎⟧  →   to be for someone else.⟪⏎⏎⟫To  (0.38, h6)
-  human liberation and racial and social justice.⟦⏎⏎⟧  →   and racial and social justice.⟪⏎⏎⟫L  (0.46, h6)
- , will vary from individual to individual.⟦⏎⏎⟧  →   vary from individual to individual.⟪⏎⏎⟫The  (0.90, h6)

#### L23 kv1 c134 (head h4) — work 0.010, rate 0.109 | cos(k, init)=0.41, cos(q, init)=0.55, cos(k, q)=+0.10

**Lens reads (trained; init in parentheses):**

- `key S`: 汤 · \x1f · ,... · € · pj · 形 ·  Mum ·  Bub  *(init:  cortisol · 安阳 ·  Wyatt ·  Anderson ·  SOS)*
- `key S_z`: 毫升 · 母公司 · ù · € · _¦ · 外形 · 價格 · bob  *(init: 幫助 · 信任和 · 帮助他 · 帮助的人 · 的帮助下)*
- `key R`: ctal · sein · vic · 或服务 · ¦ · vole · atorial · 弧度  *(init: ## · assistant ·  ourselves · 或部分 · ика)*
- `key R_z`: vic · ¦ · ollapse · 側 ·  kek · 弧度 ·  hoved ·  justices  *(init: assistant · (buf ·  Parab · <p · =ax)*
- `query S`:   ·  " ·  pornstar · “ ·  “ · .edu ·  ` · hood  *(init:   ·  pornstar ·  " · “ · ventus)*
- `query S_z`: 压抑 ·  ` ·  [` ·  https · verity · 陷 · 质感 ·  `/  *(init: 作成 · _${ · ventus · 奋斗 ·  [`)*
- `query R`: <¦im_end¦> · \u200e · neh · </think> · ).</ ·  \u200e · )</ ·  \ufeff  *(init: <¦im_end¦> · 【 · \u200e · ‑ ·  【)*
- `query R_z`: <¦im_end¦> · \u200e ·  \u200e · neh · \ufeff · )</ · unding ·  \ufeff  *(init: <¦im_end¦> · \u200e · 【 · \u200b · \\)*

**Top keys:**

- 2,000 to take military training course⟪⏎⏎⟫With the
-  okay : Action, activity and the chance to play⟪⏎⏎⟫56
- 11 Oct / Nov 2009⟪⏎⏎⟫Pin It
-  November 1st 2015.⟪⏎⏎⟫All posts
-  science by showing us the inner workings of our brains⟪⏎⏎⟫The incredible
- 03⏎    5020 Bergen⟪⏎⏎⟫prote
-  Salivary Surgery ¦ Salivary Gland⟪⏎⟫Saliv
- 1, 2015 Portland, OR⟪⏎⏎⟫Center for

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  Action, activity and the chance to play⟦⏎⏎⟧  →   activity and the chance to play⟪⏎⏎⟫5  (0.99, h6)
-  Oct / Nov 2009⟦⏎⏎⟧  →   Nov 2009⟪⏎⏎⟫Pin  (0.97, h6)
- 000 to take military training course⟦⏎⏎⟧  →  0 to take military training course⟪⏎⏎⟫With  (0.99, h6)
- 00 dead or missing after cyclone⟦⏎⏎⟧  →   dead or missing after cyclone⟪⏎⏎⟫The  (0.74, h6)
- ary Surgery ¦ Salivary Gland⟦⏎⟧  →   ¦ Salivary Gland⟪⏎⟫Sal  (0.81, h6)
-  officer for the Media & Democracy program.⟦⏎⏎⟧  →   the Media & Democracy program.⟪⏎⏎⟫Mike  (0.92, h6)

#### L23 kv1 c210 (head h6) — work 0.010, rate 0.114 | cos(k, init)=0.27, cos(q, init)=0.58, cos(k, q)=+0.43

**Lens reads (trained; init in parentheses):**

- `key S`: %, · UY · mu · *, · ', · ca · ê ·  ,  *(init:  Dara · 伍 · 壕 ·  ho · 硼)*
- `key S_z`: %, · newline · DNA · UY ·  fuzzy · Eq · #, · tiny  *(init:  liquids · 普查 · %, · 低的 ·  Disk)*
- `key R`:  namely · 特别是 · 或者说 · 而且 · *” ·  however · 而且是 · !,  *(init:  namely · 尤其是在 ·  which ·  albeit ·  although)*
- `key R_z`: !', · !, ·  namely · /_ · /', · .*, · !", · ${  *(init:  which · 创 ·  stk ·  although · 少走)*
- `query S`:  PEC · 平臺 · 卷烟 · 阿姆 · 靳 · 霉菌 · 灌装 · 佰  *(init: 卷烟 · -kit ·     · 灶 ·  gown)*
- `query S_z`: 灌装 · 毕业 · 卷烟 · /", ·  traveling · -", · ("-", · ("",  *(init: 卷烟 · ulant ·  gown · 赞誉 ·  traveling)*
- `query R`: 特别是 ·  namely ·  or · 尤其是 ·  which · ${ · ма · 尼亚  *(init:  etc ·  namely · unks · 形的 · uely)*
- `query R_z`: ма ·  veniam · ${ ·  ça · 特别是 ·  Hung ·  or · 这是  *(init: 的参数 · vin · tree · unks · 形的)*

**Top keys:**

-  franchised boardgames is not a particularly happy one⟪,⟫ though I
-  Crimes Against Tourists⏎⏎This guide addresses tourist crime⟪,⟫ beginning by
-  of fishing seems to be an occupation of the past⟪,⟫ of quaint
- 012) discovered dense bioturbation fabrics⟪,⟫ the preserved
-  broadcast by a broadcasting station called Doordarshan⟪,⟫ which was
-  Its a sobering reminder of the mess were in⟪,⟫ and yet
-  cocktails, eggs were an important part of the recipe⟪,⟫ providing unmatched
-  long legs underneath.⏎⏎I chose a TV unit⟪ -⟫ the L

**Top events (`⟦query⟧ → ⟪key⟫`, mass, head):**

-  very good idea how much data you need⟦,⟧  →   idea how much data you need⟪,⟫ at  (0.92, h6)
-  eggs were an important part of the recipe⟦,⟧  →   an important part of the recipe⟪,⟫ providing  (0.94, h6)
- !).⏎⏎I am confused about this reaction⟦,⟧  →  I am confused about this reaction⟪,⟫ and  (0.92, h6)
- . Guillermo has been producing high quality products⟦,⟧  →   has been producing high quality products⟪,⟫ mainly  (0.97, h6)
-  change are not felt equally around the globe⟦,⟧  →   not felt equally around the globe⟪,⟫ with  (0.82, h6)
-  I have broken any bones in my body⟦,⟧  →   broken any bones in my body⟪,⟫ and  (0.94, h6)

