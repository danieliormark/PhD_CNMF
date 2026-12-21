# RL-676: code list per question (protocol step 3 input), from the owner's 160 coded excerpt cards and the agents' 80 title codes. Sorting only:
# codes verbatim, split at ';', identical wording (case ignored) listed once with all card IDs, alphabetical ignoring a leading a/an/the.
# Notes (not a question) were placed by the assistant under the question they answer (NOTE_TO below, read by hand, marked [Note]); notes that
# answer no question stay under "Other notes". Judgement codes naming the LLM as a tool/method/instrument/pipeline/object of research are ALSO
# listed under Role, marked [Judgement] (keyword rule, they stay under Judgement too). No other code moves between fields.
# Usage: python fit/code_list_rl676.py  (from PhD_CNMF/fullscale_pipeline/m1/.. ; writes study_1A_results/qualitative_analysis/code_list.md)
import re, glob, collections
Q = "study_1A_results/qualitative_analysis/"
F = ["Name", "Role", "People", "Comparison", "Judgement"]
NOTE_TO = {"Role": "E002 E035 E050 E055 E057 E061 E069 E075 E076 E078 E079 E082 E087 E088 E091 E095 E098 E100 E102 E103 E106 E114 E120 E122 "
                   "E125 E128 E133 E134 E141 E145 E146 E151".split(),
           "Comparison": "E066 E093 E123 E132".split(), "Judgement": "E109 E147".split()}
KW = re.compile(r"\b(tool|method|instrument|pipeline|object of research|research object)\b", re.I)


def cards():
    out = {}
    for p in sorted(glob.glob(Q + "coding_excerpts_*.md")):
        for b in re.split(r"\n### ", open(p).read().split("## Excerpts", 1)[1])[1:]:
            cid = b.split("\n", 1)[0].strip()
            out[cid] = {f: re.search(r"^- " + f + r":(.*)$", b, re.M).group(1).strip() for f in F + ["Note"]}
    return out


def key(s):
    return re.sub(r"^(a|an|the)\s+", "", s.lower().strip(" .,:;\"'"))


def section(title, entries, intro=""):
    g = collections.OrderedDict()
    for text, cid, mark in entries:
        k = key(text); g.setdefault(k, [text, []]); g[k][1].append(cid + (f" [{mark}]" if mark else ""))
    lines = [f"## {title}", ""] + ([intro, ""] if intro else [])
    lines += [f"- {t} — {', '.join(sorted(set(ids)))}" for _, (t, ids) in sorted(g.items())]
    return lines + ["", f"*{len(g)} different codes.*", ""]


C = cards()
other = [c for c in C if C[c]["Note"] not in ("", "-") and not any(c in v for v in NOTE_TO.values())]
out = ["# Code list per question (step 3 input) — RL-676", "",
       "Made by `fullscale_pipeline/m1/fit/code_list_rl676.py`. Your codes, verbatim; two codes separated by `;` are two entries; identical wording "
       "is listed once with all its cards. Sorted alphabetically (a leading *a*, *an*, *the* ignored). `-` (not stated) is not listed; the count "
       "of `-` per field is at the end.", "",
       "**Moved or added by the assistant (check them):** notes are placed under the question they answer and marked `[Note]` (my reading); "
       "notes that answer no question are under *Other notes*. Judgement codes naming the LLM as a tool, method, instrument, pipeline or object "
       "of research are also listed under *Role*, marked `[Judgement]`. Nothing else moved. No community is shown.", "",
       "**Your next step:** group codes that say the same thing about how LLMs are seen into traits, and write each trait with its definition "
       "in `traits.md`. Excerpts and titles are grouped separately.", "", "# Excerpts (160 cards)", ""]
for f in F:
    E = [(s.strip(), c, "") for c in C for s in C[c][f].split(";") if s.strip() not in ("", "-")]
    E += [(C[c]["Note"], c, "Note") for c in NOTE_TO.get(f, [])]
    if f == "Role":
        E += [(s.strip(), c, "Judgement") for c in C for s in C[c]["Judgement"].split(";") if KW.search(s)]
    out += section(f, E)
out += section("Other notes", [(C[c]["Note"], c, "") for c in other], "Notes that answer none of the five questions.")
out += ["*Not stated (`-`) per field:* " + ", ".join(f"{f} {sum(C[c][f] == '-' for c in C)}" for f in F), ""]
# titles
T = []
for l in open(Q + "titles_coded_agents.md"):
    if l.startswith("| T"):
        c = [x.strip() for x in l.strip().strip("|").split("|")]; T.append(c)
out += ["# Titles (80, codes by majority of three Sonnet 5.5 runs, RL-674)", ""]
for name, idx in (("Place", 2), ("Framing", 3)):
    g = collections.defaultdict(list)
    for c in T:
        for v in c[idx].split(";"): g[v.strip()].append(c[0])
    out += [f"## {name}", ""] + [f"- {v} ({len(ids)}) — {', '.join(ids)}" for v, ids in sorted(g.items(), key=lambda x: -len(x[1]))] + [""]
out += section("Topic (run 1's wording; the other runs' topics are in titles_coded_agents.md)", [(c[5].split(" / ")[0], c[0], "") for c in T])
open(Q + "code_list.md", "w").write("\n".join(out))
print({f: sum(1 for l in out if l.startswith("- ")) for f in ["all"]}, "other notes", len(other))
