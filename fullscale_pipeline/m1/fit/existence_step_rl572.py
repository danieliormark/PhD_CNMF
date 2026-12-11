# Existence step of the seesaw measurement (RL-572; owner 2026-12-11: "I approve the split into existence and location;
# compute the existence step"). Saved fits only (no new fits).
#
# Existence claim: the no-link description fails somewhere in the core matrices of an ordered relation pair
# (X_r1 -> X_r2, sharing a facet). Statistic: the largest pair score of the relation pair = max over the community pairs
# {k, l} of the seesaw score s = min(1 - beta_r1{k,l}, beta_r2{k,l} - 1).
#   real:   per comparison, the median over the real stage-2 K-4 fits (the decided real statistic, RL-528); then the
#           largest over the community pairs;
#   world:  per no-link world (one fit each), the largest single-fit score over the community pairs;
#   p = (1 + #{worlds with world statistic >= real statistic}) / (N + 1).
# The largest score does not depend on how communities are numbered, so no matching of communities is needed.
# Same with all comparisons of an approach at once (the top of the hierarchy: "a link somewhere in the model"; = RL-527's
# raw family-wise p for approach 2).
# Pairs: a community pair enters when its beta is finite in both matrices (attributed tie count >= 25, RL-511/512);
# real medians over the fits where it is finite; a world's maximum over its own finite pairs.
# No-link worlds: approach 2 = planted_offdiag, fitted truth, rho 0, production start, density 1 (50 worlds, saved
# scores in fit/results/planted_offdiag/community_link_readings.json); approach 1 = planted_bridges_a1, rho 0, no bridges
# (10 worlds; scores computed here from the saved fits with community_link_readings.unit_planted).
# RL-575 (owner 2026-12-11: "yes, raw primary with scaled beside, require S > 0"): beside the raw statistic, the scaled
# one — each community pair's scores divided onto its own no-link scale, (s - m_kl) / (q95_kl - m_kl), m_kl and q95_kl =
# median and 95th percentile of that comparison's scores over all no-link worlds (the same scale for real and worlds) —
# then the largest over the community pairs, p as above. Existence claim only if the real raw statistic S > 0; for the
# scaled form, the community pair supplying the scaled maximum must have a positive real score.
# Output: fit/results/stage2/existence_step_rl572.{json,log}.
import ast, glob, json, os
import numpy as np

RES = "fit/results"
FIT_ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits"


def comparisons(o):
    """{(r1, r2): {(k, l): s}} for one fit's readings."""
    out = {}
    K = int(o["K"])
    for r1, r2, _f in o["shared_pairs"]:
        B1, B2 = np.array(o["seesaw"][r1]["beta"], float), np.array(o["seesaw"][r2]["beta"], float)
        d = {}
        for k in range(K):
            for l in range(k + 1, K):
                if np.isfinite(B1[k, l]) and np.isfinite(B2[k, l]):
                    d[(k, l)] = float(min(1 - B1[k, l], B2[k, l] - 1))
        out[(r1, r2)] = d
    return out


def real_fits(approach):
    s = json.load(open(f"{RES}/stage2/community_link_readings.json"))
    rows = []
    for u in s["units"]:
        if str(u["approach"]) == str(approach) and str(u["K"]) == "4":
            r = u["rows"]
            rows += ast.literal_eval(r) if isinstance(r, str) else r
    return rows


def worlds_a2():
    d = json.load(open(f"{RES}/planted_offdiag/community_link_readings.json"))
    return [o for o in d["per_fit"] if o["world"].get("rho") == 0.0 and o["world"].get("truth") == "fitted"
            and o["world"].get("start") == "production" and float(o["world"].get("density", 1)) == 1.0]


def _unit(d):
    os.environ["M1_ALIGNED"] = "1"
    from fit.community_link_readings import unit_planted
    o = unit_planted(d)
    return {"seesaw": {r: {"beta": np.asarray(v["beta"], float).tolist()} for r, v in o["seesaw"].items()},
            "shared_pairs": o["shared_pairs"], "K": o["K"], "world": o["world"], "dir": d}


def worlds_a1():
    cache = f"{RES}/stage2/existence_step_rl572_a1_worlds.json"
    if os.path.exists(cache):
        return json.load(open(cache))
    dirs = []
    for sp in sorted(glob.glob(f"{FIT_ROOT}/planted_bridges_a1/*/spec.json")):
        w = json.load(open(sp))["job"]["world"]
        if float(w.get("rho", 0)) == 0.0 and not w.get("bridges"):
            dirs.append(os.path.dirname(sp))
    from multiprocessing import Pool
    with Pool(min(10, len(dirs))) as pool:
        out = pool.map(_unit, dirs, chunksize=1)
    json.dump(out, open(cache, "w"))
    return out


