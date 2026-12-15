# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–650)

* **Stage-4 analysis run twice** (owner-submitted): job 26467629, then rerun 26472982 with per-mode measurements (RL-637/638);
  results in `fullscale_pipeline/m1/fit/results/stage4/` (untracked; first run in `job26467629/`).
* **Presented so far:** steps 1–2 (RL-636), step 3 (RL-638), owner Q&A on losses/seeds/modes (literature: Calatayud et al.
  2019 PRE 100:052308; Kopelman et al. 2015 CLUMPAK; Roberts, Stewart & Tingley 2016), 97 vs 31 medoid comparison (RL-639),
  sharpness / top-50 and within-mode stability (RL-640), corrections + cross-approach numbers (RL-641), approach-2 single
  family breakdown (RL-642), step 4 (RL-643), degree-only explanation (RL-644), uniform-model loss + step 5 (RL-645), Table 1 re-explained (RL-646), step 6 (RL-647), owner Q&A on step 6 + script extras (RL-648), L − M decided + gap sizes + affiliation
  opinion (RL-649), within-approach-1 affiliation check (**RL-650, latest output below**). Step 7 postponed (O6).
  **Final rerun SUBMITTED by the owner (2026-12-15), running since 02:41**, `fit/slurm/stage4_analysis.sh`; job-26472982 outputs copied to
  `fit/results/stage4/job26472982/`. When it finishes: check it reproduces job 26472982 plus the new blocks; compute L − M from
  its JSON; then add L − M to the script. **Waiting for the owner:** approve or not the cross-approach person variant with the organisation part
  (RL-650; scratch first, script after the rerun).
* **Key results:** approach 1 has two modes (95 + 5 seeds; second mode seeds 11/31/72/79/89, medoid 31); reported models seed
  97 (approach 1) and 64 (approach 2); approach 2 one family; approach 2 agrees with approach 1's main mode (A_adj 0.642) not
  the second (0.397); the mode switch moves firmly placed entities (communities 0/2/3 recombined, community 1 shared).
* **Decided 2026-12-15:** correlation of tie co-membership between two fits (GLOSSARY, RL-640); linked-minus-unlinked
  co-membership difference L − M (GLOSSARY, RL-649).
* **Script changes not yet run on the stage-4 fits:** `fit/stage4_analysis.py` blocks `modes_compared` (RL-641/642),
  `uniform_model` and person-agreement SD (RL-648), all smoke-tested; final rerun submitted (RL-649).
* **Open questions to the owner:** Holm vs no correction for between-mode comparisons; stage-2/3 check whether the second
  mode existed earlier (offered); swap-fit classification to stage-4 modes (offered, after the swap is fitted).
* **Graded swap BUILT, not submitted:** `bash fit/slurm/stage4_swap.sh` (80 fits).
* **Still open (older):** O2/O3 parts not agreed; GLOSSARY subscript conversion; K-6 reserve trigger; study B (RL-616);
  paused link work; job-26123985 comparison (outputs not committed); RL-544; α (2.6).
