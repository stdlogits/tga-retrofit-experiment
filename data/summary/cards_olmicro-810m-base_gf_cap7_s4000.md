# Goodfire 2x ReLU Top Pair Cards: allenai/olmicro-810m-base — `gf_cap7_s4000`

2x split-sign ICA ReLU (`keep_rope=False`, `cap=0.07`, `lam=1000.0`; 32 held-out docs).

## Layer 4

### [TOP#1 · +] L4 h8 (kv4) `q50 → k50` | `⟨d_q,d_k⟩/√d=+0.046` | work=0.15% | `q_rate=0.057`, `k_rate=0.059`
- **q50** S: `“The · "The · _the · …the · (the · THE` | R: `oretical · oret ·  general ·  original · oner · ological`
- **k50** S: `(the · :The · _the · /the · THE · /The` | R: `oretical · ological · oret ·  ends · ologically · aurus`
- **top q50:** `⏎⏎1.⟦ The⟧ condition in which` (3.59); ` people, or⟦ the⟧ time be brought` (3.39); ` obstacle course -⟦ the⟧ kids all had` (3.32)
- **top k50:** ` how they view⟪ the⟫ world. The` (3.28); ` games. "⟪The⟫ award is not` (3.01); `, Mexico was⟪ the⟫ ideal location for` (3.00)

### [TOP#2 · +] L4 h8 (kv4) `q41 → k41` | `⟨d_q,d_k⟩/√d=+0.039` | work=0.12% | `q_rate=0.066`, `k_rate=0.071`
- **q41** S: ` ;)\n\n · '};\n · ♪\n\n ·  😉\n\n · ');\n\n ·  [];\n\n` | R: `\xa0\xa0\xa0 · \xa0\xa0 · \xa0 · \xa0\xa0\xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \ufeff`
- **k41** S: `♪\n\n ·  ;)\n\n ·  :)\n\n ·  😉\n\n · @\n\n ·  :)\n` | R: `\xa0 · \xa0\xa0\xa0 · \xa0\xa0 · \xa0\xa0\xa0\xa0 · \xa0\xa0\xa0\xa0\xa0\xa0\xa0\xa0 · \ufeff`
- **top q41:** ` more educated America⟦.⏎⏎⟧We couldn't` (3.28); ` unisex names⟦.)⏎⏎⟧This means some` (3.12); ` for someone else⟦.⏎⏎⟧To comprehend the` (3.02)
- **top k41:** ` just gave up⟪.⏎⏎⟫Playing games!⏎⏎` (3.41); ` major for sure⟪.⏎⏎⟫3. Hob` (3.27); `identical clones⟪.⏎⏎⟫Gupta` (3.27)

### [TOP#3 · +] L4 h8 (kv4) `q91 → k91` | `⟨d_q,d_k⟩/√d=+0.064` | work=0.12% | `q_rate=0.073`, `k_rate=0.075`
- **q91** S: `-S · (S · >S · _S · \tS · ,S` | R: `ively · ive ·  S · (SS · @s · ftware`
- **k91** S: `-S · (S · _S · >S · ,S · \tS` | R: `@s · ftware · (SS ·  S · +S · =S`
- **top q91:** ` data-whether⟦ S⟧&P is going` (4.67); ` Any ⟦s⟧uggestions send` (4.53); ` of antibiotics and⟦ s⟧ialograms.` (4.53)
- **top k91:** ` data-whether⟪ S⟫&P is going` (4.32); ` best to take⟪ si⟫ and what dosage` (3.82); ` are flips,⟪ s⟫ours and eg` (3.82)

### [TOP#4 · +] L4 h8 (kv4) `q15 → k15` | `⟨d_q,d_k⟩/√d=+0.058` | work=0.11% | `q_rate=0.069`, `k_rate=0.072`
- **q15** S: `-In ·  Iris · Ini · _In · _in · /in` | R: `apolis · /out · apore · ssue · rar · ervals`
- **k15** S: `-In ·  Iris · _In · _in · _IN · /in` | R: `apolis · /out · apore · ssue · rar · /ext`
- **top q15:** ` clear. The⟦ IN⟧SEKT bureau` (5.33); ` Brothers Studios'⟦ Ind⟧iegogo project` (4.64); ` channels. Micro⟦-in⟧struments such as` (4.47)
- **top k15:** ` clear. The⟪ IN⟫SEKT bureau` (4.43); ` Jim Fisher of⟪ IM⟫ST Corp.,` (3.92); ` next week's⟪ Ivan⟫ Hlinka` (3.52)

