"""RL-713: OpenAlex step 3 - runner-up topics of articles with an uncertain main topic, and membership certainty (owner approved
2026-12-20: "yes, run runner-up field tests with membership certainty check. Please run a-c"; design in the reply of RL-712).
Data: reported fit approach 1 seed 97; membership shares P (weighted membership); stability H (share of the other 94 dominant-mode fits with
the same main community); OpenAlex topics from the cache of 2026-10-24 (October hierarchy, RL-697). Uncertain main topic = primary-topic
score < 0.5 (RL-700). Runner-up topic = the second topic in OpenAlex's list (the second most probable main topic).
  A  Among stable main community articles (highest share >= theta, stability >= 0.8): share with an uncertain main topic per main community.
     Test: main community shuffled among these articles (10,000), chi-square of the 4 x 2 table.
  B  Among stable main community articles with an uncertain main topic: main community x runner-up category. Categories: same subfield as the
     primary topic; same field, other subfield; each other field with >= 5 of these articles; other fields; no runner-up. Test: main community
     shuffled (10,000); NSCA and simple CA total inertia. Check: categories of the 2nd and 3rd topics weighted by their scores (each article's
     weights scaled to sum 1).
  C  Descriptive: most frequent (primary topic, runner-up topic) and (primary topic, runner-up category) pairs per main community.
  D  All 2,136 articles: share with an uncertain main topic among stable / unstable (highest share >= 0.5, stability < 0.8) / no clear
     (highest share < 0.5) main community articles. Test: group labels shuffled (10,000), chi-square of the 3 x 2 table.
Benjamini-Hochberg q 0.05 over {A, B, D}, once with B's NSCA statistic and once with its simple CA statistic. Differences: group share minus
share among all articles of the analysis, percentage points, 95 % bootstrap (2,000 resamples within groups). Persistence: A and B at theta 0.75
and 0.9 (D at 0.5 only).
Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/openalex_runnerup_rl713.py
  -> RDS _analysis/openalex_rl713/runnerup_rl713.{json,md}; figure fit/results/stage0/provisional_plots/openalex_rl713_runnerup.png
     and reports/openalex_ca_vs_nsca/fig6_runnerup_heatmap.png (owner asked 2026-12-20 to add these results to that note)"""
import os, json, glob
from collections import Counter
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from fit import data as D, measures as M
from fit.aggregate import load_fit, load_UZ
ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4"; RA = ROOT + "/_analysis/"; O = RA + "openalex_rl713/"; os.makedirs(O, exist_ok=True)
FIG = "fit/results/stage0/provisional_plots/"; SEED = 97; K = 4; GATE = 0.8; NPERM = 10000; NBOOT = 2000; rng = np.random.default_rng(7131)
d0 = [d for d in glob.glob(ROOT + "/*/") if os.path.exists(d + "spec.json")
      and (lambda j: j["approach"] == 1 and j["seed"] == SEED and not (j.get("arm") or {}).get("swap"))(json.load(open(d + "spec.json"))["job"])]
assert len(d0) == 1; f = load_fit(d0[0]); assert f["result"]["converged"]; U, Z = load_UZ(d0[0])
P = M.weighted_memberships(U, Z, {r: tuple(v) for r, v in f["result"]["relations"].items()})["article"]["P"]
H = np.load(RA + "openalex_rl694/stability.npz")["article"]
I = json.load(open(D.BUILD_A + "index.json"))
src = open("../corpus_statistics/subset_candidates.py").read(); ns = {}; exec(src[:src.index("GENERIC =")], ns); TOP = ns["TOP"]
WC = json.load(open(RA + "openalex_rl694/works_concepts.json")); art_w = [WC["pmcid_to_work"][p] for p in I["articles"]]
rec = [TOP[w] for w in art_w]; N = len(rec)
pscore = np.array([r["primary"]["score"] for r in rec]); unc = pscore < 0.5
main = P.argmax(1); top = P.max(1)
print("articles", N, "uncertain main topic", int(unc.sum()))

def chi2(T):
    E = T.sum(1, keepdims=True) * T.sum(0, keepdims=True) / T.sum(); m = E > 0
    return float((((T - E) ** 2)[m] / E[m]).sum())
def inertias(T):
    n = T.sum(); r = T.sum(1) / n; c = T.sum(0) / n; m = c > 0; Dl = T[:, m] / T.sum(1, keepdims=True) - c[m]
    return float((r[:, None] * Dl ** 2).sum()), float((r[:, None] * Dl ** 2 / c[m]).sum())
