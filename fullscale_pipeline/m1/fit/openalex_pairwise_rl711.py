"""RL-711: pairwise permutation tests of primary-topic distributions between articles with different main communities (owner approved
2026-12-20: "yes, run the six pairwise permutation tests"; design RL-710).
Articles: the RL-705 table (stable main community articles with a certain main topic; rows c0-c3 = articles whose main community is k;
87 primary topics). For each of the six pairs (k, l): the two-row table of their articles; topics absent from both rows dropped.
Statistic, both methods (the main method is not chosen yet):
  NSCA total inertia      sum_rows r_row sum_t d_row,t^2           (d = row share - share among the pair's articles)
  simple CA total inertia sum_rows r_row sum_t d_row,t^2 / c_t     (= Pearson chi-square / number of the pair's articles)
Null: the main community shuffled among the pair's articles, both row sizes kept, 10,000 times; p = (1 + #null >= observed) / 10,001.
Benjamini-Hochberg across the six pairs, separately per method. Effect sizes: NSCA tau of the pair (inertia / (1 - sum c_t^2)) against its
shuffle mean; simple CA inertia against its shuffle mean.
Topics behind each difference: share among k minus share among l in percentage points, 95 % bootstrap interval (2,000 resamples within
each row); listed by their share of the pair's NSCA inertia and of the pair's simple CA inertia.
Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/openalex_pairwise_rl711.py  (about a minute)
  -> RDS _analysis/openalex_rl711/pairwise_rl711.{json,md}; figure reports/openalex_ca_vs_nsca/fig5_pairwise_shuffle.png (for the note)"""
import os, json, itertools
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
RA = "/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4/_analysis/"; O = RA + "openalex_rl711/"; os.makedirs(O, exist_ok=True)
FIG = "reports/openalex_ca_vs_nsca/"; NPERM = 10000; NBOOT = 2000; rng = np.random.default_rng(7111)
S = json.load(open(RA + "openalex_rl705/nsca_rl705.json")); topics = S["topics"]; T = np.array(S["main"]["counts"]).astype(int); K, J = T.shape
arts = [np.repeat(np.arange(J), T[k]) for k in range(K)]          # primary topic of each article, per row

def stats(t0, t1):
    """t0, t1: topic count vectors of the two rows (only topics present in the pair)."""
    n0, n1 = t0.sum(), t1.sum(); n = n0 + n1; c = (t0 + t1) / n; r = np.array([n0, n1]) / n
    d = np.vstack([t0 / n0 - c, t1 / n1 - c])
    nsca = float((r[:, None] * d ** 2).sum()); ca = float((r[:, None] * d ** 2 / c).sum())
    return nsca, ca, nsca / (1 - (c ** 2).sum())

def bh(p):
    p = np.asarray(p); o = np.argsort(p); m = len(p); q = np.empty(m)
    q[o] = np.minimum.accumulate((p[o] * m / np.arange(1, m + 1))[::-1])[::-1]
    return np.minimum(q, 1)

res = []; nulls = {}
for k, l in itertools.combinations(range(K), 2):
    keep = (T[k] + T[l]) > 0; idx = np.where(keep)[0]; Jp = len(idx); remap = -np.ones(J, int); remap[idx] = np.arange(Jp)
    a = remap[np.r_[arts[k], arts[l]]]; nk_, nl_ = len(arts[k]), len(arts[l]); lab = np.r_[np.zeros(nk_, int), np.ones(nl_, int)]
    tk, tl = np.bincount(a[:nk_], minlength=Jp), np.bincount(a[nk_:], minlength=Jp)
    obs = stats(tk, tl)
    nul = np.empty((NPERM, 3))
    for b in range(NPERM):
        pl = rng.permutation(lab); nul[b] = stats(np.bincount(a[pl == 0], minlength=Jp), np.bincount(a[pl == 1], minlength=Jp))
    nulls[(k, l)] = nul
    p = [(1 + (nul[:, i] >= obs[i]).sum()) / (NPERM + 1) for i in range(2)]
    # topics behind the difference
    diff = 100 * (tk / nk_ - tl / nl_); bt = np.empty((NBOOT, Jp))
    for b in range(NBOOT):
        bk = np.bincount(a[:nk_][rng.integers(0, nk_, nk_)], minlength=Jp); bl = np.bincount(a[nk_:][rng.integers(0, nl_, nl_)], minlength=Jp)
        bt[b] = 100 * (bk / nk_ - bl / nl_)
    lo, hi = np.percentile(bt, 2.5, 0), np.percentile(bt, 97.5, 0)
    n = nk_ + nl_; c = (tk + tl) / n; r0, r1 = nk_ / n, nl_ / n
    ctr_nsca = (r0 * (tk / nk_ - c) ** 2 + r1 * (tl / nl_ - c) ** 2); ctr_ca = ctr_nsca / c
    ctr_nsca, ctr_ca = ctr_nsca / ctr_nsca.sum(), ctr_ca / ctr_ca.sum()
    def top(ctr):
        return [dict(topic=topics[idx[j]], n=int(tk[j] + tl[j]), share_k=float(100 * tk[j] / nk_), share_l=float(100 * tl[j] / nl_),
                     diff_pp=float(diff[j]), lo=float(lo[j]), hi=float(hi[j]), ctr=float(ctr[j])) for j in np.argsort(-ctr)[:8]]
    small = (tk + tl) < 10
    res.append(dict(pair=f"c{k}–c{l}", n=[int(nk_), int(nl_)], topics=int(Jp),
                    nsca=dict(obs=obs[0], null_mean=float(nul[:, 0].mean()), null_95=float(np.percentile(nul[:, 0], 95)), p=float(p[0]),
                              tau=obs[2], tau_null_mean=float(nul[:, 2].mean()), small_share=float(ctr_nsca[small].sum())),
                    ca=dict(obs=obs[1], null_mean=float(nul[:, 1].mean()), null_95=float(np.percentile(nul[:, 1], 95)), p=float(p[1]),
                            chi2=obs[1] * n, small_share=float(ctr_ca[small].sum())),
                    top_nsca=top(ctr_nsca), top_ca=top(ctr_ca)))
