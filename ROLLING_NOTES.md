# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–671)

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
* **2026-12-17:** owner finished coding the excerpts (RL-671, latest output below). **Waiting for the owner:** title coding by Sonnet 5.5 (yes/no); random-thinning control for study B (yes/no).

## Latest output (2026-12-17, excerpt coding finished; RL-671)

## 1. Your 160 coded excerpts

**Seven fields are still empty.** Please fill them in, or write `-` if the sentence does not say:
- People: E017, E051, E092, E124
- Comparison: E092, E106, E125

Everything else is filled in.

**The drift you noticed is visible in the forms.** Partly it follows the rule we added after E010: describe the role with a verb, not a noun.
- "tool" appears in *Role* in 5, 3, 1 and 0 cards of files 1 to 4, and in *Note* in 1, 1, 6 and 2.
- *Judgement* is `-` in 8 of 40 cards in file 1, and in 20 of 40 in file 4.

**Why I think no re-coding is needed:**
- **The drift cannot favour one community.** The cards were shuffled, so the order you coded them in is unrelated to their community. Drift adds noise but no bias between communities. Guarding against this was the purpose of the shuffling.
- **Traits are marked later on the whole card.** In step 7, you and I each read every card again and mark every trait, whatever field the text sits in.

**What I would do in the next step**, when I list the codes per question: I read all fields of each card and put each statement under the question it answers. Your wording stays unchanged, and I mark the field it came from. For example, "LLM described as a tool" becomes one entry, with every card that says it, in *Role* or in *Note*. If you would rather correct the forms first, I can instead give you a list of suggested moves to accept or reject. That costs more of your time.

## 2. Title coding by a Sonnet 5.5 agent

I agree it is mostly mechanical. *Place* is almost fully determined by the wording, *Framing* mostly, and *Topic* takes a few words. Using a second coder that is itself an LLM is a change to the protocol, though, so I propose four safeguards:

1. **A check against you.** You code 20 titles without seeing the agent's codes: T01 (already done), T03, T04, T13, T16, T19, T34, T35, T44, T50, T52, T59, T60, T63, T68, T72, T73, T77, T78, T80. I drew them at random. For *Place* and *Framing* I compute Cohen's kappa, which is already approved; *Topic* is compared by reading.
   - We fix the threshold now: I propose kappa of at least 0.6.
   - Below it, you code the remaining titles yourself, or review the agent's codes.
   - With only 20 titles, kappa is uncertain by about ±0.15 to 0.2. So I will also show where the disagreements lie.
2. **Two independent runs.** Titles on which the two runs disagree go to you.
3. **The agent is blind and runs no code.** It sees only the titles and the guidelines, with no community key, no other files and no web. It can only read and write files, which I enforce through a reader-agent definition if this session can use one. Otherwise I use a strict prompt. Either way, I check its tool calls in the transcript before using its codes.
4. **Reported in the methods.** The titles were coded by Claude Sonnet 5.5 (`claude-sonnet-5-5`), checked against the author on 20 titles. The prompt is kept in the repository. The check matters for a second reason: a model coding how texts frame LLMs may itself lean, for example by reading "promise" more often than you would. The 20 titles measure exactly that.

Your `coding_titles.md` stays untouched. The agent's codes stay on the cluster, off GitHub, until you have coded your 20 titles. The two runs cost little: 80 short titles each.

Shall I start the two Sonnet 5.5 coding runs on the 80 titles now, with kappa of at least 0.6 on your 20 titles as the check?
