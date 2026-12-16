# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–670)

* **Stage-4 analysis run twice** (owner-submitted): job 26467629, then rerun 26472982 with per-mode measurements (RL-637/638);
  results in `fullscale_pipeline/m1/fit/results/stage4/` (untracked; first run in `job26467629/`).
* **Presented so far:** steps 1–2 (RL-636), step 3 (RL-638), owner Q&A on losses/seeds/modes (literature: Calatayud et al.
  2019 PRE 100:052308; Kopelman et al. 2015 CLUMPAK; Roberts, Stewart & Tingley 2016), 97 vs 31 medoid comparison (RL-639),
  sharpness / top-50 and within-mode stability (RL-640), corrections + cross-approach numbers (RL-641), approach-2 single
  family breakdown (RL-642), step 4 (RL-643), degree-only explanation (RL-644), uniform-model loss + step 5 (RL-645), Table 1 re-explained (RL-646), step 6 (RL-647), owner Q&A on step 6 + script extras (RL-648), L − M decided + gap sizes + affiliation
  opinion (RL-649), within-approach-1 affiliation check (RL-650), rerun cancelled + variant's purpose (RL-651), mode-count veto / K-6 opinion (RL-652), rerun finished + mode origin checks (RL-653), draft landscape paragraph (RL-654), stopping criterion vs mode detection (RL-655), reporting plan (RL-656), claims and next steps (RL-657), descriptives + qualitative protocol draft (RL-658), titles added to the protocol (RL-659), grouping codes into traits (RL-660), protocol reduced to 160 excerpts + 80 titles (RL-661), material from the core of each community (RL-662), loading vs share + no repetition (RL-663), **protocol APPROVED, lists and trial forms ready in `qualitative_analysis/` (RL-664), key on RDS not to be opened before traits are frozen; interface agreed, examples added, forms committed; NEXT: owner codes E001–E010 as a trial, then review the share of "not stated" (RL-665); all material now in `qualitative_analysis/`, OWNER FILLS IN THE FORMS ON GITHUB: fetch before every commit, never force-push or regenerate forms (RL-666); owner coded E001–E010, trial reviewed (RL-667), guidelines extended with the owner's agreement; NEXT: owner adapts E001–E010 and codes E011–E160, assistant only checks for empty fields (RL-668)**. Step 7 postponed (O6).
  **Final rerun FINISHED** (03:01; reproduces job 26472982 exactly + new blocks; results in `fit/results/stage4/`,
  old copy in `job26472982/`). Mode origin checks done (RL-653). Draft report paragraph on approach 1's solution landscape written
  (RL-654). Owner returns to the draft later; use "approach", not "specification"; its Calatayud sentence must be corrected (RL-655 §4). **Waiting for the owner:** whether study B / full corpus set the number of fits by the rarest mode to detect, stopping score secondary (RL-655). **FOCUS NOW: reporting** (owner 2026-12-15; results section first; owner would prefer to report approach 1's selected fit of the main mode). Proposed, not decided: order claims → results (community structure first) → methods → appendix (RL-656); owner called the outline very good; the research is EXPLORATIVE (no prior research questions): claims = perceptions of LLMs per community (qualitative), post-hoc links with OpenAlex context, model-related. Order of work APPROVED (owner: "I approve the order you proposed"): qualitative analysis + descriptives, post-hoc, within / between, methods, appendix. Owner: parents and longer child hyperedges are the most valuable material. Descriptives done (`fit/descriptives_rl658.py`, `fit/results/descriptives/`, untracked). **Waiting for the owner:** approval of `qualitative_analysis/protocol.md` (RL-658; titles added RL-659 at the owner's suggestion); do not open the reported fit's communities before that. Writing rule (owner 2026-12-15): level-specific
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
* **2026-12-16:** owner is coding the excerpts on GitHub (do not touch the forms); study B stage 4 run and compared with A (RL-669/670, latest output below). **Waiting for the owner:** random-thinning control (600 fits), yes or no.

## Latest output (2026-12-16, study B stage 4; RL-670)

