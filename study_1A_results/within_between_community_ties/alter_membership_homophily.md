# Alter membership homophily

Study 1A, Psychology data set (2,136 articles), K = 4 communities (c0–c3), approach 1, reported fit: seed 97.
Draft for discussion (RUN_LOG RL-716 to RL-719 for the design, RL-737, RL-738 and RL-740 for this block). Script: `fullscale_pipeline/m1/fit/homophily_rl738.py`.

This block follows [the within-community shares and tie alignment](within_community_shares.md) and [the reconstruction check](tie_alignment.md). Symbols defined there (X_r, x_ij, p_ik, q_jl) keep their meaning.

## Part 1. Concepts

**Table 1. Notation.**

| Symbol | Meaning |
|---|---|
| X_r | a relational matrix; rows: entities of facet f; columns: entities of facet g |
| x_ij | tie value of the tie between entity i (facet f) and entity j (facet g); 0 without a tie |
| p_i, q_j | weighted membership of entity i (facet f) and of entity j (facet g): four shares, one per community, summing to 1 |
| alters of i in X_r | the entities of the other facet tied to i in X_r |
| t_i | tie value of entity i in X_r: the sum of x_ij over its alters |
| s(p, q) | similarity of two memberships (Part 1.2) |
| h_tie(i) | alter membership homophily of entity i, per tie (Part 1.3) |
| h_pool(i) | alter membership homophily of entity i, pooled alters (Part 1.3) |
| ā_i | the tie-value-weighted average membership of i's alters |
| H(p) | entropy of a membership, in bits (Part 1.7) |

### 1.1 The question

- **Research level.** Are entities tied to entities whose membership shares resemble their own? For example: does an author whose membership is mostly c3 write articles whose membership is also mostly c3? Does a journal whose membership is spread over c1 and c2 publish articles that are each spread the same way, or articles that are each mostly in c1 or mostly in c2?
- **Model level.** For each relational matrix and each of its two facets, the weighted membership of every entity is compared with the weighted memberships of its alters in that matrix.
- **Difference from the within-community block.** That block asked which community pairs a relation's tie value is attributed to. This block compares whole memberships (all four shares at once) of tied entities.

### 1.2 Similarity of two memberships

$$s(p, q) = 1 - \sqrt{\frac{\mathrm{JSD}(p, q)}{\ln 2}}, \qquad \mathrm{JSD}(p, q) = \tfrac12 \sum_k p_k \ln\frac{p_k}{m_k} + \tfrac12 \sum_k q_k \ln\frac{q_k}{m_k}, \qquad m = \tfrac12 (p + q)$$

- JSD is the Jensen–Shannon divergence (natural logarithms). √(JSD / ln 2) is the Jensen–Shannon distance, which lies between 0 and 1.
- s = 1 for identical memberships; s = 0 for memberships with no community in common. It has no unit.
- Example: s((1, 0), (0.8, 0.2)) = 0.67. A membership entirely in one community and one with 80 % in that community already differ noticeably, because the square root rises steeply near zero.

### 1.3 Two variants per entity

**Per tie:** the tie-value-weighted mean of the similarity with each alter.

$$h_{\text{tie}}(i) = \frac{\sum_j x_{ij}\, s(p_i, q_j)}{t_i}, \qquad t_i = \sum_j x_{ij}$$

**Pooled alters:** the similarity with the tie-value-weighted average membership of the alters.

$$h_{\text{pool}}(i) = s(p_i, \bar a_i), \qquad \bar a_i = \frac{\sum_j x_{ij}\, q_j}{t_i}$$

