# Where does a between-community tie pattern go when the core stays diagonal? Absorption into shared memberships at either end of a relation, and the "seesaw" diagnostic — summary for an independent check (version 2)

Status: interpretation and descriptive diagnostic under discussion, not adopted. Version 2 (2026-12-06), revised after
an independent review of version 1; checks that need new fits (more simulated worlds, refits from strongly non-diagonal
starts, cores held diagonal) are running and will be added. Written so that a reviewer (human or language model) can
check the argument without access to the project. Please check the reasoning, not only the arithmetic.

## 0. What changed from version 1

1. The identity in §2 is stated for a relation taken alone; in the collective model it is free only for a facet that
   takes part in no other relation.
2. The gradient of a child loading now includes the regulariser's term.
3. Two exact properties of a stationary point are added (§3); they replace version 1's remark that generalised KL
   preserves row and column sums, which holds for two-factor NMF, not relation by relation here.
4. "The absorption is split by side-effect cost" and "each loading stops short of what the carrier needs" are now
   hypotheses, with the narrow form of the second that does hold; the seesaw is a possible outcome, not a consequence.
5. β is now a ratio of absolute amounts (version 1: a ratio of shares of two different totals); pairs with too few
   attributed ties get no β.
6. The attribution of ties to community pairs is named for what it is (membership-weighted, not an exact decomposition)
   and read a second way (row-normalised loadings).
7. New readings: per-relation totals, the per-entity identity, gradients of the off-diagonal core cells, alignment
   match strength, planted rates with intervals and split by what happened to the community link.
8. Correction: the drop of detection at the strongest planted link (ρ 0.6) in child×article comes from planted
   communities lost by the fit, not from the community link kept in the core (that explanation holds for article×article
   only).

## 1. Setting

- **Model.** A collective non-negative matrix tri-factorisation fitted to several relation matrices that share entity
  sets ("facets"). Each facet f has one factor matrix U^(f) (rows = entities of f, columns = K communities, K = 4); it is
  shared by every relation the facet takes part in, as in collective matrix factorisation (Singh & Gordon 2008). Each
  relation r between facets a and b has its own full K × K core matrix Z^(r), and its data matrix X^(r) is reconstructed
  as X̂^(r) = U^(a) Z^(r) U^(b)ᵀ. Loss: generalised Kullback–Leibler per relation over the relation's loss cells Ω_r
  (observed rows × all columns, minus held-out cells and, for article×article, the diagonal); training loss
  𝓛 = Σ_r w_r loss_r + λ × R_child, with fixed relation weights w_r and R_child a regulariser on one facet (below).
  Optimiser: Adam on all factor and core matrices at once, every step using the gradient of the whole 𝓛; after each
  step every cell is clamped at 1e-7. Start: a truncated-SVD start in which every core matrix has off-diagonal cells at
  10 % of its diagonal (so the core is not diagonal at the start). Rows of factor matrices have no sum constraint.
- **Facets and relations of the variant studied.** Facets: fine semantic units ("children", word-set units), coarse
  semantic units ("parents"), articles, organisations, journals. Relations: parent×child, child×article,
  article×organisation, article×article (articles sharing an author), article×journal. Parents, organisations and
  journals each take part in one relation only ("single-relation facets"); children take part in two; articles in four.
  The regulariser acts on children only: it pulls the membership shares of children with a non-zero word similarity
  towards each other (ratio form: weighted mean squared difference of their shares ÷ spread of shares).
- **Terms.** A **tie** is a non-zero data cell x_ij. The **reconstructed tie weight** of a cell is x̂_ij. The
  **loading** of entity i of facet f on community c is the cell U^(f)_ic. A **community link** is an off-diagonal core
  cell Z^(r)_kl (k ≠ l): in relation r, members of community k on facet a's side tie to members of community l on facet
  b's side. **Membership shares** of entity i are p_ic = U^(f)_ic v_c ÷ Σ_d U^(f)_id v_d, where the column factor
  v_c = (Σ_{r∋f} ‖U^(g_r) Z^(r)[c,:]ᵀ‖²)^½ is the same for every entity of f (g_r = r's other facet; Z^(r) written with f
  as rows; computed without gradient inside the regulariser). The **main community** of an entity is its largest share;
  a **k-child** is a child whose main community is k (likewise k-article, l-article, …).
