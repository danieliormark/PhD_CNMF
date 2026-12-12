# RL-609 (2026-12-12): owner "Check the organisation placement tension first". Saved K-4 J2 fits (stage2_K4), no fits.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/org_placement_check_rl609.py
# Organisation placement vs stability tension (stage-3 3a M3 vs RL-498). Saved K-4 J2 fits only; counts only.
import os, sys, json
os.environ["M1_ALIGNED"] = "0"
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, "/mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1")
from fit import d1_analysis as A, measures as M, data as D
from fit.stage3_analysis import label_for, STAGES
from fit.aggregate import load_UZ, load_entity, _rds_of

ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits"
B = D.Build(D.BUILD)
ra, ca, va = B.ties("article_affiliation")     # article -> organisation, all ties (visible + hidden)
rp, cp, vp = B.ties("author_affiliation")      # author -> organisation
n_org = B.sizes["organisation"]
BANDS = [(1, 1), (2, 3), (4, 7), (8, 10 ** 9)]


def derived(P_src, r_src, c_org, v):
    """Tie-weighted mean of the source entities' memberships per organisation."""
    D_ = np.zeros((n_org, P_src.shape[1]))
    np.add.at(D_, c_org, P_src[r_src] * v[:, None])
    s = D_.sum(1)
    return D_ / np.maximum(s, 1e-300)[:, None], s > 0


ov = lambda P, Q: np.minimum(P, Q).sum(1)


def unit(key):
    approach, group, fits = key
    ents = [load_entity(f["dir"]) for f in fits]
    rels = [{r: tuple(v) for r, v in f["result"]["relations"].items()} for f in fits]
    UZ = [load_UZ(f["dir"]) for f in fits]
    wms = [M.weighted_memberships(U, Z, rel) for (U, Z), rel in zip(UZ, rels)]
    covs = [M.entity_coverage(U, Z, _rds_of(f["job"]))["organisation"] for (U, Z), f in zip(UZ, fits)]
    e = [x["organisation"] for x in ents]
    R = np.vstack([x["reproduced_share"] for x in e]); R0 = e[0]["reproduced_share_degree_only"]
    ties = e[0]["ties"]; cov = np.nan_to_num(np.vstack(covs).mean(0), nan=-1.0)
    gain = R.mean(0) - R0; sd = R.std(0, ddof=1)
    placed = gain > sd
    live = ties > 0
    # seed-to-seed overlap of organisation memberships (pairs matched jointly on all facets, as Track A)
    facets = sorted(wms[0]); stab = []
    for i in range(5):
        for j in range(i + 1, 5):
            perm = M.match(wms[i], wms[j], facets)
            stab.append(ov(wms[i]["organisation"]["P"], wms[j]["organisation"]["P"][:, perm]))
    stab = np.mean(stab, 0)
    # inheritance: org membership vs tie-weighted mean of its articles' (and authors') memberships, per seed
    rng = np.random.default_rng(group)
    inh_art, inh_art_ch, inh_auth, inh_auth_ch, conc, conc_d = [], [], [], [], [], []
    for wm in wms:
        Po = wm["organisation"]["P"]
        Da, oka = derived(wm["article"]["P"], ra, ca, va)
        inh_art.append(ov(Po, Da)); inh_art_ch.append(ov(Po, Da[rng.permutation(n_org)]))
        conc.append((Po ** 2).sum(1)); conc_d.append((Da ** 2).sum(1))
        if "author" in wm:
            Dp, okp = derived(wm["author"]["P"], rp, cp, vp)
            inh_auth.append(ov(Po, Dp)); inh_auth_ch.append(ov(Po, Dp[rng.permutation(n_org)]))
    m = lambda L: np.mean(L, 0) if L else None
    return approach, group, dict(live=live, ties=ties, R=R.mean(0), R0=R0, sd=sd, gain=gain, placed=placed, cov=cov,
                                 stab=stab, inh_art=m(inh_art), inh_art_ch=m(inh_art_ch), inh_auth=m(inh_auth),
                                 inh_auth_ch=m(inh_auth_ch), conc=m(conc), conc_d=m(conc_d))


