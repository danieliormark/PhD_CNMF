# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–660)

* **Stage-4 analysis run twice** (owner-submitted): job 26467629, then rerun 26472982 with per-mode measurements (RL-637/638);
  results in `fullscale_pipeline/m1/fit/results/stage4/` (untracked; first run in `job26467629/`).
* **Presented so far:** steps 1–2 (RL-636), step 3 (RL-638), owner Q&A on losses/seeds/modes (literature: Calatayud et al.
  2019 PRE 100:052308; Kopelman et al. 2015 CLUMPAK; Roberts, Stewart & Tingley 2016), 97 vs 31 medoid comparison (RL-639),
  sharpness / top-50 and within-mode stability (RL-640), corrections + cross-approach numbers (RL-641), approach-2 single
  family breakdown (RL-642), step 4 (RL-643), degree-only explanation (RL-644), uniform-model loss + step 5 (RL-645), Table 1 re-explained (RL-646), step 6 (RL-647), owner Q&A on step 6 + script extras (RL-648), L − M decided + gap sizes + affiliation
  opinion (RL-649), within-approach-1 affiliation check (RL-650), rerun cancelled + variant's purpose (RL-651), mode-count veto / K-6 opinion (RL-652), rerun finished + mode origin checks (RL-653), draft landscape paragraph (RL-654), stopping criterion vs mode detection (RL-655), reporting plan (RL-656), claims and next steps (RL-657), descriptives + qualitative protocol draft (RL-658), titles added to the protocol (RL-659), grouping codes into traits (**RL-660, latest output below**). Step 7 postponed (O6).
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

## Latest output (2026-12-15, how to group codes into traits; RL-660)

**In short:** take one question at a time, put together the codes that say the same thing *about the LLM*, write a definition for each group, then go back and check every excerpt against the definitions. The communities stay hidden throughout.

Three terms first:
- **Code:** your short note on one excerpt for one question, e.g. "scores essays".
- **Trait:** a defined statement that covers several codes given to the same question, e.g. "the LLM judges what people produce".
- **Perception:** the combination of traits found in one community. You only see this after the communities are revealed.

## 1. Example (excerpts invented)

**Table 1. From excerpts to traits for the question *Role*.** *Code*: the note on the excerpt. *Trait*: the group it ends up in.

| | Excerpt | Code | Trait |
|---|---|---|---|
| 1 | "ChatGPT scored the essays as strictly as teachers" | scores essays | The LLM judges what people produce |
| 2 | "GPT-4 rated the empathy of therapists' answers" | rates empathy | The LLM judges what people produce |
| 3 | "The chatbot comforted users at night" | comforts users | The LLM gives emotional support |
| 4 | "Users described the chatbot as a friend who listens" | listens like a friend | The LLM gives emotional support |
| 5 | "We gave GPT-4 a personality questionnaire" | fills in a questionnaire | The LLM is studied like a participant |

Excerpts 2 and 3 are both about empathy, yet they belong to different traits: in one the LLM judges, in the other it comforts. **We group by what the LLM is, not by the subject or the shared words.**

## 2. Steps

1. **Take one question at a time.** Group role codes only with role codes, judgement codes only with judgement codes. Titles are grouped separately.
2. **Compare each code with the groups you already have.** It joins one or starts a new one. The test is: *if one code replaced the other, would the LLM still be the same kind of thing to the authors?* "Scores essays" and "rates empathy": yes. "Rates empathy" and "comforts users": no.
3. **Word the trait as a statement, not a topic.** "Accuracy" would join "is accurate" and "is inaccurate", which are opposite judgements. The exception is the title question *Topic*, which does record topics.
4. **Leave out what another question records.** Essays and therapy are settings, so they stay under *People*.
5. **Write a card for each trait** (Table 2).
6. **Check the size.** Aim for 2–4 traits per question, 10–15 in total for the excerpts. A trait found in fewer than 5 articles cannot count as shared in any community, so merge it if the test in step 2 allows, or list it as rare.
7. **Go back to all 240 excerpts** and mark each trait as present or absent, judging from the excerpt rather than your earlier code. An excerpt can have several traits, or none.
8. **Second coder, then freeze.** I mark the same excerpts using your cards, without seeing your marks or the communities. If we disagree because a card is unclear, you rewrite it and mark that trait again. Then nothing changes any more, and the communities are revealed.

