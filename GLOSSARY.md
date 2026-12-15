# Glossary — terms and notation for the factorisation and its inputs

Created 2026-10-29 at the owner's request. One entry per agreed term: definition, notation, where it lives in the code,
and an example where one helps. **Rules:**
1. Explanations of the model use these terms and symbols only. A quantity without an entry is either named in full or
   added here first.
2. **The glossary is extended whenever a new concept arises** (a new term, a new symbol, a new code location). The new
   entry is added in the same commit as the work that introduced it, and the owner is told.
3. One symbol, one meaning. Before a symbol is used for something new, check the notation table below; if it is taken,
   choose another and record it.
4. Status of each entry: **code** (exists in `chunk13_execution/chunk13v9.py`, line numbers as of 2026-10-29), **decided**
   (agreed for the M1 builder or the next chunk13 version, not yet coded), **toy** (true of the toy-corpus pipeline only).

Words not to use (owner, 2026-09-30 to 2026-10-29): "hub" (say "an entity with N ties", "a frequent atom");
"neighbour" (say "the hyperedges it has a non-zero similarity with in W"); "length" of a column (say Euclidean norm);
"moving a row" (say "changing the values of the cells in a row"); "a community's factor"; "gradient flows" (say
"the gradient of the loss with respect to …", or "computed without gradient").

## Notation table

| Symbol | Meaning | Entry |
|---|---|---|
| f, g | facets (child, parent, article, author, affiliation, journal) | Facet |
| i, j, m | entities (rows); i, j a pair, m any other entity | Entity |
| k, l | communities (columns of a factor matrix; rows/columns of a core matrix) | Community |
| K | number of communities | Community |
| N_f | number of entities of facet f (rows of U^(f)) | Factor matrix |
| r = (f, g) | a relation between facets f and g | Relation |
| X^(f,g) | data matrix of relation (f, g), N_f × N_g | Data matrix |
| X̂^(f,g) | its reconstruction | Reconstruction |
| U^(f) | factor matrix of facet f, N_f × K | Factor matrix |
| U^(f)_ik | cell of U^(f): entity i, community k | Factor matrix |
| ‖U^(f)_·k‖ | Euclidean norm of column k of U^(f) | Euclidean norm of a column |
| Ũ^(f) | normalised factor matrix | Normalised factor matrix |
| Z^(f,g) | core matrix of relation (f, g), K × K | Core matrix |
| Z̃^(f,g) | scaled core matrix | Core matrix |
| w^(f)_k | community weight of column k in facet f | Community weight |
| p_i | membership shares of entity i (length K) | Membership shares |
| m_k | mean article membership in community k (Σ_i p_ik ÷ n over all n articles) | Mean article membership |
| W | similarity matrix of a regulariser (one facet, N × N) | Similarity matrix |
| W_ij | similarity of entities i and j | Similarity matrix |
| D_i | total similarity of entity i, Σ_j W_ij | Row normalisation of W |
| N_W | number of entities with at least one non-zero W_ij | Regulariser |
| λ_child, λ_article, λ_conc | weights of the child×child regulariser, the article×article regulariser, the concentration floor | Regulariser; Concentration floor |
| τ | similarity threshold for keeping a tie in W | Tie selection |
| idf(v) | inverse document frequency of word v | idf |
| n_p | number of articles of person p (in the subset) | article×article similarity |
| part(k,l) | reconstructed tie weight of relation r attributed to the community pair (k, l) | Reconstructed tie weight |
| T_r | total reconstructed tie weight of relation r (Σ_kl part(k,l)) | Reconstructed tie weight |
| h_k(r), p_k(r), P_k(D), P_k(f) | half-credit share, relative presence, presence in domain D, facet presence | Presence |
| π_f | renumbering (permutation) of facet f's communities | Numbering freedom; Alignment |
| β_r{k,l} | community pair reconstruction ratio of relational matrix X_r, pair {k,l} | Term 9 |
| s{k,l} | seesaw score of one comparison (X_{r1} → X_{r2}, {k,l}) | Term 10 |
| S, S̃ | largest pair score of an ordered pair of relational matrices, raw and scaled form | Term 33 |
| μ_kl, q_kl | median and 95th percentile of a comparison's seesaw scores over the no-link worlds | Term 33 |
| S_Σ | summed seesaw score of an ordered pair of relational matrices | Term 36 |
| d^(r)_i | per-entity degree term of entity i in relational matrix X_r (proposed extension, not in the model) | Term 40 |
| s_k, S_dim | per-dimension seesaw score of community k; its largest value over k | Term 37 |
| — | seesaw profile; compatible set of link configurations | Terms 38, 39 |
| N (worlds) | number of no-link worlds in a yardstick | Term 10 |

**Resolved clash (2026-10-29):** "d" had been used both for the distance between membership shares and for an entity's
total similarity. Now: the distance is written out, ‖p_i − p_j‖², and the total similarity is D_i. Core matrices are
indexed by relation, Z^(f,g), never Z_ij, because i and j denote entities.

## Data and model structure

**Facet** — a type of entity: child hyperedge, parent hyperedge, article, author, affiliation, journal. Each facet has
one factor matrix. *(decided: ticket 107 design doc §1–2)*

**Entity** — one row of a facet: one child hyperedge, one article, one person. Indexed i, j, m.

**Child hyperedge** — the child-level semantic unit: children and former cousins merged; identity = the set of its
typed atoms (`content_key` in G3 output), so the same word set is one entity wherever it occurs. *(decided, design doc §1)*
Example: `(dummy_sibling help/P/en)` and `(dummy_cousin help/P/en)` are one child hyperedge.

**Relation** — a pair of facets whose ties form a data matrix, r = (f, g), e.g. (child, article). `RELATION_MAP`
(line 191) maps each relation to its two facets.

**Data matrix X^(f,g)** — rows = entities of f, columns = entities of g, cell = the weighted tie. Each data matrix is
scaled to Frobenius norm 1 before fitting (so every relation enters the loss with the same total size; line ~860,
`target_norm_sq = 1.0`).

**Community (latent dimension) k** — one of the K latent dimensions of the factorisation, shared by every facet:
column k of every factor matrix and row / column k of every core matrix. Indexed k, l. *Owner (2026-12-07): at the
level of the apparatus a community is a dimension, a latent interaction space, not a set of entities — with soft
loadings no entity is inside or outside it ("community a contains 0.6 of an article" is not what the model says);
theoretical interpretations are kept apart and come later.* Every entity i of facet f has a non-negative loading U^(f)_ik on
every dimension, and a membership share p_ik (its weighted loadings normalised to sum 1). A tie's reconstructed weight
is a sum over pairs of dimensions, x̂_ij = Σ_k Σ_l U^(a)_ik Z^(r)_kl U^(b)_jl: core cell Z^(r)_kl sets how strongly
dimension k on facet a's side combines with dimension l on facet b's side in relation r. With a diagonal core a tie is
reconstructed only through dimensions on which both its ends load. "Member of community k", "k-entity" (entity whose
largest share is on k) and "mixed membership" (loadings spread over several dimensions) are shorthand for loadings and
shares, never for set membership.

**Factor matrix U^(f)** — N_f × K, non-negative; cell U^(f)_ik = how strongly entity i loads on community k. These cells
are parameters, changed by Adam (`U_raw` / `U_pos`, lines 785–797). Every column has N_f cells.

**Euclidean norm of a column, ‖U^(f)_·k‖** — √(Σ_m (U^(f)_mk)²), over all N_f cells of column k. For a single column this
equals its Frobenius norm. Grows in proportion to the values: if every cell doubles, the norm doubles. Code: `col_norms`,
`U_scales` (lines 801–802). The norms themselves are not determined by the data (ticket 79): they can change without
changing the fit.

Example (child facet, 3 hyperedges, K = 2):

| | community 1 | community 2 |
|---|---|---|
| A | 0.8 | 0.2 |
| B | 0.3 | 0.6 |
| C | 0.5 | 0.5 |
| **Euclidean norm** | **√(0.64+0.09+0.25) = 0.990** | **√(0.04+0.36+0.25) = 0.806** |

**Normalised factor matrix Ũ^(f)** — every cell divided by its column's Euclidean norm, Ũ^(f)_ik = U^(f)_ik / ‖U^(f)_·k‖,
so every column has norm 1. Computed at every training step (`U_norm`, line 803); the reconstruction uses it. Any cell's
change changes its column's norm and so every normalised value in that column, by the common ratio old norm / new norm.

Example (from the table above): A's normalised values are (0.8/0.990, 0.2/0.806) = (*0.808*, *0.248*); C's are
(0.505, 0.620). If A's community-1 cell drops from 0.8 to 0.7, the column-1 norm becomes 0.911 and C's normalised
community-1 value becomes 0.5/0.911 = **0.549**, although C's cell did not change.

**Core matrix Z^(f,g)** — K × K, non-negative; cell Z^(f,g)_kl = how strongly community k of facet f connects to
community l of facet g in relation (f, g). Parameters, changed by Adam (`Z_raw` / `Z_pos`). **Scaled core matrix
Z̃^(f,g)** — Z^(f,g)_kl × ‖U^(f)_·k‖ × ‖U^(g)_·l‖ (`Z_scaled`, lines 806–809); with it, Ũ^(f) Z̃^(f,g) Ũ^(g)ᵀ =
U^(f) Z^(f,g) U^(g)ᵀ, so normalising the columns changes nothing in the reconstruction (scale invariance, CLAUDE.md §4.2).

**Reconstruction X̂^(f,g)** — Ũ^(f) Z̃^(f,g) Ũ^(g)ᵀ. Each cell is a sum over all community pairs (k, l) of
Ũ^(f)_ik × Z̃^(f,g)_kl × Ũ^(g)_jl.

**Community weight w^(f)_k** — the size of the part of the reconstruction that uses column k of facet f: in every
relation the facet takes part in, take all products that involve column k, and compute their Euclidean norm; sum the
squares over relations and take the root. Columns below 1e-3 of the largest weight get 0. Computed without gradient
(`torch.no_grad()`): its current value is used, but Adam's update cannot act through it. Code: `_column_weights`
(line 660, training), `compute_weighted_membership` (line 1750, evaluation). *(ticket 100)*
Example: a column with sizeable cells but a near-zero row in every core matrix it meets has weight ≈ 0.

**Membership shares p_i** — entity i's normalised values multiplied by the community weights, then divided by their
sum so that the K shares sum to 1: p_ik = Ũ_ik w_k / Σ_l Ũ_il w_l. Also called "weighted membership" (ticket 100).

Example (A above): with weights (1, 1), p_A = (0.808, 0.248) / 1.056 = (**0.765**, 0.235); with weights (1, 0.5),
p_A = (0.808, 0.124) / 0.932 = (**0.867**, 0.133).

**Mean article membership in community k, m_k** (owner's name, 2026-11-27) — the mean over all n articles of their
membership shares in k: m_k = Σ_i p_ik ÷ n. The m_k sum to 1 over k. Read: the expected proportion of articles that
fall in k if each article draws one community from its own shares. Not a sum of factor-matrix cells (column sums of U
are not determined, CLAUDE.md §4.3), not the community weight w_k, and not k's share of reconstructed tie weight.
Article side only. Inequality across communities: Σ_k m_k² (1/K when all m_k are equal, 1 when one community holds
every article). Link to co-membership: the sum over all ordered pairs i ≠ j of C_ij = n² Σ_k m_k² − Σ_i Σ_k p_ik², so
the all-pairs mean co-membership rises when the m_k become more unequal (W4 follow-up, RL-417, where it was first
called "community size").

Example: three articles, K 2, p = (0.9, 0.1), (0.8, 0.2), (0.1, 0.9) → m = (0.6, 0.4), Σ_k m_k² = 0.52.

## Training

**Loss (total loss)** — the number training minimises: reconstruction loss + every penalty term, each multiplied by its
weight. Computed once per training step (the forward pass).

**Reconstruction loss** — Σ over relations of (domain weight × ‖X^(f,g) − X̂^(f,g)‖²), computed with the trace form
(lines 840–862).

**Term (of the loss)** — one summand of the loss: the reconstruction of one relation, the concentration floor, or one
pair of entities in a regulariser.

**Gradient** — for one parameter (one cell of a factor matrix or core matrix): the rate at which the total loss changes
when that parameter changes slightly. A term has no gradient of its own; one speaks of the gradient of a term *with
respect to* a parameter, and the total gradient of a parameter is the sum of these over all terms.
Example: a gradient of 0.5 means raising the cell by 0.001 raises the loss by about 0.0005.

**Backpropagation** — the automatic computation of all gradients from the recorded way the loss was computed from the
parameters (PyTorch autograd).

**Adam** — the optimiser: changes every parameter against its gradient, using running averages of past gradients and a
per-parameter step size; then every cell is clamped to ≥ 1e-7 (lines 891–898).

**Training step / epoch** — one forward pass, one backpropagation, one Adam update. The code's loop counter calls it
an epoch (line 785).

**Computed without gradient (`torch.no_grad()`, `.detach()`, stop-gradient)** — a quantity is used by its current value,
but backpropagation treats it as a constant, so Adam cannot change parameters through it. Standard PyTorch tool.
*Not* used on the column norms in the regularisers (2026-10-29): it would not keep the effect of an update away from
other entities' normalised values (design doc addendum 2026-10-27 (2), correction).

**Warm-up** — the number of training steps before a penalty term is switched on: 300 for the concentration floor
(code) and the child×child regulariser (decided).

## Regularisers *(decided, not yet coded)*

**Regulariser** — a penalty term that pulls entities with a non-zero similarity in W towards similar membership shares:
R = λ · (1/N_W) · Σ_i Σ_j (W_ij / D_i) · ‖p_i − p_j‖². Not a data matrix: it is not reconstructed. Two in the trial:
child×child (word similarity) and article×article (shared authors).

**Similarity matrix W** — N × N over the entities of one facet; W_ij = similarity of i and j (0 = no tie); symmetric;
fixed before fitting.

**Row normalisation of W** — each entity's similarities divided by its total similarity D_i = Σ_j W_ij, so they sum to
1 per entity.

Example: A has W_AB = 0.6, W_AC = 0.3 (D_A = 0.9) → 0.667 and 0.333; B and C have only their tie to A → 1 each.

**Distance between membership shares** — squared Euclidean distance ‖p_i − p_j‖² = Σ_k (p_ik − p_jk)²; between 0
and 2. Hellinger distance as a check.

**N_W** — the number of entities of the facet with at least one non-zero W_ij; the sum of the entity terms is divided by
it, so λ means the pull on an average entity.

**idf(v)** — ln(number of child hyperedges / number of child hyperedges containing word v). Computed over the trial's
child hyperedges; numbers, citation tokens and URL tokens are masked (no idf, no tie). A word occurs at most once in a
child hyperedge, so tf-idf = idf.

**idf-weighted Jaccard (child×child similarity)** — Σ idf over the words two child hyperedges share ÷ Σ idf over all
words of the two. Model names included.
Example (Psychology trial): "measure self_report versus" / "measure self_report": idf measure 5.7, self_report 6.9,
versus 5.1 → (5.7 + 6.9) / (5.7 + 6.9 + 5.1) = **0.71**.

**Tie selection** — for each child hyperedge: the 5 most similar child hyperedges reaching τ = 0.4, plus every further
one with exactly the 5th value; if fewer reach τ, only those. A tie counts when either hyperedge selected the other
(the OR rule; a symmetric k-nearest-neighbour graph).

**article×article tie weight** — w(A,B) = Σ over persons p shared by articles A and B of 1/(n_p − 1), divided by the
number of distinct persons on A or B; n_p = number of trial articles of person p. The numerator is Newman's (2001)
collaboration weight applied to the article side of the article×person table (a person on many articles adds less to
each pair of them); the division by the union of the two author sets is a Jaccard-type normalisation (large teams add
less). Equals plain Jaccard when every shared person has exactly 2 articles. Gives the cells of the article×article
matrix (approach 2, main solution); the same weights would give W of the fallback regulariser.
Example (invented authors): article A by Smith, Lee, Kim; article B by Smith, Patel. Shared person: Smith; distinct
persons on A or B: 4. Smith on 2 trial articles (A and B only) → (1/(2−1)) / 4 = **0.25**; Smith on 6 trial articles →
(1/5) / 4 = **0.05**. Two 20-author articles sharing Smith (on 2 trial articles) → 1 / 39 = **0.026**.
Property: each person adds a total of exactly 1 to each of their articles, however many articles they have.
(Corrected 2026-10-29: was called "damped Jaccard", and was wrongly marked as a regulariser in the trial.)

## Other penalty terms *(code, toy calibration)*

**Concentration floor** — λ_conc · mean_i max(0, γ s_i − H(p_i))², over child-level entities; s_i = normalised entropy
of the community distribution entity i receives from the articles that use it, frozen at warm-up; H = normalised
entropy of p_i (lines 824–835; ticket 102). λ_conc = 0.1, γ = 0.8 were calibrated on the toy corpus; to be recalibrated
on the Psychology trial.
**[Ticket 107 re-specification, decided 2026-11-07]** Spread in bits (not normalised by log₂K); minimum = γ ×
(between-article spread + ω × within-article spread) of the article mix; ω and β arms; see the design doc, step 4.

**Spread** — entropy of a membership in bits (log base 2; the unit is Shannon's 1948 "bit", word credited by him to
J. W. Tukey). 0 = all in one community; 1 bit = as spread as an even split between 2 communities; log₂K = even over all
K. **Effective number of communities** = 2^spread (Hill number of order 1). Example: (0.9, 0.1, 0, 0) → 0.47 bits →
1.38 communities.

**Tie weight** — the value of a non-zero cell of a relation matrix. **Entities tied to entity i in relation r** — the
entities with a non-zero cell in i's row (or column) of relation matrix r.

**Relation mix (relation-r mix of entity i)** — the tie-weighted average of the weighted memberships (ticket 100) of the
entities tied to i in relation r. Examples: a child hyperedge's article mix (child×article; the floor's mix); an
article's hyperedge mix, author mix, journal membership. Not to be called "neighbours".

**Within-article / between-article spread** — the article mix's spread splits exactly into the mean of the articles'
own spreads (within) plus the rest (between; a generalised Jensen–Shannon divergence, never negative).

**Excess spread** — max(0, own spread − ρ × the spread of the relation mix); for an article, against its most spread
relation mix (an article is over-spread only if none of its relations supports its spread). Diagnostic of smearing;
target of the possible ceiling term S3 (ticket 107 step 5, decided 2026-11-07).

## Column weights and reconstructed tie weight *(documented 2026-11-07, ticket 107 step 6)*

**Column weight w_k(f)** (ticket 100; `_column_weights` / `compute_weighted_membership`, chunk13v10.py) — for facet f
and community k: w_k² = Σ over relations r touching f of ‖slice_k‖², where slice_k = U_f[:,k] · (Z[k,:] · U_gᵀ) is the
part of r's reconstruction U_f Z U_gᵀ that comes from column k of U_f (U column-normalised, L2 norm 1; Z = Z_scaled;
g = r's other facet). Because ‖U_f[:,k]‖ = 1, ‖slice_k‖² = Z[k,:] (U_gᵀU_g) Z[k,:]ᵀ (U_gᵀU_g = Gram matrix of g's
columns, cell (l,m) = cosine between columns l and m). Counts between-community core cells too (Z[k,l], l ≠ k).
Example: K = 2, Z = [[0.8, 0.1], [0.2, 0.5]], Gram [[1, 0.3], [0.3, 1]] → w = (0.84, 0.59). **Cut-off:** w_k below
1e-3 × the facet's largest weight is set to 0 (no derivation recorded; part of item (l), weak attribution).
**Detached:** in in-loop terms the weights are recomputed each epoch but treated as constants in the gradient, so a term
cannot be lowered by changing a community's weight. **Not a share:** community parts overlap, so squared weights do not
add up to the reconstruction's squared norm. **Weighted membership** of entity i = its column-normalised row × w,
rescaled to sum to 1 ≈ the share of i's reconstructed ties passing through each community (row i of slice_k has size
u_ik · w_k per relation); counterpart of Lin et al.'s p(k|i) ∝ p(i|k) p(k). Why needed: every U column has norm 1 even
when the community carries nothing in that facet; toy example (FINDINGS §30): atom "computational", raw row (0.0048,
3e-7, 3e-6), read 0.999 in a community with zero reconstructed data. The cut-off does not remove the community (it stays
in the fit, in K, and possibly alive in other facets); it removes it from that facet's membership measures. Entities whose
weighted mass falls below 1e-3 × the live median are **unengaged** and are left out of membership-based measures (not
reassigned). Squared size (these weights) leans towards the squared-error loss; summed size towards generalised KL.

