# Readings of the planted-bridges test (proposal 3; ticket 107; RL-516 plan, RL-517 R5 correction; owner 2026-12-08:
# "please report on the approach-2 planted bridges results"). Saved fits only; descriptive readings, no decision rule.
#
# Terms. Weighted membership share p_ik (GLOSSARY term 14; measures.weighted_memberships). Each facet's fitted dimensions
# are matched to the true ones by Hungarian assignment on the cosine of weighted membership columns (fitted vs true, per
# facet, as fit/community_link_readings.unit_planted); the joint match over all facets (worlds.matched_cosines) is kept as
# a check and for the "community lost" class (smallest matched cosine < 0.5). Partner dimension of true main dimension k:
# PARTNER[k] (pairs {0,1}, {2,3}; the planted bridges and planted community links use the same pairs). Unmixed entity:
# true main share >= 0.9. Tie count: the entity's tie count in the trial data (all relations, visible + hidden; the
# eligibility rule of plant_bridges); bands 2, 3-5, 6-20, 21+.
#
# R1 sensitivity (arm A, bridges alone): per world, the bridges' fitted share on their partner dimension (fitted partner
#    share) vs (i) the same entities in the no-bridge world of the same seed (stage planted_offdiag, fitted truth, no link,
#    production start, density x 1; paired difference) and (ii) the unmixed entities of the same facet and world that were
#    not chosen (AUC = P(bridge > unmixed) + 0.5 P(tie)); also by tie-count band. Summary over the 10 worlds: median and
#    range of the per-world values.
# R2 false mixing (stage planted_offdiag, fitted truth, production start, density x 1, production lambda_child, worlds
#    1-20): unmixed entities of the carrier relation's facets, fitted partner share in the link world vs the no-link world
#    of the same seed (paired); share of unmixed entities with fitted partner share >= 0.10 / >= 0.25.
#    Overlap: AUC of the bridges (bridge world, same seed and facet) against the unmixed entities of the link world, beside
#    the AUC against the unmixed entities of the no-link world.
# R4 both present (arm B: article bridges + article x article community link rho 0.3): AUC as R1 vs arm A of the same
#    seed and share; the link's outcome (kept in core: pair recovery >= 0.5; community lost: smallest joint matched cosine
#    < 0.5; else absorbed) vs the article x article rho 0.3 worlds 1-10 without bridges (stored planted readings).
# Measure (owner 2026-12-08: "why did you again used auc instead of ap given we have sparse matrices?"; RL-521): the
#    primary separation measure is AP within tie-count bands (as the decided held-out existence measure, GLOSSARY E11):
#    bridges = positives, unmixed entities = negatives, score = fitted partner share rounded to 3 decimals (shares below
#    0.0005 count as no mixing; their order is numerical noise), AP per band, bands averaged weighted by bridges, bands
#    without unmixed entities left out (share of bridges kept reported); chance level = the same weighted average of the
#    bands' bridge prevalence. AP on unrounded shares ("_raw") and AUC (unrounded) are reported beside it.
# R5 homogeneity reading (GLOSSARY term 12; fit/community_link_readings.single_relation) for organisations and journals in
#    the arm-A bridge worlds, beside the stored readings of the no-link and link worlds (n_min 2, tie-weighted over k).
# Truth scale (RL-523): the true memberships use the planted truth on the expected data's scale; truth_Z.npz of fits made
#    before RL-523 is converted on loading (planted_offdiag.saved_truth_on_data_scale).
# Author-facet approach (approach 1; RL-518 arm, stage planted_bridges_a1; owner 2026-12-09: "yes, adapt the script and
#    report the results"; RL-535): --approach 1. The arm holds its own no-link worlds (1-10), author and organisation
#    bridges (m 0.25 / 0.5, worlds 1-10) and author x article community link worlds (rho 0.3, worlds 1-10). Bridge
#    detection and false mixing as above, against the arm's own no-link worlds; no worlds with bridges and a link (no R4);
#    homogeneity measurement (organisations: author x affiliation only; journals: article x journal only) in every world;
#    seesaw measurement (fit/community_link_readings.unit_planted, the same code as approach 2) in every world, each cell
#    (ordered relation pair x dimension pair) compared with the same cell in the 10 no-link worlds (line = their maximum).
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.planted_bridges_readings --out fit/results/planted_bridges/readings.json --workers 8
#        approach 1: ... --approach 1 --out fit/results/planted_bridges_a1/readings.json
import os
os.environ["M1_ALIGNED"] = "0"                    # planted fits are read as fitted (no alignment files)
import argparse, glob, json
from multiprocessing import Pool
import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.stats import rankdata

ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits"
PARTNER = np.array([1, 0, 3, 2])
BANDS = (("2", 2, 2), ("3-5", 3, 5), ("6-20", 6, 20), ("21+", 21, 10 ** 9))
FACETS = ("parent", "child", "article", "author", "organisation", "journal")
APPROACH = [2]                                     # set in main
DEG = {}                                           # trial tie counts per facet (set in main, inherited by workers)
ENT_OUT = ROOT + "/readings/planted_bridges_entities.npz"


