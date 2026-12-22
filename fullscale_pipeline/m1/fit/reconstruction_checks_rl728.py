"""RL-728: checks of two candidate explanations of the author×article misfit (RL-727), owner: "Please check H1 and H2/ run
tests C1 and C2". Descriptive, on saved fits (seed 97 = reported; ranges over the 94 other dominant-mode fits, aligned by
M.match). No new fits.
  C1  Split of the reconstructed contingency table of each relational matrix into fitted value on cells with an observed tie
      (Mt = sum over ties of xh_ij p_i(k) q_j(l)) and on empty fitted cells (Me = Mh - Mt); share of the fitted total on tie
      cells; fitted / observed tie value on tie cells.
  H1a Decomposition of a reconstructed cell by core component k (diagonal core):
      Mh[a,b] = sum_k (P_f' U_f)[a,k] Z[k,k] (U_g' P_g)[k,b] (+ off-diagonal core terms, at the floor).
  C2  Articles carrying the observed (authors' c0, articles' c3) tie value, weight w_j = q_j(c3) * sum_i x_ij p_i(c0); and
      articles carrying the reconstructed (authors' c3, articles' c0) value on empty cells. For each set (weighted means):
      the article's own weighted membership, the pooled membership of its children in child×article (tie-value-weighted mean
      of the children's weighted memberships, as in "alter membership homophily, pooled alters", RL-719), the pooled
      membership of its authors in author×article, its journal's membership. Reference: all articles weighted by their
      author×article tie value.
  H2  Influence of each relational matrix in the loss: relation weight w_r (loss = sum_r w_r loss_r, generalised KL), total
      tie value sum x, w_r * sum x; per article, its share of w_r * (its tie value) across the three matrices it is in.
Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/reconstruction_checks_rl728.py
  -> RDS _analysis/reconstruction_rl726/checks_rl728.json (+ printed summary)."""
import os, json, glob
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import scipy.sparse as sp
from fit import measures as M
from fit.aggregate import load_fit, load_UZ, _rds_of

ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4"; O = ROOT + "/_analysis/reconstruction_rl726/"
SEED = 97; MINOR = {11, 31, 72, 79, 89}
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
rds = _rds_of(jobs[SEED]); RD = {rd.name: rd for rd in rds}
XS = {rd.name: sp.csr_matrix((rd.tie_val, (rd.tie_row, rd.tie_col)), shape=rd.shape) for rd in rds}
AA, CA, AJ = RD["author_article"], RD["child_article"], RD["article_journal"]
assert AA.col_facet == "article" and CA.row_facet == "article" and AJ.row_facet == "article"


def wm(seed):
    f = load_fit(dirs[seed]); assert f["result"]["converged"]; U, Z = load_UZ(dirs[seed])
    return U, Z, M.weighted_memberships(U, Z, {r: tuple(v) for r, v in f["result"]["relations"].items()})


def norm(A): return A / np.maximum(A.sum(1, keepdims=True), 1e-300)


