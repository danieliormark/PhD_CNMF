# Degree-preserving no-link worlds — design (RL-569, 2026-12-11)

**Status: PROPOSAL, not decided. No fits run.** The owner asked for the design ("yes, design degree-preserving worlds",
2026-12-11) after RL-568. It is built on the world generator `fit/planted_offdiag.make_world`. Implementing it, the
pre-fit checks (§6) and the fits (§7) each need the owner's approval.

Terms used throughout:
- **Tie count of an entity in a relation**: the number of tied cells in its row (or column) of that relation's matrix,
  counting visible and hidden ties.
- **Tie count of an entity**: the sum of its tie counts over all relations it enters.
- **Damped side of a relation**: the facet whose per-tie weight falls with the entity's tie count (Table 2).
- **W0**: the current worlds. **W1, W2**: the two proposed variants (§4).

## 1. Why: two ways the current worlds differ from the real data

The current world (W0) works like this:
- The truth is a real fit's memberships U with diagonal cores Z, giving $\hat x_{ij} = (U^{(a)} Z^{(r)} U^{(b)\top})_{ij}$.
- Every cell gets a Poisson count with mean $\lambda_{ij} = s_r \hat x_{ij}$.
- The scale $s_r$ is set so that the world has as many tied cells as the real relation.

This differs from the real data in two ways.

**(a) Redraw noise (RL-568).** Each entity's tie count is redrawn. About 40 % of real one-tie entities get no tie at all.
An entity without ties comes out of the refit near-uniform.

**(b) Compressed tie counts (new, RL-569).** The fit reproduces each entity's total tie *weight*. The real per-tie weights
fall with the entity's tie count (Table 2), because of:
- per-fold partial row normalisation for child×article and child×parent;
- full row normalisation for the affiliation relations;
- the builder's weights for author×article and article×article.

The world turns weight totals into tie *counts*. So entities with few real ties get more world ties, and entities with
many get fewer (Table 1). Articles with 6–20 real ties get 2.4 times as many ties in the world. These articles are where
RL-568 found the largest gap: two world refits agree on 0.97–0.98 of their profile, two real fits on only 0.70–0.72.

**Table 1.** World 1 of each approach, regenerated with `make_world` (deterministic; no fit). Script:
`fullscale_pipeline/m1/fit/world_degree_drift_rl569.py` → `fit/results/stage2/world_degree_drift_rl569.json`.
- *Real tie count*: the entity's tie count over all relations in the real data (the band it falls into).
- *n*: entities in that band.
- *World / real*: the entity's world tie count divided by its real tie count; median [10th, 90th percentile] over the
  band's entities. 1.00 = kept.
- *No world tie*: share of the band's entities with no tie in the world.

| Approach, entities | Real tie count | n | World / real | No world tie |
|---|---|---|---|---|
| Article×article, articles | 3–5 | 26 | 4.20 [2.90, 8.80] | 0.00 |
| | 6–20 | 760 | 2.40 [1.65, 3.75] | 0.00 |
| | 21+ | 1,350 | 1.15 [0.75, 1.90] | 0.00 |
| Author-facet, articles | 6–20 | 754 | 2.40 [1.80, 3.31] | 0.00 |
| | 21+ | 1,374 | 1.18 [0.77, 1.80] | 0.00 |
| Author-facet, authors | 1 | 561 | 1.00 [0.00, 2.00] | 0.44 |
| | 3–5 | 2,444 | 0.75 [0.33, 1.67] | 0.06 |
| | 6–20 | 142 | 0.50 [0.17, 1.14] | 0.01 |
| Both, parents | 2 | 1,260 | 1.50 [0.50, 2.50] | 0.05–0.07 |
| | 21+ | 364 | 0.62–0.65 [0.42, 0.88] | 0.00 |
| Both, children | 6–20 | 4,162 | 1.00 [0.55, 1.58] | 0.00 |
| | 21+ | 1,445 | 0.81 [0.59, 1.11] | 0.00 |
| Article×article, organisations | 1 | 1,484 | 1.00 [0.00, 3.00] | 0.43 |
| Both, journals | 1 | 215 | 1.00 [0.00, 3.00] | 0.34–0.39 |

**Table 2.** Real data, hold-out group 0. *Correlation*: Pearson correlation, over a relation's entities on one side,
between log(tie count in the relation) and log(mean weight per tie). A strongly negative value marks the damped side.

