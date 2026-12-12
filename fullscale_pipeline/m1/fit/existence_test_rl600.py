# Seesaw no-link yardstick, step 2: existence test — analysis (RL-600; owner 2026-12-12: "yes, co-primary S and S_Σ,
# write the script"). Saved fits only; worlds are regenerated (make_world) to compute β, once per (world, hold-out group)
# and shared by that unit's starts.
#
# Decided inputs (GLOSSARY terms 10, 31, 33, 36; RL-575, RL-584, RL-586, RL-590/600):
#   real side   : all 50 real pipeline-stage-2 K-4 fits of the approach (10 hold-out groups x seeds 1-5), β as stored in
#                 fit/results/stage2/community_link_readings.json (aligned numbering);
#   world side  : W2 worlds of stage degree_worlds_s2, M = 50 fits each (10 hold-out groups drawn inside the world x 5
#                 starts), β with each facet's fitted communities mapped to the world's truth (Hungarian on cosine of
#                 weighted membership columns), so one world's fits share one numbering;
#   statistics  : per community pair the median of s{k,l} over the recipe's fits, then
#                 S   = max_{k<l} med{k,l}                       (largest pair score, raw; co-primary)
#                 S_Σ = sum_{k<l} max(0, med{k,l})               (summed seesaw score; co-primary)
#                 S̃  = max_{k<l} (med{k,l} - μ_kl)/(q_kl - μ_kl) (scaled form, beside; μ, q over the worlds)
#                 S_dim = max_k sum_{l!=k} max(0, med{k,l})      (descriptive)
#   p           : (1 + #{worlds with statistic >= real}) / (N + 1), per ordered pair of relational matrices;
#   rule        : existence claim for an ordered pair of relational matrices if (S > 0 and p_S <= α/2) or
#                 (S_Σ tested and p_SΣ <= α/2); S_Σ is tested only if at least 5 worlds have S_Σ > 0 (RL-590 guard).
#                 α is open (point 2.6): the script reports p and applies the rule at --alpha (default 0.05).
# Approach 2: W2 worlds lose the article×article clustering (RL-597; transitivity 0.045 vs real 0.768), so its results are
# reported as "W2, without article×article clustering"; the projected-authorship worlds are to come.
#
# Usage (fullscale_pipeline/m1): python fit/existence_test_rl600.py OUT_PREFIX [--procs 20] [--approaches 1,2]
#   [--alpha 0.05] [--limit-units N]   ->  OUT_PREFIX.json, OUT_PREFIX.log; per-unit cache OUT_PREFIX_units/ (reruns skip
#   finished units, so the script can be rerun as fits finish).
import argparse, glob, json, os
from collections import defaultdict
from multiprocessing import Pool
import numpy as np

ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits"
STAGE = "degree_worlds_s2"
M_EXPECTED = 50
PAIRS = None  # set from K


def unit_betas(task):
    """One (approach, world seed, hold-out group): regenerate the world once, β of every converged fit."""
    key, dirs, cache = task
    if os.path.exists(cache):
        return json.load(open(cache))
    from scipy.optimize import linear_sum_assignment
    from fit import measures as M
    from fit.planted_offdiag import make_world
    from fit.community_link_readings import pair_blocks, shared_facet_pairs
    spec = json.load(open(dirs[0] + "/spec.json"))["job"]
    rds, Ut, Zt, info = make_world(spec["world"])
    out = {"key": key, "fits": []}
    for d in dirs:
        res = json.load(open(d + "/result.json"))
        if not res.get("converged", False):
            out["fits"].append({"dir": d, "converged": False}); continue
        w2 = json.load(open(d + "/spec.json"))["job"]["world"]
        assert w2 == spec["world"], ("fits of one unit must share the world spec", d)
        z = np.load(d + "/UZ.npz")
        U = {k[3:]: z[k].astype(np.float64) for k in z.files if k.startswith("U__")}
        Z = {k[3:]: z[k].astype(np.float64) for k in z.files if k.startswith("Z__")}
        rel = {r: tuple(v) for r, v in res["relations"].items()}
        WM = M.weighted_memberships(U, Z, rel); WT = M.weighted_memberships(Ut, Zt, rel)
        maps = {}
        for f in WM:
            A = WM[f]["Y"]; B = WT[f]["Y"]
            A = A / np.maximum(np.linalg.norm(A, axis=0, keepdims=True), 1e-300)
            B = B / np.maximum(np.linalg.norm(B, axis=0, keepdims=True), 1e-300)
            r, c = linear_sum_assignment(-(A.T @ B)); m = np.empty(len(r), int); m[r] = c; maps[f] = m
        P = {f: WM[f]["P"] for f in WM}
        see = {rd.name: {"beta": pair_blocks(U, Z, rd, P[rd.row_facet], P[rd.col_facet],
                                             maps[rd.row_facet], maps[rd.col_facet])["beta"]} for rd in rds}
        out["fits"].append({"dir": d, "converged": True, "seed": spec_seed(d), "seesaw": see,
                            "shared_pairs": shared_facet_pairs(rds), "K": int(next(iter(P.values())).shape[1])})
    json.dump(out, open(cache, "w"))
    return out


