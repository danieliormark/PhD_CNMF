# Stage-2 part 5 — approach 1 vs approach 2 PREVIEW (owner 2026-12-01: "I approve part 1 and part 5"; "yes, proceed with
# part 5"; RL-452/456). Not comparison 3a: no K₁/K₂ yet, no cross-fits, δ of 3a not fixed. Reading only.
# At every K both approaches fitted (J* = binary journals at each approach's own r*(K), 10 hold-out groups × 5 seeds):
#   semantic held-out existence score = within-class AP, mean of child×article and child×parent ("semantic-equal", as
#   D1-M1); gain = score − degree-only reference (tie weights). The child×article / child×parent hold-out cells are drawn
#   once and shared by both approaches (L2.5 Part 2), checked here (reference equal per group).
#   Δ_g = approach 2 − approach 1, group means over seeds; mean, SE, 95 % t-interval over the 10 groups; classes as L2.5
#   Part 4 for orientation with δ = 10 % of approach 1's semantic gain (the D1-M1 convention): approach 1 better / approach
#   2 better / equivalent / inconclusive. Per relation and semantic-equal value reported beside.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.stage2_approach_preview out.json
import os, sys, json, math
os.environ["M1_ALIGNED"] = "0"
import numpy as np
from collections import defaultdict
from . import stage2_analysis as S
from .aggregate import load_fit

T975 = 2.262                                     # t quantile, 9 degrees of freedom
REL = ("child_article", "parent_child")
rep = json.load(open("fit/results/stage2/stage2_analysis.json"))
dirs = [os.path.join(S.ROOT, "stage2"), os.path.join(S.ROOT, "stage1")]


def group_means(a, K, r):
    g = defaultdict(lambda: defaultdict(list))
    for d in S._matching_dirs(dirs, a, K, "J2", r):
        f = load_fit(d)
        if not f["result"]["converged"]:
            continue
        tp = f["measures"]["heldout_two_part"]; comb = f["measures"]["heldout_two_part_combined"]
        ref = float(np.mean([tp[x]["baseline_weights_ap_within_class"] for x in REL]))
        x = g[f["job"]["group"]]
        x["score"].append(comb["existence_semantic_equal"]); x["reference"].append(ref)
        x["gain"].append(comb["existence_semantic_equal"] - ref); x["value"].append(comb.get("value_semantic_equal"))
        for rr in REL:
            x[rr].append(tp[rr]["ap_within_class"] - tp[rr]["baseline_weights_ap_within_class"])
    return {gr: {k: float(np.mean(v)) for k, v in x.items()} for gr, x in g.items()}


def classify(m, lo, hi, delta):
    if lo > 0 and m >= delta:
        return "approach 2 better"
    if hi < 0 and m <= -delta:
        return "approach 1 better"
    if lo > -delta and hi < delta:
        return "equivalent"
    return "inconclusive"


out = {}
cur = {a: rep[f"approach_{a}"]["K_curve"] for a in (1, 2)}
for K in sorted(set(cur[1]) & set(cur[2]), key=int):
    r1, r2 = float(cur[1][K]["r"]), float(cur[2][K]["r"])
    g1, g2 = group_means(1, int(K), r1), group_means(2, int(K), r2)
    gs = sorted(set(g1) & set(g2))
    e = {"r": {"1": r1, "2": r2}, "groups": len(gs),
         "reference_max_abs_diff": max(abs(g1[g]["reference"] - g2[g]["reference"]) for g in gs)}
    for k in ("score", "gain", "value") + REL:
        d = np.array([g2[g][k] - g1[g][k] for g in gs]); m = float(d.mean()); se = float(d.std(ddof=1) / math.sqrt(len(d)))
        e[k] = {"approach_1": float(np.mean([g1[g][k] for g in gs])), "approach_2": float(np.mean([g2[g][k] for g in gs])),
                "diff": m, "se": se, "ci95": [m - T975 * se, m + T975 * se], "groups_2_higher": int((d > 0).sum())}
    delta = 0.1 * e["gain"]["approach_1"]
    e["delta"] = delta; e["class"] = classify(e["gain"]["diff"], *e["gain"]["ci95"], delta)
    out[K] = e
    print(f"K {K:>2} r {r1}/{r2} ref|Δ|max {e['reference_max_abs_diff']:.1e} gain 1 {e['gain']['approach_1']:.4f} 2 {e['gain']['approach_2']:.4f} "
          f"Δ {e['gain']['diff']:+.4f} [{e['gain']['ci95'][0]:+.4f}, {e['gain']['ci95'][1]:+.4f}] δ {delta:.4f} → {e['class']} "
          f"| CA Δ {e['child_article']['diff']:+.4f}±{e['child_article']['se']:.4f} CP Δ {e['parent_child']['diff']:+.4f}±{e['parent_child']['se']:.4f} "
          f"value Δ {e['value']['diff']:+.4f}±{e['value']['se']:.4f} groups2> {e['gain']['groups_2_higher']}/{len(gs)}")
json.dump(out, open(sys.argv[1], "w"), indent=1)
