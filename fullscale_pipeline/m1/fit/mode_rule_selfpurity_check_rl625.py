# RL-625 follow-up (2026-12-14): why the whole-solution rule of RL-625 splits K 4 and shatters K >= 5. Saved stage-2 fits only.
# (1) Self-purity: purity of a fit compared with itself, diag(S) / row sums of S, S = P^T P over the facet's active entities.
#     With soft memberships it is below 1 (a fit compared with itself does not reach 1), so it caps the cross-fit purity.
# (2) Normalised purity: cross-fit forward share / the first fit's self-purity, reverse share / the second fit's self-purity;
#     normalised distance d_n = 1 - min over matched facets and communities; same threshold 0.5, same clustering.
# (3) Raw-rule clusters by hold-out group (approach 2 K 4: are the two raw "modes" hold-out groups?) and cluster loss medians.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.mode_rule_selfpurity_check_rl625
import os
os.environ.setdefault("M1_ALIGNED", "0")
from itertools import combinations
from multiprocessing import Pool
import numpy as np
from scipy.optimize import linear_sum_assignment
from .mode_rule_calibration_rl625 import load_one, cluster
from .stage2_readings import stage2_cells

OUT = "fit/results/stage2/mode_rule_selfpurity_check_rl625.log"
q = lambda v: " ".join(f"{x:.2f}" for x in np.quantile(v, [0.05, 0.25, 0.5, 0.75, 0.95]))


def selfpur(P):
    S = P.T @ P
    return np.diag(S) / np.maximum(S.sum(1), 1e-300)


def main():
    ts = stage2_cells(); lines = []
    for ap_, K in sorted({(t[0], t[1]) for t in ts}):
        dirs = [d for t in ts if (t[0], t[1]) == (ap_, K) for d in t[4]]
        with Pool(10) as p:
            fits = [f for f in p.map(load_one, dirs) if f is not None]
        fits.sort(key=lambda f: (f["group"], f["seed"]))
        n = len(fits); mf = fits[0]["mf"]
        sp = {x: np.concatenate([selfpur(f["P"][x][f["act"][x]]) for f in fits]) for x in mf}
        Dr = np.zeros((n, n)); Dn = np.zeros((n, n)); same = np.zeros((n, n), bool)
        for i, j in combinations(range(n), 2):
            fi, fj = fits[i], fits[j]
            r, c = linear_sum_assignment(-(fi["Yj"].T @ fj["Yj"])); perm = np.empty(len(r), int); perm[r] = c
            raw, nor = [], []
            for x in mf:
                m = fi["act"][x] & fj["act"][x]
                P, Q = fi["P"][x][m], fj["P"][x][m][:, perm]
                T = P.T @ Q; fw = np.diag(T) / T.sum(1); rv = np.diag(T) / T.sum(0)
                raw.append(np.minimum(fw, rv).min()); nor.append(np.minimum(fw / selfpur(P), rv / selfpur(Q)).min())
            Dr[i, j] = Dr[j, i] = 1 - min(raw); Dn[i, j] = Dn[j, i] = 1 - min(nor)
            same[i, j] = same[j, i] = fi["group"] == fj["group"]
        iu = np.triu_indices(n, 1); s = same[iu]
        order = sorted(range(n), key=lambda i: fits[i]["loss"]); L = np.array([f["loss"] for f in fits])
        lines.append(f"== approach {ap_} K {K}: {n} fits")
        for x in mf:
            lines.append(f"   self-purity {x}: per community 5/25/50/75/95 % {q(sp[x])}")
        lines.append(f"   raw distance d 5/25/50/75/95 %: same group {q(Dr[iu][s])} | different group {q(Dr[iu][~s])}")
        c, lab = cluster(order, Dr); lb = np.array([lab[i] for i in range(n)])
        lines.append("   raw rule clusters by group: " + "; ".join(
            f"g{g} {[int(lb[i]) for i in range(n) if fits[i]['group'] == g]}" for g in sorted({f['group'] for f in fits})))
        lines.append("   raw rule cluster loss medians: " + "; ".join(
            f"cluster {k} ({int((lb == k).sum())} fits) {np.median(L[lb == k]):.6g}" for k in range(len(c)) if (lb == k).sum() >= 2))
        lines.append(f"   normalised min purity (1 - d_n) 5/25/50/75/95 %: same group {q(1 - Dn[iu][s])} | different group {q(1 - Dn[iu][~s])}")
        c, lab = cluster(order, Dn); sizes = np.bincount([lab[i] for i in order])
        fall = 0
        for t in order:
            cc, _ = cluster([i for i in order if i != t], Dn); fall += int(min(Dn[t, k] for k in cc) <= 0.5)
        lines.append(f"   normalised rule: same-solution share same group {(Dn[iu][s] <= .5).mean():.3f}, different group "
                     f"{(Dn[iu][~s] <= .5).mean():.3f}; clusters {len(c)}, sizes {sorted(sizes.tolist(), reverse=True)}; "
                     f"modes {int((sizes >= 5).sum())}; stopping score {fall / n:.2f}")
        print("\n".join(lines[-8 - len(mf):]), flush=True)
    open(OUT, "w").write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