def spec_seed(d):
    return int(json.load(open(d + "/spec.json"))["job"]["seed"])


def comparisons(o):
    from fit.existence_step_rl572 import comparisons as c
    return c(o)


def stats_from(comps, K):
    """comps: list of {(r1, r2): {(k, l): s}} over one recipe's fits -> {(r1, r2): dict of statistics and medians}."""
    pairs = [(k, l) for k in range(K) for l in range(k + 1, K)]
    out = {}
    for rp in sorted({rp for c in comps for rp in c}):
        med = {}
        for p in pairs:
            v = [c[rp][p] for c in comps if rp in c and p in c[rp]]
            if len(v) >= max(1, len(comps) // 2):      # a pair enters only if β exists in at least half of the fits
                med[p] = float(np.median(v))
        if not med:
            continue
        pos = {p: max(0.0, m) for p, m in med.items()}
        sk = [sum(v for p, v in pos.items() if k in p) for k in range(K)]
        out[rp] = {"med": med, "S": max(med.values()), "S_pair": max(med, key=med.get), "S_sum": sum(pos.values()),
                   "S_dim": max(sk), "S_dim_k": int(np.argmax(sk)), "n_fits": len(comps)}
    return out


def pval(real, worlds):
    w = np.asarray(worlds, float)
    return float((1 + np.sum(w >= real)) / (len(w) + 1))


def main():
    from fit.degree_worlds_s1_readings import real_rows
    ap_ = argparse.ArgumentParser()
    ap_.add_argument("out"); ap_.add_argument("--procs", type=int, default=20)
    ap_.add_argument("--approaches", default="1,2"); ap_.add_argument("--alpha", type=float, default=0.05)
    ap_.add_argument("--limit-units", type=int, default=0); ap_.add_argument("--root", default=ROOT)
    a = ap_.parse_args()
    cache_dir = a.out + "_units"; os.makedirs(cache_dir, exist_ok=True)
    aps = [int(x) for x in a.approaches.split(",")]
    # ---- collect fits: (approach, world seed, hold-out group) -> dirs
    units = defaultdict(list); n_missing = 0
    for d in sorted(glob.glob(f"{a.root}/{STAGE}/*")):
        if not os.path.exists(d + "/UZ.npz") or not os.path.exists(d + "/result.json"):
            n_missing += 1; continue
        job = json.load(open(d + "/spec.json"))["job"]
        if int(job["approach"]) not in aps:
            continue
        w = job["world"]
        units[(int(job["approach"]), int(w["world_seed"]), int(w["holdout_group"]))].append(d)
    keys = sorted(units)
    if a.limit_units:
        keys = keys[:a.limit_units]
    tasks = [(list(k), units[k], f"{cache_dir}/a{k[0]}_w{k[1]}_g{k[2]}.json") for k in keys]
    with Pool(a.procs) as pool:
        U = pool.map(unit_betas, tasks, chunksize=1)
    # ---- per world: comparisons of all its converged fits
    worlds = defaultdict(list); nconv = defaultdict(int); nall = defaultdict(int)
    for u in U:
        ap, ws, g = u["key"]
        for f in u["fits"]:
            nall[(ap, ws)] += 1
            if f["converged"]:
                nconv[(ap, ws)] += 1; worlds[(ap, ws)].append(comparisons(f))
    res = {"alpha": a.alpha, "approaches": {}}
    lines = [f"Seesaw no-link yardstick, step 2: existence test — fit dirs without outputs yet: {n_missing}; alpha {a.alpha} "
             f"(open, point 2.6); each co-primary statistic at alpha/2 = {a.alpha / 2:.3f}"]
    for ap in aps:
        rr = real_rows(ap)
        K = int(rr[0]["K"])
        real = stats_from([comparisons(o) for o in rr], K)
        W = {ws: stats_from(c, K) for (ap2, ws), c in worlds.items() if ap2 == ap}
        wl = sorted(W)
        incomplete = {ws: (nconv[(ap, ws)], nall[(ap, ws)]) for ws in wl if nconv[(ap, ws)] < M_EXPECTED}
        name = {1: "author-facet approach (approach 1)",
                2: "article×article approach (approach 2) — W2 worlds WITHOUT article×article clustering (RL-597)"}[ap]
        lines += ["", f"===== {name} =====", f"real fits {len(rr)}; worlds {len(wl)} ({wl[:3]}...{wl[-3:]}); "
                  f"worlds with fewer than {M_EXPECTED} converged fits: {incomplete if incomplete else 'none'}; "
                  f"p floor 1/(N+1) = {1 / (len(wl) + 1):.3f}"]
        lines.append("Table: per ordered pair of relational matrices — real S [pair] | worlds median S, q95 | p_S || real S_Σ | "
                     "worlds with S_Σ>0 | p_SΣ (tested?) || S̃ real, worlds q95 || S_dim real [k] || claim")
        res["approaches"][ap] = {}
        for rp in sorted(real):
            r = real[rp]; ww = [W[ws][rp] for ws in wl if rp in W[ws]]
            if len(ww) < 2:
                continue
            Sw = [x["S"] for x in ww]; SSw = [x["S_sum"] for x in ww]
            pS = pval(r["S"], Sw); pSS = pval(r["S_sum"], SSw)
            n_pos = int(np.sum(np.array(SSw) > 0)); tested = n_pos >= 5
            # scaled form: μ_kl, q_kl over the worlds' per-pair medians
            mu = {p: np.median([x["med"][p] for x in ww if p in x["med"]]) for p in r["med"]}
            qq = {p: np.quantile([x["med"][p] for x in ww if p in x["med"]], .95) for p in r["med"]}
            def scaled(med):
                v = {p: (m - mu[p]) / (qq[p] - mu[p]) for p, m in med.items() if p in mu and qq[p] > mu[p]}
                return (max(v.values()), max(v, key=v.get)) if v else (np.nan, None)
            st_real, st_pair = scaled(r["med"]); st_w = [scaled(x["med"])[0] for x in ww]
            claim_S = r["S"] > 0 and pS <= a.alpha / 2
            claim_SS = tested and r["S_sum"] > 0 and pSS <= a.alpha / 2
            claim = "EXISTENCE (" + "+".join(n for n, c in (("S", claim_S), ("S_Σ", claim_SS)) if c) + ")" \
                if (claim_S or claim_SS) else "no claim"
            res["approaches"][ap][f"{rp[0]} -> {rp[1]}"] = {
                "real": {k: (v if k != "med" else {f"{p[0]}{p[1]}": m for p, m in v.items()}) for k, v in r.items()
                         if k not in ("S_pair",)} | {"S_pair": list(r["S_pair"])},
                "worlds_S": Sw, "worlds_S_sum": SSw, "worlds_S_scaled": st_w, "p_S": pS, "p_S_sum": pSS,
                "S_sum_tested": tested, "worlds_S_sum_pos": n_pos, "S_scaled_real": st_real,
                "S_scaled_pair": list(st_pair) if st_pair else None, "claim": claim,
                "profile_scaled": {f"{p[0]}{p[1]}": (r["med"][p] - mu[p]) / (qq[p] - mu[p]) for p in r["med"]
                                   if p in mu and qq[p] > mu[p]}}
            lines.append(f"  {rp[0] + ' -> ' + rp[1]:42s} S {r['S']:+.3f} [{r['S_pair'][0]}{r['S_pair'][1]}] | "
                         f"{np.median(Sw):+.3f}, {np.quantile(Sw, .95):+.3f} | p {pS:.3f} || S_Σ {r['S_sum']:.3f} | "
                         f"{n_pos}/{len(ww)} | p {pSS:.3f} ({'tested' if tested else 'not tested'}) || "
                         f"S̃ {st_real:+.2f} vs {np.nanquantile(st_w, .95):+.2f} || S_dim {r['S_dim']:.3f} [{r['S_dim_k']}] || {claim}")
    json.dump(res, open(a.out + ".json", "w"), indent=1, default=float)
    open(a.out + ".log", "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
