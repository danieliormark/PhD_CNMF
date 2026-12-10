# Calibration of the soft measurements for single-relation facets (options A and B, fit/soft_single_relation.py; RL-543)
# on saved planted worlds and by a parametric null on the real fits. Owner 2026-12-10: "yes, calibrate A and B on the
# planted worlds" (RL-544). Saved fits only; no new main fits.
#
# (1) PLANTED WORLDS. Worlds are regenerated exactly from their specs (planted_offdiag.make_world), so the visible tie
#     cells and the true memberships are known. Per world and single-relation matrix (article×journal: journals;
#     article×affiliation, approach 2, or author×affiliation, approach 1: organisations): A and B computed twice — with the
#     partners' FITTED weighted profiles (the planted fit, as on real data) and with their TRUE weighted profiles (no fit:
#     what the measures say about the generated ties themselves). Beside: the facet's true mixing (share of entities with
#     tie cells whose true main share is < 0.9; tie-cell-weighted mean of 1 - true main share) and the true community-link
#     share of the matrix (from truth_blocks, as community_link_readings.unit_planted).
#     Worlds: approach 2 (stage planted_offdiag, production start, density x 1): fitted truth (production lambda_child)
#     and synthetic truth, no link and links planted in article×journal or article×affiliation at rho 0.1 / 0.3 / 0.6;
#     stage planted_bridges: journal and organisation bridges, m 0.25 / 0.5 (10 % of nearly single-dimension entities
#     with >= 2 ties get share m on the partner dimension). Approach 1 (stage planted_bridges_a1): no-link worlds,
#     organisation bridges m 0.25 / 0.5, author×article link rho 0.3 (link outside the single-relation matrices: control).
#     Note: in every saved world the single-relation facets are partly mixed in the truth (synthetic truth: 40 % mixed by
#     construction; fitted truth: the real fits' mixing), so these worlds calibrate the response to mixing and to links,
#     not a world with pure entities only.
# (2) PARAMETRIC NULL ON THE REAL FITS (the "pure entities + community links" truth for one matrix). Per real fit (seed of
#     the lowest number per hold-out group; 10 per approach): the blocks description (i) of B fitted on all tie cells;
#     each entity given its most probable block; its tie cells redrawn (same count) from the pool of all tie cells with
#     weight sum_k theta_bk p_t k / Z_k (partner propensity = the pool's frequencies); B re-run on the redrawn cells with
#     the partners' profiles unchanged (20 redraws; 5 inside every planted world, fitted and true profiles, giving the
#     world's "excess" = observed Delta - mean null Delta at the same alpha). Gives Delta(individual - blocks) when the truth IS blocks, at the
#     real sparsity, for each alpha. Leakage through the partners' profiles is not part of this null (profiles fixed).
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.soft_single_relation_calibration --out fit/results/planted_offdiag/soft_single_relation_calibration.json
import os
os.environ["M1_ALIGNED"] = "0"
import argparse, glob, json
from multiprocessing import Pool
import numpy as np

from .soft_single_relation import option_a, option_b, _setup, _em_pooled, _em_blocks, N_MINS, ALPHAS

ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits"
FACET_OK = ("journal", "organisation")
N_NULL = 20
N_NULL_WORLD = 5


def _single(rds):
    from .community_link_readings import single_relation_relations
    return [(rd, side) for rd, side in single_relation_relations(rds)
            if (rd.row_facet if side == "row" else rd.col_facet) in FACET_OK]


def _arm(stage, w):
    b = w.get("bridges") or {}
    if b:
        return f"{stage}|{w['truth']}|bridges_{b['facet']}_m{b['share']}|{w['link_relation']}|{w['rho']}"
    return f"{stage}|{w['truth']}|{w['link_relation']}|{w['rho']}"


def world_dirs():
    out = []
    for stage in ("planted_offdiag", "planted_bridges", "planted_bridges_a1"):
        for d in sorted(glob.glob(f"{ROOT}/{stage}/*")):
            if not os.path.exists(d + "/result.json"):
                continue
            w = json.load(open(d + "/spec.json"))["job"]["world"]
            if w.get("start") != "production" or w.get("density") != 1.0:
                continue
            if stage == "planted_offdiag":
                if w["truth"] == "fitted" and w.get("lambda_child") == 0.0:
                    continue
                if w["link_relation"] not in ("none", "article_journal", "article_affiliation"):
                    continue
            if stage == "planted_bridges" and (w.get("bridges") or {}).get("facet") not in FACET_OK:
                continue
            out.append((stage, d))
    return out


