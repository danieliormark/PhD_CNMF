# Stage 4 — analysis specification (PROPOSAL, 2026-12-14; ticket 107)

**Status.** A proposal for the owner (owner 2026-12-14: "I approve the order and the vetos you proposed with drafting
analysis specifications"). Nothing here is decided unless it is marked DECIDED with its source. Open decisions are
collected in §10 (Table 7), each with a recommendation.

**Written blind.** Before this file was written, only the fits' convergence, epochs and run time were looked at (RL-621).
No membership, loss value, veto or agreement of a stage-4 fit has been computed. The rules below are fixed before any of
them is, so that no choice is made after seeing the results (owner, RL-498: choosing the reported fit by a measurement
would be tuning).

**Decided elements this specification rests on.**
- Stage 4 = the final refit on all data (no hidden cells) at the settings chosen in stages 1–3 (RL-438; 2026-11-03).
- 100 seeds per approach at K 4 (RL-501); both approaches reported, no ranking (RL-612).
- ~~Reported model = the converged seed with the lowest training loss that passes the vetoes; if the lowest-loss seed fails
  a veto it is flagged and the next seed is taken; its agreement with the other seeds and the medoid seed are reported
  (C4, 2026-11-09).~~ **Superseded 2026-12-14 (O4, owner: "I approve the largest mode medoid"; RL-627):** reported model =
  the medoid of the largest mode among the converged seeds that pass the four vetoes (§4); the lowest-loss seed is
  reported beside it.
- **The vetoes are the four fit-level vetoes: ghost, alignment, child×article requirement (T1) and mono-domain (DECIDED,
  owner 2026-12-14).**
- Order of presentation: steps 1–8 of RL-621 (DECIDED, owner 2026-12-14).
- Compare membership distributions, not ranks of communities (owner, RL-497).
- Weighted memberships, unweighted reported beside; per-facet matching for entity measurements; joint-vs-own matching as
  a standing check (RL-500 (2), (6)).

## 0. Setting

**Table 1 — Fits entering stage 4.** *Approach*: 1 = author facet, 2 = article×article. *Fits*: seeds 1–100, all on the
same data. *Settings*: those shared by all fits of the approach. *λ_child*: the absolute weight of the word-similarity term
(r* 0.3 × the K-4 basis; effective r ≈ 0.296 on all cells, RL-620).

| Approach | Folder (RDS) | Fits | Settings | λ_child |
|---|---|---|---|---|
| 1 | `m1_fits/stage4` | 100, all converged | K 4, KL, W1, J2, A0, start S3 at 10 % | 702.80 |
| 2 | `m1_fits/stage4` | 100, all converged | as approach 1, with article×article | 646.13 |

The seeds of one approach use the same data and differ only in their start (each draws its own 80 % of the anchor ties
plus noise, 2026-11-12), so they are exchangeable (RL-500 (4)). There are no hold-out groups and no hidden cells, so
**no held-out measure exists in stage 4**; held-out prediction is stage 3's result.

## 1. Common conventions (C1–C7)

**C1 — Unit and noise.** The unit is the seed. A quantity measured per seed is summarised over the 100 seeds by its mean,
its seed SD and quantiles (5, 25, 50, 75, 95 %); the SE of the mean is the seed SD ÷ √100. A quantity measured per pair of
seeds is summarised over the 4,950 pairs by quantiles. Every difference is reported as an absolute value, as a percentage
of a stated reference, and against the seed SD (or the pair-level spread) as yardstick (C8 of stage 3).

**C2 — Memberships.** Each entity's weighted membership is its row of the factor matrix U_f, with column k multiplied by
community k's reconstructed mass and the row scaled to sum to 1 (GLOSSARY; `measures.weighted_memberships`). The
unweighted membership (the row of U_f scaled to sum to 1) is reported beside wherever a membership enters.

**C3 — Matching of communities between two seeds.**
- Model level: Hungarian assignment on the cosine of the weighted-membership columns stacked over all facets
  (`measures.match`; the decided C6 matching), journals excluded from the matching as in stage 3 (RL-410 (b)).
- Entity measurements (§6): each facet matched on its own (RL-500 (2)). The share of communities whose own matching
  equals the joint one is reported (standing check).

**C4 — Entity set.** The coverage rule c = 0.5 (RL-345): an entity enters if its coverage is ≥ 0.5 on average over the
approach's 100 seeds. The per-seed set is reported beside.

**C5 — Agreement of two seeds.** Chance-adjusted Track A on the entity set (C4):

$$A^{\mathrm{adj}}_{st}=\frac{A_{st}-A^{0}_{st}}{1-A^{0}_{st}}$$

- $A_{st}$ = 1 − the mean Jensen–Shannon distance (natural log) between seed s's and seed t's matched memberships, averaged
  over entities of a facet, then over facets with equal weight (model level) — CLAUDE.md §4.24;
- $A^{0}_{st}$ = the same with seed t's rows shuffled within each facet (one shuffle per pair).

Track B (mass-weighted cosine) is reported beside.

**C6 — Training loss** (DECIDED, owner 2026-12-14, O1). The quantity that picks the reported model: the fit's final total training loss (data loss +
λ_child × word-similarity term, the objective the fit minimises; `loss_history[-1]`), with the final data loss
(`data_loss_history[-1]`, the quantity the aggregation has used so far) reported beside. If the two pick different seeds,
both are reported.

