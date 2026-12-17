# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-15, ticket 107 M1 — stage 4 ANALYSED, results presented step by step; RL-634–678)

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
* **2026-12-17:** traits drafted by the assistant (RL-677). 
* **2026-12-17:** marking design proposed (RL-678, latest output below). **Waiting for the owner:** interface B, 40+20 sample, evaluation rules.

## Latest output (2026-12-17, marking design; RL-678)

Agreed on the number of traits; I have recorded it. Below are my answers on marking, interface and evaluation. No interface is made yet.

## 1. Marking only a fraction

The trait counts per community (step 4) need every excerpt marked, so the work would split:
- **I mark everything:** all 160 excerpts and the four topic traits of the 80 titles. *Place* and *Framing* need no marking, because the agents' codes are already the traits.
- **You mark a random fraction**, which serves only to check how well my marking agrees with yours. I propose **40 excerpts (a quarter) and 20 titles**, drawn with a fixed seed before anyone marks.
- **I mark first and keep my marks off GitHub** until you have finished, so neither of us sees the other's marks.
- **Name (N1–N3)** follows almost mechanically from your *Name* codes. I suggest you skip it, which leaves you four questions per excerpt.

The cost of a fraction is precision. For a trait found in about a third of the excerpts, kappa on 40 excerpts is uncertain by roughly ±0.15. For the rare traits (C3, J2 and J5, at 7–8 %), 40 excerpts hold only about 3 cases, which is too few to judge that trait alone. For those, I would report agreement pooled over the whole question and list the individual disagreements.

## 2. Interface

You are right that looking up 19 definitions in another tab is a poor fit for memory. Three options:

| Option | What you see | For | Against |
|---|---|---|---|
| A. Card by card | each excerpt once, with tick boxes for all its questions; definitions in a short glossary at the top | each excerpt read once | 16 options per card, definitions out of sight |
| **B. Question by question** | one section per question. Its 3–5 definitions stand at the top, then the 40 excerpts, each with only that question's boxes, labelled by short name | you hold at most 5 definitions in mind, all just above; one meaning applied across all excerpts, which also counters the drift you noticed between files | each excerpt read four times (they are short, 1–3 sentences) |
| C. Card by card, definitions inline | as A, but each box carries a one-line definition | definitions always in view | long cards, a lot to scan |

**I recommend B.** It is also how the traits were built (§4a: one question at a time). On GitHub the boxes would be `- [ ] R1 part of the authors' model`, and ticking means typing `x` between the brackets in the editor.

## 3. Evaluation

**Exclusivity.** Within a question, traits are **not mutually exclusive**. An excerpt can have several traits of one question, or none ("not stated"), as the protocol says. Examples: E013 is both a chatbot (R4) and the object of research (R3), and E063 names both Gemma (N1) and RoBERTa (N2). One overlap needs a rule:
- **J5 vs J1 + J3.** If an excerpt states a success and a failure, both J1 and J3 are marked. J5 ("mixed or open") is marked only when the text itself calls the verdict uncertain, conditional or in need of research, not merely because J1 and J3 both apply.

**False positives and false negatives.** There is no true answer, so I would take you as the reference: you know the field and wrote the codes.
- *I mark a trait and you do not* = I add it (false positive).
- *You mark it and I do not* = I miss it (false negative).

Per trait, over your 40 excerpts, I would report a 2×2 table: both mark it, neither marks it, only I mark it, only you mark it. With it go two measures:
- **Percentage agreement and Cohen's kappa:** already approved.
- **Agreement on presence only:** both marked, divided by the mean number of marks of the two coders (2a ÷ (2a + b + c)). It is not inflated by the many excerpts that neither of us marks. This is a new measure and needs your approval.

**Why the direction matters:**
- **If I add a trait too often everywhere,** its share rises in all four communities. The "shared" threshold (at least 5 of 40) is then crossed more easily, but the comparison between communities ("characteristic") is less affected, because the excess is spread over all four.
- **If my errors concentrate on some kinds of excerpt,** they could create or hide a difference. That is why the disagreements are listed one by one, not only counted.

**What happens with disagreements:**
1. Agreement is reported as it was before any discussion.
2. We go through the disagreements. Where one shows an unclear card, you rewrite the card, and I re-mark that trait on all 160 excerpts.
3. **Proposed:** a trait still below kappa 0.6 after one revision is described in the report, but not used to call a community characteristic.
4. The counts use my marks for all 160 excerpts, after any revision. On your 40, the value agreed in the discussion is used.

Recorded as RL-678 and pushed.

Do you agree with B, with you marking 40 excerpts and 20 titles drawn at random, and with the evaluation rules above, including the new presence-only agreement?
