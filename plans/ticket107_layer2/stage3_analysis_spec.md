# Stage 3 — analysis specification (PROPOSAL, 2026-12-04; ticket 107)

**Revision 2026-12-04 (3): owner decisions on O1–O9 recorded in §8.** **Revision 2026-12-04 (2):** text check deferred (owner); O4, O8, O9 revised; one-sided bounds stated as $\bar\Delta - 1.833\,\mathrm{SE}$; M3 on the coverage rule; M2 article set per comparison (RL-410).

**Status.** A proposal for the owner (owner 2026-12-04: "please prepare the analysis specification"). Nothing here is
decided unless it is marked DECIDED with its source. It restates the stage-3 pre-registrations in the measures decided
since they were written:
- 3a: L2.5 Part 4 (2026-11-02);
- 3b: the A1 criteria (2026-11-02);
- 3c: L2.4 (2026-11-02);
- 3d: RL-403, RL-404, RL-436 and RL-438.

The measures decided since are:
- held-out existence as AP within tie-count classes (2026-11-13);
- δ = 10 % of the reference arm's gain (RL-389);
- the membership permutation test with a 5 % minimum (RL-394/395);
- the paired-seed rule (RL-440);
- deviance explained as the captured share under KL (RL-396).

The open decisions are collected in §8 (Table 6), each with a recommendation.

## 0. Setting

- **K 4** for both approaches (K₁ = K₂ = 4, RL-482). The journal setting is J* = binary journals in both approaches
  (stage 1, RL-444); the D1 re-check at K 4 is running (RL-489). r*(4) = 0.3 in both approaches. All arms of an approach
  share one absolute λ_child: 702.80 for approach 1 and 646.13 for approach 2 (RL-490).
- **Design.** 10 hold-out groups × 5 seeds per arm. Fits in the same group hide the same cells in every arm. The hidden
  child×article and child×parent cells are also the same in both approaches (L2.5 Part 2; checked in the stage-2
  preview).
- **What K₁ = K₂ and J*₁ = J*₂ remove.** The pre-registration's cross-fits (each approach also fitted at the other's K
  and at the other's J*; D1 §5) are not needed, and every comparison is read at one K.
- **K 6**, the reserve resolution (RL-482), gets the same analysis and is reported beside. The stage-3 verdicts are the
  ones at K 4.

**Table 1 — Fits entering stage 3 at K 4.** *Comparison*: the pre-registered comparison. *Arm*: the arm's name in the job
list. Notation used throughout:
- A0 = equal semantic weights;
- W1 = the decided relation weights 0.5 / n_domain;
- J2 = binary journals; J1 = no journal matrix.

*Folder*: the stage folder on RDS. *Fits*: 10 groups × 5 seeds per approach.

| Comparison | Arm | What differs from the main setting (J2, W1, A0, with article×article) | Approaches | Folder | Fits |
|---|---|---|---|---|---|
| reference for all | J2 | — | 1, 2 | stage2_K4 (r 0.3) | 100, reused |
| 3b | J2_A1 | semantic half split 0.7 / 0.3 (child×parent 0.35, child×article 0.15) | 1, 2 | stage3 | 100 |
| 3c | J2_N | approach 2 without article×article (other matrices 1/4 each) | 2 | stage3 | 50 |
| 3d | J2_s065 | semantic share of the KL pull 0.65 (mass weights) | 1, 2 | stage3 | 100 |
| 3d | J1_s065 | as J2_s065, without the journal matrix | 1, 2 | stage3 | 100 |
| reference for 3d | J1 | no journal matrix, W1 | 1, 2 | stage2_recheck (D1 re-check) | 100, reused |

At K 6 the same arms are in `stage3_K6`, plus J1 (100 fits). The J2 reference is the stage-2 K-6 fits at r 0.3.

## 1. Common conventions (C1–C10)

