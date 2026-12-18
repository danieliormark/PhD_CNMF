"""RL-694: OpenAlex subfields (and, as a check, level-1 concepts) per community. Owner 2026-12-18: "yes, approve measures 1–4 and fetch
the author topics and make the check for concepts as well". Expectations written and pushed beforehand:
plans/ticket107_layer2/openalex_expectations_rl694.md (commit 80360cc).
Reported fit of approach 1 (seed 97). Core of community k: membership share in k >= 0.5 and k the main community in >= 80 % of the other 94
dominant-mode fits (protocol §3). Labels per entity:
  articles, topics: subfields of OpenAlex's three topics (cache RL-188); single label for measure 4: subfield of the primary topic.
  articles, concepts: level-1 concepts with score >= 0.3; single label: the highest-scoring of them.
  authors, topics: subfields of the top topics OpenAlex lists (up to 5); single label: subfield of the topic with the largest count.
  authors, concepts: level-1 concepts among the x_concepts OpenAlex lists (5); single label: the highest-scoring of them.
Measure 1: core articles, share with label vs core of the other three communities, Newcombe hybrid score 95 % interval.
Measure 2: all articles weighted by membership share (rest weighted by 1 - share), difference with a 95 % bootstrap interval over articles.
Measure 3: as 1 for core persons, split by OpenAlex works_count >= 10 / < 10.
Measure 4: Cramér's V between community and single label among core entities; null from 1,000 shuffles of the community labels.
Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/openalex_patterns_rl694.py   -> RDS openalex_rl694/patterns_rl694.{json,md}"""
import os, sys, json, glob, math, collections
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from fit import data as D, measures as M
from fit.aggregate import load_fit, load_UZ
ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4"; RA = ROOT + "/_analysis/"; O = RA + "openalex_rl694/"
MINOR = {11, 31, 72, 79, 89}; SEED = 97; K = 4; rng = np.random.default_rng(694)
EXPECT = {0: ["Experimental and Cognitive Psychology", "Language and Linguistics", "Cognitive Neuroscience"],
          1: ["Clinical Psychology", "Psychiatry and Mental health", "Human-Computer Interaction", "Health Informatics"],
          2: ["Developmental and Educational Psychology", "Education", "Sociology and Political Science"],
          3: ["Artificial Intelligence", "Computer Vision and Pattern Recognition", "Signal Processing", "Information Systems"]}
EXPECT_C = {0: ["Cognitive psychology", "Linguistics", "Cognitive science", "Neuroscience"],          # nearest level-1 concepts, fixed before
            1: ["Clinical psychology", "Psychiatry", "Human–computer interaction", "Psychotherapist"],   # the per-community counts (RL-694)
            2: ["Developmental psychology", "Medical education", "Mathematics education", "Pedagogy"],
            3: ["Artificial intelligence", "Natural language processing", "Speech recognition", "Computer vision", "Machine learning"]}
dirs = {}
for d in glob.glob(ROOT + "/*/"):
    if os.path.exists(d + "spec.json"):
        j = json.load(open(d + "spec.json"))["job"]
        if j["approach"] == 1 and not (j.get("arm") or {}).get("swap"): dirs[j["seed"]] = d
def wm(seed):
    f = load_fit(dirs[seed]); assert f["result"]["converged"]; U, Z = load_UZ(dirs[seed])
    return U, M.weighted_memberships(U, Z, {r: tuple(v) for r, v in f["result"]["relations"].items()})
U, W = wm(SEED); F = ("article", "author")
SC = O + "stability.npz"
if os.path.exists(SC):
    z = np.load(SC); H = {x: z[x] for x in F}
else:                                                    # same computation as qualitative_lists_rl664.py, for articles and persons
    main0 = {x: W[x]["P"].argmax(1) for x in F}; keep = {x: np.zeros(len(U[x])) for x in F}; n = 0
    for s in sorted(set(dirs) - MINOR - {SEED}):
        _, W2 = wm(s); perm = M.match(W, W2, list(U)); n += 1
        for x in F: keep[x] += W2[x]["P"][:, perm].argmax(1) == main0[x]
    assert n == 94; H = {x: keep[x] / n for x in F}; np.savez_compressed(SC, **H)
