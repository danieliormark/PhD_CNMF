# The two shuffled lists for the qualitative analysis (protocol study_1A_results/qualitative_analysis/protocol.md, approved by the
# owner 2026-12-15; RL-664). Reported fit of approach 1 (seed 97). Per community: 30 parent hyperedges (>= 6 words), 10 longer child
# hyperedges with an LLM term (>= 3 words), 20 article titles. Rule: membership share >= 0.5; same main community in >= 80 % of the
# other dominant-mode fits; ranked by loading; one hyperedge per article; no repetition between children and parents.
# The communities stay hidden: they are written ONLY to the key file on RDS, and nothing about them is printed.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/qualitative_lists_rl664.py OUT_DIR KEY_FILE
import os, sys, json, glob, csv, collections
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, scipy.sparse as sp
import chunk12v3 as B
from fit import data as D, measures as M
from fit.aggregate import load_fit, load_UZ
ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4"; LCS = "/mnt/hum01-rds/Basov/p91688di/llm_corpus_staging/"
MINOR = {11, 31, 72, 79, 89}; SEED = 97; K = 4; RNG = 658; N = dict(parent=30, child=10, article=20)
out_dir, key_file = sys.argv[1:3]; os.makedirs(out_dir, exist_ok=True); os.makedirs(os.path.dirname(key_file), exist_ok=True)
assert not os.path.exists(key_file), "key exists: lists were drawn already"
dirs = {}
for d in glob.glob(ROOT + "/*/"):
    if os.path.exists(d + "spec.json"):
        j = json.load(open(d + "spec.json"))["job"]
        if j["approach"] == 1 and not (j.get("arm") or {}).get("swap"): dirs[j["seed"]] = d
assert len(dirs) == 100
def wm(seed):
    f = load_fit(dirs[seed]); assert f["result"]["converged"]; U, Z = load_UZ(dirs[seed])
    return U, M.weighted_memberships(U, Z, {r: tuple(v) for r, v in f["result"]["relations"].items()})
U, W = wm(SEED); F = ("parent", "child", "article"); main0 = {x: W[x]["P"].argmax(1) for x in F}
keep = {x: np.zeros(len(U[x])) for x in F}; n = 0
for s in sorted(set(dirs) - MINOR - {SEED}):
    _, W2 = wm(s); perm = M.match(W, W2, list(U)); n += 1
    for x in F: keep[x] += W2[x]["P"][:, perm].argmax(1) == main0[x]
assert n == 94; H = {x: keep[x] / n for x in F}

b = D.BUILD_A; I = json.load(open(b + "index.json")); A, CH, PA = I["articles"], I["children"], I["parents"]
ai = {a: i for i, a in enumerate(A)}; ci = {c: i for i, c in enumerate(CH)}; pi = {p: i for i, p in enumerate(PA)}
recs = B.load_records(set(A)); units = B.semantic_units(recs, {}); sid = {r["uid"]: r["sid"] for r in recs}
rec = {r["uid"]: r for r in recs}
def show(kids, uid):
    """The child hyperedges of one occurrence, words and children in the order of the text (positions from the parser)."""
    r, pos = rec[uid], {}
    for c in [c for p in r["parents"] for c in p["children"]] + r["cousins"]:
        for a in c["atoms"]:
            q = [z[2] for z in a["src"] if z[2] is not None]
            for t in B.clean_atoms([a], r["pmcid"]): pos[t] = min([pos.get(t, 10**6)] + q)
    K_ = sorted(([(pos.get(t, 10**6), t) for t in s] for s in kids), key=min)
    return " · ".join(" ".join(t.split("/")[0].replace("_", " ") for _, t in sorted(k)) for k in K_)
# occurrences in text order: (article, sentence, hyperedge words)
occP, occC = collections.defaultdict(list), collections.defaultdict(list); pset = {}
for u in units:
    a = ai[u["pmcid"]]
    for pk, kids in u["parents"]:
        pset[pi[pk]] = frozenset().union(*kids); occP[pi[pk]].append((a, sid[u["uid"]], kids, u["uid"]))
        for s in kids: occC[ci[B.content_key(s)]].append((a, sid[u["uid"]], [s], u["uid"]))
    for s, _ in u["cousins"]: occC[ci[B.content_key(s)]].append((a, sid[u["uid"]], [s], u["uid"]))
cset = [frozenset(I["child_atoms"][c]) for c in CH]
arts = {"parent": [{o[0] for o in occP[i]} for i in range(len(PA))], "child": [{o[0] for o in occC[i]} for i in range(len(CH))]}
base = {"parent": np.array([len(pset[i]) >= 6 for i in range(len(PA))]),
        "child": np.array([len(s) >= 3 and any(a.endswith("/C/focal") for a in s) for s in cset]), "article": np.ones(len(A), bool)}