## Layer 9

### [TOP#1 · +] L9 h2 (kv1) `q39 → k39` | `⟨d_q,d_k⟩/√d=+0.010` | work=0.05% | `q_rate=0.067`, `k_rate=0.070`
- **q39** S: `\n \n ·  \n \n · \n\n\n · "),\n\n ·  -->\n · )\n\n\n\n\n` | R: `gis ·  The ·  If ·  stump · das · [url`
- **k39** S: `\n \n ·  ,\n · \n  \n · \n                \n · ._\n\n · )\\\n` | R: `nero · uzu · alist · DDS · amel · ansa`
- **top q39:** ` is not enough⟦.⏎⏎⏎⟧Is e-learning` (3.63); ` Clomid,”⟦⏎⟧    As they` (3.41); ` traditional TV remote⟦.⏎⏎⟧"Youtube just` (3.40)
- **top k39:** ` conundrum⟪.⏎⏎⏎⟫1. The` (4.21); ` dementia and paralysis⟪.⏎⏎⟫Pellagra` (4.13); ` your message overall⟪.⏎⟫Perspectives vary` (4.04)

### [TOP#2 · +] L9 h2 (kv1) `q94 → k94` | `⟨d_q,d_k⟩/√d=+0.012` | work=0.05% | `q_rate=0.074`, `k_rate=0.073`
- **q94** S: `-S · (S · \tS · >S · ,S ·  ss` | R: ` S ·  s · (SS · pherd · @s ·  SS`
- **k94** S: `-S ·  ss · >S · (S · ,S · :S` | R: ` S ·  SS · [S · +S · =S · (SS`
- **top q94:** `oco and Sus⟦ser⟧ have fueled speculation` (4.62); `Seishun⟦ Son⟧omono (` (4.61); `ogenesis in S⟦.⟧ cerevisiae` (4.46)
- **top k94:** `oco and Sus⟪ser⟫ have fueled speculation` (3.97); `4⏎⏎S⟪ister⟫hood of the` (3.67); ` "Tru⟪ Society⟫" and their` (3.57)

### [TOP#3 · +] L9 h2 (kv1) `q69 → k69` | `⟨d_q,d_k⟩/√d=+0.012` | work=0.04% | `q_rate=0.056`, `k_rate=0.077`
- **q69** S: ` countries ·  nations ·  nation ·  London ·  France ·  Countries` | R: ` countries ·  cities ·  nationals · country ·  country · capital`
- **k69** S: ` Brazil ·  France ·  Mexico ·  countries ·  Russia ·  nations` | R: ` country ·  Country ·  countries · country ·  hosting · ifornia`
- **top q69:** ` moving to the⟦ state⟧, so there` (6.07); ` US’s only⟦ other⟧ close ally in` (4.59); ` Sonora began⟦ to⟧ expand and grow` (4.41)
- **top k69:** ` moving to the⟪ state⟫, so there` (5.36); ` office is in⟪ USA⟫. I need` (5.07); ` in the United⟪ States⟫, although the` (5.00)

### [TOP#4 · +] L9 h2 (kv1) `q108 → k108` | `⟨d_q,d_k⟩/√d=+0.012` | work=0.04% | `q_rate=0.071`, `k_rate=0.077`
- **q108** S: ` IE · -E ·  EO · -ex · .E · \tE` | R: `/out · enment · ent · thalm · eenth ·  bound`
- **k108** S: ` IE ·  EO ·  introduction · Education ·  Inter · En` | R: `/out · /ex · ent · ment · thalm · enment`
- **top q108:** `Escherich⟦ia⟧ coli Cluster Evaluation` (3.94); ` orr,⟦ ex⟧elby,` (3.93); `. The IN⟦SE⟧KT bureau +` (3.36)
- **top k108:** `Escherich⟪ia⟫ coli Cluster Evaluation` (3.73); `r, ex⟪el⟫by, com` (3.45); `ia”⏎⏎Ex⟪cerpt⟫ed from Nutrition` (3.12)

