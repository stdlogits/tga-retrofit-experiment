# sTGA Edge & Neuron Cards: Qwen/Qwen3.5-2B — `stga_raw_s2000`

Config: `bilinear=True`, `pin_q=False`, `b_sink=False`, `act=silu`, `qk_ica=False` (32 held-out docs, skip=16; pos 0 excluded from non-sink event display).

*(S/R lenses unavailable: [Errno 2] No such file or directory: '/home/jobe/Work/neuron-lens/data/token_counts-qwen3.5-2b.pt')*

## Layer 3

### [TOP#1 · CROSS +] L3 h6 (kv1) `q196 → k58` | `B=+1.008` | work=0.02% | `q_rate=0.68`, `k_rate=0.44`
- **top q196:** `'ll go into⟦ it⟧ a bit later` (14.39); ` be expensive,⟦ and⟧ those services are` (14.20); ` Stadium Authority actually⟦ is⟧ a government entity` (13.95)
- **top k58:** ` paired with relatively⟪ cheap⟫ labor costs.` (4.44); ` yet mainly because⟪ of⟫ lifestyle choices its` (4.18); ` by showing us⟪ the⟫ inner workings of` (4.11)
- **top events:** ` vacation,⟦ and⟧ less likely` → ` victims,⟪ as⟫ tourists are` (A=0.27, A0=0.00); ` go into⟦ it⟧ a bit` → `. This⟪ is⟫ also a` (A=0.19, A0=0.00); ` isn't⟦,⟧ and no` → ` government entity⟪,⟫ but the` (A=0.25, A0=0.00)

### [TOP#2 · DIAG +] L3 h5 (kv1) `q3 → k3` | `B=+0.863` | work=0.01% | `q_rate=0.99`, `k_rate=0.42`
- **top q3:** ` the development of⟦ the⟧ mobile application.` (12.61); ` burdens associated with⟦ the⟧ additional heat exposure` (12.51); ` has access to⟦ the⟧ project. To` (12.10)
- **top k3:** ` The raffle⟪ can⟫ go and often` (6.72); `⏎The shy⟪,⟫ book nerd character` (6.50); ` towards the stones⟪ and⟫ relief of the` (6.15)
- **top events:** ` I enjoyed⟦ the⟧ movie that` → ` the book⟪,⟫ but I` (A=0.54, A0=0.00); ` relief of⟦ the⟧ obstructed` → ` the stones⟪ and⟫ relief of` (A=0.23, A0=0.00); ` absorption of⟦ the⟧ vitamin.` → ` the diet⟪ or⟫ poor absorption` (A=0.30, A0=0.00)

### [TOP#3 · CROSS +] L3 h3 (kv0) `q47 → k253` | `B=+0.633` | work=0.01% | `q_rate=0.64`, `k_rate=0.46`
- **top q47:** ` nerd character haha⟦.⟧ The female who` (14.38); ` the frame,⟦ and⟧ dropped in each` (13.96); ` your potential or⟦ in⟧ case you are` (13.95)
- **top k253:** ` than those of⟪ many⟫ other lands (` (4.89); ` sours and⟪ eg⟫gnog.` (4.57); `, as more⟪ than⟫ 60` (4.54)
- **top events:** ` phone or⟦ in⟧ person,` → `, either⟪ by⟫ phone or` (A=0.50, A0=0.00); ` currency union⟦ –⟧ counters that` → ` campaign –⟪ when⟫ it’s` (A=0.49, A0=0.00); ` your people⟦,⟧ job,` → `its.⟪ If⟫ your life` (A=0.55, A0=0.00)

### [TOP#4 · DIAG +] L3 h7 (kv1) `q18 → k18` | `B=+0.641` | work=0.01% | `q_rate=0.97`, `k_rate=0.44`
- **top q18:** ` or No.⟦ A⟧ third question –` (13.00); ` wound untouched.⟦ A⟧ strategic initiative for` (11.91); ` dining occasions.⟦ A⟧ comfortable atmosphere is` (11.83)
- **top k18:** ` concepts, but⟪ a⟫ place like Chuck` (9.12); ` sysadmins about⟪ a⟫ VPN connection.` (8.83); ` these drinks are⟪ a⟫ mere shell of` (8.80)
- **top events:** ` No.⟦ A⟧ third question` → ` No.⟪ A⟫ third question` (A=0.22, A0=0.00); ` Oh and⟦ a⟧ patch for` → ` Oh and⟪ a⟫ patch for` (A=0.42, A0=0.00); ` including in⟦ a⟧ recent (` → ` including in⟪ a⟫ recent (` (A=0.58, A0=0.00)

### [TOP#5 · DIAG +] L3 h7 (kv1) `q188 → k188` | `B=+0.793` | work=0.01% | `q_rate=0.91`, `k_rate=0.44`
- **top q188:** `5 years (⟦S⟧chorr ` (13.23); ` biogenesis in⟦ S⟧. cerevis` (12.62); `14⏎⏎⟦S⟧isterhood of` (12.06)
- **top k188:** ` of antibiotics and⟪ s⟫ialograms.` (7.50); ` are flips,⟪ s⟫ours and eg` (7.32); `ysis therapy⏎⟪Ser⟫otonin imbalance⏎` (7.32)
- **top events:** ` years (⟦S⟧chorr` → ` years (⟪S⟫chorr` (A=0.29, A0=0.00); `ogenesis in⟦ S⟧. cere` → `ogenesis in⟪ S⟫. cere` (A=0.71, A0=0.02); ` therapy⏎⟦Ser⟧otonin imbalance` → ` excess⏎⟪Ser⟫ine excess` (A=0.43, A0=0.01)

### [TOP#6 · DIAG +] L3 h5 (kv1) `q224 → k224` | `B=+0.660` | work=0.01% | `q_rate=0.99`, `k_rate=0.45`
- **top q224:** ` operate from bases⟦ in⟧ the two countries` (15.70); ` Boston and not⟦ in⟧ metro New York` (14.81); ` a smokestack⟦ in⟧ Kansas City.` (14.72)
- **top k224:** ` on your own⟪ network⟫, why would` (8.79); ` complexes in normal⟪ cells⟫ and under ` (7.44); ` were in the⟪ ⟫198` (7.42)
- **top events:** ` and not⟦ in⟧ metro New` → ` metro Boston⟪ and⟫ not in` (A=0.86, A0=0.00); ` nurses in⟦ the⟧ 3` → ` the study⟪ sample⟫, ` (A=0.33, A0=0.00); ` its on⟦ the⟧ same network` → ` on the⟪ network⟫.⏎⏎` (A=0.27, A0=0.00)

