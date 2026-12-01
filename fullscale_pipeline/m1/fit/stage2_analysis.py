# Stage 2 — the pre-registered analysis (owner 2026-11-29: "I submitted stage 2, please write the stage-2 analysis";
# RL-447). Written before any stage-2 result is read. Reads saved aggregations and fits only.
# Decided pieces it applies (no new rule):
#   1. λ_child at each new K (option A, RL-445): the λ rule R2 with tie-break C and its amendment (pass2_lambda_rule.rule_r2c;
#      RL-373/374) over the new K's r grid — existence band (within one SE of the best r), stability guard, highest
#      held-out child×article gain, smallest r tied with it (1 paired SE by hold-out group), never r 0 when tied with r > 0.
#   2. The K protocol D2 (aggregate.choose_k, option b of 2026-11-20: existence defines the band, value reported only;
#      gate / ghost / alignment / convergence by the counting rule at fraction 0.2; non-convergence alone → owner;
#      fallback: the largest smaller K passing everything; else "no K qualifies") over every K of J*: the coarse K from
#      stage 1 (J* at r*(K), 10 groups × 5 seeds) and the new K at their rule-C r*(K) (10 × 5).
#   3. Candidates → inspection and the text check choose K₁, K₂ (the owner); the re-checks at K₁, K₂ follow.
# Choices made here, put to the owner (not decided):
#   (a) band reading: every K judged at its r*(K) ("B1"). Stage 0 used B2 (a K's place in the band from its best
#       existence over r), but stage 1 fitted the coarse K at r* only, so B2 would give the new K a best-of-several-r
#       score and the coarse K one score; B2 is reported beside B1 for the new K.
#   (b) actual r: λ_child ÷ the basis measured on the new K's own r = 0 fits (hold-out group 1; the start S3 changes the
#       basis by ≤ 0.3 % at K 13, RL-445 check), reported beside the nominal r used to set λ.
#   (c) grid-end: K 32 best or in the band → the decided extension towards ~50 (flag); the band reaching K 3 → flag.
#   (d) journal check for the owner's contingency (RL-444): at every candidate K, journal-shaped communities per fit of J*
#       (D1-M4 test on each fit's covered articles, all 10 groups × 5 seeds), with --journal.
#   (e) r-grid top (owner 2026-12-01: "I agree with points 1–3"): rule C choosing the highest r fitted at a new K → flag
#       (the λ calibration's highest-grid-value rule); extension fits are put to the owner, never fitted automatically.
#   (f) idea coherence at every candidate K (owner 2026-12-01; reading only): the RL-429 readings (d1_extra.idea_one) on
#       J* at the candidate's r, per fit, mean ± SE over hold-out groups (mean over seeds), with --journal.
# Usage (from fullscale_pipeline/m1, PYTHONPATH=.):
#   python -m fit.stage2_analysis --out fit/results/stage2/stage2_analysis.json [--journal]
#   with K 4 (owner 2026-12-01; fit/slurm/stage2_K4.sh): ... --extra-stage stage2_K4 --out fit/results/stage2/stage2_analysis_K4.json
#   (h) mono-domain veto (owner 2026-12-01: "I approve option a for the mono-domain veto"; RL-460): every K at its r*,
#       per-fit aligned flags, the ghost/alignment counting rule at fraction 0.2; acts in the K protocol (mono_veto).
#   (g) K 4 (owner 2026-12-01): the band edge below K 5 — K 4 at its rule-C r* joins the K curve; the K protocol is re-run
#       over all K. If K 4 becomes the best K and the band then reaches K 3, the decided edge rule (add K 2) is flagged.
#   test (no stage-2 data): python -m fit.stage2_analysis --test-lambda-cal --out /tmp/x.json
import os
os.environ.setdefault("M1_ALIGNED", "1")
import argparse, glob, json, math
from collections import defaultdict
import numpy as np