**C7 — Distributions as graphs.** Every distribution in §2–§7 is also drawn (PNG, looked at before it is reported).

## 2. Step 1 — run integrity

1. **Convergence:** 200 / 200 (RL-621).
2. **Vetoes, per seed** (DECIDED, owner 2026-12-14), each on the seed's own fit:

**Table 2 — The four vetoes.** *Veto*: name. *A seed fails if*: the rule. *Source*: where it was decided. *Code*: where it is
computed.

| Veto | A seed fails if | Source | Code |
|---|---|---|---|
| ghost | some community is the largest weighted membership of no entity in the entity set, in any facet | 2026-11-07 | `measures.ghosts` |
| alignment | child×article alignment over the entity set is not above its stratified shuffle's 95th percentile, or its gap over the shuffle mean is not larger than the seed SD of the observed alignment (over the 100 seeds) | option (c), 2026-11-10 | `aggregate.group_checks` |
| child×article requirement (T1) | some community's own cell holds no more than half of its child×article tie weight, on the children side or on the articles side | T1, 2026-11-19 | `pass3_readings.one_fit` |
| mono-domain | some community has presence < 0.1 in one domain and ≥ 0.5 in the other (aligned per-fit flags) | rule 2026-11-07; veto RL-460 | `measures.mono_flags` |

3. **Stability gate, per seed:** the seed's mean Track A and mean Track B over its 99 pairs both exceed the largest chance
   value over those pairs (2026-11-09 (E); `measures.stability`).
4. **Counts:** for each veto and the gate, the number of failing seeds out of 100. **Flag rule (proposal, O9):** if more
   than 20 % of an approach's seeds fail a veto or the gate (the decided counting fraction, 2026-11-24, applied to one
   group), the finding goes to the owner; there is no automatic action. Fewer failures only remove seeds from the choice
   of the reported model (§4).

## 3. Step 2 — how many distinct solutions the seeds reach

**3.1 Agreement landscape.** The 100 × 100 matrix of $A^{\mathrm{adj}}_{st}$ (model level, and per facet), its distribution
over the 4,950 pairs, and each seed's mean agreement with the other 99. Reference: the stage-2 K-4 agreement between seeds
of the same hold-out group (approach 1 / 2: 0.671 / 0.681 on articles, RL-497).

**3.2 Matching quality** (method note `two_component_reading.md` §6), per pair and per facet, summarised over pairs: for
community k of seed s and its partner π(k) in seed t, with $O_{kl}=\sum_i p^{(s)}_{ik}p^{(t)}_{il}$ over the facet's
entity set,

$$\text{purity}_k=\min\!\left(\frac{O_{k\pi(k)}}{\sum_l O_{kl}},\ \frac{O_{k\pi(k)}}{\sum_m O_{m\pi(k)}}\right)$$

a match is **forced** when purity < 0.5 (a split or a merge). **Cycle consistency** over 2,000 random triples (s, t, u):
the share of communities with $\pi_{tu}(\pi_{st}(k))=\pi_{su}(k)$.

