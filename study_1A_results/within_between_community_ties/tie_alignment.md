# How well the model reproduces the community-pair tables (reconstruction check)

Study 1A, Psychology data set (2,136 articles), K = 4 communities (c0–c3), approach 1, reported fit: seed 97.
Draft for discussion (RUN_LOG RL-724 to RL-740). Scripts: `fullscale_pipeline/m1/fit/reconstruction_check_rl726.py` (tables, misfit, ranges over fits), `fullscale_pipeline/m1/fit/reconstruction_checks_rl728.py` (explanation checks, Part 5.2–5.4) and `fullscale_pipeline/m1/fit/reconstruction_degree_rl739.py` (authors by number of articles, Part 5.5).

This block follows [the within-community shares and tie alignment](within_community_shares.md). Symbols defined there (X_r, x_ij, p_ik, q_jl, M_r[k, l], table total) keep their meaning.

## Part 1. Concepts

**Notation.**

| Symbol | Meaning |
|---|---|
| U_f, U_g | fitted loading matrices of facets f and g (rows: entities; columns: communities) |
| Z_r | fitted core matrix of relational matrix X_r (4 × 4) |
| w_r | relation weight of X_r in the total loss |
| X̂_r | reconstructed relational matrix: the model's fitted value for every fitted cell of X_r |
| x̂_ij | one cell of X̂_r |
| M̂_r[k, l] | one cell of the reconstructed contingency table |
| D_r[k, l] | absolute misfit of a community-pair cell, in percentage points of the table total |
| relative misfit_r[k, l] | D_r[k, l] as a percentage of the observed cell |
| Δ_r | total misfit of X_r |

### 1.1 The question

- **Research level.** The within-community block described how the observed ties of each relation are spread over pairs of communities. This block asks whether the fitted model reproduces that spread: where does the model attribute more or less tie value to a pair of communities than the observed ties do?
- **Model level.** For each relational matrix, the observed contingency table is compared with the same table computed from the model's fitted values.

### 1.2 The reconstructed relational matrix

The model reconstructs each relational matrix from the two facets' loading matrices and the matrix's core matrix:

$$\hat X_r = U_f\, Z_r\, U_g^{\top}$$

- X̂_r has the same rows (entities of facet f) and columns (entities of facet g) as X_r.
- Each cell x̂_ij is the model's fitted tie value for entities i and j. X_r is zero wherever there is no tie; X̂_r has a fitted value in every cell.
- The cells compared are those the model was fitted to: every column, for every row observed in the matrix. The final refit held out no ties. In four matrices every row with a tie is observed; in article×journal, the 4 articles whose journal has no other article in the data set are left out (2,132 of 2,136 articles).

### 1.3 The reconstructed contingency table

The reconstructed contingency table is **not** the reconstructed relational matrix. It is a 4 × 4 summary of it, built exactly as the observed table is built from X_r:

$$\hat M_r[k,l] = \sum_{\text{fitted cells }(i,j)} \hat x_{ij}\, p_{ik}\, q_{jl}$$

Each fitted cell value is divided among the 16 community pairs in proportion to the two entities' weighted membership shares, and the parts are added up.
- The **observed table** shows how the observed ties spread their tie value over community pairs.
- The **reconstructed table** shows how the model expects the relation's tie value to spread over community pairs.

Both use the same memberships; they differ only in the tie values (observed x_ij versus fitted x̂_ij).

### 1.4 What the model reproduces: tie value per community pair, not single ties

A model with four communities cannot reproduce single ties of a sparse matrix. It gives every pair of entities a fitted value that depends on their loadings. Pairs of entities whose loadings are alike get alike fitted values, close to the average tie value of all such pairs, most of which have no tie.

*Illustration (round numbers, not data):* if about 3,000 authors and 700 articles load mainly on c3, there are about 2.1 million author–article pairs among them and about 3,000 authorship ties. The model spreads the tie value of this block of pairs over all 2.1 million pairs, so the 3,000 real ties receive only about 0.14 % of it.

So the reconstructed contingency table consists almost entirely of fitted value on cells without a tie (Table 8). The comparison in this block therefore tests whether the model reproduces **tie value per community pair**. How well the model ranks single ties was measured during model selection, on held-out ties (RL-484: above the degree-only reference and chance for ties within communities, below the degree-only reference for ties between entities placed clearly in different communities).

### 1.5 Core matrices

In the reported fit we do not observe any above-floor off-diagonal values in the core matrices Z_r: all off-diagonal cells are at the positivity floor of 10⁻⁷. In X̂_r, tie value between different communities therefore comes only from entities whose loadings are spread over more than one community. Why the off-diagonal values stay at the floor is discussed in the appendix.

### 1.6 Misfit of a community-pair cell: relative and absolute

Each table is first divided by its own total. The observed table total is the matrix's total observed tie value; the reconstructed table total is the model's total fitted tie value. The two totals differ by at most 0.4 % in all five matrices.

**Relative misfit (main measure):**

$$\text{relative misfit}_r[k,l] = \frac{\text{observed share} - \text{reconstructed share}}{\text{observed share}} \times 100\ \%$$

**Absolute misfit (reported in parallel):**

$$D_r[k,l] = \text{observed share} - \text{reconstructed share}\quad\text{(percentage points of the table total)}$$

