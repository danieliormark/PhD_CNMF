"""Check (owner 2026-12-15: "yes, run the two checks on the saved stage-3 fits"; RL-653). No fits; reads saved U, Z.
(i) Did approach 1's second stage-4 mode exist before stage 4? Each stage-3 K-4 fit of arm J2 (the stage-4 settings W1, J2,
    A0, r*; 10 hold-out groups × 5 seeds) is compared with every stage-4 seed of its approach by the stage-4 distance
    d = 1 − min over facets (journal excluded) of the smallest normalised purity after joint matching (RL-629; same
    functions as fit/stage4_analysis.py) and assigned to the mode of its nearest stage-4 seed if that distance is ≤ 0.5
    (THR), else 'no mode'. Yardstick: each stage-4 seed's distance to its nearest other seed of its own mode.
(ii) Are the two K-4 modes different mergers of K-6 communities? Each stage-4 approach-1 seed (K 4) against each stage-3
    K-6 fit of arm J2 (approach 1): nesting of the K-6 communities into the K-4 communities (RL-469 nest(): per K-6
    community, the largest share of its membership mass in one K-4 community, size-weighted mean; 'mixed' < 0.6), with
    chance (K-6 rows shuffled). Merger map = each K-6 community's main K-4 community; two K-4 fits induce the same
    merger if they put the same pairs of K-6 communities together: agreement = share of the 15 pairs of K-6 communities
    on which the two K-4 fits agree (together / apart), compared within the main mode, within the second mode and
    between modes. Facets: article and child hyperedge.
Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/mode_origin_check_rl653.py fit/results/stage4/mode_origin_check_rl653.json 12
"""
import os, sys, json, itertools
os.environ["M1_ALIGNED"] = "0"          # numbering is irrelevant here (matching and argmax are label-free)
import numpy as np
from multiprocessing import get_context
from fit.aggregate import load_fit, load_UZ, _rds_of, latest_fits
from fit import measures as M
from fit import d1_analysis as A
from fit.stage3_analysis import STAGES, label_for
from fit.stage4_analysis import norm_purity, THR
from fit.stage2_k_readings import nest

BASE4 = "/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4"
SECOND = {11, 31, 72, 79, 89}
MED_MAIN, MED_SECOND = 83, 31          # cluster centres of the two approach-1 modes (stage-4 step 3)
NEST_FACETS = ("article", "child")
_G = {}


def wm_of(d):
    f = load_fit(d); U, Z = load_UZ(d)
    w = M.weighted_memberships(U, Z, {r: tuple(v) for r, v in f["result"]["relations"].items()})
    return {"seed": f["job"]["seed"], "group": f["job"].get("group"), "P": {x: w[x]["P"] for x in w},
            "Y": {x: w[x]["Y"] for x in w}}


def dist(w1, w2, MF, ACT):
    perm = M.match(_wrap(w1), _wrap(w2), MF)
    return 1 - min(norm_purity(w1["P"][f][ACT[f]], w2["P"][f][ACT[f]][:, perm])[0].min() for f in MF)


def _wrap(w):
    return {x: {"P": w["P"][x], "Y": w["Y"][x]} for x in w["P"]}


def task_i(k):
    a, i = k; s = _G["s3"][a][i]; W4 = _G["W4"][a]
    return k, [dist(s, t, _G["MF"][a], _G["ACT"][a]) for t in W4]


def task_d4(k):
    a, i = k; W4 = _G["W4"][a]
    return k, [dist(W4[i], W4[j], _G["MF"][a], _G["ACT"][a]) if j != i else np.nan for j in range(len(W4))]


def merger_pairs(main):
    return np.array([main[p] == main[q] for p, q in itertools.combinations(range(len(main)), 2)])


def task_ii(j):
    k6 = _G["k6"][j]; rng = np.random.default_rng([653, j])
    out = {}
    for fa in NEST_FACETS:
        Pl = k6["P"][fa]; Pl_sh = Pl[rng.permutation(len(Pl))]
        rows = []
        for t in _G["W4"][1]:
            r, _ = nest(t["P"][fa], Pl)
            O = t["P"][fa].T @ Pl
            ch, _ = nest(t["P"][fa], Pl_sh)
            rows.append({"seed": t["seed"], "nesting": r["nesting"], "mixed_share": r["mixed_share"],
                         "chance": ch["nesting"], "merge": merger_pairs(O.argmax(0)).tolist()})
        out[fa] = rows
    return j, out


