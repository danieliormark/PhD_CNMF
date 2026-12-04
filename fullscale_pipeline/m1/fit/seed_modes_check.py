# Matching consistency and modes among the stage-2 fits (owner 2026-12-04, questions 2, 3 and 6 on stability across
# seeds: "can we measure to which extent the communities matched by Hungarian algorithm are inconsistent?"; "is the
# incidence and effect of mode related to number of communities?"; "to which extent can we trust the previous output of
# the 10*5 design, given we cannot control for modes?"). Saved fits only; cheap reporting. Descriptive: no decision rule.
#
# Fits: stage-2 cells (fit/stage2_readings.CELLS: J* at each K's r*), all 10 hold-out groups x 5 seeds pooled (50 fits).
# Matching as the decided membership-change reading C6 / D1-M2: Hungarian on the cosine of the weighted-membership
# columns stacked over all facets (fit/measures.match), fitted numbering (M1_ALIGNED=0).
# Per pair of fits (i, j), on articles with >= 1 visible tie in both fits:
#   agreement = chance-adjusted Track A = (A - A0) / (1 - A0), A = 1 - mean Jensen-Shannon distance of matched
#               memberships (natural log), A0 = the same with fit j's article rows shuffled (one shuffle per pair);
#   per matched community k (fit i's k <-> fit j's pi(k)): cosine of the matched stacked columns (the matching's own
#               score); article mass table T = P_i^T P_j (columns in matched order): forward purity = T[k,k] / row sum
#               (share of k's article mass that lands in its partner), reverse purity = T[k,k] / column sum (share of the
#               partner's mass that comes from k); purity = min(forward, reverse); "forced" = purity < 0.5 (the partner
#               holds less than half of k's mass, or k gives less than half of the partner's mass: a split or a merge);
#               chance purity = the partner's share of all article mass (rows shuffled).
# Per triple (i, j, l): cycle consistency = share of communities k with pi_jl(pi_ij(k)) = pi_il(k).
# Modes (descriptive): agreement matrix over the 50 fits; within-group vs between-group pairs (same vs different hidden
# cells); average-linkage clustering on 1 - agreement, top split: sizes, mean agreement within / between the two
# clusters; whether each group's lowest-training-loss seed falls in the larger cluster.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.seed_modes_check --out fit/results/stage2/seed_modes_check.json --workers 10
import os
os.environ.setdefault("M1_ALIGNED", "0")
import argparse, json, math
from itertools import combinations
from multiprocessing import Pool
import numpy as np
from scipy.cluster.hierarchy import linkage, fcluster
from scipy.spatial.distance import squareform
from .stage2_readings import stage2_cells


def load_one(d):
    from .aggregate import load_fit, _rds_of, load_UZ
    from . import measures as M
    f = load_fit(d)
    if not f["result"]["converged"]:
        return None
    rds = _rds_of(f["job"])
    act = None
    for rd in rds:
        for fac, idx, n in ((rd.row_facet, rd.tie_row, rd.shape[0]), (rd.col_facet, rd.tie_col, rd.shape[1])):
            if fac == "article":
                act = np.zeros(n, bool) if act is None else act
                act[idx] = True
    U, Z = load_UZ(d)
    wm = M.weighted_memberships(U, Z, {x: tuple(v) for x, v in f["result"]["relations"].items()})
    facets = sorted(wm)
    Y = np.vstack([wm[x]["Y"] for x in facets])
    Y = Y / np.maximum(np.linalg.norm(Y, axis=0, keepdims=True), 1e-300)
    return {"dir": d, "group": int(f["job"]["group"]), "seed": int(f["job"]["seed"]), "facets": facets, "Y": Y,
            "P": wm["article"]["P"], "act": act, "loss": float(f["result"]["loss_history"][-1])}


def js_e(P, Q):
    M_ = 0.5 * (P + Q)
    kl = lambda A, B: (A * (np.log(np.clip(A, 1e-300, None)) - np.log(np.clip(B, 1e-300, None)))).sum(1)
    return np.sqrt(np.maximum(0.5 * kl(P, M_) + 0.5 * kl(Q, M_), 0.0))


def pair(fi, fj, rng):
    from scipy.optimize import linear_sum_assignment
    C = fi["Y"].T @ fj["Y"]
    r, c = linear_sum_assignment(-C)
    perm = np.empty(len(r), int); perm[r] = c
    m = fi["act"] & fj["act"]
    P = fi["P"][m]; Q = fj["P"][m][:, perm]
    A = 1 - js_e(P, Q).mean()
    A0 = 1 - js_e(P, Q[rng.permutation(len(Q))]).mean()
    T = P.T @ Q
    fwd = np.diag(T) / np.maximum(T.sum(1), 1e-300); rev = np.diag(T) / np.maximum(T.sum(0), 1e-300)
    pur = np.minimum(fwd, rev)
    chance = Q.sum(0) / Q.sum()
    return perm, {"agree": float((A - A0) / (1 - A0)), "cos": C[np.arange(len(perm)), perm].tolist(),
                  "fwd": fwd.tolist(), "rev": rev.tolist(), "purity": pur.tolist(), "chance_purity": chance.tolist()}