- **Shares** are percentages of each table's own total.
- **Sign:** positive means the model attributes less tie value to the pair (community k in the shares of facet f's entities, community l in the shares of facet g's entities) than the observed ties do; negative means more.
- **What is shared out:** tie value, i.e. the weighted, scaled values the model was fitted to, not counts of ties. The scaling cancels in shares; the matrix builder's weighting does not (for example, authorship ties to articles with many authors carry less value).
- **Example 1** (author×article; authors' c0 share, articles' c3 share): observed 6.00 %, reconstructed 4.14 %. Relative misfit (6.00 − 4.14) / 6.00 = **+31 %**; absolute misfit +1.86 percentage points.
- **Example 2** (authors' c3 share, articles' c0 share): observed 1.05 %, reconstructed 2.77 %. Relative misfit **−164 %**: the model attributes 2.64 times the observed share. Absolute misfit −1.72 percentage points.
- **Asymmetry of the relative misfit:** it cannot exceed +100 % (the model never attributes less than zero) and has no lower limit. Small observed cells can give large negative relative misfits even when the absolute misfit is small; this is why both are shown.
- The misfit concerns cells of the **contingency table** (pairs of communities), not cells of the relational matrix (pairs of entities).

### 1.7 Total misfit Δ_r

**Definition.** Write s_r[k, l] for the observed share of cell (k, l) and ŝ_r[k, l] for the reconstructed share, both in % of their own table's total, so that D_r[k, l] = s_r[k, l] − ŝ_r[k, l]. The total misfit is the sum of the positive absolute misfits over the 16 cells:

$$\Delta_r = \sum_{(k,l):\ D_r[k,l] > 0} D_r[k,l]$$

**Meaning.** Δ_r is the share of the table total on which the reconstructed table does not agree with the observed table, cell by cell. Equivalently, it is the smallest share of the table total that would have to be moved between cells of the reconstructed table to make it equal to the observed table. Unit: % of the table total.

**Why only the positive cells are summed.** Three facts, each following from the one before.

1. *The positive and negative misfits balance.* Each table is divided by its own total, so each sums to 100 %. Therefore the 16 misfits sum to zero, and the positive ones sum to the size of the negative ones:

$$\sum_{k,l} D_r[k,l] = \sum_{k,l} s_r[k,l] - \sum_{k,l} \hat s_r[k,l] = 100 - 100 = 0 \quad\Rightarrow\quad \sum_{D_r > 0} D_r[k,l] = \sum_{D_r < 0} \bigl|D_r[k,l]\bigr|$$

   In words: the cells where the model attributes less than the observed share (positive D) are short by exactly as much as the cells where it attributes more (negative D) are over.

2. *The sum of all absolute misfits is twice Δ_r.* It adds the positive cells and the sizes of the negative cells, and by fact 1 these two sums are equal:

$$\sum_{k,l} \bigl|D_r[k,l]\bigr| = \sum_{D_r > 0} D_r[k,l] + \sum_{D_r < 0} \bigl|D_r[k,l]\bigr| = 2\,\Delta_r$$

   The full sum therefore counts every disagreement twice: once in the cell that is short and once in the cell that is over. Δ_r counts it once.

3. *Δ_r is the part of the two tables that does not overlap.* In each cell, the two tables agree on the smaller of the two shares, min(s, ŝ). If D > 0 (the observed share is larger), that minimum is ŝ = s − D; if D ≤ 0, it is s. Summing over the 16 cells:

$$\sum_{k,l} \min\bigl(s_r[k,l],\, \hat s_r[k,l]\bigr) = \sum_{k,l} s_r[k,l] - \sum_{D_r > 0} D_r[k,l] = 100 - \Delta_r$$

   So the two tables overlap on 100 − Δ_r % of the table total and disagree on Δ_r %. This is the first sentence under *Meaning*. The second sentence follows from fact 1. Every cell that is short must receive its D, so at least Δ_r must be moved. Moving each over-attributed cell's surplus into the short cells is enough, because the surpluses add up to exactly the shortfalls.

