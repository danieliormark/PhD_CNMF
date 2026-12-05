# Matching consistency per facet among the stage-2 fits (owner 2026-12-04: "I am a bit concerned that you mention only
# articles in regards to consistency and hungarian algorithm. But shouldn't it be applied to all entities within
# communities?"), and the seed-to-seed spread of memberships per entity (input to the justification of the number of
# stage-4 seeds; owner: "If you can provide proper justification for 50 fits per approach for stage 4, then I approve
# it"). Saved fits only; cheap reporting; companion of fit/seed_modes_check.py (articles, modes).
#
# Fits: stage-2 cells (J* at each K's r*), 10 hold-out groups x 5 seeds. Per facet, entities with >= 1 visible tie in
# both fits of a pair. Two matchings per pair:
#   joint = the decided one (C6): Hungarian on the cosine of weighted-membership columns stacked over all facets;
#   own   = the facet matched on its own columns (shows how much of a facet's inconsistency comes from the joint matching,
#           i.e. from facets whose community numbering does not follow the others).
# Per facet and matching: agreement (chance-adjusted Track A; chance = fit j's rows shuffled once), purity of matched
# community pairs (min of forward and reverse share of the facet's membership mass, as seed_modes_check.py), forced
# share (purity < 0.5). Pairs: all 100 same-group pairs and 200 random different-group pairs per cell.
# Spread: within each hold-out group, seeds 2-5 matched (joint) to the group's first seed; per entity and community the
# SD over the 5 seeds of its weighted membership; per entity the largest SD over communities; quantiles per facet; and
# the share of seeds whose main community equals the first seed's (per entity), its SD across entities.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.seed_modes_facets --out fit/results/stage2/seed_modes_facets.json --workers 10
import os
os.environ.setdefault("M1_ALIGNED", "0")
import argparse, json
from itertools import combinations
from multiprocessing import Pool
import numpy as np
from scipy.optimize import linear_sum_assignment
from .stage2_readings import stage2_cells
from .seed_modes_check import js_e, _q


def load_one(d):
    from .aggregate import load_fit, _rds_of, load_UZ
    from . import measures as M
    f = load_fit(d)
    if not f["result"]["converged"]:
        return None
    rds = _rds_of(f["job"])
    act = {}
    for rd in rds:
        for fac, idx, n in ((rd.row_facet, rd.tie_row, rd.shape[0]), (rd.col_facet, rd.tie_col, rd.shape[1])):
            m = act.setdefault(fac, np.zeros(n, bool)); m[idx] = True
    U, Z = load_UZ(d)
    wm = M.weighted_memberships(U, Z, {x: tuple(v) for x, v in f["result"]["relations"].items()})
    facets = sorted(wm)
    nz = lambda Y: Y / np.maximum(np.linalg.norm(Y, axis=0, keepdims=True), 1e-300)
    return {"group": int(f["job"]["group"]), "seed": int(f["job"]["seed"]), "facets": facets,
            "Yj": nz(np.vstack([wm[x]["Y"] for x in facets])), "Yf": {x: nz(wm[x]["Y"]) for x in facets},
            "P": {x: wm[x]["P"] for x in facets}, "act": {x: act[x] for x in facets if x in act}}


def hung(A, B):
    r, c = linear_sum_assignment(-(A.T @ B)); perm = np.empty(len(r), int); perm[r] = c
    return perm


def read(P, Q, rng):
    A = 1 - js_e(P, Q).mean(); A0 = 1 - js_e(P, Q[rng.permutation(len(Q))]).mean()
    T = P.T @ Q
    pur = np.minimum(np.diag(T) / np.maximum(T.sum(1), 1e-300), np.diag(T) / np.maximum(T.sum(0), 1e-300))
    return float((A - A0) / (1 - A0)), pur