**3.3 Modes (procedure, O2 — REVISED 2026-12-14, proposal).** A mode is a group of seeds that reach a solution with a
different community structure from the other seeds': some community is split or merged, not only its boundary placed
differently.
- **Why not a general clustering index.** The first draft (average linkage, mean silhouette ≥ 0.5, clusters ≥ 5 seeds)
  failed a simulation of 100 seeds (scratch, 200 worlds per case): it declared modes in 100 % of one-dimensional continua
  with no modes and in none of the worlds with two real modes (85/15 and 95/5, gap 4 SD, 5 dimensions). Prediction
  strength (Tibshirani & Walther 2005, JCGS 14:511; cutoff 0.8) did not separate them either (≥ 0.8 in 54 % of no-mode
  5-D worlds vs 62–67 % of two-mode worlds).
- **Same solution.** Two seeds s and t reach the same solution if their joint matching (C3) has **no forced match**: for
  every community k and every facet in the matching (journals excluded, as in C3), purity_k ≥ 0.5 (§3.2). A forced match
  means a split or a merge (method note §6). Distance:

$$d_{st}=1-\min_{f}\,\min_{k}\ \text{purity}^{(f)}_{k}(s,t),\qquad \text{same solution} \iff d_{st}\le 0.5$$

- **Clustering, best loss first** (the stream clustering of Calatayud et al. 2019, PRE 100:052308, with their partition
  distance replaced by $d$ and their threshold by 0.5): order the seeds by training loss (C6). The first seed is the
  centre of cluster 1. Each next seed joins the existing cluster whose centre is nearest (smallest $d$) if that distance
  is ≤ 0.5; otherwise it becomes the centre of a new cluster. A centre is thus the lowest-loss seed of its cluster.
