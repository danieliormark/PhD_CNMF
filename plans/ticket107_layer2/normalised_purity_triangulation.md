# Normalised purity: deciding whether two restarts of a soft-membership model reached the same solution — summary for an independent check (version 1)

Status: **ADOPTED 2026-12-14** (owner: "I approve the seven changes and normalised purity"; RL-629; §9 lists the seven
revisions). Originally a proposal (2026-12-14; owner: "normalised purity - I propose making a file for triangulating this
measure on git"). Written so that a reviewer (human or language model) can check the argument without access to the
project. Please check the reasoning, not only the arithmetic. Records: RUN_LOG RL-625 to RL-627; stage-4 analysis
specification §3.3 (`stage4_analysis_spec.md`, same folder).

## 1. Setting

- **Model.** A collective non-negative matrix tri-factorisation fitted with a generalised Kullback–Leibler loss to
  several relation matrices that share entity sets ("facets"): articles, semantic units at two levels (fine "child" and
  coarse "parent" word-set units), authors, organisations and journals (one model variant has no author facet). Each
  relation r between facets a and b is reconstructed as $U_a Z_r U_b^\top$ with a full K × K core matrix $Z_r$; K = 4.
  Memberships are soft: an entity can belong to several communities.
- **Weighted membership.** For entity i of a facet, $p_{ik}\ge 0$ with $\sum_k p_{ik}=1$: the entity's row of its factor
  matrix, multiplied by a per-community weight (the community's size in the reconstruction), then normalised to sum to 1.
  For one facet, $P$ is the n × K matrix of these rows; its column $p_{\cdot k}$ holds every entity's membership in
  community k.
- **Restarts ("seeds").** Same data and settings, different starting values (an NNDSVD-type start on a seed-specific
  random 80 % of two "anchor" relations, plus noise). Restarts differ only in the optimisation path; they are not
  posterior samples and not resampled data. The final analysis has 100 seeds per model variant.
- **Matching.** Community labels are arbitrary. For two seeds s and t, one permutation of t's communities is chosen for all
  facets at once: the Hungarian algorithm on the cosine between weighted-membership columns stacked over the facets
  (journals excluded). Below, $Q$ is seed t's matrix after this permutation, so community k of s is matched to column k
  of $Q$.

## 2. What the measure is for

The analysis must say whether the seeds reach one solution or several distinct ones ("modes"), and report the model
that represents the largest mode. The decided procedure (owner, 2026-12-14) compares **whole solutions**:

1. For each pair of seeds and each facet f (journals excluded) and community k, a score $\pi_{fk}\in[0,1]$ says how
   well community k of seed s corresponds to its matched community in seed t; a matched pair with $\pi<0.5$ is a
   **forced match** (the Hungarian algorithm had to pair communities that do not correspond: a split, a merge, or a
   different community).
2. Distance between seeds: $d_{st}=1-\min_f\min_k\pi_{fk}$; s and t reached the same solution iff $d_{st}\le 0.5$.
3. Clustering in order of training loss (best first): a seed joins the nearest existing cluster centre if $d\le 0.5$,
   otherwise it founds a new cluster (the stream scheme of Calatayud et al. 2019). Modes = clusters of ≥ 5 seeds.
4. Stopping score: leave-one-out share of seeds within 0.5 of a centre found among the others (≈ Good–Turing
   coverage $1-n_1/N$, Good 1953).

This note is about the score $\pi$ in step 1.

## 3. Raw purity (the first version) and why it failed

**Definition.** For one facet, the soft contingency table between the two seeds is
$$O = P^\top Q,\qquad O_{kl}=\sum_i p_{ik}\,q_{il}$$
(the generalisation $N=UV^\top$ of the contingency table to soft partitions, Anderson, Bezdek, Popescu & Keller 2010).
Since rows of $Q$ sum to 1, $\sum_l O_{kl}=\sum_i p_{ik}$. The raw purity of community k is
$$\pi^{\text{raw}}_k=\min\left(\frac{O_{kk}}{\sum_l O_{kl}},\ \frac{O_{kk}}{\sum_l O_{lk}}\right)=\min\left(\frac{\langle p_{\cdot k},q_{\cdot k}\rangle}{\lVert p_{\cdot k}\rVert_1},\ \frac{\langle p_{\cdot k},q_{\cdot k}\rangle}{\lVert q_{\cdot k}\rVert_1}\right).$$
Forward share: of the membership mass of community k in seed s, the share that lies on matched community k in seed t;
reverse share: the same from t's side. The minimum catches both a split (forward low) and a merge (reverse low).

**Hard memberships.** If every $p_{ik}$ and $q_{ik}$ is 0 or 1, with member sets $A$ (seed s) and $B$ (seed t),
$\pi^{\text{raw}}_k=|A\cap B|/\max(|A|,|B|)$: the Braun-Blanquet coefficient of the two member sets. Example: a community
of 20 entities split evenly into two in seed t gives 10 / 20 = 0.5, the boundary of a forced match.

**The defect with soft memberships.** Compare a seed with an identical copy of itself ($Q=P$):
$$\pi^{\text{self}}_k=\frac{\sum_i p_{ik}^2}{\sum_i p_{ik}},$$
the membership-weighted mean of $p_{ik}$ over community k's mass. It is below 1 unless every entity with a positive
membership in k belongs to k only. Worked example: two articles with memberships (0.8, 0.2) and (0.2, 0.8), K = 2:
$\pi^{\text{self}}_1=(0.64+0.04)/(0.8+0.2)=0.68$. Identical solutions score 0.68, not 1; an entity split evenly
(0.5, 0.5) would cap the score at 0.5 by itself. The same defect is known for other indices built on the soft
contingency table; e.g. Horta & Campello (2015) note that Campello's (2007) fuzzy Rand index "does not attain its maximum
(i.e., 1) whenever two identical solutions are compared".

**Observed in the project's fits** (K = 4, 50 fits per model variant, median over communities and fits):
self-purity 0.70–0.71 for child units, 0.85–0.91 for the other facets. The fixed threshold 0.5 therefore demands
different things of different facets (≈ 71 % of the attainable value for child units, ≈ 55 % for articles), and the
calibration failed (§5, Table 1).

## 4. Normalised purity (the proposal)

**Definition.** Divide each side's share by that seed's own self-purity for the same community:
$$\tilde\pi_k=\min\left(\frac{O_{kk}/\sum_l O_{kl}}{S^{(s)}_{kk}/\sum_l S^{(s)}_{kl}},\ \frac{O_{kk}/\sum_l O_{lk}}{S^{(t)}_{kk}/\sum_l S^{(t)}_{lk}}\right),\qquad S^{(s)}=P^\top P,\ S^{(t)}=Q^\top Q.$$

**Closed form** (derived here; checked numerically on random soft memberships, largest difference 3e-16). The $L_1$
norms cancel:
$$\tilde\pi_k=\min\left(\frac{\langle p_{\cdot k},q_{\cdot k}\rangle}{\lVert p_{\cdot k}\rVert_2^2},\ \frac{\langle p_{\cdot k},q_{\cdot k}\rangle}{\lVert q_{\cdot k}\rVert_2^2}\right)=\frac{\langle p_{\cdot k},q_{\cdot k}\rangle}{\max\left(\lVert p_{\cdot k}\rVert_2^2,\lVert q_{\cdot k}\rVert_2^2\right)}=\cos(p_{\cdot k},q_{\cdot k})\cdot\frac{\min(\lVert p_{\cdot k}\rVert_2,\lVert q_{\cdot k}\rVert_2)}{\max(\lVert p_{\cdot k}\rVert_2,\lVert q_{\cdot k}\rVert_2)}.$$
Each ratio inside the minimum is the least-squares slope through the origin of one column on the other.

**Properties claimed (please check).**
1. $0\le\tilde\pi_k\le 1$, with 1 iff $p_{\cdot k}=q_{\cdot k}$ (Cauchy–Schwarz, and equal norms).
2. For hard memberships, $\tilde\pi_k=|A\cap B|/\max(|A|,|B|)=\pi^{\text{raw}}_k$ (Braun-Blanquet): the normalisation
   changes nothing in the hard case and only removes the soft-membership ceiling.
3. The first factor is the cosine between the two membership columns, i.e. Tucker's congruence coefficient (customary
   readings: ≥ 0.85 fair similarity, ≥ 0.95 equal; Lorenzo-Seva & ten Berge 2006). The second factor penalises a change
   of size: if $q_{\cdot k}=c\,p_{\cdot k}$ with $0<c<1$ (every entity keeps its pattern but loses part of its membership
   in k), the cosine is 1 and $\tilde\pi_k=c$.
4. An even split of community k into two halves of equal membership gives 0.5 — the forced-match boundary keeps the
   meaning it has in the hard case.

**Not claimed.** We found no source that uses this exact score for soft memberships (searched: soft/fuzzy contingency
tables, fuzzy Rand indices, CLUMPP similarity, information-theoretic indices). Normalising a cross-comparison by
self-comparisons is the construction of normalised mutual information (soft version recommended by Lei, Bezdek, Chan,
Vinh, Romano & Bailey 2017) and of CLUMPP's similarity, which equals 1 for identical membership matrices (Jakobsson &
Rosenberg 2007). Those indices score a whole partition; the procedure needs a score per community, because a forced
match is a property of one community.

