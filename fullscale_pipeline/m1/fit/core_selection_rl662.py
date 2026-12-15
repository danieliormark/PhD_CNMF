# How to select the entities most strongly associated with each community (owner 2026-12-15: titles and hyperedges should
# come from those "closer to the centroid of each latent space"; RL-662). Saved fits only, no new fits. Prints NUMBERS only:
# no words, titles, journals or persons of any community are shown (the communities stay unopened).
# Compared rankings within community k: loading (column k of U; same order as Y = normalised U x community weight),
# contribution (membership x observed tie weight of the entity, stage-4 spec section 8), membership share p_ik.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/core_selection_rl662.py
import os, json, glob, collections
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, scipy.sparse as sp
import chunk12v3 as B
from fit import data as D, measures as M
from fit.aggregate import load_fit, load_UZ
ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4"; MINOR = {11, 31, 72, 79, 89}; SEED = 97
dirs = {}
for d in glob.glob(ROOT + "/*/"):
    if not os.path.exists(d + "spec.json"): continue
    j = json.load(open(d + "spec.json"))["job"]
    if j["approach"] == 1 and not j.get("arm", {}).get("swap"): dirs[j["seed"]] = d
print("approach-1 fits", len(dirs))
b = D.BUILD_A; I = json.load(open(b + "index.json")); A = I["articles"]; CH = I["children"]; P_ = I["parents"]
load = lambda n: sp.load_npz(b + n + ".npz").tocsr()
def wm(seed):
    f = load_fit(dirs[seed]); U, Z = load_UZ(dirs[seed])
    return f, U, M.weighted_memberships(U, Z, {r: tuple(v) for r, v in f["result"]["relations"].items()})
f, U, W = wm(SEED)
assert f["result"]["converged"]; K = 4
# observed tie weight per entity (all relational matrices of approach 1, each scaled to norm 1 as in the fit)
tw = {x: np.zeros(len(U[x])) for x in U}
for r in D.APPROACH[1]:
    fn, rf, cf, *_ = D.RELATIONS[r]; X = load(fn); X = X / np.sqrt(X.power(2).sum())
    if X.shape[0] == len(tw[rf]) and X.shape[1] == len(tw[cf]):
        tw[rf] += np.asarray(X.sum(1)).ravel(); tw[cf] += np.asarray(X.sum(0)).ravel()
    else: print("shape", r, X.shape)
recs = B.load_records(set(A)); units = B.semantic_units(recs, {})
ai = {a: i for i, a in enumerate(A)}; pi = {p: i for i, p in enumerate(P_)}
p_art = [set() for _ in P_]; p_words = np.zeros(len(P_))
for u in units:
    for pk, kids in u["parents"]:
        p_art[pi[pk]].add(ai[u["pmcid"]]); p_words[pi[pk]] = len(frozenset().union(*kids))
Xca = load("child_article"); Xca = Xca if Xca.shape[0] == len(CH) else Xca.T.tocsr()
c_art = [set(Xca.indices[Xca.indptr[i]:Xca.indptr[i + 1]]) for i in range(len(CH))]
at = [I["child_atoms"][c] for c in CH]; c_words = np.array([len(x) for x in at])
c_ok = (c_words >= 3) & np.array([any(a.endswith("/C/focal") for a in x) for x in at])
sent = collections.Counter(u["pmcid"] for u in units); a_sent = np.array([sent[a] for a in A])
kind = {"parent": (np.ones(len(P_), bool), p_art, p_words), "child": (c_ok, c_art, c_words), "article": (np.ones(len(A), bool), [{i} for i in range(len(A))], a_sent)}
def pick(score, ok, arts, n, used=()):
    out, seen = [], set(used)
    for i in np.argsort(-np.where(ok, score, -np.inf), kind="stable"):
        if not ok[i] or len(out) == n: break
        if arts[i] & seen: continue
        out.append(i); seen |= arts[i]
    return out, seen
