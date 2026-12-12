# RL-610 (2026-12-12): owner "yes, run the article check" — does the article placed-share gap (approach 1 0.734 vs
# approach 2 0.637, stage-3 3a M3) have the same cause as the organisation gap (RL-609: the fit does not reproduce row
# totals that the degree-only reference knows)? Saved K-4 J2 fits (stage2_K4), 10 groups x 5 seeds per approach; no fits.
# Per article and relation touching it: Σ_ties x, Σ_ties min(x̂, x), degree-only Σ min(x̂₀, x) (measures._row_side, the
# same quantities as entity_measures); placed overall (the decided rule, reproduced from these sums) and per relation;
# each relation's contribution to the overall gain; fitted vs observed row totals per relation; seed-to-seed overlap of
# article memberships for placed vs unplaced articles.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/article_placement_check_rl610.py
import os, sys, json
os.environ["M1_ALIGNED"] = "0"
import numpy as np
from multiprocessing import Pool
from scipy.stats import spearmanr
from fit import d1_analysis as A, measures as M
from fit.stage3_analysis import label_for, STAGES
from fit.aggregate import load_UZ, load_entity, _rds_of

ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits"
OUT = "fit/results/stage3/article_placement_check_rl610.json"
ov = lambda P, Q: np.minimum(P, Q).sum(1)


def unit(key):
    approach, group, fits = key
    rds = [rd for rd in _rds_of(fits[0]["job"]) if "article" in (rd.row_facet, rd.col_facet)]
    names = [rd.name for rd in rds]
    n = next(rd.shape[0] if rd.row_facet == "article" else rd.shape[1] for rd in rds)
    smin = {r: [] for r in names}; sx = {}; s0 = {}; fitted_tot = {r: [] for r in names}; wms = []
    for f in fits:
        U, Z = load_UZ(f["dir"])
        wms.append(M.weighted_memberships(U, Z, {k: tuple(v) for k, v in f["result"]["relations"].items()}))
        for rd in rds:
            tr = rd.row_facet != "article"
            s = M._row_side(U[rd.row_facet], Z[rd.name], U[rd.col_facet], rd, tr)
            smin[rd.name].append(s["sum_min"]); sx[rd.name] = s["sum_x"]; s0[rd.name] = s["sum_min0"]
            fitted_tot[rd.name].append(s["sum_hat"])
    SX = sum(sx.values()); live = SX > 0
    Rseed = np.vstack([sum(smin[r][i] for r in names) for i in range(len(fits))]) / np.maximum(SX, 1e-300)
    R0 = sum(s0.values()) / np.maximum(SX, 1e-300)
    gain = Rseed.mean(0) - R0; sd = Rseed.std(0, ddof=1); placed = gain > sd
    SH = ("child_article", "article_journal")                         # relations both approaches share
    SXs = sum(sx[r] for r in SH)
    Rs = np.vstack([sum(smin[r][i] for r in SH) for i in range(len(fits))]) / np.maximum(SXs, 1e-300)
    gs = Rs.mean(0) - sum(s0[r] for r in SH) / np.maximum(SXs, 1e-300)
    placed_shared = gs > Rs.std(0, ddof=1)
    ent = np.vstack([load_entity(f["dir"])["article"]["reproduced_share"] for f in fits])
    check = float(np.nanmax(np.abs(ent - Rseed)[:, live]))           # must be ~0: same quantity as entity.npz
    contrib = {r: (np.mean(smin[r], 0) - s0[r]) / np.maximum(SX, 1e-300) for r in names}   # sums to gain
    xshare = {r: sx[r] / np.maximum(SX, 1e-300) for r in names}
    per_rel = {}
    for r in names:
        Rr = np.vstack(smin[r]) / np.maximum(sx[r], 1e-300); g = Rr.mean(0) - s0[r] / np.maximum(sx[r], 1e-300)
        has = sx[r] > 0
        per_rel[r] = dict(has=has, placed_r=g > Rr.std(0, ddof=1), gain_r=g,
                          rho=float('nan') if np.ptp(sx[r][has]) == 0 else float(spearmanr(np.mean(fitted_tot[r], 0)[has], sx[r][has])[0]),
                          ties=np.bincount(next(rd for rd in rds if rd.name == r).tie_row if next(rd for rd in rds if rd.name == r).row_facet == "article"
                                           else next(rd for rd in rds if rd.name == r).tie_col, minlength=n))
    stab = []
    facets = sorted(wms[0])
    for i in range(len(fits)):
        for j in range(i + 1, len(fits)):
            perm = M.match(wms[i], wms[j], facets)
            stab.append(ov(wms[i]["article"]["P"], wms[j]["article"]["P"][:, perm]))
    return approach, group, dict(live=live, placed=placed, placed_shared=placed_shared, gain=gain, sd=sd, check=check, contrib=contrib, xshare=xshare,
                                 per_rel=per_rel, stab=np.mean(stab, 0))


