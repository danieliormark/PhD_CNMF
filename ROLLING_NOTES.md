# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-18, ticket 107 M1 — reporting results; RL-634–744)

* **Order of reporting work (approved RL-658):** (1) qualitative analysis + descriptives; (2) post-hoc OpenAlex context; (3) interactions
  within and between communities; (4) methods, then appendix. Reported fit: approach 1, seed 97 (dominant mode, 95 of 100 seeds; minor mode
  seeds 11/31/72/79/89); approach 2 seed 64. Stage-4 results in `fullscale_pipeline/m1/fit/results/stage4/` (untracked).
* **Qualitative analysis** (`study_1A_results/qualitative_analysis/`, moved RL-723; protocol approved RL-664): coding done; traits frozen (`traits.md`, R7 dropped RL-690);
  agreement over three rounds (RL-681/685/688/689); 0.6 rule approved, key opened, step-4 trait profiles (RL-691). Step-5 reading files
  `reading_community_0–3.md` (RL-692) and ranked lists `strongest_community_0–3.md` (RL-693) on GitHub. **Waiting for the owner:**
  descriptions and labels (step 5); choice of Name check (convert owner's Name codes vs 20-excerpt form).
* **OpenAlex context:** RL-694 fetched author topics/concepts and work concepts (RDS `m1_fits/stage4/_analysis/openalex_rl694/`) and compared
  subfields per community; RL-695 found two problems (runner-up topics counted as present; topic → subfield mapping changed since the
  October cache), so RL-694 measures 1–3 are to be recomputed. Pre-written expectations dropped (owner, RL-696; file in git history,
  commits 80360cc / c2e2c5d). **Step 0 DECIDED (RL-697):** October hierarchy; score-weighted topics for articles (authors later); core = share ≥ 0.5 and
  stability ≥ 0.8, secondary share thresholds 0.75 / 0.9; Benjamini–Hochberg q 0.05 two-sided per family, filter weighted count ≥ 10.
  **Topics main level, subfields secondary (owner, RL-698). Step 1 DONE (RL-698):** script fit/openalex_scan_rl698.py, report RDS
  _analysis/openalex_rl698/scan_rl698.md; 32/132 topic differences flagged (BH), primary-only 26 (all among the 32), all persist at θ 0.75/0.9;
  subfields 19/36. **RL-699/700: primary topic only (owner); certain (score ≥ 0.5) and uncertain (< 0.5, approved term "article with an
  uncertain main topic") run separately.** Step 1 rerun DONE (fit/openalex_scan_rl700.py; RDS _analysis/openalex_rl700/): certain 21/124 flagged,
  all persist; uncertain 4/24, same sign as certain in 20/24 cells. **Step 2 DONE (RL-701, certain group):** V 0.453 vs null 0.172; CA dim 1 75 %
  (c1/c2 vs c3, c0), dim 2 15 % (c0), dim 3 10 % (c1 vs c2); script fit/openalex_distribution_rl701.py. RL-702 (owner questions answered): topics with < 10 core articles carry 31 % / 24 % of dims 2 / 3 (Personality 15 % of dim 2 on 9 articles) — supplementary-point rerun and 1–3 / 2–3 / 3D maps proposed, not run. **RL-703 DECIDED:** non-symmetric CA, all 87 primary topics, no cut (not yet run; owner will ask). Rare-topic check (topic size vs membership certainty) being specified. **RL-704:** check specified (log2 topic size, graph, measures written out in full, unnamed); group names DECIDED: stable / unstable / no clear main community articles ("stable main community articles" replaces "core"); NSCA reopened by owner (predictor/response roles), literature checked; owner then DECIDED map community → topic, tau both directions vs shuffle nulls. **RL-705 DONE:** topic-size check (stability OR per doubling 1.08 [0.98, 1.17]; no clear main community OR 1.37 [1.03, 2.07], 21/31 on the two largest topics); NSCA 87 topics: tau(t|c) 0.066 vs 0.003, tau(c|t) 0.261 vs 0.075, dims 93/5/2 % all above chance, persists; scripts fit/openalex_{topicsize,nsca}_rl705.py. **RL-706:** plain-size + p-values: stability no reliable effect (perm p 0.19 / 0.59); no-clear lean NOT robust (perm p 0.058 log / 0.49 plain) — corrects RL-705; permutation p recommended as primary. RL-707: owner decided permutation p as the main test for the topic-size odds ratios (neither significant); tests/nulls to be discussed before running; stricter dims 2–3 yardstick awaits approval. RL-708: simple CA vs NSCA on the same 87 topics: same dim-1 contrast; dims 2–3 of simple CA mostly from topics with < 10 articles; owner discussing main vs supplementary with colleagues. RL-709: colleagues' note fullscale_pipeline/m1/reports/openalex_ca_vs_nsca/README.md + 4 figures (both maps, cell-value heatmap, observed ÷ expected heatmap; all 87 topics). RL-710: row coordinate = plain average of article topic values; simple CA separates c1/c2 only via small/medium topics; pairwise permutation tests proposed (not run). RL-711: pairwise permutation tests: all six pairs differ in primary-topic distributions (BH p ≤ 0.0083, both methods); c1–c2 and c0–c3 much closer to chance than the other four. RL-712: pairwise results in the colleagues' note (section 6). RL-713: step 3 run — A no difference in uncertain-main-topic share (p 0.69); B runner-up field differs at unadjusted p 0.047/0.025, not after BH (0.14/0.075), checks consistent; D no link to membership certainty (p 0.22). RL-714: unstable articles' topics are barely separated by main community (tau 0.0095 vs 0.0656); unstable c3 articles look like c1/c2 by topic; position measure λ (noise-corrected) awaits approval. RL-715: position measure approved; CA note has section 10 (unstable articles) and Table 2 naming the article set of every section. RL-716: point 3 opened — tie-alignment agenda (owner); soft measures only DECIDED; "alter membership homophily" (owner's name) and the expected share under discussion. RL-717: "within-community share" (owner's term); alter membership homophily both per tie and ego vs alters' average DECIDED; expected share re-explained, awaiting approval. RL-718: expected / adjusted within-community shares and homophily names approved; no "bridge" wording. RL-719: Jensen–Shannon similarity DECIDED; "alter membership homophily, pooled alters" approved; "bridging potential" not a formal term. RL-720: tie alignment run — criterion (a) met on all 40 community sides; (b) met in parent×child, child×article (narrowly), author×article, author×organisation, failed on 6 of 8 sides of article×journal; off-diagonal core cells all at the floor; main misfit author c0 × article c3; homophily per tie rises with largest share. RL-721: block structure concepts → steps → results → interpretation; e_k "size-adjusted community share expected by chance"; (w−e)/(1−e) gets a Greek letter (ψ proposed); no margin, second-largest share shown; uncertainty = other seeds only (entity resampling dropped; cf. RL-551); audit found article-resampling intervals in RL-698–714 and the CA note, and the position correction rests on a sampling view. RL-722: ψ approved (subscript proposal open); OpenAlex intervals replaced by ranges over fits (script fit/openalex_seed_ranges_rl722.py), α uncorrected, CA note revised; conclusions hold except section 9 B (fit-dependent) and two section-10 details; RL-720 criterion (b) across fits recorded. **Within-community block written** (`study_1A_results/within_between_community_ties/within_community_shares.md`, RL-723; owner will refine text later). **Block 2 written** (`study_1A_results/within_between_community_ties/tie_alignment.md`, RL-734; RL-736 total-misfit maths written out; owner review pending). **Homophily block written** (`study_1A_results/within_between_community_ties/alter_membership_homophily.md`, RL-738; owner review pending). RL-739: author×article misfit by authors with one vs ≥ 2 articles (one-article authors carry 96 % of the over-attributed cell), added as block 2 Part 5.5 (RL-741). Core-matrix briefing + purity note: study_1A_results/model_notes/core_matrix_diagonality.md (RL-742). RL-743: single-author articles 5.5 % in our data set (the 83 % was one-article authors' tie-value share) vs OpenAlex Psychology 31.7 % all, 4.8 % with a PMC ID. RL-744: authors on one work of the set: ours 91.9 % vs same-size random Psychology sets 96.7 % (PMC-ID) / 99.4 % (all); full PMC-ID set 65.0 % — our authors repeat more. **Next:** owner comments on the homophily block; then variation with membership; same entity in two matrices.
* **Still open (older):** study B random-thinning control (600 fits, yes/no); landscape paragraph draft (RL-654, Calatayud sentence to fix
  RL-655 §4); Holm vs no correction for between-mode comparisons; graded swap built, not submitted (`bash fit/slurm/stage4_swap.sh`, 80 fits);
  O2/O3; GLOSSARY subscript conversion; K-6 reserve trigger; E099 handling.
* **Standing rules:** OpenAlex key only as an environment variable, never in files; person data stay on RDS; no long scripts or agents
  without permission (ask before ANY Agent call); owner submits CSF runs; the owner edits forms on GitHub (fetch before every commit, never
  force-push, never regenerate filled forms); RUN_LOG appended with `>>` only, prefix checked; new measures need approval; "decided" only
  on the owner's words.

## Latest output (2026-12-18, OpenAlex corrections and plan; RL-695, recorded RL-696)

## A. Two corrections to RL-694

**A1. I counted OpenAlex's 2nd and 3rd topics as if the article has them. It doesn't.**
- The documentation defines a topic's score as the probability that it is the work's *main* topic. So the 2nd and 3rd topics are runner-up guesses, not further themes the article also covers.
- In our data the median score is 0.03 for the 2nd topic and 0.004 for the 3rd.
- RL-694 counted all three as present, so its measures 1–3 overstate. Measure 4 used only the primary topic and is unaffected.
- **Fix:** use the primary topic, or weight each topic by its score. The sum of scores is the expected number of articles whose main topic it is.

**A2. OpenAlex has re-filed topics under different subfields since October.**
- Of 100 works fetched fresh, 99 keep the same primary topic but only 86 keep the same primary subfield.
- **Proposal:** keep the October version for everything. It is the version that selected the data set (primary field Psychology), and I'd name the date in the methods.

**A3. Where the topics come from.** The documentation says the current classifier was built with Claude Opus 5.5, the same model family as my trait marks and the agents' title codes. It's unclear whether our cached assignments came from the old or the new classifier. Either way, OpenAlex topics are not fully independent of LLM judgement, and the methods should say so.

## B. Your four points

**1. Core articles.**
- They are not the top 100. The core is every article with membership share ≥ 0.5 **and** the same main community in ≥ 80 % of the other 94 fits: 220 / 243 / 298 / 534 articles in communities 0–3. The top-100 lists were reading material only.
- No share is exactly 1, but most are close to it.

**Table 1. Articles per community at different share thresholds.** *Share only*: articles with membership share in the community of at least θ. *With stability*: those that also keep this as their main community in ≥ 80 % of the other 94 fits.

| θ | Share only (c0 / c1 / c2 / c3) | With stability |
|---|---|---|
| 0.5 | 438 / 448 / 472 / 745 | 220 / 243 / 298 / 534 |
| 0.89 | 244 / 372 / 414 / 599 | 148 / 229 / 280 / 468 |
| 0.99 | 211 / 334 / 386 / 546 | 131 / 219 / 267 / 435 |

How to read it:
- **A stricter share threshold removes little; the stability gate removes much more.** In community 0, 211 articles have a share of at least 0.99 in the reported fit, but only 131 of them keep community 0 across the other fits.
- **Sharp is not the same as reliably placed.** That is why I'd keep the gate.

**Proposal:** don't pick one threshold. Report θ = 0.5 / 0.7 / 0.9 (each with the gate), next to the measure that needs no threshold at all: all articles, weighted by their share. If the results agree, the threshold doesn't matter.

I'd also check one risk. If very high shares belong mostly to articles with few LLM sentences, a strict threshold would select thin articles.

**2. Expectations chosen by judgement.** I agree with the substance. My translation of traits into subfield names failed in places: for example, OpenAlex files "Digital Mental Health Interventions" under Applied Psychology, not Clinical Psychology.
- **The main analysis should be the full scan** of all topics and subfields (point 3).
- **The RL-694 expectations stay** as a small pre-registered side result, reported as it is. It can't be redone blind now that we've seen the results. *[Superseded RL-696: owner dropped the expectations; the file is in git history.]*
- **For a new confirmatory test, two options that don't depend on anyone's judgement:**
  - **Split sample:** find the patterns in a random half of the core articles, then test them on the other half.
  - **Authors as test set:** test the article-based patterns on the career topics of the communities' authors.
- I withdraw the expectation-swap check I proposed earlier. The full scan answers its question better.

**3. Correction for multiple comparisons.** Yes, once we scan all combinations and name individual ones.
- I'd use **Benjamini–Hochberg false discovery rate control** (1995) within each family, for example "all subfield × community comparisons in core articles". It keeps the expected share of false findings among the flagged ones at 5 %. Bonferroni would be too strict for hundreds of correlated tests.
- **Two-sided**, so that absences (under-representation) are found as well.
- **Pre-filter on a topic's overall count**, not its count within one community. The overall count doesn't depend on the community labels, so the filter doesn't bias the test.
- Step 4's trait comparison could get the same correction, for consistency.

**4. Beyond specificity.** The difference d asks "is this topic more frequent in this community than in the other three?" Your ideas ask how topics are distributed across all four. They break into three parts:

- **(a) Distributions, shared topics and absences.**
  - A community × topic table of score-weighted shares.
  - For each topic, its *pattern*: which communities are above and which below the corpus average. This finds "high in 1 and 2, low in 0 and 3" directly, and absences with it.
  - A **correspondence analysis**, the standard method for such tables. It draws one map in which a topic lies close to the communities where it is over-represented, between two communities it is shared by, and far from those where it is rare.
- **(b) Primary and runner-up topics.** Given A1, a runner-up with a real score marks an article on the **boundary** between two topics.
  - Per community, the most frequent pairs of (primary topic, strong runner-up). For example, are community 3's articles torn between "Mental Health via Writing" and "Sentiment Analysis"?
  - The **fields** of the runner-ups. Because the primary field is Psychology by selection, these show which neighbouring discipline each community borders. That relates directly to the heterogeneity the study is about.
- **(c) Similarity and embeddings.** This is worth doing for two specific questions, not for its own sake:
  - **Data-driven topic themes:** group topics by how often they occur in the same articles, or by text embeddings of the descriptions OpenAlex provides for each topic. This would replace OpenAlex's subfield labels, which A2 and point 2 show to be unreliable.
  - **Topic breadth per community:** a diversity measure that accounts for how similar the topics are, such as Rao–Stirling diversity from interdisciplinarity research (Stirling 2007; Rafols & Meyer 2010; I'll verify these before they enter the methods). It answers "which community is topically broadest".
  - Cost: the choice of embedding adds a degree of freedom, and co-occurrence data are thin (2,136 articles).

**My additions:**
- **Truly external author topics.** OpenAlex's top-5 author topics include our own articles. One call per author could fetch topic counts that leave out the 2,136. For the roughly 4,500 core authors, that fits in one day's quota. Only worth doing if author results become a main claim.
- **Text-aboutness endpoint.** OpenAlex can classify any text we send it. Classifying each community's strongest hyperedges would show whether the material the model grouped lands in the same topics as the articles themselves. Optional.

## C. Proposed order

**Table 2. Order of work.** *Answers*: which of your points the step addresses.

| Step | What | Answers | Status |
|---|---|---|---|
| 0 | Decisions: October hierarchy; primary or score-weighted topics; core thresholds with the gate; FDR family | A1, A2, 1, 3 | needs you |
| 1 | Recompute the comparison correctly: thresholds + weighted version, FDR, two-sided, subfield and topic level | 1, 3 | new measures |
| 2 | Distribution view: profile table, pattern classes, correspondence-analysis map | 4a | new measures |
| 3 | Runner-up topics: boundary pairs and bordering fields | 4b | new measures |
| 4 | Confirmation: split sample; authors' career topics (optionally the external fetch) | 2 | new measures |
| 5 | Optional: data-driven topic themes and diversity | 4c | later, if 2–3 raise the question |

All of this uses the cached topics and the saved fits; the only fetch is the optional one in step 4.
