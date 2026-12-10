# Soft measurements for single-relation facets (journals, organisations): options A and B of RL-542, approved by the
# owner 2026-12-10 ("yes, run options A and B on the saved fits"; RL-543). Saved stage-2 K-4 fits only, no new main fits.
# They replace the main-community (argmax) partner labels of GLOSSARY term 12 by the partners' full weighted profiles.
#
# Set-up. One relational matrix X_r with a single-relation facet s (journals in article×journal; organisations in
# article×affiliation, approach 2, or author×affiliation, approach 1). Tie cell t = a visible non-zero cell, joining entity
# j(t) of s with partner i(t) (article or author). Partner profile p_i = the partner's fitted weighted membership (K shares,
# sum 1; GLOSSARY "Column weights"). The facet's own fitted profile is NOT used (for a single-relation facet it is the part
# that a community link and mixed memberships exchange). Tie cells are counted, not weighted by their values (as in term 12).
#
# (A) SOFT HOMOGENEITY. Entity j's partner profile m_j = mean of p_i(t) over its tie cells. Grouping (label only): g_j =
# largest share of m_j. Block mean mbar_g = mean of p over all tie cells of the entities in g. Spread
# S = sum_j n_j ||m_j - mbar_g(j)||^2 over entities with n_j >= n_min. Link-only reference: every entity's n_j tie cells
# redrawn (with replacement) from the pooled tie cells of its block, entities re-grouped by the largest share of the redrawn
# m_j, S recomputed (100 draws), so the reference carries the selection effect of grouping by one's own tie cells.
# Soft spread ratio = S / mean reference S (about 1: entities differ no more than one partner distribution per block
# makes them differ; > 1: entity-level heterogeneity); p = share of reference draws >= S. Soft cross share =
# sum_j n_j (1 - m_j[g_j]) / sum_j n_j.
#
# (B) HELD-OUT COMPARISON OF TWO DESCRIPTIONS. Each tie cell is a draw of a partner: community k ~ theta (entity's
# distribution over the partners' communities), then partner i ~ q_ik = p_ik / Z_k, Z_k = sum over all tie cells of
# p_i(t)k. Likelihood of tie cell t: sum_k theta_k q_i(t)k (partner propensity terms cancel between descriptions).
#   (0) pooled: one theta for all entities (no structure; scale reference);
#   (i) blocks: K blocks with weights omega_b and distributions theta_b; each entity belongs to one block (posterior from
#       its visible cells) = "pure entities + community links" (stochastic blockmodel form, Holland, Laskey & Leinhardt
#       1983); blocks initialised at 0.7 e_b + 0.3 theta_0 (block b = entities tied mainly to community b);
#   (ii) individual: each entity its own theta_j, MAP with a Dirichlet pseudo-count alpha * theta_0 (alpha 1; 0.5 and 5
#       beside) = "mixed entities, diagonal core matrix".
# 5 folds over tie cells (hidden 20 %, fixed seed); fitted on visible cells (EM), scored on hidden cells: mean log-likelihood
# per hidden tie cell. Delta(ii - i) > 0: individual distributions predict hidden ties better (entity-level
# heterogeneity beyond K blocks); < 0: blocks predict better (homogeneous within blocks, compatible with community links).
# Delta(i - 0) = how much the block structure itself adds (scale). By tie-count band of the entity (all its tie cells):
# 1, 2-4, 5-9, >= 10. Caveat: the partners' profiles come from main fits that saw these tie cells (article×journal has no
# hidden cells; affiliation hidden cells are not used here), and those fits describe entities as mixed (diagonal core).
# Summaries: per approach and relation, mean over seeds per hold-out group, mean +- SE over the 10 groups, seed SD.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.soft_single_relation --out fit/results/stage2/soft_single_relation.json
import os, sys
os.environ.setdefault("M1_ALIGNED", "1")
import argparse, json
from collections import defaultdict
from multiprocessing import Pool
import numpy as np

