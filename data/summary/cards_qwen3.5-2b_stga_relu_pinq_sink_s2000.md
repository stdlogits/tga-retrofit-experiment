# sTGA Edge & Neuron Cards: Qwen/Qwen3.5-2B — `stga_relu_pinq_sink_s2000`

Config: `bilinear=True`, `pin_q=True`, `b_sink=True`, `act=relu`, `qk_ica=False` (32 held-out docs, skip=16; pos 0 excluded from non-sink event display).

*(S/R lenses unavailable: [Errno 2] No such file or directory: '/home/jobe/Work/neuron-lens/data/token_counts-qwen3.5-2b.pt')*

## Layer 3

### [TOP#1 · CROSS +] L3 h6 (kv1) `q41 → k175` | `B=+0.977` | work=0.03% | `q_rate=0.60`, `k_rate=0.43`
- **top q41:** ` with the frame⟦,⟧ and dropped in` (15.39); ` brain abnormalities,⟦ however⟧ we haven’t` (14.54); ` then your people⟦,⟧ job, or` (14.18)
- **top k175:** ` choices its residents⟪ are⟫ less healthy than` (3.63); ` to neurological science⟪ by⟫ showing us the` (3.61); ` IDW Games⟪ for⟫ the Board Game` (3.57)
- **top events:** ` person,⟦ or⟧ participating in` → ` nutritionist⟪,⟫ either by` (A=0.32, A0=0.00); ` your people⟦,⟧ job,` → ` you are⟪ ignoring⟫ the interior` (A=0.21, A0=0.00); ` entity,⟦ but⟧ the NFL` → ` Stadium Authority⟪ actually⟫ is a` (A=0.25, A0=0.00)

### [TOP#2 · DIAG +] L3 h7 (kv1) `q188 → k188` | `B=+0.848` | work=0.02% | `q_rate=0.43`, `k_rate=0.43`
- **top q188:** `14⏎⏎⟦S⟧isterhood of` (14.52); `5 years (⟦S⟧chorr ` (14.28); ` biogenesis in⟦ S⟧. cerevis` (14.08)
- **top k188:** ` that was surre⟪pt⟫itiously recorded` (6.98); ` a form of⟪ sy⟫philis which` (6.79); ` are flips,⟪ s⟫ours and eg` (6.73)
- **top events:** ` years (⟦S⟧chorr` → ` paper⏎⏎⟪S⟫aratoga` (A=0.32, A0=0.00); `ogenesis in⟦ S⟧. cere` → `ogenesis in⟪ S⟫. cere` (A=0.72, A0=0.01); ` therapy⏎⟦Ser⟧otonin imbalance` → ` excess⏎⟪Ser⟫ine excess` (A=0.57, A0=0.00)

### [TOP#3 · DIAG +] L3 h7 (kv1) `q60 → k60` | `B=+0.949` | work=0.02% | `q_rate=0.44`, `k_rate=0.52`
- **top q60:** `omotor epilepsy⏎⟦C⟧erebral allergy` (15.51); ` cocktail.⏎⏎⟦C⟧ocktails like` (15.17); `40⏎⏎⟦C⟧ubby inspiration⏎⏎` (15.08)
- **top k60:** `⏎Chronic⟪ Candid⟫a infection⏎` (7.30); `er is a⟪ cavity⟫ filled with with` (6.52); ` feels like a⟪ col⟫ic. Most` (6.23)
- **top events:** ` This mush⟦ c⟧logged the` → ` is a⟪ cavity⟫ filled with` (A=0.68, A0=0.00); `.⏎⏎⟦C⟧ocktails` → ` Whites and⟪ Cock⟫tails⏎⏎` (A=0.27, A0=0.00); `Chronic⟦ Candid⟧a infection` → `Chronic⟪ Candid⟫a infection` (A=0.89, A0=0.00)

### [TOP#4 · DIAG +] L3 h7 (kv1) `q119 → k119` | `B=+0.934` | work=0.02% | `q_rate=0.45`, `k_rate=0.47`
- **top q119:** `0X},⟦ e⟧issn =` (15.10); `visiae.⟦ e⟧LIFE.` (13.83); `.⏎⏎⏎Is⟦ e⟧-learning caught in` (13.33)
- **top k119:** `visiae.⟪ e⟫LIFE.` (6.79); `0X},⟪ e⟫issn =` (6.73); `⏎Psychomotor⟪ epilepsy⟫⏎Cere` (6.43)
- **top events:** `X},⟦ e⟧issn` → `X},⟪ e⟫issn` (A=0.88, A0=0.01); `iae.⟦ e⟧LIFE` → `iae.⟪ e⟫LIFE` (A=0.55, A0=0.01); `⏎⏎⏎Is⟦ e⟧-learning caught` → `izing about⟪ e⟫-learning we` (A=0.34, A0=0.00)

### [TOP#5 · DIAG +] L3 h7 (kv1) `q94 → k94` | `B=+0.895` | work=0.02% | `q_rate=0.42`, `k_rate=0.51`
- **top q94:** `-backcasting-and⟦-d⟧ifference-forecast` (15.50); ` N T +⟦ D⟧ E S I` (15.28); `Almost Unknown⏎⟦D⟧opamine excess` (14.66)
- **top k94:** ` Unknown⏎D⟪op⟫amine excess⏎` (7.37); `-backcasting-and⟪-d⟫ifference-forecast` (7.01); ` swollen.⏎⏎⟪Di⟫agnosis of the` (7.01)
- **top events:** `)⏎⟦D⟧ementia par` → `⏎D⟪op⟫amine excess` (A=0.22, A0=0.00); ` had my⟦ dd⟧ on cl` → ` had my⟪ dd⟫ on cl` (A=0.78, A0=0.01); `.⏎⏎⟦Di⟧agnosis of` → `.⏎⏎⟪Di⟫agnosis of` (A=0.78, A0=0.01)

### [TOP#6 · DIAG +] L3 h7 (kv1) `q67 → k67` | `B=+0.871` | work=0.02% | `q_rate=0.43`, `k_rate=0.49`
- **top q67:** `ine excess⏎⟦P⟧rolactin` (15.05); ` values scale (⟦P⟧VS). Results` (12.96); ` base will support⟦ P⟧3 surveillance and` (12.02)
- **top k67:** ` excess⏎P⟪rol⟫actin excess` (7.12); ` India is pre⟪poster⟫ous. First` (6.99); ` house pre and⟪ post⟫ party, and` (6.55)
- **top events:** `.⏎⏎⟦P⟧ellagra` → ` C.⟪ Pfe⟫iffer,` (A=0.27, A0=0.00); ` insignificant (⟦P⟧ > ` → ` scale (⟪P⟫VS).` (A=0.46, A0=0.00); ` like the⟦ P⟧isco Sour` → ` like the⟪ P⟫isco Sour` (A=0.79, A0=0.01)

### [CROSS#2 · CROSS +] L3 h6 (kv1) `q239 → k13` | `B=+0.898` | work=0.02% | `q_rate=0.55`, `k_rate=0.56`
- **top q239:** ` in this case⟦,⟧ data provider is` (10.59); ` could be wrong⟦,⟧ but I wouldn` (10.31); ` to be blunt⟦,⟧ whatever you can` (10.01)
- **top k13:** ` and those services⟪ are⟫ not normally covered` (4.71); ` this case,⟪ data⟫ provider is not` (4.33); ` bet on it⟪ if⟫ it was a` (4.20)
- **top events:** ` be wrong⟦,⟧ but I` → ` could be⟪ wrong⟫, but` (A=0.30, A0=0.00); ` those services⟦ are⟧ not normally` → ` and those⟪ services⟫ are not` (A=0.60, A0=0.00); `00⟦)⟧ or slipping` → ` storm-related⟪ (⟫1 in` (A=0.82, A0=0.00)