def tab(lab, W, G):  # lab: group per article; W: (n, C) weights per category
    T = np.zeros((G, W.shape[1])); np.add.at(T, lab, W); return T
def perm(lab, W, G, stat):
    obs = stat(tab(lab, W, G)); nul = np.array([stat(tab(rng.permutation(lab), W, G)) for _ in range(NPERM)])
    obs_a = np.atleast_1d(obs); nul = nul.reshape(NPERM, -1)
    return obs_a, nul, [(1 + (nul[:, i] >= obs_a[i]).sum()) / (NPERM + 1) for i in range(len(obs_a))]
def diffs(lab, W, G):
    T = tab(lab, W, G); sh = T / T.sum(1, keepdims=True); d = 100 * (sh - T.sum(0) / T.sum())
    pos = [np.where(lab == g)[0] for g in range(G)]; bt = []
    for _ in range(NBOOT):
        b = np.concatenate([rng.choice(p, len(p)) for p in pos]); Tb = tab(lab[b], W[b], G)
        bt.append(100 * (Tb / Tb.sum(1, keepdims=True) - Tb.sum(0) / Tb.sum()))
    bt = np.array(bt); return T, 100 * sh, d, np.percentile(bt, 2.5, 0), np.percentile(bt, 97.5, 0)
def bh(p):
    p = np.asarray(p); o = np.argsort(p); m = len(p); q = np.empty(m)
    q[o] = np.minimum.accumulate((p[o] * m / np.arange(1, m + 1))[::-1])[::-1]; return np.minimum(q, 1)

def cat_of(r, t):
    if t is None: return "no runner-up"
    if t["subfield"]["id"] == r["primary"]["subfield"]["id"]: return "same subfield"
    if t["field"]["id"] == r["primary"]["field"]["id"]: return "same field, other subfield"
    return t["field"]["name"]
second = [r["topics"][1] if len(r["topics"]) > 1 else None for r in rec]
third = [r["topics"][2] if len(r["topics"]) > 2 else None for r in rec]
raw_cat = np.array([cat_of(r, s) for r, s in zip(rec, second)])
R = dict(n_articles=N, n_uncertain=int(unc.sum()))
prim_field = Counter(r["primary"]["field"]["name"] for r, u in zip(rec, unc) if u)
R["primary_field_uncertain_all"] = dict(prim_field)

def stable(th): return (top >= th) & (H >= GATE)
res = {}
for th in (0.5, 0.75, 0.9):
    st = stable(th); idx = np.where(st)[0]; lab = main[idx]; out = dict(n=int(len(idx)), per_community=np.bincount(lab, minlength=K).tolist())
    # A
    W = np.c_[unc[idx], ~unc[idx]].astype(float)
    obs, nul, p = perm(lab, W, K, chi2)
    T, sh, d, lo, hi = diffs(lab, W, K)
    out["A"] = dict(chi2=float(obs[0]), null_mean=float(nul[:, 0].mean()), null_95=float(np.percentile(nul[:, 0], 95)), p=float(p[0]),
                    n_uncertain=T[:, 0].astype(int).tolist(), share=sh[:, 0].tolist(), diff_pp=d[:, 0].tolist(), lo=lo[:, 0].tolist(), hi=hi[:, 0].tolist(),
                    share_all=float(100 * T[:, 0].sum() / T.sum()))
    # B
    iu = idx[unc[idx]]; labu = main[iu]; cats_u = raw_cat[iu]
    if th == 0.5:
        cnt = Counter(cats_u); keep_f = sorted([c for c, v in cnt.items() if v >= 5 and c not in ("same subfield", "same field, other subfield", "no runner-up")], key=lambda c: -cnt[c])
        CATS = keep_f + ["other fields", "same field, other subfield", "same subfield"] + (["no runner-up"] if "no runner-up" in cnt else [])
    def cat_final(c): return c if c in CATS else ("other fields" if c not in ("no runner-up",) else c)
    CI = {c: j for j, c in enumerate(CATS)}
    Wb = np.zeros((len(iu), len(CATS))); Wb[np.arange(len(iu)), [CI[cat_final(c)] for c in cats_u]] = 1
    obs, nul, p = perm(labu, Wb, K, inertias)
    T, sh, d, lo, hi = diffs(labu, Wb, K)
    # check: 2nd and 3rd topics weighted by score
    Wc = np.zeros_like(Wb)
    for a, i in enumerate(iu):
        for t in (second[i], third[i]):
            if t is not None: Wc[a, CI[cat_final(cat_of(rec[i], t))]] += t["score"]
        s_ = Wc[a].sum(); Wc[a] = Wc[a] / s_ if s_ > 0 else Wc[a]
        if s_ == 0: Wc[a, CI.get("no runner-up", 0)] = 1
    obs_c, nul_c, p_c = perm(labu, Wc, K, inertias)
    Tc = tab(labu, Wc, K)
    out["B"] = dict(n=int(len(iu)), per_community=np.bincount(labu, minlength=K).tolist(), categories=CATS, counts=T.astype(int).tolist(),
                    share=sh.tolist(), diff_pp=d.tolist(), lo=lo.tolist(), hi=hi.tolist(), share_all=(100 * T.sum(0) / T.sum()).tolist(),
                    nsca=dict(obs=float(obs[0]), null_mean=float(nul[:, 0].mean()), null_95=float(np.percentile(nul[:, 0], 95)), p=float(p[0])),
                    ca=dict(obs=float(obs[1]), null_mean=float(nul[:, 1].mean()), null_95=float(np.percentile(nul[:, 1], 95)), p=float(p[1])),
                    check_weighted=dict(share=(100 * Tc / Tc.sum(1, keepdims=True)).tolist(), nsca_p=float(p_c[0]), ca_p=float(p_c[1]),
                                        nsca_obs=float(obs_c[0]), nsca_null_mean=float(nul_c[:, 0].mean()), ca_obs=float(obs_c[1]), ca_null_mean=float(nul_c[:, 1].mean())))
    if th == 0.5:
        # C
        C = {}
        for k in range(K):
            ik = iu[labu == k]
            pt = Counter((rec[i]["primary"]["name"], second[i]["name"] if second[i] else "—") for i in ik)
            pc = Counter((rec[i]["primary"]["name"], cat_final(raw_cat[i])) for i in ik)
            C[f"c{k}"] = dict(topic_pairs=[[a, b, v] for (a, b), v in pt.most_common(8)], category_pairs=[[a, b, v] for (a, b), v in pc.most_common(8)],
                              distinct_topic_pairs=len(pt), articles=int(len(ik)))
        out["C"] = C
        out["second_score_median"] = float(np.median([second[i]["score"] for i in iu if second[i]]))
    res[str(th)] = out

