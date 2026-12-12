# RL-590: largest pair score S vs summed seesaw score S_sum vs per-dimension seesaw score (statistic: largest over
# dimensions, S_dim = max_k s_k) — no-link spread and detection, saved fits only (owner 2026-12-12: "you can compare the
# largest pair score, the summed seesaw score and the per-dimension seesaw score on the saved planted and stage-1 W2
# fits (detection and no-link spread, no new fits)"; concepts approved the same day).
# Recipe form of every measure (as the largest pair score, RL-572): per community pair the median of s{k,l} over the fits,
# then  S = max_{k<l} med{k,l};  S_sum = sum_{k<l} max(0, med{k,l});  s_k = sum_{l!=k} max(0, med{k,l}), S_dim = max_k s_k.
# (A) No-link spread: stage-1 W2 fits (10 worlds x 2 fits per approach), noise model of RL-584 (world means shrunk to the
#     between-world part, within-world residual vectors of the 6 pairs drawn jointly), M 50 fits per world and on the real
#     side, N 50 worlds, alpha 0.05: null median, sd, sd_real, MDE80 per measure and ordered relation pair.
# (B) Detection: planted worlds with links at pairs {0,1} and {2,3} of relation r1 (W0-type; approach 2 RL-503 job,
#     fitted truth, 20 fits per link relation x rho; approach 1 RL-518 arm, author x article link rho 0.3, 10 fits) vs the
#     same job's no-link worlds: shift delta = measure(link fits) - measure(no-link fits) in recipe form; power of the
#     stage-2 test for that shift = W2 null of (A) + delta. Location: share of planted fits whose largest pair (single
#     fit) is a planted pair (chance 2/6).
import json, glob, sys, numpy as np
from multiprocessing import Pool
from fit.existence_step_rl572 import comparisons
rng = np.random.default_rng(590)
PAIRS = [(k, l) for k in range(4) for l in range(k + 1, 4)]
PLANTED = {(0, 1), (2, 3)}
M_FITS, N, ALPHA = 50, 50, 0.05

def measures(med):
    """med: (..., 6) per-pair medians -> dict of the three measures."""
    pos = np.maximum(med, 0)
    sk = np.stack([pos[..., [i for i, p in enumerate(PAIRS) if k in p]].sum(-1) for k in range(4)], -1)
    return {"S": med.max(-1), "S_sum": pos.sum(-1), "S_dim": sk.max(-1)}

def null_model(X):
    m = X.mean(1); E = ((X - m[:, None, :]) * np.sqrt(2)).reshape(-1, 6)
    vm = m.var(0, ddof=1); fac = np.sqrt(np.clip(1 - (E ** 2).mean(0) / (2 * np.where(vm > 0, vm, np.inf)), 0, 1))
    return m.mean(0) + (m - m.mean(0)) * fac, E

def sim(ms, E, n, fixed=None):
    w = rng.integers(len(ms), size=n) if fixed is None else np.full(n, fixed)
    e = E[rng.integers(len(E), size=(n, M_FITS))]
    return np.median(ms[w][:, None, :] + e, axis=1)

def power(null, med0, sdr, delta, nsim=3000):
    Sw = null[rng.integers(len(null), size=(nsim, N))]
    Sr = med0 + delta + rng.normal(0, sdr, nsim)
    return float(np.mean((1 + (Sw >= Sr[:, None]).sum(1)) / (N + 1) <= ALPHA))

def w2_fits(ap):
    D = json.load(open("fit/results/degree_worlds/s1_readings_rl583.json"))
    B = {tuple(k.split("|")): v for k, v in D["betas"].items()}
    return {(int(k[1]), k[3]): comparisons(v) for k, v in B.items() if k[0] == ap and k[2] == "W2"}

def a1_planted(d):
    from fit.community_link_readings import unit_planted
    o = unit_planted(d)
    return {"world": o["world"], "comp": comparisons(o)}