## 5. Calibration on saved fits

Fits of an earlier stage: 10 hold-out groups (different hidden cells) × 5 seeds = 50 fits per cell. Pairs within a
hold-out group (same data, different starts) are the analogue of the final analysis; pairs across groups also differ in
data. Earlier evidence on these fits (other measures): one solution at K 4; small groups of outlying fits at K 5–6;
no reproducible solution at K 9.

**Table 1.** Raw vs normalised purity in the whole-solution rule. *Columns:*
- *cell (model variant, K);*
- *raw rule: share of seed pairs judged the same solution, within one hold-out group / across groups; cluster sizes;*
- *normalised rule: the same shares; cluster sizes; stopping score.*

| Cell | Raw: same group / across | Raw: clusters | Normalised: same group / across | Normalised: clusters | Score |
|---|---|---|---|---|---|
| variant 1, K 4 | 1.000 / 0.872 | 44, 3, 2, 1 | 1.000 / 1.000 | 50 | 1.00 |
| variant 2, K 4 | 1.000 / 0.707 | 27, 22, 1 | 1.000 / 1.000 | 50 | 1.00 |
| variant 1, K 5 | 0.010 / 0.001 | 49 clusters | 0.720 / 0.488 | 15, 11, 7, 7 + 6 small | 0.90 |
| variant 2, K 5 | 0.050 / 0.000 | 47 clusters | 0.860 / 0.588 | 32, 7, 7 + 3 small | 0.94 |
| variant 1, K 6 | 0.000 / 0.000 | 50 singletons | 0.430 / 0.020 | 28 clusters, largest 6 | 0.62 |
| variant 2, K 6 | 0.000 / 0.000 | 50 singletons | 0.370 / 0.012 | 27 clusters (6, 6, 5 + small) | 0.68 |
| variant 2, K 9 | 0.000 / 0.000 | 50 singletons | 0.000 / 0.000 | 50 singletons | 0.00 |