def analyse(U, Z, W, perm=None):
    if perm is not None:
        W = {f: {"P": v["P"][:, perm]} for f, v in W.items()}
        U = {f: u[:, perm] for f, u in U.items()}; Z = {r: z[np.ix_(perm, perm)] for r, z in Z.items()}
    out = {"C1": {}}
    for rd in rds:
        A, B, Zr = U[rd.row_facet], U[rd.col_facet], Z[rd.name]; Pf, Pg = W[rd.row_facet]["P"], W[rd.col_facet]["P"]
        o = rd.obs_row_mask; r, c, x = rd.tie_row, rd.tie_col, rd.tie_val
        xh = ((A[r] @ Zr) * B[c]).sum(1)                                           # fitted value at the tie cells
        Mo = Pf[r].T @ (x[:, None] * Pg[c]); Mt = Pf[r].T @ (xh[:, None] * Pg[c])
        Mh = (Pf[o].T @ A[o]) @ Zr @ (B.T @ Pg); Me = Mh - Mt
        tot_h = Mh.sum()
        out["C1"][rd.name] = {"fitted_share_on_tie_cells": float(xh.sum() / tot_h), "fitted_over_observed_on_ties": float(xh.sum() / x.sum()),
                              "observed_share": (100 * Mo / Mo.sum()).tolist(), "recon_tie_part": (100 * Mt / tot_h).tolist(),
                              "recon_empty_part": (100 * Me / tot_h).tolist(),
                              "median_fitted_over_observed_per_tie": float(np.median(xh / x))}
        if rd.name == "author_article":                                            # H1a: cell decomposition by core component
            L = Pf[o].T @ A[o]; R = B.T @ Pg; dz = np.diag(Zr)
            dec = {f"{a}{b}": (100 * L[a, :] * dz * R[:, b] / Mh[a, b]).tolist() for a, b in ((3, 0), (0, 3), (0, 0), (3, 3))}
            out["H1a_author_article_by_component_pct"] = dec
            out["offdiag_core_share_of_cells"] = float(1 - sum((L[:, k:k + 1] * dz[k] * R[k:k + 1, :]).sum() for k in range(4)) / Mh.sum())
    # C2
    Pa, Pu, Pc, Pj = W["article"]["P"], W["author"]["P"], W["child"]["P"], W["journal"]["P"]
    Xaa = XS["author_article"]                                                      # authors × articles
    w_obs = Pa[:, 3] * np.asarray(Xaa.T @ Pu[:, 0]).ravel()                         # article's part of observed (au c0, ar c3)
    Ua, Ub, Zaa = U["author"], U["article"], Z["author_article"]
    o = AA.obs_row_mask
    full_30 = Pa[:, 0] * (Ub @ Zaa.T @ (U["author"][o].T @ Pu[o, 3]))               # article's part of reconstructed (au c3, ar c0), all cells
    rr, cc, xx = AA.tie_row, AA.tie_col, AA.tie_val
    xh_t = ((Ua[rr] @ Zaa) * Ub[cc]).sum(1)
    tie_30 = Pa[:, 0] * np.bincount(cc, weights=xh_t * Pu[rr, 3], minlength=Pa.shape[0])
    w_emp = full_30 - tie_30                                                        # article's part on empty cells
    ch_pool = norm(np.asarray(XS["child_article"] @ Pc))                            # articles × K (rows of child×article = articles)
    au_pool = norm(np.asarray(Xaa.T @ Pu))
    jr = np.full(Pa.shape[0], -1); jr[AJ.tie_row] = AJ.tie_col
    jo = np.where(jr[:, None] >= 0, Pj[np.maximum(jr, 0)], np.nan)
    ref = np.asarray(Xaa.sum(0)).ravel()
    def wmean(w):
        w = w / w.sum(); g = lambda A: (np.nansum(A * w[:, None], 0) / np.sum(w[~np.isnan(A[:, 0])])).tolist()
        return {"article": g(Pa), "children_pooled": g(ch_pool), "authors_pooled": g(au_pool), "journal": g(jo),
                "share_children_c3_gt_authors_c3": float(np.sum(w * (ch_pool[:, 3] > au_pool[:, 3]))),
                "share_children_c0_gt_authors_c0": float(np.sum(w * (ch_pool[:, 0] > au_pool[:, 0])))}
    out["C2"] = {"obs_au0_ar3": wmean(w_obs), "recon_empty_au3_ar0": wmean(np.maximum(w_emp, 0)), "all_by_authorship": wmean(ref),
                 "recon_au3_ar0_empty_share": float(w_emp.sum() / full_30.sum())}
    return out


U0, Z0, W0 = wm(SEED); FACETS = list(U0); res = {"seed97": analyse(U0, Z0, W0)}
DOM = sorted(set(dirs) - MINOR - {SEED}); assert len(DOM) == 94
others = []
for s in DOM:
    U2, Z2, W2 = wm(s); others.append(analyse(U2, Z2, W2, M.match(W0, W2, FACETS)))
