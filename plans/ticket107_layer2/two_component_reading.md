# Two-component measurement of instability across restarts — method note

**Status: proposal, revision 2 (2026-12-05). Not adopted.** The owner will decide whether to make the measurement official
after the planted-world check is discussed (owner: "on making the reading above official once we are sure we are on the
same page"). Revision 1 is `two_component_reading_triangulation.md`, the version reviewed by another model; the review is
`Triangulation on the two-component model of entropy(instability)` (same folder). Records: RUN_LOG RL-497 to RL-502,
design doc entries of 2026-12-04 and 2026-12-05, GLOSSARY E12.

## 1. Purpose

Stage 4 refits the chosen model on all data with many restarts ("seeds"). The reported model is one fit (decision C4,
2026-11-09). This note describes how to use the other restarts to say, for each entity, how its membership varies from
restart to restart, and what that variation may and may not mean.

## 2. What is decided and what is not

**Table 1.** State of each element. *Columns: element; state; source.*

| Element | State | Source |
|---|---|---|
| Stage 4: final refit on all data, reported model = converged seed with the lowest training loss that passes both vetoes, its agreement with the other seeds and the medoid seed reported | decided | C4, 2026-11-09 |
| Stage 4: 100 seeds per approach at K 4 (K-6 reserve, if used: 100) | decided | owner, 2026-12-05 (RL-501) |
| Compare membership distributions, not ranks of communities | owner's view | owner, 2026-12-04 (RL-497) |
| Names of the two parts: **within-fit membership mixedness** and **restart disagreement** | decided | owner, 2026-12-05 (RL-501) |
| The measurement itself (sections 3–8) | proposal | this note |
| Planted-world check of the interpretation (section 9) | to be discussed | owner, 2026-12-04 |
| Mode-detection procedure, thresholds | not set | sections 6 and 8 |

## 3. Quantities

### 3.1 Memberships

For entity i of a facet (article, child or parent hyperedge, author, organisation, journal) in restart s, the
**weighted membership** is

$$p^{(s)}_{ik}=\frac{\tilde U^{(s)}_{ik}\,w^{(s)}_k}{\sum_{l}\tilde U^{(s)}_{il}\,w^{(s)}_l},\qquad \sum_k p^{(s)}_{ik}=1,$$

where $\tilde U^{(s)}$ is the facet's factor matrix with unit-norm columns and $w^{(s)}_k$ is community k's weight (its
size in the reconstruction, squared-size form; `fit/measures.weighted_memberships`). The weighted membership is the
entity's share of participation in the reconstructed ties. It moves when the entity's own factor row moves **and** when
the community weights move. A sensitivity measurement without weights is reported beside it: the row of $\tilde U^{(s)}$
normalised to sum to 1. The two measurements need not agree; where they differ, the community weights drive the variation.

### 3.2 Matching restarts

Community numbers are arbitrary in each restart, and the model also lets each facet number its communities
independently within one fit (GLOSSARY, "Community numbering and link structure"). Two uses need two procedures:

- **Per-entity measurements (this note).** Each facet is matched on its own. Every restart s is matched to the reported fit
  by the Hungarian algorithm on the cosine between that facet's weighted-membership columns. This needs no assumption
  about how facets correspond within a fit.
- **Statements that link communities across facets** (e.g. "the authors of article community 2"). Each fit is first
  aligned within itself (the decided alignment, `fit/align.py`, 2026-11-17), then the article-anchored numbering is
  matched across restarts and applied to all facets.
- **Standing check.** The share of communities for which the joint matching (all facets stacked, as the decided
  membership-change measurement C6) gives the same partner as each facet's own matching. Stage 2: 100 % at K 4, 95–100 %
  at K 5–9 (RL-498).

Robustness: the same measurements with every restart matched to the medoid seed instead of the reported fit. Joint
alignment of all restarts at once (as CLUMPP does) is an alternative not yet tried.

### 3.3 The decomposition

With S restarts matched to the reference, the average membership of entity i is

$$\bar p_{ik}=\frac{1}{S}\sum_{s=1}^{S}p^{(s)}_{ik},$$

and, with entropy in bits, $H(p)=-\sum_k p_k\log_2 p_k$, its entropy splits exactly into two parts:

$$H(\bar p_i)=\underbrace{\frac{1}{S}\sum_{s=1}^{S}H\big(p^{(s)}_i\big)}_{\text{within-fit membership mixedness}}+\underbrace{\mathrm{JSD}\big(p^{(1)}_i,\dots,p^{(S)}_i\big)}_{\text{restart disagreement}}.$$

- **Within-fit membership mixedness** $M_i$: how spread the entity's membership is over communities inside a fit,
  averaged over restarts. From 0 (one community in every restart) to $\log_2 K$ (2 bits at K 4).
- **Restart disagreement** $D_i$: the generalised Jensen–Shannon **divergence** (Lin 1991) of the S memberships, in
  bits. From 0 (identical memberships in every restart) to $\log_2\min(S,K)$. Equivalently, it is the mutual information
  between "which restart" and "which community": how much knowing the restart tells about where the entity's membership
  lies.

The split holds by definition, for any probability vectors; it needs no probabilistic model. It must use the
divergence, not the Jensen–Shannon distance (its square root), which does not add up with entropies (GLOSSARY E12).

**Table 2.** Worked examples at K = 4. *Columns: case; memberships per restart (communities 1–4); within-fit membership
mixedness M; restart disagreement D (both in bits); M + D = entropy of the average membership.*

| Case | Memberships | M | D | M + D |
|---|---|---|---|---|
| A evenly spread | (.26 .25 .25 .24), (.24 .26 .24 .26) | 2.00 | 0.00 | 2.00 |
| B firm, switches between two | (.9 .1 0 0), (.1 .9 0 0) | 0.47 | 0.53 | 1.00 |
| C stable near tie | (.46 .44 .05 .05), (.44 .46 .05 .05) | 1.47 | 0.00 | 1.47 |
| D firm, three different main communities (3 restarts) | 0.9 on community 1, 2, 3 in turn | 0.57 | 1.02 | 1.58 |
| E stable, firm | (.90 .05 .03 .02), (.88 .06 .04 .02) | 0.66 | 0.00 | 0.66 |

Ranks of communities would mislead here: in case A every rank changes, yet the membership is the same; in cases B and C
the same single swap occurs, yet only B is a real change.

## 4. Interpretation

**Table 3.** What each part may and may not be read as. *Columns: quantity; defensible interpretation; interpretation to avoid.*

| Quantity | Defensible interpretation | Interpretation to avoid |
|---|---|---|
| Within-fit membership mixedness | how diffusely the fitted solutions spread the entity's participation over communities | "aleatoric" uncertainty; proof that the entity is substantively intermediate (diffuseness can also come from weak information or the model's preference for spread memberships) |
| Restart disagreement | how sensitive the entity's membership is to the optimisation start (path dependence, near-equal optima) | "epistemic" uncertainty about its true community; uncertainty given the data (restarts use the same data and are not posterior samples) |
| Their sum | entropy of the entity's average membership over the observed restarts | total statistical uncertainty |

