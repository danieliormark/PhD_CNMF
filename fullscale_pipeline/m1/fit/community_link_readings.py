# Community links vs mixed memberships: seesaw reading and admissible-link range / homogeneity reading (ticket 107;
# owner 2026-12-05: "I agree with the proposed agenda"; design doc 2026-12-05; GLOSSARY "Ties, community links and mixed
# memberships — terminology" terms 1-12 and E13; RL-504). Saved fits only; descriptive readings, no decision rule.
#
# Terms (GLOSSARY): tie = non-zero data cell x_ij; reconstructed tie weight = model cell xhat_ij; community link =
# off-diagonal core cell Z^(r)_kl (one relation); mixed membership = weighted membership row p_i with several non-negligible
# shares; single-relation facet = facet in one relation only (parents, organisations, journals).
#
# (1) SEESAW READING (facets in several relations). Per fit and relation r: K x K between-community tie weight, data
#     D_r[k,l] = sum over visible ties x_ij p_ik q_jl and reconstruction R_r[k,l] = sum over the cells the loss sees
#     xhat_ij p_ik q_jl, each divided by its own total (fit/stage2_crossing_ties.pair_matrices, soft form). Pair rebuild
#     ratio beta_r{k,l} = (R[k,l] + R[l,k]) / (D[k,l] + D[l,k]) for unordered pairs k != l. Seesaw score for pair {k,l},
#     relation r and another relation r' sharing a facet with r: s = min(1 - beta_r, beta_r' - 1) (> 0 only if the pair is
#     under-rebuilt in r and over-rebuilt in r'). Numbering: real fits — aligned numbering (M1_ALIGNED=1; within-fit
#     alignment, decided 2026-11-17), so {k,l} names the same communities in every relation of a fit; planted fits — each
#     facet's fitted communities mapped to the planted communities by its own Hungarian assignment (cosine of weighted
#     membership columns, fitted vs planted), so pairs are in planted numbering and planted pairs are {0,1}, {2,3}.
#     Relation-level soft closure ratio beside (E10): (1 - trace R) / (1 - trace D).
# (2) ADMISSIBLE-LINK RANGE AND HOMOGENEITY (single-relation facets). Per fit, relation with a single-relation facet s,
#     entities of s with >= n_min visible tie cells (n_min 2 / 5 / 10): partner community of a tie cell = main community
#     (largest weighted membership) of its other end; main partner community k_j = community with most of the entity's tie
#     cells (ties: first); cross count x_j = tie cells to other partner communities; pure = x_j = 0. Per k: N_k entities,
#     tie cells sum n, pooled cross share mu_k = sum x / sum n, pure count Z_obs, dispersion index
#     phi_k = sum_j (x_j - n_j mu_k)^2 / (n_j mu_k (1 - mu_k)) / (N_k - 1), read against its mean under a simulated
#     link-only (homogeneous) reading that repeats the classification by main partner community (100 simulations;
#     phi ratio = phi_k / simulated mean; p = share of simulations >= phi_k) — the binomial value 1 is not the reference,
#     because classifying entities by their own tie cells truncates their cross counts. Largest admissible community link
#     lambda_max(k) = largest lambda with P(Z >= Z_obs) >= 0.05 under the link-only reading (Z ~ Poisson-binomial with
#     P(member j pure) = (1 - lambda)^{n_j} + sum_{l != k} (lambda c_l)^{n_j}, c = members' pooled cross distribution;
#     exact for N_k <= 60, normal with continuity correction above; Z_obs = 0 -> 1, no bound). Share of k's
#     cross-community tie cells compatible with a community link = min(lambda_max, mu_k) / mu_k.
#     Caveats: tie cells counted, not weighted; argmax partner communities.
#     Planted fits: the true community-link share of a pure member of planted community k of facet s is stored beside,
#     L_k = sum_{l != k} B[k,l] / sum_l B[k,l] with B the true block weights (s's side as rows).
# Summaries: real fits — per approach (K 4, stage-2 cells): mean over seeds per group, mean +- SE over the 10 groups, seed
# SD; planted — mean +- SE over the 5 world seeds per arm x carrier x rho.
# RL-512 (review of the absorption brief, RL-510/511): beta is now the ratio of pair-attributed absolute amounts
# (reconstructed / data tie weight over the loss cells), beta_share the RL-504 ratio of shares kept beside it; pairs
# with an attributed tie count below MIN_PAIR_TIES get no beta; --shares rownorm attributes with row-normalised loadings
# instead of membership shares (sensitivity); --stage picks the planted stage directory.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.community_link_readings --source stage2 --out fit/results/stage2/community_link_readings.json
#                                PYTHONPATH=. python -m fit.community_link_readings --source planted --out fit/results/planted_offdiag/community_link_readings.json
import os, sys
_src = sys.argv[sys.argv.index("--source") + 1] if "--source" in sys.argv else "stage2"
os.environ["M1_ALIGNED"] = "1" if _src == "stage2" else "0"
import argparse, glob, json, math
from collections import defaultdict
from multiprocessing import Pool
import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.stats import norm

