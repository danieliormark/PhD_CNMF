# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–649)

* **Stage-4 analysis run twice** (owner-submitted): job 26467629, then rerun 26472982 with per-mode measurements (RL-637/638);
  results in `fullscale_pipeline/m1/fit/results/stage4/` (untracked; first run in `job26467629/`).
* **Presented so far:** steps 1–2 (RL-636), step 3 (RL-638), owner Q&A on losses/seeds/modes (literature: Calatayud et al.
  2019 PRE 100:052308; Kopelman et al. 2015 CLUMPAK; Roberts, Stewart & Tingley 2016), 97 vs 31 medoid comparison (RL-639),
  sharpness / top-50 and within-mode stability (RL-640), corrections + cross-approach numbers (RL-641), approach-2 single
  family breakdown (RL-642), step 4 (RL-643), degree-only explanation (RL-644), uniform-model loss + step 5 (RL-645), Table 1 re-explained (RL-646), step 6 (RL-647), owner Q&A on step 6 + script extras (RL-648), L − M decided + gap sizes + affiliation
  opinion (**RL-649, latest output below**). Step 7 postponed (O6).
  **Final rerun SUBMITTED by the owner (2026-12-15)**, `fit/slurm/stage4_analysis.sh`; job-26472982 outputs copied to
  `fit/results/stage4/job26472982/`. When it finishes: check it reproduces job 26472982 plus the new blocks; compute L − M from
  its JSON; then add L − M to the script. **Waiting for the owner:** approve or not the within-approach-1 affiliation check.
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

## Latest output (2026-12-15, reply to the owner's questions on the affiliation component and gap size, approval of L − M, job submitted; RL-649)

## 4 first: your job, and the approved measure

- **Job 26472982's outputs are kept.** Your new job had not yet written anything: every file in `fit/results/stage4/` was still from 14 Dec. I copied the outputs (JSON, logs, pair matrices, figures) to `fit/results/stage4/job26472982/` and checked the JSON byte for byte. I copied rather than moved, so the job is not affected.
- **L − M is not in the job you submitted.** You approved it after I had written the script, and I did not edit the script while your job may still be waiting to start: a waiting job reads the script only when it starts.
- **No rerun is needed for it.** L − M is an exact rescaling of numbers the job saves:
  - $L - M$ = uniform-null excess ÷ (1 − s), with s the same for every seed;
  - its seed mean and SD rescale the same way.

  I will compute it from the new JSON when the job finishes, and add it to the script after that, so that later runs report it directly.
- **Recorded as decided** in GLOSSARY (beside the correlation of tie co-membership).

Values from job 26472982 (the rerun reads the same fits and only adds reporting, so it should reproduce them):

| Approach | Pair set | (a) s | (b) L | (c) M | (d) L − M, reported model | (e) L − M, seeds mean ± SD |
|---|---|---|---|---|---|---|
| 1 | idea | 0.561 | 0.293 | 0.227 | 0.066 | main mode 0.062 ± 0.003 |
| 2 | idea | 0.561 | 0.294 | 0.253 | 0.041 | 0.036 ± 0.004 |
| 1 | author | 0.0005 | 0.440 | 0.264 | 0.176 | main mode 0.192 ± 0.015 |
| 2 | co-author tie | 0.0005 | 0.687 | 0.276 | 0.412 | 0.395 ± 0.018 |
| 1 | journal | 0.024 | 0.319 | 0.263 | 0.057 | main mode 0.060 ± 0.006 |
| 2 | journal | 0.024 | 0.332 | 0.275 | 0.057 | 0.069 ± 0.007 |

*Table 1. Linked-minus-unlinked co-membership difference.*
- *(a): linked pairs ÷ all 2,280,180 article pairs.*
- *(b) and (c): mean co-membership $C_{ij} = \sum_k p_{ik}p_{jk}$ of linked and of unlinked article pairs, reported model.*
- *(d) = (b) − (c).*
- *(e): over the 95 main-mode seeds (approach 1) or the 100 seeds (approach 2).*

For idea pairs, articles that share a child hyperedge have a co-membership 0.066 above articles that share none in approach 1's reported model, which is 29 % above M. In approach 2 the difference is 0.041, or 16 % above M. The seed means differ by 0.026, which is 7–8 seed SD. Approach 1's second mode is 0.033 below its main mode (−10.5 main-mode seed SD).

## 1. An affiliation component in the persons' derived memberships

**The argument for it.** Approach 1's fitted author row is pulled by two relational matrices: author×article and author×affiliation. Under W1 both carry the same relation weight (1/6). The current derivation uses only the first. That is a likely reason why, even inside one approach-1 fit, a person's fitted membership agrees with the average of their own articles' memberships at only 0.820, not 1. Data exist for it: 772 of the 793 persons with ≥ 2 articles have at least one affiliation (median 1, 90th percentile 3).

