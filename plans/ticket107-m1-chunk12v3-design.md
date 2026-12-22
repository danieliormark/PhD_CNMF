# Ticket 107 — the new matrix builder (M1, "chunk12v3"): representation decisions

> **Terminology note (2026-12-09, RL-533):** in this record "reading" has three meanings — a **measure** (an instrument with a formula and a value: AP, β, seesaw score, membership share), a **measurement** (a procedure applying measures after the fit or to the data), or an **interpretation** (what we conclude). Rewritten in place on 2026-12-09 at the owner's request (RL-534: "yes, rewrite the historical records too") to those three words (GLOSSARY term 21; SESSION_PROTOCOL §L); "content reading" became "content inspection". Kept: owner quotes, ordinary-English uses (reading a file, an article or a sample; blind reading and reading checks of texts), file and job names (`readings.json`, re-readings job), and RL-532/533, which discuss the word itself.


> **STATUS (2026-10-13): DESIGN IN PROGRESS. Sections 1 and 2 are owner decisions; section 3
> records observations about the temporal extension (not decisions); section 5 lists what is
> still open. Nothing is built.** Decisions were reached in discussion with the owner on
> 2026-10-12/13 (the owner also consulted colleagues on the semantic side). Later decisions are
> added with dates; this text stays. *[2026-10-15: comparison criteria refined (§5 item 2); K-selection
> literature check, hold-out procedure and the decisions so far in §6.7.]*

## Context

The toy matrix builder is `chunk12v2.py` (tensor_data_staging/toy_large; ticket 84). Its
successor, chunk12v3, is the design for the full-scale M1 (fullscale_pipeline/PIPELINE.md, M1
row) and is to be tried together with the temporal extension (ticket 105, CLAUDE.md §4.25).
Owner's plan: (1) agree the representation, (2) implement for T1, (3) calibrate and implement
for T2.

The main idea (owner): represent everything as hyperedges, and stop modelling individual
words as entities. Motive: fewer relations, and single words were not consistently assigned to
communities (CLAUDE.md §4.24: in the C2/C6 K=4 knee models, articles and child/cousin
hyperedges kept their main community across seeds 72-84% of the time, words barely above
chance). Note recorded in the discussion: this instability shows that words are poor
*reported community members*; it does not by itself show that removing them leaves the
article and hyperedge communities unchanged, because a word's own label can be unstable while
it still carries "these articles share vocabulary" into the reconstruction. Section 1's word
regulariser keeps that information without making words entities.

## 1. Semantic representation — DECIDED (owner, 2026-10-13)

**One child-level hyperedge layer.** Child and cousin hyperedges are merged into a single
facet ("child" from here on means the merged layer). The owner and colleagues agreed that it is
not a crucial distinction whether an association sits inside the parent clause (child) or
elsewhere in the sentence (cousin).

- **Identity = the word set, without the role.** One ID per set of typed atoms (G3 v2's content
  key, `sha1(sorted atoms)`), so the same association has one entity wherever it occurs:
  `(dummy_sibling help/P/en)` and `(dummy_cousin help/P/en)` are one entity, as are
  `(focal_he X)` and `(sibling_he X)`. Atom types stay part of the identity (`help/P` ≠ `help/C`).
- **Why this was needed (checked 2026-10-12):** in `chunk12.py` and `chunk12v2.py` (identically) a
  child's ID is its full edge string including the role, and child and cousin have separate index
  maps, so the same word set used in both positions was two unrelated entities. The only
  child–cousin relation, `M_Cousin_Child`, records co-occurrence in the same sentence, not
  identity. On the toy, 75 word sets occur both as child and as cousin (51 verb groups, 24
  argument bags), and 6 word sets occur under two roles inside the child facet.
- Supersedes the options discussed on 2026-10-12: (A) same label, two independent rows; (B) two
  facets plus an identity link; (C) one facet. The merge is (C); B's identity link is no longer
  needed.

**Three inputs drive the child layer's communities:**

| Input | Form | Why this form |
|---|---|---|
| Used in the same sentence: child×parent | **Relation** | Observed association structure, the core of "idea = shared associations". A relation can express that one community's phrases are used together with another community's phrases (its community-to-community block); a regulariser could only push co-used hyperedges into the same community. |
| Used in the same article: child×article | **Relation** | The bridge to the social side (journals, affiliations and authors attach through article memberships); absence of a tie is informative about the article's content. |
| Similar content (shared words): child×child | **Regulariser** | Derived from words, which are deliberately not modelled; sharing no word does not mean dissimilar (synonyms); it should only pull similar hyperedges together, not push others apart, and should not consume reconstruction capacity. |

- **Parent stays a separate facet** (owner, 2026-10-13): a parent is a sentence's statement, the
  set of child hyperedges in it. Former cousins tie to the parents of their unit, so a sentence
  with two focal terms ties its cousins to both parents. Chosen over a child×child co-occurrence
  relation, which would lose which sentence and groups of three or more and would need damping of
  focal-only hyperedges such as `(focal_he llm/C/focal)`.
- **Rule used to choose relation versus regulariser** (agreed in discussion): a relation when the
  tie is observed data whose pattern the communities should explain, absence is informative, and
  the tie may link *different* communities; a regulariser when the information is a prior derived
  from features not modelled, absence is uninformative, and the only message is "similar →
  similar memberships".

**The word-similarity regulariser — form discussed, details open.** Graph-regularised NMF
(Cai et al. 2011): λ · Σ similarity(i,j) · distance(membership_i, membership_j). It is ridge
applied to differences between neighbours rather than to values. Points raised:
- Plain Jaccard is too coarse and dominated by frequent words. Toy check (840 child and cousin
  hyperedges): median 2 words per hyperedge; 8,641 pairs share at least one word (2.5% of pairs)
  against 81 pairs with identical word sets; 7,204 of the linked pairs have Jaccard 0.1-0.2; the
  most frequent words are `model`, `language_model`, `language`, `bert`, `llms`, `task`; 149
  hyperedges share no word with any other. At full scale every `focal_he` contains a canonical
  focal atom. Proposed: idf-weighted similarity over words (here idf on *words* is appropriate),
  focal atoms left out, each hyperedge's top-k neighbours above a threshold, atom types kept.
- A second-order ("similar if their neighbours are similar") measure was assessed and **not
  recommended**: it is SimRank / co-similarity; it duplicates the second-order smoothing the
  factorisation already performs; iterating it converges towards a popularity ranking (the
  dominant eigenvector), so frequent hyperedges become similar to everything; and it is
  infeasible at full scale. If first-order overlap proves too sparse, word embeddings from a
  pretrained model are the principled alternative (a theory decision).
- Model-specific cautions: giving every hyperedge the same membership satisfies the penalty
  perfectly, so λ must be calibrated (as ticket 102's weight), not tuned by Optuna; the penalty
  must compare membership shares, not raw factor rows (ticket 79 gauge); KL is a candidate
  distance, as in the temporal prior.

## 2. Social representation — DECIDED: two approaches, compared (owner, 2026-10-13)

| | Relations | Status |
|---|---|---|
| **Approach 1: author facet** | author×article, author×affiliation, article×journal | Main comparison |
| **Approach 2: no author facet** | article×article (shared authors), article×affiliation, article×journal | Main comparison |

**Approach 2.** Articles are author sets, affiliations are author sets, journals are sets of
articles. Authors are not entities; which authors belong to which article and affiliation is
recovered after the fit (an author's community profile from their articles). The owner's
choice to drop authors as entities is deliberate; communities are attributed primarily to the
collectives.
- The factorisation sees only relation matrices, so without article×article it would not see that
  two articles share authors at all. Article×article makes that overlap visible without naming the
  authors.
- article×article needs: each shared author contributing 1/(that author's paper count − 1), so
  prolific authors do not create dense blocks of pairs; the diagonal excluded from the loss; new
  chunk13 code for a relation with the same facet on both sides. Shared authors require knowing
  that two bylines are the same person (OpenAlex author ID or ORCID); bylines with neither
  contribute nothing to it.
- article×affiliation is built per byline (the affiliation stated on that article), proposed
  weight log2(1+n)/n × 1/m for an author listing m affiliations on an article with n authors,
  which inherits chunk12v2's article-author damping (ticket 63) and per-author affiliation split
  without mixing an author's institutions across papers. It needs no author identity.

**Approach 1.** chunk12v2's social relations with authors kept as a facet (ticket 63 damping on
author×article; author×affiliation normalised per author over the slice). Known limitation:
author×affiliation is aggregated over the slice, so an author who changes institution within a
slice ties all their papers to both (toy: 2 of 16 multi-paper authors in T1, 1 of 13 in T2; rare
with one-year slices).

**Comparison table drawn up in the discussion** (author facet vs article×article): the author
facet keeps who wrote what but adds one membership row per author (toy ~460, full scale ~142k),
86% of them single-paper authors with one tie each (many single-tie entities went with poor
community recovery on the toy, FINDINGS §25); article×article adds only a K×K block, drops
single-paper authors automatically, couples articles directly, but loses who and the authors'
paper counts, and gives no continuity across slices (see section 3).

**Options considered and not adopted (2026-10-13):**
- **article×article as a regulariser instead of a relation — deferred**, to be tried only if the
  relation dominates or fragments the article communities. Against it as the main form: a
  regulariser can only say "shared authors → same community", hiding co-authorship across
  communities (the bridging that heterogeneous communities are about), and it would leave the
  social side of the loss with two relations.
- **Regulariser pulling together affiliations that share authors, within a slice — rejected**:
  mostly redundant with article×affiliation (co-authoring institutions already share articles; a
  dual affiliation already ties both to the same article); what it adds (someone listed A on one
  paper and B on another) says people moved, not that A and B work on similar ideas; it needs author
  identity; large institutions would be pulled towards one averaged profile.
- **The same across slices — rejected in this form** (continuity belongs to the temporal prior;
  see section 3).
- Superseded on 2026-10-12, recorded for completeness: an article×author relation restricted to
  authors on 2+ papers (keeps who without single-tie columns, but makes authors entities again).

**Comparability note.** Approach 1 uses author×affiliation, approach 2 article×affiliation. The
relations both share — on which held-out ties can be compared fairly — are article×journal and
the semantic relations (child×article, child×parent). Using article×affiliation in both would add
affiliation fit to the comparison (the trade-off: approach 1 would then have no author×affiliation).

## 3. Temporal extension — observations (2026-10-12/13; not decisions)

- **Persisting entities change with the facets.** Articles never persist (slice-specific). On the
  toy, under chunk12v2's facets: authors 4, affiliations 5, journals 3, parents 0, child 24, cousin
  34 (atoms, now dropped: 123 and 118). With role-free IDs the merged child layer's persistence is
  not yet counted (merging can only add matches). The earlier T2 test with atoms excluded (70
  persisting entities, CLAUDE.md §4.25) accepted 11.9% of community pairs; C2 (28.5%) and C5
  (20.0%) improved, C3 and C6 fell to chance. The toy can test the mechanics; calibration stays on
  planted data, as decided for ticket 105.
- **Parents carry no continuity:** 99% of toy parents occur in a single article and none occurs in
  both slices. Exact hyperedge identity makes persistence sensitive to G3's rules (e.g. the
  deliberately specific verb groups, G3_POSTPROCESSING.md §6 item 8).
- **Approach 2 loses continuity through people.** article×article ties exist only within a slice,
  so the persisting social entities are journals and affiliations only. Approach 1 keeps
  persisting authors as prior entities. At full scale 14.0% of authors whose OpenAlex author ID or
  ORCID we know have more than one corpus paper (CORPUS_STATISTICS.md §9.9).
- **Idea for the T2 stage, not adopted:** an author-based prior in approach 2 — a T2 article whose
  authors wrote T1 articles weakly pulled towards those T1 articles' memberships. It is a
  regulariser by nature (shrinkage towards a fixed target), unlike a cross-slice affiliation
  regulariser, which would mix "the institution persists" with "people moved". Caution: the
  current design deliberately gives new entities no prior so that emergence stays free; this would
  bias returning authors' new articles towards old communities (hold back topic switching). Only
  the planted split and emergence tests (ticket 105 T3) could show whether a weak version is safe.
- **Repeat authorship falls by year because of right-censoring:** among authors whose OpenAlex ID
  or ORCID we know, the share of a year's authors with more than one corpus paper falls from 38-44%
  (2019-2022) to 17.3% (2026), because later cohorts have had less time to publish again
  (CORPUS_STATISTICS.md §9.9). Later slices will show fewer returning authors for that reason
  alone.
- **idf must be computed per slice or cumulatively up to the slice** (ticket 106): global df lets T2
  articles shape T1's weights. Proposed as a change that is better in every respect for the
  temporal setting.
- **Synthetic venues would create false continuity.** Discussed for patching the toy (2026-10-12):
  a pseudo-journal holding articles from both slices would give the prior artificial continuity,
  so pseudo-journals would have to stay within one slice. Moot if the test uses the full-scale
  sample (section 4).
- **Affiliation at publication.** The owner's rule (affiliation as stated on each paper, not a
  profile) is what article×affiliation per byline implements; it also removes within-slice mixing
  for authors who change institution.

## 4. Where the test runs (owner, 2026-10-12)

Test the new M1 on a sample of the full-scale corpus rather than on the toy, which has more
missing data (49% of toy authorships have no institution; 59 of 121 toy articles have only a
repository or no venue) and was curated by the old G3 rules from abstracts. The full-scale sample
has G3 v2 hyperedges, journals from PubMed for every article, affiliation at publication, and
full-text focal sentences. **Slices: open.** *[Decided 2026-10-13 (owner): T1 = 2020, T2 = 2021 — small for fast building, tests and calibration (2020: 91 articles, 1,654 G3 parents, 460 bylines; 2021: 385 articles, 6,725 parents, 2,064 bylines; toy T1 for comparison: 25 articles, 63 parents). Both years are in the BERT era, so little emergence is expected; emergence behaviour is calibrated on planted data. If the comparison criteria do not separate the approaches clearly at this size, repeat the comparison on 2021/2022 (385/744).]* Proposed 2019 (T1) / 2020 (T2); the working corpus
has only 17 / 91 articles in those years (2021: 385, 2022: 744, 2023: 1,914, 2024: 4,956), so
alternatives were put to the owner: (i) T1 2019-2022 (1,237) vs T2 2023 (1,914), (ii) T1 2022 (744)
vs T2 2023 (1,914) — both a pre/post-ChatGPT break, a genuine emergence case.

## 5. Open — to be decided

1. ~~Slices~~ *[decided 2026-10-13: 2020/2021, section 4]*; still open: which date defines a paper's year (PubMed print or electronic date, or
   OpenAlex year).
2. How the configurations are compared, fixed before results (ticket 91 precedent). They
   reconstruct different matrices, so reconstruction loss and hypervolume cannot rank them (ticket
   93). Candidates: chance-adjusted seed stability per shared facet; held-out ties on shared
   relations; a text check; temporal matching quality.
   *[2026-10-13: the owner likes the four candidates. From Tang, Wang, Zhao & Wang 2025 (CLAUDE.md §10):
   (A) the ℓ2,∞ membership error is dropped (owner) — it needs the true memberships, so planted tests only;
   its maximum is driven by the worst, usually single-tie, entity; and its informative part, the mean distance
   of fitted to true profiles, is already in §4.25's revised calibration measures. (B) Matched cosine between
   membership matrices — to consider as a fifth criterion: agreement between the two approaches on the facets
   both have (articles, child hyperedges, parents, journals, affiliations), with a shuffle-based chance level as
   for Track A/B (ticket 95); costs no new fits (uses the stability runs' memberships, a K×K matching, a shuffle
   null — seconds); if the approaches agree, the simpler one wins. (C) Dirichlet(α) membership draws — to
   consider for the planted calibration only (temporal prior, regulariser λ), combined with the degree- and
   weight-preserving generator of FINDINGS §25; the cost is planted fits, which multiply with each α level (two
   levels proposed: clear-cut and mixed); not for comparing the approaches unless the real-data criteria fail,
   since that would need authors, affiliations, sentences and word sets generated jointly.]*
   *[2026-10-14/15, owner agreed:]*
   - **Matched cosine** is used for the comparison *between* the approaches, read between two reference points:
     the shuffle null (floor) and the agreement between two seeds of the *same* approach, measured the same way
     (ceiling). Agreement near the ceiling means the approaches find the same communities, and the simpler one
     wins. Within one approach it is a benchmark and a per-community diagnostic (which communities reproduce),
     not a second stability gate; Track A/B remain the gate.
   - **Dirichlet(α) draws are not a comparison criterion.** They are only the way the soft true profiles of the
     planted calibration worlds are drawn (CLAUDE.md §4.25 update: planted truth must be soft). Taken off the
     comparison list. Reason against using planted worlds to compare the approaches: the generator would have to
     create bylines, and any rule for how co-authorship arises is the model behind one of the two approaches, which
     would then win by construction.
   - **Held-out fit is used at least in the trial** (owner, 2026-10-15). Comparison list as proposed 2026-10-14
     (not separately re-confirmed as a table): (1) held-out fit on the shared relations — main ranking; (2) Track
     A/B stability against chance — gate; (3) matched cosine between approaches; (4) text check; (5) T1↔T2 matching
     quality, T2 stage only. The same hidden cells of the shared relations are used in both approaches, so the
     K-selection fits also score the comparison.
3. Weighting inside each matrix. Status quo (chunk12v2): anchors `log1p(tf)·idf` with global idf;
   clause relations binary; ticket 63 damping on article×author; per-author normalisation on
   author×affiliation; then every relation scaled to unit norm and the loss split 0.5 social /
   0.5 semantic equally among relations (chunk13). Issues raised for chunk12v3: idf now down-weights
   the hyperedges shared across articles, which are the semantic glue; article length (full scale:
   G3 parents per article p10 1, median 11, p90 83, max 669); generic hyperedges in child×parent;
   weights of the new relations; the regulariser's λ. To be discussed after facets and relations are
   settled (owner).
4. Code scope: chunk12v3 measurement G3 v2's JSONL output; chunk13 changes (facet lists, a same-facet
   relation, the regulariser, penalties and stability for the new facets, persisting entities for
   the temporal prior).
5. **Data preparation (owner, 2026-10-13):** authors can list more than one affiliation within a slice;
   institutions must be deduplicated first (OpenAlex institution IDs, then text matching for the rest), at the
   data-preparation step, not yet.
6. **K selection — raised 2026-10-13, under discussion** *[expanded 2026-10-14 into §6 below, with evidence]*. Status quo (`select_models.py`, ticket 91): K fixed per
   study over 2-5; a model qualifies on stability (all seeds converge, both tracks above their own shuffled chance
   maximum); among qualifying K the highest scout hypervolume wins, then the knee. Hypervolume rewards lower
   reconstruction loss, which falls with K, so in practice the rule picks the largest K that still passes
   stability (v9.4: K = 4 in five configs, 5 in C4). Discussion points (assistant's proposal, not decided):
   in-sample loss is not an Occam signal; established routes are complexity penalties (AIC/BIC/MDL; poor fit for
   this loss), out-of-sample fit (bi-cross-validation, Owen & Perry 2009; network cross-validation, Chen & Lei
   2018), stability against a random baseline (Brunet et al. 2004; Lange et al. 2004; Wu et al. 2016), Bayesian
   relevance determination (Tan & Févotte 2013; Peixoto 2014), and a null-calibrated elbow (Frigyesi & Höglund
   2008). Proposal: neither depenalise high K nor add a complexity penalty; check each criterion for K-dependence
   that is mechanical (thresholds or baselines not scaled with K) and make it K-aware; choose K by held-out fit
   with chance-adjusted stability as the gate, not by hypervolume; search by a coarse-to-fine K grid at full scale,
   optionally narrowed by a spectral pre-estimate (Le & Levina 2015); warm starts and relevance pruning as
   experiments only.

## 6. Choosing K — discussion record (2026-10-13/14); not decided

Recorded at the owner's request so the reasoning survives a compacted conversation. Nothing here is an owner
decision yet; the proposal (6.5) is the assistant's.

### 6.1 Status quo

`select_models.py` (ticket 91), per config: K is fixed per Optuna study over `K_LIST` (2-5 since v9.3); a model
qualifies if all 10 stability seeds converge and both stability tracks beat the maximum of their own shuffled chance
level (ticket 95); among K values with a qualifying model the highest scout hypervolume wins; then the knee of that
K's front. Hypervolume is built on reconstruction loss, which falls with K (6.2), so it favours the largest K; in
practice the rule picks **the largest K that still passes stability** (v9.4: K = 4 in five configs, K = 5 in C4).
Stability is doing the braking. Ticket 91 left open whether hypervolume should choose K at all.

### 6.2 Evidence on the toy corpus

**In-sample fit improves with every K** (checked 2026-10-14, `chunk13_execution/k_loss_by_K.py`, all COMPLETE,
converged, non-duplicate trials in each config/K Optuna database). Best reconstruction loss (`math_loss`; 1.0 = the
model that reconstructs nothing):

| Run | Config | K=2 | K=3 | K=4 | K=5 | K=6 |
|---|---|---|---|---|---|---|
| v9.2 | C1 | 0.889 | 0.844 | 0.800 | 0.758 | 0.738 |
| | C2 | 0.875 | 0.823 | 0.774 | 0.740 | 0.733 (16 trials) |
| | C3 | 0.879 | 0.832 | 0.789 | 0.774 | 0.738 (74) |
| | C4 | 0.880 | 0.837 | 0.786 | 0.753 | 0.724 (78) |
| | C5 | 0.871 | 0.820 | 0.768 | 0.726 | 0.705 (53) |
| | C6 | 0.877 | 0.827 | 0.778 | 0.746 | none converged |
| v9.4 | C1 | 0.891 | 0.843 | 0.800 | 0.760 | — |
| | C2 | 0.875 | 0.824 | 0.775 | 0.740 | — |
| | C3 | 0.881 | 0.833 | 0.789 | 0.774 | — |
| | C4 | 0.881 | 0.840 | 0.788 | 0.754 | — |
| | C5 | 0.871 | 0.819 | 0.768 | 0.726 | — |
| | C6 | 0.878 | 0.825 | 0.779 | 0.754 | — |

Other cells have 100-200 trials. Best and median both fall with K in all 12 config/run series, with diminishing gains
(v9.2: about 0.05 from K=2 to 3, 0.007-0.036 from K=5 to 6). The gap between median and best trial grows with K: at
K=2 the median is within 0.001-0.003 of the best; in v9.4 at K=4-5, C3 and C4's medians sit 0.029-0.049 above it —
the optimiser reaches good solutions less reliably as K grows.

**Almost every quality measure worsens with K** (FINDINGS §27-§29): convergence (at K=6 only C1 reached its 100
converged trials; C6 none); stability failures (every archived C3 and C4 model at K=5/6 failed); low-mass ("ghost")
communities (0% of models at K=2/3, 11% at K=4, 20% at K=5, 56% at K=6); item-to-community attribution (Penalty_A,
0.023 at K=2 to 0.142 at K=6 among stability-verified models). FINDINGS: "K=5/6 is where this corpus runs out of real
structure to support that many communities."

**Some trends with K are mechanical, not evidence:** Track A's chance level itself depends on K (0.47-0.67, FINDINGS
§27 correction), which is why stability is judged against each model's own shuffled baseline; the largest community's
mass share (`max_share`) and the concentration of shared terms (Penalty_B) improve automatically with K, because
mass spreads over more communities.

### 6.3 Why in-sample loss falls with K, and where "more parameters are harder" shows

The loss measures how well the model reproduces the data, not how well the parameters are pinned down. A K+1 model
contains the K model as a special case (an extra community with zero weight), so its best reachable fit cannot be
worse; in the extreme it would memorise the matrices. The intuition that more parameters are harder to get right is
also true, but it concerns their reliability: each parameter rests on less evidence, so solutions fit noise and differ
between runs. That shows up as seed instability, low-mass communities, poor attribution, and (if measured) worse fit
on held-out ties — not in in-sample loss. The one place it reaches the observed loss is the search: more local
minima and slower convergence (6.2's widening median-best gap). Polynomial analogy: a higher degree passes closer to
every point, but its coefficients swing between samples and it predicts new points worse.

### 6.4 Established routes to choosing K

| Route | How complexity is penalised | References | Fit for this model |
|---|---|---|---|
| Complexity penalty | AIC/BIC/MDL: fit minus a cost per parameter | Squires et al. 2017 (MDL for NMF) | Poor: squared-error loss plus penalties; the parameter count is ambiguous (scale freedom, clamping) |
| Out-of-sample fit | Hold out entries; overfitting shows as worse held-out fit, so nothing needs penalising | Owen & Perry 2009 (bi-cross-validation for NMF); Chen & Lei 2018 (network cross-validation) | Good; already planned (CLAUDE.md §10 item 1: held-out ties, masking adjusted per relation) |
| Stability | Largest K that stays reproducible, compared with a random baseline | Brunet et al. 2004 (cophenetic correlation); Lange et al. 2004; Wu et al. 2016 (staNMF) | Good; what the current rule effectively does |
| Bayesian | Marginal likelihood penalises complexity automatically; relevance priors switch off unused components | Tan & Févotte 2013 (ARD-NMF); Peixoto 2014 (MDL for block models) | Possible, but a different modelling framework |
| Null-calibrated elbow | Add communities only while the real data's loss falls faster than on randomised data with the same degrees | Frigyesi & Höglund 2008 | Feasible: the degree- and weight-preserving generator exists (FINDINGS §25) |

### 6.5 Proposal (assistant, 2026-10-13/14)

1. **Neither depenalise high K nor add a complexity penalty.** The deterioration in 6.2 is the Occam signal
   (communities without support), and should act as such.
2. **Audit each criterion for mechanical K-dependence** (a threshold or baseline that does not scale with K, a chance
   level that changes with K) and make it K-aware, as the 0.5/K low-mass threshold already is (ticket 86) — do not
   boost or penalise K wholesale.
3. **Choose K by held-out fit, with chance-adjusted stability as the gate; keep the knee within K.** Do not choose K by
   hypervolume (it inherits the capacity effect). The null-calibrated elbow is a cheap second opinion.
4. **Search.** At trial scale (K 2-6, fits in seconds) trying every K is not the bottleneck; the cost is the many
   Optuna trials per K, and with one tuned parameter Optuna is effectively random search (CLAUDE.md §4.12), so a small
   fixed grid of that parameter per K would save more. At full scale, where K may be 10-50: a coarse-to-fine K grid
   (2, 4, 8, 16, 32, then refine), optionally narrowed first by a spectral pre-estimate on article-level matrices
   (eigengap or Bethe Hessian; Le & Levina 2015). Warm starts (initialise K+1 from K by splitting the community with
   most residual) and relevance pruning (one fit at a large K with a group penalty on community mass) only as
   experiments: the first adds path dependence, to which this pipeline is sensitive (CLAUDE.md §4.25 update); the
   second moves the choice into a hyperparameter and overlaps with low-mass communities (ticket 86).
5. **Temporal.** T2's free K uses the same criteria; the planned with/without-prior comparison of the chosen K (ticket
   105, test T6) checks whether the prior biases K.

### 6.6 Open for the owner

Whether to replace hypervolume as the K selector; which held-out design (fraction and masking per relation, CLAUDE.md
§10 item 1); whether to add the null-calibrated elbow; the K range and search scheme for the 2020/2021 trial and for
full scale.

### 6.7 Update 2026-10-14/15: literature check, the hold-out procedure, what is agreed

**Corrections to 6.4/6.5 and to the discussion, found by the literature check:**
- Edge cross-validation (Li, Levina & Zhu 2020, *Biometrika* 107(2)) guarantees, asymptotically, that it does **not
  choose too few** communities; the authors state cross-validation gives no protection against choosing **too many**.
  The assistant had said it tends to underestimate K; that was wrong. The parsimony comes from the one-standard-error
  rule, not from the method.
- DFMF (Žitnik & Zupan 2015), the closest published relative of our model, chooses each rank in a preset range by
  repeated halving (test midpoint and ends, keep the better half), judging explained variance, residual sum of squares
  and the cophenetic coefficient, taking the rank where the cophenetic coefficient starts to fall (as summarised by the
  search; full text not read).
- Squires, Prügel-Bennett & Niranjan 2017 (MDL rank selection for NMF) is in *Neural Computation* 29(8); per its
  institution's summary it argues cross-validation is often impractical and "rarely works" for NMF.
- Klami, Bouchard & Tripathi 2014: group sparsity infers whether each factor is shared or private to one matrix; not
  confirmed that it also chooses the total number of factors.

**Methods found (sources verified 2026-10-15; details from abstracts or summaries unless stated):**

| Family | Method | Fit for this model |
|---|---|---|
| Hold-out | Edge cross-validation (Li et al. 2020): ~10% of all node pairs held out, empty ones included; 3 random splits, or 20 repeats keeping the most frequent choice; squared error, deviance or AUC; weighted networks covered | General enough; full text read for these details |
| | Node cross-validation (Chen & Lei 2018) | Much worse than edge CV in harder settings (one simulation: 49% vs 0% correct) |
| | Bi-cross-validation (Owen & Perry 2009) | Reported unstable in practice (Kanagal & Sindhwani 2010) |
| | Cell-wise ("imputation") CV for NMF | Most accurate metric in a comparative study, "no solution worked perfectly" |
| | **solrCMF** (Held, Lindbäck & Jörnsten 2024, arXiv): collective factorisation, cell-wise 10-fold CV per data matrix, MSE, one-standard-error rule | **Closest precedent for 6.5's proposal**; full text read for these details |
| | Linked Matrix Factorization (2017): cell-wise CV, ranks raised one at a time until the error stops falling | Forward-search variant |
| Stability | Consensus/cophenetic (Brunet et al. 2004); proportion of ambiguous clustering (Șenbabaoğlu et al. 2014) | Șenbabaoğlu et al. show consensus clustering finds "stable" clusters in data without structure — supports judging stability against chance; stability tends to favour coarse K (nmfkc documentation) |
| Model-based | ARD-NMF (Tan & Févotte 2013, *TPAMI*); MDL for NMF (Squires et al. 2017); layered and weighted SBM with MDL (Peixoto 2015, *PRE* 92; 2018, *PRE* 97); group-sparse CMF (Klami et al. 2014) | Different frameworks; usable only as independent checks |
| Tests | StGoF (Jin, Ke, Luo & Wang 2023, *JASA*); multilayer tests and modularity (2024-26 preprints) | Built for hard memberships (StGoF overestimates K with many mixed nodes) or for several layers over one node set; single-layer methods "can not be immediately applied" to multilayer data |

No method was found for exactly this setting (soft memberships, many entity types, many relations). Real-data results
in the literature are imperfect and criteria often disagree.

**The hold-out procedure (as explained to the owner 2026-10-15):**
- What is hidden: a random share of the *cells* of each relation matrix, every cell (empty or not) with the same
  chance; never entities. Empty cells must be included, or a model predicting ties everywhere would pass.
- How: hidden cells are left out of the loss through a mask (no value, not 0). Only for the NNDSVD start, which needs a
  complete matrix, are hidden cells set to 0 and visible values scaled by 1/(share visible), as in edge CV. In code: the
  trace-trick loss minus the hidden cells' terms.
- Scoring: mean squared error between the model's value and the true value on the hidden cells; weighted values are
  not a problem. Reported per relation, combined with the training weights, and separately for hidden ties and hidden
  empty cells.
- An entity's last tie is never hidden (single-tie entities then contribute no hidden cells; stated as a limit).
- Weights (idf, damping, normalisation) are computed from the full data and treated as fixed (a small leak, stated).
- Repetition: hidden share and number of folds are linked (k folds hide 1/k each); alternative: repeated random 10%
  splits. **Deferred (owner).**
- Choice of K: smallest K whose mean held-out loss is within one standard error of the best (as in solrCMF).
- During K selection a small λ_z_offdiag grid replaces the full Optuna search; Optuna and the knee run at the chosen K.
  Trial estimate: 9 K × 5 splits × 3 λ × 2 seeds ≈ 270 fits per approach and slice.

**Agreed (owner, 2026-10-15):** the hold-out is used at least in the trial; the trial also tests a coarse grid (owner's
proposal: K = 3, 5, 8). Proposed (assistant): run the full grid 2-10 anyway and replay the coarse search on its results
(look only at 3, 5, 8, refine around the best), so the coarse search is checked against the full grid at no extra cost.

**Still open:** folds; the T1→T2 order (T2's K chosen from fits without the prior, then the prior run at that K) and
whether K should be chosen automatically at all — the owner's concerns (2026-10-15): later slices may grow by thousands
of articles and need several new communities, so a ±1 check is too narrow; and the criteria may disagree about K.
Planted worlds (validating the K procedure; calibrating the regulariser λ and the temporal prior's weight) are proposed
and under discussion; owner's concern recorded: if they were built from fitted T1 profiles they would inherit the
model's error — the proposal draws the truth synthetically and borrows only sizes, degrees and weights from the data.

### 6.8 K selection — decisions (owner, 2026-10-17)

- **Decision protocol (decided).** Each measure has one role, fixed in advance: (1) stability against chance (Track A/B,
  ticket 95) is the **gate** — a K whose solutions do not reproduce is excluded; (2) held-out fit with the
  one-standard-error rule defines the **band** of K values the data cannot tell apart; (3) inspection and the text
  check **choose within the band**, with reasons recorded; (4) hypervolume plays **no role in choosing K**, only in
  choosing the knee within a K. Disagreement rules: if no K in the band passes the gate, take the largest K below the
  band that passes, and flag it; if the band is wide, report it as a range and give the main results at two
  resolutions; always check the substantive conclusions at neighbouring K.
- **Trial K range (decided):** full grid K = 2-10 per slice; the coarse search (3, 5, 8, then refinement around the best)
  is replayed on those results to check it against the full grid at no extra cost.
- **Temporal variants (decided):** option 2 and option 2 with smoothing (§7.4) are fitted separately, so each chooses
  its own K per slice.
- **Hold-out in the trial (owner, 2026-10-17):** compare three schemes — 5-fold (20% hidden per fold, every cell hidden
  once), 10-fold (10%), and relation-by-relation (hide 20% of one relational matrix's cells while the other relations stay complete,
  as in De Bacco, Power, Larremore & Moore 2017, *PRE* 95, 042317) — and see how each behaves. Empty cells are hidden at
  the same share as ties. **Per-entity cap (approved where pertinent):** no entity loses more than one-third of its ties in
  a fold; an entity's last tie is never hidden. Literature range of held-out shares in networks: 5-20% (Vallès-Català et
  al. 2018: 5%; Li, Levina & Zhu 2020: 10%; De Bacco et al. 2017: 20%); a larger share favours selecting the right model
  (Shao 1993), a smaller one keeps sparse data fittable (Vallès-Català et al.; Ghasemian, Hosseinmardi & Clauset 2020).
- **Hold-out scheme comparison (owner, 2026-10-17):** run on one combination only, social Approach 1 (author facet: the most relations); the chosen scheme is then used everywhere.
- **Grid and coarse search both run in the trial (owner, 2026-10-17, confirming the trial range above).**
- **Still open:** whether a small λ_z_offdiag grid replaces the full Optuna search while K is chosen (the "K-selection
  stage" / "model-selection stage" proposal, to be re-explained); how the smoothing weight is set.

## 7. Temporal prior under ticket 107 — owner-requested checks (2026-10-15)

### 7.1 The distance in the prior: compare KL with bounded alternatives (owner, 2026-10-15)

The temporal prior (CLAUDE.md §4.25) penalises KL(T1 membership ‖ T2 membership) for persisting entities. KL is
defined for soft profiles (any probability vectors; non-integer values are no issue), and MetaFac and FacetNet use it,
but it weighs kinds of change unevenly. Example, T1 profile (0.7, 0.3):

| T2 profile | change | KL(T1 ‖ T2) | Jensen-Shannon (max ln 2) |
|---|---|---|---|
| (0.5, 0.5) | more mixed | 0.08 | 0.02 |
| (0.3, 0.7) | main community swapped | 0.34 | 0.08 |
| (0.99, 0.01) | specialised in the old main community | 0.78 | 0.10 |
| (0.01, 0.99) | old main community abandoned | 2.62 | 0.32 |

- KL judges ratios, so losing a minority share costs more than a swap: it would resist **specialisation** more than
  **migration**. It is unbounded: leaving a community completely costs without limit (floored at 1e-12).
- Its asymmetry is deliberate: T2 mass on a community where T1 had none costs nothing directly, which keeps emergence
  free. A symmetric measure (JS) charges for that too, but a bounded amount.
- Under the squared-error data term KL has no Dirichlet pseudo-count meaning (§4.25 point 2), so the choice is not
  forced by the model.

**Decided:** in the planted two-slice calibration worlds, compare KL with at least one bounded alternative —
Jensen-Shannon divergence and/or Hellinger distance — at matched strength (each at its own calibrated weight). Add a
planted **specialisation** scenario (persisting entities concentrating on their old main community) to the existing
growth / migration / split / merge / emergence scenarios. Compare: recovery of the planted changes (migration,
specialisation, split, emergence) and the stability gain. Because JS charges for mass on new communities, the emergence
scenario must be checked under the JS arm in particular. Cost: one or two extra arms on worlds built anyway.

### 7.2 T1↔T2 matching: one-to-many, graded (a transition matrix), plus descriptive labels — DECIDED (owner, 2026-10-16)

**Replaces** the one-to-one Hungarian matching of CLAUDE.md §4.25 (each T1 community paired with at most one T2
community, a pair kept or dropped).

**Why.** T2's K is searched over its full range, not around K₁ (2026-10-15), and the corpus grows 2-4× per year, so
splits are likely. One-to-one matching can pair a T1 community A with only one of its children: A's persisting members
are pulled towards that one child, the other children look new, and the split is hidden — the "artificial emergence"
risk already recorded in §4.25. Merges have the mirror problem.

**The rule.** Every T1 community A and T2 community B get a link weight w(A→B) in [0, 1]: the share of A's persisting
members' membership mass that lands in B, counted only above its own chance level (row-shuffle null, as in ticket 95),
so a chance-level overlap gives exactly 0; then normalised over B for each A. A persisting entity's prior in T2 terms
is its T1 profile multiplied by this table: a transition matrix, the form probabilistic dynamic community models use
for community change (e.g. Yang et al. 2009, cited by MetaFac). Graded rather than binary: no hard threshold where a
link jumps from 0 to full strength; splits and merges come out naturally; weak evidence gives a weak pull.

**Known costs (accepted as the least wrong option for a growing corpus):**
- K₁ × K₂ candidate links instead of at most K₁ pairs: more chance links, so the chance correction must account for
  the number of links tested (the selection-aware null of the 2026-10-07 update, extended to all links).
- The pull is divided among an old community's descendants ("stay somewhere among A's descendants"): weaker, so less
  continuity is bought at a given weight.
- Splits and merges together form a web, not pairs; reporting is harder (handled by the labels below).
- Circularity, shared with the old matching: the weights come from the T2 fit itself at the freeze epoch, so the prior
  partly reinforces what the fit was already doing.

**Descriptive labels (approved, owner 2026-10-16).** After each T2 fit, each T2 community is labelled from where its
persisting members' mass came from: *continues* A, *descends from* A (one of several children of a split), *merges* A
and B, or *new*; each T1 community without a descendant is *dissolved*. Reported by facet type (semantic, people,
venues/institutions), because each kind of continuity means something different.

**Order of work:** the matching rule is fixed before the prior's weight is calibrated (a different matching changes what
the prior does). The temporal architecture itself is reopened (owner, 2026-10-16: expansive growth); see the persistence
measurement, to follow.

### 7.3 Temporal design: options compared (discussion 2026-10-15/16); owner prefers option 2

**Why reopened.** The corpus grows 2-4× a year (2020: 91 articles … 2025: 10,058), and entity persistence is low
(CORPUS_STATISTICS.md §9.11): about nine in ten entities are new in every slice (child hyperedges 2-11% persisting,
parents ~1%, authors 3-10%, journals 16-58%, affiliations 13-59%). About half of the ties touch a recurring entity, but
mostly through generic phrasing; distinctive continuity (multi-word, idf-weighted) is 12-28%. An entity-wise prior
(option 1) would act on ~5% of entities, dominated by the least distinctive ones.

**Options and the literature's taxonomy** (Rossetti & Cazabet 2018, *ACM Computing Surveys* 51(2), full text read):

| Survey class | Definition (survey) | Here |
|---|---|---|
| Instant-optimal | communities at t depend only on the data at t; then matched across steps | option 2; option 3b |
| Temporal trade-off | communities at t balance the data at t against the past | option 1: the prior (MetaFac, FacetNet, CLAUDE.md §4.25) |
| Cross-time | one partition searched for all steps at once | option 3a: one joint factorisation |

The survey: instant-optimal methods' main weakness is that an algorithm's own instability cannot be told from real
change (remedies: track stable community cores, or match all steps at once); most cross-time methods have a fixed number
of communities and no merge or split. 3a is therefore set aside (one K for the whole period; a persisting entity has one
membership for the whole period); it remains the natural home for cross-slice citation ties if those are ever added.

Terms: *step community* = a community found by fitting one slice alone; its *profile* = each active entity's loading on
it (weighted membership); *dynamic community* = a community followed over slices, made of step communities;
*recurring entity* = one that can appear in more than one slice (child hyperedges, parents, journals, affiliations,
authors; never articles). Social **Approach 1/2** (with/without author facet) is a separate axis from these temporal
**options**. Community change types are called **scenarios** (owner; Palla et al. and Greene et al. call them events).

**Shared layer 1 (options 2 and 3b).** Each slice is fitted alone with its own K_t, chosen by the agreed procedure
(hold-out, stability gate, one-standard-error rule). Both options link step communities across slices only through
recurring entities; the article part of a community plays no role in the linking.

**Option 2 — step-by-step tracking** (Greene, Doyle & Cunningham 2010, full text read). Each first-slice step community
starts a dynamic community; its *front* is its latest step community (not a Pareto front). Each new step community is
compared with every front; a pair is linked if the similarity exceeds the link threshold. Greene et al.: Jaccard overlap
of hard member sets (overlap allowed, no graded loadings), threshold θ set by hand, θ ∈ [0.1, 0.5] tested, low θ (≤ 0.3,
best 0.1) best on planted benchmarks; death after d = 3 unobserved steps. **Our adaptation:** soft profiles; the similarity
is the §7.2 link weight (or cosine); the threshold is replaced by a chance floor (entity-shuffle null, ticket 95), per
facet type. Scenarios: one link = continuation; one front linked by several = split; several fronts linked to one =
merge; no link = birth; front unlinked for d slices = death; >10% size change = growth/contraction. Chaining compares
each step with its latest predecessor, so gradual **drift** is followed (A → A′ → A″ even if A″ shares little with A).
Assumes: continuity is local and gradual; time order matters; layer-1 communities are stable enough to compare.

**Option 3b — a second factorisation over all slices** (Greene & Cross 2017, full text read; they track topics, not
heterogeneous communities). Table **B**: rows = every step community of every slice (Σ K_t rows); columns = recurring
entities; entries = the step community's loading (Greene & Cross keep each row's top t = 10-20 terms, rest 0). NMF
B ≈ U · V with k′ components:
- **U** (step communities × k′): one row per step community, **one column per dynamic community**; entry = how much
  that step community belongs to that dynamic community.
- **V** (k′ × recurring entities): one row per dynamic community (a single profile for the whole period),
  **one column per recurring entity**; entry = that entity's weight in that dynamic community.
Greene & Cross choose each window's k and k′ by a coherence score (k′ range 25-90) and assign each window topic to its
maximum-weight dynamic topic (hard). Time order is not used. Scenarios read from U: birth/death = first/last slice with
a step community; split = two step communities of one slice in one dynamic community; merge = one step community
loading on two dynamic communities (soft weights only; invisible under hard assignment). Each step community is compared
with a shared time-free centre, so strong drift shows as a break. Assumes: a dynamic community has a recognisable
profile over the whole period; time order does not matter; each step community counts as one row regardless of size
(later, larger slices with more step communities shape V more).

**Choosing the number of communities:**

| | Option 2 | Option 3b |
|---|---|---|
| per slice (K_t) | agreed procedure, free per slice | same (identical layer 1) |
| number of dynamic communities | not chosen: results from the linking | chosen: k′ (Greene & Cross by coherence; here by our procedure on B: hold-out cells of B + seed stability; cheap, B is tiny) |
| extra decisions | link threshold or chance floor; d (slices before death) | k′; top-t truncation; measurement U (hard or soft cut-off) |
| wrong choice | too low: spurious continuations; too high: spurious births/deaths | k′ too small: new themes forced into old (false continuity); too large: continuations break |

**Intermittence** (a community absent for a slice, then back) is unrealistic in a field growing 2-4× a year (owner).
Option 2 can rule it out (d = 1) or check it (d = 2, count cases); 3b ignores order, so it can only be checked afterwards.

**Against the article's assumptions:**

| Assumption / feature | Option 2 | Option 3b |
|---|---|---|
| K changes over time | yes, per slice | yes, per slice |
| expansive growth | new step communities simply start chains | later slices give more rows; V leans to recent themes |
| modest distinctive continuity (12-28%) | a weak real link per step suffices | every step community must resemble one shared profile |
| fast-moving field (ChatGPT vocabulary break) | drift and breaks shown step by step | breaks and drift both show as new dynamic communities |
| soft, heterogeneous communities | soft similarity + per-facet chance floors (our adaptation) | per-facet block weighting in B (our adaptation) |
| intermittence unrealistic | can be ruled out | only checked afterwards |
| layer-1 instability | affects every link; mitigated by profiles from reproducible members only ("cores") | same, slightly dampened |

**Trade-offs.** Option 2: explicit drift and all scenarios incl. merges; simple, auditable rules; reuses §7.2 link
weights and labels; no extra factorisation; established (the survey's typical instant-optimal example). Against: only
consecutive slices compared, so one wrong link propagates down a chain; long-range relations only via the chain; the
threshold/chance floor is a decision. Option 3b: one global view (a weak step does not decide alone); long-range
recurrence visible directly; k′ chosen with our usual procedure. Against: merges invisible without soft weights; drift
penalised; time order ignored; one more choice and one more seed-dependent factorisation; less established for
heterogeneous communities. Main trade-off: following change step by step (2) vs identifying lasting themes over the
whole period (3b). Both can be computed from the same layer-1 fits.

**Owner (2026-10-16): option 2 fits the article's assumptions and goals better.**

**Mechanisms that would no longer fit, or would need changing (under 2 or 3b):**
1. The temporal prior (ticket 105, `chunk13v10.py`) is unused: fits are independent per slice. Its calibration and the
   KL vs bounded-alternative comparison of §7.1 become moot for the prior; the same question returns as the choice of
   similarity measure between profiles.
2. The §7.2 graded link weights become option 2's similarity, computed after the fits instead of steering T2; the
   descriptive labels map onto option 2's scenarios (for 3b they would be derived from U).
3. The planted two-slice worlds change purpose: from calibrating a prior to checking that the tracking recovers planted
   scenarios. 3b needs at least three slices.
4. The 2020/2021 trial cannot tell 2 from 3b (with two slices both reduce to linking two sets of communities); three
   slices would be needed (e.g. 2020, 2021, 2022: 91, 385, 744 articles).
5. Per-slice idf (ticket 106) stays necessary but weights the same entity differently in each slice: profiles must be
   compared after normalising each, or links reflect weighting rather than membership.
6. Global entity indexing across slices (chunk12 design) must be kept: both options need an entity to carry the same ID
   in every slice.
7. Social Approach 2 (no author facet) cannot use authors to link slices; authors carry 5-13% of author ties' continuity
   (§9.11) — a small but real loss for "same people" continuity.
8. Seed instability: both options compare single fits; using only reproducible members (per-entity Track A/B) or a
   consensus over seeds becomes a new step before the linking.

Sources: Rossetti & Cazabet 2018 (arXiv 1707.03186); Greene, Doyle & Cunningham 2010 (ASONAM; UCD report); Greene &
Cross 2017 (arXiv 1607.03055); Palla, Barabási & Vicsek 2007 (*Nature* 446).

### 7.4 Temporal options to test, year definition, and the production/visibility reasoning (2026-10-17)

**Decided (owner, 2026-10-17): the trial tests two temporal options.**
1. **Option 2 (clean):** each slice is fitted on its own articles and their ties only; step communities are linked
   across slices afterwards (graded links with chance floors per facet type, §7.2; scenario labels).
2. **Option 2 with temporal smoothing of the previous slice:** the fit for slice t also includes slice t−1's articles
   and all their ties, multiplied by a factor γ < 1. Linking as in 1.
Option 2 corresponds to MetaFac's α = 0 baseline ("MF"). The smoothed variant belongs to the survey's "temporal
trade-off" class (a sliding window carrying *data*), unlike MetaFac's prior, which carries the previous *model*, acts
only on persisting entities and needs matching. The MetaFac-style prior (ticket 105) is not part of either: options 2
are instant-optimal by definition; the prior would act on ~5% of entities, mostly generic ones (CORPUS_STATISTICS.md
§9.11); MetaFac assumes the same entities and a fixed K; and it imposes the continuity we want to describe (ticket 105 T3
showed it hiding splits). γ, and whether γ is fixed or estimated, is not yet decided. The owner will also discuss both
options with colleagues.

**Year definition — proposed (assistant): OpenAlex `publication_year`.** It is available for all but 22 articles,
equals the electronic-publication year for 98.5% of articles, and was used in every slice count recorded so far (only
§9.3's by-year byline table used PubMed electronic-else-print, which agrees for 97.9%). CORPUS_STATISTICS.md §9.12.

**Recorded, not used now (owner, 2026-10-17): production date vs visibility date.**
*Reasoning.* An article has a production time (written, submitted) and a visibility time (published, readable by
others); slices by publication year use the observer's clock. An article plays two roles: as a *product* it expresses
the landscape its authors could see while writing, plus their own contribution; as a *resource* it joins the landscape
from publication on. The vanguard of the research front (work written at the same time) is largely invisible to
authors, so co-membership of a community does not require mutual awareness (communities here rest on shared
associations, venues and institutions, not interaction; consistent with an idea enacted similarly in several places),
but influence can only run from the visible to the not-yet-written.
*Measurement idea.* Production slices by received date (87% coverage, §9.12); landscape L(τ) = articles visible before
τ (by e-publication date). Each recurrence of an entity can then be classified as *inherited* (its earlier use was
visible before the later article was produced) or *parallel* (not yet visible: independent emergence, Merton's
multiples, or a common outside source), splitting observed continuity into possible uptake and convergence.
*Why not now (owner):* the received → publication lag (median 140 days) varies by discipline and journal; writing can
take years, with intermediate results shown at conferences and seminars; preprints make work visible earlier than
e-publication; received is the latest, not the earliest, point of the writing. To revisit in later articles or if
reviewers ask.

**Slice boundaries (owner, 2026-10-16/17).** Calendar boundaries are arbitrary except where a rupture anchors them
(ChatGPT, 30 Nov 2022, visible as the dip in distinctive continuity, §9.11). Shifting boundaries by months or changing
slice length can change the communities found (the modifiable temporal unit problem; Sulo, Berger-Wolf & Grossman 2010).
Candidate response, not decided: report only scenarios that survive shifted boundaries (e.g. January vs July starts,
12 vs 18 months).

### 7.5 Planted worlds: how they would be used (explained 2026-10-17; role and limits per owner)

**Architecture deferred (owner, 2026-10-17):** a robustness check run after the analysis; its exact design is discussed later. Open question for then: how well the generator reproduces higher-order patterns of the data, and whether specific synthetic-data methods exist for heterogeneous, soft-partition networks.

**Role (owner):** a validation / robustness check of the procedures, not a step that produces results. It is still the
main evidence that the K procedure works for this model type, for which no published validation exists, so it supports a
methodological claim (appendix material).

**Procedure.** (1) Skeleton from a real slice: entity sets of one social approach's relations (each approach validated in
its own representation, never against the other), each entity's number of ties per relation, the weighting rules.
(2) Planted truth: K_true; each entity's true profile drawn from a Dirichlet distribution (two mixing levels); per relation
a community-to-community propensity table (e.g. 0.8 within / 0.2 across, and a harder 0.6 / 0.4). (3) Ties: each entity
keeps its real number of ties per relation; partners drawn with probability ∝ the partner's real degree × the profiles'
overlap through the propensity table. (4) Our procedure runs unchanged. (5) Scoring against the truth.
Uses: **U1** does the K procedure (hold-out, stability gate, one-standard-error rule) recover K_true (or put it in its band),
and how close are fitted to true profiles per facet; **U2** multi-slice worlds (persisting entities in the measured
proportions, §9.11) to test the linking, fitted at the true K. Cost: U1 ≈ 100-150 fits in a reduced design (1 mixing level,
2 planted K, 2 worlds, coarse K grid); U2 tens of fits.

**What the generator reproduces and what not.** Reproduced: each entity's exact number of ties in every relation (so an
entity's degrees across relations keep their real correlation), approximately the partners' degrees, the weight
distribution. In the FINDINGS §25 version real weights are *shuffled* onto the new ties, which breaks the link between a
tie's weight and its endpoints (damping by author count, idf by document frequency). **Improvement adopted for planning:**
generate tie counts, then apply chunk12v3's own weighting rules, so weights relate to degrees exactly as in the real
matrices. Not reproduced: co-author cliques, nesting of child hyperedges in parents (sentence structure), topical
clustering of journals, the fact that one article's ties in different relations come from one text.

**Scenarios are interpretations (owner, 2026-10-17).** Under soft membership there is no established quantitative
definition of split, merge etc. (Palla et al. and Greene et al. define them on crisp sets), and soft partitions allow
more nuanced ideal types of redistribution of loadings. So U2 does not score scenario labels. It plants a **known
redistribution of membership mass between communities (a true transition table)** and checks how well the estimated
graded link weights (§7.2) recover that table; scenarios remain an interpretive interpretation of the recovered table.

## 8. Agenda: revisiting the optimisation mechanisms (recorded 2026-10-19, owner)

Purpose: before the trial, decide for every in-loop weight and outer-loop penalty whether to keep, recalibrate,
redesign, move between loops, or drop it; then decide whether Optuna stays. Nothing is run until the prerequisites
are done, so every test runs on the real trial data.

### 8.0 Inventory (from CLAUDE.md §4, §8; FINDINGS)

**Inner loop** (changes what a fit converges to):

| Mechanism | What it does | Current | Toy evidence | Problem type |
|---|---|---|---|---|
| Off-diagonal coupling λ_z_offdiag | penalises ties between different communities in Z | only Optuna-tuned weight (1e-4–1) | inflates auth/affil collinearity (0.26 → 0.70 → 0.87 at 0/0.05/0.5); pushes against shared semantics (§9); no consistent lever on shared-term concentration | side effects; role unexamined |
| L1 sparsity λ_l1 (tickets 73/77/78) | mean of all U_norm entries | fixed 0 | penalises column concentration, not row concentration; spread memberships at every weight, cost fit; the "hairball" it targets did not occur | mechanism design |
| In-loop domain balance (ticket 82) | per-community social vs semantic membership share, dead band ±0.15 | weight 0 | 1 of 20 settings beat seed noise; weight 5 broke convergence; input carries no signal on the toy (FINDINGS §25) | data/input; toy noise floor |
| Concentration floor (ticket 102) | pushes shared semantic entities to spread as far as their articles do | 0.1 / 0.8 / warm-up 300 | shared-but-exclusive 25% → 3%; spreads niche words (ticket 103); gradient leak onto other rows (ticket 105 T1g) | side effects; defined on words |
| Word-similarity regulariser (ticket 107) | pulls hyperedges with shared words together | new | — | calibration |

Also: early stopping (two-part test), extended epochs (ticket 96), initialisation.

**Outer loop** (scores finished fits; Optuna's second objective; decides front and knee; changes no fit):

| Penalty | What it does | Weight | Toy evidence | Problem type |
|---|---|---|---|---|
| Collapse | largest community's share of reconstructed mass > 0.60 | 1 | fired 2/12 cells, only K = 2; fixed threshold means different things at each K | threshold, K-dependence |
| Coherence | anchor-relation Z diagonal cohesion, weakest community < 0.50 | 0 | never fired; gauge-dependent input | input validity |
| Item attribution (Penalty_A) | do the semantic items a community's articles use belong to it | ½ of semantic_pen | with Penalty_B, most of Optuna's 2nd axis | re-specify propagation paths (atoms gone, child/cousin merged) |
| Shared-term concentration (Penalty_B) | shared entities > 0.85 in one community, × sharedness | ½ of semantic_pen | 21% of shared entities > 0.9 without the floor; λ_z no lever | re-specify facets |
| Domain balance (outer) | as in-loop | 0 | planted: ~0.10 regardless of truth | data/input |

Aggregation: unweighted sum (ticket 35). **Diagnostics only:** low-mass ("ghost") communities (ticket 86; no noise floor),
unengaged entities (ticket 100), auth/affil collinearity, Track A/B (now the K gate).
**Linked pairs:** concentration floor ↔ Penalty_B; in-loop ↔ outer domain balance. **Opposing pushes:** the concentration
floor spreads shared entities; a row-sparsity redesign of L1 would concentrate them.

### 8.1 Prerequisites (owner, 2026-10-19)

- **P1 — data quality check and improvement:** author matching where applicable; checking that the postprocessing
  (G3) worked exactly as intended; related input checks.
- **P2 — weighting inside each relation matrix and building the chunk12v3 relation matrices** for the trial,
  following the decided representation and options. Weighting changes the inputs most mechanisms read (idf decides
  which entities count as shared; per-relation scaling sets domain shares and λ_l1's useful range; weights set the
  scale of every noise floor).
- Then: adapting the model code (masked loss, new facets, same-facet relation, regulariser, re-specified penalties).

### 8.2 Agenda

1. **Principles** (one discussion, no data needed): (a) what each layer is for — in-loop terms shape fits, outer
   penalties rank finished fits, diagnostics describe; (b) when an outer penalty gets an in-loop counterpart — proposed
   rule: only if an independent check can show the counterpart does the right thing (ticket 102's text check), else it
   only lowers its own score (ticket 82's exploit); (c) every threshold set against the measured seed noise of its own
   quantity on trial data, and checked for K-dependence (§6.5 point 2); (d) what counts as "working": fires on real
   data; moves its target beyond seed noise; an independent check agrees; acceptable cost in fit and convergence.
2. **Mechanism by mechanism** (purpose under ticket 107; re-specification for the new facets; toy evidence; options:
   keep / recalibrate / redesign / move between loops / drop; what the trial must measure):
   (a) off-diagonal coupling; (b) L1 sparsity — drop or redesign as row sparsity, with its interplay with the floor;
   (c) concentration floor — new facets, gradient leak, how "shared" is computed (ticket 103), interplay with idf;
   (d) domain balance in-loop and outer — signal at trial scale, recalibrated band, sensitivity, or drop;
   (e) collapse — K-aware threshold, possibly merged with low-mass detection into one mass-distribution check;
   (f) coherence — gauge-free redesign or drop; (g) Penalty_A — propagation paths for child × parent and child ×
   article, parents as targets (ticket 66); (h) Penalty_B — facets, 0.85 threshold, relation to the floor;
   (i) low-mass communities — outer check or diagnostic; (j) word-similarity regulariser calibration;
   (k) aggregation — unweighted sum or weights (ticket 35).
3. **Placement map:** one table — each mechanism in-loop / outer / diagnostic / dropped, with a value or calibration rule.
4. **Optuna decision:** with the map known — how many weights remain tuned and how many penalty components rank fits —
   decide whether Optuna's multi-objective search stays or a grid suffices.
5. **Trial test design** for the points that need data, judged by 1(d); folded into the trial procedure.

### 8.3 P1 progress and decisions (2026-10-19)

Scripts: `fullscale_pipeline/corpus_statistics/trial_p1_checks.py`, `trial_institution_lineage.py` (read-only except
an OpenAlex institutions fetch, cached in diagnostics).

- **E, trial article set (owner):** research articles and all reviews (narrative, systematic, scoping,
  meta-analyses); OpenAlex `publication_year`. Excluded: 13 editorials/letters/comments in 2021. The 5 articles of 2021
  without a PubMed ID (type not available from PubMed) were checked by OpenAlex type (all "article") and by reading
  their texts: four research papers, one survey / research-agenda paper (PMC8523728, header classification "survey
  articles") — all included (owner). **Trial: 2020 = 91 articles, 2021 = 372.**
- **F, C:** coverage is high (2020/2021: 99% of articles with an OpenAlex institution ID and with an author whose
  OpenAlex ID or ORCID we know; 95-98% of bylines with a known author ID; 96-97% with an institution ID); every trial
  article has an NLM journal ID; 148 journals, no title or ID duplicates.
- **D, G3 invariants (automated):** 0 violations of every rule checked (6,821 units, 8,137 parents). 9 parents hold the
  same word set twice (e.g. "DistilBERT: DistilBERT is…", "from dataset to dataset"). **Decision (owner):** these are
  genuine; with hyperedges as the units, a repeated hyperedge in a sentence counts twice, as the text was written.
- **D, observation (owner asked to record):** "BERT_base has less parameter information compared with BERT_large"
  becomes `(focal_he bert/C/focal)` and `(sibling_he bert/C/focal)`: G3's canonical focal terms map both variants to
  `bert`, so the base/large contrast is lost. More generally, lemmatisation and canonicalisation merge forms the authors
  kept apart. **For interpretation (owner):** once the model has run on the processed, lemmatised words, community
  descriptions should be traced back to the original wording (G3 keeps, for every atom, its source words and token
  positions), so that measurements are made on what authors actually wrote.
- **B, institutions (owner: use the higher-level entity, for a denser network):** 817 institutions on trial bylines,
  all fetched. Finding: OpenAlex `lineage` lists all ancestors (sorted by ID, not by level); institutions often have
  several parents (joint research units, e.g. Institut Necker: CNRS, Inserm, Université Paris Cité); and the registry
  data has errors (CONICET listed under a geodetic observatory). "Top of the lineage" is therefore not well defined;
  the rule is being decided. 86 institutions have a parent present; 64 "related" (not parent-child) pairs among
  top-level entities (often university–hospital) stay separate under any lineage rule.

**P1 results, continued (2026-10-19).**
- **A, author linking checks** (`name_linking_checks.py`, `pmc_vs_pubmed_authors.py`): (A1) linking bylines without an
  ID *to each other* (hide-and-recover, 3 random draws of 8,374 hidden bylines): with the current name key, precision
  0.85-0.94, recall 0.88-0.92; 0.30-0.65% of the hidden bylines end up in a wrong pair. (A2) name-key variants: surname
  + first given name (current) is the best balance; first initial only doubles to triples false merges (precision
  0.63-0.77; 6.2% of single-article people falsely linked to a known person vs 3.5%); all given names loses recall
  (0.81-0.85) for no gain in precision. Linking to a person whose ID we know, current key: 83.7% correct, 0.4% wrong
  among people with 2+ articles; 3.5% of single-article people linked (upper bound of false merges, part are OpenAlex
  profile splits). (A3) PMC full-text author lists vs PubMed's: 97.3% of PubMed authors found in the PMC header
  (trial 99.8%); the header lists more lines in 48% of articles because it also carries reviewers, titles and author
  biographies, and is cut at 120 lines (very long author lists). PubMed's list is the cleaner source; no sign of
  authors missing from it.
- **B, institutions (option 4, owner):** rule (1), climb to the nearest university parent and never above it, plus a
  hand review of every trial institution with a university parent: `corpus_statistics/institution_review_trial.csv`
  (108 cases: 35 merged, 73 kept, each with its reason; script `institution_review_trial.py`). Merged: sub-units,
  university medical centres and hospitals recorded as part of the university, joint research units with one
  university parent, one duplicate record (Université Jean Monnet). Kept: universities under state systems, federations
  or alliances (57), units with 2+ university parents (8), agencies, national laboratories, health clusters, trusts.
  Two caveats: OpenAlex/ROR record today's structure, not 2020-2021 (e.g. UT Health San Antonio merged with UTSA only in
  2025, kept apart); rule (1) does not merge sub-units of companies or agencies (Google DeepMind / Google, Data61 /
  CSIRO, CNR institutes).
- **D, hand-read sample:** `fullscale_pipeline/g3_trial_sample/sample_30.md` (30 units, seed 107) and
  `reading_notes.md`. Structure coherent; seven points noted, chiefly: atom provenance is per sentence, not per
  hyperedge, when a word repeats (21.1% of trial hyperedges), which limits tracing communities back to the exact
  original words; the same focal term sometimes typed `/en` instead of `/focal` (separate entities); participles as
  the parent's verb group (`use` 9.7% of parents, `base` 1.8%).

**P1 follow-ups (2026-10-19, owner questions on D and A).**
- **A applied (owner):** current method (corroborated rule, surname + first given name) on the 74 trial bylines
  without an ID: 23 linked to a person whose ID we know (all with a shared institution or co-author on other
  articles), 2 ambiguous (not linked), 49 stay their own person; no unlinked-to-unlinked link. Table:
  `corpus_statistics/author_links_trial.csv` (script `author_links_trial.py`).
- **D2, focal terms typed as ordinary words (owner: they should be part of focal hyperedges; investigate):** 177 of
  10,160 focal-term occurrences in the trial (1.7%), in 68 articles, carry `/en` instead of `/focal`. Causes, from
  every case: (a) hyphenated model names containing a focal term (FARM-BERT, CT-BERT, Med-BERT, Bioclinical-BERT,
  Sentence-BERT, bert-base-uncased, roberta-large): G2 keeps such words apart and the focal-mention detector does not
  list the focal part; (b) other spellings: "Bert", "bert", "Roberta" (possibly deliberate protection against personal
  names, to be checked); (c) lists where only some occurrences were listed. Unlisted occurrences also get no parent of
  their own. Fix: to be decided (owner).
- **D3 (owner):** by rule the main verb of the sentence becomes a cousin when the focal term's clause is a participle
  phrase; acceptable for the analysis if sibling and cousin are assigned correctly; at interpretation the main arguments
  may be shown separately.
- **D4.1, numbers and special characters (owner: keep legitimate content, drop formatting remnants):** in the trial,
  numbers in 2.6% of hyperedges (mostly plain-text sizes, counts, scores — kept by the 2026-10-10 decision), decimals
  1.3% (result values), letters+digits 2.4% (names: f1, word2vec, t5, i2b2; and `REFnnnnnn`), years 0.2%, other encoded
  characters 0.3%. Leaks found: PDF ligatures (`ﬁne`, `classiﬁcation`: to normalise, not drop); words glued to
  brackets (`lucene(a`, `rnn)-based`); formula fragments (`o(n2`, `p(st+1|s0`, `t′`, `xα`); stray quote atoms;
  footnote/citation markers left as numbers ("PubMed 1 abstracts", "KeyBERT 12, 28"; the open RL-118 leak); one
  figure-panel caption kept as prose (PMC8490152, 40-atom sibling). Accented names (Fréchet) are legitimate.
  **`REFnnnnnn` tokens are global cited-work IDs** (`citation_works_v2.jsonl`: one ID per work, e.g. REF000001 cited
  in 22 articles), kept by decision (G3 §6 item 6): a narrative citation inside a focal sentence is a partial citation
  link between articles (293 occurrences in the trial).
- **D5, one focal term attached to the wrong clause (PMC9166894.r1.L288.S6.U1):** a parser error, not a G3 rule: in
  "it is imperative that the item generating method—in our case language models—reliably produce items …" graphbrain
  did not build "… method … reliably produce items" as a clause; it left the noun phrase with the focal term and
  "reliably produce items …" as two separate pieces of the argument of "it is imperative". G3 therefore found "it is
  imperative" as the clause governing the focal term (verb group `be`) and put "reliably produce items …" in a sibling.
  With a correct parse the parent would be `produce`, and "it is imperative" a cousin.
- **D6, lone modifier as a cousin:** by rule (G3 §3: focal atoms are left out of cousins). In a sentence with two focal
  occurrences, each parent's cousins include the other parent's clause with its focal atoms removed; "fine_tuning the
  pretrained language model BERT" thus leaves the cousin `(cousin_he pretrained/M/en)` for the second parent.
- **D7, long hyperedges:** 68 of 49,867 trial hyperedges have 20+ atoms; the largest are plain-text lists (models,
  methods, workflow steps) and long argument chains — legitimate — except the figure-panel caption above.

**P1 owner decisions and follow-ups (2026-10-19, RL-149).**
- **A:** approved (current linking method, applied).
- **D4.1 and the caption (owner: approve the handling, implement; the caption must be dropped):** implemented in the G3
  test script and checked on shards 0 and 20 (G3_POSTPROCESSING.md §6 item 9). Not yet run on the corpus: one G3 rerun
  after the D2 decision.
- **D2 (owner: treat hyphenated model names as focal words, other spellings too when LLMs are meant; rerun earlier
  stages if needed; new ids/hashes must not conflict; reprocess misclassified sentences):** the corpus-wide scan shows
  a larger gap than the trial's G3 output: (1) spellings of listed terms — hyphen prefix (XLM-RoBERTa, Med-PaLM,
  CT-BERT) 11,916 occurrences, glued versions (ChatGPT4, ChatGPT3.5) 2,758, plurals (GPTs) 1,194, checkpoint names
  (bert-base-uncased) 3,073, "language-model" 480; (2) a bug: "LLaMA" alone never matched (2,403); (3) "Bert" / "Roberta"
  in articles with LLM evidence are the models (samples read); (4) model names not on the list (DistilBERT, ClinicalBERT,
  scGPT, MedGemma; tools such as BERTopic, BERTScore, GPTZero, Ollama) 46,991 occurrences in 5,180 articles. Few new
  articles; about 9,000 new focal lines from (1)–(3) and 21,000 more from (4). Proposed: incremental rerun (P2 with the
  new matcher; P6 only on new blocks; existing REF ids frozen, new works numbered from REF010556; G2 only on new
  sentences, plus re-parse of sentences where an unlisted name was joined by G2's hyphen rule if (4) is adopted; G3 in
  full; checks that every existing sentence id and hash is unchanged and new ids are disjoint). **Waiting for the owner:**
  fix (1)–(3)?; hyphenated name as one focal atom (`ct_bert`, like `smiles_bert`) or the listed part only?; adopt (4)
  (a definition question: what counts as an LLM)?; the incremental route?
- **D5:** the error is in spaCy's dependency parse used by graphbrain (G2), not in G3: "models" read as the verb of
  "method", "produce" a second clause without a subject. The focal hyperedge in that unit is "the item generating method
  — in our case language models" (`case generate item language_model method our`). Writing the dash-enclosed aside in
  brackets gives the correct parse; a G2 rule for it is possible (re-parse), not measured, not applied.
- **D6:** the rule "focal atoms are left out of the cousins" (G3_POSTPROCESSING §3) comes unchanged from the June toy
  script; no reason is recorded. Inferred purpose: the focal term is the centre of every parent and is in every
  sentence, so in cousins it would make unrelated contexts alike and repeat a second parent's focal term. Relevant to
  chunk12v3, where child and cousin hyperedges share one layer by word set: keeping focal atoms in cousins could make a
  cousin identical to a focal hyperedge. Owner to confirm or revise.
- **Owner decisions, 2026-10-19 (second round; RL-150, RL-151; the full list is in ROLLING_NOTES.md):** D4.1 approved
  (production run with the other G3 changes); D2 groups 1–3 approved, hyphenated names as one atom (`ct_bert`); group 4
  approved with false-positive checks, counting only research articles, historical articles and reviews (draft rule:
  ~97% precision on 150 occurrences; 50 candidate new articles to review); new papers only through missed models, not
  tools; incremental run approved in general, to be launched after the remaining details are agreed; D6 sentence-centric
  parents decided (G3_POSTPROCESSING.md §6 item 10); D5 count approved, after the corpus is fixed. Found on the way:
  B06 (inverted auxiliary) fixed in G3; A12 a test-harness artefact; curly apostrophes after plurals derail spaCy's
  parse in 880 units — a G2 fix with re-parsing proposed for the incremental step.

## Addendum 2026-10-21 — child/cousin ties to parents (owner decisions; details in G3_POSTPROCESSING.md §6 item 11)
- Two relations between the merged child-level facet and the parent facet: **nested in** (child × parent) and
  **co-occurs in the sentence** (cousin × parent), each with its own core matrix and weight, as `M_Child_Parent` /
  `M_Cousin_Parent` in the toy; a regulariser is the fallback if the co-occurrence relation is too sparse.
- Cousin ties in sentences with several parents are not split 1/n; generic, frequent material is to be down-weighted by
  a frequency-based rule tested before use (candidate: tf-idf; conflicts to weigh: §4.21 idf versus shared meaning).
- Provenance carries occurrence rows with typed links (contains / co-occurs / embedded); the builder must use each
  cousin's full parent list (chunk12 kept only the last parent per sentence).

## Addendum 2026-10-22 — model-name granularity and sparsity (owner, to do before M1 weighting is fixed)

G3 now writes one focal atom per model at product-tier level (owner decisions RL-177/RL-179: `gpt_4o` and `gpt_4o_mini`,
`gemini_2_5_pro` and `gemini_2_5_flash`, `claude_sonnet_4_5` are distinct atoms; sizes, base/large, instruct/chat,
dates and snapshot codes are folded away). This splits the counts of a model family over several atoms (e.g.
`gpt_4o` ≈ 32,000 mentions vs `gpt_4o_mini` ≈ 2,500). The family relation is not stored by G3; it can be recovered from
the canonical names (family + version + tier). **To do in M1 (owner, 2026-10-22):** count the sparsity of the
semantic facets (focal atoms, the child/cousin hyperedges they enter, their degree distributions and the share of
degree-1 entities) under different model-merging levels — (a) as written by G3 (tier level), (b) version level (tiers
merged: `gpt_4o_mini` → `gpt_4o`), (c) family level (`gpt_4o` → `gpt`), (d) generic terms only (every named model →
its class, e.g. `llm`) — before the weighting and the choice of level are decided.

## Addendum 2026-10-23 — numbers: members of hyperedges, not of the model (owner)

Owner: numbers are valuable for interpretation but usually meaningless for the modelling; keep them as members of
hyperedges, but leave them out of the modelling (weight 0 or a mask). G3 keeps plain-text numbers as atoms (2026-10-09
decision): 144,599 integer atoms of 1–3 digits plus decimals in the RL-182 output; a sample of 40 read in context: about
5–10% are leaked labels or citation numbers (RL-118), the rest counts and values ("29 of 31", "45 answers", "12 GB").
**To do in M1:** build the entity identity of every hyperedge (the merged child/cousin layer's word-set key, parents'
keys) and every word-level relation or regulariser from the non-number atoms only; the numbers stay in the G3 records and
the occurrence rows, so interpretation shows them. Consequence to state and measure: hyperedges that differ only in their
numbers become one entity ("29 of 31 questions" and "28 of 31 questions" -> one `question` hyperedge), which lowers
sparsity; count it together with the model-merging levels (addendum 2026-10-22). This also settles the RL-118 leak for
the model without a G3 change.

## Addendum 2026-10-24 — first trial: no temporal extension, a subset of the corpus (owner)

Owner, after discussion with colleagues: (1) **the first trial does not test the temporal extension** (option 2 and its
γ variant of §7.4 are set aside for now, possibly returned to later); the trial is cross-sectional. The 2020/2021 slices
(§4) were chosen for the temporal test and are no longer binding. (2) **The trial runs on a subset of the data: one
discipline, or articles around one model or model family**, chosen after looking at the data — articles per model family,
whether OpenAlex or PMC/MEDLINE/PubMed/Entrez metadata reliably separate disciplines — and preferring a part with cleaner
data (fewer missing affiliations, better author identification).
Data look (assistant, 2026-10-24, RL-186 output): 41,753 valid articles, 27,271 of them from the current corpus with
OpenAlex records (author IDs, one OpenAlex field per work, MEDLINE publication types), 14,481 new without any author or
field data yet (B3); institutions fetched only for the 2020/2021 trial. Fields (current part): Medicine 10,391,
Computer Science 5,525, Biochemistry/Genetics/Molecular Biology 3,112, Psychology 1,853, Social Sciences 1,412, Health
Professions 957, Engineering 817, Neuroscience 657; all authors with an OpenAlex ID 72–83% per field; 2024–2026 hold
almost all articles. Families (articles mentioning / the only named family / main family): GPT 20,603 / 10,028 / 16,983;
BERT 9,895 / 3,184 / 6,016; Gemini 4,161; Llama 3,284; Claude 2,988; DeepSeek 2,327; RoBERTa 1,941; ESM 1,162 / 516 /
849; 9,796 articles name only generic terms. Proposed (not decided): a field subset of 1,500–3,000 articles, the field
cross-checked against NLM's journal Broad Subject Terms; no filtering on author-ID completeness (it removes large teams
and 2025 papers disproportionately), author linking instead; before choosing, an OpenAlex fetch for all valid articles
(topic hierarchy, authorships with institutions) and the NLM catalog subjects, to tabulate candidate subsets with their
coverage. Open for the owner: field or family; the discipline source; the fetch; the size.

## Addendum 2026-10-24 — author and institution merging rules (owner, after RL-188)

Decided (owner): (1a) a person split over several OpenAlex author IDs is merged through a shared ORCID; (1d) where the
ORCID PubMed gives (publisher-supplied) and the OpenAlex ORCID of the aligned authorship differ (892 bylines), PubMed's
is used; (2) institutions are climbed to the nearest university parent (never above it, rule (1) of §8.3 B); the hand
review and the treatment of bylines without an institution ID are decided after the trial subset is chosen. Open:
(1b) OpenAlex IDs carrying 2+ PubMed ORCIDs (102 IDs, 522 bylines, 485 articles, 5 articles with only such authors):
owner's proposal to drop these authors and the articles where they are the only authors, against splitting the ID by
ORCID (sample read 2026-10-24: mostly OpenAlex merging different people, several on the same article; a few one person
with two ORCIDs); (1c) linking of the 12,106 bylines without ID or ORCID, option B (step 1 of author_links_trial.py:
to an identified person, 1,424 bylines) or C (steps 1 and 2: also among unidentified bylines, +548), measured on the
working corpus v2 (scratch, read-only).
*[2026-10-26: the open points above (1b, 1c) are decided, and two further cases (an ORCID on different people; an
OpenAlex ID on different names) were found and decided. The full rule set R1–R6, the name test, examples, checks, bias
and the simulated result are in `fullscale_pipeline/AUTHOR_IDENTITY.md` (RUN_LOG RL-189 to RL-192); that file supersedes
this addendum on author identity.]*

## Addendum 2026-10-26 — the first-trial subset: Psychology (owner)

Owner decisions (2026-10-26, RL-193 to RL-198): the first M1 trial runs on one discipline, **Psychology**, defined by the
OpenAlex primary-topic field (not by any of an article's topics; NLM Broad Subject Terms rejected as the source: 54%
coverage, megajournal "Science"). Reason: few texts, several model families, general and possibly subfield-specific
models; Biochemistry (model-rich, narrow models tied to subfields — an expected finding, not a defect) is larger than
needed for a trial. Article list **`fullscale_pipeline/corpus_statistics/psychology_trial_pmcids.txt`, 2,140 articles** (RL-199)
(`psychology_trial_subset.py`; each exclusion with its stage and reason in `psychology_trial_exclusions.csv`):
- 2,255 working-corpus-v2 articles with primary field Psychology;
- −93: no focal unit left after the demotion of non-LLM "language model" mentions (G3_POSTPROCESSING.md §8 item 12;
  their G3 records for M1 come from `PG/g3_v2_lm_demotion/demoted/` for the 120 rerun articles, `PG/g3_v2/` otherwise);
- −22: dropped by the owner in the field review (assistant flagged 67 of 2,162 on title, keywords, journal, abstract
  when unsure; owner kept 45, dropped 22; RL-199).
Owner rulings for "Psychology": HRI and social robotics, emotion recognition and mental-health detection belong to it.
Not yet done for the subset: the institution hand review and bylines without an institution ID (§ author addendum),
the M1 author table (AUTHOR_IDENTITY.md R1–R6 applied to data), A3 part 2 (lost sentences).

## Addendum 2026-10-26 (2) — data preparation for the Psychology trial (RL-200)

Done: institutions merged at the organisation level (AUTHOR_IDENTITY.md §9; 2,716 → 2,570 for Psychology); the author
table built by the decided rules (§10; 10,051 persons in Psychology); trial list 2,139 (one article lost its only author).
Open for the owner: (1) research organisations as umbrellas or as one institution; (2) health systems; (3) the French
experimental universities; (4) bylines without an institution ID (proposed: no affiliation tie); (5) the 4 no-PMID
articles; A3 part 2 proposed deferred (14 Psychology articles affected). Next after these: weighting inside each matrix
(§5 item 3), then the chunk12v3 builder.
*[2026-10-26, owner: question (4) decided — bylines without an institution ID get no affiliation tie, provided the model
does not read the absence as similarity. Requirement for chunk12v3/chunk13: unknown affiliation cells are missing
(excluded from the loss, the same mechanism as the hold-out's hidden cells, §6.8), not observed zeros; chunk13's
squared-error loss over all cells would otherwise treat them as "no tie" and pull such entities towards
low-affiliation communities. Psychology: 578 persons (approach 1), 32 articles (approach 2) wholly unknown.]*
*[2026-10-26, owner, to discuss with the missingness technique: an alternative to missing cells is **placeholder
organisations** — each unknown affiliation becomes its own placeholder ("organisation placeholder 1, 2, … n"), which
behaves like an ordinary affiliation tie to a one-member organisation; two bylines share a placeholder only where there is
evidence of the same unknown organisation (e.g. the same organisation named in the affiliation text, or co-authors of one
article with an identical affiliation). Psychology: 627 no-ID bylines with affiliation text, 413 distinct strings. The
exact technique (missing cells vs placeholders) is decided later.]*
*[2026-10-26, owner (RL-201): research organisations not merged; health systems merged (hospitals into their system,
teaching hospitals into their system, never into the university); French experimental universities stay groupings;
Psychology trial 2,716 institutions → 2,519 organisations. No-PMID articles: authors from OpenAlex, pending a check
against the PMC header (2 of 4 differ in author count).]*
*[2026-10-27, owner confirmed A3 part 2 and its inclusion in the trial (RL-203): 379 lost sentences recovered in 180
articles (G2 v3.3, G3 rerun, no article status change); the Psychology trial gains 33 sentences in 11 articles; the
trial list (2,139) and the language-model demotion are unchanged.]*

## Addendum 2026-10-27 — relations versus regularisers for the trial (owner)

Matrices in both approaches (owner): child×parent, child×article (child = the merged child/cousin layer), article×journal;
approach 1 author×article, author×affiliation; approach 2 article×affiliation (and article×article, below).
- **child×child (shared words): regulariser** (confirms §1). The weighting of the similarity is to be discussed.
- **affiliation×affiliation (shared people, moves): neither a matrix nor a regulariser** for now. Measured in the
  Psychology trial: of organisation pairs linked through one person, only 65 are not already on a common article.
- **article×article (approach 2): open — sparsity.** Psychology trial: 2,139 articles; 1,108 article pairs share at
  least one person (2,216 non-zero cells of 4.57 million, 0.05%); mean degree 1.04 (2.99 among the 741 articles with any
  tie); 1,398 articles (65%) have none; 208 separate groups, the largest 159 articles, 144 of them a single pair. Full
  corpus for comparison: mean degree 4.14, 62% of articles tied (the discipline subset cuts collaborators' other papers).
  Reference points: a block-model community structure is detectable from a graph alone only above the Kesten–Stigum
  bound d·λ² > 1 (d mean degree, λ ≤ 1 the community signal), so d ≈ 1 is at the limit even for perfectly separated
  communities; low-rank recovery needs of the order of n·K·log n observed entries (≈ 65,600 for K = 4). Discussion with
  the owner pending.
*[2026-10-27, owner-requested check of option (b), `corpus_statistics/coauthor_graph_check.py`, outputs in
`corpus_statistics/coauthor_graph/`: the in-subset shared-author graph is not one giant component (largest 159 of 741
tied articles, 208 components); Leiden and Louvain agree (215 communities, modularity 0.97, 99% of tie weight inside
communities); inside the largest component Leiden finds 8 groups joined by single bridges. Tied articles share an
OpenAlex topic 45% of the time against 8% at random. Two-hop ties through off-subset corpus articles (owner's option 1):
874 tied articles (+133), mean degree 2.01, but one component of 430 articles, topic agreement of tied pairs 34%, and 62%
of the two-hop pairs come from a few outside articles with 10+ trial neighbours. Hy-MMSBM (K = 4, persons as
hyperedges): memberships nearly hard (93.7% of articles ≥ 0.9 on one community); with only 4 communities it must lump
unrelated groups (topic agreement within a community 14%, near random 8%).]*

## Addendum 2026-10-27 (2) — weighting of the two regularisers (discussion; decided points marked)

- **child×child similarity: model names included (owner):** model choice signals tasks and community or disciplinary
  preferences. Measured (2,000 sampled child hyperedges, idf cosine, 5 nearest neighbours, similarity ≥ 0.5): ties 7,127
  without model names, 7,054 with them; with them 638 ties (9%) involve a model name and 126 (1.8%) rest on a model name
  alone. Word weights: a child hyperedge is a word set, so each word occurs once in it and tf-idf equals idf.
- **article×article weight — DECIDED (owner, 2026-10-27):** w(A,B) = Σ over shared persons p of 1/(n_p − 1), divided by
  the size of the union of the two author sets (prolific authors and team size both damped).
- **Per-entity normalisation — DECIDED (owner, 2026-10-27):** row normalisation of W: each entity's tie weights divided by
  its total, R = (λ/N) Σ_i Σ_j (W_ij/d_i)‖p_i − p_j‖² (equal memberships cost nothing; the symmetric normalised
  Laplacian tr(PᵀL_sym P) was dropped because it penalises equal memberships of entities with different tie totals).
- Open: the distance, the scaling of the penalty by the number of
  regularised entities, k and τ for child×child, λ calibration (held-out ties).
- **child×child tie selection — DECIDED (owner, 2026-10-27):** for each child hyperedge keep the 5 most similar
  hyperedges with similarity ≥ 0.5, all candidates tied at the 5th value kept (5 is a minimum); a tie is kept if either
  side selects the other. Be ready to switch to k ≈ 11 (order of log n for 98,949 hyperedges, von Luxburg 2007).
- **λ calibration — DECIDED (owner, 2026-10-27):** outside Optuna; target = prediction of held-out ties (child×article,
  child×parent). The check on hidden similarity ties is deferred to the robustness checks, with the planted worlds.
  Open: one λ for all K or a λ per K (see the reply of 2026-10-27); which similarity measure.
- **child×child similarity measure — DECIDED (owner, 2026-10-27): idf-weighted Jaccard** (Σ idf over shared words ÷ Σ idf
  over all words of the two sets; model names included). idf-weighted cosine kept as the comparison arm. Its strictness
  with a short set contained in a longer one is either accepted or offset by a lower τ, to be judged in the blind reading
  check (pairs between 0.4 and 0.5 shown).
- **Reading check of the similarity measures (2026-10-27, assistant read first, owner's request;
  `corpus_statistics/child_similarity_check.py`, outputs and judgements in `corpus_statistics/child_similarity_check/`).**
  50 random child hyperedges (2+ words), each one's own selection (5 most similar, ≥ 0.5, ties at the 5th kept), the two
  measures in unlabelled random order; judgements written before unblinding (blinding partial: cosine values run higher).
  Per tie: idf-weighted Jaccard 42 ties, same idea 57%, partial 33%, no 10%, 27/50 hyperedges without a tie;
  idf-weighted cosine 197 ties, 30% / 51% / 19%, 4/50 without. 60 pairs with idf-weighted Jaccard 0.4–0.5: same idea
  32%, partial 62%, no 7%. Share of hyperedges with at least one tie of their own (Jaccard, 1,500 sampled): τ 0.5 53%
  (1.2 ties each), 0.4 69% (2.3), 0.3 85% (3.5). Numbers were still in the vocabulary here (the builder removes them).
  One reader; the owner may re-read the files.
- **child×child tie selection — DECIDED (owner, 2026-10-27, after the reading check):** idf-weighted Jaccard, threshold
  τ = 0.4 (replaces 0.5). For each child hyperedge: the 5 most similar hyperedges reaching τ, plus every further one with
  exactly the 5th value (5 is a minimum whenever 5 candidates pass τ; if fewer pass, only those); a tie also counts when
  only the other hyperedge selected it. Numbers excluded from the vocabulary, model names included.
- **Regulariser form — DECIDED (owner, 2026-10-27):** R = λ · (1/N) · Σ_i Σ_j (W_ij / d_i) · ‖p_i − p_j‖², with p the
  weighted membership shares, squared Euclidean distance (Hellinger as a check), d_i = Σ_j W_ij, N = number of entities of
  the facet with at least one tie; W symmetric: a tie counts when either hyperedge selected the other (the "OR" rule, a symmetric k-nearest-neighbour graph; confirmed by the owner, rather than the mutual "AND" rule). Calibration arm for
  child×child: the same measure at τ = 0.5.
- **child×child regulariser, further points (owner, 2026-10-28):** starts after a warm-up of 300 epochs (as the
  concentration floor and the temporal prior), to be re-examined once membership stability over the iterations is
  measured; the concentration floor (λ 0.1, γ 0.8, calibrated on the toy corpus) is recalibrated on the Psychology trial
  first, then λ_child is calibrated with the floor on, with a check that the floor's own measure does not shift; idf across
  time slices decided later (cf. ticket 106). Numbers are not in the vocabulary, so they get no idf. Vocabulary
  composition in the trial (distinct words / occurrences): concept 12,511 / 225,913; modifier 5,804 / 97,550; predicate
  2,167 / 41,616; model names 401 / 26,663; modal, auxiliary, negation and contrast words 25 / 13,524; numbers 2,594 /
  9,171; citation tokens 727 / 865; URL tokens 1 / 1; 898 hyperedges consist only of numbers, citation or URL tokens.
- **Citation and URL tokens (owner, 2026-10-28):** masked for the statistics of the child×child similarity (no idf, not
  counted in a hyperedge's weighted size, cannot create a tie), but kept in the factorisation (hyperedge identity and
  matrices unchanged), where they help interpretation; placeholders (one shared token per kind) were the alternative.
- **Correction (assistant, 2026-10-29): stop-gradient on the column norms does not keep the regulariser away from
  hyperedges with no non-zero similarity in W.** Checked on a 3-hyperedge example (one plain gradient step): with the full
  gradient, a hyperedge C outside W gets a gradient on its own cells, and the gradient of every column is orthogonal to the
  column (Σ value × gradient = 0, because the normalised factor matrix does not change when a column is rescaled); with
  stop-gradient, C's cells are untouched but the tied hyperedges' update changes the column norms, and C's normalised
  values change by the same amount (0.50508 → 0.50477 and 0.62017 → 0.62048 in both cases). Every hyperedge's
  normalised values depend on its column's norm, so a change to any hyperedge's cells moves all others in that column,
  by a factor common to the column, whatever the gradient path. Stop-gradient on the norms is therefore dropped from the
  proposal: the full gradient is used (the community weights stay as computed in the code, without gradient). The same
  reasoning applies to the "leak" measured for the concentration floor (T1g) and to the temporal prior's design claim
  that its gradient "reaches only the persisting entity's own raw row" (CLAUDE.md §4.25): true for the raw cells, not for
  the normalised values the model uses.
- **Building W — DECIDED (owner, 2026-10-29):** for the trial, W is built by brute force (every pair of child hyperedges
  sharing a word is compared). The prefix-filtering algorithm (Chaudhuri et al. 2006; Bayardo et al. 2007; one global
  word order by idf) is run alongside; if both give the identical W (every pair, every value), the faster algorithm is
  used from then on (full corpus).
- **Status of the regularisers (assistant, 2026-10-29, on the owner's question).** article×article is a regulariser in
  the trial, approach 2 (owner, 2026-10-27; density too low for a matrix; damped Jaccard weight), recorded here because
  only ROLLING_NOTES had it. W (child×child) and the article×article tie table are part of the chunk12v3 builder; the
  builder's run is a computation and is started only with the owner's permission. Still open: (1) λ per K — proposed
  2026-10-27 (calibrate λ at every K; one common λ unless the best λ of two K values differ by more than about 2 standard
  errors of the paired seed-by-seed difference; otherwise λ and K chosen on separate held-out sets, Varma & Simon 2006),
  not yet confirmed by the owner; (2) the article×article regulariser's own settings: same form, distance and warm-up as
  child×child?, λ_article's held-out target, and the order of calibration (floor → λ_child → λ_article, or λ_child and
  λ_article on a joint grid); (3) the corpus over which idf is computed for the trial (trial child hyperedges or the
  whole corpus); (4) the trigger for switching from 5 to about 11 ties. Deferred by the owner: idf across time slices,
  re-examining the warm-up of 300, the check of hidden similarity ties (robustness checks). Pending check (needs
  permission, after the builder): the effect of column normalisation on hyperedges with no tie in W.
- **CORRECTION (assistant, 2026-10-29): article×article was not decided as a regulariser.** The assistant recommended
  option (b) on 2026-10-27, the owner did not choose it (the next message spoke of "the article×article matrix"), and the
  assistant then wrote "you chose option (b)" and recorded it in ROLLING_NOTES and in the status point above. Owner
  (2026-10-29): **article×article is a relation matrix in approach 2 (main solution); the regulariser is the fallback**,
  as in the decision of 2026-10-13 (tried if the relation dominates or fragments the article communities). The damped
  Jaccard weight (decided 2026-10-27) gives the matrix cells. Its sparsity in the Psychology trial (2,216 non-zero cells,
  mean degree 1.04, 65% of articles untied) is therefore a point for the weighting of the data matrices (its share in the
  loss) and for the missingness technique.
- **Decisions (owner, 2026-10-29) on the open points above:** (1) **λ per K** approved: λ calibrated at every K; one
  common λ unless the best values differ by more than about 2 standard errors of the paired seed-by-seed difference,
  otherwise λ and K chosen on separate held-out sets. (2) **article×article fallback regulariser**, if used: same form,
  distance and warm-up as child×child; λ_article targeted at the held-out ties of child×article, article×journal and
  article×affiliation; calibration order concentration floor → λ_child → λ_article (λ_child fixed), then one re-check of
  λ_child. (3) **idf is computed over the subcorpus the trial is run on** (the trial's child hyperedges). (4) **k ≈ 11**
  only as an extra calibration arm, run only if λ_child gives no held-out gain at k = 5.

## Addendum 2026-10-29 — hold-out: decisions and open points (owner)

- **Hidden share: 10%** (owner, 2026-10-29), drawn at random. The record before this said: compare 5-fold (20%),
  10-fold (10%) and relation-by-relation (2026-10-17); repeated random 10% splits were proposed as an alternative.
  Drawing is stratified by matrix and, within each matrix, separately for ties and empty cells, so every relation (and
  through them every facet) is represented in proportion. Open: 10 folds (every cell hidden once, 10 fits per setting)
  or about 5 repeated random 10% splits (5 fits; some cells hidden twice or never).
- **Relation-by-relation scheme dropped** (owner, 2026-10-29): it multiplies the fits by the number of relations
  (about 5 × 5 = 25 per setting against 5–10), and it answers a different question (predicting one layer from the
  others, De Bacco et al. 2017).
- **Weights rebuilt per fold from visible cells** (owner, 2026-10-29, accepted because the cost is small): matrix
  scaling, document-frequency weights of the data matrices (to be decided in the weighting step), team-size and
  person-article counts where those cells can be hidden. The hidden cells' true values are taken at the fold's weights.
  W (child×child) is not affected: idf(v) counts child hyperedges containing a word, and hiding cells removes no child
  hyperedge and no word.
- **Scores:** mean squared error on hidden cells chooses K and λ, reported against the trivial prediction 0 and
  separately for hidden ties and hidden empty cells; AUC reported alongside (proposed, awaiting owner).
- **To measure once the builder exists:** the cost of the hidden empty cells (about 21 million in child×article at
  10%); the effect of the per-entity cap (no entity loses more than one third of its ties, so an entity needs 3 ties
  before one can be hidden) on which child hyperedges get hidden ties. Candidate remedy for the first: hide all sampled
  ties plus a sample of empty cells (negative sampling, standard in link prediction).
- **Splits (owner's proposal, 2026-10-29, assistant concurs):** each matrix's cells (ties and empty cells drawn
  separately) are divided at random into 10 groups; 5 of the 10 are used as the hidden sets of 5 fits, so no cell is
  hidden twice. Each fit is a fold of 10-fold cross-validation; the mean over the 5 has the same expectation as the
  10-fold mean, with more variance; the other 5 groups can be added later if the standard errors are too wide.
- **AUC reported (owner, 2026-10-29).** Proposed (assistant): pre-declared as the first criterion inside the band of K
  (or λ) values that MSE cannot tell apart, before inspection; awaiting the owner.
- **Heterogeneous relations (owner's concern, 2026-10-29).** Held-out scores are reported per relation, never pooled
  without weights: hiding article×journal asks "where was it published" (one tie per article), child×article "does
  this article state this idea" (many-to-many), article×article "do these articles share a person". Consequence of the
  cap and the last-tie rule: relations with one tie per entity on one side (article×journal; author×article for the 86%
  of single-article authors) get almost no hidden ties, only hidden empty cells, so their score says little about ties.
  Proposal: K and λ chosen on the combined score weighted as in training, over the relations where ties can be hidden;
  the others reported descriptively. Leak check from multi-relational link prediction (inverse or duplicated relations,
  Toutanova & Chen 2015; Dettmers et al. 2018): no matrix in either approach encodes another matrix's tie
  deterministically; weights are rebuilt per fold.
- **Decisions (owner, 2026-10-29, continued):** article×journal takes no part in the hold-out (no hidden cells of
  either kind); matrices where almost no tie can be hidden get no hidden cells; K and λ are chosen on the combined
  held-out score of the matrices with hidden cells, each weighted as in training (child×article, probably child×parent,
  article×affiliation; author×affiliation in approach 1). All matrices stay fully in the training loss of every fit;
  the restriction concerns only which hidden cells are scored. **AUC is reported as a consultative measure, not a
  decision criterion.**
- **Per-entity cap (owner's reformulation, 2026-10-29):** hidden ties are drawn only from ties whose two entities both
  have at least 3 ties (the eligible population); the 10 groups are drawn so that no entity loses more than one third
  of its ties in any group (an entity with 3 ties loses at most 1). The 10% is a share of eligible ties; empty cells
  are drawn at 10% of the empty cells of the same matrices. Open: one third (eligible from 3 ties) or 30% (eligible
  from 4 ties, since 1 of 3 is 33%).
- **Leak check:** no separate check run; the structural argument above is documented (no duplicated relation, weights
  per fold, W built from word sets only). Noted: a child×article tie can be inferred legitimately from sibling child
  hyperedges of the same parent in the same article; this is prediction from visible data, not a leak.
- **Role of the held-out score (as recorded, 2026-10-17 and 2026-10-27):** for K it defines the band (stability is the
  gate, inspection and the text check choose within the band); for λ_child and λ_article it is the calibration target.
- **Eligibility threshold — DECIDED (owner, 2026-10-29, assistant's proposal):** an entity is eligible from 2 ties;
  per group it loses at most max(1, ⌊n/3⌋) of its n ties and never its last one. Reason: most child hyperedges have 1–2
  articles and are the ones the regulariser is for; from 3 ties they would never be tested. Held-out scores are
  reported by the tie count of the child hyperedge (2, 3–5, 6+), which needs no extra fits and shows whether the 2-tie
  entities behave differently.
- **λ calibration criterion — CONFIRMED (owner delegated, 2026-10-29; assistant's conclusion):** held-out prediction is
  the main criterion for λ_child and λ_article. In-sample loss always prefers λ = 0 and stability tends to rise with
  λ (tied hyperedges forced alike reproduce trivially), so neither can choose λ; held-out prediction measures the
  regulariser's purpose, better placement of sparsely tied entities. Guard checks at the chosen λ: stability not worse
  than at λ = 0, and the text check on W-tied hyperedges. Within one standard error of the best, the larger λ is taken
  (the 1-SE rule as in glmnet).

## Addendum 2026-10-30 — layer 1 weighting: child-level facet (discussion; decided points marked)

Scripts: `plans/ticket107_layer1/` (Psychology trial, 2,139 articles; loader as in `child_similarity_check.py`).

- **Hidden share — DECIDED (owner, 2026-10-30):** 10% stays. The 90.7% of child hyperedges in one article can never
  be tested at any share; 10% of the 86,122 ties of hyperedges with ≥2 articles gives ≈8,600 hidden ties per fold.
- **Loss function — owner, 2026-10-30:** switching from squared error (Frobenius, inherited from v7/v8, never chosen
  against KL/Poisson) to generalised KL is to be discussed once the layer-1 weights are agreed, unless it bears
  directly on them. Assistant's assessment: layer-1 *shapes* barely depend on it (share of child×article loss on
  single-article hyperedges under tf-idf: 0.65 under squared error, 0.60 under a KL-like linear weighting), but every
  *ratio* stated as influence does (value 0.5 = half the influence under KL, a quarter under squared error), as do the
  between-matrix weights of layer 2 and the Frobenius normalisation of ticket 61. **Order DECIDED (owner,
  2026-10-30):** layer 1 → loss → layer 2; until then ratios are stated as influence.
- **child×parent, one matrix or two — owner, 2026-10-30:** prefers one matrix (the child/cousin merge was made to
  reduce the number of relations) unless there is a fundamental objection; this revises the 2026-10-21 two-relation
  decision. Assistant's assessment: no fundamental objection. Consequences of one matrix: one core matrix, so nesting
  and sentence co-occurrence are assumed to follow the same between-community pattern; the cousin value must be
  chosen as an influence (0.5 under squared error = ¼ of a nested tie; 1/√2 ≈ 0.71 = ½); a pair that is both nested
  and co-occurring takes the nested value (1,057 such pairs); the hold-out stratifies by tie kind. Counts: 120,666
  nested ties, 105,910 cousin ties; cousin share of the matrix's squared mass 0.18 at value 0.5, 0.30 at 0.71.
  **DECIDED (owner, 2026-10-30):** one child×parent matrix with the details above; a cousin tie gets half the
  influence of a nested tie, i.e. value 1/√2 under the current squared-error loss (0.5 if the loss becomes KL).
- **Frequency weighting of child×article — DECIDED (owner, 2026-10-30):** classic log(1+tf)·idf, idf over the trial
  subcorpus (idf 7.97 for a single-article hyperedge, 1.63 for "use"). Single-article hyperedges reach other
  articles through W.
- **Article length (4B) — measured:** the number of distinct child hyperedges of an article is
  uncorrelated with its total sentence count (Spearman −0.005; naive split of the pure-text files), so it measures
  how much of the article is about the focal terms, not its length. Reviews (MEDLINE tags; 318 of 2,125 typed) are
  longer (OR 1.59 per doubling of sentences) but *less* likely among articles with many hyperedges (OR 0.90 per
  doubling; systematic reviews 0.81, narrative reviews 0.96 n.s.). Articles with more hyperedges are somewhat more
  cited: Spearman 0.16 within the subset, 0.18 within the corpus (reference lists of 39,299 corpus articles,
  `citation_dictionary_v2.jsonl`, matched by PMCID/PMID/DOI), 0.16 for the field- and year-normalised OpenAlex
  percentile (1,414 articles; the 715 newer articles have no OpenAlex metrics yet). Top 5% band of research articles:
  0.99 within-corpus citations on average, 35% cited at all; bottom quarter 0.18 and 11%. Caveat: the corpus is
  recent (2025–26 dominate), so incoming citations are sparse (365 of 2,139 cited within the corpus).
- **Article length — DECIDED (owner, 2026-10-30, conditional on the measure being established and pertinent;
  assistant's assessment below):** partial normalisation of each article's row of child×article, so that an
  article's influence (its row's total squared weight) grows with the square root of its unnormalised influence:
  row ← row / ‖row‖^½ (after tf-idf; the whole-matrix Frobenius normalisation of ticket 61 follows and keeps the
  ratios). Effect: the 90th-percentile article counts ≈3× the median instead of ≈10×, the longest ≈7× instead of
  ≈45×. Established: partial length normalisation is standard in information retrieval (pivoted normalisation,
  Singhal, Buckley & Mitra 1996; the length parameter b of BM25, Robertson et al. 1994), and 1/√length is the
  classic Lucene length norm; full L2 normalisation is the usual choice in NMF on text. The exponent ½ is a
  convention, not derived for our data. Pertinent: the measured facts above (focal-heavy articles are not reviews
  and are somewhat more cited) argue against full normalisation, the 45× range against none.

## Addendum 2026-10-30 (2) — layer 1 weighting: social matrices (assistant's proposals, owner to decide)

Scripts: `plans/ticket107_layer1/social_stats.py`, `org_topic.py`. Influence = a row's or column's total squared
weight (current squared-error loss). Topic agreement = share of article pairs with the same OpenAlex primary topic
(random pairs 0.083).

Facts (Psychology trial): 11,157 kept bylines; team size median 4, p90 9, p99 19, max 69; team size is unrelated to
citations (Spearman −0.01 within the subset, −0.03 within the corpus, 0.02 normalised percentile). 10,072 persons,
92% on one trial article, max 17; pairs of articles sharing a person agree on topic 0.53, the same for persons with
2–5 and 6–15 articles. 2,519 organisations; articles per organisation median 1, max 56; topic agreement 0.17 (2–5
articles), 0.15 (6–15), 0.12 (16+; 34 organisations holding 10,055 of 18,927 organisation-linked pairs). 384
journals; the top 10 hold 41% of articles; topic agreement 0.14 in the top 10, 0.24 in journals with 2–10 articles.

- **P1 author×article (approach 1):** the current log2(1+n)/n per tie was designed for linear mass; under squared
  error it gives an article an influence of 1.0 (solo), 1.34 (n = 5), 0.64 (n = 50). Proposal: 1/√n per tie, so
  every article has influence 1 whatever its team (fractional counting expressed as influence; Newman 2001;
  Perianes-Rodriguez, Waltman & van Eck 2016). Persons not damped (topic agreement does not fall with productivity).
- **P2 author×affiliation (approach 1):** same per-person shares as now (bylines naming the organisation), but
  normalised to influence 1 per person (L2 instead of L1: two equal organisations 0.71 each instead of 0.5). Persons with no organisation: missing row (decided 2026-10-26).
- **P3 article×affiliation (approach 2):** share of the article's affiliated bylines from each organisation (a byline
  with k organisations gives 1/k to each; fractional institution counting, Waltman & van Eck 2015), influence 1 per
  article. Articles with no organisation: missing row.
- **P4 article×journal:** binary. Articles without a journal ID (4): missing row.
- **P5 article×article (approach 2):** weight as decided (2026-10-29); the diagonal is masked (self-ties are
  undefined); articles with no tie keep observed zeros.
*[2026-10-30, owner, on the social proposals:*
- *P1: the current log2(1+n)/n author×article weight is **rejected** (owner: "not acceptable", because articles with
  3–5 authors get the highest influence: 1.33–1.34 against 1.0 solo and 0.64 at n = 50). Replacement pending. Owner
  asked for consistency with the team-size correction used elsewhere: article×article divides by the size of the
  union of the two author sets and uses 1/(n_p − 1) per shared person (Newman 2001), i.e. linear fractional
  counting. Linear 1/n per author×article tie gives an article influence 1/n under squared error (a 20-author
  article 0.05); 1/√n is the same principle (each article one vote) under squared error, and becomes 1/n if the loss
  becomes KL. Flagged: the article×article weight was decided as a value, not as an influence; to be revisited with
  the loss.*
- *P5: **DECIDED** — the article×article diagonal is masked (missing, not zero); the 1,398 articles without ties keep
  observed zeros.*
- *P4.3, **deferred** (owner): entities whose communities lie mostly outside the corpus or the subset (a journal,
  organisation or person with a few corpus articles among a large off-corpus output) get memberships decided by the
  little that is observed (the boundary specification problem, Laumann, Marsden & Prensky 1983). Options to discuss:
  state memberships as relative to the corpus; report each entity's coverage (share of its total OpenAlex output
  inside the corpus) and flag low-coverage entities in interpretation; external side information (journal subject
  categories, total output) as a prior or regulariser; judge such entities on the full corpus rather than the trial
  subset.]*
*[2026-10-30, owner, social weights continued:*
- *P1 **DECIDED** (owner): weights must change monotonically with team size; an article's influence is independent of
  its number of authors. Under squared error: 1/√n per author×article tie (influence 1 per article; each author gets
  1/n of it); 1/n if the loss becomes KL. Owner asked whether persons can still be down-weighted with 1/(n_p − 1):
  in article×article n_p is the person's number of trial articles, not the team size; the within-article
  down-weighting of authors of large teams is already in 1/√n; a productivity weight on persons would be compatible
  only as a redistribution inside each article's row (renormalised to influence 1) — not proposed (topic agreement
  of articles sharing a person does not fall with productivity).*
- *P2 **DECIDED** (owner): each person's author×affiliation row keeps its proportions and is scaled to influence 1
  (L2 row normalisation). No inflation: every value is ≤ 1 after the row scaling, and the whole matrix is normalised
  to Frobenius norm 1 afterwards (ticket 61); its weight against other matrices is set in layer 2.]*
*[2026-10-30, **P4 DECIDED (owner): no frequency down-weighting of journals or organisations** — journal ties binary,
organisation ties as in P2/P3. Owner's reasoning: large, popular journals can be expected to shape communities around
them through selection (authors submit selectively, journals accept selectively), so their greater influence is a
true signal; down-weighting by frequency would also make journals with few subset articles the most influential.
Smoothing (e.g. a logarithm of journal size) may be considered later; for now ties stay as they are.]*
*[2026-10-30, **P2 and P3 DECIDED (owner): a byline naming several organisations splits its vote equally (1/k to
each)**, in author×affiliation (per person) and article×affiliation (per article). Owner's reasoning: we cannot tell
which organisation's resources (equipment, social capital) the author drew on most for a given paper. Then each row
is scaled so that the squares of its values sum to 1 (before the whole-matrix normalisation of ticket 61). Source of
multiple organisations: the article's own affiliation lines as resolved by OpenAlex per authorship (one byline, several
addresses); Psychology trial after the organisation merge: 0 organisations 5.7% of bylines, 1 73.8%, 2 15.2%, 3+ 5.3%.]*

## Addendum 2026-10-31 — loss function discussion (open; nothing decided)

- **Candidates:** squared error (β = 2, current), generalised KL (β = 1), β-divergence in between (Févotte & Idier
  2011). Both are maximum likelihood in disguise: squared error = Gaussian noise of equal spread, KL = Poisson noise.
- **Owner (2026-10-31):** compare β = 1 and β = 2 on the M1 trial, but not by their final losses (different scales).
  Loss-neutral criteria proposed by the assistant: agreement of the two solutions (if memberships agree, the choice
  does not matter); held-out ties scored by a scale-free ranking measure and cross-scored under both losses; seed
  stability; recovery of planted communities generated under both noise types; the text check; optionally held-out
  Tweedie likelihood with β as a parameter (Şimşekli, Cemgil & Yılmaz 2013).
- **Off-corpus / peripheral entities (owner, 2026-10-31; links to the deferred P4.3):** treated as a methodological
  problem, not only a computational one: the model sees only the corpus, so entities whose communities lie mostly
  outside it cannot be reconstructed well, and some misfit is inevitable. Literature and approaches, and the link to
  the loss, in the assistant's reply of 2026-10-31; to be continued.
- **2026-10-31, explained to the owner (no decision):** (i) a *background component*: each cell is reconstructed as
  community part + g_i·q_j, with g_i ≥ 0 a free background loading per entity and q_j a fixed profile (the other
  entity's share of all ties), so entities whose ties scatter across communities are explained as "generic" instead
  of distorting a community; its share of an entity's reconstruction is itself a diagnostic. Precedents: noise
  component in model-based clustering (Banfield & Raftery 1993), degree-corrected null term (Karrer & Newman 2011),
  background topics, affine NMF. A model change, to be tested on planted data. (ii) *per-entity fit and coverage*:
  share of each entity's ties the model reconstructs (per relation and combined), against its coverage (share of
  its output inside the subset / corpus; for articles, the share of sentences with a focal extraction); diagnostic
  only, not used in training; needs OpenAlex counts for journals, organisations and persons.
- **DECIDED (owner, 2026-10-31):** per-entity fit and coverage reporting is implemented as a post-fit diagnostic; it is
  also to serve as an additional criterion when comparing K values and approach 1 vs approach 2 (and β = 1 vs 2). The
  background component is kept as a deferred robustness check (a later test arm, planted test first). Owner's caveat:
  it does not model unobserved or partially observed communities, so it does only part of that job.

## Addendum 2026-10-31 (2) — remaining M1 points

- **Model-name level — measured** (`plans/ticket107_layer1/model_levels.py`, `model_pairs.py`; numbers left out of
  identity). Child hyperedges: tier level (G3) 97,931, version level 97,878, family level 97,349 (−0.6%); share in one
  article 0.906 / 0.906 / 0.905; child×article density 8.36e-4 / 8.37e-4 / 8.39e-4; focal atoms 401 / 366 / 279;
  hyperedges with a named model 11,866 / 11,813 / 11,284, 95% in one article at every level. Merging hardly changes
  sparsity. Pairs of hyperedges identical except for the model: same version, different tier 49; same family,
  different version 1,077; bare family vs versioned 287; different families 23,089. **Owner's proposal (2026-10-31):**
  keep the atoms apart and give related model names partial similarity in W (e.g. 0.9 same family different version,
  0.66 at family level; numbers not insisted on). Assistant: established as soft matching (soft cardinality, Jimenez,
  Gonzalez & Gelbukh 2010; soft cosine, Sidorov et al. 2014); ladder of values to be agreed.
- **child×parent frequency weighting — DECIDED (owner, 2026-10-31):** child side × idf counted over parents, with the
  formula of chunk12/chunk12v2, ln(N/(df+1)) + 1 (N = parents in the trial, df = parents containing the child
  hyperedge); ties otherwise binary. This revises ticket 84 D8 (child×parent left binary) for M1.
- **M1 for squared error first — DECIDED (owner, 2026-10-31):** the builder writes the squared-error formulas; the KL
  version of M1 is built later, for the β comparison, once the Optuna and penalty mechanisms are settled.
- **Unknown affiliations:** the 2026-10-26 decision (missing cells) stands unless the owner chooses placeholders;
  assistant's recommendation of 2026-10-31: missing cells (placeholders would be the missing-indicator method; the
  no-ID bylines are mostly companies and local services on one article, so placeholders would link almost nothing
  while taking row weight from known organisations).
- **Soft model-name similarity in W — owner's ladder (2026-10-31):** same family, different tier 0.95; same family,
  different version 0.8; bare family vs versioned 0.66; `chatgpt` vs other GPT names 0.66 or 0.5 (assistant to choose
  from the data); domain-adapted vs base model about 0.5 (to check against τ). Measured (`soft_tau.py`, pairs identical
  except for one model name; share reaching τ 0.4 / 0.5): tier 0.95 → 1.00 / 0.98 (49 pairs); version 0.8 → 0.98 / 0.87
  (875); bare vs versioned 0.66 → 0.80 / 0.71 (238); chatgpt 0.5 → 0.62 / 0.44, 0.66 → 0.70 / 0.58 (650); domain-adapted
  0.5 → 0.24 / 0.11 (699). A pair of hyperedges made of the model names alone has similarity s/(2 − s) (equal idf):
  0.95 → 0.90, 0.8 → 0.67, 0.66 → 0.49, 0.5 → 0.33, so at τ = 0.4 a value of 0.5 links two names only when other words
  are shared. Assistant: chatgpt 0.66 (the same relation as a bare family name: the product, version unspecified);
  domain-adapted 0.5 kept (a tie needs support from shared words); the domain-adapted list must be hand-curated
  (substring rules catch wrong names). **Data issue found:** 31 model atoms with a glued citation number (`bert28`,
  `roberta34`; 43 mentions, 30 articles); proposed builder fix: family + 2–3 digits that is not a known version →
  the family.
- **Unknown affiliations — DECIDED (owner, 2026-10-31):** missing cells (confirms 2026-10-26); no placeholders.
- **child×parent idf — reopened (owner, 2026-10-31).** Measured (`cp_idf.py`): 36,016 parents, 225,108 ties; a
  (child, parent) pair recurs in 0.6% of ties (so tf-idf and idf are the same up to a constant); most frequent children
  `be` 5,693 parents, `llm` 5,130, `use` 3,344, `chatgpt` 1,619; squared mass of children in 51+ parents 0.34 binary vs
  0.13 with idf; children in one parent 0.39 vs 0.58; top 20 children 0.136 vs 0.026.
- **`chatgpt` vs other GPT names — DECIDED (owner, 2026-10-31): 0.5**, because unlike other model names ChatGPT is also
  used in a general sense. Ladder complete: tier 0.95, version 0.8, bare family vs versioned 0.66, chatgpt 0.5,
  domain-adapted 0.5 (hand-curated list), different families 0.
- **child×parent idf, continued (owner's questions, 2026-10-31; `one_word.py`).** (1) Exempting one-word child
  hyperedges: they are 6.8% of the children in child×parent but hold 45% of its ties, and 84% of the children found in
  51+ parents are one word (`be`, `llm`, `use`, `chatgpt`, `show`…), so an exemption would undo most of idf's effect;
  rare one-word children (`empathy`, `anhedonia`) already keep a high idf. Assistant: no exemption. (2) Frequency
  basis: parent frequency and article frequency of a child agree largely (Spearman 0.78; 459 of the 500 most
  down-weighted children are the same), but differ for children found in many parent hyperedges of one article (`gpt_5_mini` in
  37 parent hyperedges of 1 article, `cbs llm` 35 in 1): parent frequency treats such within-article repetition as genericness.
  Assistant: count article frequency (articles of the trial containing the child) for both child×article and
  child×parent, one idf per child hyperedge; within-article repetition stays in the number of ties, as centrality.
  Owner to decide. Note: `REFnnnnnn` one-word children are cited works, kept by the decision of 2026-10-28.
- **child×parent idf basis, checked (`idf_basis.py`):** switching from parent frequency to article frequency moves
  4.8% of the matrix's squared mass between children; the 286 children repeated within articles (5+ parent hyperedges, 3+ per
  article) hold 2.4% (parent basis) vs 2.7% (article basis); children in 100+ articles 8.0% vs 5.5%. The
  conceptual case for the article basis (parent hyperedges of one article are not independent evidence of genericness; one idf
  per child for both matrices) is real but not decisive, and parent frequency is the standard construction (df over
  the columns of the matrix being weighted). Assistant withdraws the article-basis proposal: **parent-frequency idf**
  recommended. **DECIDED (owner, 2026-10-31):** no exemption of one-word children from idf.
- **child×parent idf — DECIDED (owner, 2026-10-31): parent frequency**, ln(N/(df+1)) + 1, N = trial parents, df =
  parents containing the child; value of a tie = idf (nested) or idf/√2 (cousin); a recurring pair counts once.
  Owner asked whether idf must be adjusted to squared error or to matrix normalisation. Assistant: no adjustment.
  The whole-matrix normalisation divides every cell by one constant and leaves the ratios unchanged. Under squared
  error a tie's influence is idf² (the generic/rare ratio 3.8 in value becomes about 14 in influence); this is the
  standard tf-idf practice with squared-error NMF and the same as child×article, so both matrices keep idf on the
  values. For the later KL version, idf on the values gives influence ∝ idf, a milder down-weighting; to be stated
  when the β comparison is set up (part of what it compares).
- **CORRECTION (assistant, 2026-10-31): "a recurring pair counts once" was the assistant's own proposal, not an owner
  decision, and it was miscounted.** Recount (`pair_repeat.py`): of 225,108 child–parent pairs, 3,409 recur: 1,012 are
  a child both nested in and co-occurring with the same parent (already decided: nested value, once); 1,259 come from
  a parent hyperedge (same word set) occurring in several sentence units of one article; 1,089 from a parent
  hyperedge occurring in sentence units of several articles (326 parent hyperedges); 49 from a child hyperedge nested
  twice in one parent hyperedge. Genuine repetitions: about 2,400 pairs
  (1.1%), not 0.6%. The last case is covered by the owner's decision of 2026-10-19 (a repeated hyperedge counts twice,
  as the text was written), which "counts once" would have contradicted. Options to decide: binary, log(1 + tf)·idf as
  in child×article, or raw tf·idf.
- **Recurring child–parent pairs — DECIDED (owner, 2026-10-31): log(1 + tf)·idf** (tf = number of occurrences of
  the pair), consistent with child×article and with the decision of 2026-10-19. A child hyperedge both nested in a
  parent hyperedge and co-occurring with it as a cousin (the same word set twice in one sentence unit, e.g. "training
  BERT and RoBERTa … training XLNet": `train` nested in the parent hyperedge of the first clause, and a cousin from the
  second) keeps the nested value, counted once.
- **Nested-and-cousin pairs, reopened (owner, 2026-10-31):** why count them once, when the child hyperedge occurs twice
  in the sentence unit (the 2026-10-19 decision counts repeated hyperedges as written)? Assistant's proposal, one rule
  for every cell: occurrence count n = (nested occurrences) + 0.632 × (cousin occurrences), value = idf · log(1 + n).
  0.632 = 2^(1/√2) − 1 makes a lone cousin tie exactly half the influence of a lone nested tie; relative values:
  nested once 1, cousin once 0.71, nested + cousin 1.40, nested twice 1.58, cousin twice 1.18. Owner to decide.
  log(1 + tf)·idf is a standard sublinear tf-idf variant (log(1 + tf) as in Dumais's log weighting for LSI; SMART's
  1 + log tf is the other common form; idf here is the smoothed form ln(N/(df + 1)) + 1 inherited from chunk12).
- **child×parent cell rule — DECIDED (owner, 2026-10-31):** for every cell, n = (nested occurrences) + 0.633 ×
  (cousin occurrences), value = idf · log(1 + n), idf counted over parents. Covers nested-and-cousin pairs (replaces
  "nested value, counted once"), parent hyperedges occurring in several sentence units of one article or of several
  articles, and child hyperedges nested twice in one parent hyperedge (log(1 + tf)·idf, owner-approved).
- **DECIDED (owner, 2026-10-31):** glued citation numbers — the builder maps a family name followed by 2–3 digits that
  is not a known version to the family (`bert28` → `bert`); real glued versions (GPT2 → `gpt_2`) are left alone.
  Domain-adapted models: the assistant drafts the hand list from the trial's model atoms for the owner to check.

## Addendum 2026-10-31 (3) — layer 1 review before the builder (`plans/ticket107_layer1/layer1_review.py`)

- **article×article vs the team-size principle (tension).** P1 decided an article's influence is independent of its
  number of authors; the article×article tie weight divides by the union of the two author sets, so large-team
  articles have far weaker ties (two 20-author articles sharing one person: 0.026). The weight was also decided as a
  value, not an influence. Owner to decide: keep (tie strength = share of shared authors), or rescale each article's
  ties (e.g. symmetric normalisation) so that every article has the same influence.
- **Parent hyperedges vary more than recorded (gap, assistant's error).** "2–9 children, no normalisation needed"
  ignored cousin ties and parent hyperedges occurring in many sentence units. Ties per parent hyperedge p10 3, median
  5, p90 10, max 759 (`use llm`: 154 sentence units in 105 articles); influence max/median 114. Aggregate effect small
  (243 parent hyperedges with >20 ties hold 3.6% of the matrix's squared mass; 31 with >50 hold 1.6%). Option: the same
  partial normalisation as article rows (row / ‖row‖^½: 1.5% and 0.4%).
- **Article length: rationale vs implementation (checked, consistent).** The rationale counted distinct child
  hyperedges; the implementation scales the tf-idf row. Actual influence relative to the median article: p90 3.4×,
  max 8.4× (intended √count: 3.1×, 6.7×); Spearman with the count 0.994.
- **Minor, accepted unless the owner objects:** total influence in child×article dips by about 4% for the three most
  frequent hyperedges (`use`, `be`, `llm`, past the idf peak at about 786 articles); two idf bases for the same child
  hyperedge (articles, parents) are deliberate; partly known affiliations put the whole article (or person) weight on
  the known organisations (decided 2026-10-26); the whole-matrix normalisation is computed over observed cells only
  (missing cells, masked diagonal and hidden cells excluded), and in every fold.

## Addendum 2026-10-31 (4) — owner's answers on the layer 1 review; measurements for the two open points

- **Minor points 2–4: DECIDED (owner, 2026-10-31).** Two idf values per child hyperedge (articles basis in
  child×article, parents basis in child×parent) are correct "as long as they are not confused": the builder must name
  them separately (`idf_article`, `idf_parent`). Unknown parts of affiliations carry no weight (missing). Whole-matrix
  normalisation over observed cells only, recomputed per fold.
- **Minor point 1 (measured, `frequent_child_influence.py`).** In child×article a column's total influence ≈ (articles)
  × idf², which peaks at about 787 articles (idf = 2, i.e. ln(N/(df+1)) = 1). Only `use` (1,143 articles, idf 1.63)
  and `be` (1,101, idf 1.66) lie beyond it; `llm` (791) sits at the peak. Every cell still falls with frequency; only
  the column total of these two is about 3.5% lower than at the peak. Owner's question on harm pending.
- **"(base llm)", "(generate llm)" (`parent_examples.py`).** Yes: from "based on LLMs" / "LLM-based" and "generated by
  LLMs"; "(power llm)" from "powered by LLMs".
- **article×article options measured (`art_art.py`; 741 tied articles, 1,108 ties; 51% of tied articles have one
  tie; 144 pairs are tied only to each other).** Influence of an article's row (Σ w²) relative to the median:
  - (a) decided weight: p10 0.13, p90 9.2, max 30; median by team size 1–2: 2.42, 3–5: 1.19, 6–10: 0.81, 11+: 0.41.
  - (b) w/√(s_A s_B), s = row Euclidean norm: p10 0.51, p90 1.18, max 1.7; all team-size groups 1.00. A pair tied only
    to each other becomes 1 whatever its evidence (weakest: teams 69 and 15, one shared person, 0.012 → 1).
  - (c) partial, w/(s_A s_B)^¼ (influence ∝ √ of (a), as for article length): p10 0.29, p90 3.2, max 5.5; team-size
    groups 1.53 / 1.06 / 0.88 / 0.65; the weakest isolated pair 0.012 → 0.11.
  Owner to decide.

## Addendum 2026-11-01 — article×article (c) chosen; parent rows

- **article×article: option (c) DECIDED (owner, 2026-11-01):** w'(A,B) = w(A,B) / (s_A s_B)^¼, s = row Euclidean norm
  of the decided weight w; an article's influence ∝ √ of its influence under w.
- **Partial normalisation of parent rows in child×parent: approved by the owner (2026-11-01)**, with the question of
  where the boundary lies. Assistant's answer: no boundary; the rule is continuous and applies to every parent row
  (row / ‖row‖^½), as for article rows. Measured (`parent_partial.py`, 36,016 parents), median influence relative to
  the median parent and share of the matrix's squared mass, before → after:
  1–3 ties (19.6% of parents) 0.67 → 0.82, 11.7% → 15.3%; 4–5 (34.0%) 0.95 → 0.97, 30.0% → 32.5%;
  6–10 (37.0%) 1.16 → 1.08, 40.6% → 39.4%; 11–20 (8.7%) 1.67 → 1.29, 14.2% → 11.3%; 21–50 (0.6%) 3.42 → 1.85,
  2.0% → 1.1%; 51+ (0.1%) 11.8 → 3.44, 1.6% → 0.4%.

## Addendum 2026-11-01 (2) — draft model-name map for the owner's check

- `fullscale_pipeline/m1/model_name_map.py` (the builder will import it) and `model_name_review.csv` (every changed
  or derived focal model atom of the trial, with article counts; `model_name_review.py`). 401 focal roots, 279
  families before, 199 after. 106 roots merged into another root (spelling variants, glued citation numbers,
  adjective forms such as "LLaMA-generated", p-value subscripts such as "pGPT3.5"); 193 roots marked as derived from a
  base family (0.5 in W): domain 83, language 48, hybrid 20, system 19, multimodal 15, unchecked 8.
- The approved glued-citation rule is extended to G3's underscore form: "ChatGPT9" is written `gpt_9`, "Gemini8"
  `gemini_8`, "ChatGPT111" `gpt_111`; any number that is not a known version of the family (list `KNOWN_VERSIONS`)
  maps to the bare family. Known version + citation (`llama_338` = LLaMA3 + ref 38) are listed by hand.
- **Found: two articles are not about language models** (PMC10395525, PMC11742816): "GPT" is the Grooved Pegboard
  Test, "GPT1…GPT5" its trials; every focal atom in them is this test. Draft treats their GPT atoms as not a model;
  removing both articles from the trial is the owner's decision. `grover` is an author ("Grover et al.").
- Open for the owner: distinct architectures (RoBERTa, DistilBERT, ALBERT, DeBERTa, XLM-R, ModernBERT…) stay
  separate families (0 to BERT); the kinds hybrid / system / multimodal / unchecked are all 0.5 in the draft.

## Addendum 2026-11-01 (3) — owner's answers on the model-name draft

- **Pegboard articles: DROPPED (owner, 2026-11-01)**, RL-204; trial now 2,137 articles. Full-corpus GPT homonyms
  (gene, pegboard) flagged in RL-204.
- **Grover:** the G3 term list holds GROVER because it is a real model (Zellers et al. 2019; e.g. PMC8118345), and the
  matcher tags every "Grover". In the trial both cases are an author; the map now drops them per article (`NOT_MODEL`),
  not by removing the name, which would lose the model elsewhere. Owner asked to drop it from the focal words if an
  author; the global list change is pending the owner's answer.
- **RoBERT** has three interpretations (Recurrence over BERT, Pappagari et al. 2019; Romanian BERT, Masala et al. 2020;
  RoBERTa with the "a" dropped). Mapped to roberta only where the text shows it (PMC12370911, PMC10308283);
  PMC12558493 stays `robert`.
- **Owner's questions 2–3 (pending):** why separate architectures get 0 with BERT, and whether the kinds are established.
  Assistant's answer: the kinds are its own labels; the established lineage criterion is weight inheritance (Hugging
  Face `base_model_relation`: finetune / adapter / quantized / merge; domain-adaptive pre-training, Gururangan et al.
  2020). Proposal: 0.5 for a model trained from the base's weights (ChatGPT from GPT-3.5, MentalBERT, BioBERT,
  DistilBERT); a lower value to be chosen for a model of the same architecture trained from scratch (RoBERTa, ALBERT,
  DeBERTa, XLM-R, CamemBERT, KoBERT …); 0 otherwise. Under it some draft "language" rows move down a tier.

### Addendum 2026-11-01 (4): lineage tiers decided; Grover false positives removed

- **Owner decided (2026-11-01):** "models using bert own weights can have 0.5 similarity. For same design but
  differently trained probably 0.25." Implemented in `fullscale_pipeline/m1/model_name_map.py` as `LINEAGE`
  (derived family -> base family, relation) with `SIMILARITY = {weights: 0.5, design: 0.25}`; my kinds (domain,
  language, hybrid, system, multimodal) are dropped. The encoder families now have pairs with BERT: DistilBERT 0.5;
  RoBERTa, ALBERT, DeBERTa, ELECTRA, ModernBERT, SpanBERT, MobileBERT, HuBERT 0.25; XLM-R to RoBERTa 0.25.
  Single-language models trained from scratch (KoBERT, CamemBERT, AraBERT …) move from 0.5 to 0.25. A base model
  inside a larger network ("DeBERTa-BiLSTM") and an application that runs the model ("GPTCoach") count as weights.
  Names that carry a base's name but are not derived from it get no pair (BiomedGPT, AffectGPT, BgGPT); MiniGPT-4 and
  PandaGPT are paired with LLaMA (built on Vicuna). Pairs are not chained. Trial review (`model_name_review.csv`):
  226 families with a pair, 124 weights, 80 design, 22 unchecked.
- **DECIDED (owner, 2026-11-01, "I agree with your proposal"): `UNCHECKED_SIMILARITY` = 0.25** for the 22 names whose training could not be checked (the builder refuses to run
  while it is None). My recommendation: 0.25, the lower of the two tiers, because the name shows at least the base's
  design family; not a decision.
- **Grover and the third pegboard article:** RL-205.

## Addendum 2026-11-01 (5) — chunk12v3 builder written and checked (owner's permission for code and prerequisite checks)

- **Code:** `fullscale_pipeline/m1/chunk12v3.py` (builder; every rule cites its decision), `model_name_map.py`
  (`model_level`, `model_similarity`: the soft ladder), `test_chunk12v3.py` (synthetic inputs with hand-computed cells,
  41 checks), `trace_chunk12v3.py` (real trial records, nothing written). Output, when run: a directory on RDS (author
  data stays on the cluster), sparse matrices, `index.json`, `missing.json` (missing rows; article×article diagonal),
  `manifest.json` (input hashes, counts, Frobenius norms over observed cells). The whole-matrix normalisation and the
  hold-out are left to the fit, per fold.
- **Checks passed:** hand-computed cells of child×article, child×parent (nested, cousin, nested + cousin in one cell,
  partial row normalisation), the soft Jaccard with one and two model names per side, P1–P5, missing rows; W by brute
  force and by prefix filtering equal to a naive all-pairs computation on three random sets (≈1,800 ties each, ≈150
  needing the soft match); the comparison catches a prefix that is too short and a prefix filter without model-name
  components. Real records (603 articles): unchanged child and parent hyperedges keep G3's content key (33,655 and
  9,785, no difference); cells recomputed independently agree to 1e-15; the two trial Grover units are removed;
  RoBERT mapped in PMC12370911; W on 29,147 child hyperedges identical by both algorithms (35,131 ties; 28.5 million
  pairs by brute force, 1.3 million by prefix filtering; 14 s vs 4 s).
- **Bug found and fixed by the trace:** units with no parent of their own, kept by G3 for cousins tied to the parents of
  another unit of their sentence (§6 item 11 of G3_POSTPROCESSING.md, owner 2026-10-26), were dropped because cousin
  parents were looked up within the unit. Now looked up in the sentence; such a unit is dropped only if none of those
  parents survives (603 articles: 20 units kept, 116 cousin ties).
- **Implementation choices to note (not new decisions):** (1) idf of words in W is ln(H/df), the form of the reading
  check on which τ = 0.4 was decided (soft_tau.py had used ln(H/(df+1)) + 1); (2) the cousin constant is computed as
  2^(1/√2) − 1 = 0.6325 (recorded as 0.633); (3) unmatched model names of two hyperedges are paired one-to-one to
  maximise Σ s · min(idf) (soft cardinality); generic class terms (`llm`, `language_model`, `transformer_model`) have no
  soft match; (4) prefix filtering bounds the soft overlap by giving each model name the token of its component of the
  model-similarity graph, so it is exact, not approximate.
- **Estimated full trial build:** about 5–10 minutes, under 3 GB. Not yet run.
- **idf form in W, measured (owner's question, 2026-11-01).** Reading check (τ decided on it): ln(H/df). `soft_tau.py`
  (ladder shares, 2026-10-31) used ln(H/(df+1)) + 1, copied by the assistant from the child×article formula — an
  inconsistency. Ladder shares reaching τ 0.4, smoothed → plain: tier 1.00 → 0.98; version 0.98 → 0.95; bare vs
  versioned 0.80 → 0.79; chatgpt 0.5 0.62 → 0.57; lineage 0.5 0.24 → 0.20. W on 603 articles: 35,127 ties (plain) vs
  35,141 (smoothed), 33,019 in common (94%); the others lie near τ. **DECIDED (owner, 2026-11-01): plain ln(H/df) for W.** Full build approved the same day.
- **Full build done (2026-11-01, RL-206):** `PG/../m1_chunk12v3/psych_trial_v2/`; W identical by both algorithms after a
  last-bit symmetry fix. The layer-1 child×parent measurements (`plans/ticket107_layer1/`) omitted 6,256 co-occurrence ties
  (cousin hyperedge × parent hyperedge of the same sentence, where the parent hyperedge lies in another unit of the
  sentence; same lookup error as the first builder draft); not re-run. (First recorded as 4,916, which counted only units
  without a parent of their own; corrected the same day.)

## Addendum 2026-11-01 (6) — layer-1 scripts rerun; hold-out measurements on the built matrices

- **Layer-1 scripts rerun with co-occurrence ties looked up across the sentence** (owner's permission; old vs new on the
  same 2,136 articles): child×parent cells 225,036 → 231,292; parent-row partial normalisation table: share of the
  matrix's squared mass, after normalisation, 1–3 ties 15.3% → 14.9%, 4–5 32.5% → 31.6%, 6–10 39.4% → 39.1%, 11–20
  11.3% → 12.4%, 21–50 1.1% → 1.6%, 51+ 0.4% → 0.4%; idf statistics (one-word children 45.1% → 45.3% of ties; mass that
  moves between idf bases 4.8% → 4.7%) and recurring pairs (3,408 → 3,518) change little. No decision rests on a
  number that changed materially.
- **Hold-out measurements** (`fullscale_pipeline/m1/holdout_measure.py`, build `psych_trial_v2`):
  eligible ties (both entities ≥ 2 ties) and one random draw of the 10 groups under the cap:

  | Matrix | Ties | Eligible | Hidden ties per group | Hidden empty cells at 10% |
  |---|---|---|---|---|
  | child×article | 175,086 | 86,463 (49.4%) | 8,646 | 20.9 M |
  | child×parent | 231,223 | 148,763 (64.3%) | 14,876 | 352.1 M |
  | article×affiliation (appr. 2) | 6,051 | 4,071 (67.3%) | 407 | 0.53 M |
  | author×affiliation (appr. 1) | 12,512 | 4,741 (37.9%) | 474 | 2.4 M |
  | author×article (appr. 1) | 11,131 | 1,858 (16.7%) | 186 | 2.1 M |
  | article×article (appr. 2) | 1,107 | 876 (79.1%) | 88 | 0.23 M |

  The cap never prevented a tie from being placed (100% of eligible ties placed). child×article: 9,227 child
  hyperedges are eligible (9.4%); in one group 801 of the 4,176 with exactly 2 articles lose a tie.
  *[2026-11-05, owner's questions; script re-run, output saved as `fullscale_pipeline/m1/holdout_measure.txt`. **Each
  group holds 10% of the eligible ties, not of all ties**: as a share of all ties, child×article 4.9%, child×parent 6.4%,
  article×affiliation 6.7%, author×affiliation 3.8% (author×article 1.7%, article×article 7.9%, not hidden); across the
  10 groups every eligible tie is hidden exactly once, ineligible ties never. Per-group range (min–max): child×article
  8,474–8,880; child×parent 14,705–15,088; article×affiliation 369–424; author×affiliation 445–529. Entities losing a
  tie in group 1 (rows / columns): child×article 1,477 of 2,121 eligible articles / 3,465 of 9,227 child hyperedges;
  child×parent 11,739 of 35,546 parents / 5,366 of 15,390 children; article×affiliation 370 / 326; author×affiliation
  451 / 321 — no group rests on a few entities. Empty cells follow option B (below): 10% capped at 1 million, so for the
  two semantic matrices 1 M of 20.9 M (child×article) and of 352 M (child×parent) potential hidden empty cells.
  **Whether the groups are large enough** has no textbook threshold: 10% per fit is standard 10-fold practice (ESL
  §7.10; Kohavi 1995 recommends ten-fold for model selection; for matrices, larger held-out sets tend to under-fit and
  smaller ones to over-fit, Owen & Perry 2009; survey: Arlot & Celisse 2010), the precedent for collective factorisation
  uses cell-wise 10-fold CV (Held, Lindbäck & Jörnsten 2024), and edge-sampling cross-validation for choosing K in
  networks keeps 90% of node pairs for training and reports stable accuracy for 85–100% (Li, Levina & Zhu 2020,
  *Biometrika*). The test is empirical: score differences between candidates against the standard error over
  groups and the seed margin δ; if intervals are too wide with all 10 groups, the remedy is a repeated, independent
  10-group split (repeated cross-validation), not a larger held-out share (more ties removed from sparse entities).
  **Limitation to state with any held-out result:** only ties whose two entities have ≥ 2 ties can be hidden, so
  held-out prediction measures how well ties of recurring entities are predicted (the cold-start exclusion of link
  prediction). Owner (2026-11-05): agrees with this approach.]*
  **Cost of the hidden empty cells:** leaving them out of a squared-error loss means evaluating the reconstruction on
  them every epoch (the trace trick covers only the full matrix): 0.08 s per million cells (forward + backward, one
  thread, K 4–5), so child×parent 27–29 s per epoch, 15–16 h per 2,000-epoch fit, 2.8 GB of indices; child×article
  1.6 s per epoch, about 1 h per fit. Not feasible as decided for child×parent; heavy for child×article.
- **Column normalisation for hyperedges with no tie in W:** cannot be measured from the matrices; it needs fitted
  factor matrices with and without the regulariser, i.e. the M1 fit code, not yet written.
- **DECIDED (owner, 2026-11-01): author×article and article×article get no hidden cells** (neither ties nor empty
  cells) in the Psychology trial; both stay fully in every fit's training loss. Reasons: author×article 83% of ties
  never eligible, the eligible ones are the scarce multi-article persons, 186 hidden ties per group; article×article
  mean degree ≈ 1 (near the detectability limit), 88 hidden ties per group. Their fit is reported in-sample (per-entity
  fit diagnostic, 2026-10-31).
- **DECIDED (owner, 2026-11-01): option B for hidden empty cells in the model-selection fits of the trial** — 10% of a
  matrix's empty cells, at most 1 million per matrix (affects child×parent and child×article; drawn uniformly; the
  score on them scaled to the matrix's full empty-cell count in the combined score). Departs from the 2026-10-17 rule
  "empty cells hidden at the same share as ties" for those two matrices; consequence stated: the visible part is
  slightly sparser, absolute scores on hidden ties slightly pessimistic, comparisons between K or λ unaffected.
  Open, for later: final models refitted on all cells after the settings are chosen (standard practice, not yet decided).

## Addendum 2026-11-02 — layer 2, element L2.1 (scale basis of each matrix): provisional decision

Measurements on build `psych_trial_v2` (read-only scratch scripts; layer-1 weights applied):

- **Best share of each matrix that K communities could capture if it were fitted alone** = (σ₁²+…+σ_K²)/‖X‖²
  (Eckart–Young upper bound; σ_m = singular values, the strengths of the matrix's best rank-1 layers). Checked by a
  second exact method (agreement to ~1e-15), by the identity σ_m² = journal sizes in article×journal, and by a
  single-matrix NMF at K = 4 (same shares to the third decimal).

  | Matrix | K = 4 | K = 10 | Effective layers (‖X‖⁴/Σσ_m⁴) |
  |---|---|---|---|
  | child×parent | 0.0123 | 0.0210 | 6,903 |
  | child×article | 0.0310 | 0.0448 | 800 |
  | author×article | 0.0098 | 0.0182 | 1,862 |
  | author×affiliation | 0.0281 | 0.0591 | 660 |
  | article×affiliation | 0.0301 | 0.0629 | 575 |
  | article×journal | 0.2298 | 0.4076 | 41.6 (= effective number of journals) |
  | article×article | 0.0262 | 0.0573 | 366 |

  article×journal's bound is 7–9× that of child×article, the affiliation matrices and article×article, 19× child×parent,
  23× author×article. With equal relation weights under Frobenius scaling it holds 74% of the error that 4 communities
  could remove at most (approach 1; 69% with a 50/50 domain split). That removable part is itself only ~6% of the total
  loss; the 74% is an upper bound per matrix fitted alone, not a share of community content.
- **What layer 1 (σ₁) is per matrix:** semantic matrices — the general level of frequent child hyperedges (llm, be, use,
  chatgpt; centring lowers σ₁ by 14–25%); social matrices — the single largest group (one journal, one organisation,
  ~3 authors; centring changes σ₁ ≤ 3%). So σ₁-based scaling (MFA, option b) measures different things in the two
  domains, and a social matrix's weight would rest on one group.
- **Entropy-based weights considered:** Shannon entropy over cells ≈ a tie count (article×journal has the most even cells,
  1.00 of ties), blind to the partition structure; entropy over layers (effective layers, above) does detect it but needs
  an arbitrary weight formula. No v9.4 step acts between relations except the 50/50 domain split (checked: Frobenius
  scaling, Z off-diagonal penalty, concentration floor and doxa hoarding — the two entropy uses —, collapse check,
  domain balance, coherence, sparsity).
- **Journal alternatives (best share at K = 4):** same-journal article×article unweighted 0.626 (worse); Newman 1/(n−1)
  0.016; article×journal with columns × 1/√n 0.010 (56% of the matrix on 215 singleton journals), the same with singleton
  journals missing 0.024; journal column × idf 0.102.
- **Evidence on journals:** same-subfield rate of within-journal pairs (OpenAlex subfield; random pair 0.25): journals of
  2–3 articles 0.447, 4–9 0.424, 10–30 0.399, 31+ 0.341, the most popular journal 0.262 (OpenAlex topics use the venue
  name, so inflated). **Owner's point: within-subset popularity, not size; journals differ qualitatively** (subfield key
  journals, intersections of subfields, intersections with off-subset fields). Check, 2015–2025, journals with ≥ 10
  working-corpus articles: pooled psychology-primary share 0.03 / 0.05 / 0.04 / 0.11 / 0.11 for journals with 1 / 2–3 /
  4–9 / 10–30 / 31+ psychology-primary articles; psychology-majority journals only among the popular ones (6 of 29,
  0 of 107). The popular group mixes psychology/psychiatry journals (37–61%) with multidisciplinary and technical
  journals (5–11%), so popularity alone does not separate the kinds.

**DECIDED (owner, 2026-11-02: "I agree with your L2.1 proposal"): option (a), Frobenius scaling (each matrix divided by
its Frobenius norm, ‖X‖² = 1), is the provisional scale basis.** Reasons: the same meaning in every matrix and both
domains; depends on all ties, not one group; independent of K; already in the code. **The weighting of article×journal
stays open until an ablation in the first M1 fits** (owner's proposal), all arms under (a), several seeds each:
(1) no article×journal; (2) binary; (3) binary with an overall multiplier (e.g. 1/4, 1/8); (4) journal column × idf;
(5) columns × 1/√n with singleton-journal ties missing. Measures: agreement of article memberships between arms (Track A/B
matching, shuffle chance level; arm 1 the reference); each matrix's captured share in the fitted model; journal–community
association against a shuffled-journal baseline; prediction of the held-out ties of the other matrices. Cost to be
estimated when the fit code exists; running it needs the owner's permission. Option (b) (σ₁ scaling) is not adopted;
it may still serve as a robustness arm.

## Addendum 2026-11-02 (2) — layer 2, element L2.2 (relation weights) with the placement of child×article (former L2.3)

Matrices per approach (same shape in both): semantic child×parent; bridging child×article (a semantic and a social
facet); social author×article, author×affiliation, article×journal (approach 1) or article×affiliation, article×article,
article×journal (approach 2). Options presented: A 50/50 between domains, child×article semantic (v9.4 rule); B 50/50,
child×article social; C child×article half in each domain; D thirds (semantic / bridging / social); E equal per matrix.
Established practice weighed: equal per matrix (coupled factorisation, MFA); equal per group then per matrix
(Hierarchical MFA, Le Dien & Pagès 2003); noise-based weights (Wilderjans et al. 2009 — rewards easily fitted matrices,
so would strengthen the journal pull); cross-validated weights (optimise prediction, not the intended balance; small
social held-out sets); Optuna tuning (excluded, CLAUDE.md §4.7).
Pull indicator (weight × best share capturable at K = 4 alone, as % of the sum; upper bound): under A, with the journal
matrix at arm-5 strength, child×parent / child×article / social = 15 / 37 / 49% (approach 1), 13 / 32 / 55%
(approach 2); with the binary journal matrix the social side takes ~80% under A and the journal 58–74% under every
option — relation weights cannot fix the journal pull (left to the ablation).

**DECIDED (owner, 2026-11-02: "I agree with version A (50/50 split following the 13.9v4)"): option A** — semantic and
social domains 0.5 each; child×article counted on the semantic side; equal weights within a domain: child×parent 0.25,
child×article 0.25, each of the three social matrices 1/6 (both approaches). This makes former element L2.3
(child×article) decided as part of L2.2.
Open: in the journal ablation, (i) renormalise the other social matrices so the social half stays 0.5 (assistant's
recommendation) or (ii) keep them at 1/6 and let the social half shrink. The weights assume squared error; if the
β = 1 vs 2 comparison leads to KL, L2.1 and L2.2 are to be rechecked. Ablation arms 4–5 test, not overturn, P4
(2026-10-30: no frequency down-weighting of journals).
*[2026-11-02, owner, on L2.2: **DECIDED — the weight is a rule, not a constant**: w_r = 0.5 / n_d, n_d = the number of
active matrices of r's domain in that fit (as v9.4 `w_soc`/`w_sem`), so the weights follow any change in the matrix set
(ablation arms, approach 1 vs 2, article×article falling back to a regulariser). Currently both approaches have 3 social
matrices (1/6 each) and 2 semantic (1/4 each). **DECIDED — journal ablation: rescale (option i)**, by the same rule (no
journal matrix → 1/4 for each remaining social matrix). **DECIDED — equal weights for child×parent and child×article**
("I'd keep equal weight", A0). Pending the owner's answer: whether to add one test arm A1 (semantic half split 0.7/0.3,
child×parent 0.35 / child×article 0.15) to the first fits, and the rule by which A1 would replace A0.]*
*[2026-11-02, **DECIDED (owner: "I think we can add A1 arm")**: the first fits include one arm A1 (semantic half split
0.7/0.3: child×parent 0.35, child×article 0.15; social half unchanged), several seeds, beside A0. A1 never replaces A0
automatically; proposed criteria for the owner's decision: A1 raises child×parent's captured share beyond seed variation;
child×article's captured share, the share of communities drawing on both domains and held-out prediction stay within
seed variation; the text check favours A1. Terms fixed in the reply of the same day: weight (the multiplier set), pull
(weight × best share capturable by K communities on that matrix alone; an upper bound, used to derive A1's ratio at
K = 4), realised share (weight × share captured in the fitted model), influence proper (change in communities when the
matrix is removed or reweighted; measured only by ablation).]*

## Addendum 2026-11-02 (3) — layer 2, element L2.4 (the two sparse matrices): decisions and pre-registration

Measured (build `psych_trial_v2`): author×article 11,131 ties; 9,259 of 10,052 persons (92%) have one article and hold
83% of its squared total; best share capturable at K = 4 0.0098 (0.0557 with only the 793 persons with 2+ articles).
article×article 1,107 pairs, 739 tied articles, mean degree 1.04, top 10% of pairs hold 59% of its squared total; share
at K = 4 0.026. Weight per effective tie (weight / exp of the cell entropy): child×parent 1.4e-6, child×article 2.0e-6,
author×article 1.8e-5 (13×), article×article 2.4e-4 (172×); pull (weight × share at K = 4): 0.0031, 0.0078, 0.0016,
0.0044. Single-paper persons carry 90% of author×affiliation's ties; without them 514 of 2,511 organisations and 1,970 of
6,446 article–organisation links through persons would remain.

- **DECIDED (owner, 2026-11-02): keep all persons in author×article** (approach 1); no sparsity adjustment of either
  matrix's weight (the rule 0.5 / n_d applies).
- **DECIDED (owner, 2026-11-02): the first fits include an arm "approach 2 without article×article"** (arm N, beside
  approach 2 with it, arm W; the two remaining social matrices then get 1/4 each by the rule).
- **DECIDED (owner, 2026-11-02): pre-registered outcomes of W vs N** ("outcome", not "scenario", which is kept for
  community change types). Same 5 folds and hidden cells in both arms, S seeds each (e.g. 5).
  - **M1, held-out prediction.** Squared error on hidden ties and on hidden empty cells (scaled to the full empty count),
    lower is better. Primary: child×article and child×parent (training weight 0.25 in both arms). article×affiliation
    reported separately (its weight rises from 1/6 to 1/4 in N; worse in N despite the higher weight is strong evidence
    that article×article helps). Δ per fold = score(N) − score(W), arm means over seeds; δ = 95th percentile of the
    absolute per-fold difference between two seed halves of the same arm, over all splits; 95% interval of mean Δ over
    the 5 folds. Classes: **adds information** (interval > 0 and mean Δ ≥ +δ); **misleads** (interval < 0 and mean Δ ≤
    −δ); **redundant** (interval within (−δ, +δ); equivalence by two one-sided tests, Schuirmann 1987, Lakens 2017);
    **inconclusive** (otherwise).
  - **M2, change in memberships.** Track A and Track B (CLAUDE.md §4.24: Hungarian matching on all shared facets, then
    per-article comparison of membership profiles; chance-adjusted (real − chance)/(1 − chance) with row shuffles)
    between W and N; "memberships changed" if below the 5th percentile of the within-arm seed-pair scores, per track.
  - **M3, team-shaped communities.** Co-author group = connected group of article×article (208; largest 159 articles).
    For community k: s_k = (its article membership mass in its largest co-author group) / (its total article mass),
    with m_ik = article i's weighted membership (ticket 100; rows sum to 1; untied articles count in the total, in no
    group). Team-shaped if s_k > 95th percentile of 200 shuffles of group labels among the 739 tied articles (sizes
    kept) **and** s_k ≥ 0.25. Measured in both arms (N is the reference).
  - **Actions:** adds information → keep (team-shaped communities, if any, reported as a finding, checked against N);
    misleads → fallback, article×article becomes a regulariser (with or without team-shaped communities);
    redundant without team shape → keep, reported as redundant; redundant with team shape → owner decides after the text
    check, default keep; inconclusive → default keep, more seeds only on the owner's request. M2 qualifies every row
    (unchanged memberships → little effect whatever the class). Classified at the chosen K and reported for the others.

## Addendum 2026-11-02 (4) — layer 2, element L2.5 (comparing approach 1 and approach 2): pull across K; first decisions

**Best share K communities could capture of each matrix fitted alone** ((σ₁²+…+σ_K²)/‖X‖², upper bound; build
`psych_trial_v2`, layer-1 weights; `svds`, 31 values):

| K | child×parent | child×article | author×article | author×affiliation | article×affiliation | article×article | article×journal |
|---|---|---|---|---|---|---|---|
| 2 | 0.0075 | 0.0249 | 0.0059 | 0.0153 | 0.0165 | 0.0154 | 0.1548 |
| 3 | 0.0101 | 0.0280 | 0.0079 | 0.0222 | 0.0236 | 0.0208 | 0.1937 |
| 4 | 0.0123 | 0.0310 | 0.0098 | 0.0281 | 0.0301 | 0.0262 | 0.2298 |
| 5 | 0.0140 | 0.0336 | 0.0114 | 0.0338 | 0.0360 | 0.0316 | 0.2617 |
| 6 | 0.0156 | 0.0361 | 0.0128 | 0.0394 | 0.0418 | 0.0370 | 0.2932 |
| 8 | 0.0185 | 0.0406 | 0.0156 | 0.0495 | 0.0524 | 0.0479 | 0.3513 |
| 10 | 0.0210 | 0.0448 | 0.0182 | 0.0591 | 0.0629 | 0.0587 | 0.4076 |
| 12 | 0.0233 | 0.0490 | 0.0206 | 0.0679 | 0.0730 | 0.0695 | 0.4522 |
| 15 | 0.0265 | 0.0551 | 0.0242 | 0.0809 | 0.0871 | 0.0858 | 0.4930 |
| 20 | 0.0312 | 0.0649 | 0.0299 | 0.1020 | 0.1094 | 0.1121 | 0.5511 |
| 25 | 0.0353 | 0.0743 | 0.0351 | 0.1202 | 0.1292 | 0.1369 | 0.5980 |
| 30 | 0.0391 | 0.0833 | 0.0401 | 0.1372 | 0.1476 | 0.1602 | 0.6365 |

**Pull** (weight × share; weights by the decided rule: child×parent and child×article 0.25, each social matrix 1/6;
social totals exclude article×journal, which is the same in both approaches):

| K | Semantic | Approach 1 social | Approach 2 social | Appr. 2 / appr. 1 | Semantic share of pull excl. journal, appr. 1 / appr. 2 | article×journal (binary) share of all pull, appr. 1 | child×article / child×parent share |
|---|---|---|---|---|---|---|---|
| 2 | 0.0081 | 0.0035 | 0.0053 | 1.50 | 70% / 60% | 69% | 3.31 |
| 3 | 0.0095 | 0.0050 | 0.0074 | 1.48 | 66% / 56% | 69% | 2.78 |
| 4 | 0.0108 | 0.0063 | 0.0094 | 1.48 | 63% / 53% | 69% | 2.53 |
| 5 | 0.0119 | 0.0075 | 0.0113 | 1.50 | 61% / 51% | 69% | 2.40 |
| 6 | 0.0129 | 0.0087 | 0.0131 | 1.51 | 60% / 50% | 69% | 2.32 |
| 8 | 0.0148 | 0.0109 | 0.0167 | 1.54 | 58% / 47% | 70% | 2.19 |
| 10 | 0.0165 | 0.0129 | 0.0203 | 1.57 | 56% / 45% | 70% | 2.14 |
| 12 | 0.0181 | 0.0148 | 0.0237 | 1.61 | 55% / 43% | 70% | 2.10 |
| 15 | 0.0204 | 0.0175 | 0.0288 | 1.64 | 54% / 41% | 68% | 2.08 |
| 20 | 0.0240 | 0.0220 | 0.0369 | 1.68 | 52% / 39% | 67% | 2.08 |
| 25 | 0.0274 | 0.0259 | 0.0443 | 1.71 | 51% / 38% | 65% | 2.10 |
| 30 | 0.0306 | 0.0295 | 0.0513 | 1.74 | 51% / 37% | 64% | 2.13 |

Interpretations: (1) approach 2's social side has ~1.5× approach 1's pull at any K in the likely range (1.48–1.64 for K 3–15);
(2) as K grows the balance shifts to the social side (separable small groups — an organisation's people, a team's
articles — can be picked up one per extra community; semantic structure is diffuse); in approach 2 the social side
overtakes the semantic from K ≈ 8, so extra communities at high K are expected to be organisation- or team-shaped
(watched by M3-type measures, per-K reporting and the share of communities drawing on both domains); (3) the journal
pull stays at 64–70% at every K; (4) the equal-pull ratio behind A1 falls from 2.5 (K = 4) to ~2.1 (K ≥ 8), i.e. a split
of ~0.68/0.32 instead of 0.7/0.3 — A1 kept as defined. Caveat: bounds per matrix alone; at high K part of each share is
small isolated groups, which a joint fit uses only where several matrices agree.

**DECIDED (owner, 2026-11-02): the approaches are compared at both K₁ and K₂** (each approach's own chosen K; each
approach also fitted at the other's K), with the full curve over the searched K range as context; each approach's own K
is reported as a finding (owner agreed to both proposals of Part 3 and chose "both K₁ and K₂" over the mean of K₁, K₂).
Open: Part 1 (no correction for the difference in pull, stated as part of the comparison), Part 2 (hold-out groups of
child×article and child×parent drawn once and shared by both approaches — already the 2026-10-15 rule "the same hidden
cells of the shared relations are used in both approaches", now limited to the semantic matrices because article×journal
has no hidden cells since 2026-10-29), Part 4 (pre-registered outcomes of the comparison), the arm plan.
*[2026-11-02, owner, L2.5 continued. **DECIDED — Part 1:** no correction for the difference in pull between the
approaches (approach 2's social side ~1.5×); stated as part of the comparison and read with the realised shares.
**DECIDED — Part 2, "when applicable":** for the comparison *between* approaches, the hold-out groups of child×article and
child×parent are drawn once and shared by both approaches (paired per fold); for comparisons *within* one approach (e.g.
between K values) the approach's own non-semantic matrices with hidden cells (its affiliation matrix) stay pertinent and
enter the combined score as decided 2026-10-29. **DECIDED — Part 4:** the pre-registered outcomes of the comparison:
stability gate (Track A/B against chance; an approach that fails it is not ranked); M1 semantic held-out prediction with
classes approach 1 better (interval > 0, mean Δ ≥ +δ, Δ = score(appr. 2) − score(appr. 1)) / approach 2 better
(interval < 0, mean Δ ≤ −δ) / equivalent (interval within ±δ, two one-sided tests) / inconclusive; M2 membership
agreement between the approaches on shared facets (Track A/B, chance-adjusted, vs within-approach seed pairs, 5th
percentile); M3 per-entity fit and coverage; M4 authors' memberships (fitted in appr. 1 vs derived from articles in
appr. 2, persons with 2+ articles); text check. Interpretation: equivalent + same communities → representation does not
matter, choose by research aim (author memberships vs parsimony); equivalent + different → report both, text check and
M3 decide which leads, owner's decision; one better → lead with it, other as robustness; inconclusive → report both,
no ranking. Ranking always the owner's. Arm plan: assistant's staged proposal in `plans/ticket107_layer2/
test_architecture.py` (output `test_architecture.txt`), awaiting the owner.]*
*[2026-11-03, spectral pre-estimates of K per matrix (scratch, build `psych_trial_v2`, not decisions). Bethe Hessian
(Saade, Krzakala & Zdeborová 2014; Le & Levina 2015) on each matrix's binary tie pattern as a bipartite graph, number of
negative eigenvalues: author×article 33, author×affiliation 26, article×affiliation 16, article×article 9, child×article 3,
article×journal 0 (not applicable: a partition is a union of stars, which the method does not count), child×parent not
finished (too slow at 134k nodes). These partly count disconnected groups (e.g. 208 co-author groups) and disagree
widely, so they bound rather than estimate K: no single matrix supports more than ~30. Horn's parallel analysis with
degree-preserving shuffles failed as a tool here: layer-1 weights tie cell values to tie counts, the shuffle breaks
that link, and every real matrix fell below its shuffles (ratios 0.4–1.0). Seeds: v9.4 used 10 stability seeds; the
relative precision of a standard deviation from n runs is ≈ 1/√(2(n − 1)) (5 → ±35%, 10 → ±24%).]*

## Addendum 2026-11-03 — first-fit architecture: seeds, K range, coarse-to-fine K search

- **Seeds — owner (2026-11-03):** 10–20 seeds per hold-out group, as many as fit a total of 1–2 weeks of computation;
  the number is set once the M1 fit code exists and one fit has been timed (at least 10). Fits ≈ 390 × S before reuse
  (S = 10: 3,900; 20: 7,800). Reason for more than 5: δ is estimated from the seed spread, whose relative error is
  ≈ 1/√(2(S−1)) (35% at 5, 24% at 10, 16% at 20).
- **Hold-out schemes:** reminder given; settled 2026-10-29/11-01 (10%, 10 groups of which 5 used, relation-by-relation
  dropped, cap and eligibility, option B); the 2026-10-17 three-scheme comparison is superseded.
- **K range — measurements** (`plans/ticket107_layer2/bethe_hessian_counts.py`, output `bethe_hessian_counts.txt`):
  (1) Horn's parallel analysis with degree-preserving shuffles fails here: real singular values fall below the shuffled
  ones (child×parent 0.38 of the shuffle at layer 1), the known effect of very unequal tie counts in sparse matrices
  (Krzakala et al. 2013). (2) Bethe Hessian counts of detectable communities in each matrix's tie pattern (Saade,
  Krzakala & Zdeborová 2014; Le & Levina 2015), counted exactly by Sylvester's inertia (negative pivots of a symmetric
  factorisation; identical to Lanczos on article×article 15, article×affiliation 20, article×journal 0), for two choices
  of r (moment-based / mean-degree): child×parent 4 / 23; child×article 5 / 1; author×article 41 / 82; author×affiliation
  36 / 100; article×affiliation 20 / 23; article×article 15 / 21; article×journal 0 / 0 (artefact: a partition into
  separate stars; structurally it supports up to its 169 journals with ≥ 2 articles). The semantic counts depend
  strongly on r (very unequal tie counts), so they are a rough range, not a point; article-level social counts 15–23;
  person-level counts (36–100) reflect small teams and organisations finer than communities should resolve.
- **K principle (assistant's proposal, owner's decision pending in its wording; grid accepted below):** K_min = 2;
  K_max ≈ 20, the order of the article-level detectable counts and still readable for the text check, extended to 25,
  32 if the best coarse K is 20; spacing ×~1.6. This widens the decided trial range 2–10 (2026-10-17).
- **DECIDED (owner, 2026-11-03: "If you think that this approach is justified … lets follow it"; assistant judged it
  justified): coarse-to-fine K search.** Stage 1 runs at the coarse grid K = 3, 5, 8, 13, 20; stage 2, at the chosen
  journal arm J*, fills in every integer K inside the band(s) of the coarse curve (K values within one standard error of
  the best held-out score; several intervals if the band is split; 2 added if the band reaches 3), about 6 new K values
  per approach (≈ 600 fits at S = 10 against ≈ 1,400 for the full grid 2–20). Justification: held-out curves in K are
  smooth (gains fall roughly with log K, as in the capturable shares of 2026-11-02 (4)), so a coarse grid locates the band
  and refinement resolves it; the risk (a narrow optimum between coarse points outside the band) is covered by filling
  every interval that touches the band. The 2026-10-17 rule "grid and coarse search both run" is replaced by this
  procedure for K up to 20.
- **Architecture** updated (`plans/ticket107_layer2/test_architecture.py`, `test_architecture.txt`): stage 1 journal
  ablation at the coarse grid; stage 2 refinement at J*; stage 3 pre-registered comparisons at K₁ and K₂ (approaches;
  A1 in both approaches; approach 2 without article×article). Owner: "the plan looks good overall". Prerequisites before
  stage 1: the M1 fit code, the §8.2 mechanisms and their λ values, pre-registration of decision D1 (journal weighting).
*[2026-11-03, **DECIDED (owner: "I approve the principle in general")**: K principle — K_min = 2, K_max ≈ 20, extended to
25, 32 if the best coarse K is 20; ×~1.6 spacing for the coarse grid. Owner asked for a method note on the Bethe
Hessian / inertia shortcut for an external check by another model: `plans/ticket107_layer2/bethe_hessian_method_note.md`.]*
*[2026-11-03, after the owner's external triangulation (Gemini; ChatGPT, file `Triangulation on computational shortcut by
ChatGPT`): checks run (`plans/ticket107_layer2/bethe_hessian_checks.py`/`.txt`; summary in `bethe_hessian_method_note.md`,
"Update"): factorisation residuals ≤ 4e-14, identical counts from a Bunch–Kaufman LDLᵀ on the five graphs up to 12.2k
nodes, shifted counts unchanged — the inertia counts are numerically sound. The counts depend strongly on r (child×parent
1–51, author×affiliation 27–108, article×affiliation 5–23, child×article 1–7). Wording adopted: the counts are exploratory
diagnostics, not estimates or upper bounds of the shared K; K_max = 20 is a motivated initial search range, judged by
held-out prediction and stability and extended if the optimum is at 20; article×journal's 0 is a structural property of
a union of stars, not an artefact. **Correction:** the note of commit 7e4f55d above (counts 33, 26, 16, 9, 3, child×parent
unfinished; "no single matrix supports more than ~30") was written in another session and is not reproduced by the
verified counts (`bethe_hessian_counts.txt`: 41, 36, 20, 15, 5, child×parent 4 at moment-based r; Lanczos and
Bunch–Kaufman agree); the cause was not traced; the verified counts supersede it.]*
*[2026-11-03, **DECIDED (owner: "I agree with both of your proposals")**: (1) no synthetic bipartite validation of the
Bethe Hessian count (its only use would be to refine the starting search range); (2) instead, **K = 32 is fitted in
stage 2 unconditionally** for both approaches (≈ 100 fits at S = 10), and the grid is extended to about 50 if 32 is best
or inside the band. **Documentation of the calculations** (owner's request): `plans/ticket107_layer2/README.md` (terms,
one row per script, the Bethe Hessian shortcut and its checks); scripts and their outputs in the same folder
(`capturable_shares`, `layer1_character`, `entropy_measures`, `journal_variants`, `journal_checks`, `weighting_options`,
`sparse_matrices`, `parallel_analysis`, `bethe_hessian_counts`, `bethe_hessian_checks`, `test_architecture`), all
re-run 2026-11-03 and reproducing the numbers recorded in the addenda.]*

## Addendum 2026-11-03 (2) — layer 2, element L2.6 (held-out score): first decisions

- **DECIDED (owner, 2026-11-03): selection on the weighted squared error of the hidden cells** (Σ_r w_r × hidden error of
  matrix r, the training loss's own form), with a per-matrix readable score reported alongside. Owner asked not to call
  it "skill" unless established; term proposed: **held-out captured share** = 1 − hidden error / hidden error of the
  prediction 0 (the captured share used throughout, on hidden cells; in forecast verification the MSE skill score
  relative to a zero reference, Murphy 1988). Precision/recall do not apply (they need a threshold on predictions).
- **DECIDED (owner, 2026-11-03): final refit** on all cells with the chosen settings is part of the pipeline, but as a
  separate, shorter script written once the settings are selected, not in the first-fit script.
- Open: per-fold recomputation of layer-1 weights (owner's concern: hidden cells' targets then follow the visible
  cells' distribution; assistant to show how established it is and, if wanted, measure how much the weights move);
  scoring weights across arms (clarified as the relation weights w_r); standard error from the 5 hold-out-group means,
  with S = 10–20 seeds per group (decided 2026-11-03).
*[2026-11-03, owner, L2.6 continued. **DECIDED — per-fold recomputation** as proposed (child×article: idf_article,
partial row normalisation, Frobenius norm; child×parent: idf_parent, partial row normalisation, Frobenius norm;
author×affiliation / article×affiliation: row normalisation, Frobenius norm; nothing for matrices without hidden cells,
for W, or for the relation weights), with hidden ties' targets expressed at the fold's own weights — the standard rule
against leakage (Hastie, Tibshirani & Friedman, ESL §7.10.2; Kaufman, Rosset & Perlich 2012; transforms fitted on the
training part and applied to the held-out part). **DECIDED — term "held-out captured share"** (1 − hidden error /
hidden error of the prediction 0). **DECIDED — scoring weights** ("as long as it follows established practices": a fixed
evaluation criterion across the models compared): within an arm, that arm's relation weights w_r; across arms or
approaches, the primary score is child×article and child×parent only (w_r = 0.25 in every arm), the affiliation matrix
reported separately; this also applies to D1. Point 4 (standard error from the 5 hold-out-group means): illustrative
example requested.]*
*[2026-11-03, owner, L2.6 point 4 and the band. **DECIDED** ("point 0 agree with your proposal"; "for the rest I agree"):
(0) a K's score is the **mean over the 5 hold-out groups** of each group's **mean over its S seeds** (not the minimum or
maximum: they compare the easiest/hardest hidden-cell set, not K; choosing a seed by its held-out error would make the
score optimistic); reported beside it, the held-out score of each group's **seed with the lowest training loss**, flagged
if it gives a different band. SE = SD of the 5 group means / √5 (groups are the data-sampling units; seeds only sharpen
each group's mean). Band = all K with mean ≤ best mean + SE of the best K (classic one-standard-error rule, ESL §7.10).
Cases: band reaching the lowest coarse value (3) → add K = 2; split band → fill each interval; band too wide to decide →
add the 5 unused hold-out groups (SE ≈ √2 smaller). Choice within the band after the stability gate by inspection and
the text check, reasons recorded (the textbook rule's smallest K is reported). (1) **K = 32 stays unconditional.**
**Owner's addition:** if a K above 13 beats 13 but 32 does not beat it, K = 20 (already on the coarse grid) locates the
interval (13–20 or 20–32); **large intervals are searched coarse-to-fine as well**: when an interval touching the band
spans more integers than the refinement budget (e.g. 20–32), first fit its approximate geometric midpoints (×~1.25
steps, e.g. 25 between 20 and 32), recompute the band, then fill every integer of the interval(s) still touching it. The
same applies to an extension beyond 32 (32 → 40 → 50).]*

## Addendum 2026-11-05 — D1 (journal weighting): pre-registration document

Full text, with terms, notation, motivation and worked examples: `plans/ticket107_layer2/D1_journal_preregistration.md`
(examples and power numbers: `d1_examples.py` / `.txt`). Measures: D1-M1 held-out prediction of the semantic hidden
cells (classes adds information / misleads / redundant / inconclusive, as L2.4); D1-M2 change in article memberships vs
J1 (Track A/B); D1-M3 realised share of article×journal (flag threshold open); D1-M4 journal-shaped communities
(shuffle test with journal sizes kept, p < 0.05 and share ≥ 0.25; J1 the baseline). **DECIDED (owner, 2026-11-05):**
singleton journals are not counted in D1-M4 and are reported separately (article-dominated communities); **one J* per
approach** (J*₁, J*₂), each approach also fitted at the other's J* (cross-fits; approach comparison 2 approaches × 2 J
× 2 K). Proposed: the decision rule; 999 shuffles instead of 200 (also for L2.4-M3). Open: D1-M3 threshold; K at which
classes are read (proposed 2 of K = 5, 8, 13); multiplicity correction (Dunnett vs Bonferroni) and error estimate
(pooled block error vs 10 groups).
*[2026-11-05, owner, D1 decisions: **DECIDED** — D1-M3 flag "journal-dominated" = journal realised share ≥ the semantic
domain's realised share ("I approve your idea for the flag"); **DECIDED** — 999 shuffles for D1-M4 and L2.4-M3
("as long as it does not take too much computations": timed 0.6 s per fit at K = 20); **to revisit** — the other
shuffle/resampling counts of the pipeline (Track A/B chance level, seed-pair percentiles, δ, temporal matching; list in
the D1 document §4.5); **preliminarily approved** — Dunnett's procedure. Open: K at which classes are read; pooled block
error vs each comparison's own error.]*
*[2026-11-05, owner, D1 continued: **DECIDED** — K procedure (candidate K = coarse K inside any arm's one-SE band;
majority class; required re-check of J1, J*, runner-up at the final K₁, K₂); **DECIDED** — Dunnett with each
comparison's own error, pooled block error not used ("I wouldn't assume equal noise"). Open: all 10 drawn hold-out groups
in stage 1 (the 2026-10-29 split draws 10 groups per matrix and uses 5), S after timing one fit.]*
*[2026-11-05, owner: **DECIDED — stage 2 uses hold-out groups 1–5 only** (option (i): coarse-K cells reuse only those
groups' stage-1 results; refined K fitted on 5 groups; the reserve groups 6–10 added at band K only under case D). The
use of all 10 groups in stage 1 itself awaits the owner's explicit confirmation. Owner's new question: are the groups
large enough (eligible entities, ~10% each)? Literature on held-out size answered in the session of 2026-11-05.]*

## Addendum 2026-11-05 (2) — §8.2 order and step 0 (timing of the β comparison)

- **§8.2 order (proposed to the owner, 2026-11-05):** one element per turn (what it is with a worked example; purpose
  and toy evidence; changes under ticket 107; options with practice and trade-offs; proposal; what the trial measures).
  Sequence: 0 β timing; 1a/1b principles; 2 off-diagonal coupling; 3 word-similarity regulariser; 4 concentration
  floor; 5 L1; 6 in-loop domain balance; 7 in-loop placement map and Optuna; 8–12 outer loop (mass-distribution check,
  Penalty_A/B, coherence and outer domain balance, aggregation, trial test design). Outer penalties score archived fits,
  so steps 8–12 can follow while stage 1 runs — provided Optuna (step 7) is not steered by them, every fit's U and Z are
  archived on RDS (≈ 50–70 GB; quota to check), and any outer penalty that vetoes a decision is fixed before that
  decision.
- **DECIDED (owner, 2026-11-05: "I agree with point A and the scope"): the β comparison (squared error vs generalised
  KL) runs as a stage 0, before the λ calibration and stage 1.** Scope: J2, A0, both approaches, in-loop terms and the
  word-similarity regulariser off, hold-out groups 1–5, S seeds, plus planted worlds generated under both noise types.
  Order: fit code with both losses → time one fit → stage 0 → β decided → steps 2–6 calibrated under the chosen loss →
  stage 1. Accepted limitation: interactions between an in-loop term and the loss are not tested in stage 0. What
  depends on β: L2.1 scale basis, the units of L2.2's shares, the L2.6 held-out score, D1-M3 / pull, every λ.
  K values: owner asked whether the K rule applies; answered 2026-11-05 (proposal below, pending).
*[2026-11-05, **DECIDED (owner: "I agree with your proposal")**: stage 0 uses the full coarse grid K = 3, 5, 8, 13, 20
for both losses and both approaches, with the D1 interpretation rule (candidate K = coarse K inside the one-SE band of either
loss; verdict = majority over candidates); each loss's best K reported as a finding; hold-out groups 1–5; ≈ 1,000 fits
at S = 10 plus planted worlds. Stage-0 fits under the chosen loss are reused as stage 1's J2 cells (groups 1–5) only if
steps 2–6 leave every in-loop term off. Owner then asked whether K = 32, 50 and higher can be fitted; answered the
same day (proposal pending).]*
*[2026-11-05, **DECIDED (owner: "I approve this logic")** — stage 2 extension beyond 50: steps of about ×1.25
(50 → 64 → 80 …) while the top value is best or inside the band; stop at the first value clearly worse; if the curve has
not turned at an unaffordable size, report it (fit time grows roughly with K). Proposed for stage 0 (pending): a
conditional K = 32 if either loss's band reaches 20 (≈ 200 fits at S = 10) and a required re-check of β at the final
K₁, K₂ (≈ 100 fits); owner asked whether the full extension should apply to stage 0 as well.]*
*[2026-11-05, **DECIDED (owner: "I approve your proposals")**: (1) no full K extension in stage 0 (its large-K curve is
fitted without in-loop terms and at J2 only, so it does not predict stage 2's; large K is the costliest part); instead a
**conditional K = 32** in stage 0 if either loss's band reaches 20 (≈ 200 fits at S = 10) and a **required re-check of β
at the final K₁, K₂** (≈ 100 fits; a contradiction goes to the owner with both results); a still-falling curve at 32 is
recorded as a finding for stage 2. (2) **Stage 1 uses all 10 hold-out groups** (≈ 6,000 fits at S = 10; S set after one
fit is timed). Staged plan updated (`plans/ticket107_layer2/test_architecture.py`).]*
*[2026-11-05, **DECIDED (owner: "I am so far against using planted world test for stage 0, given our target is to
compare the loss functions")**: stage 0 has no planted-world test; the earlier scope ("plus planted worlds generated
under both noise types") is superseded. Stage 0's evidence: agreement of the two solutions' memberships, held-out ties
(scale-free ranking measure, cross-scored), seed stability, text check. Consequence stated to the owner: if the two
solutions differ and the held-out evidence is mixed, no measure with a known truth remains; the decision then rests on
held-out prediction, stability and the text check. (Estimate given before the decision: ≈ 240 trial-size fits,
≈ 40–120 CPU-hours, 1–2 sessions to build the generator.)]*
*[2026-11-05, stage-0 pre-registration in progress (one measure at a time; owner: the planted-world decision may be
revisited if needed). Map: S0-M1 agreement of the two solutions; S0-M2 held-out ranking; S0-M3 cross-scoring; S0-M4
seed stability; S0-M5 text check. **S0-M1** (owner: "mostly agree"; δ "accepted as explained"): per K and hold-out
group, D_g = W̄_g (mean chance-adjusted Track score over within-loss seed pairs, both losses pooled) − C̄_g (mean over
cross-loss pairs); δ = 95th percentile, over 999 random splits of each loss's seeds into halves, of |W̄_half1 −
W̄_half2|; classes same (mean D within ±δ by two one-sided tests) / different (interval > 0 and mean D ≥ δ) /
inconclusive; same needs both tracks, different either track; per-facet report. Open: δ divided by √2 (half-samples
overstate the noise of the full-sample D by about √2) — to apply to D1-M1 and L2.4-M1 alike if adopted. **DECIDED
(owner): per-entity fit by tie-count band (1, 2, 3–5, 6+ ties, per relation) is kept as a stage-0 criterion** (as
decided 2026-10-31). The other descriptive distributions proposed (community sizes, membership concentration,
reconstructed vs observed tie counts) are not in the pre-registration (owner doubted their use without ground truth;
available as ad hoc diagnostics).]*
*[2026-11-05, **DECIDED (owner: "if √2 is necessary, then please implement it when pertinent")**: every noise margin δ
estimated from seed halves is **divided by √2** — L2.4-M1, the L2.5 approach comparison, D1-M1 (and the D1-M4 count
margin built the same way) and S0-M1. Reason: Δ or D is built from full-sample means over S seeds per arm/loss, while δ
compares two half-samples of S/2 seeds; with noise ∝ 1/√(seeds), Var(half₁ − half₂) = 4·Var(full mean) against
2·Var(full mean) for Δ under no effect, so the unadjusted δ is about √2 too large (approximation: seed pairs share
seeds). Effect: "same/redundant/equivalent" become harder to reach, borderline cases move to "different" or
"inconclusive". Splits: 999 random splits throughout. No fit is ever run with S/2 seeds; the halves only re-group
existing fits.]*
*[2026-11-05, **S0-M2 DECIDED (owner: "I accept option A"; AP: "I agree with your idea on reporting average
precision")**. Held-out ranking by **AUC** (probability that a hidden tie gets a higher reconstruction than a hidden
empty cell; scale-free, so comparable across losses; unaffected in expectation by the uniform sub-sampling of empty
cells), **stratified by the visible tie count of the cell's sparser entity** (bands 2, 3–5, 6+; empty cells banded the
same way). **Classified:** AUC of the pooled 3+ band, combined over the approach's matrices with hidden cells by their
relation weights renormalised to 1 (child×article, child×parent, the approach's affiliation matrix); Δ_g = AUC(KL) −
AUC(squared error), seed means; δ from seed halves ÷ √2; classes KL better / squared error better / equivalent /
inconclusive (95% interval over 5 groups; TOST); no multiplicity correction (one comparison); K by the decided majority
rule. **Reported:** the 2-tie band (periphery: one tie left in training); per-matrix AUCs; average precision (AP, the
mean of the precisions at each hidden tie down the ranking; valid between losses on the same cells, not across matrices
because it depends on the tie/empty ratio); a degree-only reference (product of the two entities' visible tie counts,
Liben-Nowell & Kleinberg 2007); Spearman correlation of true and reconstructed values among hidden ties. **Owner's
hypothesis, pre-registered:** KL fits rare, weakly connected entities harder, whose ties may reflect off-corpus
communities, so it may predict less relevant ties. Interpretations: KL better in both bands → concern not supported; KL better
in the 2-tie band only (3+ equivalent or squared error better) → hypothesis supported; equivalent in both → loss does not
matter for prediction; squared error better in a band → unexpected, inspect. Expectation stated: a KL gain is partly
expected (Poisson-type models usually predict sparse ties better; plain KL-NMF reproduces degrees), so it counts only
beyond the degree reference. Limit: tie count is a proxy for off-corpus belonging; coverage (OpenAlex counts) exists only
for journals, organisations, persons. The same band split applies to the per-entity fit.]*
*[2026-11-05, **S0-M3 DECIDED (owner: "I accept your ideas")** — cross-scoring, confirmatory: every fit scored on its
hidden cells under both held-out squared error (L2.6 form) and held-out generalised KL (Σ x·ln(x/x̂) − x + x̂; empty-cell
part scaled to the full empty count); per score Δ_g = score(squared-error fit) − score(KL fit), classes as S0-M2 (δ ÷ √2),
3+ band classified, 2-tie band reported; scores compared only within themselves. Interpretation: split (each wins its own) → no
weight, S0-M2 decides; one loss wins under both → dominance; equivalent on one, winner on the other → weak support;
dominance against S0-M2 → flagged to the owner. Reported: share of the held-out KL from the 1% worst-predicted ties.]*
*[2026-11-05, **S0-M4 DECIDED (owner: "I accept s0m4")** — seed stability per loss: W̄_loss,g = mean chance-adjusted
Track A / Track B over that loss's seed pairs; Δ_g = W̄_KL − W̄_squared error; classes per track (δ from seed halves ÷ √2,
TOST); a loss is "more stable" if one track says so and the other does not say the opposite, opposite verdicts →
inconclusive; gate: each loss must pass the stability gate used for K at a candidate K, else it cannot be preferred
there. Reported per facet and, for semantic facets, by tie-count band (2 / 3+). Proposed role (to be fixed in the
decision rule): gate, and tie-breaker when S0-M2 is equivalent or inconclusive; never overrides a clear S0-M2 verdict.]*
*[2026-11-05, **DECIDED (owner)**: no "held-out KL reduction relative to the degree baseline" in S0-M3 (proposed first
as "deviance explained"; withdrawn: "explained" is an in-sample notion, out of sample the ratio can be negative; the
degree check is already made by the degree-only AUC reference of S0-M2). S0-M3 compares raw held-out KL between fits on
the same cells.]*

## Addendum 2026-11-05 (3) — reference check (owner's request)

Rule agreed with the owner: definitions and derivable facts need no check; attributions, claims about what a paper
recommends, software defaults, numbers from papers and recent work are checked before they enter the record. All
references cited as established practice on 2026-11-05 (D1 document, addenda, stage-0 measures) were checked by web
search (bibliographic record plus abstract or full text where readable). **Confirmed:** Dunnett 1955; Hsu 1996; Bretz,
Hothorn & Westfall 2010; Hothorn, Bretz & Westfall 2008; Hartley's F-max 25.2 (k = 5, df = 4); North, Curtis & Sham 2002;
MOFA (Argelaguet et al. 2018: R² per view and factor); JIVE (Lock et al. 2013); MFA group contributions summing to 100%
per axis; Kohavi 1995 (ten-fold for model selection); Breiman & Spector 1992 (5-fold better than leave-one-out); Shao
1993 (n_v/n → 1); Arlot & Celisse 2010 (survey; general only); Owen & Perry 2009 (larger hold-out → under-fit, smaller →
over-fit); Li, Levina & Zhu 2020 (p = 0.9, stable for 0.85–1); Kim 2009 (repeated 10-fold CV); Bouckaert & Frank 2004
(replicability across partitions); Murphy 1988 (MSE skill score; reference usually climatology — our reference 0 is an
adaptation, as recorded); Liben-Nowell & Kleinberg 2007 (preferential attachment = product of degrees); Yang,
Lichtenwalter & Chawla 2015 (PR preferred over ROC under extreme imbalance); Saito & Rehmsmeier 2015; Davis & Goadrich
2006; Keilwagen, Grosse & Grau 2014 (weighted PR/ROC, R package PRROC); Gopalan, Hofman & Blei (HPF outperforms NMF and
probabilistic MF; stated in the arXiv version); Ball, Karrer & Newman 2011 (edge counts Poisson about Σ θ_iz θ_jz); Ho &
Van Dooren 2008 (stationary points of KL-NMF preserve row, column and total sums); Chang et al. 2009 (word intrusion:
five top words plus an intruder "selected at random from a pool of words with low probability in the current topic ...
but high probability in some other topic", verbatim from the paper); Newman et al. 2010 (topics rated on a 3-point
scale from their top-10 words; via Lau, Newman & Baldwin 2014); Röder, Both & Hinneburg 2015; Hoyle et al. 2021 (automated
coherence often declares winners where human judgements show no difference; combine with human evaluation); Lakens 2017
(TOST, crediting Schuirmann 1987). **Corrected:** (1) Acar, Kolda & Dunlavy 2011 removed from the realised-share
precedents (per-dataset fit report not confirmed); (2) unequal variances in the Dunnett-type procedure are supported by
Herberich, Sikorski & Hothorn 2010 (robust covariance), not by Hothorn et al. 2008 alone; (3) shuffle-count guidance
restated: 0.05·(n + 1) integer, 999 usual (Davidson & MacKinnon 2000); Manly's ~1,000 is second-hand (2nd ed. 1997, not
"2007"); (r + 1)/(n + 1) is slightly conservative and its bias was debated (Broman & Caffo 2003); (4) hold-out size
rationale now cites Kohavi 1995, Owen & Perry 2009 and Li, Levina & Zhu 2020. **Adaptations to state, not
established:** the four-category coherence rating (Newman et al. used 3 points); matching intruders by tie-count band
(Chang et al. matched only by prominence in another topic).
*[2026-11-05, **S0-M5 DECIDED (owner): the intruder test and the coherence rating are optional** — not part of the
stage-0 decision unless the owner chooses to run them; documented so they can be taken up later. Procedure, if run:
only when S0-M1 says "different", and only for community pairs that differ between the losses; one K per approach (the
candidate K with the best combined AUC averaged over both losses); per loss the medoid seed (by Track B) of hold-out
group 1; per community 2–3 tasks, each showing 5 items drawn at random from the community's core (membership ≥ 0.8, or
its top 10% if fewer) plus 1 intruder, separately for article titles and for child hyperedges in the authors' wording;
intruder = random among items low in this community (< 0.05) and in the core of another, randomly chosen community
(Chang et al. 2009), matched by tie-count band (our adaptation); blinded (losses, communities and item order shuffled,
key sealed); the owner picks the intruder and rates each community coherent / broad but meaningful / mixed / incoherent
with a one-line reason (Newman et al. 2010 used 3 points; 4 categories is our adaptation). Measures: share of intruders
found and share rated coherent, per loss; Fisher's exact test (with ~30 tasks per loss only differences of ~30
points are detectable). Not developed further: NPMI coherence on the non-trial corpus (needs child hyperedges for it);
blind LLM readers (needs the owner's permission for agents). Without S0-M5, stage 0 rests on S0-M1–M4 and the per-entity
fit.]*
*[2026-11-06, **stage-0 decision rule DECIDED (owner: "I accept the proposed evidence treatment approach or rule")**,
per approach, at the candidate K by majority; one loss for the whole pipeline (approaches agree → that loss; they differ
→ owner decides, failing that squared error). **Default: squared error (β = 2)** (every layer-2 decision was derived
under it; KL carries the burden of proof). Steps: (1) gate — a loss failing the stability gate (seed stability, S0-M4)
at the majority of candidate K is excluded; both fail → stage 0 cannot decide, to the owner; (2) membership agreement
(S0-M1) "same" → squared error; (3) if "different" or "inconclusive": held-out ranking (S0-M2, AUC of the 3+ band) KL
better → KL, squared error better → squared error; (4) if held-out ranking is equivalent or inconclusive: the more
stable loss (S0-M4); if also equivalent/inconclusive → squared error; (5) flags to the owner, never automatic
reversals: cross-scoring (S0-M3) dominance against the choice; the chosen loss's per-entity fit on the 3+ band worse
beyond δ; KL chosen while its advantage lies only in the 2-tie band (owner's hypothesis); cross-scoring dominance in
favour is reported as strengthening; (6) re-check at the final K₁, K₂ (decided). **DECIDED (owner): the per-entity fit
used in this comparison is loss-neutral — per-entity AUC** (within each entity's row, on visible cells, probability that
one of its ties is reconstructed above one of its empty cells), averaged within tie-count bands 2 / 3–5 / 6+, compared
between losses with the usual classes (δ ÷ √2). It describes what each loss explains in the training data, not
prediction. Owner's request: tables must name the measures, not only their codes.]*
*[2026-11-06, §8.2 step 1a in discussion. **Added to §8.2: item (l) "weak attribution and engagement"** — row-normalised
(weighted) memberships make near-floor rows read as confident assignments (e.g. factor cells [1e-7, 1e-7, 5e-6] → 0.02 /
0.02 / 0.96); ticket 100 solved dead columns and excluded fully unengaged entities, but weakly engaged entities were
never surveyed; affected: measures giving each entity a full vote (D1 journal-shaped communities, L2.4 team-shaped
communities, Track A). Raw normalised factor cells shrink with facet size (unit-norm columns: ≈ 1/√N, e.g. articles
0.022, child hyperedges 0.0032), so absolute size is not the signal; candidate signal: per-entity reconstructed share of
observed ties. **DECIDED (owner, agreeing with the assistant): postponed until the stage-0 fits give the distributions of
factor-matrix loadings and engagement**; deadline: decided before stage-1 results are read (it changes how D1 measures
read fits, not the fits).]*
*[2026-11-06, **§8.2 step 1a (a) DECIDED (owner: "agree")**: outer-loop scores are used only as **vetoes** (a fit, K or
arm crossing a pre-set threshold is excluded; otherwise no say) or **diagnostics** (reported), never as a ranking
criterion competing with held-out prediction; which role each outer score gets is decided per score in steps 8–12; a
veto must be decided before the decision it can veto. Terms clarified: inner loop (one fit), outer loop (scores of a
finished fit), hyperparameter search (Optuna or a grid, which uses outer-loop scores); K is chosen by the grid and band,
not by Optuna, whatever the number of tuned parameters (equal evidence per K needed); penalty weights and relation weights
cannot be learned inside a fit (the fit would set them to 0 / onto the easiest matrix); Optuna's use for λ is decided at
step 7. (b) in elaboration.]*
*[2026-11-06, **§8.2 step 1a (b) DECIDED (owner: "decision b makes sense, I agree")**: an in-loop term that copies an
outer score's property (a counterpart) is allowed only with an **independent check** of the property — same property,
different route, not computed from the quantity the term optimises (strong: external data or known truth, e.g. text not
used to build the matrices, OpenAlex attributes, planted worlds; medium: held-out cells, if they can show the property;
weak — the same quantity recomputed — not acceptable) — **pre-registered** before λ is calibrated (the check, what counts
as improvement beyond seed noise δ ÷ √2, side effects it must report, the λ values, the acceptable cost in held-out
prediction from step 1b). Without such a check the property stays outside the fit as a veto or diagnostic. Reason:
ticket 82 (the term's own measure improved 30–40× while membership imbalance worsened in 3/12 cells, through the scale
freedom of ticket 79) vs ticket 102 (concentration floor confirmed by the abstracts' text, which also revealed ticket
103's side effect). Consequences: the concentration floor needs a new check for child hyperedges (step 4); in-loop domain
balance stays at 0 or is dropped unless a check is found (step 6); the W regulariser and off-diagonal coupling are not
counterparts (judged by step 1b).]*
*[2026-11-06, **§8.2 step 1b part 1 DECIDED (owner: "I agree with principles proposed")** — how thresholds are set (veto
thresholds of outer scores, dead bands and cut-offs of in-loop terms, the engagement threshold of item (l)): (1) state
the requirement first as a research statement, then as a measure meaning the same at every K (e.g. collapse as an
effective number of communities 1/Σ s_k², the inverse Simpson index / Hill number of order 2 (Hill 1973, checked),
at least a fixed fraction of K — illustration only, collapse is decided in step 8); (2) check against a null at each K
(shuffled memberships or a degree-only model); (3) check against seed noise (a veto fires only beyond δ ÷ √2 or in the
majority of seeds); (4) measure on trial fits — stage-0 fits first (terms off), re-checked in each term's calibration;
(5) fix before use, never tune (CLAUDE.md §4.7), record the derivation. Consequence: steps 2–12 fix each threshold's
form; values wait for the stage-0 results. Toy lessons recorded: only the domain-balance tolerance (0.15, from seed
noise) was derived; collapse 0.60 is 1.2× the fair share at K = 2 but 12× at K = 20 and fired only at K = 2.]*
*[2026-11-06, **§8.2 step 1b part 2 DECIDED (owner: "I agree with the criteria")** — two kinds of in-loop term:
**predictive regulariser** (purpose: better placement of sparsely tied entities; held-out prediction should improve;
W regulariser, λ by held-out prediction, 1-SE larger λ, as decided 2026-10-29) and **goal term** (a research property
possibly at a cost in prediction; concentration floor, in-loop domain balance, probably the off-diagonal coupling —
step 2). A term **works** at a λ if, against the same fits at weight 0 (same groups and seeds, classes with δ ÷ √2):
**W1 active** (share of loss and gradient at convergence; for dead-band terms the share of entities/communities it
fires on); **W2 effective** (moves its target quantity beyond seed noise); **W3 valid** (goal terms: the independent
check of decision (b); predictive regularisers: the held-out improvement plus the decided guard checks); **W4
affordable** (convergence share and epochs, seed stability, side effects reported by the check, held-out prediction —
part 3). Kept only at a λ where it works; failing W1 at every λ → dropped as inert; W2 → dropped as ineffective; W3 →
dropped or property kept outside the fit; W4 limits the λ range. Measured in the calibration runs of steps 2–6 under
the stage-0 loss.]*
*[2026-11-06, **§8.2 step 1b part 3 DECIDED (owner: "I accept your part 3 proposal")** — prediction cost of goal terms
and the choice of λ: **C1** — a λ is allowed only if its held-out score (L2.6 score, under the stage-0 loss) is within
one standard error of the score at λ = 0 (SE = SD over hold-out groups of the seed means ÷ √groups; a convention as
glmnet's lambda.1se and our K band, not a formal test; reference-SE version kept for consistency, the paired version
would be stricter); **choice** — the largest allowed λ at which the term works (W1–W4, side effects not beyond seed
noise); **C2 exception** — if no λ > 0 is allowed but the property is a research requirement, the cost of the smallest
working λ goes to the owner, who may accept it as a bounded cost with size and reason recorded; otherwise the term is
not used and its property stays an outer veto or diagnostic. λ and K: calibrate at the stage-0 candidate K and check
whether one λ works across them; per-K or K-scaled λ otherwise (per term, steps 2–6). Search: per-term grids (4–6
values) or a small joint grid; a search algorithm (Optuna / Bayesian optimisation) only with ≥ 3 interacting continuous
λ, followed by full evaluation of the candidates near the boundary; decided at step 7 (Optuna constraint support to be
verified before relying on it).]*
*[2026-11-06, owner's question on C1 answered: λ = 0 is the control (ablation) reference — the same fit with the term
off; the stage-0 fits under the chosen loss already provide it at J2/A0, coarse K, groups 1–5. Standard one-SE rule
(CART, Breiman et al. 1984; ESL §7.10; glmnet lambda.1se) uses the best score as reference; C1 uses λ = 0 (our
adaptation, because a goal term's question is its cost against having no term; the W regulariser keeps the standard
best-score reference). Known weakness (checked): the SE is often poorly estimated and the rule tends to predict worse
than the minimum (Chen & Yang 2021, *Stats*); acceptable here because the aim is most of the property at no detectable
cost; paired SE as stricter fallback if the stage-0 SE proves unstable.]*
*[2026-11-06, §8.2 step 2 (off-diagonal coupling λ_z). **DECIDED (owner): interpretation R-A — a heterogeneous community is the
same community index across facets** ("heterogeneous community presumes reading a. This is why it is heterogeneous and
not social or semantic"). Owner: matrices differ in how much diagonal dominance matters — the semantic–article link most
(owner wrote "author*child"; there is no author×child matrix — to be clarified), matrices with affiliations or journals
less. **DECIDED (owner agrees): stage 0 adds a per-matrix diagnostic** — share of each core matrix's mass in
between-community cells, Σ_{i≠j} z² ÷ Σ z² (unchanged by the scale freedom of ticket 79), per K and loss. Choice among
O1 (λ_z = 0) and O3 (K-invariant redesign: penalise the off-diagonal share per relation, possibly weighted by matrix
importance) after stage 0. Toy evidence recorded in the reply: size distortion (FINDINGS §2), misleading collapse measurement
(Test 4), collinearity 0.26/0.70/0.87, push against shared semantics (§9), strength growing with K (K² − K cells).
Owner asked whether stage 0 with all λ = 0 is representative for the loss comparison — answered the same day.]*
*[2026-11-06, owner: the most important matrix for diagonal dominance is **child×article** (clarifying "author*child").
**DECIDED (owner): the word-similarity regulariser (λ_child) is included in stage 0** — each loss with its own
calibrated λ_child — **and the re-check at the final K₁, K₂ is run with the final terms on** (option (ii): the losing
loss refitted with each term's λ transferred by matching the term's share of the total loss at convergence; a
contradiction goes to the owner). λ_article does not enter stage 0 (it exists only for the article×article fallback
regulariser). Stage 0 runs both approaches (as decided). Detail of the stage-0 λ_child calibration (which K) proposed
the same day, pending.]*
*[2026-11-06, **DECIDED (owner: "Yes please record the updates stage 0")** — stage 0 in three passes: **pass 1, bare
comparison**: both losses, both approaches, coarse K = 3, 5, 8, 13, 20, all terms off (≈ 1,000 fits at S = 10) → each
loss's band and best K (K*), the per-matrix diagonal diagnostic, the bare comparison; **pass 2, λ_child per loss**: at
each loss's own K*, λ_child ∈ {0.03, 0.1, 0.3} (scale adjusted per loss; λ = 0 from pass 1), chosen by the decided W
rule (larger λ within one SE of the best held-out score; stability not worse than at λ = 0) (≈ 600 fits); **pass 3,
comparison at each loss's best**: each loss with its own λ*_child at the candidate K (coarse K inside either loss's band
from pass 1; neighbouring coarse K added if pass 3's band reaches the edge) (≈ 600 fits) → **the stage-0 verdict**, read
by the decided rule; pass 1 reported beside it (a disagreement shows the W × loss interaction, and bears on the owner's
periphery hypothesis). Total ≈ 2,200 fits plus the conditional K = 32. The final per-K calibration of λ_child (rule of
2026-10-29) follows stage 0 under the chosen loss.]*
*[2026-11-06, **§8.2 step 3 (word-similarity regulariser) — proposals 1–5 DECIDED (owner: "I agree with your proposals
with 1 reservation")**: (1) order after stage 0: if step 4 keeps the concentration floor, it is recalibrated first, then
λ_child per K with the floor on (checking that the floor's own measure does not shift); the stage-0 λ_child serves only
the loss comparison; (2) target quantity (W2): held-out AUC of hidden ties in the 2-tie band, plus the membership
distance between W-tied pairs (shows only that the term acts); (3) the guard "text check on W-tied hyperedges" becomes
optional (blind reading of W-tied pairs with different vs same main community); decisive: held-out gain plus the
stability guard; (4) side effect on hyperedges without a tie in W (≈ 30% at τ = 0.4) measured in stage-0 pass 2
(their membership change and held-out AUC vs λ = 0; a W4 check); (5) membership stability over epochs logged in the
stage-0 fits (every ~50 epochs) to re-examine the 300-epoch warm-up. Owner's reservation: should the concentration
floor also enter stage 0? — answered the same day.]*
*[2026-11-06, **DECIDED (owner: "I agree with your proposal C and b as potential addition")**: the concentration floor
does not enter stage 0 now; **(c)** its target is measured as a diagnostic on the stage-0 fits (floor off, both losses):
share of structurally shared child hyperedges placed above 0.9 in one community; **(b)** possible addition, decided in
step 4: if the floor is kept and (c) is expected to differ substantially between losses, a floor pass is added to stage 0
(floor calibrated per loss at K*, then λ_child with the floor on; ≈ +600 fits; needs the re-specified floor and its
independent check). Consequence: step 4 is decided before stage 0 starts. Otherwise the final re-check with terms on
covers the floor × loss interaction.]*
*[2026-11-06, **§8.2 step 4 (concentration floor) — partial decisions.** **DECIDED (owner: "I agree with the timing you
proposed")**: the choice between no floor (shared-term concentration kept as an outer diagnostic) and a re-specified
floor is made after stage-0 pass 1, from the diagnostic decided in (c); if a floor is kept and the losses differ
substantially on that diagnostic, a floor pass is inserted between passes 1 and 2 (floor calibrated per loss at K*, then
λ_child with the floor on). Pass 1 stays free of terms so that the loss comparison is not confounded. **DECIDED
(owner)**: OpenAlex subfields are not used as the independent check or as ground truth (the owner's earlier manual check
found false positives); they may be used as a comparison (how far the community structure reflects the subfield
structure). Text matching of child hyperedges against their source sentences would re-read child×article and is not
independent. Toy fact checked in code (chunk13v10.py `_conc_freeze`): s_i is the entropy of the tie-weighted sum of the
articles' memberships, so a hyperedge used by a single mixed article inherits that article's spread in full and is
pushed to spread. Open, under discussion: the owner's proposal that hyperedges in articles with more mixed membership
should on average have more mixed membership (a population-level relation, not a per-entity floor); the split of s_i
into within-article and between-article parts; the diversity measure; replacing the 0.9 cut-off by threshold-free
measures (owner: the cut-off lacks ground truth and tuning it is questionable).]*
*[2026-11-07, **§8.2 step 4 (concentration floor) — re-specified form DECIDED (owner: "1. yes 2. yes 3. yes 4. yes"
to the four proposals).** Purpose restated by the owner: niche hyperedges assigned correctly (concentrated, not too
broad) **and** general hyperedges (used in articles with broad membership) not attributed too strongly to one community;
their relation to diverse articles and possibly to diverse similar hyperedges respected. Terms: a hyperedge's spread =
entropy of its membership in bits (effective number of communities = 2^bits); the articles' mix = tie-weighted average of
its articles' weighted memberships, frozen at the warm-up epoch; its spread splits exactly into within-article spread
(mean of the articles' own spreads) + between-article spread (the rest, generalised Jensen–Shannon divergence); γ = the
fraction of that spread a hyperedge must keep at least (plain number); shortfall = max(0, minimum − own spread); penalty
λ · mean shortfall². Decided: **(1) minimum = γ × (between-article spread + ω × within-article spread)**, measured in
bits without division by log₂K (so λ means the same at every K; in the toy both sides were divided by log₂K, so the
minimum did not depend on K but the penalty strength fell as 1/(log₂K)²); applies to hyperedges with ≥ 2 articles, and
to single-article hyperedges with W ties when β = 1; one-sided and soft as in the toy; facet: child hyperedges, direct
child×article path (no propagation through parents); **ω arms 0 and 1**, pre-registered, decided by the held-out check;
pass-1 mosaic-vs-blend diagnostic reported beside it, not deciding. **(2) Primary check, held-out:** Jensen–Shannon
distance between each hyperedge's membership and the mix of the memberships of its articles whose ties were hidden,
per degree band (2 / 3–5 / 6+) and by W stratum (no W tie / W tie), against λ = 0, beyond the noise margin δ (medium
independence: same fit's article memberships). Diagnostics: shortfall among hyperedges with high between-article
spread (false negatives) and the share of hyperedges with low between-article spread whose spread rises beyond their
own seed variation, against the same count between two halves of the λ = 0 seeds (false positives; no community
matching needed). Threshold-free primary measures; 0.5/0.7/0.9 largest-share cut-offs reported as sensitivity only.
**(3)** grid λ × γ ∈ {0.5, 0.8, 1.0} (toy tried only 0.5/0.8; 0.1/0.8 chosen there largely by the floor's own target),
judged by the cost rule (largest λ with held-out score within one SE of λ = 0) and the checks; warm-up (freeze) epoch
set from the stage-0 membership-stability logs, not tuned against the checks (toy: 100 worse, 300 ≈ 600). **(4) W
included through the articles of W-similar hyperedges** (own articles weight 1, neighbours' articles weight similarity
× β), not through their memberships (no feedback, articles frozen); **β arms 0 and 1**; hyperedges without W ties stay
the clean reference. Floor pass cost: ω (2) × β (2) × λ (3) × γ (3) at one K* per loss — to count and time once the fit
code exists. Also decided earlier the same step: timing (decision after stage-0 pass 1) and OpenAlex role (comparison
only). Owner's point (f): population-level expectations (mixed article → mixed hyperedges; mosaic vs blend) are
measured, not enforced; the article-coherence and mosaic-vs-blend measure runs as a stage-0 pass-1 diagnostic, repeated
on pass 3 and the final fits (proposed; owner agreed it is a good idea, stage proposed 2026-11-06).]*
*[2026-11-07, **step 4 tie-break DECIDED (owner: "I agree with the tie breakdown rule")**: ω has two pre-registered
arms because each is a testable measurement of a mixed article (ω = 0 mosaic: pure hyperedges from different communities;
ω = 1 blend: shared hyperedges), intermediate values would amount to tuning against a check of modest resolution, and
each value adds a full λ × γ × β grid. If both arms pass and differ by less than δ, **ω = 1** (serves the owner's goal
that general hyperedges are not over-concentrated); a third arm ω = 0.5 is added only if that goal and the
false-positive check disagree. Per-article ω (blend articles contribute within-article spread, mosaic articles do not)
is recorded as an option, considered only if the stage-0 pass-1 diagnostic shows a clear split. The model can make a
hyperedge more concentrated than its articles: freely within the margin γ leaves, and below the minimum at the price of
the soft penalty when data, W or parents gain more; with β = 1, concentrated articles of W-similar hyperedges also lower
the minimum itself.]*
*[2026-11-07, **§8.2 step 5 (L1 sparsity) — S1 DECIDED (owner: "I agree with proposal S1. We indeed need to establish
whether the intervention is needed")**: λ_l1 = 0 and the toy form (sum of U_norm entries, which concentrates columns,
not rows; FINDINGS §6) is removed permanently. Whether a row-level intervention is needed is established on stage-0
pass 1 (excess-spread diagnostic; definition under discussion). Redesign candidate S3 (a one-sided ceiling on spread
that the entity's own ties do not support, mirroring the floor) to be tested in stage 0 if the diagnostic shows a
problem; S2 (plain row sparsity, a target independent of the data that fights the floor) proposed for rejection;
interactions with other mechanisms under discussion.]*
*[2026-11-07, **step 5 DECIDED (owner: "I agree with all 4 points")**: (1) terms "relation mix" and "excess spread" as
defined in GLOSSARY.md ("neighbours" not used); articles judged against their most spread relation mix (conservative:
over-spread only if no relation supports the spread; no weights between relations needed), per-relation spreads
reported; (2) S3 (one-sided ceiling, λ_up × mean excess², ρ ≥ 1, relation mix frozen at the warm-up epoch, β arms as
the floor) is tested in the stage-0 slot between passes 1 and 2 only if pass 1 shows excess spread beyond seed noise;
calibrated together with the floor (with γ ≤ 1 ≤ ρ and ω ≤ 1 the floor's minimum never exceeds the ceiling, so every
hyperedge has an allowed band); (3) excess-spread diagnostic at λ_z = 0 in pass 1 (an off-diagonal penalty pushes
cross-community ties into mixed memberships), re-measured if step 2 chooses λ_z > 0; rows below the weak-attribution
cut-off (item (l), once decided) excluded; (4) S2 (plain row sparsity) rejected. Gate for S3 proposed the same day.]*
*[2026-11-07, **step 5 — gates for S3 DECIDED (owner: "I agree with the plan")**. **Gate 1 (after pass 1; per loss,
facet, degree band; child hyperedges and articles first): test S3 only if both** (1) prevalence beyond noise: the share
of entities whose excess spread (ρ = 1) exceeds their own seed-to-seed variation is above the same count between two
halves of the λ = 0 seeds by more than its SE; and (2) harm to prediction: per-entity held-out AUC of entities with
excess is below that of entities without excess, matched on facet and degree band, by more than δ. (1) without (2):
reported, no S3. S3 is tested only for the loss(es) where the gate passed. **Gate 2 (stage-0 slot, grid λ_up × ρ, with
the floor if kept): keep S3 only if a setting passes** the cost rule (largest λ_up with held-out score within one SE of
λ_up = 0), the hidden-tie match (better than λ_up = 0 by more than δ), and the false-positive check (among entities
without excess at λ_up = 0, the share whose spread falls beyond their own seed variation is not above the seed-halves
reference). Otherwise S3 is dropped and excess spread stays a diagnostic. Limits: gate 1 misses smearing invisible in
held-out ties (left to the outer checks); its matched comparison is observational, gate 2 is the causal test.]*
*[2026-11-07, **§8.2 step 6 (domain balance) — terms first (owner: "we need to agree about the definitions and measures
first")**. Owner's concerns: raw factor values are never exactly 0 (clamp 1e-7), so near-floor rows still give
plausible-looking memberships summing to 1; mean membership may reflect how memberships are distributed rather than
presence. Clarified and **agreed (owner: "I agree with these points")**: (1) columns are L2-normalised, so under even
spread each value is 1/√n (not 1/n; 1/n holds under L1, where the column mean is constant and uninformative); the
column mean reflects concentration, not presence; size-adjusted larger values in one domain mean a community concentrated
on fewer entities there — a description, not imbalance; (2) the core matrix (Z_scaled) is not sensitive to facet size as
such (Frobenius-normalised inputs × L2 columns: a full even block gives core cell 1 for any n_f, n_g), but to block
density (about √d), the spread of tie weight, and the relation normalisation; (3) column weights, cut-off, detaching and
unengaged entities documented in GLOSSARY.md; the cut-off removes a community only from one facet's membership measurement,
not from the fit or K; (4) every membership- or mass-based quantity is computed identically for both losses; squared
sizes lean towards squared error, summed sizes towards generalised KL (Ho & Van Dooren 2008) — both measurements reported for
both losses as a sensitivity check; (5) "community k explains x% of the reconstructed data" was a misuse of the
explained-variance analogy (data vs reconstruction; squared parts do not add up; no reference model). Correct form:
share of the **reconstructed tie weight**, which splits exactly into community-pair parts. Views of domain balance:
(A) membership means (postponed until item (l)), (B) column shape (description), (C) reconstructed tie weight per
relation (proposed main view; variants presented the same day). Whether membership should be weighted by squared or
summed size goes to item (l).]*
*[2026-11-07, **step 6, view (C) — partial decisions.** Building block: part(k,l) of a relation's reconstructed tie
weight (GLOSSARY.md). **DECIDED (owner: "I agree with equal weight per relation and relative presence as you proposed")**:
relations combined with equal weight within a group (each relation also shown on its own); K-invariant form = relative
presence = share × K (1 = average-sized community, 0 = absent). **DECIDED (owner: "agree with measures for stage 0")**:
references in stage-0 pass 1 = seed noise (seed halves), relation fit (per-relation held-out score), distribution of
presence across the communities of the same fit (descriptive); rewired-data and planted references decided after the fit
is timed. The row-shuffle null does not apply to this view (row shuffles keep column sums, so every part is unchanged).
Open: the split of between-community parts (owner questions 50/50), the domain groups (owner: social vs semantic with
child×article semantic, no separate anchor group; child×parent auxiliary), and reporting the step-2 diagonal diagnostic
in tie-weight units.]*
*[2026-11-07, **step 6, view (C) — more decisions.** **DECIDED (owner: "I agree with your proposal")**: the step-2
diagonal diagnostic is reported mainly in tie-weight units, Σ_{k≠l} part(k,l) ÷ total per relation (includes community
size through column sums; same units as domain presence; per community: within part ÷ half credit), with the squared
core-cell form Σ_{i≠j} z² ÷ Σ z² beside it (example: 12.6% vs 2.7% for the same fit); if step 2 later chooses O3, the
tie-weight share is a candidate penalised quantity (differentiable). **Accepted (owner: "If you are confident then we
can accept your point 1 proposal"; assessment given)**: per relation, two exact **side measurements** (community k's share
of the tie weight on facet f's side, Σ_l part(k,l) ÷ total, and on facet g's side, Σ_l part(l,k) ÷ total; each sums to
100% over k) and **half credit = their mean**. The 50/50 is a documented convention — equal say for the relation's two
facets, also the symmetric (Shapley-type) attribution of a part that needs both communities — not an absence of
convention; no proportional split (needs a chosen basis, counts size twice). Caveats: all community-level parts inherit
the factorisation's non-uniqueness (rotation, CLAUDE.md §1); a large gap between the two side measurements is reported as
informative. **Owner rule (2026-11-07):** reporting items that are important and free or cheap (no extra fits) are
auto-accepted and announced with their interpretation. Toy check (chunk13v10.py `FACET_DOMAIN`,
`evaluate_domain_balance`): the toy's domain balance classified facets (articles social), never relations; child×article
entered only indirectly, through the column weights that shape both articles' and hyperedges' memberships. Open: semantic
group summary (child×article alone vs with child×parent at equal weight).]*
*[2026-11-07, **step 6 — semantic group DECIDED (owner: "at least on stage 0 … we better have both child*article and
child*parent")**: in stage 0 the semantic summary is the equal-weight mean of child×article and child×parent relative
presence. Expected bias, checked on the toy (93 archived v9.4 models with both relations,
`plans/ticket107_layer2/ca_cp_toy_check.py`, half-credit relative presence): the two relations agree only moderately
(Spearman across communities, K > 2: median 0.50, IQR 0.12–0.80); |difference| median 0.19, 90th percentile 0.61;
no community was nearly absent (< 0.25) from child×article, 14 of 323 were nearly absent from child×parent and 10 of
those read ≥ 0.5 in the mean. Direction: the mean pulls towards presence, so it under-detects absence from one semantic
relation (a community absent from one relation reads at least half its presence in the other); child×parent shares
vary more across communities (SD 0.28 vs 0.22). Toy limits: 25 articles, atoms and cousins present, parents mostly in
one article. **Reported (auto-accepted, owner rule 2026-11-07):** per-relation presence (already decided), the minimum
over the semantic relations beside the mean (a community counts as semantically present in both only if the minimum is
clear of seed noise), and the across-community rank correlation between child×article and child×parent presence per
fit (high = the mean is safe; low = read the relations separately).]*

### §8.2 step 6 — domain balance: full proposal (consolidated 2026-11-07)

Status marks: **[D]** decided by the owner (dated notes above), **[A]** auto-accepted reporting (owner rule
2026-11-07), **[P]** proposal awaiting the owner.

1. **Terms [D].** Domain balance is spoken of in view (C): community presence in reconstructed tie weight per relation
   (GLOSSARY.md). Views (A) membership means — postponed until item (l); (B) column shape — description only. Not "explains
   x%"; "carries x% of the reconstructed tie weight of relation r".
2. **Research property [P, from R-A].** Not equal amounts but presence: a heterogeneous community exists in both the
   social and the semantic data. The property at risk is a **mono-domain community** (present in the relation matrices of one domain,
   nearly absent from the other). No 50/50 target (owner's asymmetry view).
3. **Measures [D].** Per relation: parts part(k,l); two side measurements (each sums to 100%); half credit = their mean (main);
   within-only share beside it. Relative presence = share × K. Domain of each relation matrix: **social** (approach 1: author×article,
   author×affiliation, article×journal; approach 2: article×article, article×affiliation, article×journal) and
   **semantic** (child×article, child×parent), relation matrices equally weighted within a domain; in stage 0 both semantic
   relations in the summary. Both losses read identically.
4. **Reported [A].** Each relation separately; the gap between the two side measurements per community (how a community
   connects, not an error); the minimum over the semantic relations beside the mean; the rank correlation between
   child×article and child×parent presence per fit; the squared-size measurement beside the summed one for both losses; the
   step-2 off-diagonal diagnostic in tie-weight units with the squared core-cell form [D].
5. **References in stage-0 pass 1 [D].** Seed noise (seed halves), relation fit (per-relation held-out score),
   distribution across the fit's communities; rewired data or a planted check decided after the fit is timed. Row
   shuffles do not apply (column sums unchanged).
6. **Mono-domain rule [P].** A community is mono-domain in a fit if its relative presence in one domain (mean over that domain's relation matrices) is **below 0.1**
   (a tenth of an average-sized community; K-invariant) **and** its relative presence in the other domain is at least
   0.5, in the majority of seeds, and the low value is not in a relation whose held-out score is at chance. The value 0.1
   is stated before any data and not tuned; it can be checked against the presence distribution of stage-0 pass 1
   (owner's attention: the value).
7. **In-loop term [P]: B1 — weight 0, toy form (50/50 with ±0.15 dead band) removed.** Reasons: the toy measure was
   flat against the truth; no independent check of the property exists on real data (a planted world tests the measure,
   not the term), so under decision 1a(b) a counterpart is not allowed; the 50/50 target conflicts with the owner's
   asymmetry view.
8. **Response to a finding [P].** If pass 1 finds mono-domain communities beyond seed noise, the response goes to the
   outer loop (step 10: veto or report). An in-loop presence minimum (B2) only by the owner's explicit exception (C2),
   with its cost recorded. B3 (toy form recalibrated) rejected.
*[2026-11-07, **step 6 point 7 DECIDED for stage 0 (owner: "for stage 0 I agree. then we will need to see whether the
domain balance intervention is needed")**: no in-loop domain-balance term in stage 0 (B1); whether an intervention is
needed is decided from the stage-0 results. **Terms corrected (owner)**: no "groups" were defined — the consolidated
text now speaks of the **domain of a relation matrix** (social or semantic; decided 2026-11-07, child×article semantic)
alongside facets and their domains (GLOSSARY.md). Points 6 and 8 still open; the reason for outer handling restated the
same day.]*
*[2026-11-07, **step 6 point 8 — why outer handling (owner: "great explanation, probably may be worth documenting")**:
(1) no independent check exists that an in-loop presence term does the right thing (decision 1a(b)): no external record
says which communities should span both domains, and a planted world tests the measure, not the term; without a check
a term can lower its own score without changing the substance (toy: the core-matrix version improved 30–40× in its own
terms while real imbalance worsened in 3 of 12 cells); (2) a term could fabricate heterogeneity — a genuinely
mono-domain cluster (e.g. a semantic theme with no distinct group of people) would get forced social presence and the
finding would be hidden; the outer loop reports it and lets the owner judge defect vs result; (3) costs: an in-loop term
changes every fit (toy: 1 of 20 settings effective, weight 5 broke convergence), an outer veto or report changes no fit
and is reversible; (4) an in-loop presence minimum (B2) remains possible by the owner's explicit exception, cost
recorded.]*
*[2026-11-07, **§8.2 step 7 — Q2 DECIDED (owner: "I agree with Q2 proposal")**: no Optuna by default; every λ by its
pre-registered grid rule in the decided order (cost rule for goal terms, one-SE rule for the regulariser), K by the grid
and band. **Interaction test** after the floor slot: re-run each active term's best grid value with the other terms at
their neighbouring grid values; if any term's best value moves by more than one grid step, a single-objective search
runs (objective: held-out score; constraint: the cost rule; Optuna constraint support — documented for NSGAIISampler,
stated for TPESampler/GPSampler, `constraints_func` to be replaced in v5 — verified before use), followed by full
evaluation (all groups and seeds) of the candidates near the boundary. Reported (auto-accepted): the interaction-test
outcome per pair of terms, read as whether sequential calibration was safe. Still open in step 7: the placement map as
a whole; retiring the knee and Pareto-front selection for the trial.]*
*[2026-11-07, **step 6 — combined measurement DECIDED (owner: "I agree")**: a community is heterogeneous in the owner's sense
if it has both **presence** in each domain (reconstructed tie weight, view (C)) and **sufficient members** in each domain
(entities of that domain's facets with weighted membership in k ≥ q; at least m of them). The two can disagree (diffuse
case: high presence, no member above q; narrow case: few strongly committed members, low presence). The membership
cut-offs q, m are decided under item (l). Reported in stage 0 (auto-accepted): per community and facet, the effective
number of members (2^spread of the entities' weighted memberships in k rescaled to sum to 1; no cut-off) and the number
of entities whose largest membership is k, with q = 0.5 as a sensitivity measurement only. **Step 7 — DECIDED (owner: "yes,
I agree (no pareto or knee in stage 0)")**: the placement map as presented (outer rows filled in steps 8–12); the
Pareto front and the knee (`select_models.py`) are not used in stage 0 and the trial; models are chosen by held-out
score, the one-SE band, seed stability as gate and outer vetoes. Mono-domain rule still open (owner asked for the
definition of presence).]*
*[2026-11-07, **step 6 — presence definition and mono-domain rule DECIDED (owner: "Great explanation and I agree with
0.1 and 0.5 values")**.
**Presence, mathematically.** For relation matrix r between facets f (rows) and g (columns): reconstruction
X̂_r = U_f Z_r U_gᵀ (same product from raw or normalised matrices); total reconstructed tie weight T_r = Σ cells of X̂_r;
part(k,l) = Z_r[k,l] × a_k × b_l with a_k, b_l the column sums of U_f[:,k], U_g[:,l] (parts add up exactly to T_r);
half-credit share h_k(r) = [part(k,k) + ½ Σ_{l≠k}(part(k,l) + part(l,k))] ÷ T_r (= mean of the two side measurements;
sums to 1 over k; the relation's overall scaling cancels); relative presence p_k(r) = K × h_k(r) (1 = average share 1/K,
0 = absent, 2 = twice the average); presence of k in domain D: P_k(D) = mean of p_k(r) over D's relation matrices
(equal weight). **Substantively:** the model builds its reconstruction of each relational matrix as a sum of community-pair
blocks; presence is how much of that modelled version is built with community k (its within block plus half of every
block shared with another community), compared with an average community. Correct interpretation: "community 3 accounts for
0.4% of the modelled author–article ties, a twenty-fifth of an average community's share". Not a share of the data (the
residual belongs to no community; the fit to each relational matrix is reported beside it), not member composition (the membership
half of the combined measurement), not explained variance.
**Mono-domain rule.** Community k is **mono-domain** in a fit if P_k(D₁) < **0.1** and P_k(D₂) ≥ **0.5** for the two
domains D₁, D₂, in the majority of seeds, and the low value does not come from relation matrices the model fits only at
chance level (held-out score). **How to read the values:** 0.1 = the community carries less than a tenth of an average
community's share of that domain's modelled ties (e.g. at K = 10 an average community carries 10% of a relation's
reconstructed tie weight, so 0.1 means below 1%) — "nearly absent"; 0.5 = it carries at least half an average
community's share of the other domain — "clearly present", which keeps small communities that are weak everywhere from
being counted as mono-domain (they are a low-mass question, step 8). Both values are stated before any data, K-invariant
(relative to 1/K) and not tuned; the full presence distribution is reported in stage 0 so the sensitivity of the count to
them is visible. **Worked example** (K = 3, invented): social presence of community 3 = mean(0.012, 0.03, 0.15) =
0.064 (author×article, author×affiliation, article×journal), semantic presence = mean(0.90, 0.60) = 0.75 (child×article,
child×parent) → mono-domain, semantic only; communities 1 (social 2.06, semantic 1.35) and 2 (0.88, 0.90) present in
both. The membership half then asks whether community 3 has social entities with membership ≥ q (no → confirms; yes →
narrow case: committed members, few ties).]*
*[2026-11-07, **§8.2 step 8 (mass-distribution check) — partial.** **DECIDED (owner: "I agree with ghosts as a veto
criterion")**: ghost communities act as a veto on candidate K in stage 1 (a K is excluded if most seeds contain at
least one ghost); in stage 0 ghosts are only reported. Open: the ghost definition (owner: is 0.1 of an average share too
large? look at practice). Literature checked the same day: sparse finite mixtures count **non-empty components**
(components with at least one assigned observation; Malsiner-Walli, Frühwirth-Schnatter & Grün 2016, Statistics and
Computing 26:303–324, via abstract and follow-ups); ARD-NMF (Tan & Févotte 2013) prunes components whose relevance
falls to the prior's lower bound and counts components with (λ_k − B)/B ≥ τ (formula seen in a secondary source; the
nmfkc R package uses 1e-3 as its own default); junk-topic ranking (AlSumait et al. 2009, ECML PKDD) judges a topic's
shape against junk distributions, not its mass. No source uses a share of the average. Entity level: owner proposes
distinguishing quality (cell-wise distance) and quantity (which cells, precision/recall) of reproduced ties; whether one
measure suffices; whether measures differ by loss — answered the same day.]*
*[2026-11-07, **step 8 — ghost definition DECIDED (owner: "I agree with your proposal on defining ghost community and
reporting the presence and presence distribution. We may need to revisit the threshold once we have the data")**: a
**ghost** is a community with no member in any facet — no well-placed entity (entity criterion, item (l)) has k as its
largest membership — in most seeds (following the "non-empty components" practice of sparse finite mixtures). No
presence threshold enters the definition; presence and its distribution are reported beside it; to be revisited once
stage-0 data exist.]*
*[2026-11-07, **step 8 — entity level DECIDED.** (1) **Names (owner: "approve your proposal for renaming")**: for entity
i over the training cells of the relation matrices touching it (tied cell: observed X[i,j] > 0; held-out cells
excluded): **reproduced share** = Σ_j min(X̂, X) ÷ Σ_j X and **on-target share** = Σ_j min(X̂, X) ÷ Σ_j X̂ — weighted
analogues of recall and precision (per cell, min(X̂, X) plays the true positive, X − min the false negative, X̂ − min the
false positive); also coverage Σ X̂ ÷ Σ X and accuracy (entity error per unit of observed weight, under both losses'
metrics). (2) **Rule (owner: "I approve Reproduced share as the rule …")**: entity i is **placed** if its reproduced
share exceeds its reproduced share under the degree-only reference by more than its own seed-to-seed variation;
otherwise poorly placed (excluded from membership-based measures, listed in interpretation). Reported: on-target share,
coverage, accuracy (both metrics, both losses), per-entity held-out AUC; a global cut-off only as a sensitivity measurement.
Reasons: reproduced share is neutral between the losses (coverage is satisfied by generalised KL by construction),
available for every entity (AUC needs hidden ties), and keeps smeared entities in so steps 4–5 can measure them. Column
cut-off: one-tie rule preferred by the owner over a fixed p_k; its reference tie weight under discussion.]*
*[2026-11-07, **step 8 — empty-column rule (owner: "I'd report both one-tie based and 5th, 1st percentiles. also
optionally 0.5% or 0.1% percentile")**: community k is **empty in relation r** if its tie weight there (half credit ×
T_r) is below a reference tie weight of r; empty in facet f if that holds in every relation touching f (its column
weight in f is then 0). References reported side by side: the median observed tie weight of r (one-tie rule) and the
5th, 1st, 0.5th and 0.1th percentiles (owner); the median − k·SD form was not used (tie weights are far from normal and
the result can be negative). In binary relations all references equal 1 and coincide. Which reference becomes the rule
is chosen from the stage-0 data; the stage-0 default proposed the same day. The toy's 1e-3 × largest-weight cut-off is
replaced.]*
*[2026-11-07, **step 8 — collapse DECIDED (owner: "yes, on this stage we want to diagnose if we at all want to have a
mechanism for collapse")**: in stage 0 collapse is a diagnostic only — per relation the effective number of communities
N_eff = 1 / Σ_k h_k(r)² (Hill order 2), reported as N_eff ÷ K (near 1: modelled ties shared evenly; near 1/K: one
community dominates); the toy's outer penalty (largest share > 0.60) is not used; whether any collapse mechanism is
needed is decided from the stage-0 results.]*
*[2026-11-07, **step 8 — empty-column default DECIDED (owner: "I agree with keeping 0.1th percentile as the main measure
and looking into higher percentiles if needed")**: stage-0 default = 0.1th percentile of the relation's observed tie
weights; reported per fit (auto-accepted): the columns each of the five references would zero and how many placed
entities would change their largest membership under each (same columns → choice irrelevant; more columns, no entity
changes → stricter reference safe; entities change → those columns carry members and stay). Higher percentiles are
considered from that report. Step 8 complete.]*
*[2026-11-07, **§8.2 step 9 (Penalty_A / Penalty_B).** **DECIDED (owner: "I agree with your point on retiring penalty
B")**: shared-term concentration (Penalty_B) is retired as a separate score; its question is answered by the step-4
diagnostics (between-article spread, shortfall, false-positive check, hidden-tie match) on stage-0 pass 1; the 0.60/0.85
monopoly thresholds go; the same diagnostics are reported for parents through child×parent (auto-accepted). **DECIDED
(owner: "for penalty A reformulation I also agree")**: item attribution (Penalty_A) becomes **tie alignment** per
relation r: Σ_{i,j} X[i,j] Σ_k m_i(k) m_j(k) ÷ Σ X over observed training ties, placed entities only (m = weighted
membership; Σ_k m_i(k) m_j(k) = probability that the two ends fall in the same community); per community the k-term;
reference: row shuffle of one facet's memberships within degree bands, reported as (observed − shuffled mean) ÷
(1 − shuffled mean); computed for child×article (main), child×parent (covers parents, ticket 66) and every social
relation (auto-accepted); compared with the reconstruction-side within share (same R-A question, modelled vs observed
ties). Owner's caveat: a hyperedge's membership is also shaped by W and by its other articles with different
memberships — how to account for it, and the role (diagnostic in stage 0; K veto in stage 1 proposed; owner asks why not
an in-loop term in stages 1–2) answered the same day.]*
*[2026-11-08, **step 9 DECIDED (owner: "1. approve 2. approve")**: tie alignment's shuffle reference is drawn within
degree band × W stratum (with/without W ties); reported (auto-accepted) per hyperedge degree band (2 / 3–5 / 6+) and W
stratum, and with two weightings — per tie and per hyperedge (each hyperedge's ties averaged first) — so that low
alignment confined to high-degree, legitimately shared hyperedges is not read as failure. **Role:** diagnostic in stage
0; **veto on candidate K in stage 1**: K excluded if child×article alignment is not above the stratified shuffle
reference beyond seed noise in most seeds. No in-loop alignment term: the data term already rewards it; raw alignment
is gamed by collapse; it would fight the floor on shared hyperedges; its placed-entity selection is not differentiable.
Any in-loop response goes through step 2's O3 (low stage-0 alignment counts as evidence for O3). Step 9 complete.]*

*[2026-11-08, **step 10 (a) DECIDED (owner: "I agree with retiring coherence")**: the toy coherence penalty (anchor Z-diagonal ratio; never fired, input dependent on the SVD initialisation, weight 0) is retired. Its question is covered by the per-community within share in child×article (step 6, tie-weight units) and per-community tie alignment (step 9), both community-level diagnostics with no veto; the fit-level failure is covered by step 9's K veto. **Step 10 (b) DECIDED (owner: "inspecting if we get any mono domain communities at stage 0. If we do, then we can think what to do with them")**: no outer domain-balance response (veto, report-only rule or in-loop term) is fixed now; the choice is deferred until stage-0 frequency and mass of mono-domain communities are seen. **Reported in stage 0 (auto-accepted, no extra fits):** per fit and per K, the number of mono-domain communities (and as a share of K) and which domain each lacks; their mass: the share of reconstructed tie weight (half credit) they carry in each relation matrix, and the number of placed entities per facet whose largest weighted membership is in them; their reproducibility across seeds; the full distribution of social/semantic presence per community (not only the thresholded count), so near-mono-domain communities are visible; the split by arm (λ_floor, β, loss), since the floor and W act on the semantic side only and could tilt communities towards the semantic domain; and a decomposition of low presence into (i) low column sums of the absent domain's facet factor matrices for k, versus (ii) articles loaded on k but the absent domain's core matrices Z_r giving column k near-zero rows/columns (the article membership vector is shared across relations, but each relation's Z_r is free, so the model can "switch off" column k in one domain). **Open (owner's methodological question, recommendation only, not decided):** whether a method built for heterogeneous communities that also returns mono-domain communities has failed or is discriminating; recommendation recorded in the dialog: treat heterogeneity as a tested outcome, validated by planted references in step 12 (planted heterogeneous structure recovered as heterogeneous; planted domain-decoupled structure not fabricated into heterogeneous communities).]*

*[2026-11-08, **objective (owner: "I would keep the original objective with having the alternative (polydomain communities when data support them) in mind. I think I need discuss it with coauthors")**: the stated objective stays "heterogeneous communities containing both semantics and social actors/interactions"; the alternative ("find heterogeneous communities where the data support them, and measure the extent") is kept in view pending discussion with coauthors. **Owner decided:** first study whether mono-domain or even **mono-facet** communities appear, and under which conditions (K, social approach 1 vs 2, loss, and the other arms). **Mono-facet reporting (auto-accepted, no extra fits):** facet presence P_k(f) = K × (mean, over the relation matrices that facet f takes part in, of the side measurement of k on f's side, Σ_l part ÷ T); a community is **mono-facet** if P_k(f) ≥ 0.5 for exactly one facet and < 0.1 for every other facet, in most seeds; same thresholds and interpretation as mono-domain. Reported per fit, K, approach, loss and arm, with the same weight/size/seed-recurrence/full-distribution reporting as mono-domain communities. An article-only community reads as a column used on the article side but tied, through between-community core cells, to other communities on the other facets. **Pending:** stage for the planted-worlds check (recommended in the dialog: minimal set in stage 0, before the real-data grid; needs the one-fit timing and owner permission to run).]*

*[2026-11-08, **planted-worlds redesign DECIDED (owner: "I approve your refined approach under real data with one property gradually destroyed")**: the four invented planted worlds are dropped (their expected outputs depend on the generator form and planted signal strength we would choose; cf. Peel, Larremore & Clauset 2017, Sci. Adv. 3:e1602548; Decelle et al. 2011, PRE 84:066106; both verified). Replaced by a **graded cross-domain swap on the real data**: a random fraction p ∈ {0, 0.25, 0.5, 0.75, 1} of articles has its identities permuted, within social-degree bands, on the social side only (author×article, article×journal, article×affiliation, article×article; both indices of article×article permuted consistently); the semantic side is untouched, so both domains' internal structure is kept exactly and only the cross-domain article link is broken. Read: the share of reconstructed tie weight carried by communities present in both domains, and the number of mono-domain communities, as curves over p. Falling mixed share with p = heterogeneity follows the data; mixed share still high at p = 1 = heterogeneity produced by the model/mechanisms. Remaining assumptions: the swap breaks nothing else relevant; degree-band boundaries; the p grid. Stage and number of fits: after timing one fit; no runs without owner permission. **Pending:** the single model-form world as a code check only (stage and pass criteria proposed in the dialog).]*

*[2026-11-08, **code-check world DECIDED (owner: "I approve running this code check")**: run at the build step, after the fit code is written and one fit timed, before any stage-0 real-data fit; a code/optimiser check only, never read as evidence about the method. Build: K* = 6 planted communities, sparse memberships with pure members per community (needed for identifiability up to permutation and scaling), entity degrees from the trial data, per-relation Z_r including one deliberately single-domain and one single-facet community; three data versions (noiseless X = UZUᵀ; Poisson for KL; Gaussian for squared error); the real-data mask. Floor and W off (they move the optimum away from the truth; tested by unit tests instead). ~16 small fits. **Pass criteria:** noiseless — relative reconstruction error < 1e-3 and Hungarian-matched per-community cosine (membership columns stacked over facets) ≥ 0.99 in most seeds (fail = bug); noisy — random-start fits reach the loss and matched cosine of a fit started at the planted truth, within seed spread, in most seeds (fail = optimiser settings); reporting code — presence, tie-weight parts and mono-domain/mono-facet flags of the fit match those computed on the truth; one fit at K*+1 — extra column flagged empty by the 0.1th-percentile reference. **Unit tests alongside:** autograd vs finite-difference gradients (both losses, floor, W); masked-cell invariance (randomise hidden cells, same seed, identical fit); invariance of tie-weight parts and presence under the ticket-79 scale freedom.]*

*[2026-11-08, **step 11 — ticket 35 DEFERRED, reformulated (owner: "I would deffer ticket 35 instead of closing, maybe reformulate it. Because a part of stage 0 trial is to establish which problems exist and which mechanisms may require a correction")**. Reformulated ticket 35: *if stage 0 shows that a problem needs an outer-loop correction that ranks fits (a score), not only one that excludes K (a veto), how are several such scores combined — weighted sum, conjunctive vetoes, or a lexicographic order — and with which weights?* Decided after stage 0. Current state: no outer score is summed (toy `sociological_penalty`'s terms are all replaced, retired or deferred: steps 7–10). **Correction of the assistant's step-11 proposal C:** it proposed "the smallest K inside the one-SE band" and "stop if none passes", which contradicts the decided K protocol (§6.8, 2026-10-17): the band is the set of K the data cannot tell apart; stability is the gate; inspection and the text check choose within the band; if no K in the band passes the gate, the largest K below the band that passes is taken and flagged. Proposal C is withdrawn; how vetoes enter that protocol is re-proposed in the dialog.]*

*[2026-11-09, **step 11 — would-be vetoes DECIDED (owner: "I agree that it may be desirable to report and calculate the "would be" vetos but not use them so select K at stage 0")**: stage 0 computes the veto quantities and reports which K would have been vetoed and the share of fits failing each check, per K; none of this selects K in stage 0. **Open:** the failure share at which a veto excludes K (owner: more than half "may be too lenient"; this also reopens "most seeds" in the ghost and alignment vetoes of steps 8–9). **Correction of the assistant's re-proposal:** it counted the stability gate as "more than half of fits fail", but the gate is not a per-fit count: it is computed over seed pairs (Track A/B against chance; toy rule: all seeds converge and both tracks beat their shuffled-chance maximum), and stays as decided; only the new vetoes need a counting rule.]*

*[2026-11-09, **step 11 — DECIDED (owner: "veto acts as gates - I approve")**: the ghost and alignment vetoes act like the stability gate in the decided K protocol (§6.8): the one-SE band is computed from all K; a K inside the band is excluded if it fails the gate or any veto; inspection and the text check choose among the rest; the fallback (largest K below the band, i.e. smaller K, flagged) must pass the gate and the vetoes. **DECIDED (owner: "decision 3 - I approve your approach")**: if no K below the band passes either, the procedure reports that no K qualifies — which check failed, at which K, in how many groups, and (auto-accepted) whether each K above the band passes the gate and vetoes — and the owner decides (options: more seeds/groups, longer fits, inspecting failing K, or reporting no stable structure at trial scale). **Auto-accepted reporting:** D1 is read at all candidate K, with whether its verdict changes when vetoed K are dropped, and the veto outcome per journal arm. **Open:** counting rule (proposed: within a hold-out group, a majority over its seeds; K excluded if more than a quarter of groups fail; provisional, fixed from stage-0 would-be data before stage-1 results are read; the gate within a group by the toy rule); owner asked what a group is. Also open: the trial's within-group gate pass rule (only the toy rule is written).]*

*[2026-11-09, **step 11 — counting rule DECIDED (owner: "I approve the 2 level counting rule")**: unit of evidence = hold-out group (one of the 10 random 10% sets of eligible ties hidden from a fit; 5 groups in stages 0 and 2, 10 in stage 1). Within a group: a group fails a veto if most of its S seeds fail it; it fails the stability gate by the toy rule (both tracks' means over the group's seed pairs above the maximum of their shuffled-chance samples; strictness depends on S). Across groups: K is excluded if more than a quarter of its groups fail (≥ 2 of 5, ≥ 3 of 10). Applies to the stability gate and both vetoes; replaces "most seeds" in steps 8–9. The quarter is provisional: fixed from stage-0 would-be data before stage-1 results are read. Step 11 complete; next step 12 (trial test design).]*

*[2026-11-09, **counting rule REVISED (owner: "I approve your points A-E")**, replacing the two-level rule above. Reason: the "most seeds" rule was too lenient (illustration, independent failures, 10 groups: a K where 30% of fits fail a veto passes 99% of the time); "at least one seed fails" excludes a sound K too often (5% accidental failures: 84% at S = 10, 99% at S = 20) and tightens with S. **(A)** within a hold-out group: the group fails if more than a quarter of its seeds fail; **(B)** K excluded if more than a quarter of its groups fail; **(C)** K also excluded if more than a quarter of all its fits (groups × seeds) fail; **(D)** reported (auto-accepted): every group with at least one failing seed, with its count; **(E)** stability counted per seed: a seed passes if its mean Track A and Track B with the other seeds of its group are both above the maximum of the shuffled-chance samples of its pairs; the gate then uses A–C like the vetoes. Fraction provisional (owner raised 0.2 instead of 0.25, under discussion); fixed from stage-0 would-be data before stage-1 results are read. Open for step 12: whether Track A/B reads factor-matrix rows or weighted memberships; which seed's fit is the reported model.]*

*[2026-11-09, **counting rule — DECIDED (owner: "1. approve your proposal 2. provisional fraction for stage of 0.2 3, convergence handhled by option C")**. (1) The same provisional fraction in stage 0 and stage 1; stage 0 reports every count (gate, both would-be vetoes, convergence) at fractions 0.1, 0.2, 0.25 and 0.5 and whether the loss verdict changes under any of them (auto-accepted); stage 1's fraction is fixed from the stage-0 distribution before stage-1 results are read (if per-K failure shares fall into two clusters, the gap is the natural threshold; otherwise a judgement reported with the sensitivity). (2) **Provisional fraction 0.2** at all three levels (seeds within a group: S = 10 → group fails at ≥ 3 failing seeds, S = 20 → ≥ 5; groups: ≥ 2 of 5, ≥ 3 of 10; pooled fits: > 20%), kept as a fraction, not a fixed count. (3) **Convergence, option (c):** non-convergence (two-part stopping test not met before the epoch ceiling) is a fourth check under the same counting; non-converged seeds are left out of the gate and veto calculations; if non-convergence alone would exclude a K, the owner decides before exclusion (option: re-run with a higher epoch ceiling). Also reported (auto-accepted): per-seed failure share of each check as a curve over K (literature reads stability as a curve over K — Brunet et al. 2004; Wu et al. 2016; Kotliar et al. 2019 — and gives no tolerated fraction of unstable seeds; ours is our own construction, anchored to chance). The 5%/30% failure rates used earlier were illustrations, not evidence. Step 11 complete.]*

*[2026-11-09, **§8.2 step 12 (trial test design) — partial.** Proposal presented: placement of every steps 1–11 check by stage (build step; stage 0 pass 1 diagnostics feeding the post-pass-1 decisions; optional floor/S3 slots; passes 2–3; λ calibration; stages 1–3), decision points in order, budget ≈ 11,500–17,500 fits at S = 10 (vs 8,000 earlier). Note: W is on from the λ calibration, so stage-0 pass-1 fits cannot be reused as stage-1 J2 cells. **DECIDED (owner: "proposal C1 approve")**: the stability gate (Track A/B) reads **weighted memberships** (the same as every other measure), Track A over placed entities only, Track B over all entities (weighted by membership); the toy's raw factor-row version reported beside it (auto-accepted). **DEFERRED (owner: "I would prefer to decide later once we know the fit duration")**: the floor-pass grid — full grid ω 2 × β 2 × λ 3 × γ 3 = 36 settings = 1,800 fits per loss × approach (7,200 total; the earlier "≈ +600" understated it) vs staged grid (≈ 3,000) vs staged on approach 1 only (≈ 1,600). **DECIDED (owner: "C4 approve your proposal")**: the reported model is a **final refit on all data** (no hidden cells) at the chosen settings, K₁ and K₂, S seeds; reported = the converged seed with the lowest training loss that passes both vetoes (if the lowest-loss seed fails a veto it is flagged and the next is taken); reported beside it (auto-accepted): its Track A/B agreement with the other seeds and the medoid seed. Open: placement of the graded cross-domain swap (owner questioned stage 3), update of the staged plan.]*

*[2026-11-09, **§8.2 step 12 COMPLETE.** **DECIDED (owner: "I agree with new placement of gradual swap test")**: the graded cross-domain swap runs where its answer can change a decision — (i) **stage 0, after pass 1, bare** (terms off; p = 0.25/0.5/0.75/1, p = 0 = pass 1; each loss's best K, both approaches, hold-out group 1 × S seeds, own random swap per seed; ≈ 160 fits; +160 per further candidate K if the curve is ambiguous), feeding the decision on mono-domain communities; (ii) **λ calibration**, at each kept term's chosen λ (W; floor if kept), chosen loss, λ = 0 reference from stage 0 (≈ 80 fits per term): a curve flatter than at λ = 0 beyond seed noise means the term manufactures heterogeneity and limits its λ (W4; C2 exception to the owner); (iii) stage 3 optional confirmation (≈ 80). Measured at each p: share of reconstructed tie weight in communities present in both domains; number of mono-domain communities. Gate vs veto clarified to the owner: identical in the K choice since 2026-11-09; they differ in question (reproducibility vs content), unit (seed pairs vs one fit), where binding (gate: K, loss, approach comparison; vetoes: K only) and remedy. **Staged plan updated (owner: "Please update the staged plan and record step 12")**: `plans/ticket107_layer2/test_architecture.py` / `.txt` now list the build step, stage 0 (passes 1–3, pass-1 diagnostics and what each feeds, optional floor/S3 slot, bare swap), the λ calibration (order, swap per term, interaction test), stage 1 (binding gate, vetoes and convergence under the 0.2 counting), stage 2 (K protocol with vetoes, fallback, re-checks), stage 3 (comparisons, final refit, optional swap). Budget at S = 10: 11,277 fits always, up to 17,797 with every condition (floor pass full grid +4,200; λ-calibration conditional block a rough placeholder of 3,000, sized after stage 0); fits scale with S. **§8.2 complete.** Next: item (l) is due before stage-1 results; build the M1 fit code (both losses), the code-check world, time one fit, set S and the floor-pass grid.]*

*[2026-11-09, **M1 fit code — checkpoint 1 (F0 data, F1 loss, F2 model) built and tested** (`fullscale_pipeline/m1/fit/`; tests `fit/tests/test_checkpoint1.py`, all pass; RUN_LOG RL-207). Owner's process decisions: modules F0–F8, reports at checkpoints (1: F0–F2; 2: F3–F5 + code-check world; 3: F6, F8 + timing on CSF3); checkpoints 1–2 on incline, from checkpoint 3 on CSF3, CPU (`multicore`) first. **Implementation choices (from decided rules, no new decision):** the per-fold weights (2026-11-03) need raw counts, so the builder now also saves them (build `psych_trial_v3`, identical weighted matrices to v2); hold-out groups drawn once (seed 107) and saved; hidden empty cells per group = min(1 M, ⌊10%⌋) (floor rather than rounding, so 10 disjoint groups always fit); data loss computed exactly without forming the reconstruction (Gram-matrix form for the full sum, explicit evaluation at ties, hidden cells and the article×article diagonal), both losses on the same Frobenius-scaled inputs (stage-0 comparison as decided; L2.1/L2.2 rechecked only if KL is chosen); float64 by default. **Tests:** loss and gradients equal a dense brute force (both losses; missing rows; same-facet diagonal; hidden ties and empty cells) to ~1e-14; scale freedom leaves reconstruction, U_norm and Z_scaled unchanged; per-fold weights with nothing hidden reproduce the saved matrices (≤ 4e-15); hold-out rules (eligibility, cap, last tie, disjoint empty cells, missing rows) hold in all 10 groups; a hidden tie's target matches a hand computation at the fold's own weights; semantic hidden cells shared by both approaches. **First timing hint (incline, one thread, not the CSF3 timing):** one loss + gradient evaluation 0.34–0.45 s at K = 5 and 1.2–1.5 s at K = 20 (float64; float32 ≈ 40% faster); ≈ 75% of it is the ≈ 1 M hidden empty cells per matrix (0.4–0.6 s per matrix at K = 20). At ~2,000 epochs a K = 20 fit would take ~45 min; options (float32, fewer hidden empty cells) to be weighed at checkpoint 3 with the real timing.]*

*[2026-11-09, **M1 fit code — checkpoint 2 modules built and unit-tested** (`fit/init.py`, `terms.py`, `solver.py`, `worlds.py`, `run_code_check.py`; tests `fit/tests/test_checkpoint2.py`, all pass). **Precision check, part 1 (owner: "if you can run first check now you can do it")**: float32 vs float64 on the real trial data (both approaches, K = 5 and 20, both losses): relative difference ≈ 1e-7 in the loss and in every gradient; in a short fit the loss paths differ by ≤ 2e-7 relative over 20 epochs — about 1,000× below the stopping threshold (relative change < 1e-4 over 20 epochs), so float32 cannot trigger or block the stopping test. Part 2 (effect on fit results, paired float32/float64 fits against seed variation) is in the checkpoint-3 plan (owner: "you can also include it into the plan"). **Implementation choices (from decided rules):** initialisation = the toy method (NNDSVD of child×article and child×parent stacked on child hyperedges, visible cells only; propagation to the other facets; NNDSVDar noise), seeded per fit; terms: word-similarity regulariser in the decided form (2026-10-27), re-specified floor (2026-11-07: frozen article mix, within/between split in bits, γ, ω, β_W), S3 ceiling (2026-11-07), O3 off-diagonal tie-weight share as an undecided CANDIDATE (default off); column weights detached, full gradient otherwise; all terms switch on at the warm-up epoch (300 default); solver = toy loop (Adam 0.01, clamping, stopping test 1e-4 over 20 epochs, two-part with terms on, ceiling 2,000), membership-change log every 50 epochs. **Tests:** each term's gradient equals finite differences (≤ 2e-6 relative, column weights held fixed as designed); every term unchanged under the scale freedom; floor hand example (two pure articles → 1 bit between-article spread) and the exact within/between decomposition (= generalised Jensen–Shannon divergence); bit-identical repeat fits; hidden cells cannot change the start or the fit; a term at λ = 0 changes nothing; terms switch on at warm-up; graded swap p = 0 identity, p = 1 leaves semantic relations untouched and social degree sequences unchanged. **Finding for the owner:** the NNDSVD start is the same for every seed (as in the toy); seeds differ only by the random noise and padding (mean relative difference of the start values 2.6% between two seeds), which may inflate seed stability (the gate) — options put to the owner.]*

*[2026-11-09, **starting values — owner's decision and context.** Seed issue presented (NNDSVD + propagation start is the same for every seed, so the seed-stability gate mostly tests robustness to small noise; propagation also starts social facets aligned with their articles' semantic memberships, a lean towards heterogeneity; literature: NNDSVDar's random fill [0, mean(X)/100] serves to lift zeros, not to diversify runs; stability studies use random starts or data subsampling — Brunet et al. 2004; Belford, Mac Namee & Greene 2018, verified; no source gives a noise size for diversifying restarts, so option (c) would be arbitrary). **DECIDED (owner: "Random starts per seed for the code check world compared with NNDSVD comparison. We will decide on default later")**: the code-check world runs both starts (NNDSVD, random per seed); the default start is decided later. **Owner's context (to weigh in that decision):** the non-random start was introduced because random starts gave very low and sometimes absent core-matrix values for the relations between higher-order semantic units and articles (child×article), which made the study's objective — detecting heterogeneous communities — impossible; with NNDSVD (and its predecessor) this improved greatly. Consequence for the comparison: child×article within-community tie-weight share and per-community presence in child×article (and child×parent) are reported for both starts beside the recovery criteria. Random start (implementation): uniform (0, 1) factor and core matrices from the seed, each core rescaled so that the reconstruction of its relational matrix has Frobenius norm 1 (the data's norm), as scikit-learn scales random starts to the data.]*

*[2026-11-10, **code-check rounds 1–3 (RUN_LOG RL-208–RL-210) — findings and decisions.** Findings: the code is correct (fits started at the planted truth stay there); the toy's single Adam learning rate (0.01 for every parameter) overshoots parameters of scale ~1e-3 (KL fits failed; a fit started at the truth drifted away); random starts reach low loss with communities mixed across facets (child×article within share 0.12–0.42 vs 0.84 planted) — the owner's historical reason for the non-random start, reproduced; O3 at the tested strengths forces a diagonal pattern without recovering the communities; NNDSVD starts recover the aligned communities but absorb a weak single-facet (child-only) community; the subsample-NNDSVD hybrid keeps the alignment (within share 0.73–0.91) with 4× more start diversity between seeds (10.8% vs 2.6%) and lets seeds reach a second solution (4 of 12 fits). **DECIDED (owner: "as regards per block learning rates - I approve")**: Adam with a learning rate per parameter block (each facet's factor matrix, each relation's core matrix), set from the RMS of the block's starting values (Adafactor's relative step size, Shazeer & Stern 2018; Adam's absolute step bound, Kingma & Ba 2015); the fraction (proposed 0.01 for both losses; 0.03 destabilised KL) is pending the owner's confirmation. **DECIDED (owner: "approved: Record the missed child-only community as a known limitation, with the optional K* + 1 test at checkpoint 3")**: known limitation — weak single-facet communities may be absorbed into a neighbouring community by NNDSVD-type starts (mono-facet counts may be under-detected); the K* + 1 test runs at checkpoint 3 with the empty-column fits. **Pending:** default start (recommended: the hybrid, confirmed by the real-data start comparison at checkpoint 3).]*
*[2026-11-10, **DECIDED (owner: "approved Default start: the hybrid, to be confirmed by the real-data start comparison at checkpoint 3")**: default start = NNDSVD on a seed-specific 80% subsample of the visible anchor ties (child×article, child×parent), propagation to the other facets unchanged; the 80% is a choice (5-fold-like subsampling, cf. Belford et al. 2018), not derived; confirmed or revised by the real-data comparison (plain NNDSVD, random, hybrid) at checkpoint 3. Cost: as plain NNDSVD (start negligible beside epochs; epochs in the same range in the code check).]*
*[2026-11-10, **DECIDED (owner: "rate rule recommendation - approved")**: per-block learning rate recomputed every step = fraction × the block's current RMS, floor 1e-3 × the block's starting RMS (Adafactor/LAMB-like; RUN_LOG RL-211: about as good as the start-fixed rate at 0.01, block sizes change up to ~2× during a fit). Fraction: per-loss "largest stable fraction" rule explained to the owner, pending.]*
*[2026-11-10, **DECIDED (owner: "I approve what you formulated in the decision. You can also note that things fail on the next stages, we can reconsider the approach")**: the fraction is chosen **per loss** (option b) by the **largest-stable-fraction rule**: grid 0.01, 0.02, 0.03 (0.005 only if 0.01 fails); a fraction is stable if, against the next smaller one for the same loss, (S1) a fit started at the planted truth stays there (code-check world only: matched cosines and child×article within share not worse beyond the seeds' spread), (S2) no drift or divergence (final loss within 0.1% of the lowest reached; no invalid values), (S3) final training loss not worse beyond the seeds' spread, and on real data the held-out score within one standard error, (S4) the share of converged seeds not lower; the largest fraction passing S1–S4 with every smaller one passing is chosen; irregular patterns or a failing 0.01 go to the owner. The rule compares each loss only with its own smaller fractions, never the two losses' results with each other. **Provisional:** squared error 0.03, KL 0.01 (code-check evidence, RL-209–RL-211). **Final values:** from 36 real-data fits at checkpoint 3 (both losses × 0.01/0.02/0.03 × K = 5, 20 × 3 seeds, hold-out group 1, hybrid start; S2–S4 with held-out score), with the owner's permission. **Owner's proviso:** if the approach fails at a later stage, it is reconsidered. Precedent: λ_child per loss (2026-11-06).]*

*[2026-11-10, **F6 measures module built and tested** (`fit/measures.py`, tests `fit/tests/test_checkpoint3_measures.py`, all pass; reporting code checked against the planted truth). **DECIDED (owner: "I approve the option 1")**: in the measures (tie-weight parts, presence, empty columns, mono flags), raw core cells at or below the positivity floor (1e-7) are read as 0 (`measures.parts(..., floor_zero=1e-7)`); the fit is unchanged. Reason: floor-level core cells multiplied by large summed memberships gave the planted semantic-only community a tie weight of 2.4e-3 in author×article, ~1,000× the 0.1th-percentile tie, so the empty-column rule could not fire; reading them as 0 makes it empty in every social relation. Projected gradient descent (Adam step + clamp to the floor; ticket 74, Lin 2007) is what drives unsupported cells to the floor; the interpretation rule only interprets them. The floor itself stays necessary for the membership matrices (L2 column normalisation, its square root); Gemini's rationale checked: it holds for membership columns, not for core cells (no division or square root of core cells; KL's log needs x̂ > 0 only at ties). **DECIDED (owner: "I approve your proposal with recording the finding")**: **finding (RUN_LOG RL-212)** — fitted at K* + 1 = 7 on the noiseless world, the extra community is not empty (all 7 carry child×article ties, smallest presence 0.25–0.31): with a free core matrix per relation an extra column can split or extend a planted community and still fit exactly. The pass criterion "extra column flagged empty" (2026-11-08) was not well posed and is withdrawn; consequence for the trial: a K above the data's structure may appear as a split community, not as an empty column, so the empty-column rule is not a reliable guard against too large a K — the held-out band and the stability gate are.]*

*[2026-11-10, **F8 built and tested** (`fit/run_fit.py`, `plan.py`, `aggregate.py`, `slurm/submit_stage.sh`; tests `fit/tests/test_checkpoint3_f8.py`, all pass, including a dry run on the real build). Per fit: spec + manifest (code commit and hashes, build and hold-out manifests, host, SLURM ids), result, raw U/Z archived as float32 (≈ 2.7 MB at K = 5, 10.7 MB at K = 20; ≈ 80–140 GB for the whole trial; RDS filesystem 7.5 TB free), per-fit measures, entity arrays; finished jobs are skipped on re-submission. Aggregation implements the decided rules: placed entities per group; per seed the stability gate (Track A/B on weighted memberships, Track A over placed entities, vs the maximum of its pairs' shuffled chance), ghost veto, alignment veto (implementation of "not above the stratified shuffle reference beyond seed noise": observed − shuffled mean must exceed the group's seed SD of the observed alignment) and convergence (non-converged seeds left out of the other checks); the counting rule at 0.2 (also 0.1/0.25/0.5) with unequal evaluated seeds per group; held-out score per K (mean of group means over converged seeds; lowest-loss seed beside it), SE, band; the K protocol (band → gate/vetoes → candidates; convergence-only exclusions to the owner; fallback to the largest smaller K; "no K qualifies" with the status above the band); stability between hold-out groups. Not yet: the stage-specific pre-registered comparisons (stage-0 loss verdict S0-M1–M5, D1 classes, stage-3 L2.4/L2.5), to be written before the stage that needs them. Checkpoint-3 job list: 72 fits (`fit/slurm/jobs_checkpoint3.jsonl`).]*
*[2026-11-10, **DECIDED (owner: "you can adjust the alignment veto to incorporate option c")**: a fit fails the alignment veto if its child×article alignment (placed entities) is not above the 95th percentile of its stratified shuffle (degree band × W stratum; 99 shuffles), **or** its gap over the shuffle mean is not larger than the group's seed SD of the observed alignment; counted by the counting rule. **CSF3 rehearsal prepared (owner: "write the code for csf3 rehearsal")**: 17 tiny real-data fits (K = 3, stopping tolerance 1.0 so all converge at epoch 21; approach 1, groups 0–1, 4 seeds, both losses; one fails on purpose), 3 array tasks × 8, aggregation as a dependent job (`fit/slurm/rehearsal.sh`, `submit_aggregate.sh`); per-fit errors are caught and written to error.json so the other fits of a task finish; the aggregation lists finished, failed and unfinished fits. Checked locally on incline (5 jobs incl. the failure, re-submission skip, aggregation).]*

*[2026-11-11, **checkpoint 3 run and analysed** (RUN_LOG RL-214; `fit/checkpoint3_analysis.py`): 72 real-data fits (approach 1, hold-out group 1, K = 5 and 20, 3 seeds, terms off) on CSF3, all finished. Results, for the owner's decisions: (i) **fraction rule** (S2–S4 against the next smaller fraction): KL — 0.02 and 0.03 stable at both K (0.03 is the grid maximum); squared error — 0.02 and 0.03 fail the held-out criterion (S3) at both K, so the literal rule gives 0.01, which does not converge within 5,000 epochs at K = 20; (ii) **starts**: random start scrambles communities across facets on real data (child×article within share 0.04–0.16 vs 0.55–1.00), with held-out AUC equal to or slightly above the hybrid's, so held-out prediction does not discriminate aligned from scrambled solutions; hybrid seeds are less stable than plain NNDSVD seeds in 3 of 4 loss × K cells (adjusted Track B hybrid 0.27–0.50, plain 0.18–0.86; exception: squared error at K = 5), i.e. part of plain NNDSVD's stability is the shared start; (iii) **float32** differs from float64 by ≤ 1e-5 (final loss), same epochs ± 1, membership agreement ≥ 0.999 (seed-to-seed adjusted 0.2–0.5), same convergence, 27–46 % faster; (iv) **held-out squared error** (basis of the K band and of S3): random-start fits sit at the zero-prediction error, NNDSVD-type fits above it on child×parent (captured share −0.56 to −3.7) although AUC is 0.95–0.97; (v) **time**: a K = 20 fit takes 3–4.5 h (≈ 3 s per epoch), K = 5 20–60 min; extrapolated stage-0 pass 1 ≈ 1,200 CPU-hours (≈ 800 with float32), stage 1 ≈ 7,300 (≈ 4,700). Decisions pending.]*
*[2026-11-11, **DECIDED (owner: "I approve float32")**: float32 is the default arithmetic for the stage fits (checkpoint 3: final loss ≤ 1e-5 relative to float64, epochs equal ± 1, membership agreement ≥ 0.999 against a seed-to-seed spread of 0.2–0.5, same convergence counts, 27–46 % faster); float64 is kept for the checks that compare precision. Other checkpoint-3 decisions (start default, KL fraction grid extension, squared-error fraction and the held-out score, budget) pending.]*
*[2026-11-12, **DECIDED (owner: "I approve the hybrid approach")**: default start = hybrid (NNDSVD + propagation, the anchor SVD on a seed-specific random 80% of the visible anchor ties — child×article and child×parent, each tie kept independently with probability 0.8; propagation and the fit use all visible ties). Owner's interpretation: the lower seed stability is a feature (seeds that start differently separate stable from unstable models better). Open: the 80% share — no convention for perturbing a start by subsampling was found; 0.8 is a common default for subsampling the data in clustering-stability methods (Ben-Hur, Elisseeff & Guyon 2002 family; e.g. the clusterStab package default), a different use. Reported per fit, free: start-to-start difference between seeds and plain-NNDSVD agreement beside the hybrid's.]*
*[2026-11-12, **held-out criterion (A/B/C) deferred** (owner) until the meaning of AUC/ROC and of the error scores is agreed; owner's question registered: a tie vs no tie is qualitatively different from a tie with another value — should empty and non-empty hidden cells be scored separately? Literature views presented (single likelihood over all cells; two-part / hurdle existence + value; ranking only). Correction of the 2026-11-12 reply: "KL fits within 0–2 % of the baseline" referred to the squared-error captured share of KL fits, not to the KL score (which has no zero-prediction reference). **Accepted as free reporting** (added to `measures.heldout`, used by the KL fraction-extension fits onward): average precision with sampled empty cells weighted by the scale factor (decided as reported on 2026-11-05, not implemented until now); Spearman correlation of observed and predicted values among hidden ties (same decision); share of the hidden-empty-cell squared error carried by the top 0.1 % of those cells; largest ratio of predicted to observed value among hidden ties. Owner's question on mechanisms against concentrated predictions: none of the decided or deferred mechanisms (concentration floor, spread ceiling S3, retired L1, O3) acts on cell-level over-prediction; they act on memberships.]*
*[2026-11-12, **hold-out questions (owner) answered, nothing decided.** (a) Affiliation matrix in the score: each approach has one affiliation matrix with hidden cells (approach 1 author×affiliation, approach 2 article×affiliation); the 2026-11-02 rule already applies — across approaches the primary score is child×article + child×parent only; within an approach the affiliation matrix enters (2026-10-29). Owner re-raised whether to keep it within an approach: open. (b) Training cap at the largest observed value: not feasible with the Gram-matrix loss (cell-by-cell constraint over 3.5 billion child×parent cells); evaluation-time clipping is option C2 of the held-out criterion; a hidden child×parent tie (0.0076) lies above the visible maximum (0.0059). (c) Two-part training (hurdle / Tweedie / confidence weighting) vs two-part evaluation: recommendation two-part evaluation, decision pending. (d) Check of the hold-out against practice: masking hidden cells (no value, not 0) matches element-wise cross-validation (Wold 1978, Technometrics 20(4)), zero-weight low-rank approximation (Srebro & Jaakkola, ICML 2003) and edge cross-validation (Li, Levina & Zhu 2020); leakage rules met. Issue found: hidden ties come only from entities with ≥ 2 ties and in proportion to their tie count, hidden empty cells uniformly over all entities, so the overall AUC/AP partly rewards predicting by tie count — the degree bias of Aiyappa et al. (ICML 2025). **Accepted as cheap reporting (no fits; standing rule):** a degree-only baseline (score = row tie count × column tie count, visible ties) with its AUC/AP, and a degree-corrected AUC/AP (the sampled hidden empty cells re-weighted so their degree distribution matches the hidden ties'), both computed from saved factors. Ties in predicted values: AUC counts a tied pair as half (mid-ranks); AP counts tied empty cells as ranked above the tie (same as threshold-based AP).]*
*[2026-11-12, **DECIDED (owner: "I agree with keeping the status quo on the article*affiliation and author*affiliaion held out tie prediction for within approach comparicents")**: within an approach the combined held-out score keeps that approach's affiliation matrix (author×affiliation in approach 1, article×affiliation in approach 2); across approaches the semantic-only score stays primary (2026-11-02 unchanged). Notation note: in the code the matrix named child_article is stored with articles as rows (2,136 × 97,850), and parent_child with parents as rows; explanations to the owner follow the owner's naming (child first) and say which factor matrix is which.]*
*[2026-11-13, owner on the open hold-out questions. **DECIDED (owner: "Q1 I prefer option D")**: the held-out criterion is two-part — existence (hidden ties vs hidden empty cells) and value (strength among hidden ties); measures and the combining rule still open (D1–D3 below). **DECIDED (owner: "I think we should have degree-corrected measures")**: the decision measures are degree-corrected; uncorrected versions and the degree-only baseline are reported. **DECIDED (owner: "Q2 I approve the proposal i")**: training unchanged (squared error / generalised KL over all non-hidden observed cells); two-part evaluation only. **DECIDED (owner: "Q5 I think we can stay at 0.8 now")**: hybrid start share stays 0.8. **Deferred (owner):** Q3 squared-error fraction, Q4 KL fraction, until D is settled. Owner's leaning on D1: AP. Measured 2026-11-13 (group 1, no fits): hidden-tie values are largely set by the entities' tie counts through the weighting — Spearman ρ(value, row ties × column ties) −0.86 child×parent, −0.77 child×article; author×affiliation ρ(value, author's ties) −0.87 with 29 distinct values (54% at one value); article×affiliation ρ(value, article's ties) −0.48. Open: D1 existence measure (AP, AUC, both); D2 value measure and its degree correction (partial / within-band Spearman), and whether the affiliation matrices enter the value part; D3 combining rule (existence only / existence band then value gate / weighted sum).]*
*[2026-11-13, **DECIDED (owner: "D2 I agree with your proposal to use partial spearman correlation ... I also agree with your position on affiliation-related matrices")**: the value part is the partial Spearman correlation among hidden ties between observed and predicted values, controlling for the two entities' visible tie counts; computed for child×article and child×parent only (weights 0.5 / 0.5); the affiliation matrices enter the existence part only. Procedure (proposed, details to confirm): ranks of observed values, predictions and covariates (row entity's ties, column entity's ties, their product); each of the two rankings regressed on the covariate ranks by least squares; Pearson correlation of the two residuals; 0 when the predictions' residuals are all zero. Measured (group 1): the covariates explain R² = 0.80 (child×parent) and 0.63 (child×article) of the observed values' rank variance (0.76 / 0.60 without the product). **DECIDED (owner: "D3 I agree with your proposal b")**: existence band, then value check — in the K band, S3 and C1 a model must pass the existence condition and its value score must not be worse than the reference by more than one standard error. D1 (AP as the existence decision measure, AUC reported) not yet confirmed.]*
*[2026-11-13, **DECIDED (owner: "D1 I confirm AP as the existence decision measure, with AUC reported")**: existence = degree-corrected average precision (sampled hidden empty cells re-weighted to the hidden ties' tie-count distribution, total weight = the group's full share of empty cells); reported: uncorrected AP, AUC overall and by band, degree-only baseline. **DECIDED (owner: "guards: I approve your proposal")**: in S3 and C1 existence and value are equal guards, each failing at a loss of more than one standard error; in the K band existence defines the band and value only removes K values.]*
*[2026-11-13, existence measure revised: the re-weighted degree-corrected AP proved unreliable on the checkpoint-3 fits (effective sample size of the weights 4,414 / 6,838 of 1,000,000; 12–15 % of hidden ties left out; RL-217); replaced by the **AP within tie-count classes** (owner: "Within-band AP makes sense"; class definition presented 2026-11-13): classes = row entity's visible-ties band × column entity's band, bands 1, 2–3, 4–7, 8–15, …; within each class AP of its hidden ties against its sampled hidden empty cells (each × s); classes averaged with weights = hidden ties; classes without a sampled empty cell left out (share reported); reported beside: the degree-only rule's within-class AP and the chance level. Re-run RL-218: by the fraction rule, 0.01 for both losses (decision pending). Finding 3 (plain Spearman of hidden-tie values negative, −0.55 to −0.79) recorded as a finding; no change to the criterion proposed.]*
*[2026-11-13, **DECIDED (owner: "I approve your proposal of taking the 0.01")**: the step-size fraction is 0.01 for both losses (squared error and generalised KL), by the fraction rule under the two-part held-out criterion (RL-218); the only cost is time (+37–60 % per fit at K = 20 against the fastest fraction). `fit/plan.py`: `FRACTION = {2: 0.01, 1: 0.01}` used by stage 0 pass 1, which now also sets float32 (decided 2026-11-11; the job builder had still defaulted to float64).]*
*[2026-11-13, **correction to the fraction decision of the same day (raised by the assistant, owner to re-decide):** the 0.01 recommendation omitted that at K = 20 no fit at fraction 0.01 converges within the 5,000-epoch ceiling, for either loss (0/3 squared error, 0/3 KL, float64 and float32; loss still falling 0.4–0.9 % over the last 500 epochs), while every fit at 0.02 converges (4,071–4,537 epochs). Stage 0's coarse K grid reaches 20, so 0.01 would make K = 20 fail the convergence check. The K = 20 comparisons of 0.02 against 0.01 in RL-218 used non-converged references. Options presented: (a) keep 0.01 and raise the epoch ceiling; (b) start the fraction rule from the smallest fraction that converges at every K tested (0.02), which gives 0.03 for both losses; (c) fraction per K (not recommended: confounds the K comparison). `fit/plan.py` FRACTION left at 0.01 until the owner re-decides; nothing is submitted.]*
*[2026-11-13, **DECIDED (owner: "I approve option b for the fraction rule/learning rate")**, replacing the same day's 0.01: the fraction rule starts from the smallest fraction at which every fit converges at every K tested (0.02); applied with the two-part guards it gives **0.03 for both losses** (squared error: 0.03 passes against 0.02 at K = 5 and 20, largest tested; KL: 0.03 passes at both K, 0.05 fails the value guard at K = 5). Accepted cost: value at K = 5 below the 0.01 fits' (KL 0.071 vs 0.081). `fit/plan.py` FRACTION = 0.03 for both losses.]*
*[2026-11-13, **DECIDED (owner: "I approve option B")**: S0-M2 (held-out ranking in the stage-0 loss comparison) uses the pipeline's two-part criterion instead of the AUC of the pooled 3+ band: existence = within-tie-count-class AP, value = partial Spearman (child×article, child×parent), each with the approach's relation weights rescaled to 1; Δ_g = score(KL) − score(squared error), seed means per hold-out group, δ from seed halves ÷ √2, classes as before (interval over 5 groups, TOST). Step 3 of the stage-0 rule: KL better if KL is better on existence and value does not favour squared error; squared error better likewise; otherwise step 4 (seed stability). Reported: AUC of the pooled 3+ band and the 2-tie band, per-matrix AUC, uncorrected AP, degree-only rule, plain Spearman; the within-class AP split by the sparser entity's tie count (2 vs 3+) for the owner's periphery hypothesis.]*
*[2026-11-13, **stage-0 comparison code — details settled with the owner.** (1) Candidate K: the owner recalled the rule — the losses are compared at both losses' K; record 2026-11-05: candidate K = coarse K inside the one-SE band of **either** loss, verdict by majority. The first implementation (union of candidates after vetoes, plus fallbacks) deviated and is corrected to the union of the two bands; vetoes act through the gate (step 1). (2) S0-M1 noise margin: corrected to the decided joint split (each loss's seeds halved; half h holds that half of both losses; W̄ over within-loss pairs inside the half). (3) **Approved (owner: "I approve your proposal but please document how it works + justification and limitations")**: Track A's placed entities for S0-M1 are found across both losses' seeds of the group pooled — an entity is placed if its mean reproduced share over those fits minus its degree-only share exceeds its SD over the fits (2026-11-07 rule). Justification: one entity set for within-loss and cross-loss pairs, so W̄ − C̄ compares like with like and neither loss defines the set. Limitations: the SD includes the difference between the losses, so an entity the two losses reproduce differently is less likely to count as placed; entities placed under one loss only can drop out, which may hide disagreement located there — Track B (all entities, weighted by membership) still sees them. S0-M4 uses each loss's own seeds. (4) **Approved (owner: "5.a I approve your implementation")**: the flag "chosen loss's per-entity fit worse on the 3+ band" classifies bands 3–5 and 6+ separately and fires if either is worse beyond δ. (5) **Owner on periphery:** theoretically, the periphery of a relation matrix is entities with **one** tie there; their ties cannot be hidden (hiding needs ≥ 2 ties). The measurable proxy is entities with **two** ties, one hidden — the sparser entity has 1 visible tie. The periphery flag and the hypothesis measurements use the sparser-entity group with 1 visible tie; the theoretical periphery is described (in-sample) but cannot be tested on held-out ties. Open: the margin for S0-M2/M3/M4 and the per-entity fit (proposal: root-mean-square of the two losses' half-split margins).]*
*[2026-11-13, **DECIDED (owner: "RMS proposal with 2 standart deviations seems reasonable. If this is an established practice, please proceed with it")**: the noise margin of S0-M2, S0-M3, S0-M4 and the per-entity fit = root-mean-square of the two losses' own half-split margins, δ = √((δ_KL² + δ_SE²)/2), each δ_loss = 95th percentile of the half-split differences ÷ √2 (1.96 SD, i.e. about 2 SD). Basis (standard, derivable): the spread of a difference of two independent means is √(SE₁² + SE₂²); since δ_loss ≈ 1.96·√(2V_loss), the RMS equals 1.96·√(V_KL + V_SE) exactly, also when the losses differ in noise; pooling the splits only approximates it, the larger margin overstates it by up to √2 (a larger margin makes "better" harder and "equivalent" easier). S0-M1 keeps the joint split decided 2026-11-05. Candidate K: no change needed — the code now matches the 2026-11-05 rule (union of both losses' one-SE bands). Test: unequal noise (seed SD 1 and 2, 10 seeds, 5 groups) gives 0.583 against the theoretical 0.620.]*
*[2026-11-13, item (l) presented (owner's clarifying questions answered; nothing decided). **Accepted as free reporting (standing rule):** in stage 0, the share of placed entities per facet, K and loss is also reported at margins of 0, 0.5 and 2 seed SDs beside the decided 1 SD — a sensitivity measurement, never a criterion. Notes recorded: the placed rule asks that the typical seed beats the degree-only reference by one seed SD (in significance terms the mean's t-value exceeds √S); the degree-only reference r_i·c_j/T is the independence model of a contingency table and the configuration-model expectation behind modularity (Newman 2006), and it is exactly the KL loss's best rank-1 fit (a rank-1 matrix with the observed row and column totals; stationary points of KL-NMF keep them, Ho & Van Dooren 2008), while squared error's best rank-1 fit is the leading singular pair (Eckart–Young), which does not keep totals — an asymmetry between the losses in what "beats the reference" requires.]*
*[2026-11-13, **DECIDED (owner: "proposal 1 - agree")**: the two degree-only quantities keep distinct names — **degree-only rule (tie counts)**: held-out reference score = visible tie count of the row entity × that of the column entity (also the basis of the tie-count classes); **degree-only reference (tie weights)**: x̂⁰ = row total × column total ÷ grand total of visible tie values, used by the placed rule. Reported in addition (free): the held-out degree-only rule computed with tie weights (`measures.heldout_two_part`, `baseline_weights_*`). Checkpoint-3 check (squared error K5, group 1): within-class AP counts / weights — child×article 0.155 / 0.151, child×parent 0.044 / 0.052, author×affiliation 0.0033 / 0.0017; AUC 0.965 / 0.968, 0.936 / 0.924, 0.829 / 0.797.]*
*[2026-11-13, item (l), owner's answers. **Term (owner):** "share of entities regarded as placed" (not "placed share"), to avoid confusion with weight shares. **DECIDED (owner: "I approve your l3 proposal")**: domain members for "sufficient members" are counted among entities regarded as placed only; q and m from stage-0 distributions by the 2026-11-06 threshold principles. **DECIDED (owner: "I agree averaging only around the placed entities")**: membership-mean view (A) of domain balance averages over entities regarded as placed; descriptive. **l2 (owner approved the exclusion; asked whether for all stage-0 measures):** answered — the exclusion applies only where an entity's membership measurement gets an equal vote whatever the reconstruction carries (Track A, ghost veto, alignment veto, sufficient members, view A, excess-spread diagnostic); not to Track B (weighted by membership), held-out measures, reconstructed tie weight/presence (view C), per-entity training AUC, the share of entities regarded as placed itself, training loss and cross-scoring (they measure the reconstruction or weight by engagement; dropping entities there would hide failures) — owner to confirm. **Pre-registered flag approved in principle (owner), number pending:** proposed — per facet and candidate K, Δ_g = share of entities regarded as placed (chosen loss) − (other loss) per hold-out group; flag if the class is "other loss better" (decided classes and RMS noise margin) **and** Cohen's h ≥ 0.2 (h = |2 arcsin√p₁ − 2 arcsin√p₂|; Cohen 1988 "small"; guards against flags from trivially small but precisely estimated differences in large facets); reported, never reverses. **Accepted as free reporting:** per facet, the share of observed and of reconstructed tie weight held by entities regarded as placed (RL-222). l1 (no extra cut-off on the row total) re-explained, open.]*
*[2026-11-13, **item (l) DECIDED (owner).** (a) **Flag (owner: "1.i and 1.ii approved approve, h>=0.2 is approved as well")**: per facet and candidate K, the chosen loss is flagged when its share of entities regarded as placed is below the other loss's with the class "other loss better" (Δ_g per hold-out group, 95% interval, RMS noise margin from half-splits of each loss's seeds with the placed rule re-applied per half) **and** Cohen's h ≥ 0.2 (Cohen 1988, "small"); reported, never reverses. Implemented in `fit/stage0_compare.py` (`placed_shares`, `H_FLAG`), tests pass. (b) **l1 (owner: "I agree and approve ... not adding the extra cut off on the row total")**: the placed rule is item (l)'s entity criterion; no cut-off on the row total; the row-total distribution per facet is reported. (c) **l2 (owner: "I agree and approve")**: entities not regarded as placed are excluded only where each entity's membership measurement is an equal vote — Track A, ghost veto, alignment veto, sufficient members, membership-mean view (A), excess-spread diagnostic; not from Track B, held-out measures, presence in reconstructed tie weight (view C), per-entity training AUC, training loss, cross-scoring, or the share of entities regarded as placed. With l3 and l4 decided earlier today, item (l)'s forms are settled; values (q, m) come from stage-0 pass 1 before stage-1 results are read. Still open from l4: which sizing of the community weights is primary (proposal: squared, as now; S0-M1/M4 re-read with summed sizes, flag if the verdict changes).]*
*[2026-11-13, **DECIDED (owner: "L4 - I approve")**: community weights keep the squared sizing (ticket 100) as primary; S0-M1 and S0-M4 are re-read with summed sizes and a changed verdict is flagged. **Timing test prepared (owner: "I am ready to submit the timing job")**: `fit/slurm/timing_terms.sh` — 28 fits (both losses × K 5, 20 × arms off / W regulariser / floor / floor with W / ceiling / O3 / all), approach 1, group 1, seed 1, fraction 0.03, float32, exactly 900 epochs (tolerance 0); placeholder term values (cost, not calibration); read with `fit/timing_analysis.py`. Dry run on the real build (K = 3, 12 epochs, all terms, both losses) passed.]*
*[2026-11-13, **DECIDED (owner: "I approve s=10 number of seeds")**: S = 10 seeds per setting and hold-out group in stage 0 (the owner first read S as hold-out groups; clarified: groups are already decided, 5 in stage 0, 10 in stage 1; S for stage 1 to be set from stage-0 run times). Nothing calibrated before pass 1 (terms off, so the warm-up does not act; the 300-epoch warm-up is re-examined from pass 1's membership-change logs before pass 2). **Stage 0 pass 1 prepared (owner: "please proceed with the plan")**: `fit/slurm/stage0_pass1.sh`, 1,000 fits (approaches 1, 2 × both losses × K 3, 5, 8, 13, 20 × groups 1–5 × 10 seeds; fraction 0.03, float32, hybrid start, terms off, ≤ 5,000 epochs), 125 tasks × 8, aggregation after all tasks (afterany). Approach 2 dry-run on the real build first (K = 3, 12 epochs, both losses, 2 groups × 2 seeds; fits, measures with article×affiliation, aggregation) — passed; approach 2 had not been run before.]*
*[2026-11-14, **DECIDED (owner: "I approve your proposals for desisions 1-3")**: (1) the pre-registered K = 32 is fitted (every loss's band reached 20; 200 fits) with an **8,000-epoch ceiling** and 24-hour tasks; (2) squared error, approach 1, K = 13: its 13 fits that reached the 5,000-epoch ceiling are **rerun from the same start with the 8,000-epoch ceiling** (they were still falling smoothly, 1.1–3.1e-4 over 20 epochs against the 1e-4 tolerance, RL-227); the rerun replaces the original in aggregation (`aggregate.latest_fits`; the epoch ceiling is no longer part of the cell key — a ceiling, not a model setting); (3) the stage-0 loss comparison runs on incline after K = 32 (≈ 1.5–2 h). Submission: `fit/slurm/stage0_extension.sh` (213 fits, 27 tasks × 8, then aggregation of the whole stage).]*
*[2026-11-14, **DECIDED (owner: "I agree keeping 300 iterations as the warm up")**: the warm-up stays 300 epochs for pass 2 (λ_child freezes nothing; RL-231: early reshuffle over by 200–300 epochs, slow drift of 1–3 % per 50 epochs afterwards, no sharp break); the freeze epoch of the floor and the ceiling is revisited in their own calibration if they are kept. Correction recorded: the loss comparison running on the pass-1 fits is the **bare comparison** (reported beside the verdict); the stage-0 verdict is read in pass 3; in stage 0 the ghost and alignment vetoes are would-be only.]*

*[2026-11-14, **stage-0 pass 2 — DECIDED (owner: "proposal b - I approve")**: the λ_child rule in pass 2 uses the two-part held-out criterion with rule b, as for K: within the λ values whose existence score (within-class AP, combined) is within one SE of the best λ's, those whose value score (partial Spearman) is more than one SE below the best λ's are removed; the largest remaining λ is chosen, provided seed stability is not worse than at λ = 0. The decided W2 target ("held-out AUC of hidden ties in the 2-tie band") is replaced, as a reported quantity, by the within-class AP of hidden cells whose sparser entity has 1 visible tie (the measurable periphery). **Pending:** meaning of "scale adjusted per loss" (proposal: λ_child = r × data loss ÷ R, r ∈ {0.03, 0.1, 0.3}, from the λ = 0 fits at K*, hold-out group 1; measured: squared error data loss ≈ 0.99, R ≈ 0.52; KL data loss ≈ 1,283–1,383, R ≈ 1.13; 68,755 of 97,850 child hyperedges have a W tie), confirmation of K*, permission for the ≈ 600 pass-2 fits (CSF3).]*

*[2026-11-14, **DECIDED (owner: "I confirm your K* selection")**: pass-2 K* = 20 for squared error and 13 for KL, both approaches (best held-out existence in pass 1; for KL the existence curve is flat from K = 5 to 32 and 13 is best by less than one SE — recorded as a caveat; λ_child is recalibrated per K after stage 0). Owner noted that R is not intuitive; reading aid proposed: R/2 = weighted share of word-similar pairs in different communities when memberships are pure (0–1 scale). Pending: meaning of "scale adjusted per loss" (r proposal) and the r grid.]*

*[2026-11-14, **DECIDED (owner: "I approve your proposal a (proposal and the grid {0.03, 0.1, 0.3}, plus whether to add r = 1 if 0.3 is best)")**: in stage-0 pass 2, λ_child = r × (data loss at λ = 0) ÷ (R at λ = 0), per loss and per approach, from the pass-1 λ = 0 fits at K* (hold-out group 1, mean over 10 seeds); r ∈ {0.03, 0.1, 0.3} (the term's size relative to the data loss at the λ = 0 solution; its share at convergence is lower as R falls). If r = 0.3 is chosen for a loss, r = 1 is fitted for that loss only (≈ 100 fits; the owner is told before submission). Values: squared error λ_child 0.057 / 0.19 / 0.57 (both approaches); KL 37 / 122 / 367 (approach 1), 34 / 113 / 339 (approach 2). Reported beside it: R ÷ 2, described as "weighted share of W ties whose two child hyperedges sit in different communities" (owner 2026-11-14: no new concept name such as "word-similar hyperedge"; say "child hyperedge tied to another in W"). Pass-2 fit code and submission wait for the owner's review of the bare comparison.]*

*[2026-11-15, **DECIDED (owner: "I agree to hold pass 2 submission")**: pass 2 is held (RL-234: the decided W term flattened tied child hyperedges in test fits). **Owner request ("can we test both options a and b independently and separately?")**: test of option A (decided form R, lower strengths) and option B (contrast form R ÷ S, S = mean squared membership difference over all pairs of tied child hyperedges; `terms.WordSimilarityContrast`, test arm, not decided), each against the pass-1 λ = 0 fits with the same seed: same grid r ∈ {0.001, 0.003, 0.01, 0.03, 0.1} for both, approach 1, each loss at K*, hold-out group 1, seeds 1–3, 60 fits on CSF3 (`slurm/w_form_test.sh`), read by `fit/w_form_diagnostics.py`. Found while preparing it (RL-235): 88% of tied child hyperedges lie in one connected component of W, so option B removes the global trivial minimum but a strong term can still make that component nearly uniform.]*

*[2026-11-16, **DECIDED (owner: "I approve adopting B")**: the word-similarity term takes the contrast form R ÷ S (S = mean squared membership difference over all pairs of child hyperedges with a W tie; `terms.WordSimilarityContrast`), replacing R (2026-10-27) from stage-0 pass 2 onwards (A/B test RL-237: at equal r, B predicts better and flattens tied child hyperedges less under both losses). **DECIDED (owner: "I approve a different grid per loss")**: pass-2 r grid squared error {0.003, 0.01, 0.03}, KL {0.03, 0.1, 0.3}; λ_child = r × data loss ÷ (R ÷ S) at λ = 0 (`pass2_lambda_basis_v2.json`); job list regenerated (600 fits). **DECIDED (owner: "I approve flattening in the λ rule: reported only")**: the flattening measures (R, S, largest share of tied and untied child hyperedges, share in the most common main community, communities main for > 1%; `fit/w_form_diagnostics.py`) are reported beside the λ rule, no guard. Owner raised: should r adapt, and should the model become two-step (tie existence, then value) — answered 2026-11-16, pending.]*

*[2026-11-16, **S3 — DECIDED (owner: "I approve your decision on S3. Please record it along with your argumentation")**: S3 (spread ceiling) is **dropped**; excess spread stays a reported diagnostic. Gate 1 (RL-239, `fit/s3_gate1.py`, pass-1 fits at K*, 5 groups × 10 seeds, placed entities) **fails for child hyperedges and articles under both losses and both approaches**, the facets S3 was designed for: squared error 0.3–0.6% of child hyperedges with excess spread beyond their seed variation vs a seed-halves reference of 5.7–8.0%; KL approach 2 4.5% vs 5.1%; KL approach 1 7.9% vs 4.7% (prevalence passes) but those child hyperedges predict their hidden ties better, not worse (AUC +0.024), so the harm part fails; articles 0.0% everywhere. Mean excess spread of placed entities is negative almost everywhere: entities are less spread than their relation mixes, so the smearing S3 was built to cap does not appear. **Recorded finding, not acted on:** KL approach 1 authors pass both parts (16.1% vs 5.4%, mostly authors with 2 ties; AUC −0.018 vs δ 0.016, from author×affiliation hidden ties only). Not tested because the result is marginal, appears in one approach, one loss and one relation, and authors were outside S3's scope; revisited only if KL is chosen. Limits: the halves reference is lenient (conservative prevalence part); per-entity held-out AUC rests on 1–2 hidden ties per entity.]*

*[2026-11-16, **floor — DECIDED (owner: "I agree that on the current stage we can keep the floor inactive")**: the concentration floor stays inactive at this stage; no floor pass; diagnostic (c), the shortfall shares (ω = 0, 1) and the between / within / own spread of shared child hyperedges are reported. Basis (RL-239): with ω = 0, 87–90% (KL) and 96–97% (squared error) of child hyperedges with ≥ 2 articles reach 0.8 × the spread between their articles, mean shortfall 0.01–0.02 bits, only 4–7% placed above 0.9 — shared ideas are already represented as shared; ω = 1 would force ideas to be as mixed as their articles and, under squared error (articles ≈ 3.6–3.8 effective communities, ideas less mixed: a mosaic), enforce a blend, against the owner's decision to measure, not enforce, mosaic vs blend (point f). Substantive finding carried to pass 3 and interpretation as a description: KL gives nearly pure articles bridged by shared ideas; squared error gives mixed articles assembled from less mixed ideas. **Order DECIDED (owner: "make the binary test first")**: binary test before pass 2 — `data.fit_data(binary=True)` (visible tie values set to 1; hidden values keep their weights so held-out value is scored against the real weights), `plan.py binary_test` (6 fits: approach 1, both losses at K*, hold-out group 1, seeds 1–3), `slurm/binary_test.sh`; compared with the pass-1 weighted λ = 0 fits by `fit/w_form_diagnostics.py`. Interpretation (corrected 2026-11-16): it measures the cost of fitting values in existence prediction, and whether a fit blind to values ranks them as well; a large cost with little value return raises the theory question of what the weights are for before any model change.]*
*[2026-11-16, **DECIDED (owner: "I agree with proposal 1")**: no lowest-grid-value rule for squared error in stage-0 pass 2. If r = 0.003 (the lowest squared-error grid value) is chosen, r = 0.001 is not fitted. Reasons: (1) λ = 0 (pass 1) is in the comparison, so the range is closed from below; (2) the λ rule takes the largest λ in the band, so a smaller value changes the choice only if its existence score beats 0.003's by more than one SE; (3) A/B test (RL-237, form B, approach 1, group 1, 3 seeds): r = 0.001 vs λ = 0 existence −0.0001, value +0.0011; r = 0.003 +0.0009, +0.0015; largest share of tied child hyperedges 0.63 / 0.59 vs 0.61 at λ = 0, so below 0.003 the term barely changes the fit. Limit: one hold-out group, 3 seeds. If λ = 0 is chosen, that is a result (the term does not help squared error), not a grid problem. **Terminology (owner):** "edge" is not used for the ends of a grid (it can be read as a tie); the KL rule decided 2026-11-14 (fit r = 1 if r = 0.3 is chosen) is the **highest-grid-value rule**. Owner asked why the λ rule takes the largest rather than the smallest λ in the band: answered 2026-11-16 (record 2026-10-29: one-SE rule as glmnet lambda.1se; held-out ties cannot test child hyperedges with one article tie, which the term is for), no change requested so far.]*
*[2026-11-16, **bare graded cross-domain swap — DECIDED (owner: "I approve running now alongside the phpase 2 so once we are on the same page about the details you can construct the code")**: the bare swap (decided 2026-11-09: p ∈ {0.25, 0.5, 0.75, 1}, p = 0 = pass 1, each loss at K*, both approaches, hold-out group 1, 10 seeds, own swap per seed, ≈ 160 fits) runs alongside pass 2; code is written once the open details are settled. **DECIDED (owner: "I approve your psoposal for counting per fit")**: under the swap, mono-domain communities are counted per fit and averaged over the 10 seeds (each seed fits differently swapped data, so communities cannot be matched across seeds and the "majority of seeds" step does not apply); p = 0 (pass-1 fits, group 1, same 10 seeds) is counted the same way. **Open:** the threshold for "present in both domains" (proposed P_k ≥ 0.1 in both), adding the median presence in the weaker domain, and the interpretation rule including the intermediate p. Pass-1 basis: RL-242.]*
*[2026-11-16, **swap interpretation rule — DECIDED (owner: "I accept the 3-stage interpretation process. But please check your reasoning once more")**: (1) effect = p = 1 vs p = 0 beyond the noise margin; (2) consistency = the measure moves in one direction over p = 0, 0.25, 0.5, 0.75, 1 with no step reversing beyond the margin; (3) shape reported, not used to decide. The re-check found four points (presented 2026-11-16, pending): the margin must include the swap's own variation (RMS of the half-split margins at p and at p = 0); step 2 is a consistency check, not the evidence of cause (the swap is the only difference between p and p = 0, so step 1 already carries the cause); which measures give the verdict; "no change" has explanations other than the loss producing heterogeneity (link kept through social-degree bands; fixed K). **Auto-accepted reporting (owner: "you can add median presence in the weaker domain")**: per fit, median over communities of min(P_k(social), P_k(semantic)).]*
*[2026-11-16, **swap details — DECIDED (owner: "I approve your proposal with the threshold for presence" / "I approve your corrections a-d" / "You can run the csf code")**: (1) a community is present in both domains if P_k ≥ 0.1 in both (the "nearly absent" line of the mono-domain rule); mixed share = sum of the tie-weight shares (half credit, mean over relation matrices) of those communities; the 0.5 version reported. Auto-accepted reporting: median ratio of weaker to stronger domain presence (size-free). (2) Corrections: (a) margin for comparing two p = √((δ_p² + δ_q²)/2), δ from 199 seed halvings; (b) the verdict comes from step 1, a reversal is flagged and makes the curve ambiguous only if the effect is below 2δ; (c) verdict measures: mono-domain count, mixed share at 0.1, weaker-domain median (only if the ratio also falls), ratio; an effect if one moves beyond δ in the expected direction and passes step 2, none beyond δ the other way; (d) "no change" is read as "presence cannot show that heterogeneity follows the data", not as proof that the loss produces it; follow-ups (single band at p = 1; larger K) only with owner permission. Diagnostics for explanation 1 (link kept through the degree bands) vs 2 (fixed K), auto-accepted: article overlap of the communities reconstructing an article's social and semantic ties; band link (Cramér's V of social-degree band vs main semantic community above shuffle). Code and job: RL-243.]*
*[2026-11-16, **pass-2 follow-ups — DECIDED**: (1) owner: "I agree to keep the largest λ rule" — the λ rule keeps taking the largest remaining λ (not the smallest). (2) Owner: "I approve the KL r = 1 extension; prepare the job" — the highest-grid-value rule fired for KL (r = 0.3 chosen, RL-244); r = 1 fitted (RL-245, submitted by the owner). (3) Owner: "I approve your proposal b for the values of r" — squared error also chose its highest grid value (r = 0.03) though no rule was decided for it; r = 0.1 is fitted for squared error (100 fits, RL-246); if r = 0.1 qualifies the rule chooses it (flattening reported only). **Raised by the owner, answered 2026-11-16, pending:** is 0.03 → 0.1 too large a step (0.05 and other values in between are not fitted)? Answer given: the grid is log-spaced (each step × ≈ 3.2; 0.055 is the geometric midpoint), as regularisation grids usually are (e.g. scikit-learn LogisticRegressionCV: "a grid of Cs values are chosen in a logarithmic scale"); in pass 2, adjacent squared-error grid values differ by about one SE in value and well within one SE in existence, so a midpoint would differ from each by about half an SE; λ_child is recalibrated per K for the chosen loss in the λ-calibration stage, which can use finer steps; proposal (pending): no midpoint in stage 0, finer steps around the stage-0 choice in λ calibration. Open: what happens if r = 0.1 (squared error) or r = 1 (KL) is chosen again at the highest grid value.]*
*[2026-11-17, **DECIDED (owner: "I agree with option a: 0.1 only, no in-between value in stage 0; finer steps in λ calibration")**: no r between grid values is fitted in stage 0 (squared error: only r = 0.1 is added); the λ-calibration grid uses finer steps around the stage-0 choice. **Clarified (owner asked what "relative to the data loss at the start" means):** r is defined on the fitted λ = 0 solution (pass 1, K*, hold-out group 1, mean of 10 seeds): λ_child = r × data loss ÷ (R ÷ S), both measured there, so the term evaluated on that solution equals r × the data loss; data loss = Σ_r w_r × loss over the cells used for fitting (visible ties and empty cells, hidden cells excluded). With the term on, R ÷ S falls, so at convergence the term is far smaller (squared error r = 0.03: 0.07% of the data loss; KL r = 1: 2.9%). **Presented 2026-11-17, pending:** (Q2) what happens when the highest grid value is chosen again — KL r = 1 is chosen in both approaches (RL-247); options: stop and carry the open limit to λ calibration (proposed), continue the highest-grid-value rule, add a cost criterion; (Q3) interpretation of "stability not worse than at λ = 0" — options: any drop, one SE of λ = 0 (proposed; as C1 2026-11-06 and the band/value guard), paired per group, practical margin; Track A and B both (proposed) or B only.]*
*[2026-11-17, **DECIDED (owner: "I agree with the proposal ii")**: in the λ rule, "stability not worse than at λ = 0" = the stability gate does not start failing where λ = 0 passes it, and Track A / Track B (chance-adjusted, mean over hold-out groups) are not below λ = 0's by more than one SE of λ = 0 (reference SE, the convention of the band, the value guard and C1); the proposal applied it to both tracks, as the gate does (owner's words name (ii) only). Reported, not used: paired per-group differences and the number of groups lower (auto-accepted). Rejected interpretations: any drop; paired; fixed practical margin. **Owner's principle (2026-11-17, recorded as stated):** "The data we input reflect both the reality (what is related to what) and our assumptions (weighting and regularisation). Whereas the model should aim to reproduce the reality, the reproduction of our assumptions ideally should depend on whether they are correct." Owner asked what "carrying the open limit to λ calibration" means and which λ — answered 2026-11-17; Q2 (highest grid value chosen again) still pending.]*
*[2026-11-17, **DECIDED (owner: "I approve your proposal A establishing lamda child upper limit in the calibration")**: stage 0 stops at the highest fitted r (KL r = 1; squared error r = 0.1 if it is chosen when its fits return); the record states the rule's choice as "r = 1 or higher" for KL. λ calibration (λ_child per coarse K under the chosen loss) establishes the upper limit: if KL is the chosen loss, its λ_child grid extends above r = 1 until the top value is no longer chosen, with finer steps (decision 2026-11-17, option a); if squared error is chosen and r = 0.1 was its top, the same applies above 0.1. **Owner's clarification of the principle (2026-11-17):** W is the substitute for a relational child × child matrix (in 13v9.4 the atom × child matrix put child hyperedges with shared words together); its ties (shared words) are observed in the data. The principle concerns the **weighting schemes** — tie weights result from our assumptions on how the ties work — not the ties themselves. The assistant's framing of the term as "an assumption" and of flattening as "the assumption itself" is withdrawn, and the shuffled-W comparison is not proposed further.]*
*[2026-11-17, **pass 2 complete (RL-250)**: by the decided λ rule, squared error r = 0.03 (r = 0.1 falls outside the existence band in both approaches, lower in all 5 hold-out groups) and KL r = 1 (highest fitted value; upper limit established in λ calibration, decided 2026-11-17). These are the λ_child values for pass 3.]*
*[2026-11-17, **Owner on the swap and mono-domain results (recorded as stated):** (2.2) "It is very challenging to find a theoretical explanation why would a group of scientists who wrote some articles use parental hyepredges without using child hyperedges nested in them. So the cause is likely in the model or in the input data weighting procedures." Requested: check whether other facets show a similar dominance and whether such fits are concentrated (K or other parameters) or dispersed → RL-253 (parents without children never occur by presence; other detachments common, rise with K, do not recur across seeds; caused by off-diagonal links; semantic link structure set by the start). (2.3) The swap removes no relation; owner's view: "if we reshuffle child*article ties, with the same density and distributions kept, we still should have heterogenous communities, jsut with different co-occurences." (5.2) "I actually do not object testing in parallel different options" → swap follow-ups (i) and (ii) prepared, RL-254. Response to mono-domain communities (A) not yet answered.]*
*[2026-11-17, **Owner (recorded as stated):** (2.2a) "imperfect affiliation or journal presence may be somewhat a true positive result, if the community contains article with no journals identified or authors with no affiliation known" → checked, RL-255: not the explanation at this level (missing-data shares equal in detached and other communities). (2.2b) "I would consider such a high share of 1 improbable" for the off-diagonal share; asked for an explanation and tests, and why article×journal differs between losses → RL-255: KL ≈ labelling of single-relation facets (organisations, journals, parents: community numbers not fixed by the loss); squared error genuine spread (≈ 3–5 partner communities). Owner attempted to submit the swap follow-ups (RL-254).]*
*[2026-11-17, **diagonal-start test prepared (owner: "Please prepare the code and document the expected outcomes so we could compare the results with them")**: social core matrices started diagonal, everything else as pass 1 at K*, group 1, 10 seeds (40 fits; RL-257). Design, proposed interpretation rule (paired by seed, 2 SE; partner midpoint rule) and expected outcomes 1–4 with consequences for O1/O3, the start and the order of work: `plans/ticket107_start_test.md`. Interpretation rule pending the owner's confirmation. Swap follow-ups submitted by the owner (job 24848752, RL-256).]*
*[2026-11-17, **DECIDED (owner: "I approve the 2se rule")**: in the diagonal-start test a paired difference (diagonal − reference, by seed) counts as better / worse only beyond 2 SE of the paired differences (1 SE would flag ≈ 17% of no-effect comparisons per measure on the "worse" side, ≈ 43% for at least one of the three fit measures). Pending: the "near one partner" line (midpoint rule vs alternatives). **DECIDED (owner: "I approve the renumbering")**: after each fit, every facet's community numbering is aligned to the articles' (one-to-one matching on tie weight through the relation chain; loss, held-out scores and fits unchanged; read-time, saved fits not modified); measurements that combine facets by community number are reported under the aligned numbering, with the fitted numbering beside it. Owner's follow-up questions (what causes the problem; relation to the Hungarian relabelling of early chunk-13 versions) answered 2026-11-17; details of the alignment rule (always align vs only when the match is confident) put to the owner.]*
*[2026-11-17, **DECIDED (owner: "I agree with proposal a for renumbering the communities")**: alignment is always applied (option a: best one-to-one match, match strength reported beside every measurement), not only when the match is confident (option b, the chunk13v9 practice). Implemented as `fit/align.py` (RL-260). Owner asked for an Explanations section in GLOSSARY.md (E1–E4 added) and asked whether the attribution of reconstructed tie weight to community pairs uses domain / facet / other weights — answered (GLOSSARY E1: indirectly through the fit, not directly). The glossary term for the matrices called "link matrices" in recent replies is **core matrix**.]*
*[2026-11-18, **owner's statement on the diagonal assumption (R-A), not yet a decision**: "As regards the diagonal --> off diagonal test for social entities, it makes sense to run it. As regards the assumptions, I'd correct you that we demand higher main diagonal score for the anchor matrices (child*article) which makes the community socio-semantic. For the rest I would consider relaxing the assumption and requiring that main diagonal > any off diagonal value. However, if the data contains true positive communities with diverce practices (e.g. there is an ongoing split in a community which manifests in publishing in different journals or a community starts emerging, yet people still go from different universities and yet rarely collaborate with each other)." Owner asked whether this changes the diagonal-start test design. Reference values of the relaxed rule on pass 1: RUN_LOG RL-264. Proposed revision of the test's interpretation rule put to the owner (replaces the pending midpoint line). Also (owner, same message): the glossary is not a source of ground truth; findings, tickets, memory and code may be more reliable.]*
*[2026-11-18, **diagonal-start test interpretation rule revised — DECIDED (owner: "I approve your revised reading substituting the midpoint line; importantly for child*article we should still have >0.5 for within community main diagonal")**: (1) every relation except child×article: community k meets the rule if part(k,k) exceeds every other cell of its row and of its column (owner: "I agree that both, but I think it is interesting to study cases when row or column is not beaten" — failures saved with their main partners and read for recurrence across seeds); (2) child×article: > 0.5 within the community diagonal, as a guard — **unit pending** (per fit: within share > 0.5; or per community: own-numbered cell > half of the community's tie weight); (3) **article×article included under both losses**. Owner: "You made an error. Article*article is not citations. It is about sharing coauthors in the approach where cauthors lack the individual facet. If you still propose reporting but not applying, please justify. If something does not work under one loss, it imho is not an excuse not to test under another loss." The assistant's proposal to report it without applying the rule is withdrawn: it rested on a wrong description (citations) and on an earlier phrase ("its off-diagonal part is structure", RL-260), which was never an owner decision and only meant that the relation has no second facet to renumber. Midpoint line withdrawn. Plan: `plans/ticket107_start_test.md` §4–5; RUN_LOG RL-265.]*


*[2026-11-18, **child×article requirement per community — DECIDED (owner: "I think we should seek to have 0.5 per community. Otherwise the community becomes of low quality - its seantics is not consistent with its social components, so semantics no longer sufficiently belongs to articles the community is associated with")**: in child×article every community's own-numbered cell of the parts table must exceed half of its child×article tie weight (children side and articles side). Applied as the anchor guard of the diagonal-start test (every community, every converged fit of the arm). Measured on all pass-1 fits (RL-266): squared error meets it in no fit at any K (failing communities at K* 20: median 8, 0.15–0.16 of the tie weight); KL in every fit up to K = 20, in 68–76 % of fits at K = 32. **Open, put to the owner:** whether the requirement also becomes a veto in K choice and in the pass-3 loss choice (counting rule as for the other vetoes), or remains a measurement.]*
*[2026-11-18, **child×article requirement — how it is counted, DECIDED (owner: "I agree with your suggestion")**: (1) per community, as decided; (2) across seeds and hold-out groups by the existing counting rule (2026-11-09; provisional fraction 0.2), no picking of seeds that pass (choosing among restarts only by the training loss is standard, e.g. scikit-learn KMeans n_init: "The final results is the best output of n_init consecutive runs in terms of inertia"; picking by a property outside the loss would describe the selection, not the model; hold-out groups are averaged, never picked); (3) any tolerance inside a fit (e.g. a maximum share of the fit's child×article tie weight in failing communities) is decided after the diagonal-start test is read. Whether the requirement becomes a veto in K / loss choice: still open, after the start test. Failing communities are not ghosts (RL-267).]*
*[2026-11-18, **owner after the start test (recorded as stated; not yet decisions except (1))**: (0) "Based on the evidence I observed this week I become inclined to use KL as the loss and do not use squared error. Do you think it is too ealry to decide or the evidence is sufficient?" (1) **DECIDED:** "I don;t think we need to contibut the 17 unconverged fits" — the squared-error diagonal-start fits are not continued; the supplementary measurement stands. (2) "as regards the diagonal start for KL I am inclined to approve it. However, I am concerned that the diagonal start may overconcentrate social entities with the median over fits rising up to 1 for all relations. I wonder if we can check to which extent such a strong within-community closure is consistent with the observed data" → closure check RL-270 (consistent except article×article). (3) asked for an elaboration of the proposed swap measure (which people group with which ideas). Checked for (0): RL-270 (λ_child does not repair squared error on the child×article requirement).]*
*[2026-11-18, **LOSS — DECIDED: KL (β = 1); the stage-0 loss rule is overridden** (owner: "I agree with overrtiding the loss selection. Indeed we should specify that child*article rule as one of the most important. The 0.03-0.07 drop in value prediction appears to be tolerable, especially given that values more often reflect our assumptions/interpretations of fats rather than facts alone."). Basis: squared error fails the child×article requirement (> 0.5 per community) in every pass-1 fit at every K and every pass-2 fit at every λ_child (RL-266, RL-270), KL passes in every fit up to K = 20; squared error's stability advantage in the bare comparison (RL-232) came from the fitted numbering (RL-263); squared error mixes domains only through spread and separates them from a diagonal start (RL-269). Accepted cost: squared error's better held-out value (partial Spearman, child×article / child×parent) by 0.03–0.07 at every K (RL-232). **The child×article requirement is one of the most important rules** (its status as a veto in K choice and the tolerance inside a fit are still to settle). Pass 3 is no longer a loss comparison; its role (K / λ_child under KL) is to be settled.]*
*[2026-11-18, **START — DECIDED: diagonal start for the core matrices under KL** (owner: "I approve your suggestion ... approve the diagonal start, and report the article×article ratio as a standing reading"). Standing measurement: the closure ratio of article×article (reconstructed ÷ observed tie weight crossing main-community boundaries; 0.41 in the start test, RL-270). Open (joint discussion): whether article×article keeps a random start; whether the stage-0 KL fits are redone under the new start.]*
*[2026-11-18, **owner proposals, not yet decided**: (a) a robustness check with an alternative, log-type weighting ("inspired by how scientists treat distributions following the power law: by using logs or log+1 ... more frequent entities are still more frequent but they no longer stand out that much"); no code yet. (b) "Should we continue using the main communities or we better focus on more tailored measures accounting for the similarity in community distribution (e.g. spearman rank ..., or cosine or jaccard ...)" — main communities may suit within/between counts but be insufficient for other purposes; no recount yet.]*
*[2026-11-18, **owner on weighting (recorded as stated)**: "I was actually thinking of substituting the idf with log - not adding it"; asked why the per-tie factor log(1 + d) ÷ d has the ÷ d, and for a reflection on the soundness of fitting several weighting schemes. Computed: RL-271 (log-degree on child hyperedges would put 80 % of child×article weight on hyperedges in one article). Related open question: CLAUDE.md §4.21 "idf vs. shared meaning" (candidates: no idf, the current form, a df floor or a bell-shaped weight). **Recorded at the owner's request:** preferred measures on membership distributions (GLOSSARY section of that name).]*
*[2026-11-18, **weighting — DECIDED** (owner: "I agree with keeping idf for semantics; and adding the social log-damping arm to stage 1. We though should be careful to avoid overlapping of log damping with other potential mechanisms."): (1) child hyperedges keep idf (log damping rejected for the semantic side: it would put 80 % of child×article weight on hyperedges in one article, RL-271); (2) **stage 1 gets a social log-damping arm**: each tie of an undamped social entity × log(1 + d) ÷ d (d = the entity's number of ties), so the entity's total tie weight grows as log(1 + d). **Overlap to avoid (owner's caution; to be fixed when the arm is specified):** only sides with no entity-level damping now — journals (article×journal columns), organisations (affiliation columns; rows are already scaled to norm 1), authors' number of articles (author×article rows; 1/√ team size already damps the article side); article×article (already (s_A s_B)^¼) and every semantic relation excluded; the arm is run at the main journal setting, not crossed with the stage-1 journal arms (J1 / J3a / J3b also change the journals' weight); the whole-relation normalisation is unchanged, so the arm changes weights within relations only.]*
*[2026-11-18, **GPT triangulation of the social log-damping arm reviewed** (RL-272). Proposed amendments to the arm, for the owner: (a) after damping, rescale each damped relation so its total visible mass equals the undamped relation's (keeps its weight in the KL loss; Frobenius scaling alone lowers it by up to 29 %); (b) d counted per fold on visible ties; (c) report the entity totals after the transform by degree band (and, for author×article, by team-size band); (d) choice of d: number of ties (simple, compounds with existing weights) or the entity's current total weight (exact log of the total, needs a reference unit). Correction recorded: the L2 row scaling of the affiliation relations is on persons / articles, not organisations.]*
*[2026-11-18, **log-damping arm — owner's answers after the GPT review of mass restoration (RL-273)**: (1) **d = the entity's number of visible ties in the fold — DECIDED** (owner: "n of ties"). (2) Wording **approved provisionally, to revisit after the equivalence test** (owner: "I approve but better to revisit after the test"): "the arm holds each relation's total visible mass fixed, so its overall scale in the KL loss is unchanged; how the mass is spread across entities, and the relation's realised loss, may change." (3) Owner asked to **check first that rescaling the data and multiplying w_r act the same way**, and to **measure the positivity floor, Adam's ε and other fixed-size settings instead of relying on expectations** — test proposed, awaiting permission (no code yet). (4) Entity-total diagnostic (amendment c) — cheap reporting, accepted under the reporting rule. (5) Held-out: the decided score's existence part ranks predictions only and its value part covers child×article and child×parent only, so the hidden social tie values enter only the older error measurements (L2.6); proposed: transform hidden ties as the visible ones (factor from visible d; d = 0 read as 1).]*

*[2026-11-19, **model class — DECIDED (owner)**: core matrices must allow links between different communities (option ii; owner: "communities entity i from community k can be linked to entity j from community l. A person mostly attributed to community k can coauthor with an author mostly attribtued to community l. Together they can use semantics from different communities and publish in journals with different community affiliation, etc. So I think option ii is the correct interpretation of my theoretical assumptions."). Context: under KL every core matrix ends exactly diagonal with the diagonal social start, and the semantic ones with either start (RL-275). **Article×article start (owner):** "given theoretical assumptions we should have the off-diagonal start for article*article", subject to two checks: (1b1) the other relation matrices do not have the same problem; (1b2) the start of the other matrices does not worsen article×article's reconstruction accuracy more than it improves theirs (first measurement, RL-276). Owner asked why stage 0 passes 1–2 would need redoing rather than proceeding to pass 3.]*

*[2026-11-19, **stage 0 — DECIDED (owner: "I agree with going to pass 3 without rerunning passes 1 and 2")**: passes 1–2 are not redone under the new start; pass 3 re-chooses K and the word-similarity term strength under the final start over a grid narrowed by passes 1–2 (extended if the new K* falls at the grid's end). The start must be settled first. Blurring check of the 1b1 caveat: RL-277.]*

*[2026-11-19, **start test 2 — DECIDED design (owner: "I agree with S1–S3; test 3 levels, 5% 10 and 20%")**: S1 article×article random start (approach 2); S2 social cores with off-diagonal cells at 5 / 10 / 20 % of the diagonal; S3 as S2 plus the semantic cores; KL, K 13, group 1, 10 seeds; 130 fits. Plan, measurements and expected outcomes: `plans/ticket107_start_test2.md`; the rule for choosing the start (§5 there) is a proposal for the owner to confirm when reading. RL-278.]*

*[2026-11-19, **damping test read (RL-279) — owner: "I agree with your interpretation"**: mass restoration in the data (implementation A) acts as the intended relation-weight correction (measured equivalent to B); the damping arm runs from the ordinary start, the same as its undamped reference. Final status of the provisional wording not yet stated by the owner.]*

*[2026-11-19, **social log-damping arm — implementation and stage DECIDED** (owner: "I agree with you so you can document the decided implementation and on which stage it will be used"; RL-272–RL-274, RL-279).
**Role.** Robustness arm, not the main setting. Main setting = undamped values (idf, 1/√ team size, row scaling as decided). Question the arm answers: do frequent social entities (large journals, large organisations, prolific authors) drive the communities?
**Stage.** Stage 1, beside the J arms, at the main journal setting, not crossed with J1 / J3a / J3b. Run under the start chosen by start test 2, from the same start as its undamped reference (ordinary start, not scaled by q), with the stage's seeds and hold-out groups; read as damped vs undamped.
**Implementation (A, mass restoration in the data; `data.damp_values`, `fit_data(log_damping="data")`, job arm key `{"log_damping": "data"}`).** Damped sides only: authors in author×article (rows), organisations in author×affiliation and article×affiliation (columns), journals in article×journal (columns); article×article and every semantic relation untouched. Per hold-out fold: (1) build the relation as now and record M_ref = visible mass after its Frobenius scaling; (2) multiply every tie of an entity on the damped side by log(1 + d) / d, d = the entity's number of VISIBLE ties in that fold (owner: "n of ties"; an entity whose ties are all hidden is read as d = 1); hidden ties get the same factor; (3) Frobenius-scale the damped relation and multiply it by q = M_ref / its visible mass, so its visible mass equals M_ref (Frobenius norm ≠ 1, intended). Relation weights w_r and the loss code unchanged.
**Evidence.** Under KL the loss on a relational matrix scales with the matrix's mass, so (3) keeps each relation's weight; measured equivalent to multiplying w_r by q (RL-279: total loss 5e-6 relative, ≤ 0.6 % of seed spread; rules identical; memberships ≥ 0.998). B (weight implementation) is kept in code as a yardstick only.
**Recheck condition.** Repeat the matched A-vs-B comparison on a few seeds if penalty terms that read article / author / organisation / journal memberships are switched on with the arm, or at full scale if q is much larger than 1.4 (RL-279 discussion).
**Entity-total diagnostic** (RL-274) reported with the arm.
Wording of the arm's description ("holds each relation's total visible mass fixed, so its overall scale in the KL loss is unchanged; how the mass is spread across entities, and the relation's realised loss, may change"): provisional, owner to confirm.]*
*[2026-11-22, **log-damping arm wording — FINAL** (owner: "I confirm the wording with your added clause"): "The arm holds each relation's total visible mass fixed, so its overall scale in the KL loss is unchanged; how the mass is spread across entities, and the relation's realised loss, may change — relative to the same relation undamped, under whichever relation scaling the main setting uses." RL-342.]*
*[2026-11-22, **item (l) — entity criterion REVISED: coverage rule** (owner: "I approve B with c = 0.5"), after RL-343/344: under KL no entity has a near-floor factor row, and the placed rule excluded mostly tie-rich, spread entities (parents up to half, articles about a third) rather than weakly engaged ones. An entity counts if its **coverage** (reconstructed ÷ observed tie mass over its fitted cells, weighted over its relations) is ≥ **c = 0.5**; sensitivity 0.25 / 0.75. Same uses as l2 (Track A, ghost veto, alignment veto, sufficient members, membership-mean view, excess-spread diagnostic); members for q / m among covered entities. Placed rule kept as a reported measurement. RL-345.]*
*[2026-11-23, **item (l) — membership quality as measurements, not as a filter: option (a) DECIDED** (owner: "I approve option a, prepare the readings to avoid this self-circularity problem you raised"). Coverage (c = 0.5) stays the only entity filter. Beside it, reported per entity and per facet, for interpretation (inspection, text check), not to exclude: (i) how stable each entity's membership is across seeds; (ii) placement: whether its memberships, through the core, reproduce its own ties better than the degree-only reference. The measurements must avoid the circularity of the placed rule (its seed-SD margin pre-selected entities whose reproduction varied little across seeds, which also tend to have stable memberships, so Track A over placed entities was partly raised by the selection). Owner also asked to look to the literature for solutions. Design of the measurements: RL-351.]*

*[2026-11-19, **start test 2 read (RL-280) — DECIDED (owner)**:
(1) **Diagonal core matrices accepted as the data's answer under KL** (owner: "I think fully diagonal core tensor matrix makes sense. Because otherwise, it is quite difficult to intepret the offdiagonal itneractions. Under soft partition it is unclear how to understant that e.g. idialtypical authors from community k contribute in writing of idealtypical articles in commyunity l9. I think that as long as non-near zero offdiagonal values are still not prohibited by the method we can say that this is fine."). Refines the model-class decision of 2026-11-19 (option ii): links between communities are allowed by the method, not imposed; the data decide. The condition holds now: no penalty or constraint on off-diagonal cells (only the positivity floor 1e-7, which every cell has); random starts keep off-diagonal weight (pass 1: article×article 0.41, article×journal 0.24–0.31); article×journal keeps 0.2–2.6 % from the 20 % start; at the diagonal optimum no floor cell has a negative gradient (RL-275), so the data, not the clamp, hold them down. To keep it true: no off-diagonal penalty (O3) — O1 follows unless the owner decides otherwise; off-diagonal share per relation becomes a standing measurement beside the closure ratio and co-membership on crossing ties.
(2) **Article×article: no random start** (owner: "I approve your conclusion"): S1 lifts its closure ratio to 0.66 but worsens its own loss (+4.3, SE 1.3), child×article and article×affiliation, and held-out value.
(3) **Start = S3 at 10 %** (owner: "if 10% is better than we can choose S3 under 10%"): hybrid NNDSVD start, social cores diagonal (`init.diagonal_social_links`), then every core matrix — social and semantic — with off-diagonal cells at 10 % of √(d_k d_l), rescaled to keep each relation's starting reconstruction size (`init.offdiagonal_start(level=0.1, semantic=True)`; job keys `social_link_start: "diagonal"`, `offdiag_level: 0.1`, `offdiag_semantic: true`). Chosen by the proposed rule: S3 5 % and 10 % tied on training loss (within 2 SE), tie-break by closure ratios and stability → 10 %. Applies to pass 3 and all later stages, including the stage-1 log-damping arm and its reference.]*

*[2026-11-19, **O1 DECIDED (owner: "I think under KL O1 is indeed preffered")**: no off-diagonal penalty term (O3 not built into the fits). Follows from the acceptance of diagonal cores with off-diagonal links allowed, not imposed (entry above).]*

*[2026-11-19, **child×article requirement — tolerance and role DECIDED (owner: "I choose T1 + V1")**: T1 — a fit fails if any community's own cell holds no more than half of its child×article tie weight on either side; V1 — veto in K choice, counted by the decided counting rule (provisional fraction 0.2); in stage 0, pass 3 included, reported as a would-be veto (step-11 decision 2026-11-09), acting in stage 2's K protocol. Evidence: under KL the requirement can fail only when off-diagonal links appear in child×article; at K = 32 (pass 1) they form a catch-all community of generic scholarly vocabulary and a few very large journals (RL-281–RL-283); T1 does not depend on the idf weighting, whereas a weight-share tolerance would (2.8–2.9 % weighted vs 4.6–5.1 % raw). The generic-vocabulary community is reported as a finding at every K where it appears. Raised, not decided: whether generic single-atom hyperedges belong in the child facet (build question).]*

*[2026-11-19, **generic child hyperedges — study approved and first classification decision** (owner: "I approve all 3 points": inventory and classification; role in the existing fits; robustness arm only if they matter). Classification (draft rule `fit/generic_hyperedges.py`, review list `plans/ticket107_generic_hyperedges_review.md`): **DECIDED** — the draft "ambiguous" words (train, fine_tune, predict, classify, detect, simulate, prompt, generate, model, performance, task, dataset …) are substantive (owner: "they are endemic to the computational or model building/using articles but they denote substantive actions carried by authors or someone they cite"). Genre (G) and focal (F) lists still under the owner's review. Findings: RL-284–RL-286 (genre hyperedges spread evenly over communities, roughly double the semantic similarity between communities, and supply 44 % of the hidden child×article ties of the held-out score, whose variation across K follows them).]*

*[2026-11-19, **generic child hyperedges — focal hyperedges DECIDED substantive** (owner: "I agree to keep focal words cubstantive"). Review list rebuilt (G 213 / S 59 of the hyperedges used by ≥ 50 articles; 23 genre rows flagged borderline); the owner reviews it next (RL-287).]*

*[2026-11-19, **generic child hyperedges — owner's review of the genre list applied** (commit 95b51e2: 91 genre rows marked S, the 23 borderline rows among them; the owner kept the substantive table unchanged). G now 1,046 hyperedges / 13.1 % of ties / 8.8 % of weighted values; findings of RL-285 hold with smaller magnitudes (RL-288). Open: five two-atom rows marked S whose single word stays genre (be select, be provide, can provide, be observe, future study) — row-level overrides for now, to confirm. **Raised by the owner, not decided: atom type in the identity** — the same word as predicate and as concept (use/P, use/C) is two child hyperedges and two words of W (decided 2026-10-13, §1). Measured without fits (RL-288): 12 % of ties are on words with several typed forms, but merging them would add 1.3 % of ties to the main form and 1.0 % more article pairs sharing a substantive hyperedge; a type-blind genre rule changes 0.2 % of ties.]*

*[2026-11-19, **genre list FINAL and atom types DECIDED** (owner: "move those words to S as well and I agree to keep words with different graphbrain-based roles as distinct entitied"): provide/P, select/P, observe/P, study/C are substantive; the same word under different atom types (P / C / M) stays distinct entities — the identity rule of §1 (2026-10-13) is confirmed, and the genre rule applies per typed word. Final: G 953 hyperedges / 12.1 % of ties / 8.2 % of weighted values (`plans/ticket107_generic_hyperedges_final.md`, RL-289). Next: R2 (keep genre, robustness arm without it, report the substantive-only held-out score) vs R3 (remove genre hyperedges in the build), owner to decide before pass 3.]*

*[2026-11-19, **with and without genre — DECIDED: two separate full studies** (owner: "I think it is better to have with and without genre analysis to be separate full-fledge studies. whatever is tried on one should be tried and tested on another."). Study A: the current build; study B: the build without the 953 genre hyperedges (RL-289). Replaces R2/R3. Open (RL-290): which completed stage-0 runs are repeated on B; B's build rules for parents, W and emptied units; whether A and B may choose different K / λ_child / start, and how they are compared.]*

*[2026-11-19, **study B stage 0 — DECIDED: repeat the KL runs** (owner: "I approve repeating the KL runs"): pass 1 KL (+ K = 32), pass 2 KL (+ r = 1), swap and follow-ups, diagonal-start test (KL), damping test, start test 2 — ≈ 1,430 fits; squared-error runs not repeated (RL-291).]*

*[2026-11-19, **study B build rules — DECIDED** (owner: "I approve your proposal"): the same builder and rules with the 953 genre hyperedges left out of the input (as nested children and as cousins); parent identities recomputed from the surviving children (618 parents merge into 174; e.g. 88 "<genre verb> + llm" parents become "llm"); W rebuilt on study B's hyperedges; all weights recomputed by the existing formulas; social matrices identical to A. Built (`psych_trial_v3_nogenre`, RL-293). Hold-out draw for B: next question.]*

*[2026-11-19, **study B hold-out — DECIDED: fresh draw** (owner: "I think more rigorous will be to have a fresh sampling"): drawn on B's build with the same procedure and seed (107), not inherited from A; held-out comparisons between A and B include draw variation (RL-294).]*

*[2026-11-19, **A vs B comparison — DECIDED: C3** (owner: "I approve C3"): each study chooses its own K and λ_child by the same rules (main result) and is also fitted at the other study's choice (fixed-setting comparison); communities compared through the shared entities (articles, authors, organisations, journals), e.g. by co-membership. Pass 3 = one protocol for both studies; its K grid covers both studies' chosen K (top-ups when the other study's choice is known). RL-295.]*

*[2026-11-19, **pass 3 K grid — DECIDED** (owner: "I approve your K grid proposal"): K ∈ {5, 8, 13, 20}, both approaches, both studies; K = 32 only if K = 20 comes out best; the other study's chosen K added as a top-up (C3). RL-296.]*

*[2026-11-19, **pass 3 λ_child — DECIDED** (owner: "I think its better to fit option b with 3 values and occupy more cores/spend a bit more time now than discovering that we got into an unlikely case where fitting all three whould have been the best option"): r ∈ {0, 0.3, 1} at every K; λ_child = r × basis, the basis (data loss ÷ (R ÷ S) on the λ = 0 solution, hold-out group 1, mean of 10 seeds) taken per K and approach from pass 1 (the start moves it by ≤ 0.3 %, RL-297). 1,200 fits per study. RL-298.]*

*[2026-11-20, **study B repeats at K 13 — DECIDED** (owner: "I approve option a, K 13 for both approaches"): B's repeats of A's KL runs run at K 13 in both approaches, as in A (B pass 1: approach 1 best K 20 by 0.0001 over 13, a tie; RL-303/304).]*

*[2026-11-20, **K protocol — DECIDED: option (b)** (owner: "I approve option b"), after pass 3 (study A) showed held-out existence flat over K 5–20 (paired differences within noise) while held-out value falls with K by 3–9 SE, so rule b's value guard alone picked the smallest K: existence defines the band; value is reported but removes no K; every band K passing the gate and vetoes is a candidate; inspection and the text check choose among them (the 2026-11-03/09 protocol). Replaces the value-guard part of rule b (2026-11-13) for K; the λ rule over r is unchanged. Pass 3 study A candidates: approach 1 K {5, 8, 13, 20}, approach 2 K {5, 8, 13} (K 3 extension running). RL-309. **Scope (owner 2026-11-20): "Yes, it applies to stage 2 too".** RL-310.]*

*[2026-11-20, **owner's question, raised (not decided): a search K grid** — "a grid of K = 3 5 7 and then if 3-5 better then 7 check 4 and if 5 and 7 better than 3 also check 6 and thereby select the best K". Assistant's interpretation: a search for a peak needs differences beyond noise; in pass 3 existence is flat over K 5–20 and value falls monotonically, so the search would follow noise or always go to the smallest K; under option (b) the choice is a band plus inspection, not one best score. Proposed for stage 2's design (to decide then): use the idea to locate the band's edges (bisect where existence drops by more than one SE) instead of filling every integer inside a flat band; interior K for inspection only. Pass 3's K = 3 extension (decided grid-end rule) keeps running.]*

*[2026-11-21, **no K = 32 in stage 0 — DECIDED** (owner: "I agree with recomendation 3"): study B's pass 3 met RL-296's condition (approach 1 best K by existence = 20, by a tie with K 5: +0.0006 ± 0.0006); K = 32 is not fitted in stage 0 — stage 2 fits it unconditionally in both studies (2026-11-03). Stage 0's output = the candidate sets: study A approach 1 K {5, 8, 13, 20}, approach 2 {5, 8, 13}; study B approach 1 {5, 8, 20}, approach 2 {5, 20} (RL-313, RL-317, RL-318); study B's sets superseded by B2 below.]*

*[2026-11-21, **band judged at each K's best r — DECIDED: B2** (owner: "I approve B2"): J1 takes each K's largest admissible r (up to one SE below that K's best existence), which could push a K below the band's cut-off and leave gaps (study B: approach 1 {5, 8, 20}, approach 2 {5, 20}). Now a K enters the band if some r gives existence within one SE of the best K's; it is carried forward at r*(K) (λ rule); gate and vetoes on the carried cell. Applies to stage 2 too. Stage-0 candidates: study A approach 1 K {5, 8, 13, 20}, approach 2 {5, 8, 13}; study B {5, 8, 13, 20} in both approaches. RL-319.]*

*[2026-11-21, **affiliation closure — DECIDED (owner: "I agree with your proposals 1-3")**: the author×affiliation closure ratio above 1 (1.2–1.4, rising with K) comes from single-affiliation persons and small organisations, on cells without ties (RL-322); (1) the split closure ratio is a standing measurement; (2) re-read in stage 1's social log-damping arm; (3) interpretation caveat: organisation profiles partly follow persons' secondary memberships. Raised by the owner, not insisted on: a larger loss weight for the affiliation relations. RL-323.]*

*[2026-11-21, **spread guard — DECIDED: G0** (owner: "I choose G0"), after RL-325–327: no spread guard in λ calibration; excess spread stays a reported measurement. Owner's view recorded: word choice conveys meanings and local conventions, so hyperedges with a non-zero similarity in W are a legitimate context of an idea; the focus is on false-positive / false-negative existence as long as own spread minus the most mixed context including hyperedges with a non-zero similarity in W stays acceptable (−1.03 / −0.54 / −0.19 at r 0 / 0.3 / 1). **Raised, to settle:** replacing "the largest r in the band" by the r with better other characteristics such as stability (RL-328).]*

*[2026-11-21, **λ rule — DECIDED: R2** (owner: "I approve R2 with value reported only"): within the existence band (one SE of the best r), value is reported only; after the stability guard, the r most stable on facets other than child hyperedges is chosen if it beats the largest admissible r by more than 2 paired SE; otherwise the largest r. Replaces the value guard and the plain "largest λ" step of the pass-2 rule (2026-11-14/16/17). Pass-3 r* unchanged in both studies (RL-329).]*

*[2026-11-21, **λ calibration (study A), point 1 — DECIDED** (owner: "I approve point 1"): all coarse K 3 / 5 / 8 / 13 / 20, both approaches; pass-3 fits reused for r 0 / 0.3 / 1; new r 0.45 / 0.6 / 0.8 where r* = 0.3, 1.5 / 2 / 3 where r* = 1 (extended if 3 is chosen); rule R2; 1,500 fits. Remaining λ-calibration points: the swap with the term on (W4), the optional text check, sizing. RL-330.]*

*[2026-11-21, **limitation / future direction raised by the owner (not to test now): representation invariance** — "to which extent our results ... have a representation invariance. For example what if we had author*journal ties, author*semantic ties or tensors representing the relationship between articles, authors and semantics, or articles, authors and journals"; owner's counter-argument: a different representation of the relations between facets carries different assumptions about how the facets' entities relate, so its communities are shaped by different relations and are not directly comparable; open question: in which aspects models built on different representations of the same data can be compared. Our two approaches are already two representations of the social side (RL-337).]*

*[2026-11-21, **swap measurement — DECIDED** (owner: "record the swap measure as the swap reading"): the measure "which people group with which ideas" (article pairs sharing a social entity: semantic similarity, exact and W-aware, and co-membership, each beyond all article pairs, against p, paired by seed; RL-332–334) is the swap's measurement; the earlier measurement (mixed share, mono-domain counts) is reported beside it. The open item on the swap measure is closed. RL-338.]*

*[2026-11-19, **pass 3 order of choice — DECIDED: J1** (owner: "I approve J1 option"): the λ rule at each K first (r*(K)), then the K protocol over the cells (K, r*(K)); all (K, r) cells reported beside the choice. Pass 3 fits a fixed grid; refinement between grid values belongs to stage 2 (2026-11-03). RL-299.]*

*[2026-11-19, **mono-domain response in stage 0 — DECIDED: report only** (owner: "For this stage report only"): counted and reported at every pass-3 (K, r) cell; veto from stage 2 on still open. RL-300.]*

*[2026-11-23, **relation weighting under KL — W3 check read; option (a) DECIDED** (owner: "I approve option (a), prepare the intermediate weighting check. For options b and c you can document them to the list where deffered or postponed options are described"). Context (RL-352): the W1 / W2 differences are real (all 5 hold-out groups, 2–4 seed SDs) but held-out ties are mostly semantic, so the comparison measures where the trade-off lands, not which weighting is right (owner's objection, agreed); for parameters shared by both domains (article memberships, cores) any weighting picks one point on a trade-off curve. (a): map the curve — semantic share of the KL pull 0.65 and 0.75 between W2 (0.50) and W1 (0.83 approach 1 / 0.90 approach 2), K 5, r 0.3, both approaches, 5 groups × 10 seeds, swap at p = 1 at every point (280 fits, RL-353); measurements per domain (gain over the degree-only reference), stability, swap; Optuna not used (one parameter: a grid is cheaper and readable). The rule for choosing a point is to be fixed before the results are read (proposal to the owner). **Deferred** (owner), listed under "NOT YET DESIGNED" in `plans/ticket107_layer2/test_architecture.txt`: (b) cross-domain hold-out (predict an article's hidden social ties from its semantic ties and the reverse) as a criterion that favours neither domain; (c) shared + domain-specific memberships (after JIVE, Lock et al. 2013). Not decided: whether the held-out decision score always uses the main setting's relation weights (proposal RL-352; the curve's analysis already does).]*

*[2026-11-23, **intermediate weighting check — choice rule DECIDED before the results: R-b with the guards** (owner: "I approve R-b with the guards"). Per approach, among the points W2 0.50 / 0.65 / 0.75 / W1 (semantic share of the KL pull), choose the point that maximises min(semantic gain share, affiliation gain share): semantic gain = semantic-equal held-out existence minus its degree-only reference, as a share of W1's; affiliation gain = the approach's affiliation relation's within-class AP minus its degree-only reference, as a share of W2's (both paired with W1 twins, means over the 5 hold-out groups). If the affiliation relation gains nothing at W2 beyond noise (W2 − W1 gain within one SE over groups), the rule has nothing to balance and falls back to R-a: move from W1 towards 0.5 only as far as semantic held-out existence and Track A stay within one SE of W1. **Guards** (a point failing one is not chosen): no T1 failures; in the swap (p 0 → 1, K 5, group 1) the author grouping (approach 1) / co-author-tie grouping (approach 2) still falls (p 1 below p 0 by more than its SE). The two approaches may end at different points. RL-354.]*

*[2026-11-24, **held-out decision score — scoring weights DECIDED: the approach's main-setting weights for every fit** (owner: "I agree with your proposal for main-setting weights + keeping the altenrative option (combine each relation's gain over its degree-only reference rather than its raw AP. The scoring weights then express priorities only, not base rates) as a fall back option as you proposed"). The combined existence (within-class AP over the relations with hidden ties) and value (partial Spearman, child×article and child×parent) are averaged with the approach's L2.2 weights rescaled over the relations entering each part (existence 0.375 / 0.375 / 0.25, value 0.5 / 0.5), whatever relation weights an arm trains with — as the 2026-11-13 decision worded it; the code had used each fit's own weights, which differ only in arms that change relation weights (W3 check, weight curve, damping-test weight version so far; stage 1 journal arms, stage 3 A1 and N later). The fit's own-weight score is kept beside it. Trade-off accepted: a common yardstick that leans semantic (75 % of the existence weight, affiliation the only social relation with hidden ties); handled by reporting per-relation and per-domain scores and, for arms meant to change the balance between domains, by a domain-balanced rule (as R-b). **Fallback option (owner):** combine each relation's gain over its degree-only reference instead of its raw AP, so the scoring weights express priorities only, not base rates — to be used if, e.g., a stage-1 journal arm's verdict turns out to depend on the affiliation relation; it would change every fit's score, so K bands and λ choices would be re-read. RL-358.]*

*[2026-11-24, **item (l) — coverage acts at the group level; per-fit measurement reported DECIDED** (owner: "I approve keeping the group level, with per-fit reported"). An entity is covered if its coverage averaged over the seeds of its hold-out group is ≥ 0.5; one entity set per group for every fit and seed pair (Track A, ghost and alignment vetoes, sufficient members). The per-fit set (each fit's own coverage; a seed pair uses entities covered in both) is reported beside it. Basis (pass 3, A and B, 300 groups): group-level sets ≥ 0.988 of every facet, per-fit 0.93–0.98 for authors / organisations; per-fit Track A higher by +0.0018 on average (max +0.006, never negative: a small selection against entities whose reconstruction dips in a fit), below one SE over groups; no gate / ghost / alignment result differs. Reopen if a later stage shows check results differing between the two measurements. RL-359.]*

*[2026-11-24, **λ rule R2 — tie-break to be changed (option 1 APPROVED); child×child as a relation DEFERRED (option 2)** (owner: "I approve option 1 and recording option 2 as deferred"). Basis (RL-364): the word-similarity term flattens the memberships of W-tied child hyperedges (70 % of the facet; largest membership 0.88–0.91 at r 0 → 0.23–0.29 at r 2–3); held-out child×article gain over the degree-only reference rises at moderate r and falls back or below r 0 at high r (approach 1 K 5 r 0.3 +52 %; K 13 r 3 −38 %), parent×child existence falls at high r, article–idea co-membership falls (0.86 → 0.53), while combined existence is flat across r 1–2 at K 13 / 20, so R2's tie-break "otherwise the largest r" moves r* into the flattening range (provisional r* 2 at K 20). **Option 1:** R2's tie-break no longer defaults to the largest r — either "the smallest r in the band" or a guard "the child×article gain must not fall below its value at the band's smallest r"; the variant is chosen with the λ-calibration report (report 3), re-read on saved fits. **Option 2, deferred:** child×child similarity as a relation instead of the regulariser — reconstructed through memberships and a core matrix, its empty cells would resist flattening (a relation's push the regulariser lacks); costs: absence of shared words read as dissimilarity (synonyms — the reason for the regulariser, §1 2026-10-13), added semantic pull, own weight and calibration, new fits; to be tested as an arm against the regulariser at a moderate r. Listed in the staged plan's "NOT YET DESIGNED". RL-365.]*

*[2026-11-24, **relation weighting under KL — DECIDED: W1 kept in both approaches** (owner: "I approve option (c), keeping W1 for both approaches"). Option (c) of the community-quality report (RL-367): the decided weights w_r = 0.5 / n_domain stay; under KL the domain split of the pull follows the relations' tie mass (semantic 82.7 % approach 1, 89.6 % approach 2), so the 50 / 50 split of L2.2 holds for squared error only (recorded as a consequence of this decision). R-b's choice for approach 2 (0.65) is not adopted: the community measurements show that moving pull to the social side trades idea coherence of article groupings for social coherence (approach 2 at 0.65: idea excess −64 %, co-author-tie excess +42 %; child×article held-out gain −49 %), and the owner names child×article the key relation. **An arm at 0.65 (approach 2) is carried into stage 1 / stage 3** as a robustness check of how far the communities depend on the weighting (placement and size to be designed). Consequences: pass 3 and the λ calibration under W1 stand (no refits); report 3 proceeds. Not decided: the matched-split arm for approach 1 in the stage-3 approach comparison (recommended earlier with approach 1 at W1). The finding is recorded in FINDINGS §33; its interpretation is pending (owner). RL-368.]*

*[2026-11-24, **weighting arms and text check — DECIDED** (owner: "I approve adding the approach-1 arm. But it is also possible that by the time we plann this arm the approach will be disqualified"; "the text check of idea vs people led communities can be deffered untill we have stage 1 and 2 done"). (1) An arm at semantic share 0.65 in **both** approaches is carried into stage 1 / stage 3 (robustness of the conclusions to the weighting; one matched point for the stage-3 approach comparison, since at W1 the approaches differ in semantic share, 0.83 vs 0.90); an approach disqualified before the arm is planned drops its arm. (2) The text check of idea-led (W1) versus people-led (0.65) communities (blind readers; topical / social coherence, classification topic / team / venue, intrusion tests; design discussed 2026-11-24) is **deferred until stages 1 and 2 are done**. RL-370.]*

*[2026-11-24, **item (l) — sufficient members: membership tiers DECIDED (option B) and facet requirement (owner)** (owner: "I approve option B. I also think that we should specify that some domains must be represented (at least children and articles)"). q applies to the entity's weighted membership (its row sums to 1 over the K communities). Two tiers, reported together: **core members** — membership in k ≥ 0.5; **members** — membership in k ≥ 0.3 (includes well-connected / interdisciplinary entities whose largest membership is 0.3–0.4, owner's point); "sufficient members" is judged on the member tier, the core tier reported beside it; tier values confirmed on stage-0 data (counts at q 0.2 / 0.3 / 0.4 / 0.5; the even share 1/K is 0.2 at K 5, 0.05 at K 20). **Owner's addition:** some facets must be represented — at least **child hyperedges and articles** must have members in the community. Articles reported both counted as social and not counted (owner). Members counted among covered entities (2026-11-22). The rule for the minimum number m (owner's idea: a community lacks members if its count lies more than 2 SD below the median count; robust version proposed: log(1 + n), median − k × 1.4826 MAD, zero members always failing, verdict in the majority of seeds) is under discussion. RL-371.]*

*[2026-11-24, **sufficient members — minimum-number rule DECIDED** (owner: "Yes, your reading is correct; use 2.5 as main"). Facet requirement as read: a community must have sufficient members among child hyperedges and among articles, besides each domain. Minimum: a community lacks sufficient members in a domain or required facet if it has none, or if log(1 + n) < median − 2.5 × 1.4826 × MAD of log(1 + n) over the communities of that domain / facet in the same cell (study, approach, K, r), pooled over hold-out groups and seeds (median ± 2.5 MAD: Leys et al. 2013, J. Exp. Soc. Psychol. 49:764–766; 1.4826 consistency factor: Rousseeuw & Croux 1993, JASA 88:1273–1283); sensitivity k = 2 (owner's original); the verdict counts if it holds in the majority of the community's seeds (principle 3, 2026-11-06). Own choices recorded as such: log scale for skewed counts, the reference group, one-sided test, zero always failing. Measured on stage-0 fits before use (RL-372).]*

*[2026-11-24, **λ rule — tie-break variant C DECIDED** (owner: "I agree with option C"), replacing R2's default "largest r" (RL-365). Band (existence within one SE of the best r) and stability guard as R2; among the band r passing the guard, the r with the highest held-out child×article gain (within-class AP minus the degree-only reference) is the peak; every r not below the peak by more than 1 paired SE (by hold-out group) is tied with it; the **smallest tied r** is chosen (least flattening of word-tied child hyperedges, RL-364). Study A, W1: approach 1 r* = 0.3 / 0.3 / 0.45 / 0.3 / 1.0 and approach 2 r* = 0.3 / 0.3 / 0.3 / 0 / 1.0 at K 3 / 5 / 8 / 13 / 20 (R2 had 0.3 / 0.6 / 0.8 / 1.0 / 2.0 and 0.3 / 0.6 / 1.0 / 1.0 / 2.0); K candidates unchanged (approach 1 {5, 8, 13, 20}, approach 2 {5, 8, 13}). **Open (recommendation, not decided):** the amendment "never r 0 when r 0 is tied with an r > 0 (then the smallest tied r > 0)", which changes only approach 2 K 13 (0 → 1.0; r 0.3 is below the peak by more than 1 SE there, so the smallest tied r > 0 is 1.0, not 0.3 as said in the report). RL-373.]*

*[2026-11-24, **λ rule — amendment to variant C DECIDED** (owner: "I approve option (ii), C with the amendment"): never r 0 when r 0 is tied with an r > 0 on child×article gain — then the smallest tied r > 0 (the parent×child value gain then decides for the term; the only place value enters the choice). **λ_child for stage 1 (study A, W1), r* per K:** approach 1 {3: 0.3, 5: 0.3, 8: 0.45, 13: 0.3, 20: 1.0}; approach 2 {3: 0.3, 5: 0.3, 8: 0.3, 13: 1.0, 20: 1.0}; λ_child = r* × basis(K) (pass-1 basis). RL-374.]*

*[2026-11-24, **stability measurements and the word-similarity term — proposal (A) DECIDED** (owner: "I agree with your proposal A"). The term raises Track A and Track B (approach 1 K 13: Track A 0.353 → 0.363 → 0.381, Track B 0.440 → 0.485 → 0.507 at r 0 / 0.3 / 1; SE over groups 0.002–0.005), concentrated in W-tied child hyperedges (per-entity chance-adjusted agreement 0.30 → 0.48 at r 1; untied unchanged 0.30 → 0.29) and parents. Two components: information (the term adds which hyperedges share words; a child×child relation would add the same information — a true positive conditional on the information used) and flatness (both tracks credit flat profiles; a property of the regulariser's pull towards the average of the hyperedges each one has a non-zero similarity with in W). **Rule:** stability is compared only between settings that use the same information (same r): the λ choice uses child×article gain (rule C); stage-1 arms share r* per K; the stage-3 approach comparison is to be made at matched r (pass-3 fits at r 0 / 0.3 / 1 exist for both approaches at every K; matched-r fits for stages 2–3 to be designed). Tied entities stay in every stability measurement (owner: tied hyperedges carry more data ties — mean 4.7 vs 2.1 — and 70 % of the facet). Options a1 / a2 (excluding tied entities) withdrawn. Companion measurement not crediting flatness (centred agreement; information-weighted Track A): proposed, not yet decided. RL-375.]*

*[2026-11-24, **child×child as a relation — focused test before stage 1 APPROVED** (owner: "I approve the focused test before stage 1"; moves option 2 of 2026-11-24 from deferred to before stage 1). Question: does the word-similarity information, fitted as a child×child relation instead of the regulariser, keep the held-out gain of the regulariser at r* without its flattening of W-tied child hyperedges (median effective communities 2.3–2.9 at r 0.3, 5.8–6.6 at r 1, vs 1.0–1.1 without the term, RL-375)? Design to be decided with the owner (relation variants, weight, scope, measurements, decision rule fixed before results). RL-376.]*

*[2026-11-24, **child×child focused test — design DECIDED** (owner: "For the rest I agree"; "Include the combined arm; your strength matching is fine"). Relation child×child from W (idf-weighted Jaccard ties, Frobenius-scaled), own core matrix, diagonal masked, no hidden cells, **separate weight on top of the decided weights** (existing weights unchanged), regulariser off (λ_child = 0) except in the combined arm. **Arms** (approach 1, K 5 and K 13, 5 hold-out groups × 10 seeds): full relation (cells with zero similarity in W count as zeros) and ties-only relation (only the 312,582 W-tie cells fitted), each at two strengths matched to r 0.3 and r 1; **combined arm** (owner): full relation at the strength matched to r 0.3 plus the regulariser at r 0.3 (purpose: whether a mild pull on top of the relation keeps the held-out gain while the relation's empty cells limit flattening; it does not serve untied synonyms, which neither W-based mechanism reaches). 500 fits. **Strength matching:** weight = r × data loss of the λ = 0 solution ÷ the loss on that relational matrix at that solution, the relation's core fitted with the memberships held fixed (λ = 0 fits, group 1, three seeds per K). References (existing fits): regulariser at r 0, 0.3, 1. **Measurements:** held-out gain per relation, flatness distribution of W-tied / untied child hyperedges, Track A / B, companion stability measurements (centred agreement; information-weighted Track A), community coherence, T1, mono-domain, semantic share of the pull. **Decision rule (fixed before results):** per K, the relation (best variant × strength by rule C) replaces the regulariser if (i) its child×article gain is not below the regulariser's at r* by more than 1 paired SE, (ii) the median effective number of communities of W-tied hyperedges is lower beyond 1 SE, and (iii) the companion stability measurement is not below by more than 1 SE; otherwise the regulariser stays. The combined arm is judged by the same rule. RL-377.]*

*[2026-11-24, **sufficient members — rule kept as decided (option a)** (owner: "I approve option (a), keep the rule as decided"). Stage-0 measurement (RL-379): no community-fit of 7,600 has zero members in any domain or required facet; the robust minimum flags communities small relative to the cell's others (flagged ones hold ~40 % of the cell median, e.g. child 607–10,064, articles 89–317 members at q ≥ 0.3), up to 0.24 of communities per cell (study B approach 1 K 5), never on the social side; the diffuse case occurs once (study A approach 1 K 8, semantic 0.125), the narrow case never. Reported as "relatively small in a domain / facet"; the zero-members part is the failure check. Item (l) closed. RL-379.]*

*[2026-11-24, **stage-1 counting fraction DECIDED: 0.2** (owner: "I approve keeping 0.2 for stage 1. If we want to be more discriminatory e.g. because some options are equivalent under 0.2 we can check under 0.15, 0.1, 0.05, etc"). Basis (stage-0 distribution, 118 KL cells, both studies): the stability gate, ghost and alignment vetoes and convergence never failed; the child×article requirement (T1 / V1) failed in 8 of 90 cells, all K 20, study A — scattered (0–2 failing seeds per group, ≤ 10 % of fits) or systematic (≥ 3 failing seeds in several groups, 20–52 %, the genre effect); 0.2 passes every scattered cell and fails the systematic ones (one borderline: pass 3 approach 2 K 20 r 0, 20 %); 0.15 / 0.1 exclude a K for one group with 2 failing seeds; 0.25–0.3 pass failures in every group. In stage 1 (10 groups) "more than 0.2 of groups" means ≥ 3 of 10. **Owner's addition:** where options are equivalent at 0.2, stricter fractions (0.15, 0.1, 0.05, …) may be consulted to discriminate between them; every count is reported at 0.05 / 0.1 / 0.15 / 0.2 / 0.25 / 0.3 / 0.5 (`aggregate.FRACTIONS`). RL-381.]*

*[2026-11-24, **stage 1 — studies DECIDED: both, B after A** (owner: "I agree with your recomendation", option (b)). Stage 1 runs in study A and in study B with the same design (the 2026-11-19 rule: everything tried on one study is tried on the other); B follows A, after B's λ calibration (grid to be set; also after the child×child test). Basis: journal weighting may interact with genre hyperedges (genre conventions may be journal-specific). RL-382.]*

*[2026-11-24, **stage 1 — 10 hold-out groups × 5 seeds DECIDED** (owner: "I approve 10 groups * 5 seeds as you proposed"); closes the open item of the D1 pre-registration ("10 hold-out groups in stage 1"). Basis (stage-0 analogue r 0.3 − r 0, paired): the hold-out draw dominates the variance of group means at small / middle K (shares 0.82–0.96 for existence at K 5–13), seeds more at K 20; smallest difference Dunnett can separate (approach 1 existence): 10 × 10 0.0055 (K 5) / 0.0016 (K 20), 10 × 5 0.0056 / 0.0020, 5 × 10 0.0101 / 0.0029; cost both studies ≈ 3,050 CPU-h vs 6,100. Consequences: stability gate on 4 pairs per seed; counting rule — a group fails at 2 of 5 failing seeds; the noise margin δ of D1-M1 (half-splits of an arm's seeds) is to be redefined (stage-1 point 4). RL-383.]*

*[2026-11-25, **D1-M1 noise margin δ — direction agreed** (owner: "I agree with yout proposal about the delta and redefining it in point 4 as well"): with 5 seeds, δ is not taken from half-splits of an arm's seeds (2 vs 3 seeds, 10 splits) but from the variation between hold-out groups; its exact form is set with the restated D1-M1 (stage-1 point 4). RL-384.]*

*[2026-11-25, **stage 1 — K grid DECIDED: all five coarse K (3, 5, 8, 13, 20) in both approaches and both studies** (owner: "I agree with yout proposal"). Reasons: D1 reads classes at the coarse K inside any arm's one-SE band (known only after stage 1); K 3 anchors the bottom of the curve, where the best K lies (grid-end rule); K 20 anchors the top and is the best K of study B approach 1; stage 2 refines within the J* coarse curve. Cost at 10 groups × 5 seeds ≈ 1,460 CPU-h (A), ≈ 1,600 (B) for the journal arms. RL-385.]*

*[2026-11-25, **D1-M1 restated — score and value DECIDED** (owner: "score - approve"; "value - approve"): the score is the semantic-equal held-out existence (within-class AP averaged over child×article and child×parent; arm weights do not enter); semantic-equal value is classified the same way and reported only. Open: the sign convention of Δ (explanation asked) and δ (alternatives asked). RL-386.]*

*[2026-11-25, **D1-M1 — Δ convention DECIDED; δ open** (owner: "3 - I approve the proposal"; "4. if we do not have fewer splits or worse quality I also approve"; "As regards the lambda I need more time to think on it"). Δ_g = score(Jx) − score(J1), mean over the 5 seeds in each of the 10 groups (positive = Jx predicts hidden semantic ties better; verdicts identical to the pre-registered error form). Half-splits over the 10 hold-out groups use all 126 distinct splits (the pre-registered seed version had 126 distinct splits at 10 seeds, sampled 999 times; 10 at 5 seeds). **Open (owner considering):** the definition of δ — P (hold-out half-splits of J1's mean score, ≈ 0.004–0.005 at K 5), i (one SE of J1, ≈ 0.0015), ii (seed noise, < 0.001), iii (a fixed fraction, e.g. 10 %, of J1's semantic gain over the degree-only reference, ≈ 0.003); assistant's recommendation iii acting with P reported (equivalence literature: Lakens, Scheel & Isager 2018). δ mostly decides "redundant" vs "inconclusive", rarely J*. RL-387.]*

*[2026-11-25, **D1-M1 δ DECIDED: 10 % of J1's semantic gain** (owner: "I approve iii at 10% with P reported"). δ = 0.1 × J1's semantic-equal existence gain over the degree-only reference (mean over the 10 hold-out groups), per K and approach, fixed before stage-1 results are read; the noise is carried by the Dunnett interval (each comparison's own error over groups), not by δ (no double counting). Reported beside: P (95th percentile of the absolute difference of J1's mean score between halves of the hold-out groups, all 126 splits, ÷ √2) and the classes at 5 % and 20 %. Stage-0 illustration (approach 1, r 0.3, journal matrix present): iii 0.0031 (K 5) / 0.0028 (K 13); P ≈ 0.008 / 0.003 at 10 groups; i ≈ 0.0033 / 0.0016; ii 0.0015 / 0.0013. Expected consequence: "redundant" rare (interval half-width ≈ 0.003–0.005), arms mostly "inconclusive"; D1's rule treats the two alike. RL-389.]*

*[2026-11-25, **word-similarity information — regulariser KEPT over the child×child relation** (owner: "we better keep the regulariser and we have a good justification for why we should use it over the child*child matrix"; the decision rule fixed before results gave the same outcome, RL-391). The regulariser stays at rule C's r per K. Finding documented in FINDINGS §34 (owner: "Yes, document the finding in FINDINGS"). Unblocked: the swap with the term on, the λ text check (optional), study B's λ calibration. RL-393.]*

*[2026-11-25, **D1-M2 (membership change) restated — DECIDED** (owner: "I agree with articles as primary and the co-membership reading as well as the permutation test you proposed"). Entities: **articles** (covered) primary; model-level Track A / B over the facets both arms share (the journal facet is absent in J1) reported. Measures: Track A (1 − Jensen–Shannon distance, chance-adjusted) and Track B (mass-weighted cosine, chance-adjusted) on weighted memberships after matching; plus the matching-free co-membership agreement (R2) reported. **Test:** per hold-out group, the 10 fits (5 J1, 5 Jx); statistic = mean cross-arm agreement (25 pairs) − mean within-arm agreement (10 + 10 pairs), averaged over the 10 groups; null by reshuffling the arm labels within each group (999 random combinations); "memberships changed" if the real value is below the null's 5th percentile, per track; size (within − cross, ± SE over groups) and centred stability reported. Replaces the pre-registered "5th percentile of single within-arm seed pairs" (lenient by construction; few values at 5 seeds). Open: whether "changed" also requires a minimum size (proposed 5 % of within-arm agreement). RL-394.]*

*[2026-11-25, **D1-M2 minimum size DECIDED: 5 %, 10 % reported** (owner: "I agree with b but we can also check the results under larger minimum (10) as well"). "Memberships changed" requires the permutation test (cross-arm below the label-shuffle null's 5th percentile) **and** a drop of at least 5 % of the within-arm agreement; **Track A on articles decides**; Track B and the co-membership agreement reported beside; the verdict also reported at a 10 % minimum. Basis: the test alone flags reliable drops of ≈ 1–2 % (SE over groups 0.002–0.005); in stage 0 the weighting change that visibly reorganised communities (W2 vs W1) moved Track A by 4–9 %. RL-395.]*

*[2026-11-25, **D1-M3 restated for KL — DECIDED** (owner: "I approve i, ii and iii; record the finding too"). (i) c_r =
1 − L_r(fit) ÷ L_r(ref): generalised KL on the fitted cells against the degree-only reference (tie weights) — KL
deviance explained (form of Cameron & Windmeijer 1997's R²_KL, with the degree-only reference in place of their
intercept-only model); in-sample, so the 2026-11-05 objection to "deviance explained" for S0-M3 (out of sample) does not
apply; negative values possible because communities are shared across matrices. (ii) realised share s_r = w_r ΔL_r ÷
Σ_q w_q ΔL_q (ΔL = L(ref) − L(fit)), the direct translation of the pre-registered formula; it also serves the D1 rule's
tie-breaks ("highest journal realised share"). (iii) flag unchanged: journal-dominated if the journal's s ≥ the semantic
domain's s; reported beside: c_r per matrix, pull share p_r = w_r L_r(ref) ÷ Σ w L(ref), and the journal's s/p. Stage-0
illustration (J2 = main setting; RL-396): journal s 0.9–1.7 % vs semantic 81–98 %, journal p ≈ 2 %, s/p 0.45–0.77 — the
journal matrix is harder than average to fit under KL; the flag is not expected to fire in stage 1. Finding recorded:
FINDINGS §35 (approach 2 article×article below its degree-only reference). RL-396.]*

*[2026-11-26, **D1-M4 restated — comparison with J1 DECIDED; minimum size open** (owner: "I approve the within group
permitation test"; "I approve using the holm's method"; "I approve having 5 seeds 10 hold out groups as you proposed").
"Jx has more journal-shaped communities than J1": within-group permutation test of Δ̄ (extra journal-shaped communities per
fit, mean over 10 groups), one-sided, arm labels reshuffled within each group. **Holm across the five arms** for D1-M4 and,
as proposed in the same question, for D1-M2, with 9,999 label shuffles for these arm tests; uncorrected verdicts reported;
no correction across M2 and M4 (both required; intersection-union). 10 hold-out groups × 5 seeds re-confirmed. Open: the
minimum size of Δ̄ (0.5 proposed; owner: possibly too lenient, e.g. 40 % of fits with an extra journal-shaped community
would not count). Stage-0 interpretation: no journal-shaped community in any J2 fit at K 5 / 13. RL-397.]*

*[2026-11-26, **D1-M4 minimum size DECIDED: 0.2** (owner: "I approve A at 0.2 with the readings you proposed"). "More
journal-shaped communities than J1" = permutation test with Holm (RL-397) **and** observed Δ̄ ≥ 0.2 extra journal-shaped
communities per fit (≈ one extra in every fifth fit). Constant across K: the strictest value the design detects reliably
when J1 has none (RL-398); where J1 has its own (likely K 20) the test binds and the detection limit rises to ≈ 0.45–0.8.
Reported: verdict at 0.5; mass measurement (share of article membership in journal-shaped communities, Jx − J1); per K and arm
the detection limit from the observed stage-1 noise. Stage-0 (J2): none at K 5 / 13; at K 20 1.02 (approach 1) / 0.50
(approach 2) per fit. RL-399.]*

*[2026-11-26, **D1-M4 — journal-membership measurements accepted as free reporting** (standing rule; prompted by the owner's
point that a journal's membership is a distribution of article distributions and a median community size can mislead).
Reported per journal-shaped community: the distribution of its journal's articles' memberships in it (shares of the
journal's articles with m ≥ 0.3 / ≥ 0.5 / < 0.1, and the share of the journal's contribution coming from member
articles — a "mosaic" community holds a block of the journal's articles, a "blend" holds all of them weakly; j_k does not
distinguish the two); community sizes as quantiles. Stage-0 (J2, K 20): the 21 communities with j_k ≥ 0.25 are mosaic
(60 % of the journal's articles members; 87 % of the contribution from members). RL-400.]*
*[2026-11-26, **D1 decision rule — U4 DECIDED** (owner: "U4 approve"): Holm per approach and candidate K across the five arms, no further correction across K. U1–U3 in discussion; the rule is decided once they are settled. RL-401.]*

*[2026-11-26, **D1 decision rule DECIDED** (owner: "U1 confirmed; U2 report both readings, at least half; U3 clear"; U4
RL-401). Steps as pre-registered (§5 of the D1 document) with the restated measures (U1); journal problem = M4 "more" and
M2 "changed" at a candidate K, and an arm is excluded if it has one at **at least half** of its candidate K (U2); reported:
share of candidate K with a problem and the exact K; within each K, the share of Jx fits with more journal-shaped
communities than J1's group mean and the number of hold-out groups showing the problem (reported only); tie-break by
s_journal averaged over the candidate K (U3: s_journal says where the fit is achieved, not which matrix shaped the
communities — that is D1-M2). Stage-1 point 5 (D1 restated) complete. RL-402.]*

*[2026-11-26, **stage-1 point 6 — robustness arms DECIDED** (owner: "P1, P2, P3, P4, P6 approve; p5 approve unless prior
studies to not compell us that 0.65 is strictly inferior/superior"). Study A always, study B only if A's arm changes a
conclusion; log-damping at J2; 0.65 at J1 + J2; all five coarse K; λ_child in the 0.65 arm = W1's absolute value (term's
loss share reported); stage-3 0.65 arm at J*, K₁, K₂ unless stage 1 shows 0.65 strictly inferior or superior to W1 (the
operational meaning of "strictly" to be confirmed). Read against the same cells at W1 / undamped with the D1 measures
(held-out class, membership change, K band, D1 contrast at 0.65, community measurements); reported, never automatic. Size,
study A: +1,500 stage-1 fits (≈ 720 CPU-h) and ≤ 200 stage-3 fits. RL-403.]*

*[2026-11-26, **stage-3 0.65 arm condition DECIDED: dominance** (owner: "I agree with the dominance definition of
strictly"). The arm is skipped only if 0.65 is strictly inferior (semantic class "misleads" at the majority of candidate
K and no social measurement — affiliation held-out gain over the degree-only reference, people coherence — better beyond 1 SE)
or strictly superior (the mirror). RL-404.]*

*[2026-11-26, **check W4 — swap with the word-similarity term on: design DECIDED** (owner: "I approve the 70 fits and the
paired criterion"). Like-for-like term-off swaps under the current settings complete, per cell (approach, K, chosen r) =
(1, 5, 0.3), (2, 5, 0.3), (1, 13, 0.3), (2, 13, 1.0), (1, 20, 1.0), the four corners term off / on × p 0 / 1 (hold-out
group 1, seeds 1–10); the W4 effect is the paired difference-in-differences of the swap measurement. W4 flag if the term-on
response is flatter beyond 2 SE over seeds on the people entity; "not testable" where the term-off response is within
2 SE of 0. A flag limits r at that K (next smaller passing r, or the owner under C2). The bare swap of 17 November is not
used (older start and code). 70 fits. RL-405.]*

*[2026-11-26, **λ text check DEFERRED** (owner: "I agree to defer the text check") to after stage 2, run together with the
idea- vs people-led text check; exception: a W4 flag at a K → run at that K. Stage-1 jobs (study A, 4,500 fits) built;
open for the owner: J4 / J5 under KL (mass restoration; J5 as 1/√n_j or 1/n_j). RL-407.]*

*[2026-11-26, **J4 / J5 under KL DECIDED** (owner: "I approve mass restoration and J5 as 1/n_j"). Under KL a relation's
pull is the sum of its tie values, so: (i) J4 and J5 rescale the article×journal matrix after their per-tie reweighting so
its total visible tie value equals J2's (46.17; as for the log-damping arm), so they differ from J2 only in how journal
weight is spread across journals, not in the journal matrix's total; (ii) J5's per-tie value is 1/n_j (n_j = the
journal's number of articles; one-article journals' ties missing), so every journal of ≥ 2 articles carries equal total
weight (0.273 each) — the pre-registered intent, which 1/√n_j achieves only under squared error. J4 = idf
ln(N/(n_j+1))+1, mass restored. The stage-1 job list already used these forms; no regeneration. RL-408.]*

*[2026-11-26, **D1 analysis code written** (owner: "Yes, please start writing the D1 analysis code"), before any stage-1
result: `fullscale_pipeline/m1/fit/d1_analysis.py` (D1-M1..M4, decision rule, robustness measurements as decided; 12 known-answer
tests pass; code path checked on stand-in stage-0 fits). Implementation choices proposed to the owner, not decided: one
article set per (approach, K, group) pooled over all arms; matching on shared facets (journal excluded); step 3's "best" =
mean Δ over the candidate K, ties within the mean δ; robustness measurements as single comparisons with δ = 10 % of the
reference arm's gain. RL-409.]*


*[2026-11-26, **D1 analysis: (a) article set per comparison, (b) journal excluded from matching — owner DECIDED** ("a) i
think per cpmparision is a more principled approach b) ok"). D1-M2 / D1-M4 articles = covered on average over the fits of
the two arms compared (not pooled over all arms); matching on the facets all arms share, journal excluded in every
comparison. (c) step-3 averaging and (d) correction in the robustness measurements still open. RL-410.]*

*[2026-11-26, **D1 robustness measurements: Holm across the three robustness pairs' D1-M2 tests — owner DECIDED** ("I approve
your proposal for the robustness section"); uncorrected beside; dominance, contrast and D1-M1 classes uncorrected. RL-411.]*

*[2026-11-26, **D1 decision rule step 3 = C4 — owner DECIDED** ("I approve C4"): among ≥ 2 arms that add information, all
pairs compared per candidate K with simultaneous sign-flip (max-|t|) intervals, paired by hold-out group; an arm is out if
another is clearly better (> 0 and ≥ δ_K) at the majority of candidate K; tie set → J2 if among them, else highest
s_journal. No best arm picked first, so no selection bias (simulated false-drop rate 0.045 vs 0.07–0.11 for
pick-the-best). RL-412.]*

*[2026-11-27, **check W4 — documentation** (owner: "go ahead and write the W4 documentation"; measurements discussed with the
owner 2026-11-26/27; RL-413, RL-415–RL-423; explanation: GLOSSARY E7).
**Purpose.** W4 ("affordable", 2026-11-06) limits a term's λ range by its side effects. The swap check is the W4 side-effect
check for heterogeneity: does the word-similarity regulariser (λ_child = r × the pass-1 basis; penalty on different
memberships of child hyperedges with a non-zero similarity in W) *manufacture* it, i.e. make the model group a person's
articles beyond what the link between people and content in the data supports? The swap builds a world in which an
article's social ties (authors, organisations, journal, co-author ties, moved together) say nothing about its content. If
λ_child's effect on the grouping of article pairs sharing a person is the same with and without that link — a flatter
response to the swap with λ_child on than off — λ_child creates the grouping rather than reading it, and its λ is limited.
**Decided measurement and result (RL-405, RL-413).** R = co-membership excess of pairs sharing a person (approach 1: an author;
approach 2: a co-author tie) after minus before the swap; flatness f = −sign(R̄_off)(R_on − R_off), paired by seed; flag
f > 2 SE; not testable |R̄_off| ≤ 2 SE. No flag. Testable: A1 K5, A2 K5, A1 K13. Not testable: the two r = 1 cells A2 K13
and A1 K20 (the λ_child-off model did not respond to the swap there: no power, not a pass). Stage-1 λ unchanged.
**Limit of the criterion.** A constant amount that λ_child adds before and after the swap cancels in R_on − R_off, so
grouping that does not depend on content is invisible to it; the measurements below cover it.
**Reported measurements (none is a decision).**
(1) *Corner levels* (RL-415): 84–98 % of the λ_child-off excess survives the swap while the data's people–content link
(Jaccard excess) falls 96 % / 76 %; λ_child raises the content-led part in approach 1.
(2) *Units* (RL-420; owner asked for all three): (a) pairs weighted by co-author tie value, (b) article level — each
article's tie-weighted mean co-membership with its co-author-tied articles, mean over 739 articles, (c) person level —
mean co-membership among a person's articles, mean over 793 persons; same weights in both approaches. No flag in any
unit. Under (a) and (b) every cell is testable (A1 K20 response −15 % / −16 %; A2 K13 −1.7 % / −2 %, > 3 SE). λ_child's
content-independent addition after the swap, as % of the λ_child-off level, unit (b): A1 K5 / K13 / K20 6 / 7 / 21 %,
A2 K5 / K13 3 / 2 % (unweighted pairs 13–22 %): it sits mostly in weakly tied pairs; A1 K20 is the exception.
(3) *What the addition consists of* (RL-417, RL-418, RL-423): λ_child makes each article's membership more mixed (+0.10 to
+0.22 bits) and the mean article memberships m_k more unequal (1/Σ_k m_k² lower by 0.2–1.5). An arithmetic counterfactual
(λ_child-off arrangement with the λ_child-on m_k, rank-matched) reproduces 0.61–1.73 of the unweighted addition in four
cells (with the per-article mixing too: 0.43–1.22), not at A1 K5; unstable under tie weights; no co-variation across
seeds (pooled Spearman −0.05 to +0.10): a descriptive decomposition, not a mechanism; not manipulated inside a fit. The
rest moves articles towards all social sides in approach 2 and towards the journal in approach 1 (pairs also sharing a
journal gain 2–3 times as much per pair).
(4) *Content dependence* (RL-421): among pairs sharing a person, membership cosine follows W-aware content overlap more
than among random pairs (gap +0.035 to +0.166 with λ_child off; vanishes after the swap, the validity check); λ_child
raises the gap in approach 1 (+0.043 to +0.060, ≥ 6 SE), not in approach 2 (+0.005, −0.023).
(5) *Cue competition* (RL-422): after the swap, the strongest content links group articles 2.5–3.5 times more than
sharing a person in approach 1; in approach 2 sharing a person (a direct article×article tie) groups 1.5 times more than
content; sharing only an organisation or only a journal groups little, except journals at A1 K20; λ_child raises the
grouping by a shared person in every cell (+0.03 to +0.08).
**Interpretation.** The W4 concern is not supported: no flag in any unit (with tie weights, at every cell); λ_child's
content-independent addition is small at the article level (2–7 %) except at A1 K20 (r 1, about 21 %), where approach 1
also groups journal-sharing pairs strongly; λ_child makes grouping follow content more, not less, in approach 1. No λ limit.
**Wording (owner agreed, RL-422).** "In this representation, where people reach content only through the articles they
co-produce, 84–98 % of the model's extra co-membership for article pairs that share a person remains when the swap
breaks the link between the articles' social ties and their content; it is reproduced from the articles' social ties
(authors, organisations, journal, co-author ties — moved together by the swap and entangled in the data), not from
shared content. Among these pairs, those sharing more content are placed more alike than random pairs are." Persons:
10,052, 99.0 % on at least one co-authored article, 793 (7.9 %) on ≥ 2 articles.
**Limits.** People reach ideas only through articles (a direct author×semantics tie was judged by the owner a strong
assumption — co-authored wording is negotiated, editors and reviewers are latent; RL-419); the swap world is artificial;
one hold-out group, 10 seeds, the pass-3 journal setting; counterfactual choices (rank matching, order of steps); pairs
as the unit in measurements (4)–(5); which cue groups more depends on the representation and the W1 weighting.
**Proposals put to the owner, not decided:** unit (b) as the main W4 unit with (a) and (c) beside; the extra-seed fits for
A2 K13 not needed (A2 K13 is testable under tie weights); for the text check after stage 2, ask whether communities at the
final K₁, K₂ are led by journals (A1 K20); report the inequality of mean article memberships in the member-mass report.]*

*[2026-11-27, **check W4 — main unit DECIDED: article level** (owner: "I approve the article level as the main W4 unit").
Each article's tie-weighted mean co-membership with its co-author-tied articles (weights = co-author tie values, the
same in both approaches), minus the all-pairs mean, averaged over articles with a co-author tie; tie-weighted pairs and
person level reported beside, unweighted pairs kept as the original measurement. Under it all five cells are testable and
none is flagged (RL-420). GLOSSARY E6/E7 reduced to definitions and concepts (owner: "glossary should contain
definitions and concepts. results should be reported in other sections"); results stay in this entry and the RUN_LOG.]*

*[2026-11-28, **check W4 closed — no extra-seed fits** (owner: "I agree, no extra-seed fits needed"); A2 K13 is testable
under the article unit. RL-426.]*

*[2026-11-28, **D1 stage-2 re-check — DECIDED** (owner: "I think instead of runner up we name it as second best J*",
"I approve the definition of contradiction", "I approve your proposal on the edge case"). At each final K₁, K₂ the D1
rule is applied again to three arms only — J1, J* (stage 1's choice) and the **second-best J\*** (the arm the rule picks
when J* is left out) — with the final K as the only candidate K. **Contradiction** at a final K: (1) J* is classed
misleads (D1-M1), or (2) J* has a journal problem (D1-M4 "more" and D1-M2 "changed"), or (3) the rule on the three arms
chooses another arm. A contradiction goes to the owner with both results; no automatic switch. **Edge case:** if J* = J1,
the second-best J* is J2 (the decided default), and a contradiction means the rule would now choose J2 at the final K.
Code: `fit/d1_extra.py recheck`. RL-430.]*

*[2026-11-28, **D1-M2 for arm pairs sharing a start — DECIDED** (owner: "I approve the M2 correction"): for robustness
pairs whose same-seed fits share a start (J2_logdamp vs J2, J1_s065 vs J1, J2_s065 vs J2), M2 uses only pairs of fits
with different seeds, and the permutation null swaps arm labels within seed pairs (seed = block); J arms vs J1 keep the
decided test (no shared starts, RL-434). **Damping arm in study B — planned** (owner: "I would plan the damping study
for study B. However we still focus on study A now"). RL-435.]*

*[2026-11-28, **stages 2–4 — DECIDED** (owner: "for the clarity this final refit could be refered as stage 4"; "I approve
with your hold out design proposal"; "I approve your proposal on arms and the arm settings for the 0.65 semantics domain
weighting arm"). (1) **Stage 4** = the final refit on all data (no hidden cells) at the settings chosen in stages 1–3,
with the optional graded swap; stage 3 = the pre-registered comparisons 3a–3d. (2) **Stage-2 hold-out design:** 10
hold-out groups × 5 seeds at least at K₁, K₂ (so the approach comparison 3a, which reuses stage-2 fits, and the D1
re-check match stage 1's design); whether the refined K grid also uses 10 × 5 is open (owner asked whether 5 groups
suffice). (3) **D1 re-check arms in stage 2:** J1 and the second-best J* = idf-weighted journals (J4) in both approaches,
besides J* = binary journals. (4) **3d (semantic share 0.65)** at J* and without the journal matrix, both approaches.
`plans/ticket107_layer2/test_architecture.py/.txt` updated (always-run fits 10,177). RL-438.]*

*[2026-11-28, **stage 2 — whole grid at 10 hold-out groups × 5 seeds — DECIDED** (owner: "yes, set the whole stage-2 grid
to 10 × 5"); same 50 fits per (approach, K) as 5 × 10; held-out score SE about 25–30 % smaller (stage-1 variance
decomposition). Proposed, open (owner asked about comparing the same seeds): from stage 2 on, every between-arm membership
comparison uses only pairs of fits with different seeds and relabels arms within seed pairs (as RL-435), whether or not
the arms share starts. RL-439.]*

*[2026-11-28, **paired-seed rule for membership comparisons — DECIDED** (owner: "I approve the general paired-seed rule
from stage 2 on"): from stage 2 on, every between-arm comparison of memberships uses only pairs of fits with different
seeds, and the permutation null swaps arm labels within seed pairs, whether or not the arms share starts. Held-out
comparisons stay paired by hold-out group. RL-440.]*

*[2026-11-29, **later-stage check proposed by the owner — recorded, not designed**: compare scientometric and career
attributes of authors and author collectives in journal-shaped vs other communities, after stage 3 or 4 (owner: "Perhaps,
submitting papers to certain journals still carries some signal, yet the one our model was not purposed to
reconstruct"). Listed under NOT YET DESIGNED in the staged plan. RL-443.]*

*[2026-11-29, **D1 step 5 — owner proceeds with the rule's default** (owner: "If the final k will be in the area with frequent
journal-shaped communities, we can consider making a mechanism to prevent it or removing journal facet in the worst case.
But now I think we can proceed."): stage 2 runs at J* = binary journal matrix in both approaches. Contingency: if the
final K₁ or K₂ falls where journal-shaped communities are frequent (at the main weighting: K 20, not yet known for 14–19),
a preventing mechanism or removing the journal facet is considered. RL-444.]*

*[2026-11-29, **stage 2 — λ_child at the new K: option A DECIDED** (owner: "if under option A the compined option a + stage 2
won't require more fits than stage 1 required, we can use option a"; "yes, build the stage-2 job list with option A").
λ_child is calibrated at every new K: approach 1 K 6, 7, 32; approach 2 K 6, 7, 9–12, 32 (integers inside binary journals'
stage-1 bands, plus K 32); r grid 0 / 0.3 / 0.45 / 0.6 / 1.0 (K 32: 0 / 1 / 1.5 / 2); rule C with its amendment picks r* at
each new K; 10 hold-out groups × 5 seeds; λ_child = r × basis interpolated on log K (leave-one-out error ≤ 2 %), exact
basis from each K's r = 0 fits, actual r recorded; one submission. 2,400 fits (≈ 2,100 CPU-hours) + re-checks at K₁, K₂
(≤ 500) — below stage 1's 4,500 fits. `fit/plan.py stage2`, `fit/slurm/jobs_stage2.jsonl`, `fit/slurm/stage2.sh`.
RL-445.]*

*[2026-11-29, **stage-2 analysis written before results** (`fit/stage2_analysis.py`, RL-447): rule C at each new K, then the
K protocol D2 over J*'s coarse (stage 1) and new (stage 2) K, candidates to the owner for inspection and the text check.
**Open for the owner:** band measurement B1 (every K judged at its r*) instead of stage 0's B2 (best existence over r), because
stage 1 fitted the coarse K at r* only; B2 reported beside it.]*

*[2026-11-29, **stage-2 band measurement B1 — DECIDED** (owner: "I agree with B1"): in the stage-2 K protocol every K is judged
at its own r* (coarse K from stage 1 at r*, new K at their rule-C r*); B2 (best existence over r) is reported beside it.
RL-448.]*

*[2026-12-01, **K choice within the stage-2 band — owner's rule and K 4** (owner: "the most parsimonious model in this case
with fewer communities should be selected if it is not worse"; before concluding: "shall we inspect which checks from stage
1 or from other stages we may consider applying"; then "plese prepare the code for calibrating and fitting at k=4"). K 4 was
never fitted, so the smallest K in the band is 4 or 5; K 4 is calibrated and fitted as a stage-2 new K (option A design,
own stage `stage2_K4`, 500 fits) and the K protocol re-run over all K. K₁, K₂ not yet recorded. RL-458.]*

*[2026-12-01, **mono-domain veto from stage 2 on — DECIDED: option (a)** (owner: "I approve option a for the mono-domain
veto"): the decided mono-domain rule (2026-11-07) acts as a veto on candidate K like the ghost and alignment vetoes (a fit
fails with ≥ 1 mono-domain community; counting rule at fraction 0.2), from stage 2 on, decided before the K-4 results.
Closes the open item of RL-300. RL-460.]*

*[2026-12-02, **text check for the K choice — abstract-similarity check DECIDED; reader-based checks dropped** (owner's
critique of intruder, pair-judgement and coherence-rating designs; owner: "text similarity of abstracts is actually an
interesting and cheap approach … for a rough check it could work"; "I agree with i; no exclusion"). Question: does
co-membership at the finer K explain the text similarity of article pairs beyond co-membership at the smaller K (chance
reference, SE over hold-out groups, covered articles only). Text (i): the model's own rule applied to abstracts — P2
windows ± 1 sentence for pronoun resolution (P6 v2 coreference), then only sentences holding a focal term directly or by
replacement (P7 v2 / D14); no exclusion of sentences sharing 8-word phrases with the body (sensitivity measurement without
them). Variant with focal terms masked. Scope: only the Psychology-trial articles that entered the model. Rough lexical
version first; graphbrain version later if informative. RL-461.]*

*[2026-12-02, **abstract-similarity check — coverage handling DECIDED: option (c); Key Points included** (owner: "I approve
option c, include Key Points"). Look-ups (RL-462): abstracts are outside the model's input for 1,916 of the 2,136 model
articles (content starts at the Introduction heading); the other 220 cannot enter. Text (i) exists for 599 articles (28 %
of 2,136). Both measurements are main and read together: text (i) on its 599 articles and whole abstracts on the 1,916; a split
counts as visible in the text where both measurements agree, or where text (i) covers the communities of that split;
where text (i) does not, whole abstracts are the only text evidence, with the caveat that discipline and writing style can
drive their similarity. Coverage of each measurement is reported per community at each K. The abstract block includes Key
Points / Significance statements (authors' own summary, outside the model's input). RL-463.]*

*[2026-12-03, **degree-corrected coherence excess — added as a measurement beside the uniform-null excess** (owner: "I think we
need to have a degree corrected excess as well"). Definition GLOSSARY E9; results RL-476: approach 2's lower idea
coherence holds (28–29 % lower at K 4–6, was 30–41 %); approach 1 K 6 no longer more people-led than K 4; approach 2 K 9's
extra people-lean halves (+9 %, 2.3 SE). Fuzzy modularity on hidden ties (Q_r) not run: owner undecided, assistant
recommends not adding it.]*

*[2026-12-03, **summed-size sensitivity check of the column weight** (owner: "yes, run the summed-size sensitivity
check"). Results RL-477: memberships at K 4–6 differ by 2–3 % per article on average (main community changes for 4–6 %);
the approach and K measurements under the degree null are unchanged; the uniform-null people-lean of approach 2 K 9 is not
robust to the weight form. Main measurement (squared size) unchanged; no decision taken.]*

*[2026-12-03, **summed-size re-run of all membership-based measurements, with the seed-noise yardstick** (owner: "yes, re-run
them with summed size and the seed-noise yardstick"). RL-478: no veto, reproducibility, nesting or approach conclusion
changes; the abstract check shifts towards finer K by about one between-group SE (approach 2 K 6 / 9 clearer; approach 1
K 6 focal plain 3.0 SE). Seed-to-seed article-membership differences are about ten times the weight-form difference
(23–45 % of articles change their largest community between seeds). Main measurement unchanged; no decision taken.]*

*[2026-12-04, **planted-world test of off-diagonal links — DECIDED to plan and run while stage 3 fits** (owner: "please
make a record to plan and run planted world test for the offdiagonal values while stage 3 will be fitting"). The design
below is the assistant's **proposal**; its details are not decided. Nothing is built or run yet.
**Question.** The fitted core matrices are diagonal (off-diagonal cells at the positivity floor, a genuine constrained
optimum, RL-275), and ties between communities are reconstructed through mixed memberships (RL-275, RL-277). Is that a property
of the data (no links between communities strong enough to detect) or of the method on data this sparse (links that exist
are turned into mixed memberships)? **Hypothesis (assistant's, untested):** under KL an off-diagonal cell Z_r[k,l]
predicts ties for every member of k with every member of l; in sparse matrices most of that block is empty cells, which KL
charges in proportion to the predicted weight, whereas a mixed membership adds predicted ties for one entity only — so
on sparse data the fit prefers mixed memberships.
**World (proposal).** `fit/worlds.planted_truth` extended: approach 2's facets and relations (approach 1 as a second arm if
time allows); K_true = K₂ (the K chosen for approach 2); memberships as in the code-check world (60 % pure, 40 % mixed with
main share 0.55–0.85; degree multipliers resampled from the trial's degrees); no semantic-only or child-only community;
diagonal core cells as in the code-check world; **planted off-diagonal cells** Z_r[k,l] = ρ·√(Z_r[k,k] Z_r[l,l]) for two
community pairs in one relation; Poisson counts; the trial's missing-row shares and one hold-out group by the trial's rules.
**Arms (proposal).** Link strength ρ ∈ {0, 0.1, 0.3, 0.6} (ρ = 0: false-detection control); the relation carrying the link:
one social (article×journal, where structured starts kept a little off-diagonal weight) and one semantic (child×article);
density: the trial's ties per entity vs 4 × denser (tests the sparsity part of the hypothesis); start: the production start
(S3 10 %) vs the planted truth (whether the off-diagonal solution is a local optimum the production start does not reach,
or one the loss leaves). 5 world seeds per arm, one fit each: 4 × 2 × 2 × 2 × 5 = 160 fits on small worlds. Fit settings
as stage 3 (KL, W1, no off-diagonal penalty, the stage-3 λ at K_true). Cost measured on one test fit before submission.
**Measurements (proposal).** Per relation, after matching fitted to planted communities (matched cosines): (1) recovered
off-diagonal share of reconstructed tie weight vs the planted share; (2) the planted cell's recovered value ÷ its planted
value; (3) membership spread (entropy, largest share) of entities at the ends of planted between-community ties, fitted vs
planted — the absorption measurement; (4) closure ratio and co-membership on crossing ties — whether these standing measurements
flag missed links, which would make them a diagnostic for the real fits; (5) training loss, production start vs truth
start; (6) held-out AP, production start vs truth start. Noise yardstick: SE over the 5 world seeds; ρ = 0 arm for the
false-detection rate.
**Interpretation rule (proposal).** At the trial's density: if the recovered share reaches at least half of the planted share at
ρ ≥ 0.3, our diagonal cores are evidence against between-community links of that size, and the smallest recovered ρ is the
detection limit, reported beside the off-diagonal share; if no ρ is recovered, diagonality says nothing about
between-community links in our data — the off-diagonal share is reported with that limit, and between-community structure
is read from mixed memberships and crossing ties only.
**When.** After K₁ and K₂ are chosen (K_true depends on them), built and tested while stage 3 runs; the owner submits.
RL-479.]*

*[2026-12-04, **GLOSSARY E9 corrected** (owner: "you can correct glossary e9"): likelihood equivalence for hard partitions
only; KL as Poisson-like for weighted ties; the coherence measurements as self-pair-excluded variants; tie alignment related to,
not identical with, bipartite modularity (permutation-adjusted); fitted cores diagonal in practice; null model vs null
distribution. RL-479.]*

*[2026-12-04, **membership margins at the candidate K (cheap reporting, RL-480)**, prompted by the owner's question on the
validity of the main-community closure ratio (option b1) under a soft partition. Articles are sharp (median largest
membership 1.0; margin < 0.2 for 6–11 %), child hyperedges and journals less so (21–27 %); 13–61 % of a relation's visible
tie weight has an end with margin < 0.2. Most main-community changes between seeds are of articles sharp in each seed.
Assistant's proposal (not decided): a soft closure ratio (co-membership-weighted, no argmax) as the main form of (b1),
the argmax form beside it for comparability with earlier stages.]*

*[2026-12-04, **option (b1) run — closure measurements at the candidate K, soft form main, hard beside** (owner: "run b1 with
the soft version as main and hard beside"). RL-481: off-diagonal share 0 everywhere; soft closure ratios 0.98–1.09 in every
relation and candidate cell (no over-closure beyond 2 %); the hard form departs more (0.86–1.20) and the margin split
locates the under-reconstructed crossing weight on ties between sharply placed entities (mixed-membership mechanism). K 6 vs
K 4 changes ≤ 0.03 except article×article (soft −0.07). No decision taken.]*

*[2026-12-04, **K₁ = K₂ = 4 DECIDED; K 6 the reserve value** (owner: "you can record selecting K=4 as the main value to
proceed and 6 as the reserve value"). The owner's words name no approach; recorded for both approaches (the assistant's
recommendation was K 4 for both), to be corrected by the owner if meant otherwise. Basis, under the owner's parsimony rule
(2026-12-01: fewer communities "if it is not worse"): K 4 is in the band in both approaches with no veto failing (RL-464);
K 5 and K 6 gain no held-out semantic existence beyond noise (+2.0 ± 1.1–1.5 and +1.9–2.4 ± 1.2–1.3 ×10⁻³, RL-469 ii);
closure measurements give no reason to reject K 4 or K 6 (RL-481). Why K 6, not K 5, as the reserve: K 5 adds nothing
detectable beyond K 4 — no abstract-check excess in any plain measurement (|excess| ≤ 0.8 SE, RL-466) and its lower nesting into
K 4 is its own seed noise (noise-matched check +0.000 ± 0.010 / −0.011 ± 0.007, RL-470); K 6 adds something K 4 lacks —
approach 1 a consistent alternative cut (+0.037 ± 0.008, 4.6 SE, RL-470), approach 2 a focal-text abstract excess (+10.8
×10⁻³, 4.8 SE; 6.4 SE under summed size, RL-466/478). Against K 5: approach 1 idea coherence is slightly higher at K 5
(0.0327 vs 0.0313, RL-468), not supported by the abstract check. "Reserve" read as the value used if K 4 proves unusable in
a later stage; whether stage 3 also fits and reports K 6 as a second resolution is not decided. Consequences: stage 3
comparisons at K 4; the planted off-diagonal test's K_true = 4; re-checks "at the final K₁, K₂" (loss verdict item 6, D1
re-check) at K 4. RL-482.]*

*[2026-12-04, **owner's question raised (not decided): a penalty for under-reconstructed ties between sharply placed entities in
different communities** (owner: "shall we consider making a special penalty term which scales the penalty for
underprecicting ties between entities with high scores in different communities? So the higher is the weighted cosine
dissimilarity between community loadings and tie strength, the higher is the penalty for failing to reconstruct its
presence (and probably value)"). Prompted by RL-481's margin split. Assistant's assessment (proposal, not decided): not as a
fitting term now. (1) KL already charges under-prediction of a present tie without bound (x log(x/x̂) − x + x̂ → ∞ as
x̂ → 0) and in proportion to tie value; (2) the weight depends on the memberships being fitted, so the cheapest response is
to make the two ends' memberships more alike (lower dissimilarity → lower weight), i.e. to blur exactly the sharply placed
entities; freezing the weight from a reference fit closes that route only partly; (3) it re-weights the data towards
crossing ties, a weighting assumption the evidence does not yet support, and moves away from the O1 logic (links allowed,
not imposed; 2026-11-19); (4) the closure ratio would become a fitting target and stop being an independent check;
(5) λ, recalibration of r* and refits of the K choice. Proposed first, on saved fits (minutes, no fits): (a) held-out
existence of hidden ties by class (both ends sharp and crossing / both sharp and within / an end near a tie) against the
degree-only reference — does the under-reconstruction cost prediction?; (b) residual membership-weighted sum per pair of
communities (data minus reconstruction) — which community pairs are linked more in the data than in the model; plus the
planted off-diagonal test (above). A term only if (a) shows a cost and the planted test shows hidden links; then as a test
arm (frozen weights, judged by held-out existence over all ties and stability, closure ratio reported, not targeted).
RL-482.]*

*[2026-12-04, **measurements (a) and (b) on crossing ties run** (owner: "I agree that my proposal could have been
ill-contemplated and an alternative test is a better option. Please run a and b"). RL-483: hidden crossing ties between
sharply placed entities are ranked below the degree-only rule (AUC −0.03 to −0.07 semantic, −0.16 to −0.21 affiliation),
within-community ties above it by more; per community pair, no pair loses tie weight in the semantic relations,
article×journal or the affiliation relations (soft community pair reconstruction ratios about 0.8–1.15 or above, none below 0.8 beyond 1.4 %
of between weight); author×article and article×article redistribute weight across pairs. The penalty question stays
raised, not decided; the planted off-diagonal test remains the next evidence.]*

*[2026-12-04, **stage 3 also fits K 6 — owner's condition** (owner: "if extra fits can be run in parralel and are not
expected to take extra time, its fine to run K6 as well"). K 6 is added to stage 3 if, when the stage-3 jobs are built,
the K-6 fits run in the same submission without lengthening its expected wall time (to be checked against the cluster
limits and K-6 fit times and reported to the owner before submission); otherwise K 6 stays the reserve only.]*

*[2026-12-04, **measurement (a) re-run with the decided measures; GLOSSARY E11 added** (owner: "why did you use AUC instead of
average percision"; "'degree only' is used frequently enough to earn a place in glossary"). RL-483's (a) had used AUC and
the degree-only rule (tie counts) instead of the decided AP within tie-count classes and the degree-only reference (tie
weights); re-run RL-484, same direction of result (crossing-tie deficit −0.015 to −0.030 AP in the semantic relations,
within-community surplus +0.09 to +0.13). E11 defines both degree-only quantities and the held-out AP.]*

*[2026-12-04, **planted off-diagonal test at K 4 — built, not submitted** (owner: "please start building the planted
off-diagonal test at K4"). RL-485. Implemented as proposed with four changes put to the owner: full trial-size worlds
instead of small ones; truth source "fitted" (a real K-4 fit; production λ_child) beside "synthetic" (code-check
memberships; λ_child 0); scale-free link strength (block weight ρ × geometric mean of the two within-community blocks);
article×journal as one journal per article (its density arm is void — alternative: article×affiliation as the social
link relation). Test fits: 5–6.5 min each. Open for the owner: truth source(s), social link relation, arms; then
submission by the owner.]*

*[2026-12-04, **planted off-diagonal test — arms DECIDED, link carriers extended** (owner: "I approve other arms you
proposed but you can extent them"; "Given the testing is cheap, I'd experimented with different options in terms of
which relations can carry the link"): ρ 0 / 0.1 / 0.3 / 0.6; the link in one relation at a time, each of the five
approach-2 relations; density × 1 / × 4 (void for article×journal, one journal per article); production / truth start;
5 world seeds. Open: truth source (fitted, synthetic or both; explanation given 2026-12-04). RL-486.]*

*[2026-12-04, **planted off-diagonal test — truth source DECIDED: both** (owner: "I think we can work with both
syntetic and fitted ground truth and compare results if they are comparable"): 640 fits (320 per truth source), job list
unchanged. Correction to the 2026-12-04 explanation: the world's expected cell value is
E[x_ij] = s_r Σ_k Σ_l U^a_ik Z^r_kl U^b_jl, with the full K×K core [Correction 2026-12-08, RL-523: exact for parent × child, child × article and article × affiliation only. Article × article (unordered pairs): s_r (x_ij + x_ji) = 2 s_r x_ij with a symmetric core. Article × journal: no s_r; one journal per observed article, P(j | i) = x_ij ÷ Σ_j' x_ij'.]; the planted links are the off-diagonal cells
(0, 1), (1, 0), (2, 3), (3, 2) of the carrier relation; the diagonal-only form shown in that explanation is the ρ = 0
world. The fit's core matrices are full K×K and free (clamped at 1e-7 only; no off-diagonal penalty in these jobs), with
off-diagonal cells started at 0.1 × √(d_k d_l) in every relation (production start) or at the planted values (truth
start). Comparability caveat: the two truth sources differ in the truth AND in λ_child (production value vs 0), so a
difference between them cannot be attributed to the truth alone. Proposed, not decided: a bridging arm, fitted truth
with λ_child = 0 (production start, density × 1, 5 world seeds × 16 worlds = 80 fits, ≈ 8 CPU-hours). RL-487.]*

*[2026-12-04, **planted off-diagonal test — bridging arm ADDED** (owner: "please add the bridging arm as well"): fitted
truth fitted with λ_child = 0 (terms {}, r 0, as the synthetic arm), production start, density × 1, ρ 0 / 0.1 / 0.3 / 0.6
× the five carriers, 5 world seeds: 80 fits; the worlds are identical to the fitted-truth worlds (same seeds; checked).
Interpretation: fitted-λ0 vs synthetic = effect of the truth; fitted-λ0 vs fitted = effect of the regulariser. Total 720 fits.
Summary label "fitted_lambda0". RL-488.]*

*[2026-12-04, **D1 re-check at K 4 — jobs BUILT, not submitted** (owner: "yes, build the D1 re-check jobs at K 4"; design
RL-430, arms RL-438, K₁ = K₂ = 4 RL-482). Arms: J1 (no journal matrix), J* = J2 (binary journals; stage 1's choice,
confirmed from `d1_analysis.json` in both approaches) and second-best J* = J4 (idf-weighted journals; `second_best()` in
both approaches). λ_child: stage 1's arms shared one absolute λ_child per (approach, K) (J2's at r*, RL-375), so J1 and J4
use the K-4 J2 fits' λ_child at r*(4) = 0.3 in both approaches (approach 1 702.80, approach 2 646.13). J1 / J4 jobs are
copies of the stage-2 K-4 J2 jobs at r 0.3 with only the journal arm and the stage (`stage2_recheck`) changed (checked:
no other key differs); 200 fits; J2 reuses the 100 existing K-4 fits at r 0.3. Reader: stage folders joined by "+"
(`stage2_K4+stage2_recheck`) and fits filtered to r* (checked: 50 J2 fits per approach, 10 groups). Analysis = the decided
`fit/d1_extra.py recheck` (D1-M1, M2, M4 and the rule with K 4 as the only candidate K); as fitted (stage 1's D1 analysis
read fits without alignment). RL-489.]*

*[2026-12-04, **stage 3 — fit jobs BUILT, not submitted** (owner: "The re-check is submitted; please start building stage
3"). K 4: 350 fits (A1 both approaches, N approach 2, semantic share 0.65 at J* and without journals, both approaches;
10 groups × 5 seeds); K 6: 450 (the same + the W1 reference without journals). Every job copies the stage-2 J2 job at r*
= 0.3 (λ_child, basis, start, group, seed), only the arm changed. 3a reuses stage-2 fits; 3d's reference without journals
at K 4 = the D1 re-check J1 fits. Test fits of every new arm converged (356–540 s). K 6 under the owner's condition:
reported, not decided. Analysis: the 2026-11-02 pre-registrations (L2.4, L2.5, A1) are to be restated in the measures
decided since (AP within tie-count classes, δ = 10 % of the reference arm's gain, membership permutation test, paired-seed
rule) and put to the owner before coding. RL-490.]*

*[2026-12-04, **stage-3 analysis specification — PROPOSED** (owner: "both are submitted; please prepare the analysis
specification"): `plans/ticket107_layer2/stage3_analysis_spec.md`. Restates the 2026-11-02 pre-registrations (3a L2.5
Part 4, 3b A1 criteria, 3c L2.4) and 3d (RL-403/404/436/438) in the measures decided since: semantic-equal held-out
existence (AP within tie-count classes) and its gain over the degree-only reference; Δ paired by hold-out group, SE over
10 groups; classes with δ = 10 % of the reference arm's gain; membership change = D1-M2 permutation test (paired seeds,
9,999 shuffles) and a 5 % minimum, Track A on articles deciding; community-count comparisons as D1-M4 (Δ̄ ≥ 0.2);
captured share under KL = deviance explained c_r (D1-M3); text check = abstract-similarity level measurement. Consequences
of K₁ = K₂ and J*₁ = J*₂: no cross-fits. Context measured for A1 criterion B3: all four communities have presence ≥ 0.5
in both domains in every stage-2 J2 fit at K 4 (mean weaker-domain presence 0.909 / 0.825, approach 1 / 2). Co-author
groups of the trial build: 207 (739 tied articles, largest 159). Open for the owner: O1–O9 (spec §8, Table 6), each with
a recommendation. RL-491.]*

*[2026-12-04, **stage-3 text check — DEFERRED** (owner: "I would so far defer text check because I am not convinced how
accurate and robust is the abstract-based check"). Consequences: 3a's interpretation "equivalent + memberships changed" is
informed by M3 only for now; A1 criterion B5 is pending, so A1 can at most be "B1–B4 met, text check pending"; 3c's
"redundant with team shape → owner decides after the text check" is decided by the owner without it or waits.
Specification revised (`stage3_analysis_spec.md`, revision 2): O4 proposal → count of two-domain communities tested
like the other counts (0.2 per fit); O8 proposal → tie-weighted derived author membership; O9 withdrawn as posed (the
placed rule was replaced by the coverage rule, RL-345; the M2 article set is decided per comparison, RL-410) and replaced
by the banding of the per-entity comparison; one-sided bounds written as Δ̄ − 1.833 SE. Disclosure: while computing the
semantic gains at K 4 for O1 (approach 1 0.0286, approach 2 0.0273; δ options 0.00279 / 0.00286 / 0.00273), the 3a M1
difference was also computed before δ was fixed: approach 2 − approach 1 −0.0013 ± 0.0004 (SE over 10 groups); the class
is "equivalent" under each of the three δ options, so O1 cannot change the K-4 class. RL-492.]*

*[2026-12-04, **stage-3 analysis — O1, O3, O4, O6–O9 DECIDED** (owner: "O1. I approve the proposal"; "O3. Isn't it more
simple to have 2 arms one for a and one for b unless one option is evidently more justified?"; "O4 I approve your revised
proposal, though I think that failures of individual criteria should also be flagged"; "O7 I approve your
reccomendation"; "O6 I approve, if you envision no better alternatives"; "O8 a great revised proposal! I approve it"; "O9
I approve the corrected proposal"). O1: δ of 3a = 10 % of the mean of both approaches' semantic gains. O3: B1 read both
ways ((a) with the 10 % minimum, (b) interval above 0 only), disagreement flagged. O4: B3 = count of communities present
≥ 0.5 in both domains, "fewer than A0" by the C7 rule; every A1 criterion's failure flagged. O6: 0.2 per fit (the
noise-derived alternative is a detection limit, reported beside). O7: no correction across comparisons. O8: tie-weighted
derived author membership, unweighted reported. O9: bands by the relations both approaches share. Open: O2 (current
proposal: non-inferiority decides B2 and B4, equivalence verdict reported beside). `stage3_analysis_spec.md` revision 3.
RL-493.]*

*[2026-12-04, **stage-3 analysis — O2 DECIDED** (owner: "O2 I approve, please write the analysis code"): non-inferiority
decides A1 criteria B2 and B4 (Δ̄ − 1.833 SE > −δ, δ = 10 % of A0's value); equivalence verdict reported beside; a gain
beyond δ shown. All of O1–O9 now decided (O5 deferred). Analysis code being written. RL-494.]*

*[2026-12-04, **stage-3 analysis code written** (owner: "please write the analysis code"): `fit/stage3_analysis.py`,
tests `fit/tests/test_stage3_analysis.py` (12 known-answer tests pass), job `fit/slurm/stage3_analysis.sh K` (the owner
submits after the stage-3 post-processing of that K). It implements spec revision 3 with O1–O9 as decided and reuses the
decided D1 code unchanged (classes, permutation tests, D1-M2 with paired seeds, D1-M4). Choices the spec did not fix,
made in the code and put to the owner: (1) team-shaped test counts only co-author groups with ≥ 2 covered articles, as
D1-M4 counts journals; (2) people coherence uses the social entities of the approach's full data for every arm, so N and
J1 get a measurement of whether they group co-authored / same-journal articles without seeing those ties; (3) the stability
gate is computed in the analysis with aggregate.py's rule, because the D1 re-check fits (stage2_recheck) are not
aggregated; (4) **spec inconsistency, owner to confirm**: §2 M2 lists journals among the facets matched in 3a, while C6
(RL-410 (b)) excludes the journal facet from matching in every comparison; the code decides with C6 (journal excluded)
and reports Track A with journals in the matching beside. Cheap reporting extras added (auto-accepted rule): M4 chance
reference (derived memberships shuffled over persons), B3 continuous measurement classified at 10 % (reported only), c_r of
every relation per comparison. Plumbing stand-in (3 groups; stage-2 J2 fits at other r relabelled as stage-3 arms; numbers
meaningless, not read): every path runs (108 s + 20 s); hidden reference cells identical in both approaches; band tie
counts identical in both approaches for every facet; 207 co-author groups over 739 articles. RL-495.]*

*[2026-12-04, **stage-3 analysis — journal matching in 3a M2 DECIDED** (owner: "I approve your reccomended approach for
journals"): communities are matched without the journal facet (C6, RL-410 (b)) in 3a as in every comparison, so 3a and
D-d at J1_s065 (no journal facet) use the same matching; Track A with journals in the matching reported beside. Code
already does this. RL-496.]*

*[2026-12-04, **stage 4 — multi-seed design DECIDED; number of seeds to be justified** (owner: "I approve having the
multi-seeds design for stage 4. However, I think that we should be able to justify the n of seeds we use."): the stage-4
final refit on all data (C4, 2026-11-09) is fitted with many seeds per approach instead of 5, so that modes among the
seeds and per-entity measurements across seeds can be estimated; the reported model stays as decided in C4 unless decided
otherwise. Owner's view on the measurements: "I agree that measuring and comparing membership distribution is better than
measuring and comparing ranks". **Open:** the number of seeds S and its justification (proposal to the owner: a mode
of frequency f seen at least twice with probability 0.95 — f 0.10 → S 46, f 0.05 → S 93 — plus the precision of
per-entity shares, plus a check after fitting: the share of held-out seeds that fall into modes already found,
Calatayud et al. 2019, PRE 100:052308; or stabilisation of the consensus, Brunet et al. 2004, PNAS); which measurements —
the two-way measurement per entity (within-fit mixedness + seed disagreement, Lin 1991 decomposition) and its order are NOT
yet official (owner: "on making the reading above official once we are sure we are on the same page"); the 20-seed
planted add-on (discussion later). Matching consistency and modes on the saved stage-2 fits: RL-497.]*

*[2026-12-05, **stage 4 — S = 50 seeds per approach at K 4, approved on the owner's condition of a proper
justification** (owner: "If you can provide proper justification for 50 fits per approach for stage 4, then I approve
it"); justification given to the owner (RL-498); if the owner does not accept it, this entry is withdrawn.
(1) **Precision:** SE of an entity's average membership over seeds ≤ 0.05 for the median entity of every facet (a 95 %
interval of about ± 0.1, the resolution the measurements use: leader class "mixed" = top two within 0.1; margin bands 0.1 /
0.2 of RL-480). Input: stage-2 spread within a hold-out group (same data, 5 seeds; per entity the largest SD over
communities), medians at K 4 — approach 1: organisations 0.360 → S 52, authors 0.291 → 34, journals 0.223 → 20,
articles 0.155 → 10, child 0.051, parent 0.036; approach 2: journals 0.221 and organisations 0.220 → 20, others ≤ 7.
At S 50 the largest SE is 0.051 (approach 1 organisations). (2) **Modes:** a mode reached by 10 % of seeds is seen at
least twice with probability 0.97 (5 %: 0.72); stage 2 found no mode among 50 K-4 fits per approach (frequency < 6 %,
95 % bound). (3) **Check after fitting:** Calatayud et al. (2019, PRE 100:052308) stopping score — share of held-out
seeds that fall into modes found among the others; pre-registered top-up of 50 seeds if below 0.9. (4) **Cost:** 100
fits ≈ 10–17 CPU-hours. K-6 reserve, if used: S 100 (medians need 31–75 seeds; small modes of 4–6 % in stage 2). The
reported model stays as decided in C4. Owner asked whether choosing the reported fit by mode is "tuning the seed";
answer given (choice by training loss = part of fitting; by mode or typicality only if fixed in advance and blind to
the measurements; by the measurements = tuning), no decision. Summary of the two-component measurement for an independent check by
another model (owner's request): `plans/ticket107_layer2/two_component_reading_triangulation.md`.]*

*[2026-12-05, **stage 4 seeds — DECIDED: 75–100 seeds per approach at K 4** (owner: "I think for stage 4 we could afford
to run 75-100 fits per each of K4 approaches. Its better to have more fits than to have underreported modes"); replaces
the conditional S = 50 of the previous entry. Value proposed within the range: **100** — a mode reached by 5 % of seeds
is seen at least twice with probability 0.96 (0.89 at 75); SE of the median entity's average membership ≤ 0.036 in every
facet (approach 1 organisations; 0.042 at 75). The check after fitting (Calatayud et al. 2019 stopping score) is kept.
Cost ≈ 20–35 CPU-hours for 200 fits. K-6 reserve, if used: 100 per approach. Staged plan updated
(`plans/ticket107_layer2/test_architecture.{py,txt}`: stage 4 200 fits, K-6 reserve 200 conditional). RL-499.]*

*[2026-12-05, **stage 4 seeds — DECIDED: 100 per approach at K 4** (owner: "I approve 100 seeds"); staged plan
updated. **Terms for the two-component measurement** (owner: "restart disagreement is nice, instead of within-fit mixdness
I'd use within-fit membership mixdness, so make it more clear"): the two parts are named **within-fit membership
mixedness** (mean entropy of the entity's memberships within each fit) and **restart disagreement** (generalised
Jensen–Shannon divergence across restarts, in bits). The measurement itself is still a proposal (revisions from the
triangulation, RL-500, to be folded in before it is made official). Divergence vs distance explained: GLOSSARY E12.
RL-501.]*

*[2026-12-05, **two-component measurement documented** (owner: "Could you please document the 2-component reading of the
instability on git?"): method note `plans/ticket107_layer2/two_component_reading.md`, revision 2 — revision 1 (the
reviewed summary) plus the revisions from the triangulation (RL-500) and the owner's names for the parts (RL-501).
Status: proposal, not adopted. RL-502.]*

*[2026-12-05, **planted off-diagonal test at K 4 — results** (owner: "please report on the planted off-diagonal test";
720 fits, all converged; RL-503). (1) In the three relations with a leaf facet (parent×child: parents; article×affiliation:
organisations; article×journal: journals — facets in no other approach-2 relation) planted links are never kept in the
core: U_a Z U_bᵀ = U_a (U_b Zᵀ)ᵀ, so any core is equivalent to a diagonal one with the link moved into the leaf
entities' memberships (observed: their largest membership falls by 0.06–0.21 with ρ). Diagonal cores there say nothing
about between-community links, and leaf-entity mixedness cannot be told apart from a link. (2) article×article: recovered
at ρ 0.6 (0.78–0.93 of the planted share), partly at ρ 0.3 (0.15 fitted truth, 0.84 synthetic), not at ρ 0.1; unrecovered
links lower the soft closure ratio by 0.19–0.28, which the real fits do not show (1.06). (3) child×article: recovered only
with the child similarity term (0.39–0.42; 0 without it), and links of ρ ≥ 0.3 otherwise distort the communities (matched
cosine 0.17–0.44); denser data (× 4) or the truth start recover more, so on trial-density data the production start
misses a lower-loss solution there. (4) False detection: none at ρ 0 except one dense fitted-truth world ending in a
solution with a lost community and a spurious child×article link (loss 1.4–2.0 % higher). Proposals (not decided): an
Explanations entry for the leaf-facet identity; the two-component measurement to note that within-fit membership mixedness of
leaf entities includes any between-community links; the penalty question (2026-12-04) — the test gives no sign of hidden
links in the non-leaf relations of the real fits.]*

*[2026-12-05, **community links vs mixed memberships — agenda DECIDED** (owner: "I agree with the proposed agenda"), after
the owner's question whether CNMF can tell a tie between communities from an entity with memberships in both (GLOSSARY
E13). Agenda: (1) **seesaw measurement** on the saved stage-2 fits, per community pair and relation — is a pair reconstructed below
its data share in one relation and above it in another relation of the same facet (a community link absorbed into mixed
memberships of a facet that takes part in several relations)? Calibrated on the planted worlds (RL-503 fits). (2) For the
**single-relation facets** (parents, organisations, journals), where a community link and mixed memberships are the same
fit: the **admissible-link range** (largest community link compatible with the number of pure, well-observed entities)
and the **homogeneity measurement** (dispersion of entities' cross-community shares), on saved fits, at several minimum tie
counts. Then proposals 2 (consistency of an entity's memberships across its relations) and 3 (planted bridging entities)
to be discussed. **Terminology rule (owner):** "if you use word link, the reader should understand which link do you mean
at that moment: between communities in core tensor Z, between entities, the link in data or the link we reconstruct";
"better to overexplain than underexplain". Terms fixed in GLOSSARY "Ties, community links and mixed memberships —
terminology" (12 terms) and E13; "link" alone = community link (off-diagonal core cell). Measurements descriptive, no
decision rule. RL-504.]*

*[2026-12-05, **community links vs mixed memberships — agenda point 1, results** (RL-504; measurements only, no fits;
descriptive, no decision). Terms as GLOSSARY "Ties, community links and mixed memberships": community link = off-diagonal
cell of a relation's core matrix Z^(r); tie = non-zero data cell; membership-weighted sum for community pair (k, l)
(formerly "between-community tie weight"; RL-541) = the sum of the cell values of relational matrix X_r (observed: D) or
X̂_r (reconstructed: R), each cell weighted by the product of its two ends' fitted memberships on k and l. (1) **Seesaw measurement** (community pair reconstruction ratio β, seesaw score; GLOSSARY terms 9–10).
Calibration on 160 planted fits: it detects a child×article community link absorbed into mixed memberships at ρ 0.1–0.3
(fitted truth: the planted pairs' score above the no-link 95th percentile in 90–100 % of cases toward parent×child, other
pairs 0–5 %), and an article×article one at ρ 0.1–0.3 (80–100 % toward article×affiliation, but other pairs 15–20 %); it
cannot see a community link absorbed into a single-relation facet (organisations, journals: 0–20 %). Real stage-2 K-4
fits: no child×article score above the no-link 95th percentile (approach 2: 0 of 300 (fit, pair) scores; approach 1:
0 of 300); article×article → article×affiliation (approach 2) is concentrated on community pair {1, 2} (78 % of fits,
9 of 10 groups above the no-link 95th percentile), but the no-link worlds built from the real fits under-reconstruct the same
pair in 4 of 5 worlds (β 0.79–0.90), the real deficit (0.016 of article×article tie weight) equals the largest no-link
deficit (0.015) and is half a planted ρ-0.1 community link's (0.027–0.054 per pair), and article×affiliation
over-reconstructs almost every pair in the real fits (β 1.08–1.15). Interpretation: no sign of an absorbed community link beyond
what the model does without one. (2) **Single-relation facets** (GLOSSARY term 12). λ_max (largest admissible
community link) is an upper bound that holds for planted community links of ρ 0.1–0.3 (excludes the true link in 0–2 of
20 (fit, community) cases) but fails at ρ 0.6 (fitted truth, n_min 2: 25–30 % for parent×child and article×affiliation,
5 % for journals; synthetic parent×child, n_min 2–5: 65–75 %; gaps up to 0.17); in no-link worlds it
admits 69–100 % of the cross-community tie cells as a possible community link, so it rarely excludes anything. The φ
ratio falls as a planted community link grows, but its level depends on the world (no-link worlds 1.04–2.54 at n_min 2),
so it does not measure a link share. Real values: approach 2 parents, organisations, journals: 81–100 % of cross-community
tie cells link-compatible; φ ratio 1.17–1.99. Approach 1 organisations (author×affiliation): λ_max 0.10–0.13 against a
cross share μ 0.20–0.27, so at least about half of their cross-community tie cells are entity-level (mixed memberships or
bridging organisations), φ ratio 2.1–3.8 — no approach-1 planted calibration, and the bound's failure at strong links
leaves this provisional. Open for the owner: whether these measurements enter the method note; whether an approach-1 planted
check is wanted; proposals 2 and 3 of the agenda.]*

*[2026-12-06, **triangulation brief for the community-link absorption measurement** (owner: "Have we triangulated this
multirout interpretation? If no, could you please write on git a summary of your idea for triangulation?"): not
triangulated before; brief written for an independent reviewer, `plans/ticket107_layer2/community_link_absorption_
triangulation.md` (RL-509). The interpretation stays a proposal until the review is back.]*

*[2026-12-06, **external review of the absorption / seesaw brief** (owner: "The review is located at triangulation on
community link absorption on git. what do you think on it?"; RL-510): the reviewer finds the mechanism plausible but
not derived — the split between the two ends, "each loading stops short" and the seesaw itself are possible outcomes, not
necessary ones; the stated gradient omits the λ_child term; β compares shares, not absolute amounts; the yardstick
(5 worlds, pooled, per score) is an exploratory reference, not a calibrated threshold; diagonal cores need an
optimisation diagnosis. My assessment: accepted except two points already met (bootstrap over worlds; real missing rows
and hold-out rules kept). β's normalisation is negligible here: per relation, total reconstructed ÷ total data tie
weight is 0.987–1.007 on the saved K-4 fits, because generalised KL with a per-relation core preserves each relation's
total at a stationary point. Derived: each entity's relation-weighted residual tie total across its relations is zero
at a stationary point, so offsets between relations always exist at entity level; the seesaw reads whether they
concentrate on one community pair beyond no-link worlds. Next steps proposed, not decided: cheap revisions (a)–(f)
without fits; more worlds and non-diagonal-start refits (g)–(h) need the owner's permission. The interpretation stays a
proposal.]*

*[2026-12-06, **review checks (a)–(f) done; (g)–(h) built for CSF** (owner: "I approve tests a-f as well as g-h. If csf
is needed let me know"; RL-511/512): β now uses absolute pair-attributed amounts (difference from the RL-504 share form
≤ 0.018 in s on real fits); conclusions unchanged — no child×article seesaw in real fits; article×article →
article×affiliation pair {1,2} robust to the attribution but matched by no-link worlds; the approach-1
author×article → author×affiliation signal depends on the attribution (27 vs 5 of 300). Per-entity stationarity identity
confirmed (weighted residual across relations ≈ 0.1–0.4 % vs 10–60 % per relation). Off-diagonal core gradients positive
in every real fit (local optima). Correction: the child×article ρ-0.6 drop in planted detection is community loss, not
core recovery. New uncalibrated measure γ (off-diagonal gradient) lower in real fits than in 5 no-link worlds in four
relations — weak links or misspecification, open. GLOSSARY E14 and brief version 2 revised. CSF: 410 fits
(`fit/slurm/absorption_review.sh`) for the owner to submit.]*

*[2026-12-07, **review checks (g)–(h) done** (owner: "The csf job has beem performed. Please report on the results and on
what follows from them."; RL-513): 410 CSF fits, all converged. (h) Real data, K 4: production cores are diagonal in
effect (off-diagonal share of reconstructed tie weight 0.0000 in every relation); holding every core diagonal changes
the training data loss by +0.4 (seed-pair median 1.0) and leaves memberships unchanged (matched cosine 0.98); starting
with off-diagonal cells at 50 % they close again (loss +0.7 / +2.0, never lower in approach 1); random starts end with
some links open at a clearly worse loss (+25 / +35, about 10 × the seed-pair 95th percentile) and lower held-out
existence (−0.013 / −0.015, 4–5 seed SDs). So the diagonal cores are a property of the loss landscape at K 4, not of the
10 % start; in the fits all reconstructed values in cells joining entities of different communities are carried by memberships. Planted, cores held diagonal: the
loss barely separates a community link from mixed memberships in article×article (+0.7 at ρ 0.6, 0 at ρ 0.3), while in
child×article a truth-started fit is about 13 lower than production beyond the no-link difference (ρ 0.6), so the
production start can miss a better full-core solution there; the real-data starts tried are not truth-like, so this
cannot be excluded for real data. γ in diagonal fits flags a strong planted link (article×article ρ 0.6: −0.32 at the
planted cells) but not a ρ-0.3 one (+0.02); real diagonal fits have γ > 0 in every cell. (g) 50 no-link worlds: pooled
reference 0.032, family-wise 0.083; planted detection (20 worlds) repeats the RL-512 pattern with narrow intervals, but
non-planted pairs in link worlds also exceed at up to 20 % (vs 5 %): the measurement locates the relation pair better than
the community pair. *[2026-12-09 correction, RL-527: wrong baseline. The pooled line is 5 % only on average over cells; per (relation pair, dimension pair) cell its no-link rate is 0–80 %. Against the same cells in no-link worlds, non-planted pairs exceed at their own no-link rates (observed 7, 11, 16, 14, 9, 14 vs expected 6.0, 6.0, 16, 16, 8.9, 9.7); statement withdrawn.]* **Revision of RL-504/RL-512:** the real article×article → article×affiliation signal at pair {1,2}
is NOT matched by no-link worlds once there are 50 of them (real median fit maximum 0.078 reached by 1 of 50 worlds;
pair-{1,2} score above all 50 *[2026-12-09, RL-527: per-cell result only. Family-wise over the 84 cells (real cell median vs no-link world maxima): p 0.16 raw, 0.77 with each cell scaled by its no-link spread — not significant; {1,2} is exploratory.]*; article×article reconstructs 0.81 of the pair's attributed tie weight vs 1.02 in the worlds,
5th percentile 0.85); γ in article×article, article×affiliation and article×journal is lower than in all 50 worlds.
Size comparable to a weak planted link (ρ 0.1–0.3 by the score, weaker than ρ 0.1 by β and γ). Two explanations remain
and are not separable with worlds drawn from the model itself: a weak community link carried in memberships, or
structure the K-4 model does not represent. Proposed next steps, not decided: a cheap read at K 6 on saved fits and a
content inspection of communities 1 and 2; misspecified no-link worlds if the owner wants a calibration; brief version 3
for a second review round (owner's call). The approach-1 author×article → author×affiliation signal stays
attribution-dependent (35 vs 6 of 300), none above the family-wise reference.]*

*[2026-12-07, **triangulation kept parsimonious; substantive interpretation of (g)–(h); next steps sorted** (owner: "I do not
have a subscrition for the model performing triangulations ... We should approach triangulation somewhat
parsimoniously. ... Triangulation in my opinion (you can disagree/partially agree) is primarily for complex chains of
mathematical claims"; "what do the findings of the test mean substantively? What do we already know and what should we
explore next? ... distinguish the necessary analysis from things merely satisdying curiosity - the latter can be
dropped"; RL-514). Owner's rule: triangulate sparingly, short inputs, mainly mathematical claim chains (my partial
agreement: also a short non-obvious math-to-interpretation step; empirical claims are checked by planted / null worlds).
Proposed, not decided: no second review round of brief v3 (its mathematical claims are checked numerically). Substantive
interpretation: at K 4 the model describes four overlapping communities, never communities joined by community links; relations
between communities must be read from mixed members; for co-authorship a community link and overlap are equivalent in
the data (planted Δ 0.7 on ≈ 1,500), for semantics a strong link would distort communities but the real data show none;
single-relation facets: link = mixedness (RL-503/504); communities 1 and 2 share more co-authorship than four overlapping
communities generate (weak, ρ 0.1–0.3 equivalent), not mirrored in shared organisations. Next steps proposed: NECESSARY —
proposal 3 (planted bridging entities: does a fitted mixed membership mark a genuine bridge or an absorbed community
link? design first, ≈ 100–200 small CSF fits), then proposal 2 (cross-relation support of an entity's mixedness, saved
fits, calibrated by proposal 3), method-note wording (owner's decision), {1,2} as one line in the stage-3/4
interpretation; DROP (curiosity) — K-6 read, misspecified worlds, separate content inspection of 1 and 2, γ calibration
against misspecification, approach-1 attribution and planted check unless approach 1 is reported, second review round.
Order: stage-3 analysis, proposal-3 design for approval, proposal 2.]*

*[2026-12-07, **communities described as latent dimensions; K recheck and loss comparisons** (owner: "I'd rather think
of them as dimentions/latent interaction spaces ... distinguishing what we are detecting in terms of cnmf apparatus from
potential theoretical interpretations ... should try to align with how cnmf works"; "do we need to recheck anything for
different K to see if non-diagonal solutions could have ended up with smaller or equivalent loss/prediction accuracy?
... for equal K we can use loss to compare some models options?"; RL-515). **Terminology (owner):** at the apparatus
level community k = latent dimension k (column k of every factor matrix, row / column k of every core); entities have
loadings, not set membership; theory measurements kept apart (GLOSSARY entry "Community (latent dimension) k"). Proposed,
not decided: no K recheck for the K-4 analysis — K 13 (RL-280) and K 4 (RL-513) agree (structured starts end diagonal;
random-start links come with higher training loss and lower held-out scores); a small K-6 start check (≈ 40 fits) only if
K 6 is used; unreachable better solutions cannot be excluded by start tests at any K. Training loss compares fits only
for the same problem (same loss cells, relation weights, loss form, regulariser, K), judged against the seed spread;
otherwise held-out scores; at equal loss the diagonal core (K vs K² cells) is preferred.]*

*[2026-12-07, **proposal 3 built: planted mixed entities ("planted bridges")** (owner: "I think now we can move towards
proposal 3 Please prepare the csf code"; RL-516). **Question:** an entity whose loadings are spread over two latent
dimensions — is it a genuine bridge, or a nearly single-dimension entity that took up tie weight a community link
(off-diagonal core cell) would otherwise carry (RL-512/513: near-equivalent in loss for article×article)?
**Worlds** (`fit/planted_offdiag.make_world`, new spec key `bridges`; absent = worlds unchanged, three world hashes
identical before / after): as the planted community-link worlds (fitted truth, production start, density × 1,
production λ_child, K 4), plus, before ties are drawn, split loadings for chosen entities of one facet. With column
weights w_k (`measures.column_weights`) and weighted loadings
$$y_{ik} = U_{ik}\,c_k,\qquad c_k = w_k / \lVert U_{\cdot k}\rVert,\qquad T_i = \textstyle\sum_l y_{il},$$
a chosen entity with main dimension a and partner b (pairs {0,1}, {2,3}, as the planted links) gets
$$y'_{ia} = (1-m)\,T_i,\qquad y'_{ib} = m\,T_i,\qquad y'_{ik} = 0\ \text{otherwise}$$
(total weighted loading unchanged; realised partner share m ± 0.001 after column weights are recomputed). Chosen: 10 %
(at least 20) of the entities with main share ≥ 0.9 and ≥ 2 ties (all relations, training + held out). World 1:
articles 158 of 1,581 eligible (median 35 ties), children 4,426 of 44,264 (median 2), organisations 48 of 478 (2),
journals 20 of 61 (3). **Arms** (stage `planted_bridges`, 100 fits): A — bridges alone, facet article / child /
organisation / journal × m 0.25 / 0.5 × worlds 1–10 (80); B — article bridges × m 0.25 / 0.5 plus an article×article
link at ρ 0.3 on the same pairs (where such a link was mostly absorbed: kept share 0.15 ± 0.09, RL-503), worlds 1–10
(20). References without new fits: stage `planted_offdiag` no-link worlds 1–10 (same truths, same entities pure) and
link worlds per carrier. Child bridges ignore word similarity, so λ_child works against them (production setting).
**Measurements plan** (proposed, to be coded while the fits run; dimensions matched by `worlds.matched_cosines`):
necessary — R1 sensitivity: bridges' fitted partner share vs the same entities in the no-bridge world (paired median
difference) and vs the pure entities not chosen (AUC), by tie-count band, yardstick = spread over the 10 worlds;
R2 false mixing: pure entities' fitted partner share in the link worlds vs the no-link world of the same seed (median
shift; share ≥ 0.25), yardstick = no-link world spread; R4 arm B: bridge-vs-pure AUC with the link present vs arm A, and
the link's outcome class vs article×article ρ 0.3 worlds without bridges. Conditional on R1–R2 overlapping — R3
(= proposal 2) cross-relation support of mixedness for articles and children; R5 for organisations and journals,
whether the articles tied to a mixed entity are themselves split over the two dimensions. **Built:**
`fit/planted_bridges_jobs.py` → `fit/slurm/jobs_planted_bridges.jsonl` (100 distinct job ids, no overlap with any
earlier list), `fit/slurm/planted_bridges.sh` (13 tasks × 8), `fit/run_fit.py` also saves `truth_U.npz` for bridge
worlds; smoke test 3 jobs at 40 epochs (child, journal, arm B) wrote every file, arm-B truth off-diagonal only in
article×article (0.18 of the largest diagonal cell), 2.2 GB peak. Cost ≈ 10–15 CPU-hours. Not submitted. Arms, shares,
fraction, thresholds and measurements are proposals, not decisions.]*

*[2026-12-07, **proposal 3 submitted; approach 1 not covered; what separates a community link from mixed loadings
outside single-relation facets** (owner: "I have submitted the task. 1. I noticed that your test may not account for
author facet present in approach 1. Why? 2. ... what allows us to make such a distinghusing for non-leaf facets and their
entities? Shouldn't triangulation through other facets also lead to a similar distinghushing problem?"; RL-517).
**Submitted** (owner): stage `planted_bridges`, 100 fits. **(1)** The planted-world code is approach-2 only (truths and
relations, RL-485); approach-1 planted checks were open (RL-504) and sorted as needed only if approach 1 is reported
(RL-514), which stage 3a / stage 4 leave open; the design report should have said so. Untested in approach 1: authors
(two relations), co-authorship link in author×article, approach-1 organisations (RL-504 provisional measurement). Proposed,
not decided: approach-1 arm (`approach` world-spec key, default 2; truths stage-2 approach-1 K-4; λ_child 702.80):
no-link 10, author bridges 2 shares × 10, organisation bridges 2 × 10, author×article link ρ 0.3 10 = 60 fits
(optionally author×affiliation link 10), ≈ 8–10 CPU-hours (approach-1 stage-2 K-4 fits: median 8.0 min vs 6.6);
recommended now. **(2)** Concept entry GLOSSARY E15: shared loadings + per-relation cores + non-negativity make the
rewrite of a community link into mixed loadings cost in the entity's other relations (compensation would need a negative
core cell); triangulation does not in general bring back the single-relation problem (a loading on l predicts ties to all
of dimension l, nothing cancels), but does when (i) every core factors as Z^(r) = M_a D_r M_bᵀ with one non-negative
matrix per facet (exactly the same fit as overlapping dimensions; single-relation facets are the special case),
(ii) entities have few ties in their other relations, (iii) the fit does not find the better description (diagonal in
effect; seesaw only). Algebra checked numerically (identities to 1e-16; Z⁻¹ has −0.3). **R5 corrected:** a mixed
single-relation entity has tie cells in both dimensions by construction, so R5 = the existing homogeneity measurement
(term 12), calibrated on arm A organisation / journal bridges against the article×affiliation / article×journal link
worlds (no new fits).]*

*[2026-12-07, **approach-1 bridges arm APPROVED and built** (owner: "I approve the approach-1 arm, please build it";
RL-518). Stage `planted_bridges_a1`, 60 fits, worlds 1–10 (truth: stage-2 approach-1 K-4 fit of hold-out group
(s − 1) mod 10, lowest seed): no-link 10; author bridges × m 0.25 / 0.5 (20); organisation bridges × m (20); author×article
link ρ 0.3, no bridges (10). Approach-1 production settings from the stage-2 approach-1 spec.json (as approach 2 except
basis 2342.6778, λ_child 702.80). World 1: authors 647 of 6,467 eligible (10,052 entities; median 2 ties), organisations
129 of 1,286 (2,511; median 4); realised partner share = m; author×article link ρ 0.3 = 0.229 of the relation's expected
tie weight, other relations diagonal. Code: world spec key `approach` (default 2; approach-2 worlds byte-identical, three
hashes), `run_fit` asserts world and job approach agree, `fit/planted_bridges_jobs.py --arm a1` →
`fit/slurm/jobs_planted_bridges_a1.jsonl` (60 distinct ids, no overlap), `fit/slurm/planted_bridges_a1.sh` (8 tasks × 8);
the submitted approach-2 list untouched (read by line; regenerated byte-identically). Smoke test 3 jobs at 40 epochs:
all outputs, 2.3 GB peak. True loadings of the no-link / link worlds = the source fit's (`fitted_truth(ws, 4, 1)`;
truth_U.npz is saved for bridge worlds only). Not included: the optional author×affiliation link worlds (10 fits,
`--with-affiliation-link`), not separately approved. Not submitted.]*

*[2026-12-07, **link vs mixed loadings: worked example re-explained and corrected; planted bridges (approach 2)
COMPLETE** (owner: "0. is article*article a proper example ... 1. you claim that Moving the link into the articles'
loadings keeps article×article unchanged. How does it work for a relation with entities from 2 facets? 2. why to keep
child×article unchanged as well, its core tensor would have to become Z⁻¹"; then "please be careful with language ...
My knowledge of matrix algebra is limited ... please reexplain"; RL-519). **Correction:** the RL-517 example (a link
Z = [[1, 0.3], [0, 1]] in article×article moved into the articles' loadings "keeps article×article unchanged") was
wrong: in a relation of a facet with itself the mixing enters both ends, (U M) D (U M)ᵀ, so multiplying article rows by Z
gives within-A ties 1.09; mixing imitates only core matrices M D Mᵀ (symmetric; cross cell ≤ √(Z_kk Z_ll)), e.g.
[[1, 0.3], [0.3, 1]] by rows (0.988, 0.152) / (0.152, 0.988); co-authorship stronger across than within cannot be
imitated, so article×article alone can show such a link; planted links (ρ ≤ 0.6) were below the limit. The conclusion
holds: undoing a mixing in the facet's other relations needs a negative core-matrix cell (between two facets: Z⁻¹ =
[[1, −0.3], [0, 1]], worked cell by cell with articles at the row end of child×article and article×journal; same facet:
M⁻¹ = [[1.036, −0.159], [−0.159, 1.036]]). GLOSSARY E13 dated correction note (the RL-518 reply had said this was done
before it was); E15 orientation note and same-facet paragraph. Planted bridges approach 2: 100 / 100 fits finished, no
errors (last 19:45); approach-1 arm submitted by the owner, 8 / 60 at this check. Not yet read (owner: discussion first).]*

*[2026-12-08, **planted bridges approach 2: measurements R1, R2, R4, R5** (owner: "please report on the approach-2 planted
bridges results"; RL-520). `fit/planted_bridges_readings.py` over 100 bridge fits + 20 no-link + 300 link fits of stage
`planted_offdiag` (fitted truth, production start, density × 1, production λ_child; link worlds 1–20); all converged.
Measure: fitted partner share p_ib (weighted membership share, GLOSSARY term 14, on the true partner dimension; per-facet
Hungarian match on cosine of weighted columns; equal to the joint match in every fit that kept all communities).
**R1** (arm A; median over worlds 1–10 [min, max]): AUC bridges vs unmixed (same fit) article 0.923 [0.879, 0.948] /
0.995 (m 0.25 / 0.5), child 0.698 / 0.820, journal 0.745 / 0.871, organisation 0.720 / 0.879; size recovered for
articles (0.190 for 0.25, 0.503 for 0.5); same entities in the no-link fit 0.000, unmixed entities' paired change 0.000;
sensitivity rises with tie cells (child 21+: 0.973 / 0.997); bridges with fitted share < 0.01 (child 0.55 at m 0.25)
≈ chance that all drawn tie cells fall in the main dimension (0.75² = 0.56). **R2** (unmixed entities with partner share
≥ 0.25, no link → ρ 0.1 / 0.3 / 0.6, worlds 1–20): one-relation facets journal 0.072 → 0.18 / 0.38 / 0.57, organisation
0.079 → 0.18 / 0.36 / 0.50, parent 0.055 → 0.15 / 0.32 / 0.47; articles clean under article×affiliation /
article×journal / article×article links (≤ 0.027 vs 0.007; article×article ρ 0.6 kept in core 20 / 20) but not under
child×article (0.017 / 0.063 / 0.229; 7 / 20 communities lost at ρ 0.6); children 0.037 → up to 0.28. Overlap AUC
(bridges m 0.25 vs unmixed of the link fit): journal 0.68 / 0.54 / 0.40, organisation 0.64 / 0.52 / 0.40 (no link 0.76 /
0.74) — E15 prediction measured. **R4** (arm B): bridge AUC 0.896 vs 0.923 (paired −0.032, 9 / 10 lower; m 0.5 −0.007,
10 / 10), bridges' fitted share unchanged; link absorbed in 20 / 20 (recovery 0.00 in 18) vs link alone 1 kept / 9
absorbed (recovery 0.17 [0.00, 0.80]); unmixed articles with share ≥ 0.10 0.024 → 0.081 — the link moved into unmixed
articles' loadings; one fit per world (fit-to-fit noise unmeasured). **R5** (term 12): links move φ ratio towards 1 and
link-compatible share to 1 (organisation 1.53 → 1.14, 0.77 → 1.00 at ρ 0.6); bridges do not move it (organisation
1.52 / 1.51, 0.78; journal shifts in the link direction, = link ρ 0.1) because planting moves pure entities to a cross
share near μ, narrowing the spread. **Proposed, not decided:** method-note points — articles: mixing readable as genuine
except under child×article links; one-relation facets: "mixed entity or community link"; few-tie entities reported by
tie-count band; diagonal core matrix does not exclude a link between dimensions sharing mixed entities. R3 (proposal 2)
triggered for articles under child×article links and children (R1–R2 overlap), design first, saved fits. Fixed: R2
summary keys = union over worlds (organisation AUCs had been dropped). Approach-1 arm 16 / 60 finished.]*

*[2026-12-08, **planted bridges approach 2: AP replaces AUC as the primary separation measure; RL-520 conclusions
corrected** (owner: "why did you again used auc instead of ap given we have sparse matrices?"; RL-521). The RL-516 plan
and RL-520 used AUC, against the decided measure (AP within tie-count classes, AUC beside only; design doc 2026-11-13,
GLOSSARY E11; same error as RL-483 → RL-484): bridges are 10 % of eligible entities and 77–97 % of unmixed entities
have fitted partner share < 0.01, so AUC was dominated by easy negatives. Now: AP of bridges (positives) against
unmixed entities (negatives), score = fitted partner share rounded to 3 decimals, within tie-count bands 2 / 3–5 /
6–20 / 21+ weighted by bridges; chance = weighted bridge prevalence (0.10; journals 0.40); unrounded AP and AUC beside.
**R1** AP (m 0.25 / 0.5): article 0.723 [0.659, 0.778] / 0.971, child 0.235 / 0.400, journal 0.683 / 0.822 (chance
0.40), organisation 0.320 / 0.570; child 21+ tie cells 0.859 / 0.967, 6–20 0.437 / 0.679. **R2 overlap** (bridges m
0.25 vs unmixed of the link fit; no link 0.735 [0.690, 0.790] articles): article×affiliation / article×journal links
0.707–0.724 (within range); article×article 0.640 / 0.539 / 0.700 (ρ 0.1 / 0.3 / 0.6); child×article 0.629 / 0.351 /
0.139; organisation 0.358 → 0.181 / 0.118 / 0.092 (chance 0.10); journal 0.668 → 0.551 / 0.467 / 0.356 (chance 0.40).
**R4** AP arm B 0.543 vs arm A 0.723, paired −0.187 [−0.258, −0.067], 10 / 10 worlds (m 0.5: −0.047, 10 / 10).
**Corrections to RL-520:** (1) arm B — "bridges remain detectable, loss within world spread" withdrawn: the AP loss
exceeds arm A's world range; the most mixed-looking articles include many unmixed articles carrying the absorbed link.
(2) articles are clean under two of four carriers (affiliation, journal), not three: absorbed article×article links
(ρ 0.1–0.3) lower AP. (3) children / organisations weak (AP 0.24–0.57 vs chance 0.10); proposed band for child mixing
interpretations: 21+ tie cells, not 6+. Unchanged: one-relation facets not separable (now at or below chance at ρ ≥ 0.3);
Tables 3 and 6 (no AUC). Script header states the measure.]*

*[2026-12-08, **explanation file questions: source of the tie formula, the "relation scale" s_r, "mixing"** (owner:
"1. ... Why does reconstructing an entity value require to account for loadings of the related values? And more
importantly what is the source of the information on which this claim is based? 2. What is the function/purpose of
relation scale sr? How did we get this? 3. what did you mean by mixing ... define this term in the beginning of the file
or edit the text"; RL-522). (1) The model reconstructs cells (ties between a row and a column entity), not entity values;
source: `fit/loss.py` `cell_values` (row × core matrix, summed against the other row) and `fit/model.py`; form inherited
from chunk13 (collective NMTF); literature: tri-factorisation Ding, Li, Peng & Park (2006, KDD), collective
factorisation of related matrices Long, Zhang et al. (2006, ICML) — existence, titles, venues web-checked; Long et al.'s
exact formula and full author list not checked. (2) **Correction:** the fitted model has no s_r; it exists only in the
planted-world generator (Poisson mean s × U Z Uᵀ, s by bisection to the real relation's number of tied cells; folded
into the stored truth Z_true = Z × s / fro [2026-12-08, RL-523: on the data's scale for 3 of 5 relations only; article × article is half the data's scale, article × journal is z / fro]). It entered GLOSSARY term 2 and the "Community (latent dimension) k" entry
in RL-504 by copying the worlds' formula (design doc 2026-12-04, correct for worlds); both entries corrected with a dated
note. A common factor of a relation is absorbable into its core matrix. (3) Explanation file revised: "Key terms"
section (mixed entity; facet-wide mixing with mixing matrix M; rename / stretch is not a mixing; undoing = M⁻¹;
facet-wide vs planted bridge), Part 1 point 3 (source, no s_r, why both ends), Part 4 names the mixing matrices.]*

*[2026-12-08, **general tie formula for K dimensions; audit of s_r and of the planted truth's scale** (owner: "am I
right that it also has a more general way to formulate it, given the method deals with any K number of communities ...
How does it look in a more general way?"; "great vigilance! Please check the text and potentially code pieces to check
that we do not have misuse of sr"; RL-523). (1) x̂^(r)_ij = Σ_{k=1..K} Σ_{l=1..K} U^(a)_ik Z^(r)_kl U^(b)_jl (K × K
products; K diagonal, K² − K community links; no links: Σ_k U_ik Z_kk U_jk); added to the explanation file, Part 1
point 3, with a K = 3 example. (2) Text: fitted-model definitions free of s_r since RL-522; D1's s_r (realised share)
is a symbol clash, not a misuse; the world formula E[x_ij] = s_r x_ij (2026-12-04 entry, RL-487) is exact for parent ×
child, child × article, article × affiliation only (article × article: s_r (x_ij + x_ji); article × journal: one journal
per observed article, P(j | i), no s_r) — dated notes added there and at the RL-522 statements of Z_true. Code:
`make_world` stores the truth half the data's scale in article × article and as z / fro ("scale only") in article ×
journal; only readers are affected (the fits learn the right scale), and among true shares only the articles'. Measured
(approach-2 no-link bridge fits; scratch, no fits): true partner share of article bridges 0.236 / 0.481 stored vs 0.249 /
0.499 corrected (planned 0.25 / 0.5); unmixed-article sets Jaccard ≥ 0.976; R1 article AP m 0.25 0.723 → 0.737 (paired
mean +0.008, SE over worlds 0.012), m 0.5 0.971 → 0.972; **smallest joint matched cosine 0.746 / 0.743 → 0.904 / 0.904
(+0.13 to +0.21 in all 20 article-bridge fits)**. Not affected: bridge planting (source cores), per-facet matching,
true link shares (from z), code-check worlds, non-article facets. Records resting on the joint cosine ("community lost"
< 0.5) not yet re-checked: planted off-diagonal measurements (79 of 1,005 fits lost, 36 in [0.30, 0.50)), RL-503, RL-512 and
its amendment, RL-520/521 R2 "communities lost" counts and R4 classes. **Proposed, not decided:** F1 helper
`truth_on_data_scale` (article × article (z + zᵀ) s / fro; article × journal z / (fro × mean row total)) used by
`make_world` and the readers; F2 re-run of `planted_bridges_readings` (420 fits, ≈ 20 min on 12 cores; my attempt was
blocked by the session's permission check) and of the planted off-diagonal measurements (1,005 fits); F3 s_cal for the
world's calibration scale in new text, s_r kept for D1.]*

*[2026-12-08, **planted truth on the data's scale: helper DECIDED, re-readings built; s_cal defined** (owner: "F1 how
comprehensive the hepler is as compared to rerun alternative? if it is expected to produce equivalently correct results
helper is ok"; "F2 please provide the code so I could submit it to csf. If no csf needed you can act"; "F3 ok but what is
planted world's calibration factor s_cal?"; RL-524). F1: `fit/planted_offdiag.py` `truth_on_data_scale` (article ×
article Zt + Ztᵀ; article × journal Zt ÷ (fro × mean row total of U Zt Uᵀ over observed articles)) is applied in
`make_world` (world.json gains "truth_scale": "data"); `saved_truth_on_data_scale` converts the truth_Z.npz of earlier
fits (floor cells → 0, convert, floor again); used by `planted_bridges_readings.load`; readers that regenerate worlds
(planted_offdiag_analysis, community_link_readings, absorption_review_checks) get it from make_world. Equivalence with
the rerun alternative: the data and the fits do not depend on the stored truth (it is computed after the ties are
drawn), so regenerating worlds or refitting would give the same fits; helper on the saved truth vs the corrected
make_world's regenerated truth: identical (maximum difference 0.0) in 10 / 10 fits (fitted / synthetic truth, no link /
article×article / article×journal links, truth start, density × 4, bridging arm, bridge worlds). Exception not covered by
any helper: the 320 truth-started fits started from the old truth (article × article core matrix ½ ×, article × journal
≈ 1/46 × (fitted truth) or ≈ 58 × (synthetic truth)); only a refit changes that. The journal correction is an
approximation in both routes (the expected journal cell divides each row by its own total). F2: one CSF job,
`fit/slurm/truth_scale_rereadings.sh` (planted off-diagonal measurements then planted-bridges measurements; old outputs copied to
RDS `readings/*_pre_rl523.*`), for the owner to submit; smoke test: new code = scratch numbers (4 bridge fits), one
"community lost" fit 0.393 → 0.493. F3: s_cal = the calibration scale of a planted world's Poisson relation (the code's
s), set by bisection so the world relation has the real relation's number of tied cells (× density); none in article ×
journal; no counterpart in the fitted model; s_r stays D1's realised share.]*

*[2026-12-08, **why s_cal differs; orientation on community links vs mixed memberships** (owner: "I have submitted the
job"; "what is the purpose of having different s values?"; "could you please orient me where are we now in the process
of exploring the sesaw & tie vs mixed memebrship mechanisms? What we already know what remains to test?"; RL-525). s_cal
holds each world relation's number of tied cells at the real relation's (× density); it differs between relations
(own tie counts and planted totals: world 1 parent × child 534.1 … article × article 35.1), falls when a link is planted
so that the link moves ties between blocks without adding ties (article × article ρ 0.6 35.1 → 21.8; child × article
ρ 0.6 474.5 → 296.3), is ≈ 4 × in the density-×4 arm, varies slightly between worlds, and is 0.0003–0.006 in
synthetic-truth worlds (larger loadings); it never enters the fit. Orientation (summary of RL-503–524, no decision):
settled — single-relation facets cannot separate link from mixedness; absorption costs in multi-relation facets and can
show as a seesaw; seesaw measurement calibrated (approach 2); diagonal cores are a loss-landscape property at K 4; planted
bridges: articles mostly separable, children only from many tie cells, journals / organisations not. Open, in proposed
order: re-readings (running), owner's re-examination of the bridges report, approach-1 bridges measurements (fits complete),
R3 = proposal 2 design, method-note wording, {1,2} as one stage-3/4 line; RL-514 drop list proposed, not decided.]*

*[2026-12-08, **seesaw: relation pair vs dimension pair; "structure the K-4 model does not represent"** (owner: "1. what
do you mean by It finds the right relation pair better than the right pair of dimensions. 2. what do you mean by or
structure the K-4 model doesn't represent;"; RL-526; scratch measurements of saved results, no fits). (1) A positive seesaw
score claims a relation pair (link in r, absorbed by the facet r shares with r′) and a dimension pair {k, l}. Fitted-truth
link worlds (20 per cell, planted pairs {0,1}, {2,3}): when the under-reconstructed relation is not the carrier, 2–6 % of scores
exceed the no-link line (0.032; 5 % by construction) — the relation pair is reliable; non-planted dimension pairs exceed
in 9–21 % (RL-513), but 70 of these 71 hits (ρ 0.1–0.3) occur in worlds where a planted pair also exceeds (a side-effect
of the link, not independent false alarms); the highest-scoring pair is a planted one in 20 / 20 (child × article →
parent × child, → article × article) and 18 / 20 (article × article → article × affiliation) worlds at ρ 0.1–0.3 (chance
≈ 7 / 20); ρ 0.6: 12–13 / 20. So "every pair above the line" over-reads dimension pairs; "the top pair" locates the
linked pair at weak links. Limit: every non-planted pair shares one dimension with each planted pair, so a preference
of the side-effect for pairs sharing a dimension is not testable in these worlds. Real approach 2, article × article →
article × affiliation (50 fits): {1,2} above the line 42 / 50, median 0.071, top pair in 39; {0,2} 13 / 50, −0.051, top
in 9; {1,3} top in 2; others ≤ 1 / 50 — one main pair plus a weaker one sharing dimension 2 (side-effect or a second
excess, not separable). *[2026-12-09 correction, RL-527: the 5 % / chance-1/3 baselines were wrong. Against the same cells in no-link worlds the non-planted hits are at their no-link rates (no side-effect); the co-occurrence count is uninformative (planted pairs fire in almost every link world); top-pair chance = no-link share 18 / 36 / 19 of 50, not 1/3; the {1,2} cell exceeds the line in 9 of 50 no-link worlds, not 2–3.]* (2) No-link worlds are drawn from the fitted K-4 model (its loadings, diagonal cores, ties
independent given the loadings), so exceeding all 50 shows only that the data differ from the fitted model: (a) a weak
community link (expressible at K 4, absorbed) or (b) structure outside the model's form — e.g. a further dimension
between 1 and 2 (co-authorship circle without own organisations / topics) or blocks of ties from prolific authors / teams
publishing in both (article × article ties are shared authors; damped by 1/(n_p − 1) but still blocks), which the model
cannot generate without a separate dimension. Separating checks (content inspection, K-6 read, misspecified no-link worlds)
are on the RL-514 drop list, not decided. Job 26123985 finished 21:28 (both steps written).]*

*[2026-12-09, **seesaw line, multiple comparisons, "are 1 and 2 linked", structures outside K 4; correction of RL-513 / *[2026-12-09, RL-529 language clean-up: "co-authorship" here = shared-author ties of the article×article matrix (same person on two articles; GLOSSARY term 17); "trial articles" = articles of the Psychology data set (term 15).]*
RL-526** (owner: "1. how sound isin your opinion our method when we use 95 percentile which renders 5% of scores to be
above the threshold? Shall we consider at least using 99th percentile? What are the pros/contras? 2. have you accounted
for potential multiple comparisent problem and using holm, bonferoni or smth similar? I do not insist that they should be
used, but I would consider their applicability 3. do I correctly understand that in real data under K=4 we have 2
communities linked? 4. are structures the model under K=4 cannot represent hypothetical (can exist and planted worlds test
showed that they are not represented by the model) or we suspect/know thet they exist in our data?"; RL-527; scratch
measurements of saved results, no fits). **Correction:** the pooled line (0.032) is 5 % only on average over the 84 cells
(relation pair × dimension pair); per cell its no-link rate is 0–80 % (no-link worlds inherit the real fits' pattern per
dimension pair). Against the same cells: non-planted pairs in link worlds exceed at their no-link rates (no spill-over;
RL-513's "relation pair better than community pair" and RL-526's side-effect measurement withdrawn); top-pair chance is the
no-link share (18 / 36 / 19 of 50), so the dimension pair is located well for child × article → parent × child and
article × article → article × affiliation links, not informatively for child × article → article × article. (1) q99
(0.054) vs q95: fewer chance exceedances per score (0.84 vs 4.1 per fit) but still 0–5.5 % per relation pair, 58 % of
no-link fits with ≥ 1 exceedance, and weak article × article links lost (31 → 17 of 40 at ρ 0.1); proposed (not decided):
read each score against its own cell (empirical p-value), claims about real data family-wise, percentile lines only as
plot markers. (2) Family-wise reference existed (RL-511/513, max statistic, Westfall & Young 1993) but the {1,2} headline
was per cell. Bonferroni / Holm (1979) need p < 0.05/84 = 0.0006 → ≈ 1,700 worlds; normal p-values unusable (skewed); BH
(1995) same limit. Max statistic on real cell medians: {1,2} 0.071, per-cell p 0.02, family-wise p 0.16 (raw) / 0.77
(scaled by each cell's no-link spread) — not significant; exploratory. Four cells into child × article ({1,3}, {2,3},
from article × affiliation and article × journal) survive (scaled p 0.02): negative scores, not seesaws; real child ×
article β 0.999 / 0.994 vs world refits 0.959 / 0.950. (3) No: cores diagonal; {1,2} is a possible co-authorship excess
(β 0.81 vs worlds 1.02; article × affiliation 1.08 vs q95 1.055), not significant after correction, not separable from
misspecification. (4) The planted worlds never contained such structures; non-representability follows from the model's
form. Blocks of co-authorship ties exist by construction (an author's n ≥ 3 articles); more dimensions: some evidence (K 6
adds an abstract-check excess, RL-466/482; article × article soft closure 1.060 → 0.992, RL-481); other real-vs-world
differences exist (child × article cells; γ lower in three relations, RL-513). Their role in {1,2} untested; separating
checks on the RL-514 drop list; offered: count of authors with ≥ 3 trial articles and their blocks' tie-weight share
(saved data, counts only).]*

*[2026-12-09, **per-cell seesaw measurement DECIDED; author-block analysis** (owner: "1. I agree with Reading each cell *[2026-12-09, RL-529 language clean-up: "co-authorship" here = shared-author ties of the article×article matrix (same person on two articles; GLOSSARY term 17); "trial articles" = articles of the Psychology data set (term 15).]*
against its own no-link distribution would. But be careful with the interpretation - what would such comparicent mean
mathematically and substantively 2. you can make the analysis you rproposed related to count the trial's authors with 3
or more articles and the share of co-authorship tie weight their blocks carry, overall and between dimensions 1 and 2. But
please explain what is its purpose: what it can show"; RL-528). **Decided (owner): each seesaw score is read against the
same cell (relation pair × dimension pair) in the no-link worlds**, p_c = (1 + #worlds with score ≥ T_c) / (1 + W), T_c
= median over real fits. Interpretation recorded with it: a model check (parametric-bootstrap style) of "the fitted K-4
description without links is the whole truth", not a test of a link; one-sided (a seesaw needs s > 0 and small p);
conservative (median of fits vs single-fit worlds); resolution 1/51; conditional on the fitted dimensions; a small p
admits a link, structure outside the model, or differences between world generation and real data; family-wise
reference for claims about real data (proposed in RL-527, not part of the owner's words). Example: score 0.033 has p ≈
0.18 in article × article → article × affiliation {1,2} but ≈ 0.78 in child × article → article × article {2,3}.
Author blocks (`fit/author_blocks.py`, saved build + 50 approach-2 K-4 fits; counts and shares only): 158 of 10,052
authors have ≥ 3 trial articles (max 17); their blocks touch 840 of 1,107 tie cells and carry 36 % of co-authorship tie
weight (6+ articles: 10 %). {1,2}: 58 % [47–66] of its attributed tie weight from block authors (overall 36 %, other
pairs and within dimensions 30–39 %, {0,2} 53 %); half from 14 [10–18] authors vs 27–29 for same-size pairs {0,3},
{1,3}; effective number 32 [25–45] vs 71–75 [56–89]. Concentrated pairs {1,2}, {2,3} under-reconstructed (0.81, 0.88), {0,2}
concentrated but 1.05 — no relation established with six pairs. Side result: the reconstruction puts 0.1–0.4 % of each
pair's data weight back on the tie cells themselves — β compares dimension-level totals; blocks act only through
loadings; planted worlds draw co-authorship cell by cell (no blocks), so every article × article calibration assumes
less clustering than the data (36 % of weight in blocks). Interpretation (descriptive): the {1,2} excess sits in co-authorship
carried by few authors with several articles — fits (b2) "a few authors / teams bridge 1 and 2" better than (a) a
dimension-level link; cause not established; {1,2} exploratory. A decisive test needs fits (refit without the largest
blocks, or planted worlds with blocks), not proposed.]*

*[2026-12-09, **language clean-up; data provenance and generality of RL-527/528** (owner: "0. we should again make a
language clean up. you need to abandon term trial article or define it. Like wise it is unclear what do you mean by a
block touching 3/4 of the tie cells. Also it is not clear how coauthorship ties are defined. Are they ties in
article*article relational matrix? It is also not clear from your text whether the results you got are from planted
worlds or from K4 fits. I think it is essential for us to understand which results are based on whcih data and how they
can be generalized: for the method we use or for the data we use"; RL-529; no new computation). GLOSSARY terms 15–19
added: Psychology data set (replaces "trial articles"), person, shared-author tie (replaces "co-authorship tie": same
person on two articles, a tie of approach 2's article × article matrix), block of a person / block author ("a tie lies
in a block" = the two articles share a person with ≥ 3 articles), data provenance (A data only, B real fits, C planted
worlds; method vs our data). Provenance of RL-527/528: block counts and block share (A); {1,2} reliance on block authors,
concentration, tie-cell part of the reconstruction (A + B, no planted worlds); {1,2} excess and its p-values (B against
C); per-cell baselines, planted vs other pairs, top-pair chance (C). Method-level: per-cell p is a model check; pooled
lines mislead when worlds inherit the fits' per-pair pattern; a rank-K reconstruction of a sparse relation reconstructs
between-dimension amounts, not which pairs are tied; planted worlds without person blocks understate the clustering of
any shared-author relation; Bonferroni / Holm need thousands of worlds. Data-level (Psychology data set, approach 2, K 4,
these dimensions): block numbers, the {1,2} excess and its concentration, the four child × article cells, the planted
detection rates. Thesis line reworded with "share more authors".]*

*[2026-12-09, **language rules; {1,2} thesis line corrected** (owner: "so far you tend to overinvent and overintroduce new
conceptual entities … we can use authors with >2 papers instead of block authors"; RL-530; no computation). Decided:
"block author" / "block of a person" retired → "authors with more than two articles" / "the set of all article pairs
written by an author with more than two articles" (above and in RL-528/529 the old words mean exactly these); new
concepts only through a "Proposed concepts" section at the end of a response; SESSION_PROTOCOL §L. The RL-529 thesis line
("share more authors than four overlapping dimensions generate") is replaced: the fitted model reconstructs 81 % of the
shared-author tie weight attributed to dimensions 1 and 2, refits of no-link worlds a median 102 % (q05 85 %);
exploratory, not significant over 84 cells; 58 % of that weight from authors with more than two articles (36 % overall),
half of it from 14 authors vs 27–29 for pairs with similar tie weight. Proposed, not decided: keep or drop "shared-author
tie" and the (A)/(B)/(C) labels.]*

*[2026-12-09, **terms decided; levels of explanation drafted** (owner: "article*article tie is a better word use - far more
exact"; "we better not use provenance labels"; RL-531). "Shared-author tie" above (RL-529/530) = article×article tie;
"(A) data only / (B) real fits / (C) planted worlds" above = the full names without letters. Owner's four explanation
levels (mathematical, model, research, theory) in SESSION_PROTOCOL §L item 7, draft; refinements and Lean tiers proposed
in RL-531, not decided.]*

*[2026-12-09, **explanation levels refined; new-measure approval rule; approach names** (owner: "when you consider a new
measure, you should firstly receive my approval"; "I agree with author-facet approach and article*article approach
namings"; RL-532). Approach 1 = author-facet approach, approach 2 = article×article approach (GLOSSARY term 20).
SESSION_PROTOCOL §L items 7–8. Lean + Mathlib installed in `~/lean_pilot` for a pilot (claim to be chosen with the owner).]*

*[2026-12-09, **"reading" replaced by measure / measurement / interpretation** (owner: "Measures are instruments like AP
which have their values. Measurements are procedures we do after fit in which we apply the measures"; RL-533). Above, the
"seesaw reading" = seesaw measurement (the seesaw score is its measure); "per-cell reading" = the per-cell comparison with
no-link worlds (a measurement); "reading R-A" = interpretation R-A. GLOSSARY term 21.]*

*[2026-12-09, **planted bridges, author-facet approach: results** (owner: "yes, adapt the script and report the results";
RL-535; saved fits). Planted worlds only (author-facet approach, K 4). The planted author×article link is absorbed in 10 / 10
worlds (core share 0.000 vs 0.229) and shows as a seesaw author×article → author×affiliation with a positive score in 10 / 10
worlds on both planted pairs; author bridges never give a positive seesaw score, organisation bridges a weak opposite one
in 1–3 / 10. Entity-level bridge detection is weak (AP authors 0.25 / 0.44, organisations 0.20 / 0.38, chance 0.10), and
after an absorbed link bridges are nearly indistinguishable from link-made mixing among authors (AP 0.12 / 0.21).
Homogeneity measurement: organisations respond to the link, not to bridges. No decision.]*

*[2026-12-09, **real author-facet K-4 fits vs the arm's no-link worlds** (owner: "yes, compare the real fits against these
no-link worlds"; RL-536; no fits). 17 of 60 cells beyond all 10 worlds, mostly from a relation-wide mismatch: the worlds'
refits over-reconstruct author×article (β 1.12–1.22) where the real fits do not (0.96–1.11), so these worlds are not an
adequate yardstick for author×article cells. Seesaw shape only weakly: author×article → author×affiliation {0,2} +0.033
(planted link at ρ 0.3: +0.088 / +0.148); no family-wise signal. No decision; options listed in RL-536.]*

*[2026-12-09, **author-facet no-link worlds: why they miss the real author×article relation** (owner: "yes, run the first
check on saved fits"; RL-537; saved fits). Authors with one or two ties (7,466 of 10,052) come out of the world refits much
more mixed than in the real fits the worlds were generated from (main share < 0.9: 0.45 vs 0.08 at one tie, 0.39 vs 0.29 at
two), and 25–35 % change main dimension; articles do not. Consistent with independent redrawing of authors' ties losing
the real clustering (not proven). These worlds are not an adequate reference for author×article seesaw cells; the RL-536
cells are not read as evidence about our data. No decision.]*
*[2026-12-09/10, **RL-538–543 (owner's section-by-section review of the RL-538 research-level summary).** Decided (owner's
words): "under-/over-reconstructed" (RL-539); β_r{k, l} = "community pair reconstruction ratio" (RL-540); GLOSSARY term 6
= "membership-weighted sum for community pair (k, l)" and values belong to relational matrices X_r / X̂_r, not to
relations (RL-541/542; older records rewritten). Approved and run (RL-543): soft measurements for single-relation facets —
(A) soft spread ratio of entities' partner profiles, (B) held-out comparison of "K blocks" (pure entities + community
links) vs "individual distributions" (mixed entities), partners' profiles fixed. Real fits: journals (both approaches)
and organisations with ≥ 10 tie cells (author-facet approach) are better described individually (B +0.05–0.06 nats per
hidden tie cell for journals, 55–65 % of the block gain; A 1.7–2.4); small organisations undecided; uncalibrated (no
planted check; leakage caveat). Proposed, not decided: replace λ_max by B with A beside it (RL-542); calibration on saved
planted worlds offered.]*
*[2026-12-10, **RL-544 calibration of options A and B** (owner: "yes, calibrate A and B on the planted worlds"). B is read as
excess over a blocks null (null "individual − blocks" < 0); real excess > 0 for journals and organisations in both
approaches (RL-543's "inconclusive" / "α-dependent" corrected); leakage small; both measures fall with link strength and
stay > 0 while mixed entities exist; bridges not detected. Real journals and article×affiliation organisations sit near the
ρ 0.3 worlds — consistent with, not evidence for, a link. Proposed (not decided): stage-3 reporting as above; λ_max dropped.]*
*[2026-12-10, **RL-546 model level of the owner's point 2.1** (pairs of communities vs all at once; "k–m and l–m linked,
k–l not"). Model facts: the core matrix is estimated jointly and has no higher-order terms; only the measures are pairwise.
In a same-facet relational matrix (article×article, U Z U^T) absorbing links into mixed memberships needs Z positive
semidefinite; with Z_kl = 0 that is Z_km²/(Z_kk Z_mm) + Z_lm²/(Z_ll Z_mm) ≤ 1, so an open configuration is identified when
strong (constructed check: absorbed exactly up to 0.72, residual 0.3 % of the squared norm at 1.28; closed triangle at 0.8
absorbed). Two-facet matrices: always absorbable. Factor-analysis analogy (ΛΦΛ^T) holds in form for same-facet matrices;
differences: non-negativity, Φ semidefinite vs Z unconstrained, several matrices share U, two-facet matrices. Leakage
(constructed, noise-free, mixed entities present): a link k–m raises seesaw scores of pairs sharing one community with it
by 19–26 % of the linked pair's score; open configuration gives {k,l} 17 % (same-facet design, ρ 0.3; ≤ 0 at 0.6) or
44–48 % (two-facet design); no leakage with pure entities only. Consequences: planted worlds need open and closed
configurations with mixed entities; a pair's score is to be compared with the pairs sharing a community (proposed, not
decided). `fit/model_level_joint_links.py`, `fit/results/model_level/`.]*
*[2026-12-10, **RL-547**: RL-546 maths checked (numerical + SymPy): determinant condition, sufficiency for the open
configuration (explicit S), Gram-matrix argument and factor-analysis bound confirmed; corrections: U S ≥ 0 (not S ≥ 0)
required; links always movable into loadings only in two-facet matrices; exploratory vs confirmatory factor analysis;
closed-triangle absorbability shown only at 0.8; relative link strength scale-free only in same-facet matrices (two-facet:
geometric mean √(Z_kl Z_lk/(Z_kk Z_ll))). "Leak", "open/closed configuration" withdrawn pending owner approval.]*
*[2026-12-10, **RL-548**: owner approved relative link strength (GLOSSARY 22) and named open / closed community triads
(GLOSSARY 23). Attribution spillover / spillover ratio not approved, to be elaborated. RL-547's worked example corrected
with fitted values (an X1 cell's under-reconstruction goes 44 % to the linked pair {k,m}, 43 % to {l,m}, 4 % to {k,l}).
Owner's concern recorded: attributing a score to a link needs calibration whose external validity is limited.]*
*[2026-12-10, **RL-549**: E15's "negative cell" claim proven under stated conditions (pure entities in every community of
the facets involved; the other matrix's core diagonal) via the monomial-inverse lemma; checks numerical + SymPy. Owner
separated the article's needs from mechanism research and asked whether planted worlds can be judged: literature tools
(posterior predictive checks, network GOF, plasmode, specific utility, ADEMP) refute or show robustness, never certify.
Proposals 1–3 (observable checks, no-link range, conditional reporting rule) not decided.]*
*[2026-12-10, **RL-550**: owner's notation rules (relational matrix = two facets by default; X_{r1}, X_{r2}). E15
corollary not independently checked (gap U_A′ = U_A S filled by a rank argument); Lean offered. Research-level role of
planted worlds proposed: failure demonstrations and effect directions (no realism needed) vs power / null /
interpretation (realism needed); resampling yardstick and world-family reporting proposed, not decided.]*
*[2026-12-10, **RL-551**: E15 core step Lean-checked (anchors stay pure; fit/lean/AnchorsStayPure.lean); known in stronger
form as NMF uniqueness with separable / sufficiently scattered factors (cite in the method note). Real-data yardstick =
existing 50 stage-2 fits per approach (+100 stage-4 seeds); no resampling (owner). No-link worlds re-roled as defeaters of
link claims; kinds of link claim and the 3-step rule proposed, not decided.]*
*[2026-12-10, **RL-552**: final E15 step follows in two lines from pinned loadings; no further Lean. Open claims not in the
literature: size of the absorption cost (approximate fits), near-pure entities, same-facet PSD condition, measure
properties. Link-claim wording recast as discrimination between link and no link per world type (proposed, threshold
undecided); "defeater" withdrawn.]*
*[2026-12-10, **RL-553**: literature read at theorem level — no contradiction. Cite Saha et al. 2025 (single-matrix
non-identifiability; uniqueness only among constrained alternatives) and Huang et al. 2014 via Fu et al. 2019 (pinning);
collective corollary not found, short. Single-relation-facet pairs: non-discrimination in principle; open maths = size of
the seesaw in approximate fits.]*
*[2026-12-10, **RL-554**: identifiability reference file `plans/ticket107_layer2/identifiability_results.md` (R1–R9;
literature vs derived vs open). Collective corollaries R5 (two-facet) and R6 (same-facet) Lean-checked. "Reach" withdrawn:
reproducibility without a link is read through the decided empirical p (RL-528); α to be decided with point 2.6; like-for-
like comparison (real median of 50 fits vs single world fits) flagged.]*
*[2026-12-10, **RL-555**: R4–R8 all proven (R4–R6 Lean; R7 written + SymPy; R8 SymPy). Recommendation (not decided):
no proof of R7′ (R6 covers article×article) and no approximate-fit bound now. Reverse direction (memberships → link)
proven impossible exactly when both facets have pure entities (R10, Lean `no_exact_spurious_link`); real fits show no
fitted links (RL-513), so the seesaw is read in the absorption direction only. Seesaw (measurement on two relational
matrices) vs absorption (interpretation) clarified; names for the reverse direction proposed.]*
*[2026-12-11, **RL-556/557**: literature names checked; owner decided "rotational ambiguity between the core and the factor
matrices" (GLOSSARY 26) and "false between-community link" for planted worlds (GLOSSARY 27). Seesaw name: candidates
considered, recommended "cross-relation local misfit" (SEM local fit); not adopted yet.]*
*[2026-12-11, **RL-559**: glossary entry structure approved for the backstage GLOSSARY (owner); term 10 (seesaw)
restructured as the pilot. **Future task (owner):** a smaller glossary for the article submission with essential
definitions only.]*
*[2026-12-11, **RL-562**: proofs and checks moved to `plans/ticket107_layer2/proofs_and_checks.md` (anchors per claim;
GLOSSARY links to them). New: R11 (no rigid rotation except relabelling with pure entities), S1/S2 (per-matrix totals and
per-entity residual balance: exact only at an interior stationary point; children have a small λ_child term through the
column norms). GLOSSARY E13–E15 and terms 7–10, 22, 25–27 brought in line.]*
*[2026-12-11, **RL-563**: review point 2.general2 answered (procedure, three jobs of planted worlds, yardstick quality,
circularity: channels act toward missed links). PROPOSED, awaiting owner: P1 (truth mixing vs world score, scratch), P2
(two-generation calibration, ≈ 200 CSF fits), P3 (re-estimation check, article×article approach, scratch).]*
*[2026-12-11, **RL-564**: P1 and P3 run on saved fits. P1: no detectable relation between a world's truth mixing on
{k, l} and its seesaw score (median per-comparison Spearman 0.002, null 90 % range ±0.035); implied reference shift from an
absorbed link ≤ 0.009 vs reference spread 0.021. P3: articles and children re-estimated like their source fits; low-tie
organisations, journals and parents more mixed after refit. P2 recommended not now (owner to decide).]*
*[2026-12-11, **RL-565/566**: re-estimation checks redone with soft measures (overlap, JS, concentration) plus a real
seed-to-seed yardstick. Low-tie entities lose concentration in world refits (systematic, absent between real seeds);
articles are recovered in worlds (overlap 0.92–0.96) more faithfully than real seeds agree (0.70–0.82): the worlds may be
easier than the real data. Offered: second refit of the no-link worlds (20 CSF fits) for a like-for-like comparison.]*
*[2026-12-11, **RL-568**: second refits (20 fits) show two fits of a model-generated world agree far more than two real
fits with different seeds (articles 0.97–0.99 vs 0.70–0.82): the worlds are easier than the real data, and real K-4
solutions depend on the seed. Low-tie spreading in worlds = entities left without ties by the tie redraw (≈ 40 % of
one-tie entities). PROPOSED (not decided): degree-preserving world generation.]*
*[2026-12-11, **RL-569**: degree-preserving no-link worlds designed (PROPOSAL, `plans/ticket107_layer2/degree_preserving_worlds.md`).
Found while designing: current worlds compress tie counts — real per-tie weights fall with tie count, the world turns
weight totals into tie counts, so articles with 6–20 real ties get 2.4× more ties in the world. Proposed: worlds
conditioned on every entity's real tie count (swap chain), arms W1 / W2, checks C1–C4, then 80 fits.]*
*[2026-12-11, **RL-570**: degree-preserving worlds implemented (`fit/degree_worlds.py`); checks C1–C4 pass (sampler exact on
small cases, tie counts exact, chains mix within 25 sweeps). W0 worlds carry more within-community ties than the real data
under the same memberships (+0.04 to +0.11); W2 close to the real data. GLOSSARY terms 28–30 approved. Open:
article×article values in W2; the 80-fit job.]*
*[2026-12-11, **RL-572**: owner decided the split of link claims into existence and location, and the name "set of
between-community links in core tensor Z". Existence step (largest pair score per ordered relation pair vs no-link
worlds, saved fits): approach 2 smallest p 0.059–0.098 (article×article → article×affiliation 0.078), whole model 0.157;
approach 1 at its floor 0.091 where the world author×article side binds. No relation pair below 0.05.]*
*[2026-12-11, **RL-575**: decided — existence step uses the largest pair score, raw primary with the scaled form beside it,
and requires a positive real statistic. Strongest candidate in both forms: article×article → article×affiliation {1,2}
(raw p 0.078, scaled 0.039); other relation pairs disagree between forms or fail S > 0.]*
*[2026-12-11, **RL-576–RL-578**: S, p, H0/H1 restated (H0 = fitted model with diagonal cores everywhere, generated and
refitted as the worlds; H1 one-sided). Like-for-like checked on saved fits: the maximum of noisy single-fit scores sits
≈ 0.007 above the 50-fit median at the candidate; seed noise dominates hold-out noise (sd 0.042 vs 0.013). No-link worlds
show a β baseline away from 1 (2–5 %). Decided (owner): staged yardstick — stage 1 80-fit W1/W2 job, stage 2 50 worlds ×
10 fits with a matching 10-fit real recipe. Glossary terms 8–10, E14 updated; terms 31–35 added; proofs R12.]*

*[2026-12-12, **RL-583**: Decided (owner): the stage-2 world type is the one whose fits look most like the real fits.
Stage 1 (80 fits) measured: W1 and W2 are not separable on two-fit agreement (both far closer to real than W0; worlds
spread bimodally around the real value) or on the β baseline (all 90 % intervals contain 0). Under both, the
article×article → article×affiliation and author×article → author×affiliation single-fit scores are no longer unusual
(45–80 % of world fits at or above the real value). W2 recommended; not decided.]*

*[2026-12-12, **RL-584**: Decided (owner): stage-2 worlds are W2. Approximate power from stage 1: valid test, adequate
power on the semantic side (80 % power at shifts 0.015–0.043), none useful for the article×article → article×affiliation
candidate (80 % only at 0.145, planted links shift it by 0.025–0.049); the spread between no-link worlds is the limit.
With N 50 the smallest p is 0.020, so a multiplicity-corrected α (point 2.6) needs about 280 worlds.]*

*[2026-12-12, **RL-585/586**: More fits per world shrink only the fit-to-fit part of the no-link spread; the
between-world part (sd 0.040 for article×article → article×affiliation) is a floor, so that pair stays undetectable at
planted link sizes for any M. M 50 (owner: affordable if it gives an advantage) helps the author-facet pair and the
semantic pairs and uses all 50 real fits as the real side. Stage 2 = W2 × both approaches × 50 worlds × 10 hold-out
groups × 5 starts, 5,000 fits in two parts (worlds 1–20, then 21–50 after re-measuring the spread).]*

*[2026-12-12, **RL-587–RL-590**: Seesaw discussed at the research level (do kinds of relation link the latent dimensions
differently; only such differences are identifiable, R12). Summed and per-dimension seesaw scores approved (GLOSSARY 36,
37). On saved fits: for the article×article → article×affiliation pair the summed score detects a planted two-link
article×article set at ρ 0.3 (power 0.87 vs 0.02 for the largest pair score); the largest pair score is better for
concentrated evidence and in the author-facet approach; the per-dimension maximum never wins. Stage-2 statistic open.]*

*[2026-12-12, **RL-591**: Open questions recorded from the owner (not yet answered): B — location of the seesaw in more
detail (B0 location claim is conditional on the existence claim; B1 literature under other names; B2 several community
pairs: binary vs measured location, link of the K-general seesaw to location); C — seesaw vs absorption: probability of
absorption without a seesaw and of a seesaw without absorption, and causes other than noise.]*

*[2026-12-12, **RL-594/595**: Decided (owner): no correction mechanism for absorption / seesaw before pipeline stage 3;
pipeline stage 3 interprets diagonal cores with the seesaw and single-relation measurements; a sensitivity refit only
where the existence test establishes existence. The staged no-link yardstick's steps are renamed informatively (wording
pending), to avoid confusion with the pipeline stages.]*

*[2026-12-12, **RL-597–RL-600**: Article×article clustering is lost in W2 worlds (transitivity 0.045 vs real 0.768), so
approach 2's existence test needs worlds with article×article projected from authorship; part-2 approach-2 fits
cancelled (owner). Decided (owner): co-primary statistics S and S_Σ, each at α/2, S_Σ tested only where ≥ 5 no-link
worlds have S_Σ > 0; analysis script `fit/existence_test_rl600.py`.]*

*[2026-12-12, **RL-601–RL-602**: Author-facet W2 worlds keep within-matrix clustering but lose repeat co-authorship and
the co-author/organisation overlap (0.004 vs 0.437 of co-author pairs). Decided (owner): the existence analysis is held
for both approaches until replacement worlds exist. Byline-world (W3) design questions D1–D7 drafted
(`plans/ticket107_layer2/degree_preserving_worlds.md`), not decided.]*

*[2026-12-12, **RL-604–RL-606**: D1 re-check analysis (never run before: argument bug, fixed) submitted by the owner and
read: at K 4 the RL-430 rule chooses J2 in both approaches, no contradiction, no journal problem (RL-444 contingency not
triggered). Owner to confirm D1 = J2. Seesaw / reshuffled-byline-world work paused until stage 3 is submitted;
design questions renamed W3-1 … W3-7 (owner).]*

*[2026-12-12, **RL-608–RL-612 — stage 3 read; both approaches reported after stage 4 DECIDED** (owner: "I approve reporting
both approaches on stage 4"; purpose, owner: "Approach 1 can be used for the post-hoc analysis for authors metadata while
approach 2 for posthoc analysis on author collectives based on aggregated authors metadata"). Stage 3 at K 4 (RL-608): 3a
equivalent with memberships changed (spec Table 2: report both); 3b A1 fails B2 → A0; 3c article×article redundant → keep;
3d 0.65 flags all fired → to the owner, W1 stays main (RL-368). Organisation placed share not comparable across approaches
(RL-609); article placement gap partly substantive (RL-610). Study B trigger (RL-403/411) still open (RL-611). Stage 4 =
100 seeds per approach at K 4 (RL-501), both approaches, each reported for its purpose; neither ranked as the lead.]*

*[2026-12-12, **RL-613–RL-615 — stage-4 settings**: W1 kept (owner: "I agree to keep the w1 weighting scheme");
article×article kept as a fitted relation in approach 2 (owner: "I agree to keep article*article for approach 2"; spec
Table 4 default). Why its fit loses to degree-only (c −0.180): the fit does not reproduce articles' co-author totals; the
fitted communities with true totals beat degree-only by 15–17 % (RL-614). Per-entity degree term (GLOSSARY term 40) approved
as a concept, not scheduled. Regulariser form of article×article noted as a possible future option (owner: "if in the future
we would have time, I would also consider the regularizer option"), not decided. A0 (3b) awaiting the owner's words.]*

*[2026-12-12, **RL-619 — A0 confirmed; robustness statements approved**: A0 kept for stage 4 (owner: "I approve A0"; semantic
split child×parent 0.25 / child×article 0.25). Robustness statements 1 (journal ties under W1) and 3 (weighting) approved as
revised in RL-618 (owner: "I approve the revised statements"). Why approach 2 loses more semantic prediction at 0.65 (check on
saved stage-3 results, RL-619): without journal ties, approach 2's child×article captured share falls 3.5× as much as approach
1's (−65 % vs −18 %) and its article profiles move 3× as much (drop 21.8 % vs 7.3 %), while approach 1's author profiles move
least (2.8 %); approach 2's largest gain is article×article (c −0.13 → +0.05). Consistent with the structural explanation
(approach 2's social matrices all act on article loadings); the share due to article×article alone is not tested. Notation:
facet labels as subscripts (U_article), owner 2026-12-12.]*

*[2026-12-13, **RL-620 — stage-4 jobs BUILT (not submitted)** after a review of the stage-3 record (owner: "If things are clear
you can proceed with building stage 4 jobs"): 200 all-data fits (2 approaches × 100 seeds, K 4, KL, W1, J2, A0, article×article
kept, λ_child absolute as stages 2–3, effective r ≈ 0.296 because the data loss grows 1.2–1.3 % with all cells visible);
`fit/stage4.py`, `fit/slurm/stage4.sh`; smoke-tested. Open before the fits are read: mode-detection procedure and top-up rule;
which vetoes the reported-model rule (C4, "both vetoes" = ghost and alignment on 2026-11-09) uses now that V1 and the
mono-domain veto exist; the stage-4 analysis specification. Owner's call: optional graded swap; K-6 reserve. Stale: the
staged plan's loss re-check at K₁, K₂ (premise overridden by the KL decision of 2026-11-18) — withdrawal proposed.]*

*[2026-12-14, **RL-621/622 — stage 4 FINISHED; presentation order and vetoes DECIDED** (owner: "I approve the order and the
vetos you proposed with drafting analysis specifications"): 200 / 200 fits converged (6.9 CPU-h). Order: rules fixed blind →
integrity → solution landscape and modes → reported model → contents → entity certainty → approaches side by side →
community contents → study B / link work. The reported model (C4) must pass all four fit-level vetoes: ghost, alignment,
child×article requirement T1, mono-domain. Analysis specification drafted as a proposal,
`plans/ticket107_layer2/stage4_analysis_spec.md` (open O1–O9).]*

*[2026-12-14, **stage-4 open decisions O5–O9 DECIDED, O4 reopened** (RL-626). O5 (b): stage 4 reports average membership, SE over seeds and main-community share; the two-part split later (owner: "now report b. the 2 part split of entity variation is good to be reported as well (bayme on later stages)"). O6: qualitative labelling and exploration postponed until the vetoes have been read (owner: "we can should posstpone the qualitative labeling and exploration until later steps, once we see what managed to pass through vetos"). O7: the staged plan's loss re-check at K₁, K₂ withdrawn (owner: "I approve to withdraw"; squared error not fitted at K 4 itself). O8: graded swap at the final settings to be run (owner: "I approve to run"); built, 80 fits, `fit/slurm/stage4_swap.sh`. O9 (a): > 20 % of seeds failing a veto or the gate goes to the owner (owner: "I approve a"). **O4 reopened by the owner** ("reporting the best model appears a bit of cherry picking to me"): decision C4 (reported model = lowest training loss, 2026-11-09) is under reconsideration. Mode rule: calibration showed raw purity fails on soft memberships (RL-625); normalised purity proposed; not established in the literature as such.]*

*[2026-12-14, **reported model of stage 4 — DECIDED (owner: "I approve the largest mode medoid"; RL-627), superseding the lowest-loss rule of 2026-11-09 (C4).** Owner's reason: "reporting the best model appears a bit of cherry picking to me". Reported model per approach = the medoid of the largest mode (whole-solution modes, §3.3 of the stage-4 spec) among seeds passing the four vetoes: highest mean chance-adjusted Track A agreement with the other seeds of the mode; failing a veto → flagged, next-highest taken; the lowest-loss seed is reported beside it. Normalised purity: owner asked for a triangulation file (`plans/ticket107_layer2/normalised_purity_triangulation.md`); closed form ⟨p,q⟩/max(‖p‖²,‖q‖²) = cosine × norm ratio, Braun-Blanquet in the hard case; still a proposal.]*

*[2026-12-14, **stage-4 mode rule — normalised purity and seven revisions DECIDED** (owner: "I approve the seven changes and normalised purity"; RL-629), after an external triangulation (RL-628). Same solution iff every matched community in every matched facet has normalised purity ⟨p,q⟩/max(‖p‖²,‖q‖²) ≥ 0.5 (aligned numbering); permutation null, cosine / norm ratio, supplements to the minimum, founding-seed centres with random-order sensitivity, 'leave-one-out empirical coverage'. Simulation: identical solutions score 1 at any mixedness; a full merge is caught; an even split of main members sits at the threshold (sharp) or below detection (diffuse).]*

*[2026-12-14, **stage-4 reported model — medoid details DECIDED** (owner: "I approve the medoid details"; RL-630). The medoid is one fitted seed used as fitted (no averaging, no consensus): among the seeds of the largest mode passing the four vetoes, the highest mean chance-adjusted Track A (model level) with all other seeds of the mode; equal largest modes → owner. Analysis script `fit/stage4_analysis.py` written and smoke-tested; not yet run on the stage-4 fits.]*

*[2026-12-14, **stage-4 contents reported for all seeds and for seeds passing the vetoes** (owner: "Yes, add the with/without veto-failing seeds column"; RL-631). Literature: filter-before-combining (Degasperi et al. 2020; Fern & Lin 2008) vs keep-all-and-describe (Kopelman et al. 2015; Yao, Vehtari & Gelman 2022); none on substantive vetoes. Landscape keeps all converged seeds; the reported model is chosen among passing seeds; steps 4–6 give both sets with the difference against the seed SD.]*

*[2026-12-14, **stage-4 stability gate becomes a fifth veto for the reported model** (owner: "if a medoid fails the stability [gate], it is a reason to think about the method quality rather than report the model, therefore I would consider having it as a veto"; RL-632). Gate unchanged (mean Track A and B over a seed's pairs above the largest chance value; 99 pairs per seed in stage 4). Method-quality flag to the owner if the top seed of the largest mode fails it.]*

*[2026-12-14, **stage-4 selection record** (owner, RL-633): when the method-quality flag fires the next eligible seed of the mode is still reported with the flag beside it; the report states whether the reported model was the first choice and which seeds the vetoes rejected.]*

*[2026-12-14, **stage-4 steps 1–2 measured** (job 26467629; RL-636; not yet discussed with the owner). Step 1: 200/200 converged; no seed fails any of the five vetoes in either approach (gate margin ≥ 0.22 in Track A; alignment ≥ 77 seed SDs above its shuffle; all 4 communities two-domain in every seed; T1 passes because every fitted core is diagonal, off-diagonal cells at the 1e-7 floor, as in production since RL-280). Step 2: approach 2 is one solution family (100 seeds, all pairs same solution, d ≤ 0.40, null d ≥ 0.75). Approach 1 has **two modes, 95 + 5 seeds** (second mode: seeds 79, 89, 72, 31, 11; frequency 5 %, exact 95 % CI 1.6–11.3 %): within-mode d ≤ 0.43, between-mode d 0.66–0.80 (null 0.79–0.82); A_adj within 0.66 / 0.68, between 0.37; stable under 100 random seed orders and under leaving out any one facet (a whole-solution mode). The second mode re-pairs the semantic and social parts of communities 0, 2, 3 (main-centre numbering): community 2 keeps half its child membership but takes social membership from community 3; parent hyperedges hardly change (min normalised purity 0.54). Training loss does not separate the modes (+0.71 = 0.74 seed SD, 0.04 % of the lowest; Mann–Whitney p 0.07). Empirical coverage 1.00 in both approaches → top-up does not fire. Spec §3.5 (entity measurements within each mode; medoid of the second mode) is not implemented in `fit/stage4_analysis.py` — flagged to the owner.]*

*[2026-12-14, **stage-4 per-mode measurements added** (owner: "Yes, add the per-mode measurements to the script"; RL-637). Spec §3.5 implemented in `fit/stage4_analysis.py`: other modes' medoids beside the reported model; steps 4–6 within each mode and each other mode minus the main mode (yardsticks: main-mode seed SD and SE of the difference); step 5 within a mode matched to the mode's own medoid, entity difference between modes set against draws of as many main-mode seeds. Spec §3.5 updated. Smoke-tested; rerun to be submitted by the owner.]*

*[2026-12-14, **stage-4 step 3 measured** (rerun job 26472982 with the per-mode measurements; RL-638; steps 1–6 of the first run reproduced exactly). Reported models: approach 1 seed 97 (medoid of the 95-seed mode; loss rank 33, +0.12 % over the lowest = 2.1 seed SD), approach 2 seed 64 (one family; loss rank 15, +0.037 % = 0.8 seed SD); both first choice, no veto rejections, no method-quality flag. The lowest-loss seeds (83 / 7) lie in the same solution as the reported models (A_adj 0.669 / 0.734, d 0.32 / 0.28). Approach-1 second mode: medoid seed 31 (loss rank 80), A_adj with seed 97 0.374, d 0.722. The medoid is one of several equally central seeds (top-two gap in mean agreement ≈ 1 bootstrap SD). Loss of the second mode: +0.71 = 0.74 main-mode seed SD = 3.1 SE of the difference — on average slightly higher, but inside the main mode's spread, so loss does not identify a seed's mode (refines RL-636).]*

*[2026-12-15, **approach-1 reported model (seed 97) vs second-mode medoid (seed 31)** (owner question; scratch comparison on saved fits, RL-639). Yardstick: 97 vs each of the 94 other main-mode seeds. A_adj 0.378 (main-mode pairs 0.628–0.714); per facet 0.27–0.49 vs 0.52–0.83, each below the lowest main-mode pair. Share of entities whose main community differs 0.37–0.55 vs 0.13–0.34 (excess ≈ 0.22–0.26 in every facet). Community 1 is common to both solutions; communities 0, 2 and 3 are recombined: seed 97's community 2 sends 0.49 of its child membership and 0.43 of its author membership to community 0, community 3 sends 0.40 of its article and 0.49 of its author membership to community 2's partner — the partner is socially large (author×article mass 0.31 vs 0.21) and semantically small (child×article mass 0.17 vs 0.23). Not a relabelling (matching each facet on its own does not raise these purities above 0.5). Both solutions keep the same share of tie weight inside communities (co-membership on observed ties within the main-mode range in all five relations), but different ties (correlation of tie co-membership 0.28–0.74 vs main-mode minimum 0.45–0.88). Fit: seed 31 fits parent×child worse (+6.3 = 4.8 main-mode SD) and author×article better (−3.3 = −2.7 SD).]*

*[2026-12-15, RL-640] Owner approved the correlation of tie co-membership between two fits as a measure (GLOSSARY). Stage 4, approach 1: the change between the two modes reaches sharply placed entities at least as much as mixed ones (share whose main community differs, between minus within mode, +0.24 for articles with sharpness ≥ 0.85 = 20.6 within-mode seed SD; +0.27 authors, +0.27 organisations, +0.20 parent, +0.22 child hyperedges); community 2's leading articles and authors (top-50 loadings) are replaced in the second mode (stay 0.24 / 0.35 vs 0.90 / 0.98 within). Within each mode, seeds are equally stable (second mode vs main mode by sharpness bin within 0.02–0.03; A_adj 0.676 vs 0.659; approach 2 0.702). Approach 2 agrees with the main mode (A_adj 0.642) and not with the second (0.397). Interpretation: two reproducible solutions of near-equal fit; claims about communities 0, 2, 3 must be stated with the alternative.]*

*[2026-12-15, RL-641] The medoid comparison (RL-639) and the sharpness / top-50 breakdown (RL-640) are in `fit/stage4_analysis.py` (block `modes_compared`, owner approval); smoke-tested, not yet run on the stage-4 fits. Correction: the parent/child side is the least changed between modes (same within-community tie share; tie co-membership correlation 0.74, highest of the five relations) but not robust — about a third of firmly placed parent and child hyperedges change community (vs 12–14 % within the main mode).]*

*[2026-12-15, RL-642] Sharpness / top-50 breakdown extended to a single family (approach 2), in `fit/stage4_analysis.py`. Scratch on the saved fits: approach 2's seed-to-seed change by sharpness follows the same pattern as approach 1's main mode (articles ≥ 0.85: 0.16 vs 0.17; mixed < 0.40: 0.55 vs 0.54), organisations somewhat more stable in approach 2. The stored stage-4 results predate RL-641/642; one rerun of the analysis when the script is final.]*

*[2026-12-15, RL-643] Stage 4 step 4 presented: reported models typical of their seeds; community numbers correspond across approaches (identity match); semantic matrices carry 84 % / 92 % of the degree-only loss and 81 % / 100 % of the net gain, captured share 8–9 % on them in both approaches; all four communities two-domain in every seed; no journal-shaped, team-shaped or catch-all (genre) community; off-diagonal share 0 and T1 margin at its maximum follow from the diagonal fitted Z; approach 2's article×article below degree-only (known, RL-614/615).]*

*[2026-12-15, RL-645] Uniform-model reference (owner-approved): entity activity (degree-only) removes 2–29 % of the uniform model's loss, communities a further 2–12 points (semantic ≈ 7, author×article 9 against activity's 2, author×affiliation 12, journals 2; approach 2 article×article −13); the full fit removes 11–26 %. Step 5: main share per facet 0.69–0.85 (median entity 0.76–0.98, lowest 5 % near chance); hyperedges most certain, people and organisations least; approach 2 more certain for organisations (+0.04); certainty nearly independent of tie count (articles with 4–7 ties less certain).]*

*[2026-12-15, RL-647 — stage 4 step 6 (approaches side by side): approach 1's main mode and approach 2 give the same hyperedge communities (cross-approach chance-adjusted Track A within one seed SD of within-approach: child 0.758, parent 0.753); articles (0.607, −4 SD) and organisations (0.457, −6 SD), whose relational matrices differ, agree less; approach 1's second mode resembles neither (0.397). Person memberships derived from approach 2's articles reach 84 % of approach 1's seed-to-seed person agreement (chance-adjusted 0.503 vs 0.602). Coherence: approach 1 more idea-coherent (degree-corrected excess 0.022 vs 0.016, idea correlation 0.162 vs 0.130, 6–7.5 seed SD), approach 2 more co-author-coherent (+143 % vs +68 %, partly its own article×article input); the second mode is less idea-coherent (−7 SD). Robustness statements (RL-618/619) restated unchanged.]*

*[2026-12-15, RL-648 — stage-4 script final apart from one proposed measure: uniform-model loss shares (step 4) and the SD over pairs of the person-agreement means (step 6) added on the owner's words; smoke-tested. Clarified: uniform-null idea excess is the linked-minus-unlinked co-membership difference shrunk by 0.439 (idea pairs are 56 % of all article pairs), so L − M = 0.066 / 0.041; "more informative" for the idea correlation withdrawn. Proposed: L − M as a step-6 measure.]*

*[2026-12-15, RL-649 — linked-minus-unlinked co-membership difference L − M DECIDED (owner); idea pairs: approach 1 0.066 (+29 % over unlinked), approach 2 0.041 (+16 %). Final stage-4 analysis rerun submitted by the owner (L − M computed post hoc, exact). Size of the cross-approach gaps: articles keep 88 % and organisations 77 % of the within-approach agreement, with almost no overlap between cross- and within-approach pair distributions (systematic, not seed noise); hyperedges interchangeable. Affiliation component for derived person memberships: recommendation to keep article-only as main measure and first check within approach 1 whether organisations raise the own-derivation agreement (0.820); awaiting approval.]*

*[2026-12-15, RL-650 — within approach 1, a person's fitted author membership agrees with a membership derived from their articles and organisations (weights as in the loss) at 0.857, against 0.820 from articles alone (+0.036, higher in every fit; organisations alone 0.746): the affiliation part closes 19 % of the unreproduced part of the author membership. Proposed: a cross-approach variant of the derived person memberships with the organisation part, reported beside the article-only main measure (yardstick 0.857).]*

*[2026-12-15, RL-651 — final stage-4 analysis rerun cancelled by the owner before completion (nothing overwritten but the run log); L − M added to the script. Cross-approach person variant with organisations: recommended to leave out (re-measures the known organisation disagreement; the article-only comparison is already like with like); RL-650 kept as a note (organisations explain 19 % of why the article-only own derivation is not 1). Awaiting the owner's decision, then resubmission.]*

*[2026-12-15, RL-652 — owner resubmitted the final stage-4 analysis. Owner's question: number of modes as a veto, and a stage-4 run at K 6. Assistant's opinion (no decision): no mode-count veto (stopping score 1.0 in both approaches; the count depends on sampling effort; multimodality is reported, not disqualifying, in the literature; a veto now would be post hoc); report the landscape and pre-register a graded landscape flag for later studies. K-6 stage 4 not recommended without a stated rule (K 6 noisier, already multimodal in stage 2). Proposed: check on saved stage-3 fits whether the second mode existed at K 4 and whether the two K-4 modes are different mergers of K-6 communities.]*

*[2026-12-15, RL-653 — final stage-4 analysis finished and reproduces job 26472982 exactly, with the new blocks (modes compared, uniform model, person-agreement SD, L − M). Origin checks of approach 1's second mode (saved stage-3 fits): none of the 50 stage-3 K-4 fits at the stage-4 settings lies in it (consistent with a 3–5 % mode, p 0.13); the K-6 communities of stage 3 nest more cleanly into the main mode (article nesting 0.613 vs 0.526) and the two modes group them differently (merger agreement 0.70 between vs 0.95 within). The second mode is a rarely reached, less supported alternative solution; reported, not a veto.]*

*[2026-12-15, RL-654 — Draft report paragraph on approach 1's solution landscape written for owner approval (research-level terms; level-translation table; nothing decided).]*

*[2026-12-15, RL-655 — Calatayud et al. (2019) read in full: our stopping score is a leave-one-out adaptation of their repeated hold-out score; 0.9 is their example value. On subsets of the stage-4 fits it passes from about 16 fits, while a 5 % mode needs 93 fits to be seen at least twice with probability 0.95. Proposal, not decided: size future multi-seed runs by the rarest mode to detect.]*

*[2026-12-15, RL-658 — Reporting: order of work approved by the owner (qualitative analysis with descriptives alongside, post-hoc analysis, interactions within and between communities, methods, appendix). Descriptive statistics of the Psychology data set computed. Qualitative protocol drafted (`plans/ticket107_layer2/qualitative_protocol.md`), not decided.]*

*[2026-12-15, RL-659 — Qualitative protocol draft extended with article titles (owner's suggestion): available for all 2,136 articles, outside the model's input, 13.5 % name an LLM. Not decided.]*

*[2026-12-15, RL-660 — Qualitative protocol draft: procedure for grouping codes into traits added (§4a), with trait cards, a second pass over all excerpts, and the assistant as second coder using the owner's cards. Not decided.]*

*[2026-12-15, RL-661 — Qualitative protocol draft: owner found 240 separate titles too many; now 160 excerpts and 80 titles in total (per community 15 + 15 parents, 10 longer child hyperedges, 20 titles). Not decided.]*

*[2026-12-15, RL-662 — Qualitative protocol draft: at the owner's proposal, excerpts and titles come from the most strongly associated entities of each community (share ≥ 0.5, stable main community, ranked by loading); random parents dropped. Selection tested on the reported fit with numbers only. Thresholds not decided.]*

*[2026-12-15, RL-663 — Qualitative protocol draft: selected longer child hyperedges must not be repeated in selected parents (owner). Loading vs membership share explained in GLOSSARY E16.]*

*[2026-12-15, RL-664 — Qualitative protocol APPROVED by the owner. The two shuffled lists (160 excerpts, 80 titles) are drawn; the key with the communities is on RDS only. Interface (cards for excerpts, tables for titles and traits) proposed, not decided.]*

*[2026-12-15, RL-665 — Interface for the qualitative coding agreed (cards for excerpts, tables for titles and traits, made-up examples on top); forms in `plans/ticket107_layer2/qualitative/`. Trial coding of E001–E010 is next.]*

*[2026-12-15, RL-666 — Qualitative protocol, forms and lists moved to `qualitative_analysis/`; the owner fills in the forms on GitHub.]*

*[2026-12-15, RL-667 — Trial coding of E001–E010 reviewed: the five questions work (Comparison coded in 4 of 10, Judgement in 6). Three clarifications of the guidelines proposed, not decided.]*

*[2026-12-15, RL-668 — Guidelines for the excerpt coding extended after the trial (owner agreed): marked use of the sentence before / after, People split into users and applied to, role as a verb. Coding of E011–E160 is next.]*

*[2026-12-16, RL-669 — Study B: stage 4 at study A's settings started (owner: "you can run study B"); comparison with study A fixed beforehand in `plans/ticket107_layer2/study_B_stage4_spec.md`. Study B's own K curve not decided.]*

*[2026-12-16, RL-670 — Study B at study A's stage-4 settings: without the genre hyperedges seeds no longer agree on one solution (approach 1: 6 modes, largest 32 of 100 seeds, none matching study A; approach 2: 5 modes, largest 35, 26 fits matching study A). Articles sharing a specific child hyperedge are more coherent (L − M +72 % / +99 %). Cause (genre hyperedges vs fewer ties) open; random-thinning control proposed, not decided.]*

*[2026-12-17, RL-671 — Qualitative: owner finished coding the 160 excerpts (7 empty fields to fill in; drift between files noted by the owner). Proposed: no re-coding, code list built across fields; titles coded by two Sonnet 5.5 runs, checked against the owner on 20 titles (kappa ≥ 0.6 proposed). Not decided.]*

*[2026-12-17, RL-672 — Title coding by two Sonnet 5.5 runs: the runs agree with each other (Place kappa 0.77) but not with the owner on 19 titles (Place kappa 0.39/0.52; Framing kappa down to −0.07); mostly definitional; six rule questions to the owner; fresh 15-title check proposed.]*

*[2026-12-17, RL-673 — Title coding: owner decided that the agents' codes are used if consistent between runs and sensible to the owner; no fresh check titles. Third run with majority vote proposed for the 29 titles where runs 1 and 2 differ.]*

*[2026-12-17, RL-674 — Titles coded by majority of three Sonnet 5.5 runs (Place 65 unanimous, 15 by 2 of 3; no title unresolved); `qualitative_analysis/titles_coded_agents.md`, owner reads for sense; next: code list per question.]*

*[2026-12-17, RL-676 — Qualitative: code list per question made (`qualitative_analysis/code_list.md`; notes placed under their question by the assistant, marked); next: owner groups codes into traits.]*

*[2026-12-17, RL-677 — Qualitative: owner delegated the grouping into traits to the assistant (decided). Draft in `qualitative_analysis/traits.md`: 19 excerpt traits (N1–3, R1–5, P1–3, C1–3, J1–5) and title traits (Place, Framing, TT1–4); owner reviews.]*

*[2026-12-17, RL-678 — Owner accepted 19 excerpt traits. Marking design proposed: assistant marks all, owner a random 40 excerpts + 20 titles, question-by-question interface, non-exclusive traits, owner as reference, positive agreement proposed as new measure.]*

*[2026-12-17, RL-679/680 — Marking: owner form `qualitative_analysis/marking_owner.md` (40 excerpts + 20 titles, seed 679, question by question); assistant marked all 160 + 80 (RDS, sha256 in RL-680). Next: owner marks, then agreement.]*

*[2026-12-18, RL-681 — Trait agreement, first round: pooled kappa Role 0.51, People 0.54, Comparison 0.65, Judgement 0.45, Titles 0.80; C3, J5, R3, J4, P1 lowest. Card changes for C3, P1, J4, R3 proposed; not yet decided.]*

*[2026-12-18, RL-682 — Owner approved the P1 change and asked for splits rather than renamings. Proposed new traits R6, C4, J6, J7 and narrowed R3, C3, J4, J5; not yet decided.]*

*[2026-12-18, RL-683 — Owner approved round-2 cards (new R6, C4, J6, J7; narrowed R3, C3, J4, J5; clarified P2, C2). Round-2 form `qualitative_analysis/marking_owner_round2.md`, 20 fresh excerpts (seed 682).]*

*[2026-12-18, RL-684 — Assistant re-marked all 160 with round-2 cards (RDS, sha256 in RL-684). Next: owner marks round-2 form, then agreement on the 20 fresh excerpts.]*

*[2026-12-18, RL-685 — Round-2 agreement on 20 fresh excerpts: pooled kappa Role 0.46, People 0.67, Comparison 0.82, Judgement 0.51. Owner proposed a collective-entities trait; proposed P4, R7 and clarifications, then a final round 3; not yet decided.]*

*[2026-12-18, RL-686 — Owner approved P4 collective entities, R7, and the P1/P2/R1/R3-R6/J6/J7 clarifications; assistant re-marked all 160. J6a/J6b split and round 3 not yet decided.]*

*[2026-12-18, RL-687 — J6 split into J6a/J6b (owner). Final round-3 form `qualitative_analysis/marking_owner_round3.md` (20 fresh excerpts, seed 686); cards frozen after round 3.]*

*[2026-12-18, RL-688 — Round-3 agreement on final cards: pooled kappa Role 0.17, People 0.54, Comparison 0.28, Judgement 0.54. Cards frozen. Review of round-3 disagreements proposed; not yet decided.]*

*[2026-12-18, RL-689 — Owner corrected acknowledged round-3 oversights; pooled kappa after corrections Role 0.37 (0.45 without R7), People 1.00, Comparison 0.49, Judgement 0.54. Proposed: drop R7; only traits with kappa ≥ 0.6 used for "characteristic". Not yet decided.]*

*[2026-12-18, RL-690 — Owner dropped R7; cards frozen. Final agreement (corrected, owner: attention lapses): Role 0.45, People 1.00, Comparison 0.49, Judgement 0.54. Next: 0.6 rule and opening the key (awaiting owner).]*

*[2026-12-18, RL-691 — Key opened (owner). Characteristic traits: c0 P1, TT3; c1 R4, TT1, TT4; c2 R4, R5, P2, J3; c3 TT2 (10 of 56; 1.4 by chance). Untested Name gives the largest contrasts (c1 N3, c2 N1, c3 N2). Next: step-5 reading file and Name check (awaiting owner).]*

*[2026-12-18, RL-692 — Step-5 reading files made (owner asked): qualitative_analysis/reading_community_0–3.md, one per community, with boxes for the owner's description and label, the step-4 trait profile, 40 excerpts (article title, assistant's final traits, owner's original codes) and 20 titles. Assistant's sketch left out. Owner writes descriptions and labels next; Name check still open.]*

*[2026-12-18, RL-693 — Ranked lists without sentences per community (owner asked): qualitative_analysis/strongest_community_0–3.md, 100 strongest parents (≥ 6 words), children (≥ 3 words) and titles each, same rule as the reading files, no per-article limit.]*

*[2026-12-18, RL-694 — OpenAlex context (owner approved measures 1–4, author fetch, concepts check). Expectations committed before counting. Subfields differ by community beyond chance (core articles V 0.236 vs 0.061 null). Expectations met: c0 3/3, c3 3/4, c1 1/4 (clinical/psychiatry only among authors), c2 1/3 (others in direction; met among authors). c1 and c2 share digital mental health / social robots topics; c2 adds AI in education, ethics, technostress; c3 mental health via writing, sentiment, emotion recognition. Concepts agree.]*

*[2026-12-18, RL-695 — OpenAlex: runner-up topics are alternatives, not extra themes (docs), so RL-694 measures 1–3 overcount; subfield mapping changed since October (86/100 same). Plan for core sensitivity, FDR scan, distribution/CA, runner-up topics, split-sample confirmation, optional embeddings proposed.]*

*[2026-12-18, RL-696 — Pre-written OpenAlex expectations dropped (owner); rolling notes condensed. Step-0 decisions (hierarchy version, topic weighting, core thresholds with the stability gate, FDR family) put to the owner.]*

*[2026-12-18, RL-697 — OpenAlex step 0 DECIDED (owner): October hierarchy; score-weighted topics for articles (authors later); core share ≥ 0.5 + stability ≥ 0.8, secondary 0.75 / 0.9; BH q 0.05 two-sided per family, filter weighted count ≥ 10. Stability vs share in seed 97: Spearman 0.51. Open: topics vs subfields.]*

*[2026-12-18, RL-698] OpenAlex step 1 done (owner: "yes, topics as main level; start step 1"). Core articles (share ≥ 0.5 + stability ≥ 0.8); score-weighted topics, 33 tested (80 % of weight): 32 of 132 community × topic differences flagged (BH q 0.05, two-sided; 21 over-, 11 under-represented); primary-only check 26, all among the 32; all flagged keep their sign at θ 0.75 / 0.9. Subfields secondary: 19 of 36. Script fit/openalex_scan_rl698.py; report on RDS _analysis/openalex_rl698/.*

*[2026-12-18, RL-699] OpenAlex step 1: owner DECIDED primary topic only ("please make primary topic only"); score-weighting becomes the check. Owner proposed analysing articles with primary-topic score < 0.5 separately as potentially interdisciplinary (core: 152 of 1,295; runner-up in another field for 106). Rerun waits for agreement on the count / expected-number question.*

*[2026-12-18, RL-700] OpenAlex step 1 rerun, primary topic only, certain (score ≥ 0.5) and uncertain (< 0.5) main topic run separately (owner). Term APPROVED: "article with an uncertain main topic" = OpenAlex primary-topic score < 0.5; no special term for the cross-field subgroup (owner). Certain: 21 of 124 flagged, all persist; uncertain (152 core): 4 of 24 flagged, same direction as certain in 20 of 24 cells (r 0.73). Script fit/openalex_scan_rl700.py.*

*[2026-12-18, RL-701] OpenAlex step 2 (distribution view) on core articles with a certain main topic (owner: "yes, run step 2 on the certain group"): Cramér V 0.453 vs shuffle null 0.172; correspondence analysis dim 1 75 % (c1/c2 interventions + robots vs c3 writing + emotion, c0 on the c3 side), dim 2 15 % (c0: reading, personality, categorisation), dim 3 10 % (c1 robots/automation/philosophy vs c2 technostress/creativity/teaching). Persists at θ 0.75/0.9. Script fit/openalex_distribution_rl701.py.*

*[2026-12-18, RL-702: owner questions on the OpenAlex correspondence analysis answered (input table 4 communities × 31 topics, simple CA, 3 = maximum dimensions, not selected). Correction: topics with < 10 core articles carry 31 % of dim 2 and 24 % of dim 3 inertia (Personality 15 % of dim 2 on 9 articles); supplementary treatment proposed, not run.]*

*[2026-12-19, RL-703: owner DECIDED non-symmetric correspondence analysis with all 87 primary topics (no cut) as the main OpenAlex map; simple-CA ratios kept in the heatmap table. Not yet run. Rare-topic check being specified.]*

*[2026-12-19, RL-704: owner decided log2 topic size, the graph, full-wording measures and group names (stable / unstable / no clear main community articles; "stable main community articles" replaces "core"). Non-symmetric CA reopened over its predictor/response roles; literature checked (roles = question asked, no causal claim); decision pending.]*

*[2026-12-19, RL-705: topic-size check — rare topics not detectably more typical of unstable membership (OR per doubling 1.08 [0.98, 1.17]); no clear main community articles lean to the largest topics (1.37 [1.03, 2.07]). NSCA community → topic, 87 topics: tau 0.066 vs chance 0.003; reverse 0.261 vs 0.075; dims 93/5/2 %, all above chance; persists.]*

*[2026-12-19, RL-706: topic-size check with plain size and p-values. Stability: no reliable effect (permutation p 0.19 log / 0.59 plain). Correction to RL-705: the no-clear-main-community lean to large topics is not robust (permutation p 0.058 log / 0.49 plain). Permutation test recommended as primary.]*

*[2026-12-19, RL-707: owner DECIDED the permutation p (topic sizes shuffled among topics) as the main significance test for the two topic-size odds ratios; clustered-Wald and bootstrap p reported beside it. Owner also asked that tests, nulls and bootstraps be discussed (question, what is shuffled, how each outcome is interpreted) before they are run. The per-dimension shuffle yardstick of RL-705 was added without that discussion; the stricter dims 2–3 yardstick (parametric bootstrap from dimension 1) is explained and awaits approval. Terminology: CA rows are article groups (stable main community articles by main community), not communities; "principal inertia", not "dimension size".]*

*[2026-12-19, RL-708: simple CA rerun (scratch, seconds) on the same 87-topic table as the NSCA, for the owner's colleagues' choice of main vs supplementary method. Same dimension-1 contrast in both; they differ in its share of total inertia (65.8 vs 92.7 %) and in the topics that define dims 2–3 (simple CA: 53 % / 61 % from topics with < 10 articles; NSCA: 7 % / 22 %). NSCA cell = centred row profile, the standard definition (Kroonenberg & Lombardo tutorial).]*

*[2026-12-19, RL-709: note for the owner's colleagues on GitHub, fullscale_pipeline/m1/reports/openalex_ca_vs_nsca/README.md, with four figures: simple CA and NSCA two-panel maps (same design; topics in contribution coordinates, Greenacre 2013, so v_td² = topic share of λ_d in both), a two-panel heatmap of the cell values each method decomposes (all 87 topics), and the observed ÷ expected heatmap (all 87 topics, method-free). Terms separated by level (model / article / analysis); rows named "articles whose main community is c1"; complete coordinate table (the RL-705 chat table had omitted c3 on dimension 3).]*

*[2026-12-20, RL-710: row coordinates are unweighted averages over the row's articles of a value attached to each article's primary topic (minus the all-article average); membership share and stability only decide inclusion. Dimension-1 split by topic: on the four large topics c1 and c2 sit at the same place in both methods (NSCA +0.264 / +0.274; simple CA +0.578 / +0.573); simple CA separates c2 from c1 through the other 83 topics (c2 +0.356, of which +0.230 from topics with < 10 articles; c1 +0.057). Proposed, not run: pairwise permutation tests of topic distributions between main communities.]*

*[2026-12-20, RL-711: six pairwise permutation tests run (owner approved). All six pairs of main communities have different primary-topic distributions under both NSCA and simple CA statistics (BH-adjusted p ≤ 0.0083). Two pairs differ far less than the other four: c1–c2 (NSCA tau 0.0061 vs shuffle mean 0.0021) and c0–c3 (0.0074 vs 0.0015); the others 19–52 × their shuffle mean. c1–c2 differ mainly on Creativity, Technostress (c2 more) and Social Robot, Writing, Emotion (c1 more).]*

*[2026-12-20, RL-712: pairwise results (RL-711) added to the colleagues' note as section 6 (Tables 7–9, Figure 5); later sections renumbered.]*

*[2026-12-20, RL-713: OpenAlex step 3 run (owner approved A–C + D). A: share with an uncertain main topic does not differ by main community (11.1–14.0 %, p 0.69). B: runner-up category differs by main community at p 0.047 (NSCA) / 0.025 (simple CA) unadjusted, not significant after BH over {A, B, D} (0.14 / 0.075); persistence and score-weighted check point the same way (p 0.003–0.047). D: no association between uncertain main topic and membership certainty (p 0.22). Low power; bootstrap intervals invalid for zero cells.]*

*[2026-12-20, RL-714: topic profile of unstable main community articles (owner approved). Their main community predicts their primary topic far less than for stable articles (NSCA tau 0.0095, chance 0.0043, vs 0.0656, chance 0.0026). In the NSCA and simple CA maps (supplementary rows) all four unstable rows sit on the c1/c2 side of dimension 1, near each other; unstable c3 articles have c1/c2-like topics (Digital MH 23.0 % vs 4.4 % of stable c3; Writing 9.6 vs 35.0). Position between main (0) and second (1) community, noise-corrected: pooled 0.35 (NSCA) / 0.45 (simple CA), about where the profile of all stable articles sits (0.37 / 0.49); main c3 → second c1/c2 0.74 / 0.90 (reference 0.45); main c1/c2 → second c3 0.28 / 0.24 (reference 0.55). Same pattern with the alternative main community across fits. Position measure and its noise correction are my additions, awaiting approval.]*

*[2026-12-20, RL-715: owner APPROVED the position measure (noise-corrected, with the all-stable-articles reference); RL-714 results added to the CA note as section 10 (Tables 16–19, Figures 7–8); note audited for article sets: new Table 2 (sets × sections), every section and table now names its set.]*

*[2026-12-20, RL-716: reporting point 3 opened — owner agenda: tie alignment per relational matrix, community and side, criteria own > every other / own > 0.5; owner DECIDED soft measures only (hard subgroup versions dropped); name "alter membership homophily" proposed by the owner; expected share and the homophily variant under discussion.]*

*[2026-12-20, RL-717: owner DECIDED the term "within-community share" and to measure alter membership homophily both per tie and as ego vs the average of its alters; expected share re-explained as a contingency table, awaiting approval.]*

*[2026-12-20, RL-718: owner APPROVED expected and adjusted within-community shares and the homophily variant names (second name to be improved); difference between variants not called a bridge indicator.]*

*[2026-12-20, RL-719: owner DECIDED Jensen–Shannon similarity (1 − √(JSD/ln 2)) for both homophily variants and APPROVED the name "alter membership homophily, pooled alters"; "bridging potential" not used as a formal term (bridge direction only if a pattern appears); alignment test ordered (RL-720). Reported fit has no held-out ties (final refit, group None).]*

*[2026-12-20, RL-720: tie alignment run on all five relational matrices (both facets): criteria (a) met for all 40 community sides; (b) met in the four semantic/social-core matrices (semantic narrowly, 51–65 %), failed for 6 of 8 sides of article×journal; all off-diagonal core cells at the floor, between-community tie value reconstructed through mixed memberships (mostly mixed children); main misfit author c0 × article c3 (+1.9 pp of total, reproducible). Homophily per tie rises with the largest membership share; c0 authors least homophilous. Results in RUN_LOG RL-720.]*

*[2026-12-20, RL-721: within-community block terms DECIDED (owner): e_k named "size-adjusted community share expected by chance"; (w_k − e_k)/(1 − e_k) is not a share (can be negative) and gets an unused Greek letter (ψ_k proposed), defined only by its formula and meaning; margin for criterion (a) dropped, the second-largest share (with its community) shown instead; uncertainty = range over the other dominant-mode seeds (+ minor-mode fits); entity-resampling intervals dropped (owner: observed values are the population; network entities not independent; cf. RL-551). Audit of earlier resampling intervals in RUN_LOG RL-721.]*

*[2026-12-20, RL-722: owner APPROVED ψ for (w−e)/(1−e) (subscript k questioned: proposal ψ in text/tables, ψ_k only in the defining formula); "size-adjusted" = respects the community shares, not 1/K. Owner APPROVED replacing article-resampling intervals in the OpenAlex records and CA note by ranges over fits, and α without the sampling-noise correction. Done: fit/openalex_seed_ranges_rl722.py (each of the 94 other dominant fits treated as the reported fit); note revised (sections 2, 5, 6, 9, 10, 11; Figures 7–8). Conclusions unchanged except: section 9 B unadjusted significance fit-dependent (NSCA p<0.05 in 19 % of fits, simple CA 81 %; after BH 0 % / 21 %); section 10 unstable c0 row near 0 (positive in 73/94), c2 Digital MH difference fit-dependent; RL-720 criterion (b) across fits: child×article articles c1 88 %, children c0 85 % / c1 89 %, article×journal articles c2 85 %, journals c3 100 % of fits. Details RUN_LOG RL-722.]*

*[2026-12-21, RL-723: owner asked for a study-1A results folder: `study_1A_results/` created; `qualitative_analysis/` moved into it (git mv; path constants in 9 fit scripts and the plans redirect updated; older records keep the old path); within-community block written to `study_1A_results/within_between_community_ties/within_community_shares.md` with two owner-requested edits: research-level questions per matrix added to 1.1 (Table 1, both sides, "authors in c0" defined as shorthand for membership share); criterion-(b) failures given as one count per community side, not a range (the earlier "11–20 %" was a range across sides and wrong: 10, 11, 14 of 94 fits, i.e. 11–15 %). Further refinements of the text deferred by the owner.]*

*[2026-12-21, RL-724: second interaction block (observed vs reconstructed contingency tables). Owner APPROVED: A_r; the reconstructed table; the misfit approach (units to be stated explicitly); uncertainty = ranges over the 94 other dominant fits only, minor mode in one sentence, new file tie_alignment.md. Terminology (owner): "both facets", not "both ends" (block-1 file edited). Results wording (owner): "we do not observe any above-floor off-diagonal values in the core matrices"; reasons (leaf relations, planted tests) belong to a later stage / appendix. Owner questioned the added value of A_r, E_r and the chance-corrected A_r (P1) given the block's purpose (checking the correctness of tie reconstruction); assistant's opinion given in chat (RUN_LOG RL-724); not decided.]*

*[2026-12-21, RL-725: owner DECIDED: block 2 limited to the observed and reconstructed contingency tables, the misfit cells and P2 (share of tie value placed by the model in a different community pair = half the sum of absolute misfit cells, percentage points of the table total); A_r, E_r and the chance-corrected A_r (P1) not in block 2; P1 not reported. Owner: "it may be nice to expand block 1 to add Ar there and explain how it is computed, what is means and how to interpret it" — done: block-1 file §1.9 (definition, model/research level, weighted-average identity, interpretation vs about one quarter by chance, no criterion, use = comparing relations), step 8, Table 7 (A_r with ranges over the 94 other fits; minor mode within 0.005), interpretation point 2.]*

*[2026-12-21, RL-726: block 2 units. Owner DECIDED: misfit cells reported primarily as relative difference ("it can highlight missrepresentations of individual cells"), percentage points in parallel; total misfit reported with min, max, mean and distribution over fits, percentage points as supplement; half of the sum of |D| approved. Done: fit/reconstruction_check_rl726.py (13 s, scratch; RDS _analysis/reconstruction_rl726/): relative misfit = (observed share − reconstructed share) / observed share; total misfit per fit. Name "total misfit" Δ_r still a proposal. Note: for Δ_r, % of the table total and percentage points coincide (a share of the total, not a difference of shares).]*

*[2026-12-22, RL-727: owner DECIDED: total misfit presented without the half, as the sum of the positive misfit cells (same value). Owner asked (no analysis): whether misfit was analysed at the level of the whole relational matrix (total fitted vs observed tie value; uniform scaling would preserve ratios), and what can explain the author×article misfit. Assistant's opinion in chat (RUN_LOG RL-727): totals within 0.4 %, shares already remove any overall level; not yet analysed: split of the fitted total between tie cells and empty cells; candidate explanation: one article membership serves child×article, author×article and article×journal, while cores are diagonal and authors' memberships concentrated; two checks proposed, not run.]*

*[2026-12-22, RL-728: owner ordered checks of H1/H2 and C1/C2 (fit/reconstruction_checks_rl728.py, 13 s, scratch). C1: only 0.2–5.5 % of the fitted total lies on cells with a tie (author×article 0.2 %; fitted/observed on ties 0.002) — the reconstructed table is almost entirely fitted value on empty cells (the model predicts densities for community-pair blocks of entity pairs, not individual ties), so C1 does not discriminate H1. H1a: reconstructed (authors c3, articles c0) = 49 % via core component c3 (range 42–53) + 48 % via c0. C2: articles behind the observed (authors c0, articles c3) value: membership c3 0.76; children pooled c3 0.49 vs authors pooled c0 0.59 / c3 0.36; children c3 > authors c3 for 72 % of the weight (all articles 60 %); articles behind the reconstructed (authors c3, articles c0) value: membership c0 0.69 / c3 0.25, authors pooled c0 0.82 / c3 0.10, children c3 0.21, journal c3 0.30. H1 supported for about half of the over-attributed cell. H2: w_r Σx parent×child 112, child×article 96, author×article 16.7, author×organisation 18.1, article×journal 7.7; per article median share child×article 66 %, author×article 22 %, article×journal 11 % (consistent with RL-368: semantic 82.7 % of the KL pull in approach 1, decided W1). Owner's question on correcting memberships answered as opinion in chat.]*

*[2026-12-22, RL-734: block 2 written to study_1A_results/within_between_community_ties/tie_alignment.md (owner: "yes, write block 2 into tie_alignment.md. Could you also please add there a summary table which would show the misfit (relative and absolute) with intervales per relational matrix"): concepts (reconstructed relational matrix vs contingency table; tie value per community pair, not single ties; core-matrix wording as decided; relative misfit main, absolute in parallel; total misfit = sum of positive cells), steps, Table 1 summary per matrix (total misfit, largest absolute misfit, median |relative misfit| over the 16 cells, largest relative misfit, each with ranges over fits), Tables 2–6, Table 7 + Figure 1 (total misfit min/mean/max and distribution over fits), Table 8 (fitted value on tie cells), interpretation, Part 5 explanation (worked example, component decomposition, C2, pull table), limits. Median relative misfit added as a cheap reporting summary (proposed concept, to the owner). Absolute misfit in scaled tie-value units not used (not comparable across matrices).]*

*[2026-12-22 RL-736: total misfit kept as the sum of the positive misfit cells (owner); tie_alignment.md §1.7 now derives the three equivalent forms (misfits sum to 0 → positives = |negatives|; Σ|D| = 2Δ_r; Δ_r = 100 − Σ min(s, ŝ), the non-overlap of the two tables = smallest share to move) with a K = 2 worked example and the 2-cell double-counting case; verified on saved tables (~1e-14). "Places in a different community pair" replaced by the non-overlap wording.]*

*[2026-12-22 RL-737: homophily block — owner approved scope (maths + numbered steps), ranges over fits only, summary aggregated per relational matrix (community where disparities appear), argmax breakdown dropped. Open: per-matrix weighting (tie-value-weighted proposed), shuffle reference design, JS distance vs divergence wording, entropy comparison (reformulated, not approved).]*

*[2026-12-22 RL-738: homophily block — tie-value-weighted per-matrix summary and random-alter-selection reference approved (owner); entropy comparison computed; fit/homophily_rl738.py (54 s); block written to study_1A_results/within_between_community_ties/alter_membership_homophily.md. Per tie 0.48–0.75 vs reference 0.25–0.28, same order as A_r; mixed-entity pattern (children, journals) vs concentrated-entity pattern (parents, articles in child×article); disparities: authors c0 share, children c3 share. Owner hypothesis (journals/organisations seen only through LLM articles) in limits.]*

*[2026-12-22 RL-739: author×article misfit by authors with one vs two or more articles (fit/reconstruction_degree_rl739.py): the over-attributed cell authors c3 × articles c0 is 96 % from one-article authors (own relative −245 % vs −17 %); own total misfit 5.2 % vs 3.2 %; under-attributed cell c0 × c3 proportional (81 % vs 83 % share); model gives one-article authors 87.5 % of fitted vs 83.1 % of observed value (shift not examined).]*

*[2026-12-22 RL-741: RL-739 decomposition added to tie_alignment.md Part 5.5 (Table 15); homophily block point 4 sharpened.]*

*[2026-12-22 RL-743: single-author share, our data set vs OpenAlex (fit/openalex_single_author_rl743.py; counts only): ours 118 / 2,136 = 5.5 % single-byline (the 83 % of RL-739 is one-article authors' share of author×article tie value, not single-author articles). OpenAlex primary field Psychology, article|review, 2015-01-01–2026-09-23: 2.99 % of all works (2,089,303); 31.7 % single-author (not ours 31.8 %; weighted to our years 26.8 %). With a PMC ID: 2.90 % (225,929); single-author 4.8 % (not ours 4.8 %; year-weighted 4.45 %). 1,756 of our 2,136 works satisfy today's filter.]*

*[2026-12-22 RL-744: share of authors (OpenAlex IDs) on only one work of the set (fit/openalex_author_repeat_rl744.py): ours 91.9 % (8,731 / 9,499; project persons 92.1 %); full PMC-ID Psychology set 2015–2026-09 65.0 % (without ours 65.0 %); 20 random sets of 2,136 works with our year mix, ours excluded: PMC-ID 96.7 % [96.0, 97.2], all Psychology 99.4 % [98.4, 99.6]. Authors repeat more in our data set than in same-size random Psychology sets (8.1 % vs 3.3 % on 2+ works).]*
