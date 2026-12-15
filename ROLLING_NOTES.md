# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–662)

* **Stage-4 analysis run twice** (owner-submitted): job 26467629, then rerun 26472982 with per-mode measurements (RL-637/638);
  results in `fullscale_pipeline/m1/fit/results/stage4/` (untracked; first run in `job26467629/`).
* **Presented so far:** steps 1–2 (RL-636), step 3 (RL-638), owner Q&A on losses/seeds/modes (literature: Calatayud et al.
  2019 PRE 100:052308; Kopelman et al. 2015 CLUMPAK; Roberts, Stewart & Tingley 2016), 97 vs 31 medoid comparison (RL-639),
  sharpness / top-50 and within-mode stability (RL-640), corrections + cross-approach numbers (RL-641), approach-2 single
  family breakdown (RL-642), step 4 (RL-643), degree-only explanation (RL-644), uniform-model loss + step 5 (RL-645), Table 1 re-explained (RL-646), step 6 (RL-647), owner Q&A on step 6 + script extras (RL-648), L − M decided + gap sizes + affiliation
  opinion (RL-649), within-approach-1 affiliation check (RL-650), rerun cancelled + variant's purpose (RL-651), mode-count veto / K-6 opinion (RL-652), rerun finished + mode origin checks (RL-653), draft landscape paragraph (RL-654), stopping criterion vs mode detection (RL-655), reporting plan (RL-656), claims and next steps (RL-657), descriptives + qualitative protocol draft (RL-658), titles added to the protocol (RL-659), grouping codes into traits (RL-660), protocol reduced to 160 excerpts + 80 titles (RL-661), material from the core of each community (**RL-662, latest output below**). Step 7 postponed (O6).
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

## Latest output (2026-12-15, material from the core of each community; RL-662)

I agree for a description of what is distinctive about each community, and I changed the draft: the random parents are gone, and all excerpts and titles now come from the most strongly associated entities. I tested how to select them on the reported fit, looking at numbers only. No words or titles of any community were shown.

## 1. What "close to the centroid" means in our model

Our communities have no centroid in the strict sense, i.e. the average position of their members. Each community is an axis, and an entity can be close to it in two ways:
- **Membership share:** how exclusively the entity belongs to the community. This is the direction.
- **Loading:** its value in the community's column of the factor matrix. This is how far out along the axis it lies.

**Table 1. Invented example with two communities of equal weight.** *Loading*: values in the two columns. *Share*: loading in community 1 divided by the sum of both.

| Parent hyperedge | Loading in 1 | Loading in 2 | Share in 1 | |
|---|---|---|---|---|
| P | 0.90 | 0.00 | 1.00 | belongs only to 1 and is strong: **what we want** |
| Q | 0.10 | 0.00 | 1.00 | belongs only to 1, but hardly shapes it |
| R | 0.60 | 0.50 | 0.55 | strong, but lies between the two |

Share alone cannot do the selection: in each community, 5,500–7,300 parents and 211–546 articles have a share of 0.99 or more. So I propose to use the share as an entry condition and the loading for ranking.

## 2. Proposed selection rule

An entity is selected for a community if:
1. its membership share there is at least 0.5;
2. the community is its main one in at least 80 % of the other 94 fits that found the same main solution;
3. it has one of the highest loadings among those that remain, with at most one hyperedge per article.

Condition 2 matters. Without it, one test selection included a parent that had the same main community in only 5 % of these fits. Such a hyperedge is not near any centre. With it, the selected entities keep their main community in 95–99 % of the fits on average.

**Table 2. Material per community.** *Place*: median position of the selected entities when all those with a share of at least 0.5 are ranked by loading; range over the four communities.

| Set | Number | Place |
|---|---|---|
| A. Parent hyperedges, at least 6 words | 30 | top 0.6–1.3 % |
| C. Longer child hyperedges with an LLM term, at least 3 words | 10 | top 0.1–0.3 % |
| T. Titles of the strongest articles | 20 | top 1.4–3.2 % |

The total stays at 160 excerpts and 80 titles. **The minimum of 6 words is my addition:** the 30 strongest parents are short (median 4–8 words, against 9–10 among all that belong mainly to the community), and you wanted hyperedges that give more context.

Titles may now belong to the same articles as the excerpts, which is the case for 7–15 of the 20. This lets us compare title and excerpt directly.

## 3. What this choice means for the findings

- **The strongest articles are those that write most about LLMs.** The 20 strongest have a median of 58–112 sentences with an LLM term, against 3–6 among all articles belonging mainly to the community. Within a community, loading and number of such sentences are almost the same ranking (rank correlation 0.87–0.95). So the titles will show what LLM-centred articles are about, not articles that mention LLMs in passing.
- **We describe the core, not the average member.** The text should say "the core of the community". Differences between communities will also look larger than they are among all hyperedges.
- **The wider check remains.** The 4 random articles you read and the 15 random abstracts per community show whether the description of the core also holds for more ordinary members. With the random parents gone, I would not drop these.

**Table 3. "Centroid" at each level.**

| Level | Term | Watch out for |
|---|---|---|
| Code/maths | largest values in a column of the factor matrix | not an average, so not a centroid as in k-means |
| Model | highest loading, with a clear and stable main community | for articles, mostly reflects how much they write about LLMs |
| Research | the core of the community | not its typical member |
| Theory | associations that most distinguish this way of perceiving LLMs | distinctive does not mean widely shared |

The 0.5, 80 % and 6-word limits are my proposals, not literature values. The [protocol draft](plans/ticket107_layer2/qualitative_protocol.md) is updated (section 3, RL-662), and the test is in [core_selection_rl662.py](fullscale_pipeline/m1/fit/core_selection_rl662.py).

Do you approve the protocol with this selection rule, 160 excerpts and 80 titles, and the new measures (trait counts and their comparison between communities, title coding, abstract check, agreement between coders, automatic count of titles naming an LLM), so that I can prepare the two shuffled lists?