N = {"parent": 30, "child": 10, "article": 20}
sel = {}
for x, (base, arts, size) in kind.items():
    P, Y = W[x]["P"], W[x]["Y"]; mx = P.max(1)
    print(f"\n== {x}: n {len(P)}, eligible type {base.sum()}; main share >=0.5: {np.mean(mx[base]>=.5):.2f}, >=0.9: {np.mean(mx[base]>=.9):.2f}, >=0.99: {np.mean(mx[base]>=.99):.2f}")
    for k in range(K):
        ok = base & (P[:, k] >= .5)
        s = {"loading": U[x][:, k], "contribution": P[:, k] * tw[x], "share": P[:, k]}
        L = {m: pick(v, ok, arts, N[x])[0] for m, v in s.items()}
        ties99 = int((base & (P[:, k] >= .99)).sum())
        ml = np.median(U[x][ok, k]); out = f" k{k} eligible {ok.sum()} (share>=.99: {ties99})"
        for m in s:
            g = L[m]; out += f" | {m}: median share {np.median(P[g,k]):.2f}, loading/median {np.median(U[x][g,k])/ml:.1f}, size {np.median(size[g]):.0f}"
        print(out + f" | size eligible {np.median(size[ok]):.0f} | overlap loading&contribution {len(set(L['loading'])&set(L['contribution']))}/{N[x]}")
        sel[x, k] = L
print("\n== articles behind the selections (loading)")
for k in range(K):
    a20 = set(sel["article", k]["loading"]); okA = W["article"]["P"][:, k] >= .5
    s = {x: U[x][:, k] for x in kind}; ok = {x: kind[x][0] & (W[x]["P"][:, k] >= .5) for x in kind}
    par = sel["parent", k]["loading"]; pa = set().union(*[p_art[i] for i in par]); r = np.empty(len(A)); r[np.argsort(-s["article"])] = np.arange(1, len(A) + 1)
    # joint: titles first, or excerpts first, all disjoint
    t, seen = pick(s["article"], ok["article"], kind["article"][1], 20); p, seen = pick(s["parent"], ok["parent"], p_art, 30, seen); c, seen = pick(s["child"], ok["child"], c_art, 10, seen)
    p2, se2 = pick(s["parent"], ok["parent"], p_art, 30); c2, se2 = pick(s["child"], ok["child"], c_art, 10, se2); t2, se2 = pick(s["article"], ok["article"], kind["article"][1], 20, se2)
    md = lambda x, g: np.median(s[x][g])
    print(f" k{k}: articles with share>=.5 {okA.sum()}; of the 20 strongest articles {len(a20&pa)} also supply one of the 30 parents; median rank of parents' articles {np.median([r[list(p_art[i])].min() for i in par]):.0f};"
          f" loading kept if disjoint, titles first: parents {md('parent',p)/md('parent',par):.2f}, children {md('child',c)/md('child',sel['child',k]['loading']):.2f};"
          f" excerpts first: titles {md('article',t2)/md('article',sel['article',k]['loading']):.2f}, children {md('child',c2)/md('child',sel['child',k]['loading']):.2f}; n {len(t)},{len(p)},{len(c)}")
    sel["joint", k] = {"article": t, "parent": p, "child": c}
print("\n== stability in the other fits of the dominant mode")
rng = np.random.default_rng(658); keep = {x: np.zeros(len(U[x])) for x in kind}; intop = {(x, k): 0. for x in kind for k in range(K)}; n = 0
main0 = {x: W[x]["P"].argmax(1) for x in kind}
for sd in sorted(dirs):
    if sd in MINOR or sd == SEED: continue
    _, U2, W2 = wm(sd); n += 1
    perm = M.match(W, W2, list(U)); perm = np.asarray(perm[0] if isinstance(perm, tuple) else perm)
    for x in kind: keep[x] += W2[x]["P"][:, perm].argmax(1) == main0[x]
print("fits", n)
for x, (base, arts, size) in kind.items():
    for k in range(K):
        ok = np.nonzero(base & (W[x]["P"][:, k] >= .5))[0]; h = keep[x] / n
        q = {m: h[sel[x, k][m]].mean() for m in ("loading", "contribution", "share")}
        print(f" {x} k{k}: mean share of fits with the same main community: eligible {h[ok].mean():.2f}; " + ", ".join(f"{m} {v:.2f}" for m, v in q.items()) + f"; joint {h[sel['joint',k][x]].mean():.2f} (min {h[sel['joint',k][x]].min():.2f})")