- **Corpus.** About 2,100 articles; fits used here: 10 data splits (hold-out groups) × 5 restarts per variant.

## 2. The question

Can the model tell a between-community tie pattern (a community link in some relation) apart from entities with mixed
memberships? For a relation taken alone it cannot in general: U^(a) Z U^(b)ᵀ = U^(a) I (U^(b) Zᵀ)ᵀ, so any non-negative
core can be moved into one end's factor matrix without changing a single reconstructed value. In the collective model the
factor matrices are shared, so this move is free only if that facet takes part in no other relation; otherwise it changes
the reconstruction of the facet's other relations. In the fitted models all core matrices come out diagonal (off-diagonal
share of reconstructed tie weight 0.000), although the start has off-diagonal cells. A planted test (synthetic data with
known community links, fitted with the production settings) showed that community links planted in a relation with a
single-relation facet are never kept in the core, and links in other relations are kept only partly or when strong. The
question is where the tie pattern goes otherwise, and whether that leaves a trace that can be read in real fits.

## 3. Proposed interpretation ("absorption at either end", "seesaw")

**Two ways to rebuild crossing ties with a diagonal core.** Suppose relation r = child×article has a community link
from k to l in the data: k-children also tie to l-articles; no other relation has a community link between k and l.
With a diagonal core, the reconstructed tie weight of the cell (k-child i, l-article j) is

    x̂_ij = U^(child)_ik Z^(r)_kk U^(article)_jk  +  U^(child)_il Z^(r)_ll U^(article)_jl  +  Σ_{c≠k,l} U^(child)_ic Z^(r)_cc U^(article)_jc
           └ through k: needs the l-article's ┘   └ through l: needs the k-child's ┘      └ communities main for neither, small ┘
             loading on k                            loading on l

