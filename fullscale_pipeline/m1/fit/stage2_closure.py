# Closure readings at the stage-2 candidate K, option (b1) (owner 2026-12-04: "run b1 with the soft version as main and
# hard beside"; GLOSSARY E10). Saved fits only; aligned numbering (off-diagonal share needs it; the closure readings do
# not depend on numbering). Cells as fit/stage2_readings.CELLS (approach 1 K 4/5/6, approach 2 K 4/5/6/9; 10 groups x
# 5 seeds). Weighted memberships, squared size (main reading).
# Per fit and relation r (row facet a, column facet b; p_i, q_j = weighted memberships; visible ties T_r with values x;
# Omega_r = the cells the loss sees: observed rows x all columns, minus hidden cells, minus i = j in article x article):
#   SOFT (main): C_ij = sum_k p_ik q_jk; data between share = 1 - sum_T x C / sum_T x; reconstructed between share =
#     1 - sum_Omega xhat C / sum_Omega xhat; soft closure ratio = reconstructed / data. Chance = 1 - abar . bbar
#     (abar, bbar: tie-weighted mean memberships of the row / column ends).
#   HARD (beside, = fit/closure_check.py): the same with p, q replaced by one-hot main communities (largest membership);
#     also split by margin band: ties / cells with both ends of margin (largest - second largest) >= 0.2 vs at least one
#     end < 0.2.
#   Standing readings (2026-11-19): off-diagonal share of reconstructed tie weight (start_test2_analysis.offdiag);
#     co-membership on crossing / within ties and chance (blurring_check.one).
# The sums over Omega use K x K algebra: sum_Omega xhat_ij W_i (x) V_j = (W_obs^T U_a,obs) Z (V^T U_b)^T minus hidden and
# self cells, so no dense n_a x n_b matrix is formed.
# Summary: mean over seeds per group; mean +- SE over the 10 groups; mean within-group seed SD (yardstick); K - K 4 paired
# by group; approach 2 - approach 1 for the shared relations (parent x child, child x article, article x journal).
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.stage2_closure --out fit/results/stage2/stage2_closure.json --workers 10
import os
os.environ["M1_ALIGNED"] = "1"
import argparse, json, math
from multiprocessing import Pool
import numpy as np
from .stage2_readings import stage2_cells

BAND = 0.2


def xhat(U, Z, rd, r, c):
    return ((U[rd.row_facet][r] @ Z[rd.name]) * U[rd.col_facet][c]).sum(1)


def recon_kk(U, Z, rd, Wa, Wb, rmask=None, cmask=None):
    """R[m, m'] = sum over Omega (restricted to rows in rmask, columns in cmask) of xhat_ij Wa[i, m] Wb[j, m']."""
    a, b = rd.row_facet, rd.col_facet
    rows = rd.obs_row_mask.copy() if rmask is None else rd.obs_row_mask & rmask
    cols = np.ones(U[b].shape[0], bool) if cmask is None else cmask
    R = (Wa[rows].T @ U[a][rows]) @ Z[rd.name] @ (Wb[cols].T @ U[b][cols]).T
    hr, hc = rd.hid_row, rd.hid_col
    if len(hr):
        k = rows[hr] & cols[hc]; hr, hc = hr[k], hc[k]
        if len(hr):
            R -= (Wa[hr] * xhat(U, Z, rd, hr, hc)[:, None]).T @ Wb[hc]
    if rd.diag_masked:
        o = np.nonzero(rows & cols)[0]
        R -= (Wa[o] * xhat(U, Z, rd, o, o)[:, None]).T @ Wb[o]
    return R


def onehot(P):
    H = np.zeros_like(P); H[np.arange(len(P)), P.argmax(1)] = 1.0
    return H


def margin(P):
    s = np.sort(P, 1)
    return s[:, -1] - s[:, -2]


def relation_readings(U, Z, rd, Pa, Pb):
    r, c, v = rd.tie_row, rd.tie_col, rd.tie_val
    out = {}
    # soft
    C = (Pa[r] * Pb[c]).sum(1)
    Rs = recon_kk(U, Z, rd, Pa, Pb)
    d_s = 1 - float((v * C).sum() / v.sum()); r_s = 1 - float(np.trace(Rs) / Rs.sum())
    ab = (Pa[r] * v[:, None]).sum(0) / v.sum(); bb = (Pb[c] * v[:, None]).sum(0) / v.sum()
    out["soft"] = {"data_between": d_s, "recon_between": r_s, "ratio": r_s / d_s if d_s > 0 else None,
                   "chance_between": float(1 - ab @ bb)}
    # hard
    Ha, Hb = onehot(Pa), onehot(Pb)
    same = Pa[r].argmax(1) == Pb[c].argmax(1)
    Rh = recon_kk(U, Z, rd, Ha, Hb)
    d_h = float(v[~same].sum() / v.sum()); r_h = 1 - float(np.trace(Rh) / Rh.sum())
    ag = (Ha[r] * v[:, None]).sum(0) / v.sum(); bh = (Hb[c] * v[:, None]).sum(0) / v.sum()
    out["hard"] = {"data_between": d_h, "recon_between": r_h, "ratio": r_h / d_h if d_h > 0 else None,
                   "chance_between": float(1 - ag @ bh)}
    # hard by margin band
    sa, sb = margin(Pa) >= BAND, margin(Pb) >= BAND
    sharp_t = sa[r] & sb[c]
    Rh_s = recon_kk(U, Z, rd, Ha, Hb, sa, sb); Rh_n = Rh - Rh_s
    for lab, mt, R in (("both_ends_sharp", sharp_t, Rh_s), ("an_end_near_tie", ~sharp_t, Rh_n)):
        if mt.any() and R.sum() > 0:
            dd = float(v[mt & ~same].sum() / v[mt].sum()); rr = 1 - float(np.trace(R) / R.sum())
            out[f"hard_{lab}"] = {"tie_weight_share": float(v[mt].sum() / v.sum()), "recon_weight_share": float(R.sum() / Rh.sum()),
                                  "data_between": dd, "recon_between": rr, "ratio": rr / dd if dd > 0 else None}
        else:
            out[f"hard_{lab}"] = None
    return out


