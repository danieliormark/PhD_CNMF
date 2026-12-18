# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–689)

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
* **2026-12-16:** owner is coding the excerpts on GitHub (do not touch the forms); study B stage 4 run and compared with A (RL-669/670). **Waiting for the owner:** random-thinning control (600 fits), yes or no.
* **2026-12-17:** owner finished coding the excerpts (RL-671). **Waiting for the owner:** title coding by Sonnet 5.5 (yes/no); random-thinning control for study B (yes/no).
* **2026-12-17:** title coding by Sonnet 5.5 failed the check (RL-672); agent outputs in the scratchpad `title_coding/`. 
* **2026-12-17:** owner: no further check titles (RL-673). 
* **2026-12-17:** titles coded by majority of 3 runs (RL-674). **Waiting for the owner:** sense check of the titles; then the code list per question.
* **2026-12-17:** owner queried `risk` (RL-675). 
* **2026-12-17:** code list made (RL-676). 
* **2026-12-17:** traits drafted by the assistant (RL-677). 
* **2026-12-17:** marking design proposed (RL-678). 
* **2026-12-17:** marking form made, assistant marks on RDS (RL-679/680).
* **2026-12-18:** owner marking done; agreement computed (RL-681).
* **2026-12-18:** P1 approved; split proposals R6/C4/J6/J7 (RL-682).
* **2026-12-18:** round-2 cards approved, form published, assistant re-marked 160 (RL-683/684).
* **2026-12-18:** round-2 agreement computed; P4/R7 + clarifications proposed (RL-685).
* **2026-12-18:** round-3 cards decided, assistant re-marked 160 (RL-686).
* **2026-12-18:** J6 split; round-3 form published (RL-687).
* **2026-12-18:** round-3 agreement; cards frozen (RL-688).
* **2026-12-18:** owner corrected round-3 oversights; recomputed (RL-689, latest output below). **Waiting for the owner:** drop R7 + 0.6 rule.

## Latest output (2026-12-18, corrected agreement; RL-689)

I corrected your round-3 marks only where you said the error was yours, and recomputed. Only People reaches the 0.6 threshold as a whole question. Role, Comparison and Judgement stay below it, though ten single traits reach it.

**What I corrected:**
- **Comparison:** E139 C2 → C1; C2 removed from E106, E039 and E066. E128 left as you marked it ("not sure").
- **Role:** R4 added in the 7 excerpts where I had it (E013, E019, E050, E124, E127, E145, E160). Nothing removed: you said my R4 ticks were right, not that your other ticks were wrong.
- **People, in two layers:**
  - Layer 1, evidence in the main sentence (your words: "likely my oversight"): E051 P2, E124 P2, E083 P2, E050 P3, E098 P4.
  - Layer 2, evidence only in the sentences before or after ("likely I disregarded before and after context"): E013 P2, E124 P3, E050 P1, E106 P4, E139 P2, E019 P2, E039 P1, E005 P4.

**Table 1. Round-3 pooled kappa before and after your corrections** (unsure marks set aside; 95% interval from redrawing the excerpts 2,000 times; the threshold is 0.6).

| Question | Before review | After corrections (layer 1) | After corrections (layers 1+2) | Same, without R7 |
|---|---|---|---|---|
| Role | 0.17 [−0.03, 0.39] | 0.37 [0.19, 0.57] | 0.37 [0.19, 0.57] | 0.45 [0.27, 0.66] |
| People | 0.54 [0.37, 0.70] | **0.73** [0.58, 0.86] | **1.00** | — |
| Comparison | 0.28 [−0.03, 0.58] | 0.49 [0.14, 0.83] | 0.49 [0.14, 0.83] | — |
| Judgement | 0.54 [0.33, 0.74] | 0.54 (no corrections) | 0.54 [0.33, 0.74] | — |

*How to read Table 1:*
- **"After corrections" is not an independent reliability figure.** You corrected your marks after seeing mine, which pushes agreement up; People reaches 1.00 because layer 2 accepts all my remaining People ticks.
- **What it does show:** whether the remaining gaps come from card ambiguity rather than slips.
- **The methods section should report both:** "before review" as reliability, and "after corrections" as the result of resolving acknowledged errors.

**Traits that reach 0.6 after corrections:** R4 1.00, R5 0.64, P1–P4 1.00, C3 0.77, J1 0.68, J3 0.87, J5 0.60. With 20 excerpts, though, most per-trait intervals span about 0 to 1, so a single trait passing or failing is a weak signal.

**Traits that stay below 0.6, and why:**
- **R7: 0.12.** You ticked it 8 times where I didn't, alongside other roles (E100, E102, E098, E124, E160, E020, E039, E128). Dropping it raises Role from 0.37 to 0.45.
- **R1, R3, R6 (0.28, 0.34, 0.24):**
  - Where I tick R6 (performance measured), you often tick R3 (abilities studied): E051, E050, E039.
  - You tick R1 where I chose R2 or R6: E128 (GPT-2 surprisal inside a mixed model), E098, E124, E083.
- **Comparison C1/C2/C4:** 5 cases are left, among them E128 (your "not sure"), E005 (you C1, me C2) and E050 (you C4, me C1).
- **Judgement:**
  - J2 at −0.14: I tick "promising" in E013, E050 and E127; you tick it in E124 and E139.
  - J4 at 0.34: I add "needs human oversight" in E013, E020 and E124.
  - J6a at 0.50: I add it in E019, E050 and E005.

All 30 remaining disagreements are listed in the agreement file on RDS, so you can flag any you think are my errors.

**On R7, I recommend dropping it.** We read it differently, and no further round can test a clarification, because the cards are frozen. What it records is mostly covered elsewhere: the model as a component (R1), or abilities studied (R3).

**Proposed rule for the analysis:** only traits at kappa ≥ 0.6 after corrections are used to call a community "characteristic":
- R4, R5, P1–P4, C3, J1, J3 and J5.

The other traits are reported only as descriptive counts, each with its kappa beside it.

The three `2` ticks (E128 R3 and R7, E124 J2) are still counted as ticks. Either way they change nothing (≤ 0.02).

Do you approve dropping R7, and using only the traits with kappa ≥ 0.6 after your corrections (R4, R5, P1–P4, C3, J1, J3, J5) to call a community characteristic, with the other traits reported as descriptive counts beside their kappas?