| Relation | Row side | Column side |
|---|---|---|
| child×article (rows articles) | −0.99 | −0.09 |
| parent×child (rows parents) | −0.91 | −0.26 |
| author×affiliation (rows authors) | −0.92 | +0.07 |
| article×affiliation (rows articles) | −0.87 | +0.18 |
| author×article (rows authors) | +0.02 | −1.00 |
| article×article (symmetric) | −0.79 | −0.79 |
| article×journal (rows: one tie each) | n/a | +0.15 |

Effect size and yardstick for Table 1: the ratios are per entity in one world. The yardstick is the Poisson spread of an
entity's own tie count. Under the current design the expected world tie count would equal the real one. Instead the
medians move by a factor of 2.4 (articles 6–20) and 0.62 (parents 21+), far outside the band-wide 10–90 % ranges, which
include that Poisson spread.

## 2. What a degree-preserving world is

Start from the current world:
- Each cell's count is $N_{ij} \sim \text{Poisson}(\lambda_{ij})$, independently.
- The tie indicator is $B_{ij} = 1$ if $N_{ij} \ge 1$, otherwise 0.
- So $B_{ij}$ is 1 with probability $1 - e^{-\lambda_{ij}}$.

A degree-preserving world keeps the same model, but only those draws are allowed in which every row entity and every
column entity has exactly its real tie count in that relation. Conditioning on these counts gives

$$
P(B \mid \text{all row and column tie counts}) \;\propto\; \prod_{(i,j):\,B_{ij}=1} w_{ij},
\qquad w_{ij} = e^{\lambda_{ij}} - 1 .
$$

Why:

$$
P(B) = \prod_{B_{ij}=1}\bigl(1-e^{-\lambda_{ij}}\bigr)\prod_{B_{ij}=0} e^{-\lambda_{ij}}
= \Bigl(\prod_{\text{all } ij} e^{-\lambda_{ij}}\Bigr)\prod_{B_{ij}=1}\bigl(e^{\lambda_{ij}}-1\bigr).
$$

The first factor is the same for every B, so it drops out when we condition. For small $\lambda$,
$w_{ij} \approx \lambda_{ij}$: the chance of a tie arrangement is proportional to the product of the truth's expected
values over its ties.

**Worked example.** Two rows and two columns. Every row and every column has one tie. Weights:

$$
w = \begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}.
$$

Only two arrangements are allowed:
- $\{(1,1),(2,2)\}$ with weight $3 \times 3 = 9$;
- $\{(1,2),(2,1)\}$ with weight $1 \times 1 = 1$.

So the world takes the first, "within-community" arrangement with probability 9 / 10 = 0.9. The tie counts are fixed;
the truth still decides who ties with whom.

So the only change from W0 is that each relation's tie counts are held at their real values on both sides. Everything
else comes from the same truth model.

## 3. Sampler: a Metropolis swap chain

### 3.0 What a chain is and why it is needed (added 2026-12-11, RL-571; owner: "you can document point 1 on the method for generating the planted worlds")

**The problem.** A degree-preserving world is one arrangement B of a relation's ties in which every entity keeps its
real tie count. The arrangement's probability under the truth model is

$$
P(B) \propto \prod_{(i,j)\in B} w_{ij}, \qquad w_{ij} = e^{\lambda_{ij}} - 1 .
$$

To draw B exactly, one would list every allowed arrangement and pick one in proportion to P(B). For parent×child
(231,223 ties) the number of arrangements is astronomically large, so this is impossible.

**Chain.** A sequence of arrangements $B_0, B_1, B_2, \dots$ in which each one is made from the one before it by a small
random change. Each arrangement depends only on the one before it, as each link of a chain is joined only to the
previous link. In the literature this is a **Markov chain**; drawing samples with one is **Markov chain Monte Carlo
(MCMC)**.

One **step** of our chain is a **swap**:
1. Pick two ties at random, $(a, b)$ and $(c, d)$.
2. Propose the swapped arrangement: $(a, d)$ and $(c, b)$ instead. No entity's tie count changes.
3. Accept the proposal with probability

$$
\min\Bigl(1,\ \frac{w_{ad}\,w_{cb}}{w_{ab}\,w_{cd}}\Bigr).
$$

   Otherwise keep the old arrangement. A rejected step still counts as a step.