def trial_degrees(approach=2):
    from . import data as D
    deg = {}
    for td in D.fit_data(D.Build(), approach, group=0):
        for fac, idx, n in ((td.row_facet, np.concatenate([td.tie_row, td.hid_tie_row]), td.shape[0]),
                            (td.col_facet, np.concatenate([td.tie_col, td.hid_tie_col]), td.shape[1])):
            deg[fac] = deg.get(fac, 0) + np.bincount(idx, minlength=n)
    return deg


def auc(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    if len(a) == 0 or len(b) == 0:
        return None
    r = rankdata(np.concatenate([a, b]))
    return float((r[:len(a)].sum() - len(a) * (len(a) + 1) / 2) / (len(a) * len(b)))


SCORE_DEC = 3


def ap(pos, neg):
    """AP of positives ranked against negatives (GLOSSARY E11 formula: at each positive t, positives scored >= t over all
    scored >= t; mean over positives). Ties are counted at or above."""
    pos, neg = np.asarray(pos, float), np.asarray(neg, float)
    if len(pos) == 0 or len(neg) == 0:
        return None
    allv = np.sort(np.concatenate([pos, neg])); ps = np.sort(pos)
    npos = len(ps) - np.searchsorted(ps, pos, "left"); nall = len(allv) - np.searchsorted(allv, pos, "left")
    return float(np.mean(npos / nall))


def ap_banded(pos, pdeg, neg, ndeg, rnd=True):
    """AP within tie-count bands, weighted by positives; returns (AP, chance, share of positives in bands used)."""
    pos, neg = np.asarray(pos, float), np.asarray(neg, float)
    if rnd:
        pos, neg = np.round(pos, SCORE_DEC), np.round(neg, SCORE_DEC)
    pdeg, ndeg = np.asarray(pdeg), np.asarray(ndeg)
    vals, chs, wts = [], [], []
    for _, lo, hi in BANDS:
        mp = (pdeg >= lo) & (pdeg <= hi); mn = (ndeg >= lo) & (ndeg <= hi)
        if mp.sum() == 0 or mn.sum() == 0:
            continue
        vals.append(ap(pos[mp], neg[mn])); chs.append(mp.sum() / (mp.sum() + mn.sum())); wts.append(mp.sum())
    if not wts:
        return None, None, 0.0
    w = np.array(wts, float)
    return float(np.average(vals, weights=w)), float(np.average(chs, weights=w)), float(w.sum() / max(len(pos), 1))


def load(d):
    from . import measures as M
    from .planted_offdiag import fitted_truth, saved_truth_on_data_scale, journal_obs_rows
    spec = json.load(open(d + "/spec.json"))["job"]; res = json.load(open(d + "/result.json"))
    z = np.load(d + "/UZ.npz")
    U = {k[3:]: z[k].astype(np.float64) for k in z.files if k.startswith("U__")}
    Z = {k[3:]: z[k].astype(np.float64) for k in z.files if k.startswith("Z__")}
    rel = {r: tuple(v) for r, v in res["relations"].items()}
    w = spec["world"]
    if os.path.exists(d + "/truth_U.npz"):
        t = np.load(d + "/truth_U.npz"); Ut = {f: t[f].astype(np.float64) for f in t.files}
    else:
        Ut0, _, _ = fitted_truth(int(w["world_seed"]), 4, int(w.get("approach", 2)))
        os.environ["M1_ALIGNED"] = "0"
        Ut = {f: np.maximum(u, 1e-7) for f, u in Ut0.items()}
    t = np.load(d + "/truth_Z.npz"); Zt = {r: t[r].astype(np.float64) for r in t.files}
    Zt = saved_truth_on_data_scale(Zt, Ut, rel, json.load(open(d + "/world.json")), journal_obs_rows(int(w.get("approach", 2))))
    WM = M.weighted_memberships(U, Z, rel); WT = M.weighted_memberships(Ut, Zt, rel)
    maps, fcos = {}, {}
    for f in WM:
        A = WM[f]["Y"] / np.maximum(np.linalg.norm(WM[f]["Y"], axis=0, keepdims=True), 1e-300)
        B = WT[f]["Y"] / np.maximum(np.linalg.norm(WT[f]["Y"], axis=0, keepdims=True), 1e-300)
        C = B.T @ A                                        # true x fitted
        r, c = linear_sum_assignment(-C)
        m = np.empty(len(r), int); m[r] = c; maps[f] = m; fcos[f] = C[r, c]
    e = np.load(d + "/entity.npz")
    ties = {f: e[f + "__ties"] for f in WM if f + "__ties" in e.files}
    return dict(spec=spec, res=res, U=U, Z=Z, Ut=Ut, Zt=Zt, rel=rel, WM=WM, WT=WT, maps=maps, fcos=fcos, ties=ties, w=w)


def facet_arrays(L, f):
    """Per entity of facet f, in true numbering: true main dimension, true main share, fitted share on the true partner
    dimension, fitted share on the true main dimension."""
    Pt, Pf = L["WT"][f]["P"], L["WM"][f]["P"][:, L["maps"][f]]           # fitted columns reordered to true numbering
    main = Pt.argmax(1)
    idx = np.arange(len(main))
    return main, Pt[idx, main], Pf[idx, PARTNER[main]], Pf[idx, main]


def one(task):
    kind, d = task
    from .worlds import matched_cosines
    L = load(d)
    w = L["w"]
    cos, perm = matched_cosines(L["U"], L["Ut"], L["Z"], L["Zt"], L["rel"])
    out = {"kind": kind, "dir": d, "world": w, "converged": L["res"]["converged"], "epochs": L["res"]["epochs"],
           "min_cosine_joint": float(cos.min()), "facet_min_cosine": {f: float(c.min()) for f, c in L["fcos"].items()},
           "facet_map_equals_joint": {f: bool(all(L["maps"][f][k] == perm[k] for k in range(4))) for f in L["maps"]}}
    facets = [f for f in FACETS if f in L["WM"]]
    if APPROACH[0] == 1:
        from .community_link_readings import unit_planted
        o = unit_planted(d.rstrip("/"))
        out["seesaw_beta"] = {r: v["beta"] for r, v in o["seesaw"].items()}
        out["shared_pairs"] = [list(p) for p in o["shared_pairs"]]
        out["single"] = {r: {"facet": v["facet"], **v["by_n_min"][2]} for r, v in o["single"].items()}
    if kind == "bridge":
        b = w["bridges"]; f = b["facet"]
        main, tshare, fpart, fmain = facet_arrays(L, f)
        info = json.load(open(d + "/world.json"))["bridges"]
        pick = np.array(info["entities"]); pm = np.array(info["main"]); pp = np.array(info["partner"])
        Pf = L["WM"][f]["P"][:, L["maps"][f]]
        ctrl = np.setdiff1d(np.nonzero((tshare >= 0.9) & (DEG[f] >= 2))[0], pick)
        out["bridge"] = {"facet": f, "share": b["share"], "entities": pick, "fpart": Pf[pick, pp], "fmain": Pf[pick, pm],
                         "deg": DEG[f][pick], "wties": L["ties"][f][pick],
                         "ctrl": ctrl, "ctrl_fpart": fpart[ctrl], "ctrl_deg": DEG[f][ctrl]}
        if w["link_relation"] != "none" or f in ("organisation", "journal"):
            from .planted_offdiag import make_world
            from .community_link_readings import single_relation_relations, single_relation
            from . import measures as M
            rds, _, _, info_w = make_world(w)
            os.environ["M1_ALIGNED"] = "0"
            if w["link_relation"] != "none":
                rd = {r.name: r for r in rds}[w["link_relation"]]
                P_, T_ = M.parts(L["U"], L["Z"], rd, floor_zero=None)
                Bt = np.array(info_w["relations"][rd.name]["truth_blocks"])
                cells = [(p, q) for k, l in ((0, 1), (2, 3)) for p, q in ((k, l), (l, k))]
                fit_pairs = sum(P_[perm[p], perm[q]] for p, q in cells) / T_
                out["link"] = {"pair_share_fit": float(fit_pairs), "pair_share_planted": float(sum(Bt[p, q] for p, q in cells))}
            if f in ("organisation", "journal"):
                P = {g: L["WM"][g]["P"] for g in L["WM"]}
                for rd, side in single_relation_relations(rds):
                    fac = rd.row_facet if side == "row" else rd.col_facet
                    if fac == f:
                        sr = single_relation(rd, P, side, 4)
                        out["homogeneity"] = {"relation": rd.name, "facet": f, **sr["by_n_min"][2]}
    else:
        if kind == "link" and APPROACH[0] == 1:          # is the planted link kept in the core? (as R4's classes)
            from .planted_offdiag import make_world
            from . import measures as M
            rds, _, _, info_w = make_world(w)
            os.environ["M1_ALIGNED"] = "0"
            rd = {r.name: r for r in rds}[w["link_relation"]]
            P_, T_ = M.parts(L["U"], L["Z"], rd, floor_zero=None)
            Bt = np.array(info_w["relations"][rd.name]["truth_blocks"])
            cells = [(p, q) for k, l in ((0, 1), (2, 3)) for p, q in ((k, l), (l, k))]
            out["link"] = {"pair_share_fit": float(sum(P_[perm[p], perm[q]] for p, q in cells) / T_),
                           "pair_share_planted": float(sum(Bt[p, q] for p, q in cells))}
        out["facets"] = {}
        for f in facets:
            if kind == "link" and f not in L["rel"][w["link_relation"]]:
                continue
            main, tshare, fpart, fmain = facet_arrays(L, f)
            sel = np.nonzero((tshare >= 0.9) & (DEG[f] >= 2))[0]
            out["facets"][f] = {"ent": sel, "fpart": fpart[sel].astype(np.float32), "deg": DEG[f][sel]}
    return out


# ------------------------------------------------------------------------------------------------ summaries
def _sum(vals):
    v = np.array([x for x in vals if x is not None], float)
    if len(v) == 0:
        return None
    return {"median": float(np.median(v)), "min": float(v.min()), "max": float(v.max()), "n": int(len(v))}


def paired(ent_a, val_a, ent_b, val_b):
    """Values of the same entities in two worlds (entities in both lists)."""
    _, ia, ib = np.intersect1d(np.asarray(ent_a), np.asarray(ent_b), assume_unique=True, return_indices=True)
    return np.asarray(val_a, float)[ia], np.asarray(val_b, float)[ib]


def summarise(rows, ref_link_readings, ref_clr):
    nolink = {r["world"]["world_seed"]: r for r in rows if r["kind"] == "nolink"}
    links = [r for r in rows if r["kind"] == "link"]
    bridges = [r for r in rows if r["kind"] == "bridge"]
    S = {"fits": {k: sum(r["kind"] == k for r in rows) for k in ("bridge", "nolink", "link")},
         "converged": {k: sum(r["kind"] == k and r["converged"] for r in rows) for k in ("bridge", "nolink", "link")},
         "facet_map_differs_from_joint": sum(not all(r["facet_map_equals_joint"].values()) for r in rows),
         "facet_map_differs_list": [{"kind": r["kind"], "world": {k: r["world"].get(k) for k in ("world_seed", "link_relation", "rho")},
                                     "bridge": r["world"].get("bridges"), "facets": [f for f, v in r["facet_map_equals_joint"].items() if not v],
                                     "facet_min_cosine": r["facet_min_cosine"], "min_cosine_joint": r["min_cosine_joint"]}
                                    for r in rows if not all(r["facet_map_equals_joint"].values())]}
    # R1 ------------------------------------------------------------------------------------------------------------
    R1 = {}
    for r in bridges:
        if r["world"]["link_relation"] != "none":
            continue
        b = r["bridge"]; key = f'{b["facet"]}|{b["share"]}'; ws = r["world"]["world_seed"]
        nl = nolink[ws]["facets"].get(b["facet"])
        x, y = paired(b["entities"], b["fpart"], nl["ent"], nl["fpart"])
        xc, yc = paired(b["ctrl"], b["ctrl_fpart"], nl["ent"], nl["fpart"])
        row = {"ws": ws, "n_bridges": len(b["entities"]), "n_ctrl": len(b["ctrl"]),
               "bridge_fpart_median": float(np.median(b["fpart"])), "ctrl_fpart_median": float(np.median(b["ctrl_fpart"])),
               "bridge_fpart_q10": float(np.quantile(b["fpart"], 0.1)), "bridge_fpart_q90": float(np.quantile(b["fpart"], 0.9)),
               "ctrl_fpart_q90": float(np.quantile(b["ctrl_fpart"], 0.9)),
               "paired_diff_median": float(np.median(x - y)) if len(x) else None,
               "paired_nolink_median": float(np.median(y)) if len(y) else None,
               "ctrl_paired_diff_median": float(np.median(xc - yc)) if len(xc) else None,
               "auc": auc(b["fpart"], b["ctrl_fpart"]), "min_cosine_joint": r["min_cosine_joint"],
               **dict(zip(("ap", "chance", "ap_bands_share"), ap_banded(b["fpart"], b["deg"], b["ctrl_fpart"], b["ctrl_deg"]))),
               "ap_raw": ap_banded(b["fpart"], b["deg"], b["ctrl_fpart"], b["ctrl_deg"], rnd=False)[0],
               "fmain_median": float(np.median(b["fmain"])),
               "band": {}}
        for nm, lo, hi in BANDS:
            mb = (b["deg"] >= lo) & (b["deg"] <= hi); mc = (b["ctrl_deg"] >= lo) & (b["ctrl_deg"] <= hi)
            row["band"][nm] = {"n_bridges": int(mb.sum()), "auc": auc(b["fpart"][mb], b["ctrl_fpart"][mc]) if mb.sum() >= 5 else None,
                               "ap": ap(np.round(b["fpart"][mb], SCORE_DEC), np.round(b["ctrl_fpart"][mc], SCORE_DEC)) if mb.sum() >= 5 else None,
                               "chance": float(mb.sum() / (mb.sum() + mc.sum())) if mb.sum() >= 5 and mc.sum() else None,
                               "bridge_fpart_median": float(np.median(b["fpart"][mb])) if mb.any() else None}
        R1.setdefault(key, []).append(row)
    S["R1"] = {}
    for key, rs in sorted(R1.items()):
        c = {k: _sum([q[k] for q in rs]) for k in ("n_bridges", "n_ctrl", "bridge_fpart_median", "bridge_fpart_q10",
                                                   "bridge_fpart_q90", "ctrl_fpart_median", "ctrl_fpart_q90",
                                                   "paired_diff_median", "paired_nolink_median", "ctrl_paired_diff_median",
                                                   "auc", "ap", "chance", "ap_bands_share", "ap_raw",
                                                   "min_cosine_joint", "fmain_median")}
        c["band"] = {nm: {"n_bridges": _sum([q["band"][nm]["n_bridges"] for q in rs]),
                          "auc": _sum([q["band"][nm]["auc"] for q in rs]),
                          "ap": _sum([q["band"][nm]["ap"] for q in rs]), "chance": _sum([q["band"][nm]["chance"] for q in rs]),
                          "bridge_fpart_median": _sum([q["band"][nm]["bridge_fpart_median"] for q in rs])} for nm, _, _ in BANDS}
        c["communities_lost"] = sum(q["min_cosine_joint"] < 0.5 for q in rs)
        c["per_world"] = rs
        S["R1"][key] = c
    # R2 ------------------------------------------------------------------------------------------------------------
    R2 = {}
    bridge_by = {(r["bridge"]["facet"], r["bridge"]["share"], r["world"]["world_seed"]): r["bridge"]
                 for r in bridges if r["world"]["link_relation"] == "none"}
    for r in links:
        w = r["world"]; ws = w["world_seed"]
        if ws not in nolink:
            continue
        for f, a in r["facets"].items():
            nl = nolink[ws]["facets"][f]
            x, y = paired(a["ent"], a["fpart"], nl["ent"], nl["fpart"])
            row = {"ws": ws, "n": int(len(x)), "paired_shift_median": float(np.median(x - y)),
                   "paired_shift_q90": float(np.quantile(x - y, 0.9)),
                   "share_ge_010": float((x >= 0.10).mean()), "share_ge_010_nolink": float((y >= 0.10).mean()),
                   "share_ge_025": float((x >= 0.25).mean()), "share_ge_025_nolink": float((y >= 0.25).mean()),
                   "fpart_q90": float(np.quantile(x, 0.9)), "fpart_q90_nolink": float(np.quantile(y, 0.9)),
                   "min_cosine_joint": r["min_cosine_joint"]}
            for m in (0.25, 0.5):
                b = bridge_by.get((f, m, ws))
                if b is not None:
                    keep = ~np.isin(a["ent"], b["entities"]); keep0 = ~np.isin(nl["ent"], b["entities"])
                    row[f"auc_bridges_{m}_vs_link"] = auc(b["fpart"], a["fpart"][keep])
                    row[f"auc_bridges_{m}_vs_nolink"] = auc(b["fpart"], nl["fpart"][keep0])
                    row[f"ap_bridges_{m}_vs_link"], row[f"chance_bridges_{m}_vs_link"], _ = ap_banded(b["fpart"], b["deg"], a["fpart"][keep], a["deg"][keep])
                    row[f"ap_bridges_{m}_vs_nolink"], row[f"chance_bridges_{m}_vs_nolink"], _ = ap_banded(b["fpart"], b["deg"], nl["fpart"][keep0], nl["deg"][keep0])
            R2.setdefault(f'{w["link_relation"]}|{w["rho"]}|{f}', []).append(row)
    S["R2"] = {}
    for key, rs in sorted(R2.items()):
        ks = [k for k in dict.fromkeys(k for q in rs for k in q) if k != "ws"]    # union over worlds (bridge AUCs exist only for worlds 1-10)
        S["R2"][key] = {k: _sum([q.get(k) for q in rs]) for k in ks}
        S["R2"][key]["communities_lost"] = sum(q["min_cosine_joint"] < 0.5 for q in rs)
    # R4 ------------------------------------------------------------------------------------------------------------
    R4 = {}
    armA = {(r["bridge"]["share"], r["world"]["world_seed"]): r for r in bridges
            if r["world"]["link_relation"] == "none" and r["bridge"]["facet"] == "article"}
    for r in bridges:
        if r["world"]["link_relation"] == "none":
            continue
        b = r["bridge"]; ws = r["world"]["world_seed"]; a = armA.get((b["share"], ws))
        rec = r["link"]["pair_share_fit"] / r["link"]["pair_share_planted"]
        cls = "community lost" if r["min_cosine_joint"] < 0.5 else ("kept in core" if rec >= 0.5 else "absorbed")
        R4.setdefault(b["share"], []).append({
            "ws": ws, "auc_with_link": auc(b["fpart"], b["ctrl_fpart"]),
            "ap_with_link": ap_banded(b["fpart"], b["deg"], b["ctrl_fpart"], b["ctrl_deg"])[0],
            "ap_armA": ap_banded(a["bridge"]["fpart"], a["bridge"]["deg"], a["bridge"]["ctrl_fpart"], a["bridge"]["ctrl_deg"])[0] if a else None,
            "chance": ap_banded(b["fpart"], b["deg"], b["ctrl_fpart"], b["ctrl_deg"])[1],
            "auc_armA": auc(a["bridge"]["fpart"], a["bridge"]["ctrl_fpart"]) if a else None,
            "bridge_fpart_median": float(np.median(b["fpart"])),
            "bridge_fpart_median_armA": float(np.median(a["bridge"]["fpart"])) if a else None,
            "recovery": rec, "class": cls, "min_cosine_joint": r["min_cosine_joint"]})
    S["R4"] = {}
    for m, rs in sorted(R4.items()):
        S["R4"][m] = {k: _sum([q[k] for q in rs]) for k in ("auc_with_link", "auc_armA", "ap_with_link", "ap_armA", "chance", "bridge_fpart_median",
                                                          "bridge_fpart_median_armA", "recovery")}
        S["R4"][m]["auc_diff_paired"] = _sum([q["auc_with_link"] - q["auc_armA"] for q in rs if q["auc_armA"] is not None])
        S["R4"][m]["ap_diff_paired"] = _sum([q["ap_with_link"] - q["ap_armA"] for q in rs if q["ap_armA"] is not None])
        S["R4"][m]["ap_lower_worlds"] = sum(q["ap_with_link"] < q["ap_armA"] for q in rs if q["ap_armA"] is not None)
        S["R4"][m]["classes"] = {c: sum(q["class"] == c for q in rs) for c in ("kept in core", "absorbed", "community lost")}
        S["R4"][m]["per_world"] = rs
    ref = [x for x in ref_link_readings if x["world"].get("link_relation") == "article_article" and x["world"]["rho"] == 0.3
           and x["world"]["truth"] == "fitted" and "lambda_child" not in x["world"] and x["world"]["density"] == 1.0
           and x["world"]["start"] == "production" and x["world"]["world_seed"] <= 10]
    rr = []
    for x in ref:
        a_ = x["relations"]["article_article"]; rec = a_["pair_share_fit"] / a_["pair_share_planted"]
        rr.append({"ws": x["world"]["world_seed"], "recovery": rec,
                   "class": "community lost" if x["min_cosine"] < 0.5 else ("kept in core" if rec >= 0.5 else "absorbed")})
    S["R4_reference_article_article_rho0.3"] = {"recovery": _sum([q["recovery"] for q in rr]),
                                               "classes": {c: sum(q["class"] == c for q in rr) for c in ("kept in core", "absorbed", "community lost")},
                                               "per_world": rr}
    # R5 ------------------------------------------------------------------------------------------------------------
    R5 = {}
    for r in bridges:
        h = r.get("homogeneity")
        if h and r["world"]["link_relation"] == "none":
            R5.setdefault(f'{h["facet"]}|bridges {r["bridge"]["share"]}', []).append(h["tie_weighted"])
    for x in ref_clr:
        w = x["world"]
        if not (w["truth"] == "fitted" and "lambda_child" not in w and w["density"] == 1.0 and w["start"] == "production"):
            continue
        for rname, sr in x["single"].items():
            if rname not in ("article_affiliation", "article_journal"):
                continue
            if w["link_relation"] not in ("none", rname):
                continue
            tag = "no link" if w["link_relation"] == "none" else f'link rho {w["rho"]}'
            R5.setdefault(f'{sr["facet"]}|{tag}', []).append(sr["by_n_min"]["2"]["tie_weighted"])
    S["R5"] = {key: {k: _sum([t[k] for t in ts]) for k in ("mu", "phi_ratio", "lambda_max", "link_compatible_share", "pure_share")}
               for key, ts in sorted(R5.items())}
    return S


def summarise_a1(rows):
    """Author-facet approach: homogeneity measurement per world kind; seesaw cells against the same cell in the no-link
    worlds (line = maximum over the no-link worlds)."""
    from .community_link_readings import seesaw_scores
    def tag(r):
        if r["kind"] == "bridge":
            return f'bridges {r["bridge"]["facet"]} {r["bridge"]["share"]}'
        return "no link" if r["kind"] == "nolink" else f'link {r["world"]["link_relation"]} rho {r["world"]["rho"]}'
    H = {}
    for r in rows:
        for rname, v in r["single"].items():
            H.setdefault(f'{v["facet"]}|{tag(r)}', []).append(v.get("tie_weighted") or {})
    out = {"homogeneity": {k: {q: _sum([t.get(q) for t in ts]) for q in ("mu", "phi_ratio", "lambda_max", "link_compatible_share", "pure_share")}
                           for k, ts in sorted(H.items())}}
    planted = {(0, 1), (2, 3)}
    cells = {}                                         # tag -> cell -> list of scores
    for r in rows:
        prs = [tuple(p) for p in r["shared_pairs"]]
        for sc in seesaw_scores(r["seesaw_beta"], prs, 4):
            cells.setdefault(tag(r), {}).setdefault((sc[0], sc[1], sc[3], sc[4]), []).append(sc[5])
    null = cells.get("no link", {})
    line = {c: max(v) for c, v in null.items()}
    out["seesaw_line"] = {"no_link_worlds": len(next(iter(null.values()))) if null else 0,
                          "line_median": float(np.median(list(line.values()))) if line else None}
    S = {}
    for t, cs in sorted(cells.items()):
        if t == "no link":
            continue
        rowsP, rowsO = [], []
        for c, v in cs.items():
            if c not in line:
                continue
            hits = int(sum(x > line[c] for x in v)); rec = {"cell": f"{c[0]}->{c[1]} {{{c[2]},{c[3]}}}", "hits": hits, "n": len(v),
                                                            "hits_positive": int(sum((x > line[c]) and (x > 0) for x in v)),
                                                            "median": float(np.median(v)), "line": float(line[c]),
                                                            "no_link_median": float(np.median(null[c]))}
            (rowsP if (c[2], c[3]) in planted else rowsO).append(rec)
        S[t] = {"planted_pairs": sorted(rowsP, key=lambda q: -q["hits"]),
                "other_pairs_hits": int(sum(q["hits"] for q in rowsO)), "other_pairs_cells": len(rowsO),
                "other_pairs_hits_positive": int(sum(q["hits_positive"] for q in rowsO)),
                "other_pairs_top": sorted(rowsO, key=lambda q: -q["hits"])[:6]}
    out["seesaw"] = S
    # beta of the author x article relation and the other relations on planted vs other pairs, per kind
    B = {}
    for r in rows:
        for rel, b in r["seesaw_beta"].items():
            b = np.array(b, float)
            B.setdefault(f'{rel}|{tag(r)}', {"planted": [], "other": []})
            B[f'{rel}|{tag(r)}']["planted"].append(float(np.nanmean([b[k, l] for k, l in planted])))
            B[f'{rel}|{tag(r)}']["other"].append(float(np.nanmean([b[k, l] for k in range(4) for l in range(k + 1, 4) if (k, l) not in planted])))
    out["beta"] = {k: {q: _sum(v[q]) for q in v} for k, v in sorted(B.items())}
    lk = []
    for r in rows:
        if r["kind"] == "link" and "link" in r:
            rec = r["link"]["pair_share_fit"] / r["link"]["pair_share_planted"]
            lk.append({"ws": r["world"]["world_seed"], "recovery": rec, "pair_share_fit": r["link"]["pair_share_fit"],
                       "pair_share_planted": r["link"]["pair_share_planted"], "min_cosine_joint": r["min_cosine_joint"],
                       "class": "community lost" if r["min_cosine_joint"] < 0.5 else ("kept in core" if rec >= 0.5 else "absorbed")})
    out["link_outcome"] = {"recovery": _sum([q["recovery"] for q in lk]), "pair_share_fit": _sum([q["pair_share_fit"] for q in lk]),
                           "pair_share_planted": _sum([q["pair_share_planted"] for q in lk]),
                           "classes": {c: sum(q["class"] == c for q in lk) for c in ("kept in core", "absorbed", "community lost")},
                           "per_world": lk}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True); ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--link-worlds", type=int, default=20)
    ap.add_argument("--approach", type=int, default=2)
    a = ap.parse_args()
    APPROACH[0] = a.approach
    DEG.update(trial_degrees(a.approach))
    from .planted_offdiag import journal_obs_rows
    journal_obs_rows(a.approach)                   # cached before the workers fork
    if a.approach == 1:
        return main_a1(a)
    tasks = [("bridge", d) for d in sorted(glob.glob(ROOT + "/planted_bridges/*/")) if os.path.exists(d + "measures.json")]
    ref = json.load(open("fit/results/planted_offdiag/readings.json"))["per_fit"]
    for x in ref:
        w = x["world"]
        if w["truth"] != "fitted" or "lambda_child" in w or w["density"] != 1.0 or w["start"] != "production":
            continue
        if w["link_relation"] == "none" and w["world_seed"] <= a.link_worlds:
            tasks.append(("nolink", x["dir"].rstrip("/") + "/"))
        elif w["link_relation"] != "none" and w["world_seed"] <= a.link_worlds:
            tasks.append(("link", x["dir"].rstrip("/") + "/"))
    print(len(tasks), "fits:", {k: sum(t[0] == k for t in tasks) for k in ("bridge", "nolink", "link")}, flush=True)
    with Pool(a.workers) as pool:
        rows = pool.map(one, tasks, chunksize=1)
    clr = json.load(open("fit/results/planted_offdiag/community_link_readings.json"))["per_fit"]
    S = summarise(rows, ref, clr)

    def clean(o):
        if isinstance(o, dict):
            return {str(k): clean(v) for k, v in o.items()}
        if isinstance(o, (list, tuple)):
            return [clean(v) for v in o]
        if isinstance(o, np.ndarray):
            return None
        if isinstance(o, (np.floating,)):
            return float(o)
        if isinstance(o, (np.integer,)):
            return int(o)
        return o
    os.makedirs(os.path.dirname(a.out), exist_ok=True); os.makedirs(os.path.dirname(ENT_OUT), exist_ok=True)
    json.dump(clean(S), open(a.out, "w"), indent=1)
    np.savez_compressed(ENT_OUT,                   # per-entity arrays (no entity indices) on RDS, not in git (size)
                        **{f'{r["kind"]}|{r["world"]["link_relation"]}|{r["world"]["rho"]}|{r["world"]["world_seed"]}|'
                           f'{r.get("bridge", {}).get("facet", "")}|{r.get("bridge", {}).get("share", "")}|{f}|{k}': v
                           for r in rows for f, arrs in ([(r["bridge"]["facet"], {"fpart": r["bridge"]["fpart"],
                                                                                   "deg": r["bridge"]["deg"],
                                                                                   "ctrl_fpart": r["bridge"]["ctrl_fpart"],
                                                                                   "ctrl_deg": r["bridge"]["ctrl_deg"]})]
                                                        if r["kind"] == "bridge" else list(r["facets"].items()))
                           for k, v in arrs.items() if k != "ent"})
    print("written", a.out, "and", ENT_OUT, flush=True)


