"""RL-722: OpenAlex analyses repeated with each dominant-mode fit as the reported fit; ranges over fits replace the article-resampling
intervals (owner 2026-12-20, RL-721/722: "I agree to use other seeds of this mode as certainty measures"; "I approve the changes you
proposed"; position alpha reported without the sampling-noise correction).
For every one of the 95 dominant-mode fits s of approach 1 (communities aligned to seed 97 by Hungarian matching on weighted columns,
M.match, as for stability RL-693/714), treat s as the reported fit and repeat every step:
  1  Memberships P_s (weighted membership); main community, highest share, second community from P_s.
  2  Stability H_s = share of the other 94 dominant-mode fits whose main community equals fit s's (labels in the seed-97 frame);
     alternative main community = the most frequent other main community among those 94.
  3  Article sets as in Table 2 of the CA note: stable (highest share >= 0.5, H_s >= 0.8), unstable (>= 0.5, H_s < 0.8), no clear (< 0.5);
     certain main topic = OpenAlex primary-topic score >= 0.5.
  4  Quantities (same definitions as the scripts named):
     section 5 (RL-705/709): tau(topic | main community), tau(main community | topic), dimension-1 share of total inertia (NSCA, simple CA),
       on the stable x certain table over the primary topics present in it;
     section 6 (RL-711): per pair NSCA tau, simple CA total inertia, shuffle p (NPERM shuffles of the main community within the pair, BH
       over the six pairs), and the topic differences (pp) of the topics listed for seed 97;
     section 9 (RL-713, theta 0.5): tests A, B, D (statistics, shuffle p with NPERM shuffles, BH over {A, B, D}); differences (pp) of
       Tables 13 and 14; runner-up categories fixed as in seed 97;
     section 10 (RL-714): NSCA tau stable / unstable with chance level; unstable minus stable topic shares (Table 17); stable and unstable
       rows placed on the seed-97 CA maps (seed-97 topic coordinates and c_t; topics outside the 87 dropped; Table 18); position alpha
       WITHOUT the sampling-noise correction, groups (main, second) and (main, alternative) with >= 20 articles, pooled weighted by
       articles, reference = profile of all stable articles of fit s (Table 19).
Yardstick: the value for seed 97 and the 2.5-97.5 % range (and min-max) over the other 94 fits. Minor-mode fits are not used: the article
sets are defined by stability within the dominant mode, which has no counterpart for a fit of another solution.
Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/openalex_seed_ranges_rl722.py
  -> RDS _analysis/openalex_rl722/seed_ranges_rl722.{json,md} (+ aligned_article_P.npz cache)"""
import os, json, glob, itertools, time
os.environ.setdefault("OMP_NUM_THREADS", "1")
from collections import Counter
import numpy as np
from fit import data as D, measures as M
from fit.aggregate import load_fit, load_UZ
ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4"; RA = ROOT + "/_analysis/"; O = RA + "openalex_rl722/"; os.makedirs(O, exist_ok=True)
SEED = 97; K = 4; GATE = 0.8; MINN = 20; NPERM = 2000; MINOR = {11, 31, 72, 79, 89}; rng = np.random.default_rng(7221)
t0 = time.time()

dirs = {}
for d in glob.glob(ROOT + "/*/"):
    if os.path.exists(d + "spec.json"):
        j = json.load(open(d + "spec.json"))["job"]
        if j["approach"] == 1 and not (j.get("arm") or {}).get("swap"): dirs[j["seed"]] = d
assert len(dirs) == 100
DOM = sorted(set(dirs) - MINOR); assert len(DOM) == 95 and SEED in DOM; I97 = DOM.index(SEED)
def wm(seed):
    f = load_fit(dirs[seed]); assert f["result"]["converged"]; U, Z = load_UZ(dirs[seed])
    return U, M.weighted_memberships(U, Z, {r: tuple(v) for r, v in f["result"]["relations"].items()})
CACHE = O + "aligned_article_P.npz"
if os.path.exists(CACHE):
    z = np.load(CACHE); PS = z["P"]; assert z["seeds"].tolist() == DOM
else:
    U0, W0 = wm(SEED); PS = []
    for s in DOM:
        if s == SEED: PS.append(W0["article"]["P"]); continue
        _, W2 = wm(s); perm = M.match(W0, W2, list(U0)); PS.append(W2["article"]["P"][:, perm])
    PS = np.array(PS); np.savez_compressed(CACHE, P=PS, seeds=np.array(DOM))
