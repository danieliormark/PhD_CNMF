"""Check (owner 2026-12-15: "yes, run the within-approach-1 affiliation check"; RL-650). Within each approach-1 stage-4
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/affiliation_check_rl650.py fit/results/stage4/affiliation_check_rl650.json 8
fit: persons (author facet) with >= 2 articles; their fitted weighted author memberships vs memberships derived from the
same fit's own weighted memberships of
  (A) their articles only (author×article tie values; = step 6 'own derivation'),
  (F) their organisations only (author×affiliation tie values),
  (C) both, weighted a priori as the training loss weights them: w_r × tie values (w equal under W1), row-normalised,
  (H) both, each part first normalised, then 50/50 (sensitivity).
Agreement = 1 − mean Jensen–Shannon distance (natural log) over persons, as stage3_analysis.agreement; chance = derived
rows shuffled among persons. No fits; reads saved U, Z. Only means and counts are written (no person-level data)."""
import os, sys, json
os.environ["M1_ALIGNED"] = "1"
import numpy as np, scipy.sparse as sp
from multiprocessing import get_context
from fit.aggregate import load_fit, load_UZ, _rds_of, latest_fits
from fit import measures as M
from fit.data import relation_weights
from fit.stage3_analysis import agreement, derived_membership

BASE = "/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4"
SECOND = {11, 31, 72, 79, 89}


def one(d):
    f = load_fit(d); j = f["job"]
    rds = {rd.name: rd for rd in _rds_of(j)}
    U, Z = load_UZ(d)
    wm = M.weighted_memberships(U, Z, {r: tuple(v) for r, v in f["result"]["relations"].items()})
    aa, af = rds["author_article"], rds["author_affiliation"]
    n_auth = aa.shape[0]
    persons = np.bincount(aa.tie_row, minlength=n_auth) >= 2
    X = sp.csr_matrix((aa.tie_val, (aa.tie_row, aa.tie_col)), shape=aa.shape)[persons]
    Y = sp.csr_matrix((af.tie_val, (af.tie_row, af.tie_col)), shape=af.shape)[persons]
    has_aff = np.asarray(Y.sum(1)).ravel() > 0
    Pa = wm["author"]["P"][persons]
    org = af.col_facet
    RA = np.asarray(X @ wm["article"]["P"]); RF = np.asarray(Y @ wm[org]["P"])
    w = relation_weights(list(f["result"]["relations"]))
    RC = w["author_article"] * RA + w["author_affiliation"] * RF
    nrm = lambda R: R / np.maximum(R.sum(1, keepdims=True), 1e-300)
    DA, DF, DC = nrm(RA), nrm(RF), nrm(RC)
    DH = np.where(has_aff[:, None], 0.5 * DA + 0.5 * DF, DA)
    aff_share = (w["author_affiliation"] * RF.sum(1)) / np.maximum(RC.sum(1), 1e-300)
    rng = np.random.default_rng([j["seed"], 650])
    out = {"seed": j["seed"], "persons": int(persons.sum()), "persons_with_affiliation": int(has_aff.sum()),
           "w": [w["author_article"], w["author_affiliation"]],
           "affiliation_share_of_pull": {"mean": float(aff_share[has_aff].mean()), "q50": float(np.median(aff_share[has_aff]))}}
    for sub, m in (("all", np.ones(len(Pa), bool)), ("with_affiliation", has_aff)):
        r = {}
        for k, D in (("A_articles", DA), ("F_organisations", DF), ("C_both_a_priori", DC), ("H_both_half", DH)):
            if k == "F_organisations" and sub == "all":
                continue
            r[k] = agreement(Pa[m], D[m])
            r[k + "_chance"] = agreement(Pa[m], D[m][rng.permutation(int(m.sum()))])
        out[sub] = r
    return out


def summ(rows):
    keys = sorted({(s, k) for x in rows for s in ("all", "with_affiliation") for k in x[s]})
    res = {}
    for s, k in keys:
        v = np.array([x[s][k] for x in rows])
        res.setdefault(s, {})[k] = {"mean": float(v.mean()), "sd": float(v.std(ddof=1)) if len(v) > 1 else None, "n": len(v)}
    for s in ("all", "with_affiliation"):     # paired differences against A (same fit, same persons)
        for k in ("F_organisations", "C_both_a_priori", "H_both_half"):
            if k in rows[0][s]:
                dv = np.array([x[s][k] - x[s]["A_articles"] for x in rows])
                res[s][k + "_minus_A"] = {"mean": float(dv.mean()), "sd": float(dv.std(ddof=1)) if len(dv) > 1 else None,
                                          "se": float(dv.std(ddof=1) / np.sqrt(len(dv))) if len(dv) > 1 else None,
                                          "fits_where_higher": int((dv > 0).sum()), "n": len(dv)}
    sh = np.array([x["affiliation_share_of_pull"]["mean"] for x in rows])
    res["affiliation_share_of_pull_mean_over_fits"] = float(sh.mean())
    return res


if __name__ == "__main__":
    fits = latest_fits([load_fit(os.path.join(BASE, d)) for d in sorted(os.listdir(BASE))
                        if os.path.exists(os.path.join(BASE, d, "measures.json"))])
    dirs = [f["dir"] for f in fits if f["job"]["approach"] == 1 and f["result"].get("converged")]
    with get_context("fork").Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 8) as pool:
        rows = pool.map(one, dirs)
    out = {"fits": len(rows), "persons": rows[0]["persons"], "persons_with_affiliation": rows[0]["persons_with_affiliation"],
           "relation_weights": rows[0]["w"],
           "all_seeds": summ(rows), "main_mode": summ([x for x in rows if x["seed"] not in SECOND]),
           "second_mode": summ([x for x in rows if x["seed"] in SECOND]),
           "per_seed": [{"seed": x["seed"], "all": x["all"], "with_affiliation": x["with_affiliation"],
                         "affiliation_share_of_pull": x["affiliation_share_of_pull"]} for x in rows]}
    json.dump(out, open(sys.argv[1], "w"), indent=1)
    print(json.dumps({k: out[k] for k in ("fits", "persons", "persons_with_affiliation", "relation_weights")}))
    for g in ("main_mode", "second_mode", "all_seeds"):
        print("==", g)
        for s in ("all", "with_affiliation"):
            print(" ", s, {k: (round(v["mean"], 4), None if v["sd"] is None else round(v["sd"], 4)) for k, v in out[g][s].items()
                           if "minus" not in k})
            print("   paired vs A:", {k: {kk: (round(vv, 4) if isinstance(vv, float) else vv) for kk, vv in v.items()}
                                     for k, v in out[g][s].items() if "minus" in k})
        print("  affiliation share of pull (mean over fits):", round(out[g]["affiliation_share_of_pull_mean_over_fits"], 3))