- **Modes** = clusters with at least 5 seeds (5 %, the mode size the design was sized to see at least twice, RL-499).
  Clusters with fewer seeds are **outlier groups**, each listed (seeds, size, training loss relative to the best, which
  communities differ from the main cluster's centre). If only one cluster has ≥ 5 seeds, the seeds form **one solution
  family**.
- **Reported for every cluster:** size, mean chance-adjusted Track A within and between, range of training loss, the
  forced matches against the main cluster's centre per facet (which communities split or merge).
- **No multiplicity correction.** The procedure is not a set of hypothesis tests, so no p-value correction applies. The
  number of seeds enters in three ways, each handled separately: detection of rare modes (binomial, RL-499); isolated
  odd seeds (minimum size 5 → outlier groups, not modes); dependence of pair-level quantities (4,950 pairs from 100
  seeds share seeds, so SEs of pair-level means are computed by resampling seeds, not pairs).
- **Whole-solution comparison DECIDED (owner 2026-12-14: "I approve whole-solution comparison")**, with facet diagnostics (descriptive): for each pair of cluster centres, the forced matches by facet; clusters recomputed with each facet left out of the distance — a mode that disappears when one facet is left out is labelled a mode of that facet, not of the whole solution; joint vs own matching per facet as the standing check.
- **Calibration before stage 4 is read (proposal):** the same procedure applied to the saved stage-2 fits of RL-497
  (10 groups × 5 seeds pooled per cell; K 4 / 5 / 6 / 9), where K 4 had no forced matches within a group and K 5–6 had
  small groups of 2–3 outlying fits; the procedure should return one family at K 4 and isolate those groups at K 5–6.
- *Calibration result (2026-12-14, RL-625): the rule as written fails.* With soft memberships the purity of a fit compared
  with itself (self-purity) is below 1 (K 4 median: child hyperedges 0.70, other facets 0.85–0.91), so the raw threshold 0.5
  lies close to the ceiling: approach 2 K 4 splits into two "modes" that are mixed inside hold-out groups and differ in
  training loss by 0.05 %, and at K ≥ 5 every fit is its own cluster, even among fits of one group. **Proposed revision (not
  decided):** normalised purity = the cross-fit forward (reverse) share ÷ the first (second) fit's self-purity of that
  community, $\tilde\pi_k = \min\big(\tfrac{O_{kk}/\sum_l O_{kl}}{S^{(s)}_{kk}/\sum_l S^{(s)}_{kl}},\ \tfrac{O_{kk}/\sum_l O_{lk}}{S^{(t)}_{kk}/\sum_l S^{(t)}_{lk}}\big)$ with $S^{(s)} = P^{(s)\top}P^{(s)}$;
  distance and threshold unchanged. On the same fits: one family of 50 at K 4 in both approaches; at K 5 the share of
  same-group pairs judged the same solution is 0.72 / 0.86 (approach 1 / 2), at K 6 0.43 / 0.37, at K 9 (approach 2) 0;
  stopping score 1.00 at K 4, 0.90 / 0.94 at K 5, 0.62 / 0.68 at K 6, 0 at K 9.
- **Normalised purity and seven revisions DECIDED (owner 2026-12-14: "I approve the seven changes and normalised purity";
  RL-629), after an external triangulation (`normalised_purity_triangulation.md` §8–§9, RL-628).** The score in the
  distance above is the normalised purity $\tilde\pi_k=\langle p_{\cdot k},q_{\cdot k}\rangle/\max(\lVert p_{\cdot k}\rVert_2^2,\lVert q_{\cdot k}\rVert_2^2)$
  (= the cross-fit share ÷ each fit's self-purity; = cosine × smaller/larger norm; Braun-Blanquet for 0/1 memberships):
  $d_{st}=1-\min_f\min_k\tilde\pi^{(f)}_k(s,t)$, same solution iff $d_{st}\le 0.5$. Revisions:
  1. the cosine and the norm ratio are reported beside every score; a community with zero membership mass on a facet's
     active entities in either seed makes the pair forced (flagged);
  2. permutation null of the whole procedure: for every pair, one seed's entity rows shuffled within each facet, the
     joint matching redone and $d$ recomputed; reported beside the observed distribution (stage-2 check: null minimum
     0.12–0.22, every community ≤ 0.40 at 95 %);
  3. the mode rule reads the aligned numbering (RL-260); the number of non-identity within-fit permutations is reported;
  4. beside the minimum, per pair: the facet and community holding it, the number of communities below 0.5 and their
     share of membership mass, per facet;
  5. cluster centre = the founding seed, i.e. the lowest-loss seed of its cluster, never updated; seeds enter in
     training-loss order (deterministic); sensitivity: the clustering repeated under 100 random seed orders (share of
     seeds whose mode changes, number of modes);
  6. the stopping score is called **leave-one-out empirical coverage** (motivated by, not equal to, the Good–Turing
     coverage);
  7. a simulation of the score's mechanics (no fits): `fit/normalised_purity_simulation_rl629.py`.
  A forced match is described as "the matched community shares less than half of its membership" (a 70 / 30 split is not
  forced), not as evidence of a particular split or merge.

**3.4 Stopping score (leave-one-out empirical coverage; name DECIDED 2026-12-14, RL-629) and top-up (O3 — ELABORATED 2026-12-14, proposal).** The question: have 100 seeds found every solution
that a further seed would be likely to reach? Calatayud et al. (2019) estimate the probability that new partitions fall
within the clusters already defined and check it on hold-out partitions; the version here is the project's adaptation
(their exact criterion was not checked in the full text).
- **Score.** For each seed s = 1, …, 100: apply §3.3 to the other 99 seeds; s **falls in** if its distance $d$ to some
  cluster centre found among the 99 is ≤ 0.5 (it would join an existing cluster, of any size). Score = the share of the
  100 seeds that fall in — an estimate of the probability that a new seed reaches a solution already seen. Under a single
  solution family every seed falls in, so the score is 1.0; each seed with a solution of its own lowers it by 0.01. Its
  SE near 0.9 is about √(0.9 × 0.1 / 100) ≈ 0.03.
- **Literature basis.** (1) Calatayud et al. (2019): estimate the probability that new runs fall within the clusters already found, and check it on held-out runs. (2) Good (1953, Biometrika 40:237–264; formula credited to Turing): the probability that the next draw is of a type not yet seen is estimated by $n_1/N$, the share of the sample made of types seen exactly once; the sample coverage is $1-n_1/N$. A seed falls out of the leave-one-out score when no other seed reaches its solution, so the score is (up to small changes of the clusters when one seed is left out) the Good–Turing coverage $1-n_1/N$ with $n_1$ = seeds whose solution is reached by no other seed. The cut-off 0.9 and the top-up of 50 seeds are the project's own (pre-registered 2026-12-05), not taken from the literature. *[Corrected 2026-12-15, RL-655, after reading the full text (arXiv 1905.11230v3): the paper itself gives 0.9 as an example ("when σ is higher than, say, 0.9"); only the top-up of 50 is the project's own. Their score σ = p_c/p_v uses repeated random hold-out (p_v = 100, or p/2 if p < 200), not leave-one-out; ours is an adaptation and is more lenient (a solution reached by two seeds no longer lowers it).]*
- **Top-up rule.** If an approach's score is below 0.9 (an estimated ≥ 10 % chance that a new seed reaches an unseen
  solution), 50 more seeds of that approach are fitted (seeds 101–150, ≈ 1.7 CPU-hours at stage-4 speed; the size
  pre-registered on 2026-12-05).
