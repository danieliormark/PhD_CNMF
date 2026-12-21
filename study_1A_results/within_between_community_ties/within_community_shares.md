# Within-community shares of tie value and tie alignment

Study 1A, Psychology data set (2,136 articles), K = 4 communities (c0–c3), approach 1, reported fit: seed 97.
Draft for discussion (RUN_LOG RL-720 to RL-725). Script: `fullscale_pipeline/m1/fit/tie_alignment_rl720.py`.

The within-community share is written within_k. The symbol w_k is not used for it because the glossary already uses w_k for the column weight.

## Part 1. Concepts

**Notation.** Every symbol used below.

| Symbol | Meaning |
|---|---|
| X_r | a relational matrix; its rows are the entities of facet f, its columns the entities of facet g |
| i, j | an entity of facet f (a row) and an entity of facet g (a column) |
| x_ij | the tie value of the tie between i and j (0 if they have no tie) |
| k, l | communities c0–c3 |
| p_ik | weighted membership share of entity i (facet f) in community k |
| q_jl | weighted membership share of entity j (facet g) in community l |
| M_r[k, l] | one cell of the contingency table of X_r |
| R_k, C_k | total of row k and total of column k of the contingency table |
| table total | sum of all cells of the contingency table |
| within_k | within-community share of community k, from one facet's side |
| e_k | size-adjusted community share expected by chance |
| ψ_k | (within_k − e_k) / (1 − e_k) |
| A_r | tie alignment of X_r: the share of the table total that lies on the diagonal of the contingency table |

### 1.1 The question

**At the research level.** For each kind of relation in the data, this block asks whether the relation mostly stays inside one community or mostly connects different communities. Each question is asked from the side of each of the two facets the relation connects. Table 1 states the questions in plain words.

In Table 1, "authors in c0" is short for "authors, to the extent of their membership share in c0". The same applies to every other facet and community. Part 1.3 explains why this is needed.

**Table 1. The questions of this block, by relational matrix.**
- *First facet's side*: the question asked from the side of the row facet.
- *Second facet's side*: the same relation, asked from the side of the column facet.

| Matrix | First facet's side | Second facet's side |
|---|---|---|
| author×article | Do authors in c0 mostly write articles in c0? | Are articles in c0 mostly written by authors in c0? |
| author×organisation | Are authors in c0 mostly affiliated with organisations in c0? | Are the affiliated authors of organisations in c0 mostly authors in c0? |
| child×article | Do articles in c0 mostly contain child hyperedges in c0? | Do child hyperedges in c0 mostly occur in articles in c0? |
| parent×child | Do parent hyperedges in c0 mostly contain child hyperedges in c0? | Are child hyperedges in c0 mostly contained in parent hyperedges in c0? |
| article×journal | Do articles in c0 mostly appear in journals in c0? | Do journals in c0 mostly publish articles in c0? |

The same questions are asked for c1, c2 and c3.

For each relation as a whole, the block also gives one summary number, the tie alignment (Part 1.9).

**Why both facets.** The two answers can differ.
- Example from the author×article matrix: 86 % of the authorship of articles in c0 comes from authors in c0.
- But only 60 % of the authorship of authors in c0 goes to articles in c0. Another 21 % goes to articles in c3.
- So, from the articles' side, articles in c0 are written almost only by authors in c0. From the authors' side, authors in c0 also write a fair amount in c3.

**At the model level.** No entity belongs to a single community: each holds a share in each of the four (Part 1.3). So the block does not count authors or articles. It counts **tie value**, divided according to membership shares.

The first question in Table 1 becomes: of all authorship tie value attributed to authors' membership in c0, what share is attributed, on the articles' side, to articles' membership in c0? Parts 1.2–1.5 build this up step by step.

### 1.2 Relational matrices and tie values

A relational matrix X_r relates the entities of two facets. Each non-zero cell x_ij is one tie, and its number is the tie value. Ties are undirected, and each is listed once.
- The tie values are those the fit used.
- They differ between ties in four of the matrices, because of the weighting in the matrix builder. In article×journal, all ties have the same value.
- Each matrix was scaled so that its squared values sum to 1. This scaling cancels in every share below.
- All shares are therefore shares of **tie value**, not of tie counts.