### [CROSS#3 · CROSS +] L3 h6 (kv1) `q41 → k134` | `B=+0.406` | work=0.02% | `q_rate=0.60`, `k_rate=0.59`
- **top q41:** ` with the frame⟦,⟧ and dropped in` (15.39); ` brain abnormalities,⟦ however⟧ we haven’t` (14.54); ` then your people⟦,⟧ job, or` (14.18)
- **top k134:** ` {http://⟪www⟫.jhpr` (3.61); `share|im⟪prove⟫ this answer⏎⏎` (3.53); ` removal. Most⟪ stones⟫ can be successfully` (3.31)
- **top events:** `h Nap⟦pe⟧ Number:` → `h Nap⟪pe⟫ Number:` (A=0.39, A0=0.00); `ripsy⟦ before⟧ endoscopic` → ` first broken⟪ into⟫ smaller pieces` (A=0.49, A0=0.00); ` the frame⟦,⟧ and dropped` → `, lined⟪ it⟫ up with` (A=0.18, A0=0.00)

### [CROSS#4 · CROSS +] L3 h3 (kv0) `q47 → k253` | `B=+0.555` | work=0.02% | `q_rate=0.60`, `k_rate=0.51`
- **top q47:** ` with the frame⟦,⟧ and dropped in` (11.27); ` nerd character haha⟦.⟧ The female who` (11.04); `389⟦ although⟧ you can change` (10.70)
- **top k253:** ` new proteins,⟪ ch⟫aperone-mediated` (4.44); ` than those of⟪ many⟫ other lands (` (4.03); ` gland duct with⟪ the⟫ rest being in` (4.02)
- **top events:** ` phone or⟦ in⟧ person,` → `, either⟪ by⟫ phone or` (A=0.45, A0=0.00); ` to navigate⟦,⟧ what information` → ` measure of⟪ how⟫ easy your` (A=0.16, A0=0.00); ` the Pound⟦,⟧ so why` → ` Union that⟪ includes⟫ the Pound` (A=0.49, A0=0.00)

#### Top `b_sink` key targets (L3)
- h6 (kv1) `k134` | `b_sink=+4.484` | `k_rate=0.59` | 
- h3 (kv0) `k141` | `b_sink=+3.247` | `k_rate=0.58` | 
- h0 (kv0) `k141` | `b_sink=+3.343` | `k_rate=0.58` | 

## Layer 7

### [TOP#1 · CROSS +] L7 h5 (kv1) `q114 → k78` | `B=+1.102` | work=0.03% | `q_rate=0.55`, `k_rate=0.45`
- **top q114:** `/seminars⟦,⟧ and become members` (19.71); ` of videos for⟦ vets⟧, and put` (17.26); ` and those services⟦ are⟧ not normally covered` (17.01)
- **top k78:** `1, ⟪2⟫015` (3.83); `, babe,⟪ I⟫’m so afraid` (3.39); `.....how can⟪ i⟫ do this?` (3.17)
- **top events:** ` be wrong⟦,⟧ but I` → ` be wrong⟪,⟫ but I` (A=0.20, A0=0.04); `adine⟦,⟧ anti-v` → `feron⟪,⟫ amant` (A=0.36, A0=0.01); ` those services⟦ are⟧ not normally` → ` can be⟪ expensive⟫, and` (A=0.30, A0=0.01)

### [TOP#2 · DIAG +] L7 h7 (kv1) `q135 → k135` | `B=+0.992` | work=0.02% | `q_rate=0.43`, `k_rate=0.45`
- **top q135:** `, called James⟦ St⟧ains, and` (13.26); `.⏎⏎Alex⟦ Sal⟧mond argues that` (12.76); `Causes of⟦ Sch⟧izophrenia –` (12.44)
- **top k135:** ` Any ⟪s⟫uggestions send` (7.40); ` Sunoco and⟪ Sus⟫ser have fueled` (7.13); `ysis therapy⏎⟪Ser⟫otonin imbalance⏎` (6.91)
- **top events:** `⏎⏎Alex⟦ Sal⟧mond argues` → ` between Alex⟪ Sal⟫mond and` (A=0.96, A0=0.01); `uses of⟦ Sch⟧izophrenia` → ` of “⟪Sch⟫izophrenia` (A=0.63, A0=0.02); ` called James⟦ St⟧ains,` → ` called James⟪ St⟫ains,` (A=0.57, A0=0.22)

### [TOP#3 · DIAG +] L7 h7 (kv1) `q112 → k112` | `B=+1.039` | work=0.02% | `q_rate=0.43`, `k_rate=0.47`
- **top q112:** `Jim Fisher (⟦C⟧SP Daily News` (14.54); `testing and Back⟦C⟧asting are entirely` (13.42); ` Cluster Evaluation⏎⏎⟦C⟧ite This Article` (13.32)
- **top k112:** ` aircraft, and⟪ C⟫17 military` (7.85); `, Regulations and⟪ Comp⟫artmentalization⏎⏎` (7.82); ` Normal by Courtney⟪ C⟫. Stevens.` (7.23)
- **top events:** `, and⟦ C⟧17` → `, and⟪ C⟫17` (A=0.81, A0=0.08); ` by Courtney⟦ C⟧. Stevens` → ` by Courtney⟪ C⟫. Stevens` (A=0.82, A0=0.14); ` late Carl⟦ C⟧. Pfe` → ` late Carl⟪ C⟫. Pfe` (A=0.77, A0=0.13)

### [TOP#4 · DIAG +] L7 h7 (kv1) `q66 → k66` | `B=+0.922` | work=0.02% | `q_rate=0.45`, `k_rate=0.43`
- **top q66:** `The GALANT⟦ A⟧-leg can reach` (11.95); ` BY TYLER⟦ AR⟧D/CAT` (11.53); `.⏎⏎Low⟦ Ad⟧ Rank⏎⏎So` (10.77)
- **top k66:** `⏎⏎Aye⟪ A⟫ye Mar,` (7.69); ` the Factors Which⟪ A⟫ffect Them:` (7.65); `12:⟪4⟫2⏎never` (7.57)
- **top events:** ` TYLER⟦ AR⟧D/C` → `, Tyler⟪ Ard⟫ and the` (A=0.82, A0=0.05); ` GALANT⟦ A⟧-leg can` → ` this adjustable⟪ A⟫-Frame` (A=0.47, A0=0.07); `mond and⟦ A⟧listair` → `mond and⟪ A⟫listair` (A=0.81, A0=0.10)

### [TOP#5 · DIAG +] L7 h7 (kv1) `q229 → k229` | `B=+1.008` | work=0.02% | `q_rate=0.45`, `k_rate=0.52`
- **top q229:** ` values scale (⟦P⟧VS). Results` (15.14); ` paralysis.⏎⏎⟦P⟧ellagra:` (13.84); `⏎⏎By William⟦ Pe⟧acock, Es` (12.73)
- **top k229:** ` values scale (⟪P⟫VS). Results` (7.77); `ine excess⏎⟪P⟫rolactin` (7.54); ` base will support⟪ P⟫3 surveillance and` (7.13)
- **top events:** ` scale (⟦P⟧VS).` → ` scale (⟪P⟫VS).` (A=0.58, A0=0.12); `.⏎⏎⟦P⟧ellagra` → ` excess⏎⟪P⟫rolact` (A=0.35, A0=0.03); `By William⟦ Pe⟧acock,` → `By William⟪ Pe⟫acock,` (A=0.83, A0=0.14)