def cell(fits, rng):
    facets = [x for x in fits[0]["facets"] if x in fits[0]["act"]]
    n = len(fits)
    same = [(i, j) for i, j in combinations(range(n), 2) if fits[i]["group"] == fits[j]["group"]]
    diff = [(i, j) for i, j in combinations(range(n), 2) if fits[i]["group"] != fits[j]["group"]]
    diff = [diff[k] for k in rng.choice(len(diff), min(200, len(diff)), replace=False)]
    acc = {kind: {x: {"agree_joint": [], "agree_own": [], "purity_joint": [], "purity_own": [], "forced_joint": [],
                      "forced_own": [], "same_perm": []} for x in facets} for kind in ("same_group", "different_group")}
    for kind, pairs in (("same_group", same), ("different_group", diff)):
        for i, j in pairs:
            fi, fj = fits[i], fits[j]
            pj = hung(fi["Yj"], fj["Yj"])
            for x in facets:
                m = fi["act"][x] & fj["act"][x]
                if m.sum() < 2:
                    continue
                po = hung(fi["Yf"][x], fj["Yf"][x])
                a_j, p_j = read(fi["P"][x][m], fj["P"][x][m][:, pj], rng)
                a_o, p_o = read(fi["P"][x][m], fj["P"][x][m][:, po], rng)
                d = acc[kind][x]
                d["agree_joint"].append(a_j); d["agree_own"].append(a_o)
                d["purity_joint"] += p_j.tolist(); d["purity_own"] += p_o.tolist()
                d["forced_joint"].append(float((p_j < 0.5).mean())); d["forced_own"].append(float((p_o < 0.5).mean()))
                d["same_perm"].append(float((pj == po).mean()))
    out = {kind: {x: {k: (_q(v) if v else None) for k, v in acc[kind][x].items()} for x in facets} for kind in acc}
    # spread across the 5 seeds of each group (joint matching to the group's first seed)
    spread = {x: {"sd_max": [], "main_share_sd": [], "main_share_mean": []} for x in facets}
    for g in sorted({f["group"] for f in fits}):
        idx = [k for k, f in enumerate(fits) if f["group"] == g]
        ref = fits[idx[0]]
        perms = [np.arange(ref["Yj"].shape[1])] + [hung(ref["Yj"], fits[k]["Yj"]) for k in idx[1:]]
        for x in facets:
            m = np.logical_and.reduce([fits[k]["act"][x] for k in idx])
            S = np.stack([fits[k]["P"][x][m][:, p] for k, p in zip(idx, perms)])        # seeds x entities x K
            sd = S.std(0, ddof=1).max(1)
            main = S.argmax(2); share = (main == main[0]).mean(0)                         # share of seeds agreeing with seed 1
            spread[x]["sd_max"] += sd.tolist(); spread[x]["main_share_mean"].append(float(share.mean()))
            spread[x]["main_share_sd"].append(float(share.std(ddof=1)))
    out["spread_within_group"] = {x: {"sd_max": _q(v["sd_max"], (10, 25, 50, 75, 90)),
                                      "main_share_mean": float(np.mean(v["main_share_mean"])),
                                      "main_share_sd_across_entities": float(np.mean(v["main_share_sd"]))}
                                  for x, v in spread.items()}
    out["entities"] = {x: int(fits[0]["act"][x].sum()) for x in facets}
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--workers", type=int, default=10)
    ap.add_argument("--cells", default="")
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
        print(f"approach {ap_} K {K}", flush=True)
        for x in res["entities"]:
            s, dg, sp = res["same_group"][x], res["different_group"][x], res["spread_within_group"][x]
            print(f"  {x:13s} n {res['entities'][x]:6d} | same group: agree joint {s['agree_joint']['mean']:.3f} own "
                  f"{s['agree_own']['mean']:.3f}; purity joint {s['purity_joint']['q50']:.2f} own {s['purity_own']['q50']:.2f}; "
                  f"forced joint {s['forced_joint']['mean']:.3f} own {s['forced_own']['mean']:.3f}; same perm "
                  f"{s['same_perm']['mean']:.2f} | diff group: agree joint {dg['agree_joint']['mean']:.3f}, forced joint "
                  f"{dg['forced_joint']['mean']:.3f} | SD max median {sp['sd_max']['q50']:.3f} q90 {sp['sd_max']['q90']:.3f}; "
                  f"main share {sp['main_share_mean']:.2f}", flush=True)
        del fits
    json.dump(out, open(a.out, "w"), indent=1)
    print("written", a.out)


if __name__ == "__main__":
    main()