This acceptance rule is the **Metropolis rule**: Metropolis, Rosenbluth, Rosenbluth, Teller & Teller (1953),
*Journal of Chemical Physics* 21: 1087; generalised to non-symmetric proposals by Hastings (1970), *Biometrika* 57:
97–109. Both references were checked by web search.

With this rule, the chain spends time in each arrangement in proportion to P(B). That long-run share is the chain's
**stationary distribution**. So after enough steps, the arrangement the chain is in is a draw from P(B).

**Worked example.** Two rows and two columns, each with one tie, and weights

$$
w = \begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}.
$$

Two arrangements are allowed:
- A = {(1,1), (2,2)}, weight 3 × 3 = 9;
- B = {(1,2), (2,1)}, weight 1 × 1 = 1.

From A, the swap to B is accepted with probability 1/9. From B, the swap to A has ratio 9 and is always accepted. In the
long run the flow from A to B equals the flow from B to A:

$$
\pi_A \cdot \tfrac{1}{9} = \pi_B \cdot 1 \;\Rightarrow\; \pi_A = 9\,\pi_B \;\Rightarrow\; \pi_A = 0.9,\ \pi_B = 0.1,
$$

which equals 9 / (9 + 1) and 1 / (9 + 1). Check C1 (§6) confirms this on three larger cases.

**Terms used below.**
- **Sweep**: as many steps as the relation has ties.
- **Burn-in**: the steps run before the arrangement is taken as the world. They are needed because the chain starts from
  the real ties; until it has moved away from that start, the world would still resemble the real data.
- **Mixing**: how fast the chain forgets its start. Check C3 runs two chains from different starts. Once both show the
  same retained real-tie share and the same within-community tie share, the chain has mixed.

**State.** A tie set with the right tie counts. The chain starts from the real tie set, which has them by definition.

**Move (bipartite relations).**
1. Pick two ties $(a,b)$ and $(c,d)$ uniformly at random.
2. Propose $(a,d)$ and $(c,b)$ instead. This keeps all four entities' tie counts.
3. Reject the move if $a = c$, if $b = d$, or if a proposed tie already exists.
4. Otherwise accept it with probability

$$
\min\Bigl(1,\; \frac{w_{ad}\, w_{cb}}{w_{ab}\, w_{cd}}\Bigr).
$$

The proposal is symmetric: the reverse move is proposed with the same probability. With the Metropolis acceptance, the
distribution of §2 is therefore stationary.

**Connectivity.** For 0/1 matrices with fixed row and column sums, such swaps ("interchanges") connect all matrices with
those sums. This is Ryser's interchange theorem: Ryser, H. J. (1957), "Combinatorial properties of matrices of zeros and
ones", *Canadian Journal of Mathematics* 9: 371–377. The bibliographic details are verified. The theorem's wording comes
from the standard secondary literature; I did not open the paper itself.

**article×article** (undirected, no self-ties):
- Double-edge swaps: $\{a,b\},\{c,d\} \to \{a,d\},\{c,b\}$ or $\{a,c\},\{b,d\}$, each proposed with probability ½.
- Self-ties and existing ties are rejected.
- Weight: $\lambda_{ij} = s(\hat x_{ij} + \hat x_{ji})$, as in W0's unordered pairs.
- Connectivity: that such swaps connect all simple graphs with a given degree sequence is, as far as I know, a classical
  result. I have not checked a primary source, so it is not cited here. Check C1 (§6) tests it numerically.

**article×journal:**
- Each observed article already has exactly one journal, so the article side is exact in W0.
- The swap exchanges the journals of two articles.
- Each article's own normaliser cancels in the acceptance ratio, so $w_{ij} = \hat x_{ij}$.

**Rows outside the data** (missing rows) have tie count 0 and are never touched.

**Length.**
- Burn-in: 50 sweeps by default, where one sweep is as many proposals as the relation has ties. The default is raised if
  check C3 asks for it.
- Largest relation: parent×child, 231,223 ties, so about 11.6 million proposals.
- One Python process should need minutes per world; this is to be timed.
- Generation runs inside each fit job, as W0 does.

## 4. Tie values: two variants

| Arm | Tie locations | Tie values | What it isolates |
|---|---|---|---|
| W0 (current) | Poisson redraw | Poisson counts | — |
| W1 | swap chain (§3) | zero-truncated Poisson($\lambda_{ij}$) count: exactly W0's value distribution given that the cell is tied | the effect of fixing tie counts only |
| W2 | swap chain (§3) | the real tie's value, carried with the damped-side entity in each swap | W1 plus the real value structure (Table 2) |