def unit_world(task):
    stage, d = task
    from . import measures as M
    from .planted_offdiag import make_world
    w = json.load(open(d + "/spec.json"))["job"]["world"]; res = json.load(open(d + "/result.json"))
    z = np.load(d + "/UZ.npz")
    U = {k[3:]: z[k].astype(np.float64) for k in z.files if k.startswith("U__")}
    Z = {k[3:]: z[k].astype(np.float64) for k in z.files if k.startswith("Z__")}
    rds, Ut, Zt, info = make_world(w)
    rel = {r: tuple(v) for r, v in res["relations"].items()}
    PF = {f: v["P"] for f, v in M.weighted_memberships(U, Z, rel).items()}
    PT = {f: v["P"] for f, v in M.weighted_memberships(Ut, Zt, rel).items()}
    K = next(iter(PF.values())).shape[1]
    out = {"stage": stage, "arm": _arm(stage, w), "world_seed": w["world_seed"], "converged": bool(res.get("converged")),
           "rel": {}}
    for rd, side in _single(rds):
        facet = rd.row_facet if side == "row" else rd.col_facet
        o = {"facet": facet}
        for lab, P in (("fitted", PF), ("true", PT)):
            ent, Pp, n_ent = _setup(rd, P, side)
            o[lab] = {"A": option_a(ent, Pp, n_ent, K), "B": option_b(ent, Pp, n_ent, K)}
            sims = null_b(ent, Pp, n_ent, K, np.random.default_rng(7 + w["world_seed"]), N_NULL_WORLD)
            o[lab]["B_null_mean"] = {f"a{al:g}": float(np.mean([x[al] for x in sims])) for al in ALPHAS}
            o[lab]["B_excess"] = {f"a{al:g}": o[lab]["B"]["all"][f"delta_individual_a{al:g}_minus_blocks"] - o[lab]["B_null_mean"][f"a{al:g}"]
                                  for al in ALPHAS}
        ent = np.asarray(rd.tie_row if side == "row" else rd.tie_col)
        n = np.bincount(ent, minlength=PT[facet].shape[0]); has = n > 0
        ms = PT[facet].max(1)
        o["true_mixed_share"] = float((ms[has] < 0.9).mean())
        o["true_mixing_tie_weighted"] = float(((1 - ms) * n)[has].sum() / n.sum())
        B = np.array(info["relations"][rd.name]["truth_blocks"])        # expected tie weight per community block
        o["true_link_share"] = float(1 - np.trace(B) / B.sum())          # orientation-free
        out["rel"][rd.name] = o
    return out


def null_b(ent, Pp, n_ent, K, rng, n_draws):
    """Delta(individual - blocks) when the truth is the fitted blocks description: each entity's tie cells redrawn from
    its most probable block (pool weights sum_k theta_bk q_tk), partners' profiles unchanged."""
    Q = Pp / Pp.sum(0)[None, :]
    th0 = _em_pooled(Q)
    TH, om, post = _em_blocks(ent, Q, n_ent, th0, K)
    blk = post.argmax(1)
    W = Q @ TH.T
    sims = []
    for _ in range(n_draws):
        new_par = np.empty(len(ent), int)
        for b in range(K):
            rows = np.nonzero(blk[ent] == b)[0]
            if len(rows):
                new_par[rows] = rng.choice(len(ent), size=len(rows), replace=True, p=W[:, b] / W[:, b].sum())
        ob = option_b(ent, Pp[new_par], n_ent, K, seed=int(rng.integers(1 << 30)))
        sims.append({al: ob["all"][f"delta_individual_a{al:g}_minus_blocks"] for al in ALPHAS} |
                    {f"band_{bk}_a1": (v["delta_individual_a1_minus_blocks"] if v else None) for bk, v in ob["bands"].items()})
    return sims


