# RL-619 (2026-12-12): owner approved "the check you proposed in 2" — why approach 2's semantic prediction drops more
# than approach 1's when the social pull share rises from W1 to 0.65. Reads only the saved stage-3 K-4 analysis
# (fit/results/stage3/stage3_analysis_K4.json, _units_within); no fits, no factor loading.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/weighting_sensitivity_check_rl619.py
# Two readings, per approach, with and without journal ties (J2 → J2_s065, J1 → J1_s065):
#  (1) captured share c_r of every relational matrix (c_r = 1 − L_r(fit)/L_r(degree-only)), realised share s_r and
#      pull share p_r: 0.65 − W1, mean ± SE over hold-out groups (group mean over seeds first);
#  (2) per-facet membership drop D_f = (within − cross)/within of chance-adjusted Track A, on covered entities, with
#      the stage-3 C6 permutation test (d1_analysis.m2_test, paired seeds, 9,999 within-group label shuffles).
import json, math, sys
import numpy as np
sys.path.insert(0, "/mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1")
from fit import d1_analysis as A

SRC = "fit/results/stage3/stage3_analysis_K4.json"
OUT = "fit/results/stage3/weighting_sensitivity_check_rl619"
K = 4
PAIRS = (("J2", "J2_s065"), ("J1", "J1_s065"))


def mse(v):
    v = np.asarray([x for x in v if x is not None and np.isfinite(x)], float)
    return {"mean": float(v.mean()), "se": float(v.std(ddof=1) / math.sqrt(len(v))) if len(v) > 1 else None, "groups": int(len(v))}


def group_mean(units, a, arm, fn):
    out = {}
    for (ap, k, g), u in units.items():
        if ap != a or k != K:
            continue
        v = [fn(x) for x in u["fits"].values() if x["arm"] == arm]
        v = [x for x in v if x is not None]
        if v:
            out[g] = float(np.mean(v))
    return out


def shares(units, a, R, X):
    rels = sorted({r for (ap, k, _), u in units.items() if ap == a for x in u["fits"].values() if x["arm"] in (R, X)
                   for r in x["m3"]["c"]})
    out = {}
    for r in rels:
        e = {}
        for q in ("c", "s", "p"):
            gr = group_mean(units, a, R, lambda x: x["m3"][q].get(r))
            gx = group_mean(units, a, X, lambda x: x["m3"][q].get(r))
            G = sorted(set(gr) & set(gx))
            if len(G) < 2:
                continue
            ref = float(np.mean([gr[g] for g in G]))
            d = mse([gx[g] - gr[g] for g in G])
            e[q] = {"W1": ref, "s065": float(np.mean([gx[g] for g in G])), "diff": d["mean"], "se": d["se"],
                    "relative": d["mean"] / ref if ref else None}
        out[r] = e
    return out


def facet_drops(units, a, R, X):
    facets = set()
    for (ap, k, _), u in units.items():
        if ap == a and A._fam(R, X) in u["fam"]:
            facets |= set(u["fam"][A._fam(R, X)]["common_facets"])
    meas = ["A_article"] + [f"A_{f}" for f in sorted(facets) if f != "article"] + ["A_model"]
    r = A.m2_test(units, a, K, R, X, measures=tuple(meas), paired_seeds=True)
    if not r:
        return None
    out = {"A_article": {k: r[k] for k in ("within", "cross", "size", "size_se", "drop", "p", "groups")}}
    for m, v in r["reported"].items():
        out[m] = {k: v[k] for k in ("within", "cross", "size", "size_se", "drop", "p", "groups")}
    return out


def main():
    d = json.load(open(SRC))
    units = {}
    for key, u in d["_units_within"].items():
        a, k, g = (int(x) for x in key.split("|"))
        units[(a, k, g)] = u
    out = {}
    for a in (1, 2):
        out[a] = {}
        for R, X in PAIRS:
            out[a][f"{X} vs {R}"] = {"shares": shares(units, a, R, X), "facet_drop": facet_drops(units, a, R, X)}
    json.dump(out, open(OUT + ".json", "w"), indent=1)
    lines = []
    for a in (1, 2):
        for name, e in out[a].items():
            lines.append(f"\n=== approach {a}: {name}")
            lines.append(f"{'relation':22s} {'c W1':>7s} {'c 0.65':>7s} {'Δc':>8s} {'SE':>7s} {'Δc/c':>7s} | {'s W1':>6s} {'s .65':>6s} | {'p W1':>6s} {'p .65':>6s}")
            for r, v in e["shares"].items():
                c, s, p = v.get("c"), v.get("s"), v.get("p")
                lines.append(f"{r:22s} {c['W1']:7.4f} {c['s065']:7.4f} {c['diff']:+8.4f} {c['se']:7.4f} {c['relative']:+7.1%} | "
                             f"{s['W1']:6.3f} {s['s065']:6.3f} | {p['W1']:6.3f} {p['s065']:6.3f}")
            lines.append(f"{'facet':16s} {'within':>7s} {'cross':>7s} {'drop D':>7s} {'size SE':>8s} {'p':>7s}")
            for m, v in (e["facet_drop"] or {}).items():
                lines.append(f"{m:16s} {v['within']:7.3f} {v['cross']:7.3f} {v['drop']:7.1%} {v['size_se']:8.4f} {v['p']:7.4f}")
    txt = "\n".join(lines)
    open(OUT + ".log", "w").write(txt + "\n")
    print(txt)


if __name__ == "__main__":
    main()
