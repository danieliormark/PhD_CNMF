# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–659)

* **Stage-4 analysis run twice** (owner-submitted): job 26467629, then rerun 26472982 with per-mode measurements (RL-637/638);
  results in `fullscale_pipeline/m1/fit/results/stage4/` (untracked; first run in `job26467629/`).
* **Presented so far:** steps 1–2 (RL-636), step 3 (RL-638), owner Q&A on losses/seeds/modes (literature: Calatayud et al.
  2019 PRE 100:052308; Kopelman et al. 2015 CLUMPAK; Roberts, Stewart & Tingley 2016), 97 vs 31 medoid comparison (RL-639),
  sharpness / top-50 and within-mode stability (RL-640), corrections + cross-approach numbers (RL-641), approach-2 single
  family breakdown (RL-642), step 4 (RL-643), degree-only explanation (RL-644), uniform-model loss + step 5 (RL-645), Table 1 re-explained (RL-646), step 6 (RL-647), owner Q&A on step 6 + script extras (RL-648), L − M decided + gap sizes + affiliation
  opinion (RL-649), within-approach-1 affiliation check (RL-650), rerun cancelled + variant's purpose (RL-651), mode-count veto / K-6 opinion (RL-652), rerun finished + mode origin checks (RL-653), draft landscape paragraph (RL-654), stopping criterion vs mode detection (RL-655), reporting plan (RL-656), claims and next steps (RL-657), descriptives + qualitative protocol draft (RL-658), titles added to the protocol (**RL-659, latest output below**). Step 7 postponed (O6).
  **Final rerun FINISHED** (03:01; reproduces job 26472982 exactly + new blocks; results in `fit/results/stage4/`,
  old copy in `job26472982/`). Mode origin checks done (RL-653). Draft report paragraph on approach 1's solution landscape written
  (RL-654). Owner returns to the draft later; use "approach", not "specification"; its Calatayud sentence must be corrected (RL-655 §4). **Waiting for the owner:** whether study B / full corpus set the number of fits by the rarest mode to detect, stopping score secondary (RL-655). **FOCUS NOW: reporting** (owner 2026-12-15; results section first; owner would prefer to report approach 1's selected fit of the main mode). Proposed, not decided: order claims → results (community structure first) → methods → appendix (RL-656); owner called the outline very good; the research is EXPLORATIVE (no prior research questions): claims = perceptions of LLMs per community (qualitative), post-hoc links with OpenAlex context, model-related. Order of work APPROVED (owner: "I approve the order you proposed"): qualitative analysis + descriptives, post-hoc, within / between, methods, appendix. Owner: parents and longer child hyperedges are the most valuable material. Descriptives done (`fit/descriptives_rl658.py`, `fit/results/descriptives/`, untracked). **Waiting for the owner:** approval of `plans/ticket107_layer2/qualitative_protocol.md` (RL-658; titles added RL-659 at the owner's suggestion); do not open the reported fit's communities before that. Writing rule (owner 2026-12-15): level-specific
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

## Latest output (2026-12-15, purpose of shuffling; titles as a source; RL-659)

## 1. Why shuffle the excerpts and hide the community?

It guards against two problems:

- **Expectation.** Suppose we read twenty excerpts in a row from one community, and most are about therapy. When the next one says "ChatGPT answered the participants' questions", we are likely to code it as *care*. Without that context, we might code it as *a source of information*. The community would then look more uniform than it is, and we would have created that uniformity ourselves.
- **Drift.** Codes change as we work: the first fifty excerpts are read differently from the last fifty. If we code one community after another, this change looks like a difference between communities. In a shuffled list, it affects all four alike.

This matters because we want to say that a trait is more frequent in one community than in the others. That comparison is only fair if all excerpts were coded in the same way.

**What it costs:** while coding, you lose the sense of each community as a whole. So the protocol has two phases:
1. **Coding:** shuffled, with communities hidden. This shows what is there and how often.
2. **Interpretation:** communities revealed, each read as a whole. This shows what it means.

**What it cannot do:** the words of an excerpt may still give its topic away. Hiding the community reduces expectation but does not remove it. If we only wanted a rich description of each community, without comparing frequencies, shuffling would not be needed.

## 2. Titles

I agree, and they turn out to be a particularly good source:
- **Complete:** I extracted titles for all 2,136 articles. Of the 1,406 that could be compared with OpenAlex, 1,404 match.
- **Not seen by the model:** titles were not part of its input. If the titles of a community's articles share a theme, that supports the community with text the model did not use. The support is not fully independent, since title and text come from the same authors.
- **Compact:** the median title has 14 words.

**One finding changes how we should use them: only 13 % of the titles name an LLM.** About 41 % name an LLM or a broader term such as AI, chatbot or generative (a rough word list). Titles and excerpts therefore answer different questions:

| Source | What the authors tell the reader | Question it answers |
|---|---|---|
| Title | what the article is about | In which topic do LLMs appear, and are they the main subject? |
| Parent and longer child hyperedges | what an LLM does, and with what it is associated | What is an LLM for these authors? |

*Table 1. What titles and hyperedges each contribute.*

The contrast is informative in itself. In an article titled *Mental Health Analysis in Social Media Posts: A Survey*, an LLM may be one method among others. In *Feasibility and user evaluation of HopeBot: An LLM-powered conversational chatbot for depression screening*, it is the main subject.

## 3. What I changed in the protocol

1. **Titles are coded as well:** those of the same 60 articles per community that supply the excerpts, so we can compare topic and LLM role within the same article.
2. **Three questions per title:**
   - What is the topic?
   - Is the LLM the main subject, a means to something else, or not named?
   - Does the title promise, warn, ask, compare, or stay neutral?
3. **Titles come after the excerpts, in their own shuffled list.** Seeing the title first would create the expectation that shuffling is meant to avoid.
4. **Once the communities are revealed, both are set side by side:** what the articles are about, and what an LLM is within them. We report these as two findings.

This adds 240 short titles to the 240 excerpts. The updated draft is in [qualitative_protocol.md](plans/ticket107_layer2/qualitative_protocol.md), recorded as RL-659 and pushed. I have still not opened any community of the reported fit.

Do you approve the protocol with the titles added, including its new measures (trait counts, comparison between communities, title coding, abstract check) and my separate coding after yours, so that I can prepare the two shuffled lists?