- **After a top-up**, two results are reported: (i) the **hold-out check** — the share of seeds 101–150 that fall into
  clusters found among seeds 1–100 (a direct test of the estimate); (ii) §3.3 and the score on all 150 seeds.
- **Bound.** If the score is still below 0.9 after one top-up, no further seeds are added automatically; the landscape is
  reported as not saturated and the owner decides.
- **Reported model after a top-up:** chosen by §4 over all converged seeds (1–150); if a top-up seed becomes the reported
  model, this is flagged.

**3.5 If modes exist (O4).** Entity measurements (§6) are computed within each mode as well as over all seeds; the
difference between modes is reported separately (method note §6); the reported model is the medoid of the largest mode
(§4, O4 DECIDED); the medoid of every other mode is reported beside it.
- **Implemented (owner 2026-12-14: "Yes, add the per-mode measurements to the script"; RL-637)**, after steps 1–2 showed
  two modes in approach 1 (95 + 5 seeds, RL-636). Main mode = the mode of the reported model. Step 3: each other mode's
  medoid by the §4 rule (if no seed of the mode passes the vetoes, the seed with the highest mean agreement in the mode is
  its reference, flagged), its $A^{\mathrm{adj}}$ and $d$ with the reported model, mean $A^{\mathrm{adj}}$ within the
  mode, within the main mode and between them, and its training loss minus the main mode's. Steps 4 and 6 (coherence,
  idea correlation): every per-seed quantity within each mode (all / passing seeds of the mode) and each other mode minus
  the main mode, with two yardsticks — the main mode's seed SD and the SE of the difference,
  $\sqrt{s^2_{\text{main}}/n_{\text{main}}+s^2_{\text{mode}}/n_{\text{mode}}}$; the other medoid's contents as for the
  reported model. Step 5: within a mode each seed is matched on its own (C3) to the mode's reference seed (the reported
  model for the main mode); $\bar p$, SE and main share as §6. Difference between modes, both in the reported model's
  numbering (each seed matched on its own to it): per entity the largest $|\bar p_{\text{mode}}-\bar p_{\text{main}}|$
  over communities and whether the main community of $\bar p$ differs; yardstick = 200 draws of as many main-mode seeds
  as the mode has, compared with the rest of the main mode. Step 6: cross-approach agreement and derived person
  memberships per combination of modes, with the within-mode agreement as yardstick. Figure
  `stage4_mode_difference_a{a}.png`.