**Table 2. The five relational matrices of approach 1.**
- *A tie means*: what one non-zero cell records.
- *Entities with ties*: entities of each facet with at least one tie in the matrix, rows / columns.
- *Ties*: non-zero cells.

| Matrix (rows × columns) | A tie means | Entities with ties | Ties |
|---|---|---|---|
| parent×child | a parent hyperedge contains a child hyperedge | 35,983 / 97,850 | 231,223 |
| child×article (rows: articles, columns: children) | a child hyperedge occurs in an article | 2,136 / 97,850 | 175,086 |
| author×article | an author wrote an article | 10,052 / 2,136 | 11,131 |
| author×organisation | an author is affiliated with an organisation | 9,470 / 2,511 | 12,512 |
| article×journal | an article appeared in a journal | 2,132 / 384 | 2,132 |

### 1.3 Weighted membership

- **Model level.** The weighted membership share p_ik comes from entity i's row of the fitted loading matrix of its facet. Each community's entry is weighted by that community's part in the reconstruction of all matrices that touch the facet, and the row is scaled so that its four shares sum to 1.
- **Research level.** p_ik measures how much entity i takes part in interaction space k.

An entity has one membership, used in every matrix it appears in. For example, an author has the same shares in author×article and in author×organisation. Memberships are held fixed throughout this block.

### 1.4 How a tie is divided among community pairs

Each tie's value is divided among the 4 × 4 pairs of communities. Each pair gets a part proportional to the product of the two entities' membership shares.

**Example: one tie.** Author i has shares (0.8, 0.2, 0, 0). Article j has shares (0.5, 0, 0, 0.5). The authorship tie between them has tie value 1. The tie is divided as follows:

| | article c0 | article c1 | article c2 | article c3 |
|---|---|---|---|---|
| author c0 | 0.8 × 0.5 = **0.40** | 0 | 0 | 0.8 × 0.5 = 0.40 |
| author c1 | 0.2 × 0.5 = 0.10 | 0 | 0 | 0.2 × 0.5 = 0.10 |

- The four parts sum to the tie value of 1.
- The cells where both communities are the same (here c0 with c0) hold 0.40. This is the within-community part of the tie.
- The other 0.60 is between communities, although both entities are mostly in c0. This is because both memberships are mixed.

Summing the parts of all ties gives the contingency table of the matrix. A row of that table is not a group of authors. Row c0 collects the c0 share of *every* author's membership, each multiplied by that author's tie values. Columns work the same way.

### 1.5 Within-community share

From facet f's side, the within-community share of community k is the diagonal cell of row k divided by the row total. From facet g's side, the same diagonal cell is divided by the column total.

The two values differ because the two facets' totals for community k differ. A high value means that most of the tie value attributed to community k on this facet is also attributed to community k on the other facet: the relation stays mostly within the interaction space. A low value means that the relation connects community k with other communities.

### 1.6 Criteria (a) and (b)

- **Criterion (a):** the within-community share is larger than the share of every other single community. At the research level: the community's own interaction space is its most frequent partner in this relation.
- **Criterion (b):** the within-community share is above 50 %. At the research level: most of the community's tie value in this relation stays inside it.

Because criterion (a) holds everywhere (Part 3), the tables also show the **second-largest share**. This is the largest share that goes to any other community, so it names the community's main partner and how strong that partnership is.

### 1.7 Size-adjusted community share expected by chance

The within-community share depends on how large community k is on the other facet.

Example, from the author×article matrix:
- Articles' membership in c3 holds 35.8 % of all authorship tie value, and articles' membership in c2 holds 21.9 %.
- Suppose authors' community shares were unrelated to those of the articles they wrote.
- Then authors in c3 would still have 35.8 % of their authorship within community, and authors in c2 only 21.9 %.

The **size-adjusted community share expected by chance**, e_k, is this value: community k's share of the tie value on the other facet. It is "size-adjusted" because it uses the community's actual share, not the equal share 1/K. In contingency-table terms, it is the within-community share expected if the communities at the two ends were independent.

### 1.8 ψ

$$\psi_k = \frac{\text{within}_k - e_k}{1 - e_k}$$