**Reconstructed tie weight** — the sum of the cells of a reconstructed relational matrix X̂_r. It splits exactly into non-negative
parts per community pair (k, l): part(k,l) = Z[k,l] × Σ_i U_f[i,k] × Σ_j U_g[j,l] (same value from raw or normalised
matrices; unchanged by the scale freedom of ticket 79). **Wording:** "community k carries x% of the reconstructed tie
weight of relation r" — a share of the model's reconstruction, not of the data, and not "explained variance" (no
orthogonal split, no reference model). Report it with the fit to X_r (held-out score). Under generalised KL,
stationary points of two-factor NMF preserve the data's row and column sums (Ho & Van Dooren 2008, statement checked;
for our collective tri-factorisation at most approximately).

**Domain of a facet / of a relation matrix** — facets: social (articles, authors, affiliations, journals) or semantic
(hyperedges). Relation matrices (decided 2026-11-07, ticket 107 step 6): **semantic** — child×article, child×parent;
**social** — approach 1: author×article, author×affiliation, article×journal; approach 2: article×article,
article×affiliation, article×journal. A community's presence in a domain = mean relative presence over that domain's
relation matrices (equal weight). The toy classified only facets.

**Presence (relative presence p_k(r); presence in a domain P_k(D))** — decided 2026-11-07. h_k(r) = community k's
half-credit share of relation r's reconstructed tie weight; p_k(r) = K × h_k(r) (1 = average community, 0 = absent);
P_k(D) = mean of p_k(r) over the domain's relation matrices. Reads as "how much of the modelled ties of that domain is
built with community k, compared with an average community". **Mono-domain community:** P_k in one domain < 0.1 (less
than a tenth of an average community's share: nearly absent) and ≥ 0.5 in the other (at least half an average share:
clearly present), in most seeds, not caused by a relation fitted at chance. Full definition and example: design doc,
step 6.

## Community numbering and link structure *(2026-11-17, ticket 107, RL-253–RL-259)*

**Numbering freedom** — with free core matrices, renumbering the communities of ANY one facet f (reordering the columns of
U^(f) by a permutation π_f) and reordering the matching side of every core matrix touching f leaves every reconstructed
value unchanged: (U^(f) P)(Pᵀ Z) = U^(f) Z, because P Pᵀ = I. So the loss never fixes that community k of one facet is
community k of another (the owner's decided interpretation R-A, 2026-11-06); only the start (NNDSVD aligns children, parents and
articles; propagation aligns authors, organisations and journals to articles) and the optimisation path do. Verified on
a real fit (RL-259, max change 1e-16). What would fix it: a term that treats matching numbers specially (the toy's λ_z,
O3, a diagonal-constrained core). Earlier wording "single-relation facets only" (RL-253/255) was wrong.

**Alignment (renumbering)** — DECIDED 2026-11-17 (owner: "I approve the renumbering"; "I agree with proposal a"): after
each fit, at read time (saved fits untouched), every facet's numbering is aligned to the articles' through the chain of
relations (children → articles via child×article; parents → children via child×parent; authors → articles via
author×article; organisations → authors via author×affiliation (approach 1) or → articles via article×affiliation
(approach 2); journals → articles via article×journal). Each step: one-to-one assignment (Hungarian) maximising the tie
weight on matching numbers. Always applied (option a), with the **match strength** reported beside every post-fit measure.
Post-fit measures that combine facets by community number are reported aligned, with the fitted numbering beside them. History:
chunk13v3/v4 relabelled leaf facets physically; chunk13v9 relabelled per relation at read time with a confidence rule
(CLAUDE.md §4.20, FINDINGS §14/§16). Explanation E2.

**Match strength** — after alignment, the share of a relation's reconstructed tie weight on matching numbers,
Σ_k part(k,k) ÷ T_r (1 = one-to-one; low = genuinely spread, so the alignment is partial).

**Off-diagonal share** — decided stage-0 diagnostic (2026-11-06/07): 1 − Σ_k part(k,k) ÷ T_r (tie-weight form, main),
Σ_{k≠l} Z̃_kl² ÷ Σ Z̃² (core-cell form, beside it). Depends on the numbering: read it as fitted AND after alignment.
Per community: 1 − part(k,k) ÷ (h_k(r) T_r).

**Effective number of partner communities** — per relation: for each row community k, exp of the entropy of how its
row of parts divides over the column communities (all in one → 1; 50/50 over two → 2; 90/10 → 1.4; even over four → 4),
averaged over k weighted by the row's tie weight. Does not depend on numbering. Measures genuine spread: one community
of one facet tied to several communities of another (pass 1: KL ≈ 1–1.8 at every K; squared error 3–5 at K* and rising
with K; RL-259).

**Detached community (facet detachment)** — facet presence P_k(f) ≥ 0.5 while a facet g tied to f directly has P_k(g) <
0.1 (lines of the mono-domain rule). Depends on the numbering (RL-253, RL-255).

**Paired 2-SE rule** — DECIDED 2026-11-17 for the diagonal-start test (owner: "I approve the 2se rule"): difference
between arms per seed (same start per seed), mean over seeds, SE = SD ÷ √n; better / worse only beyond 2 SE.
Explanation E3.

## Ties, community links and mixed memberships — terminology *(2026-12-05, ticket 107, RL-503/RL-504)*

*Owner (2026-12-05): "if you use word link, the reader should understand which link do you mean at that moment: between
communities in core tensor Z, between entities, the link in data or the link we reconstruct". The terms below are used in
that sense only; "link" alone always means a community link (term 3).*
*Owner (2026-12-07): "community" = latent dimension (entry "Community (latent dimension) k" above); "members of community
k" below means entities in proportion to their loadings on dimension k.*

1. **Tie (data tie)** — a non-zero cell x_ij of relation r's data matrix X_r (rows = entities of facet a, columns =
   entities of facet b): an observed connection between entity i and entity j (article i appears in journal j; article i
   contains child hyperedge j). A **visible tie** is a tie outside the fit's hold-out group. A tie is never called a link.
2. **Reconstructed tie weight of a cell** — the model's expected value x̂_ij = Σ_k Σ_l U^(a)_ik Z^(r)_kl U^(b)_jl, defined
   for every cell the loss sees, tied or empty (U^(a), U^(b): factor matrices of facets a and b, rows = entities, columns =
   communities; Z^(r): relation r's K × K core matrix). Code: `fit/loss.py`, `cell_values` (row of U^(a) × Z^(r), then
   summed against the row of U^(b)). *Correction 2026-12-08 (owner: "What is the function/purpose of relation scale sr?
   How did we get this?"; RL-522): this entry and the "Community (latent dimension) k" entry had carried a factor s_r ("the
   relation's scale") since RL-504. The fitted model has no such factor. s_r exists only in the planted-world generator
   (`fit/planted_offdiag.py`): the Poisson mean of the cells of a synthetic relational matrix is s × (U_row Z U_colᵀ), with s set by
   bisection so that the synthetic relation has as many tied cells as the real one; the stored truth folds it into the
   core matrix (Z_true = Z × s / fro [2026-12-08, RL-523: on the data's scale for 3 of 5 relations only; article × article is half the data's scale, article × journal is z / fro]). A common factor of a relation is always absorbable into its core matrix, because
   every product in the sum contains exactly one core cell.*
3. **Community link (core link)** — an off-diagonal cell Z^(r)_kl, k ≠ l, of relation r's core matrix above the
   positivity floor (1e-7). It states that in relation r the members of community k on facet a's side tie to the members
   of community l on facet b's side, each in proportion to its memberships — every member, not selected entities. It
   belongs to one relation; the same pair (k, l) can be linked in one relation and not in another.
4. **Planted community link** — a community link set in the true core of a planted world (planted off-diagonal test,
   RL-485–488, RL-503): cells (1, 2), (2, 1), (3, 4), (4, 3) of one relation, strength ρ = expected tie weight of block
   (k, l) ÷ √(block (k, k) × block (l, l)), with block (k, l) = Z_kl (Σ_i U^(a)_ik)(Σ_j U^(b)_jl). Ties are drawn from the
   blocks (Poisson): a community pair with probability ∝ its block weight, then the row entity ∝ its cell in column k of
   U^(a), the column entity ∝ its cell in column l of U^(b). The extra ties between k and l are therefore spread over all
   members of both communities; no entity is made a bridge.
5. **Mixed (multi-community) membership** — an entity's weighted membership row p_i (its row of U^(f) times the column
   weights, normalised to sum 1; "Column weights …" section) with more than one community holding a non-negligible
   share. A property of one entity; the same row is used in every relation its facet takes part in.
6. **Membership-weighted sum for community pair (k, l)** *(owner, 2026-12-10, RL-541; formerly "between-community tie
   weight". Values belong to the relational matrices X_r (observed) and X̂_r (reconstructed) that represent relation r,
   not to the relation itself)* — the sum of a relational matrix's cell values, each cell (i, j) weighted by p_ik q_jl,
   the product of the fitted weighted memberships of its row entity (p, row facet) on k and its column entity (q, column
   facet) on l. A post-fit measure; the weight comes from the factor matrices and column weights only (not from the core
   matrix, not from the data). Observed: D_r[k, l] = Σ over visible ties x_ij p_ik q_jl; reconstructed: R_r[k, l] = Σ
   over the cells the loss sees x̂_ij p_ik q_jl; D̃_r, R̃_r = each divided by its own total (RL-483 (b),
   `fit/stage2_crossing_ties.pair_matrices`). For an unordered pair {k, l}: weight w_ij{k, l} = p_ik q_jl + p_il q_jk;
   over all unordered pairs, diagonal ones (w = p_ik q_jk) included, each cell's weights sum to 1. Under a diagonal core,
   reconstructed values in cells with a large weight for a pair k ≠ l come only from mixed memberships of the two ends;
   with community links they can come from both. The observed sum does not by itself say which.
   *(2026-12-06, external review, RL-510/512:)* this is a **membership-weighted pair attribution**, not an exact
   decomposition of x̂_ij into core cells: a cell is attributed to (k, l) through p_ik q_jl even when the core has no
   cell Z_kl, and the shares p, q come from the same fit (they are not independent of what they attribute). Both sums run
   over the same cells (the loss cells Ω_r: observed rows × all columns, minus hidden cells and the article×article
   diagonal; visible ties are the only non-zero data cells there). Sensitivity measurement: the same measure with row-normalised loadings
   U_ic ÷ Σ_d U_id instead of p (RL-512).
7. **Single-relation facet** — a facet that takes part in only one relation of the approach: parents (parent×child),
   organisations (article×affiliation in approach 2, author×affiliation in approach 1), journals (article×journal). Called
   "leaf facet" in RL-503. In its relation any core matrix can be moved into this facet's factor matrix without changing
   a single reconstructed tie weight, U^(a) Z U^(b)ᵀ = U^(a) I (U^(b) Zᵀ)ᵀ, so a community link there and mixed memberships
   of the facet's entities are the same fit (E13; proof and literature: [R1](plans/ticket107_layer2/proofs_and_checks.md#r1)).
