# Largest and second-largest membership at the stage-2 candidate K (owner 2026-12-04: "do we know the distribution of
# the largest and second largest community membership values under k=4,5 and 6? Under high sharpness it can be ok but under
# low sharpness ... this method [main-community closure ratio] may not be accurate"). Saved fits only; cheap reporting.
# Per fit, per facet (entities with >= 1 visible tie in the fit's relations), weighted memberships (squared size, the main
# reading): p1 = largest, p2 = second largest, margin = p1 - p2. Quantiles (5/25/50/75/95 %) and shares with margin below
# 0.1 / 0.2 / 0.5. Per relation: share of visible tie weight with at least one end of margin < 0.1 / < 0.2 (the ties whose
# within / crossing class an argmax label decides on a near tie).
# Main-community stability by margin (articles): per seed pair of one hold-out group, the second seed's communities matched
# to the first's (Hungarian on cosine of article membership columns, as fit/stage2_seed_yardstick.py); share of articles
# whose main community differs, by the article's margin in the first seed (bins 0-0.1, 0.1-0.2, 0.2-0.5, 0.5-1).
# Summary: mean over seeds (pairs) per group, then mean ± SE over the 10 groups. Cells as fit/stage2_readings.CELLS.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.stage2_membership_margins --out fit/results/stage2/membership_margins.json --workers 10
import os
os.environ.setdefault("M1_ALIGNED", "0")
import argparse, json, math
from itertools import combinations
from multiprocessing import Pool
import numpy as np
from scipy.optimize import linear_sum_assignment
from .stage2_readings import stage2_cells

QS = (5, 25, 50, 75, 95)
CUTS = (0.1, 0.2, 0.5)
BINS = ((0.0, 0.1), (0.1, 0.2), (0.2, 0.5), (0.5, 1.01))


def top2(P):
    s = np.sort(P, axis=1)
    return s[:, -1], s[:, -2]


def unit(task):
    a, K, r_, g, dirs = task
    from .aggregate import load_fit, _rds_of, load_UZ
    from . import measures as M
    fits = sorted([f for f in (load_fit(d) for d in dirs) if f["result"]["converged"]], key=lambda f: f["job"]["seed"])
    rds = _rds_of(fits[0]["job"])
    active = {}
    for rd in rds:
        for fac, idx in ((rd.row_facet, rd.tie_row), (rd.col_facet, rd.tie_col)):
            m = active.setdefault(fac, np.zeros(rd.shape[0] if fac == rd.row_facet else rd.shape[1], bool))
            m[idx] = True
    per_fit, Ps = [], []
    for f in fits:
        U, Z = load_UZ(f["dir"])
        wm = M.weighted_memberships(U, Z, {x: tuple(v) for x, v in f["result"]["relations"].items()})
        row = {"facets": {}, "relations": {}}
        marg = {}
        for fac, m in active.items():
            if fac not in wm:
                continue
            p1, p2 = top2(wm[fac]["P"][m])
            mg = p1 - p2
            full = np.full(len(m), np.nan); full[m] = (wm[fac]["P"][m].max(1) - top2(wm[fac]["P"][m])[1]); marg[fac] = full
            row["facets"][fac] = {"n": int(m.sum()),
                                  **{f"p1_q{q}": float(np.percentile(p1, q)) for q in QS},
                                  **{f"p2_q{q}": float(np.percentile(p2, q)) for q in QS},
                                  **{f"margin_q{q}": float(np.percentile(mg, q)) for q in QS},
                                  "p1_mean": float(p1.mean()), "p2_mean": float(p2.mean()),
                                  **{f"margin_below_{c}": float((mg < c).mean()) for c in CUTS}}
        for rd in rds:
            if rd.row_facet not in marg or rd.col_facet not in marg:
                continue
            x = rd.tie_val; mr = marg[rd.row_facet][rd.tie_row]; mc = marg[rd.col_facet][rd.tie_col]
            row["relations"][rd.name] = {f"tie_weight_end_below_{c}": float((x * ((mr < c) | (mc < c))).sum() / x.sum())
                                         for c in (0.1, 0.2)}
        per_fit.append(row)
        Ps.append((wm["article"]["P"][active["article"]], marg["article"][active["article"]]))
    pairs = []
    for i, j in combinations(range(len(Ps)), 2):
        P, mg = Ps[i]; Q, _ = Ps[j]
        A = P / np.maximum(np.linalg.norm(P, axis=0), 1e-300); B = Q / np.maximum(np.linalg.norm(Q, axis=0), 1e-300)
        rr, cc = linear_sum_assignment(-(A.T @ B)); Qm = Q[:, cc[np.argsort(rr)]]
        ch = P.argmax(1) != Qm.argmax(1)
        pairs.append({"all": float(ch.mean()),
                      **{f"bin_{lo}_{hi}": (float(ch[(mg >= lo) & (mg < hi)].mean()) if ((mg >= lo) & (mg < hi)).any() else None)
                         for lo, hi in BINS},
                      **{f"share_bin_{lo}_{hi}": float(((mg >= lo) & (mg < hi)).mean()) for lo, hi in BINS},
                      **{f"changed_from_bin_{lo}_{hi}": float((ch & (mg >= lo) & (mg < hi)).sum() / max(ch.sum(), 1)) for lo, hi in BINS}})
    return {"approach": a, "K": K, "group": g, "fits": len(fits), "per_fit": per_fit, "seed_pairs": pairs}


def _ms(x):
    x = np.array([v for v in x if v is not None], float)
    if not len(x):
        return None
    return {"mean": float(x.mean()), "se": float(x.std(ddof=1) / math.sqrt(len(x))) if len(x) > 1 else None, "groups": len(x)}


def summarise(units):
    S = {}
    for (a, K) in sorted({(u["approach"], u["K"]) for u in units}):
        us = [u for u in units if u["approach"] == a and u["K"] == K]
        c = {"facets": {}, "relations": {}, "main_change_by_margin": {}}
        for fac in us[0]["per_fit"][0]["facets"]:
            keys = us[0]["per_fit"][0]["facets"][fac]
            c["facets"][fac] = {k: _ms([np.mean([pf["facets"][fac][k] for pf in u["per_fit"]]) for u in us]) for k in keys}
        for rel in us[0]["per_fit"][0]["relations"]:
            keys = us[0]["per_fit"][0]["relations"][rel]
            c["relations"][rel] = {k: _ms([np.mean([pf["relations"][rel][k] for pf in u["per_fit"]]) for u in us]) for k in keys}
        for k in us[0]["seed_pairs"][0]:
            c["main_change_by_margin"][k] = _ms([np.mean([p[k] for p in u["seed_pairs"] if p[k] is not None])
                                                 if any(p[k] is not None for p in u["seed_pairs"]) else None for u in us])
        S[f"approach_{a}_K{K}"] = c
    return S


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
    json.dump({"summary": summarise(units), "per_group": units}, open(a.out, "w"), indent=1)
    print("written", a.out)


if __name__ == "__main__":
    main()
