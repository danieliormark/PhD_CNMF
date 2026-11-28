# D1 robustness readings, D1-M2 re-read with the shared-start correction (owner 2026-11-28: "I approve the M2
# correction"; RL-435). From the saved d1_analysis.json (fit-pair agreements per unit), no fits: for J2_logdamp vs J2,
# J1_s065 vs J1, J2_s065 vs J2 — only pairs of fits with different seeds, arm labels swapped within seed pairs; Holm
# across the three pairs per approach and K (RL-411); "changed" = Holm p < 0.05 and drop ≥ 5 % (10 % reported); the
# flag "memberships changed at a candidate K" re-derived. The contrast J2_s065 vs J1_s065 does not share starts (kept).
# Usage (from fullscale_pipeline/m1): PYTHONPATH=. python -m fit.d1_robust_m2 fit/results/stage1/d1_analysis.json fit/results/stage1/d1_robust_m2.json
import json, sys
from fit import d1_analysis as A

PAIRS = (("J2_logdamp", "J2"), ("J1_s065", "J1"), ("J2_s065", "J2"))


def main(src, dst):
    d = json.load(open(src))
    units = {tuple(map(int, k.split("|"))): v for k, v in d["_units"].items()}
    out = {}
    for ap in (1, 2):
        rep = d[f"approach_{ap}"]; cand = rep["candidate_K"]; o = {"candidate_K": cand, "per_K": {}, "flags": {}}
        for K in map(int, rep["per_K"]):
            res = {f"{R} vs {Ar}": A.m2_test(units, ap, K, Ar, R) for R, Ar in PAIRS}
            ph = A.holm([v["p"] if v else None for v in res.values()])
            for (name, v), p in zip(res.items(), ph):
                if v:
                    v["p_holm"] = p
                    for mn in (A.M2_MIN, A.M2_REPORTED):
                        v[f"changed_at_{mn:g}"] = bool(p is not None and p < A.ALPHA and v["drop"] >= mn)
                        v[f"changed_uncorrected_at_{mn:g}"] = bool(v["p"] < A.ALPHA and v["drop"] >= mn)
            o["per_K"][str(K)] = {n: {k: v[k] for k in ("within", "cross", "drop", "size", "size_se", "p", "p_holm", "groups",
                                                         "changed_at_0.05", "changed_at_0.1", "changed_uncorrected_at_0.05",
                                                         "paired_seeds", "per_group_drop")} for n, v in res.items() if v}
        for R, Ar in PAIRS:
            n = f"{R} vs {Ar}"; old = rep["robustness_summary"].get(n, {})
            ch = {str(K): o["per_K"][str(K)][n]["changed_at_0.05"] for K in cand if n in o["per_K"][str(K)]}
            o["flags"][n] = {"memberships_changed_per_K": ch, "band_moved": old.get("band_moved"),
                             "to_owner": bool(old.get("band_moved") or any(ch.values())),
                             "memberships_changed_per_K_before_correction": old.get("memberships_changed_per_K")}
        out[f"approach_{ap}"] = o
    json.dump(out, open(dst, "w"), indent=1)
    for a, o in out.items():
        print("==", a, "candidate K", o["candidate_K"])
        for K, e in o["per_K"].items():
            for n, v in e.items():
                print(f"  K {K:>2} {n:18s} within {v['within']:.3f} cross {v['cross']:.3f} drop {v['drop']:+.3f} "
                      f"p {v['p']:.4f} p_holm {v['p_holm']:.4f} changed {v['changed_at_0.05']} (10 %: {v['changed_at_0.1']})")
        for n, f in o["flags"].items():
            print(f"  flag {n}: {f}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