The first term becomes sizeable only if U^(article)_jk is raised (absorption in the article factor matrix); the second
only if U^(child)_il is raised (absorption in the children's factor matrix). A full core would instead use the term
U^(child)_ik Z^(r)_kl U^(article)_jl, which needs neither.

**Side-effects.** A loading enters every relation of its facet. U^(child)_il also enters parent×child, where it puts
reconstructed tie weight on cells of k-children with l-parents; U^(article)_jk also enters article×journal,
article×organisation and article×article, putting reconstructed tie weight on cells of l-articles with k-journals,
k-organisations and k-articles. In none of these cells do the data have ties.

**Balance.** The gradient with respect to a loading is the w_r-weighted sum over the facet's relations of
(1 − x/x̂) × (the other end's loadings times the core) over the relation's loss cells — cells below the data push the
loading up, cells above push it down — plus, for a child loading, λ times the regulariser's gradient, which pulls the
child's shares towards those of its word-similar children and can favour or oppose a rise of U^(child)_il.

**Two exact properties of a stationary point.** (1) Multiplying Z^(r) by a constant changes only relation r; the
derivative of its generalised KL loss at factor 1 is Σ_Ω x̂ − Σ_Ω x, so at a stationary point

    Σ_{(i,j)∈Ω_r} x̂^(r)_ij  =  Σ_{(i,j)∈Ω_r} x^(r)_ij          (each relation's total is rebuilt)

(2) Multiplying entity i's row of U^(f) by a constant changes the loss by the w_r-weighted sum of i's residual tie totals;
the regulariser adds nothing (shares are unchanged when a row is rescaled; v_c is computed without gradient). So

    Σ_{r∋f} w_r ( Σ_j x̂^(r)_ij − Σ_j x^(r)_ij ) = 0          (sums over i's cells in Ω_r: its row or its column)

For an entity in two relations (children), a deficit in one relation is an excess in the other, in the ratio of the
relation weights, at every stationary point and with or without a community link. Offsets between relations therefore
always exist at the level of entities' tie totals.

**What follows and what does not.** It follows from the model that moving a relation-specific pattern into a shared
factor matrix changes the reconstruction of the facet's other relations. It does not follow (version 1 claimed it) that
(i) the absorption is split between the two factor matrices by what each costs in its facet's other relations — a
plausible influence, but the split also depends on those relations' data, the cores, the other ends' loadings, the
regulariser and the optimisation path — or that (ii) each loading stops short of what r alone would need. Only a narrow
form of (ii) holds: with all other parameters fixed, x̂ is linear in one loading and generalised KL is convex in x̂, so
each relation's loss is convex in that loading; if the other relations' loss rises with the loading at the value r alone
would choose, the best value for the whole loss is lower.

**The seesaw — a possible outcome.** If (ii) holds and the side-effects are not offset elsewhere, r gives the community
pair {k, l} less reconstructed tie weight than its data, and each other relation of an absorbing facet gives the pair
more. Given property (2), the question is not whether relations offset each other (they always do at entity level) but
whether the offsets concentrate on one community pair beyond what fits of worlds without community links show. If one
facet of the relation takes part in no other relation, absorption there has no side-effect, is exact and free, and
leaves no trace anywhere.

**Toy (expected data, no noise; K = 2; groups fixed by construction; loadings set by hand; diagonal cores by
non-negative least squares; squared error and equal relation weights — not the production loss).** 10 k-children and 10
l-children, 10 k-articles and 10 l-articles, 2 k-parents and 2 l-parents, 2 k-journals and 2 l-journals. Each k-child has
8 of its 10 ties to k-articles and 2 to l-articles; l-children tie only to l-articles; every child ties to both parents
of its own group; every article to both journals of its own group. η_child = each k-child's loading on l (row
(1 − η_child, η_child)); η_article = each l-article's loading on k.

| Setting | η_child | η_article | Summed loss | β child×article | β parent×child | β article×journal |
|---|---|---|---|---|---|---|
| articles in child×article only: best | 0 | 0.25 | 0 | 1.00 | n/a | — |
| articles also in article×journal: best | 0.110 | 0.085 | 0.43 | 0.96 | 1.79 | 1.84 |
| same, children only (best η_child) | 0.168 | 0 | 0.65 | 0.93 | 1.69 | n/a |
| same, articles only (best η_article) | 0 | 0.167 | 0.97 | — | — | — |
| full core instead (Z_kl = 0.2) | 0 | 0 | 0 | 1 | 1 | 1 |

*Table 1. Toy. β = pair rebuild ratio of {k, l} in version 1's share form (squared error does not rebuild each relation's
total). "n/a": no between-community tie weight in that relation, data or reconstruction; "—": not computed. The toy shows
that the pattern can occur, not that it must.*

## 4. Diagnostic: the seesaw reading

**Membership-weighted pair attribution.** For relation r and community pair (k, l), with the fitted membership shares p
(row end) and q (column end), over the same cells Ω_r:

    D_r[k,l] = Σ_visible ties x_ij p_ik q_jl            (data)
    R_r[k,l] = Σ_{(i,j)∈Ω_r} x̂_ij p_ik q_jl             (reconstruction)

This is a fuzzy allocation, not an exact decomposition of x̂_ij into core cells: a cell is attributed to (k, l) even when
Z_kl = 0, and p, q come from the same fit. Sensitivity reading: row-normalised loadings U_ic ÷ Σ_d U_id instead of p, q.

    β_r{k,l} = (R_r[k,l] + R_r[l,k]) ÷ (D_r[k,l] + D_r[l,k])     (pair rebuild ratio; 1 = as much as in the data)
    s = min(1 − β_r{k,l}, β_r′{k,l} − 1)                          (seesaw score, for relations r, r′ sharing a facet)

No β when the pair's attributed tie count Σ_ties (p_ik q_jl + p_il q_jk) is below 25. s is positive only when the pair is
under-rebuilt in r and over-rebuilt in r′; it is computed for every ordered pair of relations sharing a facet (14) and
every community pair (6): 84 scores per fit. Version 1 used shares of each total (β_share = β × T_X ÷ T_X̂); by property
(1) the two agree at a stationary point.

**No-link reference.** Planted worlds without any community link (true cores diagonal; ties drawn as Poisson counts from
true memberships and cores at the real data's sizes, missing rows and hold-out rules; fitted with production settings).
Pooled 95th percentile of their scores, with a bootstrap over whole worlds; a per-relation-pair 95th percentile; and a
family-wise value, the 95th percentile over worlds of each world's largest score. With 5 worlds this is an exploratory
reference, not a calibrated threshold; 50 worlds are being fitted.

**Community numbering.** Real fits: within each fit, every facet's numbering is aligned to the articles' by a
one-to-one (Hungarian) assignment maximising the tie weight on matching numbers along a chain of relations (children via
child×article, parents via parent×child, the social facets via their relations to articles); match strength = share of
each relation's tie weight on matching numbers after alignment. Planted fits: each facet's fitted communities are matched
to the planted ones by a Hungarian assignment on the cosine between fitted and planted membership columns.

## 5. What comes from the literature and what is adaptation

| Element | Source | Status |
|---|---|---|
| Factor matrices shared across relations that involve the same entity type | Singh & Gordon (2008), KDD, pp. 650–658 | literature |
| Within one relation, core and memberships trade off (U Z Vᵀ = U (V Zᵀ)ᵀ); identifiability needs extra conditions, e.g. pure nodes (Mao, Sarkar & Chakrabarti 2021, JASA 116:1928) or "sufficiently scattered" memberships (Huang & Fu 2019, ICML); partial identifiability of some factor columns (Gillis & Rajkó 2023, SIAM J. Matrix Anal. Appl. 44(1):27–52) | cited works (single-matrix mixed-membership / NMF models) | literature |
| Generalised KL preserves row and column sums at stationary points of two-factor NMF | Ho & Van Dooren (2008), Linear Algebra Appl. 429:1020–1025 | literature; the per-relation and per-entity properties of §3 are the analyst's derivation for the collective model |
| Coupled models with only shared factors miss structure present in one dataset; adding unshared components | Acar et al. (2014), BMC Bioinformatics 15:239 | literature; closest analogue (here the relation-specific structure is a core pattern forced into shared factors) |
| Model families: soft memberships + full core (Airoldi et al. 2008, JMLR 9); soft + diagonal core (Ball, Karrer & Newman 2011, PRE 84:036103; Yang & Leskovec 2013, WSDM) | cited works | literature |
| Absorption at either end; the seesaw as an expected pattern; the score s; the no-link reference; the gradient reading γ (§6) | the analyst | adaptation; checked only in the toy and planted worlds |

## 6. Empirical context

**Stationarity checks on the real fits (50 per variant, K = 4).** Property (1): total reconstructed ÷ total data tie
weight per relation 0.987–1.007 (planted worlds with realistic memberships 0.995–1.005; with synthetic memberships up to
1.058, slower convergence), so β and version 1's β_share differ by at most 1.3 % on real fits and the seesaw score by at
most 0.018. Property (2): each entity's relation-weighted residual summed over its relations is 0.07–0.4 % of its weighted
data total (median over entities, then over fits), while its residual within one relation is 10–60 %.

**Off-diagonal core gradients.** For core cell (k, l) the derivative of w_r loss_r is w_r (G_kl − H_kl) with
G_kl = Σ_Ω a_ik b_jl and H_kl = Σ_visible (x_ij ÷ x̂_ij) a_ik b_jl (a, b = the two factor matrices); γ_kl = 1 − H_kl ÷ G_kl
is scale-free (γ < 0: raising Z_kl lowers the loss; H ÷ G is the mean data-to-reconstruction ratio over the cells a
community link k → l would feed, weighted by a_ik b_jl). Real fits: every off-diagonal γ positive in every relation and
fit (smallest 0.08, child×article); diagonal |γ| ≤ 0.06. So the diagonal solutions are local optima in which every
community link would raise the loss. Planted worlds: where a link is partly kept in the core, γ ≈ 0 at its cells; where
it is absorbed, γ at the planted cells is positive but lower than at the other off-diagonal cells (e.g. child×article
ρ 0.1: median 0.19 vs 0.38; article×organisation ρ 0.3: 0.39 vs 0.63) — including relations with a single-relation facet,
where the seesaw cannot show. Real fits' smallest γ is lower than in the 5 no-link worlds in four of five relations
(e.g. child×article median 0.16 vs 0.20–0.26), which fits weak community links or real data being more heterogeneous
than model-generated worlds; not separable yet.

**Starts.** The production start has off-diagonal core cells at 10 % of the diagonal; in an earlier start test (real
data, K = 13) starts at 5, 10 and 20 % all ended diagonal, while fully random starts kept some off-diagonal weight at a
higher training loss. In planted worlds, fits started at the planted truth (link in the core) keep more of a strong
child×article link (recovery 0.79 vs 0.42 at ρ 0.6) at a lower training loss (about 13 lower on ≈ 1,600, beyond the
difference without a link), so a better full-core solution exists there that the production start does not reach.

**Planted worlds (truth = memberships of a real fit with diagonal cores; one relation gets a community link on pairs
{1,2} and {3,4}, strength ρ = expected tie weight of block (k, l) ÷ √(block (k, k) × block (l, l)); 5 worlds per cell).**
No-link reference, pooled 95th percentile 0.036 (bootstrap over worlds, 90 % range 0.034–0.038; 414 scores); family-wise
value from 5 worlds 0.100 (too few worlds to use).

| Carrier → relation read | Planted pairs above, ρ 0.1 / 0.3 / 0.6 (Wilson 95 %) | Other pairs above | Absorbed, communities kept | Community lost | Kept in core |
|---|---|---|---|---|---|
| child×article → parent×child | 10/10 (0.72–1.00) / 9/10 (0.60–0.98) / 2/10 (0.06–0.51) | 0/20 / 1/20 / 6/20 | 10/10 / 8/8 / 1/2 | — / 1/2 / 1/8 | — |
| child×article → article×article | 8/10 (0.49–0.94) / 9/10 (0.60–0.98) / 4/10 (0.17–0.69) | 3/19 / 2/19 / 7/20 | 8/10 / 8/8 / 1/2 | — / 1/2 / 3/8 | — |
| child×article → article×organisation | 5/10 / 8/10 / 3/10 | 0/20 / 0/20 / 4/20 | 5/10 / 7/8 / 0/2 | — / 1/2 / 3/8 | — |
| child×article → article×journal | 5/10 / 3/10 / 1/10 | 0/20 / 0/20 / 1/20 | 5/10 / 3/8 / 0/2 | — / 0/2 / 1/8 | — |
| article×article → article×organisation | 8/10 (0.49–0.94) / 10/10 (0.72–1.00) / 0/10 (0.00–0.28) | 3/19 / 4/20 / 3/20 | 8/10 / 10/10 / — | — | — / — / 0/10 |
| article×article → article×journal | 4/10 / 5/10 / 2/10 | 0/19 / 0/20 / 0/20 | 4/10 / 5/10 / — | — | — / — / 2/10 |
| article×article → child×article | 0/10 / 0/10 / 0/10 | 0 | 0/10 / 0/10 / — | — | — / — / 0/10 |
| parent×child → child×article | 0/10 / 2/10 / 8/10 (0.49–0.94) | 0/20 | 0/10 / 2/8 / 8/8 | — / 0/2 / 0/2 | — |
| article×organisation, article×journal → any | 0–3/10 | 0–1/20 | — | — | — |

*Table 2. Truth = memberships of a real fit. Seesaw scores above the no-link pooled 95th percentile: planted pairs (10 =
5 worlds × 2 pairs) and the 4 other pairs (≈ 20; a few pairs fall below the minimum attributed tie count); Wilson
intervals treat scores as independent (bootstrap-over-worlds intervals are wider). Split of the planted-pair scores by
what happened in the fit: "kept in core" = fitted off-diagonal share of the carrier ≥ half the planted share; else
"community lost" = a planted community matched at cosine < 0.5 (no-link worlds: 0.72–0.76); else "absorbed, communities
kept". In child×article the core keeps about 0.4 of the planted share at ρ 0.3 and at ρ 0.6 alike, so the drop at ρ 0.6
comes from lost communities (8 of 10 scores), not from the core.*

Read as support for the interpretation: when a community link is absorbed and the planted communities survive, a
child×article link leaves seesaws toward parent×child (18 of 18 scores at ρ 0.1–0.3) and article×article (16 of 18), and
an article×article link toward article×organisation (18 of 20); links in relations with a single-relation facet leave
none. Against it, or unexplained: an article×article link never leaves one toward child×article.

**Real fits (50 per variant).** No child×article seesaw above the reference (0 of 1,200 scores in the variant studied;
largest 0.033). Article×article → article×organisation: 56 of 300 scores above (51 with row-normalised loadings),
42 of them on one community pair; no-link worlds built from the same real fits under-rebuild that pair in article×article
in 4 of 5 worlds by about the same amount, so it is not specific to a community link. In a second variant (authors as a
facet; no planted calibration) author×article → author×organisation: 27 of 300 above with membership shares but 5 of 300
with row-normalised loadings — the attribution changes the reading. Alignment match strength ≥ 0.99999 in every relation
and fit (with diagonal cores nearly all tie weight falls on matching numbers).

**Pending (fits running).** 50 no-link worlds (per-relation-pair and family-wise references); 20 worlds per planted cell;
real fits at K = 4 from random starts and from starts with off-diagonal cells at 50 %; fits with every core held diagonal
(real and planted) to measure what the off-diagonal freedom buys.

## 7. Known caveats

1. The toy uses squared error, equal relation weights, K = 2, identical loadings within groups and hand-set values. The
   mechanism is argued, not derived for the production loss; the exact statements are the two stationary-point
   properties and the narrow one-loading form of (ii).
2. In planted worlds a better full-core solution exists that the production start does not reach (truth-started fits);
   in real fits every off-diagonal gradient is positive, which shows a local optimum, not that no better full-core
   solution exists.
3. Many entities change together in a fit (all loadings move every step; shared core cells and column factors; the
   regulariser couples similar children); the per-entity description simplifies this.
4. The attribution uses the fitted shares, which are shaped by the absorption; the second-variant signal depends on the
   attribution (shares vs row-normalised loadings).
5. A seesaw can arise without any community link; the reference pools relation pairs with different noise, comes from 5
   worlds per truth, and the worlds come from the model's own form (no misspecification).
6. The over-rebuilding is uneven across the other relations: an article×article community link left no seesaw toward
   child×article in any planted world. Unexplained.
7. For relations with a single-relation facet the seesaw cannot work; the gradient reading γ separates planted from other
   cells there, but has no calibration yet and is also lowered by misspecification.

## 8. Questions for the reviewer

1. Are the two stationary-point properties in §3 right for this model (generalised KL, per-relation cores, a
   regulariser on scale-free membership shares with column factors computed without gradient, clamping at 1e-7)?
2. Given that entity-level offsets between relations always exist, is reading their concentration on one community pair
   against no-link worlds the right test, or is there a better reference (e.g. a permutation of community labels within
   a fit, or worlds that include misspecification)?
3. Is γ (§6) a sensible score-test-like reading of whether a fit "wants" a community link, and how should it be
   calibrated given that real data are more heterogeneous than model-generated worlds?
4. Is the design of the pending fits (random and 50 % off-diagonal starts at K = 4; cores held diagonal; 50 no-link
   worlds; 20 worlds per planted cell) adequate to answer the points of the first review?
5. Is anything in the revised argument, the diagnostic or its interpretation wrong?