N_MINS = (2, 5, 10)
ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits"


# ------------------------------------------------------------------------------------------------ (1) seesaw
MIN_PAIR_TIES = 25      # RL-511/512 (review point 4): no beta when the pair's attributed tie count is below this
                        # (relative Poisson error of the denominator > 1/sqrt(25) = 0.2, five times the no-link yardstick)


def pair_blocks(U, Z, rd, Pa, Pb, ma=None, mb=None):
    """beta (primary, RL-512) = pair-attributed reconstructed tie weight / pair-attributed data tie weight, both over the
    loss cells Omega_r (review point 4: absolute amounts); beta_share = the RL-504 form, a ratio of shares of the two
    totals (= beta x T_X / T_Xhat). Pairs with attributed tie count < MIN_PAIR_TIES get no beta (NaN)."""
    from .stage2_closure import recon_kk
    r, c, v = rd.tie_row, rd.tie_col, rd.tie_val
    D = (Pa[r] * v[:, None]).T @ Pb[c]                    # data tie weight attributed to (k, l), visible ties
    C = Pa[r].T @ Pb[c]                                   # attributed tie count (ties unweighted)
    R = recon_kk(U, Z, rd, Pa, Pb)                        # reconstructed tie weight attributed to (k, l), over Omega_r
    TX, TR = float(D.sum()), float(R.sum())
    if ma is not None:                                    # fitted column c of a facet -> reference community m[c]
        D2, R2, C2 = np.zeros_like(D), np.zeros_like(R), np.zeros_like(C)
        D2[np.ix_(ma, mb)] = D; R2[np.ix_(ma, mb)] = R; C2[np.ix_(ma, mb)] = C; D, R, C = D2, R2, C2
    K = len(D); beta = np.full((K, K), np.nan); beta_sh = np.full((K, K), np.nan); dsh = np.zeros((K, K))
    npair = np.zeros((K, K))
    for k in range(K):
        for l in range(k + 1, K):
            d = D[k, l] + D[l, k]; dsh[k, l] = dsh[l, k] = d / TX; npair[k, l] = npair[l, k] = C[k, l] + C[l, k]
            if d > 0 and npair[k, l] >= MIN_PAIR_TIES:
                beta[k, l] = beta[l, k] = (R[k, l] + R[l, k]) / d
                beta_sh[k, l] = beta_sh[l, k] = ((R[k, l] + R[l, k]) / TR) / (d / TX)
    db, rb = 1 - np.trace(D) / TX, 1 - np.trace(R) / TR
    return {"beta": beta.tolist(), "beta_share": beta_sh.tolist(), "data_pair_share": dsh.tolist(),
            "pair_tie_count": npair.tolist(), "recon_to_data_total": TR / TX,
            "closure_soft": float(rb / db) if db > 0 else None}