old = np.load(RA + "strongest_lists_rl693/stability.npz")["article"]; assert np.array_equal(old, H["article"])
P = {x: W[x]["P"] for x in F}
core = {x: [np.where((P[x][:, k] >= .5) & (H[x] >= .8))[0] for k in range(K)] for x in F}

I = json.load(open(D.BUILD_A + "index.json"))
src = open("../corpus_statistics/subset_candidates.py").read(); ns = {}; exec(src[:src.index("GENERIC =")], ns)
TOP = ns["TOP"]; WC = json.load(open(O + "works_concepts.json")); AU = json.load(open(O + "authors.json"))
art_w = [WC["pmcid_to_work"][p] for p in I["articles"]]
lab = {}                                                 # (unit, scheme) -> (list of label sets, list of single labels or None)
t = [TOP[w]["topics"] for w in art_w]
lab["article", "topics"] = ([{x["subfield"]["name"] for x in ts} for ts in t], [TOP[w]["primary"]["subfield"]["name"] for w in art_w])
cs = [[c for c in WC["by_work"][w] if c["level"] == 1 and c["score"] >= .3] for w in art_w]
lab["article", "concepts"] = ([{c["name"] for c in x} for x in cs], [max(x, key=lambda c: c["score"])["name"] if x else None for x in cs])
pid = [p.split("openalex.org/")[1] if p.startswith("A:https://openalex.org/") else None for p in I["persons"]]
rec = [AU.get(p) if p else None for p in pid]
lab["author", "topics"] = ([{x["subfield"] for x in r["topics"]} if r else None for r in rec],
                           [max(r["topics"], key=lambda x: x["count"])["subfield"] if r and r["topics"] else None for r in rec])
lc = [[c for c in r["x_concepts"] if c["level"] == 1] if r else None for r in rec]
lab["author", "concepts"] = ([{c["name"] for c in x} if x is not None else None for x in lc],
                             [max(x, key=lambda c: c["score"])["name"] if x else None for x in lc])
works = np.array([(r or {}).get("works_count") or 0 for r in rec]); has = np.array([r is not None for r in rec])

def wilson(x, n, z=1.959964):
    if n == 0: return float("nan"), float("nan")
    p = x / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h
def newcombe(x1, n1, x2, n2):
    p1, p2 = x1 / n1, x2 / n2; l1, u1 = wilson(x1, n1); l2, u2 = wilson(x2, n2); d = p1 - p2
    return d, d - math.sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2), d + math.sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2)
def compare(sets, groups):
    """groups: list of K index arrays (entities with labels). Per community and label: x/n here, x/n in the other three, Newcombe."""
    labels = sorted(set().union(*[sets[i] for g in groups for i in g]))
    out = {}
    for k in range(K):
        n1 = len(groups[k]); rest = np.concatenate([groups[j] for j in range(K) if j != k]); n2 = len(rest)
        for s in labels:
            x1 = sum(s in sets[i] for i in groups[k]); x2 = sum(s in sets[i] for i in rest)
            d, lo, hi = newcombe(x1, n1, x2, n2)
            out[f"{k}|{s}"] = dict(x=x1, n=n1, x_rest=x2, n_rest=n2, diff=d, lo=lo, hi=hi, shared=x1 >= 5, flagged=x1 >= 5 and lo > 0)
    return out
