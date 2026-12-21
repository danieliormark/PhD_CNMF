"""RL-693: per community, the strongest longer hyperedges (parents >= 6 words, children >= 3 words) and the strongest articles' titles,
as ranked lists without sentences. Owner 2026-12-18: "a separate file/set of files where instead of sentenses of community I could see longer
hyperedges parental and child with the highest loadings/membership shares for this community and same for article titles".
Same fit and same rule as the qualitative lists (qualitative_lists_rl664.py, protocol §3): reported fit of approach 1 (seed 97); membership
share in k >= 0.5; k the main community in >= 80 % of the other 94 dominant-mode fits; ranked by loading. Not applied here (unlike the lists):
one hyperedge per article, the LLM-term condition for children, and the no-repetition rule. Arranges existing quantities; no new measure.
Stability per entity is cached on RDS (strongest_lists_rl693/stability.npz) after the first run.
Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/strongest_lists_rl693.py [N]   -> ../../study_1A_results/qualitative_analysis/strongest_community_{k}.md"""
import os, sys, json, glob, collections
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import chunk12v3 as B
from fit import data as D, measures as M
from fit.aggregate import load_fit, load_UZ
ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4"; RA = ROOT + "/_analysis/"
MINOR = {11, 31, 72, 79, 89}; SEED = 97; K = 4; NTOP = int(sys.argv[1]) if len(sys.argv) > 1 else 100
Q = "../../study_1A_results/qualitative_analysis/"; CACHE = RA + "strongest_lists_rl693/stability.npz"
dirs = {}
for d in glob.glob(ROOT + "/*/"):
    if os.path.exists(d + "spec.json"):
        j = json.load(open(d + "spec.json"))["job"]
        if j["approach"] == 1 and not (j.get("arm") or {}).get("swap"): dirs[j["seed"]] = d
assert len(dirs) == 100
def wm(seed):
    f = load_fit(dirs[seed]); assert f["result"]["converged"]; U, Z = load_UZ(dirs[seed])
    return U, M.weighted_memberships(U, Z, {r: tuple(v) for r, v in f["result"]["relations"].items()})
U, W = wm(SEED); F = ("parent", "child", "article")
if os.path.exists(CACHE):
    z = np.load(CACHE); H = {x: z[x] for x in F}
else:                                                   # identical computation to qualitative_lists_rl664.py
    main0 = {x: W[x]["P"].argmax(1) for x in F}; keep = {x: np.zeros(len(U[x])) for x in F}; n = 0
    for s in sorted(set(dirs) - MINOR - {SEED}):
        _, W2 = wm(s); perm = M.match(W, W2, list(U)); n += 1
        for x in F: keep[x] += W2[x]["P"][:, perm].argmax(1) == main0[x]
    assert n == 94; H = {x: keep[x] / n for x in F}
    os.makedirs(os.path.dirname(CACHE), exist_ok=True); np.savez_compressed(CACHE, **H)

b = D.BUILD_A; I = json.load(open(b + "index.json")); A, CH, PA = I["articles"], I["children"], I["parents"]
ai = {a: i for i, a in enumerate(A)}; ci = {c: i for i, c in enumerate(CH)}; pi = {p: i for i, p in enumerate(PA)}
recs = B.load_records(set(A)); units = B.semantic_units(recs, {}); rec = {r["uid"]: r for r in recs}
def show(kids, uid):
    """Words of one occurrence in text order (as in qualitative_lists_rl664.py)."""
    r, pos = rec[uid], {}
    for c in [c for p in r["parents"] for c in p["children"]] + r["cousins"]:
        for a in c["atoms"]:
            q = [z[2] for z in a["src"] if z[2] is not None]
            for t in B.clean_atoms([a], r["pmcid"]): pos[t] = min([pos.get(t, 10**6)] + q)
    K_ = sorted(([(pos.get(t, 10**6), t) for t in s] for s in kids), key=min)
    return " · ".join(" ".join(t.split("/")[0].replace("_", " ") for _, t in sorted(k)) for k in K_)
occP, occC = collections.defaultdict(list), collections.defaultdict(list); pset = {}
for u in units:
    a = ai[u["pmcid"]]
    for pk, kids in u["parents"]:
        pset[pi[pk]] = frozenset().union(*kids); occP[pi[pk]].append((a, kids, u["uid"]))
        for s in kids: occC[ci[B.content_key(s)]].append((a, [s], u["uid"]))
    for s, _ in u["cousins"]: occC[ci[B.content_key(s)]].append((a, [s], u["uid"]))