def shared_facet_pairs(rds):
    """Ordered (r, r', shared facet) for relations sharing a facet."""
    fac = {rd.name: {rd.row_facet, rd.col_facet} for rd in rds}
    out = []
    for r in fac:
        for r2 in fac:
            if r != r2 and fac[r] & fac[r2]:
                out.append((r, r2, sorted(fac[r] & fac[r2])[0]))
    return out


def seesaw_scores(beta, pairs_rr, K):
    """List of (r, r', facet, k, l, s, beta_r, beta_r')."""
    out = []
    for r, r2, f in pairs_rr:
        B1, B2 = np.array(beta[r]), np.array(beta[r2])
        for k in range(K):
            for l in range(k + 1, K):
                b1, b2 = B1[k, l], B2[k, l]
                if np.isfinite(b1) and np.isfinite(b2):
                    out.append((r, r2, f, k, l, float(min(1 - b1, b2 - 1)), float(b1), float(b2)))
    return out


# ------------------------------------------------------------------------------- (2) single-relation facets
def _pb_tail(p, z):
    """P(Z >= z), Z ~ Poisson-binomial(p)."""
    if z <= 0:
        return 1.0
    if len(p) <= 60:
        dist = np.zeros(len(p) + 1); dist[0] = 1.0
        for q in p:
            dist[1:] = dist[1:] * (1 - q) + dist[:-1] * q; dist[0] *= (1 - q)
        return float(dist[z:].sum())
    mu = p.sum(); sd = math.sqrt(max((p * (1 - p)).sum(), 1e-12))
    return float(1 - norm.cdf((z - 0.5 - mu) / sd))


def lambda_max(n, z_obs, c=None, alpha=0.05):
    """Largest lambda with P(Z >= z_obs) >= alpha; P(member j pure) = (1 - lambda)^n_j + sum_l (lambda c_l)^n_j
    (all tie cells in the main partner community, or all in one other community l; c = the members' pooled distribution
    of cross-community tie cells over the other communities)."""
    if z_obs == 0:
        return 1.0
    c = np.zeros(0) if c is None else np.asarray(c, float)
    f = lambda lam: _pb_tail(np.clip((1 - lam) ** n + sum((lam * cl) ** n for cl in c), 0, 1), z_obs)
    if f(0.999999) >= alpha:
        return 1.0
    lo, hi = 0.0, 0.999999
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        if f(mid) >= alpha: lo = mid
        else: hi = mid
    return lo


def _classify(C):
    n = C.sum(1); kj = C.argmax(1); x = n - C[np.arange(len(C)), kj]
    return n, kj, x


def _phi(n, x, mu):
    N = len(n)
    if N < 2 or not 0 < mu < 1:
        return None
    return float(((x - n * mu) ** 2 / (n * mu * (1 - mu))).sum() / (N - 1))