### [CROSS#3 · CROSS −] L3 h6 (kv1) `q13 → k58` | `B=-0.473` | work=0.01% | `q_rate=0.92`, `k_rate=0.44`
- **top q13:** ` that contribute to⟦ it⟧. It then` (17.26); ` less healthy than⟦ those⟧ of many other` (14.96); ` strikes you know⟦ it⟧! In astrology` (14.47)
- **top k58:** ` paired with relatively⟪ cheap⟫ labor costs.` (4.44); ` yet mainly because⟪ of⟫ lifestyle choices its` (4.18); ` by showing us⟪ the⟫ inner workings of` (4.11)
- **top events:** `04⟦1⟧08` → `20⟪1⟫/eid` (A=0.72, A0=0.00); `, although⟦ they⟧ don’t` → `WASHINGTON —⟪ Americans⟫ have the` (A=0.57, A0=0.00); `|im⟦prove⟧ this question` → `⏎⏎share⟪|⟫improve` (A=0.64, A0=0.00)

### [CROSS#4 · CROSS −] L3 h3 (kv0) `q222 → k47` | `B=-0.793` | work=0.01% | `q_rate=0.05`, `k_rate=0.43`
- **top q222:** ` do you see⟦ growth⟧ happening?⏎⏎⏎` (9.61); ` the scale of⟦ political⟧ engagement at the` (8.38); ` character do you⟦ most⟧ identify with?` (7.52)
- **top k47:** `26/⟪2⟫012` (5.02); ` in Nursing and⟪ the⟫ Factors Which A` (4.39); ` “Schizophren⟪ia⟫”⏎⏎Ex` (4.27)
- **top events:** `⏎⏎up⟦ vote⟧ 2` → `⏎⏎up⟪ vote⟫ 2` (A=0.60, A0=0.00); ` mean in⟦ the⟧ event the` → ` often mean⟪ in⟫ the event` (A=0.38, A0=0.00); ` information,⟦ although⟧ the challenge` → ` This is⟪ freely⟫ available information` (A=0.38, A0=0.00)

## Layer 7

### [TOP#1 · CROSS −] L7 h5 (kv1) `q114 → k106` | `B=-0.930` | work=0.02% | `q_rate=0.81`, `k_rate=0.55`
- **top q114:** ` desk, lined⟦ it⟧ up with the` (18.32); `/seminars⟦,⟧ and become members` (17.84); ` average Joe uploading⟦ videos⟧ to the site` (17.53)
- **top k106:** `, the res⟪-⟫ taurants have` (4.67); `ational modifications,⟪ ⟫elimination of` (4.58); ` that’s all⟪ you⟫ need⏎To` (4.43)
- **top events:** ` distributors.⟦ One⟧ of Guillermo` → ` communication with⟪ one⟫ of Guillermo` (A=0.35, A0=0.05); ` presents,⟦ and⟧ whether or` → ` navigate,⟪ what⟫ information it` (A=0.31, A0=0.04); ` letter y⟦m⟧ca pedigree` → ` letter y⟪m⟫ca.` (A=0.28, A0=0.02)

### [TOP#2 · CROSS −] L7 h5 (kv1) `q164 → k63` | `B=-1.281` | work=0.01% | `q_rate=0.49`, `k_rate=0.48`
- **top q164:** ` search engine with⟦ one⟧ modeled on a` (20.38); ` relief efforts into⟦ a⟧ propaganda campaign.` (20.10); ` fast-paced lifestyle⟦ of⟧ the modern economy` (19.86)
- **top k63:** ` (1 in⟪ ⟫6,5` (7.14); ` local ecosystems and⟪ have⟫ negative effects on` (6.63); ` down, or⟪ are⟫ you so far` (6.25)
- **top events:** `, but⟦ two⟧ gaping m` → ` with not⟪ one⟫, but` (A=0.48, A0=0.06); ` the Pound⟦ through⟧ a currency` → ` larger entity⟪ through⟫ membership of` (A=0.49, A0=0.01); ` over and⟦ over⟧ again,` → ` over and⟪ over⟫ and over` (A=0.68, A0=0.01)

### [TOP#3 · DIAG +] L7 h6 (kv1) `q96 → k96` | `B=+0.602` | work=0.01% | `q_rate=0.61`, `k_rate=0.47`
- **top q96:** ` City.⏎⏎⟦The⟧ sun sets behind` (25.42); ` many others⏎⏎⟦Se⟧verely Ob` (25.35); `The incredible technology⟦,⟧ once used to` (24.93)
- **top k96:** ` Except that is⟪ not⟫ simple at all` (4.55); `1, ⟪2⟫015` (4.36); `? Probably you⟪ were⟫ under the influence` (3.95)
- **top events:** ` to Data⟦Shop⟧⏎⏎Dataset` → ` to Data⟪Shop⟫⏎⏎Dataset` (A=0.50, A0=0.32); ` E L⟦ O⟧ P M` → `Restaurant⟪ Development⟫ & Design` (A=0.36, A0=0.22); `⏎⏎Formatting⟦ cover⟧ letter y` → `Formatting⟪ cover⟫ letter y` (A=0.34, A0=0.14)

### [TOP#4 · CROSS +] L7 h5 (kv1) `q114 → k78` | `B=+0.660` | work=0.01% | `q_rate=0.81`, `k_rate=0.35`
- **top q114:** ` desk, lined⟦ it⟧ up with the` (18.32); `/seminars⟦,⟧ and become members` (17.84); ` average Joe uploading⟦ videos⟧ to the site` (17.53)
- **top k78:** `07⏎⏎⏎⟪Es⟫cherichia` (5.88); `009⟪⏎⏎⟫Pin It⏎⏎` (5.60); `15.⟪⏎⏎⟫All posts will` (5.43)
- **top events:** `print =⟦ {⟧http://` → `print =⟪ {⟫http://` (A=0.18, A0=0.32); ` and for⟦ ⟧biomedical` → ` complexes,⟪ ⟫and is` (A=0.22, A0=0.01); `idine imbalance⟦⏎⟧Interfer` → `in excess⟪⏎⟫Dial` (A=0.32, A0=0.01)

### [TOP#5 · DIAG +] L7 h6 (kv1) `q38 → k38` | `B=+0.469` | work=0.01% | `q_rate=0.98`, `k_rate=0.43`
- **top q38:** ` suggestions?⏎⏎⟦share⟧|improve` (8.94); ` advanced!!⏎⏎⟦share⟧|improve` (8.57); `X}, e⟦iss⟧n = {` (7.31)
- **top k38:** ` by laser lith⟪ot⟫ripsy before` (5.27); ` a natural cl⟪omid⟫ but not as` (4.76); ` their Ind⟪ieg⟫ogo project for` (4.47)
- **top events:** `?⏎⏎⟦share⟧|im` → `?⏎⏎⟪share⟫|im` (A=0.27, A0=0.50); `le-st⟦im⟧ulating hormone` → ` of F⟪SH⟫ (F` (A=0.27, A0=0.07); `sed-field⟦ gel⟧ electroph` → `sed-field⟪ gel⟫ electroph` (A=0.56, A0=0.18)

