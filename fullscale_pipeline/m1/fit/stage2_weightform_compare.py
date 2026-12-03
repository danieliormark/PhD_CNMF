# Comparison of the membership-based stage-2 readings under the squared-size (main) and summed-size column weight
# (owner 2026-12-03, RL-478). Inputs: fit/results/stage2/weightform/ (run_all.sh) and the main-reading outputs in
# fit/results/stage2/. Every difference is summed − squared, paired by hold-out group, mean ± SE over the 10 groups;
# the seed-noise yardstick is fit/stage2_seed_yardstick.py.
# Usage (fullscale_pipeline/m1): python -m fit.stage2_weightform_compare > fit/results/stage2/weightform/compare.log
import json, math
from collections import defaultdict
import numpy as np

R = "fit/results/stage2/"
W = R + "weightform/"
import os, sys
ALIGNED = "--aligned" in sys.argv      # vetoes under the aligned numbering (the K protocol's reading, stage2_analysis)
SUF = "_aligned" if ALIGNED else ""
AGG = {st: f"/mnt/hum01-rds/Basov/p91688di/m1_fits/{st}/_aggregate{SUF}.json" for st in ("stage1", "stage2", "stage2_K4")}


def ms(x):
    x = np.array([v for v in x if v is not None], float)
    return {"mean": float(x.mean()), "se": float(x.std(ddof=1) / math.sqrt(len(x))) if len(x) > 1 else None, "n": len(x)}


def fmt(d):
    return f"{d['mean']:+.4f} ± {d['se']:.4f}" if d["se"] is not None else f"{d['mean']:+.4f}"


def paired(sq, su):
    """sq, su: {group: value}; returns squared mean, summed mean, paired difference."""
    gs = sorted(set(sq) & set(su))
    return {"squared": ms([sq[g] for g in gs]), "summed": ms([su[g] for g in gs]), "diff": ms([su[g] - sq[g] for g in gs])}


def yardstick(out):
    S = json.load(open(W + "seed_yardstick.json"))["summary"]
    out["yardstick"] = S
    print("\n## Table A. Membership difference: two seeds of one cell vs squared-vs-summed size of one fit")
    for c, v in S.items():
        print(c, " | ".join(f"{q}: seeds(sq) {fmt(v['seed_pairs_squared'][q])}, seeds(sum) {fmt(v['seed_pairs_summed'][q])}, forms {fmt(v['squared_vs_summed'][q])}"
                            for q in ("tv_mean", "main_changed_share", "comembership_corr")))


def vetoes(out):
    pre = "vetoes_aligned_" if ALIGNED else "vetoes_"
    sq = json.load(open(W + pre + "squared.json"))["per_group"]; su = json.load(open(W + pre + "summed.json"))["per_group"]
    key = lambda u: (u["approach"], u["K"], u["group"])
    SQ, SU = {key(u): u for u in sq}, {key(u): u for u in su}
    res = {}
    print("\n## Table B. Vetoes (fails over all fits of the cell) and Track A/B chance-adjusted stability")
    for (a, K) in sorted({(x, y) for x, y, _ in SQ}):
        ks = [k for k in SQ if k[:2] == (a, K)]
        r = {}
        for form, D in (("squared", SQ), ("summed", SU)):
            r[form] = {v: int(sum(sum(bool(x) for x in D[k][v] if x is not None) for k in ks))
                       for v in ("gate_fails", "ghost_fails", "alignment_fails")}
            r[form]["fits"] = int(sum(len(D[k]["seeds"]) for k in ks))
            r[form]["per_fit_reading"] = {v: int(sum(sum(bool(x) for x in D[k]["per_fit_reading"][v] if x is not None) for k in ks))
                                          for v in ("gate_fails", "ghost_fails", "alignment_fails")} if "per_fit_reading" in D[ks[0]] else None
        for t in ("A_adjusted", "B_adjusted"):
            r[t] = paired({k[2]: SQ[k]["stability"][t] for k in ks}, {k[2]: SU[k]["stability"][t] for k in ks})
        r["alignment_adjusted"] = paired({k[2]: float(np.mean([x["adjusted"] for x in SQ[k]["alignment"]])) for k in ks},
                                         {k[2]: float(np.mean([x["adjusted"] for x in SU[k]["alignment"]])) for k in ks})
        res[f"approach_{a}_K{K}"] = r
        print(f"approach {a} K {K}: fails squared {r['squared']} | summed {r['summed']} | Track A adj {fmt(r['A_adjusted']['squared'])} → "
              f"{fmt(r['A_adjusted']['summed'])} (diff {fmt(r['A_adjusted']['diff'])}) | Track B adj diff {fmt(r['B_adjusted']['diff'])} | "
              f"alignment adj {fmt(r['alignment_adjusted']['squared'])} diff {fmt(r['alignment_adjusted']['diff'])}")
    out["vetoes"] = res
    # validation: the squared re-run reproduces the stage-2 aggregation
    agg = {}
    for st, p in AGG.items():
        for ck, c in json.load(open(p)).items():
            if not isinstance(c, dict) or "cell" not in c or "per_K" not in c:
                continue
            cell = c["cell"] if isinstance(c["cell"], dict) else json.loads(ck)
            for K, x in c["per_K"].items():
                for gr in x["groups"]:
                    agg[(cell["approach"], cell["arm"].get("j"), float(cell["arm"].get("r", -1)), int(K), gr["group"])] = gr
    from .stage2_readings import stage2_cells, K_JSON
    d = json.load(open(K_JSON)); worst = 0.0; n = 0; same_fails = True
    for a, K, r, g, _ in stage2_cells():
        gr = agg.get((a, d[f"approach_{a}"]["J_star"], r, K, g))
        if gr is None:
            continue
        u = SQ[(a, K, g)]; n += 1
        worst = max(worst, abs(gr["stability"]["A_adjusted"] - u["stability"]["A_adjusted"]), abs(gr["stability"]["B_adjusted"] - u["stability"]["B_adjusted"]))
        same_fails &= all(gr[v] == u[v] for v in ("gate_fails", "ghost_fails", "alignment_fails"))
    out["veto_validation"] = {"groups_matched": n, "max_abs_diff_track_adjusted": worst, "fails_identical": bool(same_fails)}
    print("validation vs stage-2 aggregation:", out["veto_validation"])