from .pass2_lambda_rule import rule_r2c, stab
from .aggregate import choose_k
from .pass3_choice import ca_gains, k_fails, CHECKS
from . import plan as PL

ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits"


def load_cells(paths, approach, label=None):
    """{r: per_K} for one approach from aggregations (cells keyed by arm r); label: keep only cells whose arm j == label."""
    out = {}
    for p in paths:
        d = json.load(open(p))
        for k, v in d.items():
            if k.startswith("_") or v["cell"]["approach"] != approach:
                continue
            arm = v["cell"].get("arm") or {}
            if label is not None and arm.get("j") != label:
                continue
            r = float(arm.get("r", 0.0))
            out.setdefault(r, {}).update(v["per_K"])
    return out


def lambda_at_new_K(byr, Ks, ca):
    """Rule C at each K over the r cells that have it. Returns {K: rule output} and the table."""
    lam, table = {}, []
    for K in Ks:
        cands = {r: pk[str(K)] for r, pk in byr.items() if str(K) in pk and pk[str(K)].get("existence") is not None
                 and pk[str(K)].get("se_existence") is not None}
        if 0.0 not in cands:
            lam[K] = {"error": "no r = 0 cell at this K"}; continue
        lam[K] = rule_r2c(cands, {r: ca.get(r, {}).get(K, {}) for r in cands})
        for r, e in sorted(cands.items()):
            s = stab(e)
            table.append({"K": K, "r": r, "existence": e["existence"], "se_existence": e["se_existence"], "value": e["value"],
                          "se_value": e["se_value"], "track_A_adjusted": s["A_adjusted"][0], "track_B_adjusted": s["B_adjusted"][0],
                          "groups_scored": e["n_groups_scored"], **{c: k_fails(e, c) for c in CHECKS},
                          "chosen": r == lam[K].get("chosen_r")})
    return lam, table


def measured_basis(stage_dir, approach, K, build_path):
    """Basis on the r = 0 fits of hold-out group 1 at K (same quantity as pass3_lambda_basis: data loss ÷ (R ÷ S))."""
    import scipy.sparse as sp
    from . import data as D, measures as M
    from .pass3_lambda_basis import contrast
    build = D.Build(build_path)
    W = sp.load_npz(build.path + "W_child_child.npz").tocsr(); W.eliminate_zeros()
    d = np.asarray(W.sum(1)).ravel(); coo = W.tocoo(); v = coo.data / d[coo.row]; N = int((d > 0).sum())
    xs = []
    for j, dd in _jobs_of(stage_dir):
        if j["approach"] != approach or j["K"] != K or j["group"] != 0 or float((j.get("arm") or {}).get("r", -1)) != 0.0:
            continue
        if not os.path.exists(dd + "/result.json"):
            continue
        res = json.load(open(dd + "/result.json"))
        if not res["converged"]:
            continue
        uz = np.load(dd + "/UZ.npz")
        U = {k[3:]: uz[k].astype(np.float64) for k in uz if k.startswith("U__")}
        Z = {k[3:]: uz[k].astype(np.float64) for k in uz if k.startswith("Z__")}
        P = M.weighted_memberships(U, Z, res["relations"])["child"]["P"]
        R, S = contrast(P, coo, v, d, N)
        dl = res["data_loss_history"][-1]; dl = dl[-1] if isinstance(dl, (list, tuple)) else dl
        xs.append((dl, R / S))
    if not xs:
        return None
    x = np.array(xs)
    return {"n": len(x), "basis": float(x[:, 0].mean() / x[:, 1].mean())}


def _jobs_of(sd):
    """(job, dir) for a stage directory: from fit/slurm/jobs_<stage>.jsonl when it exists (dir = job_id; avoids reading
    thousands of spec files on RDS), else from the spec files."""
    from .run_fit import job_id
    jl = os.path.join(os.path.dirname(os.path.abspath(__file__)), "slurm", f"jobs_{os.path.basename(sd.rstrip('/'))}.jsonl")
    if os.path.exists(jl):
        return [(j, os.path.join(sd, job_id(j))) for j in map(json.loads, open(jl))]
    return [(json.load(open(p))["job"], os.path.dirname(p)) for p in glob.glob(os.path.join(sd, "*", "spec.json"))]


