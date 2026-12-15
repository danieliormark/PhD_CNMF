# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–657)

* **Stage-4 analysis run twice** (owner-submitted): job 26467629, then rerun 26472982 with per-mode measurements (RL-637/638);
  results in `fullscale_pipeline/m1/fit/results/stage4/` (untracked; first run in `job26467629/`).
* **Presented so far:** steps 1–2 (RL-636), step 3 (RL-638), owner Q&A on losses/seeds/modes (literature: Calatayud et al.
  2019 PRE 100:052308; Kopelman et al. 2015 CLUMPAK; Roberts, Stewart & Tingley 2016), 97 vs 31 medoid comparison (RL-639),
  sharpness / top-50 and within-mode stability (RL-640), corrections + cross-approach numbers (RL-641), approach-2 single
  family breakdown (RL-642), step 4 (RL-643), degree-only explanation (RL-644), uniform-model loss + step 5 (RL-645), Table 1 re-explained (RL-646), step 6 (RL-647), owner Q&A on step 6 + script extras (RL-648), L − M decided + gap sizes + affiliation
  opinion (RL-649), within-approach-1 affiliation check (RL-650), rerun cancelled + variant's purpose (RL-651), mode-count veto / K-6 opinion (RL-652), rerun finished + mode origin checks (RL-653), draft landscape paragraph (RL-654), stopping criterion vs mode detection (RL-655), reporting plan (RL-656), claims and next steps (**RL-657, latest output below**). Step 7 postponed (O6).
  **Final rerun FINISHED** (03:01; reproduces job 26472982 exactly + new blocks; results in `fit/results/stage4/`,
  old copy in `job26472982/`). Mode origin checks done (RL-653). Draft report paragraph on approach 1's solution landscape written
  (RL-654). Owner returns to the draft later; use "approach", not "specification"; its Calatayud sentence must be corrected (RL-655 §4). **Waiting for the owner:** whether study B / full corpus set the number of fits by the rarest mode to detect, stopping score secondary (RL-655). **FOCUS NOW: reporting** (owner 2026-12-15; results section first; owner would prefer to report approach 1's selected fit of the main mode). Proposed, not decided: order claims → results (community structure first) → methods → appendix (RL-656); owner called the outline very good; the research is EXPLORATIVE (no prior research questions): claims = perceptions of LLMs per community (qualitative), post-hoc links with OpenAlex context, model-related. **Waiting for the owner:** go-ahead for (1) a drafted qualitative protocol, (2) descriptive statistics (RL-657). Writing rule (owner 2026-12-15): level-specific
  terms (code/model/research/theory), memory feedback-level-specific-terms. No mode-count veto, no K-6
  stage 4 (opinion RL-652, supported by RL-653).
* **Key results:** approach 1 has two modes (95 + 5 seeds; second mode seeds 11/31/72/79/89, medoid 31); reported models seed
  97 (approach 1) and 64 (approach 2); approach 2 one family; approach 2 agrees with approach 1's main mode (A_adj 0.642) not
  the second (0.397); the mode switch moves firmly placed entities (communities 0/2/3 recombined, community 1 shared).
* **Decided 2026-12-15:** correlation of tie co-membership between two fits (GLOSSARY, RL-640); linked-minus-unlinked
  co-membership difference L − M (GLOSSARY, RL-649).
* **Script final and run:** `fit/stage4_analysis.py` with `modes_compared` (RL-641/642), `uniform_model`, person-agreement SD
  (RL-648), L − M (RL-651); final run finished RL-653.
* **Open questions to the owner:** Holm vs no correction for between-mode comparisons; swap-fit classification to stage-4 modes (offered, after the swap is fitted).
* **Graded swap BUILT, not submitted:** `bash fit/slurm/stage4_swap.sh` (80 fits).
* **Still open (older):** O2/O3 parts not agreed; GLOSSARY subscript conversion; K-6 reserve trigger; study B (RL-616);
  paused link work; job-26123985 comparison (outputs not committed); RL-544; α (2.6).
* **Standing rules:** OpenAlex key only as an environment variable, never in files; author data stay on RDS; no long
  scripts or agents without permission; owner submits CSF runs; spell out matrix objects (owner's matrix algebra limited);
  facet labels as subscripts (U_article); RUN_LOG appended with `>>` only, byte count checked before and after.

## Latest output (2026-12-15, reply on claims for an explorative study and the next step; RL-657)

**I recommend starting with the qualitative analysis, with the descriptive statistics prepared alongside it, and the methods last.** An exploratory design does not block this plan: we need guiding questions instead of hypotheses, and the claims come out of the analysis.

First, a correction. I said the communities had not been described. In fact, we prepared inspection material in stage 2 (article titles, leading journals, characteristic hyperedges), including for K 4. It covers a different fit, made with 10 % of ties hidden, so it cannot stand in for the reported one. It does show that such material is readable and that the communities differ in how LLMs appear.

## 1. The kinds of claims we can make

| Kind of claim | Guiding question | Evidence | Main limit |
|---|---|---|---|
| **A. Perception** | What is an LLM for the authors of the articles that load on each community: a tool, a conversation partner, an object of study, something else? | Qualitative analysis of hyperedges and the sentences they come from | We observe what authors write, not what they think. An article can also use LLMs without stating a view of them. |
| **B. Context** | Do these perceptions vary with the attributes of authors, articles, journals or organisations? | Post-hoc analysis with OpenAlex data | Associations only, and partly circular (see below) |
| **C. Model** | What does detecting heterogeneous communities with a soft partition make visible? | Fit, stability, domain balance, mixed memberships | We can say that the method works in this way, not that it beats a text-only model: I found no text-only fit in our records. |

*Table 1. Three kinds of claims. "Main limit": what the evidence does not allow us to say.*

**The circularity in B needs care.** Authors, organisations and journals helped to form the communities. Finding that a community is linked to certain journals is therefore partly a result of how the model was built. Two kinds of attributes need different wording:
- **Used by the model** (who wrote the article, where it appeared, which organisations): these *describe* a community.
- **Not used by the model** (publication year, country, type of organisation, citations): these can be *tested* for association. They are still not fully independent; for example, an organisation determines its country.

**Moving from A's data to its claim also takes a step at each level:**

| Level | What we have |
|---|---|
| Code and maths | large loadings of hyperedges in one column of the factor matrix |
| Model | a latent dimension on which certain hyperedges, articles, authors and organisations load together |
| Research | a recurring way of writing about LLMs, found by reading the sentences |
| Theory | a shared perception of LLMs within an interaction space |

*Table 2. From loadings to perceptions. The step from model to research is made by a person reading texts. The step from research to theory is an argument we must make, not a result.*

## 2. Why this order

| Order | Work | Reason |
|---|---|---|
| 1 | Qualitative analysis | The claims of kind A depend on it, and B cannot start before the perceptions are described |
| Alongside 1 | Descriptive statistics | Needs no interpretation and no new fits. It also shows what is typical of the data set when we judge a community. |
| 2 | Post-hoc analysis | Its questions should come from the perceptions found in step 1 |
| 3 | Interactions within and between communities | More meaningful once we can say *which* perceptions the mixed articles combine |
| 4 | Methods, then appendix | We will know which measures the results use. The protocol for the qualitative analysis is written in step 1 and goes straight into the methods. |

*Table 3. Proposed order of work.*

## 3. How the qualitative analysis could work

We should fix a short protocol before opening the reported fit's communities. Otherwise we may notice mainly what confirms our first impression. We have both already had access to the stage-2 material, so the analysis will not be fully blind, and the text should say so.

1. **Material for each community:** the hyperedges that contribute most, the sentences they come from, and a set of articles. The articles should include strongly loading ones, randomly drawn ones and ones with mixed memberships, because the top articles alone make a community look more uniform than it is.
2. **The same questions for every community:**
   - What are LLMs called, and what are they compared with?
   - What do they do, and what is done to them?
   - Who uses or meets them?
   - How are they evaluated: benefits, risks, doubts?
3. **Description first, label last.** Each label must be supported by quoted sentences, and we record passages that do not fit it.
4. **A check on unseen text.** For 1,916 of the 2,136 articles, the abstract was not part of the model's input. We can check whether each description also holds in the abstracts of that community's articles.

You would be the interpreter. I would prepare the material and, if useful, a separate second description to compare with yours.

## 4. Proposed next step

1. **Protocol:** I draft it on one to two pages, with the exact numbers of hyperedges, sentences and articles per community, for you to approve before anything is opened.
2. **Descriptive statistics:** I prepare numbered tables and figures for the number of entities per facet, articles per year, and the density and degree distributions of approach 1's five relational matrices.

Recorded as a proposal (RL-657) and pushed.

Shall I go ahead with both: draft the qualitative protocol for your approval, and run the descriptive statistics on the Psychology data set?
