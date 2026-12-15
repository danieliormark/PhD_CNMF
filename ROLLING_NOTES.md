# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–652)

* **Stage-4 analysis run twice** (owner-submitted): job 26467629, then rerun 26472982 with per-mode measurements (RL-637/638);
  results in `fullscale_pipeline/m1/fit/results/stage4/` (untracked; first run in `job26467629/`).
* **Presented so far:** steps 1–2 (RL-636), step 3 (RL-638), owner Q&A on losses/seeds/modes (literature: Calatayud et al.
  2019 PRE 100:052308; Kopelman et al. 2015 CLUMPAK; Roberts, Stewart & Tingley 2016), 97 vs 31 medoid comparison (RL-639),
  sharpness / top-50 and within-mode stability (RL-640), corrections + cross-approach numbers (RL-641), approach-2 single
  family breakdown (RL-642), step 4 (RL-643), degree-only explanation (RL-644), uniform-model loss + step 5 (RL-645), Table 1 re-explained (RL-646), step 6 (RL-647), owner Q&A on step 6 + script extras (RL-648), L − M decided + gap sizes + affiliation
  opinion (RL-649), within-approach-1 affiliation check (RL-650), rerun cancelled + variant's purpose (RL-651), mode-count veto / K-6 opinion (**RL-652, latest output below**). Step 7 postponed (O6).
  **Final rerun RESUBMITTED by the owner** (script with L − M; running at 02:59, past step 5). When it finishes:
  check it reproduces job 26472982 (copy in `fit/results/stage4/job26472982/`) plus the new blocks. Cross-approach person
  variant left out (recommended RL-651; owner resubmitted). **Waiting for the owner:** approve or not the two saved-fit checks
  (second mode among stage-3 K-4 fits; K-4 modes as mergers of K-6 communities). No mode-count veto, no K-6 stage 4 (opinion).
* **Key results:** approach 1 has two modes (95 + 5 seeds; second mode seeds 11/31/72/79/89, medoid 31); reported models seed
  97 (approach 1) and 64 (approach 2); approach 2 one family; approach 2 agrees with approach 1's main mode (A_adj 0.642) not
  the second (0.397); the mode switch moves firmly placed entities (communities 0/2/3 recombined, community 1 shared).
* **Decided 2026-12-15:** correlation of tie co-membership between two fits (GLOSSARY, RL-640); linked-minus-unlinked
  co-membership difference L − M (GLOSSARY, RL-649).
* **Script changes not yet run on the stage-4 fits:** `fit/stage4_analysis.py` blocks `modes_compared` (RL-641/642),
  `uniform_model` and person-agreement SD (RL-648), L − M (RL-651), all smoke-tested; final rerun resubmitted (RL-652).
* **Open questions to the owner:** Holm vs no correction for between-mode comparisons; stage-2/3 check whether the second
  mode existed earlier (offered); swap-fit classification to stage-4 modes (offered, after the swap is fitted).
* **Graded swap BUILT, not submitted:** `bash fit/slurm/stage4_swap.sh` (80 fits).
* **Still open (older):** O2/O3 parts not agreed; GLOSSARY subscript conversion; K-6 reserve trigger; study B (RL-616);
  paused link work; job-26123985 comparison (outputs not committed); RL-544; α (2.6).