### [TOP#6 · DIAG +] L7 h1 (kv0) `q116 → k116` | `B=+0.551` | work=0.01% | `q_rate=0.99`, `k_rate=0.46`
- **top q116:** ` least 6⟦ minutes⟧ to kill any` (8.11); `. ⏎⟦8⟧. What book` (7.06); `199⟦1⟧ to 2` (7.06)
- **top k116:** `is (PF⟪GE⟫) analysis (` (4.76); ` a transit of⟪ Uran⟫us is definitely` (4.29); `⏎⏎Pell⟪agra⟫: A disease` (4.28)
- **top events:** ` Vitamin B⟦3⟧ (ni` → `Pell⟪agra⟫: A` (A=0.85, A0=0.00); `'s Section⟦ ⟧7 speech` → ` the First⟪ Amendment⟫ over the` (A=0.17, A0=0.28); `ia coli⟦ Cluster⟧ Evaluation⏎⏎` → `ia coli⟪ Cluster⟫ Evaluation⏎⏎` (A=0.21, A0=0.46)

### [CROSS#4 · CROSS +] L7 h5 (kv1) `q190 → k96` | `B=+0.934` | work=0.01% | `q_rate=0.36`, `k_rate=0.47`
- **top q190:** ` desk, lined⟦ it⟧ up with the` (17.45); ` education and other⟦ comprehensive⟧ studies. In` (15.35); ` not necessarily what⟦ you⟧ would like or` (14.97)
- **top k96:** ` Except that is⟪ not⟫ simple at all` (4.55); `1, ⟪2⟫015` (4.36); `? Probably you⟪ were⟫ under the influence` (3.95)
- **top events:** ` be wrong⟦,⟧ but I` → ` be wrong⟪,⟫ but I` (A=0.19, A0=0.04); ` but they⟦ won⟧'t be` → `! They⟪ say⟫ the earlier` (A=0.41, A0=0.05); ` and just⟦ like⟧ her Mama` → ` a wonderful⟪ time⟫, and` (A=0.24, A0=0.04)

## Layer 11

### [TOP#1 · DIAG +] L11 h1 (kv0) `q42 → k42` | `B=+0.328` | work=0.05% | `q_rate=1.00`, `k_rate=0.44`
- **top q42:** `n = {⟦2⟧476` (18.48); `10.⟦3⟧201` (17.77); `1, ⟦2⟧015` (16.46)
- **top k42:** `1.2⟪0⟫18⏎⏎` (2.98); `, 2⟪0⟫14⏎⏎` (2.98); `, 2⟪0⟫15 Portland` (2.85)
- **top events:** ` = {⟦2⟧47` → `@⟪article⟫ { author` (A=0.03, A0=0.88); `0.⟦3⟧20` → ` 2⟪0⟫07` (A=0.05, A0=0.80); ` port ⟦3⟧38` → ` port ⟪3⟫38` (A=0.01, A0=0.96)

### [TOP#2 · DIAG +] L11 h3 (kv0) `q150 → k150` | `B=+0.629` | work=0.01% | `q_rate=0.98`, `k_rate=0.44`
- **top q150:** `, and cardiovascular⟦ surgery⟧ nurses. The` (9.88); ` receiving more than⟦ ⟧2,0` (9.66); ` human mortality due⟦ to⟧ heat, and` (9.52)
- **top k150:** ` = {N⟪urs⟫ing,private hospital` (7.29); ` govern pro⟪te⟫ostasis.` (7.23); `Ritualized⟪ sexual⟫ antics don't` (6.99)
- **top events:** ` for farming⟦ fish⟧ is very` → `. While⟪ fish⟫ farming can` (A=0.29, A0=0.01); ` price of⟦ medical⟧ and administrative` → ` price of⟪ medical⟫ and administrative` (A=0.80, A0=0.04); ` the sal⟦iv⟧ary duct` → ` the sal⟪iv⟫ary duct` (A=0.59, A0=0.02)

### [TOP#3 · DIAG +] L11 h4 (kv1) `q199 → k199` | `B=+0.535` | work=0.01% | `q_rate=0.99`, `k_rate=0.48`
- **top q199:** ` Fisheries, the⟦ leading⟧ science authority for` (9.91); ` in time,⟦ it⟧ was stated that` (9.91); `10.⟦3⟧201` (9.86)
- **top k199:** `⏎⏎Pell⟪agra⟫: A disease` (4.19); ` Options⏎⏎Donald⟪ Sterling⟫, Free Speech` (3.80); ` transit. When⟪ Uran⟫us strikes you` (3.71)
- **top events:** ` 3⟦3⟧89` → ` all R⟪DP⟫ traffic from` (A=0.68, A0=0.03); ` 2⟦0⟧14` → `⏎⏎Donald⟪ Sterling⟫, Free` (A=0.71, A0=0.07); ` States’⟦ second⟧ largest service` → `⏎⏎⏎Tour⟪ism⟫ is an` (A=0.79, A0=0.01)

### [TOP#4 · CROSS +] L11 h1 (kv0) `q241 → k42` | `B=+0.178` | work=0.01% | `q_rate=0.99`, `k_rate=0.44`
- **top q241:** `42⏎⟦never⟧ heard of the` (8.31); ` height.⏎⏎⟦In⟧ the desk and` (8.17); ` the region.⟦ Between⟧ April and May` (7.73)
- **top k42:** `1.2⟪0⟫18⏎⏎` (2.98); `, 2⟪0⟫14⏎⏎` (2.98); `, 2⟪0⟫15 Portland` (2.85)
- **top events:** ` 2⟦1⟧1 Oct` → ` 2⟪1⟫1 Oct` (A=0.02, A0=0.90); `," Jed⟦nor⟧owicz` → ` 2⟪0⟫14` (A=0.02, A0=0.82); ` • Your⟦ landing⟧ page experience` → ` ad relevance⟪.⟫ Ad relevance` (A=0.01, A0=0.92)

### [TOP#5 · DIAG +] L11 h3 (kv0) `q200 → k200` | `B=+0.828` | work=0.01% | `q_rate=0.99`, `k_rate=0.40`
- **top q200:** ` would die from⟦ it⟧. The general` (10.45); `. For example⟦,⟧ some of the` (10.17); ` to increased opportunities⟦ for⟧, and incid` (9.98)
- **top k200:** ` any technical issues⟪ that⟫ hurt` (6.80); ` become the victim⟪ of⟫ overfitting` (6.48); ` save him from⟪ the⟫ barbaric deviation` (6.48)
- **top events:** `.. ⟦Dist⟧ortion of` → `.. ⟪Dist⟫ortion of` (A=0.66, A0=0.04); ` various brain⟦ abnormalities⟧, however` → ` various brain⟪ abnormalities⟫, however` (A=0.50, A0=0.03); ` die from⟦ it⟧. The` → ` get salmon⟪ella⟫, it` (A=0.15, A0=0.00)

