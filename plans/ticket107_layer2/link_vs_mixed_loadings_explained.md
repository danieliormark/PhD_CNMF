# Community link vs mixed loadings: a worked explanation with 2 × 2 examples

*Ticket 107, M1. Written 2026-12-07 (RL-519) for the owner; kept as a separate file at the owner's request
(2026-12-08: "Could you please record this explanation on git in a separate .md file?"). Concepts and arithmetic only,
no fit results. Related glossary entries: E13 (with its 2026-12-07 correction note), E14 (the seesaw reading), E15
(community link vs mixed loadings outside single-relation facets).*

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

## Summary

- **Within a relation between two different facets** (for example child×article), a community link (a non-zero
  off-diagonal cell of the relation's core matrix) and mixed loadings of one facet's entities rebuild exactly the same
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

**3. How one tie is rebuilt.** Take an entity i at the row end with loadings (u_A, u_B), and an entity j at the column end with loadings (v_A, v_B). The rebuilt tie weight is a sum of four products, one per cell of the core matrix:

$$\hat x_{ij} = u_A\,Z_{AA}\,v_A + u_A\,Z_{AB}\,v_B + u_B\,Z_{BA}\,v_A + u_B\,Z_{BB}\,v_B$$

Here x̂_ij is the rebuilt (reconstructed) tie weight between i and j in relation r. u_A and u_B are i's loadings, v_A and v_B are j's loadings, and the Z's are the four cells of relation r's core matrix. I leave out the relation's overall scale s_r. It multiplies every tie of the relation by the same number, so it changes nothing below.

Example: article a1 = (1, 0), child c2 = (0, 1), and the core matrix Z from Table 1. Only the second product is non-zero: 1 × 0.3 × 1 = 0.3. So a1 (an A-article) and c2 (a B-child) get a tie weight of 0.3 only because of the community link Z_AB.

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
- **Description 2 (mixed articles):** each article's loading row multiplied by Z (recipe 5), with core matrix I.
  - a1 becomes (1, 0) × Z = (1, 0.3). It now has loading 0.3 on B, so a1 is a mixed entity.
  - a2 becomes (0, 1) × Z = (0·1 + 1·0, 0·0.3 + 1·1) = (0, 1). It is unchanged.

*Table 2. Rebuilt child×article tie weights under the two descriptions. Description 1 uses the four-product formula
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

This works for any core matrix and any number of entities. A tie is rebuilt as "row × core matrix, then combined with the other row". The result is the same whether or not the core matrix is first merged into the row.

(In matrix notation: U^(art) Z U^(child)ᵀ = (U^(art) Z) I U^(child)ᵀ. Here ᵀ turns the children's loading rows into columns so they can be combined. You do not need this line to follow the argument.)

The children could carry the community link instead. c2 = (0, 1) becomes (0.3, 1), a B-child with 0.3 on A. Then a1 reaches c2 through the within-A cell: 1 × 1 × 0.3 = 0.3. The other three ties stay as in Table 2. Either facet can carry the link.

## Part 3. Question 2: why the article×journal core matrix would have to be Z⁻¹

An article's loading row is shared by all its relations. So if we adopt description 2, a1 = (1, 0.3) is also a1's row in article×journal.
- Article×journal has articles at the row end and journals at the column end.
- Journals: j1 = (1, 0) on A, j2 = (0, 1) on B.
- In the data, a1 is published in j1 and a2 in j2.
- Before the change, the core matrix of article×journal was I (no community link there).

*Table 3. Rebuilt article×journal tie weights. Column 2: the original article rows, which load on one dimension only,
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

This is general: undoing a genuine mixing of loadings always needs a negative number. (In mathematical terms: a matrix of non-negative numbers has a non-negative inverse only if it just rescales or reorders the dimensions, that is, if it mixes nothing.)

So within child×article the two descriptions are equal (Table 2). But description 2 predicts false ties in article×journal (Table 3), and likewise in every other relation of the articles. That difference is what lets the data choose between them, and it is what the seesaw reading looks for.

Orientation note: where the negative cell sits depends on which facet is at the row end. In the code, articles are at the row end of both relations, so the negative number sits in cell d_AB, as here. If the articles were at the column end, it would sit in the other off-diagonal cell, d_BA.

## Part 4. Question 0: is article×article a proper example?

It differs in one important way. Both ends of a tie are articles, so the same loading rows are used at both ends. If every article's row is changed, the change enters each tie twice.

The setting:
- Four articles: a1 and a3 on A = (1, 0); a2 and a4 on B = (0, 1).
- The article×article core matrix has a symmetric community link, Z = [[1, 0.3], [0.3, 1]]. Co-authorship ties have no direction, so Z_AB = Z_BA.
- A tie of an article with itself is not used (the code leaves the diagonal of article×article out of the loss), so I only look at pairs of different articles.

Rebuilt ties with the community link (four-product formula):
- two A-articles (a1–a3): 1;
- an A-article and a B-article (a1–a2): 0.3;
- two B-articles (a2–a4): 1.

The first version of this example (RL-517) said that multiplying every article row by Z = [[1, 0.3], [0, 1]] keeps article×article unchanged. Check it: A-articles become (1, 0.3), and B-articles stay (0, 1). With core matrix I:
- a1–a3: 1·1 + 0.3·0.3 = **1.09**, which should be 1;
- a1–a2: 1·0 + 0.3·1 = 0.3;
- a2–a4: 1.

The ties between two A-articles come out wrong, because the 0.3 now sits at both ends of the tie and gets multiplied by itself. So that claim was wrong for article×article.

What does work is a mixing chosen so that, applied at both ends, it gives Z. Here A-articles become (0.988, 0.152) and B-articles become (0.152, 0.988). With core matrix I:
- a1–a3: 0.988·0.988 + 0.152·0.152 = 0.977 + 0.023 = 1.000;
- a1–a2: 0.988·0.152 + 0.152·0.988 = 0.150 + 0.150 = 0.300;
- a2–a4: 1.000.

I found 0.988 and 0.152 by solving a² + b² = 1 and 2ab = 0.3. Every article becomes slightly mixed: A-articles towards B, and B-articles towards A.

This has three consequences:
1. **There is a limit within the relation.**
   - With A-articles at (a, b) and B-articles at (b, a), two A-articles tie with weight a² + b², and an A–B pair with 2ab.
   - Since a² + b² − 2ab = (a − b)², which is never negative, mixing can never make two articles of different dimensions more tied to each other than two articles of the same dimension.
   - Example: suppose the data had more co-authorship between A and B than within A or within B, say core matrix [[1, 1.2], [1.2, 1]]. No mixing could reproduce that, so article×article alone would show the community link.
   - The general statement, for any mixing: the cross cell can be at most the geometric mean of the two within cells, √(Z_AA × Z_BB).
   - In the planted worlds the article×article link cell was ρ × √(Z_AA × Z_BB) with ρ at most 0.6, so every planted link was below this limit.
2. **Only symmetric community links can be imitated**, because both ends use the same rows. That fits co-authorship.
3. **The cost elsewhere is the same as in Part 3.** The mixed article rows are also used in child×article and article×journal. Undoing the mixing there needs negative numbers, here the matrix [[1.036, −0.159], [−0.159, 1.036]].

*Table 4. What a mixing of loadings can imitate, by kind of relation.*

| | Relation between two different facets (child×article) | Relation of a facet with itself (article×article) |
|---|---|---|
| Where the mixing enters a tie | at one end | at both ends |
| Community links that mixing can imitate within the relation | any (every core matrix of non-negative numbers) | only symmetric ones, with each cross cell at most the geometric mean of the two within cells |
| Mixing that imitates a link of 0.3 | A-articles become (1, 0.3) | every article gets 0.152 on the other dimension |
| Cost in the facet's other relations | false ties; removing them needs a negative cell in a core matrix | the same |

So article×article is a proper example of the cost in the other relations. It is a poor example of the first step, because there the two descriptions are equal only within the limit in consequence 1.

## Where this is recorded

- RUN_LOG RL-519 and the design doc entry of 2026-12-07 (RL-519): the correction of the RL-517 example.
- GLOSSARY: the correction note in E13 (a community link can be told from mixed loadings within article×article when its
  cross cell exceeds the geometric mean of the within cells); in E15, the orientation note and the paragraph on relations
  of a facet with itself.