The four combinations are **descriptive labels**, not explanations:

**Table 4.** Descriptive labels. *Rows: restart disagreement relative to the reference of section 7; columns: within-fit
membership mixedness relative to the same reference; cells: label (example from Table 2).*

| | low mixedness | high mixedness |
|---|---|---|
| **low disagreement** | core member (E) | stable shared entity (C, A) |
| **high disagreement** | contested (B, D) | poorly determined |

"Contested" (each fit places the entity firmly, restarts choose different communities) has at least three explanations,
which the pattern alone does not separate:

1. boundary ambiguity: the data support two placements about equally;
2. weak reconstruction: the entity's ties carry too little information to fix its membership;
3. competing solutions: the model has near-equal optima that differ for this entity, although the entity itself is not
   ambiguous.

Diagnostics that help separate them, reported beside the label: the entity's tie counts per relation; its contribution
to the reconstruction loss; whether it belongs to a community that is split or merged in other restarts (section 6);
held-out prediction of its ties where hold-out fits exist (stage 2; stage 4 has no hidden cells).

Stability is not correctness: an entity with a single tie can be perfectly stable because that tie fixes its
membership (stage 0: authors with 1 tie more stable than authors with 3 or more, RL-356).

## 5. Measurements per entity

For every entity with at least one tie, per facet:

1. $M_i$ and $D_i$ (continuous, bits), with the weighted and the unweighted membership (section 3.1).
2. The average membership $\bar p_i$ and, per community, its standard error over restarts.
3. For entities whose disagreement exceeds the reference: the number of distinct main communities across restarts (2 =
   switching between two communities, 3 or more = among several), the share of restarts behind each (e.g. 46 / 3 / 1
   is one dominant assignment with exceptions; 18 / 16 / 16 is broad disagreement), and the gap between the largest and
   second-largest membership in each restart.