for m in ("nsca", "ca"):
    q = bh([r[m]["p"] for r in res])
    for r, qq in zip(res, q): r[m]["p_bh"] = float(qq)
json.dump(res, open(O + "pairwise_rl711.json", "w"), indent=1)

# figure: null distributions with the observed value
fig, axs = plt.subplots(2, 6, figsize=(17, 5.6))
for i, r in enumerate(res):
    k, l = int(r["pair"][1]), int(r["pair"][-1]); nul = nulls[(k, l)]
    for row, (m, col, lab) in enumerate([("nsca", 0, "NSCA total inertia"), ("ca", 1, "simple CA total inertia")]):
        ax = axs[row, i]; ax.hist(nul[:, col], bins=40, color="#9a9a9a")
        ax.axvline(r[m]["obs"], color="#B2182B", lw=2); ax.set_title(f"{r['pair']}: p {r[m]['p']:.4f}", fontsize=9)
        ax.set_xlabel(lab, fontsize=8); ax.tick_params(labelsize=7)
        if r[m]["obs"] > ax.get_xlim()[1]: ax.set_xlim(right=r[m]["obs"] * 1.05)
fig.suptitle("Pairwise permutation tests, one column per pair of main communities: total inertia of the two-row table under 10,000 shuffles of the main community\n"
             "among the pair's articles (grey) and observed (red line). Top: NSCA; bottom: simple CA. p = share of shuffles reaching the observed value (0.0001 = smallest possible).", fontsize=9.5)
plt.tight_layout(); plt.savefig(FIG + "fig5_pairwise_shuffle.png", dpi=110); plt.close()

L = ["# Pairwise permutation tests of primary-topic distributions (RL-711)", "",
     "| Pair | Articles | Topics | NSCA inertia | null mean / 95th | p | p BH | tau | tau null mean | simple CA inertia | null mean / 95th | p | p BH | small-topic share NSCA / CA |",
     "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
for r in res:
    a, b = r["nsca"], r["ca"]
    L.append(f"| {r['pair']} | {r['n'][0]} + {r['n'][1]} | {r['topics']} | {a['obs']:.4f} | {a['null_mean']:.4f} / {a['null_95']:.4f} | {a['p']:.4f} | {a['p_bh']:.4f} | "
             f"{a['tau']:.4f} | {a['tau_null_mean']:.4f} | {b['obs']:.3f} | {b['null_mean']:.3f} / {b['null_95']:.3f} | {b['p']:.4f} | {b['p_bh']:.4f} | "
             f"{100 * a['small_share']:.1f} / {100 * b['small_share']:.1f} % |")
for r in res:
    for m in ("nsca", "ca"):
        L += ["", f"**{r['pair']}, topics with the largest shares of the {m.upper()} inertia** (share k / share l, difference pp [95 % bootstrap], share of inertia):"]
        L += [f"- {t['topic']} ({t['n']}): {t['share_k']:.1f} / {t['share_l']:.1f} %, {t['diff_pp']:+.1f} [{t['lo']:+.1f}, {t['hi']:+.1f}], {100 * t['ctr']:.1f} %" for t in r["top_" + m]]
open(O + "pairwise_rl711.md", "w").write("\n".join(L) + "\n"); print("\n".join(L[:10]))