def _matching_dirs(stage_dirs, approach, K, arm_j, r):
    out = []
    for sd in stage_dirs:
        for j, d in _jobs_of(sd):
            arm = j.get("arm") or {}
            if j["approach"] == approach and j["K"] == K and arm.get("j") == arm_j and abs(float(arm.get("r", -1)) - r) <= 1e-9:
                if os.path.exists(d + "/result.json"):
                    out.append(d)
    return sorted(out)


def idea_at(dirs):
    """Idea-coherence readings (RL-429) per fit; summary mean ± SE over hold-out groups of the per-group seed means."""
    from . import d1_extra as X
    from .aggregate import load_fit, _rds_of
    by_g = defaultdict(list)
    for d in dirs:
        f = load_fit(d)
        if f["result"]["converged"]:
            by_g[f["job"]["group"]].append(f)
    rows = []
    for g, fs in sorted(by_g.items()):
        c = None
        for f in fs:
            rds = {rd.name: rd for rd in _rds_of(f["job"])}
            c = c or X._content(rds)
            rows.append({"group": g, "seed": f["job"]["seed"], **X.idea_one(f, rds, c)})
    summ = {}
    for k in X.IDEA_KEYS:
        gm = np.array([np.mean([x[k] for x in rows if x["group"] == g]) for g in sorted(by_g)])
        summ[k] = {"mean": float(gm.mean()), "se": float(gm.std(ddof=1) / math.sqrt(len(gm))) if len(gm) > 1 else None,
                   "seed_sd": float(np.mean([np.std([x[k] for x in rows if x["group"] == g], ddof=1) for g in sorted(by_g)
                                             if sum(x["group"] == g for x in rows) > 1]))}
    return {"fits": len(rows), "groups": len(by_g), "summary": summ, "per_fit": rows}


def mono_veto(stage_dirs, approach, K, arm_j, r, fraction=0.2):
    """Mono-domain veto (owner 2026-12-01: "I approve option a for the mono-domain veto"; RL-460): a converged fit fails if
    it has at least one mono-domain community (decided rule 2026-11-07: presence < 0.1 in one domain and ≥ 0.5 in the
    other; aligned per-fit flags, measures.mono_flags); the K fails by the counting rule of the ghost and alignment vetoes
    (aggregate.count: a group fails if > fraction of its evaluated seeds fail; K fails if > fraction of groups or of all
    evaluated fits fail). The rule's exception (the low domain's relations all fitted only at chance) is not evaluated
    in the per-fit flags; if the veto fires, it is checked before the K is excluded (flag)."""
    from .aggregate import count, _aligned
    byg = defaultdict(list); n_comm = []
    for d in _matching_dirs(stage_dirs, approach, K, arm_j, r):
        res = json.load(open(d + "/result.json")); job = json.load(open(d + "/spec.json"))["job"]
        if not res["converged"]:
            byg[job["group"]].append(None); continue
        md = _aligned(d)["mono_flags"]["mono_domain"]
        byg[job["group"]].append(len(md) > 0); n_comm.append(len(md))
    groups = [{"mono_fails": v} for _, v in sorted(byg.items())]
    c = count(groups, "mono_fails", fraction) if groups else None
    return {"fits": len(n_comm), "fits_with_any": int(sum(x > 0 for x in n_comm)),
            "mono_communities_per_fit": float(np.mean(n_comm)) if n_comm else None, "count": c,
            "K_fails": bool(c["K_fails"]) if c else False}


