# RL-625 (2026-12-14): calibration of the stage-4 mode rule (stage-4 analysis spec §3.3, revised O2; owner: "I approve
# whole-solution comparison; run the calibration"). Saved stage-2 fits only (cells of RL-497: J* at each K's r*, 10 hold-out
# groups x 5 seeds pooled = 50 fits per cell; approach 1 K 4 / 5 / 6, approach 2 K 4 / 5 / 6 / 9). No new fits.
# Rule under test:
#   same solution: no forced match under the decided joint matching (Hungarian on the cosine of weighted-membership columns
#     stacked over the facets, journals excluded, C3); distance d_st = 1 - min over matched facets and communities of
#     purity (purity = min(forward, reverse) share of the facet's membership mass, entities with >= 1 visible tie in both
#     fits); same solution iff d_st <= 0.5;
#   clustering best loss first (Calatayud et al. 2019 scheme): fits ordered by final total training loss (loss_history[-1],
#     O1); a fit joins the nearest existing centre if d <= 0.5, else starts a new cluster; modes = clusters >= 5 fits;
#   stopping score: leave-one-out share of fits that fall within 0.5 of a centre found among the others (~ Good-Turing
#     coverage 1 - n1/N).
# Expected if the rule works (RL-497/498): K 4 one family (no forced matches within a hold-out group); K 5-6 small groups of
# 2-3 outlying fits isolated; K 9 many forced matches. Caveat: stage-2 fits of different hold-out groups see different
# visible cells, so pooled clusters mix data and start differences; same-group pairs are the stage-4 analogue, reported apart.
# Facet diagnostics: per facet, share of pairs in which it holds a forced match; clustering with each facet left out.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.mode_rule_calibration_rl625 --workers 10
import os
os.environ.setdefault("M1_ALIGNED", "0")
import argparse, json
from itertools import combinations
from multiprocessing import Pool
import numpy as np
from scipy.optimize import linear_sum_assignment
from .stage2_readings import stage2_cells
from .seed_modes_check import js_e

OUT = "fit/results/stage2/mode_rule_calibration_rl625"
THR, MIN_MODE = 0.5, 5


def load_one(d):
    from .aggregate import load_fit, _rds_of, load_UZ
    from . import measures as M
    f = load_fit(d)
    if not f["result"]["converged"]:
        return None
    act = {}
    for rd in _rds_of(f["job"]):
        for fac, idx, n in ((rd.row_facet, rd.tie_row, rd.shape[0]), (rd.col_facet, rd.tie_col, rd.shape[1])):
            m = act.setdefault(fac, np.zeros(n, bool)); m[idx] = True
    U, Z = load_UZ(d)
    wm = M.weighted_memberships(U, Z, {x: tuple(v) for x, v in f["result"]["relations"].items()})
    facets = [x for x in sorted(wm) if x in act]
    mf = [x for x in facets if x != "journal"]                      # matched facets (C3: journals excluded)
    nz = lambda Y: Y / np.maximum(np.linalg.norm(Y, axis=0, keepdims=True), 1e-300)
    return {"dir": d, "group": int(f["job"]["group"]), "seed": int(f["job"]["seed"]), "facets": facets, "mf": mf,
            "loss": float(f["result"]["loss_history"][-1]), "data_loss": float(f["result"]["data_loss_history"][-1]),
            "Yj": nz(np.vstack([wm[x]["Y"] for x in mf])), "P": {x: wm[x]["P"] for x in facets}, "act": act}


def pair(fi, fj, rng):
    r, c = linear_sum_assignment(-(fi["Yj"].T @ fj["Yj"])); perm = np.empty(len(r), int); perm[r] = c
    pur, agree = {}, {}
    for x in fi["facets"]:
        m = fi["act"][x] & fj["act"][x]
        if m.sum() < 2:
            continue
        P, Q = fi["P"][x][m], fj["P"][x][m][:, perm]
        T = P.T @ Q
        pur[x] = np.minimum(np.diag(T) / np.maximum(T.sum(1), 1e-300), np.diag(T) / np.maximum(T.sum(0), 1e-300))
        A = 1 - js_e(P, Q).mean(); A0 = 1 - js_e(P, Q[rng.permutation(len(Q))]).mean()
        agree[x] = float((A - A0) / (1 - A0))
    return pur, agree


def cluster(order, D, thr=THR):
    """Best-loss-first threshold clustering on distance matrix D over the fits in `order` (indices, best loss first)."""
    centres, lab = [], {}
    for i in order:
        if centres:
            dd = [D[i, c] for c in centres]; k = int(np.argmin(dd))
            if dd[k] <= thr:
                lab[i] = k; continue
        centres.append(i); lab[i] = len(centres) - 1
    return centres, lab


def summarise(order, D, fits):
    centres, lab = cluster(order, D)
    sizes = np.bincount([lab[i] for i in order], minlength=len(centres))
    return {"clusters": len(centres), "sizes": sizes.tolist(), "modes": int((sizes >= MIN_MODE).sum()),
            "one_family": bool((sizes >= MIN_MODE).sum() <= 1),
            "outlier_fits": [{"group": fits[i]["group"], "seed": fits[i]["seed"], "cluster_size": int(sizes[lab[i]])}
                             for i in order if sizes[lab[i]] < MIN_MODE]}


def stopping(order, D):
    fall = 0
    for s in order:
        rest = [i for i in order if i != s]
        centres, _ = cluster(rest, D)
        fall += int(min(D[s, c] for c in centres) <= THR)
    return fall / len(order)


