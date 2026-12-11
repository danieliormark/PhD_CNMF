# RL-580 (no fits). Owner 2026-12-11: "under b you mentioned that a typical article is brought back. How huge is variance
# of typicality in the source data and what happens to the non-typical articles?"
# Real data (article×article approach, hold-out group 0, values on the real data's scale): per article, tie count n_i,
# value total T_i, mean value per tie; how much of the variation in T_i is explained by the article's own tie count and
# its partners' tie counts (what option (b) can reproduce). W2 worlds 1-5, article×article only, with the production
# chain (50 sweeps, same seeds as make_world): options (a) carry and (b) rank on the SAME tie arrangement (only values
# differ). Per article: world total / real total, by band of real tie count and by band of the article's "atypicality"
# = log(real total / total predicted from tie counts), predicted by a least-squares fit of log value per tie on
# log(n_i n_j) over the real ties (the association option (b) keeps).
# Output: fit/results/degree_worlds/aa_value_typicality_rl580.log
import numpy as np
from fit import data as D
from fit import planted_offdiag as P
from fit.degree_worlds import draw_relation, real_ties

build = D.Build()
trial = D.fit_data(build, 2, group=0)
td = next(t for t in trial if t.name == "article_article")
r0, c0, v0 = real_ties(td)
N = td.shape[0]
n = np.bincount(np.r_[r0, c0], minlength=N)
T = np.bincount(np.r_[r0, c0], np.r_[v0, v0], minlength=N)
art = np.nonzero(n > 0)[0]
lp = np.log(n[r0] * n[c0]); lv = np.log(v0)
b1, b0 = np.polyfit(lp, lv, 1)
pred_tie = np.exp(b0 + b1 * lp)
Tp = np.bincount(np.r_[r0, c0], np.r_[pred_tie, pred_tie], minlength=N)
aty = np.log(T[art] / Tp[art])
out = []
q = lambda x: f"median {np.median(x):.3g} [q10 {np.quantile(x, .1):.3g}, q90 {np.quantile(x, .9):.3g}]"
out.append(f"real article×article: {len(r0)} edges, {len(art)} articles with ties")
out.append(f"  tie count per article: {q(n[art])}; max {n[art].max()}")
out.append(f"  value total per article (real scale): {q(T[art])}; q90/q10 ratio {np.quantile(T[art], .9) / np.quantile(T[art], .1):.1f}")
out.append(f"  mean value per tie: {q(T[art] / n[art])}")
out.append(f"  log value per tie vs log(n_i n_j): slope {b1:.3f}, R² {1 - np.var(lv - (b0 + b1 * lp)) / np.var(lv):.3f}, corr {np.corrcoef(lp, lv)[0, 1]:.3f}")
out.append(f"  log total explained by the tie-count prediction: R² {1 - np.var(np.log(T[art]) - np.log(Tp[art])) / np.var(np.log(T[art])):.3f}")
out.append(f"  atypicality log(T / T_pred): sd {aty.std():.3f}; {q(aty)}; share |aty| > log 2: {np.mean(np.abs(aty) > np.log(2)):.3f}")
bands_n = [(1, 1), (2, 2), (3, 5), (6, 10**6)]
qa = np.quantile(aty, [0.1, 0.25, 0.75, 0.9])
bands_a = [(-np.inf, qa[0], "lowest 10 %"), (qa[0], qa[1], "10–25 %"), (qa[1], qa[2], "middle 50 %"), (qa[2], qa[3], "75–90 %"), (qa[3], np.inf, "highest 10 %")]
res = {"carry": [], "rank": []}
for ws in range(1, 6):
    U, Z, _ = P.fitted_truth(ws, 4, 2)
    missing = np.nonzero(~td.obs_row_mask)[0]
    ua = U["article"].copy(); ua[missing] = 0.0
    rs = int(1_000 * ws + sum(map(ord, td.name)))
    s = P.calibrate_scale(ua, Z[td.name], U["article"], len(td.tie_row) + len(td.hid_tie_row), rs, same_facet=True)
    for opt in ("carry", "rank"):
        r, c, v, _ = draw_relation(td, ua, Z[td.name], U["article"], s, 50, "real", 40_000 + rs, aa_values=opt)
        Tw = np.bincount(r, v, minlength=N)                     # both directions stored: one per (row) end
        res[opt].append(Tw[art] / T[art])
out.append("world / real value total per article, W2 worlds 1-5 pooled (world-to-world range of the median in brackets)")
for opt in ("carry", "rank"):
    R = np.array(res[opt]); allr = R.ravel()
    out.append(f" option {opt}: all articles {q(allr)}; share within ×/÷ 2 of real {np.mean((allr > .5) & (allr < 2)):.3f}; "
               f"world medians {np.median(R, 1).min():.2f}–{np.median(R, 1).max():.2f}")
    for lo, hi in bands_n:
        k = (n[art] >= lo) & (n[art] <= hi); x = R[:, k].ravel()
        out.append(f"   tie count {lo}-{hi if hi < 10**6 else '+'} ({k.sum()} articles): {q(x)}; within ×/÷ 2 {np.mean((x > .5) & (x < 2)):.3f}")
    for lo, hi, lab in bands_a:
        k = (aty > lo) & (aty <= hi); x = R[:, k].ravel()
        out.append(f"   atypicality {lab} ({k.sum()} articles, aty {np.median(aty[k]):+.2f}): {q(x)}; within ×/÷ 2 {np.mean((x > .5) & (x < 2)):.3f}")
txt = "\n".join(out); print(txt)
open("fit/results/degree_worlds/aa_value_typicality_rl580.log", "w").write(txt + "\n")
