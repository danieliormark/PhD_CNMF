# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–647)

* **Stage-4 analysis run twice** (owner-submitted): job 26467629, then rerun 26472982 with per-mode measurements (RL-637/638);
  results in `fullscale_pipeline/m1/fit/results/stage4/` (untracked; first run in `job26467629/`).
* **Presented so far:** steps 1–2 (RL-636), step 3 (RL-638), owner Q&A on losses/seeds/modes (literature: Calatayud et al.
  2019 PRE 100:052308; Kopelman et al. 2015 CLUMPAK; Roberts, Stewart & Tingley 2016), 97 vs 31 medoid comparison (RL-639),
  sharpness / top-50 and within-mode stability (RL-640), corrections + cross-approach numbers (RL-641), approach-2 single
  family breakdown (RL-642), step 4 (RL-643), degree-only explanation (RL-644), uniform-model loss + step 5 (RL-645), Table 1 re-explained (RL-646), **step 6 (RL-647, latest output below)**. Step 7
  postponed (O6). **Next offered:** finalise the script (add uniform-model loss; SD over pairs for person agreement), then one
  owner-submitted rerun.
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

## Latest output (2026-12-15, reply to "yes, present step 6"; RL-647)

## Step 6: the two approaches side by side

All numbers come from `fit/results/stage4/stage4_analysis.json` (job 26472982), K 4, 100 seeds per approach. Approach 1 has an author facet. Approach 2 has no author facet and fits an article×article matrix of co-author ties instead. Approach 1 has two modes: a main mode of 95 seeds and a second mode of 5 seeds. Approach 2 has one family.

### 6.1 Do the two approaches find the same communities?

**Measure.** For one approach-1 fit and one approach-2 fit, we first match their communities. The matching uses the facets the two approaches share, pooled: article, child hyperedge, parent hyperedge and organisation. Journals are scored but not used for matching. Then, for each facet, we compare every entity's weighted membership between the two fits. **Chance-adjusted Track A** is

$$A_{\text{adj}} = \frac{A - A_{\text{chance}}}{1 - A_{\text{chance}}}$$

- $A$ is 1 minus the mean Jensen–Shannon distance between the same entity's two memberships.
- $A_{\text{chance}}$ is the same quantity after the rows of one fit are shuffled.
- So 0 means chance-level agreement and 1 means identical memberships.

**Within-approach yardstick.** The same measure between two seeds of one approach shows how far apart two fits of the same model fall through the seed alone.

| Facet | (a) Reported vs reported | (b) Approach-1 main mode × approach 2 | (c) Approach-1 second mode × approach 2 | (d) Within approach 1, median | (e) Within approach 2, mean ± SD | (f) Gap = (b) − mean of (d) and (e), in SD of (e) |
|---|---|---|---|---|---|---|
| child hyperedge | 0.786 | 0.758 | 0.478 | 0.776 | 0.777 ± 0.026 | −0.021 (−0.8 SD) |
| parent hyperedge | 0.781 | 0.753 | 0.481 | 0.766 | 0.770 ± 0.028 | −0.018 (−0.6 SD) |
| journal | 0.605 | 0.563 | 0.297 | 0.608 | 0.621 ± 0.027 | −0.052 (−1.9 SD) |
| article | 0.624 | 0.607 | 0.370 | 0.681 | 0.697 ± 0.021 | −0.083 (−4.0 SD) |
| organisation | 0.483 | 0.457 | 0.263 | 0.559 | 0.630 ± 0.022 | −0.138 (−6.3 SD) |
| model level (mean over the four matched facets) | 0.666 | 0.642 ± 0.019 | 0.397 ± 0.026 | — | — | — |

*Table 1. Chance-adjusted Track A between fits.*
- *(a): one pair, the two reported models.*
- *(b): mean over 9,500 pairs, each pairing one of the 95 main-mode seeds of approach 1 with one of the 100 seeds of approach 2. (c): the same over 500 pairs with the 5 second-mode seeds.*
- *(d): median over all 4,950 pairs of approach-1 seeds. 90 % of those pairs lie within the main mode, so the median is a main-mode value. The mean would be pulled down by between-mode pairs.*
- *(e): mean ± SD over 4,950 pairs of approach-2 seeds. (e)'s SD is used as the noise yardstick for one pair of fits.*
- *(f): (b) minus the average of (d) and (e), absolute and in SDs of (e).*
- *The model-level row of (b) and (c) gives the SD over pairs. The within-approach model-level values (approach 1 main mode 0.659 ± 0.022; approach 2 0.698 ± 0.021) average a different set of facets: approach 1's includes the author facet. They are therefore not set against (b) in this table.*