def _q(x, qs=(5, 25, 50, 75, 95)):
    x = np.asarray(x, float)
    return {f"q{q}": float(np.percentile(x, q)) for q in qs} | {"mean": float(x.mean()), "n": int(len(x))}


def cell(fits, rng):
    n = len(fits); K = fits[0]["P"].shape[1]
    perms, A = {}, np.eye(n)
    cos, pur, fwd, rev, chance, forced_w, forced_b = [], [], [], [], [], [], []
    within, between = [], []
    for i, j in combinations(range(n), 2):
        perm, r = pair(fits[i], fits[j], rng)
        perms[(i, j)] = perm
        A[i, j] = A[j, i] = r["agree"]
        same = fits[i]["group"] == fits[j]["group"]
        (within if same else between).append(r["agree"])
        cos += r["cos"]; pur += r["purity"]; fwd += r["fwd"]; rev += r["rev"]; chance += r["chance_purity"]
        (forced_w if same else forced_b).append(float(np.mean(np.array(r["purity"]) < 0.5)))
    # cycle consistency over all triples
    cons = []
    for i, j, l in combinations(range(n), 3):
        cons.append(float(np.mean(perms[(j, l)][perms[(i, j)]] == perms[(i, l)])))
    # top split of average-linkage clustering
    D = 1 - A; np.fill_diagonal(D, 0); D = np.maximum((D + D.T) / 2, 0)
    lab = fcluster(linkage(squareform(D, checks=False), "average"), 2, "maxclust")
    big = np.bincount(lab).argmax()
    iu = np.triu_indices(n, 1)
    same_c = (lab[:, None] == lab[None, :])[iu]
    lowest_in_big = []
    for g in sorted({f["group"] for f in fits}):
        idx = [k for k, f in enumerate(fits) if f["group"] == g]
        best = min(idx, key=lambda k: fits[k]["loss"])
        lowest_in_big.append(bool(lab[best] == big))
    mean_agree = (A.sum(1) - 1) / (n - 1)
    return {"K": K, "fits": n,
            "agreement_within_group": _q(within), "agreement_between_group": _q(between),
            "matched_cosine": _q(cos), "purity": _q(pur), "forward_purity": _q(fwd), "reverse_purity": _q(rev),
            "chance_purity": _q(chance),
            "forced_share_within_group": _q(forced_w), "forced_share_between_group": _q(forced_b),
            "cycle_consistency": _q(cons), "triples_fully_consistent": float(np.mean(np.array(cons) == 1.0)),
            "top_split": {"sizes": sorted(np.bincount(lab)[1:].tolist(), reverse=True),
                          "agree_within_clusters": float(A[iu][same_c].mean()) if same_c.any() else None,
                          "agree_between_clusters": float(A[iu][~same_c].mean()) if (~same_c).any() else None,
                          "groups_lowest_loss_seed_in_larger": int(sum(lowest_in_big)), "groups": len(lowest_in_big)},
            "fit_mean_agreement": _q(mean_agree),
            "matrix": A.round(4).tolist(), "labels": lab.tolist(), "group_of_fit": [f["group"] for f in fits],
            "seed_of_fit": [f["seed"] for f in fits]}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--workers", type=int, default=10)
    ap.add_argument("--cells", default="", help="a:K,a:K (default: all stage-2 cells)")
    a = ap.parse_args()
    ts = stage2_cells()
    keys = sorted({(t[0], t[1]) for t in ts})
    if a.cells:
        want = {tuple(map(int, c.split(":"))) for c in a.cells.split(",")}; keys = [k for k in keys if k in want]
    out = {}
    for (ap_, K) in keys:
        dirs = [d for t in ts if (t[0], t[1]) == (ap_, K) for d in t[4]]
        with Pool(a.workers) as p:
            fits = [f for f in p.map(load_one, dirs) if f is not None]
        fits.sort(key=lambda f: (f["group"], f["seed"]))
        res = cell(fits, np.random.default_rng(0))
        out[f"approach_{ap_}_K{K}"] = res
        s = res
        print(f"approach {ap_} K {K}: fits {s['fits']}; agreement within group {s['agreement_within_group']['mean']:.3f}, "
              f"between {s['agreement_between_group']['mean']:.3f}; purity median {s['purity']['q50']:.3f} "
              f"(chance {s['chance_purity']['mean']:.3f}); forced share {s['forced_share_within_group']['mean']:.3f} / "
              f"{s['forced_share_between_group']['mean']:.3f}; cycle consistency {s['cycle_consistency']['mean']:.3f} "
              f"(fully {s['triples_fully_consistent']:.3f}); top split {s['top_split']}", flush=True)
        del fits
    json.dump(out, open(a.out, "w"), indent=1)
    print("written", a.out)


if __name__ == "__main__":
    main()