# D (theta 0.5, all articles)
grp = np.where(top < 0.5, 2, np.where(H >= GATE, 0, 1)); GN = ["stable main community", "unstable main community", "no clear main community"]
W = np.c_[unc, ~unc].astype(float); obs, nul, p = perm(grp, W, 3, chi2); T, sh, d, lo, hi = diffs(grp, W, 3)
R["D"] = dict(groups=GN, n=np.bincount(grp, minlength=3).tolist(), n_uncertain=T[:, 0].astype(int).tolist(), share=sh[:, 0].tolist(),
              diff_pp=d[:, 0].tolist(), lo=lo[:, 0].tolist(), hi=hi[:, 0].tolist(), share_all=float(100 * unc.mean()),
              chi2=float(obs[0]), null_mean=float(nul[:, 0].mean()), null_95=float(np.percentile(nul[:, 0], 95)), p=float(p[0]))
m5 = res["0.5"]
for meth in ("nsca", "ca"):
    q = bh([m5["A"]["p"], m5["B"][meth]["p"], R["D"]["p"]]); R[f"bh_{meth}"] = dict(A=float(q[0]), B=float(q[1]), D=float(q[2]))
R["theta"] = res
json.dump(R, open(O + "runnerup_rl713.json", "w"), indent=1)

# figure: B heatmap (share of each main community's articles per runner-up category; colour = difference from all)
B = m5["B"]; S_ = np.array(B["share"]); Dd = np.array(B["diff_pp"]); cats = B["categories"]
cmap = LinearSegmentedColormap.from_list("dv", ["#2166AC", "#F2F2F2", "#B2182B"]); vm = np.abs(Dd).max()
fig, ax = plt.subplots(figsize=(7.6, 0.6 + 0.42 * len(cats) + 1.4))
im = ax.imshow(Dd.T, cmap=cmap, vmin=-vm, vmax=vm, aspect="auto")
for j in range(len(cats)):
    for k in range(K):
        ax.text(k, j, f"{S_[k, j]:.0f} %\n({B['counts'][k][j]})", ha="center", va="center", fontsize=7.5, color="#1a1a1a")