MAIN = PS.argmax(2); NA = PS.shape[1]; ar = np.arange(NA)
H97 = np.load(RA + "openalex_rl694/stability.npz")["article"]
print("aligned memberships", PS.shape, f"{time.time() - t0:.0f} s")

# OpenAlex data (as in RL-705/713/714)
I = json.load(open(D.BUILD_A + "index.json"))
src = open("../corpus_statistics/subset_candidates.py").read(); ns = {}; exec(src[:src.index("GENERIC =")], ns); TOP = ns["TOP"]
WC = json.load(open(RA + "openalex_rl694/works_concepts.json")); art_w = [WC["pmcid_to_work"][p] for p in I["articles"]]
rec = [TOP[w] for w in art_w]; prim = np.array([r["primary"]["name"] for r in rec])
pscore = np.array([r["primary"]["score"] for r in rec]); certain = pscore >= 0.5; unc = ~certain
def cat_of(r, t):
    if t is None: return "no runner-up"
    if t["subfield"]["id"] == r["primary"]["subfield"]["id"]: return "same subfield"
    if t["field"]["id"] == r["primary"]["field"]["id"]: return "same field, other subfield"
    return t["field"]["name"]
raw_cat = np.array([cat_of(r, r["topics"][1] if len(r["topics"]) > 1 else None) for r in rec])
S711 = json.load(open(RA + "openalex_rl711/pairwise_rl711.json")); S713 = json.load(open(RA + "openalex_rl713/runnerup_rl713.json"))
S714 = json.load(open(RA + "openalex_rl714/unstable_rl714.json")); S705 = json.load(open(RA + "openalex_rl705/nsca_rl705.json"))
S709 = json.load(open(RA + "openalex_rl709/ca_vs_nsca_rl709.json"))
PAIR_TOPICS = {r["pair"]: [t["topic"] for t in r["top_nsca"]] for r in S711}
B713 = S713["theta"]["0.5"]
BIG4 = ["Mental Health via Writing", "Digital Mental Health Interventions", "Emotion and Mood Recognition", "Social Robot Interaction and HRI"]

# seed-97 runner-up categories (frozen) and seed-97 CA maps (frozen, for Table 18)
P97 = PS[I97]; m97 = P97.argmax(1); st97 = (P97.max(1) >= .5) & (H97 >= GATE)
cnt = Counter(raw_cat[st97 & unc])
keep_f = sorted([c for c, v in cnt.items() if v >= 5 and c not in ("same subfield", "same field, other subfield", "no runner-up")], key=lambda c: -cnt[c])
CATS = keep_f + ["other fields", "same field, other subfield", "same subfield"] + (["no runner-up"] if "no runner-up" in cnt else [])
CI = {c: j for j, c in enumerate(CATS)}
cat_idx = np.array([CI[c if c in CATS else ("other fields" if c != "no runner-up" else c)] for c in raw_cat])
T87 = S705["topics"]; TI87 = {t: j for j, t in enumerate(T87)}; J87 = len(T87)
def counts87(idx):
    v = np.zeros(J87); x = [TI87[t] for t in prim[idx] if t in TI87]; np.add.at(v, x, 1); return v
ST97c = st97 & certain
gS97 = [np.where(ST97c & (m97 == k))[0] for k in range(K)]; T97 = np.array([counts87(x) for x in gS97]); assert T97.sum() == 1143
n97 = T97.sum(); r97 = T97.sum(1) / n97; c97 = T97.sum(0) / n97
DC = {"NSCA": lambda p: p - c97, "CA": lambda p: (p - c97) / np.sqrt(c97)}; MAP = {}
for m in ("NSCA", "CA"):
    u, s_, vt = np.linalg.svd(np.sqrt(r97)[:, None] * DC[m](T97 / T97.sum(1)[:, None]), full_matrices=False)
    F, V = (u * s_ / np.sqrt(r97)[:, None])[:, :3], vt.T[:, :3]
    for d in range(3):
        if (F[:, d] * np.array(S709["NSCA"]["F"])[:, d]).sum() < 0: F[:, d] *= -1; V[:, d] *= -1
    assert np.allclose(F, np.array(S709[m]["F"]), atol=1e-9), m
    MAP[m] = V