N_MINS = (2, 5, 10)
BANDS = ((1, 1), (2, 4), (5, 9), (10, 10 ** 9))
ALPHAS = (0.5, 1.0, 5.0)
N_FOLDS, N_SIMS, EM_ITERS, TOL = 5, 100, 500, 1e-8


def _setup(rd, P, side):
    if side == "row":
        ent, par, pf, n_ent = rd.tie_row, rd.tie_col, rd.col_facet, rd.shape[0]
    else:
        ent, par, pf, n_ent = rd.tie_col, rd.tie_row, rd.row_facet, rd.shape[1]
    return np.asarray(ent), P[pf][np.asarray(par)], n_ent


# ------------------------------------------------------------------------------------------------ (A)
def _spread(ent_idx, Pp, n, K):
    """ent_idx: tie cell -> selected entity index (0..N-1); returns S, groups, soft cross share."""
    N = len(n)
    m = np.zeros((N, K)); np.add.at(m, ent_idx, Pp); m /= n[:, None]
    g = m.argmax(1)
    S = 0.0
    for b in range(K):
        sel = g == b
        if not sel.any():
            continue
        cells = sel[ent_idx]
        mbar = Pp[cells].mean(0)
        S += float((n[sel] * ((m[sel] - mbar) ** 2).sum(1)).sum())
    cross = float((n * (1 - m[np.arange(N), g])).sum() / n.sum())
    return S, g, cross


def option_a(ent, Pp, n_ent, K, seed=0):
    rng = np.random.default_rng(seed)
    n_all = np.bincount(ent, minlength=n_ent)
    out = {}
    for nm in N_MINS:
        keep = np.nonzero(n_all >= nm)[0]
        if len(keep) < 2 * K:
            out[nm] = None; continue
        pos = -np.ones(n_ent, int); pos[keep] = np.arange(len(keep))
        cm = pos[ent] >= 0
        eidx, P_sel = pos[ent][cm], Pp[cm]
        n = np.bincount(eidx, minlength=len(keep)).astype(float)
        S, g, cross = _spread(eidx, P_sel, n, K)
        # reference: redraw each entity's tie cells from its block's pool
        order = np.argsort(eidx, kind="stable")
        pools = {b: np.nonzero(g[eidx] == b)[0] for b in range(K)}
        refs = []
        rep_e = np.repeat(np.arange(len(keep)), n.astype(int))
        for _ in range(N_SIMS):
            draw = np.empty(len(rep_e), int)
            for b in range(K):
                rows = np.nonzero(g[rep_e] == b)[0]
                if len(rows):
                    draw[rows] = rng.choice(pools[b], size=len(rows), replace=True)
            Sb, _, _ = _spread(rep_e, P_sel[draw], n, K)
            refs.append(Sb)
        refs = np.array(refs)
        out[nm] = {"entities": int(len(keep)), "tie_cells": int(n.sum()), "S": S, "S_ref_mean": float(refs.mean()),
                   "spread_ratio": float(S / refs.mean()) if refs.mean() > 0 else None,
                   "p": float((refs >= S).mean()), "soft_cross_share": cross}
    return out


# ------------------------------------------------------------------------------------------------ (B)
def _em_pooled(Q):
    th = np.full(Q.shape[1], 1.0 / Q.shape[1])
    for _ in range(EM_ITERS):
        r = th * Q; r /= r.sum(1, keepdims=True)
        new = r.sum(0) / len(Q)
        if np.abs(new - th).max() < TOL:
            th = new; break
        th = new
    return th


def _em_individual(ent, Q, n_ent, th0, alpha):
    K = Q.shape[1]
    T = np.tile(th0, (n_ent, 1))
    nv = np.bincount(ent, minlength=n_ent).astype(float)
    for _ in range(EM_ITERS):
        r = T[ent] * Q; r /= r.sum(1, keepdims=True)
        acc = np.zeros((n_ent, K)); np.add.at(acc, ent, r)
        new = (acc + alpha * th0) / (nv + alpha)[:, None]
        if np.abs(new - T).max() < TOL:
            T = new; break
        T = new
    return T