def single_relation(rd, P, single, K, n_sims=100, seed=0):
    """single: 'row' or 'col' (the single-relation facet's side). Dispersion reference: simulation of the link-only
    (homogeneous) reading — each selected entity's tie cells redrawn from its main partner community's pooled partner
    distribution, entities re-classified by their main partner community as in the data — so the reference includes
    the selection effect of classifying entities by their own tie cells."""
    if single == "row":
        ent, par, n_ent, pf = rd.tie_row, rd.tie_col, rd.shape[0], rd.col_facet
    else:
        ent, par, n_ent, pf = rd.tie_col, rd.tie_row, rd.shape[1], rd.row_facet
    pm = P[pf].argmax(1)
    C = np.zeros((n_ent, K)); np.add.at(C, (ent, pm[par]), 1.0)
    n, kj, x = _classify(C); has = n > 0
    rng = np.random.default_rng(seed)
    out = {"entities_with_ties": int(has.sum()), "tie_cells": float(n.sum()), "by_n_min": {}}
    for nm in N_MINS:
        sel = np.nonzero(n >= nm)[0]
        res = {"entity_share": float(len(sel) / has.sum()), "tie_cell_share": float(n[sel].sum() / n.sum()), "k": {}}
        Cs_, ns, kjs, xs = C[sel], n[sel], kj[sel], x[sel]
        pis = {k: Cs_[kjs == k].sum(0) / max(Cs_[kjs == k].sum(), 1e-300) for k in range(K)}
        sims = defaultdict(list)
        for _ in range(n_sims):
            Cb = np.zeros_like(Cs_)
            for k in range(K):
                m = kjs == k
                if m.any():
                    Cb[m] = rng.multinomial(ns[m].astype(np.int64), pis[k])
            nb, kb, xb = _classify(Cb)
            for k in range(K):
                m = kb == k
                if m.sum() >= 2:
                    mu_b = xb[m].sum() / nb[m].sum(); ph = _phi(nb[m], xb[m], mu_b)
                    if ph is not None:
                        sims[k].append(ph)
        for k in range(K):
            m = kjs == k
            Nk = int(m.sum())
            if Nk < 2:
                continue
            nn, xx = ns[m], xs[m]
            mu = float(xx.sum() / nn.sum())
            phi = _phi(nn, xx, mu)
            zo = int((xx == 0).sum())
            cross = Cs_[m].sum(0); cross[k] = 0; cdist = np.delete(cross, k) / max(cross.sum(), 1e-300)
            lm = lambda_max(nn, zo, cdist)
            ph0 = float(np.mean(sims[k])) if sims[k] else None
            res["k"][k] = {"N": Nk, "tie_cells": float(nn.sum()), "mu": mu, "pure": zo, "pure_share": zo / Nk, "phi": phi,
                           "phi_null_mean": ph0, "phi_ratio": (phi / ph0) if (phi is not None and ph0) else None,
                           "phi_p": float(np.mean(np.array(sims[k]) >= phi)) if (phi is not None and sims[k]) else None,
                           "lambda_max": lm, "link_compatible_share": (min(lm, mu) / mu) if mu > 0 else None}
        ks = list(res["k"].values())
        w = np.array([v["tie_cells"] for v in ks])
        if len(w):
            def agg(key):
                vals = [(v[key], wt) for v, wt in zip(ks, w) if v[key] is not None]
                return float(np.average([a for a, _ in vals], weights=[b for _, b in vals])) if vals else None
            res["tie_weighted"] = {key: agg(key) for key in ("mu", "phi", "phi_null_mean", "phi_ratio", "lambda_max",
                                                             "link_compatible_share", "pure_share")}
            res["phi_p_min"] = min((v["phi_p"] for v in ks if v["phi_p"] is not None), default=None)
        out["by_n_min"][nm] = res
    return out


def single_relation_relations(rds):
    cnt = defaultdict(int)
    for rd in rds:
        cnt[rd.row_facet] += 1; cnt[rd.col_facet] += 1
    out = []
    for rd in rds:
        if rd.row_facet != rd.col_facet:
            if cnt[rd.row_facet] == 1: out.append((rd, "row"))
            elif cnt[rd.col_facet] == 1: out.append((rd, "col"))
    return out


# ------------------------------------------------------------------------------------------------ per fit
SHARES = os.environ.get("M1_CLR_SHARES", "weighted")   # "weighted" = membership shares p (GLOSSARY term 14); "rownorm" = row-normalised loadings
                        # U_ic / sum_d U_id (review point 5, sensitivity of the attribution; RL-512)


