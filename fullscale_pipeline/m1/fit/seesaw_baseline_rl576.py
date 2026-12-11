# RL-576 (saved fits only, no new fits). Owner 2026-12-11: "what do you mean by like for like comparison?" and "do we
# account for some baseline over and underreconstructions in pairs? Is it what we measure in the no-link worlds?"
# Part 1: single real fit vs single world fit (like-for-like form of the existence statistic, descriptive): per relation
#   pair, the largest pair score of each single real fit (50 = 10 hold-out groups x 5 seeds) vs each no-link world's
#   single fit (approach 2, 50 W0 worlds); per-fit p against the worlds (not independent; median shown descriptively).
# Part 2: per relational matrix and community pair, beta in the real fits vs the no-link worlds (median [q10, q90]):
#   the baseline under/over-reconstruction the pipeline produces without links.
# Output: fit/results/stage2/seesaw_baseline_rl576.log
import numpy as np
from fit.existence_step_rl572 import comparisons, real_fits, worlds_a2
rows = real_fits(2); W = [comparisons(o) for o in worlds_a2()]; R = [comparisons(o) for o in rows]
for rp in sorted(R[0]):
    single = np.array([max(c[rp].values()) for c in R if c[rp]])
    wmax = np.array([max(c[rp].values()) for c in W if c.get(rp)])
    cps = sorted({cp for c in R for cp in c[rp]})
    med = max(np.median([c[rp][cp] for c in R if cp in c[rp]]) for cp in cps)
    # per real fit p against worlds
    ps = np.array([(1 + (wmax >= s).sum()) / (len(wmax) + 1) for s in single])
    # rank-based comparison of the two distributions (share of real-world pairs where real > world)
    auc = np.mean(single[:, None] > wmax[None, :]) + 0.5 * np.mean(single[:, None] == wmax[None, :])
    print(f"{rp[0]:>20s} -> {rp[1]:<20s} max-of-medians {med:+.4f} | single real fits: median {np.median(single):+.4f} q10 {np.quantile(single,.1):+.4f} q90 {np.quantile(single,.9):+.4f}"
          f" | worlds median {np.median(wmax):+.4f} q95 {np.quantile(wmax,.95):+.4f} | median per-fit p {np.median(ps):.3f} | P(real fit > world) {auc:.2f}")

R = real_fits(2); W = worlds_a2()
rels = sorted(R[0]["seesaw"])
for r in rels:
    br = np.array([np.array(o["seesaw"][r]["beta"], float) for o in R])
    bw = np.array([np.array(o["seesaw"][r]["beta"], float) for o in W if r in o["seesaw"]])
    out = []
    for k in range(4):
        for l in range(k+1, 4):
            a, b = br[:, k, l], bw[:, k, l]
            a, b = a[np.isfinite(a)], b[np.isfinite(b)]
            if len(a) < 10 or len(b) < 10: continue
            out.append(f"{k}{l}: real {np.median(a):.3f} [{np.quantile(a,.1):.3f},{np.quantile(a,.9):.3f}] world {np.median(b):.3f} [{np.quantile(b,.1):.3f},{np.quantile(b,.9):.3f}]")
    print(r); [print("   ", x) for x in out]
