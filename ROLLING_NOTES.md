# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–681)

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
* **2026-12-18:** owner marking done; agreement computed (RL-681, latest output below). **Waiting for the owner:** approve card changes C3/P1/J4/R3 + second round (20 fresh excerpts).

## Latest output (2026-12-18, trait agreement; RL-681)

Your form has no empty `[]` ticks: I counted a box only when something (`x` or `1`) was inside the brackets.

**How I read your multiple ticks:**
- **With a note:** two or more ticks mean "one of these, I'm unsure".
- **Without a note:** two or more ticks mean all of them apply.
- **A trait ticked together with `none`** also means unsure, even where there is no note (E137 Role: R5 + none). Tell me if E137 meant something else.

18 of your 160 question marks are unsure. Table 1 leaves them out, and Table 2 shows them separately. Counting every tick literally instead changes no kappa by more than 0.09, except C2 (0.92 → 0.86).

**Table 1. Agreement per trait, on the 40 excerpts and 20 titles.** Unsure marks are left out, which leaves Role 32, People 36, Comparison 35 and Judgement 39 excerpts, and all 20 titles.

| Trait | both ticked | you only (I missed) | me only (I added) | kappa [95% interval] | positive agreement |
|---|---|---|---|---|---|
| R1 part of the authors' model | 8 | 6 | 1 | 0.54 [0.23, 0.80] | 0.70 |
| R2 research work for a person | 4 | 2 | 3 | 0.52 [0.06, 0.86] | 0.62 |
| R3 abilities/behaviour studied | 6 | **10** | 2 | **0.25** [−0.04, 0.55] | 0.50 |
| R4 helps people directly | 5 | 1 | 4 | 0.57 [0.21, 0.87] | 0.67 |
| R5 social phenomenon | 4 | 1 | 1 | 0.76 [0.29, 1.00] | 0.80 |
| *Role pooled* | 27 | 20 | 11 | 0.51 [0.34, 0.66] | 0.64 |
| P1 researchers | 6 | 3 | **6** | 0.40 [0.06, 0.69] | 0.57 |
| P2 lay people | 6 | 2 | 4 | 0.56 [0.20, 0.85] | 0.67 |
| P3 professionals | 3 | 2 | 0 | 0.72 [0.00, 1.00] | 0.75 |
| *People pooled* | 15 | 7 | 10 | 0.54 [0.31, 0.76] | 0.64 |
| C1 humans | 4 | 0 | 3 | 0.68 [0.25, 1.00] | 0.73 |
| C2 other models/benchmarks | 8 | 1 | 0 | 0.92 [0.72, 1.00] | 0.94 |
| C3 established practice | **0** | 5 | 1 | **−0.05** [−0.13, 0.00] | 0.00 |
| *Comparison pooled* | 12 | 6 | 4 | 0.65 [0.44, 0.84] | 0.71 |
| J1 performs well | 4 | 3 | 4 | 0.42 [0.02, 0.75] | 0.53 |
| J2 promising | 3 | 0 | 2 | 0.72 [0.00, 1.00] | 0.75 |
| J3 errs/limited/harm | 6 | 1 | 3 | 0.69 [0.33, 0.92] | 0.75 |
| J4 needs human control | 2 | 2 | **5** | 0.27 [−0.11, 0.65] | 0.36 |
| J5 mixed or open | **0** | 5 | 2 | **−0.08** [−0.15, 0.00] | 0.00 |
| *Judgement pooled* | 15 | 11 | 16 | 0.45 [0.25, 0.64] | 0.53 |
| TT1 mental health care | 4 | 0 | 0 | 1.00 | 1.00 |
| TT2 detecting states/traits | 6 | 2 | 0 | 0.78 [0.47, 1.00] | 0.86 |
| TT3 cognition and language | 5 | 0 | 3 | 0.67 [0.34, 1.00] | 0.77 |
| TT4 everyday AI, learning, robots | 2 | 1 | 0 | 0.77 [0.00, 1.00] | 0.80 |
| *Titles pooled* | 17 | 3 | 3 | 0.80 [0.60, 0.97] | 0.85 |

