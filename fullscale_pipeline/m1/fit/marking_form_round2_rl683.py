# RL-683 (owner 2026-12-18: "yes, I approve the new traits and changed cards"): round-2 marking form. 20 excerpts drawn at random (seed 682)
# from the 120 not in the round-1 sample; revised cards (study_1A_results/qualitative_analysis/traits.md). Same layout as marking_form_rl679.py; no titles.
# Refuses to overwrite the form. Usage (PhD_CNMF): python fullscale_pipeline/m1/fit/marking_form_round2_rl683.py
import csv, os, random, json
Q = "study_1A_results/qualitative_analysis/"
OUT = Q + "marking_owner_round2.md"
if os.path.exists(OUT):
    raise SystemExit("form exists; not overwritten")
ex = list(csv.DictReader(open(Q + "excerpts.csv"))); ti = list(csv.DictReader(open(Q + "titles.csv")))
first = set(json.load(open(Q + "marking_sample.json"))["excerpts"])
rng = random.Random(682)
S_ex = rng.sample(sorted(r["id"] for r in ex if r["id"] not in first), 20); S_ti = []
json.dump({"seed": 682, "drawn_from": "the 120 excerpts not in marking_sample.json", "excerpts": S_ex}, open(Q + "marking_sample_round2.json", "w"), indent=1)
E_ = {r["id"]: r for r in ex}; T_ = {r["id"]: r for r in ti}
SEC = [
 ("Role — what is the LLM, or what does it do?", [
  ("R1", "part of the authors' model", "It is built into, trained, fine-tuned or used as a part of a model or pipeline (encoding, embeddings, features, classification)."),
  ("R2", "does research work in place of a person", "It produces data or measurements for the study: labels, codes, rates, scores, generates items or scenarios, simulates respondents. Not: being trained or built into a model (R1)."),
  ("R3", "its own abilities or behaviour are studied", "Its own abilities, behaviour or inner workings are the topic: what it can do, how it reasons, what biases it shows, what it attends to. Not: how well it does a job it is given (R6)."),
  ("R4", "helps people directly", "It interacts with or serves people outside research: chatbot, agent, robot, support, advice, therapy, learning."),
  ("R5", "a social phenomenon", "Its spread, use in society, effects or regulation are discussed."),
  ("R6", "its performance in a task is evaluated", "NEW. How well it does a job it is given (classifying, scoring, assisting, helping) is measured or reported. Usually ticked together with R1, R2 or R4.")]),
 ("People — who uses, meets or studies it, or whose data does it work on?", [
  ("P1", "researchers", "Researchers appear in the excerpt as actors: we, the authors, researchers, a cited team. Not when only implied."),
  ("P2", "lay people", "Users, participants, patients, students, clients; also participants or raters whose expertise is not stated."),
  ("P3", "professionals", "Clinicians, therapists, experts, human coders or raters stated as such, teachers — using it, working beside it or as its yardstick.")]),
 ("Comparison — what is it compared with?", [
  ("C1", "humans", "Its output or performance is set against people's."),
  ("C2", "other models or benchmarks", "Another named computational model, version or benchmark. A performance score alone (recall, F1) is R6, not C2."),
  ("C3", "established practice", "Named non-LLM methods, tools or services: rating scales, usual therapy, rule-based systems, projective tests, a search engine."),
  ("C4", "no LLM", "NEW. The same people or task with vs without the LLM: a no-LLM condition, before vs after adoption, students with vs without AI.")]),
 ("Judgement — what is said about it, and how?", [
  ("J1", "shown to perform well", "Performance or helpfulness stated as found: accurate, effective, outperforming, helpful."),
  ("J2", "promising", "A benefit is expected, or it is a developing area with potential. Not: benefits stated as found (J1)."),
  ("J3", "errs, is limited or does harm", "A failure, limitation, bias or risk of the LLM is stated."),
  ("J4", "needs human oversight", "The text argues that people must check, supervise, regulate or stay responsible for it (a verdict). Not: a method that merely includes prompting or fine-tuning (J6)."),
  ("J5", "open", "The text calls the verdict uncertain or not yet known, or says research is needed."),
  ("J6", "people adapt it to the task", "NEW. People shape it so that it works: prompting, fine-tuning, added layers, in-context examples, retrieval. A description; can be ticked without any verdict."),
  ("J7", "mixed", "NEW. The text weighs benefits against limits (opportunities and challenges; outperforms most people but not crowds). Also tick J1/J2 and J3 where they are stated.")]),
]
TT = [("TT1", "mental health care and support", "treating, counselling or supporting people (therapy chatbots, crisis handling, interventions)."),
      ("TT2", "detecting states and traits", "recognising mental states, disorders, emotions or personality from text or speech."),
      ("TT3", "human cognition and language, or the LLM's own mind", "how people (or LLMs) think, perceive, feel or use language."),
      ("TT4", "interaction with AI in everyday life, learning, robots", "people using AI in education, work, exercise, driving, or with robots.")]


def box(ts):
    return "  ".join(f"[ ] {i} {n}" for i, n, _ in ts) + "  [ ] none"


L = ["# Trait marking, round 2 — 20 new excerpts, revised cards (RL-683)", "",
     "**How to mark.** Each section is one question. Read its definitions, then go through the excerpts and tick every trait the excerpt shows: type `x`",
     "between the brackets, e.g. `[x] R4 helps people directly`. Several traits may apply; if none does, tick `none`. Mark from the excerpt (mainly",
     "the **sentence**; the sentences before and after may be used if they are about the same LLM use), not from your earlier codes. The excerpts",
     "are in the same order in every section. Do not look at the assistant's marks: they are not on GitHub until you are done.", "",
     "**Unsure?** Tick every trait you hesitate between and add a note after the line (`/ note: ...`), as in round 1: several ticks with a note",
     "mean \"one of these\"; several ticks without a note mean all apply. `x` or `1` both count as a tick.", "",
     "*Sample: 20 of the 120 excerpts you did not mark in round 1, drawn at random (seed 682, `marking_sample_round2.json`). Name and titles are not",
     "marked. Cards changed after round 1 (RL-683): R3, P1, P2, C2, C3, J4, J5; new: R6, C4, J6, J7 (marked NEW).*", ""]
for title, ts in SEC:
    L += ["---", "", f"## {title}", "", "| Trait | Definition |", "|---|---|"] + [f"| **{i}** {n} | {d} |" for i, n, d in ts] + [""]
    for k, e in enumerate(S_ex, 1):
        r = E_[e]
        L += [f"**{k}. {e}** · *Hyperedge:* {r['hyperedge']}", ""]
        if r["before"]: L += [f"> *Before:* {r['before']}", ">"]
        L += [f"> **{r['sentence']}**"]
        if r["after"]: L += [">", f"> *After:* {r['after']}"]
        L += ["", box(ts), ""]
open(OUT, "w").write("\n".join(L) + "\n")
print(S_ex)