### [TOP#6 · DIAG +] L11 h4 (kv1) `q242 → k242` | `B=+0.543` | work=0.01% | `q_rate=0.98`, `k_rate=0.40`
- **top q242:** ` options available to⟦ children⟧, in addition` (10.54); `e.g.,⟦ Algebra⟧ I).⏎` (10.44); ` of money and⟦ other⟧ valuables.` (10.09)
- **top k242:** `⏎Prol⟪act⟫in excess⏎` (6.06); `: The Pref⟪ront⟫al Cortex is` (5.98); `., Percept⟪ual⟫ Fluency in` (5.95)
- **top events:** `., Algebra⟦ I⟧).⏎` → `., Algebra⟪ I⟫).⏎` (A=0.50, A0=0.02); `etrics,⟦ and⟧ cardiovascular surgery` → ` surgery,⟪ obst⟫etrics,` (A=0.44, A0=0.03); ` rice and⟦ oil⟧ were being` → ` rice and⟪ oil⟫ were being` (A=0.67, A0=0.05)

### [CROSS#2 · CROSS +] L11 h1 (kv0) `q26 → k42` | `B=+0.137` | work=0.01% | `q_rate=0.99`, `k_rate=0.44`
- **top q26:** ` delusions of⟦ grand⟧eur with lack` (8.30); ` after Cyclone⟦ N⟧argis left` (8.29); `’s disease and⟦ Parkinson⟧’s disease -` (7.94)
- **top k42:** `1.2⟪0⟫18⏎⏎` (2.98); `, 2⟪0⟫14⏎⏎` (2.98); `, 2⟪0⟫15 Portland` (2.85)
- **top events:** `usions of⟦ grand⟧eur with` → `⏎D⟪ementia⟫ paraly` (A=0.02, A0=0.82); ` Cyclone⟦ N⟧argis` → ` Cyclone⟪ N⟫argis` (A=0.08, A0=0.80); ` Options⏎⏎⟦Donald⟧ Sterling,` → ` Options⏎⏎⟪Donald⟫ Sterling,` (A=0.07, A0=0.90)

### [CROSS#3 · CROSS +] L11 h1 (kv0) `q23 → k42` | `B=+0.122` | work=0.01% | `q_rate=0.98`, `k_rate=0.44`
- **top q23:** ` -- with two⟦ more⟧ planes organized by` (9.21); ` back out a⟦ few⟧ times for each` (8.94); `: USCs⟦ new⟧ rendering technology brings` (8.49)
- **top k42:** `1.2⟪0⟫18⏎⏎` (2.98); `, 2⟪0⟫14⏎⏎` (2.98); `, 2⟪0⟫15 Portland` (2.85)
- **top events:** ` play⏎⏎⟦5⟧66` → ` play⏎⏎⟪5⟫66` (A=0.01, A0=0.98); ` of a⟦ new⟧ constitution.` → ` of a⟪ new⟫ constitution.` (A=0.04, A0=0.77); ` Lawyer⏎⏎⟦More⟧ Options⏎⏎` → `Skip⟪ to⟫ main content` (A=0.02, A0=0.87)

### [CROSS#4 · CROSS +] L11 h7 (kv1) `q247 → k254` | `B=+0.508` | work=0.01% | `q_rate=0.99`, `k_rate=0.39`
- **top q247:** `FRFI ⟦2⟧11 October` (13.20); ` N T D⟦ E⟧ V E L` (11.99); ` Gland⏎⟦Sal⟧ivary Stones` (11.21)
- **top k254:** `07⏎⏎⏎⟪Es⟫cherichia` (6.91); `009⟪⏎⏎⟫Pin It⏎⏎` (6.54); `More Options⏎⏎⟪Donald⟫ Sterling, Free` (6.41)
- **top events:** ` etc.⟦⏎⏎⟧haag` → ` and Sons⟪⏎⏎⟫Making a` (A=0.33, A0=0.04); ` M E⟦ N⟧ T +` → `Restaurant Development⟪ &⟫ Design⏎⏎` (A=0.34, A0=0.01); `ovies⏎⏎⏎⏎⟦In⟧ my last` → ` to play⟪⏎⏎⟫56` (A=0.32, A0=0.04)

## Layer 15

### [TOP#1 · DIAG +] L15 h5 (kv1) `q74 → k74` | `B=+0.363` | work=0.02% | `q_rate=0.99`, `k_rate=0.55`
- **top q74:** ` 57⟦.⟧2 million visitors` (8.49); ` have a better⟦ lifetime⟧ chance of dying` (8.26); ` advent of Man⟦ and⟧ India is no` (8.26)
- **top k74:** `, 2⟪0⟫14 ` (2.58); ` The fact or⟪ process⟫ of doing something` (2.56); ` couldn't very⟪ well⟫ plan something outside` (2.56)
- **top events:** `57⟦.⟧2 million` → `04⟪ million⟫ jobs,` (A=0.02, A0=0.85); `}, iss⟦n⟧ = {` → ` { author⟪ =⟫ {M` (A=0.01, A0=0.86); ` Sonora⟦,⟧ Mexico was` → ` Sonora⟪,⟫ Mexico was` (A=0.04, A0=0.91)

### [TOP#2 · DIAG +] L15 h0 (kv0) `q38 → k38` | `B=+0.684` | work=0.02% | `q_rate=0.99`, `k_rate=0.40`
- **top q38:** ` different way of⟦ doing⟧ politics?⏎⏎⏎` (10.25); ` change on human⟦ mortality⟧ due to heat` (10.17); ` for managing the⟦ nation⟧’s marine fisheries` (10.14)
- **top k38:** ` passionate fisheries.⟪ Fish⟫ Watch is the` (7.39); ` = {N⟪urs⟫ing,private hospital` (6.91); `Ritualized⟪ sexual⟫ antics don't` (6.73)
- **top events:** ` on human⟦ mortality⟧ due to` → ` of all⟪ heat⟫-related deaths` (A=0.22, A0=0.02); ` of far⟦med⟧ fish into` → ` for farming⟪ fish⟫ is very` (A=0.31, A0=0.05); ` anatomy and⟦ physiology⟧ to the` → `ary G⟪land⟫⏎Sal` (A=0.12, A0=0.03)

### [TOP#3 · DIAG +] L15 h0 (kv0) `q140 → k140` | `B=+0.574` | work=0.02% | `q_rate=0.99`, `k_rate=0.43`
- **top q140:** `, hollandaise⟦,⟧ mayonnaise` (10.12); `-is-backcasting⟦-and⟧-difference-` (8.76); ` condition, known⟦ as⟧ proteostasis` (8.74)
- **top k140:** `’s own ground⟪hog⟫ day – December` (5.81); `⏎⏎Pell⟪agra⟫: A disease` (5.32); `is (PF⟪GE⟫) analysis (` (5.22)
- **top events:** ` “the⟦ natural⟧ Clomid` → ` natural cl⟪omid⟫ but not` (A=0.95, A0=0.00); ` hollandaise⟦,⟧ mayonna` → ` and eg⟪gn⟫og.` (A=0.15, A0=0.20); ` adaptation of⟦ the⟧ old Atari` → `Centip⟪ede⟫ – Review` (A=0.40, A0=0.03)