Study B is finished, and the result matters for your report: **without the 953 generic hyperedges, the model no longer settles on one stable solution** (K 4, study A's settings). All 200 fits converged and passed all five vetoes, so this is not a failure of the fits.

## 1. How many solutions there are

**Table 1. Solutions found by 100 seeds per approach.** *Same-solution pairs*: share of the 4,950 seed pairs with whole-solution distance d of at most 0.5 (d is 0 for identical solutions; unrelated ones are at about 0.8). *Solutions*: number of seeds in each solution reached by at least 5 seeds.

| Approach | Study | Same-solution pairs | Solutions (seeds in each) |
|---|---|---|---|
| 1 (author facet) | A | 90 % | 2 (95, 5) |
| 1 | B | 27 % | 6 (32, 20, 15, 14, 12, 6) |
| 2 (article×article ties) | A | 100 % | 1 (100) |
| 2 | B | 37 % | 5 (35, 31, 13, 12, 7) |

- **The exact number in B is soft.** If the seeds are grouped in another order, approach 1 gives 5 or 6 solutions and approach 2 gives 3 to 5. Study A's numbers never change.
- **Study B's reported fit is weakly supported.** It stands for 32 and 35 seeds, against 95 and 100 in study A. In both approaches the lowest training loss belongs to a different, smaller solution.

The distances are plotted in [distance_A_vs_B.png](fullscale_pipeline/m1/fit/results/stage4_B/figures/distance_A_vs_B.png).

## 2. Whether study B finds study A's solution

**Table 2. Study A's reported fit against study B's reported fit.** *Articles that move*: share of the 2,136 articles whose main community differs after matching the communities. *Yardstick*: mean of the same quantity between study A's reported fit and the other seeds of its main solution.

| Approach | d, A against B | Yardstick d | Articles that move | Yardstick | Same solution? |
|---|---|---|---|---|---|
| 1 | 0.62 | 0.30 (max 0.37) | 44 % | 22 % | no |
| 2 | 0.45 | 0.27 (max 0.35) | 30 % | 20 % | yes, but loosely |

- **Approach 1:** none of the 100 study-B fits matches either of study A's two solutions.
- **Approach 2:** 26 of the 100 study-B fits match study A's reported fit.

## 3. Whether linked articles are still placed together

**Table 3. Coherence L − M.** L is the mean co-membership of article pairs that share the item, and M that of pairs that do not. Values are means over the seeds of each study's main solution. *Change in SD*: B minus A, divided by the pooled seed SD.

| Pairs of articles sharing | Approach 1: A → B | Change in SD | Approach 2: A → B | Change in SD |
|---|---|---|---|---|
| a child hyperedge, generic ones excluded | 0.050 → 0.086 | +8.0 | 0.035 → 0.070 | +6.3 |
| a child hyperedge, generic ones included | 0.062 → 0.038 | −9.2 | 0.036 → 0.022 | −4.1 |
| an author (approach 2: co-author tie) | 0.192 → 0.203 | +0.8 | 0.395 → 0.420 | +1.5 |
| an organisation | 0.020 → 0.034 | +4.1 | 0.056 → 0.064 | +1.8 |
| a journal | 0.060 → 0.054 | −1.0 | 0.069 → 0.063 | −0.7 |

Study B's communities bring together articles that share *specific* ideas about 1.7 to 2 times as strongly as study A's. Part of this is expected, because each study was fitted to its own ties. So study B gains on specific ideas but loses stability.

## What this means
- **For the model:** study A's stability is a property of the data *with* the generic hyperedges. Stage 0 already showed lower seed stability in study B (RL-303 to 306); here it is much clearer.
- **For your report:** study A's communities remain a valid description of study A's data, and your coding is unaffected. The report should say that their stability depends on keeping the generic academic vocabulary.
- **What we cannot say yet:** whether this is due to the generic hyperedges themselves or simply to having fewer ties. Removing them also removed 13 % of the child×article ties and 18 % of the parent×child ties. K 4 was also chosen on study A, so study B might be more stable at another K.

## Next step
I recommend a control before study B's stage-3 comparisons, which would be hard to interpret with several competing solutions. The control is the "random thinning" named in RL-306: take study A's data, delete as many ties as study B lost, but at random, and fit again.
- **If the thinned data stay stable,** the generic hyperedges themselves hold the solution together.
- **If they also split into several solutions,** the cause is the amount of data.

I would use three random deletions with 200 fits each, 600 fits in total. The fits should take about 1.5 hours on incline32, plus the analysis. I would write down the rules before starting, as I did for study B.

The result is recorded as RL-670 and pushed. I have shown no community contents.

Shall I run the random-thinning control (600 fits on incline32)?
