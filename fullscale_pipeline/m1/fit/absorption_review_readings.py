# Readings for the external review of the community-link absorption reading (ticket 107; review = repository-root file
# "triangulation on community link absorption"; assessment RL-510; owner 2026-12-06: "I approve tests a-f as well as
# g-h"; RL-511/512). Reads the outputs of fit/community_link_readings.py (no fits) and writes one JSON + log.
#
# (a) seesaw score s = min(1 - beta_r, beta_r' - 1) with beta in two forms: "abs" = pair-attributed reconstructed /
#     data tie weight over the loss cells (RL-512, primary) and "share" = RL-504 ratio of shares; |s_abs - s_share|.
#     No-link yardstick per truth: pooled 95th percentile of all no-link scores (bootstrap over worlds, 2,000 resamples,
#     90 % range), per ordered relation pair, and family-wise: 95th percentile over worlds of each world's largest score
#     (meaningful only with many worlds; (g) adds them).
# (c) the same with attribution by row-normalised loadings ("rownorm") instead of membership shares.
# (d) planted detection: share of planted-pair scores (carrier -> each relation sharing a facet with it) above the
#     no-link yardstick, per carrier x relation read x rho, with a Wilson 95 % interval (scores treated as independent)
#     and a bootstrap-over-worlds 95 % interval (scores of one world kept together); the same for the other pairs; and
#     split by what happened to the community link in the fit: "kept_in_core" = core recovery >= 0.5 (recovery = fitted
#     off-diagonal share of the carrier's reconstructed tie weight / planted share, fit/results/planted_offdiag/readings.json,
#     RL-503); else "community_lost" = smallest matched cosine < LOST_COSINE; else "absorbed_communities_kept".
# Real fits: per approach and ordered relation pair, share of scores above the fitted-truth yardstick and the largest
# score (approach 1 has no planted calibration; the approach-2 yardstick is read beside it, as in RL-504).
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.absorption_review_readings
import json, math
from collections import defaultdict
import numpy as np

RES = "fit/results"
PLANTED = {"weighted": f"{RES}/planted_offdiag/community_link_readings.json",
           "rownorm": f"{RES}/planted_offdiag/community_link_readings_rownorm.json"}
REAL = {"weighted": f"{RES}/stage2/community_link_readings.json",
        "rownorm": f"{RES}/stage2/community_link_readings_rownorm.json"}
RECOVERY = f"{RES}/planted_offdiag/readings.json"
OUT = f"{RES}/planted_offdiag/absorption_review_readings"
PLANTED_PAIRS = {(0, 1), (2, 3)}
LOST_COSINE = 0.5       # a planted community counts as lost when the fit's smallest matched cosine (fitted vs planted
                        # weighted membership columns) is below this; no-link worlds: 0.72-0.76 (RL-503)
FORMS = {"abs": "beta", "share": "beta_share"}


def scores(o, key):
    """[(r, r', k, l, s)] for every ordered relation pair sharing a facet and community pair with finite betas."""
    out = []
    K = o["K"]
    for r, r2, _f in o["shared_pairs"]:
        B1, B2 = np.array(o["seesaw"][r][key], float), np.array(o["seesaw"][r2][key], float)
        for k in range(K):
            for l in range(k + 1, K):
                if np.isfinite(B1[k, l]) and np.isfinite(B2[k, l]):
                    out.append((r, r2, k, l, float(min(1 - B1[k, l], B2[k, l] - 1))))
    return out


def wilson(x, n, z=1.96):
    if n == 0:
        return None
    p = x / n; c = (p + z * z / (2 * n)) / (1 + z * z / n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return [max(0.0, c - h), min(1.0, c + h)]


def boot_rate(per_world, thr, B=2000, seed=0):
    """per_world: list of score lists (one per world); 95 % bootstrap-over-worlds interval of the exceedance share."""
    rng = np.random.default_rng(seed); n = len(per_world)
    if n < 2:
        return None
    vals = []
    for _ in range(B):
        idx = rng.integers(0, n, n)
        s = np.concatenate([per_world[i] for i in idx]) if any(len(per_world[i]) for i in idx) else np.zeros(0)
        if len(s):
            vals.append(float((s > thr).mean()))
    return [float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))]