key = []
for k in range(K):
    order = {}
    for x in F:
        ok = base[x] & (W[x]["P"][:, k] >= .5) & (H[x] >= .8); o = np.argsort(-U[x][:, k], kind="stable"); order[x] = o[ok[o]]
    C = []
    for i in order["child"]:
        if len(C) == N["child"]: break
        small = [j for j in C if cset[j] < cset[i]]                      # the longer one is kept
        rest = [j for j in C if j not in small]
        if any(cset[i] < cset[j] for j in rest) or any(arts["child"][i] & arts["child"][j] for j in rest): continue
        C = rest + [i]
    used = set().union(*[arts["child"][i] for i in C]); P = []
    for i in order["parent"]:
        if len(P) == N["parent"]: break
        if arts["parent"][i] & used or any(cset[j] <= pset[i] for j in C): continue
        P.append(i); used |= arts["parent"][i]
    T = list(order["article"][:N["article"]])
    assert (len(P), len(C), len(T)) == (30, 10, 20), "a set is too small: report, do not relax"
    for x, g in (("parent", P), ("child", C), ("article", T)):
        for i in g:
            e = dict(community=k, set={"parent": "A", "child": "C", "article": "T"}[x], index=int(i), share=float(W[x]["P"][i, k]), loading=float(U[x][i, k]), stability=float(H[x][i]))
            if x == "article": e["pmcid"] = A[i]
            else:
                occ = (occP if x == "parent" else occC)[i]; a = max({o[0] for o in occ}, key=lambda z: U["article"][z, k])
                o = next(o for o in occ if o[0] == a); e.update(pmcid=A[a], sid=o[1], hyperedge=show(o[2], o[3]), n_articles=len(arts[x][i]))
            key.append(e)
# source sentence with the sentence before and after, original wording (P2 blocks)
need = {e["pmcid"] for e in key if e["set"] != "T"}; ctx = {}
want = {e["sid"]: e for e in key if e["set"] != "T"}
txt = {r["sid"]: r["text"] for r in recs}
for fn in ("focal_extractions_v2.jsonl", "gap_stage/llm_corpus_staging/focal_extractions_v2.jsonl", "inc_run/p2_current_additions.jsonl", "inc_run/p2_new.jsonl"):
  for l in open(LCS + fn, encoding="utf-8"):
    p = l[11:l.index('"', 11)]
    if p in need:
        for bl in json.loads(l)["blocks"]:
            s = bl["sentences"]
            for q in range(len(s)):
                if s[q]["sid"] in want and s[q]["sid"] not in ctx and s[q]["focal"]: ctx[s[q]["sid"]] = (s[q - 1]["text"] if q else "", s[q]["text"], s[q + 1]["text"] if q + 1 < len(s) else "")
titles = json.load(open("fit/results/descriptives/titles.json"))["titles"]; nc = 0
for e in key:
    if e["set"] == "T": e["title"] = titles[e["pmcid"]]
    else:
        if e["sid"] not in ctx: nc += 1
        e["before"], e["sentence"], e["after"] = ctx.get(e["sid"], ("", txt[e["sid"]], ""))
rng = np.random.default_rng(RNG); X = [e for e in key if e["set"] != "T"]; Y = [e for e in key if e["set"] == "T"]
X = [X[i] for i in rng.permutation(len(X))]; Y = [Y[i] for i in rng.permutation(len(Y))]
for i, e in enumerate(X, 1): e["id"] = f"E{i:03d}"
for i, e in enumerate(Y, 1): e["id"] = f"T{i:02d}"
with open(key_file, "w") as f: json.dump(dict(warning="KEY: holds the community of every item. Do not open before the traits are frozen (protocol 4a, step 8).", seed=SEED, rng=RNG, items=X + Y), f, indent=1, ensure_ascii=False)
os.chmod(key_file, 0o400)
for name, L, cols in (("excerpts", X, ["id", "hyperedge", "before", "sentence", "after"]), ("titles", Y, ["id", "title"])):
    with open(os.path.join(out_dir, name + ".csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, cols, extrasaction="ignore"); w.writeheader(); w.writerows(L)
pm = collections.Counter(e["pmcid"] for e in X)
print("excerpts", len(X), "titles", len(Y), "| distinct articles behind the excerpts", len(pm), "| articles with excerpts in more than one community", sum(v > 1 for v in pm.values()),
      "| same sentence twice", len(X) - len({e["sid"] for e in X}), "| titles whose article also gives an excerpt", sum(e["pmcid"] in pm for e in Y), "| distinct titles", len({e["title"] for e in Y}))
diff = sum(len(set(e["sentence"].lower().split()) & set(txt[e["sid"]].lower().replace("_", "-").split())) < .5 * len(set(txt[e["sid"]].split())) for e in X)
print("original wording shares fewer than half of the words with the parsed text", diff, "| no context found", nc, "| no sentence before", sum(not e["before"] for e in X), "| no sentence after", sum(not e["after"] for e in X), "| lowest stability", round(min(e["stability"] for e in key), 2))
