# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–651)

* **Stage-4 analysis run twice** (owner-submitted): job 26467629, then rerun 26472982 with per-mode measurements (RL-637/638);
  results in `fullscale_pipeline/m1/fit/results/stage4/` (untracked; first run in `job26467629/`).
* **Presented so far:** steps 1–2 (RL-636), step 3 (RL-638), owner Q&A on losses/seeds/modes (literature: Calatayud et al.
  2019 PRE 100:052308; Kopelman et al. 2015 CLUMPAK; Roberts, Stewart & Tingley 2016), 97 vs 31 medoid comparison (RL-639),
  sharpness / top-50 and within-mode stability (RL-640), corrections + cross-approach numbers (RL-641), approach-2 single
  family breakdown (RL-642), step 4 (RL-643), degree-only explanation (RL-644), uniform-model loss + step 5 (RL-645), Table 1 re-explained (RL-646), step 6 (RL-647), owner Q&A on step 6 + script extras (RL-648), L − M decided + gap sizes + affiliation
  opinion (RL-649), within-approach-1 affiliation check (RL-650), rerun cancelled + variant's purpose (**RL-651, latest output below**). Step 7 postponed (O6).
  **Final rerun CANCELLED by the owner** (only `stage4_analysis_run.log` rewritten; results = job 26472982, copy in
  `fit/results/stage4/job26472982/`). L − M now in the script (RL-651). **Waiting for the owner:** agree to leave out the
  cross-approach person variant (recommended) → script final → owner resubmits `fit/slurm/stage4_analysis.sh`.
* **Key results:** approach 1 has two modes (95 + 5 seeds; second mode seeds 11/31/72/79/89, medoid 31); reported models seed
  97 (approach 1) and 64 (approach 2); approach 2 one family; approach 2 agrees with approach 1's main mode (A_adj 0.642) not
  the second (0.397); the mode switch moves firmly placed entities (communities 0/2/3 recombined, community 1 shared).
* **Decided 2026-12-15:** correlation of tie co-membership between two fits (GLOSSARY, RL-640); linked-minus-unlinked
  co-membership difference L − M (GLOSSARY, RL-649).
* **Script changes not yet run on the stage-4 fits:** `fit/stage4_analysis.py` blocks `modes_compared` (RL-641/642),
  `uniform_model` and person-agreement SD (RL-648), L − M (RL-651), all smoke-tested; final rerun to be resubmitted.
* **Open questions to the owner:** Holm vs no correction for between-mode comparisons; stage-2/3 check whether the second
  mode existed earlier (offered); swap-fit classification to stage-4 modes (offered, after the swap is fitted).
* **Graded swap BUILT, not submitted:** `bash fit/slurm/stage4_swap.sh` (80 fits).
* **Still open (older):** O2/O3 parts not agreed; GLOSSARY subscript conversion; K-6 reserve trigger; study B (RL-616);
  paused link work; job-26123985 comparison (outputs not committed); RL-544; α (2.6).
* **Standing rules:** OpenAlex key only as an environment variable, never in files; author data stay on RDS; no long
  scripts or agents without permission; owner submits CSF runs; spell out matrix objects (owner's matrix algebra limited);
  facet labels as subscripts (U_article); RUN_LOG appended with `>>` only, byte count checked before and after.

## Latest output (2026-12-15, reply to the cancellation and "explain the purpose and added value of the cross-approach variant"; RL-651)

## The cancelled rerun

Cancelling was fine, and nothing was lost.
- **What the cancelled job touched.** It had reached step 3 and rewrote only `stage4_analysis_run.log`. Every other file in `fit/results/stage4/` is still job 26472982's, and a copy is also in `job26472982/`. The per-entity arrays on RDS are written in step 5, which the job did not reach.
- **The script now contains L − M** in step 6, for the reported model, the seeds and each mode. It also reports the linked share s of all article pairs.
- **Smoke test** (12 test fits): L − M equals the uniform-null excess ÷ (1 − s) exactly, for every pair set in both approaches, and every other output is unchanged.
- **The script now contains everything you approved.** The one open item is the cross-approach variant below.

## The cross-approach variant: purpose and added value

**What step 6 asks about persons.** Approach 2 has no author facet, so it says nothing about persons directly. To compare the approaches on persons, we construct a person position from approach 2, then compare it with the membership approach 1 fits for the same person.
- **The current construction** uses the person's articles: approach 2's article memberships, averaged with the author×article tie values.
- **Its yardstick** is the same construction inside approach 1 (0.820).
- **Both sides use articles only**, so the comparison is like with like. The result is 0.700 against 0.820; chance-adjusted, 84 % of approach 1's seed-to-seed agreement.

**What the variant would change.** It would build the approach-2 person position from articles and organisations, weighted as the loss weights them, and use the yardstick 0.857 (RL-650).

**New knowledge it could add.**
1. **Whether approach 2 places a person's institutional context in the same communities as approach 1.** This is mostly known already: organisations are the facet on which the approaches agree least (cross-approach A_adj 0.457, step 6 Table 1). The variant would re-measure that disagreement, restricted to the organisations of the 772 persons and weighted by their ties. It would be new only if those organisations behave differently from organisations in general.
2. **A more complete approach-2 person position**, closer to how approach 1 builds an author row. This is not needed for a fair comparison, because the article-only comparison already uses the same construction on both sides.

**What it cannot add.** It cannot tell us anything about which approach places persons better. Approach 2 has no persons, so both versions measure our construction from approach 2, not approach 2's own view of persons.

**Its likely outcome is largely predictable.** It mixes two agreements we have already measured: articles (A_adj 0.607) and organisations (0.457). A lower result than the article-only one would mostly restate the organisation disagreement, and it would be hard to attribute to persons.

**A correction to my earlier recommendation.** In RL-649 I said that if the organisation part raised the 0.820, the variant should be reported beside the main measure. That rule was too quick.
- RL-650 shows that the article-only construction is incomplete inside approach 1: organisations close 19 % of what it does not reproduce.
- But because both sides of the step-6 comparison use the same construction, that incompleteness does not bias the comparison.
- RL-650's result is still useful as a note to step 6 Table 2. It explains part of why approach 1's own derivation stays at 0.820 and not 1.

**My recommendation.** Leave the variant out. The script as it stands now, with L − M, is then final for your resubmission:

```
sbatch /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/stage4_analysis.sh
```

Recorded as RL-651 and pushed.

Do you agree to leave out the cross-approach variant, so that the script as it is now is final and you can resubmit the rerun?
