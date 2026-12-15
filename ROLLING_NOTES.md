# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–664)

* **Stage-4 analysis run twice** (owner-submitted): job 26467629, then rerun 26472982 with per-mode measurements (RL-637/638);
  results in `fullscale_pipeline/m1/fit/results/stage4/` (untracked; first run in `job26467629/`).
* **Presented so far:** steps 1–2 (RL-636), step 3 (RL-638), owner Q&A on losses/seeds/modes (literature: Calatayud et al.
  2019 PRE 100:052308; Kopelman et al. 2015 CLUMPAK; Roberts, Stewart & Tingley 2016), 97 vs 31 medoid comparison (RL-639),
  sharpness / top-50 and within-mode stability (RL-640), corrections + cross-approach numbers (RL-641), approach-2 single
  family breakdown (RL-642), step 4 (RL-643), degree-only explanation (RL-644), uniform-model loss + step 5 (RL-645), Table 1 re-explained (RL-646), step 6 (RL-647), owner Q&A on step 6 + script extras (RL-648), L − M decided + gap sizes + affiliation
  opinion (RL-649), within-approach-1 affiliation check (RL-650), rerun cancelled + variant's purpose (RL-651), mode-count veto / K-6 opinion (RL-652), rerun finished + mode origin checks (RL-653), draft landscape paragraph (RL-654), stopping criterion vs mode detection (RL-655), reporting plan (RL-656), claims and next steps (RL-657), descriptives + qualitative protocol draft (RL-658), titles added to the protocol (RL-659), grouping codes into traits (RL-660), protocol reduced to 160 excerpts + 80 titles (RL-661), material from the core of each community (RL-662), loading vs share + no repetition (RL-663), **protocol APPROVED, lists and trial forms ready in `plans/ticket107_layer2/qualitative/` (uncommitted: article sentences), key on RDS not to be opened before traits are frozen; interface awaiting owner (RL-664, latest output below)**. Step 7 postponed (O6).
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

## Latest output (2026-12-15, shuffled lists and interface; RL-664)

Both lists are ready: **160 excerpts and 80 titles**, in random order, with the community hidden. I also built trial forms so that we can discuss the interface on real material.

## 1. The lists

- All sets are full: 30 parents, 10 longer child hyperedges and 20 titles per community. Every item has the same main community in at least 81 % of the other 94 fits.
- The excerpts come from 159 articles. One article gives an excerpt to two communities.
- 37 of the 80 titles belong to an article that also gives an excerpt, so **please code the titles last**.
- The median excerpt is about 100 words including the sentences before and after it; all 160 together are about 17,000 words.
- For some excerpts there is no sentence before (14) or after (21).
- The key linking items to communities is in a separate file on the university storage (RDS). I have not displayed it, and neither of us should open it before the traits are final.

## 2. Interface

I recommend your idea of tables in git for the **titles** and the **traits**, but not for the excerpts. An excerpt of 100 words plus five answers would become one very long line in a Markdown table, which is hard to edit. I used a card for each excerpt instead, with the guidelines at the top of the file:

> **E004** · **Hyperedge:** frequency chatgpt use
> *Before:* …
> **Sentence:** In addition, the study examines how the frequency of ChatGPT use shapes the relationship between cognitive resources and learning outcomes.
> *After:* …
> - Name:
> - Role:
> - People:
> - Comparison:
> - Judgement:
> - Note:

**Table 1. Options for coding the excerpts.**

| Option | Advantages | Disadvantages |
|---|---|---|
| **Cards in Markdown (recommended)** | easy to read and fill in here in VS Code; git keeps every version; I can count from it directly | no sorting or filtering while you code |
| Markdown table | everything in one place | very long rows, easy to break |
| Spreadsheet (Excel) | sorting, filtering, drop-down lists | a separate copy outside git; has to be moved to and from the cluster |
| Web page with a form | most comfortable: one excerpt at a time, buttons | has to be built and tested; answers must be saved and exported safely |
| Qualitative software (e.g. NVivo) | made for coding and grouping | its own file format; import and export needed |

The missing sorting matters only when you group codes into traits. For that step I would make a list of all your codes for each question, side by side with their excerpt numbers.

**The workflow would be:**
1. You fill in the cards (four files of 40), then the titles table.
2. I make the list of codes per question.
3. You group them and fill in the traits table.
4. I make an empty marking form, and each of us marks the traits for every excerpt separately.
5. The traits are frozen, and only then the key is opened.

## 3. Two suggestions before you start

- **What exactly to code.** The protocol did not say whether this is the hyperedge or the whole sentence. I wrote in the guidelines: *what the sentence says about the LLM that appears in the hyperedge*; the sentences before and after serve only for understanding.
- **Try 10 excerpts first (E001–E010).** Some sentences say little about what an LLM is, for example technical ones. If many fields stay "not stated", we should adjust the questions before you code the other 150.

## 4. Files

- [coding_excerpts_1.md](plans/ticket107_layer2/qualitative/coding_excerpts_1.md), and [2](plans/ticket107_layer2/qualitative/coding_excerpts_2.md), [3](plans/ticket107_layer2/qualitative/coding_excerpts_3.md), [4](plans/ticket107_layer2/qualitative/coding_excerpts_4.md)
- [coding_titles.md](plans/ticket107_layer2/qualitative/coding_titles.md)
- [traits.md](plans/ticket107_layer2/qualitative/traits.md)
- The plain lists, in case you prefer another format: [excerpts.csv](plans/ticket107_layer2/qualitative/excerpts.csv), [titles.csv](plans/ticket107_layer2/qualitative/titles.csv)

The approval and the scripts are recorded and pushed (RL-664). The forms and lists are not in git yet, because they contain sentences copied from the articles.

Shall we use the cards for the excerpts and tables for titles and traits, and may I commit these forms and lists, including the article sentences, to your GitHub repository?
