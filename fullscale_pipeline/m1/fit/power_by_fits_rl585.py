# RL-585: does a larger number of fits per world (M, same on the real side) raise the power of the stage-2 test?
# Same noise model as fit/power_stage2_rl584.py (stage-1 W2 fits; within-world residuals, shrunk world means), N 50 worlds,
# alpha 0.05, 3,000 simulated tests per delta; candidate pairs of both approaches plus one semantic pair.
import json, numpy as np
from fit.existence_step_rl572 import comparisons
rng = np.random.default_rng(585)
D = json.load(open("fit/results/degree_worlds/s1_readings_rl583.json"))
B = {tuple(k.split("|")): v for k, v in D["betas"].items()}
PAIRS = [(k, l) for k in range(4) for l in range(k + 1, 4)]
TARGETS = [("2", ("article_article", "article_affiliation")), ("1", ("author_article", "author_affiliation")),
           ("2", ("article_article", "child_article"))]
out = ["approach | ordered relation pair | M fits per world (and on the real side) | null sd | sd_real | between-world sd | MDE80 | power at delta 0.04 / 0.05"]
def sim(ms, E, M, n, fixed=None):
    S = np.empty(n)
    for i in range(n):
        w = fixed if fixed is not None else rng.integers(len(ms))
        S[i] = np.max(np.median(ms[w] + E[rng.integers(len(E), size=M)], axis=0))
    return S
for ap, rp in TARGETS:
    C = {(k[1], k[3]): comparisons(v) for k, v in B.items() if k[0] == ap and k[2] == "W2"}
    ws = sorted({w for w, _ in C})
    X = np.array([[[C[(w, f)][rp][p] for p in PAIRS] for f in ("A", "B")] for w in ws])
    m = X.mean(axis=1); E = ((X - m[:, None, :]) * np.sqrt(2)).reshape(-1, 6)
    vm = m.var(axis=0, ddof=1); fac = np.sqrt(np.clip(1 - (E ** 2).mean(0) / (2 * vm), 0, 1))
    ms = m.mean(0) + (m - m.mean(0)) * fac
    for M in (10, 20, 50, 100):
        null = sim(ms, E, M, 3000); med, sd = np.median(null), null.std(ddof=1)
        sdr = np.mean([sim(ms, E, M, 300, fixed=w).std(ddof=1) for w in range(len(ms))])
        between = np.std([np.median(sim(ms, E, M, 200, fixed=w)) for w in range(len(ms))], ddof=1)
        def power(d):
            return np.mean([(1 + (null[rng.integers(len(null), size=50)] >= med + d + rng.normal(0, sdr)).sum()) / 51 <= 0.05
                            for _ in range(3000)])
        mde = next((d for d in np.arange(0, 0.25, 0.005) if power(d) >= 0.8), np.nan)
        out.append(f"{ap} | {rp[0]} -> {rp[1]} | M {M:3d} | {sd:.3f} | {sdr:.3f} | {between:.3f} | {mde:.3f} | {power(0.04):.2f} / {power(0.05):.2f}")
open("fit/results/degree_worlds/power_by_fits_rl585.log", "w").write("\n".join(out) + "\n"); print("\n".join(out))
