# (h) Optimisation checks of the diagonal cores (ticket 107; review = repository-root file "triangulation on community
# link absorption"; owner 2026-12-06: "I approve tests a-f as well as g-h"; jobs RL-511, fit/absorption_review_jobs.py;
# readings RL-513). Saved fits only, no fitting.
#
# h1 (real data, K 4, both approaches; stage core_start_K4). Each check fit is paired with the stage-2 production fit of
# the same approach, hold-out group and seed (production start: diagonal plus off-diagonal cells at 10 % of the
# diagonal). Variants: "random" (random start, every core cell non-zero), "offdiag50" (off-diagonal cells start at 50 %
# of the diagonal), "diagonal" (every core held diagonal throughout, solver diagonal_cores="all").
# Per fit: convergence, epochs; final training data loss (sum over relations of w_r loss_r) and the objective (data loss
# + lambda_child R/S); held-out existence and value scores (heldout_two_part_combined, main-setting weights); per
# relation the off-diagonal share of the reconstructed tie weight (measures.parts, no floor zeroing) and the off-diagonal
# core gradient gamma_kl = 1 - H_kl/G_kl (fit/absorption_review_checks.gamma; gamma < 0: raising Z_kl would lower the
# loss); membership agreement with the paired production fit: Hungarian-matched cosines of the weighted membership columns
# stacked over all facets (fit/worlds.matched_cosines; aligned numbering, M1_ALIGNED=1).
# Yardstick: the same differences and agreement between production fits of the same group with different seeds (5 seeds,
# 10 pairs per group, 100 per approach): what a change of start seed alone does.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.core_start_analysis --workers 10
import os
os.environ.setdefault("M1_ALIGNED", "1")
import argparse, glob, itertools, json
from collections import defaultdict
from multiprocessing import Pool
import numpy as np

ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits"
OUT = "fit/results/core_start_K4/core_start_readings"


def variant(job):
    if job.get("diagonal_cores"):
        return "diagonal"
    if job.get("start") == "random":
        return "random"
    if job.get("offdiag_level") == 0.5:
        return "offdiag50"
    return "production"


def read_fit(d, rds):
    from . import measures as M
    from .aggregate import load_fit, load_UZ
    from .absorption_review_checks import gamma, gamma_summary
    f = load_fit(d); res = f["result"]; meas = f["measures"] if "measures" in f else json.load(open(d + "/measures.json"))
    U, Z = load_UZ(d)
    K = next(iter(U.values())).shape[1]; off = ~np.eye(K, dtype=bool)
    o = {"dir": d, "variant": variant(f["job"]), "seed": f["job"]["seed"], "converged": res["converged"],
         "epochs": res["epochs"], "data_loss": res["data_loss_history"][-1], "objective": res["loss_history"][-1],
         "relation_loss": res["final_relation_loss"], "heldout": meas["heldout_two_part_combined"],
         "offdiag_share": {}, "gamma": {}}
    for rd in rds:
        P, T = M.parts(U, Z, rd, floor_zero=None)
        o["offdiag_share"][rd.name] = float(P[off].sum() / T)
        o["gamma"][rd.name] = gamma_summary(gamma(U, Z, rd), Z[rd.name])
    return o, U, Z


def agreement(Ua, Za, Ub, Zb, rel):
    from .worlds import matched_cosines
    c, _ = matched_cosines(Ua, Ub, Za, Zb, rel)
    return {"min": float(c.min()), "mean": float(c.mean())}