**C1 — Unit and noise.**
- Every measure is first averaged over the converged seeds of one hold-out group g = 1, …, G, with G = 10.
- Differences between arms are formed within the group, so they are paired by hold-out draw.
- The noise of a mean difference is its standard error (SE) over the 10 groups, with 9 degrees of freedom.
- The seed SD is reported beside it as a second yardstick.
- Non-converged fits are left out and counted.

**C2 — Held-out existence score** (decided 2026-11-13 and 2026-11-24; D1 §8). For one fit:

$$S = \frac{1}{2}\left(\mathrm{AP}_{\mathrm{ca}} + \mathrm{AP}_{\mathrm{cp}}\right)$$

- $S$ is the fit's semantic-equal held-out existence score.
- $\mathrm{AP}_{\mathrm{ca}}$ and $\mathrm{AP}_{\mathrm{cp}}$ are the average precision within tie-count classes on the
  fit's hidden cells of child×article and child×parent (GLOSSARY E11).

Only the two semantic matrices enter, with equal weights. So the arms' training weights do not enter the score, and A1
and N are scored on the same yardstick as the main setting. The gain over the degree-only reference is:

$$G = S - S^{0}$$

- $S^{0}$ is the same score computed for the degree-only reference (tie weights), on the same hidden cells.

The semantic-equal held-out value (partial Spearman) is classified the same way but only reported.

**C3 — Difference and interval.**

$$\Delta_g = \bar S_g(\mathrm{arm}) - \bar S_g(\mathrm{ref})$$

$$\bar\Delta = \frac{1}{G}\sum_{g=1}^{G}\Delta_g$$

$$\mathrm{SE} = \frac{\mathrm{sd}_g(\Delta_g)}{\sqrt{G}}$$

- $\bar S_g(\cdot)$ is the mean of $S$ over the converged seeds of that arm in group $g$.
- "ref" is the comparison's reference arm.
- $\mathrm{sd}_g$ is the standard deviation of the ten $\Delta_g$.
- The 95 % interval is $\bar\Delta \pm 2.262\,\mathrm{SE}$ (t quantile, 9 degrees of freedom).

**C4 — Classes** (the L2.4 definitions as used for D1-M1, D1 §4.1 and §8), with a margin δ (C5). Each comparison
names the classes after its own question.

| Class | Condition |
|---|---|
| "arm better" | the 95 % interval lies above 0 and $\bar\Delta \ge +\delta$ |
| "arm worse" | the 95 % interval lies below 0 and $\bar\Delta \le -\delta$ |
| "equivalent" | two one-sided tests at 5 % (Schuirmann 1987; Lakens 2017): $\bar\Delta \pm 1.833\,\mathrm{SE}$ lies within $(-\delta, +\delta)$ |
| "inconclusive" | anything else |

**C5 — Margin δ** = 10 % of the reference arm's mean semantic gain $\bar G(\mathrm{ref})$ over groups, fixed before
the results are read (RL-389). Reported beside: the classes at 5 % and 20 %, and the hold-out half-split margin (D1 §8).
3a has no reference arm (O1).

**C6 — Membership change** (D1-M2 as restated, RL-394/395, with the paired-seed rule, RL-440).
- **Agreement.** Track A (1 − Jensen–Shannon distance, chance-adjusted), computed on the weighted memberships of covered
  articles after the communities of the two fits are matched by Hungarian assignment over the facets both fits have
  (the journal facet is excluded from the matching, RL-410 (b)).
- **Article set: per comparison (DECIDED, RL-410 (a)).** The articles covered (coverage ≥ 0.5, RL-345) on average over
  the 10 fits of the two arms in that group (5 seeds each).
- **Within- and cross-arm agreement.** For each group, $\bar W_g$ is the mean agreement over pairs of fits of the same
  arm, and $\bar C_g$ over pairs with one fit from each arm. Only pairs with different seeds enter both means.
- **Drop:**

$$D = \frac{\bar W - \bar C}{\bar W}$$

