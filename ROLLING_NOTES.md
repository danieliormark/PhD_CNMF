# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–655)

* **Stage-4 analysis run twice** (owner-submitted): job 26467629, then rerun 26472982 with per-mode measurements (RL-637/638);
  results in `fullscale_pipeline/m1/fit/results/stage4/` (untracked; first run in `job26467629/`).
* **Presented so far:** steps 1–2 (RL-636), step 3 (RL-638), owner Q&A on losses/seeds/modes (literature: Calatayud et al.
  2019 PRE 100:052308; Kopelman et al. 2015 CLUMPAK; Roberts, Stewart & Tingley 2016), 97 vs 31 medoid comparison (RL-639),
  sharpness / top-50 and within-mode stability (RL-640), corrections + cross-approach numbers (RL-641), approach-2 single
  family breakdown (RL-642), step 4 (RL-643), degree-only explanation (RL-644), uniform-model loss + step 5 (RL-645), Table 1 re-explained (RL-646), step 6 (RL-647), owner Q&A on step 6 + script extras (RL-648), L − M decided + gap sizes + affiliation
  opinion (RL-649), within-approach-1 affiliation check (RL-650), rerun cancelled + variant's purpose (RL-651), mode-count veto / K-6 opinion (RL-652), rerun finished + mode origin checks (RL-653), draft landscape paragraph (RL-654), stopping criterion vs mode detection (**RL-655, latest output below**). Step 7 postponed (O6).
  **Final rerun FINISHED** (03:01; reproduces job 26472982 exactly + new blocks; results in `fit/results/stage4/`,
  old copy in `job26472982/`). Mode origin checks done (RL-653). Draft report paragraph on approach 1's solution landscape written
  (RL-654). Owner returns to the draft later; use "approach", not "specification"; its Calatayud sentence must be corrected (RL-655 §4). **Waiting for the owner:** whether study B / full corpus set the number of fits by the rarest mode to detect, stopping score secondary (RL-655). Writing rule (owner 2026-12-15): level-specific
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

## Latest output (2026-12-15, reply to the question on the Calatayud et al. 2019 stopping criterion; RL-655)

**100 fits were far more than the stopping criterion needed, but not more than finding the minor mode needed.** Applied to our fits, the criterion would already have said "stop" at about 16. At 50 fits we would probably have seen the minor mode at least once, but we would have had only about a 10 % chance of reporting it as a mode.

I read the full text of Calatayud et al. (2019) for this answer, which we had not done before. It shows two errors in our records, corrected below. The numbers come from the saved distances between our 100 fits; I ran no new fits.

## 1. How the criterion works

The criterion asks: **if I run one more fit, how likely is it to give a solution similar to one I already have?** If that is very likely, you stop.

**The authors' version:**
1. Run p fits. Set part of them aside at random: half if p < 200, otherwise 100.
2. Cluster the remaining fits, best quality first. A fit joins an existing cluster if its distance to that cluster's centre is below a chosen threshold; otherwise it starts a new cluster.
3. Compute the share of set-aside fits that fall within a cluster, and average it over many random splits:

$$\sigma = \frac{\text{set-aside fits that fall within an existing cluster}}{\text{all set-aside fits}}$$

4. Stop when σ is above a chosen value, "say, 0.9".

**Our version** sets aside one fit at a time, clusters the other 99, and repeats this for all 100 fits. If the score is below 0.9, 50 more fits are added.

**Example with 10 fits**, where solution A is reached 8 times and solution B twice:
- **Our version:** each B fit, when set aside, still finds the other B fit. Every fit falls within a cluster, so the score is 10/10 = 1.0.
- **Authors' version:** in 22 % of random halves both B fits are set aside together. They then find no B cluster, and σ = 3/5 = 0.6. Otherwise σ = 1. The average is 0.91.

So our version is more lenient: a solution seen only twice no longer lowers the score.

| Level | What the criterion is | What it does not tell us |
|---|---|---|
| Code and maths | share of set-aside fits with distance ≤ 0.5 to a cluster centre | anything at a stricter threshold |
| Model | estimated probability that a new random start reaches an already known group of local optima | whether the lowest possible loss was found; how many groups exist |
| Research | whether our description of the solution landscape is complete enough to stop fitting | whether the solution is stable: a landscape with ten well-covered modes also passes |
| Theory | no equivalent | whether the communities describe the field's structure completely. "Complete landscape" refers to the fits, not to the field. |

*Table 1. The stopping criterion by level. Second column: its meaning at that level. Third column: the conclusion it does not support there.*

**The key limitation is that the criterion is nearly blind to rare modes.** A score of 0.9 accepts up to a 10 % chance that the next fit is something new. A mode reached by 5 % of fits fits inside that tolerance, so the criterion can pass without the mode ever having been seen.