### [TOP#4 · DIAG +] L15 h7 (kv1) `q74 → k74` | `B=+0.273` | work=0.02% | `q_rate=0.99`, `k_rate=0.55`
- **top q74:** `His philosophy of⟦ man⟧- woman relationship` (9.78); `ANGON,⟦ Myanmar⟧ -- Myanmar's` (9.77); ` P M E⟦ N⟧ T + D` (9.70)
- **top k74:** `, 2⟪0⟫14 ` (2.58); ` The fact or⟪ process⟫ of doing something` (2.56); ` couldn't very⟪ well⟫ plan something outside` (2.56)
- **top events:** `5.⟦⏎⏎⟧All posts` → `5.⟪⏎⏎⟫All posts` (A=0.10, A0=0.88); `⏎⏎The⟦ sun⟧ sets behind` → `⏎⏎The⟪ sun⟫ sets behind` (A=0.05, A0=0.88); `Center for⟦ Problem⟧-Orient` → `⏎⏎Center⟪ for⟫ Problem-O` (A=0.04, A0=0.86)

### [TOP#5 · DIAG +] L15 h5 (kv1) `q121 → k121` | `B=+0.605` | work=0.01% | `q_rate=0.99`, `k_rate=0.49`
- **top q121:** ` infrequent in⟦ the⟧ U.S.` (11.48); ` wider research community⟦ and⟧ for bi` (10.79); ` care system in⟦ the⟧ world, although` (10.52)
- **top k121:** ` S. cere⟪vis⟫iae. e` (7.41); ` is the United⟪ States⟫’ second largest` (7.29); ` in the U⟪.S⟫. prevention has` (6.85)
- **top events:** ` visitors to⟦ the⟧ nation each` → ` the United⟪ States⟫’ second` (A=0.21, A0=0.32); ` research community⟦ and⟧ for ` → ` relevant⟪ for⟫ a wider` (A=0.37, A0=0.04); ` the longest⟦ in⟧ Colombia at` → ` in South⟪ America⟫ so that` (A=0.16, A0=0.08)

### [TOP#6 · DIAG +] L15 h1 (kv0) `q140 → k140` | `B=+0.594` | work=0.01% | `q_rate=0.98`, `k_rate=0.43`
- **top q140:** ` S. cere⟦vis⟧iae. e` (13.11); ` of Crimes Against⟦ Tour⟧ists⏎⏎This` (11.01); ` were collected (⟦e⟧.g., Algebra` (10.80)
- **top k140:** `’s own ground⟪hog⟫ day – December` (5.81); `⏎⏎Pell⟪agra⟫: A disease` (5.32); `is (PF⟪GE⟫) analysis (` (5.22)
- **top events:** ` own ground⟦hog⟧ day –` → ` own ground⟪hog⟫ day –` (A=0.94, A0=0.01); ` (PF⟦GE⟧) analysis` → ` (PF⟪GE⟫) analysis` (A=0.83, A0=0.00); ` Atari Cent⟦ip⟧ede Game` → `Cent⟪ip⟫ede –` (A=0.42, A0=0.00)

### [CROSS#1 · CROSS +] L15 h4 (kv1) `q141 → k74` | `B=+0.233` | work=0.01% | `q_rate=0.97`, `k_rate=0.55`
- **top q141:** ` {24⟦7⟧6-3` (8.90); ` doubt benefit those⟦ readers⟧ dealing with the` (6.72); `, Esq⟦.⟧ on April ` (6.17)
- **top k74:** `, 2⟪0⟫14 ` (2.58); ` The fact or⟪ process⟫ of doing something` (2.56); ` couldn't very⟪ well⟫ plan something outside` (2.56)
- **top events:** `, Senior⟦ Editor⟧/Tob` → `?⏎⏎⏎⟪Angel⟫ Abcede` (A=0.05, A0=0.88); ` stones are⟦ present⟧ in about` → ` stones are⟪ present⟫ in about` (A=0.03, A0=0.89); ` forecasting?⟦ http⟧://www` → ` forecasting?⟪ http⟫://www` (A=0.08, A0=0.81)

### [CROSS#2 · CROSS +] L15 h0 (kv0) `q134 → k7` | `B=+0.182` | work=0.01% | `q_rate=0.99`, `k_rate=0.46`
- **top q134:** `pr.ir/article⟦_⟧` (8.90); `520⟦.⟧⏎⏎To the` (8.79); `780⟦3⟧⏎    ` (8.14)
- **top k7:** `4⏎⏎S⟪ister⟫hood of the` (3.45); `Shake some⟪ Action⟫ – Flamin` (3.32); ` title = {⟪Professional⟫ Values in Nursing` (3.27)
- **top events:** ` Hospital},⟦ journal⟧ = {` → ` Values in⟪ Nursing⟫ and the` (A=0.03, A0=0.81); `⏎   ⟦ ⟧50` → `@uib⟪.no⟫⏎ ` (A=0.10, A0=0.68); ` Options⏎⏎⟦Donald⟧ Sterling,` → ` Options⏎⏎⟪Donald⟫ Sterling,` (A=0.07, A0=0.85)

### [CROSS#3 · CROSS +] L15 h5 (kv1) `q111 → k74` | `B=+0.136` | work=0.01% | `q_rate=0.99`, `k_rate=0.55`
- **top q111:** `.⏎⏎Black⟦ hole⟧⏎⏎When it` (8.83); `What does No⟦ mean⟧? The referendum` (8.44); ` over-eating⟦,⟧ have resulted in` (8.34)
- **top k74:** `, 2⟪0⟫14 ` (2.58); ` The fact or⟪ process⟫ of doing something` (2.56); ` couldn't very⟪ well⟫ plan something outside` (2.56)
- **top events:** `urup⟦ said⟧...⏎⏎` → `urup⟪ said⟫...⏎⏎` (A=0.01, A0=0.81); `⏎⏎Ko⟦ Zaw⟧ Min,` → `⏎⏎Ko⟪ Zaw⟫ Min,` (A=0.03, A0=0.71); `comments (⟦7⟧)⏎⏎` → `comments (⟪7⟫)⏎⏎` (A=0.03, A0=0.83)

### [CROSS#4 · CROSS −] L15 h5 (kv1) `q133 → k74` | `B=-0.168` | work=0.01% | `q_rate=0.98`, `k_rate=0.55`
- **top q133:** ` me the questions⟦ seem⟧ much more fundamental` (6.97); `ing reminder of⟦ the⟧ mess were in` (6.66); ` It was with⟦ this⟧ in mind that` (6.60)
- **top k74:** `, 2⟪0⟫14 ` (2.58); ` The fact or⟪ process⟫ of doing something` (2.56); ` couldn't very⟪ well⟫ plan something outside` (2.56)
- **top events:** `cock Jan⟦ ⟧15` → `cock Jan⟪ ⟫15` (A=0.06, A0=0.77); `}, url⟦ =⟧ {http` → `@article⟪ {⟫ author =` (A=0.02, A0=0.68); ` in about⟦ ⟧1.` → ` in about⟪ ⟫1.` (A=0.07, A0=0.77)

