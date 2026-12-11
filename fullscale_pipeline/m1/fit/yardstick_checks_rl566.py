# RL-566 (owner: "yes, redo RL-537 with soft measures"). RL-537 re-measured with the soft measures of RL-565: author-facet
# approach, the 10 no-link worlds of stage planted_bridges_a1 (fitted truth, approach 1). Per entity: source real fit
# profile p (weighted membership shares, aligned numbering) vs world refit profile q (refit columns matched per facet to
# the source by Hungarian assignment on the cosine of weighted membership columns, as in community_link_readings);
# overlap sum_k min(p_k, q_k) (primary), JS distance in bits, chance (p vs the refit profile of a random other entity of
# the same facet and tie-count band), concentration sum_k p_k^2 source vs refit; main share and same main community
# beside (RL-537's measures). Tie counts: trial data of approach 1, all relational matrices, visible + hidden ties.
# Saved fits only. Run: cd fullscale_pipeline/m1 && python fit/yardstick_checks_rl566.py OUT.json
import os, sys, json, glob
os.environ["M1_ALIGNED"] = "1"
sys.path.insert(0, os.getcwd())
import numpy as np
from multiprocessing import Pool
from scipy.optimize import linear_sum_assignment
from fit.yardstick_checks_rl564 import BANDS
from fit.yardstick_checks_rl565 import js_bits

ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits/planted_bridges_a1"


def degrees():
    from fit import data as D
    deg = {}
    for td in D.fit_data(D.Build(), 1, group=0):
        for fac, idx, n in ((td.row_facet, np.concatenate([td.tie_row, td.hid_tie_row]), td.shape[0]),
                            (td.col_facet, np.concatenate([td.tie_col, td.hid_tie_col]), td.shape[1])):
            deg[fac] = deg.get(fac, 0) + np.bincount(idx, minlength=n)
    return deg


def wm_of(U, Z, d):
    from fit import measures as M
    rel = {r: tuple(v) for r, v in json.load(open(d + "/result.json"))["relations"].items()}
    return M.weighted_memberships(U, Z, rel)


def unit(args):
    d, deg = args
    from fit.planted_offdiag import fitted_truth
    from fit.aggregate import load_UZ
    import fit.aggregate as A
    w = json.load(open(d + "/spec.json"))["job"]["world"]; ws = int(w["world_seed"])
    A.ALIGNED = True
    Us, Zs, src = fitted_truth(ws, 4, 1)
    S = wm_of(Us, Zs, src)
    A.ALIGNED = False
    Ur, Zr = load_UZ(d)
    R = wm_of(Ur, Zr, d)
    rng = np.random.default_rng(566 + ws)
    out = {"ws": ws, "source": src, "p3": {}}
    for f in S:
        a = R[f]["Y"] / np.maximum(np.linalg.norm(R[f]["Y"], axis=0, keepdims=True), 1e-300)
        b = S[f]["Y"] / np.maximum(np.linalg.norm(S[f]["Y"], axis=0, keepdims=True), 1e-300)
        r, c = linear_sum_assignment(-(a.T @ b))
        q_all = np.zeros_like(R[f]["P"]); q_all[:, c] = R[f]["P"][:, r]         # refit column r -> source column c
        dd = deg[f]; out["p3"][f] = {}
        for lo, hi in BANDS:
            idx = np.nonzero((dd >= lo) & (dd <= hi))[0]
            if len(idx) == 0:
                continue
            p, q = S[f]["P"][idx], q_all[idx]; qc = q[rng.permutation(len(idx))]
            ov, ovc = np.minimum(p, q).sum(1), np.minimum(p, qc).sum(1)
            out["p3"][f][f"{lo}-{hi}"] = {
                "n": int(len(idx)), "overlap": float(ov.mean()), "overlap_chance": float(ovc.mean()),
                "overlap_q10": float(np.quantile(ov, .1)), "js": float(js_bits(p, q).mean()),
                "js_chance": float(js_bits(p, qc).mean()),
                "conc_source": float((p ** 2).sum(1).mean()), "conc_refit": float((q ** 2).sum(1).mean()),
                "main_share_source": float(p.max(1).mean()), "main_share_refit": float(q.max(1).mean()),
                "mixed_source": float((p.max(1) < 0.9).mean()), "mixed_refit": float((q.max(1) < 0.9).mean()),
                "same_main": float((p.argmax(1) == q.argmax(1)).mean())}
    return out


def main(out):
    dirs = []
    for d in sorted(glob.glob(ROOT + "/*")):
        if not os.path.exists(d + "/measures.json"):
            continue
        w = json.load(open(d + "/spec.json"))["job"]["world"]
        if w["truth"] == "fitted" and w["rho"] == 0.0 and not w.get("bridges"):
            dirs.append(d)
    print(len(dirs), "no-link worlds", flush=True)
    deg = degrees()
    with Pool(10) as p:
        U = p.map(unit, [(d, deg) for d in dirs])
    json.dump(U, open(out, "w"))
    keys = ("n", "overlap", "overlap_chance", "overlap_q10", "js", "js_chance", "conc_source", "conc_refit",
            "mixed_source", "mixed_refit", "same_main")
    print("facet band | n | overlap [min, max] chance (q10) | JS bits chance | concentration source -> refit | "
          "mixed (main < 0.9) source -> refit | same main   (median over worlds)")
    for f in sorted(U[0]["p3"]):
        for b in U[0]["p3"][f]:
            v = {k: np.array([u["p3"][f][b][k] for u in U if b in u["p3"][f]]) for k in keys}
            m = {k: np.median(v[k]) for k in keys}
            print(f"{f:12s} {b:9s} | {int(m['n']):6d} | {m['overlap']:.3f} [{v['overlap'].min():.3f}, {v['overlap'].max():.3f}] "
                  f"chance {m['overlap_chance']:.3f} (q10 {m['overlap_q10']:.3f}) | {m['js']:.3f} chance {m['js_chance']:.3f} | "
                  f"{m['conc_source']:.3f} -> {m['conc_refit']:.3f} | {m['mixed_source']:.3f} -> {m['mixed_refit']:.3f} | "
                  f"{m['same_main']:.3f}")


if __name__ == "__main__":
    main(sys.argv[1])