**What Table 1 says.**
- **Hyperedges.** For child and parent hyperedges, the hyperedge's membership in an approach-1 main-mode fit and in an approach-2 fit agree almost as well as two seeds of the same approach agree. The gap is 0.02 on the A_adj scale, below one seed-pair SD.
- **Journals.** Journal memberships agree slightly less across approaches than within one: 0.05 lower, 1.9 SD.
- **Articles.** Articles agree clearly less across approaches: 0.083 lower, 4.0 SD. The cross-approach value is 88 % of the within-approach value.
- **Organisations.** Organisations agree least across approaches: 0.138 lower, 6.3 SD, or 77 % of the within-approach value.
- **Why the social side differs.** In approach 1 an organisation's membership is fitted through author×affiliation, so it follows its authors. In approach 2 it is fitted through article×affiliation, so it follows its articles. The two approaches therefore give organisations a different relational definition. Articles additionally carry the article×article matrix in approach 2 only.
- **The second mode.** Approach 1's second mode does not resemble approach 2. Model-level A_adj is 0.397, 0.245 below the main mode's 0.642; that is 9 SD of (c) or 13 SD of (b). Approach 2's single family corresponds to approach 1's main mode.

### 6.2 Persons: approach 1's author memberships vs memberships derived from approach 2

Approach 2 has no author facet, so it gives a person no membership of their own. A membership can be **derived** for each person $a$ from approach 2's article memberships:

$$\tilde m_a = \frac{\sum_i x_{ai}\, m_i}{\sum_i x_{ai}}$$

- $m_i$ is article $i$'s weighted membership in the approach-2 fit, after its communities are matched to the approach-1 fit.
- $x_{ai}$ is the author×article tie value (the "unweighted" variant uses 1 for every tie).

**Worked example.** A person has two articles, with memberships (0.8, 0.2, 0, 0) and (0.4, 0.4, 0.2, 0) and equal tie values. Their derived membership is (0.6, 0.3, 0.1, 0).

We compare $\tilde m_a$ with the person's fitted row of U_author in approach 1. Agreement is 1 minus the mean Jensen–Shannon distance (natural log) over the 793 persons with at least 2 articles. This value is not chance-adjusted, and its floor between unrelated memberships lies above 0. A chance column is therefore given: the derived memberships shuffled among the persons.

| Approach-1 seeds used | (a) Cross-approach agreement | (b) Chance | (c) Approach-1 own derivation | (d) Approach-1 seed pairs | (e) Chance-adjusted (a) | (f) Chance-adjusted (d) |
|---|---|---|---|---|---|---|
| all 100 | 0.694 | 0.396 | 0.820 | 0.745 | 0.494 | 0.578 |
| main mode (95) | 0.700 | 0.397 | 0.820 | 0.760 | 0.503 | 0.602 |
| second mode (5) | 0.593 | 0.378 | 0.820 | 0.751 | 0.346 | 0.600 |

*Table 2. Person memberships, 1 − mean JS distance over the 793 persons with ≥ 2 articles.*
- *(a): approach 1's fitted author memberships vs memberships derived from approach 2's article memberships. Mean over pairs of one approach-1 seed and one approach-2 seed with different seed numbers: 9,900 / 9,405 / 495 pairs.*
- *(b): (a) with the derived memberships shuffled among persons.*
- *(c): within one approach-1 fit, its author memberships vs memberships derived from its own article memberships; mean over seeds.*
- *(d): approach-1 author memberships in two approach-1 seeds, matched; mean over seed pairs within the named seeds.*
- *(e) and (f): (a) and (d) chance-adjusted as (x − b)/(1 − b), using (b) for both.*
- *Tie-value weighting changes no entry by more than 0.001, so the unweighted values are not shown.*
- *Noise yardstick: not available. The script stores only the mean over pairs, not the SD.*

