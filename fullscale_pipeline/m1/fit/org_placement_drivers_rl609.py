# RL-609 (2026-12-12): owner "Check the organisation placement tension first". Saved K-4 J2 fits (stage2_K4), no fits.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/org_placement_drivers_rl609.py
# Approach 2 (and 1 for comparison): what separates organisations whose ties are reproduced no better than degree-only.
import os, sys, json
os.environ["M1_ALIGNED"] = "0"
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, "/mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1")
from fit import d1_analysis as A, measures as M, data as D
from fit.stage3_analysis import label_for, STAGES
from fit.aggregate import load_UZ, load_entity, _rds_of

ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits"

def unit(key):
    approach, group, fits = key
    rel = "article_affiliation" if approach == 2 else "author_affiliation"
    ents = [load_entity(f["dir"])["organisation"] for f in fits]
    R = np.vstack([e["reproduced_share"] for e in ents]); R0 = ents[0]["reproduced_share_degree_only"]
    gain = R.mean(0) - R0; sd = R.std(0, ddof=1); placed = gain > sd; nogain = gain <= 0
    rd = {r.name: r for r in _rds_of(fits[0]["job"])}[rel]
    r, c, x = rd.tie_row, rd.tie_col, rd.tie_val                  # visible training ties: row entity -> organisation
    n_org = rd.shape[1]; n_row = rd.shape[0]
    rowdeg = np.bincount(r, minlength=n_row)                      # organisations per article (or per author)
    rowtot = np.bincount(r, weights=x, minlength=n_row); coltot = np.bincount(c, weights=x, minlength=n_org)
    # per tie: fitted x̂ vs degree-only x0, mean over seeds
    xh = np.zeros(len(r))
    concentration_row = np.zeros(len(r)); same_main = np.zeros(len(r))
    for f in fits:
        U, Z = load_UZ(f["dir"])
        A_, B_ = U[rd.row_facet], U[rd.col_facet]
        xh += ((A_[r] @ Z[rel]) * B_[c]).sum(1) / len(fits)
        rels = {k: tuple(v) for k, v in f["result"]["relations"].items()}
        wm = M.weighted_memberships(U, Z, rels)
        Pr, Po = wm[rd.row_facet]["P"], wm["organisation"]["P"]
        same_main += (Pr[r].argmax(1) == Po[c].argmax(1)) / len(fits)
    x0 = rowtot[r] * coltot[c] / x.sum()
    # fitted row total in this relation vs observed (does the fit reproduce how many organisations each article has?)
    def per_org(v): return np.bincount(c, weights=v, minlength=n_org) / np.maximum(np.bincount(c, minlength=n_org), 1)
    d = dict(nogain=nogain, placed=placed, live=np.bincount(c, minlength=n_org) > 0,
             row_deg=per_org(rowdeg[r].astype(float)), ratio=per_org(np.log(xh / x0)), same_main=per_org(same_main))
    # fitted vs observed row totals of the relation (rank model's allocation over rows)
    full_hat = np.zeros(n_row)
    for f in fits[:1]:
        U, Z = load_UZ(f["dir"])
        full_hat = (U[rd.row_facet] @ Z[rel]) @ U["organisation"].sum(0)
    obs = rowtot > 0
    d["rowtot_spearman"] = float(__import__("scipy.stats").stats.spearmanr(full_hat[obs], rowtot[obs])[0])
    return approach, group, d

if __name__ == "__main__":
    units, _ = A.collect(ROOT, STAGES[4], label_for(4), Ks=[4])
    keys = [(a, g, u["J2"]) for (a, k, g), u in sorted(units.items()) if "J2" in u]
    with Pool(10) as p:
        res = p.map(unit, keys)
    out = {}
    for a in (1, 2):
        rs = [d for ap, g, d in res if ap == a]
        cat = lambda k: np.concatenate([d[k] for d in rs])
        live = cat("live"); ng = cat("nogain") & live; pl = cat("placed") & live; mid = live & ~ng & ~pl
        o = {}
        for name, m in (("no gain", ng), ("gain below seed SD", mid), ("placed", pl)):
            o[name] = {"share": float(m.sum() / live.sum()), "rows_per_org_tie_degree_median": float(np.median(cat("row_deg")[m])) if m.any() else None,
                       "rows_degree_mean": float(cat("row_deg")[m].mean()) if m.any() else None,
                       "log_xhat_over_x0_mean": float(cat("ratio")[m].mean()) if m.any() else None,
                       "same_main_community_as_tied_row": float(cat("same_main")[m].mean()) if m.any() else None}
        o["row_total_spearman_fitted_vs_observed"] = float(np.mean([d["rowtot_spearman"] for d in rs]))
        out[a] = o
    json.dump(out, open("fit/results/stage3/org_placement_drivers_rl609.json", "w"), indent=1)
    print(json.dumps(out, indent=1))
