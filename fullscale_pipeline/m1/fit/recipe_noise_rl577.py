# RL-577 (saved real fits only, no new fits). Owner 2026-12-11: "why do we take only 1 fit of the planted world and take
# largest of 6 pairs scores? wouldn't it be more principled to run more planted worlds fits if needed to receive more
# precise estimates?" Approach 2, article×article -> article×affiliation. (a) Spread of the seesaw score at three
# community pairs split into seeds within a hold-out group and hold-out groups. (b) The largest pair score S under
# different recipes (number of fits whose per-pair median enters S): its centre and spread across replicate recipes.
# Output: fit/results/stage2/recipe_noise_rl577.log
import json, ast, numpy as np
from fit.existence_step_rl572 import comparisons
s = json.load(open('fit/results/stage2/community_link_readings.json'))
data = []
for u in s['units']:
    if str(u['approach']) == '2' and str(u['K']) == '4':
        r = u['rows']; r = ast.literal_eval(r) if isinstance(r, str) else r
        for o in r: data.append((u['group'], o['seed'], comparisons(o)))
rp = ('article_article', 'article_affiliation')
out = []
for cp in [(1, 2), (0, 1), (0, 3)]:
    v = {(g, sd): c[rp].get(cp, np.nan) for g, sd, c in data}
    G = sorted({g for g, _ in v})
    M = np.array([[v.get((g, sd), np.nan) for sd in range(1, 6)] for g in G])
    within = np.nanmean(np.nanvar(M, axis=1, ddof=1)); between = np.nanvar(np.nanmean(M, axis=1), ddof=1) - within / 5
    out.append(f"pair {cp}: mean {np.nanmean(M):+.4f}  sd seeds within group {np.sqrt(within):.4f}  sd between groups {np.sqrt(max(between, 0)):.4f}")
def S(fits):
    cps = {cp for c in fits for cp in c[rp]}
    return max(np.median([c[rp][cp] for c in fits if cp in c[rp]]) for cp in cps)
byg = {}
for g, sd, c in data: byg.setdefault(g, {})[sd] = c
r1 = [S([c]) for _, _, c in data]
r5 = [S(list(byg[g].values())) for g in sorted(byg)]
r10 = [S([byg[g][sd] for g in sorted(byg) if sd in byg[g]]) for sd in range(1, 6)]
out += [f"recipe 1 fit:                S median {np.median(r1):.4f} sd {np.std(r1):.4f} (50 replicates)",
        f"recipe 5 seeds x 1 group:    S median {np.median(r5):.4f} sd {np.std(r5):.4f} (10 replicates)",
        f"recipe 1 start x 10 groups:  S median {np.median(r10):.4f} sd {np.std(r10):.4f} (5 replicates)",
        f"recipe all 50 fits:          S {S([c for _, _, c in data]):.4f}"]
open('fit/results/stage2/recipe_noise_rl577.log', 'w').write("\n".join(out) + "\n"); print("\n".join(out))