def unit(task):
    a, K, r_, grp, prod_dirs = task
    from .aggregate import load_fit, _rds_of
    alt = []
    for d in glob.glob(f"{ROOT}/core_start_K4/*"):
        j = json.load(open(d + "/spec.json"))["job"]
        if j["approach"] == a and j["group"] == grp and os.path.exists(d + "/measures.json"):
            alt.append(d)
    rds = _rds_of(load_fit(prod_dirs[0])["job"])
    rel = {rd.name: (rd.row_facet, rd.col_facet) for rd in rds}
    prod = {}
    for d in prod_dirs:
        o, U, Z = read_fit(d, rds); prod[o["seed"]] = (o, U, Z)
    rows = []
    for d in alt:
        o, U, Z = read_fit(d, rds)
        po, pU, pZ = prod[o["seed"]]
        o["paired_production"] = po["dir"]
        o["d_data_loss"] = o["data_loss"] - po["data_loss"]; o["d_objective"] = o["objective"] - po["objective"]
        o["d_heldout"] = {k: o["heldout"][k] - po["heldout"][k] for k in ("existence", "value")}
        o["agreement_with_production"] = agreement(U, Z, pU, pZ, rel)
        rows.append(o)
    yard = []
    for s1, s2 in itertools.combinations(sorted(prod), 2):
        (o1, U1, Z1), (o2, U2, Z2) = prod[s1], prod[s2]
        yard.append({"seeds": [s1, s2], "abs_d_data_loss": abs(o1["data_loss"] - o2["data_loss"]),
                     "abs_d_objective": abs(o1["objective"] - o2["objective"]),
                     "d_heldout": {k: o2["heldout"][k] - o1["heldout"][k] for k in ("existence", "value")},
                     "agreement": agreement(U2, Z2, U1, Z1, rel)})
    return {"approach": a, "group": grp, "production": [prod[s][0] for s in sorted(prod)], "alternatives": rows,
            "production_pairs": yard}


