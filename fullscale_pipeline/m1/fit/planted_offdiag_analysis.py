# Readings of the planted off-diagonal test (fit/planted_offdiag.py; design doc 2026-12-04; RL-485). Proposed readings,
# not decided. Per fit (the world is regenerated deterministically from the job's world spec):
#   (1) matched cosines: fitted communities matched to planted ones (fit/worlds.matched_cosines, weighted columns, all
#       facets); per planted community the cosine with its matched fitted community; min and mean;
#   (2) link relation: off-diagonal share of reconstructed tie weight (measures.parts over observed rows), planted share
#       (truth blocks of the world), and their ratio; the planted pairs' recovered block share (fitted blocks of the matched
#       pairs) ÷ planted block share; off-diagonal share outside the planted pairs (links found where none was planted);
#   (3) absorption: mean largest weighted membership of the link relation's row and column entities (entities with >= 1
#       visible tie), fitted and planted, and the same restricted to entities at an end of a planted between-community tie
#       (their planted main community in a planted pair and their tie's other end in the pair's other community);
#   (4) standing readings on the link relation: soft and hard closure ratio (fit/stage2_closure.relation_readings);
#   (5) final data loss (training), convergence, epochs, seconds;
#   (6) held-out existence (AP within tie-count classes) of the link relation and its degree-only reference (tie weights),
#       from measures.json.
# Summary per cell (truth — "fitted_lambda0" for the bridging arm, RL-488 — link relation, rho, density, start): mean ± SE over world seeds; paired differences against
# rho = 0 of the same world seed, density and start; truth start − production start per world.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.planted_offdiag_analysis --stage planted_offdiag --out fit/results/planted_offdiag/readings.json --workers 10
# (--reuse: keep the rows already in --out and compute only fits added since; RL-513)
import os
os.environ["M1_ALIGNED"] = "0"                    # fitted planted-world fits are read as fitted (no alignment files)
import argparse, glob, json, math
from multiprocessing import Pool
import numpy as np

ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits"


def one(d):
    from . import measures as M
    from .planted_offdiag import make_world, PAIRS
    from .worlds import matched_cosines
    from .stage2_closure import relation_readings
    spec = json.load(open(d + "/spec.json"))["job"]; res = json.load(open(d + "/result.json"))
    meas = json.load(open(d + "/measures.json"))
    z = np.load(d + "/UZ.npz")
    U = {k[3:]: z[k].astype(np.float64) for k in z.files if k.startswith("U__")}
    Z = {k[3:]: z[k].astype(np.float64) for k in z.files if k.startswith("Z__")}
    w = spec["world"]
    rds, Ut, Zt, info = make_world(w)                      # regenerated (deterministic); truth blocks from here
    rd_by = {rd.name: rd for rd in rds}
    rel = {r: tuple(v) for r, v in res["relations"].items()}
    cos, perm = matched_cosines(U, Ut, Z, Zt, rel)
    out = {"world": w, "dir": d, "converged": res["converged"], "epochs": res["epochs"],
           "seconds": res.get("seconds_total"), "final_data_loss": res["data_loss_history"][-1],
           "min_cosine": float(cos.min()), "mean_cosine": float(cos.mean()), "cosines": cos.tolist(), "perm": perm}
    WM = M.weighted_memberships(U, Z, rel); WT = M.weighted_memberships(Ut, Zt, rel)
    out["relations"] = {}
    for name, rd in rd_by.items():
        P, T = M.parts(U, Z, rd, floor_zero=None); K = P.shape[0]; off = ~np.eye(K, dtype=bool)
        Bt = np.array(info["relations"][name]["truth_blocks"])
        x = {"offdiag_share_fit": float(P[off].sum() / T), "offdiag_share_planted": float(Bt[off].sum())}
        cells = [(p, q) for k, l in PAIRS for p, q in ((k, l), (l, k))]
        fit_pairs = sum(P[perm[p], perm[q]] for p, q in cells) / T
        x["pair_share_fit"] = float(fit_pairs); x["pair_share_planted"] = float(sum(Bt[p, q] for p, q in cells))
        x["offdiag_outside_pairs_fit"] = float(P[off].sum() / T - fit_pairs)
        cr = relation_readings(U, Z, rd, WM[rd.row_facet]["P"], WM[rd.col_facet]["P"])
        x["closure_soft"] = cr["soft"]["ratio"]; x["closure_hard"] = cr["hard"]["ratio"]
        h = (meas.get("heldout_two_part") or {}).get(name)
        if h:
            x["heldout_ap"] = h.get("ap_within_class"); x["heldout_ref_weights"] = h.get("baseline_weights_ap_within_class")
        # absorption
        for side, fac, idx in (("row", rd.row_facet, rd.tie_row), ("col", rd.col_facet, rd.tie_col)):
            act = np.zeros(rd.shape[0 if side == "row" else 1], bool); act[idx] = True
            pf = WM[fac]["P"]; pt = WT[fac]["P"]
            x[f"{side}_largest_fit"] = float(pf[act].max(1).mean()); x[f"{side}_largest_planted"] = float(pt[act].max(1).mean())
        # ends of planted between-community ties: planted main communities k and l of a planted pair at the two ends
        ma, mb = WT[rd.row_facet]["P"].argmax(1), WT[rd.col_facet]["P"].argmax(1)
        cross = np.zeros(len(rd.tie_row), bool)
        for k, l in PAIRS:
            cross |= ((ma[rd.tie_row] == k) & (mb[rd.tie_col] == l)) | ((ma[rd.tie_row] == l) & (mb[rd.tie_col] == k))
        x["planted_pair_tie_share"] = float(rd.tie_val[cross].sum() / rd.tie_val.sum())
        if cross.any():
            ra, cb = np.unique(rd.tie_row[cross]), np.unique(rd.tie_col[cross])
            x["pair_ends_row_largest_fit"] = float(WM[rd.row_facet]["P"][ra].max(1).mean())
            x["pair_ends_row_largest_planted"] = float(WT[rd.row_facet]["P"][ra].max(1).mean())
            x["pair_ends_col_largest_fit"] = float(WM[rd.col_facet]["P"][cb].max(1).mean())
            x["pair_ends_col_largest_planted"] = float(WT[rd.col_facet]["P"][cb].max(1).mean())
        out["relations"][name] = x
    return out


