# RL-674 (owner 2026-12-17: "yes, run the third agent and take the majority"): final title codes from three Sonnet 5.5 runs.
# Place: the value given by >= 2 of 3 runs, else "unresolved" (goes to the owner). Framing: each value kept if given by >= 2 runs; if no value
# reaches 2, "unresolved". Topic: not voted (owner: not evaluated); the three topics are shown. Order inside a cell does not matter.
# Usage: python fit/title_majority_rl674.py RUN1 RUN2 RUN3 TITLES_CSV OUT_MD
import sys, csv, collections
VAL = ["promise", "risk", "question", "comparison", "capacity", "neutral"]


def parse(p):
    out = {}
    for line in open(p):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) >= 5 and c[0][:1] == "T" and c[0][1:].isdigit():
            pl = c[3].strip("`").lower(); pl = "AI" if pl == "ai" else pl
            out[c[0]] = {"topic": c[2], "place": pl, "framing": {v.strip("` ").lower() for v in c[4].split(";") if v.strip("` ")}}
    return out


runs = [parse(p) for p in sys.argv[1:4]]
titles = {r["id"]: r["title"] for r in csv.DictReader(open(sys.argv[4]))}
assert all(set(r) == set(titles) for r in runs), "a run misses titles"
rows, stat = [], collections.Counter()
for i in sorted(titles):
    pc = collections.Counter(r[i]["place"] for r in runs); p, n = pc.most_common(1)[0]
    place = p if n >= 2 else "unresolved"
    fc = collections.Counter(v for r in runs for v in r[i]["framing"]); fr = [v for v in VAL if fc[v] >= 2] + sorted(v for v in fc if v not in VAL and fc[v] >= 2)
    framing = "; ".join(fr) if fr else "unresolved"
    stat["place " + ("3/3" if n == 3 else "2/3" if n == 2 else "unresolved")] += 1
    stat["framing " + ("3/3 same set" if all(r[i]["framing"] == runs[0][i]["framing"] for r in runs) else "majority" if fr else "unresolved")] += 1
    votes = "Place " + ", ".join(f"{k} {v}" for k, v in pc.most_common()) + "; Framing " + ", ".join(f"{k} {v}" for k, v in sorted(fc.items(), key=lambda x: -x[1]))
    rows.append(f"| {i} | {titles[i]} | {place} | {framing} | {votes} | {' / '.join(r[i]['topic'] for r in runs)} |")
head = """# Titles T01–T80 — codes by three Sonnet 5.5 runs, majority vote (RL-674)

Made by `fullscale_pipeline/m1/fit/title_majority_rl674.py` from the three runs in `agent_title_coding/` (guidelines and prompt there).
*Place*: value given by at least 2 of the 3 runs. *Framing*: values given by at least 2 runs. `unresolved`: no majority, to be coded by the owner.
*Votes*: how many runs gave each value. *Topics*: the three runs' topics (not voted). The order is random and the community is hidden.

**For the owner:** read for sense; write any correction into *Note*. Do not edit `coding_titles.md` for this.

| ID | Title | Place | Framing | Votes | Topics (run 1 / 2 / 3) | Note |
|---|---|---|---|---|---|---|
"""
open(sys.argv[5], "w").write(head + "\n".join(r + "  |" for r in rows) + "\n")
print(dict(stat))