def summarise(units):
    log, S = [], {}
    for a in sorted({u["approach"] for u in units}):
        us = [u for u in units if u["approach"] == a]
        prod = [o for u in us for o in u["production"] if o["seed"] in (1, 2)]
        yard = [y for u in us for y in u["production_pairs"]]
        yl = np.array([y["abs_d_data_loss"] for y in yard]); yo = np.array([y["abs_d_objective"] for y in yard])
        ye = np.array([y["d_heldout"]["existence"] for y in yard]); yv = np.array([y["d_heldout"]["value"] for y in yard])
        ya = np.array([y["agreement"]["min"] for y in yard]); yam = np.array([y["agreement"]["mean"] for y in yard])
        S[f"approach_{a}"] = {"yardstick": {"pairs": len(yard), "abs_d_data_loss_q50_q95": [float(np.median(yl)), float(np.percentile(yl, 95))],
                                            "abs_d_objective_q50_q95": [float(np.median(yo)), float(np.percentile(yo, 95))],
                                            "d_existence_sd": float(ye.std(ddof=1)), "d_value_sd": float(yv.std(ddof=1)),
                                            "agreement_min_q05_q50": [float(np.percentile(ya, 5)), float(np.median(ya))],
                                            "agreement_mean_q05_q50": [float(np.percentile(yam, 5)), float(np.median(yam))]}}
        mean_prod = np.mean([o["data_loss"] for o in prod])
        log.append(f"=== approach {a}: production seed pairs ({len(yard)}): |d data loss| median {np.median(yl):.2f} q95 "
                   f"{np.percentile(yl, 95):.2f} (mean data loss {mean_prod:.1f}); |d objective| median {np.median(yo):.2f} q95 "
                   f"{np.percentile(yo, 95):.2f}; d held-out existence SD {ye.std(ddof=1):.4f}, value SD {yv.std(ddof=1):.4f}; "
                   f"matched cosine min q05/q50 {np.percentile(ya, 5):.3f}/{np.median(ya):.3f}, mean q05/q50 "
                   f"{np.percentile(yam, 5):.3f}/{np.median(yam):.3f}")
        rels = sorted(prod[0]["offdiag_share"])
        log.append("    production (seeds 1-2) off-diagonal share median [max]: " + ", ".join(
            f"{r} {np.median([o['offdiag_share'][r] for o in prod]):.4f} [{max(o['offdiag_share'][r] for o in prod):.4f}]" for r in rels))
        for v in ("random", "offdiag50", "diagonal"):
            rows = [o for u in us for o in u["alternatives"] if o["variant"] == v]
            if not rows:
                continue
            dl = np.array([o["d_data_loss"] for o in rows]); do = np.array([o["d_objective"] for o in rows])
            de = np.array([o["d_heldout"]["existence"] for o in rows]); dv = np.array([o["d_heldout"]["value"] for o in rows])
            am = np.array([o["agreement_with_production"]["min"] for o in rows])
            amm = np.array([o["agreement_with_production"]["mean"] for o in rows])
            S[f"approach_{a}"][v] = {"fits": len(rows), "converged": int(sum(o["converged"] for o in rows)),
                                     "epochs_q50_max": [float(np.median([o["epochs"] for o in rows])), int(max(o["epochs"] for o in rows))],
                                     "d_data_loss": {"mean": float(dl.mean()), "se": float(dl.std(ddof=1) / np.sqrt(len(dl))), "min": float(dl.min()), "max": float(dl.max()), "lower": int((dl < 0).sum())},
                                     "d_objective": {"mean": float(do.mean()), "se": float(do.std(ddof=1) / np.sqrt(len(do))), "min": float(do.min()), "max": float(do.max()), "lower": int((do < 0).sum())},
                                     "d_existence": {"mean": float(de.mean()), "se": float(de.std(ddof=1) / np.sqrt(len(de)))},
                                     "d_value": {"mean": float(dv.mean()), "se": float(dv.std(ddof=1) / np.sqrt(len(dv)))},
                                     "agreement_min_q05_q50": [float(np.percentile(am, 5)), float(np.median(am))],
                                     "agreement_mean_q50": float(np.median(amm)),
                                     "offdiag_share_median_max": {r: [float(np.median([o["offdiag_share"][r] for o in rows])),
                                                                      float(max(o["offdiag_share"][r] for o in rows))] for r in rels},
                                     "gamma_offdiag_min": {r: float(min(o["gamma"][r]["offdiag_min"] for o in rows)) for r in rels},
                                     "gamma_fits_negative": {r: int(sum(o["gamma"][r]["offdiag_negative"] > 0 for o in rows)) for r in rels},
                                     "gamma_diag_abs_max": float(max(o["gamma"][r]["diag_abs_max"] for o in rows for r in rels))}
            x = S[f"approach_{a}"][v]
            log.append(f"--- {v}: {x['fits']} fits, converged {x['converged']}, epochs median {x['epochs_q50_max'][0]:.0f} max {x['epochs_q50_max'][1]}")
            log.append(f"    d data loss (variant - paired production) mean {dl.mean():+.2f} (SE {x['d_data_loss']['se']:.2f}; range "
                       f"{dl.min():+.2f}..{dl.max():+.2f}; lower in {x['d_data_loss']['lower']}/{len(dl)}); d objective mean {do.mean():+.2f} "
                       f"(range {do.min():+.2f}..{do.max():+.2f}; lower in {x['d_objective']['lower']}/{len(do)})")
            log.append(f"    d held-out existence {de.mean():+.4f} (SE {x['d_existence']['se']:.4f}), value {dv.mean():+.4f} (SE {x['d_value']['se']:.4f}); "
                       f"matched cosine with paired production min q05/q50 {np.percentile(am, 5):.3f}/{np.median(am):.3f}, mean q50 {np.median(amm):.3f}")
            log.append("    off-diagonal share median [max]: " + ", ".join(f"{r} {x['offdiag_share_median_max'][r][0]:.4f} [{x['offdiag_share_median_max'][r][1]:.4f}]" for r in rels))
            log.append("    gamma off-diag min: " + ", ".join(f"{r} {x['gamma_offdiag_min'][r]:+.3f} ({x['gamma_fits_negative'][r]} fits < -0.001)" for r in rels)
                       + f"; diag |gamma| max {x['gamma_diag_abs_max']:.3f}")
    return S, log


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--workers", type=int, default=10)
    a = ap.parse_args()
    from .stage2_readings import stage2_cells
    with Pool(a.workers) as p:
        units = p.map(unit, stage2_cells({1: (4,), 2: (4,)}))
    S, log = summarise(units)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump({"summary": S, "units": units}, open(OUT + ".json", "w"), default=float)
    open(OUT + ".log", "w").write("\n".join(log) + "\n")
    print("\n".join(log))


if __name__ == "__main__":
    main()
