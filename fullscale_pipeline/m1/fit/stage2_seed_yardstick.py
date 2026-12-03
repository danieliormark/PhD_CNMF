# Seed-noise yardstick for the summed-size check (owner 2026-12-03: "yes, re-run them with summed size and the seed-noise
# yardstick"; RL-478). How much do the weighted article memberships of two seeds of the same cell and hold-out group differ,
# measured as squared vs summed size was in fit/stage2_summed_size.py (RL-477)?
# Per seed pair (10 per group), for each column-weight form: the second seed's communities are matched to the first's
# (Hungarian assignment on the cosine between article membership columns); then per article the total variation distance
# ½ Σ_k |p_ik − q_i,π(k)| (mean and 95th percentile over articles), the share of articles whose largest membership is in a
# different (matched) community, and the Pearson correlation of co-membership over all article pairs (no matching needed).
# Same cells as fit/stage2_readings.CELLS. Summary: mean over pairs per group, mean ± SE over groups, beside the
# squared-vs-summed numbers of RL-477 (same fits).
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.stage2_seed_yardstick --out fit/results/stage2/weightform/seed_yardstick.json --workers 10
import os
os.environ.setdefault("M1_ALIGNED", "0")
import argparse, json, math
from itertools import combinations
from multiprocessing import Pool
import numpy as np
from scipy.optimize import linear_sum_assignment
from .stage2_readings import stage2_cells

FORMS = ("squared", "summed")


def compare(P, Q, iu):
    A = P / np.maximum(np.linalg.norm(P, axis=0), 1e-300); B = Q / np.maximum(np.linalg.norm(Q, axis=0), 1e-300)
    r, c = linear_sum_assignment(-(A.T @ B))
    Qm = Q[:, c[np.argsort(r)]]
    tv = 0.5 * np.abs(P - Qm).sum(1)
    return {"tv_mean": float(tv.mean()), "tv_p95": float(np.percentile(tv, 95)),
            "main_changed_share": float((P.argmax(1) != Qm.argmax(1)).mean()),
            "comembership_corr": float(np.corrcoef((P @ P.T)[iu], (Q @ Q.T)[iu])[0, 1])}


def unit(task):
    a, K, r, g, dirs = task
    from .aggregate import load_fit, load_UZ
    from . import measures as M
    fits = sorted([f for f in (load_fit(d) for d in dirs) if f["result"]["converged"]], key=lambda f: f["job"]["seed"])
    Ps = {fm: [] for fm in FORMS}
    for f in fits:
        U, Z = load_UZ(f["dir"]); rel = {x: tuple(v) for x, v in f["result"]["relations"].items()}
        for fm in FORMS:
            os.environ["M1_WEIGHT_FORM"] = fm
            Ps[fm].append(M.weighted_memberships(U, Z, rel)["article"]["P"])
    os.environ["M1_WEIGHT_FORM"] = "squared"
    iu = np.triu_indices(Ps["squared"][0].shape[0], 1)
    out = {"approach": a, "K": K, "group": g, "fits": len(fits), "seed_pairs": {}, "form_vs_form": []}
    for fm in FORMS:
        out["seed_pairs"][fm] = [compare(Ps[fm][i], Ps[fm][j], iu) for i, j in combinations(range(len(fits)), 2)]
    out["form_vs_form"] = [compare(Ps["squared"][i], Ps["summed"][i], iu) for i in range(len(fits))]
    return out


def _ms(x):
    x = np.array(x, float)
    return {"mean": float(x.mean()), "se": float(x.std(ddof=1) / math.sqrt(len(x))) if len(x) > 1 else None, "groups": len(x)}


def summarise(units):
    S = {}
    qs = ("tv_mean", "tv_p95", "main_changed_share", "comembership_corr")
    for (a, K) in sorted({(u["approach"], u["K"]) for u in units}):
        us = [u for u in units if u["approach"] == a and u["K"] == K]
        s = {f"seed_pairs_{fm}": {q: _ms([np.mean([p[q] for p in u["seed_pairs"][fm]]) for u in us]) for q in qs} for fm in FORMS}
        s["squared_vs_summed"] = {q: _ms([np.mean([p[q] for p in u["form_vs_form"]]) for u in us]) for q in qs}
        S[f"approach_{a}_K{K}"] = s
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
