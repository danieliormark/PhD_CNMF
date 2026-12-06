# Where does a between-community tie pattern go when the core stays diagonal? Absorption into shared memberships at either end of a relation, and the "seesaw" diagnostic — summary for an independent check

Status: interpretation and descriptive diagnostic under discussion, not adopted (2026-12-06). Written so that another
reviewer (human or language model) can check the argument without access to the project. Please check the reasoning,
not only the arithmetic.

## 1. Setting

- **Model.** A collective non-negative matrix tri-factorisation fitted to several relation matrices that share entity
  sets ("facets"). Each facet f has one factor matrix U^(f) (rows = entities of f, columns = K communities, K = 4); it is
  shared by every relation the facet takes part in, as in collective matrix factorisation (Singh & Gordon 2008). Each
  relation r between facets a and b has its own full K × K core matrix Z^(r), and its data matrix X^(r) is reconstructed
  as X̂^(r) = U^(a) Z^(r) U^(b)ᵀ. Loss: generalised Kullback–Leibler per relation; training loss
  𝓛 = Σ_r w_r loss_r + λ × (a regulariser on one facet, below), with fixed relation weights w_r. Optimiser: Adam on all
  factor and core matrices at once, every step using the gradient of the whole 𝓛; after each step every cell is clamped
  at 1e-7 (non-negativity). Rows of factor matrices have no sum constraint.
- **Facets and relations of the variant studied.** Facets: fine semantic units ("children", word-set units), coarse
  semantic units ("parents"), articles, organisations, journals. Relations: parent×child, child×article,
  article×organisation, article×article (articles sharing an author), article×journal. Parents, organisations and
  journals each take part in one relation only ("single-relation facets"); children take part in two; articles in four.
  The regulariser acts on children only: it pulls the membership shares of children with a non-zero word similarity
  towards each other (ratio form: weighted mean squared difference of their shares ÷ spread of shares).