Under the raw rule, variant 2 at K 4 split into two "modes" that are mixed inside 8 of 10 hold-out groups and differ in
median training loss by 0.05 %; raw distances across groups were 0.47–0.52 (5–95 %), so the threshold cut through one
continuous spread. Under the normalised rule, the minimum normalised purity of within-group pairs at K 4 is 0.63–0.74
(5–95 %), across groups 0.55–0.67.

## 6. Questions for the reviewer

1. Is the closed form in §4 correct, and are properties 1–4 correct as stated?
2. Is dividing by self-purity the right correction? It removes the effect of within-seed membership mixedness on the
   score. The intended question is only whether the two seeds differ; mixedness that is the same in both seeds should
   not count as a difference. Is there a case where it should?
3. The score is $\langle p,q\rangle/\max(\lVert p\rVert^2,\lVert q\rVert^2)$, not the cosine alone. Is the size
   penalty (property 3) appropriate for detecting splits and merges, or does it confound them with other changes, e.g. a
   community whose members all become more mixed in one seed?
4. Is the forced-match threshold 0.5 a defensible boundary for soft memberships, given property 4? There is no chance
   correction: what value would two unrelated soft solutions with these column norms produce?
5. The distance takes the minimum over all facets and communities. Columns of small facets or of communities with few
   members may be noisy. Is the minimum too fragile, and would a mass-weighted alternative be preferable?
6. Matching uses the cosine of columns stacked over facets (one permutation for all facets), but the score uses each
   facet's own columns. Can this mismatch produce a low score for a facet whose own best matching would be different
   (a "forced" match caused by the joint matching rather than by the solutions)?
7. Is this score, or an equivalent, known in the literature under another name (for example as a weighted
   Braun-Blanquet coefficient or an overlap index for fuzzy sets)?

## 7. Sources

- Anderson, D. T., Bezdek, J. C., Popescu, M. & Keller, J. M. (2010). Comparing fuzzy, probabilistic, and possibilistic
  partitions. *IEEE Transactions on Fuzzy Systems* 18(5), 906–918.
- Braun-Blanquet, J. (1932). *Plant Sociology*; coefficient $|X\cap Y|/\max(|X|,|Y|)$ as given in the Abydos library
  documentation.
- Calatayud, J., Bernardo-Madrid, R., Neuman, M., Rojas, A. & Rosvall, M. (2019). Exploring the solution landscape
  enables more reliable network community detection. *Physical Review E* 100, 052308.
- Good, I. J. (1953). The population frequencies of species and the estimation of population parameters.
  *Biometrika* 40, 237–264.
- Horta, D. & Campello, R. J. G. B. (2015). Comparing hard and overlapping clusterings. *JMLR* 16, 2949–2997.
- Jakobsson, M. & Rosenberg, N. A. (2007). CLUMPP. *Bioinformatics* 23(14), 1801–1806.
- Lei, Y., Bezdek, J. C., Chan, J., Vinh, N. X., Romano, S. & Bailey, J. (2017). Extending information-theoretic validity
  indices for fuzzy clustering. *IEEE Transactions on Fuzzy Systems* 25(4), 1013–1018.
- Lorenzo-Seva, U. & ten Berge, J. M. F. (2006). Tucker's congruence coefficient as a meaningful index of factor
  similarity. *Methodology* 2(2), 57–64.

  ## 8. A triangulation by GhatGPT

  Overall assessment
The proposed normalised purity is mathematically well derived, and it fixes the central defect of raw purity: two identical soft-membership solutions now receive a score of 1, regardless of how mixed their memberships are. The closed form is correct, as are the stated bounds, the hard-membership equivalence to the Braun–Blanquet coefficient, and the proportional-scaling example.