- **Reported model vs another mode's medoid** (owner questions 2026-12-15; scratch so far, RL-639/640): per facet
  $A^{\mathrm{adj}}$, share of entities whose main community differs, normalised purity, flow $O_{kl}/\sum_{l'}O_{kl'}$ and
  community sizes; community mass, domain presence and relation loss; on observed ties the tie-weighted mean co-membership
  and the **correlation of tie co-membership between two fits (DECIDED, owner 2026-12-15: "I approve the proposed concept
  Correlation of tie co-membership between two fits")**; yardstick = the reported model vs each other seed of its mode.
  Breakdown by entity sharpness (largest weighted membership, bins < 0.40 / 0.40–0.55 / 0.55–0.70 / 0.70–0.85 / ≥ 0.85;
  Gini beside) and for the 50 entities with the largest loading per community and facet (owner request). **Implemented
  (RL-641; owner 2026-12-15: "you can add medoid comparison (RL-639) and this sharpness / top-50 breakdown to
  fit/stage4_analysis.py")**: block `modes_compared` (only when an approach has ≥ 2 modes and a reported model); figure
  `stage4_modes_compared_a{a}_{mode}.png`; log lines "modes compared". Entity measures on active entities, A_adj on the C4
  entity set (as step 2); within-the-other-mode comparisons use that mode's reference seed, its own bins and top lists.
  **Extended (RL-642; owner 2026-12-15: "yes, extend sharpness / top-50 breakdown to approach 2's single family")**: the
  within part (reported model vs every other seed of its mode, or of the single family) for every approach with a
  reported model (`modes_compared.<a>.within_main_mode`; figure `stage4_within_family_a{a}.png` when there is one family).

## 4. Step 3 — the reported model per approach

- **Reported model — DECIDED 2026-12-14 (O4; owner: "I am actually now sure whether we should report the best model
  (lowest loss) or the most representative model in terms of mode. Because reporting the best model appears a bit of
  cherry picking to me"; then "I approve the largest mode medoid"; RL-627). Replaces the lowest-loss rule of 2026-11-09.**
  The **medoid of the largest mode**: among the seeds of the largest mode (§3.3; the single family if there is one) that
  passed all four vetoes, the seed with the highest mean $A^{\mathrm{adj}}$ (C5, model level) with the other seeds of
  that mode. If it fails a veto, it is flagged with the failing veto and the seed with the next-highest mean agreement in
  the same mode is taken. Implementation details DECIDED (owner 2026-12-14: "I approve the medoid details"): mean agreement over all other
  seeds of the mode, whether or not they pass the vetoes; two modes of equal size → flagged, the owner decides. The medoid
  is one fitted seed, used as fitted (no averaging, no consensus).
- **Stability gate as a fifth veto — DECIDED 2026-12-14 (owner: "if a medoid fails the stability [gate], it is a reason to
  think about the method quality rather than report the model, therefore I would consider having it as a veto"; RL-632).**
  Eligibility = the four vetoes and the gate (§2 item 3); this settles the §2.4 / §4 wording difference. A seed that
  fails is skipped as for any veto. **Method-quality flag** to the owner if the seed with the highest mean agreement in the
  largest mode fails the gate, or no seed of the largest mode passes the vetoes. The passing set of steps 4–6 (RL-631)
  uses the same five vetoes. **Flag behaviour DECIDED (owner 2026-12-14, RL-633):** "When the flag fires, the script still
  reports the next eligible seed of the mode, with the flag beside it. - this is the desired behaviour".
- **Selection record — DECIDED (owner 2026-12-14: "it is also important to know if the reported model is the one
  originally selected or it was not the first choice, so we should know which models were flagged/rejected by vetos";
  RL-633).** Per approach: the first choice (highest mean agreement in the largest mode), whether the reported model is it,
  the reported model's rank in the mode, the seeds rejected before it with their failing vetoes, the full ranking of the
  mode (mean agreement, loss rank, vetoes failed), the seeds each veto rejects over all 100, and the lowest-loss seed
  overall with any veto it fails.
- **Beside it:** the lowest-loss seed that passes the vetoes (final total training loss, O1), with the loss gap
  (% of the medoid's loss) against the seed SD of the training loss as yardstick, their $A^{\mathrm{adj}}$, and whether it
  lies in the largest mode; the medoid over all seeds if it differs from the reported model.
- Reported: the reported model's loss rank and its loss distance from the median seed (%); its mean agreement with the
  other seeds (and its percentile among the 100 seeds' means); the spread of training loss over seeds (seed SD; range as
  % of the best).

## 5. Step 4 — what the reported models contain

Each measure is given for the reported model and as a distribution over the 100 seeds (the yardstick for "typical").

1. **Captured share per relational matrix:** $c_r = 1 - L_r(\text{fit}) / L_r(\text{degree-only})$, with the pull share
   $p_r$ and the realised share $s_r$ (as stage 3, `d1_analysis.loss_shares`; GLOSSARY E11 for the degree-only reference).
   *Added (RL-645 approved, implemented RL-648):* the uniform model's loss $L_r(\text{unif})$ (every fitted cell = S /
   number of fitted cells) and, per relational matrix, (a) $1 - L_\text{deg}/L_\text{unif}$, (b) $1 - L_\text{fit}/L_\text{unif}$,
   (c) = (b) − (a); block `uniform_model`.
2. **Community mass:** each community's share of the reconstructed tie weight, per relational matrix and over all of them.
3. **Domain presence:** each community's presence in the semantic and the social domain; the number of communities
   present (≥ 0.5) in both.
4. **Tie weight between communities:** per relational matrix, the share of reconstructed tie weight on the off-diagonal
   cells of the core matrix $Z_r$ (attributed to community pairs as in GLOSSARY term 9).
5. **Child×article requirement margins:** per community, the own cell's share of its child×article tie weight, smaller of
   the two sides, minus 0.5.
6. **Generic vocabulary:** per community, the share of its child-side tie weight on genre hyperedges (study A has them;
   reported as a finding wherever a catch-all community appears, 2026-11-19).
7. **Journal-shaped communities** (C7 community test of stage 3: 999 label shuffles; flagged if p < 0.05 and the largest
   journal holds ≥ 25 % of the community's article membership): number per seed and in the reported model. **RL-444
   contingency:** if the reported model has a journal-shaped community, or more than 20 % of seeds do, it goes to the
   owner (owner, RL-444: "we can consider making a mechanism to prevent it or removing journal facet in the worst case").
8. **Team-shaped communities** (approach 2; the same test with co-author groups) and the **closure ratio of
   article×article** (reconstructed ÷ observed tie weight crossing main-community boundaries; standing measurement,
   2026-11-18).

## 6. Step 5 — how certain each entity's membership is across seeds

Per facet, on the entity set (C4), each facet matched on its own to the reported model (C3):
1. the average membership over seeds $\bar p_i$ and, per community, its SE over seeds;
2. the share of seeds whose main community equals the reported model's;
3. distributions per facet and per tie-count band (visible ties in the facet's relational matrices);
4. coverage share and placed share per facet — the organisations' placed share is not comparable across approaches
   (RL-609).

The two-part split of the variation (within-fit membership mixedness and restart disagreement, method note) is computed
only if the owner adopts it (O5).

## 7. Step 6 — the two approaches side by side (descriptive, no ranking)

1. Agreement between approaches on the facets they share (article, child, parent, journal, organisation): reported model
   vs reported model, and over all 10,000 seed pairs (one seed from each approach), against the within-approach seed-pair
   agreement as yardstick (§3.1).
2. Derived memberships of persons with ≥ 2 articles (stage-3 3a M4, O8 of stage 3: weighted by author×article tie
   values, unweighted beside): approach 1's author memberships vs approach 2's derived ones. *Added (RL-648):* the SD over
   pairs (or seeds) of each mean, as its noise yardstick.
3. People coherence and idea coherence (uniform-null and degree-corrected excess, idea correlation beside; GLOSSARY E9),
   per approach, reported model and seed distribution.
   *Added (DECIDED RL-649, implemented RL-651):* the linked-minus-unlinked co-membership difference L − M = uniform-null
   excess ÷ (1 − s), s = linked pairs ÷ all article pairs.
4. The approved robustness statements (RL-618/619) are restated beside, unchanged.

## 8. Step 7 — what the communities contain

For each community of the reported model and each facet: the entities with the largest contribution (weighted membership ×
the entity's tie weight), as a list with values, plus each community's journals and organisations by share of its article
membership. This is a description, not a labelling. A systematic qualitative labelling of communities would be a new
measure and needs the owner's approval (O6). Person-level lists stay on RDS (standing rule); outputs contain counts and
public names of journals, organisations and hyperedges only.

## 9. Implementation and cost

- Script `fit/stage4_analysis.py` (saved fits only; no new fits unless the top-up rule fires). Reuses `aggregate`,
  `measures`, `d1_analysis`, `stage3_analysis`, `pass3_readings`, `seed_modes_check`.
- Cost estimate: the agreement matrices are the largest part (4,950 pairs per approach + 10,000 cross-approach pairs; stage-2
  pace ≈ 0.1 s per pair) plus 200 × 999 journal-label shuffles; ≈ 20–40 minutes on 16 cores. Run as a CSF job submitted
  by the owner (or on incline with permission).
- Output: `fit/results/stage4/stage4_analysis.{json,md,log}` and the graphs; numbered tables with captions.

## 10. Open decisions

**Table 7 — Open decisions.** *Options*: the choices. *Recommended*: the assistant's recommendation (not a decision).
*Why*: the reason.

| # | Decision | Options | Recommended | Why |
|---|---|---|---|---|
| O1 | quantity that picks the reported model (C6) | (a) total training loss (data + λ_child term); (b) data loss only, as the aggregation has used | **DECIDED (a), (b) beside (owner 2026-12-14: "O1 approved")** | (a) is what the fit minimises; choosing restarts by the minimised objective is standard practice (2026-11-18); (b) ignores the term the setting includes |
| O2 | mode procedure (§3.3) | (a) REVISED: best-loss-first threshold clustering on the forced-match distance, clusters ≥ 5 seeds, calibrated on stage-2 fits first; (b) Markov clustering of a same-solution graph as in Clumpak (Kopelman et al. 2015); (c) the first draft (average linkage + silhouette ≥ 0.5) | (a) | the first draft failed a simulation (§3.3); (a) has a threshold with a meaning (split / merge), a literature model (Calatayud et al. 2019) and no chaining; (b) needs a similarity threshold too |
| O3 | stopping score and top-up (§3.4) | (a) leave-one-out score on the §3.3 rule, one top-up of 50 seeds if < 0.9 with a hold-out check, then owner; (b) no top-up, score reported only | (a) | pre-registered size (2026-12-05); cost ≈ 2 CPU-hours per approach at stage-4 speed |
| O4 | reported model outside the largest mode | (a) keep C4's choice, flag it, report the largest mode's best seed beside; (b) take the best seed of the largest mode | (a) | C4 is decided; (b) would be a choice by a measurement unless fixed now (RL-498) — **DECIDED: medoid of the largest mode (owner 2026-12-14: "I approve the largest mode medoid"; RL-627)**, after reopening ("reporting the best model appears a bit of cherry picking to me") |
| O5 | two-part split of entity variation | (a) adopt now (method note §3–§8); (b) report only $\bar p_i$, SE and main-community share now; adopt after the planted check | (b) | the method note is still a proposal; its planted-world check is not discussed yet — **DECIDED (b) (owner 2026-12-14: "now report b. the 2 part split of entity variation is good to be reported as well (bayme on later stages)")** — split reported at a later stage |
| O6 | qualitative labelling of communities | (a) descriptive lists only (§8); (b) a labelling protocol, proposed separately | (a) now | a labelling is a new measure (needs approval) — **DECIDED: postponed (owner 2026-12-14: "we can should posstpone the qualitative labeling and exploration until later steps, once we see what managed to pass through vetos")** |
| O7 | the staged plan's "re-check of the loss at K₁, K₂" | (a) withdraw; (b) run (≈ 100 fits) | (a) | its premise was overridden by the KL decision (2026-11-18): squared error fails the child×article requirement in every fit — **DECIDED (a) withdraw (owner 2026-12-14: "I approve to withdraw")** — caveat recorded: K 4 itself was not fitted under squared error (pass-1 grid K 3, 5, 8, 13, 20) |
| O8 | optional graded swap at the final settings | (a) not run; (b) run (≈ 80 fits, confirmation only) | owner's call | it confirms, it decides nothing — **DECIDED (b) run (owner 2026-12-14: "I approve to run")** — built: `fit/stage4.py swap` → `fit/slurm/jobs_stage4_swap.jsonl` (80 fits), `fit/slurm/stage4_swap.sh` |
| O9 | flag rule for veto and gate failures (§2) | (a) > 20 % of seeds → owner; (b) any failure → owner | (a) | the decided counting fraction; a few failing seeds only change which seed is reported — **DECIDED (a) (owner 2026-12-14: "I approve a")** |
