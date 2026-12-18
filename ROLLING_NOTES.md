# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–688)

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
* **2026-12-18:** round-3 agreement; cards frozen (RL-688, latest output below). **Waiting for the owner:** review form for round-3 disagreements yes/no.

## Latest output (2026-12-18, round-3 agreement; RL-688)

Round 3 is scored. Judgement and People agree about as well as before, but Role and Comparison dropped sharply. For Comparison the cards were unchanged since round 2, so the cause is how the cards were applied, not their wording.

**Scoring:** your ticks are all under the correct excerpts, so the form is not misaligned. `1` and `x` count as ticks.
- **Unsure marks:** five lines with a note or a trait ticked together with `none`. They are set aside as before.
- **Two small oddities change nothing:** three ticks are written as `2` (E128 R3 and R7, E124 J2), and E013 Role is blank. Counting the `2`s as non-ticks, or dropping E013 Role, moves no pooled kappa by more than 0.02.

**Table 1. Pooled kappa per question, all three rounds** (unsure marks set aside; 95% interval from redrawing the excerpts 2,000 times).

| Question | Round 1 (40) | Round 2 (20) | Round 3, final cards (20) |
|---|---|---|---|
| Role | 0.51 [0.34, 0.66] | 0.46 [0.30, 0.59] | **0.17** [−0.03, 0.39] |
| People | 0.54 [0.31, 0.76] | 0.67 [0.40, 0.86] | 0.54 [0.37, 0.70] |
| Comparison | 0.65 [0.44, 0.84] | 0.82 [0.59, 1.00] | **0.28** [−0.03, 0.58] |
| Judgement | 0.45 [0.25, 0.64] | 0.51 [0.32, 0.68] | 0.54 [0.33, 0.74] |

*How to read Table 1:*
- **Pooled** counts every excerpt × trait cell of a question together.
- **Kappa** is 0 at chance level and 1 when the two of us agree perfectly.
- **For Comparison, the round-2 and round-3 intervals do not overlap.** The C cards did not change between those rounds, so the drop is larger than noise.

**Where we differ in round 3** (the per-trait table is in the agreement file on RDS):
1. **Comparison:** you tick C2 (other models or benchmarks) in five excerpts where I tick C1 (humans) or nothing:
   - E139: the model is "superior in its predictions to almost all individual participants";
   - E128: cloze norms, which come from people, against GPT-2 surprisal;
   - E106 (Claudius running a shop), E039 (proposed evaluation criteria), E066: I see no named model or benchmark there.

   In round 2 we agreed on C2 (kappa 0.69).
2. **R4:** you ticked it in no round-3 excerpt; I ticked it in 7. These include E019 (GPT answers a patient through a social robot) and E145 (ChatGPT as a mental health advisory service, rated by youth and professionals); you marked both R2. In rounds 1–2 you ticked R4 regularly.
3. **R7:** you ticked it in 9 excerpts, I in 1. You tick R7 *alongside* other roles whenever the excerpt says what the model is or does: E100 pre-training BERT-wwm, E102 its tokenizer, E160 tasks LLMs "do not inherently perform well". I ticked R7 only when the description is the excerpt's whole point.
4. **People: all 13 differences are ticks I added.**
   - P2 for patients or participants (E019, E139, E083, E051);
   - P4 for a company or a cited team (E106 Anthropic, E098);
   - P1 for "let us look" (E039).
5. **R3 vs R6:** I tick R6 where you tick R3 (E050, E039).

**Your two notes:**
- **E051:** the excerpt itself shows that childLex is the non-LLM source. It compares "LLM word frequency" with "childLex word frequency" between "both corpora". That makes it C3, not C2.
- **E160:** P3 or P4 as an unsure pair is fine.

**What this means:** the cards are frozen, as we agreed. My marks will be used for all 160 excerpts, so it matters whether each round-3 gap comes from my reading or from a slip; the numbers alone can't say which.

**Proposed next step: a review form on GitHub.**
- **Layout:** the round-3 disagreements grouped by excerpt, about 50 lines across the 20 excerpts. Each line shows your mark, my mark, and my suggested final value with a one-line reason. You tick "accept" or write your own value.
- **Also included:** the four unsure lines that still need a decision, the `2`s, and the blank E013 Role.
- **Afterwards:** I re-apply any reading you correct to all 160 excerpts. The card wording stays frozen; only how I apply it changes.
- **Methods section:** it reports the round-3 kappas from before this review as the reliability figure.

Do you want me to prepare that review form for the round-3 disagreements (grouped by excerpt, with both marks, my suggested value and reason, and a box to accept or override)?
