# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–661)

* **Stage-4 analysis run twice** (owner-submitted): job 26467629, then rerun 26472982 with per-mode measurements (RL-637/638);
  results in `fullscale_pipeline/m1/fit/results/stage4/` (untracked; first run in `job26467629/`).
* **Presented so far:** steps 1–2 (RL-636), step 3 (RL-638), owner Q&A on losses/seeds/modes (literature: Calatayud et al.
  2019 PRE 100:052308; Kopelman et al. 2015 CLUMPAK; Roberts, Stewart & Tingley 2016), 97 vs 31 medoid comparison (RL-639),
  sharpness / top-50 and within-mode stability (RL-640), corrections + cross-approach numbers (RL-641), approach-2 single
  family breakdown (RL-642), step 4 (RL-643), degree-only explanation (RL-644), uniform-model loss + step 5 (RL-645), Table 1 re-explained (RL-646), step 6 (RL-647), owner Q&A on step 6 + script extras (RL-648), L − M decided + gap sizes + affiliation
  opinion (RL-649), within-approach-1 affiliation check (RL-650), rerun cancelled + variant's purpose (RL-651), mode-count veto / K-6 opinion (RL-652), rerun finished + mode origin checks (RL-653), draft landscape paragraph (RL-654), stopping criterion vs mode detection (RL-655), reporting plan (RL-656), claims and next steps (RL-657), descriptives + qualitative protocol draft (RL-658), titles added to the protocol (RL-659), grouping codes into traits (RL-660), protocol reduced to 160 excerpts + 80 titles (**RL-661, latest output below**). Step 7 postponed (O6).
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

## Latest output (2026-12-15, fewer items, titles as a third; RL-661)

Agreed, 480 items would be too many. I understood you as wanting **one set of 240 items, part of them titles**, and changed the draft accordingly.

**Table 1. Proposed material per community.** *Before* and *now*: number of items you would code. Every item comes from a different article.

| Set | Before | Now |
|---|---|---|
| A. Strongest parent hyperedges | 20 | 15 |
| B. Random parent hyperedges | 20 | 15 |
| C. Longer child hyperedges with an LLM term | 20 | 10 |
| T. Titles | 60 | 20 |
| **Per community** | **120** | **60** |
| **All four communities** | **480** | **240** (160 excerpts, 80 titles) |

I reduced the child hyperedges most, because every parent contains an LLM term and shows the whole sentence context.

**Two choices behind this**
- **Titles come from other articles than the excerpts**, drawn at random from articles with at least half of their membership in the community. This way we still cover 60 articles per community. The cost is that title and excerpt of the same article are no longer compared, except in the 12 articles per community that you read more fully.
- **Titles are coded after the excerpts and counted separately.** Only 13.5 % of all titles name an LLM. Most would therefore be "not stated" for role and judgement, and counting them together with the excerpts would make every trait look rarer than it is.

**What we lose: only larger differences between communities can be detected**

**Table 2. Smallest difference we can distinguish from chance.** In percentage points, between a trait's share in one community and its share in the other three together, for traits found in 30–50 % of items (95 % interval).

| | Before | Now |
|---|---|---|
| Excerpts | 13–15 (60 against 180) | 16–18 (40 against 120) |
| Titles | 13–15 (60 against 180) | 23–25 (20 against 60) |

For example, suppose 50 % of the titles in one community state a risk. The share in the other three would have to be about 25 % or lower before we could call this characteristic. I think that is acceptable for an explorative study: the excerpts carry the main findings, and the titles mostly show what the articles are about.

**A possible addition that needs no coding from you:** I can count how many titles name an LLM in each community, using all 2,136 titles. This would make up for the small number of coded titles on that one point.

The [protocol draft](plans/ticket107_layer2/qualitative_protocol.md) is updated (RL-661). The grouping procedure stays the same.

Do you approve the protocol in this form, with 160 excerpts and 80 titles, the new measures (trait counts and their comparison between communities, title coding, abstract check, agreement between coders) and the automatic count of titles naming an LLM, so that I can prepare the two shuffled lists?