I would nevertheless treat it as a promising similarity measure rather than regard the proposed whole-solution clustering procedure as validated. There are three substantive issues: the score still conflates changes in community size with changes in membership diffuseness; the threshold of 0.5 has no general chance interpretation for soft memberships; and taking the minimum across every facet and community makes the whole-solution distance highly sensitive to a single problematic match. There is also an important matching issue arising from the model's independent facet-label permutations.
1. Mathematical derivation and properties
Let \(p=p_{\cdot k}\) and \(q=q_{\cdot k}\) be the two nonnegative membership columns for a matched community. The raw forward purity is
\[
\frac{\langle p,q\rangle}{\|p\|_1},
\]

and the self-purity of the first solution is
\[
\frac{\|p\|_2^2}{\|p\|_1}.
\]

Dividing the former by the latter gives \(\langle p,q\rangle/\|p\|_2^2\). The reverse direction gives \(\langle p,q\rangle/\|q\|_2^2\). Therefore,
\[
\widetilde{\pi}_k
=
\min\left(
\frac{\langle p,q\rangle}{\|p\|_2^2},
\frac{\langle p,q\rangle}{\|q\|_2^2}
\right)
=
\frac{\langle p,q\rangle}
{\max(\|p\|_2^2,\|q\|_2^2)}.
\]

The derivation is correct.

The claimed properties also hold, subject to one qualification: both columns must be nonzero. If a community has zero membership mass in either solution, the original self-purity ratio involves division by zero. Such communities need an explicit treatment, rather than silently assigning them a score.
- Range and equality: \(0\leq\widetilde{\pi}_k\leq1\). By Cauchy–Schwarz, the numerator cannot exceed either squared norm. For nonzero nonnegative columns, equality at 1 occurs if and only if \(p=q\).
- Hard memberships: If both columns are binary, the score is \(|A\cap B|/\max(|A|,|B|)\), exactly the Braun–Blanquet coefficient.
- Proportional columns: If \(q=cp\), with \(0<c<1\), the score is \(c\). This follows directly from the formula.
- Even split: If a crisp community of size \(n\) is divided into two equally sized crisp communities, the score for either matched half is \(1/2\). The same result holds if the matched column is exactly half the original column, \(q=0.5p\).
The interpretation of the last two properties needs care, however. They show that the measure penalises a change in the magnitude of a community's membership column, not only a change in its entity-level pattern. That is intentional in the proposal, but it has consequences for the interpretation discussed below.
2. What the normalisation corrects—and what it does not
The proposal says that dividing by self-purity removes the effect of within-seed mixedness. That is correct in a specific sense: it removes the self-purity ceiling. If the two solutions are identical, their score is 1 even when their memberships are highly diffuse. This is a substantial improvement over raw purity.

It does not, however, make the score insensitive to every change in mixedness. The score is
\[
\widetilde{\pi}_k
=
\underbrace{\cos(p,q)}_{\text{similarity of shape}}
\;\times\;
\underbrace{\frac{\min(\|p\|_2,\|q\|_2)}
{\max(\|p\|_2,\|q\|_2)}}_{\text{relative magnitude}}.
\]

It combines two distinct properties:
1. Shape similarity: whether the same entities carry membership in the community, and in similar relative proportions.
2. Magnitude similarity: whether the overall concentration or size of that membership column is similar.
That second component is not necessarily a problem. If the purpose is to detect whether a community has split or merged, a reduction in its membership mass should count as a difference. But it means the score does not distinguish a genuine split from every other process that reduces the column's magnitude.

For example, suppose \(q=0.5p\). The score is 0.5, regardless of why the membership mass has halved. That could represent an even split, but it could also arise because entities have become more mixed and transferred membership to other communities. The score alone cannot identify which process occurred.

There is a further complication in this project: \(p\) is a reconstruction-weighted membership column. Its values depend not only on the entity's factor loadings but also on the community weights used to construct the weighted memberships. If those weights change between seeds, the score can change even when the underlying factor-loading pattern is similar. Thus I would describe it as a similarity measure for reconstruction-weighted community profiles, not as a pure measure of entity assignment stability.

I would retain the measure, but report its two components separately: the cosine and the norm ratio. This will make it possible to distinguish a community whose entity profile has changed from one whose profile is similar but whose overall membership mass has changed.
3. Is 0.5 a defensible threshold?
Not as a general threshold for soft memberships. The hard-membership interpretation is intuitive: an equal split gives 0.5. But that does not establish 0.5 as a boundary between corresponding and non-corresponding soft communities.

The central issue is that unrelated soft-membership columns can have a substantial positive overlap simply because both are nonnegative and arise from row-normalised membership matrices. The amount of overlap depends on how diffuse the memberships are.

Consider an illustrative null model in which, independently for each entity and each seed, the membership vector is drawn from a symmetric Dirichlet distribution with \(K=4\) and concentration parameter \(\alpha=1\). For large numbers of entities, the expected dot product per entity approaches \(1/16\), while the expected squared norm per entity approaches \(1/10\). The resulting ratio is approximately
\[
\frac{1/16}{1/10}=0.625.
\]