def unit_null(task):
    a, K_, r_, g, dirs = task
    os.environ["M1_ALIGNED"] = "1"
    from . import aggregate as AG
    AG.ALIGNED = True
    from . import measures as M
    d = sorted(dirs)[0]
    f = AG.load_fit(d)
    rds = AG._rds_of(f["job"]); U, Z = AG.load_UZ(d)
    rel = {x: tuple(v) for x, v in f["result"]["relations"].items()}
    P = {ff: v["P"] for ff, v in M.weighted_memberships(U, Z, rel).items()}
    K = next(iter(P.values())).shape[1]
    rng = np.random.default_rng(1000 + g)
    out = {"approach": a, "group": g, "rel": {}}
    for rd, side in _single(rds):
        ent, Pp, n_ent = _setup(rd, P, side)
        sims = null_b(ent, Pp, n_ent, K, rng, N_NULL)
        out["rel"][rd.name] = {"facet": rd.row_facet if side == "row" else rd.col_facet, "null": sims}
    return out


def _ms(v):
    v = [x for x in v if x is not None]
    if not v:
        return None
    return {"mean": float(np.mean(v)), "se": float(np.std(v, ddof=1) / np.sqrt(len(v))) if len(v) > 1 else None, "n": len(v)}


def summarise(worlds, nulls):
    S = {"worlds": {}, "null": {}}
    arms = sorted({w["arm"] for w in worlds})
    for arm in arms:
        ws = [w for w in worlds if w["arm"] == arm]
        rels = sorted({r for w in ws for r in w["rel"]})
        S["worlds"][arm] = {}
        for r in rels:
            c = {"n_worlds": len(ws)}
            for k in ("true_mixed_share", "true_mixing_tie_weighted", "true_link_share"):
                c[k] = _ms([w["rel"][r][k] for w in ws if r in w["rel"]])
            for lab in ("fitted", "true"):
                c[lab] = {"A": {nm: _ms([w["rel"][r][lab]["A"][nm]["spread_ratio"] for w in ws if r in w["rel"] and w["rel"][r][lab]["A"].get(nm)]) for nm in N_MINS},
                          "B_blocks_minus_pooled": _ms([w["rel"][r][lab]["B"]["all"]["delta_blocks_minus_pooled"] for w in ws if r in w["rel"]]),
                          "B_indiv_minus_blocks": {al: _ms([w["rel"][r][lab]["B"]["all"][f"delta_individual_a{al:g}_minus_blocks"] for w in ws if r in w["rel"]]) for al in ALPHAS},
                          "B_excess": {al: _ms([w["rel"][r][lab]["B_excess"][f"a{al:g}"] for w in ws if r in w["rel"]]) for al in ALPHAS},
                          "B_band_a1": {bk: _ms([(w["rel"][r][lab]["B"]["bands"][bk] or {}).get("delta_individual_a1_minus_blocks") for w in ws if r in w["rel"]])
                                        for bk in ws[0]["rel"][r][lab]["B"]["bands"]}}
            S["worlds"][arm][r] = c
    for a in sorted({u["approach"] for u in nulls}):
        us = [u for u in nulls if u["approach"] == a]
        S["null"][f"approach_{a}"] = {}
        for r in sorted({r for u in us for r in u["rel"]}):
            sims = [s for u in us for s in u["rel"][r]["null"]]
            c = {}
            for al in ALPHAS:
                v = np.array([s[al] for s in sims])
                c[f"a{al:g}"] = {"mean": float(v.mean()), "q95": float(np.quantile(v, 0.95)), "max": float(v.max()), "n": len(v)}
            for bk in [k for k in sims[0] if str(k).startswith("band_")]:
                v = np.array([s[bk] for s in sims if s[bk] is not None])
                c[bk] = {"mean": float(v.mean()), "q95": float(np.quantile(v, 0.95)), "max": float(v.max()), "n": len(v)} if len(v) else None
            S["null"][f"approach_{a}"][r] = c
    return S


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--workers", type=int, default=10)
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    tasks = world_dirs()
    if a.limit:
        tasks = tasks[:a.limit]
    print(len(tasks), "planted worlds", flush=True)
    with Pool(a.workers) as p:
        worlds = p.map(unit_world, tasks)
    os.environ["M1_ALIGNED"] = "1"
    from .stage2_readings import stage2_cells
    ntasks = [t for t in stage2_cells() if t[1] == 4]
    if a.limit:
        ntasks = ntasks[:2]
    with Pool(a.workers) as p:
        nulls = p.map(unit_null, ntasks)
    S = summarise(worlds, nulls)
    json.dump({"summary": S, "worlds": worlds, "nulls": nulls}, open(a.out, "w"), default=float)
    print("written", a.out)


if __name__ == "__main__":
    main()
