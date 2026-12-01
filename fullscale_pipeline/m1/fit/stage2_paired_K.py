# Stage 2 reading (owner 2026-12-01: "under both approaches K=6 is the best?"; RL-453): existence of the best K minus each K,
# paired by hold-out group (same groups at every K within an approach), J* at each K's r*. Reading only; the band rule
# (one unpaired SE of the best K) is decided and unchanged. Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.stage2_paired_K out.json
import os, json, math, sys
os.environ["M1_ALIGNED"] = "0"
import numpy as np
from collections import defaultdict
from . import stage2_analysis as S
from .aggregate import load_fit
rep = json.load(open("fit/results/stage2/stage2_analysis.json"))
dirs = [os.path.join(S.ROOT, "stage2"), os.path.join(S.ROOT, "stage1")]
out = {}
for a in (1, 2):
    curve = rep[f"approach_{a}"]["K_curve"]
    per = {}
    for K, c in curve.items():
        g = defaultdict(list)
        for d in S._matching_dirs(dirs, a, int(K), "J2", float(c["r"])):
            f = load_fit(d)
            if f["result"]["converged"]:
                g[f["job"]["group"]].append(f["measures"]["heldout_two_part_combined"]["existence"])
        per[int(K)] = {k: float(np.mean(v)) for k, v in g.items()}
    best = rep[f"approach_{a}"]["K_protocol_B1"]["best"]
    res = {}
    for K, gm in sorted(per.items()):
        gs = sorted(set(gm) & set(per[best]))
        d = np.array([per[best][x] - gm[x] for x in gs])
        res[K] = {"mean_existence": float(np.mean(list(gm.values()))), "best_minus_K": float(d.mean()),
                  "paired_se": float(d.std(ddof=1) / math.sqrt(len(d))) if K != best else 0.0,
                  "groups_K_below_best": int((d > 0).sum()), "n_groups": len(d)}
    out[a] = {"best": best, "per_K": res}
    for K, v in res.items():
        z = v["best_minus_K"] / v["paired_se"] if v["paired_se"] else float("nan")
        print(a, K, f"{v['mean_existence']:.4f} best−K {v['best_minus_K']:+.4f} ± {v['paired_se']:.4f} ({z:+.1f} SE) groups lower {v['groups_K_below_best']}/{v['n_groups']}")
json.dump(out, open(sys.argv[1], "w"), indent=1)
