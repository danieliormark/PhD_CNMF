# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–691)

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
* **2026-12-18:** owner corrected round-3 oversights; recomputed (RL-689).
* **2026-12-18:** R7 dropped, cards frozen, final marks hashed (RL-690).
* **2026-12-18:** key opened; trait profiles per community (RL-691, latest output below). **Waiting for the owner:** step-5 reading file + Name form.

## Latest output (2026-12-18, trait profiles; RL-691)

The key is open, and the four communities differ clearly.
- Of the 56 comparisons on reliable traits (14 traits × 4 communities), 10 meet all conditions for "characteristic". About 1.4 would be expected by chance.
- Each community has at least one characteristic trait.
- The largest contrasts are in Name, which you never marked, so it has no agreement figure and can't be called characteristic under the 0.6 rule.

**How to read Tables 1 and 2:**
- **Counts:** excerpts out of 40 per community, titles out of 20.
- **Difference:** the community's share minus the share in the other three communities together, in percentage points.
- **Interval:** a 95% Newcombe score interval for that difference. The protocol's planning numbers assumed a simpler interval that breaks down at 0 or 40 of 40.
- **Characteristic:** at least 5 articles, interval above 0, and trait kappa ≥ 0.6.
- **Scope:** all material comes from the strongest members of each community, so the results describe "the core of the community". The interval shows the size of a difference; it is not an inference to all articles.

**Table 1. Characteristic traits.**

| Community | Trait | Count | Difference [95% interval] |
|---|---|---|---|
| 0 | P1 the authors act ("we", "I") | 21/40 | +30 [+13, +46] |
| 0 | TT3 human cognition and language, or the LLM's own mind (titles) | 13/20 | +47 [+22, +65] |
| 1 | R4 helps people directly | 24/40 | +38 [+20, +53] |
| 1 | TT1 mental health care and support (titles) | 10/20 | +33 [+10, +55] |
| 1 | TT4 everyday AI, learning, robots (titles) | 6/20 | +20 [+2, +43] |
| 2 | R4 helps people directly | 24/40 | +38 [+20, +53] |
| 2 | R5 a social phenomenon | 12/40 | +27 [+14, +42] |
| 2 | P2 lay people | 26/40 | +41 [+23, +55] |
| 2 | J3 errs, is limited or does harm | 12/40 | +15 [+1, +31] |
| 3 | TT2 detecting states and traits (titles) | 18/20 | +77 [+54, +86] |

**Table 2. Large contrasts in traits below 0.6** (descriptive only under the rule).

| Community | Trait | Count | Difference [95% interval] |
|---|---|---|---|
| 0 | R6 its performance in a task is evaluated | 29/40 | +46 [+28, +59] |
| 0 | R2 does research work in place of a person | 21/40 | +40 [+23, +55] |
| 0 | C1 compared with humans | 15/40 | +24 [+9, +40] |
| 1 | N3 LLMs in general (no name) | 38/40 | +67 [+52, +75] |
| 1 | J2 promising | 11/40 | +24 [+12, +40] |
| 1 | J4 needs human oversight | 11/40 | +23 [+11, +39] |
| 2 | N1 a named generative product (ChatGPT etc.) | 37/40 | +73 [+59, +81] |
| 2 | C4 compared with no LLM | 7/40 | +16 [+6, +30] |
| 3 | N2 a named encoder (BERT etc.) | 34/40 | +82 [+67, +90] |
| 3 | R1 part of a pipeline or model | 22/40 | +38 [+21, +54] |
| 3 | C2 compared with other models | 19/40 | +33 [+17, +49] |
| 3 | titles: no LLM named (agents' Place) | 12/20 | +57 [+34, +75] |

**Notable absences:** community 3 has R4 in 0 of 40 excerpts, P2 in 2 and P3 in 0. Community 0 has R4 in 3 of 40.

**A first, unlabelled picture of each community's core** (step 5 is yours: description, quotations, then label):
- **0:** the authors use an LLM as a research instrument and measure it, often against humans, in work on cognition and language.
- **1:** "LLMs" in general as helpers in mental health care, described as promising but needing oversight.
- **2:** named products, mainly ChatGPT, met by lay people. Discussed as a social phenomenon, with errors and harms.
- **3:** BERT-type encoders built into detection models of mental states or traits, compared with other models. The titles usually don't name an LLM.

**Reporting notes:**
- **Final marks:** mine for all 160 excerpts. On the 20 round-3 excerpts, your corrected marks coincide with mine. Titles use my topic marks and the agents' Place and Framing.
- **Sets A and C separately** are in the full table on RDS. They point the same way.
- **A deviation from the protocol:** traits can't be counted "with and without" before/after context, because my marks don't record where the evidence came from.
- **Number of comparisons:** 56, with 10 characteristic against 1.4 expected by chance.

**Two things could come next:**
1. **Step-5 reading file per community** on GitHub. It would hold each community's excerpts and titles with their traits, community now shown, for you to write the descriptions and labels.
2. **A short Name check:** you mark only Name (N1–N3) for 20 excerpts, so Name can be tested against the 0.6 rule. It shows the largest contrasts of all and is almost mechanical to mark.

Shall I prepare the step-5 reading file per community and the 20-excerpt Name form?