def _em_blocks(ent, Q, n_ent, th0, K):
    TH = 0.7 * np.eye(K) + 0.3 * th0[None, :]
    om = np.full(K, 1.0 / K)
    prev = -np.inf
    for _ in range(EM_ITERS):
        L = np.log(np.clip(Q @ TH.T, 1e-300, None))           # (cells, blocks)
        LJ = np.zeros((n_ent, K)); np.add.at(LJ, ent, L)
        LJ += np.log(np.clip(om, 1e-300, None))
        mx = LJ.max(1, keepdims=True); post = np.exp(LJ - mx); post /= post.sum(1, keepdims=True)
        ll = float((mx[:, 0] + np.log(np.exp(LJ - mx).sum(1))).sum())
        pc = post[ent]                                          # (cells, blocks)
        newTH = np.zeros((K, K))
        for b in range(K):
            r = TH[b] * Q; r /= r.sum(1, keepdims=True)
            newTH[b] = (pc[:, b:b + 1] * r).sum(0) + 1e-6 * th0
        TH = newTH / newTH.sum(1, keepdims=True)
        has = np.bincount(ent, minlength=n_ent) > 0
        om = post[has].sum(0) / has.sum()
        if ll - prev < 1e-7 * abs(ll):
            break
        prev = ll
    # final posterior with the final parameters
    L = np.log(np.clip(Q @ TH.T, 1e-300, None))
    LJ = np.zeros((n_ent, K)); np.add.at(LJ, ent, L); LJ += np.log(np.clip(om, 1e-300, None))
    post = np.exp(LJ - LJ.max(1, keepdims=True)); post /= post.sum(1, keepdims=True)
    return TH, om, post


def option_b(ent, Pp, n_ent, K, seed=0):
    Zk = Pp.sum(0)
    Q = Pp / Zk[None, :]
    n_all = np.bincount(ent, minlength=n_ent)
    band_of_cell = np.full(len(ent), -1)
    for bi, (lo, hi) in enumerate(BANDS):
        band_of_cell[(n_all[ent] >= lo) & (n_all[ent] <= hi)] = bi
    rng = np.random.default_rng(seed)
    fold = rng.permutation(np.arange(len(ent)) % N_FOLDS)
    ll = {m: np.zeros(len(ent)) for m in ("pooled", "blocks") + tuple(f"individual_a{a:g}" for a in ALPHAS)}
    block_share = []
    for f in range(N_FOLDS):
        v, h = fold != f, fold == f
        th0 = _em_pooled(Q[v])
        ll["pooled"][h] = np.log(Q[h] @ th0)
        TH, om, post = _em_blocks(ent[v], Q[v], n_ent, th0, K)
        ll["blocks"][h] = np.log(((post[ent[h]] @ TH) * Q[h]).sum(1))
        block_share.append(om.tolist())
        for a in ALPHAS:
            T = _em_individual(ent[v], Q[v], n_ent, th0, a)
            ll[f"individual_a{a:g}"][h] = np.log((T[ent[h]] * Q[h]).sum(1))
    out = {"tie_cells": int(len(ent)), "entities": int((n_all > 0).sum()), "block_weights_mean": np.mean(block_share, 0).tolist(),
           "all": {}, "bands": {}}
    def summ(mask):
        if mask.sum() == 0:
            return None
        d = {m: float(ll[m][mask].mean()) for m in ll}
        d["delta_blocks_minus_pooled"] = d["blocks"] - d["pooled"]
        for a in ALPHAS:
            d[f"delta_individual_a{a:g}_minus_blocks"] = d[f"individual_a{a:g}"] - d["blocks"]
        d["cells"] = int(mask.sum())
        return d
    out["all"] = summ(np.ones(len(ent), bool))
    for bi, (lo, hi) in enumerate(BANDS):
        out["bands"][f"{lo}-{hi if hi < 10 ** 9 else 'inf'}"] = summ(band_of_cell == bi)
    return out


