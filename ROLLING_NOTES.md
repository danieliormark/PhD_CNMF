# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–654)

* **Stage-4 analysis run twice** (owner-submitted): job 26467629, then rerun 26472982 with per-mode measurements (RL-637/638);
  results in `fullscale_pipeline/m1/fit/results/stage4/` (untracked; first run in `job26467629/`).
* **Presented so far:** steps 1–2 (RL-636), step 3 (RL-638), owner Q&A on losses/seeds/modes (literature: Calatayud et al.
  2019 PRE 100:052308; Kopelman et al. 2015 CLUMPAK; Roberts, Stewart & Tingley 2016), 97 vs 31 medoid comparison (RL-639),
  sharpness / top-50 and within-mode stability (RL-640), corrections + cross-approach numbers (RL-641), approach-2 single
  family breakdown (RL-642), step 4 (RL-643), degree-only explanation (RL-644), uniform-model loss + step 5 (RL-645), Table 1 re-explained (RL-646), step 6 (RL-647), owner Q&A on step 6 + script extras (RL-648), L − M decided + gap sizes + affiliation
  opinion (RL-649), within-approach-1 affiliation check (RL-650), rerun cancelled + variant's purpose (RL-651), mode-count veto / K-6 opinion (RL-652), rerun finished + mode origin checks (RL-653), draft landscape paragraph (**RL-654, latest output below**). Step 7 postponed (O6).
  **Final rerun FINISHED** (03:01; reproduces job 26472982 exactly + new blocks; results in `fit/results/stage4/`,
  old copy in `job26472982/`). Mode origin checks done (RL-653). Draft report paragraph on approach 1's solution landscape written
  (RL-654). **Waiting for the owner:** approval of / changes to that draft. Writing rule (owner 2026-12-15): level-specific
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

## Latest output (2026-12-15, reply to "you can try drafting the paragraph … exercise in academic writing"; RL-654)

Written for: readers of the thesis's results chapter. They know the model's general form and that it is fitted from random starting values. They don't know our run labels, seed numbers or internal shorthand.

## Draft paragraph (approach 1's solution landscape)

> Because the factorisation is non-convex, fits started from different random initial values can converge to different local minima of the training loss. A single reported fit is therefore informative only if most initialisations lead to the same solution. We fitted each specification from 100 random initialisations and grouped the fits by the similarity of their membership matrices. Two fits were treated as the same solution when, after their communities had been matched, the normalised purity of every matched pair of communities was at least 0.5 on every facet except journals. A group of at least five such fits was called a mode. In the specification without an author facet, all 100 fits formed one mode. In the specification with an author facet, 95 fits formed a dominant mode and 5 formed a minor mode, and the two modes remained distinct when any single facet was left out of the comparison. The stopping criterion of Calatayud et al. (2019), fixed before fitting, was met in both specifications, so no further initialisations were added. That a minority of initialisations converges to an alternative local optimum is a familiar property of mixed-membership models, and the methodological literature recommends reporting such minor solutions rather than discarding them (Kopelman et al., 2015; Roberts, Stewart & Tingley, 2016). We describe the minor mode accordingly, expressing each difference between the modes in standard deviations across the 95 fits of the dominant mode, that is, in units of the variation that the initialisation alone produces.
>
> The minor mode's fits ended with a slightly higher training loss, by 0.04 % of its value (0.74 standard deviations). The difference is large relative to its standard error (3.1 standard errors) but too small to interpret. The minor mode differs more clearly in how it groups semantic content. For pairs of articles that share at least one child hyperedge, the mean similarity of the two articles' community memberships exceeds that of article pairs sharing none by 0.030 in the minor mode, against 0.062 in the dominant mode, a difference of 10.5 standard deviations. The corresponding differences for article pairs that share an author, a journal or an organisation of their authors change by at most 1.1 standard deviations. It is also the dominant mode, not the minor one, that corresponds to the single solution of the specification without an author facet (chance-adjusted membership agreement 0.64 against 0.40).
>
> Two further checks concern where the minor mode comes from. First, none of the 50 four-community validation fits, estimated at the same settings with 10 % of the ties held out, fell into it. If a mode is reached by 5 % of initialisations, such an absence arises by chance with probability 0.08, so this check is inconclusive. Second, the communities of 50 six-community validation fits sit more cleanly inside the dominant mode's four communities than inside the minor mode's. For articles, a community of a six-community fit has on average (weighted by community size) 61 % of its membership mass within a single community of the dominant mode, against 53 % for the minor mode. That is a paired difference of 6.5 standard deviations across the six-community fits. The two modes also combine the six communities into four in different ways. Asked which pairs of the six communities are combined, two fits of the same mode agree on 95 % of the pairs. Two fits of different modes agree on 70 %, little more than the 63 % expected if each of the six communities were assigned to one of the four independently at random. The minor mode is therefore not an alternative coarsening of a finer structure that both modes share: it partly cuts across that structure. We base the substantive interpretation on the dominant mode. Our checks do not rule out that the minor mode captures a real but weaker grouping of the semantic content. They show only that the data support it less well than the dominant mode.