print("\n== variants: draw children first, then parents (disjoint), titles independent; minimum words; stability filter")
H = {x: keep[x] / n for x in kind}
for mp, mc, hs in ((1, 3, 0), (1, 3, .5), (1, 3, .8), (6, 3, .8), (6, 4, .8), (9, 4, .8), (9, 5, .8)):
    print(f" -- parent >= {mp} words, child >= {mc} words, same main community in >= {hs:.0%} of the other dominant-mode fits")
    for k in range(K):
        ok = {x: kind[x][0] & (W[x]["P"][:, k] >= .5) & (H[x] >= hs) for x in kind}; ok["parent"] &= p_words >= mp; ok["child"] &= c_words >= mc
        c, seen = pick(U["child"][:, k], ok["child"], c_art, 10); p, seen = pick(U["parent"][:, k], ok["parent"], p_art, 30, seen); t, _ = pick(U["article"][:, k], ok["article"], kind["article"][1], 20)
        pa = set().union(*[p_art[i] for i in p], *[c_art[i] for i in c])
        rk = lambda x, g: np.median([(U[x][kind[x][0] & (W[x]["P"][:, k] >= .5), k] > U[x][i, k]).mean() for i in g]) * 100
        md = lambda x, g: np.median(U[x][g, k]); s0 = lambda x: md(x, sel[x, k]["loading"])
        print(f"  k{k}: n {len(p)}/{len(c)}/{len(t)} eligible {ok['parent'].sum()}/{ok['child'].sum()}/{ok['article'].sum()} | loading kept parents {md('parent',p)/s0('parent'):.2f} children {md('child',c)/s0('child'):.2f} titles {md('article',t)/s0('article'):.2f}"
              f" | median place from top (% of eligible) {rk('parent',p):.1f}/{rk('child',c):.1f}/{rk('article',t):.1f}"
              f" | words {np.median(p_words[p]):.0f}/{np.median(c_words[c]):.0f} | stability {H['parent'][p].mean():.2f}/{H['child'][c].mean():.2f}/{H['article'][t].mean():.2f}"
              f" | articles per child median {np.median([len(c_art[i]) for i in c]):.0f} max {max(len(c_art[i]) for i in c)} | titles whose article also gives an excerpt {len(set(t)&pa)} | LLM sentences of title articles {np.median(a_sent[t]):.0f}")
print("articles by sentences with an LLM term: share of all sentences held by the 80 strongest articles:", round(a_sent[[i for k in range(K) for i in sel['article',k]['loading']]].sum()/a_sent.sum(),3))
from scipy.stats import spearmanr
for k in range(K):
    o = W["article"]["P"][:, k] >= .5; print(f" k{k} rank correlation article loading with number of LLM sentences {spearmanr(U['article'][o,k], a_sent[o])[0]:.2f}; parent loading with words {spearmanr(U['parent'][W['parent']['P'][:,k]>=.5,k], p_words[W['parent']['P'][:,k]>=.5])[0]:.2f}")
# ---- RL-663 (owner 2026-12-15): longer child hyperedges should not be members of the (longer) parents; loading vs share
print("\n== RL-663: children inside parents; loading against share")
ci = {c: i for i, c in enumerate(CH)}
c_par = [set() for _ in CH]; c_cous = np.zeros(len(CH), bool); p_kid = [set() for _ in P_]; p_at = [frozenset() for _ in P_]
for u in units:
    for pk, kids in u["parents"]:
        a = frozenset().union(*kids); p_at[pi[pk]] = a
