# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-08, ticket 107 M1 — planted bridges approach 2 READ with AP (RL-520, corrected RL-521); approach-1 arm running)

* **Decided (owner):** K₁ = K₂ = 4, K 6 reserve (RL-482); stage 4 = 100 seeds per approach at K 4 (RL-501); agenda
  points (1)–(2) DONE (RL-504). **Triangulation parsimonious** (owner): only short math-claim chains. Community = latent
  dimension (RL-515). Approach-1 bridges arm approved (RL-518). **AP within tie-count bands (+ chance) is the primary
  separation measure for entity measurements too (owner challenge RL-521; E11); AUC beside only.**
* **Proposal 3 (planted bridges), approach 2 (RL-520 + RL-521 corrections):** articles — AP 0.72 / 0.97 (chance 0.10),
  clean under article×affiliation / article×journal links only (article×article ρ 0.1–0.3 and child×article lower AP);
  journals / organisations — mixed entity vs link not separable (AP at / below chance at ρ ≥ 0.3; homogeneity measurement
  responds to links only); children / organisations weak (AP 0.24–0.57), children good only from 21 tie cells; arm B —
  AP −0.19 in 10 / 10 worlds, link absorbed 20 / 20 into unmixed articles. Proposed, not decided: method-note points;
  R3 (proposal 2) triggered (articles, children), design first. RL-520 reply (Tables 1–6) is in git history; RL-521
  replaces its Tables 1, 2, 4 and the AUC rows of 5 by Tables 7–10.
