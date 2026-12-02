# Stage-2 readings before the K choice (owner 2026-12-02: "run a, b, c, d and e"; RL-468). Saved fits only; J* (binary
# journals) at each K's r* (reading B1, fit/results/stage2/stage2_analysis_K4.json). Cells: approach 1 K 4, 5, 6;
# approach 2 K 4, 5, 6, 9 (the candidates under discussion; K 5 = the K inspected before, as the bridge). 10 hold-out
# groups × 5 seeds per cell.
#   (b) community reproducibility over all 10 groups — the inspection's reading (RL-457) extended:
#       within group: for each fit and community, the largest cosine between its article-membership column and any column
#       of each of the group's other 4 seeds, mean over those seeds; chance = the same with the other seed's articles
#       shuffled (5 shuffles per seed). Across groups: the same for seed 1 of each group against seed 1 of the other 9
#       groups (different held-out cells, so a community found again there is not tied to one hold-out pattern).
#       Per community also its size (mean article membership). Per fit: mean reproducibility, share of communities within
#       0.2 of their chance level (RL-457's reading), and the article-membership mass in those communities.
#   (c) people coherence beside idea coherence, per fit: co-membership excess = mean Σ_k p_ik p_jk over article pairs that
#       share an entity − mean over all pairs (swap_link_measure.one, the D1 reading: approach 1 author / organisation via
#       authors / journal; approach 2 co-author tie / organisation / journal), and the idea reading on the same fit
#       (pairs sharing ≥ 1 child hyperedge, d1_extra.idea_one). Absolute and relative (÷ all-pairs mean) excess; the ratio
#       people ÷ idea shows whether a finer K separates people more than ideas.
# Summary per cell: mean ± SE over hold-out groups of the per-group means over seeds.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.stage2_readings --out fit/results/stage2/stage2_readings.json --workers 10
import os
os.environ.setdefault("M1_ALIGNED", "0")
import argparse, json, math
from collections import defaultdict
from multiprocessing import Pool
import numpy as np

ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits"
K_JSON = "fit/results/stage2/stage2_analysis_K4.json"
CELLS = {1: (4, 5, 6), 2: (4, 5, 6, 9)}
STAGE_DIRS = [os.path.join(ROOT, s) for s in ("stage1", "stage2", "stage2_K4")]


def stage2_cells(cells=CELLS):
    """[(approach, K, r, group, [fit dirs])] for J* at each K's r*, every hold-out group; fits with a result.json."""
    from .stage2_analysis import _jobs_of
    d = json.load(open(K_JSON))
    want = {}
    for a, Ks in cells.items():
        o = d[f"approach_{a}"]
        for K in Ks:
            want[(a, K)] = (o["J_star"], float(o["K_curve"][str(K)]["r"]))
    by = defaultdict(list)
    for sd in STAGE_DIRS:
        for j, dd in _jobs_of(sd):
            key = (j["approach"], j["K"])
            arm = j.get("arm") or {}
            if key in want and arm.get("j") == want[key][0] and abs(float(arm.get("r", -1)) - want[key][1]) <= 1e-9 \
                    and os.path.exists(dd + "/result.json"):
                by[(j["approach"], j["K"], want[key][1], j["group"])].append(dd)
    return [(a, K, r, g, sorted(ds)) for (a, K, r, g), ds in sorted(by.items())]


def _cos_best(Pa, Pb):
    A = Pa / np.maximum(np.linalg.norm(Pa, axis=0), 1e-300); B = Pb / np.maximum(np.linalg.norm(Pb, axis=0), 1e-300)
    return (A.T @ B).max(1)


def _P(f):
    from .aggregate import load_UZ
    from . import measures as M
    U, Z = load_UZ(f["dir"])
    return M.weighted_memberships(U, Z, {r: tuple(v) for r, v in f["result"]["relations"].items()})["article"]["P"]


def _repro_summary(P, rep, ch):
    size = P.sum(0) / P.shape[0]; near = (rep - ch) < 0.2
    return {"mean": float(rep.mean()), "chance_mean": float(ch.mean()), "excess_mean": float((rep - ch).mean()),
            "size_weighted": float((size * rep).sum() / size.sum()), "near_chance_share": float(near.mean()),
            "near_chance_mass": float(size[near].sum() / size.sum()), "min": float(rep.min())}


