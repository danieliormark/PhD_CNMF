"""RL-706: sensitivity and significance for the RL-705 topic size and membership certainty check (owner questions 2026-12-19).
For both RL-705 measures: log2 topic size (per doubling) vs plain topic size (per 100 articles); p-values from (i) a permutation test that
shuffles topic sizes among topics (each topic's articles kept together; 2,000 shuffles; two-sided on |coefficient|), (ii) a Wald test with
standard errors clustered by topic, (iii) the two-sided bootstrap (2,000 resamples of topics); AIC of each model.
Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/openalex_topicsize_check_rl706.py  (prints; ~40 s)"""
import os, json, glob
os.environ.setdefault("OMP_NUM_THREADS", "1")
from collections import Counter
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from fit import data as D, measures as M
from fit.aggregate import load_fit, load_UZ
ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4"; RA = ROOT + "/_analysis/"; O = RA + "openalex_rl705/"; os.makedirs(O, exist_ok=True)
FIG = "fit/results/stage0/provisional_plots/"; SEED = 97; K = 4; GATE = 0.8; NBOOT = 2000; rng = np.random.default_rng(705)

d0 = [d for d in glob.glob(ROOT + "/*/") if os.path.exists(d + "spec.json")
      and (lambda j: j["approach"] == 1 and j["seed"] == SEED and not (j.get("arm") or {}).get("swap"))(json.load(open(d + "spec.json"))["job"])]
assert len(d0) == 1; f = load_fit(d0[0]); assert f["result"]["converged"]; U, Z = load_UZ(d0[0])
P = M.weighted_memberships(U, Z, {r: tuple(v) for r, v in f["result"]["relations"].items()})["article"]["P"]
H = np.load(RA + "openalex_rl694/stability.npz")["article"]
I = json.load(open(D.BUILD_A + "index.json"))
src = open("../corpus_statistics/subset_candidates.py").read(); ns = {}; exec(src[:src.index("GENERIC =")], ns); TOP = ns["TOP"]
WC = json.load(open(RA + "openalex_rl694/works_concepts.json")); art_w = [WC["pmcid_to_work"][p] for p in I["articles"]]
prim = np.array([TOP[w]["primary"]["name"] for w in art_w]); certain = np.array([TOP[w]["primary"]["score"] >= 0.5 for w in art_w])

share, main = P.max(1), P.argmax(1)
cnt = Counter(prim[certain]); size = np.array([cnt[t] for t in prim], float); ls = np.log2(np.where(size > 0, size, 1))
stable = (share >= 0.5) & (H >= GATE); unstable = (share >= 0.5) & (H < GATE); noclear = share < 0.5
print("certain", certain.sum(), "stable", (stable & certain).sum(), "unstable", (unstable & certain).sum(), "no clear", (noclear & certain).sum())

def design(lsv, mn): return np.column_stack([np.ones(len(lsv)), lsv] + [(mn == k).astype(float) for k in range(1, K)])
def logit(X, y, lam=1e-6, it=50):
    b = np.zeros(X.shape[1])
    for _ in range(it):
        p = 1 / (1 + np.exp(-X @ b)); W = p * (1 - p); g = X.T @ (y - p) - lam * b
        Hs = X.T @ (X * W[:, None]) + lam * np.eye(len(b)); st = np.linalg.solve(Hs, g); b += st
        if np.abs(st).max() < 1e-9: break
    return b
pr = lambda X, b: 1 / (1 + np.exp(-X @ b))
GRID = np.linspace(0, np.log2(max(cnt.values())), 60)


import statsmodels.api as sm
def run(pop, y, name):
    idx = np.where(pop)[0]; tp = prim[idx]; topics = sorted(set(tp)); tid = np.array([topics.index(t) for t in tp]); by = [idx[tid == i] for i in range(len(topics))]
    tsize = np.array([cnt[t] for t in topics], float)
    for lab, tr, unit in [("log2 size, per doubling", np.log2, 1.0), ("plain size, per 100 articles", lambda v: v / 100.0, 1.0)]:
        x = tr(tsize[tid]); X = design(x, main[idx]); yy = y[idx].astype(float); b = logit(X, yy)
        marg = lambda v, ix=idx, bb=b: pr(design(np.full(len(ix), tr(np.array([v]))[0]), main[ix]), bb).mean()
        p5, p100 = marg(5.0), marg(100.0)
        # cluster-robust Wald
        res = sm.GLM(yy, X, family=sm.families.Binomial()).fit(cov_type="cluster", cov_kwds={"groups": tid})
        pw = res.pvalues[1]
        # bootstrap over topics
        bb = []; dd = []
        for _ in range(2000):
            ts = rng.choice(len(topics), len(topics)); ix = np.concatenate([by[i] for i in ts])
            Xb = design(tr(np.array([cnt[t] for t in prim[ix]], float)), main[ix]); bt = logit(Xb, y[ix].astype(float)); bb.append(bt[1])
            m = lambda v: pr(design(np.full(len(ix), tr(np.array([v]))[0]), main[ix]), bt).mean(); dd.append(m(100.0) - m(5.0))
        bb = np.array(bb); dd = np.array(dd); pb = 2 * min((bb <= 0).mean(), (bb >= 0).mean())
        # permutation: shuffle topic sizes among topics
        cnt_perm = 0; NP = 2000
        for _ in range(NP):
            ps = rng.permutation(tsize); Xp = design(tr(ps[tid]), main[idx]); bp = logit(Xp, yy)[1]
            cnt_perm += abs(bp) >= abs(b[1])
        pp = (1 + cnt_perm) / (NP + 1)
        print(f"{name} | {lab}: OR {np.exp(b[1]):.3f} [{np.exp(np.percentile(bb,2.5)):.3f}, {np.exp(np.percentile(bb,97.5)):.3f}]; "
              f"share at 5 {100*p5:.1f} %, at 100 {100*p100:.1f} %, diff {100*(p100-p5):+.1f} pp [{100*np.percentile(dd,2.5):+.1f}, {100*np.percentile(dd,97.5):+.1f}]; "
              f"p permutation {pp:.4f}, p cluster-Wald {pw:.4f}, p bootstrap {pb:.4f}; AIC {res.aic:.1f}")
run(certain & (share >= 0.5), stable, "stability")
run(certain, noclear, "no clear main community")