def journal_counts(stage_dirs, approach, K, arm_j, r):
    """Journal-shaped communities per fit (D1-M4 test on each fit's covered articles) for (approach, K, J*, r)."""
    from . import d1_extra as X
    from .aggregate import load_fit
    n = []
    for d in _matching_dirs(stage_dirs, approach, K, arm_j, r):
        f = load_fit(d)
        if not f["result"]["converged"]:
            continue
        j = f["job"]
        rng = np.random.default_rng([approach, K, j["group"], j["seed"], 107])
        n.append(X.text_fit(f, rng, n_art=0, n_child=0)["journal_shaped"])
    return {"fits": len(n), "mean_per_fit": float(np.mean(n)) if n else None, "share_of_fits_with_any": float(np.mean([x > 0 for x in n])) if n else None}


def run(stage2_aggs, stage2_dirs, stage1_agg, plan_K, journal=False, test=False):
    ca_all = ca_gains(stage2_dirs)                       # {(approach, K, r): {group: gain}}
    rep = {"_inputs": {"stage2_aggregations": stage2_aggs, "stage1_aggregation": stage1_agg, "test": test}}
    for a in (1, 2):
        js, new = plan_K[a]["J_star"], plan_K[a]["new_K"]
        byr = load_cells(stage2_aggs, a, label=None if test else js)
        ca = defaultdict(dict)
        for (ap_, K, r), g in ca_all.items():
            if ap_ == a:
                ca[r][K] = g
        lam, table = lambda_at_new_K(byr, new, ca)
        r_star = {K: lam[K]["chosen_r"] for K in new if "chosen_r" in lam.get(K, {})}
        # every K of J*: coarse K from stage 1 at r*(K); new K at their rule-C r*
        coarse = {}
        if stage1_agg:
            s1 = load_cells([stage1_agg], a, label=js)
            for r, pk in s1.items():
                for K, e in pk.items():
                    if int(K) in PL.COARSE_K and abs(r - PL.R_STAR[a][int(K)]) < 1e-9:
                        coarse[int(K)] = e
        def cell(e):
            return {"existence": e["existence"], "se_existence": e["se_existence"], "value": e["value"], "se_value": e["se_value"],
                    **{c: k_fails(e, c) for c in CHECKS}}
        cellsK = {K: cell(e) for K, e in coarse.items()}
        cellsK.update({K: cell(byr[r][str(K)]) for K, r in r_star.items()})
        mono = {}
        if not test:          # mono-domain veto from stage 2 on (RL-460), every K at its r*
            sdirs_all = stage2_dirs + [os.path.join(ROOT, "stage1")]
            for K in cellsK:
                mono[K] = mono_veto(sdirs_all, a, K, js, PL.R_STAR[a][K] if K in coarse else r_star[K])
                cellsK[K]["mono_fails"] = mono[K]["K_fails"]
        sel = choose_k(cellsK, value_guard=False) if len(cellsK) >= 2 else None
        # B2 reading beside it: new K at their best existence over r (coarse K at r*, the only r fitted in stage 1)
        cellsB2 = dict(cellsK)
        for K in r_star:
            rb = max((r for r in byr if str(K) in byr[r] and byr[r][str(K)].get("existence") is not None),
                     key=lambda r: byr[r][str(K)]["existence"])
            cellsB2[K] = dict(cell(byr[r_star[K]][str(K)]), existence=byr[rb][str(K)]["existence"], se_existence=byr[rb][str(K)]["se_existence"])
        selB2 = choose_k(cellsB2, value_guard=False) if len(cellsB2) >= 2 else None
        out = {"J_star": js, "new_K": new, "lambda_rule_per_new_K": lam, "r_star_new_K": r_star, "table_new_K": table,
               "K_curve": {str(K): {**c, "source": "stage 1" if K in coarse else "stage 2",
                                    "r": PL.R_STAR[a][K] if K in coarse else r_star.get(K)} for K, c in sorted(cellsK.items())},
               "K_protocol_B1": sel, "K_protocol_B2_reported": selB2, "mono_domain_veto": {str(K): v for K, v in sorted(mono.items())}}
        if sel:
            cand = sel["candidates"] or ([sel["fallback"]] if sel["fallback"] else [])
            flags = []
            if 32 in cand or sel["best"] == 32:
                flags.append("K 32 is best or a candidate: the decided extension towards ~50 applies (owner before fitting)")
            for K, rr in r_star.items():
                top = max(r for r in byr if str(K) in byr[r])
                if rr == top:
                    flags.append(f"K {K}: rule C chose the highest r fitted ({top}): highest-grid-value rule — extension fits put to the owner")
            for K in sel.get("removed_by_mono", []):
                flags.append(f"K {K}: excluded by the mono-domain veto — check the rule's exception (low domain's relations "
                             "all fitted only at chance) before the exclusion stands")
            if cand and min(cand) == min(cellsK):
                flags.append(f"candidates reach the lowest fitted K ({min(cellsK)})")
            out["candidates"] = [{"K": K, "r": PL.R_STAR[a][K] if K in coarse else r_star.get(K), "source": "stage 1" if K in coarse else "stage 2"}
                                 for K in cand]
            out["flags"] = flags
            out["next"] = ("inspection and the text check choose K₁, K₂ among the candidates (owner); then the re-checks at K₁, "
                           "K₂: loss re-check, and the D1 re-check with J1 and the second-best J* (idf journals) — free at a coarse K")
            if journal and not test:
                sdirs = stage2_dirs + [os.path.join(ROOT, "stage1")]
                out["journal_check"] = {str(c["K"]): journal_counts(sdirs, a, c["K"], js, c["r"]) for c in out["candidates"]}
                out["idea_coherence"] = {str(c["K"]): idea_at(_matching_dirs(sdirs, a, c["K"], js, c["r"])) for c in out["candidates"]}
        if not test:
            out["basis_check"] = {}
            for K in new:
                from . import data as D
                sd_K = next((sd for sd in stage2_dirs if any(j["approach"] == a and j["K"] == K for j, _ in _jobs_of(sd))), None)
                m = measured_basis(sd_K, a, K, D.BUILD) if sd_K else None
                interp = PL.basis_at("A", a, K)
                out["basis_check"][str(K)] = {"interpolated": interp, "measured": m and m["basis"], "n": m and m["n"],
                                              "ratio": (m["basis"] / interp) if m else None,
                                              "actual_r": {str(r): r * interp / m["basis"] for r in byr if m} if m else None}
        rep[f"approach_{a}"] = out
    return rep


