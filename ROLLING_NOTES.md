# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–677)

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
* **2026-12-17:** traits drafted by the assistant (RL-677, latest output below). **Waiting for the owner:** review of the trait cards.

## Latest output (2026-12-17, traits drafted; RL-677)

I have grouped the codes into traits myself, without agents, and written them into [traits.md](qualitative_analysis/traits.md) for you to review. I read all 160 cards, not only the list. Each trait has a card with its name, definition, what it includes and excludes, an example, and an approximate size: the number of cards whose codes fit it, by my reading.

**On your point 2.** I grouped by **what a code says, not by its label**:
- A judgement goes to *J1 "shown to perform well"* if it states a finding ("almost as accurate as clinicians").
- It goes to *J2 "promising"* if it states an expectation ("expected to be more useful than earlier tools").
- This holds whether you called it "positive", "optimistic" or "opportunistic". The same applies to "tool": your early *Role* codes and your later notes land in the same trait.

**Table 1. Traits of the excerpts.** *Size*: approximate number of the 160 cards.

| Question | Traits (size) |
|---|---|
| Name | N1 named generative model or product (54) · N2 named encoder or other architecture, e.g. BERT (39) · N3 LLMs in general (65) |
| Role | R1 component of the authors' computational model (45) · R2 does research work in place of a person: labels, codes, rates, generates items (30) · R3 its abilities or behaviour are the object of study (22) · R4 helps people directly: chatbot, support, advice (45) · R5 a social phenomenon: spread, regulation, use in society (14) |
| People | P1 researchers (47) · P2 lay people: users, participants, patients, students (45) · P3 professionals: clinicians, experts, coders (15) |
| Comparison | C1 with humans (25) · C2 with other models or benchmarks (40) · C3 with established practice, e.g. rating scales, usual therapy (10) |
| Judgement | J1 shown to perform well (37) · J2 promising (12) · J3 errs, is limited or does harm (26) · J4 needs human control: prompting, checks, regulation (18) · J5 mixed or open, more research needed (11) |

**Titles:** *Place* and *Framing* are already categories, so their values are the traits. *Topic* is grouped into four traits:
- TT1 mental health care and support (≈ 20 titles)
- TT2 detecting states and traits from text or speech (≈ 25)
- TT3 human cognition and language, and the LLM's own mind (≈ 22)
- TT4 interaction with AI in everyday life, learning and robots (≈ 13)

**Points for your review:**
- **There are 19 excerpt traits, more than the 10–15 the protocol aims at.** Three are *Name* categories, which the protocol says need little grouping. If you want fewer, the closest candidates for merging are P2 with P3 (people outside research) and J2 with J5 (not yet established). I would keep them apart, because each pair differs in what the LLM is to the authors.
- Every trait reaches 5 cards, so each could be shared in a community, and none covers more than half.
- **R1 against R2 is the distinction from your notes**: the LLM as a technical part of a model, against the LLM doing work a person would otherwise do. R3, the LLM as the object of study, is your third note type.
- **E099** gets no trait, because it is not about an LLM.

**Step 7, marking.** Each trait is marked present or absent on every excerpt and title, from the excerpt itself. The plan was that you mark and I mark separately, then we compare. Since I wrote the cards, our agreement would show whether you can apply my cards as I meant them. We can settle who marks once the cards are fixed.

Recorded as RL-677 and pushed.

Do you accept these trait cards, or which do you want changed?
