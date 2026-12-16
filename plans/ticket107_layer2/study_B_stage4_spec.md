# Study B, stage 4: what is run and how it is compared with study A (2026-12-16, RL-669; ticket 107)

Written before any study-B stage-4 result existed. Owner, 2026-12-16: "you can run study B". Of the options in RL-616 this starts
option (b), the recommended first step; the full repeat (a) and study B's own K curve (c) are not started and not decided.

**Question.** Study A's data contain 953 generic academic hyperedges (the genre list). Do the communities depend on them?

**Fits.** 200 fits = 2 approaches × seeds 1–100, K 4, all cells, the settings of study A's stage 4. Only two things differ: the build
(`psych_trial_v3_nogenre`, RL-293) and λ_child (same r* 0.3 × study B's own basis: 687.64 / 630.11, against 702.80 / 646.13). Social
relational matrices are identical in both studies. Analysis: `fit/stage4_analysis.py`, unchanged, with the same rules and vetoes.

**Table 1. Comparison of study B with study A** (measures decided for stage 4; nothing new). *Yardstick*: what the value is set against.

| Question | Measure | Yardstick |
|---|---|---|
| 1. How many solutions does study B have? | modes by the stage-4 rule (same solution iff d ≤ 0.5; at least 5 seeds) | study A: 95 + 5 seeds (approach 1), one family (approach 2) |
| 2. Is study B's reported solution the same as study A's? | whole-solution distance d between the two reported fits, and to study A's second mode | same solution iff d ≤ 0.5; within study A's main mode at most 0.428, between its modes at least 0.655 |
| 3. How far do entities move? | chance-adjusted Track A per facet; share of entities with another main community | the same between study A's main-mode seeds |
| 4. Does coherence change? | L − M for idea, author, journal and organisation pairs | seed SD within each study |

- Entities compared: all articles, authors and organisations, the 96,897 child hyperedges present in both studies, and the parent
  hyperedges with the same identity in both. Journals are left out of d, as in stage 4.
- Training losses are **not** compared between the studies: the data differ.
- Idea pairs are article pairs sharing a child hyperedge. They differ between the studies, so for question 4 both pair sets are
  applied to both studies.

**What the outcome would mean.** d ≤ 0.5: the main solution does not depend on the generic hyperedges, at K 4 and these settings.
d > 0.5: it does, and the report needs both studies side by side. In both cases the result holds for study A's settings only,
because study B has not chosen its own K (rule C3, RL-295).

**Not shown to the owner while the qualitative coding is under way:** any content (words, titles, journals) of study B's communities,
since they may resemble study A's.