## Layer 14

### [TOP#1 · +] L14 h2 (kv1) `q60 → k60` | `⟨d_q,d_k⟩/√d=+0.024` | work=0.11% | `q_rate=0.063`, `k_rate=0.066`
- **q60** S: `*/\n\n · )}\n\n · """\n\n · )]\n\n · """\r\n\r\n · ")\r\n\r\n` | R: `The · St · Be · At · Sup · It`
- **k60** S: `\tthe · (the · —the · the ·  the · …the` | R: ` same ·  following · ses ·  entirety ·  aforementioned · oretical`
- **top q60:** `., M.D⟦.⏎⟧Our grateful acknowledgement` (9.91); ` at all.⟦ "⟧Canadian soil"` (9.81); `res and hospital⟦.⏎⏎⟧All of this` (9.63)
- **top k60:** `. Peak⏎⏎⟪The⟫ Problem of Crimes` (4.53); ` to that in⟪ the⟫ context of a` (4.52); ` Each month,⟪ the⟫ units also recognize` (4.46)

### [TOP#2 · +] L14 h9 (kv4) `q63 → k63` | `⟨d_q,d_k⟩/√d=+0.028` | work=0.07% | `q_rate=0.065`, `k_rate=0.070`
- **q63** S: ` L ·  Le ·  E ·  M ·  K ·  R` | R: `ouch · mid · iff · aka · \\/ · ifo`
- **k63** S: ` M ·  L ·  m ·  T ·  S ·  H` | R: `eter · mid · ouch · aka · &# · \x08`
- **top q63:** ` reviewed themes for⟦ N⟧ARUTO,` (2.70); ` you read about⟦ T⟧avares not` (2.59); ` some time with⟦ c⟧-store development and` (2.56)
- **top k63:** ` some time with⟪ c⟫-store development and` (3.10); ` reviewed themes for⟪ N⟫ARUTO,` (3.01); ` base will support⟪ P⟫3 surveillance and` (2.72)

### [TOP#3 · +] L14 h10 (kv5) `q65 → k124` | `⟨d_q,d_k⟩/√d=+0.013` | work=0.06% | `q_rate=0.070`, `k_rate=0.071`
- **q65** S: ` Ev ·  Ap ·  Od ·  orn · Ast ·  ast` | R: `io · il · it · ip · ag · az`
- **k124** S: ` 🙂\n\n ·  \u200b\u200b ·  \t\n · 。（ ·  eclectic ·  fracking` | R: `    · `` · https · ``` · {{ ·   \n  \n`
- **top q65:** `, basket s⟦na⟧res, balloon` (4.03); `ipathic⟦ hel⟧ix in B` (3.90); ` the kama⟦ sut⟧ras and prostitution` (3.88)
- **top k124:** ` chance to play⟪⏎⏎⟫566946377` (5.36); ` 2009⟪⏎⏎⟫Pin It⏎⏎` (4.90); ` coli Cluster Evaluation⟪⏎⏎⟫Cite This` (4.68)

### [TOP#4 · +] L14 h9 (kv4) `q73 → k73` | `⟨d_q,d_k⟩/√d=+0.031` | work=0.06% | `q_rate=0.069`, `k_rate=0.076`
- **q73** S: ` Pl ·  Pre ·  Electro ·  Cro · Pre · Cro` | R: `o · lin · ivid · acting · pel · tech`
- **k73** S: ` Electro ·  Cro ·  Pre ·  PD ·  electro · Cro` | R: `o · son · &nbsp · lin · izing · ivid`
- **top q73:** `. Only if⟦ Brian⟧ Burke with his` (2.43); `Jim Fisher⏎⏎⟦HO⟧USTON --` (2.39); ` heading to the⟦ Blue⟧ Moose for brunch` (2.33)
- **top k73:** `. Only if⟪ Brian⟫ Burke with his` (2.95); `2012 --⟪ Mart⟫ell Brothers Studios` (2.94); ` Cluster Evaluation.⟪ Emer⟫g Infect Dis` (2.87)

