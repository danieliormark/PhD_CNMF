# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–667)

* **Stage-4 analysis run twice** (owner-submitted): job 26467629, then rerun 26472982 with per-mode measurements (RL-637/638);
  results in `fullscale_pipeline/m1/fit/results/stage4/` (untracked; first run in `job26467629/`).
* **Presented so far:** steps 1–2 (RL-636), step 3 (RL-638), owner Q&A on losses/seeds/modes (literature: Calatayud et al.
  2019 PRE 100:052308; Kopelman et al. 2015 CLUMPAK; Roberts, Stewart & Tingley 2016), 97 vs 31 medoid comparison (RL-639),
  sharpness / top-50 and within-mode stability (RL-640), corrections + cross-approach numbers (RL-641), approach-2 single
  family breakdown (RL-642), step 4 (RL-643), degree-only explanation (RL-644), uniform-model loss + step 5 (RL-645), Table 1 re-explained (RL-646), step 6 (RL-647), owner Q&A on step 6 + script extras (RL-648), L − M decided + gap sizes + affiliation
  opinion (RL-649), within-approach-1 affiliation check (RL-650), rerun cancelled + variant's purpose (RL-651), mode-count veto / K-6 opinion (RL-652), rerun finished + mode origin checks (RL-653), draft landscape paragraph (RL-654), stopping criterion vs mode detection (RL-655), reporting plan (RL-656), claims and next steps (RL-657), descriptives + qualitative protocol draft (RL-658), titles added to the protocol (RL-659), grouping codes into traits (RL-660), protocol reduced to 160 excerpts + 80 titles (RL-661), material from the core of each community (RL-662), loading vs share + no repetition (RL-663), **protocol APPROVED, lists and trial forms ready in `qualitative_analysis/` (RL-664), key on RDS not to be opened before traits are frozen; interface agreed, examples added, forms committed; NEXT: owner codes E001–E010 as a trial, then review the share of "not stated" (RL-665); all material now in `qualitative_analysis/`, OWNER FILLS IN THE FORMS ON GITHUB: fetch before every commit, never force-push or regenerate forms (RL-666); owner coded E001–E010, trial reviewed, three guideline clarifications await owner (RL-667, latest output below)**. Step 7 postponed (O6).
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

## Latest output (2026-12-15, trial coding reviewed; RL-667)

**Trait cards come later, at step 5.** First you code all 160 excerpts, then the 80 titles. I then list all your codes per question, and you group them into traits in [traits.md](https://github.com/danieliormark/PhD_CNMF/blob/main/qualitative_analysis/traits.md). It is right that this file is still empty: traits made after 10 excerpts would steer how you code the rest.

## Result of the trial

**Table 1. Fields filled in E001–E010.** *Coded*: number of the 10 excerpts with an answer. *Not stated*: marked `-`.

| Question | Coded | Not stated | Empty |
|---|---|---|---|
| Name | 10 | 0 | 0 |
| Role | 10 | 0 | 0 |
| People | 8 | 2 | 0 |
| Judgement | 6 | 4 | 0 |
| Comparison | 4 | 5 | 1 (E010) |

**The questions work**, so I would keep all five. *Comparison* will probably give few traits, but that is a finding too: the LLM is often presented without an alternative.

## Three suggestions before the other 150

1. **Mark what comes from the surrounding sentences.** In E001 and E005, the comparison comes from the sentence after or before, not from the sentence itself. This was useful information, so I would allow it, marked `(before)` or `(after)`. Then we can count with and without it.
2. **Split *People* into two parts.** You already did this in E002, E005 and E009: who uses the LLM, and whom it is applied to. I suggest writing `users: scientists; applied to: therapists and clients`. You also changed "People" to "Users" in the guidelines of part 1. I would keep "People" as the field name, because "Users" alone would leave out the second group.
3. **Describe the role with a verb.** "Tool" appears in four of the ten roles (E001, E005, E008, E009) and does not separate them. "Generates labels" or "infers mood" does. Your note in E002, that the LLM produces a result but is not part of a tool, is a good distinction to keep using.

## Cards to look at again

These are questions, not corrections. The codes are yours to decide.

| Card | Question |
|---|---|
| E003 | XAI and IAI are not LLMs. Should *Name* be only "LLM"? And does "interpretable, explainable" refer to the LLM or to the robot systems? |
| E006 | The participant compares ChatGPT with Google and says "I liked the way it summarizes things for me"; the sentence also asks for caution. Should *Comparison* and *Judgement* stay `-`? |
| E010 | *Comparison* is empty. Do you mean `-`, or BERT-like against GPT-like models? |

Commenting on your codes makes me a little less independent as second coder. From now on I will check only whether fields are filled in, unless you ask me about a card.

Do you agree with the three suggestions, so that I can add them to the guidelines at the top of the four excerpt files before you continue?