def print_report(rep):
    for a in (1, 2):
        o = rep.get(f"approach_{a}")
        if not o:
            continue
        print(f"=== approach {a} · J* {o['J_star']} · new K {o['new_K']}")
        print(f"  r*(new K) by rule C: {o['r_star_new_K']}")
        for t in o["table_new_K"]:
            print(f"    K {t['K']:>2} r {t['r']:>4} existence {t['existence']:.4f} ± {t['se_existence']:.4f} value {t['value']:.4f}"
                  f" A {t['track_A_adjusted']:.3f} B {t['track_B_adjusted']:.3f} fails {[c for c in CHECKS if t[c]]} {'*' if t['chosen'] else ''}")
        print("  K curve (J* at r*):")
        for K, c in o["K_curve"].items():
            print(f"    K {K:>2} r {c['r']} [{c['source']}] existence {c['existence']:.4f} ± {c['se_existence']:.4f} fails {[x for x in CHECKS if c[x]]}")
        s = o["K_protocol_B1"]
        if s:
            print(f"  K protocol (B1): best {s['best']} cutoff {s['cutoff']:.4f} band {s['band']} candidates {s['candidates']}"
                  f" convergence-only {s['convergence_only_to_owner']} fallback {s['fallback']} no-K {s['no_K_qualifies']}")
        s2 = o["K_protocol_B2_reported"]
        if s2:
            print(f"  B2 reported: band {s2['band']} candidates {s2['candidates']}")
        for K, v in (o.get("mono_domain_veto") or {}).items():
            print(f"  mono-domain K {K}: {v['fits_with_any']}/{v['fits']} fits with any, {v['mono_communities_per_fit']} per fit,"
                  f" K fails {v['K_fails']}")
        for f in o.get("flags", []):
            print("  FLAG:", f)
        if o.get("basis_check"):
            print("  basis check:", {K: (round(v["ratio"], 4) if v["ratio"] else None) for K, v in o["basis_check"].items()})
        for K, v in (o.get("idea_coherence") or {}).items():
            print(f"  idea coherence K {K} ({v['fits']} fits):", {k: (round(x['mean'], 4), round(x['se'] or 0, 4)) for k, x in v["summary"].items()})
        if o.get("journal_check"):
            print("  journal-shaped per fit at the candidates:", o["journal_check"])


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--journal", action="store_true")
    ap.add_argument("--test-lambda-cal", action="store_true",
                    help="no stage-2 data: apply rule C to stage 0 pass 3 + λ calibration at the coarse K (must reproduce the "
                         "decided r*) and the K protocol to stage 1's J* cells")
    ap.add_argument("--extra-stage", action="append", default=[],
                    help="further stage-2 stage directories whose K join the new K (e.g. stage2_K4, owner 2026-12-01)")
    a = ap.parse_args()
    if a.test_lambda_cal:
        aggs = [os.path.join(ROOT, "stage0_pass3", "_aggregate_aligned.json"), os.path.join(ROOT, "lambda_cal", "_aggregate_aligned.json")]
        dirs = [os.path.join(ROOT, "stage0_pass3"), os.path.join(ROOT, "lambda_cal")]
        plan_K = {ap_: {"J_star": "J2", "new_K": list(PL.COARSE_K)} for ap_ in (1, 2)}
        rep = run(aggs, dirs, None, plan_K, test=True)
        for ap_ in (1, 2):
            got = rep[f"approach_{ap_}"]["r_star_new_K"]
            print(f"approach {ap_}: rule C on stage-0 data {got}; decided {PL.R_STAR[ap_]}; match {got == PL.R_STAR[ap_]}")
        # K protocol on stage 1's J* cells alone (no new K): must reproduce D1's band for J2
        rep1 = run([], [], os.path.join(ROOT, "stage1", "_aggregate_aligned.json"), {ap_: {"J_star": "J2", "new_K": []} for ap_ in (1, 2)}, test=True)
        for ap_ in (1, 2):
            print(f"approach {ap_}: stage-1 J2 band {rep1[f'approach_{ap_}']['K_protocol_B1']['band']}")
        rep = {"rule_c_test": rep, "stage1_band_test": rep1}
    else:
        aggs = [os.path.join(ROOT, "stage2", "_aggregate_aligned.json")]
        dirs = [os.path.join(ROOT, "stage2")]
        plan_K = PL.stage2_new_K("A")
        for st in a.extra_stage:                     # e.g. stage2_K4: its K join the new K (rule C at each), same J*
            sd = os.path.join(ROOT, st); aggs.append(os.path.join(sd, "_aggregate_aligned.json")); dirs.append(sd)
            for j, _ in _jobs_of(sd):
                if j["K"] not in plan_K[j["approach"]]["new_K"]:
                    plan_K[j["approach"]]["new_K"] = sorted(plan_K[j["approach"]]["new_K"] + [j["K"]])
        rep = run(aggs, dirs, os.path.join(ROOT, "stage1", "_aggregate_aligned.json"), plan_K, journal=a.journal)
        print_report(rep)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    json.dump(rep, open(a.out, "w"), indent=1, default=lambda x: x.tolist() if isinstance(x, np.ndarray) else str(x))


if __name__ == "__main__":
    main()
