# RL-614 (2026-12-12): owner "are you able to make a check for your hypothesis" — why approach 2's fit reconstructs
# article×article worse than the degree-only reference (stage-3 3c: c = 1 − L_fit / L_degree-only = −0.180).
# Hypothesis R (resolution): co-author ties form small team-sized groups; a rank-4 model with a diagonal core can only say
#   "same community", so it spreads the weight over community-sized blocks.
# Rival D (degree): the fit does not reproduce each article's article×article row total (RL-610: Spearman 0.30), as for
#   organisations (RL-609); the degree-only reference does.
# Reading fixed before running: R predicts that degree-corrected community models (C: true row totals × fitted
# co-membership; F-dc: the fit with each article's row total corrected) still do not beat degree-only clearly, and that tied
# pairs get little more fitted weight than untied pairs in the same main community. D predicts that C and F-dc beat
# degree-only clearly.
# Saved K-4 J2 fits of approach 2 (stage2_K4), 10 groups × 5 seeds; article×article has no hidden cells (all off-diagonal
# cells are fitted). Diagnostic models C and F-dc are scaled by their GKL-optimal constant. No fits; counts only.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/article_article_fit_check_rl614.py
import os, json
os.environ["M1_ALIGNED"] = "0"
import numpy as np
import scipy.sparse as sp
from scipy.sparse.csgraph import connected_components
from scipy.stats import spearmanr
from multiprocessing import Pool
from fit import d1_analysis as A, measures as M
from fit.stage3_analysis import label_for, STAGES
from fit.aggregate import load_UZ, _rds_of

ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits"
OUT = "fit/results/stage3/article_article_fit_check_rl614.json"
REL = "article_article"


def gkl_parts(X, Y, tie):
    """GKL(X‖Y) over off-diagonal cells, split: tie term Σ_ties [x log(x/y) − x + y] and off-tie mass Σ_non-ties y."""
    x, y = X[tie], np.maximum(Y[tie], 1e-300)
    t = float((x * np.log(x / y) - x + y).sum())
    off = float(Y.sum() - Y[tie].sum())
    return t, off


def scaled(base, X, off):
    """GKL-optimal scale for a model shape: λ = Σx / Σ base over fitted cells."""
    return base * (X[off].sum() / base[off].sum())