def per_fit(U, Z, rds, rel, maps=None):
    from . import measures as M
    wm = M.weighted_memberships(U, Z, rel)
    P = {f: wm[f]["P"] for f in wm}
    if SHARES == "rownorm":
        P = {f: U[f] / np.maximum(U[f].sum(1, keepdims=True), 1e-300) for f in P}
    K = next(iter(P.values())).shape[1]
    out = {"seesaw": {}, "single": {}}
    for rd in rds:
        ma = maps[rd.row_facet] if maps else None; mb = maps[rd.col_facet] if maps else None
        out["seesaw"][rd.name] = pair_blocks(U, Z, rd, P[rd.row_facet], P[rd.col_facet], ma, mb)
    for rd, side in single_relation_relations(rds):
        out["single"][rd.name] = single_relation(rd, P, side, K)
        out["single"][rd.name]["facet"] = rd.row_facet if side == "row" else rd.col_facet
    out["shared_pairs"] = shared_facet_pairs(rds)
    out["K"] = K
    return out


def unit_stage2(task):
    a, K, r_, g, dirs = task
    from .aggregate import load_fit, _rds_of, load_UZ
    rows = []
    for d in dirs:
        f = load_fit(d)
        if not f["result"]["converged"]:
            continue
        rds = _rds_of(f["job"]); U, Z = load_UZ(d)
        o = per_fit(U, Z, rds, {x: tuple(v) for x, v in f["result"]["relations"].items()})
        o["seed"] = f["job"]["seed"]; rows.append(o)
    return {"approach": a, "K": K, "group": g, "rows": rows}


def unit_planted(d):
    from . import measures as M
    from .planted_offdiag import make_world
    spec = json.load(open(d + "/spec.json"))["job"]; res = json.load(open(d + "/result.json"))
    z = np.load(d + "/UZ.npz")
    U = {k[3:]: z[k].astype(np.float64) for k in z.files if k.startswith("U__")}
    Z = {k[3:]: z[k].astype(np.float64) for k in z.files if k.startswith("Z__")}
    w = spec["world"]
    rds, Ut, Zt, info = make_world(w)
    rel = {r: tuple(v) for r, v in res["relations"].items()}
    WM = M.weighted_memberships(U, Z, rel); WT = M.weighted_memberships(Ut, Zt, rel)
    maps = {}
    for f in WM:
        A = WM[f]["Y"]; B = WT[f]["Y"]
        A = A / np.maximum(np.linalg.norm(A, axis=0, keepdims=True), 1e-300); B = B / np.maximum(np.linalg.norm(B, axis=0, keepdims=True), 1e-300)
        r, c = linear_sum_assignment(-(A.T @ B)); m = np.empty(len(r), int); m[r] = c; maps[f] = m
    o = per_fit(U, Z, rds, rel, maps)
    # true community-link share of a pure member of planted community k, single-relation facet's side as rows.
    # From make_world's truth_blocks (expected tie weight per community block, computed from the UNclipped core). Not
    # from Zt: make_world clips Zt at 1e-7 after rescaling to the data's scale, and in synthetic worlds the rescaled
    # parent x child diagonal is ~7e-7, so the clipped zero cells would read as a community link of ~0.29.
    o["true_link_share"] = {}
    for rd, side in single_relation_relations(rds):
        B = np.array(info["relations"][rd.name]["truth_blocks"])
        if side == "col":
            B = B.T
        o["true_link_share"][rd.name] = (1 - np.diag(B) / B.sum(1)).tolist()
    o["world"] = w; o["dir"] = d
    o["maps"] = {f: m.tolist() for f, m in maps.items()}
    return o


# ------------------------------------------------------------------------------------------------ summaries
def _ms(v):
    v = np.array([x for x in v if x is not None and np.isfinite(x)], float)
    if not len(v):
        return None
    return {"mean": float(v.mean()), "se": float(v.std(ddof=1) / math.sqrt(len(v))) if len(v) > 1 else None, "n": int(len(v))}


def _group_ms(groups):
    """groups: list of lists (per group, values over seeds) -> mean over seeds per group, mean +- SE over groups, seed SD."""
    gm = [np.mean(g) for g in groups if len(g)]
    sd = [np.std(g, ddof=1) for g in groups if len(g) > 1]
    r = _ms(gm)
    if r:
        r["seed_sd"] = float(np.mean(sd)) if sd else None
    return r


