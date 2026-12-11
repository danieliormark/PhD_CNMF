# Copied from scratch for reproducibility (RL-564). Run: cd fullscale_pipeline/m1 && python fit/yardstick_checks_rl564.py OUT.json
# RL-564 scratch (owner: "yes, run P1 and P3 on the saved fits"). Saved fits only, no new fits.
# P1: does a no-link world's seesaw score at a comparison (X_r1 -> X_r2, {k,l}) rise with its truth's mixing on {k,l}
#     (tie-weighted co-membership of the shared facet, from the source real fit)? Plus the size of absorbed-link mixing
#     (link-world fit vs no-link fit of the same world seed) to translate the slope into a reference shift.
# P3: RL-537 re-estimation check for the article x article approach: per entity, main share in the source real fit vs in
#     the refit of the world generated from it, by real tie count.
# Run from fullscale_pipeline/m1:  python <this file> OUT.json
import os, sys, json, glob
os.environ["M1_ALIGNED"] = "1"
sys.path.insert(0, os.getcwd())
import numpy as np
from multiprocessing import Pool

RD = "fit/results/planted_offdiag/community_link_readings.json"
BANDS = [(1, 1), (2, 2), (3, 5), (6, 20), (21, 10**9)]
PAIRS = [(k, l) for k in range(4) for l in range(k + 1, 4)]


def degrees():
    from fit import data as D
    trial = D.fit_data(D.Build(), 2, group=0)
    deg = {}
    for td in trial:
        for fac, idx, n in ((td.row_facet, np.concatenate([td.tie_row, td.hid_tie_row]), td.shape[0]),
                            (td.col_facet, np.concatenate([td.tie_col, td.hid_tie_col]), td.shape[1])):
            deg[fac] = deg.get(fac, 0) + np.bincount(idx, minlength=n)
    return deg


def P_of(d, aligned):
    from fit import measures as M
    from fit.aggregate import load_UZ
    import fit.aggregate as A
    A.ALIGNED = aligned
    U, Z = load_UZ(d)
    rel = {r: tuple(v) for r, v in json.load(open(d + "/result.json"))["relations"].items()}
    wm = M.weighted_memberships(U, Z, rel)
    return {f: wm[f]["P"] for f in wm}


def source_P(ws):
    from fit.planted_offdiag import fitted_truth
    from fit import measures as M
    import fit.aggregate as A
    A.ALIGNED = True
    U, Z, src = fitted_truth(ws)
    rel = {r: tuple(v) for r, v in json.load(open(src + "/result.json"))["relations"].items()}
    wm = M.weighted_memberships(U, Z, rel)
    return {f: wm[f]["P"] for f in wm}


def refit_P(row):
    P = P_of(row["dir"], False)
    out = {}
    for f, p in P.items():
        m = np.array(row["maps"][f]); q = np.zeros_like(p); q[:, m] = p; out[f] = q   # fitted column c -> planted m[c]
    return out


def comem(P, d):
    keep = d >= 1; w = d[keep].astype(float); p = P[keep]
    return {f"{k}{l}": float((w * p[:, k] * p[:, l]).sum() / w.sum()) for k, l in PAIRS}


def unit(args):
    row, deg, kind = args
    ws = row["world"]["world_seed"]
    out = {"ws": ws, "rho": row["world"]["rho"], "link": row["world"]["link_relation"]}
    R = refit_P(row)
    out["refit_comem"] = {f: comem(R[f], deg[f]) for f in R}
    if kind == "nolink":
        S = source_P(ws)
        out["source_comem"] = {f: comem(S[f], deg[f]) for f in S}
        p3 = {}
        for f in S:
            d = deg[f]; ms, mr = S[f].max(1), R[f].max(1); same = S[f].argmax(1) == R[f].argmax(1)
            p3[f] = {}
            for lo, hi in BANDS:
                sel = (d >= lo) & (d <= hi)
                if sel.sum() == 0:
                    continue
                p3[f][f"{lo}-{hi}"] = {"n": int(sel.sum()), "mixed_source": float((ms[sel] < 0.9).mean()),
                                       "mixed_refit": float((mr[sel] < 0.9).mean()), "same_main": float(same[sel].mean()),
                                       "main_source": float(ms[sel].mean()), "main_refit": float(mr[sel].mean())}
        out["p3"] = p3
    return out


def main(out):
    rows = json.load(open(RD))["per_fit"]
    fitted = [r for r in rows if r["world"]["truth"] == "fitted" and r["world"].get("lambda_child") is None]
    nolink = [r for r in fitted if r["world"]["rho"] == 0.0]
    links = [r for r in fitted if r["world"]["rho"] in (0.1, 0.3) and r["world"]["link_relation"] in ("child_article", "article_article")]
    print(len(nolink), "no-link fits;", len(links), "link fits", flush=True)
    from fit.community_link_readings import seesaw_scores
    scores = {}
    for r in nolink:
        ss = seesaw_scores({k: v["beta"] for k, v in r["seesaw"].items()}, r["shared_pairs"], 4)
        scores[r["world"]["world_seed"]] = [list(x) for x in ss]
    deg = degrees()
    with Pool(12) as p:
        U = p.map(unit, [(r, deg, "nolink") for r in nolink] + [(r, deg, "link") for r in links])
    json.dump({"scores": scores, "units": U}, open(out, "w"))
    print("written", out)


if __name__ == "__main__":
    main(sys.argv[1])