**Carrying values in W2.** The tie value moves with the damped-side entity:
- with the row entity in child×article, parent×child, author×affiliation and article×affiliation;
- with the article (column) in author×article;
- with the first endpoint of each swapped pair in article×article. This is an approximation: an article's own values are
  not exactly kept.
- article×journal values stay 1.

Each damped-side entity therefore keeps exactly its real values in the four row-damped relations and in author×article.
Hold-out ties are then drawn by the trial's rules, and visible values are Frobenius-normalised, as in W0.

**Known approximations in W2:**
- The real values are the group-0 fold weights, which depend on the real visible ties. The world's hold-out draw differs,
  so the row normalisation is slightly off.
- A tie's column-side factor (the child's idf in child×article) moves with the row entity. Table 2 shows the column-side
  correlations are weak (−0.26 to +0.18).

The alternative is to recompute values with the real weighting rule from world counts. It is not proposed first, because
author×article and article×article take builder weights whose raw inputs (author lists) have no world counterpart.

## 5. Truth

The truth stays the source fit's memberships, as in W0. Under W1 and W2, $\hat x$ is no longer the expected value of a
cell, because of the conditioning and, in W2, the carried values. So:
- comparisons with the truth use memberships (shares p), which do not depend on scale;
- comparisons that depend on scale (truth cores on the data scale) are approximate and flagged as such.

## 6. Checks before any fit (no fits; on incline; minutes to about an hour)

- **C1, exactness on small cases.**
  - Cases: a 3×4 bipartite matrix with given row and column sums, and a 6-node undirected graph with a given degree
    sequence, both with random weights.
  - Enumerate every allowed arrangement and compute the exact probabilities of §2.
  - Run the chain and compare its frequencies with the exact ones by total variation distance.
  - Yardstick: the total variation distance between two independent exact samples of the same size.
- **C2, tie counts.** Every entity's tie count in every relation equals the real one, in both approaches and all worlds
  (assertion).
- **C3, mixing.** Two chains per relation:
  - chain A starts from the real ties;
  - chain B starts from a tie set randomised with all weights equal to 1.

  Each sweep, record (i) the share of world ties that are also real ties, and (ii) the within-dimension tie share
  (proposed measure 3). Burn-in is long enough when the two chains agree within their own sweep-to-sweep fluctuation.
- **C4, comparison with W0 on the same world seeds.**
  - Table 1 again: it should read 1.00 with no zeros by construction.
  - Within-dimension tie share in W0, W1, W2 and in the real data, all under the same source memberships.
  - If W1 or W2 shows much less within-dimension structure than W0, fixing tie counts weakens the community signal. That
    would be a property to report, not a fault.

## 7. Fits (separate approval; the owner submits on CSF)

**Arms.**
- W1 and W2, no-link worlds 1–10 of each approach.
- Two seeds per world: the original seed and seed + 100, as in RL-567.
- 2 arms × 2 approaches × 10 worlds × 2 seeds = **80 fits**.
- RL-568's fits took 497–808 s each, so 80 fits need roughly 15 CPU-hours. The cost is the fits, not the generation.
- Cheaper option: W2 only, 40 fits. I recommend both. W1 against W2 separates the tie-count effect from the value effect,
  and W0 already exists for the same worlds.

**Measurements (existing, approved measures):**
- Agreement between the two seeds of one world: overlap Σ min(p, q), JS distance, concentration Σp², chance level by
  facet and tie band. Compared with W0 (RL-568) and with two real seeds (RL-566).
- Source–refit overlap by band.
- Seesaw score $s_w$ of each of the 84 / 60 comparisons in each world.

**Effect size and yardstick.**
- Differences are paired by world seed: the same truth in W0, W1 and W2.
- Per band: the difference in median overlap. Yardsticks: the world-to-world range in W0, and the real seed-to-seed range.
- Seesaw: the paired per-comparison difference $s_w(\text{W2}) - s_w(\text{W0})$. Yardstick: the spread of $s_w$ across
  W0 worlds (median 0.021, RL-564).

## 8. Predictions (to be checked; not results)

1. **Low-tie entities.** None is left without ties. One-tie authors' source–refit overlap should rise from 0.64 towards
   the 0.89 of W0 authors that kept one world tie (RL-568 Table 2).
