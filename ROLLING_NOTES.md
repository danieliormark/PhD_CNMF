# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–653)

* **Stage-4 analysis run twice** (owner-submitted): job 26467629, then rerun 26472982 with per-mode measurements (RL-637/638);
  results in `fullscale_pipeline/m1/fit/results/stage4/` (untracked; first run in `job26467629/`).
* **Presented so far:** steps 1–2 (RL-636), step 3 (RL-638), owner Q&A on losses/seeds/modes (literature: Calatayud et al.
  2019 PRE 100:052308; Kopelman et al. 2015 CLUMPAK; Roberts, Stewart & Tingley 2016), 97 vs 31 medoid comparison (RL-639),
  sharpness / top-50 and within-mode stability (RL-640), corrections + cross-approach numbers (RL-641), approach-2 single
  family breakdown (RL-642), step 4 (RL-643), degree-only explanation (RL-644), uniform-model loss + step 5 (RL-645), Table 1 re-explained (RL-646), step 6 (RL-647), owner Q&A on step 6 + script extras (RL-648), L − M decided + gap sizes + affiliation
  opinion (RL-649), within-approach-1 affiliation check (RL-650), rerun cancelled + variant's purpose (RL-651), mode-count veto / K-6 opinion (RL-652), rerun finished + mode origin checks (**RL-653, latest output below**). Step 7 postponed (O6).
  **Final rerun FINISHED** (03:01; reproduces job 26472982 exactly + new blocks; results in `fit/results/stage4/`,
  old copy in `job26472982/`). Mode origin checks done (RL-653). **Waiting for the owner:** whether I draft the report
  paragraph on approach 1's solution landscape (minor mode, loss, coherence, origin checks). No mode-count veto, no K-6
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

## Latest output (2026-12-15, reply to "yes, run the two checks on the saved stage-3 fits"; RL-653)

## First: your rerun has finished and reproduces the earlier results

- **Timing:** the job finished at 03:01.
- **Reproduction:** outside the new blocks, its `stage4_analysis.json` is identical to job 26472982's, with 0 differing values.
- **New blocks, all present:**
  - modes compared (RL-641/642);
  - the uniform model (RL-648);
  - the person-agreement SD (RL-648);
  - L − M (RL-651).
- **L − M values** equal those given in RL-649.
- **The SDs for step 6 Table 2 (main mode):** the cross-approach person agreement (0.700) has an SD over pairs of 0.016, and approach 1's seed-pair agreement (0.760) has 0.021. The gap of 0.060 is therefore about 3–4 times the pair-to-pair spread.

## The two checks on the saved stage-3 fits (RL-653)

Script: `fit/mode_origin_check_rl653.py`. Output: `fit/results/stage4/mode_origin_check_rl653.json` (untracked like the other stage-4 results). It ran in 7 min and fitted nothing.

### (i) Did approach 1's second mode exist before stage 4?

**Method.** I took the 50 stage-3 K-4 fits per approach at the stage-4 settings (W1, J2, A0; 10 hold-out groups × 5 seeds).
- **Distance:** each fit was compared with all 100 stage-4 seeds of its approach by the stage-4 distance between two fits. It is $d$ = 1 − the smallest normalised purity over communities and facets, after joint matching; $d \le 0.5$ means the same solution.
- **Assignment:** each fit goes to the mode of its nearest stage-4 seed, if that distance is ≤ 0.5.

| Approach | (a) Assigned: main mode / second mode / none | (b) Distance to nearest stage-4 seed, min / median / max | (c) Distance to nearest second-mode seed, min / median / max | (d) Stage-4 yardstick: nearest seed of own mode, min / median / max | (e) Stage-4 distance between the modes, min / median / max |
|---|---|---|---|---|---|
| 1 | 50 / 0 / 0 | 0.303 / 0.326 / 0.389 | 0.629 / 0.674 / 0.730 | main 0.256 / 0.278 / 0.321; second 0.293 / 0.313 / 0.326 | 0.655 / 0.677 / 0.692 |
| 2 | 50 / – / 0 | 0.264 / 0.292 / 0.326 | – | 0.211 / 0.237 / 0.267 | – |

*Table 1. Stage-3 K-4 fits at the stage-4 settings, placed in the stage-4 landscape.*
- *Distances are the stage-4 distance $d$ described above.*
- *(a): fits per mode of their nearest stage-4 seed.*
- *(b), (c): over the 50 stage-3 fits.*
- *(d): each stage-4 seed's distance to its nearest other seed in its own mode.*
- *(e): each second-mode seed's distance to its nearest main-mode seed.*

**What Table 1 says.**
- **None of the 50 stage-3 fits lies in the second mode.** All 50 sit in approach 1's main mode, at a median distance of 0.326 from their nearest main-mode seed.
  - That is a little farther than two stage-4 main-mode seeds are from each other (median 0.278). This is expected: the stage-3 fits had 10 % of ties hidden.
  - Their distance to the second mode (median 0.674) equals the distance between the two stage-4 modes (median 0.677).
