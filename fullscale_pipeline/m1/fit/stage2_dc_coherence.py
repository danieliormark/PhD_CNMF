# Degree-corrected coherence excess (owner 2026-12-03: "I think we need to have a degree corrected excess as well";
# GLOSSARY E9). Same fits, cells and pair sets as fit/stage2_readings.py (c): approach 1 K 4, 5, 6; approach 2 K 4, 5, 6, 9;
# J* at each K's r*; 10 hold-out groups × 5 seeds; visible ties of each group.
# Per fit, per pair set S (idea: articles sharing ≥ 1 child hyperedge; people: approach 1 author / organisation via
# authors / journal, approach 2 co-author tie / organisation / journal), with co-membership C_ij = Σ_k p_ik p_jk
# (weighted article memberships, rows sum to 1) over pairs i ≠ j:
#   linked mean      = mean of C over the pairs in S
#   uniform null     = mean of C over all pairs (the existing reading's reference)
#   degree null      = Σ_{i≠j} k_i k_j C_ij ÷ Σ_{i≠j} k_i k_j, k_i = the number of articles linked to i in S
#                      (the null of Newman's modularity on the article network S: expected links ∝ k_i k_j)
#   excess           = linked mean − null;  relative = excess ÷ null   (for each null)
# The uniform version reproduces fit/stage2_readings.py (checked per run). Articles with k_i = 0 get weight 0 in the
# degree null: it compares linked pairs with pairs of linked articles only.
# Summary: mean over seeds per group, then mean ± SE over the 10 groups; approach 2 − approach 1 at the same K and
# K − K 4 within an approach, both paired by group; people ÷ idea relative ratio per fit.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.stage2_dc_coherence --out fit/results/stage2/stage2_dc_coherence.json --workers 10
import os
os.environ.setdefault("M1_ALIGNED", "0")
import argparse, json, math
from multiprocessing import Pool
import numpy as np, scipy.sparse as sp
from .stage2_readings import stage2_cells, CELLS

NULLS = ("uniform", "degree")


def pair_sets(rds, approach):
    from .swap_link_measure import people_entities, pair_mask
    ca = rds["child_article"]; n = ca.shape[0]
    X = sp.csr_matrix((np.ones(len(ca.tie_row)), (ca.tie_row, ca.tie_col)), shape=ca.shape)
    S = {"idea": pair_mask(X)}                          # rows = articles (as d1_extra._content)
    for e, E in people_entities(approach, rds, n).items():
        S[e] = pair_mask(E)
    return n, S


def readings(P, n, r, s):
    iu = np.triu_indices(n, 1)
    C = P @ P.T
    linked = float(C[r, s].mean())
    allm = float(C[iu].mean())
    k = np.bincount(r, minlength=n) + np.bincount(s, minlength=n)
    y = k @ P                                          # Σ_i k_i p_ik
    num = float(y @ y - (k ** 2) @ (P * P).sum(1))     # Σ_{i≠j} k_i k_j C_ij
    den = float(k.sum() ** 2 - (k ** 2).sum())
    deg = num / den
    return {"linked_mean": linked, "pairs": int(len(r)), "linked_articles_share": float((k > 0).mean()),
            "uniform": {"null": allm, "excess": linked - allm, "relative": (linked - allm) / allm},
            "degree": {"null": deg, "excess": linked - deg, "relative": (linked - deg) / deg}}


def unit(task):
    a, K, r_, g, dirs = task
    from .aggregate import load_fit, _rds_of, load_UZ
    from . import measures as M
    fits = sorted([f for f in (load_fit(d) for d in dirs) if f["result"]["converged"]], key=lambda f: f["job"]["seed"])
    n, S = pair_sets({rd.name: rd for rd in _rds_of(fits[0]["job"])}, a)
    rows = []
    for f in fits:
        U, Z = load_UZ(f["dir"])
        P = M.weighted_memberships(U, Z, {x: tuple(v) for x, v in f["result"]["relations"].items()})["article"]["P"]
        rows.append({"seed": f["job"]["seed"], **{e: readings(P, n, *rs) for e, rs in S.items()}})
    return {"approach": a, "K": K, "group": g, "fits": len(fits), "rows": rows}