* **Approach-1 arm** (stage `planted_bridges_a1`): **60 / 60 finished** (checked 2026-12-08 evening; RL-525). Measurements
  when complete (AP primary): adapt `fit/planted_bridges_readings.py` (DEG approach 1; author / organisation; references =
  the arm's own no-link / link worlds). Optional author×affiliation link worlds (10) offered, not included.
* **Explanation file** `plans/ticket107_layer2/link_vs_mixed_loadings_explained.md`: revised after the owner's questions (RL-522: Key terms incl. mixing; tie-formula source; s_r removed, also from GLOSSARY; RL-523: general-K formula with K = 3 example). The owner then wants to re-examine the planted-bridges report (RL-520/521).
* **Seesaw measurements (RL-526 → corrected RL-527 → RL-528):** **per-cell measurement DECIDED (owner, RL-528)** — p_c vs the same cell in no-link worlds = model check, not a link test; RL-513 'relation pair better than community pair' and RL-526 side-effect WITHDRAWN. Real {1,2}: per-cell p 0.02, family-wise p 0.16 raw / 0.77 scaled → exploratory. Author blocks (RL-528): 158 authors with ≥ 3 articles carry 36 % of shared-author tie weight; {1,2} shared-author tie weight 58 % from them, half from 14 authors vs 27–29 for same-size pairs → fits 'few authors bridge 1 and 2' better than a dimension-level link; cause not established. No community link in fits. Terms (RL-529): Psychology data set, person, shared-author tie, block author (GLOSSARY 15–19); always state provenance (A data / B real fits / C planted worlds) and method vs data. **RL-530 (owner): "block author"/"block" RETIRED → "authors with more than two articles" / "the set of all article pairs written by an author with more than two articles"; new concepts only via a "Proposed concepts" end section; SESSION_PROTOCOL §L Language; {1,2} thesis line corrected (β 0.81 vs no-link refits 1.02, q05 0.85). Pending owner: keep/drop "shared-author tie" and (A)/(B)/(C) labels. Owner said more administrative items follow ("This is the first set").** **RL-531 (owner): "article×article tie" (not shared-author tie); no (A)/(B)/(C) letters — "data only / real fits / planted worlds"; fewer labels generally (§L item 6). Owner draft of explanation levels (mathematical / model / research / theory) in §L item 7; my refinements + Lean tiers proposed, pending; Lean pilot offered (not installed). Proposed: "author-facet approach" / "article×article approach" names.** **RL-532 decided: §L items 7–8 (Lean only for complex, less testable claims; fit vs after-fit; measurement + inference; NEW MEASURES NEED OWNER APPROVAL FIRST); GLOSSARY 20 author-facet approach (1) / article×article approach (2). Lean pilot claim to choose.** **RL-533 (owner): "reading" REPLACED — measure (instrument with value: AP, β, seesaw score) / measurement (procedure applying measures) / interpretation (conclusion); GLOSSARY 21; living docs corrected, historical records got a top note. Lean: toolchain + ~/lean_pilot created; Mathlib cache first failed (CA path), retried with CURL_CA_BUNDLE=/etc/pki/tls/certs/ca-bundle.crt; WORKS (test proof compiles; 29 GB + 7.2 GB + 2.2 GB removable cache).** **RL-534: historical records rewritten too (owner) — 623 occurrences classified/reviewed; quotes, ordinary English, file/job names, RL-532/533 kept.**
* **Planted truth on the data's scale (RL-523 → RL-524 → RL-525):** helper applied (bit-identical to regenerated worlds). **Re-readings job 26123985 FINISHED 21:28 (both steps written; RL-526)** — next: compare old (RDS `readings/*_pre_rl523.*`) vs new "community lost" counts; amend RL-503, RL-512, RL-513, RL-520, RL-521. AP measurements stand. s_cal explained (RL-525).
* **Planted bridges, author-facet approach (RL-535, 2026-12-09):** measured and reported — link absorbed 10/10 (core 0.000 vs 0.229); seesaw author×article → author×affiliation positive 10/10 on planted pairs; author bridges never positive seesaw, organisation bridges weak opposite seesaw 1–3/10; bridge AP authors 0.25/0.44, organisations 0.20/0.38 (chance 0.10); after the link, bridges ≈ link-made author mixing (AP 0.12/0.21). RL-536 real vs these worlds: 17/60 cells beyond all worlds but mostly a relation-wide author×article mismatch (worlds β 1.12–1.22, real 0.96–1.11) → worlds inadequate yardstick for author×article; weak seesaw shape author×article→author×affiliation {0,2} +0.033; no family-wise signal. RL-537 cause check: authors with 1–2 ties (7,466/10,052) much more mixed in world refits than in the source real fits (main share <0.9: 0.45 vs 0.08 at 1 tie; 0.39 vs 0.29 at 2), 25–35 % change main dimension; articles not → worlds inadequate for author×article cells; RL-536 cells not evidence about our data. Open: whether to build worlds that keep the clustering of authors' ties (design, owner).
* **Other open items:** method-note wording (owner); whether the RL-504 measurements enter the method note; penalty question;
  stage-3 analysis (owner submits `stage3_analysis.sh 4` / `6`); D1 re-check; mode-detection procedure for stage 4; loss
  re-check at K 4.
* **Standing rules:** OpenAlex key only as an environment variable, never in files; author data stay on RDS; no long
  scripts or agents without permission; owner submits CSF runs; spell out matrix objects (owner's matrix algebra limited).

## Latest output (2026-12-09, reply to "Do answer this question I need to better understand what the current results mean on the level of our research … restore the "true" membership and links for the non-leaf facets"; RL-538)

## Short answer

1. **The goal needs one change.** Single-relation facets (journals, organisations) have no seesaw. For them the uncertainty comes from something else: inside one relation, a community link and mixed memberships of the facet's entities produce exactly the same reconstruction. No fit can remove that uncertainty. We can only report it as a range, and the instrument for that range already exists: the admissible-link range λ_max and the homogeneity measurement (GLOSSARY term 12). The seesaw belongs to facets that take part in several relations (articles, children, authors). For those facets, restoring the "true" memberships and links is possible in principle, but we have no instrument for it yet.
2. **What the current results say about our data.** At K 4 the real fits reconstruct the data with diagonal cores. So any community link that exists in the data is hidden in mixed memberships. We have found no data finding that a community link exists:
   - The article×article approach has one exploratory cell, dimensions {1, 2}.
   - The author-facet approach has no cell we can interpret yet, because its no-link worlds are not an adequate yardstick (RL-537).
3. **What the method findings say.** In planted worlds the seesaw finds an absorbed community link, and bridging entities without a community link do not imitate it. Finding *which* entities are falsely mixed works poorly for entities with few ties.
4. **What the proposed fits would add.** No-link worlds that keep the clustering of article×article ties by authors with more than two articles would give a valid yardstick for real fits. They would turn the author-facet cells, and possibly the dimensions {1, 2} cell, from "cannot interpret" into a data finding (either result). They would also give the false-mixing rate per tie-count band that any stage-3 uncertainty statement needs. They would **not** restore memberships or links. That needs a separate instrument, which I list below as a proposal.

Data sources are named in full throughout: **data only**, **real fits**, **planted worlds**.

---

## 1. Why the two kinds of facet have different uncertainties (mathematical level)

**Notation.**
- A relational matrix X_r (representing relation r) is reconstructed as $\hat X_r = U\,Z^{(r)}\,V^\top$.
- U holds the row entities' loadings: one row per entity, one column per dimension.
- V holds the column entities' loadings in the same way.
- Z^(r) is relation r's **core matrix**, K × K.
- A **community link** is an off-diagonal cell $Z^{(r)}_{kl}$ with k ≠ l.

**Worked example (K 2, the article×journal relation, journals are single-relation).**
- One article loads only on dimension 1: u = (1, 0).
- One journal loads only on dimension 2: v = (0, 1).

*World with a community link.* Take the core matrix

$$Z = \begin{pmatrix} 1 & 0.3 \\ 0 & 1 \end{pmatrix}.$$

First multiply the row u by the matrix (row × matrix: each result entry is the row times one column of Z):

$$uZ = (1\cdot 1 + 0\cdot 0,\; 1\cdot 0.3 + 0\cdot 1) = (1,\ 0.3).$$

Then the reconstructed tie is $\hat x = (1, 0.3)\cdot(0, 1) = 0.3$.

*World without a community link.* Take the identity matrix I as the core matrix: 1 on the diagonal, 0 elsewhere. Give the journal mixed loadings, v′ = Zv, which works out to (0.3, 1). Then

$$\hat x = u\,I\,v'^\top = (1, 0)\cdot(0.3, 1) = 0.3.$$

The tie is the same. The same holds for every article and every tie of this relation, because v′ = Zv is applied to every journal at once. The article×journal data cannot tell "a community link between dimensions 1 and 2" from "journals loading on both dimensions".

**Facets in several relations differ.** An article appears in child×article, article×article, article×affiliation and article×journal.
- Suppose the article×article ties carry a community link, and the fit replaces it with mixed article loadings.
- Those same mixed loadings then enter the article's other relations, where the data do not support them.
- The result is a pair under-reconstructed in one relation and over-reconstructed in another. The seesaw score

$$s = \min(1-\beta_r,\ \beta_{r'}-1)$$

  measures exactly that (β = reconstructed ÷ data tie weight attributed to the pair).
- So for these facets the data hold evidence that can tell the two apart. For single-relation facets they hold none.

**Consequence.** For journals and organisations the honest result is a range: "between 0 and λ_max of the between-community tie weight can be a community link; the rest is mixed memberships". The range shrinks only through *pure* entities (entities with a single dimension). That is why term 12 is built on pure entities. More seeds or different fits leave the range unchanged, because the limit lies in the data.

In the literature's term, this is an **identification** limit (several parameter values give the same distribution of the data). It is a different thing from **estimation** uncertainty (restart disagreement across seeds, stage 4). Stage 3/4 reports should keep the two apart.

## 2. What the current results mean for our research (research level: measurement → interpretation)

**Table 1.** Results so far.
- *Data source*: which inputs the result uses.
- *Kind*: a **method** finding (about the instrument) or a **data** finding (about the Psychology data set).
- *Effect / yardstick*: the measured value, then the noise or reference it is compared against.

| # | Result | Data source | Kind | Effect / yardstick | What it lets us say |
|---|---|---|---|---|---|
| 1 | A planted community link at ρ 0.3 is absorbed into memberships (core cell after the fit 0.000 vs planted 0.229, author-facet approach) | planted worlds | method | 10 of 10 worlds | At K 4 the fit prefers mixed memberships over an off-diagonal core cell. A diagonal real core is therefore **no evidence** against community links. |
| 2 | The seesaw detects absorbed links: child×article (article×article approach), author×article → author×affiliation (author-facet approach) | planted worlds | method | author-facet approach: positive in 10/10 worlds, medians 0.088 / 0.148 vs no-link worlds' maximum; article×article approach child×article: 0.80–1.00 of planted-pair scores above the no-link 95th percentile (0.037) at ρ 0.1–0.3 | For facets in several relations, the seesaw is a working detector *in principle*. |
| 3 | Bridging entities without a community link do not produce a positive seesaw | planted worlds | method | authors: 0 positive; organisations: weak opposite sign in 1–3/10 worlds | A positive seesaw points to a community link, not to genuinely mixed entities. |
| 4 | Finding which entities are bridges is weak for low-tie facets | planted worlds | method | AP authors 0.250 / 0.443, organisations 0.204 / 0.375, articles 0.723 / 0.971 (chance 0.10) | Entity-level claims about authors and organisations will carry large uncertainty. Articles fare better. |
| 5 | A community link raises false mixing of authors | planted worlds | method | share of authors mixed 0.215 → 0.437 | When a link is absorbed, many authors look mixed who are not. |
| 6 | Real fits, article×article approach: no child×article seesaw; one exploratory cell, dimensions {1, 2}, in article×article (β 0.81 vs no-link worlds' median 1.02, 5th percentile 0.85) | real fits vs planted worlds | data (exploratory) | not significant after correcting for 84 cells; 58 % of the {1, 2} tie weight comes from authors with more than two articles (36 % over all article×article tie weight), half of it from 14 authors | One candidate community link, concentrated on a few authors. Not established. |
| 7 | Real fits, author-facet approach: 17/60 cells beyond all no-link worlds; weak seesaw at {0, 2} (+0.033, positive in 72 % of fits) | real fits vs planted worlds | — (cannot interpret) | smallest attainable p 0.091; relation-wide β mismatch (worlds 1.12–1.22 vs real 0.96–1.11) | Nothing yet, see row 8. |
| 8 | In the author-facet approach's no-link worlds, authors with one tie come out mixed in 0.453 of cases vs 0.078 in the source real fit; 25–35 % of low-tie authors change their main dimension | real fits vs planted worlds | method (about the yardstick) | articles keep their main dimension in 95–97 % | These worlds are not an adequate reference for author cells. Probable cause (not proven): ties are redrawn independently, which loses the clustering by authors with more than two articles. |
| 9 | Single-relation facets, real fits: link-compatible share 0.81–1.00 for journals and for organisations in the article×article approach; organisations in the author-facet approach 0.48–0.52 (λ_max 0.10–0.13 vs μ 0.20–0.27) | real fits | data (range) | SE ≤ 0.007 for organisations in the author-facet approach | Journals and organisations in the article×article approach: almost any split between link and mixedness is compatible with the data. Organisations in the author-facet approach: at least about half of their cross-community tie cells are mixed memberships (provisional; the bound fails at strong links in planted worlds). |

**Interpretation in one paragraph.** The instruments work in planted worlds (rows 1–5). In the real data they have so far found no established community link (rows 6, 7, 9). This could have two causes:
- the Psychology data set at K 4 has no community links strong enough to show; or
- our yardstick, the no-link worlds, is too different from the real data to show them.

Row 8 shows the second cause applies to the author-facet approach. For the article×article approach it is **unchecked**. Its worlds are generated the same way, and row 6 shows the cell in question is carried by authors with more than two articles, which is exactly the structure the worlds lose.

**Theory level.** In our extended sociosemantic framework (Roth & Cointet 2010; Basov, Breiger & Hellsten 2020), dimensions are heterogeneous interaction spaces, in which semantics, authors and institutional entities together make up the community.
- An entity loading on two spaces is an actor or venue active in both.
- A community link means two spaces are tied *as wholes*: a share of interactions crosses between them regardless of which entity carries it.
- For journals and organisations our data cannot separate these two descriptions, so the thesis can only claim the range for them.
- For articles, children and authors it can in principle separate them. The separation is a modelling assumption (a link is spread over all of a dimension's entities, while mixedness belongs to particular entities), and that assumption comes from the model's form $U Z^{(r)} V^\top$, not from the theory.

(Both citations are as recorded in the project's literature notes. What follows about links and mixedness is how our model describes those spaces, not a claim of those authors.)

## 3. What the proposed fits would add, and what they would not

**Proposal on the table:** no-link worlds for the author-facet approach that keep the clustering of article×article ties by authors with more than two articles (new design plus fits; you submit).

**Table 2.** Contribution of clustering-preserving no-link worlds.
- *Now*: what we can say with the current worlds.
- *After*: what we could say with the new worlds.

| Question | Now | After | Needed for |
|---|---|---|---|
| Is any author-facet cell (e.g. {0, 2}) beyond no-link worlds? | cannot interpret (row 8) | a valid per-cell p, either result | stage 3 approach comparison |
| Is the article×article cell {1, 2} a community link? | exploratory, yardstick unchecked | same test with a yardstick that keeps author clustering | stage 3 off-diagonal test |
| How often is a low-tie author or organisation falsely mixed with no link? | 0.453 (worlds) vs 0.078 (real fit): the worlds overstate it | a rate per tie-count band that applies to our data | the uncertainty statement for entity memberships |
| Does a planted link still produce a seesaw when ties are clustered? | only shown with independent ties | yes / no | trusting row 2 on real data |

**What they would not add:**
- They do not restore the "true" memberships or links. They only give a valid reference for **detecting** them.
- They do not narrow the range for journals and organisations. That limit lies in the data (section 1).

**A cheaper first step (saved fits, minutes, no new fits):** repeat the RL-537 check on the article×article approach's existing planted worlds. That means comparing main-dimension shares by tie-count band between each source real fit and its world refits.
- If those worlds also make low-tie entities much more mixed than the real fits, the new worlds are needed for both approaches.
- If not, the dimensions {1, 2} result can stand on the current worlds, and the new worlds are needed only for the author-facet approach.

## 4. How this feeds stages 3 and 4

**Table 3.** What each facet type can be given in the stage-3 final refit and the stage-4 seeds.
- *Instrument*: what exists now.
- *Missing*: what is still needed.

| Facet type | What we can report | Instrument | Missing |
|---|---|---|---|
| Single-relation (journals, organisations in the article×article approach) | range of community link vs mixedness per dimension pair; spread over 100 seeds | admissible-link range, homogeneity measurement (term 12) | nothing essential; optionally a planted check of the bound for organisations in the author-facet approach |
| Several relations (articles, children, authors): detection | per-cell seesaw with p from no-link worlds; spread over seeds | seesaw measurement (decided RL-528) | an adequate yardstick (section 3) |
| Several relations: restoration | memberships and community links with absorbed parts moved back into the core matrix | **none** | an instrument (proposal below) plus its calibration in planted worlds with known truth |

**Proposal (not decided; a new measurement, so it needs your approval).** Restoration would go in two steps:
1. **Locate the absorbed link.** Find the share of each entity's mixedness that its other relations do not support. This is the earlier proposal 2, cross-relation support of an entity's mixedness, computed on saved fits.
2. **Move that share back into the core matrix Z^(r)** of the relation where the pair is under-reconstructed. Alternatively, refit with a penalty on membership mixedness. That ties into the open penalty question.

Either version must first be tested in planted worlds where the truth is known:
- Does it recover the planted link and the planted memberships?
- Does it create links in no-link worlds and in bridge worlds?

Those two rates would be the uncertainty statement for restored results. Without such a calibration, a "restored" membership would be a number we cannot defend.

**Suggested order** (each step needs your go-ahead):
1. The cheap saved-fit check for the article×article approach.
2. Design of the clustering-preserving no-link worlds.
3. Design of the restoration instrument.
4. Its planted-world calibration.
5. The stage-3 refit.
6. The stage-4 seeds.

Steps 1–4 decide which lines the stage-3 report can contain. Without them, stage 3 can still report the leaf-facet ranges and the article×article detection results, labelled exploratory.

## Proposed concepts

None. "Identification" and "estimation" uncertainty are literature terms, used here in their standard sense.

## Latest output (2) (2026-12-09, reply to the owner's section-by-section review of RL-538, part 0 "language and terminology"; RL-539)

## 0a. "Rebuild" → "under-reconstructed" / "over-reconstructed"

Agreed, and recorded as your decision (SESSION_PROTOCOL §L item 5, GLOSSARY terms 9–10).

One correction to the premise: β is **reconstructed ÷ data**, not data ÷ reconstructed. So:

- **β < 1:** the pair is **under-reconstructed**. The fit puts less tie weight on the dimension pair than the data do.
- **β > 1:** the pair is **over-reconstructed**.

Two things are left for you:

- **β's own name**, now "pair rebuild ratio". I suggest **"pair reconstruction ratio"**. It renames an existing quantity, so it adds no new concept.
- **The older records.** About 15 other "rebuild/rebuilt" uses remain in the GLOSSARY explanations, and more in RUN_LOG and the design doc. I have changed only GLOSSARY terms 9–10 so far.

## 0b. What D_r[k, l] and D_r[l, k] are, and how we get them

**Level: model, after the fit.** Nothing here is part of the fit. It is a measure computed from a finished fit and the data.

**What k and l are.**
- k and l are two of the fit's K dimensions (communities).
- Every relation r has a row facet and a column facet. In child×article, the rows are children and the columns are articles.
- In D_r[k, l], the **first index belongs to the row facet** and the **second to the column facet**:
  - **D_r[k, l]** is tie weight between *row entities on dimension k* and *column entities on dimension l*.
  - **D_r[l, k]** is tie weight between *row entities on l* and *column entities on k*.
- In child×article these are two different things: children of dimension 1 tied to articles of dimension 2, versus children of dimension 2 tied to articles of dimension 1.
- β asks about the unordered pair {k, l}, so it adds both directions.
- In article×article the rows and columns are the same articles, so the two directions are equal.

**What the fit gives us.**
- The data matrix X_r. The sums below use only the cells the loss sees: hold-out cells are left out, and so is the article×article diagonal.
- The reconstruction $\hat x_{ij}$ for every such cell.
- Each entity's **weighted membership**: a row of K non-negative shares summing to 1. It is written p_i for a row entity i and q_j for a column entity j.
  - It is built from the entity's row of its factor matrix U (each column scaled to norm 1).
  - Each dimension is multiplied by a column weight w_k, the size of the part of the reconstruction that comes from dimension k across the facet's relations.
  - The row is then rescaled to sum to 1.
  - It is roughly the share of the entity's reconstructed ties that passes through each dimension (GLOSSARY, "Column weights").

**The formulas.** Each tie, and each reconstructed cell, is split over dimension pairs in proportion to the two ends' memberships:

$$D_r[k,l] = \sum_{(i,j)} x_{ij}\, p_{ik}\, q_{jl}, \qquad R_r[k,l] = \sum_{(i,j)} \hat x_{ij}\, p_{ik}\, q_{jl}$$

$$\beta_r\{k,l\} = \frac{R_r[k,l] + R_r[l,k]}{D_r[k,l] + D_r[l,k]}$$

- Both sums run over the same cells.
- In D, only the cells that hold a tie contribute, because $x_{ij} = 0$ elsewhere.
- R also collects reconstructed weight on cells where the data have no tie.

**Worked example.** K = 2, relation child×article.
- Child i has p_i = (0.8, 0.2). Article j has q_j = (0.5, 0.5). Article j′ has q_j′ = (0, 1).
- The data have one tie, x_ij = 2. Cell (i, j′) is empty: x_ij′ = 0.
- The fit reconstructs $\hat x_{ij}$ = 1.6 and $\hat x_{ij'}$ = 0.3.

**Table 1.** How one tie and two reconstructed cells are split over the four ordered dimension pairs. Each entry = cell value × p_ik × q_jl. Rows: pair (k, l), with k = the child's dimension and l = the article's dimension.

| (k, l) | data: tie (i, j), x = 2 | reconstruction: cell (i, j), x̂ = 1.6 | reconstruction: cell (i, j′), x̂ = 0.3 |
|---|---|---|---|
| (1, 1) | 2 × 0.8 × 0.5 = 0.80 | 0.64 | 0.3 × 0.8 × 0 = 0 |
| (1, 2) | 2 × 0.8 × 0.5 = 0.80 | 0.64 | 0.3 × 0.8 × 1 = 0.24 |
| (2, 1) | 2 × 0.2 × 0.5 = 0.20 | 0.16 | 0 |
| (2, 2) | 0.20 | 0.16 | 0.06 |

For the pair {1, 2}:

$$D[1,2] + D[2,1] = 0.80 + 0.20 = 1.00$$

$$R[1,2] + R[2,1] = (0.64 + 0.24) + 0.16 = 1.04$$

$$\beta = \frac{1.04}{1.00} = 1.04$$

So the pair is slightly over-reconstructed. All of the excess comes from weight the fit puts on an empty cell.

**Why memberships and not the core matrix.** The reconstruction can be split exactly by core-matrix cells:

$$\text{part}(k,l) = Z^{(r)}_{kl} \times \sum_i U_{ik} \times \sum_j U_{jl}$$

- Under a diagonal core matrix (our real fits at K 4), every part with k ≠ l is zero by construction.
- That split therefore cannot show tie weight between dimensions carried by *mixed memberships*, which is exactly what absorption produces.
- The membership split sees that weight.

**Two caveats.**
1. It is an *attribution*, not an exact split. A cell is attributed to (k, l) through p_ik q_jl even where Z_kl = 0.
2. p and q come from the same fit whose reconstruction they attribute.

The data and the reconstruction go through the *same* p and q. So β differs from 1 only because x and x̂ differ, not because of how the tie weight is split.

**Level: research.** β_r{k, l} = 0.81 for article×article at {1, 2} means: seen through the fit's own memberships, the fit puts 81 % as much article×article tie weight between dimensions 1 and 2 as the data do. A pair gets no β when its attributed tie count is below 25 (too noisy).

## 0c. λ_max and the link-compatible share

**Level: model, after the fit.** These use the data's tie cells plus one thing from the fit: the main dimension (largest weighted membership) of each tie's other end. They apply only to facets in a single relation. Take journals in article×journal:

- **n_j:** the number of journal j's tie cells (its articles).
- **Partner dimension of a tie cell:** the main dimension of the article at the other end.
- **Main partner dimension k_j:** the dimension that holds most of journal j's tie cells.
- **Cross count x_j:** how many of journal j's tie cells have a partner dimension other than k_j.
- **Pure journal:** x_j = 0.
- **μ_k:** the pooled cross share of the journals whose main partner dimension is k:

$$\mu_k = \frac{\sum_j x_j}{\sum_j n_j}$$

**What a community link alone would produce (link-only reference).**
- Suppose all cross-dimension tie cells of dimension k came from a community link. The model's form $U Z^{(r)} V^\top$ spreads a link over all members of k.
- Then every journal of k would send each tie cell outside k with the same probability λ, independently.
- So a journal with n_j cells would be pure with probability

$$\pi_j(\lambda) = (1-\lambda)^{n_j} + \sum_{l\neq k} (\lambda c_l)^{n_j}$$

  where c_l is the share of k's cross tie cells that go to dimension l.
- The more link (larger λ), the fewer pure journals we should see.

**λ_max(k)** is the largest λ under which the observed number of pure journals is still plausible: P(this many or more pure journals) ≥ 0.05.

**Link-compatible share** is the largest share of k's cross-dimension tie cells that the community link alone could produce:

$$\text{link-compatible share} = \frac{\min(\lambda_{\max}, \mu_k)}{\mu_k}$$

The rest, at least $1 - \text{share}$, must be entity-level: mixed or bridging journals.

**Worked example** (computed exactly).
- Dimension k has 20 journals with 8 articles each, so 160 tie cells.
- 16 journals are pure. The other 4 have 3 cross cells each: 12 cross cells, μ_k = 12/160 = 0.075.
- If all 12 came from a link, then λ = 0.075 and each journal would be pure with probability 0.925⁸ ≈ 0.536. We would expect about 10.7 pure journals.
- Seeing 16 or more under that assumption has probability 0.014, so a link that large is rejected.
- Lowering λ until that probability reaches 0.05 gives λ_max = 0.062.
- Link-compatible share = 0.062 / 0.075 = 0.83. At most 83 % of the cross cells can be community link, and at least 17 % must be mixed journals.

The cause is that the cross cells sit on *a few* journals, while a link would spread them over *many*.

**Level: research.** For dimension k of a single-relation facet, the result is a range for the share of its cross-dimension tie cells that a community link could account for:

$$0 \;\le\; \text{link share} \;\le\; \text{link-compatible share}$$

- The lower end is always 0, because mixed memberships alone can reproduce everything (0d below).
- Our real values:
  - article×article approach: journals 0.81–1.00, organisations 0.88–0.99. Almost any split is possible.
  - author-facet approach, organisations: 0.48–0.52. So at least about half are entity-level (provisional).

**Limits:**
- It counts tie cells and ignores their values.
- It relies on the *fitted* main dimensions of the partners, an argmax label.
- It assumes a link reaches every member equally.
- It is only an upper bound, because it uses nothing but the number of pure entities.
- In planted worlds the bound wrongly excluded the true link in 0–2 of 20 cases at ρ 0.1–0.3, and more often at ρ 0.6 (RL-504).
- It is the assistant's adaptation with no direct literature source (GLOSSARY term 12).

**Correction to my previous reply.** I wrote "between 0 and λ_max of the between-community tie weight". The correct statement is "between 0 and the **link-compatible share** of the cross-dimension **tie cells**". λ_max is a probability per tie cell, not a share of tie weight. The share is a count of cells, not a weight.

## 0d. Identification limit vs estimation uncertainty

Thank you. Both are literature terms; the identification problem goes back to econometrics. If you want them in the GLOSSARY, I will check the original sources and years before recording them, as with other citations.

## Latest output (3) (2026-12-10, reply to the owner's follow-up on part 0: 0a name, 0b1 p_ik, 0b2 attribution of ties to community pairs, 0b3 why pairs; RL-540)

## 0a. Name

Recorded as your decision: β_r{k, l} is the **community pair reconstruction ratio** (GLOSSARY term 9).

## 0b1. Is p_ik a single number?

Yes. p_ik is one number between 0 and 1: entity i's share on **community k**. Its K shares sum to 1.

Two precisions:
1. **Index.** In the formula, l belongs to the other end of the tie: q_jl is entity j's share on community l. You wrote "community l" for p_ik; it is community k.
2. **Source.** p_ik is not the raw factor-matrix cell U_ik. It is derived from it in three steps:
   - divide U_ik by the length of column k;
   - multiply by the column weight w_k;
   - rescale entity i's row so that it sums to 1.

## 0b2. Can tie weight be attributed to community pairs?

You are right on the main point. My sentence "the fit puts 81 % as much tie weight between dimensions 1 and 2 as the data" was imprecise. I disagree only on one detail, which in the end supports your point.

**What contains what:**
- **Data.** A cell x_ij is a tie between two entities. It contains no community information. Assigning it to communities is something we impose.
- **Reconstruction.** Here the model does give a split by community pair. Each reconstructed value is a sum of terms:

$$\hat x_{ij} = \sum_k \sum_l U_{ik}\, Z^{(r)}_{kl}\, V_{jl}$$

  Each term is the row entity's loading on k × the core matrix cell (k, l) × the column entity's loading on l. So "the part of $\hat x_{ij}$ that passes through community pair (k, l)" is a model quantity. This is the detail where I disagree.
- **Why it does not matter for β.** Under a diagonal core matrix, as in our real K-4 fits, every term with k ≠ l is zero. This split can therefore never show anything between communities in our fits. β does not use it.

**What β actually computes, stated without attribution.** Give each cell (i, j) of relation r a weight built only from the membership profiles of its two entities:

$$w_{ij}\{k,l\} = p_{ik}\,q_{jl} + p_{il}\,q_{jk}$$

The weight is large when one end's profile is strong on k and the other end's is strong on l. Then

$$\beta_r\{k,l\} = \frac{\sum_{(i,j)} \hat x_{ij}\, w_{ij}\{k,l\}}{\sum_{(i,j)} x_{ij}\, w_{ij}\{k,l\}}, \qquad \beta_r\{k,l\} - 1 = \frac{\sum_{(i,j)} (\hat x_{ij} - x_{ij})\, w_{ij}\{k,l\}}{\sum_{(i,j)} x_{ij}\, w_{ij}\{k,l\}}$$

So β is a **membership-weighted ratio** of reconstructed to observed values, or equivalently a membership-weighted residual.

**Last reply's example, recomputed this way** (child i = (0.8, 0.2), article j = (0.5, 0.5), article j′ = (0, 1); pair {1, 2}):
- Cell (i, j): w = 0.8 × 0.5 + 0.2 × 0.5 = 0.5.
- Cell (i, j′): w = 0.8 × 1 + 0.2 × 0 = 0.8.
- β = (1.6 × 0.5 + 0.3 × 0.8) ÷ (2 × 0.5) = 1.04 ÷ 1.00 = 1.04. This is the same value as before.

**Why the weight is a product of shares.** For each end, pick one community at random, with probabilities given by its membership profile, independently of the other end. Then w is the probability of getting the pair {k, l}.

The mixed membership stochastic blockmodel works in a similar way (Airoldi, Blei, Fienberg & Xing 2008, *JMLR* 9). There, each entity draws a community for each interaction from its membership vector. The probability that a tie involved communities (k, l) also includes the tie probability of that block pair, which is the counterpart of our core matrix cell.

Our weight deliberately leaves the core matrix out. It is a measurement convention that looks at memberships only, because that is where an absorbed link would sit. It is not the model's account of how the tie arose.

**Research level, worded precisely.** "In article×article, take the cells joining articles whose membership profiles combine communities 1 and 2. Weight each cell by how strongly one end loads on 1 and the other on 2. On these cells the reconstructed values sum to 81 % of the observed values (median over 50 fits)."

β < 1 therefore says only that the residuals (observed − reconstructed) are positive on those cells. That a community link was absorbed is a further inference: the seesaw measurement adds the comparison with a second relation, and the no-link worlds give the reference.

**Proposal (wording of an existing term; your decision).** Rename GLOSSARY term 6, "between-community tie weight", to **"membership-weighted sum of relation r's values on community pair {k, l}"**. It would cover observed values for the data and reconstructed values for the reconstruction. Phrases such as "tie weight attributed to the pair" would then be dropped from new text.

## 0b3. Why a measure built on pairs of communities?

1. **The object we look for is a pair.** In a matrix tri-factorisation, relation r's core matrix Z^(r) has one cell per ordered pair of communities. A community link is one off-diagonal cell Z^(r)_kl. No term involves three communities at once. Every possible community link therefore leaves its trace on one specific pair, and the K(K − 1)/2 = 6 unordered pairs at K 4 cover them all. A link of community 1 with both 2 and 3 shows up as two pairs.
2. **Coarser measures dilute or cancel.**
   - At the relation level (the soft closure ratio, RL-503), all pairs are summed. An under-reconstructed {1, 2} and an over-reconstructed {3, 4} in the same relation can cancel each other.
   - At the level of one community k, {1, 2} is mixed with {1, 3} and {1, 4}.
3. **The cost of pairs is the number of comparisons.** The article×article approach has 84 cells, so each cell must survive a correction for 84 comparisons. In the author-facet approach, with 10 no-link worlds, the smallest attainable p is 0.091. A coarser measure would have more power but could not say which pair is involved.
4. **The second pairwise element: two relations r and r′.** One relation's β alone can be below 1 for other reasons, such as relation weighting, sparsity or regularisers. Absorption specifically shows as an offset between two relations that share a facet, because the facet's mixed memberships are the same in both relations. That is why the seesaw score combines β_r and β_r′ for the same community pair.

## Latest output (4) (2026-12-10, reply to 0b2.1 w_ij, 0b2.2 renaming/rewriting approved, 0b3 coarser measures; RL-541)

## 0b2.1. Where w_ij{k, l} comes from, and what it means

$$w_{ij}\{k,l\} = p_{ik}\,q_{jl} + p_{il}\,q_{jk}$$

**Where it comes from.** We compute w after the fit, from the fit's factor matrices only:
- p_i comes from entity i's row of the row facet's factor matrix, and q_j from entity j's row of the column facet's factor matrix.
- Each is turned into a weighted membership: divide by the column lengths, multiply by the column weights, rescale the row to sum to 1.
- w uses no core matrix and no data values. It is neither a parameter nor an output of the fit.

**Model level.**
- **Values and their sum.** w lies between 0 and 1. For each cell, the weights of all unordered pairs, including the diagonal ones {k, k} (w = p_ik q_jk), add up to 1. The weight is:
  - 1 when one end is pure on k and the other pure on l;
  - 0 when both ends are pure on the same community;
  - 0.5 when both ends are (0.5, 0.5) and K = 2.
- **Link to the model.** A community link Z^(r)_kl would add terms U_ik Z^(r)_kl V_jl to the reconstructed values of X̂_r. Those terms are large exactly in the cells where the row entity loads on k and the column entity loads on l. These are the same cells where w_ij{k, l} is large. So w selects the cells in which a community link between k and l would put its reconstructed values, if the fit had one.
- **What w is not.** It is not the model's own split of $\hat x_{ij}$. That split multiplies by the core matrix cell and, under our diagonal core matrices, is zero for every k ≠ l.

**Research level.** A cell (i, j) of a relational matrix stands for a possible tie between two entities: an article and its journal, a child hyperedge and an article. w_ij{k, l} says how strongly that cell connects community k with community l, judged only from the two entities' membership profiles. Our earlier example:
- child (0.8, 0.2) with article (0, 1): w = 0.8. The cell joins a mostly-k entity with an l entity.
- child (0.8, 0.2) with article (0.5, 0.5): w = 0.5.

β_r{k, l} then compares the observed and reconstructed values of X_r on those cells, each counted by its weight. Its research question is: "on the cells joining entities whose profiles combine k and l, does the matrix hold more ties than the fit reproduces (β < 1), or fewer (β > 1)?"

**Limits:**
1. The profiles come from the same fit. If a link was absorbed, the profiles themselves have shifted, and so have the weights.
2. Cells without a tie also get weight. This matters only for the reconstructed sum, which includes values the fit puts on empty cells.

## 0b2.2. Renaming and rewriting: done

**Term 6.** It is now **"membership-weighted sum for community pair (k, l)"**, formerly "between-community tie weight". The definition now states that the values belong to the relational matrices X_r (observed) and X̂_r (reconstructed) that represent relation r, not to the relation. It also defines the weight, notes that the weights of a cell sum to 1, and says that the weight uses neither the core matrix nor the data. GLOSSARY term 8 (absorption) and term 10 (seesaw) are reworded to match.

**"Rebuild" → "reconstruct",** only where it meant the model's reconstruction. Lines changed per file:

| File | Lines |
|---|---|
| RUN_LOG | 33 |
| design doc | 17 |
| link_vs_mixed_loadings_explained | 13 |
| GLOSSARY | 9 |
| triangulation record | 8 |
| ROLLING_NOTES | 5 |
| start_test / start_test2 | 4 |
| SESSION_PROTOCOL | 1 |

- I left "rebuild" where it means rebuilding data or files (rebuilt lists, tables, corpus, the 22k rebuild of chunk12, and so on).
- I kept owner quotes and the RL-539/540 entries, which document the change.
- Term 6's old name is replaced in the historical definitions (RUN_LOG RL-504, design doc) with a "formerly …" note. Two sentences that used it ("all between-community tie weight … is carried by memberships") now read "reconstructed values in cells joining entities of different communities are carried by memberships".

**Your rule on values.** "Relation does not have any values. Values belong to relational matrices" is now SESSION_PROTOCOL §L item 5. I applied it in the places I touched: "a relational matrix X_r (representing relation r) is reconstructed as …", and "relational matrix's tie weight" in three other places (FINDINGS, triangulation record, design doc).

**Not swept.** Phrases like "relation r's data", "the reconstruction of relation r" and "under-reconstructed in r" remain throughout the records as short ways of saying "X_r" or "X̂_r". Changing them is a larger rewrite.

## 0b3. What a coarser measure is, and what it could tell us

**What "coarser" means.** A coarser measure sums the same membership weights over several community pairs at once. It therefore says less about where an offset sits. There are two forms.

**(a) Per relational matrix: the soft closure ratio** (GLOSSARY E10; it already exists and was computed in RL-503/504). Each cell is weighted by

$$1 - C_{ij} = 1 - \sum_k p_{ik} q_{jk}$$

which equals the sum of w_ij{k, l} over all pairs with k ≠ l. The ratio compares the reconstructed and observed shares of the matrix's values on those weighted cells. It is the closure ratio pooled over all pairs.

- *Model:* does the fit, overall, reproduce the ties joining different communities in this relational matrix?
  - A ratio below 1 means the fit presents the communities as more closed than the data.
  - When two relational matrices share a facet, one ratio below its no-link reference and the other above it is the relation-level form of the seesaw (RL-503).
- *Research:* the question "is the description with diagonal core matrices adequate for this relational matrix, anywhere?" It is a model check of the whole matrix. Its yes or no can decide whether a pair-level search is worthwhile at all.
- *What it misses, on our data:* in the article×article approach the soft closure ratio of article×article is 1.060 ± 0.007, slightly over-reconstructed overall. Yet pair {1, 2} has β 0.81, with other pairs up to 1.41. The pooled measure hides the one candidate pair because the other pairs cancel it. So for our question, the coarse measure would have missed the signal rather than found it with more power.

**(b) Per community: one community k against all others.** This would mean summing w over {k, l} for every l ≠ k. It would answer "are community k's ties to other communities under-reconstructed?", that is, which community the fit presents as more closed than the data. It would not say towards whom. This measure does not exist yet; using it would need your approval.

**What the extra power is worth.**
- The power gain from a coarse measure is real only when the offset is spread over many pairs in the same direction. A link involves one pair, so it is better served by the pair measure.
- Coarse and pair measures can be combined. Closed testing (Marcus, Peritz & Gabriel 1976, *Biometrika* 63: 655–660) tests the coarse hypothesis together with the pair hypotheses. It keeps the family-wise error rate at its nominal level, and can reject a pair with less loss of power than correcting all 84 cells one by one.
- It does not remove the floor set by the number of worlds. With 10 no-link worlds the smallest attainable p is 0.091, at any level of coarseness.

## Proposed concepts

None.

## Latest output (5) (2026-12-10, reply to "yes, rewrite the shorthand too" and the 0c question on main communities; RL-542)

## 1. Shorthand rewrite: done

Rewritten so that values, cells, losses and reconstructions belong to the relational matrix:

| Before | After |
|---|---|
| "under-reconstructed in r … over-reconstructed in r′" | "… in X_r … in X_r′" |
| "a relation's reconstruction" | "a reconstructed relational matrix X̂_r" |
| "the relation's fit" | "the fit to X_r" |
| "each relation's loss" | "the loss on each relational matrix" |
| "the relation's loss cells Ω_r" | "the loss cells Ω_r of relational matrix X_r" |
| "one relation's cells" | "one relational matrix's cells" |
| "that relation's residual" | "the residual of that relational matrix" |

- Changed: about 30 places, in the GLOSSARY, RUN_LOG, the design doc, FINDINGS, the triangulation record and the explanation file.
- Kept as they are:
  - "relation r's data matrix X_r", which already names the matrix;
  - "relation weight w_r", which is a model parameter attached to relation r;
  - a quoted external-review claim in RUN_LOG;
  - earlier replies in ROLLING_NOTES that discuss the wording itself.

## 2. 0c: the main community in λ_max

**First, a correction about what the soft closure ratio shows.**
- The soft closure ratio does not use main communities. It weights every cell by the full profiles of its two ends:

$$1 - C_{ij} = 1 - \sum_k p_{ik} q_{jk}$$

- Its poor result on our data came from pooling all community pairs, not from labels. So it does not speak to your concern.
- The measure that does use main communities is λ_max and the link-compatible share (and the φ ratio) of GLOSSARY term 12.
- The closure analysis does contain evidence for your concern (GLOSSARY E10, worked example). A small change in one entity's membership, from (0.6, 0.4) to (0.45, 0.55), moves the hard closure ratio, which uses main communities, from 0.60 to 0.90. The soft one moves only from 0.79 to 0.83.

**Where the main community enters term 12.**
1. Each tie cell of a journal gets a partner community: the main community (largest share) of the article at the other end.
2. Each journal gets a main partner community: the community holding most of its tie cells.

The journal's own fitted profile is deliberately not used. For a facet in a single relation, that profile is exactly what changes between "community link" and "mixed journal" (the identification limit). Only the partners' profiles can carry evidence. But they can carry it softly.

**Are there strong reasons for the main-community form? No.**
- The reasons were convenience:
  - Counting pure journals gives an exact reference distribution (Poisson-binomial).
  - "Pure" is an easy signature to explain.
- Against it:
  - **It discards the partners' profiles.** Journal A has 4 articles, each (0.55, 0.45). It counts as pure, with cross count 0, which is evidence *against* a link. Softly, 45 % of its partners' profile mass is on community 2. Journal B has articles (1, 0), (1, 0), (1, 0), (0, 1). It counts as 25 % crossing; softly it is also 25 %. So the main-community form calls A the "purer" journal, although A is the more mixed one.
  - **The direction of the resulting bias in λ_max is unknown.**
  - **It breaks your rule** that a main community is used only as a label, beside a soft measure. Term 12 has no soft companion.

**Alternatives.** Both are proposals, so they need your approval. Both use only the partners' full weighted profiles.

*Option A — soft version of the homogeneity measurement* (saved fits, seconds).
- For each journal j, compute its partners' profile:

$$m_j = \frac{\sum_i x_{ij}\, p_i}{\sum_i x_{ij}}$$

  This is the tie-value-weighted mean of its articles' weighted memberships.
- If only a community link were at work, journals of the same block would have the same expected m_j. They would differ only by which articles they happen to have.
- The measure compares the observed spread of the m_j with the spread obtained by redrawing each journal's articles from its block's pooled partner distribution. This is a soft φ ratio.
- Limit 1: it still needs a grouping of journals into blocks, either by the largest share of m_j (a label used only for grouping) or by a mixture model.
- Limit 2: it shows heterogeneity, but gives no range.

*Option B — compare two descriptions of one relational matrix by held-out prediction* (small side fits on saved results, minutes on incline, no CSF).
- Hold the articles' fitted profiles fixed and describe X_r (article×journal) in two ways:
  - **(i) Blocks:** each journal belongs to one of K blocks, and each block has its own distribution of ties over the articles' communities. This is the stochastic blockmodel form (Holland, Laskey & Leinhardt 1983) and equals "pure journals + community links".
  - **(ii) Individual:** each journal has its own distribution. This equals "mixed journals, diagonal core matrix".
- (ii) always reproduces the visible cells at least as well as (i). On hidden cells it wins only if journals really differ beyond K blocks.
- Hidden cells must come from the side fits themselves: in the main fits article×journal has had no hidden cells since 2026-10-29.
- Measure: the difference in held-out log-likelihood between (ii) and (i), with its spread over hold-out folds as the noise yardstick, reported by tie-count band.
- Strengths:
  - no main communities anywhere;
  - the blocks are a hypothesis the model estimates, not labels read off a profile;
  - it asks the homogeneity question directly.
- Limits:
  - Journals with 1–2 tie cells carry almost no held-out information, so the answer comes mainly from larger journals.
  - It says which description predicts better, not how large a link could be.

**Both options keep the identification limit.** They still rest on the assumption that a community link reaches all members of a community alike. They can make the evidence about homogeneity sharper and soft, but they cannot turn the range into a single value.

**Recommendation.**
- Use option B as the instrument for single-relation facets, with option A beside it as a cheap soft description.
- Keep λ_max only for comparison during the transition, and drop it if B and A agree with each other and it disagrees.
- First step, if you approve: run both on the saved K-4 fits of both approaches, for journals and organisations, as a quick scratch analysis.

## Proposed concepts

None. "Block" is the stochastic-blockmodel term (Holland, Laskey & Leinhardt 1983, *Social Networks* 5: 109–137).

## Latest output (6) (2026-12-10, reply to "yes, run options A and B on the saved fits"; RL-543)

## Options A and B on the saved K-4 fits: results

**What was run.**
- Script: `fit/soft_single_relation.py`, as specified in RL-542. Results: `fit/results/stage2/soft_single_relation.json` (counts and summaries only, no entity identifiers).
- Inputs: 100 saved stage-2 K-4 fits = 2 approaches × 10 hold-out groups × 5 seeds. No new main fits. Run time 30 s on incline.
- **Data source: real fits.** No planted-world calibration yet (see the end).
- Facets:
  - journals, in article×journal (both approaches);
  - organisations, in article×affiliation (article×article approach) and author×affiliation (author-facet approach).
- Summary: mean ± SE over the 10 hold-out groups (each group = mean over its 5 seeds); seed SD = mean within-group SD.

### Option A: soft homogeneity

**Table 1.** Soft spread ratio, beside the main-community φ ratio of GLOSSARY term 12 (RL-504).
- *Soft spread ratio* = observed spread of the entities' partner profiles m_j ÷ its mean over 100 redraws in which each entity's tie cells come from its block's pooled tie cells.
- About 1 means entities differ no more than one partner distribution per block allows. Above 1 means they differ individually.
- *p*: share of redraws at least as spread as observed. It was 0 of 100 in every one of the 50 fits per approach, so p < 0.01 in all fits.
- *n_min*: entities with at least this many tie cells.

| Facet (matrix, approach) | n_min 2 | n_min 5 | n_min 10 | φ ratio, term 12 (n_min 2 / 5 / 10) |
|---|---|---|---|---|
| journals (article×journal, article×article approach) | 1.71 ± 0.01 (sd 0.07) | 2.10 ± 0.03 (sd 0.13) | 2.42 ± 0.04 (sd 0.21) | 1.77 / 1.88 / 1.99 |
| journals (article×journal, author-facet approach) | 1.66 ± 0.02 (sd 0.07) | 2.05 ± 0.03 (sd 0.14) | 2.38 ± 0.04 (sd 0.22) | 1.63–1.77 |
| organisations (article×affiliation, article×article approach) | 1.25 ± 0.003 (sd 0.02) | 1.37 ± 0.01 (sd 0.04) | 1.58 ± 0.01 (sd 0.08) | 1.26 / 1.36 / 1.64 |
| organisations (author×affiliation, author-facet approach) | 2.25 ± 0.01 (sd 0.05) | 3.10 ± 0.02 (sd 0.07) | 4.26 ± 0.03 (sd 0.11) | 2.08 / 2.79 / 3.85 |

**Interpretation.**
- In all four cases, entities differ from each other in their partners' profiles more than a single partner distribution per block allows.
- The soft ratios are close to the main-community φ ratios. So, for the dispersion, using main communities did not distort the result much.
- The weak part of term 12 was λ_max, the count of pure entities. Its link-compatible shares of 0.81–1.00 for journals said "almost any split", while both dispersion measures show clear heterogeneity.

### Option B: held-out comparison of two descriptions

**Table 2.** Mean log-likelihood per hidden tie cell, in nats; the difference between descriptions is shown.
- 5 folds over the tie cells; partners' profiles held fixed.
- *Blocks − pooled*: what K blocks add over one distribution for all entities. This is the scale yardstick.
- *Individual − blocks*: what one distribution per entity adds over K blocks, at Dirichlet pseudo-count α (0.5 / 1 / 5).
  - Above 0: individual distributions predict hidden ties better, which means heterogeneity beyond K blocks.
  - Below 0: blocks predict better.

| Facet (matrix, approach) | Blocks − pooled | Individual − blocks, α 0.5 | α 1 | α 5 |
|---|---|---|---|---|
| journals (article×article approach) | 0.103 ± 0.002 | +0.049 ± 0.002 | +0.059 ± 0.001 | +0.047 ± 0.001 |
| journals (author-facet approach) | 0.082 ± 0.001 | +0.037 ± 0.002 | +0.052 ± 0.002 | +0.048 ± 0.001 |
| organisations (article×article approach) | 0.061 ± 0.002 | −0.046 ± 0.001 | −0.006 ± 0.001 | +0.009 ± 0.001 |
| organisations (author-facet approach) | 0.689 ± 0.005 | +0.095 ± 0.003 | +0.054 ± 0.003 | −0.136 ± 0.004 |

Seed SD is 0.003–0.013 throughout.

**Table 3.** Individual − blocks at α 1, by the entity's number of tie cells; blocks − pooled in brackets; mean ± SE over groups. The cells column gives the mean number of tie cells in the band (journals / organisations, article×article approach / organisations, author-facet approach).

| Tie cells per entity (cells) | journals, article×article appr. | journals, author-facet appr. | organisations, article×article appr. | organisations, author-facet appr. |
|---|---|---|---|---|
| 1 (215 / 1,564 / 967) | +0.001 (−0.001) | 0.000 (0.000) | −0.001 (0.001) | −0.005 (0.005) |
| 2–4 (285 / 1,824 / 2,266) | +0.077 ± 0.004 (0.154) | +0.045 ± 0.005 (0.111) | +0.004 ± 0.001 (0.101) | −0.137 ± 0.002 (0.826) |
| 5–9 (157 / 1,001 / 2,692) | +0.046 ± 0.006 (0.158) | +0.012 ± 0.005 (0.104) | −0.046 ± 0.003 (0.081) | −0.020 ± 0.003 (0.945) |
| ≥ 10 (1,475 / 1,256 / 6,113) | +0.066 ± 0.002 (0.102) | +0.065 ± 0.002 (0.086) | +0.006 ± 0.004 (0.060) | +0.167 ± 0.004 (0.633) |

**Interpretation, by facet.**
- **Journals, both approaches: data finding, method uncalibrated.**
  - Individual distributions predict hidden article×journal ties better than K blocks, at every α. The gain is about 0.05–0.06 nats per hidden tie cell, which is 55–65 % of what the block structure itself adds over no structure.
  - Most of it comes from journals with ≥ 10 tie cells, which hold 1,475 of 2,132 cells.
  - So "pure journals + community links" alone does not describe the journals. Journals differ individually in which communities their articles load on, which is the mixed-membership description.
  - This does not exclude a community link *in addition*. The lower end of the range stays 0, and these measures give no upper end.
- **Organisations, article×article approach: inconclusive.** Option A shows heterogeneity (1.25–1.58), but option B finds no predictive gain: −0.046 to +0.009 depending on α. Most organisations have 1–4 tie cells, too few for their individual distribution to predict anything.
- **Organisations, author-facet approach: depends on size.**
  - Organisations with ≥ 10 tie cells (6,113 of 11,071 cells) are clearly individual: +0.17 at α 1, +0.05 at α 5.
  - For those with 2–4 tie cells, blocks predict better (−0.14).
  - The overall sign depends on α (+0.095 / +0.054 / −0.136), so the overall number should not be quoted. Only the band results should be reported.

### What this means for the single-relation facets

- The soft measures are more informative than λ_max. For journals they move the result from "almost any split between link and mixedness" to "mixed memberships are needed".
- Large organisations in the author-facet approach get the same result.
- Small organisations remain undecided.
- The identification limit is unchanged. The conclusion rests on the assumption that a community link reaches all members of a community alike.

### Caveats

1. **No calibration yet.** We do not know what A and B give in worlds where the truth is known. The question that matters: does B prefer blocks when entities are truly pure and a link is planted?
2. **Leakage.** The partners' profiles come from main fits that saw these tie cells (article×journal has no hidden cells). Those fits describe journals and organisations as mixed, with a diagonal core matrix. This could favour the individual description.
3. **Tie cells are counted**, not weighted by their values, as in term 12.

### Next step (offered, not run)

Calibrate A and B on the saved planted worlds (RL-503 off-diagonal worlds; planted-bridges worlds of both approaches). This is minutes of computation on saved fits. The aim is to see whether B prefers blocks when journals or organisations are planted as pure with a link (in the worlds where such entities exist), and prefers individual distributions when they are planted as bridging entities.

## Proposed concepts

None.

## Latest output (7) (2026-12-10, reply to "yes, calibrate A and B on the planted worlds"; RL-544)

## Calibration of options A and B: results

**What was run** (saved fits only; about 10 min on incline; `fit/soft_single_relation_calibration.py` → `fit/results/planted_offdiag/soft_single_relation_calibration.json`):
- **Planted worlds.** 320 saved fits, all converged. Each world was regenerated exactly from its spec, so its tie cells and true memberships are known.
  - Article×article approach: fitted and synthetic truth, with no link or with a link planted in article×journal or article×affiliation at ρ 0.1 / 0.3 / 0.6; journal and organisation bridges.
  - Author-facet approach: no-link worlds, organisation and author bridges, and an author×article link as a control.
  - A and B were computed twice per world: with the partners' **fitted** profiles (as on real data) and with their **true** profiles.
- **Blocks null on the real fits.** For one fit per hold-out group, I fitted the "blocks" description, redrew every entity's tie cells from its block (20 redraws), and re-ran B. This gives B's value when the truth *is* "pure entities + community links", at our real sparsity. The same null was run inside every planted world (5 redraws).

### 1. B must be read against the blocks null, not against 0

When the truth is blocks, "individual − blocks" is **negative** and depends on α: individual distributions overfit, and the pseudo-count α pulls them towards the pooled distribution. So comparing with 0, as I did in RL-543, was wrong. The quantity to report is the **excess over the null** = observed − null mean at the same α.

**Table 1.** Real fits: B's "individual − blocks" (nats per hidden tie cell) against the blocks null.
- *Real*: mean ± SE over 10 hold-out groups (RL-543).
- *Null*: mean, with maximum, over 200 redraws (20 per hold-out group × 10 groups).
- *Excess* = real − null mean.

| Facet (matrix, approach) | α 0.5: real / null (max) / excess | α 1 | α 5 |
|---|---|---|---|
| journals, article×article approach | +0.049 / −0.080 (−0.035) / **+0.130** | +0.059 / −0.049 (−0.016) / **+0.108** | +0.047 / −0.015 (−0.001) / **+0.062** |
| journals, author-facet approach | +0.037 / −0.087 (−0.056) / **+0.124** | +0.052 / −0.053 (−0.031) / **+0.105** | +0.048 / −0.015 (+0.003) / **+0.064** |
| organisations, article×affiliation | −0.046 / −0.115 (−0.089) / **+0.069** | −0.006 / −0.056 (−0.038) / **+0.050** | +0.009 / −0.011 (−0.000) / **+0.019** |
| organisations, author×affiliation | +0.095 / −0.045 (−0.035) / **+0.139** | +0.054 / −0.057 (−0.046) / **+0.111** | −0.136 / −0.185 (−0.162) / **+0.049** |

**What changes from RL-543.**
- In all four cases, at every α, the real value lies above every null redraw. So all four facets show entity-level heterogeneity beyond K blocks.
- This corrects two statements in RL-543:
  - organisations in the article×article approach were called "inconclusive"; they are not;
  - for organisations in the author-facet approach, "the sign depends on α" disappears once the null is used.
- By tie-count band (α 1), the excess is +0.08 to +0.18 for every band with 2 or more tie cells, with one exception. Organisations with 2–4 tie cells in author×affiliation lie *below* the null (−0.050; null maximum −0.043). Their ties are more concentrated than the blocks description predicts. I have no explanation for this yet.

### 2. Leakage is small

**Table 2.** No-link worlds (fitted truth): A (n_min 2) and B's excess (α 1), computed with fitted vs true partner profiles. Mean ± SE over worlds.

| Matrix (worlds) | A, fitted / true | B excess, fitted / true |
|---|---|---|
| article×journal (article×article approach, 50) | 2.17 / 2.10 | 0.171 / 0.152 |
| article×affiliation (article×article approach, 50) | 1.43 / 1.43 | 0.114 / 0.108 |
| article×journal (author-facet approach, 10) | 2.19 / 2.08 | 0.178 / 0.159 |
| author×affiliation (author-facet approach, 10) | 1.83 / 1.69 | 0.083 / 0.117 |

- Fitted profiles raise the journal values a little (+0.02 in B) and lower the author×affiliation value (−0.03). SEs are 0.002–0.004.
- The partners' profiles coming from a fit that saw these ties does not create the result.

### 3. What the measures respond to

**Table 3.** Response to a planted link in the measured matrix: fitted truth, fitted profiles, α 1; mean over 20 worlds (50 for ρ 0). Real fits beside.

| Link ρ in the matrix | journals: A / B excess | organisations (article×affiliation): A / B excess |
|---|---|---|
| 0 | 2.17 / 0.171 | 1.43 / 0.114 |
| 0.1 | 1.95 / 0.140 | 1.34 / 0.090 |
| 0.3 | 1.64 / 0.103 | 1.20 / 0.066 |
| 0.6 | 1.48 / 0.055 | 1.13 / 0.036 |
| **real fits (article×article approach)** | **1.71 / 0.108** | **1.25 / 0.050** |

Synthetic truth (5–20 worlds per cell) shows the same pattern:
- journals: B excess 0.129 / 0.106 / 0.076 / 0.067;
- organisations: 0.033 / 0.022 / 0.012 / 0.035, small throughout.

**Findings.**
- **A link lowers both measures.** It adds cross-community ties spread evenly over a block's members, which the blocks description captures.
- **Mixing raises them.**
  - The excess stays above 0 in every world, including ρ 0.6. That fits, because the true journals and organisations are partly mixed in every world: 19–52 % are mixed in the truth.
  - So a positive excess means "mixed entities are present". It does **not** mean "no community link".
- **Controls behave.** A link in the *other* matrix leaves the measures unchanged (for example, journals stay at 2.15 / 0.17 when the link is in article×affiliation). So does the author×article link in the author-facet approach.
- **Planted bridges are not detected.** Making 10 % of the nearly single-dimension entities mixed (m 0.25 or 0.5) changes nothing beyond the noise; for example, journal bridges give 0.160 vs 0.171. The truth's existing mixing is much larger than this dose. A and B describe a whole facet; they do not find individual bridges.

### 4. What this means for our data

**Data findings** (real fits, calibrated against the null and the worlds):
1. Journals in both approaches, and organisations in both, need mixed memberships: "pure entities + community links" alone is rejected (Table 1).
2. For journals and for organisations in article×affiliation, the real values are **lower than in no-link worlds built from the fits' own description**. They lie near the worlds with a ρ 0.3 link: journals 1.71 / 0.108 vs 1.64 / 0.103; organisations 1.25 / 0.050 vs 1.20 / 0.066. This repeats, with soft measures, what the main-community φ ratio showed in RL-504.
   - It is **consistent with** a community link in these matrices on top of mixed memberships.
   - It is **not evidence for** one. The measures' level depends on both the amount of mixing and the link, and the worlds take their mixing from the same fits, which would have absorbed any link (the identification limit again).
   - The worlds also draw ties independently. RL-537 showed that this misses real clustering for authors; the effect on journals is unknown.
3. Organisations in author×affiliation are *more* heterogeneous than their no-link worlds (A 2.25 vs 1.83; B excess 0.111 vs 0.083). Mixed memberships alone are enough to describe them. No author×affiliation link worlds were run, so there is no link comparison for this facet.

**Method findings** (planted worlds):
- B is valid against the blocks null, with little leakage.
- A and B fall with link strength and rise with mixing.
- They do not detect individual bridges.

**Consequences for stage 3** (proposed, not decided):
- For single-relation facets, report:
  - B's excess over the blocks null, with A beside it;
  - their position relative to the planted worlds at ρ 0 / 0.1 / 0.3 / 0.6;
  - the statement that the link share remains unidentified.
- For journals and organisations in article×affiliation: "consistent with a link of the size of the ρ 0.3 worlds; not established".
- λ_max adds nothing beyond this and can be dropped.

## Proposed concepts

None.

## Latest output (8) (2026-12-10, reply to the owner's section-2 points of RL-538: proposed order + 2.general1 "cells")

Points classified: clarifications (2.general1 cells; 2.general2 how seesaw detection works / why planted worlds),
evaluations (2.3 "a positive seesaw points to a community link, not to genuinely mixed entities" and its yardstick;
2.6 the correction for 84 comparisons and use of significance), fundamental (2.1 pairs vs all communities at once;
theory: meaning of a community link, factor-analysis analogy, drop "entity carrying a relation"). Order proposed:
general1 → general2 (+ yardstick part of 2.3/2.6) → 2.3 + 2.6 → 2.1 → theory → back to RL-544 stage-3 proposal.
Flagged: the 2.3 interpretation is stronger than the evidence (one kind of bridge world, independent ties).
"Cell" had three meanings in section 2: (a) cell of X_r (x_ij; tie cell = non-zero); (b) core-matrix cell Z^(r)_kl;
(c) one combination of an ordered pair (X_r, X_r′) × unordered community pair {k, l}, scored once per fit by
s = min(1 − β_r{k,l}, β_r′{k,l} − 1); 84 = 14 × 6 (article×article approach), 60 = 10 × 6 (author-facet approach).
Proposed wording → approved (RL-545): "seesaw comparison (X_r → X_r′, {k, l})", "84 comparisons".

## Latest output (9) (2026-12-10, reply to "whether the results of 2.1 may be contingent on our measures ... and whether these measures and procedures may be dependent on the results of 2.1?"; RL-545)

Short answer: partly yes in both directions, but not a vicious circle once 2.1 is split.
- 2.1 model level (from U Z^(r) V^T alone: does the form tie Z_kl to Z_km, Z_lm; what joint configurations look like;
  which are identifiable; factor-analysis analogy) uses no data and no measure → depends on nothing below.
- 2.1 empirical (are k–m, l–m linked and k–l not, in our data?) needs the measures and a valid yardstick → after 2.3/2.6.
- Measures depend on 2.1 model level: (a) leakage — absorbed links k–m and l–m give entities on m spurious k and l
  loadings, so their tie cells carry weight on {k, l}. Example K 3, Z_km = Z_lm = 0.3, Z_kl = 0, a journal pure on m
  absorbs to (0.3, 0.3, 1), shares (0.19, 0.19, 0.62) (equal column weights assumed); its tie cell with an article pure
  on k puts 0.19 of w on {k, l}. Whether this produces a {k, l} signal in β / seesaw is the model-level question.
  (b) yardstick: planted worlds so far plant one link at a time; step 1 says which joint configurations they must contain.
  (c) 2.6 mostly unaffected: the max-statistic family-wise test is calibrated under no-link worlds, valid whatever the
  dependence between comparisons; leakage affects "which pair", not "any link at all".
- Circle broken by planted worlds with known truth; residual circularity where worlds take memberships from real fits
  (which may have absorbed real links; RL-544) → belongs to 2.general2 / 2.3.
Revised order proposed (not decided): 2.1 model level → theory → 2.general2 + yardstick → 2.3 + 2.6 → 2.1 empirical
(multi-link planted worlds would need fits: owner's permission) → RL-544 stage-3 proposal.

## Latest output (10) (2026-12-10, reply to "yes, go ahead with 2.1 at the model level"; RL-546)

### Short answer

1. **The model itself is not pairwise. Only our measures are.**
   - All K communities live in one K-dimensional space.
   - Each core matrix Z^(r) holds all K × K cells, and the fit estimates them together.
   - The community pair reconstruction ratio β and the seesaw score look at one pair at a time.
   - The model has no terms beyond pairs. Each reconstructed cell is a sum of pairwise terms:

   $$\hat x_{ij} = \sum_{k,l} u_{ik}\, Z^{(r)}_{kl}\, v_{jl}.$$

   So "k–m and l–m linked, k–l not" is three core-matrix cells and nothing more.
2. **Looking at all pairs at once still matters, for two reasons** (constructed checks below):
   - Whether links can be absorbed into mixed memberships depends on the **whole** core matrix, not on each pair separately (section 3).
   - Our pairwise measures **leak**: a link k–m raises the seesaw score of pairs that share one community with it (section 4).
3. **"k–m and l–m linked, k–l not" is a free statement in our model.** Nothing in $U Z^{(r)} V^\top$ ties $Z_{kl}$ to $Z_{km}$ and $Z_{lm}$. In factor analysis the corresponding statement is restricted.
4. **Your factor-analysis intuition holds in form** for relational matrices that have the same facet at both ends (article×article). There are four differences (section 2).

### 1. Two places where dimensions can fail to be orthogonal

In your note, "orthogonal" means a diagonal core matrix. Our model has a second kind of non-orthogonality:
- **In a core matrix:** an off-diagonal cell $Z^{(r)}_{kl} > 0$ is a community link.
- **In a factor matrix:** two columns of a non-negative factor matrix are orthogonal exactly when no entity loads on both. So mixed memberships make columns non-orthogonal.

Absorption moves non-orthogonality from the core matrix into the factor matrices. The RL-538 example showed this: the journal's loadings became v′ = Zv. The reconstruction fixes **how much** cross-dimension structure there is. It does not fix **where** it sits. That is the identification problem in one sentence.

### 2. The factor-analysis analogy

**Oblique factor analysis** models the covariance matrix of the observed variables as

$$\Sigma = \Lambda\,\Phi\,\Lambda^\top + \Psi.$$

- Λ holds the loadings (variables × factors).
- Φ is the factors' correlation matrix.
- Ψ is diagonal (unique variances).
- Orthogonal factors means Φ = I.

**Our same-facet case** is $\hat X = U Z U^\top$ (article×article), which has the same form: U corresponds to Λ, and Z to Φ.

**The trade is the same as ours.** A standard result in factor analysis: if Φ = S Sᵀ, then $\Lambda\Phi\Lambda^\top = (\Lambda S)(\Lambda S)^\top$. So correlated factors can always be rewritten as uncorrelated factors whose loadings overlap more (cross-loadings). Whether to report the oblique or the orthogonal version is a rotation choice that the data cannot make. This is the same identification limit as for our single-relation facets.

**Table 1.** Where the analogy holds and where it does not.

| | Factor analysis | Our model |
|---|---|---|
| Form | $\Lambda\Phi\Lambda^\top$ | $U Z U^\top$ (same-facet matrices only) |
| Allowed rewriting | any S with S Sᵀ = Φ | S must be non-negative. A link can be moved into the loadings, but mixed loadings cannot always be moved back into the core. Pure entities limit this, which is why GLOSSARY term 12 is built on them. |
| Restriction on the off-diagonal | Φ is a correlation matrix, so it must be positive semidefinite | Z is only non-negative (consequence in section 3) |
| Number of matrices | one covariance matrix | the same factor matrix enters several relational matrices. This is what makes the seesaw possible. |
| Matrices joining two facets (article×journal) | — | $Z_{kl} \ne Z_{lk}$ in general, and rows and columns refer to different facets' communities. The analogy is weak here, and a link can always be absorbed: V′ = V Zᵀ ≥ 0. |

**For the theory step:** "a community link = dimensions that are not orthogonal" is accurate at the model level. But the same non-orthogonality can always also be written as overlapping loadings, except where section 3 shows otherwise. I'll take this up in the theory step.

### 3. What "k–m and l–m linked, k–l not" means, and when the data can show it

**In the reconstruction of X_r:**
- An entity loading only on k and an entity loading only on l get $\hat x = Z_{kl} = 0$.
- Entities loading on m have reconstructed ties to both.
- So within X_r, m is the only route between k and l.

**The model does not imply a k–l link.** $Z_{kl}$ is a free parameter.

In factor analysis it is not free. A correlation matrix requires

$$\rho_{kl} \ge \rho_{km}\rho_{lm} - \sqrt{(1-\rho_{km}^2)(1-\rho_{lm}^2)}.$$

With $\rho_{km} = \rho_{lm} = 0.8$, this gives $\rho_{kl} \ge 0.64 - 0.36 = 0.28$. Our model can represent this configuration with no k–l link; factor analysis cannot.

**When the data can show it (same-facet matrices).** Absorption replaces U by a non-negative U′ and uses a diagonal core D. Then U′ D U′ᵀ is always positive semidefinite. So absorption is possible only if Z is positive semidefinite. With three communities and $Z_{kl} = 0$, the determinant of the core gives the condition

$$\frac{Z_{km}^2}{Z_{kk}Z_{mm}} + \frac{Z_{lm}^2}{Z_{ll}Z_{mm}} \;\le\; 1.$$

- Each fraction compares a link with the two within-community cells it joins. It does not change when columns are rescaled.
- A single link can be absorbed whenever its fraction is ≤ 1.
- So **two links that could each be absorbed alone cannot be absorbed together when the third link is absent.** Adding the k–l link makes absorption possible again.

**Table 2.** Constructed check: one same-facet matrix $X = U Z U^\top$. Setup and columns:
- Setup: three communities k, l, m; 20 pure entities each; diagonal masked as in production; noise-free.
- *Condition*: left-hand side of the inequality above (unit within-community cells).
- *Smallest eigenvalue of Z*: negative means not positive semidefinite.
- *Residual*: the best fit with a diagonal core (links absorbed), as a share of the matrix's squared norm, best of 6 starts. The yardstick is 0, because the truth itself is reproduced exactly with links in the core.

| Links planted | Condition | Smallest eigenvalue of Z | Residual with links absorbed |
|---|---|---|---|
| k–m 0.8 only | 0.64 (single link) | 0.20 | 9 × 10⁻¹⁴ |
| k–m, l–m 0.3 | 0.18 | 0.58 | 5 × 10⁻²² |
| k–m, l–m 0.6 | 0.72 | 0.15 | 1 × 10⁻¹¹ |
| k–m, l–m 0.8 | **1.28** | **−0.13** | **0.0031** |
| k–m, l–m, k–l 0.8 (closed triangle) | — | 0.20 | 3 × 10⁻⁹ |

**What Table 2 shows:**
- In same-facet matrices, an open configuration is identified only when it is strong. It is the **absence** of the k–l link that makes it visible.
- Weak links can all be absorbed. Our planted ρ 0.3 worlds give a condition of 0.18.
- Even when identified, the effect is small: 0.3 % of the squared norm, noise-free. Whether it shows in sparse data is a question for our data, not for the model.
- Matrices joining two facets can always absorb links. There, the only route to a link is the seesaw, across several matrices.

### 4. Leakage between community pairs

**Setup.**
- Two designs, both with noise-free constructed worlds and diagonal cores (links absorbed):
  - **Same-facet design:** X1 joins facet A to itself and carries the links; X2 joins A to C.
  - **Two-facet design:** X1 joins A to B and carries the links; X2 joins A to C; X3 joins B to D.
- Truth: 20 pure entities per community, plus 5 entities with loadings 0.5 / 0.5 on each community pair.
- β and the seesaw score are computed as in production: membership-weighted, columns matched to the truth, at least 10 attributed ties per pair.

**Table 3.** Seesaw score $s = \min(1-\beta_{X1}, \beta_{X2}-1)$ per community pair.
- Each cell gives {k, m} / {l, m} / {k, l}.
- **Bold** = a pair without a link.
- Yardstick: with no link all scores are ≤ 10⁻¹⁵.
- Magnitudes are not comparable with real fits (size, density, no noise). The comparison that matters is the leaked score against the linked score.

| Links planted (ρ) | Same-facet design | Two-facet design |
|---|---|---|
| none | 0 / 0 / 0 | 0 / 0 / 0 |
| k–m (0.3) | 0.085 / **0.016** / **0.016** | 0.153 / **0.029** / **0.029** |
| k–m (0.6) | 0.091 / **0.023** / **0.023** | 0.167 / **0.043** / **0.043** |
| k–m, l–m (0.3) | 0.086 / 0.086 / **0.015** | 0.157 / 0.157 / **0.069** |
| k–m, l–m (0.6) | 0.090 / 0.090 / **−0.012** | 0.172 / 0.172 / **0.082** |
| k–m, l–m, k–l (0.3) | 0.089 / 0.089 / 0.089 | 0.160 / 0.160 / 0.160 |
| k–m, l–m, k–l (0.6) | 0.101 / 0.101 / 0.101 | 0.184 / 0.184 / 0.184 * |

\* The first fit of this case stopped at a poor local solution (loss 0.297, {k, l} score 0). Refitted with 3 × 8 starts: loss 0.150, all three pairs 0.184.

**What Table 3 shows:**
- **A link spreads to the pairs that share one of its communities.** A single link k–m gives {k, l} and {l, m} 19–26 % of the linked pair's score.
- **The open configuration gives {k, l} part of the score:** 17 % in the same-facet design at ρ 0.3 (none at 0.6), and 44–48 % in the two-facet design. The closed configuration gives 100 %. In noise-free data, the linked pairs always score highest, and the open and closed configurations can be told apart by the {k, l} score.
- **With pure entities only, nothing leaks.** In X2, {k, l} then has fewer than 10 attributed ties, so it gets no score. Leakage needs truly mixed entities, which our planted worlds and real fits have (19–52 % mixed).
- **At production size the effect may be smaller.** In the existing link worlds the planted pairs are {0,1} and {2,3}, so every other pair shares one community with a link. There, the other pairs exceeded the no-link 95th percentile about as often as in no-link worlds (RL-527: 7 / 11 vs 6.0; 16 / 14 vs 16.0; 9 / 14 vs 8.9 / 9.7). Those worlds contain no open configuration, though.

### 5. What this changes

1. **A positive seesaw score for one pair can come from a link in a pair that shares one of its communities.** So a pair should be read together with the pairs that share a community with it. This applies to the {1, 2} result of the article×article approach. I'll check it in step 4 (2.3 and 2.6) on the saved scores, which needs no fits.
2. **The yardstick needs more configurations.** Planted worlds should contain single links, open configurations (two links sharing a community) and closed ones, all with mixed entities. That belongs to step 3. Making these worlds would need new fits.
3. **2.6 is unaffected.** The family-wise test asks whether there is any link at all; leakage changes only which pair a link is attributed to.
4. **The theory step will start from section 1:** a link and a mixed membership are two ways of writing the same non-orthogonality, separable only under the conditions in sections 3 and 4.

Code and results: `fit/model_level_joint_links.py`, `fit/results/model_level/` (RL-546).

## Proposed concepts

1. **Relative link strength** $Z_{kl}/\sqrt{Z_{kk}Z_{ll}}$. It compares a core-matrix cell with the two within-community cells it joins, and does not change when columns are rescaled. It would let us state the absorbability condition as "squared relative link strengths of k–m and l–m sum to at most 1".
2. **Rule for interpreting seesaw scores (a new measurement rule, so it needs your approval):** compare each pair's score with the scores of the pairs that share one of its communities, and attribute a link to a pair only if it clearly exceeds them. I'd calibrate the margin in the planted worlds of point 2 above before proposing a value.

## Latest output (11) (2026-12-10, reply to the owner's clarifications 1–4 on RL-546; RL-547)

Point 5 of your message is empty. Was something cut off?

## 1. How confident I am in the maths of sections 2 and 3

I have now checked every claim in the order we decided (SESSION_PROTOCOL §L item 7a): a numerical check on random numbers, then a SymPy identity check. The algebra holds. Four statements were imprecise or too general, and I correct them below.

**Table 1.** Claims of sections 2 and 3: check and result.
- *Check*: SymPy = symbolic identity; random = random numbers, with the count of cases that agree.
- *Status*: holds / corrected.

| Claim | Check | Result | Status |
|---|---|---|---|
| $\Lambda\Phi\Lambda^\top = (\Lambda S)(\Lambda S)^\top$ when $\Phi = SS^\top$ | algebra | identity | holds |
| "Whether to report oblique or orthogonal factors is a choice the data cannot make" | — | True for **exploratory** factor analysis. In **confirmatory** factor analysis, fixing some loadings to zero identifies Φ. That is the counterpart of our pure entities. | corrected |
| "S must be non-negative" | — | The requirement is $U' = US \ge 0$. S ≥ 0 is enough. It is also necessary when every community has at least one pure entity. | corrected |
| Table 1 of my last reply: "a link can be moved into the loadings" | — | Always true only for matrices joining two facets. In same-facet matrices it holds only under the condition of section 3. My section 2 contradicted my section 3. | corrected |
| Factor-analysis bound $\rho_{kl} \ge \rho_{km}\rho_{lm} - \sqrt{(1-\rho_{km}^2)(1-\rho_{lm}^2)}$; 0.28 at 0.8 / 0.8 | SymPy | roots of the determinant match; 0.28 | holds |
| Determinant of the core with $Z_{kl} = 0$ is $abc - a y^2 - b x^2$ | SymPy | identity | holds |
| Positive semidefinite ⇔ $x^2/(ac) + y^2/(bc) \le 1$ | random, 200,000 cores | 200,000 / 200,000 | holds |
| $UZU^\top$ positive semidefinite ⇔ Z positive semidefinite, for U ≥ 0 with independent columns | random, 3,000 cases (K 2–5) | 3,000 / 3,000 | holds, for the **symmetric part** of Z, (Z + Zᵀ)/2. I had left that implicit. |
| When the condition holds, the open configuration can be absorbed | SymPy: an explicit non-negative S with $SS^\top = Z$ | identity | holds. So with 3 communities the condition is **necessary and sufficient**. |
| "Adding the k–l link makes absorption possible again" | fit, one case | shown only for equal strengths 0.8 | corrected: shown for one case only, not in general |
| Same arguments with the diagonal masked (as in production) | fit, one case | residual 0.0031 when not positive semidefinite | numerical support only. The proof covers the full matrix. |

## 2. "Possible": in which sense? And what "semidefinite" means

**Three questions need to be kept apart.**
1. **Existence.** Is there a description with a diagonal core and mixed memberships that reproduces X_r exactly? This is what "absorption is possible" meant.
2. **Choice.** Does the fit choose that description? This depends on the start, the optimiser and the other relational matrices, so it is an empirical question. At K 4 our planted fits did absorb a ρ 0.3 link (RL-538, Table 1, row 1).
3. **Detection.** If a fit absorbs a link that cannot be absorbed exactly, its residual grows. Whether that is visible in sparse, noisy data is also an empirical question.

**What follows from question 1:**
- **If such a description exists,** X_r alone cannot tell a community link from mixed memberships. The link cannot be observed from that matrix.
- **If it does not exist,** the link can be observed in principle: a fit that absorbs it pays with a residual.

So "absorption is possible only if Z is positive semidefinite" answers question 1. When Z is not positive semidefinite, the link is identified in that matrix. It is then observable in principle, but questions 2 and 3 are still open.

**Positive semidefinite, defined.** A symmetric matrix A is positive semidefinite if $y^\top A y \ge 0$ for every vector y. Equivalently, all its eigenvalues are ≥ 0.

Worked example:

$$A = \begin{pmatrix} 1 & \rho \\ \rho & 1 \end{pmatrix},\quad y = (1, -1):\quad y^\top A y = 1 - 2\rho + 1 = 2 - 2\rho.$$

The eigenvalues are 1 + ρ and 1 − ρ. So A is positive semidefinite exactly when ρ ≤ 1, i.e. when the link is no stronger than the within-community cells.

**Why it matters, geometrically.**
- A matrix whose cells are overlaps (inner products) of vectors is always positive semidefinite.
- The absorbed description writes every reconstructed article×article value as such an overlap: $\hat x_{ij} = \sum_k u'_{ik}\,d_k\,u'_{jk}$. That is the overlap of the two articles' rescaled membership vectors.
- With no k–l link, the k and l vectors do not overlap, so they point in perpendicular directions.
- The m vector must overlap with the k vector by x and with the l vector by y.
- By Pythagoras, a vector's squared length is at least the sum of its squared projections on two perpendicular directions. That gives $c \ge x^2/a + y^2/b$, which is the condition.
- Example: a = b = c = 1 and x = y = 0.8. The m vector would need squared length at least 1.28, but its own within-community value is 1. So no such vectors exist.

This argument needs the same factor matrix at both ends. For matrices joining two facets there is no such restriction: Z can always be moved into the column facet's loadings.

## 3. Leak: what I meant, and a proper definition

You are right. I used "leak", "leakage", "open configuration" and "closed configuration" without defining them or asking first. I withdraw them from the text and propose them properly below.

**Absorption** (GLOSSARY term 8) happens **in the fit**: the fit reconstructs the observed values a link generated through mixed memberships instead of an off-diagonal core-matrix cell. That matches your recollection.

**What I called leakage happens after the fit, in our measure.**
- β (term 9) splits each cell's observed and reconstructed values over community pairs, using weights from both ends' membership profiles:

$$w_{ij}\{k,l\} = p_{ik}\,q_{jl} + p_{il}\,q_{jk}.$$

- A cell can be under-reconstructed because of a link in pair {k, m}.
- If one of its ends also has a k loading and the other an l loading, part of that under-reconstruction is attributed to {k, l}.

**Worked example** (ρ 0.3, link k–m, absorbed):
- Entity j truly loads only on m. After absorption, its profile becomes (0.23, 0, 0.77) for (k, l, m).
- Entity i is truly mixed: (0.5, 0.5, 0).
- The observed value of cell (i, j) contains a part due to the k–m link. A fit that absorbs the link under-reconstructs this cell, because absorbing costs accuracy in the other relational matrices.
- This cell's weight on {k, l} is $0.5 \cdot 0 + 0.5 \cdot 0.23 = 0.115$.

So 11.5 % of this cell's under-reconstruction is attributed to {k, l}, although k and l have no link. This is a property of the attribution in term 6, not a process in the model.

## 4. Relative link strength: how confident, and checked

**Checked with SymPy.**
- **Same-facet matrices (article×article):** $Z_{kl}/\sqrt{Z_{kk}Z_{ll}}$ does not change when columns are rescaled. Confirmed.
- **Matrices joining two facets:** my claim was **wrong**. Rescaling the row facet's columns by c and the column facet's by d multiplies the measure by $\sqrt{c_l d_k/(c_k d_l)}$. What does stay unchanged there is the geometric mean over both directions, $\sqrt{Z_{kl}Z_{lk}/(Z_{kk}Z_{ll})}$ (SymPy, confirmed).

This matters for us because column scales are not determined by the fit (CLAUDE.md §4.3, ticket 79).

**Two limits of logic, not of algebra:**
- Our real fits have diagonal cores, so the measure is 0 there. It describes a core that **contains** links: a planted truth, or a hypothetical core with links put back. It is not an instrument for real fits.
- Its use is to state the identification condition scale-free. That condition holds only for same-facet matrices: with 3 communities and one pair unlinked, the squared values must sum to at most 1. With more communities, the rescaled core must be positive semidefinite (necessary), and I have shown sufficiency only for the 3-community open configuration. It would also describe planted link strengths scale-free.

**Which checking mechanism.** The numerical and SymPy checks are done. I do not propose Lean or triangulation now:
- These are standard linear-algebra facts (determinants, overlap matrices), and §L item 7a reserves Lean for central, unpublished claims.
- Triangulation would fit a later argument that mixes levels, such as "this configuration is identified in our data", if it ever becomes part of the thesis argument.

Corrections are recorded at RL-546, the checks as RL-547 (`fit/model_level_checks_rl547.py`), with a design-doc note.

## Proposed concepts

1. **Relative link strength.** For same-facet matrices, $Z_{kl}/\sqrt{Z_{kk}Z_{ll}}$ on the symmetric part of Z. For matrices joining two facets, $\sqrt{Z_{kl}Z_{lk}/(Z_{kk}Z_{ll})}$. Defined only for cores that contain links (planted truth or a hypothetical core), not for real fits.
2. **Open and closed configuration** (of three communities k, l, m). Open: two community links share one community (k–m and l–m) and the third pair (k–l) has none. Closed: all three pairs are linked.
3. **Attribution spillover.** A departure of β from 1, and so a seesaw score, in a community pair without a link, caused by a link in another pair through the membership-weighted attribution of term 6. It can be identified only where the truth is known (planted worlds).
   - **Spillover ratio (a new measure):** the seesaw score of an unlinked pair divided by the score of the linked pair that shares a community with it, in planted worlds.
   - The rule I proposed last time (compare each pair with the pairs sharing a community) would be calibrated on this ratio. It waits on this concept.

## Latest output (12) (2026-12-10, reply to the owner's points 1–2 on spillover and the proposed concepts; RL-548)

## 1. Which cell, in which matrix

**Setting.** I use the two-facet design of RL-546 (Table 3) with a single k–m link, ρ 0.3:
- X1 joins facet A to facet B and carries the link.
- X2 joins A to C; X3 joins B to D.
- Truth: pure entities, plus truly mixed ones.
- The fit uses diagonal cores, so the link is absorbed.

I took the numbers below from that fit, not from a formula.

**The cell** is cell (i, j) of **X1**:
- i is an entity of facet A that is truly mixed: 0.5 on k, 0.5 on l.
- j is an entity of facet B that is truly pure on m.

**Table 1.** The cell and its partner cell in X3.
- *Observed / reconstructed*: values in the normalised relational matrices.
- *Without the link*: the same cell in the world without a link.

| Cell | Observed | Without the link | Reconstructed | Reconstructed ÷ observed |
|---|---|---|---|---|
| X1 (i, j): A truly 0.5 k / 0.5 l, B truly pure m | 0.0036 | 0 | 0.0024 | 0.66 (under-reconstructed) |
| X3 (j, h): the same B entity j, with a D entity h truly pure on k | 0 | 0 | 0.0025 | over-reconstructed |

**Why X1 (i, j) is under-reconstructed.**
- The whole observed value comes from the link: i's k half is tied to m through $Z_{km}$.
- The fit absorbs the link only partly. Pure-m entities of A and B got a k share of 0.089, and pure-k entities got an m share of 0.089.
- These loadings also enter X2 and X3, where they create values the data do not have (second row of Table 1).
- So the fit compromises: X1 is under-reconstructed and X3 over-reconstructed. That is the seesaw.

**How β attributes this cell.**
- Fitted profiles (k, l, m): i = (0.478, 0.475, 0.047); j = (0.089, 0, 0.911).
- Weights of the cell:
  - {k, m}: 0.440
  - {l, m}: 0.433
  - {k, l}: 0.042
  - within k: 0.043
  - within m: 0.043

  Together they sum to 1.
- So 44 % of the under-reconstruction goes to the linked pair {k, m}, and **43 % to {l, m}, which has no link.** The reason: i is truly mixed on k and l, and the attribution cannot tell which part of i's profile produced the value.

**Correction of my last reply.** Its worked example (j's k share 0.23, weight on {k, l} 0.115) used the exact formula for absorption within one matrix, not the fit's compromise. The fit gives 0.089 and 0.042. And in this cell, most of the misattributed share goes to {l, m}, not {k, l}.

## 2. Does this need knowing in advance whether a link exists?

I agree with the core of your concern. It helps to separate what we compute from what we conclude.

**Table 2.** Steps from a fit to a conclusion.
- *Needs to know whether a link exists?*: whether the step can be done on real fits without such knowledge.

| Step | Needs to know whether a link exists? | Based on |
|---|---|---|
| Compute weights w, β, seesaw scores | no | fitted profiles, observed and reconstructed values |
| Describe the fit: "the reconstruction under-represents cells whose ends' profiles combine k and l" | no | the same |
| Interpret: "there is a community link between k and l" | **yes**: how the measure behaves with and without links | planted worlds, or model-level results |
| Interpret: "this pair's score comes from a link in another pair" | **yes**: the truth | planted worlds only |

So your concern applies to the two interpretation steps, and it is serious. Our own record shows planted worlds failing as a yardstick: in the author-facet approach, authors with few ties came out far more mixed in the worlds than in the real fits (RL-537).

**Three ways to depend less on planted worlds:**
1. **Model-level results.** These hold for any data, given the model's form. Example: the spillover in Table 1 needs an entity whose fitted profile combines two communities. Such results say what *can* happen, not what *did* happen in our data.
2. **A description of the attribution on real fits that needs no truth.** From the weights alone, we can measure how much of a pair's attributed values comes from cells that also carry weight on pairs sharing one of its communities. In the cell above the split is 0.44 / 0.43 / 0.04. This limits how far two pairs' scores can be confused, whatever the truth is. It would be a new measure, so I'll define it properly together with the spillover concept, for your approval.
3. **Planted worlds checked against features of the real data** (step 3 of our order). This narrows the external-validity gap but does not close it. Results that rest on such worlds should be stated conditionally: "if our data were generated as in these worlds, then …".

**For the {1, 2} result:**
- It stays exploratory.
- Spillover adds a second limit. Even a clearly positive score would locate a link only up to the pairs that share a community with {1, 2}, unless point 2 above shows that their attributions hardly overlap.

## Proposed concepts

1. **Relative link strength:** approved. It is now GLOSSARY term 22, in the two forms of RL-547 (same-facet and two-facet).
2. **Open / closed community triad:** your wording. It is now GLOSSARY term 23, with your note that it is borrowed for brevity and implies nothing from triads of entities.
3. **Attribution spillover and the spillover ratio:** not approved. I'll elaborate them in a separate reply, as you suggested, together with the truth-free description in point 2. The reply will cover what each one would show at the research level, and whether at the theory level.

Recorded as RL-548, in a design-doc note and in ROLLING_NOTES "Latest output (12)"; committed and pushed.

## Latest output (13) (2026-12-10, reply to the owner's questions A1–A4 and B; RL-549)

## A1. "Two-facet design"

Two kinds of relational matrix (as in GLOSSARY 22):
- A **same-facet matrix** has the same facet in rows and columns, e.g. article×article. Its reconstruction uses one factor matrix on both sides: $\hat X = U Z U^\top$.
- A **two-facet matrix** has different facets in rows and columns, e.g. child×article: $\hat X = U^{(a)} Z V^{(b)\top}$.

The "two-facet design" and "same-facet design" are the two constructed worlds of RL-546. They are named after the kind of matrix that carries the link.

**Table 1.** The two constructed worlds of RL-546.
- Facets A, B, C and D are abstract entity types, not our real facets.
- *Link in*: the matrix whose true core has the off-diagonal cell(s).
- *Facets also in another matrix*: facets of the linked matrix that enter a second matrix.

| Design | Matrices | Link in | Facets also in another matrix |
|---|---|---|---|
| Same-facet | X1 = A×A (diagonal masked); X2 = A×C | X1 | A (in X2) |
| Two-facet | X1 = A×B; X2 = A×C; X3 = B×D | X1 | A (in X2), B (in X3) |

Both worlds have K = 3 communities k, l, m and 20 pure entities per community in each facet. The "mixed truth" adds 5 entities split 0.5 / 0.5 per community pair, so 75 entities per facet. The data have no noise.

## A2. How the link is imposed

**Through data construction.** I build the observed matrix from a true model and fit it afterwards. I do not add off-diagonal values to the fitted core at the start.
- In RL-546, $X_1 = U_\text{true} Z_\text{true} V_\text{true}^\top$. Here $Z_\text{true}$ has 1 on the diagonal and $Z_{km} = Z_{mk} = \rho$ for each planted link. X2 and X3 use an identity core.
- Every matrix is scaled to Frobenius norm 1.

**The fit in RL-546 is forced to have diagonal cores.** This was deliberate: I wanted to see what β and the seesaw do *when* the link is absorbed.
- So those results say what absorption does to our measures.
- They do not say whether a fit with a free core would absorb.

(The comment at the top of the script said that experiment 1 also fits a free core. It does not; I corrected the comment.)

**In the production planted worlds** (RL-503, `fit/planted_offdiag.py`) the link is also imposed through the data:
- One relational matrix gets a true core cell sized so that the expected tie weight of block (k, l) is $\rho\sqrt{\text{block}(k,k)\cdot\text{block}(l,l)}$.
- Counts are then drawn from the true model (Poisson).
- The fit starts from the production start with **free** cores. There, the fit decides between a core cell and mixed memberships.

## A3. The non-negativity claim: was it checked?

**The claim** is in GLOSSARY E15 (RL-517). Suppose a link in matrix $X_r$ is moved into the loadings of a facet that also enters a second matrix $X_{r'}$. Then $X_{r'}$ stays unchanged only if its core gets a **negative** cell, which the model forbids. So the move costs fit elsewhere, and that cost is the seesaw.

**What had been checked before today:**
- a K = 2 example, cell by cell (RL-519);
- the exception "the same mixing in every facet", numerically to 1e-16.

The general claim had **not** been proven. I did that now.

**Precise statement.**
- *Setting:* facet A enters $X_r$ (A×B) and $X_{r'}$ (A×C). The core of $X_{r'}$ is diagonal and positive, $D$.
- *Condition:* every community has at least one pure entity in each facet.
- *Rewrite:* new loadings $U_A' = U_A S$ and $U_C' = U_C T$, and a new core $Z'$ for $X_{r'}$, such that every reconstructed value of $X_{r'}$ stays the same.

**Proof in three steps.**

1. **Pure entities force S and T to be non-negative.** A pure entity's row is $e_k$ (scaled), so its new row is row k of S. Non-negative loadings therefore need $S \ge 0$, and likewise $T \ge 0$. Pure rows also make $U_A$ and $U_C$ full column rank.

2. **Unchanged values give a matrix equation.** $U_A S Z' T^\top U_C^\top = U_A D U_C^\top$, and full column rank cancels the factor matrices:
$$S\,Z'\,T^\top = D \quad\Longrightarrow\quad S^{-1} = Z'\,T^\top D^{-1} \;\ge\; 0 .$$

3. **Only relabelling survives.** A non-negative matrix has a non-negative inverse only if it is *monomial*: each row and each column has exactly one non-zero cell, so it only relabels and rescales communities. This is a known result: Berman & Plemmons (1994), *Nonnegative Matrices in the Mathematical Sciences*, p. 2; earlier Plemmons & Cline (1972), *Proc. AMS*.

So S cannot mix A's memberships. The link of $X_r$ can only move into B. If B also enters a matrix with a diagonal core (X3 in Table 1), the same argument rules B out too.

**Conclusion.** When both facets of the linked matrix also enter matrices with diagonal cores, exact absorption is impossible, so the fit must compromise.

**Checks run today** (scratch script, seconds):
- *Numerical:* 147,425 random non-negative invertible matrices, K = 2–5. "Inverse non-negative" and "monomial" agree in all of them.
- *SymPy, K = 2:*
$$\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1} = \frac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}.$$
  If the determinant is positive, the inverse is non-negative only if b = c = 0. If it is negative, only if a = d = 0, which is a swap.
- *Model level:* the two-facet design (link k–m, ρ 0.3, diagonal cores) does not reach zero loss (0.0179). Single-relation facets in RL-503 absorb at no cost.

**What the claim does not cover.**
1. **Without pure entities** in some community, $U S \ge 0$ is possible with negative cells in S. Then exact absorption can exist (E15 failure 1).
2. **If $X_{r'}$ has links of its own**, S need not be monomial (E15 failure 1: the same mixing M in every facet).
3. **It is about exact rewriting only.** It says absorption *costs*, not how much. A small cost can hide in noise; for entities with few ties it is small (E15 failure 2).
4. **It settles only the first of our three questions:** whether an absorbed description exists. It does not say whether the fit chooses it or whether we can detect it.

I've added these conditions to GLOSSARY E15 as a dated note.

**Further checking.** Lean is not needed for the lemma, which is published. Our corollary is the three steps above. I can formalise it in the Lean pilot if you want it machine-checked; I don't think its length calls for that.

## A4. Attribution, and "within k"

**Attribution** is how β assigns each cell of a relational matrix to community pairs. It is computed from the fit, not estimated statistically. For cell (i, j) of $X_r$:
- $p_i$ is the row entity's weighted membership shares (GLOSSARY 14).
- $q_j$ is the column entity's shares.
- The weight of an unordered pair $\{k,l\}$ with $k \ne l$ is
$$w_{ij}\{k,l\} = p_{ik}\,q_{jl} + p_{il}\,q_{jk}.$$
- The weight of a **within pair** $\{k,k\}$ ("within k": both ends taken as in community k) is
$$w_{ij}\{k,k\} = p_{ik}\,q_{jk}.$$
- Over all pairs, within pairs included, a cell's weights sum to 1.

The ratio for pair {k, l} is then
$$\beta_r\{k,l\} = \frac{\sum_{ij} w_{ij}\{k,l\}\,\hat x_{ij}}{\sum_{ij} w_{ij}\{k,l\}\,x_{ij}} .$$

**Table 2.** The weights of the X1 cell (i, j) from my last reply.
- Shares are (k, l, m): $p_i$ = (0.478, 0.475, 0.047), $q_j$ = (0.089, 0, 0.911).
- *Observed / reconstructed part*: the weight times the cell's observed value (0.0036) or reconstructed value (0.0024).

| Pair | Arithmetic | Weight | Observed part | Reconstructed part |
|---|---|---|---|---|
| {k,m} | 0.478·0.911 + 0.047·0.089 | 0.440 | 0.00158 | 0.00106 |
| {l,m} | 0.475·0.911 + 0.047·0 | 0.433 | 0.00156 | 0.00104 |
| {k,l} | 0.478·0 + 0.475·0.089 | 0.042 | 0.00015 | 0.00010 |
| {k,k} | 0.478·0.089 | 0.043 | 0.00015 | 0.00010 |
| {m,m} | 0.047·0.911 | 0.043 | 0.00015 | 0.00010 |
| {l,l} | 0.475·0 | 0 | 0 | 0 |

**What this is and is not** (already recorded in GLOSSARY 6 after the external review, RL-510/512): a membership-weighted attribution, **not** the model's own split of the value.
- The model splits $\hat x_{ij}$ as $\sum_{kl} u_{ik} Z_{kl} v_{jl}$. With a diagonal core, all of it sits in within blocks.
- The attribution instead says which community pairs the cell's two ends combine.
- That is why it can give 43 % of this cell to {l, m}, a pair with no link and no core cell.
- p and q also come from the same fit that they are used to judge.

## B. Planted worlds: can we judge how good they are?

I agree with the distinction. The two lines of work need planted worlds differently:

**Table 3.** What each line of work needs from planted worlds.

| Line of work | Needs | Depends on how realistic the planted worlds are? |
|---|---|---|
| This article: describing the fit | β and seesaw as descriptions of under-/over-reconstruction | no |
| This article: a noise yardstick (are departures larger than in a world without links?) | no-link worlds | **yes**: the world must reproduce the real data in the respects that drive β |
| This article: "this is a community link" | link worlds | **yes**, more strongly |
| Separate research on the mechanism (seesaw, spillover) | model-level results | no: they hold for the model, for any data |

**What the literature offers.** No tool certifies that a planted world is good. The tools can **refute** a world in a stated respect, or show that a conclusion **survives** across several worlds. I checked these sources today.

**Table 4.** Literature tools for judging simulated or planted data.

| Tool | Source | What it does | Fit to our case |
|---|---|---|---|
| Posterior predictive check | Gelman, Meng & Stern (1996), *Statistica Sinica* | Draw replicate data from the fitted model; compare chosen statistics of the replicates with the observed data | Direct: our fitted-truth worlds are replicates drawn from a fitted model |
| Goodness of fit for network models | Hunter, Goodreau & Handcock (2008), *JASA* | Simulate networks from the fitted model; compare degree distributions, shared partners and path lengths with the observed network | Their lesson: a model can match what it was fitted to and fail elsewhere (several common models fitted poorly on shared partners) |
| Plasmode simulation | Vaughan et al. (2009) coined the term; Franklin et al. (2014), *CSDA* | Data built from real data, with a known truth inserted by the investigator | Our fitted-truth worlds with planted links are plasmodes. Weakness: the inserted truth is the investigator's choice |
| General vs specific utility | Snoke et al. (2018), *JRSS A* | General: can a classifier tell synthetic from real data? Specific: does a given analysis give the same result? | Ours is specific utility: does β behave in the world as in the real data? They found specific and general utility can disagree |
| Simulation-study design (ADEMP) | Morris, White & Crowther (2019), *Stat. Med.* | State the data-generating mechanisms explicitly and vary them | The standard defence is robustness across several mechanisms |
| Planted truth vs real data | Peel, Larremore & Clauset (2017), *Sci. Adv.* | Planted communities are ground truth only in synthetic networks; no method is best for every task | Limits what any benchmark result transfers to real data |

**Where this leaves us.**
- The features that decide β and the seesaw are unobserved: how many entities are mixed, how mixed, and whether links exist. Checks can only use their observable consequences.
- So "the world passed our checks" means "not refuted on these statistics". It does not mean "realistic".
- Our record already shows both failure and dependence on the world:
  - **RL-537** refuted a feature: authors with few ties came out far more mixed in the worlds than in the real fits.
  - **RL-503:** recovery at article×article ρ 0.3 was 0.15 ± 0.09 with fitted truth and 0.84 ± 0.07 with synthetic truth. That is a difference of 0.69 in recovery ratio, about 6 times its standard error (0.11). This is close to the effect of doubling the link strength in the fitted-truth worlds (ρ 0.3 → 0.6: 0.15 → 0.93).

So I agree with your conclusion for the **interpretive** claims ("a link", "spillover"): without a way to judge the worlds, they stay conditional. It does not apply to β and the seesaw as descriptions, or to the model-level results.

**What I'd propose for the article.** These are not decided and need your approval; none needs a fit.
1. **Observable checks of the fitted-truth worlds**, in the spirit of posterior predictive checks. Compare world data with the real data on statistics we can see:
   - tie counts per entity in each matrix;
   - the share of entities with ties in only one matrix;
   - density per matrix.

   These can be computed from the saved world data in a quick scratch analysis.
2. **Truth-free comparison of fits.** Place the real fit's β and seesaw values inside the range from its no-link worlds' fits. A value outside that range means "a link, or a world that is wrong in some respect". Check 1 narrows the second possibility; it never removes it.
3. **Reporting rule.** Make link claims only where fitted-truth and synthetic-truth worlds agree and the world passes check 1. State them conditionally. Otherwise write "link evidence not established", which is where {1, 2} is now.

## Proposed concepts

None. I use the literature terms "posterior predictive check", "plasmode" and "specific utility" with the meanings in Table 4, but they are not adopted as our terms. If you want a name for the fitted-truth worlds, "plasmode" is the established one.

Recorded as RL-549 in the RUN_LOG, the design doc, GLOSSARY E15 and ROLLING_NOTES "Latest output (13)"; committed and pushed.

Should I next design proposals 1–2 of part B in detail, or first elaborate attribution spillover (still pending from RL-548)?

## Latest output (14) (2026-12-10, reply to A1, A3.1–A3.3 and the research-level value of planted worlds; RL-550)

## A1 and A3.1: two language rules, now recorded

1. **"Relational matrix" means a matrix joining two different facets** unless stated otherwise. A matrix with the same facet in rows and columns (article×article) is always called a *same-facet relational matrix*.
2. **Different relational matrices are written $X_{r_1}, X_{r_2}, \dots$**, never $X_r$ and $X_{r'}$. The prime is kept for a *changed version* of the same object, as in $U_A' = U_A S$ below. Seesaw comparisons are now written $(X_{r_1} \to X_{r_2}, \{k,l\})$.

Both are added to SESSION_PROTOCOL §L item 5, to GLOSSARY, and to my standing notes.

## A3.2: Has the proof been checked anywhere?

The parts differ:

**Table 1.** What has been checked in the proof of the E15 claim (RL-549).

| Part | Checked by | Status |
|---|---|---|
| Lemma: a non-negative matrix with a non-negative inverse is monomial | literature (Berman & Plemmons 1994; Plemmons & Cline 1972); 147,425 random matrices, K 2–5; SymPy for K = 2 | published and checked numerically. I confirmed the citation through a secondary source and the 1972 paper's abstract; I did not read the book page |
| Steps 1–3 (pure entities ⇒ S ≥ 0; cancelling the factor matrices; applying the lemma) | only my own derivation | **not checked independently** |

**Re-reading the steps now, I found a gap.** I assumed that any alternative description has loadings of the form $U_A' = U_A S$.
- This holds, but it needs an argument. $X_{r_2}$'s reconstruction has rank K, so its column space is the column space of $U_A$. Any exact alternative must have the same column space, so $U_A' = U_A S$ with S invertible. The rank of the product forces this, so no extra assumption is needed; but the step was missing from my write-up.
- I also stated "pure entity" as exact zeros on other communities. Our fits clamp loadings at 1e-7, so on real fits the theorem holds only approximately.

**About my earlier judgement on Lean.** I said Lean was not needed. By our checking order (SESSION_PROTOCOL §L 7a), Lean is for *central, unpublished, purely mathematical* claims. The corollary is all three, since the seesaw interpretation rests on it. So that judgement was wrong. Only the lemma is published.
- The Lean pilot has Mathlib.
- I don't know whether Mathlib already contains the monomial lemma. If it doesn't, proving it in Lean for general K is real work, of the order of hours, with compile time on the login node.

## A3.3: Pure entities in the fit

Yes, cheaply. For each facet and community, count the entities whose weighted membership share on that community is at least a cutoff, e.g. 0.99, in the saved fits. Exact purity cannot be seen because of the 1e-7 clamp. This count would be a new measure, so it needs your approval first.

## What do planted worlds add at the research level?

The useful split is not "good vs bad worlds". It is **what kind of claim** a world supports. Some claims need the world to be realistic; others need only that the world is *possible*, meaning our data cannot rule it out.

**Table 2.** Uses of planted worlds for the seesaw / absorption questions.
- *Needs a realistic world?*: whether the claim transfers to our data only if the world resembles the real data-generating process.
- *Status*: what our record already has.

| Use | Claim it supports | Needs a realistic world? | Status |
|---|---|---|---|
| 1. Code check | the pipeline recovers a known truth when the truth is easy | no | done (code-check worlds) |
| 2. Demonstrating a failure | "the fit *can* turn a planted link into mixed memberships, so a diagonal fitted core does not show that no link exists" | no: one world that our data cannot rule out is enough | done: RL-503, where article×article links at ρ 0.1 were never recovered and single-relation facets never recovered links |
| 3. The mechanism under real estimation | what noise, sparsity, the optimiser and the regularisers add to the exact algebra of the model-level results | direction of effects: weakly; sizes: yes | partly (RL-503, RL-527) |
| 4. Power | "a link of strength ρ would be detected with probability x" | yes, for the numbers | gives numbers only *under the world's assumptions* |
| 5. Noise yardstick (no-link worlds) | "this β departure is larger than without links" | **yes, most strongly** | weak: see below |
| 6. Interpretation | "this real score is a link" or "this is spillover" | yes | not established |

**Why use 5 is the weakest.**
- Fitted-truth worlds take their memberships from the real fit. That fit has diagonal cores, so if real links were absorbed, those worlds already carry the mixed memberships the absorption produced.
- A no-link world built this way can therefore reproduce the real seesaw *without* a link. Comparing the real score with it is then biased towards "no difference".
- This is the circularity we noted earlier.
- The world type also matters a lot: RL-503 recovery at ρ 0.3 was 0.15 (fitted truth) vs 0.84 (synthetic truth), a difference of 0.69, about 6 standard errors.

**So, at the research level, planted worlds add two things that do not depend on their realism:**
- **Use 2.** Demonstrations that the method *can* fail in a stated way. Together with the model-level proof, this supports the article's central caution: the absence of fitted links is not evidence that there are no links.
- **Use 3 (direction only).** Effects that hold in every world type we tried. Their direction can be reported, but not their size.

Everything that turns a real score into a statement about our data (uses 4–6) rests on realism that we cannot measure. Observable checks can refute a world but never confirm it. I agree with you on that part.

**Two ways around it, so that uses 4–6 do not rest on one world.** Both are proposals and not decided.
1. **A noise yardstick without a planted world.**
   - Refit the real data from several starts, and on resampled real data (articles drawn with replacement). The spread of β and seesaw across these refits is the measure's noise on our data.
   - This assumes only that articles are exchangeable. It does not assume a generative model.
   - It answers "is this departure larger than noise?", not "is it a link?".
   - It needs fits, which you would submit.
2. **Report over a family of worlds, not one.** Accept a claim about our data only if it holds in every world type our data cannot rule out (fitted truth, synthetic truth, different shares of mixed entities). This replaces "is the world good?", which we cannot answer, with "does the conclusion depend on which world is right?", which we can. If it depends, the article says so.

**What this would mean for the article.**
- β and the seesaw are reported as descriptions, with a resampling noise yardstick (proposal 1).
- Planted worlds are used for uses 2 and 3: what the method can miss, and in which direction.
- The no-link worlds would no longer serve as the null for real scores.
- Link claims are made only if they hold across the family (proposal 2). Otherwise the article reports "link evidence not established".

## Proposed concepts

None.

Recorded as RL-550 in RUN_LOG, SESSION_PROTOCOL §L, GLOSSARY, the design doc and ROLLING_NOTES "Latest output (14)"; committed and pushed.

Is this research-level framing of planted worlds (uses 2–3 kept, uses 4–6 conditional, proposals 1–2) the direction you want, before I design anything in detail?

Should I try to formalise the E15 corollary in the Lean pilot? First I would check whether Mathlib already has the lemma; it may take a few hours of work and compile time on the login node.

## Latest output (15) (2026-12-10, reply to A3.2 Lean, literature, A3.3.1–A3.3.3; RL-551)

## A3.2: The Lean proof

**Mathlib does not contain the lemma.** Its "monomial" results are about polynomials.

**Proven in Lean** (file `fullscale_pipeline/m1/fit/lean/AnchorsStayPure.lean`). The proof uses no `sorry` and only Lean's three standard axioms. It compiles in about 12 s once Mathlib's files are cached.

**Table 1.** Theorems proven.

| Theorem | Statement |
|---|---|
| `row_at_most_one` | If $SM = 1$ for square non-negative real matrices S and M, each row of S has at most one non-zero cell |
| `rows_distinct_columns` | Two different rows of such an S cannot have their single non-zero cell in the same column |
| `anchors_stay_pure` | The main step, stated below |

**The main step.** Take a relational matrix $X_{r_2} = U_A\,\mathrm{diag}(d)\,U_C^\top$ with every $d_k > 0$, where every community has a pure entity in facet A and in facet C. Then *any* exact non-negative alternative $U_A' Z' U_C'^\top$ of the same reconstruction keeps each pure A-entity pure: its new row has at most one non-zero cell.

**This form needs no rank argument,** so the gap I reported last time no longer arises.
- The proof reads the equation only at the cells joining pure A-entities to pure C-entities. There it becomes $SM = \mathrm{diag}(e)$, where S holds the new rows of the pure A-entities.
- The lemma then applies.
- It also makes no assumption about the alternative: purity is forced, not imposed.

**Not formalised: the last, combinatorial step.**
- Pure A-entities and pure B-entities each stay on a single column, and different communities stay on different columns, by `rows_distinct_columns`.
- So a cell of $X_{r_1}$ between a pure-k A-entity and a pure-m B-entity would be zero under any diagonal core. With a link it is positive, which is a contradiction.
- I can formalise this too, at an estimated 30–60 minutes.

## A3.2: The literature

Yes: the mathematical core is known, and in a stronger form. I checked these sources at the level of abstracts and secondary summaries, not full theorem statements.

**Table 2.** Literature results related to the claim.

| Result | Source | What it says | Relation to our claim |
|---|---|---|---|
| Monomial-inverse lemma | Berman & Plemmons (1994); Plemmons & Cline (1972) | a non-negative matrix with a non-negative inverse only relabels and rescales | our lemma; published |
| NMF uniqueness when both factors are "separable" or "sufficiently scattered" | Donoho & Stodden (2003, NIPS); Laurberg et al. (2008, *Comput. Intell. Neurosci.*); Huang, Sidiropoulos & Swami (2014, *IEEE TSP*); review: Fu, Huang, Sidiropoulos & Ma (2019, *IEEE SPM*) | $X = WH$ is unique up to relabelling and rescaling if both factors satisfy the condition. Separable means the factor contains a scaled identity among its rows, i.e. pure entities. Sufficiently scattered is weaker | $X_{r_2} = U_A(DU_C^\top)$ is an NMF, and pure entities in every community of A and C make both factors separable. So **the whole** $U_A$ is pinned up to relabelling, not only its pure rows. `anchors_stay_pure` is a weaker special case |
| Identifiability of tri-factorisation | Saha, Barbarino & Gillis (2025, arXiv preprint; I found no peer-reviewed version) | $U_1 G U_2^\top$ with a non-identity core is never identifiable without conditions; with separability or sufficient scattering it can be | confirms E13 (in a single matrix, a link and mixing are interchangeable). Identifiability returns only if purity is *imposed on the estimate*, which our fits do not do |
| Mixed-membership blockmodel | Mao, Sarkar & Chakrabarti (2021, *JASA*) | with at least one pure node per community, $\Theta B \Theta^\top$ is identifiable | the same-facet analogue. It holds within descriptions *with* pure nodes; the absorbed description, with all entities mixed, lies outside that class |

**What is left as ours.**
- The application, as a short corollary: in a *collective* tri-factorisation with one core matrix per relational matrix, a relational matrix with a diagonal core pins the loadings of its two facets. So a link in another relational matrix that shares those facets cannot be absorbed exactly.
- I found no source that states this for collective tri-factorisation. My search was limited, so I would not claim it as new.

**Consequences.**
1. In the method note we can **cite the NMF uniqueness theorem** for the main step, and keep our proof and the Lean file as a check.
2. The **sufficiently scattered** condition is weaker than "a pure entity in every community". It may describe our fits better than near-pure counts (A3.3). I'd read up on how to check it before proposing anything.
3. These are **exact** results. Laurberg et al. (2008) also address noise, which I have not yet read.
4. The theorem needs the *other* matrix to have a **diagonal core in the truth**. For real data that is an assumption, not something we know.

## A3.3.1: Refits on real data are not needed

You are right, and my proposal was redundant. We already have the fits:
- **Stage 2, K 4:** 10 hold-out groups × 5 seeds = 50 fits per approach. The seesaw scores are already computed for all of them. For example, RL-536 reports one seesaw comparison as "positive in 72 % of fits".
- **Stage 4:** 100 seeds per approach, as decided.

What these fits measure:
- **Seeds** measure how much β and the seesaw vary with the starting point of the fit.
- **Hold-out groups** add a mild change to the data itself: a different set of cells is hidden in each group.

The spread across these fits is the noise yardstick. I withdraw "refits".

## A3.3.2: No resampling

Agreed; I withdraw it. Drawing articles with replacement duplicates articles together with all their ties. That changes entity degrees and the overlap of ties across matrices, which are exactly the things β depends on.

**What follows.** We have no yardstick for variation that comes from sampling the data, only for variation over seeds and hidden cells. There are two ways to state this in the article:
- **(a)** as a limitation; or
- **(b)** by treating the Psychology data set as the whole population studied, not as a sample. Then the remaining uncertainty is the model's and the optimiser's, and seeds plus hold-out groups measure exactly that.

This is your choice.

## A3.3.3: What "link claims" means

**First, a correction of my last reply.** I said the no-link worlds should no longer serve as the null for real scores. That still stands. But they keep a role that does not need realism, which I can now state precisely.

**A no-link world can act as a *defeater*.** Suppose there is a world that our data cannot rule out, that has no link, and whose fits reproduce the real score. Then the real score does not require a link. This is the same logic as showing that the method can fail (use 2 in my last reply), and it needs only that the world is *possible*.
- A defeater can only **block** a claim. No number of worlds can **confirm** one.
- So "established" can only mean "not explained without a link by any world type we tried".

**Table 3.** Kinds of link claim the article could make.
- *Example*: how the claim would read in the article.
- *Defeated by*: the kind of world whose fits, if they reproduce the real observation, block the claim.
- *Can it be made?*: given what the model-level proof and the planted worlds already show.

| Kind of claim | Example | Defeated by | Can it be made? |
|---|---|---|---|
| 1. A link exists behind one seesaw comparison | "a community link between 1 and 2 underlies (article×article → article×affiliation, {1, 2})" | any no-link world of a type not ruled out | yes, through the three steps below |
| 2. There are no links | "the communities of our data are not linked" | — | **never.** Links can be absorbed (RL-503, E15), so a diagonal fitted core is no evidence. The most we can say is a detection limit: "a link of strength ≥ ρ* in matrix X would show as a seesaw in every world type tried" |
| 3. A pattern of links | "links join social with semantic matrices"; "an open triad 1–3, 2–3" | worlds with fewer links: e.g. one link whose spillover reproduces the scores of the other pairs | only if each link in it passes claim 1, and worlds with a single link cannot reproduce the rest |
| 4. How strong a link is | "relative link strength 0.3" | — | not from our fits. The real cores are diagonal, so there is no core cell to read. Inferring a size from the seesaw would need realistic worlds |
| 5. A score is spillover, not a link of its own | "{2, 3} is positive only because of the link in {1, 3}" | — | not as a positive claim. It can appear only as a defeater of claim 1 for {2, 3} |

**The three steps for a claim of kind 1, for one seesaw comparison:**
1. **Stable.** The real score is positive across the 50 fits, with its median above the seed and hold-out spread. The effect size and the yardstick are both reported.
2. **Not defeated.** In every world type that passes the observable checks (RL-549, proposal 1), the fits of the no-link worlds stay below the real score. Spillover worlds count too: worlds whose link sits in a pair sharing a community with this one.
3. **Reproducible with a link.** At least one link-world type gives scores of the real size. If none does, the score is reported as "unexplained", neither link nor no-link.

**Wording in the article:**
- If all three steps pass: "the seesaw (…) is not explained without a community link by any world type we tried".
- If step 1 or step 2 fails: "link evidence not established".
- The family of world types and the observable checks are reported alongside, so readers can judge the "possible" part themselves.

**Where {1, 2} stands.** The real score of article×article → article×affiliation {1, 2} lies above all 50 no-link worlds of the fitted-truth type (RL-513), but only just: the real median is 0.071 against a world maximum of 0.065 and a world median of −0.021. It is also high in all 10 hold-out groups (group medians 0.042–0.105). Counted over all 84 seesaw comparisons, the result is not significant (p 0.16 raw, 0.77 scaled; RL-527). Still open:
- step 1 with the yardstick stated;
- the synthetic-truth type and spillover worlds (step 2);
- the observable checks that decide which world types count;
- the question of 84 seesaw comparisons (your point 2.6), still pending.

So today {1, 2} is a candidate, not an established claim.

## Proposed concepts

None. "Separable" and "sufficiently scattered" are literature terms, used with the meanings in Table 2 and not adopted as ours.

Recorded as RL-551 in RUN_LOG, GLOSSARY E15, the design doc and ROLLING_NOTES "Latest output (15)"; the Lean file is in the repository. Committed and pushed.

Should I formalise the last combinatorial step in Lean (estimated 30–60 minutes)?

## Latest output (16) (2026-12-10, reply on further Lean and the defeater wording; RL-552)

## 1. Is more Lean needed?

**No, not for the remaining step.** It is two lines of linear algebra once either of these is available:
- the literature theorem (NMF uniqueness with separable factors on both sides), or
- our own Lean theorem (pure entities stay pure).

Using the literature theorem, it goes like this. Suppose:
- the two matrices sharing facets with $X_{r_1}$ pin their loadings: $U_A' = U_A \Pi_A \Lambda_A$ and $U_B' = U_B \Pi_B \Lambda_B$, where Π is a relabelling of communities and Λ a positive diagonal rescaling;
- an alternative core $Z_1'$ reproduces $X_{r_1}$ exactly.

Then

$$U_A \Pi_A \Lambda_A Z_1' \Lambda_B \Pi_B^\top U_B^\top = U_A Z_1 U_B^\top \;\Longrightarrow\; Z_1' = \Lambda_A^{-1}\Pi_A^\top\, Z_1\, \Pi_B \Lambda_B^{-1} .$$

The second step holds because pure entities give $U_A$ and $U_B$ full column rank, so they can be cancelled.

So $Z_1'$ is the true core with its communities relabelled and rescaled. A link puts two non-zero cells in one row of $Z_1$ ($Z_{kk}$ and $Z_{km}$). Relabelling and rescaling keep two non-zero cells in that row, so $Z_1'$ cannot be diagonal. An exact absorbed description does not exist.

**What does need checking is my reading of the literature theorem.** I know its conditions (rank, the exact meaning of "separable", "essentially unique") only from abstracts and summaries. Reading the theorem in the review by Fu, Huang, Sidiropoulos & Ma (2019) is a better use of effort than more Lean. Our Lean theorem already makes the chain independent of that reading: the pure-entity rows are all the last step uses.

**Claims that are *not* covered by the literature, and matter more:**

**Table 1.** Open claims and how they could be checked.

| Claim | Why it matters | Covered by the literature? | How it could be checked |
|---|---|---|---|
| a. How large the cost of absorption is in an approximate fit (the size of the seesaw) | it is what we actually measure; the exact theorems say only "not zero" | no; robustness results exist for separable NMF, but not for this cost | derive a bound first; then numerical checks; Lean only if the bound is central |
| b. Entities that are nearly but not exactly pure (fits clamp at 1e-7; real entities are rarely pure) | the theorem's condition holds only approximately in our fits | partly (the "sufficiently scattered" condition relaxes purity) | read that condition and whether it can be checked on a fit |
| c. Same-facet matrices: absorption needs the symmetric part of Z to be positive semidefinite (RL-546/547) | covers article×article | the algebra is standard (congruence); I found no source for this application | SymPy and numerical checks done (RL-547); Lean possible, but low priority |
| d. Properties of our measures (β, attribution weights, seesaw) | the article's measurements | no: they are our own construction | partly done: e.g. the weights sum to 1 by construction; how they behave under absorption is model-level work (RL-546) |

## A3.3.3: Better wording than "defeater"

You are right on both points.

1. **"The real score does not require a link" says nothing about whether our data contain one.** A no-link world that reproduces the score shows that the score *cannot distinguish* link from no link under that world type. It is not evidence for a link, and not evidence against one.
2. **"Defeated" suggests the claim was shown false.** It was not; the evidence was only shown to be *uninformative*.

**Proposed wording** (not decided). The central notion is whether a real score **discriminates** between link and no link under a given world type.

**Table 2.** Proposed outcome wordings for one seesaw comparison, per world type T.
- *Condition*: what the fits of planted worlds of type T show.
- The threshold "reach" (e.g. at least 5 % of no-link fits reach or exceed the real median score) is a choice for you to make.

| Condition | Proposed wording | What it says about our data |
|---|---|---|
| no-link fits of type T reach the real score | "under T, the score is **reproducible without a link**" | nothing either way: the score does not discriminate under T |
| no-link fits of type T stay below it; link fits of type T reach it | "under T, the score is **evidence for a link**" | conditional on T being right |
| neither no-link nor link fits of type T reach it | "under T, the score is **not explained**" | T misses something about the data |

**Across world types:**
- "Evidence for a link under every world type tried" replaces "established".
- If the score is reproducible without a link under at least one world type that our data cannot rule out, the article says: **"the score does not discriminate between a link and no link"**. This replaces "link evidence not established".
- Neither wording ever reads as "there is no link". As before, absence can only be stated as a detection limit: "a link of strength ≥ ρ* would have produced a score not reproducible without a link under every world type tried".

The column "Defeated by" in my last Table 3 becomes "**Not discriminating when reproduced by**".

## Proposed concepts

1. **Reproducible without a link (under world type T):** the fits of no-link worlds of type T reach the real score. The threshold is to be decided.
2. **Discriminates / does not discriminate between a link and no link:** whether a real score is reproducible without a link under any world type that our data cannot rule out.

Both need your approval. They replace "defeater", "defeated" and "established", which I withdraw.

Recorded as RL-552 in RUN_LOG, the design doc and ROLLING_NOTES "Latest output (16)"; committed and pushed.

Do you approve the two proposed concepts, and which threshold should "reach" use (e.g. at least 5 % of no-link fits at or above the real median score)?

## Latest output (17) (2026-12-10, literature at theorem level; A3.3.3 revisited; RL-553)

## 1. The literature, read at the level of the theorems

This time I read the theorem statements and proofs in the full texts of three papers:
- Fu, Huang, Sidiropoulos & Ma (2019), the review that states the Huang et al. (2014) theorem;
- Saha, Barbarino & Gillis (2025, arXiv 2505.12713);
- Mao, Sarkar & Chakrabarti (2021, arXiv version 1709.00407).

I also searched for work on coupled or collective tri-factorisation.

**Result: nothing contradicts our chain, and every step is either in the literature or a short consequence of it.** One distinction runs through all of it: what an identifiability theorem assumes about the *alternative* description.

**Table 1.** Our claims against the theorems.
- *Assumes about the alternative*: whether the theorem considers every alternative non-negative description, or only alternatives that themselves have pure entities or other constraints.

| Our claim | Closest theorem | Assumes about the alternative | Agreement |
|---|---|---|---|
| E13: in a single two-facet matrix, a link and mixed memberships give the same fit | Saha et al. (2025), §4: tri-factorisation "can never be identifiable", via the same identity $U_1 G U_2^\top = U_1 I (U_2 G^\top)^\top$ | — | **identical** |
| Pure entities alone do not rule out absorption within a single matrix | Saha et al. Theorem 4.1: with pure entities in both factors, the tri-factorisation is unique *among alternatives that also have pure entities*. Theorem 4.2: unique among alternatives with minimal core volume (smallest $\lvert\det G\rvert$, factor columns summing to 1) | **constrained**: purity or minimal volume is required of the alternative | **agrees.** The absorbed description has no pure entities and is excluded only by assumption. Our fits impose no such constraint, so the absorbed description remains available, as RL-503 found for single-relation facets |
| Same-facet analogue (article×article) | Mao et al. Theorem 2.1 (mixed-membership blockmodel): identifiable with a pure node per community and a full-rank core | **constrained**: the proof assumes the alternative also has pure nodes and memberships summing to 1 | **agrees**, for the same reason |
| E15 core step: a matrix with a diagonal core pins its facets' loadings | Huang et al. (2014), as stated in Fu et al. (2019): if both factors are "sufficiently scattered", *any* exact non-negative factorisation of the same size equals the truth up to relabelling and rescaling. Pure entities in every community imply sufficient scattering (Saha et al. 2025, §2) | **none**: every alternative is covered | **agrees**, and it is stronger than our Lean theorem: it pins the whole factor matrix, not just the pure rows |
| E15 last step: a linked matrix sharing two pinned facets cannot have a diagonal core | the two lines of my last reply | — | follows directly |
| E15 as a whole: in a *collective* tri-factorisation, links in one matrix cannot be absorbed exactly when its facets are pinned by matrices with diagonal cores | **none found.** Saha et al. (2025) write that no identifiability results for tri-factorisation existed before theirs. A July 2026 preprint on sparsity-based identifiability (arXiv 2607.27507) treats single real-valued matrices. A coupled tensor literature exists, but for a different model | — | apparently not in the literature, but it is a two-step consequence of Huang et al. (2014) |

**What this means for us.**
1. **We can cite.** For single matrices, cite Saha et al. (2025). For the pinning step, cite Huang et al. (2014) via the statement in Fu et al. (2019). Our collective corollary can then be stated with its two-line proof, with the Lean file as an independent check of the step it uses.
2. **The literature separates two kinds of uniqueness,** and our record should too:
   - (a) "unique once we *require* the description to have pure entities", which the single-matrix theorems give;
   - (b) "unique among *all* non-negative descriptions", which the coupled step gives.

   Our fits impose no requirement, so only (b) bears on whether a fit can absorb a link.
3. **All these results are for exact fits.** Saha et al. state that robustness to noise is left for further research. So claim (a) of my last Table 1, the *size* of the seesaw in an approximate fit, is not covered anywhere. It remains the main open mathematical question.
4. **Citation reading:** I have not read Huang et al. (2014) itself, only its statement in the review, two of whose authors (Huang, Sidiropoulos) wrote the original. I read Laurberg et al. (2008) only through the review's summary.

**On the effort level.** It was not needed for this reading. If we take on claim (a), deriving a bound on the size of the seesaw, I would suggest switching to a higher effort for that step, because it is new mathematics and errors there would be costly.

## 2. Revisiting A3.3.3 in the light of point 1

The literature changes one thing and confirms the rest:
- **New: single-relation facets.** For pairs whose absorption runs through a single-relation facet, "the score does not discriminate between a link and no link" now holds **in principle**, not only empirically under some world type: link and mixing are the same fit, by Saha et al.'s identity, which is our E13. The article can state this as a theorem-backed limit, with no planted world needed.
- **Confirmed: coupled matrices.** For pairs whose facets are pinned through matrices with diagonal cores, discrimination is possible in principle for exact fits (Huang et al. plus the two lines). Whether it happens in our noisy, approximate fits is exactly what the world-type wording handles. So the proposals of RL-552 stand ("reproducible without a link (under world type T)"; "discriminates / does not discriminate"), as does the open threshold.

## Proposed concepts

None new. "Separable" (pure entities in every community) and "sufficiently scattered" are used as defined in the literature and are not adopted as our terms. The two RL-552 proposals are still awaiting your decision.

Recorded as RL-553 in RUN_LOG, GLOSSARY E15, the design doc and ROLLING_NOTES "Latest output (17)"; committed and pushed.

Do you approve the two RL-552 concepts with the single-relation-facet addition above, and which threshold should "reach" use?

## Latest output (18) (2026-12-10, reference file, derived claims proven, "reach" explained; RL-554)

## 1. Documentation on git

There is a new reference file, `plans/ticket107_layer2/identifiability_results.md`. It holds every mathematical claim about telling a community link apart from mixed memberships. For each claim it gives:
- the statement in the wording we now use;
- its status: **literature**, **derived** (our proof) or **open**;
- the source, with theorem numbers and how I read it (full text, or via a review);
- the proof, for derived claims;
- the checks run (Lean, SymPy, numerical) and the RUN_LOG records.

It also defines the literature terms (separable, sufficiently scattered, essentially unique, monomial) and states what is not covered. Separable and sufficiently scattered are now also GLOSSARY terms 24 and 25, marked as literature terms. The layer-2 README points to the file.

## 2. Derived claims: proofs and checks

The file separates what the literature proves from what we derive from it. Each derived claim now has a proof and a check:

**Table 1.** Derived claims.
- *Check*: Lean = machine-checked proof (no `sorry`; only Lean's three standard axioms).

| # | Claim | Check |
|---|---|---|
| R4 | A relational matrix with a positive diagonal core keeps every pure entity of its two facets pure, in *every* exact alternative description | **Lean** `anchors_stay_pure` (done earlier, RL-551) |
| R5 | **Collective, two-facet:** a link in $X_{r_1}$ (A×B) cannot be absorbed exactly if A and B are pinned by $X_{r_2}$ (A×C) and $X_{r_3}$ (B×D) with diagonal cores and there is a pure entity for every community in all four facets | **Lean** `no_exact_absorption` (**new today**) |
| R6 | **Collective, same-facet:** the same for a linked same-facet matrix (article×article) whose facet also enters a matrix with a diagonal core. It uses only off-diagonal cells, so the masked diagonal does not matter | **Lean** `no_exact_absorption_same_facet` (**new today**) |
| R7 | A single same-facet matrix with an unmasked diagonal: exact absorption requires the core to be symmetric positive semidefinite. For K = 3 open triads the condition is necessary and sufficient | SymPy + numerical (RL-547) |
| R8 | Invariances of relative link strength | SymPy (RL-547) |

**Still open:**
- **R7′:** the single same-facet matrix *with a masked diagonal*. Only numerical results so far.
- **Approximate fits:** the *size* of the seesaw when the fit is not exact. Neither the literature nor our proofs cover it.

R6 is new as a stated result. At the model level it agrees with RL-546, where the same-facet design with a second matrix never reached zero loss.

## 3. What "reach" stands for, and why it is not a new concept

I used "reach" without defining it, which broke our rule. On checking the record, it is not needed: it is the counting step of a measure you already decided in **RL-528**, the per-comparison **empirical p**.

**Definition.** For a seesaw comparison $c = (X_{r_1} \to X_{r_2}, \{k,l\})$ and a world type T with N no-link worlds:

$$p_T(c) = \frac{1 + \#\{\text{no-link worlds } w \text{ of type } T : s_w(c) \ge s_\text{real}(c)\}}{N + 1}.$$

Here:
- $s_\text{real}(c)$ is the real score: the median over the 50 real fits.
- $s_w(c)$ is the score in the fit of world w.

"A no-link fit reaches the real score" just means $s_w(c) \ge s_\text{real}(c)$.

**At the model level: what generates the comparison distribution.**
- A world type T is a full generating procedure:
  - true factor matrices, taken from a real fit (fitted truth) or synthetic;
  - diagonal true cores (no link);
  - Poisson tie counts calibrated to the real tie counts;
  - then the whole production fit and the seesaw measurement.
- So $p_T(c)$ estimates how often T *together with our fitting pipeline* produces a seesaw at least as large as the real one.
- It is a property of world type T and the pipeline, not of the real data's truth.

Three properties matter:
1. **Resolution.** The smallest attainable value is $1/(N+1)$: 0.020 with 50 worlds, 0.091 with 10. With 10 worlds, a threshold of 0.05 can never be met (RL-536).
2. **Like with like.** At present the two sides are not computed the same way. The real score is a median over 50 fits (10 hold-out groups × 5 seeds); each world contributes a single fit. A median varies less than a single fit, so extreme real values become rarer than the world distribution implies. This probably makes p too large (conservative), but I have not shown that. A like-for-like version would give each world the same 50-fit design and take its median, which means about 50 times more world fits.
3. **Single-relation facets.** For comparisons where absorption runs through a single-relation facet, R1 already says the score cannot discriminate between a link and no link, whatever p is.

**At the research level: what p answers.**
- **Question:** "If our data had been generated like world type T, with no link, how often would our fit show a seesaw at least this large?"
- **Small $p_T(c)$:** the no-link version of T does not account for the score. That is the model-check interpretation you decided in RL-528. It is not evidence that a link exists, because T can be wrong in other ways. Hence the second and third steps (several world types; link worlds that reproduce the score).
- **Large $p_T(c)$:** the score is *reproducible without a link under T*, so it does not discriminate under T. That is not evidence that there is no link.
- **What p is not:** the probability that a link exists.

**The threshold $\alpha$** ("reproducible without a link under T" means $p_T(c) \ge \alpha$) cannot sensibly be chosen alone. With 84 comparisons per approach it is the multiple-comparison question of your point 2.6. RL-527 already ran a family-wise version, comparing the real scores with the maxima across worlds, and got p 0.16 raw and 0.77 scaled for {1, 2}.

I'd therefore take the threshold together with 2.6, which is next in our agreed order.

## Proposed concepts

1. **"Reach":** withdrawn. Use the decided empirical p (RL-528).
2. **Reproducible without a link (under world type T)** (revised from RL-552): $p_T(c) \ge \alpha$, with α to be decided with point 2.6.
3. **Discriminates / does not discriminate between a link and no link** (RL-552): unchanged. For single-relation facets, non-discrimination holds in principle (R1).
4. **Constrained vs unconstrained alternative** (wording, in the reference file): whether an identifiability theorem compares the truth only with alternatives that are themselves required to have pure entities (or minimal core volume), or with every non-negative alternative.

All four need your approval.

Recorded as RL-554 in RUN_LOG, the reference file, GLOSSARY 24/25, the design doc and ROLLING_NOTES "Latest output (18)". The Lean file has been updated. Committed and pushed.

Do you approve proposals 2–4, and shall we take the threshold α together with point 2.6 next?

## Latest output (19) (2026-12-10, proof status; seesaw vs absorption; reverse direction R10; RL-555)

## 1. Proofs

### 1.1 Are R4–R8 proven?

Yes, all of them are proven. They differ in how the proof was checked.

**Table 1.** How each derived result is proven and checked.
- *Check*: "Lean" = machine-checked, no `sorry`, standard axioms only. "SymPy" = symbolic algebra over general symbols. "Numerical" = random instances, which support a claim but do not prove it.

| # | Claim (short) | Proof | Check |
|---|---|---|---|
| R4 | pure entities stay pure | written proof (reference file §4.1) | Lean |
| R5 | collective, two-facet: a link cannot be absorbed exactly | written proof (§4.2) | Lean |
| R6 | collective, same-facet | written proof (§4.3) | Lean |
| R7 | single same-facet matrix, unmasked diagonal: absorption needs a positive semidefinite core; K = 3 open triad: iff condition | written proof (§4.4); the K = 3 iff by SymPy (determinant + an explicit non-negative factor) | SymPy; numerical (200,000 cores; 3,000 cases for the semidefinite step) |
| R8 | relative link strength unchanged by rescaling | symbolic identity | SymPy |

R7 and R8 are standard linear algebra. I don't propose Lean for them: under SESSION_PROTOCOL §L 7a, Lean is for central, unpublished claims, and R7 covers a situation we don't have (see 1.2).

### 1.2 Do we need R7′ and the size of the seesaw in approximate fits?

**R7′ (masked diagonal): not needed.** Our only same-facet matrix, article×article, is in approach 2. There, articles also enter child×article, article×affiliation and article×journal. So the result that applies is R6, which is proven in Lean, not R7′. R7′ would matter only for a same-facet matrix whose facet enters no other relational matrix, and we have none.

**Size of the seesaw in approximate fits: I recommend not starting this proof now.** There are three reasons.
1. **A bound on the seesaw score cannot exist without extra assumptions.** Take the planted worlds with a synthetic truth and a child×article link at ρ 0.6. The link was not kept in the core (RL-503). It also left no seesaw toward parent×child: 0 of 10 planted-pair scores were above the no-link 95th percentile (RL-504). Instead, the planted communities were lost (smallest matched cosine 0.24, against 0.76 at ρ 0). So a lower bound on the score cannot hold unless we also assume, for example, that communities are kept.
2. **What could be proven is narrower.** It is a lower bound on the extra loss of any description that carries no link: a quantitative R5. It would hold only under R5's assumptions about the truth: pure entities in every facet involved, and diagonal true cores elsewhere. We can no more check those assumptions on real data than we can check the realism of the planted worlds. So the bound would swap one untestable assumption for another.
3. **Its use is unclear.** The exact proof works only through the cells between pure entities. A quantitative version would probably get its size from those few cells. I expect, but haven't shown, that it would be small next to the Poisson noise of 2,136 articles.

The article doesn't need the bound as long as it makes no claim of the form "a link of strength ≥ ρ would have shown". The decided reading of the seesaw (RL-528) is a model check, and it makes no such claim. If you want a claim of that form, we need either this bound or planted-world power, and we should decide which before starting.

## 2. Seesaw and absorption

### 2.1 How are they related?

In our current definitions they are different kinds of things.
- **Absorption** (GLOSSARY 8) is an **interpretation**. It is a statement about the fit relative to the truth: values that a community link generated are carried by mixed memberships instead of an off-diagonal core cell. It has one direction: link → memberships.
- **The seesaw** (GLOSSARY 10) is a **measure** (the seesaw score) and a **measurement**. Its two ends are **two relational matrices**, not the core and the factor matrices. For a pair {k, l}, the score is positive when X_{r1} is under-reconstructed and X_{r2} is over-reconstructed for that pair (one end down, the other up):

$$s = \min\big(1 - \beta_{r_1}\{k,l\},\; \beta_{r_2}\{k,l\} - 1\big)$$

So absorption is not one of the seesaw's scenarios. The seesaw is one *possible trace* of absorption, and neither implies the other:
- **Absorption without a seesaw.** Absorption into a single-relation facet is exact and free, so nothing is left to see (R1). Absorption can also go unseen when communities are lost (RL-503, child×article).
- **A seesaw without absorption.** At every stationary point, offsets between relations exist at the level of entities (E14). No-link worlds give scores up to a pooled 95th percentile of 0.032 (RL-513).

The movement you describe, between the core and the factor matrices, is a separate thing. I'd call it an **exchange between core and memberships**. It has two directions:
- (i) **link → memberships:** absorption;
- (ii) **memberships → link:** the fit carries, through an off-diagonal core cell, values that the truth generated through mixed memberships. This has no name in the record yet. The planted-world measurement of it is called "false detection" (RL-503, ρ = 0). I propose a name at the end.

The word "seesaw" invites your reading, that something swings back and forth between core and memberships. If you prefer, we can rename the measurement (see the proposals at the end).

### 2.2 Have we inspected the opposite direction (memberships → link)?

Partly in the fits, and now also mathematically.

**Mathematics.** The two directions are not symmetric, and the asymmetry comes from non-negativity. This is the element you remembered.
- **Link → memberships** multiplies a factor matrix by the core, which is non-negative. It is always allowed in a single matrix:
  $$U\,Z\,V^\top = U\,I\,(VZ^\top)^\top \qquad (R1)$$
  Only the other relational matrices of the facet can stop it (R5, R6).
- **Memberships → link** needs the *inverse* of a mixing matrix. By the monomial lemma (R9), that inverse has a negative cell unless the mixing matrix is a mere relabelling. So it is possible only when the memberships can be "un-mixed" while staying non-negative.
- **New result, R10, proven in Lean** (`no_exact_spurious_link`): suppose a relational matrix's true core is diagonal and positive (no link), and both its facets have a pure entity for every community. Then every exact non-negative alternative has a core with at most one non-zero cell per row and per column. That is a diagonal core up to relabelling, so no exact alternative carries a link. It follows from R4 applied to both facets. It also follows from the literature (R3 together with R9).

**Worked example (K = 2, exact arithmetic).**
- Truth: two pure A-entities ($U_A = I$), a diagonal core $D = I$, and two mixed B-entities with rows (3/4, 1/4) and (1/4, 3/4).
- The data X therefore has rows (3/4, 1/4) and (1/4, 3/4).
- The alternative makes B pure ($U_B' = I$) and puts the mixing into the core:
  $$Z' = \begin{pmatrix}3/4 & 1/4\\ 1/4 & 3/4\end{pmatrix}$$
  It gives exactly the same X and carries a link of relative link strength 1/3.
- **Add pure B-entities (1, 0) and (0, 1):** no link is possible any more (R10). In this alternative the entity (1, 0) would need the row (3/2, −1/2), which has a negative cell.
- **Add only (1, 0):** a smaller, one-directional link is still possible. The core becomes rows (1, 1/4) and (0, 3/4), and the B-rows become (1, 0), (0, 1), (2/3, 1/3). I checked this numerically. So the condition needs a pure entity for every community.

**Collective model (identity).** Un-mixing a facet A, written $U_A = U_{A0}M$, changes the core of *every* relational matrix of A at once. Each core $Z^{(r)}$ becomes $MZ^{(r)}$. So an exact re-description in the reverse direction puts the same link pattern into all of A's relational matrices together, not into one. The exception is where the other facet of a matrix is a single-relation facet, which can take $M$ back into its memberships.

**Fits: what has been measured.**

**Table 2.** Evidence on the memberships → link direction in our fits.
- *Off-diagonal share*: share of a relational matrix's reconstructed tie weight that is carried by off-diagonal core cells.
- *Yardstick*: the noise reference used in the source.

| Setting (record) | What was measured | Result | Yardstick |
|---|---|---|---|
| Planted no-link worlds, fitted truth, so diagonal true cores and real mixed memberships (RL-503) | off-diagonal share of every relational matrix, all arms | 0.000 everywhere, with two exceptions: (i) single-relation relational matrices of fits started at the synthetic truth keep ≤ 0.04 (start residue; R1 gives no gradient to remove it); (ii) one dense world, child×article 0.34, with a planted community lost | in (ii), training loss 34–48 above the other worlds (1.4–2.0 %) |
| Real fits, K 4, full free cores (RL-513) | off-diagonal share | 0.0000 in every relational matrix | — |
| Real fits, started with off-diagonal cells at 50 % (RL-513) | where the cells end | they close again; loss +0.7 / +2.0 | seed-pair median 1.0 |
| Real fits, random starts (RL-513) | links left open | some, at loss +25 / +35 and lower held-out existence (−0.013 / −0.015) | ≈ 10× the seed-pair 95th percentile; 4–5 seed SDs |
| Real fits (RL-512) | derivative of the loss with respect to each off-diagonal core cell | positive in every fit | — |

**Interpretation.**
- The fit *can* reach descriptions that carry links (random starts, one dense planted world). Those descriptions had clearly higher loss, and the optimiser travels from link to memberships.
- In the real fits the cores are diagonal, so no fitted link exists that could be spurious. For the real data, the seesaw measurement therefore only has to be read in the absorption direction.

**Not inspected:**
- **Whether our real memberships could be un-mixed at equal loss.** That depends on whether our facets have (near-)pure entities. This is the near-pure entity count you have not yet approved (A3.3).
- **Single-relation facets.** There, both directions are exact whenever the facet's memberships are mixed. The diagonal cores there reflect the optimiser's choice, not the data (RL-503).

**Tension with proposals 2–4: none found.**
- Proposal 3 (discriminates / does not discriminate) fits R10: in single-relation facets neither direction is discriminated.
- Proposal 4 (constrained vs unconstrained alternative) is what R10 is about: it covers every non-negative alternative, so it applies to our fits.

The only tension is the word "seesaw" itself.

## Proposed concepts

1. **Exchange between core and memberships:** the fact that the same reconstructed values can be carried by off-diagonal core cells or by mixed memberships. It has two directions: absorption (link → memberships, GLOSSARY 8) and proposal 2.
2. **Spurious community link:** the fit carries, through an off-diagonal core cell, values that the truth generated through mixed memberships. Its planted-world measurement keeps the name "false detection".
3. **Optional rename** of "seesaw measurement / seesaw score" to **"opposite-offset measurement / score"** (X_{r1} under, X_{r2} over for the same pair). This avoids the reading "core ↔ memberships". Keep "seesaw" if you're happy with it as defined.

Recorded as RL-555:
- the reference file: R10 and its proof (§4.5), the worked example, and notes on R7′ and the size of the seesaw;
- the Lean file (5 theorems, standard axioms only);
- RUN_LOG, the design doc and ROLLING_NOTES "Latest output (19)".

Committed and pushed.

Do you approve proposals 1–3, and do you agree not to attempt the approximate-fit bound now?

## Latest output (20) (2026-12-11, literature names for RL-555 concepts; RL-556)

Yes for two of the three proposals; for the seesaw I found no literature name.

**Table 1.** Literature names for the concepts proposed in RL-555.
- *Read*: "full text" means I read the passage in the original. "Search only" means I saw the term in search results but did not read a source.
- *Fit*: how closely the literature's concept matches ours.

| Proposed concept (RL-555) | Literature name | Source | Read | Fit |
|---|---|---|---|---|
| 1. Exchange between core and memberships | **Lack of uniqueness of Tucker models**: "we can modify the core G without affecting the fit so long as we apply the inverse modification to the factor matrices". Off-diagonal core elements are called "interactions between … components". | Kolda & Bader (2009), *SIAM Review* 51(3), §4.3 | full text | exact. Our model is a matrix (two-way) Tucker model. |
| | **Rotational ambiguity**: the same freedom, under non-negativity | NMF / multivariate curve resolution literature | search only | exact. "Rotation" there means any invertible transformation, not only orthogonal ones. |
| 2. Spurious community link (memberships → link) | **Overestimated factor correlations**: "When nonzero cross-loadings are specified as zero, the correlation between factor indicators representing different factors is forced to go through their main factors only, usually leading to overestimated factor correlations" | Asparouhov & Muthén (2009), *Structural Equation Modeling* 16(3), p. 398 | full text | close. In factor analysis, $\Sigma = \Lambda\Phi\Lambda^\top + \Psi$ is the same-facet form of our model: cross-loadings correspond to mixed memberships, and factor correlations to community links. There the direction is *forced by a constraint* (cross-loadings fixed at 0). Ours is an unconstrained re-description (R10). |
| 3. Seesaw measurement | none found. The closest is **negative transfer** in collective matrix factorization: shared factors hurt the fit when the matrices do not share structure. | Lan, Wang & Huan (2016), UAI | search only (abstract) | weak. Negative transfer is an outcome (worse prediction). It is not our paired pattern of one relational matrix under-reconstructed and another over-reconstructed for the same community pair. |

**Recommendation.**
1. **Withdraw proposal 1.** Use "rotational ambiguity between the core and the factor matrices", citing Kolda & Bader (2009) for the identity. The ambiguity has two directions: link → memberships (absorption, GLOSSARY 8) and memberships → link.
2. **Withdraw proposal 2.**
   - At the model level, say "the memberships → link direction".
   - In the planted worlds, keep the existing "false detection".
   - Cite overestimated factor correlations as the factor-analysis counterpart, noting that there the direction is caused by a constraint.
   - A useful consequence of the analogy: which direction a description takes depends on which side is constrained. Our cores and memberships are both free, and the fits still end with diagonal cores (RL-513).
3. **Seesaw.** There is no literature name to adopt, so I'd keep "seesaw" as defined (GLOSSARY 10: its two ends are two relational matrices). The rename to "opposite-offset" would be a new coinage just the same, so I withdraw it unless you prefer it.

**A side finding, not checked yet.** Asparouhov & Muthén mention "modification indices". In structural equation modelling these are, as I understand it, based on the derivative of the fit with respect to a parameter fixed at zero. Our uncalibrated off-diagonal core gradient γ (RL-512) is of that kind. If you want, I'll verify the source and the definition before we use the name.

Recorded as RL-556: RUN_LOG, the reference file §2 (the two terms read in full text) and ROLLING_NOTES "Latest output (20)". Committed and pushed.

Do you agree to withdraw proposals 1–3 of RL-555 and use these wordings instead?

## Latest output (21) (2026-12-11, terms 26–27 decided; seesaw name candidates; RL-557)

**Decisions recorded** (GLOSSARY 26 and 27):
1. **Rotational ambiguity between the core and the factor matrices** replaces my proposal "exchange between core and memberships". It has two directions: link → memberships (absorption) and memberships → link.
2. **False between-community link** is the planted-world name for the memberships → link direction. It replaces "false detection" (RL-503).

## 3. The seesaw: what it measures

**A correction first.** The seesaw is about one community pair {k, l}, but its two sides are **two relational matrices**, not two communities.
- The pair is under-reconstructed in one relational matrix X_{r1} and over-reconstructed in another, X_{r2}.
- The two matrices share a facet.

**Example.** Take article×article as X_{r1} and article×affiliation as X_{r2}, with β = 0.84 and 1.08 for the pair {1, 2}. These are rounded from the real fits' means (RL-504: 0.835 and 1.076); the recorded mean score of 0.060 is the mean of per-fit scores:

$$s = \min(1 - 0.84,\; 1.08 - 1) = \min(0.16,\; 0.08) = 0.08$$

The score is computed pair by pair. At K = 4 there are 6 pairs, and approach 2 has 14 ordered pairs of relational matrices sharing a facet, so there are 84 comparisons.

**On "more communities".** The work with three communities was the open and closed community triads (GLOSSARY 23, RL-546–548). Those addressed a different question: whether a link can be absorbed *exactly* in a single article×article matrix (R7). They were not about the seesaw.

## Which known problem is the seesaw a case of?

**Under-identifiability is the wrong anchor.** It names the situation where the seesaw *cannot* appear.
- Where a link and mixed memberships are not distinguishable (single-relation facets, R1), absorption is free and leaves no seesaw.
- A seesaw can appear only where the other relational matrices of a facet make the link identifiable (R5, R6). It is the misfit the fit pays when it takes the link → memberships description anyway.

So the seesaw is a **misfit (residual) pattern**. Its interpretation is the link → memberships direction of rotational ambiguity (GLOSSARY 26).

**"Uncertainty" would also mislead.** The seesaw is a systematic misfit within one fit. In our records, uncertainty means variation across seeds or worlds, which is what the yardstick measures.

**Table 1.** Candidate names for the seesaw measurement.
- *Known problem*: the established problem the name would point to.
- *Source*: where the term is used, with year. I checked the bibliographic details and abstracts by web search; I did not read the full texts.

| Candidate | Known problem | Source | For | Against |
|---|---|---|---|---|
| **Cross-relation local misfit** (score: cross-relation local misfit score) | local fit / local misspecification in structural equation models: misfit pinpointed to one part of the model, not only global fit | Saris, Satorra & van der Veld (2009), *Structural Equation Modeling* 16(4), 561–582; Thoemmes, Rosseel & Textor (2018), *Psychological Methods* 23(1), 27–41 | standard name; says what is measured; presumes no cause, which fits the decided reading as a model check (RL-528) | in SEM, "local" means one parameter or one implied covariance; here it means one community pair in two relational matrices, so it needs one defining sentence |
| Opposite pair residuals | residuals (observed − reconstructed) | general | precise | generic; points to no specific known problem |
| Partial-identification trace | partial identification: a set of parameter values is consistent with the data | Manski (2003), *Partial Identification of Probability Distributions*, Springer | — | names the case where no seesaw occurs (see above); "partial identification" in econometrics is a different, set-valued notion |
| Negative transfer | shared factors make the fit worse when the matrices do not share structure | Lan, Wang & Huan (2016), UAI | from the collective-factorisation literature | names an outcome (worse prediction), not the paired pattern |

**My recommendation: "cross-relation local misfit".** Its interpretation sentence would read: "a possible trace of the link → memberships direction of rotational ambiguity".

**A side note from the same literature.** Saris et al. (2009) pinpoint local misspecification with modification indices together with the "expected parameter change". That is the counterpart of our off-diagonal core gradient γ (RL-512). It may matter if γ is ever calibrated.

## Proposed concepts

1. **Cross-relation local misfit** (candidate replacement for "seesaw"; not adopted, as you asked).

Recorded as RL-557: GLOSSARY 26–27, the reference file, RUN_LOG, the design doc and ROLLING_NOTES "Latest output (21)". Committed and pushed.

## Latest output (22) (2026-12-11, why rotational; structured seesaw entry draft; RL-558)

## 1. Why "rotational"?

The name is historical and comes from factor analysis. Read literally, it is inaccurate for us.

- **Where it comes from.** In factor analysis each factor is a coordinate axis in a K-dimensional space, and each variable is a point with its loadings as coordinates. Replacing a solution by an equally good one means choosing new axes for the same points. Thurstone (1935, *The Vectors of Mind*; 1947, *Multiple-Factor Analysis*) did this by turning the axes towards "simple structure":
  - an **orthogonal rotation** keeps the axes at right angles, so the factors stay uncorrelated;
  - an **oblique rotation** lets the axes lean towards each other, so the factors become correlated, which corresponds to off-diagonal cells in the factor correlation matrix.

  The word "rotation" was then kept for any invertible change of axes, including oblique ones. NMF and chemometrics inherited it ("rotational ambiguity").
- **What it is in our model.** Take a K × K invertible matrix T. Then

  $$U^{(a)}Z\,U^{(b)\top} = \big(U^{(a)}T\big)\big(T^{-1}Z\big)U^{(b)\top}$$

  is the same reconstruction with new community axes for facet a. Absorbing a link is a T that tilts the community axes towards each other, so it is an oblique change of axes, not a rotation.
- **Worked example** (the K = 2 example of R10). Facet B has two pure entities, with rows (1, 0) and (0, 1), and the core
  $$Z = \begin{pmatrix}3/4 & 1/4\\ 1/4 & 3/4\end{pmatrix}$$
  has a link. Absorbing the link replaces U_B by $U_B Z^\top$, so the two entities move to (3/4, 1/4) and (1/4, 3/4). The angle between them shrinks from 90° to 53° (cosine $\tfrac{3/16+3/16}{10/16} = 0.6$). The axes have been squeezed together, not turned rigidly.
- **Non-negativity matters here too.** When every community has a pure entity, any rigid rotation other than a relabelling gives some pure entity a negative coordinate. So in non-negative models with pure entities the ambiguity is never a literal rotation.

I recommend keeping the decided term and adding one sentence to GLOSSARY 26: "rotational" is the literature's word for any invertible change of community axes; for absorption the change is oblique. I've added that sentence, since it is a clarification and not a new concept.

## 2. The seesaw entry

You're right. Term 10 mixes definition, history, interpretation and dated corrections. It never says what *kind* of thing the seesaw is or what it is a property of.

There is also a source of confusion in our own records: "seesaw" has been used in two senses.
- **Measured misfit pattern.** In the glossary and in the measurements it means a measured misfit pattern between two relational matrices.
- **The link/mixing ambiguity itself.** Your RL-538 question used it for the ambiguity between a link and mixed memberships ("the seesaw for the leaf facets"). In single-relation facets the measured pattern cannot occur at all.

The draft below fixes the first sense. The second is now covered by GLOSSARY 26.

**Proposed entry structure** (to be applied to other entries too, if you approve):
1. **Status**: decided / proposed, by whom, when.
2. **Definition in plain words.**
3. **Class**: measure / measurement / observed pattern / interpretation / hypothesis / theorem / process.
4. **Property of what**: a fit, a community, an entity, a relational matrix, a community pair, …
5. **What it is not.**
6. **Model level**: notation, formula, why it can or cannot arise.
7. **Worked example**, made up (the glossary holds concepts only; results go to the records).
8. **Reading rule and yardstick.**
9. **Role by research stage.**
10. **Limits.**
11. **Records.**

---

**Draft — term 10, Seesaw** *(name under review; candidate "cross-relation local misfit", RL-557)*

**Status.** The measure and the measurement were decided 2026-12-05 (owner: "I agree with the proposed agenda"); the reading rule was decided 2026-12-09 (RL-528). The name is under review (RL-557).

**Definition.** In a fitted model, the seesaw is the following pattern for one pair of communities k and l:
- the model reconstructs too little tie weight between k and l in one relational matrix;
- it reconstructs too much in another relational matrix that shares a facet with the first.

**Class.**
- The seesaw is an **observed pattern of misfit**: a property of the fit's reconstruction compared with the data.
- The **seesaw score** is the measure of it.
- The **seesaw measurement** is the procedure that computes the score in the real fits and compares it with no-link worlds (term 21).
- That a community link was absorbed is a **hypothesis** about the cause, one of several possible causes. The process it would point to is **absorption** (term 8), the link → memberships direction of rotational ambiguity (term 26).
- The seesaw is not a theorem, not a process and not uncertainty. Uncertainty means variation across seeds or worlds, which is the yardstick, not the seesaw.

**Property of what.** It belongs to one fit and one **seesaw comparison** (X_{r1} → X_{r2}, {k, l}):
- an ordered pair of relational matrices that share a facet;
- an unordered community pair, in the fit's aligned numbering.

It is not a property of a single community, entity or relational matrix.

**Model level.**
- **Community pair reconstruction ratio** (term 9). Here p and q are the membership shares of the row and column entities, and the sums run over the loss cells of X_r:

  $$\beta_r\{k,l\} = \frac{\sum_{ij} w_{ij}\,\hat x_{ij}}{\sum_{ij} w_{ij}\,x_{ij}}, \qquad w_{ij} = p_{ik}q_{jl} + p_{il}q_{jk}$$

- **Seesaw score:**

  $$s = \min\big(1-\beta_{r_1}\{k,l\},\;\beta_{r_2}\{k,l\}-1\big)$$

  The score is positive only if the pair is under-reconstructed in X_{r1} and over-reconstructed in X_{r2}.
- **Why a seesaw can arise.** The shared facet's memberships enter both relational matrices. Suppose the fit carries a link of X_{r1} by mixing those memberships. The mixing also raises the reconstructed values between k and l in X_{r2}, where the data may have no such link (E14).
  - If the facets are pinned (pure entities, diagonal true cores elsewhere), exact absorption is impossible (R5, R6), so some misfit must appear.
  - That this misfit takes the form of a seesaw is possible, not necessary (E14).
- **When it cannot arise.** If the absorbing facet takes part in only one relational matrix, absorption is exact and free (R1), and nothing is left to see.

**Worked example (made up).** In one fit, take the pair {1, 2}, with X_{r1} = article×article and X_{r2} = article×affiliation.
- β_{r1} = 0.80: article×article reconstructs 80 % of the membership-weighted tie weight between communities 1 and 2.
- β_{r2} = 1.05: article×affiliation reconstructs 105 %.
- Then s = min(0.20, 0.05) = 0.05.

The smaller side limits the score. A large deficit with no excess elsewhere (β_{r2} ≈ 1) gives s ≈ 0. That pattern is a link the fit missed, not one it absorbed.

**Reading rule and yardstick** (decided, RL-528).
- The real score for a comparison is the median over the real fits.
- It is compared with the same comparison in no-link worlds generated from the fitted model with diagonal cores:
  $$p = \frac{1 + \#\{\text{worlds with } s_w \ge s_\text{real}\}}{N+1}$$
- Reading: this is a model check of "the fitted description without links is the whole truth".
  - **Small p:** a link, or structure outside the model, or differences in how the worlds were generated.
  - **Large p:** reproducible without a link under that world type. This is not evidence of no link.
- The threshold and the multiplicity (84 / 60 comparisons) are open (point 2.6).

**Role by research stage.**
- **Stages 0–2: no role.** The measurement was introduced after K₁ = K₂ = 4 had been chosen. Stage-2 K-4 fits serve as its real fits. The earlier decisions (diagonal cores accepted, no off-diagonal penalty, the K choice) would need revisiting only if a link were established, because an absorbed link also changes the memberships of the entities at its ends.
- **Stage 3 (approach comparison, final refit on all data):** the seesaw measurement is the instrument for reading the reported model's diagonal cores, for facets that enter several relational matrices. The article can say either "the model needs no between-community link here" or "a link is not excluded". It cannot say "there is no link".
  - Single-relation facets need other measurements: options A/B of RL-544, proposed, not decided.
  - In the author-facet approach the comparisons are not interpretable at present (RL-537).
- **Stage 4 (100 seeds per approach):** open whether the real score should be taken over the stage-4 seeds, and whether it differs between modes if seeds split into modes.

**Limits.**
- Blind to single-relation facets.
- Depends on attribution through soft memberships (sensitivity measurement RL-512).
- Has causes other than links (relation weighting, sparsity, the regularisers).
- The real median over many fits is compared with single world fits, so the comparison is not like-for-like (RL-554).

**Records.** E14; RUN_LOG RL-503, RL-504, RL-510–513, RL-527, RL-528; identifiability results R1, R5, R6.

---

Recorded as RL-558: RUN_LOG, the GLOSSARY 26 sentence and ROLLING_NOTES "Latest output (22)". The draft is not yet in the glossary. Committed and pushed.

Do you approve the entry structure and this draft for term 10? If so, which entries should I restructure next? I'd start with 8 (absorption), 9 (β) and 21 (measure / measurement / interpretation), which the seesaw entry relies on.

Sources: [Thurstone, The Vectors of Mind (secondary)](https://www.Wikipedia.org/wiki/The_Vectors_of_Mind); [Thurstone 1947 rotation to simple structure (Springer abstract)](https://link.springer.com/doi/10.1007/BF02289182).

## Latest output (23) (2026-12-11, term 10 restructured as pilot; RL-559)

Done. Term 10 in GLOSSARY.md is rewritten in the structure, as the pilot. Recorded as RL-559; committed and pushed.

**"Reading" again.** You're right. The rule was decided at RL-533, and I broke it in field 8 and in the stage-3 line. The field is now **"Interpretation rule and yardstick"**, matching GLOSSARY 21 (measure / measurement / interpretation), and the stage-3 line says "the instrument for interpreting the reported model's diagonal cores".

The rule was in my notes, but not in the one-line summary I check before writing. I've added it there, which I expect was the reason I missed it.

**Changes to the draft I showed you:**
- **Two conceptual points from the old text are kept.** The draft had dropped them.
  - Limits: at every stationary point, offsets between relational matrices exist with or without links (E14), so the score measures whether they *concentrate* on one community pair beyond the no-link worlds.
  - A new "Related" field: the relation-level counterpart, the soft closure ratio (E10).
- **The dated history is no longer in the entry.** It is in the RUN_LOG entries listed under "Records", and the previous text remains in git history.
- **"What it is not"** now also says that the seesaw is not the link/mixing ambiguity itself (term 26), which also exists where no seesaw can occur.

**The smaller glossary for the article submission** is recorded as a future task in the design doc. The structured backstage entries should make it easier: the article version can keep mainly the definition, class and model-level fields.

Next, unless you prefer otherwise: restructure terms 8 (absorption), 9 (β) and 21 (measure / measurement / interpretation) the same way, then return to the agreed order (2.general2 with the yardstick).

## Latest output (24) (2026-12-11, terms 8, 9, 21 restructured; RL-560)

Terms 8, 9 and 21 are restructured in GLOSSARY.md. A short "Entry structure" note before the notation note lists the fields and says which terms follow them so far (8, 9, 10, 21). Recorded as RL-560; committed and pushed.

**Choices worth checking:**
- **Term 8 (absorption): one field is adapted.** For real data, absorption is an interpretation, not a measure, so it has no interpretation rule of its own. I replaced that field with **"How it is established"**:
  - in planted worlds, measured: the planted link is not kept in the fitted core, and the entities at its ends are more mixed than in the truth;
  - in real data, only suggested: by a seesaw, or for single-relation facets by the measurements still proposed in RL-544.

  Its class is "a relation between a fit's description and the truth": an observed outcome in planted worlds, a hypothesis for real data.
- **Term 9 (β): measured values moved out.** The old text contained measured values: per-matrix totals of 0.987–1.007 on the real fits and up to 1.058 in planted worlds. Under your concepts-only rule these now live only in RL-510. The entry keeps the concept: the two forms of β agree at a stationary point of generalised KL.
- **Term 21: class vocabulary added.** It now also defines the class categories the entry structure uses: **observed pattern**, **hypothesis**, **theorem** and **process**, each with one example. These are the categories shown with the structure you approved, so I added them to term 21 instead of leaving them undefined. Say if you'd rather have them elsewhere.

I checked each new entry against its old text, and no conceptual point was dropped.

Next in the agreed order: 2.general2 with the yardstick (including the circularity question).

## Latest output (25) (2026-12-11, claims behind the restructured entries; RL-561)

See RUN_LOG RL-561: mapping of terms 8/9/10/21/26/27 to R1–R10 and the E14 stationarity claims; E14 (1),(2) exact only at an interior stationary point (clamp 1e-7, stopping rule); proposal: write them up as derived results with proofs in identifiability_results.md.

## Latest output (26) (2026-12-11, proofs file and glossary actualisation; RL-562)

See RUN_LOG RL-562. New `plans/ticket107_layer2/proofs_and_checks.md` (R1–R11, S1, S2, open item; anchors); identifiability_results.md now points to it; GLOSSARY E13–E15 and terms 7–10, 22, 25–27 updated and linked (E14 retitled "How can …"; stationarity exact only at an interior stationary point; child λ term ≈ 0.5 % via column norms; yardstick section: decided rule first). Check script `fit/model_level_checks_rl562.py`. Next in the agreed order: 2.general2 with the yardstick (incl. circularity question).

## Latest output (27) (2026-12-11, review point 2.general2 with the yardstick; RL-563)

## 2.general2 — how the seesaw measurement works, why it needs planted worlds, and how good its yardstick is

### Short answer
- **What we look for.** We cannot observe an absorbed link (GLOSSARY 8) in real data, because it is a hypothesis about the data. What we can observe is a possible trace of it: the **seesaw** (GLOSSARY 10). A seesaw means one community pair is under-reconstructed in one relational matrix and over-reconstructed in another matrix that shares a facet with the first.
- **Why planted worlds.** In real data we do not know whether a link exists, and the seesaw score is not zero without links. So we need worlds where we built the truth ourselves. These worlds do three jobs:
  1. they give the score's no-link reference (the yardstick);
  2. they show that a planted link does raise the score (sensitivity);
  3. they show that some other cause, such as bridging entities, does not raise it (specificity).
- **The yardstick is an exploratory model check, not a calibrated test.** It is fairly precise: 50 worlds, smallest possible p = 1/51. Its validity, however, is limited in three ways:
  - the worlds lack real structure such as clusters of shared-author ties;
  - they re-estimate low-tie entities differently from the real fits (shown for the author-facet approach, unchecked for the article×article approach);
  - they are built from the real fits themselves.
- **Circularity.** Building the worlds from the real fits does not cancel the signal. The procedure tests exactly the hypothesis "the fitted description without community links is the whole truth". Every channel of circularity I can identify works in one direction: towards missing links, not towards false alarms. Its size is not measured. Three checks are proposed at the end; they need your approval as new measurements.

### 1. The procedure, step by step

**Table 1.** The seesaw measurement as decided (RL-528).
- *Step*: what is done.
- *Object*: the thing the quantity belongs to.
- *Formula or rule*: how it is computed.

| Step | Object | Formula or rule |
|---|---|---|
| 1. Fit the real data | 50 K-4 fits of the article×article approach (10 hold-out groups × 5 seeds), aligned numbering | production settings; all cores come out diagonal (RL-513) |
| 2. Community pair reconstruction ratio | one fit × one relational matrix X_r × one community pair {k, l} | $\beta_r\{k,l\}=\sum_{ij}w_{ij}\hat x_{ij}\big/\sum_{ij}w_{ij}x_{ij}$, with $w_{ij}=p_{ik}q_{jl}+p_{il}q_{jk}$ (GLOSSARY 9) |
| 3. Seesaw score | one fit × one seesaw comparison (X_{r1} → X_{r2}, {k, l}) | $s=\min(1-\beta_{r_1},\ \beta_{r_2}-1)$; positive only if under-reconstructed in X_{r1} and over-reconstructed in X_{r2} |
| 4. Real statistic | one seesaw comparison | median of s over the 50 real fits |
| 5. Reference | the same seesaw comparison in 50 no-link worlds | each world: one real fit's memberships and diagonal cores taken as the truth → Poisson ties at the data set's sizes, missing rows and hold-out → refit with production settings → steps 2–3 |
| 6. Model check | one seesaw comparison | $p=\dfrac{1+\#\{\text{worlds with } s_w\ge s_\text{real}\}}{51}$ |

There are 84 seesaw comparisons: 14 ordered pairs of relational matrices that share a facet, times 6 community pairs.

**Example from our data** (RL-513, RL-527). Seesaw comparison article×article → article×affiliation, pair {1, 2}:
- real median score 0.071;
- the 50 worlds' scores at the same comparison: median −0.021, maximum 0.065, SD 0.093;
- no world reaches 0.071, so $p = (1+0)/51 = 0.020$, the smallest value 50 worlds allow.

This is the exploratory signal of 2.3/2.6. It is not significant after correction for the 84 comparisons (family-wise p 0.16 raw, 0.77 scaled).

### 2. Why planted worlds: their three jobs

The proofs settle only the exact case. With pure entities and diagonal true cores elsewhere, exact absorption is impossible (R5, R6), so some misfit must remain. The proofs do not say how large that misfit is in a noisy, sparse fit, or whether it takes the form of a seesaw (open item, `proofs_and_checks.md#open-approx`). No formula gives the score's distribution either, because the score depends on tie sampling, the hold-out, the optimiser, attribution through soft memberships and relation weights. The only way to learn what a score means is to compute it where the truth is known. In statistics this is a **parametric bootstrap test**: data are generated from a model fitted under the null hypothesis, refitted, and the statistic is compared (Davison & Hinkley 1997, *Bootstrap Methods and their Application*, ch. 4). It is also the logic of a **posterior predictive check**, which compares a realised discrepancy with the same discrepancy in data replicated from the fitted model (Gelman, Meng & Stern 1996, *Statistica Sinica* 6, 733–807).

**Table 2.** The three jobs of planted worlds.
- *Job*: the question the worlds answer.
- *Worlds*: which planted worlds.
- *Result*: effect, then its reference.
- *Record*: where the result is recorded.

| Job | Worlds | Result | Record |
|---|---|---|---|
| (a) Reference: how large is s without any link? | 50 no-link worlds, truth = real fits | not 0: 30 % of no-link scores are positive; share above the pooled 95th percentile varies 0–80 % across comparisons | RL-505, RL-527 |
| (b) Sensitivity: does a known absorbed link raise s? | fitted truth + link ρ 0.1 / 0.3 / 0.6 in one matrix, 20 worlds each | child×article → parent×child: planted comparisons above the reference in 40 / 39 / 18 of 40; expected without a link 3.2. Drops at ρ 0.6 because the link stays in the core or communities are lost | RL-513, RL-527 |
| (c) Specificity: do mixed entities without a link raise s? | bridge worlds (10 % of entities re-split onto a partner community, no link) | author-facet approach: authors 0 worlds positive; organisations weak opposite sign in 1–3 of 10 | RL-538 Table 1 row 3 |

The proofs and the planted worlds play different parts. The proofs say a misfit must exist (exact case). Job (b) says how often it is large enough to see. Job (c) says what else could produce it. How far (c) can be trusted is question 2.3.

### 3. How good the yardstick is

**Table 3.** Reliability, robustness and validity of the no-link reference.
- *Property*: the question asked of the reference.
- *Evidence*: effect and its noise yardstick.
- *Status*: what follows.

| Property | Evidence | Status |
|---|---|---|
| Reliability: resolution | 50 worlds: p moves in steps of 1/51, smallest 0.020. Bonferroni / Holm across 84 comparisons needs p < 0.0006, i.e. ≥ 1,679 worlds | enough for exploratory p per comparison; not enough for corrected per-comparison claims |
| Reliability: pooled level | pooled 95th percentile 0.0321, bootstrap-over-worlds 90 % range 0.0306–0.0342 | stable |
| Robustness: truth source | synthetic truth (independent of the real fits) 0.0326 vs fitted truth 0.0321; difference 0.0005, inside the 0.0036-wide bootstrap range | the pooled level does not depend on building worlds from real fits; per comparison this cannot be checked, because synthetic communities do not correspond to real ones |
| Robustness: number of worlds | with 5 worlds, {1, 2} was "matched by no-link worlds"; with 50 it exceeds all of them (RL-504 → RL-513) | verdicts near the edge depend on the number of worlds |
| Validity: realism of ties | worlds draw each tie independently from memberships and cores; 36 % of real article×article tie weight comes from authors with ≥ 3 articles, whose ties cluster; {1, 2} relies on such authors for 58 % (RL-528) | the worlds lack this structure; a small p can come from it rather than from a link |
| Validity: re-estimation | author-facet approach: authors with 1 tie are mixed in 45 % of refits vs 8 % in the fit the world came from; a quarter to a third change their main community (RL-537) | author-facet cells cannot be interpreted; for the article×article approach this is **unchecked** (in the author-facet worlds articles kept their main community in 95–97 %) |
| Validity: like-for-like | real statistic = median of 50 fits; each world score = one fit | a median varies less than a single score, so large real medians are harder to reach; probably conservative, not shown |
| Validity: circularity | §4 | direction identifiable, size unknown |

### 4. The circularity question

**What it is.** Each no-link world takes as its truth a real fit, meaning its memberships and diagonal cores. If the real data contain a link that the fit absorbed, the world's truth contains that absorbed mixing. The question is whether the reference then hides the very link it should reveal.

**Why the signal survives. Made-up illustration, not computed:**
- *Real data and fit.* Articles enter child×article (X_{r1}) and article×journal (X_{r2}). The real data have a link from k-children to l-articles in X_{r1} only. Suppose X_{r1} alone would want l-articles to load 0.2 on k, and X_{r2} would want 0. The fit settles on a compromise, 0.1.
- *Real scores.* X_{r1} is under-reconstructed on {k, l}, because its data need more than 0.1. X_{r2} is over-reconstructed, because the 0.1 predicts k–l ties with journals that the data do not have. The seesaw is positive.
- *World built from this fit.* Its truth has l-articles at 0.1 on k in *every* relational matrix. So its X_{r2} data do contain the k–l ties that 0.1 predicts. The refit finds 0.1 consistent with both matrices: β near 1 in both, and the score is noise around 0.
- *Conclusion.* The worlds encode "the fitted description is the whole truth". The real data contradict that description exactly where the link was absorbed. This is the RL-528 interpretation (a model check of the fitted no-link description), and the reason the procedure is not circular in the vicious sense.

**Where circularity can still bite.** Three channels:
1. **Double use of the data.** The null model is fitted to the same data that are then tested. It therefore sits closer to those data than the true null would, and p-values become conservative: concentrated around 1/2 rather than uniform. Robins, van der Vaart & Ventura (2000, *JASA* 95(452), 1143–1156) show this for plug-in and posterior predictive p-values when the statistic's mean depends on the estimated parameters; see also Bayarri & Berger (2000, *JASA* 95(452), 1127–1142). Direction: links missed, not false alarms. Size for us: unknown.
2. **Inherited mixing at the same pair.** Re-estimating a world's own mixed memberships is one of the sources of no-link seesaw (RL-503/504). If more mixing at {k, l} in a world's truth raises its score at {k, l}, then an absorbed real link raises the reference exactly at the comparison where it should show. Direction: lower power at that comparison. Not measured.
3. **The power figures in Table 2 (b) skip this step.** Link worlds were compared with no-link worlds built from the *real* fits, not with worlds built from the link world's own fit. The real data are tested the second way, so the 40 / 39 of 40 detection rates are probably higher than the procedure achieves on real data. By how much is unknown.

**What this means.** Circularity makes a missed link more likely, not a false one, as far as these channels go. A small p therefore keeps the RL-528 interpretation: a link, structure outside the model, or a world/data difference. A large p is even weaker evidence of "no link" than the planted detection rates suggest. The empirical part of 2.1 (are k–m and l–m linked while k–l is not?) inherits the same limits.

### 5. Checks that would measure what is open

**Table 4.** Proposed checks, none run. Each is a new measurement and needs your approval.
- *Check*: what is computed.
- *Measures*: which open point it addresses.
- *Cost*: computation needed.

| Check | Measures | Cost |
|---|---|---|
| P1 Mixing vs reference | across the 50 no-link worlds: relation between the truth's mixing on {k, l} (from the source real fit) and the world's score at the same comparison | scratch, saved fits, minutes |
| P2 Two-generation calibration | for planted link worlds (e.g. child×article and article×article, ρ 0.1 / 0.3, 5 worlds each): build 10 no-link worlds from each link world's own fit and apply the decided rule; share of planted comparisons with p ≤ 0.05 vs Table 2 (b) | ≈ 200 fits, ≈ 20–30 CPU-hours on CSF, you submit |
| P3 Re-estimation, article×article approach | the RL-537 check (source fit vs world refit, by tie count) on the article×article approach's existing no-link worlds | scratch, saved fits, minutes |

P1 and P3 are cheap and would show whether P2 is worth its cost. The clustering-preserving no-link worlds (RL-538) address the realism row of Table 3 and remain a separate proposal.

Next in the agreed order: 2.3 (how far the bridging result supports "a positive seesaw points to a link") and 2.6 (the correction for 84 comparisons and the threshold α).

### Proposed concepts
None. "Parametric bootstrap test" and "posterior predictive check" are literature terms used only to name what the procedure is.

Shall I run P1 and P3 on the saved fits (scratch, minutes, no new fits), and prepare P2 for CSF only if their results warrant it?

## Latest output (28) (2026-12-11, P1 and P3 on saved fits; RL-564)

## P1 and P3 on the saved fits (RL-564)

Both ran on saved fits only, in about 5 minutes, with no new fits. Scripts: `fit/yardstick_checks_rl564.py` and `fit/yardstick_checks_rl564_summary.py`. Output: `fit/results/planted_offdiag/yardstick_checks_rl564.{json,log}`.

### Short answer
- **P1 (does absorbed mixing raise the reference?) No detectable effect.** A world whose truth is more mixed on a community pair does not get a higher seesaw score at that pair. Translated into the size of an absorbed link, the reference would move by at most about 0.009. That is small next to the reference's own spread (median 0.021) and next to the scores planted links produce (0.04–0.11). This is the second circularity channel of RL-563. Channels 1 and 3 remain unmeasured.
- **P3 (does the article×article approach's yardstick have the RL-537 problem?) Not for the facets that matter most.** Articles and children come out of the world refits about as mixed as in the real fits they were generated from, and keep their main community in 85–96 % of cases. Every one of the 84 seesaw comparisons shares one of these two facets. Entities with one tie (organisations, journals) and parents with two ties do show the RL-537 pattern: about three times as many are mixed after the refit.

### P1: inherited mixing vs the no-link reference

**Measure (approved as P1).** Take a seesaw comparison (X_{r1} → X_{r2}, {k, l}) whose two relational matrices share facet f. Its **tie-weighted co-membership** of f on {k, l} is
$$c_f\{k,l\} = \frac{\sum_i d_i\,p_{ik}\,p_{il}}{\sum_i d_i},$$
where:
- $d_i$ is entity i's tie count in the data, over all relational matrices;
- $p_{ik}$ is its weighted membership share on community k in the world's truth, i.e. the source real fit.

Example: an article with shares (0.9, 0.1, 0, 0) contributes $0.9 \times 0.1 = 0.09$ to $c\{0,1\}$, weighted by its ties. An absorbed link at {k, l} raises $c_f\{k,l\}$.

**Table 1.** P1, the relation between a world's truth co-membership and its seesaw score, within each comparison.
- *Quantity*: what is summarised.
- *Value*: the effect.
- *Yardstick*: the reference it is compared with.

| Quantity | Value | Yardstick |
|---|---|---|
| Spearman correlation over the 50 worlds, per comparison; median of the 84 | 0.002 (interquartile range −0.14 to 0.11; 51 % positive) | null: truths shuffled across worlds, 1,000 times; 90 % range of the median −0.033 to 0.036; p 0.45 |
| same, shared facet articles (72 comparisons) | 0.011 | null −0.034 to 0.038 |
| same, shared facet children (12 comparisons) | −0.057 | null −0.103 to 0.097 |
| Slope: change in score per unit of co-membership, within comparisons | −0.47 | bootstrap over worlds, 90 % −1.34 to +0.33 (includes 0) |

The plot is provisional and not committed: `/tmp/claude-766719/-mnt-hum01-home01-p91688di/c37b6c8f-0a98-41fc-8ef0-f898a4724f86/scratchpad/p564_plot.png`. On the left, the centred scores show no slope. On the right, the 84 correlations spread evenly around 0.

**How big would the effect of an absorbed link be?** In the link worlds, I compared the fit's co-membership at the planted pairs with the no-link fit of the same world seed. The difference Δ is the extra mixing an absorbed link leaves. Multiplying it by the slope estimates how far the reference would move.

**Table 2.** Extra mixing left by an absorbed link, and the implied shift of the reference.
- *Link*: the relational matrix carrying the planted link, and its strength ρ.
- *Δ (facet)*: median Δ over 20 worlds × 2 planted pairs, with the no-link level in brackets.
- *Implied shift*: slope × Δ, with its bootstrap 90 % range.

| Link | Δ children (level 0.031) | Δ articles (level 0.0067) | Implied shift, largest of the two |
|---|---|---|---|
| child×article ρ 0.1 | +0.0050 | +0.0016 | −0.001 [−0.003, +0.001] |
| child×article ρ 0.3 | +0.0085 | +0.0058 | −0.003 [−0.009, +0.003] |
| article×article ρ 0.1 | ≈ 0 | +0.0024 | −0.001 [−0.004, +0.001] |
| article×article ρ 0.3 | ≈ 0 | +0.0045 | −0.002 [−0.007, +0.002] |

For scale:
- the reference's spread (95th percentile minus median over worlds) is 0.021 at the median comparison (range 0.006–0.169);
- the planted-pair scores these links produce are 0.038–0.110.

So even the edge of the bootstrap range moves the reference by less than half its median spread, and by less than a quarter of the smallest planted signal (0.009 vs 0.038).

**Limits.** The relation is correlational: the 50 truths are different real fits, which differ in more than mixing. The Δ of articles at ρ 0.3 (0.0058) is larger than the spread of truth co-membership seen within one comparison (about ±0.004), so Table 2 extrapolates. The check does not cover channel 1 (double use of the data) or channel 3 (the planted power figures skip the second generation). Only P2 would measure those.

### P3: re-estimation in the article×article approach

Same measures as RL-537. "Mixed" means the main share is below 0.9; "same main" means the main community is the same in the source real fit and in the world refit. Tie counts come from the real data.

**Table 3.** P3, source real fit vs world refit.
- *Entities*: facet, tie-count band, number of entities.
- *Mixed*: share mixed, source fit → refit, median [min, max] over 50 worlds.
- *Same main*: share keeping its main community, median.

| Entities | Mixed: source → refit | Same main |
|---|---|---|
| articles 3–5 ties (26) | 0.23 → 0.39 | 0.89 |
| articles 6–20 ties (760) | 0.226 [0.175, 0.258] → 0.230 [0.200, 0.270] | 0.94 |
| articles 21+ ties (1,350) | 0.285 → 0.211 | 0.96 |
| children 2 ties (82,431) | 0.504 → 0.511 | 0.86 |
| children 3–5 / 6–20 / 21+ | 0.66 / 0.85 / 0.95 → 0.64 / 0.78 / 0.92 | 0.85–0.86 |
| organisations 1 tie (1,484) | 0.156 [0.112, 0.191] → 0.480 [0.433, 0.499] | 0.60 |
| organisations 2 / 3–5 ties | 0.36 / 0.59 → 0.38 / 0.42 | 0.70 / 0.76 |
| journals 1 tie (215) | 0.167 → 0.477 | 0.61 |
| parents 2 ties (1,260) | 0.099 → 0.230 | 0.74 |
| parents 3+ ties | within ±0.06 | 0.82–0.92 |

For organisations and journals with one tie, the source and refit ranges do not overlap. For articles with 6–20 ties they overlap almost entirely.

**What this changes in the RL-563 assessment.**
- *Re-estimation row (Table 3 of RL-563).* For the article×article approach, articles and children are re-estimated faithfully, so the RL-537 author problem has no counterpart in the facets the seesaw comparisons share. Low-tie organisations, journals and parents do have it. They enter article×affiliation, article×journal and parent×child, which act as X_{r2} or X_{r1} in many comparisons, including the exploratory article×article → article×affiliation {1, 2}. Whether their extra mixing moves the β of those matrices in the worlds is **not measured**.
- *Circularity.* Channel 2 is small. Channels 1 and 3 remain open.
- *P2 (about 200 CSF fits).* I now recommend not running it. P1 suggests the reference hardly moves with inherited mixing, so P2's expected value is lower. It would become worth running if a stage-3 claim needs a power statement of the form "a link of size ρ would have been detected".

### Proposed concepts
None. The tie-weighted co-membership is the P1 measure approved in RL-563; it is defined above, not added to the glossary.

Shall I set P2 aside and move on to 2.3 and 2.6?

## Latest output (29) (2026-12-11, P3 with soft measures; RL-565)

Not more justifiable. RL-564 copied RL-537's measures (main community; "mixed" = main share < 0.9) so the numbers would be directly comparable with the author-facet finding. Under the GLOSSARY convention (2026-11-18), comparing the same entity across two fits calls for a soft measure, with the main community only beside it. P3 redone on saved fits (RL-565): overlap Σ min(p, q) primary, JS distance in bits beside, chance = another entity's refit profile in the same facet and tie band; concentration Σp² source vs refit. Articles 6–20 ties overlap 0.919 (chance 0.290), 21+ 0.950 (0.277); children 0.87–0.91 (0.32–0.56); concentration of both within 0.04. Organisations 1 tie 0.616 (0.276), concentration 0.920 → 0.658; journals 1 tie 0.630 (0.278), 0.909 → 0.675; parents 2 ties 0.730 (0.259), 0.957 → 0.884. RL-564 conclusions unchanged. Offered: RL-537 redone with soft measures; Σp² flagged as an application of co-membership (alternative: normalised entropy).

## Latest output (30) (2026-12-11, RL-537 with soft measures + seed yardstick; RL-566)

RL-537 redone with soft measures (RL-566), plus a real seed-to-seed noise yardstick for both approaches. Low-tie entities (1–2 ties) lose concentration in world refits (authors 1 tie 0.961 → 0.681; organisations / journals 1 tie −0.22 to −0.26; parents 2 ties −0.07), which real seeds do not show (≤ 0.04): this is the systematic part of RL-537. Authors' profile shifts are at real seed-to-seed level (overlap world 0.64–0.79 vs seeds 0.66–0.75). New: articles are recovered in worlds (0.92–0.96) more faithfully than real seeds agree (0.70–0.82), so the worlds may be easier than the real data. Caveat: truth → estimate vs estimate → estimate is not like-for-like. Offered: second refit of the 20 no-link worlds (CSF).

## Latest output (31) (2026-12-11, second-refit job built; RL-567)

20-fit second refit of no-link worlds 1–10 (both approaches) built and checked (original jobs reproduce their saved loss history exactly with the current code; second refits differ only by seed). Owner submits: `bash /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/world_second_refit.sh`. Readings afterwards: `fit/world_second_refit_readings.py`.

## Latest output (32) (2026-12-11, second-refit results; RL-568)

Second refit (20/20 converged, array 26300881). Two refits of the same model-generated world agree far more than two real fits with different seeds (articles 0.97–0.99 vs 0.70–0.82; children 0.97–0.99 vs 0.85–0.93; authors 0.90–0.98 vs 0.66–0.75): worlds are easier than the real data; real K-4 solutions depend on the seed. Truth → estimate losses in worlds are systematic (source–A ≈ source–B). Low-tie spreading explained: ≈ 40 % of one-tie entities get no tie when the world redraws ties and come out near-uniform (concentration 0.27, overlap at chance); entities keeping ties are re-estimated faithfully. Consequences: planted power and bridge-detection figures probably optimistic; low-tie world calibrations must exclude tie-less entities; proposal: degree-preserving worlds.

## Latest output (33) (2026-12-11, degree-preserving worlds designed; RL-569)

Design (proposal, not decided): `plans/ticket107_layer2/degree_preserving_worlds.md`. Found while designing (`fit/world_degree_drift_rl569.py`): current worlds compress tie counts (real per-tie weights fall with tie count; worlds turn weight totals into counts), so articles with 6–20 real ties carry 2.4× their real tie count in worlds — a candidate cause of "worlds are easier" (RL-568). Proposal: W0's Poisson model conditioned on real tie counts, Metropolis swap chain from the real ties; arms W1 (count values) / W2 (real values carried with the damped-side entity); checks C1–C4 before fits; 80 fits. Awaiting owner: approve implementation + checks (no fits), then fits separately; 3 proposed concepts. After that: 2.3 + 2.6 → 2.1 empirical → RL-544 stage-3 proposal.

## Latest output (34) (2026-12-11, degree-preserving worlds implemented, checks C1–C4; RL-570)

`fit/degree_worlds.py` + `make_world` keys "degrees"/"values" (W0 unchanged, verified). Checks (`fit/degree_worlds_checks.py`, `fit/results/degree_worlds/`): C1 exact on small cases; C2 tie counts exact; C3 chains mix within 25 sweeps; C4 W0 has more within-community ties than the real data (+0.04 to +0.11), W2 close (−0.02 to +0.04). Concepts approved (GLOSSARY 28–30: world / real tie-count ratio, retained real-tie share, within-community tie share). Awaiting owner: article×article W2 value option (a/b/c); approval of the 80-fit job (W1+W2 × 2 approaches × worlds 1–10 × 2 seeds).

## Latest output (35) (2026-12-11, chain explained; triads vs entries; RL-571)

Swap chain documented in `plans/ticket107_layer2/degree_preserving_worlds.md` §3.0. Discussion (no entries changed, owner's instruction): triad findings T1–T4 not reflected in seesaw/absorption entries, E14, interpretation rule, planted worlds; the no-link yardstick tests "no links anywhere" while p is read per pair. Open with the owner: whether and how to adapt attribution, interpretation rule, yardstick, planted worlds to the K-dimensional model (existence vs location claims). Still open: article×article W2 values (a/b/c); 80-fit job.

## Latest output (36) (2026-12-11, existence step; RL-572)

Decided: existence / location split; name "set of between-community links in core tensor Z" (scope to confirm). Existence step (`fit/existence_step_rl572.py`): approach 2 article×article → article×affiliation p 0.078 (largest pair {1,2}, 0.071 vs worlds q95 0.070), child×article → article×journal 0.098, whole model 0.157; approach 1 floor 0.091 (10 worlds). Pending: approval of "largest pair score" (raw vs scaled by each pair's world spread is an open choice); entry updates after decisions; W2 values a/b/c; 80-fit job.

## Latest output (37) (2026-12-11, scope of the link set; RL-573)

Largest pair score approved (raw vs scaled open). Check `fit/model_level_checks_rl573.py`: links that are the same in every two-facet matrix a facet enters can be moved into the memberships of that facet's entities exactly (both cores diagonal); different links cannot. Recommendation: define the set of between-community links across relations (one slice per relational matrix). Awaiting owner: scope wording; raw vs scaled; glossary entries after decisions; W2 values a/b/c; 80-fit job.

## Latest output (38) (2026-12-11, core tensor Z kept; largest pair score forms; RL-574)

Decided: "set of between-community links in core tensor Z" (core tensor = all relations' cores; order = number of facets joined). Correction: RL-573 "A's memberships" = memberships of facet A's entities (rows of U^(A)). Largest pair score forms: raw (computed), scaled (per community pair's no-link median / q95), min-p (needs far more than 50 worlds). Recommended: raw primary, scaled beside, require S_real > 0. Awaiting owner on these; glossary entries after decisions; W2 values a/b/c; 80-fit job.

## Latest output (39) (2026-12-11, existence step raw + scaled, S > 0; RL-575)

Decided: raw primary, scaled beside, S > 0. Article×article → article×affiliation {1,2}: raw p 0.078, scaled 0.039 (agree); child×article → article×affiliation raw 0.529 vs scaled 0.059 (disagree); small scaled p at child×article relation pairs excluded by S > 0 (world-vs-real differences). Awaiting owner: permission to update glossary entries (8, 9, 10, E14, new terms) with the decisions RL-571–575; W2 article×article values a/b/c; 80-fit job.

## Latest output (40) (2026-12-11, orientation, like-for-like, staged plan approved, glossary updated; RL-576–RL-578)

RL-576: orientation map (model level done; seesaw defined; W0 yardstick biased; W1/W2 built, unfitted; existence step done on W0; location step not designed). H0 = fitted model with diagonal cores everywhere, generated/refitted as the worlds; H1 one-sided. Single real fit vs single world fit at article×article → article×affiliation: median 0.078 vs worlds q95 0.070. β baseline in no-link worlds 2–5 % off 1. RL-577: seed noise > hold-out noise (0.042 vs 0.013 at {1,2}); S sd 0.031 (1 fit) → 0.008 (10 fits). RL-578: owner approved staged plan (stage 1 80-fit W1/W2; stage 2 50 worlds × 10 fits, matching 10 real fits). Glossary 8, 9, 10, E14 updated; new 31–35; proofs R12. Open: W2 article×article values (a/b/c), α. Next: build stage-1 jobs + smoke test.

## Latest output (41) (2026-12-11, stage-1 jobs and stage-2 path built; RL-579)

Built, checked (defaults bit-identical; hold-out groups disjoint), smoke-tested (4/4): `fit/degree_worlds_jobs.py`, `fit/slurm/degree_worlds_s1.sh` (80 fits, ≈ 15 CPU-h). W2 article×article values: carry 0.61 vs rank 0.95 per-article total world/real (median). Waiting: owner's choice (a)/(b)/(c), then write `fit/slurm/jobs_degree_worlds_s1.jsonl`; owner submits. Next while fits run: stage-1 readings script.

## Latest output (42) (2026-12-11, option (b) decided; stage-1 job file written; RL-580/581)

RL-580: author-facet approach in stage 1 (40/80) and now in stage 2 (worlds 11–50 from world 1's spec; 1,000 stage-2 fits ≈ 180 CPU-h for both approaches). Article×article values: real atypicality sd 0.43, 12 % >2× off; (b) rank 0.91 median world/real total, atypical articles pulled to their tie-count prediction (1.52× / 0.66× for lowest / highest 10 %). RL-581: owner chose (b); `fit/slurm/jobs_degree_worlds_s1.jsonl` written (80 jobs); owner submits `bash fit/slurm/degree_worlds_s1.sh`. Next: stage-1 readings script while fits run.


## Latest output (43) (2026-12-12, stage-1 measured; RL-583)
- Owner decided the criterion: stage-2 world type = the type whose fits look most like the real fits.
- Job 26342147 finished (80 / 80, 36 min). Measurements: `fit/results/degree_worlds/s1_readings_rl583.log`,
  `s1_choice_summary_rl583.log`.
- W1 vs W2 not separable (two-fit agreement and β baseline: bootstrap intervals contain 0). Worlds' two-fit agreement
  is bimodal around the real value; real seed pairs are tight (sd 0.012–0.017).
- Candidate pairs (article×article → article×affiliation; author×article → author×affiliation) no longer unusual under
  W1 / W2 (45–80 % of single world fits ≥ real). Provisional; stage 2 decides.
- Waiting for the owner: choice of stage-2 type (W2 recommended). Then build stage-2 jobs:
  `python -m fit.degree_worlds_jobs stage2 --type W2 --approach 1|2 --worlds 50 --aa-values rank`.

## Latest output (44) (2026-12-12, W2 decided; power; RL-584)
- Owner decided W2 for stage 2.
- Power (`fit/results/degree_worlds/power_stage2_rl584.log`): semantic pairs detectable (MDE80 0.015–0.043); candidate
  article×article → article×affiliation not (MDE80 0.145 vs planted shifts 0.025–0.049); author-facet candidate 0.072.
  Limit = between-world spread. N 50 cannot reach a corrected α below 0.020 (point 2.6).
- Waiting for the owner: full 1,000-fit stage 2 or worlds 1–20 first (400 fits) then decide.

## Latest output (45) (2026-12-12, stage 2 at M 50 built; RL-585/586)
- M 50 fits per world adopted (owner's condition: an advantage; shown for the author-facet pair and semantic pairs).
- Stage-2 jobs built and smoke-tested: part 1 (worlds 1–20, 2,000 fits) `bash fit/slurm/degree_worlds_s2_part1.sh`;
  part 2 (worlds 21–50, 3,000 fits) `degree_worlds_s2_part2.sh`. Real side = all 50 real stage-2 K-4 fits.
- Next: owner submits part 1; then re-measure null spread / MDE on worlds 1–20; stage-2 analysis script still to write.

## Latest output (46) (2026-12-12, seesaw measures; RL-587–RL-590)
- recon_kk rearrangement checked (SymPy, random, real fits; RL-588). GLOSSARY terms 36 (summed seesaw score S_Σ) and
  37 (per-dimension seesaw score s_k, S_dim) approved and written.
- Comparison (RL-590, `fit/results/degree_worlds/seesaw_measures_compare_rl590.log`): S_Σ detects the planted two-link
  article×article set at ρ 0.3 against the W2 null (power 0.87 vs S 0.02); S better for concentrated evidence and in
  approach 1; S_dim never best; point-mass-null artefact for S_Σ / S_dim where all no-link medians are negative.
- Owner can submit stage-2 part 1 (`bash fit/slurm/degree_worlds_s2_part1.sh`); statistic choice open; location claims
  need planted link-set worlds (explained to the owner).

## Latest output (47) (2026-12-12, location discussion, naming; RL-591–RL-596)
- Wording: "ordered pair of relational matrices" (GLOSSARY notation note). GLOSSARY 38 (seesaw profile), 39 (compatible
  set of link configurations) approved and written.
- Location (B) discussed: conditional claim, literature analogues (SEM misspecification search), measured profile at
  several resolutions, compatible set from planted link-set worlds (not designed).
- Decided: no correction mechanism before pipeline stage 3; sensitivity refit only where existence is established.
- Renamed: seesaw no-link yardstick, step 1: choice of world type (done) / step 2: existence test (5,000 fits ready).
- Pipeline status: stage-3 fits exist, analysis not run; D1 re-check fits exist, not measured, D1 not decided.
- Next: question C (seesaw vs absorption: absorption without seesaw, seesaw without absorption).