- **This is not evidence that the second mode is new.** If the mode is reached by 5 % of seeds, 50 fits miss it entirely with probability 0.95⁵⁰ = 0.08.
  - Comparing 0 of 50 with 5 of 100 directly (Fisher's exact test, one-sided) gives p = 0.13.
  - These 50 fits are the same fits whose absence of modes stage 2 already reported (stage 3 reused the stage-2 J2 fits). The check therefore adds a precise placement, not new independent evidence.
  - Over all 150 fits, the second mode has 5 members (3.3 %).
- **Approach 2:** all 50 stage-3 fits lie in its single family.

### (ii) Are the two K-4 modes different mergers of K-6 communities?

**Method.** I compared each of the 100 stage-4 approach-1 seeds with each of the 50 stage-3 K-6 fits of approach 1 (arm J2, 10 hold-out groups × 5 seeds).
- **Nesting** (RL-469): for each K-6 community, the largest share of its membership mass that lies in a single K-4 community, averaged with each K-6 community weighted by its size. 1 means every K-6 community lies inside one K-4 community. Chance: the K-6 fit's rows shuffled.
- **Merger agreement:** each K-6 community goes to its main K-4 community. For the 15 pairs of K-6 communities, two K-4 fits agree on a pair if both put it together, or both keep it apart. Agreement is the share of the 15 pairs on which they agree.
  - Rough reference: if each K-6 community were assigned to one of the 4 communities independently and uniformly, the expected agreement would be (1/4)² + (3/4)² = 0.625.

| Facet | (a) Nesting, main mode | (b) Nesting, second mode | (c) (b) − (a), paired by K-6 fit | (d) Chance-adjusted nesting, main / second | (e) Mixed share, main / second | (f) Merger agreement within main / within second / between modes |
|---|---|---|---|---|---|---|
| article | 0.613 | 0.526 | −0.087 (SD 0.013, SE 0.002) | 0.399 / 0.283 | 0.50 / 0.61 | 0.954 / 0.957 / 0.700 |
| child hyperedge | 0.567 | 0.523 | −0.044 (SD 0.010, SE 0.001) | 0.357 / 0.248 | 0.62 / 0.63 | 0.996 / 0.958 / 0.715 |

*Table 2. How the K-6 communities of stage 3 sit inside the communities of the two K-4 modes.*
- *(a), (b): mean over the seeds of the mode and the 50 K-6 fits.*
- *(c): per K-6 fit, the second mode's mean minus the main mode's; mean, SD and SE over the 50 K-6 fits.*
- *(d): (nesting − chance)/(1 − chance); chance nesting is 0.355 (article) and 0.328 (child).*
- *(e): the share of K-6 communities whose largest share in one K-4 community is below 0.6.*
- *(f): mean over seed pairs and K-6 fits.*
- *The two mode centres (seeds 83 and 31) induce the same merger in none of the 50 K-6 fits.*

**What Table 2 says.**
1. **The two modes group the K-6 communities differently.**
   - Within each mode, seeds group them almost identically: 0.95–1.00.
   - Between the modes, agreement is 0.70, only a little above the 0.625 of independent assignment.
2. **The main mode fits the K-6 structure better.**
   - Articles: K-6 communities lie more cleanly inside the main mode's communities than inside the second mode's, by 0.087 in nesting. That is 6.5 times its SD over K-6 fits, and chance-adjusted 0.399 vs 0.283.
   - Child hyperedges show the same direction, smaller (−0.044).
   - The main mode's nesting (0.613) is close to what RL-469 found for K 4 into K 6 in stage 2 (0.626).
   - In the second mode, 61 % of K-6 article communities are split across K-4 communities (0.6 threshold), against 50 % in the main mode.
3. **So the second mode is not simply another way of merging the same finer building blocks.** If it were, the K-6 communities would nest into it as cleanly as into the main mode. It partly cuts across the communities that the K-6 fits find, and the K-6 fits side with the main mode.

**Limits.**
- The stage-3 fits had 10 % of ties hidden.
- The K-6 fits come from one arm and may themselves contain small modes (stage 2 found 4–6 % at K 6).
- Nesting was measured on articles and child hyperedges only.

### What this means for your two questions

- **Number of modes as a veto.** Approach 1's minor mode looks like a rarely reached (3–5 %), less supported alternative:
  - its fits have slightly higher loss (0.74 main-mode seed SD);
  - its articles are less idea-coherent (−7 SD);
  - finer K-6 solutions do not reproduce its structure.

  That is what a minor local mode usually looks like. It supports reporting it, not vetoing the approach.
- **K 6.** These checks answer the question a K-6 stage 4 would have asked about the modes: the K-6 structure agrees with the main mode, not with the minor one. A K-6 stage 4 would add a K-6 landscape of its own, but not an explanation of the K-4 minor mode.

Recorded as RL-653 and pushed.

Shall I draft, for your approval, the report paragraph on approach 1's solution landscape: the minor mode, its loss and coherence, and these two origin checks?
