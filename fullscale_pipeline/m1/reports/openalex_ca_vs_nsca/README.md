# Primary topics of articles by main community: simple versus non-symmetric correspondence analysis

*Note for discussion: which of the two methods to report as the main analysis and which as supplementary. Data set: Psychology, 2,136
articles. Written 2026-12-19 (run log entries RL-705, RL-708, RL-709, RL-711).*

## 1. Purpose

We check the communities found by the factorisation model against an external source: the primary topic that OpenAlex assigns
to each article. The question is whether articles with different main communities have different primary topics, and which topics
make the difference. Two variants of correspondence analysis can describe this table: **simple correspondence analysis (simple CA)**
and **non-symmetric correspondence analysis (NSCA)**. Both were run on the same table. This note shows where they agree, where they
differ, and why.

## 2. Terms

The note uses three levels of description. A term from one level is not used for another.

**Table 1. Terms, by level.**
*Level*: model = the fitted factorisation model; article = a property of a single article derived from the model or from OpenAlex;
analysis = the correspondence analysis of the table in section 3.

| Term | Level | Definition |
|---|---|---|
| Community (c0, c1, c2, c3) | model | One of the K = 4 latent dimensions of the fitted factorisation model (approach 1, the fit with seed 97). 95 of 100 fits with different random starts reach the same solution; this fit is one of them. A community is not a set of articles: every article has a membership share in every community. |
| Membership share | model → article | An article's values in the model's article factor matrix (each column scaled to unit length), multiplied by the weight of each community in the reconstruction, then divided by their sum, so that the four shares of an article sum to 1. |
| Main community | article | The community in which the article has its highest membership share. |
| Stability | article | The share of the other 94 fits (of the 95 that reach the same solution) in which the article has the same main community. |
| Stable main community article | article | An article whose highest membership share is ≥ 0.5 and whose stability is ≥ 0.8. |
| Primary topic; primary-topic score | article | The topic OpenAlex lists first for the article, and OpenAlex's score for it (0–1). |
| Article with a certain main topic | article | Primary-topic score ≥ 0.5. |
| "Articles whose main community is c1" | article | Stable main community articles with a certain main topic whose main community is c1. These are the rows of the table. |
| Difference d_kt | analysis | Share of the articles whose main community is k that have primary topic t, minus the share of all 1,143 articles that have primary topic t. Multiplied by 100 it is a difference in percentage points. |
| Cell value | analysis | The number each method computes from d_kt and then decomposes (section 4). |
| Total inertia | analysis | The weighted sum of squared cell values (section 4). It measures how far the rows' topic distributions are from the overall distribution, in the method's own units. |
| CA dimension | analysis | One of the three axes into which a correspondence analysis splits the total inertia. **Not the same as a community.** With 4 rows there are exactly 3 CA dimensions. |
| Principal inertia λ_d | analysis | The part of the total inertia carried by CA dimension d. The three add up to the total inertia. |
| Principal coordinate f_kd | analysis | The position of row k (articles whose main community is k) on CA dimension d. |
| Topic coordinate v_td | analysis | The position of topic t on CA dimension d (scaled so that v_td² is topic t's share of λ_d). |

## 3. The table

The table has one row for each main community and one column for each primary topic. Each cell is the **number of articles**. It covers
the 1,143 stable main community articles with a certain main topic: 195 / 209 / 265 / 474 articles whose main community is c0 / c1 /
c2 / c3. The other 993 of the 2,136 articles are not in this table: 265 have a primary-topic score below 0.5, and 728 have a highest
membership share below 0.5 or stability below 0.8.

These articles have **87 different primary topics**. Their sizes are very uneven:

**Table 2. Primary topics by number of articles.**
*Articles*: number of the 1,143 articles with that primary topic.

| Articles per topic | Topics | Articles on these topics |
|---|---|---|
| 1 | 27 | 27 |
| 2–4 | 21 | 57 |
| 5–9 | 19 | 122 |
| 10 or more | 20 | 937 |
| **All** | **87** | **1,143** |

Four topics hold 59 % of the articles: Mental Health via Writing (224), Digital Mental Health Interventions (190), Emotion and Mood
Recognition (147), Social Robot Interaction and HRI (111). All 87 topics are kept in both analyses.

## 4. The two methods: same differences, one different step

Both methods start from the same differences $d_{kt}$. They weight each row by its share of the articles, $r_k = n_k / 1{,}143$.
Write $c_t$ for the share of all 1,143 articles that have topic $t$.

The **only difference** is the cell value:

$$\text{NSCA cell} = d_{kt} \qquad\qquad \text{simple CA cell} = \frac{d_{kt}}{\sqrt{c_t}}$$

$$\text{NSCA total inertia} = \sum_k r_k \sum_t d_{kt}^2 = 0.0593 \qquad\qquad \text{simple CA total inertia} = \sum_k r_k \sum_t \frac{d_{kt}^2}{c_t} = 0.712$$

The simple CA total inertia equals Pearson's chi-square divided by the number of articles (813.3 / 1,143). The NSCA cell is the
**centred profile** of Lauro and D'Ambra (1984) and Kroonenberg and Lombardo (1999). Turning counts into shares is part of the standard
definition of both methods.

**Worked example.** Two cells for articles whose main community is c3:

**Table 3. Effect of the different step on a large and a small topic.**
*Articles*: number of articles on the topic, all four rows. *Share among c3*: share of the 474 articles whose main community is c3 that
have the topic. *Share among all*: c_t. *d*: difference in percentage points.

| Topic | Articles | Share among c3 | Share among all | d (pp) | NSCA cell | Simple CA cell |
|---|---|---|---|---|---|---|
| Mental Health via Writing | 224 | 35.0 % | 19.6 % | +15.4 | 0.154 | 0.348 |
| Child Therapy and Development | 1 | 0.2 % | 0.09 % | +0.12 | 0.0012 | 0.042 |

In NSCA the small topic's cell is 0.8 % of the large topic's cell. In simple CA it is 12 %. This is because simple CA divides by the
square root of the topic's overall share, and that share is tiny for a one-article topic. Over the whole table:

- Topics with fewer than 10 articles hold **18 %** of the articles.
- They carry **31 %** of the simple CA total inertia and **1.2 %** of the NSCA total inertia.

**Direction.** NSCA treats the main community as the **predictor** and the primary topic as the **response**. This is a predictive role,
as in regression; it makes no causal claim. Its total inertia divided by $1 - \sum_t c_t^2$ is Goodman and Kruskal's tau. Tau is the
proportional reduction in wrong guesses of an article's primary topic when the guess uses the topic shares of the article's main
community instead of the overall topic shares. Simple CA treats rows and columns symmetrically.

**What each CA dimension shows.** Each method splits its total inertia into three CA dimensions. Each one is a pattern of over- and
under-representation of topics, with a principal coordinate for each row and a coordinate for each topic. Every cell value is exactly
the sum of its three dimension parts:

$$\text{cell}_{kt} = f_{k1} v_{t1} + f_{k2} v_{t2} + f_{k3} v_{t3}$$

A row's share of $\lambda_d$ is $r_k f_{kd}^2 / \lambda_d$. A topic's share of $\lambda_d$ is $v_{td}^2$. The signs of a CA dimension are
arbitrary; the simple CA signs are aligned with the NSCA signs.

## 5. Results compared

**Overall association.**
- NSCA: tau (topic given main community) = 0.066. Under 1,000 shuffles of the main community among the 1,143 articles (keeping the
  number of articles per main community and per topic), the 95th percentile is 0.0039 and the mean 0.0026.
- Main community given topic: 0.261, against a 95th percentile of 0.084.
- Simple CA: if main community and primary topic were unrelated, the expected total inertia would be about (4 − 1)(87 − 1) / 1,143 = 0.226.
  That is **32 % of the observed 0.712**, against 4 % for NSCA (0.0026 / 0.066).

**Table 4. CA dimensions.**
*Principal inertia*: part of the total inertia on the CA dimension (the two methods use different units; compare shares, not values).
*Share*: principal inertia ÷ total inertia. *Shuffle 95th*: the 95th percentile of the d-th principal inertia over the same 1,000
shuffles (NSCA only; not computed for simple CA).

| | Simple CA: principal inertia (share) | NSCA: principal inertia (share) | NSCA: shuffle 95th |
|---|---|---|---|
| Dimension 1 | 0.468 (65.8 %) | 0.0549 (92.7 %) | 0.0022 |
| Dimension 2 | 0.132 (18.5 %) | 0.0031 (5.2 %) | 0.0010 |
| Dimension 3 | 0.111 (15.6 %) | 0.0013 (2.1 %) | 0.0006 |
| Total | 0.712 | 0.0593 | |

The shuffle 95th is the value that only 5 % of shuffled tables exceed on their d-th CA dimension. It is lenient for dimensions 2 and 3,
because the shuffles assume no association at all while dimension 1 is clearly real. A stricter check is proposed but has not been run.

**Table 5. Principal coordinates and row shares of each CA dimension.**
*Coordinate*: principal coordinate of the row on the CA dimension, simple CA / NSCA. *Share*: the row's share of that dimension's
principal inertia, simple CA / NSCA. Each share column sums to 100 % over the four rows.

| Articles whose main community is | Dim 1 coordinate | Dim 1 share | Dim 2 coordinate | Dim 2 share | Dim 3 coordinate | Dim 3 share |
|---|---|---|---|---|---|---|
| c0 (195) | −0.398 / −0.114 | 6 / 4 % | −0.695 / −0.087 | 62 / 42 % | +0.310 / +0.053 | 15 / 37 % |
| c1 (209) | +0.635 / +0.266 | 16 / 24 % | +0.370 / +0.076 | 19 / 34 % | +0.535 / +0.041 | 47 / 24 % |
| c2 (265) | +0.929 / +0.281 | 43 / 33 % | −0.159 / −0.044 | 4 / 15 % | −0.377 / −0.040 | 30 / 29 % |
| c3 (474) | −0.636 / −0.227 | 36 / 39 % | +0.212 / +0.027 | 14 / 10 % | −0.152 / −0.017 | 9 / 10 % |

**Table 6. Topics with the largest shares of each CA dimension.**
*%*: the topic's share of the dimension's principal inertia (v_td²). Number of articles in brackets. *From topics with < 10 articles*:
the combined share of all 67 such topics.

| | Simple CA | NSCA | From topics with < 10 articles (simple CA / NSCA) |
|---|---|---|---|
| Dim 1 | Digital Mental Health Interventions (190) 25.2; Mental Health via Writing (224) 22.5; Emotion and Mood Recognition (147) 14.5; Social Robot Interaction and HRI (111) 8.7; Technostress in Professional Settings (15) 3.1 | Mental Health via Writing 37.9; Digital Mental Health Interventions 36.7; Emotion and Mood Recognition 15.7; Social Robot Interaction and HRI 8.0; Technostress 0.3 | 17.5 / 0.3 % |
| Dim 2 | Reading and Literacy Development (25) 19.3; Personality Traits and Psychology (9) 7.9; Creativity in Education and Neuroscience (33) 7.0; Phonetics and Phonology Research (6) 6.2; Categorization, perception, and language (16) 5.2 | Digital Mental Health Interventions 24.4; Mental Health via Writing 21.0; Reading and Literacy Development 13.9; Creativity in Education and Neuroscience 12.5; Social Robot Interaction and HRI 8.4 | 52.5 / 7.4 % |
| Dim 3 | Social Robot Interaction and HRI 8.4; Technostress in Professional Settings 6.9; Creativity in Education and Neuroscience 4.7; Visual and Cognitive Learning Processes (4) 4.0; Human-Automation Interaction and Safety (19) 3.0 | Social Robot Interaction and HRI 26.2; Reading and Literacy Development 13.2; Technostress in Professional Settings 7.7; Creativity in Education and Neuroscience 6.1; Categorization, perception, and language 4.8 | 61 / 22 % |

**Figures.**
- [Figure 1](fig1_simple_ca_map.png): simple CA map.
- [Figure 2](fig2_nsca_map.png): NSCA map, same design.
  - Left panel: dimension 1, with the four rows as squares and the 16 topics with the largest shares of dimension 1 as lollipops.
  - Right panel: dimensions 2 and 3, with the 12 topics with the largest shares of these two dimensions as arrows.
  - In both maps, topics are placed so that a topic's squared coordinate is its share of the dimension. For simple CA these are the
    contribution coordinates of Greenacre (2013). They keep rare topics from sitting far out on the map only because they are rare.
- [Figure 3](fig3_cell_values_heatmap.png): the cell values each method decomposes, all 87 topics, same order. Left: simple CA cell.
  Right: NSCA cell in percentage points.
- [Figure 4](fig4_observed_expected_heatmap.png): observed ÷ expected number of articles, all 87 topics. This is the same for both methods.
  The cell text is the share of the row's articles on the topic. Boxes mark the cells flagged by an earlier per-cell test. That test compared the share among the row's articles
  with the share among the other three rows, using a two-sided test that shuffled the main community among the articles, with a
  Benjamini–Hochberg correction at q = 0.05. It covered only the 31 topics that are the primary topic of at least 10 of the 1,871
  articles with a certain main topic.

## 6. Pairwise comparisons between main communities

**Question.** For each pair of main communities, do the articles whose main community is the first have a different primary-topic
distribution from the articles whose main community is the second?

**Procedure.**
- For each of the six pairs, a two-row table of the pair's articles is built; topics absent from both rows are dropped.
- The statistic is the total inertia of that table, in both versions (section 4). The overall share $c_t$ is now the share among the
  pair's articles.
- The main community is shuffled among the pair's articles 10,000 times, keeping both row sizes. p is the share of shuffles that reach
  the observed value; 0.0001 is the smallest possible.
- p values are adjusted across the six pairs with the Benjamini–Hochberg procedure, separately for each method.
- For the topics behind each difference: the difference in percentage points between the two rows, with a 95 % bootstrap interval
  (2,000 resamples of articles within each row). These intervals are descriptive and are not corrected for the number of topics.

**Table 7. Pairwise permutation tests.**
- *Articles*: number of articles whose main community is the first / the second of the pair.
- *NSCA tau*: the pair's NSCA total inertia ÷ (1 − Σ c_t²), i.e. the proportional reduction in wrong guesses of an article's primary
  topic when the guess uses the topic shares of the article's own main community instead of those of the pair's articles together.
- *Shuffle mean*: the same quantity averaged over the 10,000 shuffles.
- *p BH*: Benjamini–Hochberg-adjusted p.
- *Small-topic share*: share of the pair's total inertia coming from topics with fewer than 10 articles in the pair.

| Pair | Articles | NSCA tau (shuffle mean) | NSCA p / p BH | Simple CA total inertia (shuffle mean) | Simple CA p / p BH | Small-topic share, NSCA / simple CA |
|---|---|---|---|---|---|---|
| c0–c1 | 195 + 209 | 0.048 (0.0025) | 0.0001 / 0.0001 | 0.432 (0.137) | 0.0001 / 0.0001 | 4 / 36 % |
| c0–c2 | 195 + 265 | 0.044 (0.0022) | 0.0001 / 0.0001 | 0.540 (0.152) | 0.0001 / 0.0001 | 4 / 35 % |
| c0–c3 | 195 + 474 | 0.007 (0.0015) | 0.0002 / 0.0002 | 0.180 (0.100) | 0.0001 / 0.0001 | 10 / 61 % |
| c1–c2 | 209 + 265 | 0.006 (0.0021) | 0.0083 / 0.0083 | 0.235 (0.142) | 0.0001 / 0.0001 | 13 / 55 % |
| c1–c3 | 209 + 474 | 0.061 (0.0015) | 0.0001 / 0.0001 | 0.437 (0.094) | 0.0001 / 0.0001 | 1 / 18 % |
| c2–c3 | 265 + 474 | 0.068 (0.0013) | 0.0001 / 0.0001 | 0.559 (0.107) | 0.0001 / 0.0001 | 1 / 25 % |

[Figure 5](fig5_pairwise_shuffle.png) shows each shuffle distribution with the observed value.

**Results.**
- **All six pairs differ, under both methods** (adjusted p ≤ 0.0083).
- **Four pairs differ strongly:** c0–c1, c0–c2, c1–c3 and c2–c3. Their NSCA tau is 19–52 times its shuffle mean. Knowing which of the
  two main communities an article has removes 4–7 % of wrong guesses of its primary topic, against 0.1–0.3 % by chance.
- **Two pairs differ modestly:** c0–c3 (5 times the shuffle mean) and c1–c2 (3 times), with a reduction in wrong guesses of 0.6–0.7 %.
- For these two pairs, the simple CA statistic comes mostly from topics with fewer than 10 articles (61 % and 55 %). The NSCA statistic
  comes mostly from topics with 10 or more articles (87–90 %). The two methods reach the same verdict but rest on different topics.

**Table 8. Articles whose main community is c1 versus c2: the topics with the largest shares of the pair's NSCA inertia.**
Number of the pair's articles on the topic in brackets. *Difference*: share among c1 minus share among c2, in percentage points, with
95 % bootstrap interval.

| Topic | Share among c1 | Share among c2 | Difference (pp) [95 %] |
|---|---|---|---|
| Social Robot Interaction and HRI (83) | 21.5 % | 14.3 % | +7.2 [+0.5, +13.7] |
| Creativity in Education and Neuroscience (19) | 0.5 % | 6.8 % | −6.3 [−9.4, −3.3] |
| Mental Health via Writing (15) | 6.2 % | 0.8 % | +5.5 [+2.0, +8.8] |
| Emotion and Mood Recognition (10) | 4.8 % | 0.0 % | +4.8 [+1.9, +7.7] |
| Technostress in Professional Settings (13) | 0.5 % | 4.5 % | −4.0 [−6.8, −1.4] |
| Digital Mental Health Interventions (160) | 35.9 % | 32.1 % | +3.8 [−4.8, +12.6] |

Articles whose main community is c1 have more Social Robot articles but also more Writing and Emotion articles. On CA dimension 1 these
pull in opposite directions and cancel, which is why the two rows sit close together on dimension 1 in the NSCA map. Creativity and
Technostress, which articles whose main community is c2 have more of, carry almost nothing of NSCA dimension 1. The two rows therefore
differ, but not along the main contrast.

**Table 9. Articles whose main community is c0 versus c3: the topics with the largest shares of the pair's NSCA inertia.**
Columns as in Table 8 (share among c0 minus share among c3).

| Topic | Share among c0 | Share among c3 | Difference (pp) [95 %] |
|---|---|---|---|
| Mental Health via Writing (209) | 22.1 % | 35.0 % | −13.0 [−20.4, −5.8] |
| Reading and Literacy Development (21) | 7.7 % | 1.3 % | +6.4 [+2.8, +10.3] |
| Emotion and Mood Recognition (137) | 16.4 % | 22.2 % | −5.7 [−11.9, +0.6] |
| Social Robot Interaction and HRI (28) | 6.7 % | 3.2 % | +3.5 [+0.1, +7.5] |
| Personality Traits and Psychology (7) | 3.1 % | 0.2 % | +2.9 [+0.8, +5.6] |

**Level of the claim.** This is a statement about articles and their OpenAlex primary topics. It does not test whether two communities
are distinct in the model, which rests on all the relations the model fits (authors, journals, semantic hyperedges). It shows how
strongly the external topic classification separates the articles of each pair.

## 7. What is the same and what differs

**The same in both methods:**
- **Dimension 1 is the same contrast, led by the same four topics.** Articles whose main community is c1 or c2 have higher shares on
  Digital Mental Health Interventions and Social Robot Interaction than all articles. Articles whose main community is c3 (and, less,
  c0) have higher shares on Mental Health via Writing and Emotion and Mood Recognition. For example, Digital Mental Health
  Interventions: 35.9 % of articles whose main community is c1 against 16.6 % of all articles. Mental Health via Writing: 35.0 % of
  articles whose main community is c3 against 19.6 %.
- **Dimension 2** places c0 opposite c1, and c0 carries the largest row share in both.
- **Dimension 3** places c1 opposite c2, and Social Robot Interaction leads among topics in both.

**What differs:**
1. **Weight of dimension 1.** It is 66 % of the total inertia in simple CA and 93 % in NSCA. About a third of the simple CA total
   inertia is what unrelated variables would give in a table of this size and sparsity (section 5). In NSCA that chance level is 4 %.
2. **What defines dimensions 2 and 3.**
   - In simple CA, topics with fewer than 10 articles carry 53 % of dimension 2 and 61 % of dimension 3. Simple CA's dimension 2 is
     mainly "articles whose main community is c0 are over-represented on Reading and Literacy Development and on several small topics"
     (Personality Traits, 9 articles; Phonetics, 6).
   - In NSCA, dimensions 2 and 3 come mostly from large topics. For example, articles whose main community is c0 have fewer Digital
     Mental Health articles than dimension 1 alone gives (their difference is −12.0 pp, of which dimension 1 gives −6.9 and dimension 2
     −4.3), plus more Reading and Literacy Development (+5.5 pp, mostly from dimensions 2 and 3).
3. **Set of topics matters too.** An earlier simple CA, restricted to the 31 topics that are the primary topic of at least 10 of the
   1,871 articles with a certain main topic, gave dimension 1 a share of 74.6 %. On all 87 topics it is 65.8 %.

## 8. Considerations for choosing the main method

**Table 10. Trade-offs.**

| | Simple CA | NSCA |
|---|---|---|
| Question it answers | How rows and columns are associated, symmetrically | How well the main community predicts the primary topic |
| A topic's weight | A difference counts relative to the square root of the topic's overall share, so rare topics weigh as much as large ones per unit of relative over-representation | A difference counts in percentage points of the row's articles, so rare topics weigh little |
| Topics with < 10 articles | 31 % of total inertia | 1.2 % of total inertia |
| Part of total inertia expected from unrelated variables | about 32 % | about 4 % |
| Standard test | Pearson chi-square (813.3, 258 degrees of freedom) | Light and Margolin's C statistic (6,445.7, 258 degrees of freedom) |
| Validity of that test here | Both tests assume most expected counts are at least about 5. Here many are below 1, so a shuffle test is used instead (section 5). | Same |
| Familiarity to readers | Widely used | Less common; established since Lauro and D'Ambra (1984) |
| Shows best | Topics that are concentrated in one row relative to their size, including rare topics | Differences that involve many articles |

The two methods could also be reported together, one as main and one as supplementary, with the same table, maps and topic order.

## 9. Reproducing

- Scripts `fullscale_pipeline/m1/fit/openalex_ca_vs_nsca_rl709.py` (sections 3–5, figures 1–4) and `fit/openalex_pairwise_rl711.py`
  (section 6, figure 5) take a few seconds each. It reads the table saved by
  `fit/openalex_nsca_rl705.py` (RL-705), which also computed the shuffles.
- The OpenAlex topics were retrieved with the OpenAlex API (OpenAlex topic classification as of October 2026).

## References

- Goodman, L. A., & Kruskal, W. H. (1954). Measures of association for cross classifications. *Journal of the American Statistical Association*, 49(268), 732–764.
- Greenacre, M. (2013). Contribution biplots. *Journal of Computational and Graphical Statistics*, 22(1), 107–122.
- Kroonenberg, P. M., & Lombardo, R. (1999). Nonsymmetric correspondence analysis: A tool for analysing contingency tables with a dependence structure. *Multivariate Behavioral Research*, 34(3), 367–396.
- Lauro, N. C., & D'Ambra, L. (1984). L'analyse non symétrique des correspondances. In E. Diday et al. (Eds.), *Data Analysis and Informatics III* (pp. 433–446). North-Holland.
- Light, R. J., & Margolin, B. H. (1971). An analysis of variance for categorical data. *Journal of the American Statistical Association*, 66(335), 534–544.
