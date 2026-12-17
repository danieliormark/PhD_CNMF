# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–672)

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
* **2026-12-17:** title coding by Sonnet 5.5 failed the check (RL-672, latest output below); agent outputs in the scratchpad `title_coding/`. **Waiting for the owner:** rules 1–6.

## Latest output (2026-12-17, title-coding check; RL-672)

1. **Done.** The seven empty fields now hold `-` (pushed).

2. The two Sonnet runs finished. Each made exactly one read of the input and one write of its answer, so they stayed blind and ran no code. The runs agree well with each other, but **not with you: kappa is well below 0.6**. Looking at the 19 titles you coded (T78 is still empty), the disagreements are mostly about **what the rules mean**, not careless coding.

**Table 1. Agreement on Place and Framing.** *Agreement*: share of titles with the same code. *Kappa*: Cohen's kappa, which corrects agreement for chance (1 = perfect, 0 = chance level). Framing is compared value by value (present or absent), so the order of codes in a cell does not matter. I normalised "mean" to "means" and "comparicent" to "comparison". Topic is not compared, as you asked.

| Measure | You vs run 1 (19 titles) | You vs run 2 (19 titles) | Run 1 vs run 2 (80 titles) |
|---|---|---|---|
| Place: agreement / kappa (titles where you gave one value) | 0.56 / 0.39 | 0.69 / 0.52 | 0.84 / 0.77 |
| Framing: identical set, `question` left out | 8 of 19 | 5 of 19 | 62 of 80 |
| Framing kappa: promise / capacity / neutral | 0.13 / 0.22 / 0.50 | −0.07 / 0.22 / 0.32 | 0.71 / 0.82 / 0.71 |

With 19 titles a single kappa is uncertain by about ±0.2, but the gap is far larger than that. By the rule we fixed, the agent's codes cannot be used as they are.

**Where you and the runs read the rules differently.** Each row is a rule I propose to write into the guidelines. The examples are your titles.

| # | Question | What you did | What the runs did | Proposed rule |
|---|---|---|---|---|
| 1 | What counts as an LLM for *Place*? | "GenAI", "generative AI" and "AI-powered chatbot" = `subject` (T04, T44, T50); BERT and deep-learning models = `means` (T59, T63, T80) | GenAI and chatbot = `AI`; deep learning = `none` | Generative AI and AI chatbots count as LLMs; BERT-type language models count; other deep-learning models do not. Please correct. |
| 2 | One *Place* value or several? | two values in 3 titles (e.g. T52 `none; means`) | always one | one value: the strongest role in the title |
| 3 | `question` | 6 titles, none phrased as a question | only titles that ask a question (4–5 of 80) | drop `question`, or keep it only for titles that ask a question |
| 4 | `comparison` | not for T16 ("Comparing evaluations from youth and health professionals") or T72 ("Rule-Based Versus LLM-Based Chatbots"); yes for T60 (AI vs humans) | all three | any explicit comparison named in the title |
| 5 | `capacity` | only when an LLM's capacity is introduced or tested | also for any model being developed (T63, T80) | only for the capacity of an LLM-type model (Place not `none`) |
| 6 | `promise` | e.g. not for T34 "proficient in solving…" | for words such as "enhancing" or "proficient" | a benefit for people or practice; a model's good performance is `capacity` |

**Proposed next step**
- You decide the six rules; corrections in your own words are welcome.
- I update the guidelines and run the two agents again.
- You code **15 new titles** for the check. The 19 you have already coded cannot serve as a fair check any more, because the rules are now tuned to them. I will draw the 15 at random from the titles you have not coded.
- If kappa is at least 0.6, the agent's codes are used, and the titles on which the two runs disagree go to you. Otherwise you code the rest yourself.

Recorded as RL-672. The agent codes stay on the cluster.

Do you accept rules 1–6 as proposed (with your corrections), so that I can rerun the two agents and draw the 15 check titles?