def unit(task):
    a, K, r, g, dirs = task
    from .aggregate import load_fit, _rds_of
    from .swap_link_measure import one as swap_one
    from . import d1_extra as X
    fits = sorted([f for f in (load_fit(d) for d in dirs) if f["result"]["converged"]], key=lambda f: f["job"]["seed"])
    Ps = [_P(f) for f in fits]
    rng = np.random.default_rng([a, K, g, 107])
    rows = []
    c = None
    for i, f in enumerate(fits):
        others = [Ps[j] for j in range(len(fits)) if j != i]
        rep = np.mean([_cos_best(Ps[i], Po) for Po in others], 0)
        ch = np.mean([_cos_best(Ps[i], Po[rng.permutation(len(Po))]) for Po in others for _ in range(5)], 0)
        rds = _rds_of(f["job"]); rd_by = {rd.name: rd for rd in rds}
        c = c or X._content(rd_by)
        idea = X.idea_one(f, rd_by, c)
        ppl = swap_one(f, {}, rds=rds)
        rows.append({"seed": f["job"]["seed"], "repro_within": _repro_summary(Ps[i], rep, ch),
                     "size": (Ps[i].sum(0) / Ps[i].shape[0]).tolist(), "repro_per_community": rep.tolist(),
                     "chance_per_community": ch.tolist(),
                     "idea": {"excess": idea["idea_excess"], "all_pairs": idea["co_membership_mean"],
                              "relative": idea["idea_excess"] / idea["co_membership_mean"]},
                     "people": {e: {"excess": v["model_excess"], "relative": v["model_excess"] / v["model_all"], "pairs": v["pairs"]}
                                for e, v in ppl.items()}})
    return {"approach": a, "K": K, "r": r, "group": g, "fits": len(fits), "rows": rows,
            "seed1_P": Ps[0] if fits and fits[0]["job"]["seed"] == 1 else None}


def across_groups(units):
    """Seed 1 of each group against seed 1 of every other group of the same cell."""
    out = defaultdict(list)
    by = defaultdict(dict)
    for u in units:
        if u["seed1_P"] is not None:
            by[(u["approach"], u["K"])][u["group"]] = u["seed1_P"]
    for (a, K), Pg in by.items():
        rng = np.random.default_rng([a, K, 7])
        for g, P in Pg.items():
            others = [Q for h, Q in Pg.items() if h != g]
            rep = np.mean([_cos_best(P, Q) for Q in others], 0)
            ch = np.mean([_cos_best(P, Q[rng.permutation(len(Q))]) for Q in others for _ in range(2)], 0)
            out[(a, K)].append({"group": g, **_repro_summary(P, rep, ch)})
    return out


def _ms(x):
    x = np.array(x, float)
    return {"mean": float(x.mean()), "se": float(x.std(ddof=1) / math.sqrt(len(x))) if len(x) > 1 else None, "groups": len(x)}


def summarise(units, across):
    S = {}
    for (a, K) in sorted({(u["approach"], u["K"]) for u in units}):
        us = [u for u in units if u["approach"] == a and u["K"] == K]
        gm = lambda get: _ms([np.mean([get(rw) for rw in u["rows"]]) for u in us])
        s = {"r": us[0]["r"], "fits": sum(u["fits"] for u in us),
             "repro_within": {q: gm(lambda rw, q=q: rw["repro_within"][q]) for q in us[0]["rows"][0]["repro_within"]},
             "repro_across_groups": {q: _ms([x[q] for x in across[(a, K)]]) for q in across[(a, K)][0] if q != "group"},
             "idea": {q: gm(lambda rw, q=q: rw["idea"][q]) for q in ("excess", "relative", "all_pairs")},
             "people": {e: {q: gm(lambda rw, e=e, q=q: rw["people"][e][q]) for q in ("excess", "relative")}
                        for e in us[0]["rows"][0]["people"]}}
        s["people_over_idea_relative"] = {e: gm(lambda rw, e=e: rw["people"][e]["relative"] / rw["idea"]["relative"])
                                          for e in us[0]["rows"][0]["people"]}
        S[f"approach_{a}_K{K}"] = s
    return S


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True); ap.add_argument("--workers", type=int, default=1)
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
    across = across_groups(units)
    for u in units:
        u.pop("seed1_P", None)
    units.sort(key=lambda u: (u["approach"], u["K"], u["group"]))
    json.dump({"cells": {f"{k}": v for k, v in CELLS.items()}, "summary": summarise(units, across) if not a.only else None,
               "across_groups": {f"approach_{x}_K{K}": v for (x, K), v in across.items()}, "per_group": units},
              open(a.out, "w"), indent=1, default=float)
    print("written", a.out)


if __name__ == "__main__":
    main()