- **Terms.** A **tie** is a non-zero data cell x_ij. The **reconstructed tie weight** of a cell is x̂_ij. The
  **loading** of entity i of facet f on community c is the cell U^(f)_ic. A **community link** is an off-diagonal core
  cell Z^(r)_kl (k ≠ l): in relation r, members of community k on facet a's side tie to members of community l on facet
  b's side. **Membership shares** of entity i are
  p_ic = U^(f)_ic v_c ÷ Σ_d U^(f)_id v_d, where the column factor v_c = (Σ_{r∋f} ‖U^(g_r) Z^(r)[c,:]ᵀ‖²)^½ is the same for
  every entity of f (g_r = r's other facet; Z^(r) written with f as rows). The **main community** of an entity is its
  largest share; a **k-child** is a child whose main community is k (likewise k-article, l-article, …).
- **Corpus.** About 2,100 articles; the fits used here: 10 data splits (hold-out groups) × 5 restarts.

## 2. The question

Can the model tell a between-community tie pattern (a community link in some relation) apart from entities with mixed
memberships? Within one relation it cannot in general: U^(a) Z U^(b)ᵀ = U^(a) I (U^(b) Zᵀ)ᵀ, so any non-negative core can
be moved into one facet's factor matrix without changing a single reconstructed value. In the fitted models all core
matrices come out diagonal (off-diagonal share of reconstructed tie weight 0.000). A planted test (synthetic data with
known community links, fitted with the production settings) showed that community links planted in a relation with a
single-relation facet are never kept in the core, and links in other relations are kept only when strong. The question
here is where the tie pattern goes otherwise, and whether that leaves a trace that can be read in real fits.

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
(1 − x/x̂) × (the other end's loadings times the core) over the relation's cells: cells below the data push the loading up,
cells above push it down. For U^(article)_jk, child×article pushes up and the other three article relations push down;
for U^(child)_il, child×article pushes up and parent×child pushes down. Claimed consequences at the balance point:
(i) the absorption is split between the two factor matrices according to what each costs in its facet's other relations
(how many, how large, their weights); (ii) each loading stops short of what child×article alone would need.

**The seesaw.** From (ii), child×article gives the community pair {k, l} less reconstructed tie weight than its data;
from the side-effects, each other relation of an absorbing facet gives the pair more than its data. One relation low,
the others high. If one facet of the relation takes part in no other relation, absorption there has no side-effect, is
exact and free (the identity above), and leaves no trace anywhere.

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

*Table 1. β = pair rebuild ratio of {k, l} (defined in §4). "n/a": no between-community tie weight in that relation,
data or reconstruction; "—": not computed.*

## 4. Diagnostic: the seesaw reading

For relation r, community pair (k, l), using the fitted membership shares p (row end) and q (column end):

    D̃_r[k,l] = Σ_visible ties x_ij p_ik q_jl ÷ Σ x_ij          (data)
    R̃_r[k,l] = Σ_cells the loss sees x̂_ij p_ik q_jl ÷ Σ x̂_ij     (reconstruction)
    β_r{k,l} = (R̃_r[k,l] + R̃_r[l,k]) ÷ (D̃_r[k,l] + D̃_r[l,k])    (pair rebuild ratio; 1 = rebuilt as in the data)
    s = min(1 − β_r{k,l}, β_r′{k,l} − 1)                          (seesaw score, for relations r, r′ sharing a facet)

s is positive only when the pair is under-rebuilt in r and over-rebuilt in r′. It is computed for every ordered pair of
relations sharing a facet, so absorption in either factor matrix is covered. **Yardstick:** planted worlds without any
community link (true cores diagonal; ties drawn as Poisson counts from true memberships and cores at the real data's
sizes, missing rows and hold-out rules; fitted with production settings): the 95th percentile of all their scores
(5 worlds × 6 community pairs × 14 relation pairs = 420 scores). Community numbering: within each fit, communities are
aligned across facets; across fits, matched to a reference by the Hungarian algorithm.

## 5. What comes from the literature and what is adaptation

| Element | Source | Status |
|---|---|---|
| Factor matrices shared across relations that involve the same entity type | Singh & Gordon (2008), KDD, pp. 650–658 | literature |
| Within one relation, core and memberships trade off (U Z Vᵀ = U (V Zᵀ)ᵀ); identifiability needs extra conditions, e.g. pure nodes (Mao, Sarkar & Chakrabarti 2021, JASA 116:1928) or "sufficiently scattered" memberships (Huang & Fu 2019, ICML) | cited works (single-matrix mixed-membership / NMF models) | literature |
| Model families: soft memberships + full core (mixed-membership stochastic blockmodel, Airoldi et al. 2008, JMLR 9); soft + diagonal core (Ball, Karrer & Newman 2011, PRE 84:036103; BigCLAM, Yang & Leskovec 2013, WSDM) | cited works | literature |
| Absorption at either end split by side-effect cost; the seesaw; the score s; the no-link yardstick | the analyst | adaptation; checked only in the toy and planted worlds |

## 6. Empirical context

**Planted worlds (truth = memberships of a real fit with diagonal cores; one relation gets a community link on pairs
{1,2} and {3,4}, strength ρ = expected tie weight of block (k, l) ÷ √(block (k, k) × block (l, l)); 5 worlds per cell).**
No-link yardstick: 95th percentile 0.037 (bootstrap over worlds, 90 % range 0.035–0.039); 30 % of no-link scores are
positive (median −0.019).

| Relation carrying the community link | Score read toward | Planted pairs above yardstick, ρ 0.1 / 0.3 / 0.6 | Other pairs above, ρ 0.1 / 0.3 / 0.6 |
|---|---|---|---|
| child×article | parent×child | 1.00 / 0.90 / 0.20 | 0.00 / 0.05 / 0.30 |
| child×article | article×article | 0.80 / 0.90 / 0.40 | 0.15 / 0.10 / 0.35 |
| child×article | article×organisation | 0.50 / 0.80 / 0.30 | 0.00 / 0.00 / 0.20 |
| article×article | article×organisation | 0.80 / 1.00 / 0.00 | 0.15 / 0.20 / 0.10 |
| article×article | child×article | 0.00 / 0.00 / 0.00 | 0.00 |
| parent×child | child×article | 0.00 / 0.20 / 0.80 | 0.00 |
| article×organisation, article×journal | any | 0.00–0.20 | 0.00–0.15 |

*Table 2. Truth = memberships of a real fit. Share of seesaw scores above the no-link 95th percentile: planted pairs
(10 scores = 5 worlds × 2 pairs) and the 4 other pairs (20 scores). At ρ 0.6 part of the community link is kept in the
core (recovered), so less is absorbed. Worlds with synthetic memberships (60 % pure entities) give similar results at
ρ 0.1 and weaker ones above, where planted communities are lost.*

Read as support for the interpretation: a child×article community link leaves seesaws toward the other relations of
both its facets (children: parent×child; articles: article×article, article×organisation); community links in relations
with a single-relation facet leave none; a parent×child link partly leaves one toward child×article although parents
could absorb it for free.

**Real fits (50 per variant).** No child×article seesaw above the yardstick (0 of 300 fit × pair scores). Article×article
→ article×organisation: 18 % of scores above, concentrated on one community pair (9 of 10 data splits); but no-link
planted worlds built from the same real fits under-rebuild that pair in article×article in 4 of 5 worlds, by about the
same amount, so it is not specific to a community link.

## 7. Known caveats

1. The toy uses squared error, equal relation weights, K = 2, identical loadings within groups and hand-set values;
   production uses generalised KL (which approximately preserves row and column sums at stationary points), unequal
   relation weights, K = 4, Adam and a regulariser. The mechanism is argued, not derived for the production loss.
2. The full-core solution fits better in the toy, yet the fits end in absorption. Why (diagonal start of the cores, the
   regulariser, the optimiser, weak gradient toward an off-diagonal cell from a diagonal start) is not shown.
3. Many entities change together in a fit (all loadings move every step; shared core cells and column factors; the
   regulariser couples similar children); the per-entity description simplifies this.
4. The attribution of ties to community pairs uses the fitted membership shares, which are themselves shaped by the
   absorption. Data and reconstruction are attributed the same way, but the attribution is not independent of the fit.
5. A seesaw can arise without any community link (relation weights, sparsity, regulariser, local optima); the yardstick
   pools relation pairs with different noise, comes from 5 worlds per truth, and the worlds are generated from the
   model's own form.
6. The over-rebuilding is uneven across the other relations: an article×article community link left no seesaw toward
   child×article in any planted world. Unexplained.
7. Nothing here identifies a community link inside a relation with a single-relation facet.

## 8. Questions for the reviewer

1. Is the mechanism right for a collective tri-factorisation with shared factor matrices: does a community link carried
   by memberships instead of the core necessarily leave the pair under-rebuilt in the carrier relation and over-rebuilt
   in the other relations of the absorbing facets, or only typically? Under which loss (KL vs squared error) and
   relation weights could the signs differ?
2. Is "the absorption is split between the two facets by the cost of the side-effects in their other relations" a
   correct description of the optimum? What else determines the split?
3. Is the seesaw score a sensible diagnostic? Would a different one be better, e.g. refitting with the off-diagonal
   core cell freed or penalised and comparing the loss, or a test of whether an entity's membership is consistent
   across its relations?
4. Is the no-link yardstick adequate, and how should many scores (relation pairs × community pairs × fits) be handled?
5. Does attributing both data and reconstruction through the fitted membership shares bias β in a known direction?
6. Is there literature on this problem in collective / coupled matrix or tensor factorisation: cross-relation
   inconsistency as a sign of misplaced interaction structure, identifiability of shared factors versus per-relation
   cores, or diagnostics of the kind proposed?
7. Is anything in the identity, the mechanism, the diagnostic or its interpretation wrong?