def cramer(lbl, comm, nperm=1000):
    cats = sorted(set(lbl)); ci = {c: i for i, c in enumerate(cats)}; li = np.array([ci[c] for c in lbl]); comm = np.asarray(comm)
    def v(cm):
        T = np.zeros((K, len(cats))); np.add.at(T, (cm, li), 1)
        E = T.sum(1, keepdims=True) * T.sum(0, keepdims=True) / T.sum(); chi = ((T - E) ** 2 / np.where(E > 0, E, 1)).sum()
        return math.sqrt(chi / (T.sum() * (min(K, len(cats)) - 1)))
    obs = v(comm); null = np.array([v(rng.permutation(comm)) for _ in range(nperm)])
    return dict(V=obs, null_mean=float(null.mean()), null_95=float(np.percentile(null, 95)), p=float((1 + (null >= obs).sum()) / (nperm + 1)),
                n=len(lbl), categories=len(cats))
R = dict(core_sizes={x: [len(g) for g in core[x]] for x in F})
for sch in ("topics", "concepts"):
    sets, single = lab["article", sch]
    R[f"m1|article|{sch}"] = compare(sets, core["article"])
    idx = np.concatenate(core["article"]); comm = np.concatenate([[k] * len(g) for k, g in enumerate(core["article"])])
    ok = np.array([single[i] is not None for i in idx]); R[f"m4|article|{sch}"] = cramer([single[i] for i in idx[ok]], comm[ok])
    for split, cond in (("works>=10", works >= 10), ("works<10", works < 10)):
        g = [np.array([i for i in core["author"][k] if has[i] and cond[i] and lab["author", sch][0][i] is not None], int) for k in range(K)]
        R[f"m3|author {split}|{sch}"] = compare(lab["author", sch][0], g)
        R[f"m3|author {split}|{sch}|sizes"] = [len(x) for x in g]
        idx = np.concatenate(g); comm = np.concatenate([[k] * len(x) for k, x in enumerate(g)])
        ok = np.array([lab["author", sch][1][i] is not None for i in idx], bool)
        R[f"m4|author {split}|{sch}"] = cramer([lab["author", sch][1][i] for i in idx[ok]], comm[ok])
# measure 2: weighted, all articles, topics
sets = lab["article", "topics"][0]; labels = sorted(set().union(*sets)); X = np.array([[s in st for s in labels] for st in sets], float)
Pa = P["article"]
def wdiff(ix):
    p, x = Pa[ix], X[ix]
    return (p.T @ x) / p.sum(0)[:, None] - ((1 - p).T @ x) / (1 - p).sum(0)[:, None]
obs = wdiff(np.arange(len(X))); boot = np.array([wdiff(rng.integers(0, len(X), len(X))) for _ in range(2000)])
lo, hi = np.percentile(boot, 2.5, axis=0), np.percentile(boot, 97.5, axis=0)
R["m2|article|topics"] = {f"{k}|{s}": dict(diff=float(obs[k, j]), lo=float(lo[k, j]), hi=float(hi[k, j]),
                          weighted_share=float((Pa[:, k] @ X[:, j]) / Pa[:, k].sum())) for k in range(K) for j, s in enumerate(labels)}
tsets = [{x["name"] for x in ts} for ts in t]; R["m1|article|topic-level"] = compare(tsets, core["article"])     # descriptive: topic names
json.dump(R, open(O + "patterns_rl694.json", "w"), indent=0, default=float)

# report
pc = lambda v: f"{100 * v:+.0f}"
L = ["# OpenAlex subfields and concepts per community (RL-694)", "", f"Core sizes (articles / persons): {R['core_sizes']}", ""]
L += ["## Expectations (measure 1 core articles; measure 3 core persons with >= 10 works; measure 2 weighted)", "",
      "| Community | Subfield | M1 here | M1 rest | M1 diff [95 %] | verdict | M3 diff [95 %] (here x/n) | M2 diff [95 %] |", "|---|---|---|---|---|---|---|---|"]