def yardstick(nolink, key, B=2000, seed=0):
    per_world = [np.array([s[4] for s in scores(o, key)]) for o in nolink]
    allsc = np.concatenate(per_world)
    rng = np.random.default_rng(seed); n = len(per_world)
    bs = [float(np.percentile(np.concatenate([per_world[i] for i in rng.integers(0, n, n)]), 95)) for _ in range(B)]
    per_rr = defaultdict(list)
    for o in nolink:
        for r, r2, k, l, s in scores(o, key):
            per_rr[f"{r}->{r2}"].append(s)
    return {"worlds": n, "scores": int(len(allsc)), "q95": float(np.percentile(allsc, 95)),
            "q95_boot90": [float(np.percentile(bs, 5)), float(np.percentile(bs, 95))],
            "positive_share": float((allsc > 0).mean()), "median": float(np.median(allsc)),
            "per_relation_pair_q95": {k: {"q95": float(np.percentile(v, 95)), "n": len(v)} for k, v in sorted(per_rr.items())},
            "familywise_q95_of_world_max": float(np.percentile([w.max() for w in per_world], 95)),
            "world_max": sorted(float(w.max()) for w in per_world)}


def planted_rates(rows, key, thr, recovery):
    by = defaultdict(list)
    for o in rows:
        w = o["world"]
        if w["rho"] > 0:
            by[(w["link_relation"], w["rho"])].append(o)
    out = {}
    for (lr, rho), os_ in sorted(by.items()):
        reads = sorted({r2 for o in os_ for r, r2, _ in o["shared_pairs"] if r == lr})
        for r2 in reads:
            pw_pl, pw_ot, rec_pl = [], [], defaultdict(list)
            for o in os_:
                sc = [s for s in scores(o, key) if s[0] == lr and s[1] == r2]
                pl = np.array([s[4] for s in sc if (s[2], s[3]) in PLANTED_PAIRS])
                ot = np.array([s[4] for s in sc if (s[2], s[3]) not in PLANTED_PAIRS])
                pw_pl.append(pl); pw_ot.append(ot)
                rc = recovery.get(o["dir"], {}).get(lr); mc = recovery.get(o["dir"], {}).get("_min_cosine")
                if rc is not None:
                    cls = "kept_in_core" if rc >= 0.5 else ("community_lost" if mc is not None and mc < LOST_COSINE
                                                            else "absorbed_communities_kept")
                    rec_pl[cls].append(pl)
            pl_all = np.concatenate(pw_pl); ot_all = np.concatenate(pw_ot)
            xp, np_ = int((pl_all > thr).sum()), len(pl_all); xo, no = int((ot_all > thr).sum()), len(ot_all)
            rv = [recovery.get(o["dir"], {}).get(lr) for o in os_]; cv = [recovery.get(o["dir"], {}).get("_min_cosine") for o in os_]
            cell = {"worlds": len(os_),
                    "recovery_mean": float(np.mean([x for x in rv if x is not None])) if any(x is not None for x in rv) else None,
                    "min_cosine_per_world": [None if x is None else round(float(x), 3) for x in cv],
                    "planted": {"above": xp, "n": np_, "rate": xp / np_ if np_ else None, "wilson95": wilson(xp, np_),
                                "boot_worlds95": boot_rate(pw_pl, thr)},
                    "other": {"above": xo, "n": no, "rate": xo / no if no else None, "wilson95": wilson(xo, no),
                              "boot_worlds95": boot_rate(pw_ot, thr)},
                    "by_recovery": {}}
            for cls, lst in rec_pl.items():
                a = np.concatenate(lst) if lst else np.zeros(0)
                x = int((a > thr).sum())
                cell["by_recovery"][cls] = {"fits": len(lst), "above": x, "n": len(a), "rate": x / len(a) if len(a) else None,
                                            "wilson95": wilson(x, len(a))}
            out[f"{lr}->{r2}|{rho}"] = cell
    return out


def recovery_map():
    d = json.load(open(RECOVERY))
    out = {}
    for o in d["per_fit"]:
        out[o["dir"]] = {r: (x["offdiag_share_fit"] / x["offdiag_share_planted"] if x["offdiag_share_planted"] > 0 else None)
                         for r, x in o["relations"].items()}
        out[o["dir"]]["_min_cosine"] = o.get("min_cosine")
    return out


def real_exceedance(path, key, thr):
    d = json.load(open(path))
    out = {}
    for a in sorted({u["approach"] for u in d["units"]}):
        rows = [x for u in d["units"] if u["approach"] == a for x in u["rows"]]
        per = defaultdict(list); fitmax = []
        for x in rows:
            sc = scores(x, key)
            fitmax.append(max(s[4] for s in sc))
            for r, r2, k, l, s in sc:
                per[f"{r}->{r2}"].append((s, k, l))
        rr = {}
        for k_, v in sorted(per.items()):
            s = np.array([t[0] for t in v]); above = [t for t in v if t[0] > thr]
            pairs = defaultdict(int)
            for t in above:
                pairs[f"{t[1]},{t[2]}"] += 1
            rr[k_] = {"n": len(s), "above": len(above), "share_above": float((s > thr).mean()), "max": float(s.max()),
                      "above_by_pair": dict(pairs)}
        out[f"approach_{a}"] = {"fits": len(rows), "fit_max_q50_q90_q100": [float(np.percentile(fitmax, q)) for q in (50, 90, 100)],
                                "relation_pairs": rr}
    return out


