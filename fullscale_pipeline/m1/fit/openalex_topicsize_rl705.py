"""RL-705 (part 1): topic size and membership certainty check. Owner 2026-12-19 (RL-704 decisions; "Now please run the analysis").
Articles: the 1,871 with a certain main topic (OpenAlex primary-topic score >= 0.5). Topic size = number of these articles whose primary
topic is that topic, entered per doubling (log2). Groups (owner names, RL-704): stable main community articles (highest membership share
>= 0.5 and stability >= 0.8), unstable main community articles (highest share >= 0.5, stability < 0.8), no clear main community articles
(highest share < 0.5). Stability = same main community in >= 80 % of the other 94 dominant-mode fits (RL-697).
(1) The odds ratio, per doubling of topic size, that an article with highest membership share >= 0.5 has stability >= 0.8 rather than < 0.8.
(2) The odds ratio, per doubling of topic size, that an article has highest membership share < 0.5 rather than >= 0.5.
Both: logistic regression with the article's main community (highest share) as a covariate; 95 % percentile interval from 2,000 bootstrap
resamples of topics (articles of one topic kept together); also the average predicted share at topic size 5 vs 100 (percentage points).
Graph: one dot per topic (share of its articles in the group, area ~ articles), fitted curve averaged over the articles' community mix
with its bootstrap band, and a Gaussian kernel curve on log2 size (bandwidth one doubling; no assumed shape, no community adjustment).
Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/openalex_topicsize_rl705.py
  -> RDS _analysis/openalex_rl705/topicsize_rl705.{json,md}; figure fit/results/stage0/provisional_plots/openalex_rl705_topicsize.png"""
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

def analyse(pop, y, name):
    idx = np.where(pop)[0]; tp = prim[idx]; topics = sorted(set(tp)); by = {t: idx[tp == t] for t in topics}
    def fit(ix):
        X = design(ls[ix], main[ix]); b = logit(X, y[ix].astype(float))
        marg = lambda v: pr(design(np.full(len(ix), v), main[ix]), b).mean()
        return b[1], marg(np.log2(5)), marg(np.log2(100)), np.array([marg(v) for v in GRID])
    b1, p5, p100, curve = fit(idx)
    B = []
    for _ in range(NBOOT):
        ts = rng.choice(len(topics), len(topics)); ix = np.concatenate([by[topics[i]] for i in ts]); B.append(fit(ix))
    bb = np.array([x[0] for x in B]); d = np.array([x[2] - x[1] for x in B]); cv = np.array([x[3] for x in B])
    # kernel curve (article level, no community adjustment)
    w = np.exp(-(ls[idx][None] - GRID[:, None]) ** 2 / 2); kern = (w * y[idx][None]).sum(1) / w.sum(1)
    dots = [dict(topic=t, size=int(cnt[t]), n=int(len(by[t])), share=float(y[by[t]].mean())) for t in topics]
    percomm = {f"c{k}": dict(n=int((main[idx] == k).sum()), share=float(y[idx][main[idx] == k].mean())) for k in range(K)}
    return dict(name=name, n=int(len(idx)), n_yes=int(y[idx].sum()), overall_share=float(y[idx].mean()), n_topics=len(topics),
                OR=float(np.exp(b1)), OR_lo=float(np.exp(np.percentile(bb, 2.5))), OR_hi=float(np.exp(np.percentile(bb, 97.5))),
                share_at5=float(p5), share_at100=float(p100), diff_pp=float(100 * (p100 - p5)),
                diff_lo=float(100 * np.percentile(d, 2.5)), diff_hi=float(100 * np.percentile(d, 97.5)),
                boot_OR_below1=float((bb < 0).mean()), per_community=percomm,
                grid_size=(2 ** GRID).tolist(), curve=curve.tolist(), curve_lo=np.percentile(cv, 2.5, 0).tolist(),
                curve_hi=np.percentile(cv, 97.5, 0).tolist(), kernel=kern.tolist(), dots=dots)

R = dict(n_certain=int(certain.sum()), groups=dict(stable=int((stable & certain).sum()), unstable=int((unstable & certain).sum()),
                                                   no_clear=int((noclear & certain).sum())))
