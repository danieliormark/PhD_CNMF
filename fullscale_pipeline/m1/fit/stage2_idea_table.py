# Stage-2 part 4 (owner 2026-12-01: "yes, proceed with part 4"; RL-455): idea coherence across the candidate K from
# stage2_analysis.json (J* at each K's r*): per K mean ± SE over hold-out groups (seed means), seed SD, and the paired
# difference from the band's lowest K (same hold-out groups at every K). Adds the relative excess = excess ÷ all-pairs mean
# co-membership (the all-pairs mean falls with K, so the absolute excess is not comparable across K). Reading only.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.stage2_idea_table fit/results/stage2/stage2_analysis.json out.json
import sys, json, math
import numpy as np

KEYS = ("idea_corr_w", "idea_spearman_cos_size", "idea_excess", "relative_excess")
rep = json.load(open(sys.argv[1])); out = {}
for a in (1, 2):
    o = rep[f"approach_{a}"]; rs = {c["K"]: c["r"] for c in o["candidates"]}; gm = {}
    for K, v in o["idea_coherence"].items():
        rows = v["per_fit"]
        for x in rows:
            x["relative_excess"] = x["idea_excess"] / x["co_membership_mean"]
        gs = sorted({x["group"] for x in rows})
        gm[int(K)] = {k: {g: float(np.mean([x[k] for x in rows if x["group"] == g])) for g in gs} for k in KEYS}
        gm[int(K)]["_seed_sd"] = {k: float(np.mean([np.std([x[k] for x in rows if x["group"] == g], ddof=1) for g in gs])) for k in KEYS}
        gm[int(K)]["_all_pairs_co_membership"] = float(np.mean([x["co_membership_mean"] for x in rows]))
    ref = min(gm); res = {}
    for K in sorted(gm):
        e = {"r": rs[K], "all_pairs_co_membership": gm[K]["_all_pairs_co_membership"]}
        for k in KEYS:
            v = np.array(list(gm[K][k].values())); d = np.array([gm[K][k][g] - gm[ref][k][g] for g in gm[K][k]])
            base = float(np.mean(list(gm[ref][k].values())))
            e[k] = {"mean": float(v.mean()), "se": float(v.std(ddof=1) / math.sqrt(len(v))), "seed_sd": gm[K]["_seed_sd"][k],
                    "diff_from_lowest_K": float(d.mean()), "diff_pct": 100 * float(d.mean()) / base,
                    "diff_se": float(d.std(ddof=1) / math.sqrt(len(d))) if K != ref else 0.0}
        res[K] = e
    out[f"approach_{a}"] = {"lowest_K": ref, "per_K": res}
json.dump(out, open(sys.argv[2], "w"), indent=1)
