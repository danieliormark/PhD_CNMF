# Normalised purity: deciding whether two restarts of a soft-membership model reached the same solution — summary for an independent check (version 1)

Status: proposal, not adopted (2026-12-14; owner: "normalised purity - I propose making a file for triangulating this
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