### [TOP#6 · DIAG +] L7 h7 (kv1) `q219 → k219` | `B=+0.660` | work=0.01% | `q_rate=0.55`, `k_rate=0.55`
- **top q219:** ` Ad rank is⟦ calculated⟧ using:⏎⏎` (9.81); ` of the limited⟦ accuracy⟧ and resolving power` (9.76); `New research is⟦ quant⟧ifying the rate` (9.68)
- **top k219:** ` > 0⟪.⟫05).` (6.56); ` weigh and balance⟪ the⟫ transits to` (6.29); ` a fair comparison⟪ I⟫ spent a little` (6.28)
- **top events:** ` by an⟦ analytical⟧ approach to` → ` be an⟪ analysis⟫ of the` (A=0.60, A0=0.05); ` Turkey.⟦ Data⟧ was collected` → ` Turkey.⟪ Data⟫ was collected` (A=0.85, A0=0.09); ` leading science⟦ authority⟧ for managing` → ` leading science⟪ authority⟫ for managing` (A=0.78, A0=0.09)

### [CROSS#2 · CROSS +] L7 h5 (kv1) `q114 → k131` | `B=+0.309` | work=0.01% | `q_rate=0.55`, `k_rate=0.56`
- **top q114:** `/seminars⟦,⟧ and become members` (19.71); ` of videos for⟦ vets⟧, and put` (17.26); ` and those services⟦ are⟧ not normally covered` (17.01)
- **top k131:** `'s a measure⟪ of⟫ how easy your` (4.02); ` otherwise missed.⟪⏎⏎⟫“This really makes` (3.94); ` were drilled,⟪ I⟫ set up the` (3.94)
- **top events:** `.⏎⏎⟦“These⟧ tools could` → `.⏎⏎⟪“This⟫ really makes` (A=0.18, A0=0.03); ` those services⟦ are⟧ not normally` → ` can be⟪ expensive⟫, and` (A=0.30, A0=0.01); ` presents,⟦ and⟧ whether or` → ` navigate,⟪ what⟫ information it` (A=0.17, A0=0.03)

### [CROSS#3 · CROSS +] L7 h5 (kv1) `q72 → k44` | `B=+0.566` | work=0.01% | `q_rate=0.50`, `k_rate=0.50`
- **top q72:** `-and-difference⟦-⟧forecasting/` (15.86); `minars,⟦ and⟧ become members of` (15.80); `antadine⟦,⟧ anti-viral` (13.61)
- **top k44:** `Serotonin imbalance⟪⏎⟫Leucine` (5.44); ` of professional associations⟪.⟫}, keywords =` (5.27); ` starting reference point⟪ for⟫ forecasting? http` (4.64)
- **top events:** `idine imbalance⟦⏎⟧Interfer` → `in excess⟪⏎⟫Dial` (A=0.24, A0=0.00); `ars,⟦ and⟧ become members` → ` scientific knowledge⟪,⟫ participate in` (A=0.27, A0=0.00); ` those services⟦ are⟧ not normally` → ` can be⟪ expensive⟫, and` (A=0.30, A0=0.01)

### [CROSS#4 · CROSS +] L7 h5 (kv1) `q114 → k185` | `B=+0.281` | work=0.01% | `q_rate=0.55`, `k_rate=0.56`
- **top q114:** `/seminars⟦,⟧ and become members` (19.71); ` of videos for⟦ vets⟧, and put` (17.26); ` and those services⟦ are⟧ not normally covered` (17.01)
- **top k185:** ` {http://⟪www⟫.jhpr` (4.81); `3 at ⟪1⟫2:4` (4.14); ` are used through⟪ the⟫ working channels.` (3.83)
- **top events:** `minars⟦,⟧ and become` → ` scientific knowledge⟪,⟫ participate in` (A=0.46, A0=0.00); ` of Guillermo⟦’s⟧ competitors currently` → ` of Guillermo⟪’s⟫ distributors.` (A=0.70, A0=0.01); ` dropped in⟦ each⟧ of` → ` dropped in⟪ each⟫ of` (A=0.21, A0=0.01)

#### Top `b_sink` key targets (L7)
- h1 (kv0) `k116` | `b_sink=+2.167` | `k_rate=0.46` | 
- h2 (kv0) `k116` | `b_sink=+2.809` | `k_rate=0.46` | 
- h7 (kv1) `k38` | `b_sink=+2.207` | `k_rate=0.49` | 

## Layer 11

### [TOP#1 · DIAG +] L11 h1 (kv0) `q145 → k145` | `B=+0.672` | work=0.01% | `q_rate=0.52`, `k_rate=0.50`
- **top q145:** `50-foot⟦ hook⟧-and-line boats` (18.88); ` formatting cover letter⟦ and⟧ more billy` (17.63); ` Program landing at⟦ Yang⟧on's airport` (17.25)
- **top k145:** `omid (if⟪ I⟫ make Sense)` (5.32); ` over.⏎⏎⟪After⟫ centereing` (5.23); `. John Haag⟪ has⟫ been in the` (5.19)
- **top events:** ` landing at⟦ Yang⟧on's` → `YANG⟪ON⟫, Myanmar` (A=0.98, A0=0.00); ` toha⟦ag⟧andsons` → ` Haag and⟪ Sons⟫⏎⏎Making` (A=0.53, A0=0.00); ` incredible clarity⟦⏎⏎⟧“This rendering` → ` before⏎⏎⟪Tyler⟫, a` (A=0.85, A0=0.00)

### [TOP#2 · DIAG +] L11 h4 (kv1) `q242 → k242` | `B=+0.482` | work=0.01% | `q_rate=0.47`, `k_rate=0.42`
- **top q242:** ` soybeans and⟦ the⟧ waste products of` (14.03); ` or poor absorption⟦ of⟧ the vitamin.` (11.74); ` that the price⟦ of⟧ medical and administrative` (11.54)
- **top k242:** `.g., Algebra⟪ I⟫).⏎Dates` (5.49); ` such as GMO⟪ soy⟫beans and the` (5.22); `, bid/⟪ask⟫ vs. trades` (5.22)
- **top events:** `beans and⟦ the⟧ waste products` → ` such as⟪ GMO⟫ soybeans` (A=0.28, A0=0.01); ` rice and⟦ oil⟧ were being` → ` rice and⟪ oil⟫ were being` (A=0.66, A0=0.04); ` cost of⟦ drugs⟧, procedures` → ` cost of⟪ drugs⟫, procedures` (A=0.77, A0=0.04)

### [TOP#3 · DIAG +] L11 h3 (kv0) `q150 → k150` | `B=+0.461` | work=0.01% | `q_rate=0.50`, `k_rate=0.45`
- **top q150:** ` U R A⟦ N⟧ T D E` (14.31); `will occur in⟦ the⟧ coming months.` (12.98); `must keep millions⟦ of⟧ protein molecules properly` (12.91)
- **top k150:** ` site. The⟪ videos⟫ can be too` (6.73); `Ritualized⟪ sexual⟫ antics don't` (6.71); ` fish. While⟪ fish⟫ farming can absolutely` (6.18)
- **top events:** ` every type⟦ of⟧ species of` → `-caught⟪ fish⟫. While` (A=0.22, A0=0.03); ` natural for⟦ video⟧ discovery,` → ` but for⟪ video⟫ sharing,"` (A=0.31, A0=0.02); ` choose a⟦ restaurant⟧ for family` → ` Indeed,⟪ restaurant⟫ operators f` (A=0.23, A0=0.01)