- **Research level.** Per tie asks: is the entity like each of its alters? Pooled alters asks: is the entity like its alters taken together?
- **Entities with one tie.** With a single alter, the average membership of the alters is that alter's membership, so h_tie(i) = h_pool(i) exactly. The two variants can differ only for entities with at least two ties.
- **Neither variant is always the larger.** The Jensen–Shannon distance is not convex in one argument (the divergence is; the square root removes the property). So the distance to an average of alters can be larger or smaller than the average distance to the alters. Two examples with K = 2:

  | Entity | Alters (share of the entity's tie value) | Per tie | Pooled alters |
  |---|---|---|---|
  | (1, 0), concentrated | (1, 0) 80 %; (0, 1) 20 % | 0.8 × 1 + 0.2 × 0 = 0.80 | s((1, 0), (0.8, 0.2)) = 0.67 |
  | (0.5, 0.5), mixed | (1, 0) 50 %; (0, 1) 50 % | 0.44 | s((0.5, 0.5), (0.5, 0.5)) = 1.00 |

  *Table 2. Worked example of the two variants (K = 2, invented numbers).* Columns: the entity's membership; its alters' memberships with each alter's share of the entity's tie value; the two variants as defined above.

  A pooled value above the per-tie value marks the second pattern: an entity whose membership resembles the mix of its alters while each alter is concentrated elsewhere. A pooled value at or below the per-tie value marks the first: a concentrated entity whose alters are mostly like it, with a few unlike it.

### 1.4 Summary per relational matrix (owner decision RL-737/738)

Each entity counts in proportion to its tie value in the matrix, as in the two earlier blocks.

**Per tie: one value per matrix.**

$$H^{\text{tie}}_r = \frac{\sum_i t_i\, h_{\text{tie}}(i)}{\sum_i t_i} = \frac{\sum_{\text{ties }(i,j)} x_{ij}\, s(p_i, q_j)}{\sum_{\text{ties }(i,j)} x_{ij}}$$

The second form follows because t_i h_tie(i) = Σ_j x_ij s(p_i, q_j): the tie-value-weighted mean over entities equals the tie-value-weighted mean over ties. Ties are undirected, so the value is the same from both facets.

**Pooled alters: one value per facet.**

$$H^{\text{pool}}_{r,f} = \frac{\sum_{i \in f} t_i\, h_{\text{pool}}(i)}{\sum_{i \in f} t_i}$$

It compares each entity with the average of its alters, so it differs between the two facets of a matrix.

**Comparison of the variants.** Computed over the entities with at least two ties (the only ones for which the two can differ, Part 1.3): both aggregates over these entities, and the share of their tie value on entities with h_pool ≥ h_tie. The share of each facet's tie value held by entities with one tie is shown beside, because on those entities the two variants coincide.

### 1.5 By community (soft)

For community k of facet f, each entity contributes in proportion to its membership share in k and its tie value:

$$H^{(k)}_{r,f} = \frac{\sum_{i \in f} p_{ik}\, t_i\, h(i)}{\sum_{i \in f} p_{ik}\, t_i}$$

with h = h_tie or h_pool. No entity is assigned to a single community. In text: "the per-tie homophily of authors' c0 share".

### 1.6 Reference under random alter selection

**What it is.** In each relational matrix, the alter end of the tie list (the column facet) is permuted at random, 100 times. After a permutation:
- each tie keeps its row entity and its tie value;
- every entity keeps its number of ties on both facets;
- every entity keeps its weighted membership from the reported fit;
- column-facet entities' tie-value totals change somewhat, and a few pairs appear twice (at most 3.6 % of ties, child×article; kept as separate ties).

All quantities of Parts 1.4, 1.5 and 1.7 are then recomputed. The reference is their mean over the 100 permutations.

**What it answers.** "How similar would alters' memberships be if every entity kept its membership, its number of ties and its tie values, but its alters were selected at random, regardless of membership?"

**What "random" covers and what it does not.**
- Any link between community and number of ties or tie value is **kept**, because membership, number of ties and tie values stay attached to each entity. For example, if authors with a large c3 share write more articles, the reference world has the same authors writing as many articles.
- Only the **selection of alters** is made independent of membership.
- The memberships themselves were fitted from the observed ties. An observed value above the reference is therefore partly built in by the fit (Part 1.8); the reference shows how far the observed similarity lies above what the facets' membership composition alone gives, not that ties form within communities.

**Not to be confused with the range over fits.** The range over fits keeps the ties and varies the memberships (one set per fit); it shows how much a result depends on which fit is reported. The reference keeps the memberships of the reported fit and reassigns alters. They answer different questions and are reported in separate columns. The spread over the 100 permutations is small (2.5–97.5 % at most ±0.015 for any homophily value and ±0.02 for any entropy value) and is not shown in the tables.

### 1.7 Entropy comparison

$$H(p) = -\sum_k p_k \log_2 p_k \quad (\text{bits; } 0 = \text{membership in one community}, \ 2 = \text{even over the four})$$

For an entity with at least two ties in X_r, the entropy of its own membership H(p_i) is compared with the entropy of its alters' average membership H(ā_i). Reported per facet: the tie-value-weighted mean of each, and the share of the facet's tie value (entities with at least two ties) on entities whose own membership is less spread than their alters' average.
- *Example (Table 2, first row):* own membership (1, 0), 0 bits; alters' average (0.8, 0.2), 0.72 bits; the entity's own membership is less spread. Second row: both 1 bit.
- **Use.** It shows which pattern of Part 1.3 dominates a facet: a concentrated entity compared with a spread-out average gives a low pooled value even when each alter resembles it.
- Under random alter selection the entity's own entropy is unchanged by construction (memberships are kept); only the alters' average changes.

### 1.8 What the measure can and cannot show

- The memberships were fitted from these ties. With all off-diagonal core-matrix cells at the floor (reconstruction check, Part 1.5), a tie can be reproduced only through communities its two entities share, so high similarity between tied entities is partly built in. Differences between matrices, facets and communities are more informative than the level itself.
- For an entity with one tie whose membership is fitted from this matrix alone (journals with one article, organisations with one author), the membership largely copies its alter's: the median similarity of such entities is 1.00 for both (RL-737). For an entity with one tie whose membership is fitted from two matrices (authors, children, articles), the similarity shows how far the other matrix pulls the membership away from its alter's.

### 1.9 Range over fits

As in the earlier blocks: the 2.5–97.5 % range over the 94 other fits of the dominant solution, communities matched to the reported fit's. It is not a sampling interval. The five minor-mode fits are mentioned where they fall outside it.

## Part 2. Computation

Running example: author×article (rows: authors; columns: articles).

**Step 1. Similarity of every tie.**
- Input: the tie list of X_r (i, j, x_ij); weighted memberships p_i and q_j of the reported fit.
- Operation: s(p_i, q_j) for every tie (Part 1.2).
- Output: one similarity per tie.

**Step 2. Values per entity.**
- Input: step 1; the tie list.
- Operation: for each entity with at least one tie in X_r, on each facet: t_i, number of ties, h_tie(i), ā_i, h_pool(i) (Part 1.3).
- Output: per entity, two homophily values. Example: 10,052 authors and 2,136 articles.

**Step 3. Summary per matrix.**
- Input: step 2.
- Operation: tie-value-weighted means (Part 1.4).
- Output: H^tie_r (one value) and H^pool_{r,f} (one per facet). Example: H^tie = 0.744; H^pool authors 0.765, articles 0.728.

**Step 4. Comparison of the variants.**
- Input: step 2, entities with at least two ties.
- Operation: both aggregates over these entities; share of their tie value with h_pool ≥ h_tie; share of the facet's tie value on entities with one tie.
- Output: Table 5. Example: authors with at least two articles, per tie 0.667, pooled 0.795; 76 % of their tie value with pooled ≥ per tie; authors with one article hold 83 % of the authors' tie value.

**Step 5. By community.**
- Input: step 2; memberships.
- Operation: Part 1.5 for each community and facet.
- Output: Table 6. Example: per tie, authors' c0 share 0.63, c1–c3 shares 0.77–0.80.

**Step 6. Entropy comparison.**
- Input: memberships and ā_i of entities with at least two ties.
- Operation: Part 1.7.
- Output: Table 7. Example: authors' own membership 0.56 bits, alters' average 0.70 bits.

**Step 7. Reference under random alter selection.**
- Input: the tie list; memberships of the reported fit.
- Operation: permute the column entities of the tie list; repeat steps 1–6; 100 permutations; mean.
- Output: the reference columns. Example: H^tie = 0.254.

**Step 8. Range over fits.**
- Operation: repeat steps 1–6 with the memberships of each of the 94 other fits (communities matched to the reported fit).
- Output: the ranges. Example: H^tie 0.744 [0.726, 0.752].

## Part 3. Results

**Table 3. Per-tie homophily per relational matrix.** *Per tie H^tie_r*: tie-value-weighted mean similarity over all ties of the matrix (Part 1.4), the same from both facets; range over the 94 other fits in brackets. *Random alter selection*: the same quantity after random permutation of alters, mean of 100 permutations (Part 1.6). *Tie alignment A_r*: from the within-community block (Table 7 there), for comparison.

| Matrix | Per tie H^tie_r | Random alter selection | Tie alignment A_r |
|---|---|---|---|
| parent×child | 0.574 [0.569, 0.576] | 0.277 | 0.572 |
| child×article | 0.551 [0.545, 0.553] | 0.281 | 0.541 |
| author×article | 0.744 [0.726, 0.752] | 0.254 | 0.772 |
| author×organisation | 0.750 [0.723, 0.757] | 0.260 | 0.763 |
| article×journal | 0.480 [0.464, 0.489] | 0.281 | 0.468 |

**Table 4. Pooled-alters homophily per facet.** *One-tie share*: share of the facet's tie value in the matrix held by entities with one tie (for them, pooled = per tie). *Pooled alters H^pool_{r,f}*: tie-value-weighted mean over the facet's entities (Part 1.4), range over the 94 other fits in brackets. *Random alter selection*: the same after random permutation of alters (mean of 100).

| Matrix | Facet | One-tie share | Pooled alters | Random alter selection |
|---|---|---|---|---|
| parent×child | parents | 0 % | 0.569 [0.565, 0.571] | 0.303 |
| parent×child | children | 47 % | 0.757 [0.749, 0.760] | 0.494 |
| child×article | articles | 0 % | 0.558 [0.550, 0.560] | 0.322 |
| child×article | children | 59 % | 0.706 [0.700, 0.710] | 0.448 |
| author×article | authors | 83 % | 0.765 [0.747, 0.772] | 0.264 |
| author×article | articles | 2.5 % | 0.728 [0.712, 0.735] | 0.293 |
| author×organisation | authors | 70 % | 0.763 [0.738, 0.773] | 0.270 |
| author×organisation | organisations | 7 % | 0.789 [0.772, 0.790] | 0.316 |
| article×journal | articles | 100 % | = per tie, 0.480 | 0.281 |
| article×journal | journals | 10 % | 0.857 [0.838, 0.868] | 0.560 |

**Table 5. Comparison of the two variants, entities with at least two ties.** *Entities*: number with at least two ties in the matrix. *Per tie* and *Pooled alters*: tie-value-weighted means over these entities, range over the 94 other fits in brackets, random alter selection in parentheses. *Pooled ≥ per tie*: share of these entities' tie value on entities with h_pool ≥ h_tie, range in brackets.

| Matrix | Facet | Entities | Per tie | Pooled alters | Pooled ≥ per tie |
|---|---|---|---|---|---|
| parent×child | parents | 35,983 | 0.574 [0.569, 0.576] (0.277) | 0.569 [0.565, 0.571] (0.303) | 36 % [36, 38] |
| parent×child | children | 15,390 | 0.469 [0.466, 0.472] (0.286) | 0.815 [0.808, 0.821] (0.623) | 95 % [95, 95] |
| child×article | articles | 2,136 | 0.551 [0.545, 0.553] (0.281) | 0.558 [0.550, 0.560] (0.322) | 36 % [33, 39] |
| child×article | children | 9,227 | 0.416 [0.409, 0.418] (0.298) | 0.792 [0.785, 0.795] (0.638) | 98 % [97, 98] |
| author×article | authors | 793 | 0.667 [0.650, 0.687] (0.263) | 0.795 [0.774, 0.803] (0.320) | 76 % [72, 78] |
| author×article | articles | 2,018 | 0.742 [0.724, 0.750] (0.254) | 0.727 [0.710, 0.733] (0.294) | 48 % [45, 50] |
| author×organisation | authors | 2,097 | 0.715 [0.685, 0.722] (0.263) | 0.759 [0.726, 0.774] (0.294) | 67 % [62, 69] |
| author×organisation | organisations | 1,575 | 0.740 [0.712, 0.748] (0.260) | 0.782 [0.765, 0.783] (0.321) | 40 % [38, 47] |
| article×journal | journals | 169 | 0.435 [0.419, 0.446] (0.285) | 0.854 [0.834, 0.867] (0.595) | 89 % [85, 95] |

Articles in article×journal have one journal each and do not appear.

**Table 6. Per-tie homophily by community (soft, Part 1.5).** Each cell: the per-tie homophily of the facet's community-k share, range over the 94 other fits in brackets (two decimals). The random-alter-selection values per community lie between 0.18 and 0.34 everywhere.

| Matrix | Facet | c0 share | c1 share | c2 share | c3 share |
|---|---|---|---|---|---|
| parent×child | parents | 0.61 [0.60, 0.61] | 0.54 [0.53, 0.56] | 0.57 [0.56, 0.58] | 0.57 [0.55, 0.58] |
| parent×child | children | 0.57 [0.56, 0.57] | 0.56 [0.55, 0.56] | 0.56 [0.56, 0.56] | 0.62 [0.61, 0.63] |
| child×article | articles | 0.56 [0.55, 0.56] | 0.53 [0.52, 0.54] | 0.56 [0.55, 0.56] | 0.56 [0.54, 0.57] |
| child×article | children | 0.53 [0.52, 0.53] | 0.53 [0.53, 0.54] | 0.54 [0.54, 0.55] | 0.61 [0.60, 0.62] |
| author×article | authors | 0.63 [0.60, 0.64] | 0.77 [0.75, 0.78] | 0.80 [0.77, 0.80] | 0.79 [0.78, 0.81] |
| author×article | articles | 0.72 [0.70, 0.73] | 0.77 [0.75, 0.78] | 0.75 [0.72, 0.77] | 0.74 [0.72, 0.75] |
| author×organisation | authors | 0.74 [0.70, 0.75] | 0.75 [0.72, 0.76] | 0.72 [0.70, 0.74] | 0.78 [0.75, 0.79] |
| author×organisation | organisations | 0.72 [0.69, 0.73] | 0.75 [0.72, 0.76] | 0.74 [0.70, 0.75] | 0.79 [0.76, 0.80] |
| article×journal | articles | 0.49 [0.46, 0.50] | 0.46 [0.43, 0.49] | 0.51 [0.48, 0.52] | 0.47 [0.46, 0.48] |
| article×journal | journals | 0.47 [0.45, 0.49] | 0.46 [0.44, 0.49] | 0.48 [0.44, 0.49] | 0.50 [0.49, 0.51] |

Pooled alters by community shows the same two disparities: authors' c0 share 0.65 against 0.80–0.83 for the c1–c3 shares (author×article); children's c3 share 0.79 against 0.75 (parent×child) and 0.75 against 0.68–0.71 (child×article).

**Table 7. Entropy comparison, entities with at least two ties.** *Own* and *Alters' average*: tie-value-weighted mean entropy (bits, 0–2) of the entity's own membership and of its alters' average membership; range over the 94 other fits in brackets. *Own less spread*: share of these entities' tie value on entities with H(p_i) < H(ā_i), range in brackets. *Random alter selection*: the alters'-average entropy after random permutation of alters (the own entropy does not change).

| Matrix | Facet | Own | Alters' average | Own less spread | Random alter selection (alters' average) |
|---|---|---|---|---|---|
| parent×child | parents | 0.25 [0.24, 0.26] | 1.48 [1.48, 1.49] | 100 % [99.9, 100] | 1.82 |
| parent×child | children | 1.37 [1.37, 1.39] | 1.28 [1.28, 1.30] | 47 % [45, 50] | 1.76 |
| child×article | articles | 0.30 [0.27, 0.32] | 1.60 [1.60, 1.61] | 99.9 % [99.6, 100] | 1.96 |
| child×article | children | 1.46 [1.45, 1.47] | 1.52 [1.51, 1.53] | 70 % [68, 71] | 1.76 |
| author×article | authors | 0.56 [0.51, 0.58] | 0.70 [0.64, 0.72] | 64 % [56, 64] | 1.07 |
| author×article | articles | 0.24 [0.21, 0.25] | 0.54 [0.53, 0.60] | 74 % [72, 78] | 1.59 |
| author×organisation | authors | 0.38 [0.37, 0.46] | 0.66 [0.60, 0.76] | 64 % [62, 68] | 1.10 |
| author×organisation | organisations | 0.30 [0.26, 0.38] | 0.81 [0.79, 0.89] | 92 % [91, 94] | 1.69 |
| article×journal | journals | 1.34 [1.26, 1.39] | 1.57 [1.53, 1.59] | 77 % [73, 94] | 1.78 |