4. Whether the entity's main community in the reported fit is one of the communities flagged in section 6.

Reported as distributions per facet and per tie-count stratum (two-dimensional plots of M against D), not only as
counts in the four cells.

## 6. Community-level checks come first

A community that is split or merged in another restart makes every member look unstable, so entity measurements are
interpreted only after these checks. For two restarts s and t, the article (or any facet's) membership mass the two
share is

$$O^{(s,t)}_{kl}=\sum_i p^{(s)}_{ik}\,p^{(t)}_{il}.$$

For community k of restart s and its matched partner π(k) in restart t:

$$\text{forward}_k=\frac{O_{k\pi(k)}}{\sum_l O_{kl}},\qquad \text{reverse}_k=\frac{O_{k\pi(k)}}{\sum_m O_{m\pi(k)}},\qquad \text{purity}_k=\min(\text{forward}_k,\text{reverse}_k).$$

Forward is the share of k's mass that lands in its partner; reverse is the share of the partner's mass that comes from
k. A low forward value with a high reverse value indicates that k was split; the opposite indicates a merge. A match is
**forced** when purity < 0.5. Chance purity ≈ 1/K.

Further checks: **cycle consistency** (for restarts s, t, u, the share of communities with $\pi_{tu}(\pi_{st}(k)) =
\pi_{su}(k)$); **modes** — groups of restarts that converge to different, internally consistent solutions, as opposed
to single outlier fits. The mode-detection procedure (agreement measure, clustering method, rule for how many modes) is
to be fixed before the stage-4 fits are read; candidates: average-linkage clustering of the restarts' agreement matrix
with a stated gap rule, or Markov clustering as in Clumpak (Kopelman et al. 2015). After fitting, the stopping score of
Calatayud et al. (2019) is computed: the share of held-out restarts that fall into modes found among the others; if it
is below 0.9, more restarts are added. If modes exist, entity measurements are computed within each mode, and the
difference between modes is reported separately.

## 7. Reference: degree-stratified permutation

What is called "chance" elsewhere is here a **degree-stratified permutation reference**: within each facet and each
stratum of relation-specific tie counts (e.g. semantic and social tie counts of an article separately), the restarts'
memberships are shuffled among entities independently per restart, and M and D are recomputed. It answers: how much
agreement would appear if memberships were assigned to other entities with a comparable tie profile? It is a
conditional reference for entity-specific correspondence, not a null model for the existence of communities. No
universal thresholds for "low" and "high" are set; the labels of Table 4 are applied relative to this reference and,
later, to the planted-world calibration.

## 8. Estimation

- **Two targets.** The exact split of the observed set of restarts has no estimation error. As an estimate of the
  disagreement expected over all possible starts, it is biased downwards at small S: by concavity of entropy, the
  entropy of a sample average under-estimates the entropy of the expected membership, while the mean entropy is
  unbiased. The bias shrinks as S grows.
- **Independence.** In stage 4 every restart uses the same data and draws its own start (a seed-specific random 80 % of
  the anchor ties for the start, plus noise; decided 2026-11-12), so restarts are exchangeable. In stage 2, fits of
  different hold-out groups also differ by the hidden cells; there, variation within a group and between groups are
  reported separately.
- **Stabilisation curve.** M and D (their distributions per facet) computed on growing random subsets of the 100
  restarts (10, 20, …, 100), to show whether they have settled.
- **Precision.** At 100 restarts the standard error of the typical entity's average membership is ≤ 0.036 in every
  facet, and a mode reached by 5 % of restarts is seen at least twice with probability 0.96 (RL-499, RL-501).

## 9. Validation plan (to be discussed with the owner)

A planted world with known memberships, fitted with about 20 restarts, built with the real relation structure and full
core matrices (including links between communities), containing five entity types:

**Table 5.** Planted entity types and the pattern each should produce. *Columns: type; expected within-fit membership
mixedness; expected restart disagreement; purpose.*

| Type | Expected M | Expected D | Purpose |
|---|---|---|---|
| clearly assigned, many ties | low | low | core-member benchmark |
| truly mixed between two communities | high | low | stable shared benchmark |
| clearly assigned, few ties | variable | possibly high | separates weak evidence from true mixing |
| two near-equal hard placements | low | high | contested benchmark |
| diffuse and weakly observed | high | high | poorly determined benchmark |

Also: whether the matching and alignment of section 3.2 recover the known correspondence after each facet's
communities are renumbered independently; numbers of ties, community sizes and separation varied.

## 10. Evidence so far (stage-2 fits, saved fits only)

- K 4, both approaches, 10 hold-out groups × 5 seeds: no forced matches within a group in any facet except journals
  (2 % in approach 1); joint = own matching for 100 % of communities; cycle consistency 1.0; no modes among 50 fits
  (any mode < 6 %, 95 % bound). Matched communities share 60–77 % of their membership mass (median by facet).
  Agreement (chance-adjusted Track A) 0.55–0.77 by facet, lowest for authors and organisations (RL-497, RL-498).
- Between two seeds, 23–24 % of articles change their main community; near ties change about 2.5 times as often, but
  68–76 % of changes are articles placed firmly in the first seed (gap ≥ 0.5), i.e. boundaries differ between seeds
  (RL-480).
- K 5–9: forced matches (child hyperedges up to 43 %, journals up to 54 % at K 6) and small modes of 2–3 fits in 50;
  their training loss is within 0.5 % of the best, so the loss hardly separates them (RL-497).

## 11. Literature and adaptation

**Table 6.** Sources. *Columns: source; what it supports; what it does not establish here.*

| Source | Supports | Does not establish |
|---|---|---|
| Lin (1991), IEEE Trans. Inf. Theory 37:145 | the generalised Jensen–Shannon divergence and the exact split | any interpretation of restarts |
| Endres & Schindelin (2003), IEEE Trans. Inf. Theory 49:1858 | the square root of the divergence is a metric (distance vs divergence) | — |
| Houlsby et al. (2011), arXiv 1112.5745 | predictive entropy minus expected entropy as disagreement among models (Bayesian) | that restarts are posterior samples |
| Depeweg et al. (2018), ICML | aleatoric vs epistemic decomposition under a probabilistic model | that these labels apply to restarts of a fixed objective |
| Peixoto (2021), PRX 11:021003; Riolo & Newman (2020), PRE 101:052306 | populations of alternative partitions, per-node marginals, consensus and dissensus | that restart frequencies are posterior probabilities; the split for mixed memberships |
| Gfeller, Chappelier & De Los Rios (2005), PRE 72:056135 | entities that move under perturbation of edge weights lie between clusters | the same for perturbation of the start |
| Jakobsson & Rosenberg (2007, CLUMPP); Kopelman et al. (2015, Clumpak); Behr et al. (2016, pong) | matching replicate mixed-membership runs; label switching vs genuine modes; runs per mode | the stacked-cosine matching used here |
| Calatayud et al. (2019), PRE 100:052308 | clustering solutions into a landscape; consensus blurs distinct solutions; stopping score for the number of searches | — |
| Belford, Mac Namee & Greene (2018), Expert Syst. Appl. 91:159 | instability of NMF topic models across initialisations, including document–topic associations | the two-component measurement |
| Brunet et al. (2004), PNAS | number of runs chosen by stabilisation of the consensus matrix; rank chosen where the cophenetic correlation starts to fall | — |

No source was found that applies this split to mixed memberships of a factorisation across optimisation restarts. The
measurement is a theoretically motivated adaptation: the restarts as the ensemble, the use of matched weighted memberships,
the labels of Table 4 and the count of main communities are the project's own.

## 12. Open items

1. Adoption of the measurement (owner), after the planted-world check is discussed.
2. The mode-detection procedure and the rule for adding restarts, fixed before stage-4 fits are read.
3. Tie-count strata for the permutation reference (which relations, which band edges).
4. Whether a joint alignment of all restarts (CLUMPP-style) replaces matching to the reported fit.
5. The planted-world design (section 9) and its cost.

## Revision history

- Revision 1 (2026-12-04, `two_component_reading_triangulation.md`): first summary, reviewed by another model.
- Revision 2 (2026-12-05, this note): owner's names for the parts; divergence in bits throughout (examples no longer in
  distance units); per-facet matching for entity measurements and within-fit alignment for cross-facet statements; descriptive
  labels with three explanations for "contested"; unweighted memberships as a sensitivity measurement; directional overlap
  defined; degree-stratified permutation reference; two estimation targets and a stabilisation curve; five planted
  entity types; Belford et al. (2018) added; correction to the review: restarts do not share anchor subsets.