## Layer 19

### [TOP#1 · DIAG +] L19 h7 (kv1) `q129 → k129` | `B=+0.566` | work=0.03% | `q_rate=0.98`, `k_rate=0.47`
- **top q129:** `8, as⟦ the⟧ scientists wrote in` (11.66); ` disease.” While⟦ the⟧ fear of eating` (11.45); ` the site.⟦ The⟧ videos can be` (11.33)
- **top k129:** `⏎⏎Now that⟪ those⟫ details are out` (5.56); `389⟪ requests⟫ the the USA` (4.92); `. Micro-in⟪struments⟫ such as force` (4.74)
- **top events:** ` computers of⟦ our⟧ writers.` → ` of our⟪ judgments⟫. Or` (A=0.87, A0=0.00); ` Additionally,⟦ the⟧ res-` → `, the⟪ units⟫ also recognize` (A=0.74, A0=0.01); ` use the⟦ same⟧ person for` → ` project-specific⟪ terms⟫ of use` (A=0.63, A0=0.00)

### [TOP#2 · DIAG +] L19 h1 (kv0) `q2 → k2` | `B=+0.629` | work=0.02% | `q_rate=0.98`, `k_rate=0.42`
- **top q2:** ` favorite genre to⟦ read⟧?⏎Def` (7.25); `.⏎⏎The⟦ Foreign⟧ company use of` (7.05); ` is required for⟦ nuclear⟧ pore complex bi` (6.95)
- **top k2:** ` Surgery | Sal⟪iv⟫ary Gland` (8.09); ` norm for farming⟪ fish⟫ is very harmful` (7.26); ` place in the⟪ furniture⟫ Industry changes would` (6.84)
- **top events:** ` involves end⟦os⟧copy.` → ` Saliv⟪ary⟫ Surgery |` (A=0.34, A0=0.00); ` position as⟦ a⟧ leader in` → ` in the⟪ furniture⟫ Industry changes` (A=0.24, A0=0.00); ` escape of⟦ far⟧med fish` → ` for farming⟪ fish⟫ is very` (A=0.20, A0=0.00)

### [TOP#3 · DIAG +] L19 h3 (kv0) `q120 → k120` | `B=+0.621` | work=0.02% | `q_rate=0.98`, `k_rate=0.42`
- **top q120:** ` those who participated⟦ in⟧ scientific meetings/se` (7.68); ` initially directed to⟦ hal⟧ting any acute` (7.10); ` office, to⟦ do⟧ some construction.` (7.04)
- **top k120:** ` you want to⟪ remote⟫ into.⏎⏎` (5.37); ` reference point for⟪ forecasting⟫? http://` (5.28); ` The norm for⟪ farming⟫ fish is very` (5.19)
- **top events:** ` victim of⟦ over⟧fitting` → ` use con⟪fluence⟫ of direction` (A=0.20, A0=0.00); ` where there⟦'s⟧ demand;` → ` about where⟪ growth⟫--both` (A=0.23, A0=0.01); ` directed to⟦ hal⟧ting any` → `ivary⟪ flow⟫ gives rise` (A=0.20, A0=0.00)

### [TOP#4 · DIAG +] L19 h1 (kv0) `q162 → k162` | `B=+0.484` | work=0.02% | `q_rate=0.98`, `k_rate=0.41`
- **top q162:** ` you answer those⟦ question⟧ you should most` (9.02); ` higher your bid⟦,⟧ the higher your` (8.48); ` American states immediately⟦ called⟧ an emergency meeting` (8.29)
- **top k162:** ` the company.⟪ Guillermo⟫’s first found` (7.97); ` Clomid;⟪ So⟫ya Isofl` (7.08); `. I called⟪ Haag⟫ and Sons in` (6.21)
- **top events:** ` be substantial⟦ and⟧ in addition` → ` Unfortunately,⟪ Guillermo⟫’s exclusively` (A=0.15, A0=0.00); ` Alzheimer’s⟦,⟧ Tyler and` → ` characters,⟪ Tyler⟫ and the` (A=0.35, A0=0.01); ` healthy weight⟦,⟧ yet in` → `,” said⟪ Moses⟫.Many of` (A=0.25, A0=0.00)

### [TOP#5 · DIAG +] L19 h1 (kv0) `q232 → k232` | `B=+0.750` | work=0.02% | `q_rate=0.99`, `k_rate=0.39`
- **top q232:** ` fields; in⟦ this⟧ case, data` (8.09); ` it’s a⟦ funny⟧ sort of independence` (8.08); ` the minority in⟦ this⟧ situation! Don` (8.07)
- **top k232:** ` of the same⟪ game⟫ from other members` (8.17); ` items on that⟪ Server⟫.⏎⏎Thanks` (8.00); `, other similar⟪ ads⟫, and other` (7.93)
- **top events:** ` doubtless⟦ varies⟧ in relation` → ` all living⟪ organisms⟫ are related` (A=0.29, A0=0.04); ` minority in⟦ this⟧ situation!` → `with this⟪ genre⟫ right now` (A=0.20, A0=0.02); ` living with⟦ the⟧ profession.` → ` prefers a⟪ profession⟫, is` (A=0.63, A0=0.00)

### [TOP#6 · DIAG +] L19 h1 (kv0) `q57 → k57` | `B=+0.543` | work=0.02% | `q_rate=0.99`, `k_rate=0.42`
- **top q57:** ` week after Cycl⟦one⟧ Nargis` (7.21); ` May 2⟦0⟧08,` (7.05); `, but I⟦ enjoyed⟧ the movie that` (7.00)
- **top k57:** ` Chuck E.⟪ Cheese⟫'s is more` (5.94); ` some the Harry⟪ Potter⟫ films’ most` (5.74); ` just says Harry⟪ Potter⟫, but I` (5.46)
- **top events:** `the natural⟦ Cl⟧omid,”` → ` natural cl⟪omid⟫ but not` (A=0.66, A0=0.00); ` Chuck E⟦.⟧ Cheese's` → ` like Chuck⟪ E⟫. Cheese` (A=0.39, A0=0.02); `uelan⟦ President⟧ Chavez is` → `Venez⟪uel⟫an President` (A=0.50, A0=0.00)

### [CROSS#1 · CROSS −] L19 h7 (kv1) `q129 → k243` | `B=-0.375` | work=0.01% | `q_rate=0.98`, `k_rate=0.49`
- **top q129:** `8, as⟦ the⟧ scientists wrote in` (11.66); ` disease.” While⟦ the⟧ fear of eating` (11.45); ` the site.⟦ The⟧ videos can be` (11.33)
- **top k243:** ` your potential or⟪ in⟫ case you are` (6.52); ` 5.⟪ F⟫ails toha` (6.47); `-backcasting-and⟪-d⟫ifference-forecast` (6.36)
- **top events:** ` to fill⟦ all⟧ the character` → ` all the⟪ ends⟫ and reflective` (A=0.82, A0=0.00); ` values,⟦ but⟧ this finding` → ` nurses,⟪ those⟫ usually working` (A=0.32, A0=0.00); ` They say⟦ the⟧ earlier in` → `    And⟪ days⟫ you take` (A=0.08, A0=0.00)