About 690 words in three paragraphs (one paragraph would be too dense for this content). Every number comes from the final stage-4 run and from the two origin checks of RL-653.

## How each term is placed by level

| Idea | Code and maths | Model | Research (used in the draft) | Theory | Tension when translated |
|---|---|---|---|---|---|
| starting point | seed 1–100 | random initial values of the factor and core matrices | initialisation | – | none |
| mode | founding-seed cluster of ≥ 5 seeds, $d \le 0.5$ | local optimum reached by a group of fits with near-identical parameters | dominant / minor mode; a minor solution | an alternative description of the field's interaction spaces | **Strong.** A local optimum is a property of the estimation. Calling it a second organisation of the field would carry a model-level object to theory level unchecked. The last two sentences of the draft hold this line. |
| "main mode" | mode of seed 83 | – | "dominant mode" | – | "main" was our shorthand; "dominant" says the 95 % share |
| loss gap | +0.71 on a total training loss of about 1,674 | worse fit | "slightly higher training loss" | not translated | **Significance vs effect size.** 3.1 SE says the gap is consistent across fits, not that it matters. Initialisations are not a sample from a population of interest, so the SE measures the precision of a mean over fits, not inference about the field. Hence "too small to interpret". |
| idea coherence | $L - M$ on article pairs sharing child hyperedges | co-membership difference | "how the mode groups semantic content" | ideas as shared associations | **In-sample.** The model is fitted to the article×child ties themselves, so this measures how well a mode reproduces them, not independent validation. The draft says "support", not "validity". |
| nesting | `nest()`: largest share of a K-6 column's mass in one K-4 column | finer communities inside coarser ones | "sit more cleanly inside" | hierarchical organisation of interaction spaces | **Moderate.** The six-community fits had 10 % of ties hidden and have small modes of their own. So the draft concludes only "partly cuts across", not that a hierarchy exists. |
| merger agreement | share of the 15 community pairs on which two maps agree | – | "agree on which pairs are combined" | – | New measure (run with your approval in RL-653). The draft defines it in words. |
| specification | approach 1 / approach 2 | with / without author facet | "the specification with an author facet" | – | "approach" is our label. A reader of one paragraph needs the defining difference. |

## Choices you may want to change

- **"specification" instead of "approach 1/2".** If the chapter defines "approach 1/2" earlier, the labels could be kept instead.
- **Normalised purity is named, not defined.** This assumes the methods section defines it.
- **Holm correction:** the draft makes no claim that depends on it. The only between-mode result it relies on, 10.5 SD, would survive any correction.
- **Left out on purpose:**
  - the step-4 differences in captured and realised shares (the minor mode reproduces author×article slightly better, +3.6 SD);
  - seed numbers;
  - the person-membership comparison.

  Because of the author×article result, the draft does not say that the minor mode is less supported "on every criterion"; it says so only for the semantic ties and the training loss.

Recorded as RL-654 and pushed (draft only; nothing decided).

Do you approve this paragraph as the report text, or would you like changes first (for example keeping the labels "approach 1/2")?