**Table 2. Example of a trait card.**

| Field | Content |
|---|---|
| Name | The LLM judges what people produce |
| Definition | The LLM scores, rates or classifies something made or said by people |
| Include | scoring essays, rating answers, labelling posts |
| Exclude | people rating the LLM's output; the LLM answering a test itself |
| Example | "ChatGPT scored the essays as strictly as teachers" |

Step 8 changes my earlier proposal that I code the list separately. Agreement can only be calculated if both of us use the same traits. I suggest reporting, per trait, the percentage of excerpts we marked alike and Cohen's kappa, which corrects that percentage for agreement expected by chance.

## 3. The same idea at each level

**Table 3. What each level is called, and what is lost in moving to it from the level above.**

| Level | Term | Watch out for |
|---|---|---|
| Text | excerpt | one article's wording |
| Coding | code | your short interpretation of it |
| Analysis | trait | shared by several articles, but detached from its sentence |
| Research | perception of LLMs in a community | what authors *write*, not what they think |
| Theory | shared associations (idea) | similar wording does not show that authors influenced each other |

## 4. Limits

- **Chance findings.** 15 traits × 4 communities makes 60 comparisons. Even if the communities did not differ, about 1–2 traits would be called "characteristic" by chance. This is why the list should stay short, and we report the number of comparisons.
- **The 95 % interval is only a guide.** It assumes random draws, but only one of the three sets (B) is random. The strongest parents (A) and longer child hyperedges (C) are selected.
- **Context is lost.** Grouping by question separates things said in the same sentence. Step 5 of the protocol, where you read each community as a whole, restores this.
- **I am a weak second coder.** I am an LLM coding texts about LLMs, and I have seen stage-2 material. Agreement with me shows that your cards can be applied by someone else. It does not replace a second human coder.

## 5. What to call this in the methods section

It is closest to **conventional content analysis** (Hsieh & Shannon 2005): codes come from the text, are sorted into categories, and are then defined and given examples. They cite Morse & Field (1995) for ideally 10–15 categories. Step 2 follows the idea of constant comparison (Glaser 1965).

I would not call it *reflexive thematic analysis*. Braun & Clarke (2021) reject agreement between coders as a measure of quality for that approach. Their distinction between shared meaning and a mere topic summary is still useful, and step 3 follows it.

The cards resemble the codebook of MacQueen et al. (1998), but I have only seen the abstract and a reader's notes, so we should read that paper before citing it.

I added all this to the [protocol draft](plans/ticket107_layer2/qualitative_protocol.md) as section 4a (RL-660). It is still a proposal, and no community has been opened.

Sources: [Hsieh & Shannon 2005](https://pubmed.ncbi.nlm.nih.gov/16204405/), [Glaser 1965](https://groundedtheoryreview.com/?p=935), [Braun & Clarke 2021](https://www.sfu.ca/~palys/Braun&Clarke-2021-ReflexiveThematicAnalysis.pdf), [MacQueen et al. 1998](https://journals.sagepub.com/doi/10.1177/1525822X980100020301), [notes on MacQueen et al.](https://kksgandhi.github.io/personal_site/Team_Based_Qualitative_Analysis-Macqueen.html)

Do you approve the qualitative protocol with this grouping procedure, including its new measures (trait counts and their comparison between communities, title coding, abstract check, agreement between coders), so that I can prepare the two shuffled lists of 240 excerpts and 240 titles?
