# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results being presented step by step; RL-634–645)

* **Stage-4 analysis run twice** (owner-submitted): job 26467629, then rerun 26472982 with per-mode measurements (RL-637/638);
  results in `fullscale_pipeline/m1/fit/results/stage4/` (untracked; first run in `job26467629/`).
* **Presented so far:** steps 1–2 (RL-636), step 3 (RL-638), owner Q&A on losses/seeds/modes (literature: Calatayud et al.
  2019 PRE 100:052308; Kopelman et al. 2015 CLUMPAK; Roberts, Stewart & Tingley 2016), 97 vs 31 medoid comparison (RL-639),
  sharpness / top-50 and within-mode stability (RL-640), corrections + cross-approach numbers (RL-641), approach-2 single
  family breakdown (RL-642), step 4 (RL-643), degree-only explanation (RL-644), **uniform-model loss + step 5 (RL-645, latest output below)**. **Next: step 6.**
* **Key results:** approach 1 has two modes (95 + 5 seeds; second mode seeds 11/31/72/79/89, medoid 31); reported models seed
  97 (approach 1) and 64 (approach 2); approach 2 one family; approach 2 agrees with approach 1's main mode (A_adj 0.642) not
  the second (0.397); the mode switch moves firmly placed entities (communities 0/2/3 recombined, community 1 shared).
* **Decided 2026-12-15:** correlation of tie co-membership between two fits (GLOSSARY, RL-640).
* **Script changes not yet run on the stage-4 fits:** `fit/stage4_analysis.py` block `modes_compared` (RL-641) and its
  single-family extension (RL-642), smoke-tested. Recommendation given: one rerun when the script is final.
* **Open questions to the owner:** Holm vs no correction for between-mode comparisons; stage-2/3 check whether the second
  mode existed earlier (offered); swap-fit classification to stage-4 modes (offered, after the swap is fitted).
* **Graded swap BUILT, not submitted:** `bash fit/slurm/stage4_swap.sh` (80 fits).
* **Still open (older):** O2/O3 parts not agreed; GLOSSARY subscript conversion; K-6 reserve trigger; study B (RL-616);
  paused link work; job-26123985 comparison (outputs not committed); RL-544; α (2.6).
