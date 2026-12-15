# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results being presented step by step; RL-634–643)

* **Stage-4 analysis run twice** (owner-submitted): job 26467629, then rerun 26472982 with per-mode measurements (RL-637/638);
  results in `fullscale_pipeline/m1/fit/results/stage4/` (untracked; first run in `job26467629/`).
* **Presented so far:** steps 1–2 (RL-636), step 3 (RL-638), owner Q&A on losses/seeds/modes (literature: Calatayud et al.
  2019 PRE 100:052308; Kopelman et al. 2015 CLUMPAK; Roberts, Stewart & Tingley 2016), 97 vs 31 medoid comparison (RL-639),
  sharpness / top-50 and within-mode stability (RL-640), corrections + cross-approach numbers (RL-641), approach-2 single
  family breakdown (RL-642), **step 4 (RL-643, latest output below)**. **Next: step 5** (entity certainty), then step 6.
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

## Latest output (2026-12-15, reply to "yes, present step 4"; RL-643)

Both reported models look typical of their 100 seeds. Their four communities keep the same numbering in both approaches and are nearly identical on the semantic side. No community is shaped by journals, by co-author teams or by generic vocabulary.

The models were checked against the seeds in two ways:
- **Seed range:** the reported values lie inside the 5–95 % range over the 100 seeds for every quantity the script summarises over seeds.
- **Passing seeds:** every seed passes the five vetoes, so "all seeds" and "passing seeds" are the same set (difference 0).

**Same numbering in both approaches.** Matching approach 2's reported model (seed 64) to approach 1's (seed 97) on the shared facets maps community k to community k. Normalised purity per community is 0.55–0.92, all above the 0.5 threshold. So "community 0" means the same community in both approaches throughout this reply.

## 1. How much of the data each model explains

**Terms**
- **Degree-only reference** (GLOSSARY E11): a model that reproduces each entity's total tie weight but has no communities.
- $L_r$: the fit's loss on relational matrix r.
- **Captured share**: how much of the degree-only loss the communities remove.

$$c_r = 1 - \frac{L_r(\text{fit})}{L_r(\text{degree-only})}$$

- **Pull share** $p_r$: relational matrix r's share of the total weighted degree-only loss. It says how much of the starting loss sits on r.
- **Realised share** $s_r$: r's share of the total weighted loss *reduction* the fit achieves.