ax.set_xticks(range(K)); ax.set_xticklabels([f"c{k}\n({B['per_community'][k]} art.)" for k in range(K)]); ax.xaxis.tick_top()
ax.set_yticks(range(len(cats))); ax.set_yticklabels([f"{c} ({100 * B['share_all'][j]:.0f} %)" if False else f"{c} ({B['share_all'][j]:.0f} % of all)" for j, c in enumerate(cats)], fontsize=8)
cb = fig.colorbar(im, ax=ax, fraction=.05, pad=.02); cb.set_label("difference from all 152 articles (pp)", fontsize=8)
ax.set_title(f"Runner-up topic of stable main community articles\nwith an uncertain main topic (n {B['n']})\n"
             "cell: share of the articles whose main community is c0…c3\n(number of articles); colour: difference from all", fontsize=8.5, loc="left")
for s_ in ax.spines.values(): s_.set_visible(False)
plt.tight_layout(); plt.savefig(FIG + "openalex_rl713_runnerup.png", dpi=120)
plt.savefig("reports/openalex_ca_vs_nsca/fig6_runnerup_heatmap.png", dpi=120); plt.close()

# report
L = ["# OpenAlex step 3: runner-up topics and membership certainty (RL-713)", "",
     f"Articles {N}; with an uncertain main topic (primary-topic score < 0.5) {int(unc.sum())}. Primary field of these: {dict(prim_field)}.", ""]
for th, o in res.items():
    A = o["A"]; L += [f"## θ {th}: stable main community articles {o['n']} (c0–c3 {o['per_community']})", "",
        f"**A.** uncertain main topic: " + "; ".join(f"c{k} {A['n_uncertain'][k]} ({A['share'][k]:.1f} %, {A['diff_pp'][k]:+.1f} pp [{A['lo'][k]:+.1f}, {A['hi'][k]:+.1f}])" for k in range(K))
        + f"; all {A['share_all']:.1f} %. chi-square {A['chi2']:.2f} (shuffle mean {A['null_mean']:.2f}, 95th {A['null_95']:.2f}), p {A['p']:.4f}", ""]
    B = o["B"]; L += [f"**B.** n {B['n']} (c0–c3 {B['per_community']}); NSCA inertia {B['nsca']['obs']:.4f} (shuffle mean {B['nsca']['null_mean']:.4f}, 95th {B['nsca']['null_95']:.4f}), p {B['nsca']['p']:.4f}; "
        f"simple CA inertia {B['ca']['obs']:.4f} (shuffle mean {B['ca']['null_mean']:.4f}, 95th {B['ca']['null_95']:.4f}), p {B['ca']['p']:.4f}. "
        f"Check (2nd + 3rd, score-weighted): NSCA p {B['check_weighted']['nsca_p']:.4f}, simple CA p {B['check_weighted']['ca_p']:.4f}.", "",
        "| Category | all % | " + " | ".join(f"c{k} share % (n); diff pp [95 %]" for k in range(K)) + " |", "|---|---|" + "---|" * K]
    for j, c in enumerate(B["categories"]):
        L.append(f"| {c} | {B['share_all'][j]:.1f} | " + " | ".join(f"{B['share'][k][j]:.1f} ({B['counts'][k][j]}); {B['diff_pp'][k][j]:+.1f} [{B['lo'][k][j]:+.1f}, {B['hi'][k][j]:+.1f}]" for k in range(K)) + " |")
    L.append("")
Dd_ = R["D"]; L += ["## D (θ 0.5, all articles)", "", "; ".join(f"{g}: {Dd_['n_uncertain'][i]} of {Dd_['n'][i]} ({Dd_['share'][i]:.1f} %, {Dd_['diff_pp'][i]:+.1f} pp [{Dd_['lo'][i]:+.1f}, {Dd_['hi'][i]:+.1f}])" for i, g in enumerate(GN))
      + f"; all {Dd_['share_all']:.1f} %. chi-square {Dd_['chi2']:.2f} (shuffle mean {Dd_['null_mean']:.2f}, 95th {Dd_['null_95']:.2f}), p {Dd_['p']:.4f}", "",
      f"BH over A, B, D: with B NSCA {R['bh_nsca']}; with B simple CA {R['bh_ca']}", "", "## C (θ 0.5)", ""]
for k, c in m5["C"].items():
    L += [f"**{k}** ({c['articles']} articles, {c['distinct_topic_pairs']} distinct topic pairs). Topic pairs: " + "; ".join(f"{a} → {b} ({v})" for a, b, v in c["topic_pairs"]),
          "Primary topic → runner-up category: " + "; ".join(f"{a} → {b} ({v})" for a, b, v in c["category_pairs"]), ""]
open(O + "runnerup_rl713.md", "w").write("\n".join(L) + "\n"); print("\n".join(L))