# ------------------------------------------------------------------------------------------------ per fit
def per_fit(U, Z, rds, rel):
    from . import measures as M
    from .community_link_readings import single_relation_relations
    wm = M.weighted_memberships(U, Z, rel)
    P = {f: wm[f]["P"] for f in wm}
    K = next(iter(P.values())).shape[1]
    out = {}
    for rd, side in single_relation_relations(rds):
        facet = rd.row_facet if side == "row" else rd.col_facet
        if facet not in ("journal", "journ", "affiliation", "affil", "organisation", "org") and "journ" not in facet \
                and "affil" not in facet and "org" not in facet:
            continue
        ent, Pp, n_ent = _setup(rd, P, side)
        out[rd.name] = {"facet": facet, "A": option_a(ent, Pp, n_ent, K), "B": option_b(ent, Pp, n_ent, K)}
    return out


def unit(task):
    a, K, r_, g, dirs = task
    from .aggregate import load_fit, _rds_of, load_UZ
    rows = []
    for d in dirs:
        f = load_fit(d)
        if not f["result"]["converged"]:
            continue
        rds = _rds_of(f["job"]); U, Z = load_UZ(d)
        o = per_fit(U, Z, rds, {x: tuple(v) for x, v in f["result"]["relations"].items()})
        rows.append({"seed": f["job"]["seed"], "rel": o})
    return {"approach": a, "K": K, "group": g, "rows": rows}


def _gms(groups):
    """groups: list of per-group lists of seed values -> mean +- SE over group means, seed SD (mean within-group SD)."""
    gm = [np.mean(v) for v in groups if len(v)]
    sd = [np.std(v, ddof=1) for v in groups if len(v) > 1]
    if not gm:
        return None
    return {"mean": float(np.mean(gm)), "se": float(np.std(gm, ddof=1) / np.sqrt(len(gm))) if len(gm) > 1 else None,
            "seed_sd": float(np.mean(sd)) if sd else None, "groups": len(gm)}


def summarise(units):
    S = {}
    for a in sorted({u["approach"] for u in units}):
        us = [u for u in units if u["approach"] == a]
        rels = sorted({r for u in us for x in u["rows"] for r in x["rel"]})
        S[f"approach_{a}"] = {}
        for r in rels:
            c = {"A": {}, "B": {"all": {}, "bands": {}}}
            for nm in N_MINS:
                c["A"][nm] = {k: _gms([[x["rel"][r]["A"][nm][k] for x in u["rows"] if r in x["rel"] and x["rel"][r]["A"].get(nm)]
                                       for u in us]) for k in ("spread_ratio", "p", "soft_cross_share", "entities", "tie_cells")}
            keys = ["delta_blocks_minus_pooled"] + [f"delta_individual_a{al:g}_minus_blocks" for al in ALPHAS] + ["cells"]
            c["B"]["all"] = {k: _gms([[x["rel"][r]["B"]["all"][k] for x in u["rows"] if r in x["rel"]] for u in us]) for k in keys}
            for band in us[0]["rows"][0]["rel"][r]["B"]["bands"]:
                c["B"]["bands"][band] = {k: _gms([[x["rel"][r]["B"]["bands"][band][k] for x in u["rows"]
                                                   if r in x["rel"] and x["rel"][r]["B"]["bands"][band]] for u in us]) for k in keys}
            c["facet"] = us[0]["rows"][0]["rel"][r]["facet"]
            S[f"approach_{a}"][r] = c
    return S


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--workers", type=int, default=10)
    ap.add_argument("--limit", type=int, default=0, help="test: first N cells only")
    a = ap.parse_args()
    from .stage2_readings import stage2_cells
    tasks = [t for t in stage2_cells() if t[1] == 4]
    if a.limit:
        tasks = tasks[:a.limit]
    with Pool(a.workers) as p:
        units = p.map(unit, tasks)
    S = summarise(units)
    json.dump({"summary": S, "units": units}, open(a.out, "w"), default=float)
    print("written", a.out)


if __name__ == "__main__":
    main()
