"""RL-700: OpenAlex post-hoc context, step 1 rerun — primary topic only, run separately for articles with a certain and an uncertain
main topic. Owner 2026-12-18: "please make primary topic only" (RL-699); "yes, rerun step 1. I think we shuold run and report separately for
articles with certain and uncertain main topic / I approve an article whose OpenAlex primary-topic score is below 0.5".
Groups: article with an uncertain main topic = OpenAlex primary-topic score < 0.5; certain = score >= 0.5 (October 2026 cache).
Core of community k (RL-697): membership share in k >= theta AND k the main community in >= 80 % of the other 94 dominant-mode fits;
theta 0.5 main, 0.75 / 0.9 persistence. Within each group: a topic (subfield) is tested if it is the primary topic (subfield) of >= 10 of the
group's articles among all 2,136 (label-independent); BH q 0.05 two-sided, one family per group × level at theta 0.5.
Measure: d_kj = share of core_k articles (in the group) whose primary topic is j  -  the same share in the other three cores (in the group).
Check (certain group): OpenAlex's three topics weighted by score (RL-698 measure).
Test: two-sided label-shuffle p (20,000 shuffles among the group's pooled core articles, sizes kept); 95 % percentile bootstrap within cores.
Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/openalex_scan_rl700.py   -> RDS _analysis/openalex_rl700/scan_rl700.{json,md}"""
import os, json, glob
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from fit import data as D, measures as M
from fit.aggregate import load_fit, load_UZ
ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4"; RA = ROOT + "/_analysis/"; O = RA + "openalex_rl700/"; os.makedirs(O, exist_ok=True)
SEED = 97; K = 4; NPERM = 20000; NBOOT = 2000; Q = 0.05; MINW = 10; THETAS = (0.5, 0.75, 0.9); GATE = 0.8
rng = np.random.default_rng(700)

d0 = [d for d in glob.glob(ROOT + "/*/") if os.path.exists(d + "spec.json")
      and (lambda j: j["approach"] == 1 and j["seed"] == SEED and not (j.get("arm") or {}).get("swap"))(json.load(open(d + "spec.json"))["job"])]
assert len(d0) == 1; f = load_fit(d0[0]); assert f["result"]["converged"]; U, Z = load_UZ(d0[0])
P = M.weighted_memberships(U, Z, {r: tuple(v) for r, v in f["result"]["relations"].items()})["article"]["P"]
H = np.load(RA + "openalex_rl694/stability.npz")["article"]
assert np.array_equal(H, np.load(RA + "strongest_lists_rl693/stability.npz")["article"])

I = json.load(open(D.BUILD_A + "index.json"))
src = open("../corpus_statistics/subset_candidates.py").read(); ns = {}; exec(src[:src.index("GENERIC =")], ns); TOP = ns["TOP"]
WC = json.load(open(RA + "openalex_rl694/works_concepts.json")); art_w = [WC["pmcid_to_work"][p] for p in I["articles"]]
N = len(art_w); assert N == P.shape[0] == len(H) == 2136
tname, sname, t2s = {}, {}, {}
for w in art_w:
    for x in TOP[w]["topics"]:
        tname[x["id"]] = x["name"]; sname[x["subfield"]["id"]] = x["subfield"]["name"]; t2s[x["id"]] = x["subfield"]["id"]
tid = sorted(tname); sid = sorted(sname); ti = {t: j for j, t in enumerate(tid)}; si = {s: j for j, s in enumerate(sid)}
Xt = np.zeros((N, len(tid))); Xs = np.zeros((N, len(sid))); Xp = np.zeros((N, len(tid)))
for i, w in enumerate(art_w):
    for x in TOP[w]["topics"]:
        Xt[i, ti[x["id"]]] += x["score"]; Xs[i, si[x["subfield"]["id"]]] += x["score"]
    Xp[i, ti[TOP[w]["primary"]["id"]]] = 1
Xps = np.zeros((N, len(sid)))
for i, w in enumerate(art_w): Xps[i, si[TOP[w]["primary"]["subfield"]["id"]]] = 1
pscore = np.array([TOP[w]["primary"]["score"] for w in art_w]); GROUPS = {"certain": pscore >= 0.5, "uncertain": pscore < 0.5}
SCHEMES, cover = {}, {}
for gname, gm in GROUPS.items():
    kt = np.where(Xp[gm].sum(0) >= MINW)[0]; ks = np.where(Xps[gm].sum(0) >= MINW)[0]
    cover[gname] = dict(articles=int(gm.sum()), topics_seen=int((Xp[gm].sum(0) > 0).sum()), topics_tested=len(kt),
                        topic_cover=float(Xp[gm][:, kt].sum() / gm.sum()), subfields_tested=len(ks), subfield_cover=float(Xps[gm][:, ks].sum() / gm.sum()))
    SCHEMES[f"{gname} | topics (primary)"] = (gm, Xp[:, kt], [tname[tid[j]] for j in kt])
    if gname == "certain": SCHEMES[f"{gname} | topics (score-weighted, check)"] = (gm, Xt[:, kt], [tname[tid[j]] for j in kt])
    SCHEMES[f"{gname} | subfields (primary)"] = (gm, Xps[:, ks], [sname[sid[j]] for j in ks])

def cores(theta, gm):
    return [np.where((P[:, k] >= theta) & (H >= GATE) & gm)[0] for k in range(K)]