def rng_(get): v = np.array([get(o) for o in others]); return [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))]
res["ranges"] = {
    "fitted_share_on_tie_cells": {r: rng_(lambda o, r=r: o["C1"][r]["fitted_share_on_tie_cells"]) for r in RD},
    "aa_empty_part_30": rng_(lambda o: o["C1"]["author_article"]["recon_empty_part"][3][0]),
    "aa_tie_part_30": rng_(lambda o: o["C1"]["author_article"]["recon_tie_part"][3][0]),
    "aa_tie_part_03": rng_(lambda o: o["C1"]["author_article"]["recon_tie_part"][0][3]),
    "aa_empty_part_03": rng_(lambda o: o["C1"]["author_article"]["recon_empty_part"][0][3]),
    "H1a_30_via_c3": rng_(lambda o: o["H1a_author_article_by_component_pct"]["30"][3]),
    "H1a_03_via_c0": rng_(lambda o: o["H1a_author_article_by_component_pct"]["03"][0]),
    "C2_obs_children_c3": rng_(lambda o: o["C2"]["obs_au0_ar3"]["children_pooled"][3]),
    "C2_obs_authors_c3": rng_(lambda o: o["C2"]["obs_au0_ar3"]["authors_pooled"][3]),
    "C2_obs_authors_c0": rng_(lambda o: o["C2"]["obs_au0_ar3"]["authors_pooled"][0]),
    "C2_obs_article_c3": rng_(lambda o: o["C2"]["obs_au0_ar3"]["article"][3]),
    "C2_emp_article_c0": rng_(lambda o: o["C2"]["recon_empty_au3_ar0"]["article"][0]),
    "C2_emp_article_c3": rng_(lambda o: o["C2"]["recon_empty_au3_ar0"]["article"][3])}
# H2 (data only)
h2 = {}
for rd in rds: h2[rd.name] = {"w_r": float(rd.weight), "ties": int(len(rd.tie_val)), "sum_x": float(rd.tie_val.sum()),
                               "w_r_sum_x": float(rd.weight * rd.tie_val.sum())}
na = W0["article"]["P"].shape[0]
art_val = {"child_article": CA.weight * np.bincount(CA.tie_row, weights=CA.tie_val, minlength=na),
           "author_article": AA.weight * np.bincount(AA.tie_col, weights=AA.tie_val, minlength=na),
           "article_journal": AJ.weight * np.bincount(AJ.tie_row, weights=AJ.tie_val, minlength=na)}
tot = sum(art_val.values())
h2["article_share_of_weighted_tie_value"] = {r: {"median": float(np.median(v / tot)), "q25": float(np.percentile(v / tot, 25)),
                                                 "q75": float(np.percentile(v / tot, 75)), "pooled": float(v.sum() / tot.sum())}
                                             for r, v in art_val.items()}
res["H2"] = h2
json.dump(res, open(O + "checks_rl728.json", "w"), indent=1)
s = res["seed97"]
print("C1 fitted share on tie cells:", {r: round(v["fitted_share_on_tie_cells"], 3) for r, v in s["C1"].items()}, res["ranges"]["fitted_share_on_tie_cells"])
print("C1 fitted/observed on ties:", {r: round(v["fitted_over_observed_on_ties"], 3) for r, v in s["C1"].items()},
      {r: round(v["median_fitted_over_observed_per_tie"], 3) for r, v in s["C1"].items()})
a = s["C1"]["author_article"]
for cell in ((3, 0), (0, 3), (0, 0), (3, 3)):
    i, j = cell; print("aa cell", cell, "obs", round(a["observed_share"][i][j], 2), "tie", round(a["recon_tie_part"][i][j], 2), "empty", round(a["recon_empty_part"][i][j], 2))
print("H1a:", {k: [round(x, 1) for x in v] for k, v in s["H1a_author_article_by_component_pct"].items()}, "offdiag share", s["offdiag_core_share_of_cells"])
for k, v in s["C2"].items():
    print("C2", k, v if isinstance(v, float) else {kk: ([round(x, 3) for x in vv] if isinstance(vv, list) else round(vv, 3)) for kk, vv in v.items()})
print("ranges", json.dumps({k: [round(x, 3) for x in v] for k, v in res["ranges"].items() if k != "fitted_share_on_tie_cells"}))
print("H2", json.dumps(h2, indent=0))
