# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–663)

* **Stage-4 analysis run twice** (owner-submitted): job 26467629, then rerun 26472982 with per-mode measurements (RL-637/638);
  results in `fullscale_pipeline/m1/fit/results/stage4/` (untracked; first run in `job26467629/`).
* **Presented so far:** steps 1–2 (RL-636), step 3 (RL-638), owner Q&A on losses/seeds/modes (literature: Calatayud et al.
  2019 PRE 100:052308; Kopelman et al. 2015 CLUMPAK; Roberts, Stewart & Tingley 2016), 97 vs 31 medoid comparison (RL-639),
  sharpness / top-50 and within-mode stability (RL-640), corrections + cross-approach numbers (RL-641), approach-2 single
  family breakdown (RL-642), step 4 (RL-643), degree-only explanation (RL-644), uniform-model loss + step 5 (RL-645), Table 1 re-explained (RL-646), step 6 (RL-647), owner Q&A on step 6 + script extras (RL-648), L − M decided + gap sizes + affiliation
  opinion (RL-649), within-approach-1 affiliation check (RL-650), rerun cancelled + variant's purpose (RL-651), mode-count veto / K-6 opinion (RL-652), rerun finished + mode origin checks (RL-653), draft landscape paragraph (RL-654), stopping criterion vs mode detection (RL-655), reporting plan (RL-656), claims and next steps (RL-657), descriptives + qualitative protocol draft (RL-658), titles added to the protocol (RL-659), grouping codes into traits (RL-660), protocol reduced to 160 excerpts + 80 titles (RL-661), material from the core of each community (RL-662), loading vs share + no repetition (**RL-663, latest output below**). Step 7 postponed (O6).
  **Final rerun FINISHED** (03:01; reproduces job 26472982 exactly + new blocks; results in `fit/results/stage4/`,
  old copy in `job26472982/`). Mode origin checks done (RL-653). Draft report paragraph on approach 1's solution landscape written
  (RL-654). Owner returns to the draft later; use "approach", not "specification"; its Calatayud sentence must be corrected (RL-655 §4). **Waiting for the owner:** whether study B / full corpus set the number of fits by the rarest mode to detect, stopping score secondary (RL-655). **FOCUS NOW: reporting** (owner 2026-12-15; results section first; owner would prefer to report approach 1's selected fit of the main mode). Proposed, not decided: order claims → results (community structure first) → methods → appendix (RL-656); owner called the outline very good; the research is EXPLORATIVE (no prior research questions): claims = perceptions of LLMs per community (qualitative), post-hoc links with OpenAlex context, model-related. Order of work APPROVED (owner: "I approve the order you proposed"): qualitative analysis + descriptives, post-hoc, within / between, methods, appendix. Owner: parents and longer child hyperedges are the most valuable material. Descriptives done (`fit/descriptives_rl658.py`, `fit/results/descriptives/`, untracked). **Waiting for the owner:** approval of `plans/ticket107_layer2/qualitative_protocol.md` (RL-658; titles added RL-659 at the owner's suggestion); do not open the reported fit's communities before that. Writing rule (owner 2026-12-15): level-specific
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

## Latest output (2026-12-15, loading vs share; children outside the selected parents; RL-663)

## 1. Loading and membership share

They are closely related, because the share is calculated from the loadings, but they answer different questions:
- **Loading:** how strongly does this entity stand out *within the community*? You compare entities **down a column** of the factor matrix.
- **Membership share:** how is this entity *divided between the communities*? You compare communities **along a row**.

The share of entity i in community k is its loading there, multiplied by the community's weight, divided by the same products summed over all communities:

$$p_{ik} = \frac{u_{ik}\, w_k}{\sum_{l=1}^{K} u_{il}\, w_l}$$

- $u_{ik}$: the loading of entity i on community k, after scaling each column to length 1.
- $w_k$: the weight of community k, the same for all entities of one type (e.g. all articles).

**Table 1. Invented example: four articles, two communities with equal weights.** *Share in 1* = loading in 1 ÷ sum of the row.

| Article | Loading in 1 | Loading in 2 | Calculation | Share in 1 |
|---|---|---|---|---|
| P: 100 sentences about LLMs, all fitting community 1 | 0.90 | 0.00 | 0.90 / 0.90 | 1.00 |
| Q: 2 such sentences, both fitting community 1 | 0.10 | 0.00 | 0.10 / 0.10 | 1.00 |
| R: 60 sentences, half fitting each community | 0.42 | 0.42 | 0.42 / 0.84 | 0.50 |
| S: 100 sentences, all fitting community 2 | 0.00 | 0.91 | 0.00 / 0.91 | 0.00 |

- **P and Q have the same share but very different loadings.** Dividing by the row sum removes the entity's size, so the share no longer shows that P contributes far more to community 1.
- **R has a higher loading than Q but a lower share.** It is more prominent in community 1, but belongs to it only half.

**In the reported fit:** among the articles with a share of at least 0.99, loadings still differ 5- to 11-fold (90th against 10th percentile, depending on the community). For parents the factor is about 2. This is why we need both: the share shows *that* an entity belongs to a community, and the loading *how prominent* it is there.

## 2. Longer child hyperedges outside the selected parents

I agree: a child inside a selected parent would show you the same words twice and waste one of the 40 excerpts. I checked this on the test selection.

**Table 2. Overlap among the 10 selected children per community.** *Range*: lowest to highest number over the four communities.

| Kind of overlap | Range |
|---|---|
| The child is a member of a selected parent | 0 of 10 |
| All words of the child also occur in a selected parent from another article | 0–2 of 10 |
| All words of the child also occur in another selected child | 0–2 of 10 |

The first kind cannot occur, because the parents are drawn from articles that do not contain the selected children. The other two can, so I added a **no-repetition rule**:
- If a parent contains all words of a selected child, we skip that parent and take the next strongest. In the test this costs almost nothing: the typical (median) loading of the selected parents falls by at most 2 %.
- If one child contains all words of another, we keep the longer one and take the next strongest child. I have not tested the cost of this part.

**A stricter version would not work well.** We could exclude every child that is a member of *any* longer parent, selected or not. But every longer child with an LLM term belongs to at least one parent, and 92 % belong to a parent of 6 or more words. Only 201–378 children per community would remain, and the typical loading of the 10 selected would fall to 26–37 % of its present value. We would move away from the core, which is what you wanted to avoid. I therefore understood your point as "not inside the parents we select".

The [protocol draft](plans/ticket107_layer2/qualitative_protocol.md) now contains the rule, and the explanation of loading and share is in the [glossary](GLOSSARY.md) as E16 (RL-663).

Do you approve the protocol with the selection rule, the no-repetition rule, 160 excerpts and 80 titles, and the new measures (trait counts and their comparison between communities, title coding, abstract check, agreement between coders, automatic count of titles naming an LLM), so that I can prepare the two shuffled lists?