The minor-mode fits fall outside the dominant range in a few cells (for example children in parent×child, own less spread 55–58 %); none changes the pattern.

**Figure 1.** [Distribution of the two variants per entity](fig1_homophily_distributions.png), one panel per facet of each matrix (top: row facet; bottom: column facet). Each entity is weighted by its tie value in the matrix (y-axis: % of the facet's tie value). Blue bars: per tie; orange line: pooled alters (absent for articles in article×journal, where the two coincide). The tall bars near 1 on the author, organisation and journal panels are mostly entities with one tie, whose membership largely copies their alter's (Part 1.8).

## Part 4. Interpretation

1. **In every matrix, alters' memberships resemble the entity's far more than under random alter selection.** Per tie, 0.48–0.75 against 0.25–0.28 (Table 3). Part of this is built in by the fit (Part 1.8).
2. **The order of the matrices is the same as in the within-community block.** Author×organisation (0.750) and author×article (0.744) highest, the two semantic matrices next (0.574, 0.551), article×journal lowest (0.480). Tie alignment A_r gives the same order (Table 3). Two different measures, one comparing the community pairs ties are attributed to, the other comparing whole memberships, agree.
3. **Two patterns separate the facets** (Tables 5 and 7, Part 1.3).
   - *Mixed entity, alters concentrated in different communities:* children (tied to several parents, or occurring in several articles) and journals. Their pooled value is far above their per-tie value (children 0.82 / 0.79 against 0.47 / 0.42; journals 0.85 against 0.44), for 89–98 % of their tie value. Such an entity resembles the mix of its alters, not each alter.
   - *Concentrated entity, alters' average spread:* parents and articles in child×article. Their own membership is almost always less spread than their alters' average (100 % and 99.9 % of tie value; 0.25 / 0.30 bits against 1.48 / 1.60), and pooled ≈ per tie (0.57 / 0.56).
   - Authors, organisations and articles in author×article lie between, closer to the concentrated pattern (own entropy 0.24–0.56 bits).
   - No formal term is attached to the first pattern (owner, RL-719).
4. **Two community disparities.** The per-tie homophily of authors' c0 share in author×article is 0.63, against 0.77–0.80 for the c1–c3 shares, with non-overlapping ranges (Table 6). This corresponds to the under-attributed cell of the reconstruction check (authors' c0 share × articles' c3 share), which authors with one article and authors with several articles share in proportion to their tie value (reconstruction check, Part 5.5); it is not the over-attribution to authors' c3 share × articles' c0 share, which comes almost entirely from authors with one article. Children's c3 share has higher per-tie homophily than their c0–c2 shares in both semantic matrices (0.62 / 0.61 against 0.53–0.57). Elsewhere the community values differ by at most about 0.07.
5. **On the social facets the matrix values rest mostly on entities with one tie.** Authors with one article hold 83 % of the authors' tie value in author×article, and authors with one organisation 70 % in author×organisation (Table 4). For these entities, homophily is the similarity with a single alter.
6. **The conclusions hold across fits.** The ranges over fits are narrow relative to the gaps discussed (at most 0.05 wide for any homophily value in Tables 3–5), and the minor-mode fits do not change any pattern.

## Limits

- **Built in by the fit.** Memberships were fitted from these ties (Part 1.8); the reference under random alter selection keeps the fitted memberships and cannot remove this. A reference that refits the model on permuted ties would address it; it needs CSF fits and has not been run.
- **Entities with one tie.** On most facets the two variants coincide for most of the tie value (Table 4). For entities with one tie whose membership comes from this matrix alone (journals with one article, organisations with one author), the membership copies the alter's.
- **Journals and organisations are seen only through the LLM-related articles in the data set** (owner, RL-738). A journal's membership is defined by the memberships of its articles in this data set, and an organisation's by its authors' ties in this data set. Real journals publish mostly outside LLM research and are shaped by their own field (for example mental health); authors choose journals also from articles and experience the model does not see. A journal's membership is therefore the community make-up of its LLM-related articles, not the journal's profile. Whether such unseen factors also explain why the model reproduces social ties less well than semantic ones (reconstruction check; held-out ranking, RL-484) is a hypothesis for later discussion, not a result of this block.
- **Tie value, not tie counts.** Weights are the matrix builder's (for example, authorship ties to articles with many authors carry less value).
- **Range over fits** shows dependence on the fit, not on which articles are in the data set.

## Proposed concepts

- **Reference under random alter selection** (owner's suggested wording, RL-738): the value of a homophily quantity after random permutation of alters, with memberships, numbers of ties and tie values kept (Part 1.6). Replaces "expected by chance" for this block.
- **Entropy comparison**: own-membership entropy against alters'-average entropy, for entities with at least two ties (Part 1.7).
- **Pooled ≥ per tie share**: the share of the tie value of entities with at least two ties on entities whose pooled value is at least their per-tie value (Table 5).
