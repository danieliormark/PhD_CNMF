# Copied from scratch (RL-568). Run: cd fullscale_pipeline/m1 && python fit/world_tie_redraw_check_rl568.py OUT.json
# RL-568 scratch: real one-tie entities split by their tie count in the world; concentration and overlap source vs refit.
import os, sys, json, glob
os.environ["M1_ALIGNED"] = "1"; sys.path.insert(0, os.getcwd())
import numpy as np
from multiprocessing import Pool
from fit.yardstick_checks_rl566 import wm_of
from fit.yardstick_checks_rl566_seed import degrees
from fit.world_second_refit_readings import matched

def unit(args):
    d, deg = args
    from fit.planted_offdiag import make_world, fitted_truth
    from fit.aggregate import load_UZ
    import fit.aggregate as A
    job = json.load(open(d + "/spec.json"))["job"]; w = job["world"]; ap = int(w.get("approach", 2)); ws = int(w["world_seed"])
    rds, Ut, Zt, info = make_world(w)
    wdeg = {}
    for rd in rds:
        for fac, idx, n in ((rd.row_facet, np.concatenate([rd.tie_row, rd.hid_tie_row]), rd.shape[0]),
                            (rd.col_facet, np.concatenate([rd.tie_col, rd.hid_tie_col]), rd.shape[1])):
            wdeg[fac] = wdeg.get(fac, 0) + np.bincount(idx, minlength=n)
    A.ALIGNED = True; Us, Zs, src = fitted_truth(ws, 4, ap); S = wm_of(Us, Zs, src)
    A.ALIGNED = False; R = wm_of(*load_UZ(d), d)
    out = {"ap": ap, "ws": ws, "res": {}}
    for f in S:
        q = matched(R, S, f); p = S[f]["P"]; real = deg[ap][f]
        for rb, rlab in ((1, "real 1"), (2, "real 2")):
            for lo, hi, wl in ((0, 0, "world 0"), (1, 1, "world 1"), (2, 10**9, "world 2+")):
                sel = (real == rb) & (wdeg[f] >= lo) & (wdeg[f] <= hi)
                if sel.sum() == 0: continue
                out["res"][f"{f}|{rlab}|{wl}"] = [int(sel.sum()), float((p[sel]**2).sum(1).mean()), float((q[sel]**2).sum(1).mean()),
                                                  float(np.minimum(p[sel], q[sel]).sum(1).mean())]
    return out

if __name__ == "__main__":
    dirs = []
    for stage, ap in (("planted_bridges_a1", 1), ("planted_offdiag", 2)):
        for d in sorted(glob.glob(f"/mnt/hum01-rds/Basov/p91688di/m1_fits/{stage}/*")):
            if not os.path.exists(d + "/measures.json"): continue
            w = json.load(open(d + "/spec.json"))["job"]["world"]
            if (w["truth"] == "fitted" and w["rho"] == 0.0 and w.get("start", "production") == "production" and w.get("density", 1.0) == 1.0
                    and not w.get("bridges") and w.get("lambda_child") is None and int(w.get("approach", 2)) == ap and int(w["world_seed"]) <= 3):
                dirs.append(d)
    deg = {1: degrees(1), 2: degrees(2)}
    with Pool(6) as p: U = p.map(unit, [(d, deg) for d in dirs])
    json.dump(U, open(sys.argv[1], "w"))
    keys = sorted({k for u in U for k in u["res"]})
    for ap in (1, 2):
        print("approach", ap, "(facet | real ties | world ties: n, concentration source -> refit, overlap source-refit; mean over worlds 1-3)")
        for k in keys:
            v = [u["res"][k] for u in U if u["ap"] == ap and k in u["res"]]
            if v and k.split("|")[0] in ("author", "organisation", "journal", "parent"):
                a = np.mean(v, 0); print(f"  {k:36s} n {a[0]:7.0f}  {a[1]:.3f} -> {a[2]:.3f}  overlap {a[3]:.3f}")
