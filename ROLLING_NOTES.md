# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-08, ticket 107 M1 — planted bridges approach 2 READ (RL-520); approach-1 arm running)

* **Decided (owner):** K₁ = K₂ = 4, K 6 reserve (RL-482); stage 4 = 100 seeds per approach at K 4 (RL-501); agenda
  points (1)–(2) DONE (RL-504). **Triangulation parsimonious** (owner): only short math-claim chains. Community = latent
  dimension (RL-515). Approach-1 bridges arm approved (RL-518).
* **Proposal 3 (planted bridges), approach 2 READ (RL-520):** articles — planted mixing found and sized, not imitated by
  links except child×article; journals / organisations — mixed entity vs link not separable (entity level and
  homogeneity reading); children weak (2 tie cells); arm B — link absorbed into unmixed articles 20 / 20. Proposed, not
  decided: method-note points; R3 (proposal 2) triggered (articles under child×article links, children), design first.
* **Approach-1 arm** (stage `planted_bridges_a1`): 16 / 60 finished at 02:30 (tasks 0–1; tasks 2–7 no log yet). Readings
  when complete: adapt `fit/planted_bridges_readings.py` (DEG approach 1; author / organisation; references = the arm's own
  no-link / link worlds). Optional author×affiliation link worlds (10) offered, not included.
* **Explanation file** `plans/ticket107_layer2/link_vs_mixed_loadings_explained.md` (owner to inspect).
* **Other open items:** method-note wording (owner); whether the RL-504 readings enter the method note; penalty question;
  stage-3 analysis (owner submits `stage3_analysis.sh 4` / `6`); D1 re-check; mode-detection procedure for stage 4; loss
  re-check at K 4.
