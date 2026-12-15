# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–656)

* **Stage-4 analysis run twice** (owner-submitted): job 26467629, then rerun 26472982 with per-mode measurements (RL-637/638);
  results in `fullscale_pipeline/m1/fit/results/stage4/` (untracked; first run in `job26467629/`).
* **Presented so far:** steps 1–2 (RL-636), step 3 (RL-638), owner Q&A on losses/seeds/modes (literature: Calatayud et al.
  2019 PRE 100:052308; Kopelman et al. 2015 CLUMPAK; Roberts, Stewart & Tingley 2016), 97 vs 31 medoid comparison (RL-639),
  sharpness / top-50 and within-mode stability (RL-640), corrections + cross-approach numbers (RL-641), approach-2 single
  family breakdown (RL-642), step 4 (RL-643), degree-only explanation (RL-644), uniform-model loss + step 5 (RL-645), Table 1 re-explained (RL-646), step 6 (RL-647), owner Q&A on step 6 + script extras (RL-648), L − M decided + gap sizes + affiliation
  opinion (RL-649), within-approach-1 affiliation check (RL-650), rerun cancelled + variant's purpose (RL-651), mode-count veto / K-6 opinion (RL-652), rerun finished + mode origin checks (RL-653), draft landscape paragraph (RL-654), stopping criterion vs mode detection (RL-655), reporting plan (**RL-656, latest output below**). Step 7 postponed (O6).
  **Final rerun FINISHED** (03:01; reproduces job 26472982 exactly + new blocks; results in `fit/results/stage4/`,
  old copy in `job26472982/`). Mode origin checks done (RL-653). Draft report paragraph on approach 1's solution landscape written
  (RL-654). Owner returns to the draft later; use "approach", not "specification"; its Calatayud sentence must be corrected (RL-655 §4). **Waiting for the owner:** whether study B / full corpus set the number of fits by the rarest mode to detect, stopping score secondary (RL-655). **FOCUS NOW: reporting** (owner 2026-12-15; results section first; owner would prefer to report approach 1's selected fit of the main mode). Proposed, not decided: order claims → results (community structure first) → methods → appendix (RL-656); waiting for approval + research questions + type of text. Writing rule (owner 2026-12-15): level-specific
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

## Latest output (2026-12-15, reply on the order of planning the reporting; RL-656)

I suggest planning from the claims outwards: **claims → results → methods → appendix**, with the community structure planned before the other results sections. The final text can still follow the usual reading order.

The manuscript is not in the repository, so I am working from your description of it. I assume the study covers the Psychology data set (2,136 articles) and reports approach 1's selected fit from the main mode.

## 1. Planning order

| Step | What we settle | Why at this point |
|---|---|---|
| 1. Claims | The two to four statements a reader should remember, each tied to a research question | Decides what is relevant; without it, every result looks worth keeping |
| 2. Placement | Main text, methods, appendix or left out, for each result we have | Sets the length before any writing |
| 3. Results: community structure | How the four communities are described, and with which tables and figures | The central result. It decides which measures the methods must define. |
| 4. Results: within and between communities | What the absence of links between communities means | Builds on the description in step 3 |
| 5. Results: descriptive statistics | Which distributions a reader needs to follow steps 3 and 4 | Easy to over-report if planned first |
| 6. Results: trust in the reported fit | A short statement on fit and stability | Needs steps 3–5 to know which claims it must support |
| 7. Methods | Only what is needed to understand and reproduce steps 3–6 | Avoids describing measures we never report |
| 8. Appendix | Checks that support a named sentence in the main text | Each item then has a purpose |

*Table 1. Proposed planning order. Second column: the decision made at each step. Third column: the reason for its position.*

## 2. Suggested edits to the structure

**Results**
1. **Data:** your descriptive section, unchanged.
2. **The selected model (new, short):** the number of communities, how well the model fits, and how stable the solution is. Without it, readers meet the communities before knowing why they should trust them.
3. **Community structure of the selected fit.**
4. **Interactions within and between communities.**

**Methods**
- The section on the old Optuna version should be replaced, not extended. The current model differs in its loss, relation weights, selection of K and choice of the reported fit.
- The model selection principles need checking against what we did.

**Appendix**
- Approach 2, the solution landscape, and the robustness and sensitivity checks.

## 3. A rule for placing each result

Ask these questions in order and stop at the first "yes":
1. Would a claim change or lose its meaning without it? → **results**
2. Is it needed to understand or reproduce a reported number? → **methods**
3. Does it show that a claim holds under another reasonable choice? → **appendix**
4. Otherwise → **left out of the manuscript**; it stays in the repository.

Question 4 matters most for us, because much of our record documents how we developed the method, not what we found.

| Result | Main text | Appendix | Left out |
|---|---|---|---|
| Solution landscape | 2–3 sentences: 95 of 100 fits reach one solution, and we report its most representative fit | most of the 690-word draft | seed-level comparisons |
| Model fit | loss removed relative to the degree-only reference, per relational matrix | uniform model; spread over fits | – |
| Choice of K | the rule and the outcome | curves over K; K 6 | calibration history |
| Approach 2 | 1–2 sentences: do the same communities appear? | full comparison | derived-membership variants |
| Journal ties and relation weights | the chosen setting; one sentence that communities depend on the weighting | the approved robustness statements | intermediate arms |
| Links between communities | the finding and its limits | planted-link tests | the unfinished existence test |

*Table 2. Provisional placement of the main groups of results; nothing is decided. "Left out" means left out of the manuscript, not deleted.*

## 4. Two issues to settle early

**The community section has no content yet.** We have measured the communities' size, balance between domains and stability, but have not described what they are about. You postponed that description until we knew which models passed the vetoes. All 100 fits passed, so the condition is met. This is the largest missing piece, and any labelling protocol needs your approval.

**"We found no links between communities" needs careful wording**, because it means different things at different levels:
- **Model:** the fitted core matrices are diagonal. In the K-4 fits we tested, the off-diagonal cells carried 0.0000 of the reconstructed tie weight, and they closed again even when started at 50 %.
- **Research:** the model describes the data as overlapping communities. Connections between communities appear through entities with mixed memberships.
- **Theory:** this does not show that the communities do not interact. In our planted tests, the model could absorb a true link into mixed memberships.

So I would title the section "Interactions within and between communities" and centre it on mixed memberships, with the diagonal core matrices as the finding that leads there.

## 5. Next step

For step 1, I would draft two to four candidate claims. Each would come with its evidence, its main limitation and the research question it answers. I need your research questions in their current wording, and the type of text (thesis chapter or journal article) with any word limit.

Do you approve this planning order, starting with the claims? If so, please paste the research questions and the type of text with your answer.
