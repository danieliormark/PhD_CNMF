# Measurements for the second refit of no-link worlds (RL-567; job list fit/world_second_refit_jobs.py). Like-for-like
# re-estimation comparison: for each world, the original refit (A) and the second refit with another seed (B) are
# compared per entity — the same comparison as two real fits of the same data with different seeds (RL-566 yardstick,
# fit/results/stage2/yardstick_checks_rl566_seed.json). Soft measures (GLOSSARY "Measures on membership distributions"):
# overlap sum_k min(p_k, q_k) (primary), chance (p vs the other refit's profile of a random entity of the same facet and
# tie-count band), JS distance in bits, concentration sum_k p_k^2 of A and B; truth -> estimate overlap (source real fit vs
# A and vs B) beside. Columns of B matched to A, and of A and B to the source, per facet by Hungarian assignment on the
# cosine of weighted membership columns. Saved fits only.
# Usage (fullscale_pipeline/m1): python fit/world_second_refit_readings.py OUT.json [--root ROOT --stage STAGE]
import os, sys, json, glob, argparse
os.environ["M1_ALIGNED"] = "1"
sys.path.insert(0, os.getcwd())
import numpy as np
from multiprocessing import Pool
from scipy.optimize import linear_sum_assignment
from fit.yardstick_checks_rl564 import BANDS
from fit.yardstick_checks_rl565 import js_bits
from fit.yardstick_checks_rl566 import wm_of
from fit.yardstick_checks_rl566_seed import degrees

ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits"


def matched(R, S, f):
    """R's profile matrix of facet f with its columns put in S's numbering."""
    a = R[f]["Y"] / np.maximum(np.linalg.norm(R[f]["Y"], axis=0, keepdims=True), 1e-300)
    b = S[f]["Y"] / np.maximum(np.linalg.norm(S[f]["Y"], axis=0, keepdims=True), 1e-300)
    r, c = linear_sum_assignment(-(a.T @ b))
    q = np.zeros_like(R[f]["P"]); q[:, c] = R[f]["P"][:, r]
    return q


def unit(args):
    d_b, root, deg = args
    from fit.planted_offdiag import fitted_truth
    from fit.aggregate import load_UZ
    import fit.aggregate as A
    job = json.load(open(d_b + "/spec.json"))["job"]; w = job["world"]
    ap = int(w.get("approach", 2)); ws = int(w["world_seed"])
    d_a = f"{root}/{'planted_bridges_a1' if ap == 1 else 'planted_offdiag'}/{job['second_refit_of']}"
    A.ALIGNED = True
    Us, Zs, src = fitted_truth(ws, 4, ap); S = wm_of(Us, Zs, src)
    A.ALIGNED = False
    RA = wm_of(*load_UZ(d_a), d_a); RB = wm_of(*load_UZ(d_b), d_b)
    conv = [json.load(open(x + "/result.json"))["converged"] for x in (d_a, d_b)]
    rng = np.random.default_rng(567 + ws + 100 * ap)
    out = {"approach": ap, "ws": ws, "converged": conv, "p3": {}}
    for f in S:
        pa = matched(RA, S, f)                       # A in source numbering
        pb = matched(RB, S, f)                       # B in source numbering (truth -> estimate)
        pb_a = matched(RB, RA, f)                    # B in A's raw numbering ...
        pa_raw = RA[f]["P"]                          # ... compared with A in its raw numbering (estimate -> estimate)
        dd = deg[ap][f]; out["p3"][f] = {}
        for lo, hi in BANDS:
            idx = np.nonzero((dd >= lo) & (dd <= hi))[0]
            if len(idx) == 0:
                continue
            p, q = pa_raw[idx], pb_a[idx]; qc = q[rng.permutation(len(idx))]
            ov = np.minimum(p, q).sum(1)
            out["p3"][f][f"{lo}-{hi}"] = {
                "n": int(len(idx)), "overlap_AB": float(ov.mean()), "overlap_AB_chance": float(np.minimum(p, qc).sum(1).mean()),
                "overlap_AB_q10": float(np.quantile(ov, .1)), "js_AB": float(js_bits(p, q).mean()),
                "conc_A": float((p ** 2).sum(1).mean()), "conc_B": float((q ** 2).sum(1).mean()),
                "overlap_source_A": float(np.minimum(S[f]["P"][idx], pa[idx]).sum(1).mean()),
                "overlap_source_B": float(np.minimum(S[f]["P"][idx], pb[idx]).sum(1).mean()),
                "conc_source": float((S[f]["P"][idx] ** 2).sum(1).mean())}
    return out


def main():
    ap_ = argparse.ArgumentParser(); ap_.add_argument("out"); ap_.add_argument("--root", default=ROOT)
    ap_.add_argument("--stage", default="world_second_refit")
    ap_.add_argument("--seed-yardstick", default="fit/results/stage2/yardstick_checks_rl566_seed.json")
    a = ap_.parse_args()
    dirs = [d for d in sorted(glob.glob(f"{a.root}/{a.stage}/*")) if os.path.exists(d + "/measures.json")]
    print(len(dirs), "second refits", flush=True)
    deg = {1: degrees(1), 2: degrees(2)}
    with Pool(10) as p:
        U = p.map(unit, [(d, ROOT, deg) for d in dirs])
    json.dump(U, open(a.out, "w"))
    Y = json.load(open(a.seed_yardstick)) if os.path.exists(a.seed_yardstick) else []
    print("converged (A, B):", sum(all(u["converged"]) for u in U), "of", len(U))
    print("approach facet band | n | overlap A-B world [min, max] (chance) | overlap real seeds (median, RL-566) | "
          "truth -> estimate (source-A, source-B) | concentration source / A / B   (medians over worlds)")
    for ap in (1, 2):
        UU = [u for u in U if u["approach"] == ap]
        if not UU:
            continue
        YY = [y for y in Y if y["approach"] == ap]
        for f in sorted(UU[0]["p3"]):
            for b in UU[0]["p3"][f]:
                v = {k: np.array([u["p3"][f][b][k] for u in UU if b in u["p3"][f]]) for k in UU[0]["p3"][f][b]}
                m = {k: np.median(x) for k, x in v.items()}
                ys = [y["p3"][f][b]["overlap"] for y in YY if f in y["p3"] and b in y["p3"][f]]
                yv = f"{np.median(ys):.3f}" if ys else "n/a"
                print(f"{ap} {f:12s} {b:9s} | {int(m['n']):6d} | {m['overlap_AB']:.3f} [{v['overlap_AB'].min():.3f}, "
                      f"{v['overlap_AB'].max():.3f}] ({m['overlap_AB_chance']:.3f}) | {yv} | {m['overlap_source_A']:.3f}, "
                      f"{m['overlap_source_B']:.3f} | {m['conc_source']:.3f} / {m['conc_A']:.3f} / {m['conc_B']:.3f}")


if __name__ == "__main__":
    main()