8. **Absorption (of a community link)** *(restructured 2026-12-11, RL-560; earlier text: git history before RL-560)*
   - **Status.** Defined 2026-12-05 in this terminology section (RL-503/504, owner's request for precise link terms);
     place within rotational ambiguity decided 2026-12-11 (term 26, RL-557); extended to sets of links 2026-12-11
     (RL-571–RL-574; entry updated with the owner's permission, RL-578).
   - **Definition.** A fit carries, through mixed memberships, values that a community link or a set of links (term 34)
     generated (planted worlds) or could have generated (real data), instead of carrying them through off-diagonal core
     cells.
   - **Class.** A relation between a fit's description and the truth. In planted worlds, where the truth is known, it is
     an *observed* outcome; for real data it is a *hypothesis* (an interpretation, term 21), never observed directly. As a
     process it is the link → memberships direction of rotational ambiguity (term 26).
   - **Property of what.** One fit, one community link (relational matrix X_r, community pair k ≠ l) or a set of links,
     and the facet(s) whose entities' memberships carry them.
   - **What it is not.** Not the seesaw (term 10): the seesaw is one possible trace of absorption, and absorption can
     leave none. Not a false between-community link (term 27), which is the opposite direction. Not a fitting failure as
     such: in a single relational matrix the absorbed description fits exactly as well as the linked one ([R1](plans/ticket107_layer2/proofs_and_checks.md#r1)).
   - **Model level.** For a relational matrix with a link,
     $$\hat X_r = U^{(a)}\,Z\,U^{(b)\top} = U^{(a)}\,I\,\big(U^{(b)}Z^\top\big)^\top ,$$
     so the core can always be moved into one facet's memberships ([R1](plans/ticket107_layer2/proofs_and_checks.md#r1)); the new rows $U^{(b)}Z^\top$ are non-negative
     because Z is. *Single-relation facet* (term 7): nothing else changes, absorption is exact and free. *Facet in several
     relational matrices:* its memberships also enter the other matrices, so absorption changes their reconstruction; if
     the facets are pinned (pure entities for every community, diagonal true cores in the other matrices) exact
     absorption is impossible ([R5](plans/ticket107_layer2/proofs_and_checks.md#r5) two-facet, [R6](plans/ticket107_layer2/proofs_and_checks.md#r6) same-facet, Lean-checked). How large the cost is in
     approximate fits is open ([open item](plans/ticket107_layer2/proofs_and_checks.md#open-approx)).
     *Sets of links (RL-571–RL-574).* (i) [R5](plans/ticket107_layer2/proofs_and_checks.md#r5) and [R6](plans/ticket107_layer2/proofs_and_checks.md#r6) use one positive link cell of the linked
     matrix and no condition on its other off-diagonal cells, so they hold for any number of links in that matrix,
     provided the facets' other relational matrices have diagonal true cores. (ii) In one same-facet matrix with an
     observed diagonal, whether a set of links can be absorbed depends on the whole core, not on each community pair
     alone: the core must be positive semidefinite ([R7](plans/ticket107_layer2/proofs_and_checks.md#r7)); for K = 3 an open community triad k–m, l–m (term 23)
     can be absorbed iff $Z_{km}^2/(Z_{kk}Z_{mm}) + Z_{lm}^2/(Z_{ll}Z_{mm}) \le 1$. (iii) Across relational matrices
     ([R12](plans/ticket107_layer2/proofs_and_checks.md#r12)): links that are identical in every relational matrix a facet enters ($Z^{(r_2)} = Z^{(r_1)}E$, E
     diagonal, positive) are absorbed exactly into the memberships of that facet's entities ($U' = U S$, $S = Z^{(r_1)}D^{-1}$),
     every core becoming diagonal and no reconstructed value changing; different links cannot be (a negative cell would
     be needed). Only differences between the matrices' links can leave traces such as the seesaw.
   - **Worked example (made up).** K = 2. Facet B has two pure entities, rows (1, 0) and (0, 1); the core of X_r has rows
     (3/4, 1/4) and (1/4, 3/4), so a link. Absorbing it into B gives B the rows (3/4, 1/4) and (1/4, 3/4) and a diagonal
     core I; X_r is unchanged. If B also enters X_{r2} with a diagonal core, B's new mixed rows raise the reconstructed
     values between communities 1 and 2 in X_{r2}.
   - **How it is established.** *Planted worlds:* the planted link is not kept in the fitted core (recovery ratio of the
     off-diagonal share) and the entities at its ends have more mixed memberships than in the truth. *Real data:* only
     suggested — by a seesaw (term 10) for facets in several relational matrices; single-relation facets need other
     measurements (RL-544 options A/B, proposed).
   - **Role by research stage.** *Stages 0–2:* the reason a diagonal core does not mean "no link"; the decision to accept
     diagonal cores with links allowed, not imposed (O1, 2026-11-19), stands unless a link is established. *Stage 3:*
     the hypothesis the seesaw measurement and the single-relation measurements test when the reported model's diagonal
     cores are interpreted. *Stage 4:* none specific.
   - **Limits.** The exact results need assumptions about the truth (pure entities, diagonal cores elsewhere) that cannot
     be checked on real data; approximate fits are not covered. R12 covers two-facet matrices with the facet on the same
     side; same-facet matrices and links shared by only some of a facet's matrices are not checked.
   - **Related.** Terms 7, 10, 23, 26, 27, 34; E13, E14, E15. Proofs and checks: [R1](plans/ticket107_layer2/proofs_and_checks.md#r1), [R4](plans/ticket107_layer2/proofs_and_checks.md#r4)–[R6](plans/ticket107_layer2/proofs_and_checks.md#r6), [R10](plans/ticket107_layer2/proofs_and_checks.md#r10)
     (`plans/ticket107_layer2/proofs_and_checks.md`; sets of links: [R7](plans/ticket107_layer2/proofs_and_checks.md#r7), [R12](plans/ticket107_layer2/proofs_and_checks.md#r12)); statements and literature: `plans/ticket107_layer2/identifiability_results.md`.
   - **Records.** RUN_LOG RL-503, RL-504, RL-546–RL-557, RL-571–RL-574, RL-578.
9. **Community pair reconstruction ratio β_r{k, l}** *(name: owner 2026-12-10, RL-540, formerly "pair rebuild ratio";
   restructured 2026-12-11, RL-560; earlier text: git history before RL-560)*
   - **Status.** Absolute form adopted after the external review (2026-12-06, RL-512; review checks approved by the owner,
     RL-511); name decided by the owner (RL-540).
   - **Definition.** For one relational matrix and one pair of communities: how much tie weight the model reconstructs
     between the two communities, relative to how much the data have, with each cell credited to the pair in proportion
     to the memberships of its row and column entities.
   - **Class.** A *measure* (term 21), computed after the fit.
   - **Property of what.** One fit, one relational matrix X_r and one unordered community pair {k, l}, k ≠ l, in the
     fit's aligned numbering (within-fit alignment, decided 2026-11-17), so that {k, l} names the same communities in
     every relational matrix of the fit.
   - **What it is not.** Not a core-matrix quantity: it is computed from memberships, data and reconstruction, and is
     defined under a diagonal core too. Not an exact decomposition of x̂_ij into core cells (term 6: a membership-weighted
     attribution). Unrelated to the planted link strength ρ (term 4).
   - **Model level.** With p, q the weighted membership shares of the row and column entities (term 5) and the sums over
     the loss cells Ω_r of X_r (observed rows × all columns, minus hidden cells and the article×article diagonal):
     $$\beta_r\{k,l\} = \frac{\sum_{ij} w_{ij}\,\hat x_{ij}}{\sum_{ij} w_{ij}\,x_{ij}}, \qquad w_{ij} = p_{ik}q_{jl} + p_{il}q_{jk},$$
     equivalently (R_r[k, l] + R_r[l, k]) ÷ (D_r[k, l] + D_r[l, k]) with the sums of term 6. β = 1: the reconstruction
     puts as much membership-weighted tie weight on the pair as the data; β < 1 under-reconstructed; β > 1
     over-reconstructed. Not computed when the pair's attributed tie count Σ_ties w_ij is below 25 (relative Poisson
     error of the denominator above 0.2). The earlier share form ("β_share", RL-504) equals β × T_X ÷ T_X̂, with T the
     relational matrix's total data / reconstructed tie weight over Ω_r. At an interior stationary point of generalised KL
     with a per-matrix core the two totals are equal ([S1](plans/ticket107_layer2/proofs_and_checks.md#s1)), so the forms agree; with core cells at the floor
     1e-7 and with the stopping rule they agree only approximately (measured T_X̂ ÷ T_X 0.987–1.007, RL-510; RL-562).
   - **Worked example (made up).** In article×article, the observed ties weighted by w{1, 2} sum to 40 and the
     reconstructed values weighted the same way sum to 32: β = 32 ÷ 40 = 0.80, under-reconstructed by 20 %.
   - **Interpretation rule and yardstick.** β alone is not interpreted as evidence of a link: values away from 1 also
     arise without links (relation weighting, sparsity, entity-level offsets, E14). It enters the seesaw score (term 10),
     whose yardstick is the no-link worlds. No-link worlds are themselves not at β = 1 (e.g. article×affiliation
     1.005–1.038, child×article {2,3} 0.950 in the article×article approach, RL-576).
     *Pairs are not independent (RL-546, RL-571; recorded RL-578).* The memberships that weight the cells are shared by
     all community pairs, so a link at k–m also moves β at the pairs sharing k or m. In noise-free constructed worlds the
     seesaw score at those pairs was 19–26 % of the linked pair's for a single link; for an open community triad the
     unlinked third pair got 17 % or ≤ 0 (same-facet design) and 44–48 % (two-facet design). Disjoint planted links
     ({0,1} and {2,3}) left the other pairs at no-link rates (RL-513, RL-527). Hence a claim is made for a relation pair
     first (existence, term 31) and about community pairs only afterwards (location, term 32).
   - **Role by research stage.** *Stages 0–2:* none. *Stage 3:* the building block of the seesaw measurement. *Stage 4:*
     as term 10.
   - **Limits.** Depends on the attribution through soft memberships (sensitivity measurement with row-normalised
     loadings, RL-512); the memberships that weight the cells come from the same fit as the reconstruction.
   - **Related.** Terms 5, 6, 10, 31–33; E1 (attribution of tie weight to community pairs).
   - **Records.** RUN_LOG RL-504, RL-510, RL-512, RL-540, RL-546, RL-562, RL-571, RL-576, RL-578.
10. **Seesaw** *(restructured 2026-12-11 as the pilot of the entry structure, owner RL-559: "you can apply your proposed
   structure my corrections to the seesaw entry in the glossary so it would be a pilot of restructuring the entries";
   earlier text: git history before RL-559; name under review, candidate "cross-relation local misfit", RL-557)*
   - **Status.** Measure and measurement decided 2026-12-05 (owner: "I agree with the proposed agenda"); interpretation
     rule decided 2026-12-09 (RL-528); name under review (RL-557); existence / location split decided 2026-12-11
     (RL-572); largest pair score as the existence statistic (RL-573), raw form primary with the scaled form beside it and
     S > 0 required (RL-575); staged no-link yardstick with matching recipes approved (RL-578).
   - **Definition.** In a fitted model, for one pair of communities k and l: the model reconstructs too little tie weight
     between k and l in one relational matrix and too much in another relational matrix that shares a facet with the first.
   - **Class.** An *observed pattern of misfit*: a property of the fit's reconstruction compared with the data. The
     **seesaw score** is its measure; the **seesaw measurement** is the procedure that computes the score in the real fits
     and compares it with no-link worlds (term 21). "A community link was absorbed" is a *hypothesis* about its cause, one
     of several; the process it would point to is absorption (term 8), the link → memberships direction of rotational
     ambiguity (term 26).
   - **Property of what.** One fit and one **seesaw comparison** (X_{r1} → X_{r2}, {k, l}): an ordered pair of relational
     matrices sharing a facet and an unordered community pair, in the fit's aligned numbering.
   - **What it is not.** Not a property of a single community, entity or relational matrix; not a theorem; not a process;
     not uncertainty (variation across seeds or worlds is the yardstick, not the seesaw); not the link/mixing ambiguity
     itself (term 26), which also exists where no seesaw can occur.
   - **Model level.** Community pair reconstruction ratio (term 9), with p, q the membership shares of the row and column
     entities and the sums over the loss cells of X_r:
     $$\beta_r\{k,l\} = \frac{\sum_{ij} w_{ij}\,\hat x_{ij}}{\sum_{ij} w_{ij}\,x_{ij}}, \qquad w_{ij} = p_{ik}q_{jl} + p_{il}q_{jk}$$
     Seesaw score:
     $$s = \min\big(1-\beta_{r_1}\{k,l\},\;\beta_{r_2}\{k,l\}-1\big)$$
     positive only if the pair is under-reconstructed in X_{r1} and over-reconstructed in X_{r2}. *Why it can arise:* the
     shared facet's memberships enter both matrices; if the fit carries a link of X_{r1} by mixing those memberships, the
     mixing also raises the reconstructed k–l values in X_{r2}, where the data may have no such link (E14). With pinned
     facets (pure entities, diagonal true cores elsewhere) exact absorption is impossible ([R5](plans/ticket107_layer2/proofs_and_checks.md#r5), [R6](plans/ticket107_layer2/proofs_and_checks.md#r6)), so some
     misfit must appear; that it takes the form of a seesaw is possible, not necessary (E14; size not covered, [open item](plans/ticket107_layer2/proofs_and_checks.md#open-approx)).
     *When it cannot arise:* if the absorbing facet takes part in only one relational matrix (term 7), absorption is exact
     and free ([R1](plans/ticket107_layer2/proofs_and_checks.md#r1)).
   - **Worked example (made up).** One fit, pair {1, 2}, X_{r1} = article×article with β = 0.80, X_{r2} =
     article×affiliation with β = 1.05: s = min(0.20, 0.05) = 0.05. The smaller side limits the score. A deficit with no
     excess elsewhere (β_{r2} ≈ 1) gives s ≈ 0: a link the fit missed, not one it absorbed.
   - **Interpretation rule and yardstick** (decided, RL-528). The real score of a comparison is the median over the real
     fits; it is compared with the same comparison in N no-link worlds generated from the fitted model with diagonal cores:
     $$p = \frac{1 + \#\{\text{worlds with } s_w \ge s_\text{real}\}}{N+1}$$
     A model check of "the fitted description without community links is the whole truth": a small p admits a link,
     structure outside the model, or differences in how the worlds were generated; a large p means reproducible without a
     link under that world type, not evidence of no link. Threshold and multiplicity (84 / 60 comparisons) open (point
     2.6 of the RL-538 review).
     *Existence before location (decided 2026-12-11, RL-572–RL-575).* Scores at community pairs sharing a community move
     together (term 9), so the rule is applied in two steps. **Existence** (term 31): for each ordered pair of relational matrices the
     statistic is the largest pair score S (term 33) — raw form primary, scaled form reported beside it — compared with
     the same statistic in each no-link world by the p above; a claim requires S > 0 (scaled form: a positive real score
     at the community pair supplying the maximum), because a negative S with a small p only says the real data are less
     negative than the worlds. **Location** (term 32): which community pairs carry the link; needs planted worlds with
     sets of links (single links, open and closed community triads), to be designed. The community pair supplying S is a
     candidate location, not a location claim.
     *Hypotheses (RL-576).* H0: the real data come from the fitted model with diagonal cores in every relational matrix,
     generated and refitted as the worlds are; under H0 the real statistic is one more draw from the worlds' distribution,
     so P(p ≤ α) ≤ α. H1 (one-sided, not a single model): the real statistic is larger than no-link worlds produce — from
     an absorbed link, structure outside the model, or differences between how the worlds and the real data arise.
     *Recipe (approved 2026-12-11, RL-577/RL-578; updated RL-583–RL-586; applies from the seesaw no-link yardstick,
     step 2).* The real and world statistics must be computed from the same number and kind of fits. **Seesaw no-link
     yardstick, step 1: choice of world type** (80 fits) compared W1 and W2; W2 chosen (owner, RL-584). **Seesaw no-link
     yardstick, step 2: existence test** fits each of 50 W2 worlds M = 50 times (10 hold-out groups drawn inside the
     world × 5 starts; owner, RL-586) and computes the real statistic from all 50 real pipeline-stage-2 K-4 fits (10
     hold-out groups × seeds 1–5), fixed in advance; run in two parts (worlds 1–20, then 21–50). (Earlier records call
     the two steps "stage 1" and "stage 2" of the staged yardstick; renamed RL-596 to avoid confusion with the M1
     pipeline stages.) Number of worlds N sets the simulation error of p, $\sqrt{p(1-p)/N}$ (0.031 at p 0.05 with N 50).
   - **Role by research stage.** *Stages 0–2:* none; the measurement was introduced after K₁ = K₂ = 4 was chosen and uses
     the stage-2 K-4 fits as its real fits; earlier decisions (diagonal cores accepted, no off-diagonal penalty, the K
     choice) would need revisiting only if a link were established, since an absorbed link also changes the memberships of
     the entities at its ends. *Stage 3 (approach comparison, final refit on all data):* the instrument for interpreting
     the reported model's diagonal cores for facets that enter several relational matrices — the article can say "the
     model needs no between-community link here" or "a link is not excluded", never "there is no link"; single-relation
     facets need other measurements (RL-544 options A/B, proposed); author-facet approach comparisons not interpretable at
     present (RL-537). *Stage 4 (100 seeds per approach):* open whether the real score is taken over the stage-4 seeds and
     whether it differs between modes.
   - **Limits.** Blind to single-relation facets; depends on the attribution through soft memberships (sensitivity
     measurement RL-512); causes other than links (relation weighting, sparsity, regularisers); at an interior stationary
     point each entity's relation-weighted residual tie totals across its relational matrices sum to zero, up to a floor
     term and, for children, a small λ_child term ([S2](plans/ticket107_layer2/proofs_and_checks.md#s2); E14), so offsets between relational matrices exist with or
     without community links — the score measures whether they concentrate on
     one community pair beyond the no-link worlds; the real median over many fits is compared with single world fits (not
     like-for-like, RL-554; size measured RL-576: the median single real fit's S 0.078 vs 0.071 for the median over 50
     fits at article×article → article×affiliation; removed in the seesaw no-link yardstick, step 2: existence test,
     RL-577/RL-578).
   - **Related.** Terms 31–35. Relation-level counterpart: the soft closure ratio (E10) below its no-link reference in X_{r1} and above
     it in X_{r2} (RL-503).
   - **Records.** E14; RUN_LOG RL-503, RL-504, RL-510–513, RL-527, RL-528; RL-557, RL-558;
     RL-562; RL-571–RL-578. Proofs and checks: [R1](plans/ticket107_layer2/proofs_and_checks.md#r1), [R5](plans/ticket107_layer2/proofs_and_checks.md#r5), [R6](plans/ticket107_layer2/proofs_and_checks.md#r6), [R12](plans/ticket107_layer2/proofs_and_checks.md#r12), [S2](plans/ticket107_layer2/proofs_and_checks.md#s2) (`plans/ticket107_layer2/proofs_and_checks.md`).
11. **Bridging entity vs community link** — an interpretive pair. A community link raises the cross-community share of
   all members of k (diffuse); bridging entities carry cross-community ties concentrated on themselves (entity-level).
   For single-relation facets the data separate the two only through how cross-community tie cells are spread over the
   entities (term 12), and only under the assumption that a community link applies to every member.
12. **Admissible-link range and homogeneity measurement (single-relation facets)** — agenda decided 2026-12-05; the assistant's
   adaptation (no direct source), descriptive. For the entities of a single-relation facet with at least n_min visible
   tie cells: a tie cell's **partner community** = the main community (largest weighted membership) of the tie's other
   end; an entity's **main partner community** k_j = the community holding most of its tie cells; its **cross count** x_j =
   its tie cells whose partner community is not k_j; **pure** = x_j = 0. Tie cells are counted, not weighted by their
   values. Per k: pooled cross share μ_k = Σ x_j ÷ Σ n_j over the N_k entities with k_j = k (n_j = the entity's tie
   cells). Main communities are read from the fitted weighted memberships, so the partner communities are the fit's, not
   the truth's.
   The **link-only reference** of community k: every member of k sends each of its tie cells to a community other than k
   with the same probability λ, independently, and the cross-community tie cells go to the other communities l with the
   members' pooled shares c_l (Σ_l c_l = 1). Under it a member with n_j tie cells is pure with probability
   $$\pi_j(\lambda) = (1-\lambda)^{n_j} + \sum_{l \ne k} (\lambda c_l)^{n_j}$$
   (all its tie cells in k, or all in one other community l, which then becomes its main partner community), and the
   number of pure members follows a Poisson-binomial distribution with probabilities π_j(λ).
   **Largest admissible community link** λ_max(k): the largest λ for which P(number of pure members ≥ the observed
   number) ≥ 0.05 (exact for N_k ≤ 60, normal approximation with continuity correction above; bisection). λ_max(k) ≥ μ_k:
   all of k's cross-community tie cells could come from one community link (the data cannot choose); λ_max(k) < μ_k: at
   least (μ_k − λ_max(k)) ÷ μ_k of them must be entity-level (mixed memberships or bridging entities). **Link-compatible
   share** = min(λ_max(k), μ_k) ÷ μ_k. λ_max is an upper bound: it uses only the count of pure members.
   **Dispersion index** φ_k = Σ_j (x_j − n_j μ_k)² ÷ (n_j μ_k (1 − μ_k)) ÷ (N_k − 1), the variance of the members' cross
   counts relative to a binomial with the pooled share. Because entities are classified by their own tie cells (k_j is
   the community holding most of them), x_j is selected small and φ_k falls below 1 even in a homogeneous world, so φ_k is
   read against a **simulated homogeneous reference**: each selected member's n_j tie cells are redrawn as a multinomial
   from its k's pooled partner distribution, members are reclassified as in the data, φ is recomputed (100 draws).
   **φ ratio** = φ_k ÷ the reference mean; **φ p** = share of reference draws with φ ≥ the observed φ_k. φ ratio ≈ 1:
   members of k differ no more than one community link would make them differ; > 1: members differ more (entity-level
   heterogeneity). Planted calibration (what λ_max and the φ ratio do in worlds with a known community link): RL-504.
13. **Loading of an entity on a community** — cell U^(f)_ik of facet f's factor matrix (row i = entity i of facet f,
   column k = community k). Non-negative (clamped at 1e-7 after every solver step), with no constraint on the row's sum;
   loadings and core cells are the quantities the solver changes. An entity's **loading row** = its row of U^(f), K cells.
   One loading enters every relation the facet takes part in. *(2026-12-05, owner: "membership row in a factor matrix is
   rather an entity than a community attribute because entities are in rows while communities are in column".)*
14. **Membership shares, main community, k-entity** — entity i's membership shares p_i = (p_i1, …, p_iK): its loading row
   with each column divided by the column's Euclidean norm, multiplied by the column weights, rescaled to sum to 1
   (section "Column weights and reconstructed tie weight"); a post-fit measure, not a solver variable. Equivalently
   (column norms cancel; checked numerically 2026-12-06 against `fit/terms.weighted_membership`, difference 1e-16):
   $$p_{ic} = \frac{U^{(f)}_{ic}\,v_c}{\sum_{d=1}^{K} U^{(f)}_{id}\,v_d}, \qquad v_c = \Big(\sum_{r \ni f} \big\lVert U^{(g_r)} Z^{(r)}[c,:]^{\top} \big\rVert^2\Big)^{1/2}$$
   (g_r = r's other facet; Z^(r)[c, :] = row c of the core matrix, written with f as its row facet; columns below the
   cut-off get v_c = 0). The column factor v_c is the same for every entity of facet f and is set by the other facets'
   factor matrices and the core matrices, not by facet f's own loadings (exception: article×article, where articles are
   also the other facet). Hence: (1) the K shares sum to 1, so if p_ik rises by δ, the sum of the other K − 1 shares falls
   by δ — not necessarily each of them (owner's correction, 2026-12-06): if only U^(f)_ik changes, each other share falls
   in the same proportion; if several loadings of the row or the column factors change at once, some other shares can
   stay or rise. (2) One entity's loadings do not enter another entity's shares of the same facet; entities' shares change
   together only through the solver (term 13 and E14). **Main community** of entity i = the
   community with its largest share. A **k-entity of facet f** (k-child, k-article, k-parent, k-journal, …) = an entity
   of facet f whose main community is k; say whether the main community is read from the truth (planted worlds, toys)
   or from the fit. Mixed membership (term 5) = more than one sizeable share.
15. **Psychology data set** *(2026-12-09, owner's language clean-up, RL-529; replaces "trial articles")* — the articles
   of the first M1 trial: corpus articles whose OpenAlex primary-topic field is Psychology, after the exclusions decided
   2026-10-26 (design doc addendum, RL-193–199); 2,136 articles in the build `psych_trial_v3`. An author's **article count**
   = the number of these articles with a kept byline of that person.
16. **Person** — an author identity built from OpenAlex author IDs and ORCIDs under the identity rules R1–R6
   (`fullscale_pipeline/AUTHOR_IDENTITY.md`); bylines whose OpenAlex ID failed the rules are dropped from the author facet
   and from article×article ("kept bylines" = the others). 10,052 persons in the Psychology data set.
17. **Article×article tie** *(owner 2026-12-09, RL-531: "article*article tie is a better word use - far more exact"; replaces "co-authorship tie", which suggests collaboration between people, and "shared-author tie" (RL-529/530 records), retired)* — a tie
   (term 1) of approach 2's article×article matrix: articles A and B are tied when at least one person has a kept byline
   on both. It records the same person on two articles, not two people working together. Tie weight (decided 2026-10-27 /
   2026-11-01): x_AB = [Σ over shared persons p of 1/(n_p − 1)] ÷ |S_A ∪ S_B| ÷ (s_A s_B)^¼ (n_p = p's article count;
   S_A = A's persons; s_A = Euclidean norm of A's row before the last step). 1,107 tied article pairs (2,214 non-zero
   cells, both triangles). A person's **part** of a tie = x_AB × (1/(n_p − 1)) ÷ Σ_shared 1/(n_q − 1) (exact split).
18. *(RETIRED 2026-12-09, owner, RL-530: "block of a person" and "block author" duplicated plain phrases. Write instead
   **"authors with more than two articles"** (persons with article count n_p > 2; 158 in the Psychology data set) and
   **"the set of all article pairs written by an author with more than two articles"** (n_p(n_p − 1)/2 pairs per author,
   all tied through that author). Earlier records using the retired words mean exactly these.)*
19. **Data source of a result** *(RL-529; letter labels (A)/(B)/(C) RETIRED by the owner 2026-12-09, RL-531: "we better not
   use provenance labels. Each of them stands for 2 words, so we can use the full 2 words names instead")* — say which
   source a number rests on, by its full name: **data only** (matrices, author lists; no model); **real fits** (fits to
   the real data; they supply dimensions, loadings, memberships, β); **planted worlds** (artificial data generated from
   real fits, then refitted; they supply reference distributions and calibration rates). And say whether a finding is
   about **the method** (follows from the model's form or the measure's construction, so it holds for other data) or
   about **our data** (Psychology data set, approach, K, these fitted dimensions).
20. **Author-facet approach; article×article approach** *(owner 2026-12-09, RL-532: "I agree with author-facet approach and
   article*article approach namings")* — the full names of approach 1 and approach 2. **Author-facet approach** (approach
   1): authors are a facet; social relations author×article, author×affiliation, article×journal. **Article×article
   approach** (approach 2): no author facet; authors enter only through article×article ties (term 17); social relations
   article×article, article×affiliation, article×journal. Records before RL-532 use the numbers.
21. **Measure; measurement; interpretation** *(owner 2026-12-09, RL-533: "Measures are instruments like AP which have
   their values. Measurements are procedures we do after fit in which we apply the measures"; restructured 2026-12-11,
   RL-560)*
   - **Status.** Decided 2026-12-09 (RL-533). Replaces the word "reading", which had been used in all three senses and is
     not used in new text (owner's correction 2026-12-11, RL-559).
   - **Definition.** A **measure** is an instrument with a stated formula and a value (AP, β, the seesaw score, a
     membership share, an empirical p-value). A **measurement** is a procedure that applies measures, after the fit or to
     the data. An **interpretation** is what we conclude from measured values.
   - **Class.** Terms about the research process, used to classify every quantity, procedure and conclusion in the
     records. The *class* field of glossary entries (entry structure, RL-559) also uses: **observed pattern** (a property
     of data or of a fit that a measure detects, e.g. the seesaw), **hypothesis** (a proposed cause or state of the truth,
     not observed directly, e.g. absorption in real data), **theorem** (a proven statement, e.g. R5), **process** (a change
     in the model or the optimisation, e.g. absorption in a planted world's fit).
   - **Property of what.** Not a property; a classification.
   - **What it is not.** A measure is not its interpretation: β < 1 is a measured value; "a community link was absorbed"
     is an interpretation of it, one of several.
   - **Model level.** Not applicable.
   - **Worked example (made up).** Measure: the seesaw score s. Measurement: compute s for every seesaw comparison in the
     real fits and in no-link worlds, and the empirical p per comparison. Interpretation: "a small p admits a community
     link, structure outside the model, or differences in how the worlds were generated".
   - **Role by research stage.** All stages. The research level's "measurement" part (SESSION_PROTOCOL §L item 7) covers
     the measurement of the data (e.g. building article×article ties with the tie-weight formula) and post-fit
     measurements.
   - **Limits.** Older records use "reading" for any of the three; file and job names (`readings.json`, re-readings job)
     keep the old word.
   - **Related.** Terms 9, 10; SESSION_PROTOCOL §L.
22. **Relative link strength** *(owner 2026-12-10, RL-548: "relative link strength: approve"; proposed RL-546, scale
   check RL-547)* — a core-matrix cell compared with the two within-community cells it joins. Same-facet relational
   matrices (same factor matrix at both ends, e.g. article×article): $Z_{kl}/\sqrt{Z_{kk}Z_{ll}}$ on the symmetric part
   (Z + Zᵀ)/2. Relational matrices joining two facets: $\sqrt{Z_{kl}Z_{lk}/(Z_{kk}Z_{ll})}$ (geometric mean over both
   directions). Both forms are unchanged when columns are rescaled; the single-direction form is not for two-facet
   matrices (SymPy, RL-547; [R8](plans/ticket107_layer2/proofs_and_checks.md#r8)). Defined only for cores that contain community links (planted truth, or a hypothetical core
   with links put back); real fits have diagonal cores, where it is 0. Use: state when a link can be absorbed in a
   same-facet matrix (open community triad, term 23: squared relative link strengths of k–m and l–m sum to at most 1),
   and describe planted link strengths without scale. *[2026-12-11, RL-562: the triad condition assumes the diagonal is
   observed ([R7](plans/ticket107_layer2/proofs_and_checks.md#r7)); our article×article diagonal is masked, where no single-matrix condition is established
   ([R7′](plans/ticket107_layer2/proofs_and_checks.md#r7p)); for our data the relevant result is [R6](plans/ticket107_layer2/proofs_and_checks.md#r6) (articles also enter other relational matrices).]*
23. **Open / closed community triad** *(owner 2026-12-10, RL-548: "I would use network science language and use
   open/closed community triads. It does not imply that what applies for triads applies for communities. Just is shorter
   to say than configuration"; replaces "open / closed configuration" of RL-546)* — three communities k, l, m of one core
   matrix. **Open community triad:** two community links share one community (k–m and l–m) and the third pair (k–l) has
   none. **Closed community triad:** all three pairs are linked. The name is borrowed from network science for brevity
   only; results about triads of entities are not implied for communities.

24. **Separable factor matrix** *(literature term, documented at the owner's request, RL-554)* — a factor matrix with a pure
   entity for every community (a row c·e_kᵀ, c > 0); equivalently the cone of its rows is the whole non-negative orthant.
   Saha, Barbarino & Gillis (2025) Def. 2.5; Fu, Huang, Sidiropoulos & Ma (2019) Def. 2. Used in
   `plans/ticket107_layer2/identifiability_results.md` (results R2–R6).
25. **Sufficiently scattered factor matrix (SSC)** *(literature term, RL-554)* — the cone of its rows contains the
   second-order cone {x ≥ 0 : eᵀx ≥ √(K−1)‖x‖₂} (touching every facet of the orthant), plus a regularity condition; rows
   spread enough, no pure entity needed. Separable ⇒ sufficiently scattered ⇒ full column rank. Huang, Sidiropoulos &
   Swami (2014); Fu et al. (2019) Def. 3; Saha et al. (2025) Def. 2.7. If both factors of an NMF are sufficiently
   scattered, every exact non-negative factorisation of the same size equals the truth up to relabelling and rescaling
   ([R3](plans/ticket107_layer2/proofs_and_checks.md#r3); statement: identifiability_results.md).
26. **Rotational ambiguity between the core and the factor matrices** *(owner 2026-12-11, RL-557: "I approve your
   Withdraw proposal 1. proposal"; literature term replacing the proposed "exchange between core and memberships",
   RL-555/556)* — the same reconstructed values can be described with a transformed core and the inverse transformation
   in the factor matrices (Kolda & Bader 2009, SIAM Review 51(3), §4.3, Tucker models; "rotational ambiguity" in NMF:
   "rotation" = any invertible transformation; non-negativity limits it). *[RL-558: "rotational" is the literature's word (factor analysis, Thurstone 1935, 1947: rotating the factor axes) for any invertible change of community axes; absorbing a link is an oblique change (axes tilt towards each other), not a rigid rotation.]* Two directions: link → memberships
   (absorption, term 8) and memberships → link (term 27). Factor-analysis counterpart: fixing non-zero cross-loadings at 0
   "usually lead[s] to overestimated factor correlations" (Asparouhov & Muthén 2009, SEM 16(3), p. 398). Proofs and checks:
   the identity [R1](plans/ticket107_layer2/proofs_and_checks.md#r1); with a pure entity for every community, the only rigid rotations that keep memberships
   non-negative are relabellings ([R11](plans/ticket107_layer2/proofs_and_checks.md#r11)), and non-negative transformations with non-negative inverses are
   relabellings and rescalings ([R9](plans/ticket107_layer2/proofs_and_checks.md#r9)).
27. **False between-community link** *(owner 2026-12-11, RL-557: "for planted worlds, I think we better use false
   between-community link"; replaces "false detection" of RL-503 for planted worlds)* — an off-diagonal core cell in a fit
   of a planted world whose true core has no link there (the memberships → link direction of term 26, measured where the
   truth is known). Exact version impossible when both facets have a pure entity for every community ([R10](plans/ticket107_layer2/proofs_and_checks.md#r10)).
28. **World / real tie-count ratio** of an entity *(owner approved 2026-12-11, RL-570; proposed RL-569)* — the entity's
   tie count in a planted or no-link world divided by its tie count in the real data. Tie count = number of tied cells
   (visible and hidden) in its rows or columns, per relation or summed over the relations it enters. Property of an
   entity in one world. 1 = kept; 0 = left without ties. Used to describe how a world generator treats an entity's amount
   of observation (design: [degree-preserving worlds](plans/ticket107_layer2/degree_preserving_worlds.md)).
29. **Retained real-tie share** of a world relation *(owner approved 2026-12-11, RL-570)* — the share of the world's ties
   in relation r that are also ties of the real data (same row entity, same column entity). Property of one generated
   relation matrix. A generator diagnostic: its level under the generator's own target distribution is reached from any
   start; a level above that marks a chain that still remembers the real ties (check C3).
30. **Within-community tie share** *(owner approved 2026-12-11, RL-570; owner's name)* — for a relation r with tie set T
   and memberships p (row facet) and q (column facet), each a share vector over the K communities summing to 1:

$$
\frac{1}{|T|}\sum_{(i,j)\in T}\;\sum_{k=1}^{K} p_{ik}\, q_{jk},
$$

   the mean over ties of the co-membership of the tie's two ends (the chance that both ends fall in the same community
   if each draws one community from its own profile; "Measures on membership distributions" below). Property of a tie
   set under a given set of memberships; unweighted by tie value. Comparable across tie sets only under the same
   memberships (e.g. real data vs worlds generated from those memberships). Reference point: a tie set whose ends are
   paired at random gives about Σ_k p̄_k q̄_k (p̄, q̄: mean profiles of the two facets), 0.25 at K = 4 when the communities
   are of equal size (check C3's randomised start: 0.25–0.30).

31. **Existence claim** *(owner 2026-12-11, RL-572: "I approve the split into existence and location"; entry RL-578)* — the
   claim that the no-link description fails somewhere in the core matrices of one ordered pair of relational matrices (X_{r1} → X_{r2},
   sharing a facet): its largest pair score S (term 33) is positive and its p against the no-link worlds is below the
   threshold α (open, point 2.6 of the RL-538 review). Class: an interpretation (term 21) of the existence measurement.
   Property of an ordered pair of relational matrices in one approach. It says that a set of links (term 34) — or another departure
   from H0 (term 10) — is needed somewhere for this relation pair; it does not say which community pairs carry it
   (location claim, term 32), and a large p is not a claim of no link. Also defined for the whole model (largest score
   over all relation pairs, "a link somewhere in the model"). Records: RL-572, RL-575, RL-576.
32. **Location claim** *(owner 2026-12-11, RL-572; entry RL-578)* — the claim that a link sits at particular community
   pairs of a relational matrix. Class: an interpretation (term 21). Made only after an existence claim (term 31) for
   that relation pair, and only with a measurement calibrated on planted worlds containing sets of links (single links,
   open and closed community triads; to be designed after the W2 fits), because scores at community pairs sharing a
   community move together (term 9). The community pair supplying the largest pair score is a candidate location, not a
   location claim. Records: RL-571, RL-572.
33. **Largest pair score** S of an ordered pair of relational matrices *(approved by the owner 2026-12-11, RL-573: "I approve largest pair
   score"; forms decided RL-575: "yes, raw primary with scaled beside, require S > 0"; recipe approved RL-578)*
   - **Definition.** The largest seesaw score (term 10) over the community pairs of one ordered pair of relational matrices.
   - **Class.** A *measure* (term 21); its comparison with no-link worlds is the existence measurement (term 31).
   - **Property of what.** One ordered pair of relational matrices (X_{r1} → X_{r2}, sharing a facet) and one set of fits: the real
     fits of the recipe, or one world's fits.
   - **What it is not.** Not a location (term 32). Not min-p (each pair's own p, then the smallest; Westfall & Young
     1993): not adopted now, because with 50 worlds and 6 community pairs its smallest attainable value is about
     0.04–0.14 (RL-574).
   - **Model level.** With s{k,l} the seesaw score of community pair {k,l}, summarised over the recipe's fits by the
     median (one fit: the value itself):
     $$S = \max_{k<l}\ \operatorname{median}\ s\{k,l\}, \qquad
       \tilde S = \max_{k<l}\ \frac{\operatorname{median}\ s\{k,l\} - \mu_{kl}}{q_{kl} - \mu_{kl}}$$
     raw form S (primary) and scaled form S̃ (beside it), with μ_kl and q_kl the median and 95th percentile of the
     comparison's scores over all no-link worlds, so each community pair is measured on its own no-link scale. A
     community pair enters only where β is computed in both matrices (attributed tie count ≥ 25, term 9). Taking the
     maximum needs no matching of community numbers between real and world fits.
   - **Worked example (made up).** K = 4, six community pairs with real median scores {0,1} −0.10, {0,2} 0.01,
     {0,3} −0.05, {1,2} 0.06, {1,3} 0.00, {2,3} −0.02: S = 0.06 at {1,2}. If 4 of 50 worlds have S_w ≥ 0.06,
     p = (1 + 4)/51 = 0.098. Scaled: with μ_12 = 0.03 and q_12 = 0.07 at {1,2}, s̃ = (0.06 − 0.03)/0.04 = 0.75.
   - **Interpretation rule and yardstick.** As term 10: p = (1 + #{worlds with S_w ≥ S})/(N + 1); a claim only if
     S > 0 (scaled form: a positive real score at the community pair supplying S̃). Raw and scaled forms pointing to the
     same community pair strengthen a candidate; where they disagree, the result depends on which community pairs are
     noisy. Threshold α open.
   - **Role by research stage.** *Stages 0–2:* none. *Stage 3:* the existence statistic of the seesaw measurement.
     *Stage 4:* open, as term 10.
   - **Limits.** The real and world statistics must use the same recipe (number and kind of fits): the maximum of noisy
     values is pushed up by noise (RL-576: 0.078 for one real fit vs 0.071 for the median over 50 fits); until the seesaw
     no-link yardstick, step 2: existence test, the real statistic is a median over 50 fits and each world's a single fit (RL-577/RL-578). Each world's own scores
     enter the scale it is measured on (small with 50 worlds).
   - **Related.** Terms 9, 10, 31, 32; E14.
   - **Records.** RL-572–RL-578; `fullscale_pipeline/m1/fit/existence_step_rl572.py`.
34. **Set of between-community links in core tensor Z** *(owner's name 2026-12-11, RL-572: "I'd use set of between
   community links in core tensor Z. Otherwise it can be confused woth core-periphery models"; scope across relations,
   RL-573; "core tensor Z" kept, RL-574)* — core tensor Z is the collection of all relations' cores Z^(r); each is a
   slice whose order (number of modes) equals the number of facets the relation joins — 2 for every current relation, a
   K × K core matrix (Kolda & Bader 2009, SIAM Review 51(3): 455–500; there "rank" means CP rank). The set is all
   community links (term 3) in all slices. Property of a model (a planted truth or a fit); for real data a hypothesis
   about the truth; empty in our real fits (diagonal cores). Defined across relations because only differences between
   slices are identifiable: links identical in every slice a facet enters are the same model as mixed memberships of
   that facet's entities ([R12](plans/ticket107_layer2/proofs_and_checks.md#r12); term 8). Not a core–periphery structure.
35. **Swap chain** *(documented 2026-12-11 in the world-generation design, RL-571; entry RL-578)* — the sampler of the
   degree-preserving no-link worlds W1/W2: a chain (a sequence of tie arrangements, each step depending only on the
   current one) whose step proposes to swap the ends of two ties — interchanges in two-facet relational matrices,
   double-edge swaps in article×article, exchange of two articles' journals in article×journal — and accepts the swap by
   the Metropolis rule (Metropolis, Rosenbluth, Rosenbluth, Teller & Teller 1953, J. Chem. Phys. 21: 1087; Hastings 1970,
   Biometrika 57: 97–109). Every swap keeps every entity's tie count; the chain's stationary distribution is the W0
   distribution conditioned on the real tie counts, P(ties) ∝ Π over ties of (e^λ_ij − 1). Connectivity of 0/1 matrices
   with fixed row and column sums under interchanges: Ryser (1957), Can. J. Math. 9: 371–377. Property of a world
   generator. Length: 50 sweeps (one sweep = as many proposals as the relation has ties). Checks C1 (small-case
   exactness), C3 (same level from two starts): [design §3.0 and §6](plans/ticket107_layer2/degree_preserving_worlds.md). Records: RL-569–RL-571.

36. **Summed seesaw score** S_Σ of an ordered pair of relational matrices *(proposed RL-587; approved by the owner 2026-12-12, RL-590:
   "I approve the concepts you proposed")*
   - **Status.** Approved as a measure; its role in the stage-2 test (beside or instead of term 33) not decided.
   - **Definition.** The sum of the positive seesaw scores over all community pairs of one ordered pair of relational matrices
     X_{r1} → X_{r2}: the total seesaw evidence, whichever pairs carry it.
   - **Class.** A measure (term 21), computed after the fit.
   - **Property of what.** One ordered pair of relational matrices of relational matrices sharing a facet, summarised over a recipe's
     fits (one fit: the fit itself).
   - **What it is not.** Not a location claim (term 32): it does not say which community pairs carry the evidence. Not a
     count of links.
   - **Model level.** With s{k,l} the seesaw score (term 10), summarised over the recipe's fits by the median as in term 33:
     $$S_\Sigma = \sum_{k<l} \max\big(0,\ \operatorname{median}\ s\{k,l\}\big)$$
     Pairs with no seesaw contribute 0; K(K−1)/2 pairs (6 at K = 4).
   - **Worked example (made up).** Median scores {0,1} −0.10, {0,2} 0.01, {0,3} −0.05, {1,2} 0.06, {1,3} 0.00,
     {2,3} −0.02: S_Σ = 0.01 + 0.06 = 0.07 (S = 0.06). A spread pattern with 0.03 at each of {0,1}, {1,2} and {0,2}
     and no positive score elsewhere: S_Σ = 0.09, S = 0.03.
   - **Interpretation rule and yardstick.** As term 10 and 33: p from the same measure in no-link worlds with the same
     recipe. S_Σ ≥ 0 always, so the condition S > 0 of term 33 becomes: at least one positive median score
     (S_Σ > 0); the evidence is the comparison with the no-link worlds, as for S.
     Threshold α open.
   - **Role by research stage.** *Stages 0–2:* none. *Stage 3:* candidate existence statistic for link sets spread over
     several community pairs (open triads, one community linked to several others; RL-546, RL-571).
   - **Limits.** Pools noise from pairs without evidence, so it can lose power against a single-pair link; positive parts
     of medians, so the no-link value is above 0.
   - **Related.** Terms 10, 31, 33, 34, 37; E14.
   - **Records.** RL-587, RL-589, RL-590.
37. **Per-dimension seesaw score** s_k of community (latent dimension) k *(proposed RL-589; approved by the owner
   2026-12-12, RL-590)*
   - **Status.** Approved as a measure; location use needs planted link-set worlds (not designed).
   - **Definition.** For one ordered pair of relational matrices X_{r1} → X_{r2}, the sum of the positive seesaw scores of the community
     pairs that include k: the seesaw evidence involving dimension k. S_dim = max_k s_k is its largest value.
   - **Class.** A measure (term 21), computed after the fit.
   - **Property of what.** One community k and one ordered pair of relational matrices, summarised over a recipe's fits; S_dim: the
     ordered pair of relational matrices.
   - **What it is not.** Not independent across k: every community pair enters two dimensions' scores. Not a location
     claim on its own.
   - **Model level.**
     $$s_k = \sum_{l \ne k} \max\big(0,\ \operatorname{median}\ s\{k,l\}\big), \qquad S_\text{dim} = \max_k s_k$$
   - **Worked example (made up).** With the medians of term 36: s_0 = 0.01, s_1 = 0.06, s_2 = 0.07, s_3 = 0;
     S_dim = 0.07 at dimension 2.
   - **Interpretation rule and yardstick.** As term 36 for S_dim. A large s_k with small scores at the other dimensions
     would point to dimension k being linked differently in the two relational matrices; which dimension, only after
     planted link-set worlds show how often a link at k gives the largest s_k.
   - **Role by research stage.** *Stages 0–2:* none. *Stage 3:* candidate statistic for one community linked to several
     others in one relation only.
   - **Limits.** As term 36; uncalibrated for location.
   - **Related.** Terms 10, 32, 33, 34, 36.
   - **Records.** RL-589, RL-590.

38. **Seesaw profile** of an ordered pair of relational matrices *(proposed RL-593; approved by the owner 2026-12-12,
   RL-594: "I approve both proposed concepts")*
   - **Status.** Approved as a measure; uncertainty intervals and scale to be fixed when the location step is designed.
   - **Definition.** The K(K−1)/2 seesaw scores of one ordered pair of relational matrices X_{r1} → X_{r2}, each on its own
     no-link scale (scaled form of term 33), reported together with uncertainty intervals across fits: a measured, not
     binary, description of where the seesaw evidence lies.
   - **Class.** A measure (term 21). **Property of what.** One ordered pair of relational matrices under one recipe.
   - **What it is not.** Not a map of links: because of spillover between community pairs sharing a dimension (term 9),
     a high value at {k, l} can come from a link elsewhere.
   - **Model level.** The vector (s̃{k,l})_{k<l}, s̃{k,l} = (median s{k,l} − μ_kl)/(q_kl − μ_kl), with intervals.
   - **Worked example (made up).** K = 4: s̃ = 1.3 at {1,2}, 0.8 at {1,3}, ≤ 0.2 elsewhere: most excess at {1,2}, some
     at {1,3}.
   - **Interpretation rule and yardstick.** Read only after an existence claim (term 31), at the resolution the data
     support (ordered pair of relational matrices → dimension, term 37 → community pair); link locations only through
     term 39.
   - **Role by research stage.** *Stage 3:* location step of the seesaw measurement (not designed).
   - **Limits.** Pairs are correlated; scaled values depend on the no-link worlds.
   - **Related.** Terms 10, 32, 33, 37, 39. **Records.** RL-593, RL-594.
39. **Compatible set of link configurations** *(proposed RL-593; approved by the owner 2026-12-12, RL-594)*
   - **Status.** Approved as a concept; needs planted link-set worlds (not designed).
   - **Definition.** The planted sets of between-community links (single links, chains, one dimension linked to several
     others, at several strengths) whose expected seesaw profile (term 38) is consistent with the real profile, judged
     against the planted worlds' own spread: the form a location claim (term 32) takes.
   - **Class.** An interpretation rule's output (term 21). **Property of what.** The real data, given a family of planted
     link-set worlds and one approach.
   - **What it is not.** Not a single best location; not unconditional: it presumes an existence claim and that the
     departure is a link (RL-593, B0).
   - **Model level.** For each planted configuration c, the distribution of profiles over its worlds; c is compatible if
     the real profile lies inside that distribution at a chosen level.
   - **Worked example (made up).** The real profile is compatible with a link at {1,2} and with links 1–2 and 2–3, not
     with a link at {0,3}: claim "{1,2}, possibly with 2–3".
   - **Interpretation rule and yardstick.** Planted link-set worlds of type W2 (degree-preserving, real tie values) with links in one
     relational matrix only (R12).
   - **Role by research stage.** *Stage 3:* location claim of the seesaw measurement.
   - **Limits.** Only configurations that were planted can be found compatible.
   - **Related.** Terms 32, 34, 38. **Records.** RL-593, RL-594.

40. **Per-entity degree term** d^(r) of a social relational matrix *(proposed RL-614; approved by the owner 2026-12-12, RL-615:
   "I also approve the concept you proposed")*
   - **Status.** Approved as a concept; not in the model, not scheduled (owner: possible later improvement). Not used in
     stage 4.
   - **Definition.** A vector of non-negative, entity-specific scale factors d^(r)_i that enters only relational matrix X_r,
     so the fit can match each entity's tie total in X_r without changing its loadings (its memberships in every relation).
   - **Class.** A model component (a proposed extension of the model; term 21 classes do not cover model parameters).
     **Property of what.** One relational matrix of one approach, at the entities of one facet.
   - **What it is not.** Not a regulariser (it is fitted to X_r, not a penalty); not a column weight (one value per entity,
     not per community); not the degree-only reference (E11), which has no communities.
   - **Model level.** For the same-facet matrix article×article:
     $$\hat x_{ij} = d_i\, d_j \sum_k\sum_l U^{(\text{article})}_{ik}\, Z^{(r)}_{kl}\, U^{(\text{article})}_{jl}$$
     for article×affiliation the factor multiplies the article side only. A common factor of all d_i can be moved into
     Z^(r), so the vector is fixed up to scale (for example, geometric mean 1). Because U^(article) also enters the semantic
     relations, d^(r) is not absorbable into U^(article): it is the extra freedom that lets X_r's row totals differ from the
     article's overall loading mass.
   - **Worked example (made up).** Articles A and B have equal loadings, but A has 4 co-author ties and B 1. Without d the
     fit gives both the same co-author weight; with d_A = 2, d_B = 0.5 (geometric mean 1) A's reconstructed row total is 4×
     B's, as observed.
   - **Interpretation rule and yardstick.** Would be judged as in RL-614: c of X_r against the degree-only reference, and
     held-out AP where X_r has hidden cells (article×affiliation), with seed SD as yardstick.
   - **Role by research stage.** None yet. Motivation: RL-609 (organisations: approach 2's article×affiliation row totals
     Spearman 0.09) and RL-614 (article×article: the fit loses to degree-only by 18 %, while the fitted communities with true
     row totals beat it by 15–17 %).
   - **Limits.** Adds N_f parameters per relational matrix; may let a matrix's degree pattern be fitted without community
     information (a check would compare memberships with and without it).
   - **Related.** E11 (degree-only reference); "Regulariser" (section Regularisers), the alternative the owner would also
     consider for article×article. **Records.** RL-609, RL-614, RL-615.

**Entry structure (owner, 2026-12-11, RL-559)** — restructured entries (so far terms 8, 9, 10, 21, 33, 36–39) have the fields: status;
definition; class (term 21); property of what; what it is not; model level; worked example (made up — results belong to
the records); interpretation rule and yardstick; role by research stage; limits; related; records. Fields that do not
apply say so. A smaller glossary for the article submission is a future task.

**Notation note (owner, 2026-12-10, RL-550)** — "relational matrix" means a matrix joining two different facets unless
stated otherwise; one facet on both sides (article×article) = "same-facet relational matrix". Different relational matrices
are written X_{r1}, X_{r2}, …; the prime ′ marks only a changed version of the same object (U′ = U S). Older entries using
r, r′ are read as r1, r2. **Ordered pair of relational matrices** (owner's wording 2026-12-12, RL-592; replaces "ordered relation
pair") — two relational matrices sharing a facet, taken in a fixed order X_{r1} → X_{r2}: X_{r1} is tested for
under-reconstruction of a community pair's ties (β < 1, where a link would sit), X_{r2} for over-reconstruction (β > 1,
where the imitating mixed loadings add ties); swapping the order is a different comparison. 14 in approach 2, 10 in
approach 1. Not a cell of a relational matrix.

## Explanations — answers to frequent questions *(started 2026-11-17 at the owner's request)*

Fuller answers to questions that come up repeatedly. Before explaining one of these again, the assistant points to the
entry to re-read and adds only what is new. Each entry: the question, the answer, a worked example, and its limits.
**These entries are explanations, not the record** (owner, 2026-11-18). Where an entry differs from the code, RUN_LOG,
FINDINGS or the design doc, those are right and the entry is corrected.

### E1. Which community does a tie belong to? (attribution of reconstructed tie weight to community pairs)

*Asked 2026-11-17 as "how do we know the tie × community membership?". Naming:* a tie does not belong to one community.
What the model gives is a split of each **reconstructed** tie value over **pairs** of communities, one community from
each facet of the relation. Name used here: **attribution of reconstructed tie weight to community pairs** (the parts
part(k,l)).

**How.** The reconstructed value of a cell (author i, organisation j) is a sum over community pairs:
x̂_ij = Σ_k Σ_l U_ik × Z_kl × U'_jl (U = authors' factor matrix, U' = organisations', Z = the relation's core matrix). Each
term is the part of that cell built through the pair (author community k, organisation community l). Summed over all
cells of the relation (observed rows × all columns, with or without an observed tie, hidden cells included) this gives
part(k,l) = Z_kl × Σ_i U_ik × Σ_j U'_jl, and Σ_kl part(k,l) = T_r. From the K × K table of parts: presence (half credit:
own block + half of every shared block), off-diagonal share, effective number of partner communities.

**Worked example** (made up, K = 3). Author i: loadings 0.8 on community 1, 0.2 on 2. Organisation j: 1.0 on community 3.
Core: Z_13 = 0.5, Z_23 = 0.1, all other cells 0. x̂_ij = 0.8 × 0.5 × 1.0 + 0.2 × 0.1 × 1.0 = 0.40 + 0.02 = 0.42 → 0.40
to the pair (1, 3), 0.02 to (2, 3). If, summed over all cells, author community 1's whole row of parts lies in
organisation column 3, author community 1 has one partner community.

**Weighting (asked 2026-11-17: "do we account for domain and/or facet weights, as well as other weighting?").**
- *Indirectly, yes:* everything that shapes the fit shapes U and Z and so the parts — tie values from the build (tf,
  damping and other weighting schemes), each relation's Frobenius normalisation, and the relation weights w_r in the
  loss (0.5 ÷ number of relations per domain; journal multiplier). Example: a larger weight on article×journal makes the
  fit spend more on journals, which changes U and Z.
- *Directly, no:* the parts of a fit are computed from its U and Z for each relation on its own and read as shares of
  that relation's T_r; w_r is not applied. Presence in a domain is the plain mean over the domain's relations (equal
  weight, decided 2026-11-07); facet presence the plain mean over the relations touching the facet; weighted
  memberships (column weights) sum over relations without w_r; no entity is weighted.
- Other conventions: core cells at the positivity floor (≤ 1e-7) count as 0; rows with no data (missing affiliation or
  journal) are left out of the row sums; the effective number of partners averages communities by their tie weight.
- Trade-off: measuring with w_r would show what the loss emphasised; measuring without shows each relation on its own terms
  (the decided choice for presence).

**The table of parts is not the core matrix** (asked 2026-11-17). Z_kl is the strength of the tie between community k of
one facet and community l of the other **per unit of loading**; part(k,l) = Z_kl × (sum of the first facet's loadings on
k) × (sum of the second facet's loadings on l) is how much reconstructed tie weight actually goes through the pair.
Example: Z_13 = 0.5 but organisation community 3 has loadings summing to 0.01 → part(1,3) is small; Z_23 = 0.05 with
loading sums 40 and 30 → part(2,3) = 60 is large. Z also depends on the scale freedom (a column of U multiplied by c,
the matching row of Z divided by c, nothing reconstructed changes; ticket 79), the parts do not.

**Limits.** The parts belong to the model's reconstruction, not to the observed ties; they are not "explained variance".
They depend on the numbering of communities across facets (E2), except the effective number of partners.

### E2. Why are communities renumbered after the fit, and how? (numbering freedom, alignment)

*Asked 2026-11-17.* **Cause:** (1) the model leaves each facet's numbering free (entry "Numbering freedom"); (2) our
post-fit measures and R-A treat the same number as one community in every facet (presence by domain, mono-domain rule,
detachment, Track A/B matching of stacked facets); (3) the fit's numbering comes only from the start, and on the social
side it is not kept: the social core matrices start random, so from the first step author community 4 is tied to a mix
of article communities, and an author column can end closest to another article column (KL author×article: 44% of the
tie weight off matching numbers as fitted, 8% after alignment). Result without alignment: "community 4" can combine one
group's articles with another group's authors, differently in each seed.

**Worked example** (made up, K = 3). Author communities 1 = physics, 2 = biology, 3 = economics. The fit puts physics
organisations in organisation column 2, biology in 3, economics in 1; the core ties author 1 → organisation 2, 2 → 3,
3 → 1, nothing on the diagonal. Reconstructed ties are right, but read by number "community 1" = physics authors +
economics organisations, the off-diagonal share is 1 and every community looks detached from its organisations.
Renaming organisation columns 2 → 1, 3 → 2, 1 → 3 (and the core's columns the same way) makes the core diagonal,
changes no reconstructed value, and community 1 = physics authors + physics organisations. Real case: KL approach 1,
author×affiliation, share on matching numbers 0.23 as fitted → 0.96 aligned, ≈ 1.04 partner communities.

**Is the aligned numbering "the correct" one?** Not in the model's own terms: every numbering gives the same loss, so the
fit has no correct or wrong numbering, and nothing in the fit is corrected. The error was in our *interpretation* of the fitted
numbering as if one number were one group across facets (R-A). Alignment chooses, for each facet, the numbering under
which community k is the community most strongly tied (by reconstructed tie weight) to community k of the facet it is
matched to, ending at the articles. Where the structure is one-to-one (KL) this yields a numbering under which one number
is one group in every facet; where it is spread (squared error) no numbering can do that, and the match strength shows
how far it succeeds.

**Main partner, shared main partner** (asked 2026-11-17). In the table of parts of author×affiliation (rows: author
communities, columns: organisation communities), an author community's **main partner** is the organisation community
with the largest part in its row. Two author communities have a **shared main partner** when both rows peak in the same
column: the authors of both communities are tied mainly to organisations that belong to the same organisation community
(e.g. two topic groups at the same set of universities). One-to-one alignment can give that column the number of only
one of them; the other keeps its own number on an organisation column that carries almost nothing and reads as
"detached". Measured (RL-262): KL approach 1, 68 of 80 detached author communities are of this kind.
*Why "main partner" at all under a soft partition* (asked 2026-11-17): the substantive, soft quantity is a community's
whole row of parts (how its tie weight divides over the other facet's communities; summarised by the number of partner
communities). The main partner matters only because a numbering is hard — each community gets one number — so
alignment must pick one partner per community. Under KL the main partner carries most of the row (≈ 0.96 of the weight
for author×affiliation) and little is lost; under squared error it carries about 0.4–0.6 and the hard choice is lossy
(low match strength). A shared main partner is a diagnostic of the alignment (and of a facet using fewer distinct
communities than K), not a property of entities.

**What alignment does to seed agreement** (measured 2026-11-17, RL-263). Track A/B match communities across two seeds
with **one** matching for all facets together, so they read the numbering across facets. Under the aligned numbering
this asks: do two seeds agree on which article community each organisation (author, journal) community is aligned to?
Under KL, yes. Under squared error, only at chance level for the social facets (chance-adjusted Track B ≈ 0), although
each social facet matched on its own agrees about as well as the semantic facets (≈ 0.45–0.6). Example: in seed 1,
organisation community A is tied 40 % to article community 4 and 35 % to article community 9, so it is aligned to 4; in
seed 2 the same organisations are tied 35 % / 40 %, so they are aligned to 9. The organisations' grouping is the same;
their number is not. The higher agreement under the fitted numbering came from the start (social memberships propagated
from articles keep the start's numbering), not from the data.

**How (decided):** entry "Alignment". **What it cannot do:** remove genuine spread (squared error: one author community
tied to several organisation communities; the best match then carries only part of the weight — hence match strength
is reported) or match two communities to one partner (one-to-one). **Relation to Hungarian matching elsewhere:** Track
A/B uses it to match communities across seeds; alignment uses it to match facets within one fit.

### E3. Why 2 SE and not 1 SE when comparing two arms?

*Asked 2026-11-17 (diagonal-start test).* Paired design: each seed starts both arms from the same memberships; the
difference per seed (arm − reference) isolates the arm's effect. SE = SD of the differences ÷ √n says how much their
mean would move with other seeds; with no real effect the mean is noise around 0, mostly within ±1 SE. **Worked example**
(made up): 10 differences in data loss, mean +0.0010, SD 0.0020 → SE 0.00063 → mean = 1.6 SE: "worse" under a 1-SE line,
"within noise" under 2 SE. **Why 2 SE:** with no real effect and 10 seeds, the chance of crossing the line on the "worse"
side by noise is ≈ 17% (1 SE) vs ≈ 4% (2 SE) per measure, ≈ 43% vs ≈ 11% for at least one of three measures
(independence assumed). A false "worse" would turn a decision (start artefact → O3 needed), so the line is strict. The
λ rule's one-SE line (Breiman) answers a different question — which settings are *not distinguishable* from the best —
where erring towards "equivalent" is intended. **Trade-off:** a real effect below ≈ 2 SE is read as noise; paired
differences are always reported in full.

### E4. What does presence mean at the level of an entity, a fit, a set of seeds, and the model?

*Asked 2026-11-17.* **Entity:** has no presence of its own; it contributes through its loadings (times how strongly its
community is tied, through the core, to the other facet). Its own measure is the weighted membership (shares sum to 1),
which can disagree with presence: membership gives every entity a full split however little weight it carries.
**Community in one fit** (one hold-out group, one seed): p_k(r) = how much of relation r the model builds through k
relative to an average community (1 = 1/K of T_r; 0.1 = a tenth). Example: K = 20, p = 0.056 → 0.28% of child×article's
reconstructed tie weight vs 5% average. It counts reconstructed weight, including predictions in empty cells.
**Across seeds / hold-out groups:** numbers are arbitrary across fits, so communities are matched; one fit's value is
noisy (a matched community's weak-domain presence went from 0.076 in one seed to a median 0.26 in the others), hence
"in the majority of seeds" in the mono-domain rule. **Model:** Σ_k p_k(r) = K for each relation — presence shows how the
model divides each relation among communities (one gains, others lose), not how well it fits. Depends on the numbering
across facets (E2).

### E5. When does an arm "stay near one partner"? (the midpoint line of the diagonal-start test)

*[WITHDRAWN 2026-11-18: the midpoint line was replaced by the owner's diagonal rule (owner: "I approve your revised
reading substituting the midpoint line"); see `plans/ticket107_start_test.md` §4. Kept for the record.]*

*Asked 2026-11-17 (three times; restructured to start from the problem).*
**The problem.** The owner's interpretation R-A says one community is one group across facets: community 4's articles, authors,
organisations and journals belong together. That can hold only if, in each relation, a community's reconstructed tie
weight goes mostly to **one** community of the other facet (one partner). Pass 1 shows it does under KL (≈ 1–1.8 partner
communities) but not under squared error (3–5 at K*, rising with K).
**Two candidate mechanisms.** (a) The start: every social core matrix starts random, so from the first step each
community is tied to many communities of the other facet, and squared error may simply not move away from that.
(b) The loss and the data: squared error prefers to tie a community of one facet to several communities of the other,
wherever it starts. (a) can be fixed by changing the start (O1 suffices); (b) needs a term (O3) or a revised R-A.
**The test.** The diagonal-start arm changes only the start: each social core matrix starts diagonal, so every community
starts with exactly one partner. If the arm ends near one partner, the start was the cause (a); if it spreads again, the
loss and data are (b). The rule below is the line that classifies the arm's end state.
**Number of partner communities** (entry "Effective number of partner communities"): for one community, how many
communities of the other facet its reconstructed ties go to — 1 if all to one, 2 if 50/50, 4 if even over four;
averaged over communities weighted by tie weight; does not depend on numbering.
**Reference points:** 1 = the R-A pattern; the **reference value** = the median number of partners in the pass-1 fits
(random social start) for the same relation, loss and approach, hold-out group 1, seeds 1–10 (e.g. squared error
approach 1 author×affiliation 3.46).
**Rule (proposed):** the arm "stays near one partner" if its median is closer to 1 than to the reference value, i.e.
below the midpoint (1 + 3.46) ÷ 2 = 2.23; otherwise it "returns to spread".
**Worked example:** arm median 1.6 → stays near one partner → mechanism (a) (outcome 1 if fit is not worse, 3 if
worse); median 3.1 → returns to spread → mechanism (b) (outcome 2).
**Why a midpoint:** the question is whether the arm ends nearer the R-A pattern or nearer the random-start pattern; the
midpoint is the neutral line between the two. **Trade-off:** a median of 2.2 counts as "near one" although spread over
about two communities (the number is reported beside the verdict). **Alternatives:** an absolute line (e.g. 1.5, about
where KL sits) — stricter, but chosen by eye; a paired 2-SE test on the number of partners — says whether the arms
differ, not whether the arm is near one.

### E6. What does the cross-domain swap test? (the swap, its variants, and what presence can show)

*Asked 2026-11-18 (owner: "Great explanation!"). Concepts only (owner, 2026-11-27: "glossary should contain definitions
and concepts. results should be reported in other sections"). Results: RUN_LOG RL-248, RL-261, RL-268; design doc
2026-11-16 to 2026-11-18.*
**Question.** Do communities that span both domains (people and ideas) reflect a real link in the data between who
writes and what they write about, or does the model produce them regardless?
**Mechanism.** With probability p, an article's social ties (its authors, organisations and journal; in approach 2
also its co-author links) are exchanged with those of another article in the same social-degree band; semantic ties
are left untouched, and an article's social ties move together. At p = 1 who wrote an article says nothing about what
it says. If mixed-domain communities come from that link, they should break up as p rises: more mono-domain
communities, a smaller share of tie weight in communities present in both domains (decided measures and margins,
design doc 2026-11-16).
**Variants.** Banded swap (the default): articles swap only within their social-degree band, which can keep a link
between band and semantic community. One-band swap: all articles in one band, which removes that link. Swap at a
larger K: tests whether a fixed K leaves no spare communities to separate the domains.
**What presence can and cannot show.** A community is present in both domains when its reconstructed tie weight lies in
both (E4). If each article's social ties are reconstructed through the article's own communities, whichever people it
received, a community is present in both domains whether or not people and ideas are linked, so an unchanged presence
measure does not show that heterogeneity is manufactured. What the link should change is *which* people's articles are
grouped with which ideas: the measurements of E7.
**Limit.** Presence measures answer whether a community spans both domains, not why.

### E7. How is check W4 read? (swap response, flatness, units, and the follow-up measurements)

*Written 2026-11-27 (owner: "go ahead and write the W4 documentation"; concepts only — results: design doc 2026-11-27,
RUN_LOG RL-413, RL-415–RL-423).*
**Question.** Does the word-similarity regulariser (λ_child, child×child W) manufacture heterogeneity: group a person's
articles beyond what the link between people and content in the data supports?
**Excess and response.** For a set of article pairs sharing a person (approach 1: an author; approach 2: a co-author
tie), the excess is their mean co-membership C_ij = Σ_k p_ik p_jk minus the mean over all article pairs. The response
to the swap is R = excess after the swap − excess before (p 1 − p 0). Everything is paired by seed (same seed = same
swap permutation and same start), with λ_child off (r 0) and on (the cell's r).
**Flatness (decided criterion).** f = −sign(R̄_off) · (R_on − R_off). Flag if f > 2 SE: with λ_child on, the grouping
responds less to the removal of the link. **Not testable** if |R̄_off| ≤ 2 SE: the λ_child-off model does not respond,
so "flatter" cannot be detected — no power, not a pass.
**Content-independent addition.** excess (λ_child on) − excess (off) after the swap: grouping that λ_child adds where
the people–content link is absent. Flatness cannot see it: an amount added both before and after the swap cancels in
R_on − R_off.
**Units.** Unweighted pairs. (a) Tie-weighted pairs: each pair weighted by its co-author tie value, which reflects the
shared persons relative to the union of the two teams. (b) **Article level — the main W4 unit (owner, 2026-11-27)**:
c_i = Σ_j w_ij C_ij ÷ Σ_j w_ij − the all-pairs mean, over the articles j tied to article i, averaged over articles with a
co-author tie; each article counts once, strong team overlaps count more within it. (c) Person level: mean C over pairs
of a person's articles, averaged over persons with ≥ 2 articles.
**Counterfactual decomposition.** Replace one property of one fit's article memberships by the other fit's, keeping the
arrangement: per-article concentration (each article's entropy matched by a power transform), mean article memberships
(m_k matched by rank, columns rescaled), or both; in both orders. Arithmetic and descriptive: how much of an addition
that change alone would produce if nothing else changed, not the mechanism.
**Content dependence within a fit.** Spearman correlation between two articles' membership cosine and their content
overlap (shared child hyperedges, Jaccard, W-aware cosine), with both articles' sizes partialled out; gap = the value for
pairs sharing a person − the value for random pairs. Cosine is used because co-membership = ‖p_i‖ ‖p_j‖ × cosine mixes
how concentrated each membership is with how similar the two are.
**Cue competition.** After the swap, social and content cues are independent across pairs. Compare the excess of
membership cosine for a social-cue group (shared person; shared organisation without a person; shared journal without
either) with the same number of untied pairs most strongly linked by content (rank-matched).
**Worked example (made-up numbers).** λ_child off: excess 0.10 before, 0.09 after the swap (R_off = −0.01); on: 0.14
→ 0.12 (R_on = −0.02). f = −(−1) · (−0.02 − (−0.01)) = −0.01: the λ_child-on response is steeper, no flag. The
content-independent addition is 0.12 − 0.09 = 0.03.
**Limits.** People reach ideas only through articles; the swapped world is artificial; counterfactuals are descriptive;
a rank correlation describes how consistently similarity follows overlap, not by how much.

### E8. Is a finer K a split of a coarser K, or a rearrangement? (nesting, main origin, mixed communities)

*Written 2026-12-03 (owner: "Please elaborate more on point i. A propper expl;anation is needed"; concepts only — results:
RUN_LOG RL-469; code `fit/stage2_k_readings.py`).*
**Question.** When K grows (K_s → K_l), does each new community lie inside one old community (a **split**: the finer
partition refines the coarser one), or do some new communities draw on several old ones (a **rearrangement**: the
finer partition cuts the corpus partly along another line)?
**Shared mass (origin matrix).** With weighted article memberships p_ik (each article's row sums to 1 over the
communities of one fit), O[k, l] = Σ_i p_ik(K_s fit) · p_il(K_l fit): the article membership mass that coarse community k
and fine community l share. Column l of O sums to fine community l's total mass Σ_i p_il.
**Main origin** of fine community l = max_k O[k, l] ÷ Σ_k O[k, l]: the share of its mass that comes from its single
largest coarse community (its main parent). 1 = all from one parent.
**Nesting** of a fit pair = Σ_l size_l × main origin_l, size_l = l's share of all article membership mass
(mass-weighted mean of main origins). **Mixed community** = main origin < 0.6 (no parent holds 60 %); reported as the
share of fine communities and the share of mass in them.
**Replicate (yardstick).** The same nesting computed between two fits of K_s itself (different seeds, same hold-out
group). Soft memberships and seed-to-seed noise keep even two estimates of the same partition below 1; a pure split
should nest about as cleanly as this. Excess = nesting − replicate. Caveat: the finer fits are themselves noisier, so a
pure split measured on them can fall somewhat below the replicate; the yardstick is approximate, not exact.
**Noise-matched yardstick (merged finer fit).** Map fine fit a onto (1) a K_s fit c and (2) another fine fit b whose
communities are merged into c's (each of b's communities given wholesale to its main parent in c), so both targets have
K_s communities. A consistent finer cut shows as better nesting into merged b than into c; equal nesting means the drop
against K_s is the finer K's own seed noise. Compare chance-adjusted values: merging makes target sizes more unequal,
which raises chance.
**Chance.** Nesting with the fine fit's article rows shuffled (memberships kept, articles' identities broken); roughly
the share of the largest coarse community. Chance-adjusted nesting = (nesting − chance) ÷ (1 − chance).
**Across hold-out groups.** Mixed and single-parent communities of one fit per group (seed 1) compared on how well each
is found again in the other groups' fits (best cosine of article-membership columns, chance-adjusted with shuffled
articles): low for mixed ones would mean the mixtures are noise; high means they recur.
**Toy example.** Six articles, hard memberships. Coarse fit: X = {a1, a2, a3}, Y = {a4, a5, a6}. Fine fit A (split):
{a1, a2}, {a3}, {a4, a5, a6} — main origins 1, 1, 1; nesting 1; no mixed community. Fine fit B (rearrangement): {a1, a2},
{a3, a4}, {a5, a6} — main origins 1, 0.5, 1; nesting (2/6)·1 + (2/6)·0.5 + (2/6)·1 = 0.83; one mixed community holding
1/3 of the mass.

### E9. How do modularity, the planted-partition model and our coherence measures relate?

*Written 2026-12-03 (owner: "Please elaborate more details on point 3 It is another model's objective. Also please
elaborate on your claim about the coherence reading and excess"); **corrected 2026-12-04** (owner: "you can correct
glossary e9"): the likelihood equivalence holds for hard partitions only; our loss is Poisson-like (weighted ties); the
coherence measures are self-pair-excluded variants; tie alignment is related to, not identical with, bipartite
modularity; fitted cores are diagonal in practice, which narrows the model difference. Concepts only, no results.
Sources (years and claims checked at abstract level; Barber's null form k_i d_j / m from secondary sources): Newman 2016, Phys. Rev. E 94, 052315; Barber 2007, Phys. Rev. E 76,
066102; Fortunato & Barthélemy 2007, PNAS 104, 36–41; Good, de Montjoye & Clauset 2010, Phys. Rev. E 81, 046106.*

**Modularity.** For a network with adjacency A (A_ij = 1 if i and j are tied), degrees k_i, m ties, a hard partition
g (g_i = community of i) and a resolution γ:

$$Q(\gamma)=\frac{1}{2m}\sum_{i,j}\left[A_{ij}-\gamma\,\frac{k_ik_j}{2m}\right]\delta(g_i,g_j)$$

The term k_i k_j / 2m is the **degree null**: the expected number of ties between i and j if all ties were rewired at
random with every entity keeping its degree (configuration model). Q = observed within-community ties minus the number
expected under that null, as a share of all ties.

**Modularity as a likelihood — hard partitions only.** Newman (2016) showed that maximising Q(γ) over **hard** partitions
is the same as maximum likelihood of the degree-corrected **planted-partition** model: Poisson ties with mean
(k_i k_j / 2m)·ω_in inside a community and (k_i k_j / 2m)·ω_out between communities, the same ω_in and ω_out for every
community, with γ = (ω_in − ω_out) ÷ (ln ω_in − ln ω_out). The equivalence is not shown for soft memberships; for fuzzy
modularity it is an analogy, not a theorem.

**Our model in the same terms.** The KL loss is the Poisson log-likelihood extended to non-integer (weighted) tie values
("Poisson-like"), with mean x̂_ij = Σ_kl U_ik Z_kl U'_jl. It differs from the planted-partition model by: soft memberships;
a K × K core matrix per relation (each community its own within strength, each pair its own between strength); several
relations and facet types sharing memberships. **In practice the fitted cores are diagonal** (off-diagonal cells at the
positivity floor, RL-275; accepted 2026-11-19), so the between strengths play almost no role, and the remaining
differences are the soft memberships, the community-specific within strengths and the several relations.

**Coherence excess (uniform null) as a fuzzy-modularity variant.** For a set S of linked article pairs (sharing a child
hyperedge, an author, a co-author tie …) and co-membership C_ij = Σ_k p_ik p_jk (p = weighted article memberships):

$$\text{excess}=\overline{C}_S-\overline{C}_{\text{all}},$$

the mean of C over pairs i < j in S minus the mean over all pairs i < j. With A the 0/1 matrix of S (the article
projection of the relation), 2m = Σ_ij A_ij and n articles,

$$\frac{1}{2m}\sum_{i,j}\left[A_{ij}-\frac{2m}{n^2}\right]C_{ij}=\overline{C}_S-\frac{1}{n^2}\sum_{i,j}C_{ij},$$

i.e. fuzzy modularity with a **uniform (Erdős–Rényi) null** (every pair equally likely to be linked) in place of the
degree null. The excess is this quantity with the self-pairs (i = j) left out of both means — a self-pair-excluded
variant, not the same number. Relative excess divides by the all-pairs mean (not part of Q).

**Degree-corrected excess (added 2026-12-03, owner: "I think we need to have a degree corrected excess as well").** Same
S and C_ij over pairs i ≠ j; k_i = the number of articles linked to i in S. Degree null

$$N_{\text{deg}}=\frac{\sum_{i\ne j}k_ik_jC_{ij}}{\sum_{i\ne j}k_ik_j}$$

(pairs weighted by how many links their two articles have; articles with no link in S get weight 0); degree-corrected
excess = mean of C over S − N_deg; relative = ÷ N_deg. This is a self-pair-excluded, degree-corrected fuzzy modularity
of the article projection (`fit/stage2_dc_coherence.py`). Differences from a relation's own fuzzy modularity: projection
onto articles (one facet's memberships, unweighted links).

**Tie alignment (veto) — related, not identical.** A_r = Σ x_ij Σ_k p_ik q_jk ÷ Σ x over the visible ties of a
relation (p, q: the two facets' weighted memberships). It is the observed term of a weighted bipartite fuzzy modularity
(Barber 2007 defines bipartite modularity with null k_i d_j / m). Its reference is not that analytic null but a
permutation: one side's memberships shuffled within degree bands (× W stratum for child hyperedges), reported as
(observed − shuffled mean) ÷ (1 − shuffled mean). So it is permutation-adjusted and rescaled — related to bipartite fuzzy
modularity, not equal to it.

**Not to be confused: null model vs null distribution.** A null model gives the *expected* value inside a score (the
k_i k_j / 2m term; the all-pairs mean). A null distribution gives the *range* of the whole score on data without the
structure (scores of randomised networks, refitted). Judging whether a modularity value shows structure needs the second;
random graphs reach high maximised modularity (Guimerà, Sales-Pardo & Amaral 2004, Phys. Rev. E 70, 025101).

### E10. What does the closure analysis ask, and how do its hard and soft forms differ?

*Written 2026-12-04 (owner: "explain the closure analysis and soft and hard version ideas in the light my little
knowledge of argmax"); concepts only. The soft form is a proposal (RL-480 entry of the design doc), not decided.*
**Main community (argmax).** argmax returns the *position* of the largest value, not the value: for memberships
p_i = (0.2, 0.5, 0.3), max = 0.5 and argmax = community 2. In machine learning a classifier's softmax gives class
probabilities and argmax turns them into one predicted label; here it turns a soft membership into one label, the entity's
main community. It discards the rest of the vector: (0.51, 0.49) and (1, 0) both give community 1.
**Question.** Ties in the data run both inside and between communities. Under diagonal core matrices a tie between
communities can be reconstructed only through the mixed memberships of its two ends. If the model reconstructs less weight between
communities than the data have, it presents the communities as more closed (more separated) than the evidence — e.g.
two groups that do share authors would look as if they did not. The overall loss can be good while this minority of
ties is systematically under-reconstructed; the closure ratio targets that failure.
**Hard form.** Every entity gets its main community; a tie is "crossing" if its ends' main communities differ. Data
between share = observed crossing weight ÷ all observed weight; reconstructed between share = the same over the
reconstruction (all cells the loss sees); ratio = reconstructed ÷ data (1 = as much boundary-crossing as the data; < 1 =
over-closure). Weakness: a near tie flips a tie's class between 0 and 1 — a tiny membership change can move the ratio
a lot.
**Soft form.** No labels. For a tie (i, j), C_ij = Σ_k p_ik q_jk is the chance that both ends land in the same community
if each draws one community from its own membership; 1 − C_ij is the tie's crossing amount (between 0 and 1). Data and
reconstructed between shares weight every tie (cell) by 1 − C_ij; ratio as above. Same C on both sides, so the ratio asks
whether reconstructed weight sits on the same kinds of pairs as observed weight. Convention to keep in mind: two
identically spread ends, (0.5, 0.5) and (0.5, 0.5), count as half crossing (C = 0.5).
**Worked example** (one relation, two communities, four ties of observed weight 1; reconstruction restricted to the
four tie cells for simplicity: 1.4, 0.4, 0.8, 1.4). Memberships a1 (0.9, 0.1), a2 (1, 0), b1 (0.1, 0.9), m (0.6, 0.4);
ties a1–a2, a1–b1, m–b1, m–a2. Hard: crossing = a1–b1 and m–b1; data 2/4 = 0.5; reconstruction (0.4 + 0.8)/4 = 0.3;
ratio 0.60. Soft: C = 0.90, 0.18, 0.42, 0.60; data share 0.475, reconstruction 0.373, ratio 0.79. Move m to (0.45, 0.55)
(reconstruction held fixed): hard ratio 0.60 → 0.90 (m–b1 becomes within, m–a2 crossing); soft 0.79 → 0.83.

### E11. What are the degree-only rule and the degree-only reference, and how is held-out existence scored against them?

*Written 2026-12-04 (owner: "please remind me what is a degree-only rule in our case. I think 'degree only' is used
frequently enough to earn a place in glossary"); concepts only. Decided names: design doc 2026-11-13 ("proposal 1");
existence measure: design doc 2026-11-13 (AP within tie-count classes).*

**Purpose.** A model that predicts hidden ties well may only be exploiting the fact that busy entities (many or strong
visible ties) get more ties. The degree-only quantities score a cell from the two entities' visible ties alone, with no
communities; the model's **gain over the degree-only reference** is what its communities add beyond that.

**Two quantities, two names.** For one relation of one fit (visible ties only; one hold-out group's hidden cells are not
counted):

$$n_i = \text{number of visible ties of row entity } i, \quad n_j = \text{the same for column entity } j$$

$$s_i = \sum_{j'} x_{ij'}, \quad s_j = \sum_{i'} x_{i'j}, \quad S = \sum_{i',j'} x_{i'j'}$$

- $x_{ij}$ — the visible tie value of cell (i, j) (0 for an empty cell), after the relation's weighting and normalisation;
- $s_i$, $s_j$ — the summed visible tie values of the row and column entity; $S$ — the relation's total visible tie value.

**Degree-only rule (tie counts)** — score of cell (i, j) = $n_i \cdot n_j$. Also defines the tie-count classes below.

**Degree-only reference (tie weights)** — the value a cell would hold if tie weight were spread over cells only in
proportion to how much each end has, with no communities (the degree null of E9):

$$\hat x^{0}_{ij} = \frac{s_i\, s_j}{S}$$

Used (a) by the placed rule, as an expected cell value; (b) as the held-out reference score in every "gain over the
degree-only reference" (λ rule C, the weight curve, D1, stage-2 measurements). The code ranks cells by $s_i s_j$; dividing
by $S$ (the same for every cell of the relation) does not change the ranking.

**Worked example.** Article *a* has three visible child ties with values 1, 1, 2 ($n_a = 3$, $s_a = 4$); child hyperedge
*c* has two, with values 1 and 0.5 ($n_c = 2$, $s_c = 1.5$); the relation's total is $S = 100$. Rule (tie counts):
3 × 2 = 6. Reference (tie weights): 4 × 1.5 / 100 = 0.06. A pair of entities with more or stronger visible ties gets a
higher score from both, whatever their communities.

**How held-out existence is scored (AP within tie-count classes).** In each hold-out group some ties are hidden (hidden
ties) and a sample of empty cells is hidden too (hidden empty cells; each sampled empty cell stands for the group's real
number of empty cells ÷ the sample size). A scorer (the model's reconstructed value $\hat x_{ij}$, or $s_i s_j$) sorts these
hidden cells from highest to lowest score. **Average precision (AP)** walks down this list and, at each hidden tie,
takes the share of ties among the cells scored at or above it; AP is the mean of these shares over the hidden ties:

$$\text{AP} = \frac{1}{|T_h|}\sum_{t \in T_h} \frac{\text{hidden ties with score} \ge \text{score of } t}{\text{hidden cells with score} \ge \text{score of } t}$$

- $T_h$ — the hidden ties; "hidden cells" counts hidden ties plus hidden empty cells (each empty cell with its weight).

AP = 1 when every hidden tie scores above every hidden empty cell; a scorer that orders cells at random has AP equal to
the share of ties among all hidden cells (the **chance level**). AP looks at the top of the list — whether ties are among
the highest-scored cells — which is what matters when ties are rare (at stage 2, one hidden tie per about 8 hidden empty
cells in child×article, 47 in parent×child, 170 in article×affiliation and 770 in author×affiliation, from the chance
levels 0.11 / 0.021 / 0.0059 / 0.0013). **Within tie-count classes:** hidden cells are grouped by the visible tie counts of their two ends (bands 1, 2–3,
4–7, 8–15, … for each end); AP is computed inside each class and the classes are averaged, weighted by their numbers of
hidden ties. A scorer then gains nothing from preferring busy entities over quiet ones, since it competes only with cells
whose ends are about as busy; classes without a sampled empty cell are left out (share reported).

**Why AP and not AUC.** AUC is the probability that a randomly drawn hidden tie scores above a randomly drawn hidden
empty cell (0.5 = random). With very few ties among very many empty cells, AUC is dominated by the mass of easily
rejected empty cells and can look high while the top of the ranking is poor; precision–recall measures are recommended
for link prediction for this reason (Yang, Lichtenwalter & Chawla 2015, *Knowledge and Information Systems*; on
imbalanced classification generally, Saito & Rehmsmeier 2015, *PLOS ONE*). AUC is reported beside AP only.

**Limits.** Both degree-only quantities use visible ties only, so they are weaker for entities with few visible ties; the
tie-count classes control busyness only up to the width of a band (within a band, $s_i s_j$ still varies and can still help
the reference).

### E12. What is the difference between Jensen–Shannon divergence and Jensen–Shannon distance?

*(Asked 2026-12-05 in the discussion of stability across seeds; RL-501.)* They are not the same quantity in different
units. The **distance is the square root of the divergence**, and each can be computed in bits (log base 2) or nats
(natural log).

**Divergence.** For two membership vectors $p$ and $q$ over the same $K$ communities, with $m = \tfrac12(p+q)$ and
$H(p) = -\sum_k p_k \log p_k$:

$$\mathrm{JSD}(p,q) = H(m) - \tfrac12\big(H(p)+H(q)\big) = \tfrac12\,\mathrm{KL}(p\,\Vert\,m) + \tfrac12\,\mathrm{KL}(q\,\Vert\,m)$$

It is 0 for identical vectors and at most 1 bit (= ln 2 ≈ 0.693 nats) for vectors with no community in common. It extends
to any number of vectors, $\mathrm{JSD}(p^{(1)},\dots,p^{(S)}) = H(\bar p) - \tfrac1S\sum_s H(p^{(s)})$ (Lin 1991), which is
why it is the term that adds up exactly in an entropy split such as the two-component measurement of stability across seeds.

**Distance.** $d_{\mathrm{JS}}(p,q) = \sqrt{\mathrm{JSD}(p,q)}$. Unlike the divergence, it satisfies the triangle
inequality, so it is a true metric (Endres & Schindelin 2003, *IEEE Trans. Inf. Theory* 49:1858). Range 0 to 1 when
computed from bits, 0 to √ln 2 ≈ 0.833 from nats. Track A uses the distance from nats (1 − mean distance; the "≈ 0.17
floor" between unrelated distributions in the toy convention refers to this scale).

**Changing units** rescales by a constant: divergence in bits = divergence in nats / ln 2; distance from bits = distance
from nats / √ln 2. **Changing between divergence and distance** is not a rescaling: the square root stretches small
values much more than large ones.

| Two memberships ($K$ = 4) | Divergence, bits | Distance (from nats) |
|---|---|---|
| (.26 .25 .25 .24) vs (.24 .26 .24 .26), near-uniform | 0.0007 | 0.022 |
| (.6 .4 0 0) vs (.5 .5 0 0) | 0.0073 | 0.071 |
| (.6 .4 0 0) vs (.4 .6 0 0) | 0.029 | 0.142 |
| (.9 .1 0 0) vs (.1 .9 0 0), sharp switch | 0.531 | 0.607 |
| (1 0 0 0) vs (0 1 0 0), no overlap | 1.000 | 0.833 |

Both order pairs the same way (the square root is monotone), but averages differ: a mean of distances is not the square
root of a mean of divergences, so a facet's mean Track A cannot be converted into a mean divergence. Triangle example
with two communities: $a = (1,0)$, $b = (0.5,0.5)$, $c = (0,1)$ — divergence: $a$–$c$ = 1.0 bit > $a$–$b$ + $b$–$c$ =
0.62, so the divergence breaks the triangle inequality; distance: 1.0 ≤ 1.12.

**Which to use.** A distance between two fits (agreement of the same entity, Track A; matching) → distance, because it
behaves like a length. A split of entropy into parts, or many vectors at once → divergence in bits, because only the
divergence adds up with the entropies.

### E13. Can a community link be told apart from mixed memberships?

*Asked 2026-12-05 (owner: "if an entity connects two such clusters, how can we know that this is a between-community
link - and not an entity with high true positive scores in each community?"); concepts only; terms as in "Ties,
community links and mixed memberships — terminology". Results: RL-503 and later.*

**Within one relation: never.** For any non-negative core Z,

$$U^{(a)}\,Z\,U^{(b)\top} \;=\; \big(U^{(a)}Z\big)\,I\,U^{(b)\top} \;=\; U^{(a)}\,I\,\big(U^{(b)}Z^{\top}\big)^{\top},$$

and U^(a)Z, U^(b)Zᵀ are non-negative factor matrices. Every reconstructed tie weight, the loss and every held-out
prediction of that relation are unchanged: community links (off-diagonal cells of Z) can always be rewritten as mixed
memberships of either facet. Worked example, K = 2: articles a1 (pure community 1) and a2 (pure 2), journal J. Interpretation A:
J pure in 1, community link Z_12 = 0.5 → reconstructed J–a1 : J–a2 = 1 : 0.5. Interpretation B: J mixed (2/3, 1/3), Z diagonal →
the same 1 : 0.5. The data of this relation hold only that ratio. Proof and literature: [R1](plans/ticket107_layer2/proofs_and_checks.md#r1).
*[Correction 2026-12-07 (RL-519): "never" holds for relations between two different facets. In a relation of a facet
with itself (article×article) both ends of a tie use the same loading rows, so a mixing M of the loadings enters at both
ends and can imitate only a core matrix of the form M D Mᵀ (M non-negative, D diagonal): symmetric, and with every cross
cell at most the geometric mean of the two within cells, Z_kl ≤ √(Z_kk Z_ll) (Cauchy–Schwarz; K = 2 with rows (a, b) and
(b, a): within a² + b² ≥ cross 2ab because (a − b)² ≥ 0). A stronger article×article community link can be told apart
from mixed loadings within the relation itself. Planted article×article links (Z_kl = ρ √(Z_kk Z_ll), ρ ≤ 0.6) were all
below this limit.]*
*[2026-12-11, RL-562: the correction above assumes the diagonal is observed; it is [R7](plans/ticket107_layer2/proofs_and_checks.md#r7) (unmasked diagonal).
Our article×article matrix has its diagonal masked; for that case the single-matrix statement is open ([R7′](plans/ticket107_layer2/proofs_and_checks.md#r7p)), so
"can be told apart within the relation itself" is not established for our data. It is not needed there: articles also
enter other relational matrices, where [R6](plans/ticket107_layer2/proofs_and_checks.md#r6) applies.]*

**Across relations: sometimes.** A facet's factor matrix is shared by all its relations. Moving a community link of
relation r into facet f's memberships changes f's rows for every relation of f; the other relations' cores would need
compensating cells that would have to be negative, so the rewrite is no longer free (proven for exact fits when every
community has a pure entity in the facets involved and the other relational matrices have diagonal true cores:
[R5](plans/ticket107_layer2/proofs_and_checks.md#r5), [R6](plans/ticket107_layer2/proofs_and_checks.md#r6); E15). What can separate the two interpretations:
(i) across relations — a community link shows cross-community ties in one relation only, mixed memberships in every
relation of the entity; (ii) across entities — a community link spreads cross-community ties over all members in
proportion to their ties, mixed memberships concentrate them on particular entities; (iii) pure entities — if a
community's purest members carry no cross-community ties, a community-wide link is ruled out (the "pure node" condition
of mixed-membership blockmodel identifiability: Mao, Sarkar & Chakrabarti 2021, JASA 116:1928; without pure nodes,
"sufficiently scattered" memberships: Huang & Fu 2019, ICML). *[RL-562: within one relational matrix these results give
uniqueness only among alternatives that are themselves constrained, e.g. also have pure nodes ([R2](plans/ticket107_layer2/proofs_and_checks.md#r2)); across
relational matrices pure entities pin the memberships without that assumption ([R4](plans/ticket107_layer2/proofs_and_checks.md#r4)–[R6](plans/ticket107_layer2/proofs_and_checks.md#r6)); the reverse
re-description, mixed memberships as a link, is excluded exactly by pure entities in both facets ([R10](plans/ticket107_layer2/proofs_and_checks.md#r10), term 27).]*
Where none holds, only an assumption decides (a preference
for pure memberships puts between-community structure into the core; a preference for diagonal cores into memberships).

**Model families.** Hard memberships with a full core (stochastic blockmodel; orthogonal NMTF, Ding et al. 2006, KDD) can
show between-community structure only as community links; soft memberships with a diagonal core (Ball, Karrer & Newman
2011, PRE 84:036103; BigCLAM, Yang & Leskovec 2013, WSDM) only as mixed memberships; soft memberships with a full core
(mixed-membership stochastic blockmodel, Airoldi et al. 2008, JMLR 9; this project's CNMF) can show both, and then
identifiability, not architecture, decides which is reported. Peixoto (2015, PRX 5:011033) compares overlapping and
non-overlapping block models by description length.

**Measurements that use (i)–(iii).** Seesaw measurement (terminology term 10): uses (i), for facets in several relations.
Admissible-link range and homogeneity measurement (term 12): use (ii) and (iii), for single-relation facets, where (i) is
unavailable; they give a range and a parsimony indication, not a verdict, because within one relation the two interpretations
are the same fit.

Related terms: 7 (single-relation facet), 8 (absorption), 26 (rotational ambiguity between the core and the factor
matrices), 27 (false between-community link).

### E14. How can a community link absorbed into shared memberships leave a seesaw, and what is the no-link yardstick?
*(2026-12-05, owner's question after RL-504: "please explain this claim in a bit more details … Also please explain what
does the yardstick substantively means and how did we get it".)* Terms: terminology section, terms 1–10.
*Follow-ups the same day: absorption at both ends of a relation (RL-506) and the owner's precision request ("You should
establish new terminology for entities which participate in a relation"); rewritten accordingly.* Terms: terminology
section terms 1–14 (loading, membership share, k-entity: terms 13–14); notation: i, j, e, g, h entities; k, l, c
communities; K = 4 in the trial.
*Revised 2026-12-06 after the external review (repository-root file "triangulation on community link absorption";
RL-510–512): the child gradient includes the λ_child term; two exact properties of a stationary point added; the split
between the two factor matrices, "each loading stops short" and the seesaw are possible outcomes, not consequences; β uses
absolute amounts (term 9); results of the checks are in RL-512, not here.*
*Revised 2026-12-11 (RL-562): title "Why does … leave" → "How can … leave" (a seesaw is possible, not necessary); the
stationary-point section rewritten (the two properties are exact only at an interior stationary point; proofs and checks
in `plans/ticket107_layer2/proofs_and_checks.md`); the single-relation-facet sentence corrected (equal fits, not a better fit); the yardstick section
restructured with the decided rule first; approach numbers replaced by names (term 20).*

**Setting.** Article×article approach. Relation r = child×article: row facet children, column facet articles, data matrix
X^(child,article). Two communities k ≠ l. Suppose the data of r contain a community link from k to l: k-children have,
besides their ties to k-articles, some ties to l-articles; no other relation has a community link between k and l.

**Two ways to reconstruct the crossing ties.** The reconstructed tie weight of cell (i, j) of r (child i = row, article j =
column; `fit/loss.cell_values`) is a sum over all K × K community pairs:

$$\hat x_{ij} = \sum_{c=1}^{K}\sum_{d=1}^{K} U^{(\text{child})}_{ic}\,Z^{(r)}_{cd}\,U^{(\text{article})}_{jd}$$

U^(child)_ic = child i's loading on community c; U^(article)_jd = article j's loading on community d; Z^(r)_cd = core cell
(c, d) of relation r (diagonal cell c = d: how strongly members of c tie to members of c in r; off-diagonal cell c ≠ d:
a community link from c to d). Each term is the part of x̂_ij that passes through the community pair (c, d); every term
contains both entities' loadings and one core cell. With a diagonal core only the K terms c = d remain. For a k-child i
and an l-article j, split them by community:

$$\hat x_{ij} = \underbrace{U^{(\text{child})}_{ik}\,Z^{(r)}_{kk}\,U^{(\text{article})}_{jk}}_{\text{through } k:\ \text{needs the l-article's loading on } k} \;+\; \underbrace{U^{(\text{child})}_{il}\,Z^{(r)}_{ll}\,U^{(\text{article})}_{jl}}_{\text{through } l:\ \text{needs the k-child's loading on } l} \;+\; \sum_{c \ne k,l} U^{(\text{child})}_{ic}\,Z^{(r)}_{cc}\,U^{(\text{article})}_{jc}$$

In the term through k, the k-child's loading on k and Z^(r)_kk are large anyway (its main community, community k's
within-community ties); the term is sizeable only if the l-article's loading on k, U^(article)_jk, is raised — a change
in the article factor matrix (**absorption in the article factor matrix**, earlier called "article route"). In the term
through l, the l-article's loading on l and Z^(r)_ll are large anyway; it is sizeable only if the k-child's loading on l,
U^(child)_il, is raised — a change in the children's factor matrix (**absorption in the children's factor matrix**, earlier
"child route"). The labels name the factor matrix that must change, not the matrices that appear in the term. The
remaining K − 2 terms (K = 4: two) involve both entities' loadings on communities that are main for neither, usually
small. If U^(article)_jk and U^(child)_il were both at the floor (1e-7), x̂_ij would be near 0 although the data have ties
there. Option (a), an off-diagonal core cell Z^(r)_kl > 0, reconstructs these ties through the term U^(child)_ik Z^(r)_kl
U^(article)_jl, which needs neither loading (all entities keep a single sizeable share). In membership shares,
absorption in the children's factor matrix raises p_il of k-children and absorption in the article factor matrix raises
p_jk of l-articles; for each such entity the sum of its other K − 1 shares falls by the same amount (term 14).

**Changes across entities of the same facet.** One child's loadings do not enter another child's membership shares
(term 14), but in a fit many entities change at once: (1) the solver steps every cell of every factor matrix in every
epoch, and a community link is a pattern of many k-children's ties, so the loadings on l of many k-children (and on k of
many l-articles) move together; (2) the core cells are shared by all cells of the relation, and every entity's gradient
depends on them, so a change of Z^(r)_kk or Z^(r)_ll moves the gradient of all children and articles; (3) the column factors
v_c of term 14 are shared by all entities of a facet, so a change of the cores or of another facet's loadings re-weights
every entity's shares at once, with its own loadings unchanged; (4) the child word-similarity term (λ_child, contrast
form R ÷ S: R = W-weighted mean squared difference of the membership shares of children with a non-zero similarity in W,
S = twice the spread of the shares of all W-tied children; `fit/terms.WordSimilarityContrast`) pulls the shares of
W-tied children toward each other, so absorption in some k-children's rows is pulled into the rows of children W-tied to
them. The toy (below) sets one value for all k-children and one for all l-articles, which hides these differences.

**Side-effects in the other relations.** A loading is one cell of a factor matrix and enters every relation of its facet.
U^(child)_il also enters parent×child: for an l-parent g, x̂_gi contains U^(parent)_gl Z^(parent×child)_ll U^(child)_il,
a cell where the data have no tie. U^(article)_jk also enters article×journal (cells with k-journals), article×affiliation
(k-organisations) and article×article (k-articles), again cells where the data have no ties.

**How the solver combines the relations** (`fit/solver.py`, `fit/loss.py`). Training loss, production (generalised KL,
β = 1; w_r = relation weight):

$$\mathcal L = \sum_r w_r\,\mathrm{loss}_r \;+\; \lambda_{\text{child}}\cdot(\text{child word-similarity term})$$

Every epoch, one Adam step on each factor matrix and each core matrix, using the gradient of the whole of 𝓛, then
clamping at 1e-7. The gradient with respect to cell (j, c) of the article factor matrix is a sum over the relations
articles take part in:

$$\frac{\partial \mathcal L}{\partial U^{(\text{article})}_{jc}} = \sum_{r \ni \text{article}} w_r \sum_{e} \Big(1 - \frac{x^{(r)}_{je}}{\hat x^{(r)}_{je}}\Big)\,\big(U^{(g_r)}\,Z^{(r)\top}\big)_{ec}$$

(e runs over the entities of r's other facet g_r in the cells of r the loss sees; Z^(r) is written with articles as its
rows, transposed where articles are r's column facet; article×article contributes twice, as row and as column facet.)
A cell where the reconstruction is below the data (x > x̂) pushes the loading up, a cell above the data pushes it down.
For an l-article j and c = k: child×article pushes U^(article)_jk up (ties from k-children that the reconstruction
misses); article×journal, article×affiliation and article×article push it down (reconstructed tie weight on cells with
k-journals, k-organisations, k-articles where the data have none). The step follows the weighted sum, so the loading
settles where the pushes balance. The child word-similarity term uses children's membership shares with the column
weights computed without gradient, so its gradient reaches only the children's factor matrix — and there it is part of
the balance: for a child loading the gradient is the w_r-weighted sum over parent×child and child×article **plus**
λ_child times the gradient of the word-similarity term, which pulls the child's shares toward those of the children it is
W-tied to and so can favour or oppose a rise of U^(child)_il (it favours it if those children are l-children). Author-facet
approach: articles take part in child×article, author×article, article×journal.

**What a stationary point fixes** *(rewritten 2026-12-11, RL-562; the earlier text called both properties exact, said
the clamp does not block them and that the λ_child term adds nothing — corrected; RL-561)*. Two directions of change leave
everything else as it is: (1) multiplying relational matrix r's core matrix by a constant c changes only X̂_r; (2)
multiplying entity i's row of its factor matrix by c changes only that entity's reconstructed values. Where the loss is
flat along them they give (proofs and checks: [S1](plans/ticket107_layer2/proofs_and_checks.md#s1), [S2](plans/ticket107_layer2/proofs_and_checks.md#s2)):

(1) each relational matrix's total is reconstructed,

$$\sum_{(i,j)\in\Omega_r}\hat x^{(r)}_{ij}=\sum_{(i,j)\in\Omega_r}x^{(r)}_{ij};$$

(2) for every entity i of facet f, its relation-weighted residual tie totals sum to zero,

$$\sum_{r\ni f}w_r\Big(\sum_{j}\hat x^{(r)}_{ij}-\sum_{j}x^{(r)}_{ij}\Big)=0$$

(sums over i's cells in Ω_r: its row, or its column where f is r's column facet, both for article×article).

When they hold:
- *Exactly only at an interior stationary point.* Cells at the floor 1e-7 cannot move down, so scaling down is blocked for
  them. With such cells the reconstructed total in (1) exceeds the data total by a small non-negative amount (1e-7 × the
  floor cells' gradients ÷ w_r), and (2) is off by a term of the same kind.
- *The fits stop before exact stationarity:* when the relative loss change over 20 epochs falls below 1e-4
  (`fit/solver.py`). Measured agreement: reconstructed ÷ data total per relational matrix 0.987–1.007 (RL-510); per-entity
  weighted residual across relational matrices 0.1–0.4 % (RL-512). Values below 1 in (1) cannot come from the floor.
- *Children have an extra term in (2).* The child word-similarity term uses children's loadings divided by their column L2
  norms (differentiable); rescaling one child's row changes those norms and so every child's normalised values a little.
  Toy check: about 0.5 % of a typical gradient row; zero when the norms are detached (RL-562). For other facets, and for
  (1), the child term has no gradient along these directions (its column weights are computed without gradient).

Generalised KL preserves row and column sums within one matrix in two-factor NMF (Ho & Van Dooren 2008); with shared factor
matrices only these two weaker statements hold. Consequence: for an entity in two relational matrices (children) a deficit
in one is, up to the terms above, an excess in the other, in the ratio of the relation weights, with or without a
community link. Offsets between relational matrices are therefore always present at the level of entities' tie totals; a
community link absorbed into shared loadings can only show as such offsets concentrating on one community pair.

**The split and the seesaw — what follows and what does not.** What follows from the model: moving a relation-specific
pattern into a shared factor matrix changes the reconstruction of the facet's other relations. What does not follow (the
earlier wording claimed it; corrected after the review): (i) that the absorption is split between the two factor matrices
by what each costs in its facet's other relations — a plausible influence, but the split also depends on those relations'
data, the cores, the other ends' loadings, the λ_child term and the optimisation path; (ii) that each loading stops short
of what r alone would need. Only a narrow form of (ii) holds: with every other parameter held fixed, x̂ is linear in one
loading and generalised KL is convex in x̂, so the loss on each relational matrix is convex in that loading, and if the other relations'
loss rises with it at the value r alone would choose, the best value for the whole loss is lower. With all parameters free
the cores and other loadings can offset or redistribute the side-effects. So the seesaw — the pair {k, l} under-reconstructed in
X_r (β_r{k, l} < 1) and over-reconstructed in another relation of an absorbing facet (β_r′{k, l} > 1) — is a possible outcome, the
pattern expected when (ii) holds and the side-effects are not offset, not a necessary one. The toy (below) and the planted
worlds show that it occurs, not that it must (an article×article community link never left one toward child×article).
Under the pinning assumptions (a pure entity for every community, diagonal true cores in the other relational matrices)
exact absorption is impossible ([R5](plans/ticket107_layer2/proofs_and_checks.md#r5), [R6](plans/ticket107_layer2/proofs_and_checks.md#r6)), so some misfit must remain; how large, and whether it takes
the form of a seesaw, is not covered ([open item](plans/ticket107_layer2/proofs_and_checks.md#open-approx)). The score
min(1 − β_r, β_r′ − 1) is computed for every relation r′ that shares a facet with r, so it covers absorption in either factor matrix. A pair
under-reconstructed in X_r with r′ at β_r′ ≈ 1 is a community link the fit missed, not one absorbed into shared loadings.
**Single-relation facet:** if one facet of r takes part in no other relation, absorption in its factor matrix has no side-effect, absorbing
there is exact and free (U_a Z U_bᵀ = U_a (U_b Zᵀ)ᵀ, E13, [R1](plans/ticket107_layer2/proofs_and_checks.md#r1)), and the fit can put all of it there, leaving no
seesaw. Option (a) and full absorption there are then the same fit; which one a fit ends in is decided by the optimisation
path (initialisation, steps), not by the loss; in planted worlds the production fits ended in the absorbing one (RL-503).
*[Corrected 2026-12-11, RL-562: earlier "Option (a) is the better fit".]*

**Worked example (toy; scratch scripts, not fits; K = 2).** Communities k, l; groups fixed by construction (the truth):
10 k-children and 10 l-children, 10 k-articles and 10 l-articles, 2 k-parents and 2 l-parents (step 2 also 2 k-journals
and 2 l-journals). Expected data, no sampling noise: each k-child has 8 of its 10 ties to k-articles (0.8 to each) and 2 to
l-articles (0.2 to each) — the community link from k to l in r; each l-child ties to every l-article (1 each); every child
ties to both parents of its own group (parent×child); in step 2 every article ties to both journals of its own group
(article×journal). Loading rows: every k-child (1 − η_child, η_child) — loading η_child on l; every l-article
(η_article, 1 − η_article) — loading η_article on k; all other entities pure ((1, 0) for k-entities, (0, 1) for
l-entities). With K = 2 and rows summing to 1 the loadings equal the membership shares (p_il = η_child, p_jk =
η_article; the cores carry the scale); with K = 4 the absorbed share would come out of three other shares, which the toy
does not show. η_child and η_article are set by hand; for each setting the best diagonal cores are found by non-negative
least squares (squared error, equal relation weights — not the production loss or weights), and the setting with the
smallest summed loss is what a fit restricted to diagonal cores would choose.

*Step 1 — absorption in the children's factor matrix only (η_article = 0 held by hand):*

| η_child | β_child×article{k,l} | β_parent×child{k,l} | Seesaw score | Loss child×article | Loss parent×child | Sum |
|---|---|---|---|---|---|---|
| 0 | 0.00 | n/a (membership-weighted sums for k ≠ l are zero in parent×child, observed and reconstructed) | n/a | 4.00 | 0.00 | 4.00 |
| 0.10 | 0.69 | 1.81 | 0.31 | 0.99 | 0.20 | 1.19 |
| 0.168 (smallest sum) | 0.93 | 1.69 | 0.07 | 0.10 | 0.55 | 0.65 |
| 0.20 (child×article's own best) | 1.00 | 1.64 | 0.00 | 0.00 | 0.77 | 0.77 |
| core cell instead (Z^(r)_kl = 0.2, η = 0) | 1 | 1 | 0 | 0 | 0 | 0 |

*Table E14.1. β = community pair reconstruction ratio of {k, l} in the RL-504 share form (reconstructed share ÷ data share of the relation's
tie weight on the pair, both attributed with the same membership shares; squared error does not reconstruct each relational matrix's
total, so the toy keeps the share form); seesaw score = min(1 − β_child×article, β_parent×child − 1);
losses = summed squared error over the cells of the relational matrix.* At η_child = 0.168 a k-child's reconstructed tie weight is
0.163 to each l-parent (data 0) and 0.169 to each l-article (data 0.2). Parent×child's data have a between-community
share (0.084) because the measure attributes every tie through the membership shares of its two entities: a k-child
with share 0.17 in l tying to a k-parent counts 0.17 of that tie toward {k, l}. Data and reconstruction are attributed
the same way, so β compares where the reconstruction puts tie weight with where the data have it.

*Step 2 — absorption allowed in both factor matrices.* Holding η_article = 0 in step 1 was a hand-made restriction. (i) Articles only in
child×article (a single-relation facet in this toy): smallest sum at η_child = 0, η_article = 0.25, loss 0, β = 1, no
seesaw. (ii) Articles also in article×journal: smallest sum at η_child = 0.110, η_article = 0.085, loss 0.43 (children's factor matrix
only, η_child 0.168: 0.65; article factor matrix only, η_article 0.167: 0.97); β_child×article 0.96, β_parent×child 1.79,
β_article×journal 1.84; seesaw score 0.04 toward each.

*Where a seesaw can show, article×article approach* (other relations of each facet of the relation carrying the community link; "free"
= a facet in no other relation). parent×child: parents free; children → child×article. child×article: children →
parent×child; articles → article×affiliation, article×article, article×journal; no free facet. article×article: both
facets articles → child×article, article×affiliation, article×journal; no free facet. article×affiliation: organisations
free. article×journal: journals free. A free facet is not always used alone: in planted parent×child worlds children also
absorbed part (RL-503, RL-504).

**The no-link yardstick** *(restructured 2026-12-11, RL-562: decided rule first, history after it, numbers in the
records)*.

*Decided rule (owner, 2026-12-09, RL-528).* Each seesaw comparison (X_{r1} → X_{r2}, {k, l}; term 10) is compared with the
same comparison in N no-link worlds generated from the fitted model with diagonal cores. The real score s_real is the
median over the real fits, and

$$p = \frac{1 + \#\{\text{worlds with } s_w \ge s_\text{real}\}}{N+1}.$$

A score s means β ≤ 1 − s in X_{r1} and β ≥ 1 + s in X_{r2}. The rule is a model check of "the fitted K-4 description
without community links is the whole truth" (the fitted model generates the reference), not a test of a link: a small p
admits a link, structure outside the model (e.g. blocks of co-authorship ties from authors with several articles), or
differences between how the worlds and the real data are generated; a large p means reproducible without a link under
that world type, not evidence of no link. One-sided (a seesaw needs s > 0 and a small p). Probably conservative, not
shown: the real score is a median over fits, each world score comes from a single fit (not like-for-like, RL-554). The
smallest possible p is 1/(N + 1) (1/51 with 50 worlds). Conditional on the fitted communities. Threshold and multiplicity
(84 seesaw comparisons in the article×article approach, 60 in the author-facet approach) are open (point 2.6 of the RL-538
review). Consistency of a comparison across seeds and hold-out groups matters more than a single small p.

*What the worlds are.* The no-link worlds have no community link in any relational matrix (diagonal true cores); their
ties are Poisson draws from the memberships and cores, at the data set's sizes, missing rows and hold-out rules, fitted
with production settings. Every seesaw score in them is produced by something other than a community link: sampling of
ties, the hold-out, regularisers, relation weights, an imperfect or local-optimum fit, and re-estimation of the truth's
own mixed memberships. The reference is the size of seesaw the method produces on its own, comparison by comparison. The
worlds are only as realistic as the model (Poisson ties from the model's own form).

*Why per comparison, not pooled (history).* The first yardstick (RL-504) was the 95th percentile of all 84 scores per fit
pooled over 5 planted worlds with ρ = 0 (RL-485–488, RL-503). Its limits: comparisons with different noise pooled
together (article×article is noisier); few worlds, and scores within one fit share β values, so the percentile is
uncertain (a bootstrap over worlds, RL-505, still understates it); an exploratory reference, not a calibrated threshold
(review point 7, 2026-12-06). With 50 worlds (RL-511 (g)) the pooled percentile turned out to have false-alarm rates far
from 5 % for individual comparisons and relation pairs, because the worlds inherit the real fits' pattern per community
pair; a higher pooled percentile narrows but does not remove this spread and loses weak article×article links (numbers:
RL-527). Hence the per-comparison rule. A family-wise reference (the 95th percentile over worlds of each world's largest
score) would control the chance of any false flag among all comparisons; Bonferroni / Holm on per-comparison p-values need
p below 0.05/84, i.e. about 1,700 worlds.

*Existence step (decided 2026-12-11, RL-572–RL-575; added RL-578).* The family-wise idea above is now applied per ordered
relation pair: the largest pair score (term 33) over the community pairs, raw form primary and scaled form beside it,
compared with the same statistic in each world; an existence claim (term 31) needs S > 0. Where the link sits is a
separate location claim (term 32), because scores at community pairs sharing a community move together (term 9). The
"probably conservative" remark above was measured in RL-576 and is removed in the seesaw no-link yardstick, step 2:
existence test, by matching recipes (term 10,
RL-577/RL-578). H0/H1: term 10.

### E15. Outside single-relation facets, what lets the fit tell a community link from mixed loadings, and when does that fail?
*(2026-12-07, owner: "We agreed that for leaf facets and their entities we cannot distinguish ... But what allows us to
make such a distinghusing for non-leaf facets and their entities? Shouldn't triangulation through other facets also lead
to a similar distinghushing problem?"; concepts only, builds on E13; RL-517.)* Communities are latent dimensions
(terminology note, RL-515).

**Why the rewrite costs.** Two features of the apparatus: an entity's loadings are shared by all its relations, while a
core matrix belongs to one relation; and every factor and core cell is non-negative. A loading on dimension l therefore
predicts ties to the whole of dimension l (every entity loading on l, in proportion to its loading) in every relation of
the entity; a community link Z^(r)_kl adds predicted ties in relation r only, between every entity loading on k and every
entity loading on l. Rewriting a community link of relation r as mixed loadings of a facet that also enters relation r′
keeps r′ unchanged only with a compensating core in r′ that has a negative cell. K = 2: Z^(r) = [[1, 0.3], [0, 1]] moved
into the facet's loadings needs Z^(r′) = (Z^(r))⁻¹ = [[1, −0.3], [0, 1]]. (The facet is at the row end of both relations, as articles
are in child×article and article×journal in `fit/data.RELATIONS`; with the facet at the column end the negative number
sits in the other off-diagonal cell. Worked through cell by cell in
`plans/ticket107_layer2/link_vs_mixed_loadings_explained.md`, RL-519.) Without it, the mixed description over-predicts
ties in r′ wherever the entity's ties there stay within one dimension (the seesaw, term 10; E14).

*[2026-12-10, RL-549: proof and conditions of "needs a negative cell". If every community has a pure entity in facets A and C and the other matrix X_r′ (A×C) has a diagonal positive core D, any exact rewrite U_A′ = U_A S, U_C′ = U_C T, core Z′ needs S, T ≥ 0 (pure rows) and S Z′ Tᵀ = D (full column rank), so S⁻¹ = Z′ Tᵀ D⁻¹ ≥ 0; a non-negative matrix with a non-negative inverse is monomial (Berman & Plemmons 1994, p. 2; Plemmons & Cline 1972), i.e. a relabelling/rescaling: A's memberships cannot be mixed. Checked: 147,425 random matrices K 2–5, SymPy K 2. Does not cover: communities without pure entities; X_r′ with links of its own (failure 1); approximate fits (how large the cost is, failure 2); whether the fit chooses or we detect the absorbed description.]*

*[2026-12-10, RL-551: Lean-checked (fit/lean/AnchorsStayPure.lean, standard axioms only): any exact non-negative alternative of X_{r2} = U_A diag(d) U_Cᵀ (d > 0, a pure entity per community in A and C) keeps every pure A-entity pure (rank-free). Final combinatorial step (no diagonal-core description of a linked X_{r1}) not formalised *(superseded: formalised RL-554, note below)*. Literature: the core is a special case of NMF uniqueness when both factors are separable / sufficiently scattered (Donoho & Stodden 2003; Laurberg et al. 2008; Huang, Sidiropoulos & Swami 2014; review Fu et al. 2019), which pins the whole U_A up to relabelling and rescaling; single-matrix tri-factorisation non-identifiable without such conditions (Saha, Barbarino & Gillis 2025 preprint); MMSB analogue Mao, Sarkar & Chakrabarti 2021. Exact results; noise not covered.]*

*[2026-12-10, RL-553: literature read at theorem level (full texts of Fu et al. 2019, Saha et al. 2025, Mao et al. 2021). Single-matrix non-identifiability = Saha, Barbarino & Gillis 2025 §4 (same identity as E13); their Thm 4.1 / 4.2 and Mao et al. Thm 2.1 give uniqueness only among alternatives that are themselves constrained (pure entities / minimal core volume / memberships summing to 1). Pinning step = Huang, Sidiropoulos & Swami 2014 (both factors sufficiently scattered ⇒ any exact NMF of the same size equal up to relabelling and rescaling; statement read in Fu et al. 2019; pure entities ⇒ sufficiently scattered, Saha et al. §2). Collective corollary not found in the literature; two-line consequence. Exact results only.]*

*[2026-12-11, RL-562: current status. The final step is formalised (Lean, RL-554): [R5](plans/ticket107_layer2/proofs_and_checks.md#r5) (two-facet) and [R6](plans/ticket107_layer2/proofs_and_checks.md#r6)
(same-facet), resting on [R4](plans/ticket107_layer2/proofs_and_checks.md#r4) (pure entities stay pure) and [R9](plans/ticket107_layer2/proofs_and_checks.md#r9) (monomial lemma). Within one relational matrix,
uniqueness only among constrained alternatives ([R2](plans/ticket107_layer2/proofs_and_checks.md#r2)). Reverse direction, mixed memberships re-described as a
link: excluded exactly by pure entities in both facets ([R10](plans/ticket107_layer2/proofs_and_checks.md#r10)). Approximate fits: not covered ([open item](plans/ticket107_layer2/proofs_and_checks.md#open-approx)).]*

**Why triangulation through other facets does not, in general, bring the single-relation problem back.** The evidence in
r′ is not a measure of individual partners' loadings: an added loading on l predicts ties to all of dimension l, so giving
the entity's own partners in r′ a loading on l does not remove its over-prediction to the other entities of l, and it
makes those partners over-predict in their own relations. Nothing cancels (non-negativity), so the cost accumulates along
the chain instead of being passed on. The evidence rests on dimension l being anchored by entities whose ties stay within
l (E13 (iii)).

**When it fails.**
1. *The same pattern in every relation.* If every core can be written Z^(r) = M_a D_r M_bᵀ, with one non-negative matrix
   M_f per facet f and D_r diagonal, then mixed loadings U^(f) M_f with diagonal cores D_r are the same fit:
   $$U^{(a)} M_a D_r M_b^{\top} U^{(b)\top} = \big(U^{(a)}M_a\big)\,D_r\,\big(U^{(b)}M_b\big)^{\top}.$$
   Example: M = [[1, 0.2], [0.2, 1]] in every facet gives M Mᵀ = [[1.04, 0.4], [0.4, 1.04]], a community link of 0.4 in
   every relation. "Between-community ties in every relation" and "every entity partly on both dimensions" (overlapping
   dimensions) are then one fit; no entity is pure, so nothing anchors the distinction. A single-relation facet is the
   special case: with one relation, any core factors this way (M_b = Zᵀ, the other matrices identity). *[RL-562: if the
   diagonal-core description has a pure entity for every community in both facets of a relational matrix, no exact
   description with a link exists for that matrix ([R10](plans/ticket107_layer2/proofs_and_checks.md#r10)); so both descriptions can be exact only if the mixed
   description lacks pure entities in a facet.]*
2. *Few ties.* What the mixed description costs in r′ grows with the entity's ties in r′. An entity with ties in one
   relation only behaves like an entity of a single-relation facet, whatever its facet.
3. *The search.* Identifiable in principle is not found in practice: when the fit keeps cores diagonal, the evidence can
   show only as misfit, not as a community link in the core; that the misfit is a seesaw is possible, not necessary (E14;
   a planted counterexample: [open item](plans/ticket107_layer2/proofs_and_checks.md#open-approx)).

**Relations of a facet with itself (article×article).** Both ends use the same loading rows, so the imitating mixing M
must satisfy M D Mᵀ = Z (E13 correction): Z = [[1, 0.3], [0.3, 1]] is imitated by A-articles (0.988, 0.152) and
B-articles (0.152, 0.988) with an identity core matrix; multiplying every article row by Z itself would give within-A
ties of 1.09 instead of 1. Undoing this mixing in the articles' other relations needs M⁻¹ = [[1.036, −0.159], [−0.159,
1.036]], again negative cells. A community link with a cross cell above √(Z_kk Z_ll) cannot be imitated at all when the
diagonal is observed ([R7](plans/ticket107_layer2/proofs_and_checks.md#r7)); with our masked diagonal this single-matrix statement is open ([R7′](plans/ticket107_layer2/proofs_and_checks.md#r7p)), and
[R6](plans/ticket107_layer2/proofs_and_checks.md#r6) covers article×article through the articles' other relational matrices.

**Within a single-relation facet**, the rewrite U^(b)Zᵀ applies one matrix to every entity of the facet: a community link
is the same fit as one common re-mixing of all its entities (E13). Mixing concentrated on particular entities (bridges)
is not; that contrast is what the homogeneity measurement (term 12) uses. A mixed entity of such a facet has tie cells in
both dimensions by construction (its loadings follow its own ties), so that per-entity fact separates nothing.

### E16. What is the difference between an entity's loading and its membership share?
*(2026-12-15, owner: "what is the difference between the loading and memnership share? I thought that they are the same."; concepts
only; terms 13 and 14; RL-663.)* The share is calculated from the loadings, but they answer different questions. **Loading** (cell
u_ik of a factor matrix): how prominent is entity i on dimension k, compared with other entities of its facet? Compare **down a
column**. **Membership share** p_ik: how is entity i divided between the dimensions? Compare **along a row**; the K shares sum to 1.

$$p_{ik} = \frac{u_{ik}\, w_k}{\sum_{l=1}^{K} u_{il}\, w_l}$$

(u_ik: loading after scaling each column to length 1; w_k: column weight, the same for all entities of the facet.)

**Worked example (made up; equal weights).** Articles P (0.90, 0.00), Q (0.10, 0.00), R (0.42, 0.42), S (0.00, 0.91). Shares in
community 1: P 0.90/0.90 = 1.00; Q 0.10/0.10 = 1.00; R 0.42/0.84 = 0.50; S 0. P and Q have the same share, but P is far more
prominent: dividing by the row sum removes the entity's size. R is more prominent in community 1 than Q, yet belongs to it only half.

**When to use which.** Share: does the entity belong to k, and how exclusively? Loading: which of the entities that belong to k
are most prominent in it? **Limits.** Raw loadings can be compared only within one column (the scale of a column is not
determined). For articles the loading largely follows how many ties they have; a high loading is therefore not a closer fit.

## Measures on membership distributions — preferred uses

*Convention recorded 2026-11-18 at the owner's request ("record the preferred measures for how entities' community
membership is distributed, so when you decide how to report or compare something you will consider which options will
be the most suitable"). Proposed by the assistant; the owner noted that main communities may suit within/between counts
but be insufficient for other purposes.* p, q: two entities' membership distributions over the K communities (e.g.
weighted memberships, rows summing to 1).

| Measure | What it says | Preferred use | Caution |
|---|---|---|---|
| main community (largest membership) | one label per entity | listing members; a yes/no partition where one is unavoidable (secondary measure of within/between ties) | discards mixing: 0.51/0.49 and 0.49/0.51 get different labels, 0.95 and 0.51 the same |
| co-membership Σ_k p_k q_k | chance that both fall in the same community if each draws one from its own distribution | **ties**: soft within-community share of a tie (closure checks, swap measure B); pairs of articles | depends on concentration (two identical even spreads give 1/K): compare with chance |
| overlap Σ_k min(p_k, q_k) | share of membership the two have in common, 0–1 (= weighted Jaccard numerator; weighted Jaccard = Σ min ÷ Σ max) | **similarity of two entities' profiles** (e.g. swap overlap of an article's social and semantic sides) | treats all communities alike |
| Jensen–Shannon distance | bounded, symmetric difference of two distributions | agreement of the same entity across seeds or fits (Track A) | natural-log floor ≈ 0.17 between unrelated distributions in the toy convention |
| cosine | similarity of direction, ignoring size | weighted memberships of different mass (Track B) | insensitive to how much mass an entity has |
| correlation of tie co-membership between two fits *(DECIDED, owner 2026-12-15: "I approve the proposed concept Correlation of tie co-membership between two fits"; RL-640)* | for the observed ties (i, j) of one relational matrix, the Pearson correlation over ties of C_ij = Σ_k p_ik p_jk in fit 1 and in fit 2: whether two fits keep the same ties inside communities | **comparing two fits or solutions without matching community labels** (stage 4: reported model vs another mode's medoid); beside the tie-weighted mean co-membership of each fit | label-free, so unaffected by forced matches; set it against the same correlation between seeds of one solution (yardstick); says which ties, not which communities |
| linked-minus-unlinked co-membership difference L − M *(DECIDED, owner 2026-12-15: "i approve the proposed concept"; RL-648/649)* | for a pair set (article pairs linked in the data, e.g. sharing a child hyperedge), the mean co-membership C_ij = Σ_k p_ik p_jk of the linked pairs (L) minus that of the unlinked pairs (M); equals the uniform-null excess ÷ (1 − s), s = linked pairs ÷ all article pairs (E9) | **coherence of a pair set that covers a large share of all pairs** (idea pairs, s = 0.56), beside the uniform-null and degree-corrected excesses | the uniform-null excess is diluted by the factor 1 − s because the linked pairs are also in the null; for small pair sets (author pairs, s ≈ 0.0005) L − M ≈ the uniform-null excess; not degree-corrected |
| Spearman rank over K | order of communities | **not recommended** over all K (ranks of many near-zero entries are noise); top-m Jaccard (overlap of the m largest communities) instead when order matters | — |

Choose by the question: a tie or pair → co-membership; two profiles → overlap or Jensen–Shannon; one label → main
community, reported beside a soft measure.