**What Table 2 says.**
- **Against chance.** For persons with at least two articles, the memberships derived from approach 2's article communities agree with approach 1's fitted author memberships at 0.700 (main mode). That is 0.303 above chance.
- **Against seed-to-seed agreement.** It is 0.060 below the agreement between two main-mode seeds of approach 1. On the chance-adjusted scale, the cross-approach value (0.503) is 84 % of the seed-to-seed value (0.602).
- **The ceiling.** Even inside one approach-1 fit, a person's fitted membership is not simply the average of their articles' memberships: own-derivation agreement is 0.820, not 1. The author row is also pulled by author×affiliation ties.
- **The second mode.** Persons in approach 1's second-mode fits agree less with approach 2: 0.346 chance-adjusted, against 0.503 for the main mode.

### 6.3 Do linked articles share communities? (coherence, GLOSSARY E9)

**Co-membership** of articles $i$ and $j$ in one fit is

$$C_{ij} = \sum_k p_{ik}\, p_{jk}$$

It is the probability that both articles land in the same community when each draws one community from its weighted membership. **Example:** $p_i = (0.7, 0.3, 0, 0)$ and $p_j = (0.6, 0.2, 0.2, 0)$ give $C_{ij} = 0.42 + 0.06 = 0.48$. Two articles with uniform memberships give 0.25.

A **pair set** is a set of article pairs linked in the data:
- **author** (approach 1) and **co-author tie** (approach 2): the same 1,107 pairs of articles that share an author;
- **journal**: pairs of articles in the same journal;
- **organisation**: pairs sharing an organisation, via their authors in approach 1 and directly in approach 2;
- **idea**: pairs sharing at least one child hyperedge.

The **linked mean** is the mean of $C_{ij}$ over the pair set. It is compared with two nulls:
- **uniform null:** the mean of $C_{ij}$ over all 2,280,180 article pairs;
- **degree-corrected null:** $N_{\text{deg}} = \sum_{i \ne j} k_i k_j C_{ij} / \sum_{i \ne j} k_i k_j$, with $k_i$ the number of linked pairs article $i$ has in that set. This weights each pair by how likely it is to be linked given how many links each article has. It removes the advantage of well-linked articles that sit in large communities.

**Excess** = linked mean − null. **Relative excess** = excess ÷ null.

| Approach | Pair set | (a) Linked pairs | (b) Share of articles linked | (c) Linked mean | (d) Degree-corrected null | (e) Degree-corrected excess (relative) | (f) Uniform-null excess (relative) | (g) Seeds: degree-corrected excess, mean ± SD |
|---|---|---|---|---|---|---|---|---|
| 1 | author | 1,107 | 0.346 | 0.440 | 0.262 | 0.178 (+68 %) | 0.176 (+67 %) | 0.196 ± 0.014 |
| 2 | co-author tie | 1,107 | 0.346 | 0.687 | 0.282 | 0.405 (+143 %) | 0.411 (+149 %) | 0.380 ± 0.025 |
| 1 | journal | 53,571 | 0.897 | 0.319 | 0.265 | 0.055 (+21 %) | 0.055 (+21 %) | 0.057 ± 0.005 |
| 2 | journal | 53,571 | 0.897 | 0.332 | 0.274 | 0.058 (+21 %) | 0.056 (+20 %) | 0.069 ± 0.006 |
| 1 | organisation (via authors) | 19,282 | 0.879 | 0.283 | 0.259 | 0.024 (+9 %) | 0.019 (+7 %) | 0.026 ± 0.003 |
| 2 | organisation | 16,946 | 0.878 | 0.328 | 0.273 | 0.055 (+20 %) | 0.052 (+19 %) | 0.056 ± 0.003 |
| 1 | idea | 1,279,004 | 0.993 | 0.293 | 0.270 | 0.022 (+8 %) | 0.029 (+11 %) | 0.022 ± 0.001 |
| 2 | idea | 1,279,004 | 0.993 | 0.294 | 0.277 | 0.017 (+6 %) | 0.018 (+6 %) | 0.016 ± 0.001 |

