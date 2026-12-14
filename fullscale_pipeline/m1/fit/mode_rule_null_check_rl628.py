# RL-628 (2026-12-14): checks prompted by the external triangulation of normalised purity
# (plans/ticket107_layer2/normalised_purity_triangulation.md §8). Saved stage-2 fits only, no new fits.
# (1) Permutation null (reviewer §3): for each within-group pair, fit j's entity rows are shuffled within each facet (the same
#     shuffle for the stacked matching columns and the memberships), the joint Hungarian matching is redone and the
#     whole-solution minimum normalised purity recomputed; per-community null values reported too.
# (2) Shape vs size (reviewer §2): at the community that holds the observed minimum, the cosine and the norm ratio
#     (normalised purity = cosine x smaller/larger L2 norm).
# (3) Which facet holds the minimum (reviewer §4).
# Within-fit alignment (reviewer §5) is checked separately: every stage-2 fit's aligned.json permutation is the identity.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.mode_rule_null_check_rl628
import os
os.environ.setdefault("M1_ALIGNED", "0")
from itertools import combinations
from multiprocessing import Pool
import numpy as np
from scipy.optimize import linear_sum_assignment
from .mode_rule_calibration_rl625 import load_one
from .stage2_readings import stage2_cells
ts = stage2_cells()
q = lambda v: " ".join(f"{x:.2f}" for x in np.quantile(v, [0.05, 0.5, 0.95]))
def scores(fi, fj, rows=None):
    Yj = fj["Yj"]; Pj = fj["P"]
    if rows is not None:                      # shuffle fit j's entities within each facet (same shuffle for Y and P)
        off, blocks = 0, []
        for x in fj["mf"]:
            n = fj["P"][x].shape[0]; blocks.append(Yj[off:off + n][rows[x]]); off += n
        Yj = np.vstack(blocks); Pj = {x: (fj["P"][x][rows[x]] if x in rows else fj["P"][x]) for x in fj["P"]}
    r, c = linear_sum_assignment(-(fi["Yj"].T @ Yj)); perm = np.empty(len(r), int); perm[r] = c
    out = {}
    for x in fi["mf"]:
        m = fi["act"][x] & fj["act"][x]
        P, Q = fi["P"][x][m], Pj[x][m][:, perm]
        ip = (P * Q).sum(0); a, b = (P**2).sum(0), (Q**2).sum(0)
        out[x] = (ip / np.maximum(a, b), ip / np.sqrt(a * b), np.sqrt(np.minimum(a, b) / np.maximum(a, b)))
    return out
LINES = []
for ap_, K in [(1, 4), (2, 4), (1, 5), (2, 5)]:
    dirs = [d for t in ts if (t[0], t[1]) == (ap_, K) for d in t[4]]
    with Pool(10) as p:
        fits = [f for f in p.map(load_one, dirs) if f is not None]
    rng = np.random.default_rng(0)
    obs_min, null_min, null_all, which = [], [], [], []
    comp = {"cos": [], "ratio": []}
    for i, j in combinations(range(len(fits)), 2):
        if fits[i]["group"] != fits[j]["group"]:
            continue
        s = scores(fits[i], fits[j])
        mins = {x: v[0].min() for x, v in s.items()}; xm = min(mins, key=mins.get); km = int(np.argmin(s[xm][0]))
        obs_min.append(mins[xm]); which.append(xm); comp["cos"].append(s[xm][1][km]); comp["ratio"].append(s[xm][2][km])
        rows = {x: rng.permutation(fits[j]["P"][x].shape[0]) for x in fits[j]["mf"]}
        sn = scores(fits[i], fits[j], rows)
        null_min.append(min(v[0].min() for v in sn.values())); null_all += [float(z) for v in sn.values() for z in v[0]]
    from collections import Counter
    LINES.append(f"== approach {ap_} K {K}: within-group pairs {len(obs_min)}")
    LINES.append(f"   observed whole-solution min normalised purity 5/50/95 %: {q(obs_min)}; facet holding the min: {dict(Counter(which))}")
    LINES.append(f"   at the min: cosine {q(comp['cos'])} | norm ratio {q(comp['ratio'])}")
    LINES.append(f"   NULL (rows shuffled within facets, matching redone): min {q(null_min)} | every community {q(null_all)}; null min > 0.5 in {np.mean(np.array(null_min) > 0.5):.3f} of pairs; any community > 0.5: {np.mean(np.array(null_all) > 0.5):.3f}")

# self-check of alignment: every stage-2 fit's within-fit permutation
import json
nonid = sum(int(list(v) != sorted(v)) for t in ts for d in t[4]
            for v in json.load(open(os.path.join(d, "aligned.json")))["perms"].values())
LINES.append(f"within-fit alignment: non-identity facet permutations over all stage-2 cells: {nonid}")
open("fit/results/stage2/mode_rule_null_check_rl628.log", "w").write("\n".join(LINES) + "\n")
print("\n".join(LINES))
