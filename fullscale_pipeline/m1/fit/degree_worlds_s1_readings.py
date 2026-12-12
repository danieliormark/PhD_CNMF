# Measurements of the seesaw no-link yardstick, step 1: choice of world type ("stage 1" before RL-596) (RL-578/581; jobs fit/degree_worlds_jobs.py stage1, array job
# 26342147; design plans/ticket107_layer2/degree_preserving_worlds.md §7). Saved fits only; the worlds are regenerated
# from their specs to compute β (about 2 min per W1/W2 world, 15 s per W0 world). Purpose: choose the world type for stage
# 2 by how closely the fits of each world type resemble the fits of the real data. Paired by world seed: W0 / W1 / W2 of
# one world seed share the truth (a real stage-2 fit) and the two fit seeds (original and + 100).
#
# M1 seed agreement (approved measures, RL-565/566/568): per world and type, fit A (original seed) vs fit B (seed + 100)
#    per entity, by facet and tie-count band — overlap Σ_k min(p_k, q_k) (primary), chance (B's profile of a random entity
#    of the same facet and band), JS distance in bits, concentration Σ p²; truth -> estimate overlap beside. Yardsticks:
#    the real seed-to-seed overlap (RL-566, fit/results/stage2/yardstick_checks_rl566_seed.json) and W0 (RL-568).
# M2 β baseline (GLOSSARY 9): per relational matrix and community pair (fits aligned to their truth, a real fit, as in
#    community_link_readings.unit_planted), median over the world fits of each type vs the median over the 50 real
#    stage-2 K-4 fits; summary per relational matrix: mean over community pairs of |world median − real median|.
# M3 seesaw scores (GLOSSARY 10, 33): per comparison, the paired difference s(type) − s(W0) by world seed and fit seed,
#    median over the 20 pairs; yardstick = spread of s over the W0 fits (q90 − q10). Per ordered relation pair, the largest
#    pair score S of each world fit (single-fit recipe) vs the real single-fit S (median over the 50 real fits, RL-576) and
#    the decided real statistic (max of medians, RL-575); share of world fits with S_w ≥ real (descriptive: 20 fits per
#    type, not the stage-2 test).
# Usage (fullscale_pipeline/m1, incline): python fit/degree_worlds_s1_readings.py OUT.json [--root R --stage S --procs N]
#   -> OUT.json and OUT.log
import os, sys, json, glob, argparse, ast
os.environ["M1_ALIGNED"] = "1"
sys.path.insert(0, os.getcwd())
import numpy as np
from multiprocessing import Pool
from fit.yardstick_checks_rl564 import BANDS
from fit.yardstick_checks_rl565 import js_bits
from fit.yardstick_checks_rl566 import wm_of
from fit.yardstick_checks_rl566_seed import degrees
from fit.world_second_refit_readings import matched
from fit.existence_step_rl572 import comparisons

ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits"
W0_STAGE = {2: "planted_offdiag", 1: "planted_bridges_a1"}


def wtype(job):
    w = job["world"]
    if "degrees" not in w:
        return "W0"
    return "W1" if w.get("values") == "count" else "W2"


def collect(root, stage):
    """{(approach, world seed, type, 'A'|'B'): fit dir} for the stage-1 fits and their W0 counterparts (the original world
    fit = A, its RL-567 second refit = B)."""
    out, w0 = {}, {}
    for d in sorted(glob.glob(f"{root}/{stage}/*")):
        if not os.path.exists(d + "/measures.json"):
            continue
        job = json.load(open(d + "/spec.json"))["job"]; w = job["world"]
        ap, ws = int(job["approach"]), int(w["world_seed"])
        ab = "A" if int(job["seed"]) == ws else "B"
        out[(ap, ws, wtype(job), ab)] = d
        w0[(ap, ws)] = job["w0_of"]
    refits = {}
    for d in glob.glob(f"{ROOT}/world_second_refit/*"):
        if os.path.exists(d + "/measures.json"):
            refits[json.load(open(d + "/spec.json"))["job"]["second_refit_of"]] = d
    for (ap, ws), orig in w0.items():
        a = f"{ROOT}/{W0_STAGE[ap]}/{orig}"
        if os.path.exists(a + "/measures.json"):
            out[(ap, ws, "W0", "A")] = a
        if orig in refits:
            out[(ap, ws, "W0", "B")] = refits[orig]
    return out