**The arguments against using it as the main measure.**
1. **It answers a different question.** The current derivation asks whether approach 2's article communities place a person where approach 1 places them. With an affiliation part, it asks whether approach 2's whole model reproduces approach 1's author rows. That is closer to a test of the two models' equivalence.
2. **Approach 2's organisation memberships are averages of all the organisation's articles,** colleagues' included. They add the organisation's profile, not the person's.
3. **Organisations are the facet on which the approaches agree least** (cross-approach A_adj 0.457, Table 1 of step 6). Adding them imports that disagreement, so a lower agreement would be hard to attribute.
4. **The mixing weight between the two parts is a free choice.**
   - The a priori choice is the two relation weights (equal under W1) times the tie values. The tie values of author×article and author×affiliation are on different scales, which I would check first.
   - Choosing the weight that maximises agreement would inflate the result.

**My recommendation.** Keep the article-only derivation as the main measure; it was fixed in the spec before the results. Before building any affiliation variant, run one cheap check inside approach 1 alone: does adding approach 1's own organisation memberships to the own derivation raise the 0.820?
- If it does not, the missing part of the author row is not the affiliation part, and the variant is not worth adding.
- If it does, the variant can be reported beside the main measure as a sensitivity check, with the a priori weight.

The check would be a scratch script on the saved fits, a few minutes, with no fits. It is a new measure, so I am not running it without your approval.

## 2. How large the 4–6 SD differences are

There are four ways to see the size. All values are chance-adjusted Track A agreement (0 = chance, 1 = identical memberships).

| Facet | (a) Gap | (b) Cross ÷ within | (c) Cross-approach pairs: 5th / 50th / 95th percentile | (d) Within approach 2: 5th / 25th / 50th percentile | (e) Within approach 1: 25th / 50th percentile | (f) Second mode × approach 2 minus main mode × approach 2 |
|---|---|---|---|---|---|---|
| article | −0.083 (−4.0 SD) | 0.88 | 0.575 / 0.609 / 0.635 | 0.658 / 0.684 / 0.699 | 0.663 / 0.681 | −0.237 |
| organisation | −0.138 (−6.3 SD) | 0.77 | 0.427 / 0.457 / 0.486 | 0.591 / 0.616 / 0.631 | 0.541 / 0.559 | −0.194 |
| child hyperedge (for contrast) | −0.021 (−0.8 SD) | 0.97 | 0.709 / 0.763 / 0.791 | 0.725 / 0.764 / 0.782 | 0.751 / 0.776 | −0.280 |

*Table 2. Size of the cross-approach gap.*
- *(a): cross-approach mean (approach-1 main mode × approach 2, 9,500 pairs) minus the average of the two within-approach values, as in step 6 Table 1.*
- *(b): cross-approach mean ÷ that average.*
- *(c): percentiles over the 9,500 cross-approach pairs.*
- *(d): percentiles over the 4,950 pairs of approach-2 seeds.*
- *(e): percentiles over all approach-1 seed pairs. Its 5th percentile is not shown because it falls among between-mode pairs.*
- *(f): the second mode's cross-approach mean (500 pairs) minus the main mode's.*

1. **Absolute size: moderate.**
   - For articles, the cross-approach agreement keeps 88 % of the within-approach agreement and loses 0.083 on a 0–1 scale.
   - For organisations, it keeps 77 % and loses 0.138.
2. **Against seed noise: very large.** The two distributions barely overlap.
   - Articles: even the best 5 % of cross-approach pairs (≤ 0.635) agree less than the worst 5 % of approach-2 seed pairs (≥ 0.658), and less than at least three quarters of approach-1 seed pairs (25th percentile 0.663).
   - Organisations: the gap is wider (cross 95th percentile 0.486, approach-2 5th percentile 0.591).
   - So the difference is systematic: it comes from the approaches, not from the seeds.
   - For child hyperedges, by contrast, the cross-approach median (0.763) equals approach 2's within median (0.764). On hyperedges the two approaches are as interchangeable as two seeds.
3. **Against the mode difference: smaller.** Approach 2's agreement with approach 1's second mode is lower than with its main mode by 0.237 on articles and 0.194 on organisations.
   - The approach gap on articles is about a third of that; on organisations about 70 %.
   - The choice of approach therefore moves article memberships less than a switch to the other solution of approach 1 does.

In words: the two approaches place articles and organisations in recognisably the same communities, but not interchangeably. The difference is modest in size, entirely systematic, and concentrated on the facets whose relational matrices differ between the approaches.

Not yet available, and a possible later addition: the share of articles whose main community differs between the approaches. That measure exists within approach 1 (RL-639/640), but not for cross-approach pairs.

Recorded as RL-649 and pushed.

Shall I run the within-approach-1 check: the own derivation of the 793 persons' memberships with and without approach 1's own organisation memberships, a priori weights, scratch on saved fits, a few minutes?