* **Standing rules:** OpenAlex key only as an environment variable, never in files; author data stay on RDS; no long
  scripts or agents without permission; owner submits CSF runs; spell out matrix objects (owner's matrix algebra limited);
  facet labels as subscripts (U_article); RUN_LOG appended with `>>` only, byte count checked before and after.

## Latest output (2026-12-15, reply to "should the number of modes be a veto / run stage 4 at K 6?"; RL-652)

Your resubmitted job is running: at 02:59 it had passed step 5 and the modes comparison. I will read it when it finishes.

## Short answer

- **Number of modes as a veto: no.** It does not measure instability on its own, and adding it now would change a pre-registered rule after seeing the result.
- **A stage-4 run at K 6: not for this purpose.** What we already know predicts a more multimodal landscape at K 6, not a cleaner one. There is also no rule saying what a K-6 result would change.
- **The concern behind both questions is worth a cheaper check on fits we already have** (proposal at the end).

## 1. Should the number of modes be a veto?

**What the stage-4 landscape is.**
- Approach 1: a main mode of 95 seeds and a second mode of 5 seeds.
- Approach 2: one family of 100 seeds.
- **The pre-registered landscape check passed in both approaches.** This is the stopping score of Calatayud et al. (2019): the share of seeds that fall into a mode found among the other seeds. It is 1.0 in both, so the pre-registered top-up of 50 seeds did not fire.
- **The two modes do not come from a single facet.** Leaving out any one facet still gives two clusters of seeds in approach 1.
- **The second mode's fits are slightly worse.** Their training loss is 0.71 higher than the main mode's mean. That is 0.74 main-mode seed SD, or 3.1 SE of the difference.

**Why I would not make it a veto.**
1. **The count depends on how hard we look.** It depends on the number of seeds and on the two clustering settings (distance ≤ 0.5 for the same solution, at least 5 seeds per mode).
   - Stage 2 saw no mode at K 4 in 50 fits per approach. It could only exclude modes reached by more than about 6 % of seeds.
   - Stage 4 used 100 seeds precisely to find modes of about 5 %, and found one.
   - A veto on the count would penalise the more thoroughly sampled model.
2. **Multiple modes are an expected property of non-convex models like ours.** The methodological literature treats them as something to explore and report, not as grounds for rejecting a model.
   - Roberts, Stewart & Tingley (2016) on local modes of topic models.
   - Calatayud et al. (2019), whose stopping score we use, on exploring the solution landscape in community detection.
   - Kopelman et al. (2015), whose CLUMPAK software groups repeated runs of mixed-membership clustering into major and minor modes and reports both.
3. **Instability in the worrying sense means noise:** seeds that disagree with each other at random. Approach 1 does not look like that.
   - 95 % of seeds reach one solution, whose seeds agree with each other (A_adj 0.659 within the main mode).
   - The 5 other seeds agree with each other at least as well (0.676) on a distinct, reproducible alternative. It reorganises the semantic side: communities 0, 2 and 3 are recombined, community 1 is shared.
   - This is a structured landscape: one dominant solution and one minor alternative that the data also support. That is a finding about the data, not a failure of the model.
4. **The vetoes were fixed before stage 4 was read** (RL-631/632). A new veto now would fire only on approach 1, and we would be choosing it knowing that. That is a rule changed after seeing the result.

**What I would do instead.**
- **Report the landscape as a result:**
  - the main mode's share of seeds (0.95);
  - the stopping score (1.0);
  - a description of the minor mode (lower idea coherence, −7 seed SD; slightly higher loss).
- **Report the difference between the approaches descriptively.** Approach 2 reaches one solution from every initialisation, approach 1 does not. This fits step 6's "no ranking".
- **For the next studies** (study B, the full corpus), fix a graded landscape criterion before fitting, as a flag rather than a veto: the main mode's share of seeds and the stopping score, each with a threshold.

## 2. A stage-4 analysis at K 6?

**What it could show:** the K-6 landscape (one mode or several) and whether K 6 passes the vetoes and criteria on 100 seeds per approach. Cost: 200 fits (about 20–35 CPU-hours, more at K 6), plus the analysis.

**What we already know about K 6:**
- **Held-out prediction:** K 6 is the formal best in both approaches, but only 0.86 / 0.82 SE above K 4, which is not distinguishable (RL-453, RL-464).
- **Seed noise is larger at K 6.** Two seeds differ by a mean per-article total variation distance of 0.34 vs 0.23 (approach 1) and 0.35 vs 0.22 (approach 2) (RL-478).
- **Stage 2 already found small modes at K 6** (4–6 % of seeds in 50 fits), and none at K 4 (design doc, 2026-12-04).
- **Stage 3 at K 6** gave the same verdicts as at K 4 on the approach comparison, A1 vs A0 and article×article (RL-608).

From this I expect a K-6 stage 4 to show a more multimodal landscape, not a cleaner one. It would most likely confirm K 4 rather than challenge it.

**The rule matters more than the run.** K 4 was chosen in RL-482 on held-out prediction and the other K measurements; K 6 is the reserve, with no trigger stated.
- Before running K 6 we would need to say what result would change what. For example, would a single-mode K 6 replace K 4?
- Switching K because K 4 has a 5 % minor mode would mean choosing K by a criterion added after the result. K 6's higher seed noise would also argue against it.
- Without such a rule, the 200 fits would produce numbers we could not act on.

**The informative question behind your concern.** Is the minor mode a sign that 4 communities are too few? If the semantic side has, say, five or six groups, K 4 must merge some of them, and the two modes could be two different ways of merging. The second mode's pattern fits this: three communities are recombined and one stays. This can be checked without new fits:
- **(i) Did the second mode exist before stage 4?** Look for it among the stage-3 K-4 fits fitted at the stage-4 settings (W1, J2, A0; 50 fits per approach, with 10 % of ties held out). At 5 %, about 2–3 such fits are expected. This is the check offered earlier.
- **(ii) Are the two modes different mergers of K-6 communities?** Map the communities of both K-4 modes onto the saved K-6 fits of stage 3, using the nesting measure of RL-469/470 (the share of a finer community's membership that lies in one coarser community), with its seed-noise yardstick.
  - **If yes:** the minor mode is a merger alternative. K 6 then gives the reader the finer structure, as a robustness result beside K 4.
  - **If no:** the minor mode is an alternative solution that finer structure does not explain. That is also worth reporting.

Both checks are scratch scripts on saved fits, minutes each, with no new fits. The nesting measure exists (RL-469); applying it to the modes is new, so I would not run it without your approval.

Recorded as RL-652 and pushed.

Shall I run the two checks on the saved stage-3 fits: (i) whether approach 1's second mode appears among the K-4 fits at the stage-4 settings, and (ii) whether the two K-4 modes are different mergers of the K-6 communities?