- $\bar W$ and $\bar C$ are $\bar W_g$ and $\bar C_g$ averaged over the 10 groups.
- **"Memberships changed"** requires both:
  - a permutation test: arm labels are swapped within seed pairs inside each group, 9,999 shuffles (RL-397), and
    $\bar C - \bar W$ lies below the null's 5th percentile;
  - $D \ge 5\,\%$ (the verdict at 10 % is reported).
- Track A on articles decides. Reported beside: Track B (mass-weighted cosine), the co-membership agreement and the
  other facets.

**C7 — Communities shaped by one group** (journal-shaped as D1-M4; team-shaped in 3c).
- **Community test:** 999 label shuffles; flagged if $p_k < 0.05$ and the community's largest share $\ge 0.25$.
- **Arm comparison:** $\bar\Delta$ = extra flagged communities per fit, the arm minus the reference, mean over groups.
  It is tested one-sided by a within-group permutation test (9,999 shuffles), and the arm "has more" only if
  $p < 0.05$ **and** $\bar\Delta \ge 0.2$ (RL-397/399).
- **Mass measure** reported: the share of article membership in flagged communities, the arm minus the reference.

**C8 — Effect sizes.** Every difference is reported three ways:
- as an absolute value;
- as a percentage of the reference's value or gain;
- in SE units.

The seed SD is reported beside it.

**C9 — Multiplicity (O7).**
- Each comparison is its own pre-registered decision with its own action, so 3a–3d get no correction across one
  another, and the intervals are uncorrected 95 %.
- Where one decision needs several criteria together (the A1 criteria; "journal problem" = more journal-shaped
  communities and memberships changed), they are combined as all-must-hold (intersection–union), which needs no
  correction.

**C10 — Stability gate.** Each arm's stability gate (Track A/B against chance, from the aggregation) is reported.
- 3a: an approach that fails the gate is not ranked (L2.5 Part 4). Both approaches passed at K 4 in stage 2 (RL-464).
- 3b–3d: an arm that fails is flagged, and its measured values are kept.

## 2. 3a — approach 1 vs approach 2 (L2.5 Part 4)

**Question.** Is it better to represent the social side through an author facet (approach 1: author×article,
author×affiliation) or directly between articles (approach 2: article×affiliation, article×article)? Both are fitted at
J2, W1 and A0. Stage-2 fits only.

**M1 — semantic held-out prediction.** $\Delta_g = \bar S_g(\text{approach 2}) - \bar S_g(\text{approach 1})$, so a
positive value means approach 2 predicts hidden semantic ties better.
- The sign is restated: the 2026-11-02 text was written for squared error, where lower is better.
- Classes: approach 2 better / approach 1 better / equivalent / inconclusive (C4), with δ as chosen in O1.
- Each approach's own affiliation relation (AP gain over its reference) is reported per approach. It is not compared
  across approaches, because the relations differ.

**M2 — membership agreement between the approaches.**
- C6, with "arm" read as approach.
- Communities are matched over the facets both approaches have except journals (C6): parent and child hyperedges,
  articles and organisations. The matching with journals is reported beside it (DECIDED, RL-496).
- Track A on articles decides; the other facets are reported.

**M3 — per-entity fit and coverage** (reported, not classified). For each shared facet:
- **Coverage** (the entity criterion since RL-345; corrected 2026-12-04, the first version of this spec used the
  replaced placed rule): an entity's coverage is its reconstructed ÷ observed tie mass over its fitted cells, weighted
  over its relations. An entity is covered if its coverage averaged over the seeds is ≥ 0.5. Reported: the share of
  covered entities in each approach's own fits, approach 2 − approach 1, mean ± SE over groups. The placed share
  (reconstruction beats the degree-only reference) is reported beside it.
- **Per-entity fit:** the coverage value per entity, by tie-count band, approach 2 − approach 1, mean ± SE over groups.
  The bands (1, 2–3, 4–7, 8+ visible ties) count only ties in the relations both approaches share (child×article and
  article×journal for articles), so an entity falls in the same band in both approaches (O9, revised).

**M4 — authors' memberships** (persons in the author facet with 2+ articles). For person $a$, the membership derived
from approach 2's articles is:

$$\tilde m_a = \frac{\sum_{i \in A(a)} x_{ai}\, m_i}{\sum_{i \in A(a)} x_{ai}}$$

- $A(a)$ is person $a$'s set of articles in author×article.
- $x_{ai}$ is the author×article tie value of person $a$ and article $i$ (it falls with team size, P1).
- $m_i$ is article $i$'s weighted membership vector in an approach-2 fit, after its communities are matched to the
  approach-1 fit's.
- O8 DECIDED: the tie-weighted mean decides; the unweighted mean ($x_{ai} = 1$) is reported beside it.

Agreement is $1 - \mathrm{JS}$ between $\tilde m_a$ and $a$'s fitted membership in approach 1, averaged over persons and
over cross-approach pairs with different seeds. Two yardsticks are reported:
1. within approach 1, a person's fitted membership vs the membership derived from approach 1's own articles. This shows
   how far the author facet departs from its articles at all;
2. a person's fitted membership across approach-1 seed pairs, i.e. seed noise.

Only counts and averages leave RDS (author data rule).

**Text check — DEFERRED (owner 2026-12-04: "I would so far defer text check because I am not convinced how accurate
and robust is the abstract-based check").** The proposal kept here for the record (reader-based checks dropped, RL-461):
- The abstract-similarity level measure: Spearman correlation over article pairs between text similarity and
  co-membership $\sum_k p_{ik}p_{jk}$, per group, approach 2 − approach 1, with SE over groups.
- Primary: whole abstracts, plain. Reported: the focal-text and masked variants.
- It reuses the stage-2 abstract features (RL-465/466).

**Also reported:**
- realised shares and pull shares per matrix in each approach (D1-M3 under KL; Part 1: no correction for the
  difference in pull);
- idea and people coherence (FINDINGS §33).

**Table 2 — 3a interpretation (pre-registered, L2.5 Part 4; the ranking is always the owner's).** *M1*: class of the
semantic held-out comparison. *M2*: whether memberships changed between the approaches (C6).

| M1 | M2 | Interpretation |
|---|---|---|
| equivalent | not changed | representation does not matter; choose by research aim (author memberships vs parsimony) |
| equivalent | changed | report both; text check and M3 inform the owner's choice of which leads |
| one approach better | either | lead with it; the other as robustness |
| inconclusive | either | report both, no ranking |

## 3. 3b — arm A1 vs A0, per approach (criteria of 2026-11-02)

**Question.** Does moving semantic weight from child×article to child×parent (0.15 / 0.35 instead of 0.25 / 0.25)
make the model reproduce child×parent better, without costing child×article, two-domain communities or prediction?
- Why A1 was defined: at K 4, child×article alone can capture about 2.5× more of its tie weight than child×parent can.
  The 0.7 / 0.3 split equalises the pull.
- A1 never replaces A0 automatically.

**Captured share under KL** (decided as D1-M3, RL-396):

$$c_r = 1 - \frac{L_r(\mathrm{fit})}{L_r(\mathrm{ref})}$$

- $c_r$ is the deviance of relation $r$ explained by the fit, relative to the degree-only reference.
- $L_r(\cdot)$ is the generalised KL divergence of relation $r$ over its fitted (visible) cells.
- "fit" is the fitted model; "ref" is the degree-only reference (tie weights).
- $c_r$ is computed in-sample on the training cells.

**Table 3 — A1 criteria.** Every criterion's own verdict is reported, and each failing criterion is flagged (owner 2026-12-04). All criteria must hold (B5 deferred: until a text check exists, the result is "B1–B4 met, text check pending") for "A1 meets the criteria" (C9). *Measure*: the quantity compared.
*Condition*: the condition on A1 − A0, read paired by group (C3). The margin is 10 % of A0's value of the same
measure (O2, O3).

| # | Pre-registered wording | Measure | Condition |
|---|---|---|---|
| B1 | A1 raises child×parent's captured share beyond seed variation | $c_{\mathrm{cp}}$ | read both ways (O3, DECIDED): (a) 95 % interval > 0 and mean difference ≥ 10 % of A0's $c_{\mathrm{cp}}$; (b) 95 % interval > 0. If they disagree (a reliable rise below 10 %), B1 is flagged to the owner |
| B2 | child×article's captured share stays within seed variation | $c_{\mathrm{ca}}$ | one-sided test at 5 %: $\bar\Delta - 1.833\,\mathrm{SE} > -$10 % of A0's $c_{\mathrm{ca}}$ (non-inferiority, O2) |
| B3 | share of communities drawing on both domains stays within seed variation | number of communities per fit with presence ≥ 0.5 in both domains (GLOSSARY "presence") | not "fewer than A0" under C7: fewer means permutation p < 0.05 **and** $\bar\Delta \le -0.2$ per fit (O4, revised 2026-12-04) |
| B4 | held-out prediction stays within seed variation | $S$ (C2) | one-sided test at 5 %: $\bar\Delta - 1.833\,\mathrm{SE} > -\delta$, δ = 10 % of A0's gain (O2) |
| B5 | the text check favours A1 | DEFERRED with the text check (owner 2026-12-04) | — |

**Context for B3.** In the 100 stage-2 J2 fits at K 4, all four communities have presence ≥ 0.5 in both domains in
every fit (share 1.000). So B3 can only register a loss. The continuous measure, the mean over communities of
min(semantic presence, social presence), is reported beside it: 0.909 (seed SD 0.010) in approach 1 and 0.825 (0.019)
in approach 2.

**Also reported:**
- membership change (C6);
- realised shares;
- idea and people coherence;
- $c_r$ of every relation.

## 4. 3c — approach 2 with (W) and without (N) article×article (L2.4)

**Question.** Does the sparse matrix of co-authorship links between articles add information, or does it make
communities that are co-author teams?

**M1.** $\Delta_g = \bar S_g(W) - \bar S_g(N)$, so a positive value means article×article helps predict hidden semantic
ties.
- δ = 10 % of N's gain (N is the reference, as J1 is in D1).
- Classes: adds information / misleads / redundant / inconclusive.
- article×affiliation's AP gain over its reference is reported separately. Its training weight is 1/6 in W and 1/4 in
  N. If N is worse there despite the higher weight, that is strong evidence that article×article helps (L2.4).

**M2.** C6, between W and N.

**M3 — team-shaped communities.**
- **Co-author groups** are the connected components of the trial build's article×article: 739 tied articles in 207
  groups; the largest has 159 articles, and 143 groups have 2.
- **Largest-group share.** For community $k$:

$$s_k = \frac{\max_h \sum_{i \in h} m_{ik}}{\sum_i m_{ik}}$$

- $h$ runs over the co-author groups.
- $m_{ik}$ is article $i$'s weighted membership in community $k$.
- The denominator runs over all covered articles. Untied articles count in the total but in no group.
- **Null:** group labels are shuffled among the 739 tied articles with group sizes kept, 999 shuffles (DECIDED
  2026-11-05).
- **Team-shaped** if $p_k < 0.05$ and $s_k \ge 0.25$. It is measured in both arms; N is the reference.
- **W has more** under C7, with the 0.2 minimum carried over from D1-M4 (O6).

**Also reported:** $c_r$ of article×article in W. In approach 2, article×article's $c_r$ was negative at K 5 (FINDINGS
§35).

**Table 4 — 3c actions (pre-registered, L2.4).** *M1*: class. *Team shape*: whether W has more team-shaped communities
than N. M2 qualifies every row: if the memberships did not change, the matrix has little effect whatever its class.

| M1 | Team shape | Action |
|---|---|---|
| adds information | either | keep article×article; team-shaped communities, if any, reported as a finding (checked against N) |
| misleads | either | fallback: article×article becomes a regulariser instead of a fitted relation |
| redundant | no | keep; reported as redundant |
| redundant | yes | the owner decides after the text check; default keep |
| inconclusive | either | default keep; more seeds only on the owner's request |

## 5. 3d — semantic share 0.65 vs W1, at J2 and without journals (RL-403, RL-404, RL-436, RL-438)

**Question.** Are the conclusions robust to the relation weighting?
- Under W1, the semantic side holds 83 % (approach 1) / 90 % (approach 2) of the KL pull; the arm sets 0.65.
- 3d also separates the weighting effect from the journal effect: at 0.65, binary journals formed journal-shaped
  communities in stage 1.
- W1 stays the main weighting (RL-368). Every measured value is reported, never acted on automatically. The flags below go to
  the owner.

**Table 5 — 3d contrasts.** *Contrast*: arm vs reference (same approach unless stated). *Measures*: as in C2–C7; idea
and people coherence as FINDINGS §33 (idea correlation and idea excess; co-author-tie, organisation and journal
excess). *Flags*: what is put to the owner.

| # | Contrast | Measures | Flags |
|---|---|---|---|
| D-a | J2_s065 vs J2 (0.65 vs W1, binary journals) | M1 class (δ = 10 % of W1's gain); C6; journal-shaped Δ̄ (C7); affiliation held-out gain; idea and people coherence | misleads; memberships changed; more journal-shaped |
| D-b | J1_s065 vs J1 (0.65 vs W1, no journals) | as D-a without journal-shaped | misleads; memberships changed |
| D-c | J2_s065 vs J1_s065 (journal effect at 0.65) | D1-M1 class, D1-M4 "more", D1-M2 "changed" → journal problem (D1 rule step 2); set beside the same contrast at W1 (D1 re-check) | journal problem at 0.65 but not at W1 |
| D-d | approach 2 vs approach 1 at J2_s065, and at J1_s065 | 3a's M1 and M2 (matched semantic share) | an M1 class or M2 verdict that differs from 3a's |

RL-403's "one-SE K band" rule does not apply at a single K.

## 6. K 6

The same analysis is run at K 6:
- 3a on the stage-2 K-6 fits;
- 3b–3d on `stage3_K6`, with 3d's reference without journals fitted there (J1).

It is reported beside K 4 to show whether the K-4 verdicts hold at the reserve resolution. It does not change them.

## 7. Implementation and cost

- **Code:** `fit/stage3_analysis.py`. It reuses:
  - from `fit/d1_analysis.py`: the M1 classes, the M2 permutation test with paired seeds, and the D1-M4 community test,
    which the team-shaped test copies with co-author groups in place of journals;
  - the cross-approach pairing of `fit/stage2_approach_preview.py`;
  - presence, the mono flags and $c_r$ from `fit/measures.py` and the D1-M3 code;
  - the level measure of `textcheck/abstract_similarity.py`.
- **Tests:** unit tests on toy inputs before the real run.
- **Outputs:** `fit/results/stage3/stage3_analysis_K4.{json,log}` and `…_K6`, plus numbered tables in Markdown.
- **Cost:** no fits. The analysis is about 1–2 CPU-hours per K (D1 analysis about 30 min at 16 workers; abstract-
  similarity measurement about 20 min).
- **When:** after the stage-3 post-processing. 3d also needs the D1 re-check fits.
- **Written 2026-12-04 (RL-495):** `fit/stage3_analysis.py`, tests `fit/tests/test_stage3_analysis.py`, job
  `fit/slurm/stage3_analysis.sh K`. The choices the code makes beyond this text are listed in the design doc
  (2026-12-04, RL-495). §2 M2 listed journals among the matched facets, but C6 excludes the journal facet. DECIDED
  (owner 2026-12-04: "I approve your reccomended approach for journals", RL-496): 3a M2 decides with C6 (journal
  excluded, as in D-d at J1_s065), and the matching with journals is reported beside it.

## 8. Open decisions

**Table 6 — Open decisions.** *Options*: the choices. *Recommended*: the assistant's recommendation (not a
decision). *Why*: the reason.

| # | Question | Options | Recommended | Why |
|---|---|---|---|---|
| O1 | δ for 3a, which has no reference arm | (a) 10 % of the mean of both approaches' semantic gains; (b) 10 % of approach 1's gain (as the stage-2 preview used); (c) 10 % of the smaller gain | (a) | symmetric: neither approach is the reference |
| O2 | "stays within seed variation" (A1 criteria B2–B4) | (a) non-inferiority: A1 not worse than 10 % of A0; (b) equivalence, two-sided (the literal interpretation) | (a) | the criteria guard against A1 *costing* something; (b) would also reject an A1 that improves held-out prediction or child×article |
| O3 | "raises beyond seed variation" (B1) | (a) interval > 0 and ≥ 10 % of A0's $c_{\mathrm{cp}}$; (b) interval > 0 only | (a) | the same minimum-size convention as every other class (C5) |
| O4 | which measure decides B3, and its minimum | (a) count of communities present (≥ 0.5) in both domains, "fewer than A0" by the C7 count rule (0.2 per fit), continuous measure beside; (b) the same count with 10 % of A0's share (= 0.4 communities per fit at K 4); (c) mean weaker-domain presence | (a) (revised 2026-12-04) | the wording holds; a count of communities is tested like the other counts (C7); (b) would let 4 in 10 fits lose a two-domain community before B3 fails |
| O5 | text check in 3a and B5 | — | **DEFERRED (owner 2026-12-04)** | owner not convinced of the accuracy and robustness of the abstract-based check |
| O6 | minimum for "W has more team-shaped communities" (3c) | (a) Δ̄ ≥ 0.2 per fit, as D1-M4; (b) no minimum | (a) | the same detection-based minimum as the journal-shaped test (RL-399) |
| O7 | multiplicity across 3a–3d | (a) none (each comparison is its own decision); (b) Holm across the M1 comparisons | (a) | different questions with separate actions; within a comparison, criteria are combined as all-must-hold |
| O8 | derived author membership (3a M4) | (a) mean weighted by the person's author×article tie values, unweighted mean reported; (b) the reverse | (a) (revised 2026-12-04) | approach 1 fits a person's membership to the same tie values (they fall with team size, P1), so the weighted mean isolates the representation difference from a weighting difference |
| O9 | (revised 2026-12-04) bands for the per-entity comparison in 3a M3 | (a) visible ties in the relations both approaches share; (b) all of the entity's visible ties | (a) | an article's tie count differs between approaches (author ties vs co-authorship ties), so (b) would put the same article in different bands. The first version of O9 used the placed rule, replaced by the coverage rule (RL-345); the M2 article set is decided per comparison (RL-410) |

**Decisions 2026-12-04 (owner).**
- O1 DECIDED: (a), 10 % of the mean of both approaches' gains ("I approve the proposal").
- O2 DECIDED (owner: "O2 I approve"): non-inferiority decides B2 and B4 (one-sided test at 5 %, margin 10 % of A0's
  value); the equivalence verdict is reported beside each, and a gain beyond δ is shown (B3 follows O4).
- O3 DECIDED: both measures of B1 reported (owner: "Isn't it more simple to have 2 arms one for a and one for b unless one
  option is evidently more justified?"; neither is: (a) follows the convention of every other class, (b) the literal
  "beyond seed variation"). Disagreement (a reliable rise below 10 %) is flagged to the owner.
- O4 DECIDED: the revised proposal (count of two-domain communities, C7 rule) ("I approve your revised proposal"), and
  failures of individual criteria are flagged ("failures of individual criteria should also be flagged").
- O5 DECIDED: text check deferred.
- O6 DECIDED: 0.2 ("I approve, if you envision no better alternatives"). The alternative considered (a minimum derived
  from the K-4 counts' own noise) is a detection limit, not a size judgement; it is reported beside the verdict, as in D1.
- O7 DECIDED: no correction across comparisons ("I approve your reccomendation").
- O8 DECIDED: tie-weighted derived author membership ("a great revised proposal! I approve it").
- O9 DECIDED: bands by the relations both approaches share ("I approve the corrected proposal").