### [TOP#4 · DIAG +] L11 h1 (kv0) `q41 → k41` | `B=+0.742` | work=0.01% | `q_rate=0.50`, `k_rate=0.49`
- **top q41:** ` B brutus⟦ sa⟧lem about the` (18.64); `0.⏎⟦AMA⟧ Johnson JR.` (18.47); `artmentalization⏎⏎⟦Ac⟧ademic article⏎` (17.95)
- **top k41:** `.g., Algebra⟪ I⟫).⏎Dates` (5.34); ` occasions. A⟪ comfortable⟫ atmosphere is very` (5.31); ` transit. Carry⟪ out⟫ the astrological` (5.24)
- **top events:** `.⏎⟦APA⟧ Johnson,` → `⏎AMA⟪ Johnson⟫ JR.` (A=0.77, A0=0.05); `.⏎⟦Ac⟧ademic literature` → `⏎⏎Ac⟪ademic⟫ article⏎` (A=0.58, A0=0.00); `.⏎⏎⟦A⟧: Yes` → `⏎⏎A⟪:⟫ No one` (A=0.71, A0=0.02)

### [TOP#5 · DIAG +] L11 h3 (kv0) `q147 → k147` | `B=+0.535` | work=0.01% | `q_rate=0.54`, `k_rate=0.57`
- **top q147:** ` • The industry⟦ itself⟧ provides victims,` (12.64); ` an incredible part⟦ of⟧ a diverse system` (12.43); ` Martell Brothers⟦ Studios⟧ to distribute their` (11.67)
- **top k147:** ` more planes organized⟪ by⟫ the U.N` (7.08); `. It's⟪ a⟫ buffet, plus` (5.73); ` waste products of⟪ factory⟫-farmed livestock` (5.48)
- **top events:** ` U.N⟦.⟧ World Food` → ` the U⟪.N⟫. World` (A=0.25, A0=0.01); ` the Blue⟦ Moose⟧? It` → ` the Blue⟪ Moose⟫? It` (A=0.30, A0=0.02); `ell Brothers⟦ Studios⟧⏎Mart` → `ell Brothers⟪ Studios⟫, LLC` (A=0.16, A0=0.01)

### [TOP#6 · CROSS −] L11 h1 (kv0) `q41 → k163` | `B=-0.719` | work=0.01% | `q_rate=0.50`, `k_rate=0.51`
- **top q41:** ` B brutus⟦ sa⟧lem about the` (18.64); `0.⏎⟦AMA⟧ Johnson JR.` (18.47); `artmentalization⏎⏎⟦Ac⟧ademic article⏎` (17.95)
- **top k163:** ` disease.” While⟪ the⟫ fear of eating` (5.70); ` the other end⟪ (⟫the server you` (5.26); ` and costs while⟪ significantly⟫ increasing the amount` (4.81)
- **top events:** `.g.,⟦ Algebra⟧ I).` → ` in Geometry⟪ Achievement⟫). It` (A=0.16, A0=0.61); ` that may⟦ call⟧ for separate` → ` you analyze⟪ your⟫ local problem` (A=0.27, A0=0.31); `alization⏎⏎⟦Ac⟧ademic article` → ` a large⟪ protein⟫ complex as` (A=0.04, A0=0.68)

### [CROSS#2 · CROSS −] L11 h1 (kv0) `q79 → k164` | `B=-0.656` | work=0.01% | `q_rate=0.50`, `k_rate=0.50`
- **top q79:** ` big screen –⟦ in⟧ the field of` (17.29); `, whether the⟦ sub⟧clusters shown by` (16.86); `Principal Investigator⟦ Defined⟧ at the project` (16.52)
- **top k164:** ` to get for⟪ one⟫ of these minor` (6.20); ` increased opportunities for⟪,⟫ and incidences` (5.64); ` would say for⟪ as⟫ long as I` (5.42)
- **top events:** ` from us⟦ in⟧ 4` → ` ourselves on⟪ going⟫ children with` (A=0.20, A0=0.14); ` = {⟦B⟧aqiy` → ` a Private⟪ Hospital⟫}, journal` (A=0.02, A0=0.88); ` Investigator⟦ Defined⟧ at the` → ` Info followed⟪ by⟫ the Overview` (A=0.12, A0=0.50)

### [CROSS#3 · CROSS −] L11 h1 (kv0) `q145 → k109` | `B=-0.660` | work=0.01% | `q_rate=0.52`, `k_rate=0.49`
- **top q145:** `50-foot⟦ hook⟧-and-line boats` (18.88); ` formatting cover letter⟦ and⟧ more billy` (17.63); ` Program landing at⟦ Yang⟧on's airport` (17.25)
- **top k109:** ` it's essentially⟪ just⟫ a numerical value` (6.21); `2 producing more⟪ than⟫ $10` (6.10); `ell Brothers Studios⟪,⟫` (5.49)
- **top events:** ` cover letter⟦ and⟧ more b` → ` and the⟪ difference⟫ between a` (A=0.58, A0=0.01); `⏎⏎⏎Highlight⟦ and⟧ copy the` → `⏎⏎⏎Highlight⟪ and⟫ copy the` (A=0.32, A0=0.49); ` the Overview⟦ link⟧ below.` → `, click⟪ the⟫ main tab` (A=0.11, A0=0.41)

### [CROSS#4 · CROSS +] L11 h1 (kv0) `q110 → k42` | `B=+0.143` | work=0.01% | `q_rate=0.52`, `k_rate=0.53`
- **top q110:** `+47⟦ ⟧55 ` (13.53); `!⏎⏎⏎Saturday⟦,⟧ November 8` (13.27); `ate clusters).⟦ Even⟧ <10` (11.73)
- **top k42:** ` relief of the⟪ obstruct⟫ed duct.` (3.49); ` California Stevens Neuro⟪im⟫aging and Inform` (3.17); `GE with additional⟪ restriction⟫ enzymes) will` (3.05)
- **top events:** `⏎⏎⏎Saturday⟦,⟧ November ` → `⏎⏎⏎Saturday⟪,⟫ November ` (A=0.12, A0=0.78); ` the late⟦ Carl⟧ C.` → ` 2⟪0⟫06` (A=0.03, A0=0.89); ` play⏎⏎⟦5⟧66` → ` play⏎⏎⟪5⟫66` (A=0.01, A0=0.98)

#### Top `b_sink` key targets (L11)
- h1 (kv0) `k42` | `b_sink=+0.981` | `k_rate=0.53` | 
- h4 (kv1) `k63` | `b_sink=-1.861` | `k_rate=0.42` | 
- h5 (kv1) `k254` | `b_sink=+1.473` | `k_rate=0.46` | 

## Layer 15

### [TOP#1 · DIAG +] L15 h7 (kv1) `q162 → k162` | `B=+0.547` | work=0.01% | `q_rate=0.48`, `k_rate=0.47`
- **top q162:** ` old Atari Cent⟦ip⟧ede Game from` (12.06); ` from its M⟦anta⟧ military base in` (11.94); ` (ish)⟦ blog⟧ post. Also` (11.53)
- **top k162:** ` neuroimaging⟪ data⟫, said:` (5.18); ` in health care⟪ service⟫ innovation nearly to` (5.15); ` for family dining⟪ occasions⟫. A comfortable` (5.02)
- **top events:** `." Family⟦ dining⟧ has changed` → ` family dining⟪ occasions⟫. A` (A=0.65, A0=0.03); ` Google's⟦ ad⟧ platform has` → ` largest ad⟪ network⟫ available to` (A=0.31, A0=0.11); `⏎⏎Ice⟦ cream⟧ cone cupcakes` → ` ice cream⟪ cone⟫ cupcakes (` (A=0.83, A0=0.01)