### [CROSS#2 · CROSS −] L19 h3 (kv0) `q89 → k120` | `B=-0.238` | work=0.01% | `q_rate=0.99`, `k_rate=0.42`
- **top q89:** ` Police formatt⟦ings⟧ cover letter y` (8.30); ` of the term⟦ "⟧back casting"...` (7.96); `007⟦;⟧13(` (7.87)
- **top k120:** ` you want to⟪ remote⟫ into.⏎⏎` (5.37); ` reference point for⟪ forecasting⟫? http://` (5.28); ` The norm for⟪ farming⟫ fish is very` (5.19)
- **top events:** ` do you⟦ see⟧ growth happening` → ` about where⟪ growth⟫--both` (A=0.09, A0=0.01); ` the Uran⟦us⟧ transit.` → ` Uranus⟪ transit⟫. When` (A=0.15, A0=0.00); `ia coli⟦ Cluster⟧ Evaluation.` → ` coli Cluster⟪ Evaluation⟫⏎⏎C` (A=0.26, A0=0.04)

### [CROSS#3 · CROSS −] L19 h0 (kv0) `q151 → k110` | `B=-0.328` | work=0.01% | `q_rate=0.99`, `k_rate=0.44`
- **top q151:** ` out?⏎⟦no⟧ reactions⏎⏎comments` (8.26); ` it up with⟦ the⟧ frame, and` (8.23); ` tell me where⟦ my⟧ baby went?` (8.17)
- **top k110:** ` the UK (⟪r⟫UK).⏎⏎` (5.81); `The shy,⟪ book⟫ nerd character haha` (4.96); ` 3rd⟪ paper⟫ of the O` (4.92)
- **top events:** ` Store Concepts⟦ Paper⟧ Sonora` → ` Concepts Paper⟪ FIN⟫ 5` (A=0.43, A0=0.13); ` EXP PS⟦Y⟧ Princes` → ` PSY⟪ Res⟫idences We` (A=0.49, A0=0.00); `, even⟦ if⟧ genetic similarity` → ` Second,⟪ definitive⟫ assessment of` (A=0.08, A0=0.01)

### [CROSS#4 · CROSS −] L19 h1 (kv0) `q226 → k2` | `B=-0.182` | work=0.01% | `q_rate=0.99`, `k_rate=0.42`
- **top q226:** ` its own domestic⟦ and⟧ foreign policy while` (7.12); ` less-known,⟦ and⟧ almost unknown⏎` (6.87); `acticality and⟦ expense⟧ of better performing` (6.62)
- **top k2:** ` Surgery | Sal⟪iv⟫ary Gland` (8.09); ` norm for farming⟪ fish⟫ is very harmful` (7.26); ` place in the⟪ furniture⟫ Industry changes would` (6.84)
- **top events:** ` Contributing⟦ to⟧ Crimes Against` → ` guide addresses⟪ tourist⟫ crime,` (A=0.26, A0=0.00); ` escape of⟦ far⟧med fish` → ` for farming⟪ fish⟫ is very` (A=0.20, A0=0.00); ` get down⟦ to⟧ why eggs` → ` whites in⟪ cocktail⟫ recipes⏎⏎` (A=0.12, A0=0.00)

## Layer 23

### [TOP#1 · DIAG +] L23 h6 (kv1) `q121 → k121` | `B=+0.898` | work=0.02% | `q_rate=0.95`, `k_rate=0.44`
- **top q121:** ` system to study⟦ proteins⟧ and protein complexes` (8.97); `After the six⟦ holes⟧ were drilled,` (8.43); ` Contributing to⟦ Crimes⟧ Against Tourists` (8.42)
- **top k121:** ` determine whether isol⟪ates⟫ are sufficiently closely` (7.99); ` observing dynamics of⟪ proteins⟫ and protein complexes` (7.92); ` removal. Most⟪ stones⟫ can be successfully` (7.50)
- **top events:** ` to study⟦ proteins⟧ and protein` → ` to study⟪ proteins⟫ and protein` (A=0.76, A0=0.00); ` whether isol⟦ates⟧ are sufficiently` → ` whether isol⟪ates⟫ are sufficiently` (A=0.77, A0=0.00); ` the six⟦ holes⟧ were drilled` → ` the six⟪ holes⟫ were drilled` (A=0.67, A0=0.00)

### [TOP#2 · DIAG +] L23 h6 (kv1) `q218 → k218` | `B=+0.723` | work=0.02% | `q_rate=0.92`, `k_rate=0.41`
- **top q218:** ` character haha.⟦ The⟧ female who is` (10.39); ` Union that includes⟦ the⟧ Pound, so` (10.26); `⏎⏎The reason⟦ the⟧ egg was removed` (10.13)
- **top k218:** `rd paper of⟪ the⟫ Oviatt` (8.94); ` from it.⟪ The⟫ general consensus should` (8.50); `. Louis.⟪ The⟫ different counties and` (8.21)
- **top events:** ` it.⟦ The⟧ general consensus` → ` it.⟪ The⟫ general consensus` (A=0.57, A0=0.00); ` haha.⟦ The⟧ female who` → ` haha.⟪ The⟫ female who` (A=0.64, A0=0.00); `.⏎⏎⟦The⟧ only way` → `.⏎⏎⟪The⟫ only way` (A=0.87, A0=0.00)

### [TOP#3 · DIAG +] L23 h2 (kv0) `q175 → k175` | `B=+0.754` | work=0.02% | `q_rate=0.84`, `k_rate=0.48`
- **top q175:** `⏎⏎The overview⟦ fields⟧ are:⏎⏎` (10.44); ` definitely along this⟦ lines⟧.⏎⏎   ` (9.55); `’s a funny⟦ sort⟧ of independence that` (9.37)
- **top k175:** ` in the same⟪ time⟫ frame, they` (7.66); ` mess of a⟪ paragraph⟫ found here,` (7.39); ` definitely along this⟪ lines⟫.⏎⏎   ` (7.37)
- **top events:** ` along this⟦ lines⟧.⏎⏎` → ` along this⟪ lines⟫.⏎⏎` (A=1.00, A0=0.00); ` of a⟦ paragraph⟧ found here` → ` of a⟪ paragraph⟫ found here` (A=0.99, A0=0.00); ` is the⟦ perspective⟧ of a` → ` is the⟪ perspective⟫ of a` (A=0.99, A0=0.00)