ψ is the part of the room between the chance level and a share of 100 % that the community actually fills:
- ψ = 0: no more within-community tie value than chance;
- ψ = 1: all of it is within the community;
- ψ < 0: less than chance.

ψ is not a share. It is the quantity to use when comparing communities whose chance levels differ. For example, two communities with the same within-community share of 60 % have ψ = 0.50 if e = 20 %, but ψ = 0.38 if e = 35 %.

### 1.9 Tie alignment A_r

The within-community shares describe each community separately, from each facet. The **tie alignment** A_r summarises a whole relational matrix in one number:

$$A_r = \frac{\sum_k M_r[k,k]}{\text{table total}}$$

- **Model level.** A_r is the share of the contingency table's total that lies on its diagonal.
- **Research level.** A_r measures how far a relation as a whole stays within interaction spaces. Of all the relation's tie value, it is the share attributed to the same community in the membership shares of both facets' entities.

**How A_r relates to the within-community shares.** A_r is the average of the four within-community shares, each weighted by that community's share of tie value. It comes out the same from either facet:

$$A_r = \sum_k \frac{R_k}{\text{table total}}\,\text{within}_k\ \text{(facet f's side)} \;=\; \sum_k \frac{C_k}{\text{table total}}\,\text{within}_k\ \text{(facet g's side)}$$

So A_r adds no information beyond the within-community shares: it is their summary. The averaging hides three things that only the within-community shares show:
- differences between communities;
- differences between the two facets;
- which other community takes the rest of a community's tie value.

**How to interpret its size.**
- A_r = 1 would mean that all of the relation's tie value is within communities.
- A_r is not compared with 0. Even if communities on the two facets were unrelated, part of the tie value would fall on the diagonal by chance. With four communities of about equal share, that part is about one quarter.
- A_r is not corrected for chance, and no criterion is attached to it.
- Its use is to compare the five relations with each other. In all five matrices the communities' shares of tie value lie between 17 % and 36 % (Tables 4–6), so the part expected by chance is similar in all of them, and the comparison is fair.

### 1.10 Range over fits

In addition to the reported fit (seed 97), 94 other fits with different random starts reach the same solution. The **range over fits** is the 2.5–97.5 % range of a quantity across those 94 fits, after each fit's communities are matched to the reported fit's.
- It shows how much a result depends on which fit is reported.
- It is not a sampling interval: the 2,136 articles and their ties are the whole data set, not a sample from a larger one.

For a yes / no criterion, each community side gets one number: the count of the 94 fits in which the criterion holds.

## Part 2. Computation

Running example: the author×article matrix, from the authors' side, community c0.

**Step 1. Weighted memberships.**
- Input: the fitted loading matrices and core matrices of the reported fit.
- Operation: compute each entity's weighted membership shares (Part 1.3).
- Output: p_ik for every entity of facet f, and q_jl for every entity of facet g.

**Step 2. Contingency table.**
- Input: the ties of X_r with their values x_ij, and the memberships from step 1.
- Operation: divide every tie's value among the community pairs (Part 1.4) and add the parts over all ties:

$$M_r[k,l] = \sum_{\text{ties }(i,j)} x_{ij}\, p_{ik}\, q_{jl}$$

- Output: a 4 × 4 table; Table 3 for the running example.

**Table 3. Contingency table of the author×article matrix,** as a percentage of the table total. Rows are authors' membership in c0–c3; columns are articles' membership in c0–c3. The diagonal (bold) is within-community tie value.

| | article c0 | article c1 | article c2 | article c3 | Row total R_k |
|---|---|---|---|---|---|
| author c0 | **16.70** | 2.69 | 2.49 | 6.00 | 27.9 |
| author c1 | 1.20 | **17.74** | 1.50 | 2.05 | 22.5 |
| author c2 | 0.58 | 0.90 | **16.17** | 1.14 | 18.8 |
| author c3 | 1.05 | 1.43 | 1.76 | **26.61** | 30.8 |
| Column total C_k | 19.5 | 22.8 | 21.9 | 35.8 | 100 |