* **Standing rules:** OpenAlex key only as an environment variable, never in files; author data stay on RDS; no long
  scripts or agents without permission; owner submits CSF runs; spell out matrix objects (owner's matrix algebra limited).

## Latest output (2026-12-08, reply to "please report on the approach-2 planted bridges results")

All 100 bridge fits converged. I read them together with 20 no-link fits and 300 community-link fits from the earlier planted-link stage; no new fits were run.

### Short answer

1. **Articles:** the fit finds planted mixed articles and recovers how mixed they are. Community links in article×affiliation, article×journal and article×article do not make unmixed articles look mixed. The one exception is a community link in child×article at ρ ≥ 0.3, which does.
2. **Journals and organisations** (each in only one relation in approach 2): as GLOSSARY E15 predicted, a mixed entity and a community link cannot be told apart.
   - With a link of strength ρ 0.3, unmixed journals and organisations look as mixed as planted bridges with partner share 0.25.
   - The group-level homogeneity reading does not separate them either: it responds to links but not to bridges.
3. **Children:** sensitivity is weak, mostly because 92 % of child bridges have only 2 tie cells, and those 2 drawn tie cells often carry no trace of the mixing. Links in child×article and parent×child also make unmixed children look mixed.
4. **Arm B** (article bridges plus an article×article link on the same pairs of dimensions): the bridges stay detectable. The link, however, disappears from the core matrix in 18 of 20 fits and none keeps it. Most of it ends up in the loadings of unmixed articles.

### Terms used below

- **Planted bridge with partner share m.** Before ties are drawn, a nearly single-dimension entity has its weighted loading split:
  - who is eligible: true main share ≥ 0.9 and at least 2 tie cells;
  - the split: share 1 − m on its main dimension a, share m on the partner dimension b, 0 elsewhere;
  - partner pairs are 0↔1 and 2↔3, the same pairs as the planted links;
  - how many: 10 % of the eligible entities of one facet; m is 0.25 or 0.5; worlds 1–10.
- **Arm A** = bridges alone. **Arm B** = article bridges plus an article×article community link of strength ρ 0.3 on the same pairs.
- **Unmixed entity:** an eligible entity that was not chosen as a bridge.
- **Tie cells of an entity:** its non-zero cells in all relations, training and held-out together.
- **Fitted partner share** of entity i: its fitted weighted membership share on the true partner dimension b:
$$p_{ib} = \frac{y_{ib}}{\sum_{l=1}^{4} y_{il}},\qquad y_{ik} = U_{ik}\,c_k$$
  - U_ik is the fitted loading of entity i on dimension k.
  - c_k is the column weight of dimension k in the entity's facet (GLOSSARY term 14).
  - Fitted dimensions are matched to the true ones per facet (best one-to-one match on the cosine of the weighted columns).
  - For an unmixed entity, b is the partner of its true main dimension.
  - Reading: 0 = no trace of mixing; m = the planted mixing recovered exactly.
- **AUC** (bridges against unmixed entities): the probability that a randomly drawn bridge has a higher fitted partner share than a randomly drawn unmixed entity (ties count one half). 0.5 = no separation, 1 = full separation; below 0.5, unmixed entities look *more* mixed than bridges.
- **Worlds:** synthetic data drawn from a true model.
  - The truth for world s is the K-4 approach-2 production fit of hold-out group (s − 1) mod 10.
  - A **link world** adds a community link of strength ρ (0.1 / 0.3 / 0.6) to one relation (the **carrier**), on the same pairs of dimensions. Link worlds 1–20.
- **Community lost:** the fit lost a true dimension (its best joint match has cosine below 0.5).
- **Yardstick:** each number is the median over worlds, with [minimum, maximum over worlds]. That spread is the noise yardstick for differences.

Figure (provisional, not committed) — cumulative distributions of the fitted partner share per facet, for unmixed entities without and with a ρ 0.3 link and for bridges at m 0.25 / 0.5: `/tmp/claude-766719/-mnt-hum01-home01-p91688di/c37b6c8f-0a98-41fc-8ef0-f898a4724f86/scratchpad/pb_ecdf.png`

### R1 — Are planted bridges visible? (arm A, no link)

**Table 1.** Sensitivity per facet and partner share m (worlds 1–10, one fit each). Columns:
- n = bridges per world;
- bridges' fitted partner share = median over bridges, then median [min, max] over worlds;
- bridges < 0.01 = share of bridges whose fitted partner share is below 0.01, pooled over worlds;
- unmixed 90th pct = 90th percentile of the unmixed entities' fitted partner share, median [min, max] over worlds;
- AUC = bridges against unmixed entities in the same fit, median [min, max].

| facet | m | n | bridges' fitted partner share | bridges < 0.01 | unmixed 90th pct | AUC |
|---|---|---|---|---|---|---|
| article | 0.25 | 156 | 0.190 [0.168, 0.209] | 0.19 | 0.000 [0.000, 0.000] | 0.923 [0.879, 0.948] |
| article | 0.5 | 156 | 0.503 [0.488, 0.574] | 0.02 | 0.000 [0.000, 0.000] | 0.995 [0.988, 0.999] |
| child | 0.25 | 4,498 | 0.000 [0.000, 0.000] | 0.55 | 0.044 [0.023, 0.064] | 0.698 [0.691, 0.705] |
| child | 0.5 | 4,498 | 0.167 [0.152, 0.179] | 0.33 | 0.068 [0.057, 0.090] | 0.820 [0.816, 0.823] |
| journal | 0.25 | 20 | 0.170 [0.000, 0.369] | 0.44 | 0.000 [0.000, 0.269] | 0.745 [0.695, 0.866] |
| journal | 0.5 | 20 | 0.425 [0.316, 0.620] | 0.22 | 0.077 [0.000, 0.295] | 0.871 [0.840, 0.974] |
| organisation | 0.25 | 47 | 0.181 [0.000, 0.275] | 0.42 | 0.233 [0.199, 0.271] | 0.720 [0.634, 0.822] |
| organisation | 0.5 | 47 | 0.377 [0.307, 0.483] | 0.22 | 0.217 [0.170, 0.257] | 0.879 [0.826, 0.897] |

**Paired check.**
- In the no-link fit of the same world, the same bridge entities have a fitted partner share of 0.000 (median, every facet and every world).
- The unmixed entities' fitted partner share changes by 0.000 (median) between the no-link fit and the bridge fit.
- So the fitted mixing comes from the planting, and it does not spill over onto other entities.
- Organisations are noisy even without planting: about one unmixed organisation in five gets a fitted partner share above 0.01.

**Why few tie cells hide the mixing (worked example).** Take a child bridge with 2 tie cells and m 0.25.
- Roughly, each tie cell lands in the partner dimension with probability 0.25.
- The chance that both land in the main dimension is 0.75 × 0.75 = 0.5625. Then the data contain no trace of the mixing, and no fit can find it.
- Observed: 0.55 of child bridges at m 0.25 get a fitted partner share below 0.01.
- At m 0.5:
  - both tie cells land in the main dimension with probability 0.5 × 0.5 = 0.25; observed, 0.33 of the bridges are below 0.01;
  - both land in the partner dimension with probability 0.25; observed, 0.15 are above 0.99.

The arithmetic is approximate, because where a tie cell lands also depends on the other entity's loadings. Still, it shows that most of the missing sensitivity for children, journals and organisations comes from the drawn data, not from the fit.

**Table 2.** AUC (bridges against unmixed entities, same fit) by the bridge's number of tie cells. Each cell shows:
- n = bridges per world in the band (median);
- AUC at m 0.25 / AUC at m 0.5, each median [min, max] over worlds.

AUCs are computed only in worlds with at least 5 bridges in the band; when fewer than 10 worlds qualify, the count is given.

| facet | 2 tie cells | 3–5 | 6–20 | 21+ |
|---|---|---|---|---|
| article | none | n 1.5, not computed | n 59: 0.864 [0.727, 0.924] / 0.989 [0.979, 0.998] | n 95.5: 0.951 [0.921, 0.974] / 0.999 [0.993, 1.000] |
| child | n 4,119: 0.691 [0.683, 0.699] / 0.813 [0.811, 0.817] | n 314.5: 0.734 [0.706, 0.774] / 0.862 [0.821, 0.882] | n 58.5: 0.830 [0.756, 0.891] / 0.937 [0.882, 0.969] | n 7 (9 worlds): 0.973 [0.899, 1.000] / 0.997 [0.968, 1.000] |
| journal | n 9.5: 0.701 [0.572, 0.952] / 0.854 [0.766, 0.952] | n 8.5 (8 worlds): 0.735 [0.697, 0.853] / 0.914 [0.849, 0.981] | n 2, not computed | n 1, not computed |
| organisation | n 27.5: 0.666 [0.596, 0.815] / 0.831 [0.760, 0.914] | n 15.5: 0.790 [0.660, 0.916] / 0.912 [0.849, 0.951] | n 4.5 (5 worlds): 0.815 [0.780, 0.933] / 0.972 [0.841, 1.000] | none |

Sensitivity rises with the number of tie cells in every facet. With 21 or more tie cells, child bridges are found about as well as article bridges.

### R2 — Do community links make unmixed entities look mixed? (link worlds, no bridges)

**Table 3.** Share of unmixed entities whose fitted partner share is ≥ 0.25, by facet and carrier. Values compare the no-link fit with the link fits of the same world; median [min, max] over worlds 1–20.
- The number in brackets after a facet is how many relations it is in.
- ″ = the same no-link value as the row above.
- "lost" = number of worlds (of 20) in which the link fit lost a community, at ρ 0.1 / 0.3 / 0.6.

| facet (relations) | carrier | no link | ρ 0.1 | ρ 0.3 | ρ 0.6 | lost |
|---|---|---|---|---|---|---|
| article (4) | article×affiliation | 0.007 [0.003, 0.012] | 0.008 [0.004, 0.013] | 0.009 [0.003, 0.014] | 0.009 [0.003, 0.014] | 0/0/0 |
| article | article×journal | ″ | 0.010 [0.005, 0.016] | 0.010 [0.005, 0.016] | 0.009 [0.006, 0.016] | 0/0/0 |
| article | article×article | ″ | 0.015 [0.007, 0.021] | 0.027 [0.006, 0.037] | 0.011 [0.004, 0.016] | 0/0/0 |
| article | child×article | ″ | 0.017 [0.012, 0.025] | 0.063 [0.053, 0.273] | 0.229 [0.166, 0.425] | 0/1/7 |
| child (2) | child×article | 0.037 [0.032, 0.054] | 0.085 [0.075, 0.107] | 0.149 [0.136, 0.368] | 0.278 [0.178, 0.391] | 0/1/7 |
| child | parent×child | ″ | 0.073 [0.068, 0.089] | 0.127 [0.117, 0.208] | 0.161 [0.151, 0.192] | 0/1/2 |
| parent (1) | parent×child | 0.055 [0.050, 0.061] | 0.154 [0.147, 0.164] | 0.317 [0.290, 0.321] | 0.472 [0.388, 0.485] | 0/1/2 |
| journal (1) | article×journal | 0.072 [0.000, 0.132] | 0.183 [0.067, 0.246] | 0.380 [0.317, 0.548] | 0.574 [0.450, 0.655] | 0/0/0 |
| organisation (1) | article×affiliation | 0.079 [0.040, 0.178] | 0.181 [0.139, 0.292] | 0.359 [0.310, 0.464] | 0.503 [0.451, 0.618] | 0/0/0 |

What Table 3 shows:
- **One-relation facets (parent, journal, organisation):** false mixing grows with ρ and is clearly outside the no-link range from ρ 0.1 on.
- **Articles under links in three of their four relations:** they stay clean.
  - The article×article rise at ρ 0.3 (0.007 → 0.027) is small.
  - It disappears at ρ 0.6, where the planted-link readings show that link kept in the core matrix in 20 of 20 worlds (4 of 20 at ρ 0.3).
- **Articles under a child×article link, and children under both of their links:** false mixing well outside the no-link range.
  - At child×article ρ 0.6, 7 of 20 fits also lost a community, so there the fit breaks down rather than absorbing the link cleanly.

**Table 4.** Can a planted bridge be told apart from an unmixed entity in a link world?
- Each cell is the AUC of bridges at m 0.25 (in brackets, m 0.5) against the unmixed entities of the link fit of the same world, worlds 1–10.
- The "no link" column uses the unmixed entities of the no-link fit instead.
- Values are median [min, max] over worlds. The first article row gives the lowest–highest median over its three carriers.

| facet | carrier | no link | ρ 0.1 | ρ 0.3 | ρ 0.6 |
|---|---|---|---|---|---|
| article | article×affiliation, article×journal, article×article | 0.922 [0.888, 0.949] (0.995) | 0.911–0.920 (0.993–0.995) | 0.894–0.921 (0.989–0.995) | 0.917–0.920 (0.995) |
| article | child×article | ″ | 0.899 [0.855, 0.929] (0.991) | 0.842 [0.672, 0.850] (0.972) | 0.687 [0.537, 0.746] (0.838) |
| child | child×article | 0.700 [0.694, 0.717] (0.829) | 0.643 [0.621, 0.654] (0.775) | 0.583 [0.441, 0.589] (0.718) | 0.520 [0.437, 0.583] (0.638) |
| child | parent×child | ″ | 0.673 [0.665, 0.684] (0.801) | 0.634 [0.510, 0.648] (0.760) | 0.610 [0.546, 0.621] (0.734) |
| journal | article×journal | 0.761 [0.648, 0.853] (0.875) | 0.680 [0.562, 0.770] (0.818) | 0.540 [0.439, 0.606] (0.709) | 0.402 [0.323, 0.546] (0.621) |
| organisation | article×affiliation | 0.735 [0.643, 0.839] (0.891) | 0.643 [0.560, 0.749] (0.808) | 0.520 [0.446, 0.609] (0.705) | 0.402 [0.338, 0.517] (0.605) |

For journals and organisations at ρ 0.3 the AUC is about 0.5. So an entity with a given fitted partner share is as likely to be an unmixed entity in a link world as a planted m 0.25 bridge. At ρ 0.6 the unmixed entities look *more* mixed than the bridges. This is E15's prediction for one-relation facets, now measured.

### R4 — Arm B: article bridges plus an article×article link (ρ 0.3) on the same pairs

**Recovery** of the link:
- numerator: the fitted share of the relation's tie weight carried by the four off-diagonal cells (0,1), (1,0), (2,3), (3,2) of the core matrix Z^(article×article);
- denominator: the planted share.

Outcome classes:
- **kept in the core matrix** if recovery ≥ 0.5;
- **community lost** if a joint match has cosine below 0.5;
- **absorbed** otherwise.

**Table 5.** Arm B against arm A (same worlds, same bridges, no link) and against the link alone (same worlds, no bridges). Worlds 1–10; median [min, max]; paired difference = arm B − arm A, per world.

| | m 0.25 | m 0.5 |
|---|---|---|
| bridge AUC, arm B | 0.896 [0.859, 0.911] | 0.989 [0.979, 0.993] |
| bridge AUC, arm A | 0.923 [0.879, 0.948] | 0.995 [0.988, 0.999] |
| paired difference (worlds where arm B is lower) | −0.032 [−0.049, +0.003] (9 of 10) | −0.007 [−0.015, −0.004] (10 of 10) |
| bridges' fitted partner share, arm B / arm A | 0.199 / 0.190 | 0.502 / 0.503 |
| unmixed articles with fitted partner share ≥ 0.10, arm B / arm A | 0.081 [0.061, 0.090] / 0.024 [0.015, 0.033] | 0.083 [0.063, 0.091] / 0.022 [0.011, 0.029] |
| link: kept / absorbed / community lost | 0 / 10 / 0 | 0 / 10 / 0 |
| link recovery | 0.00 in 8 worlds; 0.14 and 0.37 in two | 0.00 in all 10 |
| link alone (no bridges): kept / absorbed / lost; recovery | 1 / 9 / 0; 0.17 [0.00, 0.80] | same reference |

What Table 5 shows:
- **The bridges remain detectable.**
  - The AUC loss at m 0.25 (−0.03) has a consistent sign but is smaller than arm A's world-to-world spread (0.879–0.948).
  - The bridges' fitted partner shares are unchanged.
- **The link does not survive.**
  - Without bridges, 6 of 10 worlds kept 0.16–0.80 of it in the core matrix Z^(article×article).
  - With bridges, recovery is 0.00 in 18 of 20 fits.
  - Most of the link went into the loadings of *unmixed* articles: their share with fitted partner share ≥ 0.10 rose from 0.024 to 0.081, outside arm A's range.
- So genuinely mixed entities on a pair of dimensions make a real link on that pair more likely to vanish from the core matrix.
- **Caveat:** there is one fit per world, so the fit-to-fit noise of recovery is not measured. The link-alone reference already had 4 of 10 worlds at 0.00.

### R5 — Group-level homogeneity reading for journals and organisations

This is the existing reading for one-relation facets (GLOSSARY term 12), computed as for the planted links. For journals (organisations analogously):
1. Every article gets its fitted main dimension (its largest fitted membership share).
2. For each journal with at least 2 tie cells, its tie cells are counted by the main dimension of the article at the other end.
   - The journal's **main partner dimension** is the dimension with most of its tie cells.
   - Its **cross tie cells** are all the others.
3. Journals are grouped by main partner dimension. In each group:
   - **μ** = sum of cross tie cells / sum of tie cells: the group's pooled cross share.
   - **φ ratio** = the spread of the journals' cross shares, divided by the spread expected if every journal in the group had the same cross share (100 simulated redraws).
     - A pure community link gives every journal of a dimension the same cross share, so φ ratio ≈ 1.
     - Mixed journals concentrate the cross tie cells, so φ ratio > 1.
   - **Link-compatible share** = the part of μ that one common cross share could explain while still leaving as many journals with no cross tie cell as observed. 1 = all cross ties are compatible with a link.
   - **Pure share** = the share of journals with no cross tie cell.
4. The values are averaged over the 4 groups, weighted by tie cells.

**Table 6.** Homogeneity reading, median [min, max] over fits. No link: 50 fits. Bridges: 10 fits (worlds 1–10, not paired with the no-link fits). Links: 20 fits.

| facet | world | μ | φ ratio | link-compatible share | pure share |
|---|---|---|---|---|---|
| organisation | no link | 0.259 | 1.53 [1.46, 1.65] | 0.77 [0.72, 0.82] | 0.51 |
| organisation | bridges m 0.25 | 0.261 | 1.52 [1.46, 1.56] | 0.78 [0.74, 0.80] | 0.50 |
| organisation | bridges m 0.5 | 0.264 | 1.51 [1.45, 1.59] | 0.78 [0.74, 0.81] | 0.49 |
| organisation | link ρ 0.1 | 0.304 | 1.43 [1.32, 1.54] | 0.88 [0.81, 0.91] | 0.41 |
| organisation | link ρ 0.3 | 0.363 | 1.24 [1.16, 1.33] | 0.98 [0.94, 1.00] | 0.29 |
| organisation | link ρ 0.6 | 0.405 | 1.14 [1.09, 1.20] | 1.00 [0.97, 1.00] | 0.23 |
| journal | no link | 0.391 | 2.59 [1.98, 3.02] | 0.66 [0.57, 0.75] | 0.44 |
| journal | bridges m 0.25 | 0.392 | 2.23 [1.95, 2.68] | 0.76 [0.59, 0.87] | 0.39 |
| journal | bridges m 0.5 | 0.399 | 2.17 [1.87, 2.38] | 0.78 [0.71, 0.87] | 0.38 |
| journal | link ρ 0.1 | 0.419 | 2.27 [2.02, 2.74] | 0.79 [0.70, 0.87] | 0.35 |
| journal | link ρ 0.3 | 0.463 | 1.87 [1.61, 2.19] | 0.89 [0.82, 1.00] | 0.26 |
| journal | link ρ 0.6 | 0.493 | 1.62 [1.36, 2.04] | 0.98 [0.81, 1.00] | 0.22 |

What Table 6 shows:
- **Links move the reading as designed:** as ρ grows, the φ ratio falls towards 1 and the link-compatible share rises to 1.
- **Bridges do not move it the other way.**
  - Organisation bridges look the same as the no-link world.
  - Journal bridges shift slightly in the *link* direction, stay inside the no-link range, and coincide with link ρ 0.1.
- **Why:**
  - The no-link worlds already contain mixed and pure entities (φ ratio 1.5 for organisations, 2.6 for journals).
  - Planting moves pure entities (cross share 0) to a cross share near m, which is close to μ (0.26 for organisations, 0.39 for journals).
  - That narrows the spread instead of widening it.
- So R5 can flag a strong link (ρ ≥ 0.3) but cannot confirm mixed entities; a weak link and bridges give the same values.

### What this means

**Necessary for the method note** (proposed points, not decided):
1. **Articles:** a mixed article in a real fit can be read as a genuinely mixed article.
   - Planted mixing is found (AUC 0.92 at m 0.25, 0.995 at m 0.5) and its size is recovered (0.19 for 0.25; 0.50 for 0.50).
   - Links in three of the four article relations do not imitate it.
   - Exception: a link in child×article (ρ ≥ 0.3) would show up as extra mixed articles on the linked pair.
2. **One-relation facets (journal, organisation, parent):** a mixed loading reads as "mixed entity or community link". The two cannot be separated, either at entity level or with the homogeneity reading.
3. **Entities with few tie cells:** a fitted partner share of 0 says little, because with 2 tie cells the data often contain no trace of mixing. Mixing readings for children should be reported by tie-count band: AUC 0.83–0.94 with 6–20 tie cells, 0.97–0.997 with 21 or more.
4. **Arm B:** when mixed articles exist on a pair of dimensions, a real link on that pair tends to disappear from the core matrix and to show up as extra mixed articles. So a diagonal core matrix does not rule out a link between dimensions that share mixed entities.

**Proposed next steps (not decided):**
- **R3 (proposal 2)** asks whether each of an entity's relations separately supports its mixing. The RL-516 plan made it conditional on R1 and R2 overlapping. They overlap for articles under child×article links and for children under both of their links, so R3 is now triggered for those cases. It uses saved fits (no new fits); I would write its design first.
- **Approach-1 arm:** 16 of 60 fits have finished (array tasks 0–1, last one at 23:38). Tasks 2–7 have no log yet, so they are presumably still waiting in the queue; I cannot see the queue from incline. I will run its readings when all 60 are in.

**Curiosity, not needed:** why child×article links contaminate articles. One plausible reason is that child×article carries most of an article's tie cells, so mixing an article costs little in its other relations. Not tested.

### Housekeeping

- Code and outputs:
  - readings script: `fit/planted_bridges_readings.py`;
  - results: `fit/results/planted_bridges/readings.json` and `.log`;
  - entity-level arrays on RDS: `m1_fits/readings/planted_bridges_entities.npz`.
- Fixed before reporting: the R2 summary took its columns from the first world only, which dropped the organisation AUCs. It now uses all worlds.
- Matching check: in 6 of 420 fits the per-facet matching differs from the joint one. All six are link worlds that lost a community (child×article or parent×child, ρ ≥ 0.3), so no bridge reading is affected.
- Recorded as RL-520 (design doc, RUN_LOG, M1_PROGRESS, ROLLING_NOTES), committed and pushed.

## Owner questions in progress (2026-11-27, W4 follow-up; RL-413–418) — address one at a time

Owner: "Each of these points may require large cognitive efforts from you. Therefore, you can register them to rolling
notes and address one by one."
1. **Three units for the tie-weighted W4 reading** (owner: "I'd actually consider making analysis with all 3 units"):
   (a) article pairs weighted by co-author tie value; (b) article level — each article's tie-weighted mean
   co-membership with its tied articles, mean over articles; (c) person level — mean co-membership among a person's
   articles, mean over persons. Same weights in both approaches. — DONE (RL-420), content-dependence check DONE (RL-421)
2. **Representation artefact?** My statement "ideas enter through which articles people write, not through a separate
   association between people and ideas" may be an artefact of linking authors to semantics only through articles.
   Owner's counterfactual: an author×semantics relation, or an author×article×semantics tensor (MetaFac allows it).
   Give a view on the artefact explanation. — ANSWERED 2026-11-27 (view: partly a representation artefact; the
   statement is withdrawn as a claim about the world and restated for this model; a second candidate artefact is
   the granularity of child hyperedges; staged test proposed: data check at child and parent level, within-fit
   content-dependence check, then optional author×child counterfactual fits; tensor only long-term). Owner replied:
   author×semantics is a huge assumption (negotiated wording, editors/reviewers); parents almost unique; W reduces
   granularity. RL-419 data readings; counterfactual fits and parent check dropped from the proposal; remaining:
   within-fit content-dependence check (exact count, Jaccard, W-aware; λ_child off vs on). Awaiting owner.
3. **Is the inequality of mean article memberships (m_k, Σ_k m_k²) explanation theory or observation?** Has it been
   manipulated to test whether λ_child then still adds grouping the data do not support? (Answer so far: observed
   co-variation plus a counterfactual on fitted memberships, not an intervention on the fit.) — ANSWERED (RL-423:
   no seed-level co-variation; descriptive, not a mechanism; in-fit intervention offered, not recommended now).
4. **(2026-11-27, later)** Wording of "level of a person's article grouping is mostly social": owner asks for caution
   (no direct author–semantic link in the model; co-authorship entangled with shared affiliation). — ANSWERED
   with a cautious restatement; awaiting owner.
5. **Which side, social or semantic, has the stronger effect on an article's placement?** — ANSWERED: existing
   readings only partly tell (Part B overlaps confounded by profile concentration; loss-weight shares fixed by W1);
   cue-competition reading RUN (RL-422). Wording (point 4) agreed by the owner with person counts added (RL-422).
Agent incident (owner's point, 2026-11-27): a web-fetch Agent call was attempted without permission (blocked, did not
run); memory rule extended to every Agent type.
W4 DOCUMENTED 2026-11-27 (RL-424: design doc, GLOSSARY E7, M1_PROGRESS). Main W4 unit DECIDED: article level (RL-425).
Extra-seed fits NOT run (owner, RL-426); check W4 CLOSED. Stage 1 FINISHED (RL-427); D1 analysis SUBMITTED by the owner
(RL-428); the four extra D1 readings written (RL-429: idea-coherence job `fit/slurm/d1_extra_idea.sh` awaits the owner;
entity totals done; re-check and text material run after D1 / stage 2). Re-check DECIDED (RL-430): "second-best J*",
contradiction definition, J* = J1 → J2. D1 READ (parts 1–4a, RL-431–435): default J* = J2 in both approaches;
M2 shared-start correction DECIDED (RL-435); damping arm planned for study B. D1 report complete (4b, RL-436);
journal–semantic step 1 read, step 2 job `fit/slurm/d1_journal_semantic.sh` awaits the owner (RL-437). Stages 2–4
decisions RL-438 (stage 4 = final refit; 10 × 5 at K₁, K₂; re-check arms J1 + J4; 3d at J* and without journals).
Stage 2 at 10 × 5 throughout (RL-439); paired-seed rule (RL-440); D1 text check + quantitative checks done (RL-441–443);
owner proceeds with J* = binary journals (RL-444, contingency for K ≥ 20). Next: stage-2 code (open: λ_child at
non-coarse K), study B plan, reports. UPDATE 2026-11-29: λ option A decided, stage-2 jobs built and
SUBMITTED (RL-445/446); stage-2 analysis written and tested (RL-447), band reading B1 decided (RL-448); run
`PYTHONPATH=. python -m fit.stage2_analysis --journal --out fit/results/stage2/stage2_analysis.json` after m1_stage2_post. Content-dependence check run (RL-421). UPDATE 2026-11-30: stage 2 at 1,998 / 2,400 fits (K 32 running); idea coherence of the stage-1 arms READ (RL-449): binary journals neutral on the reference reading at K 5–13, lower at K 20; damping restores; 0.65 costs idea coherence, most with journals.

## State (2026-11-25, ticket 107 M1 — stage 0 closed except λ-calibration extras; designing stage 1 (D1))

Records: RUN_LOG RL-371–RL-394; design doc entries 2026-11-24/25; FINDINGS §33 (weighting trades idea for social
coherence), §34 (regulariser beats child×child relation); D1_journal_preregistration.md §8 (update 2026-11-25).
**Decided 2026-11-24/25 (owner's words in the design doc):** held-out score uses main-setting weights; coverage group
level; item (l) closed (sufficient members: tiers core ≥ 0.5 / member ≥ 0.3, child + article facets required, robust
minimum median − 2.5 × scaled MAD on log counts, zero always fails; member-mass reading reported); W1 in both approaches,
0.65 weighting arms in both approaches for stage 1 / 3; λ rule C with amendment → r* approach 1 {3: 0.3, 5: 0.3, 8: 0.45,
13: 0.3, 20: 1.0}, approach 2 {3: 0.3, 5: 0.3, 8: 0.3, 13: 1.0, 20: 1.0}; stability compared only at equal r (decision A);
regulariser kept over the child×child relation (decision rule; FINDINGS §34); stage-1 counting fraction 0.2 (stricter
fractions to discriminate ties); stage 1: both studies, B after A; 10 hold-out groups × 5 seeds; all five coarse K;
D1-M1 restated (semantic-equal existence; value reported; Δ = Jx − J1; δ = 10 % of J1's semantic gain, hold-out
half-split margin reported); D1-M2 restated (articles primary; Track A / B + co-membership agreement; permutation test of
cross- vs within-arm agreement, 999 label shuffles within groups). Banned term recorded: "neighbour" (memory).
**W4 swap DONE (RL-413): no flag in any cell (2 of 5 not testable); stage-1 λ unchanged. **Stage 1 SUBMITTED 2026-11-26 (RL-414)** → then `bash fit/slurm/d1_analysis.sh`. W4 corner levels (RL-415) reported: term adds content-independent grouping of a person's articles (not caught by flatness); 2 cells not testable; options put to the owner.** **λ text check deferred to after stage 2 (RL-407). Stage-1 jobs A built (`fit/slurm/stage1.sh`, 4,500 fits, not submitted); J4/J5 under KL DECIDED (RL-408: mass restored, J5 = 1/n_j; job list unchanged); submit after W4 is read. D1 analysis code WRITTEN + tested (RL-409, `fit/d1_analysis.py`, job `fit/slurm/d1_analysis.sh`); 4 implementation choices: (a) per comparison + (b) journal excluded DECIDED (RL-410, code changed, tests + stand-in pass); (d) Holm across the robustness pairs' M2 tests DECIDED (RL-411, coded); (c) step 3 = C4 DECIDED (RL-412, coded, 13 tests pass). D1 analysis code complete for the decided rules; still missing: idea coherence, entity-total diagnostic, stage-2 re-check, text-check material.** **Open, in order:** (1) [done: D1-M2 minimum 5 %, 10 % reported, Track A articles decides, RL-395];
(2) [done: D1-M3 restated — c_r = KL deviance explained vs degree-only, realised share = share of weighted loss
reduction, flag unchanged, RL-396; FINDINGS §35 approach-2 article×article below degree-only]; (3) D1-M4: permutation test + Holm (also D1-M2), 9,999 arm shuffles, 10 × 5 confirmed (RL-397); minimum Δ̄ ≥ 0.2 DECIDED (RL-399; K 20 noise check RL-398); (4) [done: D1 decision rule decided, RL-401/402 — journal problem at ≥ half of candidate K]; (5) [done: stage-1 point 6, robustness arms placed (study A; damping at J2; 0.65 at J1+J2; 5 K; λ as W1; stage-3 0.65 runs unless dominated / dominating, RL-403/404]; then remaining λ-calibration steps (swap with the term on; optional λ text
check), study B λ-calibration grid + run, stage-1 job build. Reports pending: member-mass reading
(sufficient_members.json "member_mass"). Housekeeping: membership-readings summaries with corrected R5 flag;
KL-NMF/PLSA reference check; later-stages summary; representation-invariance limitation.

## Older state (2026-11-24, ticket 107 M1 — stage 0 nearly closed; W1 kept; report 3 (λ calibration) next)

Records: RUN_LOG RL-348–RL-370; design doc entries 2026-11-23/24; FINDINGS §33; M1_PROGRESS.
**Decided 2026-11-23/24 (owner's words in the design doc):** item (l) option (a) (coverage only filter; membership
readings reported: per-entity agreement R1, co-membership agreement R2, placement R3, circularity check R4, flags R5 —
R5 corrected to each entity's own chance, RL-363); coverage acts at group level, per-fit reported; held-out decision
score uses the approach's main-setting weights (fallback: gain over degree-only reference); weighting: W1 kept in both
approaches (R-b's 0.65 for approach 2 not adopted after community readings, FINDINGS §33: social pull trades idea
coherence for social coherence); arm at semantic share 0.65 in both approaches for stage 1 / 3; R2 tie-break no longer
"largest r" (variant chosen with report 3: smallest r in band, or child×article-gain guard); child×child as a relation
deferred; idea- vs people-led text check deferred until after stages 1–2. Guidelines: numbered captioned tables; effect
size + yardstick for every difference (SESSION_PROTOCOL C.12).
**Key findings:** placed rule's Track A gap partly circular (a fifth to a third; child most); unstable entities ≤ 1–3 %;
more ties → more stable at equal spread; word term flattens W-tied child hyperedges (70 % of facet) and beyond moderate r
reverses held-out gains (RL-364); Track A rewards flattened memberships (open problem).
**Next:** see the reply listing open items (q / m; report 3 with R2 variant and flattening; Track A vs flatness; study B
λ grid; stage-1 design; housekeeping).

## Older state (2026-11-23, ticket 107 M1 — stage 0 done in both studies; λ calibration (A) and W3 check re-running)

Where things stand: `fullscale_pipeline/m1/M1_PROGRESS.md`; RUN_LOG RL-295–RL-347; design doc entries 2026-11-19…22.
Study A = build with genre hyperedges (`psych_trial_v3`); study B = without the 953 genre hyperedges
(`psych_trial_v3_nogenre`, stages prefixed `B_`; scripts read B with `M1_STUDY=B`).

**Decided 2026-11-19…22 (owner's words in the design doc):** C3 (each study its own K / λ, also fitted at the other's);
pass 3 grid K 3 / 5 / 8 / 13 / 20 × r 0 / 0.3 / 1; J1 (λ per K, then K); mono-domain report only in stage 0; option (b)
(existence band; value reported only; candidates chosen by inspection / text check; applies to stage 2); B2 (a K enters the
band at its best r, carried at r*); no K = 32 in stage 0 (stage 2 fits it); study-B repeats at K 13; G0 (no spread guard;
words / W neighbours are legitimate context); λ rule R2 (value reported only; tie-break by stability on facets other than
child hyperedges, > 2 paired SE, else largest r); λ calibration point 1 (all coarse K, new r 0.45 / 0.6 / 0.8 or 1.5 / 2 / 3);
W-c (swap measure first) → swap measure is the swap's reading; affiliation-closure proposals 1–3; log-damping wording
final (with the clause "relative to the same relation undamped, under whichever relation scaling the main setting uses");
W3 check approved; item (l) entity criterion = coverage rule, c = 0.5 (replaces the placed rule; placed kept as a reading);
text check (optional) permitted, runs at the chosen r.
**Stage-0 candidates:** study A approach 1 K {5, 8, 13, 20}, approach 2 {5, 8, 13}; study B {5, 8, 13, 20} in both.
**Key findings:** existence flat over K, value falls with K (option b); genre causes the K 20 T1 failure; without genre
stability lower (model-wide, RL-306) and people's grouping follows ideas more (swap measure RL-332–334, effect sizes);
author×affiliation closure > 1 from single-affiliation persons / small organisations (approach 2 smaller, RL-322/324);
W term spreads ideas towards their word neighbours (RL-325–327); **under KL with Frobenius scaling the semantic domain has
83–90 % of the data pull (not 50 %); the L2.1/L2.2 recheck pre-registered for KL was missed (RL-339) → W3 check.**
**Running (CSF3):** λ calibration A resubmitted (fits 25132000, post 25132001; 48 missing fits); W3 check resubmitted
(25132002 / 25132003; 2 missing). First check completeness (1,500 / 240), then report: W3 first (decides W1 keep vs
W2 mass weights; W2 would redo λ calibration), then λ calibration (report outline in the last reply before compaction:
completeness; r* by R2 with paired effect sizes — K 3 picks the smaller r; highest-grid-value rule not triggered
provisionally; K protocol; pass-3 readings at new r incl. a would-be V1 at approach 2 K 20 r 1.5; what follows: λ per K for
stage 1, W-a design p 0 / p 1 × 5 groups ≈ 400 fits, text check sample).
**Next, one by one (owner 2026-11-23):** (1) go-ahead to remeasure readings that used the placed rule under the coverage
rule (list RL-344 / reply: stability gate, ghost, alignment vetoes; λ-rule stability guard; Track A levels incl. start
tie-break and stability tests 1–3; placed-share flag; membership-mean view; S3 gate 1; sufficient members); (2) approve
q = 0.5, m = 1 (members among covered entities; sensitivity q 0.3 / 0.7, m 3); (3) study B's λ calibration grid (B's r*
at K 20 is 0 → steps between 0 and 0.3). Later: stage 1 design points; stage-1 counting fraction; KL-NMF/PLSA reference to
verify; later-stages summary section in the design doc (offered); representation invariance noted as a limitation.
**Standing rules added:** effect size and significance always weighed (SEs over seeds / hold-out groups are noise
yardsticks, not p-values).

## Older state (2026-11-13, ticket 107 M1 — held-out criterion and fractions decided; wiring next)

**Decided 2026-11-11 to 11-13** (end of `plans/ticket107-m1-chunk12v3-design.md`; RUN_LOG RL-214–RL-218):
- float32 default; hybrid start (NNDSVD on a seed-specific 80 % of visible anchor ties), share stays 0.8.
- Held-out criterion two-part (option D): existence = AP within tie-count classes (row band × column band of visible
  ties, bands 1, 2–3, 4–7, …; empty cells × s; classes averaged by hidden ties); value = partial Spearman among hidden
  ties controlling for the two tie counts and their product, child×article and child×parent only (0.5/0.5); existence
  weights 0.375/0.375/0.25 (affiliation matrix of the approach). Reported: uncorrected AP, AUC (overall, by band),
  degree-only rule (row ties × column ties), plain Spearman. Combining rule b: K band by existence, value only removes
  K values; S3 and C1 equal guards (each fails at a loss > 1 SE). Across approaches semantic-only score stays primary.
- Training unchanged (no two-part model). Step-size fraction 0.03 for both losses (option b: rule from the smallest fraction converging at every K; 0.01 does not converge at K = 20) (`fit/plan.py` FRACTION; stage 0
  pass 1 now float32).
- Findings: fits barely beat the degree-only rule on uncorrected existence; hidden-tie values fall with tie counts
  while predictions rise (plain Spearman −0.55 to −0.79) — revisit at λ_child calibration.

**2026-11-13 later:** two-part criterion wired (RL-219); fraction 0.03 both losses (0.01 does not converge at K = 20);
S0-M2 = two-part (option B); stage-0 comparison code `fit/stage0_compare.py` (RL-220; margins RMS of the two losses' half-split
margins; candidate K = union of both losses' bands; placed-share flag with Cohen's h ≥ 0.2); item (l) forms decided (placed
rule is the criterion; exclusions only for equal-vote membership measures). Open: l4 sizing primary; stage 0 needs permission.

**Next (older):** wire the two-part criterion into `run_fit.py` measures and `aggregate.py` (K band, S3, C1 currently read
`heldout_combined` error scores); then stage-specific comparison modules, item (l), timing test with terms on,
stage-0 pass 1 (needs owner's permission). Push via port 443 (memory reference-github-push-port443).

## Earlier state (2026-11-06, ticket 107 M1 — D1 and stage 0 pre-registered; §8.2 begins)

**Done 2026-11-03 to 11-06** (design doc addenda from 2026-11-03 (2) on; `plans/ticket107_layer2/`):
- L2.6 complete: held-out captured share; per-fold recomputation; scoring weights; band = one-SE rule on the mean over
  hold-out groups of seed means; K = 32 unconditional, coarse-to-fine inside wide intervals, extension beyond 50 by ×1.25.
- D1 (journal weighting) pre-registered: `D1_journal_preregistration.md` (measures, rule, Dunnett with own error,
  999 shuffles, K reading rule, one J* per approach with cross-fits). δ from seed halves ÷ √2 everywhere.
- Hold-out: 10 groups drawn, stage 1 uses all 10, stage 2 groups 1–5; documentation clarified (10% of eligible ties).
- Stage 0 (loss: squared error vs KL) decided and pre-registered: before λ calibration and stage 1; J2, A0, terms off,
  coarse K, groups 1–5, conditional K = 32, re-check at final K; no planted worlds; measures membership agreement,
  held-out ranking (AUC 3+ band; owner's periphery hypothesis), cross-scoring, seed stability, per-entity AUC; text
  check optional; decision rule with squared error as default.
- Reference check of all citations (addendum 2026-11-05 (3)); plan totals 8,000 fits at S = 10.

**Next:** §8.2 in the agreed order — step 1a (principles I: role of each layer under the new selection; when an outer
penalty gets an in-loop counterpart), 1b, then in-loop mechanisms 2–6, placement map and Optuna (7); outer loop 8–12
can follow while stage 1 runs (conditions in addendum 2026-11-05 (2)). Then the M1 fit code (both losses), time one
fit, set S. Open: RDS quota for archiving U/Z (≈ 50–70 GB); delete `psych_trial_v1`? (ask).

## Earlier state (2026-11-01, ticket 107 M1 builder)

**Current work:** chunk12v3 builder for the Psychology trial (**2,136 articles** after RL-204/205) — written, checked,
committed (b590d57); **full build not yet run: waiting for the owner's go** (estimate 5–10 min, < 3 GB; output to a new
directory on RDS). Record: `plans/ticket107-m1-chunk12v3-design.md` addenda 2026-11-01 (1)–(5); RUN_LOG RL-204, RL-205.
- Layer 1 all decided: article×article option (c); partial row normalisation of article and parent rows; two idf
  (`idf_article`, `idf_parent`); child×parent n = nested + 0.6325·cousin; soft model-name ladder in W incl. lineage
  tiers (weights 0.5, same design from scratch 0.25, unchecked 0.25); Grover false positives removed per article
  (`corpus_statistics/focal_false_positive_units.csv`); pegboard "GPT" articles dropped.
- Code: `fullscale_pipeline/m1/` — `chunk12v3.py`, `model_name_map.py`, `test_chunk12v3.py` (41 checks),
  `trace_chunk12v3.py` (real records; brute force = prefix filter for W).
- After the build (permission asked): measurements agreed earlier (cost of hidden empty cells; eligible hyperedges;
  column normalisation for hyperedges with no tie in W); report new numbers next to the old (trial lost 3 articles and
  15 Grover units). Then layer 2, §8.2 mechanisms, KL version of M1, full-corpus "GPT" homonym screen.

## Earlier state (2026-10-21, after RL-169; history)

**Current work:** ticket 107 P1 (data quality) — corpus extension and incremental pipeline **done**; next is the G3
production rerun. Records: RUN_LOG RL-155 to RL-169; method `fullscale_pipeline/retrieval/STAGE_AB_METHOD.md`
(Stage A/B rules, F2 and statement manual checks with the exact reader prompts); run plan and results
`fullscale_pipeline/INCREMENTAL_RUN.md`; lists `fullscale_pipeline/retrieval/stage_b_lists/`.

**Done (2026-10-19 to 10-21):**
- Full-text candidate search → downloaded corpus `LCS/pure_text_corpus_gap/` (118,590 files).
- Stage A (original preprocessing on the new files, P0–P2 with the new matcher `focal_terms_v3.py`, two matcher bugs
  found and fixed) and Stage B (release-date and homonym hit rules; F0 all hits rejected, F1 AI-use statement only, F2
  ambiguous only). F2 manual check: 12 Haiku batches + assistant (neural-LM rule: only *neural* language models are
  focal). **New articles kept: 15,563** (`gap_stage/gap_article_list_after_ab.txt`; 5,821 from 2026, kept for now by
  owner decision).
- Current corpus cleaned by the same rules: 980 articles excluded (`LCS/article_exclusions_stage_b.csv`: 789 statement
  only, 104 all hits rejected, 87 F2 other sense) and false hits inside kept articles removed.
- Incremental pipeline (P2 v3 on the current corpus → P6 on CSF → P7 with frozen REF ids → G2 on CSF + local → merge):
  **`PG/g2_v3_1/` — 49,346 articles (33,783 current, 15,563 new), 816,678 sentences, 825,693 units, 12,690 citation
  works; all traceability checks passed** (`check_report.json`).
- Error found and corrected (RL-169): the broad statement rule had removed ~6,200 research sentences inside kept
  articles; all 6,205 checked by Haiku readers + assistant: 1,222 statements removed, 4,983 restored.
- Design decisions recorded: G3 item 11 (sentence-scoped cousins; typed links contains / co-occurs / embedded; no
  parent–parent links) and the ticket-107 addendum (separate nested vs co-occurring relations; frequency-based
  down-weighting of generic material, to be tested).

**Remaining, in order:**
1. **G3 production rerun — DONE (RL-175, 2026-10-22).** CSF check 23664260 passed; array 23664753, 50/50 tasks exit 0,
   0 problems; merged to `PG/g3_v2/`: 41,778 valid articles, 6,953 excluded, 615 without a parent; 804,702 units,
   905,585 parents, 2,082,569 cousins. Inputs: RL-171–RL-174 (lists for the merged corpus, v3 matcher, checkpoint fold,
   group-4 decisions incl. Haiku review and the model/method line, homonyms, statement check).
1b. **G3 final rerun — DONE (RL-176 to RL-182, 2026-10-23).** Model names one atom per model at tier level (vendor names to
   the family), word clean-up, notation units removed; second reading by Sonnet (κ 0.96–0.98, STAGE_AB_METHOD.md §8);
   incline run: `PG/g3_v2/` 41,752 valid, 641 invalid, 6,953 excluded; audit 0 problems. Kept: `PG/g3_v2_rl175/`, `_rl178/`.
   Open, small: ~60 checkpoint settings in reversed or glued forms (base-BERT, Mistral7B); formula fragments with Latin
   variables inside prose (salign, cctx) not measured; lower-case hub spellings (xlm-roberta-base) not matched by the v3
   matcher (upstream). **Next: M1 merge discussion (ticket 107)**; to do there: count semantic sparsity under different
   model-merging levels (design doc addendum 2026-10-22).
   RL-183 (D5 read, open points measured): asides misattach a focal term in about 8–12% of 2,832 aside units; words glued
   across an em dash become junk atoms (ai_the, sam_is …; 1,129 occurrences incl. legitimate en-dash compounds and ranges);
   numbers to be left out of the modelling in M1 (owner).
1c. **G3 RL-185 rerun — DONE (2026-10-23).** G2 dash re-parse (13,050 sentences) merged to `PG/g2_v3_2/` (G3's input
   now); A1 name rules, formula-token rule, lower-case hub spellings (730 mentions), GPT-OSS/J/Neo joined (917). Incline run:
   `PG/g3_v2/` 41,754 valid, 639 invalid, 6,953 excluded; audit 0 problems; kept `PG/g3_v2_rl182/`, `_rl185_try/`.
   CSF check renewed, not yet run on CSF (optional: `sbatch PG/scripts/g3_v2/check_csf_g3_v2.sh`).
   **Open, waiting for the owner:** A3 part 2 — 688 distinct sentences (833 spellings) in 307 valid articles lost upstream
   because the v3 matcher missed lower-case spellings; needs P2 with the extended matcher -> P6 -> P7 (frozen REF ids) ->
   G2 -> merge `g2_v3_3` -> G3. Then B3 (author dedup stats, 2026 decision), B5 housekeeping, M1 discussion.
1e. **Metadata and author identity — DONE up to the subset choice (RL-187 to RL-192, 2026-10-24/26).** Working corpus v2
   = RL-186 valid minus 113 retracted = 41,640 (`corpus_statistics/working_corpus_v2_pmcids.txt`); PubMed and OpenAlex
   metadata for all (bylines, affiliations, NLM journals, OpenAlex works, institutions, topics); B5 housekeeping
   (RL-155b; `LCS/article_whitelist_v3_1.txt`). Author rules decided (owner), methods in
   `fullscale_pipeline/AUTHOR_IDENTITY.md`: 1d PubMed ORCID preferred; R3 faulty ORCID labels removed; R2 and R6 delete
   bylines under OpenAlex IDs that cannot be deduplicated with certainty (306 + 844 bylines, 7 articles leave); R1 merge
   through shared ORCIDs; R4 strict linking of the 12,150 unidentified bylines; R5 institutions to the nearest
   university parent. Simulated, not yet applied: the author table is built after the subset choice. The OpenAlex key is
   given by the owner in the dialog when needed, never stored.
   **Trial subset (RL-193, 2026-10-26):** owner chose a discipline-based subset; candidate table built
   (`corpus_statistics/subset_candidates.py`, `subset_candidates.json`, per-article CSV; NLM Catalog cache). NLM Broad
   Subject Terms unusable as the source (54% coverage, megajournal "Science"); OpenAlex primary-topic field used. Coverage
   flat across fields; model diversity vs subfield structure trade off. **Chosen: Psychology (primary topic).** Non-LLM "language model" mentions demoted (RL-196, targeted G3 rerun into
   `PG/g3_v2_lm_demotion/demoted/`, 93 articles out); field review (RL-197/198, owner dropped 20, 2 pending):
   **trial list `corpus_statistics/psychology_trial_pmcids.txt`, 2,139 articles** (RL-199/200).
   **Data preparation (RL-200):** institutions → organisations (`institution_organisations.py`, 2,716 → 2,570); author
   table (`author_linking_v2/author_table.py`, reproduces the simulation; Psychology 10,051 persons). Open for the owner:
   research organisations, health systems, French experimental universities, no-ID bylines, 4 no-PMID articles; A3 part 2
   proposed deferred (14 Psychology articles). Next: weighting inside each matrix, then the chunk12v3 builder.
   **Next:** then A3 part 2 (lost sentences), then the M1 author table and matrices.
   **2026-10-26/27 (RL-201 to RL-203):** owner decisions on organisations (research organisations not merged; health
   systems merged with safeguards; French experimental universities stay groupings) → 2,716 → 2,519 (+PMC header: 2,520);
   4 no-PMID articles' bylines from the PMC header aligned to OpenAlex (21/21, `pmc_header_bylines.py`); trial list
   2,139, nothing pending. **A3 part 2 DONE (RL-203, 2026-10-27):** 379 recovered sentences in 180 articles
   (`PG/g2_v3_3/`, G3 rerun: audit 0, no status change; RL-186 output kept as `PG/g3_v2_rl186/`, old demotion run as
   `g3_v2_lm_demotion_rl196/`); trial +33 sentences in 11 articles, trial list and LM demotion unchanged. Error found and
   fixed during the run (9 cleaned sentences re-added by P6; G2 joined 7 hub spellings). **Next:** weighting inside each
   matrix (design doc §5 item 3), then the chunk12v3 builder.
   **2026-10-27 relations and regularisers (design doc addenda 2026-10-27):** matrices child×parent, child×article,
   article×journal (+ author×article, author×affiliation in approach 1; article×affiliation in approach 2);
   child×child = regulariser (idf-weighted Jaccard, τ 0.4, ≥5 ties); article×article = relation matrix in approach 2, regulariser as
   fallback (CORRECTED 2026-10-29: the assistant had wrongly recorded the regulariser as the owner's choice; damped Jaccard weight); no affiliation×affiliation. Penalty (λ/N)ΣΣ(W_ij/d_i)‖p_i−p_j‖², λ outside
   Optuna, calibrated on held-out ties at every K (one λ if the optima agree, else nested hold-outs). Since decided (2026-10-27/29): squared
   Euclidean, divide by N, τ 0.5 arm, warm-up 300, citation/URL tokens masked, full gradient (stop-gradient withdrawn),
   GLOSSARY.md, W by brute force with prefix filtering alongside. Decided 2026-10-29: λ per K (paired ~2 SE test, else
   nested hold-outs); fallback article×article regulariser same form, order floor → λ_child → λ_article; idf over the trial
   subcorpus; k≈11 only as an arm if λ_child gives no gain. Hold-out decided 2026-10-29 (design doc addendum 2026-10-29: 10%, stratified, 10 groups/5 used, eligible from 2 ties, article×journal excluded, held-out score = main λ criterion). Layer 1 decided 2026-10-30 (addendum 2026-10-30): child×article log(1+tf)·idf with row ← row/‖row‖^½; one child×parent matrix, cousin tie = half a nested tie's influence (1/√2 under squared error); order layer 1 → loss (squared error vs KL) → layer 2. Layer 1 completed 2026-10-30/31 (design doc addenda 2026-10-30 (2), 2026-10-31, 2026-10-31 (2)): author×article 1/√n; author×affiliation and article×affiliation split bylines 1/k, rows scaled to squares summing to 1; journals binary, no idf; article×article diagonal masked; child×parent n = nested + 0.633·cousin occurrences, value idf·log(1+n), idf over parents; model names kept at tier level with soft similarity in W (0.95/0.8/0.66/chatgpt 0.5/domain-adapted 0.5); unknown affiliations missing cells; M1 built for squared error first (KL version later for the β comparison); per-entity fit and coverage reporting planned; background component deferred. Next: builder chunk12v3 (needs owner permission to run), then layer 2 and the §8.2 mechanisms agenda. Pending owner: missingness technique (missing cells vs
   placeholders), later.
1d. **G3 RL-186 rerun — DONE (2026-10-24).** G2 positions pass (`PG/g2_v3_2_pos/`, 825,554 of 825,698 units exact):
   provenance per hyperedge; focal names replaced and placed by their own positions (two pre-existing errors fixed);
   contrast words kept (without, versus, than, unlike, in_contrast). `PG/g3_v2/` 41,753 valid, 640 invalid, 6,953
   excluded; audit 0 problems; CSF check renewed and passed on incline. Kept: `PG/g3_v2_rl185/`, `_rl186_first/`,
   `g3_v2_rl186_trial2/` (owner may delete the last two).
   **Next, owner decisions 2026-10-24:** first M1 trial without the temporal extension, on a subset (one discipline or
   one model family, cleaner data). Data look and proposal: design doc addendum 2026-10-24; waiting for the owner on
   field vs family, discipline source, OpenAlex/NLM fetch, size. A3 part 2 (lost sentences) still to do, after the
   whitelist cleanup (B5).
2. Small known item: the open RL-118 leak (citation numbers left as words). ("BERTH" checked in RL-172: a genuine
   model, BERT for hydrology; no exclusion.)
3. D5 count of dash-enclosed asides (approved), on the G3 output.
4. Author-deduplication statistics by year for the new articles (OpenAlex/PubMed author fetch; OpenAlex key from the
   environment only), then the owner's decision on 2026 articles.
5. Re-verify the P1 trial checks; P2 weighting; the chunk12v3 trial matrices (slices 2020/2021).
6. Housekeeping: RUN_LOG has two entries numbered RL-155 (owner to say how to merge); `LCS/article_whitelist.txt` still
   lists the 980 excluded current articles (only P0–P2 read it; the exclusions are applied in `g2_v3_1`).

## Owner decisions (2026-10-20/21, summary; details in RUN_LOG)

- Keep the overnight high-recall candidate list; clean it rather than hunt more 2026 articles; ignore the 591
  morning-only and 161 unfetchable candidates.
- Drop articles with no focal sentence; drop articles whose only focal sentences are AI-use statements (statements are
  not analysed); drop obvious false positives (release date, homonyms, repository venues).
- F2: manual check with Haiku readers for clear cases, the assistant for hard ones; only *neural* language models
  count as focal.
- Keep 2026 articles for now; decide after the author-deduplication statistics.
- Apostrophe re-parse rule applied to new sentences as well as the 876 old ones.
- Traceability: one record per article, no reused ids, hashes recomputed, check report before G3.
- Cousins scoped by sentence; nested and co-occurring ties are different relations; generic material to be
  down-weighted by a tested frequency rule; parent–parent links not needed (traced via sentence and article).
- Sentence-level statements inside kept articles: every candidate checked (Haiku + assistant), not removed by rule.

## Owner input (2026-10-19, verbatim decisions, recorded on request)

- **D4.1:** approved; implement (done in the test script; production run in step 5). Citations with apostrophes:
  checked, names and REF ids kept (RL-150).
- **Failed hard cases:** B06 "Not only did GPT-4 pass the exam, but it also outperformed the residents" — the verb "did"
  is visible and special not-only/but-also rules exist, so the failure is surprising; A12 "GPT-4 as well as BERT was
  evaluated on the exam" — "was evaluated" is a compound predicate. Investigate whether the right post-processing code
  was applied and at which stage the error occurs; fix it if feasible; if not feasible or a trade-off, estimate how
  frequent the error is and report.
- **D2 groups 1–3:** approved ("more elegant to add these model aliases into the list"); CT-BERT → `ct_bert` approved.
- **D2 group 4:** approved with one addition: consider only articles, historical articles and all types of reviews;
  other types are disregarded. Start with it; while it runs, do work that does not depend on it (e.g. the failed hard
  cases; except for the D5 incidence count, new sentences are not needed for that).
- **New papers:** check whether new papers should be added — only those with missed models, not instruments.
- **Incremental run:** a good idea; approved in general, but be systematic: first agree on the other things, then launch.
- **D6:** sentence-centric approach agreed — one parent per clause holding a focal term; each argument holding a focal
  word is a focal hyperedge (several allowed); a focal hyperedge may hold several focal words; a clause with a focal term
  is never a cousin; the rule changes types and removes no words or hyperedges. Document it.
- **D5:** count of dash-enclosed asides approved; the corpus to count on is defined after the hyphenated model names
  are solved.
- **Clitic main verbs** → be/have/will/would: approved ("a great point").
- **Second round (2026-10-19):** G2 apostrophe fix — test on real and hard cases before any re-parse; O08 ("not only
  matched but exceeded human scores") — output acceptable: "exceeded human scores" is a legitimate clause related to the
  parent but not part of it; clinical trials / protocols excluded (a separate genre, rarely included in such corpora), so
  the allowed types are research articles, historical articles and reviews.
- **Third round (2026-10-19):** re-parse of the 876 sentences with an apostrophe parsed as a verb approved for the to-do
  list; the sequence approved in general; new papers: retrieve the ids and the papers following the group-4 proposal,
  check whether they are already in the list, run the preprocessing on them (P0 regions, ..., blocks); existing
  articles also need their block extraction updated where they contain the missed aliases. **Keep rule for new papers
  (owner):** the same rule as originally — an article is kept if at least one focal term (new matcher) is found in its
  plain text (P2: a focal sentence), not only in title/abstract. Also: say where CSF or external APIs are needed.