if __name__ == "__main__":
    units, _ = A.collect(ROOT, STAGES[4], label_for(4), Ks=[4])
    keys = [(a, g, u["J2"]) for (a, k, g), u in sorted(units.items()) if "J2" in u]
    print("units", len(keys), "fits per unit", sorted({len(x[2]) for x in keys}))
    with Pool(10) as p:
        res = p.map(unit, keys)
    out = {}
    for a in (1, 2):
        rs = [r for ap, g, r in res if ap == a]
        cat = lambda k: np.concatenate([r[k] for r in rs])
        live = cat("live"); t = cat("ties")
        o = {"placed_share_all_rows": float(np.mean([r["placed"].mean() for r in rs])),
             "placed_share_live": float(np.mean([r["placed"][r["live"]].mean() for r in rs])),
             "live_per_group": float(np.mean([r["live"].sum() for r in rs]))}
        sel = live
        g, sd, R, R0 = cat("gain"), cat("sd"), cat("R"), cat("R0")
        o["fail_gain_le_0"] = float(((g <= 0) & sel).sum() / sel.sum())
        o["fail_0_lt_gain_le_sd"] = float(((g > 0) & (g <= sd) & sel).sum() / sel.sum())
        o["placed"] = float(((g > sd) & sel).sum() / sel.sum())
        bands = {}
        for lo, hi in BANDS:
            b = sel & (t >= lo) & (t <= hi)
            pl = cat("placed")[b]
            bands[f"{lo}-{hi if hi < 1e9 else '+'}"] = {
                "share_of_orgs": float(b.sum() / sel.sum()), "placed": float(pl.mean()),
                "R": float(R[b].mean()), "R0": float(R0[b].mean()), "gain": float(g[b].mean()),
                "seed_sd": float(np.median(sd[b])), "gain_le_0": float((g[b] <= 0).mean()),
                "coverage": float(np.median(cat("cov")[b])), "stability": float(cat("stab")[b].mean()),
                "stab_placed": float(cat("stab")[b & cat("placed")].mean()) if (b & cat("placed")).any() else None,
                "stab_unplaced": float(cat("stab")[b & ~cat("placed")].mean()) if (b & ~cat("placed")).any() else None,
                "inh_art": float(np.nanmean(cat("inh_art")[b])), "inh_art_chance": float(np.nanmean(cat("inh_art_ch")[b])),
                "conc_org": float(cat("conc")[b].mean()), "conc_derived_from_articles": float(cat("conc_d")[b].mean())}
            if rs[0]["inh_auth"] is not None:
                bands[f"{lo}-{hi if hi < 1e9 else '+'}"].update(inh_auth=float(np.nanmean(cat("inh_auth")[b])),
                                                               inh_auth_chance=float(np.nanmean(cat("inh_auth_ch")[b])))
        o["bands"] = bands
        o["stability_placed"] = float(cat("stab")[sel & cat("placed")].mean())
        o["stability_unplaced"] = float(cat("stab")[sel & ~cat("placed")].mean())
        o["inh_art_all"] = float(np.nanmean(cat("inh_art")[sel])); o["inh_art_chance_all"] = float(np.nanmean(cat("inh_art_ch")[sel]))
        if rs[0]["inh_auth"] is not None:
            o["inh_auth_all"] = float(np.nanmean(cat("inh_auth")[sel])); o["inh_auth_chance_all"] = float(np.nanmean(cat("inh_auth_ch")[sel]))
        # per-group yardstick for the headline numbers
        o["placed_live_per_group_sd"] = float(np.std([r["placed"][r["live"]].mean() for r in rs], ddof=1))
        o["inh_art_per_group_sd"] = float(np.std([np.nanmean(r["inh_art"][r["live"]]) for r in rs], ddof=1))
        out[a] = o
    # same organisations in both approaches: placed in 1 vs 2 cross-tab (group-wise rows align)
    xt = np.zeros((2, 2))
    for g in range(10):
        r1 = next(r for ap, gg, r in res if ap == 1 and gg == g); r2 = next(r for ap, gg, r in res if ap == 2 and gg == g)
        both = r1["live"] & r2["live"]
        for i in (0, 1):
            for j in (0, 1):
                xt[i, j] += ((r1["placed"] == bool(i)) & (r2["placed"] == bool(j)) & both).sum()
    out["crosstab_placed_1_rows_2_cols"] = (xt / xt.sum()).tolist()
    json.dump(out, open("fit/results/stage3/org_placement_check_rl609.json", "w"), indent=1)
    print(json.dumps(out, indent=1))