**Step 3. Totals.**
- Input: the table from step 2.
- Operation: sum each row, each column, and the whole table. Divide R_k by the table total.
- Output: R_k, C_k, the table total, and the **share of tie value** of community k on facet f's side, R_k ÷ table total.
- Example: R_0 = 27.9 % of the table total, the authors' share of tie value in c0. C_0 = 19.5 %, the articles' share in c0.

**Step 4. Within-community shares.**
- Input: the diagonal cells and the totals.
- Operation:

$$\text{within}_k = \frac{M_r[k,k]}{R_k}\ \text{(facet f's side)} \qquad \text{within}_k = \frac{M_r[k,k]}{C_k}\ \text{(facet g's side)}$$

- Output: one value per community and facet side.
- Example: from the authors' side, 16.70 / 27.9 = 59.9 %. From the articles' side, 16.70 / 19.5 = 85.6 %.

**Step 5. Criteria and second-largest share.**
- Input: row k (or column k) of the table.
- Operation: divide each off-diagonal cell of the row by R_k. The largest of these is the second-largest share. Check (a): within_k > second-largest share. Check (b): within_k > 50 %.
- Output: the second-largest share and its community; (a) and (b) as yes / no.
- Example: the second-largest share is 6.00 / 27.9 = 21.5 %, with articles' membership in c3. (a) holds, because 59.9 % > 21.5 %. (b) holds, because 59.9 % > 50 %.

**Step 6. Size-adjusted community share expected by chance.**
- Input: the other facet's totals.
- Operation:

$$e_k = \frac{C_k}{\text{table total}}\ \text{(facet f's side)} \qquad e_k = \frac{R_k}{\text{table total}}\ \text{(facet g's side)}$$

- Output: e_k.
- Example: from the authors' side, e_0 = 19.5 %. From the articles' side, e_0 = 27.9 %.

**Step 7. ψ.**
- Input: within_k and e_k.
- Operation: ψ_k = (within_k − e_k) / (1 − e_k).
- Output: ψ_k.
- Example: from the authors' side, (0.599 − 0.195) / (1 − 0.195) = 0.50. From the articles' side, (0.856 − 0.279) / (1 − 0.279) = 0.80.

**Step 8. Tie alignment.**
- Input: the diagonal cells and the table total (steps 2–3).
- Operation: A_r = sum of the four diagonal cells ÷ table total.
- Output: one value per relational matrix. It is the same from both facets.
- Example: (16.70 + 17.74 + 16.17 + 26.61) / 100 = 0.772. The same value as the weighted average of the authors' within-community shares: 0.279 × 0.599 + 0.225 × 0.789 + 0.188 × 0.861 + 0.308 × 0.863 = 0.772.

