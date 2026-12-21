# RL-687 (owner 2026-12-18: "yes, split J6 and prepare round 3"): final round-3 marking form. 20 excerpts drawn at random (seed 686) from the
# 100 not in the round-1 or round-2 samples; final cards (study_1A_results/qualitative_analysis/traits.md, RL-686/687). Same layout as marking_form_rl679.py.
# Refuses to overwrite the form. Usage (PhD_CNMF): python fullscale_pipeline/m1/fit/marking_form_round3_rl687.py
import csv, os, random, json
Q = "study_1A_results/qualitative_analysis/"
OUT = Q + "marking_owner_round3.md"
if os.path.exists(OUT):
    raise SystemExit("form exists; not overwritten")
ex = list(csv.DictReader(open(Q + "excerpts.csv"))); ti = list(csv.DictReader(open(Q + "titles.csv")))
first = set(json.load(open(Q + "marking_sample.json"))["excerpts"]) | set(json.load(open(Q + "marking_sample_round2.json"))["excerpts"])
rng = random.Random(686)
S_ex = rng.sample(sorted(r["id"] for r in ex if r["id"] not in first), 20); S_ti = []
json.dump({"seed": 686, "drawn_from": "the 100 excerpts not in marking_sample.json or marking_sample_round2.json", "excerpts": S_ex}, open(Q + "marking_sample_round3.json", "w"), indent=1)
E_ = {r["id"]: r for r in ex}; T_ = {r["id"]: r for r in ti}
SEC = [
 ("Role — what is the LLM, or what does it do?", [
  ("R1", "part of a pipeline, model or research process", "It is built into, trained, fine-tuned or used as a part of a pipeline, model or research process. Not ticked when this is unclear, or when the excerpt only reports its results (then R6 alone)."),
  ("R2", "does research work in place of a person", "It produces data or measurements for the study: labels, codes, rates, scores, generates items or scenarios, simulates respondents."),
  ("R3", "its own abilities or behaviour are studied", "Its own abilities, behaviour or inner workings are studied: what it can do, how it reasons, what biases it shows, what it attends to. May be ticked with R6."),
  ("R4", "helps people directly", "It interacts with or serves people outside research: chatbot, agent, robot, support, advice, therapy, learning."),
  ("R5", "a social phenomenon", "Its spread, use in society, effects or regulation are discussed."),
  ("R6", "its performance in a task is evaluated", "How well it does a job or task (classifying, scoring, assisting, recognising jokes, being creative) is measured or reported. May be ticked with R1, R2, R3 or R4."),
  ("R7", "described as a technology", "NEW. What the model is or can do is described without being studied or measured: architecture, input types, training, features.")]),
 ("People — who uses, meets or studies it, or whose data does it work on?", [
  ("P1", "the authors act", "The article's own authors appear as agents: \"we\", \"I\". Not \"our\" (our dataset, our study)."),
  ("P2", "lay people", "People who use or meet the LLM, or whose data it works on: users, participants, patients, students, clients; participants or raters whose expertise is not stated."),
  ("P3", "professionals", "Clinicians, therapists, experts, human coders or raters stated as such, teachers — using it, working beside it or as its yardstick."),
  ("P4", "collective entities", "NEW. Groups or people in general: the research field (\"a growing body of work\", \"studies have shown\"), cited teams, other scientists; governments, regulators, journals, companies, professional bodies; generic \"humans\" or \"people\" as a contrast.")]),
 ("Comparison — what is it compared with?", [
  ("C1", "humans", "Its output or performance is set against people's."),
  ("C2", "other models or benchmarks", "Another named computational model, version or benchmark. A performance score alone (recall, F1) is not C2."),
  ("C3", "established practice", "Named non-LLM methods, tools or services: rating scales, usual therapy, rule-based systems, projective tests, a search engine."),
  ("C4", "no LLM", "The same people or task with vs without the LLM: a no-LLM condition, before vs after adoption, students with vs without AI.")]),
 ("Judgement — what is said about it, and how?", [
  ("J1", "shown to perform well", "Performance or helpfulness stated as found: accurate, effective, outperforming, helpful."),
  ("J2", "promising", "A benefit is expected, or it is a developing area with potential. Not: benefits stated as found (J1)."),
  ("J3", "errs, is limited or does harm", "A failure, limitation, bias or risk of the LLM is stated. A non-significant result alone is not J3."),
  ("J4", "needs human oversight", "The text argues that people must check, supervise, regulate or stay responsible for it (a verdict). Not: a method that merely includes prompting or fine-tuning (J6a)."),
  ("J5", "open", "The text calls the verdict uncertain or not yet known, or says research is needed."),
  ("J6a", "people adapt the model", "NEW (split of J6). People shape the model so that it works: prompting, fine-tuning, added layers, in-context examples, retrieval, training settings. A description."),
  ("J6b", "people build it into a system", "NEW (split of J6). People build the model into a larger system: API back end, combined backbones or modules, toolkits, architecture design. A description."),
  ("J7", "mixed", "The text weighs benefits against limits. Tick J7 alone; add J1 or J3 only if a specific success or failure is stated separately.")]),
]
TT = [("TT1", "mental health care and support", "treating, counselling or supporting people (therapy chatbots, crisis handling, interventions)."),
      ("TT2", "detecting states and traits", "recognising mental states, disorders, emotions or personality from text or speech."),
      ("TT3", "human cognition and language, or the LLM's own mind", "how people (or LLMs) think, perceive, feel or use language."),
      ("TT4", "interaction with AI in everyday life, learning, robots", "people using AI in education, work, exercise, driving, or with robots.")]


def box(ts):
    return "  ".join(f"[ ] {i} {n}" for i, n, _ in ts) + "  [ ] none"


L = ["# Trait marking, round 3 (final) — 20 new excerpts, final cards (RL-687)", "",
     "**How to mark.** Each section is one question. Read its definitions, then go through the excerpts and tick every trait the excerpt shows: type `x`",
     "between the brackets, e.g. `[x] R4 helps people directly`. Several traits may apply; if none does, tick `none`. Mark from the excerpt (mainly",
     "the **sentence**; the sentences before and after may be used if they are about the same LLM use), not from your earlier codes. The excerpts",
     "are in the same order in every section. Do not look at the assistant's marks: they are not on GitHub until you are done.", "",
     "**Unsure?** Tick every trait you hesitate between and add a note after the line (`/ note: ...`), as in round 1: several ticks with a note",
     "mean \"one of these\"; several ticks without a note mean all apply. `x` or `1` both count as a tick.", "",
     "*Sample: 20 of the 100 excerpts you did not mark in rounds 1–2, drawn at random (seed 686, `marking_sample_round3.json`). Name and titles are",
     "not marked. Cards changed after round 2 (RL-686/687): R1, R3, R6, P1, P2, J3, J7; new: R7, P4, J6a, J6b (marked NEW). After this round the",
     "cards are frozen.*", ""]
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
