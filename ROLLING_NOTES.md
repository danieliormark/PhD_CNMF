# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–675)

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
* **2026-12-17:** owner queried `risk` (RL-675, latest output below). **Waiting for the owner:** which titles; go-ahead for `code_list.md`.

## Latest output (2026-12-17, risk check + code list explained; RL-675)

## 1. `risk` in the title codes

I checked every title carrying `risk`. **The final codes give `risk` to 8 titles, and none of them is a depression-detection title.** Each of the 8 names a harm, bias or limitation of the LLM or AI itself:

**Table 1. The titles coded `risk` after the majority vote.** *Votes*: how many of the three runs gave `risk`.

| ID | Title (shortened) | What the risk is about | Votes |
|---|---|---|---|
| T24 | Simulating human well-being with LLMs: … validation and **misestimation** … | the LLM misestimates | 3 |
| T26 | LLMs without grounding recover non-sensorimotor **but not** sensorimotor features … | a limitation of the LLM | 3 |
| T37 | A scoping review on the mental health **harms** of LLM-based chatbots | harm by the chatbot | 3 |
| T40 | College students' … awareness of generative-AI **reliance** … attribution **bias** | over-reliance on AI | 3 |
| T44 | The paradox of creativity in generative AI: … human-like **bias**, **limited** … evaluation | bias and limits of the AI | 3 |
| T54 | A **critical** analysis of MBTI-based personality profiling with LLMs | doubts about the LLM use | 3 |
| T55 | Public Health **Risk** Management … in the Use of AI Tools for Mental Health Therapy | risks of the AI tools | 3 |
| T73 | Between Help and **Harm**: … Crisis Handling by LLMs | harm by the LLM | 3 |

The depression and suicide titles (T12, T21, T25, T31, T38, T42, T46, T70, T75, T76, T80, including "Suicide **Risk** Prediction") got no `risk` vote from any run. Only two titles got a single `risk` vote, which the majority removed: T02 (cognitive impacts of LLM interactions) and T10 (AI in traumatic stress treatment).

So I cannot find the case you describe. You may have seen it in a different title, or perhaps you disagree with one of the eight above. Please name the titles you mean. If the problem is systematic, I will sharpen the definition ("`risk` = a harm, bias or limitation **of the LLM or AI**, not a risk that is the topic of the study, such as suicide risk") and rerun the three agents. If it is a few titles, you can correct them in *Note* and I apply the corrections.

## 2. What "the list of codes per question" is

This is step 3 of the protocol: you group the codes into traits. To do that, you need to see, for each question, every code you wrote, side by side and with the cards it comes from. Right now they are spread over 160 cards in four files. The list puts them together. **I do not merge, rename or interpret your codes; I only sort them.**

How it is made:
1. **One section per question:** Name, Role, People (users / applied to), Comparison, Judgement. For titles: Place, Framing and Topic.
2. **Each code once, with its cards.** Where you wrote two codes separated by `;`, they become two entries. Identical wording is listed once, with all its card IDs.
3. **Codes in the wrong field go under their question.** This is the drift you noticed, for example "a tool" written in *Note* in later files. It is listed under *Role*, marked `[Note]`, so that it sits next to the same code from the early files. Notes that answer none of the questions stay in a separate *Notes* section.
4. **Sorted alphabetically**, so that similar wordings end up next to each other ("generating embeddings", "generating items"). No community is shown, so you are still blind.

**Example with your own codes:**

*Role*
- a labeling tool — E005
- a proposed tool — E001
- a research tool — E005
- creating scenarios — E002
- generating embeddings — E045
- generating items based on diagnostic descriptions — E158
- …

You then go through a section and decide which codes say the same thing about how LLMs are seen. For example, "a labeling tool", "a research tool" and "a proposed tool" might form a trait "LLM as a tool". You write each trait with its definition in `traits.md`. After that, you and I each mark every trait on every card, separately (step 7), and only then the communities are revealed.

The list would be one file, `qualitative_analysis/code_list.md`; your forms stay untouched. If this is what you expected, I will make it in my next step.

Which titles did you see coded `risk` wrongly?
