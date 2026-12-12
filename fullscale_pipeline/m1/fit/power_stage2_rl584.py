# RL-584: approximate power of the stage-2 existence test (W2 worlds, 50 worlds x 10 fits vs a 10-fit real recipe),
# from the stage-1 W2 fits (10 worlds x 2 fits per approach) — saved measurements only, no fits.
# Model per ordered relation pair: s_{w,f}(k,l) = m_w(k,l) + e_{w,f}(k,l).
#  - within-world residual vectors e (all 6 community pairs together, so their correlation is kept): fit minus world mean,
#    times sqrt(2) (a residual from a 2-fit mean has half the variance of one fit's deviation);
#  - world means shrunk towards the grand mean so that their spread is the between-world part only:
#    factor sqrt(max(0, 1 - sigma_w^2 / (2 var(m)))) per community pair.
# Simulated world statistic S_w = max over pairs of the median over 10 fits (world drawn from the 10, residuals drawn from
# the pool). Real statistic under H1 = mu1 + the same within-world 10-fit noise (sd_real). Test: p = (1 + #{S_w >= S}) /
# (N + 1), reject if p <= alpha. Power = share of 4,000 simulated tests that reject, as a function of the shift
# delta = mu1 - median of the null S_w. Also: planted-link scale (approach 2, W0-type planted worlds, RL-503 job):
# median S at the planted relation pair minus the same pair's median in the rho 0 worlds.
import json, numpy as np
from fit.existence_step_rl572 import comparisons
rng = np.random.default_rng(584)
D = json.load(open("fit/results/degree_worlds/s1_readings_rl583.json"))
B = {tuple(k.split("|")): v for k, v in D["betas"].items()}
PAIRS = [(k, l) for k in range(4) for l in range(k + 1, 4)]
out = []
NSIM, N, ALPHA = 4000, 50, 0.05

def simulate(m, E, n_fits, n, fixed=None):
    W = len(m); S = np.empty(n)
    for i in range(n):
        w = fixed if fixed is not None else rng.integers(W)
        e = E[rng.integers(len(E), size=n_fits)]
        S[i] = np.max(np.median(m[w] + e, axis=0))
    return S

for ap in ("2", "1"):
    out.append(f"===== approach {ap} (W2) =====")
    out.append(f"{'ordered relation pair':45s} {'null med':>8s} {'null sd':>7s} {'q95':>7s} {'sd_real':>7s} "
               f"{'MDE80':>6s} {'MDE80/sd':>8s} {'power at delta = 0.01 / 0.02 / 0.04':>36s}")
    C = {(k[1], k[3]): comparisons(v) for k, v in B.items() if k[0] == ap and k[2] == "W2"}
    rps = sorted({rp for c in C.values() for rp in c})
    for rp in rps:
        ws = sorted({w for w, _ in C})
        X = np.array([[[C[(w, f)][rp].get(p, np.nan) for p in PAIRS] for f in ("A", "B")] for w in ws])  # W x 2 x 6
        if np.isnan(X).any():
            ok = ~np.isnan(X).any(axis=(1, 2)); X = X[ok]
        m = X.mean(axis=1)
        E = ((X - m[:, None, :]) * np.sqrt(2)).reshape(-1, 6)
        sw2 = (E ** 2).mean(axis=0)
        vm = m.var(axis=0, ddof=1)
        fac = np.sqrt(np.clip(1 - sw2 / (2 * np.where(vm > 0, vm, np.inf)), 0, 1))
        ms = m.mean(axis=0) + (m - m.mean(axis=0)) * fac
        null = simulate(ms, E, 10, 4000)
        med, sd, q95 = np.median(null), null.std(ddof=1), np.quantile(null, .95)
        sdr = np.mean([simulate(ms, E, 10, 400, fixed=w).std(ddof=1) for w in range(len(ms))])
        def power(delta):
            rej = 0
            for _ in range(NSIM):
                Sw = null[rng.integers(len(null), size=N)]
                Sr = med + delta + rng.normal(0, sdr)
                rej += (1 + (Sw >= Sr).sum()) / (N + 1) <= ALPHA
            return rej / NSIM
        grid = np.arange(0, 0.2001, 0.0025); pw = []
        for dl in grid:
            pw.append(power(dl))
            if pw[-1] >= 0.8: break
        mde = grid[len(pw) - 1] if pw[-1] >= 0.8 else np.nan
        p3 = [power(x) for x in (0.01, 0.02, 0.04)]
        out.append(f"{rp[0] + ' -> ' + rp[1]:45s} {med:+8.3f} {sd:7.3f} {q95:+7.3f} {sdr:7.3f} {mde:6.3f} "
                   f"{mde / sd:8.1f}   {p3[0]:.2f} / {p3[1]:.2f} / {p3[2]:.2f}")
    out.append(f"(size check: power at delta 0 should be about alpha = {ALPHA}; it is exactly the share of tests with p <= alpha)")

# planted-link scale (approach 2, fitted truth, production start, density 1; W0-type worlds)
P = json.load(open("fit/results/planted_offdiag/community_link_readings.json"))["per_fit"]
sel = [o for o in P if o["world"].get("truth") == "fitted" and o["world"].get("start") == "production"
       and float(o["world"].get("density", 1)) == 1.0]
base = {}
for o in sel:
    if o["world"]["link_relation"] == "none":
        for rp, d in comparisons(o).items():
            if d: base.setdefault(rp, []).append(max(d.values()))
out.append("\n===== planted-link scale (approach 2, W0-type planted worlds, 20 fits per cell, rho 0: 50 fits) =====")
out.append("link relation r1, rho: for the r2 with the largest shift, median S(rho) - median S(0) at r1 -> r2 [share of fits with S above the rho-0 q95]")
for lr in ("article_affiliation", "article_article", "article_journal", "child_article", "parent_child"):
    for rho in (0.1, 0.3, 0.6):
        oo = [o for o in sel if o["world"]["link_relation"] == lr and o["world"]["rho"] == rho]
        best = None
        for rp in base:
            if rp[0] != lr: continue
            S = [max(comparisons(o)[rp].values()) for o in oo if comparisons(o).get(rp)]
            if not S: continue
            sh = np.median(S) - np.median(base[rp]); hit = np.mean(np.array(S) > np.quantile(base[rp], .95))
            if best is None or sh > best[1]: best = (rp[1], sh, hit)
        if best: out.append(f"  {lr:20s} rho {rho:.1f}: -> {best[0]:20s} shift {best[1]:+.3f} [{best[2]:.2f}]")
open("fit/results/degree_worlds/power_stage2_rl584.log", "w").write("\n".join(out) + "\n"); print("\n".join(out))