* **Standing rules:** OpenAlex key only as an environment variable, never in files; author data stay on RDS; no long
  scripts or agents without permission; owner submits CSF runs; spell out matrix objects (owner's matrix algebra limited);
  facet labels as subscripts (U_article); RUN_LOG appended with `>>` only, byte count checked before and after.

## Latest output (2026-12-15, reply to "yes, compute the uniform-model loss, then present step 5"; RL-645)

The uniform model puts the degree-only result in context: entity activity alone removes 2–29 % of the uniform model's divergence, and the four communities remove a further 2–12 percentage points. Step 5: most entities sit in the same community in most seeds (typical entity: 76–95 % of seeds), but a tail of about a quarter of entities is much less certain. Approach 1's authors and organisations are the least certain, largely because of its second mode.

## 1. Uniform model: how much entity activity alone already explains

**Uniform model**: every fitted cell of a relational matrix gets the same value. That value is S ÷ the number of fitted cells, the best constant under our loss. I computed its loss with the training loss's own function on the same cells, and put the degree-only reference and the reported fits on the same scale.

**Table 1.** Shares of the uniform model's loss removed. Columns:
- **activity**: by the degree-only reference, $1 - L_{\deg}/L_{\text{unif}}$;
- **fit**: by the reported model, $1 - L_{\text{fit}}/L_{\text{unif}}$;
- **communities**: the further part due to communities, $(L_{\deg}-L_{\text{fit}})/L_{\text{unif}}$;
- **SD**: the seed SD of the fitted loss on the same scale (the noise yardstick).

| Approach | Relational matrix | Fitted cells | Activity | Fit | Communities | SD |
|---|---|---|---|---|---|---|
| 1 | parent×child | 3.5 billion | 0.118 | 0.185 | 0.068 | 0.0004 |
| 1 | child×article | 209 million | 0.188 | 0.261 | 0.074 | 0.0007 |
| 1 | author×article | 21 million | 0.021 | 0.108 | 0.087 | 0.002 |
| 1 | author×affiliation | 24 million | 0.092 | 0.216 | 0.124 | 0.004 |
| 1 | article×journal | 0.8 million | 0.219 | 0.238 | 0.018 | 0.003 |
| 2 | parent×child | 3.5 billion | 0.118 | 0.186 | 0.068 | 0.0004 |
| 2 | child×article | 209 million | 0.188 | 0.260 | 0.073 | 0.0007 |
| 2 | article×affiliation | 5.3 million | 0.098 | 0.155 | 0.057 | 0.002 |
| 2 | article×article | 4.6 million | 0.288 | 0.159 | **−0.129** | 0.002 |
| 2 | article×journal | 0.8 million | 0.219 | 0.243 | 0.024 | 0.002 |

What the table shows (all differences far beyond the seed SD):
- **Semantic matrices:** activity removes 12–19 %, and communities add a further 7 points, about 40–60 % of what activity removes. Hyperedges and articles cluster into groups well beyond how widely they are used.
- **Author×article:** activity explains almost nothing (2 %), while communities add 9 points, four times as much. Who writes which article is about groups, not productivity.
- **Author×affiliation:** communities add the most of any matrix, 12 points.
- **Journals:** activity (journal size) explains 22 %, and communities add only 2 points. Which journal an article appears in is mostly a matter of journal size.
- **Approach 2's article×article:** activity alone explains the most (29 %), but the fit gives back about half of that. This is the known problem from RL-614: article memberships do not follow co-authorship totals.
- **Most divergence stays unexplained either way.** Even the full fit removes only 11–26 % of the uniform model's divergence. The matrices are extremely sparse (in parent×child about 1 cell in 15,000 is a tie), and most of the remaining divergence lies in individual ties that no model with four communities can reproduce.

## 2. Step 5: how certain each entity's membership is across seeds

**How it is computed.** For each facet, every seed is matched on that facet alone to the reported model (seed 97 or 64), so community numbers agree. Per entity:
- **main share**: the share of the 100 seeds whose main community (largest weighted membership) equals the reported model's;
- **p̄**: the entity's membership averaged over seeds;
- **SE**: the standard error of p̄, per community.

**Entity sets.**
- **Entity set (covered entities):** the model gives back at least half of the entity's observed tie weight, on average over seeds. This holds for 100 % of entities in every facet, so nothing is excluded.
- **Placed entities:** the model reproduces more of the entity's own ties than the degree-only reference, by more than the entity's seed SD. This is reported beside, below.

**Worked example.** An author whose main community is community 2 in seed 97, and in 70 of the 100 seeds, has main share 0.70. With K = 4 equal communities, a seed choosing at random would give about 0.25.

**Table 2.** Main share per facet: mean over entities, with quartiles (q5 / q25 / median). Approach 1 is shown over all 100 seeds and within its main mode only (95 seeds); approach 2 has one family.

| Facet | Approach 1, all seeds | Approach 1, main mode | Approach 2 |
|---|---|---|---|
| article | 0.775 (0.22 / 0.66 / 0.86) | 0.787 | 0.801 (0.21 / 0.69 / 0.91) |
| author | 0.691 (0.17 / 0.53 / 0.76) | 0.703 | – |
| organisation | 0.695 (0.16 / 0.54 / 0.78) | 0.707 | 0.746 (0.16 / 0.59 / 0.84) |
| journal | 0.738 (0.22 / 0.64 / 0.80) | 0.749 | 0.760 (0.17 / 0.64 / 0.84) |
| child hyperedge | 0.836 (0.31 / 0.76 / 0.95) | 0.847 | 0.854 (0.32 / 0.79 / 0.98) |
| parent hyperedge | 0.835 (0.29 / 0.76 / 0.95) | 0.845 | 0.851 (0.32 / 0.79 / 0.97) |

What the table shows:
- **Typical entities are stable.** The median entity has the same main community in 76–98 % of seeds.
- **The tail is wide.** A quarter of entities are at or below 0.53–0.79, and the lowest 5 % are near chance (0.16–0.32). The histograms (paths below) are piled up near 1 with a long low tail.
- **Hyperedges are the most certain** (0.84–0.85), then articles (0.78–0.80) and journals (0.74–0.76). People and organisations are the least certain (0.69–0.75).
- **Approach 2 is more certain** for organisations (+0.04 over approach 1's main mode) and articles (+0.01). These are small compared with the spread over entities (interquartile range about 0.2).
- **Approach 1's histograms for authors and organisations peak just below 1, not at 1.** The 5 second-mode seeds place many entities elsewhere (RL-640), so a stable entity tops out near 0.95.

**Table 3.** Other measures per facet (mean over entities). Columns:
- **largest SE of p̄**: the entity's largest standard error over communities;
- **largest p̄**: the largest value of the entity's seed-averaged membership;
- **placed share**: share of entities placed, as defined above.

| Facet | Largest SE of p̄ (A1 / A2) | Largest p̄ (A1 / A2) | Placed share (A1 / A2) |
|---|---|---|---|
| article | 0.026 / 0.021 | 0.80 / 0.81 | 0.74 / 0.67 |
| author | 0.031 / – | 0.72 / – | 0.85 / – |
| organisation | 0.034 / 0.025 | 0.74 / 0.75 | 0.98 / 0.60 (not comparable, RL-609) |
| journal | 0.027 / 0.025 | 0.70 / 0.73 | 0.82 / 0.76 |
| child hyperedge | 0.016 / 0.014 | 0.70 / 0.72 | 0.77 / 0.78 |
| parent hyperedge | 0.020 / 0.017 | 0.83 / 0.84 | 0.44 / 0.46 |

- **The averaged memberships are precise.** With 100 seeds, p̄ is known to about ±0.02–0.03 per community, so averages over seeds are well determined even where single seeds disagree.
- **Child hyperedges are mixed but stable.** Their largest p̄ is only 0.70–0.72, yet their main share is high (0.84–0.85). They belong to several communities, and they do so in the same way in every seed.
- **Parent hyperedges:** under half are placed (0.44–0.46), although their memberships are stable. A parent hyperedge's ties are reproduced about as well by activity alone, but where it belongs is consistent.
- **Weighted vs unweighted memberships** give the same picture: main share differs by at most 0.02.

**Table 4.** Main share by tie-count band (visible ties in the facet's relational matrices), approach 1 all seeds / approach 2.

| Facet | 1 tie | 2–3 | 4–7 | 8+ |
|---|---|---|---|---|
| article | – | – | 0.65 / 0.67 (n 66 / 127) | 0.78 / 0.81 |
| author | 0.73 (n 561) | 0.69 (8,641) | 0.70 (813) | 0.71 (37) |
| organisation | 0.69 / 0.74 | 0.72 / 0.77 | 0.68 / 0.72 | 0.68 / 0.75 |
| child hyperedge | – | 0.83 / 0.85 | 0.85 / 0.87 | 0.85 / 0.87 |
| parent hyperedge | – | 0.82 / 0.84 | 0.84 / 0.85 | 0.84 / 0.86 |

- **Certainty barely depends on how many ties an entity has.** The one exception is articles with only 4–7 ties, which are 0.13–0.14 less certain than the rest.
- **For people and organisations, more ties do not make memberships more certain.** Their uncertainty comes from the community structure, not from thin data per entity.

**Approach 1 between its modes** (from RL-638): the share of entities whose averaged main community differs between the two modes is 0.33–0.47 per facet. In 95 % of draws of 5 main-mode seeds it stays below 0.08–0.14.

Figures (from the analysis job):
- `fullscale_pipeline/m1/fit/results/stage4/figures/stage4_entity_main_share_a1.png`
- `fullscale_pipeline/m1/fit/results/stage4/figures/stage4_entity_main_share_a2.png`

The per-entity arrays are on RDS (`m1_fits/stage4/_analysis/`). Recorded as RL-645 and pushed.

Shall I present step 6 next (the two approaches side by side: agreement, persons' derived memberships, and people / idea coherence)?