### [TOP#2 · DIAG +] L15 h1 (kv0) `q140 → k140` | `B=+0.475` | work=0.01% | `q_rate=0.46`, `k_rate=0.46`
- **top q140:** `:10⟦.⟧320` (15.35); ` of Crimes Against⟦ Tour⟧ists⏎⏎This` (14.15); ` Vitamin B3⟦ (⟧niacin)` (13.82)
- **top k140:** `’s own ground⟪hog⟫ day – December` (5.39); `⏎⏎Kale⟪idos⟫copic in` (5.03); ` (monoamine⟪ oxid⟫ase)⏎` (4.90)
- **top events:** ` Palan⟦qu⟧ero air` → ` Palan⟪qu⟫ero air` (A=0.94, A0=0.00); ` MAO⟦ (⟧monoamine` → ` in MA⟪O⟫ (mono` (A=0.78, A0=0.00); ` of Hy⟦giene⟧ & Tropical` → ` of Hy⟪giene⟫ & Tropical` (A=0.87, A0=0.00)

### [TOP#3 · DIAG +] L15 h0 (kv0) `q38 → k38` | `B=+0.318` | work=0.01% | `q_rate=0.51`, `k_rate=0.44`
- **top q38:** ` different way of⟦ doing⟧ politics?⏎⏎⏎` (12.40); ` speculation about where⟦ growth⟧--both through` (12.16); `'s more natural⟦ for⟧ video discovery,` (11.54)
- **top k38:** ` = {N⟪urs⟫ing,private hospital` (5.69); `." Indeed,⟪ restaurant⟫ operators fnd` (5.68); ` passionate fisheries.⟪ Fish⟫ Watch is the` (5.57)
- **top events:** ` make a⟦ great⟧ cocktail.` → ` whites in⟪ cocktail⟫ recipes⏎⏎` (A=0.25, A0=0.01); ` of far⟦med⟧ fish into` → ` for farming⟪ fish⟫ is very` (A=0.35, A0=0.07); ` way of⟦ doing⟧ politics?` → ` scale of⟪ political⟫ engagement at` (A=0.29, A0=0.07)

### [TOP#4 · DIAG +] L15 h7 (kv1) `q205 → k205` | `B=+0.773` | work=0.01% | `q_rate=0.52`, `k_rate=0.52`
- **top q205:** ` with?⏎⟦The⟧ shy, book` (14.18); `⏎⏎We expect⟦ the⟧ proportion of heat` (13.56); `2) and⟦ the⟧ impracticality` (13.51)
- **top k205:** ` can record the⟪ needed⟫ health-related metrics` (5.86); `, even the⟪ most⟫ vituperative` (5.02); ` the impractical⟪ity⟫ and expense of` (4.91)
- **top events:** `, or⟦ the⟧ time be` → ` like the⟪ time⟫ he refused` (A=0.96, A0=0.02); `) and⟦ the⟧ impractical` → ` of the⟪ limited⟫ accuracy and` (A=0.80, A0=0.04); ` in presenting⟦ the⟧ largest collection` → ` record the⟪ needed⟫ health-related` (A=0.62, A0=0.04)

### [TOP#5 · DIAG +] L15 h4 (kv1) `q121 → k121` | `B=+0.578` | work=0.01% | `q_rate=0.52`, `k_rate=0.62`
- **top q121:** ` It is common⟦ throughout⟧ the world but` (12.88); ` am sitting in⟦ South⟧ Africa. Our` (12.17); `relevant for a⟦ wider⟧ research community and` (11.49)
- **top k121:** `3 countries around⟪ the⟫ world to estimate` (5.78); ` S. cere⟪vis⟫iae. e` (5.56); ` is the United⟪ States⟫’ second largest` (5.10)
- **top events:** ` United States⟦,⟧ although the` → ` the United⟪ States⟫, although` (A=0.67, A0=0.01); ` the US⟦,⟧ they are` → ` in the⟪ US⟫, they` (A=0.78, A0=0.01); ` distribution in⟦ North⟧ America.` → ` out of⟪ Norway⟫ was interested` (A=0.70, A0=0.07)

### [TOP#6 · DIAG +] L15 h1 (kv0) `q112 → k112` | `B=+0.605` | work=0.01% | `q_rate=0.49`, `k_rate=0.53`
- **top q112:** ` into Ecuador,⟦ with⟧ ‘responsibility` (11.44); `uteinizing⟦ hormone⟧) Which are` (11.37); ` but setup a⟦ VPN⟧ and do it` (10.05)
- **top k112:** ` for the Caribbean⟪,⟫ Central and South` (6.35); `DC connections locally⟪.⟫⏎⏎share|` (6.33); ` government entity,⟪ but⟫ the NFL isn` (5.84)
- **top events:** ` Ecuador,⟦ with⟧ ‘respons` → ` Fourth Naval⟪ Fleet⟫, disb` (A=0.18, A0=0.01); `inizing⟦ hormone⟧) Which` → ` followed by⟪ LH⟫ (L` (A=0.28, A0=0.00); ` in metro⟦ Boston⟧ and not` → ` in metro⟪ Boston⟫ and not` (A=0.40, A0=0.00)

### [CROSS#1 · CROSS +] L15 h7 (kv1) `q56 → k84` | `B=+0.453` | work=0.01% | `q_rate=0.51`, `k_rate=0.50`
- **top q56:** ` Guillermo Furniture Store⟦ Concepts⟧ Paper Sonora` (12.48); `. Basically,⟦ it⟧'s a measure` (11.67); ` Isoflav⟦ones⟧ and Vitamins` (11.61)
- **top k84:** ` areas … everyone⟪ had⟫ their own zoning` (6.35); ` improved. They⟪ have⟫ done` (6.11); ` kids. They⟪ had⟫ a drinking fountain` (5.98)
- **top events:** ` when these⟦ data⟧ were collected` → ` these data⟪ were⟫ collected (` (A=0.73, A0=0.02); ` unclear that⟦ they⟧ will not` → ` that they⟪ will⟫ not have` (A=0.96, A0=0.00); ` do you⟦ most⟧ identify with` → ` you most⟪ like⟫ to meet` (A=0.93, A0=0.02)

### [CROSS#2 · CROSS −] L15 h7 (kv1) `q162 → k15` | `B=-0.512` | work=0.01% | `q_rate=0.48`, `k_rate=0.52`
- **top q162:** ` old Atari Cent⟦ip⟧ede Game from` (12.06); ` from its M⟦anta⟧ military base in` (11.94); ` (ish)⟦ blog⟧ post. Also` (11.53)
- **top k15:** `, on average⟪,⟫ 37` (6.85); ` insurance. However⟪,⟫ labor times would` (6.76); ` but so far⟪ we⟫’ve been able` (6.64)
- **top events:** ` Atari Cent⟦ip⟧ede Game` → `Centip⟪ede⟫ – Review` (A=0.86, A0=0.03); ` spread when⟦ genetic⟧ drift exists` → ` if genetic⟪ similarity⟫ could be` (A=0.60, A0=0.03); ` anthropogenic⟦ climate⟧ change-related` → `-induced climate⟪ change⟫ is killing` (A=0.23, A0=0.06)

### [CROSS#3 · CROSS +] L15 h7 (kv1) `q222 → k253` | `B=+0.324` | work=0.01% | `q_rate=0.52`, `k_rate=0.57`
- **top q222:** ` now)⏎⏎⟦   ⟧ And about doses` (10.89); ` | Saliv⟦ary⟧ Gland⏎` (10.37); ` being a Mom⟦my⟧ does that to` (10.27)
- **top k253:** ` :) good luck⟪ x⟫⏎⏎  •` (5.01); ` book nerd character⟪ haha⟫. The female` (4.23); `2 down vote⟪ accepted⟫⏎⏎Your best` (4.15)
- **top events:** ` sets behind⟦ a⟧ smokestack` → ` sets behind⟪ a⟫ smokestack` (A=0.09, A0=0.78); ` a Mom⟦my⟧ does that` → ` being a⟪ Mom⟫my does` (A=0.16, A0=0.54); `!⏎⏎⏎⟦Saturday⟧, November` → ` of November⟪ ⟫1st` (A=0.02, A0=0.87)