def summarise_stage2(units):
    S = {}
    for a in sorted({u["approach"] for u in units}):
        us = [u for u in units if u["approach"] == a]
        K = us[0]["rows"][0]["K"]; rels = list(us[0]["rows"][0]["seesaw"]); prs = us[0]["rows"][0]["shared_pairs"]
        cell = {"closure_soft": {}, "beta_range": {}, "seesaw": {}, "single": {}}
        for r in rels:
            cell["closure_soft"][r] = _group_ms([[x["seesaw"][r]["closure_soft"] for x in u["rows"]] for u in us])
            cell["beta_range"][r] = {"min": _group_ms([[np.nanmin(x["seesaw"][r]["beta"]) for x in u["rows"]] for u in us]),
                                     "max": _group_ms([[np.nanmax(x["seesaw"][r]["beta"]) for x in u["rows"]] for u in us])}
        # seesaw: per fit, the largest score over pairs for each ordered relation pair; and over everything
        allmax, per_rr = [], defaultdict(list)
        for u in us:
            for x in u["rows"]:
                sc = seesaw_scores({r: x["seesaw"][r]["beta"] for r in rels}, [tuple(p) for p in prs], K)
                allmax.append(max(s[5] for s in sc))
                for (r, r2, f) in prs:
                    per_rr[f"{r}->{r2}"].append(max(s[5] for s in sc if s[0] == r and s[1] == r2))
                    per_rr[f"{r}->{r2}|all_scores"] += [s[5] for s in sc if s[0] == r and s[1] == r2]
        cell["seesaw"]["fit_max"] = {f"q{q}": float(np.percentile(allmax, q)) for q in (50, 90, 100)}
        cell["seesaw"]["per_relation_pair_fit_max"] = {k: {f"q{q}": float(np.percentile(v, q)) for q in (50, 90, 100)}
                                                       for k, v in per_rr.items() if not k.endswith("|all_scores")}
        cell["seesaw"]["all_scores"] = {k[:-11]: v for k, v in per_rr.items() if k.endswith("|all_scores")}
        for r in us[0]["rows"][0]["single"]:
            c = {"facet": us[0]["rows"][0]["single"][r]["facet"]}
            for nm in N_MINS:
                g = lambda key: _group_ms([[x["single"][r]["by_n_min"][nm]["tie_weighted"][key] for x in u["rows"]
                                            if x["single"][r]["by_n_min"][nm].get("tie_weighted") and
                                            x["single"][r]["by_n_min"][nm]["tie_weighted"][key] is not None] for u in us])
                c[nm] = {key: g(key) for key in ("mu", "phi", "phi_null_mean", "phi_ratio", "lambda_max", "link_compatible_share", "pure_share")}
                c[nm]["entity_share"] = _group_ms([[x["single"][r]["by_n_min"][nm]["entity_share"] for x in u["rows"]] for u in us])
                c[nm]["tie_cell_share"] = _group_ms([[x["single"][r]["by_n_min"][nm]["tie_cell_share"] for x in u["rows"]] for u in us])
            cell["single"][r] = c
        S[f"approach_{a}_K{K}"] = cell
    return S


