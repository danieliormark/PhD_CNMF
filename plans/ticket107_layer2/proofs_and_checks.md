# Proofs and checks

*Ticket 107, M1. Started 2026-12-11 (RL-562) at the owner's request: "For prooves I think we can make a separate md. If
possible, the gloassary can mention prooves/checks and make a hyperlink to the relevant section in the proofs and
checks.md". One section per claim, each with an anchor (`#r1` … `#r12`, `#s1`, `#s2`) that GLOSSARY entries link to.
Statements of the identifiability results, the literature terms (separable, sufficiently scattered) and the list of what
is not covered stay in [`identifiability_results.md`](identifiability_results.md); this file holds the proofs and the
checks. Checking order: numerical → SymPy → Lean for central, unpublished, purely mathematical claims (SESSION_PROTOCOL
§L 7a).*

**Status labels.** *Literature*: a cited result or a standard identity. *Derived*: our proof. *Open*: no proof.
**Check labels.** *Lean*: machine-checked proof, no `sorry`, only the standard axioms `propext`, `Classical.choice`,
`Quot.sound`. *SymPy*: symbolic algebra over general symbols. *Numerical*: random or measured instances; they support a
claim but do not prove it.

**Table 1.** Claims, status, checks and where they are used.

| # | Claim (short) | Status | Checks | Used in GLOSSARY |
|---|---|---|---|---|
| [R1](#r1) | one two-facet matrix: a link can always be moved into either facet's memberships | literature (identity) | identity; planted worlds | 7, 8, 10, 26; E13 |
| [R2](#r2) | one matrix with pure entities: uniqueness only among constrained alternatives | literature | — | E13 |
| [R3](#r3) | NMF uniqueness when both factors are sufficiently scattered | literature | — | 25; E15 |
| [R4](#r4) | pure entities stay pure in every exact alternative | derived | Lean | E15 |
| [R5](#r5) | collective, two-facet: no exact absorption with pinned facets | derived | Lean; model level | 8, 10; E13, E15 |
| [R6](#r6) | collective, same-facet: the same for article×article | derived | Lean; model level | 8, 10; E13, E15 |
| [R7](#r7) | one same-facet matrix, unmasked diagonal: absorption needs a positive semidefinite core | derived | SymPy; numerical | 22; E13 |
| [R7′](#r7p) | the same with a masked diagonal | **open** | numerical | 22; E13 |
| [R8](#r8) | relative link strength unchanged by rescaling | derived | SymPy | 22 |
| [R9](#r9) | monomial lemma: S M = I with S, M ≥ 0 ⇒ S monomial | literature | Lean; numerical; SymPy | 26; E15 |
| [R10](#r10) | no exact false between-community link with pure entities | derived | Lean; numerical example | 8, 27 |
| [R11](#r11) | with pure entities, no rigid rotation except a relabelling keeps non-negativity | derived | SymPy (K 2); numerical (K 3, 4) | 26 |
| [R12](#r12) | links identical in every relational matrix a facet enters are absorbed exactly into the memberships of that facet's entities; different links are not | derived (short algebra) | numerical | 8, 34 |
| [S1](#s1) | each relational matrix's total is reconstructed at a stationary point (KL) | derived; exact only at an interior stationary point | numerical (real fits) | 9; E14 |
| [S2](#s2) | per-entity relation-weighted residual totals sum to zero at a stationary point (KL) | derived; exact only at an interior stationary point and, for children, up to a λ_child term | numerical (real fits; toy autograd) | 10; E14 |
| [open-approx](#open-approx) | size of the cost of a forced absorption (and of a seesaw) in approximate fits | **open** | — | 8, 10 |

**Setting** (as in `identifiability_results.md` §1). $\hat X_r = U^{(a)} Z^{(r)} U^{(b)\top}$, non-negative factor matrices
shared by all relational matrices of a facet, one non-negative K × K core per relational matrix. A *pure entity* of
community k has the row $c\,e_k^\top$, $c > 0$. An *exact alternative* has the same K and gives the same reconstructed
values on every cell the loss sees.

## Identifiability: community link vs mixed memberships

<a id="r1"></a>
### R1 — one two-facet matrix: link ≡ mixing (literature)
For any non-negative core Z,
$$U\,Z\,V^\top = U\,I\,(VZ^\top)^\top = (UZ)\,I\,V^\top ,$$
and $VZ^\top$, $UZ$ are non-negative because Z is. So every link can be moved into either facet's memberships with every
reconstructed value unchanged. Source: Saha, Barbarino & Gillis (2025), §4 (full text read, RL-553); Kolda & Bader
(2009), §4.3 for Tucker models generally. **Checks:** the identity; planted worlds: single-relation facets never keep a
planted link in the core (RL-503).

<a id="r2"></a>
### R2 — one matrix with pure entities: uniqueness among constrained alternatives only (literature)
Saha et al. (2025) Thm 4.1 (separable factors, alternatives also separable) and Thm 4.2 (sufficiently scattered factors,
alternatives of minimal $|\det G|$); Mao, Sarkar & Chakrabarti (2021) Thm 2.1 (mixed-membership blockmodel; the proof
assumes the alternative also has pure nodes). Statements and how they were read: `identifiability_results.md` Table 1.
Consequence: within one matrix, a description without pure entities (the absorbed one) is excluded only by assumption.

<a id="r3"></a>
### R3 — NMF uniqueness with sufficiently scattered factors (literature)
Huang, Sidiropoulos & Swami (2014), *IEEE TSP* 62(1); as stated in Fu et al. (2019) §IV. Every exact non-negative
factorisation of the same size equals the truth up to relabelling and rescaling. Covers every alternative (unconstrained).

<a id="r4"></a>
### R4 — pure entities stay pure (derived)
Let $a(k)$ be a pure A-entity and $c(l)$ a pure C-entity, with rows $c_{A,k} e_k^\top$ and $c_{C,l} e_l^\top$. Take the
equality $U_A' Z' U_C'^\top = U_A\,\mathrm{diag}(d)\,U_C^\top$ only at the cells $(a(k), c(l))$. With
$S_{kj} = U'_{A,a(k)j}$ and $M_{jl} = (Z'U_C'^\top)_{j,c(l)} / e_l$, where $e_l = c_{A,l}\,d_l\,c_{C,l} > 0$, this gives
$$SM = I,\qquad S \ge 0,\; M \ge 0 .$$
By R9, each row of S has at most one non-zero cell. No rank argument is used, and nothing is assumed about the alternative
beyond non-negativity.

**Checks:** Lean `anchors_stay_pure` (with `row_at_most_one`), file `fullscale_pipeline/m1/fit/lean/AnchorsStayPure.lean` (RL-551).

<a id="r5"></a>
### R5 — collective corollary, two-facet (derived)
Statement: `identifiability_results.md` Table 1, R5.

1. By R4 applied to $X_{r_2}$, each pure A-entity loads in the alternative on at most one community. By R4 applied to
   $X_{r_3}$, the same holds for each pure B-entity.
2. With a diagonal core $\mathrm{diag}(g)$ for $X_{r_1}$, the cell between the pure-k A-entity and the pure-k B-entity is
   $\sum_j U'_{A,a(k)j}\, g_j\, U'_{B,b(k)j}$. It equals $c_{A,k} Z_{1,kk} c_{B,k} > 0$, so some community j carries both.
   The link cell (pure-k A, pure-l B) is $> 0$, so some community j′ carries both of those. The pure-k A-entity has a
   single community, so $j = j'$: the pure-k and the pure-l B-entities both load only on j.
3. Take $X_{r_3}$ at the cells (pure-k B, pure-l D) and (pure-l B, pure-l D). In the truth these are
   $0$ (diagonal core, $k \ne l$) and $c_{B,l} d_{3,l} c_{D,l} > 0$. In the alternative both equal
   (B-entity's loading on j) × $(Z_3' U_D'^\top)_{j, d(l)}$. The first forces the second factor to 0; then the second cell
   is 0, a contradiction.

**Checks:** Lean `no_exact_absorption` (RL-554); model level: in the two-facet design, the best fit with a diagonal core for the linked matrix keeps a positive loss (0.0179, RL-546).

*[2026-12-11, RL-571 (finding T4), recorded RL-578: the proof uses one positive link cell of $Z_1$ and places no condition on
its other off-diagonal cells, so R5 holds for any number of links in $X_{r_1}$ (a set of links), provided $X_{r_2}$ and
$X_{r_3}$ have diagonal true cores. The same applies to [R6](#r6).]*

<a id="r6"></a>
### R6 — collective corollary, same-facet (derived)
Statement: `identifiability_results.md` Table 1, R6.

As [R5](#r5), with one facet. Two pure A-entities are different entities, so their cell is off the diagonal and observed. The
link cell (pure-k A, pure-l A) $> 0$ forces both onto one community j. Taking $X_{r_2}$ at (pure-k A, pure-l C) and
(pure-l A, pure-l C) gives the same contradiction. The masked diagonal is never used.

**Checks:** Lean `no_exact_absorption_same_facet` (RL-554); model level RL-546 (same-facet design).

<a id="r7"></a>
### R7 — one same-facet matrix, unmasked diagonal (derived)
$U'DU'^\top$ is symmetric and positive semidefinite. If $UZU^\top = U'DU'^\top$, then $U(Z - Z^\top)U^\top = 0$, so
$Z = Z^\top$ (full column rank). With a left inverse L ($LU = I$), $Z = L\,U'DU'^\top L^\top$ is positive semidefinite.
For K = 3 the determinant condition and an explicit non-negative S with $SS^\top = Z$ give the iff (RL-547 C1, C2).

**Checks:** SymPy (determinant; explicit factor) and numerical (200,000 random cores; 3,000 cases for the semidefinite step), RL-547, `fit/model_level_checks_rl547.py`.

<a id="r7p"></a>
### R7′ — one same-facet matrix, masked diagonal (open)
No proof. Numerical only (RL-546, experiment 1). Not needed for our data: article×article exists only in the article×article
approach, where articles also enter child×article, article×affiliation and article×journal, so [R6](#r6) applies (RL-555).

<a id="r8"></a>
### R8 — relative link strength is unchanged by rescaling (derived)
Rescale communities: $U^{(a)} \to U^{(a)}C$, $U^{(b)} \to U^{(b)}D$ with positive diagonal C, D; the core becomes
$C^{-1} Z D^{-1}$, i.e. $Z_{kl} \to Z_{kl}/(c_k d_l)$. Same-facet ($D = C$): $Z_{kl}/\sqrt{Z_{kk}Z_{ll}} \to
\frac{Z_{kl}/(c_k c_l)}{\sqrt{Z_{kk}Z_{ll}/(c_k^2 c_l^2)}}$, unchanged. Two-facet: $Z_{kl}Z_{lk}/(Z_{kk}Z_{ll})$ is multiplied by
$\frac{c_k d_k\, c_l d_l}{c_k d_l\, c_l d_k} = 1$, unchanged; the one-direction ratio $Z_{kl}/\sqrt{Z_{kk}Z_{ll}}$ is multiplied
by $\sqrt{c_l d_k/(c_k d_l)}$, which is not 1 in general. **Checks:** SymPy, RL-547 C5–C6.

<a id="r9"></a>
### R9 — monomial lemma (literature)
If $SM = I$ with S, M square and non-negative, then $MS = I$ too. Suppose row i of S has non-zero cells in columns j and
j′. For $l \ne i$, $(SM)_{il} = 0$ is a sum of non-negative terms, so $M_{jl} = M_{j'l} = 0$: rows j and j′ of M are zero
outside column i, and $M_{ji} > 0$ because M is invertible (no zero row). Then $(MS)_{jj'} = M_{ji}S_{ij'} > 0$ if
$j \ne j'$, contradicting $MS = I$; so $j = j'$. Two different rows of S cannot have their single non-zero cell in the same
column, because they would then be proportional and S would not be invertible. Source:
Berman & Plemmons (1994), p. 2 (via a secondary source); Plemmons & Cline (1972). **Checks:** Lean `row_at_most_one`,
`rows_distinct_columns`; numerical 147,425 random matrices (K 2–5) and SymPy K = 2, RL-549,
`fit/model_level_checks_rl549.py`.

<a id="r10"></a>
### R10 — no exact false between-community link (derived)
Statement: `identifiability_results.md` Table 1, R10.

1. By R4 applied to $X_r$, each pure A-entity's new row has at most one non-zero cell; by R4 applied to $X_r^\top$, the same
   holds for each pure C-entity. Each such row has one, because the cell (pure-k A, pure-k C) is positive. Call the columns
   $j(k)$ and $i(l)$.
2. The cell (pure-k A, pure-l C) of the alternative is the single product $U'_{A,a(k)j(k)}\,Z'_{j(k)i(l)}\,U'_{C,c(l)i(l)}$.
   In the truth it is 0 for $k \ne l$ and positive for $k = l$. So $Z'_{j(k)i(l)} = 0$ for $k \ne l$ and $\ne 0$ for $k = l$.
3. Hence $j$ and $i$ are one-to-one, so (K finite) they reach every community, and every cell of $Z'$ is one of the cells in
   step 2. Each row and column of $Z'$ has at most one non-zero cell.

**When the reverse direction exists (example, exact arithmetic).** K = 2, $U_A = I$ (two pure A-entities), $D = I$, and two
B-entities with rows $(3/4, 1/4)$ and $(1/4, 3/4)$ (no pure B-entity). $X = U_A D U_B^\top$ has rows $(3/4, 1/4)$ and
$(1/4, 3/4)$. The alternative $U_B' = I$, $Z' = \begin{pmatrix}3/4 & 1/4\\ 1/4 & 3/4\end{pmatrix}$ gives the same X exactly and
carries a link of relative link strength $1/3$. Adding pure B-entities $(1, 0)$ and $(0, 1)$ makes every link impossible
(the statement above); this particular alternative would give $(1, 0)$ the row $(1,0)\,M^{-1} = (3/2, -1/2)$, with $M$ the core above, a
negative cell (R9: the inverse of a non-monomial non-negative matrix has a negative cell). With only $(1, 0)$ added, a
smaller one-directional link remains possible: $Z' = \begin{pmatrix}1 & 1/4\\ 0 & 3/4\end{pmatrix}$ with new B-rows $(1,0)$,
$(0,1)$, $(2/3,1/3)$ (checked numerically, RL-555). Pure entities are needed for every community.

**Collective form (identity).** If $U_A = U_{A0} M$ with $U_{A0} \ge 0$ and $M \ge 0$ not monomial, every relational matrix
of facet A can be rewritten with $U_{A0}$ and core $M Z^{(r)}$ (A as row facet) or $Z^{(r)} M^\top$ (A as column facet).
An exact un-mixing of a facet therefore puts the same link pattern into *every* relational matrix of that facet at once,
unless the other facet of such a matrix is a single-relation facet that takes $M$ back into its memberships (R1).

**Checks:** Lean `no_exact_spurious_link` (RL-555); the K = 2 examples checked numerically (RL-555).

<a id="r11"></a>
### R11 — with pure entities, no rigid rotation except a relabelling keeps non-negativity (derived)
Statement: let T be an orthogonal K × K matrix and let facet f have a pure entity for every community. If $U^{(f)}T \ge 0$,
then T is a permutation matrix. Proof: the pure entity of community k gets the row $c\,e_k^\top T$, i.e. c times row k of
T, so every row of T is non-negative: $T \ge 0$. Two different rows of T are orthogonal; with non-negative cells their
non-zero cells lie in different columns. K rows, each non-zero, with disjoint supports in K columns: each row has exactly
one non-zero cell, which is 1 because the row has unit length. So T is a permutation. Meaning: in a non-negative model
with pure entities the "rotational ambiguity" (GLOSSARY 26) is never a rigid rotation; absorbing a link is an oblique
change of axes. **Checks:** SymPy K = 2 (all 2 × 2 orthogonal matrices with non-negative cells: the identity and the
swap); numerical K = 3, 4 (no non-negative matrix among 200,000 random orthogonal ones each), RL-562,
`fit/model_level_checks_rl562.py`.

<a id="r12"></a>
### R12 — links identical across a facet's relational matrices are absorbed exactly; different links are not (derived)
Setting: facet A enters two two-facet relational matrices on the row side, $X_{r_1} = U_A Z_1 U_B^\top$ and
$X_{r_2} = U_A Z_2 U_C^\top$; $Z_1$ invertible; only the memberships of A's entities change, $U_A' = U_A S$ with S
invertible, $Z_1' = S^{-1}Z_1$, $Z_2' = S^{-1}Z_2$ (so $X_{r_1}$, $X_{r_2}$ are unchanged). Statement: both new cores are
diagonal with $U_A' \ge 0$ if $Z_2 = Z_1 E$ for a diagonal $E > 0$ (the same links, columns rescaled); if $Z_2$ is not of
this form, no such S exists. Proof: $Z_1'$ diagonal, $S^{-1}Z_1 = D_1$, forces $S = Z_1 D_1^{-1}$; then
$U_A S = U_A Z_1 D_1^{-1} \ge 0$ because all three are non-negative. $Z_2' = D_1 Z_1^{-1} Z_2$ is diagonal iff
$Z_1^{-1}Z_2$ is diagonal, i.e. $Z_2 = Z_1 E$. Meaning: a set of links that is the same in every relational matrix a
facet enters is the same model as mixed memberships of that facet's entities; only differences between the matrices'
links leave traces such as the seesaw (GLOSSARY 8, 34). Not covered: same-facet matrices (S acts on both sides), links
shared by only some of a facet's matrices, changes in several facets at once.
**Checks:** numerical (K 3, facet A with pure and mixed entities, link {0,1} at 0.3 in $Z_1$): same links → off-diagonal
max 0.0 in both new cores, $U_A S \ge 0$, $X_{r_1}$, $X_{r_2}$ unchanged (max |diff| 0.0); $Z_2$ diagonal → $Z_2'$ needs a
cell of −0.465 (RL-573, `fit/model_level_checks_rl573.py`). SymPy not run (short linear-algebra step).

<a id="open-approx"></a>
### Open — size of the cost in approximate fits
Every result above is about exact equality. No result bounds how much loss a forced absorption costs in a fit with noise
and sparsity, and no lower bound on the seesaw score can hold without further assumptions (counterexample: a planted
child×article link at ρ 0.6 was not kept in the core and left no seesaw toward parent×child, because the planted
communities were lost; RL-503, RL-504). Discussed in RL-555; not attempted (owner to decide).

## Stationary points of the fit

**Setting of the fit** (`fit/loss.py`, `fit/solver.py`, `fit/terms.py`). Training loss
$$\mathcal L = \sum_r w_r\,\ell_r + \lambda_{\text{child}}\,T(U^{(\text{child})}),\qquad
\ell_r = \sum_{(i,j)\in\Omega_r}\big(\hat x_{ij} - x_{ij}\log \hat x_{ij}\big) + \text{const},$$
generalised KL (β = 1); $\Omega_r$ = observed rows × all columns, minus hidden cells and (article×article) the diagonal.
T is the child word-similarity contrast term; it uses $U_{\text{norm}} = U/\lVert U_{\cdot k}\rVert$ (column L2 norms,
differentiable) times column weights computed without gradient. Adam step on every cell, then every cell clamped at
$10^{-7}$. Stop when the relative change of the total loss over 20 epochs is below $10^{-4}$. A *stationary point* here
means a point where the projected gradient is zero: interior cells have zero partial derivative; cells at the floor have
a non-negative one (moving them down is blocked).

<a id="s1"></a>
### S1 — each relational matrix's total is reconstructed (derived)
**Statement.** At a stationary point, for every relational matrix r,
$$\sum_{(i,j)\in\Omega_r}\hat x_{ij} - \sum_{(i,j)\in\Omega_r} x_{ij} \;=\; \frac{10^{-7}}{w_r}\sum_{(c,d)\ \text{at the floor}} \frac{\partial\mathcal L}{\partial Z^{(r)}_{cd}} \;\ge 0 ,$$
so the two totals are equal when no core cell sits at the floor, and otherwise differ by a small non-negative amount.
**Proof.** $\hat x$ is linear in $Z^{(r)}$, so for the direction "multiply every cell of $Z^{(r)}$ by c",
$\frac{d}{dc}\,w_r\ell_r(cZ^{(r)})\big|_{c=1} = w_r\sum_{\Omega_r}(\hat x - x)$. Only $\ell_r$ depends on $Z^{(r)}$ with a
gradient (T sees the cores only through the column weights, computed without gradient). The same derivative equals
$\sum_{cd} Z^{(r)}_{cd}\,\partial\mathcal L/\partial Z^{(r)}_{cd}$; interior cells contribute 0 and floor cells
$10^{-7}\times$ a non-negative partial derivative. **What this does not cover:** the fits stop on the relative-change rule,
not at an exact stationary point, so measured totals can differ in either direction. **Checks:** real stage-2 K-4 fits,
reconstructed ÷ data total per relational matrix 0.987–1.007 (RL-510); values below 1 cannot come from the floor term, so
they come from stopping before stationarity (or from the measurement's cell set) — not separated. **Used by:** the
agreement of the two forms of β (GLOSSARY 9).

<a id="s2"></a>
### S2 — per-entity residual totals across relational matrices (derived)
**Statement.** At a stationary point, for every entity i of facet f,
$$\sum_{r \ni f} w_r\Big(\sum_{j}\hat x^{(r)}_{ij}-\sum_{j}x^{(r)}_{ij}\Big) \;=\; 10^{-7}\!\!\sum_{k\ \text{at the floor}}\frac{\partial\mathcal L}{\partial U^{(f)}_{ik}} \;-\; \lambda_{\text{child}}\,\delta_{f,\text{child}}\,\frac{d}{dc}T\big|_{c=1},$$
sums over i's cells in $\Omega_r$ (its row, or its column where f is the column facet; both for article×article). The
last term is the derivative of T along "multiply child i's row by c".
**Proof.** $\hat x$ is linear in row i of $U^{(f)}$, so the derivative of $\sum_r w_r\ell_r$ along "multiply row i by c" is
the left-hand side. The derivative of $\mathcal L$ along the same direction is $\sum_k U^{(f)}_{ik}\,\partial\mathcal
L/\partial U^{(f)}_{ik}$, which at a stationary point is the floor term. For facets other than children T has no gradient,
so the last term is absent. For children, rescaling row i leaves child i's own membership shares unchanged only if the
column norms were fixed; in the fit they are differentiable and row i contributes to them, so all children's normalised
values shift slightly and the derivative of T is small but not zero.
**What this does not cover:** stopping before stationarity (as S1).
**Checks:** real fits, per-entity weighted residual across relational matrices 0.1–0.4 % against 10–60 % per relational
matrix (RL-512); toy autograd check of the child-term derivative (300 children, K 4, random W): median 2.6e-5, about
0.5 % of the median gradient row size, and 1e-19 with the column norms detached (RL-562,
`fit/model_level_checks_rl562.py`). **Used by:** GLOSSARY 10 (limits) and E14: offsets between relational matrices exist
at the level of entities with or without community links.
**Correction recorded:** E14 had called S1 and S2 exact and said that "the clamp does not block these directions" and that
"the λ_child term adds nothing"; both are corrected here (RL-561, RL-562).

## Files and how to re-run the checks

- Lean: `fullscale_pipeline/m1/fit/lean/AnchorsStayPure.lean` (copy of `~/lean_pilot/LeanPilot/AnchorsStayPure.lean`).
  Compile with minimal imports and a direct `LEAN_PATH` (`import Mathlib` through lake timed out on NFS): from
  `~/lean_pilot`, with `~/.elan/bin` on PATH, `LP=$(ls -d .lake/packages/*/.lake/build/lib/lean | tr '\n' ':');
  TC=$(dirname $(dirname $(elan which lean))); LEAN_PATH="$LP$TC/lib/lean" lean LeanPilot/AnchorsStayPure.lean` (about 2
  min). Ends with `#print axioms`. Theorems: `row_at_most_one`, `rows_distinct_columns` (R9), `anchors_stay_pure` (R4),
  `no_exact_absorption` (R5), `no_exact_absorption_same_facet` (R6), `no_exact_spurious_link` (R10).
- SymPy / numerical: `fullscale_pipeline/m1/fit/model_level_checks_rl547.py` (R7, R8), `model_level_checks_rl549.py`
  (R9), `model_level_checks_rl562.py` (R11, S2 child term); run from `fullscale_pipeline/m1` with `python -m fit.<name>`.
- Model level: `fullscale_pipeline/m1/fit/model_level_joint_links.py` (RL-546).