2. **Articles with 6–20 ties.** In W1 and W2 they carry their real tie count, 2.4 times fewer than in W0, so agreement
   between the two seeds should fall.
   - If it falls near the real seeds' 0.70–0.72, compressed tie counts explain much of the "easier worlds" gap.
   - If it stays near 0.97, the gap lies elsewhere. A candidate, not tested: the truth is exactly a K-4 model and the
     real data are not (misspecification).
3. **Seesaw reference.** Direction unknown.

## 9. What would follow (each a separate decision)

- **If W2 closes much of the gap:**
  - rebuild the no-link reference with W2: 50 worlds × 2 approaches = 100 fits;
  - re-run planted-link power and bridge detection in W2 worlds.

  The 84 / 60 seesaw p-values would then rest on the W2 reference. This bears on review points 2.3 and 2.6.
- **If not:** a misspecification arm, with the truth taken from a real fit at a larger K and refitted at K-4. This is a
  proposal only.

## 10. Limits

- **Conditional reference.** Fixing tie counts treats them as given: the reference is conditional on the observed tie
  counts, as Fisher's exact test conditions on the table margins. The real tie counts are one draw, and that variation is
  not in the reference.
- **Shared with the real data.** W2 worlds share their tie counts and per-entity value sets with the real data. This is
  information about how much each entity is observed, not about communities, but it is more real-data information than
  W0 uses. The memberships already come from a fit to these data.
- **Under-mixing.** An under-mixed chain would keep more real ties than chance. Check C3 measures this.

## 11. Implementation plan (after approval)

- `fit/degree_worlds.py`: swap chains (bipartite, undirected, journal) and value carrying.
- `make_world`: new spec keys `"degrees": "real"` and `"values": "count" | "real"`. When they are absent, the worlds are
  unchanged and the old jobs reproduce.
- `fit/degree_worlds_checks.py`: checks C1–C4, output to `fit/results/degree_worlds/`.
- `fit/degree_worlds_jobs.py`: stage `degree_worlds`, plus a SLURM script.
- Measurements: `world_second_refit_readings.py` with a stage argument, plus the seesaw score per world.

## Proposed concepts (need owner approval before use)

1. **World / real tie-count ratio** of an entity: its tie count in the world divided by its real tie count (Table 1;
   already used here to describe W0).
2. **Retained real-tie share**: the share of a world's ties that are also ties in the real data. A diagnostic of the
   generator (check C3).
3. **Within-dimension tie share** of a relation under memberships p (rows) and q (columns):

$$
\frac{1}{|T|}\sum_{(i,j)\in T}\;\sum_{k} p_{ik}\, q_{jk},
$$

   where T is the tie set. This is the soft co-membership of a tie's two ends, averaged over ties (checks C3 and C4).

## Update 2026-12-11 (RL-570) — implemented; checks C1–C4 run; concepts approved

Owner: "yes, implement and run checks C1–C4"; concepts 1 and 2 approved; concept 3 approved under the owner's name
**within-community tie share** (GLOSSARY terms 28–30). Code: `fit/degree_worlds.py`; `make_world` spec keys `"degrees":
"real"`, `"values": "real" | "count"`, `"sweeps"` (absent: W0, verified identical to the committed version on world 2 of
both approaches). Checks: `fit/degree_worlds_checks.py` → `fit/results/degree_worlds/checks_{c1,c2_c4,c3}.json`,
`checks_summary.log`. Results in RUN_LOG RL-570. In short: C1–C3 pass; C4 shows W0 carries more within-community
structure than the real data, W2 less excess. Open: article×article values in W2 (§4 approximation) do not keep each
article's value total (median world / real 0.60, 10–90 % 0.07–2.37); options in RL-570.

## Update 2026-12-11 (RL-577–RL-579) — staged yardstick; jobs built