def summarise_planted(rows):
    arm = lambda w: w["truth"] + ("_lambda0" if w.get("lambda_child") == 0 else "")
    by = defaultdict(list)
    for o in rows:
        w = o["world"]; by[(arm(w), w["link_relation"], w["rho"])].append(o)
    S = {"seesaw": {}, "single": {}, "null_scores": {}}
    planted = {(0, 1), (2, 3)}
    for key, os_ in sorted(by.items(), key=lambda t: str(t[0])):
        tr, lr, rho = key
        K = os_[0]["K"]; rels = list(os_[0]["seesaw"]); prs = [tuple(p) for p in os_[0]["shared_pairs"]]
        c = {}
        for r in rels:
            pb = [np.nanmean([o["seesaw"][r]["beta"][k][l] for k, l in planted]) for o in os_]
            ub = [np.nanmean([o["seesaw"][r]["beta"][k][l] for k in range(K) for l in range(k + 1, K) if (k, l) not in planted]) for o in os_]
            c[r] = {"beta_planted_pairs": _ms(pb), "beta_other_pairs": _ms(ub),
                    "closure_soft": _ms([o["seesaw"][r]["closure_soft"] for o in os_])}
        sc_pl, sc_ot = defaultdict(list), defaultdict(list)
        for o in os_:
            sc = seesaw_scores({r: o["seesaw"][r]["beta"] for r in rels}, prs, K)
            for s in sc:
                kk = f"{s[0]}->{s[1]}"
                ((sc_pl if (s[3], s[4]) in planted else sc_ot)[kk]).append(s[5])
        c["seesaw_planted_pairs"] = {k: _ms(v) for k, v in sc_pl.items()}
        c["seesaw_other_pairs_max"] = {k: float(np.max(v)) for k, v in sc_ot.items()}
        S["seesaw"]["|".join(map(str, key))] = c
        if lr == "none":
            allsc = []
            for o in os_:
                allsc += [s[5] for s in seesaw_scores({r: o["seesaw"][r]["beta"] for r in rels}, prs, K)]
            S["null_scores"][tr] = {"n": len(allsc), **{f"q{q}": float(np.percentile(allsc, q)) for q in (50, 90, 95, 99, 100)}}
        sg = {}
        for r in os_[0]["single"]:
            sg[r] = {"true_link_share_mean": _ms([float(np.mean(o["true_link_share"][r])) for o in os_])}
            for nm in N_MINS:
                tw = [o["single"][r]["by_n_min"][nm].get("tie_weighted") or {} for o in os_]
                sg[r][nm] = {k: _ms([t.get(k) for t in tw]) for k in ("mu", "phi", "phi_null_mean", "phi_ratio", "lambda_max", "link_compatible_share", "pure_share")}
        S["single"]["|".join(map(str, key))] = sg
    return S


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--source", choices=("stage2", "planted"), default="stage2")
    ap.add_argument("--out", required=True); ap.add_argument("--workers", type=int, default=10)
    ap.add_argument("--truths", default="fitted,synthetic", help="planted: truth arms (production start, density 1)")
    ap.add_argument("--shares", choices=("weighted", "rownorm"), default="weighted")
    ap.add_argument("--stage", default="planted_offdiag", help="planted: stage directory under the fit root")
    a = ap.parse_args()
    global SHARES
    SHARES = a.shares
    os.environ["M1_CLR_SHARES"] = a.shares
    if a.source == "stage2":
        from .stage2_readings import stage2_cells
        tasks = [t for t in stage2_cells() if t[1] == 4]
        with Pool(a.workers) as p:
            units = p.map(unit_stage2, tasks)
        S = summarise_stage2(units)
        json.dump({"summary": S, "units": units}, open(a.out, "w"), default=float)
    else:
        want = set(a.truths.split(","))
        dirs = []
        for d in sorted(glob.glob(f"{ROOT}/{a.stage}/*")):
            if not os.path.exists(d + "/measures.json"):
                continue
            w = json.load(open(d + "/spec.json"))["job"]["world"]
            name = w["truth"] + ("_lambda0" if w.get("lambda_child") == 0 else "")
            if name in want and w["start"] == "production" and w["density"] == 1.0:
                dirs.append(d)
        print(len(dirs), "planted fits", flush=True)
        with Pool(a.workers) as p:
            rows = p.map(unit_planted, dirs)
        S = summarise_planted(rows)
        json.dump({"summary": S, "per_fit": rows}, open(a.out, "w"), default=float)
    print("written", a.out)


if __name__ == "__main__":
    main()