out = []
NULL = {}
for ap in ("2", "1"):
    C = w2_fits(ap); ws = sorted({w for w, _ in C})
    out.append(f"===== (A) no-link spread, W2, approach {ap}, M {M_FITS}, N {N} =====")
    out.append("ordered relation pair | measure: null median, null sd, sd_real, MDE80")
    for rp in sorted({rp for c in C.values() for rp in c}):
        X = np.array([[[C[(w, f)][rp].get(p, np.nan) for p in PAIRS] for f in ("A", "B")] for w in ws])
        X = X[~np.isnan(X).any(axis=(1, 2))]
        ms, E = null_model(X)
        nullmed = measures(sim(ms, E, 4000))
        within = [measures(sim(ms, E, 300, fixed=w)) for w in range(len(ms))]
        row = []
        for m in ("S", "S_sum", "S_dim"):
            nm = nullmed[m]; med0 = float(np.median(nm)); sdr = float(np.mean([x[m].std(ddof=1) for x in within]))
            mde = next((d for d in np.arange(0, 0.4, 0.005) if power(nm, med0, sdr, d) >= 0.8), np.nan)
            NULL[(ap, rp, m)] = (nm, med0, sdr)
            row.append(f"{m} {med0:+.3f} {nm.std(ddof=1):.3f} {sdr:.3f} {mde:.3f}")
        out.append(f"  {rp[0] + ' -> ' + rp[1]:42s} | " + " | ".join(row))

# (B) planted
P = json.load(open("fit/results/planted_offdiag/community_link_readings.json"))["per_fit"]
sel2 = [{"world": o["world"], "comp": comparisons(o)} for o in P if o["world"].get("truth") == "fitted"
        and o["world"].get("start") == "production" and float(o["world"].get("density", 1)) == 1.0]
dirs = sorted(glob.glob("/mnt/hum01-rds/Basov/p91688di/m1_fits/planted_bridges_a1/*"))
dirs = [d for d in dirs if not json.load(open(d + "/spec.json"))["job"]["world"].get("bridges")]
with Pool(10) as pool:
    sel1 = pool.map(a1_planted, dirs)
for ap, sel in (("2", sel2), ("1", sel1)):
    out.append(f"\n===== (B) detection, approach {ap} (planted links at {{0,1}} and {{2,3}} of r1; W0-type worlds) =====")
    out.append("link relation r1, rho, -> r2 | n fits | per measure: shift delta [power of the stage-2 test, W2 null, M 50] | location: share of single fits whose largest pair is planted")
    base = [o for o in sel if o["world"].get("link_relation") in (None, "none")]
    for lr in sorted({o["world"]["link_relation"] for o in sel} - {None, "none"}):
        for rho in sorted({o["world"]["rho"] for o in sel if o["world"]["link_relation"] == lr}):
            oo = [o for o in sel if o["world"]["link_relation"] == lr and o["world"]["rho"] == rho]
            for rp in sorted({rp for o in oo for rp in o["comp"] if rp[0] == lr}):
                if (ap, rp, "S") not in NULL:
                    continue
                def med(group):
                    A = np.array([[o["comp"][rp].get(p, np.nan) for p in PAIRS] for o in group if o["comp"].get(rp)])
                    return np.nanmedian(A, 0), A
                m1, A1 = med(oo); m0, _ = med(base)
                if np.isnan(m1).any() or np.isnan(m0).any():
                    continue
                M1, M0 = measures(m1), measures(m0)
                cells = []
                for m in ("S", "S_sum", "S_dim"):
                    nm, med0, sdr = NULL[(ap, rp, m)]; dl = float(M1[m] - M0[m])
                    cells.append(f"{m} {dl:+.3f} [{power(nm, med0, sdr, dl):.2f}]")
                A1 = A1[~np.isnan(A1).any(1)]
                loc = np.mean([PAIRS[int(np.argmax(a))] in PLANTED for a in A1]) if len(A1) else np.nan
                out.append(f"  {lr:20s} rho {rho:.1f} -> {rp[1]:20s} | {len(A1):2d} | " + " | ".join(cells) + f" | loc {loc:.2f}")
open("fit/results/degree_worlds/seesaw_measures_compare_rl590.log", "w").write("\n".join(out) + "\n"); print("\n".join(out))