def delta_s(rows):
    """Largest |s_abs - s_share| over all scores of the given fits."""
    m = 0.0
    for o in rows:
        a = {(s[0], s[1], s[2], s[3]): s[4] for s in scores(o, "beta")}
        b = {(s[0], s[1], s[2], s[3]): s[4] for s in scores(o, "beta_share")}
        for k in a.keys() & b.keys():
            m = max(m, abs(a[k] - b[k]))
    return m


def main():
    rec = recovery_map()
    R = {"note": "RL-512; yardstick and rates per attribution (weighted / rownorm) and beta form (abs / share)"}
    log = []
    for att in ("weighted", "rownorm"):
        P = json.load(open(PLANTED[att]))["per_fit"]
        Rr = json.load(open(REAL[att]))
        real_rows = [x for u in Rr["units"] for x in u["rows"]]
        R[att] = {"delta_s_max": {"planted": delta_s(P), "real": delta_s(real_rows)}, "pair_ties_min": {}, "dropped": {}}
        for nm, rows in (("planted", P), ("real", real_rows)):
            n_min = min(min(v for row in o["seesaw"][r]["pair_tie_count"] for v in row if v > 0)
                        for o in rows for r in o["seesaw"])
            n_drop = sum(int(np.sum(np.isnan(np.array(o["seesaw"][r]["beta"], float))) - len(o["seesaw"][r]["beta"]))
                         for o in rows for r in o["seesaw"]) // 2
            R[att]["pair_ties_min"][nm] = float(n_min); R[att]["dropped"][nm] = int(n_drop)
        for form, key in FORMS.items():
            c = {}
            for truth in ("fitted", "synthetic"):
                rows = [o for o in P if o["world"]["truth"] == truth and o["world"].get("lambda_child") != 0]
                nolink = [o for o in rows if o["world"]["rho"] == 0]
                Y = yardstick(nolink, key)
                c[truth] = {"yardstick": Y, "planted": planted_rates(rows, key, Y["q95"], rec)}
            c["real"] = real_exceedance(REAL[att], key, c["fitted"]["yardstick"]["q95"])
            R[att][form] = c
            y = c["fitted"]["yardstick"]
            log.append(f"[{att} / beta {form}] fitted-truth no-link yardstick q95 {y['q95']:.4f} (boot90 {y['q95_boot90'][0]:.4f}-"
                       f"{y['q95_boot90'][1]:.4f}; {y['worlds']} worlds, {y['scores']} scores); family-wise q95 of world max "
                       f"{y['familywise_q95_of_world_max']:.4f}; synthetic q95 {c['synthetic']['yardstick']['q95']:.4f}")
            for a, v in c["real"].items():
                top = sorted(v["relation_pairs"].items(), key=lambda t: -t[1]["share_above"])[:3]
                log.append(f"   real {a}: fit-max q50/q90/q100 " + "/".join(f"{x:.3f}" for x in v["fit_max_q50_q90_q100"]) + "; "
                           + "; ".join(f"{k} {t['above']}/{t['n']} max {t['max']:.3f} {t['above_by_pair']}" for k, t in top))
        log.append(f"[{att}] max |s_abs - s_share|: planted {R[att]['delta_s_max']['planted']:.4f}, real "
                   f"{R[att]['delta_s_max']['real']:.4f}; smallest attributed pair tie count planted "
                   f"{R[att]['pair_ties_min']['planted']:.1f}, real {R[att]['pair_ties_min']['real']:.1f}; "
                   f"pairs dropped by the minimum rule: planted {R[att]['dropped']['planted']}, real {R[att]['dropped']['real']}")
    for att in ("weighted", "rownorm"):
        log.append(f"--- planted rates, fitted truth, {att}, beta abs (planted pairs above yardstick, Wilson 95 %, worlds-bootstrap 95 %; by recovery)")
        for k, v in R[att]["abs"]["fitted"]["planted"].items():
            p, o = v["planted"], v["other"]
            br = "; ".join(f"{cls} {x['above']}/{x['n']}" for cls, x in sorted(v["by_recovery"].items()))
            rm = "" if v["recovery_mean"] is None else f"rec {v['recovery_mean']:.2f} "
            log.append(f"  {k:<40} {p['above']:>3}/{p['n']:<3} W[{p['wilson95'][0]:.2f},{p['wilson95'][1]:.2f}] "
                       f"B[{p['boot_worlds95'][0]:.2f},{p['boot_worlds95'][1]:.2f}]  other {o['above']}/{o['n']}  | {rm}{br}")
    json.dump(R, open(OUT + ".json", "w"), indent=1)
    open(OUT + ".log", "w").write("\n".join(log) + "\n")
    print("\n".join(log))


if __name__ == "__main__":
    main()