def bh(p):
    p = np.asarray(p, float); o = np.argsort(p); mm = len(p); q = np.empty(mm)
    q[o] = np.minimum.accumulate((p[o] * mm / np.arange(1, mm + 1))[::-1])[::-1]; return np.minimum(q, 1)
def ctab(lab, cat, G, C): return np.bincount(lab * C + cat, minlength=G * C).reshape(G, C).astype(float)
def chi2(T):
    E = T.sum(1, keepdims=True) * T.sum(0, keepdims=True) / T.sum(); m = E > 0; return float((((T - E) ** 2)[m] / E[m]).sum())
def inertias(T):
    n = T.sum(); r = T.sum(1) / n; c = T.sum(0) / n; m = c > 0; Dl = T[:, m] / T.sum(1, keepdims=True) - c[m]
    return float((r[:, None] * Dl ** 2).sum()), float((r[:, None] * Dl ** 2 / c[m]).sum())
def shuffle_p(lab, cat, G, C, stat, obs):
    obs = np.atleast_1d(obs); hit = np.zeros(len(obs))
    for _ in range(NPERM): hit += np.atleast_1d(stat(ctab(rng.permutation(lab), cat, G, C))) >= obs - 1e-12
    return ((1 + hit) / (NPERM + 1)).tolist()
def taus(T):
    n = T.sum(); r = T.sum(1) / n; c = T.sum(0) / n; Pi = T / T.sum(1)[:, None] - c
    t_tc = (r[:, None] * Pi ** 2).sum() / (1 - (c ** 2).sum()); m = c > 0; Q = T[:, m] / T.sum(0)[m] - r[:, None]
    return float(t_tc), float((c[m] * (Q ** 2).sum(0)).sum() / (1 - (r ** 2).sum()))
def dim1(T):
    n = T.sum(); r = T.sum(1) / n; c = T.sum(0) / n; Pi = T / T.sum(1)[:, None] - c; out = []
    for X in (Pi, Pi / np.sqrt(c)):
        s_ = np.linalg.svd(np.sqrt(r)[:, None] * X, compute_uv=False) ** 2; out.append(float(s_[0] / s_.sum()))
    return out
def lam(x, sk, sj, w):
    e = sj - sk; return float(((x - sk) * e * w).sum() / (e * e * w).sum())

