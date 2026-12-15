# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–648)

* **Stage-4 analysis run twice** (owner-submitted): job 26467629, then rerun 26472982 with per-mode measurements (RL-637/638);
  results in `fullscale_pipeline/m1/fit/results/stage4/` (untracked; first run in `job26467629/`).
* **Presented so far:** steps 1–2 (RL-636), step 3 (RL-638), owner Q&A on losses/seeds/modes (literature: Calatayud et al.
  2019 PRE 100:052308; Kopelman et al. 2015 CLUMPAK; Roberts, Stewart & Tingley 2016), 97 vs 31 medoid comparison (RL-639),
  sharpness / top-50 and within-mode stability (RL-640), corrections + cross-approach numbers (RL-641), approach-2 single
  family breakdown (RL-642), step 4 (RL-643), degree-only explanation (RL-644), uniform-model loss + step 5 (RL-645), Table 1 re-explained (RL-646), step 6 (RL-647), owner Q&A on step 6 + script extras (**RL-648, latest output below**). Step 7 postponed (O6).
  **Waiting for the owner:** approve or not the linked-minus-unlinked co-membership difference (L − M); then the owner
  submits the final rerun `fit/slurm/stage4_analysis.sh` (move job-26472982 outputs to `fit/results/stage4/job26472982/` first).
* **Key results:** approach 1 has two modes (95 + 5 seeds; second mode seeds 11/31/72/79/89, medoid 31); reported models seed
  97 (approach 1) and 64 (approach 2); approach 2 one family; approach 2 agrees with approach 1's main mode (A_adj 0.642) not
  the second (0.397); the mode switch moves firmly placed entities (communities 0/2/3 recombined, community 1 shared).
* **Decided 2026-12-15:** correlation of tie co-membership between two fits (GLOSSARY, RL-640).
* **Script changes not yet run on the stage-4 fits:** `fit/stage4_analysis.py` blocks `modes_compared` (RL-641/642),
  `uniform_model` and person-agreement SD (RL-648), all smoke-tested; one final rerun pending.
* **Open questions to the owner:** Holm vs no correction for between-mode comparisons; stage-2/3 check whether the second
  mode existed earlier (offered); swap-fit classification to stage-4 modes (offered, after the swap is fitted).
* **Graded swap BUILT, not submitted:** `bash fit/slurm/stage4_swap.sh` (80 fits).
* **Still open (older):** O2/O3 parts not agreed; GLOSSARY subscript conversion; K-6 reserve trigger; study B (RL-616);
  paused link work; job-26123985 comparison (outputs not committed); RL-544; α (2.6).