### [CROSS#4 · CROSS +] L15 h7 (kv1) `q84 → k142` | `B=+0.531` | work=0.01% | `q_rate=0.48`, `k_rate=0.50`
- **top q84:** ` classic cocktails,⟦ eggs⟧ were an important` (13.80); `ation⏎⏎Google⟦ Ads⟧ is the world` (11.74); `⏎⏎FRFI⟦ ⟧211` (11.37)
- **top k142:** `.⏎⏎Studies⟪ such⟫ as this are` (6.92); `Though international aid⟪ has⟫ started to trickle` (6.78); ` and certainly restaurants⟪ are⟫ recognizing an opportunity` (6.67)
- **top events:** `upta⟦ et⟧ al.` → ` Gupta et⟪ al⟫. raise` (A=0.90, A0=0.01); ` Finally,⟦ tourists⟧ are often` → `, tourists⟪ are⟫ vulnerable because` (A=0.30, A0=0.06); `Dementia⟦ par⟧alytica` → `ementia par⟪aly⟫tica⏎` (A=0.85, A0=0.00)

#### Top `b_sink` key targets (L15)
- h1 (kv0) `k77` | `b_sink=-2.131` | `k_rate=0.44` | 
- h6 (kv1) `k192` | `b_sink=-3.327` | `k_rate=0.46` | 
- h3 (kv0) `k77` | `b_sink=-1.826` | `k_rate=0.44` | 

## Layer 19

### [TOP#1 · DIAG +] L19 h1 (kv0) `q195 → k195` | `B=+0.848` | work=0.01% | `q_rate=0.64`, `k_rate=0.40`
- **top q195:** `40⏎⏎⟦C⟧ubby inspiration⏎⏎` (13.48); ` cocktail.⏎⏎⟦C⟧ocktails like` (13.47); `LER ARD⟦/C⟧ATERS NEWS` (12.97)
- **top k195:** `. Irvington⟪ cri⟫ps as his` (6.92); `aking Normal by⟪ Courtney⟫ C. Stevens` (6.46); ` ARD/C⟪AT⟫ERS NEWS:` (6.37)
- **top events:** `.⏎⏎⟦C⟧ocktails` → ` and Cock⟪tails⟫⏎⏎Information` (A=0.18, A0=0.00); `the natural⟦ Cl⟧omid,”` → ` natural cl⟪omid⟫ but not` (A=0.69, A0=0.00); ` Fisher (⟦C⟧SP Daily` → `acco,⟪ CSP⟫⏎⏎Jim` (A=0.67, A0=0.06)

### [TOP#2 · DIAG +] L19 h5 (kv1) `q162 → k162` | `B=+0.605` | work=0.01% | `q_rate=0.56`, `k_rate=0.57`
- **top q162:** ` the Dataset Info⟦ report⟧. This report` (10.86); ` published in Nature⟦ Climate⟧ Change. Its` (10.40); ` (PVS⟦).⟧ Results: Among` (10.03)
- **top k162:** ` way that was⟪ interpre⟫table,” said` (6.57); ` study, while⟪ rough⟫ around the edges` (6.38); ` mathematic⟪al⟫ modeling. Although` (6.25)
- **top events:** ` in Nature⟦ Climate⟧ Change.` → ` in Nature⟪ Climate⟫ Change.` (A=0.81, A0=0.00); ` that was⟦ interpre⟧table,”` → ` that was⟪ interpre⟫table,”` (A=0.74, A0=0.00); `, and⟦ MRI⟧ scans confirms` → `, and⟪ MRI⟫ scans confirms` (A=0.35, A0=0.00)

### [TOP#3 · DIAG +] L19 h5 (kv1) `q78 → k78` | `B=+0.578` | work=0.01% | `q_rate=0.55`, `k_rate=0.48`
- **top q78:** ` cover letter y⟦m⟧ca pedigree you` (14.41); ` to determine whether⟦ isol⟧ates are sufficiently` (14.26); ` box for Cent⟦ip⟧ede is m` (13.59)
- **top k78:** ` letter ym⟪ca⟫ res. Irving` (7.62); ` for Centip⟪ede⟫ is maho` (7.44); ` event the Uran⟪us⟫ transit for your` (7.03)
- **top events:** ` letter y⟦m⟧ca.` → ` ym⟪ca⟫, who` (A=0.51, A0=0.00); ` for Cent⟦ip⟧ede is` → `Centip⟪ede⟫ – Review` (A=0.55, A0=0.00); ` Isofl⟦av⟧ones work` → `flav⟪ones⟫ and Vit` (A=0.48, A0=0.00)

### [TOP#4 · DIAG +] L19 h5 (kv1) `q238 → k238` | `B=+0.910` | work=0.01% | `q_rate=0.53`, `k_rate=0.49`
- **top q238:** `14⏎⏎⟦S⟧isterhood of` (16.60); ` research paper⏎⏎⟦S⟧aratoga Spr` (16.12); ` biogenesis in⟦ S⟧. cerevis` (15.11)
- **top k238:** ` years (S⟪chor⟫r 3` (8.03); ` stores in St⟪.⟫ Louis and Atlanta` (7.32); ` port 3⟪3⟫89 (` (7.23)
- **top events:** ` years (⟦S⟧chorr` → `⏎⏎S⟪arat⟫oga Spr` (A=0.25, A0=0.00); ` therapy⏎⟦Ser⟧otonin imbalance` → `⏎Ser⟪ine⟫ excess⏎` (A=0.49, A0=0.00); ` port ⟦3⟧38` → ` 3⟪3⟫89` (A=0.65, A0=0.00)

### [TOP#5 · DIAG +] L19 h7 (kv1) `q78 → k78` | `B=+0.727` | work=0.01% | `q_rate=0.53`, `k_rate=0.48`
- **top q78:** ` the old Atari⟦ Cent⟧ipede Game` (11.09); `⏎As for⟦ misog⟧yny, well` (11.04); ` Soya Iso⟦fl⟧avones and` (10.88)
- **top k78:** ` letter ym⟪ca⟫ res. Irving` (7.62); ` for Centip⟪ede⟫ is maho` (7.44); ` event the Uran⟪us⟫ transit for your` (7.03)
- **top events:** `ya Iso⟦fl⟧avones` → `flav⟪ones⟫ are derived` (A=0.36, A0=0.00); ` old Atari⟦ Cent⟧ipede` → `Centip⟪ede⟫ – Review` (A=0.76, A0=0.00); `As for⟦ misog⟧yny,` → ` of misogyn⟪ists⟫⏎⏎This` (A=0.37, A0=0.00)

### [TOP#6 · DIAG +] L19 h7 (kv1) `q160 → k160` | `B=+0.688` | work=0.01% | `q_rate=0.51`, `k_rate=0.45`
- **top q160:** `517⟦1⟧/hpr.` (9.65); ` I call the⟦ action⟧/activity conund` (9.50); `⏎⏎Guide No⟦.⟧26 (` (9.50)
- **top k160:** ` tab titled Dataset⟪ Info⟫ followed by the` (6.26); `ollicle⟪-st⟫imulating hormone` (5.97); ` anthropogenic climate⟪ change⟫-related heat impacts` (5.81)
- **top events:** ` hospital,⟦Professional⟧ Values},` → ` {Professional⟪ Values⟫ in Nursing` (A=0.24, A0=0.00); ` dataset to⟦ Data⟧Shop.` → ` to Data⟪Shop⟫⏎⏎Dataset` (A=0.68, A0=0.00); ` into nearby⟦ water⟧ways,` → ` local water⟪ bodies⟫. ` (A=0.69, A0=0.00)