- Owner approved the staged plan (RL-578): stage 1 = the 80 fits of §7, to choose between W1 and W2; stage 2 = 50 worlds of
  the chosen type × 10 fits each (the trial's ten hold-out groups drawn inside each world, one start per group), compared
  with 10 real fits fixed in advance (the lowest seed of each hold-out group), so real and world statistics use the same
  recipe (RL-577).
- Built (RL-579): world keys `holdout_group` and `aa_values` in `fit/planted_offdiag.py` / `fit/degree_worlds.py`
  (defaults unchanged, checked bit-identical), job builder `fit/degree_worlds_jobs.py`, `fit/slurm/degree_worlds_s1.sh`.
- Article×article values in W2 (open since RL-570): option (b) "rank" brings the per-article value total world / real from
  median 0.61 [q10 0.07, q90 2.40] (carry) to 0.95 [0.27, 2.15]; the owner chooses before the stage-1 job file is written.


## Naming (2026-12-12, RL-596; owner: "A, apply it")

The two steps of the staged yardstick are named **seesaw no-link yardstick, step 1: choice of world type** (the 80-fit
job, "stage 1" above and in records up to RL-595; result W2, RL-583/584) and **seesaw no-link yardstick, step 2:
existence test** ("stage 2" above; W2 × both approaches × 50 worlds × M = 50 fits, 5,000 fits in two parts, RL-586).
Short forms in running text: "the seesaw yardstick's world-type step / existence-test step". File and stage names of the
jobs (`degree_worlds_s1`, `degree_worlds_s2`) are unchanged. They are unrelated to the M1 pipeline stages 0–4.

## Reshuffled byline worlds (W3) for the seesaw no-link yardstick — design questions W3-1 … W3-7 (DRAFT 2026-12-12, RL-602; renamed from D1–D7, RL-605)

Why: W2 reshuffles each social matrix separately, which destroys article×article clustering (approach 2, RL-597:
transitivity 0.045 vs 0.768) and the overlap between co-authorship and shared organisations (approach 1, RL-601: 0.004
vs 0.437 of co-author pairs). Owner 2026-12-12: hold the existence analysis of both approaches; draft the design questions.

Idea: all real social matrices come from one byline table (one row = one person on one article, with the organisations
named for that person there; 11,131 bylines, 10,052 persons, 2,136 articles, 2,511 organisations): P1 author×article,
P2 author×affiliation, P3 article×affiliation, P5 article×article (chunk12v3.build_social). A W3 world reshuffles the
byline table and rebuilds P1–P5 with the same formulas; semantic matrices and journals as in W2.

- W3-1 unit: byline world (recommended) vs per-matrix reshuffling plus cross-matrix constraints.
- W3-2 moves: (1) person exchange between two slots (slot = article position + its organisation set): keeps every person's
  byline count, team sizes, articles' organisation composition, and same-slot co-author/organisation overlap;
  (2) organisation-block exchange: all slots of organisation X on article A ↔ all slots of organisation Y on article B,
  equal block sizes: keeps every organisation's article and person counts, changes article×affiliation. Recommended:
  both (move 1 alone freezes article×affiliation at its real ties, keeping any real links there).
- W3-3 acceptance weights: approach 1 — truth (approach-1 fit) weights of the changed author×article and author×affiliation
  ties; approach 2 — truth (approach-2 fit) weights of the changed article×affiliation ties and of the article×article
  ties a move creates or removes (persons carry no loadings; recommended), vs person loadings derived from their articles.
- W3-4 repeat co-authorship (2.9 % of co-author pairs, lost by move 1): check only (recommended first) vs a calibrated
  reward term (ERGM-style, Hunter, Goodreau & Handcock 2008) vs moving co-author pairs together.
- W3-5 person set: all 10,052 persons of the real byline table (recommended; the 9,259 single-article persons set team
  sizes in P1 and P5's denominator; 582 without an organisation move with empty slots) vs only the 793 multi-article persons.
- W3-6 checks before fits: exact tie counts; RL-597/601 structure measures within 0.05 of real (repeat co-authorship
  reported); retained real-tie shares; chain convergence (traces, two starts); value distributions vs real (PNG).
- W3-7 pilot: 40 fits (2 approaches × 10 worlds × 2 starts) read on the step-1 criteria (RL-583) before the full
  2 × 2,500-fit job.

Status 2026-12-12 (RL-603–605): owner's preliminary approvals W3-1 a, W3-2 person exchange, W3-3 a, W3-4 start with a, W3-5 a, W3-6 and W3-7 approved; final pending the organisation-block question (recommended: both moves in both approaches, block exchange limited to equal-size blocks on articles in the same team-size band; new measures H1–H3 proposed (named J1–J3 in the reply of RL-603; renamed to avoid the journal arms J1–J5)). Name decided (owner): "reshuffled byline world". Paused until pipeline stage 3 is submitted (RL-604).