This is an illustrative calculation, not a claim about the distribution of your fitted memberships. But it demonstrates the problem: two independently generated soft partitions can have an expected score above 0.5. With more diffuse memberships, the score can approach 1 even without entity-specific agreement. The Hungarian matching step can further increase the apparent correspondence by selecting the best permutation.

Consequently, the interpretation of 0.5 as a forced-match boundary is defensible in the hard case, but not automatically in the soft case. The calibration in §5 is useful empirical evidence, but I would not regard it as sufficient to establish a general threshold.

My recommendation is to calibrate the threshold with a permutation-based null. For each pair of fitted solutions, randomly permute the entity rows of one solution's membership matrices within each facet, preserving that solution's membership distribution but destroying the entity-level correspondence. Where relevant, permute within tie-count or degree strata, so that differences in entity activity do not produce an unrealistic null. Then repeat the entire matching and scoring procedure, including the Hungarian matching and the minimum across facets and communities. This produces a null distribution for the actual statistic being used.

The important point is to calibrate the whole procedure, not just the individual \(\widetilde{\pi}_k\) values. The minimum and the matching optimisation both affect its distribution.

I would then use the empirical null to establish whether 0.5 is sufficiently conservative for these data. If it is not, choose a threshold based on a stated false-match tolerance or report sensitivity across several thresholds. The threshold should be presented as an operational decision, not as a theoretically established property of the score.
4. The minimum across facets and communities is fragile
The proposed distance is
\[
d_{st}=1-\min_f\min_k\widetilde{\pi}_{fk}.
\]

This has a clear and conservative interpretation: two solutions count as the same only if every matched community in every included facet has sufficient correspondence. That is appropriate if the intended definition of a solution requires all its components to be stable.

The cost is that the distance is determined by a single worst-performing community. A small or weakly identified community in one facet can make two otherwise very similar whole solutions count as different. This is particularly concerning when facets differ greatly in size and information content. A community represented by relatively few entities can have a noisy profile, and the minimum gives it exactly the same veto power as a large, well-supported community.

I would not replace the minimum with a simple average: that could conceal a genuine split or merge in one important community. Instead, I would report two complementary summaries:
- Strict whole-solution distance: retain the minimum, but interpret it explicitly as a worst-case criterion.
- Mass-weighted or quantile summary: report the proportion of community mass associated with scores below the threshold, or a lower quantile of the community scores. This indicates whether a low minimum reflects one small problematic community or widespread instability.
For a mass-weighted summary, the weights should be defined within each facet and then facets should be combined in a controlled way. Otherwise, the largest facet will dominate simply because it contains more entities. I would also report the number of communities below the threshold and identify the facet responsible for the minimum. That information is useful even if the strict minimum remains the formal clustering rule.

There is a related issue with the cluster construction. The proposed procedure processes seeds in training-loss order and assigns each to the nearest existing cluster centre if the distance is at most 0.5. This is a reasonable exploratory strategy, but the definition of a cluster centre matters. Is it the best-loss seed in the cluster, a medoid, or an averaged membership profile? These are not equivalent. If the centre is updated as seeds are added, the result can depend on the order in which seeds enter the cluster. I would specify the centre rule and report sensitivity to it. In particular, I would not assume that a thresholded distance automatically produces order-independent clusters.

The stopping score also needs a more precise justification. The Good–Turing expression \(1-n_1/N\) estimates the probability mass of unobserved species from the observed singleton frequency. A leave-one-out share of seeds that fall within a threshold of centres found among the other seeds is not automatically the same estimator. It may be a useful empirical coverage statistic, but the Good–Turing label should be retained only if the correspondence between the two procedures is derived explicitly.
5. The matching procedure needs an additional alignment step
This is the most important issue specific to the collective model.

Because the model has full \(K\times K\) core matrices, each facet can independently permute its factor columns, with corresponding permutations of the relevant sides of the core matrices, without changing the reconstructions. Consequently, community 1 in the article facet is not automatically community 1 in the author or semantic-unit facet.

A single Hungarian matching on columns stacked over facets cannot, by itself, resolve these independent within-fit permutations. Before comparing two seeds, each fitted solution must first have its facet labels aligned internally through the relation structure—for example, aligning the relevant facets to articles through the relation chains specified in the project's current glossary. Only after this within-fit alignment should one global permutation be estimated between seeds. The global permutation then compares two already internally aligned solutions, rather than trying to repair both types of label freedom simultaneously. 

The empirical finding that joint and facet-specific matching agreed in all tested K=4 comparisons is reassuring, but it does not remove the mathematical issue. It is evidence that the problem may not have affected those particular fits, not evidence that the one-stage procedure is generally valid.

There is a second, distinct matching issue, which the proposal correctly identifies in question 6. The Hungarian algorithm maximises cosine similarity between stacked columns, whereas the proposed purity score is cosine similarity multiplied by a norm-ratio penalty. These are different objectives. It is therefore possible for the Hungarian algorithm to select the pairing with the best stacked cosine, while the resulting per-facet normalised purity is low—even though a different pairing would produce a higher purity for that facet.

