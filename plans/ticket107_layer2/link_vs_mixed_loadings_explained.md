# Community link vs mixed loadings: a worked explanation with 2 × 2 examples

*Ticket 107, M1. Written 2026-12-07 (RL-519) for the owner; kept as a separate file at the owner's request
(2026-12-08: "Could you please record this explanation on git in a separate .md file?"). Concepts and arithmetic only,
no fit results. Related glossary entries: E13 (with its 2026-12-07 correction note), E14 (the seesaw measurement), E15
(community link vs mixed loadings outside single-relation facets).*

*Revised 2026-12-08 (RL-522), after the owner's questions on this file: "Key terms" section added (mixed entity,
mixing); Part 1 point 3 now gives the source of the tie formula and no longer mentions a "relation scale" s_r, which
the fitted model does not have; Part 4 names the mixing matrix wherever it says "mixing".*

*Revised 2026-12-08 (RL-523), owner's question on the K = 2 formula: Part 1 point 3 now also gives the general form
for any number of dimensions K, in words, with its two special cases and a K = 3 worked example.*

## Questions answered

Owner, 2026-12-07, about the example "K = 2, dimensions A and B. Suppose the truth has a community link from A to B in
article×article: Z = [[1, 0.3], [0, 1]]. Moving the link into the articles' loadings keeps article×article unchanged. To
keep child×article unchanged as well, its core would have to become Z⁻¹ = [[1, −0.3], [0, 1]] ...":

> 0. is article*article a proper example, given this is a somewhat recoursive, within-facet relation rather a between
> facet one? Does it differ qualitatively from other relations?
> 1. you claim that Moving the link into the articles' loadings keeps article×article unchanged. How does it work for a
> relation with entities from 2 facets?
> 2. why to keep child×article unchanged as well, its core tensor would have to become Z⁻¹ = [[1, −0.3], [0, 1]].

and: "please be careful with language ... My knowledge of matrix algebra is limited, so you may need elaborate on it".

Part 1 sets out the building blocks. Parts 2–4 answer questions 1, 2 and 0, in that order, because question 0 is easiest
to see after the other two.

## Key terms: mixed entity and mixing

Both terms are about loadings: each entity's numbers on the K latent dimensions (Part 1, point 1). With K = 2
dimensions A and B, an entity's loadings are written as a row (u_A, u_B).

- **Mixed entity (mixed loadings).** An entity whose loadings are spread over more than one dimension. Example: an
  article with loadings (1, 0.3) loads mainly on A and also on B. An article with (1, 0) is not mixed: it loads on A only.
- **A mixing of a facet's loadings.** One fixed recipe applied to the loading row of *every* entity of one facet (every
  article, say), which moves part of each entity's loading on one dimension onto another dimension. The recipe is a K × K
  table of numbers of 0 or more, the **mixing matrix M**. Each entity's new row is its old row multiplied by M (how to
  multiply a row by a matrix is spelled out in Part 1, point 5). Example with M = [[1, 0.3], [0, 1]]:
  - an A-article (1, 0) becomes (1·1 + 0·0, 1·0.3 + 0·1) = (1, 0.3): it is now a mixed entity;
  - a B-article (0, 1) becomes (0·1 + 1·0, 0·0.3 + 1·1) = (0, 1): unchanged.

  So this mixing makes every A-article carry, besides its A-loading, 0.3 of it on B.
- **What does not count as a mixing.** A matrix M that only renames the dimensions (M = [[0, 1], [1, 0]] turns (1, 0) into
  (0, 1)) or only stretches them (M = [[2, 0], [0, 1]] turns (1, 0) into (2, 0)) leaves every single-dimension entity on a
  single dimension. It mixes nothing. A **genuine mixing** is any M that does more than rename or stretch.
- **Undoing a mixing.** Turning the mixed rows back into the original rows. That needs the inverse of M, M⁻¹ (Part 1,
  point 6), which for a genuine mixing always contains a negative number (Part 3).
- **A mixing is facet-wide; a planted bridge is not.** A mixing changes all entities of the facet by the same recipe.
  A planted bridge (proposal 3) is one selected entity whose loadings were split; other entities are untouched. This
  file is about facet-wide mixings, because those are what can stand in for a community link.

