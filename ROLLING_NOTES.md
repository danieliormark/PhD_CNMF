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
2. **What the current results say about our data.** At K 4 the real fits rebuild the data with diagonal cores. So any community link that exists in the data is hidden in mixed memberships. We have found no data finding that a community link exists:
   - The article×article approach has one exploratory cell, dimensions {1, 2}.
   - The author-facet approach has no cell we can interpret yet, because its no-link worlds are not an adequate yardstick (RL-537).
3. **What the method findings say.** In planted worlds the seesaw finds an absorbed community link, and bridging entities without a community link do not imitate it. Finding *which* entities are falsely mixed works poorly for entities with few ties.
4. **What the proposed fits would add.** No-link worlds that keep the clustering of article×article ties by authors with more than two articles would give a valid yardstick for real fits. They would turn the author-facet cells, and possibly the dimensions {1, 2} cell, from "cannot interpret" into a data finding (either result). They would also give the false-mixing rate per tie-count band that any stage-3 uncertainty statement needs. They would **not** restore memberships or links. That needs a separate instrument, which I list below as a proposal.

Data sources are named in full throughout: **data only**, **real fits**, **planted worlds**.

---

## 1. Why the two kinds of facet have different uncertainties (mathematical level)

**Notation.**
- A relation r is rebuilt as $\hat X_r = U\,Z^{(r)}\,V^\top$.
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

Then the rebuilt tie is $\hat x = (1, 0.3)\cdot(0, 1) = 0.3$.

*World without a community link.* Take the identity matrix I as the core matrix: 1 on the diagonal, 0 elsewhere. Give the journal mixed loadings, v′ = Zv, which works out to (0.3, 1). Then

$$\hat x = u\,I\,v'^\top = (1, 0)\cdot(0.3, 1) = 0.3.$$

The tie is the same. The same holds for every article and every tie of this relation, because v′ = Zv is applied to every journal at once. The article×journal data cannot tell "a community link between dimensions 1 and 2" from "journals loading on both dimensions".

**Facets in several relations differ.** An article appears in child×article, article×article, article×affiliation and article×journal.
- Suppose the article×article ties carry a community link, and the fit replaces it with mixed article loadings.
- Those same mixed loadings then enter the article's other relations, where the data do not support them.
- The result is a pair under-rebuilt in one relation and over-rebuilt in another. The seesaw score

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
- For journals and organisations our data cannot separate these two readings of the world, so the thesis can only claim the range for them.
- For articles, children and authors it can in principle separate them. The separation is a modelling assumption (a link is spread over all of a dimension's entities, while mixedness belongs to particular entities), and that assumption comes from the model's form $U Z^{(r)} V^\top$, not from the theory.

(Both citations are as recorded in the project's literature notes. What follows about links and mixedness is our model's reading of those spaces, not a claim of those authors.)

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
2. **Move that share back into the core matrix Z^(r)** of the relation where the pair is under-rebuilt. Alternatively, refit with a penalty on membership mixedness. That ties into the open penalty question.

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