def unit(task):
    a, K, r_, g, dirs = task
    from .aggregate import load_fit, _rds_of, load_UZ
    from . import measures as M
    from .start_test2_analysis import offdiag
    from .blurring_check import one as blurring_one
    fits = sorted([f for f in (load_fit(d) for d in dirs) if f["result"]["converged"]], key=lambda f: f["job"]["seed"])
    rds = {rd.name: rd for rd in _rds_of(fits[0]["job"])}
    rows = []
    for f in fits:
        U, Z = load_UZ(f["dir"])
        wm = M.weighted_memberships(U, Z, {x: tuple(v) for x, v in f["result"]["relations"].items()})
        P = {x: d["P"] for x, d in wm.items()}
        od = offdiag(f, rds); bl = blurring_one(f, rds)
        row = {"seed": f["job"]["seed"], "relations": {}}
        for name, rd in rds.items():
            x = relation_readings(U, Z, rd, P[rd.row_facet], P[rd.col_facet])
            x["offdiag_share"] = od[name]["offdiag_share"]
            x["comembership"] = {k: bl["relation"][name][k] for k in ("co_membership_crossing", "co_membership_within", "co_membership_chance")}
            row["relations"][name] = x
        rows.append(row)
    return {"approach": a, "K": K, "group": g, "fits": len(fits), "rows": rows}


def flat(x, pre=""):
    out = {}
    for k, v in x.items():
        if isinstance(v, dict):
            out.update(flat(v, f"{pre}{k}|"))
        elif v is not None:
            out[pre + k] = float(v)
    return out


def _ms(x):
    x = np.array(x, float)
    return {"mean": float(x.mean()), "se": float(x.std(ddof=1) / math.sqrt(len(x))) if len(x) > 1 else None, "groups": len(x)}


def summarise(units):
    gm, sd = {}, {}
    for u in units:
        fl = [flat(rw["relations"]) for rw in u["rows"]]
        keys = set().union(*fl)
        gm[(u["approach"], u["K"], u["group"])] = {k: float(np.mean([f[k] for f in fl if k in f])) for k in keys}
        sd[(u["approach"], u["K"], u["group"])] = {k: float(np.std([f[k] for f in fl if k in f], ddof=1)) for k in keys
                                                   if sum(k in f for f in fl) > 1}
    out = {"cells": {}, "K_minus_K4": {}, "approach2_minus_approach1": {}}
    for (a, K) in sorted({(x, y) for x, y, _ in gm}):
        gs = sorted(g for x, y, g in gm if (x, y) == (a, K))
        keys = sorted(set().union(*[gm[(a, K, g)] for g in gs]))
        c = f"approach_{a}_K{K}"
        out["cells"][c] = {k: {**_ms([gm[(a, K, g)][k] for g in gs if k in gm[(a, K, g)]]),
                               "seed_sd": float(np.mean([sd[(a, K, g)][k] for g in gs if k in sd[(a, K, g)]])) if any(k in sd[(a, K, g)] for g in gs) else None}
                           for k in keys}
        if K != 4:
            out["K_minus_K4"][c] = {k: _ms([gm[(a, K, g)][k] - gm[(a, 4, g)][k] for g in gs if k in gm[(a, K, g)] and k in gm.get((a, 4, g), {})])
                                    for k in keys if any(k in gm.get((a, 4, g), {}) for g in gs)}
    for K in (4, 5, 6):
        gs = sorted(g for x, y, g in gm if x == 1 and y == K and (2, K, g) in gm)
        keys = sorted(set(gm[(1, K, gs[0])]) & set(gm[(2, K, gs[0])]))
        out["approach2_minus_approach1"][f"K{K}"] = {k: _ms([gm[(2, K, g)][k] - gm[(1, K, g)][k] for g in gs]) for k in keys}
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
            units.append(u); print(f"  approach {u['approach']} K {u['K']} group {u['group']} ({len(units)}/{len(ts)})", flush=True)
    units.sort(key=lambda u: (u["approach"], u["K"], u["group"]))
    json.dump({"summary": summarise(units) if not a.only else None, "per_group": units}, open(a.out, "w"), indent=1)
    print("written", a.out)


if __name__ == "__main__":
    main()