def analyse(i, tests=True):
    P = PS[i]; main = P.argmax(1); top = P.max(1); second = np.argsort(P, 1)[:, -2]
    oth = np.arange(len(DOM)) != i; H = (MAIN[oth] == main).mean(0)
    CNT = np.stack([(MAIN[oth] == k).sum(0) for k in range(K)], 1); C2 = CNT.copy(); C2[ar, main] = -1; alt = C2.argmax(1)
    stab = (top >= .5) & (H >= GATE); ST = stab & certain; UN = (top >= .5) & (H < GATE) & certain
    o = {}
    # section 5
    tp = sorted(set(prim[ST])); TI = {t: j for j, t in enumerate(tp)}; J = len(tp)
    gS = [np.where(ST & (main == k))[0] for k in range(K)]
    T = np.zeros((K, J))
    for k in range(K): np.add.at(T[k], [TI[t] for t in prim[gS[k]]], 1)
    o["s5.n_stable_certain"] = int(T.sum()); o["s5.topics"] = J
    for k in range(K): o[f"s5.n_c{k}"] = int(T[k].sum())
    o["s5.tau_topic_given_comm"], o["s5.tau_comm_given_topic"] = taus(T)
    o["s5.dim1_share_nsca"], o["s5.dim1_share_ca"] = dim1(T)
    # section 6
    ps_n, ps_c, keys = [], [], []
    arts = [np.repeat(np.arange(J), T[k].astype(int)) for k in range(K)]
    for k, l in itertools.combinations(range(K), 2):
        pr = f"c{k}–c{l}"; tk, tl = T[k], T[l]; keep = (tk + tl) > 0; tk, tl = tk[keep], tl[keep]
        nk_, nl_ = tk.sum(), tl.sum(); n = nk_ + nl_; c = (tk + tl) / n; rr = np.array([nk_, nl_]) / n
        dd = np.vstack([tk / nk_ - c, tl / nl_ - c]); nsca = (rr[:, None] * dd ** 2).sum(); ca = (rr[:, None] * dd ** 2 / c).sum()
        o[f"s6.{pr}.nsca_tau"] = float(nsca / (1 - (c ** 2).sum())); o[f"s6.{pr}.ca_inertia"] = float(ca)
        for t in PAIR_TOPICS[pr]:
            a_ = T[k, TI[t]] / T[k].sum() if t in TI else 0.; b_ = T[l, TI[t]] / T[l].sum() if t in TI else 0.
            o[f"s6.{pr}.diff.{t}"] = float(100 * (a_ - b_))
        if tests:
            remap = -np.ones(J, int); remap[np.where(keep)[0]] = np.arange(keep.sum())
            cat = remap[np.r_[arts[k], arts[l]]]; lab = np.r_[np.zeros(len(arts[k]), int), np.ones(len(arts[l]), int)]
            p = shuffle_p(lab, cat, 2, keep.sum(), inertias, [nsca, ca]); ps_n.append(p[0]); ps_c.append(p[1]); keys.append(pr)
    if tests:
        for pr, a_, b_, qa, qb in zip(keys, ps_n, ps_c, bh(ps_n), bh(ps_c)):
            o[f"s6.{pr}.p_nsca"], o[f"s6.{pr}.p_ca"], o[f"s6.{pr}.pbh_nsca"], o[f"s6.{pr}.pbh_ca"] = a_, b_, float(qa), float(qb)
    # section 9 (theta 0.5)
    idx = np.where(stab)[0]; lab = main[idx]; Ta = ctab(lab, unc[idx].astype(int) ^ 1, K, 2)   # column 0 = uncertain
    o["s9.A.n"] = int(len(idx)); o["s9.A.chi2"] = chi2(Ta); sh_all = Ta[:, 0].sum() / Ta.sum()
    for k in range(K): o[f"s9.A.diff.c{k}"] = float(100 * (Ta[k, 0] / Ta[k].sum() - sh_all))
    grp = np.where(top < .5, 2, np.where(H >= GATE, 0, 1)); Td = ctab(grp, unc.astype(int) ^ 1, 3, 2)
    o["s9.D.chi2"] = chi2(Td); sh_d = Td[:, 0].sum() / Td.sum()
    for g, nm in enumerate(("stable", "unstable", "no clear")):
        o[f"s9.D.n.{nm}"] = int(Td[g].sum()); o[f"s9.D.diff.{nm}"] = float(100 * (Td[g, 0] / Td[g].sum() - sh_d))
    iu = idx[unc[idx]]; labu = main[iu]; Tb = ctab(labu, cat_idx[iu], K, len(CATS))
    o["s9.B.n"] = int(len(iu)); o["s9.B.nsca"], o["s9.B.ca"] = inertias(Tb)
    for k in range(K):
        o[f"s9.B.n.c{k}"] = int(Tb[k].sum())
        for cc, nm in enumerate(CATS): o[f"s9.B.diff.c{k}.{nm}"] = float(100 * (Tb[k, cc] / Tb[k].sum() - Tb[:, cc].sum() / Tb.sum()))
    if tests:
        pA = shuffle_p(lab, unc[idx].astype(int) ^ 1, K, 2, chi2, o["s9.A.chi2"])[0]
        pD = shuffle_p(grp, unc.astype(int) ^ 1, 3, 2, chi2, o["s9.D.chi2"])[0]
        pBn, pBc = shuffle_p(labu, cat_idx[iu], K, len(CATS), inertias, [o["s9.B.nsca"], o["s9.B.ca"]])
        o.update({"s9.A.p": pA, "s9.D.p": pD, "s9.B.p_nsca": pBn, "s9.B.p_ca": pBc})
        qn = bh([pA, pBn, pD]); qc = bh([pA, pBc, pD])
        o.update({"s9.A.pbh": float(qn[0]), "s9.B.pbh_nsca": float(qn[1]), "s9.B.pbh_ca": float(qc[1]), "s9.D.pbh": float(qn[2])})
    # section 10
    gU = [np.where(UN & (main == k))[0] for k in range(K)]
    for k in range(K): o[f"s10.n_unstable.c{k}"] = len(gU[k])
    allt = sorted(set(prim[ST | UN])); AI = {t: j for j, t in enumerate(allt)}
    def tau_tab(gr):
        Tt = np.zeros((K, len(allt)))
        for k, x in enumerate(gr): np.add.at(Tt[k], [AI[t] for t in prim[x]], 1)
        nn = Tt.sum(); rr = Tt.sum(1) / nn; cc = Tt.sum(0) / nn; Pi = Tt / Tt.sum(1, keepdims=True) - cc
        return float((rr[:, None] * Pi ** 2).sum() / (1 - (cc ** 2).sum())), float((K - 1) / (nn - 1))
    o["s10.tau_stable"], o["s10.chance_stable"] = tau_tab(gS); o["s10.tau_unstable"], o["s10.chance_unstable"] = tau_tab(gU)
    o["s10.tau_unstable_minus_chance_over_stable"] = (o["s10.tau_unstable"] - o["s10.chance_unstable"]) / (o["s10.tau_stable"] - o["s10.chance_stable"])
    def share(idx_, t): return float((prim[idx_] == t).mean()) if len(idx_) else np.nan
    for k in range(K):
        for t in BIG4 + (["Creativity in Education and Neuroscience"] if k == 1 else []):
            o[f"s10.diff.c{k}.{t}"] = 100 * (share(gU[k], t) - share(gS[k], t))
    for m in ("NSCA", "CA"):
        for lab_, gr in (("stable", gS), ("unstable", gU)):
            for k in range(K):
                v = counts87(gr[k]); xyz = DC[m](v / v.sum()) @ MAP[m]
                for d in range(3): o[f"s10.coord.{m}.{lab_}.c{k}.dim{d + 1}"] = float(xyz[d])
    # position alpha, uncorrected, own topic set and c_t
    cS = T.sum(0) / T.sum(); Wt = {"NSCA": np.ones(J), "CA": 1 / cS}
    def prof(x):
        v = np.zeros(J); y = [TI[t] for t in prim[x] if t in TI]; np.add.at(v, y, 1); return v / v.sum()
    sS = [prof(x) for x in gS]
    for lab_, other in (("second", second), ("alt", alt)):
        G = {(k, j): np.where(UN & (main == k) & (other == j))[0] for k in range(K) for j in range(K) if j != k}
        G = {kj: x for kj, x in G.items() if len(x) >= MINN}
        for m in ("NSCA", "CA"):
            w = Wt[m]; vals, refs, wts = [], [], []
            for (k, j), x in G.items():
                a_ = lam(prof(x), sS[k], sS[j], w); rf = lam(cS, sS[k], sS[j], w)
                o[f"s10.alpha.{lab_}.{m}.c{k}->c{j}"] = a_; o[f"s10.alpha_ref.{lab_}.{m}.c{k}->c{j}"] = rf
                o[f"s10.alpha_n.{lab_}.c{k}->c{j}"] = len(x); vals.append(a_); refs.append(rf); wts.append(len(x))
            wts = np.array(wts)
            o[f"s10.alpha.{lab_}.{m}.pooled"] = float((np.array(vals) * wts).sum() / wts.sum())
            o[f"s10.alpha_ref.{lab_}.{m}.pooled"] = float((np.array(refs) * wts).sum() / wts.sum())
        o[f"s10.alpha_n.{lab_}.pooled"] = int(sum(len(x) for x in G.values()))
    return o, H