$$p_r=\frac{w_r L_r(\text{deg})}{\sum_{r'} w_{r'} L_{r'}(\text{deg})},\qquad s_r=\frac{w_r\,[L_r(\text{deg})-L_r(\text{fit})]}{\sum_{r'} w_{r'}\,[L_{r'}(\text{deg})-L_{r'}(\text{fit})]}$$

Worked example: parent×child in approach 1 holds 53 % of the starting loss ($p$ = 0.532) and supplies 48 % of the improvement ($s$ = 0.480).

**Table 1.** Each row is one relational matrix. Columns:
- **c rep**: the reported model's captured share;
- **c seeds**: the mean ± seed SD over 100 seeds;
- **p**: the pull share (fixed by the data, the same in every seed);
- **s rep**: the reported model's realised share.

| Approach | Relational matrix | c rep | c seeds | p | s rep |
|---|---|---|---|---|---|
| 1 | parent×child | 0.077 | 0.076 ± 0.0005 | 0.532 | 0.480 |
| 1 | child×article | 0.091 | 0.091 ± 0.001 | 0.310 | 0.332 |
| 1 | author×article | 0.089 | 0.088 ± 0.002 | 0.069 | 0.072 |
| 1 | author×affiliation | 0.136 | 0.134 ± 0.004 | 0.069 | 0.111 |
| 1 | article×journal | 0.024 | 0.024 ± 0.003 | 0.020 | 0.006 |
| 2 | parent×child | 0.077 | 0.077 ± 0.0004 | 0.580 | 0.597 |
| 2 | child×article | 0.090 | 0.089 ± 0.001 | 0.338 | 0.404 |
| 2 | article×affiliation | 0.063 | 0.064 ± 0.002 | 0.041 | 0.035 |
| 2 | article×journal | 0.030 | 0.028 ± 0.003 | 0.022 | 0.009 |
| 2 | article×article | **−0.181** | −0.183 ± 0.003 | 0.019 | −0.045 |

What the table shows:
- **The two semantic matrices drive both fits.** They hold 84 % (approach 1) and 92 % (approach 2) of the starting loss, and supply 81 % and 100 % of the net improvement.
- **The communities remove 8–9 % of the degree-only loss on the semantic matrices** in both approaches; the two approaches differ by at most 0.002, which is 1–2 seed SD.
- **Social matrices:** author×affiliation gains most (14 %), and journals least (2–3 %), because journal ties are largely explained by entity totals.
- **Approach 2's article×article is worse than degree-only by 18 %.** This is known (RL-433, RL-614): article memberships do not follow how many co-authorship ties each article has. You decided to keep this relation (RL-615); it is not a new finding.

## 2. Community mass

**Community mass**: each community's share of the reconstructed tie weight in a relational matrix (equal shares = 0.25).

**Table 2.** Community mass in the reported models, per relational matrix, communities 0–3.

| Relational matrix | Approach 1 (seed 97) | Approach 2 (seed 64) |
|---|---|---|
| parent×child | 0.30 / 0.25 / 0.24 / 0.22 | 0.30 / 0.25 / 0.24 / 0.22 |
| child×article | 0.30 / 0.24 / 0.23 / 0.24 | 0.29 / 0.24 / 0.22 / 0.24 |
| author×article (A1) / article×article (A2) | 0.23 / 0.22 / 0.21 / 0.34 | 0.14 / 0.28 / 0.17 / 0.41 |
| author×affiliation (A1) / article×affiliation (A2) | 0.31 / 0.23 / 0.17 / 0.30 | 0.18 / 0.26 / 0.20 / 0.37 |
| article×journal | 0.19 / 0.23 / 0.24 / 0.35 | 0.16 / 0.26 / 0.22 / 0.37 |
| mean over the matrices | 0.27 / 0.23 / 0.21 / 0.29 | 0.21 / 0.26 / 0.21 / 0.32 |

- **No community is close to empty.** The smallest share is 0.14 (approach 2, community 0, article×article).
- **Semantic side:** the two approaches differ by at most 0.01.
- **Social side:** community 3 is the largest in both approaches (0.34–0.41). Community 0 is socially smaller in approach 2 (0.14–0.18 vs 0.19–0.31).
- **Yardstick n/a:** the script reports mass per community for the reported model only, not as a distribution over seeds.

## 3. Domain presence

**Terms**
- **Relative presence** $p_k(r)$ = K × community k's share of relational matrix r's reconstructed tie weight. Ties between two communities count half for each; 1 = an average community, 0 = absent.
- **Domain presence** $P_k(D)$: the mean of $p_k(r)$ over the domain's relational matrices.
- **Two-domain community:** $P_k \ge 0.5$ in both the semantic and the social domain.

**Table 3.** Domain presence in the reported models, communities 0–3.

| | Semantic | Social |
|---|---|---|
| Approach 1 | 1.20 / 0.97 / 0.92 / 0.91 | 0.98 / 0.90 / 0.81 / 1.31 |
| Approach 2 | 1.18 / 0.97 / 0.92 / 0.93 | 0.64 / 1.06 / 0.78 / 1.52 |

- **All four communities are two-domain in every one of the 100 seeds**, in both approaches (seed SD 0).
- The lowest presence is 0.64 (approach 2, community 0, social), still above the 0.5 threshold.
- **Semantic presence** is the same in both approaches (within 0.02).
- **Social presence** differs: approach 2 gives community 3 more and community 0 less.

## 4. Tie weight between communities, and the child×article requirement

**Core matrix $Z_r$**: the K × K table of a relational matrix. Cell (k, l) scales the ties between community k on the row facet and community l on the column facet.

| Quantity | Value | Why |
|---|---|---|
| Share of tie weight on off-diagonal cells of $Z_r$ (all relational matrices, every seed) | 0.0000 | Every fitted $Z_r$ is diagonal; its off-diagonal cells sit at the 10⁻⁷ floor (as since RL-280). |
| Child×article requirement margin (own cell's share of its child×article tie weight, minus 0.5) | 0.5000, the maximum | Each community's child×article tie weight lies entirely in its own cell. |

Both values follow from the fitted model's form, so they tell us nothing about the data. The model represents no ties *between* communities, so the requirement holds trivially. Ties between communities appear only through entities that belong partly to several communities.

## 5. Generic vocabulary, journals, teams, closure

**Table 4.** Each row is a test on the communities: the reported model's result beside the 100 seeds.

| Measure | Approach 1 | Approach 2 |
|---|---|---|
| Genre share of each community's child-side child×article tie weight (corpus: 0.085) | 0.084–0.087; seed maximum 0.087 ± 0.001 | 0.082–0.088; 0.088 ± 0.001 |
| Journal-shaped communities (999 shuffles; p < 0.05 and largest journal ≥ 25 % of the community's articles) | 0 in every seed; reported model: 2 associated, largest journal 16 % | 0 in every seed; 2 associated, 15 % |
| Team-shaped communities (same test, co-author groups) | – | 0 in every seed; 2 associated, largest group 13 % |
| Closure ratio of article×article (reconstructed ÷ observed share of tie weight between main communities) | – | reported 1.00; seeds 1.03 ± 0.07 (5–95 % 0.93–1.17) |

- **Every community carries generic (genre) vocabulary at the corpus rate**, so none is a catch-all community.
- **"Associated"** means the community's articles are spread over journals (or teams) unevenly, beyond chance, but no single journal or team dominates.
- **The RL-444 contingency does not fire** (that is the rule sending journal-shaped communities to you).
- **Closure ratio 1.00:** the model reproduces how much co-authorship crosses community boundaries.

## 6. Approach 1: the second mode

**Table 5.** The step-4 quantities that differ most between approach 1's modes. Each row is the second mode's mean minus the main mode's, in main-mode seed SD and in SE of the difference; all other quantities differ by < 3 seed SD.

| Quantity | Main mode | Second minus main |
|---|---|---|
| Largest genre share among the communities | 0.087 | +0.005 (8.5 SD, 22 SE) |
| Realised share, author×article | 0.071 | +0.005 (4.6 SD) |
| Captured share, parent×child | 0.0765 | −0.0014 (4.1 SD) |
| Captured share, author×article | 0.087 | +0.006 (3.6 SD) |

- These differences are consistent with RL-639: the second mode fits author×article better and parent×child worse.
- In the second mode's medoid (seed 31), community 3 carries 0.092 genre share, against the corpus 0.085. That is clearly above the main mode, but small in absolute terms.
- Seed 31 also has four two-domain communities, with mean mass 0.27 / 0.22 / 0.25 / 0.26.

Recorded as RL-643.

Shall I present step 5 next (how certain each entity's membership is across seeds)?
