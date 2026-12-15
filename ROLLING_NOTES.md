# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–658)

* **Stage-4 analysis run twice** (owner-submitted): job 26467629, then rerun 26472982 with per-mode measurements (RL-637/638);
  results in `fullscale_pipeline/m1/fit/results/stage4/` (untracked; first run in `job26467629/`).
* **Presented so far:** steps 1–2 (RL-636), step 3 (RL-638), owner Q&A on losses/seeds/modes (literature: Calatayud et al.
  2019 PRE 100:052308; Kopelman et al. 2015 CLUMPAK; Roberts, Stewart & Tingley 2016), 97 vs 31 medoid comparison (RL-639),
  sharpness / top-50 and within-mode stability (RL-640), corrections + cross-approach numbers (RL-641), approach-2 single
  family breakdown (RL-642), step 4 (RL-643), degree-only explanation (RL-644), uniform-model loss + step 5 (RL-645), Table 1 re-explained (RL-646), step 6 (RL-647), owner Q&A on step 6 + script extras (RL-648), L − M decided + gap sizes + affiliation
  opinion (RL-649), within-approach-1 affiliation check (RL-650), rerun cancelled + variant's purpose (RL-651), mode-count veto / K-6 opinion (RL-652), rerun finished + mode origin checks (RL-653), draft landscape paragraph (RL-654), stopping criterion vs mode detection (RL-655), reporting plan (RL-656), claims and next steps (RL-657), descriptives + qualitative protocol draft (**RL-658, latest output below**). Step 7 postponed (O6).
  **Final rerun FINISHED** (03:01; reproduces job 26472982 exactly + new blocks; results in `fit/results/stage4/`,
  old copy in `job26472982/`). Mode origin checks done (RL-653). Draft report paragraph on approach 1's solution landscape written
  (RL-654). Owner returns to the draft later; use "approach", not "specification"; its Calatayud sentence must be corrected (RL-655 §4). **Waiting for the owner:** whether study B / full corpus set the number of fits by the rarest mode to detect, stopping score secondary (RL-655). **FOCUS NOW: reporting** (owner 2026-12-15; results section first; owner would prefer to report approach 1's selected fit of the main mode). Proposed, not decided: order claims → results (community structure first) → methods → appendix (RL-656); owner called the outline very good; the research is EXPLORATIVE (no prior research questions): claims = perceptions of LLMs per community (qualitative), post-hoc links with OpenAlex context, model-related. Order of work APPROVED (owner: "I approve the order you proposed"): qualitative analysis + descriptives, post-hoc, within / between, methods, appendix. Owner: parents and longer child hyperedges are the most valuable material. Descriptives done (`fit/descriptives_rl658.py`, `fit/results/descriptives/`, untracked). **Waiting for the owner:** approval of `plans/ticket107_layer2/qualitative_protocol.md` (RL-658); do not open the reported fit's communities before that. Writing rule (owner 2026-12-15): level-specific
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

## Latest output (2026-12-15, descriptive statistics and the qualitative protocol draft; RL-658)

The descriptive statistics are done, and the protocol for the qualitative analysis is drafted for your approval. I have not opened any community of the reported fit.

## 1. What the data say about your point on hyperedges

Your suggestion holds, and it shapes the whole protocol. It also brings one constraint:

| Hyperedge | Number | Occur in only one article | Contain an LLM term themselves |
|---|---|---|---|
| Parent (median: 9 words, 3 child hyperedges) | 35,983 | 99.1 % | 100 % |
| Child, 3 or more words | 65,227 | 98.0 % | 30.6 % |
| Child, 1–2 words | 32,623 | 75.8 % | 7.2 % |

*Table 1. Hyperedges by type and length. The last two columns are shares of the hyperedges in that row.*

- **Parents and longer children carry the meaning.** Every parent places an LLM term among the other words of its sentence, so these are the main material.
- **But each one shows what a single article says.** To claim a *shared* perception, we need the same trait in several different articles, not one telling hyperedge.
- **Short children have a supporting role.** They show the vocabulary that connects articles.

## 2. Descriptive statistics

**Entities:** 2,136 articles, 35,983 parent hyperedges, 97,850 child hyperedges, 10,052 authors, 2,511 organisations and 384 journals.

**Years:** 94 % of the articles appeared in 2023 or later, and 71 % in 2025–2026.

| Year | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|
| Articles | 1 | 11 | 41 | 73 | 162 | 321 | 716 | 811 |

*Table 2. Articles per publication year: PubMed's electronic publication year, or the print or OpenAlex year where it is missing. 2026 is incomplete.*

| Relational matrix (rows × columns) | Ties | Density | Ties per row entity: median / mean / max | Ties per column entity: median / mean / max |
|---|---|---|---|---|
| parent × child | 231,223 | 0.007 % | 5 / 6.4 / 771 | 1 / 2.4 / 5,877 |
| article × child | 175,086 | 0.084 % | 25 / 82.0 / 1,137 | 1 / 1.8 / 1,142 |
| author × article | 11,131 | 0.052 % | 1 / 1.1 / 17 | 4 / 5.2 / 69 |
| author × organisation | 12,512 | 0.053 % | 1 / 1.3 / 9 | 2 / 5.0 / 113 |
| article × journal | 2,132 | 0.260 % | 1 / 1.0 / 1 | 1 / 5.6 / 184 |

*Table 3. Approach 1's five relational matrices. Density: ties as a share of all observed cells. Entities with missing data are left out: 582 authors without an organisation and 4 articles without a journal.*

Three features matter for the interpretation:
- **Many articles say little about LLMs.** 29 % have only one sentence with an LLM term (median 4), while a tenth of the articles holds 54 % of these sentences. Without a limit per article, a few long articles would dominate the qualitative material.
- **Most authors appear once.** 92 % have one article in the data set, so their membership rests largely on that article and their organisations.
- **Ties are very unevenly distributed.** Most child hyperedges have one tie, while a few have thousands.

For the text, I suggest the entity counts, the year figure and Table 3 in the results, and the degree figure in the appendix.

Figures:
- [articles_per_year.png](fullscale_pipeline/m1/fit/results/descriptives/articles_per_year.png)
- [degree_distributions.png](fullscale_pipeline/m1/fit/results/descriptives/degree_distributions.png)

## 3. The protocol in brief

The full draft is in [qualitative_protocol.md](plans/ticket107_layer2/qualitative_protocol.md).

**Material per community:**

| Set | Number | Purpose |
|---|---|---|
| A. Strongest parents | 20 | what is most typical of the community |
| B. Random parents | 20 | whether that also holds beyond the strongest ones |
| C. Longer children with an LLM term | 20 | compact associations around LLMs |
| D. Short children | 20 | shared vocabulary |
| E. Articles: 4 strongest, 4 random, 4 mixed | 12 | longer passages, and what mixed articles combine |

*Table 4. Proposed material. Sets A–C give 60 excerpts from 60 different articles, each shown with its source sentence and the sentences around it.*

**Steps:**
1. Excerpts from all four communities are shuffled, with the community hidden.
2. Each is coded on five questions: what the LLM is called, what it does, who meets it, what it is compared with, and how it is judged.
3. Codes are grouped into traits, and only then are the communities revealed.
4. A trait counts as *shared* if it occurs in at least 5 articles of a community. It is *characteristic* if it is also more frequent there than in the other communities.
5. You write a description for each community, supported by quotations and listing the excerpts that contradict it. The label comes last.
6. We check the descriptions against whole articles, and against abstracts the model never saw.

**Limits:**
- With 60 excerpts per community, differences below about 15 percentage points cannot be told apart from chance.
- The numbers and thresholds are my proposals, not literature values.
- The trait counts, the comparison between communities and the abstract check are new measures, so they need your approval.

I recommend that you code first and that I then code the same list separately, so that neither of us influences the other. Everything is recorded as RL-658 and pushed, except the figures and the results file, which stay on the cluster.

Do you approve this protocol, including its new measures and my separate coding after yours, so that I can prepare the shuffled list of excerpts?
