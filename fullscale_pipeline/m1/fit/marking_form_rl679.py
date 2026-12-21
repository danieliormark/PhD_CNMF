# RL-679 (owner 2026-12-17: "yes, question-by-question interface, 40 excerpts and 20 titles"): seeded random sample for the owner's marking and the
# owner's marking form (interface B: one section per question, its trait definitions on top, then the sampled excerpts with tick boxes).
# Name (N1–N3) is not marked by the owner. The owner's codes are NOT shown (marks are made from the excerpt). Refuses to overwrite the form.
# Usage (PhD_CNMF): python fullscale_pipeline/m1/fit/marking_form_rl679.py
import csv, os, random, json
Q = "study_1A_results/qualitative_analysis/"
OUT = Q + "marking_owner.md"
if os.path.exists(OUT):
    raise SystemExit("form exists; not overwritten")
ex = list(csv.DictReader(open(Q + "excerpts.csv"))); ti = list(csv.DictReader(open(Q + "titles.csv")))
rng = random.Random(679)
S_ex = rng.sample([r["id"] for r in ex], 40); S_ti = rng.sample([r["id"] for r in ti], 20)
json.dump({"seed": 679, "excerpts": S_ex, "titles": S_ti}, open(Q + "marking_sample.json", "w"), indent=1)
E_ = {r["id"]: r for r in ex}; T_ = {r["id"]: r for r in ti}
SEC = [
 ("Role — what is the LLM, or what does it do?", [
  ("R1", "part of the authors' model", "It is built into, trained, fine-tuned or used as a part of a model or pipeline (encoding, embeddings, features, classification)."),
  ("R2", "does research work in place of a person", "It produces data or measurements for the study: labels, codes, rates, scores, generates items or scenarios, simulates respondents. Not: being trained or built into a model (R1)."),
  ("R3", "its abilities or behaviour are studied", "What it can do, how it behaves or what it outputs is tested or described. Not: its output used as data (R2)."),
  ("R4", "helps people directly", "It interacts with or serves people outside research: chatbot, agent, robot, support, advice, therapy, learning."),
  ("R5", "a social phenomenon", "Its spread, use in society, effects or regulation are discussed.")]),
 ("People — who uses, meets or studies it, or whose data does it work on?", [
  ("P1", "researchers", "The article's authors or other researchers."),
  ("P2", "lay people", "Users, participants, patients, students, clients."),
  ("P3", "professionals", "Clinicians, therapists, experts, human coders or raters, teachers — using it, working beside it or as its yardstick.")]),
 ("Comparison — what is it compared with?", [
  ("C1", "humans", "Its output or performance is set against people's."),
  ("C2", "other models or benchmarks", "Other computational models, earlier versions, benchmark scores."),
  ("C3", "established practice", "Existing non-LLM practice or services: rating scales, rule-based scripts, usual therapy, a search engine.")]),
 ("Judgement — what is said about it, and how?", [
  ("J1", "shown to perform well", "Performance or helpfulness stated as found: accurate, effective, outperforming, helpful."),
  ("J2", "promising", "A benefit is expected, or it is a developing area with potential. Not: benefits stated as found (J1)."),
  ("J3", "errs, is limited or does harm", "A failure, limitation, bias or risk of the LLM is stated."),
  ("J4", "needs human control", "It works only when people set it up, check it or regulate it: prompting, fine-tuning, human checks, regulation."),
  ("J5", "mixed or open", "The text itself calls the verdict uncertain, conditional, or in need of research. If a success and a failure are both stated, tick J1 and J3, not J5.")]),
]
TT = [("TT1", "mental health care and support", "treating, counselling or supporting people (therapy chatbots, crisis handling, interventions)."),
      ("TT2", "detecting states and traits", "recognising mental states, disorders, emotions or personality from text or speech."),
      ("TT3", "human cognition and language, or the LLM's own mind", "how people (or LLMs) think, perceive, feel or use language."),
      ("TT4", "interaction with AI in everyday life, learning, robots", "people using AI in education, work, exercise, driving, or with robots.")]


def box(ts):
    return "  ".join(f"[ ] {i} {n}" for i, n, _ in ts) + "  [ ] none"


L = ["# Trait marking — your 40 excerpts and 20 titles (RL-679)", "",
     "**How to mark.** Each section is one question. Read its definitions, then go through the excerpts and tick every trait the excerpt shows: type `x`",
     "between the brackets, e.g. `[x] R4 helps people directly`. Several traits may apply; if none does, tick `none`. Mark from the excerpt (mainly",
     "the **sentence**; the sentences before and after may be used if they are about the same LLM use), not from your earlier codes. The excerpts",
     "are in the same order in every section. Do not look at the assistant's marks: they are not on GitHub until you are done.", "",
     "*Sample: 40 of the 160 excerpts and 20 of the 80 titles, drawn at random (seed 679, `marking_sample.json`). Name is not marked.*", ""]
for title, ts in SEC:
    L += ["---", "", f"## {title}", "", "| Trait | Definition |", "|---|---|"] + [f"| **{i}** {n} | {d} |" for i, n, d in ts] + [""]
    for k, e in enumerate(S_ex, 1):
        r = E_[e]
        L += [f"**{k}. {e}** · *Hyperedge:* {r['hyperedge']}", ""]
        if r["before"]: L += [f"> *Before:* {r['before']}", ">"]
        L += [f"> **{r['sentence']}**"]
        if r["after"]: L += [">", f"> *After:* {r['after']}"]
        L += ["", box(ts), ""]
L += ["---", "", "## Titles — what is the article about?", "", "| Trait | Definition |", "|---|---|"] + [f"| **{i}** {n} | {d} |" for i, n, d in TT] + [""]
for k, t in enumerate(S_ti, 1):
    L += [f"**{k}. {t}** — {T_[t]['title']}", "", box(TT), ""]
open(OUT, "w").write("\n".join(L) + "\n")
print(S_ex, S_ti)