cset = [frozenset(I["child_atoms"][c]) for c in CH]
arts = {"parent": [{o[0] for o in occP[i]} for i in range(len(PA))], "child": [{o[0] for o in occC[i]} for i in range(len(CH))]}
llm = np.array([any(a.endswith("/C/focal") for a in s) for s in cset])
base = {"parent": np.array([len(pset[i]) >= 6 for i in range(len(PA))]), "child": np.array([len(s) >= 3 for s in cset]),
        "article": np.ones(len(A), bool)}
titles = json.load(open("fit/results/descriptives/titles.json"))["titles"]
key = json.load(open(RA + "qualitative_key_rl664/KEY_do_not_open.json"))["items"]
inread = {(e["set"], e["index"]): e["id"] for e in key}
esc = lambda s: s.replace("|", "\\|")
for k in range(K):
    L = [f"# Community {k} — strongest longer hyperedges and articles", "",
         f"**What this is.** Ranked lists for community {k} of the reported fit (approach 1, seed 97, Psychology data set, K = 4), without "
         "sentences. Companion to the reading file "
         f"[reading_community_{k}.md](reading_community_{k}.md). Same rule as the reading files (protocol §3): membership share in community "
         f"{k} of at least 0.5, community {k} the main community in at least 80 % of the other 94 fits of the dominant mode, ranked by loading. "
         "Ranking is by loading because membership share alone cannot rank: thousands of hyperedges and hundreds of articles have a share of "
         "0.99 or more.", "",
         "**Different from the reading files:** no limit of one hyperedge per article, children need not contain an LLM term, and a child "
         "may be part of a listed parent. So one article can contribute several rows; the *Article* column shows which.", "",
         "**Columns.** *Loading*: the hyperedge's (or article's) value in column "
         f"{k} of the factor matrix of its facet; only the order matters, values are not comparable between facets. *Share*: its membership "
         f"share in community {k} (weighted membership, 0–1). *Stable*: share of the other 94 fits in which community {k} is its main "
         "community. *Articles*: number of articles in which the hyperedge occurs. *Article*: the article shown (for hyperedges occurring "
         f"in several, the one with the highest loading in community {k}). *Reading file*: its ID if it is an item of the reading file. "
         "*LLM*: the child hyperedge contains an LLM name or general LLM term itself.", ""]
    for x, title in (("parent", "parent hyperedges, at least 6 words"), ("child", "child hyperedges, at least 3 words"), ("article", "article titles")):
        ok = base[x] & (W[x]["P"][:, k] >= .5) & (H[x] >= .8); o = np.argsort(-U[x][:, k], kind="stable"); o = o[ok[o]]
        top = o[:NTOP]; tn = {"parent": 1, "child": 2, "article": 3}[x]
        L += [f"## Table {tn}. The {len(top)} strongest {title}", "",
              f"Eligible under the rule: {int(ok.sum()):,}. " +
              ("" if x == "article" else f"Distinct articles behind these {len(top)}: "
               f"{len({max(arts[x][i], key=lambda z: U['article'][z, k]) for i in top})}."), ""]
        if x == "article":
            L += ["| Rank | Title | PMCID | Loading | Share | Stable | Reading file |", "|---|---|---|---|---|---|---|"]
            for r, i in enumerate(top, 1):
                L.append(f"| {r} | {esc(titles.get(A[i], ''))} | {A[i]} | {U[x][i, k]:.3g} | {W[x]['P'][i, k]:.2f} | {H[x][i]:.2f} | "
                         f"{inread.get(('T', int(i)), '')} |")
        else:
            L += ["| Rank | Hyperedge | Loading | Share | Stable | Articles |" + (" LLM |" if x == "child" else "") + " Article | Reading file |",
                  "|---|---|---|---|---|---|" + ("---|" if x == "child" else "") + "---|---|"]
            for r, i in enumerate(top, 1):
                occ = (occP if x == "parent" else occC)[i]; a = max(arts[x][i], key=lambda z: U["article"][z, k])
                ob = next(q for q in occ if q[0] == a)
                L.append(f"| {r} | {esc(show(ob[1], ob[2]))} | {U[x][i, k]:.3g} | {W[x]['P'][i, k]:.2f} | {H[x][i]:.2f} | {len(arts[x][i])} |"
                         + (f" {'yes' if llm[i] else ''} |" if x == "child" else "") + f" {A[a]} | {inread.get(({'parent': 'A', 'child': 'C'}[x], int(i)), '')} |")
        L.append("")
    open(Q + f"strongest_community_{k}.md", "w").write("\n".join(L))
    print(k, {x: int((base[x] & (W[x]["P"][:, k] >= .5) & (H[x] >= .8)).sum()) for x in F})