def main(out_path, workers):
    from fit.aggregate import load_fit as lf
    fits4 = latest_fits([lf(os.path.join(BASE4, d)) for d in sorted(os.listdir(BASE4))
                         if os.path.exists(os.path.join(BASE4, d, "measures.json"))])
    ctx = get_context("fork")
    W4, ACT, MF, s3 = {}, {}, {}, {}
    for a in (1, 2):
        dirs = [f["dir"] for f in fits4 if f["job"]["approach"] == a and f["result"]["converged"]]
        with ctx.Pool(workers) as p:
            W4[a] = sorted(p.map(wm_of, dirs), key=lambda x: x["seed"])
        f0 = next(f for f in fits4 if f["job"]["approach"] == a)
        act = {}
        for rd in _rds_of(f0["job"]):
            for fac, idx, n in ((rd.row_facet, rd.tie_row, rd.shape[0]), (rd.col_facet, rd.tie_col, rd.shape[1])):
                m = act.setdefault(fac, np.zeros(n, bool)); m[idx] = True
        ACT[a] = act; MF[a] = sorted(f for f in W4[a][0]["P"] if f != "journal")
    units4, _ = A.collect(A.ROOT, STAGES[4], label_for(4), Ks=[4])
    units6, _ = A.collect(A.ROOT, STAGES[6], label_for(6), Ks=[6])
    for a in (1, 2):
        dirs = [f["dir"] for (aa, k, g), u in sorted(units4.items()) if aa == a for f in u.get("J2", [])]
        with ctx.Pool(workers) as p:
            s3[a] = p.map(wm_of, dirs)
    dirs6 = [f["dir"] for (aa, k, g), u in sorted(units6.items()) if aa == 1 for f in u.get("J2", [])]
    with ctx.Pool(workers) as p:
        k6 = p.map(wm_of, dirs6)
    _G.update(W4=W4, ACT=ACT, MF=MF, s3=s3, k6=k6)
    print(f"loaded: stage 4 {len(W4[1])}/{len(W4[2])}, stage-3 K4 J2 {len(s3[1])}/{len(s3[2])}, stage-3 K6 J2 approach 1 {len(k6)}",
          flush=True)
    res = {"note": __doc__, "counts": {"stage4": [len(W4[1]), len(W4[2])], "stage3_K4_J2": [len(s3[1]), len(s3[2])],
                                       "stage3_K6_J2_approach1": len(k6)}}
    # ---------------------------------------------------------------- (i)
    with ctx.Pool(workers) as p:
        Di = dict(p.map(task_i, [(a, i) for a in (1, 2) for i in range(len(s3[a]))]))
        D4 = dict(p.map(task_d4, [(a, i) for a in (1, 2) for i in range(len(W4[a]))]))
    res["i"] = {}
    for a in (1, 2):
        seeds4 = np.array([t["seed"] for t in W4[a]])
        mode4 = np.array(["second" if (a == 1 and s in SECOND) else "main" for s in seeds4])
        rows = []
        for i, s in enumerate(s3[a]):
            d = np.array(Di[(a, i)]); n = int(np.argmin(d))
            r = {"group": s["group"], "seed": s["seed"], "nearest_stage4_seed": int(seeds4[n]), "d_nearest": float(d[n]),
                 "d_nearest_main": float(d[mode4 == "main"].min())}
            if a == 1:
                r["d_nearest_second"] = float(d[mode4 == "second"].min())
                r["d_medoid_main"] = float(d[seeds4 == MED_MAIN][0]); r["d_medoid_second"] = float(d[seeds4 == MED_SECOND][0])
            r["assigned"] = mode4[n] if d[n] <= THR else "no mode"
            rows.append(r)
        yard = []
        for i in range(len(W4[a])):
            d = np.array(D4[(a, i)]); same = (mode4 == mode4[i]); same[i] = False
            yard.append({"seed": int(seeds4[i]), "mode": mode4[i], "d_nearest_own_mode": float(np.nanmin(d[same])),
                         "d_nearest_other_mode": float(np.nanmin(d[~same & (np.arange(len(d)) != i)])) if a == 1 and (~same).sum() > 1 else None})
        cnt = {m: sum(r["assigned"] == m for r in rows) for m in ("main", "second", "no mode")}
        q = lambda v: {"min": float(np.min(v)), "q50": float(np.median(v)), "max": float(np.max(v))} if len(v) else None
        res["i"][str(a)] = {"assigned_counts": cnt, "fits": rows,
                            "d_nearest_stage3": q([r["d_nearest"] for r in rows]),
                            "yardstick_stage4_d_nearest_own_mode": {m: q([y["d_nearest_own_mode"] for y in yard if y["mode"] == m])
                                                                    for m in sorted(set(mode4))},
                            "stage4_between_modes_d_min": q([y["d_nearest_other_mode"] for y in yard if y["mode"] == "second"])
                            if a == 1 else None}
        if a == 1:
            res["i"]["1"]["d_nearest_second_over_stage3_fits"] = q([r["d_nearest_second"] for r in rows])
    # ---------------------------------------------------------------- (ii)
    with ctx.Pool(workers) as p:
        R2 = dict(p.map(task_ii, range(len(k6))))
    seeds4 = [t["seed"] for t in W4[1]]
    sec = np.array([s in SECOND for s in seeds4])
    res["ii"] = {}
    for fa in NEST_FACETS:
        N = np.array([[r["nesting"] for r in R2[j][fa]] for j in range(len(k6))])        # K6 fits × stage-4 seeds
        C = np.array([[r["chance"] for r in R2[j][fa]] for j in range(len(k6))])
        X = np.array([[r["mixed_share"] for r in R2[j][fa]] for j in range(len(k6))])
        G = np.array([[r["merge"] for r in R2[j][fa]] for j in range(len(k6))], bool)  # K6 fits × seeds × 15 pairs
        per6_main, per6_sec = N[:, ~sec].mean(1), N[:, sec].mean(1)
        dif = per6_sec - per6_main
        adj = (N - C) / (1 - C)
        def agree(ix, jx, same):                                                       # per K6 fit, mean over seed pairs
            pairs = [(i, j) for i in ix for j in jx if (i < j if same else True)]
            return np.mean([(G[:, i, :] == G[:, j, :]).mean(1) for i, j in pairs], 0)
        im, isc = list(np.nonzero(~sec)[0]), list(np.nonzero(sec)[0])
        a_mm, a_ss, a_ms = agree(im, im, True), agree(isc, isc, True), agree(im, isc, False)
        i83, i31 = seeds4.index(MED_MAIN), seeds4.index(MED_SECOND)
        same_medoid_merger = (G[:, i83, :] == G[:, i31, :]).all(1)
        ms = lambda v: {"mean": float(np.mean(v)), "sd": float(np.std(v, ddof=1)), "se": float(np.std(v, ddof=1) / np.sqrt(len(v)))}
        res["ii"][fa] = {"nesting_main_mode": ms(per6_main), "nesting_second_mode": ms(per6_sec),
                         "second_minus_main_paired_by_K6_fit": ms(dif),
                         "chance_nesting": ms(C.mean(1)),
                         "chance_adjusted_main": ms(adj[:, ~sec].mean(1)), "chance_adjusted_second": ms(adj[:, sec].mean(1)),
                         "mixed_share_main": ms(X[:, ~sec].mean(1)), "mixed_share_second": ms(X[:, sec].mean(1)),
                         "merger_agreement_within_main": ms(a_mm), "merger_agreement_within_second": ms(a_ss),
                         "merger_agreement_between_modes": ms(a_ms),
                         "medoids_83_31_same_merger_share_of_K6_fits": float(same_medoid_merger.mean())}
    json.dump(res, open(out_path, "w"), indent=1, default=lambda x: x.item() if hasattr(x, "item") else str(x))
    print(json.dumps({"i": {a: {k: v for k, v in res["i"][a].items() if k != "fits"} for a in res["i"]}, "ii": res["ii"]}, indent=1))


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 8)