*How to read Table 1:*
- **Columns 2–4** count excerpts: both of us ticked the trait, only you ticked it, or only I did. The remaining excerpts are those where neither of us ticked it.
- **Kappa** is agreement corrected for chance: 0 is what two people ticking at random with the same frequencies would reach, and 1 is perfect agreement.
- **The 95% interval** is the noise yardstick. It comes from redrawing the excerpts with replacement 2,000 times. The intervals are wide because there are only 32–40 excerpts, so any two kappas whose intervals overlap should not be ranked against each other.
- **Positive agreement** is 2 × both / (2 × both + you only + me only). It is the share of all ticks given by either of us that the other also gave, and it ignores the many "neither" cases.
- **Pooled** counts every excerpt × trait cell of a question together.

**Table 2. Your 18 unsure marks.** "Inside" means that my mark is one of the alternatives you ticked.

| Result | Items |
|---|---|
| Inside (15) | Role E137, E099, E056, E144, E149, E088, E108; People E086, E084, E082, E159; Comparison E086, E150, E046, E147 |
| Partly inside (1) | Role E136: you R1 or R3, me R3 + R4 |
| Outside (2) | Comparison E156: you C2 or none, me C3; Judgement E011: you J2 or none, me J4 |

**What separates us.** The titles agree well (pooled kappa 0.80), and so do C1, C2, J3 and R5. Five patterns account for most of the excerpt disagreements.

1. **C3 (no overlap).** You tick C3 when LLM use is compared with no LLM use, for example students with vs without AI (E046, E147, E015, E011, E149, E095). I read C3 only as named services or methods. Your notes show you were unsure about this case too.
2. **R3 (you tick it 10 times more).** You tick R3 whenever the LLM's performance in its role is tested, for example ChatGPT support raising decision confidence (E091), or recall improving with in-context examples (E129). I ticked R3 only when the LLM's own abilities are the topic.
3. **P1 (I tick it 6 times more).** I ticked researchers when they are only implied as the ones using the method (E142, E012, E088, E146). You tick P1 only when researchers appear in the text.
4. **J4 (I tick it 5 times more).** I ticked J4 when the method includes human setup or checks (E024, E042, E057, E084, E129). Under the card, J4 applies only when the text *judges* that people must control the LLM.
5. **J5 (no overlap).** Here I misapplied our own card. For example, E099's next sentence says "Future work is needed", which the card counts as J5, but I ticked J3. I'll re-check all my J5 marks; the wording itself can stay.

The boundary between R1 and R2/R3 is the most frequent topic of your notes (E099, E056, E088, E108, E149). There, though, my mark was one of your alternatives every time, so I don't propose to change those cards.

**Proposed card changes, each following your marks:**
- **C3:** "Practice without the LLM: established methods or services, *or the same people or task without the LLM* (a no-LLM condition, students without AI)."
- **P1:** "Only when researchers appear in the excerpt as actors (we, the authors, researchers, a cited team), not when implied."
- **J4:** "Only when the text states that human control is needed, or that the result depends on it. A method that merely includes prompting, fine-tuning or checks is not J4."
- **R3:** "Its abilities, behaviour or performance are tested or described, *also when it plays another role* (then tick both)." This is your reading. The cost is that R3 then partly overlaps with J1/J3, which already record whether performance was good or poor. The alternative is to keep R3 narrow, and then you would have to change how you read it.

**Next step:** I revise those four cards and re-mark all 160 excerpts. You then mark a fresh random 20 excerpts (none from your first 40), all four questions, in a new form. Earlier I proposed a rule (still yours to approve): a trait whose kappa stays below 0.6 after this one revision is not used to call a community "characteristic". Titles need no second round.

Do you approve the four card changes as worded above (C3, P1, J4, and R3 in your broad reading), followed by my re-marking of all 160 excerpts and a new form with 20 fresh excerpts for you?