This is not necessarily a defect: the intention is to impose one global community correspondence across facets. But it means that a low facet-specific score can reflect either a genuine lack of correspondence or a compromise imposed by the global matching. I would report, as a diagnostic, the facet-specific best matching scores alongside the global matching scores. If the facet-specific scores are high but the global scores are low, the issue is disagreement between facets about the common numbering, rather than necessarily instability within that facet.

I would also consider whether the global matching should give equal influence to each facet. Stacking all entities gives more influence to facets with more rows. If the intended concept is whole-model correspondence, that weighting should be explicit. An alternative is to construct a matching objective from facet-specific similarities, normalising each facet's contribution before combining them.
6. What does the calibration in §5 establish?
The calibration is useful, but its implications are more limited than the table might initially suggest.

At K=4, the normalised rule puts all 50 fits into one cluster for both variants. This is consistent with the earlier conclusion that K=4 has one dominant solution. However, it also puts across-hold-out-group pairs into the same cluster in 100% of cases. The minimum normalised purity for across-group pairs is 0.55–0.67, above the 0.5 threshold. Therefore, the rule does not distinguish same-data restarts from fits obtained on different hold-out data groups at K=4.

That is not necessarily fatal. If the sole purpose is to identify modes among restarts fitted to one fixed dataset, it may be acceptable that different hold-out samples produce solutions that are still considered equivalent. But the across-group comparison cannot then be presented as evidence that the threshold discriminates same-data optimisation modes from data-dependent differences. In fact, it shows that the threshold treats those differences as insufficient to constitute a distinct solution.

At K=5, the results are more encouraging: within-group pairs are much more likely to be grouped together than across-group pairs. The normalised rule therefore appears to recover a distinction that raw purity failed to recover. At K=6, however, it still produces many clusters, and at K=9 it produces singletons. This broadly agrees with the earlier picture of a less stable solution landscape as K increases.

There are two qualifications:
1. The 50 fits are organised into 10 hold-out groups, so the many pairwise comparisons are not independent observations. In particular, the large number of across-group pairs should not be treated as an equally large independent validation sample.
2. The threshold and clustering procedure are being assessed on a relatively small collection of fits. The fact that the rule gives an intuitively plausible pattern across K is encouraging, but it does not establish that the same threshold will remain appropriate for the final 100-seed analysis or for other model variants.
I would therefore describe §5 as a preliminary empirical calibration on saved fits. It supports using the measure as a practical diagnostic, but not the claim that 0.5 is a generally valid soft-membership threshold.

One further point: the final analysis uses 100 seeds per model variant, while the calibration uses 50 fits from an earlier stage. That is a sensible increase in the number of restarts, but I would rerun the calibration diagnostics on the final model configuration. In particular, I would examine the distribution of within-dataset pair scores, the distribution of permutation-null scores, and the sensitivity of the resulting modes to the threshold and cluster-centre rule.
7. Is this measure already known?
I did not find a source for this exact per-community score. I would avoid claiming that it is an established fuzzy clustering index or a recognised weighted Braun–Blanquet coefficient.

The closest connections are:
- Braun–Blanquet: the hard-membership version is exactly the Braun–Blanquet coefficient, as the proposal correctly shows.
- Cosine similarity / Tucker's congruence: the first factor in the decomposition is the cosine similarity between the two membership columns. The complete proposed measure adds a penalty for differences in their L2 magnitudes.
- Fuzzy partition comparison indices: there is a substantial literature extending external validity indices to soft partitions. Lei et al. (2017), for example, develop and compare information-theoretic indices for fuzzy and probabilistic partitions, recommending a normalised soft mutual-information index in their experiments. That is a whole-partition measure, not the same per-community overlap score proposed here. 
  research.monash.edu
- Cluster-level decompositions of information-theoretic comparisons: van der Hoef and Warrens (2019) examine how normalised mutual-information measures can be decomposed into indices with cluster-level information. Again, this is conceptually related to the desire for community-level comparisons, but it does not establish the proposed formula. 
  link.springer.com
The proposal's claim that it is an analyst-developed adaptation is therefore reasonable. I would describe it as a self-normalised L2 overlap score, or a self-normalised Braun–Blanquet analogue for soft membership columns. The latter makes the connection to the hard case clear without implying that the exact soft formula is already established in the literature.
8. Answers to the seven questions
Question	My assessment
1. Is the derivation correct?	Yes. The closed form and stated properties are correct for nonzero columns.
2. Does self-normalisation remove the effect of mixedness?	Partly. It removes the self-purity ceiling for identical solutions, but it does not make the score invariant to changes in membership diffuseness or community mass.
3. Is the size penalty appropriate?	Potentially, yes. It helps detect splits and merges, but it also penalises other changes that alter the magnitude of a membership column. Report cosine and norm ratio separately.
4. Is 0.5 defensible?	Not theoretically for soft memberships. It has a clear hard-membership interpretation, but needs permutation-based empirical calibration for soft memberships.
5. Is the minimum too fragile?	It is a defensible worst-case criterion, but a fragile summary. Retain it if strict whole-solution equivalence is intended, and supplement it with mass-weighted or quantile summaries.
6. Can joint matching create forced matches?	Yes. The Hungarian objective and the proposed purity score are different, and a global matching can compromise individual facets. Compare global and facet-specific matches diagnostically.
7. Is the score known under another name?	I found no exact precedent. It is closely related to cosine similarity and Braun–Blanquet overlap, but the proposed soft-membership formula appears to be an adaptation.

