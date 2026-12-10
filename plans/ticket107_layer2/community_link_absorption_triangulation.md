# Where does a between-community tie pattern go when the core stays diagonal? Absorption into shared memberships at either end of a relation, and the "seesaw" diagnostic — summary for an independent check (version 3)

Status: interpretation and descriptive diagnostic under discussion, not adopted. Version 3 (2026-12-07): version 2
(2026-12-06, revised after an independent review of version 1) plus the results of the checks that needed new fits
(50 no-link worlds, 20 worlds per planted cell, refits from strongly non-diagonal starts, cores held diagonal). Written so that a reviewer (human or language model) can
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
7. New measurements: per-relation totals, the per-entity identity, gradients of the off-diagonal core cells, alignment
   match strength, planted rates with intervals and split by what happened to the community link.
8. Correction: the drop of detection at the strongest planted link (ρ 0.6) in child×article comes from planted
   communities lost by the fit, not from the community link kept in the core (that explanation holds for article×article
   only).

**Changes in version 3.**
1. §6 "Optimisation checks" is new: refits of the real data from random starts, from starts with off-diagonal cells at
   50 %, and with every core held diagonal; planted worlds with cores held diagonal.
2. References and planted rates now come from 50 no-link worlds and 20 worlds per planted cell (Table 4 replaces version 2's Table 2; new Tables 2, 3 and 5).
3. **Revision:** version 2 said the real article×article → article×organisation signal on one community pair was
   matched by no-link worlds. With 50 worlds it is not (§6, real fits); that statement came from 5 worlds.
4. Amendment of change 8 above: over 20 worlds the ρ-0.6 child×article drop comes from both the link kept in the core
   (10 worlds) and lost communities (7 worlds); the 5 worlds of version 2 had all lost a community.
5. γ is now read against 50 no-link worlds and against weak-link worlds; caveats and questions updated.

## 1. Setting

- **Model.** A collective non-negative matrix tri-factorisation fitted to several relation matrices that share entity
  sets ("facets"). Each facet f has one factor matrix U^(f) (rows = entities of f, columns = K communities, K = 4); it is
  shared by every relation the facet takes part in, as in collective matrix factorisation (Singh & Gordon 2008). Each
  relation r between facets a and b has its own full K × K core matrix Z^(r), and its data matrix X^(r) is reconstructed
  as X̂^(r) = U^(a) Z^(r) U^(b)ᵀ. Loss: generalised Kullback–Leibler per relation over the loss cells Ω_r of relational matrix X_r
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

**Two ways to reconstruct crossing ties with a diagonal core.** Suppose relation r = child×article has a community link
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
(1 − x/x̂) × (the other end's loadings times the core) over the loss cells of the relational matrix — cells below the data push the
loading up, cells above push it down — plus, for a child loading, λ times the regulariser's gradient, which pulls the
child's shares towards those of its word-similar children and can favour or oppose a rise of U^(child)_il.

**Two exact properties of a stationary point.** (1) Multiplying Z^(r) by a constant changes only relation r; the
derivative of its generalised KL loss at factor 1 is Σ_Ω x̂ − Σ_Ω x, so at a stationary point

    Σ_{(i,j)∈Ω_r} x̂^(r)_ij  =  Σ_{(i,j)∈Ω_r} x^(r)_ij          (each relation's total is reconstructed)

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
the loss on each relational matrix is convex in that loading; if the other relations' loss rises with the loading at the value r alone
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

*Table 1. Toy. β = community pair reconstruction ratio of {k, l} in version 1's share form (squared error does not reconstruct each relational matrix's
total). "n/a": membership-weighted sums for k ≠ l are zero in that relational matrix, observed and reconstructed; "—": not computed. The toy shows
that the pattern can occur, not that it must.*

## 4. Diagnostic: the seesaw measurement

**Membership-weighted pair attribution.** For relation r and community pair (k, l), with the fitted membership shares p
(row end) and q (column end), over the same cells Ω_r:

    D_r[k,l] = Σ_visible ties x_ij p_ik q_jl            (data)
    R_r[k,l] = Σ_{(i,j)∈Ω_r} x̂_ij p_ik q_jl             (reconstruction)

This is a fuzzy allocation, not an exact decomposition of x̂_ij into core cells: a cell is attributed to (k, l) even when
Z_kl = 0, and p, q come from the same fit. Sensitivity measurement: row-normalised loadings U_ic ÷ Σ_d U_id instead of p, q.

    β_r{k,l} = (R_r[k,l] + R_r[l,k]) ÷ (D_r[k,l] + D_r[l,k])     (community pair reconstruction ratio; 1 = as much as in the data)
    s = min(1 − β_r{k,l}, β_r′{k,l} − 1)                          (seesaw score, for relations r, r′ sharing a facet)

No β when the pair's attributed tie count Σ_ties (p_ik q_jl + p_il q_jk) is below 25. s is positive only when the pair is
under-reconstructed in X_r and over-reconstructed in X_r′; it is computed for every ordered pair of relations sharing a facet (14) and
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
each relational matrix's tie weight on matching numbers after alignment. Planted fits: each facet's fitted communities are matched
to the planted ones by a Hungarian assignment on the cosine between fitted and planted membership columns.

## 5. What comes from the literature and what is adaptation

| Element | Source | Status |
|---|---|---|
| Factor matrices shared across relations that involve the same entity type | Singh & Gordon (2008), KDD, pp. 650–658 | literature |
| Within one relation, core and memberships trade off (U Z Vᵀ = U (V Zᵀ)ᵀ); identifiability needs extra conditions, e.g. pure nodes (Mao, Sarkar & Chakrabarti 2021, JASA 116:1928) or "sufficiently scattered" memberships (Huang & Fu 2019, ICML); partial identifiability of some factor columns (Gillis & Rajkó 2023, SIAM J. Matrix Anal. Appl. 44(1):27–52) | cited works (single-matrix mixed-membership / NMF models) | literature |
| Generalised KL preserves row and column sums at stationary points of two-factor NMF | Ho & Van Dooren (2008), Linear Algebra Appl. 429:1020–1025 | literature; the per-relation and per-entity properties of §3 are the analyst's derivation for the collective model |
| Coupled models with only shared factors miss structure present in one dataset; adding unshared components | Acar et al. (2014), BMC Bioinformatics 15:239 | literature; closest analogue (here the relation-specific structure is a core pattern forced into shared factors) |
| Model families: soft memberships + full core (Airoldi et al. 2008, JMLR 9); soft + diagonal core (Ball, Karrer & Newman 2011, PRE 84:036103; Yang & Leskovec 2013, WSDM) | cited works | literature |
| Absorption at either end; the seesaw as an expected pattern; the score s; the no-link reference; the gradient measure γ (§6) | the analyst | adaptation; checked only in the toy and planted worlds |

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
ρ 0.1: median 0.21 vs 0.38; article×organisation ρ 0.3: 0.39 vs 0.63; 20 worlds) — including relations with a single-relation facet,
where the seesaw cannot show. Real fits' smallest γ against 50 no-link worlds (Table 5):
lower than in every world in article×organisation, article×article and article×journal, lower than in 49 of 50 in
child×article, at the no-link level in parent×child. This fits weak community links or real data being more
heterogeneous than model-generated worlds; the two are not separable with worlds drawn from the model itself.

**Starts.** The production start has off-diagonal core cells at 10 % of the diagonal; in an earlier start test (real
data, K = 13) starts at 5, 10 and 20 % all ended diagonal, while fully random starts kept some off-diagonal weight at a
higher training loss. In planted worlds, fits started at the planted truth (link in the core) keep more of a strong
child×article link (recovery 0.79 vs 0.42 at ρ 0.6) at a lower training loss, so a better full-core solution exists
there that the production start does not reach (Table 3).

**Optimisation checks (new in version 3).** Real data, K = 4, both variants; each check fit is paired with the
production fit of the same data split and seed. Reference for "a different start alone": production fits of the same
split with different seeds (5 seeds, 100 pairs per variant).

| Fits (per variant: 1st / 2nd) | Δ training data loss vs paired production, mean (SE) | Lower than production | Δ held-out existence score | Membership agreement with paired production (min matched cosine, median) | Off-diagonal share at the end |
|---|---|---|---|---|---|
| Production, other seed (reference) | \|Δ\| median 1.0, 95th pct 3.1 / 2.6 | — | SD 0.003 | 0.89 | 0.0000 |
| Every core held diagonal (10 / 10) | +0.39 (0.14) / +0.40 (0.17) | 2/10, 2/10 | −0.001 | 0.98 | 0 by construction |
| Off-diagonal cells start at 50 % (20 / 20) | +2.02 (0.21) / +0.66 (0.15) | 0/20, 2/20 | ±0.0003 | 0.97 | 0.0000 |
| Random start (20 / 20) | +25.3 (2.8) / +35.4 (2.1) | 0/20, 0/20 | −0.013 / −0.015 (SE 0.001) | 0.45 / 0.40 | parent×child 0.16 / 0.28, child×article 0.11 / 0.16, others ≤ 0.09 |

*Table 2. Real data, K = 4; mean training data loss of production fits 1,631 / 1,510. Δ = check fit − paired production
fit. Membership agreement: Hungarian-matched cosine between the two fits' weighted membership columns stacked over all
facets, smallest of the 4 matched pairs, median over fits. Off-diagonal share: share of the reconstructed tie weight in
off-diagonal core parts, median over fits.*

So at K = 4 the diagonal cores are not an artefact of the start: links seeded at 50 % close again; fits held diagonal
reach the production loss and memberships; random starts keep some links open but end at a loss about ten times the
seed-to-seed 95th percentile above production, with lower held-out scores and different memberships. Their remaining
off-diagonal gradients are near zero (≥ −0.03) and their large diagonal gradients sit on diagonal cells at the
positivity floor (closed within-community blocks), so they are other stationary regions, not unfinished runs. Every
off-diagonal γ in the diagonal-held real fits is positive (smallest 0.13).

| Planted world | Δ loss, cores held diagonal − production | Δ loss, truth start − production | Production core recovery | Smallest matched cosine: diagonal / production / truth start |
|---|---|---|---|---|
| No link | −0.2 | −2.1 | — | 0.72–0.76 / 0.72–0.76 / 0.71–0.76 |
| article×article, ρ 0.3 | −0.3 | −2.3 | 0.00–0.43 | same as no link |
| article×article, ρ 0.6 | +0.7 (all 5 > 0) | −2.2 | 0.86–0.99 | same as no link |
| child×article, ρ 0.3 | +0.2 | −5.8 (one world −19.6) | 0.36–0.45 | one world 0.14 / 0.13 / 0.75 |
| child×article, ρ 0.6 | +2.7 (+1.2..+4.7) | −15.4 (−10..−22) | 0.34–0.48 (truth start 0.77–0.81) | 0.18–0.52 / 0.18–0.59 / 0.70–0.73 |

*Table 3. Planted worlds (truth = memberships of a real fit), worlds 1–5, mean over worlds of the training data loss
difference (loss ≈ 1,500); "truth start" = fit started at the planted truth. The no-link row is the reference: the
truth start is about 2 lower everywhere, so only the excess beyond −2.1 is specific to the link.*

Two things follow. In article×article the loss barely tells a community link from mixed memberships: removing a link
that the production fit keeps almost entirely in the core costs 0.7 on ≈ 1,500. In child×article a fit that keeps the
link is about 13 lower beyond the reference, so there the production start misses a clearly better full-core solution;
the real-data starts above are not truth-like, so such a solution cannot be excluded for real data. γ in the planted
fits held diagonal is strongly negative at the planted cells of a strong link (article×article ρ 0.6: median −0.32) but
not of a ρ-0.3 one (+0.02): a positive γ everywhere in the real diagonal fits excludes a suppressed strong link, not a
weak one.

**Planted worlds (truth = memberships of a real fit with diagonal cores; one relation gets a community link on pairs
{1,2} and {3,4}, strength ρ = expected tie weight of block (k, l) ÷ √(block (k, k) × block (l, l)); 20 worlds per cell).**
No-link reference from 50 worlds: pooled 95th percentile 0.032 (bootstrap over worlds, 90 % range 0.031–0.034; 4,140
scores); family-wise value (95th percentile over worlds of each world's largest score) 0.083; per relation pair 0.005 to
0.054.

| Carrier → relation read | Planted pairs above, ρ 0.1 / 0.3 / 0.6 (of 40; Wilson 95 %) | Other pairs above (of ≈ 80) | Worlds by outcome, ρ 0.1 / 0.3 / 0.6 (absorbed, communities kept · community lost · kept in core) |
|---|---|---|---|
| child×article → parent×child | 40 (0.91–1.00) / 39 (0.87–1.00) / 18 (0.31–0.60) | 7 / 11 / 13 | 20·0·0 / 19·1·0 / 3·7·10 |
| child×article → article×article | 37 (0.80–0.97) / 39 (0.87–1.00) / 21 (0.37–0.67) | 16 / 14 / 16 | as above |
| child×article → article×organisation | 23 (0.42–0.71) / 35 (0.74–0.95) / 14 (0.22–0.50) | 1 / 2 / 9 | as above |
| child×article → article×journal | 11 / 6 / 8 | 0 / 1 / 3 | as above |
| article×article → article×organisation | 31 (0.62–0.88) / 37 (0.80–0.97) / 14 (0.22–0.50) | 9 / 14 / 11 | 20·0·0 / 16·0·4 / 0·0·20 |
| article×article → article×journal | 11 / 11 / 7 | 2 / 2 / 3 | as above |
| article×article → child×article | 0 / 0 / 0 | 0 | as above |
| parent×child → child×article | 0 / 24 (0.45–0.74) / 36 (0.77–0.96) | 0 / 0 / 0 | 20·0·0 / 19·1·0 / 18·2·0 |
| article×organisation → any | 0 / 0 / 0 | 0 | 20·0·0 throughout |
| article×journal → any | 0–11 / 0–3 / 0–1 | 0–4 | 20·0·0 throughout |

*Table 4. Truth = memberships of a real fit. Seesaw scores above the no-link pooled 95th percentile: planted pairs
(40 = 20 worlds × 2 pairs) and the 4 other pairs (about 80; a few fall below the minimum attributed tie count). Wilson
intervals treat scores as independent; bootstrap-over-worlds intervals are close to them here. Outcome of each world:
"kept in core" = fitted off-diagonal share of the carrier ≥ half the planted share; else "community lost" = a planted
community matched at cosine < 0.5 (no-link worlds 0.72–0.76); else "absorbed, communities kept". With row-normalised
loadings instead of membership shares the rates change by at most 6 of 40.*

Read as support for the interpretation: when a community link is absorbed and the planted communities survive, a
child×article link leaves seesaws toward parent×child (78 of 78 scores at ρ 0.1–0.3) and article×article (75 of 78),
and an article×article link toward article×organisation (61 of 72); links in relations with a single-relation facet
(organisations) leave none. Against it, or unexplained: an article×article link never leaves one toward child×article;
and in link worlds the non-planted pairs of the same relation pair also exceed the reference at up to 20 % (5 %
expected), so the measurement locates the relation pair more sharply than the community pair. *[2026-12-09 correction, RL-527: wrong baseline. The pooled line is 5 % only on average over cells; per (relation pair, dimension pair) cell its no-link rate is 0–80 %. Against the same cells in no-link worlds, non-planted pairs exceed at their own no-link rates (observed 7, 11, 16, 14, 9, 14 vs expected 6.0, 6.0, 16, 16, 8.9, 9.7); statement withdrawn.]*

**Real fits (50 per variant).** No child×article seesaw: the median over fits of each fit's largest child×article score
toward parent×child (0.023) and toward article×article (0.025) is below the corresponding largest score of 47 and 50
of the 50 no-link worlds. Article×article → article×organisation: 56 of 300 scores above the pooled reference,
47 above this relation pair's own reference, 24 above the family-wise reference; 21 of 50 fits have their largest score
above the family-wise reference (2.5 expected without a link). 42 of the 56 are on one community pair {1, 2}, high in all
10 data splits. On that pair article×article reconstructs 0.81 of the attributed tie weight (no-link worlds median 1.02,
5th percentile 0.85) and article×organisation 1.08 (worlds 95th percentile 1.055); its score (median 0.071) is above the
same pair's score in all 50 no-link worlds, and the real median of each fit's largest score in this relation pair (0.078)
is reached by 1 of 50 worlds. **This revises version 2**, which called the pattern matched by no-link worlds on the
evidence of 5 worlds. Size: between the planted-pair scores of a ρ-0.1 and a ρ-0.3 article×article link (medians 0.051
and 0.073); the article×article under-reconstruction (0.81) and γ (Table 5) are weaker than at ρ 0.1. In a second variant
(authors as a facet; no planted calibration) author×article → author×organisation: 35 of 300 above with membership
shares but 6 with row-normalised loadings, none above the family-wise reference — the attribution changes the measurement.
Alignment match strength ≥ 0.99999 in every relation and fit.

| Relation | Real fits: median of each fit's smallest off-diagonal γ | No-link worlds: median [5th pct] of the same | Worlds at or below the real value | Carrier worlds, ρ 0.1 / 0.3 |
|---|---|---|---|---|
| article×organisation | 0.480 | 0.610 [0.575] | 0 of 50 | 0.477 / 0.343 |
| article×article | 0.593 | 0.725 [0.677] | 0 of 50 | 0.406 / −0.001 |
| article×journal | 0.214 | 0.298 [0.223] | 0 of 50 | 0.235 / 0.163 |
| child×article | 0.164 | 0.223 [0.182] | 1 of 50 | 0.050 / −0.006 |
| parent×child | 0.455 | 0.439 [0.427] | 49 of 50 | 0.367 / 0.275 |

*Table 5. Off-diagonal core gradient γ_kl = 1 − H_kl ÷ G_kl (§6 above) in the variant with planted calibration; per fit
the smallest of the 12 off-diagonal cells of the relation. "Carrier worlds": worlds with a link of strength ρ planted in
that relation (median over 20).*

## 7. Known caveats

1. The toy uses squared error, equal relation weights, K = 2, identical loadings within groups and hand-set values. The
   mechanism is argued, not derived for the production loss; the exact statements are the two stationary-point
   properties and the narrow one-loading form of (ii).
2. In planted worlds a better full-core solution exists that the production start does not reach (truth-started fits,
   child×article). In real fits every off-diagonal gradient is positive, links seeded at 50 % close and random starts end
   worse; this shows that the starts tried find no better full-core solution, not that none exists.
3. Many entities change together in a fit (all loadings move every step; shared core cells and column factors; the
   regulariser couples similar children); the per-entity description simplifies this.
4. The attribution uses the fitted shares, which are shaped by the absorption; the second-variant signal depends on the
   attribution (shares vs row-normalised loadings).
5. A seesaw can arise without any community link; the references come from worlds generated by the model's own form
   (no misspecification), so exceeding them shows structure the K = 4 model with diagonal cores does not produce, which
   may be a community link or something the model does not represent.
6. The over-reconstruction is uneven across the other relations: an article×article community link left no seesaw toward
   child×article in any planted world. Unexplained.
7. For relations with a single-relation facet the seesaw cannot work; the gradient measure γ separates planted from other
   cells there and is now read against 50 no-link worlds and weak-link worlds, but it is also lowered by
   misspecification.
8. In article×article the training loss barely distinguishes a community link from mixed memberships (Table 3), so
   "absorbed" there may be close to an equivalent description rather than a loss of fit.

## 8. Questions for the reviewer

1. Are the two stationary-point properties in §3 right for this model (generalised KL, per-relation cores, a
   regulariser on scale-free membership shares with column factors computed without gradient, clamping at 1e-7)?
2. Given that entity-level offsets between relations always exist, is reading their concentration on one community pair
   against no-link worlds the right test, or is there a better reference (e.g. a permutation of community labels within
   a fit, or worlds that include misspecification)?
3. Is γ (§6) a sensible score-test-like measure of whether a fit "wants" a community link, and how should it be
   calibrated given that real data are more heterogeneous than model-generated worlds?
4. Do the optimisation checks (Tables 2 and 3) answer the first review's question whether the diagonal cores are a
   start artefact? What further check would separate a weak community link from misspecification for the
   article×article pattern on pair {1, 2} (e.g. no-link worlds generated at a larger K and fitted at K = 4, a measurement at
   K = 6, or a content inspection of the two communities)?
5. Is anything in the revised argument, the diagnostic or its interpretation wrong?