def analyse(approach, real_rows, worlds):
    R = [comparisons(o) for o in real_rows]
    W = [comparisons(o) for o in worlds]
    rel_pairs = sorted(R[0])
    res = {"approach": approach, "real_fits": len(R), "worlds": len(W), "relation_pairs": {}}
    real_all, world_all = [], [[] for _ in W]
    for rp in rel_pairs:
        cps = sorted({cp for c in R for cp in c[rp]})
        med = {}
        for cp in cps:
            v = [c[rp][cp] for c in R if cp in c[rp]]
            if v:
                med[cp] = (float(np.median(v)), len(v))
        if not med:
            continue
        top = max(med, key=lambda cp: med[cp][0])
        s_real = med[top][0]
        wmax = []
        for i, c in enumerate(W):
            v = list(c.get(rp, {}).values())
            if v:
                wmax.append(max(v)); world_all[i] += v
        wmax = np.array(wmax)
        real_all += [m for m, _ in med.values()]
        sc = {}                                           # scaled form (RL-575)
        for cp in med:
            v = np.array([c[rp][cp] for c in W if cp in c.get(rp, {})])
            if len(v) >= 10:
                m, q = float(np.median(v)), float(np.quantile(v, 0.95))
                if q > m:
                    sc[cp] = (m, q)
        sreal = {cp: (med[cp][0] - m) / (q - m) for cp, (m, q) in sc.items()}
        stop = max(sreal, key=sreal.get)
        wsc = np.array([max((c[rp][cp] - m) / (q - m) for cp, (m, q) in sc.items() if cp in c.get(rp, {}))
                        for c in W if any(cp in c.get(rp, {}) for cp in sc)])
        scaled = {"largest_pair": f"{stop[0]},{stop[1]}", "statistic_real": float(sreal[stop]),
                  "real_raw_score_at_that_pair": med[stop][0],
                  "world_statistic_median": float(np.median(wsc)), "world_statistic_q95": float(np.quantile(wsc, 0.95)),
                  "worlds_ge": int((wsc >= sreal[stop]).sum()), "p": float((1 + (wsc >= sreal[stop]).sum()) / (len(wsc) + 1)),
                  "claim_allowed": bool(med[stop][0] > 0)}
        res["relation_pairs"][f"{rp[0]} -> {rp[1]}"] = {
            "pairs_scored_real": len(med), "real_medians": {f"{k},{l}": m for (k, l), (m, n) in med.items()},
            "real_fits_per_pair": {f"{k},{l}": n for (k, l), (m, n) in med.items()},
            "largest_pair": f"{top[0]},{top[1]}", "statistic_real": s_real,
            "worlds_with_scores": int(len(wmax)), "world_statistic_median": float(np.median(wmax)),
            "world_statistic_q95": float(np.quantile(wmax, 0.95)), "world_statistic_max": float(wmax.max()),
            "worlds_ge": int((wmax >= s_real).sum()), "p": float((1 + (wmax >= s_real).sum()) / (len(wmax) + 1)),
            "claim_allowed": bool(s_real > 0), "scaled": scaled}
    gm = np.array([max(v) for v in world_all if v])
    sr = max(real_all)
    res["whole_model"] = {"statistic_real": float(sr), "world_statistic_median": float(np.median(gm)),
                          "world_statistic_q95": float(np.quantile(gm, 0.95)), "worlds_ge": int((gm >= sr).sum()),
                          "p": float((1 + (gm >= sr).sum()) / (len(gm) + 1)), "worlds": int(len(gm))}
    return res


def main():
    out = {"approach_2": analyse(2, real_fits(2), worlds_a2()),
           "approach_1": analyse(1, real_fits(1), worlds_a1())}
    json.dump(out, open(f"{RES}/stage2/existence_step_rl572.json", "w"), indent=1)
    lines = []
    for a, r in out.items():
        lines.append(f"{a}: {r['real_fits']} real fits, {r['worlds']} no-link worlds")
        for rp, x in r["relation_pairs"].items():
            lines.append(f"  {rp:44s} pairs {x['pairs_scored_real']}  largest {x['largest_pair']} real {x['statistic_real']:+.4f}"
                         f"  worlds median {x['world_statistic_median']:+.4f} q95 {x['world_statistic_q95']:+.4f} max {x['world_statistic_max']:+.4f}"
                         f"  >= {x['worlds_ge']}/{x['worlds_with_scores']}  p {x['p']:.3f}  S>0 {x['claim_allowed']}")
            y = x["scaled"]
            lines.append(f"  {'':44s} scaled: largest {y['largest_pair']} real {y['statistic_real']:+.2f} (raw {y['real_raw_score_at_that_pair']:+.4f})"
                         f"  worlds median {y['world_statistic_median']:+.2f} q95 {y['world_statistic_q95']:+.2f}  >= {y['worlds_ge']}  p {y['p']:.3f}  claim allowed {y['claim_allowed']}")
        w = r["whole_model"]
        lines.append(f"  WHOLE MODEL real {w['statistic_real']:+.4f} worlds median {w['world_statistic_median']:+.4f} "
                     f"q95 {w['world_statistic_q95']:+.4f} >= {w['worlds_ge']}/{w['worlds']} p {w['p']:.3f}")
    txt = "\n".join(lines)
    open(f"{RES}/stage2/existence_step_rl572.log", "w").write(txt + "\n")
    print(txt)


if __name__ == "__main__":
    main()