**Step 9. Range over fits.**
- Input: the 94 other fits of the dominant solution, with communities matched to the reported fit's by Hungarian matching.
- Operation: repeat steps 1–8 in each fit.
- Output: the 2.5–97.5 % range of each quantity, and the number of fits in which (a) and (b) hold.
- Example: within_0 ranges from 54.5 % to 61.9 % (authors' side), and ψ_0 from 0.45 to 0.52. Criteria (a) and (b) both hold in all 94 fits.

## Part 3. Results

Columns of Tables 4–6:
- *Share of tie value*: R_k (or C_k) ÷ table total, in %.
- *Within*: within_k in %, with its range over fits.
- *e*: size-adjusted community share expected by chance, in %.
- *ψ*: with its range over fits.
- *Second-largest share*: in %, with its range over fits and the community holding it in the reported fit. In some fits another community holds it; the range covers the share whichever community holds it.
- *(b) in fits*: the number of the 94 other fits in which within_k > 50 %. This is one count, not a range.

Criterion (a) holds in the reported fit and in all 94 other fits, for every row of Tables 4–6. The reported fit can lie at the edge of a range.

**Table 4. Semantic matrices.**

| Facet (matrix) | Community | Share of tie value | Within [range] | e | ψ [range] | Second-largest share [range], community | (b) in fits |
|---|---|---|---|---|---|---|---|
| parents (parent×child) | c0 | 27.8 | 62.6 [61.4, 63.7] | 31.9 | 0.45 [0.44, 0.46] | 14.2 [13.5, 15.4], c2 | 94 |
| | c1 | 25.3 | 52.9 [50.6, 55.4] | 23.6 | 0.38 [0.36, 0.40] | 19.7 [18.5, 20.7], c0 | 93 |
| | c2 | 23.3 | 57.5 [55.9, 59.1] | 24.4 | 0.44 [0.42, 0.45] | 18.9 [17.8, 19.8], c0 | 94 |
| | c3 | 23.7 | 55.1 [51.8, 56.6] | 20.0 | 0.44 [0.41, 0.45] | 21.8 [20.0, 23.0], c0 | 94 |
| children (parent×child) | c0 | 31.9 | 54.4 [53.0, 55.1] | 27.8 | 0.37 [0.36, 0.38] | 16.1 [15.5, 17.5], c3 | 94 |
| | c1 | 23.6 | 56.7 [54.2, 57.5] | 25.3 | 0.42 [0.39, 0.43] | 15.9 [15.6, 16.9], c2 | 94 |
| | c2 | 24.4 | 54.8 [54.2, 55.7] | 23.3 | 0.41 [0.40, 0.42] | 18.7 [17.8, 19.4], c1 | 94 |
| | c3 | 20.0 | 65.0 [65.0, 65.8] | 23.7 | 0.54 [0.54, 0.55] | 14.5 [13.7, 14.7], c0 | 94 |
| articles (child×article) | c0 | 27.7 | 55.7 [54.7, 56.9] | 30.3 | 0.37 [0.36, 0.38] | 16.1 [15.4, 17.1], c1 | 94 |
| | c1 | 24.0 | 50.9 [49.6, 53.2] | 24.1 | 0.35 [0.34, 0.37] | 20.8 [19.4, 21.3], c0 | 83 |
| | c2 | 22.8 | 55.6 [54.4, 56.8] | 24.1 | 0.42 [0.40, 0.42] | 18.8 [18.2, 19.9], c0 | 94 |
| | c3 | 25.4 | 54.2 [51.5, 55.7] | 21.5 | 0.42 [0.39, 0.43] | 21.7 [20.1, 23.2], c0 | 94 |
| children (child×article) | c0 | 30.3 | 51.1 [49.3, 51.6] | 27.7 | 0.32 [0.31, 0.33] | 18.2 [17.3, 19.6], c3 | 80 |
| | c1 | 24.1 | 50.7 [49.5, 52.0] | 24.0 | 0.35 [0.34, 0.36] | 18.6 [17.5, 18.8], c0 | 84 |
| | c2 | 24.1 | 52.7 [51.7, 53.9] | 22.8 | 0.39 [0.38, 0.40] | 18.2 [17.4, 19.3], c1 | 94 |
| | c3 | 21.5 | 63.9 [62.9, 65.4] | 25.4 | 0.52 [0.51, 0.53] | 16.8 [15.3, 18.0], c0 | 94 |

**Table 5. Social matrices.**

| Facet (matrix) | Community | Share of tie value | Within [range] | e | ψ [range] | Second-largest share [range], community | (b) in fits |
|---|---|---|---|---|---|---|---|
| authors (author×article) | c0 | 27.9 | 59.9 [54.5, 61.9] | 19.5 | 0.50 [0.45, 0.52] | 21.5 [19.2, 24.1], c3 | 94 |
| | c1 | 22.5 | 78.9 [75.6, 80.5] | 22.8 | 0.73 [0.69, 0.74] | 9.1 [8.6, 10.7], c3 | 94 |
| | c2 | 18.8 | 86.1 [82.7, 87.0] | 21.9 | 0.82 [0.78, 0.83] | 6.1 [5.5, 7.8], c3 | 94 |
| | c3 | 30.8 | 86.3 [85.4, 88.2] | 35.8 | 0.79 [0.77, 0.81] | 5.7 [4.6, 6.3], c2 | 94 |
| articles (author×article) | c0 | 19.5 | 85.6 [83.5, 86.4] | 27.9 | 0.80 [0.77, 0.81] | 6.1 [5.4, 7.5], c1 | 94 |
| | c1 | 22.8 | 77.9 [74.2, 79.0] | 22.5 | 0.72 [0.67, 0.73] | 11.8 [11.2, 14.9], c0 | 94 |
| | c2 | 21.9 | 73.8 [71.1, 76.2] | 18.8 | 0.68 [0.65, 0.71] | 11.4 [10.0, 13.3], c0 | 94 |
| | c3 | 35.8 | 74.3 [72.3, 75.7] | 30.8 | 0.63 [0.60, 0.65] | 16.8 [15.0, 18.0], c0 | 94 |
| authors (author×organisation) | c0 | 28.7 | 79.8 [74.7, 81.1] | 30.8 | 0.71 [0.63, 0.73] | 7.6 [7.0, 9.7], c3 | 94 |
| | c1 | 22.6 | 75.9 [72.8, 78.0] | 22.8 | 0.69 [0.65, 0.71] | 9.4 [9.0, 12.6], c0 | 94 |
| | c2 | 17.8 | 70.1 [66.5, 74.0] | 16.9 | 0.64 [0.60, 0.68] | 12.3 [9.5, 13.3], c0 | 94 |
| | c3 | 30.9 | 76.9 [73.1, 76.9] | 29.5 | 0.67 [0.61, 0.68] | 11.7 [10.7, 13.6], c0 | 94 |
| organisations (author×organisation) | c0 | 30.8 | 74.2 [70.2, 75.3] | 28.7 | 0.64 [0.58, 0.66] | 11.8 [10.9, 13.8], c3 | 94 |
| | c1 | 22.8 | 75.2 [71.3, 76.8] | 22.6 | 0.68 [0.63, 0.70] | 9.5 [8.7, 11.5], c3 | 94 |
| | c2 | 16.9 | 74.1 [69.0, 75.9] | 17.8 | 0.69 [0.62, 0.70] | 9.6 [8.8, 12.2], c0 | 94 |
| | c3 | 29.5 | 80.6 [77.3, 81.8] | 30.9 | 0.72 [0.67, 0.74] | 7.4 [6.6, 9.5], c0 | 94 |

**Table 6. article×journal.** Every article has one tie of equal value, so on the articles' side the shares are membership-weighted article counts.

| Facet | Community | Share of tie value | Within [range] | e | ψ [range] | Second-largest share [range], community | (b) in fits |
|---|---|---|---|---|---|---|---|
| articles | c0 | 19.6 | 43.5 [40.4, 45.8] | 20.1 | 0.29 [0.26, 0.32] | 22.6 [21.3, 24.4], c3 | 0 |
| | c1 | 22.1 | 46.1 [41.9, 48.8] | 24.1 | 0.29 [0.24, 0.32] | 22.7 [20.5, 23.4], c3 | 0 |
| | c2 | 23.3 | 51.7 [48.9, 54.7] | 26.1 | 0.35 [0.31, 0.38] | 17.9 [17.6, 20.2], c3 | 80 |
| | c3 | 35.0 | 45.9 [44.2, 47.4] | 29.7 | 0.23 [0.21, 0.25] | 19.4 [18.5, 20.2], c1 | 0 |
| journals | c0 | 20.1 | 42.4 [38.3, 43.6] | 19.6 | 0.28 [0.24, 0.31] | 28.6 [27.4, 31.8], c3 | 0 |
| | c1 | 24.1 | 42.3 [39.0, 45.7] | 22.1 | 0.26 [0.22, 0.29] | 28.2 [25.8, 29.9], c3 | 0 |
| | c2 | 26.1 | 46.1 [43.0, 47.9] | 23.3 | 0.30 [0.26, 0.32] | 24.5 [23.9, 27.4], c3 | 0 |
| | c3 | 29.7 | 54.1 [53.0, 56.1] | 35.0 | 0.29 [0.28, 0.32] | 16.9 [15.2, 17.8], c1 | 94 |

**Table 7. Tie alignment per relational matrix.**
- *A_r*: the share of the table total on the diagonal of the matrix's contingency table, reported fit.
- *Range over fits*: 2.5–97.5 % range of A_r over the 94 other fits.

| Matrix | Group (Tables 4–6) | A_r | Range over fits |
|---|---|---|---|
| parent×child | semantic | 0.572 | 0.565–0.574 |
| child×article | semantic | 0.541 | 0.534–0.546 |
| author×article | social | 0.772 | 0.752–0.779 |
| author×organisation | social | 0.763 | 0.726–0.773 |
| article×journal | article×journal | 0.468 | 0.453–0.482 |

The five fits of the minor solution give values within 0.005 of these ranges.

## Part 4. Interpretation and limits

1. **Each community is its own most frequent partner in every relation, on both facets, in every fit.** Criterion (a) holds on all 40 community sides in all 95 fits. Even where a relation connects communities strongly, each community's interaction space remains recognisable in it.

2. **Social relations stay within communities much more than semantic relations do.**
   - ψ is 0.50–0.82 in the two person matrices and 0.32–0.54 in the two semantic matrices.
   - Example: articles in c1 have a within-community share of 77.9 % [74.2, 79.0] in author×article, but 50.9 % [49.6, 53.2] in child×article. The difference of 27 percentage points is far larger than either range.
   - At the research level: people stay more within one interaction space than the semantic material does.
   - The tie alignment shows the same order for whole relations (Table 7): A_r is 0.76–0.77 in the two social matrices, 0.54–0.57 in the two semantic matrices and 0.47 in article×journal. The ranges over fits of the three groups do not overlap.

3. **In the semantic matrices, about half of the tie value lies between communities.** In the reported fit, criterion (b) holds on all 16 semantic sides, but often narrowly. In some of the 94 other fits it fails on four sides:
   - articles in c1 (child×article): fails in 11 fits;
   - children in c0 (child×article): fails in 14 fits;
   - children in c1 (child×article): fails in 10 fits;
   - parents in c1 (parent×child): fails in 1 fit.

   So the accurate statement is "about half", not "a majority". At the research level, the communities share much of their semantic material. This fits the view that communities share associations.

4. **Journals publish across communities.**
   - In article×journal, the within-community share is below 50 % in every fit on six of the eight sides.
   - Articles in c2 are above 50 % in 80 of the 94 other fits. Journals in c3 are above 50 % in all of them (54.1 % in the reported fit). Their ψ is no higher than the other communities' (0.29), because c3 is also the largest article community (e = 35.0 %).
   - For articles in c0–c2, the second-largest share always goes to journals in c3.
   - At the research level: an article's journal says less about its community than its authors or its content do.

5. **ψ changes some rankings.** Authors in c3 have the highest within-community share in author×article (86.3 %). But their ψ (0.79) is below that of authors in c2 (0.82), because articles' membership in c3 holds more of the tie value (e = 35.8 % against 21.9 %).

6. **c3 is the community that stays most within itself among child hyperedges,** in both semantic matrices: ψ 0.54 [0.54, 0.55] and 0.52 [0.51, 0.53]. The other three communities are at 0.32–0.42.

7. **Authors in c0 also write c3 articles; the reverse is small.**
   - 21.5 % [19.2, 24.1] of the authorship of authors in c0 goes to articles in c3.
   - Seen from the articles in c3: 16.8 % [15.0, 18.0] of their authorship comes from authors in c0.
   - Only 3.4 % of the authorship of authors in c3 goes to articles in c0 (reported fit, Table 3).
   - This is the largest share with another community in any social matrix. Authors in c0 also have the lowest ψ among authors in author×article (0.50).

**Limits.**
- **Not an independent test.** The memberships were fitted to reproduce these same ties, so the shares describe how the fitted dimensions organise the observed ties. They do not test whether the communities exist.
- **Two sources of between-community tie value.** One is mixed entities, each of whose ties is partly between communities (Part 1.4). The other is concentrated entities tied to entities of other communities. The shares do not separate these; the alter membership homophily block does.
- **Number of ties per entity.** Most authors have one article in the data set (11,131 authorship ties for 10,052 authors). An author's membership can therefore follow their article's closely, which is one reason the shares are high on the authors' side.
- **What the range over fits does and does not show.** It shows how much a result depends on which fit is reported. It does not show how much a result depends on which articles are in the data set; a split-sample check would.
- **Not yet covered.** How well the model reproduces these tables (the reconstructed contingency tables and the misfit between observed and reconstructed tables) is the subject of the next block.
