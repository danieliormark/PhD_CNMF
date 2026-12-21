"""RL-726: reconstruction check (block 2 of the interaction results), observed vs reconstructed contingency tables.
Owner decisions RL-724/725 (block limited to observed and reconstructed tables, misfit cells, total misfit) and RL-726
("misfit is better to be reported as relative difference ... persentage points can be reported in parralel"; total misfit:
"min, max, mean and distribution over fits"; half of the sum approved).
Per fit (seed 97 = reported; the 94 other dominant-mode fits; the 5 minor-mode fits), communities aligned to seed 97 (M.match):
  observed table      M[k,l]  = sum over ties x_ij p_i(k) q_j(l)                (P_f' X_r P_g)
  reconstructed table Mh[k,l] = sum over fitted cells xh_ij p_i(k) q_j(l)       ((P_f' U_f) Z_r (U_g' P_g), observed rows)
  shares: each table / its own total (%); misfit D = observed share - reconstructed share (percentage points of the table
  total); relative misfit = D / observed share (% of the observed cell); total misfit = half the sum of |D| (% of the table
  total; = sum of the positive D).
Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/reconstruction_check_rl726.py
  -> RDS _analysis/reconstruction_rl726/{tables.npz, reconstruction_rl726.json}; provisional figure
     fit/results/stage0/provisional_plots/reconstruction_rl726_total_misfit.png (not committed)."""
import os, json, glob
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import scipy.sparse as sp
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from fit import measures as M
from fit.aggregate import load_fit, load_UZ, _rds_of

ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4"; O = ROOT + "/_analysis/reconstruction_rl726/"
os.makedirs(O, exist_ok=True)
FIG = "fit/results/stage0/provisional_plots/reconstruction_rl726_total_misfit.png"
SEED = 97; MINOR = {11, 31, 72, 79, 89}
NAME = {"parent_child": "parent×child", "child_article": "child×article", "author_article": "author×article",
        "author_affiliation": "author×organisation", "article_journal": "article×journal"}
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
rds = _rds_of(jobs[SEED]); assert all(len(rd.hid_tie_row) == 0 and len(rd.hid_empty_row) == 0 for rd in rds)
XS = {rd.name: sp.csr_matrix((rd.tie_val, (rd.tie_row, rd.tie_col)), shape=rd.shape) for rd in rds}


def wm(seed):
    f = load_fit(dirs[seed]); assert f["result"]["converged"]; U, Z = load_UZ(dirs[seed])
    return U, Z, M.weighted_memberships(U, Z, {r: tuple(v) for r, v in f["result"]["relations"].items()})


def tables(U, Z, W, perm=None):
    if perm is not None:
        W = {f: {"P": v["P"][:, perm]} for f, v in W.items()}
        U = {f: u[:, perm] for f, u in U.items()}; Z = {r: z[np.ix_(perm, perm)] for r, z in Z.items()}
    out = {}
    for rd in rds:
        Pf, Pg = W[rd.row_facet]["P"], W[rd.col_facet]["P"]; o = rd.obs_row_mask
        Mo = Pf.T @ np.asarray(XS[rd.name] @ Pg)
        Mr = (Pf[o].T @ U[rd.row_facet][o]) @ Z[rd.name] @ (U[rd.col_facet].T @ Pg)
        out[rd.name] = (Mo, Mr)
    return out


U0, Z0, W0 = wm(SEED); FACETS = list(U0); T = {SEED: tables(U0, Z0, W0)}
offdiag = {r: float((z - np.diag(np.diag(z))).max()) for r, z in Z0.items()}            # largest off-diagonal core cell
for s in sorted(set(dirs) - {SEED}):
    U2, Z2, W2 = wm(s); T[s] = tables(U2, Z2, W2, M.match(W0, W2, FACETS))
DOM = sorted(set(dirs) - MINOR - {SEED}); assert len(DOM) == 94

old = json.load(open(ROOT + "/_analysis/interactions_rl720/tie_alignment_rl720.json"))["sides"]
res = {"largest_offdiagonal_core_cell_seed97": offdiag, "matrices": {}}
npz = {}
for rd in rds:
    r = rd.name
    sh = lambda s: (100 * T[s][r][0] / T[s][r][0].sum(), 100 * T[s][r][1] / T[s][r][1].sum())
    o, c = sh(SEED); d = o - c
    ref = old[f"{r}|{rd.row_facet}"]                                                     # reproduces RL-720 exactly
    assert np.allclose(o, 100 * np.array(ref["observed_table_share"])) and np.allclose(c, 100 * np.array(ref["reconstructed_table_share"]))
    D = np.array([sh(s)[0] - sh(s)[1] for s in DOM]); R = np.array([100 * (sh(s)[0] - sh(s)[1]) / sh(s)[0] for s in DOM])
    tot = 0.5 * np.abs(D).sum((1, 2)); tot_minor = [0.5 * np.abs(sh(s)[0] - sh(s)[1]).sum() for s in sorted(MINOR)]
    assert np.isclose(0.5 * np.abs(d).sum(), d[d > 0].sum())
    q = lambda A: np.percentile(A, [2.5, 97.5], axis=0).tolist()
    res["matrices"][r] = {"name": NAME[r], "rows": rd.row_facet, "cols": rd.col_facet,
                          "recon_total_over_observed": float(T[SEED][r][1].sum() / T[SEED][r][0].sum()),
                          "observed_share": o.tolist(), "reconstructed_share": c.tolist(), "misfit_pp": d.tolist(),
                          "misfit_pp_range": q(D), "relative_misfit_pct": (100 * d / o).tolist(), "relative_misfit_range": q(R),
                          "total_misfit": float(0.5 * np.abs(d).sum()), "total_misfit_other_fits":
                              {"min": float(tot.min()), "max": float(tot.max()), "mean": float(tot.mean()),
                               "p2.5": float(np.percentile(tot, 2.5)), "p97.5": float(np.percentile(tot, 97.5))},
                          "total_misfit_minor": tot_minor}
    npz[r + "_total_dom"] = tot; npz[r + "_D_dom"] = D; npz[r + "_R_dom"] = R
np.savez_compressed(O + "tables.npz", **npz)
json.dump(res, open(O + "reconstruction_rl726.json", "w"), indent=1)

fig, axes = plt.subplots(1, 5, figsize=(16, 3.4))
for a, rd in zip(axes, rds):
    r = rd.name; m = res["matrices"][r]; tot = npz[r + "_total_dom"]
    a.hist(tot, bins=20, color="0.6", edgecolor="white")
    a.axvline(m["total_misfit"], color="#D55E00", lw=2, label="reported fit (seed 97)")
    for v in m["total_misfit_minor"]: a.axvline(v, color="#0072B2", lw=1, ls=":")
    a.set_title(NAME[r], fontsize=10); a.set_xlabel("total misfit, % of table total")
axes[0].set_ylabel("number of fits (of 94)"); axes[0].legend(fontsize=7, loc="upper left")
fig.suptitle("Total misfit over the 94 other dominant-mode fits (grey); reported fit (orange); minor-mode fits (blue dotted)", fontsize=10)
fig.tight_layout(); fig.savefig(FIG, dpi=130)
print(json.dumps({r: (round(m["total_misfit"], 2), {k: round(v, 2) for k, v in m["total_misfit_other_fits"].items()}) for r, m in res["matrices"].items()}, indent=0))
print("largest off-diagonal core cell (seed 97):", offdiag)