*Table 3. Coherence of the reported models, with the 100 seeds beside.*
- *(a): article pairs in the pair set.*
- *(b): share of the 2,136 articles with at least one linked pair.*
- *(c): mean $C_{ij}$ over the linked pairs, reported model.*
- *(d): degree-corrected null, reported model.*
- *(e): (c) − (d), with (e) ÷ (d) in brackets.*
- *(f): (c) − uniform null (0.264 in approach 1, 0.276 in approach 2), with the relative value in brackets.*
- *(g): (e) over the 100 seeds, mean ± SD. In approach 1 the SD includes both modes; main-mode values are in Table 4.*

The **idea correlation** is the Pearson correlation, over all article pairs, between $C_{ij}$ and the articles' semantic similarity. The similarity is the cosine of the articles' child-hyperedge vectors, extended by the word similarity W.

| Approach | Reported model | Seeds, mean ± SD | Main mode only |
|---|---|---|---|
| 1 | 0.165 | 0.161 ± 0.007 | 0.162 ± 0.005 (95 seeds) |
| 2 | 0.136 | 0.130 ± 0.004 | — |

*Table 4. Idea correlation: Pearson correlation over all 2,280,180 article pairs between co-membership $C_{ij}$ and W-extended semantic similarity.*

**What Tables 3 and 4 say.**
- **Shared-author pairs.** On the same 1,107 pairs, approach 2's reported model gives a co-membership 0.405 above its degree-corrected null (+143 %); approach 1's gives 0.178 (+68 %). Over seeds the difference is 0.18, which is 7 approach-2 seed SDs.
  - This is not a fair quality comparison. Approach 2 fits these pairs directly as cells of the article×article matrix, so the measurement partly returns its own input.
  - Approach 1 sees them only through shared author rows. Its +68 % shows that the author facet carries co-authorship into article memberships without fitting article pairs.
- **Idea pairs.** Approach 1's articles that share a child hyperedge are more alike in membership than approach 2's.
  - Degree-corrected excess: main mode 0.0221 ± 0.0008 vs approach 2 0.0160 ± 0.0008, a difference of 0.006, about 7.5 seed SD.
  - Idea correlation: 0.162 vs 0.130, a difference of 0.032, 6–7 seed SD.
  - The absolute excesses are small because 56 % of all article pairs share at least one child hyperedge, so the linked mean lies close to the all-pairs mean. The idea correlation, which uses the graded similarity, is the more informative of the two measures here.
- **Journal pairs.** Approach 2 is slightly more journal-coherent: 0.069 ± 0.006 vs main mode 0.057 ± 0.005, about 2 seed SD.
- **Organisations.** Not compared across approaches. The pair sets differ (19,282 vs 16,946 pairs), and organisations reach articles through different relational matrices.
- **The overall pattern.** It matches what stage 3 found and what the robustness statements below report: approach 2's article memberships follow the social relations more, approach 1's follow the semantic relations more.

### 6.4 Approach 1's two modes

| Pair set | Measure | Main mode (95 seeds), mean ± SD | Second minus main | In main-mode seed SD | In SE of the difference |
|---|---|---|---|---|---|
| idea | uniform-null excess | 0.0274 ± 0.0014 | −0.0144 | −10.5 | −24.3 |
| idea | degree-corrected excess | 0.0221 ± 0.0008 | −0.0059 | −7.1 | −35.9 |
| idea | idea correlation | 0.162 ± 0.005 | −0.023 | −4.4 | −12.1 |
| journal | degree-corrected excess | 0.0566 ± 0.0051 | −0.0038 | −0.8 | −2.3 |
| author | degree-corrected excess | 0.196 ± 0.014 | +0.0068 | +0.5 | +1.0 |
| organisation (via authors) | degree-corrected excess | 0.0264 ± 0.0027 | +0.0004 | +0.2 | +0.3 |

*Table 5. Coherence by mode in approach 1.*
- *"Second minus main" is the mean over the 5 second-mode seeds minus the mean over the 95 main-mode seeds.*
- *Main-mode seed SD is the SD over the 95 main-mode seeds.*
- *SE of the difference combines the SEs of the two means.*
- *No correction for multiple comparisons is applied (the Holm question is still open).*