verdict = lambda r: "met" if r["lo"] > 0 else ("expected direction" if r["diff"] > 0 else "not met")
for k in range(K):
    for s in EXPECT[k]:
        a = R["m1|article|topics"].get(f"{k}|{s}"); b = R["m3|author works>=10|topics"].get(f"{k}|{s}"); c = R["m2|article|topics"].get(f"{k}|{s}")
        L.append(f"| {k} | {s} | " + (f"{a['x']}/{a['n']} | {a['x_rest']}/{a['n_rest']} | {pc(a['diff'])} [{pc(a['lo'])}, {pc(a['hi'])}] | {verdict(a)} | " if a else "absent | | | not met | ")
                 + (f"{pc(b['diff'])} [{pc(b['lo'])}, {pc(b['hi'])}] ({b['x']}/{b['n']}) | " if b else "absent | ")
                 + (f"{pc(c['diff'])} [{pc(c['lo'])}, {pc(c['hi'])}] |" if c else "absent |"))
L += ["", "## Concepts check (level 1, nearest names; M1 core articles, M3 core persons >= 10 works)", "",
      "| Community | Concept | M1 here | M1 diff [95 %] | M3 diff [95 %] (here x/n) |", "|---|---|---|---|---|"]
for k in range(K):
    for s in EXPECT_C[k]:
        a = R["m1|article|concepts"].get(f"{k}|{s}"); b = R["m3|author works>=10|concepts"].get(f"{k}|{s}")
        L.append(f"| {k} | {s} | " + (f"{a['x']}/{a['n']} | {pc(a['diff'])} [{pc(a['lo'])}, {pc(a['hi'])}] | " if a else "absent | | ")
                 + (f"{pc(b['diff'])} [{pc(b['lo'])}, {pc(b['hi'])}] ({b['x']}/{b['n']}) |" if b else "absent |"))
L += ["", "## Measure 4: Cramér's V (community × single label), core entities", "", "| Unit | Scheme | n | categories | V | null mean | null 95th | p |", "|---|---|---|---|---|---|---|---|"]
for key in [k for k in R if k.startswith("m4|")]:
    _, u, s = key.split("|"); r = R[key]
    L.append(f"| {u} | {s} | {r['n']} | {r['categories']} | {r['V']:.3f} | {r['null_mean']:.3f} | {r['null_95']:.3f} | {r['p']:.3f} |")
for key in ("m1|article|topics", "m3|author works>=10|topics", "m3|author works<10|topics", "m1|article|concepts", "m3|author works>=10|concepts"):
    L += ["", f"## Flagged ({key}): shared (>= 5 here) and interval above 0, by difference", ""]
    for k in range(K):
        fl = sorted([(v["diff"], s.split("|", 1)[1], v) for s, v in R[key].items() if s.startswith(f"{k}|") and v["flagged"]], key=lambda z: -z[0])
        L.append(f"- **c{k}** ({len(fl)}): " + "; ".join(f"{s} {v['x']}/{v['n']} {pc(v['diff'])} [{pc(v['lo'])}, {pc(v['hi'])}]" for _, s, v in fl))
L += ["", "## Flagged comparisons against chance (2.5 % one-sided per comparison)", ""]
for key in [k for k in R if k.startswith(("m1|", "m3|")) and not k.endswith("sizes")]:
    sh = sum(v["shared"] for v in R[key].values()); fl = sum(v["flagged"] for v in R[key].values())
    L.append(f"- {key}: shared comparisons {sh}, flagged {fl}, expected by chance {0.025 * sh:.1f}")
L += ["", "## Topic level (descriptive): the 8 OpenAlex topics with the largest positive difference, core articles, shared", ""]
for k in range(K):
    fl = sorted([(v["diff"], s.split("|", 1)[1], v) for s, v in R["m1|article|topic-level"].items() if s.startswith(f"{k}|") and v["shared"]], key=lambda z: -z[0])[:8]
    L.append(f"- **c{k}**: " + "; ".join(f"{s} {v['x']}/{v['n']} {pc(v['diff'])} [{pc(v['lo'])}, {pc(v['hi'])}]" for _, s, v in fl))
open(O + "patterns_rl694.md", "w").write("\n".join(L) + "\n"); print("\n".join(L))