def cell(fits, rng):
    n = len(fits); mf = fits[0]["mf"]; facets = fits[0]["facets"]
    Dmin = np.zeros((n, n)); Dfac = {x: np.zeros((n, n)) for x in facets}; Ag = np.full((n, n), np.nan)
    for i, j in combinations(range(n), 2):
        pur, agree = pair(fits[i], fits[j], rng)
        for x in facets:
            v = 1 - float(pur[x].min()) if x in pur else 0.0
            Dfac[x][i, j] = Dfac[x][j, i] = v
        Dmin[i, j] = Dmin[j, i] = max(Dfac[x][i, j] for x in mf)
        Ag[i, j] = Ag[j, i] = np.mean([agree[x] for x in mf if x in agree])
    order = sorted(range(n), key=lambda i: fits[i]["loss"])
    same = np.array([[fits[i]["group"] == fits[j]["group"] for j in range(n)] for i in range(n)])
    iu = np.triu_indices(n, 1)
    res = {"fits": n,
           "same_solution_share": {"same_group": float((Dmin[iu][same[iu]] <= THR).mean()),
                                   "different_group": float((Dmin[iu][~same[iu]] <= THR).mean())},
           "agreement_mean": {"same_group": float(np.nanmean(Ag[iu][same[iu]])), "different_group": float(np.nanmean(Ag[iu][~same[iu]]))},
           "pooled": summarise(order, Dmin, fits), "stopping_score_pooled": stopping(order, Dmin),
           "forced_share_by_facet": {x: {"same_group": float((Dfac[x][iu][same[iu]] > THR).mean()),
                                         "different_group": float((Dfac[x][iu][~same[iu]] > THR).mean())} for x in facets},
           "leave_facet_out": {}, "within_group": {}}
    for x in mf:
        D2 = np.zeros((n, n))
        for y in mf:
            if y != x:
                D2 = np.maximum(D2, Dfac[y])
        res["leave_facet_out"][x] = {"clusters": cluster(order, D2)[0].__len__(), "summary": summarise(order, D2, fits)}
    # within each hold-out group (the stage-4 analogue: same data, different starts)
    for g in sorted({f["group"] for f in fits}):
        idx = [i for i in order if fits[i]["group"] == g]
        c, lab = cluster(idx, Dmin)
        res["within_group"][str(g)] = {"fits": len(idx), "clusters": len(c),
                                       "sizes": np.bincount([lab[i] for i in idx], minlength=len(c)).tolist()}
    # mean agreement of each fit with the others (RL-497's outlying fits had 0.30-0.38) and its cluster
    meanag = np.nanmean(Ag, 1); centres, lab = cluster(order, Dmin)
    sizes = np.bincount([lab[i] for i in order], minlength=len(centres))
    low = np.argsort(meanag)[:4]
    res["lowest_agreement_fits"] = [{"group": fits[i]["group"], "seed": fits[i]["seed"], "mean_agreement": float(meanag[i]),
                                     "cluster_size": int(sizes[lab[i]]),
                                     "loss_above_best_pct": float(100 * (fits[i]["loss"] / fits[order[0]]["loss"] - 1))}
                                    for i in low]
    res["loss_vs_data_loss_same_best"] = bool(min(range(n), key=lambda i: fits[i]["loss"]) == min(range(n), key=lambda i: fits[i]["data_loss"]))
    return res


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--workers", type=int, default=10)
    a = ap.parse_args()
    ts = stage2_cells()
    keys = sorted({(t[0], t[1]) for t in ts})
    out, lines = {}, []
    for (ap_, K) in keys:
        dirs = [d for t in ts if (t[0], t[1]) == (ap_, K) for d in t[4]]
        with Pool(a.workers) as p:
            fits = [f for f in p.map(load_one, dirs) if f is not None]
        fits.sort(key=lambda f: (f["group"], f["seed"]))
        r = cell(fits, np.random.default_rng(0))
        out[f"approach_{ap_}_K{K}"] = r
        wg = [v["clusters"] for v in r["within_group"].values()]
        lines.append(f"approach {ap_} K {K}: {r['fits']} fits | same-solution share of pairs: same group "
                     f"{r['same_solution_share']['same_group']:.3f}, different group {r['same_solution_share']['different_group']:.3f} | "
                     f"pooled clusters {r['pooled']['clusters']} sizes {r['pooled']['sizes']} modes {r['pooled']['modes']} | "
                     f"stopping score {r['stopping_score_pooled']:.2f} | within-group clusters per group {wg}")
        lines.append("   forced share by facet (same / different group): " + "; ".join(
            f"{x} {v['same_group']:.3f}/{v['different_group']:.3f}" for x, v in r["forced_share_by_facet"].items()))
        lines.append("   leave one facet out -> pooled clusters: " + "; ".join(
            f"{x}: {v['clusters']} (modes {v['summary']['modes']})" for x, v in r["leave_facet_out"].items()))
        lines.append("   lowest mean-agreement fits: " + "; ".join(
            f"g{v['group']} s{v['seed']} agree {v['mean_agreement']:.2f} cluster {v['cluster_size']} loss +{v['loss_above_best_pct']:.2f} %"
            for v in r["lowest_agreement_fits"]) + f" | best fit same by total and data loss: {r['loss_vs_data_loss_same_best']}")
        print("\n".join(lines[-4:]), flush=True)
        del fits
    json.dump(out, open(OUT + ".json", "w"), indent=1)
    open(OUT + ".log", "w").write("\n".join(lines) + "\n")
    print("written", OUT)


if __name__ == "__main__":
    main()