# seed 97: reproduce the stored results
o97, Hc = analyse(I97, tests=False)
assert np.allclose(Hc, H97)
assert o97["s5.n_stable_certain"] == 1143 and np.isclose(o97["s5.tau_topic_given_comm"], S705["main"]["tau_topic_given_community"])
assert np.isclose(o97["s5.tau_comm_given_topic"], S705["main"]["tau_community_given_topic"]) and np.isclose(o97["s5.dim1_share_nsca"], S705["main"]["dim_share"][0])
assert CATS == B713["B"]["categories"] and np.isclose(o97["s9.A.chi2"], B713["A"]["chi2"]) and np.isclose(o97["s9.D.chi2"], S713["D"]["chi2"])
assert np.isclose(o97["s9.B.nsca"], B713["B"]["nsca"]["obs"]) and np.allclose([o97[f"s9.A.diff.c{k}"] for k in range(K)], B713["A"]["diff_pp"])
assert np.isclose(o97["s10.tau_unstable"], S714["tau_unstable"]) and np.isclose(o97["s10.tau_stable"], S714["tau_stable_alltopics"])
for r in S711: assert np.isclose(o97[f"s6.{r['pair']}.nsca_tau"], r["nsca"]["tau"]) and np.isclose(o97[f"s6.{r['pair']}.ca_inertia"], r["ca"]["obs"])
for lab_ in ("second", "alt"):
    for m in ("NSCA", "CA"):
        for g in S714["part3"][lab_][m]["groups"]: assert np.isclose(o97[f"s10.alpha.{lab_}.{m}.{g[0]}->{g[1]}"], g[6]), (lab_, m, g)
        assert np.isclose(o97[f"s10.alpha.{lab_}.{m}.pooled"], S714["part3"][lab_][m]["pooled"][3])