# nested membership from the build's own matrix (a first version matched keys by text and found none: wrong)
Xn = load("raw_parent_child_nested"); Xn = Xn if Xn.shape[0] == len(CH) else Xn.T.tocsr(); Xc = load("raw_parent_child_cousin"); Xc = Xc if Xc.shape[0] == len(CH) else Xc.T.tocsr()
for X_ in (Xn, Xc): X_.eliminate_zeros()
c_par = [set(Xn.indices[Xn.indptr[i]:Xn.indptr[i + 1]]) for i in range(len(CH))]; c_cous = np.diff(Xc.indptr) > 0
miss_ = sum(not (frozenset(at[j]) <= p_at[i]) for j in np.nonzero(c_ok)[0][:3000] for i in c_par[j]); print("check: nested child whose words are not all in its parent (first 3,000 children)", miss_)
np_ = np.array([len(x) for x in c_par]); lng = np.array([any(p_words[i] >= 6 for i in x) for x in c_par])
same = np.array([any(p_words[i] == c_words[j] for i in c_par[j]) for j in range(len(CH))])
print(f"longer children with an LLM term {c_ok.sum()}: only as cousin {((np_==0)&c_cous)[c_ok].mean():.3f}; in at least one parent {np.mean(np_[c_ok]>0):.3f}; in a parent of >= 6 words {lng[c_ok].mean():.3f}; only in shorter parents {((np_>0)&~lng)[c_ok].sum()}; some parent has no other word {same[c_ok].mean():.3f}")
cs = [frozenset(x) for x in at]
for k in range(K):
    ok = {x: kind[x][0] & (W[x]["P"][:, k] >= .5) & (H[x] >= .8) for x in kind}; ok["parent"] &= p_words >= 6
    c, seen = pick(U["child"][:, k], ok["child"], c_art, 10); p, _ = pick(U["parent"][:, k], ok["parent"], p_art, 30, seen)
    key_in = sum(bool(c_par[j] & set(p)) for j in c); word_in = sum(any(cs[j] <= p_at[i] for i in p) for j in c); cc = sum(any(cs[j] < cs[l] for l in c) for j in c)
    # without the rule that parents come from other articles than the children
    p0, _ = pick(U["parent"][:, k], ok["parent"], p_art, 30); key0 = sum(bool(c_par[j] & set(p0)) for j in c); w0 = sum(any(cs[j] <= p_at[i] for i in p0) for j in c)
    # word rule: no selected child whose words all occur in a selected parent (parents first or children first)
    bad = lambda i: any(cs[j] <= p_at[i] for j in c)
    ok2 = ok["parent"] & ~np.array([bool(ok["parent"][i]) and bad(i) for i in range(len(P_))]); p2, _ = pick(U["parent"][:, k], ok2, p_art, 30, seen)
    ok3 = ok["child"] & ~lng; c3, _ = pick(U["child"][:, k], ok3, c_art, 10)
    md = lambda x, g: np.median(U[x][g, k]) if len(g) else np.nan
    print(f" k{k}: selected children that are members of a selected parent {key_in}/10 (without separate articles {key0}); all words inside a selected parent {word_in}/10 (without separate articles {w0}); inside another selected child {cc};"
          f" word rule: parents n {len(p2)}, loading kept {md('parent',p2)/md('parent',p):.2f}; children only in parents < 6 words: eligible {ok3.sum()}, loading kept {md('child',c3)/md('child',c):.2f}; median words {np.median(c_words[c]):.0f} vs {np.median(c_words[c3]) if c3 else 0:.0f}")
for x in kind:
    print(x, "community weights", np.round(W[x]["w"] / W[x]["w"].sum(), 3))
    for k in range(K):
        g = kind[x][0] & (W[x]["P"][:, k] >= .99); un = U[x][:, k] / np.linalg.norm(U[x][:, k]); e = kind[x][0] & (W[x]["P"][:, k] >= .5)
        print(f"  k{k}: share >= .99 n {g.sum()}: normalised loading p10 {np.percentile(un[g],10):.2e} p90 {np.percentile(un[g],90):.2e} max {un[g].max():.2e} ratio p90/p10 {np.percentile(un[g],90)/np.percentile(un[g],10):.0f}; rank correlation share-loading among eligible {spearmanr(W[x]['P'][e,k],un[e])[0]:.2f}")
