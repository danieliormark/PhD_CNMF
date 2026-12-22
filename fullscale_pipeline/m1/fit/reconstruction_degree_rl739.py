"""RL-739: does the large author×article misfit (reconstruction check, RL-726/734) come disproportionately from authors with
one article? Owner: "I wonder if the fact that most authors have one article could have affected high author*article misfit?"
-> proposed decomposition; owner: "yes, run the decomposition".
The observed and reconstructed contingency tables of author×article are sums over authors (rows):
  observed       M  = sum_i p_i (x_i P_article)            reconstructed  Mh = sum_i p_i (u_i Z U_article' P_article)
Authors are split by their number of articles in author×article: one article (g1) vs two or more (g2). For group g:
  D_g[k,l] = 100 * (M_g[k,l] / total(M) - Mh_g[k,l] / total(Mh))   (percentage points of the full table total)
so that D = D_g1 + D_g2 exactly, and the total misfit splits as Delta = sum over cells with D > 0 of (D_g1 + D_g2).
Also per group: share of the observed and reconstructed table totals; the group's own relative misfit in a cell,
(M_g / total(M) - Mh_g / total(Mh)) / (M_g / total(M)); the group's own total misfit when its two tables are each divided by
their own totals (sum of positive differences), as a size-free comparison. Ranges over the 94 other dominant-mode fits
(communities aligned to seed 97 by M.match), minor-mode beside.
Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/reconstruction_degree_rl739.py
  -> RDS _analysis/reconstruction_rl726/degree_rl739.json"""
import os, json, glob
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import scipy.sparse as sp
from fit import measures as M
from fit.aggregate import load_fit, load_UZ, _rds_of

ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4"; O = ROOT + "/_analysis/reconstruction_rl726/"
SEED = 97; MINOR = {11, 31, 72, 79, 89}; REL = "author_article"
DATA_KEYS = ("journal_multiplier", "semantic_split", "drop", "use_journal", "binary", "log_damping", "mass_weights",
             "semantic_pull", "child_child", "journal_form", "journal_mass", "swap_p")
dirs, jobs = {}, {}
for d in glob.glob(ROOT + "/*/"):
    if os.path.exists(d + "spec.json"):
        j = json.load(open(d + "spec.json"))["job"]
        if j["approach"] == 1 and not (j.get("arm") or {}).get("swap"): dirs[j["seed"]] = d; jobs[j["seed"]] = j
assert len(dirs) == 100
dkey = lambda j: (j["group"], j.get("build"), json.dumps({k: (j.get("arm") or {}).get(k) for k in DATA_KEYS}, sort_keys=True))
assert len({dkey(j) for j in jobs.values()}) == 1 and jobs[SEED]["group"] is None
rd = [r for r in _rds_of(jobs[SEED]) if r.name == REL][0]
assert rd.row_facet == "author" and rd.col_facet == "article" and len(rd.hid_tie_row) == 0
X = sp.csr_matrix((rd.tie_val, (rd.tie_row, rd.tie_col)), shape=rd.shape)
deg = np.diff(X.indptr); o = rd.obs_row_mask
assert np.array_equal(o, deg > 0) or not np.any(deg[~o] > 0)
G = {"one article": o & (deg == 1), "two or more": o & (deg >= 2)}
assert np.array_equal(G["one article"] | G["two or more"], o)
old = json.load(open(O + "reconstruction_rl726.json"))["matrices"][REL]


def wm(seed):
    f = load_fit(dirs[seed]); assert f["result"]["converged"]; U, Z = load_UZ(dirs[seed])
    return U, Z, M.weighted_memberships(U, Z, {r: tuple(v) for r, v in f["result"]["relations"].items()})