for k in range(K):
    for d in range(3): assert np.isclose(o97[f"s10.coord.NSCA.unstable.c{k}.dim{d + 1}"], S714["part2"]["NSCA"]["unstable"][k][d])
print("seed 97 reproduces RL-705/711/714 values", f"{time.time() - t0:.0f} s")

res = {}
for i, s in enumerate(DOM):
    if s == SEED: continue
    res[s], _ = analyse(i, tests=True)
    if len(res) % 10 == 0: print(len(res), f"{time.time() - t0:.0f} s", flush=True)
keys = sorted(set().union(*[set(v) for v in res.values()]) | set(o97))
summ = {}
for k in keys:
    v = np.array([res[s].get(k, np.nan) for s in res], float); ok = v[~np.isnan(v)]
    summ[k] = dict(seed97=o97.get(k), n_fits=int(len(ok)), q025=float(np.percentile(ok, 2.5)) if len(ok) else None,
                   q975=float(np.percentile(ok, 97.5)) if len(ok) else None, min=float(ok.min()) if len(ok) else None,
                   max=float(ok.max()) if len(ok) else None, median=float(np.median(ok)) if len(ok) else None)
for k in [k for k in keys if ".p" in k]:
    v = np.array([res[s][k] for s in res if k in res[s]]); summ[k]["share_below_05"] = float((v < 0.05).mean())
json.dump(dict(cats=CATS, nperm=NPERM, summary=summ, per_fit={str(s): v for s, v in res.items()}, seed97=o97),
          open(O + "seed_ranges_rl722.json", "w"), indent=1, default=float)
L = ["# RL-722: OpenAlex quantities over the 94 other dominant-mode fits (each treated as the reported fit)", "",
     f"Shuffle p with {NPERM} shuffles per fit (seed 97's p are the stored 10,000-shuffle values). Columns: seed 97 | 2.5-97.5 % | min-max | fits.", "",
     "| Quantity | seed 97 | 2.5–97.5 % | min–max | fits | share p < 0.05 |", "|---|---|---|---|---|---|"]
f_ = lambda x: "—" if x is None else f"{x:.4g}"
for k in keys:
    q = summ[k]; L.append(f"| {k} | {f_(q['seed97'])} | {f_(q['q025'])} – {f_(q['q975'])} | {f_(q['min'])} – {f_(q['max'])} | {q['n_fits']} | "
                         + ("" if "share_below_05" not in q else "%.0f %%" % (100 * q["share_below_05"])) + " |")
open(O + "seed_ranges_rl722.md", "w").write("\n".join(L) + "\n"); print("done", f"{time.time() - t0:.0f} s")

# figures for the CA note (replace the RL-714 versions of Figures 7 and 8): ranges over the other 94 fits instead of bootstrap intervals
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
COL = ["#0072B2", "#E69F00", "#009E73", "#CC79A7"]; NOTE = "reports/openalex_ca_vs_nsca/"
q = lambda k: (summ[k]["seed97"], summ[k]["q025"], summ[k]["q975"])
fig, axs = plt.subplots(2, 2, figsize=(13, 11))
for row, m in enumerate(("NSCA", "CA")):
    lamd = np.array(S709[m]["lam"]); sh = 100 * lamd / S709[m]["total_inertia"]
    for col, (a, b) in enumerate(((0, 1), (1, 2))):
        ax = axs[row, col]
        for k in range(K):
            for lab_, mk in (("stable", "s"), ("unstable", "o")):
                x, xl, xh = q(f"s10.coord.{m}.{lab_}.c{k}.dim{a + 1}"); y, yl, yh = q(f"s10.coord.{m}.{lab_}.c{k}.dim{b + 1}")
                ax.plot([xl, xh], [y, y], color=COL[k], lw=1, zorder=2); ax.plot([x, x], [yl, yh], color=COL[k], lw=1, zorder=2)
                ax.plot(x, y, mk, ms=11 if mk == "s" else 9, mfc=COL[k] if mk == "s" else "white", mec=COL[k] if mk == "o" else "white",
                        mew=2, zorder=3 if mk == "s" else 4)
                if lab_ == "stable": xs, ys = x, y; ax.text(x, y, f"  c{k}", fontsize=11, fontweight="bold", va="bottom")
            ax.annotate("", xy=(x, y), xytext=(xs, ys), arrowprops=dict(arrowstyle="->", color=COL[k], lw=1.3))
        ax.axhline(0, color="#cccccc", lw=.8); ax.axvline(0, color="#cccccc", lw=.8)
        ax.set_xlabel(f"dimension {a + 1} ({sh[a]:.1f} % of total inertia)"); ax.set_ylabel(f"dimension {b + 1} ({sh[b]:.1f} %)")
        ax.set_title(f"{'NSCA' if m == 'NSCA' else 'simple CA'}: dimensions {a + 1} and {b + 1}", fontsize=10, loc="left")
        for s_ in ("top", "right"): ax.spines[s_].set_visible(False)