### [CROSS#1 · CROSS −] L19 h4 (kv1) `q229 → k57` | `B=-0.805` | work=0.01% | `q_rate=0.53`, `k_rate=0.51`
- **top q229:** `⏎Platelets⟦ deficient⟧ in MAO` (8.31); ` that was surre⟦pt⟧itiously recorded` (8.06); ` have been barred⟦ entry⟧ into the isolated` (7.91)
- **top k57:** ` Diseases, ⟪1⟫3(3` (5.26); ` Journal of the⟪ American⟫ Medical Association.“` (4.81); ` poem on Gandhi⟪ by⟫ the young poet` (4.52)
- **top events:** ` was surre⟦pt⟧itiously` → ` was surre⟪pt⟫itiously` (A=0.36, A0=0.00); ` deriving immediately⟦ from⟧ the same` → ` their deriving⟪ immediately⟫ from the` (A=0.12, A0=0.07); `] few⟦ and⟧ far between` → ` are]⟪ few⟫ and far` (A=0.56, A0=0.02)

### [CROSS#2 · CROSS −] L19 h5 (kv1) `q95 → k162` | `B=-0.570` | work=0.01% | `q_rate=0.45`, `k_rate=0.57`
- **top q95:** ` Americans’ love⟦ of⟧ technology is part` (10.41); ` nightlife, hed⟦on⟧istic culture,` (9.39); ` strikes those lacking⟦ protein⟧ in their diets` (9.01)
- **top k162:** ` way that was⟪ interpre⟫table,” said` (6.57); ` study, while⟪ rough⟫ around the edges` (6.38); ` mathematic⟪al⟫ modeling. Although` (6.25)
- **top events:** ` provider (⟦who⟧ is often` → ` a data⟪ provider⟫ (who` (A=0.38, A0=0.00); `’ love⟦ of⟧ technology is` → ` cost of⟪ drugs⟫, procedures` (A=0.13, A0=0.00); ` prefers a⟦ profession⟧, is` → ` prefers a⟪ profession⟫, is` (A=0.11, A0=0.03)

### [CROSS#3 · CROSS −] L19 h6 (kv1) `q32 → k128` | `B=-0.527` | work=0.01% | `q_rate=0.48`, `k_rate=0.54`
- **top q32:** `,00⟦0⟧ soldiers, its` (11.43); ` who played the⟦ best⟧; it's` (10.46); ` that pulls in⟦ hundreds⟧ of videos for` (9.63)
- **top k128:** `Y⏎Site⟪ Menu⟫ ▼⏎⏎Cr` (6.06); ` provider, contact⟪ us⟫.⏎Cur` (5.71); ` to be this⟪ way⟫! With a` (5.32)
- **top events:** ` local high⟦ school⟧ teams.` → ` & Design⟪⏎⏎⟫FALL` (A=0.20, A0=0.03); ` local,⟦ wild⟧-caught` → `: local⟪ seafood⟫⏎⏎The` (A=0.36, A0=0.00); ` millions of⟦ protein⟧ molecules properly` → ` millions of⟪ protein⟫ molecules properly` (A=0.38, A0=0.02)

### [CROSS#4 · CROSS −] L19 h4 (kv1) `q95 → k162` | `B=-0.723` | work=0.01% | `q_rate=0.44`, `k_rate=0.57`
- **top q95:** ` be for someone⟦ else⟧.⏎⏎To` (7.58); ` nightlife, hed⟦on⟧istic culture,` (7.48); ` where queens once⟦ cop⟧ulated with dead` (6.78)
- **top k162:** ` way that was⟪ interpre⟫table,” said` (6.57); ` study, while⟪ rough⟫ around the edges` (6.38); ` mathematic⟪al⟫ modeling. Although` (6.25)
- **top events:** ` a grant⟦ proposal⟧, or` → ` a grant⟪ proposal⟫, or` (A=0.42, A0=0.00); ` a profession⟦,⟧ is specially` → ` individual who⟪ prefers⟫ a profession` (A=0.20, A0=0.01); `’ love⟦ of⟧ technology is` → ` cost of⟪ drugs⟫, procedures` (A=0.10, A0=0.00)

#### Top `b_sink` key targets (L19)
- h0 (kv0) `k110` | `b_sink=-5.261` | `k_rate=0.44` | 
- h7 (kv1) `k129` | `b_sink=+3.395` | `k_rate=0.49` | 
- h7 (kv1) `k243` | `b_sink=-4.784` | `k_rate=0.50` | 

## Layer 23

### [TOP#1 · DIAG +] L23 h2 (kv0) `q161 → k161` | `B=+0.781` | work=0.04% | `q_rate=0.55`, `k_rate=0.53`
- **top q161:** ` its technical aspects⟦,⟧ and makes a` (16.58); ` Algebra I).⟦⏎⟧Dates The date` (15.35); ` other similar ads⟦,⟧ and other ads` (14.78)
- **top k161:** `test probability,⟪ depending⟫ on the epidemi` (5.42); ` similar ads,⟪ and⟫ other ads targeting` (5.33); ` as well as⟪ enabling⟫ us to make` (5.20)
- **top events:** ` button.⟦⏎⟧Area/` → ` button.⟪⏎⟫Area/` (A=0.96, A0=0.00); ` similar ads⟦,⟧ and other` → ` similar ads⟪,⟫ and other` (A=0.97, A0=0.00); ` technical aspects⟦,⟧ and makes` → ` technical aspects⟪,⟫ and makes` (A=0.98, A0=0.00)

### [TOP#2 · DIAG +] L23 h2 (kv0) `q48 → k48` | `B=+0.855` | work=0.04% | `q_rate=0.55`, `k_rate=0.53`
- **top q48:** `2-6⟦ days⟧ at a time` (12.02); ` blockage gives⟦ rise⟧ to back-up` (11.58); `Sometimes none,⟦ sometimes⟧ ten. Normally` (11.55)
- **top k48:** ` waited with dozens⟪ of⟫ other women and` (7.01); `Sometimes none,⟪ sometimes⟫ ten. Normally` (6.94); ` just as much⟪ time⟫ getting` (6.55)
- **top events:** ` none,⟦ sometimes⟧ ten.` → ` none,⟪ sometimes⟫ ten.` (A=0.98, A0=0.00); ` as much⟦ time⟧ getting` → ` as much⟪ time⟫ getting` (A=0.98, A0=0.00); `-6⟦ days⟧ at a` → `-6⟪ days⟫ at a` (A=1.00, A0=0.00)

### [TOP#3 · DIAG +] L23 h2 (kv0) `q144 → k144` | `B=+0.855` | work=0.04% | `q_rate=0.51`, `k_rate=0.48`
- **top q144:** ` spot, or⟦ are⟧ you a few` (13.05); ` time, obstacle⟦ course⟧ - the kids` (12.24); `, step by⟦ step⟧ until you get` (11.40)
- **top k144:** ` time, obstacle⟪ course⟫ - the kids` (6.76); ` entries down,⟪ or⟫ are you so` (6.24); ` forward, step⟪ by⟫ step until you` (5.91)
- **top events:** `, obstacle⟦ course⟧ - the` → `, obstacle⟪ course⟫ - the` (A=1.00, A0=0.00); `, or⟦ are⟧ you a` → `, or⟪ are⟫ you a` (A=0.97, A0=0.00); ` step by⟦ step⟧ until you` → ` step by⟪ step⟫ until you` (A=0.96, A0=0.00)