if __name__ == "__main__":
    units, _ = A.collect(ROOT, STAGES[4], label_for(4), Ks=[4])
    keys = [(a, g, u["J2"]) for (a, k, g), u in sorted(units.items()) if "J2" in u]
    with Pool(10) as p:
        res = p.map(unit, keys)
    out = {}
    for a in (1, 2):
        rs = [d for ap, g, d in res if ap == a]
        cat = lambda k: np.concatenate([d[k] for d in rs])
        live = cat("live"); pl = cat("placed") & live; g = cat("gain"); sd = cat("sd")
        ng = live & (g <= 0); mid = live & (g > 0) & ~pl
        names = list(rs[0]["contrib"])
        o = {"max_abs_diff_vs_entity_npz": max(d["check"] for d in rs),
             "placed_share": float(np.mean([d["placed"][d["live"]].mean() for d in rs])),
             "placed_share_group_sd": float(np.std([d["placed"][d["live"]].mean() for d in rs], ddof=1)),
             "placed_share_shared_relations_only": float(np.mean([d["placed_shared"][d["live"]].mean() for d in rs])),
             "placed_share_shared_relations_only_group_sd": float(np.std([d["placed_shared"][d["live"]].mean() for d in rs], ddof=1)),
             "no_gain": float(ng.sum() / live.sum()), "gain_below_sd": float(mid.sum() / live.sum()),
             "stability_overlap": {"placed": float(cat("stab")[pl].mean()), "not_placed": float(cat("stab")[live & ~pl].mean()),
                                   "chance_note": "overlap of matched seed pairs, same entity"},
             "relations": {}}
        for r in names:
            c = np.concatenate([d["contrib"][r] for d in rs]); xs = np.concatenate([d["xshare"][r] for d in rs])
            has = np.concatenate([d["per_rel"][r]["has"] for d in rs]); plr = np.concatenate([d["per_rel"][r]["placed_r"] for d in rs])
            ties = np.concatenate([d["per_rel"][r]["ties"] for d in rs])
            e = {"articles_with_ties": float(has.mean()),
                 "share_of_article_tie_weight_mean": float(xs[live].mean()),
                 "placed_within_relation": float(plr[has].mean()),
                 "contribution_to_gain_mean": {"placed": float(c[pl].mean()), "no_gain": float(c[ng].mean()) if ng.any() else None,
                                               "gain_below_sd": float(c[mid].mean()) if mid.any() else None},
                 "fitted_vs_observed_row_total_spearman": float(np.mean([d["per_rel"][r]["rho"] for d in rs])),
                 "ties_median": {"placed": float(np.median(ties[pl])), "not_placed": float(np.median(ties[live & ~pl]))}}
            o["relations"][r] = e
        # which relation carries the largest negative contribution among unplaced articles
        C = np.vstack([np.concatenate([d["contrib"][r] for d in rs]) for r in names])
        worst = np.array(names)[C.argmin(0)]
        o["worst_relation_among_not_placed"] = {r: float((worst[live & ~pl] == r).mean()) for r in names}
        out[a] = o
    # same articles in both approaches
    xt = np.zeros((2, 2))
    for gi in range(10):
        r1 = next(d for ap, gg, d in res if ap == 1 and gg == gi); r2 = next(d for ap, gg, d in res if ap == 2 and gg == gi)
        both = r1["live"] & r2["live"]
        for i in (0, 1):
            for j in (0, 1):
                xt[i, j] += ((r1["placed"] == bool(i)) & (r2["placed"] == bool(j)) & both).sum()
    out["crosstab_placed_1_rows_2_cols"] = (xt / xt.sum()).tolist()
    json.dump(out, open(OUT, "w"), indent=1)
    print(json.dumps(out, indent=1))