def readings(out):
    sq = json.load(open(R + "stage2_readings.json")); su = json.load(open(W + "stage2_readings_summed.json"))
    res = {}
    print("\n## Table C. Community reproducibility (article memberships); within group and across groups")
    gm = lambda P, q: {(u["approach"], u["K"], u["group"]): float(np.mean([rw["repro_within"][q] for rw in u["rows"]])) for u in P["per_group"]}
    for q in ("excess_mean", "near_chance_share", "near_chance_mass"):
        A, B = gm(sq, q), gm(su, q)
        for (a, K) in sorted({k[:2] for k in A}):
            res.setdefault(f"approach_{a}_K{K}", {})[f"within_{q}"] = paired({k[2]: v for k, v in A.items() if k[:2] == (a, K)},
                                                                         {k[2]: v for k, v in B.items() if k[:2] == (a, K)})
    for q in ("excess_mean", "near_chance_share"):
        for c in sq["across_groups"]:
            A = {x["group"]: x[q] for x in sq["across_groups"][c]}; B = {x["group"]: x[q] for x in su["across_groups"][c]}
            res[c][f"across_{q}"] = paired(A, B)
    for c, v in res.items():
        print(c, " | ".join(f"{q}: {fmt(x['squared'])} → {fmt(x['summed'])} (diff {fmt(x['diff'])})" for q, x in v.items()))
    out["reproducibility"] = res


def nesting(out):
    sq = json.load(open(R + "stage2_k_readings.json"))["per_group"]; su = json.load(open(W + "stage2_k_readings_summed.json"))["per_group"]
    res = {}
    print("\n## Table D. Nesting (split vs rearrangement)")
    for a in (1, 2):
        A = {u["group"]: u for u in sq if u["approach"] == a}; B = {u["group"]: u for u in su if u["approach"] == a}
        for p in A[0]["nest"]:
            for fa in ("article", "child"):
                for q in ("nesting", "excess_over_replicate", "mixed_share"):
                    res.setdefault(f"approach_{a}_{p}", {})[f"{fa}_{q}"] = paired({g: A[g]["nest"][p][fa][q] for g in A}, {g: B[g]["nest"][p][fa][q] for g in B})
    for c, v in res.items():
        print(c, " | ".join(f"{q}: {fmt(x['squared'])} → {fmt(x['summed'])} (diff {fmt(x['diff'])})" for q, x in v.items() if "excess" in q or "mixed" in q))
    out["nesting"] = res


def abstracts(out):
    res = {}
    print("\n## Table E. Abstract check: level (Spearman text similarity vs co-membership) and excess of each K comparison")
    for a in (1, 2):
        sq = {u["group"]: u for u in json.load(open(W + f"abstract_similarity_A{a}_squared.json"))["per_group"]}
        su = {u["group"]: u for u in json.load(open(W + f"abstract_similarity_A{a}_summed.json"))["per_group"]}
        g0 = sq[min(sq)]
        for rd, rv in g0["readings"].items():
            for v in ("plain", "masked"):
                for K in rv[v]["level"]:
                    res[f"approach_{a}|{rd}|{v}|level_K{K}"] = paired({g: sq[g]["readings"][rd][v]["level"][K]["rho"] for g in sq},
                                                                      {g: su[g]["readings"][rd][v]["level"][K]["rho"] for g in su})
                for c in rv[v]["comparisons"]:
                    for q in ("increment", "excess"):
                        res[f"approach_{a}|{rd}|{v}|{c}|{q}"] = paired({g: sq[g]["readings"][rd][v]["comparisons"][c][q] for g in sq},
                                                                       {g: su[g]["readings"][rd][v]["comparisons"][c][q] for g in su})
    for k, x in res.items():
        if "|plain|" in k or "|masked|" in k:
            print(k, f"{fmt(x['squared'])} → {fmt(x['summed'])} (diff {fmt(x['diff'])})")
    out["abstracts"] = res
    # approach comparison of abstract agreement (RL-473–475)
    sq = json.load(open(R + "abstract_agreement_coauthor.json"))["summary"]; su = json.load(open(W + "abstract_agreement_coauthor_summed.json"))["summary"]
    res2 = {k: {"squared": sq[k], "summed": su[k]} for k in sq if k.endswith(("|all", "|partial_given_size", "|partial_given_all_three"))}
    print("\n## Table F. Abstract agreement, approach 2 − approach 1 (paired by group)")
    for k, x in res2.items():
        print(k, f"squared {x['squared']['diff']:+.4f} ± {x['squared']['se']:.4f} → summed {x['summed']['diff']:+.4f} ± {x['summed']['se']:.4f}")
    out["abstract_agreement"] = res2


def main():
    out = {}
    if ALIGNED:                                   # vetoes only (the other readings do not depend on the numbering)
        vetoes(out); json.dump(out, open(W + "compare_vetoes_aligned.json", "w"), indent=1)
        print("\nwritten", W + "compare_vetoes_aligned.json"); return
    for f in (yardstick, vetoes, readings, nesting, abstracts):
        f(out)
    json.dump(out, open(W + "compare.json", "w"), indent=1)
    print("\nwritten", W + "compare.json")


if __name__ == "__main__":
    main()
