# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–682)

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
* **2026-12-18:** P1 approved; split proposals R6/C4/J6/J7 (RL-682, latest output below). **Waiting for the owner:** approve new traits + narrowed cards, then round 2.

## Latest output (2026-12-18, trait splits; RL-682)

**R3: what I meant by "when it plays another role".** In almost every excerpt the LLM already has a role:
- R1, a part of the authors' model;
- R2, doing research work in place of a person;
- R4, helping people.

Often the text also measures how well it does that job. You ticked R3 for this measurement as well; I did not. Three cases from your sample:
- **E129:** the LLM classifies depression states (R1). Its recall rises from 0.28 to 0.49 with better in-context examples. You ticked R1 + R3; I ticked R3 only.
- **E082:** ChatGPT is built into a virtual human to process speech (R1/R4), after participants complained about its accuracy. You ticked R3 + R4; I ticked R1 + R4.
- **E091:** open ChatGPT support for decisions (R4), and the hypothesis is about its effect on confidence. You ticked R3 + R4; I ticked R4.

The narrow reading of R3 applies only when the LLM's own abilities or behaviour are the topic, not a job it does. An example is **E084**: GPT-5 mini's accuracy in reading emotions from eyes, compared with human crowds. We both ticked R3 there.

So these are two different things, and following your wish for splits, I propose separating them (R3 and a new R6 below).

**Proposed cards for round 2.** New traits are marked *new*. Changed traits keep their code, so round-1 marks stay comparable. All new traits need your approval.

**Table 1. Proposed changes.**

| Code | Card | Examples from your sample |
|---|---|---|
| P1 researchers | Only when researchers appear in the excerpt as actors (we, the authors, researchers, a cited team), not when only implied. **Approved.** | E142, E012, E088 become none |
| P2 lay people (clarified) | Also: participants or raters whose expertise is not stated. | E084, E082, E144 (your notes) |
| R3 object of study (narrowed) | Its own abilities, behaviour or inner workings are the topic: what it can do, how it reasons, what biases it shows, what it attends to. | E084, E148, E103 |
| **R6** its performance in a task is evaluated (*new*) | How well it does a job it is given (classifying, scoring, assisting, helping) is measured or reported. Usually ticked together with R1, R2 or R4. | E129, E095, E088, E108, E082, E091 |
| C2 other models or benchmarks (clarified) | Only when another model, version or benchmark is named. A performance score alone (recall, F1) is R6, not C2. | E129 (your note) |
| C3 established practice (narrowed) | Named non-LLM methods, tools or services: rating scales, usual therapy, rule-based systems, projective tests, a search engine. | E011, E149, E015 |
| **C4** without the LLM (*new*) | The same people or task with vs without the LLM: a no-LLM condition, before vs after adoption, students with vs without AI. | E046, E147, E086, E091, E082 |
| J4 needs human oversight (narrowed) | The text argues that people must check, supervise, regulate or stay responsible for it. This is a verdict. | E042 ("caution is advised"), E057, E160 |
| **J6** people adapt it to the task (*new*) | People shape it to work: prompting, fine-tuning, added layers, in-context examples, retrieval. This describes practice and can be ticked without any verdict. | E024, E011, E111, E129 |
| J5 open (narrowed) | The text calls the verdict uncertain or not yet known, or says research is needed. | E099 ("Future work is needed"), E142 |
| **J7** mixed (*new*) | The text weighs benefits against limits ("opportunities and challenges", "outperforms most people but cannot match crowds"). Tick J1/J2 and J3 as well where they are stated. | E136, E084 |

**Why the J5 split:** in round 1 you ticked J5 for mixed verdicts (E136, E084), although the card said J1 + J3. That was a rule I had added; a separate trait fits how you read these excerpts.

**Why J6 sits under Judgement:** it separates the two kinds of human involvement you named, adapting the model vs arguing for control, inside the same question. Strictly it is a description, not a verdict. In the report I will treat it as a description.

**Other patterns I checked and found no need for a new trait:**
- **R1 vs R2/R3:** this was your most frequent doubt (E099, E056, E088, E108, E149). The new R6 settles most of these cases: for example, E088 and E108 (BERT classification scores) become R1 + R6.
- **E012 and E103 (inner workings analysed):** these fit the narrowed R3.

**Round 2:** I update the cards and re-mark all 160 excerpts with them. You mark 20 fresh random excerpts (none from your first 40) in a new form with all four questions. New traits that are rare among the 20 will be judged on the pooled kappa of their question. Titles stay as they are.

Do you approve the new traits R6, C4, J6 and J7, and the narrowed or clarified cards P2, R3, C2, C3, J4 and J5 as worded in Table 1, so that I can update the cards and start round 2?