def _clean(o):
    if isinstance(o, dict):
        return {str(k): _clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_clean(v) for v in o]
    if isinstance(o, np.ndarray):
        return None
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, (np.integer,)):
        return int(o)
    return o


def main_a1(a):
    tasks = []
    for d in sorted(glob.glob(ROOT + "/planted_bridges_a1/*/")):
        if not os.path.exists(d + "measures.json"):
            continue
        w = json.load(open(d + "spec.json"))["job"]["world"]
        tasks.append(("bridge" if w.get("bridges") else ("nolink" if w["link_relation"] == "none" else "link"), d))
    print(len(tasks), "fits:", {k: sum(t[0] == k for t in tasks) for k in ("bridge", "nolink", "link")}, flush=True)
    with Pool(a.workers) as pool:
        rows = pool.map(one, tasks, chunksize=1)
    S = summarise(rows, [], [])
    for k in ("R4", "R4_reference_article_article_rho0.3", "R5"):
        S.pop(k, None)
    S["approach_1"] = summarise_a1(rows)
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    json.dump(_clean(S), open(a.out, "w"), indent=1)
    ent_out = ROOT + "/readings/planted_bridges_a1_entities.npz"
    np.savez_compressed(ent_out, **{f'{r["kind"]}|{r["world"]["link_relation"]}|{r["world"]["world_seed"]}|'
                                    f'{r.get("bridge", {}).get("facet", "")}|{r.get("bridge", {}).get("share", "")}|{f}|{k}': v
                                    for r in rows for f, arrs in ([(r["bridge"]["facet"], {"fpart": r["bridge"]["fpart"], "deg": r["bridge"]["deg"],
                                                                                            "ctrl_fpart": r["bridge"]["ctrl_fpart"], "ctrl_deg": r["bridge"]["ctrl_deg"]})]
                                                                 if r["kind"] == "bridge" else list(r["facets"].items()))
                                    for k, v in arrs.items() if k != "ent"})
    print("written", a.out, "and", ent_out, flush=True)


if __name__ == "__main__":
    main()