def unit(key):
    group, fits = key
    rd = {r.name: r for r in _rds_of(fits[0]["job"])}[REL]
    n = rd.shape[0]
    X = np.zeros((n, n)); X[rd.tie_row, rd.tie_col] = rd.tie_val
    off = ~np.eye(n, dtype=bool); tie = X > 0
    s = X.sum(1); S = X.sum()
    D = np.outer(s, s) / S; np.fill_diagonal(D, 0.0)                     # degree-only reference (E11), as measures
    Dt, Doff = gkl_parts(X, D, tie)
    out = []
    for f in fits:
        U, Z = load_UZ(f["dir"])
        Aa = U["article"]
        F = Aa @ Z[REL] @ Aa.T; np.fill_diagonal(F, 0.0)
        P = M.weighted_memberships(U, Z, {k: tuple(v) for k, v in f["result"]["relations"].items()})["article"]["P"]
        Cm = P @ P.T
        C = scaled(np.outer(s, s) * Cm, X, off); np.fill_diagonal(C, 0.0)
        rF = F.sum(1); g = np.where(rF > 0, s / np.maximum(rF, 1e-300), 0.0)
        Fdc = scaled(F * np.outer(g, g), X, off); np.fill_diagonal(Fdc, 0.0)
        Ft, Foff = gkl_parts(X, F, tie); Ct, Coff = gkl_parts(X, C, tie); Gt, Goff = gkl_parts(X, Fdc, tie)
        main = P.argmax(1); same = (main[:, None] == main[None, :]) & off
        untied_same = same & ~tie
        # block flatness: mean fitted weight on tied pairs ÷ mean on untied pairs in the same main community
        flat_F = float(F[tie & same].mean() / F[untied_same].mean())
        flat_D = float(D[tie & same].mean() / D[untied_same].mean())
        flat_C = float(C[tie & same].mean() / C[untied_same].mean())
        logratio = lambda Y: float(np.mean(np.log(np.maximum(Y[tie], 1e-300) / X[tie])))
        rows = s > 0
        out.append(dict(L_saved=f["result"]["final_relation_loss"][REL],
                        L_fit=Ft + Foff, L_deg=Dt + Doff, L_C=Ct + Coff, L_Fdc=Gt + Goff,
                        tie_term=dict(fit=Ft, deg=Dt, C=Ct, Fdc=Gt), off_mass=dict(fit=Foff, deg=Doff, C=Coff, Fdc=Goff),
                        mass_on_ties=dict(fit=float(F[tie].sum() / F.sum()), deg=float(D[tie].sum() / D.sum()),
                                          C=float(C[tie].sum() / C.sum()), Fdc=float(Fdc[tie].sum() / Fdc.sum())),
                        total_mass=dict(observed=float(S), fit=float(F.sum()), deg=float(D.sum())),
                        log_yhat_over_x_on_ties=dict(fit=logratio(F), deg=logratio(D), C=logratio(C), Fdc=logratio(Fdc)),
                        flatness=dict(fit=flat_F, deg=flat_D, C=flat_C),
                        tied_pairs_same_main=float(same[tie].mean()),
                        rowtot_spearman_fit=float(spearmanr(rF[rows], s[rows])[0])))
    # graph structure (same in every group: no hidden cells)
    Gm = sp.csr_matrix(tie.astype(float)); ncomp, lab = connected_components(Gm, directed=False)
    tied = s > 0; sizes = np.bincount(lab[tied])
    sizes = sizes[sizes > 0]
    struct = dict(articles=int(n), tied_articles=int(tied.sum()), tie_pairs=int(tie.sum() // 2), groups=int(len(sizes)),
                  group_size_median=float(np.median(sizes)), group_size_q90=float(np.quantile(sizes, 0.9)),
                  group_size_max=int(sizes.max()), ties_per_tied_article_median=float(np.median(tie.sum(1)[tied])))
    return group, out, struct


if __name__ == "__main__":
    units, _ = A.collect(ROOT, STAGES[4], label_for(4), Ks=[4])
    keys = [(g, u["J2"]) for (a, k, g), u in sorted(units.items()) if a == 2 and "J2" in u]
    with Pool(10) as p:
        res = p.map(unit, keys)
    fits = [o for _, out, _ in res for o in out]
    gm = lambda fn: [np.mean([fn(o) for o in out]) for _, out, _ in res]            # group means
    ms = lambda v: {"mean": float(np.mean(v)), "se": float(np.std(v, ddof=1) / np.sqrt(len(v)))}
    c = lambda L: (lambda o: 1 - o[L] / o["L_deg"])
    rep = {"structure": res[0][2],
           "check_loss_vs_saved_max_rel_diff": float(max(abs(o["L_fit"] - o["L_saved"]) / o["L_saved"] for o in fits)),
           "c_vs_degree_only": {"fit": ms(gm(c("L_fit"))), "C (true row totals × co-membership)": ms(gm(c("L_C"))),
                                "F-dc (fit, row totals corrected)": ms(gm(c("L_Fdc")))},
           "loss": {k: ms(gm(lambda o, k=k: o[k])) for k in ("L_fit", "L_deg", "L_C", "L_Fdc")},
           "tie_term": {k: ms(gm(lambda o, k=k: o["tie_term"][k])) for k in ("fit", "deg", "C", "Fdc")},
           "off_tie_mass": {k: ms(gm(lambda o, k=k: o["off_mass"][k])) for k in ("fit", "deg", "C", "Fdc")},
           "share_of_model_mass_on_tie_cells": {k: ms(gm(lambda o, k=k: o["mass_on_ties"][k])) for k in ("fit", "deg", "C", "Fdc")},
           "total_mass": {k: ms(gm(lambda o, k=k: o["total_mass"][k])) for k in ("observed", "fit", "deg")},
           "mean_log_yhat_over_x_on_ties": {k: ms(gm(lambda o, k=k: o["log_yhat_over_x_on_ties"][k])) for k in ("fit", "deg", "C", "Fdc")},
           "flatness_tied_over_untied_same_community": {k: ms(gm(lambda o, k=k: o["flatness"][k])) for k in ("fit", "deg", "C")},
           "tied_pairs_in_same_main_community": ms(gm(lambda o: o["tied_pairs_same_main"])),
           "rowtot_spearman_fit": ms(gm(lambda o: o["rowtot_spearman_fit"]))}
    json.dump(rep, open(OUT, "w"), indent=1)
    print(json.dumps(rep, indent=1))