### [TOP#4 · DIAG +] L23 h2 (kv0) `q213 → k213` | `B=+0.613` | work=0.02% | `q_rate=0.90`, `k_rate=0.46`
- **top q213:** ` the league will⟦ transform⟧ them into quasi` (10.65); `andsons2⟦ prevent⟧ the escape of` (9.78); `“This rendering technology⟦ allows⟧ us to see` (9.75)
- **top k213:** ` tourists that may⟪ call⟫ for separate analyses` (8.70); ` Jupiter transit can⟪ bring⟫ you blessings of` (8.65); ` are meant to⟪ evoke⟫ the original arcade` (8.58)
- **top events:** ` transit can⟦ bring⟧ you blessings` → ` transit can⟪ bring⟫ you blessings` (A=0.95, A0=0.00); ` league will⟦ transform⟧ them into` → ` league will⟪ transform⟫ them into` (A=0.99, A0=0.00); ` meant to⟦ evoke⟧ the original` → ` meant to⟪ evoke⟫ the original` (A=0.98, A0=0.00)

### [TOP#5 · DIAG +] L23 h2 (kv0) `q114 → k114` | `B=+0.754` | work=0.02% | `q_rate=0.75`, `k_rate=0.45`
- **top q114:** `ton's chore⟦a⟧⏎⏎Almost Unknown` (10.19); ` and a research⟦ paper⟧⏎⏎Sarat` (9.18); `1 Guillermo Furniture⟦ Store⟧ Concepts Paper Son` (8.95)
- **top k114:** ` in a social⟪ club⟫. And there` (7.37); ` to the cocktail⟪ world⟫.⏎⏎The` (6.56); `1 Guillermo Furniture⟪ Store⟫ Concepts Paper Son` (6.38)
- **top events:** ` a social⟦ club⟧. And` → ` a social⟪ club⟫. And` (A=0.99, A0=0.00); `'s chore⟦a⟧⏎⏎Almost` → `'s chore⟪a⟫⏎⏎Almost` (A=0.99, A0=0.00); ` of medical⟦ care⟧. Consulting` → ` of medical⟪ care⟫. Consulting` (A=0.97, A0=0.00)

### [TOP#6 · DIAG +] L23 h6 (kv1) `q0 → k0` | `B=+0.574` | work=0.02% | `q_rate=0.93`, `k_rate=0.41`
- **top q0:** ` on your ads⟦.⟧ In fact,` (9.84); ` of the gland⟦.⟧ Gentle massages over` (9.83); ` for their money⟦.⟧ That’s the` (9.47)
- **top k0:** ` auto-set button⟪.⟫⏎Area/` (8.29); ` the furniture market⟪.⟫ The third potential` (8.19); ` post, honestly⟪.⟫ Basically, it` (8.15)
- **top events:** ` furniture market⟦.⟧ The third` → ` furniture market⟪.⟫ The third` (A=0.41, A0=0.00); `-day living⟦.⟧⏎⏎Now` → `-day living⟪.⟫⏎⏎Now` (A=0.45, A0=0.00); `, honestly⟦.⟧ Basically,` → `, honestly⟪.⟫ Basically,` (A=0.90, A0=0.00)

### [CROSS#1 · CROSS −] L23 h6 (kv1) `q33 → k105` | `B=-0.385` | work=0.01% | `q_rate=0.98`, `k_rate=0.50`
- **top q33:** ` hand out all⟦ donated⟧ supplies on its` (8.85); ` those who chose⟦ the⟧ profession, those` (8.50); ` fish on pel⟦leted⟧ feed made with` (8.35)
- **top k105:** ` let me just⟪ tell⟫ you it was` (8.01); ` No one would⟪ argue⟫ anyplace in` (7.23); ` I would be⟪ forced⟫ to admit that` (6.93)
- **top events:** ` forced to⟦ admit⟧ that of` → ` forced to⟪ admit⟫ that of` (A=0.99, A0=0.00); ` experience as⟦ indicating⟧ that,` → ` experience as⟪ indicating⟫ that,` (A=0.88, A0=0.00); `- t⟦ifying⟧ with and` → `- t⟪ifying⟫ with and` (A=0.99, A0=0.00)

### [CROSS#2 · CROSS −] L23 h2 (kv0) `q152 → k61` | `B=-0.447` | work=0.01% | `q_rate=0.88`, `k_rate=0.51`
- **top q152:** ` writers. New⟦,⟧ the knowledge industry` (10.86); ` adorable 8⟦bit⟧ mushrooms and set` (10.44); `.⏎⏎Low⟦ Ad⟧ Rank⏎⏎So` (10.28)
- **top k61:** ` deep topic,⟪ and⟫ I'll go` (6.52); ` IP address,⟪ which⟫ isn't very` (5.95); ` improve specificity,⟪ thereby⟫ avoiding fruitless` (5.75)
- **top events:** ` of non⟦-functional⟧ proteins etc` → ` of non⟪-functional⟫ proteins etc` (A=0.97, A0=0.00); `, even⟦ if⟧ genetic similarity` → `, even⟪ if⟫ genetic similarity` (A=0.96, A0=0.00); `, heavily⟦ armed⟧ soldiers from` → `, heavily⟪ armed⟫ soldiers from` (A=0.99, A0=0.00)

### [CROSS#3 · CROSS −] L23 h2 (kv0) `q130 → k35` | `B=-0.578` | work=0.01% | `q_rate=0.81`, `k_rate=0.51`
- **top q130:** `.⏎4⟦.⟧ Nominate ` (11.45); ` is Dead?⟦⏎⏎⟧Yes, though` (10.15); `"One vote of⟦ '⟧No' will` (10.10)
- **top k35:** `ia Pyrol⟪uria⟫⏎Wilson's` (6.07); ` birch vene⟪er⟫ is a cavity` (6.06); ` so I'll⟪ extract⟫ them in a` (5.83)
- **top events:** ` believed to⟦ have⟧ a "` → ` believed to⟪ have⟫ a "` (A=0.99, A0=0.00); `, information⟦ about⟧ every type` → `, information⟪ about⟫ every type` (A=0.95, A0=0.00); `⏎4⟦.⟧ Nominate` → `⏎4⟪.⟫ Nominate` (A=0.96, A0=0.00)

### [CROSS#4 · CROSS −] L23 h2 (kv0) `q30 → k206` | `B=-0.516` | work=0.01% | `q_rate=0.75`, `k_rate=0.50`
- **top q30:** ` Molecular Biology II⟦⏎⏎⟧MOL2` (12.63); `⏎⏎  •⟦ I⟧'m currently taking` (12.19); ` some bad publicity⟦.⟧ At some point` (11.53)
- **top k206:** `...then use⟪ this⟫ day as starting` (8.04); ` to pay its⟪ share⟫.⏎⏎Beyond` (6.84); `591⟪.html⟫}, eprint` (6.40)
- **top events:** `⏎ ⟦ •⟧ First,` → `⏎ ⟪ •⟫ First,` (A=0.99, A0=0.00); `  •⟦ I⟧'m currently` → `  •⟪ I⟫'m currently` (A=0.97, A0=0.00); `Background:⟦ A⟧ professional is` → `Background:⟪ A⟫ professional is` (A=0.99, A0=0.00)

