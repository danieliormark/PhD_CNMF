# Summed-size sensitivity check of the weighted article memberships (owner 2026-12-03: "yes, run the summed-size
# sensitivity check"). Main reading (ticket 100, GLOSSARY "Column weights"): column weight by squared size,
#   w_k = sqrt( Σ_r ‖S_{r,k}‖² ),  S_{r,k} = Ũ_art[:,k] (Z̃_r[k,:] Ũ_gᵀ)   (Ũ: columns of unit Euclidean norm; Z̃: core
#   matrix carrying the norms), summed over the relations involving articles.
# Variant (summed size, the counterpart for the KL loss): v_k = Σ_r (sum of the cells of S_{r,k}) ÷ Ũ_art[:,k] column sum,
#   i.e. v_k = Σ_r Σ_l Z̃_r[k,l] b_l with b_l = Σ_j Ũ_g[j,l] (other facet's column sums; over observed rows when the other
#   facet is the relation's row facet, as fit.measures.parts); article×article counted on both sides; core cells at the
#   positivity floor (raw ≤ 1e-7) read as 0; same cut-off 1e-3 × max. Then p_ik ∝ Ũ_art[i,k] v_k is exactly the share of
#   article i's reconstructed tie weight (summed over those relations) that passes through community k.
# Same fits, cells and pair sets as fit/stage2_dc_coherence.py (approach 1 K 4/5/6, approach 2 K 4/5/6/9; 10 groups ×
# 5 seeds; visible ties). Per fit: how far the two membership matrices differ (per article: total variation distance
# ½ Σ_k |p_ik − q_ik|; share of articles whose largest membership changes community; Pearson correlation of co-membership
# over all pairs) and every coherence reading (uniform and degree nulls) under both. Summary: mean over seeds per group,
# then mean ± SE over groups; variant − main paired by group; approach 2 − approach 1 and K − K 4 under the variant.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.stage2_summed_size --out fit/results/stage2/stage2_summed_size.json --workers 10
import os
os.environ.setdefault("M1_ALIGNED", "0")
import argparse, json, math
from multiprocessing import Pool
import numpy as np
from .stage2_readings import stage2_cells, CELLS
from .stage2_dc_coherence import pair_sets, readings, NULLS

FLOOR = 1e-7


def summed_weights(Un, Zs, Zraw, relations, rds, f="article"):
    v = np.zeros(Un[f].shape[1])
    for r, (a, b) in relations.items():
        z = np.where(Zraw[r] <= FLOOR, 0.0, Zs[r])
        if a == f:
            v += z @ Un[b].sum(0)
        if b == f:
            v += z.T @ (Un[a] * rds[r].obs_row_mask[:, None]).sum(0)
    return np.where(v < 1e-3 * v.max(), 0.0, v) if v.max() > 0 else v


def unit(task):
    a, K, r_, g, dirs = task
    from .aggregate import load_fit, _rds_of, load_UZ
    from . import measures as M
    fits = sorted([f for f in (load_fit(d) for d in dirs) if f["result"]["converged"]], key=lambda f: f["job"]["seed"])
    rdl = {rd.name: rd for rd in _rds_of(fits[0]["job"])}
    n, S = pair_sets(rdl, a)
    iu = np.triu_indices(n, 1)
    rows = []
    for f in fits:
        U, Z = load_UZ(f["dir"])
        rel = {x: tuple(v) for x, v in f["result"]["relations"].items()}
        wm = M.weighted_memberships(U, Z, rel)["article"]
        Un, Zs = M.normalised(U, Z, rel)
        v = summed_weights(Un, Zs, Z, rel, rdl)
        Y = Un["article"] * v
        Q = Y / np.maximum(Y.sum(1), 1e-300)[:, None]
        P = wm["P"]
        cP, cQ = (P @ P.T)[iu], (Q @ Q.T)[iu]
        rows.append({"seed": f["job"]["seed"],
                     "weights_squared_share": (wm["w"] / wm["w"].sum()).tolist(), "weights_summed_share": (v / v.sum()).tolist(),
                     "tv_mean": float(0.5 * np.abs(P - Q).sum(1).mean()),
                     "tv_p95": float(np.percentile(0.5 * np.abs(P - Q).sum(1), 95)),
                     "main_changed_share": float((P.argmax(1) != Q.argmax(1)).mean()),
                     "comembership_corr": float(np.corrcoef(cP, cQ)[0, 1]),
                     "squared": {e: readings(P, n, *rs) for e, rs in S.items()},
                     "summed": {e: readings(Q, n, *rs) for e, rs in S.items()}})
    return {"approach": a, "K": K, "group": g, "fits": len(fits), "rows": rows}


def _ms(x):
    x = np.array(x, float)
    return {"mean": float(x.mean()), "se": float(x.std(ddof=1) / math.sqrt(len(x))) if len(x) > 1 else None, "groups": len(x)}


def group_means(u):
    q = {k: float(np.mean([rw[k] for rw in u["rows"]])) for k in ("tv_mean", "tv_p95", "main_changed_share", "comembership_corr")}
    sets = list(u["rows"][0]["squared"])
    for var in ("squared", "summed"):
        for e in sets:
            for nl in NULLS:
                q[f"{var}|{e}|{nl}|relative"] = float(np.mean([rw[var][e][nl]["relative"] for rw in u["rows"]]))
                if e != "idea":
                    q[f"{var}|{e}_over_idea|{nl}|relative"] = float(np.mean([rw[var][e][nl]["relative"] / rw[var]["idea"][nl]["relative"]
                                                                            for rw in u["rows"]]))
    return q


def summarise(units):
    gm = {(u["approach"], u["K"], u["group"]): group_means(u) for u in units}
    out = {"cells": {}, "summed_minus_squared": {}, "K_minus_K4": {}, "approach2_minus_approach1": {}}
    for (a, K) in sorted({(x, y) for x, y, _ in gm}):
        gs = sorted(g for x, y, g in gm if (x, y) == (a, K))
        keys = list(gm[(a, K, gs[0])])
        c = f"approach_{a}_K{K}"
        out["cells"][c] = {k: _ms([gm[(a, K, g)][k] for g in gs]) for k in keys}
        out["summed_minus_squared"][c] = {k[len("summed|"):]: _ms([gm[(a, K, g)][k] - gm[(a, K, g)]["squared|" + k[len("summed|"):]] for g in gs])
                                          for k in keys if k.startswith("summed|")}
        if K != 4:
            out["K_minus_K4"][c] = {k: _ms([gm[(a, K, g)][k] - gm[(a, 4, g)][k] for g in gs]) for k in keys if "|" in k}
    for K in (4, 5, 6):
        gs = sorted(g for x, y, g in gm if x == 1 and y == K and (2, K, g) in gm)
        for var in ("squared", "summed"):
            for nl in NULLS:
                k = f"{var}|idea|{nl}|relative"
                out["approach2_minus_approach1"][f"K{K}|{k}"] = _ms([gm[(2, K, g)][k] - gm[(1, K, g)][k] for g in gs])
                k1, k2 = f"{var}|author|{nl}|relative", f"{var}|co-author tie|{nl}|relative"
                out["approach2_minus_approach1"][f"K{K}|{var}|author->co-author tie|{nl}|relative"] = _ms([gm[(2, K, g)][k2] - gm[(1, K, g)][k1] for g in gs])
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