def _ms(x):
    x = np.array(x, float)
    return {"mean": float(x.mean()), "se": float(x.std(ddof=1) / math.sqrt(len(x))) if len(x) > 1 else None, "groups": len(x)}


def summarise(units):
    gm = {}                                            # (a, K, g) -> {quantity: group mean over seeds}
    for u in units:
        q = {}
        sets = [e for e in u["rows"][0] if e != "seed"]
        for e in sets:
            for nl in NULLS:
                for m in ("excess", "relative", "null"):
                    q[f"{e}|{nl}|{m}"] = float(np.mean([rw[e][nl][m] for rw in u["rows"]]))
            q[f"{e}|linked_mean"] = float(np.mean([rw[e]["linked_mean"] for rw in u["rows"]]))
            q[f"{e}|linked_articles_share"] = float(np.mean([rw[e]["linked_articles_share"] for rw in u["rows"]]))
            if e != "idea":
                for nl in NULLS:
                    q[f"{e}_over_idea|{nl}|relative"] = float(np.mean([rw[e][nl]["relative"] / rw["idea"][nl]["relative"]
                                                                        for rw in u["rows"]]))
        gm[(u["approach"], u["K"], u["group"])] = q
    out = {"cells": {}, "K_minus_K4": {}, "approach2_minus_approach1": {}}
    for (a, K) in sorted({(x, y) for x, y, _ in gm}):
        gs = sorted(g for x, y, g in gm if (x, y) == (a, K))
        keys = gm[(a, K, gs[0])]
        out["cells"][f"approach_{a}_K{K}"] = {k: _ms([gm[(a, K, g)][k] for g in gs]) for k in keys}
        if K != 4:
            out["K_minus_K4"][f"approach_{a}_K{K}"] = {k: _ms([gm[(a, K, g)][k] - gm[(a, 4, g)][k] for g in gs])
                                                       for k in keys if k.startswith("idea|") or "|relative" in k}
    for K in (4, 5, 6):
        gs = sorted(g for x, y, g in gm if x == 1 and y == K and (2, K, g) in gm)
        for key in ("idea|uniform|relative", "idea|degree|relative", "idea|uniform|excess", "idea|degree|excess"):
            out["approach2_minus_approach1"][f"K{K}|{key}"] = _ms([gm[(2, K, g)][key] - gm[(1, K, g)][key] for g in gs])
        # people sets differ by approach except journal and organisation (approach 1 organisation via authors)
        for k1, k2 in (("journal", "journal"), ("organisation (via authors)", "organisation"), ("author", "co-author tie")):
            for nl in NULLS:
                key = f"{nl}|relative"
                out["approach2_minus_approach1"][f"K{K}|{k1}->{k2}|{key}"] = _ms([gm[(2, K, g)][f"{k2}|{key}"] - gm[(1, K, g)][f"{k1}|{key}"] for g in gs])
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--only", help="a:K:group, for a test")
    a = ap.parse_args()
    ts = stage2_cells()
    if a.only:
        x, K, g = map(int, a.only.split(":")); ts = [t for t in ts if (t[0], t[1], t[3]) == (x, K, g)]
    print(len(ts), "tasks", flush=True)
    with Pool(a.workers) as p:
        units = []
        for u in p.imap_unordered(unit, ts):
            units.append(u); print(f"  approach {u['approach']} K {u['K']} group {u['group']}: {u['fits']} fits ({len(units)}/{len(ts)})", flush=True)
    units.sort(key=lambda u: (u["approach"], u["K"], u["group"]))
    json.dump({"cells_run": {str(k): v for k, v in CELLS.items()}, "summary": summarise(units) if not a.only else None,
               "per_group": units}, open(a.out, "w"), indent=1)
    print("written", a.out)


if __name__ == "__main__":
    main()