One additional implication of the 0.5 threshold is worth making explicit. It does not detect every split or merge. If a community splits 70/30, the dominant matched part can still score 0.7; if two communities merge in a 70/30 proportion, the larger one can also score around 0.7 under a simple hard-membership example. Thus the threshold detects sufficiently substantial changes in the matched community, not the mere existence of a split or merge. This is not a mathematical defect, but it should be reflected in the language used to describe a forced match.
9. What I would change before adopting the procedure
I would keep the proposed score, but make the following revisions in order of importance:
1. Correct the alignment sequence. Align facet labels internally within each fitted solution using the relation-based procedure, then perform the across-seed global matching. This is essential given the independent permutation freedom of the facets.
2. Separate shape and magnitude. Report cosine similarity and the norm ratio alongside normalised purity. This makes it possible to identify whether a low score reflects a changed entity profile or a change in community mass.
3. Calibrate the threshold. Use a permutation null that repeats the global matching and the minimum-over-facets-and-communities calculation. Do not treat 0.5 as a theoretically established soft-membership boundary.
4. Supplement the minimum. Retain it as the strict criterion, but also report the distribution of scores, the number of low-scoring communities, and a mass-weighted or quantile summary.
5. Specify the clustering algorithm completely. Define the cluster centre, whether it is updated, how ties are resolved, and how sensitive the result is to the order of seeds. Test the minimum cluster size of five as a sensitivity choice.
6. Reassess the stopping score. Either derive the Good–Turing connection or describe the statistic as leave-one-out empirical coverage.
I would also add a small simulation specifically designed to test the score's behaviour. It should include identical soft solutions, unrelated soft solutions, crisp splits and merges, uneven splits and merges, proportional changes in membership mass, and changes in diffuseness. This would directly test whether the proposed score behaves as intended under the situations it is supposed to distinguish. The permutation null is still needed for calibration on the actual data, but the simulation would clarify the measure's mechanics.
10. Suggested interpretation for the methods section
I would avoid saying that normalised purity measures whether two communities are simply the same or different. It measures a particular combination of profile correspondence and relative membership magnitude. A formulation along these lines would be more precise:
We compare matched communities across optimisation restarts using a self-normalised overlap score. The score divides the cross-solution overlap of two membership columns by the larger of their respective squared L2 norms. It therefore equals one for identical membership profiles, including diffuse soft memberships, and reduces to the Braun–Blanquet coefficient for hard memberships. For soft memberships, the score captures both similarity in the distribution of membership across entities and changes in the overall magnitude of a community's membership profile. We interpret low scores as evidence of weak correspondence, rather than as direct evidence of a particular split or merge mechanism. The threshold used to identify forced matches is calibrated against a permutation-based null that repeats the complete matching and scoring procedure.

Bottom line: I think the normalised purity is a worthwhile improvement over raw purity, and I would retain it as the basis of the comparison. The main mathematical construction is sound. The main concern is not the formula itself but the interpretation of its values and the way they are aggregated into whole-solution distances and modes. In particular, I would not yet treat the 0.5 threshold or the resulting clusters as established evidence of distinct optimisation modes. With the alignment correction, a proper null calibration, and a more transparent treatment of the minimum, the procedure would be considerably more defensible.

## 9. Assessment of the triangulation and checks on saved fits (Claude, 2026-12-14; RL-628)

Checks on the saved stage-2 fits (no new fits): `fullscale_pipeline/m1/fit/mode_rule_null_check_rl628.py` →
`fit/results/stage2/mode_rule_null_check_rl628.log`. Within-group pairs only (same data, different starts; 100 pairs per
cell).

