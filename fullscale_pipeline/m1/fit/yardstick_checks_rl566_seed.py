# RL-566 noise yardstick for the soft re-estimation measures: the same entity in two REAL stage-2 K-4 fits of the same
# hold-out group with different seeds (the source fit of world seeds 1-10 vs the group's second-lowest seed, i.e. the
# source fit of world seed ws + 10), both approaches. Same measures and matching as yardstick_checks_rl566.py. Saved fits
# only. Run: cd fullscale_pipeline/m1 && python fit/yardstick_checks_rl566_seed.py OUT.json
import os, sys, json
os.environ["M1_ALIGNED"] = "1"
sys.path.insert(0, os.getcwd())
import numpy as np
from multiprocessing import Pool
from scipy.optimize import linear_sum_assignment
from fit.yardstick_checks_rl564 import BANDS
from fit.yardstick_checks_rl565 import js_bits
from fit.yardstick_checks_rl566 import wm_of


def degrees(approach):
    from fit import data as D
    deg = {}
    for td in D.fit_data(D.Build(), approach, group=0):
        for fac, idx, n in ((td.row_facet, np.concatenate([td.tie_row, td.hid_tie_row]), td.shape[0]),
                            (td.col_facet, np.concatenate([td.tie_col, td.hid_tie_col]), td.shape[1])):
            deg[fac] = deg.get(fac, 0) + np.bincount(idx, minlength=n)
    return deg


def unit(args):
    approach, ws, deg = args
    from fit.planted_offdiag import truth_fit_dir
    from fit.aggregate import load_UZ
    a_dir, b_dir = truth_fit_dir(ws, 4, approach), truth_fit_dir(ws + 10, 4, approach)
    S = wm_of(*load_UZ(a_dir), a_dir); R = wm_of(*load_UZ(b_dir), b_dir)
    rng = np.random.default_rng(5660 + ws)
    out = {"approach": approach, "ws": ws, "p3": {}}
    for f in S:
        a = R[f]["Y"] / np.maximum(np.linalg.norm(R[f]["Y"], axis=0, keepdims=True), 1e-300)
        b = S[f]["Y"] / np.maximum(np.linalg.norm(S[f]["Y"], axis=0, keepdims=True), 1e-300)
        r, c = linear_sum_assignment(-(a.T @ b))
        q_all = np.zeros_like(R[f]["P"]); q_all[:, c] = R[f]["P"][:, r]
        dd = deg[f]; out["p3"][f] = {}
        for lo, hi in BANDS:
            idx = np.nonzero((dd >= lo) & (dd <= hi))[0]
            if len(idx) == 0:
                continue
            p, q = S[f]["P"][idx], q_all[idx]; qc = q[rng.permutation(len(idx))]
            ov = np.minimum(p, q).sum(1)
            out["p3"][f][f"{lo}-{hi}"] = {"n": int(len(idx)), "overlap": float(ov.mean()),
                                          "overlap_chance": float(np.minimum(p, qc).sum(1).mean()),
                                          "overlap_q10": float(np.quantile(ov, .1)), "js": float(js_bits(p, q).mean()),
                                          "conc_a": float((p ** 2).sum(1).mean()), "conc_b": float((q ** 2).sum(1).mean())}
    return out


def main(out):
    tasks = []
    for ap in (1, 2):
        deg = degrees(ap)
        tasks += [(ap, ws, deg) for ws in range(1, 11)]
    with Pool(10) as p:
        U = p.map(unit, tasks)
    json.dump(U, open(out, "w"))
    print("approach facet band | n | overlap seed-to-seed [min, max] chance (q10) | JS bits | concentration seed a / seed b"
          "   (median over 10 groups)")
    for ap in (1, 2):
        UU = [u for u in U if u["approach"] == ap]
        for f in sorted(UU[0]["p3"]):
            for b in UU[0]["p3"][f]:
                v = {k: np.array([u["p3"][f][b][k] for u in UU if b in u["p3"][f]])
                     for k in ("n", "overlap", "overlap_chance", "overlap_q10", "js", "conc_a", "conc_b")}
                m = {k: np.median(x) for k, x in v.items()}
                print(f"{ap} {f:12s} {b:9s} | {int(m['n']):6d} | {m['overlap']:.3f} [{v['overlap'].min():.3f}, "
                      f"{v['overlap'].max():.3f}] chance {m['overlap_chance']:.3f} (q10 {m['overlap_q10']:.3f}) | "
                      f"{m['js']:.3f} | {m['conc_a']:.3f} / {m['conc_b']:.3f}")


if __name__ == "__main__":
    main(sys.argv[1])