* **Standing rules:** OpenAlex key only as an environment variable, never in files; author data stay on RDS; no long
  scripts or agents without permission; owner submits CSF runs; spell out matrix objects (owner's matrix algebra limited);
  facet labels as subscripts (U_article); RUN_LOG appended with `>>` only, byte count checked before and after.

## Latest output (2026-12-15, reply to the owner's five questions on step 6 + "you can add the extra reporting"; RL-648)

## 1. Where the persons' derived memberships come from

From neither article×article nor article×affiliation directly. A person's derived membership in approach 2 is the average of the weighted memberships of that person's articles in the approach-2 fit:

$$\tilde m_a = \frac{\sum_i x_{ai}\, m_i}{\sum_i x_{ai}}$$

- $m_i$, the article memberships, come from approach 2's fitted U_article, weighted by community mass. Approach 2 fitted U_article on all its relational matrices: child×article, article×article, article×affiliation and article×journal. All four therefore shape $m_i$, but only through the fit.
- $x_{ai}$, who wrote which article, comes from the observed author×article matrix: the same data matrix that approach 1 fits and approach 2 never sees. Approach 2 has no author facet, so this matrix serves only as the list of each person's articles, with its tie values as weights.
- The derivation step itself uses no other relational matrix.

## 2. "The idea correlation … is the more informative of the two measures here"

I withdraw "more informative": I did not measure it. What I can state is why the idea excess is small, and how the two measures differ.

**Why the idea excess is small.** The uniform null is the mean of $C_{ij}$ over all article pairs, and 56.1 % of all pairs are themselves idea pairs. Write
- $L$ for the mean co-membership of linked pairs,
- $M$ for the mean co-membership of unlinked pairs,
- $s$ = 0.561 for the linked share of all pairs.

Then

$$\text{uniform-null excess} = L - \big(sL + (1-s)M\big) = (1-s)(L - M)$$

So the excess is the linked-minus-unlinked difference shrunk by the factor 0.439.
- Approach 1, reported model: $L - M$ = 0.0288 / 0.439 = 0.066.
- Approach 2: $L - M$ = 0.0179 / 0.439 = 0.041.

Articles that share a child hyperedge have a co-membership 0.066 (approach 1) or 0.041 (approach 2) higher than articles that share none.

**What the two measures look at.**
- The idea excess splits pairs in two: sharing at least one child hyperedge, or none. A pair sharing one hyperedge counts the same as a pair sharing twenty.
- The idea correlation uses the graded similarity (W-extended cosine) of every pair. It asks whether more similar pairs have a higher co-membership.

Both order the approaches the same way: approach 1 is higher than approach 2 by 6–7.5 seed SD. Both also order the modes the same way: the second mode is lower than the main mode by 4–7 seed SD. So the conclusions do not depend on which of the two is used.

## 3. "Less alike in membership", compared to what

Compared with the same articles in approach 1's main-mode fits. Precisely: in the 5 second-mode fits, article pairs that share a child hyperedge have a co-membership that exceeds the degree-corrected null by 0.0162 on average. In the 95 main-mode fits the excess is 0.0221.
- The difference is −0.0059, which is 7.1 times the SD of this excess over the 95 main-mode seeds (0.0008).
- The same holds for the idea correlation: 0.139 in the second mode vs 0.162 in the main mode, a difference of −0.023, or 4.4 main-mode seed SD.

## 4. What "−4 SD" means

It is the size of a gap expressed in units of seed-to-seed spread. Worked example for articles:

- Cross-approach agreement of article memberships (chance-adjusted Track A, mean over 9,500 pairs of one approach-1 main-mode fit and one approach-2 fit): 0.607.
- Within-approach agreement (two fits of the same approach with different seeds): 0.681 in approach 1 (median), 0.697 in approach 2. Their average is 0.690.
- Gap: 0.607 − 0.690 = −0.083.
- Unit: how much the agreement between two approach-2 seeds varies from one seed pair to another, SD = 0.021.
- −0.083 / 0.021 = −4.0.

So the cross-approach agreement on articles falls short of the within-approach agreement by four times the typical pair-to-pair variation of that agreement.
- **Not a significance test.** The SD is the spread of one pair's value, not the standard error of the mean. Pairs share seeds, so they are not independent. It says how large the gap is relative to the seed noise.
- **Which SD.** Approach 2's SD is used because approach 1's per-facet SD over all its pairs (0.087 for articles) is inflated by the two modes. For comparison, the SD of the cross-approach agreement itself is 0.018, which gives about the same scale.
- **Organisations:** −0.138 / 0.022 = −6.3.

## 5. Which approach-1 seeds the person comparison used

Both, in separate rows of Table 2.
- The "all 100" row pairs every approach-1 seed with every approach-2 seed: 9,900 pairs.
- The "main mode" row uses only the 95 main-mode seeds: 9,405 pairs.
- The "second mode" row uses only the 5 second-mode seeds: 495 pairs.

In every row, pairs of two fits with the same seed number are skipped. This is inherited from the stage-3 code, and it removes 1 % of pairs. The "84 %" in the step-6 summary is the main-mode row.

## 6. Extra reporting added to the script (RL-648)

Both additions are cheap reporting extras with no fits. They are recorded as accepted on your words "you can add the extra reporting as you proposed".

- **Uniform model**, in `fit/stage4_analysis.py`, step 4, block `uniform_model`. For every relational matrix:
  - the uniform model's loss (every fitted cell = S / number of fitted cells);
  - (a) $1 - L_\text{deg}/L_\text{unif}$;
  - (b) $1 - L_\text{fit}/L_\text{unif}$, for every seed and the reported model;
  - (c) = (b) − (a).
- **SD for person agreement**, in step 6 and in each combination of modes. Each mean in Table 2 gets the SD over the pairs or seeds it averages, as its noise yardstick.
  - This needed an optional argument in `fit/stage3_analysis.py` (`author_readings(..., sd=False)`). Stage 3's output does not change.
- **Smoke test** (12 test fits, 45 s):
  - (a) equals the RL-645 values exactly.
  - $c_r$ recomputed as (c) / (1 − (a)) equals the script's $c_r$ to 6 decimals.
  - Every other output is identical to the previous version.
- **Spec.** Both additions are noted in `plans/ticket107_layer2/stage4_analysis_spec.md` (§5 item 1, §7 item 2).

The script is ready for the final rerun. The job script is unchanged:

```
sbatch /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/stage4_analysis.sh
```

It writes to `fit/results/stage4/` and overwrites the current outputs of job 26472982 there. I would move them to `fit/results/stage4/job26472982/` first, as was done for job 26467629. I have not moved them yet.

## Proposed concepts

- **Linked-minus-unlinked co-membership difference**, $L - M$ = uniform-null excess ÷ (1 − linked share of all article pairs).
  - Class: a measure on a fitted model's weighted article memberships, per pair set.
  - Model and research level: it measures whether linked articles share communities more than unlinked ones, without the dilution that comes from linked pairs also being part of the null.
  - Role: step 6 coherence, beside the two existing excesses.
  - Cost: it is computable from numbers already saved, so it adds no run time.
  - It matters most where the pair set is a large share of all pairs: idea pairs (56 %). For author pairs (0.05 %) it is practically equal to the uniform-null excess (factor 1.0005).

Recorded as RL-648 and pushed.

Do you approve the linked-minus-unlinked co-membership difference as an added step-6 measure? If yes, I will add it to the script before you submit the final rerun; if no, the script stays as it is now.