## Summary

- **Within a relation between two different facets** (for example child×article), a community link (a non-zero
  off-diagonal cell of the relation's core matrix) and mixed loadings of one facet's entities reconstruct exactly the same
  ties (Part 2).
- **An entity's loading row is shared by all its relations.** So the mixed loadings also predict ties in the entity's
  other relations, ties the data do not have. Removing them would need a negative number, which the model does not
  allow. This difference is what lets the data choose between the two descriptions (Part 3).
- **In a relation of a facet with itself** (article×article), the same loading rows sit at both ends of a tie, so a
  mixing enters twice. Mixing can then imitate only symmetric community links whose cross cell is at most the geometric
  mean of the two within-dimension cells. The first version of the example (RL-517) overlooked this (Part 4).

## Part 1. Building blocks

I use K = 2 latent dimensions (communities), called A and B.

**1. Loading row.** Each entity (an article, a child hyperedge, a journal…) has one number per dimension: its loadings. I write them as a row in brackets. Article a1 = (1, 0) means loading 1 on A and 0 on B.
- All loadings are 0 or more.
- An entity has one loading row, and that same row is used in every relation the entity takes part in.

**2. Core matrix Z^(r).** Each relation r (child×article, article×journal, …) has its own core matrix Z^(r). It is a small table of K × K numbers, here 2 × 2, all 0 or more.
- Its rows stand for the dimensions of the entity at the **row end** of the relation. In the code, child×article has the article at the row end.
- Its columns stand for the dimensions of the entity at the **column end** (in child×article, the child).
- Cell Z_AB (row A, column B) says how strongly a loading on A at the row end combines with a loading on B at the column end.
- Z_AA and Z_BB are the **within-dimension cells** (the diagonal, top-left to bottom-right).
- Z_AB and Z_BA are the **off-diagonal cells**. A non-zero off-diagonal cell is a community link.

I write a 2×2 core matrix row by row: [[Z_AA, Z_AB], [Z_BA, Z_BB]]. So Z = [[1, 0.3], [0, 1]] is this table:

*Table 1. The core matrix Z = [[1, 0.3], [0, 1]]. Rows: the dimension of the entity at the row end; columns: the
dimension of the entity at the column end; cells: how strongly the two loadings combine.*

| | column end on A | column end on B |
|---|---|---|
| **row end on A** | Z_AA = 1 | Z_AB = 0.3 |
| **row end on B** | Z_BA = 0 | Z_BB = 1 |

**3. How one tie is reconstructed.** Take an entity i at the row end with loadings (u_A, u_B), and an entity j at the column end with loadings (v_A, v_B). The reconstructed tie weight is a sum of four products, one per cell of the core matrix:

$$\hat x_{ij} = u_A\,Z_{AA}\,v_A + u_A\,Z_{AB}\,v_B + u_B\,Z_{BA}\,v_A + u_B\,Z_{BB}\,v_B$$

Here x̂_ij is the reconstructed tie weight between i and j in relation r. u_A and u_B are i's loadings, v_A and v_B are j's loadings, and the Z's are the four cells of relation r's core matrix. There is no further factor. (An earlier version of this file mentioned a "relation scale" s_r. The fitted model has none; s_r exists only in the generator of the planted worlds. Correction 2026-12-08, RL-522.)

Why both entities' loadings: what the model reconstructs is a cell of a relation's data matrix, and a cell is a tie between two entities (article i appears in journal j). The reconstructed value must differ from pair to pair. If it used only i's loadings, article i would get the same predicted tie with every journal. Each product is zero when either end has zero loading on its dimension, so a pair of dimensions contributes to a tie only if both ends load on it.

Source: this is how the fitting code reconstructs every cell of every relation (`fullscale_pipeline/m1/fit/loss.py`, function `cell_values`, lines 38–42). The code multiplies the row-end entity's loading row by the core matrix (recipe in point 5) and sums the result against the column-end entity's loading row, which gives exactly these four products. The loss then compares each reconstructed value with the observed tie value. The model form (one factor matrix per facet, shared by all its relations, and one core matrix per relation; `fit/model.py`) was inherited from the earlier chunk13 pipeline. In the literature it is the non-negative matrix tri-factorisation (Ding, Li, Peng & Park 2006, KDD), extended to several related matrices that share factor matrices (collective factorisation of related matrices, Long, Zhang et al. 2006, ICML).

Example: article a1 = (1, 0), child c2 = (0, 1), and the core matrix Z from Table 1. Only the second product is non-zero: 1 × 0.3 × 1 = 0.3. So a1 (an A-article) and c2 (a B-child) get a tie weight of 0.3 only because of the community link Z_AB.

**General form for any number of dimensions K** (added 2026-12-08, owner's question, RL-523). This file uses K = 2 dimensions (A and B) to keep the arithmetic short. A fit has K dimensions, numbered 1 to K (K = 4 in the trial). The reconstructed tie weight is then a sum of K × K products:

$$\hat x^{(r)}_{ij} = \sum_{k=1}^{K}\sum_{l=1}^{K} U^{(a)}_{ik}\, Z^{(r)}_{kl}\, U^{(b)}_{jl}$$

- r: the relation (for example article × journal); a: the facet at its row end (articles); b: the facet at its column end (journals).
- i: an entity of facet a (a row of relation r's data matrix); j: an entity of facet b (a column).
- K: the number of dimensions; k numbers the row end's dimension and l the column end's, each from 1 to K.
- U^(a)_ik: entity i's loading on dimension k (row i, column k of facet a's factor matrix U^(a)); U^(b)_jl: entity j's loading on dimension l.
- Z^(r)_kl: the cell in row k, column l of relation r's core matrix Z^(r), which has K rows and K columns.
- Σ_{k=1}^{K}: "add up over k = 1, 2, …, K". The two sums together run over all K × K pairs (k, l).

In words: for each dimension k of the row entity i, and for each dimension l of the column entity j,
1. take i's loading on k;
2. take the core-matrix cell (k, l) of relation r;
3. take j's loading on l;
4. multiply the three numbers.

Then add all K × K products.
- The K pairs with k = l use the within-dimension (diagonal) cells of the core matrix.
- The other K × K − K pairs use its off-diagonal cells, the community links.
- With K = 2 and A = 1, B = 2, this is exactly the four-product formula above (u_A = U^(a)_i1, v_B = U^(b)_j2, Z_AB = Z^(r)_12, and so on).

Two special cases:
- **No community links** (every off-diagonal cell 0): only the K pairs with k = l remain, x̂_ij = Σ_k U^(a)_ik Z^(r)_kk U^(b)_jk. The trial's fitted core matrices are of this kind in practice (off-diagonal share of the reconstructed tie weight 0.000, RL-481).
- **Article × article:** both ends are articles, so both loadings come from the same factor matrix (a = b = article).

The code computes the same sum in two steps (`cell_values`):
1. multiply i's loading row by the core matrix (point 5, now with K entries: entry l = Σ_k U^(a)_ik Z^(r)_kl);
2. multiply entry l by j's loading on l, and add over l.

Example with K = 3: article i = (0.6, 0.3, 0.1), journal j = (0.5, 0.2, 0.3), core matrix Z = [[1, 0.2, 0], [0, 1, 0], [0, 0.1, 1]] (row k, column l). The nine products, grouped by k:
- k = 1: 0.6 × 1 × 0.5 = 0.30; 0.6 × 0.2 × 0.2 = 0.024; 0.6 × 0 × 0.3 = 0;
- k = 2: 0.3 × 0 × 0.5 = 0; 0.3 × 1 × 0.2 = 0.06; 0.3 × 0 × 0.3 = 0;
- k = 3: 0.1 × 0 × 0.5 = 0; 0.1 × 0.1 × 0.2 = 0.002; 0.1 × 1 × 0.3 = 0.03.

Reconstructed tie weight: 0.416. Of this, 0.39 comes from the diagonal cells and 0.026 (6 %) from the two community links Z_12 and Z_32. The code's two steps give the same number:
1. (0.6, 0.3, 0.1) × Z = (0.6·1 + 0.3·0 + 0.1·0, 0.6·0.2 + 0.3·1 + 0.1·0.1, 0.6·0 + 0.3·0 + 0.1·1) = (0.6, 0.43, 0.1);
2. 0.6 × 0.5 + 0.43 × 0.2 + 0.1 × 0.3 = 0.30 + 0.086 + 0.03 = 0.416.

**4. Identity matrix I.** This is the core matrix with 1 in both within-dimension cells and 0 in both off-diagonal cells: I = [[1, 0], [0, 1]].
- As a core matrix it means that A combines only with A and B only with B, both with weight 1, with no community link.
- With core matrix I, the formula in point 3 shrinks to x̂_ij = u_A v_A + u_B v_B.
- Real fitted core matrices have other numbers in the within-dimension cells. Using 1 keeps the arithmetic short and changes nothing in the argument.

**5. Multiplying a loading row by a matrix.** This turns a loading row into a new loading row with K entries. The recipe:
- new entry for A = u_A × (cell in row A, column A) + u_B × (cell in row B, column A);
- new entry for B = u_A × (cell in row A, column B) + u_B × (cell in row B, column B).

$$(u_A,\,u_B) \times Z = \big(u_A Z_{AA} + u_B Z_{BA},\;\; u_A Z_{AB} + u_B Z_{BB}\big)$$

Examples:
- (1, 0) × [[1, 0.3], [0, 1]] = (1·1 + 0·0, 1·0.3 + 0·1) = (1, 0.3).
- Any row × I is the same row: (u_A, u_B) × I = (u_A, u_B).
- Doing this for every entity's row at once is written U Z, where U is the facet's factor matrix (its loading rows stacked).

**6. Inverse matrix Z⁻¹.** This is the matrix that undoes multiplication by Z. If a row is multiplied by Z and then by Z⁻¹, the original row comes back.
- For Z = [[1, 0.3], [0, 1]], the inverse is Z⁻¹ = [[1, −0.3], [0, 1]].
- Check: (1, 0) × Z = (1, 0.3), and then (1, 0.3) × Z⁻¹ = (1·1 + 0.3·0, 1·(−0.3) + 0.3·1) = (1, 0).
- Part 3 shows how this matrix is found.

## Part 2. Question 1: moving the community link into the articles' loadings

The setting is the relation child×article, with articles at the row end and children at the column end.
- Articles: a1 = (1, 0) on A, a2 = (0, 1) on B.
- Children: c1 = (1, 0) on A, c2 = (0, 1) on B.
- The core matrix of child×article is Z = [[1, 0.3], [0, 1]]. Besides the within-dimension ties, A-articles tie to B-children with weight 0.3: that is the community link.

There are two descriptions of the same ties:
- **Description 1 (community link):** the loadings as given, with core matrix Z.
- **Description 2 (mixed articles):** a mixing of the articles' loadings with mixing matrix M = Z: each article's loading row multiplied by Z (recipe 5), with core matrix I.
  - a1 becomes (1, 0) × Z = (1, 0.3). It now has loading 0.3 on B, so a1 is a mixed entity.
  - a2 becomes (0, 1) × Z = (0·1 + 1·0, 0·0.3 + 1·1) = (0, 1). It is unchanged.

*Table 2. Reconstructed child×article tie weights under the two descriptions. Description 1 uses the four-product formula
(point 3) with core matrix Z. Description 2 uses the short formula u_A v_A + u_B v_B (core matrix I) with the new
article rows.*

| Tie | Description 1: original article rows, core matrix Z | Description 2: article rows × Z, core matrix I |
|---|---|---|
| a1–c1 | 1·1·1 = 1 | 1·1 + 0.3·0 = 1 |
| a1–c2 | 1·0.3·1 = 0.3 | 1·0 + 0.3·1 = 0.3 |
| a2–c1 | 0 | 0·1 + 1·0 = 0 |
| a2–c2 | 1·1·1 = 1 | 0·0 + 1·1 = 1 |

Both descriptions give the same four numbers. In words:
- In description 1, the A-article reaches the B-child through the off-diagonal cell Z_AB.
- In description 2, the A-article itself carries 0.3 on B, and reaches the B-child through the ordinary within-B cell.

This works for any core matrix and any number of entities. A tie is reconstructed as "row × core matrix, then combined with the other row". The result is the same whether or not the core matrix is first merged into the row.

(In matrix notation: U^(art) Z U^(child)ᵀ = (U^(art) Z) I U^(child)ᵀ. Here ᵀ turns the children's loading rows into columns so they can be combined. You do not need this line to follow the argument.)

The children could carry the community link instead. c2 = (0, 1) becomes (0.3, 1), a B-child with 0.3 on A. Then a1 reaches c2 through the within-A cell: 1 × 1 × 0.3 = 0.3. The other three ties stay as in Table 2. Either facet can carry the link.

## Part 3. Question 2: why the article×journal core matrix would have to be Z⁻¹

An article's loading row is shared by all its relations. So if we adopt description 2, a1 = (1, 0.3) is also a1's row in article×journal.
- Article×journal has articles at the row end and journals at the column end.
- Journals: j1 = (1, 0) on A, j2 = (0, 1) on B.
- In the data, a1 is published in j1 and a2 in j2.
- Before the change, the core matrix of article×journal was I (no community link there).

*Table 3. Reconstructed article×journal tie weights. Column 2: the original article rows, which load on one dimension only,
with core matrix I; this matches the data. Column 3: the mixed article rows of description 2, with core matrix I.
Column 4: the mixed article rows, with core matrix D′ = [[1, −0.3], [0, 1]].*

| Tie | Original articles, core matrix I | Mixed articles, core matrix I | Mixed articles, core matrix D′ |
|---|---|---|---|
| a1–j1 | 1 | 1·1 + 0.3·0 = 1 | 1 |
| a1–j2 | 0 | 1·0 + 0.3·1 = **0.3** | 0 |
| a2–j1 | 0 | 0 | 0 |
| a2–j2 | 1 | 1 | 1 |

In column 3, a1's new loading on B makes it predict a tie of 0.3 with the B-journal j2. The data have no such tie, so description 2 costs loss in article×journal.

Could some other article×journal core matrix D′ remove that tie while the articles keep their new rows? D′ would have to turn each new row back into the old one: a2's row (0, 1) must stay (0, 1), and a1's row (1, 0.3) must become (1, 0). Write D′ = [[d_AA, d_AB], [d_BA, d_BB]] and apply recipe 5:
- a2: (0, 1) × D′ = (d_BA, d_BB) must equal (0, 1), so d_BA = 0 and d_BB = 1.
- a1: (1, 0.3) × D′ = (d_AA + 0.3·d_BA, d_AB + 0.3·d_BB) = (d_AA, d_AB + 0.3) must equal (1, 0), so d_AA = 1 and d_AB = −0.3.

So D′ = [[1, −0.3], [0, 1]], which is exactly Z⁻¹ (point 6). Its cell d_AB = −0.3 is negative: it would subtract the 0.3 that a1's B-loading adds. Our model allows only numbers of 0 or more, in loadings and in core matrices. It can add, never subtract, so no allowed core matrix removes the false tie.

Changing the journals instead fails in the same way: j2 would need the loading row (−0.3, 1).

This is general: undoing a genuine mixing of loadings (any mixing matrix M that does more than rename or stretch the dimensions; Key terms) always needs a negative number. (In mathematical terms: a matrix of non-negative numbers has a non-negative inverse only if it just rescales or reorders the dimensions, that is, if it mixes nothing.)

So within child×article the two descriptions are equal (Table 2). But description 2 predicts false ties in article×journal (Table 3), and likewise in every other relation of the articles. That difference is what lets the data choose between them, and it is what the seesaw measurement looks for.

Orientation note: where the negative cell sits depends on which facet is at the row end. In the code, articles are at the row end of both relations, so the negative number sits in cell d_AB, as here. If the articles were at the column end, it would sit in the other off-diagonal cell, d_BA.

## Part 4. Question 0: is article×article a proper example?

It differs in one important way. Both ends of a tie are articles, so the same loading rows are used at both ends. If the articles' loadings are mixed (every article's row multiplied by the same mixing matrix M), the mixing enters each tie twice: once through the article at the row end and once through the article at the column end.

The setting:
- Four articles: a1 and a3 on A = (1, 0); a2 and a4 on B = (0, 1).
- The article×article core matrix has a symmetric community link, Z = [[1, 0.3], [0.3, 1]]. Co-authorship ties have no direction, so Z_AB = Z_BA.
- A tie of an article with itself is not used (the code leaves the diagonal of article×article out of the loss), so I only look at pairs of different articles.

Reconstructed ties with the community link (four-product formula):
- two A-articles (a1–a3): 1;
- an A-article and a B-article (a1–a2): 0.3;
- two B-articles (a2–a4): 1.

The first version of this example (RL-517) said that a mixing with mixing matrix M = [[1, 0.3], [0, 1]] (every article row multiplied by it) keeps article×article unchanged. Check it: A-articles become (1, 0.3), and B-articles stay (0, 1). With core matrix I:
- a1–a3: 1·1 + 0.3·0.3 = **1.09**, which should be 1;
- a1–a2: 1·0 + 0.3·1 = 0.3;
- a2–a4: 1.

The ties between two A-articles come out wrong, because the 0.3 now sits at both ends of the tie and gets multiplied by itself. So that claim was wrong for article×article.

What does work is a mixing matrix chosen so that, applied at both ends and combined through core matrix I, it reconstructs the same ties as Z. Here it is M = [[0.988, 0.152], [0.152, 0.988]]: A-articles (1, 0) become (0.988, 0.152), and B-articles (0, 1) become (0.152, 0.988). With core matrix I:
- a1–a3: 0.988·0.988 + 0.152·0.152 = 0.977 + 0.023 = 1.000;
- a1–a2: 0.988·0.152 + 0.152·0.988 = 0.150 + 0.150 = 0.300;
- a2–a4: 1.000.

I found 0.988 and 0.152 by solving a² + b² = 1 and 2ab = 0.3. Every article becomes a slightly mixed entity: A-articles carry 0.152 on B, and B-articles carry 0.152 on A.

This has three consequences:
1. **There is a limit within the relation.**
   - With A-articles at (a, b) and B-articles at (b, a), two A-articles tie with weight a² + b², and an A–B pair with 2ab.
   - Since a² + b² − 2ab = (a − b)², which is never negative, no mixing matrix of this form can make two articles of different dimensions more tied to each other than two articles of the same dimension.
   - Example: suppose the data had more co-authorship between A and B than within A or within B, say core matrix [[1, 1.2], [1.2, 1]]. No mixing could reproduce that, so article×article alone would show the community link.
   - The general statement, for any mixing matrix M: the cross cell can be at most the geometric mean of the two within cells, √(Z_AA × Z_BB).
   - In the planted worlds the article×article link cell was ρ × √(Z_AA × Z_BB) with ρ at most 0.6, so every planted link was below this limit.
2. **Only symmetric community links can be imitated**, because both ends use the same rows. That fits co-authorship.
3. **The cost elsewhere is the same as in Part 3.** The mixed article rows are also used in child×article and article×journal. Undoing the mixing there needs the inverse of the mixing matrix, M⁻¹ = [[1.036, −0.159], [−0.159, 1.036]], which has negative cells.

*Table 4. What a mixing of loadings can imitate, by kind of relation.*

| | Relation between two different facets (child×article) | Relation of a facet with itself (article×article) |
|---|---|---|
| Where the mixing enters a tie | at one end | at both ends |
| Community links that mixing can imitate within the relation | any (every core matrix of non-negative numbers) | only symmetric ones, with each cross cell at most the geometric mean of the two within cells |
| Mixing matrix M that imitates a link of 0.3 | M = [[1, 0.3], [0, 1]]: A-articles become (1, 0.3) | M = [[0.988, 0.152], [0.152, 0.988]]: every article gets 0.152 on the other dimension |
| Cost in the facet's other relations | false ties; removing them needs a negative cell in a core matrix | the same |

So article×article is a proper example of the cost in the other relations. It is a poor example of the first step, because there the two descriptions are equal only within the limit in consequence 1.

## Where this is recorded

- RUN_LOG RL-519 and the design doc entry of 2026-12-07 (RL-519): the correction of the RL-517 example.
- GLOSSARY: the correction note in E13 (a community link can be told from mixed loadings within article×article when its
  cross cell exceeds the geometric mean of the within cells); in E15, the orientation note and the paragraph on relations
  of a facet with itself.