def decompose(U, Z, W, perm=None):
    if perm is not None:
        W = {f: {"P": v["P"][:, perm]} for f, v in W.items()}
        U = {f: u[:, perm] for f, u in U.items()}; Z = {r: z[np.ix_(perm, perm)] for r, z in Z.items()}
    Pf, Pg = W["author"]["P"], W["article"]["P"]
    R = U["article"].T @ Pg                                   # K x K: article loadings aggregated onto article memberships
    XP = np.asarray(X @ Pg)
    parts = {g: (Pf[m].T @ XP[m], (Pf[m].T @ U["author"][m]) @ Z[REL] @ R) for g, m in G.items()}
    Mo = sum(p[0] for p in parts.values()); Mr = sum(p[1] for p in parts.values())
    D = 100 * (Mo / Mo.sum() - Mr / Mr.sum()); pos = D > 0
    out = {"D": D, "total": float(D[pos].sum())}
    for g, (mo, mr) in parts.items():
        Dg = 100 * (mo / Mo.sum() - mr / Mr.sum())
        own = 100 * (mo / mo.sum() - mr / mr.sum())
        out[g] = {"D": Dg, "total_part": float(Dg[pos].sum()), "obs_share": float(mo.sum() / Mo.sum()),
                  "recon_share": float(mr.sum() / Mr.sum()), "rel": 100 * Dg / (100 * mo / Mo.sum()),
                  "own_total_misfit": float(own[own > 0].sum())}
    return out


U0, Z0, W0 = wm(SEED); FACETS = list(U0); R0 = decompose(U0, Z0, W0)
assert np.allclose(R0["D"], np.array(old["misfit_pp"])) and np.isclose(R0["total"], old["total_misfit"])
assert np.allclose(R0["one article"]["D"] + R0["two or more"]["D"], R0["D"])
oth = {}
for s in sorted(set(dirs) - {SEED}):
    U2, Z2, W2 = wm(s); oth[s] = decompose(U2, Z2, W2, M.match(W0, W2, FACETS))
DOM = sorted(set(dirs) - MINOR - {SEED}); assert len(DOM) == 94
CELLS = {"authors c0 x articles c3": (0, 3), "authors c3 x articles c0": (3, 0)}


def rng(fun):
    v = np.array([fun(oth[s]) for s in DOM]); m = [fun(oth[s]) for s in sorted(MINOR)]
    return {"p2.5": float(np.percentile(v, 2.5)), "p97.5": float(np.percentile(v, 97.5)), "minor_min": float(min(m)), "minor_max": float(max(m))}


res = {"authors": {g: int(m.sum()) for g, m in G.items()}, "total_misfit": R0["total"],
       "total_misfit_range": rng(lambda r: r["total"]), "groups": {}}
for g in G:
    r = R0[g]
    res["groups"][g] = {
        "obs_share": r["obs_share"], "obs_share_range": rng(lambda x: x[g]["obs_share"]),
        "recon_share": r["recon_share"], "recon_share_range": rng(lambda x: x[g]["recon_share"]),
        "total_part": r["total_part"], "total_part_range": rng(lambda x: x[g]["total_part"]),
        "total_part_share": r["total_part"] / R0["total"], "total_part_share_range": rng(lambda x: x[g]["total_part"] / x["total"]),
        "own_total_misfit": r["own_total_misfit"], "own_total_misfit_range": rng(lambda x: x[g]["own_total_misfit"]),
        "cells": {c: {"D_part": float(r["D"][kl]), "D_part_range": rng(lambda x, kl=kl: x[g]["D"][kl]),
                      "D_part_share": float(r["D"][kl] / R0["D"][kl]), "D_part_share_range": rng(lambda x, kl=kl: x[g]["D"][kl] / x["D"][kl]),
                      "own_relative_misfit": float(r["rel"][kl]), "own_relative_misfit_range": rng(lambda x, kl=kl: x[g]["rel"][kl])}
                  for c, kl in CELLS.items()},
        "D_part_table": r["D"].tolist(), "own_relative_table": r["rel"].tolist()}
res["D_table"] = R0["D"].tolist()
json.dump(res, open(O + "degree_rl739.json", "w"), indent=1)
print(json.dumps(res, indent=1)[:6000])