def _ms(v):
    v = np.array([x for x in v if x is not None], float)
    if not len(v):
        return None
    return {"mean": float(v.mean()), "se": float(v.std(ddof=1) / math.sqrt(len(v))) if len(v) > 1 else None, "n": len(v)}


def summarise(rows):
    key = lambda w: (w["truth"] + ("_lambda0" if w.get("lambda_child") == 0 else ""),   # bridging arm (RL-488) apart
                     w["link_relation"], w["rho"], w["density"], w["start"])
    by = {}
    for r in rows:
        by.setdefault(key(r["world"]), {})[r["world"]["world_seed"]] = r
    S = {}
    for k, ws in sorted(by.items(), key=lambda t: str(t[0])):
        tr, lr, rho, dens, st = k
        cell = {"fits": len(ws), "min_cosine": _ms([r["min_cosine"] for r in ws.values()]),
                "final_data_loss": _ms([r["final_data_loss"] for r in ws.values()]),
                "converged": sum(r["converged"] for r in ws.values()), "relations": {}}
        base = by.get((tr, "none", 0.0, dens, st), {})
        for name in next(iter(ws.values()))["relations"]:
            keys = next(iter(ws.values()))["relations"][name].keys()
            c = {q: _ms([r["relations"][name].get(q) for r in ws.values()]) for q in keys}
            if rho > 0 and base:                           # paired against rho = 0 (same world seed, density, start)
                for q in ("offdiag_share_fit", "row_largest_fit", "col_largest_fit", "closure_soft", "heldout_ap"):
                    c[q + "_minus_rho0"] = _ms([r["relations"][name].get(q) - base[s]["relations"][name].get(q)
                                                for s, r in ws.items() if s in base and r["relations"][name].get(q) is not None
                                                and base[s]["relations"][name].get(q) is not None])
            cell["relations"][name] = c
        if st == "production":
            other = by.get((tr, lr, rho, dens, "truth"), {})
            cell["loss_truth_minus_production"] = _ms([other[s]["final_data_loss"] - r["final_data_loss"] for s, r in ws.items() if s in other])
        S["|".join(map(str, k))] = cell
    return S


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--stage", default="planted_offdiag"); ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--reuse", action="store_true", help="keep per-fit rows already in --out; compute only new fit dirs (RL-513)")
    a = ap.parse_args()
    dirs = sorted(d for d in glob.glob(f"{ROOT}/{a.stage}/*") if os.path.exists(d + "/measures.json"))
    old = {}
    if a.reuse and os.path.exists(a.out):
        old = {r["dir"]: r for r in json.load(open(a.out))["per_fit"]}
    new = [d for d in dirs if d not in old]
    print(len(dirs), "fits,", len(new), "to compute", flush=True)
    with Pool(a.workers) as p:
        got = dict(zip(new, p.map(one, new)))
    rows = [old.get(d) or got[d] for d in dirs]
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    json.dump({"summary": summarise(rows), "per_fit": rows}, open(a.out, "w"), indent=1, default=float)
    print("written", a.out)


if __name__ == "__main__":
    main()