* **Standing rules:** OpenAlex key only as an environment variable, never in files; author data stay on RDS; no long
  scripts or agents without permission; owner submits CSF runs; spell out matrix objects (owner's matrix algebra limited);
  facet labels as subscripts (U_article); RUN_LOG appended with `>>` only, byte count checked before and after.

## Latest output (2026-12-15, reply to "yes, run the within-approach-1 affiliation check"; RL-650)

## Within-approach-1 affiliation check (RL-650)

**What was compared.** I used every one of the 100 approach-1 stage-4 fits, and the 793 persons with at least 2 articles. 772 of them have at least one affiliation. For each person, the fitted weighted author membership (their row of U_author, weighted by community mass) was compared with four memberships derived from the same fit:

- **(A) articles only:** the tie-value-weighted average of the person's articles' weighted memberships. This is the step-6 "own derivation".
- **(F) organisations only:** the tie-value-weighted average of the weighted memberships of the person's organisations.
- **(C) both, weighted a priori:**

$$\tilde m_a \propto w_{\text{author×article}} \sum_i x_{ai}\, m_i \;+\; w_{\text{author×affiliation}} \sum_o y_{ao}\, q_o$$

  - $w$ are the relation weights the training loss uses (both 1/6 under W1).
  - $x$, $y$ are the tie values.
  - $m_i$, $q_o$ are the article and organisation memberships.

  This is how the loss itself weights the two matrices that pull an author row. With this weighting, the organisation part carries 38 % of a person's total pull on average.
- **(H) both, 50/50:** each part normalised first, then averaged. This is a sensitivity variant whose weight is not taken from the model.

Agreement is 1 − mean Jensen–Shannon distance (natural log) over persons, as in step 6 Table 2. Chance is the derived rows shuffled among the persons. The check reads saved factors only; it ran in 4 s.

| Derived from | (a) Agreement, mean ± SD over fits | (b) Chance | (c) Chance-adjusted | (d) Minus (A), same fit: mean ± SD (SE) | (e) Fits where higher than (A) |
|---|---|---|---|---|---|
| (A) articles only | 0.820 ± 0.007 | 0.403 | 0.699 | — | — |
| (F) organisations only (772 persons) | 0.746 ± 0.009 | 0.398 | 0.578 | −0.073 ± 0.011 (0.001) | 0 of 95 |
| (C) both, a priori weights | 0.857 ± 0.006 | 0.413 | 0.756 | +0.036 ± 0.007 (0.0007) | 95 of 95 |
| (H) both, 50/50 | 0.845 ± 0.006 | 0.412 | 0.736 | +0.025 ± 0.007 (0.0008) | 95 of 95 |

*Table 1. Approach 1's fitted author memberships vs memberships derived within the same fit, approach-1 main mode (95 fits), 793 persons.*
- *(a): 1 − mean JS distance over persons, mean ± SD over fits.*
- *(b): (a) with the derived memberships shuffled among persons.*
- *(c): ((a) − (b)) / (1 − (b)).*
- *(d): the difference to (A) within each fit, mean ± SD over fits, SE of the mean in brackets.*
- *(e): the number of fits in which the variant agrees more than (A).*
- *Row (F) covers only the 772 persons with an affiliation. On those 772 persons, (A) is 0.819 and (C) − (A) is +0.037.*
- *The 5 second-mode fits give the same picture: (A) 0.820, (C) 0.850, difference +0.030 ± 0.006 (5 of 5 fits).*

**What Table 1 says.**
- **The affiliation part raises the ceiling, by a modest amount.** A person's fitted author membership agrees more with a membership derived from articles and organisations (C) than from articles alone (A).
  - Raw agreement: 0.857 vs 0.820, +0.036. This is five times the fit-to-fit SD of the difference and 50 times its SE, and it holds in every fit.
  - Chance-adjusted: 0.756 vs 0.699.
  - The part of the author membership that the derivation does not reproduce (1 − chance-adjusted agreement) shrinks from 0.301 to 0.244, by 19 %.
- **Organisations alone reproduce the author membership worse than articles alone:** 0.746 vs 0.820. The organisation part adds information to the articles but does not replace them.
- **The weighting choice matters little.** The model's own weighting (C) does better than 50/50 (H) by 0.011.
- **Most of the gap remains.** Even with both parts, the derived membership is not the fitted one: 0.857, not 1. The fitted author row is not simply a weighted average of its neighbours' memberships. I have not checked what accounts for the rest, so I do not claim a cause.

**Consequence for step 6.** My earlier condition ("if it raises the 0.820, report the variant beside the main measure") is met.
- **The variant:** approach 1's fitted author memberships vs memberships derived from approach 2's article and organisation memberships, with weights (C).
- **Its yardstick:** this table's 0.857, instead of 0.820.
- **The main measure stays article-only**, as in the spec.
- **Caution:** organisations are the facet on which the two approaches agree least (cross-approach A_adj 0.457). Part of any change in the variant will come from that disagreement, not from the persons.

**Your rerun** started at 02:41 and had reached step 3 at 02:46. It loaded the scripts when it started, so nothing done since affects it.

**Files:**
- script: `fit/affiliation_check_rl650.py` (committed);
- output: `fit/results/stage4/affiliation_check_rl650.json` (untracked like the other stage-4 results; means per fit and counts only, no person-level data).

Recorded as RL-650 and pushed.

Shall I compute the cross-approach variant: approach 1's author memberships vs memberships derived from approach 2's article and organisation memberships with weights (C)? I would run it first as a scratch on the saved fits (a few minutes, no fits), and after your rerun finishes add it to the script beside the article-only measure.