def seed_pair(args):
    """M1 for one world and type: fit A vs fit B per entity (as world_second_refit_readings.unit)."""
    (ap, ws, t), d_a, d_b, deg = args
    from fit.planted_offdiag import fitted_truth
    from fit.aggregate import load_UZ
    import fit.aggregate as A
    A.ALIGNED = True
    Us, Zs, src = fitted_truth(ws, 4, ap); S = wm_of(Us, Zs, src)
    A.ALIGNED = False
    RA = wm_of(*load_UZ(d_a), d_a); RB = wm_of(*load_UZ(d_b), d_b)
    conv = [json.load(open(x + "/result.json"))["converged"] for x in (d_a, d_b)]
    rng = np.random.default_rng(578 + ws + 100 * ap)
    out = {"approach": ap, "ws": ws, "type": t, "converged": conv, "p3": {}}
    for f in S:
        pa, pb = matched(RA, S, f), matched(RB, S, f)
        pb_a, pa_raw = matched(RB, RA, f), RA[f]["P"]
        dd = deg[ap][f]; out["p3"][f] = {}
        for lo, hi in BANDS:
            idx = np.nonzero((dd >= lo) & (dd <= hi))[0]
            if len(idx) == 0:
                continue
            p, q = pa_raw[idx], pb_a[idx]; qc = q[rng.permutation(len(idx))]
            ov = np.minimum(p, q).sum(1)
            out["p3"][f][f"{lo}-{hi}"] = {
                "n": int(len(idx)), "overlap": float(ov.mean()), "overlap_chance": float(np.minimum(p, qc).sum(1).mean()),
                "js": float(js_bits(p, q).mean()), "conc_a": float((p ** 2).sum(1).mean()),
                "conc_b": float((q ** 2).sum(1).mean()),
                "overlap_source_a": float(np.minimum(S[f]["P"][idx], pa[idx]).sum(1).mean()),
                "overlap_source_b": float(np.minimum(S[f]["P"][idx], pb[idx]).sum(1).mean())}
    return out


def betas(args):
    key, d = args
    from fit.community_link_readings import unit_planted
    o = unit_planted(d)
    return key, {"seesaw": {r: {"beta": np.asarray(v["beta"], float).tolist()} for r, v in o["seesaw"].items()},
                 "shared_pairs": o["shared_pairs"], "K": o["K"]}


def real_rows(approach):
    s = json.load(open("fit/results/stage2/community_link_readings.json"))
    rows = []
    for u in s["units"]:
        if str(u["approach"]) == str(approach) and str(u["K"]) == "4":
            r = u["rows"]; rows += ast.literal_eval(r) if isinstance(r, str) else r
    return rows


def q(x):
    x = np.asarray(x, float); x = x[np.isfinite(x)]
    return (float(np.median(x)), float(np.quantile(x, .1)), float(np.quantile(x, .9))) if len(x) else (np.nan,) * 3