def diffs(lab, X):
    """lab: (B, n) community labels of the pooled core articles; X: (n, L). Returns d (B, K, L)."""
    oh = (lab[:, None, :] == np.arange(K)[None, :, None]).astype(np.float32)        # (B, K, n)
    S = oh @ X.astype(np.float32); n_k = oh.sum(2)[:, :, None]; tot = X.sum(0)[None, None, :]; n = lab.shape[1]
    return S / n_k - (tot - S) / (n - n_k)
def bh(p, q=Q):
    p = np.asarray(p); m = len(p); o = np.argsort(p); r = p[o] * m / np.arange(1, m + 1)
    adj = np.minimum.accumulate(r[::-1])[::-1]; out = np.empty(m); out[o] = np.minimum(adj, 1); return out
def scan(theta, X, gm):
    g = cores(theta, gm); idx = np.concatenate(g); lab = np.concatenate([[k] * len(x) for k, x in enumerate(g)]); Xc = X[idx]
    obs = diffs(lab[None], Xc)[0].astype(float)
    ge = np.zeros_like(obs)
    for b in range(0, NPERM, 1000):
        pl = np.array([rng.permutation(lab) for _ in range(min(1000, NPERM - b))])
        ge += (np.abs(diffs(pl, Xc)) >= np.abs(obs)[None] - 1e-12).sum(0)
    p = (1 + ge) / (NPERM + 1)
    pos = np.cumsum([0] + [len(x) for x in g]); bs = []
    for b in range(0, NBOOT, 500):
        bl = np.array([np.concatenate([rng.integers(pos[k], pos[k + 1], len(g[k])) for k in range(K)]) for _ in range(min(500, NBOOT - b))])
        S = np.stack([Xc[bl[r]] for r in range(len(bl))])                              # (B, n, L), labels stay in place
        oh = (lab[None, :, None] == np.arange(K)).astype(float)                         # (1, n, K)
        sk = np.einsum("nk,bnl->bkl", oh[0], S); nk = oh[0].sum(0)[None, :, None]; tot = S.sum(1)[:, None, :]
        bs.append(sk / nk - (tot - sk) / (len(lab) - nk))
    bs = np.concatenate(bs); lo, hi = np.percentile(bs, 2.5, 0), np.percentile(bs, 97.5, 0)
    here = np.stack([Xc[lab == k].mean(0) for k in range(K)]); rest = np.stack([Xc[lab != k].mean(0) for k in range(K)])
    return dict(sizes=[len(x) for x in g], d=obs, lo=lo, hi=hi, p=p, here=here, rest=rest)

R = dict(coverage=cover, schemes={})
for sch, (gm, X, names) in SCHEMES.items():
    out = {th: scan(th, X, gm) for th in THETAS}; m = out[0.5]; padj = bh(m["p"].ravel()).reshape(m["p"].shape)
    rows = []
    for k in range(K):
        for j, nm in enumerate(names):
            r = dict(community=k, label=nm, count_group_all=float(X[gm, j].sum()), p_adj=float(padj[k, j]), flagged=bool(padj[k, j] < Q))
            for th in THETAS:
                o = out[th]; r[str(th)] = dict(here=float(o["here"][k, j]), rest=float(o["rest"][k, j]), d=float(o["d"][k, j]),
                                               lo=float(o["lo"][k, j]), hi=float(o["hi"][k, j]), p=float(o["p"][k, j]))
            rows.append(r)
    R["schemes"][sch] = dict(sizes={str(th): out[th]["sizes"] for th in THETAS}, tests=len(rows), flagged=int(sum(r["flagged"] for r in rows)), rows=rows)
json.dump(R, open(O + "scan_rl700.json", "w"), indent=0)

# report
pp = lambda v: f"{100 * v:+.1f}"; sh = lambda v: f"{100 * v:.1f}"
def persist(r):
    s = np.sign(r["0.5"]["d"]); return "".join("✓" if np.sign(r[str(t)]["d"]) == s and (r[str(t)]["lo"] > 0 if s > 0 else r[str(t)]["hi"] < 0) else
                                                ("~" if np.sign(r[str(t)]["d"]) == s else "✗") for t in (0.75, 0.9))
L = ["# OpenAlex primary topics per community, core articles, certain vs uncertain main topic (RL-700, step 1 rerun)", ""]
L += [f"- {g}: {c['articles']} of 2,136 articles; {c['topics_tested']} of {c['topics_seen']} primary topics tested (main topic of "
      f"{100 * c['topic_cover']:.0f} % of the group); {c['subfields_tested']} subfields ({100 * c['subfield_cover']:.0f} %)" for g, c in cover.items()]
L.append("")
for sch, S in R["schemes"].items():
    L += [f"## {sch}: {S['tests']} tests, {S['flagged']} flagged (BH q 0.05)", "", "Core sizes c0–c3: " +
          "; ".join(f"θ {t}: {' / '.join(map(str, v))}" for t, v in S["sizes"].items()), ""]
    for k in range(K):
        fl = sorted([r for r in S["rows"] if r["community"] == k and r["flagged"]], key=lambda r: -r["0.5"]["d"])
        L += [f"**c{k}** ({len(fl)} flagged)", "", "| Label | group n | here % | rest % | d pp [95 %] | p adj | persists 0.75 / 0.9 |", "|---|---|---|---|---|---|---|"]
        L += [f"| {r['label']} | {r['count_group_all']:.0f} | {sh(r['0.5']['here'])} | {sh(r['0.5']['rest'])} | {pp(r['0.5']['d'])} "
              f"[{pp(r['0.5']['lo'])}, {pp(r['0.5']['hi'])}] | {r['p_adj']:.4f} | {persist(r)} |" for r in fl]
        L.append("")
open(O + "scan_rl700.md", "w").write("\n".join(L) + "\n"); print("\n".join(L))