**Table 2.** Observed vs permutation-null whole-solution score. *Columns: cell; observed minimum normalised purity over
facets and communities (5 / 50 / 95 % over pairs); facet that holds the minimum (number of pairs); cosine and norm ratio at
that minimum (median); null minimum (fit j's rows shuffled within each facet, joint matching redone; 5 / 50 / 95 %); null
score of every single community (5 / 50 / 95 %).*

| Cell | Observed min | Facet holding the min | Cosine / norm ratio | Null min | Null, every community |
|---|---|---|---|---|---|
| approach 1 K 4 | 0.63 / 0.68 / 0.70 | organisation 72, author 24, article 4 | 0.70 / 0.97 | 0.18 / 0.20 / 0.21 | 0.20 / 0.26 / 0.37 |
| approach 2 K 4 | 0.65 / 0.70 / 0.74 | organisation 85, article 15 | 0.72 / 0.97 | 0.16 / 0.18 / 0.22 | 0.19 / 0.27 / 0.40 |
| approach 1 K 5 | 0.20 / 0.57 / 0.65 | organisation 40, child 34, article 19, author 7 | 0.61 / 0.92 | 0.14 / 0.16 / 0.17 | 0.16 / 0.21 / 0.31 |
| approach 2 K 5 | 0.33 / 0.59 / 0.66 | organisation 39, child 33, article 25, parent 3 | 0.64 / 0.93 | 0.12 / 0.15 / 0.17 | 0.15 / 0.22 / 0.32 |

No null pair and no single null community exceeded 0.5. Within-fit alignment (RL-260): over all 350 stage-2 fits, every
facet's alignment permutation is the identity.

**Point by point.**
1. *Derivation and properties* — agreed (independently confirmed). Zero columns: not observed (factor entries are clamped
   at 1e-7, so weighted memberships are positive), but an explicit rule is needed: a community with zero membership mass
   on a facet's active entities in either seed → the pair is counted as forced and flagged.
2. *Shape vs size* — agreed: report the cosine and the norm ratio beside the score. On the saved fits the minimum is set
   by shape (cosine 0.61–0.72), not size (norm ratio 0.92–0.97). Not agreed: that reconstruction weighting is a
   confound. The unweighted rows of $U_f$ depend on the scale freedom of each column; the weighted membership is the
   identified quantity and the decided one (C2). The unweighted version is reported beside wherever a membership enters
   (C2), so the score can be given on both.
3. *Threshold 0.5* — the reviewer's arithmetic is right: under independence the expected score is about
   $E[p]^2/E[p^2]$ = community share ÷ self-purity, 0.625 for Dirichlet(1, 1, 1, 1) memberships. The fitted memberships are
   much sharper (self-purity 0.70–0.91), so the null is far lower: 0.12–0.22 for the whole-solution minimum and ≤ 0.40
   (95 %) for any single community, matching share ÷ self-purity ≈ 0.25 ÷ (0.70–0.91) ≈ 0.27–0.36. 0.5 is therefore
   conservative against chance on these data. Agreed: include the permutation null in the stage-4 analysis (the full
   procedure, as here), and describe a forced match as "the matched community shares less than half", not as "a split or
   merge occurred" (a 70 / 30 split is not forced).
4. *Minimum is fragile* — agreed to supplement it: the facet and community holding the minimum, the number of communities
   below 0.5, and the share of membership mass on them, per facet. Already in the specification: forced matches by facet,
   leave-one-facet-out clustering. At K 4 the minimum is held by organisations in 72–85 % of pairs (their membership is the
   least stable facet, RL-497/609), and stays ≥ 0.63. *Cluster centre* — agreed to state it: the centre is the founding
   seed (the lowest-loss seed of its cluster), never updated; seeds enter in training-loss order, so the result is
   deterministic; sensitivity: the clustering repeated under random seed orders. *Stopping score* — agreed: call it
   "leave-one-out empirical coverage", motivated by (not equal to) the Good–Turing coverage.
5. *Within-fit alignment* — correct in principle; the project already aligns every facet's numbering to the articles'
   within each fit through the relation chains (RL-260). On the stage-2 fits it permutes nothing (the diagonal start and
   the child×article requirement keep the fitted numbering aligned). Proposal: the stage-4 mode rule reads the aligned
   numbering (identical where the permutation is the identity, safe otherwise) and reports the number of non-identity
   permutations. Joint vs facet-own matching is already a standing check (C3); facet weighting in the stacked matching is
   by entity count, as decided (C3/C6).
6. *What the calibration establishes* — agreed: preliminary, pairs not independent (10 groups), K 4 does not separate
   within- from across-group pairs. Stage 4 has one data set, so only the within-seed question arises; the diagnostics are
   rerun on the stage-4 fits.
7. *Name* — "self-normalised overlap score" is accurate; the name is the owner's choice.
9. *Simulation of the score's mechanics* — useful and cheap (no fits): identical, unrelated, even / uneven splits and
   merges, proportional mass change, change of diffuseness. Proposed, not run.

**Addendum (2026-12-14, RL-629): adopted; simulation of the mechanics** (`fit/normalised_purity_simulation_rl629.py`; one
facet, n 2,000, K 4, 50 worlds per case). Whole-solution minimum, sharp memberships (self-purity 0.80) / diffuse (0.58):
identical 1.00 / 1.00 (raw purity 0.79 / 0.57); seed noise 1.00 / 0.99; unrelated 0.31 / 0.42; half of one community's
members moved to another 0.51 / 0.67; 70 / 30 0.71 / 0.81; full merge 0.04 / 0.33; one community halved in every member
0.50 / 0.50 (cosine 1, norm ratio 0.5); rows mixed with the uniform row at 0.3 0.79 / 0.83, at 0.6 0.59 / 0.65. An even
split of a community's main members sits at the threshold for sharp memberships and below detection for diffuse ones; a
full merge is caught; chance stays below 0.5 but approaches it for diffuse memberships.