**Worked example** (K = 2, invented round numbers; rows: the row facet's c0 and c1 shares; columns: the column facet's c0 and c1 shares; entries in % of each table's total):

$$\text{observed } s = \begin{pmatrix} 40 & 10 \\ 15 & 35 \end{pmatrix}, \qquad \text{reconstructed } \hat s = \begin{pmatrix} 34 & 14 \\ 12 & 40 \end{pmatrix}, \qquad D = s - \hat s = \begin{pmatrix} +6 & -4 \\ +3 & -5 \end{pmatrix}$$

- Both tables sum to 100, and the misfits sum to 6 − 4 + 3 − 5 = 0 (fact 1).
- Δ_r = 6 + 3 = 9 %. The negative cells add up to 4 + 5 = 9 as well.
- The sum of all absolute misfits is 6 + 4 + 3 + 5 = 18 = 2 × 9 (fact 2).
- Overlap: min(40, 34) + min(10, 14) + min(15, 12) + min(35, 40) = 34 + 10 + 12 + 35 = 91 = 100 − 9 (fact 3).
- Moving 9 % is enough: move 4 from cell (c0, c1) to (c0, c0), and 5 from (c1, c1), splitting it 2 to (c0, c0) and 3 to (c1, c0). The reconstructed table then equals the observed one. Less than 9 cannot be enough, because the two short cells need 6 + 3 = 9.
- The simplest case shows the double counting. Take a table of two cells: observed 60 / 40, reconstructed 50 / 50. Then D = +10 / −10, Δ_r = 10 and the sum of absolute misfits is 20. Only 10 % of the table total is in the wrong cell, but the full sum counts it twice.

**Properties.**
- Δ_r = 0 exactly when the two tables are identical. Δ_r could reach 100 % only if no cell had a positive share in both tables. Here every cell has a positive share in both tables (in the reported fit the smallest share in any of the ten tables is 0.58 %), so Δ_r is far below that bound.
- Fact 1 needs both tables to sum to 100 %, which is why each is divided by its own total. The difference between the two totals (at most 0.4 %, Part 1.6) is therefore not part of Δ_r.
- The D_r[k, l] are percentage-point differences between shares of the same total, so their sum is again a share of that total. Δ_r in % of the table total and Δ_r in percentage points are the same number.
- Checked on the saved tables. In every matrix, in the reported fit and in the 94 other dominant-mode fits, facts 1–3 hold to rounding (largest deviation about 10⁻¹⁴ percentage points).
- In probability theory this quantity is known as the total variation distance between the two tables, each divided by its own total. The source is to be verified before the methods section.

### 1.8 Range over fits

As in the within-community block: the 2.5–97.5 % range over the 94 other fits of the dominant solution, with communities matched to the reported fit's. It shows how much a result depends on which fit is reported; it is not a sampling interval. A range that excludes 0 means the misfit has the same sign in nearly all fits. The reported fit can lie just outside the range (example: author×article, authors' c0 × articles' c1, +3 % against [+3, +20]).

## Part 2. Computation

Running example: author×article, cell (authors' c0 share, articles' c3 share).

**Step 1. Observed contingency table.**
- Input: the within-community block, step 2.
- Output: M_r. Example: 6.00 % of the table total.

**Step 2. Reconstructed relational matrix.**
- Input: U_f, U_g and Z_r of the reported fit.
- Operation: X̂_r = U_f Z_r U_gᵀ on the fitted cells (Part 1.2).
- Output: a fitted value for every fitted cell.

**Step 3. Reconstructed contingency table.**
- Input: X̂_r and the same weighted memberships as in step 1.
- Operation: divide each fitted value among the community pairs and add up (Part 1.3).
- Output: M̂_r. Example: 4.14 % of the table total.

**Step 4. Misfit cells.**
- Input: both tables, each divided by its own total.
- Operation: absolute misfit D = observed share − reconstructed share; relative misfit = D ÷ observed share.
- Output: 16 absolute and 16 relative misfits per matrix. Example: D = +1.86 percentage points; relative misfit = 1.86 / 6.00 = +31 %.

**Step 5. Total misfit.**
- Input: the 16 absolute misfits.
- Operation: sum of the positive ones.
- Output: Δ_r. Example: in author×article the 9 positive cells sum to 4.62 % and the 7 negative cells to −4.62 (fact 1). The 16 absolute misfits sum to 9.24 = 2 × 4.62 (fact 2), and the two tables overlap on 95.38 % of the table total (fact 3).

**Step 6. Range over fits.**
- Operation: repeat steps 1–5 in each of the 94 other fits.
- Output: ranges; for Δ_r also the minimum, mean, maximum and distribution. Example: relative misfit +31 % [+25, +31]; Δ_r 4.62 % [4.10, 5.61].

## Part 3. Results

**Table 1. Summary of misfit per relational matrix.** Each row describes one relational matrix through its 4 × 4 contingency table (16 community-pair cells). Before the comparison, the observed table is divided by its own total (the matrix's total observed tie value) and the reconstructed table by its own total (the model's total fitted tie value), so that each sums to 100 %.
- *Total misfit Δ_r*: one value per matrix — the sum of the positive absolute misfits over the 16 cells. Unit: % of the matrix's contingency-table total. It is the share of that total on which the reconstructed table does not agree with the observed table, cell by cell (Part 1.7).
- *Largest absolute misfit*: one cell — the single cell of the matrix's 4 × 4 table with the largest absolute misfit |D_r[k, l]| (not a total). Unit: percentage points of the matrix's table total. The cell is named as (row facet's community share × column facet's community share).
- *Median relative misfit*: one value per matrix — the median, over the 16 cells of the matrix's table, of the relative misfit without its sign. Unit: % of the observed cell.
- *Largest relative misfit*: one cell — the single cell of the matrix's table with the largest relative misfit without its sign (sign shown), with that cell's absolute misfit D in brackets. Unit: % of the observed cell.
- *Ranges* [2.5–97.5 % over the 94 other fits]: for Δ_r and the median, the quantity is recomputed in each fit; for the two "largest" columns, the range is that of the same cell (the one named) across fits, not of whichever cell is largest in each fit.

| Matrix | Total misfit Δ_r | Largest absolute misfit | Median relative misfit | Largest relative misfit |
|---|---|---|---|---|
| parent×child | 2.40 [2.36, 2.47] | parents' c0 × children's c0: +1.05 [+0.97, +1.09] | 5.7 [5.0, 6.3] | parents' c0 × children's c1: −12 [−14, −10] (D −0.44) |
| child×article | 1.04 [0.95, 1.13] | articles' c0 × children's c1: +0.36 [+0.27, +0.40] | 1.5 [1.5, 2.3] | articles' c0 × children's c1: +8 [+7, +9] (D +0.36) |
| author×article | 4.62 [4.10, 5.61] | authors' c0 × articles' c3: +1.86 [+1.34, +1.95] | 19.6 [12.8, 25.6] | authors' c3 × articles' c0: −164 [−226, −140] (D −1.72) |
| author×organisation | 2.50 [2.15, 2.88] | authors' c3 × organisations' c3: +1.20 [+1.03, +1.54] | 8.7 [4.2, 9.0] | authors' c0 × organisations' c3: −51 [−60, −33] (D −1.10) |
| article×journal | 1.58 [0.81, 2.18] | articles' c2 × journals' c2: −0.59 [−0.99, −0.04] | 2.8 [1.1, 4.8] | articles' c1 × journals' c0: −13 [−13, −3] (D −0.36) |

**Cells of Tables 2–6:** *observed / reconstructed / **relative misfit** [range over fits] / absolute misfit D*. Observed and reconstructed: the cell's share of its own table total, in %. Relative misfit: % of the observed cell, with its 2.5–97.5 % range over the 94 other fits. D: percentage points of the table total (computed before rounding, so it can differ by 0.01 from the difference of the rounded shares). Rows: communities in the membership shares of the row facet's entities; columns: those of the column facet's entities. The diagonal holds the within-community cells.

**Table 2. parent×child.**

| parents \ children | children c0 | children c1 | children c2 | children c3 |
|---|---|---|---|---|
| parents c0 | 17.38 / 16.33 / **+6 %** [+6, +6] / +1.05 | 3.53 / 3.96 / **−12 %** [−14, −10] / −0.44 | 3.95 / 4.23 / **−7 %** [−8, −6] / −0.28 | 2.90 / 3.21 / **−11 %** [−13, −9] / −0.32 |
| parents c1 | 5.00 / 5.02 / **0 %** [−2, 0] / −0.02 | 13.41 / 12.95 / **+3 %** [+3, +4] / +0.46 | 4.57 / 4.86 / **−6 %** [−8, −5] / −0.29 | 2.37 / 2.53 / **−7 %** [−9, −7] / −0.16 |
| parents c2 | 4.40 / 4.50 / **−2 %** [−3, −2] / −0.10 | 3.76 / 4.14 / **−10 %** [−12, −8] / −0.38 | 13.36 / 12.80 / **+4 %** [+4, +5] / +0.57 | 1.73 / 1.83 / **−5 %** [−8, −5] / −0.09 |
| parents c3 | 5.14 / 4.99 / **+3 %** [+2, +4] / +0.16 | 2.96 / 3.10 / **−5 %** [−5, −3] / −0.14 | 2.52 / 2.70 / **−7 %** [−9, −6] / −0.18 | 13.02 / 12.85 / **+1 %** [0, +2] / +0.17 |

**Table 3. child×article.**

| articles \ children | children c0 | children c1 | children c2 | children c3 |
|---|---|---|---|---|
| articles c0 | 15.46 / 15.73 / **−2 %** [−2, −1] / −0.27 | 4.48 / 4.12 / **+8 %** [+7, +9] / +0.36 | 4.17 / 4.10 / **+2 %** [+1, +4] / +0.07 | 3.63 / 3.38 / **+7 %** [+6, +10] / +0.25 |
| articles c1 | 5.01 / 5.12 / **−2 %** [−4, −1] / −0.11 | 12.23 / 12.09 / **+1 %** [0, +2] / +0.13 | 4.38 / 4.44 / **−1 %** [−3, −1] / −0.06 | 2.41 / 2.39 / **+1 %** [−1, +2] / +0.02 |
| articles c2 | 4.29 / 4.47 / **−4 %** [−6, −2] / −0.18 | 4.12 / 4.06 / **+1 %** [−2, +4] / +0.06 | 12.70 / 12.59 / **+1 %** [0, +1] / +0.11 | 1.73 / 1.80 / **−4 %** [−6, −2] / −0.07 |
| articles c3 | 5.52 / 5.72 / **−4 %** [−4, −2] / −0.20 | 3.29 / 3.28 / **0 %** [−1, +2] / +0.01 | 2.83 / 2.80 / **+1 %** [−1, +3] / +0.03 | 13.76 / 13.92 / **−1 %** [−2, −1] / −0.16 |

**Table 4. author×article.**

| authors \ articles | articles c0 | articles c1 | articles c2 | articles c3 |
|---|---|---|---|---|
| authors c0 | 16.70 / 16.09 / **+4 %** [+1, +6] / +0.61 | 2.69 / 2.62 / **+3 %** [+3, +20] / +0.07 | 2.49 / 1.85 / **+25 %** [+18, +36] / +0.63 | 6.00 / 4.14 / **+31 %** [+25, +31] / +1.86 |
| authors c1 | 1.20 / 2.07 / **−73 %** [−100, −51] / −0.87 | 17.74 / 16.85 / **+5 %** [+3, +7] / +0.89 | 1.50 / 1.47 / **+2 %** [−16, +14] / +0.02 | 2.05 / 1.98 / **+3 %** [−2, +12] / +0.07 |
| authors c2 | 0.58 / 1.30 / **−125 %** [−156, −72] / −0.72 | 0.90 / 1.32 / **−46 %** [−60, −15] / −0.41 | 16.17 / 16.50 / **−2 %** [−6, +1] / −0.33 | 1.14 / 1.47 / **−29 %** [−42, −9] / −0.33 |
| authors c3 | 1.05 / 2.77 / **−164 %** [−226, −140] / −1.72 | 1.43 / 1.67 / **−17 %** [−39, −9] / −0.24 | 1.76 / 1.36 / **+23 %** [+9, +26] / +0.40 | 26.61 / 26.54 / **0 %** [−1, +2] / +0.07 |

**Table 5. author×organisation.**

| authors \ organisations | organisations c0 | organisations c1 | organisations c2 | organisations c3 |
|---|---|---|---|---|
| authors c0 | 22.88 / 22.91 / **0 %** [−1, +3] / −0.03 | 1.98 / 2.31 / **−17 %** [−27, −9] / −0.33 | 1.63 / 2.02 / **−24 %** [−26, −6] / −0.39 | 2.18 / 3.28 / **−51 %** [−60, −33] / −1.10 |
| authors c1 | 2.13 / 2.31 / **−9 %** [−17, −2] / −0.18 | 17.12 / 16.76 / **+2 %** [+1, +4] / +0.35 | 1.39 / 1.57 / **−13 %** [−26, −6] / −0.18 | 1.93 / 2.07 / **−7 %** [−25, −8] / −0.14 |
| authors c2 | 2.20 / 1.98 / **+10 %** [−6, +10] / +0.22 | 1.51 / 1.51 / **0 %** [−9, +9] / 0.00 | 12.50 / 12.32 / **+1 %** [−1, +2] / +0.18 | 1.62 / 1.43 / **+12 %** [+2, +17] / +0.19 |
| authors c3 | 3.62 / 3.31 / **+9 %** [0, +12] / +0.32 | 2.16 / 2.14 / **+1 %** [+1, +11] / +0.02 | 1.35 / 1.49 / **−10 %** [−8, +4] / −0.14 | 23.79 / 22.59 / **+5 %** [+4, +7] / +1.20 |

**Table 6. article×journal.**

| articles \ journals | journals c0 | journals c1 | journals c2 | journals c3 |
|---|---|---|---|---|
| articles c0 | 8.52 / 8.13 / **+5 %** [+1, +6] / +0.39 | 3.15 / 2.95 / **+6 %** [−1, +13] / +0.20 | 3.49 / 3.37 / **+3 %** [0, +10] / +0.12 | 4.43 / 4.30 / **+3 %** [−3, +5] / +0.13 |
| articles c1 | 2.69 / 3.05 / **−13 %** [−13, −3] / −0.36 | 10.20 / 10.40 / **−2 %** [−7, +1] / −0.20 | 4.20 / 4.31 / **−3 %** [−5, +4] / −0.11 | 5.02 / 5.18 / **−3 %** [−4, +2] / −0.16 |
| articles c2 | 3.12 / 3.17 / **−1 %** [−8, +1] / −0.04 | 3.94 / 3.85 / **+2 %** [−2, +8] / +0.09 | 12.03 / 12.62 / **−5 %** [−8, 0] / −0.59 | 4.17 / 4.16 / **0 %** [−3, +4] / +0.02 |
| articles c3 | 5.74 / 5.79 / **−1 %** [−2, +2] / −0.05 | 6.80 / 6.64 / **+2 %** [0, +7] / +0.16 | 6.40 / 5.94 / **+7 %** [+2, +9] / +0.47 | 16.08 / 16.16 / **0 %** [−2, +1] / −0.08 |

**Table 7. Total misfit Δ_r over fits**, in % of the table total.
- *Reported fit*: seed 97.
- *Other fits*: minimum / mean / maximum over the 94 other dominant-mode fits, and their 2.5–97.5 % range.
- *Minor solution*: range over its 5 fits.

| Matrix | Reported fit | Other fits: min / mean / max | Other fits: 2.5–97.5 % | Minor solution |
|---|---|---|---|---|
| parent×child | 2.40 | 2.34 / 2.42 / 2.48 | 2.36–2.47 | 2.54–2.61 |
| child×article | 1.04 | 0.92 / 1.05 / 1.16 | 0.95–1.13 | 0.97–1.06 |
| author×article | 4.62 | 3.83 / 4.83 / 6.11 | 4.10–5.61 | 4.50–5.06 |
| author×organisation | 2.50 | 1.88 / 2.53 / 3.05 | 2.15–2.88 | 2.13–3.01 |
| article×journal | 1.58 | 0.68 / 1.48 / 2.27 | 0.81–2.18 | 0.83–1.16 |

**Figure 1.** [Distribution of the total misfit over fits](fig1_total_misfit_over_fits.png): one histogram per matrix of Δ_r over the 94 other dominant-mode fits (grey), the reported fit (orange line) and the five minor-mode fits (blue dotted lines). The reported fit lies near the centre of every distribution; the spread is narrow for parent×child and child×article and wide for author×article and article×journal; in parent×child all five minor-mode fits lie above the dominant fits' maximum.

**Table 8. Share of the fitted total on cells with an observed tie** (Part 1.4).
- *Fitted value on tie cells*: Σ of x̂_ij over cells with a tie ÷ Σ of x̂_ij over all fitted cells, in %; [range over the 94 other fits].

| Matrix | Fitted value on tie cells |
|---|---|
| parent×child | 0.7 % [0.68, 0.75] |
| child×article | 5.5 % [5.45, 5.65] |
| author×article | 0.2 % [0.18, 0.19] |
| author×organisation | 0.4 % [0.43, 0.47] |
| article×journal | 3.2 % [3.07, 3.39] |

## Part 4. Interpretation

1. **The model reproduces the tie value per community pair closely.** In each relational matrix, the reconstructed and the observed contingency tables disagree on 1.0–4.6 % of the table total (total misfit, Table 1). The median relative misfit of a community-pair cell is 1.5–8.7 % in four matrices and 19.6 % in author×article.

2. **child×article fits best** (Δ_r 1.04 %; no cell misfits by more than 8 % of its observed value).

3. **parent×child: slightly too little tie value within communities.** The within-community cells are reproduced 1–6 % too low and the off-diagonal cells up to 12 % too high; the pattern is the same in every fit.

4. **author×article has the largest misfit, concentrated where articles' c0 share meets authors' other shares, and where authors' c0 share meets articles' c2 and c3 shares.**
   - The model attributes 1.7, 2.3 and 2.6 times the observed share to articles' c0 share paired with authors' c1, c2 and c3 shares (−73 %, −125 %, −164 %).
   - It attributes too little to authors' c0 share paired with articles' c2 and c3 shares (+25 %, +31 %).
   - At the research level: in the observed ties, authorship attributed to articles' c0 share comes almost only from authors' c0 share, while authors' c0 share also connects to articles' c2 and c3 shares. The model blurs both patterns. Part 5 examines why.
   - These cells are small in percentage points (0.4–1.9), so the relative misfits are large while Δ_r stays moderate (4.6 %).
   - The over-attribution to authors' c3 share × articles' c0 share comes almost entirely from authors with one article in the data set; the under-attribution to authors' c0 share × articles' c3 share comes from authors with one and with several articles alike (Part 5.5).

5. **author×organisation:** the model attributes 1.5 times the observed share to authors' c0 share paired with organisations' c3 share (−51 % [−60, −33]), and too much to authors' c0 share with organisations' c1 and c2 shares (−17 %, −24 %).

6. **article×journal:** relative misfits are small and most of their ranges include 0; Δ_r depends on the fit (0.68–2.27 %).

## Part 5. Why the author×article misfit arises

### 5.1 A loading is not selective

With diagonal core matrices, the fitted tie value between author i and article j is a sum over communities that both load on:

$$\hat x_{ij} = \sum_k u_{ik}\, z_k\, v_{jk}$$

(u_ik: the author's loading on community k; v_jk: the article's; z_k: the k-th diagonal cell of the core matrix). If an article loads on c3, the model expects ties between it and **every author who loads on c3**, whichever relation supports the article's c3 loading. Each article has one membership used in all matrices, so a c3 loading supported by its content (child×article) also produces expected authorship ties.

**Table 9. Worked example: entities (K = 2, communities A and B).** Loadings on (A, B).

| Entity | Loadings (A, B) | Note |
|---|---|---|
| author a1 | (1, 0) | |
| author a2 | (0, 1) | |
| article j1 | (0.5, 0.5) | its B share comes from its content (another matrix) |
| article j2 | (0, 1) | |

Observed ties, each of value 1: a1 wrote j1, a2 wrote j2. The two diagonal core values fitted by KL loss are z_A = 2 and z_B = 2/3.

**Table 10. Worked example: fitted values.**

| Pair | Fitted value | Through community |
|---|---|---|
| a1–j1 | 1 × 2 × 0.5 = 1 | A |
| a1–j2 | 0 | none shared |
| a2–j1 | 1 × (2/3) × 0.5 = 1/3 | B (a2 did not write j1) |
| a2–j2 | 1 × (2/3) × 1 = 2/3 | B |

**Table 11. Worked example: contingency tables** (each totals 2).

| Community pair | Observed | Reconstructed |
|---|---|---|
| (authors' A, articles' A) | 0.5 | 0.5 |
| (authors' A, articles' B) | 0.5 | 0.5 |
| (authors' B, articles' A) | 0 | 0.167 (from a2–j1: 1/3 × 1 × 0.5) |
| (authors' B, articles' B) | 1 | 0.833 |

Because j1 loads on B, the model expects a2 to write j1, which puts tie value into (authors' B, articles' A), where the observed ties put none. Only an off-diagonal core value (authors' A with articles' B) could express "authors holding A write articles holding B" without this side effect.

### 5.2 Through which core component the misfit cells are reconstructed

**Table 12. Reconstructed author×article cells by core component**, % of the reconstructed cell coming through each diagonal core cell z_k (off-diagonal core cells: 10⁻⁶ of the total); [range over fits for the component named].

| Cell | via c0 | via c1 | via c2 | via c3 |
|---|---|---|---|---|
| authors' c3 × articles' c0 | 47.9 | 2.1 | 0.8 | 49.2 [42, 53] |
| authors' c0 × articles' c3 | 41.8 [33, 47] | 1.0 | 0.7 | 56.5 |
| authors' c0 × articles' c0 | 98.6 | 0.5 | 0.2 | 0.8 |
| authors' c3 × articles' c3 | 0.5 | 0.1 | 0.1 | 99.3 |

About half of the over-attributed cell (authors' c3 × articles' c0) comes through component c3: articles' c3 loading paired with authors' c3 loading, attributed to the articles' c0 share (the mechanism of 5.1). The other half comes through component c0, from authors who hold both c0 and c3 shares; this route was not examined further.

### 5.3 Where the articles' c3 share comes from

**Table 13. Articles behind the misfit cells: their own membership and the pooled memberships of their partners** (weighted means).
- *Rows*: (a) articles carrying the observed tie value of (authors' c0, articles' c3), each weighted by its part of that cell; (b) articles carrying the reconstructed value of (authors' c3, articles' c0) on cells without a tie, weighted likewise; (c) all articles, weighted by their authorship tie value (reference).
- *Article*: the article's weighted membership shares in c0 / c3.
- *Children pooled*: tie-value-weighted mean membership of the article's child hyperedges in child×article (as in alter membership homophily, pooled alters), c0 / c3.
- *Authors pooled*: the same for its authors in author×article, c0 / c3.
- *Journal*: its journal's membership shares, c0 / c3.
- *Children's c3 > authors' c3*: share of the row's weight in articles whose children's pooled c3 share exceeds their authors' pooled c3 share.

| Articles | Article c0 / c3 | Children pooled c0 / c3 | Authors pooled c0 / c3 | Journal c0 / c3 | Children's c3 > authors' c3 |
|---|---|---|---|---|---|
| (a) behind observed (authors' c0, articles' c3) | 0.22 / 0.76 | 0.28 / 0.49 | 0.59 / 0.36 | 0.22 / 0.44 | 72 % |
| (b) behind reconstructed (authors' c3, articles' c0) | 0.69 / 0.25 | 0.51 / 0.21 | 0.82 / 0.10 | 0.37 / 0.30 | 84 % |
| (c) all articles, by authorship | 0.20 / 0.36 | 0.25 / 0.27 | 0.28 / 0.31 | 0.20 / 0.30 | 60 % |

Ranges over fits for row (a): children's pooled c3 0.46–0.50, authors' pooled c0 0.53–0.61 and c3 0.33–0.40, article c3 0.74–0.80; for row (b): article c0 0.66–0.72, c3 0.22–0.29.

At the research level: the misfit comes from articles whose c3 share is supported by their content and journal, while their authors hold mainly c0 shares. Because the article's membership is shared across matrices, the model expects authorship by people holding c3 shares, which the observed ties do not show.

### 5.4 How strongly each matrix shapes the article memberships

Under the generalised KL loss, a matrix's influence on shared loadings (its "pull") scales with its relation weight times its total tie value, w_r Σx. Dividing a matrix by a constant is equivalent to dividing its relation weight by that constant, so the scaling of each matrix to a unit sum of squared values acts as an additional relation weight (about the square root of the number of ties).

**Table 14. Pull of each relational matrix.**
- *w_r*: relation weight (0.5 ÷ number of matrices in the domain).
- *Σx*: total tie value after scaling to a unit sum of squared values.
- *Share of w_r Σx*: the matrix's share of the pull; *without w_r*: the same with equal relation weights.
- *Article's share*: median over articles of the matrix's share of w_r × the article's own tie value, across the three matrices articles appear in [interquartile range].

| Matrix | w_r | Σx | Share of w_r Σx | Share without w_r | Article's share |
|---|---|---|---|---|---|
| parent×child | 0.25 | 447.6 | 44.7 % | 41.2 % | — |
| child×article | 0.25 | 384.0 | 38.3 % | 35.3 % | 66 % [45, 84] |
| author×article | 1/6 | 100.2 | 6.7 % | 9.2 % | 22 % [10, 36] |
| author×organisation | 1/6 | 108.8 | 7.2 % | 10.0 % | — |
| article×journal | 1/6 | 46.2 | 3.1 % | 4.2 % | 11 % [5, 17] |

The semantic matrices hold 83 % of the pull (76.5 % without relation weights): articles' memberships follow their content three to six times more strongly than their authorship. This is the known consequence of the weighting kept on 2026-11-24 (RL-368, W1): an equal-pull alternative (W2) was tested and gave communities much less coherent in their content. Author×article therefore fits around article memberships shaped mainly by child×article, which is consistent with 5.1–5.3.

### 5.5 Which authors carry the misfit: authors with one article and authors with several

Most authors have one article in the data set (9,259 of 10,052 authors; 83.1 % of the authors' observed tie value in author×article). This part asks whether the author×article misfit comes from them in proportion to that share.

**Decomposition.** Both contingency tables are sums over authors (rows of X_r):

$$M_r = \sum_{i} p_i^{\top}\,(x_i P_{\text{article}}), \qquad \hat M_r = \sum_{i \text{ observed}} p_i^{\top}\,(u_i Z_r U_{\text{article}}^{\top} P_{\text{article}})$$

(p_i: author i's weighted membership, a row of four shares; x_i: author i's row of X_r; u_i: author i's loadings; P_article: the articles' weighted memberships, one row per article.) Splitting the sum into authors with one article (group 1) and authors with two or more (group 2) splits every misfit cell exactly:

$$D_r[k,l] = D_{r,1}[k,l] + D_{r,2}[k,l], \qquad D_{r,g}[k,l] = 100 \times \left(\frac{M_{r,g}[k,l]}{\text{total of } M_r} - \frac{\hat M_{r,g}[k,l]}{\text{total of } \hat M_r}\right)$$

in percentage points of the full table's total. Each group is also compared with itself, in two ways:
- *own relative misfit* of a cell: D_{r,g}[k, l] as a percentage of the group's observed share of the full table in that cell;
- *own total misfit*: the group's observed and reconstructed tables, each divided by its own total, compared as in Part 1.7. This is a size-free comparison of how faithfully each group's tie value is spread over community pairs.

**Table 15. Author×article misfit by authors' number of articles** (reported fit; range over the 94 other fits in brackets).
- *Share of the observed / reconstructed table total*: the group's part of the matrix's total observed / fitted tie value.
- *Own total misfit*: as defined above, % of the group's own table total.
- *Part of D*: the group's share of the cell's misfit D_r[k, l] (the two groups add up to 100 %).
- *Own relative misfit*: as defined above, % of the group's observed share in the cell.

| | Authors with one article | Authors with two or more |
|---|---|---|
| Share of the observed table total | 83.1 % | 16.9 % |
| Share of the reconstructed table total | 87.5 % [87.4, 87.6] | 12.5 % [12.4, 12.6] |
| Own total misfit | 5.2 % [4.6, 6.2] | 3.2 % [2.6, 4.0] |
| Cell authors' c3 × articles' c0 (D −1.72, −164 %): part of D | 96 % [93, 98] | 4 % [2, 7] |
| Same cell: own relative misfit | −245 % [−318, −189] | −17 % [−46, −9] |
| Cell authors' c0 × articles' c3 (D +1.86, +31 %): part of D | 81 % [72, 83] | 19 % [17, 29] |
| Same cell: own relative misfit | +30 % [+22, +29] | +37 % [+34, +43] |

**What it shows.**
1. **The largest over-attribution comes almost entirely from authors with one article.** They carry 96 % of the misfit in the cell authors' c3 share × articles' c0 share, against their 83 % share of the tie value. Within their own tie value the model attributes about 3.5 times the observed share to that cell (−245 %); for authors with several articles, 17 % too much. This is consistent with 5.1: for an author with one article, the observed tie value sits on that single article, while the fitted value is spread over all articles loading on the author's communities, including articles with a c0 share. Another possible channel, organisation ties pulling such authors' memberships away from their article's, was not separated.
2. **The largest under-attribution is shared by both groups.** Authors with one article carry 81 % of the misfit in authors' c0 share × articles' c3 share, close to their 83 % share, and both groups are under-attributed by a similar relative amount (+30 %, +37 %). In this cell the reported fit lies at the edge of the range.
3. **Overall, the tie value of authors with one article is spread over community pairs less faithfully** (own total misfit 5.2 % against 3.2 %, ranges not overlapping). This holds in the dominant solution only: in the five minor-mode fits both groups lie near 5 % (4.9–5.6 % and 5.0–5.4 %).
4. **The model shifts tie value between the groups.** Authors with one article receive 87.5 % of the fitted tie value against 83.1 % of the observed; authors with several articles receive about 26 % less than their observed tie value (12.5 % against 16.9 %), in every fit. The matrix totals agree (within 0.4 %, Part 1.6) because each matrix's core matrix carries a free scale; authors' loadings are shared with author×organisation, so nothing makes each author's fitted total match their observed total. Why the shift runs in this direction was not examined. Because of the shift, a split of the total misfit Δ_r between the groups would mostly measure the shift (it ranges from 2 % to 53 % for authors with one article across fits) and is not used.

## Limits

- **Fit per community pair, not per tie.** The tables add up tie value by community pair; errors on single ties can cancel within a pair (Part 1.4).
- **In-sample.** The final refit was fitted to these ties with none held out.
- **Tie value, not tie counts.** Misfits are in shares of weighted tie value; the weighting is the matrix builder's.
- **Explanation partial.** Part 5 accounts for about half of the largest over-attribution in author×article through component c3, and shows that this cell's misfit comes almost entirely from authors with one article (5.5). The route through authors holding both c0 and c3 shares (5.2), the organisation channel and the reason for the shift of fitted tie value towards authors with one article (5.5) were not examined.
- **Range over fits** shows reproducibility across fits, not dependence on which articles are in the data set.

## Proposed concepts

- **Total misfit**, symbol Δ_r: the sum of the positive absolute misfits of a contingency table. It is the share of the table total on which the reconstructed table does not agree with the observed table, cell by cell, and equals half the sum of all absolute misfits (Part 1.7).
- **Median relative misfit** (Table 1): the median over the 16 community-pair cells of |relative misfit|, as a one-number summary of the relative misfit per matrix.
- **Own total misfit of a group of entities** (Part 5.5): the total misfit computed from the part of the observed and reconstructed tables contributed by one group of entities, each part divided by its own total.
- **Own relative misfit of a group in a cell** (Part 5.5): the group's part of the cell's misfit as a percentage of the group's observed share in that cell.