fig.suptitle("Squares: stable main community articles with a certain main topic, by main community c0…c3 (the rows of Figures 1–2). Open circles: unstable main\n"
             "community articles with a certain main topic and the same main community, placed as supplementary rows. Points: the reported fit (seed 97). Bars: range\n"
             "(2.5–97.5 %) of the same row when each of the other 94 fits of the dominant solution is treated as the reported fit, placed on the same maps.", fontsize=10, x=.02, ha="left")
plt.tight_layout(rect=(0, 0, 1, .93)); plt.savefig(NOTE + "fig7_unstable_maps.png", dpi=110); plt.close()

fig, axs = plt.subplots(1, 2, figsize=(14, 6.5), gridspec_kw=dict(width_ratios=[9, 12]))
for ax, lab_ in zip(axs, ("second", "alt")):
    gr = [k_.split(".")[-1] for k_ in o97 if k_.startswith(f"s10.alpha.{lab_}.NSCA.") and not k_.endswith("pooled")]; y = np.arange(len(gr))
    for off, m, mk in ((-.15, "NSCA", "o"), (.15, "CA", "s")):
        colr = "#333333" if m == "NSCA" else "#999999"; v = [q(f"s10.alpha.{lab_}.{m}.{g}") for g in gr]
        for yy, a in zip(y + off, v): ax.plot([a[1], a[2]], [yy, yy], color=colr, lw=1.2)
        ax.plot([a[0] for a in v], y + off, mk, ms=6, color=colr, label=f"{'NSCA' if m == 'NSCA' else 'simple CA'} geometry (bar: range over the other 94 fits)")
        ax.scatter([o97[f"s10.alpha_ref.{lab_}.{m}.{g}"] for g in gr], y + off, marker="x", s=40, color=colr, zorder=4,
                   label=f"reference (all stable articles), {'NSCA' if m == 'NSCA' else 'simple CA'} geometry")
    ax.set_yticks(y); ax.set_yticklabels([f"main {g.split('->')[0]}, {'second' if lab_ == 'second' else 'alternative'} {g.split('->')[1]} "
                                          f"({o97[f's10.alpha_n.{lab_}.{g}']} art.)" for g in gr], fontsize=8.5)
    ax.axvline(0, color="#777777", lw=1); ax.axvline(1, color="#777777", lw=1); ax.axvline(.5, color="#dddddd", lw=.8, ls="--")
    ax.set_xlabel("0 = like stable articles of the main community\n1 = like stable articles of the other community", fontsize=9)
    ax.set_title("Other community = second-highest membership share" if lab_ == "second" else
                 "Other community = most frequent other main community\nin the 94 other fits", fontsize=9.5, loc="left")
    for s_ in ("top", "right"): ax.spines[s_].set_visible(False)
axs[1].legend(fontsize=7.5, frameon=False, loc="upper center", bbox_to_anchor=(.45, -.16), ncol=2)
fig.suptitle("Unstable main community articles with a certain main topic: position α of their topic profile between the stable profile of their main community (0)\n"
             "and of the other community (1), no correction; groups with ≥ 20 articles in the reported fit (seed 97)", fontsize=10, x=.01, ha="left")
plt.tight_layout(rect=(0, 0, 1, .93)); plt.savefig(NOTE + "fig8_unstable_position.png", dpi=110); plt.close()
print("figures written")
