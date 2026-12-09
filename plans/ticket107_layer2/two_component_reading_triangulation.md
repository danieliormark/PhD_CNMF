# Two-component measurement of an entity's stability across restarts — summary for an independent check

> **Superseded (2026-12-05)** by `two_component_reading.md` (revision 2, after the review in this folder). Kept
> unchanged below as the version that was reviewed.

Status: proposal under discussion, not adopted. Written so that another reviewer (human or language model) can check
the argument without access to the project. Please check the reasoning, not only the arithmetic.

## 1. Setting

- **Model.** A collective non-negative matrix tri-factorisation fitted with a generalised Kullback–Leibler loss to
  several relation matrices that share entity sets ("facets"): articles, semantic units at two levels (fine and coarse
  word-set units), authors, organisations and journals (one model variant has no author facet). Each relation r
  between facets a and b is reconstructed as U_a Z_r U_bᵀ with a full K × K core matrix Z_r. The number of communities
  is K = 4. Memberships are soft: an entity can belong to several communities.
- **Weighted membership.** For entity i of a facet, p_ik ≥ 0 with Σ_k p_ik = 1: the entity's row of its factor matrix,
  multiplied by a per-community weight (the community's size in the reconstruction), then normalised to sum to 1.
- **Restarts ("seeds").** The same data and settings, different starting values: an NNDSVD-type start computed on a
  seed-specific random 80 % of two "anchor" relations, plus small random noise. The fit itself always uses all the
  data. Restarts therefore differ only in the optimisation path. They are not posterior samples and not resampled data.
- **Matching across restarts.** Community labels are arbitrary, so the communities of each restart are matched to a
  reference fit with the Hungarian algorithm. The score is the cosine between weighted-membership columns stacked over
  all facets, so one matching holds for every facet.

## 2. The question

The aim is to use how much an entity's membership varies across restarts, beside its membership in the reported fit.
Ranks of communities per entity were rejected. An evenly spread entity, e.g. (0.26, 0.25, 0.25, 0.24) in one restart
and (0.24, 0.26, 0.24, 0.26) in another, reshuffles every rank while its membership barely changes (Jensen–Shannon
distance 0.02). A sharp entity that switches community, (0.9, 0.1, 0, 0) → (0.1, 0.9, 0, 0), shows a single rank swap
but a large change (distance 0.61). The measurement therefore uses the membership distributions themselves.

## 3. Proposed measurement

With S restarts matched to the reference, p_i^(s) is entity i's membership vector in restart s, and the average over
restarts is

    p̄_ik = (1/S) Σ_s p_ik^(s).

With entropy in bits, H(p) = −Σ_k p_k log₂ p_k (maximum log₂ K = 2 bits at K = 4), the entropy of the average splits
exactly into two terms:

    H(p̄_i) = (1/S) Σ_s H(p_i^(s))  +  JSD(p_i^(1), …, p_i^(S))
             └ within-fit mixedness ┘   └ seed disagreement ┘

JSD is the generalised Jensen–Shannon divergence with equal weights. The split holds by definition: JSD is the
entropy of the mixture minus the mean entropy.

- **Within-fit mixedness** measures how shared the entity is between communities inside each fit.
- **Seed disagreement** measures how differently the restarts place it.

Interpretation proposed (2 × 2):

| | low mixedness | high mixedness |
|---|---|---|
| **low disagreement** | core member | stable shared entity: restarts agree it lies between communities |
| **high disagreement** | contested: each fit places it firmly, but restarts choose different communities | poorly determined |

For contested entities, a further count: the number of distinct main communities across restarts (2 = switching
between two communities; 3 or more = global instability), with the share of restarts behind each.

Benchmarks: chance, i.e. the same quantities with memberships shuffled among entities of the same facet and tie-count
band; results reported per facet and per tie-count band, because stability depends on both.

**Order of analysis.** Community-level checks come first, because a community that is split or merged in another
restart makes all of its members look unstable. These checks are:
- whether each community has a clear partner in every other restart: the share of its membership mass that lands in
  the partner, and the share of the partner's mass that comes from it;
- whether matchings are transitive over triples of restarts;
- whether restarts fall into "modes", i.e. groups that converge to different, internally consistent solutions.

## 4. What comes from the literature and what is adaptation

| Element | Source | Status |
|---|---|---|
| H(mean) = mean H + JSD | Lin (1991), IEEE Trans. Inf. Theory 37:145 — definition of the generalised JS divergence | literature, exact |
| Reading the two terms as "uncertainty inside each model" vs "disagreement between models" | Houlsby et al. (2011), arXiv 1112.5745 (BALD: predictive entropy minus expected entropy); Depeweg et al. (2018), ICML (aleatoric vs epistemic decomposition) | literature, for Bayesian posterior samples |
| An entity's distribution over communities across many solutions | Peixoto (2021), PRX 11:021003; Riolo & Newman (2020), PRE 101:052306 — per-node marginals over sampled hard partitions (so all their entropy is disagreement) | literature |
| Entities unstable across perturbed runs lie between communities | Gfeller, Chappelier & De Los Rios (2005), PRE 72:056135 — noise added to edge weights | literature; perturbs data, not starts |
| Modes among replicate runs; consensus over modes blurs communities | Jakobsson & Rosenberg (2007, CLUMPP); Kopelman et al. (2015, Clumpak); Behr et al. (2016, pong); Calatayud et al. (2019), PRE 100:052308 | literature |
| Restarts as the ensemble; applying the split to matched weighted memberships; the four labels; the count of main communities | the analyst | adaptation, not validated |

## 5. Empirical context (same corpus, about 2,100 articles; 50 fits per setting = 10 data splits × 5 restarts)

- At K = 4, in both model variants:
  - Within a data split, almost no community is "forced" (a forced community is one whose partner holds less than
    half of its mass, or receives less than half of its mass from it): journals 2 % in one variant, 0 % in every other
    facet.
  - Matching all facets jointly gives the same partner as matching each facet on its own in 100 % of pairs, and
    matchings are transitive over all triples.
  - No modes appear among the 50 fits.
  - Matched communities share 60–77 % of their membership mass (median by facet).
  - Agreement (chance-adjusted 1 − mean JS distance) is 0.55–0.77 by facet, lowest for authors and organisations.
- Between two restarts, 23–24 % of articles change their main community. Articles whose top two memberships differ by
  less than 0.1 change about 2.5 times as often. Yet 68–76 % of all changes concern articles whose gap is ≥ 0.5 in the
  first restart, i.e. the restarts draw community boundaries differently.
- Per-entity standard deviation across 5 restarts (the largest over communities): median 0.04–0.36 by facet;
  90th percentile 0.45–0.55, i.e. a tail of entities that switch between nearly pure memberships.
- At K = 5–9: forced matches appear (within a split at K = 5–6: articles 9–16 % of matched community pairs, fine
  semantic units up to 43 %, journals up to 54 %), and so do small modes (2–3 of 50 fits). Their training loss is within 0.5 % of the best restart, so the loss barely separates them.

## 6. Known caveats

1. Restarts are not posterior samples. The disagreement term measures path dependence of the optimiser (several
   near-equal optima), not uncertainty given the data.
2. The measurement depends on the matching; mismatched communities inflate disagreement.
3. Plug-in estimates from S restarts are biased. By concavity, H of the sample mean under-estimates H of the expected
   membership, so the disagreement term is under-estimated at small S.
4. Stability is not correctness. An entity with a single tie may be perfectly stable because that tie fixes its
   membership.
5. The weighted membership (community weights) is itself a modelling choice.
6. No thresholds for "low" and "high" are set yet.

## 7. Questions for the reviewer

1. Is the decomposition applied correctly, and does the interpretation of its two terms hold when the ensemble
   consists of optimisation restarts rather than posterior draws?
2. Does the "contested" cell support "the entity lies between communities", or could it equally mean that the entity
   is poorly reconstructed? What evidence would separate the two? (Planned: a planted world with known memberships,
   fitted with 20 restarts.)
3. Is matching every restart to one reference adequate, or should all restarts be aligned jointly (as CLUMPP does),
   or should a matching-free alternative be used (e.g. each entity's co-membership with all others)?
4. What benchmarks or thresholds would make "low" and "high" defensible?
5. Is there literature that already does this for mixed-membership models fitted by restarts (NMF, topic models,
   admixture models)?
6. Is anything in the identity, its estimation or its interpretation wrong?