def summarise(fits, B, P3, lines):
    res = {"seed_agreement": P3, "beta": {}, "seesaw": {}, "largest_pair": {}}
    Y = json.load(open("fit/results/stage2/yardstick_checks_rl566_seed.json"))
    types = ("W0", "W1", "W2")
    for ap in (2, 1):
        name = {2: "article×article approach", 1: "author-facet approach"}[ap]
        lines.append(f"\n===== {name} =====")
        # ---- M1
        lines.append("M1 seed agreement: overlap fit A vs fit B, median over worlds (chance) | real seeds (RL-566) | truth -> estimate")
        UU = {t: [u for u in P3 if u["approach"] == ap and u["type"] == t] for t in types}
        YY = [y for y in Y if y["approach"] == ap]
        ref = next((UU[t] for t in types if UU[t]), [])
        for f in sorted(ref[0]["p3"]) if ref else []:
            for b in ref[0]["p3"][f]:
                cells = []
                for t in types:
                    v = [u["p3"][f][b] for u in UU[t] if b in u["p3"].get(f, {})]
                    cells.append(f"{t} {np.median([x['overlap'] for x in v]):.3f} ({np.median([x['overlap_chance'] for x in v]):.3f})"
                                 if v else f"{t} n/a")
                yr = [y["p3"][f][b]["overlap"] for y in YY if b in y["p3"].get(f, {})]
                ts = [u["p3"][f][b]["overlap_source_a"] for u in UU["W2"] if b in u["p3"].get(f, {})]
                n = ref[0]["p3"][f][b]["n"]
                lines.append(f"  {f:12s} {b:13s} n {n:6d} | " + " | ".join(cells) +
                             f" | real {np.median(yr):.3f}" * bool(yr) + f" | W2 truth->est {np.median(ts):.3f}" * bool(ts))
        # ---- M2
        R = [comparisons(o) for o in real_rows(ap)]
        rr = real_rows(ap)
        rels = sorted(rr[0]["seesaw"])
        lines.append("M2 β baseline: per relational matrix, mean over community pairs of |world median β − real median β|; "
                     "in brackets the median over pairs of (world − real)")
        res["beta"][ap] = {}
        for r in rels:
            br = np.array([np.array(o["seesaw"][r]["beta"], float) for o in rr])
            row = []
            for t in types:
                bw = np.array([np.array(v["seesaw"][r]["beta"], float) for k, v in B.items() if k[0] == ap and k[2] == t
                               and r in v["seesaw"]])
                if not len(bw):
                    row.append(f"{t} n/a"); continue
                d = []
                for k in range(4):
                    for l in range(k + 1, 4):
                        a, b = br[:, k, l], bw[:, k, l]; a, b = a[np.isfinite(a)], b[np.isfinite(b)]
                        if len(a) >= 10 and len(b) >= 5:
                            d.append(np.median(b) - np.median(a))
                res["beta"][ap].setdefault(r, {})[t] = d
                row.append(f"{t} {np.mean(np.abs(d)):.3f} ({np.median(d):+.3f})" if d else f"{t} n/a")
            lines.append(f"  {r:22s} " + " | ".join(row))
        # ---- M3
        lines.append("M3 seesaw: per ordered relation pair — largest pair score S of single fits, median [q10, q90] by type; "
                     "real single-fit median and max of medians; share of world fits with S_w >= real max of medians; "
                     "paired |s(type) − s(W0)| median vs W0 spread (q90 − q10), over comparisons")
        Wc = {k: comparisons(v) for k, v in B.items() if k[0] == ap}
        for rp in sorted(R[0]):
            cps = sorted({cp for c in R for cp in c[rp]})
            med = {cp: np.median([c[rp][cp] for c in R if cp in c[rp]]) for cp in cps}
            s_real = max(med.values()); single = [max(c[rp].values()) for c in R if c[rp]]
            cells = []; res["largest_pair"].setdefault(ap, {})[f"{rp[0]} -> {rp[1]}"] = {"real_max_of_medians": s_real,
                                                                                        "real_single_median": float(np.median(single))}
            for t in types:
                S = [max(c[rp].values()) for k, c in Wc.items() if k[2] == t and c.get(rp)]
                if not S:
                    cells.append(f"{t} n/a"); continue
                m, lo, hi = q(S)
                cells.append(f"{t} {m:+.3f} [{lo:+.3f},{hi:+.3f}] ≥ {np.mean(np.array(S) >= s_real):.2f}")
                res["largest_pair"][ap][f"{rp[0]} -> {rp[1]}"][t] = S
            # paired differences per comparison
            w0 = {k[1:]: c[rp] for k, c in Wc.items() if k[2] == "W0" and c.get(rp)}
            spread = []
            for cp in cps:
                v = [c[cp] for c in w0.values() if cp in c]
                if len(v) >= 5:
                    spread.append(np.quantile(v, .9) - np.quantile(v, .1))
            pd = {}
            for t in ("W1", "W2"):
                dd = []
                for k, c in Wc.items():
                    if k[2] == t and c.get(rp) and (k[1], "W0", k[3]) in w0:
                        base = w0[(k[1], "W0", k[3])]
                        dd += [abs(c[rp][cp] - base[cp]) for cp in c[rp] if cp in base]
                pd[t] = float(np.median(dd)) if dd else np.nan
            lines.append(f"  {rp[0]:>20s} -> {rp[1]:<20s} real {np.median(single):+.3f} / {s_real:+.3f} | " + " | ".join(cells)
                         + f" | paired |Δs| W1 {pd['W1']:.3f} W2 {pd['W2']:.3f} vs W0 spread {np.median(spread) if spread else np.nan:.3f}")
    return res


def main():
    ap_ = argparse.ArgumentParser(); ap_.add_argument("out"); ap_.add_argument("--root", default=ROOT)
    ap_.add_argument("--stage", default="degree_worlds_s1"); ap_.add_argument("--procs", type=int, default=10)
    a = ap_.parse_args()
    fits = collect(a.root, a.stage)
    n = {t: sum(1 for k in fits if k[2] == t) for t in ("W0", "W1", "W2")}
    lines = [f"stage-1 fits found: {n} (keys = approach, world seed, type, fit seed A/B)"]
    print(lines[0], flush=True)
    deg = {1: degrees(1), 2: degrees(2)}
    pairs = sorted({k[:3] for k in fits if (k[:3] + ("A",)) in fits and (k[:3] + ("B",)) in fits})
    with Pool(max(1, a.procs)) as p:
        P3 = p.map(seed_pair, [(k, fits[k + ("A",)], fits[k + ("B",)], deg) for k in pairs], chunksize=1)
        B = dict(p.map(betas, sorted(fits.items()), chunksize=1))
    conv = sum(all(u["converged"]) for u in P3)
    lines.append(f"seed pairs: {len(P3)}, both fits converged in {conv}")
    res = summarise(fits, B, P3, lines)
    res["fits"] = {"|".join(map(str, k)): v for k, v in fits.items()}
    res["betas"] = {"|".join(map(str, k)): v for k, v in B.items()}
    json.dump(res, open(a.out, "w"), default=float)
    txt = "\n".join(lines); open(os.path.splitext(a.out)[0] + ".log", "w").write(txt + "\n"); print(txt)


if __name__ == "__main__":
    main()
