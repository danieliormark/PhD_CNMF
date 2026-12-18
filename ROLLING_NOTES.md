# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–685)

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
* **2026-12-18:** round-2 agreement computed; P4/R7 + clarifications proposed (RL-685, latest output below). **Waiting for the owner:** approve them + round 3.

## Latest output (2026-12-18, round-2 agreement; RL-685)

Agreement improved for People, Comparison and Judgement. Role stayed about the same. Your collective-entities idea fits a gap in the People cards.

**How I scored round 2:** as in round 1, with `1` counted as `x`.
- **Unsure:** two or more ticks with a note, or a trait ticked together with `none`. There are four such marks (Role E080, E036, E143; Judgement E080), and they are left out below.
- In three of the four, my mark is one of your alternatives. The exception is Judgement E080: you J2 or none, me J1.
- Agreement is computed only on the 20 fresh excerpts.

**Table 1. Pooled kappa per question, round 1 vs round 2** (unsure marks left out; 95% interval from redrawing the excerpts 2,000 times).

| Question | Round 1 (old cards, 32–39 excerpts) | Round 2 (new cards, 17–20 excerpts) |
|---|---|---|
| Role | 0.51 [0.34, 0.66] | 0.46 [0.30, 0.59] |
| People | 0.54 [0.31, 0.76] | 0.67 [0.40, 0.86] |
| Comparison | 0.65 [0.44, 0.84] | 0.82 [0.59, 1.00] |
| Judgement | 0.45 [0.25, 0.64] | 0.51 [0.32, 0.68] |

*How to read Table 1:*
- "Pooled" counts every excerpt × trait cell of a question together.
- Kappa is agreement corrected for chance: 0 means chance level, 1 means perfect agreement.
- The intervals of the two rounds overlap for every question, so none of the changes is clearly larger than noise.

**Table 2. Round 2 per trait** (columns as in round 1).

| Trait | both | you only | me only | kappa | | Trait | both | you only | me only | kappa |
|---|---|---|---|---|---|---|---|---|---|---|
| R1 | 4 | 1 | **5** | 0.31 | | C1 | 3 | 0 | 0 | 1.00 |
| R2 | 0 | 1 | 3 | −0.10 | | C2 | 7 | 1 | 2 | 0.69 |
| R3 | 2 | **5** | 0 | 0.32 | | C3 | 0 | 0 | 1 | 0.00 |
| R4 | 2 | 0 | 3 | 0.48 | | C4 | 1 | 0 | 0 | 1.00 |
| R5 | 0 | 0 | 0 | n/a | | J1 | 6 | 0 | 2 | 0.78 |
| R6 (new) | 6 | 2 | 0 | **0.76** | | J2 | 1 | 0 | 0 | 1.00 |
| P1 | 7 | 0 | 3 | 0.70 | | J3 | 1 | 1 | **4** | 0.16 |
| P2 | 3 | 0 | **4** | 0.49 | | J4 | 0 | 2 | 0 | 0.00 |
| P3 | 0 | 0 | 0 | n/a | | J5 | 1 | 1 | 1 | 0.44 |
| | | | | | | J6 (new) | 3 | **5** | 0 | 0.41 |
| | | | | | | J7 (new) | 1 | 2 | 0 | 0.46 |

With 20 excerpts, most traits have 0–3 ticks, so a per-trait kappa can swing by 0.5 when a single excerpt changes. The intervals are in the agreement file on RDS. The patterns below say more than the numbers.

**What separates us now.**
1. **R1: I tick it more (5 times).** When an excerpt only *reports results* of a model, you tick R6 alone (E070, E101, E131, E045). I also ticked R1, because the model is the authors'.
2. **R3 with R6: you tick R3 more (5 times).** You tick R3 and R6 together when the LLM's own abilities are measured (E028 jokes, E032 creativity, E045, E157). I treated the two as either/or.
3. **People: all 7 disagreements are my extra ticks.**
   - I ticked P2 for humans used as a contrast or as participants (E028, E032, E036, E064).
   - I ticked P1 for "we see", "our dataset" (E070, E045), and for a cited team (E101).
   - You tick neither. Your note on E080 points to the missing category: actors that are groups rather than persons.
4. **J6: you tick it more (5 times).** You include building the model into a system: a GPT-4 API backend (E125), combined backbones (E133), aligning a context window (E123), the SOTA comparison set-up (E131). I ticked J6 only for prompting, fine-tuning, added layers or retrieval.
5. **J3: I tick it more (4 times).** When you tick J7 (mixed), you don't add J3 (E045, E070). You also don't count a null result as a limitation (E157, non-significant anxiety effect).
6. **J4: I missed it in E096.** The next sentence says its use "should not be misconstrued as equivalent to professional mental health advice". That is an argued limit on use, so J4 applies.

**Proposed changes** (new traits need your approval):
- **P4 collective or institutional actors (new):** groups rather than persons, such as:
  - the research field or other scientists in general ("a growing body of work", "studies have shown", cited teams);
  - governments, regulators, journals, companies and professional bodies.

  P1 then becomes *the article's own authors only* (we, our, I), and only when they act on the LLM (build, prompt, choose or evaluate it), not in a passing "our dataset".
- **P2 (clarified):** only people who use or meet the LLM, or whose data it works on. Generic "humans" used as a contrast are not P2.
- **R7 described as a technology (new; your note on E064):** what the model is or can do is described, without being studied: its architecture, input types, training or features. Examples: E064 (ChatGPT text-to-text vs MidJourney text-to-image), E119 and E031 (how BERT works). R3 then stays for abilities that are *studied*.
- **R1 (clarified):** tick R1 when the excerpt describes the model being built, trained or used as a component. When it only reports results, tick R6 alone.
- **R3 and R6 (clarified):** both may be ticked: R3 when its own abilities are the topic, R6 when performance is measured.
- **J6 (widened to your reading):** also covers building it into a system (API back end, combined backbones, architecture design).
- **J7 (aligned to your marks):** when the verdict is mixed, tick J7 alone. Tick J1/J3 as well only if a specific success or failure is stated separately. A non-significant result is not J3.

**Next step:** I update the cards and re-mark all 160 excerpts. Then a short round 3 with 20 more fresh excerpts serves as the final check, after which the cards are frozen whatever the result. I'll propose how to treat traits that still agree poorly once round 3 is in, when there are 40 excerpts on near-identical cards.

Do you approve the new traits P4 and R7, the clarifications to P1, P2, R1, R3/R6, J6 and J7 as worded above, and a final round 3 of 20 fresh excerpts after which the cards are frozen?