### [TOP#4 · DIAG +] L23 h2 (kv0) `q215 → k215` | `B=+0.785` | work=0.04% | `q_rate=0.57`, `k_rate=0.56`
- **top q215:** `. 5⟦.⟧ Fails to` (14.76); ` to audio podcast⟦⏎⏎⟧Ad Rank Illustr` (12.41); ` (AP)⟦⏎⏎⟧New research is` (12.31)
- **top k215:** `1 in ⟪1⟫,00` (7.12); `    5⟪0⟫20 Bergen` (6.26); ` managing the nation⟪’s⟫ marine fisheries.”` (6.15)
- **top events:** `00⟦0⟧) or` → `00⟪0⟫) or` (A=0.97, A0=0.00); ` the nation⟦’s⟧ marine fisheries` → ` the nation⟪’s⟫ marine fisheries` (A=0.95, A0=0.00); `.2⟦ million⟧ visitors to` → `.2⟪ million⟫ visitors to` (A=0.97, A0=0.00)

### [TOP#5 · DIAG +] L23 h2 (kv0) `q136 → k136` | `B=+0.766` | work=0.04% | `q_rate=0.57`, `k_rate=0.53`
- **top q136:** ` astrological influence⟦.⟧ Having a Uran` (12.36); ` I marked the⟦ holes⟧ with a pen` (11.83); `, thereby improving⟦ resolving⟧ power (2` (11.17)
- **top k136:** ` I marked the⟪ holes⟫ with a pen` (6.59); `Can't really⟪ pick⟫ a favorite childhood` (6.09); `. The different⟪ counties⟫ and incorporated areas` (5.93)
- **top events:** ` marked the⟦ holes⟧ with a` → ` marked the⟪ holes⟫ with a` (A=0.81, A0=0.00); `'t really⟦ pick⟧ a favorite` → `'t really⟪ pick⟫ a favorite` (A=0.88, A0=0.00); ` The different⟦ counties⟧ and incorporated` → ` The different⟪ counties⟫ and incorporated` (A=0.98, A0=0.00)

### [TOP#6 · DIAG +] L23 h2 (kv0) `q74 → k74` | `B=+0.781` | work=0.04% | `q_rate=0.52`, `k_rate=0.51`
- **top q74:** `0 soldiers.⟦ The⟧ US Fourth Naval` (13.53); `200⟦mg⟧ which would be` (12.16); `⏎⏎together⟦ we⟧ began to explore` (11.10)
- **top k74:** ` Force with Chin⟪ook⟫ helicopters supported ` (6.97); ` talented animator,⟪ called⟫ James Stains` (6.74); ` PFGE with⟪ additional⟫ restriction enzymes)` (6.50)
- **top events:** ` laser fibers⟦ are⟧ used through` → ` laser fibers⟪ are⟫ used through` (A=0.98, A0=0.00); `GE with⟦ additional⟧ restriction enzymes` → `GE with⟪ additional⟫ restriction enzymes` (A=0.94, A0=0.00); ` soldiers from⟦ the⟧ Task Force` → ` soldiers from⟪ the⟫ Task Force` (A=0.90, A0=0.00)

### [CROSS#1 · CROSS +] L23 h2 (kv0) `q17 → k252` | `B=+0.438` | work=0.01% | `q_rate=0.52`, `k_rate=0.55`
- **top q17:** ` hub for operations⟦.⟧ On 1` (17.22); ` neuro-science⟦.⟧⏎⏎Kale` (16.96); ` Uranus transit⟦.⟧ When Uranus` (16.27)
- **top k252:** `.05⟪).⟫ Conclusion: The` (4.69); `1). However⟪,⟫ whether the sub` (4.39); ` endoscopic removal⟪.⟫ Most stones can` (4.38)
- **top events:** ` for operations⟦.⟧ On ` → ` for operations⟪.⟫ On ` (A=0.97, A0=0.00); `-science⟦.⟧⏎⏎K` → `-science⟪.⟫⏎⏎K` (A=0.91, A0=0.01); `gnog⟦.⟧ Without the` → `gnog⟪.⟫ Without the` (A=0.94, A0=0.00)

### [CROSS#2 · CROSS +] L23 h6 (kv1) `q47 → k162` | `B=+0.488` | work=0.01% | `q_rate=0.49`, `k_rate=0.48`
- **top q47:** `. The outside⟦ diameter⟧ of the end` (10.17); ` manipulate their mobile⟦ device⟧ like a traditional` (8.74); `  • Visitor⟦ Address⟧⏎    Th` (8.71)
- **top k162:** `, basket sna⟪res⟫, balloon dil` (6.22); ` trying to keep⟪ up⟫ with the big` (5.89); ` company jock⟪e⟫ys for stability` (5.78)
- **top events:** ` their mobile⟦ device⟧ like a` → ` their mobile⟪ device⟫ like a` (A=0.95, A0=0.00); ` The outside⟦ diameter⟧ of the` → ` The outside⟪ diameter⟫ of the` (A=0.99, A0=0.00); `15⟦ transport⟧ planes,` → `15⟪ transport⟫ planes,` (A=1.00, A0=0.00)

### [CROSS#3 · CROSS +] L23 h2 (kv0) `q11 → k25` | `B=+0.299` | work=0.01% | `q_rate=0.53`, `k_rate=0.41`
- **top q11:** ` until the referendum⟦,⟧ the debate seems` (11.63); ` Potter to life⟦,⟧ is now replic` (11.23); ` 1st⟦,⟧ little Miss Gr` (10.89)
- **top k25:** `amine oxidase⟪)⟫⏎Dementia` (6.08); `000⟪)⟫ or slipping (` (5.78); ` I make Sense⟪)⟫ lol⏎⏎   ` (5.75)
- **top events:** `aging data⟦,⟧ said:` → `aging data⟪,⟫ said:` (A=0.97, A0=0.00); ` else fails⟦,⟧ you can` → ` else fails⟪,⟫ you can` (A=0.99, A0=0.00); `50⟦,⟧ was re` → `50⟪,⟫ was re` (A=0.99, A0=0.00)

### [CROSS#4 · CROSS +] L23 h6 (kv1) `q2 → k212` | `B=+0.455` | work=0.01% | `q_rate=0.52`, `k_rate=0.49`
- **top q2:** ` Rotterdam is a⟦ gorgeous⟧ shape, and` (8.89); ` of egg whites⟦ in⟧ cocktail recipes⏎⏎` (8.87); ` Think rope climbing⟦ and⟧ swinging, the` (8.55)
- **top k212:** `Ice cream cone⟪ cupcakes⟫ were a huge` (5.06); ` small wigg⟪les⟫ from side to` (4.85); ` making lemonade⟪ and⟫ specialty drinks,` (4.81)
- **top events:** ` rope climbing⟦ and⟧ swinging,` → ` rope climbing⟪ and⟫ swinging,` (A=0.94, A0=0.00); `idosc⟦opic⟧ in colour` → `idosc⟪opic⟫ in colour` (A=0.99, A0=0.00); ` hedon⟦istic⟧ culture,` → ` hedon⟪istic⟫ culture,` (A=0.99, A0=0.00)

#### Top `b_sink` key targets (L23)
- h2 (kv0) `k253` | `b_sink=+3.930` | `k_rate=0.58` | 
- h2 (kv0) `k252` | `b_sink=+2.605` | `k_rate=0.55` | 
- h2 (kv0) `k127` | `b_sink=+2.999` | `k_rate=0.56` | 