**What Table 5 says.** The second mode differs from the main mode on the semantic side only.
- Its articles that share child hyperedges are less alike in membership: −7 main-mode seed SD on the degree-corrected excess, −4 SD on the idea correlation.
- Its people-, organisation- and journal-coherence lie within one seed SD of the main mode.
- On idea coherence, the second mode (degree-corrected excess 0.0162) sits at approach 2's level (0.0160), but Table 1 shows it does not reproduce approach 2's memberships (A_adj 0.397).

### 6.5 Robustness statements (RL-618/619, approved, restated unchanged)

One notation change only: U_article in place of $U^{(\text{article})}$, as you asked in RL-619.

> **1. Journals.** Binary journal ties are an article×journal matrix with cell 1 if the article appeared in the journal and 0 otherwise (arm J2). Under the main weighting W1 they do not worsen the model's performance, measured against fits without the article×journal matrix (arm J1):
> - **Held-out prediction.** Average precision on hidden semantic ties changes by +0.0009 ± 0.0003 (approach 1) and +0.0013 ± 0.0006 (approach 2), mean ± SE over 10 hold-out groups. Both lie within an equivalence margin of ±10 % of the gain over the degree-only reference, by two one-sided tests at 5 % (Schuirmann 1987).
> - **No journal-shaped communities in either arm.** A community counts as journal-shaped if journal labels shuffled 999 times give p < 0.05 and its largest journal holds ≥ 25 % of its article membership. Fits with journal ties have 0.00 more such communities per fit than fits without (within-group permutation test, p = 1.0).
> - **They do shift article membership profiles slightly.** Agreement between fits with and without journal ties is 6.0 % (approach 1) and 8.5 % (approach 2) lower than between two fits of the same arm (permutation p = 0.0001).
>
> Social relational matrices are author×article, author×affiliation and article×journal in approach 1, and article×affiliation, article×article and article×journal in approach 2. A matrix's share of the loss pull is its share of the total weighted loss under the degree-only reference, $p_r = w_r L^0_r / \sum_s w_s L^0_s$. Under W1, the social matrices together hold 0.16 of the pull (approach 1) and 0.08 (approach 2). When the relation weights are reset so that they hold 0.35, fits that include binary journal ties form 0.94 (approach 1) and 0.70 (approach 2) more journal-shaped communities per fit than fits without them (p = 0.0001). The journal choice J2 is therefore valid together with W1, not on its own.
>
> **2. Approach comparison.** The two approaches predict hidden semantic ties equally well under W1. When the social side weighs more, approach 2 loses two to three times as much semantic prediction as approach 1. Approach 2's article communities depend more on the social relations.
>
> **3. Weighting.** Article membership profiles (each article's weighted membership shares over the K communities) differ between fits under W1 and under the 0.65 weighting. A weighted membership is the article's row of U_article, each column weighted by its community's reconstructed mass and scaled to sum to 1. Agreement between two fits is Track A: 1 − the Jensen–Shannon distance between the same article's profiles, after matching communities, chance-adjusted. Agreement between a W1 fit and a 0.65 fit is lower than between two fits of the same weighting with different seeds by: approach 1, 7.3 % without journal ties and 22.9 % with them; approach 2, 21.8 % without and 26.6 % with. The permutation p is 0.0001 in all four cases. The communities are therefore not invariant to the relation weighting. W1 is a decided modelling choice, not an estimate, and is reported as such.

Stage 4 is consistent with statement 2's last sentence: approach 2 shows higher co-author coherence and lower idea coherence and idea correlation (Tables 3 and 4).

### Summary of step 6

- **Same communities?** Approach 1's main mode and approach 2 find the same hyperedge communities: the cross-approach agreement is within one seed SD of the within-approach agreement.
- **Where they differ:** they agree less on articles (−4 SD) and organisations (−6 SD), the entities whose relational matrices differ between the approaches.
- **Persons:** memberships derived from approach 2's articles recover 84 % of approach 1's seed-to-seed person agreement (chance-adjusted).
- **Coherence:** approach 1's article memberships are more idea-coherent (about 7 SD) and approach 2's more social-coherent.
- **Second mode:** approach 1's 5-seed second mode resembles neither approach 1's main mode nor approach 2, and it is less idea-coherent.

Recorded as RL-647 and pushed.

Shall I next make the analysis script final? That means adding two cheap reporting extras: the uniform-model loss from RL-645, and the SD over pairs for Table 2's person agreement. After that, you would submit the one final analysis rerun.