R["m1"] = analyse(certain & (share >= 0.5), stable, "stability >= 0.8 among articles with highest membership share >= 0.5")
R["m2"] = analyse(certain, noclear, "highest membership share < 0.5 among all articles")
json.dump(R, open(O + "topicsize_rl705.json", "w"), indent=0)

# ---- figure
fig, axs = plt.subplots(1, 2, figsize=(13, 5.2))
for ax, key, ttl in [(axs[0], "m1", "Stable main community articles among articles with highest membership share ≥ 0.5"),
                     (axs[1], "m2", "No clear main community articles (highest membership share < 0.5) among all articles")]:
    m = R[key]; gs = np.array(m["grid_size"])
    x = np.array([d["size"] for d in m["dots"]]); yv = np.array([d["share"] for d in m["dots"]]); nn = np.array([d["n"] for d in m["dots"]])
    ax.scatter(x, 100 * yv, s=8 + 1.6 * nn, color="#8c8c8c", alpha=.45, edgecolor="white", lw=.8, zorder=2)
    ax.axhline(100 * m["overall_share"], color="#555555", lw=.9, ls=":", zorder=1)
    ax.fill_between(gs, 100 * np.array(m["curve_lo"]), 100 * np.array(m["curve_hi"]), color="#0072B2", alpha=.18, lw=0, zorder=3)
    ax.plot(gs, 100 * np.array(m["curve"]), color="#0072B2", lw=2, zorder=4, label="logistic fit, per doubling (95 % band, bootstrap over topics)")
    ax.plot(gs, 100 * np.array(m["kernel"]), color="#E69F00", lw=2, ls="--", zorder=4, label="kernel curve, no assumed shape")
    ax.set_xscale("log", base=2); tk = [1, 2, 5, 10, 20, 50, 100, 200, 343]; ax.set_xticks(tk); ax.set_xticklabels([str(t) for t in tk])
    ax.set_xlabel("topic size: articles with a certain main topic whose primary topic it is (log scale)")
    ax.set_ylabel("share of the topic's articles (%)"); ax.set_title(ttl, fontsize=9.5, loc="left")
    ax.text(.99, .97, f"overall {100 * m['overall_share']:.1f} % (dotted); OR per doubling {m['OR']:.2f} [{m['OR_lo']:.2f}, {m['OR_hi']:.2f}]",
            transform=ax.transAxes, ha="right", va="top", fontsize=8.5, color="#333333")
    for s in ("top", "right"): ax.spines[s].set_visible(False)
axs[0].set_ylim(-3, 108); axs[1].set_ylim(-0.6, 14); axs[0].legend(fontsize=8, loc="lower left", frameon=False)
fig.suptitle("Topic size and membership certainty, 1,871 articles with a certain main topic (dot = one topic, area ~ its articles)", fontsize=10.5)
plt.tight_layout(); plt.savefig(FIG + "openalex_rl705_topicsize.png", dpi=140); plt.close()

L = ["# Topic size and membership certainty check (RL-705 part 1)", "",
     f"Articles with a certain main topic: {R['n_certain']}; stable main community {R['groups']['stable']}, unstable main community "
     f"{R['groups']['unstable']}, no clear main community {R['groups']['no_clear']}.", ""]
for key in ("m1", "m2"):
    m = R[key]
    L += [f"## {m['name']}", f"Articles {m['n']} ({m['n_topics']} topics); in the group {m['n_yes']} ({100 * m['overall_share']:.1f} %).",
          f"Odds ratio per doubling of topic size (community-adjusted): {m['OR']:.3f} [{m['OR_lo']:.3f}, {m['OR_hi']:.3f}]; bootstrap share of OR < 1: {m['boot_OR_below1']:.3f}.",
          f"Average predicted share at topic size 5: {100 * m['share_at5']:.1f} %; at 100: {100 * m['share_at100']:.1f} %; difference {m['diff_pp']:+.1f} pp [{m['diff_lo']:+.1f}, {m['diff_hi']:+.1f}].",
          "Per main community (articles, share): " + "; ".join(f"{k} {v['n']}, {100 * v['share']:.1f} %" for k, v in m["per_community"].items()), ""]
open(O + "topicsize_rl705.md", "w").write("\n".join(L) + "\n"); print("\n".join(L))