## 2. How many fits would have satisfied it?

I drew 4,000 random subsets of each size from approach 1's 100 fits and applied both versions.

| Fits | (a) Authors' score, mean | (b) Subsets where the authors' score is above 0.9 | (c) Minor mode seen at least once | (d) Seen at least twice | (e) Seen at least 5 times |
|---|---|---|---|---|---|
| 10 | 0.960 | 80 % | 0.40 (0.29) | 0.09 (0.04) | 0.00 (0.00) |
| 20 | 0.968 | 100 % | 0.64 (0.49) | 0.26 (0.14) | 0.00 (0.00) |
| 30 | 0.974 | 100 % | 0.79 (0.64) | 0.45 (0.26) | 0.02 (0.00) |
| 50 | 0.985 | 100 % | 0.92 (0.81) | 0.72 (0.50) | 0.10 (0.02) |
| 75 | 0.993 | 100 % | 0.98 (0.92) | 0.89 (0.71) | 0.32 (0.10) |
| 100 | 0.997 | passes | 0.99 (0.97) | 0.96 (0.85) | 0.56 (0.24) |
| 200 | – | – | 1.00 (1.00) | 1.00 (0.99) | 0.97 (0.79) |

*Table 2. Stopping score and chance of finding the minor mode, approach 1.*
- *(a), (b): from the subsets; for 100 fits, (a) is calculated exactly. No value at 200, because we have only 100 fits.*
- *(c)–(e): binomial probabilities for a new set of fits if the mode is reached by 5 % of fits (5 of our 100). In brackets: 3.3 %, which is 5 of 150 when the 50 stage-3 fits are added; those had 10 % of ties hidden.*
- *(e) matters because our rule calls a group a mode only from 5 fits; smaller groups are listed as outlier groups.*

- **Approach 1:** the authors' version passes in every subset of 16 fits or more. Our version passes in every subset of 10 or more.
- **Approach 2:** all fits lie within the threshold of each other, so the score is 1.0 at any size.
- **In practice, about 50.** Scores from 10–20 fits are too imprecise to act on. If the next-fit risk is to be below 10 % with 95 % confidence, at least 29 fits with no unseen solution are needed. The smallest number the authors tested was 50.
- **The threshold is not driving this.** Any threshold from 0.43 to 0.65 gives the same 95 + 5 split. Approach 1's score at 50 fits is still 0.95 at a threshold of 0.35; it drops to 0.61 at 0.30, where the fits break into about 36 clusters.

## 3. Would we have found the minor mode with fewer fits?

**If we had stopped at 50:**
- an 8 % chance of never seeing it;
- a 20 % chance of seeing it once, which looks like a single odd fit;
- a 62 % chance of seeing it 2–4 times, reported as an outlier group;
- a 10 % chance of seeing it at least 5 times, reported as a mode.

**This is close to what happened:** the 50 comparable stage-3 fits contained no minor-mode fit, and that set would have passed the criterion with a score of 1.0.

**So 100 was not overkill:**
- It was chosen for detection, not for the stopping criterion: seeing a 5 % mode at least twice with 95 % probability takes 93 fits.
- It was cheap, at about 3.5 CPU-hours per approach.
- Even 100 fits had only a 56 % chance of giving the 5 fits our rule requires. Reaching 95 % would take 181.

**The mode's frequency is itself uncertain:** 5 of 100 is compatible with 1.6–11.3 % (95 % interval). With 100 fits, we can exclude at 95 % confidence only an unseen solution reached by more than about 3 % of fits.

## 4. Corrections

1. **The draft paragraph** says the criterion "of Calatayud et al. (2019)" was met. We used our own adaptation, so the sentence is wrong as written. When you return to the paragraph, I suggest: *"We adapted the stopping criterion of Calatayud et al. (2019): each fit was set aside in turn, and in both approaches all 100 fits fell within a cluster formed by the other 99. This shows that frequent solutions were found; it does not exclude solutions reached by fewer than about 3 % of initialisations."*
2. **The stage-4 specification** says the 0.9 cut-off is our own and not from the literature. The paper does suggest it, as an example. The 50-fit top-up is ours.
3. **My earlier suggestion** to use the score as a landscape flag for study B was weak, because it would almost always pass. The number of fits should be set by the rarest mode we want to detect, with the score as a secondary check.

I will use "approach" instead of "specification" from now on, and keep the level table, revising it for each text. This is recorded as RL-655.

For study B and the full corpus, do you approve setting the number of fits by the rarest mode we want to detect (for example, 93 fits to see a 5 % mode at least twice with 95 % probability), with the stopping score only as a secondary check?
